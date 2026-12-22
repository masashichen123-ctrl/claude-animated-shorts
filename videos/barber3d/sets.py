# Sets of "Why barber poles are red and white": medieval shop interior, medieval street, London 1745, America (kit.main_street).
# Every set faces -Y (facades at y = 1.6), the street runs along X, the camera looks toward +X / +Y.
from kit import *

# ------------------------------------------------ shared medieval materials
TIMBER = T.toon("timber", "#ffffff", tex=P.planks("timber", "#5a3a28", "#24140e", 6, size=512, nails=False, grain=1.4))
OAK = T.toon("oak", "#ffffff", tex=P.planks("oak", "#9a6438", "#4a2a18", 5, size=512, vertical=False, grain=1.2))
SHING = [T.toon(f"shing{i}", "#ffffff", tex=P.tiles(f"shing{i}", c, s_, 6, bond=0.5, seed=40 + i)) for i, (c, s_) in
         enumerate((("#a5553c", "#4a2420"), ("#7a5a48", "#33241f"), ("#8c4a3e", "#3e1f1e")))]
COBBLE = T.toon("cobble", "#ffffff", tex=P.tiles("cobble", "#a8998a", "#5f5450", 7, bond=0.5, seed=17, jit=14))
PLASC = ["#ecd9b0", "#e2b878", "#d9dcc4", "#e8c9a4", "#c9d6cf", "#e6d2a0"]
PLAS = {}
def plas(k):
    c = PLASC[k % len(PLASC)]
    if c not in PLAS: PLAS[c] = T.toon("mpl" + c[1:], "#ffffff", tex=P.plaster("mpl" + c[1:], c, seed=50 + k % 6, patches=4))
    return PLAS[c]

def half_timber(x0, x1, h, k, side=1, c=W, y=1.6, shop=False):
    """jettied half-timbered house with a street gable. h = eaves height."""
    o = -side; w = x1 - x0; xm = (x0 + x1) / 2; j = 0.28; h1 = 2.7
    nm = f"ht{k}{side}"; D = 5.0
    g = MB(); g.box((w, D, h1), (xm, y - o * D / 2, h1 / 2)); g.box((w, D, h - h1), (xm, y - o * (D / 2) + o * j, h1 + (h - h1) / 2))
    rise = w * 0.62; ov = 0.32
    g.tri([(x0, h), (x1, h), (xm, h + rise)], y + o * j, y - o * (D - 0.3)); g.obj(nm + "_w", plas(k), c, 2.4)
    t = MB(); f0, f1 = y + o * 0.05, y + o * (j + 0.05)
    for z in (0.12, h1 - 0.1): t.box((w, 0.14, 0.2), (xm, f0, z))
    t.box((w + 0.1, 0.2, 0.22), (xm, f1, h1 + 0.08)); t.box((w + 0.1, 0.16, 0.2), (xm, f1, h - 0.05))
    n = max(2, round(w / 1.5))
    for i in range(n + 1):
        x = x0 + 0.1 + (w - 0.2) * i / n
        t.box((0.18, 0.13, h1), (x, f0, h1 / 2)); t.box((0.18, 0.13, h - h1), (x, f1, h1 + (h - h1) / 2))
        t.box((0.14, j + 0.12, 0.14), (x, y + o * (j / 2), h1 - 0.12))       # jetty brackets
    wn, gl = MB(), MB(); nz = [h1 + 1.25] + ([h1 + 3.3] if h > 6.4 else [])
    for z in nz:
        for i in range(n):
            xa, xb = x0 + 0.1 + (w - 0.2) * i / n, x0 + 0.1 + (w - 0.2) * (i + 1) / n
            if (i + k) % 2 == 0 or n < 3: window3d(wn, gl, (xa + xb) / 2, y + o * j, z, min(0.8, (xb - xa) * 0.55), 0.95, side, hood=False, ft=0.07)
            else:
                t.beam((xa, z - 0.9), (xb, z + 0.9), 0.15, 0.1, f1); t.beam((xa, z + 0.9), (xb, z - 0.9), 0.15, 0.1, f1)
    if len(nz) > 1: t.box((w, 0.14, 0.18), (xm, f1, h1 + 2.25))
    t.beam((xm, h), (xm, h + rise - 0.1), 0.16, 0.1, f1); t.beam((x0 + w * 0.25, h), (xm, h + rise * 0.5), 0.14, 0.1, f1); t.beam((x1 - w * 0.25, h), (xm, h + rise * 0.5), 0.14, 0.1, f1)
    L = math.hypot(w / 2, rise) + 0.35; a = math.atan2(rise, w / 2)
    for s_ in (-1, 1):
        cx = xm + s_ * (w / 4 + 0.10); cz = h + rise / 2 - 0.02
        r = T.box(f"{nm}_r{s_}", (L, D + ov, 0.14), (cx, y - o * (D / 2 - ov) + o * j, cz + 0.05), SHING[k % 3], c=c, rot=(0, s_ * a, 0)); T.uv_box(r, 2.2)
    if not shop:
        dx = x0 + w * 0.75; window3d(wn, gl, x0 + w * 0.33, y, 1.35, w * 0.32, 1.0, side, hood=False, ft=0.09)
        t.box((1.1, 0.14, 0.14), (dx, f0, 2.05))
        for q in (-0.52, 0.52): t.box((0.13, 0.14, 2.0), (dx + q, f0, 1.0))
        d = T.box(nm + "_d", (0.92, 0.08, 1.95), (dx, y + o * 0.03, 0.98), OAK, c=c); uvplane(d)
    t.obj(nm + "_t", TIMBER, c, 0.8); wn.obj(nm + "_wf", TIMBER, c, 0.8); gl.obj(nm + "_g", glass_mat("teal" if k % 2 else "blue", (3, 3), k), c, "plane")
    if k % 3 != 1: T.box(nm + "_ch", (0.55, 0.55, 1.5), (x0 + w * 0.2, y - o * 1.8, h + rise * 0.6), M["brick2"], c=c)

