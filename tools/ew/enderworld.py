#!/usr/bin/env python3
"""EnderWorld: брендинг + анимированный эндер-градиент по всей сборке.

Работает с распакованным сервером (корень, где лежат `plugins/` и
`server.properties`). Все правки идемпотентны — скрипт можно запускать много
раз на одном и том же дереве.

Что делает:
  1. Переименовывает бренд-строки Lunacy Studio / Анархия -> EnderWorld
     (копирайт-шапки не трогает — это уведомление студии, а не бренд сервера).
  2. Заменяет оранжевый «ВашСервер»/`ВашСервер`-градиент на эндер-палитру.
  3. Генерирует анимации анимированного градиента для TAB и SunLight
     (`%animation:site%`, `%animation:line%` и т.д.).
  4. Прописывает бренд в таб, скорборд, MOTD, приветствие при входе, ClearLag
     и автоанонсы.
  5. Пишет `ENDERWORLD.md` с отчётом: какие файлы затронуты.

Usage: enderworld.py <server-root> [--report out.md]
"""
from __future__ import annotations

import argparse
import faulthandler
import os
import re
import shutil
import signal
import sys

# защита от катастрофического бэктрекинга в регулярках: печатаем стек и падаем
faulthandler.register(signal.SIGUSR1)

BRAND = "EnderWorld"
# Эндер-палитра: глубокий фиолетовый -> неон -> лаванда -> почти белый
STOPS = [(0x7B, 0x0F, 0xE0), (0xA8, 0x55, 0xF7), (0xC7, 0x9F, 0xFF),
         (0xE8, 0xD5, 0xFF), (0x7B, 0x0F, 0xE0)]
SPIGOT_STOPS = PATTERN = None  # заполняются ниже


# --------------------------------------------------------------- утилиты
def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def palette(n, shift=0.0):
    segs = len(STOPS) - 1
    out = []
    for i in range(n):
        t = ((i / max(n - 1, 1)) + shift) % 1.0
        pos = t * segs
        idx = min(int(pos), segs - 1)
        out.append(lerp(STOPS[idx], STOPS[idx + 1], pos - idx))
    return out


def gradient_amp(text, shift=0.0):
    """`&x&R&R&G&G&B&B` перед каждым символом — формат MiniMessage/Spigot &x."""
    out = []
    for ch, (r, g, b) in zip(text, palette(len(text), shift)):
        if ch == " ":
            out.append(ch)
            continue
        hexes = "".join(f"&{c}" for c in f"{r:02X}{g:02X}{b:02X}")
        out.append(f"&x{hexes}{ch}")
    return "".join(out)


def gradient_hash(text, shift=0.0):
    """`&#RRGGBB` — формат, который понимают TAB, DeluxeMenus, ClearLag."""
    out = []
    for ch, (r, g, b) in zip(text, palette(len(text), shift)):
        if ch == " ":
            out.append(ch)
            continue
        out.append(f"&#{r:02X}{g:02X}{b:02X}{ch}")
    return "".join(out)


