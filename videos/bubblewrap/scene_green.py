# "So they tried it as a blanket for greenhouses. That flopped too." - a sunny kitchen garden.
# The inventors haul a bubble blanket over the glass roof and pat it down, the farmer waits with folded arms; it slips, hangs on for a moment, and flops on him.
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl, _add

# ================================================================ timing (TIMING.md)
F0, F1 = 486, 599                   # on screen 490-595
TUGS = ((490, 499), (502, 511), (514, 524))      # three heaves ("tried" 504, "blanket" 526)
PATS = (530, 535, 540)              # patting it down ("for greenhouses" 533-543)
PROUD = 545
SLIP = 556                          # first little slip ... and it holds
GO = 566                            # there it goes ("That" 568)
FLOP = 574                          # lands on the farmer ("flopped" 574)
DOWN = 580                          # flat on the ground
PEEK = (582, 587)                   # his head comes out at the front ("too" 585)

def k1(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def ss_(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)

# ================================================================ garden
SHG = (.45, .60, .72)
GR = T.toon("gn_g1", "#ffffff", tex=P.plaster("gn_g1", "#7fcf4a", seed=71, cracks=0, patches=0), shadow=SHG); HEDGE = T.toon("gn_hedge", "#ffffff", tex=P.leaves("gn_hedge", "#3f8f3f", seed=81), shadow=(.40, .50, .72)); SOIL = T.toon("gn_soil", "#ffffff", tex=P.plaster("gn_soil", "#a5663c", seed=33, cracks=0, patches=0), shadow=(.60, .50, .70)); PATH = T.toon("gn_path", "#ffffff", tex=P.tiles("gn_path", "#f0d6a4", "#c9a878", 5, bond=.5, seed=4), shadow=(.66, .58, .76))
WHITEP = T.toon("gn_white", "#ffffff", shadow=(.72, .74, .94)); BARN = T.toon("gn_barn", "#ffffff", tex=P.planks("gn_barn", "#d8463c", "#8a2a2a", 8, size=512, nails=False)); CLOUDM = T.toon("gn_cloud", "#ffffff", shadow=(.80, .86, 1.0), soft=.25, ao=False, grad=0, emit=.25)
def sf(n, c, **k): return soft("gn_" + n, c, shade=(.62, .58, .74), lo=0., hi=1.2, **k)
LEAFS, STEM, TOM, PUMP, PETAL, SEED, SACK, STRAW = sf("leaf", "#55b043"), sf("stem", "#3f8f3a"), sf("tom", "#f03e32", gloss=.5), sf("pump", "#ff8f2a", gloss=.3), sf("petal", "#ffc928"), sf("seed", "#6a3d22"), sf("sack", "#ecd09a"), sf("straw", "#ffe08a"); INKT = T.flat("limb_ink", INK); GLASS = T.flat("gn_glass", "#d8f4ff", 1.0, alpha=.07); SHINE = T.flat("gn_shine", "#ffffff", 1.0, alpha=.55)
T.box("ground", (300, 200, .1), (0, 80, -.08), tc("#74c446"), c=FAR); g_ = T.box("lawn", (16, 14, .06), (0, 1.5, -.03), GR, c="noline"); T.uv_box(g_, 2.4)
p_ = T.box("path", (1.7, 6.5, .012), (0, -2.85, .003), PATH); T.uv_box(p_, 1.3)
def fuse(name, objs):
    """one mesh out of many still parts"""
    bpy.context.view_layer.update(); L = []
    for o in objs: L += [q for q in [o, *o.children_recursive] if q.type == "MESH"]
    for tag in ("s", "o"):
        bm = bmesh.new(); mats = []
        for o in L:
            if (("_ol" in o.name) != (tag == "o")): continue
            n0 = len(bm.faces); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); fs = bm.faces[n0:]; mp = []
            for m in o.data.materials:
                if m not in mats: mats.append(m)
                mp.append(mats.index(m))
            for v in {v for q in fs for v in q.verts}: v.co = o.matrix_world @ v.co
            for q in fs: q.material_index = mp[q.material_index] if mp else 0
        if len(bm.faces): T.mesh_obj(f"{name}_{tag}", bm, mats, "noline", smooth=True).visible_shadow = tag == "s"
    for o in [*L, *objs]:
        try: bpy.data.objects.remove(o)
        except ReferenceError: pass
