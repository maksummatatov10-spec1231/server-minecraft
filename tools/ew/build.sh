#!/usr/bin/env bash
# EnderWorld: полная сборка на раннере с интернетом.
#   архив -> Purpur 1.21.11 -> обновления плагинов -> брендинг -> boot -> архив в релиз
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
WORK="${WORK:-$ROOT/work}"
OUT="${OUT:-$ROOT/build}"
mkdir -p "$WORK" "$OUT/_dl" "$OUT/evidence"

log() { echo; echo "===== $* ====="; }

log "1/8 архив из Drive"
python3 "$ROOT/tools/ew/prepare.py" "$WORK" \
  "1ec8a98b8db7d982ede761f7a459f5d6162d58082cf96b46f5aca6c3896e0e20" \
  "a18bb54aefd13416319c5e91eedad8d44db723387d8ad34b048dbd30bc29852c" \
  "1d6b7724a50caafa579e503b6e5283770d8dc889cd65607a4cb446dec1b22a87" || exit 1

SRV="$WORK/server"
log "2/8 ядро Purpur 1.21.11"
if [ -z "${PURPUR_LOCAL:-}" ]; then
  VER=$(curl -s --max-time 60 https://api.purpurmc.org/v2/purpur/1.21.11/latest | python3 -c 'import json,sys;print(json.load(sys.stdin)["build"])')
  echo "последний билд Purpur: $VER"
  PURPUR_LOCAL="$OUT/_dl/purpur-1.21.11-$VER.jar"
  curl -fsSL --retry 4 --max-time 900 -o "$PURPUR_LOCAL" \
    "https://api.purpurmc.org/v2/purpur/1.21.11/$VER/download" || exit 1
fi
ls -l "$PURPUR_LOCAL"
md5sum "$PURPUR_LOCAL"

log "3/8 обновления плагинов (с проверкой sha256)"
python3 "$ROOT/tools/ew/fetch_updates.py" "$SRV/plugins" --report "$OUT/evidence/updates.tsv"
echo "код: $? (опциональные плагины могут отсутствовать)"

log "4/8 брендинг, гигиена, миры, ядро"
python3 "$ROOT/tools/ew/enderworld.py" "$SRV" --report "$OUT/evidence/branding.md"

log "5/8 проверка конфигов"
python3 - "$SRV" <<'PY'
import os, sys, yaml
root = sys.argv[1]
bad = []
for dp, _dn, fn in os.walk(root):
    for f in fn:
        if f.endswith((".yml", ".yaml")) and "examples" not in dp:
            p = os.path.join(dp, f)
            try:
                yaml.safe_load(open(p, encoding="utf-8", errors="replace"))
            except Exception as exc:                       # noqa: BLE001
                bad.append((os.path.relpath(p, root), str(exc).splitlines()[0][:90]))
print(f"битых YAML: {len(bad)}")
for p, e in bad:
    print("  ", p, "|", e)
open(os.path.join(os.path.dirname(root), "evidence", "yaml.txt"), "w").write(
    "\n".join(f"{p}\t{e}" for p, e in bad) or "ok")
PY

log "6/8 запуск сервера (Purpur) + ping"
bash "$ROOT/tools/ew/boot.sh" "$SRV" "$OUT" || echo "boot завершился с ошибкой"

log "7/8 превью клиента"
python3 "$ROOT/tools/ew/render.py" "$SRV" "$OUT/evidence/screenshot.png" "$OUT/evidence/status.json" || true

log "8/8 архив результата"
cd "$SRV/.." || exit 1
rm -f "$OUT/EnderWorld-1.21.11.zip"
python3 - "$SRV" "$OUT/EnderWorld-1.21.11.zip" <<'PY'
import os, sys, zipfile
root, out = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in ("logs", "cache", "libraries", ".git")]
        for f in fn:
            p = os.path.join(dp, f)
            z.write(p, os.path.join("EnderWorld", os.path.relpath(p, root)))
print("архив:", out, os.path.getsize(out), "байт")
PY
sha256sum "$OUT/EnderWorld-1.21.11.zip" | tee "$OUT/evidence/archive.sha256"
du -sh "$SRV"
