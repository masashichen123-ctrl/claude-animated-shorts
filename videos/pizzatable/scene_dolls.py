# "But every kid knows what it is really for. A garden table for very small dolls." - the ending.
# Room: the parents pull out their slices, the girl snatches the little table, winks and runs out through the garden door. Garden: the table life-size for three dolls; her huge face comes up behind them, her hand sets down a second table.
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl, _WH, _BK
import char3d as C
from char3d import FACES
from PIL import Image, ImageDraw

# ================================================================ timing (TIMING.md)
F0, F1 = 855, 1025                  # on screen 859-1025
REACH, GRAB = 866, 873              # her hand darts in ... and has it ("kid" 875)
SNAP = 881                          # the cheese strings break ("knows" 883)
SHOW = 885                          # held up beside her cheek
WINK = (889, 899)                   # "what it" 891-899
HOP = (900, 907)                    # down from the stool, turning ("is really" 903-907)
RUN = (907, 929)                    # out through the door ("for" 914)
SL_D, SL_M = 868, 871               # dad and mum pull their slices
CUT = 929                           # the garden ("A" 931, "garden table" 935-940)
SIP = (938, 954)                    # one doll drinks her tea
RISE = (949, 961)                   # the giant face comes up behind ("very" 958, "small" 964)
WAVE = 971                          # the dolls wave ("dolls" 973)
SET2 = (976, 991)                   # a second table comes down
FLY = (996, 1008)                   # the ladybird moves to its own table

def k1(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)

# ================================================================ faces and textures of this file
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
def _wink(im, d, b, lk):
    F.eye_dot(d, -.25, -.04, 0, .105, .155); F.ell(d, -.28, -.10, .030, .034, fill=F.WHITE); F.brow(d, -.27, -.40, -1, 0, -.02, .06)
    F.stroke(d, [(.13, -.08), (.27, .03), (.43, -.06)], .085, taper=.5); F.brow(d, .28, -.24, 1, .03, .03, .02); F.open_mouth(im, .04, .22, .30, .22, teeth=.08)
def _joy(im, d, b, lk):
    """huge delighted eyes on the dolls below"""
    for s in (-1, 1):
        x, y = s * .26, -.05
        if b: F.eye_happy(d, x, y)
        else: F.ell(d, x, y, .195, .205, fill=F.WHITE, outline=F.INK, width=.042); F.ell(d, x - s * .01 + .05 * lk, y + .055, .115, .125); F.ell(d, x - .045 + .05 * lk, y + .010, .042, .046, fill=F.WHITE); F.ell(d, x + .04 + .05 * lk, y + .10, .020, .022, fill=F.WHITE)
        F.brow(d, x, -.42, s, -.02, -.02, .06)
    F.open_mouth(im, .01, .22, .36, .24, teeth=.08)
_face("dl_wink", _wink); _face("dl_joy", _joy)
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size * 2, size * 2)); fn(ImageDraw.Draw(im), size * 2); q = f"{p}.{os.getpid()}.png"; im.resize((size, size), Image.LANCZOS).save(q); os.replace(q, p)
    return p
def _ging(d, S):
    c = {0: "#fff6ea", 1: "#f0837a", 2: "#d8342f"}
    for i in range(8):
        for j in range(8): d.rectangle((i * S / 8, j * S / 8, (i + 1) * S / 8, (j + 1) * S / 8), fill=c[i % 2 + j % 2])
def _wall(d, S):
    d.rectangle((0, 0, S, S), fill="#f6b04a")
    for i in range(4): d.rectangle((i * S / 4, 0, i * S / 4 + S / 8, S), fill="#fbbf62")
    for i in range(4):
        for j in range(4):
            x, y, r = (i + .25) * S / 4, (j + .25 + .5 * (i % 2)) * S / 4, S * .020
            for k in range(5): a = math.tau * k / 5; X, Y = x + r * math.cos(a), y + r * math.sin(a); d.ellipse((X - r * .7, Y - r * .7, X + r * .7, Y + r * .7), fill="#fff0c8")
            d.ellipse((x - r * .6, y - r * .6, x + r * .6, y + r * .6), fill="#e8693c")
SH = (.62, .56, .78); SHG = (.45, .60, .72)
GING = T.toon("dl_ging", "#ffffff", tex=tex("dl_ging", 512, _ging), shadow=SH); WALLP = T.toon("dl_wall", "#ffffff", tex=tex("dl_wall", 512, _wall), shadow=SH); FLOORM = T.toon("dl_floor", "#ffffff", tex=P.planks("dl_floor", "#c9803f", "#8a4f2a", 6, size=512, nails=False), shadow=SH)
TRIM = T.toon("dl_trim", "#fff8ea", shadow=(.72, .70, .90)); TEALW = T.toon("dl_teal", "#2f9d95", shadow=SH); CLOUDM = T.toon("dl_cloud", "#ffffff", shadow=(.80, .86, 1.0), soft=.25, ao=False, grad=0, emit=.25)
GR = T.toon("dl_grass", "#ffffff", tex=P.plaster("dl_grass", "#6fc447", seed=71, cracks=0, patches=0), shadow=SHG); HEDGE = T.toon("dl_hedge", "#ffffff", tex=P.leaves("dl_hedge", "#3f8f3f", seed=81), shadow=(.40, .50, .72))
def sf(n, c, **k): return soft("dl_" + n, c, shade=(.64, .56, .74), lo=0., hi=1.2, **k)
INKT = T.flat("limb_ink", INK); BULB = T.flat("dl_bulb", "#fff0a8", 1.25); LEAFM = sf("leaf", "#4fae45"); STEMM = sf("stem", "#4a9a3c"); PETALM = sf("petal", "#ffffff"); YOLK = sf("yolk", "#ffc426"); CAPR = sf("capr", "#e8382f", gloss=.5); STALK = sf("stalk", "#fff0d8"); WOODL = sf("woodl", "#e0a860")
def par(root, *ps):
    """(object, outline) pairs under one root"""
    for o, ol in ps: o.parent = root; ol and _hull(o, ol, taper=0.0)
    return root

# ================================================================ shared far background
T.box("ground", (300, 200, .1), (0, 80, -.13), tc("#74c446"), c=FAR)
TREEM = [T.toon(f"dl_tree{i}", c, shadow=(.42, .62, .66), soft=.12, ao=False) for i, c in enumerate(("#7ccb52", "#5fb84c", "#93d860"))]
for i, (x, y, h, r) in enumerate(((-4.4, 12, 2.0, 1.7), (-1.5, 15, 2.2, 1.7), (1.3, 13.5, 1.9, 1.5), (4.2, 12, 2.2, 1.8), (7.5, 15, 2.6, 2.1), (-8, 15, 2.6, 2.1))): tree(f"tr{i}", x, y, h, FAR, r, i, low=True)
for i, o in enumerate(q for q in bpy.data.objects if q.name.startswith("tr") and q.type == "MESH"): o.data.materials[0] = TREEM[i % 3] if "_c" in o.name else tc("#a8683a")
for i, a in enumerate(((-15, 110, 38, 5), (13, 120, 42, 6), (32, 112, 32, 6), (-34, 116, 30, 7))): cloud(f"cl{i}", *a, 310 + i)
for o in bpy.data.objects:
    if o.name.startswith("cl") and o.type == "MESH" and o.data.materials and o.data.materials[0].name == "cloud": o.data.materials[0] = CLOUDM

# ================================================================ SET A: the dining room
_mark = set(bpy.data.objects); TT = .64                      # table top
fl = T.box("floor", (9, 8.6, .08), (0, -1.6, -.04), FLOORM); T.uv_box(fl, 1.4)
YW, DW, DH = 2.70, .58, 1.86                                 # back wall, half width and height of the garden door
for s in (-1, 1): o = T.box(f"wl{s}", (3.6, .14, 3.6), (s * (DW + 1.8), YW + .07, 1.8), WALLP, c="noline"); T.uv_box(o, 1.2)
o = T.box("wlt", (2 * DW, .14, 3.6 - DH), (0, YW + .07, (3.6 + DH) / 2), WALLP, c="noline"); T.uv_box(o, 1.2)
for s in (-1, 1):
    T.box(f"drj{s}", (.11, .22, DH + .06), (s * (DW + .02), YW + .02, (DH + .06) / 2), TRIM); T.box(f"skb{s}", (3.4, .05, .14), (s * (DW + 1.78), YW - .02, .07), TRIM)
    for i, (x0, sz) in enumerate(((0, (.07, .05, DH)), (.50, (.07, .05, DH)))): T.box(f"dl{s}{i}", sz, (s * (DW + .02), YW + .20 + x0, DH / 2), TRIM)      # door leaves, swung out into the garden
    for i, z in enumerate((.05, .62, 1.22, DH - .05)): T.box(f"dlr{s}{i}", (.05, .50, .08), (s * (DW + .02), YW + .45, z), TRIM)
