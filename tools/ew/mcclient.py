#!/usr/bin/env python3
"""Живой клиент Minecraft без монитора: Xvfb + Mesa llvmpipe + ffmpeg.

Качает ванильный клиент нужной версии прямо с серверов Mojang (проверяя sha1),
поднимает виртуальный дисплей, заходит на локальный сервер и снимает экран —
то есть ровно то, что видит игрок: MOTD-заглушку, таб, скорборд, чат.

    python3 tools/ew/mcclient.py --cache /tmp/mc --out build/evidence \
        --host 127.0.0.1 --port 25565

Зависимости раннера: xvfb, ffmpeg, xdotool, libgl1-mesa-dri и X-библиотеки.
"""
from __future__ import annotations

import argparse
import concurrent.futures as futures
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
import urllib.request
import zipfile

MANIFEST_URL = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"
ASSET_URL = "https://resources.download.minecraft.net"
TIMEOUT = 60
OS_NAME, ARCH = "linux", "x86_64"
FEATURES = {
    "is_demo_user": False,
    "has_custom_resolution": True,
    # 1.20.2+ подключается к серверу только через quickPlay: ключи --server/--port
    # клиент молча игнорирует («Completely ignored arguments»), и вход не происходит
    "has_quick_plays_support": True,
    "is_quick_play_singleplayer": False,
    "is_quick_play_multiplayer": True,
    "is_quick_play_realms": False,
}


# ------------------------------------------------------------------ сеть
def _open(url, timeout=TIMEOUT):
    req = urllib.request.Request(url, headers={"User-Agent": "EnderWorld-CI"})
    return urllib.request.urlopen(req, timeout=timeout)


def get_json(url):
    with _open(url) as r:
        return json.loads(r.read().decode("utf-8"))


def _sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, dest, sha1=None, tries=4):
    """Скачать файл, если его ещё нет (или он битый). Возвращает 'cached'/'ok'."""
    if os.path.exists(dest) and (sha1 is None or _sha1(dest) == sha1):
        return "cached"
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    tmp = dest + ".part"
    for attempt in range(1, tries + 1):
        try:
            with _open(url) as r, open(tmp, "wb") as f:
                shutil.copyfileobj(r, f, 1 << 20)
            if sha1 and _sha1(tmp) != sha1:
                raise IOError("sha1 mismatch")
            os.replace(tmp, dest)
            return "ok"
        except Exception as ex:  # noqa: BLE001 — сеть бывает разной
            if attempt == tries:
                raise
            print(f"  ! {url.split('/')[-1]}: {ex} — попытка {attempt}/{tries}", flush=True)
            time.sleep(2 * attempt)
    return "ok"


def download_many(jobs, workers=12):
    """jobs: список (url, dest, sha1)."""
    if not jobs:
        return
    done = 0
    with futures.ThreadPoolExecutor(max_workers=workers) as ex:
        todo = [ex.submit(fetch, *j) for j in jobs]
        for f in futures.as_completed(todo):
            f.result()
            done += 1
            if done % 200 == 0:
                print(f"  ... {done}/{len(jobs)}", flush=True)


