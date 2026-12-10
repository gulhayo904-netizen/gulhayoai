"""'Buva va sun'iy intellekt' — 2026-12-10 evening, standalone (no morning part today; content plan day 7
«Onamga mening ovozim bilan qo'ng'iroq qilishdi»): firibgarlar buvaning ovozini AI bilan ko'chirib, buviga qo'ng'iroq
qilishdi («Kampir, sandiqdagi pulni ol!»); buvi Jasur o'rgatgan maxfiy so'zni so'radi — telefon uzildi; haqiqiy buva
non bilan keldi: «Qizil ro'mol». Voice sped up x1.08 in the mix, so m1.json timings are already scaled.
Usage: python3 maxfiy1.py [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import math
import lib
from lib import *
from engine import paste_scaled as PS

lib.set_latin_chrome()
NIGHT = BG.copy(); NIGHT.alpha_composite(Image.new("RGBA", BG.size, (10, 18, 50, 150)))
NIGHTB = BG.filter(ImageFilter.GaussianBlur(14)); NIGHTB.alpha_composite(Image.new("RGBA", BG.size, (10, 18, 50, 170)))
BZ = img("bg_bazaar").convert("RGBA")
BLK = (15, 15, 15)
WHT = (255, 255, 255)
INK = (40, 30, 20)

# buva's face for the caller avatar
_bp = img("buva_joy").convert("RGBA")
FACE = _bp.crop((int(_bp.width * 0.22), 0, int(_bp.width * 0.78), int(_bp.width * 0.56)))


# ---------------------------------------------------------------- props
def _call(state):
    """Incoming call screen. state: 'ring' | 'ended'."""
    w, h = 470, 820
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 60, fill=(22, 22, 26, 255))
    top = (40, 50, 90) if state == "ring" else (70, 20, 24)
    d.rounded_rectangle((14, 14, w - 15, h - 15), 48, fill=top + (255,))
    d.rounded_rectangle((w / 2 - 70, 26, w / 2 + 70, 52), 13, fill=(22, 22, 26, 255))
    f1 = font(34, 600, 100)
    sub = "kiruvchi qo'ng'iroq..." if state == "ring" else "QO'NG'IROQ UZILDI"
    tw, th, b = text_size(sub, f1)
    d.text(((w - tw) / 2 - b[0], 100), sub, font=f1, fill=(200, 210, 240) if state == "ring" else (255, 120, 120))
    # avatar
    av = FACE.resize((230, int(230 * FACE.height / FACE.width)), Image.LANCZOS)
    tile = Image.new("RGBA", (230, 230), (255, 214, 92, 255)); tile.alpha_composite(av, (0, 230 - av.height + 30) if av.height < 260 else (0, 0))
    m = Image.new("L", (230, 230), 0); ImageDraw.Draw(m).ellipse((0, 0, 229, 229), fill=255)
    tile.putalpha(m)
    im.alpha_composite(tile, (int(w / 2 - 115), 170))
    f2 = font(64, 900, 100)
    name = "CHOLIM"
    tw, th, b = text_size(name, f2)
    d.text(((w - tw) / 2 - b[0], 430), name, font=f2, fill=WHT)
    if state == "ring":
        for cx, col in ((120, (226, 60, 60)), (w - 120, (40, 190, 90))):
            d.ellipse((cx - 55, 640, cx + 55, 750), fill=col)
            d.rounded_rectangle((cx - 28, 682, cx + 28, 708), 12, fill=WHT)
    else:
        d.ellipse((w / 2 - 55, 640, w / 2 + 55, 750), fill=(110, 110, 115))
        d.line((w / 2 - 25, 670, w / 2 + 25, 720), fill=WHT, width=9)
        d.line((w / 2 + 25, 670, w / 2 - 25, 720), fill=WHT, width=9)
    return shadowed(im, 16, (0, 10), 0.45)


CALL = {s: _call(s) for s in ("ring", "ended")}


def call(t0, state="ring", cx=300, cy=930, sc=1.0):
    def fn(fr, t, _):
        k = min(1, (t - t0) / 0.35)
        im, pad = CALL[state]
        wob = 4 * math.sin(t * 40) if state == "ring" and int(t * 2) % 2 == 0 else 0
        if state == "ring":                                   # ringing waves
            d = ImageDraw.Draw(fr)
            for i in range(3):
                r = 270 * sc + ((t * 160 + i * 70) % 210)
                a = int(220 * (1 - ((t * 160 + i * 70) % 210) / 210))
                d.ellipse((cx - r, cy - r * 1.3, cx + r, cy + r * 1.3), outline=(255, 204, 51, a), width=8)
        PS(fr, im.rotate(wob, resample=Image.BICUBIC), cx, cy, sc * (0.6 + 0.4 * ease_back(k)), "center", min(1, k * 3))
    return ("custom", t0, None, dict(fn=fn))


def wave(d, x0, y0, w, h, col, t, glitch=False):
    n = 26
    for i in range(n):
        a = abs(math.sin(i * 0.7 + t * 6)) * 0.8 + 0.2
        if glitch and i % 5 == 2:
            a = 1.0
        bh = h * a
        x = x0 + i * w / n
        d.rounded_rectangle((x, y0 - bh / 2, x + w / n - 6, y0 + bh / 2), 5, fill=col)


def clone(t0):
    """Buva's voice wave -> robot -> fake copy."""
    rob = img("robot_point").convert("RGBA")

    def fn(fr, t, _):
        k = min(1, (t - t0) / 0.4)
        d = ImageDraw.Draw(fr)
        PS(fr, rob, 540, 1000, 0.62 * (0.6 + 0.4 * ease_back(k)), "center", min(1, k * 3))
        # left card: real voice
        for (x, col, lab, gl, tt) in ((60, (16, 163, 127), "BUVANING OVOZI", False, t0), (620, (214, 48, 49), "SOXTA NUSXA", True, t0 + 0.9)):
            if t < tt:
                continue
            q = min(1, (t - tt) / 0.3)
            card = Image.new("RGBA", (400, 230), (0, 0, 0, 0))
            cd = ImageDraw.Draw(card)
            cd.rounded_rectangle((0, 0, 399, 229), 28, fill=(255, 255, 255, 240), outline=col, width=8)
            wave(cd, 30, 90, 340, 110, col, t, gl)
            f = font(40, 900, 90)
            tw, th, b = text_size(lab, f)
            cd.text(((400 - tw) / 2 - b[0], 165), lab, font=f, fill=col)
            PS(fr, card, x + 200, 760, 0.6 + 0.4 * ease_back(q), "center", min(1, q * 3))
        if t > t0 + 0.6:                                     # arrow
            d.polygon([(470, 740), (600, 740), (600, 712), (650, 760), (600, 808), (600, 780), (470, 780)], fill=(255, 204, 51))
    return ("custom", t0, None, dict(fn=fn))


