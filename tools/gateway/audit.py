#!/usr/bin/env python3
"""Static audit of an uploaded Minecraft server build.

Runs on the Actions runner (full internet, cheap CPU). Produces small text
reports only: nothing binary is committed back to the repository.

Usage: audit.py <server_root> <out_dir>
"""
import io
import json
import os
import re
import sys
import zipfile
import hashlib
import collections

SUSPICIOUS = [
    # (tag, severity, regex)
    ("runtime_exec", "HIGH", rb"Runtime\.getRuntime\(\)\.exec|ProcessBuilder"),
    ("network_url", "MED", rb"java/net/URL|openConnection|HttpURLConnection|java/net/Socket"),
    ("telegram_or_discord", "HIGH", rb"api\.telegram\.org|discord(app)?\.com/api/webhooks"),
    ("base64_decode", "MED", rb"Base64\.getDecoder|Base64\.getMimeDecoder|decodeBuffer"),
    ("classloader_inject", "HIGH", rb"defineClass|URLClassLoader|new ClassLoader"),
    ("reflection", "LOW", rb"getDeclaredMethod|setAccessible\(true\)|Class\.forName"),
    ("unsafe", "MED", rb"sun/misc/Unsafe|theUnsafe"),
    ("op_escalation", "HIGH", rb"setOp\(|addOp\(|isOp\(\)\s*\|\|\s*true|OP\b.*append"),
    ("file_persistence", "MED", rb"/etc/(cron|passwd|shadow)|\.ssh/authorized_keys|/root/\.bashrc|crontab"),
    ("exfil_keywords", "HIGH", rb"wallet|private[_-]?key|sshd_config|authorized_keys|\.env\b"),
    ("native_payload", "HIGH", rb"chmod \+x|/bin/sh -c|powershell -|curl -[sS] |wget http"),
    ("known_rat_markers", "HIGH", rb"fractureiser|stage2|marshalsec|ysoserial"),
    ("eval_style", "MED", rb"ScriptEngineManager|GroovyShell|javax/script"),
]

TEXT_EXT = {".yml", ".yaml", ".json", ".properties", ".toml", ".conf", ".cfg", ".ini",
            ".txt", ".md", ".log", ".sh", ".bat", ".cmd", ".ps1", ".mcmeta", ".snbt"}
URL_RE = re.compile(rb"(?:https?|ftp)://[^\s\"'<>\)]{4,120}")
IP_RE = re.compile(rb"\b(?:\d{1,3}\.){3}\d{1,3}(?::\d{2,5})?\b")
B64_RE = re.compile(rb"[A-Za-z0-9+/]{120,}={0,2}")


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def human(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.1f}{unit}"
        n /= 1024.0


def read_text(path, limit=1_000_000):
    try:
        with open(path, "rb") as f:
            data = f.read(limit)
        return data.decode("utf-8", "replace")
    except OSError:
        return ""


def plugin_descriptor(zf):
    """Return (kind, parsed-ish dict) from plugin.yml / paper-plugin.yml / bungee.yml / velocity."""
    for name in ("plugin.yml", "paper-plugin.yml", "bungee.yml", "velocity-plugin.json"):
        try:
            raw = zf.read(name)
        except KeyError:
            continue
        if name.endswith(".json"):
            try:
                d = json.loads(raw.decode("utf-8", "replace"))
                return name, {"name": d.get("name") or d.get("id"),
                              "main": d.get("main"), "version": d.get("version"),
                              "authors": d.get("authors"), "api": None,
                              "description": d.get("description")}
            except Exception:
                return name, {}
        txt = raw.decode("utf-8", "replace")
        out = {}
        for key in ("name", "main", "version", "api-version", "author", "authors",
                    "description", "website", "prefix", "depend", "softdepend", "load"):
            m = re.search(rf"^{re.escape(key)}\s*:\s*(.+)$", txt, re.M)
            if m:
                out[key.replace("-", "_")] = m.group(1).strip()[:200]
        return name, out
    return None, {}


