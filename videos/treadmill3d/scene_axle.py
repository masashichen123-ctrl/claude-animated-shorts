# scene_axle.py: frames 518-682 of "treadmill": along the long axle. The pump with its fountain, the mill with the snow-white miller, and the axle that turns nothing but a tiny fan
import os; os.environ["BLIGHT"] = "works"
from tmkit import *
from tmkit import _em, _hull, _cyl, _solid
AZ = 1.62; YB = 2.5; P1, P2, P3 = 0., 6.0, 11.4          # stone walls between the places; the axle runs through all of them
WALL = stonewall("mill", "#ffb0a0", "#cc7a78", 8); FLS = ttex("yardg", P.tiles("tm_yardg", "#ffd9a4", "#dba876", 7, bond=.5, seed=6), sh=(.66, .56, .78)); WPL = ttex("wplank", P.planks("tm_wplank", "#e8a45c", "#b87440", 6, seed=8), sh=(.64, .50, .70))
def sky(d, S): gradient(d, S, "#2f86ea", "#6cc0ff", "#bfe6ff", "#fff0c8"); clouds_(d, S, ((.10, .42, .5), (.30, .34, .7), (.55, .45, .6), (.76, .32, .8), (.92, .46, .5)))
o = pic("sky", tex("tm_axsky", (3000, 1300), sky), 80, 34, (12, 30, 9), d=.02); slab("lawn", 90, 34, .1, (12, 12.8, -.16), ttex("glawn", tex("tm_lawn", (1024, 1024), lambda d, S: meadow(d, S)), sh=(.52, .62, .74)), 2.4)
slab("fl0", 15.4 + P1 + 0, 9, .1, ((P2 - 15.4 / 2) - .0 + .0, -1.8, -.05), FLS, 1.8); slab("fl1", P3 - P2, 9, .1, ((P2 + P3) / 2, -1.8, -.05), ttex("mfl", P.planks("tm_mfl", "#f0bd84", "#c98c54", 6, seed=2), sh=(.66, .54, .76)), 2.0)
def cross(n, x, m, h=5.4): slab(n, .40, 4.6, h + .2, (x, YB - 2.3 + .25, h / 2 - .1), m, 1.7, .016)
slab("c0", 9.0, 4.55, 5.6, (P1 + .1 - 4.5, YB - 2.22, 2.7), WALL, 1.7, .016); cross("c1", P2, WALL); cross("c2", P3, WALL)
# first place: pump yard, half open; back wall with an arch of blue sky
slab("b0", 6.4, .36, 2.35, (P1 + 3.0, YB + .18, 1.07), stonewall("wall"), 1.7, .014); ib("b0c", 6.3, .52, .16, (P1 + 3.0, YB + .18, 2.30), m_("coping", "#fff0d4"), .03, .013); slab("b9", 9, .36, 5.6, (-4.6, YB + .18, 2.7), WALL, 1.7, .014)
def tree(n, x, y, h, c): e = _em(n); e.location = (x, y, 0); A(e, _cyl(n + "t", .15, h * .7, (0, 0, h * .30), WOODD), .02); q = puffball(n + "c", [(0, 0, h * .80, h * .24), (-h * .19, 0, h * .66, h * .19), (h * .19, 0, h * .67, h * .20), (0, -.05, h * .60, h * .18)], m_("tr" + c[1:], c, shade=(.50, .60, .74)), .026, .8, 20); q.parent = e; return e
[tree(f"t{i}", *t) for i, t in enumerate(((1.2, 7.2, 4.6, "#46b85a"), (4.8, 8, 5.2, "#6ac84a"), (13.6, 10, 4.4, "#46b85a"), (16.6, 12, 5.0, "#6ac84a"), (20.0, 10.4, 4.6, "#46b85a"), (22.8, 13, 5.2, "#6ac84a")))]
# axle: one long shaft with bearings and rings, turning all the time
AX = _em("ax"); AX.location = (0, 0, AZ); A(AX, T.cyl("ax0", .092, 22.2, (6.6, 0, 0), IRONB, rot=Y90, c="noline", seg=20), .011); AXE = 17.7
for i, x in enumerate((1.0, 4.9, 7.0, 10.4, 12.6, 14.6)): A(AX, T.cyl(f"axr{i}", .135, .12, (x, 0, 0), GOLDK, rot=Y90, c="noline", seg=20), .009)
for i, x in enumerate(np.arange(.6, 17.2, .8)): q = box(f"axk{i}", .10, .030, .030, (x, 0, .095), REDK, .004); q.parent = AX; _hull(q, .006, taper=0)          # small keys show that it turns
def bearing(n, x):
    for y in (-.34, .34): A(None, tubes(f"{n}l{y}", [[V((x, y * 1.35, -.05)), V((x, y * .42, AZ - .03))]], .058, WOODK, 0, None, 12), .011)
    A(None, _cyl(n + "c", .165, .15, (x, 0, AZ), WOODD, Y90), .010); ib(n + "b", .10, .82, .10, (x, 0, .42), WOODK, .015, .010)