def barrel(name, x, y, c=W, s_=1.0):
    bm = T.bm_cyl(1.0, 1.0, 20); bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 0.5], cuts=6)
    for v in bm.verts: q = 0.24 + 0.06 * (1 - (v.co.z * 2) ** 2); v.co = Vector((v.co.x * q * s_, v.co.y * q * s_, v.co.z * 0.7 * s_))
    o = T.mesh_obj(name, bm, BARK if False else TIMBER, c); o.location = (x, y, 0.35 * s_); T.uv_box(o, 0.6)
    for k, z in enumerate((0.12, 0.58)): T.cyl(f"{name}_h{k}", 0.272 * s_, 0.05 * s_, (x, y, z * s_), M["dark"], c=c, seg=20)
    return o

def cart(name, x, y, c=W, yaw=0.0):
    root = grp_root(name, x, y, c, yaw); parts = [T.box(f"{name}_b", (1.7, 0.9, 0.12), (0, 0, 0.6), OAK, c=c)]
    for sy in (-0.45, 0.45): parts.append(T.box(f"{name}_s{sy}", (1.7, 0.06, 0.36), (0, sy, 0.8), OAK, c=c))
    for sy in (-0.56, 0.56):
        parts.append(torus(f"{name}_w{sy}", 0.45, 0.045, (0.1, sy, 0.48), (math.radians(90), 0, 0), TIMBER, c=c))
        for q in range(4): parts.append(T.box(f"{name}_k{sy}{q}", (0.88, 0.04, 0.05), (0.1, sy, 0.48), TIMBER, c=c, rot=(0, q * math.pi / 4, 0)))
    for sy in (-0.3, 0.3): parts.append(rod(f"{name}_h{sy}", (-0.8, sy, 0.6), (-1.7, sy, 0.45), 0.035, TIMBER, c=c))
    hay = blob(f"{name}_hay", (0.8, 0.42, 0.42), (0, 0, 0.92), T.toon("hay", "#ffffff", tex=P.leaves("hay", "#e0b04a", seed=77)), c, 5); parts.append(hay)
    for o in parts: o.parent = root

