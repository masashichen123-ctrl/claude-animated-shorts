# Cutaway set: city street on top, brick shaft sliced open below. Frames 56-499 (square lid falls through its own hole)
# and 1150-1281 (round lid can't). The lids are never keyframed in height: solve_* works out how low the lid can sit for
# a given turn / tilt over the true ring, so it rests, slides, slips or falls exactly when the geometry lets it.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull

S_, TH = 0.80, 0.070                     # lid side / diameter, thickness
HO, SEAT, RCW, FRW = 0.36, -0.085, 0.415, 0.45   # half opening, ledge height, half recess, half frame
YC = -0.47                               # the plane the ground is sliced on
CX, CYB, FL, CEIL = 1.0, 1.0, -2.15, -0.27    # shaft half width, back wall, floor, ceiling
END = lambda f: f > 800                  # the second range: round lid, no square one

# ------------------------------------------------ materials
def tm(name, tex, **k): return T.toon(name, "#ffffff", tex=tex, **k)
ROADM = tm("mroad", P.asphalt("mroad", "#6d6a7c"))
CONC = tm("mconc", P.asphalt("mconc", "#b9b2ab", seed=6))
GRAV = tm("mgrav", P.asphalt("mgrav", "#d3a45c", seed=8))
CLAY = tm("mclay", P.asphalt("mclay", "#c96f3d", seed=9))
SAND = tm("msand", P.asphalt("msand", "#dd9a4e", seed=10))
SOIL = tm("msoil", P.asphalt("msoil", "#8a4f3a", seed=11))
ROCK = tm("mrock", P.asphalt("mrock", "#66608c", seed=12))
SHAD2 = (0.60, 0.52, 0.66)
BRW = tm("mbrw", P.brick("mbrw", "#c9684c", "#77504a", seed=31), shadow=SHAD2)
BRC = tm("mbrc", P.brick("mbrc", "#a2432f", "#5a2a26", seed=32))
FLO = tm("mflo", P.tiles("mflo", "#a99a8c", "#5f5450", 5, bond=0.5, seed=33), shadow=SHAD2)
PIPE = soft("pipeg", "#3fa98c", shade=(0.45, 0.50, 0.66), lo=0.0, hi=1.2, gloss=0.5)
PIPE2 = soft("pipeb", "#e9a63a", shade=(0.62, 0.45, 0.50), lo=0.0, hi=1.2, gloss=0.5)
REDM = soft("redv", "#e0403a", shade=(0.55, 0.40, 0.55), lo=0.0, hi=1.2, gloss=0.5)
STEELM = soft("ladst", "#aeb7c9", shade=(0.45, 0.47, 0.66), lo=0.0, hi=1.2, gloss=0.5)
ORG = soft("coneo", "#ff7a26", shade=(0.68, 0.45, 0.50), lo=0.0, hi=1.3, gloss=0.3)
WHT = soft("conew", "#fbf6ee", shade=(0.72, 0.72, 0.86), lo=0.0, hi=1.3)
WAT = soft("water", "#57b9e8", shade=(0.62, 0.68, 0.86), lo=0.0, hi=1.3, gloss=0.4)
DARKF = T.flat("holedark", "#2a1f33")

# ------------------------------------------------ building blocks
def shp(kind):
    if kind == "round": return lambda a: 1.0
    return lambda a: 1.0 / max(abs(math.cos(a)), abs(math.sin(a)))