def _chest():
    w, h = 520, 340
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 110, w - 1, h - 1), 20, fill=(140, 70, 40, 255), outline=INK, width=8)
    d.rounded_rectangle((0, 0, w - 1, 130), 40, fill=(160, 84, 46, 255), outline=INK, width=8)
    for x in (70, w - 70):
        d.rectangle((x - 18, 0, x + 18, h - 1), fill=(215, 170, 70), outline=INK, width=5)
    d.rounded_rectangle((w / 2 - 40, 100, w / 2 + 40, 190), 10, fill=(230, 190, 80), outline=INK, width=6)
    for i in range(3):
        d.ellipse((140 + i * 90, 200, 200 + i * 90, 260), outline=(215, 170, 70), width=6)
    return shadowed(im, 14, (0, 10), 0.4)


CHEST = _chest()


def chest(t0, cx=320, cy=1420, sc=0.9):
    def fn(fr, t, _):
        k = min(1, (t - t0) / 0.4)
        im, pad = CHEST
        PS(fr, im, cx, cy, sc * (0.6 + 0.4 * ease_back(k)), "center", min(1, k * 3))
    return ("custom", t0, None, dict(fn=fn))


def _bread():
    r = 170
    im = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=(205, 140, 60, 255), outline=INK, width=8)
    d.ellipse((70, 70, 2 * r - 71, 2 * r - 71), fill=(235, 195, 120, 255), outline=(150, 95, 40), width=5)
    for i in range(8):
        a = i * math.pi / 4
        d.ellipse((r + 60 * math.cos(a) - 7, r + 60 * math.sin(a) - 7, r + 60 * math.cos(a) + 7, r + 60 * math.sin(a) + 7), fill=(120, 80, 40))
    return shadowed(im, 14, (0, 10), 0.4)


