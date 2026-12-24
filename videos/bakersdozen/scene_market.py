# "Why is a baker's dozen thirteen?" - medieval market square: the terrified baker, the bailiff with the scales, the honest loaf, the cheating loaf, and everybody points.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _cyl
from sets import COBBLE, OAK as OAKT, TIMBER, SHING, half_timber, stall, barrel, cart, plas

# ================================================================ timing: the only numbers to change when the voice moves
F0, F1 = 80, 352           # on screen 84-348
SHADOW = 82                # the big shadow starts to creep over the wall behind him
SPOT = 111                 # he notices it ("terrified" 112)
CUT2 = 136                 # the square ("In" 138, "medieval England" 142)
PLONK = 172                # the bailiff puts the scales on the counter ("law" 174)
TAPS = (193, 201)          # his finger taps the rim of the weight pan twice ("exactly how")
CUT3 = 187                 # closer: weighing ("exactly" 188)
LOAF = 221                 # honest loaf held up ("loaf" 223)
LOAF_IN = 236              # it lands in the pan ("bread" 237)
WEIGH = 260                # the pans are level ("weigh" 261)
NOD = 264                  # bailiff nods
CUT4 = 280                 # the tiny loaf, his finger on the pan ("Sell one" 282)
TINY = 290                 # tiny loaf in the pan ("that" 290)
LIGHT = 298                # finger slips, the pan shoots up ("too light" 299-307)
CUT5 = 318                 # the whole square ("and you were" 320)
TURN = 319                 # bailiff's slow turn starts
CHEAT = 337                # everybody points ("cheat" 338)

