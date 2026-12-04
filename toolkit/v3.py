import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import lib
from lib import *
from PIL import ImageFont
lib.TOTAL = 27.9
lib.LINES = lib.build("w3.json", """Дадам|тўй|таклифномасини|4:ChatGPT'га|ёздирди!
«Чиройли,|ҳурмат|билан|ёз!»|деди.
4:ChatGPT|ёзди:|«Dear|Madam,|you|are|cordially|invited!»
Дадам|хурсанд:|«Зўр!|Инглизча,|замонавий!»
Таклифнома|Мукаррам|холага|борди...
Хола|ўқиди:|«Мадам?!|Мен|Мадам|эмас,|Мукаррам|холаман!»
«Тўйга|бормайман!»
Хуллас,|сунъий|интеллект|ёзади|лекин|ҳурматни|ўзингиз|қўшинг!
Таклифномани|сунъий|интеллект|ёзса|бўладими?""")
T = lib.TOTAL
GRN2 = (46, 158, 79)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def invite_img(mark=False):
    w, h = 820, 520
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=(253, 246, 228, 255), outline=(201, 160, 72, 255), width=10)
    d.rounded_rectangle((26, 26, w - 27, h - 27), 14, outline=(201, 160, 72, 255), width=3)
    for cx, cy in [(60, 60), (w - 60, 60), (60, h - 60), (w - 60, h - 60)]:
        d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=(201, 160, 72, 255))
    f1 = ImageFont.truetype(SERIF, 70); f2 = ImageFont.truetype(SERIF, 48); f3 = ImageFont.truetype(SERIF, 34)
    def ctext(y, t, f, col):
        b = f.getbbox(t); d.text(((w - (b[2] - b[0])) / 2 - b[0], y), t, font=f, fill=col)
    ctext(80, "WEDDING INVITATION", f3, (150, 110, 40))
    b1 = f1.getbbox("Dear "); b2 = f1.getbbox("Madam,")
    x0 = (w - (b1[2] - b1[0] + b2[2] - b2[0])) / 2
    d.text((x0, 160), "Dear ", font=f1, fill=(60, 45, 30))
    mx = x0 + b1[2] - b1[0] + 18
    d.text((mx, 160), "Madam,", font=f1, fill=(200, 40, 40) if mark else (60, 45, 30))
    if mark:
        d.ellipse((mx - 26, 140, mx + b2[2] - b2[0] + 20, 260), outline=(220, 30, 30), width=8)
    ctext(290, "you are cordially", f2, (60, 45, 30))
    ctext(360, "invited!", f2, (60, 45, 30))
    return shadowed(im.rotate(-3, resample=Image.BICUBIC, expand=True), 14, (0, 10), 0.35)


INV, INVM = invite_img(), invite_img(True)


def small(t, k=0.62):
    im, pad = t
    return im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS), int(pad * k)


INVS, INVMS = small(INV), small(INVM)
CH = [(3.2, "me", ["Тўй таклифномаси ёз.", "Чиройли, ҳурмат билан!"]), (6.9, "ai", ["Dear Madam,", "you are cordially", "invited! 🎉"[:-2]])]


def inv_fly(fr, t, t0):
    k = min(1, (t - t0) / 0.6)
    e = 1 - (1 - k) ** 3
    im, pad = INVS
    paste_scaled(fr, im, -200 + e * 510, 640 - 80 * math.sin(e * math.pi), 1.0, "center")


lib.SHOTS = [
    (0.0, 3.10, BG, [ch("anvar_s", 0.0, 540, s=0.92), ui(big_banner(["ДАДАМ ТАКЛИФНОМАНИ", "ChatGPT'ГА ЁЗДИРДИ!"], hl=1, size=80), 0.05, 540, 240)], None, "punch"),
    (3.10, 9.60, BGB, [("phone", 3.1, None, dict(msgs=CH)), ch("anvar_h", 3.3, 880, y=1800, s=0.5)], None, None),
    (9.60, 12.95, BG, [ch("anvar_h", 9.6, 540, s=0.95), ui(big_banner(["«ЗЎР! ИНГЛИЗЧА,", "ЗАМОНАВИЙ!»"], bg=YEL, fg=(20, 20, 20), rot=3), 10.7, 540, 230)], None, "punch"),
    (12.95, 15.25, BG, [ch("xola_look", 12.95, 790, s=0.85), ("custom", 13.0, None, dict(fn=inv_fly)),
                        ui(pill("МУКАРРАМ ХОЛАГА БОРДИ...", (15, 15, 15)), 13.7, 540, 250)], None, "slowzoom"),
    (15.25, 19.10, BG, [ch("xola_shock", 15.25, 740, s=0.98), ui(INVMS, 15.4, 300, 400),
                        ui(big_banner(["МАДАМ?!"], bg=RED, size=130, rot=-4), 16.3, 540, 200),
                        ui(pill("МЕН МУКАРРАМ ХОЛАМАН!", (15, 15, 15)), 17.9, 540, 1110)], None, "shake"),
    (19.10, 20.45, BG, [ch("xola_look", 19.1, 540, s=1.06), ui(big_banner(["ТЎЙГА", "БОРМАЙМАН!"], bg=RED, size=120, rot=3), 19.15, 540, 230)], None, "punch"),
    (20.45, 24.60, BG, [ui(INV, 20.5, 540, 760), ui(big_banner(["ИИ ЁЗАДИ —", "ҲУРМАТНИ ЎЗИНГИЗ ҚЎШИНГ!"], hl=1, size=72, rot=-2), 21.0, 540, 230)], "talk", None),
    (24.60, T, BG, [ch("anvar_h", 24.6, 290, s=0.74), ch("xola_shock", 24.6, 790, s=0.74),
                    ("vs", 25.3, None, dict(labels=(("МУМКИН", 290, GRN2), ("ЙЎҚ", 790, RED)))),
                    ui(big_banner(["ИИ ЁЗСА БЎЛАДИМИ?"], bg=RED, size=96, rot=-3), 24.65, 540, 230)], "talk", "punch"),
]
if __name__ == "__main__":
    lib.run("/home/claude/reels/2026-12-04_taklifnoma_silent.mp4", sys.argv)
