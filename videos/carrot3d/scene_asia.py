# Terraced fields in old Central Asia. 112-258 "More than a thousand years ago, farmers in Asia were growing purple ones and yellow ones."
# 112 comes down out of the blue sky (scene_garden ends there); 258 = a mud wall slides past the lens (scene_soup begins behind it).
import os; os.environ["BLIGHT"] = "terrace"
from adobe import *; from adobe import _em, _hull, _cyl, _solid
FARM, PU, YE, WALL = 168, 204, 234, 250; HZ = .15; YR = 0.
sky_("asia", ((0, "#f7dcb0"), (.36, "#ffeccc"), (.46, "#b8e4ff"), (.66, "#4aa6f6"), (1, "#1f7ee8")), ((.40, .40, 1.0), (.62, .33, .9), (.52, .20, .8), (.78, .30, 1.1), (.22, .28, 1.0), (.50, .47, .5)), extra=mountains)
DRY = tn("cr_dry", "#ffffff", tex=tex("cr_dry", (1024, 1024), lambda d, S: soilpaint(d, S, "#e0b070", "#d0a060", "#ecc288"))); o = T.box("gr", (70, 26, .1), (3, 8, -.05), DRY, c="noline"); T.uv_box(o, 1.6)
GR = grassmat("cr_tgr", "#8cc850", ("#9ad65c", "#7cb844", "#a6e06a", "#74ae40")); SM = soilmat(); bpy_ = bpy
# ---------------- terraces climb the slope behind the village: stone edge, green step, crop rows
STO = mk("tsto", "#c89468", shade=(.62, .52, .70)); STN = [mk(f"tst{i}", c, shade=(.62, .52, .70)) for i, c in enumerate(("#d8a87c", "#b88460", "#c89468"))]; CROP = mk("tcrop", "#4fae4a", shade=(.46, .58, .72)); CROP2 = mk("tcrop2", "#e8c84a", shade=(.74, .60, .56))
for k in range(6):
    y0 = 10.0 + 2.5 * k; z1 = .85 + .92 * k; amp = .5 + .1 * k; fr = lambda x, k=k: y0 + amp * math.sin(x * .20 + k * 1.1) + .3 * math.sin(x * .47 + k * 2); xs = [-26 + 1.0 * i for i in range(61)]
    for nm, mat, prof in (("w", STO, lambda x: [(fr(x), z1 - 1.3), (fr(x) + .06, z1)]), ("g", GR, lambda x: [(fr(x) - .04, z1 - .02), (fr(x) - .06, z1 + .07), (fr(x) + .12, z1 + .10), (fr(x) + 4.2, z1 + .10)])):
        bm = bmesh.new(); G = [[bm.verts.new((x, y, z)) for y, z in prof(x)] for x in xs]; [bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1])) for i in range(len(xs) - 1) for j in range(len(G[0]) - 1)]; o = T.mesh_obj(f"te{nm}{k}", bm, mat, "noline"); T.uv_box(o, 2.); _solid(o, .02); _hull(o, .022, taper=0) if nm == "g" else None
    R = random.Random(k); q = 0; P_ = {0: [], 1: [], 2: []}
    x = -22.
    while x < 30: r = R.uniform(.16, .30); b = T.bm_sphere(1, 12, 8); b.transform(Matrix.Translation((x, fr(x) - .02, z1 - R.uniform(.25, .60))) @ Matrix.Diagonal((r * 1.4, .10, r, 1))); P_[R.randrange(3)].append(b); x += R.uniform(.9, 1.7)
    for i, L in P_.items(): _hull(merged(f"ts{k}{i}", L, STN[i], "noline"), .016, taper=0) if L else None
    for j, dy in enumerate((.65, 1.35)):
        L = []; x = -22 + .3 * j
        while x < 30: b = T.bm_sphere(1, 10, 8); s_ = R.uniform(.85, 1.15); b.transform(Matrix.Translation((x, fr(x) + dy, z1 + .20)) @ Matrix.Diagonal((.24 * s_, .16, .20 * s_, 1))); L.append(b); x += .62
        _hull(merged(f"tc{k}{j}", L, CROP2 if (k + j) % 3 == 2 else CROP, "noline"), .014, taper=0)
