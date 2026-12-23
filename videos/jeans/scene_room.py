# "Why do jeans have that tiny pocket?" - the teenager's bedroom. Part A = the opening (a coin is not what the pocket is for), part B = the ending (the watch comes home, the coin gets its revenge).
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl
from char3d import FACES
from PIL import Image, ImageDraw

# ================================================================ timing
A0, A1 = 0, 97                      # part A (on screen 0-93)
A_TAP1, A_TAP2 = 34, 44             # finger taps the pocket: "tiny", "pocket?"
A_COIN = 51                         # the coin comes out from behind the back
A_DROP = 70                         # let go over the pocket
A_POP = 76                          # "coins": it shoots back out
A_BONK = 87                         # lands on the head
B0, B1 = 1068, 1283                 # part B (on screen 1072-1283)
B_HIDE, B_SWAP, B_SHOW = 1094, 1098, 1101      # bandana over the watch, swap behind it, whipped away: "gone"
C2 = 1127                           # cut: the pocket again ("But")
B_PING = 1152                       # "stayed"
C3 = 1167                           # cut: the old box ("so")
B_TAKE = 1180                       # watch out of the box
B_EVICT = 1207                      # the coin is thrown out of the pocket ("use")
B_IN = 1217; B_FIT = 1230           # watch slides in, click ("the")
C4 = 1238                           # cut: the finished picture ("one")
B_PAT = 1249                        # pat, pat ("mattered")
B_BONK2 = 1256                      # coin lands on the head and stays there ("most")

# ================================================================ extra faces, same pen as the others (rm_ prefix = this file only)
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
def _adore(im, d, b, lk):
    sx = 0.10 * lk + 0.02
    for s in (-1, 1):
        x, y = s * 0.26 + sx, 0.0
        F.ell(d, x + s * 0.13, 0.24, 0.10, 0.055, fill=(255, 158, 160, 255))
        if b: F.eye_happy(d, x, y)
        else: F.ell(d, x, y, 0.145, 0.185); F.ell(d, x - 0.05, y - 0.07, 0.058, 0.066, fill=F.WHITE); F.ell(d, x + 0.05, y + 0.075, 0.032, 0.036, fill=F.WHITE)
        F.brow(d, x, -0.36, s, -0.05, 0.0, 0.05)
    F.open_mouth(im, 0.12 * lk + 0.03, 0.30, 0.17, 0.17)
def _puzzle(im, d, b, lk):
    """opening face: two big round eyes, one brow way up, little crooked mouth"""
    sx = 0.09 * lk + 0.02
    for s in (-1, 1):
        x, y = s * 0.255 + sx, -0.01; r = 0.20 if s < 0 else 0.165
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x, y, r, r * 1.05, fill=F.WHITE, outline=F.INK, width=0.045); F.ell(d, x + 0.07 * lk, y + 0.01, 0.075, 0.085); F.ell(d, x + 0.07 * lk - 0.025, y - 0.025, 0.026, 0.028, fill=F.WHITE)
        if s < 0: F.brow(d, x, -0.40, s, 0.02, -0.02, 0.07)
        else: F.brow(d, x, -0.27, s, 0.05, -0.02, 0.0)
    m = 0.11 * lk + 0.04; F.stroke(d, [(m - 0.14, 0.43), (m - 0.04, 0.37), (m + 0.05, 0.41), (m + 0.14, 0.34)], F.MW, taper=0.4)
def _dead(im, d, b, lk):
    for s in (-1, 1):
        x, y = s * 0.26 + 0.02, 0.01
        if b: F.eye_closed(d, x, y); continue
        F.eye_lidded(im, x, y, s, 1.6 * lk, heavy=0.42); F.brow(d, x, -0.30, s, 0.0, 0.0, 0.0)
    F.stroke(d, [(-0.12, 0.40), (0.18, 0.40)], F.MW, taper=0.25)
for n_, g_ in (("rm_adore", _adore), ("rm_puzzle", _puzzle), ("rm_dead", _dead)): _face(n_, g_)

# ================================================================ textures and materials
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
def _wall(im, d, k):
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#ff8f6b")
    for i in range(2): d.rectangle((i * S / 2, 0, i * S / 2 + S / 4, S), fill="#ff9d78")
    for i in range(4):
        for j in range(4):
            x, y, r = (i + .5) * S / 4, (j + .25 + .5 * (i % 2)) * S / 4, S * .022; d.polygon([(x, y - r * 1.5), (x + r, y), (x, y + r * 1.5), (x - r, y)], fill="#ffc48a")
def _rug(im, d, k):
    S = im.size[0]; c = S / 2
    for i, col in enumerate(("#6a3fb0", "#ffd23f", "#ff5f8f", "#fff1d6", "#23b5a8", "#ffd23f", "#6a3fb0", "#ff5f8f")): r = c * (1 - i * .122); d.ellipse((c - r, c - r, c + r, c + r), fill=col, outline="#3a2440", width=2 * k)
def _quilt(im, d, k):
    S = im.size[0]; cs = ("#23b5a8", "#ffd23f", "#6a5fd8", "#ff6f91", "#fff1d6")
    for j in range(5):
        for i in range(5):
            x, y, u = i * S / 5, j * S / 5, S / 5; d.rectangle((x, y, x + u, y + u), fill=cs[(i + 2 * j) % 5], outline="#4a3458", width=2 * k); r = u * .22; d.ellipse((x + u / 2 - r, y + u / 2 - r, x + u / 2 + r, y + u / 2 + r), fill=cs[(i + 2 * j + 2) % 5])
def _band(im, d, k):
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#e8323f"); d.rectangle((S * .05, S * .05, S * .95, S * .95), outline="#fff3e0", width=8 * k)
    for j in range(6):
        for i in range(6):
            x, y, r = S * (.16 + .136 * i), S * (.16 + .136 * j), S * (.030 if (i + j) % 2 else .018); d.ellipse((x - r, y - r, x + r, y + r), fill="#fff3e0")
def _rocket(im, d, k):
    A, H_ = im.size; d.rectangle((0, 0, A, H_), fill="#2b2f8f"); r = random.Random(3)
    for i in range(70): x, y, q = r.uniform(0, A), r.uniform(0, H_), r.uniform(1, 4) * k; d.ellipse((x - q, y - q, x + q, y + q), fill="#fff3c0")
    d.ellipse((A * .58, H_ * .06, A * .92, H_ * .06 + A * .34), fill="#ffd23f", outline="#1a1838", width=5 * k); d.ellipse((-A * .3, H_ * .82, A * 1.3, H_ * 1.5), fill="#ff6f91", outline="#1a1838", width=5 * k)
    c = A * .45; d.polygon([(c - A * .10, H_ * .62), (c, H_ * .82), (c + A * .10, H_ * .62)], fill="#ff9a2f", outline="#1a1838"); d.polygon([(c - A * .24, H_ * .66), (c - A * .10, H_ * .44), (c + A * .10, H_ * .44), (c + A * .24, H_ * .66)], fill="#ff4a4a", outline="#1a1838", width=5 * k)
    d.ellipse((c - A * .14, H_ * .14, c + A * .14, H_ * .68), fill="#f6f3ff", outline="#1a1838", width=6 * k); d.ellipse((c - A * .07, H_ * .30, c + A * .07, H_ * .30 + A * .14), fill="#3fc3ff", outline="#1a1838", width=5 * k)
def _wave(im, d, k):
    A, H_ = im.size; d.rectangle((0, 0, A, H_), fill="#ffe08a"); d.ellipse((A * .22, H_ * .14, A * .78, H_ * .14 + A * .56), fill="#ff6a3d")
    for i, c in enumerate(("#1f8fd0", "#23b5c8", "#7fe0d8")): d.polygon([(0, H_)] + [(A * t / 40, H_ * (.52 + .15 * i) + H_ * .045 * math.sin(t * .47 + i * 1.7)) for t in range(41)] + [(A, H_)], fill=c, outline="#1a3858")
def _planet(im, d, k):
    A, H_ = im.size; d.rectangle((0, 0, A, H_), fill="#1f9d8f"); c, e, r = A / 2, H_ * .46, A * .27
    d.ellipse((c - r * 1.7, e - r * .42, c + r * 1.7, e + r * .42), outline="#fff1d6", width=10 * k); d.pieslice((c - r, e - r, c + r, e + r), 0, 360, fill="#ffb93a", outline="#23303a", width=5 * k); d.arc((c - r * 1.7, e - r * .42, c + r * 1.7, e + r * .42), 5, 175, fill="#fff1d6", width=12 * k)
    for x, y in ((.18, .14), (.80, .20), (.20, .80), (.78, .78)): d.ellipse((A * x - 9 * k, H_ * y - 9 * k, A * x + 9 * k, H_ * y + 9 * k), fill="#fff1d6")
