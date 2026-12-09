#!/usr/bin/env python3
"""Собрать отчёт о сборке из доказательств, которые оставил build.sh."""
import json
import os
import re
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "build"
E = os.path.join(OUT, "evidence")


def read(name, default=""):
    try:
        return open(os.path.join(E, name), encoding="utf-8", errors="replace").read()
    except OSError:
        return default


def main():
    ping = read("ping.txt")
    status = {}
    try:
        status = json.load(open(os.path.join(E, "status.json"), encoding="utf-8"))
    except (OSError, ValueError):
        pass
    plugins = [x for x in read("plugins-enabled.txt").split() if x]
    errors = [x for x in read("errors.txt").splitlines() if x.strip()]
    boot = read("boot-tail.txt")
    branding = read("branding.md")
    updates = read("updates.tsv")
    archive = read("archive.sha256").strip()

    lines = []
    w = lines.append
    w("# Сборка EnderWorld 1.21.11 — результат прогона\n")
    w("## Сервер поднялся\n")
    full = read("boot-server.log")
    done = re.search(r"Done \([^)]*\)", full) or re.search(r"Done \([^)]*\)", boot)
    core = re.search(r"Loading (Purpur|Paper) [^\n]+", full)
    started = re.search(r"Starting minecraft server version [\d.]+", full)
    w(f"- {done.group(0) if done else 'строка Done не найдена'}")
    if core:
        w(f"- ядро: `{core.group(0).replace('Loading ', '').strip()}`")
    if started:
        w(f"- `{started.group(0)}`")
    w(f"- версия по ping: **{(status.get('version') or {}).get('name')}**, "
      f"protocol `{(status.get('version') or {}).get('protocol')}`")
    players = status.get("players") or {}
    w(f"- слоты: {players.get('online')} / {players.get('max')}")
    desc = status.get("description")
    if isinstance(desc, dict):
        desc = json.dumps(desc, ensure_ascii=False)
    w(f"- MOTD: `{str(desc)[:160]}`\n")

    w("## Плагины\n")
    w(f"Загружено: **{len(plugins)}**\n")
    w("```\n" + "  ".join(plugins) + "\n```\n")

    w("## Обновления\n")
    ok = [x for x in updates.splitlines()[1:] if "\tобновлён\t" in x]
    skip = [x for x in updates.splitlines()[1:] if "пропущен" in x]
    bad = [x for x in updates.splitlines()[1:] if "ОШИБКА" in x]
    w(f"Обновлено: {len(ok)}, опциональных пропущено: {len(skip)}, ошибок: {len(bad)}\n")
    if ok:
        w("| Файл | sha256 |\n|---|---|")
        for row in ok:
            c = row.split("\t")
            w(f"| `{c[0]}` | `{c[3]}` |")
        w("")

    w("## Брендинг\n")
    w(branding or "отчёт брендинга не найден")
    w("\n## Ошибки при загрузке\n")
    if errors:
        w("```\n" + "\n".join(errors[:30]) + "\n```")
    else:
        w("ошибок в консоли нет")
    w("\n## Архив\n")
    w(f"`{archive}`\n")
    w("\n## Скриншоты\n")
    frames = sorted(f for f in os.listdir(E) if f.startswith("client-0") and f.endswith(".png")) \
        if os.path.isdir(E) else []
    if frames:
        w("Настоящий клиент Minecraft (Xvfb + llvmpipe), зашёл на сервер:\n")
        for f in frames:
            w(f"- `evidence/{f}`\n")
            w(f"\n![{f}](evidence/{f})\n")
    else:
        w("![превью](evidence/screenshot.png)\n")
    text = "\n".join(lines) + "\n"
    open(os.path.join(OUT, "REPORT.md"), "w", encoding="utf-8").write(text)
    print(text)


if __name__ == "__main__":
    main()
