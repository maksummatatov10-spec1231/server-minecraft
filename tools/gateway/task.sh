#!/usr/bin/env bash
# Minecraft server build gateway task — runs on a GitHub Actions runner (full internet).
# The sandbox downloads the archive and performs the static audit HERE, then commits
# only the small text reports back to the branch. Nothing large ever enters git.
#
# Env:
#   ARCHIVE_ID   Google Drive file id of the server archive (required)
#   ARCHIVE_MD5  expected md5 of the archive (optional but recommended)
#   TASK         what to do: "audit" (default) | "fetch" (also export whole tree as tar parts)
set -uo pipefail

OUT="${OUT:-gateway-out}"
ARCHIVE_DIR="${ARCHIVE_DIR:-.gateway-work}"
: "${ARCHIVE_ID:?ARCHIVE_ID is required}"
: "${TASK:=audit}"

mkdir -p "$OUT" "$ARCHIVE_DIR"
LOG="$OUT/RUNLOG.txt"
exec > >(tee "$LOG") 2>&1

say() { echo; echo "===== $* ====="; }

say "gateway start $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "task=$TASK archive_id=$ARCHIVE_ID expected_md5=${ARCHIVE_MD5:-none}"
uname -a; nproc; free -h | head -2; df -h . | tail -1
echo "java:"; java -version 2>&1 | head -3
python3 -V

say "install tooling"
pip install --quiet --disable-pip-version-check gdown 2>&1 | tail -2
if ! command -v unzip >/dev/null || ! command -v 7z >/dev/null; then
  sudo apt-get update -qq >/dev/null 2>&1 || true
  sudo apt-get install -y -qq unzip p7zip-full >/dev/null 2>&1 || true
fi
command -v unzip 7z

say "download archive from Google Drive"
ZIP="$ARCHIVE_DIR/archive.zip"
DL_URL="https://drive.usercontent.google.com/download?id=${ARCHIVE_ID}&export=download&confirm=t"
curl -L --fail --retry 3 --retry-delay 3 --max-time 1800 -o "$ZIP" "$DL_URL" || \
  gdown "https://drive.google.com/uc?id=${ARCHIVE_ID}" -O "$ZIP"
ls -l "$ZIP"
GOT_SIZE=$(stat -c%s "$ZIP")
GOT_MD5=$(md5sum "$ZIP" | cut -d' ' -f1)
echo "size: $GOT_SIZE"
echo "md5 : $GOT_MD5"
if [ -n "${ARCHIVE_MD5:-}" ]; then
  if [ "$GOT_MD5" = "$ARCHIVE_MD5" ]; then echo "MD5 MATCH"; else echo "MD5 MISMATCH (expected $ARCHIVE_MD5)"; fi
fi
# some Drive files come down as an HTML "virus scan" interstitial
if head -c 200 "$ZIP" | grep -qi '<!doctype html\|<html'; then
  echo "ERROR: got an HTML page instead of the archive"; head -c 600 "$ZIP"; exit 1
fi

say "extract"
mkdir -p "$ARCHIVE_DIR/extracted"
if unzip -q -o "$ZIP" -d "$ARCHIVE_DIR/extracted"; then
  echo "unzip ok"
elif command -v 7z >/dev/null && 7z x -y -o"$ARCHIVE_DIR/extracted" "$ZIP" >/dev/null; then
  echo "7z ok"
else
  echo "ERROR: cannot extract"; exit 1
fi
V="$ARCHIVE_DIR/extracted"
# strip a single wrapper directory if the zip has one
ROOT="$V"
if [ "$(find "$V" -mindepth 1 -maxdepth 1 | wc -l)" -eq 1 ] && [ -d "$(find "$V" -mindepth 1 -maxdepth 1)" ]; then
  ROOT="$(find "$V" -mindepth 1 -maxdepth 1)"
fi
echo "server root: $ROOT"
find "$ROOT" -maxdepth 2 | sed "s|$ROOT|.|" | sort | head -80
echo "files: $(find "$ROOT" -type f | wc -l)   dirs: $(find "$ROOT" -type d | wc -l)"
du -sh "$ROOT" 2>/dev/null | cut -f1

say "run audit"
python3 "$(dirname "$0")/audit.py" "$ROOT" "$OUT" || echo "AUDIT_EXIT=$?"

say "export tree listing"
{
  echo "size_bytes	relpath"
  find "$ROOT" -type f -printf '%s\t%P\n' 2>/dev/null | sort -k2
} > "$OUT/tree.tsv"
echo "tree lines: $(wc -l < "$OUT/tree.tsv")"
echo "total bytes: $(awk -F'\t' 'NR>1{s+=$1} END{print s}' "$OUT/tree.tsv")"

if [ "$TASK" = "fetch" ]; then
  say "export tree as chunked tar (for full offline work)"
  mkdir -p "$OUT/tree"
  tar -czf "$ARCHIVE_DIR/tree.tgz" -C "$ROOT" .
  echo "tree.tgz size: $(stat -c%s "$ARCHIVE_DIR/tree.tgz")"
  split -b 94371840 -d -a 3 "$ARCHIVE_DIR/tree.tgz" "$OUT/tree/treepart"
  ( cd "$OUT/tree" && md5sum treepart* > MANIFEST.txt && ls -l >> MANIFEST.txt )
  cat "$OUT/tree/MANIFEST.txt"
fi

say "done $(date -u +%Y-%m-%dT%H:%M:%SZ)"
ls -lR "$OUT" | head -40