def _view(im, d, k):
    A, H_ = im.size
    for y in range(H_): t = y / H_; d.line((0, y, A, y), fill=tuple(int(lerp(a, b, t)) for a, b in zip((70, 165, 255), (200, 240, 255))))
    for x, y, r in ((.25, .22, .09), (.35, .19, .12), (.47, .23, .08), (.78, .36, .07), (.86, .34, .09)): d.ellipse((A * (x - r), H_ * y - A * r * .8, A * (x + r), H_ * y + A * r * .8), fill="#ffffff")
    d.ellipse((-A * .4, H_ * .66, A * .8, H_ * 1.5), fill="#6cc24a"); d.ellipse((A * .3, H_ * .72, A * 1.5, H_ * 1.5), fill="#4fae48")
    for x, y, r in ((.72, .60, .15), (.62, .66, .11), (.82, .67, .12)): d.ellipse((A * (x - r), H_ * y - A * r, A * (x + r), H_ * y + A * r), fill="#2f9a4a")
def _screen(im, d, k):
    A, H_ = im.size
    for y in range(H_): t = y / H_; d.line((0, y, A, y), fill=tuple(int(lerp(a, b, t)) for a, b in zip((130, 90, 255), (60, 215, 255))))
    c, e, r = A / 2, H_ * .34, A * .36; d.ellipse((c - r, e - r, c + r, e + r), fill="#ffffff", outline="#2a2450", width=9 * k)
    for i in range(12): a = math.tau * i / 12; q = .72 if i % 3 else .62; d.line((c + r * q * math.sin(a), e - r * q * math.cos(a), c + r * .84 * math.sin(a), e - r * .84 * math.cos(a)), fill="#2a2450", width=(6 if i % 3 else 11) * k)
    d.line((c, e, c - r * .36, e - r * .26), fill="#2a2450", width=15 * k); d.line((c, e, c + r * .44, e - r * .40), fill="#2a2450", width=10 * k)
    for j in range(2):
        for i in range(3): x, y, u = A * (.22 + .28 * i), H_ * (.70 + .15 * j), A * .10; d.rounded_rectangle((x - u, y - u, x + u, y + u), u * .4, fill=("#ff5f7f", "#ffd23f", "#4fd68a", "#ff9a3f", "#ffffff", "#7f6fff")[i + 3 * j], outline="#2a2450", width=4 * k)
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
WALL = tx("rm_wall", (512, 512), _wall); RUG = tx("rm_rug", (512, 512), _rug); QUILT = tx("rm_quilt", (512, 512), _quilt); BAND = tx("rm_band", (512, 512), _band, ao=False)
FLOOR = T.toon("rm_floor", "#ffffff", tex=P.planks("rm_floor", "#e8a55a", "#9a5a30", 5, vertical=False, size=1024, joints=True)); PINE = T.toon("rm_pine", "#ffffff", tex=P.planks("rm_pine", "#d9914a", "#7a4526", 3, vertical=False, size=512, nails=False))
CREAM = tc("#fff0d8"); TEAL = tc("#1fb0a4"); YEL = tc("#ffc12e"); REDM = tc("#ec4350"); PURP = tc("#7a4fd0"); MET = T.toon("rm_met", "#c3cede", gloss=0.6); DARKM = tc("#3b3350"); GREEN = tc("#4fb35a")

# ================================================================ set (the teen faces -y, the camera looks toward +y)
XL, XR, YB, HC = -1.95, 1.95, 1.55, 3.95
def picture(name, w, h, loc, mat, yaw=0.0, fr=None):
    r = _em(name); b = T.box(name + "_p", (w, .02, h), (0, 0, 0), mat); uvplane(b); b.parent = r
    if fr:
        for q, (sz, l) in enumerate((((w + .07, .04, .04), (0, 0, h / 2 + .015)), ((w + .07, .04, .04), (0, 0, -h / 2 - .015)), ((.04, .04, h), (-w / 2 - .015, 0, 0)), ((.04, .04, h), (w / 2 + .015, 0, 0)))): T.box(f"{name}_f{q}", sz, l, fr).parent = r
    r.location = loc; r.rotation_euler = (0, 0, yaw); return r
def room():
    f = T.box("floor", (XR - XL + .4, 7.6, .1), (0, YB - 3.8, -.05), FLOOR); T.uv_box(f, 1.5); f.visible_shadow = False
    w = T.box("bwall", (XR - XL + .3, .15, HC), (0, YB + .075, HC / 2), WALL); T.uv_box(w, 1.25)
    T.box("bskirt", (XR - XL, .05, .16), (0, YB - .025, .08), CREAM); T.box("bcrown", (XR - XL, .09, .10), (0, YB - .045, HC - .05), CREAM)
    for s, x in ((1, XR), (-1, XL)):
        o = T.box(f"swall{s}", (.15, 6.6, HC), (x + s * .075, YB - 3.3, HC / 2), WALL); T.uv_box(o, 1.25); o.visible_shadow = False
        T.box(f"sskirt{s}", (.05, 6.6, .16), (x - s * .025, YB - 3.3, .08), CREAM).visible_shadow = False; T.box(f"scrown{s}", (.09, 6.6, .10), (x - s * .045, YB - 3.3, HC - .05), CREAM).visible_shadow = False
    T.box("ceil", (XR - XL + .3, 6.6, .1), (0, YB - 3.3, HC + .05), tc("#fff3e0")).visible_shadow = False
    r = T.cyl("rug", 1.02, .024, (-.10, -.55, .012), RUG, seg=72); uvplane(r)
def books(name, x0, x1, y, z, seed, d=.17, hmax=.27):
    rr = random.Random(seed); cs = (REDM, YEL, TEAL, PURP, CREAM, GREEN, tc("#ff8fb4"), tc("#3f7fe0")); x = x0; i = 0
    while x < x1 - .02:
        w = rr.uniform(.028, .055); h = hmax * rr.uniform(.70, 1.0); 
        if x + w > x1: break
        T.box(f"{name}{i}", (w - .003, d, h), (x + w / 2, y, z + h / 2), cs[rr.randrange(8)])
        if w > .04: T.box(f"{name}b{i}", (w - .001, d * .5, .018), (x + w / 2, y - d * .26, z + h * .78), YEL if rr.random() < .5 else CREAM, c="noline")
        x += w; i += 1
def cactus(name, x, y, z, k=1.0):
    T.cyl(name + "p", .055 * k, .09 * k, (x, y, z + .045 * k), tc("#f07a3c"), seg=20, r2=.07 * k); T.ell(name + "b", (.055 * k, .055 * k, .12 * k), (x, y, z + .19 * k), GREEN, seg=18, rings=12)
    for s in (-1, 1): T.ell(f"{name}a{s}", (.025 * k, .025 * k, .055 * k), (x + s * .075 * k, y, z + (.20 + .03 * s) * k), GREEN, seg=12, rings=8)
    T.ell(name + "f", (.022 * k,) * 3, (x, y - .01, z + .315 * k), tc("#ff5f9f"), seg=10, rings=6)
def robot(x, y, z, k=1.0):
    T.box("rbb", (.15 * k, .10 * k, .15 * k), (x, y, z + .125 * k), REDM); T.box("rbh", (.13 * k, .10 * k, .10 * k), (x, y, z + .265 * k), MET); rod("rba", (x, y, z + .31 * k), (x, y, z + .37 * k), .006 * k, DARKM); T.ell("rbt", (.016 * k,) * 3, (x, y, z + .38 * k), YEL, seg=10, rings=6)
    for s in (-1, 1): T.cyl(f"rbe{s}", .020 * k, .01, (x + s * .03 * k, y - .052 * k, z + .275 * k), YEL, seg=14, rot=(D2(90), 0, 0)); T.box(f"rbl{s}", (.045 * k, .08 * k, .05 * k), (x + s * .04 * k, y, z + .025 * k), DARKM); T.box(f"rbm{s}", (.035 * k, .05 * k, .12 * k), (x + s * .095 * k, y, z + .13 * k), MET)
    T.box("rbp", (.08 * k, .01, .05 * k), (x, y - .053 * k, z + .13 * k), TEAL)
def globe(x, y, z, k=1.0):
    T.cyl("glb", .07 * k, .02 * k, (x, y, z + .01 * k), PINE, seg=20); rod("glp", (x, y, z), (x, y, z + .07 * k), .01 * k, YEL); T.ell("gls", (.10 * k,) * 3, (x, y, z + .17 * k), tc("#3aa5f0"), seg=28, rings=16); torus("glr", .115 * k, .007 * k, (x, y, z + .17 * k), (D2(90), .4, 0), YEL)
    for i, (a, b, q) in enumerate(((-.5, .3, .05), (.3, -.1, .045), (.1, .5, .035))): T.ell(f"glc{i}", (q * k, .02 * k, q * .8 * k), (x + .095 * k * math.sin(a), y - .088 * k * math.cos(a), z + .17 * k + .085 * k * b), GREEN, seg=14, rings=8)
