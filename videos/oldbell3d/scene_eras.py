# 556-699 "It was ringing before the light BULB, before the TELEPHONE, before the first AIRPLANE!"  The same bell on the same table while the rooms of a hundred years wheel round it
import os; os.environ["BLIGHT"] = "eras"
from okit import *; from okit import _em, _hull
BULB, TEL, AIR = 604, 629, 672; TT = .56; RW = 2.45; ST5 = 108.; HW = RW * math.tan(D2(27)); KNOT = [(540, -.10), (556, -.06), (575, .03), (592, .955), (610, 1.035), (625, 1.955), (645, 2.035), (660, 2.96), (699, 3.05), (712, 3.08)]
def era(f): return gpos(f, [(t, (v, 0, 0), (0, 0, 0), 0) for t, v in KNOT])[0]
ER = [_em(f"era{k}") for k in range(7)]; WG = [_em(f"wg{k}") for k in range(7)]; OFF = [0, 1, 2, 3, .5, 1.5, 2.5]
for a, b in zip(WG, ER): a.parent = b
def rt(p, k, E): a = D2(-(k - E) * ST5); return V((p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a), p[2]))
# ---------------- five walls in a ring; only four are ever seen
def damask(bg, fg, dot):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=bg); q = w / 4
        for i in range(-1, 5):
            for j in range(4): x, y = (i + .5 + .5 * (j % 2)) * q, (j + .5) * h / 4; d.polygon([(x, y - 84), (x + 46, y), (x, y + 84), (x - 46, y)], fill=fg); d.ellipse((x - 62, y - 24, x - 22, y + 24), fill=fg); d.ellipse((x + 22, y - 24, x + 62, y + 24), fill=fg); d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=dot)
    return fn
def strp(bg, fg, li):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=bg); q = w / 5; [(d.rectangle((i * q, 0, i * q + q * .5, h), fill=fg), d.line([(i * q + q * .75, 0), (i * q + q * .75, h)], fill=li, width=7)) for i in range(5)]
    return fn
WLC = [("damask", damask("#1d5a4a", "#236a56", "#d8a84a")), ("strp1", strp("#8a2f4a", "#983855", "#e0a04a")), ("strp2", strp("#1f7f9a", "#2790aa", "#ffe08a")), ("dam2", damask("#e08a3a", "#e89a4a", "#fff0c4")), ("dam3", damask("#5a3f9a", "#6a4cb0", "#ffd23f"))]
DC = [("#5a3220", "#e0a83a"), ("#3f2340", "#ffb52e"), ("#fff0d8", "#ff9a3a"), ("#fff4e4", "#3f8fd0"), ("#3a2a6a", "#ffc23a")]
for k in range(7):
    c_ = min(k, 4); m = ot("ew" + WLC[c_][0], tex("ob_ew" + WLC[c_][0], (1000, 1000), WLC[c_][1])); dk, tr = DC[c_]; W_ = WG[k]; hl = (0, .74, .98, 2.10) if k == 3 else None
    for o in wallbits(f"w{k}", -HW - .06, HW + .06, 0, 4.4, RW, m, 1.5, hl): o.parent = W_
    q = [hb(f"da{k}", 2 * HW - .02, .07, .80, (0, RW - .02, .41), om("ed" + dk[1:], dk), .012, .010, W_), hb(f"db{k}", 2 * HW - .06, .13, .065, (0, RW - .05, .835), om("et" + tr[1:], tr), .014, .009, W_), hb(f"dc{k}", 2 * HW - .06, .12, .15, (0, RW - .05, .078), om("et" + tr[1:], tr), .014, .009, W_), hb(f"dd{k}", 2 * HW - .10, .22, .16, (0, RW - .08, 3.55), om("et" + tr[1:], tr), .03, .010, W_)]
    lth(f"col{k}", [(0, 0), (.16, 0), (.16, .10), (.115, .16), (.10, .30), (.092, 3.5), (.15, 3.6), (0, 3.6)], om("ecol", "#f4e0c0", shade=(.74, .64, .80)), (HW, RW + .0, 0), .011, W_, 32)