def sunflower(n, x, y, h, r, a):
    L = [rod(f"{n}s", V((x, y, 0)), V((x + .03 * a, y - .02, h)), .020, STEM, c="noline")]; c = V((x + .03 * a, y - .05, h)); R = Euler((math.pi / 2 - .18, 0, .25 * a)).to_matrix()
    for i in range(14): t = math.tau * i / 14; q = T.ell(f"{n}p{i}", (r * .46, r * .19, .012), c + R @ V((math.cos(t) * r * .78, math.sin(t) * r * .78, 0)), PETAL, c="noline", seg=12, rings=6); q.rotation_euler = (R @ Matrix.Rotation(t, 3, "Z")).to_euler(); L.append(q)
    q = T.ell(f"{n}c", (r * .55, r * .55, .035), c + R @ V((0, 0, .012)), SEED, c="noline", seg=22, rings=10); q.rotation_euler = R.to_euler(); L.append(q)
    for i, s in enumerate((-1, 1, -1)): q = T.ell(f"{n}l{i}", (.15, .065, .014), (x + s * .13, y - .03, h * (.30 + .19 * i)), LEAFS, c="noline", seg=14, rings=6); q.rotation_euler = (.4, -s * .45, 0); L.append(q)
    for o in L: _hull(o, .007, taper=0.0)
    fuse(n, L)
for i, (x, y, h, r) in enumerate(((-1.62, 1.25, 1.95, .24), (-1.36, 1.75, 2.35, .22), (-1.98, 1.9, 2.55, .25), (1.50, 1.35, 2.15, .25), (1.86, 1.8, 2.6, .24), (2.2, 1.4, 1.9, .22), (1.35, 2.1, 2.55, .20))): sunflower(f"sun{i}", x, y, h, r, (-1) ** i)
def pumpkin(n, x, y, r):
    o = T.mesh_obj(n, T.bm_sphere(1, 40, 18), PUMP, "noline")
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 - .10 * abs(math.sin(a * 5)) ** .5 * 0 + .07 * abs(math.cos(a * 4.5)) ** .6; v.co = V((v.co.x * r * k, v.co.y * r * k, v.co.z * r * .74 * (1 - .15 * math.exp(-(v.co.x ** 2 + v.co.y ** 2) * 9))))
    o.location = (x, y, r * .70); s = rod(n + "t", V((x, y, r * 1.22)), V((x + .04, y, r * 1.62)), r * .12, STEM, c="noline"); L = [o, s]
    for i in range(7): a = math.pi * (1.08 + .84 * i / 6); L.append(None) if False else None
    for q in L: _hull(q, .008, taper=0.0)
    fuse(n + "f", L)
for i, (x, y, r) in enumerate(((-1.00, -.52, .25), (-1.30, -.10, .20), (1.05, -.48, .27), (1.36, -.02, .19), (-1.42, .55, .17), (1.5, .55, .20))): pumpkin(f"pk{i}", x, y, r)
# scarecrow, back left; barn, back right
sc_ = [rod("sc0", V((-2.15, 3.4, 0)), V((-2.15, 3.4, 2.2)), .045, WOODP, c="noline"), rod("sc1", V((-2.95, 3.4, 1.85)), V((-1.35, 3.4, 1.95)), .04, WOODP, c="noline"), lathe("sc2", [(0, 1.0), (.36, .95), (.30, 0), (0, 0)], sf("shirt", "#4a7fe0"), "noline", 24), T.ell("sc3", (.27, .25, .28), (-2.15, 3.3, 2.38), SACK, c="noline", seg=24, rings=14), lathe("sc4", [(0, .30), (.17, .28), (.21, .04), (.44, .0), (.44, -.03), (0, -.03)], STRAW, "noline", 30)]; sc_[2].location = (-2.15, 3.38, 1.10); sc_[4].location = (-2.15, 3.3, 2.56)
for s in (-1, 1): sc_ += [lathe(f"sc5{s}", [(0, 0), (.14, 0), (.10, .52), (0, .52)], sf("shirt", "#4a7fe0"), "noline", 18), T.ell(f"sc6{s}", (.10, .10, .13), (-2.15 + s * .82, 3.4, 1.90 - s * .05 * -1), STRAW, c="noline", seg=12, rings=8), T.ell(f"sc7{s}", (.035, .02, .035), (-2.15 + s * .10, 3.06, 2.42), INKT, c="noline", seg=10, rings=6)]; sc_[-3].rotation_euler = (0, s * math.pi / 2, 0); sc_[-3].location = (-2.15 + s * .25, 3.4, 1.9)
sc_ += [rod(f"sc8{i}", V((-2.27 + .06 * i, 3.06, 2.28 - .02 * (1 - abs(i - 1.5) / 1.5))), V((-2.21 + .06 * i, 3.06, 2.28 - .02 * (1 - abs(i - .5) / 1.5))), .008, INKT, c="noline") for i in range(4)]
for o in sc_:
    if not o.name.startswith(("sc7", "sc8")): _hull(o, .012, taper=0.0)
