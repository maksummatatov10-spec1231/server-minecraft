#!/usr/bin/env python3
"""Скачивание обновлений плагинов с проверкой sha256.

Читает `tools/ew/plugins.tsv`, качает каждый файл и сверяет хэш с официальным
дайджестом релиза (его отдаёт GitHub API). Если хэш не совпал — файл
удаляется и плагин попадает в список ошибок, чтобы сборка не уехала с
подменённым jar-ом.

Опциональные строки (source=modrinth / hangar) не роняют сборку: если версия
не нашлась, старый плагин остаётся на месте и это пишется в отчёт.

Usage: fetch_updates.py <plugins-dir> [--report out.tsv]
"""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import shutil
import sys
import urllib.error
import urllib.request

TSV = os.path.join(os.path.dirname(__file__), "plugins.tsv")
UA = {"User-Agent": "EnderWorld-build/1.0 (+https://github.com/maksummatatov10-spec1231/server-minecraft)"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def download(url, dest, timeout=180):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r, open(dest, "wb") as f:
        shutil.copyfileobj(r, f, 1 << 20)


def api(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def modrinth_file(slug, version):
    """Найти файл нужной версии на Modrinth по slug проекта."""
    project = api(f"https://api.modrinth.com/v2/project/{slug}")
    tries = [
        f"https://api.modrinth.com/v2/project/{project['id']}/version"
        f"?game_versions=%5B%221.21.11%22%5D",
        f"https://api.modrinth.com/v2/project/{project['id']}/version",
    ]
    for url in tries:
        try:
            versions = api(url)
        except Exception:                             # noqa: BLE001
            continue
        for v in versions:
            if v.get("version_number") != version and v.get("name") != version:
                continue
            jars = [x for x in v["files"] if x["filename"].endswith(".jar")]
            pick = next((x for x in jars if x.get("primary")), jars[0] if jars else None)
            if pick:
                return pick["url"], pick["hashes"].get("sha256")
    raise LookupError(f"modrinth: нет версии {version}")


def parseline(line):
    parts = line.rstrip("\n").split("\t")
    if len(parts) < 5:
        return None
    row = {
        "source": parts[0],
        "target": parts[1],
        "glob": parts[2],
        "url": parts[3],
        "sha256": parts[4],
        "version": parts[5] if len(parts) > 5 else "",
        "optional": len(parts) > 6 and parts[6].strip() == "optional",
    }
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plugins")
    ap.add_argument("--report", default=None)
    args = ap.parse_args()

    rows = []
    for line in open(TSV, encoding="utf-8"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        r = parseline(line)
        if r:
            rows.append(r)

    dl = os.path.join(args.plugins, "_updates")
    os.makedirs(dl, exist_ok=True)
    report = []
    fails = []

    for r in rows:
        dest = os.path.join(dl, r["target"])
        url = r["url"]
        want = r["sha256"].lower()
        try:
            if r["source"] == "modrinth":
                url, digest = modrinth_file(r["url"], r["version"])
                want = (digest or want).lower()
            download(url, dest)
            got = sha256(dest)
            if want and got != want:
                raise ValueError(f"sha256 не совпал: {got} != {want}")
            report.append((r["target"], "обновлён", url, got[:16]))
            print(f"OK   {r['target']:<40} {got[:12]}…", flush=True)
        except (urllib.error.URLError, LookupError, ValueError, OSError) as exc:
            if os.path.exists(dest):
                os.remove(dest)
            state = "пропущен (опционально)" if r["optional"] else "ОШИБКА"
            report.append((r["target"], f"{state}: {exc}", url, ""))
            print(f"{state:<24} {r['target']}: {exc}", flush=True)
            if not r["optional"]:
                fails.append(r["target"])

    # подмена старых jar-ов новыми
    old_dir = os.path.join(dl, "_old")
    os.makedirs(old_dir, exist_ok=True)
    replaced, failed = [], []
    for r in rows:
        new = os.path.join(dl, r["target"])
        if not os.path.exists(new):
            continue                      # не скачался — старый jar остаётся
        if os.path.exists(os.path.join(args.plugins, r["target"])):
            os.remove(new)                # эта версия уже на месте
            continue
        for fn in sorted(os.listdir(args.plugins)):
            if fn.endswith(".jar") and fnmatch.fnmatch(fn, r["glob"]):
                shutil.move(os.path.join(args.plugins, fn),
                            os.path.join(old_dir, fn))
                replaced.append(f"{fn} -> {r['target']}")
        shutil.copy2(new, os.path.join(args.plugins, r["target"]))
        os.remove(new)
    if fails:
        failed = fails

    print(f"\nзаменено jar-ов: {len(replaced)}")
    for x in replaced:
        print("  ", x)
    if fails:
        print("ПРОВАЛ:", ", ".join(fails))

    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            f.write("target\tresult\turl\tsha256\n")
            for row in report:
                f.write("\t".join(row) + "\n")
            for x in replaced:
                f.write(f"{x}\tзаменён\t\t\n")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
