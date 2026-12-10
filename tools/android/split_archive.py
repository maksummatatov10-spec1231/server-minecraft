#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Разрезает архив сборки на две части для загрузки в Google Drive.

Запускать в Pydroid 3 (Android). Что делает:
  1. Находит архив в папке Download (по имени, а если не нашёл — берёт любой .zip).
  2. Создаёт рядом папку Anarchy_parts.
  3. Режет файл на две равные части с именами «1» и «2» (по ≤94 МБ).
  4. Пишет в ту же папку MANIFEST.txt: размеры и SHA256 всех трёх файлов.

Зачем: загрузить в Drive можно только файлы до 100 МБ, а архив 178 МБ.

Запуск в Pydroid 3: открыть этот файл и нажать ▶ (Play).
Если Pydroid попросит доступ к памяти — разрешить (Настройки → Разрешения).
"""

import glob
import hashlib
import os
import sys

# ---------------------------------------------------------------- настройки
DOWNLOAD_DIRS = [
    "/storage/emulated/0/Download",
    "/sdcard/Download",
    "/storage/emulated/0/Загрузки",
    "/sdcard/Загрузки",
]
OUT_DIRNAME = "Anarchy_parts"
# .zip в конце обязателен: без расширения Android-пикер (и Drive) эти файлы
# не показывает вообще. Сами части — половины архива, открывать их не надо.
PART_NAMES = ["Anarchy_part1.zip", "Anarchy_part2.zip"]
LEGACY_NAMES = ["1", "2"]        # как было в первой версии — удаляем
CHUNK = 4 * 1024 * 1024          # 4 МБ за раз, чтобы не съесть память телефона
MAX_PART = 94 * 1024 * 1024      # 94 МБ — с запасом под лимит Drive в 100 МБ

NAME_HINTS = ["anarchy", "lunacy", "1.21.11"]


def human(n):
    for unit in ("Б", "КБ", "МБ", "ГБ"):
        if n < 1024 or unit == "ГБ":
            return f"{n:.1f} {unit}" if unit != "Б" else f"{n} {unit}"
        n /= 1024.0


def existing_dir():
    for d in DOWNLOAD_DIRS:
        if os.path.isdir(d):
            return d
    raise SystemExit(
        "Не нашёл папку Download. Дай Pydroid 3 доступ к памяти:\n"
        "  Настройки Android → Приложения → Pydroid 3 → Разрешения → Файлы и медиа → Разрешить.\n"
        "Потом запусти скрипт снова."
    )


def find_archive(dl):
    """Ищем архив: сначала по подсказкам в имени, потом любой zip."""
    candidates = []
    for pattern in ("*.zip", "*.ZIP", "*.7z", "*.rar"):
        candidates += glob.glob(os.path.join(dl, pattern))

    if not candidates:
        return None

    # 1) самое вероятное — zip с Anarchy/Lunacy/1.21.11 в имени
    hinted = [c for c in candidates
              if any(h in os.path.basename(c).lower() for h in NAME_HINTS)]
    if hinted:
        return max(hinted, key=os.path.getsize)

    # 2) иначе самый большой .zip в папке
    zips = [c for c in candidates if c.lower().endswith(".zip")]
    if zips:
        return max(zips, key=os.path.getsize)

    return max(candidates, key=os.path.getsize)


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def split(src, out_dir):
    size = os.path.getsize(src)
    half = (size + 1) // 2                      # округляем вверх
    if half > MAX_PART:
        print(f"!  Половина выходит {human(half)} — больше 94 МБ.")
        print("   Всё равно режем пополам, но Drive может не принять.")
    print(f"Размер архива : {human(size)} ({size} байт)")
    print(f"Часть 1       : {human(half)} ({half} байт)")
    print(f"Часть 2       : {human(size - half)} ({size - half} байт)")
    print()

    os.makedirs(out_dir, exist_ok=True)
    paths = [os.path.join(out_dir, name) for name in PART_NAMES]
    limits = [half, size - half]
    done = 0
    with open(src, "rb") as fin:
        for path, limit in zip(paths, limits):
            written = 0
            with open(path, "wb") as fout:
                while written < limit:
                    block = fin.read(min(CHUNK, limit - written))
                    if not block:
                        raise SystemExit("Файл кончился раньше времени — он повреждён?")
                    fout.write(block)
                    written += len(block)
                    done += len(block)
                    pct = done * 100.0 / size
                    sys.stdout.write(
                        f"\r  записано {done * 100 // size:3d}%  "
                        f"({human(done)} из {human(size)})   ")
                    sys.stdout.flush()
            print(f"\n  готово: {os.path.basename(path)} — {human(written)}")
    return paths, size


def verify(src, paths):
    print("\nПроверяю, что части собираются обратно в исходник…")
    h_whole = hashlib.sha256()
    with open(src, "rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h_whole.update(block)
    h_join = hashlib.sha256()
    for path in paths:
        with open(path, "rb") as f:
            for block in iter(lambda: f.read(CHUNK), b""):
                h_join.update(block)
    ok = h_whole.hexdigest() == h_join.hexdigest()
    print(f"  SHA256 исходника : {h_whole.hexdigest()}")
    print(f"  SHA256 частей    : {h_join.hexdigest()}")
    print(f"  Совпадает        : {'ДА' if ok else 'НЕТ — не загружай, напиши мне'}")
    return ok, h_whole.hexdigest()


def cleanup_legacy(out_dir):
    """Убирает части без расширения от прошлого запуска."""
    for name in LEGACY_NAMES:
        old = os.path.join(out_dir, name)
        if os.path.isfile(old):
            try:
                os.remove(old)
                print(f"  удалил старый файл без расширения: {name}")
            except OSError:
                pass


def main():
    src_arg = sys.argv[1] if len(sys.argv) > 1 else None

    if src_arg:
        src = src_arg
        dl = os.path.dirname(os.path.abspath(src))
    else:
        dl = existing_dir()
        src = find_archive(dl)

    if not src or not os.path.isfile(src):
        raise SystemExit(
            f"Архив не найден в {dl}.\n"
            "Проверь, что файл лежит именно в папке Download, и что имя\n"
            "заканчивается на .zip (например: Anarchy by Lunacy 1.21.11.zip)."
        )

    print("=" * 62)
    print("  Резка архива на две части для загрузки в Drive")
    print("=" * 62)
    print(f"Архив: {src}")
    print()

    out_dir = os.path.join(dl, OUT_DIRNAME)
    os.makedirs(out_dir, exist_ok=True)
    cleanup_legacy(out_dir)
    paths, size = split(src, out_dir)
    ok, whole = verify(src, paths)

    manifest = os.path.join(out_dir, "MANIFEST.txt")
    with open(manifest, "w", encoding="utf-8") as f:
        f.write("source_name: " + os.path.basename(src) + "\n")
        f.write(f"source_size: {size}\n")
        f.write(f"source_sha256: {whole}\n")
        f.write("parts:\n")
        for path in paths:
            f.write(f"  {os.path.basename(path)}  {os.path.getsize(path)}  "
                    f"{sha256_of(path)}\n")
        f.write(f"reassembled_ok: {'yes' if ok else 'no'}\n")

    print()
    print("=" * 62)
    print(f"Готово. Папка: {out_dir}")
    for path in paths:
        print(f"  {os.path.basename(path):<20} {human(os.path.getsize(path))}")
    print(f"  MANIFEST.txt — контрольные суммы (не удаляй)")
    print()
    print("Дальше: загрузи в Drive оба файла Anarchy_part*.zip и напиши мне.")
    print("Открывать эти половинки не нужно — они собираются обратно в архив.")
    print("=" * 62)


if __name__ == "__main__":
    main()
