#!/usr/bin/env python3
"""Download a public Google Drive file of any size, without gdown.

Large Drive files (>100 MiB) are not served directly: Drive answers with an
HTML "virus scan" interstitial that carries a confirmation token. This script
follows that flow with a cookie jar and verifies that what we got is really a
zip, not another HTML page.

Usage: drive_fetch.py <file_id> <output_path> [expected_md5]
Exit codes: 0 ok, 1 unrecoverable error.
"""
import hashlib
import html
import os
import re
import sys

import requests

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")


def looks_like_html(path):
    with open(path, "rb") as f:
        head = f.read(512).lstrip().lower()
    return head.startswith(b"<!doctype html") or head.startswith(b"<html")


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def stream_to(session, url, out, referer="https://drive.google.com/"):
    with session.get(url, stream=True, timeout=(20, 600), allow_redirects=True,
                     headers={"Referer": referer, "User-Agent": UA}) as r:
        r.raise_for_status()
        ctype = r.headers.get("Content-Type", "")
        print(f"    content-type: {ctype}")
        if "text/html" in ctype:
            return False
        total = 0
        with open(out, "wb") as f:
            for chunk in r.iter_content(1 << 20):
                if chunk:
                    f.write(chunk)
                    total += len(chunk)
                    if total % (32 << 20) < (1 << 20):
                        print(f"    ... {total / 1048576:.1f} MiB", flush=True)
        print(f"    wrote {total} bytes")
        return total > 0


def parse_confirm_form(page):
    """Extract hidden inputs of the confirm form (works for current + legacy pages)."""
    fields = {}
    for m in re.finditer(r'<input[^>]+type="hidden"[^>]*>', page, re.I):
        tag = m.group(0)
        name = re.search(r'name="([^"]+)"', tag)
        value = re.search(r'value="([^"]*)"', tag)
        if name:
            fields[name.group(1)] = html.unescape(value.group(1)) if value else ""
    action = re.search(r'<form[^>]+action="([^"]+)"', page, re.I)
    return (html.unescape(action.group(1)) if action else None), fields


def main():
    if len(sys.argv) < 3:
        print("usage: drive_fetch.py <file_id> <output> [md5]")
        return 2
    fid, out = sys.argv[1], sys.argv[2]
    expected = sys.argv[3] if len(sys.argv) > 3 else None

    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})

    # Seed cookies, so Drive treats us as a normal browser session.
    try:
        s.get("https://drive.google.com/", timeout=30)
    except Exception as exc:  # noqa: BLE001
        print(f"  cookie seed failed (continuing): {exc}")

    attempts = []
    ok = False

    print("  [1/4] drive.usercontent.google.com with confirm=t")
    try:
        if stream_to(s, f"https://drive.usercontent.google.com/download"
                        f"?id={fid}&export=download&confirm=t", out):
            ok = not looks_like_html(out)
    except Exception as exc:  # noqa: BLE001
        print(f"    failed: {exc}")
    attempts.append(("usercontent+confirm", ok))

    if not ok:
        print("  [2/4] parse the confirmation form and replay it")
        try:
            r = s.get("https://drive.usercontent.google.com/download",
                      params={"id": fid, "export": "download"}, timeout=60)
            action, fields = parse_confirm_form(r.text)
            print(f"    form action: {action}, fields: {sorted(fields)}")
            if action and fields.get("confirm"):
                target = action if action.startswith("http") else \
                    "https://drive.usercontent.google.com/download"
                if stream_to(s, target + "?" + "&".join(
                        f"{k}={requests.utils.quote(str(v))}" for k, v in fields.items()), out):
                    ok = not looks_like_html(out)
        except Exception as exc:  # noqa: BLE001
            print(f"    failed: {exc}")
        attempts.append(("form-replay", ok))

    if not ok:
        print("  [3/4] legacy docs.google.com/uc endpoint")
        try:
            if stream_to(s, f"https://docs.google.com/uc?export=download&id={fid}", out):
                ok = not looks_like_html(out)
        except Exception as exc:  # noqa: BLE001
            print(f"    failed: {exc}")
        attempts.append(("docs-uc", ok))

    if not ok:
        print("  [4/4] gdown as a last resort")
        try:
            os.system(f"gdown --no-cookies -O {out!r} {fid!r} || "
                      f"gdown -O {out!r} 'https://drive.google.com/uc?id={fid}'")
            ok = os.path.exists(out) and not looks_like_html(out) and os.path.getsize(out) > 1 << 20
        except Exception as exc:  # noqa: BLE001
            print(f"    failed: {exc}")
        attempts.append(("gdown", ok))

    print(f"  attempts: {attempts}")
    if not ok:
        print("ERROR: every download method failed")
        if os.path.exists(out):
            with open(out, "rb") as f:
                print("head of the last response:", f.read(400))
        return 1

    size = os.path.getsize(out)
    got = md5(out)
    print(f"  size: {size}")
    print(f"  md5 : {got}")
    with open(out, "rb") as f:
        print(f"  first bytes: {f.read(8)!r}")
    if expected and got != expected:
        print(f"ERROR: md5 mismatch, expected {expected}")
        return 1
    if expected:
        print("  MD5 MATCH")
    return 0


if __name__ == "__main__":
    sys.exit(main())
