# "Why do clocks turn clockwise?" - La Paz, 2014: the fitter flips the big clock on the palace like a pancake, now it runs in reverse, and the whole plaza tilts its head.
import os, sys; os.environ["BLIGHT"] = "lapaz"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "barber3d"))
import look
look.PRESETS["lapaz"] = dict(top="#0f56d6", mid="#3f92f2", hor="#c4e6ff", gnd="#b8a698", sun=(0.34, 0.76, -0.58), col="#fff0d2", tint=(1.04, 1.0, 0.93), k=1.0)
from common import *
from common import _em, _hull, _add, _cyl, _p

# ================================================================ timing: the only numbers to change when the voice moves (TIMING.md)
F0, F1 = 930, 1125
POINT = 944                # "2014" 941: he turns to us, somebody below points up
CRANE = 956                # the camera leaves the plaza and glides up to the clock ("Bolivia" 967, flag still in view)
DIDIT = 971                # "actually did it" 971: he grins at us and rubs his hands
GRIP = 991                 # hand on the rim
FLIP = 999                 # "flipped" 1003: the heave starts, the dial visibly swings at 1002, edge-on at 1008
SPIN = 23                  # frames for the half turn; then it rocks to rest by "congress" 1035
RUN = 1041                 # hands set off counterclockwise
CUTC = 1067                # cut to the plaza ("and now" 1069)
TILT = 1072                # all heads tilt together ("now" 1074)
TURN = 1077                # the phone goes round
ARROW = 1083               # curved arrow sweeps round ("runs in reverse" 1085-1102)
TOUS = 1090                # by "reverse" 1102 two of them have turned to us
LAUGH = 1108               # and then they find it funny