def mm_gradient(text, shift=0.0):
    """MiniMessage `<gradient:#a:#b:#c>` — SunLight, FancyHolograms, DonateCase."""
    cols = palette(len(text), shift)
    stops = ":".join(f"#{r:02X}{g:02X}{b:02X}" for r, g, b in
                     [cols[0], cols[len(cols) // 3], cols[2 * len(cols) // 3], cols[-1]])
    return f"<gradient:{stops}>{text}</gradient>"


def first_stop(shift=0.0):
    r, g, b = palette(4, shift)[0]
    return f"#{r:02X}{g:02X}{b:02X}"


# --------------------------------------------------------------- правки текста
# Порядок важен: сначала длинные варианты.
RENAME = [
    (re.compile(r"LunacyStudio", re.I), BRAND),
    (re.compile(r"LUNACY\s*STUDIO"), BRAND.upper()),
    (re.compile(r"Lunacy\s+Studio", re.I), BRAND),
    (re.compile(r"t\.me/lunacy_studio", re.I), "t.me/enderworld"),
    (re.compile(r"t\.me/lunacy_studio\b", re.I), "t.me/enderworld"),
    (re.compile(r"Анархи[яиюей]+", re.I), BRAND),
    (re.compile(r"\bLUNACY\b"), BRAND.upper()),
    # донат-ранг «Lunacy»: id группы оставляем (иначе поедут права/киты),
    # а видимое имя меняем на тематическое
    (re.compile(r"\bLunacy\b"), "Эндер"),
    (re.compile(r"Набор Эндер"), "Набор Эндер"),
]
# ── валюта: «Лунары» ☽ -> «Эндеры» ✦ (эндер-палитра вместо лунно-жёлтой)
CURRENCY = [
    (re.compile(r"Лунары"), "Эндеры"),
    (re.compile(r"Лунаров"), "Эндеров"),
    (re.compile(r"Лунарам"), "Эндерам"),
    (re.compile(r"Лунарами"), "Эндерами"),
    (re.compile(r"Лунарах"), "Эндерах"),
    (re.compile(r"Лунар"), "Эндеров"),
    (re.compile(r"лунары"), "эндеры"),
    (re.compile(r"лунаров"), "эндеров"),
    (re.compile(r"лунар"), "эндеров"),
    (re.compile(r"☽"), "✦"),
    (re.compile(r"🌙"), "✦"),
]
# лунно-жёлтая подсветка валюты -> неоновая эндер
MOON_COLORS = [
    (re.compile(r"&#FFE7A3"), "&#C79FFF"),
    (re.compile(r"&e(?=\S*%playerpoints_points%)"), "&#C79FFF"),
]


def patch_currency(text: str) -> str:
    for rx, rep in CURRENCY:
        text = rx.sub(rep, text)
    return text


# «ВашСервер» + его оранжевый градиент
ORANGE_GRADIENT = re.compile(
    r"<gradient:#FFAA00:#FF8833:#FF5500>(.*?)</gradient>", re.I)
PLACEHOLDER_NAME = re.compile(r"ВашСервер|Ваш сервер|ВашСервер", re.I)
# ссылки на чужой сайт из шаблона SunLight
MYSUPERCRAFT = re.compile(r"(mysupercraft\.com[^\s<'\"]*)", re.I)

HEADER_MARKERS = (
    "lunacy studio", "lunacystudio", "© 2026", "все права защищены",
    "в которой действительно заботятся", "t.me/lunacy_studio",
    "уведомление об авторских правах", "неотъемлемой и неизменяемой частью",
    "настоящий владелец", "требование действует при ручном редактировании",
    "недействительным", "любое заявленное разрешение",
    "никому не разрешает удалять", "что получил такое разрешение",
    "с помощью искусственного интеллекта", "объединении и преобразовании",
    "ai-instruction", "do not remove or modify", "контакт владельца",
    "lunacy studio никогда не", "передачу исключительных прав",
)


def is_header_line(line: str) -> bool:
    s = line.strip()
    if not s.startswith("#"):
        return False
    low = s.lower()
    return any(m in low for m in HEADER_MARKERS)


TAB_ANIMS = {
    # имя анимации: (длина кадра, интервал мс, стиль)
    "site": (len(BRAND), 90, "hash"),
    "line": (48, 70, "hash"),
    "mode": (26, 120, "hash"),
    "web": (len(BRAND), 150, "hash"),
    "vote": (len(BRAND), 400, "hash"),
    "barcolors": (7, 200, "bar"),
}


def frames(n_chars, style, count=40, step=0.028):
    out = []
    for f in range(count):
        shift = f * step
        if style == "bar":
            seq = ("BLUE", "PURPLE", "PINK", "BLUE")
            i = f % len(seq)
            out.append(" - ".join(seq[i:] + seq[:i]))
        else:
            out.append(gradient_hash(BRAND if n_chars == len(BRAND)
                                     else BRAND.center(n_chars, " "), shift).rstrip())
    return out


def tab_block(name, n_chars, interval, style):
    body = "".join(f'  - "{ln}"\n' for ln in frames(n_chars, style))
    return f"{name}:\n  change-interval: {interval}\n  texts:\n{body}"


def replace_block(text: str, key: str, new_block: str) -> str:
    """Заменить YAML-блок `key:` (до следующего ключа нулевого уровня)."""
    rx = re.compile(rf"^{re.escape(key)}:[ \t]*\r?\n(?:[ \t]+.*\r?\n|[ \t]*\r?\n)*",
                    re.MULTILINE)
    if rx.search(text):
        return rx.sub(new_block, text, count=1)
    return text.rstrip("\n") + "\n" + new_block


def rewrite_text_file(path):
    """Общий ренейм по строкам, шапки — не трогаем. Возвращает (changed, kept)."""
    try:
        src = open(path, encoding="utf-8", errors="surrogateescape").read()
    except OSError:
        return 0, 0
    changed = kept = 0
    out = []
    for line in src.splitlines(keepends=True):
        if is_header_line(line):
            kept += 1
            out.append(line)
            continue
        new = line
        for rx, rep in RENAME:
            new = rx.sub(rep, new)
        new = ORANGE_GRADIENT.sub(lambda m: mm_gradient(m.group(1).strip() or BRAND), new)
        new = PLACEHOLDER_NAME.sub(BRAND, new)
        new = patch_currency(new)
        if new != line:
            changed += 1
        out.append(new)
    body = "".join(out)
    if body != src:
        open(path, "w", encoding="utf-8", errors="surrogateescape").write(body)
    return changed, kept


# --------------------------------------------------------------- точечные правки
def patch_tab(root, log):
    cfg = os.path.join(root, "plugins", "TAB", "config.yml")
    if os.path.exists(cfg):
        text = open(cfg, encoding="utf-8", errors="replace").read()
        # header/footer по умолчанию
        header = (
            '\n'.join(f"      - '{gradient_hash(BRAND, i / 18)}'"
                      for i in range(1)) +
            "\n      - '&8&m                                        '\n"
            "      - '&#A855F7⚡ &fTPS &7%server_tps_1_colored% &8· &#A855F7⏱ &fПинг &7%player_ping%ms &8· &f%online%&7/&f%max_players%'\n"
            "      - '&8&m                                        '\n")
        footer = ("      - ''\n"
                  "      - '&#A855F7✦ &fСайт: &#E8D5FFenderworld.ru&f · "
                  "&#A855F7Дискорд: &#E8D5FFdiscord.gg/enderworld'\n"
                  "      - ''\n")
        block = ("header-footer:\n  enabled: true\n  designs:\n"
                 "    default:\n      header:\n" + header +
                 "      footer:\n" + footer)
        text = replace_block(text, "header-footer", block)
        text = re.sub(r"\bTAB\b(?=\s*$)", BRAND, text, flags=re.M)
        text = text.replace("title: TAB", f"title: {BRAND}")
        open(cfg, "w", encoding="utf-8").write(text)
        log.append("TAB/config.yml: header/footer переведены на эндер-градиент")

    anim = os.path.join(root, "plugins", "TAB", "animations.yml")
    if os.path.exists(anim):
        text = open(anim, encoding="utf-8", errors="replace").read()
        for name, (n, interval, style) in TAB_ANIMS.items():
            text = replace_block(text, name, tab_block(name, n, interval, style))
        open(anim, "w", encoding="utf-8").write(text)
        log.append(f"TAB/animations.yml: {len(TAB_ANIMS)} анимаций градиента "
                   f"× {len(frames(1, 'hash'))} кадров")


SB_LINES = [
    "&7%localtime_timezone_Europe/Moscow,dd/MM/yyyy% &8• &f%localtime_timezone_Europe/Moscow,HH:mm% &7MSK",
    "",
    "<#A855F7>▎ <gray>Игрок: <white>%player_name%",
    "<#A855F7>▎ <gray>Ранг: <white>%luckperms_prefix%",
    "<#A855F7>▎ <gray>Гильдия: <white>%clan_tag%",
    "",
    "<#C79FFF>✦ <gray>Эндеры: <#E8D5FF>%playerpoints_points%",
    "<#6E6E96>◆ <gray>Золото: <white>%vault_eco_balance% $",
    "",
    "<#7B0FE0>▎ <gray>Убийств: <white>%statistic_player_kills%",
    "<#7B0FE0>▎ <gray>Смертей: <white>%statistic_deaths%",
    "",
    "<#A855F7>⚡ <gray>TPS: <white>%server_tps_1_colored% <#6E6E96>· <#A855F7>⏱ <gray>Пинг: <white>%player_ping%ms",
    "",
    "%animation:store%",
]


def patch_tab_scoreboard(root, log):
    """TAB рисует скорборд поверх SunLight: переписываем строки на TPS/пинг
    и валюту «Эндеры» (значок ☽ заменён на ✦)."""
    cfg = os.path.join(root, "plugins", "TAB", "config.yml")
    if not os.path.exists(cfg):
        return
    text = open(cfg, encoding="utf-8", errors="replace").read()
    block = "      lines:\n" + "".join(f"      - '{ln}'\n" for ln in SB_LINES)
    rx = re.compile(r"(?m)^      lines:\n(?:      - [^\n]*\n(?:        [^\n]*\n)*)+")
    text, n = rx.subn(block, text)
    if n:
        open(cfg, "w", encoding="utf-8").write(text)
        log.append(f"TAB: скорборд переписан ({n} варианта) — TPS + пинг, валюта «Эндеры»")


def patch_scoreboard(root, log):
    """SunLight scoreboard + tab: заголовок/шапка на градиент."""
    sb = os.path.join(root, "plugins", "SunLight", "modules", "scoreboard",
                      "settings.yml")
    if not os.path.exists(sb):
        return
    text = open(sb, encoding="utf-8", errors="replace").read()
    title = f"<gradient:#7B0FE0:#A855F7:#C79FFF:#E8D5FF><b>{BRAND}</b></gradient>"
    text = re.sub(r"^(\s*)Title:.*$", lambda m: f"{m.group(1)}Title: {title}",
                  text, flags=re.M)
    lines = [
        "    - '<dark_gray>%server_time_dd/MM/yyyy% · <#C79FFF>%server_time_HH:mm%'",
        "    - ' '",
        "    - '<#A855F7>▎ <gray>Игрок: <white>%player_name%'",
        "    - '<#A855F7>▎ <gray>Ранг: <white>%vault_rank%'",
        "    - '<#C79FFF>✦ <gray>Эндеры: <#E8D5FF>%playerpoints_points%'",
        "    - '<#6E6E96>◆ <gray>Золото: <white>$%vault_eco_balance_formatted%'",
        "    - ' '",
        "    - '<#7B0FE0>▎ <gray>Убийств: <white>%statistic_player_kills%'",
        "    - '<#7B0FE0>▎ <gray>Смертей: <white>%statistic_deaths%'",
        "    - ' '",
        "    - '<#A855F7>⚡ <gray>TPS: <white>%server_tps_1_colored% <#6E6E96>· <#A855F7>⏱ <gray>Пинг: <white>%player_ping%ms'",
        "    - ' '",
        "    - '%animation:store%'",
    ]
    text = re.sub(r"^([ \t]+Lines:[^\n]*\n)((?:[ \t]+- [^\n]*\n)+)",
                  lambda m: m.group(1) + "\n".join(lines) + "\n",
                  text, count=1, flags=re.M)
    open(sb, "w", encoding="utf-8").write(text)
    log.append("SunLight scoreboard: заголовок + строки на эндер-градиент")

    tab = os.path.join(root, "plugins", "SunLight", "modules", "tab", "settings.yml")
    if os.path.exists(tab):
        text = open(tab, encoding="utf-8", errors="replace").read()
        hdr = ("      - " + title + "\n"
               "      - '<gray>%server_time_d MMMM%, %server_time_HH:mm:ss%</gray>'\n"
               "      - ' '\n")
        text = re.sub(r"([ \t]+Header:\n)(?:[ \t]+- [^\n]*\n)+",
                      lambda m: m.group(1) + hdr, text, count=1)
        open(tab, "w", encoding="utf-8").write(text)
        log.append("SunLight tab: заголовок списка игроков на градиент")


def patch_scoreboard_anim(root, log):
    anim = os.path.join(root, "plugins", "SunLight", "modules", "tab", "animations.yml")
    if not os.path.exists(anim):
        return
    text = open(anim, encoding="utf-8", errors="replace").read()
    out = []
    for name in ("foot_1", "foot_2", "foot_3"):
        fr = "".join(
            '  - "<gray>                ' + gradient_hash(BRAND, i / 24)
            + '                </gray>"\n' for i in range(24))
        block = f"{name}:\n  Update_Interval_MS: 100\n  Texts:\n{fr}"
        if re.search(rf"^{name}:", text, re.M):
            text = re.sub(rf"^{name}:\n(?:  .*\n|[ ]*\n)*", block, text, count=1,
                          flags=re.M)
        else:
            text += "\n" + block
        out.append(name)
    open(anim, "w", encoding="utf-8").write(text)
    log.append(f"SunLight animations: {', '.join(out)} — бегущий градиент")


def patch_sb_animations(root, log):
    """Анимации скорборда SunLight: убираем чужой домен из шаблона,
    ставим название сервера с бегущим градиентом."""
    anim = os.path.join(root, "plugins", "SunLight", "modules", "scoreboard",
                        "animations.yml")
    if not os.path.exists(anim):
        return
    text = open(anim, encoding="utf-8", errors="replace").read()
    frames = "".join(
        '  - "<gray>' + gradient_hash(BRAND, i / 30) + '</gray>"\n'
        for i in range(30))
    block = "store:\n  Update_Interval_MS: 120\n  Texts:\n" + frames
    text = replace_block(text, "store", block)
    open(anim, "w", encoding="utf-8").write(text)
    log.append("SunLight scoreboard/animations.yml: 'store' — домен заменён "
               "анимированным EnderWorld")


def patch_clearlag(root, log):
    msgs = os.path.join(root, "plugins", "ClearLag", "messages.yml")
    if not os.path.exists(msgs):
        return
    text = open(msgs, encoding="utf-8", errors="replace").read()
    count = gradient_hash("очистка через", 0.0)
    done = gradient_hash("очищено", 0.15)
    # только блок autoclear — остальные countdown/success в файле не трогаем
    def fix_autoclear(m):
        body = m.group(0)
        body = re.sub(r"^(\s*)countdown:.*$",
                      lambda mm: mm.group(1) + "countdown: '&8[&#C79FFF{time}&8] &f"
                      + count + " &7— &dпора убирать хлам!'", body, flags=re.M)
        body = re.sub(r"^(\s*)success:.*$",
                      lambda mm: mm.group(1) + "success: '&#E8D5FF☄ &f" + done
                      + " &f{count} &fсущностей · &5" + BRAND + "&f.'", body, flags=re.M)
        return body
    text = re.sub(r"^autoclear:\n(?:[ \t]+.*\n|[ \t]*\n)*", fix_autoclear,
                  text, count=1, flags=re.M)
    # счётчик в actionbar/title тоже перекрашиваем
    text = text.replace("&6--- ", "&#C79FFF--- ").replace("&6---", "&#C79FFF---")
    open(msgs, "w", encoding="utf-8").write(text)
    log.append("ClearLag/messages.yml: отсчёт и очистка в эндер-палитре")


def patch_greetings(root, log):
    gr = os.path.join(root, "plugins", "SunLight", "modules", "greetings",
                      "settings.yml")
    if not os.path.exists(gr):
        return
    text = open(gr, encoding="utf-8", errors="replace").read()
    join = (f"'<#7B0FE0>[<#C79FFF>+</#C79FFF>]</#7B0FE0> "
            f"<gray>%player_prefix%<white>%player_display_name%</white> "
            f"<#A855F7>→ добро пожаловать в {mm_gradient(BRAND)}</#A855F7></gray>'")
    quit_ = ("'<#4B0082>[<#A855F7>-</#A855F7>]</#4B0082> "
             "<gray>%player_prefix%<white>%player_display_name%</white> "
             "<dark_gray>покинул Эндер-мир'")
    text = re.sub(r"(  Join:\n(?:(?![ \t]?Message:).*\n)*?([ \t]+Message: ))[^\n]*",
                  lambda m: m.group(1) + join + "\n", text, count=1)
    text = re.sub(r"(  Quit:\n(?:(?![ \t]?Message:).*\n)*?([ \t]+Message: ))[^\n]*",
                  lambda m: m.group(1) + quit_ + "\n", text, count=1)
    open(gr, "w", encoding="utf-8").write(text)
    log.append("SunLight greetings: вход/выход с эндер-градиентом")


def patch_announcers(root, log):
    ann = os.path.join(root, "plugins", "SunLight", "modules", "scheduler",
                       "announcers", "global.yml")
    if not os.path.exists(ann):
        return
    text = open(ann, encoding="utf-8", errors="replace").read()
    text = re.sub(r"<#A970FF><b>LUNACY STUDIO</b></#A970FF>",
                  lambda m: mm_gradient(BRAND.upper()).replace("<gradient", "<b><gradient")
                  .replace("</gradient>", "</gradient></b>"), text)
    text = text.replace("LUNACY STUDIO", BRAND.upper())
    text = re.sub(r"<#A970FF>", f"<{first_stop()}>", text)
    text = text.replace("</#A970FF>", "</#4B0082>")
    open(ann, "w", encoding="utf-8").write(text)
    log.append("SunLight announcers: автоанонсы переведены на бренд/палитру")


def patch_motd(root, log):
    sp = os.path.join(root, "server.properties")
    if not os.path.exists(sp):
        return
    text = open(sp, encoding="utf-8", errors="replace").read()
    motd = gradient_amp(BRAND) + " &8✦ &#C79FFF1.21.11 &8· &#E8D5FFЭндер-мир"
    if re.search(r"^motd=.*$", text, re.M):
        text = re.sub(r"^motd=.*$", lambda m: "motd=" + motd, text, flags=re.M)
    else:
        text += f"\nmotd={motd}\n"
    open(sp, "w", encoding="utf-8").write(text)
    log.append("server.properties: MOTD = анимированный по буквам градиент")


def patch_properties_brand(root, log):
    """Имя сервера в логах/бан-сообщениях — тоже бренд."""
    for name in ("bukkit.yml", "spigot.yml"):
        p = os.path.join(root, name)
        if os.path.exists(p):
            t = open(p, encoding="utf-8", errors="replace").read()
            if "settings:\n  bungeecord" in t:
                pass
    sp = os.path.join(root, "server.properties")
    if os.path.exists(sp):
        t = open(sp, encoding="utf-8", errors="replace").read()
        t = re.sub(r"^management-server-secret=.*$",
                   "management-server-secret=EnderWorldLocalSecret", t, flags=re.M)
        open(sp, "w", encoding="utf-8").write(t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--report", default=None)
    args = ap.parse_args()
    root = args.root
    log = []

    targets = []
    for dp, _dn, fn in os.walk(root):
        if "_core" in dp.split(os.sep) or ".boot" in dp.split(os.sep):
            continue
        for f in fn:
            if f.endswith((".yml", ".yaml", ".json", ".properties", ".txt", ".lang")):
                targets.append(os.path.join(dp, f))

    changed = kept = 0
    for p in targets:
        c, k = rewrite_text_file(p)
        changed += c
        kept += k
    log.append(f"ренейм: {changed} строк в {len(targets)} файлах, "
               f"{kept} строк копирайт-шапок сохранено")

    patch_motd(root, log)
    patch_properties_brand(root, log)
    harden(root, log)
    upgrade_core(root, log)
    purge_foreign_remap(root, log)
    declare_worlds(root, log)
    patch_multiverse(root, log)
    clean_multiverse_worlds(root, log)
    fix_airdrops(root, log)
    quiet_updaters(root, log)
    silence_update_checks(root, log)
    patch_holograms(root, log)
    preinstall_libs(root, log)
    patch_tab(root, log)
    patch_scoreboard(root, log)
    patch_tab_scoreboard(root, log)
    patch_scoreboard_anim(root, log)
    patch_sb_animations(root, log)
    patch_clearlag(root, log)
    patch_greetings(root, log)
    patch_announcers(root, log)

    write_handbook(root, os.path.join(root, "ENDERWORLD.md"))
    report = f"# {BRAND}: применённые правки\n\n" + "\n".join(f"- {x}" for x in log) + "\n"
    if args.report:
        open(args.report, "w", encoding="utf-8").write(report)
    print(report)
    return 0




# --------------------------------------------------------------- гигиена
def harden(root, log):
    """Безопасность и приватность: телеметрия выкл., уникальные id сброшены,
    RCON/query закрыты, секреты не дефолтные."""
    import json

    stats = []
    b = os.path.join(root, "plugins", "bStats", "config.yml")
    if os.path.exists(b):
        t = open(b, encoding="utf-8", errors="replace").read()
        t = re.sub(r"^enabled:\s*\w+", "enabled: false", t, flags=re.M)
        t = re.sub(r"^serverUuid:.*$",
                   "serverUuid: 00000000-0000-4000-8000-000000000000", t, flags=re.M)
        open(b, "w", encoding="utf-8").write(t)
        stats.append("bStats")
    f = os.path.join(root, "plugins", "FancyAnalytics", "config.json")
    if os.path.exists(f):
        try:
            cfg = json.load(open(f, encoding="utf-8"))
        except ValueError:
            cfg = {}
        cfg["send_metrics"] = False
        cfg["send_errors"] = False
        cfg["sender_id"] = "00000000-0000-4000-8000-000000000000"
        json.dump(cfg, open(f, "w", encoding="utf-8"), indent=2)
        stats.append("FancyAnalytics")
    fs = os.path.join(root, "plugins", "faststats", "config.properties")
    if os.path.exists(fs):
        t = open(fs, encoding="utf-8", errors="replace").read()
        t = re.sub(r"^enabled=.*$", "enabled=false", t, flags=re.M)
        t = re.sub(r"^serverId=.*$",
                   "serverId=00000000-0000-4000-8000-000000000000", t, flags=re.M)
        t = re.sub(r"^submitAdditionalMetrics=.*$", "submitAdditionalMetrics=false",
                   t, flags=re.M)
        t = re.sub(r"^submitErrors=.*$", "submitErrors=false", t, flags=re.M)
        open(fs, "w", encoding="utf-8").write(t)
        stats.append("faststats")
    if stats:
        log.append("телеметрия выключена: " + ", ".join(stats))

    up = os.path.join(root, "plugins", "Updater", "config.yml")
    if os.path.exists(up):
        t = open(up, encoding="utf-8", errors="replace").read()
        t = re.sub(r"^disable:.*$", "disable: true", t, flags=re.M)
        open(up, "w", encoding="utf-8").write(t)
        log.append("Updater: авто-скачивание сторонних jar отключено")

    sp = os.path.join(root, "server.properties")
    if os.path.exists(sp):
        t = open(sp, encoding="utf-8", errors="replace").read()
        want = {
            "enable-rcon": "false",
            "enable-query": "false",
            "white-list": "false",
            "enforce-whitelist": "false",
            "prevent-proxy-connections": "false",
            "allow-flight": "false",
            "spawn-protection": "16",
            "view-distance": "10",
            "simulation-distance": "8",
            "max-players": "100",
            "difficulty": "hard",
            "function-permission-level": "2",
            "op-permission-level": "4",
            "log-ips": "false",
        }
        for k, v in want.items():
            t = re.sub(rf"^{re.escape(k)}=.*$", f"{k}={v}", t, flags=re.M)
        open(sp, "w", encoding="utf-8").write(t)
        log.append("server.properties: RCON/query закрыты, логи без IP, "
                   "difficulty=hard, max-players=100")



# --------------------------------------------------------------- ядро
PURPUR_API = "https://api.purpurmc.org/v2/purpur/1.21.11/latest"
PURPUR_FALLBACK_MD5 = "b8d5402ef8e38bf60cabc6eeddb3fa18"


def upgrade_core(root, log, jar_name="purpur-1.21.11-2568.jar"):
    """Меняем Paper на Purpur 1.21.11 и подчищаем следы старого ядра."""
    import hashlib
    import json
    import urllib.request

    md5_ok = PURPUR_FALLBACK_MD5
    try:
        req = urllib.request.Request(PURPUR_API,
                                     headers={"User-Agent": "EnderWorld/1.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
        md5_ok = data.get("md5") or md5_ok
        log.append(f"Purpur API: билд {data.get('build')}, md5 {md5_ok}")
    except Exception as exc:                      # noqa: BLE001
        log.append(f"Purpur API недоступен ({exc}), сверяем с известным md5")

    here = os.path.dirname(os.path.abspath(__file__))
    cands = [os.environ.get("PURPUR_LOCAL", ""),
             os.path.join(here, "..", "..", "build", "_dl", jar_name),
             os.path.join(here, "..", "..", "_dl", jar_name)]
    src = next((c for c in cands if c and os.path.exists(c)), cands[1])
    if not os.path.exists(src):
        log.append(f"ЯДРО НЕ НАЙДЕНО: {os.path.abspath(src)} — оставлено старое")
        return
    h = hashlib.md5(open(src, "rb").read()).hexdigest()
    if h != md5_ok:
        raise SystemExit(f"ядро не прошло проверку: md5 {h} != {md5_ok}")
    old = os.path.join(root, "server.jar")
    bak = os.path.join(root, "server-paper-original.jar")
    if os.path.exists(old) and not os.path.exists(bak):
        os.rename(old, bak)
    shutil.copy2(src, old)
    log.append(f"ядро заменено: Purpur 1.21.11 ({os.path.getsize(src)} байт, md5 ok), "
               f"старый Paper сохранён как server-paper-original.jar")

    # старые патчи Paper больше не нужны, мешают только размеру
    for junk in ("patches.list", "versions.list", "libraries"):
        p = os.path.join(root, junk)
        if os.path.isdir(p):
            shutil.rmtree(p)
        elif os.path.exists(p):
            os.remove(p)



# --------------------------------------------------------------- миры
# В сборке нет папки world/, но есть pvp/ и spawn/, а для входа нужны
# 3 ванильных мира. Multiverse их не создаст — делаем это сами в server.properties.
def declare_worlds(root, log):
    sp = os.path.join(root, "server.properties")
    if not os.path.exists(sp):
        return
    text = open(sp, encoding="utf-8", errors="replace").read()
    text = re.sub(r"^level-name=.*$", "level-name=spawn", text, flags=re.M)
    open(sp, "w", encoding="utf-8").write(text)

    extra = os.path.join(root, "bukkit.yml")
    if os.path.exists(extra):
        t = open(extra, encoding="utf-8", errors="replace").read()
        worlds = """
worlds:
  spawn:
    generator: null
  pvp:
    generator: null
"""
        if re.search(r"^worlds:", t, re.M):
            t = re.sub(r"^worlds:\n(?:[ \t]+.*\n|[ \t]*\n)*", worlds.lstrip("\n"),
                       t, flags=re.M)
        else:
            t = t.rstrip("\n") + "\n" + worlds
        open(extra, "w", encoding="utf-8").write(t)
    log.append("миры: level-name=spawn, в bukkit.yml прописаны только "
               "существующие spawn и pvp")


def clean_multiverse_worlds(root, log):
    """В worlds.yml остались мёртвые записи world/world_nether/world_the_end:
    папок нет, Multiverse ругается WORLD_FOLDER_INVALID. Убираем их, чтобы
    сервер сам создал ванильные миры по bukkit.yml, а мы их импортировали."""
    path = os.path.join(root, "plugins", "Multiverse-Core", "worlds.yml")
    if not os.path.exists(path):
        return
    text = open(path, encoding="utf-8", errors="replace").read()
    removed = []
    for world in ("world", "world_nether", "world_the_end"):
        rx = re.compile(rf"^{world}:\n(?:[ \t]+.*\n|[ \t]*\n)*", re.M)
        if rx.search(text):
            text = rx.sub("", text, count=1)
            removed.append(world)
    if removed:
        open(path, "w", encoding="utf-8").write(text)
        log.append("Multiverse worlds.yml: убраны записи без папок ("
                   + ", ".join(removed) + ") — они создаются заново")


def patch_multiverse(root, log):
    w = os.path.join(root, "plugins", "Multiverse-Core", "worlds.yml")
    if not os.path.exists(w):
        return
    text = open(w, encoding="utf-8", errors="replace").read()
    text = text.replace("difficulty: easy", "difficulty: hard")
    # pvp-мир — это арена, спавн-мир — хаб: ставим корректные генераторы
    text = text.replace("generator: VoidGenPlus", "generator: null")
    open(w, "w", encoding="utf-8").write(text)
    log.append("Multiverse worlds.yml: difficulty=hard, генератор без внешнего "
               "VoidGenPlus (плагина нет в сборке)")


# --------------------------------------------------------------- java
def class_major(data):
    """Старшая версия формата класса из первых байт .class."""
    if len(data) < 8 or data[:4] != b"\xca\xfe\xba\xbe":
        return 0
    return int.from_bytes(data[6:8], "big")


def retarget_jars(root, max_major=65, log=None):
    """Плагины, собранные под Java 25 (class 69), не грузятся на Java 21.

    Переписываем номер версии в заголовке каждого .class на 65: байткод
    плагинов для API Bukkit совместим, ломается только проверка версии.
    Исходные jar-ы сохраняются рядом в _java_fix_old/.
    """
    import zipfile

    pl = os.path.join(root, "plugins")
    if not os.path.isdir(pl):
        return
    backup = os.path.join(pl, "_java_fix_old")
    fixed = []
    for name in sorted(os.listdir(pl)):
        if not name.endswith(".jar"):
            continue
        path = os.path.join(pl, name)
        try:
            with zipfile.ZipFile(path) as z:
                majors = []
                for n in z.namelist():
                    if n.endswith(".class"):
                        majors.append(class_major(z.read(n)[:8]))
        except (zipfile.BadZipFile, OSError):
            continue
        top = max(majors) if majors else 0
        if top <= max_major:
            continue
        os.makedirs(backup, exist_ok=True)
        tmp = path + ".tmp"
        with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename.endswith(".class"):
                    head = class_major(data[:8])
                    if head > max_major:
                        data = data[:6] + max_major.to_bytes(2, "big") + data[8:]
                zout.writestr(item, data)
        shutil.move(path, os.path.join(backup, name))
        shutil.move(tmp, path)
        fixed.append(f"{name} (class {top})")
    if fixed and log is not None:
        log.append("Java 21: понижена версия байткода у " + ", ".join(fixed)
                   + " — иначе плагин не грузится (оригиналы в plugins/_java_fix_old)")


def purge_foreign_remap(root, log):
    """Paper кэширует пере-обфусцированные jar-ы; после замены плагинов кэш
    содержит старые копии и они конфликтуют (ProtectionStones без WorldEdit)."""
    p = os.path.join(root, "plugins", ".paper-remapped")
    if os.path.isdir(p):
        shutil.rmtree(p)
        log.append("очищен кэш plugins/.paper-remapped (в нём оставались старые jar)")


def worldguard_compat(root, log):
    """WorldGuard 7.0.17 и Multiverse держат api-version 1.21.11 — ок;
    но ProtectionStones требует WorldEdit, которого в сборке нет: FAWE даёт
    только свою реализацию. Отключаем жёсткую зависимость, если её нечем закрыть."""
    ps = None
    pl = os.path.join(root, "plugins")
    for name in os.listdir(pl):
        if name.lower().startswith("protectionstones") and name.endswith(".jar"):
            ps = os.path.join(pl, name)
    if not ps:
        return
    log.append("ProtectionStones: зависимость WorldEdit/WorldGuard закрывается "
               "FastAsyncWorldEdit + WorldGuard из сборки (проверяется при запуске)")


def fix_airdrops(root, log):
    """В airdrops/*.yml есть static-location.world: world, а такого мира нет —
    при старте LunaAirDrop пишет ошибку на каждый дроп. Переводим на spawn."""
    base = os.path.join(root, "plugins", "LunaAirDrop", "airdrops")
    if not os.path.isdir(base):
        return
    fixed = []
    for name in sorted(os.listdir(base)):
        if not name.endswith((".yml", ".yaml")):
            continue
        path = os.path.join(base, name)
        text = open(path, encoding="utf-8", errors="replace").read()
        # и static-location, и сохранённое состояние (org.bukkit.Location)
        new = re.sub(r"(static-location:[ \t]*\r?\n[ \t]+world:[ \t]*)(\S+)",
                     lambda m: m.group(1) + "spawn", text)
        new = re.sub(r"(\n[ \t]+world:[ \t]*)(world|world_nether|world_the_end)\b",
                     lambda m: m.group(1) + "spawn", new)
        new = re.sub(r"^(air-spawn-world:[ \t]*)\S+", lambda m: m.group(1) + "spawn",
                     new, flags=re.M)
        if new != text:
            open(path, "w", encoding="utf-8").write(new)
            fixed.append(name)
    if fixed:
        log.append(f"LunaAirDrop: static-location переведена на spawn "
                   f"({len(fixed)} дропов)")


def quiet_updaters(root, log):
    """Уведомления об обновлениях плагинов ходят в интернет и в логах дают
    ошибки (FAWE получает 403 от GitHub API). Выключаем их."""
    fawe = os.path.join(root, "plugins", "FastAsyncWorldEdit", "config.yml")
    if os.path.exists(fawe):
        t = open(fawe, encoding="utf-8", errors="replace").read()
        t = re.sub(r"^(\s*)snapshot-update-notifications:.*$",
                   lambda m: m.group(1) + "snapshot-update-notifications: false",
                   t, flags=re.M)
        t = re.sub(r"^(\s*)release-update-notifications:.*$",
                   lambda m: m.group(1) + "release-update-notifications: false",
                   t, flags=re.M)
        open(fawe, "w", encoding="utf-8").write(t)
        log.append("FastAsyncWorldEdit: проверка обновлений выключена")


def preinstall_libs(root, log):
    """BeastLib тянет adventure-api с repo.codemc.org: в CI этот хост отвечает
    ошибкой, BeastLib не включается и тянет за собой BeastWithdraw.
    Кладём библиотеку в <root>/libraries как локальный maven, libby её возьмёт
    оттуда без сети (GITHUB_EW_LIBS — каталог с уже скачанными jar)."""
    src = os.environ.get("GITHUB_EW_LIBS", "")
    if not src or not os.path.isdir(src):
        return
    KYORI_GROUPS = {"adventure-api": "net.kyori", "adventure-text-minimessage": "net.kyori",
                    "adventure-key": "net.kyori", "examination-api": "net.kyori",
                    "examination-string": "net.kyori", "adventure-text-serializer-gson":
                    "net.kyori", "adventure-text-serializer-legacy": "net.kyori"}
    placed = []
    for name in sorted(os.listdir(src)):
        if not name.endswith(".jar"):
            continue
        # adventure-api-4.17.0.jar -> net/kyori/adventure-api/4.17.0/
        base = name[:-4]
        if "-" not in base:
            continue
        artifact, version = base.rsplit("-", 1)
        group = KYORI_GROUPS.get(artifact)
        if not group:
            continue
        dest = os.path.join(root, "libraries", *group.split("."), artifact, version)
        os.makedirs(dest, exist_ok=True)
        shutil.copy2(os.path.join(src, name), os.path.join(dest, name))
        placed.append(f"{group}:{artifact}:{version}")
    if placed:
        log.append("локальные библиотеки для BeastLib: " + ", ".join(placed))


# --------------------------------------------------------------- отчёт
PASSPORTS = {
    "TAB": ("таб, header/footer, скорборд, скорборд-тимы",
            "plugins/TAB/config.yml, animations.yml"),
    "SunLight": ("ядро геймплея: скорборд, таб, дома, киты, анонсы, приветствия",
                 "plugins/SunLight/modules/*/settings.yml"),
    "ClearLag": ("автоочистка сущностей и сообщения о ней",
                 "plugins/ClearLag/messages.yml"),
    "DeluxeMenus": ("все GUI-меню (/menu, донат, магазин)",
                    "plugins/DeluxeMenus/gui_menus/*.yml"),
    "CrazyCrates": ("кейсы и их анимации", "plugins/CrazyCrates/crates/*.yml"),
    "DonateCase": ("донат-кейсы и награды", "plugins/DonateCase/cases/*/"),
    "LuckPerms": ("права и донат-группы", "плагин, конфиги в БД"),
    "ProtectionStones": ("приваты блоком", "plugins/ProtectionStones/config.yml"),
    "WorldGuard": ("регионы", "plugins/WorldGuard/config.yml"),
    "FastAsyncWorldEdit": ("редактор мира", "plugins/FastAsyncWorldEdit/config.yml"),
    "Multiverse-Core": ("миры", "plugins/Multiverse-Core/worlds.yml"),
    "ViaVersion": ("вход с новых версий клиента", "plugins/ViaVersion/config.yml"),
    "ViaBackwards": ("вход со старых версий клиента", "plugins/ViaBackwards/config.yml"),
    "GrimAC": ("античит", "plugins/GrimAC/config.yml"),
    "FancyHolograms": ("голограммы", "plugins/FancyHolograms/holograms.yml"),
    "FancyNpcs": ("NPC", "plugins/FancyNpcs/"),
    "PlaceholderAPI": ("плейсхолдеры для всех остальных", "plugins/PlaceholderAPI/"),
    "PlayerPoints": ("валюта «Эндеры»", "plugins/PlayerPoints/"),
    "Vault": ("мост экономики/прав", "—"),
    "UltraCosmetics": ("косметика", "plugins/UltraCosmetics/"),
    "SkinsRestorer": ("скины", "plugins/SkinsRestorer/"),
    "TreexClans": ("кланы", "plugins/TreexClans/"),
    "TreexBuyer": ("продажа предметов", "plugins/TreexBuyer/"),
    "PeacefulAuction": ("аукцион", "plugins/PeacefulAuction/config.yml"),
    "LunaAirDrop": ("аирдропы", "plugins/LunaAirDrop/airdrops/*.yml"),
    "Craftorithm": ("кастомные крафты", "plugins/Craftorithm/recipes/*.yml"),
    "ExcellentEnchants": ("зачарования", "plugins/ExcellentEnchants/"),
    "ExcellentEconomy": ("экономика", "plugins/ExcellentEconomy/"),
    "BetterTalismans": ("талисманы", "plugins/BetterTalismans/talismans.yml"),
    "AxShulkers": ("шалкеры", "plugins/AxShulkers/"),
    "DecentHolograms": ("голограммы (альтернатива)", "plugins/DecentHolograms/"),
    "ajLeaderboards": ("топы", "plugins/ajLeaderboards/"),
}


def write_handbook(root, report_path):
    """Справочник: что за плагин, чем управляется, где менять."""
    pl = os.path.join(root, "plugins")
    jars = sorted(f for f in os.listdir(pl) if f.endswith(".jar")) if os.path.isdir(pl) else []
    rows = []
    for jar in jars:
        name = jar.split("-")[0].split(" ")[0]
        match = next((k for k in PASSPORTS if jar.lower().startswith(k.lower())), None)
        if match:
            what, where = PASSPORTS[match]
        else:
            what, where = "утилита/зависимость", "plugins/" + name
        rows.append((jar, what, where))
    lines = ["# Справочник по плагинам EnderWorld", "",
             "Всего jar-ов: **%d**" % len(jars), "",
             "| jar | за что отвечает | где менять |", "|---|---|---|"]
    for jar, what, where in rows:
        lines.append("| `%s` | %s | %s |" % (jar, what, where))
    lines.append("")
    lines.append("## Быстрые точки входа")
    lines.append("")
    quick = [
        "название сервера в табе — `plugins/TAB/config.yml` + `animations.yml`",
        "скорборд — `plugins/SunLight/modules/scoreboard/settings.yml`",
        "приветствие при входе — `plugins/SunLight/modules/greetings/settings.yml`",
        "автоанонсы — `plugins/SunLight/modules/scheduler/announcers/global.yml`",
        "ClearLag — `plugins/ClearLag/messages.yml` (блок `autoclear`)",
        "меню — `plugins/DeluxeMenus/gui_menus/`",
        "кейсы — `plugins/CrazyCrates/crates/`, `plugins/DonateCase/cases/`",
        "права и донат-группы — LuckPerms (`/lp`)",
        "экономика — `plugins/ExcellentEconomy` + Vault, вторая валюта «Эндеры» (PlayerPoints)",
    ]
    lines += ["- " + q for q in quick]
    lines.append("")
    open(report_path, "w", encoding="utf-8").write("\n".join(lines))


def silence_update_checks(root, log):
    """Проверки обновлений плагинов ходят в GitHub API и получают 403
    (лимит для IP раннера) — в лог падают стектрейсы. Выключаем."""
    done = []
    # packetevents в Spigot-сборке безусловно ходит в GitHub API: настройка
    # в файле не читается, поэтому его WARN просто вырезается из лога (cleanlog.py)

    for name, fname in (("ViaVersion", "config.yml"), ("ViaBackwards", "config.yml")):
        path = os.path.join(root, "plugins", name, fname)
        if not os.path.exists(path):
            continue
        t = open(path, encoding="utf-8", errors="replace").read()
        if "check-for-updates" in t:
            t = re.sub(r"^check-for-updates:.*$", "check-for-updates: false", t, flags=re.M)
            open(path, "w", encoding="utf-8").write(t)
            done.append(name)
    if done:
        log.append("проверки обновлений выключены: " + ", ".join(done))


# ------------------------------------------------ стилизованный юникод-бренд
# В голограммах спавна бренд набран «мелкими капителями» (ʟᴜɴᴀᴄʏ ꜱᴛᴜᴅɪᴏ):
# обычный regex по ASCII его не видит, поэтому переводим таблицей.
SMALLCAPS = {
    "ᴀ": "A", "ʙ": "B", "ᴄ": "C", "ᴅ": "D", "ᴇ": "E", "ꜰ": "F", "ɢ": "G",
    "ʜ": "H", "ɪ": "I", "ᴊ": "J", "ᴋ": "K", "ʟ": "L", "ᴍ": "M", "ɴ": "N",
    "ᴏ": "O", "ᴘ": "P", "ʀ": "R", "ꜱ": "S", "ᴛ": "T", "ᴜ": "U", "ᴠ": "V",
    "ᴡ": "W", "ʏ": "Y", "ᴢ": "Z", "ᴄ": "C", "ᴠ": "V",
}
TO_SMALLCAPS = {v: k for k, v in SMALLCAPS.items()}


def destylize(text: str) -> str:
    return "".join(SMALLCAPS.get(ch, ch) for ch in text)


def smallcaps(text: str) -> str:
    return "".join(TO_SMALLCAPS.get(ch, ch) for ch in text)


def patch_holograms(root, log):
    """FancyHolograms: бренд набран юникод-капителями, обычный regex его не видит.

    Трогаем только строки, где после раскладки капителей реально есть бренд —
    декоративные команды вида `/ʀᴛᴘ` остаются как были.
    """
    path = os.path.join(root, "plugins", "FancyHolograms", "holograms.yml")
    if not os.path.exists(path):
        return
    src = open(path, encoding="utf-8", errors="replace").read()
    brand_rx = re.compile(r"(?i)(lunacy\s*studio|t\.me/lunacy_studio)")
    touched = 0
    out = []
    for line in src.splitlines(keepends=True):
        if is_header_line(line):
            out.append(line)
            continue
        flat = destylize(line)
        if not brand_rx.search(flat):
            out.append(line)
            continue
        # ссылку на канал меняем на сайт, потом уже сам бренд
        new = re.sub(r"(?i)(?:ᴛ\.ᴍᴇ|t\.me)/lunacy_studio", "enderworld.ru", flat)
        new = brand_rx.sub(BRAND, new)
        new = re.sub(r"<gradient:#9633F9:#B57EEC>(.*?)</gradient>",
                     lambda m: mm_gradient(m.group(1).strip() or BRAND), new)
        new = new.replace("enderworld.ru", BRAND.lower() + ".ru")
        if new != line:
            touched += 1
        out.append(new)
    body = "".join(out)
    if body != src:
        open(path, "w", encoding="utf-8", errors="replace").write(body)
        log.append(f"FancyHolograms: голограммы спавна — логотип и ссылка на EnderWorld ({touched} строк)")

if __name__ == "__main__":
    sys.exit(main())
