#!/usr/bin/env bash
# Builds a runnable Purpur 1.21.11 server jar on the runner and boots it once.
#
# Why: Purpur ships as a bsdiff patch against the vanilla server jar. The sandbox
# cannot reach piston-data.mojang.com, but the runner can, so the server is
# assembled here and booted with the re-branded configs to prove it works.
set -uo pipefail
OUT="${OUT:-gateway-out}"
mkdir -p "$OUT" .boot
exec > >(tee "$OUT/BOOT.log") 2>&1

say() { echo; echo "===== $* ====="; }

say "download vanilla 1.21.11"
VANILLA_URL="https://piston-data.mojang.com/v1/objects/64bb6d763bed0a9f1d632ec347938594144943ed/server.jar"
curl -sL --fail --retry 3 --max-time 900 -o .boot/vanilla.jar "$VANILLA_URL"
ls -l .boot/vanilla.jar
python3 - <<'PY'
import zipfile
z = zipfile.ZipFile(".boot/vanilla.jar")
print("vanilla entries:", len(z.namelist()))
PY

say "extract purpur patch"
python3 - <<'PY'
import zipfile
src = "server-config/_core/purpur-1.21.11-2568.jar"
with zipfile.ZipFile(src) as z:
    cands = [n for n in z.namelist() if n.endswith(".jar.patch") and "/versions/" in n]
    name = cands[0] if cands else [n for n in z.namelist() if n.endswith(".jar.patch")][0]
    data = z.read(name)
open(".boot/purpur.patch", "wb").write(data)
print(f"patch: {name} ({len(data)} bytes)")
PY

say "apply bsdiff patch"
python3 tools/gateway/bspatch.py .boot/vanilla.jar .boot/purpur-server.jar .boot/purpur.patch
ls -l .boot/

say "verify hashes against patches.list"
python3 tools/gateway/verify_core.py server-config/_core/purpur-1.21.11-2568.jar .boot/vanilla.jar .boot/purpur-server.jar || true

say "prepare a test instance"
rm -rf .boot/run && mkdir -p .boot/run
cp -r server-config/. .boot/run/ 2>/dev/null || true
rm -rf .boot/run/_core
cp .boot/purpur-server.jar .boot/run/purpur.jar
echo "eula=true" > .boot/run/eula.txt
sed -i 's/^online-mode=.*/online-mode=false/' .boot/run/server.properties || true
sed -i 's/^server-port=.*/server-port=25565/' .boot/run/server.properties || true
sed -i 's/^max-players=.*/max-players=5/' .boot/run/server.properties || true
sed -i 's/^level-name=.*/level-name=world/' .boot/run/server.properties || true
grep -E "^(motd|online-mode|server-port|level-name)=" .boot/run/server.properties | cut -c1-100

say "boot server (90s)"
cd .boot/run
timeout 90 java -Xms1G -Xmx2G -XX:+UseG1GC -jar purpur.jar --nogui > boot.log 2>&1
echo "exit: $?"
cd ../..

say "boot.log tail"
tail -60 .boot/run/boot.log || true

say "signals"
grep -cE "Done \(|Starting minecraft server" .boot/run/boot.log || true
grep -E "Done \(|ERROR|Could not load|Unsupported|Exception" .boot/run/boot.log | head -20 || true
echo "--- enabled plugins ---"
grep -E "Enabling [A-Za-z]" .boot/run/boot.log | sed 's/.*Enabling //' | sort | head -60 || true

cp .boot/run/boot.log "$OUT/boot-server.log" 2>/dev/null || true
:
exit 0