def furnish():
    # bookcase behind the teen
    x0, x1, y0, H_ = -1.22, -.42, YB - .30, 2.02; b = MB(); xm = (x0 + x1) / 2
    for x in (x0, x1): b.box((.045, .28, H_), (x, YB - .15, H_ / 2))
    for z in (.10, .50, .90, 1.30, 1.68, H_): b.box((x1 - x0 + .045, .28, .035), (xm, YB - .15, z))
    b.obj("bcase", CREAM, W, .8); T.box("bcback", (x1 - x0, .02, H_ - .05), (xm, YB - .012, H_ / 2), TEAL)
    books("bk0", x0 + .03, x1 - .30, YB - .18, 1.318, 1); books("bk1", x0 + .30, x1 - .03, YB - .18, .918, 2); books("bk2", x0 + .03, x1 - .25, YB - .18, .518, 3); books("bk3", x0 + .05, x1 - .03, YB - .18, .118, 4, hmax=.30); books("bk4", x0 + .20, x1 - .22, YB - .18, 1.70, 8, hmax=.24)
    cactus("cc0", x1 - .14, YB - .17, 1.318, .95); T.ell("ball0", (.10,) * 3, (x0 + .16, YB - .18, 1.018), tc("#ff7a2f"), seg=24, rings=14); T.box("rad", (.20, .12, .15), (x1 - .15, YB - .18, .595), PURP); T.cyl("rads", .045, .012, (x1 - .18, YB - .245, .595), YEL, seg=18, rot=(D2(90), 0, 0))
    globe(x0 + .18, YB - .16, H_ + .018, 1.25); T.cyl("trb", .05, .05, (x1 - .16, YB - .16, H_ + .043), PINE, seg=16); T.cyl("trs", .012, .08, (x1 - .16, YB - .16, H_ + .10), YEL, seg=10); T.cyl("trc", .035, .13, (x1 - .16, YB - .16, H_ + .20), YEL, seg=20, r2=.075)
    # long shelf above the rail, its toys, posters
    sz = 2.62; T.box("lsh", (1.55, .24, .04), (.98, YB - .12, sz), PINE)
    for i, x in enumerate((.40, 1.55)): T.box(f"lshb{i}", (.04, .20, .14), (x, YB - .10, sz - .09), CREAM)
    robot(.42, YB - .13, sz + .02, 1.05); books("bk5", .60, .92, YB - .12, sz + .02, 6, hmax=.30); cactus("cc1", 1.06, YB - .13, sz + .02, 1.15); T.box("cam", (.17, .09, .12), (1.30, YB - .13, sz + .08), DARKM); T.cyl("caml", .045, .06, (1.30, YB - .20, sz + .08), MET, seg=20, rot=(D2(90), 0, 0)); T.ell("ball1", (.09,) * 3, (1.55, YB - .13, sz + .11), REDM, seg=20, rings=12)
    picture("po0", .60, .80, (-.02, YB - .02, 2.44), tx("rm_rocket", (420, 560), _rocket), fr=CREAM); picture("po1", .52, .70, (1.26, YB - .02, 1.98), tx("rm_wave", (420, 560), _wave), fr=YEL); picture("po2", .42, .56, (-1.62, YB - .02, 2.40), tx("rm_planet", (420, 560), _planet), fr=CREAM)
    # desk on the right: laptop shape, lamp, mug, chair-ball; beanbag in front
    T.box("dk", (1.15, .55, .05), (1.33, YB - .29, .78), PINE)
    for i, (x, y) in enumerate(((.80, YB - .06), (1.86, YB - .06), (.80, YB - .52), (1.86, YB - .52))): T.box(f"dkl{i}", (.05, .05, .76), (x, y, .38), CREAM)
    T.box("lpb", (.38, .25, .02), (1.18, YB - .30, .815), MET); T.box("lps", (.38, .02, .26), (1.18, YB - .17, .945), DARKM, rot=(-.18, 0, 0)); o = T.box("lpq", (.34, .005, .22), (1.18, YB - .185, .945), T.flat("rm_lp", "#7fe0ff", 1.0), rot=(-.18, 0, 0))
    T.cyl("dlb", .07, .02, (1.62, YB - .25, .815), REDM, seg=20); rod("dl1", (1.62, YB - .25, .82), (1.70, YB - .25, 1.10), .010, REDM); rod("dl2", (1.70, YB - .25, 1.10), (1.52, YB - .27, 1.26), .010, REDM); T.cyl("dls", .085, .11, (1.48, YB - .28, 1.24), REDM, seg=20, r2=.03, rot=(0, .5, 0)); T.cyl("mug", .035, .08, (.90, YB - .32, .845), YEL, seg=18)
    b = T.bm_sphere(1, 32, 18)
    for v in b.verts: q = 1 - .35 * max(0, v.co.z) ** 1.5; v.co = V((v.co.x * .40 * q, v.co.y * .38 * q, v.co.z * (.30 if v.co.z > 0 else .20) + (.05 * max(0, v.co.y) if v.co.z > 0 else 0)))
    o = T.mesh_obj("bean", b, TEAL, W); o.location = (1.60, -.10, .20)
    # guitar on its stand, right of the jeans
    gx, gy = 1.02, .62; b = bmesh.new(); N_ = 48; ring = []
    for i in range(N_): a = math.tau * i / N_; r = .155 * (1 + .16 * math.cos(2 * a) - .10 * math.cos(a)); ring.append((r * math.sin(a), -r * 1.15 * math.cos(a)))
    fr = [b.verts.new((x, -.035, z)) for x, z in ring]; bk = [b.verts.new((x, .035, z)) for x, z in ring]; b.faces.new(fr); b.faces.new(bk[::-1])
    for i in range(N_): j = (i + 1) % N_; b.faces.new((fr[i], bk[i], bk[j], fr[j]))
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); g = _em("gtr"); o = T.mesh_obj("gt_b", b, tc("#ff7a2f"), W, smooth=False); o.parent = g
    for o in (T.cyl("gt_h", .05, .01, (0, -.036, .03), DARKM, seg=20, rot=(D2(90), 0, 0)), T.box("gt_n", (.045, .03, .52), (0, -.045, .36), PINE), T.box("gt_t", (.075, .03, .13), (0, -.045, .68), DARKM), T.box("gt_br", (.09, .02, .02), (0, -.042, -.08), DARKM)): o.parent = g
    g.location = (gx, gy, .36); g.rotation_euler = (-.14, .10, -.25); rod("gs1", (gx - .13, gy - .05, .01), (gx, gy + .12, .45), .012, DARKM); rod("gs2", (gx + .13, gy - .05, .01), (gx, gy + .12, .45), .012, DARKM); T.box("gs3", (.28, .10, .02), (gx, gy - .03, .13), DARKM)
    # bed along the left wall, window above it
    T.box("bdf", (.92, 1.95, .24), (XL + .47, .52, .20), PINE); T.box("bdm", (.88, 1.88, .20), (XL + .47, .52, .42), CREAM); q = T.box("bdq", (.94, 1.28, .10), (XL + .47, .21, .50), QUILT); T.uv_box(q, .95); q = T.box("bdq2", (.02, 1.28, .26), (XL + .95, .21, .40), QUILT); T.uv_box(q, .95)
    T.box("bdh", (.96, .07, .95), (XL + .48, YB - .06, .48), PINE); T.box("bdt", (.96, .07, .62), (XL + .48, -.47, .31), PINE)
    for i, (y, m, a) in enumerate(((1.22, YEL, .5), (1.00, REDM, .62))): o = T.ell(f"pil{i}", (.30 - .06 * i, .10, .19), (XL + .47 + .05 * i, y, .66), m, seg=24, rings=14); o.rotation_euler = (-a, 0, 0)
    wy, wz = .30, 1.72; g = T.box("wng", (.02, 1.02, 1.12), (XL + .01, wy, wz), emit_tex("rm_view", tex("rm_view", (512, 560), _view), 1.0)); uvplane(g); b = MB()
    for s in (-1, 1): b.box((.07, .07, 1.26), (XL + .035, wy + s * .54, wz)); b.box((.07, 1.15, .07), (XL + .035, wy, wz + s * .595))
    b.box((.05, .04, 1.12), (XL + .03, wy, wz)); b.box((.05, 1.02, .04), (XL + .03, wy, wz + .10)); b.box((.16, 1.24, .05), (XL + .08, wy, wz - .64)); b.obj("wnf", CREAM, W, .8)
    rod("cr", (XL + .10, wy - .85, wz + .72), (XL + .10, wy + .85, wz + .72), .016, YEL)
    for s in (-1, 1):
        b = bmesh.new(); R = [[b.verts.new((XL + .10 + .030 * math.sin(i * 1.45), wy + s * (.80 - .38 * i / 18 * (1 - .25 * math.sin(math.pi * j / 8))), wz + .72 - 1.45 * j / 8)) for i in range(19)] for j in range(9)]
        for p, q in zip(R, R[1:]):
            for i in range(18): b.faces.new((p[i], p[i + 1], q[i + 1], q[i]))
        T.mesh_obj(f"cur{s}", b, tc("#2cc9b6"), W)
    cactus("cc2", XL + .10, wy - .22, wz - .615, .9)
    # fairy lights along the walls
    pts = [V((XL + .06, -.9 + 2.4 * t / 12, 3.30 - .22 * math.sin(math.pi * (t % 6) / 6))) for t in range(13)] + [V((XL + .1 + 3.7 * t / 24, YB - .05, 3.30 - .24 * math.sin(math.pi * (t % 8) / 8))) for t in range(25)]
    for i, (a, b_) in enumerate(zip(pts, pts[1:])):
        rod(f"fl{i}", a, b_, .006, DARKM, c="noline"); T.ell(f"flb{i}", (.034, .034, .044), (a.x, a.y, a.z - .045), T.flat(f"rm_fl{i % 5}", ("#ffe45a", "#ff5f7f", "#5fe0ff", "#7fe86a", "#ff9a3f")[i % 5], 1.25), seg=12, rings=8)
    # on the floor: ball, sneakers, sock, skateboard, magazines
    o = T.ell("bball", (.15,) * 3, (-.62, .12, .15), tc("#ff7a2f"), seg=28, rings=18)
    for i, (x, y, a) in enumerate(((.55, -.95, .5), (.80, -.86, .9))):
        r = _em(f"shoe{i}"); 
        for o in (T.box(f"shs{i}", (.10, .25, .03), (0, 0, .015), CREAM), T.ell(f"sht{i}", (.052, .085, .045), (0, -.055, .045), REDM, seg=18, rings=10), T.ell(f"shh{i}", (.052, .07, .075), (0, .055, .06), REDM, seg=18, rings=10), T.box(f"shl{i}", (.05, .05, .006), (0, -.03, .092), CREAM, rot=(.35, 0, 0))): o.parent = r
        r.location = (x, y, .024 if i == 0 else .001); r.rotation_euler = (0, 0, a)
    s = _em("skate"); o = T.ell("skb", (.36, .10, .016), (0, 0, .085), PURP, seg=32, rings=10); o.parent = s
    for i, x in enumerate((-.22, .22)):
        for q in (-1, 1): o = T.cyl(f"skw{i}{q}", .032, .035, (x, q * .075, .034), YEL, seg=16, rot=(D2(90), 0, 0)); o.parent = s
        o = T.box(f"skt{i}", (.04, .13, .03), (x, 0, .055), MET); o.parent = s
    s.location = (1.50, -.95, 0); s.rotation_euler = (0, 0, .5)
    for i, (m, a) in enumerate(((TEAL, .3), (YEL, -.2), (REDM, .1))): T.box(f"mag{i}", (.26, .34, .02), (-1.62 + .02 * i, -.95 + .01 * i, .012 + .021 * i), m, rot=(0, 0, a))

