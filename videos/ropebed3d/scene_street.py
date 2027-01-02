# Old London in the snow. 124-268 "In old London, if you were freezing and broke, you could still buy one warm place to spend the night."
# 124 falls out of the snowy sky (scene_night ends in the snowy window), 268 ends on the top row of the price board: a bench and one coin (scene_rooms begins on the bench).
import os; os.environ["BLIGHT"] = "ropestreet"
from rbkit import *; from rbkit import _em, _hull, _cyl
LON, FREEZE, BROKE, BUY, WARM, NIGHT_ = 137, 163, 196, 220, 230, 255; YH = 1.35
# ---------------- ground, houses, a gap with the lane and the clock tower
SNM = mk("rb_sng", "#e8eeff", shade=(.62, .68, .98)); G_ = []
for j in range(46):
    y = lerp(-6, 18, (j / 45) ** 1.6); G_.append([V((x, y, (.035 * math.sin(x * 1.9 + y) + .025 * math.sin(x * 3.7 - y * 1.3) - .02) * (1 - math.exp(-(y / .75) ** 4)))) for x in np.linspace(-9, 9, 90)])     # trodden flat where he walks
grid_obj("sng", G_, SNM, ol=0); H1 = [ldn("h0", -5.15, YH, 2.5, 3.5, "#8a5a9a", 3, .4, 2), ldn("h1", .10, YH, 1.9, 3.1, "#b8604a", 7, .5, 2), ldn("h2", 2.35, YH, 2.5, 3.9, "#7a64b0", 11, .5, 2, gz=2.15), ldn("h3", 5.0, YH, 2.6, 3.2, "#b8604a", 5, .5, 2)]
[ldn(f"k{i}", *q) for i, q in enumerate(((-3.9, 5.6, 2.2, 3.4, "#6a5aa8", 4, .6, 2), (-1.15, 5.9, 2.4, 2.9, "#9a5a80", 9, .6, 2), (-6.4, 6.0, 2.6, 4.0, "#7a5aa0", 2, .6, 2), (1.4, 6.0, 2.4, 3.6, "#7a5aa0", 6, .6, 2), (-5.3, 10.5, 3, 3.6, "#5a5ab0", 14, .6, 3), (.2, 10.5, 3.2, 3.9, "#5a5ab0", 15, .6, 3), (4.2, 10.0, 3.2, 4.4, "#5a5ab0", 16, .6, 3)))]
# the clock tower (our own simple one)
TW_ = _em("twr"); TW_.location = (-2.55, 12.5, 0); TM = mk("rb_tw", "#c8a070", shade=(.62, .52, .78)); ib("tw0", 1.5, 1.5, 6.6, (0, .75, 3.3), TM, .02, .030, TW_); [ib(f"tw1{s}", .20, .20, 6.9, (s * .72, 0, 3.45), mk("rb_tw2", "#e0bc88", shade=(.64, .54, .76)), .02, .024, TW_) for s in (-1, 1)]; [ib(f"tw2{i}", 1.8, 1.7, .16, (0, .72, z), mk("rb_tw2", "#e0bc88"), .02, .024, TW_) for i, z in enumerate((4.55, 6.55))]; [ib(f"tw5{i}", .16, .08, .9, ((i - 1) * .38, -.02, 3.6), T.flat("rb_tww", "#ffd25a", 1.05), 0, .018, TW_) for i in range(3)]
CLK = Clock("tclk", .54, TW_, (0, -.03, 5.55)); CLK.hand(9.1); o = lathe("tw3", [(0, 6.62), (1.12, 6.62), (1.05, 6.75), (.62, 7.3), (.60, 7.7), (.70, 7.72), (.05, 9.2), (0, 9.2)], mk("lds", "#f4f7ff"), "noline", 4, smooth=False); o.rotation_euler = (0, 0, math.pi / 4); o.location = (0, .75, 0); A(TW_, o, .032); T_ = glow("tgl", (-2.55, 12.2, 5.55), 1.7, "#ffe28a", .30)
MO_ = T.ell("moon", (1.5, .1, 1.5), (3.6, 40, 17.5), T.flat("rb_moon", "#fff2b8", 1.05), c="noline", seg=40, rings=20); MO_.visible_shadow = False; glow("mgl", (3.6, 39, 17.5), 4.2, "#fff2b8", .30)
SK_ = T.box("skyb", (90, .1, 60), (0, 46, 22), emit_tex("rb_sky", tex("rb_skyt", (64, 800), lambda d, S: gradient(d, S, "#141f66", "#2f48a8", "#8a8edc"))), c="noline"); uvplane(SK_); SK_.visible_shadow = False
# ---------------- lamp post, railings in front, barrel
lamppost("lp", -.98, .72, .80); LG = glow("lpg", (-.98, .60, 1.98), .85, "#ffd86a", .50); snowcap("lps", [(-1.10, 2.26), (-.86, 2.26)], .60, .84, .06); LF = glow("lpf", (-.98, .25, .016), (1.25, .75), "#ffd86a", .34, flat=True)
for s, (x0, x1) in enumerate(((-5.0, -3.05),)):
    lattice(f"ra{s}", [(x0 + .17 * i, x0 + .17 * i + .035) for i in range(12)], [(.0, .04), (.52, .57)], -1.72, -1.685, IRON, .008); snowcap(f"ras{s}", [(x0 - .03, .57), (x0 + 1.95, .57)], -1.76, -1.64, .07)