# ---------------- village, poplars, wall
for i, a in enumerate(((-3.6, 6.4, 8, 2.3, 1.9, MUD, 2.2, 0., 0, 1, 1, True), (-.9, 7.2, 0, 2.2, 1.7, MUD3, 2.2, 0., 1, 1, None, False), (1.55, 6.5, -4, 2.3, 2.0, MUD2, 2.2, 0., 0, 1, -1, False), (4.15, 7.1, 0, 2.3, 1.75, MUD, 2.2, 0., 1, 1, None, True), (6.7, 6.4, -6, 2.4, 1.95, MUD3, 2.2, 0., 0, 1, 1, False), (9.3, 7.0, -8, 2.3, 1.8, MUD2, 2.2, 0., 1, 1, None, False), (-6.4, 7.0, 10, 2.4, 1.8, MUD3, 2.2, 0., 1, 1, None, False))): mudhouse(f"mh{i}", *a[:6], d=a[6], z=a[7], door=a[8], win=a[9], up=a[10], ladder=a[11], col=(TURQD, mk("adred", "#d8583a"), mk("adblu", "#3f7fd0"))[i % 3])
def poplar(n, x, y, h): o = puffball(n, [(0, 0, h * .22, h * .10), (.02, 0, h * .38, h * .125), (-.02, 0, h * .55, h * .12), (.01, 0, h * .72, h * .095), (0, 0, h * .87, h * .06)], TREEM_[len(n) % 2], .020, .8, 18); o.location = (x, y, 0); ic(n + "t", .045 * h * .8, h * .3, (x, y, h * .10), BEAM, None, .012)
TREEM_ = [T.toon("cr_pop%d" % i, "#ffffff", tex=leafpaint("cr_pop%d" % i, c), shadow=(.48, .52, .76)) for i, c in enumerate(("#5fb84a", "#8cc848"))]
for i, (x, y, h) in enumerate(((-5.1, 9.0, 4.4), (-2.3, 9.3, 4.9), (.35, 9.4, 4.4), (2.95, 9.3, 5.0), (5.5, 9.3, 4.5), (8.1, 9.2, 4.8))): poplar("pp" + "x" * (i % 2) + str(i), x, y, h)
for i in range(9): block(f"gw{i}", -7.2 + 2.06 * i, 4.7, 0, 1.92, .26, .52 + .05 * (i % 2), (MUD2, MUD)[i % 2], None, .08, .014)
def jar_(n, x, y, r, h, c): m = mk("jr" + c[1:], c, shade=(.60, .48, .68), gloss=.25); lth(n, [(0, -.02), (r * .60, -.02), (r * .95, h * .35), (r, h * .55), (r * .80, h * .78), (r * .45, h * .90), (r * .52, h), (r * .40, h), (r * .34, h * .90), (0, h * .86)], m, (x, y, 0), .011, None, 36); lth(n + "s", [(r * .97, h * .42), (r * 1.015, h * .46), (r * 1.015, h * .54), (r * .985, h * .58)], mk("jrs", "#fff0c8"), (x, y, 0), .004, None, 36)
for i, (x, y, r, h, c) in enumerate(((-1.35, 4.15, .26, .66, "#d8683a"), (-.85, 4.25, .20, .48, "#2f9ab0"), (2.45, 4.15, .27, .70, "#c85a3a"), (3.05, 4.25, .20, .50, "#e8a03a"), (5.6, 4.15, .26, .66, "#2f9ab0"))): jar_(f"jz{i}", x, y, r, h, c)
# ---------------- the rows of carrots
o = T.box("bed", (17, 4.1, .1), (3., 1.15, -.036), SM, c="noline"); T.uv_box(o, 1.); RY_ = (0., 1.15, 2.25, 3.2)
for j, y in enumerate(RY_): ridge(f"rg{j}", -5.4, 11.4, y, HZ, .66, SM, 3 + j)
PL = []
for j, y in enumerate(RY_):
    for i in range(27 if j < 3 else 22):
        x = -4.9 + .60 * i + .12 * (j % 2); c = "pyp"[(i + j) % 3] if j else ("p" if i % 2 == 0 else "y")
        if j == 0 and (abs(x - 1.10) < .2 or abs(x - 2.90) < .2): continue
        if -1.2 < x < 5.6 or j > 0: e = plant(f"pl{j}_{i}", c, None, .92); r = random.Random(i * 31 + j); e.location = (x, y, HZ + .05 + r.uniform(-.01, .02)); e.rotation_euler = (0, r.uniform(-.06, .06), r.uniform(0, 6)); PL.append((e, r.uniform(0, 6)))
