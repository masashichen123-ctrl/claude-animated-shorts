# Hand-painted style textures (PIL + numpy), tuned to the reference look:
# saturated flat colour fields, per-piece tone variation, thin dark painted "ink" seams (thinner and softer than the
# geometry ink), light bevel highlights on the lit edge, broad hand-painted gradients and a little wear.
# Everything is drawn 2x and downsampled (crisp anti-aliased lines) and tiles seamlessly.
import os, random, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tex")
os.makedirs(OUT, exist_ok=True)
SS = 2   # supersampling

def _rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _cl(v): return max(0, min(255, int(round(v))))
def _jit(c, r, k=10):
    j = r.randint(-k, k); return tuple(_cl(v + j + r.randint(-2, 2)) for v in c)
def _mul(c, m): return tuple(_cl(v * m) for v in c)
def _mix(a, b, t): return tuple(_cl(x + (y - x) * t) for x, y in zip(a, b))
def _ink(c, k=0.32, tint=(46, 28, 52)):
    """dark painted seam colour derived from a base colour: darker, slightly violet (like the ref ink #32221f/#4c3234)."""
    return _mix(_mul(c, k), tint, 0.35)
def _sat(c, s=1.15):
    m = sum(c) / 3.0; return tuple(_cl(m + (v - m) * s) for v in c)

