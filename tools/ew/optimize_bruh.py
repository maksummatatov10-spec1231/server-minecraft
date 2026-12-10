#!/usr/bin/env python3
"""Оптимизация сборки под 1–2 ГБ RAM без выключения контента.

    python3 tools/ew/optimize_bruh.py <корень сборки> [--heap 1536] [--apply] [--out отчёт.md]

Что делает:
1. Кладёт в корень `start.sh` и `start.bat` с JVM-флагами под маленький heap
   (раньше сборка стартовала с `-Xms10G -Xmx10G` — на слабом ПК это сразу swap).
2. Ужимает дальность прорисовки и симуляции, размер пакетов и автосейв —
   это главный расход RAM и CPU на 1–2 ГБ.
3. Притормаживает то, что само по себе грузит сервер: обновления таблиц
   лидербордов, частоту очистки сущностей, кэш регионов.
4. Ничего не удаляет: плагины и механики остаются, меняются только числа.

Отчёт (`--out`) перечисляет каждую правку со «до → после» и причиной.
"""
from __future__ import annotations

import argparse
import os
import re
import sys

# --- JVM под 1–2 ГБ -------------------------------------------------------
# Aikar-флаги, пересчитанные под маленький heap: G1, агрессивный молодой гений,
# без AlwaysPreTouch (на 1–2 ГБ он «съедает» память на старте).
JVM_FLAGS = (
    "-XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200 "
    "-XX:+UnlockExperimentalVMOptions -XX:+DisableExplicitGC "
    "-XX:G1NewSizePercent=30 -XX:G1MaxNewSizePercent=40 -XX:G1HeapRegionSize=8M "
    "-XX:G1ReservePercent=20 -XX:G1HeapWastePercent=5 -XX:G1MixedGCCountTarget=4 "
    "-XX:InitiatingHeapOccupancyPercent=15 -XX:G1MixedGCLiveThresholdPercent=90 "
    "-XX:G1RSetUpdatingPauseTimePercent=5 -XX:SurvivorRatio=32 "
    "-XX:MaxTenuringThreshold=1 -XX:+PerfDisableSharedMem "
    "-XX:+OmitStackTraceInFastThrow -Dfile.encoding=UTF-8 "
    # Metaspace у 86 плагинов по замеру занимает ~430 МБ: лимит 256 МБ давал
    # OutOfMemoryError: Metaspace на старте. Ставим 512 МБ — с запасом, но с потолком,
    # чтобы metaspace не рос бесконечно и не вылезал за 2 ГБ суммарно.
    "-XX:MetaspaceSize=256M -XX:MaxMetaspaceSize=512M "
    # GC-потоки: на 2-ядерном ПК 4 потока G1 отбирают CPU у главного тика
    "-XX:ParallelGCThreads=2 -XX:ConcGCThreads=1 "
    # Стеки потоков: у сборки из 86 плагинов потоков много и дефолтные 1 МБ на поток
    # дают сотни МБ RSS вне heap. 512 КБ на поток — безопасно для сервера.
    "-Xss512k"
)

START_SH = """#!/usr/bin/env bash
# Запуск сборки BRUHSTUDIO на слабом ПК: heap 1–2 ГБ.
# HEAP=1536 ./start.sh   — поменять heap (в мегабайтах), по умолчанию {heap}.
# JAVA=/usr/lib/jvm/java-21-openjdk/bin/java ./start.sh — указать java 21/25.
set -euo pipefail
cd "$(dirname "$0")"
HEAP="{{HEAP}}"
JAVA="{{JAVA}}"
CORE="{{CORE}}"

if [ ! -x "$JAVA" ] && ! command -v "$JAVA" >/dev/null 2>&1; then
  echo "java не найдена: укажи путь в JAVA=... (нужна Java 21 или новее)"
  exit 1
fi

# Xms = половина Xmx: heap не растёт скачками, но и не занимает всё сразу
MIN=$((HEAP / 2))
exec "$JAVA" -Xms"${MIN}M" -Xmx"${HEAP}M" __FLAGS__ \\
  -jar "$CORE" --nogui
"""

START_BAT = """@echo off
rem Запуск сборки BRUHSTUDIO на слабом ПК: heap 1-2 ГБ (по умолчанию {heap} МБ).
rem Поменять: set HEAP=2048 и запустить снова.
setlocal
cd /d "%~dp0"

if not defined HEAP set HEAP={heap}
if not defined JAVA set JAVA=java
set /a MIN=%HEAP%/2

"%JAVA%" -Xms%MIN%M -Xmx%HEAP%M __FLAGS__ -jar "{core}" --nogui
pause
"""

