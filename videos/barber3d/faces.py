# Face artwork for the 3D characters: one RGBA image per expression, mapped onto a decal shell on the front of the head.
# Our own face library, drawn to the measured house rules (references/reports/characters.md 1.4 / 2.5):
#   eyes 0.26 W apart, brows 0.2 W above the eyes, mouth 0.19 W below, features shifted toward the look side,
#   dark plum ink with brush-tapered strokes, deadpan lidded half-disc default eye, no blush, no catchlights.
# Face units: x,y in [-1, 1] = half the head width (decal maps x,z in [-RX, RX]); y points down.
import math, os
from PIL import Image, ImageDraw

INK = (36, 23, 38, 255)
MOUTH = (84, 33, 42, 255)         # mouth interior #54212a
TONGUE = (226, 104, 116, 255)
WHITE = (255, 255, 255, 255)
SWEAT = (159, 212, 255, 255)
S = 1024                          # output size
SS = 2                            # supersampling factor
N = S * SS

EXPRS = ["neutral", "smile", "grin", "smug", "confused", "shock", "nervous", "pained",
         "bored", "angry", "laugh", "skeptical", "happy", "worried", "bs_want", "bs_drool"]

def P(x, y):
    return (N / 2 + x * N / 2, N / 2 + y * N / 2)

def U(v):                          # face units -> pixels
    return v * N / 2

# ---------------------------------------------------------------- stroke primitives
def _resample(pts, n=48):
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot = sum(seg) or 1e-6; out = []
    for k in range(n + 1):
        t = tot * k / n; i = 0
        while i < len(seg) - 1 and t > seg[i]: t -= seg[i]; i += 1
        f = t / (seg[i] or 1e-6); a, b = pts[i], pts[i + 1]
        out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
    return out

def _chaikin(pts, k=3):
    for _ in range(k):
        out = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            out += [(a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25), (a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75)]
        pts = out + [pts[-1]]
    return pts

def stroke(d, pts, w, taper=0.35, col=INK, prof=None, smooth=True):
    """brush stroke along pts (face units): width w (face units) in the middle, tapering to taper*w at the ends.
    prof(t) overrides the width profile (0..1 multiplier)."""
    pts = [P(*p) for p in pts]
    if smooth and 2 < len(pts) < 12: pts = _chaikin(pts)
    pts = _resample(pts); n = len(pts) - 1; W = U(w)
    if prof is None:
        prof = lambda t: taper + (1 - taper) * math.sin(math.pi * t) ** 0.55
    L, R, ws = [], [], []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(n, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1e-6
        nx, ny = -dy / l, dx / l; ww = W * prof(i / n) / 2; ws.append(ww)
        L.append((p[0] + nx * ww, p[1] + ny * ww)); R.append((p[0] - nx * ww, p[1] - ny * ww))
    d.polygon(L + R[::-1], fill=col)
    for p, ww in ((pts[0], ws[0]), (pts[-1], ws[-1])):
        d.ellipse([p[0] - ww, p[1] - ww, p[0] + ww, p[1] + ww], fill=col)

def arc(cx, cy, rx, ry, a0, a1, n=32):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def ell(d, cx, cy, rx, ry, fill=INK, outline=None, width=0):
    x, y = P(cx, cy); d.ellipse([x - U(rx), y - U(ry), x + U(rx), y + U(ry)], fill=fill,
                                outline=outline, width=int(U(width)) if width else 0)

def poly(d, pts, fill):
    d.polygon([P(*p) for p in pts], fill=fill)

def rot(p, c, ang):
    a = math.radians(ang); x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))

# ---------------------------------------------------------------- features
LW = 0.075                         # lid / eye line width (3.8u)
MW = 0.085                         # mouth line width (~4.5u, bold enough for phone size)
BW = 0.105                         # brow max thickness (5u)