[bearing(f"be{i}", x) for i, x in enumerate((.95, 4.95, 6.95, 10.45, 12.9, 15.6, 17.15))]
# pump: crank disc on the axle, rod, piston in a brass cylinder, basin with a fountain
XP = 2.95; DS = _em("ds"); DS.location = (XP, -.0, AZ); A(DS, T.cyl("ds0", .46, .09, (0, 0, 0), TEALK, rot=Y90, c="noline", seg=48), .013); A(DS, T.cyl("ds1", .055, .28, (.10, 0, .33), GOLDK, rot=Y90, c="noline", seg=16), .008); [A(DS, box(f"ds2{i}", .11, .07, .30, (0, .22 * math.cos(a), .22 * math.sin(a)), CREAM, .01), .007) for i, a in enumerate((D2(210), D2(330)))]
RODP = tubes("rod", [[V((0, 0, 0)), V((0, 0, .80))]], .034, STEELB, .008, None, 12); PIS = _cyl("pis", .040, 1.0, ZERO, STEELB); _hull(PIS, .008, taper=0); XR = XP + .24; lath("cylp", [(0, 0), (.26, 0), (.26, .10), (.19, .12), (.19, .44), (.23, .46), (.23, .54), (.07, .56), (0, .56)], GOLDK, (XR, 0, 0), .011, None, 36)
FX, FY = 4.05, -.95; tubes("pipe", [resample([V((XR, -.10, .26)), V((XR, -.60, .26)), V((XR + .10, FY + .1, .20)), V((FX - .3, FY, .16)), V((FX, FY, .16))], 24)], .065, IRONB, .010, None, 14)
lath("bas", [(0, 0), (.62, 0), (.72, .14), (.74, .38), (.80, .40), (.80, .47), (.66, .47), (.64, .38), (0, .36)], m_("basin", "#fff0d8", shade=(.78, .68, .80)), (FX, FY, 0), .013, None, 48, False); WAT = _cyl("wat", .655, .02, (FX, FY, .415), m_("water", "#4fc4ff", shade=(.66, .74, .92), gloss=.7)); lath("noz", [(0, 0), (.11, 0), (.075, .30), (.05, .34), (0, .34)], GOLDK, (FX, FY, .38), .009, None, 24)
WAM = m_("water2", "#6ad2ff", shade=(.70, .78, .95), gloss=.6); JET = Dyn("jet", 17 * 24, [(j * 24 + i, j * 24 + (i + 1) % 24, (j + 1) * 24 + (i + 1) % 24, (j + 1) * 24 + i) for j in range(16) for i in range(24)], WAM); DRP = [E_(f"dr{i}", (.045, .045, .062), ZERO, WAM, None, .009, seg=14, rings=10) for i in range(26)]
tubes("vine", [[V((P1 + .5 + .5 * i + .1 * math.sin(i), YB - .07, 1.9 + .22 * math.sin(i * 1.4))) for i in range(11)]], .022, m_("vinet", "#5a9a3a"), .008, None, 8); puffball("vineb", [(P1 + .5 + .5 * i, YB - .10, 1.9 + .22 * math.sin(i * 1.4), .19) for i in range(11)], m_("fleaf", "#4fb84a", shade=(.5, .6, .74)), .014, 1., 12); [E_(f"vf{i}", (.07, .06, .07), (P1 + .7 + .72 * i, YB - .30, 1.9 + .16 * math.sin(i * 2.1)), m_("fl" + str(i % 2), ("#ff5f8a", "#ffd23a")[i % 2]), None, .008, seg=14, rings=10) for i in range(7)]
pot("p0", (.75, 1.6, 0), 1.9, "#ff7a4a"); pot("p1", (5.3, 1.7, 0), 1.9, "#8a5cf0")
# second place: mill. gear on the axle drives the upright shaft with the upper stone; hopper, sacks, shelf with loaves, window
slab("b1", P3 - P2, .3, 5.6, ((P2 + P3) / 2, YB + .15, 2.7), WPL, 1.8, 0); ib("bm1", P3 - P2, .26, .26, ((P2 + P3) / 2, YB - .10, 3.75), WOODD, .03, .013); [ib(f"bp{x}", .20, .16, 3.8, (x, YB - .06, 1.85), WOODD, .02, .012) for x in (6.75, 8.35, 10.75)]
XG = 8.05; GR = _em("gr"); GR.location = (XG, 0, AZ); gm = bmesh.new(); n = 14; pr = []
for i in range(n * 4): a = TAU * (i - .5) / (n * 4); r = .60 if i % 4 in (0, 1) else .48; pr.append((r * math.cos(a), r * math.sin(a)))
va = [gm.verts.new((-.07, y, z)) for y, z in pr]; vb = [gm.verts.new((.07, y, z)) for y, z in pr]; gm.faces.new(va[::-1]); gm.faces.new(vb); [gm.faces.new((va[i], va[(i + 1) % len(pr)], vb[(i + 1) % len(pr)], vb[i])) for i in range(len(pr))]; bmesh.ops.recalc_face_normals(gm, faces=gm.faces[:]); A(GR, T.mesh_obj("gr0", gm, m_("gear", "#ff8a3a", shade=(.68, .48, .60)), "noline", smooth=False), .013); [A(GR, T.cyl(f"gr1{i}", .085, .20, (0, .30 * math.cos(TAU * i / 5), .30 * math.sin(TAU * i / 5)), WOODD, rot=Y90, c="noline", seg=20), .008) for i in range(5)]; A(GR, T.cyl("gr2", .16, .24, (0, 0, 0), IRONB, rot=Y90, c="noline", seg=24), .009)
XS, YS = 8.62, -.10; SHF = _em("shf"); SHF.location = (XS, YS, 0)          # upright shaft with lantern gear, in front of the axle's end of the mill
ST = _em("stt"); ST.location = (9.30, -.95, 0); lath("sb", [(0, 0), (.74, 0), (.74, .40), (.80, .42), (.80, .50), (0, .50)], WOODK, (9.30, -.95, 0), .014, None, 48, False); lath("s0", [(0, .50), (.66, .50), (.66, .70), (0, .70)], m_("stone", "#c8c4dc", shade=(.66, .62, .80)), (9.30, -.95, 0), .012, None, 48, False)
A(ST, lath("s1", [(.0, .715), (.66, .715), (.66, .93), (.16, .95), (.0, .95)], m_("stone2", "#dcd8ec", shade=(.66, .62, .80)), ZERO, 0, None, 48, False), .012)
for i in range(6): q = box(f"sg{i}", .30, .036, .018, (.40 * math.cos(TAU * i / 6), .40 * math.sin(TAU * i / 6), .948), m_("stone3", "#8a84a8"), 0); q.rotation_euler = (0, 0, TAU * i / 6); q.parent = ST
A(ST, _cyl("s2", .055, 1.02, (0, 0, 1.42), WOODD), .010); A(ST, T.cyl("s3", .30, .055, (0, 0, 1.66), GOLDK, c="noline", seg=32), .010); ib("sfr", 1.6, .12, .14, (9.30, -.95 + .0, 2.00), WOODK, .02, .011); [ib(f"sfl{x}", .12, .12, 2.02, (9.30 + x, -.95, 1.0), WOODK, .02, .011) for x in (-.86, .86)]
BLT = Dyn("belt", 4 * 40, [(4 * i + j, 4 * ((i + 1) % 40) + j, 4 * ((i + 1) % 40) + (j + 1) % 4, 4 * i + (j + 1) % 4) for i in range(40) for j in range(4)], m_("beltl", "#a8643a", shade=(.62, .48, .64)))
def sack(n, x, y, k=1., r=0.): e = _em(n); e.location = (x, y, 0); e.rotation_euler = (0, r, x); A(e, lath(n + "b", [(0, 0), (.20, 0), (.27, .12), (.25, .36), (.10, .50), (.15, .58), (0, .57)], m_("sack", "#ffe6b8", shade=(.74, .60, .70)), ZERO, 0, None, 24), .012); A(e, torus(n + "t", .105, .02, (0, 0, .50), (0, 0, 0), REDK, c="noline", seg=20, rs=6), .006); e.scale = (k,) * 3
[sack(f"sk{i}", *q) for i, q in enumerate(((7.0, 1.5, 1.25), (7.6, 1.8, 1.1), (10.75, .9, 1.25), (10.55, 1.6, 1.1)))]; window("mw", 9.55, 2.35, 1.15, 1.05, YB - .02, tex("tm_mwin", (700, 640), lambda d, S: (gradient(d, S, "#6cc0ff", "#d8f2ff"), d.rectangle((0, S[1] * .72, *S), fill="#7ccc52"))), m_("mwinf", "#fff4dc"), 1.05, 2, 2, True)
ib("shl", 1.15, .30, .07, (7.55, YB - .16, 2.55), WOODK, .015, .010); [E_(f"lo{i}", (.17, .10, .10), (7.2 + .34 * i, YB - .17, 2.68), m_("loaf", "#e8923a", shade=(.66, .48, .56)), None, .009) for i in range(3)]
FLR = [puffball(f"fr{i}", [(0, 0, 0, .52), (.42, .1, -.10, .38), (-.40, 0, -.05, .40), (.05, -.12, .30, .38)], m_("flour", "#ffffff", shade=(.84, .82, .95)), .07, 1., 14) for i in range(15)]
# last place: meadow. the axle just ends: a tiny fan, a flower, a butterfly
HL = m_("hill", "#5cb84a", shade=(.52, .62, .74)); [E_(f"hl{i}", (r, 3, h), (x, 20 + i, -.3), HL if i % 2 else m_("hill2", "#7ccc52", shade=(.54, .64, .72)), None, .035, seg=48, rings=24) for i, (x, r, h) in enumerate(((12.5, 6, 2.2), (19, 7, 2.8), (26, 6, 2.3), (3, 7, 2.4)))]
FN = _em("fan"); FN.location = (AXE + .10, 0, AZ); A(FN, _cyl("fn0", .055, .12, (.02, 0, 0), REDK, Y90), .008)
for i in range(4): a = TAU * i / 4; q = T.ell(f"fnb{i}", (.012, .062, .125), (.03, .13 * math.sin(a), .13 * math.cos(a)), m_("fanb" + str(i % 2), ("#ffd23a", "#ff5f8a")[i % 2]), c="noline", seg=18, rings=12); q.rotation_euler = (-a, 0, D2(24)); A(FN, q, .008)
def flower(n, x, y, h, c): tubes(n + "s", [[V((x, y, -.15)), V((x + .02, y, h * .5)), V((x, y, h))]], .016, m_("stem", "#3f9a3a"), .006, None, 8); e = _em(n); e.location = (x, y, h); e.rotation_euler = (D2(-60), 0, .3 * x); [A(e, E_(f"{n}p{i}", (.055, .055, .02), (.062 * math.cos(TAU * i / 6), .062 * math.sin(TAU * i / 6), 0), m_("pt" + c[1:], c), e, 0), .006) for i in range(6)]; A(e, E_(n + "c", (.042, .042, .035), (0, 0, .012), GOLDK, e, 0), .005); return e
[flower(f"fw{i}", *q) for i, q in enumerate(((13.3, -.6, .45, "#ff7ab0"), (14.0, 1.0, .5, "#ffffff"), (15.0, -.7, .40, "#ffffff"), (16.3, .9, .52, "#ff7ab0"), (17.75, 1.7, .62, "#ff5a5a"), (19.5, -.2, .50, "#ffffff"), (20.2, 1.2, .55, "#ff7ab0"), (16.6, -1.0, .36, "#ffd23a")))]; FLW = flower("fwb", 18.33, -.05, 1.30, "#8a7af0"); [puffball(f"bs{i}", [(x - .5, y, .15, .45), (x + .5, y, .12, .42), (x, y, .40, .5)], m_("bush" + str(i % 2), ("#4fc05a", "#38a860")[i % 2], shade=(.50, .60, .74)), .022, .8, 18) for i, (x, y) in enumerate(((12.9, 3.6), (16.0, 4.6), (20.8, 4.0), (23.5, 5.0)))]
BF = _em("bf"); A(BF, E_("bfb", (.014, .052, .014), ZERO, DARKK, BF, 0), .004); BW = []
for x in (-1, 1): e = _em(f"bfw{x}"); e.parent = BF; q = T.ell(f"bf1{x}", (.070, .058, .007), (x * .068, -.022, 0), m_("bfw", "#ff8a2e"), c="noline", seg=20, rings=10); A(e, q, .006); q = T.ell(f"bf2{x}", (.048, .044, .006), (x * .050, .048, 0), m_("bfw2", "#ffd23a"), c="noline", seg=20, rings=10); A(e, q, .006); q = T.ell(f"bf3{x}", (.026, .022, .009), (x * .080, -.022, 0), m_("bfw3", "#ffffff"), c="noline", seg=14, rings=8); q.parent = e; BW.append((e, x))
# ---------------- people
WM = Act(Char("wm", shirt="#ff5f8a", hair="#e0862e"), 5); bun(WM.ch, "#e0862e"); PAIL = _em("pail"); A(PAIL, lath("pl0", [(0, 0), (.105, 0), (.145, .22), (.125, .22), (.095, .03), (0, .03)], m_("pail", "#3fa0f0", gloss=.4), ZERO, 0, None, 28), .009); tubes("pl1", [[V((.14 * math.cos(a), 0, .21 + .15 * math.sin(a))) for a in np.linspace(0, math.pi, 12)]], .010, IRONB, .005, PAIL, 8)
ML = Act(Char("ml", shirt="#3f7fe0", hair="#5a3526", hair_style="none", moustache=True), 8); bakers_cap(ML.ch); plump(ML.ch, 1.35); MW = Act(Char("mw", shirt="#ffffff", hair="#ffffff", hair_style="none", moustache=True), 8); bakers_cap(MW.ch); plump(MW.ch, 1.35)
GD = guard_(); PR = prisoner(4, "pz"); finish_uv()
def fl(f, f0, c, n, r=.7, s=.42, life=26, up=.5):
    for i in range(n):
        o = FLR[i]; u = (f - f0 - (i % 4) * .7) / (life + 4 * (i % 3))
        if 0 < u < 1: a = i * 2.399; q = r * eo(u, 3) * (.45 + .55 * ((i * 7 % 10) / 10)); o.location = V(c) + V((q * math.cos(a), -.12 - .35 * q * abs(math.sin(a * 1.7)), q * .75 * math.sin(a) + up * u)); show(o, s * (.7 + .4 * ((i * 3) % 5) / 5) * min(1, u * 7) * (1 - ss((u - .45) / .55))); o.rotation_euler = (0, i + .4 * u, 0)
