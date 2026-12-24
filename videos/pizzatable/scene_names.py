# "Some say pizza saver. Some say pizza table. In Argentina, people just call it the little thing." - a quick street vox pop.
# Station 1: a caped hero catches the falling box lid over the tiny table. Station 2: a couple dines AT the tiny table. Station 3: a corner of Buenos Aires.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _cyl, _add, _tor

# ================================================================ timing (TIMING.md)
F0, F1 = 694, 862               # on screen 698-858
LAND = 706                      # "say" 706: hero touches down, the landing shakes the lid loose
TIP, CATCH = 711, 722           # the lid falls ... "saver" 724: caught
CUT1 = 738                      # "Some" 740
SIT0, BUMP = 747, 755           # "pizza" 755: bottoms on the stools, the knees lift the table
CLINK = 763                     # "table" 764
CUT2 = 779                      # "In" 780
PLUCK, UPT = 817, 836           # he picks the table out of the pizza ("call" 824)
PINCH = 840                     # "little" 842: everybody pinches
SHRUG = 846                     # "thing" 847
BITE = 855                      # all eat
def key(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def A(root, o, ol=.007): o.parent = root; _hull(o, ol, taper=0.0) if ol else None; return o
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def sf(n, c, sh=(.62, .56, .78), **k): return soft("nm_" + n, c, shade=sh, lo=0., hi=1.2, **k)
def tt(n, c, **k): return T.toon("nm_" + n, c, **k)
def show(objs, on):
    for o in objs: o.hide_render = not on
def grab(fn, *a, **k):
    """everything fn creates"""
    q = set(bpy.data.objects); r = fn(*a, **k); return r, [o for o in bpy.data.objects if o not in q]

# ================================================================ set: sunny street (stations 1 and 2) and Buenos Aires (station 3)
S2 = V((9.0, 0, 0)); S3 = V((0, -60, 0))
PAVE = T.toon("nm_pave", "#ffffff", tex=P.tiles("nm_pave", "#f0d2a2", "#c79f78", 5, bond=.5, seed=6), shadow=(.60, .54, .78))
COB = T.toon("nm_cob", "#ffffff", tex=P.tiles("nm_cob", "#d8c3b0", "#9a8478", 7, bond=.5, seed=17, jit=12), shadow=(.58, .54, .78))
RED, YEL, GRN, BLU, WHT = sf("red", "#e8432f"), sf("yel", "#ffc42e"), sf("grn", "#3fae6a"), sf("blu", "#3f8fe0"), sf("wht", "#fffaf0", (.78, .76, .92))
VELV = sf("velv", "#c8264a", (.60, .40, .60), gloss=.3); MARB = sf("marb", "#fff4e0", (.74, .70, .90)); INKT = T.flat("limb_ink", INK)
def street():
    g = T.box("nm_ground", (44, 22, .1), (6, .3, -.05), PAVE); T.uv_box(g, 1.5); T.box("nm_far", (240, 200, .1), (0, 105, -.12), tc("#86c25a"), c=FAR)
    for x, w, h, k in ((-10.6, 4.4, 5.0, 3), (-6.2, 4.6, 4.9, 0), (2.1, 3.6, 4.8, 10), (5.7, 2.6, 5.6, 2), (11.2, 4.4, 4.9, 7), (15.6, 4.4, 5.6, 12)):
        for o in grab(building, x, x + w, h, +1, k)[1]: o.location.y += 4.6
    for i, (hx, hy, rx, rz, col) in enumerate(((-8, 60, 26, 7, "#7fc08a"), (22, 66, 34, 9, "#8fc3b4"))): T.ell(f"nmhill{i}", (rx, 9, rz), (hx, hy, 0), tc(col), c=FAR, seg=40, rings=18)
    for i, (tx, ty) in enumerate(((-.9, 7.2), (1.2, 9.4), (8.9, 7.6), (10.6, 9.6))): tree(f"nmtr{i}", tx, ty, 2.5, c=FAR, r=.95, seed=i + 2)
    for i, a in enumerate(((-26, 60, 24, 5), (4, 66, 30, 6), (34, 60, 26, 6), (60, 60, 24, 6), (-55, 60, 28, 7))): cloud(f"nmcl{i}", *a, 320 + i)
    for i, (x0, x1, y0, z) in enumerate(((-4.2, 4.6, -.7, 3.0), (4.6, 13.4, -.7, 3.0))):          # bunting
        for q in range(21):
            u = q / 20; o = T.cyl(f"nmbn{i}{q}", .17, .02, (lerp(x0, x1, u), y0 + 2.2, z + .5 - 1.0 * 4 * u * (1 - u) * .42), (RED, YEL, GRN, WHT, BLU)[q % 5], c=FAR, seg=3, rot=(math.pi / 2, math.pi, 0))
def pizza_slice(n, r=.26, bitten=False, m=None):
    """slice lying flat, tip at the origin pointing to -y, crust at +y"""
    root = _em(n); a = .40; pts = [(r * math.sin(t), r * math.cos(t)) for t in [-a + 2 * a * i / 10 for i in range(11)]]; tip = [(0, 0)]
    if bitten: q = r * .42; tip = [(q * math.sin(a), q * math.cos(a)), (q * .22, q * 1.12), (0, q * .90), (-q * .22, q * 1.12), (-q * math.sin(a), q * math.cos(a))]
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, 0)) for x, y in pts + tip]); e = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v.co, "z", r * .075) for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(root, T.mesh_obj(n + "_c", bm, CHEESE, "noline", smooth=False), .009)
    for i, (p, q) in enumerate(zip(pts, pts[1:])): A(root, rod(f"{n}_r{i}", V((*p, r * .06)), V((*q, r * .06)), r * .10, CRUST, c="noline"), .008)
    for i, (x, y) in enumerate(((-.10, .78), (.13, .66), (0, .50)) if bitten else ((-.10, .78), (.12, .60), (0, .34))): A(root, _cyl(f"{n}_p{i}", r * .115, r * .05, (x * r, y * r, r * .09), PEPP), .004)
    return root
