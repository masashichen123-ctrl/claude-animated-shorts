# Spencer's laboratory in 1968. Frames 144-412: "In 1968, a scientist named Spencer wanted a super strong glue. He got ... this. It sticks. It peels off. It sticks again. Useless!"
import os; os.environ["BLIGHT"] = "shop"
from kit import *; from kit import _em, _hull, _cyl
BZ = .62; YW = 1.30; CY = .26; PLATE = 1.14; SX, SY = .39, -.13; DROP, LAND, GRAB, ST1, PEEL, CATCH, ST2, FLOP = 273, 281, 299, 308, 341, 346, 362, 388
# ---------------- set
def wp(d, S):
    d.rectangle((0, 0, *S), fill="#2fa866"); q = 256
    for i in range(-1, 5):
        for j in range(-1, 5): x, y = i * q + (j % 2) * 128, j * q; [d.ellipse((x + 128 - r, y + 128 - r, x + 128 + r, y + 128 + r), fill=c) for r, c in ((104, "#3cb974"), (72, "#2fa866"), (40, "#4cc684"))]
WL = ttex("lbw", tex("sn_lbw", (1024, 1024), wp)); FL = ttex("lbf", tex("sn_lbf", (1024, 1024), lambda d, S: [d.rectangle((i * 256, j * 256, i * 256 + 256, j * 256 + 256), fill=("#ffe2b0", "#ff9d55")[(i + j) % 2]) for i in range(4) for j in range(4)])); TL = ttex("lbt", tex("sn_lbt", (1024, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#c9b8d8"), [d.rounded_rectangle((i * 128 + 5, j * 128 + 5, i * 128 + 123, j * 128 + 123), 10, fill=("#fff3e2", "#ffeacf")[(i * 3 + j * 5) % 3 == 0]) for i in range(8) for j in range(4)]))); TR = mt("lbtrim", "#ff8a3d")
wall("w", -3.8, 4.2, YW, 4.4, WL, 1.35); floor("fl", -3.8, 4.2, -6, YW + .1, FL, 1.9); o = T.box("tl", (8.0, .09, .96), (.2, YW, .47), TL, c="noline"); T.uv_box(o, 1.5); strip("ra", -3.8, 4.2, YW, .98, .08, .14, TR); strip("sk", -3.8, 4.2, YW, .06, .16, .13, TR); strip("co", -3.8, 4.2, YW, 3.45, .16, .22, TR)
# bench
BT, BB, BD_ = mt("bt", "#fff3e0"), mt("bb", "#8a5be0"), mt("bd", "#a57bf0"); hb("bnt", 1.62, .84, .06, (-.42, .46, BZ - .03), BT, .012, .010); hb("bnb", 1.50, .70, .58, (-.42, .48, .27), BB, .015, .010); hb("bnf", 1.44, .66, .10, (-.42, .52, .02), mt("bfk", "#3a2f6c"), .01, .007)
for i in range(3): hb(f"bdr{i}", .43, .05, .17, (-.91 + .49 * i, .125, .45), BD_, .014, .006); hb(f"bdq{i}", .43, .05, .22, (-.91 + .49 * i, .125, .215), BD_, .014, .006); [lth(f"bk{i}{z}", [(0, 0), (.024, 0), (.024, .02), (0, .03)], GLD, (-.91 + .49 * i, .102, z), .005, None, 18, rot=X90) for z in (.45, .24)]
# the test stand
STM_ = STEEL2; hb("sdb", .30, .20, .03, (.02, .66, BZ + .012), mt("stb", "#3a4fb8"), .010, .007); hrod("sdp", V((.02, .66, BZ + .01)), V((.02, .66, PLATE + .16)), .016, STM_, .007); hrod("sda", V((.02, .68, PLATE + .055)), V((-.045, .30, PLATE + .055)), .014, STM_, .006); hb("sdt", .32, .28, .040, (-.055, CY, PLATE + .020), mt("pltw", "#ffb14a"), .008, .008)
# flask over a flame, tripod
FX, FY = -.64, .30; [hrod(f"tr{i}", V((FX + .10 * math.cos(a), FY + .10 * math.sin(a), BZ - .01)), V((FX + .085 * math.cos(a), FY + .085 * math.sin(a), BZ + .10)), .010, STM_, .005) for i, a in enumerate((-2.4, -.7, 1.57))]; lth("trr", [(.075, 0), (.105, 0), (.105, .014), (.075, .014)], STM_, (FX, FY, BZ + .095), .005); lth("bur", [(0, -.01), (.040, -.01), (.034, .02), (.014, .03), (.014, .05), (0, .05)], GLD, (FX, FY, BZ), .005); FLM = T.ell("flm", (.022, .022, .036), (FX, FY, BZ + .073), T.flat("flm", "#4fd0ff", 1.3), c="noline", seg=16, rings=10); FLM.visible_shadow = False
FK = flask("fk", .88); FK.location = (FX, FY, BZ + .108); RODG = hrod("rg", V((0, 0, 0)), V((0, 0, .36)), .0085, mt("grod", "#eaf8ff", gloss=.6), .005); RODG.rotation_mode = "QUATERNION"
BU = [T.ell(f"bu{i}", (.016 + .006 * (i % 3),) * 3, (0, 0, 0), GOO2, c="noline", seg=16, rings=10) for i in range(10)]; [_hull(o, .005, taper=0) for o in BU]; [setattr(o, "visible_shadow", False) for o in BU]
# things around: rack of tubes, jar, papers, wall board, calendar, shelves, door
RK = _em("rk"); RK.location = (-1.02, .55, BZ); hb("rka", .30, .09, .02, (0, 0, .012), mt("rkw", "#c9753a"), .004, .005, RK); hb("rkb", .30, .09, .02, (0, 0, .125), mt("rkw", "#c9753a"), .004, .005, RK); [lth(f"rkt{i}", [(0, .025), (.016, .032), (.018, .19), (0, .19)], mt("rk" + c[1:], c, gloss=.6), (-.105 + .07 * i, 0, 0), .005, RK, 18) for i, c in enumerate(("#ff6fae", "#7fe0ff", "#ffd84a", "#ff9a4a"))]
JR = jar("jr"); JR.location = (.24, .62, BZ + .002)
def chalk(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#2b3f8f"); I, Y, R = "#fff6d8", "#ffd84a", "#ff8fb8"
    P_ = [(w * (.18 + .14 * i), h * (.38 if i % 2 else .54)) for i in range(5)]; d.line(P_, fill=I, width=12, joint="curve"); [d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=c, outline=I, width=7) for (x, y), c in zip(P_, (R, Y, R, Y, R))]
    d.line((w * .82, h * .20, w * .82, h * .70), fill=Y, width=12); d.polygon([(w * .82, h * .12), (w * .77, h * .24), (w * .87, h * .24)], fill=Y); [_w(d, w, h, y) for y in (.76, .88)]
def _w(d, w, h, y): d.line([(w * (.12 + .5 * i / 40), h * y + 9 * math.sin(i * .9)) for i in range(41)], fill="#fff6d8", width=9)
framed("bd", tex("sn_board", (1000, 760), chalk), 1.05, .80, (-1.38, YW, 1.90), "#c9753a", .05)
CAL = framed("cal", tex("sn_cal", (560, 640), lambda d, S: (d.rectangle((0, 0, *S), fill="#fffaf0"), d.rectangle((0, 0, 560, 250), fill="#e8352f"), word(d, (560, 250), "1968", "#fffaf0", .78, .03), [d.rounded_rectangle((44 + 70 * i, 290 + 66 * j, 92 + 70 * i, 334 + 66 * j), 8, fill="#ff9d55" if (i, j) == (3, 2) else "#d8cfe8") for i in range(7) for j in range(5)])), .50, .57, (-.20, YW, 1.93), "#ffd23f", .04)
ledge("sh", .42, 1.62, YW, 1.92, mt("shw", "#c9753a"), .28); bottles("bo", .56, 1.46, YW - .13, 1.955, 6, 1); ledge("sh2", .42, 1.62, YW, 2.42, mt("shw", "#c9753a"), .28); bookrow("bo2", .52, YW - .13, 2.446, 6, 4); bottles("bo3", 1.10, 1.48, YW - .13, 2.455, 3, 2)
DR = 2.62; hb("dor", .98, .08, 2.14, (DR, YW - .02, 1.04), mt("dorm", "#2a9fb0"), .012, .009); o = lattice("dof", ((DR - .62, DR - .49), (DR + .49, DR + .62)), ((-.04, .0), (2.10, 2.24)), YW - .12, YW + .04, TR, c="noline"); _hull(o, .008, taper=0); lth("dok", [(0, 0), (.035, .01), (.035, .04), (0, .05)], GLD, (DR - .38, YW - .055, 1.0), .006, None, 20, rot=X90)
STL_ = _em("stool"); STL_.location = (1.12, .72, 0); lth("sts", [(0, .50), (.17, .50), (.18, .53), (.17, .57), (0, .57)], mt("stoo", "#e8352f"), par=STL_); [hrod(f"stl{i}", V((.10 * math.cos(a), .10 * math.sin(a), .51)), V((.17 * math.cos(a), .17 * math.sin(a), -.02)), .014, STM_, .006, STL_) for i, a in enumerate((.6, 2.2, 3.7, 5.3))]
for i, x in enumerate((-.95, .95)): pendant(f"pd{i}", (x, .35, 2.75), 2.4, "#ff6fae", 1.15)
finish_uv()
# ---------------- the dream: a cloud with one drop of glue that holds a whole car
CX, CZ = -.36, 1.99; CL = _em("cl"); WHC = T.toon("sn_cloud", "#ffffff", shadow=(.84, .84, .98), ao=False, grad=.5)
blob("clb", [((x, .16, z), (rx, .05, rz), (0, 0, 0)) for x, z, rx, rz in ((0, 0, .34, .26), (-.27, .05, .19, .18), (.27, .04, .19, .19), (-.12, .19, .20, .16), (.13, .20, .21, .16), (-.15, -.17, .20, .14), (.14, -.17, .20, .14))], WHC, .012, CL)
hb("clg", .40, .08, .055, (0, .055, .235), mt("girder", "#6a78a8"), .010, .008, CL); DP = _em("dp"); DP.parent = CL; goopad("dpg", .036, .030, DP)
for o in CL.children_recursive: o.visible_shadow = False
TRL = [T.ell(f"tr_{i}", (r, r * .4, r * .85), (0, 0, 0), WHC, c="noline", seg=26, rings=16) for i, r in enumerate((.055, .036))]; [_hull(o, .009, taper=0) for o in TRL]; [setattr(o, "visible_shadow", False) for o in TRL]
CAR = Car("car"); PADG = goopad("pg", .055, .020); PADG.rotation_mode = "QUATERNION"; STRD = [Drip(f"sd{i}") for i in range(3)]
SP = spencer(); PF = puffs(6); ST = stars(6); WP, WD = Wipe("wp", "note", (-.35, 1.), .5), Wipe("wd", "door", (-1., 0.), 0.)
QI = Euler((0, 0, 0)).to_quaternion()
def q_(rx=0., ry=0., rz=0.): return Euler((rx, ry, rz)).to_quaternion()
K_ = [(143, (-.62, -1.65, 1.30), (-.46, .3, 1.12), 48), (168, (-.44, -2.25, 1.38), (-.36, .3, 1.27), 48), (212, (-.24, -2.50, 1.36), (-.30, .2, 1.24), 48), (242, (.05, -3.16, 1.38), (-.025, .2, 1.36), 48), (268, (.08, -3.14, 1.36), (-.02, .2, 1.35), 48), (286, (.13, -2.68, 1.25), (.08, .1, 1.12), 48), (306, (.20, -2.16, 1.16), (.235, .05, 1.05), 48), (345, (.26, -2.05, 1.14), (.255, .05, 1.03), 48), (380, (.19, -2.10, 1.13), (.245, .05, 1.03), 48), (396, (.23, -2.18, 1.15), (.26, 0, 1.02), 48), (414, (.62, -2.12, 1.16), (.68, 0, 1.04), 48)]
REST = PLATE - Car.H - .014           # wheels of the car when it hangs under the plate
def car_at(f):
    """(place, turn, squash, held 0..1) of the car after the dream"""
    x0 = CX; zc = CZ + .235 - .028 - .040 - Car.H; b = BZ + .002
    if f < DROP: return V((x0, CY, zc + .006 * math.sin(f * .2))), q_(0, .05 * math.sin(f * .16), 0), 1
    if f < LAND: u = (f - DROP) / (LAND - DROP); return V((x0, CY, lerp(zc, b, u ** 1.9))), q_(0, -.22 * math.sin(math.pi * u), 0), 1
    if f < GRAB: t = f - LAND; bo = .055 * abs(math.sin(t * math.pi / 6)) * math.exp(-t / 5); x = lerp(x0, -.055, ss((f - 283) / 14)); return V((x, CY, b + bo)), q_(0, .3 * bo * math.sin(t), 0), 1 - .16 * bump(f, LAND + 1, 3)
    P0, P1 = V((-.055, CY, b)), V((-.055, CY, REST))
    if f < ST1 + 20: u = ss((f - GRAB - 1) / (ST1 - GRAB - 1)); return P0.lerp(P1, u) + V((0, 0, -.05 * math.sin(math.pi * u) * 0)), q_(0, .05 * math.sin((f - ST1) * .55) * math.exp(-max(0, f - ST1) / 7) if f > ST1 else 0, 0), 1
    if f < PEEL: u = ss((f - ST1 - 20) / 13); return P1 + V((.012 * u, 0, -.055 * u)), q_(0, .42 * u, 0), 1             # the tail sags, the glue gives way
    if f < CATCH: t = f - PEEL; u = t / (CATCH - PEEL); z = lerp(P1.z - .055, .85, u ** 1.6); return V((-.043, CY, z)), q_(0, .42 * (1 - u), 0), 1
    if f < FLOP - 12: u = ss((f - ST2 + 9) / 9); d = -.018 * math.sin(math.pi * min(1, (f - CATCH) / 5)) if f < CATCH + 5 else 0; return V((-.043, CY, .85 + d)).lerp(P1, u), q_(0, .05 * math.sin((f - ST2) * .55) * math.exp(-max(0, f - ST2) / 7) if f > ST2 else 0, 0), 1
    if f < FLOP - 5: u = ss((f - FLOP + 12) / 7); return P1 + V((.0, 0, -.035 * u)), q_(0, -.30 * u, 0), 1
    t = f - FLOP + 5; z0 = P1.z - .035; u = min(1, t / 6.); bo = .05 * abs(math.sin((t - 6) * math.pi / 5)) * math.exp(-(t - 6) / 3) if t > 6 else 0; return V((-.055 - .01 * u, CY, lerp(z0, b, u ** 1.9) + bo)), q_(0, -.30 * (1 - u) + 0.25 * bo, 0), 1 - .16 * bump(f, FLOP + 2, 3)
def anim(f):
    w = math.sin(f * .33); [show(o, 0) for o in (*PF, *ST, *TRL)]; [d.off() for d in STRD]; WS = SP.w
    # flask, flame, bubbles
    FLM.scale = (.022, .022, .036 + .005 * math.sin(f * 1.1)); FLM.scale = (1 + .1 * math.sin(f * .9), 1, 1 + .16 * math.sin(f * 1.1))
    for i, o in enumerate(BU):
        u = ((f + i * 5.3) / 53. + i * .31) % 1; top = BZ + .108 + .345 * .88; r = random.Random(i); a = i * 2.4
        if u < .34: q = u / .34; o.location = (FX + .045 * math.cos(a) * (1 - q * .8), FY - .085 * (1 - q * .85), lerp(BZ + .235, top, q)); k = .75
        else: q = (u - .34) / .66; o.location = (FX + .06 * math.sin(q * 5 + i) + .05 * math.cos(a) * q, FY - .013 + .02 * q, top + .50 * q); k = .75 + .6 * q
        show(o, k * min(1, u * 9) * (1 if u < .95 else 0) * (1 + .06 * math.sin(f * .5 + i)))
    # ---------------- Spencer
    X0 = -.34; mv = ss((f - 222) / 26); x = lerp(X0, SX, mv); ph = (f - 222) / 26; wm = math.sin(math.pi * max(0, min(1, ph))) ** .5 if 0 < ph < 1 else 0; look = ss((f - 219) / 7) * (1 - ss((f - 283) / 5))
    yaw = key(f, (150, -40), (178, -40), (184, -12), (206, -12), (213, -42), (224, -40), (246, -34), (276, -34), (286, -52), (311, -52), (318, -14), (330, -14), (336, -50), (367, -52), (372, -36), (384, -50), (392, -50), (399, 10))
    ex = pick(f, "rm_adore", (165, "happy"), (183, "tn_glad"), (207, "smile"), (222, "tn_awe"), (238, "rm_adore"), (270, "worried"), (274, "pt_scream"), (282, "tn_down"), (292, "bs_huh"), (308, "tn_awe"), (314, "dl_joy"), (331, "bs_huh"), (341, "pt_ooh"), (348, "tn_cross"), (362, "tn_awe"), (371, "smile"), (377, "bs_huh"), (386, "pt_scream"), (391, "pained"), (399, "bs_beg"))
    hy = key(f, (150, -.10), (180, .0), (222, .0), (232, -.10), (283, -.10), (290, -.2), (310, -.25), (318, 0), (332, 0), (338, -.25), (376, -.2), (394, -.1), (402, .1)); nod = key(f, (150, .10), (182, .10), (188, -.02), (208, .0), (222, .02), (230, -.30), (272, -.30), (281, .16), (296, .14), (307, -.02), (337, .0), (346, .14), (362, -.02), (384, .0), (391, .16), (402, .18))
    SP.at(x, SY, yaw); hipL, hipR = WS((.20, -.10, .64)), WS((-.20, -.10, .64)); p, q, sq = car_at(f); held = (GRAB - 3 <= f < ST1 + 3) or (CATCH - 6 <= f < ST2 + 3)
    grip = p + V((.112, -.088, .045)); a = f * .32; hd = V((FX + .085 + .022 * math.cos(a), FY - .12 + .022 * math.sin(a), BZ + .455)); bt = V((FX - .035, FY + .045, BZ + .17)); RODG.location = bt; RODG.rotation_quaternion = (hd - bt).to_track_quat("Z", "Y")
    if f >= 224: d0 = V((FX + .072, FY - .098, BZ + .455)); RODG.rotation_quaternion = (hd.lerp(d0, ss((f - 218) / 6)) - bt).to_track_quat("Z", "Y")
    stir = 1 - ss((f - 217) / 6); hr = hipR.lerp(hd + V((.0, -.010, -.05)), stir); hl = hipL
    ps = ss((f - 182) / 6) * (1 - ss((f - 206) / 6)); hl = hl.lerp(WS((.30, -.20, 1.00 + .05 * math.sin(f * .55))), ps)                       # greets when he is named
    dr = ss((f - 246) / 8) * (1 - ss((f - 271) / 3)); hl = hl.lerp(WS((.055, -.25, .80)), dr); hr = hr.lerp(WS((-.055, -.25, .80)), dr) if f > 224 else hr      # hands folded, dreaming
    sh = ss((f - 272) / 3) * (1 - ss((f - 284) / 7)); hl = hl.lerp(WS((.30, -.16, 1.05 + .02 * w)), sh); hr = hr.lerp(WS((-.30, -.16, 1.05 - .02 * w)), sh)
    g1 = ss((f - 289) / 9) * (1 - ss((f - ST1 - 4) / 7)); g2 = ss((f - PEEL + 6) / 6) * (1 - ss((f - ST2 - 4) / 7)); under = V((.06, CY - .10, .86)); tgt = grip if f < 334 or f >= CATCH - 2 else under.lerp(grip, ss((f - CATCH + 6) / 5)); hr = hr.lerp(tgt, max(g1, g2)); reach(f, SP, "R", tgt) if held else None
    td = ss((f - 313) / 6) * (1 - ss((f - 329) / 6)); hl = hl.lerp(WS((.31, -.18, 1.00 + .03 * w)), td); hr = hr.lerp(WS((-.31, -.18, .98 - .03 * w)), td)
    us = ss((f - 386) / 4) * (1 - ss((f - 398) / 8)); hl = hl.lerp(WS((.30, -.12, 1.10)), us); hr = hr.lerp(WS((-.30, -.12, 1.10)), us); sl = ss((f - 397) / 8)
    kw = dict(expr=ex, armL=hl, armR=hr, head_yaw=hy, head_nod=nod, head_tilt=.05 * math.sin(f * .11) + .10 * dr, lean=.05 * max(g1, g2) + .03 + .10 * sl, squash=1 + .05 * bump(f, 275, 4) + .04 * bump(f, ST1, 3) + .04 * bump(f, ST2, 3) + .06 * bump(f, FLOP + 1, 4) - .05 * sl, nb=f > 218)
    if 0 < ph < 1: walk(SP, f, x, SY, yaw, -(x - X0) * .9, wm, .30, **kw)
    else: SP.pose(f, bob=.004 * math.sin(f * .2) - .012 * sl, **kw)
    # ---------------- the dream
    gr = ss((f - 219) / 12); gone = ss((f - 279) / 7); k = gr * (1 + .06 * math.sin(max(0, f - 231) * .45) * math.exp(-max(0, f - 231) / 9)) * (1 - gone); CL.location = (CX, CY, CZ + .012 * math.sin(f * .09)); show(CL, k); h = head(SP)
    for i, o in enumerate(TRL): u = (.62, .30)[i]; a_, b_ = h + V((-.20, .10, .22)), V((CX + .10, CY + .16, CZ - .30)); o.location = a_.lerp(b_, u) + V((0, 0, .01 * math.sin(f * .15 + i))); show(o, ss((f - 215 - 3 * (1 - i)) / 6) * (1 - ss((f - 276) / 6)))
    st_ = ss((f - 262) / 11); DP.location = (0, 0, .190 - .010 * st_); DP.scale = (1 - .35 * st_, 1 - .35 * st_, 1 + .5 * st_) if f < DROP else (.7, .7, 1.1 - .3 * math.sin(f * .8) * math.exp(-(f - DROP) / 4))
    if f < DROP: p = V((CL.location.x, CY, CL.location.z)) + V((0, 0, .235 - .028 - .042 - Car.H - .030 * st_)) * max(k, .001); q = q_(0, .06 * math.sin(f * .16) + .10 * math.sin(f * 1.3) * st_, 0); CAR.root.scale = (max(k, 0),) * 3
    else: CAR.root.scale = (sq ** -.5, sq ** -.5, sq)
    CAR.root.location = p; CAR.root.rotation_quaternion = q; spin = (p.x - CX) / .034 + (f * .5 if ST1 < f < PEEL and f < ST1 + 14 else 0); [setattr(o, "rotation_euler", (0, spin, 0)) for o in CAR.w]
    # ---------------- glue on the roof, strands while it comes off
    stuck = ST1 - 1 <= f < PEEL or ST2 - 1 <= f < FLOP - 5; M = Matrix.Translation(p) @ q.to_matrix().to_4x4() @ Matrix.Diagonal((*CAR.root.scale, 1)); PADG.location = M @ V((.018, 0, Car.H - .004)); PADG.rotation_quaternion = q; show(PADG, 1 if f >= DROP else 0); pr = 1 if stuck else 0; k_ = 1 if f >= DROP else 0; PADG.scale = (k_ * (1 + .18 * pr), k_ * (1 + .18 * pr), k_ * (1 - .25 * pr))
    for i, d in enumerate(STRD):
        a_ = V((-.075 + .05 * i, CY - .03 + .02 * i, PLATE + .004)); b_ = M @ V((-.030 + .048 * i, -.012 + .012 * i, Car.H + .004))
        if ST1 + 20 < f < PEEL + 2 or FLOP - 12 < f < FLOP - 3: gp = (a_ - b_).length; d.link(a_, b_, .013, .014, 0, max(.16, 1 - gp * 9))
        elif PEEL + 2 <= f < PEEL + 12 or FLOP - 3 <= f < FLOP + 6: t = f - (PEEL + 2 if f < 370 else FLOP - 3); d.hang(a_ + V((0, 0, .002)), .075 * (1 - ss(t / 9)) + .0041, .010)
    if LAND <= f < LAND + 16: pose_puffs(PF, V((CX, CY + .17, BZ + .07)), .30, (f - LAND) / 15, .02)
    if FLOP + 1 <= f < FLOP + 17: pose_puffs(PF, V((-.06, CY + .17, BZ + .07)), .30, (f - FLOP - 1) / 15, .02)
    camk(f, K_, 6, V((0, .1, 1.0))); WP.set(f, 144); WD.set(f, 413)
KICKS += [(LAND, .4), (ST1, .25), (ST2, .25), (FLOP + 1, .5)]
if __name__ == "__main__": run2(anim)
