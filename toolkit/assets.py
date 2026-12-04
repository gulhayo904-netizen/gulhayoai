"""Cartoon sticker characters and backgrounds, drawn as SVG and rendered with rsvg-convert."""
import subprocess, os, random
from PIL import Image, ImageFilter, ImageChops, ImageDraw
import numpy as np

OUT = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "png")
os.makedirs(OUT, exist_ok=True)
INK = "#2b1d14"


def render(svg, name, w, h):
    p = f"/tmp/svg_{name}.svg"
    open(p, "w").write(svg)
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), "-o", f"{OUT}/{name}_raw.png", p], check=True)
    return Image.open(f"{OUT}/{name}_raw.png").convert("RGBA")


def sticker(im, border=14, shadow=True):
    """White sticker outline + soft drop shadow around the alpha shape."""
    pad = border * 3
    W, H = im.size
    base = Image.new("RGBA", (W + 2 * pad, H + 2 * pad), (0, 0, 0, 0))
    base.paste(im, (pad, pad), im)
    a = base.split()[3]
    grown = a.filter(ImageFilter.MaxFilter(border * 2 + 1 if border * 2 + 1 <= 31 else 31))
    if border * 2 + 1 > 31:
        for _ in range((border * 2) // 30):
            grown = grown.filter(ImageFilter.MaxFilter(31))
    grown = grown.filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 90 else int(v * 2.8))
    out = Image.new("RGBA", base.size, (0, 0, 0, 0))
    if shadow:
        sh = grown.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.35))
        shl = Image.new("RGBA", base.size, (40, 25, 10, 0))
        shl.putalpha(sh)
        out.alpha_composite(shl, (6, 10))
    white = Image.new("RGBA", base.size, (255, 255, 255, 0))
    white.putalpha(grown)
    out.alpha_composite(white)
    out.alpha_composite(base)
    bb = out.getbbox()
    return out.crop(bb)


def doppi(cx, cy, w, h):
    """Uzbek doppi (black with white pepper motifs). cx,cy = bottom centre."""
    x0, x1 = cx - w / 2, cx + w / 2
    top = cy - h
    s = f'''<path d="M{x0} {cy} L{x0+w*0.08} {top+h*0.18} Q{cx} {top-h*0.08} {x1-w*0.08} {top+h*0.18} L{x1} {cy} Q{cx} {cy+h*0.12} {x0} {cy} Z" fill="#1b1b1f" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M{x0+w*0.04} {cy-h*0.12} Q{cx} {cy-h*0.02} {x1-w*0.04} {cy-h*0.12}" fill="none" stroke="#f4f1e8" stroke-width="4"/>'''
    # pepper motifs
    for i, fx in enumerate([0.22, 0.5, 0.78]):
        px = x0 + w * fx
        py = cy - h * 0.48
        sc = w / 260
        flip = -1 if i == 2 else 1
        s += f'''<path transform="translate({px} {py}) scale({sc*flip} {sc})" d="M-22 26 C-30 -4 -6 -30 18 -26 C30 -24 32 -8 20 -4 C6 0 -2 6 -4 26 Z" fill="#f4f1e8"/>'''
        s += f'''<circle cx="{px + 24*sc*flip}" cy="{py-30*sc}" r="{4*sc}" fill="#f4f1e8"/>'''
    return s


def eye(x, y, r=13, look=(0, 0), lid=0):
    s = f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.2}" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    s += f'<circle cx="{x+look[0]}" cy="{y+look[1]}" r="{r*0.55}" fill="#24160e"/>'
    s += f'<circle cx="{x+look[0]-r*0.2}" cy="{y+look[1]-r*0.25}" r="{r*0.18}" fill="#fff"/>'
    if lid:
        s += f'<path d="M{x-r-2} {y-r*1.25} L{x+r+2} {y-r*1.25} L{x+r+2} {y-r*1.25+lid} Q{x} {y-r*1.25+lid+6} {x-r-2} {y-r*1.25+lid} Z" fill="#e2a070" stroke="{INK}" stroke-width="4"/>'
    return s


