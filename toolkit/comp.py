import os, sys, json, subprocess, math
import numpy as np
from PIL import Image, ImageFilter
CLIP, VOICE, SHEET, OUTF = os.environ["CLIP"], os.environ.get("VOICE", ""), os.environ["SHEET"], os.environ["OUTF"]
S = json.loads(os.environ["SCHED"]); LIMIT = int(os.environ.get("LIMIT", "0"))
W, H, FPS = 1080, 1920, 30
SC, CX, INS = 2.05, 715, 8
sheet = np.asarray(Image.open(SHEET).convert("RGB")).astype(np.int16)
sh, sw = sheet.shape[:2]
sprites = []
for i in range(6):
    r, c = divmod(i, 3)
    cell = sheet[r * sh // 2 + INS:(r + 1) * sh // 2 - INS, c * sw // 3 + INS:(c + 1) * sw // 3 - INS]
    R, G, B = cell[:, :, 0], cell[:, :, 1], cell[:, :, 2]
    d = G - np.maximum(R, B)
    a = np.clip(1.0 - (d - 25) / 70.0, 0, 1)
    G2 = np.minimum(G, np.maximum(R, B) + 8)
    rgba = np.dstack([R, G2, B, (a * 255)]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")
    nw, nh = int(im.width * SC), int(im.height * SC)
    im = im.resize((nw, nh), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    al = np.asarray(im)[:, :, 3].astype(np.float32) / 255
    al = np.clip((al - 0.15) / 0.7, 0, 1)
    # halftone shadow
    P = 22
    canvas_a = np.zeros((nh + P, nw + P), np.float32); canvas_a[:nh, :nw] = al
    shd = np.zeros_like(canvas_a); shd[P - 4:, P - 4:] = canvas_a[:nh + 4, :nw + 4][: nh + P - (P - 4), : nw + P - (P - 4)]
    yy, xx = np.mgrid[0:nh + P, 0:nw + P]
    dots = (((xx + (yy // 10 % 2) * 5) % 10 - 4) ** 2 + (yy % 10 - 4) ** 2) <= 10
    shd = shd * dots
    rgb = np.zeros((nh + P, nw + P, 3), np.float32)
    rgb[:nh, :nw] = np.asarray(im)[:, :, :3]
    sa = shd * (1 - canvas_a)
    outa = canvas_a + sa
    col = np.array([58, 84, 150], np.float32)
    pm = rgb * canvas_a[:, :, None] + col * sa[:, :, None]
    sprites.append((pm, outa))
    ys, xs = np.where(al > 0.5)
    print("pose", i, "size", nw, nh, "bbox", xs.min(), xs.max(), ys.min(), ys.max(), "top_row_cov", round(float(al[:3].mean()), 3), "edge_cov", round(float(al[:, :3].mean()), 3), round(float(al[:, -3:].mean()), 3), flush=True)
scenes = S["scenes"]; talk = S["talk"]; total = S["total"]
nfr = int(round(total * FPS))
if LIMIT: nfr = min(nfr, LIMIT)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", CLIP, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
if VOICE:
    cmd += ["-i", VOICE, "-filter_complex", "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,apad=pad_dur=2[a]", "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest"]
cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUTF]
enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
ti = 0
for n in range(nfr):
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
    t = n / FPS
    si = max(i for i in range(len(scenes)) if scenes[i][0] <= t)
    lt = t - scenes[si][0]
    pm, a = sprites[scenes[si][1]]
    while ti < len(talk) - 1 and talk[ti][1] < t: ti += 1
    speaking = talk[ti][0] <= t <= talk[ti][1]
    k = max(0.0, 1 - lt / 0.2)
    dy = int(70 * k * k + 5 * math.sin(t * 2.2) - (5 * abs(math.sin(t * 9.5)) if speaking else 0))
    hh, ww = a.shape
    x0 = int(CX - (ww - 22) / 2); y0 = H - (hh - 22) + 12 + dy
    xa, xb = max(0, x0), min(W, x0 + ww); ya, yb = max(0, y0), min(H, y0 + hh)
    sa = a[ya - y0:yb - y0, xa - x0:xb - x0][:, :, None]
    sp = pm[ya - y0:yb - y0, xa - x0:xb - x0]
    reg = fr[ya:yb, xa:xb].astype(np.float32)
    fr[ya:yb, xa:xb] = (reg * (1 - sa) + sp).clip(0, 255).astype(np.uint8)
    enc.stdin.write(fr.tobytes())
    if LIMIT and n in (5, 400, 1250):
        Image.fromarray(fr).save(f"/workspace/still_{n}.png")
enc.stdin.close(); print("enc", enc.wait(), "frames", n + 1, flush=True)
dec.kill()
