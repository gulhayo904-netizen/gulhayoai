"""Kelin, qaynona and plov stickers for the day-1 reel."""
from assets import render, sticker, eye, INK, OUT

SK = '''<radialGradient id="sk" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stop-color="#f6d2b4"/><stop offset="1" stop-color="#e2a982"/></radialGradient>'''


def atlas_defs():
    # khan-atlas ikat pattern
    s = '<pattern id="atlas" width="80" height="160" patternUnits="userSpaceOnUse">'
    s += '<rect width="80" height="160" fill="#2c7bbf"/>'
    s += '<path d="M0 0 Q20 40 0 80 Q20 120 0 160 L28 160 Q48 120 28 80 Q48 40 28 0 Z" fill="#f2c94c"/>'
    s += '<path d="M40 0 Q60 40 40 80 Q60 120 40 160 L62 160 Q82 120 62 80 Q82 40 62 0 Z" fill="#d6336c"/>'
    s += '<path d="M28 0 Q48 40 28 80 Q48 120 28 160 L40 160 Q60 120 40 80 Q60 40 40 0 Z" fill="#fff"/>'
    s += '</pattern>'
    return s


def kelin(pose="phone"):
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 1100"><defs>{SK}{atlas_defs()}</defs><g stroke-linejoin="round" stroke-linecap="round">'
    # long dress (atlas)
    g += f'<path d="M190 420 Q140 700 120 1040 L480 1040 Q460 700 410 420 Q300 390 190 420 Z" fill="url(#atlas)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M120 1040 Q300 1070 480 1040" fill="none" stroke="{INK}" stroke-width="6"/>'
    # neck
    g += f'<path d="M265 330 L265 420 Q300 440 335 420 L335 330 Z" fill="#e2a982" stroke="{INK}" stroke-width="5"/>'
    # arms
    if pose == "phone":
        g += f'<path d="M190 440 Q140 560 190 640 L270 600 L250 560 L215 580 Q200 520 222 470 Z" fill="url(#atlas)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M410 440 Q460 560 410 640 L330 600 L350 560 L385 580 Q400 520 378 470 Z" fill="url(#atlas)" stroke="{INK}" stroke-width="6"/>'
        g += f'<rect x="250" y="500" width="100" height="150" rx="16" fill="#1c1d22" stroke="{INK}" stroke-width="6"/><rect x="260" y="514" width="80" height="120" rx="8" fill="#10a37f"/>'
        g += '<circle cx="300" cy="574" r="22" fill="none" stroke="#fff" stroke-width="6"/>'
        g += f'<ellipse cx="262" cy="610" rx="26" ry="22" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="338" cy="610" rx="26" ry="22" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    elif pose == "happy":
        g += f'<path d="M195 440 Q120 380 110 260 L160 250 Q175 350 230 400 Z" fill="url(#atlas)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M405 440 Q480 380 490 260 L440 250 Q425 350 370 400 Z" fill="url(#atlas)" stroke="{INK}" stroke-width="6"/>'
        g += f'<ellipse cx="134" cy="236" rx="30" ry="34" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="466" cy="236" rx="30" ry="34" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    else:  # plead: hands together at chest
        g += f'<path d="M190 440 Q150 560 230 600 L285 560 L262 530 L230 550 Q215 510 225 470 Z" fill="url(#atlas)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M410 440 Q450 560 370 600 L315 560 L338 530 L370 550 Q385 510 375 470 Z" fill="url(#atlas)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M272 470 Q300 440 328 470 L322 560 Q300 576 278 560 Z" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><path d="M300 452 L300 566" stroke="{INK}" stroke-width="3"/>'
    # braid behind
    g += f'<path d="M370 200 Q420 330 392 470" stroke="#241a15" stroke-width="34" fill="none"/>'
    # face
    g += f'<path d="M300 92 C376 92 398 150 396 210 C394 282 360 326 300 332 C240 326 206 282 204 210 C202 150 224 92 300 92 Z" fill="url(#sk)" stroke="{INK}" stroke-width="6"/>'
    # hair front + headscarf (pink, tied back)
    g += f'<path d="M206 200 Q210 110 300 104 Q390 110 394 200 Q380 150 300 146 Q220 150 206 200 Z" fill="#241a15" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M196 196 Q196 70 300 62 Q404 70 404 196 Q392 132 300 126 Q208 132 196 196 Z" fill="#ff8fb8" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M398 150 Q450 170 470 230 Q440 220 420 200 Q440 250 430 290 Q404 240 396 196 Z" fill="#ff8fb8" stroke="{INK}" stroke-width="5"/>'
    for x, y in [(240, 100), (300, 84), (360, 100), (270, 118), (332, 116)]:
        g += f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" opacity="0.85"/>'
    # brows / eyes / mouth by pose
    if pose == "plead":
        g += '<path d="M236 188 Q258 176 282 180" stroke="#241a15" stroke-width="8" fill="none"/><path d="M318 180 Q342 176 364 188" stroke="#241a15" stroke-width="8" fill="none"/>'
        g += eye(260, 222, 15, (0, -3)) + eye(340, 222, 15, (0, -3))
        g += f'<path d="M280 288 Q300 276 320 288" stroke="{INK}" stroke-width="6" fill="none"/>'
        g += '<path d="M226 238 Q220 258 228 266 Q238 262 236 246 Z" fill="#7fd0f5" stroke="#2a6f99" stroke-width="3"/>'
    else:
        g += '<path d="M236 184 Q258 170 284 180" stroke="#241a15" stroke-width="8" fill="none"/><path d="M316 180 Q342 170 364 184" stroke="#241a15" stroke-width="8" fill="none"/>'
        if pose == "happy":
            g += f'<path d="M244 222 Q260 204 276 222" stroke="{INK}" stroke-width="6" fill="none"/><path d="M324 222 Q340 204 356 222" stroke="{INK}" stroke-width="6" fill="none"/>'
        else:
            g += eye(260, 222, 14, (0, 6)) + eye(340, 222, 14, (0, 6))
        g += f'<path d="M268 272 Q300 314 332 272 Z" fill="#9c3a3a" stroke="{INK}" stroke-width="5"/><path d="M276 276 L324 276 L320 286 L280 286 Z" fill="#fff"/>'
    g += f'<path d="M300 236 Q292 254 298 262 Q306 264 310 258" stroke="#b9805e" stroke-width="4" fill="none"/>'
    g += '<ellipse cx="236" cy="262" rx="18" ry="10" fill="#f08a9a" opacity="0.5"/><ellipse cx="364" cy="262" rx="18" ry="10" fill="#f08a9a" opacity="0.5"/>'
    g += '</g></svg>'
    return g