# ---------------------------------------------------------------- the rail and the giant jeans
S_ = 3.0; YAWJ = D2(14); PH = .93; PKX, PKZ = .10, 1.72; BARZ = PKZ + (.086 + .062) * S_ + .16
JN, JP = jeans("jn", S_, tiny=False); _m = bpy.data.objects["jn_body"].data; _b = bmesh.new(); _b.from_mesh(_m); JBV = BVHTree.FromBMesh(_b); _b.free()
def jfront(x, z): return JBV.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0].y
for k_ in ("jn_pk", "jn_ps", "jn_fly"):          # the seams of the big pair again, finely divided: at this size their straight pieces dive into the cloth
    for o in [o for o in bpy.data.objects if o.name.startswith(k_)]: bpy.data.objects.remove(o)
def seam(name, pts, off, r, mat, n=8):
    q = [(lerp(a[0], b[0], i / n), lerp(a[1], b[1], i / n)) for a, b in zip(pts, pts[1:]) for i in range(n)] + [pts[-1]]
    for o in line(name, q, jfront, off, r, mat): o.parent = JN
_mo = [(.098, -.030), (.104, -.062), (.128, -.090), (.164, -.106), (.205, -.110), (.226, -.110)]; _ik = T.flat("limb_ink", INK)
for sx in (-1, 1):
    seam(f"sm_pk{sx}", [(sx * x, z) for x, z in _mo], .001, .0032, _ik)
    for g in (.010, .018): seam(f"sm_ps{sx}{g}", [(sx * (x - g * .8), z - g) for x, z in _mo[:-1]], .002, .0015, STITCH)
seam("sm_fly", [(0, -.03), (0, -.255)], .001, .0024, _ik); seam("sm_flys", [(.036, -.03), (.036, -.15), (.026, -.19), (.004, -.215)], .002, .0018, STITCH)
JX = PKX + .164 * S_ * math.cos(YAWJ) + jfront(-.164, -.085) * S_ * math.sin(YAWJ); JLOC = V((JX, .0, PKZ + .086 * S_)); JM = Matrix()
def pose_jeans(rx=0.0, rz=0.0, ry=0.0):
    global JM
    JN.location = JLOC; JN.rotation_euler = (rx, ry, YAWJ + rz); JM = Matrix.LocRotScale(JLOC, Euler((rx, ry, YAWJ + rz)), V((S_, S_, S_)))
class Pocket:
    """the tiny pocket of the giant jeans as a real little bag: its front can bulge, so a coin or a watch fits inside. u 0..1 = left to right, v 0..1 = mouth to bottom"""
    def __init__(s):
        gx = (jfront(-.150, -.085) - jfront(-.178, -.085)) / .028; gz = (jfront(-.164, -.070) - jfront(-.164, -.10)) / .03; s.n = V((gx, -1, gz)).normalized(); s.r = V((1, gx, 0)).normalized(); s.t = s.r.cross(s.n) * -1
        if s.t.z < 0: s.t = -s.t
        s.o = []; s.B = None; NU, NV = 20, 18
        INKM = T.flat("limb_ink", INK); g = [(i / NU, j / NV) for j in range(NV + 1) for i in range(NU + 1)]
        def sheet(nm, mat, grow, off, stat=False):
            bm = bmesh.new(); vs = [bm.verts.new((u + (u * 2 - 1) * grow, v * (1 + 2 * grow) - grow, 0)) for u, v in g]
            for j in range(NV):
                for i in range(NU): a = j * (NU + 1) + i; bm.faces.new((vs[a], vs[a + NU + 1], vs[a + NU + 2], vs[a + 1]))
            o = T.mesh_obj(nm, bm, mat, "noline"); o.parent = JN; s.o.append((o, [v.co.copy() for v in o.data.vertices], off, stat)); return o
        sheet("tp_in", INKM, .055, .0030, True); sheet("tp_ink", INKM, .055, .0050); sheet("tp_f", soft("rm_tiny", "#6f9cf6", shade=(.62, .66, .86), lo=0.0, hi=1.1), 0, .0066)
        for k in (.085, .165):                                                      # two rows of orange stitches
            pth = [(k, k * .9 + .02), (k, 1 - k), (1 - k, 1 - k), (1 - k, k * .9 + .02), (k, k * .9 + .02)]; bm = bmesh.new(); w = .020
            for (a, b), (c, d) in zip(pth, pth[1:]):
                L_ = 26; hv = abs(c - a) < 1e-6; prev = None
                for q in range(L_ + 1):
                    u, v = lerp(a, c, q / L_), lerp(b, d, q / L_); e = [bm.verts.new((u - w * hv, v - w * (not hv), 0)), bm.verts.new((u + w * hv, v + w * (not hv), 0))]
                    if prev: bm.faces.new((prev[0], prev[1], e[1], e[0]))
                    prev = e
            o = T.mesh_obj(f"tp_st{k}", bm, T.flat("rm_stitch", "#ffb400", 1.0), "noline"); o.parent = JN; s.o.append((o, [v.co.copy() for v in o.data.vertices], .0082, False))
        for q, u in enumerate((.045, .955)):
            r = _cyl(f"tp_rv{q}", .0125, .012, s.loc(u, .05, .011), COPPER, None, "noline"); r.rotation_euler = s.n.to_track_quat("Z", "Y").to_euler(); r.parent = JN; _hull(r, .003, taper=0.0)
        s.set(0.0)
    def xz(s, u, v): z = lerp(-.038, -.140, v); return lerp(lerp(-.2145, -.2025, v), lerp(-.1135, -.1220, v), u), z
    def loc(s, u, v, off): x, z = s.xz(u, v); return V((x, jfront(x, z), z)) + s.n * off
    def set(s, B):
        if s.B is not None and abs(B - s.B) < 1e-5: return
        for o, co, off, stat in s.o:
            if stat and s.B is not None: continue
            for v, c in zip(o.data.vertices, co):
                u_, v_ = max(0, min(1, c.x)), max(0, min(1, c.y)); k = 0 if stat else B * max(0, math.sin(math.pi * u_)) ** .30 * (1 - v_ ** 5); v.co = s.loc(c.x, c.y, off + k)
            o.data.update()
        s.B = B
    def w(s, u, v, off=0.0): """world point, off = metres out of the cloth"""; return JM @ s.loc(u, v, off / S_)
    def axes(s): R = JM.to_3x3().normalized(); return R @ s.r, R @ s.n, R @ s.t
