#!/usr/bin/env python3
"""Аудит плагинов и конфигов распакованной сборки.

    python3 tools/ew/audit_pack.py <корень сборки> --out build/bruh

Пишет `config-issues.md` (что не так с конфигами и jar'ами), `updates.md`
(сверка с Modrinth по свежим версиям) и `configs.zip` — только конфиги,
чтобы их можно было править и коммитить отдельно от 1.6 ГБ сборки.
"""
from __future__ import annotations

import argparse
import glob
import io
import json
import os
import re
import sys
import urllib.request
import zipfile

UA = "EnderWorld-Audit/1.0 (+github actions)"
MODRINTH = "https://api.modrinth.com/v2"

# slug'и Modrinth для тех плагинов, что лежат в сборке
SLUGS = {
    "LuckPerms": "luckperms", "LiteBans": "litebans", "Essentials": "essentialsx",
    "EssentialsSpawn": "essentialsx-spawn", "Vault": "vault", "PlaceholderAPI": "placeholderapi",
    "ProtocolLib": "protocollib", "ViaVersion": "viaversion", "ViaBackwards": "viabackwards",
    "WorldEdit": "worldedit", "WorldGuard": "worldguard", "Multiverse-Core": "multiverse-core",
    "Multiverse-NetherPortals": "multiverse-netherportals", "Chunky": "chunky",
    "DecentHolograms": "decentholograms", "TAB": "tab", "GSit": "gsit",
    "PlayerPoints": "playerpoints", "SkinsRestorer": "skinsrestorer", "AuraSkills": "auraskills",
    "ajLeaderboards": "ajleaderboards", "packetevents": "packetevents",
    "voicechat": "simple-voice-chat", "GroundGrim": "grimac", "GroundedGrim": "grimac",
    "NBTAPI": "nbt-api", "TerraformGenerator": "terraformgenerator", "Chatty": "chatty",
    "ClearLag": "clearlag", "ZNPCsPlus": "znpcsplus", "Images": "images",
    "ExecutableItems": "executableitems", "SCore": "score", "SKLibrary": "sklibrary",
    "PlugManX": "plugmanx", "WorldEdit": "worldedit", "AntiRelog": "antirelog",
    "Multiverse-Core": "multiverse-core", "GSit": "gsit", "DecentHolograms": "decentholograms",
}

# конфиги, где чаще всего ломаются значения
ROOT_CONF = ("server.properties", "bukkit.yml", "spigot.yml", "paper-global.yml",
             "paper-world-defaults.yml", "purpur.yml", "config/paper-global.yml",
             "config/paper-world-defaults.yml")

SUSPECT_PROPS = {
    "online-mode": "false — любой может зайти под чужим ником, нужен auth-плагин",
    "max-players": "проверь, что хватает слотов",
    "difficulty": "easy — для выживания/anarchy обычно hard",
    "level-name": "должен существовать в сборке",
    "enable-rcon": "true — открытый RCON, только с паролем и firewall",
    "white-list": "false — открытый вход",
    "spawn-protection": "0 — спавн не защищён",
    "view-distance": ">10 — сильная нагрузка на TPS",
    "simulation-distance": ">8 — сильная нагрузка на TPS",
    "allow-flight": "true — позволяет читерство",
    "pvp": "false — выключает PvP на всём сервере",
}