def stall_(n, x, y, cols, seed):
    """pizza stall: counter with a scalloped striped awning, whole pizzas on show, a tower of boxes and a giant slice as its sign"""
    R = _em(n); a, b = cols; W_ = 2.5; rr = random.Random(seed)
    A(R, box(n + "c", W_, .75, .86, (0, 0, .43), a), .012); A(R, box(n + "t", W_ + .16, .92, .07, (0, 0, .89), WOODP), .010)
    for i in range(6): A(R, box(f"{n}s{i}", W_ / 12, .02, .80, (-W_ / 2 + W_ / 6 * (i + .5), -.385, .42), WHT), 0)
    for sx in (-1, 1): A(R, rod(f"{n}p{sx}", V((sx * W_ * .49, -.36, .9)), V((sx * W_ * .49, -.36, 2.12)), .030, WHT, c="noline"), .007); A(R, rod(f"{n}q{sx}", V((sx * W_ * .49, .36, 0)), V((sx * W_ * .49, .36, 2.5)), .030, WHT, c="noline"), .007)
    k = 10
    for i in range(k):
        w = (W_ + .3) / k; m = b if i % 2 else WHT; o = box(f"{n}a{i}", w, 1.10, .03, (-(W_ + .3) / 2 + w * (i + .5), -.06, 2.30), m); o.rotation_euler = (.38, 0, 0); A(R, o, .008)
        A(R, _cyl(f"{n}v{i}", w / 2, .025, (-(W_ + .3) / 2 + w * (i + .5), -.575, 2.09), m, (math.pi / 2, 0, 0)), .008)
    for i, xx in enumerate((-.78, .02)):
        A(R, lathe(f"{n}st{i}", [(0, 0), (.20, 0), (.05, .03), (.05, .14), (0, .14)], CHROME, "noline", 20), .006).location = (xx, -.10, .925); q = pizza(f"{n}pz{i}", .34, seed=seed + i, ol=.006); q.parent = R; q.location = (xx, -.12, 1.08); q.rotation_euler = (.34, 0, 0)
    for i in range(6): A(R, box(f"{n}bx{i}", .46, .46, .075, (.86 + rr.uniform(-.02, .02), 0, .965 + i * .08), (CARD, CARDIN)[i % 2]), .008).rotation_euler = (0, 0, rr.uniform(-.1, .1))
    s = pizza_slice(n + "sg", .72); s.parent = R; s.location = (0, -.30, 2.50); s.rotation_euler = (math.pi / 2, 0, 0); R.location = (x, y, 0); return R
def rope(n, c, r=.95):
    """museum posts with a velvet rope behind the plinth"""
    P_ = [c + V((r * math.cos(D2(a)), r * .72 * math.sin(D2(a)), 0)) for a in (168, 118, 62, 12)]
    for i, p in enumerate(P_):
        o = lathe(f"{n}p{i}", [(0, .80), (.030, .79), (.045, .75), (.030, .71), (.020, .69), (.020, .05), (.11, .03), (.12, 0), (0, 0)], GOLD, "noline", 24, True); o.location = p; _hull(o, .007, taper=0.0)
    for i, (a, b) in enumerate(zip(P_, P_[1:])):
        q = [a.lerp(b, u / 10) + V((0, 0, .68 - .18 * 4 * (u / 10) * (1 - u / 10))) for u in range(11)]
        for j, (c0, c1) in enumerate(zip(q, q[1:])): _hull(rod(f"{n}r{i}{j}", c0, c1, .022, VELV, c="noline"), .006, taper=0.0)
_, SET1 = grab(lambda: (street(), stall_("sA", -2.05, 1.9, (RED, RED), 3), stall_("sB", 2.05, 1.7, (GRN, GRN), 5), stall_("sC", S2.x - 2.0, 1.8, (BLU, BLU), 7), stall_("sD", S2.x + 2.15, 1.8, (YEL, RED), 9), rope("ra", V((.0, -1.35, 0)), 1.35)))
P1 = V((.10, -1.75, 0)); PH = .55                        # plinth of station 1
def plinth(n, c, w, h):
    R = _em(n); R.location = c; A(R, box(n + "0", w * 1.06, w * 1.06, .08, (0, 0, .04), MARB, .012), .009); A(R, box(n + "1", w * .86, w * .86, h - .15, (0, 0, h / 2 - .005), MARB), .009); A(R, box(n + "2", w, w, .08, (0, 0, h - .04), MARB, .012), .009)
    A(R, box(n + "3", w * .5, .02, h * .32, (0, -w * .435, h * .5), GOLD, .004), .006); return R
class Slab:
    """floppy sheet reshaped every frame, with its own ink sheet behind it"""
    def __init__(s, n, mat, nu=14, nv=16):
        s.o = []; s.uv = []
        for k, (m, e) in enumerate(((mat, 0), (INKT, .035))):
            bm = bmesh.new(); g = [[bm.verts.new((i, j, 0)) for i in range(nu + 1)] for j in range(nv + 1)]
            for j in range(nv):
                for i in range(nu): bm.faces.new((g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]))
            s.o.append(T.mesh_obj(f"{n}{k}", bm, m, "noline")); s.uv.append(np.array([(-e + (1 + 2 * e) * i / nu, -e * (k > 0) * .2 + (1 + e * 1.2) * j / nv) for j in range(nv + 1) for i in range(nu + 1)]))
        s.o[1].visible_shadow = False
    def shape(s, fn, off):
        for o, uv, d in zip(s.o, s.uv, (V((0, 0, 0)), V(off))): o.data.vertices.foreach_set("co", (fn(uv[:, 0], uv[:, 1]) + np.array(d)).astype("f4").ravel()); o.data.update()
def mic(n):
    """reporter's boom: fluffy microphone, root in the middle of the fluff, pole along +x"""
    R = _em(n); A(R, lathe(n + "f", [(.085 * math.sin(math.pi * i / 14) ** .8, -.15 * math.cos(math.pi * i / 14)) for i in range(15)], sf("fluff", "#5b5f78", (.6, .58, .8)), "noline", 26, True), .009).rotation_euler = (0, math.pi / 2, 0)
    A(R, _cyl(n + "r", .045, .05, (.16, 0, 0), RED, (0, math.pi / 2, 0)), .007); A(R, rod(n + "p", V((.16, 0, 0)), V((3.0, 0, 0)), .016, INKT, c="noline"), 0); return R