# ------------------------------------------------------------------ Анвар ака
def anvar(mood="stressed"):
    skin, skin_d = "#eab083", "#cf8c5f"
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 1100"><defs>'
    g += '<linearGradient id="jk" x1="0" x2="1"><stop offset="0" stop-color="#5a5f69"/><stop offset="0.6" stop-color="#454a53"/><stop offset="1" stop-color="#33373e"/></linearGradient>'
    g += '<linearGradient id="tr" x1="0" x2="1"><stop offset="0" stop-color="#5a4130"/><stop offset="1" stop-color="#3d2b1f"/></linearGradient>'
    g += '<radialGradient id="sk" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="#f3c39a"/><stop offset="1" stop-color="#d9946a"/></radialGradient>'
    g += '</defs><g stroke-linejoin="round" stroke-linecap="round">'
    # legs
    g += f'<path d="M185 700 L170 1000 L288 1003 L300 790 L312 1003 L430 1000 L415 700 Z" fill="url(#tr)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M300 790 L300 720" stroke="{INK}" stroke-width="4"/>'
    g += f'<path d="M225 760 Q240 880 232 990 M375 760 Q360 880 368 990" stroke="#2c1f16" stroke-width="3" fill="none" opacity="0.6"/>'
    g += f'<path d="M160 1000 Q150 1040 200 1045 L290 1045 Q300 1020 288 1000 Z" fill="#2f1d12" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M312 1000 Q300 1020 310 1045 L400 1045 Q450 1040 440 1000 Z" fill="#2f1d12" stroke="{INK}" stroke-width="6"/>'
    # torso: jacket + belly shirt
    g += f'<path d="M150 425 Q118 570 160 725 L440 725 Q482 570 450 425 Q300 372 150 425 Z" fill="url(#jk)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M238 405 Q300 395 362 405 Q430 560 388 718 L212 718 Q170 560 238 405 Z" fill="#f6f1e4" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M300 420 L300 690" stroke="#cfc6b2" stroke-width="3"/>'
    for y in (470, 540, 610):
        g += f'<circle cx="300" cy="{y}" r="5" fill="#bdb29a"/>'
    g += f'<rect x="214" y="684" width="172" height="26" rx="4" fill="#2a2522" stroke="{INK}" stroke-width="4"/><rect x="288" y="686" width="24" height="22" fill="#c9a24a" stroke="{INK}" stroke-width="3"/>'
    g += f'<path d="M238 405 L280 470 L300 420 L320 470 L362 405" fill="#f6f1e4" stroke="{INK}" stroke-width="5"/>'
    # neck
    g += f'<path d="M262 360 L262 410 Q300 430 338 410 L338 360 Z" fill="{skin_d}" stroke="{INK}" stroke-width="5"/>'

    # arms
    if mood == "stressed":
        # viewer-left arm holding phone in front of chest
        g += f'<path d="M165 440 Q110 520 118 610 Q130 650 175 640 L250 590 L232 550 L178 580 Q178 520 205 470 Z" fill="url(#jk)" stroke="{INK}" stroke-width="6"/>'
        g += f'<g transform="rotate(-18 250 545)"><rect x="222" y="470" width="62" height="112" rx="12" fill="#1c1d22" stroke="{INK}" stroke-width="5"/><rect x="229" y="480" width="48" height="88" rx="6" fill="#5fc3f0"/><rect x="235" y="490" width="30" height="8" rx="4" fill="#fff"/><rect x="235" y="506" width="36" height="8" rx="4" fill="#fff" opacity="0.8"/><rect x="235" y="522" width="22" height="8" rx="4" fill="#fff" opacity="0.8"/></g>'
        g += f'<ellipse cx="245" cy="585" rx="30" ry="24" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
        # viewer-right arm up scratching head
        g += f'<path d="M435 440 Q515 390 488 250 Q478 200 440 190 L420 236 Q446 250 444 300 Q430 370 400 410 Z" fill="url(#jk)" stroke="{INK}" stroke-width="6"/>'
    else:  # happy: thumbs up
        g += f'<path d="M165 440 Q118 540 140 690 L190 690 Q188 560 205 470 Z" fill="url(#jk)" stroke="{INK}" stroke-width="6"/>'
        g += f'<ellipse cx="165" cy="700" rx="30" ry="28" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
        g += f'<path d="M435 440 Q520 470 520 380 Q518 340 500 320 L462 330 Q472 370 468 390 Q445 410 410 412 Z" fill="url(#jk)" stroke="{INK}" stroke-width="6"/>'

    # head
    g += f'<ellipse cx="200" cy="255" rx="22" ry="30" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    g += f'<ellipse cx="400" cy="255" rx="22" ry="30" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M205 200 Q205 110 300 108 Q395 110 395 200 L398 290 Q392 370 300 378 Q208 370 202 290 Z" fill="url(#sk)" stroke="{INK}" stroke-width="6"/>'
    # stubble
    g += f'<path d="M215 300 Q230 372 300 376 Q370 372 385 300 Q360 345 300 348 Q240 345 215 300 Z" fill="#8a6a55" opacity="0.28"/>'
    g += doppi(300, 172, 214, 92)
    # brows + eyes
    if mood == "stressed":
        g += f'<path d="M236 205 Q258 196 285 186" stroke="#1d130c" stroke-width="13" fill="none"/>'
        g += f'<path d="M315 186 Q342 196 364 205" stroke="#1d130c" stroke-width="13" fill="none"/>'
        g += eye(262, 228, 15, (-4, 6), lid=8) + eye(338, 228, 15, (-4, 6), lid=8)
    else:
        g += f'<path d="M236 196 Q260 180 286 192" stroke="#1d130c" stroke-width="13" fill="none"/>'
        g += f'<path d="M314 192 Q340 180 364 196" stroke="#1d130c" stroke-width="13" fill="none"/>'
        g += f'<path d="M246 230 Q262 214 278 230" stroke="{INK}" stroke-width="6" fill="none"/><path d="M322 230 Q338 214 354 230" stroke="{INK}" stroke-width="6" fill="none"/>'
    # nose
    g += f'<path d="M300 232 Q272 262 280 285 Q300 300 322 285 Q330 262 300 232 Z" fill="#df9a6e" stroke="{INK}" stroke-width="5"/>'
    # mustache
    g += f'<path d="M250 305 Q262 280 300 292 Q338 280 350 305 Q356 322 338 318 Q318 312 300 306 Q282 312 262 318 Q244 322 250 305 Z" fill="#1d130c" stroke="{INK}" stroke-width="3"/>'
    # mouth
    if mood == "stressed":
        g += f'<path d="M276 340 Q288 330 300 338 Q312 330 324 340" stroke="{INK}" stroke-width="6" fill="none"/>'
        g += '<path d="M410 200 Q402 222 412 232 Q424 230 422 212 Z" fill="#7fd0f5" stroke="#2a6f99" stroke-width="3"/>'
        g += '<path d="M196 188 Q188 206 196 214 Q207 212 205 198 Z" fill="#7fd0f5" stroke="#2a6f99" stroke-width="3"/>'
    else:
        g += f'<path d="M268 326 Q300 368 332 326 Z" fill="#7a2e22" stroke="{INK}" stroke-width="5"/><path d="M276 330 L324 330 L320 340 L280 340 Z" fill="#fff"/>'
        g += '<ellipse cx="240" cy="290" rx="16" ry="10" fill="#f08a7a" opacity="0.45"/><ellipse cx="360" cy="290" rx="16" ry="10" fill="#f08a7a" opacity="0.45"/>'
    # hand on head / thumbs up (drawn last)
    if mood == "stressed":
        g += f'<path d="M370 96 Q420 70 462 104 Q486 140 462 200 Q432 226 410 206 Q378 150 370 96 Z" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
        g += f'<path d="M388 104 Q402 140 400 168 M408 92 Q424 132 424 186 M430 92 Q446 130 446 190" stroke="{INK}" stroke-width="3" fill="none"/>'
    else:
        g += f'<path d="M482 330 Q470 300 488 300 Q498 260 512 262 Q524 268 516 300 L536 302 Q552 310 540 330 Q548 344 534 352 Q540 366 522 368 L490 366 Q470 360 482 330 Z" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    g += '</g></svg>'
    return g


# ------------------------------------------------------------------ Жасур
def jasur():
    g = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 1100"><defs>'
    g += '<linearGradient id="hd" x1="0" x2="1"><stop offset="0" stop-color="#3aa7b6"/><stop offset="1" stop-color="#25798a"/></linearGradient>'
    g += '<linearGradient id="jn" x1="0" x2="1"><stop offset="0" stop-color="#4a6b9a"/><stop offset="1" stop-color="#2f4a72"/></linearGradient>'
    g += '<radialGradient id="sk" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="#f1c29b"/><stop offset="1" stop-color="#d6956b"/></radialGradient>'
    g += '</defs><g stroke-linejoin="round" stroke-linecap="round">'
    g += f'<path d="M215 680 L200 1005 L292 1008 L300 780 L308 1008 L400 1005 L385 680 Z" fill="url(#jn)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M190 1000 Q180 1046 230 1048 L296 1048 Q302 1022 292 1000 Z" fill="#f4f4f4" stroke="{INK}" stroke-width="6"/><path d="M196 1030 L296 1030" stroke="#c94a3a" stroke-width="5"/>'
    g += f'<path d="M308 1000 Q298 1022 304 1048 L370 1048 Q420 1046 410 1000 Z" fill="#f4f4f4" stroke="{INK}" stroke-width="6"/><path d="M304 1030 L404 1030" stroke="#c94a3a" stroke-width="5"/>'
    # torso hoodie
    g += f'<path d="M180 420 Q150 560 190 700 L410 700 Q450 560 420 420 Q300 380 180 420 Z" fill="url(#hd)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M250 410 Q300 450 350 410" stroke="{INK}" stroke-width="5" fill="none"/><path d="M285 440 L280 500 M315 440 L320 500" stroke="#f4f4f4" stroke-width="5"/>'
    g += f'<path d="M262 350 L262 410 Q300 425 338 410 L338 350 Z" fill="#cf8c5f" stroke="{INK}" stroke-width="5"/>'
    # arms holding laptop
    g += f'<path d="M185 440 Q140 540 170 620 L235 640 L245 600 L205 585 Q200 520 215 470 Z" fill="url(#hd)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M415 440 Q460 540 430 620 L365 640 L355 600 L395 585 Q400 520 385 470 Z" fill="url(#hd)" stroke="{INK}" stroke-width="6"/>'
    # laptop (screen facing viewer)
    g += f'<rect x="170" y="470" width="260" height="170" rx="12" fill="#c9ced6" stroke="{INK}" stroke-width="6"/>'
    g += '<rect x="184" y="484" width="232" height="142" rx="6" fill="#16233a"/>'
    g += '<rect x="196" y="498" width="120" height="26" rx="13" fill="#3ec98a"/><rect x="286" y="534" width="118" height="26" rx="13" fill="#5fb6f0"/><rect x="196" y="570" width="150" height="26" rx="13" fill="#3ec98a"/>'
    g += '<text x="352" y="610" font-family="Roboto" font-weight="900" font-size="30" fill="#ffd34a">AI</text>'
    g += f'<path d="M150 640 L450 640 L470 665 L130 665 Z" fill="#aeb4bd" stroke="{INK}" stroke-width="6"/>'
    g += f'<ellipse cx="215" cy="640" rx="26" ry="20" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="385" cy="640" rx="26" ry="20" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    # head
    g += f'<ellipse cx="208" cy="250" rx="20" ry="28" fill="url(#sk)" stroke="{INK}" stroke-width="5"/><ellipse cx="392" cy="250" rx="20" ry="28" fill="url(#sk)" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M212 200 Q212 120 300 118 Q388 120 388 200 L390 280 Q384 360 300 366 Q216 360 210 280 Z" fill="url(#sk)" stroke="{INK}" stroke-width="6"/>'
    # hair
    g += f'<path d="M205 215 Q190 120 260 95 Q300 70 350 92 Q410 110 398 215 Q392 170 360 160 Q330 178 290 160 Q250 175 225 165 Q210 180 205 215 Z" fill="#1d1712" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M262 92 Q300 60 352 80 Q330 96 300 100 Z" fill="#1d1712" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M244 210 Q262 198 284 206" stroke="#1d130c" stroke-width="10" fill="none"/><path d="M316 206 Q338 198 356 210" stroke="#1d130c" stroke-width="10" fill="none"/>'
    g += eye(264, 236, 13, (3, 2)) + eye(336, 236, 13, (3, 2))
    g += f'<path d="M300 246 Q284 278 292 290 Q302 296 312 288" stroke="{INK}" stroke-width="5" fill="none"/>'
    g += f'<path d="M262 312 Q300 350 338 312" stroke="{INK}" stroke-width="6" fill="#fff"/>'
    g += '<ellipse cx="240" cy="290" rx="14" ry="9" fill="#f08a7a" opacity="0.4"/><ellipse cx="360" cy="290" rx="14" ry="9" fill="#f08a7a" opacity="0.4"/>'
    g += '</g></svg>'
    return g


# ------------------------------------------------------------------ Устоз AI robot
def robot_head(cx, cy, s=1.0, mouth="smile"):
    """Robot head with doppi; cx,cy = head centre."""
    w, h = 230 * s, 190 * s
    g = f'<rect x="{cx-w/2-16*s}" y="{cy-22*s}" width="{20*s}" height="{50*s}" rx="{8*s}" fill="#9aa6b3" stroke="{INK}" stroke-width="{5}"/>'
    g += f'<rect x="{cx+w/2-4*s}" y="{cy-22*s}" width="{20*s}" height="{50*s}" rx="{8*s}" fill="#9aa6b3" stroke="{INK}" stroke-width="{5}"/>'
    g += f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{60*s}" fill="url(#metal)" stroke="{INK}" stroke-width="6"/>'
    fw, fh = w * 0.78, h * 0.62
    g += f'<rect x="{cx-fw/2}" y="{cy-fh/2+8*s}" width="{fw}" height="{fh}" rx="{40*s}" fill="#14233a" stroke="{INK}" stroke-width="5"/>'
    ey = cy - 4 * s
    if mouth == "wink":
        g += f'<path d="M{cx-58*s} {ey} Q{cx-40*s} {ey-22*s} {cx-22*s} {ey}" stroke="#5ff0ff" stroke-width="{9*s}" fill="none"/>'
        g += f'<ellipse cx="{cx+40*s}" cy="{ey-4*s}" rx="{14*s}" ry="{18*s}" fill="#5ff0ff"/>'
    else:
        for ex in (-40, 40):
            g += f'<path d="M{cx+ex*s-18*s} {ey} Q{cx+ex*s} {ey-24*s} {cx+ex*s+18*s} {ey}" stroke="#5ff0ff" stroke-width="{9*s}" fill="none"/>'
    my = cy + 34 * s
    if mouth == "open":
        g += f'<path d="M{cx-30*s} {my-6*s} Q{cx} {my+30*s} {cx+30*s} {my-6*s} Z" fill="#5ff0ff"/>'
    else:
        g += f'<path d="M{cx-28*s} {my-4*s} Q{cx} {my+18*s} {cx+28*s} {my-4*s}" stroke="#5ff0ff" stroke-width="{8*s}" fill="none"/>'
    g += f'<ellipse cx="{cx-72*s}" cy="{cy+28*s}" rx="{14*s}" ry="{8*s}" fill="#ff8fa3" opacity="0.6"/><ellipse cx="{cx+72*s}" cy="{cy+28*s}" rx="{14*s}" ry="{8*s}" fill="#ff8fa3" opacity="0.6"/>'
    # antenna + doppi
    g += f'<path d="M{cx} {cy-h/2-60*s} L{cx} {cy-h/2-100*s}" stroke="{INK}" stroke-width="6"/><circle cx="{cx}" cy="{cy-h/2-108*s}" r="{14*s}" fill="#ffcc33" stroke="{INK}" stroke-width="5"/>'
    g += doppi(cx, cy - h / 2 + 22 * s, w * 0.86, 84 * s)
    return g


DEFS_ROBOT = '''<defs><linearGradient id="metal" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#f7f9fb"/><stop offset="1" stop-color="#c3ccd6"/></linearGradient>
<linearGradient id="chap" x1="0" x2="1"><stop offset="0" stop-color="#2d5fa8"/><stop offset="0.14" stop-color="#2d5fa8"/><stop offset="0.14" stop-color="#3c9a5f"/><stop offset="0.28" stop-color="#3c9a5f"/><stop offset="0.28" stop-color="#7a3e9d"/><stop offset="0.42" stop-color="#7a3e9d"/><stop offset="0.42" stop-color="#2d5fa8"/><stop offset="0.58" stop-color="#2d5fa8"/><stop offset="0.58" stop-color="#3c9a5f"/><stop offset="0.72" stop-color="#3c9a5f"/><stop offset="0.72" stop-color="#7a3e9d"/><stop offset="0.86" stop-color="#7a3e9d"/><stop offset="0.86" stop-color="#2d5fa8"/></linearGradient>
<linearGradient id="shade" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.25"/></linearGradient></defs>'''


def robot_body(pose="stand"):
    """Full robot in chapan. pose: stand | point_up | point."""
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 1100">{DEFS_ROBOT}<g stroke-linejoin="round" stroke-linecap="round">'
    # legs
    g += f'<rect x="222" y="800" width="60" height="190" rx="20" fill="#9aa6b3" stroke="{INK}" stroke-width="6"/><rect x="318" y="800" width="60" height="190" rx="20" fill="#9aa6b3" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M200 990 Q196 1040 250 1042 L292 1042 Q296 1010 284 990 Z" fill="#2a2a30" stroke="{INK}" stroke-width="6"/><path d="M316 990 Q304 1010 308 1042 L350 1042 Q404 1040 400 990 Z" fill="#2a2a30" stroke="{INK}" stroke-width="6"/>'
    # chapan
    g += f'<path d="M190 400 Q140 620 165 860 L435 860 Q460 620 410 400 Q300 360 190 400 Z" fill="url(#chap)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M190 400 Q140 620 165 860 L435 860 Q460 620 410 400 Q300 360 190 400 Z" fill="url(#shade)"/>'
    g += f'<path d="M262 395 L300 600 L338 395" fill="#e9eef2" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M300 600 L300 860" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M168 640 Q300 668 432 640 L434 690 Q300 716 166 690 Z" fill="#d93d3d" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M180 652 Q300 676 420 652" stroke="#ffcc33" stroke-width="4" fill="none" stroke-dasharray="10 8"/>'
    # arms
    if pose == "point_up":
        g += f'<path d="M200 420 Q150 520 170 620 L222 616 Q212 530 236 460 Z" fill="url(#chap)" stroke="{INK}" stroke-width="6"/>'
        g += f'<circle cx="196" cy="636" r="28" fill="#c3ccd6" stroke="{INK}" stroke-width="5"/>'
        g += f'<path d="M400 420 Q470 380 470 280 L420 270 Q418 350 370 380 Z" fill="url(#chap)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M424 270 Q418 236 438 232 L442 170 Q452 150 464 170 L462 236 Q480 240 476 270 Q450 284 424 270 Z" fill="#c3ccd6" stroke="{INK}" stroke-width="5"/>'
    elif pose == "point":
        g += f'<path d="M200 420 Q150 520 170 620 L222 616 Q212 530 236 460 Z" fill="url(#chap)" stroke="{INK}" stroke-width="6"/>'
        g += f'<circle cx="196" cy="636" r="28" fill="#c3ccd6" stroke="{INK}" stroke-width="5"/>'
        g += f'<path d="M400 420 Q500 460 540 520 L506 556 Q460 510 390 500 Z" fill="url(#chap)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M506 520 Q530 506 548 524 L590 506 Q604 512 594 526 L556 548 Q560 572 532 572 Q506 562 506 520 Z" fill="#c3ccd6" stroke="{INK}" stroke-width="5"/>'
    else:
        g += f'<path d="M200 420 Q150 520 170 620 L222 616 Q212 530 236 460 Z" fill="url(#chap)" stroke="{INK}" stroke-width="6"/>'
        g += f'<path d="M400 420 Q450 520 430 620 L378 616 Q388 530 364 460 Z" fill="url(#chap)" stroke="{INK}" stroke-width="6"/>'
        g += f'<circle cx="196" cy="636" r="28" fill="#c3ccd6" stroke="{INK}" stroke-width="5"/><circle cx="404" cy="636" r="28" fill="#c3ccd6" stroke="{INK}" stroke-width="5"/>'
    g += f'<rect x="272" y="352" width="56" height="50" fill="#9aa6b3" stroke="{INK}" stroke-width="5"/>'
    g += robot_head(300, 262, 1.0, "open" if pose == "point" else "smile")
    g += '</g></svg>'
    return g


def robot_bust(mouth="smile", finger=False):
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">{DEFS_ROBOT}<g stroke-linejoin="round" stroke-linecap="round">'
    g += f'<path d="M60 420 Q70 320 140 300 L260 300 Q330 320 340 420 Z" fill="url(#chap)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M168 300 L200 400 L232 300" fill="#e9eef2" stroke="{INK}" stroke-width="5"/>'
    g += f'<rect x="178" y="270" width="44" height="34" fill="#9aa6b3" stroke="{INK}" stroke-width="5"/>'
    g += robot_head(200, 196, 0.82, mouth)
    if finger:
        g += f'<path d="M86 400 Q70 340 92 330 L96 262 Q106 246 116 262 L116 330 Q136 334 132 362 Z" fill="#c3ccd6" stroke="{INK}" stroke-width="5"/>'
    g += '</g></svg>'
    return g


def robot_closeup():
    """Big half-body robot pointing up (finale)."""
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 900">{DEFS_ROBOT}<g stroke-linejoin="round" stroke-linecap="round">'
    g += f'<path d="M110 920 Q120 660 260 610 L540 610 Q680 660 690 920 Z" fill="url(#chap)" stroke="{INK}" stroke-width="7"/>'
    g += f'<path d="M110 920 Q120 660 260 610 L540 610 Q680 660 690 920 Z" fill="url(#shade)"/>'
    g += f'<path d="M340 610 L400 860 L460 610" fill="#e9eef2" stroke="{INK}" stroke-width="6"/>'
    g += f'<rect x="355" y="560" width="90" height="60" fill="#9aa6b3" stroke="{INK}" stroke-width="6"/>'
    g += robot_head(400, 400, 1.55, "smile")
    # raised hand index finger
    g += f'<path d="M150 900 Q120 760 160 640 L230 650 Q206 760 226 900 Z" fill="url(#chap)" stroke="{INK}" stroke-width="7"/>'
    g += f'<path d="M150 650 Q140 600 170 590 L176 470 Q192 444 208 470 L206 590 Q240 596 236 640 Q196 670 150 650 Z" fill="#c3ccd6" stroke="{INK}" stroke-width="6"/>'
    g += '</g></svg>'
    return g


def laptop_icon():
    g = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 420"><g stroke-linejoin="round" stroke-linecap="round">'
    g += f'<rect x="70" y="40" width="360" height="240" rx="18" fill="#c9ced6" stroke="{INK}" stroke-width="7"/>'
    g += '<rect x="90" y="60" width="320" height="200" rx="8" fill="#14233a"/>'
    g += '<rect x="108" y="80" width="160" height="34" rx="17" fill="#3ec98a"/><rect x="230" y="128" width="160" height="34" rx="17" fill="#5fb6f0"/><rect x="108" y="176" width="200" height="34" rx="17" fill="#3ec98a"/>'
    g += '<text x="330" y="236" font-family="Roboto" font-weight="900" font-size="44" fill="#ffd34a">AI</text>'
    g += f'<path d="M30 280 L470 280 L495 320 L5 320 Z" fill="#aeb4bd" stroke="{INK}" stroke-width="7"/>'
    for x, y, r in [(452, 40, 22), (40, 60, 14), (470, 130, 10)]:
        g += f'<path d="M{x} {y-r} Q{x+r*0.2} {y-r*0.2} {x+r} {y} Q{x+r*0.2} {y+r*0.2} {x} {y+r} Q{x-r*0.2} {y+r*0.2} {x-r} {y} Q{x-r*0.2} {y-r*0.2} {x} {y-r} Z" fill="#ffcc33" stroke="{INK}" stroke-width="4"/>'
    g += '</g></svg>'
    return g


# ------------------------------------------------------------------ backgrounds
def bg_street():
    random.seed(4)
    W, H = 1080, 1920
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs>'
    g += '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fa3e3"/><stop offset="1" stop-color="#bfe3f7"/></linearGradient>'
    g += '<linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b77e"/><stop offset="1" stop-color="#e8c993"/></linearGradient>'
    g += '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1e2c2"/><stop offset="1" stop-color="#dcc597"/></linearGradient>'
    g += '</defs>'
    g += f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    for cx, cy, s in [(180, 150, 1.0), (760, 110, 1.3), (520, 300, 0.8), (980, 330, 0.7)]:
        for dx, dy, r in [(-60, 10, 45), (0, -15, 60), (60, 5, 48), (110, 18, 34), (-100, 22, 30)]:
            g += f'<circle cx="{cx+dx*s}" cy="{cy+dy*s}" r="{r*s}" fill="#ffffff" opacity="0.95"/>'
    # mountains
    g += '<path d="M0 640 L120 520 L210 580 L330 470 L460 560 L560 500 L700 590 L820 480 L960 560 L1080 500 L1080 700 L0 700 Z" fill="#9fb9cc"/>'
    g += '<path d="M330 470 L360 500 L340 505 L310 490 Z M820 480 L850 510 L826 512 L800 500 Z" fill="#eef4f8"/>'
    # poplars back
    for x in range(-20, 1100, 95):
        hgt = random.randint(230, 300)
        g += f'<path d="M{x} 760 Q{x-28} {760-hgt*0.6} {x} {760-hgt} Q{x+28} {760-hgt*0.6} {x} 760 Z" fill="#5f8f45" stroke="#3f6a2e" stroke-width="3"/>'
    # shops
    xs = [-10, 260, 540, 810]
    awn = [("#d8473a", "#fff"), ("#3c9a5f", "#fff"), ("#2d6fb8", "#fff"), ("#e3a32a", "#fff")]
    signs = ["МЕБЕЛЬ", "ДИВАНЛАР", "ШКАФ", "СТОЛ-СТУЛ"]
    for i, x in enumerate(xs):
        w = 280
        g += f'<rect x="{x}" y="640" width="{w}" height="390" fill="url(#wall)" stroke="#7a5b3a" stroke-width="4"/>'
        g += f'<rect x="{x}" y="628" width="{w}" height="22" fill="#b98f5c" stroke="#7a5b3a" stroke-width="4"/>'
        g += f'<rect x="{x+30}" y="660" width="{w-60}" height="56" rx="6" fill="#fffaf0" stroke="#7a5b3a" stroke-width="4"/>'
        g += f'<text x="{x+w/2}" y="702" text-anchor="middle" font-family="Roboto" font-weight="900" font-size="38" fill="#5a3d24" font-stretch="condensed">{signs[i]}</text>'
        # awning
        c1, c2 = awn[i]
        n = 7
        for k in range(n):
            col = c1 if k % 2 == 0 else c2
            ax = x + 6 + k * (w - 12) / n
            g += f'<path d="M{ax} 735 L{ax+(w-12)/n} 735 L{ax+(w-12)/n+4} 800 L{ax+4} 800 Z" fill="{col}" stroke="#7a5b3a" stroke-width="2"/>'
            g += f'<path d="M{ax+4} 800 Q{ax+(w-12)/(2*n)+4} 822 {ax+(w-12)/n+4} 800" fill="{col}" stroke="#7a5b3a" stroke-width="2"/>'
        # window with furniture silhouette
        g += f'<rect x="{x+28}" y="820" width="{w-56}" height="190" fill="#5c7a8c" stroke="#7a5b3a" stroke-width="5"/>'
        g += f'<rect x="{x+28}" y="820" width="{w-56}" height="190" fill="#ffffff" opacity="0.12"/>'
        g += f'<path d="M{x+50} 1000 L{x+50} 940 Q{x+50} 920 {x+75} 920 L{x+w-75} 920 Q{x+w-50} 920 {x+w-50} 940 L{x+w-50} 1000 Z" fill="#a0675a" opacity="0.85"/>'
        g += f'<path d="M{x+40} 840 L{x+110} 900" stroke="#ffffff" stroke-width="10" opacity="0.35"/>'
    # foreground furniture on pavement
    g += '<g stroke="#5a3d24" stroke-width="5" stroke-linejoin="round">'
    g += '<path d="M40 1100 L40 1030 Q40 1005 70 1005 L250 1005 Q280 1005 280 1030 L280 1100 Z" fill="#c9734a"/><rect x="30" y="1050" width="260" height="60" rx="18" fill="#d9855a"/><rect x="40" y="1108" width="16" height="20" fill="#5a3d24"/><rect x="264" y="1108" width="16" height="20" fill="#5a3d24"/>'
    g += '<rect x="880" y="900" width="160" height="230" rx="6" fill="#a8743f"/><path d="M960 905 L960 1125" /><circle cx="948" cy="1015" r="6" fill="#5a3d24"/><circle cx="972" cy="1015" r="6" fill="#5a3d24"/>'
    g += '<path d="M700 1060 L700 1130 M790 1060 L790 1130 M690 1060 L800 1060 L800 1040 L690 1040 Z M700 1040 L700 960 L790 960 L790 1040" fill="#c8955a"/>'
    g += '</g>'
    # pavement
    g += f'<path d="M0 1080 L{W} 1080 L{W} {H} L0 {H} Z" fill="url(#gr)"/>'
    g += f'<path d="M0 1080 L{W} 1080" stroke="#b89462" stroke-width="10"/>'
    for k in range(1, 12):
        y = 1080 + (k ** 1.6) * 14
        g += f'<path d="M0 {y} L{W} {y}" stroke="#c9a46c" stroke-width="3" opacity="0.6"/>'
    for k in range(-8, 9):
        g += f'<path d="M{540+k*60} 1080 L{540+k*260} {H}" stroke="#c9a46c" stroke-width="3" opacity="0.45"/>'
    for _ in range(140):
        x, y = random.randint(0, W), random.randint(1100, H)
        r = random.uniform(2, 6)
        g += f'<ellipse cx="{x}" cy="{y}" rx="{r*1.6}" ry="{r}" fill="#a98557" opacity="0.5"/>'
    g += '</svg>'
    return g


def bg_room():
    W, H = 1080, 1920
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs>'
    g += '<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6e3bd"/><stop offset="1" stop-color="#e9cd98"/></linearGradient>'
    g += '<linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9824f"/><stop offset="1" stop-color="#d49a62"/></linearGradient>'
    g += '<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb36b"/><stop offset="1" stop-color="#ffe2a8"/></linearGradient></defs>'
    g += f'<rect width="{W}" height="{H}" fill="url(#w)"/>'
    # suzani-like border band
    g += '<rect x="0" y="260" width="1080" height="70" fill="#b8423a"/>'
    for x in range(30, 1080, 90):
        g += f'<circle cx="{x}" cy="295" r="24" fill="#f2c94c" stroke="#7a2a22" stroke-width="4"/><circle cx="{x}" cy="295" r="10" fill="#2d6fb8"/>'
    # window evening
    g += '<rect x="620" y="420" width="380" height="440" rx="10" fill="url(#sk)" stroke="#7a5b3a" stroke-width="12"/>'
    g += '<path d="M810 420 L810 860 M620 640 L1000 640" stroke="#7a5b3a" stroke-width="10"/>'
    g += '<circle cx="720" cy="560" r="44" fill="#fff3c4" opacity="0.9"/>'
    # shelves
    g += '<g stroke="#5a3d24" stroke-width="5">'
    for y in (520, 700):
        g += f'<rect x="80" y="{y}" width="420" height="20" fill="#a8743f"/>'
    for x, y, w, h, c in [(100, 440, 70, 80, '#2d6fb8'), (180, 460, 60, 60, '#3c9a5f'), (250, 430, 90, 90, '#d8473a'), (360, 470, 120, 50, '#e3a32a'), (110, 620, 120, 80, '#7a3e9d'), (260, 640, 80, 60, '#2d6fb8'), (370, 610, 100, 90, '#3c9a5f')]:
        g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}"/>'
    g += '</g>'
    # big sofa
    g += '<g stroke="#5a3d24" stroke-width="6" stroke-linejoin="round"><path d="M70 1080 L70 900 Q70 860 115 860 L965 860 Q1010 860 1010 900 L1010 1080 Z" fill="#3f7f8f"/><rect x="40" y="960" width="1000" height="130" rx="40" fill="#4a93a5"/><rect x="40" y="930" width="90" height="170" rx="36" fill="#3f7f8f"/><rect x="950" y="930" width="90" height="170" rx="36" fill="#3f7f8f"/></g>'
    g += f'<path d="M0 1090 L{W} 1090 L{W} {H} L0 {H} Z" fill="url(#fl)"/>'
    for k in range(0, 14):
        g += f'<path d="M{k*90-200} {H} L{540+(k*90-740)*0.35} 1090" stroke="#9c6a3c" stroke-width="3" opacity="0.6"/>'
    # rug
    g += '<path d="M180 1500 L900 1500 L1010 1800 L70 1800 Z" fill="#a8352d" stroke="#6e1f19" stroke-width="6"/><path d="M230 1530 L850 1530 L940 1770 L140 1770 Z" fill="none" stroke="#f2c94c" stroke-width="8"/><path d="M540 1560 L640 1650 L540 1740 L440 1650 Z" fill="#2d4f8f" stroke="#f2c94c" stroke-width="6"/>'
    g += '</svg>'
    return g


def painterly(im, strength=10, seed=1):
    """Add grain + slight vignette so flat SVG looks painted."""
    rng = np.random.default_rng(seed)
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    H, W = a.shape[:2]
    noise = rng.normal(0, strength, (H // 2, W // 2, 1)).astype(np.float32)
    noise = np.asarray(Image.fromarray(np.clip(noise[:, :, 0] + 128, 0, 255).astype(np.uint8)).resize((W, H)).filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32)[:, :, None] - 128
    a = a + noise * 0.6
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W / 1.3)) ** 2 + ((yy - H / 2) / (H / 1.3)) ** 2)
    a = a * (1 - 0.18 * np.clip(d - 0.3, 0, 1))[:, :, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def bg_gray():
    W, H = 1080, 1920
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W * 0.45) / W) ** 2 + ((yy - H * 0.4) / H) ** 2)
    base = 226 - 50 * d
    rng = np.random.default_rng(3)
    streak = rng.normal(0, 4, (1, W)).repeat(H, 0)
    streak = np.asarray(Image.fromarray((streak + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) - 128
    v = base + streak
    rgb = np.stack([v * 0.985, v * 0.995, v * 0.97], -1)
    return painterly(Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)), 6)


