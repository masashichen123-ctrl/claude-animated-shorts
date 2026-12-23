# Frames 804-1157: Nashua, New Hampshire. Triangle cover, cut-open road with the sewer, big worker stuck, round cover goes in.
# Street runs along X, river behind it (y 4-16), brick mill with clock tower on the far bank. Sewer flows toward +X like the arrow.
import os; os.environ["BLIGHT"] = "day"
from common import *
import kit; from cast3d import _em, _p, _hull
SC = {}                                              # named groups that are switched on and off per shot
def grp(name, *obs): SC.setdefault(name, []).extend(o for o in obs if o is not None); return obs[0] if obs else None
def show(name, on):
    for o in SC[name]: o.hide_render = not on; o.hide_viewport = not on
def beam3(mb, a, b, w, d):
    a, b = V(a), V(b); q = (b - a).to_track_quat("Z", "X"); L = (b - a).length; r_ = bmesh.ops.create_cube(mb.bm, size=1.0)
    for v in r_["verts"]: v.co = (a + b) / 2 + q @ V((v.co.x * w, v.co.y * d, v.co.z * L))
    mb.n += 1
def grid(name, x0, x1, y0, y1, z, mat, c, step=1.0, uv=2.0, skip=None):
    """flat ground in small cells, so that no face runs past the camera"""
    nx, ny = max(1, round((x1 - x0) / step)), max(1, round((y1 - y0) / step)); bm = bmesh.new()
    vv = [[bm.verts.new((x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny, z)) for j in range(ny + 1)] for i in range(nx + 1)]
    for i in range(nx):
        for j in range(ny): bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
    bm.normal_update(); o = T.mesh_obj(name, bm, mat, c, smooth=False); T.uv_box(o, uv); return o

# ------------------------------------------------ ground: road with a square gap round the cover
CUT = -0.52                                          # where the road is sliced open (y)
PX0, PX1, PY1 = -0.8, 0.8, 0.8
TS, RS = 0.80, 0.90                                  # triangle side, round diameter
ROADM = M["road"]
grid("rd_b", -30, 46, PY1, 1.4, 0, ROADM, "noline", 0.6, 3.0)
grid("rd_l", -30, PX0, CUT, PY1, 0, ROADM, "noline", 0.66, 3.0); grid("rd_r", PX1, 46, CUT, PY1, 0, ROADM, "noline", 0.66, 3.0)
grp("front", grid("rd_f", -30, 46, -8.0, CUT, 0, ROADM, "noline", 0.75, 3.0))
def poly_r(n, R, a0, a):
    """distance from the centre to the edge of a regular polygon in direction a"""
    h = R * math.cos(math.pi / n); d = (a - a0 - math.pi / n) % (2 * math.pi / n); d = min(d, 2 * math.pi / n - d); return h / math.cos(d)
def patch(name, n, R):
    """piece of road with a hole (regular n-gon) and its wall"""
    A = sorted({round(2 * math.pi * i / 96, 6) for i in range(96)} | {round(math.atan2(y, x) % (2 * math.pi), 6) for x in (PX0, PX1) for y in (CUT, PY1)})
    def rect(a):
        c, s = math.cos(a), math.sin(a); t = []
        if abs(c) > 1e-9: t.append((PX1 if c > 0 else PX0) / c)
        if abs(s) > 1e-9: t.append((PY1 if s > 0 else CUT) / s)
        return min(t)
    bm = bmesh.new(); rows = []
    for a in A:
        r, q = poly_r(n, R, 0, a), rect(a); c, s = math.cos(a), math.sin(a)
        rows.append([bm.verts.new((c * q, s * q, 0)), bm.verts.new((c * r, s * r, 0)), bm.verts.new((c * r, s * r, -0.10))])
    for i in range(len(rows)):
        a, b = rows[i], rows[(i + 1) % len(rows)]
        bm.faces.new((a[0], b[0], b[1], a[1])); bm.faces.new((a[1], b[1], b[2], a[2]))
    bm.normal_update(); o = T.mesh_obj(name, bm, ROADM, "noline", smooth=False); T.uv_box(o, 3.0); return o