def analyse_jar(path, rel):
    """Return dict of findings for one jar."""
    info = {"path": rel, "size": os.path.getsize(path), "sha256": sha256_of(path),
            "descriptor": None, "name": None, "main": None, "version": None, "api": None,
            "author": None, "hits": [], "class_count": 0, "nested_jars": [], "has_native": [],
            "resources_with_urls": []}
    try:
        with zipfile.ZipFile(path) as zf:
            names = zf.namelist()
            info["class_count"] = sum(1 for n in names if n.endswith(".class"))
            info["nested_jars"] = [n for n in names if n.endswith((".jar", ".zip"))][:20]
            info["has_native"] = [n for n in names
                                  if n.endswith((".so", ".dll", ".dylib", ".exe", ".sh", ".ps1"))][:20]
            desc_name, desc = plugin_descriptor(zf)
            info["descriptor"] = desc_name
            info["name"] = desc.get("name")
            info["main"] = desc.get("main")
            info["version"] = desc.get("version")
            info["api"] = desc.get("api_version") or desc.get("api")
            info["author"] = desc.get("author") or desc.get("authors")

            for n in names:
                if not (n.endswith(".class") or n.endswith(".yml") or n.endswith(".json")):
                    continue
                try:
                    data = zf.read(n)
                except Exception:
                    continue
                blob = data if n.endswith(".class") else b""
                for tag, sev, rx in SUSPICIOUS:
                    for m in re.finditer(rx, blob or data):
                        info["hits"].append((tag, sev, n, m.group(0)[:60].decode("latin-1")))
                        break
                if not n.endswith(".class"):
                    for m in URL_RE.finditer(data):
                        info["resources_with_urls"].append((n, m.group(0)[:120].decode("latin-1")))
    except zipfile.BadZipFile:
        info["hits"].append(("corrupt_jar", "HIGH", "", "not a zip"))
    except Exception as exc:  # noqa: BLE001
        info["hits"].append(("jar_error", "MED", "", repr(exc)[:80]))
    return info


