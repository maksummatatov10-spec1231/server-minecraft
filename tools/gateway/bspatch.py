#!/usr/bin/env python3
"""Pure-python bsdiff patch applier (Colin Percival / Matthew Endsley format).

Paperclip ships the server as `BSDIFF40` (bz2-compressed control + diff blocks).
This avoids needing libbz2 C headers or a bsdiff binary on the runner.

Usage: bspatch.py <old> <new> <patch>
"""
import bz2
import struct
import sys


def off_in(buf, pos, size):
    return int.from_bytes(buf[pos:pos + size], "little", signed=True)


def main():
    if len(sys.argv) < 4:
        print("usage: bspatch.py <old> <new> <patch>")
        return 2
    old_path, new_path, patch_path = sys.argv[1:4]

    with open(patch_path, "rb") as f:
        patch = f.read()
    magic = patch[:8]
    if magic == b"BSDIFF40":
        ctrl_len = off_in(patch, 8, 8)
        diff_len = off_in(patch, 16, 8)
        new_size = off_in(patch, 24, 8)
        hdr = 32
    elif magic.startswith(b"ENDSLEY"):
        ctrl_len = off_in(patch, 8, 8)
        diff_len = off_in(patch, 16, 8)
        new_size = off_in(patch, 24, 8)
        hdr = 32
    else:
        print(f"unknown patch magic: {magic!r}")
        return 1

    ctrl = bz2.decompress(patch[hdr:hdr + ctrl_len])
    diff = bz2.decompress(patch[hdr + ctrl_len:hdr + ctrl_len + diff_len])

    with open(old_path, "rb") as f:
        old = f.read()

    out = bytearray()
    oldpos = ci = di = 0
    while len(out) < new_size:
        if ci + 24 > len(ctrl):
            print(f"control block exhausted at {len(out)}/{new_size}")
            break
        add_len, copy_len, seek = struct.unpack("<qqq", ctrl[ci:ci + 24])
        ci += 24
        if add_len < 0:
            print("corrupt control block")
            return 1
        chunk = bytearray(diff[di:di + add_len])
        di += add_len
        for i in range(len(chunk)):
            op = oldpos + i
            if 0 <= op < len(old):
                chunk[i] = (chunk[i] + old[op]) & 0xFF
        out += chunk
        oldpos += add_len
        if copy_len:
            out += diff[di:di + copy_len]
            di += copy_len
            oldpos += copy_len
        oldpos += seek

    with open(new_path, "wb") as f:
        f.write(out[:new_size])
    print(f"patched: {old_path} + {patch_path} -> {new_path} "
          f"({len(out[:new_size])} of {new_size} bytes)")
    return 0 if len(out) >= new_size else 1


if __name__ == "__main__":
    sys.exit(main())