PK = Pocket(); pose_jeans()
def rail():
    for i, x in enumerate((-.98, 1.50)):
        rod(f"rlp{i}", (x, .06, .05), (x, .06, BARZ), .020, MET); T.box(f"rlf{i}", (.05, .62, .04), (x, .06, .06), MET); T.ell(f"rlk{i}", (.034,) * 3, (x, .06, BARZ), REDM, seg=16, rings=10)
        for q in (-1, 1): T.cyl(f"rlw{i}{q}", .035, .03, (x, .06 + q * .27, .035), DARKM, seg=16, rot=(0, D2(90), 0))
    rod("rlb", (-.98, .06, BARZ), (1.50, .06, BARZ), .018, MET); h = V((JLOC.x, .0, 0))
    rod("hgb", JM @ V((-.17, -.0, .062)), JM @ V((.17, .0, .062)), .012, PINE); q = [V((h.x, 0, BARZ - .16)), V((h.x, 0, BARZ - .04)), V((h.x + .01, .015, BARZ + .01)), V((h.x + .01, .05, BARZ + .035)), V((h.x + .01, .09, BARZ + .02)), V((h.x + .01, .10, BARZ - .02))]
    for i, (a, b) in enumerate(zip(q, q[1:])): rod(f"hgh{i}", a, b, .008, MET)
    for i, x in enumerate((-.085, .085)):
        p = JM @ V((x, jfront(x, -.012) - .012, .030)); o = T.box(f"hgc{i}", (.075, .05, .11), p, REDM, rot=(0, 0, YAWJ)); 
    # a few more clothes at the far ends of the rail
    for i, (x, m) in enumerate(((-.84, PURP), (-.72, GREEN), (1.40, YEL))):
        b = bmesh.new(); w_ = [(.02, .00), (.20, .06), (.23, .14), (.20, .30), (.19, .62)]; R = []
        for k, (hw, dz) in enumerate(w_): R.append([b.verts.new((.030 * math.sin(a * 2 + k) * .3 + .035 * math.cos(math.tau * a / 16), hw * math.sin(math.tau * a / 16), -dz)) for a in range(16)])
        for p, q_ in zip(R, R[1:]):
            for a in range(16): b.faces.new((p[a], p[(a + 1) % 16], q_[(a + 1) % 16], q_[a]))
        bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); o = T.mesh_obj(f"cl{i}", b, m, W); o.location = (x, .06, BARZ - .10); o.rotation_euler = (0, 0, .25 * (i - 1)); rod(f"clh{i}", (x, .06, BARZ - .10), (x, .06, BARZ + .02), .006, MET)
LX, LY = -.375, -.45                # ladder top
def ladder():
    z = PH; T.box("ldt", (.36, .26, .035), (LX, LY, z - .0175), REDM); n = 4
    for s in (-1, 1):
        a, b = V((LX + s * .165, LY - .10, z - .03)), V((LX + s * .185, LY - .34, .0)); o = T.box(f"ldr{s}", (.030, .055, (a - b).length), (a + b) / 2, YEL); o.rotation_euler = (a - b).to_track_quat("Z", "Y").to_euler()
        rod(f"ldk{s}", V((LX + s * .150, LY + .10, z - .03)), V((LX + s * .150, LY + .26, .012)), .013, YEL)
    for i in range(1, n): t = i / n; T.box(f"lds{i}", (.33 + .03 * (1 - t), .11, .025), (LX, LY - .10 - .24 * (1 - t) + .02, (z - .03) * t), REDM)
    rod("ldx", (LX - .15, LY + .20, .35), (LX + .15, LY + .20, .35), .010, YEL)
sun.rotation_euler = V((0.46, 0.80, -0.95)).to_track_quat("-Z", "Y").to_euler()
room(); furnish(); rail(); ladder(); finish_uv()
def cat():
    r = _em("cat"); m = soft("rm_cat", "#8a86a8", shade=(.60, .55, .70), lo=0, hi=1.2)
    def p_(o, ol): o.parent = r; ol and _hull(o, ol, taper=.2)
    for n, s, l in (("b", (.20, .15, .115), (0, 0, .10)), ("h", (.092, .082, .078), (-.17, -.06, .10))): p_(T.ell("cat_" + n, s, l, m, c="noline", seg=24, rings=14), .008)
    for s in (-1, 1): p_(T.cyl(f"cate{s}", .032, .06, (-.17 + .05 * s, -.055, .18), m, c="noline", seg=10, r2=.003), .006); q = torus(f"caty{s}", .017, .0035, (-.17 + .034 * s, -.142, .108), (math.pi / 2, 0, 0), T.flat("limb_ink", INK), c="noline", seg=14, rs=5); q.scale = (1, .45, 1); q.parent = r
    pr = None
    for i in range(9):
        a = 1.2 - .28 * i; p = V((.02 + .23 * math.cos(a), -.02 - .19 * math.sin(a + .9) * .9, .035))
        if pr: p_(rod(f"catt{i}", pr, p, .026, m, c="noline"), .006)
        pr = p
    return r
CAT = cat(); CAT.location = (XL + .74, .62, .555); CAT.rotation_euler = (0, 0, .55)

# ================================================================ cast and moving props
tn = teen(); CH = tn.ch
def glow(mat, k): next(e for e in bpy.data.materials[mat].node_tree.nodes if e.bl_idname == "ShaderNodeEmission").inputs["Strength"].default_value = k
Q = qmark(); Q.data.materials[0] = T.flat("qm2", "#ffd000", 2.0); PO.P["vig"] *= .4; _hull(Q, 0.024, taper=0.0); Q.visible_shadow = False
stars = [star(f"st{i}", "#ffe04a") for i in range(6)]; ping = [star(f"pg{i}", "#fff6c0") for i in range(5)]
for o in stars + ping: o.visible_shadow = False
SILV = soft("rm_silver", "#ffb81c", shade=(.80, .55, .40), lo=0.0, hi=1.0, gloss=.7); CR = .088
COIN = _em("coin")
for o, ol in ((_cyl("co_b", CR, .022, (0, 0, 0), SILV, (math.pi / 2, 0, 0)), .007), (_cyl("co_f", CR * .80, .025, (0, 0, 0), soft("rm_silver2", "#ffd23a", shade=(.85, .62, .40), lo=0, hi=1.0), (math.pi / 2, 0, 0)), 0)): o.parent = COIN; ol and _hull(o, ol, taper=0.0)
for s in (-1, 1):
    bm = bmesh.new(); bm.faces.new([bm.verts.new(((.60 if q % 2 == 0 else .27) * CR * math.sin(q * math.pi / 5), s * .0140, (.60 if q % 2 == 0 else .27) * CR * math.cos(q * math.pi / 5))) for q in range(10)]); T.mesh_obj(f"co_s{s}", bm, T.flat("limb_ink", INK), "noline", smooth=False).parent = COIN
WR = .100; WT = watch("wt", WR); WC = Chain("wc", 10, .0085)
PHONE = _em("phone"); PW, PHH = .125, .235
for o, ol in ((T.mesh_obj("ph_b", T.bm_box(PW, .018, PHH), soft("rm_ph", "#3a3558", gloss=.5), "noline", smooth=False), .007), (T.box("ph_s", (PW * .88, .003, PHH * .90), (0, -.0105, 0), emit_tex("rm_scr", tex("rm_scr", (256, 480), _screen), 1.05), c="noline"), 0)): o.parent = PHONE; ol and _hull(o, ol, taper=0.0)
uvplane(bpy.data.objects["ph_s"])
BOX = _em("box")                    # old wooden box: root = centre of its bottom, open lid at the back
KB = 1.35; BOX.scale = (KB,) * 3; BXW, BXD, BXH = .225, .15, .085
_wd = soft("rm_oldwood", "#8a4f2a", shade=(.55, .42, .55), lo=0, hi=1.2); _vel = soft("rm_velvet", "#c8203f", shade=(.60, .35, .55), lo=0, hi=1.2)
for i, (sz, l, m, r) in enumerate((((BXW, BXD, .014), (0, 0, .007), _wd, 0), ((BXW, .014, BXH), (0, -BXD / 2, BXH / 2), _wd, 0), ((BXW, .014, BXH), (0, BXD / 2, BXH / 2), _wd, 0), ((.014, BXD, BXH), (-BXW / 2, 0, BXH / 2), _wd, 0), ((.014, BXD, BXH), (BXW / 2, 0, BXH / 2), _wd, 0), ((BXW * .9, BXD * .88, .03), (0, 0, .045), _vel, 0), ((BXW, .016, BXD), (0, BXD / 2 + .030, BXH + .062), _wd, -.35), ((BXW * .86, .010, BXD * .82), (0, BXD / 2 + .020, BXH + .062), _vel, -.35), ((.035, .010, .035), (0, -BXD / 2 - .010, BXH * .72), GOLD, 0))):
    o = T.mesh_obj(f"bx{i}", T.bm_box(*sz), m, "noline", smooth=False); o.location = l; o.rotation_euler = (r, 0, 0); o.parent = BOX
    if i not in (5, 7): _hull(o, .0055, taper=0.0)
INKM = T.flat("limb_ink", INK); FR = 0.0140
class Finger:
    """a bent ink finger from the hand dot to a tip"""
    N_ = 5
    def __init__(s, n): s.g = [rod(f"{n}_{q}", (0, 0, 0), (0, 0, 1), FR, INKM, c="noline") for q in range(s.N_)]; s.j = [T.ell(f"{n}_j{q}", (FR,) * 3, (0, 0, 0), INKM, c="noline", seg=12, rings=8) for q in range(s.N_)]
    def put(s, p0, p1, p2):
        p0, p1, p2 = V(p0), V(p1), V(p2); pt = [p0 * (1 - u) ** 2 + p1 * 2 * u * (1 - u) + p2 * u * u for u in np.linspace(0, 1, s.N_ + 1).tolist()]
        for q in range(s.N_): T.stick(s.g[q], pt[q], pt[q + 1], FR); s.j[q].location = pt[q + 1]
    def hide(s): s.put((0, 0, -9), (0, 0, -9.01), (0, 0, -9.02))
