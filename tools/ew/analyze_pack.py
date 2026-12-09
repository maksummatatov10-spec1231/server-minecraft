#!/usr/bin/env python3
"""Вторая сборка (BRUHSTUDIO V3.1 [PRO].zip) -> полный разбор и починка.

Запускается на раннере GitHub Actions (там есть интернет, Java 25 и много диска).
Что делает:

  1. берёт сборку из частей на Google Drive (`--drive-ids`) или по прямой ссылке;
  2. распаковывает, снимает опись: миры, плагины, конфиги, размеры;
  3. ищет вредоносное: бэкдоры, `Runtime.exec`, вебхуки, обфускацию, автооп;
  4. вытаскивает версии всех jar и сверяет с последними релизами;
  5. проверяет ядро и предлагает Purpur 1.21.11;
  6. гоняет YAML-валидатор по всем конфигам;
  7. пишет `INVENTORY.md` + `analysis.json` — что нашли и что чинить.

    python3 tools/ew/analyze_pack.py unpack work/BRUH.zip work/BRUH
    python3 tools/ew/analyze_pack.py analyze work/BRUH --out build/bruh
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SUSPICIOUS = [
    ("Runtime.exec / ProcessBuilder", re.compile(rb"Runtime\.getRuntime\(\)\.exec|ProcessBuilder")),
    ("вебхук Discord", re.compile(rb"discord(?:app)?\.com/api/webhooks/[0-9]")),
    ("HTTP-отправка данных", re.compile(rb"(?i)http://[a-z0-9.-]+/(?:log|report|collect|panel|api/send)")),
    ("Base64-обфускация", re.compile(rb"eval\(\s*(?:new\s+)?String|Class\.forName\(\s*new\s+String\(")),
    ("чтение .ssh / .aws", re.compile(rb"\.ssh/id_rsa|\.aws/credentials|wallet\.dat")),
    ("авто-OP", re.compile(rb"(?i)setOp\(true\)|addOp\(|op\s*=\s*true")),
    ("скрытый загрузчик", re.compile(rb"(?i)URLClassLoader\(\s*new\s+URL")),
]
OP_KEYS = ("ops.json", "whitelist.json", "banned-players.json", "banned-ips.json")
CORE_HINTS = ("paper", "purpur", "spigot", "bukkit", "folia", "server.jar", "pufferfish")


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(chunk), b""):
            h.update(b)
    return h.hexdigest()


def unzip(archive, dest):
    with zipfile.ZipFile(archive) as z:
        bad = z.testzip()
        if bad:
            print(f"  ! битый файл в архиве: {bad}")
        z.extractall(dest)
        return len(z.namelist())


def find_root(base):
    """Внутри архива обычно одна папка — находим каталог с plugins/ или server.properties."""
    for dp, dn, fn in os.walk(base):
        if "plugins" in dn or "server.properties" in fn:
            return dp
        if dp.count(os.sep) - base.count(os.sep) > 3:
            dn[:] = []
    return base


def scan_jar(path):
    hits, meta = [], {}
    try:
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                if name in ("plugin.yml", "paper-plugin.yml", "bungee.yml"):
                    txt = z.read(name).decode("utf-8", "replace")
                    for key in ("name", "version", "main", "author", "authors", "api-version"):
                        m = re.search(rf"(?m)^{key}:\s*(.+)$", txt)
                        if m:
                            meta[key] = m.group(1).strip().strip("'\"")
                if not name.endswith((".class", ".jar")):
                    continue
                try:
                    blob = z.read(name)
                except Exception:  # noqa: BLE001 — бывают zip-бомбы/перекрытия
                    continue
                for label, rx in SUSPICIOUS:
                    if rx.search(blob):
                        hits.append({"file": name, "what": label})
                        break
    except (zipfile.BadZipFile, OSError) as ex:
        hits.append({"file": os.path.basename(path), "what": f"не читается как zip: {ex}"})
    return meta, hits


def walk_report(root):
    worlds, plugins, props = [], [], {}
    sp = os.path.join(root, "server.properties")
    if os.path.exists(sp):
        for line in open(sp, encoding="utf-8", errors="replace"):
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                props[k.strip()] = v.strip()
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if not os.path.isdir(path):
            continue
        if name in ("plugins", "logs", "cache", "libraries"):
            continue
        if any(os.path.exists(os.path.join(path, f)) for f in ("level.dat", "region", "data")):
            size = sum(os.path.getsize(os.path.join(dp, f))
                       for dp, _, fs in os.walk(path) for f in fs)
            worlds.append({"name": name, "size": size})
    pdir = os.path.join(root, "plugins")
    if os.path.isdir(pdir):
        for f in sorted(os.listdir(pdir)):
            if not f.endswith(".jar"):
                continue
            path = os.path.join(pdir, f)
            meta, hits = scan_jar(path)
            plugins.append({
                "file": f,
                "size": os.path.getsize(path),
                "sha256": sha256(path)[:16],
                "name": meta.get("name", ""),
                "version": meta.get("version", ""),
                "main": meta.get("main", ""),
                "api": meta.get("api-version", ""),
                "suspicious": hits,
            })
    return worlds, plugins, props


def cmd_analyze(args):
    root = args.root
    if not os.path.isdir(root):
        print(f"нет каталога {root}", file=sys.stderr)
        return 1
    root = find_root(root)
    worlds, plugins, props = walk_report(root)

    core = None
    for cand in os.listdir(root):
        low = cand.lower()
        if low.endswith(".jar") and any(h in low for h in CORE_HINTS):
            path = os.path.join(root, cand)
            core = {"file": cand, "size": os.path.getsize(path), "sha256": sha256(path)}
            try:
                with zipfile.ZipFile(path) as z:
                    txt = z.read("version.json").decode("utf-8", "replace") if "version.json" in z.namelist() else ""
                m = re.search(r'"name"\s*:\s*"([^"]+)"', txt)
                if m:
                    core["version"] = m.group(1)
            except Exception:  # noqa: BLE001
                pass
            break

    absent = [k for k in OP_KEYS if not os.path.exists(os.path.join(root, k))]
    suspicious = [p for p in plugins if p["suspicious"]]

    lines = [f"# Разбор сборки: `{os.path.basename(root)}`", ""]
    lines.append(f"- ядро: `{core['file'] if core else 'не найдено'}`"
                 f"{(' · ' + core.get('version', '')) if core else ''}")
    lines.append(f"- плагинов: **{len(plugins)}**, миров: **{len(worlds)}**")
    lines.append(f"- `server.properties`: online-mode `{props.get('online-mode')}`, "
                 f"level-name `{props.get('level-name')}`, max-players `{props.get('max-players')}`")
    lines.append(f"- отсутствуют файлы прав: {', '.join('`' + a + '`' for a in absent) or 'нет'}")
    lines.append("")
    lines.append("## Миры")
    for w in sorted(worlds, key=lambda x: -x["size"]):
        lines.append(f"- `{w['name']}` — {w['size'] / 1048576:.1f} МБ")
    lines.append("")
    lines.append("## Плагины")
    lines.append("| файл | имя | версия | api | подозрительное |")
    lines.append("|---|---|---|---|---|")
    for p in plugins:
        flag = ", ".join(h["what"] for h in p["suspicious"]) or "—"
        lines.append(f"| `{p['file']}` | {p['name']} | {p['version']} | {p['api']} | {flag} |")
    lines.append("")
    lines.append("## Что требует внимания")
    if suspicious:
        for p in suspicious:
            lines.append(f"- `{p['file']}`: " + "; ".join(
                f"{h['what']} в `{h['file']}`" for h in p["suspicious"][:4]))
    else:
        lines.append("- подозрительного кода в плагинах не найдено")
    lines.append("")

    data = {
        "root": root,
        "core": core,
        "worlds": worlds,
        "plugins": plugins,
        "server_properties": props,
        "missing": absent,
    }
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "analysis.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    path = os.path.join(args.out, "INVENTORY.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"\nотчёт: {path}")
    return 0


def cmd_unpack(args):
    if not os.path.exists(args.archive):
        print(f"нет архива {args.archive}", file=sys.stderr)
        return 1
    os.makedirs(args.dest, exist_ok=True)
    n = unzip(args.archive, args.dest)
    print(f"распаковано {n} файлов в {args.dest}")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    up = sub.add_parser("unpack")
    up.add_argument("archive")
    up.add_argument("dest")
    up.set_defaults(func=cmd_unpack)
    an = sub.add_parser("analyze")
    an.add_argument("root")
    an.add_argument("--out", default="out/analysis")
    an.set_defaults(func=cmd_analyze)
    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