# ---------------------------------------------------------------- station 1: plinth, box, hero
def st1():
    global PLN1, BX, BZ, TT1, HERO, CAPE, COOK, FANS
    PLN1 = plinth("pl1", P1, .92, PH); BX = PizzaBox("bx", 1.2); BX.root.location = P1 + V((0, 0, PH)); BX.root.rotation_euler = (0, 0, -math.pi / 2); BX.root.scale = (.66,) * 3
    BZ = pizza("bxp", .52, seed=4); BZ.location = P1 + V((0, 0, PH + .014)); BZ.scale = (.66,) * 3
    TT1 = tiny_table("tt1", ol=.018); TT1.scale = (.40,) * 3; TT1.location = P1 + V((-.03, 0, PH + .050))
    HERO = local("hr", "#3f7fe8", "#2b2430", 7); fr = _tor(HERO.ch); CAPE = Slab("cape", sf("cape", "#e8322f", (.60, .40, .58)))
    e = _cyl("hr_em", .062, .012, (0, fr(0, .02) - .010, .02), YEL, (math.pi / 2, 0, 0)); e.parent = HERO.ch.torso; _hull(e, .005, taper=0.0)
    for i, (w, h, x, z) in enumerate(((.074, .016, 0, .043), (.012, .046, -.024, .014), (.012, .046, .024, .014), (.012, .046, 0, .014))): b = box(f"hr_e{i}", w, .008, h, (x, fr(0, .02) - .020, z), _w := T.flat("nm_white", "#ffffff", 1.0)); b.parent = HERO.ch.torso
    k = patch("hr_col", [(-.095, .095, .172), (-.085, .085, .140), (-.02, .02, .112)], fr, .012, sf("cape", "#e8322f")); k.parent = HERO.ch.torso; _hull(k, .005, taper=0.0)
    COOK = pizzaiolo("ck", 2); FANS = [local("fa", "#ff8fb8", "#8a4a26", 4), local("fb", "#ffb52e", "#3a2a30", 9)]
_, G1 = grab(st1); PF = puffs(12); STARS = [star(f"st{i}", c) for i, c in enumerate(("#fff3a0", "#ffffff", "#ffd84a", "#ffffff"))]
[_hull(s, .05, taper=0.0) if False else None for s in STARS]

# ---------------------------------------------------------------- station 2: dais, the tiny table laid for two
DH = .42; TS = .56; C2 = S2 + V((0, -1.75, 0)); STX = .50; SEAT = .20
def glass_(n, col):
    R = _em(n); A(R, lathe(n + "g", [(0, 0), (.040, 0), (.054, .125), (.050, .125), (.046, .112), (0, .112)], sf("j" + col[1:], col, gloss=.6), "noline", 24, True), .006); A(R, rod(n + "s", V((.01, 0, .10)), V((.05, 0, .21)), .007, WHT, c="noline"), .003); return R
def fork_(n):
    R = _em(n); A(R, rod(n + "h", V((0, 0, -.07)), V((0, 0, .10)), .008, CHROME, c="noline"), .004); A(R, box(n + "b", .046, .012, .016, (0, 0, .10), CHROME), .004); [A(R, rod(f"{n}t{i}", V((x, 0, .10)), V((x, 0, .165)), .006, CHROME, c="noline"), .003) for i, x in enumerate((-.019, 0, .019))]; return R
def st2():
    global TT2, HE, SHE, GL, FK, FLAME, CAND, DISH, STO
    o = lathe("dais", [(0, DH), (1.0, DH), (1.03, DH - .02), (1.03, DH - .07), (.97, DH - .09), (.97, .08), (1.05, .06), (1.05, 0), (0, 0)], MARB, "noline", 64); o.location = C2; _hull(o, .010, taper=0.0); o = lathe('daisg', [(.985, .25), (.995, .25), (.995, .19), (.985, .19)], GOLD, 'noline', 64); o.location = C2; _hull(o, .006, taper=0.0); o = lathe("daisr", [(0, .004), (.90, .004), (.92, -.004), (0, -.004)], VELV, "noline", 56); o.location = C2 + V((0, 0, DH + .003))
    TT2 = tiny_table("tt2", ol=.016); STO = []
    for i, s in enumerate((-1, 1)):
        R = _em(f"sto{i}"); A(R, _cyl(f"stt{i}", .15, .045, (0, 0, SEAT - .022), RED if i else YEL), .008); [A(R, rod(f"stl{i}{q}", V((.10 * math.cos(q * 2.1 + .5), .10 * math.sin(q * 2.1 + .5), SEAT - .04)), V((.13 * math.cos(q * 2.1 + .5), .13 * math.sin(q * 2.1 + .5), 0)), .014, WOODP, c="noline"), .005) for q in range(3)]; R.location = C2 + V((s * STX, .04, DH)); STO.append(R)
    CAND = _em("cand"); A(CAND, lathe("cb", [(0, 0), (.055, 0), (.062, .014), (.024, .020), (.024, .035), (0, .035)], GOLD, "noline", 26, True), .005); A(CAND, _cyl("cw", .017, .13, (0, 0, .095), RED), .005); FLAME = _em("flm"); FLAME.parent = CAND; FLAME.location = (0, 0, .165)
    a = lathe("fl0", [(0, 0), (.017, .014), (.021, .030), (.012, .058), (0, .086)], T.flat("nm_fl", "#ff9a1f", 1.3), "noline", 18, True); a.parent = FLAME; _hull(a, .004, taper=0.0); a = lathe("fl1", [(0, .004), (.009, .016), (.006, .036), (0, .052)], T.flat("nm_fl2", "#fff2a0", 1.5), "noline", 14, True); a.parent = FLAME; a.location = (0, -.016, 0)
    DISH = _em("dish"); q = pizza("dpz", .125, pepperoni=5, basil=3, olives=0, seed=6, ol=.005); q.parent = DISH; q.location = (0, 0, .004)
    HE = local("he", "#2f9d8a", "#5a3420", 5); SHE = local("she", "#ff7a45", "#7a2f1e", 11)
    for a in (HE, SHE):
        fr = _tor(a.ch); o = patch(a.ch.name + "_nap", [(-.072, .072, .165), (-.084, .084, .11), (-.070, .070, .04), (-.036, .036, -.02), (-.004, .004, -.055)], fr, .012, WHT, n=12); o.parent = a.ch.torso; _hull(o, .005, taper=0.0)
    GL = [glass_("gl0", "#ff4f5f"), glass_("gl1", "#ff4f5f")]; FK = [fork_("fk0"), fork_("fk1")]
