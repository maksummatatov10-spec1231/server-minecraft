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
    "pause-when-empty-seconds": ("0", "на паузе сервер не тикает: spark ждёт статистику мира, "
                                     "вход игрока зависает (в логе — Disconnected после 4-5 с логина)"),
    "enforce-secure-profile": ("false", "offline-сборка: требование подписанного профиля несовместимо с online-mode=false"),
    # Ресурспак обязателен и лежит на Dropbox: при недоступности ссылки игрока просто
    # не пускает в мир (в логе — вход и следом «lost connection: Disconnected»)
    "require-resource-pack": ("false", "обязательный ресурспак с внешнего хостинга блокирует вход"),
    # сама ссылка на Dropbox-ресурспак мертва: клиент зависает на её загрузке
    # (в живом прогоне вход доходил до сервера и обрывался по таймауту)
    "resource-pack": ("", "ссылка на ресурспак с Dropbox недоступна — клиент висит на входе"),
}

# модуль BruhFunUtils, которому нужна отсутствующая в сборке библиотека
UTILS_DISABLE = ("plugins/BruhFunUtils/config.yml", "stashfortune",
                 "модуль требует приватную библиотеку Hikari, которой нет в сборке")

# (файл, ключ, значение, почему) — правится одна строка, отступ и перевод строки сохраняются
YAML_PATCH = [
    ("plugins/PlugManX/config.yml", "showPaperWarning", "false",
     "предупреждение «you're running on paper» в консоли"),
    # проверки обновлений на старте: сеть + лишние потоки в момент загрузки плагинов
    ("plugins/AuraSkills/config.yml", "check_for_updates", "false",
     "проверка обновлений AuraSkills при старте"),
    ("plugins/DecentHolograms/config.yml", "update-checker", "false",
     "проверка обновлений DecentHolograms при старте"),
    ("plugins/Essentials/config.yml", "update-check", "false",
     "проверка обновлений Essentials при старте"),
    ("plugins/PL-Hide/config.yml", "update-notify", "false",
     "уведомление об обновлении PL-Hide"),
    ("plugins/Vault/config.yml", "update-check", "false",
     "проверка обновлений Vault при старте"),
    ("plugins/BruhFunCrafts/config.yml", "enable-updatechecker", "false",
     "проверка обновлений BruhFunCrafts при старте"),
    # spark: профилировщик остаётся доступен по /spark, но фоновый монитор
    # не стартует на загрузке — именно он писал «NumberFormatException: Infinite or NaN»,
    # когда два замера попадали в одну миллисекунду (низкое разрешение таймера Windows)
    ("config/paper-global.yml", "enable-immediately", "false",
     "spark не запускает фоновый профилировщик на старте (NaN в MemoryAllocationInfo)"),
    # Watchdog: в логе пользователя он трижды дампил стек на загрузке (18/15/10/0 с)
    # из-за тёплой загрузки классов в главном потоке. Оставляем предупреждения,
    # но сдвигаем их за пределы старта — иначе дампы пугают и тормозят старт.
    ("config/paper-global.yml", "early-warning-delay", "120000",
     "Watchdog не дампит стек в первые две минуты старта (тёплая загрузка классов)"),
    # В паке включён современный форвардинг Velocity, а прокси перед сервером нет:
    # любой прямой вход отбивается «This server requires you to connect with Velocity»
]

# секционные ключи: одноимённые ключи есть в других блоках (bStats, spark),
# поэтому правку делаем только внутри нужной секции
SECTION_PATCH = [
    ("config/paper-global.yml", "proxies", "enabled", "false",
     "velocity-форвардинг включён без прокси — прямой вход клиента невозможен "
     "(именно это давало lost connection: Disconnected)"),
]

# блоки, где ключ встречается несколько раз — правим по имени секции
BLOCK_PATCH = [
    ("plugins/NBTAPI/config.yml", r"(?m)^bStats:\s*\r?\n(\s+)enabled:\s*true[ \t]*\r?$",
     "bStats:\n  enabled: false", "телеметрия NBTAPI (bStats поднимает рефлексию в главном потоке)"),
]

