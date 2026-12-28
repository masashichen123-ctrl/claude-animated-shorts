# A dark hall that turns out to be a court. 1231-1407 "So who invents a bomb for a graveyard? A soldier? A gangster? Nope. He used to be a JUDGE."
# 1231 begins in the dark (scene_street ends in the dark blind); 1408 cuts back to the grave of frame 0 (scene_open).
import os; os.environ["BLIGHT"] = "court"
from cgkit import *; from cgkit import _em, _hull, _cyl
SOL, GAN, NOPE, RISE, JUDGE, HIT = 1309, 1332, 1352, 1362, 1396, 1403
BASE = "#2a1c40"; OAK = cm("oak", "#a85a32", shade=(.62, .46, .70)); OAKD = cm("oakd", "#7c3e2c", shade=(.62, .48, .74)); PAN = cm("cpan", "#4a357f", shade=(.60, .52, .86)); PAN2 = cm("cpan2", "#5b4394", shade=(.60, .52, .86)); GOLD = cm("cgold", "#ffc62e", shade=(.70, .50, .56), gloss=.5)
def boards(d, S):
    w, h = S; R = random.Random(4); d.rectangle((0, 0, w, h), fill="#6a4a9a")
    for j in range(8):
        y = j * h // 8; d.rectangle((0, y, w, y + h // 8), fill=("#6a4a9a", "#624492", "#7050a2")[j % 3]); d.rectangle((0, y, w, y + 7), fill="#48307a"); x = R.randrange(w); d.rectangle((x, y, x + 7, y + h // 8), fill="#48307a")
