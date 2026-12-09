#!/usr/bin/env python3
"""Заменить jar плагина на официальный релиз, сохранив старый в plugins/_backup.

    python3 tools/ew/swap_jar.py <корень сборки> --file plugins/Essentials.jar \
        --url <ссылка> --expect-name Essentials

Проверки: скачивается, это zip, внутри plugin.yml с нужным именем, размер разумный.
Если что-то не так — старый jar остаётся на месте.
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
import urllib.request
import zipfile


def plugin_name(path: str) -> str | None:
    try:
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if n.endswith("plugin.yml") and n.count("/") <= 1:
                    text = z.read(n).decode("utf-8", "replace")
                    for line in text.splitlines():
                        if line.startswith("name:"):
                            return line.split(":", 1)[1].strip().strip("'\"")
    except (zipfile.BadZipFile, OSError):
        return None
    return None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--file", required=True, help="путь к jar относительно корня")
    ap.add_argument("--url", required=True)
    ap.add_argument("--expect-name", default=None)
    a = ap.parse_args(argv)

    root = a.root
    if not os.path.exists(os.path.join(root, "server.properties")):
        for d in os.listdir(root):
            cand = os.path.join(root, d)
            if os.path.isdir(cand) and os.path.exists(os.path.join(cand, "server.properties")):
                root = cand
                break
    dst = os.path.join(root, a.file)
    if not os.path.exists(dst):
        print(f"нет файла {a.file} — пропускаю")
        return 0

    tmp = dst + ".new"
    try:
        req = urllib.request.Request(a.url, headers={"User-Agent": "EnderWorld-CI"})
        with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
            shutil.copyfileobj(r, f)
    except Exception as ex:  # noqa: BLE001
        print(f"не скачалось: {ex} — оставляю как есть")
        return 0

    if os.path.getsize(tmp) < 100_000 or not zipfile.is_zipfile(tmp):
        print("скачался не jar — оставляю как есть")
        os.remove(tmp)
        return 0

    name = plugin_name(tmp)
    if a.expect_name and name != a.expect_name:
        print(f"внутри plugin.yml имя {name!r}, ждали {a.expect_name!r} — оставляю как есть")
        os.remove(tmp)
        return 0

    backup = os.path.join(os.path.dirname(dst), "_backup")
    os.makedirs(backup, exist_ok=True)
    old = os.path.join(backup, os.path.basename(dst))
    if not os.path.exists(old):
        shutil.copy2(dst, old)
    os.replace(tmp, dst)
    print(f"заменён {a.file} на официальный ({os.path.getsize(dst)} байт, plugin.yml: {name}), "
          f"старый в plugins/_backup/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
