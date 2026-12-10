#!/usr/bin/env python3
"""Превью клиента: как выглядит сервер глазами игрока.

Картинка собирается из того, что сервер реально загрузил (server.properties,
TAB animations/header, SunLight scoreboard, greetings, ClearLag) плюс живой
ответ на server-list ping. Это не захват экрана игры (на CI-раннере нет GPU
и клиента), а честный рендер тех же строк, что сервер отправляет клиенту.

Usage: render.py <server-root> <out.png> [status.json]
"""
from __future__ import annotations

import json
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

BG = (13, 8, 20)
PANEL = (23, 15, 34)
PANEL2 = (30, 20, 44)
TEXT = (232, 226, 240)
DIM = (150, 140, 165)
BORDER = (70, 45, 105)

NAMED = {
    "black": (0, 0, 0), "dark_blue": (0, 0, 170), "dark_green": (0, 170, 0),
    "dark_aqua": (0, 170, 170), "dark_red": (170, 0, 0), "dark_purple": (170, 0, 170),
    "gold": (255, 170, 0), "gray": (170, 170, 170), "dark_gray": (85, 85, 85),
    "blue": (85, 85, 255), "green": (85, 255, 85), "aqua": (85, 255, 255),
    "red": (255, 85, 85), "light_purple": (255, 85, 255), "yellow": (255, 255, 85),
    "white": (255, 255, 255), "orange": (255, 170, 0),
}


def font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""),
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "DejaVuSans%s.ttf" % ("-Bold" if bold else ""),
    ]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()


GRAD_PAIRS = re.compile(r"#([0-9A-Fa-f]{6}):(#([0-9A-Fa-f]{6}))+")


def hexc(s):
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def parse(text):
    """Строка с &§-кодами и MiniMessage -> список (символ, цвет, bold)."""
    runs = []
    color = (255, 255, 255)
    bold = False
    i = 0
    grad = None          # список стопов активного градиента
    grad_stack = []
    n = len(text)
    while i < n:
        c = text[i]
        # --- MiniMessage
        if c == "<":
            end = text.find(">", i)
            if end != -1:
                tag = text[i + 1:end]
                low = tag.lower()
                if low.startswith("gradient:"):
                    stops = [hexc(x) for x in re.findall(r"#([0-9A-Fa-f]{6})", tag)]
                    grad_stack.append(grad)
                    grad = stops or None
                    i = end + 1
                    continue
                if low == "/gradient":
                    grad = grad_stack.pop() if grad_stack else None
                    i = end + 1
                    continue
                if low in ("/b", "b"):
                    bold = low == "b"
                    i = end + 1
                    continue
                if low.startswith("#") and len(low) == 7:
                    color = hexc(low[1:])
                    i = end + 1
                    continue
                if low in NAMED:
                    color = NAMED[low]
                    i = end + 1
                    continue
                i = end + 1
                continue
            runs.append((c, color, bold))
            i += 1
            continue
        # --- &x&R&R&G&G&B&B
        if c in "&" and text[i + 1:i + 2].lower() == "x" if i + 1 < n else False:
            seq = text[i + 2:i + 14]
            digits = [ch for ch in seq if ch.lower() in "0123456789abcdef"]
            if len(digits) >= 6:
                color = hexc("".join(digits[:6]))
                i += 14
                continue
        if c == "&" and i + 2 < n and text[i + 1].lower() == "#":
            color = hexc(text[i + 2:i + 8])
            i += 8
            continue
        if c in "&§":
            code = text[i + 1:i + 2].lower() if i + 1 < n else ""
            if code == "l":
                bold = True
                i += 2
                continue
            if code == "r":
                bold = False
                color = (255, 255, 255)
                i += 2
                continue
            i += 2
            continue
        runs.append((c, color, bold))
        i += 1
    if grad:
        # красим символы по стопам градиента
        chars = [r for r in runs]
        total = max(len(chars) - 1, 1)
        out = []
        for idx, (ch, col, b) in enumerate(chars):
            t = idx / total * (len(grad) - 1)
            k = min(int(t), len(grad) - 2) if len(grad) > 1 else 0
            f = t - k
            a, bb = grad[k], grad[min(k + 1, len(grad) - 1)]
            out.append((ch, tuple(int(a[j] + (bb[j] - a[j]) * f) for j in range(3)), b))
        runs = out
    return runs


