#!/usr/bin/env python3
"""Pure-python bsdiff patch applier (Colin Percival / Matthew Endsley format).

Paperclip ships the server as `BSDIFF40` (bz2-compressed control + diff blocks).
This avoids needing libbz2 C headers or a bsdiff binary on the runner.

Usage: bspatch.py <old> <new> <patch>
"""
import bz2
import struct
import sys


def offtin(buf, pos):
    """bsdiff stores integers as little-endian sign-magnitude (not two's complement)."""
    y = buf[pos + 7] & 0x7F
    for i in range(6, -1, -1):
        y = y * 256 + buf[pos + i]
    return -y if buf[pos + 7] & 0x80 else y


def main():
    if len(sys.argv) < 4:
        print("usage: bspatch.py <old> <new> <patch>")
        return 2
    old_path, new_path, patch_path = sys.argv[1:4]

    with open(patch_path, "rb") as f:
        patch = f.read()
    magic = patch[:8]
    if magic == b"BSDIFF40":
        ctrl_len = offtin(patch, 8)
        diff_len = offtin(patch, 16)
        new_size = offtin(patch, 24)
        hdr = 32
    elif magic.startswith(b"ENDSLEY"):
        ctrl_len = offtin(patch, 8)
        diff_len = offtin(patch, 16)
        new_size = offtin(patch, 24)
        hdr = 32
    else:
        print(f"unknown patch magic: {magic!r}")
        return 1

    ctrl = bz2.decompress(patch[hdr:hdr + ctrl_len])
    diff = bz2.decompress(patch[hdr + ctrl_len:hdr + ctrl_len + diff_len])
    # BSDIFF40: третий блок "extra" — остаток файла после diff, из него берётся copy
    extra = bz2.decompress(patch[hdr + ctrl_len + diff_len:])

    with open(old_path, "rb") as f:
        old = f.read()

    out = bytearray()
    oldpos = ci = di = ei = 0
    while len(out) < new_size:
        if ci + 24 > len(ctrl):
            print(f"control block exhausted at {len(out)}/{new_size}")
            break
        add_len = offtin(ctrl, ci)
        copy_len = offtin(ctrl, ci + 8)
        seek = offtin(ctrl, ci + 16)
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
            out += extra[ei:ei + copy_len]
            ei += copy_len
            oldpos += copy_len
        oldpos += seek

    with open(new_path, "wb") as f:
        f.write(out[:new_size])
    with open(new_path, "rb") as f:
        head = f.read(4)
    print(f"patched: {old_path} + {patch_path} -> {new_path} "
          f"({min(len(out), new_size)} of {new_size} bytes, head={head!r})")
    return 0 if len(out) >= new_size and head == b"PK\x03\x04" else 1


if __name__ == "__main__":
    sys.exit(main())