floor("fl", -9, 9, -7, 6, tn("cbo", "#ffffff", tex=tex("cg_cbo", (1024, 1024), boards)), 2.2)
WY = 4.4; bx("wall", 20, .3, 9, (0, WY + .15, 4.4), PAN, 0); [bx(f"wp{i}", 1.30, .10, 1.9, (-7.5 + 1.66 * i, WY - .03, 2.95), PAN2, .010, None, .02) for i in range(10)]; bx("wd", 20, .14, .16, (0, WY - .04, 1.72), OAKD, .011); bx("wd2", 20, .10, 1.62, (0, WY - .02, .80), cm("cpan3", "#3c2a6c", shade=(.60, .52, .86)), .010); bx("wd3", 20, .16, .18, (0, WY - .05, 4.25), OAKD, .011)
# a pair of tall windows with the night behind them: the cool rim of the dark hall
WN = T.flat("cwn", "#6a7cf0", 1.); [(bx(f"wg{i}", .70, .06, 1.72, (x, WY - .10, 3.0), WN, 0), lattice(f"wl{i}", [(x - .46, x - .33), (x - .03, x + .03), (x + .33, x + .46)], [(2.04, 2.18), (2.96, 3.02), (3.84, 3.98)], WY - .24, WY - .11, OAKD, .011)) for i, x in enumerate((-1.66 * 1.02, 1.66 * 1.02))]
# the bench of the judge, high up behind everything
BY = 2.55; BZ = 1.34; JR = _em("jr")
for n, a in (("b1", (2.10, .70, BZ, (0, BY + .35, BZ / 2), OAK, .013, None, .02)), ("b2", (2.36, .92, .11, (0, BY + .33, BZ + .035), OAKD, .013, None, .02)), ("b3", (2.30, .84, .16, (0, BY + .33, .08), OAKD, .013))): bx(n, *a[:3], a[3], *a[4:])
[bx(f"bp{i}", .52, .08, .82, (-.66 + .66 * i, BY - .02, .72), OAKD, .011, None, .02) for i in range(3)]
# scales on the middle panel, a sign without words
def scl(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#7c3e2c"); c = "#ffc62e"; d.rectangle((w * .48, h * .16, w * .52, h * .82), fill=c); d.rectangle((w * .32, h * .80, w * .68, h * .85), fill=c); d.rectangle((w * .16, h * .22, w * .84, h * .26), fill=c); d.ellipse((w * .45, h * .09, w * .55, h * .17), fill=c)
    for s in (-1, 1): x = w * (.5 + s * .32); [d.line((x, h * .25, x + q * w * .13, h * .52), fill=c, width=5) for q in (-1, 1)]; d.pieslice((x - w * .16, h * .42, x + w * .16, h * .64), 0, 180, fill=c)
pic("scl", tex("cg_scl", (300, 440), scl), .44, .66, (0, BY - .085, .72), d=.02)
bx("ch1", .78, .16, 1.75, (0, BY + 1.32, 1.70), OAKD, .013, None, .04); T.ell("chk", (.10,) * 3, (0, BY + 1.32, 2.66), GOLD, c="noline"); bx("ch2", .56, .06, 1.3, (0, BY + 1.22, 1.74), cm("cred", "#c8344a", shade=(.6, .44, .72)), .009, None, .03)
# gavel and its block
BKG = lth("gblk", [(0, 0), (.13, 0), (.14, .02), (.13, .05), (0, .05)], OAK, (-.25, BY + .24, BZ + .09), .008, None, 36, smooth=False); GV = _em("gv"); GV.rotation_mode = "QUATERNION"; A(GV, tubeobj("gvh", [V((0, 0, -.13)), V((0, 0, .32))], .019, OAKD, 0), .008); o = lathe("gvk", [(0, -.150), (.088, -.150), (.094, -.140), (.094, -.108), (.076, -.100), (.076, .100), (.094, .108), (.094, .140), (.088, .150), (0, .150)], OAK, "noline", 36, smooth=False); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, 0, .36); A(GV, o, .010); o = lathe("gvr", [(.0765, -.03), (.081, -.03), (.081, .03), (.0765, .03)], GOLD, "noline", 36, smooth=False); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, 0, .36); A(GV, o, .004)
# the bomb on a round table in the spot of light
TX_, TY_ = 0, .35; TB = _em("tb"); lth("tt", [(0, .50), (.44, .50), (.46, .53), (.44, .56), (0, .56)], OAK, (TX_, TY_, 0), .011, None, 44, smooth=False); lth("tl", [(0, 0), (.24, 0), (.22, .06), (.07, .10), (.055, .49), (0, .49)], OAKD, (TX_, TY_, 0), .011, None, 36); BO = Bomb("bo", .30)
SO, GA, HW = Act(Char("so", shirt="#3f6ae0", hair="#5a3520", hair_style="mop"), 21), Act(Char("ga", shirt="#4a4668", hair="#241a30", hair_style="none", stripes="#b8b0d8"), 22), howell("hw", hat=False, robe=True)
kepi = _em("kepi"); kepi.parent = SO.ch.head; kepi.location = V(HATP) + V((0, 0, -.01)); KB = cm("kepi", "#2f4fc4", shade=(.58, .52, .84)); A(kepi, lathe("kp1", [(0, .24), (.15, .235), (.175, .21), (.236, .06), (.246, 0), (.236, -.02), (0, -.02)], KB, "noline", 44, smooth=True), .009); A(kepi, lathe("kp2", [(.244, .0), (.252, .0), (.247, .045), (.239, .045)], GOLD, "noline", 44, smooth=False), .004)
q = T.ell("kp3", (.20, .15, .018), (0, -.215, .005), cm("kpk", "#241a3a", gloss=.5), c="noline", seg=32, rings=12); q.rotation_euler = (.28, 0, 0); A(kepi, q, .008); [setattr(T.ell(f"kpb{i}", (.02, .012, .02), O_, GOLD, c="noline", seg=12, rings=8), "parent", kepi) for i in range(1)]; bpy.data.objects["kpb0"].location = (0, -.215, .13)
fed = hatobj("fed", "felt", "#3a3560", "#e8404a"); fed.parent = GA.ch.head; fed.location = HATP; tie(GA.ch, "#e8404a"); GA.ch.head
CO = _em("coin"); CO.rotation_mode = "XYZ"; q = _cyl("coinc", .060, .014, O_, GOLD); A(CO, q, .007)
PF = puffs("pf", 4, "#cbbcf2"); ST = stars(9, "st")
# two pools of light: cones you can see, and the dark
def cone(name, x, y, r, top):
    o = lathe(name, [(r * .16, top), (r, .03)], fl(name, "#ffd860", 1.25, .05), "noline", 48, smooth=True); o.location = (x, y, 0); o.visible_shadow = False; return o
