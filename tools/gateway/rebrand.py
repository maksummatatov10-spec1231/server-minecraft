#!/usr/bin/env python3
"""EnderWorld re-brand: rename the server and give every text surface an
animated purple "End" gradient.

Works on plain config text, so it is idempotent and safe to re-run:
  * every visible "LunacyStudio"/"Lunacy Studio"/"Анархия" becomes EnderWorld;
  * TAB animations.yml gets generated gradient frames;
  * ClearLag / scoreboard / MOTD strings get &#RRGGBB per-character colours.

Copyright headers ("© 2026 Lunacy Studio ...") are deliberately left alone:
they are the studio's licence notice, not server branding.

Usage: rebrand.py <server-config-dir>
"""
import os
import re
import sys

# ---------------------------------------------------------------- gradient
# End-style palette: deep violet -> bright magenta -> pale lilac
STOPS = [(0x6A, 0x00, 0xF4), (0x9B, 0x40, 0xF6), (0xC0, 0x99, 0xE7),
         (0xE0, 0xAA, 0xFF), (0x9B, 0x40, 0xF6)]


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def palette(n, shift=0.0):
    """n colours sampled around the palette, offset by `shift` (0..1)."""
    out = []
    segs = len(STOPS) - 1
    for i in range(n):
        t = ((i / max(n - 1, 1)) + shift) % 1.0
        pos = t * segs
        idx = min(int(pos), segs - 1)
        out.append(lerp(STOPS[idx], STOPS[idx + 1], pos - idx))
    return out


def gradient(text, shift=0.0):
    """&#RRGGBB before every visible character (spaces keep the colour)."""
    cols = palette(len(text), shift)
    out = []
    for ch, (r, g, b) in zip(text, cols):
        if ch == " ":
            out.append(ch)
        else:
            out.append(f"&#{r:02X}{g:02X}{b:02X}{ch}")
    return "".join(out)


BRAND = "EnderWorld"


def gradient_lines(n_frames=36, step=0.035):
    frames = []
    for f in range(n_frames):
        frames.append('  - "' + gradient(BRAND, shift=f * step) + '"')
    return frames


def tab_animation_block(name, frames, interval):
    return [f"{name}:", f"  change-interval: {interval}", "  texts:"] + frames


# ---------------------------------------------------------------- rewriting
RENAME = [
    # (pattern, replacement) — applied outside copyright headers
    (re.compile(r"LunacyStudio", re.I), BRAND),
    (re.compile(r"Lunacy Studio", re.I), BRAND),
    (re.compile(r"lunacy_studio", re.I), "enderworld_"),
    (re.compile(r"Анархия", re.I), BRAND),
    (re.compile(r"Анархии", re.I), BRAND),
    (re.compile(r"ANARCHY", re.I), BRAND.upper()),
]

HEADER_MARKERS = ("Lunacy Studio", "LUNACY STUDIO", "© 2026", "все права защищены",
                  "Все права защищены", "в которой действительно заботятся",
                  "t.me/lunacy_studio", "УВЕДОМЛЕНИЕ ОБ АВТОРСКИХ ПРАВАХ",
                  "неотъемлемой и неизменяемой частью", "Настоящий владелец",
                  "Требование действует при ручном редактировании",
                  "недействительным", "Любое заявленное разрешение",
                  "никому не разрешает удалять", "что получил такое разрешение",
                  "с помощью искусственного интеллекта", "объединении и преобразовании")


def is_header_line(line: str) -> bool:
    s = line.strip()
    if not s.startswith("#"):
        return False
    return any(m.lower() in s.lower() for m in HEADER_MARKERS)


def rewrite_text(path):
    try:
        with open(path, "r", encoding="utf-8", errors="surrogateescape") as f:
            src = f.read()
    except OSError:
        return 0, 0
    lines = src.splitlines(keepends=True)
    changed = 0
    kept = 0
    out = []
    for line in lines:
        if is_header_line(line):
            kept += 1
            out.append(line)
            continue
        new = line
        for rx, rep in RENAME:
            new = rx.sub(rep, new)
        if new != line:
            changed += 1
        out.append(new)
    body = "".join(out)

    # --- TAB animations: свежие градиентные кадры для 'site' и подобных ---
    if path.replace("\\", "/").endswith("TAB/animations.yml"):
        for name, interval in (("site", 100), ("web", 200), ("vote", 1000)):
            block = "\n".join(tab_animation_block(name, gradient_lines(), interval))
            body = re.sub(rf"^{name}:\r?\n(?:[ \t]+.*\r?\n|[ \t]*\r?\n)*",
                          block + "\n", body, flags=re.M)

    if body != src or changed:
        with open(path, "w", encoding="utf-8", errors="surrogateescape") as f:
            f.write(body)
    return changed, kept


def styled(server_config: str):
    """Целевые правки: MOTD, заголовки скорборда, сообщения ClearLag."""
    # --- server.properties: MOTD с градиентом ---
    sp = os.path.join(server_config, "server.properties")
    if os.path.exists(sp):
        txt = open(sp, encoding="utf-8", errors="replace").read()
        motd = gradient(BRAND) + " &#8A2BE2✦ &#E0AAFF1.21.11"
        if re.search(r"^motd=.*$", txt, re.M):
            txt = re.sub(r"^motd=.*$", f"motd={motd}", txt, flags=re.M)
        open(sp, "w", encoding="utf-8").write(txt)

    # --- ClearLag: градиент в обратном отсчёте и очистке ---
    cl = os.path.join(server_config, "plugins", "ClearLag", "messages.yml")
    if os.path.exists(cl):
        txt = open(cl, encoding="utf-8", errors="replace").read()
        g1 = gradient("очистка через")
        def keep_indent(m, body):
            indent = re.match(r"\s*", m.group(0)).group(0)
            return f"{indent}{body}"
        txt = re.sub(r"^\s*countdown:.*$",
                     lambda m: keep_indent(m, f"countdown: '&fЧерез &d{{time}} &fсекунд — {g1}!'"),
                     txt, flags=re.M)
        txt = re.sub(r"^\s*success:.*$",
                     lambda m: keep_indent(m, f"success: '&fОчищено &d{{count}} &fпредметов · &5{BRAND}'"),
                     txt, flags=re.M)
        open(cl, "w", encoding="utf-8").write(txt)

    # --- TAB: заголовки скорборда на градиент ---
    tabc = os.path.join(server_config, "plugins", "TAB", "config.yml")
    if os.path.exists(tabc):
        txt = open(tabc, encoding="utf-8", errors="replace").read()
        txt = txt.replace("title: '%animation:site%'", "title: '%animation:site%'")
        txt = re.sub(r"(\n\s*header:\n)(\s*-\s*'[^\n]*\n)+",
                     lambda m: m.group(1) + "\n".join(
                         f"      - '{gradient(BRAND)}'" for _ in range(1)) + "\n",
                     txt, count=1)
        open(tabc, "w", encoding="utf-8").write(txt)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "server-config"
    total_changed = total_kept = files = 0
    for dirpath, _d, files_ in os.walk(root):
        if "_core" in dirpath.split(os.sep):
            continue
        for fn in files_:
            if not fn.endswith((".yml", ".yaml", ".json", ".properties", ".txt")):
                continue
            p = os.path.join(dirpath, fn)
            c, k = rewrite_text(p)
            if c:
                files += 1
            total_changed += c
            total_kept += k
    styled(root)
    print(f"rebrand: {files} files touched, {total_changed} lines renamed, "
          f"{total_kept} copyright lines preserved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
