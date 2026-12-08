#!/usr/bin/env python3
"""Static audit of an uploaded Minecraft server build.

Runs on the Actions runner (full internet). Emits small text reports only.

Design goals:
  * distinguish the plugin's OWN code from shaded third-party libraries
    (otherwise every jar that bundles gson looks like a hacker tool);
  * pull real string constants out of the class constant pool, so a hit comes
    with evidence instead of a bare "pattern matched";
  * grade findings: CRITICAL / HIGH / MED / LOW.

Usage: audit.py <server_root> <out_dir>
"""
import base64
import collections
import hashlib
import io
import json
import os
import re
import struct
import sys
import zipfile

# ---------------------------------------------------------------- patterns
# (tag, weight)  weight: 3 = critical signal, 2 = high, 1 = medium
PATTERNS = [
    ("exec", 3, rb"Runtime\.getRuntime\(\)\.exec|ProcessBuilder|/bin/sh -c|cmd\.exe"),
    ("define_class", 2, rb"defineClass|URLClassLoader"),
    ("socket", 2, rb"java/net/Socket|ServerSocket|InetAddress\.getByName"),
    ("op_set", 2, rb"\.setOp\("),
    ("base64", 1, rb"Base64\.getDecoder|Base64\.getMimeDecoder|decodeBuffer"),
    ("url", 1, rb"java/net/URL|openConnection|HttpURLConnection"),
    ("reflection", 0, rb"setAccessible\(true\)"),
    ("unsafe", 1, rb"sun/misc/Unsafe|theUnsafe"),
    ("persist", 3, rb"/etc/cron|/etc/passwd|\.ssh/authorized_keys|/root/\.bashrc|crontab -"),
    ("webhook", 3, rb"discord(app)?\.com/api/webhooks|api\.telegram\.org/bot"),
    ("rat", 3, rb"fractureiser|stage2\.jar|marshalsec|ysoserial"),
    ("script_engine", 1, rb"ScriptEngineManager|GroovyShell"),
]

SHADED_HINTS = ("libs/", "lib/", "shade/", "shaded/", "META-INF/versions/",
                "com/google/", "org/snakeyaml", "net/kyori", "com/mysql/",
                "org/spongepowered", "javax/", "jakarta/", "com/zaxxer/",
                "org/jsoup/", "io/netty/", "com/github/retrooper/packetevents/libs/")

URL_RE = re.compile(r"https?://[^\s\"'<>{}\\,]{4,200}")
IP_RE = re.compile(r"^(?:\d{1,3}\.){3}\d{1,3}(?::\d{2,5})?$")
B64ISH_RE = re.compile(r"^[A-Za-z0-9+/]{200,}={0,2}$")

TEXT_EXT = {".yml", ".yaml", ".json", ".properties", ".toml", ".conf", ".cfg",
            ".ini", ".txt", ".md", ".log", ".sh", ".bat", ".cmd", ".ps1", ".mcmeta"}


def human(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f}{unit}" if unit == "B" else f"{n:.1f}{unit}"
        n /= 1024.0


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_text(path, limit=400_000):
    try:
        with open(path, "rb") as f:
            return f.read(limit).decode("utf-8", "replace")
    except OSError:
        return ""


# ---------------------------------------------------- class constant pool
def cp_strings(data):
    """All Utf8 constants of a .class file (≈ every string literal + name)."""
    out = []
    try:
        if data[:4] != b"\xca\xfe\xba\xbe":
            return out
        count = struct.unpack(">H", data[8:10])[0]
        i, pos = 1, 10
        while i < count and pos < len(data):
            tag = data[pos]
            pos += 1
            if tag == 1:  # Utf8
                ln = struct.unpack(">H", data[pos:pos + 2])[0]
                pos += 2
                raw = data[pos:pos + ln]
                pos += ln
                try:
                    out.append(raw.decode("utf-8"))
                except UnicodeDecodeError:
                    out.append(raw.decode("latin-1"))
            elif tag in (3, 4, 9, 10, 11, 12, 17, 18):
                pos += 4
            elif tag in (5, 6):  # long / double take two slots
                pos += 8
                i += 1
            elif tag in (7, 8, 16, 19, 20):
                pos += 2
            elif tag == 15:
                pos += 3
            else:
                break
            i += 1
    except Exception:  # noqa: BLE001
        pass
    return out


