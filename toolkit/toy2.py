"""'Buva va sun'iy intellekt' — 2026-12-08 evening, 2-QISM: 50 yillik to'y videosi (ending).
Morning 1-qism: Jasur turned the only torn wedding photo into an AI film from buva's words; buvi stood up: «Bu men emasman!»
Ending: «Men hech qachon bunchalik chiroyli bo'lmaganman» — Jasur gave the AI only buva's words; buva: «Sen men uchun ellik yil
shunday bo'lgansan»; the red ro'mol from the sandiq. Usage: python3 toy2.py [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import math
import numpy as np
import lib
from lib import *
from engine import paste_scaled as PS

lib.set_latin_chrome()
ROOM = img("bg_room").convert("RGBA")
ROOMB = ROOM.filter(ImageFilter.GaussianBlur(14)); ROOMB.alpha_composite(Image.new("RGBA", ROOM.size, (20, 16, 12, 90)))
BADGE = part_badge(2)
BLK = (15, 15, 15)
WHT = (255, 255, 255)
INK = (40, 30, 20)
REDR = (200, 30, 40)


def _red_kelin():
    """Young buvi: kelin sticker with the pink ro'mol recoloured red (the «qizil ro'mol» from 1-qism)."""
    a = np.asarray(img("kelin_happy").convert("RGBA")).astype(np.int16).copy()
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (r > 190) & (b > 120) & (g < 175) & (r - g > 50) & (a[..., 3] > 0)
    a[..., 0][m] = 205; a[..., 1][m] = (g[m] * 0.25).astype(np.int16); a[..., 2][m] = (b[m] * 0.25).astype(np.int16)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")


def _screen(sepia):
    sw, sh = 760, 470
    im = Image.new("RGBA", (sw, sh), (0, 0, 0, 255))
    d = ImageDraw.Draw(im)
    for y in range(sh):                                   # sunset sky over the old well
        k = y / sh
        d.line((0, y, sw, y), fill=(int(250 - 40 * k), int(190 - 70 * k), int(120 - 40 * k)))
    d.rectangle((0, 360, sw, sh), fill=(120, 150, 70))
    d.rounded_rectangle((60, 250, 200, 370), 10, fill=(150, 120, 90), outline=INK, width=5)   # quduq
    d.rectangle((50, 230, 210, 256), fill=(110, 80, 55))
    d.line((80, 230, 80, 150), fill=(90, 60, 40), width=8); d.line((180, 230, 180, 150), fill=(90, 60, 40), width=8)
    d.line((70, 150, 190, 150), fill=(90, 60, 40), width=10)
    PS(im, img("anvar_h"), 330, sh + 40, 0.46, "bottom")
    PS(im, _red_kelin(), 560, sh + 40, 0.44, "bottom")
    if sepia:
        g = im.convert("L")
        im = Image.merge("RGB", (g.point(lambda v: min(255, v * 1.08 + 20)), g.point(lambda v: v * 0.92 + 10), g.point(lambda v: v * 0.7))).convert("RGBA")
        # keep the ro'mol red even in the old film
        a = np.asarray(_screen(False)).astype(np.int16)
        m = (a[..., 0] > 170) & (a[..., 1] < 80) & (a[..., 2] < 80)
        s = np.asarray(im).copy(); s[m] = a[m].astype(np.uint8)
        im = Image.fromarray(s, "RGBA")
    d = ImageDraw.Draw(im)
    d.text((sw - 150, 20), "1976", font=font(44, 900, 90), fill=(255, 245, 220))
    vig = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(vig).ellipse((-120, -90, sw + 120, sh + 90), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(50))
    dark = Image.new("RGBA", (sw, sh), (20, 10, 0, 255)); dark.putalpha(Image.eval(vig, lambda v: 170 - v * 170 // 255))
    im.alpha_composite(dark)
    return im


SCR = {True: _screen(True), False: _screen(False)}


def _tv(sepia):
    s = SCR[sepia]
    tw, th = s.width + 80, s.height + 80
    im = Image.new("RGBA", (tw, th + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, tw - 1, th - 1), 40, fill=(30, 30, 34, 255), outline=(10, 10, 10), width=6)
    im.alpha_composite(s, (40, 40))
    d.rectangle((tw / 2 - 120, th, tw / 2 + 120, th + 40), fill=(30, 30, 34, 255))
    d.rounded_rectangle((tw / 2 - 220, th + 36, tw / 2 + 220, th + 58), 10, fill=(30, 30, 34, 255))
    return shadowed(im, 16, (0, 10), 0.45)


TV = {True: _tv(True), False: _tv(False)}


def tv(t0, sepia=True, cy=640, sc=0.9):
    def fn(fr, t, _):
        k = min(1, (t - t0) / 0.35)
        im, pad = TV[sepia]
        PS(fr, im, 540, cy, sc * (0.85 + 0.15 * ease_back(k)) * (1 + 0.006 * math.sin(t * 4)), "center", min(1, k * 3))
        # flickering glow
        if int(t * 12) % 7 == 0:
            ImageDraw.Draw(fr).rectangle((0, 0, 0, 0))
    return ("custom", t0, None, dict(fn=fn))


def _scarf():
    w, h = 420, 300
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(10, 20), (w - 10, 20), (w / 2, h - 10)], fill=REDR + (255,), outline=INK)
    d.line((10, 20, w - 10, 20), fill=INK, width=6)
    for x in range(40, w - 30, 46):
        for y in range(48, h - 40, 46):
            if abs(x - w / 2) < (h - 10 - y) * (w / 2 - 10) / (h - 30) - 18:
                d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 225, 120))
    for x in range(20, w - 10, 22):
        d.line((x, 20, x - 4, 4), fill=(255, 210, 80), width=4)
    return shadowed(im, 14, (0, 10), 0.4)


SCARF = _scarf()


def scarf(t0, cx=540, cy=700):
    def fn(fr, t, _):
        k = min(1, (t - t0) / 0.4)
        im, pad = SCARF
        rot = 5 * math.sin((t - t0) * 2.4)
        PS(fr, im.rotate(rot, resample=Image.BICUBIC, expand=False), cx, cy, 0.5 + 0.5 * ease_back(k), "center", min(1, k * 3))
        d = ImageDraw.Draw(fr)
        for i in range(6):                                 # sparkles
            a = (t - t0) * 1.6 + i * 1.05
            x, y = cx + 250 * math.cos(a), cy + 150 * math.sin(a)
            r = 10 + 6 * math.sin(t * 6 + i)
            d.polygon([(x, y - r * 2), (x + r * 0.5, y), (x, y + r * 2), (x - r * 0.5, y)], fill=(255, 225, 90))
            d.polygon([(x - r * 2, y), (x, y + r * 0.5), (x + r * 2, y), (x, y - r * 0.5)], fill=(255, 225, 90))
    return ("custom", t0, None, dict(fn=fn))


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


lib.TOTAL = 44.1
lib.LINES = auto_lines("y2.json")
lib.SHOTS = [
    (0.0, 2.95, ROOM, [tv(0.0), ch("qay_shock", 0.0, 290, y=1760, s=0.72), ch("jasur", 0.0, 800, y=1760, s=0.7), BADGE,
                       ui(big_banner(["YUBILEY KUNI", "EKRANDA..."], bg=YEL, fg=(20, 20, 20), size=80, rot=-3), 0.05, 540, 130)], None, "punch"),
    (2.95, 4.6, ROOM, [ch("qay_shock", 2.95, 540, y=1720, s=1.0), BADGE,
                       ui(big_banner(["«BU MEN", "EMASMAN!»"], bg=RED, hl=1, size=110, rot=-3), 2.97, 540, 190)], None, "shake"),
    (4.6, 7.45, ROOM, [tv(4.6), ch("qay_shock", 4.6, 290, y=1760, s=0.72), ch("jasur", 4.6, 800, y=1760, s=0.7), BADGE,
                       ui(big_banner(["HAMMA JIM QOLDI..."], bg=BLK, size=80, rot=-2), 4.65, 540, 150)], None, "slowzoom"),
    (7.45, 10.0, ROOM, [ch("jasur", 7.45, 540, y=1720, s=1.0), BADGE,
                        ui(big_banner(["«SUN'IY INTELLEKT", "XATO QILDIMI?»"], bg=WHT, fg=(20, 20, 20), size=80, rot=3), 7.5, 540, 190)], None, "punch"),
    (10.0, 14.5, ROOM, [ch("qay_look", 10.0, 540, y=1720, s=1.0), BADGE,
                        ui(pill("«YO'Q, BOLAM...»", BLK), 10.05, 540, 170, t1=11.25),
                        ui(big_banner(["«MEN HECH QACHON", "BUNCHALIK CHIROYLI", "BO'LMAGANMAN!»"], bg=YEL, fg=(20, 20, 20), size=74, rot=-3), 11.25, 540, 150)], None, "slowzoom"),
    (14.5, 19.3, ROOM, [tv(14.5), ch("buva_joy", 14.5, 290, y=1760, s=0.7), ch("jasur", 14.5, 800, y=1760, s=0.7), BADGE,
                        ui(pill("JASUR SEKIN AYTDI...", BLK), 14.55, 540, 150, t1=16.45),
                        ui(big_banner(["«MEN FAQAT BUVAMNING", "SO'ZLARINI BERDIM»"], bg=GRN, size=70, rot=2), 16.45, 540, 110),
                        ui(pill("QUDUQ BOSHI · QIZIL RO'MOL", RED, size=48), 17.6, 540, 900)], None, None),
    (19.3, 24.1, ROOM, [ch("qay_look", 19.3, 300, y=1740, s=0.8), ch("buva_joy", 19.3, 790, y=1740, s=0.8), BADGE,
                        ui(pill("BUVI BUVAGA QARADI...", BLK), 19.35, 540, 200, t1=20.9),
                        ui(big_banner(["«SEN MEN UCHUN", "ELLIK YIL SHUNDAY", "BO'LGANSAN»"], bg=RED, hl=1, size=76, rot=-3), 20.9, 540, 150)], None, "slowzoom"),
    (24.1, 29.05, ROOM, [ch("qay_win", 24.1, 300, y=1740, s=0.8), ch("buva_joy", 24.1, 790, y=1740, s=0.8), scarf(24.6, 540, 640), BADGE,
                         ui(pill("SANDIQDAN — O'SHA QIZIL RO'MOL!", RED, size=52), 24.15, 540, 160, t1=27.3),
                         ui(big_banner(["BUVA UNING QO'LINI", "USHLADI..."], bg=BLK, size=74, rot=2), 27.3, 540, 140)], None, None),
    (29.05, 31.3, ROOM, [tv(29.05, sepia=False), ch("qay_win", 29.05, 200, y=1700, s=0.7), ch("buva_joy", 29.05, 540, y=1710, s=0.72),
                         ch("jasur", 29.05, 880, y=1700, s=0.68), BADGE,
                         ui(big_banner(["BUTUN XONA", "QARSAK CHALDI!"], bg=GRN, size=84, rot=-3), 29.1, 540, 120)], None, "punch"),
    (31.3, 36.5, ROOMB, [ch("buva_joy", 31.3, 300, y=1720, s=0.78), BADGE,
                         ui(big_banner(["SUN'IY INTELLEKT", "RASMNI CHIZDI..."], bg=BLK, size=78, rot=-2), 31.35, 540, 160),
                         ui(big_banner(["JONLANTIRGAN ESA —", "BUVANING MUHABBATI!"], bg=RED, hl=1, size=70, rot=2), 33.4, 540, 420)], "talk", "punch"),
    (36.5, 39.05, ROOMB, [ch("qay_win", 36.5, 300, y=1720, s=0.78), BADGE,
                          ui(big_banner(["SIZNI KIM SHUNDAY", "ESLAYDI?"], bg=RED, hl=1, size=84, rot=-3), 36.55, 540, 170),
                          ui(pill("IZOHDA YOZING!", GRN), 38.1, 540, 500)], "talk", "punch"),
    (39.05, lib.TOTAL, ROOMB, [BADGE,
                               ui(big_banner(["YANGI HIKOYA", "ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 39.1, 540, 170),
                               follow(39.9)], "talk", "punch"),
]

if __name__ == "__main__":
    lib.run("/home/claude/work/reels/2026-12-08_buva_toy_2_silent.mp4", sys.argv)