T.box("drt", (2 * DW + .30, .24, .12), (0, YW + .02, DH + .05), TRIM); T.box("mat", (.95, .5, .025), (0, YW - .45, .0125), TEALW)
o = T.box("patio", (9, 1.4, .06), (0, YW + .80, -.05), T.toon("dl_pat", "#ffffff", tex=P.tiles("dl_pat", "#f0d6a4", "#c9a878", 5, bond=.5, seed=4), shadow=SH)); T.uv_box(o, 1.3)
for i in range(7): o = blob(f"hd{i}", (.8, .5, .62), (-3.0 + i, 7.6 + .2 * (i % 2), .35), HEDGE, "far", 40 + i)
for i in range(-14, 15): T.box(f"fn{i}", (.16, .04, .74), (i * .26, 6.6, .32), TRIM, c="far")
T.box("fnr", (7.6, .05, .08), (0, 6.65, .45), TRIM, c="far")
for i in range(15):                                           # bunting over the door
    x = -1.68 + .24 * i; z = 2.34 + .22 * (x / 1.68) ** 2; bm = bmesh.new(); bm.faces.new([bm.verts.new(q) for q in ((-.095, 0, 0), (.095, 0, 0), (0, 0, -.21))]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.008); c = ("#e8453c", "#2f9d95", "#ff7fb0", "#2f7fd6", "#ffffff")[i % 5]; o = T.mesh_obj(f"bun{i}", bm, sf("bu" + c[1:], c), "noline", smooth=False); o.location = (x, YW - .06, z); o.rotation_euler = (0, -.26 * x / 1.68, 0); _hull(o, .007, taper=0.0)
    if i < 14: x2 = x + .24; rod(f"bur{i}", V((x, YW - .055, z)), V((x2, YW - .055, 2.34 + .22 * (x2 / 1.68) ** 2)), .007, INKT, c="noline")
rr = random.Random(4)
def flower(n, x, y, h, r, col):
    e = _em(n); e.location = (x, y, 0); L = [(rod(n + "s", V((0, 0, 0)), V((.02, 0, h)), r * .16, STEMM, c="noline"), 0)]
    for k in range(6): a = math.tau * k / 6; L.append((T.ell(f"{n}p{k}", (r * .42, r * .18, r * .42), (.02 + math.cos(a) * r * .6, -.02, h + math.sin(a) * r * .6), sf("fp" + col[1:], col), c="noline", seg=12, rings=6), 0))
    L.append((T.ell(n + "c", (r * .36, r * .25, r * .36), (.02, -.05, h), YOLK, c="noline", seg=12, rings=6), 0)); return par(e, *L)
for i in range(16): s = (-1) ** i; flower(f"rf{i}", s * rr.uniform(.50, 1.6), YW + rr.uniform(1.6, 4.0), rr.uniform(.35, .75), rr.uniform(.10, .15), ("#ff5f9e", "#ffffff", "#ffd23f", "#b06be0")[i % 4])
# round the walls: shelf with a cat and books, shelf with plants, pictures, hanging lamps
def shelf(n, x, z): T.box(n, (.95, .26, .05), (x, YW - .13, z), T.toon("dl_oak", "#b9743c", shadow=SH)); [T.box(f"{n}b{s}", (.04, .18, .10), (x + s * .34, YW - .09, z - .07), T.toon("dl_oak", "#b9743c", shadow=SH)) for s in (-1, 1)]
shelf("sh0", -1.20, 1.16); shelf("sh1", 1.20, 1.16)
def cat():
    r = _em("cat"); m = sf("cat", "#ff9a3c"); L = []
    for n, s, l in (("b", (.20, .13, .125), (.02, 0, .11)), ("h", (.105, .092, .088), (-.17, -.06, .13))): L.append((T.ell("cat_" + n, s, l, m, c="noline", seg=24, rings=14), .009))
    for s in (-1, 1):
        L.append((T.cyl(f"cate{s}", .036, .07, (-.17 + .055 * s, -.055, .215), m, c="noline", seg=10, r2=.003), .007))
        L.append((T.ell(f"caty{s}", (.024, .012, .030), (-.17 + .040 * s, -.147, .145), INKT, c="noline", seg=12, rings=8), 0))
    L.append((T.ell("catn", (.013, .010, .010), (-.17, -.154, .115), sf("catn", "#e2556a"), c="noline", seg=10, rings=6), 0)); pr = None
    for i in range(9):
        p = V((.20 + .05 * math.sin(i * .5), -.05 - .02 * i ** .5, .09 - .045 * i))
        if pr: L.append((rod(f"catt{i}", pr, p, .024, m, c="noline"), .006))
        pr = p
    return par(r, *L)
CAT = cat(); CAT.location = (-1.02, YW - .16, 1.185); CAT.rotation_euler = (0, 0, .25)
for i, (c, h) in enumerate((("#d8463c", .26), ("#2f7fd6", .30), ("#ffd23f", .24), ("#4fae6a", .28))): o = T.box(f"bk{i}", (.055, .16, h), (-1.60 + .062 * i, YW - .13, 1.185 + h / 2), T.toon("dl_bk" + c[1:], c, shadow=SH))
def potplant(n, x, y, z, k, col, kind=0):
    e = _em(n); e.location = (x, y, z); e.scale = (k,) * 3; L = [(lathe(n + "p", [(0, 0), (.09, 0), (.125, .17), (.14, .17), (.14, .21), (.11, .21), (.10, .17), (0, .17)], sf("pot" + col[1:], col), "noline", 28), .009)]
    for i in range(11): a = i * 2.4; t = .35 + .10 * (i % 4); q = T.ell(f"{n}l{i}", (.055, .016, .17), (.10 * math.cos(a) * t * 2, .10 * math.sin(a) * t * 2, .30 + .035 * (i % 3)), LEAFM, c="noline", seg=12, rings=8); q.rotation_euler = (-math.sin(a) * t * 1.7, math.cos(a) * t * 1.7, 0); L.append((q, .008))
    return par(e, *L)
potplant("pp0", .98, YW - .15, 1.185, 1.0, "#2f7fd6"); potplant("pp1", 1.34, YW - .15, 1.185, .8, "#ff7fb0")
for i, (x, c1, c2) in enumerate(((-1.22, "#7fd0e8", "#ff8a5a"), (1.20, "#ffe08a", "#5fb884"))): T.box(f"pc{i}", (.44, .04, .36), (x, YW - .02, 1.78), TEALW); T.box(f"pd{i}", (.36, .05, .28), (x, YW - .025, 1.78), tc(c1)); T.ell(f"pe{i}", (.10, .02, .10), (x, YW - .05, 1.78), tc(c2), c="noline", seg=20, rings=10)
for i, x in enumerate((-.66, .66)):
    rod(f"lpw{i}", V((x, 1.3, 1.95)), V((x, 1.3, 3.6)), .010, INKT, c="noline"); o = lathe(f"lps{i}", [(.03, .20), (.06, .19), (.20, 0), (.185, 0), (.03, .17)], sf("lps", "#e8453c", gloss=.4), "noline", 32); o.location = (x, 1.3, 1.77); _hull(o, .008, taper=0.0); q = T.ell(f"lpb{i}", (.075,) * 3, (x, 1.3, 1.775), BULB, c="noline", seg=16, rings=10)
    for z_ in (o, q, *o.children): z_.visible_shadow = False
# the family table
o = T.box("tcl", (1.04, 1.52, .035), (0, -.34, TT - .0175), GING, c="noline"); T.uv_box(o, .62); _hull(o, .008, taper=0.0)
bm = bmesh.new(); n = 84; pr = [(x, -1.105) for x in np.linspace(-.525, .525, 30)]; pl = [(-.525, y) for y in np.linspace(.42, -1.105, 26)][:-1] + pr + [(.525, y) for y in np.linspace(-1.105, .42, 26)][1:]; R = []
for i, (x, y) in enumerate(pl): w = .022 * math.sin(i * .95); nx, ny = (0, -1) if abs(y + 1.105) < 1e-6 else (math.copysign(1, x), 0); R.append([bm.verts.new((x + nx * w * q, y + ny * w * q, TT - .01 - .34 * q)) for q in (0, .33, .66, 1)])
for p, q in zip(R, R[1:]): [bm.faces.new((p[j], p[j + 1], q[j + 1], q[j])) for j in range(3)]
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("tcs", bm, GING, "noline"); T.uv_box(o, .62); o.data.materials[0].use_backface_culling = False
for x in (-.42, .42):
    for y in (-.98, .30): T.box(f"tl{x}{y}", (.07, .07, TT - .03), (x, y, (TT - .03) / 2), T.toon("dl_oak", "#b9743c", shadow=SH))
