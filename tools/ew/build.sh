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

log "3b/8 библиотеки, которые плагины Beast* тянут из сети"
mkdir -p "$OUT/_libs"
# BeastLib качает adventure-api с repo.codemc.org; в CI хост отдаёт ошибку.
# Берём те же артефакты с Maven Central (путь может быть разным — перебираем).
fetch_lib() {
  local artifact="$1" version="$2"
  local dest="$OUT/_libs/$artifact-$version.jar"
  [ -s "$dest" ] && return 0
  for group in net/kyori net/kyori/adventure; do
    for host in maven-central.storage-download.googleapis.com/maven2 \
                repo1.maven.org/maven2 repo.maven.apache.org/maven2 \
                repo.codemc.io/repository/maven-public; do
      url="https://$host/$group/$artifact/$version/$artifact-$version.jar"
      if curl -fsSL --retry 2 --retry-delay 3 --max-time 60 -o "$dest" "$url"; then
        echo "ok $artifact $version <- $url"
        return 0
      fi
    done
  done
  rm -f "$dest"
  echo "не удалось скачать $artifact:$version"
}
fetch_lib adventure-api 4.17.0
fetch_lib adventure-text-minimessage 4.17.0
fetch_lib adventure-key 4.17.0
fetch_lib examination-api 1.3.0
fetch_lib examination-string 1.3.0
ls -l "$OUT/_libs" || true
export GITHUB_EW_LIBS="$OUT/_libs"

log "4/8 брендинг, гигиена, миры, замена ядра"
python3 "$ROOT/tools/ew/enderworld.py" "$SRV" --report "$OUT/evidence/branding.md"
grep -q "ядро заменено" "$OUT/evidence/branding.md" || {
  echo "ЯДРО НЕ ЗАМЕНЕНО — стоп"; exit 1; }

log "5/8 проверка конфигов"
python3 "$ROOT/tools/ew/check_yaml.py" "$SRV" "$OUT/evidence/yaml.txt"

log "6/8 запуск сервера (Purpur) + ping"
bash "$ROOT/tools/ew/boot.sh" "$SRV" "$OUT" "$OUT/evidence" || echo "boot завершился с ошибкой"

if [ -f "$OUT/evidence/.server-alive" ] && command -v Xvfb >/dev/null 2>&1; then
  log "6b/8 живой клиент Minecraft на виртуальном экране"
  # Настоящий клиент Mojang в Xvfb + llvmpipe: то, что видит игрок.
  mkdir -p "$OUT/evidence-ew"
  python3 "$ROOT/tools/ew/mcclient.py" --cache "$WORK/mc-client" --out "$OUT/evidence-ew" \
    --host 127.0.0.1 --port 25565 --heap 1500M || echo "живой клиент не снял кадры"
  SRV_PID="$(cat "$SRV/pid.txt" 2>/dev/null || true)"
  if [ -n "$SRV_PID" ]; then
    kill "$SRV_PID" 2>/dev/null || true
    sleep 6
    kill -9 "$SRV_PID" 2>/dev/null || true
  fi
  cp "$SRV/boot.log" "$OUT/evidence-ew/boot-server.log" 2>/dev/null || true
  rm -f "$OUT/evidence/.server-alive"
fi

log "7/8 превью клиента"
if [ -f "$OUT/evidence-ew/client-01-spawn.png" ]; then
  cp "$OUT/evidence-ew/client-01-spawn.png" "$OUT/evidence/screenshot.png"
  echo "превью — настоящий кадр из игры"
else
  python3 "$ROOT/tools/ew/render.py" "$SRV" "$OUT/evidence/screenshot.png" \
    "$OUT/evidence/status.json" || true
fi

log "8/8 архив результата"
rm -f "$OUT/EnderWorld-1.21.11.zip"
python3 "$ROOT/tools/ew/pack.py" "$SRV" "$OUT/EnderWorld-1.21.11.zip"
sha256sum "$OUT/EnderWorld-1.21.11.zip" | tee "$OUT/evidence/archive.sha256"
du -sh "$SRV"
