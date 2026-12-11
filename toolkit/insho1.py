"""'Buva va sun'iy intellekt' — 2026-12-11 evening, standalone (no morning part today; content plan day 8
«O'qituvchi butun sinf oldida: «Buni sen yozmagansan!»»): Jasur «Mening qahramonim» inshosini ChatGPT'ga yozdirdi
(«Bobom — urush qahramoni, uch tilni biladi»); domla: «Buvangning ismi nima?» — Jasur jim, guruh kuldi; kechasi
buvasiga qo'ng'iroq qildi, buva tun bo'yi gapirdi (40 yil usta, qizil ro'mol); ertasi kuni o'z so'zlari bilan
o'qidi — «Mana bu haqiqiy insho. Besh!». Voice sped up x1.17 in the mix, so i1.json timings are already scaled.
Usage: python3 insho1.py [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import math
import lib
from lib import *
from engine import paste_scaled as PS

lib.set_latin_chrome()
SINF = img("bg_sinf").convert("RGBA")
SINFB = SINF.filter(ImageFilter.GaussianBlur(14)); SINFB.alpha_composite(Image.new("RGBA", SINF.size, (20, 16, 12, 90)))
NIGHT = BG.copy(); NIGHT.alpha_composite(Image.new("RGBA", BG.size, (10, 18, 50, 150)))
HV = img("bg_hovli").convert("RGBA")
SEP = Image.blend(HV.convert("RGB"), HV.convert("L").convert("RGB"), 0.55).convert("RGBA")
SEP.alpha_composite(Image.new("RGBA", HV.size, (120, 80, 30, 50)))
BLK = (15, 15, 15)
WHT = (255, 255, 255)
INK = (40, 30, 20)


def _essay(lines, col, stamp=None):
    w, h = 820, 180 + 100 * len(lines)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(253, 250, 240, 255), outline=(190, 170, 130, 255), width=6)
    d.line((90, 0, 90, h), fill=(230, 120, 120), width=4)
    f0 = font(48, 900, 90)
    d.text((120, 40), "INSHO: «Mening qahramonim»", font=f0, fill=(30, 30, 30))
    f = font(52, 600, 85)
    for i, s in enumerate(lines):
        y = 150 + i * 100
        d.line((110, y + 75, w - 40, y + 75), fill=(200, 210, 230), width=2)
        d.text((120, y), s, font=f, fill=col)
    if stamp:
        st = Image.new("RGBA", (330, 150), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((5, 5, 324, 144), 20, outline=(214, 48, 49), width=12)
        ff = font(84, 900, 90)
        tw, th, b = text_size(stamp, ff)
        sd.text(((330 - tw) / 2 - b[0], (150 - th) / 2 - b[1]), stamp, font=ff, fill=(214, 48, 49))
        st = st.rotate(14, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(st, (w - st.width - 20, h - st.height - 10))
    return shadowed(im.rotate(-2, resample=Image.BICUBIC, expand=True), 14, (0, 10), 0.35)


ESSAY_AI = _essay(["«Bobom — urush qahramoni,", "uch tilni biladi,", "butun dunyoni kezgan...»"], (40, 60, 120), "AI?!")
ESSAY_ME = _essay(["Buvam 40 yil mahallaga", "eshik yasagan. U buvimni", "qizil ro'molidan tanigan..."], (30, 30, 30))


def _grade():
    r = 150
    im = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=(255, 255, 255, 255), outline=(214, 48, 49), width=16)
    f = font(220, 900, 100)
    tw, th, b = text_size("5", f)
    d.text((r - tw / 2 - b[0], r - th / 2 - b[1]), "5", font=f, fill=(214, 48, 49))
    return shadowed(im, 14, (0, 10), 0.4)


GRADE = _grade()


def _scarf():
    w, h = 460, 300
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(10, 20), (w - 10, 20), (w / 2, h - 10)], fill=(214, 40, 50, 255))
    d.line([(10, 20), (w - 10, 20), (w / 2, h - 10), (10, 20)], fill=INK, width=8)
    for i in range(5):
        x = 70 + i * 80
        d.ellipse((x - 14, 46, x + 14, 74), fill=(255, 210, 80))
    return shadowed(im, 14, (0, 10), 0.4)


SCARF = _scarf()


def prop(im_pad, t0, cx, cy, sc=1.0, bob=True, slam=False):
    def fn(fr, t, _):
        k = min(1, (t - t0) / (0.25 if slam else 0.4))
        im, pad = im_pad
        if slam:
            s = sc * (1.8 - 0.8 * k)
        else:
            s = sc * (0.6 + 0.4 * ease_back(k)) * (1 + (0.02 * math.sin(t * 4) if bob else 0))
        PS(fr, im, cx, cy, s, "center", min(1, k * 3))
    return ("custom", t0, None, dict(fn=fn))


def laugh(t0):
    def fn(fr, t, _):
        f = font(70, 900, 90)
        d = ImageDraw.Draw(fr)
        for i, (x, y) in enumerate(((150, 1150), (900, 1080), (230, 1350), (850, 1320), (540, 1180))):
            if t < t0 + i * 0.18:
                continue
            dy = 10 * math.sin(t * 14 + i)
            d.text((x - 90, y + dy), "HA-HA!", font=f, fill=(214, 48, 49), stroke_width=6, stroke_fill=WHT)
    return ("custom", t0, None, dict(fn=fn))


def hearts(t0, cx=540, cy=760):
    def fn(fr, t, _):
        d = ImageDraw.Draw(fr)
        for i in range(9):
            q = ((t - t0) * 0.55 + i / 9) % 1
            x = cx + 380 * math.sin(i * 2.3) * (0.5 + q * 0.5)
            y = cy + 200 - q * 520
            r = 22 + 8 * math.sin(i)
            col = (230, 50, 90, int(255 * (1 - q)))
            d.ellipse((x - r, y - r, x, y), fill=col)
            d.ellipse((x, y - r, x + r, y), fill=col)
            d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=col)
    return ("custom", t0, None, dict(fn=fn))


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


lib.TOTAL = 44.6
lib.LINES = auto_lines("i1.json")
lib.SHOTS = [
    (0.0, 1.75, SINF, [ch("opa_look", 0.0, 540, y=1720, s=1.0), prop(ESSAY_AI, 0.1, 540, 1470, 0.75, slam=True),
                       ui(big_banner(["«BUNI SEN", "YOZMAGANSAN!»"], bg=RED, hl=1, size=100, rot=-3), 0.05, 540, 150)], None, "shake"),
    (1.75, 6.19, SINF, [ch("opa_look", 1.75, 290, y=1720, s=0.88), ch("jasur", 1.75, 800, y=1720, s=0.88),
                        ui(big_banner(["BUTUN GURUH", "OLDIDA!"], bg=BLK, size=90, rot=-2), 1.8, 540, 150),
                        ui(pill("MAVZU: «MENING QAHRAMONIM»", (60, 70, 140)), 4.5, 540, 430)], None, "punch"),
    (6.19, 8.88, BG, [ch("jasur", 6.19, 540, y=1720, s=1.0),
                      ui(big_banner(["INSHONI ChatGPT", "YOZIB BERDI"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 6.25, 540, 170)], None, "slowzoom"),
    (8.88, 12.04, BGB, [prop(ESSAY_AI, 8.9, 540, 900, 1.05),
                        ui(big_banner(["CHIROYLI...", "LEKIN TO'QIB CHIQARILGAN!"], bg=RED, hl=1, size=72, rot=-2), 10.4, 540, 170)], None, None),
    (12.04, 15.17, SINF, [ch("opa_look", 12.04, 540, y=1740, s=1.05),
                          ui(big_banner(["«BUVANGNING", "ISMI NIMA?»"], bg=YEL, fg=(20, 20, 20), size=96, rot=3), 12.1, 540, 170),
                          ui(pill("«BITTA HAQIQIY GAP AYT!»", BLK, size=62), 13.9, 540, 470)], None, "punch"),
    (15.17, 17.37, SINF, [ch("jasur", 15.17, 540, y=1720, s=1.0), laugh(16.2),
                          ui(big_banner(["JASUR JIM QOLDI..."], bg=BLK, size=88, rot=-2), 15.2, 540, 170)], None, "shake"),
    (17.37, 21.66, NIGHT, [ch("jasur", 17.37, 290, y=1720, s=0.85), ch("buva_phone", 17.37, 800, y=1720, s=0.85),
                           ui(pill("O'SHA KECHASI...", (60, 70, 140)), 17.4, 540, 140),
                           ui(big_banner(["«BUVA, SIZ YOSHLIGINGIZDA", "KIM BO'LGANSIZ?»"], bg=WHT, fg=(20, 20, 20), size=66, rot=2), 19.4, 540, 270)], None, "slowzoom"),
    (21.66, 25.98, SEP, [ch("buva_joy", 21.66, 540, y=1720, s=1.0), prop(SCARF, 24.76, 830, 1150, 0.75),
                         ui(pill("BUVA TUN BO'YI GAPIRDI...", BLK), 21.7, 540, 140),
                         ui(big_banner(["40 YIL — MAHALLA", "USTASI"], bg=YEL, fg=(20, 20, 20), size=84, rot=-2), 23.3, 540, 290),
                         ui(pill("QIZIL RO'MOLLI QIZ...", RED, size=62), 24.76, 540, 560)], None, "slowzoom"),
    (25.98, 31.48, SINF, [ch("jasur", 25.98, 290, y=1760, s=0.82), ch("opa_look", 25.98, 820, y=1760, s=0.82), prop(ESSAY_ME, 26.3, 540, 500, 0.72),
                          ui(big_banner(["ERTASI KUNI —", "O'Z SO'ZLARI BILAN"], bg=GRN, size=78, rot=-2), 26.0, 540, 110),
                          ui(pill("GURUH JIM...", BLK), 29.27, 540, 800)], None, "slowzoom"),
    (31.48, 33.65, SINF, [hearts(31.5), ch("opa_win", 31.48, 330, y=1720, s=0.9), ch("jasur", 31.48, 790, y=1720, s=0.9),
                          prop(GRADE, 32.95, 540, 820, 0.95, slam=True),
                          ui(big_banner(["«MANA BU —", "HAQIQIY INSHO!»"], bg=GRN, size=90, rot=3), 31.5, 540, 150)], None, "punch"),
    (33.65, 37.61, BGB, [ch("buva_joy", 33.65, 300, y=1720, s=0.78), ch("jasur", 33.65, 790, y=1720, s=0.78),
                         ui(big_banner(["AI YOZISHGA", "YORDAM BERADI..."], bg=WHT, fg=(20, 20, 20), size=80, rot=-2), 33.7, 540, 150),
                         ui(big_banner(["HIKOYANG ESA —", "FAQAT SENIKI!"], bg=RED, hl=1, size=82, rot=3), 35.4, 540, 420)], "talk", None),
    (37.61, 40.28, BGB, [ch("opa_look", 37.61, 280, y=1720, s=0.72), ch("jasur", 37.61, 810, y=1720, s=0.72),
                         ui(big_banner(["BOLA AI ISHLATSA —", "TO'G'RIMI?"], bg=YEL, fg=(20, 20, 20), size=80, rot=-3), 37.66, 540, 170),
                         ui(pill("IZOHDA YOZING!", GRN), 39.5, 540, 470)], "talk", "punch"),
    (40.28, lib.TOTAL, BGB, [ui(big_banner(["YANGI HIKOYA", "ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 40.33, 540, 190),
                             follow(41.0)], "talk", "punch"),
]

if __name__ == "__main__":
    lib.run("/home/claude/work/reels/2026-12-11_buva_insho_1_silent.mp4", sys.argv)
