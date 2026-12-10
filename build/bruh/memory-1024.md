# Проверка памяти (реальный запуск)

- heap: **1024 МБ** (`start.sh`, тот же файл, что у игрока)
- сервер поднялся за: **60 с**
- RSS в пике на старте: **2577 МБ**
- RSS после 30 с работы: **2647 МБ**
- занято heap по JVM: **1316 МБ**
- потоков у сервера: **132**
- вердикт: **не влезает** (порог 1587 МБ = heap × 1.55)

## Как росла память
```
  -    0 с: 0 МБ
  -   12 с: 1173 МБ
  -   24 с: 1553 МБ
  -   36 с: 2263 МБ
  -   48 с: 2479 МБ
  -   60 с: 2577 МБ
  -   75 с: 2634 МБ
```

## Что занимает heap (топ классов)
```
   172.9 МБ   1886742  [B (java.base@21.0.13.1)
   134.9 МБ   1699986  [Ljava.lang.Object; (java.base@21.0.13.1)
    88.1 МБ    637809  [J (java.base@21.0.13.1)
    85.6 МБ    187488  [I (java.base@21.0.13.1)
    71.9 МБ     62916  [Ljdk.internal.vm.FillerElement; (java.base@21.0.13.1)
    66.7 МБ   2186353  java.util.HashMap$Node (java.base@21.0.13.1)
    46.7 МБ    169470  [S (java.base@21.0.13.1)
    41.3 МБ   1803933  java.lang.String (java.base@21.0.13.1)
    31.2 МБ    207739  [Ljava.util.HashMap$Node; (java.base@21.0.13.1)
    24.5 МБ    803104  java.util.concurrent.ConcurrentHashMap$Node (java.base@21.0.13.1)
    21.0 МБ    344415  net.minecraft.world.phys.AABB
    19.4 МБ    634405  com.mojang.datafixers.types.templates.Sum$SumType
```

## Память вне heap (Native Memory Tracking)
```
NMT недоступен (нужен флаг -XX:NativeMemoryTracking)
```

## JVM
```
3663:
 garbage-first heap   total 1572864K, used 1347377K [0x00000000a0000000, 0x0000000100000000)
  region size 8192K, 9 young (73728K), 1 survivors (8192K)
 Metaspace       used 431161K, committed 435968K, reserved 819200K
  class space    used 58362K, committed 60480K, reserved 425984K
```
