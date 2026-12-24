# "Eleven years later, a woman in New York got a patent for almost the same thing. She called it the package saver. Nobody calls it that." - 1985, a patent office high above New York.
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl
from PIL import Image, ImageDraw, ImageFont
import numpy as np

# ================================================================ timing (TIMING.md)
F0, F1 = 477, 701                   # on screen 481-697
THUMP = (483, 493)                  # the bored clerk stamps papers ("Eleven", "years")
W_IN, W_OUT = 463, 508              # she strides in ("later")
PUT0, PUT1 = 511, 520               # cushion lands on the counter ("a woman")
MEAS = 526                          # ruler and calipers on the table ("in New York")
B0 = 546                            # cut: the huge stamp goes up ("got")
SLAM = 556                          # "patent"
LIFTED = 565                        # stamp off, red seal ("for")
SHOW0, SHOW1 = 575, 588             # certificate goes up over the table: the same picture ("same")
C0 = 616                            # cut: the pedestal ("She called it")
WHIP = 639                          # the cloth flies off ("package")
WIDE = 649                          # arms wide ("saver")
D0 = 665                            # cut: the crowd ("Nobody")
SINK0, SINK1 = 676, 687             # her arms sink
BLINK = 673                         # one slow blink, all together
COUGH = (681, 686)
TURN = 686                          # she looks round at us ("that")

# ================================================================ textures and colours
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
FONT = os.path.join(HERE, "..", "barberpole", "assets", "Nunito-Black.ttf")
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
def _floor(im, d, k):
    S = im.size[0]
    for i in range(4):
        for j in range(4): d.rectangle((i * S / 4, j * S / 4, (i + 1) * S / 4, (j + 1) * S / 4), fill=("#f0dcb4", "#b9583f")[(i + j) % 2], outline="#7a3a3a", width=3 * k)
def _wall(im, d, k):
    W_, H = im.size; d.rectangle((0, 0, W_, H), fill="#2f9a94")
    for i in range(20): d.rectangle((i * W_ / 20, 0, (i + .5) * W_ / 20, H), fill="#37a69e")
    for i in range(20):
        for j in range(20): x, y, r = (i + .25) * W_ / 20, (j + .5 * (i % 2) + .3) * H / 20, W_ * .006; d.polygon([(x, y - 2 * r), (x + r, y), (x, y + 2 * r), (x - r, y)], fill="#7fd0c2")
def _cal(im, d, k):
    W_, H = im.size; d.rectangle((0, 0, W_, H), fill="#fff6e2"); d.rectangle((0, 0, W_, H * .52), fill="#e2463c"); d.text((W_ / 2, H * .25), "1985", font=ImageFont.truetype(FONT, int(W_ * .40)), fill="#fff6e2", anchor="mm")
    for j in range(3):
        for i in range(6): x, y, s = W_ * (.13 + .148 * i), H * (.62 + .13 * j), W_ * .045; d.rectangle((x - s, y - s, x + s, y + s), fill="#ffc83a" if (i, j) == (3, 1) else "#c9d8dc" if i else "#f2a08e")
def _cert(im, d, k):
    W_, H = im.size; d.rectangle((0, 0, W_, H), fill="#fff4d6")
    for m, w, c in ((.035, .022, "#d99a2b"), (.075, .007, "#d99a2b")): d.rectangle((W_ * m, W_ * m, W_ * (1 - m), H - W_ * m), outline=c, width=int(W_ * w))
    for x in (.09, .91):
        for y in (.07, .93): d.ellipse((W_ * x - W_ * .045, H * y - W_ * .045, W_ * x + W_ * .045, H * y + W_ * .045), fill="#e2463c", outline="#d99a2b", width=5 * k)
    d.text((W_ / 2, H * .125), "4,498,586", font=ImageFont.truetype(FONT, int(W_ * .125)), fill="#33407a", anchor="mm"); ink, lw = "#33407a", int(W_ * .017); cx = W_ / 2
    d.line((cx, H * .30, cx, H * .55), fill=ink, width=int(W_ * .055)); d.line((cx, H * .30, cx, H * .545), fill="#ffffff", width=int(W_ * .024))
    for s in (-1, 1): p = [(cx + s * W_ * .20, H * .30), (cx + s * W_ * .27, H * .30), (cx + s * W_ * .25, H * .575), (cx + s * W_ * .21, H * .575)]; d.polygon(p, fill="#ffffff"); d.line(p + p[:1], fill=ink, width=lw, joint="curve")
    d.ellipse((W_ * .15, H * .235, W_ * .85, H * .375), fill="#cfd6f2", outline=ink, width=lw); d.ellipse((W_ * .15, H * .215, W_ * .85, H * .350), fill="#ffffff", outline=ink, width=lw)
    for j in range(5):
        y = H * (.65 + .052 * j); x1 = W_ * ((.86, .86, .50, .46, .48)[j]); pts = [(x, y + math.sin(x / W_ * 60 + j) * W_ * .008) for x in np.linspace(W_ * .14, x1, 60)]; d.line(pts, fill="#8a8fb8", width=int(W_ * .013))
def _bld(cols, wall, win, lit):
    def fn(im, d, k):
        W_, H = im.size; R = random.Random(cols); d.rectangle((0, 0, W_, H), fill=wall); n = cols
        for i in range(n):
            for j in range(n): x, y = (i + .5) * W_ / n, (j + .5) * H / n; w, h = W_ / n * .27, H / n * .33; d.rectangle((x - w, y - h, x + w, y + h), fill=lit if R.random() < .22 else win, outline="#3a3558", width=2 * k)
    return fn
def _dial(im, d, k):
    W_, H = im.size; d.rectangle((0, 0, W_, H), fill="#fff8e6")
FLOORM = tx("pzny_floor", (1024, 1024), _floor); WALLM = tx("pzny_wall", (1024, 1024), _wall); CALM = tx("pzny_cal", (640, 768), _cal); CERTM = tx("pzny_cert", (768, 1000), _cert, ao=False)
BLD = [tx(f"pzny_b{i}", (512, 512), _bld(4 + i % 2, *c), ao=False) for i, c in enumerate((("#e58a5c", "#3f6aa8", "#ffe27a"), ("#c9b4e8", "#4a5aa8", "#fff0a0"), ("#f2c878", "#3f78b0", "#ffffff"), ("#7fb6dc", "#2f5a98", "#ffe27a"), ("#d8686a", "#4a4a90", "#ffe9a0"), ("#f0e2cc", "#5a86b8", "#ffd860")))]
def sf(n, c, **k): return soft("pzny_" + n, c, shade=(.62, .54, .74), lo=0., hi=1.2, **k)
sRED, sRD2, sTEA, sCRE, sBRS, sWOD, sWD2, sWD3, sDRK, sGRY, sORG, sGRN, sYEL, sBLU, sVEL, sPAP, sBEI, sCUR, sCLO, sMAR = (sf(n, c, gloss=g) for n, c, g in (("red", "#e2463c", .4), ("rd2", "#a92f3a", .3), ("tea", "#1f7f84", .3), ("cre", "#fff0d2", .3), ("brs", "#f2b53a", .7), ("wod", "#c9803f", .15), ("wd2", "#8f4f33", .1), ("wd3", "#6f3a30", .1), ("drk", "#3a3050", .3), ("gry", "#b9bfd2", .6), ("org", "#ff8a33", .3), ("grn", "#4aa65a", .3), ("yel", "#ffd040", .3), ("blu", "#3f86e6", .3), ("vel", "#2f4fc4", .3), ("pap", "#fffaf0", .0), ("bei", "#e6d8b8", .2), ("cur", "#c22f45", .2), ("clo", "#ffb52e", .5), ("mar", "#e9e2f2", .4)))
CINK = T.flat("limb_ink", INK); BULB = T.flat("pzny_bulb", "#fff2c0"); BEAM = T.flat("pzny_beam", "#fff3b8", 1.0, alpha=.10); POOL = T.flat("pzny_pool", "#ffe48a", 1.0, alpha=.45)
X90 = (math.pi / 2, 0, 0); Y90 = (0, math.pi / 2, 0)