e = _em("brl"); e.location = (3.55, .72, 0); A(e, lathe("br0", [(0, -.05), (.23, -.05), (.27, .12), (.29, .33), (.27, .54), (.23, .66), (0, .66)], WOODL, "noline", 36, smooth=True), .010); [A(e, torus(f"br{i}", r, .014, (0, 0, z), O_, IRON, c="noline", seg=36, rs=8), .004) for i, (r, z) in enumerate(((.272, .14), (.272, .52)))]; snowcap("brs", [(-.24, .65), (.24, .65)], -.22, .22, .13, e)
# ---------------- the warm house: door and price board
DX, DW, DH = 2.32, .92, 1.88; WH_ = _em("wh"); WH_.location = (0, YH, 0)
def warmdoor(d, S):
    W_, H_ = S; gradient(d, S, "#ffb84a", "#ffd06a", "#ffe9a8"); I_ = "#8a4a2a"; [d.line((i * W_ / 6, 0, i * W_ / 6, H_ * .80), fill="#f0a440", width=6) for i in range(1, 6)]; d.rectangle((0, H_ * .80, W_, H_), fill="#d8803a"); d.line((0, H_ * .80, W_, H_ * .80), fill=I_, width=9)
    d.rounded_rectangle((W_ * .52, H_ * .50, W_ * .92, H_ * .86), 14, fill="#5a4470", outline="#2a1a30", width=9); d.rounded_rectangle((W_ * .60, H_ * .60, W_ * .84, H_ * .75), 10, fill="#ff7a2a", outline="#2a1a30", width=7); d.polygon([(W_ * .63, H_ * .74), (W_ * .72, H_ * .62), (W_ * .81, H_ * .74)], fill="#ffe25a"); d.rectangle((W_ * .66, 0, W_ * .77, H_ * .50), fill="#5a4470", outline="#2a1a30", width=8)
