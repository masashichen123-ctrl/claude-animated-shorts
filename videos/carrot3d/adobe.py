# Mud-brick village of old Central Asia, shared by scene_asia and scene_soup: walls, house blocks, mountains. Import after setting BLIGHT.
from ckit import *; from ckit import _em, _hull, _cyl, _solid
def mudpaint(base="#e8b478", dark="#d09a5e", lite="#f4c88e", straw="#c08848"):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=base); R = random.Random(8)
        for i in range(60):
            x, y, a, b = R.uniform(0, w), R.uniform(0, h), R.uniform(30, 110), R.uniform(12, 30); c = R.choice((dark, lite, lite))
            for ox in (-w, 0, w):
                for oy in (-h, 0, h): d.ellipse((x + ox - a, y + oy - b, x + ox + a, y + oy + b), fill=c)
        for i in range(70):
            x, y, l = R.uniform(30, w - 60), R.uniform(10, h - 10), R.uniform(16, 34); d.line((x, y, x + l, y + R.uniform(-8, 8)), fill=straw, width=5)
    return fn
def mudwall(n="mud", **k): return tn("cr_" + n, "#ffffff", tex=tex("cr_" + n, (1024, 1024), mudpaint(**k)))
MUD = mudwall(); MUD2 = mudwall("mud2", base="#dba068", dark="#c48a50", lite="#e8b680", straw="#a87440"); MUD3 = mudwall("mud3", base="#f2c896", dark="#e0b07a", lite="#fbdcb0", straw="#cc9a60")
BEAM = mk("adbeam", "#9a6038", shade=(.58, .48, .66)); DARKW = mk("adhole", "#5a3148", shade=(.7, .6, .8)); TURQD = mk("adturq", "#22a8b8", shade=(.54, .56, .76), gloss=.2)
def block(n, x, y, z, w, d, h, mat, par=None, bev=.09, ol=.018):
    """soft-edged block of mud brick, foot at z"""
    o = box(n, w, d, h + .12, (x, y, z + h / 2 - .06), mat, bev, c="noline"); T.uv_box(o, 1.6); o.parent = par; _hull(o, ol, taper=0); return o
def arched(n, w, h, d, mat, par=None, loc=(0, 0, 0), ol=.008):
    pts = [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(a), h - w * .55 + w * .55 * math.sin(a)) for a in [math.pi * i / 12 for i in range(13)]]; o = prism_(n, pts, d, mat); o.location = loc; o.parent = par; _hull(o, ol, taper=0) if ol else None; return o
def mudhouse(n, x, y, yaw, w, h, mat, d=2.2, z=0., door=0, win=1, up=None, ladder=False, col=None):
    """flat-roofed house, front to its -y; beams stick out under the roof"""
    e = _em(n); e.location = (x, y, z); e.rotation_euler = (0, 0, D2(yaw)); block(n + "b", 0, d / 2, 0, w, d, h, mat, e); block(n + "p", 0, d / 2, h - .10, w + .12, d + .12, .20, mat, e, .07, .014)
    for i in range(int(w / .38)): q = _cyl(f"{n}m{i}", .050, .34, (-w / 2 + .22 + (w - .44) * i / max(1, int(w / .38) - 1), -.10, h - .28), BEAM, X90); A(e, q, .008)
    dx = (-.24, .24, 0)[door] * w; arched(n + "d0", .74, 1.42, .10, MUD3, e, (dx, .0, -.02), .010); arched(n + "d1", .54, 1.28, .10, col or TURQD, e, (dx, -.03, -.03), .008); [ib(f"{n}d{i}", .035, .04, 1.0, (dx - .12 + .12 * i, -.075, .52), BEAM, .004, .004, e) for i in range(3)]
    for i in range(win): wx = -dx + (i - (win - 1) / 2) * .62; arched(f"{n}w{i}", .46, .60, .10, MUD3, e, (wx, .0, h * .50), .009); arched(f"{n}v{i}", .30, .46, .10, DARKW, e, (wx, -.03, h * .50 + .05), .006)
    if up: block(n + "u", up * w * .22, d * .62, h + .04, w * .52, d * .7, h * .62, mat, e); block(n + "up", up * w * .22, d * .62, h * 1.60, w * .52 + .10, d * .7 + .10, .16, mat, e, .06, .012); arched(n + "uw", .30, .46, .10, DARKW, e, (up * w * .22, d * .27 - .03, h * 1.22), .008)
    if ladder:
        a, b = V((dx * -1.4, -.62, 0)), V((dx * -1.4, -.10, h + .28))
        for s in (-1, 1): tubeobj(f"{n}l{s}", [a + V((s * .16, 0, 0)), b + V((s * .16, 0, 0))], .028, BEAM, .008, e)
        [tubeobj(f"{n}lr{i}", [a.lerp(b, (i + .7) / 7) + V((-.19, 0, 0)), a.lerp(b, (i + .7) / 7) + V((.19, 0, 0))], .020, BEAM, .006, e) for i in range(7)]
    return e
def mountains(d, S):
    """painted snow mountains in the lower part of the sky picture"""
    w, h = S
    for base, amp, col, sh, sn, sd, n in ((.585, .19, "#7fa8e0", "#6a90d0", "#f4faff", 3, 9), (.66, .13, "#5a86cc", "#4a74ba", "#e6f2ff", 8, 11)):
        R = random.Random(sd); X = [w * (i + R.uniform(-.25, .25)) / (n - 1) for i in range(-1, n + 1)]
        for i in range(n + 1):
            x = X[i]; p = amp * h * R.uniform(.55, 1.); y = h * base; hw = w / n * R.uniform(.95, 1.25); d.polygon([(x - hw, y), (x, y - p), (x + hw, y)], fill=col); d.polygon([(x, y - p), (x + hw, y), (x + hw * .25, y)], fill=sh)
            d.polygon([(x, y - p), (x - hw * .30, y - p * .70), (x - hw * .16, y - p * .74), (x - hw * .06, y - p * .62), (x + hw * .06, y - p * .73), (x + hw * .18, y - p * .64), (x + hw * .32, y - p * .68)], fill=sn)
        d.rectangle((0, h * base - 1, w, h), fill=col)