fuse("scare", sc_)
for q in "so": bpy.data.objects["scare_" + q].location = (1.50, 0, .80)      # looks over the roof
rod("scp", V((-.65, 3.42, 0)), V((-.65, 3.42, 1.9)), .045, WOODP)
bx, by = 3.3, 9.0; b_ = T.box("barn", (3.4, 3, 2.6), (bx, by + 1.5, 1.3), BARN); T.uv_box(b_, 1.2); bm = bmesh.new(); A = [bm.verts.new((x, by - .02, z)) for x, z in ((bx - 1.7, 2.6), (bx + 1.7, 2.6), (bx + 1.15, 3.7), (bx, 4.2), (bx - 1.15, 3.7))]; bm.faces.new(A); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.05); o = T.mesh_obj("barng", bm, BARN, W, smooth=False); T.uv_box(o, 1.2)
for i, (a, b) in enumerate((((-1.9, 2.45), (-1.2, 3.78)), ((-1.2, 3.78), (0, 4.32)), ((0, 4.32), (1.2, 3.78)), ((1.2, 3.78), (1.9, 2.45)))): rod(f"bre{i}", V((bx + a[0], by - .1, a[1])), V((bx + b[0], by - .1, b[1])), .09, WHITEP)
T.box("bard", (1.3, .1, 1.7), (bx, by - .05, .85), WHITEP); T.box("bard2", (1.1, .12, 1.5), (bx, by - .07, .82), BARN); T.box("barw", (.7, .1, .7), (bx, by - .05, 3.1), WHITEP); T.box("barw2", (.5, .12, .5), (bx, by - .07, 3.1), tc("#3a3050"))
for i in range(-13, 14): x = i * .32; T.box(f"fe{i}", (.17, .04, .95), (x, 4.6, .50), WHITEP); o = T.cyl(f"fet{i}", .12, .14, (x, 4.6, 1.04), WHITEP, seg=4, r2=.005, rot=(0, 0, math.pi / 4)); o.scale.y = 1
for z in (.32, .74): T.box(f"fer{z}", (8.8, .05, .09), (0, 4.65, z), WHITEP)
for i, (x, y, h, r) in enumerate(((-4.6, 8.0, 1.9, 1.5), (-1.7, 11, 2.0, 1.6), (6.6, 10, 2.2, 1.6), (-8.0, 13, 2.6, 2.1), (.9, 16, 2.4, 2.0))): tree(f"tr{i}", x, y, h, FAR, r, i, low=True)
TREEM = [T.toon(f"gn_tree{i}", c, shadow=(.42, .62, .66), soft=.12, ao=False) for i, c in enumerate(("#7ccb52", "#5fb84c", "#93d860"))]
for i, o in enumerate(q for q in bpy.data.objects if q.name.startswith("tr") and q.type == "MESH"): o.data.materials[0] = TREEM[i % 3] if "_c" in o.name else tc("#a8683a")
for i, (x, y, rx, rz, col) in enumerate(((-16, 46, 22, 8, "#6db36a"), (20, 50, 26, 10, "#7fb6a4"))): T.ell(f"hill{i}", (rx, 9, rz), (x, y, 0), tc(col), c=FAR, seg=40, rings=18)
for i, a in enumerate(((-17, 110, 40, 5), (12, 120, 46, 6), (30, 112, 34, 6), (-34, 116, 32, 7))): cloud(f"cl{i}", *a, 310 + i)
for o in bpy.data.objects:
    if o.name.startswith("cl") and o.type == "MESH" and o.data.materials and o.data.materials[0].name == "cloud": o.data.materials[0] = CLOUDM
rr = random.Random(9)
for q, (col, n, h) in enumerate((("#4fa336", 70, .12), ("#a9e060", 60, .10))):
    bm = bmesh.new()
    for _ in range(n):
        x, y = rr.uniform(-2.6, 2.6), rr.uniform(-2.6, 4)
        if abs(x) < 1.0 and y < 2.2: continue
        for k in range(5): a = (k - 2) * .34; c = V((x + (k - 2) * .016, y, 0)); bm.faces.new([bm.verts.new(p) for p in (c + V((-.014, 0, 0)), c + V((.014, 0, 0)), c + V((math.sin(a) * h, -.02, math.cos(a) * h)))])
    T.mesh_obj(f"tuft{q}", bm, T.toon("gn_t" + col[1:], col, ao=False), "noline", smooth=False).visible_shadow = False

