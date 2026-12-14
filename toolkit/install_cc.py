"""Explainer reel #2: 'How to install Claude Code' (RU) with the Ustoz AI avatar. Usage: explainer.py ru|uz words.json out.mp4 [stills t1 t2 ...]"""
import sys, json, math, subprocess, os
sys.path.insert(0, "/home/claude/work")
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from engine import font, text_size

LANG, WJSON, OUTP = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS = 1080, 1920, 30
BG, INK, VIO, VIO_L, YEL, GRN, GRAY, RED = (239, 237, 234), (20, 20, 22), (238, 62, 28), (253, 226, 218), (238, 62, 28), (238, 62, 28), (150, 148, 146), (238, 62, 28)
SHD = (58, 84, 150)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf"
import numpy as np
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
PNG = "/home/claude/work/png/"


def mono(s, b=False):
    return ImageFont.truetype(MONOB if b else MONO, s)


T = {
    "ru": dict(
        series="Claude Code с нуля", ep="Как установить",
        scared="Терминал?", check="проверьте подписку", free="Бесплатный тариф", nofit="не подходит",
        plans=["Pro", "Max", "Командный тариф"], eg="например",
        calm="это не страшно", official="из официальной инструкции",
        mac_title="macOS / Linux", mac=["$ curl -fsSL \\", "  https://claude.ai/install.sh | bash"],
        win_title="Windows PowerShell", win=["PS> irm https://claude.ai/install.ps1", "    | iex"], own="своя команда",
        installing="Установка", done100="готово", nocode="Программировать не нужно",
        proj="мой-проект", cd="$ cd мой-проект", run="$ claude", enter="Enter ↵",
        browser="Вход в аккаунт", login="Войти", first="первый запуск",
        ready="Claude Code готов", task="> ваша первая задача",
        noterm="без терминала", app="Приложение", app2="для компьютера", web="Веб-версия", web2="в браузере",
        follow="Подписаться", sub="Устоз AI · ИИ простым языком",
        keys={"claude", "code", "терминала", "бесплатный", "pro", "max", "терминал", "страшно", "команду", "powershell",
              "сам", "проекта", "браузер", "задачу", "приложение", "веб-версия", "подпишитесь"}),
}[LANG]

# ------------------------------------------------------------------ words -> sentences
REP = {"Клод": "Claude", "Код": "Code", "клод": "claude", "Про": "Pro", "Макс": "Max", "Виндоус": "Windows", "ПауэрШелл": "PowerShell"}
raw = json.load(open(WJSON))
words, inb = [], False
for w in raw:
    t = w["text"]
    if t.startswith("["):
        inb = True
    if inb:
        if t.endswith("]"):
            inb = False
        continue
    if t in ("—", "-", "–"):
        continue
    core = t.strip('.,!?:;"«»')
    if core in REP:
        t = t.replace(core, REP[core])
    words.append((t, w["start"], w["end"]))
SENT, cur = [], []
for w in words:
    cur.append(w)
    if w[0][-1] in ".?!":
        SENT.append(cur); cur = []
if cur:
    SENT.append(cur)
assert len(SENT) == 13, (len(SENT), [" ".join(x[0] for x in s) for s in SENT])
ST = [s[0][1] - 0.12 for s in SENT]
ST[0] = 0.0
TOTAL = words[-1][2] + 0.9
ST.append(TOTAL)

# caption chunks: <= ~40 chars
CHUNKS = []
for s in SENT:
    ch, n = [], 0
    for i, w in enumerate(s):
        ch.append(w); n += len(w[0]) + 1
        rest = sum(len(x[0]) + 1 for x in s[i + 1:])
        if (n > 26 and w[0][-1] in ",:;" and rest > 12) or (n > 40 and rest > 10 and len(w[0].strip(",.:;")) > 3):
            CHUNKS.append(ch); ch, n = [], 0
    if ch:
        CHUNKS.append(ch)


# ------------------------------------------------------------------ helpers
def ease(k):
    k = max(0.0, min(1.0, k))
    return 1 - (1 - k) ** 3


def an(t, t0, d=0.4):
    return ease((t - t0) / d)


_cache = {}


