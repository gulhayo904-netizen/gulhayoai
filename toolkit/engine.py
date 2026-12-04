"""Scene compositor: text cards, banners, tags, characters, avatar; renders scenes to mp4."""
import math, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
PNG = "" + __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "png") + ""
ROBOTO = "/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf"
_fc = {}


def font(size, wght=800, wdth=75):
    k = (size, wght, wdth)
    if k not in _fc:
        f = ImageFont.truetype(ROBOTO, size)
        f.set_variation_by_axes([wght, wdth])
        _fc[k] = f
    return _fc[k]


_ic = {}


def img(name):
    if name not in _ic:
        _ic[name] = Image.open(f"{PNG}/{name}.png").convert("RGBA")
    return _ic[name]


def shadowed(im, blur=12, off=(0, 8), alpha=0.35):
    pad = blur * 3
    out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    a = Image.new("L", out.size, 0)
    a.paste(im.split()[3], (pad + off[0], pad + off[1]))
    a = a.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * alpha))
    sh = Image.new("RGBA", out.size, (20, 15, 10, 0))
    sh.putalpha(a)
    out.alpha_composite(sh)
    out.alpha_composite(im, (pad, pad))
    return out, pad


def text_size(t, f):
    b = f.getbbox(t)
    return b[2] - b[0], b[3] - b[1], b


def fit_font(t, size, maxw, wght=850):
    while size > 30:
        f = font(size, wght)
        if text_size(t, f)[0] <= maxw:
            return f
        size -= 2
    return font(size, wght)


def banner(t, size=66, bg=(15, 15, 15), fg=(255, 255, 255), rot=-3, maxw=900):
    """Tilted solid label (black banner / coloured tag)."""
    f = fit_font(t, size, maxw)
    tw, th, b = text_size(t, f)
    px, py = 26, 16
    im = Image.new("RGBA", (tw + 2 * px, th + 2 * py), bg + (255,))
    d = ImageDraw.Draw(im)
    d.text((px - b[0], py - b[1]), t, font=f, fill=fg)
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    out, pad = shadowed(im, 10, (0, 6), 0.4)
    return out, pad


def card(small, big, color, w=None, size=96, maxw=820):
    """White rounded card, coloured left bar, small grey label + big coloured text."""
    fs = font(36, 600)
    fb = fit_font(big, size, maxw)
    sw, sh, sb = text_size(small, fs)
    bw, bh, bb = text_size(big, fb)
    px = 48
    cw = w or max(sw, bw) + px + 44
    ch = 30 + sh + 18 + bh + 34
    im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, cw - 1, ch - 1), 18, fill=(255, 255, 255, 255))
    d.rounded_rectangle((0, 0, 14, ch - 1), 6, fill=color)
    d.rectangle((8, 0, 14, ch - 1), fill=color)
    d.text((px - sb[0], 30 - sb[1]), small, font=fs, fill=(70, 70, 70))
    d.text((px - bb[0], 30 + sh + 18 - bb[1]), big, font=fb, fill=color)
    return shadowed(im, 14, (0, 10), 0.3)


def chart_card(p):
    """Bar chart card; p in 0..1 = bar growth."""
    cw, ch = 860, 330
    im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, cw - 1, ch - 1), 18, fill=(255, 255, 255, 255))
    d.text((40, 26), "АНВАР АКАНИНГ ҲАФТАСИ", font=font(38, 650), fill=(70, 70, 70))
    rows = [("ҚЎЛДА", 21, (214, 58, 47), "21 СОАТ"), ("AI БИЛАН", 5, (46, 158, 79), "5 СОАТ")]
    for i, (lab, v, col, val) in enumerate(rows):
        y = 100 + i * 112
        d.text((40, y), lab, font=font(40, 850), fill=(30, 30, 30))
        full = 500
        bl = max(14, int(full * (v / 21) * p))
        d.rounded_rectangle((40, y + 52, 40 + bl, y + 52 + 34), 8, fill=col)
        if p > 0.95:
            d.text((40 + bl + 18, y + 44), val, font=font(46, 900), fill=col)
    return shadowed(im, 14, (0, 10), 0.3)


