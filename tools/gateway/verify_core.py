#!/usr/bin/env python3
"""Verify a freshly patched server jar against Paperclip's patches.list.

patches.list columns: kind, source-sha256, patch-sha256, output-sha256, names...

Usage: verify_core.py <paperclip.jar> <vanilla.jar> <patched.jar>
"""
import hashlib
import sys
import zipfile


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    clip, vanilla, patched = sys.argv[1:4]
    with zipfile.ZipFile(clip) as z:
        cols = z.read("META-INF/patches.list").decode().splitlines()[0].split("\t")
    src_exp, patch_exp, out_exp = cols[1], cols[2], cols[3]
    src_got, out_got = sha256(vanilla), sha256(patched)
    ok = True
    for label, exp, got in (("source", src_exp, src_got), ("output", out_exp, out_got)):
        status = "MATCH" if exp == got else "MISMATCH"
        if exp != got:
            ok = False
        print(f"{label:7} expected {exp}")
        print(f"        got      {got}  {status}")
    try:
        with zipfile.ZipFile(patched) as t:
            bad = t.testzip()
            print(f"zip entries: {len(t.namelist())}, first bad entry: {bad}")
    except Exception as exc:  # noqa: BLE001
        ok = False
        print(f"ZIP BROKEN: {exc}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
