"""'Buva va sun'iy intellekt' — 2026-12-05 evening, 2-QISM: faxriylar uchrashuvi (ending). Usage: python3 nutq2.py [stills t1 t2 ...]"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import lib
from lib import *

lib.set_latin_chrome()
ZAL = img("bg_zal").convert("RGBA")
ZALB = ZAL.filter(ImageFilter.GaussianBlur(14)); ZALB.alpha_composite(Image.new("RGBA", ZAL.size, (20, 16, 12, 90)))
HV = img("bg_hovli").convert("RGBA")
SEP = Image.blend(HV.convert("RGB"), HV.convert("L").convert("RGB"), 0.55).convert("RGBA")
SEP.alpha_composite(Image.new("RGBA", HV.size, (120, 80, 30, 50)))
BADGE = part_badge(2)
BLK = (15, 15, 15)
WHT = (255, 255, 255)


def follow(t0):
    return ("custom", t0, None, dict(fn=follow_card))


lib.TOTAL = 46.9
lib.LINES = auto_lines("n2.json")
lib.SHOTS = [
    (0.0, 3.65, ZAL, [ch("buva_shock", 0.0, 300, y=1640, s=0.82), ch("xola_look", 0.0, 790, y=1700, s=0.86), BADGE,
                      ui(big_banner(["«TO'XTANG!", "HAMMASI YOLG'ON!»"], bg=RED, hl=1, size=96, rot=-3), 0.05, 540, 200)], None, "shake"),
    (3.65, 7.95, ZAL, [ch("xola_look", 3.65, 330, y=1700, s=0.86), ch("buva_shock", 3.65, 790, y=1640, s=0.82), BADGE,
                       ui(pill("BUVA UNI TANIDI...", BLK), 3.75, 540, 200),
                       ui(big_banner(["BU — UNING BIRINCHI", "USTOZI KARIMA OPA!"], bg=YEL, fg=(20, 20, 20), size=78, rot=3), 5.3, 540, 330)], None, "punch"),
    (7.95, 11.65, ZAL, [ch("xola_look", 7.95, 540, y=1720, s=0.98), BADGE,
                        ui(big_banner(["«PROFESSOR SOBIROV", "DEGAN ODAM BO'LMAGAN!»"], bg=WHT, fg=(20, 20, 20), size=70, rot=2), 8.05, 540, 200)], None, "punch"),
    (11.65, 12.85, ZAL, [ch("xola_look", 11.65, 540, y=1720, s=0.98), BADGE,
                         ui(big_banner(["«MAKTABNI XALQ", "HASHAR QILIB QURGAN!»"], bg=YEL, fg=(20, 20, 20), size=74, rot=-2), 11.7, 540, 200)], None, None),
    (12.85, 18.45, SEP, [ch("xola_win", 12.9, 330, y=1700, s=0.82), ch("jasur", 13.1, 790, y=1700, s=0.72), BADGE,
                         ui(pill("«HOVLIDAGI CHINORNI ESA...»", BLK), 12.95, 540, 200),
                         ui(big_banner(["«...SEN EKKANSAN!", "BIRINCHI SINFDA»"], bg=RED, hl=0, size=90, rot=-3), 14.55, 540, 330)], None, "slowzoom"),
    (18.45, 21.85, ZAL, [ch("buva_sad", 18.45, 540, y=1700, s=1.02), BADGE,
                         ui(pill("BUVANING KO'ZLARIGA YOSH KELDI...", BLK), 18.55, 540, 200),
                         ui(big_banner(["TELEFONNI CHO'NTAGIGA SOLDI"], bg=WHT, fg=(20, 20, 20), size=64, rot=2), 20.25, 540, 330)], None, "slowzoom"),
    (21.85, 26.95, ZAL, [ch("buva_sad", 21.85, 540, y=1700, s=1.02), BADGE,
                         ui(big_banner(["«KECHIRINGLAR...»"], bg=BLK, size=84, rot=-2), 21.9, 540, 200),
                         ui(big_banner(["«HAQIQIY TARIX", "MANA SHU YERDA O'TIRIBDI»"], bg=YEL, fg=(20, 20, 20), size=70, rot=3), 24.35, 540, 360)], None, None),
    (26.95, 32.0, ZAL, [ch("xola_win", 26.95, 330, y=1700, s=0.84), ch("buva_joy", 27.0, 780, y=1660, s=0.84), BADGE,
                        ui(pill("USTOZINING QO'LINI O'PDI", BLK), 27.05, 540, 200),
                        ui(big_banner(["BUTUN ZAL O'RNIDAN TURIB", "QARSAK CHALDI!"], bg=RED, hl=1, size=70, rot=-3), 29.65, 540, 330)], None, "punch"),
    (32.0, 39.3, ZALB, [ch("buva_joy", 32.0, 330, y=1700, s=0.8), BADGE,
                        ui(big_banner(["ChatGPT BIR SONIYADA YOZADI...", "LEKIN BA'ZAN TO'QIB CHIQARADI!"], hl=1, size=62, rot=-2), 32.05, 540, 200),
                        ui(pill("FAKTLARNI TEKSHIRING!", GRN), 35.7, 540, 450),
                        ui(big_banner(["XOTIRANI ESA FAQAT", "ODAMLAR SAQLAYDI"], bg=WHT, fg=(20, 20, 20), size=64, rot=2), 36.8, 540, 600)], "talk", "punch"),
    (39.3, lib.TOTAL, ZALB, [BADGE,
                             ui(big_banner(["SIZNING BIRINCHI", "O'QITUVCHINGIZ KIM EDI?"], bg=RED, hl=1, size=72, rot=-3), 39.35, 540, 190, t1=42.1),
                             ui(big_banner(["YANGI HIKOYA", "ERTAGA 7:00 DA!"], bg=YEL, fg=(20, 20, 20), size=88, rot=3), 42.1, 540, 190),
                             follow(40.2)], "talk", "punch"),
]

if __name__ == "__main__":
    lib.run("/home/claude/work/reels/2026-12-05_buva_nutq_2_silent.mp4", sys.argv)