FLT = ot("eboards", tex("ob_eboards", (1000, 1000), lambda d, S: (d.rectangle((0, 0, *S), fill="#7a4630"), [d.rectangle((0, i * 125 + 4, S[0], i * 125 + 121), fill=("#94583a", "#8a5036")[i % 2]) for i in range(8)], [d.rectangle(((i * 370) % 1000, i * 125, (i * 370) % 1000 + 7, i * 125 + 125), fill="#6a3a28") for i in range(8)]))); FL = lathe("efl", [(0, 0), (3.6, 0), (3.6, .02), (0, .02)], FLT, "noline", 60); FL.location.z = -.022; T.uv_box(FL, 1.6); rug("rge", 0, 0, 1.28, ("#c8324a", "#ffd23f", "#8a2440"))
# ---------------- the table that never changes
lth("tbt", [(0, TT - .055), (.60, TT - .055), (.635, TT - .045), (.645, TT - .022), (.635, TT), (0, TT)], WOODD, (0, 0, 0), .011, None, 72); lth("tbl", [(0, 0), (.30, 0), (.30, .035), (.10, .09), (.060, .20), (.085, .32), (.060, .44), (.20, TT - .05), (0, TT - .05)], WOODD, (0, 0, .03), .010, None, 40); torus("tbr", .642, .010, (0, 0, TT - .022), (0, 0, 0), BRASS, c="noline", seg=72)
B = Bell("bl_"); B.put(0, 0, TT)
# ---------------- 1840s: fire, portrait
shelf("sf4", 0, RW, 1.5, 1.3, "bgbj", "#c8743a", par=WG[4], seed=31); shelf("sf5", 0, RW, 1.5, 1.3, "jbfb", "#c8743a", par=WG[5], seed=32); shelf("sf6", 0, RW, 1.5, 1.3, "bfbg", "#c8743a", par=WG[6], seed=33)
F0 = WG[0]; MAR = om("marb", "#f0dcd0", shade=(.72, .66, .84)); [hb(f"fp{i}", *a, MAR, .02, .011, F0) for i, a in enumerate(((.24, .26, 1.02, (-1.00, RW - .14, .51)), (.24, .26, 1.02, (-.12, RW - .14, .51)), (1.12, .28, .24, (-.56, RW - .14, 1.10)), (1.34, .36, .07, (-.56, RW - .16, 1.255))))]; hb("fpb", .80, .06, 1.0, (-.56, RW - .10, .49), INKT, .005, 0, F0); FI = []
for i, (x, z) in enumerate(((-.76, .20), (-.56, .30), (-.37, .22))): e = _em(f"fi{i}"); e.parent = F0; e.location = (x, RW - .17, .10); a = lth(f"fia{i}", [(0, 0), (.09, .06), (.08, .14), (0, z + .12)], FLO, (0, 0, 0), .009, e, 16); b = ell_(f"fib{i}", (.045, .03, .075), (0, -.055, .085), FLA, 0, e, None, 12, 8); a.visible_shadow = b.visible_shadow = False; FI.append(e)
hrod("log", V((-.82, RW - .22, .07)), V((-.28, RW - .22, .09)), .045, WOODD, .008, F0)
def portrait(bg, coat, hair, hat=False):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=bg); d.ellipse((w * .16, h * .66, w * .84, h * 1.4), fill=coat); d.ellipse((w * .25, h * .20, w * .75, h * .72), fill="#fbf3ea"); d.pieslice((w * .23, h * .15, w * .77, h * .68), 180, 360, fill=hair); [d.ellipse((w * .5 + s * w * .11 - 13, h * .46 - 17, w * .5 + s * w * .11 + 13, h * .46 + 17), fill="#241a30") for s in (-1, 1)]; d.arc((w * .40, h * .50, w * .60, h * .62), 20, 160, fill="#241a30", width=9); (d.rectangle((w * .28, h * .02, w * .72, h * .25), fill="#2f2540"), d.rectangle((w * .17, h * .23, w * .83, h * .29), fill="#2f2540")) if hat else None
    return fn