block("fw", 5.25, -1.75, 0, 1.3, .6, 4.2, MUD, None, .10, .02)
BAS = []
def basket(n, x, y, k=1.):
    e = _em(n); e.location = (x, y, 0); e.scale = (k,) * 3; m = mk("wick", "#d8a050", shade=(.62, .50, .62)); lth(n + "b", [(0, -.02), (.22, -.02), (.30, .24), (.32, .25), (.32, .28), (.27, .28), (.20, .06), (0, .06)], m, (0, 0, 0), .010, e, 36)
    for i in range(3): A(e, torus(f"{n}r{i}", .245 + .026 * i, .012, (0, 0, .05 + .075 * i), (0, 0, 0), BEAM, c="noline", seg=40, rs=6), .004)
    return e
BK = basket("bk", 2.02, -.62, 1.05)
for i, (x, y, a, c) in enumerate(((-.10, .02, -.35, "p"), (.10, .04, .30, "y"), (.0, -.08, .05, "p"), (.02, .12, -.12, "y"))): e = plant(f"bkc{i}", c, BK, .72); e.location = (x, y, .46); e.rotation_euler = (.12, a, i * 1.3)
finish_uv()
# ---------------- cast
FA, FB, FC = farmA(), farmB(), farmC(); CA = childA(); HP, HY = plant("hp", "p", None, 1.0), plant("hy", "y", None, 1.0); CLA, CLB = Clods("ca_", 14), Clods("cb_", 14); HA, HB = hole("hoa", 1.10, 0, HZ + .02, .13), hole("hob", 2.90, 0, HZ + .02, .13); SA, SB = stars(6, "aa"), stars(6, "ab"); HOE = _em("hoe"); tubeobj("hoe0", [V((0, 0, -.62)), V((0, 0, .42))], .018, BEAM, .007, HOE); ib("hoe1", .15, .20, .025, (0, -.10, -.62), mk("hoem", "#8a90b0", gloss=.5), .005, .006, HOE)
KS = [(111, (-1.0, -3.9, 1.35), (-1.0, 3.0, 5.2), 44), (124, (-.95, -4.3, 1.55), (-.85, 1.5, 1.45), 44), (142, (-.45, -4.4, 1.55), (-.25, 1.2, 1.12), 44), (166, (.55, -4.1, 1.45), (.66, .9, .98), 43), (190, (1.0, -3.55, 1.25), (1.06, .5, .92), 43), (206, (1.14, -3.40, 1.18), (1.16, .4, .98), 43), (220, (1.75, -3.45, 1.20), (1.80, .4, .94), 43), (236, (2.72, -3.40, 1.18), (2.78, .4, .96), 43), (246, (3.30, -3.35, 1.20), (3.34, .4, .98), 43), (259, (5.3, -3.2, 1.22), (5.3, .4, 1.0), 43)]
KICKS += [(PU + 1, .55), (YE + 1, .55)]
def puller(a, f, t0, x, car, CLO, HO_, S_, face, col):
    """bends over the row from behind, tugs twice, out it comes: held up by its leaves in both hands"""
    y = .50; tug = .045 * (bump(f, t0 - 20, 6) + 1.2 * bump(f, t0 - 9, 5)); dn = fade(f, t0 - 36, t0 - 26) * (1 - fade(f, t0 - 1, t0 + 4)); u = clamp((f - t0 + 1) / 6); up = 1 - (1 - u) ** 3 + .10 * math.sin(math.pi * clamp((f - t0 - 3) / 8)); up = up if f >= t0 - 1 else 0
    c0 = V((x, .0, HZ + .05 + tug)); top = V((x + .37, y - .26, 1.08)); p = c0.lerp(top, up); p.x += .02 * math.sin(f * .25) * up; put(car, p, (.05 * math.sin(f * .21) * up, .05 * up, 1), 1.0); leaves(car).rotation_euler = (0, .05 * math.sin(f * .3), 0)
    gl = p + V((0, .02, .10)); rest = lambda s: V((x + s * .21, y - .04, .60)); hL = rest(1).lerp(gl + V((.030, 0, .012)), max(dn, up)); hR = rest(-1).lerp(gl + V((-.030, 0, -.012)), dn) if f < t0 + 4 else rest(-1).lerp(V((x - .34, y - .10, 1.16 + .04 * math.sin(f * .4))), fade(f, t0 + 3, t0 + 11)); a.at(x, y, 4 * math.sin(f * .07 + x), 0.); lean = .62 * dn - .10 * bump(f, t0 + 3, 6)
    a.pose(f, face, armL=hL, armR=hR, lean=lean, bob=-.10 * dn - .04 * tug / .05 * dn, head_nod=-.20 * dn + .05 * up, head_tilt=.06 * math.sin(f * .13 + x), legs=((.12, .02 + .04 * dn, 0), (-.12, .02 + .04 * dn, 0)), squash=1 + .05 * bump(f, t0 + 3, 4))
    CLO.burst(f, t0 - 1, V((x, -.02, HZ + .03)), .030, .080, .0085, 36, .02, seed=int(x * 7)); show(HO_, fade(f, t0 - 3, t0)); halo(S_, f, t0 + 1, (x + .37, y + .30, 1.35), .34, .56, .075, 14)
