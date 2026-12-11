"""University classroom background -> png/bg_sinf.png"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from engine import font
W, H = 1080, 1920
im = Image.new("RGB", (W, H), (222, 214, 190))
d = ImageDraw.Draw(im)
for y in range(0, 1250):
    c = int(226 - y * 0.025)
    d.line((0, y, W, y), fill=(c - 6, c, c - 30))
# window
d.rectangle((830, 260, 1060, 760), fill=(170, 210, 235), outline=(120, 90, 60), width=14)
d.line((945, 260, 945, 760), fill=(120, 90, 60), width=10); d.line((830, 510, 1060, 510), fill=(120, 90, 60), width=10)
# blackboard
d.rectangle((40, 330, 790, 900), fill=(120, 84, 50))
d.rectangle((62, 352, 768, 878), fill=(38, 82, 62))
f = font(58, 600, 100)
d.text((110, 400), "Mavzu:", font=f, fill=(235, 235, 225))
d.text((110, 480), "«Mening qahramonim»", font=f, fill=(255, 235, 140))
d.line((110, 570, 650, 570), fill=(220, 220, 210), width=4)
d.rectangle((60, 880, 770, 900), fill=(150, 110, 70))
# clock
d.ellipse((380, 150, 500, 270), fill=(250, 250, 245), outline=(60, 60, 60), width=8)
d.line((440, 210, 440, 172), fill=(30, 30, 30), width=6); d.line((440, 210, 470, 220), fill=(30, 30, 30), width=6)
# floor
d.rectangle((0, 1250, W, H), fill=(176, 132, 90))
for y in range(1280, H, 70):
    d.line((0, y, W, y), fill=(156, 114, 76), width=4)
d.rectangle((0, 1230, W, 1260), fill=(120, 84, 56))
# desks (back row)
for x in range(-60, W, 300):
    d.rounded_rectangle((x + 20, 1380, x + 270, 1440), 10, fill=(200, 150, 96), outline=(110, 72, 40), width=5)
    d.rectangle((x + 40, 1440, x + 56, 1560), fill=(110, 72, 40)); d.rectangle((x + 234, 1440, x + 250, 1560), fill=(110, 72, 40))
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "png", "bg_sinf.png"))
print("ok")
