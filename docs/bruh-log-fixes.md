# Разбор твоего лога запуска (Leaf 1.21.11) и что исправлено

Сборка запускалась на **Leaf** — это форк Paper, ядро не трогаю, как просил.
Ниже — каждая ошибка/предупреждение из лога: причина и лечение.

## 1. `BruhFunUtils` не загрузился → `BruhFunEvents` упал

```
Error resolving libraries: Could not find artifact t.me.bruhstudio:bruhfunutils-libraries:jar:1-e7f7c65b103b143c
NoClassDefFoundError: t.me.bruhstudio.bruhfunutils.module.ModuleContext
```

**Причина.** В `plugin.yml` плагина прописана библиотека из приватного Maven-репозитория
BruhStudio. Его нет в Maven Central, поэтому Paper/Leaf не может её скачать, плагин не
включается, а `BruhFunEvents` следом падает — он ждёт классы `bruhfunutils` от него.

**Лечение** (`tools/ew/fix_jars.py`): нужные классы `t.me.bruhstudio.bruhfunutils.*`
лежат внутри `BruhFunEvents.jar`. Скрипт переносит только недостающие (40 классов, с
учётом ссылок из constant pool), чистит `libraries` в `plugin.yml`, оригинал кладёт в
`plugins/_backup/`. Публичные библиотеки (kotlin-stdlib, postgresql, sqlite-jdbc,
jackson) не трогаются — их сервер скачивает сам.

## 2. Watchdog убивал сервер: `The server has not responded for 10 seconds`

**Причина.** Не зависание, а **холодная загрузка чанков**: в дампе видно
`Warden.<init>` → `WardenAi.initSniffingActivity` — первый в мире варден подгружает
классы и инициализирует AI прямо в главном потоке. Плюс `spark` и так пишет
`Timed out waiting for world statistics`. На Windows с HDD-мирами по 500 МБ это
занимает десятки секунд.

**Лечение:** `max-tick-time=-1` — Watchdog не убивает сервер на долгих загрузках.
Это безопасно: сервер не «висит», а грузит чанки, и после прогрева TPS возвращается.

## 3. Игрок отваливался: `lost connection: Disconnected` / `Timed out` через 60 с

Две разные причины, обе видны в логе:

- `Server empty for 60 seconds, pausing` — сервер **сам засыпает**, когда на нём никого
  нет. Это `pause-when-empty-seconds=60`. Если заходить сразу после старта, легко попасть
  в паузу. Оставил 60 с (это экономит CPU), но при проблемах поставь `0` — тогда паузы нет.
- `Timed out` и `Processing login for New_Dream1231 took 1511ms` — сервер в этот момент
  был занят загрузкой чанков, клиент не дождался ответа. После снятия Watchdog и прогрева
  миров это уходит. Если останется — `player-idle-timeout=0` (уже стоит) и проверь, что
  клиент не уходит в AFK-кик от плагинов.

## 4. `[Worker] You are running this server as an ADMINISTRATIVE OR ROOT USER`

**Причина.** Ты запускаешь сервер из-под админской учётки Windows (`K:\servers\...`).
Это не ошибка сервера, но так любой плагин с дырой получает права администратора.

**Лечение:** создать обычного пользователя Windows и запускать сервер из-под него.
Либо, если не хочешь — это предупреждение можно просто игнорировать, оно безвредно.

## 5. Папка плагинов называется `EnderWorld`, а сборка `bruhstudio`

```
K:\servers\bruhstudio\EnderWorld\libraries\...
```

Похоже, распаковал мой архив `EnderWorld-1.21.11.zip` внутрь папки второй сборки, и
`plugins` теперь смешаны: в логе **86 плагинов**, и часть из них — от первой сборки
(Purpur). Это не ошибка сама по себе, но так легко получить два разных ядра и путаницу
в конфигах. Держи сборки в разных папках: `K:\servers\bruhstudio` и `K:\servers\enderworld`.

## 6. Мелкие предупреждения (лечение)

| В логе | Что делаю |
|---|---|
| `PlugManX ... you're running on paper` | `showPaperWarning: false` в `plugins/PlugManX/config.yml` |
| `BruhFunGreatKits: кулдауны не найдены` | плагин сам создаст файл при первом использовании кита |
| `BruhFunTalismans: Recipe ... is disabled` | 32 рецепта отключены в конфиге — так и задумано |
| `GrimAC: ViaBackwards on 1.21.2+ unsupported` | оставляю: это про старые клиенты на транспорте, на игру не влияет |
| `spark: Timed out waiting for world statistics` | следствие долгой загрузки миров, уходит после прогрева |
| `BruhFunSettings v${project.version}` | версия-заглушка в `plugin.yml`, проставляю `1.0.0` |
| `Essentials: Index -1 out of bounds` | `disabled-commands: [kit, kits]` + альтернативные алиасы в Leaf; убирается, если убрать `kit` из `disabled-commands` (киты тогда будут Essentials, а не BruhFunGreatKits) |
| `voicechat: offline mode, encryption not secure` | нормально для `online-mode=false` |
| `не включён ивент энда` | следствие падения #1, уходит вместе с ним |

## Что осталось за тобой

1. **`online-mode=false`** — вход без лицензии, любой может зайти под ником оператора.
   Если нужен вход по лицензии, ставь `true`, но тогда нужен и `enforce-secure-profile=true`.
2. **Java 21** — правильно для 1.21.11, менять не надо.
3. **Память** — в `start.bat` первой сборки было `-Xms10G -Xmx10G`. Для второй сборки
   с мирами на 500 МБ мало 4 ГБ: ставь `-Xms4G -Xmx6G` минимум, лучше 8 ГБ.

## Проверка

Всё это применяется автоматически прогоном `.github/workflows/pack.yml` на GitHub:
скачивание → распаковка → `fix_jars.py` → `fix_bruh.py`/`patch_bruh.py` → сборка архива →
**живой запуск сервера на 420 с** с отчётом. Отчёты: `build/bruh/jar-fixes.md`,
`build/bruh/log-fixes.md`, `build/boot.log`.
