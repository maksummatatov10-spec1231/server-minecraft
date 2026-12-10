#!/usr/bin/env bash
# Живая проверка второй сборки на раннере: поднять сервер как есть,
# зайти настоящим клиентом Minecraft 1.21.11 (Xvfb + Mesa) и снять экран.
#   bash tools/ew/live_pack.sh <корень сборки> <каталог доказательств>
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"   # до cd: путь к tools/ew
SRV="$(cd "${1:?нужен путь к сборке}" && pwd)" || exit 1
OUT="${2:-build/evidence}"
mkdir -p "$OUT"
EVID="$(cd "$OUT" && pwd)"                              # абсолютный: после cd он не поедет
# «вход» ищем в логе сервера так, как его пишет сам сервер (в живом прогоне
# строка была «Camera lost connection», а «joined the game» в этом логе нет)

# каталог мог приехать из репозитория с кадрами прошлого прогона —
# иначе «кадров клиента» считает чужие файлы и доказательство становится ложным
rm -f "$EVID"/client-*.png "$EVID"/client-*.txt "$EVID"/screenshot*.png "$EVID"/client.log \
      "$EVID"/live-summary.txt "$EVID"/ping.txt "$EVID"/boot-live-server.log \
      "$EVID"/boot-live-tail.txt "$EVID"/props.txt "$EVID"/core.sha256
ls "$EVID"/client-*.png 2>/dev/null && { echo "старые кадры не удалились — стоп"; exit 1; } || true
cd "$SRV" || exit 1

echo "eula=true" > eula.txt
# пауза пустого сервера: без игроков сервер не тикает, и вход зависает на «Disconnected»
sed -i 's/^pause-when-empty-seconds=.*/pause-when-empty-seconds=0/' server.properties 2>/dev/null || \
  echo "pause-when-empty-seconds=0" >> server.properties
PORT=$(grep -E '^server-port=' server.properties | cut -d= -f2 | tr -d '\r' || true)
PORT="${PORT:-25565}"
CORE=$(ls server*.jar 2>/dev/null | head -1)
if [ -z "$CORE" ]; then echo "ядро не найдено"; ls | head -20; exit 1; fi
echo "ядро: $CORE, порт: $PORT"
grep -E "^(motd|level-name|online-mode|server-port|max-players|pause-when-empty-seconds)=" server.properties \
  | cut -c1-140 | tee "$EVID/props.txt"

# серверу — Java 21 (как у автора сборки), клиенту — тоже 21
SRV_JAVA="${EW_SERVER_JAVA:-${JAVA_HOME_21_X64:-}/bin/java}"
[ -x "$SRV_JAVA" ] || SRV_JAVA="$(command -v java)"
echo "java сервера: $SRV_JAVA"; "$SRV_JAVA" -version 2>&1 | head -2

echo; echo "--- старт сервера ---"
# Сборка оптимизирована под 1–2 ГБ: сначала пробуем 1536 МБ (как start.sh у игрока),
# и только если сервер не поднялся — 2048 МБ. Больше не даём: иначе доказательство
# «работает на слабом ПК» было бы неправдой.
HEAPS="${EW_HEAPS:-1536 2048}"
DONE=0
USED_HEAP=0
for HEAP in $HEAPS; do
  echo "попытка с heap ${HEAP}M"
  : > boot-live.log
  nohup "$SRV_JAVA" -Xms$((HEAP / 2))M -Xmx"${HEAP}M" -XX:+UseG1GC -XX:MaxGCPauseMillis=200 \
    -XX:+ParallelRefProcEnabled -XX:+PerfDisableSharedMem -XX:MaxTenuringThreshold=1 \
    -jar "$CORE" --nogui > boot-live.log 2>&1 &
  PID=$!
  echo "$PID" > live.pid
  for i in $(seq 1 120); do
    if grep -qE 'Done \(' boot-live.log 2>/dev/null; then
      DONE=1; USED_HEAP=$HEAP; echo "сервер поднялся за ~$((i * 4))с на ${HEAP} МБ"; break
    fi
    if ! kill -0 "$PID" 2>/dev/null; then echo "процесс умер на ${HEAP} МБ"; break; fi
    sleep 4
  done
  [ "$DONE" = "1" ] && break
  # не поднялся: гасим и пробуем следующий heap
  kill "$PID" 2>/dev/null || true; sleep 5; kill -9 "$PID" 2>/dev/null || true
  cp boot-live.log "boot-live-${HEAP}.log" 2>/dev/null || true
done
echo "heap живого прогона: ${USED_HEAP} МБ" | tee "$EVID/heap.txt"
grep -E 'Done \(|This server is running|Starting minecraft server version' boot-live.log | head -5
if [ "$DONE" != "1" ]; then
  tail -c 20000 boot-live.log > "$EVID/boot-live-tail.txt"
  kill "$PID" 2>/dev/null || true
  echo "СЕРВЕР НЕ ПОДНЯЛСЯ"
  exit 1
fi

# живые доказательства: ping + список плагинов
python3 "$HERE/ping.py" 127.0.0.1 "$PORT" 774 > "$EVID/ping.txt" 2>&1 || echo "ping failed"
cat "$EVID/ping.txt"
grep -E "\] Enabling [A-Za-z0-9_.-]+ v" boot-live.log \
  | sed -E 's/.*\] Enabling ([A-Za-z0-9_.-]+) v.*/\1/' | sort -u > "$EVID/plugins-enabled.txt"
grep -E "Bukkit plugins \(|Paper plugins \(|Initialized [0-9]+ plugins" boot-live.log \
  > "$EVID/plugins-count.txt" 2>/dev/null || true