def card(w, h, r=30, fill=(255, 255, 255), border=INK, bw=4, sh=VIO):
    key = ("card", w, h, r, fill, border, bw, sh)
    if key not in _cache:
        P = 26
        im = Image.new("RGBA", (w + P, h + P), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if sh:
            m = Image.new("L", (w + P, h + P), 0)
            ImageDraw.Draw(m).rounded_rectangle((16, 16, w + 19, h + 19), r, fill=255)
            dots = Image.new("L", (w + P, h + P), 0); dd = ImageDraw.Draw(dots)
            for yy in range(0, h + P, 9):
                for xx in range((yy // 9 % 2) * 4, w + P, 9):
                    dd.ellipse((xx, yy, xx + 6, yy + 6), fill=255)
            from PIL import ImageChops
            sl = Image.new("RGBA", (w + P, h + P), SHD + (0,)); sl.putalpha(ImageChops.multiply(m, dots)); im.alpha_composite(sl)
        d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=fill + (255,), outline=border + (255,) if border else None, width=bw)
        _cache[key] = im
    return _cache[key].copy()


def put(fr, im, x, y, k=1.0, dy=46, scale=None):
    if k <= 0:
        return
    if scale:
        s = scale
        im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
        x += (im.width / s - im.width) / 2; y += (im.height / s - im.height) / 2
    if k < 1:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * k)))
    fr.alpha_composite(im, (int(x), int(y + (1 - k) * dy)))