def draw_runs(d, x, y, runs, fnt):
    for ch, col, bold in runs:
        f = fnt if not bold else fnt
        d.text((x, y), ch, font=f, fill=col)
        x += d.textlength(ch, font=f)
    return x


def wrap(runs, fnt, d, width):
    lines, cur, curw = [], [], 0
    for item in runs:
        w = d.textlength(item[0], font=fnt)
        if curw + w > width and cur:
            lines.append(cur)
            cur, curw = [], 0
        cur.append(item)
        curw += w
    if cur:
        lines.append(cur)
    return lines


def read(path, default=""):
    try:
        return open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return default


def clean(line):
    line = line.strip()
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "'\"":
        return line[1:-1]
    return line


def yaml_block(text, key):
    """Грубо вытащить значение по ключу (первое совпадение)."""
    m = re.search(rf"^\s*{re.escape(key)}:\s*(.+)$", text, re.M)
    return m.group(1).strip().strip("'\"") if m else ""


def animation_frames(path, name):
    text = read(path)
    m = re.search(rf"^{name}:\n(?:.*\n)*?(?=^\S|\Z)", text, re.M)
    if not m:
        return []
    return [x.strip().strip("'\"") for x in re.findall(r"^\s*-\s*(.+)$", m.group(0), re.M)]