def qaynona(pose="look", dress=("#9b1d3a", "#6c1028"), scarf="#f7f5f0", trim="#e8b830"):
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 1100"><defs>{SK}'
    g += f'<linearGradient id="vel" x1="0" x2="1"><stop offset="0" stop-color="{dress[0]}"/><stop offset="1" stop-color="{dress[1]}"/></linearGradient></defs><g stroke-linejoin="round" stroke-linecap="round">'
    # plump velvet dress
    g += f'<path d="M170 430 Q90 720 110 1040 L490 1040 Q510 720 430 430 Q300 392 170 430 Z" fill="url(#vel)" stroke="{INK}" stroke-width="6"/>'
    g += '<path d="M240 440 L300 560 L360 440" fill="none" stroke="#e8b830" stroke-width="8"/>'
    g += '<path d="M116 990 Q300 1020 484 990" fill="none" stroke="#e8b830" stroke-width="10"/>'
    # white scarf drape over shoulders
    g += f'<path d="M180 250 Q140 420 170 470 Q300 520 430 470 Q460 420 420 250 Z" fill="#f7f5f0" stroke="{INK}" stroke-width="6"/>'
    # arms
    if pose == "shock":
        g += f'<path d="M175 460 Q120 380 170 300 L215 320 Q190 380 225 430 Z" fill="url(#vel)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M425 460 Q480 380 430 300 L385 320 Q410 380 375 430 Z" fill="url(#vel)" stroke="{INK}" stroke-width="6"/>'
    elif pose == "win":
        g += f'<path d="M175 460 Q120 560 170 660 L225 650 Q200 560 225 490 Z" fill="url(#vel)" stroke="{INK}" stroke-width="6"/>'
        g += f'<ellipse cx="198" cy="672" rx="30" ry="28" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
        g += f'<path d="M425 460 Q500 400 500 250 L450 250 Q450 360 380 420 Z" fill="url(#vel)" stroke="{INK}" stroke-width="6"/>'
        # open palm raised (5 fingers)
        g += f'<path d="M448 268 Q440 236 452 222 L446 168 Q446 154 458 156 Q466 158 466 170 L470 214 L470 150 Q472 138 482 138 Q492 140 492 152 L490 212 L496 156 Q498 144 508 146 Q518 150 516 162 L510 218 L522 180 Q526 168 536 172 Q544 178 540 190 L524 252 Q516 282 482 284 Q456 284 448 268 Z" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
        g += f'<path d="M452 236 Q430 222 426 206 Q424 194 436 196 Q448 206 456 222" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    else:  # look: hands on belly
        g += f'<path d="M175 460 Q140 600 230 640 L280 600 L262 570 L230 590 Q215 540 225 490 Z" fill="url(#vel)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M425 460 Q460 600 370 640 L320 600 L338 570 L370 590 Q385 540 375 490 Z" fill="url(#vel)" stroke="{INK}" stroke-width="6"/>'
        g += f'<ellipse cx="282" cy="610" rx="30" ry="24" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="318" cy="610" rx="30" ry="24" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    # face (rounder, older)
    g += f'<path d="M300 110 C384 110 408 170 406 230 C404 300 366 346 300 350 C234 346 196 300 194 230 C192 170 216 110 300 110 Z" fill="url(#sk)" stroke="{INK}" stroke-width="6"/>'
    # scarf around face
    g += f'<path d="M182 260 Q160 120 300 70 Q440 120 418 260 Q414 300 400 330 Q408 230 392 180 Q360 128 300 126 Q240 128 208 180 Q192 230 200 330 Q186 300 182 260 Z" fill="#f7f5f0" stroke="{INK}" stroke-width="6"/>'
    g += '<path d="M220 110 Q300 90 380 110" stroke="#d9d4c8" stroke-width="4" fill="none"/>'
    # wrinkles
    g += '<path d="M232 300 Q240 316 252 320 M368 300 Q360 316 348 320" stroke="#c98a66" stroke-width="3" fill="none"/>'
    # brows, eyes behind glasses
    if pose == "shock":
        g += '<path d="M232 176 Q258 160 282 172" stroke="#8a8580" stroke-width="8" fill="none"/><path d="M318 172 Q342 160 368 176" stroke="#8a8580" stroke-width="8" fill="none"/>'
        g += eye(258, 222, 17) + eye(342, 222, 17)
    elif pose == "win":
        g += '<path d="M232 188 Q258 176 282 186" stroke="#8a8580" stroke-width="8" fill="none"/><path d="M318 186 Q342 176 368 188" stroke="#8a8580" stroke-width="8" fill="none"/>'
        g += f'<path d="M242 226 Q258 210 274 226" stroke="{INK}" stroke-width="6" fill="none"/><path d="M326 226 Q342 210 358 226" stroke="{INK}" stroke-width="6" fill="none"/>'
    else:
        g += '<path d="M232 196 Q258 194 282 200" stroke="#8a8580" stroke-width="8" fill="none"/><path d="M318 200 Q342 194 368 196" stroke="#8a8580" stroke-width="8" fill="none"/>'
        g += eye(258, 226, 14, (6, 2), lid=10) + eye(342, 226, 14, (6, 2), lid=10)
    # glasses
    g += f'<circle cx="258" cy="224" r="34" fill="#cfe8ff" fill-opacity="0.18" stroke="#7a4b1e" stroke-width="7"/><circle cx="342" cy="224" r="34" fill="#cfe8ff" fill-opacity="0.18" stroke="#7a4b1e" stroke-width="7"/>'
    g += '<path d="M292 222 Q300 214 308 222" stroke="#7a4b1e" stroke-width="6" fill="none"/>'
    # nose
    g += f'<path d="M300 236 Q284 272 292 282 Q302 290 314 280" stroke="#b9805e" stroke-width="5" fill="none"/>'
    # mouth
    if pose == "shock":
        g += f'<ellipse cx="300" cy="318" rx="30" ry="22" fill="#5a1a1a" stroke="{INK}" stroke-width="5"/><ellipse cx="300" cy="328" rx="16" ry="8" fill="#e0606a"/>'
        g += f'<ellipse cx="196" cy="296" rx="30" ry="34" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="404" cy="296" rx="30" ry="34" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    elif pose == "win":
        g += f'<path d="M264 300 Q300 346 336 300 Z" fill="#7a2e22" stroke="{INK}" stroke-width="5"/><path d="M272 304 L328 304 L324 314 L276 314 Z" fill="#f4e7b0"/>'
    else:
        g += f'<path d="M276 312 Q300 302 324 312" stroke="{INK}" stroke-width="6" fill="none"/>'
    g += '<ellipse cx="232" cy="276" rx="18" ry="10" fill="#f08a7a" opacity="0.45"/><ellipse cx="368" cy="276" rx="18" ry="10" fill="#f08a7a" opacity="0.45"/>'
    g += '</g></svg>'
    return g.replace("#f7f5f0", scarf).replace("#e8b830", trim)


