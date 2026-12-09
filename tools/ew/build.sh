#!/usr/bin/env bash
# EnderWorld: полная сборка на раннере с интернетом.
#   архив -> Purpur 1.21.11 -> обновления плагинов -> брендинг -> boot -> архив
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
WORK="${WORK:-$ROOT/work}"
OUT="${OUT:-$ROOT/build}"
mkdir -p "$WORK" "$OUT/_dl" "$OUT/evidence"

log() { echo; echo "===== $* ====="; }

log "1/8 архив (GitHub-релиз, резерв — две половины в Drive)"
python3 "$ROOT/tools/ew/prepare.py" "$WORK" \
  "1ec8a98b8db7d982ede761f7a459f5d6162d58082cf96b46f5aca6c3896e0e20" \
  "a18bb54aefd13416319c5e91eedad8d44db723387d8ad34b048dbd30bc29852c" \
  "1d6b7724a50caafa579e503b6e5283770d8dc889cd65607a4cb446dec1b22a87" || exit 1

SRV="$WORK/server"

log "2/8 ядро Purpur 1.21.11"
export PURPUR_LOCAL="${PURPUR_LOCAL:-}"
if [ -z "$PURPUR_LOCAL" ]; then
  VER=$(curl -s --max-time 60 https://api.purpurmc.org/v2/purpur/1.21.11/latest \
    | python3 -c 'import json,sys;print(json.load(sys.stdin)["build"])')
  echo "последний билд Purpur: $VER"
  export PURPUR_LOCAL="$OUT/_dl/purpur-1.21.11-$VER.jar"
  curl -fsSL --retry 4 --max-time 900 -o "$PURPUR_LOCAL" \
    "https://api.purpurmc.org/v2/purpur/1.21.11/$VER/download" || exit 1
fi
ls -l "$PURPUR_LOCAL"
md5sum "$PURPUR_LOCAL"
python3 "$ROOT/tools/ew/check_core.py" "$PURPUR_LOCAL" || {
  echo "ЯДРО НЕ ПРОШЛО ПРОВЕРКУ"; exit 1; }

log "3/8 обновления плагинов (с проверкой sha256)"
python3 "$ROOT/tools/ew/fetch_updates.py" "$SRV/plugins" --report "$OUT/evidence/updates.tsv"
echo "код: $? (опциональные плагины могут отсутствовать)"

log "4/8 брендинг, гигиена, миры, замена ядра"
python3 "$ROOT/tools/ew/enderworld.py" "$SRV" --report "$OUT/evidence/branding.md"
grep -q "ядро заменено" "$OUT/evidence/branding.md" || {
  echo "ЯДРО НЕ ЗАМЕНЕНО — стоп"; exit 1; }

log "4b/8 библиотеки, которые плагины тянут из сети"
mkdir -p "$OUT/_libs"
for spec in "net.kyori:adventure-api:4.17.0" "net.kyori:adventure-text-minimessage:4.17.0" \
            "net.kyori:adventure-key:4.17.0" "net.kyori:examination-api:1.3.0" \
            "net.kyori:examination-string:1.3.0"; do
  IFS=: read -r g a v <<< "$spec"
  gp=$(echo "$g" | tr '.' '/')
  f="$OUT/_libs/$(echo "$g" | cut -d. -f2)-$a-$v.jar"
  f="$OUT/_libs/$a-$v.jar"
  [ -f "$f" ] && continue
  curl -fsSL --retry 3 --max-time 120 -o "$f" \
    "https://repo1.maven.org/maven2/$gp/$a/$v/$a-$v.jar" || rm -f "$f"
done
ls -l "$OUT/_libs" || true
export GITHUB_EW_LIBS="$OUT/_libs"

log "5/8 проверка конфигов"
python3 "$ROOT/tools/ew/check_yaml.py" "$SRV" "$OUT/evidence/yaml.txt"

log "6/8 запуск сервера (Purpur) + ping"
bash "$ROOT/tools/ew/boot.sh" "$SRV" "$OUT" || echo "boot завершился с ошибкой"

log "7/8 превью клиента"
python3 "$ROOT/tools/ew/render.py" "$SRV" "$OUT/evidence/screenshot.png" \
  "$OUT/evidence/status.json" || true

log "8/8 архив результата"
rm -f "$OUT/EnderWorld-1.21.11.zip"
python3 "$ROOT/tools/ew/pack.py" "$SRV" "$OUT/EnderWorld-1.21.11.zip"
sha256sum "$OUT/EnderWorld-1.21.11.zip" | tee "$OUT/evidence/archive.sha256"
du -sh "$SRV"