FG = [Finger(f"fg{i}") for i in range(4)]
def pinch(a, b, hw, at, n, half):
    """thumb and finger of a hand at hw closing on the point at, front and back along n, half = half thickness"""
    for g, s in ((a, 1), (b, -1)): e = at + n * s * (half + FR * .8); g.put(hw, hw.lerp(e, .55) + n * s * .022, e)
class Cloth:
    """red bandana held at the middle of its top edge"""
    def __init__(s, n=12, m=12):
        bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); s.n, s.m = n, m; R = [[bm.verts.new((i * .02, 0, j * -.02)) for i in range(n + 1)] for j in range(m + 1)]
        for j in range(m):
            for i in range(n):
                f = bm.faces.new((R[j][i], R[j + 1][i], R[j + 1][i + 1], R[j][i + 1]))
                for l, (a, b) in zip(f.loops, ((i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j))): l[uvl].uv = (a / n, 1 - b / m)
        s.o = T.mesh_obj("bandana", bm, BAND, W); s.o.visible_shadow = True
    def set(s, p, right, fwd, spread, lag, size=.40, t=0.0):
        vs = s.o.data.vertices; k = 0
        for j in range(s.m + 1):
            v = j / s.m; w = lerp(.10 + .62 * ss(v * 1.3), 1.0, spread) * size
            for i in range(s.n + 1):
                u = i / s.n - .5; droop = (1 - spread) * abs(u) * .42 * size * (1 - .3 * v) + spread * .16 * size * abs(u) ** 1.6; fold = lerp(.030, .010, spread) * math.sin(u * 17 + t * .10) * (.35 + .65 * v)
                vs[k].co = p + right * u * w - V((0, 0, 1)) * (v * size * .97 + droop - .01) + fwd * fold + lag * v ** 1.6; k += 1
        s.o.data.update()
    def hide(s): s.set(V((0, 0, -9)), V((1, 0, 0)), V((0, 1, 0)), 0, V((0, 0, 0)))
CL = Cloth()
def world(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, ks):
    if f <= ks[0][0]: return ks[0][1].copy() if isinstance(ks[0][1], V) else ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: u = ss((f - a) / (b - a)); return p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u)
    return ks[-1][1].copy() if isinstance(ks[-1][1], V) else ks[-1][1]
def reach(f, *want):
    for s, w in want:
        e = (CH.hand_world(s) - w).length
        if e > .012: print(f"REACH {f} {s} {e:.3f}", flush=True)
def hp(p): return CH.head.matrix_world @ V(p)
def off(*obs):
    for o in obs: o.location = (0, 0, -9)
def face_n(o, c, n, up=V((0, 0, 1)), spin=0.0):
    """flat round prop (face to its -y) at c, face along n"""
    y = -V(n).normalized(); x = y.cross(up).normalized(); z = x.cross(y); o.location = c; o.rotation_euler = (Matrix((x, y, z)).transposed() @ Matrix.Rotation(spin, 3, "Y")).to_euler()
def burst(obs, c, u, r, k, n=V((0, -1, 0)), a0=0.0):
    for i, o in enumerate(obs):
        if not 0 < u < 1: o.scale = (0,) * 3; o.location = (0, 0, -9); continue
        a = a0 + math.tau * i / len(obs); e = eo(u, 3); s = k * math.sin(math.pi * min(1, u * .85 + .15)) * (1 if i % 2 else .7); o.scale = (s,) * 3; o.location = c + V((math.cos(a) * r * (.45 + .55 * e), 0, math.sin(a) * r * (.45 + .55 * e))) + n * .06; o.rotation_euler = (0, u * 1.2 + i, 0)
_hm = bpy.data.objects[CH.name + "_hair"].data.vertices; HTOP = max(v.co.z for v in _hm if math.hypot(v.co.x, v.co.y) < CR) + .012
def throw(p0, p1, h, u):
    """ballistic path from p0 to p1, h = height of the top above p0"""
    d = p1.z - p0.z; a = math.sqrt(h); b = math.sqrt(max(1e-4, h - d)); tt = a + b; q = p0.lerp(p1, u); q.z = p0.z + h - (a - u * tt) ** 2; return q
def in_pocket(v, depth=.024): return PK.w(.5, v, depth)

# ================================================================ part A
def part_a(f):
    off(WT, PHONE, BOX); WC.hide(); CL.hide(); ta = f - A_TAP1 if f < A_TAP2 else f - A_TAP2
    hit = f - A_BONK; pop = f - A_POP; tap = bump(f, A_TAP1, 5) + bump(f, A_TAP2, 5)
    pose_jeans(rz=.012 * tap + (.05 * math.exp(-pop / 7) * math.sin(pop * .8) if pop > 0 else 0), ry=.006 * math.sin(f * .09)); r, n, t = PK.axes()
    B = max(.015 * bump(f, A_DROP + 5, 5), .017 * ss((f - A_DROP - 1) / 3) * (1 - ss((f - A_POP) / 5))) + (.007 * math.exp(-pop / 4) * abs(math.cos(pop * .9)) if 0 <= pop < 14 else 0); PK.set(B)
    point = 1 - ss((f - 49) / 7); LOOKP = ss((f - 27) / 6) * (1 - ss((f - 48) / 6)) + ss((f - 63) / 5) * (1 - ss((f - A_POP - 1) / 4)); up = ss(pop / 4) * (1 - ss((f - A_BONK + 1) / 3)); sq = .10 * math.exp(-max(0, hit) / 4) * math.cos(max(0, hit) * .9) * (hit >= 0)
    tn.at(LX, LY, lerp(16, 24, ss((f - 60) / 8) * (1 - ss((f - 78) / 8))), PH)
    if f < 47: ex, lk = "rm_puzzle", (1 if LOOKP > .5 else 0)
    elif f < 63: ex, lk = "smug", 0
    elif pop < 1: ex, lk = "smile", 1
    elif hit < 0: ex, lk = "shock", 0
    elif hit < 7: ex, lk = "pained", 0
    else: ex, lk = "rm_dead", 0
    kw = dict(expr=ex, look=lk, nb=f < 12 or pop > -3, head_yaw=-.08 + .42 * LOOKP, head_tilt=.09 * (1 - LOOKP) * (1 - ss((f - 48) / 8)) + .02 * math.sin(f * .11), head_nod=-.02 + .05 * LOOKP - .20 * up + .10 * sq * 5, lean=.03 + .06 * LOOKP - .04 * up, squash=1 - sq)
    tn.pose(f, **kw)
    # left hand: finger on the pocket -> takes the coin at the chest -> carries it over the pocket, lets go
    tip = PK.w(.05, .45, .018) - r * .030 * (1 - tap) * (.5 + .5 * math.sin(f * .16)) * .8 + n * .004; ph = tip - r * .125 + n * .065 - t * .030
    chest = world(tn, (.055, -.215, .80)); over = PK.w(.5, 0, .022) + V((0, 0, CR + .016)); cg = CR * .82                # coin is held at its upper left edge
    side = V((-.62, -.10, .62)).normalized()
    gdir = side * cg + V((0, -.012, .010)); rest = world(tn, (.19, -.20, .74))
    hl = key(f, ((49, ph), (56, world(tn, (.13, -.20, .80))), (60, chest + gdir), (62, chest + gdir), (A_DROP - 1, over + gdir), (A_DROP + 1, over + gdir * 1.35 + V((0, 0, .03))), (A_DROP + 9, world(tn, (.25, -.24, .64))), (A_POP + 4, world(tn, (.25, -.24, .64))), (A_POP + 9, world(tn, (.27, -.18, .74))), (A_BONK + 1, world(tn, (.27, -.18, .74))), (A_BONK + 6, world(tn, (.283, -.09, 1.07)))))
    # right hand: scratching the head -> behind the back -> brings the coin to the chest
    scr = world(tn, (-.10, -.262, .905 + .010 * math.sin(f * .75) * (1 - ss((f - 40) / 5)))); back = world(tn, (-.10, .13, .60)); cr = V((-.70, .05, -.45)).normalized() * (CR * .9)
    hr = key(f, ((39, scr), (45, world(tn, (-.30, .02, .80))), (49, back), (51, back), (56, world(tn, (-.27, -.10, .68))), (60, chest + cr), (62, chest + cr), (71, world(tn, (-.25, -.10, .66))), (A_POP, world(tn, (-.25, -.10, .66))), (A_POP + 6, world(tn, (-.30, -.10, .95))), (A_BONK + 1, world(tn, (-.30, -.10, .95))), (A_BONK + 6, world(tn, (-.283, -.09, 1.07)))))
    tn.pose(f, armL=hl, armR=hr, poles={"L": V((.35, .05, -.35)), "R": V((-.4, .15, -.25))}, **kw); reach(f, ("L", hl), ("R", hr)); L, R = CH.hand_world("L"), CH.hand_world("R")
    for g in FG: g.hide()
    if point > .05: FG[0].put(L, L.lerp(tip, .5) + V((0, -.012, .018)), L.lerp(tip, point))
    burst(ping, PK.w(.62, .45, .04), (f + 4) / 13 if f < 12 else (ta + 1) / 9, .17, .045, n, .2)
    # the coin
    cam_n = V((.10, -1, .12))
    if f < 50: off(COIN)
    elif f < 61: face_n(COIN, R - cr, cam_n); pinch(FG[2], FG[3], R, R - cr * .45, V((0, -1, 0)), .013)
    elif f <= A_DROP: u = ss((f - 62) / 5); face_n(COIN, L - gdir, cam_n.lerp(n, u)); pinch(FG[0], FG[1], L, L - gdir * .45, V((0, -1, 0)), .013); (f <= 62) and pinch(FG[2], FG[3], R, R - cr * .45, V((0, -1, 0)), .013)
    elif f < A_POP:
        u = min(1, (f - A_DROP) / 4); face_n(COIN, over.lerp(in_pocket(.52), u * u), n)
    elif hit <= 0:
        p1 = hp((.02, 0, HTOP + .015)); u = pop / (A_BONK - A_POP); q = throw(in_pocket(.52), p1, .72, u); q += n * .05 * math.sin(math.pi * u); face_n(COIN, q, n, spin=0); COIN.rotation_euler.rotate_axis("X", -(u * 2.5) * math.pi)
    else:
        p1 = hp((.02, 0, HTOP + .015)); u = hit / 13; q = V((p1.x - .33 * u, p1.y - .55 * u, p1.z + 1.0 * u - 3.0 * u * u)); face_n(COIN, q, V((0, -1, 0))); COIN.rotation_euler.rotate_axis("X", -(2.5 + u * 1.4) * math.pi)
    # question mark
    e = 1 + .14 * math.exp(-f / 5) * math.cos(f * .75) + .16 * math.exp(-max(0, f - A_TAP2) / 5) * math.cos((f - A_TAP2) * .7) * (f >= A_TAP2); z = 1 - ss((f - 53) / 5); e *= z
    if z < .15: off(Q); Q.scale = (0,) * 3
    else: Q.location = (.140, LY - .02, 2.255 + .012 * math.sin(f * .17)); Q.scale = (1.24 * e, 1.1, 1.24 * e); Q.rotation_euler = (0, .10 * math.sin(f * .16 + .6) + .12, D2(3))
    burst(stars, hp((0, -.10, HTOP - .02)), (hit + 1) / 11, .27, .060, V((0, -1, 0)), .3)

