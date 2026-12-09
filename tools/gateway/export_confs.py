#!/usr/bin/env python3
"""Copy the server's text configs into a small tree, so they can leave CI.

Only text, only configs that matter for messages/branding, hard size caps so the
artifact stays small.

Usage: export_confs.py <server_root> <out_dir> [max_per_file_kb]
"""
import os
import shutil
import sys

PATTERNS = (
    "server.properties", "bukkit.yml", "spigot.yml", "paper-global.yml", "paper-world-defaults.yml",
    "purpur.yml", "commands.yml", "help.yml", "permissions.yml", "start.bat", "start.sh",
)
# секреты и персональные данные в публичный репозиторий не кладём
DENY_NAMES = ("ops.json", "whitelist.json", "banned-players.json", "banned-ips.json",
              "usercache.json", "eula.txt")
SECRET_KEYS = ("rcon.password", "password", "secret", "token", "api-key", "apikey",
               "secret-key", "license-key", "access-token", "seed")
KEY_DIRS = ("plugins",)
KEEP_EXT = (".yml", ".yaml", ".json", ".properties", ".txt", ".conf")
SKIP_EXT = (".jar", ".zip", ".db", ".sqlite", ".log", ".gz")


def _copy_redacted(full, dst):
    """Copy a config, blanking obvious secrets."""
    with open(full, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8", "replace")
    out = []
    changed = False
    for line in text.splitlines(keepends=True):
        low = line.lower()
        if any(k in low for k in SECRET_KEYS) and ("=" in line or ":" in line):
            sep = "=" if "=" in line else ":"
            head = line.split(sep, 1)[0]
            tail = "\n" if line.endswith("\n") else ""
            out.append(f"{head}{sep} <redacted>{tail}")
            changed = True
        else:
            out.append(line)
    with open(dst, "w", encoding="utf-8") as f:
        f.write("".join(out))
    return changed


def main():
    root, out = sys.argv[1], sys.argv[2]
    cap = int(sys.argv[3]) * 1024 if len(sys.argv) > 3 else 512 * 1024
    os.makedirs(out, exist_ok=True)
    copied = skipped = 0
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root)
        depth = 0 if rel_dir == "." else rel_dir.count(os.sep) + 1
        if depth > 3:
            dirnames[:] = []
            continue
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace("\\", "/")
            low = rel.lower()
            if fn in DENY_NAMES:
                continue
            if low.endswith(SKIP_EXT) or low.startswith(("libraries/", "versions/", "cache/")):
                continue
            in_plugins = any(low.startswith(d + "/") or f"/{d}/" in low for d in KEY_DIRS)
            is_top = depth == 0 and fn in PATTERNS
            if not (is_top or (in_plugins and low.endswith(KEEP_EXT))):
                continue
            try:
                size = os.path.getsize(full)
            except OSError:
                continue
            if size > cap:
                skipped += 1
                continue
            dst = os.path.join(out, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            try:
                _copy_redacted(full, dst)
                copied += 1
            except OSError:
                skipped += 1
    total = sum(os.path.getsize(os.path.join(dp, f))
                for dp, _d, fs in os.walk(out) for f in fs)
    print(f"exported {copied} configs ({total} bytes), skipped {skipped} too large")
    for dp, _d, fs in sorted(os.walk(out)):
        if fs:
            print("  ", os.path.relpath(dp, out), f"({len(fs)} files)")


if __name__ == "__main__":
    main()
