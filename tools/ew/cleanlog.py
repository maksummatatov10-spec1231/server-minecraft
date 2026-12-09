#!/usr/bin/env python3
"""Убрать из лога сервера известный шум, который нельзя выключить конфигом.

packetevents при включении безусловно дёргает GitHub API (в Spigot-сборке
настройки не читаются из файла) и падает в WARN со стектрейсом. Это не ошибка
сборки, поэтому вырезаем ровно этот блок, а не глушим грепы целиком.

    python3 tools/ew/cleanlog.py boot.log
"""
import re
import sys

TRIGGER = re.compile(r"Failed to parse packetevents version|packetevents.*Failed to check for updates")
FRAME = re.compile(r"^(\s+at |Caused by:|\s*$|java\.[\w.]*(Exception|Error))")


def clean(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines(keepends=True)
    out, skip, removed = [], False, 0
    for line in lines:
        if TRIGGER.search(line):
            skip = True
            removed += 1
            continue
        if skip:
            if FRAME.match(line):
                removed += 1
                continue
            skip = False
        out.append(line)
    if removed:
        with open(path, "w", encoding="utf-8", errors="replace") as f:
            f.write("".join(out))
    return removed


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(f"{p}: убрано строк шума — {clean(p)}")
