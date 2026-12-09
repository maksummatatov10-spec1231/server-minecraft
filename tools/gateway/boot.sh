#!/usr/bin/env bash
# Boots the server on the runner, pings it, and screenshots the live status.
# Uses the original paperclip jar (it resolves its own base jar), with the
# re-branded configs copied on top.
set -uo pipefail
OUT="${OUT:-gateway-out}"
mkdir -p "$OUT" .boot
exec > >(tee "$OUT/BOOT.log") 2>&1
say() { echo; echo "===== $* ====="; }

say "prepare test instance"
rm -rf .boot/run && mkdir -p .boot/run
cp -r server-config/. .boot/run/ 2>/dev/null || true
rm -rf .boot/run/_core
cp server-config/_core/server-original.jar .boot/run/server.jar
echo "eula=true" > .boot/run/eula.txt
sed -i 's/^online-mode=.*/online-mode=false/' .boot/run/server.properties || true
sed -i 's/^max-players=.*/max-players=5/' .boot/run/server.properties || true
sed -i 's/^enable-rcon=.*/enable-rcon=false/' .boot/run/server.properties || true
grep -E "^(motd|online-mode|server-port|level-name)=" .boot/run/server.properties | cut -c1-90

say "start server in background"
cd .boot/run
nohup java -Xms1G -Xmx3G -XX:+UseG1GC -jar server.jar --nogui > boot.log 2>&1 &
echo $! > pid.txt
cd ../..
sleep 5

say "wait for 'Done' (up to 240s)"
for i in $(seq 1 48); do
  if grep -qE 'Done \(' .boot/run/boot.log 2>/dev/null; then echo "server up after ${i}0s"; break; fi
  if ! kill -0 "$(cat .boot/run/pid.txt)" 2>/dev/null; then echo "process died early"; break; fi
  sleep 5
done

say "server list ping (protocol 774 = 1.21.11)"
python3 tools/gateway/ping.py 127.0.0.1 25565 774 || echo "ping failed"

say "screenshot"
cd .boot/run && python3 ../../tools/gateway/shot.py 127.0.0.1 25565 /home/user/server-minecraft/server-config/plugins/TAB/animations.yml screenshot.png > shot.log 2>&1 || true; cd ../..
ls -l .boot/run/screenshot.png 2>/dev/null || true


say "log signals"
grep -E "Done \(|Paper|Purpur|Starting Minecraft" .boot/run/boot.log | tail -8 || true
echo "--- errors ---"
grep -E "ERROR|Could not load|Unsupported|Caused by" .boot/run/boot.log | head -15 || true
echo "--- enabled plugins ---"
grep -oE "Enabling [A-Za-z0-9_.-]+" .boot/run/boot.log | sed 's/Enabling //' | sort | head -60 || true

say "shutdown"
kill "$(cat .boot/run/pid.txt)" 2>/dev/null || true
sleep 5
cp .boot/run/boot.log "$OUT/boot-server.log" 2>/dev/null || true
cp .boot/run/screenshot.png "$OUT/screenshot.png" 2>/dev/null || true
tail -40 "$OUT/BOOT.log" || true
exit 0