BREAD = _bread()


def _scarf():
    w, h = 560, 360
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(10, 20), (w - 10, 20), (w / 2, h - 10)], fill=(214, 40, 50, 255), outline=INK)
    d.line([(10, 20), (w - 10, 20), (w / 2, h - 10), (10, 20)], fill=INK, width=8)
    for i in range(6):
        x = 70 + i * 85
        d.ellipse((x - 16, 50, x + 16, 82), fill=(255, 210, 80))
    for i in range(14):                                       # fringe
        x = 20 + i * (w - 40) / 13
        d.line((x, 20, x - 6, 0), fill=(214, 40, 50), width=6)
    return shadowed(im, 14, (0, 10), 0.4)


SCARF = _scarf()


def prop(im_pad, t0, cx, cy, sc=1.0, bob=True):
    def fn(fr, t, _):
        k = min(1, (t - t0) / 0.4)
        im, pad = im_pad
        s = sc * (0.6 + 0.4 * ease_back(k)) * (1 + (0.03 * math.sin(t * 4) if bob else 0))
        PS(fr, im, cx, cy, s, "center", min(1, k * 3))
    return ("custom", t0, None, dict(fn=fn))


def hearts(t0, cx=540, cy=760):
    def fn(fr, t, _):
        d = ImageDraw.Draw(fr)
        for i in range(9):
            q = ((t - t0) * 0.55 + i / 9) % 1
            x = cx + 380 * math.sin(i * 2.3) * (0.5 + q * 0.5)
            y = cy + 200 - q * 520
            r = 22 + 8 * math.sin(i)
            a = int(255 * (1 - q))
            col = (230, 50, 90, a)
            d.ellipse((x - r, y - r, x, y), fill=col)
            d.ellipse((x, y - r, x + r, y), fill=col)
            d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=col)
    return ("custom", t0, None, dict(fn=fn))


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