def plov():
    g = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 420"><g stroke-linejoin="round" stroke-linecap="round">'
    # lagan plate
    g += f'<ellipse cx="350" cy="250" rx="330" ry="150" fill="#2b5fae" stroke="{INK}" stroke-width="7"/>'
    g += '<ellipse cx="350" cy="250" rx="290" ry="122" fill="#f7f3ea"/>'
    for i in range(12):
        import math
        a = i * math.pi / 6
        g += f'<circle cx="{350+310*math.cos(a)}" cy="{250+136*math.sin(a)}" r="10" fill="#f2c94c"/>'
    # rice mound
    g += f'<path d="M110 250 Q140 120 350 100 Q560 120 590 250 Q350 320 110 250 Z" fill="#f4d58a" stroke="{INK}" stroke-width="6"/>'
    import random
    r = random.Random(4)
    for _ in range(140):
        x, y = r.uniform(150, 550), r.uniform(130, 260)
        if ((x - 350) / 230) ** 2 + ((y - 250) / 130) ** 2 < 1:
            c = r.choice(["#fff4cc", "#e9b84a", "#ff8a2a", "#ff8a2a"])
            g += f'<rect x="{x}" y="{y}" width="{r.uniform(10,22)}" height="6" rx="3" fill="{c}" transform="rotate({r.uniform(-40,40)} {x} {y})"/>'
    # meat chunks
    for x, y in [(290, 150), (390, 160), (340, 120)]:
        g += f'<path d="M{x-34} {y} Q{x-30} {y-26} {x} {y-24} Q{x+34} {y-20} {x+30} {y+8} Q{x} {y+22} {x-34} {y} Z" fill="#7a3b1e" stroke="{INK}" stroke-width="4"/>'
    # garlic head
    g += f'<path d="M440 118 Q470 90 496 118 Q508 146 468 152 Q430 146 440 118 Z" fill="#f6efe0" stroke="{INK}" stroke-width="4"/><path d="M468 96 L468 84" stroke="{INK}" stroke-width="4"/>'
    # steam
    for x in (270, 350, 430):
        g += f'<path d="M{x} 90 Q{x-20} 60 {x} 36 Q{x+20} 12 {x} -10" stroke="#ffffff" stroke-width="10" fill="none" opacity="0.8"/>'
    g += '</g></svg>'
    return g