# foreground: watering can, a basket of tomatoes, flowers along the path
CAN = sf("can", "#3f8fe0", gloss=.5); L = [lathe("wc0", [(0, .30), (.13, .30), (.15, .27), (.17, 0), (0, 0)], CAN, "noline", 32), rod("wc1", V((.14, 0, .08)), V((.40, 0, .34)), .026, CAN, c="noline"), _cyl("wc2", .065, .05, (.42, 0, .36), CAN, (0, .8, 0)), torus("wc3", .12, .016, (-.10, 0, .28), (math.pi / 2, 0, 0), CAN, c="noline", seg=28)]
for o in L: _hull(o, .008, taper=0.0)
for o in L: o.location += V((.50, -1.95, 0))
fuse("can", L)
L = [lathe("bs0", [(0, .02), (.21, .02), (.27, .20), (.29, .20), (.29, .24), (.25, .24), (.20, .05), (0, .05)], sf("bask", "#d99a4a"), "noline", 32), torus("bs1", .25, .016, (0, 0, .24), (math.pi / 2, 0, .3), sf("bask", "#d99a4a"), c="noline", seg=32)]
for i in range(11): a = i * 2.4; q = .055 * math.sqrt(i); L.append(T.ell(f"bs2{i}", (.078, .078, .070), (q * math.cos(a), q * math.sin(a), .30 - .35 * q), TOM, c="noline", seg=16, rings=10)); L.append(T.ell(f"bs3{i}", (.030, .030, .010), (q * math.cos(a), q * math.sin(a), .372 - .35 * q), LEAFS, c="noline", seg=10, rings=5))
for o in L: _hull(o, .008 if "bs3" not in o.name else .004, taper=0.0)
for o in L: o.location += V((-.58, -1.85, 0))
fuse("tbask", L)
for q, col in enumerate(("#ff5f9e", "#ffffff", "#ffd23f", "#b06be0")):
    bm = bmesh.new()
    for i in range(16):
        s = (-1) ** i; x, y, h = s * rr.uniform(.93, 1.35), rr.uniform(-3.0, -.85), rr.uniform(.10, .20); c = V((x, y, h)); u, v = V((1, 0, 0)), V((0, .75, .66))
        for k in range(5): a = math.tau * k / 5; m = c + (u * math.cos(a) + v * math.sin(a)) * .040; bm.faces.new([bm.verts.new(m + (u * math.cos(b) + v * math.sin(b)) * .033) for b in [math.tau * j / 8 for j in range(8)]])
        bm.faces.new([bm.verts.new(c + V((0, -.006, .006)) + (u * math.cos(b) + v * math.sin(b)) * .024) for b in [math.tau * j / 8 for j in range(8)]]).material_index = 1; bm.faces.new([bm.verts.new(p) for p in (V((x - .006, y, 0)), V((x + .006, y, 0)), c)]).material_index = 2
    T.mesh_obj(f"flw{q}", bm, [T.toon("gn_f" + col[1:], col, ao=False), T.toon("gn_fc", "#ff9a2b", ao=False), T.toon("gn_stem", "#4f9a3a", ao=False)], "noline", smooth=False).visible_shadow = False

# ================================================================ the greenhouse: ridge along x, front slope towards us
GX, YF, YR, YB, ZE, ZR = .74, .50, 1.20, 1.90, 1.15, 2.10
SL = math.hypot(YR - YF, ZR - ZE); BT = .045
bs = T.box("gh_soil", (2 * GX + .12, YB - YF + .12, .16), (0, YR, .08), T.toon("gn_brick", "#ffffff", tex=P.brick("gn_brick", "#d9735a", "#b55a48", seed=5), shadow=(.60, .48, .70))); T.uv_box(bs, 1.0); o = T.box("gh_so2", (2 * GX - .06, YB - YF - .06, .02), (0, YR, .17), SOIL); T.uv_box(o, 1)
def bar(n, a, b, r=BT):
    a, b = V(a), V(b); d = b - a; o = T.box(n, (r, r, d.length + r * .6), (0, 0, 0), WHITEP); o.location = (a + b) / 2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler() if abs(d.x) < 1e-6 else (0, math.pi / 2, 0); return o
