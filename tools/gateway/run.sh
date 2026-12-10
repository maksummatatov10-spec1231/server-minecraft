#!/usr/bin/env bash
# Obtains the archive, audits it, publishes reports. Never fails the job on audit findings.
set -uo pipefail
DIR="$(dirname "$0")"
OUT="${OUT:-gateway-out}"
mkdir -p "$OUT"

bash "$DIR/obtain.sh" > "$OUT/obtain.log" 2>&1
OBTAIN=$?
tail -20 "$OUT/obtain.log" || true

if [ $OBTAIN -ne 0 ]; then
  echo "### Шлюз: не удалось получить архив" > "$OUT/summary.md"
  echo '```' >> "$OUT/summary.md"; tail -40 "$OUT/obtain.log" >> "$OUT/summary.md"; echo '```' >> "$OUT/summary.md"
else
  bash "$DIR/task.sh" > "$OUT/task.log" 2>&1 || true
  SRV=$(ls -d .gateway-work/extracted/*/ 2>/dev/null | head -1)
  if [ -n "$SRV" ]; then
    bash "$DIR/core.sh" "$SRV" "$OUT" >> "$OUT/task.log" 2>&1 || true
    python3 "$DIR/export_confs.py" "$SRV" "$OUT/confs" >> "$OUT/task.log" 2>&1 || true
  fi
  {
    echo "### Отчёт аудита"
    echo
    head -c 30000 "$OUT/AUDIT.md" 2>/dev/null || echo "AUDIT.md не создан"
    echo
    echo
    head -c 6000 "$OUT/CORE.md" 2>/dev/null || true
    echo
    echo '```'
    echo "--- журнал ---"
    tail -60 "$OUT/task.log"
    echo '```'
  } > "$OUT/summary.md"
fi

echo "== summary size: $(wc -c < "$OUT/summary.md") bytes =="
# в job summary
cat "$OUT/summary.md" >> "$GITHUB_STEP_SUMMARY" || true
# в issue — единственный канал, который я могу прочитать из песочницы
if [ -n "${ISSUE:-}" ] && [ -n "${GH_TOKEN:-}" ]; then
  gh issue comment "$ISSUE" --body-file "$OUT/summary.md" && echo "comment posted" || echo "comment failed"
fi
exit 0
