# Lecture hall in Ohio. 163-321 "Ohio, 1878. Medical schools need bodies to study, and they never have enough. So at night..."
# 163 begins on the dark blackboard (scene_open ends in the black mouth of the gun), 321 ends on the full moon in the window (scene_robbers begins on it).
import os; os.environ["BLIGHT"] = "hall"
from cgkit import *; from cgkit import _em, _hull, _cyl
OPEN, FALL, SHRUG, NIGHT = 251, 280, 290, 300
# ---------------- room: floor, wall with one tall window, three tiers of desks
def tiles(d, S):
    n = 8; q = S[0] / n
    for i in range(n):
        for j in range(n): d.rectangle((i * q, j * q, i * q + q, j * q + q), fill="#f3cf96" if (i + j) % 2 else "#d87a55")
def wallp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#f0ae4a")
    for i in range(8): d.rectangle((w * i / 8, 0, w * (i + .5) / 8, h), fill="#f6bd5e")
floor("fl", -5, 5, -6, 5, tn("hfl", "#ffffff", tex=tex("cg_tiles", (1024, 1024), tiles)), 2.4)
WX, WZ0, WZ1, WW, WY = .5, 3.65, 5.65, .86, 4.75
holewall("wl", -5, 5, 9, WY, (WX - WW, WX + WW, WZ0, WZ1), tn("hwl", "#ffffff", tex=tex("cg_hwall", (1024, 1024), wallp)), 2.2)
FRW = cm("hframe", "#fff0d2", shade=(.74, .66, .84)); frame3("wf", WX - WW, WX + WW, WZ0, WZ1, WY - .06, FRW, 0, 0, .12)
SASH = []
for s in (-1, 1): e = _em(f"sash{s}"); e.location = (WX + s * (WW - .03), WY + .10, 0); q = lattice(f"sa{s}", [(0, .06), (WW - .09, WW - .035)] if s < 0 else [(-WW + .035, -WW + .09), (-.06, 0)], [(WZ0 + .03, WZ0 + .09), (4.32, 4.37), (4.96, 5.01), (WZ1 - .09, WZ1 - .03)], 0, .05, FRW, .019); q.parent = e; SASH.append((s, e))
bx("wsill", 2.2, .34, .10, (WX, WY - .12, WZ0 - .15), FRW, .012)
DESK = cm("desk", "#a8542e", shade=(.60, .46, .70), gloss=.15); DESK2 = cm("desk2", "#c87038", shade=(.62, .48, .70), gloss=.2); TIERF = cm("tierf", "#7a3f2e", shade=(.6, .48, .72))
ROW = [(2.15 + .78 * i, .50 + .64 * i) for i in range(3)]
for i, (y, z) in enumerate(ROW):
    bx(f"tf{i}", 9.6, 1.2, .5, (0, y + .22, z - .25), TIERF, .012); bx(f"db{i}", 9.6, .07, .90, (0, y - .36, z + .10), DESK, .012); bx(f"dt{i}", 9.7, .36, .06, (0, y - .26, z + .56), DESK2, .012); bx(f"dl{i}", 9.65, .05, .07, (0, y - .40, z + .20), DESK2, .008)
    for k in range(-6, 7): bx(f"dp{i}{k}", .07, .05, .36, (k * .70 + .05 + .35 * (i == 1), y - .395, z + .38), DESK2, .008)
# sky that turns from day to night behind the window, and the moon that comes up
def skyp(d, S):
    w, h = S; c = ["#141a6a", "#2a2f9a", "#6a4ac8", "#e07ab0", "#ffb070", "#a8d8f0", "#7cc4f4", "#6cb8f2", "#6cb8f2", "#6cb8f2"]; gradient(d, S, *c); R = random.Random(4)
    for i in range(50): x, y, r = R.uniform(0, w), R.uniform(0, h * .20), R.uniform(1.4, 3.2); d.ellipse((x - r, y - r, x + r, y + r), fill="#f0ecff")
