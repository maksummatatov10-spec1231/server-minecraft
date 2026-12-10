#!/usr/bin/env python3
"""Ремонт jar'ов сборки: битые `libraries` и заглушки версий в plugin.yml.

`BruhFunUtils` объявляет в plugin.yml библиотеку `t.me.bruhstudio:bruhfunutils-libraries`,
которой нет ни в одном публичном репозитории Maven. Paper падает на её резолве
(«Error resolving libraries»), плагин не включается, а `BruhFunEvents` следом падает
с `NoClassDefFoundError: ...bruhfunutils.module.ModuleContext`.

Лечение: если нужные классы библиотеки лежат в другом jar этой же сборки,
переносим их внутрь сломанного jar'а и чистим `libraries` в его plugin.yml.
Оригинал сохраняем в `plugins/_backup/`.

    python3 tools/ew/fix_jars.py <корень сборки> [--apply]
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from relocate import rewrite_class  # noqa: E402

BACKUP = "_backup"
SIGN = ("META-INF/MANIFEST.MF",)


def plugins_dir(root: str) -> str | None:
    """Папка plugins с jar'ами. Пустую копию (вложенные EnderWorld/...) не берём:
    в архиве их несколько, и ремонт уходил в пустышку ("папки plugins нет")."""
    cands = [os.path.join(root, "plugins")]
    try:
        cands += [os.path.join(root, x, "plugins")
                  for x in sorted(os.listdir(root)) if os.path.isdir(os.path.join(root, x))]
    except OSError:
        pass
    fallback = None
    for d in cands:
        if not os.path.isdir(d):
            continue
        if any(n.endswith(".jar") for n in os.listdir(d)):
            return d
        fallback = fallback or d
    return fallback


def read_simpleyml(text: str) -> dict:
    """plugin.yml — простой YAML; берём только нужные ключи, без зависимостей."""
    out: dict[str, object] = {}
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^([A-Za-z0-9_.-]+):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val == "" and i + 1 < len(lines) and lines[i + 1].lstrip().startswith("-"):
                items, j = [], i + 1
                while j < len(lines) and lines[j].lstrip().startswith("-"):
                    items.append(lines[j].lstrip()[1:].strip().strip("'\""))
                    j += 1
                out[key] = items
                i = j
                continue
            out[key] = val.strip("'\"")
        i += 1
    return out


def jar_plugin_yml(z: zipfile.ZipFile) -> tuple[str, str] | tuple[None, None]:
    for name in z.namelist():
        if name.endswith("plugin.yml") and name.count("/") <= 1:
            return name, z.read(name).decode("utf-8", "replace")
    return None, None


def scan(plug: str, log: list[str] | None = None) -> tuple[list[dict], dict[str, list[str]]]:
    info, owners = [], {}
    for f in sorted(os.listdir(plug)):
        if not f.endswith(".jar"):
            continue
        path = os.path.join(plug, f)
        try:
            with zipfile.ZipFile(path) as z:
                yml_name, yml = jar_plugin_yml(z)
                if not yml:
                    continue
                meta = read_simpleyml(yml)
                libs = meta.get("libraries") or []
                if isinstance(libs, str):
                    libs = [libs] if libs else []
                info.append({"file": f, "meta": meta, "libraries": libs, "yml_name": yml_name})
                for name in z.namelist():
                    if name.endswith(".class") and name.startswith("t/me/bruhstudio/"):
                        owners.setdefault(name.rsplit("/", 1)[0], []).append(f)
        except (zipfile.BadZipFile, OSError) as ex:
            info.append({"file": f, "meta": {}, "libraries": [], "yml_name": None})
            if log is not None:
                # в архиве пака есть jar'ы, которые не читаются как zip целиком
                # (FancyNpcs, Overlapped entries) — это не повод падать
                log.append(f"- `{f}`: jar не читается ({type(ex).__name__}) — пропускаю")
    return info, owners


def class_refs(data: bytes) -> set[str]:
    """Классы, на которые ссылается .class (по constant pool)."""
    try:
        if data[:4] != b"\xca\xfe\xba\xbe":
            return set()
        # cp_count — это «число записей + 1»; раньше условие выхода было
        # len(utf8) < n + 2, цикл всегда доходил до тегов полей и отдавал пустое
        # множество: ремонт «не видел» ни одной ссылки на классы
        n = int.from_bytes(data[8:10], "big")
        i, utf8, idx = 10, [], 1
        while idx < n and i < len(data):
            tag = data[i]
            if tag == 1:
                ln = int.from_bytes(data[i + 1:i + 3], "big")
                utf8.append(data[i + 3:i + 3 + ln].decode("utf-8", "replace"))
                i += 3 + ln
                idx += 1
                continue
            if tag in (7, 8, 16, 19, 20):
                i += 3
            elif tag in (15,):
                i += 4
            elif tag in (3, 4, 9, 10, 11, 12, 17, 18):
                i += 5
            elif tag in (5, 6):
                i += 9
                idx += 2  # long/double занимают две записи
                utf8.extend([None, None])
                continue
            else:
                return set()
            utf8.append(None)
            idx += 1
        return {u for u in utf8 if u and "/" in u and " " not in u and
                all(c.isalnum() or c in "_/$" for c in u)}
    except Exception:  # noqa: BLE001
        return set()


def resolve_artifact(coord: str) -> str:
    """group:artifact:packaging:version → путь package/artifact/version/artifact-version.jar"""
    parts = coord.split(":")
    if len(parts) < 3:
        return ""
    group, artifact = parts[0], parts[1]
    version = parts[-1]
    base = group.replace(".", "/")
    return f"{base}/{artifact}/{version}/{artifact}-{version}.jar"


# координаты, которых нет в публичных Maven-репозиториях (их и чиним);
# всё остальное Paper спокойно скачивает с Maven Central
PRIVATE_GROUPS = ("t.me.bruhstudio",)


def namespace_of(coord: str) -> str:
    """Пространство классов, которое даёт артефакт: group/artifact без -libraries/-lib."""
    parts = coord.split(":")
    if len(parts) < 2:
        return ""
    base = re.sub(r"-(libraries|lib|core|common)$", "", parts[1])
    return f"{parts[0].replace('.', '/')}/{base}"


def is_private(coord: str) -> bool:
    return any(coord.startswith(g) for g in PRIVATE_GROUPS)


def repair(root: str, apply: bool) -> list[str]:
    plug = plugins_dir(root)
    if not plug:
        return ["папки plugins нет — нечего чинить"]
    log: list[str] = []
    repaired: set[str] = set()
    info, owners = scan(plug, log)

    for item in info:
        if not item["libraries"]:
            continue
        f = item["file"]
        missing = []
        for coord in item["libraries"]:
            if not is_private(coord):
                continue  # публичный артефакт: Paper скачает его сам
            pkg = namespace_of(coord)
            providers = sorted({o for p, files in owners.items()
                                if p.startswith(pkg) for o in files if o != f})
            if providers:
                missing.append((coord, pkg, providers))
            else:
                log.append(f"- `{f}`: библиотека `{coord}` не найдена ни в одном jar — "
                           f"классы `{pkg}` отсутствуют во всей сборке")
        if not missing:
            continue
        for coord, pkg, providers in missing:
            log.append(f"- `{f}`: классы `{pkg}` нашлись в {', '.join(f'`{p}`' for p in providers)} — "
                       f"переношу внутрь и убираю `libraries: {coord}`")
            if not apply:
                continue
            src = os.path.join(plug, f)
            backup = os.path.join(plug, BACKUP)
            os.makedirs(backup, exist_ok=True)
            if not os.path.exists(os.path.join(backup, f)):
                shutil.copy2(src, os.path.join(backup, f))
            tmp = src + ".tmp"
            with zipfile.ZipFile(src) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
                for it in zin.infolist():
                    if it.filename.lower().startswith("meta-inf/") and it.filename.upper().endswith(
                            (".SF", ".RSA", ".DSA")):
                        continue
                    data = zin.read(it.filename)
                    if it.filename == item["yml_name"]:
                        data = strip_libraries(data.decode("utf-8", "replace")).encode("utf-8")
                    zout.writestr(it, data)
                need = missing_classes(plug, f, providers, pkg)
                if len(need) > 3000:
                    log.append(f"  ! подозрительно много классов ({len(need)}) — пропускаю, "
                               f"проверь неймспейс `{pkg}`")
                    os.remove(tmp)
                    continue
                for name, data in need.items():
                    zout.writestr(name, data)
                log.append(f"  перенесено классов: {len(need)}")
            os.replace(tmp, src)
            repaired.add(f)
            log.append(f"  пересобран `{f}` (оригинал в `plugins/{BACKUP}/`)")

    # добираем классы, которые нужны уже починенным jar'ам, но лежат в других плагинах
    for item in info:
        f = item["file"]
        if not item["libraries"]:
            continue
        try:
            found = hunt_missing(plug, f)
        except (zipfile.BadZipFile, OSError):
            continue
        if not found:
            continue
        # Копировать классы между плагинами нельзя: сборка — это набор плагинов
        # одного автора с общими пакетами, и подмешивание чужих версий ломает
        # инициализацию (BMenu API is not enabled, zip file closed). Только отчёт.
        with zipfile.ZipFile(os.path.join(plug, f)) as _z:
            have = set(_z.namelist())
        need = [k for k, _ in found if k not in have]
        if not need:
            continue
        srcs = sorted({p for k, ps in found if k in need for p in ps})
        log.append(f"- `{f}`: {len(need)} классов нет внутри, есть в "
                   f"{', '.join(f'`{p}`' for p in srcs[:4])}"
                   f"{' и др.' if len(srcs) > 4 else ''} — копирование между плагинами "
                   f"не делаю: общий пакет `t/me/bruhstudio` и подмена классов ломает "
                   f"инициализацию (проверено: 62 ошибки, `zip file closed`)")
        continue
        src = os.path.join(plug, f)
        tmp = src + ".tmp"
        with zipfile.ZipFile(src) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
            for it in zin.infolist():
                zout.writestr(it, zin.read(it.filename))
            # имя owners нельзя переиспользовать: это словарь «пакет → jar'ы»,
            # который нужен ниже (было AttributeError: 'tuple' has no 'rsplit')
            for path, providers in found:
                src_jar = os.path.join(plug, providers[0])
                try:
                    with zipfile.ZipFile(src_jar) as zp:
                        zout.writestr(path, zp.read(path))
                except (KeyError, zipfile.BadZipFile, OSError):
                    continue
        os.replace(tmp, src)
        log.append(f"  дополнено классов: {len(need)} из `{found[0][1][0]}`")

    # чужие библиотеки под нужное имя: плагин ждёт их в своём пакете
    for item in info:
        f = item["file"]
        try:
            missing = hunt_missing(plug, f)
        except (zipfile.BadZipFile, OSError):
            continue
        # hunt_missing отдаёт пары (класс, jar'ы): дальше работаем с именами классов,
        # иначе появлялось AttributeError: 'tuple' object has no attribute 'rsplit'
        missing_names = [k for k, _ in missing] if missing and isinstance(missing[0], tuple) else list(missing)
        relocs = found_relocations(plug, f, missing_names)
        # Совпадение по простому имени — не «чужой пакет»: у сборки общий пакет
        # t/me/bruhstudio, и почти каждый класс есть в нескольких плагинах.
        # Поэтому показываем только случаи, где путь внутри jar реально другой.
        foreign = [(path, src) for path, src in relocs if src[1] != path]
        if foreign:
            jars: dict[str, int] = {}
            for _path, (src_jar, _src_path) in foreign:
                jars[src_jar] = jars.get(src_jar, 0) + 1
            top = sorted(jars.items(), key=lambda kv: -kv[1])[:3]
            pairs = ", ".join(f"`{j}` — {n}" for j, n in top)
            log.append(f"- `{f}`: {len(foreign)} классов лежат в чужих jar под другим путём "
                       f"({pairs}{' и др.' if len(jars) > 3 else ''}) — перенос под нужное имя "
                       f"не делаю: одноимённый класс с другим содержимым ломает загрузку")
        added = 0
        if added and apply:
            log.append(f"  добавлено после переноса: {added} классов")

    # версии-заглушки в plugin.yml (${project.version}) ломают отчёты и PlaceholderAPI
    for item in info:
        ver = str(item["meta"].get("version", ""))
        if "${" not in ver:
            continue
        log.append(f"- `{item['file']}`: версия в plugin.yml — заглушка `{ver}`")
        if not apply:
            continue
        src = os.path.join(plug, item["file"])
        backup = os.path.join(plug, BACKUP)
        os.makedirs(backup, exist_ok=True)
        if not os.path.exists(os.path.join(backup, item["file"])):
            shutil.copy2(src, os.path.join(backup, item["file"]))
        tmp = src + ".tmp"
        with zipfile.ZipFile(src) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
            for it in zin.infolist():
                data = zin.read(it.filename)
                if it.filename == item["yml_name"]:
                    text = data.decode("utf-8", "replace")
                    text = re.sub(r"(?m)^version:.*$", "version: 1.0.0", text, count=1)
                    data = text.encode("utf-8")
                zout.writestr(it, data)
        os.replace(tmp, src)
        log.append("  версия проставлена как `1.0.0`")
    return log


# чиним только «свои» пакеты сборки: тянуть в плагин классы ядра/библиотек нельзя
OWN_PREFIXES = ("t/me/bruhstudio/",)


def hunt_missing(plug: str, target: str, prefixes: tuple[str, ...] = OWN_PREFIXES) -> list[tuple[str, list[str]]]:
    """Классы, на которые ссылается target, но которых нет ни в нём, ни в других jar."""
    with zipfile.ZipFile(os.path.join(plug, target)) as zt:
        have = set(zt.namelist())
        refs: set[str] = set()
        for name in zt.namelist():
            if name.endswith(".class"):
                refs |= class_refs(zt.read(name))
    want = {r + ".class" for r in refs
            if prefixes and r.startswith(prefixes)} - have
    found: dict[str, list[str]] = {}
    for f in sorted(os.listdir(plug)):
        if not f.endswith(".jar") or f == target:
            continue
        try:
            with zipfile.ZipFile(os.path.join(plug, f)) as z:
                names = set(z.namelist())
        except (zipfile.BadZipFile, OSError):
            continue
        for w in want:
            if w in names:
                found.setdefault(w, []).append(f)
    return sorted((k, v) for k, v in found.items())


def missing_classes(plug: str, target: str, providers: list[str], pkg: str) -> dict[str, bytes]:
    """Транзитивное замыкание: какие классы из providers нужны target, но у него их нет."""
    with zipfile.ZipFile(os.path.join(plug, target)) as zt:
        have = set(zt.namelist())
    pool: dict[str, tuple[str, bytes]] = {}
    for provider in providers:
        try:
            with zipfile.ZipFile(os.path.join(plug, provider)) as zp:
                for name in zp.namelist():
                    if name.endswith(".class") and name.startswith(pkg):
                        pool[name] = (provider, zp.read(name))
        except (zipfile.BadZipFile, OSError):
            continue
    todo = [n for n in pool if n not in have]
    out: dict[str, bytes] = {}
    while todo:
        name = todo.pop()
        if name in out or name in have or name not in pool:
            continue
        out[name] = pool[name][1]
        for ref in class_refs(out[name]):
            cand = ref + ".class"
            if cand in pool and cand not in have and cand not in out:
                todo.append(cand)
    return out


def find_class(plug: str, simple: str) -> tuple[str, str] | None:
    """Ищет класс по имени файла во всех jar: возвращает (jar, путь внутри jar)."""
    for f in sorted(os.listdir(plug)):
        if not f.endswith(".jar"):
            continue
        try:
            with zipfile.ZipFile(os.path.join(plug, f)) as z:
                for name in z.namelist():
                    if name.endswith("/" + simple) or name == simple:
                        return f, name
        except (zipfile.BadZipFile, OSError):
            continue
    return None


def found_relocations(plug: str, target: str, missing: list[str]) -> list[tuple[str, tuple[str, str]]]:
    out = []
    for path in missing:
        simple = path.rsplit("/", 1)[-1]
        hit = find_class(plug, simple)
        if hit:
            out.append((path, hit))
    return out


def relocate_into(plug: str, target: str, missing: list[str], log: list[str], apply: bool) -> int:
    """Переносит найденные под чужими пакетами классы под ожидаемые имена."""
    pairs = found_relocations(plug, target, missing)
    if not pairs:
        return 0
    if not apply:
        return 0
    src = os.path.join(plug, target)
    # собираем: старый пакет → новый пакет
    plans: dict[tuple[str, str, str], None] = {}
    for path, (src_jar, src_path) in pairs:
        old_pkg = src_path.rsplit("/", 1)[0]
        new_pkg = path.rsplit("/", 1)[0]
        plans[(src_jar, old_pkg, new_pkg)] = None
    added = 0
    tmp = src + ".tmp"
    copies: dict[str, bytes] = {}
    for (src_jar, old_pkg, new_pkg) in plans:
        try:
            with zipfile.ZipFile(os.path.join(plug, src_jar)) as zp:
                for name in zp.namelist():
                    if not name.startswith(old_pkg + "/"):
                        continue
                    data = zp.read(name)
                    if name.endswith(".class"):
                        data = rewrite_class(data, old_pkg.encode(), new_pkg.encode())
                    copies[new_pkg + name[len(old_pkg):]] = data
                    added += 1
        except (zipfile.BadZipFile, OSError):
            continue
        log.append(f"  `{old_pkg}` → `{new_pkg}` (из `{src_jar}`)")
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        have = set(zin.namelist())
        for it in zin.infolist():
            zout.writestr(it, zin.read(it.filename))
        for name, data in copies.items():
            if name not in have:
                zout.writestr(name, data)
    os.replace(tmp, src)
    return added


def bundle_from_plugin(plug: str, source_jar: str, old: str, new: str, target: str,
                       log: list[str], apply: bool) -> int:
    """Скопировать пакет old→new из другого jar'а сборки вместе с его зависимостями."""
    src = os.path.join(plug, source_jar)
    dst = os.path.join(plug, target)
    if not (os.path.exists(src) and os.path.exists(dst)):
        log.append(f"- нет `{source_jar}` или `{target}` — пропускаю")
        return 0
    old = old.replace(".", "/")
    new = new.replace(".", "/")
    old_b, new_b = old.encode(), new.encode()
    with zipfile.ZipFile(dst) as zd:
        have = set(zd.namelist())
    copy: dict[str, bytes] = {}
    with zipfile.ZipFile(src) as zs:
        names = set(zs.namelist())
        for n in names:
            if n.startswith(old + "/") and n.endswith(".class"):
                copy[new + n[len(old):]] = rewrite_class(zs.read(n), old_b, new_b)
        if not copy:
            log.append(f"- `{source_jar}`: пакета `{old}` нет — пропускаю")
            return 0
        added_dep = True
        while added_dep:
            added_dep = False
            missing = set()
            for data in copy.values():
                for ref in class_refs(data):
                    path = ref + ".class"
                    if path not in copy and path not in have:
                        missing.add(path)
            for m in missing:
                if m in names:
                    copy[m] = zs.read(m)  # зависимости копируем без переноса
                    added_dep = True
    new_files = {k: v for k, v in copy.items() if k not in have}
    if not apply:
        log.append(f"- `{target}`: нужно скопировать {len(new_files)} классов из `{source_jar}` "
                   f"(`{old}` → `{new}`)")
        return len(new_files)
    backup = os.path.join(plug, BACKUP)
    os.makedirs(backup, exist_ok=True)
    if not os.path.exists(os.path.join(backup, target)):
        shutil.copy2(dst, os.path.join(backup, target))
    tmp = dst + ".tmp"
    with zipfile.ZipFile(dst) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for it in zin.infolist():
            zout.writestr(it, zin.read(it.filename))
        for name, data in sorted(new_files.items()):
            zout.writestr(name, data)
    os.replace(tmp, dst)
    log.append(f"- `{target}`: скопировано {len(new_files)} классов из `{source_jar}` "
               f"(`{old}` → `{new}`)")
    return len(new_files)