_, G2 = grab(st2)

# ---------------------------------------------------------------- station 3: a corner of Buenos Aires
def ba():
    global MATE
    g = T.box("ba_gr", (30, 22, .1), (0, -60 + 5, -.05), COB); T.uv_box(g, 1.4); T.box("ba_far", (90, 30, .1), (0, -30, -.12), tc("#86c25a"), c=FAR); x = -8.3
    for i, (w, h, c, t, sh) in enumerate(((3.0, 4.6, "#f2c22e", "#2f6fd0", "#2f6fd0"), (2.7, 5.4, "#e2483a", "#ffe9b0", "#2f9d6a"), (2.6, 4.4, "#2f8fe0", "#ffcf3a", "#ffcf3a"), (2.8, 5.2, "#ffb52e", "#2f9d6a", "#d8432f"), (2.6, 4.3, "#35b07a", "#fff0c8", "#e2483a"), (3.0, 5.3, "#e45a9a", "#ffe9b0", "#2f6fd0"))):
        h -= .7; x += 1.9 if i == 3 else 0; y = -60 + 7.0; xm = x + w / 2; M_ = T.toon(f"ba_w{i}", "#ffffff", tex=P.planks(f"ba_w{i}", c, "#5a4038", 10, size=512, knots=False, nails=False, grain=.4), shadow=(.56, .50, .78)); o = T.box(f"ba_h{i}", (w, 3, h), (xm, y + 1.5, h / 2), M_); T.uv_box(o, 1.5)
        tr = tt(f"tr{t[1:]}", t); shm = tt(f"tr{sh[1:]}", sh); dk = tt("dk", "#3a3f6a"); T.box(f"ba_c{i}", (w + .12, .34, .18), (xm, y - .06, h), tr); T.box(f"ba_s{i}", (w, .12, .12), (xm, y - .05, 2.35), tr)
        T.box(f"ba_d{i}", (.86, .08, 1.95), (x + .72, y - .03, .98), tr); T.box(f"ba_e{i}", (.66, .10, 1.78), (x + .72, y - .05, .90), shm)
        for j, (wx, wz) in enumerate(((x + w - .80, 1.35), (x + .75, 3.35), (x + w - .75, 3.35))):
            T.box(f"ba_wf{i}{j}", (.78, .08, 1.12), (wx, y - .03, wz), tr); T.box(f"ba_wg{i}{j}", (.58, .10, .92), (wx, y - .045, wz), dk); T.box(f"ba_wm{i}{j}", (.04, .12, .92), (wx, y - .05, wz), tr)
            for s in (-1, 1): T.box(f"ba_sh{i}{j}{s}", (.30, .06, 1.08), (wx + s * .55, y - .07, wz), shm)
            T.box(f"ba_fb{i}{j}", (.80, .24, .16), (wx, y - .18, wz - .66), tr)
            for q in range(5): T.ell(f"ba_fl{i}{j}{q}", (.10, .09, .10), (wx - .32 + .16 * q, y - .20, wz - .54), tt("lf", "#4fae4a") if q % 2 else tt("f" + str((i + j) % 3), ("#ff5f7a", "#ffffff", "#ffd23f")[(i + j) % 3]), c=W, seg=10, rings=6)
        if i % 2:                                        # iron balcony
            T.box(f"ba_b{i}", (w - .3, .55, .08), (xm, y - .28, 2.62), tr); T.box(f"ba_br{i}", (w - .3, .04, .05), (xm, y - .54, 3.18), dk)
            for q in range(9): T.box(f"ba_bb{i}{q}", (.03, .03, .54), (xm - w / 2 + .2 + (w - .4) * q / 8, y - .54, 2.90), dk)
        x += w
    JAC = [T.toon(f"nm_jac{i}", c, shadow=(.60, .52, .84), soft=.12, ao=False) for i, c in enumerate(("#a86be8", "#8f55d8", "#c08af2"))]
    for i, (tx, ty, h, r) in enumerate(((.75, 8.6, 2.0, 1.15), (-2.55, 4.6, 2.2, .9), (3.0, 4.8, 2.3, .9))):
        _, L = grab(tree, f"jac{i}", tx, -60 + ty, h, FAR, r, i + 4)
        for q, o in enumerate(L):
            if "_c" in o.name: o.data.materials[0] = JAC[q % 3]
            elif "_g" not in o.name: o.data.materials[0] = tt("bark", "#8a5a3c")
    rr = random.Random(3); bm = bmesh.new()
    for _ in range(90): a, bx_, by = rr.uniform(0, 6), rr.uniform(-3.4, 3.6), rr.uniform(-.6, 3.2); bm.faces.new([bm.verts.new((bx_ + .035 * math.cos(a + q * 2.1), -60 + by, .006) if q < 1 else (bx_ + .035 * math.cos(a + q * 2.1), -60 + by + .035 * math.sin(a + q * 2.1), .006)) for q in range(3)])
    T.mesh_obj("ba_pet", bm, tt("pet", "#b070ec"), "noline", smooth=False)
    for i in range(23): u = i / 22; T.cyl(f"ba_bn{i}", .16, .02, (-4 + 8 * u, -60 + 4.2, 3.75 - 1.5 * u * (1 - u)), (tt("sky", "#7cc4f2"), WHT)[i % 2], c=FAR, seg=3, rot=(math.pi / 2, math.pi, 0))
    for sx in (-1, 1):                                   # a second cafe table and pot plants behind them
        planter(f"ba_p{sx}", sx * 1.6, -60 + 2.4, c=FAR, flowers=("#ff5f7a", "#ffd23f")[sx > 0], r=.30)
    for i, a in enumerate(((-20, 10, 26, 5), (12, 14, 32, 6), (34, 10, 24, 6))): cloud(f"bacl{i}", *a, 330 + i)
