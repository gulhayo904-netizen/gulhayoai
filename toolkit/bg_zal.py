"""School assembly hall background -> png/bg_zal.png"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from engine import font, text_size
W, H = 1080, 1920
im = Image.new("RGB", (W, H), (236, 222, 196))
d = ImageDraw.Draw(im)
# back wall gradient
for y in range(0, 1150):
    c = int(232 - y * 0.03)
    d.line((0, y, W, y), fill=(c, c - 14, c - 40))
# curtains
for x0, x1 in ((0, 230), (850, W)):
    d.rectangle((x0, 0, x1, 1150), fill=(150, 26, 40))
    for k in range(x0 + 20, x1, 46):
        d.line((k, 0, k, 1150), fill=(118, 16, 30), width=10)
d.rectangle((0, 0, W, 120), fill=(150, 26, 40))
for k in range(0, W, 90):
    d.pieslice((k, 70, k + 90, 170), 0, 180, fill=(150, 26, 40))
d.line((0, 120, W, 120), fill=(230, 180, 60), width=8)
# bunting flags
cols=[(214,48,49),(255,204,51),(30,90,160),(16,163,127)]
for i,x in enumerate(range(240,850,52)):
    d.polygon([(x,170),(x+44,170),(x+22,222)],fill=cols[i%4])
d.line((230,170,850,170),fill=(90,60,40),width=4)
# stage floor
d.polygon([(0, 1150), (W, 1150), (W, 1260), (0, 1260)], fill=(150, 96, 52))
for y in range(1160, 1260, 22):
    d.line((0, y, W, y), fill=(128, 80, 42), width=3)
d.rectangle((0, 1260, W, 1300), fill=(96, 58, 30))
# hall floor + chair rows
d.rectangle((0, 1300, W, H), fill=(196, 160, 118))
for r, y in enumerate((1700, 1820)):
    for x in range(-40, W, 150):
        d.rounded_rectangle((x + 10, y, x + 130, y + 140), 18, fill=(46, 92, 150), outline=(30, 60, 100), width=4)
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "png", "bg_zal.png"))
print("ok")
