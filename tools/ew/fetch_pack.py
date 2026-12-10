#!/usr/bin/env python3
"""Скачать сборку, выложенную частями на Google Drive, и склеить обратно.

Поддерживает два вида входа в файле-списке (`packs/<имя>.links`):

    # прямые ссылки «anyone with the link» — по одной на строку
    https://drive.google.com/file/d/<id>/view?usp=sharing
    # или сразу id из gdown
    id:<file-id>

Ссылки вида `/file/d/<id>/view` приводятся к прямой ссылке скачивания
`https://drive.google.com/uc?export=download&id=<id>`; для больших файлов
используется `gdown`, который умеет обходить страницу подтверждения.

    python3 tools/ew/fetch_pack.py packs/bruh.links --dir work/bruh
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys

FILE_ID = re.compile(r"(?:/file/d/|/open\?id=|[?&]id=)([A-Za-z0-9_-]{20,})")


def normalize(line: str) -> str | None:
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    if line.startswith("id:"):
        return "https://drive.google.com/uc?export=download&id=" + line[3:].strip()
    m = FILE_ID.search(line)
    if m:
        return "https://drive.google.com/uc?export=download&id=" + m.group(1)
    if line.startswith("http"):
        return line
    return None


def download(url: str, dest: str) -> bool:
    os.makedirs(os.path.dirname(os.path.abspath(dest)) or ".", exist_ok=True)
    # gdown понимает подтверждение для больших файлов; curl — запасной путь
    for cmd in (
        [sys.executable, "-m", "gdown", "--fuzzy", "--no-cookies", "-O", dest, url],
        ["curl", "-fL", "--retry", "3", "--retry-delay", "5", "-o", dest, url],
    ):
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        except FileNotFoundError:
            continue
        if res.returncode == 0 and os.path.exists(dest) and os.path.getsize(dest) > 0:
            print(f"  ок {os.path.basename(dest)} ({os.path.getsize(dest)} байт)")
            return True
        print(f"  ! {cmd[0]} не смог: {res.stderr.strip()[-200:]}")
    return False


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("links", help="файл со ссылками/ID, по одной на строку")
    p.add_argument("--dir", default="work/pack", help="куда скачивать части")
    p.add_argument("--join", action="store_true", help="склеить части после скачивания")
    a = p.parse_args(argv)

    if not os.path.exists(a.links):
        print(f"нет списка ссылок: {a.links}", file=sys.stderr)
        return 1
    urls = [u for u in (normalize(l) for l in open(a.links, encoding="utf-8")) if u]
    if not urls:
        print("в списке нет ни одной ссылки", file=sys.stderr)
        return 1

    print(f"частей в списке: {len(urls)}")
    ok = 0
    for i, url in enumerate(urls, 1):
        dest = os.path.join(a.dir, f"part{i:03d}.bin")
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            print(f"  = {os.path.basename(dest)} уже есть")
            ok += 1
            continue
        if download(url, dest):
            ok += 1
        else:
            print(f"  часть {i} не скачалась")
    print(f"скачано {ok}/{len(urls)}")

    if a.join and ok == len(urls):
        parts = sorted(f for f in os.listdir(a.dir) if f.startswith("part") and f.endswith(".bin"))
        out = os.path.join(a.dir, "pack.zip")
        with open(out, "wb") as fout:
            for name in parts:
                print(f"  + {name}")
                with open(os.path.join(a.dir, name), "rb") as fin:
                    while True:
                        buf = fin.read(8 << 20)
                        if not buf:
                            break
                        fout.write(buf)
        print(f"собрано: {out} ({os.path.getsize(out)} байт)")
    return 0 if ok == len(urls) else 1


if __name__ == "__main__":
    sys.exit(main())
