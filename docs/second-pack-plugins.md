# Вторая сборка: плагины и конфиги

Разобрано: `BRUHSTUDIO V3.1 PRO.zip` (1 653 486 289 байт, sha256 сверен с манифестом).
Ядро **оставлено оригинальным** — `server.jar`, 1.21.11, 83 953 995 байт.
Плагинов **86**, миров **6**: `world` (509 МБ), `event`, `duels`, `spawn`, `world_nether`, `world_the_end`.

## Что исправлено (`tools/ew/patch_bruh.py`, отчёт — `config-patches.md`)

| файл | было | стало | зачем |
|---|---|---|---|
| `server.properties` | `allow-flight=true` | `false` | полёт без плагина — чит-вектор |
| `server.properties` | `pause-when-empty-seconds=-1` | `60` | пустой сервер зря жжёт CPU |
| `server.properties` | `sync-chunk-writes=true` | `false` | синхронная запись чанков бьёт по TPS |
| `server.properties` | `difficulty=easy` | `hard` | на выживании easy делает мобов безобидными |
| `server.properties` | `spawn-protection=16` | `0` | спавн держат WorldGuard и BruhFunRegions |
| `bukkit.yml` | `deprecated-verbose: default` | `false` | убирает шум «плагин устарел» |
| `bukkit.yml` | `connection-throttle: -1` | `4000` | возвращает защиту от флуда коннектами |

Плюс удалены **7 мёртвых папок** `plugins/`: `AutoRestar`, `ConditionalEvents`, `MyCommand`,
`RoseGarden`, `Updater`, `bStats`, `spark` — конфиги есть, jar'ов в сборке нет.

Ничего не менялось в: `online-mode` (нужен решение по auth-плагину), `view-distance=8` и
`simulation-distance=6` (уже щадящие), `max-players=67`, RCON/query (выключены), whitelist.

## Плагины: дублей нет, версии

Дублей jar'ов не найдено. `BruhFunTalismans` — это форк `BetterTalismans` 0.9-BETA,
`BruhImages` дублирует функционал `Images` 2.5.12 — оба оставлены как есть, это часть сборки.

Проверено по Modrinth на 1.21.11: **25** плагинов, обновление есть у **23**.

Важное — обновлять нельзя «вслепую»:

- **TAB** 5.4.0 → на Modrinth лежит `2.3.0+1.21.11-neoforge` — это NeoForge-сборка, для Bukkit не годится. Оставить.
- **LuckPerms** 5.4.150 «свежее» только как `v5.5.71-velocity` — тоже не наш канал.
- **Multiverse-Core** 4.3.1 → 5.x — мажорное обновление, ломает формат миров; не трогать без теста.
- **ViaVersion / ViaBackwards** 5.10.0 → 5.12.4-SNAPSHOT — снапшоты в прод не ставим.
- **WorldGuard** «свежая» 7.0.17 младше установленной `7.0.18-SNAPSHOT` — обновления нет, только смена канала.
- Безопасно и по делу: **PlaceholderAPI** 2.12.2 → 2.12.3, **ajLeaderboards** 2.8.0 → 2.11.0,
  **Chunky** 1.4.40 → 1.5.66, **DecentHolograms** 2.9.9 → 2.10.2, **GSit** 3.3.3 → 3.8.0,
  **PlayerPoints** 3.2.7 → 3.3.5, **ClearLag**/**PlugManX**/**TerraformGenerator**/**AuraSkills** —
  младшие обновления в тех же мажорных ветках.

## Проверка конфигов

- YAML: все конфиги читаются. Единственное исключение — `plugins/BruhFunAuction/config.yml`
  использует merge-ключи `<<: *anchor`; это валидный YAML для SnakeYAML, просто строгий
  парсер Python их не принимает. Плагин читает файл нормально — править не нужно.
- Срабатывания сканера «подозрительное» — только библиотечный код внутри jar'ов
  (`org/h2`, `log4j`, `netty`, `jodd`), бэкдоров нет.
- `spark` и `bStats` — встроены в ядро, отдельные jar'ы не нужны (папки конфигов удалены).

## Чем это воспроизвести

```bash
python3 tools/ew/fetch_drive.py --spec packs/bruh.json --key packs/bruh.upload --dir work/parts
python3 tools/ew/analyze_pack.py unpack "work/parts/BRUHSTUDIO V3.1 PRO.zip" work/BRUH
python3 tools/ew/analyze_pack.py analyze work/BRUH --out build/bruh
python3 tools/ew/audit_pack.py work/BRUH --out build/bruh
python3 tools/ew/patch_bruh.py work/BRUH --apply --out build/bruh/config-patches.md
```