# ================================================================ helpers
def key(f, ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def show(on, *os_):
    for r in os_:
        r = r.ch.root if isinstance(r, Act) else r
        for o in [r, *r.children_recursive]: o.hide_render = not on
def par(root, *os_, ol=0):
    for o in os_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    return root
def sm(n, c, **k): k = {**dict(shade=(.56, .50, .74), lo=0., hi=1.25), **k}; return soft("mk_" + n + c[1:], c, **k)
def reach(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > .02: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
TH = .62                                                    # counter height

# ================================================================ the square
g = T.box("cob", (60, 34, .12), (6, 6, -.06), COBBLE); T.uv_box(g, 1.5); T.box("grass", (160, 120, .1), (20, 84, -.12), tc("#86b55a"), c=FAR)
def bakery():
    """the baker's own house: plaster wall for the shadow, open window upstairs"""
    x0, x1, y = -4.6, .10, 1.9; h1, h2 = 2.62, 4.75; yj = y - .26
    b = MB(); b.box((x1 - x0, .3, h1), ((x0 + x1) / 2, y + .15, h1 / 2)); b.box((x1 - x0 - .3, 4, h2), ((x0 + x1) / 2 - .15, y + 3.0, h2 / 2))
    wx0, wx1, wz0, wz1 = -1.72, -.80, 2.98, 3.93
    b.box((wx0 - x0, .3, h2 - h1), ((x0 + wx0) / 2, yj + .15, (h1 + h2) / 2)); b.box((x1 - wx1, .3, h2 - h1), ((x1 + wx1) / 2, yj + .15, (h1 + h2) / 2))
    b.box((wx1 - wx0, .3, wz0 - h1), ((wx0 + wx1) / 2, yj + .15, (h1 + wz0) / 2)); b.box((wx1 - wx0, .3, h2 - wz1), ((wx0 + wx1) / 2, yj + .15, (h2 + wz1) / 2)); b.box((x1 - x0, .8, .1), ((x0 + x1) / 2, y + .3, h1 + .02))
    b.obj("bk_w", T.toon("mk_plas", "#ffffff", tex=P.plaster("mk_plas", "#a6d8d2", seed=53, patches=1, cracks=3), shadow=(.44, .27, .42)), W, 2.4)
    T.box("bk_in", (1.3, .02, 1.3), (-1.26, y + .95, 3.45), T.flat("mk_dark", "#4a3140"), c="noline")
    t = MB(); f0, f1 = y - .05, yj - .05
    for z in (.12, h1 - .10): t.box((x1 - x0, .14, .2), ((x0 + x1) / 2, f0, z))
    t.box((.10, .34, h1), (x1, y + .13, h1 / 2)); t.box((.10, .34, h2 - h1), (x1, yj + .13, (h1 + h2) / 2)); t.box((x1 - x0 + .1, .22, .24), ((x0 + x1) / 2, f1, h1 + .1)); t.box((x1 - x0 + .1, .16, .2), ((x0 + x1) / 2, f1, h2 - .06))
    for x in (x0 + .1, -2.05, x1 - .10): t.box((.19, .14, h1), (x, f0, h1 / 2)); t.box((.16, .40, .16), (x, y - .13, h1 - .14))
    for x in (x0 + .1, -2.45, wx0 - .10, wx1 + .10, x1 - .10): t.box((.17, .14, h2 - h1), (x, f1, (h1 + h2) / 2))
    t.box((1.25, .24, .13), (-1.26, f1 - .03, wz0 - .05)); t.box((1.1, .15, .12), (-1.26, f1, wz1 + .06)); t.beam((-.62, 2.85), (-.02, 4.6), .15, .1, f1); t.beam((-3.6, 2.85), (-2.55, 4.6), .15, .1, f1)
    for q in (-.55, .55): t.box((.13, .16, 2.05), (-2.95 + q, f0, 1.02))
    t.box((1.25, .16, .15), (-2.95, f0, 2.1)); t.obj("bk_t", TIMBER, W, .8)
    d = T.box("bk_d", (.98, .08, 1.98), (-2.95, y - .03, .99), shut_mat("#d2562f")); uvplane(d)
    s = MB()
    for x in (wx0 - .42, wx1 + .42): s.box((.46, .05, 1.05), (x, f1 - .08, (wz0 + wz1) / 2))
    s.obj("bk_s", shut_mat("#d2562f"), W, "plane")
    r = T.box("bk_r", (x1 - x0 + .5, 4.4, .16), ((x0 + x1) / 2, y + 1.35, h2 + 1.30), SHING[0], rot=(math.radians(40), 0, 0)); T.uv_box(r, 2.0)
    T.box("bk_fb", (1.05, .22, .18), (-1.26, f1 - .20, wz0 - .20), OAKT)
    for i in range(8): T.ell(f"bk_l{i}", (.10, .09, .09), (-1.70 + .125 * i, f1 - .21, wz0 - .07), LEAF[i % 3], c="noline", seg=12, rings=8); T.ell(f"bk_f{i}", (.045,) * 3, (-1.70 + .125 * i, f1 - .29, wz0 - .02 + .03 * (i % 2)), tc(("#ff5a4a", "#ffd23f", "#ff8fb8")[i % 3]), c="noline", seg=10, rings=6)
    # the baker's shop sign: a wooden board with a golden loaf, on an iron arm
    rod("sg_a", (-2.05, y - .1, 2.38), (-2.05, y - .85, 2.38), .022, M["dark"]); T.box("sg_b", (.05, .52, .40), (-2.05, y - .56, 2.08), OAKT)
bakery()
for n in ("bk_w", "bk_r", "bk_t"): bpy.data.objects[n].visible_shadow = False      # the square behind stays in the sun
def pretzel(name, x, y, z, k):
    """the bakers' old shop sign, hanging from the stall"""
    r = _em(name); H_ = [(0, 0, -.62), (.55, 0, -.42), (.90, 0, .12), (.70, 0, .62), (.30, 0, .56), (.02, -.06, .14), (-.24, -.16, -.22), (-.50, -.20, -.66)]
    c = [V((-x, -y * .2 if q == 5 else y, z)) for q, (x, y, z) in enumerate(H_)][:0:-1] + [V(q) for q in H_]; c = [2 * c[0] - c[1], *c, 2 * c[-1] - c[-2]]; pt = []
    for a, b, d, e in zip(c, c[1:], c[2:], c[3:]): pt += [.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3) for t in (0, .25, .5, .75)]
    pt.append(c[-2]); M_ = len(pt) - 1
    bm = bmesh.new(); R = []
    for i, p in enumerate(pt):
        d = (pt[min(M_, i + 1)] - pt[max(0, i - 1)]).normalized(); u = d.cross(V((0, 1, 0))).normalized(); v = d.cross(u); w = .185 - .075 * abs(2 * i / M_ - 1) ** 2; R.append([bm.verts.new(p + (u * math.cos(math.tau * j / 12) + v * math.sin(math.tau * j / 12)) * w) for j in range(12)])
    for p, q in zip(R, R[1:]):
        for j in range(12): bm.faces.new((p[j], p[(j + 1) % 12], q[(j + 1) % 12], q[j]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name + "_m", bm, CRUST, "noline"); par(r, o, ol=.045); r.scale = (k,) * 3; r.location = (x, y, z)
    for sx in (-1, 1): rod(f"{name}_r{sx}", (x + sx * .55 * k, y, z + .55 * k), (x + sx * .55 * k, y, z + .55 * k + .5), .008, M["dark"], c="noline")
pretzel("prz", .22, .72, 1.96, .17)
def tower(x, y):
    ST = T.toon("mk_stone", "#ffffff", tex=P.tiles("mk_stone", "#d9c39c", "#9a8266", 8, bond=.5, seed=23, jit=10)); b = MB(); b.box((2.7, 2.7, 7.4), (0, 0, 3.7)); b.box((3.0, 3.0, .28), (0, 0, 7.4)); b.box((2.95, 2.95, .22), (0, 0, 4.7))
    for sx in (-1, 1): b.box((.34, .34, 7.2), (sx * 1.35, -1.35, 3.6))
    for q in range(5): b.box((.36, .3, .42), (-1.30 + .65 * q, -1.36, 7.72))
    o = b.obj("tw_s", ST, FAR, 1.5); o.location = (x, y, 0); dk = T.flat("mk_dk", "#46395c")
    for sx in (-.52, .52): T.box(f"tw_w{sx}", (.55, .06, 1.15), (x + sx, y - 1.36, 5.75), dk, c=FAR); T.cyl(f"tw_a{sx}", .275, .06, (x + sx, y - 1.36, 6.32), dk, c=FAR, seg=24, rot=(math.pi / 2, 0, 0))
    T.ell("tw_b", (.24, .1, .26), (x, y - 1.42, 4.05), GOLD, c=FAR, seg=16, rings=10)
    T.cyl("tw_r", 2.0, 3.6, (x, y, 9.3), T.toon("mk_slate", "#ffffff", tex=P.tiles("mk_slate", "#4f78b8", "#2f4a7a", 8, bond=.5, seed=31)), c=FAR, seg=4, r2=.05, rot=(0, 0, math.radians(45))); T.ell("tw_k", (.15,) * 3, (x, y, 11.2), GOLD, c=FAR, seg=14, rings=8)
    n = T.box("tw_n", (5.5, 4, 3.6), (x + 4, y + .5, 1.8), ST, c=FAR); r = T.box("tw_nr", (5.6, 3.4, .16), (x + 4, y - .6, 4.6), SHING[1], c=FAR, rot=(math.radians(42), 0, 0))
tower(1.75, 15)
x = -3.0; k = 1
for w_, h in ((3.6, 3.9), (3.4, 3.4), (3.8, 4.1), (3.6, 3.6), (4.0, 4.0)): half_timber(x, x + w_, h, k, c=FAR, y=10.5 + .5 * (k % 2)); x += w_; k += 1
half_timber(4.3, 8.5, 4.4, 8, c=FAR, y=5.6)
for i, (hx, hy, rx, rz, col) in enumerate(((20, 120, 70, 22, "#7fae8c"), (-40, 150, 90, 30, "#8fa9c8"))): T.ell(f"hill{i}", (rx, rx * .8, rz), (hx, hy, -2), tc(col, (.75, .75, .88)), c=FAR, seg=32, rings=16)
for i, a in enumerate(((-6, 90, 32, 5), (17, 100, 41, 6), (30, 110, 26, 6), (6, 105, 53, 5))): cloud(f"cl{i}", *a, 200 + i)
def tent(x, y, R):
    """round market tent: a calm pale background behind the baker"""
    m = sm("tent", "#a9cdf7", shade=(.66, .66, .84)); o = lathe("tn_w", [(R, 0), (R * .97, 2.25), (0, 2.25)], m, FAR, 40, smooth=True); o.location = (x, y, 0)
    o = lathe("tn_r", [(R * 1.12, 2.10), (R * 1.12, 2.22), (R * .55, 3.0), (.05, 3.9), (0, 3.9)], sm("tent2", "#3f7fd0"), FAR, 40, smooth=True); o.location = (x, y, 0); rod("tn_p", (x, y, 3.8), (x, y, 4.35), .03, WOODP, c=FAR); T.ell("tn_k", (.07,) * 3, (x, y, 4.38), GOLD, c=FAR, seg=12, rings=8)
tent(1.45, 4.1, 1.45)
stall("st0", 3.6, 4.6, awn=0); cart("cart0", 3.1, 2.75, c=FAR, yaw=math.radians(-14)); tree("mt0", 3.6, 8.8, 1.9, c=FAR, r=.8, seed=5)
barrel("br0", 1.72, 1.15); barrel("br1", 2.10, 1.45, s_=.9); barrel("br3", -1.95, 1.2)
CABB = tc("#7cc04a"); APP = tc("#e2433a")
for i in range(7): a = i * .9; T.ell(f"ap{i}", (.072,) * 3, (1.72 + .15 * math.cos(a) * (i > 0), 1.15 + .15 * math.sin(a) * (i > 0), .76 + .05 * (i == 0)), APP, seg=14, rings=8)
def bunting(n, a, b, sag, q=13):
    a, b = V(a), V(b); C_ = ("#e2433a", "#ffd23f", "#2f86c9", "#fbf4e4", "#3fa35a"); pt = lambda u: a.lerp(b, u) - V((0, 0, 4 * sag * u * (1 - u)))
    for i in range(q): rod(f"{n}r{i}", pt(i / q), pt((i + 1) / q), .010, M["dark"], c="noline")
    for i in range(q):
        u = (i + .5) / q; bm = bmesh.new(); vs = [bm.verts.new(p) for p in ((-.13, 0, 0), (.13, 0, 0), (0, .02, -.32))]; bm.faces.new(vs); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); o = T.mesh_obj(f"{n}f{i}", bm, tc(C_[i % 5]), W, smooth=False); o.location = pt(u); d = b - a; o.rotation_euler = (0, -math.atan2(d.z, math.hypot(d.x, d.y)), math.atan2(d.y, d.x))
rod("pol0", (2.55, 1.6, 0), (2.55, 1.6, 4.5), .05, TIMBER); bunting("bu0", (.05, 1.55, 4.45), (2.55, 1.6, 4.35), .42, 9); bunting("bu1", (.0, 1.9, 4.6), (4.4, 5.5, 4.5), .7, 13)

# ================================================================ the bread stall
TX0, TX1, TY0, TY1 = -.60, 1.24, -.40, .13
def bread_stall():
    xm, w, ym, d = (TX0 + TX1) / 2, TX1 - TX0, (TY0 + TY1) / 2, TY1 - TY0
    o = T.box("tb_t", (w + .06, d + .04, .07), (xm, ym, TH - .035), OAKT); T.uv_box(o, .8)
    o = T.box("tb_f", (w - .04, .05, TH - .10), (xm, TY0 + .06, (TH - .06) / 2), OAKT); T.uv_box(o, .8)
    for i, x in enumerate((TX0 + .05, TX1 - .05)): T.box(f"tb_l{i}", (.09, .09, TH - .05), (x, TY0 + .03, (TH - .05) / 2), TIMBER); T.box(f"tb_m{i}", (.09, .09, TH - .05), (x, TY1 - .04, (TH - .05) / 2), TIMBER)
    TEAL = sm("teal", "#1f8fa0"); n = 9; bm = bmesh.new(); R = []                    # scalloped cloth over the front edge
    N = 90; x0, x1 = .28, TX1 - .02
    for i in range(N + 1):
        u = i / N; x = lerp(x0, x1, u); s = abs(math.sin(math.pi * n * u)) ** .6; y = TY0 - .030 - .010 * math.sin(math.tau * n * u); R.append([bm.verts.new(p) for p in ((x, TY1 - .02, TH + .006), (x, TY0 - .022, TH + .006), (x, y, TH - .02), (x, y - .006, TH - .13 - .075 * s))])
    for p, q in zip(R, R[1:]):
        for j in range(3): bm.faces.new((p[j], q[j], q[j + 1], p[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.006); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("tb_c", bm, TEAL, "noline"); _hull(o, .006, taper=0)
    # awning on two back posts with braces, so nothing stands in front of the faces
    for i, x in enumerate((TX0 - .10, TX1 + .12)): T.box(f"aw_p{i}", (.09, .09, 2.62), (x, .98, 1.31), TIMBER); rod(f"aw_b{i}", (x, .95, 1.75), (x, .10, 2.30), .030, WOODP)
    aw = T.box("aw", (w + .55, 1.75, .05), (xm, .22, 2.36), M["awn"], rot=(math.radians(15), 0, 0)); uvplane(aw)
    n = 11; cw = (w + .55) / n; yf, zf = .22 - .875 * math.cos(math.radians(15)), 2.36 - .875 * math.sin(math.radians(15))
    for i in range(n):
        bm = bmesh.new(); q = [(-cw / 2, .02), (cw / 2, .02), (cw / 2, -.10)] + [(cw / 2 * math.cos(math.pi * j / 8), -.10 - .07 * math.sin(math.pi * j / 8)) for j in range(1, 8)] + [(-cw / 2, -.10)]
        a = [bm.verts.new((x, 0, z)) for x, z in q]; b = [bm.verts.new((x, .02, z)) for x, z in q]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[j], b[j], b[(j + 1) % len(q)], a[(j + 1) % len(q)])) for j in range(len(q))]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"awv{i}", bm, tc(("#d8323a", "#fbf4e4")[i % 2]), W, smooth=False); o.location = (xm - (w + .55) / 2 + cw * (i + .5), yf - .02, zf)
