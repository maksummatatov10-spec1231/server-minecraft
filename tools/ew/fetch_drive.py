#!/usr/bin/env python3
"""Скачать сборку частями из Google Drive и склеить, проверив sha256.

Опись берётся из `packs/bruh.json` (id, размер и sha256 каждой части, sha256 целого).
Токен доступа не нужен: на раннере есть gh + репозиторий, а сам файл отдаётся
по ссылке с ключом из `packs/bruh.upload` (одноразовый ключ Drive).

    python3 tools/ew/fetch_drive.py --spec packs/bruh.json --key packs/bruh.upload \
        --dir work/bruh

Порядок такой: сначала пробуем прямые ссылки `uc?export=download`, затем
резервный путь через `gdown` (он умеет страницу подтверждения для больших файлов).
Каждая часть сверяется по sha256 из описи — битая перекачивается заново.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

CHUNK = 1 << 20
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 EnderWorld-CI"


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(CHUNK), b""):
            h.update(b)
    return h.hexdigest()


def direct_url(file_id: str) -> str:
    return f"https://drive.google.com/uc?export=download&id={file_id}&confirm=t"


def candidates(file_id: str) -> list[str]:
    """Drive отдаёт файл по-разному: старый uc, новый usercontent, иногда с authuser."""
    return [
        f"https://drive.usercontent.google.com/download?id={file_id}&export=download&confirm=t",
        f"https://drive.google.com/uc?export=download&confirm=t&id={file_id}",
        f"https://drive.google.com/uc?id={file_id}&export=download&authuser=0&confirm=t",
        f"https://drive.google.com/uc?export=download&id={file_id}",
    ]


def download(url: str, dest: str, key: str | None = None, tries: int = 3) -> bool:
    os.makedirs(os.path.dirname(os.path.abspath(dest)) or ".", exist_ok=True)
    for attempt in range(1, tries + 1):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
        if key:
            req.add_header("Authorization", f"Bearer {key}")
        tmp = dest + ".part"
        try:
            with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
                ctype = r.headers.get("Content-Type", "")
                if "text/html" in ctype:
                    snippet = r.read(400).decode("utf-8", "replace")
                    raise IOError("Drive вернул HTML вместо файла: " +
                                  " ".join(snippet.split())[:160])
                total = int(r.headers.get("Content-Length") or 0)
                got = 0
                while True:
                    buf = r.read(CHUNK)
                    if not buf:
                        break
                    f.write(buf)
                    got += len(buf)
                if total and got != total:
                    raise IOError(f"оборвалось: {got} из {total} байт")
            os.replace(tmp, dest)
            return True
        except Exception as ex:  # noqa: BLE001 — сеть бывает разной
            print(f"    попытка {attempt}/{tries}: {ex}", flush=True)
            try:
                os.remove(tmp)
            except OSError:
                pass
            if attempt < tries:
                time.sleep(2 * attempt)
    # резерв: gdown умеет обходить страницу подтверждения
    title = re.search(r"id=([A-Za-z0-9_-]+)", url)
    if title:
        cmd = [sys.executable, "-m", "gdown", "--fuzzy", "--no-cookies",
               "-O", dest, f"https://drive.google.com/uc?id={title.group(1)}"]
        try:
            if subprocess.run(cmd, capture_output=True, timeout=900).returncode == 0 \
                    and os.path.exists(dest) and os.path.getsize(dest) > 0:
                return True
        except Exception:  # noqa: BLE001
            pass
    return False


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--spec", default="packs/bruh.json", help="опись частей")
    p.add_argument("--key", default="packs/bruh.upload", help="файл с ключом доступа Drive")
    p.add_argument("--dir", default="work/bruh", help="куда качать")
    p.add_argument("--out", default=None, help="имя итогового архива")
    a = p.parse_args(argv)

    with open(a.spec, encoding="utf-8") as f:
        spec = json.load(f)
    key = None
    if a.key and os.path.exists(a.key):
        raw = open(a.key, encoding="utf-8").read().strip()
        # ключ сессии загрузки — это НЕ токен доступа: с ним Drive ответит 401,
        # поэтому шлём его, только если похож на OAuth-токен
        if raw.startswith(("ya29.", "eyJ")):
            key = raw
        else:
            print("ключ в файле не похож на OAuth-токен — иду без заголовка Authorization")

    os.makedirs(a.dir, exist_ok=True)
    print(f"частей в описи: {len(spec['parts'])}, всего {spec['size']} байт")

    ok = 0
    for part in spec["parts"]:
        dest = os.path.join(a.dir, part["name"])
        if os.path.exists(dest) and sha256(dest) == part["sha256"]:
            print(f"  = {part['name']} уже на месте")
            ok += 1
            continue
        print(f"  ↓ {part['name']} ({part['size']} байт)")
        urls = [part["url"]] if part.get("url") else candidates(part["id"])
        done = False
        for url in urls:
            if not download(url, dest, key=key, tries=2):
                continue
            got = sha256(dest)
            if got == part["sha256"]:
                ok += 1
                print("    sha256 ок")
                done = True
                break
            print(f"    sha256 не совпал ({got[:12]}) — пробую другой адрес")
            os.remove(dest)
        if not done:
            print(f"    ! {part['name']} не взялась ни по одному адресу")
    print(f"готово частей: {ok}/{len(spec['parts'])}")
    if ok != len(spec["parts"]):
        print("часть не скачалась — проверь, что доступ по ссылке включён", file=sys.stderr)
        return 1

    dest = a.out or os.path.join(a.dir, spec["source"])
    print(f"склеиваю в {dest}")
    h = hashlib.sha256()
    with open(dest, "wb") as fout:
        for part in spec["parts"]:
            with open(os.path.join(a.dir, part["name"]), "rb") as fin:
                for b in iter(lambda: fin.read(CHUNK), b""):
                    fout.write(b)
                    h.update(b)
    got = h.hexdigest()
    if got != spec["sha256"]:
        print(f"склеенный архив не совпал: {got[:12]} != {spec['sha256'][:12]}", file=sys.stderr)
        return 1
    print(f"архив собран: {dest} ({os.path.getsize(dest)} байт), sha256 ок")
    return 0


if __name__ == "__main__":
    sys.exit(main())
