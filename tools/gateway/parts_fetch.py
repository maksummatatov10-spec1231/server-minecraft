#!/usr/bin/env python3
"""Скачивает файлы из публичной папки Drive по именам (без gdown)."""
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

def varint(n):
    out = b""
    while True:
        b = n & 0x7F
        n >>= 7
        out += bytes([b | (0x80 if n else 0)])
        if not n:
            return out

def proto_string(field, val):
    b = val.encode()
    return varint(field << 3 | 2) + varint(len(b)) + b

def main():
    folder = sys.argv[1]
    want = sys.argv[2:]
    payload = proto_string(1, folder) + proto_string(9, "*")
    url = ("https://clients6.google.com/drive/v2beta/files?key=AIzaSyC1qbk75NzWBvSaDh6KnsjjA9pIrP4lYIE")
    req = urllib.request.Request(url, data=payload,
        headers={"Content-Type": "application/x-protobuf",
                 "X-Goog-Api-Client": "drivedroid"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    print("protobuf bytes:", len(raw))
    found = {}
    for w in want:
        idx = raw.find(w.encode())
        print(f"  {w}: {'найден' if idx >= 0 else 'НЕТ'} в ответе")
        found[w] = idx
    return 0

if __name__ == "__main__":
    sys.exit(main())