def ring_mesh(name, prof, kind, mat, n=96, c="world", uv=None):
    """closed profile [(half size, z)] swept round the hole; every point scaled by the outline of the hole's shape"""
    f_ = shp(kind); bm = bmesh.new(); rows = []
    for i in range(n):
        a = 2 * math.pi * i / n; k = f_(a); rows.append([bm.verts.new((h * k * math.cos(a), h * k * math.sin(a), z)) for h, z in prof])
    for i in range(n):
        p, q = rows[i], rows[(i + 1) % n]
        for j in range(len(prof)): m = (j + 1) % len(prof); bm.faces.new((p[j], q[j], q[m], p[m]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if kind == "square": bmesh.ops.dissolve_limit(bm, angle_limit=0.01, verts=bm.verts[:], edges=bm.edges[:])
    o = T.mesh_obj(name, bm, mat, c, smooth=False)
    if uv: T.uv_box(o, uv)
    return o
def slab(name, x0, x1, y0, y1, z0, z1, h, kind, mat, uv):
    """flat slab with a true hole of half size h"""
    f_ = shp(kind); th = sorted(set([round(2 * math.pi * i / 96, 6) for i in range(96)] + [round(math.atan2(y, x) % (2 * math.pi), 6) for x in (x0, x1) for y in (y0, y1)]))
    def outer(a):
        c, s = math.cos(a), math.sin(a); t = 1e9
        if c > 1e-9: t = min(t, x1 / c)
        if c < -1e-9: t = min(t, x0 / c)
        if s > 1e-9: t = min(t, y1 / s)
        if s < -1e-9: t = min(t, y0 / s)
        return t * c, t * s
    bm = bmesh.new(); R = []
    for a in th:
        k = f_(a) * h; i_ = (k * math.cos(a), k * math.sin(a)); o_ = outer(a); R.append([bm.verts.new((*q, z)) for q in (i_, o_) for z in (z0, z1)])
    for i in range(len(th)):
        (a, b, c, d), (e, f, g, h_) = R[i], R[(i + 1) % len(th)]
        for q in ((b, f, h_, d), (a, c, g, e), (a, e, f, b), (c, d, h_, g)): bm.faces.new(q)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.dissolve_limit(bm, angle_limit=0.004, verts=bm.verts[:], edges=bm.edges[:])
    o = T.mesh_obj(name, bm, mat, "world", smooth=False); T.uv_box(o, uv); return o
def wob(x, k): return 0.045 * math.sin(x * 2.1 + k * 1.9) + 0.025 * math.sin(x * 5.3 + k * 3.1)
def layer(name, top, bot, k0, k1, mat, x0=-7.0, x1=7.0):
    """one soil layer on the slice, with a wavy top and bottom; the brick-lined shaft is left out of it"""
    W_ = CX + 0.13; zf = FL - 0.14
    def spans():
        if bot >= zf: return [(x0, -W_, None), (W_, x1, None)]
        if top <= zf + 0.10: return [(x0, x1, None)]
        return [(x0, -W_, None), (-W_, W_, zf), (W_, x1, None)]
    bm = bmesh.new()
    for a, b, cap in spans():
        n = max(2, int((b - a) / 0.1)); T_, B_ = [], []
        for i in range(n + 1):
            x = a + (b - a) * i / n; t = top + (wob(x, k0) if k0 else 0); q = bot + (wob(x, k1) if k1 else 0)
            if cap is not None: t = cap
            T_.append((x, t)); B_.append((x, q))
        pts = T_ + B_[::-1]; f0 = [bm.verts.new((x, YC, z)) for x, z in pts]; f1 = [bm.verts.new((x, YC + 0.9, z)) for x, z in pts]
        for i in range(n): j = 2 * n + 1 - i; bm.faces.new((f0[i], f0[i + 1], f0[j - 1], f0[j]))
        for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((f0[i], f1[i], f1[j], f0[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4)
    o = T.mesh_obj(name, bm, mat, "world", smooth=False); T.uv_box(o, 1.3); return o

# ------------------------------------------------ the ground, sliced
VAR = {"round": [], "square": []}
for kd in VAR:
    v = VAR[kd]
    v.append(slab(f"asph_{kd}", -7.0, 7.0, YC, 3.4, -0.11, 0.0, FRW, kd, ROADM, 2.4))
    v.append(slab(f"conc_{kd}", -7.0, 7.0, YC, 3.4, CEIL, -0.11, FRW, kd, CONC, 1.4))
    v.append(ring_mesh(f"frame_{kd}", [(FRW, 0.004), (RCW, 0.004), (RCW, SEAT), (HO, SEAT), (HO, CEIL - 0.03), (FRW + 0.03, CEIL - 0.03), (FRW + 0.03, CEIL), (FRW, CEIL)], kd, IRON2))
layer("L_grav", CEIL, -0.56, 0, 1, GRAV); layer("L_clay", -0.56, -1.30, 1, 2, CLAY); layer("L_sand", -1.30, -2.05, 2, 3, SAND)
layer("L_soil", -2.05, -3.10, 3, 4, SOIL); layer("L_rock", -3.10, -6.5, 4, 0, ROCK)
def bx(name, a, b, mat, uv=None, c="world"):
    o = T.box(name, [q - p for p, q in zip(a, b)], [(p + q) / 2 for p, q in zip(a, b)], mat, c=c)
    if uv: T.uv_box(o, uv)
    return o
W_ = CX + 0.13
for s_ in (-1, 1):
    a, b = sorted((s_ * CX, s_ * W_)); bx(f"wl{s_}", (a, YC - 0.004, FL), (b, CYB + 0.1, CEIL), BRW, 1.6)
    bx(f"wlc{s_}", (a, YC - 0.010, FL), (b, YC - 0.004, CEIL), BRC, 1.1)
bx("wback", (-CX, CYB, FL), (CX, CYB + 0.12, CEIL), BRW, 1.6)
bx("wfl", (-W_, YC - 0.004, FL - 0.14), (W_, CYB + 0.1, FL), FLO, 1.3)
bx("wflc", (-W_, YC - 0.010, FL - 0.14), (W_, YC - 0.004, FL - 0.012), CONC, 1.0)
rs = random.Random(5)
def stone(i, x, z, r, col):
    bm = T.bm_sphere(1, 14, 9); q = random.Random(i)
    for v in bm.verts: k = 1 + 0.10 * math.sin(v.co.x * 3 + i) + 0.08 * math.sin(v.co.z * 4 + 2 * i); v.co = V((v.co.x * r * 1.25 * k, v.co.y * 0.05, v.co.z * r * k))
    o = T.mesh_obj(f"stone{i}", bm, soft("st" + col[1:], col, shade=(0.58, 0.55, 0.72), lo=0.0, hi=1.3), "world"); o.location = (x, YC, z); o.rotation_euler = (0, q.uniform(-0.6, 0.6), 0)
i = 0
for x, z, r, c in ((-1.42, -0.80, .10, "#e8b27a"), (-1.75, -1.08, .07, "#a8543a"), (1.36, -1.02, .11, "#e8b27a"), (1.72, -0.74, .06, "#a8543a"), (-1.30, -1.62, .06, "#b9743a"), (-1.62, -1.73, .10, "#f0c98a"),
                   (1.55, -1.72, .09, "#f0c98a"), (1.28, -1.94, .05, "#b9743a"), (-1.45, -2.45, .13, "#a98a86"), (-1.95, -2.25, .08, "#6a3a30"), (1.42, -2.42, .10, "#a98a86"), (1.80, -2.75, .13, "#6a3a30"),
                   (-0.7, -2.90, .10, "#a98a86"), (0.35, -2.86, .07, "#6a3a30"), (0.85, -2.98, .09, "#a98a86"), (-0.2, -3.45, .17, "#8f88b8"), (1.1, -3.6, .2, "#8f88b8"), (-1.3, -3.5, .22, "#4d4870"), (-2.3, -1.4, .12, "#e8b27a"), (2.3, -1.2, .1, "#e8b27a")):
    stone(i, x, z, r, c); i += 1
for k in range(46):
    x = rs.uniform(-2.6, 2.6); z = rs.uniform(-0.50, -0.34)
    if abs(x) > W_ + 0.05: stone(100 + k, x, z, rs.uniform(0.018, 0.04), rs.choice(("#f3dcae", "#a9764a", "#8f8794")))
# a buried bone and a snail shell, just for fun
BONE = soft("bone", "#fbf1d8", shade=(0.74, 0.68, 0.78), lo=0.0, hi=1.3)
rod("bone", (1.30, YC, -2.20), (1.62, YC, -2.12), 0.028, BONE)
for k, (x, z) in enumerate(((1.29, -2.165), (1.285, -2.235), (1.63, -2.085), (1.64, -2.155))): T.ell(f"bonek{k}", (0.042,) * 3, (x, YC, z), BONE, seg=14, rings=8)
for k in range(12):
    a = k * 0.62; r = 0.015 + 0.0085 * k; T.ell(f"amm{k}", (0.018 + 0.0032 * k, 0.03, 0.018 + 0.0032 * k), (-1.62 + r * math.cos(a), YC, -1.42 + r * math.sin(a)), BONE, seg=12, rings=7)
# grass roots / cut service pipes in the slice
for k, (x, z, r, m) in enumerate(((-1.62, -0.60, 0.075, PIPE), (1.62, -0.52, 0.06, PIPE2), (1.80, -0.52, 0.06, PIPE2))):
    o = torus(f"cutp{k}", r, 0.018, (x, YC - 0.012, z), (math.radians(90), 0, 0), m, seg=28); T.cyl(f"cutpi{k}", r, 0.02, (x, YC - 0.004, z), DARKF, seg=24, rot=(math.radians(90), 0, 0))

# ------------------------------------------------ inside the shaft
def pipe(name, pts, r, m):
    for k in range(len(pts) - 1): rod(f"{name}{k}", pts[k], pts[k + 1], r, m)
    for k in range(1, len(pts) - 1): T.ell(f"{name}j{k}", (r * 1.35,) * 3, pts[k], m, seg=16, rings=10)
def flange(name, p, r, ax, m):
    T.cyl(name, r, 0.05, p, m, seg=20, rot={"x": (0, math.radians(90), 0), "y": (math.radians(90), 0, 0), "z": (0, 0, 0)}[ax])
pipe("pa", [(-1.0, 0.86, -0.62), (1.0, 0.86, -0.62)], 0.065, PIPE)
for x in (-0.72, 0.05, 0.86): flange(f"paf{x}", (x, 0.86, -0.62), 0.095, "x", PIPE)
pipe("pb", [(-1.0, 0.90, -0.84), (1.0, 0.90, -0.84)], 0.035, PIPE2)
for x in (-0.42, 0.62): bx(f"pbr{x}", (x - 0.03, 0.80, -0.92), (x + 0.03, 1.0, -0.54), STEELM)
# the pipe he works on: out of the right wall, up to the ceiling, with a valve
VX, VY, VZ = 0.56, 0.24, FL + 0.80
pipe("pv", [(1.0, VY, VZ), (0.80, VY, VZ), (0.80, VY, CEIL)], 0.055, PIPE); rod("pvs", (0.80, VY, VZ), (0.60, VY, VZ), 0.05, PIPE); flange("pvf", (0.68, VY, VZ), 0.085, "x", PIPE); flange("pvf2", (0.80, VY, -1.05), 0.085, "z", PIPE); flange("pvf3", (0.96, VY, VZ), 0.10, "x", PIPE)
wheel = _em("wheel"); wheel.location = (VX, VY, VZ)
w = torus("whr", 0.105, 0.017, (0, 0, 0), (0, math.radians(90), 0), REDM, seg=32); w.parent = wheel
for k in range(2): q = rod(f"whs{k}", (0, 0.10 * math.cos(k * math.pi / 2), 0.10 * math.sin(k * math.pi / 2)), (0, -0.10 * math.cos(k * math.pi / 2), -0.10 * math.sin(k * math.pi / 2)), 0.012, REDM); q.parent = wheel
q = T.ell("whh", (0.03, 0.03, 0.03), (0, 0, 0), REDM, seg=14, rings=9); q.parent = wheel
# ladder on the back wall
LX = 0.30
for s_ in (-1, 1): rod(f"ldr{s_}", (LX + 0.17 * s_, 0.90, FL), (LX + 0.17 * s_, 0.90, CEIL), 0.022, STEELM)
for k in range(7): rod(f"ldg{k}", (LX - 0.17, 0.90, FL + 0.24 + 0.24 * k), (LX + 0.17, 0.90, FL + 0.24 + 0.24 * k), 0.016, STEELM)
# drain mouth on the back wall, with a trickle
torus("dm", 0.21, 0.04, (-0.42, CYB - 0.01, -1.73), (math.radians(90), 0, 0), CONC, seg=36, rs=10); T.cyl("dmi", 0.21, 0.02, (-0.42, CYB - 0.008, -1.73), DARKF, seg=32, rot=(math.radians(90), 0, 0))
for k in range(5): rod(f"dmb{k}", (-0.58 + 0.08 * k, CYB - 0.03, -1.73 - math.sqrt(0.21 ** 2 - (-0.16 + 0.08 * k) ** 2)), (-0.58 + 0.08 * k, CYB - 0.03, -1.73 + math.sqrt(0.21 ** 2 - (-0.16 + 0.08 * k) ** 2)), 0.012, STEELM)
bm = bmesh.new(); N_ = 9; vv = []                      # water tongue: over the lip of the drain, down the wall, out over the floor
for k, (y, z, w) in enumerate(((CYB - 0.03, -1.89, 0.07), (CYB - 0.10, -1.90, 0.08), (CYB - 0.13, -1.97, 0.085), (CYB - 0.14, -2.06, 0.10), (CYB - 0.16, FL + 0.03, 0.13), (CYB - 0.22, FL + 0.010, 0.17), (CYB - 0.52, FL + 0.007, 0.15))):
    vv.append([bm.verts.new((-0.42 + w * q, y, z)) for q in (-1, -0.4, 0.3, 1)])
for a, b in zip(vv, vv[1:]):
    for q in range(3): bm.faces.new((a[q], a[q + 1], b[q + 1], b[q]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj("trick", bm, WAT, "world")
def puddle(name, x, y, rx, ry, mat, z, seed):
    bm = bmesh.new(); vs = []
    for k in range(40): a = k * math.pi / 20; r = 1 + 0.10 * math.sin(3 * a + seed) + 0.06 * math.sin(5 * a); vs.append(bm.verts.new((x + rx * r * math.cos(a), y + ry * r * math.sin(a), z)))
    bm.faces.new(vs); bm.normal_update(); return T.mesh_obj(name, bm, mat, "world", smooth=False)
puddle("pud", -0.40, 0.18, 0.44, 0.38, WAT, FL + 0.006, 1); puddle("pudh", -0.46, 0.22, 0.20, 0.15, soft("waterh", "#a9e0fa", shade=(0.7, 0.75, 0.9), lo=0, hi=1.3), FL + 0.009, 3)
# work lamp hanging on the left wall, toolbox on the right
LAMP = V((-0.86, 0.30, -0.98))
rod("lmh", (-1.0, 0.30, -0.80), (-0.86, 0.30, -0.80), 0.014, STEELM); rod("lms", (-0.86, 0.30, -0.80), (-0.86, 0.30, -0.90), 0.008, M["dark"])
T.cyl("lmc", 0.085, 0.05, (-0.86, 0.30, -0.90), PIPE2, seg=20, r2=0.05); T.ell("lmg", (0.062, 0.062, 0.085), LAMP, T.flat("lmgm", "#fff2b8", 1.6), c="noline"); T.cyl("lmb", 0.07, 0.03, (-0.86, 0.30, -1.07), PIPE2, seg=20)
for k in range(6): a = k * math.pi / 3; rod(f"lmw{k}", (-0.86 + 0.068 * math.cos(a), 0.30 + 0.068 * math.sin(a), -0.92), (-0.86 + 0.068 * math.cos(a), 0.30 + 0.068 * math.sin(a), -1.06), 0.005, M["dark"], c="noline")
T.box("tb", (0.34, 0.20, 0.17), (0.78, 0.72, FL + 0.085), REDM); T.box("tbl", (0.35, 0.21, 0.03), (0.78, 0.72, FL + 0.175), REDM); torus("tbh", 0.07, 0.012, (0.78, 0.72, FL + 0.20), (math.radians(90), 0, 0), M["dark"], seg=20)
T.point("lampl", (-0.72, 0.05, -1.05), col="#ffd79a", energy=38, radius=0.15); T.point("fillu", (-0.9, -3.0, 2.0), col="#fff4e4", energy=190, radius=0.5); T.point("filll", (0.25, -1.9, -1.1), col="#fff0dc", energy=52, radius=0.4)

# ------------------------------------------------ the street above
def shifted(fn, dy, dx=0.0):
    old = set(bpy.data.objects); fn(); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - old:
        if o.parent is None: o.location.y += dy; o.location.x += dx
def blds():
    x = -13.0
    for k, (w_, h) in enumerate(((5.2, 7.4), (5.0, 8.6), (4.4, 6.8), (5.4, 8.0), (5.0, 6.6), (5.4, 8.8))): building(x, x + w_, h, +1, k + 1); x += w_
shifted(blds, 5.2, -1.6)
sw = T.box("sidew", (30, 3.4, 0.14), (0, 5.2, 0.07), M["pave"]); T.uv_box(sw, 1.6); T.box("kerb", (30, 0.20, 0.17), (0, 3.42, 0.075), M["curb"])
T.box("gutr", (30, 0.35, 0.02), (0, 3.16, 0.006), CONC)
for k in range(8): T.box(f"dsh{k}", (0.9, 0.12, 0.006), (-6.2 + 1.75 * k, 1.75, 0.004), T.flat("dashy", "#ffd24a", 0.95))
for k, xx in enumerate((-3.1, 2.7, 6.2)): tree(f"tr{k}", xx, 4.1, 2.3, c=FAR, seed=k, r=0.9)
for k, xx in enumerate((-1.25, 4.6)): lamp(f"lp{k}", xx, 3.75, c=FAR)
hydrant("hyd", 1.35, 3.85); planter("pl0", -2.1, 6.2, c=FAR, flowers="#f6d24a"); planter("pl1", 0.4, 6.2, c=FAR, flowers="#e8584a"); bench("bn", 0.0, 5.6, c=FAR, yaw=math.pi)
car("car0", 3.4, 2.72, "#2f9aa8", c=FAR); car("car1", -4.6, 2.72, "#e0b040", c=FAR)
for o in bpy.data.objects:
    if o.name.startswith("car"): 
        if o.parent is None and o.type == "EMPTY": o.scale = (0.72,) * 3
for k, a in enumerate(((-14, 60, 26, 5), (8, 70, 34, 6), (22, 60, 24, 4), (-2, 80, 22, 5))): cloud(f"cl{k}", *a, 200 + k)
def cone(n, x, y):
    T.box(n + "b", (0.26, 0.26, 0.03), (x, y, 0.015), ORG); T.cyl(n + "c", 0.095, 0.36, (x, y, 0.21), ORG, seg=24, r2=0.022)
    for z, r in ((0.17, 0.083), (0.27, 0.063)): T.cyl(n + f"s{z}", r, 0.05, (x, y, z), WHT, seg=24, r2=r - 0.010)
cone("cn0", -0.98, 0.10); cone("cn1", 1.02, 0.0); cone("cn2", 1.30, 1.10)
# striped road-works barrier behind the hole
def barrier(n, x0, x1, y):
    for x in (x0 + 0.12, x1 - 0.12):
        T.box(f"{n}l{x}", (0.05, 0.05, 0.80), (x, y, 0.40), M["dark"]); T.box(f"{n}f{x}", (0.06, 0.42, 0.05), (x, y, 0.025), M["dark"])
    m = tm("barr", P.stripes("barr", ("#f0502e", "#fbf6ee"), 5)); 
    for z in (0.40, 0.66):
        b = T.box(f"{n}p{z}", (x1 - x0, 0.045, 0.15), (x0 / 2 + x1 / 2, y - 0.045, z), m); T.uv_box(b, 0.8)
    for x in (x0 + 0.12, x1 - 0.12): T.ell(f"{n}lt{x}", (0.05, 0.05, 0.06), (x, y - 0.03, 0.85), T.flat("blink", "#ffb52e", 1.3), seg=16, rings=10)
barrier("ba", -1.05, 0.75, 1.55)
bm = T.bm_sphere(1, 28, 12)                       # a heap of dug-out earth with a spade in it
for v in bm.verts: v.co = V((v.co.x * 0.42 * (1 + 0.1 * math.sin(v.co.y * 5)), v.co.y * 0.32, max(0, v.co.z) ** 0.8 * 0.26 * (1 + 0.15 * math.sin(v.co.x * 6))))
o = T.mesh_obj("heap", bm, CLAY, "world"); o.location = (-1.55, 1.15, 0)
rod("spd", (-1.73, 1.10, 0.15), (-1.36, 1.02, 0.95), 0.018, M["bench"]); T.box("spdh", (0.14, 0.03, 0.03), (-1.355, 1.018, 0.95), M["dark"])

# ------------------------------------------------ actors and props
hero = worker("wk", 1); hlp = helper("wk2", 5)
LR = lid("lidr", "round", S_, TH); LQ = lid("lidq", "square", S_, TH)
pf = puffs(12); pf2 = puffs(8)
YEL = soft("tapey", "#ffd23a", shade=(0.80, 0.60, 0.50), lo=0.0, hi=1.2); RDT = soft("taper", "#ff4a3a", shade=(0.70, 0.45, 0.55), lo=0.0, hi=1.2)
def strip(name, x0, x1, mat):
    r = _em(name); b = MB(); b.box((x1 - x0, 0.062, 0.010), ((x0 + x1) / 2, 0, 0)); o = b.obj(name + "_b", mat, "world"); o.parent = r
    t = MB(); n = int(round(x1 / 0.05))
    for k in range(int(round(x0 / 0.05)) + 1, n):
        L = 0.036 if k % 2 == 0 else 0.020; t.box((0.007, L, 0.004), (k * 0.05, 0.031 - L / 2, 0.006))
    if t.n: q = t.obj(name + "_t", T.flat("limb_ink", INK), "noline"); q.parent = r
    return r
DG = S_ * math.sqrt(2)
tp1, tp2, tp3 = strip("tpa", 0.0, S_, YEL), strip("tpb", S_, DG, YEL), strip("tpc", S_, DG, RDT)
case = _em("case"); q = T.cyl("casem", 0.085, 0.06, (0, 0, 0.05), REDM, seg=26, rot=(math.radians(90), 0, 0)); q.parent = case; q = T.cyl("casec", 0.04, 0.068, (0, 0, 0.05), WHT, seg=20, rot=(math.radians(90), 0, 0)); q.parent = case
hook = T.box("hook", (0.022, 0.09, 0.035), (0, 0, 0), STEELM)
# mallet: +Y runs from the hands to the head
mal = _em("mallet"); q = rod("malh", (0, -0.14, 0), (0, 0.62, 0), 0.017, soft("handle", "#a8683a", shade=(0.55, 0.45, 0.6))); q.parent = mal
q = T.cyl("malk", 0.085, 0.24, (0, 0.62, 0), soft("malr", "#3b3a4a", shade=(0.5, 0.5, 0.7), gloss=0.4), seg=24); q.parent = mal
q = T.cyl("malk2", 0.090, 0.05, (0, 0.62, 0.095), REDM, seg=24); q.parent = mal; q = T.cyl("malk3", 0.090, 0.05, (0, 0.62, -0.095), REDM, seg=24); q.parent = mal
# cracks under the fallen lid
bm = bmesh.new(); r_ = random.Random(3)
for k in range(13):
    a = k * 2 * math.pi / 13 + r_.uniform(-.15, .15); L = min(r_.uniform(0.60, 0.86), 0.44 / max(0.01, -math.sin(a)) if math.sin(a) < 0 else 9); pts = []
    for j in range(6): u = j / 5; aa = a + r_.uniform(-.10, .10) * (j > 0); pts.append((0.06 * 0 + L * u * math.cos(aa), L * u * math.sin(aa), 0.022 * (1 - u) + 0.002, aa))
    lr = [[bm.verts.new((x + s_ * w_ * math.sin(aa), y - s_ * w_ * math.cos(aa), 0)) for x, y, w_, aa in pts] for s_ in (-1, 1)]
    for j in range(5): bm.faces.new((lr[0][j], lr[0][j + 1], lr[1][j + 1], lr[1][j]))
crack = T.mesh_obj("crack", bm, T.flat("crackm", "#3a2a35"), "noline", smooth=False)
# one cap of the fall: droplets
drops = [drop(f"dr{k}", "#6cc6f0", 1.5) for k in range(14)]
rag = T.mesh_obj("rag", T.bm_sphere(1, 18, 10), soft("ragm", "#ffd9e4", shade=(0.75, 0.62, 0.78)), "noline")
for v in rag.data.vertices: v.co = V((v.co.x * 0.075, v.co.y * 0.030, v.co.z * 0.062 * (1 + 0.2 * math.sin(v.co.x * 9))))
_hull(rag, 0.007)
spk = [star(f"spk{k}", "#ffffff") for k in range(4)]
peb = T.mesh_obj("peb", T.bm_sphere(0.034, 14, 9), soft("pebm", "#c9a68a", shade=(0.6, 0.5, 0.62)), "noline"); _hull(peb, 0.008)
thumb = T.mesh_obj("thumb", T.bm_sphere(1, 14, 10), T.flat("limb_ink", INK), "noline")
for v in thumb.data.vertices: v.co = V((v.co.x * 0.017, v.co.y * 0.017, v.co.z * 0.045))
bonk = [star(f"bk{k}", "#ffe14a") for k in range(5)]
finish_uv()

# ------------------------------------------------ honest lid mechanics
def cloudpts(kind):
    n = 81; g = np.linspace(-S_ / 2, S_ / 2, n); X, Y = np.meshgrid(g, g); X, Y = X.ravel(), Y.ravel()
    if kind == "round":
        rr = np.linspace(0, S_ / 2, 45); aa = np.linspace(0, 2 * np.pi, 240, endpoint=False); R_, A_ = np.meshgrid(rr, aa); X, Y = (R_ * np.cos(A_)).ravel(), (R_ * np.sin(A_)).ravel(); edge = np.abs(np.hypot(X, Y) - S_ / 2) < 1e-6
    else: edge = np.maximum(abs(X), abs(Y)) > S_ / 2 - 1e-6
    lay = [np.stack([X, Y, np.full_like(X, z)], 1) for z in (-TH / 2, TH / 2 + 0.013)] + [np.stack([X[edge], Y[edge], np.full(edge.sum(), z)], 1) for z in np.linspace(-TH / 2, TH / 2, 6)[1:-1]]
    return np.concatenate(lay)
CP = {k: cloudpts(k) for k in ("round", "square")}
def rotm(yaw, tilt, spin=0.0, off=0.0): return Matrix.Rotation(yaw, 3, "Z") @ Matrix.Rotation(tilt, 3, "X") @ Matrix.Rotation(spin, 3, "Z")
def support(kind, R, x, y, over=-99.0):
    """lowest centre height at which the lid does not cut into the street, the recess or the ledge (None: nothing holds it)"""
    p = CP[kind] @ np.array(R.transposed()).reshape(3, 3).T.T if False else CP[kind] @ np.array(R).T
    X, Y = p[:, 0] + x, p[:, 1] + y; r = np.hypot(X, Y) if kind == "round" else np.maximum(abs(X), abs(Y))
    m = r > HO; 
    if not m.any(): return None
    h = np.where(r > RCW, 0.004, SEAT); return float((h[m] - p[m, 2]).max())
def onfloor(kind, R): return FL - float((CP[kind] @ np.array(R).T)[:, 2].min())

def kf(f, *ks):
    """eased keyframes: (frame, value)"""
    if f <= ks[0][0]: return ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if f <= b: t = ss((f - a) / (b - a)); return x.lerp(y, t) if isinstance(x, V) else x + (y - x) * t
    return ks[-1][1]
# --- the square lid, 316-499
YAWL = lambda f: D2(kf(f, (322, 0), (336, 45)))
TILT = lambda f: D2(kf(f, (338, 0), (361, 64), (371, 80), (374, 90)))
REL = 0
def build_square():
    """walks through the frames once: lid is carried / rests / slides / falls. returns {frame: (location, matrix)}"""
    out = {}; vz = None; z = None; G = None; rel = None; piv = None
    for i in range(316 * 4, 500 * 4 + 1):              # quarter-frame steps
        f = i / 4; yaw, th = YAWL(f), TILT(f); n = V((-math.sin(yaw), math.cos(yaw), 0))
        if rel is None or z > -1.5:
            # lower edge slides from the far side to the middle of the hole as the lid is tipped up
            d = kf(f, (338, 0.0), (344, 0.0), (361, 1.0)) ; edge = -(S_ / 2) * (1 - d) + d * kf(f, (361, -0.20), (371, -0.125), (375, 0.0)) ; c = edge + S_ / 2 * math.cos(th)
            loc = n * c; loc = loc + n * 0.0
            R = rotm(yaw, th)
            sup = support("square", R, loc.x, loc.y)
            carry = kf(f, (318, SEAT + TH / 2), (323, 0.075), (333, 0.075), (337, 0.004 + TH / 2)) if f < 337 else -99
            if rel is None:
                if sup is None: rel = f; z0 = z; G = 2 * (z0 - (FL + S_ / 2)) / (407 - f) ** 2; print("lid lets go at", f, "z", round(z, 3), flush=True)
                else:
                    if z is not None and f > 337 and z - sup > 0.02: rel = f; z0 = z; G = 2 * (z0 - (FL + S_ / 2)) / (407 - f) ** 2; print("lid slips at", f, round(z, 3), round(sup, 3), flush=True)
                    else: z = max(sup, carry)
            if rel is not None:
                z = z0 - 0.5 * G * (f - rel) ** 2
                if sup is not None: z = max(z, sup)
        elif f < 407: z = z0 - 0.5 * G * (f - rel) ** 2; loc = V((0, 0, 0)); R = rotm(D2(45), D2(90))
        else:                                             # stands for a moment, then keels over to the back left
            t = f - 407; w_ = 5 * math.sin(t * 1.6) * math.exp(-t * 0.35) if t < 6 else 0
            fall = min(1.0, max(0.0, (t - 4) / 11)) ** 2.4
            a = D2(90 - 90 * fall - (2.5 * math.sin(math.pi * min(1, max(0, (t - 15) / 5))) * -1 if t > 15 else 0)); R = rotm(D2(45), a); n = V((-math.sin(D2(45)), math.cos(D2(45)), 0))
            # pivot = lower back edge, fixed on the floor
            pv = R @ V((0, -S_ / 2, -TH / 2)); loc = n * (TH / 2) - V((pv.x, pv.y, 0)); z = onfloor("square", R)
        if i % 4 == 0: out[i // 4] = (V((loc.x, loc.y, z)), R.copy())
    return out
SQ = build_square()
def check_square():
    """no point of the lid may be inside street, recess, ring or shaft walls"""
    worst = 0
    for f, (l, R) in SQ.items():
        p = CP["square"] @ np.array(R).T + np.array(l); r = np.maximum(abs(p[:, 0]), abs(p[:, 1])); z = p[:, 2]
        inside = ((r > RCW + 0.002) & (z < 0.0) & (z > CEIL)) | ((r > HO + 0.002) & (z < SEAT - 0.002) & (z > CEIL)) | (z < FL - 0.002) | ((z < CEIL) & ((abs(p[:, 0]) > CX) | (p[:, 1] > CYB)))
        if inside.any(): worst += 1; print("LID INSIDE SOMETHING at", f, int(inside.sum()), p[inside][0].round(3), flush=True)
    print("lid check done, bad frames:", worst, flush=True)
check_square()
# --- the round lid, 1150-1281: stands on edge in its own ring, is spun like a coin, settles flat
SPIN0, SETT = 1213, 1250
def round_pose(f):
    if not END(f): return V((0, 0, SEAT + TH / 2)), rotm(0, 0)
    if f < SPIN0: yaw = D2(-24 + 5 * math.sin((f - 1150) * 0.05)); th = D2(90); sp = 0.0
    else:
        u = min(1.0, (f - SPIN0) / (SETT - SPIN0)); y0 = -24 + 5 * math.sin(63 * 0.05); th = D2(90 * (1 - u ** 1.7) if u < 1 else 0); yaw = D2(y0 + 760 * (1 - (1 - u) ** 1.35)); sp = -D2(760) * (1 - (1 - u) ** 1.35) * ss((u - 0.45) / 0.55)
    R = rotm(yaw, th, sp); z = support("round", R, 0, 0); return V((0, 0, z)), R
for f in range(1150, 1282): l, R = round_pose(f); assert support("round", R, 0, 0) is not None
print("round lid held by the ring on every frame", flush=True)
def put(o, l, R): o.location = l; o.rotation_euler = R.to_euler()
def lidpt(f, p, src=None):
    l, R = (src or SQ)[f] if not callable(src) else src(f); return l + R @ V(p)

# ------------------------------------------------ feet that stay planted while a body moves along any path
CUTS = (0, 157, 222, 316, 800, 9999)
class Stand:
    """path(f) -> (x, y, yaw in degrees, z). feet step one after the other every T frames"""
    def __init__(s, path, T_=6, wide=0.095, base=0.0, f0=0): s.path, s.T, s.w, s.base, s.f0 = path, T_, wide, base, f0
    def ideal(s, f, k):
        x, y, yaw = s.path(f)[:3]; a = D2(yaw); w = s.w(f) if callable(s.w) else s.w; return V((x + math.cos(a) * w * k, y + math.sin(a) * w * k, 0))
    def foot(s, f, k):
        o = 0 if k > 0 else s.T; c = math.floor((f - s.f0 - o) / (2 * s.T)); t = (f - s.f0 - o) - c * 2 * s.T
        lo = max(q for q in CUTS if q <= f); hi = min(q for q in CUTS if q > f) - 1
        P_ = lambda c: s.ideal(min(hi, max(lo, s.f0 + o + 2 * s.T * c + 2.0 * s.T)), k)
        b = P_(c)
        if t >= s.T: return b
        a = P_(c - 1); u = t / s.T; d = (b - a).length; p = a.lerp(b, ss(u)); p.z = math.sin(math.pi * u) * min(0.06, d * 0.6); return p
    def go(s, act, f, expr, lift=None, **k):
        x, y, yaw = s.path(f)[:3]; act.at(x, y, yaw, s.base + (lift(f) if lift else 0))
        lg = k.pop("legs", None)
        if lg is None:
            lg = []
            for g in (1, -1): p = s.foot(f, g); q = to_local(x, y, D2(yaw), p); lg.append((q.x, q.y, max(0, p.z)))
        act.pose(f, expr, legs=lg, **k)
L_ = lambda act, p: V(p)

def tape(f):
    """anchored corner, direction, position of the case, drawn length"""
    A = V((S_ / 2, -S_ / 2, 0.012)); L = kf(f, (225, 0.36), (258, DG)); a = D2(kf(f, (268, 135), (285, 90))); d = V((math.cos(a), math.sin(a), 0)); return A, a, A + d * (L + 0.07), L, d
GRIPX = 0.15
def hgrip(f):
    """where he must stand, and how low, for both hands to be on the lid's rising edge: (distance from the hole, bob, lean)"""
    f = int(min(373, max(316, round(f)))); l, R = SQ[f]; m = l + R @ V((0, S_ / 2, 0.02)); a = YAWL(f); n = V((-math.sin(a), math.cos(a), 0))
    bob = max(-0.46, min(0.0, m.z + 0.28 - 0.87)); ln = kf(f, (316, 0.50), (338, 0.50), (352, 0.22), (366, 0.26)); dz = 0.768 + 0.10 * math.cos(ln) + bob - m.z
    return max(0.60 if f < 324 else 0.37, m.dot(n) + 0.10 * math.sin(ln) + math.sqrt(max(0.0025, 0.375 ** 2 - 0.05 ** 2 - dz * dz))), bob, ln
# helper: always behind the lid, then round with it
def hpath(f):
    if END(f):
        a = kf(f, (1210, 0.0), (1218, 0.10)); return (0.0 + a, 0.38 + a * 2.8, 0)
    if f < 222: return (0.0, 0.80, 0)
    if f < 316: c = tape(f)[2]; return (c.x + 0.02, c.y + 0.25, kf(f, (222, 16), (268, 16), (285, -8)))
    yw = math.degrees(YAWL(f)); r = hgrip(f)[0] if f <= 373 else lerp(hgrip(373)[0], 0.60, ss((f - 373) / 11)); n = V((-math.sin(D2(yw)), math.cos(D2(yw)), 0)); return (n.x * r, n.y * r, yw)
hst = Stand(hpath, 3, (lambda f: kf(f, (1212, 0.26), (1220, 0.10)) if END(f) else 0.10 if f < 336 else kf(f, (336, 0.10), (350, 0.19), (372, 0.19), (384, 0.12))), f0=0)
def helper_at(f):
    a = hlp
    if END(f):
        l, R = round_pose(f); top = l.z + S_ / 2
        if f < SPIN0:                                       # admiring and polishing it
            e = "happy" if f < 1172 or f > 1196 else "grin"; w_ = math.sin(f * 0.42)
            T0 = l + V((0, 0, S_ / 2)); lp = R @ V((-0.20, 0.34, -TH / 2 - 0.026)) + l; pa_ = D2(77 + 13 * w_); pol = R @ V((0.43 * math.cos(pa_), 0.43 * math.sin(pa_), 0.01)) + l
            tw = ss((f - 1206) / 7); g1 = R @ V((0.395, 0.02, 0)) + l; g2 = R @ V((-0.395, 0.10, 0)) + l
            hst.go(a, f, e if f < 1206 else "smug", bob=-0.27, lean=0.38, head_nod=-0.10, head_tilt=0.10 * math.sin(f * 0.1), look=0, armR=lp, armL=pol)
            rag.location = a.ch.hand_world("L") + V((0, -0.02, 0)); rag.rotation_euler = (0.2, 0.4 * w_, 0.3); rag.scale = (1, 1, 1)
        else:
            t = f - SPIN0; e = "laugh" if f < 1240 else "grin" if f < 1262 else "happy"; b = kf(f, (1213, -0.27), (1217, -0.28), (1224, 0.0)); k = ss(t / 7)
            hst.go(a, f, e, bob=b + (0.02 * abs(math.sin(f * 0.35)) if 1226 < f < 1246 else 0), lean=lerp(0.38, 0.0, k), armR=(V((-0.20, 0.33, 0.35)).lerp(V((-0.30, 0.42, 0.62)), ss(t / 5))).lerp(V((-0.20, 0.52, 0.55)), ss((t - 8) / 8)), armL=V((0.17, 0.2, 0.3)).lerp(V((0.42, 0.45, 0.62)), ss(t / 5)).lerp(V((0.33, 0.62, 0.55)), ss((t - 8) / 8)), look=0)
            rag.location = a.ch.hand_world("L") + V((0, -0.02, 0)); rag.scale = (1, 1, 1); rag.rotation_euler = (0.2, 0, 0.3)
        return
    if f < 157: a.hide(); return
    if f < 222:                                             # swings the mallet: the lid turns square
        ph = kf(f, (157, 118.0), (165, 118), (178, 168), (181, 168)) if f < 181 else (168 + (-6 - 168) * min(1, ((f - 181) / 5)) ** 2 if f <= 186 else kf(f, (186, -6), (194, 34), (206, 26)))
        pv = V((0.0, 0.74, 0.86)); an = D2(ph - 40); sd = kf(f, (157, 1.0), (179, 1.0), (185, 0.0)) if f < 185 else 0.0; pv = pv + V((-0.20, -0.06, 0.02)) * sd; dr = V((-0.70 * sd, -math.cos(an), math.sin(an))).normalized()      # wound up over his right shoulder; radial direction in the plane through the lid
        g = pv + dr * 0.30; hold(mal, g, dr, g + V((1, 0, 0))); mal.scale = (1, 1, 1)
        e = "smile" if f < 176 else "angry" if f < 186 else "shock" if f < 203 else "happy"
        lean = kf(f, (165, 0.0), (178, -0.12), (181, -0.12), (186, 0.30), (196, 0.10))
        hst.go(a, f, e, lean=lean, armL=g + dr * 0.10 + V((0.012, 0, 0)), armR=g - dr * 0.09 + V((-0.012, 0, 0)), head_nod=0.12 if f > 186 else 0.0)
    elif f < 316:                                           # tape measure, kneeling behind the lid
        cs = tape(f)[2]; sq = -0.42
        e = "smile" if f < 262 else "happy" if f < 284 else "grin"
        hst.go(a, f, e, bob=sq, lean=0.42, head_nod=-0.72, armL=cs + V((0.050, 0.035, 0.11)), armR=cs + V((-0.050, 0.035, 0.11)), look=0)
    else:
        l, R = SQ[f]; gl, gr = l + R @ V((GRIPX, S_ / 2 + 0.012, 0.02)), l + R @ V((-GRIPX, S_ / 2 + 0.012, 0.02))     # both hands on the rising edge (L = his left)
        _, low, lean = hgrip(f); k_ = ss((f - 373) / 5); low *= 1 - k_; lean = lerp(lean, 0.10, k_)
        e = "smile" if f < 321 else "pained" if f < 337 else "angry" if f < 360 else "smile" if f < 373 else "shock"
        if f < 374: aL, aR = gl, gr
        else:
            k = ss((f - 374) / 8); x, y, yw = hpath(f)[:3]; n = V((-math.sin(D2(yw)), math.cos(D2(yw)), 0)); p = V((math.cos(D2(yw)), math.sin(D2(yw)), 0)); c = V((x, y, 0))
            h0 = V((0, 0, 0.80)); up = 1.02
            aL, aR = (n * 0.02 + p * GRIPX + h0).lerp(c + p * 0.27 - n * 0.10 + V((0, 0, up)), k), (n * 0.02 - p * GRIPX + h0).lerp(c - p * 0.27 - n * 0.10 + V((0, 0, up)), k)
        dz = kf(f, (384, 0.0), (404, -0.16)); hst.go(a, f, e, bob=low + dz, lean=lean + (0.18 * ss((f - 388) / 14)), head_nod=0.0 if f < 372 else 0.22 * ss((f - 374) / 8), armL=aL, armR=aR, look=0, nb=True)

# hero
def heropath(f):
    if 222 <= f < 316: return (0.16, -0.27, 14)
    if END(f): return (kf(f, (1222, 0.0), (1230, 0.10), (1246, 0.10), (1254, 0.04)), 0.02, 18)
    if f < 380: return (0.14, 0.02, 62)
    if f < 440: k = min(1, max(0, (f - 382) / 10)); return (lerp(0.14, 0.66, k), lerp(0.02, -0.14, k), kf(f, (376, 62), (381, 20), (392, -30)))
    return (kf(f, (440, 0.66), (456, 0.40), (486, 0.40), (493, 0.52)), kf(f, (440, -0.14), (456, 0.25)), kf(f, (440, -30), (454, -62)))
herost = Stand(heropath, 5, 0.09, base=FL)
def hero_at(f):
    a = hero
    if 157 <= f < 222: a.hide(); return                     # the picture ends above his hat here
    if END(f):
        duck = kf(f, (1216, 0), (1224, 1), (1246, 1), (1253, 0)); up = kf(f, (1254, 0), (1259, 1)); hit = max(0, 1 - abs(f - 1272.5) / 3.5) if f >= 1270 else 0
        e = "neutral" if f < 1168 else "smile" if f < 1214 else "shock" if f < 1249 else "happy" if f < 1258 else "grin" if f < 1271 else "pained" if f < 1277 else "smile"
        x, y, yw = heropath(f)[:3]; c = V((x, y, FL)); sh = 0.012 * math.sin(f * 2.2) * duck
        hp = lambda s_: V((s_ * 0.19, 0.0, 0.52))
        hd = lambda s_: V((s_ * 0.25 + sh, -0.06, 1.12))
        aL, aR = hp(1).lerp(hd(1), duck), hp(-1).lerp(hd(-1), duck)
        aL = aL.lerp(V((0.37, -0.08, 1.10)), up)
        herost.go(a, f, e, lift=lambda q: -1.05 * (1 - ss((q - 1199) / 13)), bob=-0.24 * duck - 0.05 * hit, armL=tuple(aL), armR=tuple(aR), head_nod=-0.24 * ss((f - 1160) / 8) * (1 - ss((f - 1218) / 5)) - 0.22 * ss((f - 1246) / 6) * (1 - ss((f - 1256) / 6)) + 0.10 * duck + 0.14 * hit, head_yaw=-0.25, look=0, nb=e != "neutral", head_tilt=0.06 * up)
        h = a.ch.hand_world("L"); thumb.location = h + V((0, -0.004, 0.044)); thumb.scale = (up,) * 3; return
    if 222 <= f < 316:
        q = 0.02 * math.sin(f * 0.11); herost.go(a, f, "confused", bob=-0.27 + q, head_nod=-0.62, head_yaw=0.12 * math.sin(f * 0.05), head_tilt=0.10, armL=(0.21, -0.12, 0.42 + q), armR=(-0.27, -0.10, 1.02 + q), look=0, nb=True); return
    if f < 380:                                             # tightening the valve, a glance up at the lid
        turn = lambda q: 1.1 * math.sin(q * 0.13); an = turn(f) * (1 if f < 372 else 1); up = ss((f - 104) / 10) * (1 - ss((f - 150) / 8)) + ss((f - 374) / 4)
        gp = lambda s_: V((VX - 0.02, VY + 0.105 * math.cos(math.pi / 2 * (1 - s_) + an), VZ + 0.105 * math.sin(math.pi / 2 * (1 - s_) + an)))
        wheel.rotation_euler = (an, 0, 0)
        ex = "smile" if f < 100 else "worried" if f < 152 else "smile" if f < 374 else "shock"
        wp = ss((f - 118) / 7) * (1 - ss((f - 146) / 6)); pt = V((-0.02, -0.22, FL + 1.22 + 0.02 * math.sin(f * 0.5)))
        herost.go(a, f, ex, armL=gp(1), armR=(gp(-1)).lerp(pt, wp), head_nod=-0.30 * up, head_yaw=-0.62 + 0.10 * math.sin(f * 0.05), look=0 if up > 0.5 else 1, lean=0.04 * math.sin(f * 0.13))
        return
    wheel.rotation_euler = (1.1 * math.sin(380 * 0.13), 0, 0)
    if f < 440:                                             # dives out of the way
        k = min(1, max(0, (f - 382) / 10)); air = 4 * k * (1 - k); crouch = kf(f, (379, 0), (382, 1), (385, 0.2), (391, 0.5), (396, 1.0), (430, 1.0), (440, 0.35))
        cov = ss((f - 388) / 6) * (1 - ss((f - 428) / 8)); sh = 0.012 * math.sin(f * 2.4) * ss((f - 407) / 2) * (1 - ss((f - 432) / 8))
        rx, ry, yw = heropath(f)[:3]; e = "shock" if f < 432 else "worried"
        lg = ((0.12, 0.02 - 0.16 * air, 0.0), (-0.12, 0.02 + 0.20 * air, 0.0)) if f < 396 else ((0.12, 0.02, 0), (-0.12, 0.02, 0))
        aL = V((0.34, -0.10, 0.95)).lerp(V((0.26 + sh, -0.07, 0.98 - 0.12)), cov); aR = V((-0.34, -0.10, 0.95)).lerp(V((-0.26 + sh, -0.07, 0.98 - 0.12)), cov)
        jm = 0.09 * (max(0, 1 - abs(f - 410) / 3))
        a.at(rx, ry, yw, FL + 0.16 * air + jm); a.pose(f, e, legs=lg, bob=-0.26 * crouch, armL=tuple(aL), armR=tuple(aR), lean=0.10 * crouch, head_yaw=(-0.35 if f > 396 else 0) + sh * 2, head_nod=-0.18 * (1 - ss((f - 384) / 6)), look=-1 if f > 398 else 0, nb=True)
        return
    # tries to lift one corner of it: no chance
    g = SQ[499][0] + V((0.566, 0, 0.02)); st = ss((f - 452) / 6); str_ = ss((f - 460) / 4) * (1 - ss((f - 489) / 5)); j = 0.010 * math.sin(f * 1.9) * str_
    e = "worried" if f < 448 else "skeptical" if f < 458 else "pained" if f < 491 else "shock"
    rl = ss((f - 490) / 5); bob = kf(f, (440, -0.09), (452, -0.10), (459, -0.47), (464, -0.46), (489, -0.43), (495, -0.10))
    gL, gR = g + V((-0.07, -0.07, 0.02)), g + V((-0.07, 0.07, 0.02))
    x, y, yw = heropath(f)[:3]; r0 = lambda s_: V(a.loc((0, 0, 0)))
    a.at(x, y, yw, FL); al = V(a.loc(gL)).lerp(V((0.22, -0.05, 0.55)), rl); ar = V(a.loc(gR)).lerp(V((-0.22, -0.05, 0.55)), rl)
    lo = V((0.19, -0.02, 0.50)); ro = V((-0.19, -0.02, 0.50))
    herost.go(a, f, e, bob=bob, lean=kf(f, (450, 0.0), (459, 0.50), (463, 0.44), (489, 0.36), (496, 0.0)) + j, armL=tuple(lo.lerp(al, st)), armR=tuple(ro.lerp(ar, st)), head_yaw=0.55 + j * 3, head_nod=-0.10 * st, look=1 if f < 458 else 0, nb=True)

# ------------------------------------------------ everything together
def dust(ps, *a, **k):
    pose_puffs(ps, *a, **k)
    for o in ps: r_ = o.scale.x; o.location.z = max(o.location.z, FL + r_ * 0.6); o.location.y = max(o.location.y, YC + r_ * 0.6 + 0.03)
KICKS += [(186, 0.45), (407, 1.5), (422, 0.9), (1250, 0.35)]
HIDE = (0, 0, 0)
def show(o, on):
    for q in (o, *o.children_recursive): q.hide_render = not on
def anim(f):
    sqr = 186 <= f < 1000
    for o in (rag, peb, thumb, *spk): show(o, END(f))
    for o in (tp1, tp2, tp3, case, mal, crack, hook, *drops): show(o, False)
    for k_, v in VAR.items():
        for o in v: o.hide_render = (k_ == "square") != sqr
    show(LR, not sqr); show(LQ, sqr)
    # studs seen at a grazing angle would fill up with black ink: there they are drawn without it
    inked = 157 <= f < 316 or 342 <= f < 1222
    for n_ in ("lidr_studs", "lidq_studs"):
        q = bpy.data.objects[n_]; a, b = T.coll("world"), T.coll("noline")
        if (a in q.users_collection) != inked: (a if inked else b).objects.link(q); (b if inked else a).objects.unlink(q)
    hero_at(f)
    if not END(f):
        for o in (tp1, tp2, tp3, case): show(o, False)
        hook.hide_render = True; show(mal, 157 <= f < 222); show(crack, f >= 407)
        crack.location = (-0.02, 0.02, FL + 0.012); k = eo((f - 406) / 4) if f < 422 else 1; crack.scale = (k, k, 1)
        if sqr:
            if f < 316: l, R = V((0, 0, SEAT + TH / 2)), rotm(0, 0)
            else: l, R = SQ[f]
            if f < 200: l = l + V((0, 0, 0.16 * max(0, math.sin(math.pi * min(1, (f - 186) / 9))) if f > 186 else 0)); 
            put(LQ, l, R); j = eo((f - 186) / 5, 2); LQ.scale = (1, 1, 1)
        else: put(LR, V((0, 0, SEAT + TH / 2)), rotm(0, 0))
        if 222 <= f < 316:                                  # one tape: corner to corner, then swung along the side
            A, a, cp, L, d = tape(f)
            for o in (tp1, tp2, tp3): o.location = A; o.rotation_euler = (0, 0, a)
            red = f >= 286; show(tp1, True); tp1.scale = (min(1, L / S_), 1, 1); show(tp2, L > S_ + 0.01 and not red); show(tp3, red)
            if S_ + 0.01 < L < DG - 1e-4: tp2.location = A - d * (DG - L); tp1.scale = (1, 1, 1)      # the tape comes out of the case
            if red: p_ = 1 + 0.5 * max(0, 1 - (f - 286) / 6); tp3.scale = (1, p_, 1)
            hook.hide_render = False; hook.location = A - d * 0.012 + V((0, 0, 0.004)); hook.rotation_euler = (0, 0, a)
            show(case, True); case.location = cp; case.rotation_euler = (0, 0, a)
    else:
        l, R = round_pose(f); put(LR, l, R)
    helper_at(f)
    # effects
    for o in bonk: o.scale = HIDE
    pose_puffs(pf2, V((0, 0, -5)), 0.1, 0); pose_puffs(pf, V((0, 0, -5)), 0.1, 0)
    if 186 <= f < 206: pose_puffs(pf, V((0, 0, 0.08)), 0.62, (f - 185) / 20, up=0.10)
    if 407 <= f < 440: dust(pf, V((0, 0.20, FL + 0.10)), 0.85, (f - 406) / 26, up=0.12)
    if 422 <= f < 444: dust(pf2, V((-0.35, 0.20, FL + 0.10)), 0.55, (f - 421) / 22, up=0.10)
    if 112 <= f < 140: pose_puffs(pf2[:3], V((0.05, 0, -0.45)), 0.10, (f - 112) / 28, up=-0.30)
    if 186 <= f < 198:
        for k, o in enumerate(bonk): u = (f - 186) / 12; a = 0.5 + k * 0.53; o.location = V((math.cos(a) * (0.35 + 0.5 * eo(u)), -0.25, 0.15 + math.sin(a) * (0.25 + 0.5 * eo(u)))); s_ = 0.09 * (1 - u) + 0.01; o.scale = (s_,) * 3; o.rotation_euler = (0, u * 2 + k, 0)
    for k, o in enumerate(drops if not END(f) else ()):
        show(o, True)
        u = (f - 407) / 17; a = k * 2 * math.pi / len(drops) + 0.3; r = 0.28 + (0.42 + 0.13 * (k % 3)) * u; h = 0.75 + 0.22 * (k % 4)
        if 0 < u < 1: o.location = V((-0.12 + r * math.cos(a) * 0.8, 0.12 + r * math.sin(a) * 0.6, FL + 0.05 + h * 4 * u * (1 - u) * 0.6)); o.scale = (1.1 * (1 - 0.6 * u),) * 3; o.rotation_euler = (0, 0, 0)
        else: o.scale = HIDE
    if END(f):
        for k, o in enumerate(spk):
            u = ((f - 1176 - k * 7) % 28) / 14; pts = ((-0.2, 0.30), (0.26, 0.24), (0.02, 0.36), (0.33, 0.05)); on = 1176 + k * 7 <= f < SPIN0 and u < 1
            l, R = round_pose(f); o.location = l + R @ V((*pts[k], TH / 2 + 0.05)); s_ = 0.085 * math.sin(math.pi * u) if on else 0; o.scale = (s_,) * 3; o.rotation_euler = (0, u * 0.8, 0)
        # a pebble shaken loose from the brick lip
        x, y = 0.05, 0.0; top = FL + 1.44; z0 = CEIL - 0.03 - 0.04; P0 = V((x, y, z0)); fh = 1271
        if f < 1252: peb.scale = HIDE
        elif f <= fh: peb.scale = (1, 1, 1); peb.location = P0 + V((0, 0, (top + 0.03 - z0) * ((f - 1252) / (fh - 1252)) ** 2)); peb.rotation_euler = (f * 0.2, f * 0.3, 0)
        else: t = f - fh; peb.location = V((x + 0.052 * t, y - 0.030 * t, top + 0.03 + 0.045 * t - 0.021 * t * t)); peb.rotation_euler = (f * 0.3, f * 0.4, 0); peb.location.z = max(peb.location.z, FL + 0.03)
        if fh <= f < fh + 8:
            for k, o in enumerate(bonk): u = (f - fh) / 8; a = 0.4 + k * 0.58; o.location = V((x + math.cos(a) * (0.16 + 0.24 * u), y - 0.12, top + math.sin(a) * (0.06 + 0.2 * u))); s_ = 0.06 * (1 - u); o.scale = (s_,) * 3
    HD = lambda: head(hero); LP = lambda: V((0, 0, 0.05)); MID = V((0, -0.1, -0.9))
    if END(f):
        cams(f, [(1150, 0, 1216, (0.95, -3.75, 1.65), (0.03, 0.10, 0.38), 40, (-0.20, -3.25, 1.35), (0.03, 0.10, 0.36), 40, 1.0, 5.0, LP, 0.15),
                 (1212, 26, 1281, (-1.50, -6.35, 2.00), (0.0, 0.10, -0.62), 47.5, (0.65, -5.00, 0.72), (0.0, 0.10, -0.66), 47, -1.0, 7.0, MID, 0.1)])
    else:
        cams(f, [(56, 0, 90, (0.25, -3.5, 1.75), (0.0, 0.1, -0.05), 40, (0.2, -3.7, 1.4), (0.0, 0.1, -0.35), 41, 0.0, 5.0, LP),
                 (64, 46, 157, (1.70, -5.45, 1.60), (0.0, 0.1, -1.00), 45, (-0.80, -3.75, 0.62), (0.05, 0.1, -1.00), 43.5, 1.0, 6.0, HD, 0.1),
                 (157, 0, 222, (-1.35, -4.05, 1.90), (-0.24, 0.25, 0.66), 42, (0.35, -3.55, 1.62), (0.0, 0.25, 0.58), 42, -1.0, 5.0, LP, 0.15),
                 (222, 0, 316, (0.75, -3.25, 2.70), (0.0, 0.22, -0.02), 46, (-0.70, -2.85, 2.72), (0.02, 0.26, 0.0), 46, 1.0, 6.0, LP, 0.15),
                 (316, 0, 364, (1.70, -6.15, 1.60), (0.0, 0.10, -0.68), 47.5, (0.55, -5.15, 1.95), (0.0, 0.10, -0.52), 46, -1.0, 7.0, MID, 0.0),
                 (362, 16, 411, (0.55, -5.15, 1.95), (0.0, 0.10, -0.52), 46, (-0.85, -5.30, 0.38), (0.0, 0.10, -0.74), 47, -1.0, 7.0, MID, 0.25),
                 (426, 30, 499, (0.85, -4.15, 0.0), (0.04, 0.12, -1.66), 46, (-0.35, -3.40, -0.35), (0.10, 0.12, -1.66), 46, 1.0, 6.0, HD, 0.15)])
def settle_textures():
    """other processes starting at the same moment repaint the same texture files: read each one whole, then keep it in memory"""
    from PIL import Image
    for im in list(bpy.data.images):
        fn = bpy.path.abspath(im.filepath)
        if im.source != "FILE" or not fn: continue
        for k in range(40):
            try:
                with Image.open(fn) as q: q.load()
                im.reload()
                if im.size[0] > 0: im.pack(); break
            except Exception: pass
            time.sleep(0.5)
        else: raise RuntimeError("texture not readable: " + fn)
settle_textures()
PO.P["vig"] = 0.05
print("OBJ", len(bpy.data.objects), "POLY", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
run(anim, soft=())