# ================================================================ small tools (as in ../bubblewrap/scene_garage.py)
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, ks):
    if f <= ks[0][0]: return ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: u = ss((f - a) / (b - a)); return p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u)
    return ks[-1][1]
def kids(o, out):
    for c in o.children:
        if c.type == "MESH": out.append(c)
        kids(c, out)
    return out
def fuse(root):
    """melt all still parts under a root into one mesh (plus one for the outlines, which cast no shadow)"""
    bpy.context.view_layer.update(); inv = root.matrix_world.inverted(); L = kids(root, [])
    for tag in ("s", "o"):
        g = [o for o in L if (o.name.find("_ol") >= 0) == (tag == "o") and o.users_collection[0].name == "noline"]
        if not g: continue
        bm = bmesh.new(); mats = []
        for o in g:
            n0 = len(bm.faces); bm.from_mesh(o.data); mw = inv @ o.matrix_world; bm.faces.ensure_lookup_table(); fs = bm.faces[n0:]; mp = []
            for m in o.data.materials:
                if m not in mats: mats.append(m)
                mp.append(mats.index(m))
            for v in {v for q in fs for v in q.verts}: v.co = mw @ v.co
            for q in fs: q.material_index = mp[q.material_index] if mp else 0
        q = T.mesh_obj(root.name + "_fz" + tag, bm, mats, "noline", smooth=False); q.parent = root; q.visible_shadow = tag == "s"
        for o in g: L.remove(o)
        for o in g: bpy.data.objects.remove(o)
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def add(root, o, ol=.007): o.parent = root; _hull(o, ol, taper=0.0) if ol else None; return o
def follow(a, p, ky=.95, kn=.75):
    d = Matrix.Rotation(-a.yaw, 3, "Z") @ (V(p) - W3(a, (0, 0, 1.155))); y = max(-.85, min(.85, math.atan2(d.x, max(.25, -d.y)) * ky)); n = max(-.42, min(.40, -math.atan2(d.z, math.hypot(d.x, d.y)) * kn)); return y, n
def lk_(y): return -1 if y < -.22 else 1 if y > .22 else 0
def everything(o, out): out.append(o); [everything(c, out) for c in o.children]; return out
_ALL = {}
def park(roots, off):
    for q in roots:
        for o in _ALL.setdefault(q.name, everything(q, [])): o.hide_render = off
def pbox(root, name, size, loc, mat, rot=(0, 0, 0), ol=.006): o = T.box(name, size, loc, mat, c="noline", rot=rot); uvplane(o); return add(root, o, ol)
def grp(n, loc=(0, 0, 0), par=None):
    e = _em(n); e.location = loc
    if par: e.parent = par
    return e

# ================================================================ the room: wall with a big window, skyline outside
YB = 1.95; WX0, WX1, WZ0, WZ1 = -.80, .86, 1.62, 3.42
f_ = T.box("floor", (9, 9, .1), (0, YB - 4.5, -.05), FLOORM); T.uv_box(f_, 1.8); f_.visible_shadow = False
WALL = grp("wall")
for n, x0, x1, z0, z1 in (("l", -3.8, WX0, 0, 5.6), ("r", WX1, 3.8, 0, 5.6), ("b", WX0, WX1, 0, WZ0), ("t", WX0, WX1, WZ1, 5.6)):
    w = T.box("wal_" + n, (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, YB + .08, (z0 + z1) / 2), WALLM, c="noline"); T.uv_box(w, 1.6); w.parent = WALL
BG = grp("bg")
add(BG, box("dado", 7.4, .07, 1.02, (0, YB - .03, .51), sWOD), .008); add(BG, box("dadot", 7.4, .13, .08, (0, YB - .05, 1.05), sWD2, .015)); add(BG, box("skirt", 7.4, .12, .15, (0, YB - .06, .075), sWD2, .015))
for i in range(9): add(BG, box(f"dpan{i}", .58, .04, .66, (-2.8 + .70 * i, YB - .07, .60), sWD2, .012), .005); add(BG, box(f"dpai{i}", .46, .04, .54, (-2.8 + .70 * i, YB - .085, .60), sWOD, .012), .004)
for n, sx, sz, x, z in (("t", 1.88, .13, .03, WZ1 + .02), ("l", .13, 1.86, WX0, 2.52), ("r", .13, 1.86, WX1, 2.52), ("m", .05, 1.80, .03, 2.52), ("h", 1.66, .05, .03, 2.86)): add(BG, box("wn_" + n, sx, .14, sz, (x, YB - .02, z), sCRE, .012))
add(BG, box("wn_s", 1.94, .34, .08, (.03, YB - .10, WZ0 - .03), sCRE, .015))
# sill: plants and a little pile of files
for i, (x, m) in enumerate(((-.60, sRED), (.66, sYEL))):
    add(BG, lathe(f"pot{i}", [(0, 0), (.075, 0), (.10, .15), (.115, .15), (.115, .19), (0, .19)], m, "noline", 24)).location = (x, YB - .14, WZ0 + .01)
    for j in range(8): a = j * 2.4; t = V((x + .17 * math.cos(a), YB - .16 + .05 * math.sin(a), WZ0 + .34 + .10 * (j % 3))); q = add(BG, T.ell(f"lf{i}{j}", (.055, .022, .105), tuple(t), sGRN, c="noline", seg=12, rings=8), .005); q.rotation_euler = (0, .9 * math.cos(a), 0); add(BG, rod(f"ls{i}{j}", V((x, YB - .14, WZ0 + .18)), t, .008, sGRN, c="noline"), 0)
# clock over the window
CLK = grp("clk", (0, YB - .06, 3.80)); add(CLK, _cyl("ck_b", .27, .09, (0, 0, 0), sWD2, X90), .010); add(CLK, _cyl("ck_f", .225, .02, (0, -.05, 0), T.flat("pzny_dial", "#fff8e6"), X90), 0)
for i in range(12): a = math.tau * i / 12; add(CLK, rod(f"ck_t{i}", V((math.sin(a) * .165, -.065, math.cos(a) * .165)), V((math.sin(a) * .200, -.065, math.cos(a) * .200)), .011 if i % 3 == 0 else .007, CINK, c="noline"), 0)
add(CLK, rod("ck_h", V((0, -.07, 0)), V((-.09, -.07, .07)), .013, CINK, c="noline"), 0); fuse(CLK); CKM = grp("ckm", (0, YB - .135, 3.80)); add(CKM, rod("ck_m", V((0, 0, -.03)), V((0, 0, .17)), .009, CINK, c="noline"), 0); CKS = grp("cks", (0, YB - .145, 3.80)); add(CKS, rod("ck_s", V((0, 0, -.05)), V((0, 0, .19)), .006, sRED, c="noline"), 0)
# year calendar and shelves full of files on both sides
CAL = grp("cal", (-1.17, YB - .06, 2.55)); pbox(CAL, "cal_p", (.52, .03, .64), (0, 0, 0), CALM, ol=.010); add(CAL, rod("cal_r", V((-.28, -.02, .33)), V((.28, -.02, .33)), .024, sBRS, c="noline")); fuse(CAL)
FC = (sRED, sYEL, sBLU, sGRN, sORG, sCRE, sTEA); RN = random.Random(5)
def files(par, n, x0, x1, y, z, hmin=.24, hmax=.34):
    x = x0; i = 0
    while x < x1 - .05:
        w = RN.choice((.05, .065, .08)); h = RN.uniform(hmin, hmax); m = RN.choice(FC); add(par, box(f"{n}{i}", w, .20, h, (x + w / 2, y, z + h / 2), m, .006), .005); add(par, box(f"{n}l{i}", w * .62, .01, .07, (x + w / 2, y - .103, z + h * .68), sPAP), 0); x += w + .008; i += 1
def pile(par, n, x, y, z, k, w=.36, d=.28):
    for i in range(k): h = RN.uniform(.028, .055); q = add(par, box(f"{n}{i}", w * RN.uniform(.88, 1.05), d, h, (x + RN.uniform(-.02, .02), y, z + h / 2), RN.choice(FC) if i % 2 == 0 else sPAP, .005), .005); q.rotation_euler = (0, 0, RN.uniform(-.14, .14)); z += h
    return z