def anim(f):
    C.ARM_L = .27; CLA.reset(); CLB.reset(); [show(o, 0) for o in (*SA, *SB)]
    puller(FA, f, PU, 1.10, HP, CLA, HA, SA, pick(f, "smile", (172, "ck_strain"), (PU, "dl_joy"), (222, "tn_glad")), "p"); puller(FB, f, YE, 2.90, HY, CLB, HB, SB, pick(f, "smile", (200, "smile"), (208, "ck_strain"), (YE, "laugh"), (248, "dl_joy")), "y")
    # a third farmer hoes between the back rows, a child waves
    h = f * .16; k = .5 + .5 * math.sin(h); FC.at(-.62, 1.72, 34); hd = lambda p: V((-.62, 1.72, 0)) + Matrix.Rotation(D2(34), 3, "Z") @ V(p); g1, g2 = hd((.10, -.30, .70 + .16 * k)), hd((-.12, -.24, .92 + .20 * k)); dr = (g2 - g1).normalized(); HOE.location = g1 + dr * .12; HOE.rotation_euler = (dr.to_track_quat("Z", "Y") @ Quaternion((0, 0, 1), D2(34))).to_euler(); FC.pose(f, pick(f, "smile", (150, "happy"), (170, "smile")), armL=g1, armR=g2, lean=.22 - .10 * k, head_tilt=.05 * math.sin(f * .1), legs=((.12, -.10, 0), (-.12, .10, 0)))
    CA.at(4.05, .62, -16, 0); w = math.sin(f * .45) * .06; CA.pose(f, pick(f, "gr_awe", (YE + 3, "laugh")), armL=(.40 + w, -.10, 1.12), armR=(-.20, -.06, .58) if f < YE else (-.40 - w, -.10, 1.12), bob=.03 * abs(math.sin(f * .3)) * (f > YE))
    for e, p in PL: leaves(e).rotation_euler = (.03 * math.sin(f * .09 + p), .05 * math.sin(f * .11 + p), 0)
    camk(f, KS, 9 if f > 160 else 14, V((clamp((f - 100) / 40, -1, 3), .2, 1.)))
run2(anim)