q = framed("po0", tex("ob_po0", (460, 560), portrait("#c88a4a", "#7a2f4a", "#8a5a3a")), .66, .80, (-.56, RW, 1.86), "#e0a83a", .06); q.parent = F0; shelf("se0", .74, RW, 1.40, .82, "bjc", "#5a3220", par=F0, seed=3); [flick(candle(f"cd{i}", (x, RW - .22, 1.29), F0, 1.15), 0) for i, x in enumerate((-1.04, -.08))]
# ---------------- 1880s: shelves, a tall clock, the first lamp hanging from its wire
F1 = WG[1]; shelf("se1", -.70, RW, 1.32, .92, "bgb", "#5a2f3a", par=F1, seed=12); shelf("se2", -.70, RW, 1.86, .92, "fbj", "#5a2f3a", par=F1, seed=13); CK = om("clk", "#a8582e", gloss=.2); hb("ck0", .46, .26, 1.75, (.80, RW - .13, .88), CK, .02, .011, F1); hb("ck1", .56, .32, .62, (.80, RW - .15, 1.95), CK, .03, .011, F1); prism("ck2", [(-.32, 2.25), (.32, 2.25), (0, 2.50)], RW - .02, .30, CK, F1, .011).location.x = .80; lth("ck3", [(0, 0), (.205, 0), (.205, .02), (0, .02)], om("face", "#fff6e0"), (.80, RW - .31, 1.95), .010, F1, 40, rot=X90); [hrod(f"ckh{i}", V((.80, RW - .340 - .005 * i, 1.95)), V((.80 + a, RW - .340 - .005 * i, 1.95 + b)), .010, INKT, 0, F1) for i, (a, b) in enumerate(((.07, .07), (-.03, .15)))]; hb("ckw", .28, .02, 1.05, (.80, RW - .262, .92), T.flat("ob_ckw", "#3a2036"), .01, .007, F1); PDL = _em("pdl"); PDL.parent = F1; PDL.location = (.80, RW - .285, 1.38); hrod("pd0", V((0, 0, 0)), V((0, 0, -.62)), .008, BRASS, .004, PDL); lth("pd1", [(0, -.012), (.075, -.012), (.075, .012), (0, .012)], BRASS, (0, 0, -.66), .007, PDL, 28, rot=X90)
LB = _em("lb"); LB.parent = ER[1]; LB.location = (0, .62, 1.80); hrod("lb0", V((0, 0, .15)), V((0, 0, 2.2)), .008, INKT, 0, LB); lth("lb1", [(0, .06), (.042, .06), (.046, .15), (.025, .175), (0, .175)], BRASS, (0, 0, 0), .007, LB, 24); BU = [lth(f"lbg{i}", [(0, -.135), (.045, -.125), (.082, -.085), (.092, -.040), (.075, .015), (.042, .062), (0, .064)], m, (0, 0, 0), .009, LB, 32) for i, m in enumerate((om("bulbo", "#a8a0c4", shade=(.7, .66, .84)), T.flat("ob_bulbn", "#fff3a0", 1.5)))]; [setattr(b, "visible_shadow", False) for b in BU]; GL = [glow(f"lgg{i}", (0, .10 + .1 * i, -.03), r, "#ffe27a", a) for i, (r, a) in enumerate(((.34, .60), (.95, .32)))]
for g in GL: g.parent = LB; g.visible_shadow = False
RY_ = [hrod(f"ray{i}", V((.150 * math.cos(a), -.12, .150 * math.sin(a) - .035)), V((.215 * math.cos(a), -.12, .215 * math.sin(a) - .035)), .010, T.flat("ob_ray", "#fff3a0", 1.4), .005, LB) for i, a in enumerate(math.tau * (j + .5) / 10 for j in range(10))]; RAYS = _em("rays"); RAYS.parent = LB; [(setattr(r, "parent", RAYS), setattr(r, "visible_shadow", False)) for r in RY_]
# ---------------- the telephone room
F2 = WG[2]; q = framed("po2", tex("ob_po2", (460, 560), portrait("#ffd88a", "#2f55a8", "#3a2a30", True)), .56, .68, (-.72, RW, 1.90), "#ffb52e", .06); q.parent = F2; q = framed("po3", tex("ob_po3", (560, 420), lambda d, S: (grad(d, S, "#8fd0f0", "#fff0c0"), d.rectangle((0, 280, 560, 420), fill="#3f8fc8"), d.polygon([(180, 300), (400, 300), (360, 350), (220, 350)], fill="#8a3f2e"), d.polygon([(285, 80), (285, 285), (150, 285)], fill="#fff6e8"), d.polygon([(300, 110), (300, 285), (400, 285)], fill="#ffe0c0"))), .62, .46, (.70, RW, 1.98), "#ff9a3a", .06); q.parent = F2; q = pot("pt2", (.92, RW - .34, .62), 1.35, "#e2466a", "#3fae6a", 9, 4); q.parent = F2; lth("std", [(0, 0), (.20, 0), (.20, .03), (.04, .06), (.035, .56), (.20, .59), (.20, .62), (0, .62)], WOODD, (.92, RW - .34, 0), .009, F2, 32); shelf("se3", -.70, RW, 1.30, .86, "jbf", "#c8743a", par=F2, seed=15)
TPH = _em("tph"); lth("tp0", [(0, 0), (.082, 0), (.086, .012), (.060, .030), (.020, .045), (.017, .22), (.026, .24), (0, .245)], om("telb", "#3a3060", gloss=.7), (0, 0, 0), .007, TPH, 32); lth("tp1", [(0, 0), (.018, 0), (.022, .03), (.050, .075), (.044, .075), (0, .035)], BRASS, (0, -.010, .252), .006, TPH, 28, rot=(D2(82), 0, 0)); TPR = _em("tpr"); lth("tr0", [(0, -.05), (.022, -.05), (.022, .035), (.040, .060), (.040, .076), (0, .076)], om("telb", "#3a3060", gloss=.7), (0, 0, 0), .006, TPR, 26); CRD = Cord("crd", 16, .0055, om("cordr", "#c8324a")) if False else None
SHT = [hrod(f"sh{i}", V((.05 * math.cos(a), 0, .05 * math.sin(a))), V((.115 * math.cos(a), 0, .115 * math.sin(a))), .0075, T.flat("ob_mkfff0a0", "#fff0a0", 1.1), .005) for i, a in enumerate((D2(148), D2(180), D2(212)))]; SHE = _em("she"); [(setattr(o, "parent", SHE), setattr(o, "visible_shadow", False)) for o in SHT]
# ---------------- the window with the flying machine
F3 = WG[3]; HOLE = (0, .74, .98, 2.10); archframe("wf3", HOLE, RW - .01, om("cream", "#fff0d8", shade=(.82, .70, .80)), r=.05, bars=0, rows=0); [setattr(o, "parent", F3) for o in list(bpy.data.objects) if o.name.startswith("wf3") and o.parent is None]
def sky(d, S):
    grad(d, S, "#3f9be8", "#7cc4f4", "#c8ecfa", "#fff0c8"); w, h = S; [[d.ellipse((x + a - r, y + b - r, x + a + r, y + b + r), fill="#ffffff") for a, b, r in ((-90, 10, 44), (-30, -20, 62), (50, -10, 54), (110, 14, 38))] for x, y in ((280, 330), (900, 240), (1010, 610), (150, 680))]; d.ellipse((-200, h - 330, 700, h + 300), fill="#7ccc5a"); d.ellipse((500, h - 250, 1500, h + 300), fill="#5ab84e"); [d.rectangle((x, h - 330, x + 70, h - 230), fill="#fff0d8") or d.polygon([(x - 14, h - 330), (x + 35, h - 385), (x + 84, h - 330)], fill="#e8583a") for x in (300, 420)]
