# "Why are tennis balls yellow?" - about 1900: a garden party with a grass court. "For about a hundred years, tennis balls were white or black. The players could see them just fine."
# Shot 1: two gentlemen rally with a white ball, one catches it, the camera pushes in, white and black ball are held up side by side over the net.
# Shot 2: he returns ball after ball, first following it with his eyes, then with his nose in a tea cup, then without looking at all.
# Rally frame: a = along the rally (+ = towards the right hand player), b = along the net (- = towards us). The net stands at a = 0. W3(a, b, z) gives the world point.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _add, _cyl

# ================================================================ timing: the only numbers to change when the voice moves (TIMING.md)
F0, F1 = 108, 268                         # on screen 112-264
HIT_R0, HIT_L1, HIT_R1 = 107, 126, 145    # rackets: "hundred" 128, "tennis balls" 155-161
CATCH = 164                               # he plucks it out of the air
WHITE = 177                               # "white" 179: the ball is held up
BLACK = 192                               # "black" 194: the other one joins it
CUT = 206                                 # "The players" 208
HIT1 = 217                                # follows it with his eyes, "players" 211
HIT2 = 243                                # "fine" 245: nose in the tea cup
HIT3 = 260                                # smiles at us, does not look at all
FL = 12                                   # frames from racket to bounce; the rest is bounce to racket

def k1(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: return lerp(a[1], b[1], e((f - a[0]) / (b[0] - a[0])))
    return ks[-1][1]
def lin(t): return max(0.0, min(1.0, t))
KM = 1.15                                 # the players are 15 % bigger than the stock figure
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ (V(p) * KM)
_wf = J.walk_feet; J.walk_feet = lambda ph, st, lift: _wf(ph, st / KM, lift)
class Man(Act):
    def __init__(s, a): s.__dict__.update(a.__dict__); s.ch.root.scale = (KM,) * 3
    def loc(s, p): return tuple(V(super().loc(p)) / KM)
def grip(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > .015: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def hide(os_, on=True):
    for o in os_:
        for q in [o, *o.children_recursive]: q.hide_render = on
PHI = D2(18); U = V((math.cos(PHI), math.sin(PHI), 0)); N_ = V((-math.sin(PHI), math.cos(PHI), 0))
def W3(a, b, z=0.0): return U * a + N_ * b + V((0, 0, z))

# ================================================================ lawn, court, garden, mansion
GR1 = T.toon("tg_g1", "#ffffff", tex=P.plaster("tg_g1", "#7fcf4a", seed=71, cracks=0, patches=0), shadow=(.45, .60, .72)); GR2 = T.toon("tg_g2", "#ffffff", tex=P.plaster("tg_g2", "#62b83e", seed=72, cracks=0, patches=0), shadow=(.45, .60, .72))
CHALK = T.toon("tg_chalk", "#ffffff", shadow=(.70, .74, .94), ao=False, grad=0, emit=.25); CLOUDM = T.toon("tg_cloud", "#ffffff", shadow=(.80, .86, 1.0), soft=.25, ao=False, grad=0, emit=.25); HEDGE = T.toon("tg_hedge", "#ffffff", tex=P.leaves("tg_hedge", "#3f8f3f", seed=81), shadow=(.40, .50, .72)); GRAVEL = T.toon("tg_grav", "#ffffff", tex=P.plaster("tg_grav", "#f0d9a4", seed=33, cracks=0, patches=0), shadow=(.70, .60, .74))
STONE = T.toon("tg_stone", "#ffffff", tex=P.plaster("tg_stone", "#f6e3b8", seed=12, cracks=1, patches=0), shadow=(.66, .58, .78)); STONE2 = T.toon("tg_stone2", "#fffaf0", shadow=(.70, .66, .86)); SLATE = T.toon("tg_slate", "#ffffff", tex=P.tiles("tg_slate", "#5f7fb4", "#3b4f7c", 8, bond=.5, seed=9)); CHIM = T.toon("tg_chim", "#c9674a")
BRICKW = T.toon("tg_brick", "#ffffff", tex=P.brick("tg_brick", "#d9735a", "#b55a48", seed=5), shadow=(.60, .48, .70)); WHITEP = T.toon("tg_whitep", "#ffffff", shadow=(.74, .74, .94)); PORC = soft("tg_porc", "#ffffff", shade=(.78, .80, .96), lo=0., hi=1.2, gloss=.4); BLUEP = soft("tg_bluep", "#3f7fd8", shade=(.60, .60, .82), lo=0., hi=1.2); TEA = T.flat("tg_tea", "#b9622a"); SILV = soft("tg_silv", "#d5d9e6", shade=(.58, .60, .80), lo=0., hi=1.2, gloss=.7)
def gquad(name, pts, mats, c="noline", z=0.0):
    bm = bmesh.new()
    for q, mi in pts: bm.faces.new([bm.verts.new((p.x, p.y, z)) for p in q]).material_index = mi
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mats, c, smooth=False); T.uv_box(o, 2.6); return o
def scatter(rr, n, x0, x1, y0, y1, keep):
    out = []
    while len(out) < n:
        x, y = rr.uniform(x0, x1), rr.uniform(y0, y1)
        if keep(x, y): out.append((x, y))
    return out
def tufts(name, pts, mat, rr, h=.13):
    bm = bmesh.new()
    for x, y in pts:
        s = rr.uniform(.7, 1.25)
        for k in range(5):
            a = (k - 2) * .34 + rr.uniform(-.08, .08); H = h * s * (1 - .10 * abs(k - 2)); w = .015 * s; c = V((x + (k - 2) * .016, y + rr.uniform(-.012, .012), 0)); t = c + V((math.sin(a) * H, -.02, math.cos(a) * H))
            bm.faces.new([bm.verts.new(q) for q in (c + V((-w, 0, 0)), c + V((w, 0, 0)), t)])
    o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.visible_shadow = False; return o
def flowers(name, pts, col, rr, z0=0.0, big=1.0):
    p, c, s = bmesh.new(), bmesh.new(), bmesh.new()
    for x, y in pts:
        h = z0 + rr.uniform(.07, .16) * big; r = rr.uniform(.030, .044) * big; a0 = rr.uniform(0, 2); n = V((0, -.62, .78)); u = V((1, 0, 0)); v = n.cross(u); q = V((x, y, h))
        for k in range(5): a = a0 + math.tau * k / 5; m = q + (u * math.cos(a) + v * math.sin(a)) * r * .8; p.faces.new([p.verts.new(m + (u * math.cos(b) + v * math.sin(b)) * r * .62) for b in [math.tau * i / 8 for i in range(8)]])
        c.faces.new([c.verts.new(q + n * .006 + (u * math.cos(b) + v * math.sin(b)) * r * .52) for b in [math.tau * i / 10 for i in range(10)]]); s.faces.new([s.verts.new(z) for z in (V((x - .006, y + .004, z0)), V((x + .006, y + .004, z0)), q + V((.004, .004, 0)), q + V((-.004, .004, 0)))])
    for bm, m, t in ((p, T.toon("tg_fl" + col[1:], col, ao=False), "p"), (c, T.toon("tg_flc", "#ffd23f" if col != "#ffd23f" else "#ff8a2b", ao=False), "c"), (s, T.toon("tg_stem", "#4f9a3a", ao=False), "s")): o = T.mesh_obj(name + t, bm, m, "noline", smooth=False); o.visible_shadow = False
def mansion(cx, y, w=10.4, h=4.3):
    """cream country house: wings, portico with columns, slate roof, chimneys. Front at y, faces us"""
    g, r, f, gl, ch, gd = MB(), MB(), MB(), MB(), MB(), MB(); g.box((w, 4, h), (cx, y + 2, h / 2)); g.box((3.4, 4.6, h + .5), (cx, y + 1.7, (h + .5) / 2))
    for z, d in ((.25, .16), (h * .50, .14), (h - .06, .34)): f.box((w + d, .3, .16), (cx, y, z))
    f.box((3.7, .36, .20), (cx, y - .62, h + .5)); g.tri([(cx - 1.9, h + .6), (cx + 1.9, h + .6), (cx, h + 1.65)], y - .70, y + 2)
    f.beam((cx - 2.0, h + .60), (cx, h + 1.72), .16, .30, y - .72); f.beam((cx + 2.0, h + .60), (cx, h + 1.72), .16, .30, y - .72); f.box((4.0, .5, .16), (cx, y - .72, h + .58))
    for i in range(4): x = cx - 1.35 + .90 * i; T.cyl(f"mcol{i}", .15, h * .98, (x, y - 1.25, h * .49 + .2), STONE2, seg=18); f.box((.42, .42, .16), (x, y - 1.25, .28)); f.box((.42, .42, .14), (x, y - 1.25, h * .98 + .22))
    f.box((3.6, 1.7, .22), (cx, y - 1.0, .10)); f.box((3.6, 1.1, .30), (cx, y - 1.0, h + .43))
    for s in (-1, 1):
        for i in range(3):
            x = cx + s * (2.35 + 1.12 * i)
            for z, wh in ((h * .27, 1.15), (h * .74, 1.05)): window3d(f, gl, x, y, z, .62, wh, 1, hood=z < h * .5, sill=True, ft=.09)
    for z in (h * .30, h * .76):
        for x in (-.90, .0, .90):
            if z < h * .5 and x == 0: gd.box((.72, .05, 1.9), (cx, y - .62, 1.15)); f.box((.95, .14, .12), (cx, y - .66, 2.15))
            else: window3d(f, gl, cx + x, y - .6, z, .44, 1.05, 1, hood=False, sill=True, ft=.08)
    bm = bmesh.new(); a, b, d = w / 2 + .25, 4.3, .9                                                                 # hipped roof
    v = [bm.verts.new(p) for p in ((cx - a, y - .2, h), (cx + a, y - .2, h), (cx + a, y + b, h), (cx - a, y + b, h), (cx - a + 1.3, y + 1.9, h + 1.35), (cx + a - 1.3, y + 1.9, h + 1.35))]
    for q in ((0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)): bm.faces.new([v[i] for i in q])
    o = T.mesh_obj("mroof", bm, SLATE, W, smooth=False); T.uv_box(o, 2.0)
    for x in (-3.9, -2.4, 2.4, 3.9): ch.box((.46, .46, 1.5), (cx + x, y + 1.9, h + 1.5)); f.box((.58, .58, .14), (cx + x, y + 1.9, h + 2.24))
    g.obj("mw", BRICKW, W, 2.4); f.obj("mf", STONE2, W, 1.0); gl.obj("mgl", glass_mat("blue", (2, 3), 0), W, "plane"); ch.obj("mch", CHIM, W, 1.0); gd.obj("mdoor", T.toon("tg_door", "#2f7d6b"), W, 1.0)
def hedge(name, x0, x1, y, h, d=.5, c=W):
    bm = T.bm_box(x1 - x0, d, h); bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if abs(e.verts[0].co.x - e.verts[1].co.x) > .5], cuts=int((x1 - x0) / .22)); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > 1], offset=.09, segments=2, affect="EDGES", profile=.5)
    rr = random.Random(int(x0 * 7 + 90)); ph = rr.uniform(0, 6)
    for v in bm.verts: q = .025 * math.sin(v.co.x * 7 + ph) + .018 * math.sin(v.co.x * 13 + 2 * ph); v.co.z += q if v.co.z > 0 else 0; v.co.y += .6 * q
    o = T.mesh_obj(name, bm, HEDGE, c); o.location = ((x0 + x1) / 2, y, h / 2); T.uv_box(o, 1.1); return o