def _noise(size, cells, seed, octaves=2):
    """tileable low-frequency value noise in [-1, 1] (cells per tile on the coarsest octave)."""
    r = np.random.RandomState(seed); acc = np.zeros((size, size), np.float32); amp = 1.0; tot = 0.0
    for o in range(octaves):
        k = cells * (2 ** o); g = r.rand(k, k).astype(np.float32)
        big = np.tile(g, (3, 3)); im = Image.fromarray((big * 255).astype(np.uint8), "L")
        im = im.resize((k * 3 * (size // k), k * 3 * (size // k)), Image.BICUBIC)
        s = size // k * k; im = im.crop((s, s, 2 * s, 2 * s)).resize((size, size), Image.BICUBIC)
        acc += amp * (np.asarray(im, np.float32) / 127.5 - 1.0); tot += amp; amp *= 0.5
    return acc / tot

def _apply_field(im, field, amt):
    """multiply the image by (1 + amt*field): broad painted value drift."""
    a = np.asarray(im, np.float32) * (1.0 + amt * field)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")

def _finish(im, size, p, field=None):
    im = im.resize((size, size), Image.LANCZOS)
    if field is not None: im = _apply_field(im, *field)
    im.save(p); return p

def _wrap_rect(d, box, S, **kw):
    """draw a rectangle that may cross the tile edge (draw the wrapped copies too)."""
    x0, y0, x1, y1 = box
    for dx in (-S, 0, S):
        for dy in (-S, 0, S):
            if x1 + dx < 0 or x0 + dx > S or y1 + dy < 0 or y0 + dy > S: continue
            d.rectangle([x0 + dx, y0 + dy, x1 + dx, y1 + dy], **kw)

def _wrap_line(d, pts, S, **kw):
    for dx in (-S, 0, S):
        for dy in (-S, 0, S):
            d.line([(x + dx, y + dy) for x, y in pts], **kw)

def _wrap_ellipse(d, box, S, **kw):
    x0, y0, x1, y1 = box
    for dx in (-S, 0, S):
        for dy in (-S, 0, S):
            if x1 + dx < 0 or x0 + dx > S or y1 + dy < 0 or y0 + dy > S: continue
            d.ellipse([x0 + dx, y0 + dy, x1 + dx, y1 + dy], **kw)

def _speckle(d, r, box, col, n, rad, S):
    x0, y0, x1, y1 = box
    if x1 <= x0 or y1 <= y0: return
    for _ in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); s = r.uniform(rad * 0.5, rad)
        _wrap_ellipse(d, [x - s, y - s, x + s, y + s], S, fill=col)

# ---------------------------------------------------------------------------------------------------------- brick
def brick(name="brick", base="#b55a45", mortar="#6e4a44", n_rows=16, n_cols=6, size=1024, seed=1,
          ink=None, var=1.0, light_mortar=True):
    """Running-bond brick. mortar = joint colour (a light sandy mortar reads best: the dark painted seam is drawn
    separately in `ink`, under and right of each brick); per-brick hue/value variation, top-edge highlight,
    lower-edge shade, speckles, chipped corners, a few odd bricks, broad grime drift.
    light_mortar: if the given mortar is darker than the brick, lift it to a painted light joint."""
    p = os.path.join(OUT, name + ".png"); S = size * SS
    r = random.Random(seed); b = _sat(_rgb(base), 1.12); m = _rgb(mortar)
    if light_mortar and sum(m) < sum(b):
        m = _mix(_mix(b, (232, 208, 180), 0.55), m, 0.22)
    ik = _rgb(ink) if ink else _ink(b, 0.26)
    im = Image.new("RGB", (S, S), m); d = ImageDraw.Draw(im)
    bh = S / n_rows; bw = S / n_cols; g = max(2, S / 240)   # half joint
    tones = [b, _mul(_mix(b, (200, 60, 40), 0.3), 0.88), _mix(b, (240, 150, 95), 0.3), _mul(b, 0.74),
             _mix(b, (150, 90, 110), 0.22)]
    lw = max(2, S / 300)
    for i in range(n_rows):
        off = (bw / 2) * (i % 2) + r.uniform(-3, 3) * SS
        for j in range(n_cols):
            x0 = j * bw + off + g; y0 = i * bh + g; x1 = x0 + bw - 2 * g; y1 = y0 + bh - 2 * g
            t = r.random()
            c = tones[0] if t < 0.45 else tones[1] if t < 0.65 else tones[2] if t < 0.85 else tones[3] if t < 0.95 else tones[4]
            c = _jit(c, r, int(9 * var))
            _wrap_rect(d, [x0, y0, x1, y1], S, fill=c)
            _wrap_rect(d, [x0, y1 - (y1 - y0) * 0.30, x1, y1], S, fill=_mul(c, 0.9))
            _wrap_rect(d, [x0, y0, x1, y0 + (y1 - y0) * 0.16], S, fill=_mix(c, (255, 236, 205), 0.28))
            _wrap_line(d, [(x0 + lw, y1 + lw * 0.5), (x1 + lw * 0.5, y1 + lw * 0.5), (x1 + lw * 0.5, y0 + lw)], S,
                       fill=ik, width=int(lw))
            if r.random() < 0.18:
                cx = r.choice([x0, x1]); cy = r.choice([y0, y1]); s = r.uniform(4, 9) * SS
                _wrap_ellipse(d, [cx - s, cy - s, cx + s, cy + s], S, fill=m)
            _speckle(d, r, (x0 + 4 * SS, y0 + 4 * SS, x1 - 4 * SS, y1 - 4 * SS), _mul(c, 0.8), r.randint(0, 2), 1.8 * SS, S)
            if r.random() < 0.12:
                _speckle(d, r, (x0 + 4 * SS, y0 + 4 * SS, x1 - 4 * SS, y1 - 4 * SS), _mix(c, (255, 230, 200), 0.4), 2, 1.8 * SS, S)
            if r.random() < 0.06:
                x = r.uniform(x0 + 10, x1 - 10); pts = [(x, y0 + 2)]
                for k in range(3): pts.append((pts[-1][0] + r.uniform(-8, 8) * SS, pts[-1][1] + (y1 - y0) / 3))
                _wrap_line(d, pts, S, fill=_mul(c, 0.55), width=int(lw * 0.7))
    f = _noise(size, 3, seed + 11) * 0.6 + _noise(size, 8, seed + 12, 1) * 0.4
    return _finish(im, size, p, (f, 0.11 * var))

# ---------------------------------------------------------------------------------------------------------- tiles
def tiles(name="pave", base="#c9bcae", seam="#8d8079", n=8, size=1024, seed=2, jit=8, bond=0.0, ink=None,
          cracks=0.12, stains=10):
    """paving slabs: per-slab tone variation, lit bevel on the top/left edge, painted dark seam bottom/right,
    speckles, hairline cracks, soft stains; bond = row offset fraction (0 grid, 0.5 running bond)."""
    p = os.path.join(OUT, name + ".png"); S = size * SS
    r = random.Random(seed); b = _rgb(base); sm = _rgb(seam); ik = _rgb(ink) if ink else _ink(b, 0.3)
    im = Image.new("RGB", (S, S), sm); d = ImageDraw.Draw(im)
    t = S / n; g = max(2, S / 280); lw = max(2, S / 250); hl = _mix(b, (255, 250, 238), 0.4)
    for i in range(n):
        off = t * bond * (i % 2)
        for j in range(n):
            x0 = j * t + off + g; y0 = i * t + g; x1 = x0 + t - 2 * g; y1 = y0 + t - 2 * g
            c = _jit(b, r, jit)
            if r.random() < 0.18: c = _mix(c, _mul(b, 0.84), 0.8)
            elif r.random() < 0.12: c = _mix(c, hl, 0.35)
            _wrap_rect(d, [x0, y0, x1, y1], S, fill=c)
            _wrap_line(d, [(x0, y1 - lw), (x0, y0), (x1 - lw, y0)], S, fill=_mix(c, (255, 252, 240), 0.45), width=int(lw))
            _wrap_line(d, [(x0 + lw, y1), (x1, y1), (x1, y0 + lw)], S, fill=ik, width=int(lw))
            _speckle(d, r, (x0, y0, x1, y1), _mul(c, 0.84), r.randint(2, 6), 2.0 * SS, S)
            _speckle(d, r, (x0, y0, x1, y1), _mix(c, (255, 255, 245), 0.4), r.randint(1, 4), 1.6 * SS, S)
            if r.random() < cracks:
                x = r.uniform(x0, x1); y = r.uniform(y0, y1); pts = [(x, y)]; a = r.uniform(0, math.tau)
                for k in range(4):
                    a += r.uniform(-0.8, 0.8); L = r.uniform(0.08, 0.18) * t
                    pts.append((pts[-1][0] + math.cos(a) * L, pts[-1][1] + math.sin(a) * L))
                pts = [(min(max(px, x0 + 3), x1 - 3), min(max(py, y0 + 3), y1 - 3)) for px, py in pts]
                _wrap_line(d, pts, S, fill=_mul(c, 0.6), width=int(lw * 0.8))
    st = Image.new("L", (S, S), 0); sd = ImageDraw.Draw(st)
    for _ in range(stains):
        x, y = r.uniform(0, S), r.uniform(0, S); s = r.uniform(0.25, 0.7) * t
        _wrap_ellipse(sd, [x - s, y - s * 0.7, x + s, y + s * 0.7], S, fill=r.randint(40, 90))
    st = st.filter(ImageFilter.GaussianBlur(t * 0.18))
    im = Image.composite(Image.new("RGB", (S, S), _mul(b, 0.78)), im, st)
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)        # smooth painted gradient inside each slab: lit top-left
    gx = ((xx - t * bond * ((yy // t) % 2)) % t) / t; gy = (yy % t) / t
    im = Image.fromarray(np.clip(np.asarray(im, np.float32) * (1.0 - 0.07 * (gx + gy - 1.0))[..., None], 0, 255).astype(np.uint8))
    f = _noise(size, 2, seed + 21) * 0.6 + _noise(size, 6, seed + 22, 1) * 0.4
    return _finish(im, size, p, (f, 0.09))

# ---------------------------------------------------------------------------------------------------------- planks
def planks(name="wood", base="#a8693d", seam="#4a2a1c", n=6, size=1024, seed=3, vertical=True, joints=False,
           knots=True, nails=True, grain=1.0):
    """boards: thin near-black gap, lit lip on one side + shaded lip on the other, long wavy dark grain strokes,
    broad tone drift along each board, knots, nail dots; joints = staggered butt joints (floors)."""
    p = os.path.join(OUT, name + ".png"); S = size * SS
    r = random.Random(seed); b = _sat(_rgb(base), 1.08); sm = _rgb(seam); gap = _mix(sm, (18, 12, 24), 0.6)
    im = Image.new("RGB", (S, S), gap); d = ImageDraw.Draw(im)
    t = S / n; g = max(2.5, S / 260)
    def R(a0, b0, a1, b1, **kw):
        if vertical: _wrap_rect(d, [a0, b0, a1, b1], S, **kw)
        else: _wrap_rect(d, [b0, a0, b1, a1], S, **kw)
    def Lp(pts, **kw):
        _wrap_line(d, [(a, bb) if vertical else (bb, a) for a, bb in pts], S, **kw)
    def E(a, bb, ra, rb, **kw):
        if vertical: _wrap_ellipse(d, [a - ra, bb - rb, a + ra, bb + rb], S, **kw)
        else: _wrap_ellipse(d, [bb - rb, a - ra, bb + rb, a + ra], S, **kw)
    for i in range(n):
        a0 = i * t + g; a1 = (i + 1) * t - g; w = a1 - a0
        segs = [(0, S)]
        if joints:
            cut = r.uniform(0.15, 0.85) * S; segs = [(cut - S, cut), (cut, cut + S)]
        for (s0, s1) in segs:
            c = _jit(b, r, 11)
            R(a0, s0, a1, s1, fill=c)
            R(a0, s0, a0 + w * 0.07, s1, fill=_mix(c, (255, 238, 205), 0.30))
            R(a1 - w * 0.10, s0, a1, s1, fill=_mul(c, 0.84))
            gc = _mul(_mix(c, (60, 30, 30), 0.25), 0.72)
            for k in range(int(r.randint(3, 5) * grain)):
                aa = a0 + r.uniform(0.15, 0.85) * w; bb = s0 + r.uniform(0, 1) * (s1 - s0); L = r.uniform(0.25, 0.6) * S
                pts = []; ph = r.uniform(0, 6.28); amp = r.uniform(1.5, 4.5) * SS
                for q in range(17):
                    u = q / 16; pts.append((aa + amp * math.sin(ph + u * 5.0), bb + u * L))
                Lp(pts, fill=gc, width=int(max(2, S / 520)))
                if r.random() < 0.5:
                    Lp([(x + 3 * SS, y) for x, y in pts[2:12]], fill=_mix(c, (255, 235, 200), 0.18), width=int(max(2, S / 600)))
            if knots and r.random() < 0.45:
                aa = a0 + r.uniform(0.3, 0.7) * w; bb = r.uniform(s0, s1); ra = w * r.uniform(0.07, 0.12)
                E(aa, bb, ra * 1.9, ra * 3.2, fill=_mul(c, 0.9))
                E(aa, bb, ra * 1.2, ra * 2.0, outline=gc, width=int(max(2, S / 600)))
                E(aa, bb, ra * 0.55, ra * 0.9, fill=_mul(gc, 0.85))
            if nails:
                for bb in (s0 + 0.06 * (s1 - s0), s1 - 0.06 * (s1 - s0)):
                    for aa in (a0 + w * 0.25, a1 - w * 0.25):
                        E(aa, bb, 2.6 * SS, 2.6 * SS, fill=_mix(gap, (40, 34, 44), 0.5))
                        E(aa - 0.8 * SS, bb - 0.8 * SS, 0.9 * SS, 0.9 * SS, fill=_mix(c, (255, 255, 255), 0.4))
        if joints:
            for (s0, s1) in segs:
                R(a0, s0 - g, a1, s0 + g, fill=gap)
    # smooth tone drift along each board (periodic, so the tile still wraps)
    arr = np.asarray(im, np.float32).copy(); u = np.arange(S, dtype=np.float32) / S
    for i in range(n):
        prof = 1.0 + sum(r.uniform(0.015, 0.035) * np.sin(2 * np.pi * (k * u + r.random())) for k in (1, 2, 3))
        a0, a1 = int(i * t), int((i + 1) * t)
        if vertical: arr[:, a0:a1] *= prof[:, None, None]
        else: arr[a0:a1, :] *= prof[None, :, None]
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    f = _noise(size, 2, seed + 31) * 0.7 + _noise(size, 4, seed + 32, 1) * 0.3
    return _finish(im, size, p, (f, 0.10))

# ---------------------------------------------------------------------------------------------------------- asphalt
def asphalt(name="road", base="#5c5a66", size=1024, seed=4):
    p = os.path.join(OUT, name + ".png"); S = size * SS
    r = random.Random(seed); b = _rgb(base); im = Image.new("RGB", (S, S), b); d = ImageDraw.Draw(im)
    for _ in range(500):
        x, y = r.uniform(0, S), r.uniform(0, S); s = r.uniform(10, 40) * SS
        _wrap_ellipse(d, [x, y, x + s, y + s * r.uniform(0.5, 1)], S, fill=_jit(b, r, 7))
    im = im.filter(ImageFilter.GaussianBlur(3 * SS)); d = ImageDraw.Draw(im)
    for _ in range(1400):
        x, y = r.uniform(0, S), r.uniform(0, S); s = r.uniform(1.0, 2.4) * SS
        c = _mix(b, (215, 210, 220), 0.35) if r.random() < 0.5 else _mul(b, 0.7)
        _wrap_ellipse(d, [x, y, x + s, y + s], S, fill=c)
    for _ in range(5):
        x, y = r.uniform(0, S), r.uniform(0, S); a = r.uniform(0, 6.28); pts = [(x, y)]
        for k in range(8):
            a += r.uniform(-0.7, 0.7); pts.append((pts[-1][0] + math.cos(a) * 30 * SS, pts[-1][1] + math.sin(a) * 30 * SS))
        _wrap_line(d, pts, S, fill=_ink(b, 0.5), width=int(2 * SS))
    f = _noise(size, 2, seed + 41)
    return _finish(im, size, p, (f, 0.10))

# ---------------------------------------------------------------------------------------------------------- stripes
def stripes(name="pole", cols=("#d8323a", "#fbf6ee"), n=4, size=512, seams="#5a1c22"):
    """diagonal barber stripes for a cylinder UV (u around, v up): bands shear one full turn per 1/n height.
    Painted seam lines between bands, a soft inner tone in each band."""
    p = os.path.join(OUT, name + ".png")
    cs = [_sat(_rgb(c), 1.1) for c in cols]; sc = np.array(_rgb(seams), np.float32); k = len(cs)
    S = size * SS; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32) / S
    tt = (xx + yy) * n * k; f = tt % 1.0; band = tt.astype(np.int64) % k
    img = np.array(cs, np.float32)[band] * (1.0 - 0.08 * np.abs(f - 0.5) * 2)[..., None]
    img = np.where((f < 0.035)[..., None], sc, img)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").resize((size, size), Image.LANCZOS)
    im.save(p); return p

# ---------------------------------------------------------------------------------------------------------- awning
def awning(name="awning", cols=("#c8323a", "#f4eee4"), n=8, size=512, seam=None):
    """canvas stripes with painted seams, a soft fold tone in each stripe, stitch dashes, top-to-hem darkening."""
    p = os.path.join(OUT, name + ".png"); S = size * SS
    cs = [_sat(_rgb(c), 1.12) for c in cols]; sk = _rgb(seam) if seam else _ink(cs[0], 0.45)
    im = Image.new("RGB", (S, S)); d = ImageDraw.Draw(im); w = S / n
    for i in range(n):
        c = cs[i % 2]
        d.rectangle([i * w, 0, (i + 1) * w, S], fill=c)
        d.rectangle([i * w + w * 0.62, 0, (i + 1) * w, S], fill=_mul(c, 0.93))
        d.rectangle([i * w + w * 0.08, 0, i * w + w * 0.2, S], fill=_mix(c, (255, 250, 240), 0.25))
        d.line([(i * w, 0), (i * w, S)], fill=sk, width=int(max(2, S / 300)))
        for y in range(0, S, int(14 * SS)):
            d.line([((i + 1) * w - 5 * SS, y), ((i + 1) * w - 5 * SS, y + 6 * SS)], fill=_mul(c, 0.75), width=int(SS))
    yy = np.linspace(0, 1, S, dtype=np.float32)[:, None]
    a = np.asarray(im, np.float32) * (1.02 - 0.12 * yy)[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")
    return _finish(im, size, p, (_noise(size, 2, 51), 0.06))

# ---------------------------------------------------------------------------------------------------------- sign
def sign(name="sign", text="BARBER", bg="#2b3f73", fg="#f6e7c8", size=(1024, 256), ink="#141a30"):
    """painted board: vertical gradient, double border, letters with dark outline, drop shadow and top highlight."""
    from PIL import ImageFont
    p = os.path.join(OUT, name + ".png")
    W, H = size[0] * SS, size[1] * SS; b = _sat(_rgb(bg), 1.12); fgc = _rgb(fg); ik = _rgb(ink)
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    top = np.array(_mix(b, (255, 255, 255), 0.12), np.float32); bot = np.array(_mul(b, 0.72), np.float32)
    a = np.broadcast_to(top + (bot - top) * yy, (H, W, 3))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB"); d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/home/user/claude-animated-shorts/videos/barberpole/assets/Nunito-Black.ttf", int(H * 0.6))
    m = 10 * SS
    d.rounded_rectangle([m, m, W - m, H - m], radius=24 * SS, outline=ik, width=int(16 * SS))
    d.rounded_rectangle([m + 3 * SS, m + 3 * SS, W - m - 3 * SS, H - m - 3 * SS], radius=22 * SS, outline=fgc, width=int(9 * SS))
    d.rounded_rectangle([m + 22 * SS, m + 22 * SS, W - m - 22 * SS, H - m - 22 * SS], radius=14 * SS,
                        outline=_mix(b, fgc, 0.45), width=int(3 * SS))
    cx, cy = W / 2, H / 2 + 2 * SS
    d.text((cx + 7 * SS, cy + 8 * SS), text, font=f, fill=_mul(b, 0.45), anchor="mm")
    d.text((cx, cy), text, font=f, fill=fgc, anchor="mm", stroke_width=int(6 * SS), stroke_fill=ik)
    hl = Image.new("L", (W, H), 0); ImageDraw.Draw(hl).text((cx, cy), text, font=f, fill=255, anchor="mm")
    hl = hl.filter(ImageFilter.MinFilter(9))
    grad = Image.fromarray((np.clip(1.0 - (np.linspace(0, 1, H)[:, None] - 0.25) * 3.0, 0, 1) * 110).astype(np.uint8).repeat(W, 1), "L")
    im = Image.composite(Image.new("RGB", (W, H), (255, 255, 250)), im, ImageChops.multiply(hl, grad))
    im = im.resize(size, Image.LANCZOS); im.save(p); return p

# ---------------------------------------------------------------------------------------------------------- window
def window(name="win", glass="#ffd9a0", frame="#f2ead8", size=512, panes=(2, 2), warm=True, ink="#2a2238"):
    """glass with interior gradient + soft shelf/mirror silhouettes, diagonal glints, frame with thin ink lines."""
    p = os.path.join(OUT, name + ".png"); S = size * SS
    gl = _rgb(glass); fr = _rgb(frame); ik = _rgb(ink)
    yy = np.linspace(0, 1, S, dtype=np.float32)[:, None, None]
    top = np.array(_mix(gl, (255, 255, 255), 0.18), np.float32); bot = np.array(_mul(gl, 0.66), np.float32)
    a = np.broadcast_to(top + (bot - top) * yy, (S, S, 3))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB"); d = ImageDraw.Draw(im)
    r = random.Random(len(name)); sil = _mul(gl, 0.72)
    for k in range(3):
        x = r.uniform(0.1, 0.7) * S; y = r.uniform(0.45, 0.7) * S; w = r.uniform(0.12, 0.25) * S; h = r.uniform(0.15, 0.3) * S
        d.rounded_rectangle([x, y, x + w, y + h], radius=12 * SS, fill=sil)
    d.rectangle([0, 0.82 * S, S, S], fill=_mul(gl, 0.6))
    gls = Image.new("L", (S, S), 0); gd = ImageDraw.Draw(gls)
    for (u, wd) in ((0.18, 0.10), (0.36, 0.04), (0.64, 0.07)):
        x = u * S; gd.polygon([(x, 0), (x + wd * S, 0), (x + wd * S - 0.6 * S, S), (x - 0.6 * S, S)], fill=70)
    im = Image.composite(Image.new("RGB", (S, S), (255, 255, 252)), im, gls); d = ImageDraw.Draw(im)
    fw = S // 22; lw = int(2 * SS)
    for i in range(panes[0] + 1):
        x = i * (S - fw) / panes[0]; d.rectangle([x, 0, x + fw, S], fill=fr)
        d.line([(x + fw, 0), (x + fw, S)], fill=ik, width=lw); d.line([(x, 0), (x, S)], fill=ik, width=lw)
    for j in range(panes[1] + 1):
        y = j * (S - fw) / panes[1]; d.rectangle([0, y, S, y + fw], fill=fr)
        d.line([(0, y + fw), (S, y + fw)], fill=ik, width=lw); d.line([(0, y), (S, y)], fill=ik, width=lw)
    im = im.resize((size, size), Image.LANCZOS); im.save(p); return p

# ---------------------------------------------------------------------------------------------------------- plaster
def plaster(name="plaster", base="#e6d3ad", size=512, seed=5, cracks=6, patches=3, courses=0):
    """painted stucco: soft mottled value/hue drift, dabbed brush blotches, hairline cracks, a few chipped
    patches showing brick underneath; courses>0 adds faint horizontal render lines (rusticated)."""
    p = os.path.join(OUT, name + ".png"); S = size * SS
    r = random.Random(seed); b = _rgb(base)
    im = Image.new("RGB", (S, S), b); d = ImageDraw.Draw(im)
    for _ in range(90):                                   # dabbed brush blotches, light and dark
        x, y = r.uniform(0, S), r.uniform(0, S); s = r.uniform(0.03, 0.10) * S
        c = _mix(b, (255, 246, 228), r.uniform(0.06, 0.16)) if r.random() < 0.5 else _mul(_mix(b, (150, 110, 120), 0.15), r.uniform(0.9, 0.96))
        _wrap_ellipse(d, [x - s, y - s * 0.6, x + s, y + s * 0.6], S, fill=c)
    im = im.filter(ImageFilter.GaussianBlur(S * 0.012)); d = ImageDraw.Draw(im)
    ik = _ink(b, 0.45); lw = max(2, S // 420)
    if courses:
        for i in range(courses):
            y = (i + 0.5) * S / courses
            _wrap_line(d, [(0, y), (S, y)], S, fill=_mul(b, 0.82), width=lw * 2)
            _wrap_line(d, [(0, y - lw * 2), (S, y - lw * 2)], S, fill=_mix(b, (255, 248, 230), 0.35), width=lw)
    for _ in range(patches):                              # chipped plaster showing brick
        x, y = r.uniform(0, S), r.uniform(0, S); w, h = r.uniform(0.08, 0.16) * S, r.uniform(0.05, 0.10) * S
        pts = [(x + w * math.cos(a) * r.uniform(0.7, 1.1), y + h * math.sin(a) * r.uniform(0.7, 1.1)) for a in np.linspace(0, math.tau, 11)[:-1]]
        d.polygon(pts, fill=_mul(b, 0.86)); d.line(pts + [pts[0]], fill=ik, width=lw)
        br = (176, 92, 70); bh = h * 0.28
        for k in range(3):
            yy = y - h * 0.4 + k * bh * 1.15; off = (k % 2) * w * 0.25
            for j in range(3):
                xx = x - w * 0.6 + off + j * w * 0.42
                d.rectangle([xx, yy, xx + w * 0.36, yy + bh], fill=_jit(br, r, 10))
    for _ in range(cracks):                               # hairline cracks
        x, y = r.uniform(0, S), r.uniform(0, S); pts = [(x, y)]; a = r.uniform(0, math.tau)
        for k in range(6):
            a += r.uniform(-0.7, 0.7); L = r.uniform(0.015, 0.04) * S
            pts.append((pts[-1][0] + math.cos(a) * L, pts[-1][1] + math.sin(a) * L))
        _wrap_line(d, pts, S, fill=ik, width=lw)
    _speckle(d, r, (0, 0, S, S), _mul(b, 0.85), 160, 1.6 * SS, S)
    _speckle(d, r, (0, 0, S, S), _mix(b, (255, 255, 245), 0.3), 120, 1.4 * SS, S)
    f = _noise(size, 2, seed + 41) * 0.6 + _noise(size, 5, seed + 42, 1) * 0.4
    return _finish(im, size, p, (f, 0.08))

# ---------------------------------------------------------------------------------------------------------- glass
def glass(name="glass", kind="blue", size=256, panes=(2, 2), seed=1, curtains=True):
    """window glass only (the frame is geometry): deep sky reflection gradient (blue/teal) or warm lit interior,
    a soft recess shadow at the top/left, painted mullions with thin ink, a diagonal glint band + a star glint."""
    p = os.path.join(OUT, name + ".png"); S = size * SS; r = random.Random(seed)
    yy = np.linspace(0, 1, S, dtype=np.float32)[:, None, None]; xx = np.linspace(0, 1, S, dtype=np.float32)[None, :, None]
    if kind == "warm":
        top = np.array((255, 214, 140), np.float32); bot = np.array((196, 112, 60), np.float32)
        a = top + (bot - top) * (yy ** 0.8)
    else:
        if kind == "teal": top = np.array((40, 92, 104), np.float32); mid = np.array((96, 168, 176), np.float32); bot = np.array((24, 52, 70), np.float32)
        else: top = np.array((34, 58, 108), np.float32); mid = np.array((112, 160, 214), np.float32); bot = np.array((26, 38, 76), np.float32)
        t = np.clip(yy * 1.6, 0, 1); t2 = np.clip((yy - 0.62) / 0.38, 0, 1)
        a = top + (mid - top) * t; a = a + (bot - a) * t2
    a = np.broadcast_to(a, (S, S, 3)).copy()
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB"); d = ImageDraw.Draw(im)
    if kind == "warm":
        sil = (150, 84, 52)
        for k in range(2):                                # interior silhouettes: lamp, shelf
            x = r.uniform(0.15, 0.6) * S; w = r.uniform(0.15, 0.3) * S; y = r.uniform(0.55, 0.7) * S
            d.rounded_rectangle([x, y, x + w, S], radius=8 * SS, fill=sil)
        d.ellipse([0.62 * S, 0.12 * S, 0.84 * S, 0.3 * S], fill=(255, 240, 200))
        if curtains:
            cc = (170, 52, 48) if r.random() < 0.5 else (60, 110, 96)
            for sx in (0, 1):
                x0 = 0 if sx == 0 else S * 0.80; x1 = S * 0.20 if sx == 0 else S
                d.polygon([(x0, 0), (x1, 0), (x1 - (S * 0.08 if sx == 0 else -S * 0.08), S * 0.9), (x0, S)], fill=cc)
                for k in range(3):
                    x = x0 + (x1 - x0) * (k + 0.5) / 3; d.line([(x, 0), (x + (-1 if sx == 0 else 1) * S * 0.03, S * 0.9)], fill=_mul(cc, 0.7), width=2 * SS)
    else:
        sil = tuple(int(v) for v in (a[int(S * 0.8), 0] * 0.75))   # faint interior shapes in the lower glass
        for k in range(2):
            x = r.uniform(0.1, 0.6) * S; w = r.uniform(0.15, 0.3) * S; y = r.uniform(0.62, 0.75) * S
            d.rounded_rectangle([x, y, x + w, S], radius=8 * SS, fill=sil)
        if curtains and r.random() < 0.6:
            cc = (238, 228, 206)
            d.polygon([(0, 0), (S * 0.22, 0), (S * 0.12, S * 0.55), (0, S * 0.62)], fill=cc)
            d.line([(S * 0.22, 0), (S * 0.12, S * 0.55)], fill=(150, 140, 130), width=2 * SS)
    # glint bands (soft, screen-blended)
    gls = Image.new("L", (S, S), 0); gd = ImageDraw.Draw(gls)
    for (u, wd, al) in ((0.22, 0.16, 120), (0.46, 0.05, 90), (0.72, 0.09, 60)):
        x = u * S; gd.polygon([(x, 0), (x + wd * S, 0), (x + wd * S - 0.7 * S, S), (x - 0.7 * S, S)], fill=al)
    gls = gls.filter(ImageFilter.GaussianBlur(S * 0.01))
    im = Image.composite(Image.new("RGB", (S, S), (236, 246, 255) if kind != "warm" else (255, 248, 226)), im, gls)
    # recess shadow (top + left), like the glass sits back behind the frame
    sh = np.ones((S, S), np.float32)
    sh *= np.clip(0.45 + np.linspace(0, 1, S)[:, None] / 0.12 * 0.55, 0, 1)
    sh *= np.clip(0.6 + np.linspace(0, 1, S)[None, :] / 0.08 * 0.4, 0, 1)
    im = Image.fromarray(np.clip(np.asarray(im, np.float32) * sh[..., None], 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    # star glint
    gx, gy = 0.78 * S, 0.18 * S; L = 0.09 * S
    d.line([(gx - L, gy), (gx + L, gy)], fill=(255, 255, 255), width=2 * SS); d.line([(gx, gy - L), (gx, gy + L)], fill=(255, 255, 255), width=2 * SS)
    d.ellipse([gx - 4 * SS, gy - 4 * SS, gx + 4 * SS, gy + 4 * SS], fill=(255, 255, 255))
    # mullions
    fr = (236, 228, 210); ik = (36, 28, 40); fw = S // 28; lw = max(2, SS * 2)
    for i in range(1, panes[0]):
        x = i * S / panes[0] - fw / 2; d.rectangle([x, 0, x + fw, S], fill=fr); d.line([(x, 0), (x, S)], fill=ik, width=lw); d.line([(x + fw, 0), (x + fw, S)], fill=ik, width=lw)
    for j in range(1, panes[1]):
        y = j * S / panes[1] - fw / 2; d.rectangle([0, y, S, y + fw], fill=fr); d.line([(0, y), (S, y)], fill=ik, width=lw); d.line([(0, y + fw), (S, y + fw)], fill=ik, width=lw)
    im = im.resize((size, size), Image.LANCZOS); im.save(p); return p

# ---------------------------------------------------------------------------------------------------------- leaves
def leaves(name="leaves", base="#4f8f3a", size=512, seed=9):
    """painted foliage: mid green field covered in overlapping leaf dabs (dark under-leaves, mid, sunlit tips),
    a few dark ink leaf outlines. Tiles."""
    p = os.path.join(OUT, name + ".png"); S = size * SS; r = random.Random(seed); b = _rgb(base)
    im = Image.new("RGB", (S, S), _mul(b, 0.8)); d = ImageDraw.Draw(im)
    tones = [_mul(b, 0.62), _mul(b, 0.8), b, _mix(b, (214, 230, 120), 0.3), _mix(b, (240, 240, 150), 0.5)]
    ik = _ink(b, 0.3); lw = max(2, S // 380)
    for layer, (n, tl) in enumerate(((260, (0, 1)), (240, (1, 2)), (200, (2, 3)), (90, (3, 4)))):
        for _ in range(n):
            x, y = r.uniform(0, S), r.uniform(0, S); L = r.uniform(0.025, 0.045) * S; a = r.uniform(0, math.tau)
            c = _jit(tones[r.choice(tl)], r, 8)
            pts = []
            for k in range(12):
                u = k / 11 * math.tau; px = math.cos(u) * L; py = math.sin(u) * L * 0.45
                pts.append((x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)))
            for dx in (-S, 0, S):
                for dy in (-S, 0, S):
                    q = [(px + dx, py + dy) for px, py in pts]
                    d.polygon(q, fill=c)
                    if layer == 1 and r.random() < 0.12: d.line(q + [q[0]], fill=ik, width=lw)
    f = _noise(size, 2, seed + 51) * 0.6 + _noise(size, 5, seed + 52, 1) * 0.4
    return _finish(im, size, p, (f, 0.12))
