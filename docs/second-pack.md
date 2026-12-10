# Вторая сборка: как передать её агенту

Путь `/storage/emulated/0/Download/BRUHSTUDIO V3.1 [PRO].zip` — это телефон, из моей
песочницы он недоступен. Рабочая схема: **нарезать на части → загрузить на Google Drive →
дать ссылки**. Дальше всё автоматически.

## 1. Нарезать (на телефоне или на компьютере)

Скрипт: `tools/ew/split_archive.py` (Python 3, без зависимостей).

```bash
python3 tools/ew/split_archive.py split "BRUHSTUDIO V3.1 [PRO].zip" --part-size 900M
```

Получится:

```
BRUHSTUDIO V3.1 [PRO].zip.part001   ~900 МБ
BRUHSTUDIO V3.1 [PRO].zip.part002   ~700 МБ
BRUHSTUDIO V3.1 [PRO].zip.parts.json   ← манифест: размеры и sha256 каждой части
```

`--part-size 900M` — с запасом под лимиты бесплатного Drive (он режет на 2 ГБ, но
части по 900 МБ надёжнее: каждая загружается как обычный файл). Если нужен `.zip`
на каждую часть (некоторые формы Drive их любят больше) — добавь `--also-zip`.

Проверить, что части складываются в исходник, можно в любой момент:

```bash
python3 tools/ew/split_archive.py verify .            # размеры
python3 tools/ew/split_archive.py join . --out /tmp/x.zip   # склейка + сверка sha256
```

## 2. Загрузить на Drive и дать ссылки

Загрузи все `part001…` и `.parts.json` в одну папку, включи «Доступ по ссылке»
и пришли мне ссылки (или просто ID файлов) — по одной на строку. Их можно
положить в файл `packs/bruh.links` в репозитории, формат:

```
https://drive.google.com/file/d/<id>/view?usp=sharing
https://drive.google.com/file/d/<id>/view?usp=sharing
```

## 3. Что произойдёт дальше

Любой из двух путей (делаю я):

```bash
# локально / на раннере
python3 tools/ew/fetch_pack.py packs/bruh.links --dir work/parts --join
python3 tools/ew/analyze_pack.py unpack work/parts/pack.zip work/BRUH
python3 tools/ew/analyze_pack.py analyze work/BRUH --out build/bruh
```

или кнопкой: **Actions → pack → Run workflow**, вставить ссылки в поле
`drive_links`. Воркфлоу скачает части, склеит, распакует и выдаст:

- `INVENTORY.md` — ядро, все миры с размерами, таблица всех плагинов
  (файл / имя / версия / api-version), отсутствующие `ops.json` и `whitelist.json`;
- список подозрительного кода: `Runtime.exec`, вебхуки Discord, `URLClassLoader`,
  авто-OP, чтение `.ssh`/`.wallet.dat`, битые jar;
- `bruh-yaml.txt` — проверка всех конфигов на битый YAML.

## 4. Дальше по твоему списку

После разбора я: сверю версии всех плагинов с последними релизами (как в `ENDERWORLD.md`),
проверю ядро и заменю Paper/Purpur на актуальный Purpur 1.21.11, прогоню сервер,
починю все ошибки и предупреждения из лога, и отдам такой же архив + справочник по плагинам.
