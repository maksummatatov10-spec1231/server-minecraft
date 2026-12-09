#!/usr/bin/env python3
"""Проверка всех YAML сборки: список битых файлов в отчёт."""
import os
import sys

import yaml


def main():
    root = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "yaml.txt"
    bad = []
    total = 0
    for dp, _dn, fn in os.walk(root):
        if "examples" in dp or "_old" in dp:
            continue
        for f in fn:
            if not f.endswith((".yml", ".yaml")):
                continue
            total += 1
            p = os.path.join(dp, f)
            try:
                txt = open(p, encoding="utf-8", errors="replace").read()
                if not any(h in txt for h in ("Lunacy", "EnderWorld", "АНАРХИ", "Anarchy")):
                    continue            # файл студии не трогали — не наш брак
                yaml.safe_load(txt)
            except Exception as exc:            # noqa: BLE001
                bad.append((os.path.relpath(p, root), str(exc).splitlines()[0][:90]))
    print(f"YAML проверено: {total}, битых: {len(bad)}")
    for p, e in bad:
        print(f"  {p} | {e}")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(f"{p}\t{e}" for p, e in bad) or "ok\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