def eye_lidded(im, x, y, side, lk, heavy=0.36, tilt=0.0, rx=0.105, ry=0.14, lidw=0.40):
    """deadpan eye: a lid line with a dark half-disc pupil hanging under it.
    heavy: 0 = lid at pupil top (wide awake), 1 = lid at pupil bottom (closed). tilt (deg) rotates the lid,
    positive = outer end lower (sleepy / sad), negative = outer end higher (angry)."""
    lay = Image.new("L", im.size, 0); ld = ImageDraw.Draw(lay)
    px = x + 0.065 * lk; py = y + 0.02
    ell(ld, px, py, rx, ry, fill=255)
    ly = py - ry + 2 * ry * heavy                  # lid height
    t = tilt * side                                # side: -1 left eye, +1 right eye (outer end = side)
    a, b = rot((x - lidw / 2, ly), (x, ly), t), rot((x + lidw / 2, ly), (x, ly), t)
    ux, uy = b[0] - a[0], b[1] - a[1]; l = math.hypot(ux, uy); ux, uy = ux / l, uy / l
    nx, ny = uy, -ux                               # points up (y down)
    p0 = (a[0] - ux * 2, a[1] - uy * 2); p1 = (b[0] + ux * 2, b[1] + uy * 2)
    ld.polygon([P(*p) for p in (p0, p1, (p1[0] + nx * 3, p1[1] + ny * 3), (p0[0] + nx * 3, p0[1] + ny * 3))], fill=0)
    im.paste(INK, (0, 0), lay)
    d = ImageDraw.Draw(im)
    mid = ((a[0] + b[0]) / 2 + nx * 0.012, (a[1] + b[1]) / 2 + ny * 0.012)
    stroke(d, [a, mid, b], LW, taper=0.55)

def eye_dot(d, x, y, lk, rx=0.095, ry=0.14):
    ell(d, x + 0.03 * lk, y, rx, ry)

def eye_wide(d, x, y, lk, r=0.21, pr=0.055, ring=0.05):
    ell(d, x, y, r, r * 1.04, fill=WHITE, outline=INK, width=ring)
    ell(d, x + (r - pr - ring - 0.03) * 0.75 * lk, y, pr, pr * 1.1)

def eye_happy(d, x, y, w=0.16, h=0.10):           # closed upward arc  ∩
    stroke(d, arc(x, y + h * 0.6, w, h * 1.4, 200, 340), LW * 1.05, taper=0.45)

def eye_squeeze(d, x, y, side, w=0.13, h=0.085):  # > <  (points toward the nose)
    tip = x - side * w * 0.55
    stroke(d, [(x + side * w * 0.6, y - h), (tip, y), (x + side * w * 0.6, y + h)], LW, taper=0.45, smooth=False)

def eye_closed(d, x, y, w=0.15, down=0.035):      # blink: soft downward arc
    stroke(d, arc(x, y - down, w, down * 2.2, 20, 160), LW, taper=0.4)

def brow(d, x, y, side, inner=0.0, outer=0.0, arch=0.03, length=0.34, w=BW):
    """tapered brow, thick inner end -> thin outer end. inner/outer: vertical offsets (face units, + = down)."""
    xi = x - side * length * 0.45; xo = x + side * length * 0.55
    m = ((xi + xo) / 2, y + (inner + outer) / 2 - arch)
    stroke(d, [(xi, y + inner), m, (xo, y + outer)], w,
           prof=lambda t: (1.0 - 0.5 * t ** 1.4) * (0.55 + 0.45 * math.sin(math.pi * min(1.0, 0.25 + t * 0.9)) ** 0.5))

def teeth_box(d, cx, cy, w, h, cols=4, rows=2, r=0.06, lw=0.05):
    x0, y0 = P(cx - w / 2, cy - h / 2); x1, y1 = P(cx + w / 2, cy + h / 2)
    d.rounded_rectangle([x0, y0, x1, y1], radius=U(r), fill=WHITE, outline=INK, width=int(U(lw)))
    gw = max(2, int(U(lw * 0.32)))
    for k in range(1, cols):
        xx = x0 + (x1 - x0) * k / cols; d.line([(xx, y0 + 2), (xx, y1 - 2)], fill=INK, width=gw)
    for k in range(1, rows):
        yy = y0 + (y1 - y0) * k / rows; d.line([(x0 + 2, yy), (x1 - 2, yy)], fill=INK, width=gw)

