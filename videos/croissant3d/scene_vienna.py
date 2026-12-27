# Vienna long ago, a snowy night. 118-246 "For hundreds of years, bakers there made a little moon-shaped roll called a kipferl."
# 118 begins in the white snow on the roof (scene_paris ends in a white peak), 246 ends close on a golden kipferl (scene_road begins on the coat of the horse).
import os; os.environ["BLIGHT"] = "vienna"
from crkit import *; from crkit import _em, _hull, _cyl
TT, TY = .84, -.02; MOON, BENT, UP, NAME = 184, 194, 197, 226
# ---------------- outside: wall with an open window, snowy roof, lantern
YF = -1.75; WALLO = tn("cr_vw", "#ffffff", tex=P.plaster("cr_vpl", "#f0a850")); holewall("fw", -4, 4, 2.85, YF, (-.80, .80, .72, 2.18), WALLO, 2.); frame3("fwf", -.80, .80, .72, 2.18, YF - .01, CRE, 0, 0, .11); ib("fws", 2.06, .30, .07, (0, YF - .12, .60), CRE, .01, .009); snowcap("fsn", [(-1.02, .64), (1.02, .64)], YF - .26, YF - .02, .12)
for s in (-1, 1):
    e = _em(f"sht{s}"); e.location = (s * .93, YF - .06, 0); e.rotation_euler = (0, 0, s * .30); ib(f"sha{s}", .62, .05, 1.52, (s * .33, 0, 1.45), mk("shutv", "#2f9a7a", shade=(.52, .54, .74)), .012, .010, e); [ib(f"shb{s}{i}", .46, .03, .05, (s * .33, -.034, .90 + .155 * i), mk("shutv2", "#257a66", shade=(.52, .54, .74)), .008, .004, e) for i in range(8)]
e = prism("rf", [(YF + .5, 3.55), (YF - .62, 2.62), (YF - .62, 2.50), (YF + .5, 3.40)], -4.2, 4.2, SLATE); e.rotation_euler = (0, 0, math.pi / 2); _hull(e, .014, taper=0)
grid_obj("rsn", [[V((x, YF - .70 + 1.3 * v - .05 * math.sin(math.pi * v), 2.52 + 1.06 * v + .22 * math.sin(math.pi * min(1, v * 6 + .02) / 2) * (1 + .18 * math.sin(x * 4.1) + .10 * math.sin(x * 9)))) for x in np.linspace(-4.2, 4.2, 90)] for v in (0, .02, .06, .11, .18, .3, .6, 1.)], mk("snowr", "#fffef4", shade=(.80, .84, .98)), ol=.014, two=.03)
floor("sno", -7, 7, -8, YF + .02, mk("snowg", "#eef4ff", shade=(.66, .72, .98)), 2.); lamppost("vl", -1.75, -2.75, .82); glow("vlg", (-1.75, -2.80, 2.02), .75, "#ffd86a", .45); snowcap("vls", [(-1.88, 2.34), (-1.62, 2.34)], -2.87, -2.63, .06)
SG = _em("sgn"); SG.location = (1.42, YF - .42, 2.28); ir("sgr", (0, .44, .16), (0, -.05, .16), .016, IRON, .006, SG); SGK = _em("sgk"); SGK.parent = SG; SGK.location = (0, 0, .13); ir("sgc", (0, 0, 0), (0, 0, -.12), .008, IRON, .004, SGK); sk = kip("sgkk", .40, "kip", False, SGK); sk.location = (0, 0, -.24); sk.rotation_euler = (0, 0, .35)
SN = Snow("sn", 90, (-2.2, -4.6, 0), (2.2, YF - .45, 3.4)); SN2 = Snow("sm", 60, (-1.2, 2.7, .6), (3.0, 4.4, 3.6), .026, .018, 4)
# ---------------- the warm bakery
YB = 2.05; WX0, WX1, WZ0, WZ1 = -.02, 1.30, 1.22, 2.55; holewall("bw", -2.6, 2.6, 3.3, YB, (WX0, WX1, WZ0, WZ1), tn("cr_vi", "#ffffff", tex=P.plaster("cr_vpi", "#e8604a")), 1.8); frame3("bwf", WX0, WX1, WZ0, WZ1, YB, WOODL, 0, 0, .09); ib("bws", 1.62, .30, .06, (.64, YB - .12, WZ0 - .13), WOODL, .01, .008); snowcap("bsn", [(WX0 + .03, WZ0 + .01), (WX1 - .03, WZ0 + .01)], YB + .10, YB + .26, .08)
floor("vfl", -2.6, 2.6, YF + .1, YB + .1, tn("cr_vf", "#ffffff", tex=P.planks("cr_vfp", "#c8783e", "#a85c34")), 1.6); ib("dad", 2.4, .05, .95, (-1.42, YB - .02, .45), WOODK, .01, .008); ib("dad2", 2.6, .05, .95, (1.3, YB - .02, .45), WOODK, .01, .008); ib("dat", 5.2, .10, .07, (0, YB - .04, .96), WOODL, .01, .007)
for s in (-1, 1): o = box(f"sw{s}", .12, YB - YF, 3.3, (s * 2.45, (YB + YF) / 2 + .1, 1.6), mk("vsw", "#d24a3e"), 0)
OV = Oven("ov", -1.75, 1.15, 1.35, 1.75, .40, .98, False, True); FL = [Dough(f"fl{i}", .13, mat=T.flat("cr_fl" + str(i % 2), ("#ffd23f", "#ff7a2a")[i % 2]), ol=.007, n=8) for i in range(3)]
for j, z in enumerate((1.50, 1.98)):
    ib(f"shf{j}", .95, .28, .05, (-.62, YB - .16, z), WOODK, .01, .008); [(loaf(f"lf{j}{i}", .26, .07, (-.88 + .26 * i, YB - .17, z + .03), None, 80) if (i + j) % 2 else rbread(f"rb{j}{i}", .105, (-.88 + .26 * i, YB - .17, z + .03))) for i in range(3)]