# ------------------------------------------------------------------ версия
def version_json(cache, version):
    path = os.path.join(cache, "versions", version, f"{version}.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    manifest = get_json(MANIFEST_URL)
    entry = next((v for v in manifest["versions"] if v["id"] == version), None)
    if entry is None:
        raise SystemExit(f"нет такой версии Minecraft: {version}")
    fetch(entry["url"], path, entry.get("sha1"))
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def rules_ok(rules):
    if not rules:
        return True
    allow = False
    for rule in rules:
        spec = rule.get("os") or {}
        ok = True
        if spec.get("name") and spec["name"] != OS_NAME:
            ok = False
        if spec.get("arch") and spec["arch"] not in (ARCH, "amd64"):
            ok = False
        if spec.get("version"):
            ok = False  # regex-правила на версию ОС нам не нужны
        for key, want in (rule.get("features") or {}).items():
            if FEATURES.get(key, False) != want:
                ok = False
        if ok:
            allow = rule.get("action") == "allow"
    return allow


def asset_wanted(key):
    """Звуки не нужны (тишина в CI), языки кроме en_US вшиты в client.jar."""
    return not (key.endswith(".ogg") or (key.startswith("minecraft/lang/") and "en_us" not in key))


def prepare(cache, version, log=print):
    vj = version_json(cache, version)
    vdir = os.path.join(cache, "versions", version)
    libdir = os.path.join(cache, "libraries")
    natdir = os.path.join(vdir, "natives")
    os.makedirs(natdir, exist_ok=True)

    classpath, native_jars, jobs = [], [], []
    for lib in vj["libraries"]:
        if not rules_ok(lib.get("rules")):
            continue
        name = lib.get("name", "")
        dl = lib.get("downloads") or {}
        art = dl.get("artifact")
        if art:
            dest = os.path.join(libdir, art["path"])
            jobs.append((art["url"], dest, art.get("sha1")))
            if "natives" in name.split(":")[-1] or name.endswith(":natives-linux"):
                native_jars.append(dest)
            elif "natives" not in name:
                classpath.append(dest)
        for cls, c in (dl.get("classifiers") or {}).items():
            if "linux" in cls and "arm" not in cls:
                dest = os.path.join(libdir, c["path"])
                jobs.append((c["url"], dest, c.get("sha1")))
                native_jars.append(dest)

    client_jar = os.path.join(vdir, "client.jar")
    c = vj["downloads"]["client"]
    jobs.append((c["url"], client_jar, c.get("sha1")))
    log(f"клиент {version}: {len(classpath)} библиотек, качаю...")
    download_many(jobs)

    for jar in native_jars:
        if not os.path.exists(jar):
            continue
        try:
            with zipfile.ZipFile(jar) as z:
                for f in z.namelist():
                    if f.endswith((".so", ".so.1")):
                        with z.open(f) as src, open(os.path.join(natdir, os.path.basename(f)), "wb") as out:
                            shutil.copyfileobj(src, out)
        except zipfile.BadZipFile:
            pass

    ai = vj["assetIndex"]
    idx_path = os.path.join(cache, "assets", "indexes", f"{ai['id']}.json")
    fetch(ai["url"], idx_path, ai.get("sha1"))
    with open(idx_path, encoding="utf-8") as f:
        objects = json.load(f)["objects"]
    ajobs = []
    for key, obj in objects.items():
        if not asset_wanted(key):
            continue
        h = obj["hash"]
        ajobs.append((f"{ASSET_URL}/{h[:2]}/{h}",
                      os.path.join(cache, "assets", "objects", h[:2], h), h))
    log(f"ресурсы {version}: {len(ajobs)} файлов, качаю...")
    download_many(ajobs)

    return {
        "version": version,
        "java": vj.get("javaVersion", {}).get("majorVersion", 21),
        "mainClass": vj["mainClass"],
        "assetIndex": ai["id"],
        "classpath": [client_jar] + classpath,
        "natives": natdir,
        "jvm": (vj.get("arguments") or {}).get("jvm", []),
        "game": (vj.get("arguments") or {}).get("game", []),
        "cache": cache,
    }


def _expand(args, values):
    out = []
    for a in args:
        if isinstance(a, dict):
            if not rules_ok(a.get("rules")):
                continue
            vals = a["value"] if isinstance(a["value"], list) else [a["value"]]
        else:
            vals = [a]
        for v in vals:
            for k, val in values.items():
                v = v.replace("${" + k + "}", val)
            out.append(v)
    return out


def offline_uuid(name):
    h = bytearray(hashlib.md5(f"OfflinePlayer:{name}".encode()).digest())
    h[6] = (h[6] & 0x0F) | 0x30
    h[8] = (h[8] & 0x3F) | 0x80
    return h.hex()


def build_command(meta, java, user, game_dir, size, host, port, heap="2G"):
    w, h = size
    values = {
        "natives_directory": meta["natives"],
        "launcher_name": "EnderWorld-CI",
        "launcher_version": "1",
        "classpath": os.pathsep.join(meta["classpath"]),
        "classpath_separator": os.pathsep,
        "library_directory": os.path.join(meta["cache"], "libraries"),
        "auth_player_name": user,
        "version_name": meta["version"],
        "game_directory": game_dir,
        "assets_root": os.path.join(meta["cache"], "assets"),
        "assets_index_name": meta["assetIndex"],
        "auth_uuid": offline_uuid(user),
        "auth_access_token": "0",
        "clientid": "0",
        "auth_xuid": "0",
        "user_type": "legacy",
        "version_type": "release",
        "resolution_width": str(w),
        "resolution_height": str(h),
        "quickPlayMultiplayer": f"{host}:{port}",
    }
    cmd = [java, f"-Xmx{heap}", "-Duser.home=" + os.path.join(meta["cache"], "home")]
    cmd += _expand(meta["jvm"], values)
    cmd += [meta["mainClass"]]
    game = _expand(meta["game"], values)
    if not any("quickPlayMultiplayer" in a or "127.0.0.1" in a for a in game):
        # на всякий случай: если у версии нет quickPlay-аргумента
        game += ["--quickPlayMultiplayer", f"{host}:{port}"]
    cmd += game
    return cmd


# ------------------------------------------------------------------ дисплей
OPTIONS = """onboardAccessibility:false
skipMultiplayerWarning:true
joinedFirstServer:true
tutorialStep:none
pauseOnLostFocus:false
renderDistance:8
simulationDistance:5
guiScale:2
renderClouds:"true"
maxFps:60
enableVsync:false
fullscreen:false
narrator:0
realmsNotifications:false
telemetryOptInExtra:false
soundCategory_master:0.0
chatVisibility:0
lang:en_us
fov:0.0
"""

JOINED = re.compile(r"Loaded \d+ advancements")
FAILED = re.compile(r"(Couldn't connect|Failed to connect|Connection refused|Lost connection|"
                    r"No supported graphics backend|GLFW error|Failed to create window|"
                    r"Could not find or load main class|UnsupportedClassVersionError)")


def client_java():
    """Клиенту 1.21.11 нужна Java 21: на раннере основной JDK — 25."""
    for var in ("EW_CLIENT_JAVA", "JAVA_HOME_21_X64", "JAVA_HOME_21"):
        val = (os.environ.get(var) or "").strip()
        if not val:
            continue
        path = val if val.endswith("java") and os.path.exists(val) else os.path.join(val, "bin", "java")
        if os.path.exists(path):
            return path
    for cand in ("/usr/lib/jvm",):
        if os.path.isdir(cand):
            for d in sorted(os.listdir(cand)):
                if "21" in d:
                    p = os.path.join(cand, d, "bin", "java")
                    if os.path.exists(p):
                        return p
    return shutil.which("java") or "java"


def shot(display, size, path, env):
    w, h = size
    res = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "x11grab",
         "-video_size", f"{w}x{h}", "-i", f"{display}.0", "-frames:v", "1", path],
        env=env, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"  ! ffmpeg: {res.stderr.strip()[:200]}", flush=True)
        return False
    return os.path.exists(path)


