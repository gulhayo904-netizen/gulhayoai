"""Explainer reel: 'What is Claude Code' with the Ustoz AI avatar. Usage: explainer.py ru|uz words.json out.mp4 [stills t1 t2 ...]"""
import sys, json, math, subprocess, os
sys.path.insert(0, "/home/claude/work")
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from engine import font, text_size

LANG, WJSON, OUTP = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS = 1080, 1920, 30
BG, INK, VIO, VIO_L, YEL, GRN, GRAY, RED = (246, 243, 238), (24, 22, 32), (108, 76, 241), (232, 226, 255), (255, 204, 51), (34, 160, 100), (150, 146, 158), (226, 70, 70)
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
        P = 20
        im = Image.new("RGBA", (w + P, h + P), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if sh:
            d.rounded_rectangle((14, 14, w + 13, h + 13), r, fill=sh + (255,))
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
            d.rounded_rectangle((cx + 10, 170, cx + 80, 186), 6, fill=YEL)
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
        d.rectangle((x, 126, x + 22, 176), fill=YEL)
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
    put(fr, pill(T["series"], VIO), 90, 985, an(lt, 0.5))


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
    put(fr, pill(T["you"], INK, YEL, 38), 90, 500, an(lt, 0.05))
    t0 = d * 0.42
    for i, c in enumerate(T["chips"]):
        put(fr, labelcard([c], 900, 130, icon=str(i + 1), accent=RED), 90, 590 + i * 160, an(lt, t0 + i * (d - t0) / 3.6))


def sc3(fr, lt, d):
    k = an(lt, 0.0, 0.3)
    im = card(900, 480, fill=VIO, border=INK, sh=INK)
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((370, 70, 530, 230), 34, fill=(255, 255, 255))
    dd.text((400, 150), ">", font=mono(110, True), fill=VIO, anchor="lm")
    dd.text((450, 300), "Claude Code", font=font(86, 900, 90), fill=(255, 255, 255), anchor="mm")
    dd.text((450, 390), T["other"], font=font(46, 600, 95), fill=YEL, anchor="mm")
    put(fr, im, 90, 540, k, 0, scale=0.85 + 0.15 * k)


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
    put(fr, pill(T["plain"], YEL, INK, 38), 90, 930, an(lt, d * 0.5))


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
        put(fr, pill("VS", YEL, INK, 40), 486, 720, k, 0)


def sc8(fr, lt, d):
    put(fr, pill(T["role"], INK, YEL, 38), 90, 500, an(lt, 0.05))
    put(fr, labelcard([T["task"]], 900, 170, icon="1", size=64), 90, 600, an(lt, d * 0.3))
    put(fr, labelcard([T["result"]], 900, 170, icon="check", size=64), 90, 820, an(lt, d * 0.62))


def sc9(fr, lt, d):
    k = an(lt, 0.1)
    im = card(900, 380, fill=YEL, sh=INK)
    dd = ImageDraw.Draw(im)
    dd.text((450, 120), "</>", font=mono(120, True), fill=INK, anchor="mm")
    dd.line((300, 60, 600, 180), fill=RED, width=14)
    f = font(56, 850, 90)
    while f.getlength(T["nocode"]) > 840:
        f = font(f.size - 2, 850, 90)
    dd.text((450, 280), T["nocode"], font=f, fill=INK, anchor="mm")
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
        tag = pill(T["now"] if i == 0 else T["soon"], YEL if i == 0 else (232, 229, 238), INK, 26)
        im.alpha_composite(tag, (900 - tag.width - 24, 140 - tag.height - 14))
        put(fr, im, 90, 580 + i * 165, an(lt, 0.2 + i * (d * 0.28)))


def sc12(fr, lt, d):
    k = an(lt, 0.05)
    im = card(900, 430)
    dd = ImageDraw.Draw(im)
    av = Image.open(PNG + "hav_smile.png").convert("RGBA").resize((170, 170), Image.LANCZOS)
    m = Image.new("L", (170, 170), 0); ImageDraw.Draw(m).ellipse((0, 0, 169, 169), fill=255)
    dd.ellipse((40, 40, 226, 226), fill=VIO)
    tl = Image.new("RGBA", (170, 170), YEL + (255,)); tl.alpha_composite(av); tl.putalpha(m)
    im.alpha_composite(tl, (48, 48))
    dd.text((260, 100), "gulhayo.ai", font=font(66, 900, 95), fill=INK, anchor="lm")
    dd.text((262, 170), T["sub"], font=font(34, 500, 100), fill=GRAY, anchor="lm")
    pulse = 1 + 0.03 * math.sin(lt * 9)
    dd.rounded_rectangle((50, 280, 850, 390), 26, fill=(0, 149, 246))
    dd.text((450, 335), T["follow"], font=font(int(58 * pulse), 900, 95), fill=(255, 255, 255), anchor="mm")
    put(fr, im, 90, 560, k, 0, scale=0.85 + 0.15 * k)
    if lt > 0.6:
        ph = ((lt - 0.6) % 1.3) / 1.3
        r = 20 + ph * 90
        d2 = ImageDraw.Draw(fr)
        d2.ellipse((760 - r, 900 - r, 760 + r, 900 + r), outline=YEL + (int(255 * (1 - ph)),), width=8)


SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12]
FINGER = {3, 7, 9, 12}
AV = {n: Image.open(PNG + f"hb_{n}.png").convert("RGBA").resize((800, 800), Image.LANCZOS) for n in ("smile", "open", "finger", "finger_open")}
SH = Image.new("RGBA", (800, 800), (0, 0, 0, 0))