lib.TOTAL = 43.3
lib.LINES = auto_lines("m1.json")
lib.SHOTS = [
    (0.0, 3.0, NIGHT, [call(0.0, "ring", cx=300, cy=930, sc=0.95), ch("qay_shock", 0.0, 790, y=1720, s=0.9),
                       ui(big_banner(["«KAMPIR, TEZROQ!", "PULNI OL!»"], bg=RED, hl=1, size=90, rot=-3), 0.05, 540, 160)], None, "shake"),
    (3.0, 6.42, NIGHTB, [clone(3.0),
                         ui(big_banner(["BUVANING OVOZI..."], bg=WHT, fg=(20, 20, 20), size=80, rot=2), 3.05, 540, 170),
                         ui(big_banner(["LEKIN BU BUVA", "EMAS EDI!"], bg=RED, hl=1, size=84, rot=-3), 5.1, 540, 1440)], None, "punch"),
    (6.42, 8.0, BZ, [ch("buva_joy", 6.42, 540, y=1720, s=1.0),
                     ui(big_banner(["BUVA ESA", "BOZORDA EDI"], bg=YEL, fg=(20, 20, 20), size=90, rot=3), 6.45, 540, 170)], None, "slowzoom"),
    (8.0, 11.09, NIGHT, [call(8.0, "ring", cx=300, cy=930, sc=0.95), ch("qay_shock", 8.0, 790, y=1720, s=0.9),
                         ui(big_banner(["«HAMYONIMNI", "O'G'IRLATDIM!»"], bg=BLK, size=84, rot=-2), 8.05, 540, 150),
                         ui(pill("«PULNI YIGITGA BER!»", RED), 9.9, 540, 420)], None, "punch"),
    (11.09, 12.37, NIGHT, [chest(11.09, cx=310, cy=1440, sc=0.95), ch("qay_look", 11.09, 800, y=1720, s=0.9),
                           ui(big_banner(["BUVI SANDIQNI", "OCHDI..."], bg=BLK, size=88, rot=-2), 11.12, 540, 170)], None, "slowzoom"),
    (12.37, 18.71, BG, [ch("jasur", 12.37, 300, y=1720, s=0.9), ch("qay_look", 12.37, 800, y=1720, s=0.9),
                        ui(pill("KECHA...", (60, 70, 140)), 12.4, 540, 140),
                        ui(big_banner(["«AI HAR QANDAY OVOZNI", "KO'CHIRA OLADI!»"], bg=WHT, fg=(20, 20, 20), size=72, rot=2), 14.4, 540, 250),
                        ui(pill("«MAXFIY SO'Z KERAK!»", GRN, size=64), 17.2, 540, 540)], None, "slowzoom"),
    (18.71, 20.67, NIGHT, [call(18.71, "ring", cx=300, cy=930, sc=0.95), ch("qay_look", 18.71, 790, y=1720, s=0.9),
                           ui(big_banner(["«MAXFIY SO'ZIMIZ", "NIMA?»"], bg=YEL, fg=(20, 20, 20), size=90, rot=3), 18.75, 540, 160)], None, "punch"),
    (20.67, 22.96, NIGHTB, [call(20.67, "ended", cx=300, cy=930, sc=0.95), ch("qay_shock", 20.67, 790, y=1720, s=0.9),
                            ui(big_banner(["TELEFON JIM...", "VA UZILDI!"], bg=RED, hl=1, size=88, rot=-3), 20.7, 540, 160)], None, "shake"),
    (22.96, 27.6, BG, [ch("buva_joy", 22.96, 320, y=1720, s=0.9), prop(BREAD, 23.3, 320, 1180, 0.75), ch("qay_look", 22.96, 800, y=1720, s=0.9),
                       ui(big_banner(["HAQIQIY BUVA", "KELDI!"], bg=GRN, size=90, rot=-3), 23.0, 540, 160),
                       ui(pill("«MAXFIY SO'Z?»", BLK, size=64), 26.0, 540, 440)], None, None),
    (27.6, 29.48, BG, [ch("buva_joy", 27.6, 540, y=1760, s=1.0), prop(SCARF, 28.6, 540, 1500, 0.9),
                       ui(big_banner(["«QIZIL RO'MOL»"], bg=RED, size=96, rot=3), 28.6, 540, 190)], None, "punch"),
    (29.48, 31.56, BG, [hearts(29.48), ch("buva_joy", 29.48, 380, y=1720, s=0.92), ch("qay_win", 29.48, 720, y=1720, s=0.92),
                        ui(big_banner(["BUVI YIG'LAB", "YUBORDI..."], bg=BLK, size=88, rot=-2), 29.52, 540, 160)], None, "slowzoom"),
    (31.56, 35.63, BGB, [ch("buva_joy", 31.56, 300, y=1720, s=0.78), ch("qay_win", 31.56, 790, y=1720, s=0.78),
                         ui(big_banner(["OVOZNI MASHINA", "KO'CHIRADI..."], bg=WHT, fg=(20, 20, 20), size=80, rot=-2), 31.6, 540, 150),
                         ui(big_banner(["SIRNI ESA —", "FAQAT YURAK!"], bg=RED, hl=1, size=82, rot=3), 33.4, 540, 420)], "talk", None),
    (35.63, 38.44, BGB, [ch("qay_look", 35.63, 280, y=1720, s=0.72), ch("jasur", 35.63, 810, y=1720, s=0.72),
                         ui(big_banner(["OILANGIZDA MAXFIY", "SO'Z BORMI?"], bg=YEL, fg=(20, 20, 20), size=80, rot=-3), 35.68, 540, 170),
                         ui(pill("IZOHDA YOZING!", GRN), 37.3, 540, 470)], "talk", "punch"),
    (38.44, lib.TOTAL, BGB, [ui(big_banner(["YANGI HIKOYA", "ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 38.5, 540, 190),
                             follow(39.4)], "talk", "punch"),
]

if __name__ == "__main__":
    lib.run("/home/claude/work/reels/2026-12-10_buva_maxfiy_1_silent.mp4", sys.argv)