def brolly(name, R, cols, pole=1.0, h=.30, n=8, c="noline", ol=.008, r=.014):
    """parasol: root at the hand / foot of the pole, canopy on top at z = pole"""
    root = _em(name); bm = bmesh.new(); m = 6; seg = n * m; mats = [soft("br" + q[1:], q, shade=(.72, .64, .82), lo=0., hi=1.2) for q in cols]; G = []
    for j in range(8):
        t = j / 7
        G.append([bm.verts.new((R * math.sin(t * 1.35) / math.sin(1.35) * math.cos(math.tau * i / seg), R * math.sin(t * 1.35) / math.sin(1.35) * math.sin(math.tau * i / seg), h * (math.cos(t * 1.35) - math.cos(1.35)) / (1 - math.cos(1.35)) - .055 * R * t ** 4 * (1 - abs(2 * ((i % m) / m) - 1)) * -1 * 1.6)) for i in range(seg)])
    for p, q in zip(G, G[1:]):
        for i in range(seg): f = bm.faces.new((p[i], p[(i + 1) % seg], q[(i + 1) % seg], q[i])); f.material_index = (i // m) % len(cols)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    k = T.mesh_obj(name + "_c", bm, mats, c); k.location = (0, 0, pole - h); k.parent = root; _hull(k, ol, taper=0.0)
    s = rod(name + "_p", V((0, 0, -.04)), V((0, 0, pole + .05)), r, WOODP, c="noline"); s.parent = root; _hull(s, ol * .6, taper=0.0); q = T.ell(name + "_k", (r * 1.7,) * 3, (0, 0, pole + .05), GOLD, c="noline", seg=12, rings=8); q.parent = root; return root
def cup(name="cup", k=1.0, saucer=True):
    """tea cup, root in the middle of its bottom, handle to +x"""
    root = _em(name); P_ = [(lathe(name + "_b", [(0, 0), (.026, 0), (.028, .008), (.050, .030), (.060, .070), (.054, .070), (.044, .032), (0, .012)], PORC, "noline", 30, smooth=True), .0045), (lathe(name + "_r", [(.0565, .052), (.0605, .054), (.0620, .061), (.0590, .063)], BLUEP, "noline", 30), 0), (_cyl(name + "_t", .051, .003, (0, 0, .058), TEA), 0), (torus(name + "_h", .022, .0065, (.066, 0, .040), (math.pi / 2, 0, 0), PORC, c="noline", seg=20, rs=8), .003)]
    if saucer: P_.append((lathe(name + "_s", [(0, -.002), (.04, -.002), (.092, .014), (.092, .008), (.04, -.010), (0, -.010)], PORC, "noline", 32, smooth=True), .004))
    for o, ol in P_: o.parent = root; _hull(o, ol, taper=0.0) if ol else None
    root.scale = (k,) * 3; return root
def teatable(name, x, y, r=.52):
    """round table with a long white cloth: tea pot, tiered cake stand, cups, strawberry bowl"""
    root = _em(name); root.location = (x, y, 0); bm = bmesh.new(); n = 72; R_ = []; H = .62; P_ = []
    for t, z, rr_ in ((0, H, r), (.12, H - .03, r * 1.02), (.5, H * .55, r * 1.05), (1, .06, r * 1.14)): R_.append([bm.verts.new((rr_ * (1 + .055 * t * math.sin(12 * math.tau * i / n)) * math.cos(math.tau * i / n), rr_ * (1 + .055 * t * math.sin(12 * math.tau * i / n)) * math.sin(math.tau * i / n), z)) for i in range(n)])
    bm.faces.new(R_[0])
    for p, q in zip(R_, R_[1:]):
        for i in range(n): bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); P_.append((T.mesh_obj(name + "_c", bm, soft("tg_cloth", "#6fb4f2", shade=(.66, .66, .88), lo=0., hi=1.2), "noline"), .009))
    P_.append((lathe(name + "_pot", [(0, .20), (.018, .20), (.020, .18), (.05, .165), (.09, .12), (.10, .075), (.075, .02), (.05, 0), (0, 0)], BLUEP, "noline", 30, smooth=True), .006)); P_[-1][0].location = (-.24, -.12, H)
    s = rod(name + "_sp", V((-.33, -.12, H + .06)), V((-.41, -.12, H + .15)), .014, BLUEP, c="noline"); P_.append((s, .005)); P_.append((torus(name + "_ph", .045, .011, (-.135, -.12, H + .09), (math.pi / 2, 0, 0), BLUEP, c="noline", seg=20, rs=8), .005))
    P_.append((_cyl(name + "_st", .010, .44, (.10, 0, H + .22), GOLD), .003))
    for j, (z, q) in enumerate(((.05, .19), (.21, .14), (.36, .09))):
        P_.append((_cyl(f"{name}_t{j}", q, .014, (.10, 0, H + z), PORC), .004))
        for i in range((8, 6, 3)[j]): a = math.tau * i / (8, 6, 3)[j]; k = T.ell(f"{name}_ck{j}{i}", (.034, .034, .036), (.10 + q * .72 * math.cos(a), q * .72 * math.sin(a), H + z + .035), soft(("tg_ckp", "tg_cky", "tg_ckr")[(i + j) % 3], ("#ff8fb4", "#ffd44a", "#f04a4a")[(i + j) % 3], gloss=.3), c="noline", seg=14, rings=8); P_.append((k, .004))
    for i, (cx, cy) in enumerate(((-.05, -.34), (.34, -.20))): q = cup(f"{name}_cup{i}", 1.05); q.parent = root; q.location = (cx, cy, H + .012); q.rotation_euler = (0, 0, i * 2.0 - 1)
    for o, ol in P_: o.parent = root; _hull(o, ol, taper=0.0)
    return root