def open_mouth(im, cx, top, w, h, teeth=0.0, tongue=True, lw=MW):
    """D mouth: flat top at y=top, round bottom, ink rim. teeth: height of a white top-teeth band (face units)."""
    d = ImageDraw.Draw(im); o = lw * 0.6
    poly(d, [(cx - w - o, top - o), (cx + w + o, top - o)] + arc(cx, top, w + o, h + o, 0, 180), INK)
    m = Image.new("L", im.size, 0); md = ImageDraw.Draw(m)
    poly(md, [(cx - w, top), (cx + w, top)] + arc(cx, top, w, h, 0, 180), 255)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rectangle([0, 0, N, N], fill=MOUTH)
    if tongue: ell(ld, cx + w * 0.12, top + h * 1.02, w * 0.55, h * 0.42, fill=TONGUE)
    if teeth:
        ld.rectangle([0, 0, N, P(0, top + teeth)[1]], fill=WHITE)
        for k in (-1, 0, 1):
            xx = P(cx + k * w * 0.36, 0)[0]; ld.line([(xx, 0), (xx, P(0, top + teeth)[1])], fill=INK, width=int(U(lw * 0.35)))
    im.paste(lay, (0, 0), m)

def sweat(d, x, y, s=0.085):
    poly(d, [(x, y - s * 1.7)] + arc(x, y, s, s, -35, 215), INK)
    i = s - 0.028
    poly(d, [(x, y - s * 1.7 + 0.045)] + arc(x, y, i, i, -35, 215), SWEAT)

