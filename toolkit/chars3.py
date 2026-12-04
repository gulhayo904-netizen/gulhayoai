"""Buva (grandpa) stickers + yard background for the 'Buva va sun'iy intellekt' series."""
from assets import render, sticker, eye, doppi, INK, OUT, painterly

SK = '<radialGradient id="sk" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stop-color="#f0c8a4"/><stop offset="1" stop-color="#d69a72"/></radialGradient>'


def chapan_defs():
    s = '<pattern id="chp" width="44" height="200" patternUnits="userSpaceOnUse"><rect width="44" height="200" fill="#2f4f8f"/>'
    s += '<rect x="0" width="10" height="200" fill="#c8a24a"/><rect x="18" width="6" height="200" fill="#8e2a2a"/><rect x="30" width="4" height="200" fill="#e9dcc0"/></pattern>'
    return s


def buva(pose="phone"):
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 1100"><defs>{SK}{chapan_defs()}</defs><g stroke-linejoin="round" stroke-linecap="round">'
    # legs / boots
    g += f'<path d="M200 900 L196 1030 L290 1032 L300 940 L310 1032 L404 1030 L400 900 Z" fill="#3b3330" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M186 1030 Q180 1060 220 1062 L292 1062 L292 1030 Z M308 1030 L308 1062 L380 1062 Q420 1060 414 1030 Z" fill="#1f1a17" stroke="{INK}" stroke-width="5"/>'
    # chapan (long striped robe)
    g += f'<path d="M170 420 Q120 700 140 930 L460 930 Q480 700 430 420 Q300 380 170 420 Z" fill="url(#chp)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M260 420 L300 930 L340 420" fill="#f1ece0" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M150 640 Q300 668 450 640 L452 678 Q300 706 148 678 Z" fill="#7a2a2a" stroke="{INK}" stroke-width="5"/>'
    # arms
    if pose == "phone":
        g += f'<path d="M180 440 Q130 560 190 640 L270 600 L250 560 L215 580 Q200 520 222 470 Z" fill="url(#chp)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M420 440 Q470 560 410 640 L330 600 L350 560 L385 580 Q400 520 378 470 Z" fill="url(#chp)" stroke="{INK}" stroke-width="6"/>'
        g += f'<rect x="252" y="500" width="96" height="150" rx="16" fill="#1c1d22" stroke="{INK}" stroke-width="6"/><rect x="262" y="514" width="76" height="120" rx="8" fill="#10a37f"/>'
        g += '<circle cx="300" cy="574" r="22" fill="none" stroke="#fff" stroke-width="6"/>'
        g += f'<ellipse cx="262" cy="610" rx="26" ry="22" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="338" cy="610" rx="26" ry="22" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    elif pose == "joy":
        g += f'<path d="M180 440 Q100 420 80 320 L130 300 Q150 380 220 400 Z" fill="url(#chp)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M420 440 Q500 420 520 320 L470 300 Q450 380 380 400 Z" fill="url(#chp)" stroke="{INK}" stroke-width="6"/>'
        g += f'<ellipse cx="104" cy="296" rx="30" ry="32" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="496" cy="296" rx="30" ry="32" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    elif pose == "shock":
        g += f'<path d="M180 440 Q140 560 230 560 L290 520 L268 492 L232 512 Q215 480 222 470 Z" fill="url(#chp)" stroke="{INK}" stroke-width="6"/>'
        g += f'<ellipse cx="282" cy="506" rx="30" ry="26" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
        g += f'<path d="M420 440 Q470 560 410 640 L360 640 L350 600 L385 600 Q400 520 378 470 Z" fill="url(#chp)" stroke="{INK}" stroke-width="6"/>'
        g += f'<rect x="330" y="560" width="70" height="110" rx="12" fill="#1c1d22" stroke="{INK}" stroke-width="5" transform="rotate(14 365 615)"/>'
        g += f'<ellipse cx="380" cy="640" rx="26" ry="22" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    else:  # sad: holds cane
        g += f'<path d="M180 440 Q140 600 190 700 L240 690 Q210 600 225 490 Z" fill="url(#chp)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M420 440 Q470 600 420 700 L370 690 Q395 600 378 490 Z" fill="url(#chp)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M398 700 L410 1050" stroke="#6b4423" stroke-width="14"/><path d="M380 700 Q398 670 420 700" stroke="#6b4423" stroke-width="14" fill="none"/>'
        g += f'<ellipse cx="214" cy="712" rx="26" ry="24" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="398" cy="712" rx="26" ry="24" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    # head
    g += f'<ellipse cx="200" cy="260" rx="20" ry="28" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="400" cy="260" rx="20" ry="28" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M205 200 Q205 112 300 110 Q395 112 395 200 L398 290 Q392 360 300 366 Q208 360 202 290 Z" fill="url(#sk)" stroke="{INK}" stroke-width="6"/>'
    # white beard
    g += f'<path d="M206 270 Q210 330 240 380 Q268 440 300 452 Q332 440 360 380 Q390 330 394 270 Q370 320 340 318 Q300 300 260 318 Q230 320 206 270 Z" fill="#f4f2ee" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M256 312 Q280 296 300 306 Q320 296 344 312 Q330 326 300 318 Q270 326 256 312 Z" fill="#e4e0d8" stroke="{INK}" stroke-width="3"/>'
    g += doppi(300, 176, 214, 92)
    # brows (white), eyes
    g += '<path d="M236 214 Q258 198 284 206" stroke="#f4f2ee" stroke-width="14" fill="none"/><path d="M316 206 Q342 198 364 214" stroke="#f4f2ee" stroke-width="14" fill="none"/>'
    g += '<path d="M236 214 Q258 198 284 206 M316 206 Q342 198 364 214" stroke="#9a948a" stroke-width="2" fill="none"/>'
    if pose == "joy":
        g += f'<path d="M244 240 Q260 224 276 240" stroke="{INK}" stroke-width="6" fill="none"/><path d="M324 240 Q340 224 356 240" stroke="{INK}" stroke-width="6" fill="none"/>'
        g += '<path d="M226 252 Q220 272 228 280 Q238 276 236 260 Z M374 252 Q380 272 372 280 Q362 276 364 260 Z" fill="#7fd0f5" stroke="#2a6f99" stroke-width="3"/>'
    elif pose == "shock":
        g += eye(260, 240, 15) + eye(340, 240, 15)
    elif pose == "sad":
        g += eye(260, 244, 13, (0, 4), lid=12) + eye(340, 244, 13, (0, 4), lid=12)
        g += '<path d="M232 210 Q258 214 284 200" stroke="#f4f2ee" stroke-width="12" fill="none"/><path d="M316 200 Q342 214 368 210" stroke="#f4f2ee" stroke-width="12" fill="none"/>'
    else:
        g += eye(260, 242, 13, (0, 7)) + eye(340, 242, 13, (0, 7))
    # wrinkles + nose
    g += '<path d="M226 262 Q236 272 230 284 M374 262 Q364 272 370 284" stroke="#b9805e" stroke-width="3" fill="none"/>'
    g += f'<path d="M300 246 Q278 276 286 292 Q300 302 316 292 Q324 276 300 246 Z" fill="#d98e64" stroke="{INK}" stroke-width="5"/>'
    # mouth in beard
    if pose == "joy":
        g += f'<path d="M272 330 Q300 366 328 330 Z" fill="#7a2e22" stroke="{INK}" stroke-width="5"/>'
    elif pose == "shock":
        g += f'<ellipse cx="300" cy="338" rx="18" ry="16" fill="#5a1a1a" stroke="{INK}" stroke-width="5"/>'
    elif pose == "sad":
        g += f'<path d="M278 342 Q300 328 322 342" stroke="{INK}" stroke-width="6" fill="none"/>'
    else:
        g += f'<path d="M280 334 Q300 342 320 334" stroke="{INK}" stroke-width="6" fill="none"/>'
    g += '</g></svg>'
    return g


