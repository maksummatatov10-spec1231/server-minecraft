# Сборка EnderWorld 1.21.11 — результат прогона

## Сервер поднялся

- строка Done не найдена
- версия по ping: **Purpur 1.21.11**, protocol `774`
- слоты: 0 / 100
- MOTD: `&x&7&B&0&F&E&0E&x&8&F&2&E&E&An&x&A&3&4&D&F&4d&x&B&2&6&E&F&Ae&x&C&0&8&F&F&Dr&x&C&E&A&B&F&FW&x&D&D&C&3&F&Fo&x&D&C&B&F&F&Cr&x&A&B&6&7&E&El&x&7&B&0&F&E&0d &8✦ &#C79`

## Плагины

Загружено: **52**

```
ARM-TnT  AdvancedPortals  AutoMine  AxShulkers  BeastLib  BeastWithdraw  BetterTalismans  ClearLag  CommandTimer  ConsoleSpamFixReborn  Craftorithm  CrazyCrates  DecentHolograms  DeluxeMenus  DonateCase  ExcellentEconomy  ExcellentEnchants  FancyHolograms  FancyNpcs  FastAsyncWorldEdit  GreatCombat  GrimAC  ItemCooldown  ItemEditor  LWRespawn  Libb  LuckPerms  LunaAirDrop  Multiverse-Core  MyCommand  NBTAPI  PeacefulAuction  PlaceholderAPI  PlayerPoints  ProtectionStones  ProtocolLib  SkinsRestorer  StPvpRoom  SunLight  TAB  TimeIsMoney  TreexBuyer  TreexClans  UltraCosmetics  Vault  ViaBackwards  ViaVersion  VioTrap  WorldGuard  ajLeaderboards  nightcore  packetevents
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
- ядро заменено: Purpur 1.21.11 (57705084 байт, md5 ok), старый Paper сохранён как server-paper-original.jar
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
[01:41:48 ERROR]: [Multiverse-Core] Failed to autoload world 'world': Failure{reason=WORLD_FOLDER_INVALID}: World 'world' folder contents does not seem to be a valid world! Make sure it contains the correct world structure of data and region folders.
[01:41:48 ERROR]: [Multiverse-Core] Failed to autoload world 'world_nether': Failure{reason=WORLD_FOLDER_INVALID}: World 'world_nether' folder contents does not seem to be a valid world! Make sure it contains the correct world structure of data and region folders.
[01:41:48 ERROR]: [Multiverse-Core] Failed to autoload world 'world_the_end': Failure{reason=WORLD_FOLDER_INVALID}: World 'world_the_end' folder contents does not seem to be a valid world! Make sure it contains the correct world structure of data and region folders.
[01:41:59 ERROR]: [org.bukkit.configuration.serialization.ConfigurationSerialization] Could not call method 'public static org.bukkit.Location org.bukkit.Location.deserialize(java.util.Map)' of class org.bukkit.Location for deserialization
[01:41:59 ERROR]: [org.bukkit.configuration.serialization.ConfigurationSerialization] Could not call method 'public static org.bukkit.Location org.bukkit.Location.deserialize(java.util.Map)' of class org.bukkit.Location for deserialization
[01:41:59 ERROR]: [org.bukkit.configuration.serialization.ConfigurationSerialization] Could not call method 'public static org.bukkit.Location org.bukkit.Location.deserialize(java.util.Map)' of class org.bukkit.Location for deserialization
[01:41:59 ERROR]: [LunaAirDrop] Ошибка мира в аирдропе altar статическая локация не загружена!
[01:41:59 ERROR]: [LunaAirDrop] Ошибка мира в аирдропе bigtower статическая локация не загружена!
[01:41:59 ERROR]: [LunaAirDrop] Ошибка мира в аирдропе mush статическая локация не загружена!
```

## Архив

`48a7fc2af2ff3bf16fcb13b263710d9d8e47e9a44ae017b00fb8a1649bdff8b6  /home/runner/work/server-minecraft/server-minecraft/build/EnderWorld-1.21.11.zip`


## Скриншот

![превью](evidence/screenshot.png)