def stall(name, x, y, c=FAR, awn=0):
    T.box(f"{name}_t", (2.0, 0.8, 0.1), (x, y, 0.8), OAK, c=c)
    for sx in (-0.9, 0.9):
        for sy in (-0.35, 0.35): T.box(f"{name}_l{sx}{sy}", (0.08, 0.08, 2.1 if sy > 0 else 1.8), (x + sx, y + sy, 1.0 if sy > 0 else 0.9), TIMBER, c=c)
    a = T.box(f"{name}_a", (2.3, 1.3, 0.05), (x, y - 0.1, 2.0), (M["awn2"], M["awn3"], M["awn"])[awn], c=c, rot=(math.radians(16), 0, 0)); uvplane(a)
    rr = random.Random(x)
    for i in range(12): T.ell(f"{name}_f{i}", (0.1, 0.1, 0.1), (x - 0.8 + 0.145 * i, y - 0.15 + rr.uniform(-0.1, 0.15), 0.92), tc(("#d8453a", "#e8a03a", "#7aa83a")[i % 3]), c=c, seg=12, rings=8)

def sky_end(x=60):
    T.box("mchurch", (5, 5, 14), (x, -2, 7), tc("#d8c4a4"), c=FAR); T.cyl("mspire", 4.2, 10, (x, -2, 19), SHING[0], c=FAR, seg=4, r2=0.05, rot=(0, 0, math.radians(45)))
    for i, (hx, hy, rx, rz, col) in enumerate(((150, 30, 70, 26, "#7fae8c"), (180, -60, 90, 34, "#8fa9c8"), (130, -20, 50, 14, "#93c07a"))):
        T.ell(f"hill{i}", (rx, rx * 0.8, rz), (hx, hy, -2), tc(col, (0.75, 0.75, 0.88)), c=FAR, seg=32, rings=16)
    for i, a in enumerate(((175, 30, 40, 8), (240, 42, 66, 12), (150, 14, 30, 5), (270, -2, 58, 12), (205, 64, 52, 9), (125, 34, 36, 4.5))): cloud(f"cl{i}", *a, 200 + i)

def pole_mesh(name, r, L, mat, c=W):
    o = T.cyl(name, r, L, (0, 0, 0), mat, seg=32, c=c); me = o.data; me.uv_layers.new() if not me.uv_layers else None; u = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co; u[li].uv = ((math.atan2(v.y, v.x) / (2 * math.pi)) % 1.0, (v.z + L / 2) / 1.32 * 1.4)
        us = [u[li].uv[0] for li in p.loop_indices]
        if max(us) - min(us) > 0.5:
            for li in p.loop_indices:
                if u[li].uv[0] < 0.5: u[li].uv[0] += 1.0
    return o
RW = T.toon("polerw", "#ffffff", tex=P.stripes("polerw", ("#d8323a", "#fbf6ee"), 4), shadow=(0.7, 0.66, 0.85))

