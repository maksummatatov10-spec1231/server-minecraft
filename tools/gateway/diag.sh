#!/usr/bin/env bash
set -uo pipefail
OUT="${OUT:-gateway-out}"; mkdir -p "$OUT"
exec > >(tee "$OUT/DIAG.txt") 2>&1
echo "== egress IP / ASN =="
curl -s --max-time 15 https://ipinfo.io/json || echo "ipinfo failed"
echo
echo "== test own file vs target file, same endpoint =="
for id in 1XLWnFawWjLKGGiRWC1chFf9qenwfZWYo 1CdMpGnAMeZNZX6EFuWnISeuT__LR9Ab-; do
  echo "--- id=$id ---"
  for url in "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t" \
             "https://drive.google.com/uc?export=download&id=$id" \
             "https://drive.google.com/file/d/$id/view"; do
    echo -n "  $url -> "
    curl -s -o /dev/null -w "%{http_code} type=%{content_type} size=%{size_download}\n" \
      -L --max-time 30 -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36" "$url"
  done
done
echo "== first 300 bytes of the target response =="
curl -s -L --max-time 30 "https://drive.google.com/uc?export=download&id=1CdMpGnAMeZNZX6EFuWnISeuT__LR9Ab-" | head -c 300
echo
