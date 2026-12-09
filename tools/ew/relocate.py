#!/usr/bin/env python3
"""Перенос пакетов внутри .class (как maven-shade): переименование в constant pool.

    python3 tools/ew/relocate.py old/pkg new/pkg src.jar dst.jar [--only path/prefix]

Нужно, когда плагин ждёт классы по «своему» имени пакета (автор зашейдил библиотеку
при сборке, а в релиз она не попала). Переписываются только строки constant pool —
этого достаточно, байткод ссылается на классы по индексам.
"""
from __future__ import annotations

import sys
import zipfile

TAGS_SIZE = {7: 2, 8: 2, 16: 2, 19: 2, 20: 2, 15: 3, 3: 4, 4: 4, 9: 4, 10: 4, 11: 4,
             12: 4, 17: 4, 18: 4, 5: 8, 6: 8}


def rewrite_class(data: bytes, old: bytes, new: bytes) -> bytes:
    if data[:4] != b"\xca\xfe\xba\xbe":
        return data
    count = int.from_bytes(data[8:10], "big")
    out = bytearray(data[:10])
    i = 10
    n = 1
    while n < count:
        tag = data[i]
        out.append(tag)
        if tag == 1:  # UTF8
            ln = int.from_bytes(data[i + 1:i + 3], "big")
            text = data[i + 3:i + 3 + ln].replace(old, new)
            out += len(text).to_bytes(2, "big") + text
            i += 3 + ln
        elif tag in TAGS_SIZE:
            size = TAGS_SIZE[tag]
            out += data[i + 1:i + 1 + size]
            i += 1 + size
            if tag in (5, 6):  # long/double занимают два слота
                n += 1
        else:
            raise ValueError(f"неизвестный тег constant pool: {tag}")
        n += 1
    out += data[i:].replace(old, new)
    return bytes(out)


def main(argv=None) -> int:
    argv = argv or sys.argv[1:]
    if len(argv) < 4:
        print(__doc__)
        return 2
    old, new, src, dst = argv[0], argv[1], argv[2], argv[3]
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1]
    ob, nb = old.encode(), new.encode()
    op = old.replace("/", ".")
    n = 0
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for it in zin.infolist():
            data = zin.read(it.filename)
            name = it.filename
            if only and not name.startswith(only):
                continue
            if name.endswith(".class"):
                name = name.replace(old, new)
                data = rewrite_class(data, ob, nb)
                n += 1
            elif name.endswith((".properties", ".xml", ".MF", ".txt")):
                data = data.replace(ob, nb).replace(op.encode(), nb.replace(b"/", b"."))
            zout.writestr(name, data)
    print(f"перенесено классов: {n} → {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