if __name__ == "__main__":
    painterly(render(bg_street(), "bg_street", 1080, 1920)).save(f"{OUT}/bg_street.png")
    painterly(render(bg_room(), "bg_room", 1080, 1920)).save(f"{OUT}/bg_room.png")
    bg_gray().save(f"{OUT}/bg_gray.png")
    sticker(render(anvar("stressed"), "anvar_s", 600, 1100)).save(f"{OUT}/anvar_s.png")
    sticker(render(anvar("happy"), "anvar_h", 600, 1100)).save(f"{OUT}/anvar_h.png")
    sticker(render(jasur(), "jasur", 600, 1100)).save(f"{OUT}/jasur.png")
    sticker(render(robot_body("point_up"), "robot_up", 600, 1100)).save(f"{OUT}/robot_up.png")
    sticker(render(robot_body("point"), "robot_point", 600, 1100)).save(f"{OUT}/robot_point.png")
    sticker(render(robot_closeup(), "robot_close", 800, 900)).save(f"{OUT}/robot_close.png")
    sticker(render(laptop_icon(), "laptop", 500, 420)).save(f"{OUT}/laptop.png")
    for n, m, f in [("av_smile", "smile", False), ("av_open", "open", False), ("av_wink", "wink", False), ("av_finger", "smile", True), ("av_finger_open", "open", True)]:
        render(robot_bust(m, f), n, 400, 400).save(f"{OUT}/{n}.png")
    print("ok")