def bunting(name, a, b, sag, n, cols):
    a, b = V(a), V(b); pt = lambda u: a.lerp(b, u) - V((0, 0, sag * 4 * u * (1 - u)))
    for i in range(16): rod(f"{name}s{i}", pt(i / 16), pt((i + 1) / 16), .010, WHITEP, c="noline")
    for i in range(n):
        p, q = pt((i + .12) / n), pt((i + .88) / n); bm = bmesh.new(); bm.faces.new([bm.verts.new(z) for z in (p, q, (p + q) / 2 - V((0, .02, .30)))]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.01); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj(f"{name}f{i}", bm, tc(cols[i % len(cols)], (.68, .60, .80)), W, smooth=False)
def set_():
    T.box("under", (300, 200, .1), (0, 80, -.08), tc("#74c446"), c=FAR); st = .62; S = []
    for i in range(-16, 17): S.append(([W3(i * st, -4.5), W3((i + 1) * st, -4.5), W3((i + 1) * st, 5.2), W3(i * st, 5.2)], i % 2))
    gquad("lawn", S, [GR1, GR2]); T.box("lawn2", (60, 11, .02), (0, 10.4, -.016), GR1, c="noline")
    ln = lambda a0, b0, a1, b1, w=.036: (([W3(a0 - w, b0), W3(a0 + w, b0), W3(a1 + w, b1), W3(a1 - w, b1)] if abs(a1 - a0) < .01 else [W3(a0, b0 - w), W3(a1, b0 - w), W3(a1, b0 + w), W3(a0, b0 + w)]), 0)
    gquad("chalk", [ln(-1.75, -1.25, -1.75, 1.75), ln(1.75, -1.25, 1.75, 1.75), ln(-1.79, -1.25, 1.79, -1.25), ln(-1.79, 1.75, 1.79, 1.75)], [CHALK], z=.004); gquad("chalk2", [ln(-1.15, -1.21, -1.15, 1.71), ln(1.15, -1.21, 1.15, 1.71)], [CHALK], z=.0045); gquad("chalk3", [ln(-1.114, .25, 1.114, .25)], [CHALK], z=.004)
    nt = net("nt", w=3.1, h=.74); nt.location = W3(0, .45); nt.rotation_euler = (0, 0, PHI + math.pi / 2)
    mansion(.3, 17.0)
    gquad("drive", [([V((-1.2, 5.6, 0)), V((1.5, 5.6, 0)), V((2.4, 16, 0)), V((-1.8, 16, 0))], 0)], [GRAVEL], z=.006)
    hedge("he0", -8.0, -1.25, 5.3, .95); hedge("he1", 1.55, 8.5, 5.3, .95)
    for i, (x, y) in enumerate(((-1.25, 5.25), (1.55, 5.25), (-2.3, 9.8), (2.9, 9.8))):                                     # clipped trees in tubs
        T.box(f"tub{i}", (.46, .46, .42), (x, y - .1, .21), tc("#3f8f9a"), c=W); T.cyl(f"tubt{i}", .05, .7, (x, y - .1, .70), BARK, seg=10); blob(f"tubb{i}", (.40, .40, .40), (x, y - .1, 1.25), HEDGE, W, 50 + i, 22, 14); blob(f"tubc{i}", (.25, .25, .25), (x, y - .1, 1.80), HEDGE, W, 60 + i, 18, 12)
    for i, (x, y, h, r) in enumerate(((-6.4, 8.8, 2.0, 1.45), (5.3, 8.9, 2.1, 1.4), (-8.7, 12.5, 2.6, 2.1), (8.3, 13, 2.6, 1.9), (-11.6, 18, 3.2, 2.7), (9.8, 18.5, 3.2, 2.5), (-5.2, 27, 2.4, 2.3), (6.4, 27, 2.4, 2.4), (1.0, 28, 2.2, 2.2))): tree(f"tr{i}", x, y, h, W if y < 9 else FAR, r, i, low=y > 9)
    for i, (x, y, rx, rz, col) in enumerate(((-22, 46, 22, 7, "#6db36a"), (22, 50, 26, 8, "#7fb6a4"))): T.ell(f"hill{i}", (rx, 9, rz), (x, y, 0), tc(col), c=FAR, seg=40, rings=18)
    for i, a in enumerate(((-24, 110, 30, 6), (7, 120, 37, 7), (28, 112, 28, 6), (-46, 116, 36, 8), (56, 118, 36, 9))): cloud(f"cl{i}", *a, 310 + i)
    for o in bpy.data.objects:
        if o.name.startswith("cl") and o.type == "MESH" and o.data.materials and o.data.materials[0].name == "cloud": o.data.materials[0] = CLOUDM
    for i, x in enumerate((-3.1, 0.15, 3.4)): T.cyl(f"bp{i}", .035, 2.75, (x, 4.6, 1.37), WHITEP, seg=12); T.ell(f"bk{i}", (.07,) * 3, (x, 4.6, 2.80), GOLD, c=W, seg=14, rings=8)
    BC = ("#f0506a", "#ffffff", "#3f8fe0", "#ffd23f"); bunting("ba", (-3.1, 4.6, 2.70), (.15, 4.6, 2.70), .40, 9, BC); bunting("bb", (.15, 4.6, 2.70), (3.4, 4.6, 2.70), .40, 9, BC)
    rr = random.Random(9); court = lambda x, y: abs((V((x, y, 0))).dot(U)) < 1.95 and -1.4 < V((x, y, 0)).dot(N_) < 1.95
    tufts("tf0", scatter(rr, 90, -3.6, 3.6, -3.2, 4.8, lambda x, y: not court(x, y)), T.toon("tg_tf0", "#4fa336", ao=False), rr); tufts("tf1", scatter(rr, 70, -3.6, 3.6, -3.2, 4.8, lambda x, y: not court(x, y)), T.toon("tg_tf1", "#a9e060", ao=False), rr, .10)
    for i, (col, n) in enumerate((("#ff5f7e", 16), ("#ffffff", 22), ("#ffd23f", 16), ("#b06be0", 12))): flowers(f"fl{i}", scatter(rr, n, -3.4, 3.4, -3.0, 4.4, lambda x, y: not court(x, y)), col, rr)
    for i, (col, n) in enumerate((("#ff5f9e", 34), ("#fff2f6", 26), ("#ff8a3f", 20))): flowers(f"ro{i}", [(x, y - .36) for x, y in scatter(rr, n, -4.6, 4.8, 5.28, 5.34, lambda x, y: not -1.6 < x < 1.9)], col, rr, z0=.12 + .22 * i, big=1.9)
