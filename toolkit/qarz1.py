"""'Buva va sun'iy intellekt' — 2026-12-06 evening, standalone (no morning part): Buva ChatGPT'dan qarz so'radi. Usage: python3 qarz1.py [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import lib
from lib import *

lib.set_latin_chrome()
HV = img("bg_hovli").convert("RGBA")
HVB = HV.filter(ImageFilter.GaussianBlur(14)); HVB.alpha_composite(Image.new("RGBA", HV.size, (20, 16, 12, 90)))
NIGHT = BG.copy(); NIGHT.alpha_composite(Image.new("RGBA", BG.size, (10, 18, 50, 150)))
NIGHTB = NIGHT.filter(ImageFilter.GaussianBlur(14)); NIGHTB.alpha_composite(Image.new("RGBA", BG.size, (0, 0, 0, 60)))
BLK = (15, 15, 15)
WHT = (255, 255, 255)


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


lib.TOTAL = 45.14
lib.LINES = auto_lines("q1.json")
CH = [(10.15, "me", ["Bolam, menga qarz ber.", "Nabiramni o'qitay..."]),
      (13.35, "ai", ["Kechirasiz, men pul", "bera olmayman."]),
      (15.44, "ai", ["Lekin yaqinlaringizdan", "yordam so'rashdan", "uyalmang."])]
lib.SHOTS = [
    (0.0, 2.32, BG, [ch("buva_phone", 0.0, 540, y=1700, s=0.98),
                     ui(big_banner(["BUVA ChatGPT'DAN", "QARZ SO'RADI!"], bg=RED, hl=1, size=96, rot=-3), 0.05, 540, 200),
                     ui(pill("JAVOBI YIG'LATDI...", BLK), 1.0, 540, 520)], None, "punch"),
    (2.32, 6.75, BG, [ch("jasur", 2.32, 300, y=1700, s=0.82), ch("buva_joy", 2.32, 780, y=1680, s=0.8),
                      ui(pill("NABIRASI UNIVERSITETGA KIRDI!", GRN), 2.4, 540, 200),
                      ui(big_banner(["KONTRAKT PULI —", "ERTAGA KERAK!"], bg=YEL, fg=(20, 20, 20), size=86, rot=3), 4.6, 540, 330)], None, "punch"),
    (6.75, 8.38, BG, [ch("buva_sad", 6.75, 540, y=1700, s=1.0),
                      ui(big_banner(["O'G'LIDAN SO'RASHGA", "UYALDI..."], bg=BLK, size=80, rot=-2), 6.8, 540, 220)], None, "slowzoom"),
    (8.38, 18.40, NIGHTB, [("phone", 8.38, None, dict(msgs=CH)), ch("buva_phone", 8.5, 950, y=1910, s=0.44)], None, None),
    (18.40, 20.48, NIGHT, [ch("buva_sad", 18.4, 540, y=1700, s=1.02),
                           ui(pill("BUVA JIM YIG'LAB YUBORDI...", BLK), 18.5, 540, 220)], None, "slowzoom"),
    (20.48, 23.42, NIGHT, [ch("buva_sad", 20.48, 790, y=1680, s=0.78), ch("jasur", 20.6, 290, y=1700, s=0.82),
                           ui(big_banner(["ESHIK ORTIDA", "JASUR TURGAN EDI!"], bg=YEL, fg=(20, 20, 20), size=86, rot=3), 20.6, 540, 220)], None, "shake"),
    (23.42, 25.47, NIGHT, [ch("jasur", 23.42, 540, y=1700, s=1.0),
                           ui(big_banner(["DARHOL DADASIGA", "QO'NG'IROQ QILDI!"], bg=RED, hl=1, size=84, rot=-3), 23.5, 540, 220)], None, "punch"),
    (25.47, 27.80, HV, [ch("buva_shock", 25.47, 290, y=1680, s=0.8), ch("anvar_h", 25.7, 780, y=1690, s=0.84),
                        ui(pill("ERTALAB...", BLK), 25.5, 540, 200),
                        ui(big_banner(["O'G'LI YUGURIB KIRDI!"], bg=YEL, fg=(20, 20, 20), size=86, rot=3), 26.2, 540, 330)], None, "shake"),
    (27.80, 31.76, HV, [ch("buva_sad", 27.8, 300, y=1680, s=0.8), ch("anvar_s", 27.8, 780, y=1690, s=0.84),
                        ui(big_banner(["«DADA, NEGA MENGA", "AYTMADINGIZ?»"], bg=WHT, fg=(20, 20, 20), size=78, rot=2), 27.9, 540, 190),
                        ui(big_banner(["«MEN SIZNING", "O'G'LINGIZMAN-KU!»"], bg=RED, hl=1, size=78, rot=-3), 29.95, 540, 440)], None, "punch"),
    (31.76, 36.60, HV, [ch("jasur", 31.76, 200, y=1700, s=0.7), ch("buva_joy", 31.8, 540, y=1680, s=0.84), ch("anvar_h", 31.85, 880, y=1690, s=0.7),
                        ui(big_banner(["SUN'IY INTELLEKT", "MASLAHAT BERADI..."], bg=BLK, size=72, rot=-2), 31.85, 540, 190),
                        ui(big_banner(["YONINGIZDA ESA FAQAT", "YAQINLARINGIZ TURADI"], bg=YEL, fg=(20, 20, 20), size=66, rot=2), 33.9, 540, 440)], "talk", None),
    (36.60, 40.02, HVB, [ch("buva_joy", 36.6, 300, y=1700, s=0.78),
                         ui(big_banner(["OTA-ONANGIZ SIZDAN", "YORDAM SO'RASHGA", "UYALGANMI?"], bg=RED, hl=2, size=74, rot=-3), 36.65, 540, 190),
                         ui(pill("IZOHDA YOZING!", GRN), 39.1, 540, 640)], "talk", "punch"),
    (40.02, lib.TOTAL, HVB, [ui(big_banner(["YANGI HIKOYA", "ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 40.05, 540, 190),
                             follow(40.9)], "talk", "punch"),
]

if __name__ == "__main__":
    lib.run("/home/claude/work/reels/2026-12-06_buva_qarz_1_silent.mp4", sys.argv)
