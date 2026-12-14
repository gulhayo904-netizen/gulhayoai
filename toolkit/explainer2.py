"""Explainer reel: 'What is Claude Code' with the Ustoz AI avatar. Usage: explainer.py ru|uz words.json out.mp4 [stills t1 t2 ...]"""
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
        brand="USTOZ AI", series="Claude Code с нуля", chatbot="Чат-бот", ask="Как сделать сайт?", ans=["Вот инструкция:", "1. Создайте файл…", "2. Вставьте код…"],
        you="дальше — вы сами", chips=["Копируете", "Вставляете", "Проверяете"], other="устроен иначе", proj="ваш проект", works="работает внутри",
        prompt="> сделай сайт для кофейни", plain="обычными словами", todo=["Открывает файлы", "Понимает структуру", "Вносит правки", "Запускает проверку", "Исправляет ошибки"],
        chat="Чат", advice="даёт совет", does="делает работу", role="ваша роль", task="Задача", result="Результат", nocode="Программистом быть не нужно",
        site="Сайт-визитка", table="Таблица учёта", start="начните с простого", eps=["Что такое Claude Code", "Как установить", "Что можно сделать"], now="сейчас", soon="скоро",
        follow="Подписаться", sub="Устоз AI · ИИ простым языком",
        keys={"claude", "code", "чат-бот", "сами", "иначе", "проекте", "обычными", "сам", "совет", "работу", "задачу", "результат", "обязательно", "простого", "установить", "подпишитесь"}),
    "uz": dict(
        brand="USTOZ AI", series="Claude Code 0 dan", chatbot="Chat-bot", ask="Sayt qanday qilinadi?", ans=["Mana yo'riqnoma:", "1. Fayl yarating…", "2. Kodni qo'ying…"],
        you="qolgani — o'zingiz", chips=["Nusxalaysiz", "Qo'yasiz", "Tekshirasiz"], other="boshqacha ishlaydi", proj="loyihangiz", works="ichida ishlaydi",
        prompt="> qahvaxona uchun sayt qil", plain="oddiy so'zlar bilan", todo=["Fayllarni ochadi", "Tuzilishni tushunadi", "O'zgartirish kiritadi", "Tekshiradi", "Xatolarni tuzatadi"],
        chat="Chat", advice="maslahat beradi", does="ishni bajaradi", role="sizning vazifangiz", task="Topshiriq", result="Natija", nocode="Dasturchi bo'lish shart emas",
        site="Vizitka sayt", table="Hisob jadvali", start="oddiysidan boshlang", eps=["Claude Code nima", "Qanday o'rnatiladi", "Nima qilish mumkin"], now="hozir", soon="tez orada",
        follow="Obuna bo'lish", sub="Ustoz AI · AI sodda tilda",
        keys={"claude", "code", "chat-bot", "o'zingiz", "boshqacha", "loyihangiz", "oddiy", "o'zi", "maslahat", "ishni", "topshiriq", "natijani", "shart", "o'rnatish", "obuna"}),
}[LANG]