def txt(d, xy, s, f, fill=INK, anchor="la"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def pill(s, bg=INK, fg=(255, 255, 255), size=34, m=False):
    key = ("pill", s, bg, fg, size, m)
    if key not in _cache:
        f = mono(size, True) if m else font(size, 800, 90)
        w = int(f.getlength(s)) + 44
        im = Image.new("RGBA", (w, size + 30), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, size + 29), (size + 30) // 2, fill=bg + (255,))
        d.text((w / 2, (size + 30) / 2), s, font=f, fill=fg, anchor="mm")
        _cache[key] = im
    return _cache[key]


def tile(kind, label, w=380, h=380):
    """Icon tile: 'term' (terminal prompt) or 'chat' (speech bubble)."""
    key = ("tile", kind, label, w, h)
    if key not in _cache:
        im = card(w, h)
        d = ImageDraw.Draw(im)
        cx = w // 2
        if kind == "term":
            d.rounded_rectangle((cx - 110, 60, cx + 110, 230), 26, fill=VIO)
            d.text((cx - 70, 145), ">", font=mono(110, True), fill=(255, 255, 255), anchor="lm")
            d.rounded_rectangle((cx + 10, 170, cx + 80, 186), 6, fill=(255, 255, 255))
        else:
            d.rounded_rectangle((cx - 110, 60, cx + 110, 200), 36, fill=(225, 222, 232))
            d.polygon([(cx - 60, 196), (cx - 20, 196), (cx - 70, 244)], fill=(225, 222, 232))
            for i in range(3):
                d.ellipse((cx - 62 + i * 48, 116, cx - 34 + i * 48, 144), fill=GRAY)
        f = font(50, 850, 90)
        while f.getlength(label) > w - 40:
            f = font(f.size - 2, 850, 90)
        d.text((cx, 300), label, font=f, fill=INK, anchor="mm")
        _cache[key] = im
    return _cache[key]


def labelcard(lines, w, h, fill=(255, 255, 255), fg=INK, size=52, icon=None, accent=None):
    key = ("lc", tuple(lines), w, h, fill, fg, size, icon, accent)
    if key not in _cache:
        im = card(w, h, fill=fill)
        d = ImageDraw.Draw(im)
        f = font(size, 800, 90)
        while max(f.getlength(l) for l in lines) > w - (150 if icon else 50):
            f = font(f.size - 2, 800, 90)
        x0 = 130 if icon else w / 2
        lh = f.size + 12
        y0 = h / 2 - lh * (len(lines) - 1) / 2
        for i, l in enumerate(lines):
            d.text((x0, y0 + i * lh), l, font=f, fill=fg, anchor="lm" if icon else "mm")
        if icon == "check":
            d.ellipse((34, h / 2 - 34, 102, h / 2 + 34), fill=accent or GRN)
            d.line((50, h / 2, 64, h / 2 + 14, 88, h / 2 - 14), fill=(255, 255, 255), width=9, joint="curve")
        elif icon == "empty":
            d.ellipse((34, h / 2 - 34, 102, h / 2 + 34), outline=GRAY, width=5)
        elif icon:
            d.ellipse((34, h / 2 - 34, 102, h / 2 + 34), fill=accent or VIO)
            d.text((68, h / 2), icon, font=font(40, 900, 90), fill=(255, 255, 255), anchor="mm")
        _cache[key] = im
    return _cache[key]


def terminal(text_shown, w=920, h=330, cursor=True):
    im = card(w, h, fill=(26, 24, 34), border=INK)
    d = ImageDraw.Draw(im)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((30 + i * 38, 28, 54 + i * 38, 52), fill=c)
    d.text((170, 40), "Claude Code", font=mono(30, True), fill=(200, 196, 214), anchor="lm")
    d.line((0, 80, w, 80), fill=(60, 56, 76), width=3)
    f = mono(44, True)
    while f.getlength(T["prompt"]) > w - 90:
        f = mono(f.size - 2, True)
    d.text((40, 150), text_shown, font=f, fill=(255, 255, 255), anchor="lm")
    if cursor:
        x = 40 + f.getlength(text_shown) + 6
        d.rectangle((x, 126, x + 22, 176), fill=VIO)
    return im


# ------------------------------------------------------------------ scenes (middle zone y 470..1080)
def term2(title, lines, shown=None, w=900, h=300, cursor=False, size=36):
    """Terminal card with a title and up to 2 typed lines; shown = number of characters revealed."""
    im = card(w, h, fill=(26, 24, 34), border=INK)
    d = ImageDraw.Draw(im)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((30 + i * 38, 28, 54 + i * 38, 52), fill=c)
    d.text((170, 40), title, font=mono(30, True), fill=(200, 196, 214), anchor="lm")
    d.line((0, 80, w, 80), fill=(60, 56, 76), width=3)
    f = mono(size, True)
    while max(f.getlength(l) for l in lines) > w - 80:
        f = mono(f.size - 2, True)
    left = sum(len(l) for l in lines) if shown is None else shown
    x = y = 0
    for i, l in enumerate(lines):
        part = l[:max(0, left)]
        left -= len(l)
        y = 140 + i * (f.size + 22)
        d.text((40, y), part, font=f, fill=(255, 255, 255), anchor="lm")
        if part:
            x = 40 + f.getlength(part)
            ly = y
    if cursor and (shown is None or shown >= 0):
        try:
            d.rectangle((x + 6, ly - f.size // 2 - 4, x + 26, ly + f.size // 2 + 4), fill=VIO)
        except NameError:
            d.rectangle((46, 140 - f.size // 2 - 4, 66, 140 + f.size // 2 + 4), fill=VIO)
    return im


def bigsign(ch, col=RED, size=130):
    key = ("sign", ch, col, size)
    if key not in _cache:
        im = Image.new("RGBA", (size + 40, size + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse((0, 0, size + 39, size + 39), fill=col)
        d.text(((size + 40) / 2, (size + 40) / 2 + 4), ch, font=font(int(size * 0.85), 900, 90), fill=(255, 255, 255), anchor="mm")
        _cache[key] = im
    return _cache[key]


def xcard(lines, w, h, size=56):
    im = labelcard(lines, w, h, size=size, icon="empty").copy()
    d = ImageDraw.Draw(im)
    d.ellipse((34, h / 2 - 34, 102, h / 2 + 34), fill=RED)
    d.line((52, h / 2 - 16, 84, h / 2 + 16), fill=(255, 255, 255), width=9)
    d.line((52, h / 2 + 16, 84, h / 2 - 16), fill=(255, 255, 255), width=9)
    return im


def sc0(fr, lt, d):
    put(fr, tile("term", "Claude Code"), 90, 560, an(lt, 0.1))
    k = an(lt, 1.1)
    if k > 0:
        put(fr, bigsign("?"), 560, 600, k, 0, scale=0.6 + 0.4 * k)
    put(fr, pill(T["scared"], RED, size=44), 560, 830, an(lt, 1.5))
    put(fr, pill(T["series"] + " · " + T["ep"], INK), 90, 985, an(lt, 0.5))


def sc1(fr, lt, d):
    put(fr, pill(T["check"], INK, size=38), 90, 500, an(lt, 0.05))
    put(fr, xcard([T["free"]], 900, 190, 60), 90, 620, an(lt, d * 0.45))
    put(fr, pill(T["nofit"], RED, size=40), 140, 850, an(lt, d * 0.62))


def sc2(fr, lt, d):
    put(fr, pill(T["eg"], INK, size=36), 90, 490, an(lt, 0.05))
    for i, c in enumerate(T["plans"]):
        put(fr, labelcard([c], 900, 130, icon="check", size=54), 90, 580 + i * 160, an(lt, 0.25 + i * d * 0.22))


def sc3(fr, lt, d):
    k = an(lt, 0.0, 0.3)
    im = Image.new("RGBA", (900, 560), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    ic = Image.new("RGBA", (240, 240), (0, 0, 0, 0)); di = ImageDraw.Draw(ic)
    di.rounded_rectangle((0, 0, 239, 239), 50, fill=(255, 255, 255))
    di.text((60, 118), ">", font=mono(150, True), fill=VIO, anchor="lm")
    di.rounded_rectangle((140, 150, 200, 166), 6, fill=INK)
    ic = ic.rotate(-8 + 8 * k, resample=Image.BICUBIC, expand=False)
    im.alpha_composite(ic, (330, 20))
    f = font(120, 900, 90)
    while f.getlength(T["calm"]) > 880: f = font(f.size - 4, 900, 90)
    dd.text((450, 400), T["calm"], font=f, fill=(255, 255, 255), anchor="mm")
    put(fr, im, 90, 520, k, 0, scale=0.8 + 0.2 * k)


def typed(lines, lt, t0, t1):
    n = sum(len(l) for l in lines)
    return int(max(0, min(n, (lt - t0) / max(0.05, t1 - t0) * n)))


def sc4(fr, lt, d):
    put(fr, term2(T["mac_title"], T["mac"], typed(T["mac"], lt, 0.4, d * 0.75), cursor=int(lt * 3) % 2 == 0), 90, 560, an(lt, 0.05))
    put(fr, pill(T["official"], VIO, size=36), 90, 920, an(lt, d * 0.55))


def sc5(fr, lt, d):
    put(fr, term2(T["win_title"], T["win"], typed(T["win"], lt, 0.3, d * 0.8), cursor=int(lt * 3) % 2 == 0), 90, 560, an(lt, 0.05))
    put(fr, pill(T["own"], VIO, size=36), 90, 920, an(lt, d * 0.5))


def sc6(fr, lt, d):
    im = card(900, 300)
    dd = ImageDraw.Draw(im)
    p = max(0.0, min(1.0, (lt - 0.3) / max(0.5, d * 0.7)))
    dd.text((40, 70), T["installing"] + ("…" if p < 1 else ""), font=font(52, 850, 90), fill=INK, anchor="lm")
    dd.text((860, 70), f"{int(p * 100)}%", font=mono(46, True), fill=VIO, anchor="rm")
    dd.rounded_rectangle((40, 150, 860, 210), 30, fill=(232, 229, 226))
    if p > 0.02:
        dd.rounded_rectangle((40, 150, 40 + int(820 * p), 210), 30, fill=VIO)
    if p >= 1:
        dd.text((450, 255), "✓ " + T["done100"], font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36), fill=INK, anchor="mm")
    put(fr, im, 90, 520, an(lt, 0.05))
    k = an(lt, d * 0.5)
    put(fr, labelcard([T["nocode"]], 900, 150, icon="check", size=50), 90, 880, k)


def folder(label, w=380, h=300):
    key = ("folder", label)
    if key not in _cache:
        im = card(w, h); d = ImageDraw.Draw(im)
        cx = w // 2
        d.rounded_rectangle((cx - 110, 50, cx - 20, 90), 12, fill=VIO)
        d.rounded_rectangle((cx - 110, 70, cx + 110, 200), 18, fill=VIO)
        d.rounded_rectangle((cx - 110, 100, cx + 110, 200), 18, fill=(250, 110, 80))
        f = mono(38, True)
        while f.getlength(label) > w - 40:
            f = mono(f.size - 2, True)
        d.text((cx, 250), label, font=f, fill=INK, anchor="mm")
        _cache[key] = im
    return _cache[key]


def sc7(fr, lt, d):
    put(fr, folder(T["proj"]), 90, 500, an(lt, 0.05))
    put(fr, term2("Terminal", [T["cd"]], typed([T["cd"]], lt, d * 0.35, d * 0.85), h=230, cursor=True, size=46), 90, 850, an(lt, d * 0.3))


def sc8(fr, lt, d):
    put(fr, term2("Terminal", [T["run"]], typed([T["run"]], lt, 0.2, d * 0.45), h=240, cursor=True, size=60), 90, 560, an(lt, 0.05))
    k = an(lt, d * 0.55)
    if k > 0:
        press = 1.0 - 0.08 * max(0.0, math.sin(min(1.0, (lt - d * 0.6) / 0.3) * math.pi)) if lt > d * 0.6 else 1.0
        put(fr, pill(T["enter"], INK, size=54, m=True), 560, 880, k, 30, scale=press)


def sc9(fr, lt, d):
    put(fr, pill(T["first"], INK, size=36), 90, 490, an(lt, 0.05))
    im = card(900, 470)
    dd = ImageDraw.Draw(im)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        dd.ellipse((30 + i * 38, 28, 54 + i * 38, 52), fill=c)
    dd.rounded_rectangle((170, 20, 860, 62), 20, fill=(240, 238, 236))
    dd.line((0, 82, 900, 82), fill=(230, 226, 236), width=3)
    dd.text((450, 150), T["browser"], font=font(54, 850, 90), fill=INK, anchor="mm")
    dd.rounded_rectangle((150, 210, 750, 280), 18, outline=(214, 210, 206), width=3)
    dd.rounded_rectangle((180, 236, 420, 254), 8, fill=(232, 229, 226))
    clicked = lt > d * 0.7
    dd.rounded_rectangle((150, 320, 750, 410), 24, fill=VIO if clicked else INK)
    dd.text((450, 365), T["login"], font=font(48, 900, 95), fill=(255, 255, 255), anchor="mm")
    put(fr, im, 90, 580, an(lt, d * 0.25))


def sc10(fr, lt, d):
    put(fr, labelcard([T["ready"]], 900, 150, icon="check", size=56), 90, 520, an(lt, 0.05))
    put(fr, term2("Claude Code", [T["task"]], typed([T["task"]], lt, d * 0.35, d * 0.9), h=230, cursor=True, size=44), 90, 730, an(lt, d * 0.25))


def device(kind, title, sub, w=430, h=460):
    key = ("dev", kind, title, sub)
    if key not in _cache:
        im = card(w, h); d = ImageDraw.Draw(im)
        cx = w // 2
        if kind == "app":
            d.rounded_rectangle((cx - 140, 50, cx + 140, 230), 18, fill=INK)
            d.rounded_rectangle((cx - 126, 64, cx + 126, 216), 10, fill=VIO)
            d.text((cx, 140), ">_", font=mono(70, True), fill=(255, 255, 255), anchor="mm")
            d.rectangle((cx - 16, 230, cx + 16, 268), fill=INK)
            d.rounded_rectangle((cx - 80, 266, cx + 80, 282), 8, fill=INK)
        else:
            d.rounded_rectangle((cx - 150, 50, cx + 150, 270), 18, outline=INK, width=6, fill=(255, 255, 255))
            d.line((cx - 150, 100, cx + 150, 100), fill=INK, width=6)
            for i in range(3):
                d.ellipse((cx - 130 + i * 26, 66, cx - 114 + i * 26, 82), fill=VIO)
            d.ellipse((cx - 60, 130, cx + 60, 250), outline=VIO, width=8)
            d.line((cx - 60, 190, cx + 60, 190), fill=VIO, width=6)
            d.ellipse((cx - 26, 130, cx + 26, 250), outline=VIO, width=6)
        f = font(48, 850, 90)
        while f.getlength(title) > w - 40:
            f = font(f.size - 2, 850, 90)
        d.text((cx, 340), title, font=f, fill=INK, anchor="mm")
        d.text((cx, 400), sub, font=font(36, 600, 95), fill=GRAY, anchor="mm")
        _cache[key] = im
    return _cache[key]


def sc11(fr, lt, d):
    put(fr, pill(T["noterm"], VIO, size=36), 90, 490, an(lt, 0.05))
    put(fr, device("app", T["app"], T["app2"]), 80, 580, an(lt, d * 0.35))
    put(fr, device("web", T["web"], T["web2"]), 560, 580, an(lt, d * 0.6))


def sc12(fr, lt, d):
    k = an(lt, 0.05)
    im = card(900, 430)
    dd = ImageDraw.Draw(im)
    dd.ellipse((40, 40, 226, 226), fill=VIO)
    dd.text((133, 133), "AI", font=font(84, 900, 90), fill=(255, 255, 255), anchor="mm")
    dd.text((260, 100), "gulhayo.ai", font=font(66, 900, 95), fill=INK, anchor="lm")
    dd.text((262, 170), T["sub"], font=font(34, 500, 100), fill=GRAY, anchor="lm")
    pulse = 1 + 0.03 * math.sin(lt * 9)
    dd.rounded_rectangle((50, 280, 850, 390), 26, fill=INK)
    dd.text((450, 335), T["follow"], font=font(int(58 * pulse), 900, 95), fill=(255, 255, 255), anchor="mm")
    put(fr, im, 90, 560, k, 0, scale=0.85 + 0.15 * k)


SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12]
POSES = [2, 1, 4, 3, 0, 4, 1, 0, 1, 4, 0, 2, 5]
HDR = {"ru": ("// Устоз AI — Claude Code с нуля", "шаг ")}[LANG]


def make_base(bg):
    b = Image.new("RGBA", (W, H), bg + (255,))
    a = np.asarray(b).copy()
    rng = np.random.default_rng(3)
    n = rng.integers(-5, 6, (H // 3 + 1, W // 3 + 1, 1)).repeat(3, 0).repeat(3, 1)[:H, :W]
    a[:, :, :3] = np.clip(a[:, :, :3].astype(int) + n, 0, 255)
    return Image.fromarray(a, "RGBA")


BASE, BASE_RED = make_base(BG), make_base(VIO)
CAPF = font(72, 520, 100)
CAPB = ImageFont.truetype(SERIF, 72)
HF, HFB = mono(30), mono(30, True)


def caption(fr, t, red):
    cur = None
    for i, c in enumerate(CHUNKS):
        nxt = CHUNKS[i + 1][0][1] - 0.1 if i + 1 < len(CHUNKS) else TOTAL
        if c[0][1] - 0.12 <= t < nxt:
            cur = c
            break
    if cur is None:
        cur = CHUNKS[0] if t < CHUNKS[0][0][1] else CHUNKS[-1]
    d = ImageDraw.Draw(fr)
    x, y, sp = 70, 172, 18
    for w, a, b in cur:
        key = w.strip('.,!?:;"«»').lower() in T["keys"]
        f = CAPB if key else CAPF
        ww = f.getlength(w)
        if x + ww > W - 70:
            x, y = 70, y + 90
        if t >= a - 0.06:
            k = min(1, (t - a + 0.06) / 0.12)
            col = ((255, 255, 255) if red else (VIO if key else INK))
            d.text((x, y + int((1 - k) * 14)), w, font=f, fill=col)
        x += ww + sp


def frame(t):
    si = max(i for i in range(13) if ST[i] <= t)
    red = si == 3
    fr = (BASE_RED if red else BASE).copy()
    d = ImageDraw.Draw(fr)
    hc = (255, 220, 210) if red else (140, 138, 136)
    d.text((70, 96), HDR[0], font=HF, fill=hc)
    num = str(si + 1)
    d.text((W - 70, 96), num, font=HFB, fill=(255, 255, 255) if red else VIO, anchor="ra")
    d.text((W - 70 - HFB.getlength(num) - 4, 96), HDR[1], font=HF, fill=hc, anchor="ra")
    caption(fr, t, red)
    SCENES[si](fr, t - ST[si], ST[si + 1] - ST[si])
    return fr


def schedule():
    return {"total": TOTAL, "fps": FPS, "scenes": [{"t": ST[i], "pose": POSES[i]} for i in range(13)], "talk": [[round(a, 3), round(b, 3)] for _, a, b in words]}


if __name__ == "__main__":
    if len(sys.argv) > 4 and sys.argv[4] == "stills":
        ts = [float(x) for x in sys.argv[5:]] or [ST[i] + (ST[i + 1] - ST[i]) * 0.8 for i in range(13)]
        ims = [frame(t).convert("RGB").resize((360, 640)) for t in ts]
        n = 7
        s = Image.new("RGB", (360 * n, 640 * ((len(ims) + n - 1) // n)))
        for i, im in enumerate(ims):
            s.paste(im, ((i % n) * 360, (i // n) * 640))
        s.save(OUTP.replace(".mp4", "_stills.jpg"), quality=85)
        json.dump(schedule(), open(OUTP.replace(".mp4", "_sched.json"), "w"))
        print("total", round(TOTAL, 2)); sys.exit()
    tmp = OUTP.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for i in range(int(round(TOTAL * FPS))):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    os.rename(tmp, OUTP); print("done", OUTP, round(TOTAL, 2))