pic("wdp", tex("rb_wdoor", (460, 940), warmdoor), DW, DH, (DX, -.030, DH / 2), WH_, em=1.12); q = lattice("wdf", [(DX - DW / 2 - .13, DX - DW / 2 + .01), (DX + DW / 2 - .01, DX + DW / 2 + .13)], [(DH - .01, DH + .14)], -.10, .05, mk("rb_dfr", "#e84a3a", shade=(.62, .44, .64)), .010); q.parent = WH_; ib("wst", DW + .46, .42, .11, (DX, -.24, .05), STONE, .015, .010, WH_); snowcap("wsn", [(DX - DW / 2 - .16, DH + .13), (DX + DW / 2 + .16, DH + .13)], -.16, .04, .13, WH_)
e = _em("dlf"); e.parent = WH_; e.location = (DX + DW / 2 + .03, -.12, 0); e.rotation_euler = (0, 0, .30); ib("dl0", .70, .05, DH - .06, (.36, 0, DH / 2), mk("rb_dl", "#2f8f7a", shade=(.52, .52, .74)), .01, .010, e); [ib(f"dl{i}", .46, .025, h, (.36, -.036, z), mk("rb_dl2", "#24705f"), .008, .006, e) for i, (z, h) in enumerate(((.46, .58), (1.30, .74)))]
WG = glow("wg", (DX, YH - .22, 1.0), (1.30, 1.7), "#ffb84a", .42); WF = glow("wf", (DX - .35, .35, .07), (1.70, 1.0), "#ffc25a", .62, flat=True); WL = lantern3("wl", (DX - .80, YH - .34, 2.42), .10, 1.05); WLG = glow("wlg", (DX - .80, YH - .42, 2.10), .62, "#ffdf8a", .45); ir("wlb", (DX - .80, YH, 2.44), (DX - .80, YH - .40, 2.44), .016, IRON, .006)
BX, BZ, BW, BH = 1.36, 1.24, .74, .814; ib("bdb", BW + .12, .07, BH + .12, (BX, YH - .055, BZ), WOODD, .015, .011); pic("bdp", board_pic(), BW, BH, (BX, YH - .098, BZ), None, toon_=True); snowcap("bds", [(BX - BW / 2 - .05, BZ + BH / 2 + .05), (BX + BW / 2 + .05, BZ + BH / 2 + .05)], YH - .12, YH + .0, .10)
ROW = BZ + BH / 3
# ---------------- hero, breath, pockets, moth, snow
HE = hero(); PF = puffs("bre", 5, "#f4f8ff"); SN = Snow("sn", 150, (-4.2, -1.5, 0), (3.6, 1.2, 4.2), .026, .026); SF = Snow("sf", 34, (-3.4, -2.6, .1), (2.6, -1.7, 3.2), .022, .030, 5); SB = Snow("sb", 110, (-6.5, 2.5, .4), (4.5, 9., 10.), .055, .034, 8)
PK = []
for s in (-1, 1): e = _em(f"pk{s}"); q = grid_obj(f"pkc{s}", [[V((.052 * (1 - .15 * v) * math.cos(a), .020 * math.sin(a), -.115 * v)) for a in np.linspace(0, TAU, 14, endpoint=False)] for v in (0, .15, .4, .7, .9, .98)], mk("rb_pkc", "#fff4dc", shade=(.78, .72, .90)), True, .006, e); PK.append(e)
MT = _em("moth"); A(MT, T.ell("mtb", (.012, .012, .030), O_, mk("rb_mt", "#8a6a9a"), c="noline", seg=12, rings=8), .004); MW = []
for s in (-1, 1): e = _em(f"mw{s}"); e.parent = MT; A(e, T.ell(f"mwe{s}", (.034, .006, .030), (s * .034, 0, .012), mk("rb_mtw", "#ffe0b0", shade=(.76, .64, .80)), c="noline", seg=16, rings=8), .004); MW.append((s, e))
finish_uv()
KC = [(124, (-2.05, -4.4, 2.2), (-2.35, 12, 8.6), 44), (133, (-2.05, -4.3, 2.0), (-2.40, 12, 5.6), 46), (146, (-1.95, -3.35, 1.18), (-1.95, .5, 1.12), 47), (163, (-1.45, -2.65, 1.06), (-1.42, 0, .92), 45), (186, (-.72, -2.55, 1.04), (-.62, 0, .86), 45), (204, (-.50, -2.30, 1.02), (-.48, 0, .84), 44), (216, (-.40, -2.65, 1.06), (-.40, 0, .92), 47), (233, (.45, -3.45, 1.18), (.62, .4, 1.06), 52), (245, (1.05, -2.70, 1.22), (1.14, .7, 1.14), 50), (258, (1.34, -.45, 1.36), (BX - .03, YH, 1.36), 40), (268, (BX - .165, .62, ROW - .01), (BX - .17, YH - .1, ROW - .01), 34), (269, (BX - .17, .64, ROW - .01), (BX - .17, YH - .1, ROW - .01), 33)]
KICKS += [(BROKE, .35)]
def way(f):
    a = -2.55 + 1.98 * (lin(f, 128, 186) * .7 + .3 * e2(f, 124, 190)); b = 1.17 * e2(f, 220, 243); return a + b