set_()
TBL = teatable("tt", 0, 0); BIG = brolly("big", 1.0, ("#ff6f8f", "#ffd15a"), pole=2.15, h=.42, c="noline", r=.026)
SMALLT = _em("tray"); _q = _cyl("tray_d", .17, .012, (0, 0, 0), SILV); _q.parent = SMALLT; _hull(_q, .005, taper=0.0)
_p = lathe("tray_p", [(0, .20), (.018, .20), (.020, .18), (.05, .165), (.09, .12), (.10, .075), (.075, .02), (.05, 0), (0, 0)], SILV, "noline", 28, smooth=True); _p.scale = (.85,) * 3; _p.parent = SMALLT; _p.location = (-.03, 0, .006); _hull(_p, .006, taper=0.0)
_s = rod("tray_s", V((-.10, 0, .06)), V((-.17, 0, .14)), .012, SILV, c="noline"); _s.parent = SMALLT; _hull(_s, .004, taper=0.0); _s = torus("tray_h", .038, .009, (.075, 0, .085), (math.pi / 2, 0, 0), SILV, c="noline", seg=20, rs=8); _s.parent = SMALLT; _hull(_s, .004, taper=0.0)

# ================================================================ guests in light summer clothes
def boater(ch, band="#d8323a"):
    m = soft("tg_straw", "#ffe08a", shade=(.80, .62, .60), lo=0., hi=1.25); z0 = RZ * .52
    o = lathe(ch.name + "_bo", [(0, .115), (RX * .80, .115), (RX * .84, .108), (RX * .86, .012), (RX * 1.38, .010), (RX * 1.38, -.008), (RX * .86, -.010), (0, -.010)], m, "chars", 48); o.location = (0, .012, z0); _add(ch, o)
    b = lathe(ch.name + "_bob", [(RX * .855, .014), (RX * .895, .014), (RX * .880, .062), (RX * .84, .062)], soft("bob" + band[1:], band), "chars", 48); b.location = (0, .012, z0); _add(ch, b, 0)
def sunhat(ch, col="#fff6e2", fl="#ff6f9e"):
    m = soft("sun" + col[1:], col, shade=(.80, .72, .86), lo=0., hi=1.25); z0 = RZ * .52; o = lathe(ch.name + "_sh", [(0, .120), (RX * .55, .112), (RX * .82, .080), (RX * .90, .016), (RX * 1.30, .020), (RX * 1.62, -.004), (RX * 1.62, -.020), (RX * .90, -.008), (0, -.008)], m, "chars", 56, smooth=True)
    for v in o.data.vertices: r = math.hypot(v.co.x, v.co.y); v.co.z += .022 * math.sin(5 * math.atan2(v.co.y, v.co.x)) * ss((r - RX) / (RX * .5))
    o.location = (0, .012, z0); _add(ch, o); b = lathe(ch.name + "_shb", [(RX * .885, .012), (RX * .935, .012), (RX * .905, .056), (RX * .85, .056)], soft("shb" + fl[1:], fl), "chars", 48); b.location = (0, .012, z0); _add(ch, b, 0)
    for i, (x, r) in enumerate(((-.12, .040), (-.055, .048), (.015, .040))): q = T.ell(f"{ch.name}_ff{i}", (r, r * .7, r), (x, -math.sqrt(max(0, .235 ** 2 - x * x)) + .005, z0 + .048), soft(("tg_fa", "tg_fb", "tg_fa")[i], (fl, "#ffd23f", fl)[i], shade=(.80, .60, .72)), c="noline", seg=14, rings=8); _add(ch, q, .005)
