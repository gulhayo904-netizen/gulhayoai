"""'Buva va sun'iy intellekt' — 2026-12-13 evening, standalone (no morning part today; content plan day 10
«Келинлик кўйлаги ИИ видеода — салонга нима берди?» / «Тўйингизга ИИ видео қилдирармидингиз?»):
qo'shni kelin Zarinaning kichkina to'y salonida mijoz yo'q; Jasur ChatGPT bilan AI video qildi — ko'ylak yulduzdek
yarqiradi, xabarlar yog'ildi; lekin AI ko'ylakka yo'q marvaridlarni chizgan edi; kelinning onasi butun mahalla oldida:
«Videodagi ko'ylak qani?! Siz bizni aldadingiz!»; Zarina yig'ladi; Buva: «Mashina orzuni chizdi, endi sen uni haqiqatga
aylantir»; Zarina uch kecha har bir marvaridni qo'lda tikdi; to'yda zal jim, ona quchoqladi: «Videodagidan ham chiroyli!».
Voice sped up x1.22 in the mix, k10.json is already scaled.
Usage: python3 kelin10.py [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import math
import lib
from lib import *
from engine import paste_scaled as PS

lib.set_latin_chrome()
ZAL = img("bg_zal").convert("RGBA")
NIGHT = BG.copy(); NIGHT.alpha_composite(Image.new("RGBA", BG.size, (10, 18, 50, 150)))
DIM = BG.copy(); DIM.alpha_composite(Image.new("RGBA", BG.size, (40, 40, 50, 110)))
BLK = (15, 15, 15)
WHT = (255, 255, 255)
INK = (40, 30, 20)
PINK = (221, 42, 123)
PURP = (110, 60, 170)


def _dress(pearls=1.0, bride=False, w=420, h=760):
    """White wedding gown on a mannequin (or worn by a bride). pearls: share of pearls sewn (0..1)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = w // 2
    top = 150
    if bride:
        d.polygon([(cx - 60, 40), (cx + 60, 40), (cx + 190, h - 120), (cx - 190, h - 120)], fill=(255, 255, 255, 120))
        d.ellipse((cx - 62, 20, cx + 62, 150), fill=(60, 40, 30), outline=INK, width=6)
        d.ellipse((cx - 50, 40, cx + 50, 150), fill=(240, 200, 165), outline=INK, width=6)
        d.arc((cx - 22, 95, cx + 22, 125), 20, 160, fill=INK, width=5)
        d.ellipse((cx - 26, 78, cx - 14, 90), fill=INK); d.ellipse((cx + 14, 78, cx + 26, 90), fill=INK)
        d.ellipse((cx - 70, 10, cx + 70, 60), outline=(255, 215, 90), width=8)
        top = 160
    else:
        d.rectangle((cx - 10, 40, cx + 10, top + 10), fill=(120, 90, 60), outline=INK, width=4)
        d.ellipse((cx - 40, 20, cx + 40, 60), fill=(200, 170, 130), outline=INK, width=5)
    # bodice
    d.polygon([(cx - 85, top), (cx + 85, top), (cx + 60, top + 230), (cx - 60, top + 230)], fill=(252, 250, 246), outline=INK)
    d.line([(cx - 85, top), (cx + 85, top), (cx + 60, top + 230), (cx - 60, top + 230), (cx - 85, top)], fill=INK, width=7)
    # skirt
    sk = [(cx - 60, top + 230), (cx + 60, top + 230), (w - 10, h - 20), (10, h - 20)]
    d.polygon(sk, fill=(252, 250, 246))
    d.line(sk + [sk[0]], fill=INK, width=7)
    for i in range(1, 4):
        x0 = cx - 60 + 120 * i / 4
        x1 = 10 + (w - 20) * i / 4
        d.line((x0, top + 240, x1, h - 30), fill=(215, 212, 205), width=5)
    if not bride:
        d.rectangle((cx - 60, h - 20, cx + 60, h - 4), fill=(120, 90, 60))
    # pearls
    pts = []
    for row in range(6):
        y = top + 30 + row * 36
        for k in range(5):
            pts.append((cx - 52 + k * 26 + (row % 2) * 13 - 6 * (row > 3), y))
    for row in range(5):
        y = top + 280 + row * 80
        span = 60 + (row + 1) * 30
        for k in range(7):
            pts.append((cx - span + k * span / 3, y))
    n = int(len(pts) * pearls)
    for (x, y) in pts[:n]:
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 250, 235), outline=(190, 170, 120), width=3)
        d.ellipse((x - 5, y - 6, x - 1, y - 2), fill=WHT)
    return im


