# Проверка памяти (реальный запуск)

- heap: **1024 МБ** (`start.sh`, тот же файл, что у игрока)
- сервер поднялся за: **70 с**
- RSS в пике на старте: **2560 МБ**
- RSS после 30 с работы: **2647 МБ**
- занято heap по JVM: **1197 МБ**
- вердикт: **не влезает** (порог 1587 МБ = heap × 1.55)

## Как росла память
```
  -    0 с: 0 МБ
  -   12 с: 953 МБ
  -   24 с: 1298 МБ
  -   36 с: 1693 МБ
  -   48 с: 2455 МБ
  -   60 с: 2514 МБ
  -   70 с: 2560 МБ
  -   88 с: 2630 МБ
```

## Что занимает heap (топ классов)
```
   155.2 МБ   1861927  [B (java.base@21.0.13.1)
    84.8 МБ   1030151  [Ljava.lang.Object; (java.base@21.0.13.1)
    66.7 МБ   2185307  java.util.HashMap$Node (java.base@21.0.13.1)
    41.0 МБ   1790124  java.lang.String (java.base@21.0.13.1)
    40.2 МБ    579410  [J (java.base@21.0.13.1)
    39.7 МБ    106082  [S (java.base@21.0.13.1)
    34.0 МБ    161258  [I (java.base@21.0.13.1)
    31.1 МБ    205996  [Ljava.util.HashMap$Node; (java.base@21.0.13.1)
    24.5 МБ    801735  java.util.concurrent.ConcurrentHashMap$Node (java.base@21.0.13.1)
    21.0 МБ    343643  net.minecraft.world.phys.AABB
    19.4 МБ    634405  com.mojang.datafixers.types.templates.Sum$SumType
    19.1 МБ    500882  java.util.LinkedHashMap$Entry (java.base@21.0.13.1)
```

## JVM
```
3676:
 garbage-first heap   total 1572864K, used 1225660K [0x00000000a0000000, 0x0000000100000000)
  region size 8192K, 8 young (65536K), 2 survivors (16384K)
 Metaspace       used 429849K, committed 434752K, reserved 819200K
  class space    used 58202K, committed 60352K, reserved 425984K
```
