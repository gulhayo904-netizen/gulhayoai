"""'Buva va sun'iy intellekt' — 2026-12-07 evening, standalone (no morning part; content plan day 4 «Bu kadr AI'dami?»):
Buvaga nabirasining «kasalxonadagi» soxta rasmi keldi. Voice sped up x1.22 in the mix, so s1.json timings are already scaled.
Usage: python3 soxta1.py [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import lib
from lib import *
from engine import paste_scaled as PS

lib.set_latin_chrome()
HV = img("bg_hovli").convert("RGBA")
HVB = HV.filter(ImageFilter.GaussianBlur(14)); HVB.alpha_composite(Image.new("RGBA", HV.size, (20, 16, 12, 90)))
ST = img("bg_street").convert("RGBA")
NIGHT = BG.copy(); NIGHT.alpha_composite(Image.new("RGBA", BG.size, (10, 18, 50, 150)))
NIGHTB = NIGHT.filter(ImageFilter.GaussianBlur(14)); NIGHTB.alpha_composite(Image.new("RGBA", BG.size, (0, 0, 0, 60)))
BLK = (15, 15, 15)
WHT = (255, 255, 255)
INK = (40, 30, 20)


# ---------------------------------------------------------------- the fake «hospital» photo
def _photo():
    pw, ph = 640, 760
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, pw, ph), fill=(196, 222, 232, 255))           # pale hospital wall
    d.rectangle((0, 560, pw, ph), fill=(150, 180, 190, 255))         # bed / floor
    # garbled wall sign
    d.rounded_rectangle((330, 40, 610, 150), 12, fill=(255, 255, 255, 255), outline=(60, 90, 110), width=4)
    d.text((350, 52), "SHIFXOANA", font=font(46, 900, 70), fill=(200, 40, 40))
    d.text((352, 104), "B0LNM 3-QAVT", font=font(34, 700, 80), fill=(60, 90, 110))
    # grandson with a bandage
    j = img("jasur").copy()
    jd = ImageDraw.Draw(j)
    jd.ellipse((140, 248, 268, 304), fill=(219, 158, 117, 255))      # hide the smile
    jd.arc((165, 278, 245, 318), 200, 340, fill=INK, width=7)       # sad mouth
    jd.rounded_rectangle((100, 108, 320, 160), 22, fill=(250, 250, 250, 255), outline=INK, width=5)
    jd.ellipse((245, 118, 275, 148), fill=(214, 48, 49, 255))        # blood spot
    PS(im, j, 230, 900, 0.78, "bottom")
    # the six-finger hand
    hx, hy = 470, 500
    sk = (232, 182, 140)
    d.rounded_rectangle((hx - 70, hy, hx + 80, hy + 150), 46, fill=sk, outline=INK, width=5)
    for i in range(6):
        x = hx - 64 + i * 26
        d.rounded_rectangle((x, hy - 70 - (i % 2) * 10, x + 22, hy + 30), 11, fill=sk, outline=INK, width=4)
    frame_ = Image.new("RGBA", (pw + 36, ph + 36), (255, 255, 255, 255))
    frame_.alpha_composite(im, (18, 18))
    return frame_


PHOTO = _photo()
PHOTO_SH, PHOTO_PAD = shadowed(PHOTO, 18, (0, 12), 0.45)


def _ring(fr, cx, cy, r, k, label, lx, ly):
    d = ImageDraw.Draw(fr)
    rr = r * (1.4 - 0.4 * min(1, k))
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(230, 30, 30), width=12)
    if k > 0.3:
        im, pad = banner(label, 50, (214, 48, 49), WHT, -3)
        fr.alpha_composite(im, (int(lx - im.width / 2), int(ly - pad)))


def photo_card(t_rings=None, y=300, sender=True):
    def fn(fr, t, t0):
        k = min(1, (t - t0) / 0.35)
        sc = 0.92 * (0.6 + 0.4 * ease_back(k))
        cx, cy = 540, y + PHOTO.height * 0.92 / 2
        if sender:
            im, pad = banner("Noma'lum raqam · 02:14", 40, (30, 30, 34), WHT, 0)
            fr.alpha_composite(im, (int(540 - im.width / 2), int(y - 110 - pad)))
        PS(fr, PHOTO_SH, cx, cy, sc, "center", min(1, k * 3))
        if t_rings and k >= 1:
            ox, oy = cx - PHOTO.width * 0.92 / 2, cy - PHOTO.height * 0.92 / 2
            s = 0.92
            if t >= t_rings[0]:   # six fingers
                _ring(fr, ox + (18 + 480) * s, oy + (18 + 480) * s, 135, (t - t_rings[0]) / 0.3, "6 BARMOQ!", 260, oy + 600 * s)
            if t >= t_rings[1]:   # garbled sign
                _ring(fr, ox + (18 + 470) * s, oy + (18 + 95) * s, 150, (t - t_rings[1]) / 0.3, "YOZUV BUZUQ!", 700, oy - 90)
    return ("custom", 0, None, dict(fn=fn))


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


def custom_at(L, t0):
    return (L[0], t0, L[2], L[3])


lib.TOTAL = 45.16
lib.LINES = auto_lines("s1.json")
CH2 = [(23.95, "me", ["Bu rasm haqiqiymi?"]),
       (23.95, "ai", ["Qo'lda 6 barmoq,", "yozuv buzuq — bu soxta", "rasm bo'lishi mumkin."]),
       (24.05, "ai", ["Avval nabirangizga", "o'zingiz qo'ng'iroq", "qiling!"])]
CH1 = [(15.6, "me", ["Bu rasm haqiqiymi?"]), (18.25, "ai", ["Qarang..."])]
lib.SHOTS = [
    (0.0, 2.95, NIGHT, [ch("buva_shock", 0.0, 540, y=1700, s=1.0),
                        ui(big_banner(["BUVA PENSIYASINI", "YUBORMOQCHI EDI!"], bg=RED, hl=1, size=92, rot=-3), 0.05, 540, 190),
                        ui(pill("1 SONIYA QOLDI...", BLK), 1.0, 540, 500)], None, "punch"),
    (2.95, 6.12, NIGHTB, [custom_at(photo_card(y=420, sender=False), 2.95),
                          ui(big_banner(["BU RASMNI SUN'IY", "INTELLEKT CHIZGAN!"], bg=YEL, fg=(20, 20, 20), size=80, rot=3), 3.6, 540, 160)], None, "shake"),
    (6.12, 9.75, NIGHTB, [custom_at(photo_card(y=330), 6.12),
                          ch("buva_phone", 6.3, 930, y=1950, s=0.5)], None, "slowzoom"),
    (9.75, 12.58, NIGHTB, [custom_at(photo_card(y=330), 9.0),
                           ui(big_banner(["«BUVA, AVARIYAGA", "TUSHDIM!»"], bg=RED, hl=1, size=84, rot=-3), 9.8, 540, 140),
                           ui(big_banner(["«DADAMGA AYTMANG!»"], bg=WHT, fg=(20, 20, 20), size=76, rot=2), 11.4, 540, 1080)], None, "shake"),
    (12.58, 15.02, NIGHT, [ch("buva_sad", 12.58, 540, y=1700, s=1.02),
                           ui(big_banner(["QO'LLARI TITRADI..."], bg=BLK, size=84, rot=-2), 12.6, 540, 200),
                           ui(pill("PENSIYA KARTASINI OLDI", RED), 13.9, 540, 380)], None, "shake"),
    (15.02, 19.45, NIGHTB, [("phone", 15.02, None, dict(msgs=CH1)), ch("buva_phone", 15.2, 950, y=1910, s=0.44),
                            ui(pill("LEKIN TO'XTADI!", GRN), 15.05, 540, 1130)], None, None),
    (19.45, 24.0, NIGHTB, [custom_at(photo_card(t_rings=(20.3, 21.6), y=360, sender=False), 19.45),
                           ui(big_banner(["SOXTA RASM!"], bg=RED, size=96, rot=-3), 22.5, 540, 1075)], None, None),
    (24.0, 26.23, NIGHTB, [("phone", 24.0, None, dict(msgs=CH2[1:])), ch("buva_phone", 24.1, 950, y=1910, s=0.44)], None, None),
    (26.23, 27.72, NIGHT, [ch("buva_phone", 26.23, 540, y=1700, s=1.02),
                           ui(big_banner(["JASURGA QO'NG'IROQ", "QILDI..."], bg=BLK, size=80, rot=-2), 26.3, 540, 190)], None, "slowzoom"),
    (27.72, 30.07, ST, [ch("jasur", 27.72, 540, y=1700, s=1.0),
                        ui(big_banner(["«BUVA, MEN", "SOG'-SALOMATMAN!»"], bg=GRN, size=84, rot=3), 27.8, 540, 190)], None, "punch"),
    (30.07, 31.28, NIGHT, [ch("buva_sad", 30.07, 540, y=1700, s=1.04),
                           ui(big_banner(["BUVA YIG'LAB", "YUBORDI..."], bg=BLK, size=88, rot=-2), 30.1, 540, 200)], None, "slowzoom"),
    (31.28, 34.10, HV, [ch("jasur", 31.4, 410, y=1700, s=0.86), ch("buva_joy", 31.28, 690, y=1690, s=0.86),
                        ui(pill("ERTASI KUNI...", BLK), 31.3, 540, 190),
                        ui(big_banner(["JASUR BUVASINI", "MAHKAM QUCHOQLADI!"], bg=YEL, fg=(20, 20, 20), size=80, rot=3), 32.3, 540, 330)], None, "punch"),
    (34.10, 38.43, HV, [ch("jasur", 34.1, 230, y=1700, s=0.72), ch("buva_joy", 34.1, 520, y=1690, s=0.8),
                        ui(big_banner(["SUN'IY INTELLEKT", "YOLG'ONNI TOPDI..."], bg=BLK, size=76, rot=-2), 34.15, 540, 180),
                        ui(big_banner(["HAQIQATNI BITTA", "QO'NG'IROQ AYTDI!"], bg=RED, hl=1, size=76, rot=2), 36.3, 540, 440)], "talk", None),
    (38.43, 40.72, HVB, [ch("buva_phone", 38.43, 300, y=1700, s=0.78),
                         ui(big_banner(["SIZGA HAM SHUNDAY", "XABAR KELGANMI?"], bg=RED, hl=1, size=78, rot=-3), 38.47, 540, 190),
                         ui(pill("IZOHDA YOZING!", GRN), 39.8, 540, 520)], "talk", "punch"),
    (40.72, lib.TOTAL, HVB, [ui(big_banner(["YANGI HIKOYA", "ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 40.75, 540, 190),
                             follow(41.6)], "talk", "punch"),
]

if __name__ == "__main__":
    lib.run("/home/claude/work/reels/2026-12-07_buva_soxta_1_silent.mp4", sys.argv)
