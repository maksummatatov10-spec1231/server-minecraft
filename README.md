# server-minecraft

Minecraft-сервер BRUHSTUDIO V3.1 (ядро Leaf 1.21.11, 86 плагинов): починен, проверен
живым входом клиента и оптимизирован под 1–2 ГБ RAM.

## Релизы

| релиз | что внутри |
|---|---|
| [`bruhstudio-optimized`](../../releases/tag/bruhstudio-optimized) | **актуальный**: тот же контент, heap 1536 МБ, `start.bat`/`start.sh`, оптимизированные конфиги |
| [`bruhstudio`](../../releases/tag/bruhstudio) | первая версия: правленые конфиги, без оптимизации памяти |
| [`enderworld`](../../releases/tag/enderworld) | вторая сборка (Purpur 1.21.11) |

## Запуск

1. Распаковать архив из релиза.
2. Запустить `start.bat` (Windows) или `./start.sh` (Linux/macOS).
3. Нужна Java 21+. Другой heap: `HEAP=2048` (Windows: `set HEAP=2048`).
4. Вход: `localhost:27148`.

## Документация

- [`docs/AI-PLAYBOOK.md`](docs/AI-PLAYBOOK.md) — пособие для ИИ-агента: как скачивать
  ядра и плагины (Purpur/Paper/Modrinth/Hangar/GitHub API), как проверять хэши, как
  править конфиги без порчи YAML, все грабли и их лечение, как измерить реальную память.
- [`docs/screenshots/bruhstudio/`](docs/screenshots/bruhstudio/) — кадры живого прогона
  с настоящего клиента 1.21.11.
- [`docs/screenshots.md`](docs/screenshots.md) — как снимать скриншоты из сервера без монитора.
- В релизе: `optimization.md` (что оптимизировано и почему), `memory.md` (замеры памяти),
  `config-patches.md`, `log-fixes.md`, `jar-fixes.md`, `INVENTORY.md`.

## Что проверено

- сервер: `Done (~50–77 с)`, **0** ERROR/SEVERE/исключений;
- вход настоящего клиента 1.21.11 (`Camera joined`), 5 кадров в релизе;
- память: heap 1536 МБ, RSS процесса ~2,5 ГБ (metaspace ~430 МБ + 129 потоков) —
  подробности и ограничения в `memory.md`.
