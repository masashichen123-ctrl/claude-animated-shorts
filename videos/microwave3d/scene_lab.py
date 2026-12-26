# The radar lab at night. 0-604: the melting bar in the pocket; "In the 1940s ... Percy Spencer"; "a puddle!"; "change their pants"; "popcorn all over the lab!"
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl
CUT, FELT, CANDY, REACH, WAS, SPLAT, PANTS, IDEA, DASH, BACK, POUR, POP, ALL, WIPE_ = 84, 250, 299, 316, 334, 355, 403, 418, 429, 457, 489, 538, 549, 596
PX, PY = .50, -.02; TX, TY, BZ = -.50, .34, .62; PLT = V((-.04, .06, BZ + .012))
# ---------------- set
YB = 1.6; XL, XR = -4.4, 5.0
WL = T.toon("lb_wall", "#ffffff", tex=P.planks("mw_labw", "#2b9aa6", "#1d6f86", 5, knots=False, nails=False, grain=.18, size=512), shadow=SH); LOW = T.toon("lb_low", "#ffffff", tex=tex("mw_lowt", (1024, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#3a2f7c"), [d.rounded_rectangle((i * 128 + 5, j * 128 + 5, i * 128 + 123, j * 128 + 123), 12, fill=("#5a48b8", "#6350c4", "#5243ab")[(i * 3 + j * 5) % 3]) for i in range(8) for j in range(4)])), shadow=SH); CRM = trim_mat("#ffe9b8")
def chk(d, S): q = S[0] / 4; [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill=("#f3e2b6", "#d9884a")[(i + j) % 2]) for i in range(4) for j in range(4)]
FLR = T.toon("lb_floor", "#ffffff", tex=tex("mw_labf", (1024, 1024), chk), shadow=SH)
for i, (a, b) in enumerate(((XL, -1.0), (-1.0, 2.0), (2.0, XR))): f_ = T.box(f"floor{i}", (b - a, 8.2, .1), ((a + b) / 2, -2.35, -.05), FLR, c="noline"); T.uv_box(f_, 1.9)
WX0, WX1, WZ0, WZ1 = -.86, .62, 1.78, 2.96
w_ = lattice("bwall", ((XL, WX0), (WX1, XR)), ((0, WZ0), (WZ1, 7.0)), YB, YB + .16, WL); T.uv_box(w_, 1.5)
o = T.box("low", (XR - XL, .06, .98), ((XL + XR) / 2, YB - .01, .49), LOW); T.uv_box(o, 1.5); T.box("rail", (XR - XL, .14, .09), ((XL + XR) / 2, YB - .03, 1.01), CRM); T.box("corn", (XR - XL, .34, .22), ((XL + XR) / 2, YB - .08, 3.72), CRM)
lattice("wfr", ((WX0 - .10, WX0 + .03), (-.150, -.090), (WX1 - .03, WX1 + .10)), ((WZ0 - .10, WZ0 + .03), (2.44, 2.50), (WZ1 - .03, WZ1 + .10)), YB - .07, YB + .10, CRM); T.box("wsl", (1.86, .26, .07), (-.12, YB - .09, WZ0 - .12), CRM)
def night(d, S):
    w, h = S; r = random.Random(3)
    for y in range(h): d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((28, 32, 110), (120, 88, 190))))
    for i in range(70): x, y, q = r.uniform(0, w), r.uniform(0, h * .7), r.choice((3, 4, 6)); d.ellipse((x - q, y - q, x + q, y + q), fill="#fff3c0")
    d.ellipse((w * .15, h * .10, w * .15 + 150, h * .10 + 150), fill="#ffeeb0"); d.ellipse((w * .15 + 45, h * .10 - 14, w * .15 + 180, h * .10 + 122), fill=(48, 46, 128))
    for cx, rr, c in ((.1, .42, "#2b2f78"), (.65, .55, "#33327f"), (1.0, .4, "#272a6c")): d.ellipse(((cx - rr) * w, h * .74, (cx + rr) * w, h * 1.4), fill=c)