# server.properties: главный расход памяти и трафика на клиент
PROPS = [
    ("view-distance", "6", "дальность прорисовки 8 → 6: главный потребитель RAM на клиенте и сервере"),
    ("simulation-distance", "4", "дальность симуляции 6 → 4: меньше тикающих сущностей и чанков"),
    ("entity-broadcast-range-percentage", "60", "сущности дальше 60% дистанции не рассылаются клиентам"),
    ("network-compression-threshold", "512", "сжатие только крупных пакетов — меньше CPU на каждом пакете"),
    ("sync-chunk-writes", "false", "запись чанков без fsync каждого файла (было уже false, фиксируем)"),
    ("pause-when-empty-seconds", "0", "пауза пустого сервера вешает первый вход"),
]

# YAML: (файл, путь через точку, значение, почему)
YAML = [
    # --- Paper: автосейв и кэш регионов -----------------------------------
    ("config/paper-world-defaults.yml", "chunks.max-auto-save-chunks-per-tick", "4",
     "автосейв 8 чанков за тик → 4: ровнее тики и меньше пиков записи"),
    ("config/paper-world-defaults.yml", "chunks.entity-per-chunk-save-limit.arrow", "6",
     "стрелы: не копим больше 6 на чанк в сохранении"),
    ("config/paper-world-defaults.yml", "chunks.entity-per-chunk-save-limit.experience_orb", "16",
     "сферы опыта: 24 → 16 на чанк"),
    ("config/paper-global.yml", "misc.region-file-cache-size", "128",
     "кэш регион-файлов 256 → 128: освобождает ~сотни МБ на больших мирах"),
    # --- спавн: чуть меньше мобов рядом с игроком -------------------------
    ("spigot.yml", "world-settings.default.entity-activation-range.monsters", "16",
     "монстры активны в 20 → 16 блоках: заметная экономия тиков, поведение не меняется"),
    ("spigot.yml", "world-settings.default.entity-activation-range.animals", "12",
     "животные активны в 16 → 12 блоках"),
    ("spigot.yml", "world-settings.default.entity-activation-range.misc", "4",
     "прочие сущности активны в 6 → 4 блоках"),
    ("spigot.yml", "world-settings.default.entity-activation-range.water", "6",
     "водные мобы активны в 8 → 6 блоках"),
    ("spigot.yml", "world-settings.default.merge-radius.item", "4.5",
     "предметы сливаются в радиусе 4.5 вместо 3.5 — меньше сущностей на земле"),
    ("spigot.yml", "world-settings.default.merge-radius.exp", "7.0",
     "сферы опыта сливаются в радиусе 7 вместо 6"),
    ("spigot.yml", "world-settings.default.ticks-per.hopper-transfer", "10",
     "воронки переносят предмет раз в 10 тиков вместо 8 — дешевле, без потери функционала"),
    ("spigot.yml", "world-settings.default.ticks-per.hopper-check", "10",
     "проверка воронок раз в 10 тиков вместо 8"),
    ("bukkit.yml", "chunk-gc.period-in-ticks", "400",
     "выгрузка пустых чанков чаще (600 → 400 тиков) — память возвращается быстрее"),
    # --- плагины, которые сами грузят сервер ------------------------------
    ("plugins/ajLeaderboards/config.yml", "sign-update", "100",
     "таблички лидербордов: обновление раз в 100 тиков вместо 20"),
    ("plugins/PlayerPoints/config.yml", "leaderboard-placeholder-refresh-interval", "60",
     "плейсхолдеры лидербордов PlayerPoints: 15 → 60 тиков"),
    ("plugins/ClearLag/config.yml", "auto-removal.autoremoval-interval", "600",
     "очистка дропа: 460 → 600 тиков (реже лаг-пики, дроп всё равно убирается)"),
]

