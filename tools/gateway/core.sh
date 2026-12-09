#!/usr/bin/env bash
# Определяет ядро и складывает результат в отчёт.
set -uo pipefail
SRV="${1:?root}"; OUT="${2:?out}"
CORE="$SRV/server.jar"
[ -f "$CORE" ] || CORE=$(find "$SRV" -maxdepth 1 -iname '*.jar' | head -1)
[ -f "$CORE" ] || { echo "ядро не найдено" > "$OUT/CORE.md"; exit 0; }
python3 "$(dirname "$0")/identify_core.py" "$CORE" > "$OUT/core-raw.txt" 2>&1
{
  echo "# Что за ядро лежит в сборке"
  echo
  echo '```'
  head -c 6000 "$OUT/core-raw.txt"
  echo '```'
} > "$OUT/CORE.md"
sh "$(dirname "$0")/hashes.sh" "$SRV" "$OUT" >> /dev/null 2>&1 || true
cat "$OUT/HASHES.md" >> "$OUT/CORE.md" 2>/dev/null || true
head -20 "$OUT/CORE.md"