for i, x in enumerate((-GX, -GX / 3, GX / 3, GX)):
    bar(f"gf{i}", (x, YF, .16), (x, YF, ZE)); bar(f"gs{i}", (x, YF, ZE), (x, YR, ZR)); bar(f"gt{i}", (x, YB, ZE), (x, YR, ZR)); bar(f"gb{i}", (x, YB, .16), (x, YB, ZE))
for n, y, z in (("e", YF, ZE), ("r", YR, ZR), ("k", YB, ZE), ("m", YF, .66), ("n", YB, .66), ("sm", (YF + YR) / 2, (ZE + ZR) / 2)): bar("gx" + n, (-GX, y, z), (GX, y, z), BT * (1.3 if n == "r" else 1))
for s in (-1, 1): bar(f"gy{s}", (s * GX, YF, ZE), (s * GX, YB, ZE)); bar(f"gz{s}", (s * GX, YR, .16), (s * GX, YR, ZR))
for o in [q for q in bpy.data.objects if q.name in ("gxe", "gxr", "gxk", "gxsm") or q.name[:2] in ("gs", "gt") and q.name[2:].isdigit()]: T.coll("world").objects.unlink(o); T.link(o, "noline"); _hull(o, .006, taper=0.0)      # modelled outline: drawn lines would shine through the blanket
def quad(n, pts, m): bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in pts]); o = T.mesh_obj(n, bm, m, "noline", smooth=False); o.visible_shadow = False; return o
quad("gl0", [(-GX, YF, .16), (GX, YF, .16), (GX, YF, ZE), (-GX, YF, ZE)], GLASS); quad("gl1", [(-GX, YF, ZE), (GX, YF, ZE), (GX, YR, ZR), (-GX, YR, ZR)], GLASS)
for i, x in enumerate((-.62, -.12, .38)):
    for j, (z0, z1) in enumerate(((.24, .60), (.74, 1.08))): quad(f"gg{i}{j}", [(x, YF - .004, z0), (x + .05, YF - .004, z0), (x + .19, YF - .004, z1), (x + .14, YF - .004, z1)], SHINE)
for i, x in enumerate((-.52, -.02, .50)):                # tomato plants on stakes
    L = [rod(f"tk{i}", V((x, .95, .17)), V((x, .95, 1.62)), .014, WOODP, c="noline")]
    for j in range(7): a = j * 2.4; L.append(blob(f"tl{i}{j}", (.17, .13, .12), (x + .11 * math.cos(a), .95 + .08 * math.sin(a), .36 + .17 * j), LEAFS, "noline", 30 + j + 7 * i, 14, 9))
    for j in range(8): a = j * 2.1 + i; L.append(T.ell(f"to{i}{j}", (.062, .062, .056), (x + .17 * math.cos(a), .80 + .03 * math.sin(a), .34 + .145 * j), TOM, c="noline", seg=16, rings=10))
    for o in L: _hull(o, .008, taper=0.0)
    fuse(f"tomp{i}", L)
def stepladder(n, x):
    s = 1 if x > 0 else -1
    for i, z in enumerate((.25, .50, .75)): T.box(f"{n}t{i}", (.37 - .025 * i, .17, .045), (x, .20 + .165 * i, z - .0225), T.toon("gn_lad", "#ffb43a", shadow=(.66, .52, .60)))
    for q in (-1, 1): bar_ = rod(f"{n}r{q}", V((x + q * .205, .035, 0)), V((x + q * .165, .563, .80)), .022, WOODP); rod(f"{n}b{q}", V((x + q * .205, .86, 0)), V((x + q * .165, .60, .80)), .020, WOODP)
LX = .900; stepladder("la", -LX); stepladder("lb", LX)

# ================================================================ the blanket
BW, BL = 1.60, 2.10; BK = Wrap("bk", BW, BL, .145, .060); BKB = Wrap("bkb", BW, BL, .145, .060, rings=2, seg=10)
_y = np.array([YR + 1.4 * (YR - YF) / SL, YR, YF - .02, YF - .06, YF - .06]); _z = np.array([ZR - 1.4 * (ZR - ZE) / SL, ZR, ZE - .02, ZE - .12, ZE - 1.1]) + np.array([.07, .07, .05, .0, .0])
def resample(y, z, n=400, blur=15):
    d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(y), np.diff(z)))]); t = np.linspace(0, d[-1], n); Y, Z = np.interp(t, d, y), np.interp(t, d, z); k = np.hanning(blur + 2)[1:-1]; k /= k.sum(); p = blur // 2
    Y, Z = (np.convolve(np.pad(q, p, mode="reflect", reflect_type="odd"), k, "valid") for q in (Y, Z)); return t, Y, Z