q = picture("sky3", tex("ob_sky3", (1200, 1100), sky), 4.6, 4.2, (0, RW + 2.2, 1.9)); q.parent = F3; CT = om("curt", "#e2466a", shade=(.66, .42, .60))
for s in (-1, 1): e = _em(f"cu{s}"); e.parent = F3; e.location = (s * .97, 0, 0); q = curtain(f"cur{s}", -.27, .27, RW - .16, .72, 2.92, 4, CT, .045, om("curh", "#ffd23f")); q.parent = e; [setattr(o, "parent", e) for o in list(bpy.data.objects) if o.name.startswith(f"cur{s}f") and o.parent is None]
hrod("crod", V((-1.18, RW - .16, 2.95)), V((1.18, RW - .16, 2.95)), .028, BRASS, .009, F3)
PL = _em("pl_"); PL.parent = F3; PRD = om("plr", "#e8382f", gloss=.4); PWH = om("plw3", "#fff4dc"); lth("pl0", [(0, -.42), (.070, -.40), (.105, -.30), (.110, -.05), (.080, .20), (.035, .50), (0, .52)], PRD, (0, 0, 0), .012, PL, 30, rot=(0, -math.pi / 2, 0)); [hb(f"pw{i}", .30, .9, .028, (.16, 0, z), PWH if i else om("plw3", "#fff4dc"), .010, .011, PL) for i, z in enumerate((.26, -.10))]; [hrod(f"ps{i}", V((.16 + a, b, -.10)), V((.16 + a, b, .26)), .011, WOODD, .007, PL) for i, (a, b) in enumerate(((-.10, -.36), (.10, -.36)))]; prism("pt0", [(-.52, 0), (-.40, .0), (-.42, .20), (-.54, .22)], .02, .04, PWH, PL, .010); hb("pt1", .16, .42, .022, (-.46, 0, .02), PRD, .008, .009, PL); lth("pwh", [(0, -.02), (.075, -.02), (.075, .02), (0, .02)], INKT, (.22, -.14, -.25), .004, PL, 24, rot=X90); lth("pwi", [(0, -.024), (.035, -.024), (.035, .024), (0, .024)], PWH, (.22, -.14, -.25), 0, PL, 20, rot=X90); [hrod(f"plg{i}", V((x, -.13, -.11)), V((.22, -.13, -.25)), .010, WOODD, .006, PL) for i, x in enumerate((.12, .30))]
PLT = _em("plt"); PLT.parent = PL; PLT.location = (-.06, 0, .19); ell_("ph0", (.095, .085, .092), (0, 0, 0), om("skinp", "#fbf8f4", shade=(.84, .80, .92)), .010, PLT); ell_("ph1", (.100, .090, .070), (0, .008, .040), om("leath", "#9a5a2e"), .009, PLT); [torus(f"ph2{q}", .026, .007, (.02 + q * .032, -.084, .010), X90, BRASS, c="noline", seg=20).__setattr__("parent", PLT) for q in (-1, 1)]; [ell_(f"ph3{q}", (.010, .006, .014), (.02 + q * .032, -.086, .008), INKT, 0, PLT, None, 10, 8) for q in (-1, 1)]; SCF = [_em(f"scf{i}") for i in range(3)]
for i, e in enumerate(SCF): e.parent = PLT if i == 0 else SCF[i - 1]; e.location = (-.05, 0, -.085) if i == 0 else (-.10, 0, 0); ell_(f"scg{i}", (.062, .018, .030), (-.050, 0, 0), om("scarf", "#ffd23f"), .008, e, None, 16, 10)
PRP = _em("prp"); PRP.parent = PL; PRP.location = (.445, 0, 0); hb("pr0", .022, .06, .50, (0, 0, 0), WOODD, .008, .008, PRP); ell_("pr1", (.035, .035, .035), (.01, 0, 0), BRASS, .008, PRP); [o.__setattr__("visible_shadow", False) for o in PL.children_recursive]
finish_uv()
# ---------------- the people of each time
def gent(n, shirt, hair, seed, hat=None, hc="#3b2f52", band="#d8463c", mou=None, bow="#ff5f8a", brd=None):
    a = Act(Char(n, shirt=shirt, hair=hair, hair_style="mop"), seed); tie(a.ch, bow, bow=True); buttons(a.ch); {"top": top_hat, "bowl": bowler}[hat](a.ch, hc, band) if hat else None; moust(a.ch, mou) if mou else None; beard(a.ch, brd) if brd else None; return a
