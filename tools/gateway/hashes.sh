#!/usr/bin/env bash
# Сверяет хэши ключевых jar-ов с официальными источниками и качает канонические версии.
set -uo pipefail
SRV="${1:?server root}"; OUT="${2:?out dir}"
mkdir -p "$OUT/hashes"
report="$OUT/HASHES.md"

# --- ядро: официальный MD5 из Purpur API ---
CORE=$(find "$SRV" -maxdepth 2 -iname 'server.jar' -o -maxdepth 2 -iname '*purpur*.jar' | head -1)
if [ -n "$CORE" ]; then
  echo "core jar: $CORE"
  API=$(curl -s --max-time 30 "https://api.purpurmc.org/v2/purpur/1.21.11/latest")
  OFF_MD5=$(echo "$API" | python3 -c "import json,sys;print(json.load(sys.stdin)['md5'])" 2>/dev/null)
  OFF_BUILD=$(echo "$API" | python3 -c "import json,sys;print(json.load(sys.stdin)['build'])" 2>/dev/null)
  CUR_MD5=$(md5sum "$CORE" | cut -d' ' -f1)
  echo "official purpur 1.21.11 build $OFF_BUILD md5=$OFF_MD5"
  echo "current  server.jar md5=$CUR_MD5"
  {
    echo "# Сверка ядра с официальным Purpur"
    echo
    echo "| | Значение |"
    echo "|---|---|"
    echo "| Официальный билд | \`$OFF_BUILD\` |"
    echo "| Официальный md5 | \`$OFF_MD5\` |"
    echo "| md5 в сборке | \`$CUR_MD5\` |"
    echo "| Совпадение | $([ "$OFF_MD5" = "$CUR_MD5" ] && echo '✅ да' || echo '❌ нет') |"
  } > "$report"
  echo "--- скачиваем официальный Purpur 1.21.11 ---" >> "$OUT/RUNLOG.txt"
  curl -sL --max-time 900 -o "$OUT/hashes/purpur-1.21.11-latest.jar" \
    "https://api.purpurmc.org/v2/purpur/1.21.11/latest/download" || echo "purpur download failed"
  [ -f "$OUT/hashes/purpur-1.21.11-latest.jar" ] && \
    echo "downloaded purpur: $(stat -c%s "$OUT/hashes/purpur-1.21.11-latest.jar") bytes md5=$(md5sum "$OUT/hashes/purpur-1.21.11-latest.jar" | cut -d' ' -f1)" | tee -a "$report"
fi

# --- ViaVersion / ViaBackwards: официальные релизы GitHub ---
{
  echo
  echo "## ViaVersion / ViaBackwards: последние официальные релизы"
  echo
  echo "| Проект | Релиз | Файл | Размер |"
  echo "|---|---|---|---|"
} >> "$report"
for repo in ViaVersion/ViaVersion ViaVersion/ViaBackwards; do
  curl -s --max-time 30 "https://api.github.com/repos/$repo/releases/latest" | python3 -c "
import json,sys
d=json.load(sys.stdin)
a=[x for x in d.get('assets',[]) if x['name'].endswith('.jar')]
print(f\"| {d.get('tag_name')} | {d.get('name','')[:40]} | {a[0]['name'] if a else '-'} | {a[0]['size'] if a else 0} |\")
print('URL:', a[0]['browser_download_url'] if a else '-')
" >> "$report" 2>/dev/null
done
cat "$report"