STZ = .30; o = _cyl("stl", .19, .05, (-.03, .60, STZ - .025), sf("stool", "#2f9d95")); _hull(o, .008, taper=0.0)
for i in range(3): a = math.tau * (i / 3 + .25); o = rod(f"stg{i}", V((-.03 + .11 * math.cos(a), .60 + .11 * math.sin(a), STZ - .04)), V((-.03 + .19 * math.cos(a), .60 + .19 * math.sin(a), 0)), .020, WOODL, c="noline")
def glass(n, x, y, col):
    e = _em(n); e.location = (x, y, TT); return par(e, (lathe(n + "g", [(0, .0), (.042, 0), (.056, .13), (0, .13)], sf("jc" + col[1:], col, gloss=.6), "noline", 24, True), .006), (lathe(n + "r", [(.053, .13), (.059, .165), (.053, .165), (.049, .13)], sf("glrim", "#dff2ff", gloss=.6), "noline", 24, True), .004), (rod(n + "s", V((.01, 0, .10)), V((-.045, 0, .25)), .008, sf("strw", "#ffffff"), c="noline"), .003))
glass("g0", -.37, -.76, "#ff8a2b"); glass("g1", .37, -.80, "#e8385a"); glass("g2", .40, .27, "#ff8a2b")
for i, x in enumerate((-.14, .16)): e = _em(f"plt{i}"); e.location = (x * 1.05, -.90, TT); par(e, (lathe(f"pl{i}", [(0, .008), (.08, .008), (.125, .024), (.125, .030), (.075, .014), (0, .014)], sf("plate", "#8fd8f0", gloss=.5), "noline", 36, True), .005), (lathe(f"pn{i}", [(0, .05), (.05, .045), (.055, .016), (0, .016)], sf("nap", "#ffd23f"), "noline", 5), .004))
# the pizza, cut in eight; two slices come out
PC, PR_ = V((0, -.13, TT)), .47; SLA = {"d": D2(180 + 10), "m": D2(-10)}; HW = math.pi / 8
def cut_pizza():
    src = pizza("pzs", PR_, pepperoni=11, basil=8, olives=7, seed=4); bpy.context.view_layer.update(); L = [o for o in src.children if o.type == "MESH"]; out = {}
    def wedge(bm, a, mats):
        for o in L:
            b = bmesh.new(); b.from_mesh(o.data); b.transform(o.matrix_world)
            for t, sg in ((a - HW, -1), (a + HW, 1)):
                no = V((-math.sin(t), math.cos(t), 0)) * sg; g = bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=no * -.0025, plane_no=no, clear_outer=True); e = [q for q in g["geom_cut"] if isinstance(q, bmesh.types.BMEdge) and q.is_valid]
                if e: bmesh.ops.holes_fill(b, edges=e, sides=0)
            if len(b.faces):
                m = o.data.materials[0]; mats.append(m) if m not in mats else None; k = mats.index(m)
                for q in b.faces: q.material_index = k
                me = bpy.data.meshes.new("tmp"); b.to_mesh(me); bm.from_mesh(me); bpy.data.meshes.remove(me)
            b.free()
    for key, A in (("rest", [SLA["m"] + math.pi / 4 * i for i in range(1, 8)]), ("d", [SLA["d"]]), ("m", [SLA["m"]])):
        if key == "rest": A = [math.pi / 8 * 0 + SLA["m"] + math.pi / 4 * i for i in (1, 2, 3, 5, 6, 7)]
        bm, mats = bmesh.new(), []; [wedge(bm, a, mats) for a in A]
        if key != "rest": bmesh.ops.translate(bm, verts=bm.verts[:], vec=V((-math.cos(A[0]) * PR_, -math.sin(A[0]) * PR_, 0))); bmesh.ops.rotate(bm, verts=bm.verts[:], matrix=Matrix.Rotation(-A[0], 3, "Z"))      # slice: crust at the origin, tip along -x
        o = T.mesh_obj("pz_" + key, bm, mats, "noline"); _hull(o, .006, taper=0.0); out[key] = o
    for o in [*src.children_recursive, src]: bpy.data.objects.remove(o)
    return out
SLA["d"] = SLA["m"] + math.pi                                 # opposite each other on the same grid of cuts
PZ = cut_pizza(); PZ["rest"].location = PC
e = _cyl("board", PR_ + .035, .014, (*PC.xy, TT + .007), WOODL); _hull(e, .006, taper=0.0); PZZ = TT + .014; PZ["rest"].location.z = PZZ
class Strings:
    """cheese strands between two moving things; they thin out and snap"""
    def __init__(s, n, k): s.o = [[rod(f"{n}{i}{h}", V((0, 0, 0)), V((0, 0, 1)), .01, CHEESE, c="noline") for h in (0, 1)] for i in range(k)]
    def put(s, pairs, f, f0, fs):
        for i, (o, (a, b)) in enumerate(zip(s.o, pairs)):
            t = fs + (i % 3) - 1; r = lerp(.013, .0045, ss((f - f0) / max(1, t - f0))); u = max(0, f - t) / 4; vis = f >= f0 and u < 1; m = a.lerp(b, .5)
            for q, e in zip(o, (a, b)): q.hide_render = not vis; T.stick(q, e, e.lerp(m, max(.02, 1 - u)) - V((0, 0, .06 * u)), r)
STT, STD, STM = Strings("stt", 5), Strings("std", 3), Strings("stm", 3)
TS = .30; TA = tiny_table("tta", ol=.022); TA.scale = (TS,) * 3
for o in TA.children_recursive: o.visible_shadow = True
DD, MM, GL = dad(), mum(), girl(); PUFF = puffs(6)
ROOM = [o for o in bpy.data.objects if o not in _mark]

# ================================================================ SET B: the garden, seen by a doll
_mark = set(bpy.data.objects); GS = .84 * 4.5                # scale of the girl down here
def gz(x, y): return .92 * math.exp(-((y - 2.75) / .80) ** 2) * (1 - .25 * ss((abs(x) - 1.4) / 2)) + .025 * math.sin(x * 2.1 + y) * ss((abs(y) - 1.2) / 1) * ss((y + 9) / 2)
bm = bmesh.new(); nx, ny = 44, 60; G = [[bm.verts.new((x, y, gz(x, y))) for x in np.linspace(-9, 9, nx + 1).tolist()] for y in np.linspace(-4.4, 11, ny + 1).tolist()]
for p, q in zip(G, G[1:]): [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for i in range(nx)]
o = T.mesh_obj("lawnb", bm, GR, "noline"); T.uv_box(o, 1.6)
rr = random.Random(12)
def blades(n, pts, col, h0, h1, w=.022):
    """long curved blades of grass"""
    bm = bmesh.new()
    for x, y in pts:
        z = gz(x, y) - .02
        for k in range(rr.randint(3, 5)):
            a, H, b, W_ = rr.uniform(-.5, .5), rr.uniform(h0, h1), rr.uniform(-.22, .22), w * rr.uniform(.8, 1.4); X = x + rr.uniform(-.07, .07); L = []
            for j in range(5): u = j / 4; c = V((X + (a * u * u) * H, y - .10 * u * u + b * .1, z + H * u * (1 - .15 * abs(a) * u))); t = W_ * (1 - u) ** .7; L.append((bm.verts.new(c - V((t, 0, 0))), bm.verts.new(c + V((t, 0, 0)))) if j < 4 else (bm.verts.new(c),))
            for p, q in zip(L, L[1:]): bm.faces.new((p[0], p[1], q[1], q[0]) if len(q) == 2 else (p[0], p[1], q[0]))
    o = T.mesh_obj(n, bm, T.toon("dl_bl" + col[1:], col, shadow=SHG, ao=False), "noline", smooth=False); o.visible_shadow = False; o.data.materials[0].use_backface_culling = False
def spots(n, x0, x1, y0, y1, keep=lambda x, y: True):
    L = []
    while len(L) < n:
        x, y = rr.uniform(x0, x1), rr.uniform(y0, y1)
        if keep(x, y): L.append((x, y))
    return L
