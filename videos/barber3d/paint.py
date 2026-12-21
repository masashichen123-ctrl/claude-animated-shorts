# Hand-painted style textures (PIL): flat colour blocks with darker seams painted in, slight per-tile variation.
import os, random
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tex")
os.makedirs(OUT, exist_ok=True)

def _rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _jit(c, r, k=10):
    j = r.randint(-k, k); return tuple(max(0, min(255, v + j + r.randint(-2, 2))) for v in c)
def _mul(c, m): return tuple(max(0, min(255, int(v * m))) for v in c)

def brick(name="brick", base="#b55a45", mortar="#6e4a44", n_rows=16, n_cols=6, size=1024, seed=1):
    p = os.path.join(OUT, name + ".png")
    r = random.Random(seed); im = Image.new("RGB", (size, size), _rgb(mortar)); d = ImageDraw.Draw(im)
    bh = size / n_rows; bw = size / n_cols; g = max(3, int(size / 180)); b = _rgb(base)
    for i in range(n_rows):
        off = (bw / 2) * (i % 2)
        for j in range(-1, n_cols + 1):
            x0 = j * bw + off; y0 = i * bh
            c = _jit(b, r, 12)
            d.rectangle([x0 + g, y0 + g, x0 + bw - g, y0 + bh - g], fill=c)
            d.rectangle([x0 + g, y0 + bh - g - 4, x0 + bw - g, y0 + bh - g], fill=_mul(c, 0.86))   # painted lower edge
    im.save(p); return p

def tiles(name="pave", base="#c9bcae", seam="#8d8079", n=8, size=1024, seed=2, jit=8):
    p = os.path.join(OUT, name + ".png")
    r = random.Random(seed); im = Image.new("RGB", (size, size), _rgb(seam)); d = ImageDraw.Draw(im)
    t = size / n; g = max(3, int(size / 220)); b = _rgb(base)
    for i in range(n):
        for j in range(n):
            c = _jit(b, r, jit); d.rectangle([j * t + g, i * t + g, (j + 1) * t - g, (i + 1) * t - g], fill=c)
    im.save(p); return p

def planks(name="wood", base="#a8693d", seam="#4a2a1c", n=6, size=1024, seed=3, vertical=True):
    p = os.path.join(OUT, name + ".png")
    r = random.Random(seed); im = Image.new("RGB", (size, size), _rgb(seam)); d = ImageDraw.Draw(im)
    t = size / n; g = max(3, int(size / 200)); b = _rgb(base)
    for i in range(n):
        c = _jit(b, r, 12)
        if vertical: d.rectangle([i * t + g, 0, (i + 1) * t - g, size], fill=c)
        else: d.rectangle([0, i * t + g, size, (i + 1) * t - g], fill=c)
        for k in range(3):   # grain strokes
            y = r.uniform(0, size); xx = i * t + r.uniform(0.2, 0.8) * t
            if vertical: d.line([(xx, y), (xx + r.uniform(-4, 4), y + r.uniform(60, 180))], fill=_mul(c, 0.86), width=3)
            else: d.line([(y, xx), (y + r.uniform(60, 180), xx)], fill=_mul(c, 0.86), width=3)
    im.save(p); return p

def asphalt(name="road", base="#5c5a66", size=1024, seed=4):
    p = os.path.join(OUT, name + ".png")
    r = random.Random(seed); im = Image.new("RGB", (size, size), _rgb(base)); d = ImageDraw.Draw(im)
    for _ in range(900):
        x, y = r.uniform(0, size), r.uniform(0, size); c = _jit(_rgb(base), r, 9); s = r.uniform(4, 14)
        d.ellipse([x, y, x + s, y + s], fill=c)
    im = im.filter(ImageFilter.GaussianBlur(1.2)); im.save(p); return p

def stripes(name="pole", cols=("#d8323a", "#fbf6ee"), n=4, size=512, seams="#5a1c22"):
    """diagonal barber stripes for a cylinder UV (u around, v up): bands shear one full turn per 1/n height."""
    p = os.path.join(OUT, name + ".png")
    im = Image.new("RGB", (size, size)); px = im.load(); cs = [_rgb(c) for c in cols]; sc = _rgb(seams); k = len(cs)
    for y in range(size):
        for x in range(size):
            t = (x / size + y / size * 1.0) * n * k / 1.0
            f = t % 1.0; band = int(t) % k
            px[x, y] = sc if f < 0.035 else cs[band]
    im.save(p); return p

def awning(name="awning", cols=("#c8323a", "#f4eee4"), n=8, size=512):
    p = os.path.join(OUT, name + ".png")
    im = Image.new("RGB", (size, size)); d = ImageDraw.Draw(im); w = size / n
    for i in range(n): d.rectangle([i * w, 0, (i + 1) * w, size], fill=_rgb(cols[i % 2]))
    im.save(p); return p

def sign(name="sign", text="BARBER", bg="#2b3f73", fg="#f6e7c8", size=(1024, 256)):
    from PIL import ImageFont
    p = os.path.join(OUT, name + ".png")
    im = Image.new("RGB", size, _rgb(bg)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/home/user/claude-animated-shorts/videos/barberpole/assets/Nunito-Black.ttf", int(size[1] * 0.62))
    d.rounded_rectangle([10, 10, size[0] - 10, size[1] - 10], radius=24, outline=_rgb(fg), width=10)
    d.text((size[0] / 2, size[1] / 2), text, font=f, fill=_rgb(fg), anchor="mm")
    im.save(p); return p

def window(name="win", glass="#ffd9a0", frame="#f2ead8", size=512, panes=(2, 2), warm=True):
    p = os.path.join(OUT, name + ".png")
    im = Image.new("RGB", (size, size), _rgb(glass)); d = ImageDraw.Draw(im)
    # interior hint: warm gradient + shelf silhouettes
    for y in range(size):
        k = y / size; c = _mul(_rgb(glass), 1.05 - 0.35 * k); d.line([(0, y), (size, y)], fill=c)
    fw = size // 22
    for i in range(panes[0] + 1):
        x = i * (size - fw) / panes[0]; d.rectangle([x, 0, x + fw, size], fill=_rgb(frame))
    for j in range(panes[1] + 1):
        y = j * (size - fw) / panes[1]; d.rectangle([0, y, size, y + fw], fill=_rgb(frame))
    im.save(p); return p
