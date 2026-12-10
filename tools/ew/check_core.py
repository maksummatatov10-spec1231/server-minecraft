#!/usr/bin/env python3
"""Сверка ядра Purpur с эталонным md5 из API (или известным значением)."""
import hashlib
import json
import sys
import urllib.request

FALLBACK = "b8d5402ef8e38bf60cabc6eeddb3fa18"


def main():
    jar = sys.argv[1]
    want = FALLBACK
    try:
        req = urllib.request.Request("https://api.purpurmc.org/v2/purpur/1.21.11/latest",
                                     headers={"User-Agent": "EnderWorld/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            want = json.load(r).get("md5") or FALLBACK
    except Exception as exc:                      # noqa: BLE001
        print(f"API Purpur недоступен ({exc}), берём известный md5")
    h = hashlib.md5()
    with open(jar, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    got = h.hexdigest()
    ok = got == want
    print(f"ядро md5: {got} {'==' if ok else '!='} эталон {want}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
