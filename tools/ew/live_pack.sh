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
nohup "$SRV_JAVA" -Xms2G -Xmx4G -XX:+UseG1GC -XX:MaxGCPauseMillis=150 \
  -jar "$CORE" --nogui > boot-live.log 2>&1 &
PID=$!
echo "$PID" > live.pid

DONE=0
for i in $(seq 1 150); do
  if grep -qE 'Done \(' boot-live.log 2>/dev/null; then DONE=1; echo "сервер поднялся за ~$((i * 4))с"; break; fi
  if ! kill -0 "$PID" 2>/dev/null; then echo "процесс умер"; break; fi
  sleep 4
done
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
python3 "$HERE/mcclient.py" --cache "${MC_CACHE:-$SRV/work/mc-client}" --out "$EVID" \
  --host 127.0.0.1 --port "$PORT" --version 1.21.11 --heap 1500M --user Camera \
  || echo "живой клиент не снял кадры"

echo; echo "--- остановка сервера ---"
kill "$PID" 2>/dev/null || true
sleep 8
kill -9 "$PID" 2>/dev/null || true
rm -f live.pid
cp boot-live.log "$EVID/boot-live-server.log" 2>/dev/null || true

ERRORS=$(grep -cE "ERROR|SEVERE|Exception" boot-live.log 2>/dev/null || echo 0)
SHOTS=$(ls "$EVID"/client-*.png 2>/dev/null | wc -l)
WATCHDOG=$(grep -c "Thread dump" boot-live.log 2>/dev/null || echo 0)
SPARK=$(grep -cE "spark\] (Timed out|NumberFormatException)" boot-live.log 2>/dev/null || echo 0)
GRIMDB=$(grep -cE "grim-datastore.*(rejected|pausing)" boot-live.log 2>/dev/null || echo 0)
KICKED=$(grep -cE "lost connection: Disconnected" boot-live.log 2>/dev/null || echo 0)
PLACEHOLDER=$(grep -c '\${project.version}' boot-live.log 2>/dev/null || echo 0)
JOINED=$(grep -cE "Camera joined the game|Camera\[/" boot-live.log 2>/dev/null || echo 0)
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
  echo "- кадров клиента: $SHOTS"
} > "$EVID/live-summary.txt"
cat "$EVID/live-summary.txt"
exit 0