RT, RY_, RZ_ = resample(_y, _z); RIDGE = 1.4                # distance of the ridge along the roof path
def roofpath(d): d = np.asarray(d) + RIDGE; return np.interp(d, RT, RY_), np.interp(d, RT, RZ_)
def curve(pts):
    """blanket profile from (y, z) points, front hem first, stretched over its whole length"""
    t, y, z = resample(np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float), blur=41); return t / t[-1], y, z
HEM = 1.18 + .36                                          # where the hem hangs when it is on, measured from the ridge
def slide(f):
    d = .66
    for i, (a, b) in enumerate(TUGS): d += (HEM + .02 - .66) * (.30, .32, .38)[i] * ss((f - a) / (b - a))
    d += .13 * ss((f - SLIP) / 4); u = max(0, f - GO); return d + .012 * u * u
FM = farmer(); FX, FY = 0.0, -.40
AIR = curve([(-.95, 1.20), (-.78, 1.62), (-.35, 1.78), (.20, 1.50), (.62, 1.36), (.95, 1.72)]); OVER = curve([(-.92, .20), (-.84, .95), (-.66, 1.48), (-.36, 1.62), (.0, 1.40), (.30, 1.06), (.42, .70)]); GRD = curve([(-.84, .035), (-.62, .05), (-.36, .08), (-.05, .06), (.24, .08), (.41, .20), (.43, .54)])
BUMP = []                                                 # (centre, radii) of what is underneath
def blanket_fn(f):
    a1 = ss((f - GO - 2) / 4.5); a2 = max(0, min(1, (f - FLOP + 3.5) / 3.5)); a3 = max(0, min(1, (f - FLOP) / (DOWN - FLOP))) ** 1.5; set_ = math.exp(-max(0, f - DOWN) / 4) * math.sin(max(0, f - DOWN) * 1.1) * (f > DOWN); D = slide(f)
    def fn(u, v):
        s = v * BL; y, z = roofpath(np.minimum(D - s, 2.2)); x = (u - .5) * BW
        z = z - .10 * ss_((np.abs(x) - .70) / .10) * (1 - a1)                    # edges tucked over the sides
        if f < TUGS[2][1] + 6: pull = 1 - ss((f - TUGS[2][1]) / 6); w = np.clip(1 - s / .5, 0, 1) ** 2 * ss_((np.abs(x) - .2) / .6); y = y - .10 * w * pull; z = z + .05 * w * pull
        z = z + .010 * np.sin(x * 11 + f * .2) * np.clip(1 - s / .6, 0, 1)
        for (t, Y, Z), w in ((AIR, a1), (OVER, a2), (GRD, a3)):
            if w > 0: y = lerp(y, np.interp(v, t, Y), w); z = lerp(z, np.interp(v, t, Z), w)
        wave = a1 * (1 - a3); x = x * (1 - .11 * wave); z = z + wave * .05 * np.sin(x * 6 + s * 5 + f * .9); y = y + wave * .03 * np.sin(x * 9 + f * .7); z = z - wave * .22 * ss_((np.abs(x) - .30) / .5) * a2
        if a3 > 0: z = z + a3 * (.028 * np.sin(x * 7 + 1) * np.sin(s * 6) + .03 + .03 * set_ * np.sin(x * 5 + s * 4)); x = x * (1 + .03 * a3); y = y + a3 * .05 * np.sin(x * 4 + .6) * np.clip(1 - s / .7, 0, 1)
        for c, r in BUMP:
            q = np.sqrt(((x - c.x) / r[0]) ** 2 + ((y - c.y) / r[1]) ** 2); dome = c.z + r[2] * np.sqrt(np.clip(1 - q * q, 0, 1)); skirt = (c.z + r[2]) * np.exp(-np.maximum(0, q - .45) ** 2 * 1.5) * .96
            z = np.where(q < 1, np.maximum(z, dome), z); z = np.maximum(z, np.where(a3 > .2, skirt * a3, 0) * (q < 3.4))
        return np.stack([x, y, np.maximum(z, .035)], 1)
    return fn