def skirt(ch, col):
    m = soft("sk" + col[1:], col, shade=(.70, .66, .84), lo=0., hi=1.25); bm = bmesh.new(); n = 60; R = []
    for t, z, r in ((0, -.075, .126), (.25, -.20, .160), (.6, -.45, .205), (1, -.738, .262)): R.append([bm.verts.new((r * (1 + .05 * t * math.sin(9 * math.tau * i / n)) * math.cos(math.tau * i / n), r * .92 * (1 + .05 * t * math.sin(9 * math.tau * i / n)) * math.sin(math.tau * i / n), z)) for i in range(n)])
    for p, q in zip(R, R[1:]):
        for i in range(n): bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(ch.name + "_sk", bm, m, "noline"); o.parent = ch.torso; _hull(o, .010, taper=0.0)
    s = lathe(ch.name + "_sash", [(.128, -.095), (.137, -.095), (.134, -.060), (.128, -.060)], soft("tg_sash", "#ff6f9e"), "noline", 40); s.scale.y = .88; s.parent = ch.torso
def lady(name, dress, hair, fl, seed): a = Act(Char(name, shirt=dress, hair=hair, hair_style="none"), seed); shell_hat(a.ch, "lh", hair, .60, -.72, -.38, 1.06); skirt(a.ch, dress); sunhat(a.ch, fl=fl); return a
def sir(name, coat, hair, band, seed, m=True): a = Act(Char(name, shirt=coat, hair=hair, hair_style="none", moustache=m), seed); shell_hat(a.ch, "gh", hair, .60, -.45, -.02, 1.045); boater(a.ch, band); return a
LA = lady("la", "#ffd0dc", "#8a4a26", "#ff6f9e", 4); LB = lady("lb", "#cfe8ff", "#e0a53a", "#4f8fe8", 7); GA = sir("ga", "#f3e2b4", "#5a3a26", "#d8323a", 2); GB = sir("gb", "#d8ecc8", "#8f8a98", "#2f7d56", 6)
for a in (LA, LB, GA, GB):                # guests stand far back: their modelled outline is enough, two ink passes per guest would double the render time
    for o in a.ch.root.children_recursive:
        if o.name in T.coll("chars").objects: T.coll("chars").objects.unlink(o); T.coll("noline").objects.link(o)
    for o in [q for q in a.ch.root.children_recursive if q.type == "MESH" and len(q.data.polygons) > 5000]:      # hair, almost all of it under the hat
        m = o.modifiers.new("d", "DECIMATE"); m.ratio = .2; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
PAR = brolly("par", .50, ("#fff2f6", "#ff9fbe"), pole=.86, h=.24)

# ================================================================ players, rackets, balls
L = Man(player("pl", hair="#5a3422", seed=5, moustache=True)); R = Man(player("pr", hair="#e08a3a", seed=11)); KR = 1.22; RKL, RKR = racket("rkl"), racket("rkr", frame=soft("tg_rk2", "#b9743c", shade=(.60, .46, .58), lo=0., hi=1.2, gloss=.3))
for o in (RKL, RKR): o.scale = (KR,) * 3
RB = .118; WB, BB = ball("bw", RB, "white"), ball("bb", RB, "black"); TEAC = cup("tc", 1.35, saucer=False)
LP, RP = W3(-.84, .22), W3(.84, .22)      # where they stand
def rf(s, p, q): return p + (U if s > 0 else -U) * q[0] - N_ * q[1] + V((0, 0, q[2]))              # player frame: (towards the net, towards us, up) from the point between his feet
def rd(s, q): return (U if s > 0 else -U) * q[0] - N_ * q[1] + V((0, 0, q[2]))
CZ = .93; CT = (.27, .41, CZ)             # where racket and ball meet, in the player frame
def cpt(s): return rf(s, LP if s > 0 else RP, CT)
def set_racket(o, h, d, n):
    z = V(d).normalized(); y = -(V(n) - z * V(n).dot(z)).normalized(); o.location = h; o.rotation_euler = Matrix((y.cross(z), y, z)).transposed().to_euler()
DC, NC = V((.38, .42, .82)).normalized(), V((1, .1, .25))
HC = V(CT) - V((1, 0, .22)).normalized() * RB * .9 - DC * .40 * KR
READY, SIDE_, BACK, HITK, FOLLOW = (V((.20, .24, .72)), V((.45, .30, .84)), V((1, 0, 0)), 0), (V((.02, .31, .67)), V((-.05, .86, .46)), V((.9, .3, .2)), -.5), (V((-.24, .34, .76)), V((-.62, .52, .58)), V((.7, .7, .3)), -1), (HC, DC, NC, .55), (V((.36, .12, .98)), V((.62, -.10, .78)), V((.6, -.8, .3)), 1)
def strokes(hits):
    """one unbroken timeline of racket keys for all hits; the way back runs low past the hip, never in front of the face"""
    K = []
    for i, h in enumerate(hits):
        gap = h - hits[i - 1] if i else 99
        if gap >= 29: K += [(h - 14, READY, ss), (h - 10, SIDE_, lambda u: u ** 1.4), (h - 5, BACK, lambda u: 1 - (1 - u) ** 1.4)]
        elif gap >= 22: K += [(h - 10, SIDE_, ss), (h - 5, BACK, lambda u: 1 - (1 - u) ** 1.4)]
        else: K += [(h - 8, SIDE_, lambda u: u ** 1.2), (h - 4, BACK, lambda u: 1 - (1 - u) ** 1.4)]
        K += [(h, HITK, lambda u: u ** 1.4), (h + 5, FOLLOW, lambda u: 1 - (1 - u) ** 2)]
        if i == len(hits) - 1 or hits[i + 1] - h >= 29: K.append((h + 15, READY, ss))
        elif hits[i + 1] - h >= 22: K.append((h + 11, READY, ss))
    return K
def swing(f, hits, wait=False):
    """hand, racket axis, string normal in the player frame, body turn -1 .. 1. wait = he already stands with the racket back"""
    K = strokes(hits)
    if wait: f = max(f, hits[0] - 5)
    if f <= K[0][0]: return K[0][1]
    for a, b in zip(K, K[1:]):
        if f <= b[0]: u = b[2]((f - a[0]) / (b[0] - a[0])); A, B = a[1], b[1]; return A[0].lerp(B[0], u), A[1].lerp(B[1], u).normalized(), A[2].lerp(B[2], u).normalized(), lerp(A[3], B[3], u)
    return K[-1][1]