CLEAR = lambda x, y: not (abs(x) < 1.35 and -1.75 < y < 1.35)
for i, c in enumerate(("#4fa336", "#8fd648", "#63bb3e")):
    blades(f"bla{i}", spots(70, -3.2, 3.2, -1.9, 2.0, CLEAR), c, .16, .42); blades(f"blb{i}", spots(60, -3.4, 3.4, -2.2, 1.5), c, .05, .10, .016)
    blades(f"blc{i}", [q for q in spots(46, -3.6, 3.6, 2.0, 3.3) if abs(q[0] - .3) > 1.35 or q[1] < 2.0], c, .25, .75, .035); blades(f"bld{i}", spots(40, -5, 5, 4.6, 8), c, .7, 1.8, .07)
for i, c in enumerate(("#3f9330", "#7ccf3e", "#58b038")):
    blades(f"blf{i}", spots(34, -1.5, 1.7, -3.55, -2.35), c, .14, .34, .026); blades(f"blg{i}", spots(40, -1.6, 1.8, -2.4, -1.5), c, .06, .15, .018)
SWAY = []
def daisy(n, x, y, h, r, tilt=0.0, col=None):
    z = gz(x, y); kk = min(1, r / .28); e = _em(n); e.location = (x, y, z - .03); L = []; pts = [V((tilt * h * (j / 6) ** 2, 0, h * j / 6)) for j in range(7)]
    for j, (a, b) in enumerate(zip(pts, pts[1:])): L.append((rod(f"{n}s{j}", a, b, .036 * r / .36, STEMM, c="noline"), 0))
    R_ = Euler((math.pi / 2 - .38, 0, tilt * .4)).to_matrix(); c = pts[-1] + V((0, -.05, 0)); m = sf("pt" + col[1:], col) if col else PETALM
    for k in range(13): t = math.tau * k / 13; q = T.ell(f"{n}p{k}", (r * .42, r * .155, .020), c + R_ @ V((math.cos(t) * r * .66, math.sin(t) * r * .66, .012 * (k % 2))), m, c="noline", seg=14, rings=6); q.rotation_euler = (R_ @ Matrix.Rotation(t, 3, "Z")).to_euler(); L.append((q, .010 * kk))
    q = T.ell(n + "c", (r * .34, r * .34, r * .20), c + R_ @ V((0, 0, .02)), YOLK, c="noline", seg=22, rings=12); q.rotation_euler = R_.to_euler(); L.append((q, .010 * kk))
    for i, s in enumerate((-1, 1)): q = T.ell(f"{n}l{i}", (.20 * kk, .07 * kk, .018 * kk), (s * .17 * kk + pts[2 + i].x, 0, h * (.26 + .2 * i)), LEAFM, c="noline", seg=14, rings=6); q.rotation_euler = (.3, -s * .55, 0); L.append((q, .009 * kk))
    par(e, *L); SWAY.append((e, rr.uniform(0, 6))); return e
for i, a in enumerate(((1.62, 1.35, 1.75, .36, .10), (-1.62, .95, 1.25, .30, -.12), (1.95, .55, 1.15, .28, .10, "#ff9ac4"), (-1.85, 2.3, 2.1, .42, -.06, "#ff9ac4"), (-.95, 1.95, 1.55, .32, -.05), (2.5, 2.6, 2.3, .46, .1), (-2.7, 3.6, 2.9, .55, 0), (2.9, 4.6, 3.3, .62, .05, "#c79aff"), (-1.3, 5.2, 3.6, .62, -.05), (-3.3, 1.4, 1.6, .36, 0, "#ffd23f"))): daisy(f"da{i}", *a[:5], *a[5:])
for i, (x, y, h, r, c) in enumerate(((-.78, -2.35, .30, .115, "#ff7fb0"), (-.50, -2.75, .20, .085, "#ffffff"), (.62, -2.75, .24, .10, "#ffd23f"), (.20, -2.55, .17, .075, "#c79aff"), (-1.05, -1.75, .36, .125, "#ffffff"), (1.02, -2.25, .28, .11, "#ff9ac4"), (-.15, -3.0, .16, .070, "#ffd23f"), (.42, -3.15, .18, .075, "#ff7fb0"), (-.62, -3.2, .17, .07, "#c79aff"))): daisy(f"ds{i}", x, y, h, r, .05 * (-1) ** i, None if c == "#ffffff" else c)
def shroom(n, x, y, h, r, k=1.0, z=None):
    """red toadstool with white dots, cap top at height h"""
    e = _em(n); e.location = (x, y, gz(x, y) - .01 if z is None else z); ch = r * .62; zz = h - ch
    cp = [(r * math.cos(a) ** .8 if a < 1.5 else 0, zz + ch * math.sin(a)) for a in [math.pi / 2 * i / 12 for i in range(13)]]; L = [(lathe(n + "c", [(0, zz + .02), (r * .9, zz - .02), *cp], CAPR, "noline", 40, True), .012), (lathe(n + "s", [(0, 0), (r * .42, 0), (r * .30, zz * .6), (r * .34, zz + .03), (0, zz + .03)], STALK, "noline", 26, True), .010)]
    for i in range(11):
        u, a = (.30, .62, .85)[i % 3] + .02, i * 2.4; q = r * math.cos(u) ** .8; q = r * math.cos(math.asin(min(1, 1 - u * .95))) ** .8 if False else r * u; zq = zz + ch * math.sqrt(max(0, 1 - (u ** 1.25) ** 2)); d = T.ell(f"{n}d{i}", (r * .12, r * .12, r * .05), (q * math.cos(a), q * math.sin(a), zq), PETALM, c="noline", seg=14, rings=8); d.rotation_euler = V((math.cos(a) * u, math.sin(a) * u, 1.05 - u * .6)).to_track_quat("Z", "Y").to_euler(); L.append((d, 0))
    return par(e, *L)
shroom("mr0", -1.36, 1.55, .92, .42); shroom("mr1", -1.74, 1.30, .56, .26); shroom("mr2", 2.05, 1.75, .80, .36); shroom("mr3", 1.72, -.15, .40, .19)
# table, tea things, cheese smear
TB = tiny_table("ttb", ol=.012); T2 = tiny_table("ttc", ol=.012); HT = .52
CUPC = ("#ff7fb0", "#38bcd0", "#ffc531")
def cup(n, col, tea=True):
    e = _em(n); m = sf("cup" + col[1:], col, gloss=.6); return par(e, (lathe(n + "b", [(0, .0), (.034, 0), (.062, .035), (.070, .095), (.062, .095), (.055, .072), (0, .072)], m, "noline", 28, True), .007), (torus(n + "h", .028, .010, (.082, 0, .052), (math.pi / 2, 0, 0), m, c="noline", seg=18, rs=8), .005), (_cyl(n + "t", .054, .006, (0, 0, .076), sf("tea", "#b5602a")), 0))