def ring(name, n, r0, r1, z0, z1, mat, c="world"):
    N = 48 if n > 8 else n; bm = bmesh.new(); rows = []
    for i in range(N):
        a = 2 * math.pi * i / N; cs = V((math.cos(a), math.sin(a), 0)); rows.append([bm.verts.new(cs * r + V((0, 0, z))) for r, z in ((r0, z0), (r0, z1), (r1, z1), (r1, z0))])
    for i in range(N):
        a, b = rows[i], rows[(i + 1) % N]
        for k in range(4): bm.faces.new((a[k], b[k], b[(k + 1) % 4], a[(k + 1) % 4]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c, smooth=False)
TR = TS / math.sqrt(3); RR = RS / 2; TH = 0.075
BLACK = T.flat("holeblack", "#1b1524")
grp("tri", patch("pat_t", 3, TR + 0.02), ring("frm_t", 3, TR + 0.02, TR + 0.10, -0.09, 0.008, IRON, "noline"))
grp("rnd", patch("pat_r", 48, RR + 0.015), ring("frm_r", 48, RR + 0.015, RR + 0.07, -0.09, 0.008, IRON), ring("lip_r", 48, RR - 0.05, RR + 0.015, -0.11, -0.085, IRON2))
grp("dark", T.cyl("shaft_r", RR + 0.01, 0.02, (0, 0, -0.75), BLACK, c="noline"), ring("shaft_w", 48, RR + 0.012, RR + 0.02, -0.75, -0.10, M["brick2"], "noline"))
for i in range(-3, 12):
    d = T.box(f"dash{i}", (1.5, 0.13, 0.004), (i * 3.2 - 1.2, -2.35, 0.002), T.flat("dashm", "#f1e9cf", 0.9), c="noline"); grp("front", d)
T.box("curb", (76, 0.24, 0.12), (8, 1.52, -0.052), M["curb"])
grid("walk", -30, 46, 1.64, 4.05, 0.004, M["pave"], "noline", 0.8, 1.6)

# ------------------------------------------------ river, banks
WZ = -0.62
RIV = T.toon("river", "#3f93cf", shadow=(0.62, 0.66, 0.86), ao=False)
grid("riverm", -60, 70, 4.0, 16.4, WZ, RIV, FAR, 6.0)
T.box("bank0", (76, 0.30, 0.9), (8, 4.05, -0.45), M["curb"])
STONE = T.toon("granite", "#ffffff", tex=P.tiles("granite", "#a7a3ab", "#5d5866", 5, bond=0.5, seed=71))
b = T.box("bank1", (130, 1.0, 1.5), (5, 16.4, -0.50), STONE, c=FAR); T.uv_box(b, 2.6)
b = T.box("bank2", (60, 3.4, 0.2), (-31.2, 17.9, 0.16), M["pave"], c=FAR); T.uv_box(b, 1.6)
FL = []                                              # moving glints: (object, x0, y, speed, size)
_rr = random.Random(4)
for i in range(46):
    y = 4.9 + 11.0 * (i + 0.5) / 46; o = T.ell(f"gl{i}", (1, 0.055 + 0.03 * (i % 3), 0.012), (0, y, WZ + 0.012), T.flat("glint" + str(i % 3), ("#d8f0ff", "#8ecbf0", "#2f78b4")[i % 3]), c="noline", seg=14, rings=6)
    FL.append((o, _rr.uniform(0, 26), y, _rr.uniform(0.045, 0.075), _rr.uniform(0.45, 1.1)))
rl = MB()
for i in range(26): x = -21 + i * 1.0; rl.box((0.05, 0.05, 0.86), (x, 3.86, 0.43)) if x < 4.4 else None
for z in (0.30, 0.86): rl.box((25.2, 0.045, 0.045), (-8.4, 3.86, z))
rl.obj("rail", M["dark"], W)

# ------------------------------------------------ the mill on the far bank
MY = 16.0; MX0, MX1, MH = -0.9, 22.0, 8.6; TX = 2.6
MB_ = T.toon("millb", "#ffffff", tex=P.brick("millb", "#a94a38", "#5a2e2a", seed=81, size=512)); SL = tc("#4b5268")
def mill():
    facade(MX0, MX1, MH, MB_, y=MY, c=W, depth=7.0, scale_uv=3.4)
    fr, gl, tr = MB(), MB(), MB(); n = round((MX1 - MX0) / 1.62)
    for i in range(n):
        x = MX0 + (i + 0.5) * (MX1 - MX0) / n
        if abs(x - TX) < 1.9: continue
        for z in (1.55, 3.55, 5.55, 7.45):
            h = 1.25 if z < 7 else 1.0; gl.box((0.84, 0.03, h), (x, MY - 0.015, z)); fr.box((1.04, 0.14, 0.13), (x, MY - 0.07, z + h / 2 + 0.06)); fr.box((1.08, 0.20, 0.10), (x, MY - 0.10, z - h / 2 - 0.05))
    for z in (2.55, 4.55, 6.55): tr.box((MX1 - MX0, 0.10, 0.10), ((MX0 + MX1) / 2, MY - 0.05, z))
    tr.box((MX1 - MX0 + 0.4, 0.40, 0.30), ((MX0 + MX1) / 2, MY - 0.18, MH))
    fr.obj("mil_f", M["trim"], FAR); gl.obj("mil_g", glass_mat("blue", (2, 3), 1), FAR, "plane"); tr.obj("mil_t", M["trim"], FAR)
    rf = MB(); rf.bm.free(); rf.bm = bmesh.new(); f_ = [rf.bm.verts.new(p) for p in ((MX0 - 0.2, MY - 0.4, MH + 0.12), (MX1 + 0.2, MY - 0.4, MH + 0.12), (MX1 + 0.2, MY + 3.4, MH + 1.7), (MX0 - 0.2, MY + 3.4, MH + 1.7))]
    rf.bm.faces.new(f_); rf.n = 1; rf.obj("mil_r", SL, FAR)
    # clock tower
    w, ty, th = 3.0, MY - 0.7, 13.2; t = T.box("tow", (w, 3.0, th), (TX, ty + 1.5, th / 2), MB_, c=W); T.uv_box(t, 3.4); tt = MB(); f2, g2 = MB(), MB()
    for s_ in (-1, 1): tt.box((0.34, 0.16, th), (TX + s_ * (w / 2 - 0.14), ty - 0.06, th / 2))
    for z, d in ((MH + 0.2, 0.3), (th, 0.5), (th + 0.26, 0.8)): tt.box((w + d, 3.0 + d, 0.26), (TX, ty + 1.5, z))
    for z in (2.2, 4.4, 6.6):
        for x in (-0.62, 0.62): window3d(f2, g2, TX + x, ty, z, 0.66, 1.3, 1, hood=True)
    f2.box((1.5, 0.16, 0.14), (TX, ty - 0.06, 1.25))
    tt.obj("tow_t", M["trim"], W); f2.obj("tow_f", M["trim"], FAR); g2.obj("tow_g", glass_mat("warm", (2, 2), 2), FAR, "plane")
    cz = 11.0; R90 = (math.radians(90), 0, 0)
    T.cyl("clk_r", 1.18, 0.16, (TX, ty - 0.06, cz), M["trim"], seg=40, rot=R90); T.cyl("clk", 1.0, 0.06, (TX, ty - 0.15, cz), T.flat("clockm", "#fffbee"), seg=40, c=W, rot=R90)
    ck = MB()
    for k in range(12): a = k * math.pi / 6; ck.beam((TX + 0.78 * math.sin(a), cz + 0.78 * math.cos(a)), (TX + 0.92 * math.sin(a), cz + 0.92 * math.cos(a)), 0.08, 0.03, ty - 0.20)
    ck.beam((TX, cz), (TX + 0.40 * math.sin(5.25), cz + 0.40 * math.cos(5.25)), 0.11, 0.03, ty - 0.21); ck.beam((TX, cz), (TX + 0.70 * math.sin(1.05), cz + 0.70 * math.cos(1.05)), 0.08, 0.03, ty - 0.22)
    ck.obj("clk_h", BLACK, "noline")
    # open belfry with a bell and a green copper roof
    bf = MB()
    for sx in (-1, 1):
        for sy in (-1, 1): bf.box((0.3, 0.3, 1.7), (TX + sx * 1.0, ty + 1.5 + sy * 1.0, th + 1.2))
    bf.box((2.7, 2.7, 0.22), (TX, ty + 1.5, th + 2.1)); bf.obj("belf", M["trim"], W)
    T.cyl("bell", 0.52, 0.8, (TX, ty + 1.5, th + 1.35), tc("#e0a83a"), r2=0.22, seg=20)
    COP = tc("#4fa08c"); T.cyl("cop", 1.75, 2.6, (TX, ty + 1.5, th + 3.5), COP, seg=8, r2=0.04, rot=(0, 0, math.pi / 8)); rod("vane", (TX, ty + 1.5, th + 4.6), (TX, ty + 1.5, th + 5.7), 0.05, M["dark"])
    # chimney
    c_ = T.cyl("stack", 0.95, 17.0, (9.4, MY + 3.5, 8.5), M["brick"], seg=20, r2=0.62); T.cyl("stack2", 0.86, 0.5, (9.4, MY + 3.5, 16.7), M["brick2"], seg=20); T.cyl("stack3", 0.80, 0.25, (9.4, MY + 3.5, 14.6), M["trim"], seg=20)
    # tail-race arches in the foundation, white water coming out
    for i, x in enumerate((-0.2, 5.6, 8.6)):
        T.cyl(f"arch{i}", 0.58, 0.05, (x, 15.88, -0.46), BLACK, c=FAR, seg=28, rot=R90); T.ell(f"spill{i}", (0.62, 0.8, 0.10), (x, 15.4, WZ), T.flat("foam", "#eef9ff"), c="noline")
mill()
SMK = [blob(f"smk{i}", (1, 1, 0.85), (0, 0, -40), CLOUD, FAR, 300 + i, seg=16, rings=10) for i in range(6)]

# ------------------------------------------------ iron bridge
def bridge(xc, w=2.6):
    G = tc("#2f7f78"); mb = MB(); y0, y1, n, H = 3.9, 16.2, 7, 2.5; dy = (y1 - y0) / n
    for s_ in (-1, 1):
        x = xc + s_ * w / 2
        for z in (0.05, ): beam3(mb, (x, y0, z), (x, y1, z), 0.16, 0.24)
        beam3(mb, (x, y0 + dy, H), (x, y1 - dy, H), 0.16, 0.2); beam3(mb, (x, y0, 0.1), (x, y0 + dy, H), 0.16, 0.18); beam3(mb, (x, y1, 0.1), (x, y1 - dy, H), 0.16, 0.18)
        for i in range(1, n): beam3(mb, (x, y0 + i * dy, 0.1), (x, y0 + i * dy, H), 0.10, 0.12)
        for i in range(1, n - 1): beam3(mb, (x, y0 + i * dy, 0.1 if i % 2 else H), (x, y0 + (i + 1) * dy, H if i % 2 else 0.1), 0.07, 0.10)
    for i in range(1, n): beam3(mb, (xc - w / 2, y0 + i * dy, H), (xc + w / 2, y0 + i * dy, H), 0.10, 0.12)
    mb.obj("brg", G, W); T.box("brg_d", (w, y1 - y0, 0.14), (xc, (y0 + y1) / 2, 0.0), M["bench"], c=W)
    for y in (8.0, 12.2): T.box(f"pier{y}", (w + 0.5, 0.7, 1.4), (xc, y, -0.75), STONE, c=FAR)
bridge(-3.9)

# ------------------------------------------------ small shops on the far bank, left of the mill (built by the kit at y = 1.6, then moved)
def shops(ws, x):
    for w, h, k in ws:
        old = set(bpy.data.objects); building(x - w, x, h, +1, k)
        for o in set(bpy.data.objects) - old: o.location.y += 16.6; o.location.z += 0.26
        x -= w
shops(((3.4, 5.2, 3), (3.6, 6.6, 28), (3.8, 5.0, 2), (4.0, 6.2, 11), (4.0, 5.4, 6)), -1.2)
# maples
GREEN = kit.LEAF[:]
kit.LEAF[:] = [T.toon(f"maple{i}", "#ffffff", tex=P.leaves(f"mapleT{i}", c, seed=160 + i), shadow=(0.56, 0.40, 0.62), gloss=0.12) for i, c in enumerate(("#ec7a24", "#d94a26", "#f4b02e"))]
tree("mp0", -3.75, 3.05, 2.6, c=W, r=0.95, seed=1); tree("mp1", 4.0, 3.0, 2.5, c=W, r=0.85, seed=5); tree("mp2", -7.4, 2.9, 2.6, c=FAR, seed=3); tree("mp3", 10.6, 2.6, 2.4, c=FAR, seed=7)
for i, (x, y, h, r) in enumerate(((24.5, 17.5, 4.0, 2.0), (28.5, 18.5, 4.6, 2.3), (-20.0, 17.0, 4.4, 2.2), (-24.5, 18.0, 4.0, 2.4), (33, 19, 4.4, 2.3))): tree(f"mpf{i}", x, y, h, c=FAR, r=r, seed=20 + i, low=True)
kit.LEAF[:] = GREEN
for i, (x, y, h, r) in enumerate(((26.5, 21, 5.5, 2.4), (-22, 21, 5.6, 2.6), (37, 22, 5, 2.6))): tree(f"grf{i}", x, y, h, c=FAR, r=r, seed=50 + i, low=True)
for i, (hx, hy, rx, rz, col) in enumerate(((-30, 120, 60, 24, "#c98a4a"), (45, 130, 70, 30, "#8fae72"), (5, 170, 90, 40, "#9fb0d0"))): T.ell(f"hill{i}", (rx, rx * 0.6, rz), (hx, hy, -3), tc(col, (0.75, 0.75, 0.88)), c=FAR, seg=32, rings=16)
for i, a in enumerate(((-26, 150, 62, 9), (30, 170, 84, 11), (62, 160, 60, 9), (-60, 170, 90, 12), (4, 180, 112, 10), (100, 170, 80, 12))): cloud(f"cl{i}", *a, 200 + i)
# street furniture
lamp("lp0", 2.75, 2.0, c=W); lamp("lp1", -5.6, 2.0, c=FAR); lamp("lp2", 9.0, 2.0, c=FAR)
bench("bench0", 0.55, 3.25, c=W, yaw=0); planter("pl0", 1.75, 3.35, c=W, r=0.24, h=0.40, flowers="#f6d24a"); planter("pl1", -0.65, 3.4, c=W, r=0.24, h=0.40, flowers="#f2a0c0")
hydrant("hyd0", 1.95, 1.9, c=W); planter("pl2", 5.4, 3.4, c=FAR, flowers="#f2a0c0"); car("car0", 7.6, 0.4, "#3f8f9a", c=FAR); car("car1", -8.0, 0.4, "#d9a441", c=FAR)
sg = MB(); SGX, SGY = -2.30, 2.35
for s_ in (-0.62, 0.62): sg.box((0.09, 0.09, 1.72), (SGX + s_, SGY, 0.86))
sg.box((1.60, 0.09, 0.07), (SGX, SGY, 1.76)); sg.obj("tsign_p", M["trim"], W)
b = T.box("tsign", (1.50, 0.06, 0.30), (SGX, SGY - 0.06, 1.50), emit_tex("tsignm", P.sign("tsign", "NASHUA, N.H.", bg="#1f6b4a", fg="#fbf6e6", size=(1500, 300)), 1.0), c=W); uvplane(b)
LV = []
for i in range(22):
    o = T.mesh_obj(f"lf{i}", T.bm_sphere(1, 10, 6), T.flat(f"lfc{i % 3}", ("#ec7a24", "#d94a26", "#f4b02e")[i % 3]), "noline")
    for v in o.data.vertices: v.co = V((v.co.x * 0.050, v.co.y * 0.034, v.co.z * 0.006))
    LV.append(o)
GL = [(-1.3, 1.2), (1.35, 1.1), (-1.9, 0.5), (2.1, 0.7), (0.9, 1.9), (-0.2, 2.1), (1.5, 0.2), (-1.6, -0.2), (2.6, 1.7), (-2.2, 1.8)]

# ------------------------------------------------ the road sliced open at y = CUT
DIRT = T.toon("dirt", "#ffffff", tex=P.plaster("dirt", "#9a6a44", seed=91, cracks=0, patches=0)); GRAV = T.toon("gravel", "#ffffff", tex=P.tiles("gravel", "#b9ab98", "#7d6d60", 14, bond=0.5, seed=93, jit=18))
AZ, PR, PW = -1.35, 0.36, 0.08; SX0, SX1 = -0.5, 0.6; XE = 9.0
sec = []
def sbox(nm, x0, x1, y0, y1, z0, z1, mat, uv=1.6, c="world"): o = T.box(nm, (x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), mat, c=c); T.uv_box(o, uv); sec.append(o); return o
sbox("s_asp", -XE, XE, CUT, CUT + 0.02, -0.10, -0.001, tc("#4c4958"))
BW = 0.13
for nm, a, b_ in (("l", -XE, SX0 - BW), ("r", SX1 + BW, XE)):
    sbox("s_grv" + nm, a, b_, CUT, CUT + 0.4, -0.27, -0.10, GRAV, 0.9); sbox("s_drt" + nm, a, b_, CUT, CUT + 0.4, AZ + PR + PW, -0.27, DIRT, 1.8)
sbox("s_drtb", -XE, XE, CUT, CUT + 0.4, -4.6, AZ - PR - PW, DIRT, 1.8)
SB = T.toon("sbrick", "#ffffff", tex=P.brick("sbrick", "#c77a5a", "#6a4038", seed=95, n_rows=10, n_cols=4, size=512))
sbox("s_wl", SX0 - BW, SX0, CUT, 0.62, AZ + PR - 0.02, -0.10, SB, 1.1); sbox("s_wr", SX1, SX1 + BW, CUT, 0.62, AZ + PR - 0.02, -0.10, SB, 1.1); sbox("s_wb", SX0, SX1, 0.50, 0.62, -1.3, -0.10, SB, 1.1)
sbox("s_ledge", SX0 - 0.02, SX1 + 0.02, CUT + 0.30, 0.52, -1.62, -1.15, M["curb"])
def pipe():
    bm = bmesh.new(); xs = [-XE + i * 0.5 for i in range(17)] + [SX0, 0.05, SX1] + [SX1 + 0.4 + i * 0.5 for i in range(17)]; A = [math.radians(-90 + 124 * i / 14) for i in range(15)] + [math.radians(34 + 56 * i / 6) for i in range(1, 7)]
    vv = [[bm.verts.new((x, CUT + PR * math.cos(a), AZ + PR * math.sin(a))) for a in A] for x in xs]
    for i in range(len(xs) - 1):
        for j in range(len(A) - 1):
            if j >= 14 and SX0 - 0.01 <= xs[i] < SX1 - 0.01: continue
            bm.faces.new((vv[i][j], vv[i][j + 1], vv[i + 1][j + 1], vv[i + 1][j]))
    bm.normal_update(); o = T.mesh_obj("s_pipe", bm, SB, "world"); T.uv_box(o, 1.1); sec.append(o)
pipe()
CLAY = tc("#d9b08a")
for nm, a, b_, z0, z1 in (("tl", -XE, SX0, AZ + PR, AZ + PR + PW), ("tr", SX1, XE, AZ + PR, AZ + PR + PW), ("b", -XE, XE, AZ - PR - PW, AZ - PR)): sbox("s_pw" + nm, a, b_, CUT - 0.012, CUT + 0.05, z0, z1, CLAY)
rg = MB()
for k in range(4):
    z = -0.30 - 0.24 * k; rg.box((0.34, 0.035, 0.035), (0.05, 0.40, z)); rg.box((0.035, 0.12, 0.035), (-0.12, 0.45, z)); rg.box((0.035, 0.12, 0.035), (0.22, 0.45, z))
sec.append(rg.obj("s_rung", M["dark"], W))
for i in range(34):
    x = _rr.uniform(-3.4, 3.4); z = _rr.choice((_rr.uniform(-0.82, -0.38), _rr.uniform(-3.2, -1.95)))
    if z > -1 and SX0 - 0.35 < x < SX1 + 0.35: continue
    r = _rr.uniform(0.05, 0.12); sec.append(T.ell(f"s_st{i}", (r * 1.3, 0.05, r), (x, CUT, z), tc(("#c9b8a4", "#8e8494", "#b08a68")[i % 3]), seg=16, rings=10))
SEC_STATIC = sec; SC["sec"] = sec
# sewer water: front face and wavy top, reshaped every frame
WL = AZ + 0.02; NW = 120; WX0, WX1 = -4.2, 4.2
def wh(x, f): return WL + 0.022 * math.sin(3.2 * x - 0.17 * f) + 0.012 * math.sin(7.0 * x - 0.36 * f + 1)
bm = bmesh.new(); vr = [[bm.verts.new((WX0 + (WX1 - WX0) * i / NW, y, 0)) for y in (CUT - 0.004, CUT - 0.004, CUT - 0.004, CUT + PR - 0.004)] for i in range(NW + 1)]
for i in range(NW):
    for k in range(3): fc = bm.faces.new((vr[i][k], vr[i + 1][k], vr[i + 1][k + 1], vr[i][k + 1])); fc.material_index = (0, 1, 2)[k]
wat = T.mesh_obj("s_wat", bm, [T.flat("wat0", "#2f8fd0"), T.flat("wat1", "#d9f4ff"), T.flat("wat2", "#69c3ec")], "noline", smooth=False); grp("sec", wat)
def pose_water(f):
    co = []
    for i in range(NW + 1):
        x = WX0 + (WX1 - WX0) * i / NW; h = wh(x, f); co += [x, CUT - 0.004, AZ - PR, x, CUT - 0.004, h - 0.028, x, CUT - 0.004, h, x, CUT + PR - 0.004, h]
    wat.data.vertices.foreach_set("co", co); wat.data.update()
DS = []
for i in range(30):
    o = T.ell(f"s_ds{i}", (1, 0.004, 0.012), (0, 0, 0), T.flat("wd" + str(i % 2), ("#bfe8fb", "#6fc0ec")[i % 2]), c="noline", seg=12, rings=6); grp("sec", o); DS.append((o, _rr.uniform(0, 7), 0.05 + 0.25 * _rr.random(), _rr.uniform(0.08, 0.17), i % 3 == 0))
def boat():
    r = _em("boat"); bm = bmesh.new()
    def add(vs, fs):
        q = [bm.verts.new(v) for v in vs]
        for f_ in fs: bm.faces.new([q[i] for i in f_])
    add([(-0.19, 0, 0.10), (0.19, 0, 0.10), (0.10, -0.05, -0.02), (-0.10, -0.05, -0.02), (0.10, 0.05, -0.02), (-0.10, 0.05, -0.02), (0.0, -0.085, 0.075), (0, 0.085, 0.075)],
        [(0, 3, 2, 6), (6, 2, 1), (1, 4, 5, 7), (7, 5, 0), (3, 5, 4, 2), (0, 6, 1, 7), (2, 4, 1), (3, 0, 5)])
    add([(-0.085, -0.004, 0.07), (0.085, -0.004, 0.07), (0, -0.004, 0.22), (-0.085, 0.03, 0.07), (0.085, 0.03, 0.07), (0, 0.03, 0.22)], [(0, 1, 2), (5, 4, 3), (0, 2, 5, 3), (1, 4, 5, 2)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("boatm", bm, soft("paper", "#fffdf6", shade=(0.72, 0.76, 0.95), lo=0.1, hi=1.5), "noline", smooth=False); _p(o, r, 0.012); r.scale = (1.15,) * 3; grp("sec", o, *o.children); return r
BT = boat(); WLF = [T.mesh_obj(f"wl{i}", T.bm_sphere(1, 10, 6), T.flat(f"lfc{i}", "#ec7a24"), "noline") for i in range(3)]
for o in WLF:
    grp("sec", o)
    for v in o.data.vertices: v.co = V((v.co.x * 0.055, v.co.y * 0.035, v.co.z * 0.012))
finish_uv()

# ------------------------------------------------ cast and props
hero = worker("hero", 1)
BS = 1.32                                            # the big worker is a third larger and rounder
class Big(Act):
    def loc(s, p): return tuple(V(super().loc(p)) / BS)
big = Big(Char("big", shirt="#8fc93a", hair="#8a4a22", hair_style="none", moustache=True, scale=BS), 3); hard_hat(big.ch, "#e8503a")
FAT = 1.42
for o in (big.ch.torso, *[c for c in big.ch.torso.children if c.type == "MESH"]):
    for v in o.data.vertices: v.co.x *= FAT; v.co.y *= FAT * 0.96
BLUSH = []
for s_ in (-1, 1):
    o = T.mesh_obj(f"blush{s_}", T.bm_sphere(1, 16, 8), T.flat("blushm", "#ff9d94"), "noline"); o.parent = big.ch.head; BLUSH.append(o)
    for v in o.data.vertices: v.co = V((v.co.x * 0.036, v.co.y * 0.006, v.co.z * 0.020))
    o.location = (0.142 * s_ + 0.008, -0.171, -0.055); o.rotation_euler = (0, 0, s_ * 0.72)
FILL = [n for n in bpy.data.materials["skin_hero"].node_tree.nodes if n.bl_idname == "ShaderNodeMix"][0].inputs["B"]; FILL0 = tuple(FILL.default_value)      # soft fill: colour of the shaded side of his face
tri = lid("tri", "tri", TS, TH, arrow=True); rnd = lid("rnd", "round", RS, TH)
o = bpy.data.objects["tri_studs"]; T.coll("noline").objects.link(o); T.coll("world").objects.unlink(o)      # too small for ink in the wide shot
sw = [drop(f"sw{i}", "#8fd0ff", 1.9) for i in range(4)]; pf = puffs(9); st_ = [star(f"st{i}") for i in range(6)]
BANG = [T.mesh_obj(f"bang{i}", T.bm_box(0.026, 0.012, 0.12), T.flat("bangm", "#ffd23a"), "noline", smooth=False) for i in range(7)]
for o in BANG: _hull(o, 0.007, taper=0.0)
HK = []
for i in range(2):
    r = _em(f"hk{i}"); a = rod(f"hka{i}", (0, 0, 0), (0, 0, 0.50), 0.013, tc("#d8323a"), c="noline"); b_ = rod(f"hkb{i}", (-0.09, 0, 0.50), (0.09, 0, 0.50), 0.018, M["dark"], c="noline"); _p(a, r, 0); _p(b_, r, 0); HK.append(r)
FLUSH = -TH / 2 - 0.004
w0 = Walk([(1.32, 2.62), (0.72, 1.60), (0.12, 0.74)], 802, 846, 0.34)

def bangs(f, f0, c, r0=0.34):
    u = (f - f0) / 13
    for i, o in enumerate(BANG):
        if not 0 <= u < 1: o.scale = (0, 0, 0); continue
        a = math.radians(-66 + 22 * i); d = V((math.sin(a), 0, math.cos(a))); o.location = c + d * (r0 + 0.14 * eo(u)) + V((0, -0.05, 0)); o.rotation_euler = (0, a, 0); k = math.sin(math.pi * min(1, u * 1.1 + 0.18)); o.scale = (k, 1, k)
def sweat(ch, f, a, b_, s=1.0):
    for i, o in enumerate(sw):
        o.scale = (0, 0, 0)
        if a <= f < b_:
            u = ((f - a - i * 5) % 20) / 20
            if f >= a + i * 5: sd = 1 if i % 2 else -1; o.scale = (s * (1 - 0.5 * u),) * 3; o.location = ch.head.matrix_world @ V((sd * (0.27 + 0.13 * u), -0.05, 0.10 + 0.16 * math.sin(math.pi * min(1, u * 0.9)) - 0.22 * u * u)); o.rotation_euler = (0, -sd * 0.7 * (1 - u), 0)

def anim(f):
    cut = 956 <= f < 1088; sh = 0 if f < 956 else 1 if f < 1019 else 2 if f < 1088 else 3
    show("sec", cut); show("front", not cut); show("tri", sh < 3); show("rnd", sh == 3); show("dark", sh == 3)
    for o, x0, y, sp, s_ in FL:
        x = (x0 + sp * f) % 26; k = min(1, x / 3, (26 - x) / 3); o.location.x = x - 10; o.scale = (s_ * k, 1, 1)
    for i, o in enumerate(SMK): u = ((f * 0.006 + i / 6) % 1); o.location = (9.4 + 3.4 * u, MY + 3.5, 17.2 + 4.4 * u); k = 0.35 + 1.1 * u; k *= min(1, (1 - u) * 4); o.scale = (k, k, k)
    for i, o in enumerate(LV):
        if i < len(GL): o.location = (*GL[i], 0.012); o.rotation_euler = (0, 0, i * 1.3); o.scale = (1, 1, 1); continue
        u = ((f + i * 23) % 130) / 130; x = -3.0 + ((i * 0.618) % 1) * 6.0; o.location = (x + 0.9 * u + 0.16 * math.sin(u * 14 + i), 1.6 + (i % 4) * 0.5, 3.6 - 3.59 * min(1, u * 1.12)); o.scale = (1.0 if u < 0.89 else max(0.0, (1 - u) / 0.11),) * 3
        o.rotation_euler = (math.sin(u * 13 + i), math.cos(u * 11 + i), u * 7) if u < 0.89 else (0, 0, i)
    if cut:
        pose_water(f)
        for o, x0, d, L, fr in DS:
            x = -3.5 + (x0 + 0.04 * f) % 7; o.location = (x, CUT - 0.008, wh(x, f) - d * 0.95 - 0.03); o.scale = (L * min(1, d and 1), 1, 1)
        bx = -1.15 + 0.034 * (f - 956) if sh == 1 else -1.35 + 0.04 * (f - 1019); BT.location = (bx, CUT + 0.12, wh(bx, f) + 0.015); BT.rotation_euler = (0, -0.9 * (wh(bx + 0.1, f) - wh(bx - 0.1, f)) * 5, 0.12)
        for i, o in enumerate(WLF): x = -3 + (1.1 + 2.1 * i + 0.04 * f) % 6; o.location = (x, CUT + 0.05 + 0.08 * i, wh(x, f) + 0.012); o.rotation_euler = (0, 0, i + f * 0.03)
    for o in (*HK, rnd): o.scale = (0, 0, 0)
    for o in st_: o.scale = (0, 0, 0)
    tri.scale = (1, 1, 1); tri.location = (0, 0, FLUSH); tri.rotation_euler = (0, 0, 0)
    pose_puffs(pf, V((0, 0, 0.05)), 0.4, 2)
    big.hide() if sh < 2 else None
    for o in BLUSH: o.hide_render = sh != 2
    FILL.default_value = (1.10, 1.08, 1.09, 1) if cut else FILL0
    sweat(big.ch, f, 1030, 1088, 1.25); [setattr(o, "scale", (0, 0, 0)) for o in BANG]
    if sh == 0:
        hx, hy = 0.12, 0.74; RL, RR_ = V((0.18, 0, 0.52)), V((-0.18, 0, 0.52))
        if f < 850: w0.go(hero, f, yaw_end=-6, expr="smile", look=0 if f > 820 else -1, head_nod=0.12 * ss((f - 838) / 8))
        elif f < 884:                                # sees it, jumps
            j = max(0, min(1, (f - 854) / 11)); z = 0.17 * math.sin(math.pi * j); k = eo((f - 854) / 5) if f >= 854 else 0; dn = 1 - ss((f - 872) / 10) * 0.55; tr = 0.008 * math.sin(f * 1.5) * k
            lg = ((0.085, 0, 0), (-0.085, 0, 0)) if z < 0.01 else ((0.13, -0.02, 0.03), (-0.13, 0.02, 0.01))
            hero.at(hx, hy + 0.12 * ss(j), -6, z).pose(f, "shock" if f >= 854 else "smile", nb=True, armL=tuple(RL.lerp(V((0.33, -0.10, 0.98)), k * dn) + V((0, 0, tr))), armR=tuple(RR_.lerp(V((-0.33, -0.10, 0.98)), k * dn) - V((0, 0, tr))), legs=lg, head_nod=0.12 + 0.05 * k)
            bangs(f, 855, head(hero) + V((0, 0, 0.10)))
        else:
            hy += 0.12; a = ss((f - 884) / 10); k = ss((f - 922) / 9); scr = 0.014 * math.sin(f * 0.75) * (1 - k)
            # scratches his head, then points down at the cover
            hd = V((-0.25, -0.05, HEAD_C + 0.05)) + V((scr, 0, scr))
            pt = V((-0.31, -0.20, 0.66 - 0.05 * abs(math.sin((f - 931) * 0.30)) * (f > 931)))
            hero.at(hx, hy, -6).pose(f, "confused" if f < 925 else "grin" if f > 948 else "smile", armR=tuple(RR_.lerp(hd, a).lerp(pt, k)), armL=tuple(RL.lerp(V((0.22, -0.05, 0.62)), a)), lean=0.20 * a - 0.08 * k, head_nod=0.17 * (1 - 0.4 * k), head_tilt=0.12 * math.sin(f * 0.07) * (1 - k) + 0.07, look=0)
    elif sh == 1:                                    # shows the way the water runs
        k = eo((f - 961) / 7); n = 0.03 * math.sin((f - 961) * 0.42) * k; ht = ss((f - 975) / 10)
        hero.at(-0.44, 0.52, 2).pose(f, "smile" if f < 980 else "grin", look=1, armL=tuple(V((0.18, 0, 0.52)).lerp(V((0.44 + n, -0.16, 0.74)), k)), armR=tuple(V((-0.18, 0, 0.52)).lerp(V((-0.24, -0.05, 0.60)), k)), head_yaw=0.10 * k, head_nod=0.10, head_tilt=0.05 * math.sin(f * 0.2), bob=0.012 * abs(math.sin(f * 0.21)))
    elif sh == 2:
        drp_ = eo((f - 1017) / 6, 2); z = lerp(0.30, 0.0, min(1, drp_)); bn = 0.05 * math.exp(-max(0, f - 1023) / 5) * math.sin((f - 1023) * 1.1) if f >= 1023 else 0
        tug = max(0.0, math.sin((f - 1046) * 2 * math.pi / 15)) if f >= 1046 else 0; Z0 = -0.93 + z + bn + 0.035 * tug
        kk = f * 0.85; lg = ((0.12 + 0.06 * math.sin(kk), -0.10 + 0.16 * math.sin(kk), 0.10 + 0.09 * math.cos(kk)), (-0.12 + 0.06 * math.sin(kk + 2.6), -0.10 + 0.16 * math.sin(kk + math.pi), 0.10 + 0.09 * math.cos(kk + math.pi)))
        ha = V((-0.47 - 0.05 * tug, -0.16, 0.60 + 0.03 * tug)); gr = ss((f - 1036) / 8); fl = f * 0.62
        up = V((-0.58, -0.10, 0.78 + 0.07 * math.sin(fl))); aR = up.lerp(ha, gr); aL = V((0.60 + 0.03 * math.sin(fl), -0.10, 0.78 + 0.08 * math.cos(fl))).lerp(V((0.52, -0.22, 0.05)), ss((f - 1040) / 8))
        ex = "shock" if f < 1032 else "nervous" if f < 1048 or f >= 1074 else "pained" if tug > 0.02 else "nervous"
        big.at(0.05, 0.02, 0 , Z0).pose(f, ex, nb=True, armR=aR, armL=aL, legs=lg, breathe=False, look=-1 if 1036 < f < 1060 else 0, head_yaw=-0.10 * gr, head_tilt=0.05 * math.sin(f * 0.5) - 0.05 * tug, squash=1 - 0.9 * bn, lean=0)
        hw = big.ch.hand_world("R")
        hero.at(-0.72, 0.10, 14).pose(f, "shock" if f < 1034 else "worried" if tug < 0.02 else "pained", nb=tug > 0.02, look=1, lean=0.10 * gr - 0.18 * tug * gr, armL=V((-0.55, -0.12, 0.95)).lerp(hw + V((-0.02, -0.01, 0.02)), gr), armR=V((-0.80, -0.32, 0.86)).lerp(hw + V((-0.03, -0.03, -0.03)), gr), head_yaw=-0.06, legs=((0.12, -0.04, 0), (-0.12, 0.05, 0)))
        tri.location = (0.98, 0.55, TH / 2); tri.rotation_euler = (0, 0, D2(24))
    else:
        tri.location = (-0.42, -1.18, TH / 2); tri.rotation_euler = (0, 0, D2(-28))
        L = 1129; lo = ss((f - 1086) / 38); z = lerp(0.42, 0.05, lo) + FLUSH if f < 1126 else lerp(0.05, 0.0, min(1, (f - 1126) / 3) ** 2) + FLUSH
        wb = (1 - ss((f - 1112) / 14)); rnd.scale = (1, 1, 1); rnd.location = (0, 0, z); rnd.rotation_euler = (0.03 * math.sin(f * 0.23) * wb, 0.05 * math.sin(f * 0.31) * wb, 0.3); bpy.context.view_layer.update()
        hP = V((-0.33, 0.06, z + 0.045)); bP = V((0.33, 0.06, z + 0.045)); rel = ss((f - 1133) / 7); w = z - FLUSH
        crouch = lerp(0.10, 0.0, w / 0.42) * (1 - rel); jp = f - 1138; hop = lambda s_: 0.11 * abs(math.sin(max(0, jp - s_) * math.pi / 11)) if jp > s_ else 0
        hz = 0.28 * math.sin(math.pi * jp / 13) if 0 < jp < 13 else 0.06 * abs(math.sin((jp - 13) * math.pi / 9)) if jp >= 13 else 0; bz = hz * 0.35; five = ss((f - 1136) / 7)
        A = V((-0.50, 0.10, z + 0.56)); B = V((0.52, 0.10, z + 0.56)); mid = V((-0.06, 0.12, 1.09)); mv = ss((f - 1137) / 8); up_ = V((0, 0, 0.012 * mv))
        mid.z += hz
        hero.at(lerp(-0.68, -0.42, mv), lerp(0.32, 0.20, mv), lerp(42, 34, mv), hz + up_.z).pose(f, "neutral" if f < 1100 else "smile" if f < 1131 else "grin", nb=f >= 1131, look=1, bob=-crouch, lean=0.22 * (1 - rel), head_nod=0.12 * (1 - rel), head_yaw=0.1, armR=A.lerp(V((-0.72, -0.02, 1.16)), rel), armL=A.lerp(V((-0.40, 0.10, 0.70)), 0.0 if f < 1133 else rel * (1 - five)).lerp(mid - V((0.022, 0, 0)), five) if f >= 1133 else A + V((0.03, 0, 0)))
        big.at(lerp(0.74, 0.49, mv), lerp(0.34, 0.24, mv), lerp(-40, -30, mv), bz + up_.z).pose(f, "smile" if f < 1131 else "grin", nb=f >= 1131, look=-1, bob=-crouch - 0.05 * (1 - rel), lean=0.30 * (1 - rel), head_nod=0.10 * (1 - rel), head_yaw=-0.1, armL=B.lerp(V((0.86, 0.02, 1.50)), rel), armR=(B + V((-0.03, 0, 0))).lerp(mid + V((0.022, 0, 0)), five))
        for r, ch, s_, p, sd in ((HK[0], hero, "R", hP, -1), (HK[1], big, "L", bP, 1)):
            h = ch.ch.hand_world(s_); d = (h - p).normalized().lerp(V((0.25 * sd, 0, 1)), rel).normalized(); r.scale = (1, 1, 1); r.location = h - d * 0.50; r.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        pose_puffs(pf, V((0, -0.05, 0.03)), 0.55, (f - 1128) / 12)
        for i, s2 in enumerate(st_):
            v = (f - 1145) / 12
            if 0 < v < 1: a = i * 1.047 + 0.3; s2.location = mid + V((math.cos(a) * 0.26 * eo(v), 0.42, math.sin(a) * 0.26 * eo(v))); k = 0.055 * math.sin(math.pi * v); s2.scale = (k, k, k); s2.rotation_euler = (0, a + v, 0)
    fly(f)
def fly(f):
    """camera path of the shot: smooth curve through its keys (frame, position, look-at, fov, roll)"""
    K, fs, foc = [q for q in PATHS if f >= q[0][0][0]][-1] if f >= 804 else PATHS[0]
    f_ = max(K[0][0], min(K[-1][0], f)); X = [V((*k[1], *k[2], k[3], k[4])) for k in K]; n = len(K); T_ = [k[0] for k in K]
    def tan(i):
        if i == 0: return (X[1] - X[0]) / (T_[1] - T_[0]) * 0.55
        if i == n - 1: return (X[-1] - X[-2]) / (T_[-1] - T_[-2]) * 0.45
        return (X[i + 1] - X[i - 1]) / (T_[i + 1] - T_[i - 1])
    i = min(n - 2, max(j for j in range(n) if f_ >= T_[j])); h = T_[i + 1] - T_[i]; u = (f_ - T_[i]) / h
    c = X[i] * (2 * u**3 - 3 * u**2 + 1) + tan(i) * h * (u**3 - 2 * u**2 + u) + X[i + 1] * (3 * u**2 - 2 * u**3) + tan(i + 1) * h * (u**3 - u**2)
    pt, t = V(c[0:3]), V(c[3:6]); a = sum(kick(f, *q) for q in KICKS); t = t + V((0.012, 0, 0.018)) * a * (t - pt).length * 0.35
    fo = V(foc() if callable(foc) else foc); T.aim(cam, pt, t, roll=D2(c[7] + a * 0.4), lens=LENS(c[6]), focus=(fo - pt).length, fstop=fs); bpy.context.view_layer.update()
KICKS += [(1022, 0.8), (1129, 0.6)]
P0 = lambda: head(hero)
PATHS = [([(804, (-0.95, -5.7, 2.30), (-0.70, 3.0, 2.30), 60, -1.0), (826, (-0.50, -4.5, 1.95), (-0.32, 1.9, 1.55), 58, -0.5), (850, (0.30, -2.85, 1.55), (0.08, 0.55, 0.72), 53, 0.5), (884, (0.62, -2.50, 1.45), (0.08, 0.55, 0.74), 52, 1.0)], 4.0, P0),
         ([(884, (-1.45, -2.60, 1.95), (0.10, 0.42, 0.62), 53, 2.0), (920, (-0.55, -2.55, 2.15), (0.09, 0.36, 0.56), 50, 0.5), (956, (0.45, -2.15, 2.30), (0.07, 0.30, 0.54), 49, -1.5)], 3.2, P0),
         ([(956, (-1.90, -6.0, 2.25), (-0.26, -0.2, -0.24), 38, 0.5), (988, (-0.70, -5.8, 2.10), (-0.05, -0.2, -0.26), 37, 0.0), (1019, (0.45, -5.6, 1.95), (0.17, -0.2, -0.28), 37, -0.8)], 5.0, P0),
         ([(1019, (-1.15, -6.2, 1.70), (-0.12, 0.0, -0.02), 39, 1.5), (1052, (-0.80, -5.2, 1.40), (-0.18, 0.0, 0.10), 37, 0.6), (1088, (-0.50, -4.65, 1.20), (-0.27, 0.0, 0.14), 36.5, -0.5)], 4.0, (0, 0, 0.6)),
         ([(1088, (-2.05, -4.5, 1.90), (0.03, 0.2, 0.66), 45, -1.5), (1125, (-1.00, -4.45, 1.60), (0.04, 0.2, 0.74), 43, 0.0), (1158, (0.10, -3.95, 1.35), (0.04, 0.2, 0.90), 42, 1.2)], 4.0, (0, 0.2, 0.9))]
print("OBJ", len(bpy.data.objects), "POLY", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
run(anim, soft={wat})
