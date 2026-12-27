# The picture flies round the world, 827-1012. "...but pictures of that dress went everywhere! And soon, rich brides wanted one too. Then, almost all of them."
# One long set along x and one flight: printing press, roofs, the balcony of the rich, a shop window full of white, the row of white brides.
import os; os.environ["BLIGHT"] = "press"
from wkit import *; from wkit import _em, _hull
F0, F1 = 827, 1012; PIC, WENT, RICH, ONE, ALL = 834, 861, 915, 941, 983; BX_, BY_, BZ_ = 8.5, 1.55, 1.75; X0, DX, NB = 13.5, .96, 14
# ---------------- ground, sky things, houses
def grass(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#8ac458"); r = random.Random(3)
    for i in range(70): x, y = r.uniform(.03, .97) * w, r.uniform(.03, .97) * h; d.line((x, y, x + 7, y - 20), fill="#64a244", width=6); d.line((x + 12, y, x + 13, y - 24), fill="#64a244", width=6)
    for i in range(16): x, y = r.uniform(.04, .96) * w, r.uniform(.04, .96) * h; c = r.choice(("#ffffff", "#ffd23f", "#ff9ac0")); [d.ellipse((x + 9 * math.cos(a) - 7, y + 9 * math.sin(a) - 7, x + 9 * math.cos(a) + 7, y + 9 * math.sin(a) + 7), fill=c) for a in (0, 1.6, 3.1, 4.7)]
wb("cob", 25, 34, .1, (.2, 8, -.05), wt("cob", tex("wd_cob", (1400, 1400), cobble)), 2.9, c="noline"); wb("grass", 40, 34, .1, (32.4, 8, -.06), wt("pgr", tex("wd_pgrass", (1200, 1200), grass)), 3.4, c="noline")
xs = [-30 + 1.0 * i for i in range(86)]; strip("ph1", 24, xs, lambda x: 3.6 + 1.0 * math.sin(x * .30 + 1) + .4 * math.sin(x * .7), wm("ph1", "#7a8fd0", shade=(.66, .60, .86)), .04, 4); strip("ph2", 32, xs, lambda x: 7.0 + 1.6 * math.sin(x * .17 + 3), wm("ph2", "#a88ad0", shade=(.72, .64, .88)), .05, 5)
for i, (x, y, z, k) in enumerate(((-7, 30, 13, 2.2), (2, 32, 11, 2.6), (10, 30, 14, 2.4), (18, 32, 11.5, 2.4), (27, 30, 13.5, 2.6), (36, 32, 11.5, 2.4), (45, 32, 14, 2.4))): cloud(f"cl{i}", (x, y, z), k)
for i, (x, y, w, fl, c, t, r_, dc, sd) in enumerate(((2.9, 3.0, 2.6, 1, "#ffd9a0", "#8a4a34", "#d8583f", "#2f8f8a", 1), (5.5, 3.2, 2.5, 1, "#a8d8d0", "#7a4632", "#6a5aa8", "#c8323f", 2), (-3.6, 3.4, 2.6, 1, "#f6b8a0", "#8a4a34", "#c84a4a", "#2f8f5a", 3), (1.4, 7.6, 2.8, 2, "#fff0d0", "#7a4632", "#c84a4a", "#3f6fc0", 4), (4.4, 7.4, 2.8, 2, "#ffc0a0", "#8a4a34", "#d8583f", "#2f8f8a", 5), (7.4, 7.8, 2.8, 2, "#ffe08a", "#7a4632", "#6a5aa8", "#c8323f", 6), (14.6, 7.2, 2.7, 1, "#ffd9a0", "#8a4a34", "#d8583f", "#2f8f8a", 7), (27.4, 8.2, 2.7, 1, "#f6b8a0", "#7a4632", "#6a5aa8", "#3f6fc0", 8), (30.6, 8.4, 2.8, 1, "#fff0d0", "#8a4a34", "#c84a4a", "#2f8f5a", 9))): oldhouse(f"ps{i}", x, y, w, fl, c, t, r_, dc, 2, sd)
church(19.6, 6.6, .92)
for i, (x, y, k, c) in enumerate(((12.7, 6.2, 1.4, "#4f9f52"), (16.7, 5.4, 1.2, "#6fae4a"), (22.4, 5.6, 1.3, "#4f9f52"), (24.6, 7.0, 1.6, "#6fae4a"), (33.4, 7.0, 1.7, "#4f9f52"), (17.2, 9.5, 1.8, "#4f9f52"), (22.6, 10.5, 1.9, "#6fae4a"), (36.5, 7.6, 1.8, "#6fae4a"))): tree(f"pt{i}", x, y, k, c)
# hedge with flowers behind the brides, white arches
HDG = wm("hedge", "#4fae5a", shade=(.52, .58, .74)); hb("hedge", 24, .55, .78, (25.2, 1.75, .39), HDG, .10, .013)
for i in range(44): x = 13.5 + .53 * i; ell_(f"hf{i}", (.055,) * 3, (x, 1.45 - .012 * (i % 2), .30 + .36 * ((i * 7) % 5) / 4), wm("fl" + ("ff7fa8", "ffd23f", "ffffff")[i % 3], "#" + ("ff7fa8", "ffd23f", "ffffff")[i % 3]), .008, None, None, 12, 8)
# ---------------- printing workshop, open to the street
def brick(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#a85a4a"); a, b = w / 5, h / 9; r = random.Random(2)
    for j in range(9):
        for i in range(-1, 6): x = (i + .5 * (j % 2)) * a; d.rectangle((x + 6, j * b + 6, x + a - 6, j * b + b - 6), fill=r.choice(("#d87a5a", "#cc6e52", "#e08664")))
wb("shw", 3.9, .2, 3.2, (-.55, 1.75, 1.6), wt("brick", tex("wd_brick", (900, 900), brick)), 1.7, c="noline"); WDK = wm("beam", "#8a4a34"); [hb(f"shp{x}", .16, .16, 3.0, (x, -.05 if x > 1 else .5, 1.5), WDK, .02, .012) for x in (-2.45, 1.36)]; hb("shb", 4.05, .16, .18, (-.55, .1, 3.06), WDK, .02, .012); hb("shr", 4.3, 2.4, .12, (-.55, .85, 3.30), wm("shroof", "#d8583f"), .03, .016, None, (.16, 0, 0))
def dresspic(d, S):
    w, h = S; I = "#4a3048"; d.rectangle((0, 0, w, h), fill="#fff3d4"); d.rectangle((14, 14, w - 14, h - 14), outline="#c8842a", width=10); d.ellipse((w * .10, h * .10, w * .90, h * .90), fill="#5fb0e8", outline=I, width=8); x = w / 2
    d.polygon([(x - w * .07, h * .40), (x - w * .09, h * .52), (x - w * .30, h * .84), (x + w * .30, h * .84), (x + w * .09, h * .52), (x + w * .07, h * .40)], fill="#ffffff", outline=I, width=7); d.line([(x - w * .25 + i * w * .05, h * .74 + (12 if i % 2 else -6)) for i in range(11)], fill="#d9a65c", width=8); d.ellipse((x - w * .14, h * .36, x + w * .14, h * .45), fill="#ffffff", outline=I, width=7); d.polygon([(x - w * .16, h * .20), (x - w * .22, h * .48), (x + w * .22, h * .48), (x + w * .16, h * .20)], fill="#eaf4ff"); d.ellipse((x - w * .14, h * .36, x + w * .14, h * .45), fill="#ffffff", outline=I, width=7)
    d.ellipse((x - w * .125, h * .175, x + w * .125, h * .375), fill="#fffaf4", outline=I, width=7); d.pieslice((x - w * .13, h * .165, x + w * .13, h * .36), 190, 350, fill="#7a4a30"); [d.ellipse((x + w * .125 * math.cos(a) - 13, h * .235 + h * .055 * math.sin(a) - 13, x + w * .125 * math.cos(a) + 13, h * .235 + h * .055 * math.sin(a) + 13), fill="#ffffff", outline="#4fae5a", width=5) for a in (math.pi + math.pi * i / 6 for i in range(7))]; [d.ellipse((x + s * w * .05 - 6, h * .28 - 8, x + s * w * .05 + 6, h * .28 + 8), fill=I) for s in (-1, 1)]; d.arc((x - w * .05, h * .28, x + w * .05, h * .33), 20, 160, fill=I, width=6)
DP = wt("dpic", tex("wd_dpic", (440, 560), dresspic), (.86, .80, .94)); SW_, SHH = .36, .46
class Leaf:
    """printed sheet that can lie, hang or flap like a bird"""
    def __init__(s, n, k=1.): s.k = k; s.g = Skin(n, 11, 7, DP, closed=False, ol=.0075, t=.006, uv=True)
    def set(s, p, R, flap=0., curl=0.):
        u = np.linspace(-.5, .5, 11)[::-1]; a = abs(flap) * np.abs(u) * 2 * .5 + abs(flap) * .5; w = SW_ * s.k; x = np.sign(u) * np.abs(u) * w * np.cos(np.clip(a, 0, 1.4)); up = np.abs(u) * w * math.copysign(1, flap) * np.sin(np.clip(a, 0, 1.4)); v = np.linspace(.5, -.5, 7); G = np.zeros((7, 11, 3)); G[:, :, 0] = x[None]; G[:, :, 2] = (v * SHH * s.k)[:, None]; G[:, :, 1] = -up[None] - (curl * v ** 2)[:, None]; M = np.array(R.to_matrix()); s.g.set(G @ M.T + np.array(p)[None, None])
Q = lambda x, y, z: Euler((x, y, z)).to_quaternion()
from mathutils import Euler
for i, x in enumerate((-2.0, -1.45, -.90, .72)): l = Leaf(f"dry{i}"); l.set(V((x, 1.40, 2.10 - .05 * math.sin(i))), Q(0, .05 * (-1) ** i, 0), 0, .03); [hb(f"dpg{i}{s}", .03, .035, .08, (x + s * .13, 1.385, 2.33), wm("peg", "#ff8a4a"), .006, .005) for s in (-1, 1)]
tubeobj("dryl", sagline((-2.4, 1.40, 2.37), (1.3, 1.40, 2.37), .025, 14), .009, INKT, 0)
IR = wm("iron2", "#3f7fb0", gloss=.35); IRD = wm("iron3", "#2c4a78", gloss=.3)
for x in (-.30, .90): hb(f"prl{x}", .10, .56, .80, (x, .12, .40), IR, .03, .012); hb(f"prf{x}", .16, .72, .07, (x, .12, .035), IRD, .02, .010)
hb("prb", 1.36, .60, .12, (.30, .12, .84), IR, .03, .012); hb("prb2", 1.10, .10, .30, (.30, -.10, .62), IRD, .02, .010); [ell_(f"prn{i}", (.022, .014, .022), (-.13 + .215 * i, -.158, .62), GOLDM, .005) for i in range(5)]
for s in (-1, 1): hb(f"prs{s}", .30, .07, .52, (.26, .12 + s * .27, 1.10), IR, .05, .011)
CYL = _em("cyl"); CYL.location = (.26, .12, 1.12); A(CYL, lth("cylb", [(0, -.22), (.17, -.22), (.17, .22), (0, .22)], wm("cylw", "#fff0d8"), (0, 0, 0), 0, None, 32, rot=X90), .009); [A(CYL, hb(f"cyls{i}", .36, .43, .035, (0, 0, 0), wm("cyls", "#ff8a3a"), .005, 0, None, (0, a, 0)), 0) for i, a in enumerate((0, math.pi / 2))]
hb("tray", .52, .46, .035, (.84, .12, 1.02), GOLDM, .012, .009, None, (0, -.24, 0)); hb("stk", .40, .40, .16, (-.10, .14, .99), wm("page", "#fff8e8"), .008, .009); lth("ink", [(0, 0), (.055, 0), (.055, .10), (0, .10)], wm("inkp", "#5a4ab0"), (-.19, .05, 1.07), .008, None, 20)
WC = V((-.40, -.30, .94)); WH_ = _em("wheel"); WH_.location = WC; A(WH_, torus("whr", .33, .034, (0, 0, 0), X90, wm("whl", "#e8483a", gloss=.3), c="noline", seg=48, rs=12), .009); [A(WH_, hrod(f"whs{i}", V((0, 0, 0)), V((.32 * math.cos(a), 0, .32 * math.sin(a))), .017, wm("whl", "#e8483a", gloss=.3), 0), .006) for i, a in enumerate(math.tau * k / 6 for k in range(6))]; A(WH_, ell_("whc", (.06, .05, .06), (0, 0, 0), GOLDM, 0), .008); hrod("whax", V((-.40, -.30, .94)), V((-.40, .15, .94)), .024, IRD, .007); KNR = .145; KN = _em("knob"); hrod("knb", V((0, .0, 0)), V((0, -.10, 0)), .020, WDK, .006, KN); KN.parent = None
# ---------------- mansion with the balcony, the shop
MW_ = wm("mans", "#ffc8b0", shade=(.74, .60, .80)); MT_ = wm("manst", "#fff4e4", shade=(.76, .70, .88)); hb("man", 3.7, 2.2, 4.9, (BX_, 3.45, 2.45), MW_, .02, .022); hb("mant", 4.0, 2.5, .24, (BX_, 3.45, 5.0), MT_, .04, .018); hb("manb", 3.8, 2.3, .40, (BX_, 3.45, .20), MT_, .03, .014); hb("manm", 3.78, .16, .16, (BX_, 2.32, 1.62), MT_, .02, .012)
def arc_(w, z0, z1, n=12): return [(-w, z0), (-w, z1)] + [(-w * math.cos(math.pi * i / n), z1 + w * math.sin(math.pi * i / n)) for i in range(1, n)] + [(w, z1), (w, z0)]
for i, x in enumerate((-1.25, 0, 1.25)): CK.prism(f"mw{i}", [(p + BX_ + x, z) for p, z in arc_(.42, BZ_ + .01, 3.35)], 2.27, .10, T.flat("wd_mwin", "#ffdf90", 1.05), None, 0); tubeobj(f"mwf{i}", [V((p + BX_ + x, 2.26, z)) for p, z in arc_(.46, BZ_ + .02, 3.35)], .055, MT_, .012, None, 8); hrod(f"mwv{i}", V((BX_ + x, 2.205, BZ_)), V((BX_ + x, 2.205, 3.76)), .018, MT_, .007); hrod(f"mwh{i}", V((BX_ + x - .42, 2.20, 2.75)), V((BX_ + x + .42, 2.20, 2.75)), .018, MT_, .007); CK.prism(f"mg{i}", [(p + BX_ + x, z) for p, z in arc_(.36, .42, 1.05)], 2.27, .10, wm("mgw", "#6fb8e8", gloss=.3), None, .012)
hb("balc", 3.5, 1.30, .16, (BX_, 1.70, BZ_ - .08), MT_, .03, .014); hb("balr", 3.5, .12, .09, (BX_, 1.10, BZ_ + .52), MT_, .02, .012); [lth(f"bab{i}", [(0, 0), (.04, 0), (.062, .15), (.030, .32), (.045, .49), (0, .49)], MT_, (BX_ - 1.62 + .27 * i, 1.10, BZ_), .009, None, 14) for i in range(13)]; [CK.prism(f"bcn{x}", [(1.15, BZ_ - .16), (2.36, BZ_ - .16), (2.36, BZ_ - .62)], 0, .16, MT_, None, .012).__setattr__("rotation_euler", (0, 0, 0)) if False else hb(f"bcn{x}", .18, .70, .30, (BX_ + x, 1.98, BZ_ - .30), MT_, .06, .012) for x in (-1.4, 1.4)]
for i, x in enumerate((-1.45, 0, 1.45)): blob(f"bfl{i}", [((a, 0, .02 * (k % 2)), (.12, .10, .10), O_) for k, a in enumerate((-.22, -.08, .08, .22))], wm("leaf4fae5a", "#4fae5a", shade=(.52, .58, .74)), .010, None).location = (BX_ + x, 1.02, BZ_ + .40) if i != 1 else (BX_, 1.02, BZ_ + .40); [ell_(f"bfo{i}{k}", (.042,) * 3, (BX_ + x + a, .925, BZ_ + .41 + .05 * (k % 2)), wm("flff7fa8", "#ff7fa8"), .007, None, None, 12, 8) for k, a in enumerate((-.24, -.12, 0, .12, .24))]
SX_ = 12.0; hb("shop", 2.9, 1.6, 3.0, (SX_, 3.0, 1.5), wm("shopw", "#2fa0a0", shade=(.62, .58, .80)), .02, .018); hb("shopt", 3.1, 1.8, .22, (SX_, 3.0, 3.05), MT_, .03, .014); wb("shopg", 2.4, .04, 1.75, (SX_, 2.165, 1.32), T.flat("wd_shopg", "#ffe7ac", 1.05), None, c="noline"); tubeobj("shopf", [V((SX_ + a, 2.14, z)) for a, z in ((-1.2, .45), (-1.2, 2.2), (1.2, 2.2), (1.2, .45))], .055, GOLDM, .011, None, 8, closed=True); awning("aw", SX_, 2.15, 2.72, 2.9, "#e8486a"); hb("shst", 2.7, .95, .16, (SX_, 1.62, .08), MT_, .03, .013)
FM = [Form(f"fm{i}", (SX_ - .86 + .86 * i, 1.58, .16), "#fffdf8", ("#ffd9e2", None, "#ffe0a0")[i], (1.0, 1.12, 1.0)[i], i == 1, True, 1.12) for i in range(3)]
finish_uv()
# ---------------- cast
PR = Act(Char("pr", shirt="#ff8a3a", hair="#5a3526", hair_style="none", moustache=True), 6); peak_cap(PR.ch, "#2f6fc0", "#ffd23f", "#1f3f80", brass=False); apron(PR.ch, "#fff0d0")
L1 = woman("l1", "#7a3fc8", "#c2602a", 5, "#ffc62e", "#ffc62e", "none", .98, nu=60); bighat(L1.ch, "#5a2f9a", "#ffc62e", "#ff8fb0"); L2 = woman("l2", "#1f9f96", "#3a2a30", 9, "#ffe08a", "#ffe08a", "none", .98, nu=60); bighat(L2.ch, "#d8324a", "#ffe08a", "#ffffff"); LP = [(BX_ - .74, BY_), (BX_ + .70, BY_)]; TC = (916, 936)
for L_ in (L1, L2): [ell_(f"{L_.ch.name}_pl{i}", (.018,) * 3, (.120 * math.sin(a), -.118 * math.cos(a) - .012, .170 - .012 * math.cos(a)), wm("pearl", "#ffffff", gloss=.6), .004, L_.ch.torso, None, 10, 8) for i, a in enumerate(D2(-80 + 20 * k) for k in range(9))]
HC = ("#8a4a26", "#33262e", "#d9843a", "#5a3526", "#c2502a", "#e0b050", "#3a2a30"); SC = ("#ffd9e2", "#cfe6ff", "#ffe6a8", "#d8f0d0", "#ffd0b8"); BR = []
for i in range(NB):
    a = woman(f"b{i}", "#fffdf8", HC[i % 7], 5 + 3 * i, None, SC[i % 5], ("part", "bun", "part", "up")[i % 4], (.96, 1.1, 1.0)[i % 3], (1., .95, 1.03, .98)[i % 4], i % 3 == 1, True, nu=48)
    if i % 4 != 3: a.ve = Veil(a.ch, "#fff6ea", (.60, .70, .52)[i % 3])
    if i % 4 != 3: wreath(a.ch, .60, 1.14, 9, ("#ffffff", "#ffb0c8", "#ffe08a")[i % 3], ("#ff9a2a", "#ffffff", "#ff7fa8")[i % 3])
    q = _em(f"bk{i}"); c = ("#ff5f8a", "#ffc62e", "#ffffff", "#ff8a4a", "#b48af0")[i % 5]; blob(f"bkl{i}", [((.05 * math.cos(t), .045 * math.sin(t), .015), (.05, .05, .045), O_) for t in (math.tau * k / 5 for k in range(5))], wm("leaf4fae5a", "#4fae5a", shade=(.52, .58, .74)), .008, q); blob(f"bkf{i}", [((.045 * math.cos(t), -.025 + .035 * math.sin(t), .055 + .02 * math.sin(t)), (.036,) * 3, O_) for t in (math.tau * k / 6 for k in range(6))] + [((0, -.04, .075), (.036,) * 3, O_)], wm("fl" + c[1:], c), .007, q); BR.append((a, q))
NL = 13; LF = [Leaf(f"lf{i}") for i in range(NL)]; ST = stars(8); HEA = [heart(f"hx{i}", ("#ff4f7a", "#ff8fb4")[i % 2]) for i in range(6)] if "heart" in globals() else []; PT = petals(40, "pp", ("#ffffff", "#ffc0d0", "#ffe08a"))
def cr(P_, u):
    """smooth curve through points, u 0..1"""
    n = len(P_) - 1; x = clamp(u) * n; i = min(int(x), n - 1); t = x - i; p = [V(P_[max(0, min(n, i + k))]) for k in (-1, 0, 1, 2)]; return .5 * (2 * p[1] + (p[2] - p[0]) * t + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * t * t + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * t ** 3)
OUT = V((.80, .10, 1.10))
def held(k, f): a = (L1, L2)[k]; return wpt(a, (0, -.345, .74 + .012 * math.sin(f * .2 + k))), Q(-.10, .04 * math.sin(f * .15 + k), a.yaw)
def leaves(f):
    for i, l in enumerate(LF):
        r = random.Random(i + 3); t0 = PIC + 1 + 4.2 * i; t = f - t0; lk = {5: 0, 8: 1}.get(i)
        if t < 0: l.g.vis(False); continue
        l.g.vis(True); u = t / 7; q0 = Q(-1.25, -.24, 0); q1 = Q(-.62, -.35, .25)
        if u < 1: l.set(V((.42, .12, 1.13)).lerp(OUT, u) + V((0, 0, .10 * u * u)), q0, 0, .05 * u); continue
        p0 = OUT + V((0, 0, .10))
        if lk is None: T_ = 104; j = i % 4; P_ = [p0, (1.5, -.1 - .15 * j, 1.75), (2.7 + .2 * j, -.2 + .3 * j, 2.65 + .22 * j), (4.6, .2 + .3 * j, 3.45 + .26 * j), (6.8, .5 + .4 * j, 4.15 + .28 * j), (9.4, 1.0, 4.9 + .3 * j), (12.5, 1.6, 6.4 + .3 * j), (16, 2.4, 9.5)]; v = (t - 7) / T_
        else: T_ = TC[lk] - t0 - 7; h, hq = held(lk, f); P_ = [p0, (1.6, -.4, 1.75), (3.0, -.5, 2.75), (5.0, -.3, 3.55), (h.x - 1.25, .45, 4.05), (h.x - .80, .85, 3.35), (h.x - .56, .95, 2.62), h]; v = (t - 7) / T_
        e = cr(P_, v); bl = ss((v - .80) / .20) if lk is not None else 0; fl = (.55 * math.sin(f * .62 + i * 1.9) + .16) * ss((t - 7) / 6) * (1 - bl); q = q0.slerp(Q(-.95 + .15 * math.sin(f * .1 + i), -.25 + .22 * math.sin(f * .13 + i * 2), .30 * math.sin(f * .09 + i)), ss((t - 7) / 8))
        if lk is not None: q = q.slerp(hq, bl); e = h if v >= 1 else e
        l.set(e + V((0, 0, .06 * math.sin(f * .62 + i * 1.9 + 1.4) * ss((t - 7) / 6) * (1 - bl))), q, fl, .03 * (1 - bl) + .012)
        if v > 1 and lk is None: l.g.vis(False)
def printer(f):
    an = (f - 827) * .30; WH_.rotation_euler = (0, an, 0); CYL.rotation_euler = (0, an, 0); k = WC + V((KNR * math.cos(an), -.045, -KNR * math.sin(an))); KN.location = k; hd = k + V((0, -.085, 0)); a = PR; a.at(-.83, -.26, 34); s = math.sin(an); lk = ss((f - 846) / 7); a.pose(f, "ck_strain" if f < 838 else "cc_teeth" if f < 850 else "dl_joy", armL=V(hd), armR=tuple(V((-.24, -.10, .64)).lerp(V((-.36, -.12, 1.10 + .05 * math.sin(f * .5))), lk)), lean=.03 * s, bob=.012 * s, head_yaw=.25 * (1 - lk) - .15 * lk, head_nod=.12 * (1 - lk) - .14 * lk, head_tilt=.05 * s, nb=True)
def ladies(f):
    for k, (a, (x, y)) in enumerate(zip((L1, L2), LP)):
        tc = TC[k]; w = math.sin(f * .15 + 2 * k); rc = ss((f - tc + 22) / 9); g = ss((f - tc) / 3); a.at(x, y, (10, -14)[k], BZ_ + .035 * abs(math.sin(f * .33)) * ss((f - ONE - 4 * k) / 6) * (f < 962)); up1, up2 = V((.30, -.26, .98)), V((-.32, -.22, .96)); h1, h2 = V((.165, -.35, .74)), V((-.165, -.35, .74)); r1, r2 = V((.13, -.28, .76)), V((-.13, -.28, .76)); near = ss((f - tc + 7) / 7)
        A1, A2 = r1.lerp(up1, rc).lerp(h1, near), r2.lerp(up2, rc).lerp(h2, near); a.pose(f, "smug" if f < tc - 22 else "hh_star" if f < tc + 1 else "rm_adore" if f < ONE + 3 * k else "dl_joy", armL=tuple(A1), armR=tuple(A2), head_yaw=-.55 * rc * (1 - near) + .10 * w * near, head_nod=-.22 * rc * (1 - near) + .06 * near, head_tilt=.07 * w, nb=True); a.cloth(sway=(.03 * w, 0))
    for i, o in enumerate(HEA): u = (f - TC[i % 2] - 3 - 4 * (i // 2)) / 26; x = LP[i % 2][0]; o.location = (x + (.36 + .05 * (i // 2)) * (-1) ** (i // 2 + i), BY_ - .1, BZ_ + .95 + .65 * u); show(o, 1.0 * math.sin(math.pi * u) ** .6 if 0 < u < 1 else 0)
def brides(f, c):
    for i, (a, q) in enumerate(BR):
        x = X0 + DX * i; y = .30 + .16 * (i % 2); dx = c.x + 1.15 - x; n = math.exp(-(dx / .95) ** 2); yaw = clamp(math.degrees(math.atan2(c.x - x, y - c.y)) * .62, -48, 40); w = math.sin(f * .17 + 1.3 * i); hp = abs(math.sin(f * .27 + .9 * i)); a.at(x, y, yaw, .07 * hp * n); L = V((.11, -.29, .76)).lerp(V((.30, -.18, 1.12)), n if i % 2 else 0); R = V((-.11, -.29, .76)).lerp(V((-.30, -.18, 1.12)), n if i % 2 == 0 else 0)
        a.pose(f, ("rm_adore", "happy", "dl_joy", "tn_glad", "laugh")[i % 5], armL=tuple(L), armR=tuple(R), head_tilt=.07 * w, head_yaw=.05 * w, legs=((.085, 0, .05 * hp * n), (-.085, 0, .05 * hp * n))); a.cloth(sway=(.022 * w, 0), flare=.05 * n * hp, vs=.03 * w, vl=.06 * n * hp); s = "R" if i % 2 == 0 else "L"; q.location = wpt(a, (R if s == "R" else L) + V((0, -.03, .035))); q.rotation_euler = (.25, .1 * w, D2(yaw)); q.scale = (1.05,) * 3
PATH = [(812, (-1.0, -5.0, 1.45), (-.34, .2, 1.05), 45), (832, (-.55, -4.6, 1.30), (-.26, .1, 1.06), 45), (849, (-.10, -4.5, 1.38), (-.10, .1, 1.18), 45), (862, (.80, -4.4, 1.95), (1.00, .4, 1.72), 45), (876, (2.7, -4.6, 3.1), (3.1, 1.2, 2.85), 45), (892, (5.0, -4.5, 3.6), (5.6, 1.4, 3.20), 45), (907, (7.2, -3.5, 3.05), (7.75, 1.5, 2.72), 45), (922, (8.15, -3.25, 2.85), (8.36, 1.5, 2.66), 45), (944, (8.75, -3.15, 2.75), (8.74, 1.5, 2.62), 45), (962, (11.0, -3.7, 1.85), (11.7, 1.3, 1.35), 45), (980, (13.5, -3.0, 1.30), (14.9, .3, 1.02), 45), (1000, (17.2, -2.85, 1.22), (18.7, .3, 1.0), 45), (1012, (18.9, -2.75, 1.42), (21.0, .4, .98), 45), (1030, (21.0, -2.8, 1.7), (23.4, .5, .95), 45)]
def anim(f):
    [show(o, 0) for o in ST]; c = V(gpos(f, PATH)[0:3]) if len(gpos(f, PATH)) > 6 else V(gpos(f, PATH)[0:3]); printer(f); ladies(f); leaves(f); brides(f, c)
    rain(PT, f, 13.2, 25.5, .95, 1.30, 3.4, .022, 0, 5); burst(ST, f, 853, V((.86, .30, 1.45)), .40, .70, .08, 16) if f >= 853 and f < 880 else burst(ST, f, ONE, V((BX_ + .70, BY_ + .35, BZ_ + 1.12)), .50, .80, .08, 16) if f >= ONE else None
    glide(f, PATH, 0, 8, V((c.x + .5, 1.4 if 885 < f < 955 else .2, 1.)))
KICKS += [(WENT, .25), (TC[0], .25), (ONE, .25), (ALL, .3)]
if __name__ == "__main__": run2(anim)
