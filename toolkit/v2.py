import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import lib
from engine import card
from lib import *
lib.TOTAL = 30.0
lib.LINES = lib.build("w2.json", """Анвар|ака|бозорда|4:ChatGPT|билан|савдолашди!
«Опа,|бу|помидор|неча|пул?»
«Килоси|3:12 000!»
Анвар|ака|телефонни|олди:|4:«ChatGPT,|савдолашиб|бер!»
4:ChatGPT:|«Ҳурматли|опа,|2:8 000|адолатли|нарх!»
Опа|кулди...|ва|ўзининг|телефонини|олди.
«Менинг|4:ChatGPT'им|3:15 000|деяпти!»
Икки|сунъий|интеллект|тортишиб|қолди...
Охири|помидор|2:10 000|бўлди!
Бозорда|энг|зўр|сунъий|интеллект|барибир|опанинг|тажрибаси!
Сиз|бозорда|савдолашасизми?""")
BZ = img("bg_bazaar").convert("RGBA")
BZB = BZ.filter(ImageFilter.GaussianBlur(14)); BZB.alpha_composite(Image.new("RGBA", BZ.size, (20, 16, 12, 90)))
T = lib.TOTAL
GRN2 = (46, 158, 79)
CH1 = [(7.4, "me", ["Помидор 12 000 сўм.", "Савдолашиб бер!"]), (10.1, "ai", ["Ҳурматли опа,", "8 000 — адолатли нарх!"])]
PA = [(19.1, "ai", ["8 000 —", "адолатли!"]), (20.0, "ai", ["Йўқ, 9 000!"])]
PB = [(19.5, "ai", ["15 000 —", "сифатли!"]), (20.5, "ai", ["14 000, бўлди!"])]
lib.SHOTS = [
    (0.0, 2.80, BZ, [ch("anvar_s", 0.0, 300, s=0.86), ("sticker", 0.3, None, dict(name="tomatoes", pos=(800, 1480), scale=0.75)),
                     ui(big_banner(["БОЗОРДА ChatGPT", "БИЛАН САВДОЛАШДИ!"], hl=0, size=84), 0.05, 540, 240)], None, "punch"),
    (2.80, 5.85, BZ, [ch("opa_look", 2.8, 780, y=1560, s=0.80), ("sticker", 2.8, None, dict(name="tomatoes", pos=(780, 1500), scale=0.75)), ch("anvar_s", 2.8, 280, s=0.86),
                      ui(pill("«ОПА, НЕЧА ПУЛ?»", (15, 15, 15)), 2.9, 540, 260), ui(big_banner(["КИЛОСИ 12 000!"], bg=RED, size=96, rot=3), 4.9, 540, 420)], None, None),
    (5.85, 13.10, BZB, [("phone", 5.85, None, dict(msgs=CH1)), ch("anvar_h", 6.0, 880, y=1800, s=0.5)], None, None),
    (13.10, 16.40, BZ, [ch("opa_win", 13.1, 540, s=1.0), ui(pill("ОПА КУЛДИ...", (15, 15, 15)), 13.4, 540, 250),
                        ui(big_banner(["ОПАНИНГ ҲАМ", "ChatGPT'И БОР!"], bg=YEL, fg=(20, 20, 20), rot=3, size=80), 15.2, 540, 400)], None, "slowzoom"),
    (16.40, 19.00, BZ, [ch("anvar_s", 16.4, 270, s=0.78), ch("opa_win", 16.4, 760, s=0.95),
                        ui(big_banner(["«МЕНИНГ ChatGPT'ИМ", "15 000 ДЕЯПТИ!»"], bg=RED, size=78, rot=-3), 16.6, 540, 230)], None, "punch"),
    (19.00, 21.75, BZB, [ui(card("АНВАР АКАНИНГ ИИ'И", "8 000!", GRN2, size=110), 19.05, 60, 430, anchor="topleft"),
                         ui(card("ОПАНИНГ ИИ'И", "15 000!", RED, size=110), 19.5, 1020, 640, anchor="topright"),
                         ui(card("АНВАР АКАНИНГ ИИ'И", "9 000!", GRN2, size=110), 20.05, 60, 850, anchor="topleft"),
                         ui(card("ОПАНИНГ ИИ'И", "14 000!", RED, size=110), 20.55, 1020, 1060, anchor="topright"),
                         ui(big_banner(["ИККИ ИИ ТОРТИШДИ!"], size=88, rot=-2), 19.1, 540, 230)], None, None),
    (21.75, 23.90, BZ, [ch("anvar_h", 21.75, 230, s=0.7), ch("opa_win", 21.75, 850, s=0.7), ("sticker", 21.75, None, dict(name="tomatoes", pos=(540, 1500), scale=0.95)),
                        ui(big_banner(["10 000 —", "КЕЛИШДИК!"], bg=YEL, fg=(20, 20, 20), size=110, rot=3), 22.6, 540, 240)], None, "punch"),
    (23.90, 27.90, BZ, [ch("opa_win", 23.9, 540, s=1.0), ui(pill("ЭНГ ЗЎР ИИ —", (15, 15, 15)), 24.5, 540, 250),
                        ui(big_banner(["ОПАНИНГ ТАЖРИБАСИ!"], bg=GRN2, size=86, rot=3), 26.5, 540, 400)], "talk", None),
    (27.90, T, BZ, [ch("anvar_h", 27.9, 290, s=0.74), ch("opa_win", 27.9, 790, s=0.74),
                    ("vs", 28.3, None, dict(labels=(("ҲА!", 290, GRN2), ("ЙЎҚ", 790, RED)))),
                    ui(big_banner(["САВДОЛАШАСИЗМИ?"], bg=RED, size=104, rot=-3), 28.0, 540, 230)], "talk", "punch"),
]
if __name__ == "__main__":
    lib.run("/home/claude/reels/2026-12-04_bozor_savdo_silent.mp4", sys.argv)
