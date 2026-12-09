#!/usr/bin/env python3
"""Упаковать сервер в zip: без логов, кэшей и скачанных библиотек."""
import os
import sys
import zipfile

SKIP_DIRS = {"logs", "cache", "libraries", ".git", "_old", "_updates"}
SKIP_EXT = (".log",)


def main():
    root, out = sys.argv[1], sys.argv[2]
    n = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in SKIP_DIRS]
            for f in fn:
                if f.endswith(SKIP_EXT):
                    continue
                p = os.path.join(dp, f)
                z.write(p, os.path.join("EnderWorld", os.path.relpath(p, root)))
                n += 1
    print(f"архив: {out} · {os.path.getsize(out)} байт · файлов {n}")


if __name__ == "__main__":
    main()