def ease_back(x):
    x = min(max(x, 0), 1)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


class Layer:
    def __init__(self, t0, t1=None, kind="ui", **kw):
        self.t0, self.t1, self.kind, self.kw = t0, t1, kind, kw

    def active(self, t):
        return t >= self.t0 and (self.t1 is None or t < self.t1)


def paste_scaled(frame, im, cx, cy, s, anchor="center", alpha=1.0, sy=None):
    sy = s if sy is None else sy
    if abs(s - 1) > 1e-3 or abs(sy - 1) > 1e-3:
        nw, nh = max(1, int(im.width * s)), max(1, int(im.height * sy))
        im = im.resize((nw, nh), Image.BILINEAR)
    if alpha < 0.999:
        a = im.split()[3].point(lambda v: int(v * alpha))
        im = im.copy()
        im.putalpha(a)
    if anchor == "center":
        x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    elif anchor == "bottom":
        x, y = int(cx - im.width / 2), int(cy - im.height)
    else:  # topleft / topright
        x, y = (int(cx), int(cy)) if anchor == "topleft" else (int(cx - im.width), int(cy))
    frame.alpha_composite(im, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))


def draw_ui(frame, t, L):
    """Pop-in UI element anchored at its top-left/top-right; pop scale about its centre."""
    im, pad = L.kw["im"]
    k = (t - L.t0) / 0.3
    s = 0.55 + 0.45 * ease_back(k) if k < 1 else 1.0
    a = min(1, (t - L.t0) / 0.1)
    anchor = L.kw.get("anchor", "topleft")
    x, y = L.kw["pos"]
    if anchor == "topleft":
        cx, cy = x - pad + im.width / 2, y - pad + im.height / 2
    elif anchor == "topright":
        cx, cy = x + pad - im.width / 2, y - pad + im.height / 2
    else:  # center-x at x
        cx, cy = x, y - pad + im.height / 2
    paste_scaled(frame, im, cx, cy, s, "center", a)


def draw_char(frame, t, L):
    im = img(L.kw["name"])
    sc = L.kw.get("scale", 1.0)
    x, y = L.kw["pos"]  # feet position
    k = (t - L.t0) / 0.35
    pop = 0.7 + 0.3 * ease_back(k) if k < 1 else 1.0
    a = min(1, (t - L.t0) / 0.12)
    br = 1 + 0.010 * math.sin(2 * math.pi * (t + L.kw.get("ph", 0)) / 1.7)
    paste_scaled(frame, im, x, y, sc * pop, "bottom", a, sy=sc * pop * br)


TAGS = None
TALK_END = [999]
AV_TILE = None


def static_chrome():
    global TAGS, AV_TILE
    if TAGS is None:
        t1, p1 = banner("УСТОЗ AI", 34, (20, 20, 20), (255, 204, 51), 0)
        t2, p2 = banner("AI САБОҚЛАРИ", 26, (255, 204, 51), (20, 20, 20), 0)
        TAGS = [(t1, p1, (44, 52)), (t2, p2, (44, 106))]
        # avatar tile
        tw = 250
        tile = Image.new("RGBA", (tw, tw), (0, 0, 0, 0))
        g = Image.new("RGBA", (tw, tw))
        gd = ImageDraw.Draw(g)
        for i in range(tw):
            c = (int(255 - i * 0.12), int(214 - i * 0.35), int(92 - i * 0.2))
            gd.line((0, i, tw, i), fill=c)
        m = Image.new("L", (tw, tw), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, tw - 1, tw - 1), 30, fill=255)
        tile.paste(g, (0, 0), m)
        AV_TILE = tile
    return TAGS, AV_TILE


