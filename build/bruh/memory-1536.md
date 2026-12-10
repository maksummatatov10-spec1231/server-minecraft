# Проверка памяти (реальный запуск)

- heap: **1536 МБ** (`start.sh`, тот же файл, что у игрока)
- сервер поднялся за: **52 с**
- RSS в пике на старте: **2513 МБ**
- RSS после 30 с работы: **2560 МБ**
- занято heap по JVM: **1430 МБ**
- вердикт: **на грани** (порог 2380 МБ = heap × 1.55)

## Как росла память
```
  -    0 с: 0 МБ
  -   12 с: 1052 МБ
  -   24 с: 1495 МБ
  -   36 с: 2154 МБ
  -   48 с: 2466 МБ
  -   61 с: 2542 МБ
  -   79 с: 2560 МБ
```

## Что занимает heap (топ классов)
```
   146.2 МБ   1874890  [B (java.base@21.0.13.1)
    75.0 МБ    905478  [Ljava.lang.Object; (java.base@21.0.13.1)
    66.7 МБ   2187119  java.util.HashMap$Node (java.base@21.0.13.1)
    41.3 МБ   1802668  java.lang.String (java.base@21.0.13.1)
    32.4 МБ    146678  [I (java.base@21.0.13.1)
    31.4 МБ    210513  [Ljava.util.HashMap$Node; (java.base@21.0.13.1)
    29.6 МБ     24313  [S (java.base@21.0.13.1)
    24.3 МБ    795228  java.util.concurrent.ConcurrentHashMap$Node (java.base@21.0.13.1)
    21.4 МБ    544313  [J (java.base@21.0.13.1)
    21.0 МБ    343540  net.minecraft.world.phys.AABB
    19.4 МБ    508702  java.util.LinkedHashMap$Entry (java.base@21.0.13.1)
    19.4 МБ    634405  com.mojang.datafixers.types.templates.Sum$SumType
```

## JVM
```
3984:
 garbage-first heap   total 1572864K, used 1464061K [0x00000000a0000000, 0x0000000100000000)
  region size 8192K, 19 young (155648K), 1 survivors (8192K)
 Metaspace       used 428437K, committed 433792K, reserved 819200K
  class space    used 58124K, committed 60416K, reserved 425984K
```
