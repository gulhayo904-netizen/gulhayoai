"""'Buva va sun'iy intellekt' — 2026-12-12 evening, standalone (no morning part today; content plan day 9
«ИИ белгисиз видеони Instagram энди тавсия қилмайди» / «Сиз ИИ белгисини қўясизми?»): Jasur sun'iy intellektda
«75 yoshli buva 100 kilolik qopni ko'taryapti» videosini yasab, belgisiz joyladi; mahalla «Buva — polvon!»;
ertasi kuni bozorda buva bir xalta kartoshkani ko'tara olmadi, qassob kuldi; «Bolam, sen meni yolg'onchi qilding»;
Jasur videoga katta «AI» belgisini qo'ydi va buvaning haqiqiy videosini oldi — titroq qo'llar bilan qo'shni xolaning
eshigini tuzatyapti; izohlar: «Mana bu — haqiqiy polvon!». Voice sped up x1.17 in the mix, b9.json is already scaled.
Usage: python3 belgi1.py [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import math
import lib
from lib import *
from engine import paste_scaled as PS

lib.set_latin_chrome()
HV = img("bg_hovli").convert("RGBA")
BZ = img("bg_bazaar").convert("RGBA")
BZB = BZ.filter(ImageFilter.GaussianBlur(14)); BZB.alpha_composite(Image.new("RGBA", BZ.size, (20, 16, 12, 90)))
NIGHT = BG.copy(); NIGHT.alpha_composite(Image.new("RGBA", BG.size, (10, 18, 50, 150)))
BLK = (15, 15, 15)
WHT = (255, 255, 255)
INK = (40, 30, 20)
PINK = (221, 42, 123)


def _sack(w=300, h=250, label="100 KG"):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 30, w - 10, h - 10), 60, fill=(196, 160, 110, 255), outline=INK, width=8)
    d.polygon([(w / 2 - 50, 40), (w / 2 + 50, 40), (w / 2 + 20, 4), (w / 2 - 20, 4)], fill=(196, 160, 110, 255), outline=INK)
    d.line((w / 2 - 40, 36, w / 2 + 40, 36), fill=INK, width=8)
    f = fit_font(label, int(h * 0.26), w - 70, 900)
    tw, th, b = text_size(label, f)
    d.text(((w - tw) / 2 - b[0], h * 0.55 - th / 2 - b[1]), label, font=f, fill=INK)
    return im


SACK = _sack()
POT = _sack(320, 220, "KARTOSHKA")


def _phone_video(ai_label=False, real=False):
    """Phone showing a reel: AI-fake 'buva lifts 100 kg' or the real 'buva fixes a door'."""
    pw, ph = 620, 1000
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, pw - 1, ph - 1), 64, fill=(22, 22, 26, 255))
    scr = HV.crop((140, 500, 940, 1790)).resize((pw - 36, ph - 36), Image.LANCZOS)
    m = Image.new("L", scr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, scr.width - 1, scr.height - 1), 50, fill=255)
    im.paste(scr, (18, 18), m)
    if real:
        door = Image.new("RGBA", (260, 520), (0, 0, 0, 0))
        dd = ImageDraw.Draw(door)
        dd.rectangle((0, 0, 259, 519), fill=(150, 95, 50, 255), outline=INK, width=8)
        for y0 in (40, 290):
            dd.rectangle((30, y0, 229, y0 + 190), outline=(110, 65, 30), width=8)
        dd.ellipse((200, 260, 230, 290), fill=(240, 200, 80), outline=INK, width=4)
        im.alpha_composite(door, (40, 340))
        b = img("buva_joy"); b = b.resize((int(b.width * 0.6), int(b.height * 0.6)), Image.LANCZOS)
        im.alpha_composite(b, (pw - b.width - 10, ph - b.height - 20))
        d.rounded_rectangle((40, 60, 200, 120), 18, fill=(214, 48, 49, 255))
        d.ellipse((58, 78, 82, 102), fill=WHT)
        d.text((96, 66), "REC", font=font(44, 900, 100), fill=WHT)
    else:
        b = img("buva_joy"); b = b.resize((int(b.width * 0.68), int(b.height * 0.68)), Image.LANCZOS)
        im.alpha_composite(b, ((pw - b.width) // 2, ph - b.height - 20))
        s = SACK.resize((250, 208), Image.LANCZOS)
        im.alpha_composite(s, ((pw - 250) // 2, 160))
    # reel UI: heart + counter on the right
    for i, (y, lab) in enumerate(((560, "♥"), (700, "≡"), (820, "➤"))):
        d.ellipse((pw - 120, y, pw - 50, y + 70), fill=(255, 255, 255, 210))
    if ai_label:
        d.rounded_rectangle((40, 50, 200, 140), 26, fill=PINK + (255,))
        d.text((68, 58), "AI", font=font(76, 900, 90), fill=WHT)
        d.rounded_rectangle((40, ph - 130, pw - 40, ph - 50), 22, fill=PINK + (235,))
        d.text((70, ph - 122), "AI bilan yaratilgan", font=font(52, 800, 95), fill=WHT)
    return shadowed(im, 18, (0, 12), 0.4)


VID_AI = _phone_video()
VID_LBL = _phone_video(ai_label=True)
VID_REAL = _phone_video(real=True)


def _comment(name, text, col=(30, 30, 30)):
    f1, f2 = font(36, 800, 100), font(46, 700, 100)
    tw = max(text_size(name, f1)[0], text_size(text, f2)[0])
    w, h = tw + 150, 150
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=(255, 255, 255, 255))
    d.ellipse((24, 40, 94, 110), fill=(255, 190, 90))
    d.text((115, 22), name, font=f1, fill=(120, 120, 120))
    d.text((115, 68), text, font=f2, fill=col)
    return shadowed(im, 12, (0, 8), 0.35)


def prop(im_pad, t0, cx, cy, sc=1.0, bob=True, slam=False, rot=0):
    def fn(fr, t, _):
        k = min(1, (t - t0) / (0.25 if slam else 0.4))
        im, pad = im_pad
        if slam:
            s = sc * (1.8 - 0.8 * k)
        else:
            s = sc * (0.6 + 0.4 * ease_back(k)) * (1 + (0.02 * math.sin(t * 4) if bob else 0))
        PS(fr, im, cx, cy, s, "center", min(1, k * 3))
    return ("custom", t0, None, dict(fn=fn))


def raw(im, t0, cx, cy, sc=1.0, shake=False):
    def fn(fr, t, _):
        dx = 6 * math.sin(t * 40) if shake else 0
        k = min(1, (t - t0) / 0.3)
        PS(fr, im, cx + dx, cy, sc * (0.7 + 0.3 * ease_back(k)), "center", k)
    return ("custom", t0, None, dict(fn=fn))


def laugh(t0, word="HA-HA!"):
    def fn(fr, t, _):
        f = font(70, 900, 90)
        d = ImageDraw.Draw(fr)
        for i, (x, y) in enumerate(((170, 820), (900, 760), (160, 1080), (920, 1040))):
            if t < t0 + i * 0.18:
                continue
            dy = 10 * math.sin(t * 14 + i)
            d.text((x - 110, y + dy), word, font=f, fill=(214, 48, 49), stroke_width=6, stroke_fill=WHT)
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


def comments(items):
    """items: (t0, image_pad, y). Bubbles slide in from the right."""
    def fn(fr, t, _):
        for t0, (im, pad), y in items:
            if t < t0:
                continue
            k = min(1, (t - t0) / 0.3)
            PS(fr, im, 540 + 500 * (1 - ease_back(k)), y, 1.0, "center", k)
    return ("custom", items[0][0], None, dict(fn=fn))


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


C1 = _comment("xola_70", "Mana bu — haqiqiy polvon! 🤍".replace(" 🤍", ""))
C2 = _comment("mahalla_uz", "Ustamiz — oltin qo'llar!")
C3 = _comment("jasur_2007", "Buva, kechiring meni...")

lib.TOTAL = 45.15
lib.LINES = auto_lines("b9.json")
lib.SHOTS = [
    # 0.0 hook — the fake video
    (0.0, 3.0, BGB, [prop(VID_AI, 0.0, 540, 1080, 0.95, slam=True),
                     ui(big_banner(["75 YOSHLI BUVA", "100 KG KO'TARDI?!"], bg=RED, hl=1, size=96, rot=-3), 0.05, 540, 150)], None, "shake"),
    # 3.07 Jasur made it with AI, posted with no label
    (3.0, 6.75, BG, [ch("jasur", 3.0, 300, y=1740, s=0.9), prop(VID_AI, 3.1, 790, 1150, 0.62),
                     ui(big_banner(["JASUR AI'DA", "YASADI"], bg=YEL, fg=(20, 20, 20), size=92, rot=3), 3.05, 540, 150),
                     ui(pill("BELGISIZ JOYLADI!", BLK, size=64), 5.3, 540, 440)], None, "slowzoom"),
    # 6.77 the mahalla is amazed
    (6.75, 9.42, HV, [ch("xola_shock", 6.75, 290, y=1740, s=0.86), ch("opa_shock", 6.75, 800, y=1740, s=0.86),
                      ui(big_banner(["MAHALLA HAYRATDA:", "«BUVA — POLVON!»"], bg=GRN, hl=1, size=84, rot=-2), 6.8, 540, 150)], None, "punch"),
    # 9.44 bazaar — can't lift a bag of potatoes
    (9.42, 12.62, BZ, [ch("buva_sad", 9.42, 540, y=1760, s=1.0), raw(POT, 11.2, 760, 1640, 0.95, shake=True),
                       ui(pill("ERTASI KUNI — BOZORDA", BLK), 9.45, 540, 140),
                       ui(big_banner(["BIR XALTA KARTOSHKANI", "KO'TARA OLMADI..."], bg=WHT, fg=(20, 20, 20), size=74, rot=2), 10.6, 540, 290)], None, "slowzoom"),
    # 12.65 the butcher laughs
    (12.62, 15.8, BZ, [ch("buva_shock", 12.62, 540, y=1760, s=1.0), laugh(13.4),
                       ui(big_banner(["«VIDEODA QOPNI", "KO'TARARDINGIZ-KU!»"], bg=RED, hl=1, size=84, rot=-3), 12.7, 540, 160),
                       ui(pill("QASSOB KULDI", BLK, size=60), 12.9, 540, 450)], None, "shake"),
    # 15.85 home: "you made me a liar"
    (15.8, 19.38, NIGHT, [ch("buva_sad", 15.8, 300, y=1740, s=0.88), ch("jasur", 15.8, 800, y=1740, s=0.84),
                          ui(pill("BUVA INDAMAY KELDI...", (60, 70, 140)), 15.85, 540, 140),
                          ui(big_banner(["«BOLAM, SEN MENI", "YOLG'ONCHI QILDING»"], bg=WHT, fg=(20, 20, 20), size=78, rot=2), 16.9, 540, 280)], None, "slowzoom"),
    # 19.41 Jasur is ashamed, puts a big AI label
    (19.38, 24.1, BGB, [prop(VID_LBL, 20.3, 540, 1100, 0.95),
                        ui(big_banner(["JASUR UYALDI"], bg=BLK, size=90, rot=-2), 19.42, 540, 150),
                        ui(pill("KATTA «AI» BELGISI!", PINK, size=64), 21.4, 540, 360)], None, "punch"),
    # 24.14 "my real buva — a usta for 40 years"
    (24.1, 26.92, HV, [ch("buva_joy", 24.1, 540, y=1760, s=1.0),
                       ui(big_banner(["HAQIQIY BUVAM —", "40 YIL USTA!"], bg=YEL, fg=(20, 20, 20), size=90, rot=3), 24.15, 540, 160)], None, "slowzoom"),
    # 26.94 the real video: shaky hands fixing the neighbour's door
    (26.92, 31.35, BGB, [prop(VID_REAL, 27.0, 540, 1100, 0.95),
                         ui(big_banner(["HAQIQIY VIDEO"], bg=GRN, size=92, rot=-2), 26.97, 540, 150),
                         ui(pill("XOLANING ESHIGINI TUZATYAPTI", BLK, size=54), 29.0, 540, 350)], None, "slowzoom"),
    # 31.38 comments + hug
    (31.35, 34.15, HV, [hearts(31.4, 540, 1500), ch("buva_joy", 31.35, 330, y=1760, s=0.86), ch("jasur", 31.35, 790, y=1760, s=0.86),
                        comments([(31.5, C1, 170), (32.4, C2, 350), (33.2, C3, 530)])], None, "punch"),
    # 34.19 moral
    (34.15, 37.97, BGB, [ch("buva_joy", 34.15, 300, y=1720, s=0.78), ch("jasur", 34.15, 790, y=1720, s=0.78),
                         ui(big_banner(["AI MO'JIZA", "YASAYDI..."], bg=WHT, fg=(20, 20, 20), size=86, rot=-2), 34.2, 540, 150),
                         ui(big_banner(["HALOLLIK ESA —", "FAQAT INSONDA!"], bg=RED, hl=1, size=82, rot=3), 35.9, 540, 420)], "talk", None),
    # 38.02 question
    (37.97, 40.73, BGB, [prop(VID_LBL, 38.0, 540, 1130, 0.6),
                         ui(big_banner(["SIZ AI VIDEOGA", "BELGI QO'YASIZMI?"], bg=YEL, fg=(20, 20, 20), size=82, rot=-3), 38.05, 540, 160),
                         ui(pill("IZOHDA YOZING!", GRN), 39.6, 540, 460)], "talk", "punch"),
    # 40.76 end card
    (40.73, lib.TOTAL, BGB, [ui(big_banner(["YANGI HIKOYA", "ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 40.78, 540, 190),
                             follow(41.4)], "talk", "punch"),
]

if __name__ == "__main__":
    lib.run("/home/claude/work/reels/2026-12-12_buva_belgi_1_silent.mp4", sys.argv)