def bg_hovli():
    W, H = 1080, 1920
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6a65a"/><stop offset="1" stop-color="#ffe0a8"/></linearGradient>'
    g += '<linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9a679"/><stop offset="1" stop-color="#e2c79c"/></linearGradient></defs>'
    g += f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    g += '<circle cx="820" cy="300" r="90" fill="#fff1c9" opacity="0.9"/>'
    # mud-brick wall
    g += '<rect x="0" y="560" width="1080" height="480" fill="#d9b48a" stroke="#8a6440" stroke-width="6"/>'
    for y in range(580, 1040, 46):
        for x in range((y // 46 % 2) * 60, 1080, 120):
            g += f'<rect x="{x}" y="{y}" width="110" height="40" fill="#cfa77a" stroke="#a88159" stroke-width="2"/>'
    # wooden gate (carved, blue)
    g += '<rect x="560" y="520" width="420" height="520" rx="10" fill="#2d6fb8" stroke="#163a66" stroke-width="10"/>'
    g += '<path d="M770 520 L770 1040" stroke="#163a66" stroke-width="10"/>'
    for gx in (600, 810):
        for gy in (570, 700, 830):
            g += f'<rect x="{gx}" y="{gy}" width="130" height="100" rx="8" fill="#3b82c9" stroke="#163a66" stroke-width="5"/><circle cx="{gx+65}" cy="{gy+50}" r="22" fill="none" stroke="#f2c94c" stroke-width="5"/>'
    g += '<circle cx="750" cy="790" r="12" fill="#f2c94c" stroke="#7a5a10" stroke-width="3"/><circle cx="790" cy="790" r="12" fill="#f2c94c" stroke="#7a5a10" stroke-width="3"/>'
    # apricot tree in blossom
    g += '<path d="M200 1040 Q190 800 230 640 Q260 560 220 470 M230 640 Q300 560 380 520 M215 720 Q140 640 90 600" stroke="#5a3d24" stroke-width="34" fill="none" stroke-linecap="round"/>'
    import random
    r = random.Random(3)
    for _ in range(170):
        x, y = r.uniform(20, 470), r.uniform(330, 720)
        if ((x - 240) / 240) ** 2 + ((y - 520) / 200) ** 2 < 1:
            c = r.choice(["#ffd1dc", "#ffffff", "#ffb7c9", "#ffe4ec"])
            g += f'<circle cx="{x}" cy="{y}" r="{r.uniform(9,17)}" fill="{c}" stroke="#e48aa4" stroke-width="2"/>'
    # ground + supa (bench)
    g += f'<rect x="0" y="1040" width="{W}" height="{H-1040}" fill="url(#gr)"/>'
    g += '<rect x="40" y="1300" width="460" height="60" fill="#8a5a2b" stroke="#4a2e14" stroke-width="6"/><rect x="60" y="1360" width="30" height="120" fill="#6b4423"/><rect x="450" y="1360" width="30" height="120" fill="#6b4423"/>'
    g += '<rect x="60" y="1270" width="420" height="36" rx="10" fill="#b8423a" stroke="#6e1f19" stroke-width="4"/>'
    g += '</svg>'
    return g


if __name__ == "__main__":
    for p in ("phone", "sad", "shock", "joy"):
        sticker(render(buva(p), f"buva_{p}", 600, 1100)).save(f"{OUT}/buva_{p}.png")
    painterly(render(bg_hovli(), "bg_hovli", 1080, 1920)).save(f"{OUT}/bg_hovli.png")
    print("ok")
