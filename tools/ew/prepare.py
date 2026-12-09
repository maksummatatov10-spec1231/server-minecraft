#!/usr/bin/env python3
"""Скачать обе половины архива из Google Drive, склеить, сверить sha256,
распаковать и найти настоящий корень сервера.

В архиве от Lunacy Studio папки названы в cp866-подобной ASCII-экранировке
(`#U0410#U041d...`), поэтому корень ищем по `server.properties`, а не по имени.

Usage: prepare.py <workdir> [part1_sha part2_sha archive_sha]
"""
from __future__ import annotations

import hashlib
import os
import shutil
import sys
import urllib.request
import zipfile

PART1 = os.environ.get("PART1_ID", "1Uu4nQtKGZi8o6iznzdw9Fakfw2SNRisj")
PART2 = os.environ.get("PART2_ID", "1JvIN3hLaOxM9EH9rKwukTNKZF9b7lSt7")
# архив уже выложен в GitHub-релиз: раннеру не нужен Drive (он отдаёт 404)
ARCHIVE_URL = os.environ.get(
    "ARCHIVE_URL",
    "https://github.com/maksummatatov10-spec1231/server-minecraft/releases/"
    "download/arhive/Anarchy.by.Lunacy.1.21.11.zip")
UA = {"User-Agent": "Mozilla/5.0 (EnderWorld build)"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def drive_download(file_id, dest):
    """Публичный файл Drive: usercontent-эндпоинт отдаёт байты без токена."""
    urls = [
        f"https://drive.usercontent.google.com/download?id={file_id}&export=download&confirm=t",
        f"https://drive.google.com/uc?export=download&id={file_id}&confirm=t",
    ]
    last = None
    for url in urls:
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=600) as r, open(dest, "wb") as f:
                shutil.copyfileobj(r, f, 1 << 20)
            if os.path.getsize(dest) > 1 << 20:
                return dest
            last = f"слишком маленький ответ ({os.path.getsize(dest)} б)"
        except Exception as exc:                      # noqa: BLE001
            last = repr(exc)
    raise SystemExit(f"не удалось скачать {file_id}: {last}")


def main():
    work = sys.argv[1] if len(sys.argv) > 1 else "work"
    want1 = sys.argv[2] if len(sys.argv) > 2 else ""
    want2 = sys.argv[3] if len(sys.argv) > 3 else ""
    want_a = sys.argv[4] if len(sys.argv) > 4 else ""

    os.makedirs(work, exist_ok=True)
    full = os.path.join(work, "archive.zip")
    got = sha256(full) if os.path.exists(full) else ""

    if not (want_a and got == want_a.lower()):
        # 1) прямая ссылка на релиз GitHub
        try:
            print(f"скачиваю архив из релиза: {ARCHIVE_URL}", flush=True)
            req = urllib.request.Request(ARCHIVE_URL, headers=UA)
            with urllib.request.urlopen(req, timeout=900) as r, open(full, "wb") as f:
                shutil.copyfileobj(r, f, 1 << 20)
            got = sha256(full)
            print(f"  архив: {os.path.getsize(full)} байт, sha256 {got}")
        except Exception as exc:                       # noqa: BLE001
            print(f"релиз недоступен ({exc!r}) — пробую Drive", flush=True)
            got = ""

    if not (want_a and got == want_a.lower()):
        # 2) две половины из Drive
        p1 = os.path.join(work, "part1.zip")
        p2 = os.path.join(work, "part2.zip")
        for fid, dest, want, name in ((PART1, p1, want1, "часть 1"),
                                      (PART2, p2, want2, "часть 2")):
            if not os.path.exists(dest) or os.path.getsize(dest) < 1 << 20:
                print(f"скачиваю {name} ({fid}) …", flush=True)
                drive_download(fid, dest)
            h = sha256(dest)
            print(f"  {name}: {os.path.getsize(dest)} байт, sha256 {h}")
            if want and h != want.lower():
                raise SystemExit(f"sha256 {name} не совпал: {h} != {want}")
        with open(full, "wb") as out:
            for part in (p1, p2):
                with open(part, "rb") as f:
                    shutil.copyfileobj(f, out, 1 << 20)
        got = sha256(full)
        print(f"склеено: {os.path.getsize(full)} байт, sha256 {got}")

    if want_a and got != want_a.lower():
        raise SystemExit(f"sha256 архива не совпал: {got} != {want_a}")
    print(f"архив проверен: {os.path.getsize(full)} байт")

    raw = os.path.join(work, "raw")
    shutil.rmtree(raw, ignore_errors=True)
    with zipfile.ZipFile(full) as z:
        bad = z.testzip()
        if bad:
            raise SystemExit(f"битый файл в архиве: {bad}")
        z.extractall(raw)
    print(f"распаковано в {raw}")

    root = None
    for dp, _dn, fn in os.walk(raw):
        if "server.properties" in fn and "plugins" in _dn:
            if root is None or dp.count(os.sep) < root.count(os.sep):
                root = dp
    if not root:
        raise SystemExit("не нашёл корень сервера (server.properties + plugins/)")
    dest = os.path.join(work, "server")
    shutil.rmtree(dest, ignore_errors=True)
    shutil.move(root, dest)
    n_jar = sum(1 for f in os.listdir(os.path.join(dest, "plugins"))
                if f.endswith(".jar"))
    print(f"корень сервера: {os.path.relpath(dest, work)} · jar-ов: {n_jar}")

    # инструкция студии рядом — пригодится в отчёте
    for dp, _dn, fn in os.walk(raw):
        for f in fn:
            if f.endswith(".txt"):
                shutil.copy2(os.path.join(dp, f),
                             os.path.join(work, "studio-instruction.txt"))
                break
    return 0


if __name__ == "__main__":
    sys.exit(main())