# ------------------------------------------------ medieval street
MPX, MPY = 1.15, 0.95          # the barber's pole on the pavement in front of the shop
MPL, MPZ = 1.5, 1.72           # wrapped part: length, centre height
def med_street():
    g = T.box("cob", (130, 12, 0.12), (25, -3.0, -0.06), COBBLE); T.uv_box(g, 1.7)
    T.box("grass", (60, 80, 0.1), (110, -4, -0.12), tc("#86b55a"), c=FAR)
    half_timber(-2.9, 2.9, 5.6, 0, shop=True)
    # shop front: door (right of the pole), shuttered window with a counter, dark doorway
    t = MB(); D_ = 2.0
    T.box("mdw", (0.95, 0.03, 2.0), (D_, 1.575, 1.0), T.flat("doorwaym", "#2a2230", 1.0), c="noline")
    for q in (-0.54, 0.54): t.box((0.13, 0.2, 2.05), (D_ + q, 1.5, 1.02))
    t.box((1.25, 0.22, 0.16), (D_, 1.5, 2.12))
    door = T.box("mdoor", (0.92, 0.07, 1.98), (D_ + 0.35, 1.05, 0.99), OAK, rot=(0, 0, math.radians(-75))); uvplane(door)
    fr, gl = MB(), MB(); window3d(fr, gl, -0.7, 1.6, 1.45, 1.9, 1.1, 1, hood=True, ft=0.1)
    fr.box((2.3, 0.5, 0.09), (-0.7, 1.38, 0.8)); fr.obj("mwf", TIMBER, W, 0.8); gl.obj("mwg", glass_mat("warm", (3, 2), 0), W, "plane"); t.obj("mdt", TIMBER, W, 0.8)
    for i, (x, col) in enumerate(((-1.4, "#5f9a8a"), (-1.1, "#c8573a"), (-0.75, "#e0a23a"), (-0.3, "#5f7fb0"), (0.05, "#8a5a9a"))):
        T.cyl(f"mj{i}", 0.075, 0.2, (x, 1.28, 0.95), tc(col), seg=14); T.cyl(f"mjl{i}", 0.05, 0.05, (x, 1.28, 1.07), M["bench"], seg=12)
    x = 2.9; k = 1
    for w_, h in ((4.6, 6.6), (5.2, 5.0), (4.2, 7.0), (5.6, 5.6), (4.4, 6.6), (5.0, 5.2), (4.8, 7.0), (5.0, 5.6)): half_timber(x, x + w_, h, k, c=FAR); x += w_; k += 1
    half_timber(-8.0, -2.9, 6.4, 9, c=FAR); half_timber(-13.0, -8.0, 5.2, 10, c=FAR)
    x = -8; k = 11
    for w_, h in ((5.0, 5.4), (4.6, 6.8), (5.4, 5.2), (4.4, 6.6), (5.2, 5.6), (4.8, 7.0), (5.0, 5.0), (5.4, 6.6), (5.0, 5.4)): half_timber(x, x + w_, h, k, side=-1, c=FAR, y=-8.4); x += w_; k += 1
    barrel("bar0", -1.95, 1.05); barrel("bar1", 3.35, 1.1, c=FAR); barrel("bar2", 3.9, 1.15, c=FAR, s_=0.85)
    cart("cart0", 6.6, -0.6, c=FAR, yaw=math.radians(12)); stall("st0", 10.5, 0.7, awn=0); stall("st1", 15.0, 0.6, awn=1); stall("st2", 6.0, -7.2, awn=2); stall("st3", 12.0, -7.2, awn=1)
    for i, (a, b, z) in enumerate(((5, 5.6, 4.9), (13, 13.4, 5.2), (21, 21.4, 4.8))):          # bunting across the street
        for q in range(15):
            u = q / 14; T.cyl(f"bn{i}_{q}", 0.17, 0.02, (a + (b - a) * u, 1.3 - 9.4 * u, z - 1.0 * math.sin(math.pi * u)), tc(("#d8453a", "#f4e6c4", "#3f7f9a")[q % 3]), c=FAR, seg=3, rot=(math.radians(90), 0, math.radians(60)))
    for i, xx in enumerate((-10, 19, 30)): tree(f"mt{i}", xx, -6.6, 2.6, c=FAR, seed=i + 3)
    sky_end(62)
    T.cyl("mpost", 0.045, 3.0, (MPX, MPY, 1.5), TIMBER, seg=14); T.cyl("mbase", 0.24, 0.16, (MPX, MPY, 0.08), M["plinth"], seg=20)
    T.ell("mknob", (0.1, 0.1, 0.1), (MPX, MPY, 2.62), tc("#e0a83a"))
    T.cyl("mcapt", 0.12, 0.07, (MPX, MPY, MPZ + MPL / 2 + 0.05), tc("#e0a83a")); T.cyl("mcapb", 0.12, 0.07, (MPX, MPY, MPZ - MPL / 2 - 0.05), tc("#e0a83a"))
    p = pole_mesh("mpole", 0.1, MPL, RW); p.location = (MPX, MPY, MPZ)
    return dict(pole=p, ribs=[ribbon(i) for i in range(4)])

