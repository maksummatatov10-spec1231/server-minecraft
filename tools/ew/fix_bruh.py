#!/usr/bin/env python3
"""Правки второй сборки по реальному логу запуска (Leaf 1.21.11).

    python3 tools/ew/fix_bruh.py <корень сборки> [--apply]

Помимо `patch_bruh.py` (полёт, TPS, спавн) здесь то, что видно только из лога:
порт 27148, offline-режим, слоты, предупреждение PlugManX.
"""
from __future__ import annotations

import argparse
import os
import re
import sys

WANTED = {
    "server-port": ("27148", "порт, на котором сборка реально запускалась"),
    "online-mode": ("false", "offline-сборка: иначе вход только с лицензией"),
    "server-ip": ("", "слушать все интерфейсы, а не один адрес"),
    "max-players": ("67", "слоты из исходной сборки"),
    "max-tick-time": ("-1", "не убивать сервер Watchdog'ом на долгой загрузке чанков"),
}

YAML_PATCH = [
    ("plugins/PlugManX/config.yml", r"(?m)^showPaperWarning:.*$", "showPaperWarning: false",
     "предупреждение «you're running on paper» в консоли"),
]


def find_root(arg: str) -> str:
    if os.path.exists(os.path.join(arg, "server.properties")):
        return arg
    for d in sorted(os.listdir(arg)):
        cand = os.path.join(arg, d)
        if os.path.isdir(cand) and os.path.exists(os.path.join(cand, "server.properties")):
            return cand
    return arg


def patch_props(path: str, key: str, new: str) -> str | None:
    text = open(path, encoding="utf-8", errors="replace").read()
    line = f"{key}={new}"
    m = re.search(rf"(?m)^{re.escape(key)}=.*$", text)
    if m:
        if m.group(0) == line:
            return None
        before = m.group(0)
        open(path, "w", encoding="utf-8").write(text[:m.start()] + line + text[m.end():])
        return f"{before} → {line}"
    # ключа нет — дописываем в конец
    if not text.endswith("\n"):
        text += "\n"
    open(path, "w", encoding="utf-8").write(text + line + "\n")
    return f"(не было) → {line}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    root = find_root(a.root)
    props = os.path.join(root, "server.properties")
    if not os.path.exists(props):
        print(f"server.properties не найден в {root}", file=sys.stderr)
        return 2

    log: list[str] = []
    for key, (val, why) in WANTED.items():
        if a.apply:
            r = patch_props(props, key, val)
        else:
            text = open(props, encoding="utf-8", errors="replace").read()
            m = re.search(rf"(?m)^{re.escape(key)}=(.*)$", text)
            cur = m.group(1) if m else None
            r = None if cur == val else f"{key}={cur} → {key}={val}"
        if r:
            log.append(f"- `server.properties` {r} — {why}")

    for rel, pattern, repl, why in YAML_PATCH:
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        m = re.search(pattern, text)
        if not m or m.group(0).strip() == repl.strip():
            continue
        log.append(f"- `{rel}` {m.group(0).strip()} → {repl.strip()} — {why}")
        if a.apply:
            open(p, "w", encoding="utf-8").write(text[:m.start()] + repl + text[m.end():])

    text = "# Правки по логу запуска\n\n" + ("\n".join(log) if log else "- всё уже соответствует")
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
        open(a.out, "w", encoding="utf-8").write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
