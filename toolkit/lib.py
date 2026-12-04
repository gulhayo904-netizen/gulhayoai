"""Day-1 reel: Келин тўй менюсини ChatGPT'да тузди. Silent 1080x1920 render synced to word timings."""
import sys, math, subprocess, os
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import engine as E
from engine import W, H, FPS, font, fit_font, text_size, banner, shadowed, paste_scaled, ease_back, img
import json

TOTAL = 45.5
LINES = []
SHOTS = []
EXTRA = {}


def build(raw_json, groups):
    W_ = json.load(open(raw_json))
    sp, inb = [], False
    for w in W_:
        t = w["text"]
        if t.startswith("["):
            inb = True
        if inb:
            if t.endswith("]"):
                inb = False
            continue
        if t in ("\u2014", "-", "\u2013"):
            continue
        sp.append(w)
    i, lines = 0, []
    for line in groups.strip().split("\n"):
        toks = []
        for g in line.split("|"):
            n = 1
            if len(g) > 2 and g[0].isdigit() and g[1] == ":":
                n, g = int(g[0]), g[2:]
            ws = sp[i:i + n]
            i += n
            toks.append((g, ws[0]["start"], ws[-1]["end"]))
        lines.append(toks)
    assert i == len(sp), (i, len(sp), [x["text"] for x in sp[i:]])
    return lines


def save_words(raw, path):
    out = []
    for item in raw.strip().split("|"):
        t, a, b = item.rsplit(" ", 2)
        out.append({"text": t, "start": float(a), "end": float(b)})
    json.dump(out, open(path, "w"), ensure_ascii=False)

# ---------------------------------------------------------------- backgrounds
BG = img("bg_room").convert("RGBA")
BGB = BG.filter(ImageFilter.GaussianBlur(14))
dim = Image.new("RGBA", BGB.size, (20, 16, 12, 90))
BGB.alpha_composite(dim)

YEL, RED, GRN = (255, 204, 51), (214, 48, 49), (16, 163, 127)


def big_banner(lines, bg=(15, 15, 15), fg=(255, 255, 255), size=84, rot=-3, hl=None):
    """Multi-line tilted banner; hl = index of a line drawn in yellow."""
    fs = [fit_font(t, size, 900, 900) for t in lines]
    sz = [text_size(t, f) for t, f in zip(lines, fs)]
    tw = max(s[0] for s in sz)
    lh = [s[1] for s in sz]
    px, py, gap = 34, 24, 18
    im = Image.new("RGBA", (tw + 2 * px, sum(lh) + gap * (len(lines) - 1) + 2 * py), bg + (255,))
    d = ImageDraw.Draw(im)
    y = py
    for i, (t, f, (w_, h_, b)) in enumerate(zip(lines, fs, sz)):
        d.text(((im.width - w_) / 2 - b[0], y - b[1]), t, font=f, fill=YEL if hl == i else fg)
        y += h_ + gap
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    return shadowed(im, 12, (0, 8), 0.45)


def pill(t, bg, fg=(255, 255, 255), size=58, rot=2):
    return banner(t, size, bg, fg, rot, 900)


# ---------------------------------------------------------------- phone chat
def phone(msgs, t, title="ChatGPT"):
    """msgs: list of (t0, who, lines). who: 'me' | 'ai' | 'plov'."""
    pw, ph = 800, 960
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, pw - 1, ph - 1), 70, fill=(22, 22, 26, 255))
    d.rounded_rectangle((18, 18, pw - 19, ph - 19), 56, fill=(247, 247, 248, 255))
    d.rounded_rectangle((pw / 2 - 90, 30, pw / 2 + 90, 62), 16, fill=(22, 22, 26, 255))
    # header
    d.ellipse((60, 96, 128, 164), fill=GRN)
    d.ellipse((76, 112, 112, 148), outline=(255, 255, 255), width=6)
    d.text((148, 104), title, font=font(46, 800, 100), fill=(30, 30, 30))
    d.line((40, 190, pw - 40, 190), fill=(225, 225, 228), width=3)
    y = 222
    for t0, who, lines in msgs:
        if t < t0:
            continue
        k = min(1, (t - t0) / 0.25)
        f = font(44 if who == "me" else 42, 650 if who == "me" else 500, 100)
        lh = 58
        tw = max(text_size(L, f)[0] for L in lines)
        bw, bh = tw + 56, lh * len(lines) + 40
        x = pw - 50 - bw if who == "me" else 50
        bub = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        bd = ImageDraw.Draw(bub)
        bd.rounded_rectangle((0, 0, bw - 1, bh - 1), 30, fill=(16, 163, 127, 255) if who == "me" else (233, 233, 236, 255))
        for i, L in enumerate(lines):
            col = (255, 255, 255) if who == "me" else (25, 25, 25)
            if who == "ai" and L.startswith("•"):
                col = (25, 25, 25)
            bd.text((28, 20 + i * lh), L, font=f, fill=col)
        s = 0.6 + 0.4 * ease_back(k)
        paste_scaled(im, bub, x + bw / 2, y + bh / 2, s, "center", k)
        y += bh + 28
    return shadowed(im, 18, (0, 12), 0.4)