RN, RM = 40, 5
def ribbon(i):
    bm = bmesh.new(); vv = [[bm.verts.new((j, 0, k)) for j in range(RM + 1)] for k in range(RN + 1)]
    for k in range(RN):
        for j in range(RM): bm.faces.new((vv[k][j], vv[k][j + 1], vv[k + 1][j + 1], vv[k + 1][j]))
    col = ("#fbf6ee", "#d8323a")[i % 2]
    o = T.mesh_obj(f"rib{i}", bm, T.toon("rib" + col[1:], col, shadow=(0.72, 0.66, 0.84), ao=False), W); return o
def pose_ribbon(o, i, twist, t, wind=0.0, drop=1.0, spin=0.0):
    """bandage strip on the pole. twist 0: four loose strips hanging from the top; 1: wound tight in a two-turn spiral."""
    co = []; base = i * math.pi / 2 + spin
    for k in range(RN + 1):
        u = k / RN; a = base + twist * u * 2 * math.pi * 1.6
        loose = (1 - twist)
        r = 0.075 + twist * 0.012 + loose * (0.03 + 0.17 * u ** 1.3)
        half = (math.pi / 4) * (twist * 1.03 + loose * 0.75 * (1 - 0.35 * u))
        sw = loose * 0.06 * u * math.sin(t * 0.22 + i * 1.7 + u * 4) + wind * 0.42 * u ** 1.4 * loose; fl = wind * loose * 0.07 * math.sin(t * 0.8 + u * 9 + i) * u
        z = MPZ + MPL / 2 - u * MPL * drop * (1 - 0.12 * wind * loose)
        for j in range(RM + 1):
            q = a + half * (2 * j / RM - 1); rr = r * (1 if twist > 0.5 else 1)
            co += [MPX + math.cos(q) * rr + sw, MPY + math.sin(q) * rr + fl, z + (0.0 if twist > 0.9 else wind * loose * 0.12 * u)]
    o.data.vertices.foreach_set("co", co); o.data.update()