def anim(f):
    x = way(f); d = x + 2.55; mv = clamp((way(f + 1) - x) / .015); far = e2(f, 220, 243); y = .10 * far; brr = e2(f, FREEZE - 5, FREEZE) * (1 - e2(f, 190, 196)) + .5 * (1 - e2(f, 160, 165)); jit = .0055 * brr * math.sin(f * 2.9)
    yw = key(f, (186, 52), (193, 0), (217, 0), (223, 74), (240, 80), (247, 128)); ex = pick(f, "worried", (LON + 6, "tn_cross"), (FREEZE - 1, "cc_teeth"), (184, "worried"), (BROKE - 1, "ip_pout"), (206, "bs_beg"), (WARM - 11, "bs_huh"), (WARM - 1, "rm_adore")); W_ = V((x, y, 0)); Rz = Matrix.Rotation(D2(yw), 3, "Z"); pk = e2(f, BROKE - 7, BROKE + 1); back = e2(f, 214, 221); ph = d / .54
    hug = {"L": W_ + Rz @ V((-.075 + jit, -.205, .74)), "R": W_ + Rz @ V((.075 + jit, -.215, .69))}; pull = {q: W_ + Rz @ V((s * (.165 + .075 * pk), -.085, .66 - .07 * pk)) for q, s in (("L", 1), ("R", -1))}; walk_ = {q: W_ + Rz @ V((s * .175, -s * .10 * math.sin(ph * TAU) * -1, .53)) for q, s in (("L", 1), ("R", -1))}; point = W_ + Rz @ V((.16, -.36, .93)); q = e2(f, 186, 190); H_ = {}
    for s in "LR": H_[s] = hug[s].lerp(pull[s], q).lerp(walk_[s], back)
    if f > 238: t = e2(f, 238, 245); H_["R"] = H_["R"].lerp(W_ + Rz @ V((-.10, -.22, .86)), t); H_["L"] = H_["L"].lerp(W_ + Rz @ V((.10, -.22, .86)), t)
    walk(HE, f, x + jit, y, yw, d, mv, .27, expr=ex, armL=H_["L"], armR=H_["R"], lean=.14 * (1 - e2(f, 184, 192)) + .04 * mv, head_yaw=(-.42 + .28 * math.sin((f - 137) * .13) * (1 - e2(f, 156, 162))) * (1 - e2(f, 186, 193)) - .30 * e2(f, 200, 206) * (1 - e2(f, 212, 218)) + (-.40 if f > 224 else 0) * e2(f, 224, 232) * (1 - e2(f, 241, 246)), head_tilt=.04 * brr * math.sin(f * 2.3) + .10 * e2(f, 204, 210) * (1 - e2(f, 214, 219)), head_nod=.10 * (1 - far) - .10 * far, nb=ex in ("cc_teeth", "rm_adore"), look=0)
    # pocket linings: pulled out by the hands, hang down afterwards
    for (e, s) in zip(PK, (-1, 1)): e.location = HE.ch.torso.matrix_world @ V((s * .150, -.055, -.10)); e.rotation_euler = (0, -s * (.75 * pk - .25 * e2(f, 203, 210) + .10 * math.sin(f * .5) * mv), D2(yw)); show(e, pk + 1e-4)
    u = max(0, (f - BROKE - 1) / 29); on(MT, BROKE < f < BROKE + 42); MT.location = V((x + .26 + .16 * u + .08 * math.sin(f * .33), -.30 + .1 * u, .60 + 1.55 * u + 3.6 * max(0, u - .72) ** 1.3 + .05 * math.sin(f * .7))); show(MT, 1.5 * min(1, max(0.001, u * 5))); MT.rotation_euler = (.3, 0, .4 * math.sin(f * .2)); [setattr(e, "rotation_euler", (0, 0, -s * (.35 + .85 * abs(math.sin(f * 1.05)))) if False else (0, -s * (.9 * math.sin(f * 1.3)), 0)) for s, e in MW]
    nopuff(PF); hm = HE.ch.head.matrix_world
    for i, o in enumerate(PF):
        t = ((f - 128 - 9.6 * i) % 48) / 26
        if 0 < t < 1 and f - t * 26 < 172: f0 = f - t * 26; p = V((way(f0) + jit, .0, 1.09)) + Matrix.Rotation(D2(key(f0, (186, 62), (193, 0), (217, 0), (223, 82), (240, 90))), 3, "Z") @ V((0, -.30, 0)); o.location = p + V((.02 * i, -.10 * t, .30 * t)) + Matrix.Rotation(D2(20), 3, "Z") @ V((.10 + .30 * t, .02, 0)); o.rotation_euler = (0, t, i); show(o, .040 * math.sin(math.pi * t ** .7))
    k = 1 + .03 * math.sin(f * .33) + .02 * math.sin(f * .81); LG.scale = (.85 * k,) * 3; WG.scale = (1.30 * k, 1.7 * k, 1); WLG.scale = (.62 * k,) * 3; WL.rotation_euler = (0, .10 * math.sin(f * .09), 0)
    SN.at(f); SF.at(f); SB.at(f); camk(f, KC, 7, CLK.e.matrix_world.translation if f < 138 else HE.ch.head.matrix_world.translation if f < 246 else V((BX, YH - .1, ROW)))
run2(anim)