# ---------------------------------------------------------------- captions
def caption(t):
    """2–3 word chunk containing the current word, active word yellow."""
    for li, line in enumerate(LINES):
        if line[0][1] - 0.15 <= t <= line[-1][2] + 0.25:
            chunks, cur = [], []
            for w in line:
                cur.append(w)
                if len(cur) == 3 or w[0][-1] in ".,!?:»…" or sum(len(x[0]) for x in cur) > 15:
                    chunks.append(cur); cur = []
            if cur:
                chunks.append(cur)
            for ci, ch in enumerate(chunks):
                end = chunks[ci + 1][0][1] if ci + 1 < len(chunks) else ch[-1][2] + 0.25
                if t < end or ci == len(chunks) - 1:
                    act = -1
                    for i, w in enumerate(ch):
                        if w[1] - 0.05 <= t:
                            act = i
                    return [w[0] for w in ch], act
    return None


_cap = {}


def caption_img(words, act):
    key = (tuple(words), act)
    if key in _cap:
        return _cap[key]
    f = font(70, 900, 90)
    sp = 22
    sizes = [text_size(w.upper(), f) for w in words]
    tw = sum(s[0] for s in sizes) + sp * (len(words) - 1)
    im = Image.new("RGBA", (tw + 60, 140), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 30
    for i, (w, (ww, wh, b)) in enumerate(zip(words, sizes)):
        col = YEL if i == act else (255, 255, 255)
        d.text((x - b[0], 30 - b[1]), w.upper(), font=f, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
        x += ww + sp
    if im.width > 1040:
        im = im.resize((1040, int(im.height * 1040 / im.width)), Image.LANCZOS)
    _cap[key] = im
    return im


# ---------------------------------------------------------------- timeline
def ch(name, t0, x, y=1660, s=0.82, t1=None, ph=0.0):
    return ("char", t0, t1, dict(name=name, pos=(x, y), scale=s, ph=ph))


def ui(im, t0, x, y, t1=None, anchor="center-x"):
    return ("ui", t0, t1, dict(im=im, pos=(x, y), anchor=anchor))


PLOV = img("plov")


def draw_layer(fr, t, L):
    kind, t0, t1, kw = L
    if t < t0 or (t1 is not None and t >= t1):
        return
    if kind == "char":
        E.draw_char(fr, t, E.Layer(t0, t1, "char", **kw))
    elif kind == "ui":
        E.draw_ui(fr, t, E.Layer(t0, t1, "ui", **kw))
    elif kind == "phone":
        im, pad = phone(kw["msgs"], t, kw.get("title", "ChatGPT"))
        k = min(1, (t - t0) / 0.35)
        sc = kw.get("scale", 1.0)
        y = kw.get("y", 180) + 60 * (1 - ease_back(k))
        paste_scaled(fr, im, kw.get("x", 540), y - pad * sc + im.height * sc / 2, sc, "center", min(1, k * 3))
    elif kind == "sticker":
        k = (t - t0) / 0.4
        s0 = kw.get("scale", 1.0)
        s = s0 * (0.5 + 0.5 * ease_back(k)) if k < 1 else s0 * (1 + 0.015 * math.sin(t * 3))
        paste_scaled(fr, img(kw["name"]), kw["pos"][0], kw["pos"][1], s, "center")
    elif kind == "custom":
        kw["fn"](fr, t, t0)
    elif kind == "badge":
        fr.alpha_composite(kw["im"], (W - kw["im"].width + kw["pad"] - 40, 52 - kw["pad"]))
    elif kind == "plov":
        k = (t - t0) / 0.4
        s = 0.9 * (0.5 + 0.5 * ease_back(k)) if k < 1 else 0.9
        paste_scaled(fr, PLOV, 540, 1580, s, "center")
    elif kind == "plov_big":
        k = (t - t0) / 0.4
        s = 1.25 * (0.6 + 0.4 * ease_back(k)) if k < 1 else 1.25 + 0.02 * math.sin(t * 3)
        paste_scaled(fr, PLOV, 540, 1020, s, "center")
    elif kind == "vs":
        labels = kw.get("labels", (("КЕЛИН", 290, (44, 123, 191)), ("ҚАЙНОНА", 790, (155, 29, 58))))
        k = min(1, (t - t0) / 0.3)
        f = font(60, 900, 90)
        for txt, x, col in labels:
            w_, h_, b = text_size(txt, f)
            bw = max(360, w_ + 60)
            im = Image.new("RGBA", (bw, 110), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((0, 0, bw - 1, 109), 24, fill=col + (255,))
            d.text(((bw - w_) / 2 - b[0], (110 - h_) / 2 - b[1]), txt, font=f, fill=(255, 255, 255))
            paste_scaled(fr, im, x, 640, 0.6 + 0.4 * ease_back(k), "center", k)


def frame(t):
    shot = SHOTS[-1]
    for s in SHOTS:
        if s[0] <= t < s[1]:
            shot = s
            break
    t0, t1, bg, layers, avatar, fx = shot
    fr = bg.copy()
    for L in layers:
        if L[0] == "char":
            draw_layer(fr, t, L)
    for L in layers:
        if L[0] != "char":
            draw_layer(fr, t, L)
    if avatar:
        k = int(t * 9)
        face = "hav_open" if ((k * 7919) % 5) not in (0, 3) and t < TOTAL - 0.45 else "hav_smile"
        E.draw_avatar(fr, t, face)
    tags, _ = E.static_chrome()
    for im, pad, (x, y) in tags:
        fr.alpha_composite(im, (x - pad, y - pad))
    lt = t - t0
    if fx == "punch":
        fr = E.punch(fr, lt)
    elif fx == "shake" and lt < 1.6:
        a = 14 * (1 - lt / 1.6)
        dx, dy = int(a * math.sin(lt * 55)), int(a * math.cos(lt * 47))
        fr = fr.transform(fr.size, Image.AFFINE, (1, 0, dx, 0, 1, dy), resample=Image.BILINEAR)
        fr = E.punch(fr, lt, 0.5, 0.18)
    elif fx == "slowzoom":
        s = 1 + 0.06 * lt / (t1 - t0)
        nw, nh = int(W * s), int(H * s)
        fr = fr.resize((nw, nh), Image.BILINEAR).crop(((nw - W) // 2, (nh - H) // 3, (nw - W) // 2 + W, (nh - H) // 3 + H))
    c = caption(t)
    if c:
        im = caption_img(*c)
        fr.alpha_composite(im, (int(540 - im.width / 2), 1250))
    return fr


def run(out, argv):
    if len(argv) > 1 and argv[1] == "stills":
        ts = [float(x) for x in argv[2:]]
        ims = [frame(t).convert("RGB").resize((360, 640)) for t in ts]
        sheet = Image.new("RGB", (360 * min(6, len(ims)), 640 * ((len(ims) + 5) // 6)), (0, 0, 0))
        for i, im in enumerate(ims):
            sheet.paste(im, ((i % 6) * 360, (i // 6) * 640))
        sheet.save(out.replace(".mp4", "_stills.jpg"), quality=85)
        return
    tmp = out.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    n = int(round(TOTAL * FPS))
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    os.rename(tmp, out)
    print("done", out)


# ---------------------------------------------------------------- series additions (Latin text, part badge, follow CTA)
def auto_lines(raw_json):
    """Lines straight from the spoken words (Latin): a new line at every [tag]; 'Chat Ji Pi Ti..' -> ChatGPT."""
    W_ = json.load(open(raw_json))
    lines, cur, inb = [], [], False
    i = 0
    while i < len(W_):
        w = W_[i]; t = w["text"]
        if t.startswith("["):
            inb = True
            if cur:
                lines.append(cur); cur = []
        if inb:
            if t.endswith("]"):
                inb = False
            i += 1
            continue
        if t in ("—", "-", "–"):
            i += 1
            continue
        if t.strip('"\'').lower() == "chat" and i + 3 < len(W_):
            last = W_[i + 3]
            suf = last["text"][2:] if last["text"][:2].lower() == "ti" else ""
            pre = '"' if t.startswith('"') else ""
            cur.append((pre + "ChatGPT" + suf, w["start"], last["end"]))
            i += 4
            continue
        cur.append((t, w["start"], w["end"]))
        i += 1
    if cur:
        lines.append(cur)
    return lines


def set_latin_chrome():
    t1, p1 = banner("USTOZ AI", 34, (20, 20, 20), (255, 204, 51), 0)
    t2, p2 = banner("AI SABOQLARI", 26, (255, 204, 51), (20, 20, 20), 0)
    E.static_chrome()
    E.TAGS[:] = [(t1, p1, (44, 52)), (t2, p2, (44, 106))]
    _orig = E.banner

    def _b(t, *a, **k):
        return _orig("USTOZ AI" if t == "УСТОЗ AI" else t, *a, **k)
    E.banner = _b


def part_badge(n):
    im, pad = banner(f"{n}-QISM", 40, (214, 48, 49), (255, 255, 255), 0)
    return ("badge", 0, None, dict(im=im, pad=pad))


def follow_card(fr, t, t0):
    """Profile card with a Follow button that gets tapped."""
    k = min(1, (t - t0) / 0.35)
    cw, chh = 860, 430
    im = Image.new("RGBA", (cw, chh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, cw - 1, chh - 1), 40, fill=(255, 255, 255, 255))
    av = img("hav_smile").resize((170, 170), Image.LANCZOS)
    m = Image.new("L", (170, 170), 0); ImageDraw.Draw(m).ellipse((0, 0, 169, 169), fill=255)
    ring = Image.new("RGBA", (186, 186), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse((0, 0, 185, 185), fill=(221, 42, 123, 255))
    im.alpha_composite(ring, (42, 42))
    tile = Image.new("RGBA", (170, 170), (255, 214, 92, 255)); tile.alpha_composite(av); tile.putalpha(m)
    im.alpha_composite(tile, (50, 50))
    d.text((260, 70), "gulhayo.ai", font=font(62, 900, 100), fill=(20, 20, 20))
    d.text((262, 150), "Ustoz AI · Buva va sun'iy intellekt", font=font(34, 500, 100), fill=(90, 90, 90))
    tapped = False
    bx0, by0, bx1, by1 = 50, 270, cw - 50, 380
    pulse = 1 + (0.04 * math.sin((t - t0) * 9) if not tapped else 0)
    col = (230, 230, 232) if tapped else (0, 149, 246)
    d.rounded_rectangle((bx0, by0, bx1, by1), 22, fill=col + (255,))
    txt = "Obuna bo'ldingiz" if tapped else "OBUNA BO'LISH"
    f = font(58, 900, 100)
    tw, th, b = text_size(txt, f)
    d.text(((bx0 + bx1 - tw) / 2 - b[0], (by0 + by1 - th) / 2 - b[1]), txt, font=f, fill=(20, 20, 20) if tapped else (255, 255, 255))
    sh, pad = shadowed(im, 18, (0, 12), 0.4)
    paste_scaled(fr, sh, 540, 760, (0.6 + 0.4 * ease_back(k)) * pulse, "center", k)
    # tapping hand (loops every 1.4 s)
    if t > t0 + 0.5:
        ph = ((t - t0 - 0.5) % 1.4) / 1.4
        hx, hy = 700, 1010 - (14 if 0.45 < ph < 0.6 else 0)
        dd = ImageDraw.Draw(fr)
        if ph > 0.45:
            r = 20 + (ph - 0.45) * 300
            dd.ellipse((hx - r, hy - 40 - r, hx + r, hy - 40 + r), outline=(255, 255, 255), width=7)
        sk, ink = (240, 200, 165), (40, 30, 20)
        dd.rounded_rectangle((hx - 22, hy - 40, hx + 22, hy + 70), 22, fill=sk, outline=ink, width=5)
        dd.rounded_rectangle((hx - 40, hy + 40, hx + 70, hy + 160), 40, fill=sk, outline=ink, width=5)
        for i in range(3):
            dd.rounded_rectangle((hx + 18, hy + 30 + i * 34, hx + 78, hy + 64 + i * 34), 16, fill=sk, outline=ink, width=4)