for z in (1.75, 2.27, 2.79, 3.31, 3.83): add(BG, box(f"shr{z}", 1.2, .32, .045, (1.60, YB - .16, z), sWD2, .008)); files(BG, f"fr{z}", 1.05, 2.1, YB - .18, z + .024)
add(BG, box("shrs", .05, .34, 2.1, (1.00, YB - .17, 2.72), sWD2, .008))
for z in (1.62, 3.31): add(BG, box(f"shl{z}", 1.2, .32, .045, (-1.50, YB - .16, z), sWD2, .008)); files(BG, f"fl{z}", -2.1, -.93, YB - .18, z + .024)
fuse(BG)
# filing cabinets with piles on top
FB = grp("cab")
for s, x in ((-1, -1.36), (1, 1.36)):
    add(FB, box(f"cb{s}", .56, .46, 1.16, (x, YB - .36, .58), (sBLU, sORG)[s > 0], .012), .009)
    for i in range(3): add(FB, box(f"cbd{s}{i}", .48, .03, .32, (x, YB - .60, .22 + .37 * i), (sBLU, sORG)[s > 0], .012), .005); add(FB, box(f"cbh{s}{i}", .16, .04, .035, (x, YB - .63, .27 + .37 * i), sGRY, .008), .004); add(FB, box(f"cbl{s}{i}", .14, .012, .06, (x, YB - .618, .17 + .37 * i), sPAP), .003)
    pile(FB, f"cp{s}", x, YB - .36, 1.16, 9)
fuse(FB)
# green glass pendants
def pendant(n, x, y, z, m):
    e = grp(n, (x, y, z)); add(e, lathe(n + "_s", [(0, .22), (.06, .22), (.10, .16), (.25, .02), (.27, -.05), (.24, -.05), (.20, .02), (0, .12)], m, "noline", 32, smooth=True), .009); add(e, T.ell(n + "_b", (.095,) * 3, (0, 0, -.04), BULB, c="noline", seg=18, rings=12), 0); add(e, rod(n + "_c", V((0, 0, .2)), V((0, 0, 3)), .011, CINK, c="noline"), 0); fuse(e); return e
LP = [pendant("lp0", -.98, .95, 3.12, sGRN), pendant("lp1", .96, .95, 3.22, sGRN)]
# skyline: painted boxes far outside, own designs
SK = grp("sky")
def tower(n, x, y, w, h, i, top=0):
    o = T.box(n, (w, w * .8, h + 12), (x, y, (h - 12) / 2), BLD[i], c="noline"); T.uv_box(o, 1.35); add(SK, o, .035)
    if top == 1:                    # steps and a needle
        z = h
        for q, (kw, kh) in enumerate(((.72, .7), (.46, .6), (.24, .5))): p = T.box(f"{n}s{q}", (w * kw, w * kw * .8, kh), (x, y, z + kh / 2), BLD[i], c="noline"); T.uv_box(p, 1.35); add(SK, p, .03); z += kh
        add(SK, rod(n + "nd", V((x, y, z - .05)), V((x, y, z + 1.5)), .06, sBRS, c="noline"), .03)
    if top == 2:                    # water tank
        add(SK, lathe(n + "wt", [(0, .95), (.30, .62), (.26, .62), (.26, 0), (0, 0)], sWD2, "noline", 20), .035).location = (x - w * .12, y - .2, h + .35)
        for a in (-1, 1): add(SK, rod(f"{n}wl{a}", V((x - w * .12 + a * .2, y - .2, h)), V((x - w * .12 + a * .2, y - .2, h + .38)), .05, CINK, c="noline"), 0)
    if top == 3: add(SK, lathe(n + "dm", [(w * .36 * math.cos(math.radians(a)), w * .5 * math.sin(math.radians(a))) for a in range(0, 91, 15)], sTEA, "noline", 24, smooth=True), .04).location = (x, y, h); add(SK, rod(n + "dn", V((x, y, h + w * .45)), V((x, y, h + w * .45 + .7)), .045, sBRS, c="noline"), .02)
    if top == 4: add(SK, box(n + "cp", w * 1.12, w * .9, .22, (x, y, h + .08), sCRE), .04)
for a in ((0, -3.6, 15, 1.2, 3.4, 3, 0), (1, -2.35, 15, 1.0, 4.4, 1, 3), (2, -1.35, 16, .9, 3.6, 0, 4), (3, -.35, 14, 1.05, 3.5, 5, 1), (4, .75, 15, .9, 4.6, 4, 2), (5, 1.75, 16, 1.0, 3.7, 1, 3), (6, 2.75, 15, 1.0, 4.9, 2, 4), (7, -1.75, 11, .9, 2.7, 2, 2), (8, -.85, 11, .75, 2.1, 4, 4), (9, .35, 11, .8, 2.3, 0, 0), (10, 1.25, 11, .85, 2.9, 3, 4), (11, 2.1, 11, .8, 2.3, 5, 2)): tower(f"tw{a[0]}", *a[1:])
fuse(SK)
for i, (x, z, s) in enumerate(((-1.9, 7.6, .9), (1.3, 8.2, 1.0))): cloud(f"cl{i}", x, 22, z, s, i + 3)

# ================================================================ the counter
CZ_, CX0, CX1, CY0, CY1 = .74, -.32, 1.75, -.50, .24
CT = grp("counter"); xm, wd = (CX0 + CX1) / 2, CX1 - CX0
add(CT, box("co_b", wd - .10, CY1 - CY0 - .12, CZ_ - .05, (xm, (CY0 + CY1) / 2, (CZ_ - .05) / 2), sWOD, .01), .009); add(CT, box("co_t", wd, CY1 - CY0, .055, (xm, (CY0 + CY1) / 2, CZ_ - .0275), sWD2, .018), .009); add(CT, box("co_k", wd - .06, CY1 - CY0 - .06, .11, (xm, (CY0 + CY1) / 2, .055), sWD3, .012))
for i in range(4): x = CX0 + .30 + .50 * i; add(CT, box(f"co_p{i}", .40, .04, .44, (x, CY0 + .055, .40), sWD2, .012), .006); add(CT, box(f"co_q{i}", .29, .04, .33, (x, CY0 + .042, .40), sTEA, .012), .005); add(CT, lathe(f"co_n{i}", [(0, .03), (.03, .02), (.035, 0), (0, 0)], sBRS, "noline", 16), .004); o = bpy.data.objects[f"co_n{i}"]; o.location = (x, CY0 + .022, .40); o.rotation_euler = X90
fuse(CT)
FL = grp("flr"); add(FL, box("plt", 1.9, .8, .12, (.95, .70, .06), sWD3, .01)); pile(FL, "fp0", -1.02, .95, 0, 16, .42, .34); pile(FL, "fp1", -.62, 1.15, 0, 10, .40, .32); fuse(FL)
FG = grp("front"); q = grp("bin", (.16, -1.04, 0), FG); add(q, lathe("bi", [(0, .02), (.15, .02), (.20, .40), (.215, .40), (.215, .43), (.19, .43), (.14, .05), (0, .05)], sGRN, "noline", 28), .009)
for i, p in enumerate(((-.07, .02, .42), (.08, -.02, .44), (.0, .05, .50), (-.36, -.02, .07), (-.62, .10, .065))):
    o = add(q, T.ell(f"pb{i}", (.085, .08, .075), p, sPAP, c="noline", seg=10, rings=7), .007); o.rotation_euler = (i, i * 2, i); [setattr(v, "co", v.co * (1 + .16 * math.sin(v.index * 2.3))) for v in o.data.vertices]