# ------------------------------------------------ medieval shop interior
CHX, CHY = 0.10, 0.15          # chair
STX, STY = 0.44, -0.12         # the wooden pole the patient grips
def shop_interior():
    fl = T.box("floor", (7, 8, 0.1), (0, -2, -0.05), T.toon("floorw", "#ffffff", tex=P.planks("floorw", "#a8744a", "#52301e", 6, vertical=False, size=1024, joints=True))); T.uv_box(fl, 1.8)
    w = T.box("bw", (7.0, 0.2, 3.6), (0, 1.7, 1.8), plas(0)); T.uv_box(w, 2.4)
    for s_ in (-1, 1):
        o = T.box(f"sw{s_}", (0.2, 8, 3.6), (s_ * 2.75, -2.2, 1.8), plas(3)); T.uv_box(o, 2.4); o.visible_shadow = False
    t = MB()
    for x in (-2.6, -1.35, 1.35, 2.6): t.box((0.2, 0.14, 3.6), (x, 1.55, 1.8))
    t.box((5.4, 0.15, 0.2), (0, 1.55, 0.12)); t.box((5.4, 0.15, 0.2), (0, 1.55, 2.72))
    t.beam((-2.5, 0.2), (-1.45, 1.1), 0.15, 0.1, 1.56); t.beam((1.45, 2.6), (2.5, 1.7), 0.15, 0.1, 1.56)
    for s_ in (-1, 1):
        for y in (0.6, -0.9, -2.4): t.box((0.12, 0.2, 3.6), (s_ * 2.62, y, 1.8))
        t.box((0.12, 6, 0.2), (s_ * 2.62, -1.2, 2.72))
    t.obj("itb", TIMBER, W, 0.8)
    for i, y in enumerate((1.0, -0.4, -1.8)):
        b = T.box(f"cb{i}", (5.6, 0.22, 0.24), (0, y, 3.05), TIMBER); b.visible_shadow = False
    # leaded window with daylight, wide sill
    fr, gl = MB(), MB(); window3d(fr, gl, 0, 1.6, 1.75, 1.7, 1.35, 1, hood=False, ft=0.12)
    for x in (-0.28, 0.28): fr.box((0.05, 0.08, 1.35), (x, 1.55, 1.75))
    fr.box((1.7, 0.08, 0.05), (0, 1.55, 1.75)); fr.box((2.2, 0.36, 0.09), (0, 1.42, 0.98)); fr.obj("iwf", TIMBER, W, 0.8)
    gl.obj("iwg", glass_mat("warm", (3, 3), 1), W, "plane")
    # shelves with jars and bottles, both sides of the window
    sh = MB(); rr = random.Random(4); C = ("#5f9a8a", "#c8573a", "#e0a23a", "#5f7fb0", "#8a5a9a", "#e9dcc0")
    for sx in (-1, 1):
        for z in (1.35, 1.9):
            sh.box((0.98, 0.3, 0.06), (sx * 1.98, 1.42, z))
            for i in range(4):
                x = sx * 1.98 - 0.36 + 0.24 * i; h = rr.uniform(0.16, 0.3); r = rr.uniform(0.06, 0.085); c = tc(C[rr.randrange(6)]); n = f"jr{sx}{z}{i}"
                T.cyl(n, r, h, (x, 1.40, z + 0.03 + h / 2), c, seg=16); T.cyl(n + "c", r * 0.7, 0.05, (x, 1.40, z + 0.055 + h), M["bench"], seg=12)
    sh.obj("shelf", OAK, W, 0.8)
    for i, x in enumerate((-2.2, -1.75, 1.7, 2.15)):            # herbs hanging from the beam
        blob(f"hb{i}", (0.09, 0.09, 0.2), (x, 1.36, 2.45), LEAF[i % 3], W, 90 + i, seg=12, rings=8); rod(f"hbs{i}", (x, 1.36, 2.6), (x, 1.36, 2.75), 0.012, M["bench"])
    # side table with basin, towels, candle; barrel; stool; rug
    T.box("tb", (0.95, 0.6, 0.08), (-1.95, 0.75, 0.78), OAK)
    for a in (-0.4, 0.4):
        for b in (-0.22, 0.22): T.box(f"tbl{a}{b}", (0.07, 0.07, 0.75), (-1.95 + a, 0.75 + b, 0.38), TIMBER)
    T.cyl("basin", 0.14, 0.13, (-2.1, 0.7, 0.89), tc("#e0a83a"), seg=24, r2=0.21)
    for i in range(3): T.box(f"tw{i}", (0.26, 0.2, 0.06), (-1.68, 0.75, 0.85 + 0.06 * i), tc(("#fbf6ee", "#e2574a", "#fbf6ee")[i]))
    T.cyl("cnd", 0.035, 0.2, (1.0, 1.38, 1.12), tc("#fbf3dc"), seg=12); T.ell("cnf", (0.025, 0.025, 0.055), (1.0, 1.38, 1.27), T.flat("flame", "#ffd070", 3.0), c="noline")
    barrel("ibar", 2.05, 0.85); T.cyl("ibas", 0.18, 0.1, (2.05, 0.85, 0.75), M["metal"], seg=20, r2=0.24)
    T.cyl("rug", 1.25, 0.004, (0.05, -0.15, 0.003), tc("#a8433c"), seg=40); T.cyl("rug2", 1.0, 0.004, (0.05, -0.15, 0.006), tc("#e8c98a"), seg=40); T.cyl("rug3", 0.88, 0.004, (0.05, -0.15, 0.009), tc("#3f6f7a"), seg=40)
    # chair
    T.box("ch_s", (0.52, 0.46, 0.08), (CHX, CHY + 0.02, 0.38), OAK)
    T.box("ch_b", (0.52, 0.07, 0.62), (CHX, CHY + 0.27, 0.70), OAK)
    for a in (-0.22, 0.22):
        for b in (-0.17, 0.2): T.box(f"chl{a}{b}", (0.06, 0.06, 0.36), (CHX + a, CHY + b, 0.18), TIMBER)
    # the grip pole
    T.cyl("grip", 0.034, 1.75, (STX, STY, 0.88), OAK, seg=16); T.ell("gripk", (0.06, 0.06, 0.06), (STX, STY, 1.77), OAK); T.cyl("gripb", 0.17, 0.08, (STX, STY, 0.06), TIMBER, seg=20)