def tomatoes():
    import random
    r = random.Random(7)
    g = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 380"><g stroke-linejoin="round" stroke-linecap="round">'
    g += f'<path d="M40 200 L660 200 L620 370 L80 370 Z" fill="#b5793f" stroke="{INK}" stroke-width="7"/>'
    g += '<path d="M60 260 L640 260 M70 315 L630 315" stroke="#8a5629" stroke-width="5"/>'
    pts = []
    for row, (y, n, x0) in enumerate([(190, 9, 80), (150, 8, 115), (112, 7, 150), (76, 5, 215)]):
        for i in range(n):
            pts.append((x0 + i * 66 + r.uniform(-6, 6), y + r.uniform(-5, 5)))
    for x, y in pts:
        g += f'<circle cx="{x}" cy="{y}" r="38" fill="#e3342f" stroke="{INK}" stroke-width="5"/>'
        g += f'<ellipse cx="{x-12}" cy="{y-14}" rx="10" ry="6" fill="#ff8a80" opacity="0.8"/>'
        g += f'<path d="M{x-12} {y-34} L{x} {y-26} L{x+12} {y-34} L{x+4} {y-40} L{x-4} {y-40} Z" fill="#2f8f3a" stroke="{INK}" stroke-width="3"/>'
    g += '</g></svg>'
    return g