def descriptor(zf):
    for name in ("plugin.yml", "paper-plugin.yml", "bungee.yml", "velocity-plugin.json"):
        try:
            raw = zf.read(name)
        except KeyError:
            continue
        if name.endswith(".json"):
            try:
                d = json.loads(raw.decode("utf-8", "replace"))
                return name, {"name": d.get("name") or d.get("id"), "main": d.get("main"),
                              "version": d.get("version"), "api": None,
                              "authors": d.get("authors")}
            except Exception:  # noqa: BLE001
                return name, {}
        txt = raw.decode("utf-8", "replace")
        out = {}
        for key in ("name", "main", "version", "api-version", "author", "authors", "website"):
            m = re.search(rf"^{re.escape(key)}\s*:\s*(.+)$", txt, re.M)
            if m:
                out[key.replace("-", "_")] = m.group(1).strip().strip("'\"")[:160]
        return name, out
    return None, {}


def manifest_of(zf):
    try:
        txt = zf.read("META-INF/MANIFEST.MF").decode("utf-8", "replace")
    except KeyError:
        return {}
    out = {}
    for line in txt.splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def maven_id(zf):
    ids = []
    for n in zf.namelist():
        if n.startswith("META-INF/maven/") and n.endswith("pom.properties"):
            txt = zf.read(n).decode("utf-8", "replace")
            g = re.search(r"^groupId=(.+)$", txt, re.M)
            a = re.search(r"^artifactId=(.+)$", txt, re.M)
            v = re.search(r"^version=(.+)$", txt, re.M)
            if g and a:
                ids.append(f"{g.group(1).strip()}:{a.group(1).strip()}"
                           + (f":{v.group(1).strip()}" if v else ""))
    return sorted(set(ids))[:4]


def own_prefix(main, names):
    """Package prefix that belongs to the plugin itself."""
    if main and "/" in main:
        parts = main.split("/")[:-1]
        if len(parts) >= 2:
            return "/".join(parts[:2]) + "/"
        if parts:
            return parts[0] + "/"
    return None


def analyse_jar(path, rel):
    info = {"path": rel, "size": os.path.getsize(path), "sha256": sha256_of(path),
            "name": None, "version": None, "main": None, "api": None, "author": None,
            "desc": None, "classes": 0, "findings": [], "urls": set(), "ips": set(),
            "b64": [], "nested": [], "native": [], "maven": [], "manifest_version": None}
    try:
        zf = zipfile.ZipFile(path)
    except Exception as exc:  # noqa: BLE001
        info["findings"].append(("CRITICAL", "не читается как zip", str(exc)[:80], ""))
        return info
    with zf:
        names = zf.namelist()
        info["classes"] = sum(1 for n in names if n.endswith(".class"))
        info["desc"], d = descriptor(zf)
        info["name"], info["version"] = d.get("name"), d.get("version")
        info["main"], info["api"] = d.get("main"), d.get("api_version")
        info["author"] = d.get("author") or d.get("authors")
        info["nested"] = [n for n in names if n.endswith((".jar", ".zip"))][:10]
        info["native"] = [n for n in names
                          if n.endswith((".so", ".dll", ".dylib", ".exe", ".sh", ".ps1", ".bat"))][:10]
        info["maven"] = maven_id(zf)
        man = manifest_of(zf)
        info["manifest_version"] = (man.get("Implementation-Version")
                                    or man.get("Specification-Version")
                                    or man.get("Implementation-Title"))

        prefix = own_prefix(info["main"], names)
        for n in names:
            if not n.endswith(".class"):
                continue
            try:
                data = zf.read(n)
            except Exception:  # noqa: BLE001
                continue
            is_own = True
            if prefix:
                is_own = n.startswith(prefix)
            elif any(h in n for h in SHADED_HINTS):
                is_own = False
            raw = data
            for tag, weight in PATTERNS:
                if weight == 0:
                    continue
                if re.search(rb"\x00" + tag.encode() if False else _rx(tag), raw):
                    sev = ("HIGH" if weight >= 2 else "MED") if is_own else "LOW"
                    detail = ""
                    if weight >= 2:
                        strings = cp_strings(data)
                        strings = [s for s in strings
                                   if len(s) > 5 and not s.startswith(("(", "L", "["))]
                        detail = "; ".join(strings[:4])[:220]
                    info["findings"].append((sev, tag, n, detail))

            for s in cp_strings(data):
                for m in URL_RE.finditer(s):
                    info["urls"].add(m.group(0))
                if IP_RE.match(s.strip()):
                    info["ips"].add(s.strip())
                if B64ISH_RE.match(s.strip()):
                    info["b64"].append((n, s.strip()[:60]))

        for n in names:
            if not n.endswith((".yml", ".yaml", ".json", ".properties")):
                continue
            try:
                txt = zf.read(n).decode("utf-8", "replace")
            except Exception:  # noqa: BLE001
                continue
            for m in URL_RE.finditer(txt):
                info["urls"].add(m.group(0))
            for m in re.finditer(r"\"[A-Za-z0-9+/]{200,}={0,2}\"", txt):
                info["b64"].append((n, m.group(0)[:60]))
    return info