picture("sky", tex("mw_night", (1200, 900), night), 5.2, 3.9, (-.1, 5.2, 2.7))
# radar dish outside, turning
DS = _em("dish"); DS.location = (.12, 3.1, 2.42); A(DS, rod("dsm", V((0, 0, -2.6)), V((0, 0, 0)), .06, STLD, c="noline"), .010); DH = _em("dishh"); DH.parent = DS; q = lathe("dsb", [(0, 0), (.20, .025), (.36, .085), (.50, .18), (.485, .20), (.34, .115), (.18, .055), (0, .035)], sf("dish", "#ff7a4c", gloss=.3), "noline", 48, smooth=True); q.rotation_euler = (math.pi / 2 - .3, 0, 0); A(DH, q, .013); D_ = V((0, -math.cos(.3), math.sin(.3))); A(DH, rod("dsf", D_ * .03, D_ * .42, .016, GLD, c="noline"), .007); A(DH, T.ell("dsk", (.05,) * 3, D_ * .44, RED, c="noline", seg=18, rings=12), .008)
# bench with tools
T.box("btop", (1.66, .92, .07), (-.56, .36, BZ - .035), T.toon("lb_bw", "#ffffff", tex=P.planks("mw_benchw", "#c97f48", "#80452a", 4, vertical=False, size=512), shadow=SH)); BM = sf("benchb", "#ff8a4c"); box("bbd", 1.50, .74, .40, (-.56, .40, .30), BM, .02, c=W); box("bft", 1.42, .66, .10, (-.56, .42, .05), DARK, .01, c=W)
for i in range(3): box(f"bdr{i}", .42, .04, .15, (-1.05 + .49 * i, .015, .38), sf("bdrw", "#ffb36a"), .012, c=W); _hull(T.ell(f"bkn{i}", (.026,) * 3, (-1.05 + .49 * i, -.022, .38), GLD, c="noline", seg=14, rings=10), .005, taper=0); box(f"bdq{i}", .42, .04, .13, (-1.05 + .49 * i, .015, .205), sf("bdrw", "#ffb36a"), .012, c=W)
PL_ = lathe("plate", [(0, 0), (.10, 0), (.150, .022), (.146, .030), (.095, .012), (0, .010)], sf("plate", "#7fd8ff", gloss=.4), "noline", 40, smooth=True); PL_.location = PLT; _hull(PL_, .006, taper=0)
TU = Tube(); TU.root.location = (TX, TY, BZ + .004)
def cable(n, P_, c, r=.017): [T.stick(rod(f"{n}{i}", V((0, 0, 0)), V((0, 0, 1)), r, c, c="noline"), a, b, r) for i, (a, b) in enumerate(zip(P_, P_[1:]))]; [T.ell(f"{n}j{i}", (r,) * 3, p, c, c="noline", seg=10, rings=6) for i, p in enumerate(P_)]
def curve(a, b, sag, n=14): a, b = V(a), V(b); return [a.lerp(b, i / n) - V((0, 0, 4 * sag * (i / n) * (1 - i / n))) for i in range(n + 1)]
cable("ca", curve((TX - .10, TY + .16, BZ + .50), (-1.36, 1.20, 1.36), .22), INKT); cable("cb", curve((TX + .10, TY + .16, BZ + .50), (-1.30, 1.22, 1.22), .30), sf("cabr", "#ff5a4a"))
# instrument rack on the left
RK = _em("rack"); RK.location = (-1.72, 1.10, 0); A(RK, box("rkb", .86, .62, 2.06, (0, 0, 1.06), sf("rackb", "#ffb52e", gloss=.2), .03), .011); A(RK, box("rkf", .80, .56, .07, (0, 0, .035), DARK, .01), .007)
for i, z in enumerate((1.74, 1.14, .54)): A(RK, box(f"rkp{i}", .74, .04, .50, (0, -.312, z), sf("rackp", "#3d4fb8", gloss=.2), .015), .006)
SCB = _cyl("scb", .175, .06, (-.15, -.335, 1.76), GLD, (math.pi / 2, 0, 0)); A(RK, SCB, .007); q = _cyl("scf", .148, .07, (-.15, -.340, 1.76), T.flat("mw_scr", "#0f5a46"), (math.pi / 2, 0, 0)); q.parent = RK; SCL = [rod(f"scl{i}", V((0, 0, 0)), V((0, 0, 1)), .006, T.flat("mw_scl", "#7dffb0", 1.2), c="noline") for i in range(20)]; [setattr(o, "parent", RK) for o in SCL]
RN = []
for i, (x, z, r) in enumerate(((.20, 1.86, .075), (.20, 1.64, .075), (-.22, 1.18, .10), (.04, 1.18, .10), (-.22, .56, .085), (.0, .56, .085), (.22, .56, .085))):
    A(RK, _cyl(f"rg{i}", r, .05, (x, -.335, z), GLD, (math.pi / 2, 0, 0)), .006); q = _cyl(f"rh{i}", r * .80, .05, (x, -.343, z), WHT, (math.pi / 2, 0, 0)); q.parent = RK; n = _em(f"rn{i}"); n.parent = RK; n.location = (x, -.374, z); k = box(f"rnb{i}", .013, .008, r * .72, (0, 0, r * .28), RED, 0); k.parent = n; RN.append(n)