# ================================================================ cast in motion
AL, MC = al(), marc(); PF = puffs(16)
def treads(z):
    """both feet on the step they stand on while the body moves smoothly between two steps"""
    lo = math.floor(z / .25 + 1e-6) * .25; u = (z - lo) / .25
    if u < .02: return ((.085, 0, 0), (-.085, 0, 0))
    a = lo + .25 * (1 - ss((1 - u) * 2)); b = lo + .25 * (1 - ss((1 - u) * 2 - 1)); return ((.085, -.02, a - z), (-.085, -.02, b - z))
def height(f): return .75 - .25 * ss((f - TUGS[1][0]) / 8) - .25 * ss((f - TUGS[2][0]) / 9)
def inventor(a, sd, f, corner):
    z = height(f); heave = sum(ss((f - p) / 4) * (1 - ss((f - q) / 3)) for p, q in TUGS); on = f < PATS[0] - 3; w = .015 * math.sin(f * .4 + sd); ph = f + (3 if sd > 0 else 0)
    yaw = k1(f, (PATS[0] - 5, -sd * 42), (PATS[0], -sd * 28), (PROUD - 2, -sd * 28), (PROUD + 5, -sd * 14), (SLIP, -sd * 14), (SLIP + 4, -sd * 36), (SLIP + 9, -sd * 20), (GO + 1, -sd * 20), (GO + 6, -sd * 16)); a.at(sd * LX, .20 + .165 * (z / .25 - 1), yaw, z)
    inn, out = ("R", "L") if sd > 0 else ("L", "R"); P0 = lambda x, y, z_: V((sd * x, y, z_)); hold = corner + V((sd * .015, -.03, .0)); rest = W3(a, (sd * .19, -.05, .58)); base = z
    if on: h_in = hold; h_out = k1(f, (F0, hold + V((sd * .10, .02, .04))), (PATS[0] - 8, hold + V((sd * .10, .02, .04))), (PATS[0] - 3, rest))
    else:
        pat = sum(max(0, 1 - abs(ph - p - 1.5) / 3.0) for p in PATS); pt = P0(.70, YF - .17 + .07 * pat, base + .70 - .02 * pat); prd = P0(.62, .22, base + .98 + w); cheer = P0(1.17, .28, base + 1.14 + w); grab = P0(.62, .18, base + .72)
        h_in = k1(f, (PATS[0] - 3, hold), (PATS[0], pt), (PROUD - 2, pt), (PROUD + 4, prd), (GO, prd), (GO + 3, grab), (DOWN, grab), (DOWN + 5, W3(a, (-sd * .13, -.20, .90)))) if not PATS[0] < f < PROUD - 2 else pt
        h_out = k1(f, (PROUD - 3, rest), (PROUD + 3, cheer), (SLIP, cheer), (SLIP + 4, W3(a, (sd * .26, -.12, .76))), (GO + 2, W3(a, (sd * .26, -.12, .76))), (GO + 6, W3(a, (sd * .27, -.06, 1.02))), (DOWN, W3(a, (sd * .27, -.06, 1.02))), (DOWN + 5, W3(a, (sd * .13, -.20, .90) if sd < 0 else (sd * .20, -.04, .60))))
    ex = "strain" if False else ("pained" if heave > .35 else "smile") if f < PATS[0] - 4 else "happy" if f < PROUD else "grin" if f < SLIP + 1 else "nervous" if f < GO + 2 else "shock" if f < PEEK[1] else "nervous" if sd > 0 else "worried"
    down = ss((f - GO - 3) / 6); L_, R_ = (h_in, h_out) if inn == "L" else (h_out, h_in)
    a.pose(f, ex, armL=L_, armR=R_, legs=treads(z), poles={inn: V((-sd * .1, -.4, -.25)), out: V((sd * .4, .2, -.2))}, lean=.10 * heave + .16 * down, bob=-.03 * heave + (.012 * abs(math.sin(f * .35)) if PROUD < f < SLIP else 0), head_yaw=-sd * (.10 + .14 * down), head_nod=.13 * down + .10 * heave - .05, head_tilt=sd * .06 * math.sin(f * .2), nb=f > SLIP)
