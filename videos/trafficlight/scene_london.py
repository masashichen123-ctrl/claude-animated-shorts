# "Why are traffic lights red, yellow and green?" - London, December 1868: a railway signal on the street, gas lamps, a policeman on the lever, a month of glory, a gas leak, boom.
import os, sys; os.environ["BLIGHT"] = "london"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "barber3d"))
import look
look.PRESETS["london"] = dict(top="#2f74d6", mid="#7fb4ee", hor="#ffe3b4", gnd="#b8a698", sun=(0.60, 0.72, -0.52), col="#ffe9c4", tint=(1.05, 1.0, 0.92), k=1.0)
from common import *
from common import _em, _hull, _add, _cyl, _slot
from cast3d import puffs, star, blob, cloud
from sets import COBBLE, OAK, TIMBER, stall, barrel
import faces as FC, tempfile
from PIL import Image, ImageDraw

# ================================================================ timing: the only numbers to change when the voice moves
F0, F1 = 562, 887
SWAP = 626                 # the omnibus hides the island: when it has passed, the signal stands there ("signal" 640)
CUT2 = 664; LIGHT = 676    # up the ladder, the gas lamp catches ("gas lamps" 678)
CUT3 = 697; PULL = 727     # "to turn it" 727: lever, arms clack, green
CUT4 = 757                 # "It worked great" 758
STOP4 = 762; LAPSE = (779, 812); FLIPS = [(STOP4, 1), (781, 0), (789, 1), (797, 0), (805, 1)]     # 1 = red / stop, 0 = green / go
CUT5 = 814; HISS = 818; SNIFF = 830; BEND = 838; UHOH = 849
BLAST = 856; CLEAR = 866; HAT = 876     # "blew" 857, helmet lands 876 ("his face" 874-878)