RL = [A(RK, _cyl(f"rl{i}", .028, .04, (.20 + .0 * i, -.335, 1.02 + .09 * i), LAMPS["amber"], (math.pi / 2, 0, 0)), .005) for i in range(4)]
# blackboard with a wave, door, coat hooks, extinguisher, lamps, shelf with tubes
def chalk(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#24564c"); r = random.Random(1); [d.line((r.uniform(0, w), r.uniform(0, h), r.uniform(0, w), r.uniform(0, h)), fill="#2b6257", width=30) for _ in range(8)]; I = "#fff6d8"; Y = "#ffd84a"
    d.ellipse((w * .08, h * .20, w * .30, h * .20 + w * .22), outline=I, width=9); [d.ellipse((w * .19 + w * .065 * math.cos(a) - 9, h * .20 + w * .11 + w * .065 * math.sin(a) - 9, w * .19 + w * .065 * math.cos(a) + 9, h * .20 + w * .11 + w * .065 * math.sin(a) + 9), outline=Y, width=5) for a in [math.tau * i / 8 for i in range(8)]]
    P_ = [(w * (.34 + .56 * i / 60), h * .36 + h * .12 * math.sin(i * .52)) for i in range(61)]; d.line(P_, fill=Y, width=10, joint="curve"); d.polygon([(w * .95, h * .36), (w * .895, h * .31), (w * .895, h * .41)], fill=Y)
    d.line((w * .12, h * .60, w * .12, h * .90, w * .52, h * .90), fill=I, width=8); d.line([(w * (.12 + .38 * i / 20), h * (.88 - .24 * (i / 20) ** 2)) for i in range(21)], fill="#ff8f7a", width=9); [d.rectangle((w * (.60 + .09 * i), h * (.86 - .06 * i), w * (.66 + .09 * i), h * .90), outline=I, width=7) for i in range(4)]
BBX = 1.52; picture("bb", tex("mw_board", (1000, 760), chalk), 1.16, .88, (BBX, YB - .05, 2.02), c="noline", d=.03); lattice("bbf", ((BBX - .65, BBX - .56), (BBX + .56, BBX + .65)), ((1.52, 1.61), (2.43, 2.52)), YB - .11, YB - .012, trim_mat("#b8673a")); T.box("bbt", (1.2, .14, .035), (BBX, YB - .14, 1.49), CRM)
DX = 2.95; box("dr", .98, .07, 2.12, (DX, YB - .03, 1.06), sf("ldoor", "#e2433a"), .012, c=W); lattice("drf", ((DX - .62, DX - .50), (DX + .50, DX + .62)), ((-.02, .0), (2.14, 2.26)), YB - .11, YB + .02, CRM); _hull(_cyl("drw", .20, .05, (DX, YB - .08, 1.62), GLD, (math.pi / 2, 0, 0)), .009, taper=0); _cyl("drg", .165, .06, (DX, YB - .085, 1.62), T.flat("mw_dg", "#ffe9a0"), (math.pi / 2, 0, 0)); _hull(T.ell("drk", (.04,) * 3, (DX - .38, YB - .12, 1.0), GLD, c="noline", seg=16, rings=10), .006, taper=0)
for i, (x, z, n) in enumerate(((-1.95, 2.52, 5), (1.52, 2.86, 6))):
    box(f"sh{i}", 1.14, .28, .05, (x, YB - .13, z), WOODP, .01, c=W)
    for k in range(n):
        X = x - .46 + .92 * k / (n - 1); c = ("#7fe0ff", "#ffb36a", "#ff8fb8", "#a8f07a", "#ffe27a")[(k * 2 + i) % 5]; h = (.22, .28, .18)[(k + i) % 3]; A(_em(f"tb{i}{k}"), _cyl(f"tba{i}{k}", .046, .06, (X, YB - .14, z + .062), DARK), .005); q = lathe(f"tbg{i}{k}", [(0, 0), (.040, 0), (.055, h * .35), (.046, h * .7), (.02, h * .95), (0, h)], sf("tb" + c[1:], c, gloss=.6), "noline", 24, smooth=True); q.location = (X, YB - .14, z + .088); _hull(q, .006, taper=0)
for i, (x, y) in enumerate(((-.95, .2), (1.75, .1))): e = _em(f"lamp{i}"); e.location = (x, y, 3.02); A(e, rod(f"lmr{i}", V((0, 0, .15)), V((0, 0, 4)), .010, INKT, c="noline"), 0); A(e, lathe(f"lms{i}", [(.05, .17), (.24, 0), (.23, 0), (.04, .155)], RED, "noline", 36), .010); q = T.ell(f"lmg{i}", (.085, .085, .065), (0, 0, .01), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=18, rings=10); q.parent = e
STO = _em("stool"); STO.location = (1.62, 1.05, 0); A(STO, _cyl("sts", .19, .06, (0, 0, .52), RED), .008); [A(STO, rod(f"stl{i}", V((.12 * math.cos(a), .12 * math.sin(a), .50)), V((.18 * math.cos(a), .18 * math.sin(a), 0)), .015, GLD, c="noline"), .005) for i, a in enumerate((.6, 2.2, 3.7, 5.3))]
BN = lathe("bin", [(0, 0), (.15, 0), (.19, .36), (.175, .36), (.14, .03), (0, .03)], sf("bin", "#8a5be0"), "noline", 32); BN.location = (2.05, 1.0, 0); _hull(BN, .009, taper=0); [_hull(rod(f"rol{i}", V((2.0 + .07 * i, 1.0, .05)), V((1.96 + .10 * i, 1.03, .66 + .06 * (i % 2))), .032, sf("rollp", "#eaf2ff"), c="noline"), .006, taper=0) for i in range(3)]
finish_uv()
# ---------------- camera paths
KH = [(0, (PX - .075, -.735, .585), (PX - .02, 0, .955), 67), (30, (PX - .05, -.745, .580), (PX - .015, 0, .950), 67), (62, (PX - .02, -.785, .600), (PX - .01, 0, .930), 67), (84, (PX + .02, -.83, .63), (PX, 0, .93), 67)]
KB = [(440, (1.04, -3.80, 1.30), (1.06, 0, .96), 46), (462, (.98, -3.85, 1.30), (1.02, 0, .97), 46), (486, (.45, -3.35, 1.28), (.45, 0, .97), 46)]
K1_ = [(84, (.10, -3.3, 2.45), (-.04, 1.6, 2.20), 46), (106, (.05, -3.6, 2.05), (-.03, .8, 1.60), 46), (138, (-.10, -3.75, 1.50), (.0, .1, 1.14), 46), (176, (-.16, -3.45, 1.38), (.02, .1, 1.07), 46), (226, (-.02, -3.00, 1.26), (.05, .05, 1.02), 46), (254, (.22, -2.35, 1.10), (.36, 0, 1.00), 46), (292, (.36, -2.02, 1.02), (.42, 0, .95), 46), (322, (.32, -2.12, 1.00), (.41, 0, .88), 46), (356, (.28, -2.62, 1.02), (.42, -.05, .74), 46), (382, (.62, -3.45, 1.20), (.80, 0, .90), 46), (412, (.86, -3.62, 1.26), (.94, 0, .96), 46), *KB]
K2_ = [*KB, (512, (.13, -2.82, 1.26), (.29, 0, .94), 46), (537, (.12, -2.66, 1.22), (.32, 0, .94), 46), (556, (.12, -4.0, 1.65), (.20, 0, 1.06), 46), (580, (.24, -5.9, 2.30), (.24, -.1, 1.02), 46), (608, (.16, -6.1, 2.42), (.22, -.1, 1.02), 46)]
# ---------------- cast and props
PC = Percy(); WD = ward(); RO = rose(); TN_ = tiny(); CB = Choco("cb", w=.140, h=.30); CB.lip = .40; HB = Choco("hb", w=.105, h=.26); PD = Puddle("pd", .21, .030); DR = [Drip(f"dr{i}") for i in range(5)]; BD = [bead(f"bd{i}") for i in range(3)]; SP = [bead(f"sp{i}", .015) for i in range(8)]; WV = Waves("wv", 4)
JN, _j = jeans("jn", s=.56, rivets=False, tiny=False); BAG = cornbag(); GH = grainheap("gh", .085, .045, .017, 2); STM = [grains(f"sg{i}", [((0, 0, 0), .017, i)]) for i in range(16)]; HP = heap("hp", .15, .13, .10, .040, 7); PF = puffs(8); ST = stars(6); K1 = kern("k1", 1, 2); BUL = _em("bulb"); PW = PopWipe()
A(BUL, T.ell("blg", (.075, .075, .085), (0, 0, .10), T.flat("mw_bulb", "#ffe23f", 1.2), c="noline", seg=24, rings=16), .012); A(BUL, _cyl("bls", .038, .05, (0, 0, .0), STEEL2), .006); [setattr(A(BUL, rod(f"blr{i}", V((.13 * math.sin(a), 0, .10 + .13 * math.cos(a))), V((.19 * math.sin(a), 0, .10 + .19 * math.cos(a))), .011, T.flat("mw_ray", "#ffd21f"), c="noline"), .006), "visible_shadow", False) for i, a in enumerate((-1.9, -1.25, -.6, 0, .6, 1.25, 1.9))]
R_ = random.Random(12); IT = []
for i in range(118):
    t0 = ALL - 1 + 50 * (i / 118) ** .85; q = i % 5; s = -1 if q in (0, 1) else 1
    if q == 4: b = (R_.uniform(-1.25, .10), R_.uniform(.05, .72), BZ + .03)
    else: x = R_.uniform(-1.75, -.05) if s < 0 else R_.uniform(.92, 2.0); b = (x, R_.uniform(-1.9, -.32), .035)
    IT.append((t0, (PLT.x + R_.uniform(-.05, .05), PLT.y - .02, BZ + .10), b, R_.uniform(.75, 1.75) if q != 4 else R_.uniform(.4, 1.2), R_.uniform(.046, .062), i))
for i in range(16): IT.append((ALL + 2 * i, (PLT.x, PLT.y - .05, BZ + .10), (R_.uniform(-.1, .95), R_.uniform(-2.1, -1.35), .035), R_.uniform(1.5, 1.9), .055, 200 + i))
RAIN = Rain("ra", clear(IT, K2_, ((.67, -.02, 1.20, 1), (1.40, -.12, 1.17, 1), (-.76, -.62, 1.17, 1), (.98, -1.02, 1.0, .84))))
FEED = [Rain(f"fd{i}", [(t, (PLT.x, PLT.y - .05, BZ + .15), (0, 0, 0), 1.35, .055, 300 + i * 5 + k) for k, t in enumerate(ts)], dur=lambda h: 22) for i, ts in enumerate(((556, 570, 582), (552, 566, 580), (560, 574)))]
def feed(R, a, f):
    """pieces that end in an open mouth; returns how wide it chews"""
    m = a.ch.head.matrix_world @ V((.012, -RY - .02, -.095)); ch = 0
    for k, (o, it) in enumerate(zip(R.o, R.it)): R.it[k] = (it[0], it[1], tuple(m), *it[3:])
    R.set(f)
    for o, it in zip(R.o, R.it):
        if f >= it[0] + 22: show(o, 0); ch = max(ch, 1 if f < it[0] + 30 else 0)
    return ch
def anim(f):
    w = math.sin(f * .33); [show(o, 0) for o in (*BD, *SP, *STM, *PF, *ST, K1, BUL)]; [d.off() for d in DR]; hook = f < CUT; HB.root.location = (0, 0, -9); PD.set((0, 0, -9), 0); JN.location = (0, 0, -9); BAG.location = (0, 0, -9); show(GH, 0); show(HP, 0)
    DH.rotation_euler = (0, 0, .75 * math.sin(f * .020 - 1.2)); g = .55 + .10 * math.sin(f * .5); g += (.45 * ss(f / 10) if hook else .42 * ss((f - 200) / 14) * (1 - ss((f - 372) / 20)) + .50 * ss((f - 522) / 10)); TU.glow(g)
    for i, n in enumerate(RN): n.rotation_euler = (0, -.9 + 1.5 * g * (1, .8, 1.05, .9, .7, 1.1, .85)[i] + .10 * math.sin(f * .43 + i * 2), 0)
    for i, o in enumerate(RL): o.data.materials[0] = LAMPS[("amber", "green", "red", "off")[(i + f // 9) % 4]]
    P_ = [V((-.27 + .012 * i + .006, -.378, 1.76 + .072 * math.sin(i * .75 + f * .35) * (.5 + .5 * g))) for i in range(21)]; [T.stick(o, a, b, .0065) for o, a, b in zip(SCL, P_, P_[1:])]
    # ---------------- Percy
    ex, x, y, yaw, kw, hl, hr = "smile", PX, PY, -14, {}, None, None; walk_ = None; rel = lambda p: W3(PC, p); PC.at(x, y, yaw); rhl, rhr = V((.185, -.06, .56)), V((-.185, -.06, .56)); st = 0
    if hook:                                  # "The microwave was discovered by a melted snack!"
        nd = ss((f - 20) / 9); ex = pick(f, "smile", (22, "bs_huh"), (36, "tn_down"), (57, "pt_scream"), (72, "nervous")); yaw = -4; kw = dict(head_nod=.10 + .16 * nd - .14 * ss((f - 56) / 3), head_tilt=.07 * math.sin(f * .10) - .06 * nd, squash=1 + .04 * bump(f, 58, 4), nb=True); up = ss((f - 55) / 4); PC.at(x, y, yaw); hl = rel((.20, -.10, .60)).lerp(rel((.30, -.16, 1.02 + .02 * w)), up); hr = rel((-.20, -.10, .60)).lerp(rel((-.31, -.16, 1.02 - .02 * w)), up); st = .5 + .5 * ss((f - 30) / 40)
    elif f < FELT - 4:                        # at work: he turns the knobs of the tube
        t = (f - 96) / 26; i = int(max(0, t)) % 2; tp = V((TX + .26, TY - .20, BZ + (.44, .24)[i])); u = max(0, t) % 1; up = ss(u / .3) * (1 - ss((u - .75) / .25)); ex = pick(f, "smile", (119, "happy"), (146, "tn_glad"), (173, "smile"), (203, "tn_awe"), (229, "smile")); hi = ss((f - 146) / 6) * (1 - ss((f - 168) / 6)); yaw = lerp(-34, 6, hi); PC.at(x, y, yaw)
        kw = dict(lean=.10 * (1 - hi), head_nod=.06 * math.sin(f * .21), head_tilt=.06 * math.sin(f * .15), head_yaw=-.10 * (1 - hi)); hr = rel((-.20, -.24, .74)).lerp(V((PX - .36, PY - .12, .98)) + V((-.05 * up, 0, .06 * w * up)), 1 - hi).lerp(rel((-.30, -.20, 1.16 + .05 * math.sin(f * .7))), hi); hl = rel((.19, -.10, .58))
    elif f < CANDY:                           # something strange
        u = ss((f - 254) / 6); lk = ss((f - 276) / 6); ex = pick(f, "smile", (254, "tn_cross"), (264, "bs_huh"), (277, "tn_down"), (290, "worried")); yaw = lerp(-34, -6, u); PC.at(x, y, yaw); sh = .045 * math.sin(f * .95) * ss((f - 256) / 5) * (1 - ss((f - 290) / 5)); kw = dict(head_nod=.05 + .20 * lk, head_tilt=.09 * math.sin(f * .30), head_yaw=.10 * w * (1 - lk), lean=.03, squash=1 + .02 * math.sin(f * .95) * u); PC.at(x + sh, y, yaw + 60 * sh); hl = rel((.22, -.10, .62 + .03 * w * u)); hr = rel((-.24, -.12, .62 - .03 * w * u)); st = .6 * ss((f - 262) / 30)
    elif f < 376:                             # "The candy bar in his pocket was ... a puddle!"
        b_ = 1 - ss((f - CANDY + 1) / 9); r = ss((f - REACH + 8) / 8); pl = ss((f - WAS) / 7); op = ss((f - 346) / 3); ex = pick(f, "worried", (306, "bs_huh"), (REACH + 6, "ck_strain"), (WAS - 1, "tn_down"), (346, "pt_scream"), (366, "tn_down")); yaw = -6; PC.at(x, y, yaw); kw = dict(head_nod=.20 - .05 * op + .05 * b_, lean=.03 * b_, head_tilt=.06 * math.sin(f * .2) * (1 - b_) + .09 * math.sin(f * .30) * b_ - .05 * pl, squash=1 + .05 * bump(f, SPLAT + 1, 4), nb=f > 340)
        PC.pose(f, ex, **kw); ins = PC.lip(-.02, -.05) + V((0, 0, .035 + .012 * math.sin(f * 1.4) * (REACH < f < WAS))); hr = rel((-.24, -.12, .62)).lerp(rel((-.16, -.32, .86)), math.sin(math.pi * r) * .5).lerp(ins, r).lerp(rel((-.23, -.40, 1.02)), pl); hl = rel((.22, -.10, .62)).lerp(rel((.27, -.16, 1.06 + .02 * w)), op); st = .6 + .4 * ss((f - 305) / 30)
    elif f < DASH:                            # clean trousers for him; he has a better idea
        t = ss((f - 384) / 8); idea = ss((f - IDEA) / 5); lk = ss((f - 374) / 8); ex = pick(f, "tn_down", (386, "pt_huh"), (400, "skeptical"), (IDEA - 1, "tn_awe"), (423, "dl_joy")); yaw = lerp(lerp(-6, 40, t), 12, idea); PC.at(x, y, yaw); kw = dict(head_nod=.20 * (1 - t) + .22 * bump(f, 408, 7), head_tilt=.05 * w, bob=.03 * bump(f, IDEA + 2, 4)); hr = rel((-.23, -.40, 1.02)).lerp(rel((-.20, -.10, .60)), lk).lerp(rel((-.24, -.22, 1.30)), idea); hl = rel((.27, -.16, 1.06)).lerp(rel((.20, -.10, .60)), lk); st = 1
        if f >= IDEA: k = ss((f - IDEA) / 4) * (1 - ss((f - 427) / 3)); BUL.location = head(PC) + V((0, -.05, .32 + .015 * w)); show(BUL, 1.05 * k)
    else:
        st = 1
        if f < BACK + 34:                     # off he goes ... and back with popcorn corn
            out = f < 444; A0, A1, A2 = V((PX, PY, 0)), V((1.05, -.88, 0)), V((3.5, -.70, 0)); L1, L2 = (A1 - A0).length, (A2 - A1).length; L = L1 + L2; B1 = V((.58, -.62, 0)); LB = (A2 - B1).length
            if out: d = L * max(0, min(1, (f - DASH) / 14)) ** 1.35; p = A0.lerp(A1, d / L1) if d < L1 else A1.lerp(A2, (d - L1) / L2); m = ss((f - DASH) / 2); yaw = lerp(40, 76, min(1, d / .3)); dist = d
            else: v = min(1, max(0, (f - 446) / 13)); d = LB * (1 - (1 - v) ** 1.5); p = A2.lerp(B1, d / LB); m = 1 - ss((f - 456) / 4); yaw = lerp(-76, 8, ss((f - 453) / 6)); dist = d
            to = ss((f - 473) / 13)
            if to: d2 = (V((PX + .17, PY, 0)) - B1).length * to; p = B1.lerp(V((PX + .17, PY, 0)), to); m = math.sin(math.pi * to) ** .6; dist = d2; yaw = lerp(8, -58, ss((f - 474) / 9))
            PC.at(p.x, p.y, yaw); a1, a2 = rel((.10, -.29, .74)), rel((-.10, -.29, .74)); up = ss((f - 452) / 5) * (1 - ss((f - 468) / 8)); q = V((0, -.05, .015 + .035 * math.sin(f * .6))) * up; ex = pick(f, "dl_joy", (444, "grin"), (453, "tn_glad"), (474, "smile")); kw = dict(expr=ex, lean=.26 * m * (not to) + .03, nb=True)
            if out: walk(PC, f, p.x, p.y, yaw, dist, m, .42, **kw)
            else: walk(PC, f, p.x, p.y, yaw, dist, m, .42 if not to else .30, armL=a1 + q, armR=a2 + q, head_tilt=.07 * w * up, head_nod=-.10 * up, **kw); BAG.rotation_mode = "XYZ"; BAG.location = (PC.ch.hand_world("L") + PC.ch.hand_world("R")) / 2 + V((0, 0, -.11)) - Matrix.Rotation(PC.yaw, 3, "Z") @ V((0, .0, 0)); BAG.rotation_euler = (0, 0, PC.yaw)
            walk_ = 1
        else:                                 # pours, waits, POP
            x, y = PX + .17, PY; pr = ss((f - 487) / 7) * (1 - ss((f - 513) / 6)); dn = ss((f - 514) / 8); wt = ss((f - 522) / 7) * (1 - ss((f - POP - 0) / 3)); hap = ss((f - 545) / 6); rec = ss((f - POP) / 3) * (1 - ss((f - 547) / 8)); yaw = lerp(-58, -8, hap); x += .05 * rec; PC.at(x, y, yaw); ex = pick(f, "smile", (POUR, "tn_down"), (516, "smile"), (524, "bs_huh"), (531, "tn_cross"), (POP, "pt_scream"), (546, "dl_joy"), (572, "laugh"), (586, "dl_joy"))
            a1, a2 = rel((.10, -.29, .74)), rel((-.10, -.29, .74)); b0 = (a1 + a2) / 2 + V((0, 0, -.11)); ROT = Euler((0, 0, D2(-58))).to_quaternion(); R1 = Euler((0, D2(-118), 0)).to_quaternion(); bp = V((PLT.x + .275, PLT.y - .05, 1.055)); bq = ROT.slerp(R1, pr); bl = b0.lerp(bp, pr); bs = V((.10, .56, BZ + .004)); arc = V((0, -.02, .16 * math.sin(math.pi * dn))); bl = bl.lerp(bs, dn) + arc; bq = bq.slerp(Euler((0, 0, D2(8))).to_quaternion(), dn)
            BAG.rotation_mode = "QUATERNION"; BAG.location = bl; BAG.rotation_quaternion = bq; M = Matrix.Translation(bl) @ bq.to_matrix().to_4x4(); let = ss((f - 522) / 5); h1, h2 = M @ V((.10, -.035, .13)), M @ V((-.10, -.035, .13)); hop = .05 * abs(math.sin((f - 548) * .30)) * hap
            rl, rr = rel((.20, -.12, .60)), rel((-.17, -.24, .66)); hl = h1.lerp(rl, let); hr = h2.lerp(rr, let); hl = hl.lerp(rel((.30, -.14, 1.04)), rec).lerp(rel((.31, -.12, 1.22 + .04 * w)), hap); hr = hr.lerp(rel((-.30, -.14, 1.04)), rec).lerp(rel((-.31, -.12, 1.22 - .04 * w)), hap); lean = .06 + .10 * pr + .10 * dn * (1 - let) + .20 * wt - .18 * rec; PC.at(x, y, yaw, hop); kw = dict(lean=lean, head_nod=.10 * pr + .08 * wt - .16 * hap, head_tilt=.06 * w * hap, nb=f > 500, squash=1 - .02 * wt * math.sin(f * .8) + .05 * bump(f, POP + 1, 4))
            show(GH, ss((f - POUR - 4) / 24) * (1 - ss((f - 550) / 14))); GH.location = PLT + V((0, 0, .010))
            for i, o in enumerate(STM):          # the corn runs onto the plate
                u = ((f - POUR) / 7 + i / 16) % 1; t0 = f - u * 7; on = POUR + 1 < t0 < 512
                if on: a = M @ V((.03 * math.sin(i * 2.4), .02 * math.cos(i * 3.1), .27)); b = PLT + V((.045 * math.sin(i * 1.9), .035 * math.cos(i * 2.7), .03)); q = a.lerp(b, u); q.z = lerp(a.z, b.z, u ** 1.6); o.location = q; o.rotation_euler = (f * .4 + i, i, 0); show(o, 1)
    if not walk_: PC.pose(f, ex, armL=hl, armR=hr, **kw)
    PC.stain(st); pk = PC.pk.matrix_world
    # ---------------- the bar in the pocket
    if hook: m = .10 + .22 * ss((f - 10) / 24) + .48 * ss((f - 44) / 18); sink = .055 * ss((f - 46) / 22); ln = .05 * math.sin(f * .12) + .26 * ss((f - 34) / 24); fw = .06 + .26 * ss((f - 40) / 20); cx = pick(f, "smile", (13, "worried"), (30, "pt_ooh"), (44, "pt_scream"), (62, "ck_dizzy")); sinkz = 0
    else: m = .22 * ss((f - 206) / 36) + .55 * ss((f - 250) / 40); sink = .10 * ss((f - 262) / 36) - .10 * ss((f - WAS + 7) / 6); ln = .04 * math.sin(f * .1) + .16 * ss((f - 250) / 30); fw = .05 + .12 * ss((f - 255) / 30); cx = pick(f, "smile", (150, "happy"), (176, "smile"), (208, "tn_cross"), (222, "worried"), (250, "pt_scream"), (276, "ck_dizzy"))
    if f < WAS - 2: CB.root.matrix_world = pk @ Matrix.Translation((0, .0, -.050 - sink)) @ Matrix.Diagonal((*(lerp(1, .72, ss((f - WAS + 7) / 5)),) * 3, 1)); CB.shape(m, ln, fw, f * .10, cx, bl=int(f % 47 in (23, 24)) if cx in ("smile", "worried") else 0)
    else: CB.root.matrix_world = Matrix.Translation((0, 0, -9))
    # drips from the pocket
    if hook: L_ = [(-.050, .02 + .10 * ss((f - 6) / 36), .014), (.030, .0 + .19 * ss((f - 22) / 32), .016), (.062, .11 * ss((f - 40) / 30), .012), (-.012, .13 * ss((f - 48) / 26), .012)]
    elif f < DASH: L_ = [(-.050, .11 * ss((f - 262) / 30), .013), (.030, .19 * ss((f - 268) / 34), .015), (.062, .09 * ss((f - 284) / 30), .012), (-.012, .10 * ss((f - 300) / 30), .012)]
    else: L_ = [(-.050, .11, .013), (.030, .10, .013)]
    for d, (dx, L, r) in zip(DR, L_): d.hang(PC.lip(dx, .004), L * (1 + .03 * math.sin(f * .2 + dx * 40)), r)
    for i, (t0, dx, L) in enumerate(((50, .030, .19), (70, -.050, .12)) if hook else ((284, .030, .16), (298, .030, .19))):          # a drop lets go
        if 0 < f - t0 < 26: p = PC.lip(dx, .004); z = p.z - L - .0075 * (f - t0) ** 2 / 2 * 1.0; BD[i].location = (p.x, p.y, z); show(BD[i], 1.15 if z > 0.02 else 0)
    if (hook and f < 70) or 200 < f < 306: s_ = V((TX + .22, TY - .22, BZ + .30)); e_ = PC.lip(-.09, .05) + V((0, 0, .06)); WV.set(f, (s_ if not hook else e_ + V((-.42, .05, .03))), e_, ss((f + 5) / 5) * (1 - ss((f - 58) / 10)) if hook else ss((f - 202) / 8) * (1 - ss((f - 292) / 12)), .045, .10 if not hook else .07, .24 if not hook else .13)
    elif 520 < f: WV.set(f, (TX + .20, TY - .22, BZ + .28), (PLT.x - .10, PLT.y - .06, BZ + .12), ss((f - 522) / 6), .06, .08, .17)
    else: WV.set(f, (0, 0, 0), (1, 0, 0), 0)
    # pulled out: a long limp strand, it lets go, SPLAT
    if WAS - 4 <= f < SPLAT + 1:
        out_ = max(.12, ss((f - WAS + 4) / 7)); h = PC.ch.hand_world("R"); fr_ = max(0, f - 346); u = ss((f - WAS) / 9); z = h.z - .0215 * fr_ ** 2 / 2; HB.root.location = V((h.x + .006, h.y - .012, max(.0, z - .235 * out_))); show(HB.root, .55 + .45 * out_); HB.root.scale.z = out_ * (1 + .30 * u * (1 - ss(fr_ / 4))); HB.shape(.55 + .30 * ss((f - 348) / 7), .10 * math.sin(f * .4), .05, f * .2, "pt_scream" if fr_ else "ck_dizzy")
        if f < 351: DR[4].link(PC.lip(-.02, -.02), HB.root.location + V((0, .0, .03)), .014, .014, .03 * u, lerp(.8, .30, u))
        if f > 346: DR[3].link(h + V((0, -.01, 0)), V((h.x, h.y, max(h.z - .10 - .01 * fr_, z - .02))), .012, .006, 0, .6)
    if f >= SPLAT and f < DASH + 60 and not hook:
        q = f - SPLAT; hx = rel((-.23, -.40, 0)) if f < 376 else V((PX, PY, 0)) + Matrix.Rotation(D2(-6), 3, "Z") @ V((-.23, -.40, 0)); g_ = eo(min(1, (q + 1) / 5), 2); PD.set((hx.x, hx.y, .006), g_ * (1 + .10 * math.exp(-q / 4) * math.cos(q * 1.2)), f, .8 * math.sin(f * .07) if f > 372 else 0, 1 + .8 * math.exp(-q / 3))
        for i, o in enumerate(SP):
            if 0 <= q < 16: a = math.tau * i / 8 + .3; v = .022 + .008 * (i % 3); z = .03 + (.040 + .012 * (i % 2)) * q - .0065 * q * q / 2; o.location = (hx.x + v * q * math.cos(a), hx.y + v * q * .7 * math.sin(a), max(.012, z)); show(o, 1.1 if z > 0 else max(0, 1 - (q - 12) / 4))
    elif f >= DASH + 60 and not hook: hx = V((PX, PY, 0)) + Matrix.Rotation(D2(-6), 3, "Z") @ V((-.23, -.40, 0)); PD.set((hx.x, hx.y, .006), 1, f, -.5 if f < POP else .3 * math.sin(f * .1))
    # ---------------- the colleague with the clean trousers
    WD.hide(); RO.hide(); TN_.hide()
    if 366 <= f < 545 and not hook:
        u = max(0, min(1, (f - 366) / 32)); X0, X1 = 3.05, 1.42; d = (X0 - X1) * (u if u < .8 else .8 + .2 * eo((u - .8) / .2, 1.6)); X = X0 - d; m = 1 - ss((f - 392) / 6); yw = lerp(-72, -26, ss((f - 390) / 8)); lift_ = ss((f - 394) / 8); run_ = bump(f, 437, 7) + bump(f, 452, 6); low = ss((f - 432) / 10); lkr = ss((f - 432) / 5) * (1 - ss((f - 447) / 6))
        WD.at(X, -.12, yw); a1, a2 = (W3(WD, (sx * .125, -.33, lerp(.74, .98, lift_) - .22 * low + .008 * w)) for sx in (1, -1)); k2 = dict(expr=pick(f, "smile", (396, "happy"), (430, "bs_huh"), (444, "pt_ooh"), (456, "confused"), (480, "skeptical")), armL=a1, armR=a2, head_yaw=.75 * lkr - .25 * (1 - lkr) * lift_, head_tilt=.06 * w, head_nod=.10 * bump(f, 405, 6) + .06 * low)
        if m > .001: walk(WD, f, X, -.12, yw, d, m, .33, lean=.05 * m, **k2)
        else: WD.pose(f, **k2)
        c = (WD.ch.hand_world("L") + WD.ch.hand_world("R")) / 2; JN.location = c + V((0, 0, -.004)); JN.rotation_euler = (-.05 + .30 * run_, .05 * math.sin(f * .3) * (1 + 2 * run_), WD.yaw)
    # ---------------- popcorn all over the lab
    RAIN.set(f if not hook else -99)
    if f >= POP:
        t = f - POP; K1.location = V((PLT.x + .010 * t, PLT.y - .03 - .012 * t, BZ + .06 + .088 * t - .0038 * t * t)); K1.rotation_euler = (t * .35, t * .2, 0); show(K1, 1.5 * min(1, t / 1.5) if K1.location.z > .03 and t > 0 else 0); burst(ST, f, POP - 1, (PLT.x, PLT.y - .05, BZ + .20), .10, .30, .075, 12)
        gh = ss((f - ALL) / 34); HP.location = PLT + V((0, 0, .012)); HP.scale = (.35 + .95 * gh, .35 + .95 * gh, .3 + 1.6 * gh) if gh > 0 else (0, 0, 0)
    if f >= 545:
        for i, (a, (x_, y_, yw), t_) in enumerate(((WD, (1.40, -.12, -24), 0), (RO, (-.76, -.62, 24), 3), (TN_, (.98, -1.02, -14), 6))):
            hop = .07 * abs(math.sin((f - 548 + t_) * .27)); a.at(x_, y_, yw, hop); a.pose(f, "bs_want", head_nod=-.34, breathe=False); ch = feed(FEED[i], a, f); e_ = "bs_chewa" if ch and f % 6 < 3 else "bs_chewb" if ch else ("bs_gape", "bs_want", "bs_gape")[i]
            a.pose(f, e_, armL=W3(a, (.29, -.16, 1.10 * a.ch.scale + .05 * math.sin(f * .5 + i))), armR=W3(a, (-.29, -.16, 1.10 * a.ch.scale - .05 * math.sin(f * .5 + i))), head_nod=-.30 + .22 * ch, head_tilt=.07 * math.sin(f * .3 + i * 2), breathe=False)
    else: [r.set(-99) for r in FEED]
    # dust where he starts to run
    if DASH < f < DASH + 18: pose_puffs(PF, V((PX + .02, PY - .06, .10)), .40, (f - DASH) / 17, .10)
    if hook: camk(f, KH, 4.5, V((PX - .03, -.16, .80)))
    else: camk(f, K1_ if f < 470 else K2_, 5)
    PW.set(f, WIPE_ - 1, WIPE_ + 19)
KICKS += [(58, .35), (SPLAT, .5), (POP, .6)]
if __name__ == "__main__": run2(anim)
