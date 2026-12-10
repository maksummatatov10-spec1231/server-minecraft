# Оптимизация сборки под 1–2 ГБ памяти

Heap: **1536 МБ** (`start.sh` / `start.bat` в корне сборки).

## Что изменено

- `server.properties` view-distance=8 → view-distance=6 — дальность прорисовки 8 → 6: главный потребитель RAM на клиенте и сервере
- `server.properties` simulation-distance=6 → simulation-distance=4 — дальность симуляции 6 → 4: меньше тикающих сущностей и чанков
- `server.properties` entity-broadcast-range-percentage=100 → entity-broadcast-range-percentage=60 — сущности дальше 60% дистанции не рассылаются клиентам
- `server.properties` network-compression-threshold=256 → network-compression-threshold=512 — сжатие только крупных пакетов — меньше CPU на каждом пакете
- `config/paper-world-defaults.yml` `chunks.max-auto-save-chunks-per-tick`: 8 → 4 — автосейв 8 чанков за тик → 4: ровнее тики и меньше пиков записи
- `config/paper-world-defaults.yml` `chunks.entity-per-chunk-save-limit.arrow`: 8 → 6 — стрелы: не копим больше 6 на чанк в сохранении
- `config/paper-world-defaults.yml` `chunks.entity-per-chunk-save-limit.experience_orb`: 24 → 16 — сферы опыта: 24 → 16 на чанк
- `config/paper-global.yml` `misc.region-file-cache-size`: 256 → 128 — кэш регион-файлов 256 → 128: освобождает ~сотни МБ на больших мирах
- `spigot.yml` `world-settings.default.entity-activation-range.monsters`: 20 → 16 — монстры активны в 20 → 16 блоках: заметная экономия тиков, поведение не меняется
- `spigot.yml` `world-settings.default.entity-activation-range.animals`: 16 → 12 — животные активны в 16 → 12 блоках
- `spigot.yml` `world-settings.default.entity-activation-range.misc`: 6 → 4 — прочие сущности активны в 6 → 4 блоках
- `spigot.yml` `world-settings.default.entity-activation-range.water`: 8 → 6 — водные мобы активны в 8 → 6 блоках
- `spigot.yml` `world-settings.default.merge-radius.item`: 3.5 → 4.5 — предметы сливаются в радиусе 4.5 вместо 3.5 — меньше сущностей на земле
- `spigot.yml` `world-settings.default.merge-radius.exp`: 6.0 → 7.0 — сферы опыта сливаются в радиусе 7 вместо 6
- `spigot.yml` `world-settings.default.ticks-per.hopper-transfer`: 8 → 10 — воронки переносят предмет раз в 10 тиков вместо 8 — дешевле, без потери функционала
- `spigot.yml` `world-settings.default.ticks-per.hopper-check`: 8 → 10 — проверка воронок раз в 10 тиков вместо 8
- `bukkit.yml` `chunk-gc.period-in-ticks`: 600 → 400 — выгрузка пустых чанков чаще (600 → 400 тиков) — память возвращается быстрее
- `plugins/ajLeaderboards/config.yml` `sign-update`: 20 → 100 — таблички лидербордов: обновление раз в 100 тиков вместо 20
- `plugins/PlayerPoints/config.yml` `leaderboard-placeholder-refresh-interval`: 15 → 60 — плейсхолдеры лидербордов PlayerPoints: 15 → 60 тиков
- `plugins/ClearLag/config.yml` `auto-removal.autoremoval-interval`: 460 → 600 — очистка дропа: 460 → 600 тиков (реже лаг-пики, дроп всё равно убирается)
- `start.sh` / `start.bat` — запуск с heap 1536 МБ вместо 10 ГБ (старый `start.bat` требовал `-Xms10G -Xmx10G`)

## Что намеренно не трогали

- Leaf — ядро само оптимизирует поиск пути и трекер сущностей (в логе: Async Pathfinding 4 потока, Async Entity Tracker 2 потока)
- ClearLag — уже стоит и чистит дроп/стрелы — второй такой плагин не нужен
- Chunky — предгенерация мира: заранее сгенерированные чанки грузятся быстрее
- TerraformGenerator — генератор в bukkit.yml уже null — плагин остаётся, но мир не генерирует
- плагины BruhFun* — это контент сборки (кейсы, аукцион, клан, дуэли) — не выключаем
- ViaVersion/ViaBackwards — нужны, если заходят с клиента другой версии