sha256sum "$CORE" | tee "$EVID/core.sha256"

echo; echo "--- настоящий клиент 1.21.11 ---"
export EW_CLIENT_JAVA="${EW_CLIENT_JAVA:-${JAVA_HOME_21_X64:-}}"
CLIENT_OK=0
for attempt in 1; do
  echo "попытка входа $attempt"
  # больше одной попытки не делаем: второй прогон клиента с тем же каталогом
  # ломает доказательства (старые кадры от другого сервера)
  if python3 "$HERE/mcclient.py" --cache "${MC_CACHE:-$SRV/work/mc-client}" --out "$EVID" \
       --host 127.0.0.1 --port "$PORT" --version 1.21.11 --heap 1500M --user Camera \
       --join-timeout 300 2>&1 | tee "$EVID/client-attempt-$attempt.log"; then
    CLIENT_OK=1
    break
  fi
  echo "попытка $attempt не удалась"
  [ -f "$EVID/client.log" ] && cp "$EVID/client.log" "$EVID/client-fail-$attempt.log"
  break
  # сервер мог уйти в паузу после неудачного входа — снимаем её и пробуем снова
  sed -i 's/^pause-when-empty-seconds=.*/pause-when-empty-seconds=0/' server.properties 2>/dev/null || true
  sleep 10
done
# кадр считается доказательством, только если он снят этим прогоном
if [ ! -f "$EVID/client-01-spawn.png" ]; then CLIENT_OK=0; fi
if ! grep -q "порт $PORT" "$EVID/client-joined.txt" 2>/dev/null; then CLIENT_OK=0; fi
echo "--- лог клиента (почему не вошёл, если не вошёл) ---"
if [ -f "$EVID/client.log" ]; then
  tail -c 6000 "$EVID/client.log"
  echo
  grep -aoE "Couldn't connect[^\"]*|Failed to connect[^\"]*|GLFW error[^\"]*|No supported graphics backend|UnsupportedClassVersionError|OutOfMemoryError|java.lang.[A-Za-z.]+Exception[^\"]*" \
    "$EVID/client.log" | sort -u | head -10
else
  echo "лога клиента нет — mcclient не стартовал"
fi

echo; echo "--- остановка сервера ---"
kill "$PID" 2>/dev/null || true
sleep 8
kill -9 "$PID" 2>/dev/null || true
rm -f live.pid
cp boot-live.log "$EVID/boot-live-server.log" 2>/dev/null || true

# счётчики: grep -c всегда печатает ровно одно число (иначе в сводку попадали
# многозначные «0\n0» от `|| echo 0` и доказательство становилось нечитаемым)
# ошибки считаем, но не считаем «ошибкой сервера» его же проверки обновлений
# (packetevents безусловно дёргает api.github.com и получает 403 в CI)
cnt() { local f="$1"; shift; if [ -f "$f" ]; then grep -E "$@" "$f" 2>/dev/null \
  | grep -vE "Failed to check for updates|api.github.com/repos.*releases/latest" | wc -l; else echo 0; fi; }
[ -f "$EVID/client-fail.png" ] && mv "$EVID/client-fail.png" "$EVID/client-fail-final.png"
SUCCESS_SHOTS=$(ls "$EVID"/client-0*.png 2>/dev/null | wc -l | tr -d ' ')
ERRORS=$(cnt boot-live.log "ERROR|SEVERE|Exception")
SHOTS=$(ls "$EVID"/client-*.png 2>/dev/null | wc -l | tr -d ' ')
WATCHDOG=$(cnt boot-live.log "Thread dump")
SPARK=$(cnt boot-live.log "spark\] (Timed out|NumberFormatException)")
GRIMDB=$(cnt boot-live.log "grim-datastore.*(rejected|pausing)")
KICKED=$(cnt boot-live.log "lost connection: Disconnected")
PLACEHOLDER=$(cnt boot-live.log '\$\{project\.version\}')
JOINED=$(cnt boot-live.log "Camera \\(joined|logged in|\\[)")
CLIENT_LOG_JOIN=$(cnt "$EVID/client.log" "Loaded [0-9]+ advancements|Connecting to 127.0.0.1")
echo "ERROR/Exception: $ERRORS, кадров клиента: $SHOTS"
tail -c 60000 boot-live.log > "$EVID/boot-live-tail.txt"
{
  echo "- Done: $(grep -c 'Done (' boot-live.log) ($(grep -oE 'Done \([0-9.]+s\)' boot-live.log | head -1))"
  echo "- ERROR/SEVERE/Exception: $ERRORS"
  echo "- Watchdog thread dump: $WATCHDOG"
  echo "- spark (Timed out / NaN): $SPARK"
  echo "- grim-datastore (ownership rejected): $GRIMDB"
  echo "- \"lost connection: Disconnected\": $KICKED"
  echo "- версия-заглушка \${project.version}: $PLACEHOLDER"
  echo "- вход клиента в мир (Camera joined): $JOINED"
  echo "- клиент дошёл до мира (его лог): $CLIENT_LOG_JOIN"
  echo "- КЛИЕНТ ВОШЁЛ: $([ "$CLIENT_OK" = "1" ] && echo да || echo НЕТ)"
  echo "- кадров клиента: $SHOTS"
  echo "- heap живого прогона: ${USED_HEAP} МБ (сборка рассчитана на 1–2 ГБ)"
} > "$EVID/live-summary.txt"
cat "$EVID/live-summary.txt"
exit 0