for i in range(3): e = _em(f"pan{i}"); e.location = (1.62 + .26 * i, YB - .06, 2.15 - .1 * (i % 2)); A(e, _cyl(f"pa{i}", .11 - .012 * i, .05, (0, 0, -.12), mk("copper", "#ff8a4a", shade=(.70, .46, .58), gloss=.6), X90), .007); ir(f"pb{i}", (0, 0, .0), (0, 0, .16), .012, IRON, .005, e)
sack("sk1", (1.75, 1.45, 0), 1.15); sack("sk2", (1.32, 1.62, 0), .95); pendant("vp", (-.40, .55, 2.20), 1.2, "#ffc93a", .9); glow("vpg", (-.40, .50, 2.18), .55, "#ffdf8a", .40)
# table with flour, tray with baked moons, raw moons
ib("tt", 2.70, .92, .07, (0, TY, TT - .036), WOODL, .015, .010); ib("ta", 2.50, .78, .12, (0, TY, TT - .13), WOODK, .01, .008); [ib(f"tl{x}{y}", .10, .10, TT - .1, (x * 1.18, TY + y * .32, (TT - .1) / 2), WOODK, .01, .009) for x in (-1, 1) for y in (-1, 1)]
o = T.cyl("flo", 1, .006, (-.18, TY + .13, TT + .002), FLOM, c="noline", seg=48); o.scale = (.50, .22, 1); [setattr(v, "co", V((v.co.x * (1 + .07 * math.sin(5 * math.atan2(v.co.y, v.co.x))), v.co.y * (1 + .10 * math.sin(4 * math.atan2(v.co.y, v.co.x))), v.co.z))) for v in o.data.vertices]
TRX = 1.02; ib("tr", 2 * TRX, .34, .020, (0, TY - .27, TT + .012), mk("vtray", "#5a5a8a", shade=(.60, .58, .82), gloss=.4), .006, .007); [ib(f"trr{i}", *q, mk("vtray", "#5a5a8a"), .006, .006) for i, q in enumerate(((2 * TRX + .02, .022, .045, (0, TY - .27 - .17, TT + .025)), (2 * TRX + .02, .022, .045, (0, TY - .27 + .17, TT + .025)), (.022, .34, .045, (-TRX, TY - .27, TT + .025)), (.022, .34, .045, (TRX, TY - .27, TT + .025))))]
KB = [kip(f"kb{i}", .185, "kip") for i in range(9)]; RW = [kip(f"rw{i}", .185, "raw") for i in range(3)]; WS = [Wisp(f"ws{i}", "#fff4d8", .45) for i in range(6)]
# ---------------- behind the back window: roofs and the moon
for i, (x, y, w, h) in enumerate(((-.6, 7.5, 2.2, 1.0), (1.5, 8.0, 2.4, .7), (3.9, 7.6, 2.2, 1.1))): ib(f"bh{i}", w, 1, h + 1, (x, y, h / 2 - .4), mk("nh", "#5a5ab0", shade=(.7, .66, .9)), 0, .02); o = prism(f"br{i}", [(-w / 2 - .15, h), (w / 2 + .15, h), (0, h + .8)], -.6, .6, FLOM); o.location = (x, y, 0); _hull(o, .02, taper=0); [ib(f"bw{i}{j}", .28, .04, .34, (x - .45 + .9 * j, y - .52, h - .42), T.flat("nw", "#ffd86a", 1.05), 0, .012) for j in (0, 1)]
finish_uv(); MO = Cres("mo", "moon", 5, False); MG = glow("mg", (0, 0, 0), 1.5, "#fff2b0", .42); BK = vbaker(); KD = Act(Char("kd", shirt="#3f8fe8", hair="#c87a34", scale=.80), 8); kerch(KD.ch, "#ffd23f"); sys.modules["bd_common"].kerchief(KD.ch, "#ff5a4a") if False else None
R = Roll("rl", DOUM, .0075 / .185, None, 90, 24, **{**KIP, "ridge": .05}); RG = _em("rg"); R.o.parent = RG; RG.rotation_mode = "QUATERNION"; QL = Euler((math.pi / 2, 0, 0)).to_quaternion(); QU = Euler((0, -math.pi / 2, 0)).to_quaternion(); PF = puffs("vf", 5, "#fffaf2")
KC = [(117, (.0, -3.05, 3.02), (0, YF - .3, 2.88), 26), (121, (.0, -3.25, 2.96), (0, YF - .3, 2.72), 32), (133, (-.10, -5.7, 1.95), (0, YF, 1.72), 47), (149, (-.04, -4.05, 1.56), (.02, 0, 1.38), 47), (168, (.03, -2.12, 1.46), (.06, .5, 1.22), 49), (184, (.05, -1.62, 1.42), (.05, .6, 1.16), 50), (200, (.09, -1.66, 1.42), (.10, .8, 1.36), 50), (212, (.02, -1.62, 1.44), (.06, .5, 1.24), 50), (222, (-.42, -1.40, 1.40), (-.24, .0, .96), 48), (236, (.30, -1.20, 1.30), (.34, -.1, .90), 46), (246, (.45, -.62, 1.03), (.45, -.325, .888), 9), (247, (.45, -.61, 1.02), (.45, -.325, .888), 8.5)]
KICKS += [(MOON + 8, .35), (NAME, .4)]
def anim(f):
    C.ARM_L = .27; SGK.rotation_euler = (.12 * math.sin(f * .09), 0, 0); nopuff(PF)
    for i, q in enumerate(FL): q.shape((1, .6, 1.5 + .25 * math.sin(f * .5 + i * 2)), seed=f * .22 + i * 3, amp=.18); q.at((-1.92 + .17 * i, 1.55 - .06 * (i == 1), .86))
    if f < 166: KD.at(-1.12, YF - .42, 160).pose(f, "happy", armL=(.12, -.24, .74), armR=(-.12, -.24, .74), bob=.012 * abs(math.sin(f * .2)), head_yaw=.3)
    else: KD.hide()
    # the baker rolls, bends, lifts
    b = ss((f - MOON + 1) / (BENT - MOON)); u = ss((f - UP) / 9); dn = ss((f - 213) / 9); up = u * (1 - dn); ro = math.sin((f - 137) * TAU / 11) * (1 - ss((f - 172) / 7)); y0 = TY + .15 + .055 * ro
    k = .185; bx = -.24; p0 = V((bx, y0, TT + .185 * .165 + .004)); p1 = V((bx + .335, .18, 1.40)); p = p0.lerp(p1, up) + V((0, -.05 * math.sin(math.pi * up), 0)); RG.location = p; RG.rotation_quaternion = QL.slerp(QU, up); RG.scale = (k,) * 3; th = lerp(1.0, .92, b)
    R.set(**{**KIP, "ridge": .05 * b, "bend": max(.03, b), "r": .165 * lerp(.82, 1, b)}); R.o.location = V((0, 0, -.18 * b - .30 * (1 - b)))          # middle of the roll in the middle of its holder
    L_ = .78 * k; e_ = lambda s: p + RG.rotation_quaternion @ (V((s * lerp(.62, .40, b), 0, lerp(0., -.24, b))) * k * 1.0)
    hd = lambda s: e_(s) + V((s * .012, .035, .030)); hb = 1 - up
    hl, hr = hd(1), hd(-1); hold = p + V((-.02, .055, -.03)); hl = hl.lerp(hold, u * (1 - dn)); rest = V((bx - .30, .40, TT + .03)); hr = hr.lerp(rest, u)
    if dn > 0: hl = hl.lerp(V((bx + .30, .38, TT + .03)), ss((f - 219) / 6))
    BK.at(bx, .66, 0).pose(f, pick(f, "happy", (152, "smile"), (170, "ip_sly"), (MOON, "ck_strain"), (BENT, "tn_glad"), (208, "dl_joy"), (232, "happy")), armL=hl, armR=hr, look=pick(f, 0, (UP + 2, 1), (212, 0)), head_nod=.10 * (1 - up) * (f < 212), head_tilt=.05 * math.sin(f * .12) + .10 * up, bob=.010 * ro, lean=.10 * (1 - up), poles={"L": (.55, -.1, -.35), "R": (-.55, -.1, -.35)})
    if BENT - 3 < f: puff(PF, f, BENT - 3, (bx, y0 - .05, TT + .02), .24, .035, 13, .10)
    # the moon looks in, measures itself against the roll
    ln = ss((f - 178) / 14); nd = ss((f - 204) / 5) * (1 - ss((f - 212) / 6)); MO.pose(f, lerp(1.12, .98, ln), 3.05, 1.92 + .03 * math.sin(f * .07) - .05 * ln, 0, pick(f, "smile", (172, "bs_huh"), (190, "ck_awe"), (206, "dl_joy"), (222, "happy")), tilt=.05 * math.sin(f * .06) - .10 * ln + .14 * bump(f, 206, 7), look=pick(f, 0, (172, -1), (206, 0)), k=1.12); MG.location = MO.root.location + V((-.1, .5, 0))
    # baked moons hop on their name
    for i, o in enumerate(KB): t = f - NAME - 1.1 * i * .8 + 2; h = .11 * max(0, math.sin(math.pi * clamp(t / 9))) + .035 * math.sin(math.pi * clamp((t - 9) / 6)); o.location = (-.90 + .225 * i, TY - .27, TT + .024 + h); o.rotation_euler = (.5 * math.sin(math.pi * clamp(t / 9)), 0, .10 * math.sin(i * 2.3))
    for i, o in enumerate(RW): o.location = (.40 + .27 * i, TY + .16, TT + .004); o.rotation_euler = (0, 0, .2 * math.sin(i * 3))
    [steam([w], f + 17 * i, (-.80 + .32 * i, TY - .27, TT + .10), .30, .020, .05, 1.) for i, w in enumerate(WS)]
    camk(f, KC, pick(f, 9, (212, 7), (238, 14)), V((0, YF, 1.4)) if f < 145 else V((0, .35, 1.2)) if f < 214 else V((.2, TY - .27, TT + .05))); SN.at(f); SN2.at(f + 40)
run2(anim)