# ---------------------------------------------------------------- expressions
def face(expr, blink=0.0, look=0.0):
    """look: -1..1 shifts the features sideways (toward where the character looks)."""
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lk = max(-1.0, min(1.0, look))
    sx = 0.09 * lk + 0.02                      # eye pair shift toward the look side (adds to the 3D head yaw)
    ex = 0.26; ey = 0.01                       # half spacing: 0.26 W centre-to-centre
    E = [(-1, -ex + sx, ey), (1, ex + sx, ey)]
    by = -0.32                                 # brow line (0.16 W above the eyes: keeps clear of hats / hair)
    mx = 0.11 * lk + 0.03; my = 0.38           # mouth shift toward the look side, 0.19 W down
    hi = 1 if lk >= 0 else -1                  # facing side: that brow sits a touch higher (skeptical quirk)
    blinking = blink > 0.5

    def eyes(kind, **kw):
        for side, x, y in E:
            if blinking and kind not in ("happy", "squeeze"):
                eye_closed(d, x, y); continue
            if kind == "lid":
                eye_lidded(im, x, y, side, lk, **kw)
            elif kind == "dot":
                eye_dot(d, x, y, lk, kw.get("rx", 0.095), kw.get("ry", 0.14))
            elif kind == "wide":
                eye_wide(d, x, y, lk, kw.get("r", 0.21), kw.get("pr", 0.055))
            elif kind == "happy":
                eye_happy(d, x, y)
            elif kind == "squeeze":
                eye_squeeze(d, x, y, side)
    def brows(inner=0.0, outer=0.0, arch=0.03, dy=0.0, quirk=0.025, w=BW):
        for side, x, y in E:
            q = -quirk if side == hi else 0.0
            brow(d, x, by + dy + q, side, inner, outer, arch, w=w)

    if expr == "neutral":                      # deadpan: lidded half-discs, level brows, short tilted dash
        eyes("lid", heavy=0.36); brows(0.0, 0.0)
        stroke(d, [(mx - 0.11, my + 0.016), (mx + 0.11, my - 0.016)], MW, taper=0.3)
    elif expr == "smile":                      # dot ovals + smirk arc toward the facing side
        eyes("dot"); brows(0.0, -0.02, arch=0.035)
        c = mx + 0.03 * hi
        stroke(d, arc(c, my - 0.12, 0.17, 0.13, 25, 155), MW, taper=0.3)
    elif expr == "grin":                       # closed happy arcs + wide D with teeth band
        eyes("happy"); brows(-0.06, -0.06, arch=0.04)
        open_mouth(im, mx, my - 0.08, 0.30, 0.24, teeth=0.085)
    elif expr == "smug":                       # heavy lids sloping down outward, one brow up, sideways smirk
        eyes("lid", heavy=0.52, tilt=6)
        for side, x, y in E:
            if side == hi: brow(d, x, by - 0.06, side, 0.02, -0.05, 0.04)
            else: brow(d, x, by + 0.02, side, 0.0, 0.0, 0.0)
        c = mx + 0.06 * hi
        stroke(d, [(c - 0.13 * hi, my + 0.01), (c - 0.02 * hi, my + 0.04), (c + 0.08 * hi, my + 0.025), (c + 0.15 * hi, my - 0.035)], MW, taper=0.3)
    elif expr == "confused":                   # one eye smaller, brows uneven, squiggle
        for side, x, y in E:
            if blinking: eye_closed(d, x, y)
            elif side == hi: eye_dot(d, x, y - 0.01, lk, 0.095, 0.14)
            else: eye_dot(d, x, y + 0.01, lk, 0.07, 0.095)
            if side == hi: brow(d, x, by - 0.10, side, 0.04, -0.02, 0.07)
            else: brow(d, x, by + 0.04, side, 0.03, -0.01, 0.0)
        stroke(d, [(mx - 0.15, my + 0.025), (mx - 0.06, my - 0.03), (mx + 0.03, my + 0.025), (mx + 0.12, my - 0.025)], MW * 0.9, taper=0.5)
    elif expr == "shock":                      # big white circles almost touching, tiny pupils, tall O
        for side, x, y in E:
            if blinking: eye_closed(d, x, y)
            else: eye_wide(d, x - side * 0.015, y - 0.03, lk, 0.21, 0.05)
        brows(-0.10, -0.06, arch=0.06, dy=-0.04)
        ell(d, mx, my + 0.07, 0.15, 0.20, fill=INK)
        ell(d, mx, my + 0.075, 0.11, 0.16, fill=MOUTH)
        poly(d, arc(mx + 0.01, my + 0.215, 0.085, 0.05, 200, 340), TONGUE)
    elif expr == "nervous":                    # medium white eyes, worried brows, clenched teeth grid, sweat
        eyes("wide", r=0.16, pr=0.05)
        brows(-0.06, 0.04, arch=0.0)
        teeth_box(d, mx, my + 0.03, 0.46, 0.24, cols=4, rows=2)
        sweat(d, -hi * 0.60 + sx, -0.30)
    elif expr == "pained":                     # squeezed > < eyes, worried brows, teeth grid
        eyes("squeeze"); brows(-0.07, 0.05, arch=0.0)
        teeth_box(d, mx, my + 0.03, 0.48, 0.22, cols=4, rows=2)
    elif expr == "bored":                      # very heavy flat lids, low flat brows, flat dash off to one side
        eyes("lid", heavy=0.62); brows(0.04, 0.03, arch=0.0, quirk=0.0)
        stroke(d, [(mx - 0.08, my), (mx + 0.12, my + 0.005)], MW, taper=0.5)
    elif expr == "angry":                      # lids tilted up outward under hard V brows, frown
        eyes("lid", heavy=0.40, tilt=-12); brows(0.08, -0.05, arch=-0.01, dy=0.03, quirk=0.0, w=BW * 1.15)
        stroke(d, arc(mx, my + 0.11, 0.15, 0.09, 200, 340), MW, taper=0.4)
    elif expr == "laugh":                      # squeezed eyes, raised brows, big open D with tongue
        eyes("squeeze"); brows(-0.08, -0.07, arch=0.05)
        open_mouth(im, mx, my - 0.09, 0.30, 0.30, teeth=0.0)
    elif expr == "skeptical":                  # one squinting lid, other open; brow cocked high; small mouth
        for side, x, y in E:
            if blinking: eye_closed(d, x, y)
            elif side == hi: eye_lidded(im, x, y, side, lk, heavy=0.22)
            else: eye_lidded(im, x, y, side, lk, heavy=0.55, tilt=-4)
            if side == hi: brow(d, x, by - 0.10, side, 0.05, -0.02, 0.07)
            else: brow(d, x, by + 0.05, side, 0.02, 0.0, 0.0)
        ell(d, mx + 0.03 * hi, my + 0.01, 0.065, 0.05, fill=INK)
    elif expr == "happy":                      # closed happy arcs + soft smile
        eyes("happy"); brows(-0.03, -0.04, arch=0.04)
        stroke(d, arc(mx, my - 0.13, 0.19, 0.15, 25, 155), MW, taper=0.3)
    elif expr == "worried":                    # small dots, steep worried brows, wavy mouth
        eyes("dot", rx=0.07, ry=0.105); brows(-0.09, 0.05, arch=0.0)
        stroke(d, [(mx - 0.17, my + 0.015), (mx - 0.085, my - 0.035), (mx, my + 0.015), (mx + 0.085, my - 0.035), (mx + 0.17, my + 0.015)], MW * 0.9, taper=0.5)
    elif expr == "bs_want":                    # eager, pleading: wide dot eyes, inner brows raised, small open mouth reaching
        eyes("dot", rx=0.10, ry=0.15); brows(-0.10, 0.02, arch=0.05)
        ell(d, mx, my + 0.02, 0.08, 0.06, fill=INK)
        ell(d, mx, my + 0.025, 0.055, 0.035, fill=MOUTH)
    elif expr == "bs_drool":                   # dazed, hungry: heavy lids, slack open mouth with a drip
        eyes("lid", heavy=0.48); brows(0.02, 0.02, arch=0.02, quirk=0.0)
        open_mouth(im, mx, my - 0.06, 0.28, 0.20, teeth=0.0)
        stroke(d, [(mx + 0.10, my + 0.16), (mx + 0.115, my + 0.24), (mx + 0.11, my + 0.31)], MW * 0.6, taper=0.6)
    else:
        raise KeyError(expr)
    return im.resize((S, S), Image.LANCZOS)