_RX_CACHE = {}


def _rx(tag):
    if tag not in _RX_CACHE:
        _RX_CACHE[tag] = next(rx for t, _w, rx in PATTERNS if t == tag)
    return _RX_CACHE[tag]


def main():
    root, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)

    files = []
    for dirpath, _d, fns in os.walk(root):
        for fn in fns:
            full = os.path.join(dirpath, fn)
            try:
                st = os.stat(full)
            except OSError:
                continue
            files.append((os.path.relpath(full, root).replace("\\", "/"), full, st.st_size))
    files.sort(key=lambda x: x[0].lower())
    total = sum(s for _r, _f, s in files)

    jars = [f for f in files if f[0].lower().endswith(".jar")]
    infos = []
    for rel, full, _s in jars:
        print(f"  jar: {rel}", flush=True)
        infos.append(analyse_jar(full, rel))

    # ---------- core server jar ----------
    core = None
    for i in infos:
        low = (i["path"] + " " + str(i["name"])).lower()
        if any(k in low for k in ("paper", "purpur", "spigot", "bukkit", "folia", "server.jar", "pufferfish")):
            if i["size"] > 20 * 1024 * 1024 or "server.jar" in low:
                core = i
                break
    core_family = "?"
    if core:
        blob = " ".join([core["path"], str(core["manifest_version"]), " ".join(core["maven"])]).lower()
        for fam in ("purpur", "paper", "folia", "pufferfish", "spigot", "craftbukkit"):
            if fam in blob:
                core_family = fam
                break

    # ---------- config index ----------
    with open(os.path.join(out, "config-index.txt"), "w", encoding="utf-8") as fh:
        for rel, _full, size in files:
            if os.path.splitext(rel)[1].lower() in TEXT_EXT:
                fh.write(f"{size:>9}  {rel}\n")

    # ---------- CSVs ----------
    with open(os.path.join(out, "jars.tsv"), "w", encoding="utf-8") as fh:
        fh.write("path\tname\tversion\tapi\tmain\tclasses\tsize\tsha256\tfindings\n")
        for i in infos:
            top = max((f[0] for f in i["findings"]),
                      key=lambda s: {"CRITICAL": 3, "HIGH": 2, "MED": 1}.get(s, 0), default="—")
            fh.write("\t".join([i["path"], str(i["name"]), str(i["version"]), str(i["api"]),
                                str(i["main"]), str(i["classes"]), str(i["size"]),
                                i["sha256"], top]) + "\n")

    with open(os.path.join(out, "findings.tsv"), "w", encoding="utf-8") as fh:
        fh.write("severity\tjar\ttag\tclass\tevidence\n")
        order = {"CRITICAL": 0, "HIGH": 1, "MED": 2, "LOW": 3}
        for i in infos:
            for sev, tag, cls, detail in sorted(i["findings"], key=lambda x: order[x[0]]):
                fh.write(f"{sev}\t{i['path']}\t{tag}\t{cls}\t{detail}\n")

    # ---------- report ----------
    L = []
    A = L.append
    A("# Аудит сборки Minecraft-сервера")
    A("")
    A(f"- файлов: **{len(files)}**, объём **{human(total)}**, jar-ов **{len(jars)}**")
    A(f"- ядро: **{core['path'] if core else 'не найдено'}**"
      f" — семейство `{core_family}`"
      + (f", в манифесте: `{core['manifest_version']}`" if core and core['manifest_version'] else ""))
    A("")

    cs = sorted([i for i in infos if any(f[0] == "CRITICAL" for f in i["findings"])],
                key=lambda x: x["path"])
    hs = sorted([i for i in infos if any(f[0] == "HIGH" for f in i["findings"])
                 and not any(f[0] == "CRITICAL" for f in i["findings"])], key=lambda x: x["path"])
    A(f"## Итог: CRITICAL — {len(cs)}, HIGH — {len(hs)}")
    A("")
    if cs:
        A("### Требуют немедленного разбора (CRITICAL)")
        A("")
        for i in cs:
            A(f"**`{i['path']}`** — {i['name'] or '?'} {i['version'] or ''}")
            for sev, tag, cls, detail in [f for f in i["findings"] if f[0] == "CRITICAL"][:6]:
                A(f"  - `{tag}` в `{cls}`" + (f" → `{detail}`" if detail else ""))
            A("")
    if hs:
        A("### Подозрительно (HIGH)")
        A("")
        for i in hs:
            tags = sorted({f[1] for f in i["findings"] if f[0] == "HIGH"})
            A(f"- `{i['path']}` — {i['name'] or '?'}: {', '.join(tags)}")
        A("")

    A("## server.properties")
    A("")
    props = {}
    for rel, full, _s in files:
        if rel.endswith("server.properties"):
            for line in read_text(full).splitlines():
                if "=" in line and not line.strip().startswith(("#", "!")):
                    k, v = line.split("=", 1)
                    props[k.strip()] = v.strip()
            break
    for k in ("online-mode", "enable-rcon", "rcon.password", "allow-flight", "white-list",
              "server-port", "max-players", "motd", "enforce-secure-profile", "difficulty",
              "pvp", "spawn-protection", "view-distance", "simulation-distance"):
        if k in props:
            A(f"- `{k}` = `{props[k][:70]}`")
    A("")
    if props.get("online-mode", "").lower() == "false":
        A("> ⚠️ **online-mode=false**: авторизация выключена. Для анархии это норма, но ник "
          "оператора может занять кто угодно — проверь `ops.json` и права в LuckPerms.")
        A("")

    A("## Все плагины")
    A("")
    A("| Плагин | Версия | api | Классов | Размер | Уровень |")
    A("|---|---|---|---|---|---|")
    for i in sorted(infos, key=lambda x: (x["name"] or x["path"]).lower()):
        order = {"CRITICAL": 0, "HIGH": 1, "MED": 2, "LOW": 3}
        top = "—"
        if i["findings"]:
            top = min((f[0] for f in i["findings"]), key=lambda s: order[s])
        A(f"| {i['name'] or '?'} | {i['version'] or '?'} | {i['api'] or '?'} | "
          f"{i['classes']} | {human(i['size'])} | {top} |")
    A("")

    A("## Внешние адреса, куда ходят плагины")
    A("")
    seen = set()
    for i in infos:
        for u in sorted(i["urls"]):
            host = re.sub(r"^https?://", "", u).split("/")[0]
            key = (host,)
            if key in seen:
                continue
            seen.add(key)
            A(f"- `{host}` ← {i['name'] or i['path']}")
        for ip in sorted(i["ips"]):
            A(f"- ⚠️ **IP-литерал `{ip}`** ← {i['name'] or i['path']}")
    A("")
    A("## Base64-блобы в коде (потенциальный скрытый пейлоад)")
    A("")
    b64 = [(i["path"], n, s) for i in infos for n, s in i["b64"]]
    if b64:
        for p, n, s in b64[:20]:
            A(f"- `{p}` → `{n}`: `{s}…`")
    else:
        A("не найдено")
    A("")

    with open(os.path.join(out, "AUDIT.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")

    print(f"audit done: {len(files)} files, {len(jars)} jars, "
          f"{sum(len(i['findings']) for i in infos)} findings")


if __name__ == "__main__":
    main()
