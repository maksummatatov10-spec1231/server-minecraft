#!/usr/bin/env python3
"""Разрезать большую сборку на части, которые пролезут на Google Drive,
и собрать их обратно (с проверкой sha256).

    # нарезать: 1.6 ГБ -> части по 1 ГБ
    python3 tools/ew/split_archive.py split "BRUHSTUDIO V3.1 [PRO].zip" --part-size 1000M

    # склеить обратно (после скачивания частей)
    python3 tools/ew/split_archive.py join parts/

    # проверить, что части складываются в исходник
    python3 tools/ew/split_archive.py verify parts/ "BRUHSTUDIO V3.1 [PRO].zip"

Части называются <имя>.part001, .part002 …; рядом кладётся <имя>.parts.json
с размером каждой части и sha256 — по нему `join` проверяет целостность.
Google Drive понимает такие файлы как обычные бинарники, поэтому загружать
можно как есть (или предварительно упаковать каждую часть в zip — см. --zip).
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import sys
import zipfile

CHUNK = 8 << 20  # 8 МиБ


def human(n: int) -> str:
    for unit in ("Б", "КБ", "МБ", "ГБ"):
        if n < 1024 or unit == "ГБ":
            return f"{n:.1f} {unit}" if unit != "Б" else f"{n} Б"
        n /= 1024.0
    return str(n)


def parse_size(text: str) -> int:
    text = text.strip().upper().replace(" ", "")
    mult = 1
    for suffix, m in (("GIB", 1 << 30), ("GB", 10**9), ("MIB", 1 << 20), ("MB", 10**6),
                      ("KIB", 1 << 10), ("KB", 10**3), ("G", 1 << 30), ("M", 1 << 20),
                      ("K", 1 << 10)):
        if text.endswith(suffix):
            mult, text = m, text[: -len(suffix)]
            break
    return int(float(text) * mult)


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(CHUNK), b""):
            h.update(chunk)
    return h.hexdigest()


def cmd_split(args) -> int:
    src = args.archive
    if not os.path.exists(src):
        print(f"нет файла: {src}", file=sys.stderr)
        return 1
    size = parse_size(args.part_size)
    total = os.path.getsize(src)
    count = max(1, -(-total // size))  # ceil
    width = max(3, len(str(count)))
    base = os.path.basename(src)
    # по умолчанию складываем части в папку рядом с архивом: <имя>.parts/
    outdir = args.out or os.path.join(os.path.dirname(os.path.abspath(src)), f"{base}.parts")
    os.makedirs(outdir, exist_ok=True)

    parts = []
    with open(src, "rb") as fin:
        for i in range(1, count + 1):
            name = f"{base}.part{i:0{width}d}"
            path = os.path.join(outdir, name)
            remaining = min(size, total - (i - 1) * size)
            h = hashlib.sha256()
            with open(path, "wb") as fout:
                while remaining > 0:
                    buf = fin.read(min(CHUNK, remaining))
                    if not buf:
                        break
                    fout.write(buf)
                    h.update(buf)
                    remaining -= len(buf)
            parts.append({"name": name, "size": os.path.getsize(path), "sha256": h.hexdigest()})
            print(f"  {name}  {human(os.path.getsize(path))}")
            if args.also_zip:
                # некоторые веб-формы Drive охотнее принимают .zip
                with zipfile.ZipFile(path + ".zip", "w", zipfile.ZIP_STORED) as z:
                    z.write(path, arcname=name)
                print(f"    + {name}.zip")

    manifest = {
        "source": base,
        "size": total,
        "sha256": sha256(src),
        "part_size": size,
        "parts": parts,
    }
    with open(os.path.join(outdir, f"{base}.parts.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"\nчастей: {len(parts)} по {human(size)}; исходник {human(total)}")
    print(f"sha256 исходника: {manifest['sha256']}")
    print(f"манифест: {os.path.join(outdir, base + '.parts.json')}")
    return 0


def _find_manifest(path: str) -> str | None:
    if os.path.isfile(path) and path.endswith(".parts.json"):
        return path
    for cand in sorted(glob.glob(os.path.join(path, "*.parts.json"))):
        return cand
    return None


def cmd_join(args) -> int:
    manifest_path = _find_manifest(args.where)
    if not manifest_path:
        print("не нашёл *.parts.json — укажи папку с частями", file=sys.stderr)
        return 1
    with open(manifest_path, encoding="utf-8") as f:
        m = json.load(f)
    outdir = os.path.dirname(os.path.abspath(manifest_path))
    out = args.out
    if not out:
        dest = os.path.join(outdir, m["source"])
    elif out.endswith(("/", os.sep)) or os.path.isdir(out):
        dest = os.path.join(out, m["source"])
    else:
        dest = out
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    with open(dest, "wb") as fout:
        for part in m["parts"]:
            path = os.path.join(outdir, part["name"])
            if not os.path.exists(path):
                print(f"нет части {part['name']}", file=sys.stderr)
                return 1
            got = sha256(path)
            if got != part["sha256"]:
                print(f"часть {part['name']} битая: sha256 {got[:12]} != {part['sha256'][:12]}",
                      file=sys.stderr)
                return 1
            with open(path, "rb") as fin:
                while True:
                    buf = fin.read(CHUNK)
                    if not buf:
                        break
                    fout.write(buf)
    got = sha256(dest)
    if got != m["sha256"]:
        print(f"склеенный файл не совпал: {got[:12]} != {m['sha256'][:12]}", file=sys.stderr)
        return 1
    print(f"собрано: {dest} ({human(os.path.getsize(dest))}), sha256 ок")
    return 0


def cmd_verify(args) -> int:
    manifest_path = _find_manifest(args.where)
    if not manifest_path:
        print("не нашёл *.parts.json", file=sys.stderr)
        return 1
    with open(manifest_path, encoding="utf-8") as f:
        m = json.load(f)
    outdir = os.path.dirname(os.path.abspath(manifest_path))
    bad = 0
    for part in m["parts"]:
        path = os.path.join(outdir, part["name"])
        if not os.path.exists(path):
            print(f"  нет {part['name']}")
            bad += 1
        elif os.path.getsize(path) != part["size"]:
            print(f"  размер не тот: {part['name']}")
            bad += 1
        else:
            print(f"  ок {part['name']} ({human(part['size'])})")
    return 1 if bad else 0


def find_archives(where="."):
    """Все крупные архивы рядом со скриптом: их и предлагаем нарезать."""
    out = []
    for name in sorted(os.listdir(where)):
        path = os.path.join(where, name)
        if os.path.isfile(path) and name.lower().endswith((".zip", ".rar", ".7z", ".tar.gz")) \
                and not name.endswith(".part001"):
            out.append(path)
    out.sort(key=lambda p: -os.path.getsize(p))
    return out


def interactive() -> int:
    """Запуск без аргументов: скрипт сам спрашивает, что резать (и на сколько)."""
    print("=" * 60)
    print(" EnderWorld: нарезка большого архива на части")
    print("=" * 60)
    here = os.path.dirname(os.path.abspath(__file__))
    found = find_archives(".") or find_archives(here)
    if found:
        print("\nНашёл архивы рядом:")
        for i, path in enumerate(found, 1):
            print(f"  {i}) {os.path.basename(path)}  —  {human(os.path.getsize(path))}")
        print("  0) указать путь вручную")
        choice = input("\nНомер архива (Enter = 1): ").strip() or "1"
        if choice == "0":
            src = input("Путь к архиву: ").strip().strip("'\"")
        else:
            try:
                src = found[int(choice) - 1]
            except (ValueError, IndexError):
                print("нет такого номера"); return 1
    else:
        print("\nАрхивов рядом не видно.")
        src = input("Путь к архиву: ").strip().strip("'\"")

    src = os.path.expanduser(src)
    if not os.path.exists(src):
        print(f"нет файла: {src}")
        return 1

    size = os.path.getsize(src)
    print(f"\nВыбран: {os.path.basename(src)} ({human(size)})")
    parts = input("Размер части в МБ (Enter = 900): ").strip() or "900"
    try:
        part_mb = int(float(parts))
    except ValueError:
        print("нужно число, например 900")
        return 1

    ns = argparse.Namespace(archive=src, part_size=f"{part_mb}M", out=None, also_zip=False)
    print()
    return cmd_split(ns)


def main(argv=None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    if not args_list:
        return interactive()

    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("split", help="нарезать файл на части")
    sp.add_argument("archive")
    sp.add_argument("--part-size", default="1000M", help="размер части, напр. 900M или 1G")
    sp.add_argument("--out", help="куда положить части (по умолчанию папка <имя>.parts рядом с архивом)")
    sp.add_argument("--also-zip", action="store_true", help="дополнительно упаковать каждую часть в .zip")
    sp.set_defaults(func=cmd_split)

    jp = sub.add_parser("join", help="склеить части обратно и проверить sha256")
    jp.add_argument("where", help="папка с частями или путь к *.parts.json")
    jp.add_argument("--out", help="куда положить собранный архив")
    jp.set_defaults(func=cmd_join)

    vp = sub.add_parser("verify", help="проверить размеры частей")
    vp.add_argument("where")
    vp.set_defaults(func=cmd_verify)

    a = p.parse_args(args_list)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