bread_stall()
SHOW = []
for i, (x, y, z, r) in enumerate(((.62, -.24, 0, .135), (.90, -.25, 0, .130), (1.10, -.03, 0, .125), (.84, -.01, 0, .13), (.77, -.13, .118, .128))): o = loaf(f"sl{i}", r); o.location = (x, y, TH + .012 + z); o.rotation_euler = (0, 0, i * .7 + .2); SHOW.append((o, V(o.location)))
def basket(name, x, y, r, h, loaves):
    m = sm("wick", "#c98a45"); o = lathe(name, [(0, .02), (r * .80, .02), (r * .98, h - .02), (r * 1.03, h), (r * .84, 0), (0, 0)], m, "noline", 32); o.location = (x, y, 0); _hull(o, .007, taper=0)
    for i in range(4): q = torus(f"{name}{i}", r * lerp(.86, 1.02, i / 3), .017, (x, y, h * (.12 + .28 * i)), (0, 0, 0), sm("wick2", "#a86a30"), c="noline", seg=32, rs=8); _hull(q, .004, taper=0)
    for i in range(loaves): a = i * math.tau / 3 + .5; q = loaf(f"{name}l{i}", r * .50); q.location = (x + r * .46 * math.cos(a), y + r * .46 * math.sin(a), h - .07) if i < 3 else (x, y, h + .05); q.rotation_euler = (.12 * math.sin(a), 0, a)