# что дописать в конфиги, которых в сборке ещё нет
ENSURE = [
    ("plugins/bStats/config.yml",
     "# bStats: глобальный выключатель телеметрии для всех плагинов сборки.\n"
     "enabled: false\n"
     "serverUuid: \"\"\n"
     "logFailedRequests: false\n"
     "logSentData: false\n"
     "logResponseStatusText: false\n",
     "телеметрия bStats: на загрузке плагины ходят в сеть и поднимают рефлексию"),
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

    for rel, key, val, why in YAML_PATCH:
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        # ключ с любым отступом (spark/watchdog живут во вложенных секциях);
        # берём первое вхождение — в этих файлах оно и есть рабочее
        pat = rf"(?m)^([ \t]*){re.escape(key)}:[ \t]*([^\r\n]*)$"
        m = re.search(pat, text)
        if not m:
            continue
        indent, cur = m.group(1), m.group(2).strip()
        if cur == val:
            continue
        log.append(f"- `{rel}` {key}: {cur or '(пусто)'} → {key}: {val} — {why}")
        if a.apply:
            # пустое значение — это ключ без значения (resource-pack=), не «key: »
            text = text[:m.start()] + (f"{indent}{key}: {val}" if val else f"{indent}{key}:") + text[m.end():]
            open(p, "w", encoding="utf-8", newline="").write(text)

    for rel, section, key, val, why in SECTION_PATCH:
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        # границы секции: от "^section:" до следующей строки без отступа
        # (?m) обязателен: без него ^\S не считается началом строки и блок «съедает» файл
        m = re.search(rf"(?ms)^({re.escape(section)}:.*?)(?=^\S|\Z)", text)
        if not m:
            continue
        block = m.group(1)
        # внутри секции бывает вложенный подраздел (proxies → velocity → enabled):
        # берём последнее совпадение ключа с наибольшим отступом
        cands = list(re.finditer(rf"(?m)^(\s+){re.escape(key)}:\s*([^\r\n]*)$", block))
        km = max(cands, key=lambda x: len(x.group(1))) if cands else None
        if not km or km.group(2).strip() == val:
            continue
        log.append(f"- `{rel}` `{section}.{key}: {km.group(2).strip()} → {val}` — {why}")
        if a.apply:
            new_block = block[:km.start()] + f"{km.group(1)}{key}: {val}" + block[km.end():]
            text = text[:m.start(1)] + new_block + text[m.end(1):]
            open(p, "w", encoding="utf-8", newline="").write(text)

    for rel, pattern, repl, why in BLOCK_PATCH:
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8", errors="replace").read()
        m = re.search(pattern, text)
        if not m:
            continue
        log.append(f"- `{rel}` -> `{repl.replace(chr(10), ' / ')}` — {why}")
        if a.apply:
            text = text[:m.start()] + repl + text[m.end():]
            open(p, "w", encoding="utf-8", newline="").write(text)

    for rel, body, why in ENSURE:
        p = os.path.join(root, rel)
        if os.path.exists(p):
            continue
        log.append(f"- `{rel}` создан — {why}")
        if a.apply:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w", encoding="utf-8").write(body)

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

    # Grim: хранилище нарушений в SQLite на старте мигрирует/занимает ownership.
    # В логе — «ownership renewal was rejected; pausing persistence … events dropped»
    # и serverName='ChangeMe'. На сервере без истории это только лишний поток и
    # предупреждения, поэтому выключаем хранилище (проверки остаются живыми).
    p = os.path.join(root, "plugins/GroundedGrim/database.yml")
    if not os.path.exists(p) and os.path.isdir(os.path.dirname(p)):
        # файла ещё нет — Grim создаёт его при первом старте с включённым SQLite
        log.append("- `plugins/GroundedGrim/database.yml` создан с `database.enabled: false` — "
                   "история нарушений не нужна, а на старте она давала ownership renewal was rejected")
        if a.apply:
            open(p, "w", encoding="utf-8").write(
                "database:\n  enabled: false\nconfig-flavor: V2\nconfig-version: 1\n")
        p = ""  # дальше не правим
    if p and os.path.exists(p):
        text0 = open(p, encoding="utf-8", errors="replace").read()
        m = re.search(r"(?m)^(  enabled:)\s*true[ \t]*\r?$", text0)
        if m:
            log.append("- `plugins/GroundedGrim/database.yml` `database.enabled: true → false` — "
                       "SQLite-история на старте давала ownership renewal was rejected и "
                       "serverName='ChangeMe'; сами проверки это не отключает")
            if a.apply:
                text0 = text0[:m.start()] + m.group(1) + " false" + text0[m.end():]
                open(p, "w", encoding="utf-8", newline="").write(text0)
        else:
            # ключа нет — секции database нет, добавляем выключенное хранилище целиком
            if not re.search(r"(?m)^database:", text0):
                log.append("- `plugins/GroundedGrim/database.yml` добавлен `database.enabled: false` — "
                           "хранилища истории в сборке нет")
                if a.apply:
                    with open(p, "a", encoding="utf-8") as f:
                        f.write("\ndatabase:\n  enabled: false\n")

    # TerraformGenerator валит генерацию чанков ошибкой «plugin classloader … zip file closed»
    # (в логе живого прогона — ChunkTaskScheduler ×2). Мир грузим ванильно:
    # генератор для мира убираем, сам плагин остаётся в сборке.
    p = os.path.join(root, "bukkit.yml")
    if os.path.exists(p):
        text0 = open(p, encoding="utf-8", errors="replace").read()
        m = re.search(r"(?m)^(\s+)generator:\s*TerraformGenerator\s*$", text0)
        if m:
            log.append("- `bukkit.yml` `generator: TerraformGenerator → generator: null` — "
                       "генератор падал на чанках с «zip file closed» (ChunkTaskScheduler ERROR)")
            if a.apply:
                text0 = text0[:m.start()] + f"{m.group(1)}generator: null" + text0[m.end():]
                open(p, "w", encoding="utf-8", newline="").write(text0)

    # итоговое состояние ключевых настроек: при повторном прогоне правок нет,
    # и отчёт иначе выглядит пустым, хотя сборка настроена правильно
    state = []
    props_text = open(props, encoding="utf-8", errors="replace").read() if os.path.exists(props) else ""
    for key in ("server-port", "online-mode", "pause-when-empty-seconds", "max-tick-time",
                "require-resource-pack", "resource-pack", "enforce-secure-profile"):
        m = re.search(rf"(?m)^{re.escape(key)}=(.*)$", props_text)
        if m:
            state.append(f"  - `{key}={m.group(1).strip() or '(пусто)'}`")
    pg = os.path.join(root, "config/paper-global.yml")
    if os.path.exists(pg):
        t = open(pg, encoding="utf-8", errors="replace").read()
        m = re.search(r"(?ms)^proxies:.*?(?=^\S|\Z)", t)
        if m:
            v = re.search(r"(?m)^\s+velocity:\s*\r?\n\s+enabled:\s*(\S+)", m.group(0))
            if v:
                state.append(f"  - `proxies.velocity.enabled={v.group(1)}`")
    bk = os.path.join(root, "bukkit.yml")
    if os.path.exists(bk):
        t = open(bk, encoding="utf-8", errors="replace").read()
        m = re.search(r"(?m)^\s+generator:\s*(\S+)", t)
        if m:
            state.append(f"  - `bukkit.yml генератор мира={m.group(1)}`")

    text = "# Правки по логу запуска\n\n" + ("\n".join(log) if log else "- новых правок не потребовалось: сборка уже настроена")
    if state:
        text += "\n\n## Итоговое состояние\n\n" + "\n".join(state)
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
        open(a.out, "w", encoding="utf-8").write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