pile(FG, "fq", .72, -1.02, 0, 7, .44, .32); fuse(FG)
# things on the counter: files, telephone, little stamps, pencils
CP = grp("cprop"); pile(CP, "cq", 1.02, .02, CZ_, 9, .32, .30); fuse(CP); PEN = grp("pencup", (.20, .13, CZ_)); add(PEN, lathe("pc", [(0, 0), (.055, 0), (.06, .13), (.05, .13), (.045, .02), (0, .02)], sRED, "noline", 24))
for i, (a, m) in enumerate(((-.3, sYEL), (.12, sBLU), (.4, sGRN))): add(PEN, rod(f"pn{i}", V((0, 0, .03)), V((.16 * math.sin(a), .02 * i, .24)), .010, m, c="noline"), .004)
fuse(PEN)
PH = grp("phone", (.86, -.33, CZ_)); add(PH, box("ph_b", .25, .20, .07, (0, 0, .035), sRED, .02)); add(PH, box("ph_c", .16, .015, .02, (0, -.06, .072), sCRE), 0); add(PH, rod("ph_h", V((-.13, .05, .115)), V((.13, .05, .115)), .024, sRED, c="noline"))
for s in (-1, 1): add(PH, _cyl(f"ph_e{s}", .042, .05, (s * .115, .05, .095), sRED))
for i in range(9): add(PH, box(f"ph_k{i}", .024, .022, .014, (-.035 + .035 * (i % 3), -.07 + .028 * (i // 3), .076), sCRE), 0)
fuse(PH); PH.rotation_euler = (0, 0, -.25)

# ================================================================ props of the story
CU = grp("cush"); cs = add(CU, box("cu", .46, .38, .11, (0, 0, .06), sVEL, .045), .009)
for sx in (-1, 1):
    for sy in (-1, 1): add(CU, T.ell(f"cu_t{sx}{sy}", (.030,) * 3, (sx * .225, sy * .185, .06), sBRS, c="noline", seg=14, rings=10), .005); add(CU, lathe(f"cu_f{sx}{sy}", [(0, 0), (.012, 0), (.028, -.07), (0, -.07)], sBRS, "noline", 12), .004).location = (sx * .232, sy * .192, .045)
for y in (-1, 1): add(CU, rod(f"cu_c{y}", V((-.21, y * .188, .06)), V((.21, y * .188, .06)), .010, sBRS, c="noline"), .003)
fuse(CU); TTK = .52; TT = tiny_table("tt"); TT.parent = CU; TT.location = (0, 0, .112); TT.scale = (TTK,) * 3
TTOP = .112 + .52 * TTK
def stamp(n, r, h, m):
    e = grp(n); add(e, _cyl(n + "_p", r * .96, .025, (0, 0, .0125), sRED), .005); add(e, lathe(n + "_b", [(0, .02), (r, .02), (r * 1.04, .06), (r, .10), (r * .45, .13), (r * .28, h * .55), (r * .30, h * .72), (0, h * .72)], m, "noline", 32, smooth=True), .008); add(e, T.ell(n + "_k", (r * .52, r * .52, r * .46), (0, 0, h * .86), sBRS if r > .1 else m, c="noline", seg=20, rings=14), .008); add(e, torus(n + "_g", r * 1.0, .012, (0, 0, .055), (0, 0, 0), sBRS, c="noline", seg=32, rs=8), .003); fuse(e); return e
SMALL = stamp("sst", .060, .20, sWOD); BIGH = .40; BIG = stamp("bst", .155, BIGH, sWD2)
PADK = grp("pad", (.70, -.24, CZ_)); add(PADK, box("pd_a", .24, .30, .012, (0, 0, .008), sPAP), .004)
for i in range(3): add(PADK, box(f"pd_l{i}", .16, .012, .003, (0, .10 - .05 * i, .016), sGRY), 0)
PMARK = [add(PADK, torus(f"pd_m{i}", .034, .007, (-.05 + .09 * i, -.06 - .03 * i, .017), (0, 0, 0), sRED, c="noline", seg=20, rs=6), 0) for i in range(2)]
RUL = grp("ruler"); add(RUL, box("ru", .065, .014, .46, (0, 0, .23), sYEL, .003), .005)
for i in range(11): add(RUL, box(f"ru{i}", .034 if i % 5 == 0 else .020, .004, .007, (-.032 + (.017 if i % 5 == 0 else .010), -.009, .03 + .04 * i), CINK), 0)
fuse(RUL)
CAP = grp("calip"); JW = []; add(CAP, T.ell("cl_k", (.032, .022, .032), (0, 0, 0), sBRS, c="noline", seg=16, rings=10), .005); add(CAP, rod("cl_h", V((0, 0, .02)), V((0, 0, .10)), .015, sRED, c="noline"), .005)
for s in (-1, 1):
    e = grp(f"cl_j{s}", par=CAP); pts = [V((s * .29 * math.sin(math.radians(a)), 0, -.17 + .17 * math.cos(math.radians(a)))) for a in range(0, 131, 13)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])): add(e, rod(f"cl_{s}{i}", a, b, .013, sGRY, c="noline"), .005)
    JW.append(e)
CEW, CEH = .46, .60; CE = grp("cert"); pbox(CE, "ce_p", (CEW, .010, CEH), (0, 0, 0), CERTM, ol=.006); SEALZ = -.155; SEALX = .10
SE = grp("seal", (SEALX, -.010, SEALZ), CE)
for s in (-1, 1):
    bm = bmesh.new(); bm.faces.new([bm.verts.new((x, -.004, z)) for x, z in ((s * .005, 0), (s * .055, 0), (s * .085, -.145), (s * .055, -.120), (s * .030, -.155))]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.004); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); add(SE, T.mesh_obj(f"se_r{s}", bm, sBLU, "noline", smooth=False), .004)
bm = bmesh.new(); vs = [bm.verts.new(((.082 if i % 2 else .070) * math.cos(math.tau * i / 36), -.008, (.082 if i % 2 else .070) * math.sin(math.tau * i / 36))) for i in range(36)]; bm.faces.new(vs); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); add(SE, T.mesh_obj("se_d", bm, sRED, "noline", smooth=False), .005)
q = star("se_s", "#ffd23f"); q.parent = SE; q.location = (0, -.024, 0); q.scale = (.040,) * 3; fuse(SE)
CEC = V((.44, -.13, CZ_ + .012)); SPOT = CEC + V((SEALX, SEALZ, 0))
PF = puffs(9); ST = [star(f"st{i}", c) for i, c in enumerate(("#ffd84a", "#ffffff", "#ffd84a", "#fff2a0", "#ffffff", "#ffd84a", "#fff2a0", "#ffd84a"))]