# Что НЕ трогаем и почему — важно для отчёта, чтобы не выглядело как недоделка
KEEP = [
    ("Leaf", "ядро само оптимизирует поиск пути и трекер сущностей "
             "(в логе: Async Pathfinding 4 потока, Async Entity Tracker 2 потока)"),
    ("ClearLag", "уже стоит и чистит дроп/стрелы — второй такой плагин не нужен"),
    ("Chunky", "предгенерация мира: заранее сгенерированные чанки грузятся быстрее"),
    ("TerraformGenerator", "генератор в bukkit.yml уже null — плагин остаётся, но мир не генерирует"),
    ("плагины BruhFun*", "это контент сборки (кейсы, аукцион, клан, дуэли) — не выключаем"),
    ("ViaVersion/ViaBackwards", "нужны, если заходят с клиента другой версии"),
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
        open(path, "w", encoding="utf-8", newline="").write(text[:m.start()] + line + text[m.end():])
        return f"{before} → {line}"
    if not text.endswith("\n"):
        text += "\n"
    open(path, "w", encoding="utf-8", newline="").write(text + line + "\n")
    return f"(не было) → {line}"


def _iter_keys(text: str):
    """(строка, отступ, ключ, значение, полный путь) для всех ключей YAML-подобного файла."""
    stack: list[tuple[int, str]] = []
    for i, raw in enumerate(text.splitlines()):
        if not raw.strip() or raw.lstrip().startswith("#") or raw.lstrip().startswith("- "):
            continue
        m = re.match(r"^([ ]*)([A-Za-z0-9_.\-]+):(.*)$", raw)
        if not m:
            continue
        indent, key, rest = len(m.group(1)), m.group(2), m.group(3).strip()
        while stack and stack[-1][0] >= indent:
            stack.pop()
        path = ".".join([k for _, k in stack] + [key])
        yield i, indent, key, rest, path
        if rest == "":
            stack.append((indent, key))


def patch_yaml(path: str, dotted: str, new: str) -> str | None:
    """Меняет значение ключа по пути (spigot.yml → world-settings.default...)."""
    text = open(path, encoding="utf-8", errors="replace").read()
    for i, indent, key, cur, full in _iter_keys(text):
        if full != dotted:
            continue
        if cur == new:
            return None
        lines = text.splitlines(keepends=True)
        nl = "\r\n" if lines[i].endswith("\r\n") else "\n"
        lines[i] = f"{' ' * indent}{key}: {new}{nl}"
        open(path, "w", encoding="utf-8", newline="").write("".join(lines))
        return f"{cur or '(пусто)'} → {new}"
    return None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--heap", type=int, default=1536,
                    help="heap в МБ (1–2 ГБ: 1024…2048), по умолчанию 1536")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    root = find_root(a.root)
    heap = max(1024, min(2048, a.heap))
    log: list[str] = []

    props = os.path.join(root, "server.properties")
    if not os.path.exists(props):
        print(f"server.properties не найден в {root}", file=sys.stderr)
        return 2

    if a.apply:
        for key, val, why in PROPS:
            r = patch_props(props, key, val)
            if r:
                log.append(f"- `server.properties` {r} — {why}")
        for rel, dotted, val, why in YAML:
            p = os.path.join(root, rel)
            if not os.path.exists(p):
                continue
            r = patch_yaml(p, dotted, val)
            if r:
                log.append(f"- `{rel}` `{dotted}`: {r} — {why}")
        # скрипты запуска
        core = "server.jar"
        for cand in sorted(os.listdir(root)):
            if re.match(r"^server.*\.jar$", cand):
                core = cand
                break
        for name, body, mode in (
            ("start.sh", START_SH, 0o755),
            ("start.bat", START_BAT.replace("\n", "\r\n"), 0o644),
        ):
            p = os.path.join(root, name)
            txt = (body.replace("__FLAGS__", JVM_FLAGS)
                       .replace("{{HEAP}}", str(heap))
                       .replace("{{JAVA}}", "java")
                       .replace("{{CORE}}", core))
            txt = txt.replace("{heap}", str(heap)).replace("{core}", core)
            open(p, "w", encoding="utf-8", newline="").write(txt)
            os.chmod(p, mode)
        log.append(f"- `start.sh` / `start.bat` — запуск с heap {heap} МБ вместо 10 ГБ "
                   f"(старый `start.bat` требовал `-Xms10G -Xmx10G`)")
    else:
        log.append("- (пробный прогон: правки не записаны)")

    head = "# Оптимизация сборки под 1–2 ГБ памяти\n"
    body = [head, f"Heap: **{heap} МБ** (`start.sh` / `start.bat` в корне сборки).\n"]
    body.append("## Что изменено\n")
    body.extend(log if log else ["- новых правок не потребовалось: сборка уже настроена"])
    body.append("\n## Что намеренно не трогали\n")
    for name, why in KEEP:
        body.append(f"- {name} — {why}")
    text = "\n".join(body) + "\n"
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
        open(a.out, "w", encoding="utf-8", newline="").write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