TH = .66
def st3():
    global AG, FR3, TT3, BP, SL, FING
    ba(); c = S3; R = _em("caf"); R.location = c; bm = bmesh.new(); N = 72; rows = []       # checkered cloth hanging in folds
    prof = [(.0, 0), (.15, 0), (.30, 0), (.45, 0), (.575, 0), (.60, -.02), (.61, -.10), (.63, -.20), (.65, -.30)]
    for i in range(N): t = math.tau * i / N; rows.append([bm.verts.new((r * (1 + (.045 * math.sin(9 * t) if z < -.05 else 0) * min(1, -z / .2)) * math.cos(t), r * (1 + (.045 * math.sin(9 * t) if z < -.05 else 0) * min(1, -z / .2)) * math.sin(t), TH + z)) for r, z in prof])
    for i in range(N):
        for q in range(len(prof) - 1):
            f = bm.faces.new((rows[i][q], rows[(i + 1) % N][q], rows[(i + 1) % N][q + 1], rows[i][q + 1])); f.material_index = (i // 3 + q) % 2
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("cloth3", bm, [RED, WHT], "noline"); A(R, o, .009)
    A(R, _cyl("leg3", .05, TH, (0, 0, TH / 2), WOODP), .008); A(R, _cyl("foot3", .28, .05, (0, 0, .025), WOODP), .008)
    pn = lathe("pan3", [(0, 0), (.40, 0), (.44, .03), (.42, .03), (.39, .014), (0, .014)], CHROME, "noline", 48); A(R, pn, .007).location = (0, -.04, TH); BP = pizza("pz3", .37, seed=8); BP.location = c + V((0, -.04, TH + .012))
    TT3 = tiny_table("tt3", ol=.018); AG = argentine("ag3", 5); FR3 = [local("f1", "#ff8a3d", "#6a4528", 3), local("f2", "#4fb86a", "#d9d4e2", 8)]
    for i, (x, y, yaw) in enumerate(SP):                  # chairs (the inventor stands)
        if i == 0: continue
        Q = _em(f"ch{i}"); A(Q, box(f"ch{i}s", .36, .34, .045, (0, 0, .42), BLU if i else YEL, .01), .008); [A(Q, rod(f"ch{i}l{q}", V((a * .15, b * .14, .41)), V((a * .17, b * .16, 0)), .017, WOODP, c="noline"), .006) for q, (a, b) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1)))]
        [A(Q, rod(f"ch{i}b{a}", V((a * .16, .15, .42)), V((a * .17, .22, .92)), .017, WOODP, c="noline"), .006) for a in (-1, 1)]; [A(Q, box(f"ch{i}r{z}", .36, .025, .07, (0, .13 + .14 * (z - .42), z), BLU if i else YEL), .007) for z in (.66, .84)]
        Q.location = c + V((x, y, 0)); Q.rotation_euler = (0, 0, D2(yaw))
    SL = [(pizza_slice(f"sl{i}", .27), pizza_slice(f"sb{i}", .27, True)) for i in range(3)]
    FING = [(_em(f"fg{i}"), [], []) for i in range(3)]        # thumb and finger: two ink strokes on the dot hand, tips in local +z
    for i, (R_, a, b) in enumerate(FING):
        for s, L in ((-1, a), (1, b)):
            H = _em(f"fgh{i}{s}"); H.parent = R_; L.append(H); p = [V((s * x, 0, z)) for x, z in ((.012, .0), (.052, .030), (.060, .070), (.034, .110), (.016, .126))]
            for q, (c0, c1) in enumerate(zip(p, p[1:])): rod(f"fg{i}{s}{q}", c0, c1, .0165, INKT, c="noline").parent = H
            for q, c0 in enumerate(p[1:]): e = T.ell(f"fj{i}{s}{q}", (.0165,) * 3, c0, INKT, c="noline", seg=10, rings=6); e.parent = H
SP = [(.03, .62, 0), (-.59, .10, 20), (.59, .10, -20)]
_, G3 = grab(st3); MIC = mic("mic")

# ================================================================ motion
def cape(a, f, fly):
    """hangs from the shoulders, blows to the back left"""
    t = a.ch.torso.matrix_basis; base = V((a.x, a.y, a.z)); Rz = Matrix.Rotation(a.yaw, 3, "Z")
    def fn(u, v):
        v = np.maximum(v, 0); s = u - .5; w = .20 + .62 * v ** .8; L = .80; x = s * w - v ** 1.5 * (.26 + .05 * math.sin(f * .21)) + .045 * v * np.sin(f * .42 - v * 6); y = .105 + .035 * np.cos(s * 3) + v * .10 + .055 * v * np.sin(s * 11 + f * .33 - v * 3); z = .97 - L * v * (1 - .16 * v) + .03 * v * np.sin(f * .42 + s * 5)
        if fly > 0: z = z + fly * v * .75; y = y + fly * v * .18; x = x - fly * v * .14
        z = z + t.translation.z - C.TOR_C; p = np.stack([x, y, z], 1); return p @ np.array(Rz).T + np.array(base)
    CAPE.shape(fn, (0, .012, 0))