def arc(p0, p1, u, T_, h):
    """parabola from p0 to p1 with its top at height h"""
    a, b = math.sqrt(2 * max(1e-6, h - p0.z)), math.sqrt(2 * max(1e-6, h - p1.z)); g = ((a + b) / T_) ** 2; t = u * T_; p = p0.lerp(p1, u); p.z = p0.z + a * math.sqrt(g) * t - g * t * t / 2; return p
def path(segs, f):
    for f0, p0, f1, p1, h in segs:
        if f <= f1: return arc(p0, p1, max(0, (f - f0) / (f1 - f0)), f1 - f0, h)
    return V(segs[-1][3])
BL, BR = W3(-.26, -.22, RB), W3(.26, -.22, RB); YL0 = 52
L.at(LP.x, LP.y, YL0); CATP = wp(L, (.13, -.35, .93)); HOLD = V((0, -.012, RB + .018))                         # ball sits on the hand
SEG1 = [(HIT_R0, cpt(-1), HIT_R0 + FL, BL, 2.25), (HIT_R0 + FL, BL, HIT_L1, cpt(1), 1.12), (HIT_L1, cpt(1), HIT_L1 + FL, BR, 2.25), (HIT_L1 + FL, BR, HIT_R1, cpt(-1), 1.12), (HIT_R1, cpt(-1), HIT_R1 + FL, BL, 2.35), (HIT_R1 + FL, BL, CATCH, CATP + HOLD, 1.30)]
FAR_ = W3(1.5, -.22, 1.1); B2 = W3(-.20, -.25, RB)
SEG2 = [(HIT1 - 18, FAR_, HIT1 - 7, B2, 2.0), (HIT1 - 7, B2, HIT1, cpt(1), 1.16), (HIT1, cpt(1), HIT1 + 8, FAR_, 1.75), (HIT1 + 8, FAR_, HIT2 - 7, B2, 2.15), (HIT2 - 7, B2, HIT2, cpt(1), 1.16), (HIT2, cpt(1), HIT2 + 8, FAR_, 1.75), (HIT2 + 8, FAR_, HIT3, cpt(1), 1.70), (HIT3, cpt(1), HIT3 + 9, FAR_, 1.8)]
IMP1 = [(HIT_L1, U), (HIT_R1, U), (HIT_R0 + FL, V((0, 0, 1))), (HIT_L1 + FL, V((0, 0, 1))), (HIT_R1 + FL, V((0, 0, 1)))]; IMP2 = [(HIT1, U), (HIT2, U), (HIT3, U), (HIT1 - 7, V((0, 0, 1))), (HIT2 - 7, V((0, 0, 1)))]
def put_ball(o, p, f, imp=(), s=1.0, spin=1.0, rot=None):
    k, ax = 0.0, None
    for h, n in imp:
        q = max(0, 1 - abs(f - h) / 1.6)
        if q > k: k, ax = q, n
    e = Euler((f * .23 * spin, f * .37 * spin, .4)) if rot is None else Euler(rot); q = 1 - .34 * k; M = Matrix.Identity(3)
    if ax is not None: M = Matrix.Identity(3) + (q - 1 / math.sqrt(q)) * Matrix([[ax[i] * ax[j] for j in range(3)] for i in range(3)]) + (1 / math.sqrt(q) - 1) * Matrix.Identity(3)
    p = V(p); p = p - V((0, 0, RB * (1 - q))) if ax is not None and ax.z > .5 else p
    o.matrix_world = Matrix.Translation(p) @ (M @ e.to_matrix() * s).to_4x4()
bm = bmesh.new(); bm.verts.new((0, 0, -9)); TRAIL = T.mesh_obj("trail", bm, T.flat("tg_trail", "#ffffff", 1.0, alpha=.45), "noline", smooth=False); TRAIL.visible_shadow = False
def last(f, *h): return max(q for q in h if q <= f or q == h[0])
def trail(segs, f, f_min, n=16, back=5.0, z=None):
    """short tapering white ribbon behind the ball, always turned to the camera"""
    me = TRAIL.data; me.clear_geometry(); TRAIL.hide_render = segs is None
    if segs is None: return
    c = cam.location; pts = [path(segs, max(f_min, f - back * i / n)) for i in range(n + 1)]; vs = []
    for i, p in enumerate(pts):
        d = pts[max(0, i - 1)] - pts[min(n, i + 1)]; w = d.cross(c - p); w = w.normalized() if w.length > 1e-5 else V((0, 0, 0)); q = p + (p - c).normalized() * RB * .3; r = RB * .55 * (1 - i / n); vs += [q + w * r, q - w * r]
    me.from_pydata([tuple(v) for v in vs], [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]); me.update()

# ================================================================ acting
LOW = (V((.02, .36, .64)), V((.10, .42, -.90)).normalized(), V((.9, .3, .3)))     # racket lowered to free the other hand
def play(a, rk, s, home, f, hits, yaw0, ball_p, expr, other=None, gaze=1.0, low=0.0, wait=False, **k):
    """one player in a rally: side stance, swing at every frame in hits, eyes on the ball. other = hand of the free arm (world)"""
    h, d, n, w = swing(f, hits, wait); h, d, n = (h.lerp(LOW[0], low), d.lerp(LOW[1], low).normalized(), n.lerp(LOW[2], low)); y = yaw0 + s * 15 * w; q = home + (U if s > 0 else -U) * .055 * w; a.at(q.x, q.y, y)
    st = Matrix.Rotation(D2(yaw0), 3, "Z"); fw = [home + st @ V(p) * KM for p in ((.135, -.05, 0), (-.135, .04, 0))]; bz = -.022 - .030 * max(math.exp(-((f - q_ + 4) / 4) ** 2) for q_ in hits) + .012 * math.sin(f * .33 + s); hw = rf(s, home, h) ; rk_ = rd(s, d)
    set_racket(rk, hw, rk_, rd(s, n)); hd = V((a.x, a.y, 1.33)); hy = math.atan2(ball_p.x - hd.x, -(ball_p.y - hd.y)) - a.yaw; hy = (hy + math.pi) % math.tau - math.pi; pit = math.atan2(ball_p.z - hd.z, math.hypot(ball_p.x - hd.x, ball_p.y - hd.y))
    free = other if other is not None else a_loc(a, (.20 * s, -.20, .74 + .05 * w))
    arms = {"armR" if s > 0 else "armL": hw, "armL" if s > 0 else "armR": free}
    a.pose(f, expr, legs=tuple(a.loc(p) for p in fw), bob=bz, lean=.05 + .04 * w, head_yaw=lim(a, k.get("hy", max(-.75, min(.75, hy * .8)) * gaze)), head_nod=k.get("nod", max(-.35, min(.30, -pit * .45)) * gaze), look=k.get("look", 0), head_tilt=k.get("tilt", 0), **arms)
    grip(a, f, **{("R" if s > 0 else "L"): hw})