# ------------------------------------------------------------------ words -> sentences
REP = {"Клод": "Claude", "Код": "Code", "Klod": "Claude", "Kod": "Code"}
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
        if (n > 26 and w[0][-1] in ",:;" and rest > 12) or (n > 40 and rest > 10):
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
def sc0(fr, lt, d):
    put(fr, tile("term", "Claude Code"), 90, 560, an(lt, 0.1))
    k = an(lt, 1.6)
    if k > 0:
        im = Image.new("RGBA", (140, 140), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        dd.text((70, 70), "≠", font=font(150, 900, 100), fill=RED, anchor="mm")
        put(fr, im, 470, 680, k, 0, scale=0.6 + 0.4 * k)
    put(fr, tile("chat", T["chatbot"]), 610, 560, an(lt, 1.9))
    put(fr, pill(T["series"], INK), 90, 985, an(lt, 0.5))


def chatmock(fr, lt, ans_t=1.2):
    im = card(900, 520)
    d = ImageDraw.Draw(im)
    d.text((40, 48), T["chatbot"], font=font(40, 850, 90), fill=INK, anchor="lm")
    d.line((0, 90, 900, 90), fill=(230, 226, 236), width=3)
    put(fr, im, 90, 500, an(lt, 0.05))
    f = font(40, 700, 95)
    k = an(lt, 0.45)
    if k > 0:
        w = int(f.getlength(T["ask"])) + 60
        b = Image.new("RGBA", (w, 84), (0, 0, 0, 0)); ImageDraw.Draw(b).rounded_rectangle((0, 0, w - 1, 83), 30, fill=VIO)
        ImageDraw.Draw(b).text((30, 42), T["ask"], font=f, fill=(255, 255, 255), anchor="lm")
        put(fr, b, 90 + 900 - 40 - w, 620, k, 30)
    k = an(lt, ans_t)
    if k > 0:
        f2 = font(36, 550, 95)
        w = int(max(f2.getlength(x) for x in T["ans"])) + 60
        b = Image.new("RGBA", (w, 200), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bd.rounded_rectangle((0, 0, w - 1, 199), 30, fill=(236, 233, 242))
        for i, l in enumerate(T["ans"]):
            if lt > ans_t + 0.25 * i:
                bd.text((30, 46 + i * 54), l, font=f2, fill=INK, anchor="lm")
        put(fr, b, 130, 760, k, 30)


def sc1(fr, lt, d):
    chatmock(fr, lt, min(1.6, d * 0.55))


def sc2(fr, lt, d):
    put(fr, pill(T["you"], INK, (255, 255, 255), 38), 90, 500, an(lt, 0.05))
    t0 = d * 0.42
    for i, c in enumerate(T["chips"]):
        put(fr, labelcard([c], 900, 130, icon=str(i + 1), accent=RED), 90, 590 + i * 160, an(lt, t0 + i * (d - t0) / 3.6))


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
    while f.getlength(T["other"]) > 880: f = font(f.size - 4, 900, 90)
    dd.text((450, 400), T["other"], font=f, fill=(255, 255, 255), anchor="mm")
    put(fr, im, 90, 520, k, 0, scale=0.8 + 0.2 * k)


def sc4(fr, lt, d):
    im = card(900, 540)
    dd = ImageDraw.Draw(im)
    dd.text((40, 50), "▸ " + T["proj"], font=mono(38, True), fill=INK, anchor="lm")
    dd.line((0, 96, 900, 96), fill=(230, 226, 236), width=3)
    files = ["index.html", "style.css", "menu.js", "order.js"]
    for i, fn in enumerate(files):
        if lt > 0.3 + i * 0.22:
            y = 150 + i * 92
            hl = (int((lt - 1.2) / 0.5) % 4 == i) and lt > 1.2
            dd.rounded_rectangle((40, y - 36, 560, y + 36), 16, fill=VIO_L if hl else (244, 242, 248))
            dd.text((66, y), fn, font=mono(36, hl), fill=VIO if hl else INK, anchor="lm")
    put(fr, im, 90, 500, an(lt, 0.05))
    k = an(lt, 1.0)
    if k > 0:
        t2 = tile("term", "Claude Code", 290, 330)
        put(fr, t2, 680, 660, k, 30)
        put(fr, pill(T["works"], VIO, size=30), 640, 1000, k)


def sc5(fr, lt, d):
    n = int(max(0, (lt - 0.5) / max(0.03, (d - 1.0) / len(T["prompt"]))))
    put(fr, terminal(T["prompt"][:n], cursor=int(lt * 3) % 2 == 0 or n < len(T["prompt"])), 80, 560, an(lt, 0.05))
    put(fr, pill(T["plain"], VIO, (255, 255, 255), 38), 90, 930, an(lt, d * 0.5))


def sc6(fr, lt, d):
    step = (d - 0.6) / 5
    for i, c in enumerate(T["todo"]):
        done = lt > 0.5 + step * (i + 0.75)
        put(fr, labelcard([c], 900, 104, icon="check" if done else "empty", size=46), 90, 480 + i * 122, an(lt, 0.05 + i * 0.1))


def sc7(fr, lt, d):
    put(fr, labelcard([T["chat"], T["advice"]], 430, 380, size=50), 80, 560, an(lt, 0.1))
    put(fr, labelcard(["Claude Code", T["does"]], 430, 380, fill=VIO, fg=(255, 255, 255), size=50), 560, 560, an(lt, d * 0.45))
    k = an(lt, d * 0.45)
    if k > 0:
        put(fr, pill("VS", INK, (255, 255, 255), 40), 486, 720, k, 0)


def sc8(fr, lt, d):
    put(fr, pill(T["role"], INK, (255, 255, 255), 38), 90, 500, an(lt, 0.05))
    put(fr, labelcard([T["task"]], 900, 170, icon="1", size=64), 90, 600, an(lt, d * 0.3))
    put(fr, labelcard([T["result"]], 900, 170, icon="check", size=64), 90, 820, an(lt, d * 0.62))


def sc9(fr, lt, d):
    k = an(lt, 0.1)
    im = card(900, 380, fill=VIO)
    dd = ImageDraw.Draw(im)
    dd.text((450, 120), "</>", font=mono(120, True), fill=(255, 255, 255), anchor="mm")
    dd.line((300, 60, 600, 180), fill=INK, width=14)
    f = font(56, 850, 90)
    while f.getlength(T["nocode"]) > 840:
        f = font(f.size - 2, 850, 90)
    dd.text((450, 280), T["nocode"], font=f, fill=(255, 255, 255), anchor="mm")
    put(fr, im, 90, 580, k, 0, scale=0.85 + 0.15 * k)


def sc10(fr, lt, d):
    put(fr, pill(T["start"], VIO, size=36), 90, 490, an(lt, 0.05))
    a = card(430, 440); dd = ImageDraw.Draw(a)
    dd.rounded_rectangle((30, 30, 400, 110), 16, fill=VIO_L); dd.ellipse((50, 44, 102, 96), fill=VIO)
    for i, wd in enumerate((300, 240, 280)):
        dd.rounded_rectangle((30, 140 + i * 50, 30 + wd, 170 + i * 50), 10, fill=(232, 229, 238))
    dd.rounded_rectangle((30, 300, 210, 350), 20, fill=YEL)
    dd.text((215, 400), T["site"], font=font(40, 850, 90), fill=INK, anchor="mm")
    put(fr, a, 80, 580, an(lt, d * 0.4))
    b = card(430, 440); dd = ImageDraw.Draw(b)
    for r in range(5):
        for c in range(3):
            dd.rounded_rectangle((30 + c * 126, 30 + r * 64, 146 + c * 126, 82 + r * 64), 8, fill=VIO if r == 0 else (240, 238, 246), outline=(214, 210, 226))
    dd.text((215, 400), T["table"], font=font(40, 850, 90), fill=INK, anchor="mm")
    put(fr, b, 560, 580, an(lt, d * 0.66))


def sc11(fr, lt, d):
    put(fr, pill(T["series"], VIO, size=36), 90, 490, an(lt, 0.05))
    for i, e in enumerate(T["eps"]):
        im = labelcard([e], 900, 140, icon=f"0{i+1}"[-1], size=48, accent=VIO if i == 0 else GRAY).copy()
        tag = pill(T["now"] if i == 0 else T["soon"], VIO if i == 0 else (232, 229, 226), (255, 255, 255) if i == 0 else INK, 26)
        im.alpha_composite(tag, (900 - tag.width - 24, 140 - tag.height - 14))
        put(fr, im, 90, 580 + i * 165, an(lt, 0.2 + i * (d * 0.28)))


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
    if lt > 0.6:
        ph = ((lt - 0.6) % 1.3) / 1.3
        r = 20 + ph * 90
        d2 = ImageDraw.Draw(fr)
        pass


SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12]
POSES = [2, 0, 4, 3, 1, 0, 4, 2, 1, 3, 0, 4, 5]
HDR = {"ru": ("// Устоз AI — Claude Code с нуля", "шаг "), "uz": ("// Ustoz AI — Claude Code 0 dan", "qadam ")}[LANG]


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
