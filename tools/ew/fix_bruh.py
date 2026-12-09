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

# модуль BruhFunUtils, которому нужна отсутствующая в сборке библиотека
UTILS_DISABLE = ("plugins/BruhFunUtils/config.yml", "stashfortune",
                 "модуль требует приватную библиотеку Hikari, которой нет в сборке")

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

    # модуль stashfortune: без библиотеки он падает при каждом старте
    rel, mod, why = UTILS_DISABLE
    p = os.path.join(root, rel)
    if os.path.exists(p):
        text0 = open(p, encoding="utf-8", errors="replace").read()
        if re.search(rf"(?m)^\s+{mod}:\s*true\s*$", text0):
            log.append(f"- `{rel}` `{mod}: true → false` — {why}")
            if a.apply:
                text0 = re.sub(rf"(?m)^(\s+){mod}:\s*true\s*$", rf"\g<1>{mod}: false", text0)
                open(p, "w", encoding="utf-8").write(text0)
        elif not re.search(rf"(?m)^\s+{mod}:", text0) and re.search(r"(?m)^modules:\s*$", text0):
            log.append(f"- `{rel}` добавлен `{mod}: false` — {why}")
            if a.apply:
                text0 = re.sub(r"(?m)^(modules:\s*)$", rf"\1\n  {mod}: false", text0, count=1)
                open(p, "w", encoding="utf-8").write(text0)

    # Essentials падает на алиасах отключённых команд (Index -1 out of bounds)
    p = os.path.join(root, "plugins/Essentials/config.yml")
    if os.path.exists(p):
        text0 = open(p, encoding="utf-8", errors="replace").read()
        m = re.search(r"(?m)^disabled-commands:\s*\r?\n((?:\s*-\s*\S+\s*\r?\n)+)", text0)
        if m:
            items = re.findall(r"-\s*(\S+)", m.group(1))
            log.append(f"- `plugins/Essentials/config.yml` disabled-commands {items} → [] — "
                       f"из-за них Essentials падал с Index -1 (алиасы команд)")
            if a.apply:
                text0 = text0[:m.start()] + "disabled-commands: []\n" + text0[m.end():]
                open(p, "w", encoding="utf-8", newline="").write(text0)

    text = "# Правки по логу запуска\n\n" + ("\n".join(log) if log else "- всё уже соответствует")
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
        open(a.out, "w", encoding="utf-8").write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