finish_uv()
KC = [(1228, (0, -2.6, .92), (0, .35, .86), 45), (1231, (0, -2.6, .92), (0, .35, .86), 45), (1262, (0, -3.4, 1.10), (0, .5, .98), 45), (1300, (0, -4.0, 1.22), (0, .6, 1.10), 45), (1312, (-.62, -2.55, 1.20), (-.66, .8, 1.02), 45), (1326, (-.62, -2.45, 1.20), (-.66, .8, 1.02), 45), (1336, (.62, -2.45, 1.20), (.66, .8, 1.02), 45), (1348, (.58, -2.55, 1.22), (.62, .8, 1.04), 45), (1360, (0, -3.3, 1.40), (0, 1.0, 1.30), 45), (1374, (0, -1.3, 1.72), (0, 2.6, 1.80), 45), (1394, (-.02, .60, 1.88), (-.02, 3.4, 1.86), 45), (1408, (-.03, .92, 1.90), (-.03, 3.4, 1.88), 45)]
KICKS += [(JUDGE, .5), (HIT, 1.0)]
SX, SY, JY = .90, .90, 3.48
CB, CS, CG = cone("cnb", 0, TY_, .62, 4.2), cone("cns", -SX, SY, .55, 4.2), cone("cng", SX, SY, .55, 4.2); PL = [T.ell(f"pl{i}", (r, r * .98, .012), (x, y, .004), fl("pool", "#e8b860"), c="noline", seg=48, rings=6) for i, (x, y, r) in enumerate(((0, TY_, .62), (-SX, SY, .55), (SX, SY, .55)))]
_ch = {o for a in (SO, GA, HW) for r_ in (a.ch.root,) for o in [r_, *r_.children_recursive]}; _bm = {o for r_ in (BO.r,) for o in [r_, *r_.children_recursive]}; _tb = {bpy.data.objects["tt"], bpy.data.objects["tl"]}
_jd = {bpy.data.objects[n] for n in ("b1", "b2", "b3", "bp0", "bp1", "bp2", "scl", "ch1", "chk", "ch2", "gblk")} | {o for o in [GV, *GV.children_recursive]}; _sp = {CB, CS, CG, *PL}
_room = [o for o in bpy.data.objects if o.type == "MESH" and o.parent is None and o not in _ch | _bm | _tb | _jd | _sp and not o.name.startswith(("wg", "st", "pf"))]
DRM = Dim(_room, "#1d1236"); DTB = Dim([BO.r, *_tb], "#1d1236"); DWN = Dim([o for o in bpy.data.objects if o.name.startswith("wg")], "#1d1236"); DJ = Dim([o for o in _jd if o.parent is None or o.parent not in _jd], "#1d1236"); DS, DG, DH = Dim([SO.ch.root], "#140b28"), Dim([GA.ch.root], "#140b28"), Dim([HW.ch.root], "#0f0820")
def swing(o, p, h, a):
    h = V((h[0], h[1], 0)).normalized(); d = h * math.cos(a) + V((0, 0, math.sin(a))); y = -h * math.sin(a) + V((0, 0, math.cos(a))); x = y.cross(d); o.location = V(p) - d * .0; o.rotation_quaternion = Matrix((x, y, d)).transposed().to_quaternion(); o.location = V(p) - d * .0; return d