def draw_avatar(frame, t, face):
    tags, tile = static_chrome()
    tw = tile.width
    x0, y0 = W - tw - 60, H - tw - 120
    bob = 3 * math.sin(2 * math.pi * t / 2.2)
    av = tile.copy()
    key = face + "_tile"
    if key not in _ic:
        _ic[key] = img(face).resize((tw - 10, tw - 10), Image.LANCZOS)
    f = _ic[key]
    m = Image.new("L", (tw, tw), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, tw - 1, tw - 1), 30, fill=255)
    layer = Image.new("RGBA", (tw, tw), (0, 0, 0, 0))
    layer.alpha_composite(f, (5, 14 + int(bob)))
    la = layer.split()[3]
    layer.putalpha(Image.fromarray(__import__("numpy").minimum(__import__("numpy").asarray(la), __import__("numpy").asarray(m))))
    av.alpha_composite(layer)
    # white border
    bd = Image.new("RGBA", (tw + 16, tw + 16), (0, 0, 0, 0))
    ImageDraw.Draw(bd).rounded_rectangle((0, 0, tw + 15, tw + 15), 36, fill=(255, 255, 255, 255))
    bd.alpha_composite(av, (8, 8))
    sh, pad = shadowed(bd, 12, (0, 8), 0.35)
    frame.alpha_composite(sh, (x0 - 8 - pad, y0 - 8 - pad))
    lab, lp = banner("УСТОЗ AI", 28, (20, 20, 20), (255, 255, 255), 0)
    frame.alpha_composite(lab, (x0 + 14 - lp, y0 - 44 - lp))


def punch(fr, t, dur=0.45, amt=0.14):
    if t >= dur:
        return fr
    k = t / dur
    s = 1 + amt * (1 - k) ** 3
    nw, nh = int(W * s), int(H * s)
    big = fr.resize((nw, nh), Image.BILINEAR)
    x, y = (nw - W) // 2, (nh - H) // 2
    return big.crop((x, y, x + W, y + H))


def render_scene(name, dur, bg, layers, avatar=None, chrome=True, talk_end=999, nframes=None, zoom=False):
    """avatar: list of (t0, face) switches, or None to hide."""
    bgim = img(bg)
    tmp = f"/home/claude/work/scenes/{name}.tmp.mp4"
    os.makedirs("/home/claude/work/scenes", exist_ok=True)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    n = nframes or int(round(dur * FPS))
    TALK_END[0] = talk_end
    for i in range(n):
        t = i / FPS
        fr = frame_at(t, bgim, layers, avatar, chrome)
        if zoom:
            fr = punch(fr, t)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    assert p.wait() == 0
    os.rename(tmp, f"/home/claude/work/scenes/{name}.mp4")


def frame_at(t, bgim, layers, avatar, chrome=True):
    fr = bgim.copy()
    # characters first, then UI, in list order within each group
    for L in layers:
        if L.kind == "char" and L.active(t):
            draw_char(fr, t, L)
    if avatar:
        if isinstance(avatar, str):  # "talk" / "talkf": lip flap while the narrator speaks
            k = int(t * 9)
            speaking = t < TALK_END[0]
            opn = speaking and ((k * 7919) % 5) not in (0, 3)
            if avatar == "talkf":
                face = "hav_finger_open" if opn else "hav_finger"
            else:
                face = "hav_open" if opn else "hav_smile"
        else:
            face = avatar[0][1]
            for t0, fc in avatar:
                if t >= t0:
                    face = fc
        draw_avatar(fr, t, face)
    for L in layers:
        if L.active(t):
            if L.kind == "ui":
                draw_ui(fr, t, L)
            elif L.kind == "chart":
                p = min(1, max(0, (t - L.t0 - 0.4) / 0.9))
                p = 1 - (1 - p) ** 3
                L.kw["im"] = chart_card(p)
                draw_ui(fr, t, L)
    if chrome:
        tags, _ = static_chrome()
        for im, pad, (x, y) in tags:
            fr.alpha_composite(im, (x - pad, y - pad))
    return fr