SKY = pic("sky", tex("cg_hsky", (600, 1800), skyp), 14, 42, (WX, 16, 0)); MO = moon("moon", (WX, 12, 0), 1.52, 2.1); CL = cloudc("cl", (WX - .3, 11, 6.4), .55)
# ---------------- blackboard on its stand
BD = _em("bd"); BD.location = (-1.92, .95, 0); BD.rotation_euler = (0, 0, D2(8)); BW, BH = 1.42, 1.06
def board(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#211a42"); R = random.Random(2)
    for i in range(26): x, y = R.uniform(0, w), R.uniform(0, h); d.line((x, y, x + R.uniform(-160, 160), y + R.uniform(-20, 20)), fill="#292150", width=int(R.uniform(14, 40)))
    f = ImageFont.truetype(FONT, int(h * .36))
    for s, y in (("OHIO", .22), ("1878", .57)): d.text((w * .5, h * y), s, font=f, fill="#fff6e2", anchor="mm")
    d.line((w * .25, h * .397, w * .75, h * .390), fill="#ffd23f", width=9)
pic("bdp", tex("cg_board", (1136, 848), board), BW, BH, (0, -.02, 1.42), BD, d=.03); lattice("bdf", [(-BW / 2 - .07, -BW / 2 + .01), (BW / 2 - .01, BW / 2 + .07)], [(1.42 - BH / 2 - .07, 1.42 - BH / 2 + .01), (1.42 + BH / 2 - .01, 1.42 + BH / 2 + .07)], -.07, .04, DESK2).parent = BD
bx("bdt", BW + .1, .14, .035, (0, -.10, 1.42 - BH / 2 - .06), DESK2, .008, BD); [ir(f"bdl{s}", (s * (BW / 2 + .03), .02, 1.4), (s * (BW / 2 + .10), .02, 0.), .035, DESK, .010, BD) for s in (-1, 1)]; [bx(f"chk{i}", .07, .022, .022, (.30 + .12 * i, -.11, 1.42 - BH / 2 - .030), cm(f"chk{i}", ("#fff6e2", "#ffd23f")[i]), .005, BD) for i in range(2)]
# ---------------- the table and its curtain on a rail
TX, TY = .50, 1.02; TT = cm("ttop", "#dff0f6", shade=(.70, .72, .90), gloss=.4); bx("tt", 1.50, .62, .07, (TX, TY, .80), TT, .012); bx("ta", 1.36, .50, .10, (TX, TY, .73), IRONB, .010); [ir(f"tl{a}{b}", (TX + a * .62, TY + b * .22, .72), (TX + a * .62, TY + b * .22, 0), .034, IRONB, .009) for a in (-1, 1) for b in (-1, 1)]; bx("tb", 1.24, .07, .06, (TX, TY - .22, .25), IRONB, .008)
RY_, RZ_ = .52, 1.34; ir("rl", (TX - .98, RY_, RZ_), (TX + .98, RY_, RZ_), .024, BRAS, .008); [ir(f"rp{s}", (TX + s * .96, RY_, 0), (TX + s * .96, RY_, RZ_ + .03), .028, BRAS, .008) for s in (-1, 1)]; [A(_em(f"rke{s}"), T.ell(f"rk{s}", (.05, .05, .05), (TX + s * .96, RY_, RZ_ + .05), BRAS, c="noline"), .008) for s in (-1, 1)]; [bx(f"rf{s}", .10, .46, .06, (TX + s * .96, RY_, .03), BRAS, .008) for s in (-1, 1)]
CU = Curtain("cu", 1.80, 1.22, RY_, .09, cm("hcurt", "#ff6a5c", shade=(.66, .44, .72)), n=7); [setattr(sk.o, "location", (TX, 0, 0)) for _, sk in CU.o]; CORD = Tube("cord", 10, .011, cm("cordm", "#fff0d2"), .005); KN = _em("kn"); A(KN, T.ell("knb", (.030, .030, .040), ZR, BRAS, c="noline"), .006)
# ---------------- a moth is all there is
MT = _em("mt"); MTW = []; A(MT, T.ell("mtb", (.012, .012, .038), ZR, cm("mothb", "#8a5a9a"), c="noline"), .004)
for s in (-1, 1): w = _em(f"mtw{s}"); w.parent = MT; q = plate(f"mtp{s}", [(0, -.02), (s * .07, -.045), (s * .085, .0), (s * .075, .055), (s * .03, .045), (0, .02)][::s], -.004, .004, cm("moth", "#e8d0ff", shade=(.74, .66, .92))); q.rotation_euler = (math.pi / 2, 0, 0); A(w, q, .005); MTW.append((s, w))
# ---------------- cast
PR = Act(Char("pr", shirt="#5a3fc0", hair="#f4f0ff", hair_style="none"), 5); [setattr(puffball(f"prh{s}", [(s * RX * .92, .03, .02, .060), (s * RX * .96, .06, -.05, .055), (s * RX * .84, .09, .08, .055), (s * RX * .74, .15, .0, .07)], cm("prh", "#f4f0ff", shade=(.74, .70, .90)), .009), "parent", PR.ch.head) for s in (-1, 1)]
walrus(PR.ch, "#f4f0ff"); glasses(PR.ch, "#3a2f6a"); coat_tail(PR.ch, "#5a3fc0", "#ffc62e"); tie(PR.ch, "#ff5a4a", bow=True); PT = _em("pt"); PT.rotation_mode = "QUATERNION"; A(PT, tubeobj("pta", [V((0, 0, -.10)), V((0, 0, .72))], .013, WOODL, 0), .006); A(PT, T.ell("ptb", (.02, .02, .02), (0, 0, .72), fl("ptt", "#ff4a4a"), c="noline"), .005)
XS = [(0, -1.60), (0, -.92), (0, -.22), (0, .48), (0, 1.18), (0, 1.88), (1, -1.25), (1, -.55), (1, .13), (1, .83), (1, 1.53), (2, -1.60), (2, -.90), (2, -.20), (2, 1.20), (2, 1.90), (2, .50)]
COL = ("#3f8fe8", "#3dbb6a", "#ff7a3a", "#e8507a", "#2fb0a8", "#8a5bea", "#ffb52e", "#d8483a"); HC = ("#5a2f22", "#2b2430", "#d8843c", "#8a4a26", "#3a2430", "#e8b04a", "#b0502c"); ST = []
for i, (r, x) in enumerate(XS):
    a = Act(Char(f"s{i}", shirt=COL[(i * 3) % 8], hair=HC[(i * 2) % 7], hair_style="mop", moustache=i in (3, 9, 14), scale=(.96, 1., .92)[i % 3]), 3 + 4 * i); y, z = ROW[r]
    if i in (2, 8, 15): bun(a.ch, HC[(i * 2) % 7])
    elif i in (5, 10, 12): glasses(a.ch, "#3a2f6a")
    tie(a.ch, ("#ffd23f", "#fff0d2", "#ff5a4a")[i % 3], bow=i % 2 == 0)
    b = _em(f"nb{i}"); b.location = (x + .02, y - .27, z + .592); b.rotation_euler = (.0, 0, .06 * (i % 3 - 1)); [setattr(bx(f"nb{i}{s}", .13, .17, .022, (s * .066, 0, .012), PAPER, .006, b, .004), "rotation_euler", (0, -s * .10, 0)) for s in (-1, 1)]; pc = tubeobj(f"pc{i}", [V((0, .0, -.045)), V((.02, .02, .13))], .009, cm(f"penc{i % 3}", ("#ffc62e", "#ff5a4a", "#3dbb6a")[i % 3]), 0); _hull(pc, .004, taper=0); ST.append((a, x, y, z, pc, i, r))
finish_uv()
KC = [(155, (-2.0, .60, 1.0), (-1.99, .95, 1.0), 45), (163, (-2.0, .58, 1.0), (-1.99, .95, 1.0), 45), (170, (-1.56, -3.05, 1.44), (-1.53, .95, 1.36), 45), (186, (-1.46, -3.45, 1.46), (-1.46, .95, 1.36), 45), (204, (-1.20, -3.6, 1.52), (-1.16, .95, 1.42), 45), (224, (-.10, -4.55, 1.85), (-.08, 1.0, 1.72), 45), (250, (-.06, -4.40, 1.80), (-.07, 1.0, 1.66), 45), (268, (-.08, -4.05, 1.80), (-.10, 1.0, 1.62), 45), (288, (-.50, -3.25, 1.74), (-.50, 1.0, 1.52), 45), (299, (-.40, -3.0, 1.9), (-.40, 1.0, 1.74), 45), (311, (.36, -.4, 3.45), (.42, 4.4, 4.25), 45), (319, (.50, 4.2, 4.50), (.50, 12, 4.52), 45), (322, (.50, 4.95, 4.50), (.50, 12, 4.50), 45)]
def anim(f):
    C.ARM_L = .27; op = ez(f, OPEN, OPEN + 9) + .03 * damp(f - OPEN - 9, 5, .7) * (f > OPEN + 9); CU.set(clamp(op), f, .22); [setattr(e, "rotation_euler", (0, 0, -s * (1.85 * ez(f, NIGHT + 1, NIGHT + 13) + .04 * math.sin(f * .3) * ez(f, 306, 314)))) for s, e in SASH]
    ns = ez(f, NIGHT - 4, NIGHT + 14); SKY.location.z = lerp(17.5, -10., ns); MO.location.z = lerp(-3., 4.50, ez(f, NIGHT, NIGHT + 19)); CL.location.x = WX - .3 + .01 * (f - 163); show(CL, .55 * (1 - ez(f, NIGHT - 6, NIGHT + 4)))
    # professor
    yw = lerp(-24, 14, ez(f, 208, 218)); px, py = -.86, .62; PR.at(px, py, yw); W = lambda a, b, c: V((px + a, py + b, c)); tap = bump(f, 170, 3) + .8 * bump(f, 180, 3) + .8 * bump(f, 187, 3) + .8 * bump(f, 194, 3) + .8 * bump(f, 201, 3); dn = ez(f, 206, 215); u78 = ez(f, 174, 179); sw = ez(f, 179, 203)
    pull = ez(f, OPEN - 5, OPEN) - ez(f, OPEN + 8, OPEN + 14); gr = ez(f, 238, 245) * (1 - ez(f, OPEN + 12, OPEN + 18)); shr = ez(f, SHRUG - 3, SHRUG + 3)
    cz = 1.04 - .20 * pull; cp = V((TX - .98 + .05, RY_ - .07, cz)); hL = W(.30, -.20, .60 + .02 * math.sin(f * .2)).lerp(cp + V((0, -.012, 0)), gr).lerp(W(.36, -.22, .92), shr)
    hR = W(-.24, -.20, 1.00 - .10 * u78).lerp(W(-.26, -.20, .62), dn).lerp(W(-.36, -.22, .92), shr); tgt = V((-1.50, .80, 1.66)).lerp(V((lerp(-2.24, -1.62, sw), .80, 1.30)), u78) + V((0, -.05 * (1 - tap), 0)); d = (tgt - hR).normalized().lerp(V((-.25, -.22, -1)).normalized(), dn).lerp(V((-.25, -.1, 1)).normalized(), shr)
    PR.pose(f, pick(f, "cc_shine", (178, "smile"), (206, "smug"), (222, "happy"), (246, "ip_sly"), (OPEN + 3, "dl_joy"), (OPEN + 14, "bs_huh"), (FALL - 6, "nervous"), (SHRUG, "pt_huh")), armL=hL, armR=hR, look=-1 if f < 206 else pick(f, 0, (238, 1), (OPEN + 20, 0)), head_yaw=.55 * ez(f, OPEN + 6, OPEN + 12) * (1 - ez(f, SHRUG - 6, SHRUG)) + (.10 if f < 206 else 0), head_tilt=.12 * shr + .03 * math.sin(f * .1), head_nod=-.06 * tap, bob=.02 * shr - .015 * pull, poles={"L": (.5, -.2, -.6), "R": (-.5, -.2, -.6)})
    bpy.context.view_layer.update(); hold(PT, PR.ch.hand_world("R"), d); q = V((TX - .98 + .05, RY_ - .05, RZ_)); CORD.set([q.lerp(cp, i / 9) + V((.012 * math.sin(f * .1) * math.sin(math.pi * i / 9), 0, 0)) for i in range(10)]); KN.location = cp + V((0, 0, -.02))
    # students: eager, pencils up; then every face falls
    for a, x, y, z, pc, i, r in ST:
        a.at(x, y, clamp((TX - x) * 22, -30, 30) if f > 215 or True else 0, z); t0 = (i * 5) % 11; e = ez(f, 224 + t0 * .7, 232 + t0 * .7) * (1 - ez(f, OPEN + 6 + t0 * .4, OPEN + 14 + t0 * .4)); fl_ = ez(f, FALL + t0 * .5, FALL + 6 + t0 * .5); wr = f < 222
        ex = pick(f, ("smile", "happy", "neutral", "cc_shine")[i % 4], (222 + t0, ("hh_star", "cc_shine", "ip_sly", "dl_joy", "happy")[i % 5]), (OPEN + 4 + t0 // 2, ("bs_gape", "bs_huh", "pt_huh", "ck_awe")[i % 4]), (FALL + t0 // 2, ("ip_pout", "worried", "bored", "tn_down", "ip_pout")[i % 5]), (SHRUG + 4 + t0 // 2, ("bored", "tn_down", "ip_pout", "skeptical")[i % 4]))
        wx = .022 * math.sin(f * .9 + i) if wr else 0; hr = V((x - .05 + wx, y - .265 + wx * .5, z + .645)).lerp(V((x - .17, y - .24, z + .96 + .03 * math.sin(f * .45 + i * 2))), e); hl = V((x + .15, y - .27, z + .625))
        a.pose(f, ex, armR=hr, armL=hl, lean=.10 * e + .05 - .02 * fl_, head_nod=.05 + .16 * fl_ + (.10 if wr else 0), head_tilt=.07 * math.sin(f * .08 + i * 1.3) + .10 * fl_ * (1, -1)[i % 2], look=pick(f, -1 if x > -1 else 0, (212, 0), (SHRUG, -1 if x > 0 else 0)), bob=.018 * e * abs(math.sin(f * .3 + i)) - .03 * fl_)
        if r < 3: bpy.context.view_layer.update() if i == 0 else None
    bpy.context.view_layer.update()
    for a, x, y, z, pc, i, r in ST: pc.location = a.ch.hand_world("R") + V((0, -.02, .012))
    # moth
    u = clamp((f - OPEN - 7) / 44); on(MT, 0 < u < 1); MT.location = V((TX - .05, TY - .32, .92)) + V((.10 * math.sin(f * .30) + 1.55 * u ** 1.5, -.40 * u, .10 * abs(math.sin(f * .42)) + .20 * u)); MT.rotation_euler = (.15, .3 * math.sin(f * .3), .2); show(MT, 1.6 * min(1, u * 8)); [setattr(w, "rotation_euler", (0, 0, s * (.2 + 1.0 * abs(math.sin(f * 1.1))))) for s, w in MTW]
    camk(f, KC, 9, V((-1.5, .8, 1.4)) if f < 212 else V((.3, .9, 1.4)) if f < 303 else V((.5, 4.6, 4.4)))
run2(anim)