# ------------------------------------------------ London, 1745
GPX, GPY = 0.35, 0.12
GPL, GPZ = 1.45, 1.7
def geo_street():
    pv = T.box("gpv", (120, 4.4, 0.12), (30, -0.5, -0.06), M["pave"]); T.uv_box(pv, 1.6)
    rd = T.box("grd", (120, 8, 0.1), (30, -6.8, -0.12), COBBLE); T.uv_box(rd, 1.7); T.box("gcb", (120, 0.22, 0.16), (30, -2.75, -0.04), M["curb"])
    pv2 = T.box("gpv2", (120, 4, 0.12), (30, -12.6, -0.06), M["pave"], c=FAR); T.uv_box(pv2, 1.6); T.box("ggr", (70, 90, 0.1), (100, -5, -0.14), tc("#a0a052"), c=FAR)
    K_ = [5, 1, 11, 0, 12, 5, 1, 10]                      # warm bricks and creams
    def row(x, side, ws, k0):
        for i, (w_, h) in enumerate(ws):
            k = K_[(i + k0) % 8] + 14 * (i + k0 + (20 if side < 0 else 0)); building(x, x + w_, h, side, k); x += w_
    row(-3.0, 1, ((5.8, 7.4), (5.0, 8.2), (5.4, 7.0), (5.0, 8.4), (5.6, 7.4), (5.0, 8.0), (5.0, 7.2), (5.2, 8.4)), 0)
    row(-14.0, 1, ((5.5, 8.0), (5.5, 7.2)), 9)
    row(-12.0, -1, ((6.0, 7.8), (5.4, 8.4), (6.0, 7.2), (5.6, 8.0), (6.0, 7.4), (5.4, 8.4), (6.0, 7.2), (6.0, 8.0)), 3)
    T.cyl("gdome", 5, 9, (66, -4, 12), tc("#e3cfae"), c=FAR, seg=28); T.ell("gdome2", (5.2, 5.2, 6), (66, -4, 16.5), tc("#7f97a8"), c=FAR); T.cyl("gdome3", 0.8, 4, (66, -4, 24), tc("#e3cfae"), c=FAR, seg=12)
    for i, (hx, hy, rx, rz, col) in enumerate(((150, 30, 70, 20, "#c79a78"), (180, -60, 90, 28, "#b08fa0"))): T.ell(f"hill{i}", (rx, rx * 0.8, rz), (hx, hy, -2), tc(col, (0.75, 0.75, 0.88)), c=FAR)
    for i, a in enumerate(((175, 30, 40, 8), (240, 42, 66, 12), (150, 14, 30, 5), (270, -2, 58, 12), (205, 64, 52, 9))): cloud(f"cl{i}", *a, 200 + i)
    for i, xx in enumerate((3.6, 10, 17, 24, 31)): lamp(f"glp{i}", xx, -2.2, c=FAR)
    planter("gp0", 2.2, 1.15, c=W); planter("gp1", -2.6, 1.1, flowers="#f6d24a"); barrel("gb0", 5.2, 1.0, c=FAR); cart("gcart", 9.0, -4.6, c=FAR)
    T.cyl("gpost", 0.05, 2.9, (GPX, GPY, 1.45), M["dark"], seg=14); T.cyl("gbase", 0.25, 0.18, (GPX, GPY, 0.09), M["plinth"], seg=20)
    G = tc("#e0a83a"); T.ell("gknob", (0.12, 0.12, 0.12), (GPX, GPY, 2.62), G); T.cyl("gct", 0.13, 0.08, (GPX, GPY, GPZ + GPL / 2 + 0.05), G); T.cyl("gcb2", 0.13, 0.08, (GPX, GPY, GPZ - GPL / 2 - 0.05), G)
    p = pole_mesh("gpole", 0.1, GPL, RW); p.location = (GPX, GPY, GPZ); return dict(pole=p)

