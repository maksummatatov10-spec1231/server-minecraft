#!/usr/bin/env python3
"""Собирает информацию о каждом плагине сборки через GitHub API."""
import json, subprocess, sys

MAP = {
 "TAB": ("NEZNAMY/TAB", "6.0.2"),
 "ViaVersion": ("ViaVersion/ViaVersion", "5.9.2-SNAPSHOT"),
 "ViaBackwards": ("ViaVersion/ViaBackwards", "5.9.2-SNAPSHOT"),
 "LuckPerms": ("LuckPerms/LuckPerms", "5.5.54"),
 "WorldGuard": ("EngineHub/WorldGuard", "7.0.17+2370"),
 "FastAsyncWorldEdit": ("IntellectualSites/FastAsyncWorldEdit", "2.15.1+489a5d7"),
 "PlaceholderAPI": ("PlaceholderAPI/PlaceholderAPI", "2.12.2"),
 "ProtocolLib": ("dmulloy2/ProtocolLib", "5.5.0-SNAPSHOT-b723ff3"),
 "GrimAC": ("GrimAnticheat/Grim", "2.3.74"),
 "CrazyCrates": ("Crazy-Crew/CrazyCrates", "5.0.0"),
 "DecentHolograms": ("DecentSoftware-eu/DecentHolograms", "2.9.10"),
 "ProtectionStones": ("espidev/ProtectionStones", "2.10.6"),
 "ajLeaderboards": ("ajgeiss0702/ajLeaderboards", "2.11.0"),
 "FancyHolograms": ("FancyInnovations/FancyPlugins", "2.10.0"),
 "FancyNpcs": ("FancyInnovations/FancyPlugins", "2.10.0"),
 "DeluxeMenus": ("HelpChat/DeluxeMenus", "1.14.1"),
 "Multiverse-Core": ("Multiverse/Multiverse-Core", "5.6.2"),
 "SkinsRestorer": ("SkinsRestorer/SkinsRestorer", "15.12.2"),
 "Craftorithm": ("YufiriaMazenta/Craftorithm", "1.10.26"),
 "PlayerPoints": ("Rosewood-Development/PlayerPoints", "3.3.4"),
 "UltraCosmetics": ("datatags/UltraCosmetics", "3.13.1"),
 "AxShulkers": ("Artillex-Studios/AxShulkers", "1.23.0"),
 "MyCommand": ("emmerrei/MyCommand", "5.7.4"),
 "CommandTimer": ("PlayBossWar/CommandTimer", "8.17.1"),
 "NBTAPI": ("tr7zw/Item-NBT-API", "2.15.7"),
 "packetevents": ("retrooper/packetevents", "2.12.2"),
 "ConsoleSpamFixReborn": ("CraftersLand/ConsoleSpamFixReborn", "1.12.0"),
 "auto-mine": ("S1iceD/AutoMine", "0.2.1.1"),
}

def api(path):
    r = subprocess.run(["gh","api",path], capture_output=True, text=True)
    if r.returncode: return None
    try: return json.loads(r.stdout)
    except Exception: return None

LIMIT = int(__import__("os").environ.get("LIMIT", "40"))
SKIP = int(__import__("os").environ.get("SKIP", "0"))
rows=[]
import time
for name,(repo,installed) in list(MAP.items())[SKIP:SKIP+LIMIT]:
    rel = api(f"repos/{repo}/releases/latest")
    info = api(f"repos/{repo}")
    latest = (rel or {}).get("tag_name") or (info or {}).get("default_branch") or "?"
    rows.append({
        "plugin": name, "repo": repo, "installed": installed, "latest": latest,
        "stars": (info or {}).get("stargazers_count", "?"),
        "license": ((info or {}).get("license") or {}).get("spdx_id", "?"),
        "archived": (info or {}).get("archived", "?"),
        "last_push": (info or {}).get("pushed_at", "?")[:10],
    })
print(json.dumps(rows, ensure_ascii=False, indent=1))