def boom(p, a=-.42, yaw=.35): MIC.location = p; MIC.rotation_euler = (0, a, yaw)
def anim1(f):
    # hero drops in from the upper left, lands, lunges and catches the lid
    H0 = V((-.56, -1.62, 0)); u = max(0, min(1, (f - (LAND - 11)) / 11)); hz = .85 * (1 - u ** 1.7); fly = ss(hz / .5); x = lerp(-.76, H0.x, u); y = H0.y
    land = f - LAND; sq = 1 - .22 * math.exp(-max(0, land) / 3.2) * math.cos(max(0, land) * .75) * (land >= 0); dn = -.16 * math.exp(-((land - 2) / 3) ** 2) * (land >= 0)
    deg = key(f, (LAND, 101), (LAND + 2, 97), (TIP, 100), (CATCH, 39)) if f < TIP else 100 - 61 * min(1, (f - TIP) / (CATCH - TIP)) ** 2.0
    if f > CATCH: deg = 39 + 2.0 * (1 - math.exp(-(f - CATCH) / 2)) - 5 * math.exp(-(f - CATCH) / 2.5) * math.sin((f - CATCH) * 1.0) * .6
    BX.lid(deg, sag=key(f, (TIP, .15), (CATCH, .55), (CATCH + 5, .35)) * .9, wet=False); k = .66; w = 1.2 * k; r = D2(deg); edge = P1 + V((w / 2 - w * math.cos(r), 0, PH + .17 * k + w * math.sin(r)))
    lunge = ss((f - TIP - 3) / 7); HERO.at(x, y, key(f, (F0, 30), (LAND, 22), (TIP, 26), (TIP + 6, 40), (CATCH + 2, 34), (CATCH + 8, 12)), hz)
    grip = edge + V((-.005, -.05, -.030)); rest = W3(HERO, (.23, -.12, .62)); hr = key(f, (TIP + 1, rest), (CATCH - 1, grip)) if f < CATCH else grip
    if f < LAND: hr = W3(HERO, (.25, -.12, 1.18))
    elif f < TIP + 1: hr = key(f, (LAND, W3(HERO, (.25, -.12, 1.18))), (LAND + 5, rest))
    hip = W3(HERO, (-.185, -.09, .72)); hl = key(f, (F0, W3(HERO, (-.24, .10, .50))), (LAND, W3(HERO, (-.30, -.05, .56))), (LAND + 5, hip)) if f < CATCH else hip
    ex = "grin" if f < LAND else "strain" if False else "smug" if f < TIP + 2 else "shock" if f < CATCH - 1 else "pained" if f < CATCH + 3 else "grin"
    leg = ((.10, -.06, 0), (-.16, .02, 0)) if f >= LAND else tuple(V((.10 * s, -.02, 0)).lerp(V((.12 * s, .16 - .22 * (s > 0), .16 if s > 0 else .02)), fly) for s in (1, -1)); hs = max(0, math.sin((f - CATCH - 5) * .22)) * .008
    HERO.pose(f, ex, armL=hr, armR=hl, legs=leg, bob=dn + hs, squash=max(.8, sq), lean=key(f, (F0, .30), (LAND, .12), (LAND + 6, 0), (CATCH, .06), (CATCH + 6, -.03)), head_yaw=key(f, (F0, .1), (TIP, .1), (TIP + 4, .45), (CATCH + 3, .35), (CATCH + 8, 0)), head_nod=key(f, (F0, 0), (LAND + 2, .10), (LAND + 6, -.08), (CATCH, -.10), (CATCH + 8, -.10)), head_tilt=key(f, (CATCH + 2, 0), (CATCH + 9, -.10)), nb=f < CATCH + 6, poles={"L": V((.2, -.1, -.4)), "R": V((-.5, .15, -.05))}, look=1 if TIP < f < CATCH + 4 else 0)
    cape(HERO, f, fly * .9 + .35 * math.exp(-max(0, land) / 5) * (land >= 0))
    pose_puffs(PF, V((H0.x, H0.y - .02, .07)), .42, (f - LAND) / 14)
    for i, s in enumerate(STARS):                          # gleam on the saved table, sparks where hand meets lid
        q = (f - CATCH - (0, 1, 4, 7)[i]) / 9; c = (edge + V((-.12, -.14, .10)), edge + V((.13, -.14, .15)), V(TT1.location) + V((-.15, -.20, .20)), V(TT1.location) + V((.10, -.20, .12)))[i]; g = max(0, math.sin(math.pi * q)) * (0 < q < 1) * (.085, .06, .085, .05)[i]; s.location = c; s.scale = (g, g, g); s.rotation_euler = (0, q * .8, 0)
    # the pizza man and two passers-by behind
    ch = f > CATCH + 1; COOK.at(.62, .10, -10); cl = abs(math.sin(f * .55)) * .10
    COOK.pose(f, "smile" if f < LAND + 2 else "shock" if f < CATCH + 2 else "laugh", armL=(.30, -.10, lerp(.62, 1.20, ss((f - LAND) / 5)) + .04 * ch * math.sin(f * .7)), armR=(-.30, -.10, lerp(.62, 1.20, ss((f - LAND) / 5)) - .04 * ch * math.sin(f * .7)), bob=.05 * ch * abs(math.sin(f * .35)))
    for i, a in enumerate(FANS):
        a.at((-1.25, -.10)[i], (.35, .75)[i], (20, 4)[i]); z = .86 + .02 * i; a.pose(f, "smile" if f < LAND else "shock" if f < CATCH + 2 else "happy", armL=(.03 + cl * ch, -.24, z), armR=(-.03 - cl * ch, -.24, z), bob=.04 * ch * abs(math.sin(f * .35 + 1 + i)))
    boom(V((-.10 + .02 * math.sin(f * .13), -1.95, key(f, (F0, 2.15), (LAND + 6, 2.02), (CATCH + 2, 1.98), (CATCH + 9, 1.72)) + .012 * math.sin(f * .2))), -.62, .25)