def get_json(url: str, timeout: int = 25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def prop_issues(props: dict, worlds: list[str]) -> list[str]:
    out = []
    for key, why in SUSPECT_PROPS.items():
        if key not in props:
            continue
        val = str(props[key]).strip()
        if key in ("view-distance", "simulation-distance"):
            try:
                if int(val) > (10 if key == "view-distance" else 8):
                    out.append(f"`{key}={val}` — {why}")
            except ValueError:
                out.append(f"`{key}={val}` — не число")
        elif key == "level-name":
            if val not in worlds:
                out.append(f"`{key}={val}` — такого мира в сборке нет (есть: {', '.join(worlds)})")
        elif key in ("enable-rcon", "allow-flight", "white-list"):
            if val == "true":
                out.append(f"`{key}={val}` — {why}")
        elif key == "spawn-protection":
            if val in ("0", ""):
                out.append(f"`{key}={val}` — {why}")
        elif key == "max-players":
            try:
                if int(val) < 20:
                    out.append(f"`{key}={val}` — {why}")
            except ValueError:
                pass
        elif key in ("online-mode", "difficulty", "pvp"):
            out.append(f"`{key}={val}` — {why}")
    return out


def plugin_dupes(plugins: list[dict]) -> list[str]:
    out = []
    by_name: dict[str, list[str]] = {}
    for p in plugins:
        by_name.setdefault(p.get("name") or p["file"], []).append(p["file"])
    for name, files in sorted(by_name.items()):
        if len(files) > 1:
            out.append(f"плагин **{name}** установлен дважды: " + ", ".join(f"`{f}`" for f in files))
    return out


def scan_configs(root: str, worlds: list[str]) -> tuple[list[str], list[str]]:
    """Возвращает (проблемы, список найденных конфигов)."""
    files, issues = [], []
    for rel in ROOT_CONF:
        p = os.path.join(root, rel)
        if os.path.exists(p):
            files.append(p)
    plug_dir = find_plugins_dir(root)
    if plug_dir:
        for pat in ("*/config.yml", "*/settings.yml", "*/config.json", "*.yml"):
            files.extend(sorted(glob.glob(os.path.join(plug_dir, pat))))

    props = {}
    sp = os.path.join(root, "server.properties")
    if os.path.exists(sp):
        for line in open(sp, encoding="utf-8", errors="replace"):
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                props[k.strip()] = v.strip()
        issues.extend(prop_issues(props, worlds))

    # YAML-конфиги: проверяем, что парсятся и нет дублей ключей
    try:
        import yaml
    except ImportError:
        yaml = None
    if yaml:
        class Dup(yaml.SafeLoader):
            pass
        def construct(loader, node, deep=False):
            seen = set()
            for k, _ in node.value:
                key = loader.construct_object(k, deep=deep)
                if key in seen:
                    raise ValueError(f"дубль ключа `{key}`")
                seen.add(key)
            return yaml.SafeLoader.construct_mapping(loader, node, deep)
        Dup.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct)
        for f in files:
            if not f.endswith((".yml", ".yaml")):
                continue
            try:
                yaml.load(open(f, encoding="utf-8", errors="replace").read(), Loader=Dup)
            except Exception as ex:  # noqa: BLE001
                issues.append(f"`{os.path.relpath(f, root)}` — YAML не читается: {str(ex)[:120]}")
    return issues, files


def find_plugins_dir(root: str) -> str | None:
    for d in glob.glob(os.path.join(root, "plugins")) + glob.glob(os.path.join(root, "*/plugins")):
        if os.path.isdir(d):
            return d
    return None


def check_updates(plugins: list[dict]) -> list[tuple[str, str, str, str]]:
    """[(плагин, стоит, свежая, ссылка)] по Modrinth."""
    rows = []
    for p in plugins:
        slug = SLUGS.get(p.get("name", ""))
        if not slug:
            continue
        try:
            vers = get_json(f"{MODRINTH}/project/{slug}/version?game_versions=%5B%221.21.11%22%5D")
        except Exception:  # noqa: BLE001
            continue
        if not vers:
            continue
        latest = vers[0]
        rows.append((p["name"], p.get("version", "?"), latest.get("version_number", "?"),
                     f"https://modrinth.com/plugin/{slug}/version/{latest['id']}"))
    return rows


def make_configs_zip(root: str, files: list[str], dest: str) -> int:
    n = 0
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            arc = os.path.relpath(f, root)
            if os.path.getsize(f) > 2_000_000:
                continue
            z.write(f, arc)
            n += 1
    return n


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--out", default="build/bruh")
    a = ap.parse_args(argv)
    root = a.root if os.path.isdir(a.root) else os.path.join(a.root, next(
        (d for d in os.listdir(a.root) if os.path.isdir(os.path.join(a.root, d))), ""))
    os.makedirs(a.out, exist_ok=True)

    data = json.load(open(os.path.join(a.out, "analysis.json"), encoding="utf-8"))
    plugins = data["plugins"]
    worlds = [w["name"] if isinstance(w, dict) else str(w) for w in data["worlds"]]

    issues, files = scan_configs(root, worlds)
    issues += plugin_dupes(plugins)
    updates = check_updates(plugins)

    lines = ["# Плагины и конфиги: что не так", ""]
    lines += [f"- {i}" for i in issues] or ["- замечаний нет"]
    lines += ["", f"## Обновления (Modrinth, 1.21.11) — {len(updates)} шт.", "",
              "| плагин | стоит | свежая | ссылка |", "|---|---|---|---|"]
    stale = 0
    for name, cur, new, url in updates:
        mark = "" if cur == new else " ⬆"
        stale += bool(mark)
        lines.append(f"| {name} | {cur} | {new}{mark} | {url} |")
    lines += ["", f"Устарело: **{stale}** из {len(updates)} проверенных."]

    open(os.path.join(a.out, "config-issues.md"), "w", encoding="utf-8").write("\n".join(lines))
    n = make_configs_zip(root, files, os.path.join(a.out, "configs.zip"))
    print("\n".join(lines[:40]))
    print(f"\nконфигов в архиве: {n} → {a.out}/configs.zip")
    return 0


if __name__ == "__main__":
    sys.exit(main())
