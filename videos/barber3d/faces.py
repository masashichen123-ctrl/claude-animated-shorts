# Face artwork for the 3D characters: one RGBA image per expression, mapped onto a decal shell on the front of the head.
# Our own face library (dot eyes, ink brows, simple mouths), drawn to the measured house rules: eyes 0.26 W apart,
# dark plum ink, no blush, no catchlights.
import math, os
from PIL import Image, ImageDraw

INK = (36, 23, 38, 255)
S = 1024                      # image size; the decal maps x,z in [-0.5W, 0.5W] to [0, S]
def P(x, y):                  # face units: x,y in [-1, 1] (W/2), y down
    return (S / 2 + x * S / 2, S / 2 + y * S / 2)

def _line(d, pts, w):
    pts = [P(*p) for p in pts]
    d.line(pts, fill=INK, width=int(w), joint="curve")
    for p in (pts[0], pts[-1]):
        d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=INK)

def _arc(cx, cy, rx, ry, a0, a1, n=24):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def _dot(d, x, y, r):
    cx, cy = P(x, y); rr = r * S / 2
    d.ellipse([cx - rr, cy - rr * 1.12, cx + rr, cy + rr * 1.12], fill=INK)

def _ring(d, x, y, r, w=14, pupil=0.36):
    cx, cy = P(x, y); rr = r * S / 2
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(255, 255, 255, 255), outline=INK, width=w)
    pr = rr * pupil; d.ellipse([cx - pr, cy - pr, cx + pr, cy + pr], fill=INK)

def face(expr, blink=0.0, look=0.0):
    """look: -1..1 shifts the features sideways (toward where the character looks)."""
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ex = 0.30; ey = 0.0; sx = 0.08 * look + 0.04        # eye half-spacing ~0.26 W centre-to-centre -> 0.26 in these units * 2 / 2
    L, R = (-ex + sx, ey), (ex + sx, ey)
    mw = 6 + 0 * S                                         # brow / mouth line width (px)
    bw, lw = 34, 32
    def eyes_dots(r=0.13):
        if blink > 0.5:
            for (x, y) in (L, R): _line(d, [(x - 0.08, y), (x + 0.08, y)], lw)
        else:
            for (x, y) in (L, R): _dot(d, x, y, r)
    def brows(dy=-0.22, tilt=0.0, arch=0.0):
        for s, (x, y) in ((-1, L), (1, R)):
            a = (x - 0.1, y + dy + s * tilt), (x, y + dy - arch), (x + 0.1, y + dy - s * tilt)
            _line(d, list(a), bw)
    mx = sx * 0.8; my = 0.40
    if expr == "neutral":
        eyes_dots(); brows(); _line(d, [(mx - 0.15, my), (mx + 0.15, my)], lw)
    elif expr == "smile":
        eyes_dots(); brows(arch=0.03); _line(d, _arc(mx, my - 0.12, 0.21, 0.15, 20, 160), lw)
    elif expr == "grin":                                   # closed happy eyes + open smile
        for (x, y) in (L, R): _line(d, _arc(x, y + 0.04, 0.09, 0.08, 200, 340), lw)
        brows(dy=-0.26, arch=0.04)
        pts = _arc(mx, my - 0.16, 0.28, 0.24, 0, 180); d.polygon([P(*p) for p in pts], fill=INK)
        d.polygon([P(*p) for p in _arc(mx, my - 0.02, 0.13, 0.07, 20, 160)], fill=(235, 90, 100, 255))
    elif expr == "smug":
        eyes_dots(); brows(tilt=-0.04)
        _line(d, [(mx - 0.13, my), (mx + 0.05, my + 0.01), (mx + 0.15, my - 0.06)], lw)
    elif expr == "confused":
        eyes_dots(); _line(d, [(L[0] - 0.1, L[1] - 0.2), (L[0] + 0.1, L[1] - 0.24)], bw); _line(d, [(R[0] - 0.1, R[1] - 0.3), (R[0] + 0.1, R[1] - 0.22)], bw)
        _line(d, [(mx - 0.12, my + 0.02), (mx - 0.04, my - 0.02), (mx + 0.04, my + 0.02), (mx + 0.12, my - 0.01)], lw)
    elif expr == "shock":
        for (x, y) in (L, R): _ring(d, x, y - 0.02, 0.2, 24)
        brows(dy=-0.32, arch=0.05)
        cx, cy = P(mx, my + 0.02); rx, ry = 0.1 * S / 2, 0.15 * S / 2
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=INK)
    elif expr == "nervous":
        eyes_dots(0.115); brows(dy=-0.24, tilt=0.06)
        _line(d, [(mx - 0.16, my), (mx - 0.08, my - 0.04), (mx, my), (mx + 0.08, my - 0.04), (mx + 0.16, my)], lw)
    elif expr == "pained":                                 # squeezed eyes > <, gritted teeth
        _line(d, [(L[0] - 0.09, L[1] - 0.06), (L[0] + 0.07, L[1]), (L[0] - 0.09, L[1] + 0.06)], lw)
        _line(d, [(R[0] + 0.09, R[1] - 0.06), (R[0] - 0.07, R[1]), (R[0] + 0.09, R[1] + 0.06)], lw)
        brows(dy=-0.24, tilt=0.07)
        x0, y0 = P(mx - 0.17, my - 0.07); x1, y1 = P(mx + 0.17, my + 0.07)
        d.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=(255, 255, 255, 255), outline=INK, width=lw)
        for k in range(1, 4):
            xx = x0 + (x1 - x0) * k / 4; d.line([(xx, y0), (xx, y1)], fill=INK, width=12)
    return im

def write_all(out):
    os.makedirs(out, exist_ok=True)
    names = []
    for e in ["neutral", "smile", "grin", "smug", "confused", "shock", "nervous", "pained"]:
        for b in (0, 1):
            for lk in (-1, 0, 1):
                n = f"{e}_{b}_{lk + 1}.png"; face(e, b, lk).save(os.path.join(out, n)); names.append(n)
    return names

if __name__ == "__main__":
    import sys
    write_all(sys.argv[1] if len(sys.argv) > 1 else "faces")
    sheet = Image.new("RGBA", (S * 4 // 4 * 4, S * 2 // 4 * 1), (250, 245, 240, 255))