def anim2(f):
    T0 = C2 + V((0, -.02, DH)); hop = .055 * abs(math.sin((f - BUMP) * .62)) * math.exp(-(f - BUMP) / 4) if f > BUMP else 0; tl = .10 * math.sin((f - BUMP) * .9) * math.exp(-(f - BUMP) / 4) if f > BUMP else 0
    lift = .030 * ss((f - BUMP + 1) / 3) * 0; TT2.location = T0 + V((0, 0, hop + lift)); TT2.scale = (TS,) * 3; TT2.rotation_euler = (0, tl, .5); top = TT2.location + V((0, 0, .52 * TS)); M_ = Euler((0, tl, 0)).to_matrix()
    CAND.location = top + M_ @ V((0, .13, 0)); CAND.rotation_euler = (0, tl * 1.5, 0); DISH.location = top + M_ @ V((0, -.07, .002)); DISH.rotation_euler = (0, tl, 0); fl = 1 + .14 * math.sin(f * 1.1) + .08 * math.sin(f * 2.3); FLAME.scale = (1, 1, fl); FLAME.rotation_euler = (0, .18 * math.sin(f * .7) - tl * 2, 0)
    s_ = ss((f - SIT0) / (BUMP - SIT0)); b = f - BUMP; imp = math.exp(-max(0, b) / 3) * math.cos(max(0, b) * .8) * (b >= 0); cl = ss((f - CLINK + 6) / 6) * 1.0; hit = math.exp(-max(0, f - CLINK) / 3) * math.sin(max(0, f - CLINK) * 1.1) * (f >= CLINK)
    back = ss((f - CLINK - 5) / 7); mid = C2 + V((0, -.16, DH + .52 * TS + .33))
    for i, (a, s) in enumerate(((HE, -1), (SHE, 1))):
        z = DH + lerp(0, SEAT - .56, s_) - .02 * imp; x = lerp(s * (STX + .02), s * STX, s_); y = lerp(-.10, .02, s_); a.at(C2.x + x, C2.y + y, -s * key(f, (F0, 22), (SIT0, 26), (BUMP, 34)), z)
        ft = [a.loc(C2 + V((s * q[0], q[1], DH))) for q in ((STX - .20, -.32), (STX + .06, -.32))]; ft = ft if s < 0 else ft[::-1]; ft = [tuple(p) for p in (ft if s > 0 else ft)]
        inn, out = ("L", "R") if s < 0 else ("R", "L"); sg = 1 if inn == "L" else -1
        gl = key(f, (CLINK - 7, W3(a, (sg * .21, -.20, .86))), (CLINK, mid + V((s * .062, 0, 0)))) if f < CLINK else mid + V((s * (.062 + .035 * abs(hit) + .12 * back), -.02 * back, .02 * abs(hit) + .05 * back))
        fk = W3(a, (-sg * .245, -.13, .90 + .03 * math.sin(f * .35 + i) - .03 * imp))
        ex = ("smile", "happy")[i] if f < SIT0 else "smile" if f < BUMP else "shock" if f < BUMP + 5 else "happy" if f < CLINK + 1 else ("grin", "laugh")[i]
        legs = (tuple(ft[1]), tuple(ft[0])) if s < 0 else (tuple(ft[1]), tuple(ft[0])); legs = legs if legs[0][0] > legs[1][0] else legs[::-1]
        a.pose(f, ex, legs=legs, bob=-.05 * math.sin(math.pi * s_), squash=1 - .13 * imp, lean=.10 * s_ + .05 * cl, head_yaw=-s * key(f, (BUMP + 5, .05), (CLINK, .16), (CLINK + 6, .02)), head_tilt=s * (.05 * math.sin(f * .16 + i) + .08 * back), head_nod=.04, look=-s if BUMP + 4 < f < CLINK + 3 else 0, nb=BUMP < f < BUMP + 7, **{"arm" + inn: gl, "arm" + out: fk}, poles={inn: V((sg * .3, -.1, -.4)), out: V((-sg * .5, .15, -.2))})
        GL[i].location = gl + V((0, -.030, -.06)); GL[i].rotation_euler = (0, -s * (.18 * cl * (1 - back)), 0); FK[i].location = fk + V((0, -.01, .02)); FK[i].rotation_euler = (0, s * .10 + .05 * math.sin(f * .35 + i), 0)
    for i, s in enumerate(STARS):
        q = (f - CLINK - i) / 8; a_ = i * 1.6 + .6; g = max(0, math.sin(math.pi * q)) * (0 < q < 1) * .06 * (i < 3); s.location = mid + V((.13 * math.cos(a_), -.08, .06 + .11 * abs(math.sin(a_)))); s.scale = (g,) * 3; s.rotation_euler = (0, q, 0)
    COOK.at(S2.x + .15, .02 - .30, 0); COOK.pose(f, "happy" if f > CLINK else "smile", armL=(.22, -.18, .92 + .02 * math.sin(f * .5)), armR=(-.22, -.18, .92 - .02 * math.sin(f * .5)), bob=.03 * abs(math.sin(f * .25)))
    for i, a in enumerate(FANS): a.at(S2.x + (-1.05, 1.15)[i], .55, (25, -25)[i]); a.pose(f, "smile", armL=(.05, -.22, .84), armR=(-.05, -.22, .84), head_tilt=.05 * math.sin(f * .1 + i))
    boom(C2 + V((.10 + .03 * math.sin(f * .12), -.05, key(f, (CUT1, 1.98), (CUT1 + 10, 1.86)) + .01 * math.sin(f * .2))), -.62, .25)