# ------------------------------------------------------------------ Гулҳаё (narrator, drawn from her photo)
HSKIN, HSKIN_D, HAIR = "#f4d3b9", "#e3b394", "#29211d"
HDEFS = '''<defs><radialGradient id="hsk" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stop-color="#f9e0cb"/><stop offset="1" stop-color="#ebbe9f"/></radialGradient>
<linearGradient id="blz" x1="0" x2="1"><stop offset="0" stop-color="#f3ebdf"/><stop offset="0.55" stop-color="#e8dccb"/><stop offset="1" stop-color="#d6c6b0"/></linearGradient>
<linearGradient id="hr" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#3a302a"/><stop offset="1" stop-color="#1d1714"/></linearGradient>
<linearGradient id="gold" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="0.5" stop-color="#d9a536"/><stop offset="1" stop-color="#a87418"/></linearGradient></defs>'''


def her_head(cx, cy, s=1.0, mouth="smile"):
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    # neck
    g += f'<path d="M-40 84 L-40 175 Q0 195 40 175 L40 90 Z" fill="{HSKIN_D}" stroke="{INK}" stroke-width="5"/>'
    # low bun peeking behind head
    g += f'<ellipse cx="0" cy="-60" rx="118" ry="105" fill="url(#hr)" stroke="{INK}" stroke-width="5"/>'
    # ears + earrings
    for sx in (-1, 1):
        g += f'<ellipse cx="{sx*101}" cy="12" rx="17" ry="27" fill="url(#hsk)" stroke="{INK}" stroke-width="5"/>'
        g += f'<path d="M{sx*98} 36 L{sx*118} 40 L{sx*104} 72 Z" fill="url(#gold)" stroke="#6e4a10" stroke-width="3"/>'
        g += f'<path d="M{sx*103} 44 L{sx*110} 46 L{sx*105} 60 Z" fill="#fff4cf" opacity="0.8"/>'
    # face
    g += f'<path d="M0 -135 C82 -135 108 -70 104 0 C102 76 66 124 0 130 C-66 124 -102 76 -104 0 C-108 -70 -82 -135 0 -135 Z" fill="url(#hsk)" stroke="{INK}" stroke-width="6"/>'
    # slicked hair with centre part
    g += f'<path d="M-104 -2 C-114 -112 -52 -162 0 -162 C52 -162 114 -112 104 -2 C98 -46 80 -82 42 -92 Q12 -98 0 -114 Q-12 -98 -42 -92 C-80 -82 -98 -46 -104 -2 Z" fill="url(#hr)" stroke="{INK}" stroke-width="6"/>'
    g += '<path d="M0 -114 L0 -160" stroke="#5a4a40" stroke-width="3"/>'
    g += '<path d="M-20 -150 Q-60 -140 -84 -90 M-34 -128 Q-70 -114 -90 -60 M20 -150 Q60 -140 84 -90 M34 -128 Q70 -114 90 -60" stroke="#6b5a4e" stroke-width="4" fill="none" opacity="0.7"/>'
    # brows
    g += '<path d="M-74 -36 Q-50 -52 -18 -42" stroke="#2a2018" stroke-width="9" fill="none" stroke-linecap="round"/>'
    g += '<path d="M74 -36 Q50 -52 18 -42" stroke="#2a2018" stroke-width="9" fill="none" stroke-linecap="round"/>'
    # eyes (almond, brown)
    for sx in (-1, 1):
        ex = sx * 44
        g += f'<path d="M{ex-24} -8 Q{ex} -28 {ex+24} -8 Q{ex} 6 {ex-24} -8 Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'
        g += f'<circle cx="{ex}" cy="-10" r="10.5" fill="#6b4226"/><circle cx="{ex}" cy="-10" r="5" fill="#1e120a"/><circle cx="{ex-3}" cy="-14" r="3" fill="#fff"/>'
        g += f'<path d="M{ex-26} -7 Q{ex} -32 {ex+26} -9" stroke="#1e1410" stroke-width="5" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M{ex+sx*22} -12 L{ex+sx*31} -18" stroke="#1e1410" stroke-width="3" stroke-linecap="round"/>'
    # nose
    g += f'<path d="M-12 36 Q-6 46 4 44 Q10 42 12 36" stroke="#b9805e" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M4 4 Q8 20 6 30" stroke="#d9a888" stroke-width="3" fill="none"/>'
    # blush
    g += '<ellipse cx="-62" cy="42" rx="20" ry="11" fill="#f2a1a1" opacity="0.45"/><ellipse cx="62" cy="42" rx="20" ry="11" fill="#f2a1a1" opacity="0.45"/>'
    # lips
    if mouth == "open":
        g += f'<path d="M-28 74 Q0 66 28 74 Q16 104 0 104 Q-16 104 -28 74 Z" fill="#8a3434" stroke="{INK}" stroke-width="4"/>'
        g += '<path d="M-20 76 Q0 72 20 76 L18 84 Q0 82 -18 84 Z" fill="#fff"/>'
        g += '<path d="M-28 74 Q-14 66 0 70 Q14 66 28 74 Q0 72 -28 74 Z" fill="#d98585" stroke="#a85a5a" stroke-width="2"/>'
    else:
        g += '<path d="M-28 76 Q-12 68 0 72 Q12 68 28 76 Q0 80 -28 76 Z" fill="#d68a86" stroke="#a85a5a" stroke-width="2.5"/>'
        g += '<path d="M-28 76 Q0 98 28 76 Q0 82 -28 76 Z" fill="#e3a09a" stroke="#a85a5a" stroke-width="2.5"/>'
        g += f'<path d="M-29 75 Q-34 69 -38 68 M29 75 Q34 69 38 68" stroke="{INK}" stroke-width="2.5" fill="none"/>'
    g += '</g>'
    return g


