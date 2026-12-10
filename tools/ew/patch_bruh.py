#!/usr/bin/env python3
"""Правка конфигов второй сборки: только точечные, безопасные изменения.

    python3 tools/ew/patch_bruh.py <корень сборки> [--apply] [--out отчёт.md]

Без `--apply` показывает, что будет изменено. Каждое изменение — замена одного
ключа в одном файле; комментарии, порядок строк и кодировка сохраняются.
Мёртвые папки плагинов (конфиг есть, jar нет) удаляются только с `--apply`.
"""
from __future__ import annotations

import argparse
import glob
import os
import re
import shutil
import sys

# (файл, ключ, было, стало, причина)
PROPS = [
    ("server.properties", "allow-flight", "true", "false",
     "разрешает полёт без плагина — чистый чит-вектор"),
    ("server.properties", "pause-when-empty-seconds", "-1", "0",
     "пауза пустого сервера вешает вход игрока (Timed out через 30 с)"),
    ("server.properties", "sync-chunk-writes", "true", "false",
     "синхронная запись чанков бьёт по TPS, Paper рекомендует false"),
    ("server.properties", "difficulty", "easy", "hard",
     "на выживании easy делает мобов безобидными"),
    ("server.properties", "spawn-protection", "16", "0",
     "защиту спавна держат WorldGuard/BruhFunRegions, а не ванильный радиус"),
]

# ключи в YAML правим текстом: так не теряются комментарии и порядок
YAML = [
    ("bukkit.yml", r"(?m)^  deprecated-verbose:.*$", "  deprecated-verbose: false",
     "убирает предупреждения о старых плагинах в консоли"),
    ("bukkit.yml", r"(?m)^  connection-throttle:.*$", "  connection-throttle: 4000",
     "-1 отключает защиту от флуда подключениями"),
]

# папки, для которых нет jar'а: конфиг остался от удалённого плагина
# папки плагинов, которых в сборке нет. bStats и spark НЕ удаляем: spark встроен в ядро,
# а config.yml bStats создаёт fix_bruh.py — иначе он же его и стирал
DEAD = ["AutoRestar", "ConditionalEvents", "MyCommand", "RoseGarden"]


def find_plugins_dir(root: str) -> str | None:
    for d in glob.glob(os.path.join(root, "plugins")) + glob.glob(os.path.join(root, "*/plugins")):
        if os.path.isdir(d):
            return d
    return None


def patch_props(path: str, key: str, old: str, new: str) -> str | None:
    text = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(rf"(?m)^{re.escape(key)}=.*$", text)
    if not m:
        return None
    if m.group(0) == f"{key}={new}":
        return None
    before = m.group(0)
    open(path, "w", encoding="utf-8").write(text[:m.start()] + f"{key}={new}" + text[m.end():])
    return f"`{key}`: {before.split('=', 1)[1]} → {new}"


def patch_yaml(path: str, pattern: str, repl: str) -> str | None:
    text = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(pattern, text)
    if not m or m.group(0).strip() == repl.strip():
        return None
    before = m.group(0).strip()
    open(path, "w", encoding="utf-8").write(text[:m.start()] + repl + text[m.end():])
    return f"{before} → {repl.strip()}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)

    root = a.root
    if not os.path.isdir(root):
        print(f"нет такой папки: {root}", file=sys.stderr)
        return 2
    if not os.path.exists(os.path.join(root, "server.properties")):
        for d in os.listdir(root):
            cand = os.path.join(root, d)
            if os.path.isdir(cand) and os.path.exists(os.path.join(cand, "server.properties")):
                root = cand
                break

    done: list[str] = []
    for rel, key, old, new, why in PROPS:
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            continue
        if a.apply:
            r = patch_props(p, key, old, new)
        else:
            text = open(p, encoding="utf-8", errors="replace").read()
            r = f"`{key}`: {old} → {new}" if re.search(rf"(?m)^{re.escape(key)}={re.escape(old)}$", text) else None
        if r:
            done.append(f"- `{rel}` {r} — {why}")

    for rel, pattern, repl, why in YAML:
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            continue
        if a.apply:
            r = patch_yaml(p, pattern, repl)
        else:
            text = open(p, encoding="utf-8", errors="replace").read()
            m = re.search(pattern, text)
            r = f"{m.group(0).strip()} → {repl.strip()}" if m and m.group(0).strip() != repl.strip() else None
        if r:
            done.append(f"- `{rel}` {r} — {why}")

    plug = find_plugins_dir(root)
    dead = []
    if plug:
        for name in DEAD:
            d = os.path.join(plug, name)
            if os.path.isdir(d):
                dead.append(name)
                if a.apply:
                    shutil.rmtree(d, ignore_errors=True)

    lines = ["# Правки конфигов второй сборки", ""]
    lines += done or ["- правок нет: значения уже верные"]
    if dead:
        lines += ["", "## Удалены папки без плагина", ""]
        lines += [f"- `plugins/{n}` — конфиг от плагина, которого нет в сборке" for n in dead]
    report = "\n".join(lines)
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
        open(a.out, "w", encoding="utf-8").write(report + "\n")
    print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