# ================================================================ helpers
def key(f, ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def par(root, *os_, ol=0):
    for o in os_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    return root
def show(on, *os_):
    for r in os_:
        r = r.ch.root if isinstance(r, Act) else r
        for o in [r, *r.children_recursive]: o.hide_render = not on
def grip(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > .02: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def prism(name, pts, y0, y1, mat, c=W):
    bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in pts]; b = [bm.verts.new((x, y1, z)) for x, z in pts]; bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((a[i], b[i], b[j], a[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c, smooth=False)
def roll(a, hy, phi):
    """head nod and tilt that lean the head by phi on the screen (+ = to the right), whichever way the figure faces"""
    y = a.yaw + hy; return dict(head_yaw=hy, head_nod=phi * math.sin(y), head_tilt=phi * math.cos(y))

# ================================================================ palace
CZ, R_, HOLE = 3.50, .86, .965             # height of the clock's middle, dial radius, round opening
PZ = 2.36                                  # top of the scaffold planks
YEL = T.toon("lp_yel", "#ffffff", tex=P.tiles("lp_yel3", "#fae6ae", "#e9cc88", 5, bond=.5, seed=4, jit=3)); WHT = T.toon("lp_wht", "#fff8e8"); WSH = T.toon("lp_wsh", "#f1e3c8")
PAVE = T.toon("lp_pave", "#ffffff", tex=P.tiles("lp_pave", "#ecd3ae", "#94705e", 4, bond=0, seed=8)); STEP = T.toon("lp_step", "#f3e4cc"); ROOF = T.toon("lp_roof", "#d9694a"); DOOR = T.toon("lp_door", "#ffffff", tex=P.planks("lp_door", "#2f8f7a", "#175247", 4))
DARK = T.toon("lp_dark", "#4a3a6a"); PIPE = T.toon("lp_pipe", "#ff9f2e", gloss=.4); BRD = T.toon("lp_brd", "#ffffff", tex=P.planks("lp_brd", "#e0a256", "#8a5a2c", 3, vertical=False)); GRN = T.toon("lp_grn", "#2f7f5a", gloss=.3)
def holed_wall(name, x0, x1, z0, z1, y, r, cz, mat, n=64):
    """front wall with a round opening"""
    bm = bmesh.new(); A = sorted({math.tau * i / n for i in range(n)} | {math.atan2(z - cz, x) % math.tau for x in (x0, x1) for z in (z0, z1)}); inn, out = [], []
    for a in A:
        c, s = math.cos(a), math.sin(a); k = min(((x1 if c > 0 else x0) / c) if abs(c) > 1e-9 else 1e9, (((z1 if s > 0 else z0) - cz) / s) if abs(s) > 1e-9 else 1e9); inn.append(bm.verts.new((r * c, y, cz + r * s))); out.append(bm.verts.new((k * c, y, cz + k * s)))
    for i in range(len(A)): j = (i + 1) % len(A); bm.faces.new((inn[i], inn[j], out[j], out[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if sum(q.normal.y for q in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    o = T.mesh_obj(name, bm, mat, W, smooth=False); T.uv_box(o, 1.6); return o
def palace():
    bx, z0, z1 = 1.36, 2.30, 4.78
    holed_wall("pwall", -bx, bx, z0, z1, 0, HOLE, CZ, YEL)
    for s in (-1, 1): o = T.box(f"pside{s}", (.10, 2.4, z1 - z0), (s * (bx - .05), 1.2, (z0 + z1) / 2), YEL); T.uv_box(o, 1.6)
    T.box("ptop", (2 * bx, 2.4, .1), (0, 1.25, z1 - .05), WSH)
    bm = bmesh.new(); n = 64; a = [[bm.verts.new((HOLE * math.cos(math.tau * i / n), y, CZ + HOLE * math.sin(math.tau * i / n))) for i in range(n)] for y in (0, 1.15)]; [bm.faces.new((a[0][i], a[1][i], a[1][(i + 1) % n], a[0][(i + 1) % n])) for i in range(n)]; bm.faces.new(a[1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); T.mesh_obj("pbarrel", bm, DARK, "noline")
    torus("pring", HOLE + .035, .055, (0, -.01, CZ), (math.pi / 2, 0, 0), WHT, seg=64, rs=10)
    t = MB()
    for s in (-1, 1): t.box((.20, .14, z1 - z0 - .24), (s * 1.26, -.03, (z0 + z1) / 2)); t.box((.28, .21, .12), (s * 1.26, -.03, z1 - .18)); t.box((.28, .21, .14), (s * 1.26, -.03, z0 + .15))
    t.box((2 * bx + .22, .34, .16), (0, -.03, z1)); t.box((2 * bx + .06, .22, .07), (0, -.02, z1 - .11)); [t.box((.09, .16, .09), (-1.30 + .20 * i, -.12, z1 - .11)) for i in range(14)]
    t.box((2 * bx + .5, .62, .20), (0, .02, 2.12)); t.box((2 * bx + .34, .5, .10), (0, .02, 1.97)); t.obj("ptrim", WHT, W)
    prism("ppedi", [(-bx - .12, z1 + .08), (bx + .12, z1 + .08), (0, z1 + .80)], .02, 2.4, YEL)                              # pediment over the clock
    for s in (-1, 1): m = MB(); m.beam((s * (bx + .22), z1 + .09), (0, z1 + .90), .13, .34, 0.0); m.obj(f"prake{s}", WHT, W)
    T.box("papex", (.20, .38, .17), (0, 0, z1 + .925), WHT); X = (math.pi / 2, 0, 0); T.cyl("pros", .17, .05, (0, .0, z1 + .38), WHT, seg=28, rot=X); T.cyl("pros2", .11, .06, (0, -.01, z1 + .38), T.toon("lp_blue", "#4f9fe0", gloss=.5), seg=24, rot=X)
    zt = z1 + .55                                                                                                             # little lantern tower
    T.cyl("ptw0", .62, .34, (0, 1.0, zt + .17), WHT, seg=8); T.cyl("ptw1", .46, .80, (0, 1.0, zt + .70), YEL, seg=8); T.cyl("ptw2", .58, .10, (0, 1.0, zt + 1.12), WHT, seg=8)
    for i in range(8): a = math.tau * (i + .5) / 8; T.box(f"ptww{i}", (.20, .05, .50), (math.sin(a) * .43, 1.0 - math.cos(a) * .43, zt + .70), T.flat("lp_win", "#3f78c8"), rot=(0, 0, a))
    lathe("pdome", [(0, .52), (.14, .49), (.32, .38), (.45, .20), (.50, 0), (0, 0)], ROOF, W, 32, smooth=True).location = (0, 1.0, zt + 1.17); T.cyl("pfin", .05, .16, (0, 1.0, zt + 1.74), GOLD, seg=12)
    # portico
    for i, x in enumerate((-1.18, -.60, .60, 1.18)):
        lathe(f"col{i}", [(0, 1.56), (.105, 1.56), (.112, 1.2), (.125, .5), (.128, 0), (0, 0)], WHT, W, 24, smooth=True).location = (x, .10, .33); T.box(f"colb{i}", (.32, .32, .09), (x, .10, .335), WSH); T.box(f"colc{i}", (.33, .33, .07), (x, .10, 1.885), WSH); torus(f"colr{i}", .125, .03, (x, .10, 1.82), (0, 0, 0), WHT, seg=24); torus(f"colq{i}", .14, .03, (x, .10, .41), (0, 0, 0), WHT, seg=24)
    o = T.box("pback", (2 * bx + .3, .1, 1.95), (0, .95, 1.15), T.toon("lp_yel2", "#f2bd5a")); d = T.box("pdoor", (.80, .06, 1.40), (0, .88, .98), DOOR); uvplane(d); m = MB(); [m.box((.09, .10, 1.45), (s * .44, .86, 1.0)) for s in (-1, 1)]; m.box((1.02, .14, .12), (0, .85, 1.74)); m.box((.03, .08, 1.4), (0, .86, .98)); m.obj("pdfr", WHT, W); [T.ell(f"pkn{s}", (.035,) * 3, (s * .10, .83, .95), GOLD, seg=12, rings=8) for s in (-1, 1)]
    for i in range(3): T.box(f"stp{i}", (3.05, 1.55 - .28 * i, .105), (0, .22 + .14 * i, .0525 + .105 * i), STEP)
    # wings
    for s in (-1, 1):
        w = T.box(f"wg{s}", (2.5, 3.0, 2.46), (s * (bx + 1.25), 1.95, 1.23), YEL); T.uv_box(w, 1.6); t, g, sh = MB(), MB(), MB(); y = .45
        t.box((2.6, .30, .14), (s * (bx + 1.25), y - .06, 2.46)); t.box((2.5, .14, .08), (s * (bx + 1.25), y - .04, 2.30)); t.box((2.5, .16, .34), (s * (bx + 1.25), y - .04, .17)); t.box((2.5, .16, .08), (s * (bx + 1.25), y, 2.86))
        for q in range(13): t.box((.075, .09, .28), (s * (bx + .10 + .19 * q), y, 2.68))
        for q in range(3): t.box((.17, .10, 2.0), (s * (bx + .10 + 1.12 * q), y - .04, 1.32)); t.box((.20, .18, .44), (s * (bx + .10 + 1.12 * q), y, 2.70))
        for q in range(2): x = s * (bx + .66 + 1.12 * q); window3d(t, g, x, y, 1.30, .50, 1.15, 1, hood=True, ft=.07); t.box((.03, .05, 1.15), (x, y - .03, 1.30)); [t.box((.50, .05, .03), (x, y - .03, z)) for z in (1.05, 1.50)]
        t.obj(f"wgt{s}", WHT, W); g.obj(f"wgg{s}", glass_mat("blue", (2, 3), 1), W, "plane")
        for q in range(2): x = s * (bx + .66 + 1.12 * q); T.box(f"wfb{s}{q}", (.62, .16, .12), (x, y - .28, .74), T.toon("lp_pot", "#c8643c")); [T.ell(f"wfl{s}{q}{k}", (.065, .06, .06), (x - .25 + .10 * k, y - .30, .84 + .02 * (k % 2)), tc(("#ff4f7a", "#ffd23f", "#4fae4a")[(k + q) % 3]), c="noline", seg=10, rings=8) for k in range(6)]

# ================================================================ hills full of houses, snow mountain
def hz(x, y): return max(0, (y - 7.5)) * .60 * (1 + .16 * math.sin(x * .33 + 1.2) + .05 * math.sin(x * .9 + y * .3)) + .030 * max(0, abs(x) - 2) * max(0, y - 7.5) * .35
def backdrop():
    bm = bmesh.new(); xs = [-34 + 2 * i for i in range(35)]; ys = [7.5 + 1.5 * j for j in range(17)]; G = [[bm.verts.new((x, y, hz(x, y))) for x in xs] for y in ys]
    for p, q in zip(G, G[1:]): [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for i in range(len(xs) - 1)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj("hill", bm, T.toon("lp_hill", "#b98a5a"), FAR)
    r = random.Random(12); cols = ("#e8794a", "#d9623f", "#f0a05a", "#f6c766", "#ef8f7a", "#7fc4c0", "#f3e2c0", "#e06a5a"); wl_ = [[MB() for _ in cols] for _ in range(2)]; win, rf = MB(), MB()
    for j in range(13):
        wl = wl_[j > 3]; y = 8.4 + 1.45 * j; w = 1.15 + .02 * j; n = int((11.4 + .62 * j) / w)
        for i in range(n):
            x = (i - n / 2 + .5 * (j % 2)) * w + r.uniform(-.12, .12); ww = w * r.uniform(.74, .94); h = r.uniform(.75, 1.35); z = hz(x, y - .6) - .25; k = r.randrange(len(cols)) if r.random() < .55 else r.randrange(3); up_ = r.random() < .22
            if abs(x + .03 * y) + ww / 2 < .078 * (y + 13.6) or z + h + .7 < 2.5: continue                                    # always behind the palace
            wl[k].box((ww, 1.2, h + .25), (x, y, z + h / 2)); top = z + h + .125
            rf.box((ww + .08, 1.26, .07), (x, y, top + .02))
            for q in (-1, 1): win.box((ww * .22, .04, .26), (x + q * ww * .23, y - .61, z + h * .66))
            if up_: wl[(k + 3) % len(cols)].box((ww * .5, .8, .45), (x + ww * .15, y + .1, top + .25))
    for q, c in enumerate((W, FAR)): [m.obj(f"hs{q}{i}", tc(cols[i], (.62, .56, .80)), c) for i, m in enumerate(wl_[q])]                 # the far rows go without ink
    win.obj("hsw", T.flat("lp_hw", "#4a5f9a"), FAR); rf.obj("hsr", tc("#f7dfb8", (.70, .62, .82)), FAR)
    for i in range(22): x = r.uniform(-14, 14); y = 8.4 + 1.45 * r.randrange(1, 12) - .72; blob(f"hb{i}", (.32, .30, .46), (x, y, hz(x, y) + .28), LEAF[i % 3], FAR, i, 12, 8)
    # the mountain: ridges, blue rock, snow on top
    pk = [(-13, 46, 24), (2, 37, 19), (15, 49, 23), (33, 36, 22), (-36, 36, 24), (54, 30, 20), (-58, 28, 22)]
    def mz(x, y):
        h = max(p[1] * max(0, 1 - ((abs(x - p[0]) / p[2]) ** .92 * .8 + (abs(y - 92) / 24) ** 1.1 * .62)) for p in pk); return h * (1 + .07 * math.sin(x * 1.1 + y * .5) + .05 * math.sin(x * 2.3 - y * .8)) if h > 0 else 0
    bm = bmesh.new(); xs = [-34 + 2.0 * i for i in range(35)]; ys = [66 + 2.0 * j for j in range(15)]; G = [[bm.verts.new((x + r.uniform(-.5, .5), y, mz(x, y) + r.uniform(-.5, .5))) for x in xs] for y in ys]
    for p, q in zip(G, G[1:]):
        for i in range(len(xs) - 1):
            if abs(xs[i] + 1) < 5 and p[i].co.y < 200 and max(v.co.z for v in (p[i], p[i + 1], q[i], q[i + 1])) < 14: continue
            for t_ in ((p[i], p[i + 1], q[i + 1]), (p[i], q[i + 1], q[i])): fc = bm.faces.new(t_); c = fc.calc_center_median(); fc.material_index = int(c.z > 24 + 4 * math.sin(c.x * .55) + 3.5 * math.sin(c.x * 1.7 + 1))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj("mount", bm, [T.toon("lp_rock", "#7f93d6", shadow=(.66, .66, .90), ao=False), T.toon("lp_snow", "#ffffff", shadow=(.66, .82, 1.0), ao=False, emit=.12)], W, smooth=False)
    for i, (x, y, z, s) in enumerate(((12.0, 62, 32.5, 1.5), (-16.5, 62, 29.5, 1.6))): cloud(f"cl{i}", x, y, z, s, 90 + i)

for n_ in CLOUD.node_tree.nodes:
    if n_.bl_idname == "ShaderNodeEmission": n_.inputs["Strength"].default_value = 1.22
# ================================================================ plaza
def lamp3(name, x, y):
    T.cyl(name + "0", .11, .22, (x, y, .11), GRN, seg=10, r2=.07); T.cyl(name + "1", .032, 2.1, (x, y, 1.05), GRN, seg=10); rod(name + "2", (x - .30, y, 1.92), (x + .30, y, 1.92), .02, GRN)
    for i, (dx, z) in enumerate(((-.30, 2.02), (.30, 2.02), (0, 2.24))): T.cyl(f"{name}c{i}", .055, .06, (x + dx, y, z - .08), GRN, seg=12); T.ell(f"{name}g{i}", (.105,) * 3, (x + dx, y, z + .03), T.flat("lp_globe", "#fff6d8", 1.0), seg=18, rings=12)
def plaza():
    g = T.box("ground", (40, 24, .1), (0, -4.0, -.05), PAVE); T.uv_box(g, 2.2); T.box("ground2", (60, 10, .1), (0, 12.4, -.06), T.toon("lp_gr2", "#d9a878"), c=FAR)
    for i, (x, y) in enumerate(((-2.15, -1.55), (2.15, -1.55))): lamp3(f"lm{i}", x, y)
    for i, (x, y, c) in enumerate(((-1.95, -.75, "#ff4f7a"), (1.95, -.75, "#ffd23f"))): planter(f"pl{i}", x, y, r=.27, h=.40, flowers=c)
    for i, (x, y, h) in enumerate(((-3.15, -1.3, 1.5), (3.15, -1.3, 1.55))): tree(f"tr{i}", x, y, h, r=.62, seed=i)
    bench("be0", -1.75, -2.75, yaw=D2(62)); bench("be1", 1.80, -2.75, yaw=D2(-62))
FW, FH = 1.45, .90
class Flag:
    """red, yellow, green; hangs from its pole on the left and waves to the right"""
    def __init__(s, name, x, y, z0, z1, k=1.0, nx=22, ny=9):
        rod(name + "p", (x, y, z0), (x, y, z1), .028 * k ** .5, WHT); T.ell(name + "k", (.055,) * 3, (x, y, z1 + .03), GOLD, seg=14, rings=10); s.p = V((x + .03, y, z1 - .04)); s.k = k; s.nx, s.ny = nx, ny
        bm = bmesh.new(); G = [[bm.verts.new((i, 0, j)) for i in range(nx + 1)] for j in range(ny + 1)]
        for j in range(ny):
            for i in range(nx): bm.faces.new((G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i])).material_index = j // 3
        s.o = T.mesh_obj(name, bm, [T.toon("fl_" + n, c, shadow=(.70, .60, .74), ao=False) for n, c in (("g", "#0f9a4a"), ("y", "#ffdd1f"), ("r", "#e8262f"))], W)
    def pose(s, f):
        co = []
        for j in range(s.ny + 1):
            for i in range(s.nx + 1): u = i / s.nx; w = math.sin(u * 6.5 - f * .30 + j * .10) * .085 * u ** .7; co += [s.p.x + s.k * FW * u * .97, s.p.y + s.k * (w * 1.6 + .15 * u), s.p.z + s.k * (-FH * (1 - j / s.ny) - .10 * u * u + w * .45)]
        s.o.data.vertices.foreach_set("co", co); s.o.data.update()

# ================================================================ scaffold
SX, SY0, SY1 = 1.66, -.16, -1.02
def scaffold():
    for sx in (-1, 1):
        for i, y in enumerate((SY0, SY1)): rod(f"sc{sx}{i}", (sx * SX, y, 0), (sx * SX, y, 4.55 if i == 0 else 3.30), .030, PIPE); T.cyl(f"scf{sx}{i}", .08, .04, (sx * SX, y, .02), IRON, seg=16)
        for z in (.75, 1.55, PZ - .09, 3.20): rod(f"sr{sx}{z}", (sx * SX, SY0 + .08, z), (sx * SX, SY1 - .08, z), .024, PIPE)
        rod(f"sd{sx}", (sx * SX, SY1, .30), (sx * SX, SY0, PZ - .15), .020, PIPE)
        for i, y in enumerate((SY0, SY1)): [T.ell(f"sj{sx}{i}{z}", (.046,) * 3, (sx * SX, y, z), IRON, c="noline", seg=12, rings=8) for z in (.75, 1.55, PZ - .09, 3.20) if z < 4]
    for i, y in enumerate((SY0, SY1)): rod(f"sl{i}", (-SX - .10, y, PZ - .09), (SX + .10, y, PZ - .09), .026, PIPE)
    rod("sx0", (-SX, SY1, .30), (-.1, SY1, PZ - .12), .018, PIPE); rod("sx1", (SX, SY1, .30), (.1, SY1, PZ - .12), .018, PIPE)
    for i in range(4): o = T.box(f"spl{i}", (2 * SX + .24 + .05 * (i % 2), .215, .045), (.02 * (-1) ** i, SY0 - .06 - .228 * i, PZ - .0225), BRD); uvplane(o)
    # ladder on the right, leaning on the planks
    for q in (-1, 1): rod(f"ld{q}", (2.02 + q * .17, -1.55, 0), (1.98 + q * .17, -1.06, PZ + .55), .020, OAK, "world")
    for i in range(9): u = (i + .6) / 10; rod(f"lr{i}", (2.02 - .04 * u - .17, -1.55 + .49 * u, (PZ + .55) * u), (2.02 - .04 * u + .17, -1.55 + .49 * u, (PZ + .55) * u), .015, OAK, "world")
    # tool box and paint bucket on the planks
    tb = _em("tb"); RD = T.toon("lp_red", "#e2333f", gloss=.3); par(tb, T.box("tb0", (.40, .20, .17), (0, 0, .085), RD), T.box("tb1", (.42, .22, .04), (0, 0, .19), RD), T.box("tb2", (.20, .03, .03), (0, 0, .27), M["dark"]), *(T.box(f"tb3{q}", (.025, .03, .07), (q * .09, 0, .235), M["dark"]) for q in (-1, 1))); tb.location = (1.28, -.62, PZ); tb.rotation_euler = (0, 0, .25)

# ================================================================ the clock: two faces back to back on one axle, so the flip is honest
class Clock:
    def __init__(s):
        s.r = _em("clk"); s.r.location = (0, .02, CZ); s.a = Dial("da", R_, "arabic"); s.b = Dial("db", R_, "arabic", mirror=True, face=soft("ckcream2", "#ffeeb0", shade=(.80, .74, .86), lo=0., hi=1.2)); s.a.root.parent = s.b.root.parent = s.r
        s.a.root.location = (0, -.10, 0); s.b.root.location = (0, .10, 0); s.b.root.rotation_euler = (math.pi, 0, 0); par(s.r, _cyl("cband", R_ * 1.01, .19, (0, 0, 0), BRS, (math.pi / 2, 0, 0)))
        for q in (-1, 1): par(s.r, _cyl(f"caxle{q}", .045, .14, (q * (HOLE - .045), 0, 0), IRON, (0, math.pi / 2, 0)))
        s.g = [gear("ge0", .42, 16), gear("ge1", .27, 10), gear("ge2", .20, 8)]
        for g, (x, y, z) in zip(s.g, ((-.22, 1.02, CZ + .10), (.46, 1.02, CZ + .24), (.24, 1.02, CZ - .12))): g.location = (x, y, z)
    def set(s, f):
        s.r.rotation_euler = (-math.radians(TH(f)), 0, 0); t = HOURS(f); s.a.time(t); s.b.time(t); q = f * .05; s.g[0].rotation_euler = (0, q, 0); s.g[1].rotation_euler = (0, -q * 1.6 + .2, 0); s.g[2].rotation_euler = (0, -q * 2, 0)
def _spin():
    """angle table: four frames of heave, then the dial coasts and rocks to rest after half a turn"""
    w = [min(1, (i + 1) / 4.5) for i in range(5)] + [None] * (SPIN - 5); ve = 6.0
    f_ = lambda vm: [vm * w[i] if i < 5 else lerp(vm, ve, ((i - 4) / (SPIN - 5)) ** .75) for i in range(SPIN)]
    lo, hi = 5, 80
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if sum(f_(m)) < 180 else (lo, m)
    v = f_(lo); c = [0]; [c.append(c[-1] + q) for q in v]; return c
SPT = _spin()
def TH(f):
    t = f - FLIP
    if t <= 0: return -7 * ss((f - GRIP - 4) / 7)
    if t <= SPIN: return SPT[int(t)] - 7 * (1 - ss(t / 5))
    q = t - SPIN; return 180 + 11.0 * math.exp(-q / 5.0) * math.sin(q * .55)
_hrs = {}
def _hours():
    a = 9.05
    for f in range(F0 - 40, F1 + 60): _hrs[f] = a; a += (1 / 46) * (1 - ss((f - GRIP + 6) / 8)) + (1 / 40) * ss((f - RUN) / 10)
_hours(); HOURS = lambda f: _hrs[f]

class Arrow:
    """flat curved arrow that grows counterclockwise round the clock"""
    def __init__(s, R=1.13, w=.062, n=40):
        s.R, s.w, s.n = R, w, n; s.o = []
        for k, m in enumerate((T.flat("lp_arr", "#ff2f3f"), INKF)):
            bm = bmesh.new(); G = [[bm.verts.new((i, 0, j)) for j in (0, 1)] for i in range(n + 1)]; [bm.faces.new((G[i][0], G[i + 1][0], G[i + 1][1], G[i][1])) for i in range(n)]; bm.faces.new([bm.verts.new((q, 1, q * q)) for q in range(3)]); o = T.mesh_obj(f"arr{k}", bm, m, "noline", smooth=False); o.visible_shadow = False; o.location = (0, -.30 + .012 * k, CZ); s.o.append(o)
    def pose(s, a0, a1, k=1.0):
        """from angle a0 to a1 (clockwise from the top as seen by us), k = thickness"""
        d = 1 if a1 > a0 else -1
        for j, o in enumerate(s.o):
            e = .024 * j; w = s.w * k + e; H = .235 * k; hw = .150 * k; co = []
            for i in range(s.n + 1):
                a = lerp(a0 - d * e / s.R, a1, i / s.n)
                for q in (-1, 1): r = s.R + q * w; co += [math.sin(a) * r, 0, math.cos(a) * r]
            for r, a in ((s.R - hw - e * 1.6, a1 - d * e * .9 / s.R), (s.R + hw + e * 1.6, a1 - d * e * .9 / s.R), (s.R, a1 + d * (H + e * 2.0) / s.R)): co += [math.sin(a) * r, 0, math.cos(a) * r]
            o.data.vertices.foreach_set("co", co); o.data.update()

# ================================================================ small actors
def pigeon(nm, col="#8f97b0", k=1.25):
    r = _em(nm); g = soft("pg" + col[1:], col, shade=(.62, .6, .78), lo=0, hi=1.3); nk = soft("pgn", "#4fa08a", shade=(.5, .5, .75), lo=0, hi=1.3); ink = T.flat("limb_ink", INK)
    b = _p(T.ell(nm + "b", (.062, .11, .062), (0, 0, .125), g, "noline", 24, 14), r); b.rotation_euler = (.25, 0, 0); t = _p(T.box(nm + "t", (.05, .12, .016), (0, .125, .10), g, c="noline"), r); t.rotation_euler = (-.12, 0, 0)
    n = _em(nm + "n"); n.parent = r; n.location = (0, -.07, .155); _p(T.ell(nm + "nk", (.032, .034, .055), (0, -.012, .03), nk, "noline", 18, 10), n, .006); _p(T.ell(nm + "h", (.036, .040, .036), (0, -.022, .085), g, "noline", 20, 12), n, .006)
    q = T.cyl(nm + "k", .011, .04, (0, -.074, .080), tc("#f0a030"), c="noline", seg=10, r2=.002, rot=(math.radians(90), 0, 0)); q.parent = n
    for s in (-1, 1):
        for z, m_, q in ((.034, T.flat("eyew", "#ffffff"), .0125), (.037, ink, .007)): e = T.ell(f"{nm}e{s}{q}", (q * .5, q, q), (s * z, -.036, .092), m_, "noline", 12, 8); e.parent = n
        l = rod(f"{nm}l{s}", (s * .026, 0, .075), (s * .028, -.005, .006), .006, tc("#e0605a"), c="noline"); l.parent = r; f_ = T.box(f"{nm}f{s}", (.022, .05, .008), (s * .028, -.018, .004), tc("#e0605a"), c="noline"); f_.parent = r
    r.scale = (k,) * 3; return r, n
class Phone:
    """big phone, screen to -y, root in its middle; the screen shows a normal round clock"""
    def __init__(s, name="ph", w=.185, h=.33):
        s.r = _em(name); s.h = h; b = box(name + "b", w, .022, h, (0, 0, 0), soft("phc", "#2b2f52", lo=0, hi=1.2), .010); par(s.r, b, ol=.006); par(s.r, box(name + "s", w * .88, .004, h * .90, (0, -.012, 0), T.flat("phs", "#46c8ff")))
        X = (math.pi / 2, 0, 0); r = w * .39; par(s.r, _cyl(name + "f0", r * 1.12, .004, (0, -.0145, .025), INKF, X), _cyl(name + "f1", r, .005, (0, -.0165, .025), T.flat("phf", "#fffbe8"), X))
        for i in range(12): a = math.tau * i / 12; q = box(f"{name}t{i}", r * .07, .003, r * (.24 if i % 3 == 0 else .13), (math.sin(a) * r * .82, -.0200, .025 + math.cos(a) * r * .82), INKF); q.rotation_euler = (0, a, 0); par(s.r, q)
        s.hd = []
        for i, (L, w_) in enumerate(((.48, .14), (.72, .09))): e = _em(f"{name}h{i}"); e.parent = s.r; e.location = (0, -.0215 - .002 * i, .025); par(e, box(f"{name}hh{i}", r * w_, .002, r * L, (0, 0, r * L / 2), INKF)); s.hd.append(e)
        for i in range(3): par(s.r, box(f"{name}i{i}", .030, .003, .030, (-.048 + .048 * i, -.0150, -h * .34), T.flat(f"phi{i}", ("#ff5a7a", "#ffd23f", "#5ee07a")[i]), .008))
    def time(s, h): s.hd[0].rotation_euler = (0, h / 12 * math.tau, 0); s.hd[1].rotation_euler = (0, h * math.tau, 0)

# ================================================================ build
palace(); backdrop(); plaza(); scaffold(); finish_uv()
FLAG = Flag("flag", 0, 1.0, 7.0, 8.35, 1.05); FLAG2 = Flag("flagb", 2.25, .62, 2.86, 4.55, .72)
CLK, ARR = Clock(), Arrow()
ft = fitter(); la = local("la", "#e2466a", "#3a2a30", 8); lc = local("lc", "#19a88f", "#6a3f26", 5); ld = local("ld", "#8a4fd0", "#2b2430", 11); le = local("le", "#ff9a2e", "#5a3a2c", 14); lb = Act(Char("lb", shirt="#ffd02e", hair="#5a2f22", hat="cap", hat_col="#e8323f", scale=.80), 3)
TOWER = [o for o in bpy.data.objects if o.name.startswith(("ptw", "pdome", "pfin", "flag", "lm", "be0", "be1"))]      # out of the picture after the cut
PG = [pigeon("pga"), pigeon("pgb", "#c9b7a8"), pigeon("pgc", "#a9b4cc"), pigeon("pgd"), pigeon("pge", "#d8d2dc", 1.35)]; PH = Phone()

# ================================================================ shots
FX, FY, FYAW = -1.13, -.32, 50
RIMR = R_ + .02
def rim_pt(x, z, th):
    """point on the front edge of the rim after the dial has turned by th degrees"""
    return CLK.r.location + Matrix.Rotation(-math.radians(th), 3, "X") @ V((x, -.188, z))
def shot_flip(f):
    a = ft.at(FX, FY, FYAW, PZ); t = f - FLIP; th = TH(f); gr = ss((f - GRIP + 7) / 7); lt = ss((t - 6) / 6)      # gr: hands go to the rim, lt: hands let go
    pl, pr = rim_pt(-.80, -.36, th), wp(a, (-.25, .07, lerp(.66, .60, gr)))         # left hand takes the rim, the right arm winds up behind him
    hip = (V((.20, -.08, .66)), V((-.20, -.08, .66)))
    rb = ss((f - DIDIT + 4) / 5) * (1 - gr); c = .035 * math.sin(f * 1.1)                                         # rubbing hands
    hl, hr = mix(hip[0], (.020 + .01 * math.sin(f), -.27, .86 + c), rb), mix(hip[1], (-.020, -.275, .86 - c), rb)
    if DIDIT - 24 < f < DIDIT:                                                                                    # thumb over at the clock: watch this
        k = ss((f - DIDIT + 23) / 6) * (1 - ss((f - DIDIT + 7) / 6)); hl = mix(hl, (.36, -.10, .98 + .02 * math.sin(f * .8)), k)
    hl, hr = wp(a, hl), wp(a, hr); up = (wp(a, (.27, -.22, 1.20)), wp(a, (-.36, .10, 1.22)))
    hl, hr = mix(hl, pl, gr), mix(hr, pr, gr)
    ld_ = ss((f - FLIP - SPIN - 1) / 7); w = f * .5                                                               # afterwards: arms up, then dusting off, then a proud hand towards the clock
    if t > 0:
        hl, hr = mix(hl, up[0], lt), mix(hr, up[1], lt); cl = .05 + .05 * abs(math.sin(f * .8))
        hl, hr = mix(hl, wp(a, (cl, -.27, .88)), ld_), mix(hr, wp(a, (-cl, -.27, .88)), ld_); pd = ss((f - RUN - 5) / 6)
        hl, hr = mix(hl, wp(a, (.24, -.27, 1.02 + .015 * math.sin(f * .4))), pd), mix(hr, wp(a, hip[1]), pd)
    ant = gr * (1 - ss((t + 1) / 4)); hv = math.exp(-((t - 4) / 5) ** 2) if t > -4 else 0
    e = "smile" if f < POINT + 7 else "grin" if f < GRIP - 5 else "smug" if f < GRIP + 2 else "pained" if t < 5 else "shock" if t < 20 else "happy" if f < RUN else "grin"
    hy = key(f, ((POINT - 12, .35), (POINT + 5, -.72), (GRIP - 8, -.72), (GRIP - 1, .22), (FLIP + 2, .22), (FLIP + 9, -.18), (RUN + 2, -.18), (RUN + 9, -.72)))
    a.pose(f, e, armL=hl, armR=hr, look=1 if hy > .3 and e not in ("grin",) else 0, head_yaw=hy, head_nod=.10 * ant - .22 * lt * (1 - ld_), head_tilt=.05 * math.sin(f * .17) * (1 - gr) + .05 * (f > RUN), lean=.16 * ant - .10 * hv, bob=-.085 * ant + .035 * hv + .008 * abs(math.sin(f * .5)) * rb, legs=((.115, -.03, 0), (-.115, .04, 0)))
    if f >= GRIP and t <= 6: grip(a, f, L=pl)
def shot_plaza_far(f):
    """before the flip: people below, one points up at the scaffold"""
    p = ss((f - POINT) / 7); la.at(-.62, -3.5, 78); lc.at(.66, -3.45, -72); lb.at(.04, -3.0, 172)
    la.pose(f, "smile" if f < POINT + 4 else "shock", head_yaw=lerp(-.25, .35, p), head_nod=-.18 * p, look=1)
    lc.pose(f, "happy" if f < POINT + 2 else "grin", armR=mix((-.20, -.06, .60), (-.30, -.20, 1.13 + .02 * math.sin(f * .6)), p), armL=(.12, -.24, .80), head_yaw=.20 * p, head_tilt=.05 * math.sin(f * .3))
    q = wp(lc, (.12, -.24, .84)); PH.r.location = q; PH.r.rotation_euler = (-.5, 0, lc.yaw)
    lb.pose(f, "smile", bob=.025 * abs(math.sin(f * .33)), head_nod=-.14)
def tilt(f, d=0):
    """all heads lean the way the clock runs, with a little overshoot"""
    t = f - TILT - d; return 0 if t <= 0 else -.40 * (ss(t / 6) + .16 * math.exp(-t / 5) * math.sin(t * .75))
def shot_plaza(f):
    tl = tilt(f); bk = ss((f - TOUS) / 7); wob = .02 * math.sin(f * .2)
    a = la.at(-.55, -3.45, 104); hy = lerp(-.58, -1.12, bk); a.pose(f, "confused" if f < TOUS + 3 else "shock" if f < LAUGH else "laugh", bob=.014 * abs(math.sin(f * .6)) * ss((f - LAUGH) / 4), look=0 if bk > .5 else 1, **roll(a, hy, tl * (1 - .35 * bk) + wob), armL=(.19, -.06, .60), armR=mix((-.19, -.05, .58), (-.20, -.20, .84), ss((f - TILT - 3) / 7)))
    # the phone: held up next to the clock, then turned upside down in both hands
    a = lc.at(.58, -3.55, -118); u = ss((f - CUTC - 3) / 9); tn = math.pi * (ss((f - TURN) / 12) + .06 * math.exp(-max(0, f - TURN - 12) / 4) * math.sin(max(0, f - TURN - 12) * .8)); dn = ss((f - TOUS - 1) / 7); c = V((.225 - .03 * dn, -3.80, lerp(.98, 1.12, u) - .22 * dn + .006 * math.sin(f * .3)))
    PH.r.location = c; PH.r.rotation_euler = (.06, -tn, .06); PH.time(HOURS(CUTC)); k = c + V((.02, .035, -.01))
    bk2 = ss((f - TOUS - 2) / 7); hy = lerp(.55, 1.25, bk2); a.pose(f, "skeptical" if f < TURN + 3 else "confused" if f < TOUS + 5 else "grin" if f < LAUGH + 3 else "laugh", bob=.014 * abs(math.sin(f * .6 + 1)) * ss((f - LAUGH - 3) / 4), look=-1 if bk2 < .5 else 0, **roll(a, hy, tilt(f, 1) * (1 - .3 * bk2) - wob), armL=k, armR=(-.19, -.05, .58), lean=.03); grip(a, f, L=k)
    a = lb.at(-.09, -3.10, 178); a.pose(f, "smile", **roll(a, 0, tilt(f, 2)), armL=(.20, -.08, .62), armR=(-.20, -.08, .62), bob=.012 * abs(math.sin(f * .3)))
    # the fitter up there, very pleased
    a = ft.at(FX, FY, FYAW, PZ); wv = .06 * math.sin(f * .55); a.pose(f, "grin" if f < ARROW - 2 else "smug" if f < TOUS else "grin", head_yaw=-.75 + .10 * math.sin(f * .11), armL=wp(a, (.24, -.27, 1.02)), armR=wp(a, (-.20, -.08, .66)) if f < TOUS - 4 else mix(wp(a, (-.20, -.08, .66)), wp(a, (-.33 + wv, .26, 1.16)), ss((f - TOUS + 4) / 6)), head_tilt=.06 * math.sin(f * .2))
def birds(f, s):
    P_ = ((-.25, -4.6, 40), (.40, -4.9, -60), (1.05, -4.3, 200), (-.95, -4.9, 120)) if s == 0 else ((-.92, -2.2, 40), (.86, -2.0, -60), (.30, -1.9, 200), (-.36, -2.0, 120))
    for i, ((r, n), (x, y, w)) in enumerate(zip(PG, P_)):
        r.location = (x, y, 0); r.rotation_euler = (0, 0, D2(w)); pk = max(0, math.sin(f * .16 + i * 1.9)) ** 6; n.rotation_euler = (1.35 * pk, 0, .35 * math.sin(f * .09 + i)); 
    r, n = PG[4]                                                                # the fifth sits on a head and tilts along
    if s == 0: r.parent = None; r.location = (1.30, .02, 4.78 + .08); r.rotation_euler = (0, 0, .5); n.rotation_euler = (0, 0, .4 * math.sin(f * .08))
    else: bpy.context.view_layer.update(); m = la.ch.head.matrix_world; r.location = m @ V((0, .02, RZ * 1.10)); q = tilt(f, 3); r.rotation_euler = (0, tilt(f) * .8, .75); n.rotation_euler = (0, q * 1.3, 0)
CAMS = [(F0, 0, CRANE + 42, (.60, -13.6, 1.50), (.0, 0, 3.66), 38, (.25, -12.9, 1.60), (-.03, 0, 3.60), 38, .4, 4.0, V((-.6, -.2, 3.4)), .0),
        (CRANE, 42, CUTC, (-.20, -8.1, 3.02), (-.30, 0, 3.50), 38, (-.12, -7.35, 3.10), (-.27, 0, 3.52), 38, .2, 4.0, V((-.6, -.2, 3.4)), .0),
        (CUTC, 0, F1, (.10, -8.30, .36), (-.05, 0, 2.10), 38, (-.04, -8.0, .36), (-.05, 0, 2.12), 38, -.5, 5.0, V((0, -2.6, 1.6)), .2)]
KICKS.append((FLIP + 2, .5))
def stage(*on):
    """only these figures are in the picture: the others are hidden and their ink passes switched off"""
    fs = bpy.context.view_layer.freestyle_settings
    for a in (ft, la, lb, lc, ld, le):
        k = a in on; show(k, a)
        for p in ("ch_", "chsh_"):
            l = fs.linesets.get(p + a.ch.name)
            if l: l.show_render = k and not (p == "chsh_" and ld in on and a is not ft)      # small in the wide shot: one ink pass is enough
def anim(f):
    s = 0 if f < CUTC else 1; CLK.set(f); FLAG.pose(f); FLAG2.pose(f + 9)
    if s == 0:
        # one smooth crane move instead of the shared ease
        show(True, *TOWER); shot_flip(f); shot_plaza_far(f); show(False, *ARR.o)
        for a, x, y, w in ((ld, -1.22, -2.3, 150), (le, 1.24, -2.3, -150)): a.at(x, y, w); a.pose(f, "smile", head_nod=-.22, head_yaw=.10 * math.sin(f * .1 + x))
    else:
        shot_plaza(f); show(False, *TOWER)
        ld.hide(); le.hide()
        g = eo((f - ARROW) / 9, 2); show(g > .02, *ARR.o); a0, a1 = D2(60), D2(-44); pu = 1 + .10 * math.sin(max(0, f - ARROW - 9) * .45); ARR.pose(a0, lerp(a0 - .02, a1, max(.02, g)) - D2(4) * (pu - 1) * 10, (.5 + .5 * g) * pu)
    stage(*((ft, la, lb, lc) if s else (ft, la, lb, lc, ld, le) if f < GRIP + 6 else (ft,))); show(s == 1 or f < GRIP + 6, PH.r)
    birds(f, s); cams(f, CAMS)
if __name__ == "__main__":
    for q_ in [q for q in os.environ.get("DROP", "").split(",") if q]: [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith(q_)]
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), len(bpy.data.objects))
    run(anim, soft={FLAG.o, FLAG2.o, *ARR.o})