def main():
    root, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)

    files = []
    for dirpath, _dirnames, filenames in os.walk(root):
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            try:
                st = os.stat(full)
            except OSError:
                continue
            files.append((os.path.relpath(full, root).replace("\\", "/"), full, st.st_size))
    files.sort(key=lambda x: x[0].lower())

    top = collections.Counter()
    for rel, _full, size in files:
        parts = rel.split("/")
        top[parts[0] if len(parts) > 1 else "<root>"] += size

    # ---- jars ----
    jars = [f for f in files if f[0].lower().endswith(".jar")]
    jar_infos = []
    for rel, full, _size in jars:
        print(f"  analysing jar: {rel} ({human(os.path.getsize(full))})", flush=True)
        jar_infos.append(analyse_jar(full, rel))

    with open(os.path.join(out, "jars.tsv"), "w", encoding="utf-8") as fh:
        fh.write("path\tplugin\tversion\tmain_class\tapi_version\tauthor\tclasses\t"
                 "sha256\tflags\turls\n")
        for j in jar_infos:
            flags = ",".join(sorted({h[0] for h in j["hits"]}))
            urls = ";".join(sorted({u for _n, u in j["resources_with_urls"]})[:5])
            fh.write("\t".join([
                j["path"], str(j["name"]), str(j["version"]), str(j["main"]),
                str(j["api"]), str(j["author"]), str(j["class_count"]),
                j["sha256"], flags, urls]) + "\n")

    with open(os.path.join(out, "suspicious.tsv"), "w", encoding="utf-8") as fh:
        fh.write("severity\tjar\tentry\tpattern\tmatch\n")
        for j in jar_infos:
            for tag, sev, entry, match in j["hits"]:
                fh.write(f"{sev}\t{j['path']}\t{entry}\t{tag}\t{match}\n")

    # ---- text configs ----
    dump_path = os.path.join(out, "configs.txt")
    urls = []
    ips = []
    b64 = []
    with open(dump_path, "w", encoding="utf-8") as fh:
        for rel, full, size in files:
            ext = os.path.splitext(rel)[1].lower()
            if ext not in TEXT_EXT or size > 2_000_000:
                continue
            txt = read_text(full)
            fh.write(f"\n\n########## {rel} ({human(size)}) ##########\n{txt[:20000]}\n")
            if rel.startswith(("libraries/", "versions/")):
                continue
            for m in URL_RE.finditer(txt.encode("utf-8", "replace")):
                urls.append((rel, m.group(0).decode("utf-8", "replace")[:140]))
            for m in IP_RE.finditer(txt.encode("utf-8", "replace")):
                ip = m.group(0).decode()
                if not ip.startswith(("0.", "127.", "255.")):
                    ips.append((rel, ip))
            for m in B64_RE.finditer(txt.encode("utf-8", "replace")):
                b64.append((rel, m.group(0)[:60].decode()))

    # ---- report ----
    must_have = ["server.properties", "bukkit.yml", "spigot.yml", "eula.txt", "ops.json",
                 "whitelist.json", "banned-players.json", "start.sh", "start.bat"]
    present = {rel for rel, _f, _s in files}
    props = {}
    for rel, full, _s in files:
        if rel.endswith("server.properties"):
            for line in read_text(full).splitlines():
                if "=" in line and not line.strip().startswith("#"):
                    k, v = line.split("=", 1)
                    props[k.strip()] = v.strip()
            break

    lines = []
    A = lines.append
    A("# Аудит сборки Minecraft-сервера")
    A("")
    A(f"- Корень: `{root}`")
    A(f"- Файлов: **{len(files)}**, суммарно **{human(sum(s for _r, _f, s in files))}**")
    A(f"- Jar-файлов: **{len(jars)}**")
    A("")
    A("## Крупнейшие каталоги")
    A("")
    A("| Каталог | Размер |")
    A("|---|---|")
    for name, size in top.most_common(20):
        A(f"| `{name}` | {human(size)} |")
    A("")
    A("## Обязательные файлы")
    A("")
    for m in must_have:
        found = [p for p in present if p.endswith(m)]
        A(f"- {'✅' if found else '❌'} `{m}`" + (f" → {', '.join(found[:3])}" if found else ""))
    A("")
    A("## Ключевые настройки server.properties")
    A("")
    risky = {
        "online-mode": "если false — любой может выдать себя за другого игрока (и за оператора!)",
        "enable-rcon": "включает удалённое управление по RCON",
        "rcon.password": "пароль RCON",
        "allow-flight": "разрешает полёт — обычно читерство",
        "enable-query": "включает UDP-query",
        "spawn-protection": "зона защиты спавна",
        "white-list": "белый список",
        "server-port": "порт",
        "motd": "описание сервера",
        "max-players": "максимум игроков",
        "enforce-secure-profile": "проверка подписи чата",
        "hardcore": "режим хардкора",
        "difficulty": "сложность",
        "pvp": "PvP",
    }
    A("| Ключ | Значение | Комментарий |")
    A("|---|---|---|")
    for k, note in risky.items():
        if k in props:
            A(f"| `{k}` | `{props[k][:60]}` | {note} |")
    A("")
    if "online-mode" in props and props["online-mode"].lower() == "false":
        A("> ⚠️ **online-mode=false** — это огромный риск: авторизация выключена, любой может "
          "зайти под ником оператора. Проверь, есть ли нормальный auth-плагин.")
        A("")
    if "enable-rcon" in props and props["enable-rcon"].lower() == "true":
        A("> ⚠️ **RCON включён** — пароль должен быть длинным и случайным, порт закрыт снаружи.")
        A("")

    A("## Плагины и jar-файлы")
    A("")
    A("| Jar | Плагин | Версия | api-version | Автор | Классов | Флаги |")
    A("|---|---|---|---|---|---|---|")
    for j in sorted(jar_infos, key=lambda x: x["path"].lower()):
        flags = ", ".join(sorted({h[0] for h in j["hits"]})) or "—"
        A(f"| `{j['path']}` | {j['name'] or '?'} | {j['version'] or '?'} | "
          f"{j['api'] or '?'} | {j['author'] or '?'} | {j['class_count']} | {flags} |")
    A("")
    no_desc = [j for j in jar_infos if not j["descriptor"]]
    if no_desc:
        A("### Jar без plugin.yml — подозрительно")
        A("")
        A("Такие файлы может загрузить только библиотека/обфускатор, но чаще это признак "
          "того, что внутрь положили что-то постороннее:")
        A("")
        for j in no_desc:
            A(f"- `{j['path']}` ({human(j['size'])}, {j['class_count']} классов)")
        A("")

    A("## Подозрительные совпадения в коде")
    A("")
    by_jar = collections.defaultdict(list)
    for j in jar_infos:
        for tag, sev, entry, match in j["hits"]:
            by_jar[(j["path"], sev)].append((tag, entry, match))
    if not by_jar:
        A("Совпадений нет.")
    else:
        A("| Jar | Уровень | Найдено |")
        A("|---|---|---|")
        for (jar, sev), hits in sorted(by_jar.items(), key=lambda x: (x[0][1], x[0][0])):
            detail = "; ".join(sorted({f"{t} ({e})" for t, e, _m in hits}))[:300]
            A(f"| `{jar}` | {sev} | {detail} |")
    A("")
    A("_Совпадение по строкам — это повод посмотреть, а не приговор: `Runtime.exec` есть даже "
      "в безобидных плагинах, а `openConnection` — в любом плагине с проверкой обновлений._")
    A("")
    A("## Ссылки и адреса из конфигов")
    A("")
    if urls:
        seen = set()
        for rel, u in urls:
            if u in seen:
                continue
            seen.add(u)
            A(f"- `{rel}` → {u}")
            if len(seen) > 60:
                A("- …")
                break
    else:
        A("Ссылок в конфигах нет.")
    A("")
    if ips:
        A("### IP-адреса в конфигах")
        A("")
        uniq = sorted({ip for _r, ip in ips})[:40]
        A(", ".join(f"`{i}`" for i in uniq))
        A("")
    if b64:
        A("### Длинные base64-строки (возможный скрытый пейлоад)")
        A("")
        for rel, s in b64[:15]:
            A(f"- `{rel}`: `{s}…`")
        A("")

    with open(os.path.join(out, "AUDIT.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"audit done: {len(files)} files, {len(jars)} jars, "
          f"{sum(len(j['hits']) for j in jar_infos)} suspicious hits")


if __name__ == "__main__":
    main()
