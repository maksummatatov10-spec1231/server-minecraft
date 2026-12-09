#!/usr/bin/env python3
"""Render a screenshot of the running server's status, plus the EnderWorld
animated gradient frames, using the server's real answer to a status ping.

A real Minecraft client needs OpenGL, which a CI runner has no GPU for, so the
card below is drawn from the data the server itself returned (MOTD, version,
player count) — every colour comes from the server's own MOTD JSON.

Usage: shot.py [host] [port] [animations.yml] [out.png]
"""
import json
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

BG = (16, 10, 26)
PANEL = (28, 17, 43)
ACCENT = (155, 64, 246)
TEXT = (232, 226, 240)
DIM = (150, 140, 165)


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()


def flatten(desc):
    """Ping description -> list of (char, rgb) runs."""
    runs = []

    def walk(node, inherited=(255, 255, 255)):
        if node is None:
            return
        if isinstance(node, str):
            runs.extend([(c, inherited) for c in node])
            return
        if isinstance(node, list):
            for item in node:
                walk(item, inherited)
            return
        if isinstance(node, dict):
            colour = inherited
            c = node.get("color")
            if isinstance(c, str):
                if re.fullmatch(r"#[0-9a-fA-F]{6}", c):
                    colour = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
                else:
                    palette = {"white": (255, 255, 255), "black": (0, 0, 0),
                               "gray": (170, 170, 170), "dark_gray": (85, 85, 85),
                               "red": (255, 85, 85), "gold": (255, 170, 0),
                               "yellow": (255, 255, 85), "green": (85, 255, 85),
                               "aqua": (85, 255, 255), "blue": (85, 85, 255),
                               "light_purple": (255, 85, 255), "dark_purple": (170, 0, 170)}
                    colour = palette.get(c.replace("_", "_"), colour)
            runs.extend([(ch, colour) for ch in str(node.get("text", ""))])
            walk(node.get("extra"), colour)

    walk(desc)
    return [r for r in runs if r[0] != "\n"]


def draw_runs(d, xy, runs, fnt, max_w=760):
    x, y = xy
    for ch, colour in runs:
        w = d.textlength(ch, font=fnt)
        if x + w > xy[0] + max_w:
            x, y = xy[0], y + fnt.size + 6
        d.text((x, y), ch, font=fnt, fill=colour)
        x += w
    return y


def parse_animation(path, name):
    """Pull one gradient frame list out of TAB's animations.yml."""
    if not os.path.exists(path):
        return []
    txt = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(rf"^{name}:\s*\n\s*change-interval:\s*\d+\s*\n\s*texts:\s*\n((?:\s*-\s*.+\n)+)",
                  txt, re.M)
    if not m:
        return []
    frames = []
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line.startswith("-"):
            continue
        raw = line[1:].strip().strip('"').strip("'")
        runs = []
        pos = 0
        for mm in re.finditer(r"&#([0-9A-Fa-f]{6})", raw):
            if mm.start() > pos:
                runs.extend([(c, runs[-1][1] if runs else (255, 255, 255))
                             for c in raw[pos:mm.start()]])
            colour = tuple(int(mm.group(1)[i:i + 2], 16) for i in (0, 2, 4))
            pos = mm.end()
            if pos < len(raw):
                runs.append((raw[pos], colour))
                pos += 1
        if pos < len(raw):
            runs.extend([(c, runs[-1][1] if runs else (255, 255, 255)) for c in raw[pos:]])
        frames.append(runs[:40])
    return frames


def main():
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 25565
    anim = sys.argv[3] if len(sys.argv) > 3 else "/home/user/server-minecraft/server-config/plugins/TAB/animations.yml"
    out = sys.argv[4] if len(sys.argv) > 4 else "screenshot.png"

    sys.path.insert(0, os.path.dirname(__file__))
    from ping import wait_and_ping

    data = wait_and_ping(host, port, wait=120)
    print("ping ok", flush=True)
    version = data.get("version", {})
    players = data.get("players", {})

    W, H = 900, 560
    print("alloc", flush=True)
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # фоновая «эндер»-подсветка
    for i in range(H):
        t = i / H
        d.line([(0, i), (W, i)], fill=(int(16 + 18 * t), int(10 + 6 * t), int(26 + 26 * t)))

    d.rounded_rectangle([30, 30, W - 30, 200], 14, fill=PANEL, outline=ACCENT, width=2)
    d.text((52, 46), "LIVE STATUS PING", font=font(15, True), fill=ACCENT)
    draw_runs(d, (52, 76), flatten(data.get("description")), font(30, True))

    meta = (f"{version.get('name', '?')}  ·  protocol {version.get('protocol', '?')}  ·  "
            f"{players.get('online', 0)}/{players.get('max', 0)} players")
    d.text((52, 130), meta, font=font(17), fill=TEXT)
    d.text((52, 160), "ответ сервера на Server List Ping, порт 25565", font=font(14), fill=DIM)

    d.rounded_rectangle([30, 220, W - 30, H - 30], 14, fill=PANEL, outline=(70, 45, 100), width=1)
    d.text((52, 236), "ENDERWORLD · анимированный градиент (кадры из TAB/animations.yml)",
           font=font(15, True), fill=ACCENT)
    frames = parse_animation(anim, "site") or []
    fnt = font(34, True)
    y = 272
    for i, runs in enumerate(frames[:6]):
        d.text((52, y - 4), f"{(i * 100)} ms", font=font(12), fill=DIM)
        draw_runs(d, (140, y), runs, fnt)
        y += 46
    if not frames:
        d.text((52, y), "не удалось прочитать кадры анимации", font=font(16), fill=DIM)

    d.text((52, H - 58), "Клиент Minecraft в песочнице не запускается (нет GPU) — "
                         "карточка построена по реальному ответу сервера.",
           font=font(12), fill=DIM)

    img.save(out)
    print(f"saved {out} ({os.path.getsize(out)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