def anim(f):
    C.ARM_L = .29; [show(q, 0) for q in ST]; nopuff(PF); camk(f, KC, 10, V((0, .5, .9)) if f < 1366 else V((0, 3.2, 1.9)))
    l0 = ez(f, 1232, 1236); full = ez(f, JUDGE - 1, JUDGE + 1); ls_ = ez(f, SOL - 1, SOL + 1) * (1 - ez(f, 1326, 1329)); lg = ez(f, GAN - 1, GAN + 1) * (1 - ez(f, NOPE - 1, NOPE + 2))
    nl = ez(f, NOPE, NOPE + 3); l0 *= 1 - nl; DTB.set(lerp(1, .0, l0) * (1 - .40 * nl) * (1 - full)); DRM.set(lerp(1, .52, ez(f, 1232, 1236)) * (1 - .82 * full)); DWN.set(lerp(1, .30, ez(f, 1233, 1246))); DJ.set(lerp(1, .90, ez(f, 1240, 1260)) - .30 * ez(f, 1364, 1384) * (1 - full)); DS.set((1 - ls_) * (1 - .55 * full)); DG.set((1 - lg) * (1 - .55 * full)); DH.set(1 - full)
    for (c, p), k in zip(((CB, PL[0]), (CS, PL[1]), (CG, PL[2])), (l0, ls_, lg)): on(c, k > .5); on(p, k > .02); p.scale = (max(.02, k), max(.02, k), 1)
    # ---------------- the bomb rocks a little; the plunger trembles as if it wanted to go down
    w = .05 * math.sin(f * .30) * (f > 1240) * (f < 1300) + .10 * damp(f - HIT, 4, 1.1) * (f > HIT); BO.r.rotation_quaternion = Quaternion((0, 1, 0), w); BO.r.location = (TX_ + .3 * w, TY_, .56 + .29 + .05 * bump(f, HIT + 2, 4)); BO.press(.18 * bump(f, 1282, 7) + .12 * bump(f, 1268, 6) + .25 * bump(f, HIT + 1, 4))
    # ---------------- a soldier? a gangster? They bend over the bomb and jerk back when its plunger twitches
    cu = ez(f, 1246, 1262) * (1 - ez(f, 1268, 1271)) + ez(f, 1273, 1280) * (1 - ez(f, 1282, 1285)) + .6 * ez(f, 1288, 1297) * (1 - ez(f, 1301, 1306)); jk = bump(f, 1271, 5) + bump(f, 1285, 5); ln = .24 * cu - .16 * jk
    sal = ez(f, SOL + 1, SOL + 6) * (1 - ez(f, 1318, 1322)); no = ez(f, 1318, 1322) * (1 - ez(f, 1330, 1336)); sh = ez(f, 1318, 1321) * (1 - ez(f, 1330, 1334)) * .42 * math.sin((f - 1318) * .85); jl = .10 * bump(f, HIT + 2, 4)
    lk = .30 * ez(f, 1262, 1270) * (1 - ez(f, SOL - 6, SOL)) + .5 * ez(f, 1334, 1340)
    SO.at(-SX, SY, lerp(52, 4, ez(f, SOL - 5, SOL + 1)) + 26 * ez(f, 1334, 1340), jl).pose(f, pick(f, "neutral", (SOL, "cc_shine"), (1318, "pt_huh"), (NOPE, "neutral"), (HIT, "shock")), armR=V((-SX - .24, SY - .16, .58)).lerp(V((-SX - .19, SY - .20, 1.20)), sal).lerp(V((-SX - .40, SY - .26, .80)), no), armL=V((-SX + .24, SY - .14, .58)).lerp(V((-SX + .40, SY - .26, .80)), no), head_yaw=lk + sh, head_nod=-.06 * sal, head_tilt=.04 * math.sin(f * .11), lean=ln)
    # the gangster flips a coin
    t0, t1 = GAN + 2, GAN + 15; t = clamp((f - t0) / (t1 - t0)); hx = SX - .27; hz = .82 + .05 * bump(f, t0, 4) - .04 * bump(f, t1 + 1, 4); CO.location = (hx, SY - .30, hz + .065 + 1.55 * t * (1 - t)); CO.rotation_euler = (TAU * 3 * t + math.pi / 2 * .9 * (0 < t < 1), 0, 0); on(CO, f >= 1296); sg = ez(f, GAN + 15, GAN + 18) * (1 - ez(f, NOPE + 2, NOPE + 6)) * .40 * math.sin((f - GAN - 15) * .85)
    CO_k = 1 - lg; DCO.set(CO_k)
    GA.at(SX, SY, lerp(-52, -4, ez(f, GAN - 5, GAN + 1)) - 26 * ez(f, NOPE + 4, NOPE + 10), jl).pose(f, pick(f, "neutral", (GAN, "cc_teeth"), (GAN + 15, "pt_huh"), (NOPE, "neutral"), (HIT, "shock")), armR=V((hx, SY - .30, hz)), armL=V((SX + .24, SY - .14, .58)).lerp(V((SX + .38, SY - .24, .82)), ez(f, GAN + 15, GAN + 18) * (1 - ez(f, NOPE + 2, NOPE + 6))), head_yaw=-.30 * ez(f, 1266, 1274) * (1 - ez(f, GAN - 6, GAN)) + sg, head_nod=-.16 * math.sin(math.pi * t), head_tilt=-.04 * math.sin(f * .12), look=0, lean=ln)
    if t in (0, 1): bpy.context.view_layer.update(); CO.location = GA.ch.hand_world("R") + V((0, -.005, .040))
    else: CO.location.z -= .025
    # ---------------- up there: a shape with a hammer ... JUDGE
    up = ez(f, RISE, RISE + 16); z = lerp(.10, .92, up) + .03 * bump(f, JUDGE, 4); ra = ez(f, RISE + 10, RISE + 24); st = ez(f, HIT - 3.5, HIT); a = lerp(1.35, 2.0, ez(f, HIT - 9, HIT - 4)) * (1 - st) + .20 * abs(damp(f - HIT, 3, 1.2)) * (f > HIT); blk = V((-.25, BY + .24, BZ + .14)); h = V((-.24, -.97, 0)).normalized(); hd = blk + V((0, 0, .16)) - h * .36; rs = V((-.36, JY - .32, z + 1.02)).lerp(V((-.36, JY - .32, 2.02)), ra); hd = rs.lerp(hd, st); swing(GV, hd, h, a)
    HW.at(0, JY, 0, z).pose(f, pick(f, "tn_cross", (JUDGE + 1, "smug"), (HIT - 1, "dl_joy")), armR=hd, armL=V((.34, JY - .38, BZ + .12)).lerp(V((.34, JY - .34, z + .5)), 1 - up), lean=.08 * st, head_tilt=.05 * math.sin((f - RISE) * .13) * (1 - st), nb=f > JUDGE - 6)
    burst(ST, f, HIT - 1, blk + V((0, -.05, .06)), .12, .22, .034, 12); puff(PF, f, HIT, blk, .22, .045, 10, .10)
DCO = Dim([CO], "#140b28")
run2(anim)