# ================================================================ part B
def off_a(): off(Q); Q.scale = (0,) * 3
def b_trick(f):
    """the watch goes under the bandana, a phone comes out"""
    pose_jeans(); PK.set(0); off(COIN, BOX); burst(stars, V((0, 0, 0)), 0, 1, 1)
    tn.at(-.98, -1.02, 27); shr = ss((f - 1111) / 5) * (1 - .6 * ss((f - 1121) / 6)); near = ss((f - 1083) / 9) * (1 - ss((f - B_SHOW - 3) / 9))
    if f < 1083: ex, lk = "rm_adore", -1
    elif f < B_SHOW: ex, lk = "smug", 0
    elif f < 1110: ex, lk = "shock", -1
    else: ex, lk = "rm_dead", (-1 if f < 1115 else 0)
    kw = dict(expr=ex, look=lk, nb=f > B_SHOW - 2 and f < 1112, head_yaw=-.32 * (1 - near) * (1 - .7 * shr), head_tilt=-.05 + .10 * near + .10 * shr, head_nod=.05, lean=.03 + .04 * near)
    w = lambda *p: world(tn, p)
    hr = key(f, ((1083, w(-.265, -.235, .745)), (1093, w(-.105, -.275, .665)), (B_SHOW + 2, w(-.105, -.275, .665)), (B_SHOW + 12, w(-.245, -.25, .73)))) + V((0, 0, .008 * math.sin(f * .13)))
    hip = w(.265, -.14, .73); cov = w(-.05, -.365, .930)
    hl = key(f, ((1081, hip), (1088, w(.17, -.36, .97)), (B_HIDE, cov), (B_SWAP + 2, cov + V((0, 0, .008))), (B_SHOW + 1, w(.10, -.38, 1.0)), (B_SHOW + 5, w(.36, -.20, 1.02)), (B_SHOW + 11, w(.31, -.13, .80)), (1111, w(.31, -.13, .80)), (1117, w(.31, -.16, .84)), (1126, hip)))
    tn.pose(f, armL=hl, armR=hr, poles={"L": V((.4, .15, -.35)), "R": V((-.4, .2, -.3))}, **kw); reach(f, ("L", hl), ("R", hr)); L, R = CH.hand_world("L"), CH.hand_world("R")
    rt = Matrix.Rotation(tn.yaw, 3, "Z") @ V((1, 0, 0)); fw = Matrix.Rotation(tn.yaw, 3, "Z") @ V((0, -1, 0)); tilt = V((-.10 * (1 - near), 0, 1)).normalized()
    if f < B_SWAP:
        c = R + tilt * (WR + .012); face_n(WT, c + fw * .004, fw + V((.10 * math.sin(f * .12), 0, .10)), tilt); off(PHONE); WC.hide(False); top = c + tilt * WR * 1.45; WC.hang(top, R - fw * .012 + rt * -.01, .16); pinch(FG[2], FG[3], R, R + tilt * .022, fw, .020)
    else:
        c = R + tilt * (PHH / 2 - .012); face_n(PHONE, c + fw * .006, fw + V((.08 * math.sin(f * .12), 0, .06)), tilt); off(WT); WC.hide(); FG[2].put(R, R + fw * .035 + tilt * .015, R + tilt * .055 + fw * .024 + rt * .015); FG[3].hide()
    for g in FG[:2]: g.hide()
    cover = ss((f - 1084) / 6) * (1 - ss((f - B_SHOW - 1) / 5)); vel = key(f + 1.5, ((1081, hip), (1088, w(.17, -.36, .97)), (B_HIDE, cov), (B_SWAP + 2, cov), (B_SHOW + 5, w(.36, -.20, 1.02)), (B_SHOW + 11, w(.31, -.13, .80)), (1126, hip))) - key(f - 1.5, ((1081, hip), (1088, w(.17, -.36, .97)), (B_HIDE, cov), (B_SWAP + 2, cov), (B_SHOW + 5, w(.36, -.20, 1.02)), (B_SHOW + 11, w(.31, -.13, .80)), (1126, hip)))
    CL.set(L, rt, fw, cover, -vel * 1.2 + rt * .010 * math.sin(f * .2), size=lerp(.33, .43, cover), t=f)
    burst(ping, PHONE.location + fw * .02, (f - B_SHOW - 1) / 12, .24, .055, fw, .5)
def b_stay(f):
    """back on the ladder: the pocket is still there"""
    off(COIN, BOX, WT, PHONE); WC.hide(); CL.hide(); burst(stars, V((0, 0, 0)), 0, 1, 1); d = f - C2; touch = ss((f - 1133) / 8); rub = math.sin((f - 1141) * .50) * ss((f - 1141) / 4) * (1 - ss((f - 1156) / 5))
    pose_jeans(rz=.010 * rub); PK.set(.003 * abs(rub)); r, n, t = PK.axes(); tn.at(LX, LY, 22, PH)
    kw = dict(expr="rm_adore", look=1, head_yaw=.40, head_tilt=.10 + .05 * math.sin(f * .10), head_nod=.12, lean=.08 + .03 * touch, nb=f < 1134)
    tip = PK.w(.10 + .16 * (rub * .5 + .5), .50, .018); hl = key(f, ((1126, world(tn, (.27, -.26, .90))), (1139, tip - r * .095 + n * .070 - t * .030), (1141, tip - r * .095 + n * .070 - t * .030))); hr = world(tn, (-.02, -.215, .80 + .006 * math.sin(f * .2)))
    if f > 1141: hl = tip - r * .095 + n * .070 - t * .030
    tn.pose(f, armL=hl, armR=hr, poles={"L": V((.35, .05, -.35)), "R": V((-.4, -.05, -.25))}, **kw); reach(f, ("L", hl), ("R", hr)); L = CH.hand_world("L")
    for g in FG: g.hide()
    FG[0].put(L, L.lerp(tip, .5) + V((0, -.012, .018)), L.lerp(tip, lerp(.55, 1, touch))); burst(ping, PK.w(.75, .15, .03), (f - B_PING) / 14, .15, .055, n, .4)
def coin_fly(f):
    """thrown out at B_EVICT, back on the head at B_BONK2"""
    p0 = in_pocket(.45); p1 = V((LX, LY, PH)) + V((.01, 0, HEAD_C + HTOP)); u = (f - B_EVICT) / (B_BONK2 - B_EVICT); q = throw(p0, p1, 1.45, max(0, u)); face_n(COIN, q + V((0, -.10 * math.sin(math.pi * min(1, max(0, u) * 1.0)), 0)), PK.axes()[1]); COIN.rotation_euler.rotate_axis("X", -9.5 * math.pi * max(0, u))