CUPS = [cup(f"cu{i}", c) for i, c in enumerate(CUPC)]; CUPH = [V((-.355, -.10, HT)), V((.355, -.10, HT)), V((.14, .33, HT))]
for i, p in enumerate(CUPH): e = _em(f"sc{i}"); e.location = p; par(e, (lathe(f"scr{i}", [(0, .004), (.05, .004), (.092, .016), (.092, .022), (0, .010)], sf("cup" + CUPC[i][1:], CUPC[i], gloss=.6), "noline", 30, True), .005)); p.z += .010
OL = _em("olive"); OL.location = (.03, .02, HT); par(OL, (lathe("olp", [(0, .0), (.05, 0), (.03, .03), (.145, .055), (.145, .064), (0, .05)], sf("cakest", "#ff9ac4", gloss=.4), "noline", 36, True), .006), (T.ell("olo", (.105, .105, .092), (0, 0, .145), sf("olg", "#8fae2e", gloss=.7), c="noline", seg=30, rings=18), .008), (_cyl("olh", .036, .02, (0, -.086, .172), sf("olr", "#e8382f"), (math.pi / 2 - .5, 0, 0)), .005), (rod("olk", V((0, 0, .22)), V((0, 0, .285)), .008, WOODL, c="noline"), .004), (T.ell("olf", (.020, .020, .020), (0, 0, .29), CAPR, c="noline", seg=10, rings=8), .004))
SMX, SMY = .17, -.462
SM0 = _em("smear"); par(SM0, (lathe("sma", [(0, .022), (.07, .020), (.105, .008), (.11, 0), (0, 0)], CHEESE, "noline", 28, True), .006)); SM0.location = (SMX - .02, SMY + .075, HT + .002); SM0.scale = (1.25, .95, 1)
SMD = lathe("smd", [(0, .0), (.045, .0), (.040, -.05), (.022, -.14), (.018, -.22), (.034, -.29), (.030, -.325), (0, -.340)], CHEESE, "noline", 24, True); SMD.location = (SMX, SMY - .022, HT + .020); SMD.scale.y = .8; _hull(SMD, .007, taper=0.0)
# cocktail umbrella as a parasol
PX, PY = -.70, .72; UM = _em("umb"); UM.location = (PX, PY, 0); UM.rotation_euler = (0, .09, 0); bm = bmesh.new(); n = 48; tp = bm.verts.new((0, 0, 2.06)); R = []
for q, (r, z) in enumerate(((.22, 1.965), (.44, 1.85), (.62, 1.735))): R.append([bm.verts.new((r * math.cos(math.tau * i / n) * (1 - .05 * q / 2 * abs(math.sin(math.pi * i / 6))), r * math.sin(math.tau * i / n) * (1 - .05 * q / 2 * abs(math.sin(math.pi * i / 6))), z + .018 * q * abs(math.sin(math.pi * i / 6)))) for i in range(n)])
for i in range(n):
    j = (i + 1) % n; k = (i // 6) % 2; bm.faces.new((tp, R[0][i], R[0][j])).material_index = k
    for p, q in zip(R, R[1:]): bm.faces.new((p[i], q[i], q[j], p[j])).material_index = k
bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); can = T.mesh_obj("umc", bm, [sf("um0", "#ff4f8a"), sf("um1", "#ffe14a")], "noline", smooth=False)
par(UM, (can, .011), (rod("ump", V((0, 0, -.05)), V((0, 0, 2.14)), .020, WOODL, c="noline"), .007), (T.ell("umt", (.038, .038, .038), (0, 0, 2.13), CAPR, c="noline", seg=16, rings=10), .007), *[(rod(f"umr{i}", V((0, 0, 1.72)), V((.42 * math.cos(math.tau * i / 8), .42 * math.sin(math.tau * i / 8), 1.835)), .008, WOODL, c="noline"), 0) for i in range(8)])
# ladybird guest
LB = _em("lady"); LBW = []; L = [(T.ell("lbb", (.120, .095, .070), (0, 0, .062), INKT, c="noline", seg=22, rings=12), 0), (T.ell("lbh", (.050, .056, .050), (.125, 0, .075), INKT, c="noline", seg=18, rings=10), 0)]
for s in (-1, 1):
    L += [(T.ell(f"lbe{s}", (.022, .022, .026), (.152, s * .030, .098), _WH, c="noline", seg=14, rings=8), .003), (T.ell(f"lbp{s}", (.010, .010, .012), (.168, s * .036, .102), _BK, c="noline", seg=10, rings=6), 0), (rod(f"lba{s}", V((.14, s * .02, .11)), V((.19, s * .05, .185)), .006, INKT, c="noline"), 0), (T.ell(f"lbn{s}", (.013,) * 3, (.19, s * .05, .187), INKT, c="noline", seg=10, rings=6), 0)]
    w = _em(f"lbw{s}"); w.parent = LB; w.location = (.075, s * .008, .10); bm = T.bm_sphere(1, 28, 16); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, -.35), plane_no=(0, 0, -1), clear_outer=True); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, s * .03, 0), plane_no=(0, -s, 0), clear_outer=True)
    for v in bm.verts: v.co = V((v.co.x * .132 - .075, v.co.y * .108 - s * .008, v.co.z * .090 + .066 - .10))
    q = T.mesh_obj(f"lbs{s}", bm, sf("lady", "#f0352b", gloss=.6), "noline"); par(w, (q, .005))
    for k, (x, y) in enumerate(((.035, .048), (-.035, .060), (-.080, .028))): z = .090 * math.sqrt(max(0, 1 - (x / .132) ** 2 - (y / .108) ** 2)); d = T.ell(f"lbd{s}{k}", (.021, .021, .008), (x - .075, s * (y - .008), z + .066 - .10), INKT, c="noline", seg=12, rings=6); d.rotation_euler = V((x / .132 ** 2, s * y / .108 ** 2, z / .09 ** 2)).to_track_quat("Z", "Y").to_euler(); par(w, (d, 0))
    LBW.append((w, s)); L += [(rod(f"lbl{s}{k}", V((-.05 + .06 * k, s * .06, .05)), V((-.06 + .075 * k, s * .118, .0)), .008, INKT, c="noline"), 0) for k in range(3)]
par(LB, *L); LB.scale = (.98,) * 3

# ---------------------------------------------------------------- the dolls: rag dolls with button eyes
class Limb:
    """stuffed cloth limb with an ink rim, between two points"""
    def __init__(s, n, r, mat, parent):
        s.r = r; s.o = rod(n, V((0, 0, 0)), V((0, 0, 1)), r, mat, c="noline"); s.o.parent = parent; h = _hull(s.o, .0001, taper=0.0) or s.o.children[0]; k = 1 + .008 / r
        for v in h.data.vertices: v.co = V((v.co.x * k, v.co.y * k, v.co.z))
    def put(s, a, b): T.stick(s.o, a, b, s.r)
class Doll:
    """sits with its seat at the root, front to -y; about .80 from seat to crown. head(yaw, nod, tilt), hands(L, R) in local places"""
    def __init__(s, n, dress, trim, hair, style, btn):
        s.root = _em(n); s.up = _em(n + "_u"); s.up.parent = s.root; skin = soft("dl_skin", "#ffd9b8", shade=(.80, .62, .68), lo=0., hi=1.2); dm = sf("dr" + dress[1:], dress); tm = sf("dt" + trim[1:], trim); hm = sf("dh" + hair[1:], hair)
        par(s.up, (lathe(n + "d", [(0, -.01), (.205, -.01), (.215, .02), (.16, .15), (.105, .27), (.085, .345), (0, .36)], dm, "noline", 36, True), .010), (lathe(n + "h", [(.207, -.022), (.224, -.018), (.222, .035), (.198, .045)], tm, "noline", 36, True), .005), (torus(n + "c", .080, .026, (0, 0, .345), (0, 0, 0), tm, c="noline", seg=26, rs=10), .007))
        for i in range(3): par(s.up, (_cyl(f"{n}b{i}", .014, .012, (0, -.128 + .026 * i - .004, .15 + .062 * i), tm, (math.pi / 2 - .3, 0, 0)), .003))
        s.hd = _em(n + "_h"); s.hd.parent = s.up; s.hd.location = (0, 0, .37); r = .185; cz = .165; H = [(T.ell(n + "hd", (r, r * .92, r * .95), (0, 0, cz), skin, c="noline", seg=36, rings=22), .010)]
        fy = lambda x, z: -r * .92 * math.sqrt(max(0, 1 - (x / r) ** 2 - ((z - cz) / (r * .95)) ** 2)); bt = sf("bt" + btn[1:], btn, gloss=.5)
        for sx in (-1, 1):
            x, z = sx * .070, cz + .010; y = fy(x, z); e = _em(f"{n}ey{sx}"); e.parent = s.hd; e.location = (x, y - .004, z); e.rotation_euler = (0, 0, sx * .38)
            par(e, (_cyl(f"{n}eb{sx}", .044, .016, (0, 0, 0), bt, (math.pi / 2, 0, 0)), .005), (torus(f"{n}er{sx}", .034, .006, (0, -.009, 0), (math.pi / 2, 0, 0), bt, c="noline", seg=22, rs=6), 0)); [par(e, (_cyl(f"{n}eh{sx}{a}{b}", .0062, .006, (a * .011, -.010, b * .011), _WH, (math.pi / 2, 0, 0)), 0)) for a in (-1, 1) for b in (-1, 1)]
            x, z = sx * .118, cz - .050; H.append((T.ell(f"{n}ck{sx}", (.030, .010, .022), (x, fy(x, z) + .003, z), sf("cheek", "#ff8f8f"), c="noline", seg=14, rings=8), 0)); H[-1][0].rotation_euler = (0, 0, sx * .65)
        mp = [V((x, fy(x, z) - .003, z)) for x, z in [(.062 * math.cos(D2(a)), cz - .045 + .040 * math.sin(D2(a))) for a in range(200, 341, 14)]]; H += [(rod(f"{n}mo{i}", a, b, .0062, INKT, c="noline"), 0) for i, (a, b) in enumerate(zip(mp, mp[1:]))]
        for p in (mp[0], mp[-1]): H.append((rod(f"{n}mt{p.x:.2f}", p + V((0, -.002, .012)), p - V((0, .002, .012)), .0055, INKT, c="noline"), 0))
        q = T.mesh_obj(n + "hr", T.bm_sphere(1, 40, 26), hm, "noline")                                    # yarn cap, open over the face
        for v in q.data.vertices: x, y, z = v.co; lim = .42 - 1.2 * ss((y + .55) / .9); z = max(lim, z); w = 1 + .02 * math.sin(math.atan2(y, x) * 14); v.co = V((x * r * 1.10 * w, y * r * 1.05 * w, z * r * 1.08))
        q.location = (0, .008, cz); H.append((q, .010)); ball = lambda nm, p, a: (T.ell(nm, (a, a, a * .95), p, hm, c="noline", seg=20, rings=12), .009)
        if style == "buns": H += [ball(n + "u0", (-.135, .01, cz + .165), .075), ball(n + "u1", (.135, .01, cz + .165), .075)]
        elif style == "pony": H += [ball(n + "u0", (0, .05, cz + .205), .070), ball(n + "u1", (.0, .16, cz + .12), .085)]
        else:
            for sx in (-1, 1): H += [ball(f"{n}u{sx}{i}", (sx * (.180 + .018 * i), .015, cz - .005 - .080 * i), .050 - .004 * i) for i in range(3)] + [(torus(f"{n}rb{sx}", .030, .012, (sx * .212, .010, cz - .205), (0, 0, 0), tm, c="noline", seg=14, rs=6), .004)]
        bw = _em(n + "bw"); bw.parent = s.hd; bw.location = (.075, -.088, cz + .150); bw.rotation_euler = (-.5, .35, .2); par(bw, (T.ell(n + "w0", (.050, .018, .034), (-.045, 0, 0), tm, c="noline", seg=14, rings=8), .006), (T.ell(n + "w1", (.050, .018, .034), (.045, 0, 0), tm, c="noline", seg=14, rings=8), .006), (T.ell(n + "w2", (.018,) * 3, (0, -.010, 0), bt, c="noline", seg=12, rings=8), .004)) if style != "braid" else None
        par(s.hd, *H); s.arm = []; s.leg = []
        for i, sx in enumerate((1, -1)):
            s.arm.append((Limb(f"{n}a{i}", .026, dm, s.up), T.ell(f"{n}m{i}", (.036, .036, .036), (0, 0, 0), skin, c="noline", seg=16, rings=10), sx)); s.arm[-1][1].parent = s.up; _hull(s.arm[-1][1], .008, taper=0.0)
            l = Limb(f"{n}g{i}", .028, sf("sock", "#ffffff"), s.root); l.put(V((sx * .075, -.14, .02)), V((sx * .085, -.25, -.17))); f_ = T.ell(f"{n}f{i}", (.040, .062, .034), (sx * .087, -.275, -.195), tm, c="noline", seg=18, rings=10); f_.parent = s.root; _hull(f_, .008, taper=0.0)
    def pose(s, yaw=0, nod=0, tilt=0, L=None, R=None, lean=0, hop=0):
        s.up.rotation_euler = (lean, 0, 0); s.root.location.z = s.z + hop; s.hd.rotation_euler = (nod, tilt, yaw)
        for (l, m, sx), h in zip(s.arm, (L or V((.20, -.15, .13)), R or V((-.20, -.15, .13)))): l.put(V((sx * .080, -.01, .305)), h); m.location = h
    def sit(s, x, y, z, yaw): s.root.location = (x, y, z); s.z = z; s.root.rotation_euler = (0, 0, D2(yaw)); bpy.context.view_layer.update(); s.inv = s.root.matrix_world.inverted(); return s
