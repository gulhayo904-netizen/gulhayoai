"""'Buva va sun'iy intellekt' — parts 1-3. Usage: python3 series.py N [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import lib
from lib import *

lib.set_latin_chrome()
PART = int(sys.argv[1])
argv = [sys.argv[0]] + sys.argv[2:]
HV = img("bg_hovli").convert("RGBA")
HVB = HV.filter(ImageFilter.GaussianBlur(14)); HVB.alpha_composite(Image.new("RGBA", HV.size, (20, 16, 12, 90)))
GRN2 = (46, 158, 79)
BADGE = part_badge(PART)


def letter_fn(lines, x=540, y=330):
    def fn(fr, t, t0):
        k = min(1, (t - t0) / 0.4)
        w, h = 900, 120 + 110 * len(lines)
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(253, 248, 236, 255), outline=(190, 160, 110, 255), width=6)
        for i in range(len(lines)):
            d.line((50, 120 + i * 110, w - 50, 120 + i * 110), fill=(205, 190, 160), width=2)
        f = font(56, 700, 85)
        for i, (tt, txt) in enumerate(lines):
            if t >= tt:
                a = min(1, (t - tt) / 0.3)
                d.text((60, 52 + i * 110), txt, font=f, fill=(40, 60, 120, int(255 * a)))
        sh, pad = shadowed(im.rotate(-2, resample=Image.BICUBIC, expand=True), 14, (0, 10), 0.35)
        paste_scaled(fr, sh, x, y + sh.height / 2 - pad, 0.6 + 0.4 * ease_back(k), "center", k)
    return ("custom", 0, None, dict(fn=fn))


def at(t0, layer):
    kind, _, t1, kw = layer
    return (kind, t0, t1, kw)


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


if PART == 1:
    lib.TOTAL = 41.2
    lib.LINES = auto_lines("b1.json")
    CH1 = [(9.8, "me", ["Assalomu alaykum...", "sen kimsan, bolam?"]), (14.0, "ai", ["Va alaykum assalom!", "Men sizning yordamchingizman."])]
    CH2 = [(20.2, "me", ["O'g'lim 3 yildan beri", "kelmayapti... Unga xat", "yozib ber."]),
           (24.6, "ai", ["Qadrli o'g'lim!", "Sizni juda sog'indik...", "Hurmat bilan, dadangiz."]),
           (27.8, "me", ["Yuborildi"])]
    lib.SHOTS = [
        (0.0, 4.40, BG, [ch("jasur", 0.0, 280, s=0.80), ch("buva_phone", 0.0, 790, s=0.88), BADGE,
                         ui(big_banner(["BUVA ChatGPT'GA", "XAT YOZDIRDI..."], hl=1, size=86), 0.05, 540, 230),
                         ui(pill("O'G'LI NIMA DEB JAVOB BERDI?", RED), 1.9, 540, 520)], None, "punch"),
        (4.40, 7.60, BG, [ch("jasur", 4.4, 540, s=0.95), BADGE, ui(pill("«BUVA, ChatGPT BILAN GAPLASHING!»", (15, 15, 15)), 4.6, 540, 260)], None, None),
        (7.60, 17.0, BGB, [("phone", 7.6, None, dict(msgs=CH1)), ch("buva_phone", 7.8, 900, y=1840, s=0.5), BADGE], None, None),
        (17.0, 20.0, BG, [ch("buva_sad", 17.0, 540, s=1.0), BADGE, ui(pill("BUVA UZOQ JIM QOLDI...", (15, 15, 15)), 17.4, 540, 260)], None, "slowzoom"),
        (20.0, 28.40, BGB, [("phone", 20.0, None, dict(msgs=CH2)), ch("buva_phone", 20.2, 900, y=1840, s=0.5), BADGE], None, None),
        (28.40, 31.80, HV, [ch("buva_phone", 28.4, 540, s=1.0), BADGE, ui(pill("ERTASI KUNI...", (15, 15, 15)), 28.6, 540, 250),
                            ui(big_banner(["O'G'LIDAN JAVOB KELDI!"], bg=YEL, fg=(20, 20, 20), size=80, rot=3), 30.3, 540, 400)], None, "shake"),
        (31.80, 35.05, HV, [ch("buva_shock", 31.8, 540, s=1.08), BADGE, ui(big_banner(["QO'LI QALTIRAB KETDI..."], bg=RED, size=82, rot=-3), 32.9, 540, 230)], None, "shake"),
        (35.05, lib.TOTAL, HVB, [BADGE, ui(big_banner(["DAVOMI 2-QISMDA!"], bg=RED, size=100, rot=-3), 35.1, 540, 200), follow(36.3)], "talk", "punch"),
    ]
elif PART == 2:
    lib.TOTAL = 38.5
    lib.LINES = auto_lines("b2.json")
    SON = [(3.5, "ai", ["Dada, bu xatni", "siz yozmagansiz."])]
    CH = [(16.0, "me", ["Endi nima qilay?"]), (18.1, "ai", ["O'z so'zlaringiz bilan ayting.", "Men faqat yozib beraman."])]
    lib.SHOTS = [
        (0.0, 3.20, BG, [ch("buva_phone", 0.0, 540, s=1.0), BADGE, ui(big_banner(["O'G'LINING JAVOBI", "BITTA GAP EDI..."], hl=1, size=88), 0.05, 540, 230)], None, "punch"),
        (3.20, 5.80, BGB, [("phone", 3.2, None, dict(msgs=SON, title="O'g'lim")), BADGE], None, "punch"),
        (5.80, 8.05, BG, [ch("buva_shock", 5.8, 540, s=1.06), BADGE, ui(big_banner(["«QAYERDAN BILDI?»"], bg=RED, size=96, rot=-3), 6.7, 540, 230)], None, "shake"),
        (8.05, 12.80, BGB, [ch("anvar_s", 8.05, 540, s=0.98), BADGE,
                            ui(big_banner(["«SIZ HECH QACHON", "'QADRLI O'G'LIM' DEMASDINGIZ»"], bg=(255, 255, 255), fg=(20, 20, 20), size=62, rot=2), 8.2, 540, 210),
                            ui(big_banner(["«'BOLAM' DERDINGIZ...»"], bg=YEL, fg=(20, 20, 20), size=78, rot=-3), 11.3, 540, 470)], None, None),
        (12.80, 16.00, BG, [ch("buva_sad", 12.8, 540, s=1.0), BADGE, ui(pill("BUVA UYALIB KETDI...", (15, 15, 15)), 13.0, 540, 260)], None, "slowzoom"),
        (16.00, 21.45, BGB, [("phone", 16.0, None, dict(msgs=CH)), ch("buva_phone", 16.2, 900, y=1840, s=0.5), BADGE], None, None),
        (21.45, 27.86, HV, [ch("buva_sad", 21.45, 760, y=1760, s=0.8), BADGE,
                            at(21.5, letter_fn([(22.5, "Bolam... seni sog'indim."), (24.2, "Hovlidagi o'rik gulladi."), (25.9, "Onang har kuni yo'lga qaraydi...")]))], None, None),
        (27.86, 32.85, HV, [ch("buva_sad", 27.86, 540, s=1.0), BADGE, ui(pill("BIR KUN... IKKI KUN...", (15, 15, 15)), 30.3, 540, 250),
                            ui(big_banner(["JAVOB YO'Q..."], bg=RED, size=100, rot=-3), 32.2, 540, 400)], None, "slowzoom"),
        (32.85, lib.TOTAL, HVB, [BADGE, ui(big_banner(["O'G'LI NEGA JIM?", "3-QISM SHU SAHIFADA!"], hl=1, size=76, rot=-3), 32.9, 540, 190), follow(35.6)], "talk", "punch"),
    ]
else:
    lib.TOTAL = 35.6
    lib.LINES = auto_lines("b3.json")
    lib.SHOTS = [
        (0.0, 3.60, HV, [ch("buva_sad", 0.0, 300, y=1640, s=0.9), BADGE, ui(big_banner(["BIR HAFTA O'TDI...", "JAVOB YO'Q"], hl=1, size=88), 0.05, 540, 230)], None, "punch"),
        (3.60, 6.40, HV, [ch("buva_sad", 3.6, 330, y=1640, s=0.95), BADGE, ui(pill("HAR KUNI DARVOZA OLDIDA...", (15, 15, 15)), 3.8, 540, 260)], None, "slowzoom"),
        (6.40, 9.30, HV, [ch("buva_shock", 6.4, 300, y=1640, s=0.9), BADGE, ui(pill("BIR KUNI KECHQURUN...", (15, 15, 15)), 6.6, 540, 260),
                          ui(big_banner(["TAQ-TAQ!"], bg=RED, size=130, rot=-4), 8.25, 770, 420)], None, "shake"),
        (9.30, 12.20, HV, [ch("anvar_h", 9.3, 640, s=0.9), ch("jasur", 9.6, 900, s=0.72), BADGE,
                           ui(big_banner(["O'G'LI KELDI!", "YONIDA NABIRASI!"], bg=YEL, fg=(20, 20, 20), size=92, rot=3), 10.0, 540, 230)], None, "punch"),
        (12.20, 16.40, HV, [ch("anvar_h", 12.2, 540, s=1.02), BADGE,
                            ui(big_banner(["«DADA! XATINGIZNI O'QIB", "CHIDOLMADIM...»"], bg=(255, 255, 255), fg=(20, 20, 20), size=70, rot=2), 12.3, 540, 220)], None, None),
        (16.40, 20.10, HV, [ch("qay_shock", 16.4, 200, s=0.72), ch("buva_joy", 16.4, 540, s=0.92), ch("anvar_h", 16.4, 880, s=0.72), BADGE,
                            ui(pill("ONA YIG'LAB YUBORDI...", (15, 15, 15)), 16.5, 540, 250)], None, None),
        (20.10, 25.10, HV, [ch("buva_joy", 20.1, 540, s=0.95), BADGE,
                            ui(big_banner(["SUN'IY INTELLEKT SO'Z TOPADI...", "YURAKDAGI GAPNI FAQAT SIZ AYTASIZ"], hl=1, size=62, rot=-2), 20.3, 540, 210)], "talk", None),
        (25.10, 29.55, BG, [ch("buva_joy", 25.1, 330, s=0.8), ch("qay_win", 25.1, 760, s=0.8), BADGE,
                            ui(big_banner(["OTA-ONANGIZGA OXIRGI MARTA", "QACHON QO'NG'IROQ QILGANSIZ?"], bg=RED, size=64, rot=-2), 25.2, 540, 210)], "talk", "punch"),
        (29.55, lib.TOTAL, HVB, [BADGE, ui(big_banner(["YANGI QISM ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=78, rot=3), 29.6, 540, 200), follow(30.5)], "talk", "punch"),
    ]

if __name__ == "__main__":
    lib.run(f"/home/claude/reels/2026-12-05_buva_{PART}_silent.mp4", argv)