# ------------------------------------------------ America: the demo street + flag
FLX, FLY = -0.55, 0.95
def flag_tex():
    from PIL import Image, ImageDraw
    d_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tex"); fn = os.path.join(d_, "usflag.png")
    im = Image.new("RGB", (1140, 780), "#fbf6ee"); d = ImageDraw.Draw(im)
    for i in range(0, 13, 2): d.rectangle((0, i * 60, 1140, i * 60 + 59), fill="#c92f3a")
    d.rectangle((0, 0, 456, 419), fill="#2f4a8f")
    for r in range(9):
        for c in range(6 if r % 2 == 0 else 5):
            x = 38 + c * 76 + (38 if r % 2 else 0); y = 42 + r * 42
            d.polygon([(x + (19 if q % 2 == 0 else 8) * math.sin(q * math.pi / 5), y - (19 if q % 2 == 0 else 8) * math.cos(q * math.pi / 5)) for q in range(10)], fill="#fbf6ee")
    im.save(fn); return fn
FNX, FNY = 24, 12
def us_street():
    S = main_street(); old = S["pole"]; loc = old.location.copy(); L_ = S["PL"]; bpy.data.objects.remove(old)
    S["pole"] = pole_mesh("pole_us", 0.085, L_, RW); S["pole"].location = loc
    S["bwr"] = M["pole"]
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); vv = [[bm.verts.new((i, 0, j)) for i in range(FNX + 1)] for j in range(FNY + 1)]
    for j in range(FNY):
        for i in range(FNX):
            f_ = bm.faces.new((vv[j][i], vv[j][i + 1], vv[j + 1][i + 1], vv[j + 1][i]))
            for lp, (a, b) in zip(f_.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))): lp[uvl].uv = (a / FNX, b / FNY)
    S["flag"] = T.mesh_obj("flag", bm, T.toon("flagm", "#ffffff", tex=flag_tex(), shadow=(0.7, 0.68, 0.86), ao=False), W)
    # flag pole leans out of the facade above the barber pole
    a, b = Vector((1.35, 1.55, 2.75)), Vector((0.95, 0.10, 4.05)); S["fa"], S["fb"] = a, b
    rod("fpole", a, b, 0.03, M["bench"]); T.ell("fknob", (0.06, 0.06, 0.06), b, tc("#e0a83a"))
    return S
def pose_flag(S, t):
    a, b = S["fa"], S["fb"]; L = 1.15; H = 0.78; ax = (a - b).normalized(); co = []
    for j in range(FNY + 1):
        p0 = b + ax * (0.05 + H * (1 - j / FNY))
        for i in range(FNX + 1):
            u = i / FNX; w = math.sin(u * 7 - t * 0.28 + j * 0.12) * 0.075 * u ** 0.7
            q = p0 + Vector((1, 0.12, -0.10)) * L * u + Vector((-0.12, 1, 0.1)) * w + Vector((0, 0, -0.1 * u * u))
            co += [q.x, q.y, q.z]
    S["flag"].data.vertices.foreach_set("co", co); S["flag"].data.update()