def reel(n, x, y, h, col):
    """cotton reel as a stool"""
    e = _em(n); e.location = (x, y, 0); L = [(lathe(n + "a", [(0, 0), (.17, 0), (.17, .035), (.12, .06), (.12, h - .06), (.17, h - .035), (.17, h), (0, h)], WOODL, "noline", 32), .009)]; L += [(torus(f"{n}t{i}", .118, .021, (0, 0, .085 + .034 * i), (0, 0, 0), sf("thr" + col[1:], col), c="noline", seg=32, rs=8), .003) for i in range(int((h - .15) / .034))]; return par(e, *L)
reel("rl0", -.76, -.04, .33, "#38bcd0"); shroom("rl1", .76, -.04, .34, .20, z=0); reel("rl2", -.10, .80, .48, "#ff4f8a")
D1 = Doll("d1", "#ff5f9e", "#fff3c4", "#ffb52e", "buns", "#3558c8").sit(-.76, -.04, .345, 38); D2_ = Doll("d2", "#2fb8c8", "#ffd23f", "#e0592a", "braid", "#2f7a3f").sit(.76, -.04, .345, -38); D3 = Doll("d3", "#9a5fd8", "#ff9ac4", "#7a4326", "pony", "#5a3a9a").sit(-.10, .80, .495, 6)
_m1 = set(bpy.data.objects)                                    # toys on the rug of the dining room: she left her doll waiting there
TOY = Doll("d0", "#4fae6a", "#ffe08a", "#3a2a30", "buns", "#2f7fd6"); TOY.root.scale = (.46,) * 3; TOY.sit(-.33, -1.90, .11, 20); TOY.pose(nod=.05, tilt=.12, L=V((.22, -.14, .12)), R=V((-.22, -.14, .12))); TOY.root.location.z = .145
for i, (q, c) in enumerate(((1.0, "#2f9d95"), (.84, "#fff3d6"), (.66, "#ff8a5a"), (.40, "#ffd98a"))): _cyl(f"rug{i}", .98 * q, .012 + .004 * i, (.02, -1.62, .008 + .002 * i), sf("rug" + c[1:], c)).scale.y = .62
def block(n, x, y, z, a, c, k=.17): o = box(n, k, k, k, (x, y, z + k / 2), sf("blk" + c[1:], c), .014); o.rotation_euler = (0, 0, a); _hull(o, .008, taper=0.0)
block("tk0", .40, -1.72, .028, .35, "#2f7fd6"); block("tk1", .60, -1.60, .028, -.2, "#ffd23f"); block("tk2", .49, -1.66, .198, .1, "#e8453c"); _hull(T.ell("tball", (.105,) * 3, (.10, -1.93, .13), sf("ball", "#8a5fe0", gloss=.6), c="noline", seg=28, rings=18), .009, taper=0.0); _hull(torus("tball2", .104, .012, (.10, -1.93, .13), (0, 1.15, .55), sf("ballr", "#ffd23f"), c="noline", seg=36, rs=8), .003, taper=0.0)
_cyl("tseat", .085, .12, (-.33, -1.90, .080), sf("thr2f9d95", "#ffc531")); _hull(bpy.data.objects["tseat"], .008, taper=0.0)
ROOM += [o for o in bpy.data.objects if o not in _m1]; _mark |= set(o for o in bpy.data.objects if o not in _m1)
# butterfly
BF = _em("bf"); BFW = []
par(BF, (T.ell("bfb", (.016, .060, .016), (0, 0, 0), INKT, c="noline", seg=12, rings=8), 0))
for s in (-1, 1): w = _em(f"bfw{s}"); w.parent = BF; BFW.append((w, s)); par(w, (T.ell(f"bfa{s}", (.085, .070, .006), (s * .085, -.035, 0), sf("bf", "#4f8af0"), c="noline", seg=18, rings=6), .007), (T.ell(f"bfc{s}", (.055, .050, .006), (s * .065, .055, 0), sf("bf2", "#ffd23f"), c="noline", seg=16, rings=6), .007))
# the giant girl: the same child, lying on her tummy behind the bank
GG = Act(Char("gg", shirt="#ffb52e", hair="#3a2a30", scale=GS), 9); GAR = [rod(f"gar{i}", V((0, 0, 0)), V((0, 0, 1)), C.LIMB_R * GS, INKT, c="noline") for i in range(2)]; GAJ = T.ell("gaj", (C.LIMB_R * GS,) * 3, (0, 0, 0), INKT, c="noline", seg=14, rings=8); GAH = T.ell("gah", (C.HAND_R * GS * 1.05,) * 3, (0, 0, 0), INKT, c="noline", seg=26, rings=16)
for k in ("uarmL", "farmL"): GG.ch.seg[k].scale = (0, 0, 0)
GARDEN = [o for o in bpy.data.objects if o not in _mark]
PO.P["vig"] *= .5