def key(display, *keys, env=None):
    for k in keys:
        subprocess.run(["xdotool", "key", "--clearmodifiers", k], env=env,
                       capture_output=True)


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--cache", default="mc-client")
    p.add_argument("--out", default="build/evidence")
    p.add_argument("--version", default="1.21.11")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=25565)
    p.add_argument("--user", default="Camera")
    p.add_argument("--size", default="1280x720")
    p.add_argument("--heap", default="2G")
    p.add_argument("--join-timeout", type=int, default=240)
    p.add_argument("--only-prepare", action="store_true")
    a = p.parse_args(argv)

    size = tuple(int(x) for x in a.size.lower().split("x"))
    os.makedirs(a.out, exist_ok=True)
    # кадры прошлого прогона не должны выдать себя за доказательство этого:
    # удаляем до запуска, а не после
    for old in ("client-01-spawn.png", "client-02-tab.png", "client-03-clean.png",
                "client-04-player.png", "client-05-announce.png", "screenshot-client.png",
                "client-joined.txt"):
        try:
            os.remove(os.path.join(a.out, old))
        except OSError:
            pass
    meta = prepare(a.cache, a.version)

    java = client_java()
    print(f"java для клиента: {java}", flush=True)
    if a.only_prepare:
        print(json.dumps({"mainClass": meta["mainClass"], "java": meta["java"]}))
        return 0

    game_dir = os.path.join(a.cache, "games", "cam")
    os.makedirs(os.path.join(game_dir, "logs"), exist_ok=True)
    with open(os.path.join(game_dir, "options.txt"), "w", encoding="utf-8") as f:
        f.write(OPTIONS)
    for name in ("logs/latest.log", "logs/debug.log"):
        try:
            os.remove(os.path.join(game_dir, name))
        except OSError:
            pass

    cmd = build_command(meta, java, a.user, game_dir, size, a.host, a.port, a.heap)
    display = ":99"
    env = dict(os.environ)
    env.update({
        "DISPLAY": display,
        "LIBGL_ALWAYS_SOFTWARE": "1",
        "GALLIUM_DRIVER": "llvmpipe",
        "SDL_VIDEO_FORCE_EGL": "1",
        "MESA_GL_VERSION_OVERRIDE": "4.5",
    })
    os.makedirs("/tmp/.X11-unix", exist_ok=True)
    try:
        os.chmod("/tmp/.X11-unix", 0o1777)
    except OSError:
        pass

    xvfb = subprocess.Popen(["Xvfb", display, "-screen", "0", f"{size[0]}x{size[1]}x24",
                             "-nolisten", "tcp"], stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL)
    for _ in range(120):
        if os.path.exists(f"/tmp/.X11-unix/X{display.lstrip(':')}"):
            break
        time.sleep(0.1)
    time.sleep(1)

    log_path = os.path.join(game_dir, "logs", "latest.log")
    client_log = os.path.join(a.out, "client.log")
    client = subprocess.Popen(cmd, cwd=game_dir, env=env, stdout=open(client_log, "wb"),
                              stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)

    shots = []
    try:
        joined, reason = False, "таймаут"
        deadline = time.time() + a.join_timeout
        while time.time() < deadline:
            if client.poll() is not None:
                reason = f"клиент завершился с кодом {client.returncode}"
                break
            if os.path.exists(log_path):
                try:
                    with open(log_path, encoding="utf-8", errors="replace") as f:
                        text = f.read()
                except OSError:
                    text = ""
                if JOINED.search(text):
                    joined = True
                    break
                if "Joining world" in text and time.time() > deadline - a.join_timeout + 180:
                    # 3 минуты в «Joining world» — обычно обязательный ресурспак
                    reason = ("застрял на входе в мир (Joining world): чаще всего "
                              "обязательный ресурспак с внешнего хостинга")
                    break
                m = FAILED.search(text)
                if m:
                    reason = m.group(0)
                    break
                if "Completely ignored arguments" in text and "127.0.0.1" in text:
                    reason = ("клиент проигнорировал адрес сервера: нужен quickPlay, "
                              "а не --server/--port")
                    break
            time.sleep(2)

        if not joined:
            shot(display, size, os.path.join(a.out, "client-fail.png"), env)
            try:
                with open(log_path, encoding="utf-8", errors="replace") as f:
                    tail = f.read()[-4000:]
                print("--- хвост лога клиента ---", flush=True)
                print(tail, flush=True)
            except OSError:
                pass
            raise SystemExit(f"клиент не зашёл: {reason}")

        print("клиент в мире, снимаю экран", flush=True)
        time.sleep(8)  # софтверный рендер: дать чанкам прогрузиться

        def snap(name, settle=0.0):
            if settle:
                time.sleep(settle)
            path = os.path.join(a.out, name)
            if shot(display, size, path, env):
                shots.append(path)
                print(f"  + {name}", flush=True)

        snap("client-01-spawn.png")                    # чат приветствия, скорборд, хотбар
        time.sleep(22)                                 # автоанонс каждые ~20-30 с
        snap("client-05-announce.png")                 # объявление в чате
        subprocess.run(["xdotool", "keydown", "Tab"], env=env, capture_output=True)
        snap("client-02-tab.png", 1.2)                 # таб-лист с шапкой/подвалом
        subprocess.run(["xdotool", "keyup", "Tab"], env=env, capture_output=True)
        key(display, "F1", env=env)
        snap("client-03-clean.png", 1.0)               # мир без интерфейса
        key(display, "F1", env=env)
        key(display, "F5", "F5", env=env)
        snap("client-04-player.png", 1.5)              # вид от третьего лица
        key(display, "F5", env=env)

        if shots:
            shutil.copyfile(shots[0], os.path.join(a.out, "screenshot-client.png"))
            with open(os.path.join(a.out, "client-joined.txt"), "w", encoding="utf-8") as f:
                f.write(f"клиент {a.version} вошёл в мир на порт {a.port} ({a.host}), "
                        f"кадров: {len(shots)}, время: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n")
        print(f"снято кадров: {len(shots)}", flush=True)
    finally:
        for proc in (client, xvfb):
            try:
                proc.send_signal(signal.SIGTERM)
            except Exception:  # noqa: BLE001
                pass
        time.sleep(2)
        for proc in (client, xvfb):
            if proc.poll() is None:
                proc.kill()
    return 0


if __name__ == "__main__":
    sys.exit(main())