for i, (x, y, z) in enumerate(((-.24, 1.35, .69), (1.13, 1.40, .55))): T.box(f"crt{i}", (.42, .36, z), (x, y, z / 2), OAKT)      # crates for the back row
basket("bs0", .98, -.78, .27, .26, 4)
def crate(name, x, y, rot, col, r, n, pear=False):
    root = _em(name); root.location = (x, y, 0); root.rotation_euler = (0, 0, rot); q = [box(f"{name}b{i}", .52, .03, .085, (0, sy * .18, z), OAK2, .006) for i, (sy, z) in enumerate(((-1, .06), (-1, .17), (1, .06), (1, .17)))] + [box(f"{name}e{i}", .03, .36, .20, (sx * .25, 0, .115), OAK, .006) for i, sx in enumerate((-1, 1))] + [box(f"{name}f", .50, .34, .02, (0, 0, .03), OAK, 0)]
    PR = [(0, 1.62), (.16, 1.60), (.32, 1.48), (.42, 1.28), (.48, 1.05), (.56, .82), (.70, .58), (.87, .32), (.98, .05), (1.0, -.20), (.93, -.48), (.74, -.74), (.42, -.92), (0, -.96)]
    for i in range(n):
        o = lathe(f"{name}v{i}", [(r * u, r * v) for u, v in PR], sm("pear", col), "noline", 24, smooth=True) if pear else T.mesh_obj(f"{name}v{i}", T.bm_sphere(r, 16, 12), sm("veg", col), "noline")
        o.location = (-.17 + .115 * (i % 4) + .03 * (i // 8), (-.08, .08, 0)[i // 4 % 3], .13 + r * (.6 + .9 * (i // 8))); q.append(o)
        if pear: o.rotation_euler = (.30 * math.sin(i * 2.1), .45 * math.cos(i * 1.7), 0); k = rod(f"{name}s{i}", (0, 0, r * 1.5), (r * .16, 0, r * 2.05), r * .10, sm("stem", "#6b4423"), c="noline"); k.parent = o
    par(root, *q, ol=.006)
crate("cr0", -.98, -1.02, .22, "#e2433a", .066, 11); crate("cr1", .52, -1.62, -.18, "#7cc04a", .085, 9)
crate("cr2", -.52, -2.50, .25, "#d3d93f", .062, 9, True); basket("bs1", .98, -2.45, .25, .25, 4); FRONT = [o for o in bpy.data.objects if o.name.startswith(("bs1", "cr2")) and not o.parent]
STR = tc("#f2cf6a"); rs = random.Random(8)
for i in range(46): x, y, a = rs.uniform(-1.9, 2.0), rs.uniform(-3.6, -.75), rs.uniform(0, 3.1); FRONT.append(rod(f"str{i}", (x, y, .008), (x + .11 * math.cos(a), y + .11 * math.sin(a), .010), .006, STR, c="noline"))
def sack(name, x, y, k=1.0, rot=0):
    o = lathe(name, [(0, .50), (.03, .50), (.085, .545), (.095, .53), (.045, .455), (.10, .42), (.185, .32), (.215, .17), (.20, .04), (.15, 0), (0, 0)], sm("sack", "#e6cd9c"), "noline", 30, smooth=True); o.scale = (k, k * .85, k); o.rotation_euler = (0, 0, rot); o.location = (x, y, 0); _hull(o, .007, taper=0); return o
sack("sk0", -.98, -.52, .80); sack("sk1", -1.22, -.30, .92, .8)

# ================================================================ scales, weight, loaves
SK = 1.15; SC = Scales("sc", SK); SPOS = V((-.07, -.08, TH + .008)); STATE = dict(a=0.)
def pan(i):
    """world place of a pan floor for the current pose of the scales"""
    x = (-.30, .30)[i]; a = STATE["a"]; return SC.root.location + Matrix.Rotation(SC.root.rotation_euler.z, 3, "Z") @ (V((x * math.cos(a), -.03, .27 - x * math.sin(a))) * SK)
def tilt(a): STATE["a"] = a; SC.tilt(a)
def weight(name="iw"):
    root = _em(name); a = lathe(name + "_b", [(0, .150), (.030, .150), (.036, .128), (.060, .118), (.088, .100), (.098, .030), (.106, .022), (.106, 0), (0, 0)], IRON, "noline", 32, smooth=False); b = torus(name + "_r", .036, .010, (0, 0, .180), (math.pi / 2, 0, 0), IRON, c="noline", seg=24, rs=8); par(root, a, b, ol=.006); return root
WT = weight(); BIG = loaf("big", .148); WEE = loaf("wee", .072, ol=.0055)

# ================================================================ cast
bk = baker(); bl = bailiff()
w1 = townswoman("w1", "#8a4fb0", "#ffe08a", 6); m1 = townsman("m1", "#e08a2e", "#3f9a55", 4, True); w2 = townswoman("w2", "#2fa08a", "#f7efe0", 11); m2 = townsman("m2", "#4a78c8", "#a8433c", 14); m3 = townsman("m3", "#c9a13a", "#5a5aa8", 17); w3 = townswoman("w3", "#ffb52e", "#e2607a", 21); w4 = townswoman("w4", "#4f9a4a", "#ffd9b0", 23)
for n in ("bk_bcb", "bl_brb", "bl_brf"):                                    # thin bands: the drawn line on both edges would fill them black
    o = bpy.data.objects[n]; [c.objects.unlink(o) for c in list(o.users_collection)]; T.link(o, "noline")
CROWD = (w1, m1, w2, m2, m3, w4)
FING = {a.ch.name: rod(a.ch.name + "_fg", V((0, 0, 0)), V((0, 0, .1)), .0125, T.flat("limb_ink", INK), c="noline") for a in (*CROWD, bl, w3)}
def point_at(a, tgt, k=1.0, s="L", rest=None):
    """straight arm towards a world point; k 0..1 from the resting place"""
    sh = wp(a, (.105 if s == "L" else -.105, 0, .875)); d = (V(tgt) - sh).normalized(); return mix(wp(a, rest or ((.17, -.05, .56) if s == "L" else (-.17, -.05, .56))), sh + d * .385, k)
def finger(a, tgt, on, s="L"):
    o = FING[a.ch.name]; o.hide_render = not on
    if on: h = a.ch.hand_world(s); d = (V(tgt) - h).normalized(); T.stick(o, h, h + d * .085, .0125)
class Hen:
    def __init__(s, name, x, y, z, yaw):
        s.r = _em(name); s.r.location = (x, y, z); s.r.rotation_euler = (0, 0, yaw); wh = sm("hen", "#fff6ea", shade=(.80, .74, .88)); rd = sm("comb", "#e2333f"); yl = sm("beak", "#ffb52e")
        bm = T.bm_sphere(1, 24, 16)
        for v in bm.verts: x_, y_, z_ = v.co; v.co = V((x_ * .095, y_ * .135, z_ * .095 + .13 + .10 * max(0, y_) ** 2 + .02 * max(0, -y_)))
        b = T.mesh_obj(name + "b", bm, wh, "noline"); par(s.r, b, ol=.007); s.h = _em(name + "h"); s.h.parent = s.r; s.h.location = (0, -.09, .19)
        h = T.mesh_obj(name + "hd", T.bm_sphere(1, 20, 14), wh, "noline"); h.scale = (.052, .055, .075); h.location = (0, -.02, .07); q = lathe(name + "bk", [(0, .055), (.020, 0), (0, 0)], yl, "noline", 12); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (0, -.065, .075); c = [T.mesh_obj(f"{name}c{i}", T.bm_sphere(.022, 12, 8), rd, "noline") for i in range(3)]
        for i, o in enumerate(c): o.location = (0, -.045 + .030 * i, .145 + .008 * (i == 1))
        par(s.h, h, q, *c, ol=.005); e = [T.mesh_obj(f"{name}e{i}", T.bm_sphere(.010, 10, 8), INKF, "noline") for i in range(2)]
        for sx, o in zip((-1, 1), e): o.location = (sx * .040, -.050, .090)
        par(s.h, *e); s.w = _em(name + "w"); s.w.parent = s.r; s.w.location = (.088, -.05, .15); w = T.mesh_obj(name + "wg", T.bm_sphere(1, 18, 12), sm("wing", "#f1dcc0", shade=(.78, .70, .84)), "noline"); w.scale = (.022, .085, .050); w.location = (.004, .06, 0); par(s.w, w, ol=.005)
        for sx in (-1, 1): l = rod(f"{name}l{sx}", V((sx * .035, 0, 0)), V((sx * .035, 0, .06)), .008, yl, c="noline"); l.parent = s.r
HEN = Hen("hen", -.20, -1.05, 0, D2(-50)); CH = [Hen(f"ch{i}", x, y, 0, D2(a)) for i, (x, y, a) in enumerate(((.10, -1.20, 40), (.30, -1.02, -30)))]
for c in CH: c.r.scale = (.5,) * 3; [q.data.materials.__setitem__(0, sm("chick", "#ffd84a")) for q in c.r.children_recursive if q.type == "MESH" and q.data.materials and "hen" in q.data.materials[0].name]
SWEAT = []
for i in range(9):
    bm = T.bm_sphere(1, 14, 10)
    for v in bm.verts: q = 1 - max(0, v.co.z) * .85; v.co = V((v.co.x * .019 * q, v.co.y * .019 * q, v.co.z * .032))
    o = T.mesh_obj(f"sw{i}", bm, sm("swt", "#7fd4ff", shade=(.7, .8, .95), gloss=.6), "noline"); _hull(o, .005, taper=0); SWEAT.append(o)
def sweat(f, a, n, per=20, k=1.0):
    """drops spring off the brow and fall"""
    bpy.context.view_layer.update(); c = head(a)
    for i, o in enumerate(SWEAT):
        t = (f + i * per / max(1, n) * 1.0) % per; u = t / per; s = -1 if i % 2 else 1; o.hide_render = i >= n or u < .04; [setattr(q, "hide_render", o.hide_render) for q in o.children]
        o.location = c + V((s * (.215 + .15 * u + .02 * (i % 3)), -.13, .10 + .22 * u - .52 * u * u + .03 * (i % 2))); q = k * min(1, u * 6) * (1 - ss((u - .8) / .2)); o.scale = (max(q, 1e-3),) * 3; o.rotation_euler = (0, -s * (.9 - 1.6 * u), 0)
def shadow_shape():
    """outline of the marching bailiff with his scales: never seen, only its shadow on the plaster"""
    bm = bmesh.new()
    def poly(ps): bm.faces.new([bm.verts.new((x, 0, z)) for x, z in ps])
    def el(cx, cz, rx, rz, n=28, rot=0): poly([(cx + rx * math.cos(t) * math.cos(rot) - rz * math.sin(t) * math.sin(rot), cz + rx * math.cos(t) * math.sin(rot) + rz * math.sin(t) * math.cos(rot)) for t in (math.tau * i / n for i in range(n))])
    def ln(a, b, w): a, b = V((a[0], a[1], 0)), V((b[0], b[1], 0)); d = (b - a).normalized(); q = V((-d.y, d.x, 0)) * w / 2; poly([tuple(p)[:2] for p in (a + q, b + q, b - q, a - q)])
    el(0, 1.15, .235, .22); el(.02, 1.33, .31, .072, rot=.16); el(-.27, 1.50, .035, .17, rot=.45); el(0, .77, .15, .22)
    for s in (-1, 1): ln((s * .06, .60), (s * .10, 0), .045)
    ln((.10, .90), (.36, .98), .04); ln((-.10, .90), (-.22, .72), .04); ln((-.22, .72), (-.08, .66), .04)
    ln((.36, .80), (.36, 1.52), .030); el(.36, 1.54, .035, .035)
    ln((.34 - .19, 1.56), (.57, 1.48), .035)
    for x, z in ((.15, 1.56), (.57, 1.48)): ln((x, z), (x - .12, z - .30), .014); ln((x, z), (x + .12, z - .30), .014); poly([(x - .15, z - .29), (x + .15, z - .29), (x + .08, z - .36), (x - .08, z - .36)])
    o = T.mesh_obj("shp", bm, T.flat("limb_ink", INK), "noline", smooth=False); o.visible_camera = False; return o
SHP = shadow_shape(); SUND = V((.62, .70, -.55)); SUND = SUND / SUND.y
def cast(x, z, k, rot=0):
    """put the shape so that its feet's shadow falls at (x, z) on the plaster wall"""
    dy = 4.3; SHP.location = V((x, 1.9, z)) - SUND * dy; SHP.scale = (k, k, k); SHP.rotation_euler = (0, rot, 0)

# ================================================================ shots
def spring(t, a0, a1, w=.55, d=9.): return a1 if t > 60 else a0 if t <= 0 else a1 + (a0 - a1) * math.exp(-t / d) * math.cos(t * w)
def table_loaves(j=0.0, f=0):
    for i, (o, p) in enumerate(SHOW): o.location = p + V((0, 0, abs(j) * .012 * abs(math.sin(f * 1.9 + i * 1.3))))
def by(a, f, x, y, yaw, e, **k): a.at(x, y, yaw); a.pose(f, e, **k)
def background(f):
    """two people chatting far behind, out of focus"""
    m3.at(1.75, 3.5, -40); m3.pose(f, "smile", armL=(.20, -.18, .70 + .05 * math.sin(f * .2)), head_yaw=-.2, bob=.006 * math.sin(f * .2)); w4.at(2.25, 3.3, 70 - 360); w4.pose(f, "grin", head_tilt=.08 * math.sin(f * .18), armR=(-.18, -.16, .72))
def shot_fear(f):
    background(f); s = ss((f - SPOT + 4) / 7); j = .55 + .45 * s; ch = (1 if f % 2 else -1) * j
    u = max(0, f - SHADOW); x = lerp(-1.75, -.60, eo(u / 34, 1.5)); sun.data.angle = D2(.6); cast(x, .02 + .035 * abs(math.sin(u * .30)), lerp(1.12, 1.24, ss(u / 45)), .03 * math.sin(u * .30))
    bk.at(.40, .28, -4); c = wp(bk, (0, -.265, .745 + .006 * ch)); bk_l = wp(bk, (.120, -.31, .815 + .006 * ch)); bk_r = wp(bk, (-.120, -.31, .815 + .006 * ch))
    lk = -ss((f - SPOT) / 4) + ss((f - SPOT - 14) / 4) if f < CUT2 else 0
    bk.pose(f, "nervous", nb=True, armL=bk_l, armR=bk_r, look=-1 if lk < -.5 else 0, head_yaw=.50 * lk + .018 * ch, head_tilt=.020 * ch + .03, head_nod=.022 * ch + .10 * s, bob=.006 * ch - .035 * s, lean=.02)
    BIG.location = c; BIG.rotation_euler = (.42, .02 * ch, .25); show(True, BIG, SHP); table_loaves(j, f); sweat(f, bk, 6 if s > .5 else 4, 17)
WK = Walk([(-2.15, .36), (-.50, .36)], CUT2 - 14, PLONK - 7)
def shot_arrive(f):
    background(f); k = ss((f - PLONK + 9) / 9); yaw = lerp(90, 40, k); WK.go(bl, f, yaw_end=40, turn=12, expr="smug", armL=None, armR=None); b_ = bl.ch.root.location; yaw = math.degrees(bl.yaw)
    st = max(0, 1 - k); wob = .05 * math.sin(f * .55) * st
    hp = wp(bl, (0, -.37, .56 + .012 * math.sin(f * .55) * st)); r = mix(hp, SPOS, k, .05); SC.root.location = r; SC.root.rotation_euler = (0, 0, lerp(D2(yaw), 0, k)); im = f - PLONK
    tilt(-.42 + wob + (.16 * math.exp(-im / 5) * math.sin(im * 1.1) if im > 0 else 0)); ax = lambda z: r + V((0, 0, z))
    hl, hr = ax(.24) + Matrix.Rotation(bl.yaw, 3, "Z") @ V((.03, .02, 0)), ax(.13) + Matrix.Rotation(bl.yaw, 3, "Z") @ V((-.035, .02, 0))
    ph = WK.dist(f) / (2 * WK.st); lg = [V(q) for q in walk_feet(ph, WK.st, .085)]; m = min(ss((f - WK.f0) / 4), 1 - ss((f - WK.f1) / 4)); lg = [tuple(V(b2).lerp(a2, m)) for a2, b2 in zip(lg, ((.085, 0, 0), (-.085, 0, 0)))]
    bl.pose(f, "smug" if f < PLONK + 3 else "skeptical", legs=lg, armL=hl, armR=hr, bob=.016 * abs(math.sin(ph * math.tau)) * m, lean=.05 * m + .22 * k, head_yaw=-.35 * st + .30 * k * ss((f - PLONK - 2) / 5), look=1 if f > PLONK + 3 else 0)
    if f > PLONK + 3:                                                         # lets go and takes a step back
        q = ss((f - PLONK - 3) / 11); bl.at(lerp(-.50, -.84, q), .30, lerp(40, 28, q)); u = q * 2 * math.pi; lg = ((.085, 0, .035 * max(0, math.sin(u))), (-.085, 0, .035 * max(0, -math.sin(u))))
        bl.pose(f, "skeptical", legs=lg, armL=mix(hl, wp(bl, (.19, -.06, .66)), ss((f - PLONK - 3) / 6)), armR=mix(hr, wp(bl, (-.19, -.06, .66)), ss((f - PLONK - 3) / 6)), lean=.22 * (1 - q), head_yaw=.2, look=1, bob=.01 * math.sin(math.pi * q))
    show(True, SC.root, WT); WT.location = pan(0) + V((0, 0, .008)); ch = 1 if f % 2 else -1; hop = 0 if im < 0 else .045 * abs(math.sin(min(im, 9) / 9 * math.pi)) * (im < 9)
    bk.at(.56, .30, -14); bk.pose(f, "nervous" if f < PLONK else "shock" if f < PLONK + 9 else "nervous", nb=True, armL=(.13, -.20, .90 + .008 * ch), armR=(-.13, -.20, .90 - .008 * ch), look=-1, head_yaw=-.45, head_nod=.012 * ch, bob=.005 * ch + hop - .03, lean=-.10)
    for i, (o, p) in enumerate(SHOW): o.location = p + V((0, 0, .7 * hop * (1 + .3 * (i % 2))))
    by(w1, f, 1.20, .66, -58, "skeptical", look=-1, armL=(.16, -.16, .72), head_tilt=.03 * math.sin(f * .1));
    show(True, w3); w3.at(-1.26, 2.22, 6, 2.42); w3.pose(f, "smile", armL=(.18, -.36, .60), armR=(-.18, -.36, .60), head_nod=.15, head_yaw=.15 * math.sin(f * .06)); sweat(f, bk, 4, 18)
def hen(f, wing=0): HEN.h.rotation_euler = (.25 * abs(math.sin(f * .22)) * (1 - wing), 0, .35 * math.sin(f * .07) * (1 - wing) + .3 * wing); HEN.w.rotation_euler = (0, -1.35 * wing, 1.9 * wing); [setattr(c.h, "rotation_euler", (.9 * max(0, math.sin(f * .24 + 2 * i)) ** 2 * (1 - wing), 0, .2 * math.sin(f * .1 + i))) for i, c in enumerate(CH)]
def shot_weigh(f):
    background(f); SC.root.location = SPOS; SC.root.rotation_euler = (0, 0, 0); show(True, SC.root, WT, BIG); t = f - LOAF_IN; A0 = -.34 - sum(.075 * math.exp(-(f - q) / 3.5) * math.cos((f - q) * .9) for q in TAPS if f >= q)
    if t <= 0: tilt(A0 + .012 * math.sin(f * .3))
    else: e = max(1, WEIGH - LOAF_IN); tilt(-(-A0) * math.exp(-t / (e * .26)) * math.cos(t / e * math.pi * 2.5))
    WT.location = pan(0) + V((0, 0, .008)); P1 = pan(1) + V((0, 0, .008))
    chest = V((.52, -.02, .735)); up = V((.58, -.08, .93)); over = P1 + V((.035, .02, .055)); st = ss((f - CUT3 - 4) / 9)
    if t < 0: p = key(f, [(LOAF - 13, chest), (LOAF, up), (LOAF + 5, up), (LOAF_IN - 5, over), (LOAF_IN, P1)])
    else: p = P1
    BIG.location = p; BIG.rotation_euler = (lerp(.35, 0, ss((f - LOAF - 3) / 8)), 0, .25); go = ss((t - 2) / 8)
    bx = key(f, [(LOAF + 5, .58), (LOAF_IN - 4, .45), (LOAF_IN + 4, .45), (LOAF_IN + 16, .56)]); bk.at(bx, .285, -10); ch = (1 if f % 2 else -1) * (1 - ss((f - WEIGH) / 6))
    gl, gr = BIG.location + V((.120, .075, .07)), BIG.location + V((-.105, .090, .07)); rl, rr = wp(bk, (.10, -.20, .95)), wp(bk, (-.10, -.20, .95)); rel = ss((f - NOD - 3) / 6)
    rl, rr = mix(rl, wp(bk, (.20, -.18, .74)), rel), mix(rr, wp(bk, (-.16, -.22, 1.0)), rel)
    e = "nervous" if f < NOD + 2 else "happy"
    bk.pose(f, e, nb=True, armL=mix(gl, rl, go), armR=mix(gr, rr, go), look=-1 if e == "nervous" else 0, head_yaw=-.30 * (1 - rel), head_nod=.012 * ch + .06 * (1 - rel), bob=.004 * ch + .02 * rel + sum(.05 * math.sin(math.pi * (f - q) / 6) for q in TAPS if 0 < f - q < 6), lean=.16 * (1 - go) * ss((f - LOAF + 10) / 8), head_tilt=.06 * rel)
    bn = ss((f - LOAF_IN - 2) / 9) * (1 - ss((f - NOD + 2) / 6)); nod = math.sin(max(0, min(1, (f - NOD) / 15)) * math.tau) ** 2 if f > NOD else 0
    tp = 1 - ss((f - TAPS[1] - 5) / 11); bl.at(-.83, .27, lerp(26, 38, tp)); chin = wp(bl, (.05, -.255, .93)); hip = wp(bl, (-.19, -.06, .66))
    top = pan(0) + V((-.148, .050, .040)); d_ = (top - wp(bl, (.09, 0, .92))).normalized(); lift = min(1, *(abs(f - q) / 4 for q in TAPS)); hit = top + V((-.070, .030, .012)) + V((-.13, .02, -.05)) * ss(lift); on = ss((f - CUT3 + 4) / 6) * (1 - ss((f - TAPS[1] - 3) / 7)); tph = mix(wp(bl, (.19, -.06, .66)), hit, on)
    bl.pose(f, "skeptical" if f < WEIGH else "neutral" if f < NOD + 4 else "smile", armL=mix(tph, chin, ss((f - LOAF_IN - 3) / 8) * (1 - ss((f - NOD) / 6))), armR=hip, look=1, head_yaw=.22 + .08 * bn, head_nod=.16 * bn + .34 * nod, lean=.16 * bn + .16 * on, bob=-.02 * bn - .012 * nod)
    finger(bl, top, on > .6); reach(bl, f, L=hit) if f in TAPS else None; table_loaves(); sweat(f, bk, 3 if f < WEIGH else 0, 20)
def pan_light(f):
    """0 while he holds it, then the empty side flies up and swings"""
    t = f - LIGHT; return 0.012 * math.sin(f * .9) if t <= 0 else -.74 * (1 - math.exp(-t / 1.6) * math.cos(t * .75)) if t < 4 else -.74 - .16 * math.exp(-(t - 3) / 6.) * math.cos((t - 4) * .62)
def wee_at(f):
    t = f - LIGHT - 2; d = 15; P1 = pan(1) + V((0, 0, .008))
    if t <= 0 or t >= d + 7: return P1, 0
    if t < d: a0 = STATE["a"]; u = t / d; return P1 + V((.0, 0, 4 * .42 * u * (1 - u))) + V((.05, -.24, 0)) * math.sin(math.pi * u), math.tau * u
    u = (t - d) / 7; return P1 + V((0, 0, 4 * .035 * u * (1 - u))), 0
def shot_light(f):
    background(f); SC.root.location = SPOS; SC.root.rotation_euler = (0, 0, 0); show(True, SC.root, WT, WEE); tilt(pan_light(f)); WT.location = pan(0) + V((0, 0, .008)); t = f - LIGHT; P1 = pan(1) + V((0, 0, .008))
    bk.at(.54, .285, -10); j = 1 if f % 2 else -1; rim = SPOS + V((.345, -.0345, .27 * SK)) + V((.150, .055, .062))
    slip = ss(t / 3); up = eo((t) / 5, 2)
    if f < TINY: q = P1 + V((.012, .03, .19)); o = mix(q + V((.05, .05, .02)), P1, ss((f - TINY + 9) / 9)); WEE.location = o; WEE.rotation_euler = (0, 0, .4); hr = o + V((0, .012, .075))
    else: p, r = wee_at(f); WEE.location = p; WEE.rotation_euler = (r, 0, .4); hr = mix(P1 + V((0, .012, .075)), wp(bk, (-.17, -.15, .76)), ss((f - TINY - 2) / 7)) if t < 0 else mix(wp(bk, (-.17, -.15, .76)), wp(bk, (-.27, -.10, 1.10)), up)
    hl = rim + V((0, 0, .003 * j)) if t <= 0 else mix(rim, wp(bk, (.29, -.12, 1.08)), up, .06)
    e = "nervous" if f < TINY + 2 else "smile" if f < LIGHT else "shock"
    bk.pose(f, e, nb=True, armL=hl, armR=hr, look=0 if TINY + 2 <= f < LIGHT else -1, head_yaw=lerp(-.22, .24, ss((f - TINY - 1) / 5)) if t < 0 else lerp(.24, -.25, up), head_nod=.008 * j + (-.08 * up), lean=.12 * (1 - slip) - .06 * up, bob=.003 * j + (.05 * math.sin(math.pi * min(1, t / 7)) if t > 0 else 0), head_tilt=.05 * ss((f - TINY) / 5) * (1 - up))
    table_loaves(); sweat(f, bk, 5, 18)
def shot_cheat(f):
    SC.root.location = SPOS; SC.root.rotation_euler = (0, 0, .75); show(True, SC.root, WT, WEE); tilt(pan_light(f)); WT.location = pan(0) + V((0, 0, .008)); p, r = wee_at(f); WEE.location = p; WEE.rotation_euler = (r, 0, .4)
    c = f - CHEAT; sn = ss((c + 3) / 4); ov = .05 * math.exp(-max(0, c) / 3) * math.sin(max(0, c) * 1.2); j = 1 if f % 2 else -1; sk = ss((c + 1) / 7)
    bk.at(.54, .30, -6); bk.pose(f, "nervous" if c < 0 else "worried" if c < 4 else "pained", nb=True, armL=mix(wp(bk, (.13, -.20, .92)), wp(bk, (.29, -.12, 1.04)), sn), armR=mix(wp(bk, (-.13, -.20, .92)), wp(bk, (-.29, -.12, 1.04)), sn), look=-1 if c < 0 else 0, head_yaw=lerp(-.40, 0, sk) + .010 * j, head_nod=.014 * j + .06 * sk, head_tilt=.10 * sk, bob=.004 * j - .085 * sk, squash=1 - .06 * sk); tgt = V((.54, .22, 1.08))
    tn = ss((f - TURN) / (CHEAT - TURN)); bl.at(-.72, .28, lerp(10, 62, tn)); L = point_at(bl, tgt + V((0, .04, -.02)), sn, "L", (.19, -.06, .66))
    bl.pose(f, "angry", nb=True, armL=L, armR=wp(bl, (-.20, .02, .68)), look=1 if tn > .3 else 0, head_yaw=lerp(-.45, .12, ss((f - TURN + 2) / (CHEAT - TURN - 2))), lean=.10 * sn + ov, bob=.02 * sn * abs(math.sin(c * .4)) * math.exp(-max(0, c) / 10)); finger(bl, tgt, sn > .5)
    C_ = ((m1, -.24, 1.35, 72, "L", "skeptical", "angry", .69), (m2, 1.225, .02, -72, "R", "skeptical", "shock", 0), (w4, 1.13, 1.40, -62, "R", "skeptical", "laugh", .55))
    for i, (a, x, y, yaw, s, e0, e1, z) in enumerate(C_):
        d = ss((c + 3 - (i % 3)) / 4); lk = 1 if yaw > 0 else -1; a.at(x, y, yaw, z); q = V((tgt.x, max(tgt.y, y - .12), tgt.z + (z - .29 if y > 1 else 0))); P_ = point_at(a, q, d, s); a.pose(f, e0 if d < .3 else e1, **{"arm" + s: P_}, look=lk, head_yaw=lk * -.18, lean=.10 * d + ov, bob=.022 * abs(math.sin(max(0, c) * .42 + i)) * d, head_tilt=.04 * math.sin(f * .2 + i)); finger(a, q, d > .5, s)
    hen(f, ss((c + 1) / 5)); table_loaves(); sweat(f, bk, 7, 16)

# ================================================================ cameras
CAMS = [(F0, 0, CUT2, (.03, -4.25, 1.22), (.05, .3, 1.14), 38, (.10, -3.90, 1.18), (.09, .3, 1.11), 38, -.5, 4.0, V((.4, .1, 1.1)), .2),
        (CUT2, 0, CUT3, (.45, -7.7, 1.30), (.10, .3, 1.80), 38, (.30, -7.1, 1.28), (.15, .3, 1.66), 38, .4, 4.0, V((0, .1, 1.1)), .2),
        (CUT3, 0, CUT4, (-.16, -5.95, 1.42), (-.12, .1, 1.17), 38, (-.11, -5.70, 1.36), (-.115, .1, 1.16), 38, -.4, 3.6, V((.2, -.05, 1.0)), .2),
        (CUT4, 0, CUT5, (.32, -4.30, 1.26), (.19, .1, 1.10), 38, (.24, -4.02, 1.24), (.18, .1, 1.12), 38, .5, 3.6, V((.2, -.05, 1.0)), .2),
        (CUT5, 0, F1, (.25, -7.2, 1.30), (.25, .3, 1.50), 38, (.27, -6.85, 1.28), (.26, .3, 1.47), 38, -.4, 4.5, V((.3, .1, 1.1)), .3)]
KICKS += [(PLONK, .7), (LIGHT + 1, .55), (CHEAT, 1.1)]
def anim(f):
    sun.data.angle = D2(2)
    cams(f, CAMS); show(False, SC.root, WT, BIG, WEE, SHP, bl, *CROWD, w3, *FING.values(), *SWEAT); show(True, bk); s = sum(f >= c for c in (CUT2, CUT3, CUT4, CUT5))
    vis = {0: (), 1: (bl, w1), 2: (bl, ), 3: (), 4: (bl, m1, m2, w4)}[s]; show(True, *vis)
    hen(f) if s < 4 else None; show(s not in (0, 3), HEN.r, *(c.r for c in CH), bpy.data.objects["cr1"]); show(s in (1, 4), *FRONT); show(s == 4, *(bpy.data.objects[f"crt{i}"] for i in (0, 1))); (shot_fear, shot_arrive, shot_weigh, shot_light, shot_cheat)[s](f)
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), len(bpy.data.objects))
    sc.eevee.shadow_pool_size = "128"
    run(anim, soft={SHP, *SWEAT, *FING.values()})
