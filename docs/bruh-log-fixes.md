# Разбор лога запуска второй сборки (Leaf 1.21.11) и что исправлено

Ядро **не заменялось** — в сборке Leaf (`1.21.11-179-12f438e`), это форк Paper.
Всё ниже проверено живым запуском на GitHub Actions.

**Результат последнего прогона:** `Done (60.750s)`, **0 ошибок** в логе.

## 1. `Error resolving libraries` → падал `BruhFunUtils`, следом `BruhFunEvents`

```
Could not find artifact t.me.bruhstudio:bruhfunutils-libraries:jar:1-e7f7c65b103b143c
NoClassDefFoundError: t.me.bruhstudio.bruhfunutils.module.ModuleContext
```

**Причина.** В `plugin.yml` прописана библиотека из приватного репозитория BruhStudio.
Её нет в Maven Central → Paper/Leaf не может её скачать → плагин не включается →
`BruhFunEvents` падает, потому что ждёт классы `bruhfunutils` от него.

**Лечение** (`tools/ew/fix_jars.py`): нужные классы лежат в `BruhFunEvents.jar`.
Скрипт переносит только недостающие (40 классов, транзитивно по constant pool),
чистит `libraries` в `plugin.yml`, оригинал — в `plugins/_backup/`.

## 2. Модуль «тайник удачи» (`stashfortune`)

```
NoClassDefFoundError: ...stashfortune/libs/hikari/HikariDataSource
```

**Причина.** Модуль ждёт HikariCP под своим пакетом, а в сборке этой библиотеки нет
(в Maven Central тоже не всегда доступна на раннере).

**Лечение:** HikariCP уже лежит внутри `Chatty.jar` (`ru.brikster.chatty.shaded.com.zaxxer.hikari`).
Скрипт переносит пакет под нужное имя `...stashfortune.libs.hikari` — вместе с зависимостями,
переписывая и пути классов, и дескрипторы `Lt/me/...;` (иначе JVM ругается
«not a valid reference type descriptor»). Теперь в логе: `включён модуль BruhFunStashFortune`.

## 3. Watchdog убивал сервер: `The server has not responded for 10 seconds`

**Причина.** Не зависание, а холодная загрузка: в дампе видно `Warden.<init>` →
`WardenAi.initSniffingActivity` — первый варден собирает AI в главном потоке.
На Windows с мирами по 500 МБ это десятки секунд.

**Лечение:** `max-tick-time=-1`.

## 4. `Server empty for 60 seconds, pausing` → игрока выкидывало

Сервер засыпал на пустом состоянии, вход упирался в паузу
(`lost connection: Disconnected` / `Timed out`). **Лечение:** `pause-when-empty-seconds=0`.

## 5. `[Essentials] Index -1 out of bounds` (Settings._addAlternativeCommand)

**Причина.** В `disabled-commands` были `kit` и `kits` — Essentials падал на альтернативных
алиасах этих команд (у Leaf свой порядок регистрации).
**Лечение:** `disabled-commands: []`. Побочный эффект: команды `kit/kits` теперь
обслуживает Essentials, а не BruhFunGreatKits. Если нужны именно киты сборки — верни
их в список и смирись с предупреждением в консоли (на игру оно не влияет).

Проверялась и замена `Essentials.jar` на официальный 2.22.0 — **не подошла**:
`EssentialsSpawn` 2.22.0 из сборки требует `integration.SpawnCompatibility`, которого в
официальном jar нет (это внутренний API dev-сборки). Откатил.

## 6. Мелочи

| В логе | Что сделано |
|---|---|
| `PlugManX ... you're running on paper` | `showPaperWarning: false` |
| `BruhFunSettings v${project.version}` | версия в `plugin.yml` → `1.0.0` |
| `BruhFunGreatKits: кулдауны не найдены` | безвредно, файл создастся при первом ките |
| `GrimAC: ViaBackwards на 1.21.2+` | про старые клиенты на транспорте, на игру не влияет |
| `voicechat: offline mode` | нормально при `online-mode=false` |
| `spark: Timed out waiting for world statistics` | следствие долгой загрузки миров |

## 7. Что осталось за тобой

1. **`online-mode=false`** — любой может зайти под ником оператора. Нужен auth-плагин
   (например, `nLogin`/`AuthMe`) либо `online-mode=true`.
2. **Запуск из-под администратора Windows** — предупреждение безвредно, но лучше
   отдельный пользователь.
3. **Память:** для миров на 500 МБ ставь `-Xms4G -Xmx8G` (в `start.bat`).
4. **Папка:** держи сборки раздельно (`K:\servers\bruhstudio`, `K:\servers\enderworld`),
   в логе видно, что `EnderWorld` лежит внутри `bruhstudio`.

## Как воспроизвести

```bash
python3 tools/ew/fetch_drive.py --spec packs/bruh.json --key packs/bruh.upload --dir work/parts
python3 tools/ew/analyze_pack.py unpack "work/parts/BRUHSTUDIO V3.1 PRO.zip" work/BRUH
python3 tools/ew/patch_bruh.py work/BRUH --apply --out build/bruh/config-patches.md
python3 tools/ew/fix_bruh.py   work/BRUH --apply --out build/bruh/log-fixes.md
python3 tools/ew/fix_jars.py   work/BRUH --bundle "Chatty.jar:ru/brikster/chatty/shaded/com/zaxxer/hikari:t.me.bruhstudio.bruhfunutils.stashfortune.libs.hikari:BruhFunUtils.jar" --apply
python3 tools/ew/fix_jars.py   work/BRUH --apply --out build/bruh/jar-fixes.md
```
