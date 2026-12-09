#!/usr/bin/env python3
"""Identify a Minecraft server bundle by reading its metadata, without launching it.

Paper/Purpur ships as a Mojang "bundler" jar: META-INF/versions.list,
META-INF/libraries.list, version.json, patch.properties. That is enough to name
the fork, the commit and the exact game version.

Usage: identify_core.py <path/to/server.jar>
"""
import json
import re
import sys
import zipfile

KEYS = ("patch.properties", "version.json", "META-INF/versions.list",
        "META-INF/libraries.list", "META-INF/MANIFEST.MF", "META-INF/download-context")


def main():
    if len(sys.argv) < 2:
        print("usage: identify_core.py <jar>")
        return 2
    path = sys.argv[1]
    print(f"file: {path}")
    try:
        with zipfile.ZipFile(path) as zf:
            names = zf.namelist()
            print(f"entries: {len(names)}")
            for key in KEYS:
                if key not in names:
                    continue
                raw = zf.read(key)
                text = raw.decode("utf-8", "replace")
                print(f"\n--- {key} ---")
                if key.endswith(".list"):
                    for line in text.splitlines()[:6]:
                        print("   ", line[:300])
                else:
                    print(text[:2000])

            # ищем строки, по которым видно форк и коммит
            hits = set()
            for n in names:
                if not n.endswith(".class"):
                    continue
                if n.startswith(("io/papermc/", "org/purpurmc/", "org/bukkit/", "net/minecraft/")):
                    hits.add(n.split("/")[0] + "/" + n.split("/")[1])
            print("\n--- top-level packages (first 25) ---")
            for h in sorted(hits)[:25]:
                print("   ", h)

            pat = re.compile(rb"(purpur|paper|folia|pufferfish|spigot)[a-z.\-]{0,40}"
                             rb"|1\.21\.\d{1,2}|26\.\d(\.\d)?", re.I)
            found = set()
            for n in [x for x in names if x.endswith((".properties", ".json", ".MF", ".txt"))]:
                if n.startswith("META-INF/maven/"):
                    continue
                try:
                    data = zf.read(n)
                except Exception:  # noqa: BLE001
                    continue
                for m in pat.finditer(data):
                    found.add(m.group(0).decode("latin-1").lower())
            print("\n--- version/fork tokens ---")
            print("   ", ", ".join(sorted(found)[:40]))
    except zipfile.BadZipFile:
        print("not a zip — probably a plain jar, checking manifest only")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