def strip_libraries(yml: str) -> str:
    """Убирает ключ libraries: из plugin.yml, не трогая остальное."""
    lines = yml.splitlines()
    out, skip = [], False
    for line in lines:
        if re.match(r"^libraries:\s*", line):
            skip = True
            out.append("libraries: []")
            continue
        if skip:
            if line.strip().startswith("-") or line.strip().startswith("#") or line.strip() == "":
                continue
            skip = False
        out.append(line)
    return "\n".join(out) + "\n"


def bundle_report(plug: str, source_jar: str, old: str, new: str, target: str) -> str | None:
    """Что за пакет переносится: сколько классов и откуда. Нужно, чтобы отчёт
    оставался информативным даже когда копировать уже нечего."""
    src = os.path.join(plug, source_jar)
    dst = os.path.join(plug, target)
    if not (os.path.exists(src) and os.path.exists(dst)):
        return None
    old = old.replace(".", "/")
    new = new.replace(".", "/")
    with zipfile.ZipFile(src) as zs:
        total = sum(1 for n in zs.namelist() if n.startswith(old + "/") and n.endswith(".class"))
    if not total:
        return None
    with zipfile.ZipFile(dst) as zd:
        have = sum(1 for n in zd.namelist() if n.startswith(new + "/"))
    if have:
        return (f"- `{target}`: библиотека Hikari уже внутри ({have} классов, "
                f"перенос из `{source_jar}` не нужен)")
    return f"- `{target}`: нужно перенести {total} классов `{old}` из `{source_jar}`"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--append", action="store_true",
                    help="дописать отчёт в --out, а не заменить (несколько шагов подряд)")
    ap.add_argument("--add-lib", action="append", default=[],
                    metavar="OLD:NEW:JAR:TARGET",
                    help="перенести пакет OLD→NEW из внешнего JAR внутрь TARGET")
    ap.add_argument("--bundle", action="append", default=[], metavar="SRC:OLD:NEW:TARGET",
                    help="скопировать пакет OLD→NEW из jar'а SRC сборки внутрь TARGET")
    ap.add_argument("--report-missing", action="store_true",
                    help="показать классы, которых не хватает починенным jar'ам")
    a = ap.parse_args(argv)
    if a.report_missing:
        plug = plugins_dir(a.root)
        for f in sorted(os.listdir(plug or ".")):
            if not f.endswith(".jar"):
                continue
            try:
                miss = hunt_missing(plug, f)
            except (zipfile.BadZipFile, OSError):
                continue
            if miss:
                print(f"{f}: нет {len(miss)} классов, первый — {miss[0][0]}")
        return 0
    prelog: list[str] = []
    plug = plugins_dir(a.root)
    for spec in a.bundle:
        try:
            srcjar, old, new, target = spec.split(":")
        except ValueError:
            print(f"плохой --bundle: {spec}", file=sys.stderr)
            continue
        if plug:
            note = bundle_report(plug, srcjar, old, new, target)
            if note:
                prelog.append(note)
            bundle_from_plugin(plug, srcjar, old, new, target, prelog, a.apply)
    for spec in a.add_lib:
        try:
            old, new, libjar, target = spec.split(":")
        except ValueError:
            print(f"плохой --add-lib: {spec}", file=sys.stderr)
            continue
        if not (plug and os.path.exists(libjar)):
            print(f"нет файла {libjar}", file=sys.stderr)
            continue
        dst = os.path.join(plug, target)
        if not os.path.exists(dst):
            print(f"нет плагина {target}", file=sys.stderr)
            continue
        backup = os.path.join(plug, BACKUP)
        os.makedirs(backup, exist_ok=True)
        if not os.path.exists(os.path.join(backup, target)):
            shutil.copy2(dst, os.path.join(backup, target))
        old_pkg = old.replace(".", "/")
        new_pkg = new.replace(".", "/")
        n = 0
        tmp = dst + ".tmp"
        with zipfile.ZipFile(dst) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
            have = set(zin.namelist())
            for it in zin.infolist():
                zout.writestr(it, zin.read(it.filename))
            with zipfile.ZipFile(libjar) as zl:
                for name in zl.namelist():
                    if not name.startswith(old + "/") or not name.endswith(".class"):
                        continue
                    new_name = new_pkg + name[len(old):]
                    if new_name in have:
                        continue
                    zout.writestr(new_name, rewrite_class(zl.read(name), old_pkg.encode(), new_pkg.encode()))
                    n += 1
        os.replace(tmp, dst)
        prelog.append(f"- `{target}`: добавлено {n} классов из `{os.path.basename(libjar)}` "
                      f"(`{old}` → `{new_pkg}`)")

    try:
        repaired = repair(a.root, a.apply)
    except Exception as ex:  # noqa: BLE001 — один битый jar не должен обрывать отчёт
        repaired = [f"- ремонт прерван на {type(ex).__name__}: {ex}",
                    "- что успело примениться — в списках выше; повтори запуск"]
    log = prelog + repaired
    head = "# Ремонт jar'ов" + ("" if a.apply else " (пробный прогон, без записи)")
    for line in prelog:
        print(line)
    text = head + "\n\n" + ("\n".join(log) if log else "- всё в порядке: битых `libraries` нет")
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
        # Шаги идут подряд (--bundle, затем --apply --append) и пишут один файл.
        # Строки, уже записанные прошлым шагом, повторно не добавляем — иначе
        # отчёт дублируется и пухнет.
        seen = set()
        if a.append and os.path.exists(a.out):
            with open(a.out, encoding="utf-8") as f:
                seen = {ln.strip() for ln in f if ln.strip()}
        lines = [ln for ln in text.split("\n") if ln.strip() and ln.strip() not in seen]
        if not lines:
            print(text)
            return 0
        with open(a.out, "a" if a.append else "w", encoding="utf-8") as f:
            if a.append:
                f.write("\n")
            f.write("\n".join(lines) + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