# ================================================================ helpers
def key(f, ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def grip(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > .015: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def show(on, *os_):
    for r in os_:
        r = r.ch.root if isinstance(r, Act) else r
        for o in [r, *r.children_recursive]: o.hide_render = not on
def sm(n, c, **k): k = {**dict(shade=(.56, .50, .74), lo=0., hi=1.25), **k}; return soft("ln_" + n + c[1:], c, **k)
def par(root, *os_, ol=0):
    for o in os_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    return root
def rhull(o, k):
    """outline for a unit rod: grows sideways only"""
    h = _hull(o, k, taper=0.0); z = max(abs(v.co.z) for v in h.data.vertices); h.scale.z = .5 / z
def melt(name, balls, mat, vox=.03, it=6):
    """balls of clay melted into one skin"""
    bm = bmesh.new()
    for c, r, rot in balls:
        q = T.bm_sphere(1, 20, 12); q.transform(Matrix.Translation(V(c)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*r, 1))); me = bpy.data.meshes.new("_t"); q.to_mesh(me); q.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj(name, bm, mat, "noline"); a = o.modifiers.new("v", "REMESH"); a.mode = "VOXEL"; a.voxel_size = vox; a.use_smooth_shade = True; b = o.modifiers.new("s", "SMOOTH"); b.iterations = it; b.factor = .5; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    if not me.materials: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return o
def prism(name, pts, y0, y1, mat, c=W):
    """outline in the x-z plane pushed out along y"""
    bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in pts]; b = [bm.verts.new((x, y1, z)) for x, z in pts]; bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((a[i], b[i], b[j], a[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c, smooth=False)
RZ_ = -.10                 # road level; pavements and the island are at 0

# ================================================================ London
YF = 4.6; GX0, GX1 = .42, 1.80          # front of the houses, the gap where a side street runs to the clock tower
STONE = T.toon("ln_stone", "#ffffff", tex=P.tiles("ln_stone", "#e8d2a4", "#a98c64", 5, bond=.5, seed=31)); PAVE = T.toon("ln_pave", "#ffffff", tex=P.tiles("ln_pave", "#d9c7ae", "#8f7d70", 4, bond=.5, seed=8))
BRK = [T.toon(f"ln_br{i}", "#ffffff", tex=P.brick(f"ln_br{i}", c, m, seed=50 + i)) for i, (c, m) in enumerate((("#cf6a4a", "#8a4a40"), ("#b8513f", "#6e3530"), ("#d99a5a", "#94633e")))]
SLATE = T.toon("ln_slate", "#ffffff", tex=P.tiles("ln_slate", "#6f7fa6", "#3f4a6e", 7, bond=.5, seed=12)); IRON = T.toon("ln_iron", "#2f3350", gloss=.3)
TEAL, OXB, NVY, CREAM = (T.toon("ln_" + n, c, gloss=.25) for n, c in (("teal", "#1f8f86"), ("oxb", "#a8323f"), ("nvy", "#36508f"), ("cream", "#fff0cf")))
GLOW = T.flat("ln_glow", "#ffe39a", 1.5); SNOWM = sm("snow", "#ffffff", shade=(.80, .86, 1.0), lo=0, hi=1.2)
SNOW = []                  # (object, full scale): grows during the month
def snowcap(name, loc, r, parent=None, late=False):
    o = blob(name, (1, 1, 1), loc, SNOWM, "noline", len(SNOW) + 5, 16, 9); o.parent = parent; SNOW.append((o, V(r))); return o
def house(i, x0, x1, h, wall, shop, awn=None, trim=CREAM, n=2):
    """Victorian front: painted shop below, tall sash windows with arches above, slate roof with dormers and chimney pots"""
    w = x1 - x0; b = T.box(f"ho{i}", (w, 5, h), ((x0 + x1) / 2, YF + 2.5, h / 2), wall); T.uv_box(b, 1.8); t, g, s, sg, fr = MB(), MB(), MB(), MB(), MB()
    t.box((w + .10, .26, .16), ((x0 + x1) / 2, YF - .10, h)); t.box((w, .14, .10), ((x0 + x1) / 2, YF - .06, h - .22))
    for q in range(int(w / .28)): t.box((.09, .20, .10), (x0 + .14 + .28 * q, YF - .08, h - .12))
    for z in range(int(h / .34)):
        for sx, xx in ((1, x0), (-1, x1)): t.box((.30 if z % 2 else .20, .06, .26), (xx + sx * (.15 if z % 2 else .10), YF - .02, 1.75 + .34 * z)) if 1.9 + .34 * z < h - .2 else None
    for zc in ([2.75] if h < 4.4 else [2.55, 4.1]):
        for q in range(n):
            x = x0 + (q + .5) * w / n; ww = min(.66, w / n * .52); window3d(t, g, x, YF, zc, ww, .95, 1, hood=False, sill=True, ft=.07); t.box((ww, .05, .04), (x, YF - .04, zc)); t.box((.03, .05, .95), (x, YF - .04, zc)); t.box((.16, .16, .20), (x, YF - .07, zc + .62)); t.box((ww + .30, .12, .09), (x, YF - .05, zc + .57))
            snowcap(f"sill{i}{q}{zc}", (x, YF - .16, zc - .52), (ww * .62, .12, .055))
    s.box((w - .04, .16, 1.62), ((x0 + x1) / 2, YF - .02, .81)); s.box((w + .04, .34, .10), ((x0 + x1) / 2, YF - .10, 1.72)); s.box((w - .1, .22, .22), ((x0 + x1) / 2, YF - .04, 1.55))
    wx0, wx1 = x0 + .16, x0 + w * .64; sg.box((wx1 - wx0, .03, .92), ((wx0 + wx1) / 2, YF - .11, .92))
    for q in range(5): fr.box((.045, .06, .96), (wx0 + (wx1 - wx0) * q / 4, YF - .13, .92))
    for z in (.44, 1.12, 1.40): fr.box((wx1 - wx0 + .05, .06, .05), ((wx0 + wx1) / 2, YF - .13, z))
    dx = x0 + w * .82; d = T.box(f"hod{i}", (w * .24, .05, 1.30), (dx, YF - .115, .66), (OXB, TEAL, NVY)[(i + 1) % 3]); sg.box((w * .16, .02, .55), (dx, YF - .145, .92)); fr.box((w * .27, .07, .06), (dx, YF - .13, 1.33)); [fr.box((.05, .07, 1.33), (dx + q * w * .13, YF - .13, .66)) for q in (-1, 1)]
    t.obj(f"hot{i}", trim, W, .8); g.obj(f"hog{i}", glass_mat("blue", (2, 2), i), W, "plane"); s.obj(f"hos{i}", shop, W); sg.obj(f"hosg{i}", GLOW, "noline"); fr.obj(f"hofr{i}", trim, W)
    snowcap(f"shopsn{i}", ((x0 + x1) / 2, YF - .14, 1.79), (w * .52, .20, .06)); snowcap(f"cornsn{i}", ((x0 + x1) / 2, YF - .10, h + .09), (w * .53, .17, .07))
    if awn is not None: a = T.box(f"hoa{i}", (wx1 - wx0 + .1, .80, .04), ((wx0 + wx1) / 2, YF - .50, 1.42), AWN[awn], rot=(D2(24), 0, 0)); uvplane(a)
    r = prism(f"hor{i}", [(x0 - .05, h + .06), (x1 + .05, h + .06), (x1 - .35, h + 1.0), (x0 + .35, h + 1.0)], YF + .15, YF + 4, SLATE); T.uv_box(r, 1.4)
    for q in range(2):
        cx = x0 + w * (.24 + .52 * q); T.box(f"hoc{i}{q}", (.46, .5, 1.0), (cx, YF + 1.0, h + 1.15), BRK[1]); T.box(f"hocc{i}{q}", (.54, .58, .09), (cx, YF + 1.0, h + 1.66), CREAM)
        for k in (-1, 1): T.cyl(f"hop{i}{q}{k}", .075, .26, (cx + k * .12, YF + 1.0, h + 1.83), T.toon("ln_pot", "#e08a50"), seg=12, r2=.06)
def gaslamp(name, x, y, z=0.0, h=2.5, c=W):
    T.cyl(name + "0", .13, .22, (x, y, z + .11), IRON, c=c, seg=8, r2=.09); T.cyl(name + "1", .042, h, (x, y, z + h / 2), IRON, c=c, seg=10); T.cyl(name + "2", .075, .06, (x, y, z + .9), IRON, c=c, seg=10); rod(name + "3", (x - .22, y, z + h - .25), (x + .22, y, z + h - .25), .017, IRON, c=c)
    T.cyl(name + "4", .10, .34, (x, y, z + h + .17), GLOW, c="noline", seg=6, r2=.155); T.cyl(name + "5", .20, .16, (x, y, z + h + .42), IRON, c=c, seg=6, r2=.03); T.ell(name + "6", (.035,) * 3, (x, y, z + h + .53), GOLD, c=c, seg=10, rings=8); T.cyl(name + "7", .11, .04, (x, y, z + h), IRON, c=c, seg=6)
    for q in range(6): a = math.tau * (q + .5) / 6; rod(f"{name}b{q}", (x + .10 * math.cos(a), y + .10 * math.sin(a), z + h), (x + .158 * math.cos(a), y + .158 * math.sin(a), z + h + .34), .010, IRON, c="noline")
    snowcap(name + "s", (x, y, z + h + .45), (.15, .15, .055))
def farrow():
    """the side street beyond the gap, the long parliament front and the clock tower"""
    WM = T.flat("ln_farwin", "#5f86c4"); FM = [tc(c, (.72, .66, .86)) for c in ("#e0a070", "#d8746a", "#ecd09a", "#8fb0c8")]
    for i, (x0, y, w, h) in enumerate(((2.15, 11, 3, 4.4), (2.9, 16, 4, 5.2), (3.9, 22, 4, 4.6), (-4.3, 15, 5, 5.5), (-4.0, 22, 5.2, 6.2))):
        T.box(f"fr{i}", (w, 4, h), (x0 + w / 2, y + 2, h / 2), FM[i % 4]); prism(f"frr{i}", [(x0 - .1, h), (x0 + w + .1, h), (x0 + w - .5, h + 1), (x0 + .5, h + 1)], y, y + 4, SLATE); m = MB()
        for z in np.arange(1.0, h - .6, 1.25):
            for q in range(int(w / .8)): m.box((.38, .04, .72), (x0 + .45 + .8 * q, y - .02, z))
            for q in range(4): m.box((.04, .5, .72), (x0 - .02, y + .5 + q, z))
        m.obj(f"frw{i}", WM, W)
    ST = tc("#f2d49a", (.74, .64, .80)); ST2 = tc("#d9b174", (.72, .62, .80)); RF = tc("#5f8f86", (.66, .66, .86)); m, w, d = MB(), MB(), MB(); Y = 46
    m.box((44, 5, 5.4), (2, Y + 3, 2.7))
    for q in range(34): x = -19 + 1.25 * q; d.box((.30, .5, 6.2), (x, Y + .4, 3.1)); d.tri([(x - .2, 6.2), (x + .2, 6.2), (x, 7.3)], Y + .2, Y + .7); [w.box((.45, .06, 1.6), (x + .62, Y + .46, z)) for z in (1.6, 4.0)]
    m.obj("pa0", ST, W); d.obj("pa1", ST2, W); w.obj("pa2", WM, W); prism("pa3", [(-20, 5.4), (24, 5.4), (23, 7.4), (-19, 7.4)], Y + 2, Y + 5, RF)
    x, y = TWX, 52; m, d = MB(), MB(); m.box((2.8, 2.8, 12.6), (x, y, 6.3)); d.box((3.2, 3.2, .35), (x, y, 9.2)); d.box((3.5, 3.5, .4), (x, y, 12.6)); d.box((3.2, 3.2, .3), (x, y, 6.2))
    for sx in (-1, 1): d.box((.5, 3.0, 12.4), (x + sx * 1.35, y, 6.2)); d.box((.22, 2.95, 9), (x + sx * .45, y, 4.5)); d.tri([(x + sx * 1.6 - .25, 12.8), (x + sx * 1.6 + .25, 12.8), (x + sx * 1.6, 14.6)], y - 1.6, y - 1.1)
    m.obj("tw0", ST, W); d.obj("tw1", ST2, W); T.cyl("tw2", 2.2, 2.0, (x, y, 13.8), RF, seg=4, r2=1.25, rot=(0, 0, D2(45))); T.cyl("tw3", 1.25, .9, (x, y, 15.2), tc("#ffcf5a"), seg=4, rot=(0, 0, D2(45))); T.cyl("tw4", 1.55, 3.0, (x, y, 17.1), RF, seg=4, r2=.05, rot=(0, 0, D2(45))); T.ell("tw5", (.22,) * 3, (x, y, 18.7), tc("#ffcf5a"), seg=12, rings=8)
    X = (math.pi / 2, 0, 0); T.cyl("ck0", 1.22, .2, (x, y - 1.62, 10.9), tc("#e0a02f"), seg=32, rot=X); T.cyl("ck1", 1.02, .2, (x, y - 1.70, 10.9), T.flat("ln_clock", "#fffbe8"), seg=32, rot=X)
    for a, L in ((2.6, .62), (.0, .85)): rod(f"ckh{a}", (x, y - 1.86, 10.9), (x + math.sin(a) * L, y - 1.86, 10.9 + math.cos(a) * L), .07, INKF, c="noline")
    for q in range(12): a = q * math.tau / 12; T.box(f"ckt{q}", (.10, .05, .16), (x + math.sin(a) * .86, y - 1.82, 10.9 + math.cos(a) * .86), INKF, c="noline", rot=(0, a, 0))
TWX = 6.6
def street():
    g = T.box("road", (30, 60, .1), (0, 24.0, RZ_ - .05), COBBLE); T.uv_box(g, 1.5); g = T.box("road2", (30, 12, .1), (0, -12, RZ_ - .05), COBBLE); T.uv_box(g, 1.5)
    p = T.box("pvl", (8, 1.75, .12), (GX0 - 4 + .05, YF - .87, -.06), PAVE); T.uv_box(p, 1.2); p = T.box("pvr", (6, 1.75, .12), (GX1 + 3 - .1, YF - .87, -.06), PAVE); T.uv_box(p, 1.2)
    for i, (x, w) in enumerate(((GX0 - 4 + .05, 8.04), (GX1 + 3 - .1, 6.04))): T.box(f"cb{i}", (w, .14, .14), (x, YF - 1.80, -.055), T.toon("ln_curb", "#efe2cc"))
    house(0, -2.75, GX0, 4.7, BRK[0], TEAL, 0, n=3); house(1, -5.9, -2.8, 4.1, STONE, OXB, 1, n=2); house(2, GX1, 4.9, 4.4, BRK[2], NVY, 2, n=2)
    a, b = MB(), MB()                                                           # windows on the side wall towards the gap
    for y in (5.4, 7.0, 8.6):
        for z in (1.2, 2.75, 3.75): b.box((.03, .62, .80 if z < 3 else .5), (GX1 - .015, y, z)); [a.box((.08, .74, .08), (GX1 - .04, y, z + q)) for q in ((-.44, .44) if z < 3 else (-.29, .29))]; [a.box((.06, .07, .84 if z < 3 else .54), (GX1 - .03, y + q, z)) for q in (-.34, 0, .34)]
    a.box((.10, 5, .12), (GX1 - .05, YF + 2.5, 1.9)); a.obj("side0", CREAM, W); b.obj("side1", M["glass"], W); farrow(); gaslamp("gl0", -1.42, 3.05); gaslamp("gl1", 1.72, 3.05); gaslamp("gl2", 1.45, 9.5, RZ_, 2.6); gaslamp("gl3", 3.3, 20, RZ_, 2.8)
    for i, x in enumerate((-.62, -.30, .02)):                                   # shop goods: crates of fruit, a barrel, a trunk
        T.box(f"cr{i}", (.28, .30, .26), (x, 3.95, .13), OAK); [T.ell(f"fr{i}{q}", (.06, .06, .06), (x - .08 + .08 * (q % 3), 3.88 + .10 * (q // 3), .28), tc(("#ff8a2b", "#e23b3b", "#8fd04a")[i]), c="noline", seg=12, rings=8) for q in range(6)]
    barrel("ba0", -1.95, 3.7, s_=.9); barrel("ba1", 2.25, 3.6, s_=.9); barrel("ba2", 2.72, 3.75, s_=.75)
    for i, (x, y, z, s) in enumerate(((-26, 110, 34, 6), (16, 120, 26, 7), (34, 130, 44, 8), (-6, 125, 46, 7), (60, 120, 30, 8), (-60, 120, 40, 9))): cloud(f"cl{i}", x, y, z, s, 90 + i)
    # refuge island in the middle of the road
    o = lathe("isl", [(0, 0), (.965, 0), (1.0, -.02), (1.0, -.12), (0, -.12)], T.toon("ln_isl", "#f0e2c8"), W, 40); o.scale.y = .62; o = lathe("isl2", [(0, .006), (.90, .006), (.90, 0)], PAVE, W, 40); o.scale.y = .60; T.uv_box(o, 1.0)
    for i, (x, y) in enumerate(((-.90, -.16), (.90, -.16))): T.cyl(f"bo{i}", .055, .34, (x, y, .17), IRON, seg=12, r2=.045); T.ell(f"bo{i}k", (.06,) * 3, (x, y, .37), GOLD, seg=14, rings=10); snowcap(f"bos{i}", (x, y, .41), (.055, .055, .035))
    for i, (x, y, a, b) in enumerate(((.55, -.30, .30, .13), (-.30, .34, .36, .12), (.50, .28, .34, .12), (-2.2, 3.4, .8, .3), (.1, 3.3, .6, .2), (-1.0, 3.2, .5, .16), (2.4, 3.3, .7, .3), (-1.4, -1.0, .55, .20), (1.25, -.95, .60, .20), (.1, -1.25, .5, .15), (1.1, 1.0, .5, .14), (-1.3, .95, .5, .14))): snowcap(f"gs{i}", (x, y, -.005 if abs(x) < .8 and abs(y) < .5 or y > 2.9 else RZ_), (a, b, .045))

# ================================================================ horses, cabs, omnibus: all head to +x, wheels and hooves on z = 0 of the root
class Horse:
    def __init__(s, n, root, x, y, col, mane="#4a2a34"):
        B_, D_, MZ = sm("hc", col), sm("hm", mane), sm("hz", "#f6d2ae"); s.r = _em(n); s.r.parent = root; s.r.location = (x, y, 0); s.x, s.n = x, n; O = (0, 0, 0)
        s.b = melt(n + "b", [((0, 0, .95), (.46, .22, .25), O), ((.34, 0, .98), (.24, .21, .26), O), ((-.34, 0, 1.0), (.25, .23, .26), O), ((.50, 0, 1.16), (.17, .14, .20), (0, .5, 0)), ((.62, 0, 1.32), (.14, .115, .18), (0, .5, 0))], B_, .034); par(s.r, s.b, ol=.012)
        s.h = _em(n + "h"); s.h.parent = s.b; s.h.location = (.68, 0, 1.44); h = melt(n + "hd", [((.02, 0, .06), (.15, .125, .145), O), ((.12, 0, -.01), (.14, .115, .115), O), ((.23, 0, -.07), (.12, .105, .10), O)], B_, .024); m = T.ell(n + "mz", (.105, .112, .098), (.30, 0, -.095), MZ, c="noline", seg=20, rings=12); par(s.h, h, m, ol=.011)
        for q in (-1, 1):
            e = T.ell(f"{n}e{q}", (.050, .022, .060), (.105, q * .108, .075), T.flat("ln_wh", "#ffffff"), c="noline", seg=16, rings=10); par(s.h, e, ol=.008); par(s.h, T.ell(f"{n}p{q}", (.022, .012, .030), (.120, q * .126, .070), INKF, c="noline", seg=12, rings=8), T.ell(f"{n}n{q}", (.016, .012, .022), (.365, q * .070, -.070), INKF, c="noline", seg=10, rings=6))
            a = T.ell(f"{n}a{q}", (.035, .030, .080), (-.04, q * .075, .22), B_, c="noline", seg=12, rings=8); a.rotation_euler = (-q * .25, -.15, 0); par(s.h, a, ol=.009)
        mn = melt(n + "mn", [((.05, 0, .20), (.08, .05, .05), O), ((-.07, 0, .16), (.075, .05, .08), O), ((-.15, 0, .02), (.07, .05, .10), O)], D_, .024); par(s.h, mn, ol=.009)
        mk = melt(n + "mk", [((.46 - .08 * i, 0, 1.40 - .085 * i), (.09, .05, .09), O) for i in range(4)], D_, .028); par(s.b, mk, ol=.009)
        s.t = _em(n + "t"); s.t.parent = s.b; s.t.location = (-.56, 0, 1.10); tl = melt(n + "tl", [((-.05, 0, 0), (.07, .05, .06), O), ((-.12, 0, -.13), (.07, .06, .13), O), ((-.14, 0, -.32), (.08, .07, .16), O), ((-.12, 0, -.48), (.05, .045, .10), O)], D_, .028); par(s.t, tl, ol=.009)
        LT = T.toon("ln_lea", "#7a3328"); c = torus(n + "cl", .235, .040, (.47, 0, 1.08), (0, D2(62), 0), LT, c="noline", seg=28, rs=8); c.scale = (1.05, .82, 1); st = torus(n + "st", .245, .020, (.06, 0, .95), (0, math.pi / 2, 0), LT, c="noline", seg=28, rs=6); st.scale = (1.08, .95, 1); par(s.b, c, st, ol=.007)
        nb = torus(n + "nb", .122, .012, (.17, 0, -.03), (0, D2(65), 0), LT, c="noline", seg=20, rs=6); par(s.h, nb)
        s.L = []
        for i, (lx, ly) in enumerate(((.34, -.12), (.34, .12), (-.38, -.13), (-.38, .13))):
            mk = lambda k, r, m_: par(s.r, T.mesh_obj(f"{n}l{i}{k}", T.bm_cyl(1, 1, 12), m_, "noline")) and bpy.data.objects[f"{n}l{i}{k}"]
            u, d, u2, d2 = mk("u", 1, B_), mk("d", 1, B_), mk("U", 1, T.flat("limb_ink", INK)), mk("D", 1, T.flat("limb_ink", INK)); [setattr(q, "hide_render", True) for q in (u2, d2)]
            kn = T.ell(f"{n}k{i}", (.062,) * 3, (0, 0, 0), B_, c="noline", seg=14, rings=10); hf = T.cyl(f"{n}f{i}", .078, .09, (0, 0, 0), sm("hf", "#3a2a3c"), c="noline", seg=14, r2=.060); par(s.r, kn, hf, ol=.008); rhull(u, .16); rhull(d, .18); s.L.append((lx, ly, u, d, kn, hf))
    def pose(s, f, dist, m=1.0, rear=0.0, nod=0.0, st=.62):
        """dist = metres driven, m = 0 standing .. 1 trotting, rear = pull back on the hind legs"""
        ph = dist / (2 * st); bob = .035 * abs(math.sin(ph * math.tau)) * m; s.b.location = (0, 0, bob + .10 * rear); s.b.rotation_euler = (0, -.16 * rear, 0)
        s.h.rotation_euler = (0, .06 * math.sin(ph * math.tau * 2) * m + nod - .45 * rear + .03 * math.sin(f * .09 + s.x * 5), 0); s.t.rotation_euler = (.14 * math.sin(f * .16 + s.x * 3), .10 * math.sin(f * .11) + .35 * m, 0)
        for i, (lx, ly, u, d, kn, hf) in enumerate(s.L):
            p = (ph + (.5 if i in (1, 2) else 0)) % 1.0
            if p < .5: x = -st / 2 + st * ss(p / .5); z = math.sin(p / .5 * math.pi) * .16
            else: x = st / 2 - st * (p - .5) / .5; z = 0
            hip = V((lx * (1 - .02 * rear), ly, .86 + bob + (.20 if lx > 0 else .02) * rear)); ft = V((lx + x * m + .02 + .10 * rear * (lx > 0), ly, z * m + (.22 * rear if lx > 0 else 0) + .09))
            k, t = C.Char.ik(hip, ft, .42, .42, hip + V((.9 if lx > 0 else -.7, 0, -.4))); T.stick(u, hip, k, .066); T.stick(d, k, t, .050); kn.location = k; hf.location = t - V((0, 0, .045)); hf.rotation_euler = (0, .9 * m * math.sin(p / .5 * math.pi) if p < .5 else 0, 0)
def wheel(n, r, root, loc, col, sp=10):
    e = _em(n); e.parent = root; e.location = loc; X = (math.pi / 2, 0, 0); bm = bmesh.new()
    for i in range(sp // 2): q = T.bm_box(2 * r * .95, .035, .038); q.transform(Matrix.Rotation(math.pi * i / (sp // 2), 4, "Y")); me = bpy.data.meshes.new("_t"); q.to_mesh(me); q.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    par(e, T.mesh_obj(n + "s", bm, sm("wh", col), "noline", smooth=False)); par(e, torus(n + "r", r - .035, .035, (0, 0, 0), X, sm("tyr", "#3a3450"), c="noline", seg=36, rs=8), T.cyl(n + "h", .075, .12, (0, 0, 0), GOLD, c="noline", seg=16, rot=X), ol=.008); par(e, torus(n + "q", r - .080, .022, (0, 0, 0), X, sm("wh", col), c="noline", seg=36, rs=6)); return e, r
class Cab:
    """hansom cab with its driver up behind"""
    def __init__(s, n, col, trim, horse):
        s.r = _em(n); B_ = T.toon("cab" + col[1:], col, gloss=.45); TR = T.toon("cabt" + trim[1:], trim); s.d = 0; s.w = [wheel(f"{n}w{q}", .50, s.r, (0, q * .47, .50), "#ffc22e") for q in (-1, 1)]
        body = [(-.42, .66), (.02, .50), (.56, .46), (.60, .54), (.34, .66), (.30, 1.05), (.46, 1.50), (.44, 1.66), (.30, 1.74), (-.32, 1.76), (-.44, 1.64)]; dk = T.flat("cabdk", "#3a2440")
        par(s.r, prism(n + "b", body, -.36, .36, B_), prism(n + "rf", [(-.50, 1.76), (.50, 1.72), (.46, 1.80), (-.44, 1.84)], -.41, .41, TR), prism(n + "f", [(-.46, .60), (.62, .40), (.62, .46), (-.46, .68)], -.40, .40, TR), T.box(n + "ax", (.06, .94, .06), (0, 0, .50), IRON))
        for q in (-1, 1): par(s.r, T.box(f"{n}g{q}", (.42, .02, .40), (-.06, q * .365, 1.36), M["glass"]), T.box(f"{n}gl{q}", (.10, .10, .16), (.36, q * .42, 1.22), GLOW, c="noline"), T.box(f"{n}gt{q}", (.13, .13, .03), (.36, q * .42, 1.32), GOLD), T.box(f"{n}ln{q}", (.60, .015, .03), (-.05, q * .365, 1.02), GOLD), rod(f"{n}sh{q}", (.45, q * .30, .62), (1.90, q * .27, .98), .026, TR), rod(f"{n}re{q}", (-.50, q * .08, 1.98), (1.70, q * .16, 1.36), .008, INKF, c="noline"), rod(f"{n}st{q}", (-.42, q * .22, .80), (-.80, q * .22, 1.42), .022, IRON))
        par(s.r, T.box(n + "se", (.30, .52, .10), (-.80, 0, 1.55), TR), T.box(n + "sb", (.06, .52, .34), (-.95, 0, 1.76), TR), T.box(n + "sf", (.34, .52, .05), (-.60, 0, 1.075), TR)); s.h = Horse(n + "h", s.r, 1.30, 0, horse)
    def pose(s, f, x, dist, m, y, drv=None, rear=0, expr="smile", hd=0, nod=0, wave=0):
        s.r.location = (x, y, RZ_); 
        for w, r in s.w: w.rotation_euler = (0, dist / r, 0)
        s.h.pose(f, dist, m, rear, nod)
        if drv: drv.at(x - .74, y, 90, RZ_ + 1.10); drv.pose(f, expr, legs=SIT, bob=.012 * math.sin(dist * 6) * m, armL=(.10, -.26, .80), armR=(-.10, -.26, .80) if not wave else (-.26, -.10, 1.18 + .05 * math.sin(f * .7)), lean=-.12 * rear, head_yaw=hd, look=-1 if hd < -.3 else 0)
class Bus:
    """horse omnibus with a seat along the roof; root = middle of the body"""
    def __init__(s):
        s.r = _em("bus"); R_ = T.toon("ln_busr", "#e0343f", gloss=.4); Yw = T.toon("ln_busy", "#ffd04a"); par(s.r, T.box("bus0", (2.35, 1.10, .62), (0, 0, .86), R_), T.box("bus1", (2.35, 1.06, .70), (0, 0, 1.50), Yw), T.box("bus2", (2.52, 1.20, .08), (0, 0, 1.89), NVY), T.box("bus3", (2.45, .05, .46), (0, .57, 2.13), R_), T.box("bus3b", (2.45, .05, .46), (0, -.57, 2.13), R_), T.box("bus4", (2.0, .30, .40), (0, 0, 2.1), OAK), T.box("bus5", (2.42, 1.16, .07), (0, 0, 1.17), GOLD))
        for q in range(5): par(s.r, *(T.box(f"busw{q}{sy}", (.34, .03, .46), (-.90 + .45 * q, sy * .535, 1.52), GLOW if q in (1, 3) else M["glass"]) for sy in (-1, 1)))
        for q in range(5): par(s.r, T.box(f"busv{q}", (.022, .02, .46), (-.90 + .45 * q, .558, 1.52), OAK), T.box(f"busu{q}", (.34, .02, .022), (-.90 + .45 * q, .558, 1.62), OAK), T.box(f"bust{q}", (.36, .02, .30), (-.90 + .45 * q, .553, .86), OXB))
        for sy in (-1, 1): par(s.r, T.box(f"busl{sy}", (2.2, .015, .05), (0, sy * .60, 2.28), GOLD), T.box(f"busm{sy}", (2.2, .015, .05), (0, sy * .60, 1.98), GOLD), rod(f"buss{sy}", (1.2, sy * .25, .62), (3.3, sy * .25, .95), .026, NVY))
        par(s.r, T.box("busf", (.62, 1.0, .07), (1.45, 0, 1.03), NVY), T.box("busd", (.34, .9, .40), (1.32, 0, 1.28), NVY), rod("busr", (1.70, 0, 1.75), (2.95, 0, 1.40), .010, INKF, c="noline"))
        s.w = [wheel(f"busw_{i}", r, s.r, (x, y, r), "#ffc22e", 10) for i, (r, x, y) in enumerate(((.46, -.72, -.62), (.46, -.72, .62), (.36, 1.0, -.62), (.36, 1.0, .62)))]; s.h = [Horse(f"bh{i}", s.r, 2.62, (-.33, .33)[i], ("#f4ead8", "#b8683a")[i], ("#c9a98a", "#4a2a34")[i]) for i in range(2)]
    def pose(s, f, x, dist, y):
        s.r.location = (x, y, RZ_); s.r.rotation_euler = (0, 0, math.pi)
        for w, r in s.w: w.rotation_euler = (0, dist / r, 0)
        for i, h in enumerate(s.h): h.pose(f, dist + .3 * i, 1)
class Drive:
    """x along the street from speed keys (frame, metres per frame); x = x0 at frame f0"""
    def __init__(s, x0, f0, vk):
        s.v = {f: key(f, vk, lambda t: max(0, min(1, t))) for f in range(540, 910)}; s.c = {}; a = 0
        for f in range(540, 910): s.c[f] = a; a += s.v[f]
        s.x0, s.o, s.top = x0, s.c[f0], max(q for _, q in vk)
    def __call__(s, f): d = s.c[f]; return s.x0 + d - s.o, d, min(1, s.v[f] / (.45 * s.top)) if s.top else 0

# ================================================================ the signal
GRN = T.toon("ln_iron_g", "#1f9a5f", gloss=.45, shadow=(.36, .46, .72)); GRN2 = T.toon("ln_iron_g2", "#157a4c", gloss=.3, shadow=(.36, .46, .72)); LZ = 2.52; LK = 1.25; AZ = 2.03
LVP = V((-.17, -.30, .52)); LVL = .53; LEAK = V((.13, -.37, .245))
class Signal:
    def __init__(s):
        s.r = _em("sig"); p = lathe("sg0", [(0, 0), (.36, 0), (.36, .09), (.31, .12), (.28, .17), (.28, .76), (.32, .80), (.32, .87), (.21, .95), (.125, 1.03), (.105, 1.12), (.088, 1.88), (.11, 1.92), (.17, 1.96), (.17, 2.10), (.11, 2.14), (.08, 2.17), (.17, 2.215), (.17, 2.235), (0, 2.235)], GRN, W, 8); par(s.r, p)
        for i, (R, r, z) in enumerate(((.315, .018, .125), (.322, .020, .835), (.130, .017, 1.05), (.108, .013, 1.42), (.130, .015, 1.90), (.152, .016, 2.12))): par(s.r, torus(f"sgr{i}", R, r, (0, 0, z), (0, 0, D2(22.5)), GOLD, c=W, seg=24 if i > 1 else 8, rs=8))
        par(s.r, T.box("sgd", (.150, .02, .42), (0, -.262, .47), GRN2), T.ell("sgk", (.018,) * 3, (.050, -.28, .47), GOLD, seg=12, rings=8)); st = star("sgst", "#ffc22e"); st.scale = (.045,) * 3; st.location = (0, -.276, .58); par(s.r, st)
        for q in range(4): a = D2(45 + 90 * q); par(s.r, rod(f"sgb{q}", (.27 * math.cos(a), .27 * math.sin(a), .86), (.11 * math.cos(a), .11 * math.sin(a), 1.22), .016, GOLD))
        # gas pipe with a tap, the joint is the leak
        pts = [V((.40, -.38, -.08)), V((.40, -.38, .16)), V((.33, -.37, .245)), LEAK + V((-.02, 0, 0)), V((.06, -.33, .245)), V((.04, -.24, .245))]
        for i, (a, b) in enumerate(zip(pts, pts[1:])): par(s.r, rod(f"sgp{i}", a, b, .026, GOLD), T.ell(f"sgpe{i}", (.031,) * 3, b, GOLD, seg=12, rings=8))
        par(s.r, T.cyl("sgn", .044, .05, LEAK, IRON, seg=6, rot=(0, math.pi / 2, 0)), rod("sgv", (.25, -.37, .245), (.25, -.37, .33), .012, IRON)); par(s.r, torus("sgvw", .045, .011, (.25, -.37, .335), (0, 0, 0), T.toon("ln_redp", "#e2333f"), seg=18, rs=6))
        # lever and quadrant
        q = MB(); bm = bmesh.new(); n = 16; rim = [(LVP.x + .15 * math.cos(a), LVP.z + .15 * math.sin(a)) for a in [math.pi * i / n for i in range(n + 1)]]; par(s.r, prism("sgq", [(LVP.x - .15, LVP.z - .05), (LVP.x + .15, LVP.z - .05), *rim], LVP.y + .02, LVP.y + .045, GOLD), rod("sgqb", LVP + V((0, -.03, 0)), LVP + V((.02, .12, 0)), .035, IRON))
        s.lv = _em("sglv"); s.lv.location = LVP; s.lv.parent = s.r; a, b, c = rod("lv0", (0, 0, 0), (0, 0, LVL - .05), .017, IRONP, c="noline"), rod("lv1", (0, 0, LVL - .13), (0, 0, LVL + .06), .028, T.toon("ln_redp", "#e2333f"), c="noline"), T.ell("lv2", (.036,) * 3, (0, 0, LVL + .07), GOLD, c="noline", seg=14, rings=10); par(s.lv, a, b, c, ol=0); rhull(a, .35); rhull(b, .22); _hull(c, .006, taper=0)
        s.arm = []
        for sx in (-1, 1):
            e = _em(f"sga{sx}"); e.location = (sx * .10, -.215, AZ); e.parent = s.r; RD = T.toon("ln_arm", "#ff3b30", shadow=(.62, .36, .55)); ps = [T.box(f"sga{sx}0", (.50, .03, .15), (sx * .27, 0, 0), RD), T.box(f"sga{sx}1", (.09, .036, .152), (sx * .39, 0, 0), CREAM), T.cyl(f"sga{sx}2", .062, .06, (0, 0, 0), GOLD, seg=20, rot=(math.pi / 2, 0, 0))]
            par(e, *ps); par(s.r, rod(f"sgab{sx}", (sx * .10, -.20, AZ), (sx * .08, -.08, AZ), .035, IRON)); snowcap(f"sgas{sx}", (sx * .27, 0, .085), (.24, .035, .045), e); s.arm.append((e, sx))
        s.top = _em("sgt"); s.top.location = (0, 0, LZ); s.top.parent = s.r; s.lamp = {}
        for c, rz in (("red", 0), ("green", math.pi)):
            e = _em("sgl" + c); e.parent = s.top; e.rotation_euler = (0, 0, rz); l = Lamp("sl" + c, LK, "#24704e"); l.root.parent = e; l.root.location = (0, -.36, 0); s.lamp[c] = l
        par(s.top, T.box("sgtp", (.50, .80, .035), (0, 0, -.268), GOLD)); snowcap("sgts", (0, -.18, .40), (.16, .17, .07), s.top); snowcap("sgts2", (0, .18, .40), (.16, .17, .07), s.top)
        s.halo = {c: halo("hl" + c, ON[c]) for c in ("red", "green")}
    def tip(s, a): return LVP + V((-math.sin(a), 0, math.cos(a))) * LVL
    def set(s, f, go, up=1.0, lit=("red", "green"), spin=None, bounce=0.0):
        """go = 0 red / stop .. 1 green / go; up = 0 arms hang slack"""
        for e, sx in s.arm: a = lerp(D2(86), lerp(0, D2(42), go), up) + bounce; e.rotation_euler = (0, sx * a, 0)
        s.lv.rotation_euler = (0, -lerp(LA0, LA1, go), 0); sp = go if spin is None else spin; s.top.rotation_euler = (0, 0, math.pi * sp); 
        for c, l in s.lamp.items():
            on = c in lit; l.glass(c); _slot(l.g, LIT[c] if on else DIM[c]); bpy.data.objects[f"sl{c}_w"].data.materials[0] = LIT["white"] if on else DIM["white"]
            fr = math.cos(math.pi * sp) * (1 if c == "red" else -1); h = s.halo[c]; k = max(0, fr) * (1.0 + .05 * math.sin(f * .7) + .03 * math.sin(f * 1.9)) * on; h.scale = (.70 * k,) * 3; h.hide_render = k < .05; y = math.pi * sp + (0 if c == "red" else math.pi); h.location = s.r.matrix_world @ V((0, .46, LZ)); d = cam.matrix_world.translation - h.location; h.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
LA0, LA1 = D2(20), D2(64)
def halo(name, col, a=.85):
    """soft round glow, turned to the camera"""
    m = T.flat("ln_halo" + col[1:], col, 1.0, a); N, L = m.node_tree.nodes, m.node_tree.links; mx = next(n for n in N if n.bl_idname == "ShaderNodeMixShader"); t = N.new("ShaderNodeTexCoord"); ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(t.outputs["Object"], ln.inputs[0]); mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHERSTEP"
    mr.inputs["From Min"].default_value = 1; mr.inputs["From Max"].default_value = .12; mr.inputs["To Max"].default_value = a; L.new(ln.outputs["Value"], mr.inputs["Value"]); L.new(mr.outputs[0], mx.inputs[0]); bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=40, radius=1); o = T.mesh_obj(name, bm, m, "noline", smooth=False); o.visible_shadow = False; return o

# ================================================================ gas: a curly wisp plus little blobs
GASM = sm("gas", "#c8f03a", shade=(.66, .74, .40), lo=-.2, hi=1.1)
class Wisp:
    def __init__(s, name, n=44, m=10):
        s.n, s.m = n, m; s.o = []
        for k, mat in enumerate((GASM, INKF)):
            bm = bmesh.new(); G = [[bm.verts.new((i, j, 0)) for j in range(m)] for i in range(n + 1)]
            for i in range(n):
                for j in range(m): q = (G[i][j], G[i][(j + 1) % m], G[i + 1][(j + 1) % m], G[i + 1][j]); bm.faces.new(q if k else q[::-1])
            o = T.mesh_obj(f"{name}{k}", bm, mat if not k else C._ink_hull_mat(), "noline"); s.o.append(o); o.visible_shadow = False
    def pose(s, path, r):
        """path(u) -> point, r(u) -> radius"""
        P_ = [path(i / s.n) for i in range(s.n + 1)]; 
        for k, o in enumerate(s.o):
            co = []
            for i in range(s.n + 1):
                t = (P_[min(s.n, i + 1)] - P_[max(0, i - 1)]); t = t.normalized() if t.length > 1e-6 else V((0, 0, 1)); a = t.cross(V((0, 1, 0))); a = a.normalized() if a.length > 1e-4 else V((1, 0, 0)); b = a.cross(t); q = r(i / s.n); q = q + (.011 if k and q > .002 else 0)
                for j in range(s.m): g = math.tau * j / s.m; co += (P_[i] + (a * math.cos(g) + b * math.sin(g)) * q)[:]
            o.data.vertices.foreach_set("co", co); o.data.update()
def cloudlets(name, n, mat):
    """puff clouds in another colour, flat side to us"""
    ps = puffs(n)
    for i, o in enumerate(ps): o.name = f"{name}{i}"; [setattr(c, "name", f"{name}{i}_ol") for c in o.children]; _slot(o, mat)
    return ps

# ================================================================ face after the blast: white skin, black lines, a few grey smudges
def soot_faces():
    """0 = eyes wide open, 1 = blink"""
    out = []; d_ = os.path.join(tempfile.gettempdir(), "tl_soot2"); os.makedirs(d_, exist_ok=True); D_, L_ = (112, 106, 116, 255), (150, 144, 154, 255)
    for b in (0, 1):
        im = Image.new("RGBA", (FC.N, FC.N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for i, (x, y, r, a) in enumerate(((-.64, .20, .115, -35), (.67, .16, .105, 30), (-.26, -.63, .115, 10), (.36, -.58, .095, -15), (-.42, .66, .100, 40), (.45, .68, .090, -40))):
            for col, k in ((L_, 1.0), (D_, .68)):                                 # a rubbed patch: uneven blot with two finger streaks
                q = random.Random(i + 3); pts = []
                for n in range(28): t = math.tau * n / 28; rr = r * k * (1 + .16 * math.sin(3 * t + i) + .10 * math.sin(5 * t + 2 * i) + q.uniform(-.04, .04)); pts.append(FC.rot((x + 1.30 * rr * math.cos(t), y + .80 * rr * math.sin(t)), (x, y), a))
                FC.poly(d, pts, col)
            for o in (-.35, .35): FC.stroke(d, [FC.rot((x + r * .7, y + r * o), (x, y), a), FC.rot((x + r * 1.75, y + r * o * 1.2), (x, y), a)], .035, taper=.3, col=L_)
        for sx in (-1, 1):
            x = .02 + sx * .25
            if b: FC.eye_closed(d, x, -.15, w=.16, down=.05)
            else: FC.eye_wide(d, x, -.17, 0, .20, .055)
            FC.brow(d, x + sx * .02, -.47, sx, -.05, .03, .02)
        FC.ell(d, 0, .72, .100, .075); FC.ell(d, 0, .725, .065, .042, fill=FC.MOUTH)
        p = os.path.join(d_, f"s{b}.png"); im.resize((FC.S, FC.S), Image.LANCZOS).save(p + f".{os.getpid()}.png"); os.replace(p + f".{os.getpid()}.png", p); out.append(bpy.data.images.load(p))
    return out

# ================================================================ build
street(); SIG = Signal(); finish_uv()
CAB1, CAB2, BUS = Cab("ca", "#3f63c8", "#ffe9bf", "#c47238"), Cab("cb", "#8a3f9a", "#ffe9bf", "#8f5a44"), Bus()
bb = bobby(); g1 = gent("ga", 4, "#2f8fbf", "#4a3a52", "#e23b3b"); g2 = gent("gb", 9, "#e0922f", "#6a3a2c", "#ffe08a", moustache=False); g3 = gent("gc", 13, "#8a3f9a", "#33405f", "#8fd0c8"); g4 = gent("gd", 7, "#c8434f", "#2f3a52", "#ffc22e")
# the helmet can fly: all its parts hang on one empty; the moustache halves too
HAT_E = _em("hatroot"); HAT_E.parent = bb.ch.head; HATP = V((0, .012, RZ * .48)); HAT_E.location = HATP
for n in ("bb_bh", "bb_bhb", "bb_bhk", "bb_bhp"): o = bpy.data.objects[n]; o.parent = HAT_E; o.location = V(o.location) - HATP
MO_E = _em("moroot"); MO_E.parent = bb.ch.head; MOP = V((.012, 0, -RZ * .27)); MO_E.location = MOP
for q in (-1, 1): o = bpy.data.objects[f"bb_mo{q}"]; o.parent = MO_E; o.location = V(o.location) - MOP
MOR = bpy.data.objects["bb_mo1"]; MOR0 = V(MOR.location)
snowcap("bbs", (0, 0, RZ * 1.10), (.105, .105, .05), HAT_E); HATS = [snowcap(f"gs_{a.ch.name}", (0, .012, RZ * .56 + .155), (.115, .105, .05), a.ch.head) for a in (g1, g2, g3)]
SKIN, SHIRT = bb.ch.head.data.materials[0], bb.ch.torso.data.materials[0]; SOOTC = sm("sootc", "#33343c", shade=(.6, .6, .66)); SF = soot_faces()
# step ladder for lighting the lamp
LADX, LADY = -.50, -.02; LAD = _em("ladder"); LT_ = .84
for q in (-1, 1): par(LAD, rod(f"ld{q}", (LADX - .34, LADY + q * .20, 0), (LADX - .11, LADY + q * .15, LT_), .024, OAK), rod(f"le{q}", (LADX + .30, LADY + q * .20, 0), (LADX + .11, LADY + q * .15, LT_), .020, OAK))
for i in range(4): u = (i + .7) / 4.4; x = lerp(LADX - .34, LADX - .11, u); par(LAD, T.box(f"lr{i}", (.10, .38 - .08 * u, .03), (x, LADY, LT_ * u), OAK))
par(LAD, T.box("lt", (.34, .40, .04), (LADX, LADY, LT_ + .02), T.toon("ln_redp", "#e2333f")))
TAPER = _em("taper"); TP0 = rod("tp0", (0, -.05, 0), (0, .46, 0), .012, GOLD, c="noline"); par(TAPER, TP0); rhull(TP0, .5); FL1, FL2 = T.ell("tpf", (.030, .030, .055), (0, .51, 0), T.flat("ln_fl", "#ffb02e", 1.2), c="noline", seg=14, rings=10), T.ell("tpf2", (.015, .015, .030), (0, .505, .02), T.flat("ln_fl2", "#fff6c0", 1.4), c="noline", seg=12, rings=8); par(TAPER, FL1, FL2); _hull(FL1, .006, taper=0)
WISP = Wisp("wisp"); GASB = cloudlets("gb_", 10, GASM); BOOM = cloudlets("bm_", 26, sm("boom", "#ffffff", shade=(.70, .66, .82), lo=.1, hi=1.7)); [_slot(o, sm("boom2", "#ffe2ae", shade=(.80, .62, .62), lo=.1, hi=1.6) if i % 3 == 0 else sm("boom3", "#d9d2e6", shade=(.68, .64, .80), lo=.1, hi=1.6)) for i, o in enumerate(BOOM) if i % 3 != 1]; FIRE = cloudlets("fi_", 7, sm("fire", "#ffb52e", shade=(1, .55, .30))); TRAIL = cloudlets("tr_", 9, sm("smk", "#a8a2b8", shade=(.74, .70, .84)))
def burst(name, n, col, r0=.62):
    bm = bmesh.new(); bm.faces.new([bm.verts.new((math.sin(math.pi * i / n) * (1 if i % 2 == 0 else r0) * (1 + .12 * math.sin(i * 2.4)), 0, math.cos(math.pi * i / n) * (1 if i % 2 == 0 else r0) * (1 + .12 * math.sin(i * 2.4)))) for i in range(2 * n)]); return T.mesh_obj(name, bm, T.flat("bst" + col[1:], col, 1.0), "noline", smooth=False)
FLASH = [burst("fl0", 13, INK), burst("fl1", 13, "#ff7a2b"), burst("fl2", 13, "#ffe03a"), burst("fl3", 13, "#fffbe0")]; [setattr(o, "visible_shadow", False) for o in FLASH]
STARS = []
for i in range(12): a = star(f"sx{i}", ("#ffd84a", "#ff5a3a", "#ff9a3a")[i % 3]); b = star(f"sy{i}", INK); b.parent = a; b.scale = (1.28,) * 3; b.location = (0, .02, 0); STARS.append(a)
SOOTP = []
for i, (p_, k) in enumerate((((.055, -.281, .33), .175), ((-.10, -.279, .60), .05), ((.09, -.279, .66), .04))): o = burst(f"sp{i}", 11, "#2a2230", .70); o.location = p_; o.scale = (k, k, k * 1.05); SOOTP.append(o)
for i, (x, z, k) in enumerate(((-.055, .06, .040), (.070, -.02, .034), (-.03, -.12, .030))): o = burst(f"bb2sp{i}", 8, "#17141c", .74); o.location = (x, -.128, z); o.scale = (k,) * 3; o.parent = bb.ch.torso; SOOTP.append(o)
par(SIG.r, *SOOTP[:3])
def flakes(n, z0, z1):
    rr = random.Random(5); bm = bmesh.new()
    for i in range(n): r = rr.uniform(.012, .024); y = rr.uniform(-2.6, 3.0); q = T.bm_sphere(r, 6, 4); w = .35 + .24 * (y + 5.2); q.transform(Matrix.Translation(V((rr.uniform(-w, w) + .1, y, rr.uniform(z0, z1))))); me = bpy.data.meshes.new("_t"); q.to_mesh(me); q.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj("flakes", bm, T.flat("ln_flake", "#ffffff"), "noline"); o.visible_shadow = False; return o
FLAKES = flakes(420, 0, 7.0)
SUN0 = V(look.PRESETS["london"]["sun"])

# ================================================================ choreography of the traffic
YL, YB = 1.75, -1.75
D1 = Drive(-1.75, 562, [(540, .075), (910, .075)]); DB = Drive(0, SWAP, [(540, .155), (910, .155)])
D3 = Drive(-1.62, CUT3, [(540, 0), (PULL + 8, 0), (PULL + 24, .085), (910, .085)]); D4 = Drive(-1.62, 772, [(540, .11), (757, .11), (771, 0), (782, 0), (787, .22), (910, .22)]); D5 = Drive(-1.62, 810, [(540, .16), (799, .16), (810, 0), (910, 0)])
def lever(f, flips=FLIPS, n=5):
    """0 stop .. 1 go, and the bounce of the arms after each clack"""
    v = 0 if f < flips[0][0] - n and flips[0][1] == 0 else 1; b = 0
    for t, red in flips:
        tgt = 1 - red
        if f >= t - n: v = lerp(1 - tgt, tgt, ss((f - t + n) / n))
        if t <= f < t + 9: u = f - t; b = .16 * math.exp(-u / 2.6) * math.cos(u * 1.5) * (1 if tgt else -1)
    return v, b
def put(ps, f, t0, fn):
    for i, o in enumerate(ps):
        q = fn(i, f - t0); 
        if q is None or q[1] <= .002: o.scale = (0, 0, 0); o.hide_render = True; [setattr(c, "hide_render", True) for c in o.children]; continue
        o.location = q[0]; o.scale = (q[1],) * 3; o.rotation_euler = (0, q[2] if len(q) > 2 else 0, 0); o.hide_render = False; [setattr(c, "hide_render", False) for c in o.children]
def off(*gs):
    for g in gs: put(g, 0, 0, lambda i, t: None)
def snow(k):
    for o, r in SNOW:
        q = max(0, min(1, k * 1.15 - .15 * ((r.x * 37) % 1))); o.hide_render = q < .02; o.scale = (r.x * (.55 + .45 * q), r.y * (.55 + .45 * q), max(1e-4, r.z * q))
def stars_at(f, t0, c, R, k, n=12, life=12, up=.0):
    for i, o in enumerate(STARS):
        u = (f - t0 - (i % 3)) / life; on = 0 < u < 1 and i < n; show(on, o)
        if on: a = i * math.tau / n + .3; e = eo(u, 2.4); o.location = V(c) + V((math.cos(a) * R * e, -.05 - .02 * i, math.sin(a) * R * e + up * u)); q = k * (1.15 if i % 2 else .8) * math.sin(math.pi * min(1, u * .8 + .2)); o.scale = (q,) * 3; o.rotation_euler = (0, u * 2.2 + i, 0)

# ================================================================ shots
RED, GO = SIG.tip(LA0), SIG.tip(LA1)
def shot_street(f):
    x, d, m = D1(f); CAB1.pose(f, x, d, m, YL, g3, expr="smug", hd=-.6)
    xb, d, _ = DB(f); BUS.pose(f, -xb, d, YB); bx = -xb
    g4.at(bx - 1.34, YB, -90, RZ_ + 1.05); g4.pose(f, "smug", legs=SIT, armL=(.08, -.30, .74), armR=(-.08, -.30, .74), bob=.012 * math.sin(d * 5))
    if f < SWAP:                                                               # directing the traffic by hand, badly
        bb.at(-.12, -.02, 6); a, b = f * .34, f * .34 + 2.2; w = ss((f - 604) / 8)
        hl = V((.30 + .04 * math.cos(a), -.16, 1.06 + .24 * math.sin(a))); hr = V((-.30 - .04 * math.cos(b), -.16, 1.06 + .24 * math.sin(b)))
        bb.pose(f, "nervous" if f < 596 else "worried", armL=tuple(hl), armR=tuple(hr), head_yaw=.34 * math.sin(f * .17), look=int(round(1.2 * math.sin(f * .17))), head_tilt=.07 * math.sin(f * .34), bob=.012 * math.sin(f * .34))
    else:                                                                      # there it stands
        k = ss((f - 642) / 7); bb.at(-.62, -.02, 34); up = wp(bb, (.25, -.20, 1.02)); up2 = wp(bb, (-.25, -.20, 1.02)); dn = wp(bb, (.17, -.12, .60)); h = .035 * abs(math.sin((f - 642) * .42)) * k * (f < 658)
        bb.pose(f, "shock" if f < 643 else "grin", armL=mix(dn, up, ss((f - 636) / 6)), armR=mix(wp(bb, (-.17, -.12, .60)), up2, ss((f - 638) / 6)), look=1 if f < 643 else 0, head_yaw=lerp(.30, -.30, k), head_nod=lerp(-.20, 0, k), bob=h, lean=-.05 * (1 - k))
    SIG.set(f, 0, 0, lit=())
def shot_light(f):
    t = f - LIGHT; bb.at(LADX, LADY, 40, LT_ + .04); tgt = V((-.09, -.42, 2.325)); rest = V((-.07, -.46, 2.20)); d = V((.33, -.17, .93)); k = ss((f - CUT2 - 1) / 9) * (1 - ss((t - 5) / 8))
    e = rest.lerp(tgt, k) + V((.004 * math.sin(f * .5), 0, .006 * math.sin(f * .37))); hd_ = e - d.normalized() * .46
    fl = 1 + .14 * math.sin(f * 1.3) + .08 * math.sin(f * 2.9); FL1.scale = (1, 1, fl); fd = ss((t - 5) / 5)
    pr = ss((t - 7) / 7); up = wp(bb, (.0, 0, 0)); hl = mix(wp(bb, (-.235, -.12, .62)), wp(bb, (-.30, -.10, 1.10 + .02 * math.sin(f * .5))), pr)
    bb.pose(f, "smile" if t < 0 else "shock" if t < 6 else "grin", armL=hd_, armR=hl, look=1 if t < 6 else 0, head_yaw=lerp(.10, -.52, pr), head_nod=lerp(-.16, 0, pr), head_tilt=.04 * math.sin(f * .13)); hold(TAPER, bb.ch.hand_world("L"), d, (0, -5, 2))
    pop = .10 * math.exp(-max(0, t) / 3) * math.sin(max(0, t) * 1.3) if t > 0 else 0; SIG.set(f, 0, 0, lit=("red", "green") if t >= 1 else ())
    if t > 0: SIG.top.scale = (1 + pop, 1 + pop, 1 + pop); h = SIG.halo["red"]; h.scale = V(h.scale) * (1 + 1.0 * math.exp(-t / 3.5))
    stars_at(f, LIGHT, (0, -.46, LZ), .44, .055, 8, 11)
def at_lever(f, go, yaw=16, x=-.58): bb.at(x, -.02, yaw); return SIG.tip(lerp(LA0, LA1, go))
def shot_pull(f):
    go, b = lever(f, [(PULL + 4, 0)], 6); go = ss(go) if f < PULL + 4 else 1; go = 0 if f < PULL - 2 else go; SIG.set(f, go, 1, bounce=b)
    x, d, m = D3(f); CAB1.pose(f, x, d, m, YL, g3, expr="bored" if f < PULL + 6 else "happy", hd=-.45, nod=.16 * math.sin(max(0, f - 700) * .22) * (f < PULL + 4))
    tip = at_lever(f, go); k0 = ss((f - 706) / 8); k2 = ss((f - 744) / 7); ant = math.sin(math.pi * max(0, min(1, (f - 717) / 10))) * .03
    up = wp(bb, (-.27, -.16, 1.04 + .025 * math.sin(f * .55))); hr = mix(wp(bb, (-.20, -.16, .80 + .02 * math.sin(f * .3))), up, k2); hl = mix(wp(bb, (.12, -.25, .90)), tip, k0, .02)
    e = "smug" if f < PULL - 4 else "grin" if f < 742 else "smug" if f < 746 else "happy"
    bb.pose(f, e, armL=hl, armR=hr, look=1 if f < 716 else 0, head_yaw=key(f, [(700, -.10), (709, .30), (722, .20), (738, -.16)]), head_nod=.06 * k0 * (1 - k2), lean=.05 * k0 * (1 - k2) - ant, bob=-.03 * go * (1 - k2) + ant * .5 + .012 * abs(math.sin(f * .28)) * k2, head_tilt=.05 * math.sin(f * .15) + .05 * k2)
    if k0 >= 1: grip(bb, f, L=tip)
def clap(a, f, seed, on):
    c = math.sin(f * .95 + seed); g = .030 + .055 * max(0, c); y, z = -.27, .93 + .01 * math.sin(f * .3 + seed); r = ((.17, -.10, .56), (-.17, -.10, .56)); return [tuple(V(q).lerp(V((s * g, y, z)), on)) for q, s in zip(r, (1, -1))]
def shot_month(f):
    go, b = lever(f); SIG.set(f, go, 1, bounce=b); lp = max(0, min(1, (f - LAPSE[0]) / (LAPSE[1] - LAPSE[0]))); snow(ss(max(0, lp * 1.1 - .12)) ** .8 if lp > 0 else 0)
    x, d, m = D4(f); br = math.sin(math.pi * max(0, min(1, (f - 760) / 14))); CAB2.pose(f, x, d, m, YL, g3, rear=.55 * br, expr="shock" if f < 768 else "happy", hd=-.45)
    x, d, m = D5(f); CAB1.pose(f, x, d, m, YL, g4, expr="smile", hd=-.45)
    tip = at_lever(f, go); sal = ss((f - 766) / 5) * (1 - ss((f - 777) / 4)); hr = mix(wp(bb, (-.24, -.06, .70)), wp(bb, (-.255, -.20, 1.10)), sal)
    bb.pose(f, "smug" if f < 764 else "grin" if f < 784 else "happy" if f < 800 else "grin", armL=tip, armR=hr, look=0, head_yaw=-.08 + .06 * math.sin(f * .2), head_tilt=.06 * math.sin(f * .33), bob=-.025 * go + .012 * abs(math.sin(f * .4)), lean=.04 * go); grip(bb, f, L=tip)
    for i, (g, px, py, yw) in enumerate(((g1, .64, -.08, -30), (g2, 1.02, .24, -34))):
        g.at(px, py, yw); on = ss((f - 762 - 3 * i) / 5); l, r = clap(g, f, 1.3 * i, on); g.pose(f, "smile" if f < 763 else ("grin", "happy")[i], armL=l, armR=r, look=0, head_yaw=.10 + .10 * math.sin(f * .16 + i), head_tilt=.06 * math.sin(f * .25 + 2 * i), bob=.018 * abs(math.sin(f * .32 + i)) * on)
    show(lp > 0, FLAKES); FLAKES.location = (.12 * math.sin(f * .2), 0, 3.4 - .135 * (f - LAPSE[0]))
    a = D2(52) * math.sin(math.tau * 2 * lp); sun.rotation_euler = (Matrix.Rotation(a, 3, "Z") @ SUN0).normalized().to_track_quat("-Z", "Y").to_euler()
NOSE = lambda: head(bb) + bb.ch.head.matrix_world.to_3x3() @ V((.05, -RY * 1.16, -.02))
def shot_gas(f):
    t = f - HISS; snow(1.0); SIG.set(f, 1, 1); sn = 0
    bd = ss((f - BEND) / 9); un = ss((f - UHOH) / 4); at_lever(f, 1, 24, -.60); tip = SIG.tip(LA1)
    if SNIFF <= f < SNIFF + 9: sn = abs(math.sin((f - SNIFF) * .70))                                        # sniff, sniff
    k = ss((f - SNIFF + 6) / 5); e = "happy" if f < SNIFF - 5 else "skeptical" if f < BEND else "confused" if f < UHOH else "shock"
    hr = mix(mix(wp(bb, (-.24, -.06, .70)), wp(bb, (-.24, -.22, .90)), k), wp(bb, (-.20, -.34, .66)), bd); hr = mix(hr, wp(bb, (-.29, -.22, 1.02)), un)
    hl = mix(tip, wp(bb, (.30, -.22, .98)), un)
    bb.pose(f, e, armL=hl, armR=hr, look=1 if SNIFF - 5 <= f < UHOH else 0, head_yaw=lerp(lerp(-.15, .22, k), .10, bd) * (1 - un) - .22 * un, head_nod=lerp(-.10 * sn * k, -.20, bd) * (1 - un) - .10 * sn, head_tilt=.05 * math.sin(f * .1) + .06 * k * (1 - un), lean=lerp(.02 + .05 * k, .52, bd) * (1 - .75 * un), bob=-.13 * bd * (1 - .6 * un) + .012 * sn)
    if un <= 0: grip(bb, f, L=tip)
    MO_E.rotation_euler = (0, .10 * math.sin(f * 1.9) * (sn > 0), 0); MO_E.location = MOP + V((0, 0, .014 * sn))
    gas(f)
def gas(f):
    """wisp: out of the joint, a loop, then its curly end tickles his nose"""
    t = f - HISS; g = eo(t / 17, 1.6); n = NOSE(); a = LEAK + V((0, -.03, .03)); end = n + V((.10, -.05, -.06)); w = f * .16
    def path(u):
        u = u * g; p = a.lerp(end, u ** 1.15); env = math.sin(math.pi * min(1, u)) ; p = p + V((.10 * math.sin(u * 8.5 - w) * env + .10 * env, -.13 * env, .035 * math.sin(u * 11 - w * 1.3) * env))
        q = max(0, (u - .86) / .14); return p + V((-.075 * math.sin(q * 5.0) * q * g, -.02, .075 * (1 - math.cos(q * 5.0)) * .8 * q))
    show(t > 0, *WISP.o); WISP.pose(path, lambda u: (.010 + .030 * math.sin(math.pi * min(1, u * .92 + .10)) ** .8) * min(1, t / 6) * min(1, (1 - u) * 5 + .06) if t > 0 else 0)
    more = ss((f - 838) / 16)
    def bl(i, t_):
        per = 17; q = t_ - i * per / 5
        if q < 0: return None
        if i < 5: u = (q % per) / per; return LEAK + V((.02 + .16 * math.sin(i * 2.1) * u + .03, -.07, .02 + .34 * u)), .055 * math.sin(math.pi * min(1, u * .95 + .05)), i
        a_ = i * 2.5; k = more * (1 + .10 * math.sin(f * .3 + i)); return V((.02 + (.34 + .06 * math.sin(i * 5)) * math.cos(a_), -.42 - .02 * i, .10 + .10 * abs(math.sin(a_)))), .125 * k, .2 * math.sin(f * .1 + i)
    put(GASB, f, HISS, bl)
def shot_boom(f):
    t = f - BLAST; cx = V((-.28, -.62, .92)); snow(1.0); show(False, *WISP.o); off(GASB)
    for i, (o, r) in enumerate(zip(FLASH, (1.10, 1.02, .78, .48))): k = r * eo((t + 1) / 3, 2) * (1 - ss((t - 2) / 3)); o.scale = (max(k, 1e-4),) * 3; o.hide_render = k < .02; o.location = (-.22, -.52 - .02 * i, .80); o.rotation_euler = (0, .12 * t, 0)
    def fb(i, q): a = i * 2.4; e = eo((q + 1) / 5, 2.4); return cx + V((math.cos(a) * .34 * e, -.10, math.sin(a) * .40 * e - .15)), .34 * min(1, (q + 1.5) / 3) * (1 - ss((q - 1.5) / 4)), i
    put(FIRE, f, BLAST, fb)
    def sm_(i, q):
        """a round wall of cloud: opens in four frames, rolls, then thins out from the middle"""
        rr = (((i + .5) / 26) ** .5); a = i * 2.39996; e = eo((q + .6) / 5, 2.6); x, z = math.cos(a) * rr, math.sin(a) * rr; late = 6 + 5.5 * rr + 1.2 * (i % 3); go = ss((q - late) / 9); r = .60 * e + .014 * max(0, q - 4) + .42 * go
        k = (.30 - .07 * rr) * min(1, (q + 1.2) / 4) * (1 - go) * (1 + .05 * math.sin(q * .5 + i)); return cx + V((x * r * 1.02, .10 * (1 - rr) - .02 * (i % 5), z * r * 1.30 + .02 * q + .30 * go * (z > -.2))), k, .30 * math.sin(i) + .03 * q
    put(BOOM, f, BLAST, sm_); stars_at(f, BLAST, cx + V((0, -.40, 0)), .95, .115, 12, 17, .1)
    s = t >= 5; bb.ch.torso.data.materials[0] = SOOTC if s else SHIRT; show(s, *SOOTP)
    # the signal has had enough: arms swing loose, lamp dark and crooked
    sw = math.exp(-max(0, t) / 22); SIG.set(f, 1, 1, lit=() if t > 2 else ("red", "green"))
    if t >= 0:
        for (e, sx), a0, sp in zip(SIG.arm, (D2(80), D2(-28)), (.38, .5)): e.rotation_euler = (0, sx * (a0 + (.95 if sx < 0 else .3) * sw * math.cos(t * sp)), 0)
        SIG.top.rotation_euler = (.05, .13 * ss(t / 4) + .05 * sw * math.sin(t * .6), math.pi + .35 * ss(t / 5)); SIG.r.rotation_euler = (0, .035 * ss(t / 4) + .02 * sw * math.sin(t * .7), 0)
    dz = ss((t - 9) / 8); at_lever(f, 1, 8, -.52); wob = .10 * math.sin(f * .26) * dz; ln = max(0, 1 - abs(f - HAT - 1) / 3)
    bb.pose(f, "shock", nb=True, armL=(.20, -.06, .55), armR=(-.20, -.06, .55), look=0, head_tilt=wob, head_yaw=.05 * math.sin(f * .2), head_nod=.12 * ln, lean=-.03, bob=-.035 * ln, squash=1 - .06 * ln)
    if s: bl = f in (879, 880, 885, 886); bb.ch.face_img.image = SF[1 if bl else 0]; bb.ch.cur_face = None
    if s: q = .30 * math.exp(-max(0, f - 868) / 7) * math.sin(f * 1.4); MO_E.rotation_euler = (0, D2(-8) + q, 0); MO_E.scale = (1.35,) * 3; MO_E.location = MOP + V((-.015, -.006, -.042)); MOR.rotation_euler = (0, D2(-48) + q, 0); MOR.location = MOR0 + V((.004, -.006, .026))
    # the helmet goes up like a cork and comes home
    if t >= 1 and f < HAT: u = (f - BLAST - 1) / (HAT - BLAST - 1); z = 4 * 1.02 * u * (1 - u); HAT_E.location = HATP + V((.05 * math.sin(u * math.pi), 0, z)); HAT_E.rotation_euler = (.10 * math.sin(u * 6), math.tau * ss(u) + .13 * u, 0)
    elif f >= HAT: q = math.exp(-(f - HAT) / 3.0); HAT_E.location = HATP + V((0, 0, .035 * q * abs(math.sin((f - HAT) * .9)))); HAT_E.rotation_euler = (0, .13 + .10 * q * math.sin((f - HAT) * 1.1), 0)
    bpy.context.view_layer.update(); tp = HAT_E.matrix_world @ V((0, 0, RZ * 1.18 + .05))
    def tr(i, q): u = ((f + i * 2.45) % 22) / 22; return (tp + V((.07 * math.sin(u * 7 + i) * u + .06 * u, -.03, .05 + .42 * u)), .085 * math.sin(math.pi * min(1, u * .9 + .1)) * ss((f - HAT + 3) / 5), i) if f >= HAT - 3 else None
    put(TRAIL, f, BLAST, tr); g1.at(1.18, 3.55, -14); g1.pose(f, "shock", armL=(.27, -.12, 1.0), armR=(-.27, -.12, 1.0))

# ================================================================ cameras
CAMS = [(F0, 0, CUT2, (-.10, -4.05, 1.02), (.03, 0, 1.17), 38, (-.10, -5.35, 1.12), (-.06, 0, 1.47), 38, -.5, 4.0, V((-.2, -.1, 1.2)), .1),
        (CUT2, 0, CUT3, (-.10, -3.55, 1.72), (-.25, 0, 2.24), 38, (-.16, -3.35, 1.74), (-.25, 0, 2.26), 38, .8, 3.2, V((-.25, -.2, 2.2)), .2),
        (CUT3, 0, CUT4, (-.32, -5.05, 1.12), (-.14, 0, 1.46), 38, (-.12, -4.85, 1.12), (-.14, 0, 1.46), 38, -.5, 4.0, V((-.3, -.1, 1.2)), .15),
        (CUT4, 0, CUT5, (.28, -5.9, 1.20), (.13, 0, 1.44), 38, (.10, -5.55, 1.18), (.13, 0, 1.45), 38, .5, 4.0, V((0, -.1, 1.2)), .2),
        (CUT5, 0, F1, (-.02, -3.95, 1.10), (-.24, 0, 1.06), 38, (-.16, -3.65, 1.10), (-.25, 0, 1.08), 38, -.6, 3.4, V((-.35, -.2, 1.0)), .1)]
KICKS.append((BLAST, 1.7)); KICKS.append((HAT, .35))
STATE = [None]
def reset(s):
    everyone = (g1, g2, g3, g4); show(False, CAB1.r, CAB2.r, BUS.r, *everyone, LAD, TAPER, *WISP.o, *FLASH, *STARS, FLAKES, *SOOTP); off(GASB, BOOM, FIRE, TRAIL)
    vis = {0: (CAB1.r, BUS.r, g3, g4), 1: (LAD, TAPER), 2: (CAB1.r, g3), 3: (CAB1.r, CAB2.r, g1, g2, g3, g4), 4: (), 5: (g1,)}[s]; show(True, *vis)
    for c in (CAB1, CAB2):
        for i in range(4): [setattr(bpy.data.objects[f"{c.h.n}l{i}{k}"], "hide_render", True) for k in "UD"]
    for h in BUS.h:
        for i in range(4): [setattr(bpy.data.objects[f"{h.n}l{i}{k}"], "hide_render", True) for k in "UD"]
def anim(f):
    s = 0 if f < CUT2 else 1 if f < CUT3 else 2 if f < CUT4 else 3 if f < CUT5 else 4 if f < BLAST else 5
    cams(f, CAMS); reset(s); snow(0) if s < 3 else None; sun.rotation_euler = SUN0.normalized().to_track_quat("-Z", "Y").to_euler(); show(not (s == 0 and f < SWAP), SIG.r); show(False, *SOOTP)
    SIG.top.scale = (1, 1, 1); SIG.top.rotation_euler = (0, 0, 0); SIG.r.rotation_euler = (0, 0, 0); HAT_E.location = HATP; HAT_E.rotation_euler = (0, 0, 0); MO_E.location = MOP; MO_E.rotation_euler = (0, 0, 0); MO_E.scale = (1, 1, 1); MOR.rotation_euler = (0, 0, 0); MOR.location = MOR0; bb.ch.head.data.materials[0] = SKIN; bb.ch.torso.data.materials[0] = SHIRT
    (shot_street, shot_light, shot_pull, shot_month, shot_gas, shot_boom)[s](f)
    if s == 0 and f < SWAP: show(False, SIG.r, *SIG.halo.values())
    if s < 3 or s > 3:                                                        # caps on hats only during the month
        for o in (*HATS, bpy.data.objects["bbs"]): o.hide_render = True
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), len(bpy.data.objects))
    sc.eevee.shadow_pool_size = "128"                                         # a quarter of the shadow memory: same picture, about 0.4 GB less
    run(anim, soft={*WISP.o, *SIG.halo.values()})