def lim(a, h): return max(D2(-70) - a.yaw, min(D2(70) - a.yaw, h))          # never quite in profile: the face stays readable
def a_loc(a, p): return wp(a, p)
def watcher(a, x, y, yaw, f, ball_p, expr, z=0.0, amt=.9, **k):
    a.at(x, y, yaw, z); d = ball_p - V((x, y, 1.15)); hy = (math.atan2(d.x, -d.y) - D2(yaw) + math.pi) % math.tau - math.pi; a.pose(f, expr, head_yaw=max(-.8, min(.8, hy * amt)), head_nod=max(-.3, min(.2, -.4 * math.atan2(d.z, math.hypot(d.x, d.y)))), **k)
def hold_parasol(a, side, f, hand):
    h = wp1(a, hand); PAR.location = h; PAR.rotation_euler = (.10 + .03 * math.sin(f * .06), -.16 * side, f * .02); return h
def wp1(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def clap(a, f, ph=0): c = .5 + .5 * math.sin(f * 1.05 + ph); return (.035 + .10 * c, -.27, .84), (-.035 - .10 * c, -.27, .84)

L2, R2 = V((-.47, -.05, 0)), V((.51, -.02, 0)); WL = Walk([(LP.x, LP.y), (L2.x, L2.y)], CATCH + 1, WHITE, stride=.30); WR = Walk([(RP.x, RP.y), (R2.x, R2.y)], CATCH + 3, WHITE + 4, stride=.30)
SB = 1.30                                 # the held up balls are a little bigger still
def shot_rally(f):
    hide([TEAC, SMALLT]); hide([BB], f < WHITE + 6)
    TBL.location = (.12, 3.05, 0); BIG.location = (.10, 3.42, 0)
    p = path(SEG1, f)
    if f <= CATCH: put_ball(WB, p, f, IMP1); trail(SEG1, f, last(f, F0 - 1, HIT_L1, HIT_R1))
    else: trail(None, f, 0)
    # right hand player
    YR0 = -62
    if f < WR.f0: play(R, RKR, -1, RP, f, (HIT_R0, HIT_R1), YR0, p, "smile" if f < HIT_R1 - 6 else "grin")
    else:
        t = f - WR.f0; hd = ss(t / 12); h0, d0, n0, _ = swing(f, (HIT_R0, HIT_R1)); up = eo((f - BLACK + 7) / 8, 3) if f > BLACK - 7 else 0; ov = .025 * math.exp(-max(0, f - BLACK) / 5) * math.sin((f - BLACK) * 1.0) if f > BLACK else 0
        fid = .02 * math.sin(f * 1.1) * ss((f - WHITE) / 4) * (1 - up)                                               # he rummages behind his back
        q = WR.pos(WR.dist(f)); yw = k1(f, (WR.f0, YR0), (WR.f1, -14)); R.at(q.x, q.y, yw); hang = wp(R, (.235, -.04, .60)); h = rf(-1, V((q.x, q.y, 0)), h0).lerp(hang, hd); d = rd(-1, d0).lerp(V((.16, -.10, -1)), hd).normalized() if hd < .999 else V((.16, -.10, -1))
        back = wp(R, (-.115, .150, .62 + fid)); show = V((.190, -.41, .845 + .010 * math.sin(f * .16) + ov)); side_ = wp(R, (-.33, .0, .66)); hb = back.lerp(side_, up / .45) if up < .45 else side_.lerp(show, (up - .45) / .55)
        WR_go(WR, R, f, YR0, -14, "smile" if f < BLACK - 10 else "skeptical" if f < BLACK - 5 else "grin", armL=h, armR=hb, head_yaw=k1(f, (WR.f0, -.25), (WHITE, -.30), (WHITE + 6, -.55), (BLACK - 6, -.35), (BLACK, -.05), (BLACK + 7, -.05)), head_tilt=.07 * ss((f - BLACK + 2) / 5), head_nod=k1(f, (WHITE, 0), (WHITE + 6, .12), (BLACK - 4, 0)), lean=.07 * up)
        set_racket(RKR, R.ch.hand_world("L"), d, rd(-1, n0).lerp(V((0, -1, 0)), hd)); sb = lerp(.9, SB, up); put_ball(BB, hb + V((0, -.012, RB * sb + .02)), f, s=sb, rot=(.5, .3 + .05 * math.sin(f * .1), .2))
        if up > .9: grip(R, f, L=h, R=hb)
    # left hand player
    if f < CATCH - 9 or f < WL.f0 and f <= CATCH:
        reach = ss((f - CATCH + 11) / 9); rest = None
        L.at(LP.x, LP.y, YL0); fr = wp(L, (.20, -.20, .74)).lerp(CATP, reach) if reach > 0 else None
        play(L, RKL, 1, LP, f, (HIT_L1,), YL0, p, "smile" if f < HIT_L1 - 8 else "grin" if f < CATCH - 8 else "smile", other=fr, low=ss((f - HIT_R1 - 2) / 11))
    else:
        t = f - WL.f0; hd = ss(t / 11); h0, d0, n0 = LOW; q = WL.pos(WL.dist(f)); yw = k1(f, (WL.f0, YL0), (WL.f1, 12)); L.at(q.x, q.y, yw); up = ss((f - CATCH) / (WHITE - CATCH)); ov = .03 * math.exp(-max(0, f - WHITE) / 5) * math.sin((f - WHITE) * 1.0) if f > WHITE else 0
        hang = wp(L, (-.235, -.04, .60)); h = rf(1, V((q.x, q.y, 0)), h0).lerp(hang, hd); d = rd(1, d0).lerp(V((-.16, -.10, -1)), hd).normalized(); show = V((-.145, -.41, .845 + .010 * math.sin(f * .15) + ov)); dip = .10 * math.sin(math.pi * lin((f - CATCH) / 9)); hb = CATP.lerp(show, up) - V((0, 0, dip))
        WR_go(WL, L, f, YL0, 12, "grin" if f < BLACK - 2 else "skeptical" if f < BLACK + 6 else "smile", armR=h, armL=hb, head_yaw=k1(f, (CATCH, .05), (WHITE - 4, .10), (WHITE, 0), (BLACK - 2, 0), (BLACK + 3, .50)), head_nod=k1(f, (WHITE - 6, .08), (WHITE, -.02), (BLACK, 0), (BLACK + 4, .14)), head_tilt=-.07 * ss((f - WHITE + 3) / 5) * (1 - ss((f - BLACK) / 5)), lean=.07 * up)
        set_racket(RKL, L.ch.hand_world("R"), d, rd(1, n0).lerp(V((0, -1, 0)), hd)); sb = lerp(1, SB, up); put_ball(WB, hb + V((0, -.012, RB * sb + .018)), f, s=sb, rot=(lerp((CATCH * .23) % math.tau, .5, up), lerp((CATCH * .37) % math.tau, -.3, up), .4))
        if f > WHITE - 3: grip(L, f, R=h, L=hb)
    foc = p if f < CATCH else V((0, -.4, 1.1)); e = "smile" if f < WHITE else "happy"
    watcher(LA, -.36, 3.70, 8, f, foc, e, armR=(-.19, -.08, .55), armL=(.17, -.16, .72)); watcher(GA, .62, 3.72, -6, f, foc, "smile", armL=(.19, -.02, .58), armR=(-.16, -.20, .74))
    LB.at(-1.42, 2.75, 22); hp = hold_parasol(LB, 1, f, (-.21, -.14, .74)); watcher(LB, -1.42, 2.75, 22, f, foc, "smile", armR=hp, armL=(.10, -.17, .70)); watcher(GB, 1.62, 2.95, -20, f, foc, "smile", armL=(.21, -.03, .66), armR=(-.21, -.03, .66))
def WR_go(w, a, f, y0, y1, expr, **k):
    """walk with the yaw we choose (feet follow the path)"""
    d = w.dist(f); p = w.pos(d); m = min(ss((f - w.f0) / 3), 1 - ss((f - w.f1 + 1) / 3)); u = lin((f - w.f0) / (w.f1 - w.f0)); a0 = w.pos(0); a1 = w.pos(w.L); R0, R1 = Matrix.Rotation(D2(y0), 3, "Z"), Matrix.Rotation(D2(y1), 3, "Z"); yaw = k1(f, (w.f0, y0), (w.f1, y1)); lg = []
    a.at(p.x, p.y, yaw)
    for i, (h, g) in enumerate((((.135, -.05, 0), (.10, -.02, 0)), ((-.135, .04, 0), (-.10, .0, 0)))):                      # one long step with each foot, the leading one first
        lead = (i == 0) == ((a1 - a0).x > 0); t0, t1 = (.02, .50) if lead else (.46, .98); q = lin((u - t0) / (t1 - t0)); s0, s1 = a0 + R0 @ V(h) * KM, a1 + R1 @ V(g) * KM; c = s0.lerp(s1, ss(q)); c.z = .09 * math.sin(math.pi * ss(q)); lg.append(a.loc(c))
    a.pose(f, expr, legs=tuple(lg), bob=-.030 - .015 * math.sin(math.pi * u) + .004 * math.sin(f * .09 + a.seed), **k)

def shot_tea(f):
    hide([TEAC, SMALLT], False); hide([RKR, BB, R.ch.root]); R.hide(); TBL.location = (-2.55, 3.3, 0); BIG.location = (-2.55, 3.6, 0)
    p = path(SEG2, f); put_ball(WB, p, f, IMP2); trail(SEG2, f, last(f, HIT1 - 18, HIT1, HIT2, HIT3))
    sip = k1(f, (HIT1 + 3, 0), (HIT1 + 12, 1), (HIT2 + 4, 1), (HIT2 + 11, 0)); us = ss((f - HIT2 - 4) / 7)                      # cup at his lips / he turns to us
    ex = "neutral" if f < HIT1 - 3 else "smile" if f < HIT1 + 8 else "happy" if f < HIT2 + 5 else "smug"; yaw0 = 40
    w = swing(f, (HIT1, HIT2, HIT3), True)[3]; q = LP + U * .055 * w; L.at(q.x, q.y, yaw0 + 15 * w); gz = 1 - ss((f - HIT1 - 6) / 6)
    hy = lerp(-.12, -D2(yaw0 + 15 * w) + .16, us); lean = .05 + .04 * w; hd = V((q.x, q.y, 0)) + Matrix.Rotation(L.yaw, 3, "Z") @ (V((0, -.20 * lean, 0)) * KM)
    lips = V((q.x, q.y, 0)) + Matrix.Rotation(L.yaw + hy * sip, 3, "Z") @ (V((.02, -.315, .985)) * KM); low = wp(L, (.245, -.235, .80)); c = low.lerp(lips, sip); tip = -.50 * sip * (1 + .15 * math.sin(f * .5)); yw = L.yaw + hy * sip
    TEAC.location = c; TEAC.rotation_euler = Euler((tip, 0, yw)); hnd = c + Matrix.Rotation(yw, 3, "Z") @ V((.105, .0, .045))
    d = p - V((q.x, q.y, 1.33)); by = (math.atan2(d.x, -d.y) - L.yaw + math.pi) % math.tau - math.pi; by = max(-.75, min(.75, by * .9)); pit = -.45 * math.atan2(d.z, math.hypot(d.x, d.y))
    play(L, RKL, 1, LP, f, (HIT1, HIT2, HIT3), yaw0, p, ex, other=hnd, hy=lerp(hy, by, gz), nod=lerp(lerp(-.10 * sip, .02, us), max(-.35, min(.3, pit)), gz), tilt=.08 * us, look=0, wait=True); grip(L, f, L=hnd)
    amaz = f > HIT2 + 1; ca = clap(LA, f)
    watcher(GA, -.22, 1.90, 4, f, p, "smile" if f < HIT2 - 4 else "shock" if f < HIT2 + 12 else "smile", armL=(.13, -.27, .70), armR=(-.10, -.27, .70)); SMALLT.location = wp1(GA, (.015, -.31, .735)); SMALLT.rotation_euler = (0, 0, GA.yaw)
    watcher(LA, -.90, 3.0, 6, f, p, "smile" if f < HIT2 else "shock" if f < HIT2 + 8 else "laugh", armL=ca[0] if amaz else (.10, -.18, .72), armR=ca[1] if amaz else (-.10, -.18, .72))
    LB.hide(); hide([PAR, LB.ch.root]); watcher(GB, .14, 3.1, -4, f, p, "smile" if f < HIT2 else "shock", armL=(.21, -.03, .66), armR=(-.21, -.03, .66))

# ================================================================ cameras
CAMS = [(F0, 0, CATCH + 14, (.10, -5.35, 1.95), (.0, .10, 1.24), 46, (-.05, -5.05, 1.90), (.0, .10, 1.20), 46, 0, 5.0, V((0, .05, 1.1)), .1),
        (CATCH - 4, 16, CUT, (.05, -3.85, 1.50), (.02, .0, 1.08), 46, (.0, -3.68, 1.48), (.02, .0, 1.08), 46, 0, 4.0, V((0, -.25, 1.1)), .15),
        (CUT, 0, F1, (.15, -3.70, 1.45), (-.53, .0, 1.12), 46, (.05, -3.45, 1.45), (-.53, .0, 1.13), 46, 0, 4.0, lambda: head(L), .15)]
KICKS += [(HIT2 + 1, .25)]
def anim(f):
    cams(f, CAMS); hide([RKR, WB, RKL, BB, PAR, R.ch.root, LB.ch.root], False)
    (shot_rally if f < CUT else shot_tea)(f); cams(f, CAMS)
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), flush=True)
    run(anim, soft={TRAIL})