def write_all(out):
    os.makedirs(out, exist_ok=True)
    names = []
    for e in EXPRS:
        for b in (0, 1):
            for lk in (-1, 0, 1):
                n = f"{e}_{b}_{lk + 1}.png"; face(e, b, lk).save(os.path.join(out, n)); names.append(n)
    return names

def grid(path, cell=256, look=0, small=0):
    """review sheet: every expression (open row, blink row) on a white head with an ink rim.
    small > 0 adds a phone-size row (cell // small) under each pair."""
    cols = 7; rows = (len(EXPRS) + cols - 1) // cols
    lab = 22
    sh = Image.new("RGB", (cols * cell, rows * (cell + lab) * 2), (236, 228, 214))
    d = ImageDraw.Draw(sh)
    for i, e in enumerate(EXPRS):
        for b in (0, 1):
            x0 = (i % cols) * cell; y0 = ((i // cols) * 2 + b) * (cell + lab)
            head = Image.new("RGBA", (cell, cell), (0, 0, 0, 0)); hd = ImageDraw.Draw(head)
            m = cell * 0.04; hd.ellipse([m, m * 1.8, cell - m, cell - m * 0.6], fill=(252, 248, 245, 255), outline=INK, width=int(cell * 0.035))
            f = face(e, b, look).resize((int(cell * 0.92), int(cell * 0.92)), Image.LANCZOS)
            head.alpha_composite(f, (int(cell * 0.04), int(cell * 0.05)))
            sh.paste(head, (x0, y0), head)
            d.text((x0 + 8, y0 + cell + 3), f"{e}  blink={b}", fill=(40, 30, 40))
    sh.save(path)
    return path

if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "faces"
    write_all(out)
    grid(os.path.join(out, "..", "face_grid.png"))
