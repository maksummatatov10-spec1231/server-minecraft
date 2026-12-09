# Сборка EnderWorld 1.21.11 — результат прогона

## Сервер поднялся

- Done (26.328s)
- версия по ping: **Paper 1.21.11**, protocol `774`
- слоты: 0 / 100
- MOTD: `&x&7&B&0&F&E&0E&x&8&F&2&E&E&An&x&A&3&4&D&F&4d&x&B&2&6&E&F&Ae&x&C&0&8&F&F&Dr&x&C&E&A&B&F&FW&x&D&D&C&3&F&Fo&x&D&C&B&F&F&Cr&x&A&B&6&7&E&El&x&7&B&0&F&E&0d &8✦ &#C79`

## Плагины

Загружено: **1**

```
MyCommand
```

## Обновления

Обновлено: 16, опциональных пропущено: 1, ошибок: 0

| Файл | sha256 |
|---|---|
| `TAB.v6.2.1.jar` | `0b6a21af6fd3b113` |
| `CrazyCrates-5.2.0.jar` | `11e7560a39b31901` |
| `multiverse-core-5.8.2.jar` | `792252b6bbcf17c9` |
| `FastAsyncWorldEdit-Paper-2.16.3.jar` | `ee8c30a18bfc0909` |
| `SkinsRestorer.jar` | `a85b4a370f988741` |
| `ViaVersion-5.12.3.jar` | `f7ee2e4f5bc9fd3f` |
| `ViaBackwards-5.12.3.jar` | `181f3aadbd172ddc` |
| `PlaceholderAPI-2.12.3.jar` | `fde03259f5af6938` |
| `UltraCosmetics-3.16-RELEASE.jar` | `f3e9a98665ba8499` |
| `Craftorithm-1.16.8.0.jar` | `78df6a772d579e09` |
| `ConsoleSpamFixReborn-2.1.0.jar` | `8823f2ba3d184cf9` |
| `DecentHolograms-2.10.2.jar` | `99bc2b7b0af7846c` |
| `AxShulkers-1.24.0.jar` | `ce53478f169d2099` |
| `packetevents-spigot-2.15.0.jar` | `dbb8c7220f8ba5ef` |
| `commandtimer-java8.jar` | `ceff1dc770f0c64c` |
| `nbtapi-2.16.2.jar` | `5808e514107bc6c0` |

## Брендинг

# EnderWorld: применённые правки

- ренейм: 282 строк в 681 файлах, 9651 строк копирайт-шапок сохранено
- server.properties: MOTD = анимированный по буквам градиент
- телеметрия выключена: bStats, FancyAnalytics, faststats
- Updater: авто-скачивание сторонних jar отключено
- server.properties: RCON/query закрыты, логи без IP, difficulty=hard, max-players=100
- Purpur API: билд 2568, md5 b8d5402ef8e38bf60cabc6eeddb3fa18
- ЯДРО НЕ НАЙДЕНО: /home/runner/work/server-minecraft/server-minecraft/_dl/purpur-1.21.11-2568.jar — оставлено старое
- миры: level-name=spawn, в bukkit.yml прописаны spawn/pvp/world_nether/world_the_end
- Multiverse worlds.yml: difficulty=hard, генератор без внешнего VoidGenPlus (плагина нет в сборке)
- TAB/config.yml: header/footer переведены на эндер-градиент
- TAB/animations.yml: 6 анимаций градиента × 40 кадров
- SunLight scoreboard: заголовок + строки на эндер-градиент
- SunLight tab: заголовок списка игроков на градиент
- SunLight animations: foot_1, foot_2, foot_3 — бегущий градиент
- SunLight scoreboard/animations.yml: 'store' — домен заменён анимированным EnderWorld
- ClearLag/messages.yml: отсчёт и очистка в эндер-палитре
- SunLight greetings: вход/выход с эндер-градиентом
- SunLight announcers: автоанонсы переведены на бренд/палитру


## Ошибки при загрузке

```
[01:31:57 ERROR]: [EntrypointUtil] de/oliver/fancynpcs/loaders/FancyNpcsLoader has been compiled by a more recent version of the Java Runtime (class file version 69.0), this version of the Java Runtime only recognizes class file versions up to 65.0
java.lang.UnsupportedClassVersionError: de/oliver/fancynpcs/loaders/FancyNpcsLoader has been compiled by a more recent version of the Java Runtime (class file version 69.0), this version of the Java Runtime only recognizes class file versions up to 65.0
[01:32:05 ERROR]: [ModernPluginLoadingStrategy] Could not load 'plugins/.paper-remapped/ProtectionStones-2.10.6 (5).jar' in 'plugins/.paper-remapped'
```

## Архив

`7363c65031888623ec0954f48ee730866a27a2c03835d2058bdbd2b370586942  /home/runner/work/server-minecraft/server-minecraft/build/EnderWorld-1.21.11.zip`


## Скриншот

![превью](evidence/screenshot.png)