def her_torso(cx, top, w, h, sw=6):
    """Cream blazer with lapels and white top. top = neckline y."""
    x0, x1 = cx - w / 2, cx + w / 2
    g = f'<path d="M{x0} {top+h} Q{x0-6} {top+60} {x0+w*0.16} {top+16} L{cx-w*0.16} {top} L{cx+w*0.16} {top} L{x1-w*0.16} {top+16} Q{x1+6} {top+60} {x1} {top+h} Z" fill="url(#blz)" stroke="{INK}" stroke-width="{sw}"/>'
    g += f'<path d="M{cx-w*0.14} {top+4} L{cx+w*0.14} {top+4} L{cx+w*0.12} {top+h*0.62} L{cx} {top+h*0.75} L{cx-w*0.12} {top+h*0.62} Z" fill="#fbfaf7" stroke="{INK}" stroke-width="{sw-1}"/>'
    # lapels
    g += f'<path d="M{cx-w*0.16} {top} L{cx-w*0.25} {top+h*0.22} L{cx-w*0.17} {top+h*0.26} L{cx} {top+h*0.78} L{cx-w*0.12} {top+h*0.62} L{cx-w*0.14} {top+4} Z" fill="#efe5d7" stroke="{INK}" stroke-width="{sw-1}"/>'
    g += f'<path d="M{cx+w*0.16} {top} L{cx+w*0.25} {top+h*0.22} L{cx+w*0.17} {top+h*0.26} L{cx} {top+h*0.78} L{cx+w*0.12} {top+h*0.62} L{cx+w*0.14} {top+4} Z" fill="#efe5d7" stroke="{INK}" stroke-width="{sw-1}"/>'
    g += f'<circle cx="{cx+w*0.03}" cy="{top+h*0.86}" r="{w*0.025}" fill="#e2d3bd" stroke="{INK}" stroke-width="3"/>'
    return g


