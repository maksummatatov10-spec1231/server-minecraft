#!/usr/bin/env python3
"""Make the branding stick by patching the server jar itself.

A lot of a Minecraft server's visible text does not come from plugin configs:
the default MOTD fallback, "A Minecraft Server", the online/offline kick texts,
and every default message Paper ships live inside the game jar. Editing configs
alone leaves the old name in those strings, so we rewrite them in place.

The jar is a Mojang bundler: the real game classes sit in a nested jar under
META-INF/versions/. We rewrite equal-length strings inside nested .class files
(a fixed-length replacement keeps the constant-pool offsets valid, so we never
have to recompute anything).

Usage: rebrand_core.py <input.jar> <output.jar>
"""
import io
import os
import sys
import zipfile

# brand replacements; both sides MUST have the same byte length (UTF-8)
REPLACEMENTS = [
    (b"LunacyStudio", b"EnderWorld.."),   # 12 -> 12
    (b"Lunacy Studio", b"EnderWorld..."),
    (b"lunacy_studio", b"enderworld___"),  # 13 -> 13
    (b"A Minecraft Server", b"An EnderWorld Srv"),  # 18 -> 18
]

BRAND = "EnderWorld"


def patch_bytes(data):
    hits = 0
    for old, new in REPLACEMENTS:
        if len(old) != len(new):
            raise SystemExit(f"length mismatch: {old!r} -> {new!r}")
        if old in data:
            hits += data.count(old)
            data = data.replace(old, new)
    return data, hits


def main():
    if len(sys.argv) < 3:
        print("usage: rebrand_core.py <in.jar> <out.jar>")
        return 2
    src, dst = sys.argv[1], sys.argv[2]
    total = 0
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.endswith(".class") or item.filename.endswith(".json"):
                data, n = patch_bytes(data)
                total += n
            zout.writestr(item, data)
    print(f"patched nested files: {total} replacements; wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