# ================================================================ the unveiling: stage, curtain, pedestal, spotlight
SG = grp("stage"); SGW = grp("sgwall")
def fluted(n, x0, x1, y, z0, z1, m, k=9, amp=.07):
    bm = bmesh.new(); nx = int((x1 - x0) * 44); R = [[bm.verts.new((x0 + (x1 - x0) * i / nx, y + amp * math.sin((x1 - x0) * k * i / nx) * (1 if j else .8), z)) for i in range(nx + 1)] for j, z in enumerate((z1, z0))]
    for i in range(nx): bm.faces.new((R[0][i], R[1][i], R[1][i + 1], R[0][i + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if sum(q.normal.y for q in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    return T.mesh_obj(n, bm, m, "noline")
add(SG, fluted("cur_m", -2.6, 2.6, 1.30, .10, 5.4, sCUR), 0)
for s in (-1, 1): add(SG, fluted(f"cur_s{s}", min(s * .98, s * 2.4), max(s * .98, s * 2.4), .92, .10, 5.4, sRD2, 13, .09), 0); add(SG, torus(f"cur_t{s}", .17, .030, (s * 1.12, .86, 1.45), (.3, 0, 0), sBRS, c="noline", seg=28, rs=8), .005); add(SG, lathe(f"cur_q{s}", [(0, .05), (.035, .03), (.03, 0), (.06, -.20), (0, -.20)], sBRS, "noline", 18), .006).location = (s * .97, .72, 1.40)
for i in range(9): # swags at the top
    x = -1.8 + .45 * i; add(SG, T.ell(f"swg{i}", (.27, .12, .24), (x, .74, 2.78), sRD2, c="noline", seg=24, rings=14), .008); add(SG, T.ell(f"swk{i}", (.05, .05, .07), (x + .225, .66, 2.72), sBRS, c="noline", seg=14, rings=10), .005)
add(SG, box("swb", 5, .30, 1.6, (0, .78, 3.63), sRD2, .01)); add(SG, rod("swr", V((-2.5, .62, 2.88)), V((2.5, .62, 2.88)), .035, sBRS, c="noline"))
add(SG, box("sgf", 5.2, 2.6, .10, (0, .30, .05), sWOD, .02), .01); add(SG, box("sge", 5.2, .06, .13, (0, -1.0, .055), sBRS, .01))
for i in range(11): add(SG, box(f"sgl{i}", .012, 2.56, .006, (-2.0 + .40 * i, .30, .102), sWD2), 0)
for s in (-1, 1): # velvet ropes at the side, big bunches of flowers
    e = lathe(f"stn{s}", [(0, .92), (.03, .91), (.05, .87), (.03, .83), (.022, .82), (.022, .05), (.12, .03), (.12, 0), (0, 0)], sBRS, "noline", 24, smooth=True); add(SG, e).location = (s * 1.02, -.62, .10)
    q = [V((s * (1.02 + .9 * u), -.62 + .3 * u, .90 - .9 * u * (1 - u))) for u in np.linspace(0, 1, 9)]; [add(SG, rod(f"rp{s}{i}", a, b, .026, sVEL, c="noline"), .005) for i, (a, b) in enumerate(zip(q, q[1:]))]
    vx, vy = s * .98, .42; add(SG, lathe(f"vs{s}", [(0, 0), (.10, 0), (.15, .14), (.13, .30), (.08, .38), (.11, .44), (0, .44)], sTEA, "noline", 28, smooth=True), .008).location = (vx, vy, .10)
    for j in range(13): a = j * 2.4; r = .035 * j ** .75; p = V((vx + r * 1.3 * math.cos(a), vy - .05 + r * .8 * math.sin(a), .92 - r * .9 + .02 * (j % 3))); add(SG, T.ell(f"fw{s}{j}", (.062, .062, .055), tuple(p), (sYEL, sCRE, sORG)[j % 3], c="noline", seg=14, rings=10), .006); add(SG, rod(f"fs{s}{j}", V((vx, vy, .50)), p, .010, sGRN, c="noline"), 0)
fuse(SG)
PDZ = .74; PD = grp("ped"); add(PD, lathe("pd_c", [(0, PDZ), (.34, PDZ), (.36, PDZ - .03), (.36, PDZ - .07), (.29, PDZ - .10), (.26, PDZ - .14), (.24, .16), (.28, .12), (.34, .10), (.34, 0), (0, 0)], sVEL, "noline", 40), .010)
for z, r in ((PDZ - .115, .282), (.155, .258)): add(PD, torus(f"pd_r{z}", r, .016, (0, 0, z), (0, 0, 0), sBRS, c="noline", seg=40, rs=8), .004)
for i in range(12): a = math.tau * i / 12; add(PD, rod(f"pd_f{i}", V((.262 * math.cos(a), .262 * math.sin(a), .20)), V((.272 * math.cos(a), .272 * math.sin(a), PDZ - .16)), .016, sBLU, c="noline"), .003)
fuse(PD); SK2 = .86; T2 = tiny_table("tt2", ol=.012); T2.parent = PD; T2.location = (0, 0, PDZ); T2.scale = (SK2,) * 3; T2H = PDZ + .525 * SK2; T2R = .50 * SK2
SPX = grp("spot"); ap, bt = V((.74, -.35, 2.42)), V((.36, 0, .10))     # lamp and pool of light
def cone(n, a, b, ra, rb, m):
    d = (b - a).normalized(); u = d.cross(V((0, 1, 0))).normalized(); w = d.cross(u); bm = bmesh.new(); N = 40; r0 = [bm.verts.new(a + (u * math.cos(math.tau * i / N) + w * math.sin(math.tau * i / N)) * ra) for i in range(N)]; r1 = [bm.verts.new(V((b.x + rb * math.cos(math.tau * i / N + 1.8), b.y + rb * math.sin(math.tau * i / N + 1.8), b.z))) for i in range(N)]
    r1 = [min(r1, key=lambda q: ((q.co - a).normalized() - (v.co + d * .5 + (v.co - a) * 2 - a).normalized()).length) for v in r0]
    for i in range(N):
        fs = []; [fs.append(q) for q in (r0[i], r0[(i + 1) % N], r1[(i + 1) % N], r1[i]) if q not in fs]
        if len(fs) > 2: bm.faces.new(fs)
    return T.mesh_obj(n, bm, m, "noline")
c_ = cone("sp_c", ap, bt, .10, .62, BEAM); c_.parent = SPX; c_.visible_shadow = False
pl = _cyl("sp_p", .62, .004, (bt.x, bt.y, .106), POOL); pl.parent = SPX; pl.visible_shadow = False
LM = grp("sp_l", tuple(ap), SPX); LM.rotation_mode = "QUATERNION"; LM.rotation_quaternion = (ap - bt).to_track_quat("Z", "Y"); add(LM, lathe("sp_b", [(0, .34), (.09, .33), (.13, .26), (.13, .10), (.18, -.03), (.16, -.03), (.10, .06), (0, .06)], sDRK, "noline", 28, smooth=True), .009); add(LM, T.ell("sp_g", (.11, .11, .05), (0, 0, .02), BULB, c="noline", seg=20, rings=10), 0)
# the cloth over the table: one surface that slides off after her hand
class Cloth:
    N = 46
    def __init__(s, name, mat, size=2.0):
        n = s.N; s.L = size; g = np.linspace(-.5, .5, n + 1); a, b = np.meshgrid(g, g); s.a, s.b = a.ravel() * size, b.ravel() * size; me = bpy.data.meshes.new(name)
        me.from_pydata([(0, 0, 0)] * len(s.a), [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]); me.materials.append(mat); me.shade_smooth(); s.o = bpy.data.objects.new(name, me); T.link(s.o, "noline"); s.hl = _hull(s.o, .009, taper=0.0) or s.o.children[0]
    def shape(s, co):
        co = co.astype("f4"); s.o.data.vertices.foreach_set("co", co.ravel()); s.o.data.update(); nn = np.empty(co.size, "f4"); s.o.data.vertex_normals.foreach_get("vector", nn); s.hl.data.vertices.foreach_set("co", co.ravel() + nn * .008); s.hl.data.update()
    def drape(s, c, f):
        r = np.hypot(s.a, s.b) + 1e-6; th = np.arctan2(s.b, s.a); R = T2R + .022; h = np.maximum(0, r - R); k = np.clip(h / .30, 0, 1); rr = np.minimum(r, R) + (.022 + .055 * np.sin(th * 9 + .5) + .02 * np.sin(th * 5)) * k + .03 * np.clip(h / .05, 0, 1)
        z = T2H + .016 - h * .97 + .02 * np.clip(1 - h / .03, 0, 1) * (r > R * .9) * 0; return np.stack([c.x + rr * np.cos(th), c.y + rr * np.sin(th), np.maximum(z, c.z + .02)], 1)
    def hang(s, h, f, wind=0.):
        """hanging from one hand by the middle of the edge a = -L/2"""
        d = s.a + s.L / 2; g = np.hypot(d, s.b * .8); u = s.b / s.L; w = .05 + .15 * np.clip(g / 1.0, 0, 1) ** .7; x = h.x + u * 2 * w + wind * g ** 1.6 + .02 * np.sin(f * .3 + g * 5); y = h.y - .26 * np.clip(g * 2, 0, 1) + .055 * np.sin(u * 24 + .6) * np.clip(g * 3, 0, 1) + .04 * (d / s.L); z = h.z - g * .72; low = np.maximum(0, .125 - z); return np.stack([x + low * .35 * np.sign(u + .01), y - low * .3, np.maximum(z, .125 + .01 * np.sin(u * 30))], 1)
    def show(s, on): s.o.hide_render = s.hl.hide_render = not on
CL = Cloth("clo", sCLO)

# ================================================================ the crowd's stand, and the rolling dust ball
BL = grp("bleach"); RZ1, RZ2, RY1, RY2 = .52, 1.02, .72, 1.34
add(BL, box("bl1", 3.6, .66, RZ1, (0, RY1 + .02, RZ1 / 2), sWOD, .012), .009); add(BL, box("bl2", 3.6, .50, RZ2, (0, RY2 + .10, RZ2 / 2), sWOD, .012), .009)
for y, z in ((RY1 - .32, RZ1), (RY2 - .16, RZ2)): add(BL, box(f"bn{z}", 3.64, .06, .07, (0, y, z - .03), sBRS, .012))
for i in range(7): add(BL, box(f"blp{i}", .40, .03, .32, (-1.35 + .45 * i, RY1 - .32, .24), sTEA, .012), .006)
fuse(BL); PODZ = .24; PO_ = grp("podium"); PO_.location = (.04, -1.10, 0); add(PO_, box("po1", 1.66, 1.20, PODZ, (0, 0, PODZ / 2), sRD2, .02), .010); add(PO_, box("po2", 1.70, 1.24, .05, (0, 0, PODZ - .045), sBRS, .012), .006); fuse(PO_)
DB = grp("dust"); R9 = random.Random(7); mats = (sf("du1", "#a08462"), sf("du2", "#c9a878"), sf("du3", "#7f6a58"))
for i in range(15):
    n = V((R9.gauss(0, 1), R9.gauss(0, 1), R9.gauss(0, 1))).normalized(); o = add(DB, torus(f"du{i}", .155 * R9.uniform(.80, 1.08), .011, (0, 0, 0), (0, 0, 0), mats[i % 3], c="noline", seg=22, rs=6), .004); o.rotation_euler = n.to_track_quat("Z", "Y").to_euler(); o.scale = (1, R9.uniform(.72, 1), 1)
fuse(DB)

# ================================================================ cast
NY = newyorker(); CK_ = local("ck", "#f0862e", "#4a3428", seed=4)
CR_ = [local("c1", "#3fae6a", "#c9612a", 11), local("c2", "#3f74e0", "#2b2430", 12), local("c3", "#e2466a", "#e0b040", 13), local("c4", "#25a5a0", "#7a4a2a", 14), local("c5", "#ffc42e", "#2b2430", 15), local("c6", "#d8463c", "#a9a4b0", 16)]
CROWD = [(CR_[0], -.66, RY1, RZ1), (CK_, 0, RY1, RZ1), (CR_[1], .66, RY1, RZ1), (CR_[2], -.96, RY2, RZ2), (CR_[3], -.33, RY2, RZ2), (CR_[4], .33, RY2, RZ2), (CR_[5], .96, RY2, RZ2)]
POL = {"L": V((.45, .15, -.30)), "R": V((-.45, .15, -.30))}

# ================================================================ shot 1 and 2: the counter
SX, SY = -.66, -.12; KX, KY, KZ = .60, .44, .12
CUP = V((-.02, -.10, CZ_)); WK = Walk([(-2.1, -.30), (-1.3, -.22), (SX, SY)], W_IN, W_OUT, .36)
def entrance(f):
    a = NY; C.ARM_L = .30
    HL, HR = (.225, -.44, .835), (-.225, -.44, .835)
    if f < PUT0:
        wy = -.55 + .25 * ss((f - 500) / 8); WK.go(a, f, yaw_end=78, turn=10, expr="smug" if f < 496 else "smile", armL=HL, armR=HR, head_yaw=wy, head_nod=-.10, look=-1 if wy < -.4 else 0, poles=POL); p = W3(a, (0, -.46, .80 + .010 * math.sin(f * .8))); CU.location = p; CU.rotation_euler = (0, 0, a.yaw); return
    a.at(SX, SY, lerp(78, 48, ss((f - PUT0 - 3) / 9))); u = ss((f - PUT0) / (PUT1 - PUT0)); p0 = V((SX, SY, 0)) + Matrix.Rotation(D2(78), 3, 'Z') @ V((0, -.46, .80)); p = p0.lerp(CUP, u) + V((0, 0, .10 * math.sin(math.pi * u))); yw = lerp(D2(78), 0, u); CU.location = p; CU.rotation_euler = (0, 0, yw)
    rm = Matrix.Rotation(yw, 3, "Z"); hl, hr = p + rm @ V((.225, -.02 - .10 * u, .05)), p + rm @ V((-.235, 0, .05)); rel = ss((f - PUT1 - 1) / 6)
    pres = W3(a, (.10, -.34, 1.00 + .012 * math.sin(f * .35))); hip = W3(a, (-.27, -.05, .74)); hl, hr = hl.lerp(pres, rel), hr.lerp(hip, rel)
    y, n = follow(a, V((KX, KY, 1.28)) if f > 524 else CUP + V((0, 0, .3)), .55); y0, n0 = -.30, -.10; w = ss((f - PUT0) / 6); ex = "smile" if f < 524 else "smug" if f < 536 else "happy"
    a.pose(f, ex, armL=hl, armR=hr, head_yaw=lerp(y0, y, w), head_nod=lerp(n0, n, w), look=lk_(y), lean=.10 * bump(f, PUT1 - 2, 9), bob=-.012 * bump(f, PUT1, 5), poles=POL)
def clerk1(f):
    a = CK_; a.at(KX, KY, -14 if f > 505 else 0, KZ); C.ARM_L = .43; tick = f - MEAS; see = ss((f - 500) / 6)
    # --- small stamp, thump, thump
    tz = min((1 - bump(f, t, 5)) for t in THUMP) if f < 502 else 1; i = 0 if f < (THUMP[0] + THUMP[1]) / 2 else 1; sp = V((.70 - .05 + .09 * i, -.24 - .06 - .03 * i, CZ_ + .018 + .20 * tz)); down = ss((f - 502) / 6); sp = sp.lerp(V((.86, -.08, CZ_ + .002)), down); SMALL.location = sp
    hr = sp + V((0, .02, .175)); hl = V((.80, -.05, CZ_ + .05))
    for t, m in zip(THUMP, PMARK): m.hide_render = f < t
    # --- ruler and calipers
    g = ss((f - 512) / 5); mv = ss((f - 518) / 8); rl0, cl0 = V((.52, -.36, CZ_ + .02)), V((.30, .02, CZ_ + .03)); rl1 = CUP + V((.33, -.06, .004)); cl1 = CUP + V((0, 0, TTOP + .185 + .03 * (1 - ss((f - MEAS) / 5))))
    rp = rl0.lerp(rl1, mv) + V((0, 0, .16 * math.sin(math.pi * mv))); cp = cl0.lerp(cl1, mv) + V((0, 0, .22 * math.sin(math.pi * mv))); op = lerp(.42, .02 + .10 * abs(math.sin((f - MEAS) * .30)) * (1 - ss((f - MEAS - 12) / 4)), ss((f - MEAS + 2) / 5))
    RUL.location = rp; RUL.rotation_euler = (lerp(-math.pi / 2, 0, mv), 0, lerp(.6, 0, mv)); CAP.location = cp; CAP.rotation_euler = (lerp(math.pi / 2 - .05, 0, mv), 0, lerp(.5, 0, mv)); [setattr(e, "rotation_euler", (0, -s * op * .5, 0)) for e, s in zip(JW, (-1, 1))]
    bpy.context.view_layer.update(); gr, gc = RUL.matrix_world @ V((0, -.01, .38)), CAP.matrix_world @ V((0, 0, .10)); hl = hl.lerp(gr, g); hr = hr.lerp(gc, g)
    y, n = follow(a, V((.68, -.25, .8)) if f < 497 else V((SX + .1, SY, 1.15)) if f < 516 else CUP + V((.05, 0, TTOP)), .8); y0, n0 = follow(a, V((.68, -.25, .8)), .8); w = ss((f - 495) / 6); y, n = lerp(y0, y, w), lerp(n0, n, w); n = min(n, .20)
    ex = "bored" if f < 497 else "skeptical" if f < 520 else "confused" if f < 533 else "skeptical" if f < 540 else "shock"
    a.pose(f, ex, armL=hl, armR=hr, look=lk_(y), head_yaw=y, head_nod=n, lean=.06 + .12 * mv, bob=-.02 * sum(bump(f, t, 3) for t in THUMP), head_tilt=.08 * mv * math.sin((f - MEAS) * .25), poles=POL)
def cert_at(f):
    t = (f - SHOW0) / (SHOW1 - SHOW0); u = ss(t * 1.45); ux = ss(t * 1.7 - .7); p = V((lerp(CEC.x, -.02, ux), lerp(CEC.y, -.16, u) - .16 * math.sin(math.pi * u), lerp(CEC.z, 1.545, u))); jump = .03 * bump(f, SLAM + 1, 3) * (f > SLAM); CE.location = p + V((0, 0, .012 * math.sin(f * .16) * u)); CE.rotation_euler = (lerp(-math.pi / 2, .06, u), .02 * math.sin(f * .13) * u, .04 * (1 - u)); bpy.context.view_layer.update(); return u
def patent(f):
    CU.location = CUP + V((0, 0, .05 * math.sin(math.pi * max(0, min(1, (f - SLAM) / 6))))); CU.rotation_euler = (0, 0, 0); u = cert_at(f); SE.scale = (1,) * 3
    for o in kids(SE, []): o.hide_render = f < SLAM
    # --- the huge stamp
    rest = V((1.02, -.10, CZ_)); up = V((.60, .06, 1.52)); s0 = SPOT + V((0, 0, .008))
    p = key(f, ((B0 - 3, V((.62, -.05, 1.18))), (B0 + 6, up))) if f < 553 else up.lerp(s0, min(1, ((f - 552) / (SLAM - 552)) ** 2)) if f < SLAM else key(f, ((LIFTED - 5, s0), (LIFTED, s0 + V((.04, .05, .26))), (LIFTED + 7, V((.98, -.16, CZ_ + .002)))))
    BIG.location = p; BIG.rotation_euler = (.10 * bump(f, 551, 5), .05 * math.sin(f * 1.4) * bump(f, 551, 5), 0); q = bump(f, SLAM, 3); BIG.scale = (1 + .08 * q, 1 + .08 * q, 1 - .14 * q)
    a = CK_; a.at(KX, KY, -8, KZ); C.ARM_L = .41; g = p + V((0, .03, BIGH * .80 * BIG.scale.z)); hl, hr = g + V((.055, 0, 0)), g + V((-.055, .0, .015)); off = ss((f - LIFTED - 6) / 5)
    edge = lambda x, z: CE.matrix_world @ V((x, 0, z)); hl = hl.lerp(W3(a, (.25, -.10, .72)), off); fr = ss((f - LIFTED - 1) / 5); hr = hr.lerp(edge(.225, -.16), fr)
    y, n = follow(a, s0 if f < SHOW0 + 4 else CE.location, .7); n = min(n, .16); big = ss((f - 594) / 5); y = lerp(y, -.12, big); n = lerp(n, 0, big); str_ = bump(f, 551, 6)
    ex = "skeptical" if f < B0 + 2 else "angry" if f < SLAM else "pained" if f < SLAM + 5 else "smug" if f < SHOW0 else "smile" if f < 594 else "grin"
    a.pose(f, ex, armL=hl, armR=hr, look=lk_(y), head_yaw=y, head_nod=n - .14 * str_, lean=.05 - .10 * str_ + .22 * bump(f, SLAM + 1, 7), bob=.03 * str_ - .05 * bump(f, SLAM + 1, 5), head_tilt=.05 * math.sin(f * .12), poles={"L": V((.5, .1, -.1)), "R": V((-.5, .1, -.1)) if f < LIFTED + 3 else V((-.1, -.1, -.5))})
    # --- she: fingers crossed, jump of joy, then holds the other side
    a = NY; hop = .11 * math.sin(math.pi * max(0, min(1, (f - SLAM - 5) / 9))); a.at(SX + .02, SY, 38, hop); C.ARM_L = .30; w = math.sin(f * 1.1); fist = lambda s: W3(a, (s * .07, -.24, .93 + .006 * w)); hi = lambda s: W3(a, (s * .33, -.10, 1.26 + .03 * w)); j = ss((f - SLAM - 1) / 4); hd = ss((f - SHOW1 + 6) / 6)
    hl, hr = fist(1).lerp(hi(1), j), fist(-1).lerp(hi(-1), j); hl = hl.lerp(edge(-.225, -.12), hd); hr = hr.lerp(W3(a, (-.22, -.20, .98 + .035 * math.sin(f * .5))), hd)
    y, n = follow(a, s0 if f < SLAM + 3 else CE.location, .7); n = min(n, .14); y = lerp(y, -.45, max(big, bump(f, SLAM + 9, 9))); n = lerp(n, -.04, big); ex = "nervous" if f < SLAM else "shock" if f < SLAM + 4 else "laugh" if f < SHOW1 else "grin" if f < 600 else "laugh"
    a.pose(f, ex, armL=hl, armR=hr, look=lk_(y), nb=True, head_yaw=y, head_nod=n, bob=-.03 * bump(f, SLAM + 15, 4) - .02 * bump(f, SLAM + 3, 3), head_tilt=.06 * math.sin(f * .3), poles={"L": V((.4, -.1, -.4)), "R": V((-.25, .1, -.5))})
    j2 = max(0, min(1, (f - SLAM) / 8)); PEN.location.z = CZ_ + .09 * math.sin(math.pi * j2); PEN.rotation_euler = (0, .2 * math.sin(math.pi * j2), 0); PH.location.z = CZ_ + .05 * math.sin(math.pi * max(0, min(1, (f - SLAM) / 6)))

# ================================================================ shot 3: the unveiling
PC = V((.36, 0, .10))
def unveil(f):
    PD.location = PC; PD.rotation_euler = (0, 0, 0); a = NY; ex_ = ss((f - WIDE + 3) / 5); a.at(-.55, -.08, lerp(18, 6, ss((f - WHIP) / 8)), .10); C.ARM_L = .31; b = V((PC.x, PC.y, PDZ + .10))
    d0 = PC + V((-T2R - .11, -.02, T2H + .016 - (CL.L / 2 - T2R - .022) * .97)); grab = d0 + V((0, -.03, .05)); tug = .02 * math.sin(max(0, f - 630) * 1.1) * (f < WHIP); ant = grab + V((.05, -.03, -.02)) * bump(f, WHIP - 2, 5) + V((tug, 0, 0)); wide = V((-.935, -.16, 1.36 + .02 * math.sin((f - WIDE) * .4))); u = eo((f - WHIP) / 8, 2.2) if f > WHIP else 0
    hr = ant.lerp(wide, u) + V((0, -.12, .24)) * math.sin(math.pi * u); hl0 = W3(a, (.27, -.12, 1.02 + .02 * math.sin(f * .3))); hl = hl0.lerp(V((-.13, -.12, 1.66 + .02 * math.sin((f - WIDE) * .4))), ss((f - WHIP - 3) / 7))
    y, n = follow(a, PC + V((0, 0, 1.1)), .55); fr = ss((f - 632) / 5) * 1.; y = lerp(-.25 if f < 624 else y, .05, 0); y = lerp(y, .10, ss((f - WIDE + 2) / 5)); n = lerp(n, -.12, ss((f - WIDE + 2) / 5))
    ex = "smug" if f < 632 else "smile" if f < WHIP else "grin" if f < WIDE + 1 else "laugh" if f < 659 else "grin"; sq = bump(f, WHIP - 1, 4)
    a.pose(f, ex, armL=hl, armR=hr, look=lk_(y), nb=True, head_yaw=y, head_nod=n, lean=.04 - .10 * ss((f - WHIP) / 8), bob=-.02 * sq + .015 * abs(math.sin((f - WIDE) * .35)) * (f > WIDE), head_tilt=-.05 + .05 * math.sin(f * .15), poles={"L": V((.3, -.3, -.4)), "R": V((-.3, -.2, -.45))})
    bpy.context.view_layer.update(); h = a.ch.hand_world("R"); D = CL.drape(V((PC.x, PC.y, .10 + 0)), f); D[:, 2] += .10; H_ = CL.hang(h, f, .30 * bump(f, WHIP + 7, 8) + .0); g = np.hypot(CL.a + CL.L / 2, CL.b) / (CL.L * 1.12); t = np.clip(((f - WHIP) / 9 * 1.7 - g * .7), 0, 1) if f > WHIP else np.zeros(len(g)); t = t * t * (3 - 2 * t)
    pull = np.exp(-(g / .10) ** 2) * (1 if f <= WHIP else 0); hv = np.array(h); co = D * (1 - t[:, None]) + H_ * t[:, None]; co[:, 2] += .34 * np.sin(math.pi * t); co = co + (hv - np.array(d0 + V((0, 0, .0)))) [None] * pull[:, None]; CL.shape(co)
    for i, o in enumerate(ST):
        v = (f - WHIP - 5 - (i * 5) % 7) / 17; a_ = i * math.tau / 8 + .3; o.location = PC + V((.62 * math.cos(a_), -.25, 1.02 + .50 * math.sin(a_))) * 1. ; k = .085 * bump(v, .5, .5) * (1 if 0 < v < 1 else 0) if v < 1 else .055 * max(0, math.sin((f + i * 9) * .28)) * (f > 660) * 0; o.scale = (k,) * 3; o.rotation_euler = (0, .5 * v, 0)

# ================================================================ shot 4: nobody
DX, DY = -.36, -.95
def silence(f):
    a = NY; tn = ss((f - TURN) / 6); a.at(DX, DY, lerp(180, 306, tn), PODZ); s = ss((f - SINK0) / (SINK1 - SINK0)); C.ARM_L = .27; w = .02 * math.sin((f - D0) * .4) * (1 - s)
    L = lambda x, y, z: W3(a, (x, y, z)); hl = L(.44, -.05, 1.16 + w).lerp(L(.40, -.10, .82), min(1, s * 2)).lerp(L(.20, -.02, .50), max(0, s * 2 - 1)); hr = L(-.44, -.05, 1.16 + w).lerp(L(-.40, -.10, .82), min(1, s * 2)).lerp(L(-.20, -.02, .50), max(0, s * 2 - 1)); st = math.sin(math.pi * tn)
    a.pose(f, "grin" if f < TURN - 2 else "worried", armL=hl, armR=hr, look=0, nb=False, head_yaw=lerp(.12 * math.sin((f - D0) * .16), .45, tn), head_nod=lerp(-.10, .12, s), lean=.03 * s, bob=0, legs=((.085, 0, .05 * st), (-.085, 0, .05 * max(0, math.sin(2 * math.pi * tn)))), poles={"L": V((.3, -.1, -.4)), "R": V((-.3, -.1, -.4))})
    PD.location = (.40, DY, PODZ); PD.scale = (.86,) * 3; CL.show(False)
    bl = BLINK <= f < BLINK + 7; C.ARM_L = .22
    for i, (c, x, y, z) in enumerate(CROWD):
        c.at(x, y, -x * 14, z); yy, n = follow(c, V((DX, DY, 1.4)), .75); sway = .012 * math.sin(f * .07 + i * 1.9); co = max(bump(f, t, 3) for t in COUGH) if i == 2 else 0; up = ss((f - COUGH[0] + 5) / 4) * (1 - ss((f - COUGH[1] - 6) / 5)) if i == 2 else 0
        al, ar = (.17, -.02, .52), (-.17, -.02, .52)
        if i == 2: ar = tuple(V(ar).lerp(V((-.05, -.29, 1.04)), up))
        if i in (0, 4): al, ar = (-.075, -.17, .74), (.075, -.18, .76)           # folded arms
        if i == 6: ar = (-.23, -.05, .66)
        ex = "pained" if co > .3 else ("neutral", "neutral", "neutral", "bored", "neutral", "bored", "neutral")[i]
        gl = i in (1, 3, 5) and f > COUGH[0] + 1; yy2 = follow(c, V((.66, RY1, RZ1 + 1.1)), .6)[0] if gl else yy; yy = lerp(yy, yy2, ss((f - COUGH[0] - 1) / 5)) if gl else yy
        c.pose(f, ex, armL=al, armR=ar, look=lk_(yy), nb=True, head_yaw=yy, head_nod=n * .8 + .16 * co, lean=.10 * co, bob=.02 * co, head_tilt=sway * 2 + (.07 if i == 3 else 0), breathe=True, poles=POL)
        c.ch.set_face(ex, 1 if bl and co < .3 else 0, lk_(yy))
    u = (f - 668) / 34; x = lerp(1.05, -1.15, u); hop = abs(math.sin(u * math.pi * 3.2)) * .20; DB.location = (x, -1.47, PODZ + .165 + hop); DB.rotation_euler = (.3, (x - 1.15) / .16, 0)
SHOT1 = [CT, FL, FG, CP, PEN, PH, CU]
KICKS += [(THUMP[0], .22), (THUMP[1], .22), (SLAM, 1.0), (COUGH[0], .15)]
def anim(f):
    A, B, Cc, Dd = f < B0, B0 <= f < C0, C0 <= f < D0, f >= D0; fa = lambda: V((0, -.1, 1.1)); fd = lambda: V((0, lerp(.7, -.9, ss((f - TURN + 1) / 6)), 1.4))
    cams(f, [(F0, 0, B0 - 1, (.26, -5.05, 1.74), (.03, 0, 1.28), 45, (.03, -4.72, 1.66), (.0, 0, 1.25), 45, .6, 2.8, fa, .1),
             (B0, 0, C0 - 1, (-.10, -4.55, 2.02), (.02, 0, 1.24), 45.5, (.03, -4.30, 1.92), (-.02, 0, 1.28), 45.5, -.6, 2.8, fa, .15),
             (C0, 0, D0 - 1, (-.20, -4.75, 1.30), (-.05, 0, 1.12), 45, (.06, -4.45, 1.34), (-.05, 0, 1.12), 45, .6, 2.8, fa, .2),
             (D0, 0, F1, (.10, -4.55, 2.28), (0, 1.0, 1.12), 48, (-.04, -4.40, 2.26), (0, 1.0, 1.12), 47.5, -.5, 4.0, fd, .1)])
    off = not (A or B); park(SHOT1, off); park([SMALL, PADK], not A); park([RUL, CAP], not A or f < 0); park([BIG, CE], not B); park([SG, SPX], not Cc); park([PD], A or B); park([BL, PO_, DB], not Dd); park([WALL, BG, FB, CLK, CKM, CKS, CAL, SK, *LP], Cc)
    if Dd: park([FB, *LP], True)
    CL.show(Cc); PD.scale = (1,) * 3
    for o in ST: o.hide_render = not Cc
    for c in CR_: c.hide() if not Dd else None
    if Cc: CK_.hide()
    if A: PEN.location.z = PH.location.z = CZ_; PEN.rotation_euler = (0, 0, 0); clerk1(f); entrance(f)
    elif B: patent(f)
    elif Cc: unveil(f)
    else: silence(f)
    if B and f >= SLAM: pose_puffs(PF, SPOT + V((0, -.02, .05)), .42, (f - SLAM + 1) / 13, .05)
    elif Dd and any(0 <= f - t < 7 for t in COUGH): t = max(t for t in COUGH if f >= t); pose_puffs(PF, V((.56, RY1 - .44, RZ1 + .96)), .11, (f - t + 1) / 9, .03)
    else: pose_puffs(PF, (0, 0, -9), 1, 0)
    for o in PF: o.rotation_euler.z = 0
    for i, e in enumerate(LP): e.rotation_euler = (.02 * math.sin(f * .06 + i), .025 * math.sin(f * .05 + i * 2), 0)
    CKM.rotation_euler = (0, .9 + (f - F0) * .010, 0); CKS.rotation_euler = (0, math.tau / 60 * (f // 6), 0)
    if os.environ.get("COUNT"): print("POLYS", f, sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH" and not o.hide_render), flush=True)
if __name__ == "__main__": run(anim, soft={CL.o, CL.hl})