def anim(f):
    BUMP.clear(); k = max(0, min(1, (f - FLOP) / (DOWN - FLOP))); pk = ss((f - PEEK[0]) / (PEEK[1] - PEEK[0])); hop = .04 * math.sin(math.pi * pk)
    # the farmer: watches, sees it coming, goes under, comes out in front with only his head
    fold = dict(armL=(-.085, -.165, .775 + .006 * math.sin(f * .1)), armR=(.085, -.150, .735), poles={"L": V((.5, -.2, -.25)), "R": V((-.5, -.2, -.25))})
    if f <= FLOP:
        up = ss((f - GO - 1) / 4); tap = .035 * max(0, math.sin(f * .55)) * (f < SLIP)
        FM.at(FX, FY, k1(f, (F0, 24), (PROUD - 4, 24), (PROUD + 4, -10), (GO, -10), (GO + 5, 14)))
        arms = fold if up < .1 else dict(armL=V((.27, FY - .10, lerp(.80, 1.32, up))), armR=V((-.27, FY - .10, lerp(.80, 1.32, up))))
        FM.pose(f, "bored" if f < TUGS[1][0] else "skeptical" if f < PROUD + 3 else "smug" if f < SLIP + 2 else "skeptical" if f < GO + 2 else "shock", head_yaw=k1(f, (F0, .42), (PATS[0], .42), (PATS[0] + 6, -.30), (PROUD, -.10), (SLIP, 0), (GO + 4, .15)), head_nod=-.12 - .22 * up, legs=((.085, 0, 0), (-.085, -.02, tap)), nb=f > GO, bob=-.05 * up, **arms)
    elif f < PEEK[0]: FM.at(FX, FY - .10 * k, 0, -.92 * ss(k * 1.2)); FM.pose(f, "shock", nb=True, breathe=False)
    else:
        wob = math.exp(-max(0, f - PEEK[1]) / 4) * math.sin((f - PEEK[1]) * 1.0) * (f > PEEK[1]); FM.at(FX, lerp(FY - .10, -1.04, pk), 0, -.925 + hop + .02 * wob)
        FM.pose(f, "shock" if f < PEEK[1] else "pained" if f < PEEK[1] + 3 else "angry", head_tilt=.16 * pk + .10 * wob + .025 * math.sin(f * 1.9) * (f > PEEK[1] + 3), head_nod=-.16 * pk, breathe=False, armL=(.12, .1, .60), armR=(-.12, .1, .60))
    hc = head(FM)
    if k > .35: g = ss((k - .35) / .32); BUMP.append((V((hc.x, hc.y, (hc.z + .08) * g)), (.36, .36, .30 * g)))
    if f > FLOP + 2: BUMP.append((V((.0, -.22, .0)), (.42, .40, .30 * ss((f - FLOP - 2) / 4) + .015 * math.sin(f * .5))))
    for i, (u, v) in enumerate(BK.c):                   # bubbles give way under the patting hands
        X, s = (u - .5) * BW, v * BL; q = sum(max(0, 1 - abs(f + (3 if X > 0 else 0) - p - 1.5) / 3.0) for p in PATS); BK.popped(i, .75 * q if abs(abs(X) - .70) < .16 and abs(s - .22) < .22 else 0)
    fn = blanket_fn(f); BK.shape(fn); BKB.shape(fn, side=-1); hid = f < GO; [setattr(o, "hide_render", hid) for o in BKB.objs]
    e = np.array([.03, .97]); cr = fn(e, np.array([.035, .035])); inventor(AL, -1, f, V(cr[0])); inventor(MC, 1, f, V(cr[1]))
    for i, o in enumerate(PF):                            # dust all round the hem when it lands
        u = (f - FLOP - 2 - (i % 2)) / 12
        if not 0 < u < 1: o.scale = (0, 0, 0); continue
        a = math.pi * ((1.0 + .36 * (i // 2) / 7) if i % 2 else (2.0 - .36 * (i // 2) / 7)); e_ = eo(u, 3); o.location = (math.cos(a) * (.80 + .42 * e_), -.25 + math.sin(a) * (.62 + .30 * e_), .10 + .16 * e_ * (1 + i % 3) * .5); q = .19 * (1 - u) ** 1.2 * min(1, u * 6 + .3); o.scale = (q,) * 3; o.rotation_euler = (0, i, math.radians(-68))
    cams(f, CAMS)
CAMS = [(F0, 0, GO, (.05, -4.98, 2.08), (0, .3, 1.36), 46, (-.04, -4.74, 2.0), (0, .3, 1.36), 46, 0, 5.0, V((0, .3, 1.4)), .1),
        (GO, 15, F1, (0, -4.95, 2.55), (0, -.5, .27), 46, (0, -4.80, 2.50), (0, -.5, .24), 46, 0, 5.0, V((0, -.6, .8)), .1)]
KICKS += [(FLOP, .9)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), flush=True)
    run(anim, soft={*BK.objs, *BKB.objs})
