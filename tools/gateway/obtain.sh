#!/usr/bin/env bash
# Puts the server archive at $ARCHIVE_DIR/archive.zip.
# Source is chosen in this order:
#   1. ARCHIVE_URL  (direct https link, e.g. a GitHub release asset)
#   2. ARCHIVE_ID   (public Google Drive id — only works from residential IPs)
set -uo pipefail
DIR="$(dirname "$0")"
mkdir -p "${ARCHIVE_DIR:-.gateway-work}"
ZIP="${ARCHIVE_DIR:-.gateway-work}/archive.zip"

if [ -n "${PARTS_FOLDER_ID:-}" ]; then
  echo "source: Google Drive folder $PARTS_FOLDER_ID (parts: ${PARTS:-})"
  mkdir -p .gateway-work/parts
  for name in ${PARTS:-}; do
    python3 "$DIR/drive_fetch.py" "$name" ".gateway-work/parts/$name" || exit 1
  done
  echo "joining parts"
  cat .gateway-work/parts/* > "$ZIP"
elif [ -n "${ARCHIVE_URL:-}" ]; then
  echo "source: ARCHIVE_URL"
  curl -L --fail --retry 3 --max-time 1800 -o "$ZIP" "$ARCHIVE_URL"
elif [ -n "${ARCHIVE_ID:-}" ]; then
  echo "source: Google Drive ($ARCHIVE_ID)"
  python3 "$DIR/drive_fetch.py" "$ARCHIVE_ID" "$ZIP" "${ARCHIVE_MD5:-}"
else
  echo "no archive source configured"; exit 1
fi

SIZE=$(stat -c%s "$ZIP")
MD5=$(md5sum "$ZIP" | cut -d' ' -f1)
echo "downloaded: $SIZE bytes, md5 $MD5"
if [ -n "${ARCHIVE_MD5:-}" ]; then
  if [ "$MD5" = "$ARCHIVE_MD5" ]; then echo "MD5 MATCH"; else
    echo "MD5 MISMATCH: expected $ARCHIVE_MD5, got $MD5"
    echo "size expected 187180303, got $SIZE"
    [ "${ALLOW_MD5_MISMATCH:-0}" = "1" ] || exit 1
    echo "continuing anyway (ALLOW_MD5_MISMATCH=1)"
  fi
fi
grep -qi '<!doctype html\|<html' <(head -c 200 "$ZIP") && { echo "got HTML, not the archive"; exit 1; }
echo "$SIZE" > "${ARCHIVE_DIR:-.gateway-work}/size.txt"
