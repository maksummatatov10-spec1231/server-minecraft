#!/usr/bin/env python3
"""Полная опись сборки: каждый jar, каждый конфиг, каждый бренд-стринг.

Читает распакованную сборку (корень, где лежат plugins/ и server.properties)
и печатает Markdown-таблицу. Ничего не меняет — только чтение.

Usage: inventory.py <server-root> [out.md]
"""
import hashlib
import io
import os
import re
import sys
import zipfile

# ---------------------------------------------------------------- helpers


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def human(n):
    for unit in ("Б", "КБ", "МБ", "ГБ"):
        if n < 1024 or unit == "ГБ":
            return f"{n:.0f} {unit}" if unit == "Б" else f"{n:.1f} {unit}"
        n /= 1024


PLUGIN_YML_LINE = re.compile(r"^(?P<key>[A-Za-z0-9_-]+)\s*:\s*(?P<val>.+?)\s*$")


def read_plugin_yml(jar):
    """Достаём plugin.yml/paper-plugin.yml простым парсером (без PyYAML)."""
    info = {}
    try:
        with zipfile.ZipFile(jar) as z:
            name = None
            for cand in ("plugin.yml", "paper-plugin.yml", "bungee.yml"):
                if cand in z.namelist():
                    name = cand
                    break
            if not name:
                return None
            raw = z.read(name).decode("utf-8", "replace")
    except (zipfile.BadZipFile, OSError):
        return {"broken": True}
    for line in raw.splitlines():
        if not line or line[0] in " \t#-":
            continue
        m = PLUGIN_YML_LINE.match(line)
        if not m:
            continue
        key = m.group("key").lower()
        if key in ("name", "version", "main", "api-version", "author",
                   "authors", "description", "website", "depend", "softdepend"):
            info[key] = m.group("val").strip("'\"")
    # commands: считаем ключи внутри блока commands:
    in_cmds = False
    cmds = 0
    for line in raw.splitlines():
        if re.match(r"^commands\s*:", line):
            in_cmds = True
            continue
        if in_cmds:
            if line and not line.startswith((" ", "\t")):
                in_cmds = False
            elif re.match(r"^  [A-Za-z0-9_-]+\s*:", line):
                cmds += 1
    info["commands"] = cmds
    return info


def jar_classes(jar):
    try:
        with zipfile.ZipFile(jar) as z:
            names = z.namelist()
    except (zipfile.BadZipFile, OSError):
        return 0, True
    return sum(1 for n in names if n.endswith(".class")), False


# ---------------------------------------------------------------- scans

BRANDS = [
    ("LunacyStudio", re.compile(r"LunacyStudio", re.I)),
    ("Lunacy Studio", re.compile(r"Lunacy\s*Studio", re.I)),
    ("t.me/lunacy_studio", re.compile(r"lunacy_studio", re.I)),
    ("Анархия", re.compile(r"Анархи[яию]", re.I)),
    ("ВашСервер", re.compile(r"ВашСервер", re.I)),
    ("Лунар", re.compile(r"Лунар", re.I)),
    ("Lunar", re.compile(r"\bLunar\b")),
]


def scan_branding(root):
    rows = []
    for dp, dn, fn in os.walk(root):
        for f in fn:
            p = os.path.join(dp, f)
            if os.path.getsize(p) > 4 << 20:
                continue
            try:
                text = open(p, encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            hits = {label: len(rx.findall(text)) for label, rx in BRANDS}
            if sum(hits.values()):
                rows.append((os.path.relpath(p, root), hits))
    return rows


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    out_path = sys.argv[2] if len(sys.argv) > 2 else None
    pl = os.path.join(root, "plugins")
    lines = []
    w = lines.append

    jars = sorted(f for f in os.listdir(pl) if f.endswith(".jar"))
    w(f"# Опись сборки\n")
    w(f"Корень: `{os.path.abspath(root)}`\n")
    w(f"## Плагины ({len(jars)} jar)\n")
    w("| # | Файл | Имя / версия | api | Классов | Размер | sha256 |")
    w("|---|---|---|---|---|---|---|")
    total = 0
    no_yml = []
    for i, f in enumerate(jars, 1):
        p = os.path.join(pl, f)
        size = os.path.getsize(p)
        total += size
        info = read_plugin_yml(p) or {}
        cls, broken = jar_classes(p)
        if not info:
            no_yml.append(f)
            name = "— (нет plugin.yml)"
        else:
            name = f"{info.get('name', '?')} {info.get('version', '?')}"
        w(f"| {i} | `{f}` | {name} | {info.get('api-version', '—')} | {cls} | "
          f"{human(size)} | `{sha256(p)[:16]}…` |")
    w(f"\nВсего jar: **{len(jars)}**, объём **{human(total)}**. "
      f"Без plugin.yml: {len(no_yml)}\n")

    # конфиги по плагинам
    w("## Папки данных\n")
    w("| Папка | Файлов | Объём |")
    w("|---|---|---|")
    dirs = sorted(d for d in os.listdir(pl) if os.path.isdir(os.path.join(pl, d)))
    for d in dirs:
        dp = os.path.join(pl, d)
        n = sum(len(f) for _, _, f in os.walk(dp))
        sz = sum(os.path.getsize(os.path.join(a, f))
                 for a, _, fs in os.walk(dp) for f in fs)
        w(f"| `{d}` | {n} | {human(sz)} |")
    java_only = [d for d in dirs
                 if not any(j.lower().startswith(d.lower()[:5]) for j in jars)]
    w(f"\nПапок: {len(dirs)}. Без «своего» jar рядом (библиотеки/кэш): "
      f"{', '.join(java_only) if java_only else '—'}\n")

    # брендинг
    w("## Где встречается бренд\n")
    rows = scan_branding(pl)
    w(f"Файлов с упоминаниями: **{len(rows)}**\n")
    w("| Файл | " + " | ".join(b[0] for b in BRANDS) + " |")
    w("|---|" + "---|" * len(BRANDS))
    for rel, hits in sorted(rows):
        w(f"| `{rel}` | " + " | ".join(str(hits[b[0]]) for b in BRANDS) + " |")

    text = "\n".join(lines) + "\n"
    if out_path:
        open(out_path, "w", encoding="utf-8").write(text)
        print(f"written {out_path} ({len(text)} bytes, {len(lines)} lines)")
    else:
        print(text)


if __name__ == "__main__":
    main()