def watch_in(v): r, n, t = PK.axes(); face_n(WT, PK.w(.5, v, .030), n, t)
V_FIT = .06                         # how deep the watch sits (centre of the watch, in pocket heights)
def b_box(f):
    """the watch comes out of the old box; the coin has to move out first"""
    off(PHONE); CL.hide(); WC.hide(); burst(stars, V((0, 0, 0)), 0, 1, 1); ev = f - B_EVICT; push = ss((f - B_IN) / (B_FIT - B_IN)); fit = f - B_FIT
    pose_jeans(rz=(.035 * math.exp(-ev / 6) * math.sin(ev * .8) if ev > 0 else 0) + (.02 * math.exp(-fit / 5) * math.sin(fit * .8) if fit > 0 else 0)); r, n, t = PK.axes()
    PK.set(max((.019 if ev < 0 else .019 * math.exp(-ev / 3)) * (ev < 9), .026 * ss((f - B_IN + 5) / 6)) + (.005 * math.exp(-fit / 4) * math.cos(fit) if fit > 0 else 0)); tn.at(LX, LY, 20, PH)
    if f < B_TAKE + 2: ex, lk = "rm_adore", 0
    elif ev < 1: ex, lk = "smile", 1
    elif ev < 10: ex, lk = "shock", 1
    elif fit < 0: ex, lk = "smile", 1
    else: ex, lk = "grin", 1
    lp = ss((f - B_TAKE - 4) / 10); up = ss((ev - 1) / 3) * (1 - ss((ev - 8) / 5)); kw = dict(expr=ex, look=lk, nb=True if ev > -2 else False, head_yaw=lerp(-.02, .36, lp), head_tilt=.05 * math.sin(f * .09), head_nod=lerp(.20, .08, lp) - .24 * up, lean=.05 + .04 * lp - .04 * up)
    hr = world(tn, (-.11, -.27, lerp(.640, .56, ss((f - B_TAKE - 8) / 16)))) + V((0, 0, .004 * math.sin(f * .13))); bq = hr + V((.035, -.030, .022)); fw = Matrix.Rotation(D2(6), 3, "Z")
    inbox = bq + fw @ V((.0, -.005, .058 * KB + WR * .80)); grip = V((-.66, -.06, .62)).normalized() * (WR + .004); hov = PK.w(.5, 0, .030) + t * (WR + .006); hov2 = hov + V((.015, -.06, .010))
    c = key(f, ((B_TAKE, inbox), (B_TAKE + 6, inbox + V((.05, -.09, .060))), (B_TAKE + 12, world(tn, (.17, -.37, .80))), (B_TAKE + 20, hov2), (B_EVICT - 3, hov2), (B_EVICT, hov), (B_EVICT + 3, hov + V((.030, -.105, -.005))), (B_IN - 5, hov + V((.030, -.105, -.005))), (B_IN, hov))); 
    if f > B_IN: c = hov.lerp(PK.w(.5, V_FIT, .030), push)
    nn = V((.05, -1, .22)).lerp(n, ss((f - B_TAKE - 4) / 12)); g = c + grip; gp = V((-.66, -.30, .62)).normalized() * .020; restl = world(tn, (.19, -.23, .82)); reachin = ss((f - C3 - 1) / 10)
    hl = restl.lerp(g + gp, reachin) if fit < 1 else key(f, ((B_FIT + 1, g + gp), (B_FIT + 7, g + V((-.08, -.11, -.09)))))
    tn.pose(f, armL=hl, armR=hr, poles={"L": V((.35, .05, -.35)), "R": V((-.45, .05, -.20))}, **kw); reach(f, ("L", hl), ("R", hr)); L = CH.hand_world("L"); d_ = L - (g + gp); held = f < B_IN and reachin >= 1; c, g = (c + d_, g + d_) if held else (c, g); BOX.location = bq; BOX.rotation_euler = (0, 0, D2(6))
    face_n(WT, c, nn, t.lerp(V((0, 0, 1)), 1 - ss((f - B_TAKE - 4) / 12)))
    for q in FG: q.hide()
    if reachin > .9 and fit < 2: pinch(FG[0], FG[1], L, c + grip * .80, nn.normalized(), .020)
    R = CH.hand_world("R"); FG[2].put(R, R + V((.0, -.138, -.004)), R + V((.018, -.150, .052)))
    if ev < 0: face_n(COIN, in_pocket(.45), n)
    else: coin_fly(f)
    if f < B_TAKE + 6: burst(ping, c, ((f - C3) % 14) / 14, .13, .045, V((0, -1, 0)), .6 + (f - C3) // 14)
    else: burst(ping, PK.w(.5, 0, .05), (f - B_FIT) / 12, .17, .060, n, .3)
def b_end(f):
    """proud pat, coin on the head, deadpan look"""
    off(PHONE); CL.hide(); WC.hide(); pat = bump(f, B_PAT - 3, 3.2) + bump(f, B_PAT + 4, 3.2); hit = f - B_BONK2; sq = .09 * math.exp(-max(0, hit) / 3.5) * math.cos(max(0, hit) * .9) * (hit >= 0)
    pose_jeans(rz=.012 * pat, ry=.004 * math.sin(f * .08)); PK.set(.026 + .002 * pat); r, n, t = PK.axes(); watch_in(V_FIT); tn.at(LX, LY, 14, PH); BOX.rotation_euler = (0, 0, D2(4))
    if hit < 0: ex, lk = ("happy" if f < 1247 else "grin"), 1
    elif hit < 4: ex, lk = "pained", 0
    else: ex, lk = "rm_dead", 0
    turn = ss((f - B_BONK2) / 5); kw = dict(expr=ex, look=lk, nb=not 1269 < f < 1276, head_yaw=lerp(.26, -.04, turn), head_tilt=.06 * (1 - turn) + .012 * math.sin(f * .10) * turn, head_nod=lerp(.03, 0, turn), lean=.05, squash=1 - sq)
    tn.pose(f, **kw); patp = PK.w(.14, .84, .085) + n * .055 * (1 - pat) * (1 - ss((f - B_PAT - 5) / 4)); hr = world(tn, (-.13, -.25, .56)) + V((0, 0, .003 * math.sin(f * .13)))
    patp += -r * .05
    tn.pose(f, armL=patp, armR=hr, poles={"L": V((.35, -.05, -.40)), "R": V((-.45, .1, -.20))}, **kw); reach(f, ("L", patp), ("R", hr)); R, L = CH.hand_world("R"), CH.hand_world("L"); BOX.location = R + V((.035, -.030, .022))
    for q in FG: q.hide()
    FG[2].put(R, R + V((.0, -.138, -.004)), R + V((.018, -.150, .052)))
    for i, a in enumerate((.25, .95)): FG[i].put(L, L + (r * math.cos(a) + t * math.sin(a)) * .035 + n * .012, L + (r * math.cos(a) + t * math.sin(a)) * .068 - n * .004)
    if hit < 0: coin_fly(f)
    else:
        a = .10 * math.exp(-hit / 5) * math.cos(hit * 1.1); COIN.location = hp((.01, -.045, HTOP + .010)); COIN.rotation_euler = (CH.head.matrix_world.to_3x3() @ Euler((math.pi / 2 - .48 + a, .10 + a, .15)).to_matrix()).to_euler()
    burst(stars, hp((0, -.10, HTOP - .02)), (hit + 1) / 11, .27, .055, V((0, -1, 0)), .3); burst(ping, PK.w(.5, .1, .05), (f - B_PAT - 3) / 12, .20, .055, n, .3)
def anim(f):
    fk = lambda: hp((0, -RY, -.05)); fp = lambda: V((-.12, -.42, 1.9))
    cams(f, [(A0, 0, A1, (-.02, -2.98, 1.82), (-.150, -.45, 1.85), 43, (-.06, -2.92, 1.86), (-.172, -.45, 1.90), 43, -1.2, 3.2, fp, .15),
             (B0, 0, C2 - 1, (.12, -3.15, 1.22), (-.98, -.9, .84), 43, (.0, -2.95, 1.12), (-.98, -.9, .84), 43, 1.5, 3.0, fk, .15),
             (C2, 0, C3 - 1, (1.02, -2.16, 2.42), (-.27, -.30, 1.78), 43, (.84, -2.10, 2.32), (-.28, -.30, 1.80), 43, -2.0, 3.0, fp, .15),
             (C3, 0, C4 - 1, (.06, -2.86, 1.62), (-.207, -.25, 1.80), 43, (.08, -2.70, 1.66), (-.207, -.25, 1.82), 43, 1.5, 3.2, fp, .15),
             (C4, 0, B1, (-.24, -2.86, 1.80), (-.18, -.40, 1.87), 43, (-.18, -2.70, 1.82), (-.198, -.40, 1.89), 43, -1.0, 3.2, fp, .15)])
    if f <= 580: return part_a(f)
    off_a(); (b_trick if f < C2 else b_stay if f < C3 else b_box if f < C4 else b_end)(f)
if __name__ == "__main__": run(anim, soft={CL.o})
