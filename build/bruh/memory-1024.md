# Проверка памяти

Сервер не поднялся с heap 1024 МБ за 300 с.

```
curred while enabling SKLibrary v1.15.3 (Is it up to date?)
java.lang.OutOfMemoryError: Metaspace
[05:22:41 INFO]: [SKLibrary] Disabling SKLibrary v1.15.3
[05:22:41 WARN]: **** SERVER IS RUNNING IN OFFLINE/INSECURE MODE!
[05:22:41 WARN]: The server will make no attempt to authenticate usernames. Beware.
[05:22:41 WARN]: While this makes the game possible to play without internet access, it also opens up the ability for hackers to connect with any username they choose.
[05:22:41 WARN]: To change this, set "online-mode" to "true" in the server.properties file.
[05:22:41 INFO]: Preparing level "world"
[05:22:42 ERROR]: Encountered an unexpected exception
java.lang.OutOfMemoryError: Metaspace
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[32;1m----------------------------------------------[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[32;1m    +===================+[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[32;1m    |   SkinsRestorer   |[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[32;1m    |-------------------|[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[32;1m    |    [31;1mError Mode[32;1m    |[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[32;1m    +===================+[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[32;1m----------------------------------------------[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[36;1m    Version: [32;1m15.12.6[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[36;1m    Commit: [32;1mc8c321f[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[32;1m    This is the latest version![0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[32;1m----------------------------------------------[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[34;1mDo you have issues? Read our troubleshooting guide: [33;1mhttps://skinsrestorer.net/docs/troubleshooting[0;39m
[05:22:42 INFO]: [33;1m[[32;22mSkinsRestorer[33;1m] [0;39m[34;1mWant to support SkinsRestorer or receive priority support? Become a supporter: [33;1mhttps://skinsrestorer.net/pricing[0;39m
[05:22:43 ERROR]: This crash report has been saved to: /home/runner/work/server-minecraft/server-minecraft/work/BRUH/crash-reports/crash-2026-12-10_05.22.43-server.txt
[05:22:43 INFO]: Stopping server
[05:22:43 INFO]: [SkinsRestorer] Disabling SkinsRestorer v15.12.6
[05:22:43 INFO]: [BruhFunBattlepass] Disabling BruhFunBattlepass v1.0.0
[05:22:43 INFO]: [PlugManX] Disabling PlugManX v3.0.2
[05:22:43 INFO]: [TerraformGenerator] Disabling TerraformGenerator v26.1.0
[05:22:43 INFO]: [BruhFunItems] Disabling BruhFunItems v1.0.0
[05:22:43 INFO]: [BruhFunDMarket] Disabling BruhFunDMarket v1.0.0
[05:22:43 INFO]: [BruhFunSettings] Disabling BruhFunSettings v1.0.0
[05:22:43 INFO]: [WorldEdit] Disabling WorldEdit v7.4.2+7450-eb8e82c
[05:22:44 INFO]: Unregistering com.sk89q.worldedit.bukkit.BukkitServerInterface from WorldEdit
[05:22:44 INFO]: [PlayerPoints] Disabling PlayerPoints v3.2.7
[05:22:44 INFO]: [Vault] Disabling Vault v1.7.3-b131
[05:22:44 INFO]: [LuckPerms] Disabling LuckPerms v5.4.150
[05:22:44 INFO]: [LuckPerms] Starting shutdown process...
[05:22:44 INFO]: [LuckPerms] Closing storage...
[05:22:44 INFO]: [LuckPerms] Goodbye!
[05:22:44 INFO]: Saving players
[05:22:44 INFO]: Saving worlds
[05:22:44 INFO]: ThreadedChunkStorage: All dimensions are saved
[05:22:44 INFO]: Waiting for all RegionFile I/O tasks to complete...
[05:22:44 INFO]: All RegionFile I/O tasks to complete
[05:22:44 INFO]: [MoonriseCommon] Awaiting termination of worker pool for up to 60s...
[05:22:44 INFO]: [MoonriseCommon] Awaiting termination of I/O pool for up to 60s...
[05:22:44 INFO]: [Leaf] Waiting for entity tracker executor to shutdown...
[05:22:44 INFO]: [Leaf] Waiting for mob pathfinding executor to shutdown...

```