def anim(f):
    w = (f - 518) * TAU / 46 + .6; AX.rotation_euler = (-w, 0, 0); DS.rotation_euler = (-w, 0, 0); GR.rotation_euler = (-w, 0, 0); FN.rotation_euler = (-w * 3, 0, 0)
    # pump
    py, pz = .33 * math.sin(w), AZ + .33 * math.cos(w); L_ = .80; bz = pz - math.sqrt(L_ ** 2 - py ** 2); RODP.location = (XR, 0, bz); RODP.rotation_euler = (-math.atan2(py, pz - bz), 0, 0); PIS.location = (XR, 0, bz - .46)
    k = 1.0 * eo(clamp((f - 536) / 7), 2) * (.88 + .12 * math.sin(f * .5)) if f > 536 else .12; hgt = lerp(.05, 1.0, k); P_ = []
    for j in range(17):
        t = j / 16
        for i in range(24):          # mushroom of water: up inside, over, down outside
            a = TAU * i / 24; wv = 1 + .07 * math.sin(a * 6 + f * .8 + j)
            if t < .4: r, z = .045 + .02 * math.sin(t * 9 - f), t / .4 * hgt
            else: v = (t - .4) / .6; r, z = .05 + (.36 * k) * v ** .8 * wv, hgt * (1 + .14 * math.sin(math.pi * min(1, v * 1.6))) - (hgt - .02) * v ** 2.1
            P_.append((FX + r * math.cos(a), FY + r * math.sin(a), .72 + z * (1 if t < .4 or z > 0 else 1) - (.30 * ((t - .4) / .6) ** 3 if t > .4 else 0)))
    JET.set(P_)
    for i, o in enumerate(DRP):
        c = 15; u = ((f - 536 + i * 4.1) % c) / c; ok = f - u * c > 536; on(o, ok)
        if ok: a = i * 2.399; v = .30 + .30 * ((i * 7) % 10) / 10; o.location = (FX + v * u * math.cos(a) * 1.2, FY + v * u * math.sin(a) * 1.2, .75 + hgt + .55 * u - 1.75 * u * u); show(o, 1 - .5 * u)
    # woman with the pail gets splashed
    hit = ss((f - 541) / 4); WM.at(4.95, -1.20, -34); WM.pose(f, "smile" if f < 540 else "ip_pout" if f > 575 else "pt_scream" if f < 552 else "grin", armL=(.20, -.10, .60 + .42 * hit * (1 - ss((f - 562) / 8))), armR=(-.16, -.20, .50), bob=.03 * math.sin((f - 541) * .6) * math.exp(-max(0, f - 541) / 8) if f > 541 else 0, head_tilt=8 * hit); bpy.context.view_layer.update(); h = WM.ch.root.matrix_world @ V((-.16, -.20, .50)); PAIL.location = h - V((0, 0, .365)); PAIL.rotation_euler = (0, .04 * math.sin(f * .2), 0)
    # mill: the big stone, belt from the axle, flour
    ST.rotation_euler = (0, 0, w * 1.0); G_ = []
    ax_, s_ = V((9.30, 0, AZ)), V((9.30, -.95, 1.66)); N_ = 40
    for i in range(N_):          # crossed leather belt between the axle and the disc on the stone's shaft
        t = i / N_; a = TAU * t; m = .5 - .5 * math.cos(a); c = ax_.lerp(s_, m); r = lerp(.10, .30, m); up = math.sin(a); p = c + (V((0, 0, .105)) * (up * (1 - m)) + V((.31, 0, 0)) * (up * m)); n_ = V((1, 0, 0)).lerp(V((0, 0, 1)), m); q = V((0, -.0, 0)); G_ += [tuple(p - n_ * .035 + V((0, 0, .006))), tuple(p + n_ * .035 + V((0, 0, .006))), tuple(p + n_ * .035 - V((0, 0, .006)) ), tuple(p - n_ * .035 - V((0, 0, .006)))]
    BLT.set(G_); reset(FLR); wh = f >= 588
    if f < 640: fl(f, 582, (10.18, -1.62, 1.02), 15, .85, .50, 17, .35)
    for a in (ML, MW): a.hide() if hasattr(a, "hide") else None
    a = MW if wh else ML; a.at(10.25, -1.25, -22); rl = between(f, 556, 580, 6); a.pose(f, "happy" if f < 580 else "pt_scream" if f < 588 else "cc_narrow" if f < 596 else "rm_dead", armL=(.26, -.16, .74 + .22 * between(f, 580, 594, 4)), armR=V((9.84, -1.34, .99)) if f < 580 else V((9.84, -1.34, .99)).lerp(V((10.02, -1.42, .72)), ss((f - 580) / 8)), head_yaw=-10 * rl, bob=.02 * abs(math.sin(f * .28)) * (f < 580), head_tilt=5 * math.sin(f * .2) * (f < 580))
    # meadow: nothing. guard and one prisoner stare at the fan; then into the lens
    lk = ss((f - 652) / 6); GD.at(19.30, 1.05, lerp(-50, -6, lk)); GD.pose(f, "bored" if f < 652 else "rm_dead", armL=(.14, -.19, .66), armR=(-.14, -.19, .64), head_nod=6 * (1 - lk), head_yaw=lerp(-20, -8, lk)); PR.at(18.74, 1.0, lerp(-30, -4, lk)); PR.pose(f, "skeptical" if f < 652 else "rm_dead", armL=(.18, -.04, .52), armR=(-.18, -.04, .52), head_nod=8 * (1 - lk), head_yaw=lerp(-22, -8, lk))
    bl = f - 646; B0 = V((18.31, -.10, 1.375)); fly = V((.9 * (bl / 18) ** 1.2 + .1 * math.sin(bl * .4), -.25 * (bl / 18), .35 * (bl / 16) + .10 * math.sin(bl * .55))) if bl > 0 else V((0, 0, 0))
    BF.location = B0 + fly + V((0, 0, .004 * math.sin(f * .2))); BF.rotation_euler = (.5, (bl * .32 if bl > 0 else 0), .5 + (bl * .12 if bl > 0 else 0)); fa = .5 + .45 * math.sin(f * (.24 if bl < 0 else 1.3)); on(BF, f > 600)
    for e, x in BW: e.rotation_euler = (0, -x * fa, 0)
    K = [(517, (-1.95, -3.45, 1.95), (-1.65, .2, 1.85), 46), (520, (-.9, -3.8, 1.75), (.3, .1, 1.45), 47), (528, (1.9, -4.25, 1.62), (2.75, 0, 1.30), 48), (542, (3.45, -4.4, 1.55), (3.75, -.4, 1.28), 47), (554, (4.6, -4.5, 1.58), (4.95, -.4, 1.32), 47), (565, (6.9, -4.4, 1.66), (7.7, -.1, 1.42), 47), (576, (9.0, -4.3, 1.60), (9.62, -.5, 1.30), 47), (590, (9.75, -4.0, 1.52), (9.95, -.7, 1.20), 46), (604, (10.1, -3.9, 1.52), (10.2, -.6, 1.20), 46), (614, (12.3, -4.4, 1.68), (12.7, 0, 1.42), 47), (628, (16.6, -4.5, 1.72), (17.1, 0, 1.46), 47), (640, (18.0, -3.9, 1.62), (18.3, .1, 1.40), 46), (656, (18.3, -3.55, 1.56), (18.50, .3, 1.32), 48), (674, (18.38, -3.42, 1.53), (18.50, .3, 1.31), 48), (683, (18.4, -3.3, 5.6), (18.5, 6.7, 8.1), 34)]          # up into the sky, the yard comes down out of the same sky
    camk(f, K, 8)
run2(anim)
