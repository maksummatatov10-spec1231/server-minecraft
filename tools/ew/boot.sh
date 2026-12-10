#!/usr/bin/env bash
# Поднимаем собранный сервер на раннере и снимаем доказательства:
# консоль до "Done", server-list ping, список загруженных плагинов, ошибки.
set -uo pipefail
SRV="${1:?нужен путь к серверу}"
OUT="${2:-build}"
# третий аргумент — каталог доказательств: у каждого workflow он свой,
# иначе кадры одного прогона подмешиваются в отчёт другого
EVID="${3:-$OUT/evidence}"
mkdir -p "$EVID"

cd "$SRV" || exit 1
echo "eula=true" > eula.txt
# тестовый режим: порт стандартный, онлайн-мод как в сборке (анархия)
sed -i 's/^max-players=.*/max-players=100/' server.properties || true
sed -i 's/^enable-rcon=.*/enable-rcon=false/' server.properties || true
grep -E "^(motd|level-name|online-mode|server-port|max-players)=" server.properties | cut -c1-120

JAVA_BIN="${EW_SERVER_JAVA:-java}"
echo; echo "--- java ---"
"$JAVA_BIN" -version 2>&1 | head -3

echo; echo "--- старт ---"
# shellcheck disable=SC2086
nohup "$JAVA_BIN" -Xms1G -Xmx${EW_HEAP:-2048}M -XX:+UseG1GC -XX:MaxGCPauseMillis=200 \
  -jar server.jar --nogui > boot.log 2>&1 &
PID=$!
echo "$PID" > pid.txt

for i in $(seq 1 90); do
  if grep -qE 'Done \(' boot.log 2>/dev/null; then echo "сервер поднялся за ~$((i * 4))с"; break; fi
  if ! kill -0 "$PID" 2>/dev/null; then echo "процесс умер"; break; fi
  sleep 4
done

echo; echo "--- ping ---"
python3 "$(dirname "$0")/ping.py" 127.0.0.1 25565 774 > "$EVID/ping.txt" 2>&1 || echo "ping failed"
cat "$EVID/ping.txt"

# status.json для превью
python3 "$(dirname "$0")/status.py" "$EVID/status.json" || true

# live-режим: сервер остаётся работать, чтобы к нему подключился настоящий клиент
if [ "${EW_KEEP_ALIVE:-auto}" != "0" ] && command -v Xvfb >/dev/null 2>&1 \
   && command -v ffmpeg >/dev/null 2>&1; then
  touch "$EVID/.server-alive"
  echo "сервер оставлен работать (pid $PID) — к нему подключится живой клиент"
  grep -E "Enabling [A-Za-z0-9_.-]+ v" boot.log \
    | sed -E 's/.*\] Enabling ([A-Za-z0-9_.-]+) v.*/\1/' | sort -u > "$EVID/plugins-enabled.txt"
  cp boot.log "$EVID/boot-server.log" 2>/dev/null || true
  grep -E "Done \(|Running Purpur|Loading Purpur|Starting minecraft server version" boot.log \
    > "$EVID/boot-tail.txt" 2>/dev/null || true
  echo "готово (сервер жив)"
  exit 0
fi

echo; echo "--- плагины ---"
grep -E "\\[.*\\] Enabling [A-Za-z0-9_.-]+ v" boot.log \
  | sed -E 's/.*\] Enabling ([A-Za-z0-9_.-]+) v.*/\1/' | sort -u > "$EVID/plugins-enabled.txt"
grep -E "Bukkit plugins \\(|Paper plugins \\(|Initialized [0-9]+ plugins" boot.log \
  > "$EVID/plugins-count.txt" || true
wc -l < "$EVID/plugins-enabled.txt"
cat "$EVID/plugins-enabled.txt" | tr '\n' ' ' | fold -w 150

# packetevents дёргает GitHub API безусловно (в Spigot-сборке настройки из файла
# не читаются), поэтому его WARN вырезаем из лога, чтобы не путать с ошибками.
python3 "$(dirname "$0")/cleanlog.py" boot.log || true

echo; echo "--- ошибки ---"
grep -E "ERROR|SEVERE|Could not load|Unsupported|Caused by|FAILED" boot.log \
  | grep -vE "us.myles|Metrics|bStats" | head -40 > "$EVID/errors.txt" || true
wc -l < "$EVID/errors.txt"
cat "$EVID/errors.txt"

echo; echo "--- хвост консоли ---"
tail -35 boot.log | tee "$EVID/boot-tail.txt"

rm -f "$EVID/.server-alive"
kill "$PID" 2>/dev/null || true
sleep 6
kill -9 "$PID" 2>/dev/null || true
grep -E "Done \(|Running Purpur|This server is running Purpur|Loading Purpur" boot.log \
  >> "$EVID/boot-tail.txt" 2>/dev/null || true
cp boot.log "$EVID/boot-server.log" 2>/dev/null || true
echo "готово"