def her_bust(mouth="smile", finger=False):
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">{HDEFS}<g stroke-linejoin="round" stroke-linecap="round">'
    g += her_torso(200, 300, 330, 160)
    g += her_head(200, 175, 0.86, mouth)
    if finger:
        g += f'<path d="M70 400 Q60 340 84 330 L88 262 Q98 246 108 262 L108 330 Q128 334 124 362 Z" fill="url(#hsk)" stroke="{INK}" stroke-width="5"/>'
    g += '</g></svg>'
    return g


def her_closeup():
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 900">{HDEFS}<g stroke-linejoin="round" stroke-linecap="round">'
    g += her_torso(400, 640, 600, 300, 7)
    g += her_head(400, 380, 1.62, "smile")
    g += f'<path d="M110 920 Q100 780 150 660 L222 672 Q196 790 200 920 Z" fill="url(#blz)" stroke="{INK}" stroke-width="7"/>'
    g += f'<path d="M150 668 Q138 618 166 606 L172 486 Q188 460 204 486 L202 606 Q236 612 232 656 Q192 686 150 668 Z" fill="url(#hsk)" stroke="{INK}" stroke-width="6"/>'
    g += '</g></svg>'
    return g


def her_full(pose="point"):
    g = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 1100">{HDEFS}<g stroke-linejoin="round" stroke-linecap="round">'
    # trousers + heels
    g += f'<path d="M205 690 L200 1010 L288 1012 L300 790 L312 1012 L400 1010 L395 690 Z" fill="#e6dbcb" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M248 760 L246 1000 M352 760 L354 1000" stroke="#cbbba3" stroke-width="3"/>'
    g += f'<path d="M200 1010 Q190 1040 230 1044 L288 1044 L288 1012 Z" fill="#c9a27a" stroke="{INK}" stroke-width="5"/><path d="M312 1012 L312 1044 L370 1044 Q410 1040 400 1010 Z" fill="#c9a27a" stroke="{INK}" stroke-width="5"/>'
    # blazer body (long)
    g += her_torso(300, 380, 270, 360)
    # arms
    g += f'<path d="M172 400 Q130 520 150 650 L202 650 Q196 540 214 460 Z" fill="url(#blz)" stroke="{INK}" stroke-width="6"/>'
    g += f'<ellipse cx="176" cy="664" rx="24" ry="28" fill="url(#hsk)" stroke="{INK}" stroke-width="5"/>'
    g += f'<path d="M428 400 Q510 440 548 506 L514 540 Q470 496 400 488 Z" fill="url(#blz)" stroke="{INK}" stroke-width="6"/>'
    g += f'<path d="M514 504 Q536 492 552 510 L592 494 Q606 500 596 514 L560 534 Q562 556 536 556 Q512 548 514 504 Z" fill="url(#hsk)" stroke="{INK}" stroke-width="5"/>'
    g += her_head(300, 220, 1.0, "open")
    g += '</g></svg>'
    return g


if __name__ == "__main__":
    sticker(render(her_full(), "her_point", 600, 1100)).save(f"{OUT}/her_point.png")
    sticker(render(her_closeup(), "her_close", 800, 900)).save(f"{OUT}/her_close.png")
    for n, m, f in [("hav_smile", "smile", False), ("hav_open", "open", False), ("hav_finger", "smile", True), ("hav_finger_open", "open", True)]:
        render(her_bust(m, f), n, 400, 400).save(f"{OUT}/{n}.png")
    print("her ok")