def main():
    root = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "screenshot.png"
    status_path = sys.argv[3] if len(sys.argv) > 3 else None

    W, H = 1280, 800
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f_title = font(30, True)
    f_h = font(19, True)
    f = font(16)
    f_small = font(14)
    f_mono = font(15)

    # --- заголовок
    d.text((40, 26), "EnderWorld · 1.21.11 · Purpur", font=f_title, fill=(200, 160, 255))
    d.text((40, 64), "превью клиента — строки взяты из загруженных сервером конфигов",
           font=f_small, fill=DIM)

    # --- список серверов (MOTD из ping)
    motd = None
    ping_line = ""
    if status_path and os.path.exists(status_path):
        try:
            st = json.load(open(status_path, encoding="utf-8"))
            desc = st.get("description")
            motd = desc if isinstance(desc, str) else json.dumps(desc, ensure_ascii=False)
            ping_line = "%s  ·  protocol %s  ·  %s/%s игроков" % (
                st.get("version", {}).get("name"), st.get("version", {}).get("protocol"),
                st.get("players", {}).get("online"), st.get("players", {}).get("max"))
        except ValueError:
            pass
    if not motd:
        props = read(os.path.join(root, "server.properties"))
        m = re.search(r"^motd=(.*)$", props, re.M)
        motd = m.group(1).strip() if m else "EnderWorld"
    box = (40, 100, W - 40, 210)
    d.rounded_rectangle(box, 10, fill=PANEL, outline=BORDER, width=2)
    d.text((58, 112), "Сервер в списке", font=f_h, fill=DIM)
    runs = parse(motd)
    for i, line in enumerate(wrap(runs, f, d, W - 160)[:2]):
        draw_runs(d, 58, 142 + i * 26, line, f)
    d.text((58, 186), ping_line or "ping недоступен", font=f_small, fill=DIM)

    # --- таб: header из TAB/animations (3 кадра анимации)
    tab_anim = os.path.join(root, "plugins", "TAB", "animations.yml")
    frames = [clean(x) for x in animation_frames(tab_anim, "site")[:3]]
    box = (40, 230, 700, 452)
    d.rounded_rectangle(box, 10, fill=PANEL, outline=BORDER, width=2)
    d.text((58, 242), "Таб — бегущий градиент (3 кадра подряд)", font=f_h, fill=DIM)
    for i, fr in enumerate(frames):
        y = 276 + i * 52
        d.rounded_rectangle((56, y - 10, 684, y + 32), 6, fill=PANEL2)
        d.text((64, y - 6), f"кадр {i + 1}", font=f_small, fill=DIM)
        draw_runs(d, 210, y - 4, parse(fr), font(24, True))
    if not frames:
        d.text((58, 280), "TAB/animations.yml: анимация 'site' не найдена",
               font=f, fill=DIM)
    d.text((58, 424), "эти же кадры идут в header/footer таба и в title скорборда",
           font=f_small, fill=DIM)

    # --- скорборд
    sb = read(os.path.join(root, "plugins", "SunLight", "modules", "scoreboard",
                           "settings.yml"))
    board = sb[sb.find("Boards:"):] if "Boards:" in sb else sb
    title = yaml_block(board, "Title") or "EnderWorld"
    raw = board.split("Lines:")[1] if "Lines:" in board else ""
    body = [x for x in re.findall(r"^\s+- '?(.*?)'?$", raw, re.M) if x.strip(" '")][:9]
    box = (724, 230, W - 40, 452)
    d.rounded_rectangle(box, 10, fill=PANEL, outline=BORDER, width=2)
    d.text((742, 242), "Скорборд · SunLight", font=f_h, fill=DIM)
    tw = sum(d.textlength(ch, font=f) for ch, _, _ in parse(title))
    draw_runs(d, 742 + int((476 - tw) / 2), 274, parse(title), f_h)
    d.line((750, 302, 1210, 302), fill=BORDER)
    y = 312
    for ln in body:
        ln = clean(ln).replace("%animation:store%", "EnderWorld")
        w = sum(d.textlength(c, font=f_small) for c, _, _ in parse(ln))
        draw_runs(d, 742 + max(0, int((476 - w) / 2)), y, parse(ln), f_small)
        y += 17
        if y > 430:
            break

    # --- приветствие + ClearLag
    gr = read(os.path.join(root, "plugins", "SunLight", "modules", "greetings",
                           "settings.yml"))
    join = re.search(r"Join:\n(?:.*\n)*?\s*Message: '([^']*)'", gr)
    cl = read(os.path.join(root, "plugins", "ClearLag", "messages.yml"))
    auto = cl.split("autoclear:")[1] if "autoclear:" in cl else cl
    countdown = re.search(r"^\s*countdown:\s*'([^']*)'", auto, re.M)
    success = re.search(r"^\s*success:\s*'([^']*)'", auto, re.M)
    box = (40, 470, W - 40, 706)
    d.rounded_rectangle(box, 10, fill=PANEL, outline=BORDER, width=2)
    d.text((58, 482), "Чат: вход игрока и автоочистка ClearLag", font=f_h, fill=DIM)
    chats = [
        join.group(1).replace("%player_display_name%", "Steve")
        .replace("%player_prefix%", "") if join else "",
        countdown.group(1).replace("{time}", "15") if countdown else "",
        success.group(1).replace("{count}", "1 248") if success else "",
    ]
    y = 514
    for line in [c for c in chats if c]:
        d.rounded_rectangle((56, y - 8, 1224, y + 30), 5, fill=PANEL2)
        draw_runs(d, 68, y - 2, parse(line), f)
        y += 46

    d.text((58, 634), "Палитра анимированного градиента", font=f_small, fill=DIM)
    stops = [(0x4B, 0x00, 0x82), (0x7B, 0x0F, 0xE0), (0xA8, 0x55, 0xF7),
             (0xC7, 0x9F, 0xFF), (0xE8, 0xD5, 0xFF)]
    x = 58
    for i in range(120):
        t = i / 119
        seg = t * (len(stops) - 1)
        k = min(int(seg), len(stops) - 2)
        fr = seg - k
        col = tuple(int(stops[k][j] + (stops[k + 1][j] - stops[k][j]) * fr) for j in range(3))
        d.rectangle((x, 656, x + 9, 672), fill=col)
        x += 9
    d.text((58, 678), "#7B0FE0 → #7B0FE0 → #A855F7 → #C79FFF → #E8D5FF",
           font=f_small, fill=DIM)

    # --- подпись
    d.text((40, H - 34),
           "рендер строк, которые сервер отдаёт клиенту · не захват экрана игры",
           font=f_small, fill=(110, 100, 125))
    img.save(out)
    print(f"written {out} ({W}x{H})")


if __name__ == "__main__":
    main()
