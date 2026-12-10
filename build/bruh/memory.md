# Проверка памяти (реальный запуск)

- heap: **1536 МБ** (`start.sh`, тот же файл, что у игрока)
- сервер поднялся за: **46 с**
- RSS в пике на старте: **2480 МБ**
- RSS после 30 с работы: **2532 МБ**
- занято heap по JVM: **1297 МБ**
- потоков у сервера: **129**
- вердикт: **на грани** (порог 2380 МБ = heap × 1.55)

## Как росла память
```
  -    0 с: 0 МБ
  -   12 с: 1296 МБ
  -   24 с: 1565 МБ
  -   36 с: 2335 МБ
  -   46 с: 2480 МБ
  -   64 с: 2521 МБ
```

## Что занимает heap (топ классов)
```
   145.4 МБ   1875341  [B (java.base@21.0.13.1)
    75.1 МБ    910138  [Ljava.lang.Object; (java.base@21.0.13.1)
    66.7 МБ   2186786  java.util.HashMap$Node (java.base@21.0.13.1)
    41.3 МБ   1803025  java.lang.String (java.base@21.0.13.1)
    32.4 МБ    146795  [I (java.base@21.0.13.1)
    31.4 МБ    210548  [Ljava.util.HashMap$Node; (java.base@21.0.13.1)
    29.9 МБ     28159  [S (java.base@21.0.13.1)
    24.3 МБ    795327  java.util.concurrent.ConcurrentHashMap$Node (java.base@21.0.13.1)
    21.4 МБ    544657  [J (java.base@21.0.13.1)
    21.0 МБ    343537  net.minecraft.world.phys.AABB
    19.4 МБ    508732  java.util.LinkedHashMap$Entry (java.base@21.0.13.1)
    19.4 МБ    634405  com.mojang.datafixers.types.templates.Sum$SumType
```

## Память вне heap (Native Memory Tracking)
```
NMT недоступен (нужен флаг -XX:NativeMemoryTracking)
```

## JVM
```
3994:
 garbage-first heap   total 1572864K, used 1328577K [0x00000000a0000000, 0x0000000100000000)
  region size 8192K, 6 young (49152K), 1 survivors (8192K)
 Metaspace       used 428533K, committed 433920K, reserved 819200K
  class space    used 58149K, committed 60608K, reserved 425984K
```