# ================================================================ room in motion
ARM0 = C.ARM_L
def reach(k): C.ARM_L = ARM0 * k
def slice_at(o, p, yaw, tilt, roll=0): o.location = p; o.rotation_euler = (Matrix.Rotation(yaw, 3, "Z") @ Matrix.Rotation(tilt, 3, "Y") @ Matrix.Rotation(roll, 3, "X")).to_euler()
def parent_(a, key, sd, f, f0):
    """pulls a slice out by its crust, holds it before the mouth, then looks after the girl"""
    an = SLA[key]; cr = V((PC.x + PR_ * math.cos(an), PC.y + PR_ * math.sin(an), PZZ)); out = V((math.cos(an), math.sin(an), 0)); look = ss((f - HOP[0] - (2 if sd > 0 else 0)) / 7)
    a.at(sd * .665, .06, -sd * 24)
    hold_ = V((sd * .47, -.20, .865 + .006 * math.sin(f * .2 + sd))); p = k1(f, (f0, cr), (f0 + 5, cr + out * .07 + V((0, 0, .05))), (f0 + 14, hold_)); u = ss((f - f0) / 14); slice_at(PZ[key], p, lerp(an, D2(130 if sd < 0 else 50), u), -.13 * u, 0)
    grab = p + out * -.005 + V((sd * -.02 * u, -.035 * u, .100 + .006 * u)); h = k1(f, (F0 - 2, V((sd * .52, -.08, .93))), (f0 - 5, grab + V((0, 0, .03))), (f0 - 1, grab)) if f < f0 else grab
    off = V((sd * .78, -.02, .70)); ex = ("grin" if f < GRAB + 2 else "shock" if f < SHOW + 5 else "confused" if sd < 0 else "smile") if f < HOP[0] + 2 else ("shock" if f < RUN[0] + 8 else "smile")
    reach(1.12); a.pose(f, ex, **{"armL" if sd < 0 else "armR": h, "armR" if sd < 0 else "armL": off}, lean=.12 * (1 - .5 * u), head_yaw=lerp(k1(f, (F0, sd * .10), (GRAB, -sd * .10), (GRAB + 5, -sd * .42)), -sd * .95, look), head_nod=lerp(.13, -.02, ss((f - GRAB) / 6)), head_tilt=sd * .05 * u, look=0); reach(1)
    tip = PZ[key].matrix_basis @ V((-PR_ * .93, 0, .04)); return tip, PC + V((math.cos(an) * .04, math.sin(an) * .04, .066))