def anim3(f):
    c = S3; T0 = c + V((0, -.04, TH + .012 + .042)); s3 = .50; uz = ss((f - PLUCK - 2) / 8); ux = ss((f - PLUCK - 7) / 8); up = ss((f - PLUCK - 12) / 7); duck = ss((f - PLUCK - 6) / 4) * (1 - ss((f - PLUCK - 17) / 6)); shr = key(f, (SHRUG - 2, 0.), (SHRUG + 3, 1.), (BITE - 5, 1.), (BITE - 1, 0.)); chew = max(0, f - BITE)
    # the table travels on two fingers: PP = the pinched leg
    rz = -math.pi / 2 * up - .25 * up + .12 * math.sin(f * .13) * up; tw = .07 * math.sin(f * .21) * up; Rt = Euler((.10 * uz + .24 * up, tw, 0)).to_matrix().to_4x4() @ Matrix.Rotation(rz, 4, "Z"); Rt = Rt.to_euler(); lg = Rt.to_matrix() @ V((0, .66 * .50 * s3, .13 * s3))
    P0 = T0 + V((0, .66 * .50 * s3, .13 * s3)); P2 = c + V((-.335, .46, 1.27 + .010 * math.sin(f * .2) + .03 * shr)); PP = V((lerp(P0.x, P2.x, ux), lerp(P0.y, c.y + .28, uz) + (P2.y - c.y - .28) * up, lerp(P0.z, P2.z, uz) + .03 * math.sin(math.pi * ux)))          # straight up in front of his face, over the ducking friend, then turned out
    TT3.location = PP - lg; TT3.scale = (s3,) * 3; TT3.rotation_euler = Rt; D0, D1 = V((0, -.75, -.66)).normalized(), V((-.22, -.10, .97)).normalized(); dr = D0.lerp(V((0, -.45, .89)), uz).lerp(D1, up).normalized()
    for i, (a, (x, y, yaw)) in enumerate(zip((AG, *FR3), SP)):
        s = (0, -1, 1)[i]; st = i == 0; a.at(c.x + x, c.y + y - .02, yaw, 0 if st else .44 - .58); legs = None if st else ((.10, -.30, .152), (-.10, -.30, .152)); sg = 1 if s >= 0 else -1          # sg: side of the slice arm in the actor's own frame
        inn = "R" if sg > 0 else "L"; oth = "L" if inn == "R" else "R"; wob = .012 * math.sin(f * .11 + i * 2); eat = ss((f - BITE + 6 - i) / 6)
        sl0 = W3(a, (sg * .26, -.26, (.74 if st else .84) + wob)); td = V((-sg * .86, .22, .42)).normalized(); mouth = W3(a, V((sg * .03, -.255, 1.055 + (.02 if st else 0))) - td * .135); shp = W3(a, (sg * (.34 if st else .24), -.24, .98)); sp = sl0.lerp(shp, shr).lerp(mouth, eat)
        if st: g0 = W3(a, (-.20, -.22, .84)); hp = PP - dr * .125; g = key(f, (PLUCK - 9, g0), (PLUCK, hp)) if f < PLUCK else hp
        else:
            idle = W3(a, (-sg * .06, -.33, .845)); pin = W3(a, (-sg * .05, -.38, .92)); g = key(f, (PINCH - 9 + i, idle), (PINCH - 1 + i, pin)).lerp(W3(a, (-sg * .24, -.30, .98)), shr)
        yawn = i == 2 and 790 < f < 806
        ex = {0: "smile" if f < PLUCK - 6 else "smug" if f < SHRUG else "bored" if f < BITE - 4 else "happy", 1: "worried" if duck > .3 else "bored" if f < PINCH - 4 else "smug" if f < SHRUG else "bored" if f < BITE - 3 else "happy", 2: "shock" if yawn and 794 < f < 802 else "bored" if f < 826 else "smile" if f < SHRUG else "bored" if f < BITE - 2 else "happy"}[i]
        lookv = (-1, 1, -1)[i] if 822 < f < PINCH else 0; hy = {0: key(f, (F0, .0), (796, .0), (803, .22), (812, 0), (PLUCK + 6, 0), (UPT, -.22), (PINCH + 4, -.10)), 1: key(f, (806, 0), (814, .22), (PINCH, .22), (PINCH + 5, .05)), 2: key(f, (806, .05), (814, -.25), (PINCH, -.25), (PINCH + 5, -.05))}[i]
        a.pose(f, ex, legs=legs, bob=-.12 * duck * (i == 1) + .075 * shr + .006 * math.sin(f * .08 + i) + (.010 * math.sin(chew * 1.3) if chew else 0), lean=(.04 + .16 * key(f, (PLUCK - 9, 0), (PLUCK, 1), (PLUCK + 5, 0))) if st else .05, head_yaw=hy, head_tilt=-.12 * duck * (i == 1) + (.12, -.16, .16)[i] * shr + .03 * math.sin(f * .07 + i), head_nod=(-.16 if yawn and 793 < f < 803 else .03) + (.05 * math.sin(chew * 1.3) if chew else 0) + (.12 * key(f, (PLUCK - 9, 0), (PLUCK, 1), (PLUCK + 8, 0)) if st else 0), look=lookv, nb=yawn, **{"arm" + inn: g, "arm" + oth: sp}, poles={inn: V((-sg * .5, .0, -.35)), oth: V((sg * .5, .05, -.35))})
        hw, sw = (W3(a, a.ch.hand[q].location) for q in (inn, oth))
        R_, L1, L2 = FING[i]; R_.location = hw          # thumb and finger: closed on the leg, or pinching the air
        if st: gap = key(f, (PLUCK - 8, .34), (PLUCK - 2, .30), (PLUCK + 2, .0)); d = D0.lerp(V((0, -.5, -.8)), 0) if f < PLUCK else dr
        else: gap = key(f, (PINCH - 6, .45), (PINCH + 1, .0)) + .10 * abs(math.sin((f - PINCH) * .55)) * (PINCH < f < SHRUG); d = V((-s * .22, -.15, .96)).normalized()
        X = V((1, 0, 0)); X = (X - d * X.dot(d)).normalized(); R_.rotation_euler = Matrix((X, d.cross(X), d)).transposed().to_euler(); L1[0].rotation_euler = (0, -gap, 0); L2[0].rotation_euler = (0, gap, 0)
        for q, o in enumerate(SL[i]):
            show(o.children_recursive, (q == 1) == (f >= BITE + i)); m = Matrix.Rotation(a.yaw - sg * .35, 3, "Z") @ Matrix.Rotation(1.05, 3, "X"); n_ = V((0, -1, .25)); n_ = (n_ - td * n_.dot(td)).normalized(); m2 = Matrix.Rotation(a.yaw, 3, "Z") @ Matrix(((-td).cross(n_), -td, n_)).transposed(); m = m.to_quaternion().slerp(m2.to_quaternion(), eat).to_matrix(); o.rotation_euler = m.to_euler(); o.location = sw - m @ V((0, .24, -.030))
    boom(c + V((.40 + .02 * math.sin(f * .12), .10, key(f, (CUT2, 1.86), (800, 1.80)) + .01 * math.sin(f * .2))), -.70, .25)
def anim(f):
    k = 1 if f < CUT1 else 2 if f < CUT2 else 3; show(SET1, k < 3); show(G1, k == 1); show(G2, k == 2); show(G3, k == 3)
    BX.monster(False)
    for a in (COOK, *FANS): show([a.ch.root, *a.ch.root.children_recursive], k < 3)
    show([PF_ for p in PF for PF_ in (p, *p.children)], k == 1); show(STARS, k < 3); (anim1, anim2, anim3)[k - 1](f); cams(f, CAMS)
c1, c2, c3 = V((-.20, -1.75, 0)), C2, S3
CAMS = [(F0, 0, CUT1, c1 + V((-1.25, -3.95, 1.50)), c1 + V((.04, 0, .80)), 43, c1 + V((.80, -3.8, 1.32)), c1 + V((.05, 0, .82)), 42, 0, 4.0, c1 + V((0, -.1, .9)), .2),
        (CUT1, 0, CUT2, c2 + V((1.15, -3.9, 1.62)), c2 + V((0, 0, .90)), 42.5, c2 + V((-.75, -3.7, 1.50)), c2 + V((0, 0, .92)), 41, 0, 4.0, c2 + V((0, -.1, 1.0)), .2),
        (CUT2, 0, F1, c3 + V((-1.6, -4.6, 1.75)), c3 + V((0, .2, 1.08)), 40, c3 + V((.25, -3.85, 1.45)), c3 + V((-.01, .1, .98)), 43, 0, 4.5, c3 + V((0, .1, 1.0)), .35)]
KICKS += [(LAND, .6), (CATCH, .8), (BUMP, .5)]
if __name__ == "__main__":
    finish_uv(); print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), flush=True)
    run(anim, soft={BX.lid_o, BX.hl, *CAPE.o})