DRESS_FULL = _dress(1.0)
DRESS_BARE = _dress(0.0)
BRIDE = _dress(1.0, bride=True)


def _star(d, x, y, r, col=(255, 230, 120, 255)):
    pts = []
    for i in range(8):
        rr = r if i % 2 == 0 else r * 0.35
        a = i * math.pi / 4
        pts.append((x + rr * math.sin(a), y - rr * math.cos(a)))
    d.polygon(pts, fill=col)


def _phone_video(ai_label=False):
    """Phone showing the glossy AI reel of the dress."""
    pw, ph = 600, 980
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, pw - 1, ph - 1), 64, fill=(22, 22, 26, 255))
    scr = Image.new("RGBA", (pw - 36, ph - 36), (60, 30, 90, 255))
    sd = ImageDraw.Draw(scr)
    for i in range(0, scr.height, 6):
        c = int(40 + 90 * i / scr.height)
        sd.line((0, i, scr.width, i), fill=(c + 60, 40, c + 80, 255))
    dr = DRESS_FULL.resize((340, 615), Image.LANCZOS)
    scr.alpha_composite(dr, ((scr.width - 340) // 2, 200))
    for (x, y, r) in ((90, 170, 34), (470, 250, 26), (120, 600, 22), (470, 700, 36), (300, 130, 20), (80, 860, 18)):
        _star(sd, x, y, r)
    m = Image.new("L", scr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, scr.width - 1, scr.height - 1), 50, fill=255)
    im.paste(scr, (18, 18), m)
    d.text((50, 60), "ZARINA SALON", font=font(50, 900, 90), fill=WHT)
    for y in (560, 690, 810):
        d.ellipse((pw - 115, y, pw - 50, y + 65), fill=(255, 255, 255, 210))
    if ai_label:
        d.rounded_rectangle((pw - 200, 50, pw - 40, 140), 26, fill=PINK + (255,))
        d.text((pw - 172, 58), "AI", font=font(76, 900, 90), fill=WHT)
    return shadowed(im, 18, (0, 12), 0.4)


VID = _phone_video()
VID_AI = _phone_video(True)


def prop(im_pad, t0, cx, cy, sc=1.0, slam=False):
    def fn(fr, t, _):
        k = min(1, (t - t0) / (0.25 if slam else 0.4))
        im, pad = im_pad
        s = sc * (1.8 - 0.8 * k) if slam else sc * (0.6 + 0.4 * ease_back(k)) * (1 + 0.02 * math.sin(t * 4))
        PS(fr, im, cx, cy, s, "center", min(1, k * 3))
    return ("custom", t0, None, dict(fn=fn))


def raw(im, t0, cx, cy, sc=1.0, glow=False):
    def fn(fr, t, _):
        k = min(1, (t - t0) / 0.35)
        if glow:
            d = ImageDraw.Draw(fr)
            for i in range(10):
                q = ((t - t0) * 0.5 + i / 10) % 1
                x = cx + 330 * math.sin(i * 2.1)
                y = cy + 300 - q * 700
                _star(d, x, y, 18 + 10 * math.sin(i), (255, 235, 150, int(255 * (1 - q))))
        PS(fr, im, cx, cy, sc * (0.7 + 0.3 * ease_back(k)), "center", k)
    return ("custom", t0, None, dict(fn=fn))


def sewing(t0, t1, cx, cy, sc=1.0):
    """Pearls appear one by one between t0 and t1 + a needle with thread."""
    cache = {}

    def fn(fr, t, _):
        p = max(0.0, min(1.0, (t - t0) / (t1 - t0)))
        key = int(p * 40)
        if key not in cache:
            cache[key] = _dress(key / 40)
        PS(fr, cache[key], cx, cy, sc, "center", 1)
        d = ImageDraw.Draw(fr)
        nx = cx + 150 * math.sin(t * 7); ny = cy - 120 + 80 * math.cos(t * 5)
        d.line((nx, ny, nx + 70, ny - 70), fill=(200, 200, 210), width=7)
        d.line((nx + 70, ny - 70, cx + 300, cy - 400), fill=(230, 60, 90), width=3)
    return ("custom", t0, None, dict(fn=fn))


def notifs(t0):
    """Message notifications popping around the phone (no counts)."""
    def fn(fr, t, _):
        f = font(44, 800, 100)
        for i, (x, y) in enumerate(((210, 520), (870, 640), (190, 900), (880, 1000), (230, 1240))):
            if t < t0 + i * 0.3:
                continue
            k = min(1, (t - t0 - i * 0.3) / 0.25)
            im = Image.new("RGBA", (300, 96), (0, 0, 0, 0))
            dd = ImageDraw.Draw(im)
            dd.rounded_rectangle((0, 0, 299, 95), 30, fill=(255, 255, 255, 255))
            dd.ellipse((16, 18, 76, 78), fill=(0, 149, 246))
            dd.text((92, 20), "Xabar ✉", font=f, fill=(20, 20, 20))
            PS(fr, im, x, y, 0.6 + 0.4 * ease_back(k), "center", k)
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


def tears(t0, x, y):
    def fn(fr, t, _):
        d = ImageDraw.Draw(fr)
        for i in range(2):
            q = ((t - t0) * 1.2 + i * 0.5) % 1
            for sx in (-38, 38):
                yy = y + q * 120
                d.ellipse((x + sx - 9, yy - 14, x + sx + 9, yy + 14), fill=(120, 190, 255, int(255 * (1 - q))))
    return ("custom", t0, None, dict(fn=fn))


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


lib.TOTAL = 45.35
lib.LINES = auto_lines("k10.json")
lib.SHOTS = [
    # 0.0 hook — the mother shouts in the salon
    (0.0, 2.9, BG, [raw(DRESS_BARE, 0.0, 800, 1330, 0.95), ch("qay_shock", 0.0, 300, y=1760, s=0.95),
                    prop(VID, 0.1, 800, 620, 0.5, slam=True),
                    ui(big_banner(["«VIDEODAGI KO'YLAK", "QANI?!»"], bg=RED, hl=1, size=100, rot=-3), 0.05, 540, 150)], None, "shake"),
    # 2.94 in front of the whole mahalla
    (2.9, 6.12, BG, [ch("qay_shock", 2.9, 290, y=1760, s=0.9), ch("kelin_plead", 2.9, 800, y=1760, s=0.9),
                     ui(big_banner(["«SIZ BIZNI", "ALDADINGIZ!»"], bg=BLK, hl=1, size=96, rot=3), 2.95, 540, 150),
                     ui(pill("BUTUN MAHALLA OLDIDA", PURP, size=60), 4.4, 540, 440)], None, "punch"),
    # 6.15 a month earlier — empty salon
    (6.12, 9.07, DIM, [raw(DRESS_FULL.copy() if False else DRESS_BARE, 6.15, 760, 1330, 0.9), ch("kelin_plead", 6.12, 300, y=1760, s=0.9),
                       ui(pill("BIR OY OLDIN...", BLK), 6.15, 540, 140),
                       ui(big_banner(["BIRORTA MIJOZ", "YO'Q!"], bg=WHT, fg=(20, 20, 20), size=92, rot=-2), 6.9, 540, 280)], None, "slowzoom"),
    # 9.11 Jasur: let's make an AI video
    (9.07, 12.22, BG, [ch("jasur", 9.07, 300, y=1760, s=0.9), ch("kelin_phone", 9.07, 790, y=1760, s=0.9),
                       ui(big_banner(["«OPA, AI VIDEO", "QILAMIZ!»"], bg=YEL, fg=(20, 20, 20), size=96, rot=3), 9.12, 540, 150)], None, "punch"),
    # 12.26 the video shines, messages pour in
    (12.22, 15.52, BGB, [prop(VID_AI, 12.25, 540, 1080, 0.92), notifs(13.9),
                         ui(big_banner(["YULDUZDEK", "YARQIRADI!"], bg=GRN, size=96, rot=-2), 12.28, 540, 150)], None, "slowzoom"),
    # 15.54 but AI drew pearls that don't exist
    (15.52, 18.6, BGB, [prop(VID, 15.55, 300, 1000, 0.62), raw(DRESS_BARE, 16.4, 790, 1080, 0.85),
                        ui(pill("VIDEODA", PURP, size=54), 15.6, 300, 470), ui(pill("ASLIDA", BLK, size=54), 16.4, 790, 600),
                        ui(big_banner(["AI YO'Q MARVARIDLARNI", "CHIZIB QO'YGAN!"], bg=RED, hl=1, size=74, rot=2), 15.58, 540, 150)], None, "shake"),
    # 18.63 Zarina cries
    (18.6, 21.1, NIGHT, [ch("kelin_plead", 18.6, 540, y=1780, s=1.05), tears(18.8, 540, 820),
                         ui(big_banner(["«MEN YOLG'ONCHI", "BO'LIB QOLDIM...»"], bg=WHT, fg=(20, 20, 20), size=84, rot=-2), 18.65, 540, 150)], None, "slowzoom"),
    # 21.12 Buva comes
    (21.1, 25.48, NIGHT, [ch("buva_sad", 21.1, 300, y=1760, s=0.9), ch("kelin_plead", 21.1, 800, y=1760, s=0.86),
                          ui(big_banner(["«MASHINA ORZUNI", "CHIZDI...»"], bg=WHT, fg=(20, 20, 20), size=86, rot=2), 21.6, 540, 150),
                          ui(big_banner(["ENDI SEN UNI", "HAQIQATGA AYLANTIR!"], bg=YEL, fg=(20, 20, 20), size=78, rot=-3), 23.5, 540, 410)], None, "slowzoom"),
    # 25.52 three nights sewing pearls by hand
    (25.48, 28.9, NIGHT, [sewing(25.6, 28.7, 760, 1300, 0.95), ch("kelin_happy", 25.48, 280, y=1760, s=0.86),
                          ui(pill("UCH KECHA UXLAMADI", (60, 70, 140)), 25.52, 540, 140),
                          ui(big_banner(["HAR BIR MARVARID —", "O'Z QO'LI BILAN!"], bg=GRN, hl=1, size=80, rot=2), 26.9, 540, 280)], None, "slowzoom"),
    # 28.93 the wedding — the hall falls silent
    (28.9, 31.4, ZAL, [raw(BRIDE, 29.0, 540, 1300, 1.05, glow=True),
                       ui(big_banner(["TO'Y KUNI..."], bg=PURP, size=92, rot=-2), 28.95, 540, 150),
                       ui(pill("ZAL JIM BO'LIB QOLDI", BLK, size=62), 30.0, 540, 340)], None, "slowzoom"),
    # 31.42 the mother hugs Zarina
    (31.4, 35.0, ZAL, [hearts(31.5, 540, 1300), ch("qay_win", 31.4, 330, y=1780, s=0.9), ch("kelin_happy", 31.4, 760, y=1780, s=0.9),
                       ui(big_banner(["«QIZIM, VIDEODAGIDAN", "HAM CHIROYLI!»"], bg=RED, hl=1, size=78, rot=-3), 32.4, 540, 160)], None, "punch"),
    # 35.02 moral
    (35.0, 38.35, BGB, [raw(DRESS_FULL, 35.05, 330, 1330, 0.75), prop(VID_AI, 35.05, 780, 1150, 0.5),
                        ui(big_banner(["AI ORZUNI", "KO'RSATADI..."], bg=WHT, fg=(20, 20, 20), size=88, rot=-2), 35.05, 540, 150),
                        ui(big_banner(["UNI ESA INSON", "QO'LI TIKADI!"], bg=RED, hl=1, size=86, rot=3), 36.6, 540, 420)], "talk", None),
    # 38.37 question
    (38.35, 41.08, BGB, [raw(BRIDE, 38.4, 540, 1180, 0.75, glow=True),
                         ui(big_banner(["TO'YINGIZGA AI VIDEO", "QILDIRARMIDINGIZ?"], bg=YEL, fg=(20, 20, 20), size=78, rot=-3), 38.4, 540, 160),
                         ui(pill("IZOHDA YOZING!", GRN), 39.8, 540, 460)], "talk", "punch"),
    # 41.12 end card
    (41.08, lib.TOTAL, BGB, [ui(big_banner(["YANGI HIKOYA", "ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 41.12, 540, 190),
                             follow(41.7)], "talk", "punch"),
]

if __name__ == "__main__":
    lib.run("/home/claude/work/reels/2026-12-13_buva_kelinlik_1_silent.mp4", sys.argv)