def bg_bazaar():
    W, H = 1080, 1920
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fb7f0"/><stop offset="1" stop-color="#cfe9ff"/></linearGradient>'
    g += '<linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9c29a"/><stop offset="1" stop-color="#e8d6b2"/></linearGradient></defs>'
    g += f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    for cx, cy, s in [(180, 200, 1), (760, 150, 1.3)]:
        g += f'<g transform="translate({cx} {cy}) scale({s})" fill="#fff"><circle cx="0" cy="0" r="40"/><circle cx="45" cy="-15" r="50"/><circle cx="95" cy="5" r="38"/><rect x="-10" y="0" width="115" height="38" rx="19"/></g>'
    # big gate sign
    # stalls
    cols = [("#e3342f", "#fff"), ("#2f8f3a", "#fff"), ("#f2a33a", "#fff"), ("#2d6fb8", "#fff")]
    for i in range(4):
        x = 20 + i * 265
        c1, c2 = cols[i]
        g += f'<rect x="{x+10}" y="600" width="240" height="420" fill="#c99a63" stroke="#6b4423" stroke-width="6"/>'
        for k in range(6):
            g += f'<path d="M{x+k*42} 520 L{x+k*42+42} 520 L{x+k*42+42} 610 Q{x+k*42+21} 640 {x+k*42} 610 Z" fill="{c1 if k%2==0 else c2}" stroke="#6b4423" stroke-width="4"/>'
        for j in range(3):
            for k in range(4):
                fc = ["#f2c94c", "#7bc043", "#ff8a3d", "#9b59b6"][(i + j + k) % 4]
                g += f'<circle cx="{x+50+k*55}" cy="{720+j*90}" r="26" fill="{fc}" stroke="#6b4423" stroke-width="3"/>'
    g += f'<rect x="0" y="1020" width="{W}" height="{H-1020}" fill="url(#gr)"/>'
    for k in range(0, 14):
        g += f'<path d="M{k*90-200} {H} L{540+(k*90-740)*0.35} 1020" stroke="#c4a878" stroke-width="3" opacity="0.6"/>'
    g += '</svg>'
    return g


if __name__ == "__main__" and "extra" in __import__("sys").argv:
    from assets import painterly
    painterly(render(bg_bazaar(), "bg_bazaar", 1080, 1920)).save(f"{OUT}/bg_bazaar.png")
    sticker(render(tomatoes(), "tomatoes", 700, 380)).save(f"{OUT}/tomatoes.png")
    for p in ("look", "shock", "win"):
        sticker(render(qaynona(p, ("#2f8f5b", "#1f6b42"), "#ffd166", "#ffffff"), f"opa_{p}", 600, 1100)).save(f"{OUT}/opa_{p}.png")
    for p in ("look", "shock", "win"):
        sticker(render(qaynona(p, ("#5b3fa0", "#3c2775"), "#f7f5f0", "#e8b830"), f"xola_{p}", 600, 1100)).save(f"{OUT}/xola_{p}.png")
    print("extra ok")
elif __name__ == "__main__":
    for p in ("phone", "happy", "plead"):
        sticker(render(kelin(p), f"kelin_{p}", 600, 1100)).save(f"{OUT}/kelin_{p}.png")
    for p in ("look", "shock", "win"):
        sticker(render(qaynona(p), f"qay_{p}", 600, 1100)).save(f"{OUT}/qay_{p}.png")
    sticker(render(plov(), "plov", 700, 420)).save(f"{OUT}/plov.png")
    print("ok")
