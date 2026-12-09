#!/usr/bin/env bash
# Скачивает части архива по file id (id берём у агента, листинг папки в CI недоступен).
set -uo pipefail
OUT="${OUT:-gateway-out}"; mkdir -p "$OUT" .gateway-work/parts
exec > >(tee "$OUT/PARTS.log") 2>&1
say(){ echo; echo "===== $* ====="; }

: "${PART1_ID:?PART1_ID is required}"
: "${PART2_ID:?PART2_ID is required}"

say "download part1"
python3 tools/gateway/drive_fetch.py "$PART1_ID" .gateway-work/parts/Anarchy_part1.zip "${PART1_SHA256:-}" || exit 1

say "download part2"
python3 tools/gateway/drive_fetch.py "$PART2_ID" .gateway-work/parts/Anarchy_part2.zip "${PART2_SHA256:-}" || exit 1

say "join and verify"
cat .gateway-work/parts/Anarchy_part1.zip .gateway-work/parts/Anarchy_part2.zip > .gateway-work/archive.zip
ls -l .gateway-work/archive.zip
sha256sum .gateway-work/archive.zip
S=$(sha256sum .gateway-work/archive.zip | cut -d' ' -f1)
[ "$S" = "${SOURCE_SHA256:-}" ] && echo "SOURCE SHA256 MATCH" || echo "SOURCE SHA256 MISMATCH (ожидалось ${SOURCE_SHA256:-?})"

say "unpack"
rm -rf .gateway-work/extracted && mkdir -p .gateway-work/extracted
unzip -q -o .gateway-work/archive.zip -d .gateway-work/extracted || 7z x -y -o.gateway-work/extracted .gateway-work/archive.zip >/dev/null
find .gateway-work/extracted -maxdepth 2 | head -20
du -sh .gateway-work/extracted
exit 0