GW = Walk([(-.02, .92), (0, 1.6), (0, 4.3)], RUN[0], RUN[1] + 5, stride=.36)
def room(f):
    td, bd = parent_(DD, "d", -1, f, SL_D); tm, bm_ = parent_(MM, "m", 1, f, SL_M)
    for S, t, b, f0 in ((STD, td, bd, SL_D + 2), (STM, tm, bm_, SL_M + 2)): S.put([(t + V((0, .018 * (i - 1), 0)), b + V((0, .035 * (i - 1), 0))) for i in range(3)], f, f0, f0 + 8)
    rest = PC + V((0, 0, .055 + PZZ - TT)); g = GL; TOP = .52 * TS
    if f < HOP[0]:                                        # standing on the stool behind the table
        into = k1(f, (F0, .25), (REACH - 2, .25), (GRAB, 1), (GRAB + 2, 1), (SHOW, 0)); up = ss((f - GRAB - 1) / (SHOW - GRAB - 1)); y = lerp(.56, .33, into); g.at(-.05, y, 0, STZ)
        ft = tuple((x / .84, (.60 - y) / .84, 0) for x in (.075, -.075)); show = V((.235, .27, 1.235 + .008 * math.sin(f * .5) * (f > WINK[0]))); p = rest.lerp(show, up) + V((0, -.10, .02)) * math.sin(math.pi * up) * .6
        wob = .22 * math.exp(-max(0, f - SHOW) / 5) * math.sin((f - SHOW) * 1.0) * (f > SHOW); TA.location = p; TA.rotation_euler = (.28 * up, -.10 * up + wob * .4, .3 * up)
        rim = p + V((.02, .10 * (1 - up) - .02 * up, TOP * (1 - up) + .02 * up)); hs = V((.27, .22, 1.00)); h = k1(f, (F0, hs), (REACH, hs), (GRAB, rest + V((.02, .10, TOP + .015)))) if f < GRAB else p + V((.02 * (1 - up), .10 * (1 - up) + .02 * up, (TOP + .015) * (1 - up) - .012 * up))
        oth = k1(f, (GRAB, V((-.22, .26, .70))), (SHOW + 2, V((-.27, .40, .97))))
        ex = "smile" if f < REACH else "grin" if f < WINK[0] - 1 else "dl_wink" if f < WINK[1] else "grin"
        reach(1 + .38 * k1(f, (REACH - 2, 0), (GRAB - 1, 1), (GRAB + 3, 1), (SHOW, .45))); g.pose(f, ex, armL=g_loc(g, h), armR=g_loc(g, oth), legs=ft, lean=.30 * into, head_nod=.10 * into - .06 * up, head_tilt=k1(f, (F0, 0), (GRAB, .05), (SHOW, -.13), (WINK[0], -.16), (WINK[0] + 4, -.22), (WINK[1], -.12)), head_yaw=-.10 * up * 0, look=0, nb=f > GRAB, bob=.012 * math.exp(-max(0, f - WINK[0]) / 4) * math.sin((f - WINK[0]) * .9) * (f > WINK[0])); reach(1)
        STT.put([(rest + V((.095 * math.cos(a), .095 * math.sin(a), .010)), TA.matrix_basis @ V((.33 * math.cos(a), .33 * math.sin(a), .02))) for a in [math.tau * (i / 5 + .25) for i in range(5)]], f, GRAB + 1, SNAP)
    else:
        STT.put([(rest, rest)] * 5, f, 0, 0)
        if f < HOP[1]:
            u = (f - HOP[0]) / (HOP[1] - HOP[0]); e = ss(u); z = STZ * (1 - u * u) + .16 * math.sin(math.pi * u) * (1 - .4 * u); g.at(lerp(-.05, -.02, e), lerp(.56, .92, e), 180 * e, z); tk = .10 * math.sin(math.pi * u); g.pose(f, "grin", armL=(.30, -.05, lerp(1.03, 1.08, e)), armR=(-.26, -.10, .80), legs=((.085, 0, tk), (-.085, 0, tk * .7)), lean=.12 * e, nb=True)
        else: GW.go(g, f, yaw0=180, turn=2, expr="grin", armL=(.30, -.06, 1.08), armR=(-.22, .14 * math.sin(f * .9), .72), nb=True)
        TA.location = g.ch.hand_world("L") + V((0, 0, .014)); TA.rotation_euler = (.28 * (1 - ss((f - HOP[0]) / 5)), .12 * math.sin(f * .8), .3)
    for i, o in enumerate(PUFF):
        u = (f - RUN[0] - 1 - 3 * (i // 2)) / 10
        if not 0 < u < 1: o.scale = (0, 0, 0); continue
        q = GW.pos(GW.dist(RUN[0] + 1 + 3 * (i // 2))); o.location = (q.x + (-1) ** i * (.10 + .14 * eo(u)), q.y, .07 + .12 * u); o.scale = (.10 * (1 - u) * min(1, u * 5),) * 3
def g_loc(a, p): q = to_local(a.x, a.y, a.yaw, p); q.z -= a.z; return tuple(q / a.ch.scale)

# ================================================================ garden in motion
def doll_hand(d, p): return d.inv @ V(p)
def garden(f):
    for e, ph in SWAY: e.rotation_euler = (.015 * math.sin(f * .05 + ph), .035 * math.sin(f * .065 + ph), 0)
    rise = ss((f - RISE[0]) / (RISE[1] - RISE[0])); th = max(0, f - SET2[1]); jolt = math.exp(-th / 3.5) * abs(math.sin(th * .75)) * (f > SET2[1]); chin = max(0, f - RISE[1] + 1); jolt1 = .6 * math.exp(-chin / 3) * abs(math.sin(chin * .8)) * (chin > 0)
    J = .055 * (jolt + jolt1); wave = ss((f - WAVE + 3) / 5) * (1 - ss((f - SET2[1] + 3) / 6)); wv = math.sin((f - WAVE) * .85); cheer = ss((f - SET2[1] - 2) / 5); idle = lambda p, a=.03: a * math.sin(f * .09 + p); UM.rotation_euler = (0, .09 + .012 * math.sin(f * .06) + .04 * (jolt + jolt1) * math.sin(f), 0)
    # left doll sips her tea, right one stirs, the one at the back admires the olive cake; then all wave and look at the new table
    s = ss((f - SIP[0]) / 7) * (1 - ss((f - SIP[1] + 5) / 8)); mouth = D1.root.matrix_world @ V((.0, -.215, .425)); c0 = CUPH[0] + V((0, 0, .06 * jolt)); cp = c0.lerp(mouth, s) + V((0, 0, .06)) * math.sin(math.pi * s) * .5; CUPS[0].location = cp; CUPS[0].rotation_euler = (0, -.75 * ss((s - .7) / .3), math.pi + .4 * (1 - s))
    D1.pose(yaw=.10 * (1 - s) + .30 * cheer + idle(0), nod=-.10 * s + .06 * (1 - s) - .05 * cheer, tilt=.05 * wv * wave + idle(1, .04), L=doll_hand(D1, cp + V((-.075, -.02, .05))).lerp(V((.16, -.20, .16)), 0), R=V((-.22, -.13, .14)).lerp(V((-.27 + .04 * wv, -.10, .56)), wave).lerp(V((-.24, -.08, .60 + .02 * wv)), cheer), hop=J)
    st = V((.03 * math.cos(f * .5), .03 * math.sin(f * .5), 0)) * (1 - wave) * (1 - cheer); CUPS[1].location = CUPH[1] + V((0, 0, .06 * jolt)); CUPS[1].rotation_euler = (0, 0, .5); CUPS[2].location = CUPH[2] + V((0, 0, .06 * jolt)); CUPS[2].rotation_euler = (0, 0, .6)
    ch = CUPH[1] + V((.045, 0, .135)) + st; SPN[0].put(V(CUPH[1] + V((0, 0, .07)) - st * .3), ch) if (1 - wave) * (1 - cheer) > .5 else SPN[0].put(V(CUPH[1] + V((-.02, 0, .03))), CUPH[1] + V((.055, 0, .16)))
    D2_.pose(yaw=-.12 + .10 * wave - .10 * cheer + idle(2), nod=.10 * (1 - cheer) + .16 * cheer, tilt=-.05 * wv * wave + idle(3, .04), R=doll_hand(D2_, ch), L=V((.22, -.12, .14)).lerp(V((.27 + .04 * wv, -.10, .56)), wave).lerp(V((.23, -.10, .58 - .02 * wv)), cheer), hop=J * .9)
    clap = .035 + .05 * abs(math.sin(f * .45)); look3 = k1(f, (CUT, .16), (RISE[1], .16), (WAVE, -.02)); a3 = max(wave, cheer); D3.pose(yaw=.18 * cheer + idle(4, .05), nod=look3, tilt=.07 * wv * a3 + idle(5, .04), L=V((clap, -.22, .27)).lerp(V((.25 + .04 * wv, -.06, .60)), a3), R=V((-clap, -.22, .27)).lerp(V((-.25 + .04 * wv, -.06, .60)), a3), hop=J * 1.1)
    SMD.scale.z = lerp(.72, 1.06, (f - CUT) / (F1 - CUT)) + .03 * math.sin(f * .12); OL.location.z = HT + .03 * jolt; TB.location.z = 0
    # ladybird: on the big table, later on its own
    p0, p1 = V((-.15, -.33, HT + .004)), V((T2X - .04, T2Y - .04, HT + .004)); u = max(0, min(1, (f - FLY[0]) / (FLY[1] - FLY[0]))); LB.location = p0.lerp(p1, ss(u)) + V((0, -.05, .42 * math.sin(math.pi * u))); LB.location.z += .05 * jolt * (u == 0); op = ss(u * 6) * (1 - ss((u - .85) * 6.6)); LB.rotation_euler = (0, -.25 * math.sin(2 * math.pi * u) * op, lerp(-1.0, -.7, u) + .05 * math.sin(f * .3) * (1 - op))
    for w, s_ in LBW: w.rotation_euler = (0, 0, 0) if op == 0 else (-s_ * (.7 + .35 * math.sin(f * 2.4)) * op, .25 * op, s_ * -.9 * op)
    t = (f - CUT) / 97; BF.location = (.50 + .75 * t + .07 * math.sin(f * .16), .9, 2.05 + .10 * math.sin(f * .21) + .42 * t); BF.rotation_euler = (.9, .2 * math.sin(f * .15), .7)
    for w, s_ in BFW: w.rotation_euler = (0, -s_ * (.35 + .75 * math.sin(f * .95)), 0)
    # the giant girl: pushes up over the bank, chin down in the grass
    ch_ = GG.ch; sq = .10 * math.exp(-chin / 3.5) * math.sin(chin * .9) * (chin > 0); hc = V((HX, k1(f, (RISE[0], 3.35), (RISE[1], 2.95)), lerp(-1.6, gz(HX, 2.95) + C.RZ * GS * .90, rise) + .12 * math.sin(math.pi * rise) - sq + .012 * math.sin(f * .07))); A = D2(68)
    ex = "dl_joy" if f < SET2[1] + 5 else "grin"; kick_ = .10 * math.sin(f * .19); LGS = ((.17, .52 + kick_ * .5, .50 + kick_), (-.17, .52 - kick_ * .5, .50 - kick_))
    def place(armR=None): GG.at(0, 0, 0); ch_.pose(0, 0, expr=ex, blink=1 if (f in (986, 987) and ex == "dl_joy") else 0, look=0 if f < SET2[0] else (1 if f < SET2[1] + 5 else 0), armR=armR, armL=(.2, -.1, .6), legs=LGS, head_nod=-A - .02 + .06 * rise, head_tilt=.07 * math.sin(f * .055) * rise + .06, head_yaw=.0)
    place(); r = ch_.root; r.rotation_euler = (A, 0, 0); bpy.context.view_layer.update(); r.location = r.location + hc - head(GG); bpy.context.view_layer.update(); keep = r.location.copy(); hr = V((HX - 1.10, 2.35, gz(HX - 1.1, 2.35) + .10 - 1.3 * (1 - ss((f - RISE[0] + 5) / 7)))); loc = r.matrix_world.inverted() @ hr; place(tuple(loc)); r.location = keep; r.rotation_euler = (A, 0, 0); bpy.context.view_layer.update()
    # her long left arm brings the second table
    sh = ch_.torso.matrix_world @ V((.105, 0, .10)); restL = V((HX + 1.10, 2.35, gz(HX + 1.1, 2.35) + .10)); lo = restL - V((0, 0, 1.3)); top = V((T2X, T2Y, HT + C.HAND_R * GS)); air = V((1.55, .35, 2.05)); hov = top + V((.06, .05, .62))
    dn = max(0, min(1, (f - (SET2[1] - 7)) / 7)); h = k1(f, (RISE[0] - 5, lo), (RISE[0] + 2, restL), (WAVE - 3, restL), (SET2[0] - 1, V((2.35, 1.6, 1.5))), (SET2[1] - 7, hov)) if f < SET2[1] - 7 else hov.lerp(top, dn * dn) if f <= SET2[1] else k1(f, (SET2[1] + 3, top), (SET2[1] + 9, air), (SET2[1] + 18, restL))
    T2.location = V((h.x, h.y, h.z - HT - C.HAND_R * GS)) if f <= SET2[1] else V((T2X, T2Y, 0)); T2.rotation_euler = (0, .10 * math.sin(f * .5) * (1 - dn) if f <= SET2[1] else .03 * jolt * math.sin(f * 1.4), .5); hide(T2, f < SET2[0] - 6)
    ln = max(.95, (h - sh).length * .53); e, t_ = C.Char.ik(sh, h, ln, ln, sh.lerp(h, .5) + V((1.3, .3, 1.0))); T.stick(GAR[0], sh, e, C.LIMB_R * GS); T.stick(GAR[1], e, h, C.LIMB_R * GS); GAJ.location = e; GAH.location = h
def hide(o, on=True):
    for q in [o, *o.children_recursive]: q.hide_render = on
T2X, T2Y, HX = .71, -1.10, .42
class _Sp:
    def __init__(s): s.l = Limb("spoon", .010, GOLD, None)
    def put(s, a, b): s.l.put(a, b)
_m = set(bpy.data.objects); SPN = [_Sp()]; GARDEN += [o for o in bpy.data.objects if o not in _m]
HIDE_L = [GG.ch.seg["uarmL"], GG.ch.seg["farmL"], GG.ch.joint["elbowL"], GG.ch.hand["L"]]; _cur = [None]
def anim(f):
    a = f < CUT
    if _cur[0] != a:
        for o in ROOM: o.hide_render = not a
        for o in GARDEN: o.hide_render = a
        for o in HIDE_L: o.hide_render = True
        _cur[0] = a
    room(f) if a else garden(f); cams(f, CAMS)
CAMS = [(F0, 0, CUT, (.10, -4.85, 2.06), (0, 0, .80), 42, (-.03, -4.40, 1.96), (0, .05, .84), 42, 0, 5.0, V((0, .1, 1.0)), .1),
        (CUT, 0, F1, (-.16, -4.95, .92), (0, 0, .84), 46, (.26, -6.10, 1.24), (.24, 0, 1.16), 46, 0, 5.0, V((0, -.1, .7)), .35)]
KICKS += [(SET2[1], .35)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), flush=True)
    run(anim)