BASE = Image.new("RGBA", (W, H), BG + (255,))
_d = ImageDraw.Draw(BASE)
for gx in range(0, W, 60):
    for gy in range(0, H, 60):
        _d.ellipse((gx - 2, gy - 2, gx + 2, gy + 2), fill=(232, 228, 222))
_d.ellipse((140, 1260, 940, 2060), fill=VIO_L)
BASE.alpha_composite(pill(T["brand"], INK, YEL, 30), (60, 70))
CAPF, CAPB = font(66, 600, 95), font(66, 900, 95)


def caption(fr, t):
    cur = None
    for i, c in enumerate(CHUNKS):
        nxt = CHUNKS[i + 1][0][1] - 0.1 if i + 1 < len(CHUNKS) else TOTAL
        if c[0][1] - 0.12 <= t < nxt:
            cur = c
            break
    if cur is None:
        cur = CHUNKS[0] if t < CHUNKS[0][0][1] else CHUNKS[-1]
    d = ImageDraw.Draw(fr)
    x, y, sp = 60, 170, 18
    for w, a, b in cur:
        key = w.strip('.,!?:;"«»').lower() in T["keys"]
        f = CAPB if key else CAPF
        ww = f.getlength(w)
        if x + ww > W - 60:
            x, y = 60, y + 84
        if t >= a - 0.06:
            d.text((x, y), w, font=f, fill=VIO if key else INK)
        else:
            d.text((x, y), w, font=f, fill=(206, 202, 198))
        x += ww + sp


def frame(t):
    fr = BASE.copy()
    si = max(i for i in range(13) if ST[i] <= t)
    d = ImageDraw.Draw(fr)
    for i in range(13):
        x0 = 660 + i * 28
        d.rounded_rectangle((x0, 84, x0 + 20, 96), 6, fill=VIO if i <= si else (214, 210, 204))
    caption(fr, t)
    SCENES[si](fr, t - ST[si], ST[si + 1] - ST[si])
    speaking = any(a <= t <= b for _, a, b in words)
    op = speaking and int(t * 9) % 2 == 0
    pose = ("finger_open" if op else "finger") if si in FINGER else ("open" if op else "smile")
    lt = t - ST[si]
    pop = 1 + 0.04 * max(0, 1 - lt / 0.25)
    av = AV[pose]
    if pop > 1.001:
        av = av.resize((int(800 * pop), int(800 * pop)), Image.BILINEAR)
    fr.alpha_composite(av, (int(540 - av.width / 2), int(H - av.height + 6 * math.sin(t * 2.4) + 6)))
    return fr


if __name__ == "__main__":
    if len(sys.argv) > 4 and sys.argv[4] == "stills":
        ts = [float(x) for x in sys.argv[5:]] or [ST[i] + (ST[i + 1] - ST[i]) * 0.8 for i in range(13)]
        ims = [frame(t).convert("RGB").resize((360, 640)) for t in ts]
        n = 7
        s = Image.new("RGB", (360 * n, 640 * ((len(ims) + n - 1) // n)))
        for i, im in enumerate(ims):
            s.paste(im, ((i % n) * 360, (i // n) * 640))
        s.save(OUTP.replace(".mp4", "_stills.jpg"), quality=85)
        print("total", round(TOTAL, 2)); sys.exit()
    tmp = OUTP.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for i in range(int(round(TOTAL * FPS))):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    os.rename(tmp, OUTP); print("done", OUTP, round(TOTAL, 2))
