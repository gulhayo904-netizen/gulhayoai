"""'Buva va sun'iy intellekt' — 2026-12-09 evening, standalone (no morning part today; content plan day 6
«Usta AI'ga ishonib, mijozdan 2 baravar ko'p so'radi»): Buva — 40 yillik mahalla ustasi — ChatGPT'ning shahar narxiga
ishonib, beva qo'shni xoladan ikki baravar so'radi; kechasi uxlay olmadi, ertalab eshikni tuzatib, pulni qaytardi.
Voice sped up x1.12 in the mix, so u1.json timings are already scaled. Usage: python3 usta1.py [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import math
import lib
from lib import *
from engine import paste_scaled as PS

lib.set_latin_chrome()
HV = img("bg_hovli").convert("RGBA")
HVB = HV.filter(ImageFilter.GaussianBlur(14)); HVB.alpha_composite(Image.new("RGBA", HV.size, (20, 16, 12, 90)))
NIGHT = BG.copy(); NIGHT.alpha_composite(Image.new("RGBA", BG.size, (10, 18, 50, 150)))
NIGHTB = BG.filter(ImageFilter.GaussianBlur(14)); NIGHTB.alpha_composite(Image.new("RGBA", BG.size, (10, 18, 50, 170)))
BLK = (15, 15, 15)
WHT = (255, 255, 255)
INK = (40, 30, 20)


# ---------------------------------------------------------------- props
def _door():
    w, h = 380, 620
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=(150, 98, 52, 255), outline=INK, width=8)
    for (x0, y0, x1, y1) in [(36, 36, w - 36, 270), (36, 310, w - 36, h - 36)]:
        d.rounded_rectangle((x0, y0, x1, y1), 10, fill=(170, 116, 64, 255), outline=(95, 60, 30), width=6)
        for i in range(4):                                  # carved lines
            yy = y0 + 30 + i * (y1 - y0 - 60) / 3
            d.line((x0 + 30, yy, x1 - 30, yy), fill=(140, 92, 48), width=4)
    d.ellipse((w - 80, h / 2 - 22, w - 36, h / 2 + 22), fill=(230, 190, 80), outline=INK, width=5)
    return shadowed(im, 14, (0, 10), 0.4)


DOOR = _door()


def door(t0, t_fix=None, cx=540, cy=760, sc=1.0):
    """Crooked door; from t_fix it swings straight with sparkles."""
    def fn(fr, t, _):
        k = min(1, (t - t0) / 0.35)
        ang = 11.0
        if t_fix is not None and t >= t_fix:
            q = min(1, (t - t_fix) / 0.9)
            ang = 11.0 * (1 - ease_back(q)) if q < 1 else 0.0
        else:
            ang += 1.5 * math.sin(t * 5)
        im, pad = DOOR
        PS(fr, im.rotate(ang, resample=Image.BICUBIC, expand=True), cx, cy, sc * (0.6 + 0.4 * ease_back(k)), "center", min(1, k * 3))
        if t_fix is not None and t >= t_fix:
            d = ImageDraw.Draw(fr)
            for i in range(7):
                a = (t - t_fix) * 1.8 + i * 0.9
                x, y = cx + 300 * sc * math.cos(a), cy + 360 * sc * math.sin(a)
                r = 11 + 6 * math.sin(t * 7 + i)
                d.polygon([(x, y - r * 2), (x + r * 0.5, y), (x, y + r * 2), (x - r * 0.5, y)], fill=(255, 225, 90))
                d.polygon([(x - r * 2, y), (x, y + r * 0.5), (x + r * 2, y), (x, y - r * 0.5)], fill=(255, 225, 90))
    return ("custom", t0, None, dict(fn=fn))


def _envelope():
    w, h = 440, 280
    im = Image.new("RGBA", (w, h + 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, off in enumerate((-40, 0, 40)):                   # banknotes sticking out
        d.rounded_rectangle((70 + off, 10 + i * 8, 370 + off, 170 + i * 8), 10, fill=(120, 190, 120, 255), outline=(40, 100, 50), width=5)
        d.ellipse((190 + off, 50 + i * 8, 250 + off, 110 + i * 8), outline=(40, 100, 50), width=5)
    d.rounded_rectangle((0, 90, w - 1, h + 89), 18, fill=(245, 232, 200, 255), outline=INK, width=6)
    d.polygon([(0, 90), (w / 2, 230), (w - 1, 90)], outline=INK, fill=(232, 214, 175, 255))
    d.line((0, 90, w / 2, 230, w - 1, 90), fill=INK, width=6)
    return shadowed(im, 14, (0, 10), 0.4)


ENV = _envelope()


def envelope(t0, cx=540, cy=780):
    def fn(fr, t, _):
        k = min(1, (t - t0) / 0.45)
        im, pad = ENV
        PS(fr, im, cx, cy - 260 * (1 - ease_back(k)), 0.9 + 0.03 * math.sin(t * 4), "center", min(1, k * 3))
    return ("custom", t0, None, dict(fn=fn))


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


lib.TOTAL = 45.2
lib.LINES = auto_lines("u1.json")
CH = [(12.45, "me", ["Xolaning eshigini", "tuzatish qancha?"]),
      (14.0, "ai", ["Shahardagi do'kon", "narxlari bo'yicha:", "yangi eshik + ustaxona..."]),
      (15.6, "ai", ["Jami: mahalla narxidan", "2 BARAVAR qimmat"])]
lib.SHOTS = [
    (0.0, 4.25, HV, [ch("xola_shock", 0.0, 300, y=1720, s=0.86), ch("buva_shock", 0.0, 790, y=1720, s=0.86),
                     ui(big_banner(["«USTA AKA, INSOFINGIZ", "BORMI?!»"], bg=RED, hl=1, size=84, rot=-3), 0.05, 540, 170),
                     ui(pill("NARX — 2 BARAVAR!", BLK), 1.7, 540, 470)], None, "shake"),
    (4.25, 7.15, HV, [ch("buva_joy", 4.25, 540, y=1720, s=1.0),
                      ui(big_banner(["40 YIL — MAHALLA", "USTASI"], bg=YEL, fg=(20, 20, 20), size=90, rot=3), 4.3, 540, 190)], None, "slowzoom"),
    (7.15, 10.45, HV, [door(7.15, cx=300, cy=820, sc=0.85), ch("buva_phone", 7.15, 800, y=1720, s=0.86),
                       ui(big_banner(["BU SAFAR ESA...", "2 BARAVAR QIMMAT!"], bg=RED, hl=1, size=82, rot=-3), 7.4, 540, 150)], None, "punch"),
    (10.45, 12.35, HV, [ch("jasur", 10.45, 540, y=1720, s=1.0),
                        ui(big_banner(["«BUVA, NARXNI", "ChatGPT HISOBLASIN!»"], bg=WHT, fg=(20, 20, 20), size=78, rot=2), 10.5, 540, 190)], None, "punch"),
    (12.35, 17.4, BGB, [("phone", 12.35, None, dict(msgs=CH)), ch("buva_phone", 12.5, 930, y=1910, s=0.46)], None, None),
    (17.4, 21.0, HV, [ch("xola_look", 17.4, 540, y=1720, s=1.0),
                      ui(big_banner(["«ERIM O'TGANDAN BERI", "ESHIGIM QIYSHIQ...»"], bg=BLK, size=74, rot=-2), 17.45, 540, 170),
                      ui(pill("«PENSIYAMNI YIG'IB KELDIM»", RED), 19.4, 540, 460)], None, "slowzoom"),
    (21.0, 23.4, NIGHT, [ch("buva_sad", 21.0, 540, y=1720, s=1.02),
                         ui(big_banner(["BUVA JIM QOLDI..."], bg=BLK, size=88, rot=-2), 21.05, 540, 190),
                         ui(pill("KECHASI UXLAY OLMADI", (60, 70, 140)), 22.1, 540, 400)], None, "slowzoom"),
    (23.4, 26.0, HV, [door(23.4, cx=310, cy=820, sc=0.85), ch("buva_joy", 23.4, 800, y=1720, s=0.86),
                      ui(pill("ERTALAB...", BLK), 23.45, 540, 150),
                      ui(big_banner(["ASBOBLARINI OLIB", "XOLANING UYIGA BORDI"], bg=YEL, fg=(20, 20, 20), size=72, rot=3), 24.2, 540, 280)], None, None),
    (26.0, 27.65, HV, [door(25.0, t_fix=26.0, cx=540, cy=760, sc=1.0), ch("buva_joy", 26.0, 860, y=1760, s=0.62),
                       ui(big_banner(["ESHIKNI O'Z QO'LI", "BILAN TUZATDI!"], bg=GRN, size=78, rot=-3), 26.05, 540, 140)], None, "punch"),
    (27.65, 29.6, HV, [envelope(27.75, cx=540, cy=760), ch("xola_shock", 27.65, 270, y=1740, s=0.74), ch("buva_joy", 27.65, 820, y=1740, s=0.74),
                       ui(big_banner(["PULNI QAYTARIB", "BERDI!"], bg=RED, hl=1, size=88, rot=3), 27.7, 540, 140)], None, "punch"),
    (29.6, 33.05, HV, [ch("buva_joy", 29.6, 540, y=1720, s=1.0),
                       ui(big_banner(["«NARXNI MASHINA", "HISOBLAYDI...»"], bg=WHT, fg=(20, 20, 20), size=80, rot=-2), 29.65, 540, 150),
                       ui(big_banner(["«INSOFNI ESA — ODAM!»"], bg=RED, size=78, rot=3), 31.5, 540, 430)], None, "slowzoom"),
    (33.05, 37.0, HVB, [ch("xola_win", 33.05, 300, y=1720, s=0.8), ch("buva_joy", 33.05, 790, y=1720, s=0.8),
                        ui(big_banner(["SUN'IY INTELLEKT", "HISOBDA YORDAM BERADI"], bg=BLK, size=72, rot=-2), 33.1, 540, 150),
                        ui(big_banner(["QAROR — DOIM SIZNIKI!"], bg=YEL, fg=(20, 20, 20), size=78, rot=2), 35.1, 540, 430)], "talk", None),
    (37.0, 40.7, HVB, [ch("xola_look", 37.0, 260, y=1720, s=0.72), ch("buva_phone", 37.0, 820, y=1720, s=0.72),
                       ui(big_banner(["KIM HAQLI:", "USTAMI YOKI MIJOZMI?"], bg=RED, hl=0, size=80, rot=-3), 37.05, 540, 170),
                       ui(pill("IZOHDA YOZING!", GRN), 39.9, 540, 480)], "talk", "punch"),
    (40.7, lib.TOTAL, HVB, [ui(big_banner(["YANGI HIKOYA", "ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 40.75, 540, 190),
                            follow(41.6)], "talk", "punch"),
]

if __name__ == "__main__":
    lib.run("/home/claude/work/reels/2026-12-09_buva_usta_1_silent.mp4", sys.argv)