def lady(n, shirt, hair, seed): a = Act(Char(n, shirt=shirt, hair=hair), seed); bun(a.ch, hair); q = torus(n + "_col", .070, .017, (0, -.005, .165), (0, 0, 0), om("lace", "#fff6ea"), c="noline", seg=26); q.parent = a.ch.torso; _hull(q, .005, taper=0); ell_(n + "_br", (.020, .012, .024), (0, -.082, .150), om("broo", "#ff4a6a", gloss=.6), .005, a.ch.torso, None, 14, 10); return a
CAST = [[(gent("a0", "#3f56c8", "#5a3526", 4, "top", brd="#5a3526", bow="#ffc93a"), -1), (gent("a1", "#8a3f7a", "#c8602a", 9, "top", "#2f5a4a", "#ffc93a", mou="#c8602a"), 1)], [(gent("b0", "#3f8f5a", "#33262e", 5, "bowl", mou="#33262e"), -1), (lady("b1", "#e08a2e", "#7a3a22", 11), 1)], [(lady("c0", "#e2466a", "#3a2350", 6), -1), (gent("c1", "#5a4ac8", "#8a5a2a", 13, None, mou="#8a5a2a", bow="#ffc93a"), 1)], [(lady("d0", "#7a4ac8", "#d0622a", 8), -1), (gent("d1", "#1f8f7a", "#2b211e", 15, "bowl", "#8a5a3a", "#fff0c8", bow="#ff5f5f"), 1)]]
CND = _em("cnd"); CF = candle("cna", (0, 0, 0), CND, 1.0); STR = stars(8)
CAM = [(540, (0, -1.10, 1.14), (0, 0, .915), 45), (556, (0, -1.30, 1.18), (0, 0, .935), 45), (571, (.02, -2.66, 1.44), (0, .2, 1.14), 45), (600, (-.04, -2.74, 1.42), (0, .2, 1.20), 45), (631, (.05, -2.60, 1.38), (0, .2, 1.12), 45), (662, (0, -2.78, 1.46), (0, .3, 1.24), 45), (681, (0, -2.52, 1.36), (0, .2, 1.17), 45), (700, (-.05, -.98, 1.02), (-.10, 0, .955), 45), (720, (-.05, -.4, 1.0), (-.10, 0, .95), 45)]
def anim(f):
    E = era(f); v = gpos(f, CAM); a = (V(v[:3]), V(v[3:6]), v[6]); cams(f, [(f - 1, 0, f + 1, *a, *a, 0, 9, (0, .2, .9), 0)]); B.run(f); B.face(); w = math.sin(f * .15); [show(o, 0) for o in STR]
    for k in range(7): of = (OFF[k] - E) * ST5; ER[k].rotation_euler = (0, 0, D2(-of)); vis(ER[k], abs(of) < 90)
    FL.rotation_euler = (0, 0, D2(E * ST5)); [flick(e, f, i) for i, e in enumerate(FI)]; PDL.rotation_euler = (0, .18 * math.sin(f * .23), 0)
    on = ss((f - BULB + 1) / 3); lit = f >= BULB; seen = abs(1 - E) * ST5 < 90; vis(BU[0], seen and not lit); vis(BU[1], seen and lit); [show(g, (1 + .03 * math.sin(f * 1.3)) * on * (1 + .25 * bump(f, BULB + 3, 5))) for g in GL]; [vis(g, seen and lit) for g in GL]; show(RAYS, on * (1 + .10 * math.sin(f * .6))); vis(RAYS, seen and lit); LB.rotation_euler = (.03 * w, .07 * math.sin(f * .12 + 1), 0)
    pl = (f - AIR) / 15.; PL.location = (pl * 1.05 + .10, RW + 1.05, 1.66 + .08 * math.sin(f * .21) + .05 * pl); PL.rotation_euler = (.12, -.06 + .05 * math.sin(f * .19), .10); PRP.rotation_euler = (f * 1.9, 0, 0); [setattr(e, "rotation_euler", (0, .30 * math.sin(f * .8 - i * 1.1) - .04, 0)) for i, e in enumerate(SCF)]
    vis(CND, False); vis(TPH, False); vis(TPR, False); vis(SHE, False)
    for k, pair in enumerate(CAST):
        for a, q in pair:
            ang = (k - E) * ST5 + math.degrees(math.atan2(q * .49, .74)); on_ = abs(ang) < 76; vis(a.ch.root, on_)
            if not on_: continue
            rot = -(k - E) * ST5; P = lambda x, y, z: rt((x, y, z), k, E); base = P(q * .49, .74, 0); t = math.sin(f * .14 + k * 1.3 + q); a.at(base.x, base.y, rot - q * 12, -.20); nr, fr = P(q * .24, .47, .60), P(q * .66, .44, .60); ex = "smile"; look = -q; kw = dict(head_yaw=-q * .10, head_nod=.08, head_tilt=.04 * t)
            if k == 0:
                ex = ("cc_narrow" if q < 0 else "tn_awe") if f < 580 else "happy"
                if q > 0: nr = P(.335, .36, .80 + .010 * t)
            elif k == 1:
                y, n = look_at(a, P(0, .55, 1.80)); u = ss((f - 588) / 6); kw = dict(head_yaw=y * .6 * u, head_nod=lerp(.08, clamp(n, -.30, .2), u), head_tilt=.04 * t); ex = ("skeptical", "rm_puzzle")[q > 0] if not lit else ("gr_awe", "hh_star")[q > 0]; look = 0; j = bump(f, BULB + 3, 8); fr = P(q * .70, .44, .62).lerp(P(q * .72, .46, 1.12 + .03 * math.sin(f * .7)), on); nr = P(q * .24, .47, .60).lerp(P(q * .27, .42, .98 + .03 * math.sin(f * .7 + 1)), on); kw["bob"] = .04 * j
            elif k == 2:
                sh = ss((f - TEL + 3) / 4) * (1 - ss((f - 646) / 5)) 
                if q < 0: ex = "smile" if f < TEL - 2 else "pc2_yell" if f < 646 else "happy"; fr = P(-.735, .40, .74); nr = P(-.235, .62, .97 + .006 * math.sin(f * 1.9) * sh); kw = dict(head_yaw=-.22, head_nod=.02 - .06 * sh, head_tilt=.06); look = 0
                else: ex = "smile" if f < TEL else "pained" if f < 648 else "nervous"; nr = nr.lerp(P(.25, .60, 1.02), sh); fr = fr.lerp(P(.735, .60, 1.02), sh); kw = dict(head_yaw=-.10, head_nod=.05, head_tilt=.14 * sh + .02 * t)
            else:
                pw = P(PL.location.x, PL.location.y, PL.location.z); y, n = look_at(a, pw); u = ss((f - 657) / 7); kw = dict(head_yaw=clamp(y, -.95, .95) * .55 * u, head_nod=-.10 * u, head_tilt=.05 * t); lx = PL.location.x - q * .49; look = 0 if abs(lx) < .25 else (1 if lx > 0 else -1); ex = "tn_awe" if f < AIR - 4 else ("gr_awe" if q < 0 else "tn_glad"); look = eye3(lx, .3); wv = ss((f - 664) / 7); fr = fr.lerp(P(q * .74, .50, 1.20 + .05 * math.sin(f * .65 + q)), wv)
            aL, aR = (nr, fr) if q < 0 else (fr, nr); a.pose(f, ex, armL=aL, armR=aR, legs=((.09, -.26, .212), (-.09, -.26, .212)), look=look, lean=.05, nb=True, **kw)
            bpy.context.view_layer.update()
            if k == 0 and q > 0: vis(CND, True); h = a.ch.hand_world("R"); CND.location = h + V((0, 0, .008)); flick(CF, f)
            if k == 2 and q < 0:
                vis(TPH, True); vis(TPR, True); h = a.ch.hand_world("R"); TPH.location = h - V((0, 0, .13)); TPH.rotation_euler = (0, 0, D2(rot + 215)); h = a.ch.hand_world("L"); d = (a.ch.head.matrix_world.translation + V((0, 0, .0)) - h).normalized(); point_(TPR, h, d)
                if False: vis(SHE, True); m = a.ch.head.matrix_world.translation; SHE.location = rt((-.02, .30, .99), k, E); show(SHE, .75 + .25 * math.sin(f * 1.3)); SHE.rotation_euler = (0, math.pi, D2(rot))
    if BULB <= f < BULB + 17: burst(STR, f, BULB, LB.matrix_world.translation + V((0, -.2, -.04)), .26, .46, .055, 14)
KICKS += [(BULB, .35), (TEL, .4), (AIR, .3)]
if __name__ == "__main__": run2(anim)
