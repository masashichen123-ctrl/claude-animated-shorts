# The boss's office. 748-836 "He shows his boss. His boss loves it! So they start selling them."
# 1247-1396 "And Earle? He became vice president. All because dinner was dangerous."
import os; os.environ["BLIGHT"] = "boss"
from bkit import *; from bkit import _em, _hull, _cyl, _solid
YB = 1.9; GIVE, SLAP, LOVE, FL = 768, 785, 792, (800, 806, 813); SPIN0, SPIN1, FEET = 1262, 1281, 1286; O1, O2, O3 = 1344, 1354, 1366; HOP0, HOP1, GRAB, ARR, OPEN = 1365, 1372, 1379, 1390, 1385
def wallp(d, S): w, h = S; wallpaint(d, S, "#2f9a90", "#38a89c", None, 8); [d.polygon([(w * (i + .5) / 4 + 0, h * (j + .5 * (i % 2)) / 4 - 26), (w * (i + .5) / 4 + 17, h * (j + .5 * (i % 2)) / 4), (w * (i + .5) / 4, h * (j + .5 * (i % 2)) / 4 + 26), (w * (i + .5) / 4 - 17, h * (j + .5 * (i % 2)) / 4)], fill="#e8b84a") for i in range(4) for j in range(5)]
def city(d, S):
    w, h = S; gradient(d, S, "#ff9a5a", "#ffc27a", "#ffe6a8"); R_ = random.Random(6); d.ellipse((w * .58, h * .16, w * .80, h * .38), fill="#fff6cc")
    for k, (c, w0, t0) in enumerate((("#d8806a", 130, .46), ("#a85a6a", 170, .58))):
        x = -30
        while x < w: b = R_.uniform(w0 * .7, w0 * 1.3); t = h * (t0 + R_.uniform(-.09, .09)); d.rectangle((x, t, x + b, h), fill=c); [d.rectangle((x + b * (.16 + .28 * i), t + 34 + 74 * j, x + b * (.16 + .28 * i) + 26, t + 72 + 74 * j), fill="#ffe08a") for i in range(3) for j in range(7) if R_.random() < .75]; x += b + 6
WM = T.toon("of_wall", "#ffffff", tex=tex("of_wallp", (900, 900), wallp), shadow=SH); FLM = T.toon("of_floor", "#ffffff", tex=P.planks("of_floorp", "#a8623c", "#7a4030", 7, nails=False, knots=False, size=1024), shadow=SH); DAD, TRM, DK, DKL = bm_("odad", "#8a4a34", shade=(.62, .48, .66)), bm_("otrm", "#d89a4a", shade=(.70, .54, .62)), bm_("dk", "#9c4f34", shade=(.62, .46, .64)), bm_("dkl", "#c07048", shade=(.64, .48, .64)); RED = bm_("chr", "#c8324a", shade=(.62, .42, .64)); REDL = bm_("chrl", "#e04a5c", shade=(.64, .44, .64))
DX0, DX1, DH = 1.72, 2.52, 2.0; DXM = (DX0 + DX1) / 2
def wb(nm, x0, x1, z0, z1, m, k=1.5): o = T.box(nm, (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, YB + .08, (z0 + z1) / 2), m, c="noline"); T.uv_box(o, k)
for i, (a, b) in enumerate(((-5, DX0), (DX1, 7))): wb(f"w{i}", a, b, 0, 4.6, WM); s_ = -.11 if i == 0 else .11; c0, c1 = (a, b - .11) if i == 0 else (a + .11, b); ib(f"dd{i}", c1 - c0, .06, .84, ((c0 + c1) / 2, YB - .01, .42), DAD, 0, .006); ib(f"dt{i}", c1 - c0, .11, .07, ((c0 + c1) / 2, YB - .02, .87), TRM, .01, .007); ib(f"db{i}", c1 - c0, .10, .13, ((c0 + c1) / 2, YB - .02, .055), TRM, .01, .007)
wb("wo", DX0, DX1, DH, 4.6, WM); o = T.box("floor", (15, 9, .1), (1, -2.4, -.05), FLM, c="noline"); T.uv_box(o, 1.9); [ib(f"pn{i}", .46, .03, .50, (-4.6 + .62 * i, YB - .05, .46), DKL, .012, .006) for i in range(10)]; ib("cor", 12, .16, .16, (1, YB - .05, 3.5), TRM, .02, .01)
def arch(nm, x0, x1, h, t, y0, y1, m):
    bm = bmesh.new(); pr = [(x0 - t, -.05), (x0, -.05), (x0, h), (x1, h), (x1, -.05), (x1 + t, -.05), (x1 + t, h + t), (x0 - t, h + t)]; a = [bm.verts.new((x, y0, z)) for x, z in pr]; b = [bm.verts.new((x, y1, z)) for x, z in pr]
    for q, fl in ((a, 1), (b, -1)): [bm.faces.new([q[i] for i in L][::fl]) for L in ((0, 1, 2, 7), (2, 3, 6, 7), (3, 4, 5, 6))]
    [bm.faces.new((a[i], b[i], b[(i + 1) % 8], a[(i + 1) % 8])) for i in range(8)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(nm, bm, m, "noline", smooth=False); _hull(o, .012, taper=0)
arch("dfr", DX0 + .02, DX1 - .02, DH - .02, .12, YB - .11, YB + .20, TRM)
# the kitchen behind the door
o = T.box("kw", (3.4, .1, 3.2), (DXM, 3.5, 1.6), T.toon("of_kw", "#ffffff", tex=tex("ks_wallp", (768, 768), lambda d, S: wallpaint(d, S, "#f2745c", "#f5806a", "#ffb08a", 6)), shadow=SH), c="noline"); T.uv_box(o, 1.5)
LEAF = _em("leaf"); LEAF.location = (DX1 - .03, YB + .02, 0); WZ = 1.30; o = lattice("lf", [(-.74, -.60), (-.14, 0)], [(.015, WZ - .23), (WZ + .23, 1.965)], -.03, .03, bm_("dgr", "#3f9e5a", shade=(.54, .50, .74)), .010); o.parent = LEAF; q = lattice("lfr", [(-.66, -.585), (-.155, -.08)], [(WZ - .29, WZ - .215), (WZ + .215, WZ + .29)], -.055, -.02, TRM, .007); q.parent = LEAF; E_("lfk", (.036,) * 3, (-.675, -.07, .90), GLD, LEAF, .006); [A(LEAF, box(f"lfp{z}", .50, .02, .34, (-.37, -.038, z), bm_("dgrl", "#58b86e", shade=(.54, .50, .74)), .008), .006) for z in (.36, .80)]
# a picture of what is behind the door: a pan
def pansign(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#fff3d8"); d.ellipse((w * .16, h * .34, w * .60, h * .78), fill="#4a4f7a", outline=INK, width=9); d.ellipse((w * .24, h * .42, w * .52, h * .70), fill="#6a70a4"); d.line((w * .60, h * .52, w * .90, h * .36), fill=INK, width=34); d.line((w * .61, h * .515, w * .89, h * .365), fill="#e2463a", width=18); [d.line([(w * (.28 + .10 * i) + 9 * math.sin(j), h * (.28 - .035 * j)) for j in range(6)], fill="#c8788a", width=8) for i in range(3)]
ib("sgb", .50, .03, .32, (DXM, YB - .045, 2.36), DK, .008); pic("sgp", tex("of_pan", (560, 360), pansign), .44, .27, (DXM, YB - .068, 2.36), d=.014)
def bossp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#7a3f8f"); d.ellipse((w * .05, h * .70, w * .95, h * 1.4), fill="#4a2a66", outline=INK, width=10); d.ellipse((w * .20, h * .16, w * .80, h * .72), fill="#fbf8f4", outline=INK, width=11); [d.ellipse((x - 11, h * .40 - 17, x + 11, h * .40 + 17), fill=INK) for x in (w * .39, w * .61)]; [d.ellipse((w * .5 + s * w * .02 - (w * .18 if s < 0 else 0), h * .49, w * .5 + s * w * .02 + (w * .18 if s > 0 else 0), h * .60), fill="#e8e2ea", outline=INK, width=9) for s in (-1, 1)]; [d.ellipse((x - 26, h * .34, x + 26, h * .46), fill="#e8e2ea", outline=INK, width=8) for x in (w * .20, w * .80)]; [d.line((w * .5 + s * w * .06, h * .325, w * .5 + s * w * .18, h * .30), fill=INK, width=13) for s in (-1, 1)]
ib("ptb", .74, .05, .88, (.22, YB - .04, 2.30), GLD, .02, .010); pic("ptp", tex("of_boss", (600, 740), bossp), .60, .74, (.22, YB - .072, 2.30), d=.02)
for i, (x, w) in enumerate(((-1.10, .92), (1.12, .60))): window(f"wn{i}", x, 1.98, w, 1.20, YB, tex("of_city", (900, 1000), city), TRM, 1.05, 1, 1)
VEL = bm_("vel", "#c8324a", shade=(.60, .42, .62)); [cloth(f"cu{i}{s}", x + s * w / 2 - .13 + .03 * s, x + s * w / 2 + .13 + .03 * s, YB - .22, 1.22, 2.78, 3, .035, VEL) for i, (x, w) in enumerate(((-1.10, 1.06), (1.12, .66))) for s in (-1, 1)]
# desk, huge
DE = _em("desk"); ib("dtop", 1.62, .46, .07, (.50, .52, .775), DKL, .02, .010); ib("dbod", 1.46, .36, .70, (.50, .53, .38), DK, .012, .009); [ib(f"dp{i}", .40, .03, .44, (.02 + .48 * i, .345, .42), DKL, .012, .007) for i in range(3)]; ib("dft", 1.54, .42, .09, (.50, .53, .045), DKL, .012, .008); [E_(f"dkn{i}", (.024,) * 3, (.02 + .48 * i, .315, .44), GLD, None, .005, seg=14, rings=10) for i in range(3)]
ST_ = [ib(f"pp{i}", .24, .17, .022, (1.02 + .008 * (i % 3), .52, .823 + .024 * i), bm_("ppr" + str(i % 2), ("#fff4e0", "#ffdf9a")[i % 2]), .003, .005) for i in range(6)]
lath("phb", [(0, 0), (.075, 0), (.070, .02), (.020, .04), (.016, .20), (.026, .22), (0, .225)], bm_("ph", "#2f3560", gloss=.5), (.76, .60, .812), .006, None, 28); o = lath("phm", [(0, 0), (.018, 0), (.040, .05), (0, .045)], bm_("ph", "#2f3560"), (.76, .575, 1.045), .006, None, 24, rot=(1.45, 0, 0)); lath("ink", [(0, 0), (.040, 0), (.044, .05), (.020, .062), (.022, .078), (0, .078)], bm_("inkp", "#3f8fe0", gloss=.6), (.60, .46, .812), .006, None, 24)
LMP = _em("dlamp"); LMP.location = (1.22, .56, .81); lath("dl1", [(0, 0), (.08, 0), (.07, .025), (.014, .04), (.012, .30), (0, .30)], GLD, ZERO, .006, LMP, 28); lath("dl2", [(0, .12), (.04, .12), (.09, .08), (.135, 0), (.125, -.004), (0, .05)], bm_("dlg", "#48b46a", gloss=.5), (0, 0, .28), .008, LMP, 34); g_ = glow("dlgl", (0, -.10, .22), .34, "#ffe9a0", .5); g_.parent = LMP
PLT = lath("pot", [(0, 0), (.16, 0), (.21, .30), (.235, .30), (.235, .37), (0, .36)], bm_("pot", "#e2a03a"), (-1.72, 1.45, 0), .009, None, 30); puffball("ptg", [(0, 0, .62, .26), (.17, .02, .52, .19), (-.17, 0, .52, .19), (0, 0, .92, .21), (.08, 0, 1.18, .15)], BUSHM2, .010).location = (-1.72, 1.45, 0); o = T.ell("rug", (1.75, .95, .02), (.45, -.15, .014), bm_("rug", "#3f4fa8", shade=(.58, .52, .82)), c="noline", seg=60, rings=10); _hull(o, .008, taper=0); o = T.ell("rug2", (1.55, .80, .02), (.45, -.15, .020), bm_("rug2", "#5a6ad0", shade=(.58, .52, .82)), c="noline", seg=60, rings=10)
finish_uv(); sc.view_settings.exposure = .02
EA = earle(); BO = boss(); H = Hand("hn", .30, kinds=("tan",) * 5); PF = puffs(7); PF2 = puffs(7); PF3 = puffs(8); ST = starset(12, "st"); HRT = [heart(f"ht{i}") for i in range(7)]; CF = confetti("cf", 46); PW = PlasterWipe(); PW2 = PlasterWipe("pw2", "pink"); CW = CloudWipe()
PA = plaster("pa", .24, .080, None, .010, "tan", .006); hz = BO.ch.head
def onhead(nm, kind, x, z, rot, L=.24, w=.080): a = math.asin(clamp(z / RZ, -.9, .9)); e = _em(nm); e.parent = hz; e.matrix_local = Matrix.Rotation(math.atan2(x, 1) * 0 + x / RX * 1.15, 4, "Z") @ Matrix.Translation((0, 0, z)) @ Matrix.Rotation(-a * .8, 4, "X") @ Matrix.Translation((0, -.215 * math.cos(a) - .004, 0)) @ Matrix.Rotation(rot, 4, "Y"); o = plaster(nm + "o", L / .78, w / .78, .235, .010, kind, .006); o.parent = e; return e
P1 = onhead("p1", "tan", 0, .135, 0); PS = [onhead("p2", "pink", -.165, .070, .5, .17, .062), onhead("p3", "blue", .170, .085, -.6, .17, .062), onhead("p4", "yellow", .04, .185, .25, .17, .062)]
# the vice president's chair
CH = _em("chair"); CH.location = (.62, 1.16, 0); A(CH, box("chs", .62, .56, .13, (0, 0, .735), RED, .04), .010); A(CH, box("chb", .78, .14, .96, (0, .265, 1.22), RED, .06), .011); A(CH, box("chp", .60, .02, .72, (0, .342, 1.24), REDL, .008), .006); [A(CH, E_(f"cbt{i}", (.024, .014, .024), (-.18 + .18 * (i % 3), .352, 1.02 + .20 * (i // 3)), GLD, CH, .005, seg=14, rings=8), 0) for i in range(9)]; A(CH, _cyl("chl", .05, .62, (0, 0, .36), GLD), .008); [A(CH, E_(f"chk{s}", (.050,) * 3, (s * .35, .265, 1.72), GLD, CH, .007), 0) for s in (-1, 1)]; A(CH, lath("chf", [(0, 0), (.26, 0), (.24, .04), (.06, .08), (0, .08)], GLD, (0, 0, .002), 0, CH, 36), .008)
BP = plaster("bp", .92, .30, None, .02, "tan", .010); WK = Walk([(1.05, 1.12), (1.42, 1.18), (1.95, 1.34), (2.06, 1.46)], HOP1, ARR, .42)
K1 = [(740, (-.40, -.32, .985), (-.44, .30, .975), 40), (748, (-.41, -.05, .975), (-.44, .30, .965), 40), (756, (-.25, -1.25, 1.12), (-.28, .60, 1.03), 44), (768, (-.02, -2.35, 1.28), (.00, .75, 1.13), 45), (785, (-.02, -2.00, 1.36), (-.07, .85, 1.20), 44), (806, (-.06, -1.86, 1.38), (-.09, .85, 1.22), 44), (838, (-.04, -2.15, 1.36), (-.08, .85, 1.18), 45)]
K2 = [(1236, (-.10, -3.2, 1.60), (.04, 1.1, 1.18), 46), (1262, (.02, -2.80, 1.54), (.14, 1.1, 1.18), 46), (1290, (.36, -2.15, 1.48), (.40, 1.1, 1.20), 46), (1320, (.62, -2.45, 1.46), (.70, 1.15, 1.18), 46), (1343, (1.28, -3.05, 1.42), (1.42, 1.3, 1.14), 47), (1366, (1.50, -2.70, 1.40), (1.62, 1.3, 1.14), 47), (1384, (1.90, -1.70, 1.34), (1.98, 1.6, 1.14), 47), (1400, (2.08, -.60, 1.28), (2.12, 1.9, 1.16), 47)]
def anim(f):
    reset(ST); reset(HRT); [show(o, 0) for o in (*PF, *PF2, *PF3)]; C.ARM_L = .235; w = math.sin(f * .2); one = f < 1000
    hide(CH, one); [hide(q, True) for q in (PA, P1, BP)]; [hide(q, one and f < 700) for q in PS]
    LMP.rotation_euler = (0, 0, .02 * w); j = 0.
    for o, *_ in CF: show(o, 0)
    if one:
        LEAF.rotation_euler = (0, 0, 0); H.pose(Matrix.Identity(4), on=False)
        # ---------------- Earle shows the first plaster
        H0 = V((-.44, .27, .965)); H1 = V((-.03, .70, 1.10)); g = fade(f, 757, 766); P_ = H0.lerp(H1, g) + V((0, -.05, -.05 * math.sin(math.pi * g))); yaw = 12 + 58 * g - 18 * fade(f, 772, 780); hp = .05 * abs(math.sin((f - LOVE) * .36)) * fade(f, LOVE, LOVE + 3)
        # ---------------- the boss on his books
        bh = V((.28, .95, .42 + .10 * abs(math.sin((f - LOVE) * .30)) * fade(f, LOVE, LOVE + 4))); u = fade(f, 769, 775); I_ = V((.24, .64, 1.17)); PB = H1.lerp(I_, u); hold = lerp(.11, -.11, fade(f, 769, 775)); sl = fade(f, 780, SLAP)
        BO.at(bh.x, bh.y, -34 * (1 - fade(f, 769, 777)) - 20 * fade(f, 797, 800) * (1 - fade(f, 816, 822)), bh.z); fcp = V((bh.x, bh.y - .20, bh.z + 1.02)); C0 = PB.lerp(fcp + V((0, -.02, 0)), sl)
        aR = V((.10, .80, .98)).lerp(H1 + V((.11, 0, 0)), fade(f, 760, 767)) if f < 769 else C0 + V((hold, -.004, 0)) if f < SLAP + 3 else (C0 + V((-.11, 0, 0))).lerp(V((bh.x - .30, .88, bh.z + .98 + .07 * math.sin(f * .7))), fade(f, SLAP + 3, LOVE))
        aL = V((.44, .76, .84)).lerp(C0 + V((.11, -.004, 0)), fade(f, 770, 775)) if f < SLAP + 3 else (C0 + V((.11, 0, 0))).lerp(V((bh.x + .30, .88, bh.z + .98 + .07 * math.sin(f * .7 + 2))), fade(f, SLAP + 3, LOVE))
        hit = max([bump(f, t + 1, 3.) for t in FL]); BO.pose(f, pick(f, "bored", (762, "skeptical"), (769, "bs_huh"), (777, "tn_down"), (SLAP - 1, "pained"), (788, "pt_ooh"), (LOVE - 1, "rm_adore"), (FL[0], "dl_joy"), (FL[1], "rm_adore"), (FL[2], "dl_joy"), (822, "cc_shine")), armL=aL, armR=aR, head_nod=.10 * fade(f, 770, 776) * (1 - fade(f, 779, 783)) - .10 * bump(f, SLAP + 2, 5), head_yaw=-.2 * (1 - fade(f, 770, 776)), head_tilt=.10 * math.sin((f - LOVE) * .30) * fade(f, LOVE, LOVE + 5) + .12 * hit, squash=1 - .06 * bump(f, SLAP + 1, 3), nb=SLAP < f)
        if f < SLAP: hide(PA, False); PA.location = P_ if f < 769 else C0; PA.rotation_euler = (-.45 * sl, .05 * math.sin(f * .3) * (1 - sl), 0)
        else: hide(P1, False)
        # Earle's arms; three more plasters come out of his pocket and fly
        fan = fade(f, 786, 794); FH = V((-.27, .38, .90)); ps = V((-.50, .60, .70)); nx = sum(f >= t - 7 for t in FL); th = max([bump(f, t - 6, 4) for t in FL]); fh = FH + V((.12 * th, 0, .10 * th))
        eR = (H0 + V((-.115, .004, 0))).lerp(H1 + V((-.115, .004, 0)), g) + V((0, -.05, -.05 * math.sin(math.pi * g))) if f < 769 else (H1 + V((-.115, .004, 0))).lerp(V((-.44, .36, .62)), fade(f, 769, 775)).lerp(ps + V((.0, -.12, 0)), fade(f, 779, 784)).lerp(fh, fade(f, 785, 793))
        eL = (H0 + V((.115, .004, 0))).lerp(V((-.36, .80, .62)), fade(f, 757, 762)) if f < 776 else V((-.36, .80, .62)).lerp(V((-.34, .84, 1.22 + .05 * w)), fade(f, LOVE - 1, LOVE + 4))
        EA.at(-.50, .60, yaw, hp); EA.pose(f, pick(f, "tn_glad", (757, "smile"), (769, "worried"), (SLAP - 2, "pt_ooh"), (LOVE - 1, "dl_joy"), (822, "tn_glad")), armL=eL, armR=eR, head_yaw=-.10 * (1 - g), head_nod=-.05 * g, nb=SLAP - 4 < f < LOVE)
        for i, (e, t) in enumerate(zip(PS, FL)):
            on = f >= 786; hide(e, not on)
            if not on: continue
            bpy.context.view_layer.update(); M1 = hz.matrix_world @ PSL[i]; q = clamp((f - t + 6) / 6); a = V(ps).lerp(EA.ch.hand_world("R"), fade(f, 785, 793)) if f < 794 else EA.ch.hand_world("R"); a = a + V((.02 * (i - 1), -.03 - .006 * i, .05)) * fan
            if q >= 1: e.matrix_world = M1
            else: M0 = Matrix.Translation(a) @ Matrix.Rotation(math.pi / 2 + .5 * (i - 1), 4, "Y") @ Matrix.Scale(.78, 4); p = a.lerp(M1.translation, q) + V((0, -.10, (.16, .72, .30)[i])) * 4 * q * (1 - q) * .5; Q = M0.to_quaternion().slerp(M1.to_quaternion(), ss(q)); e.matrix_world = Matrix.Translation(p) @ Q.to_matrix().to_4x4() @ Matrix.Scale(.78, 4)
            if 0 <= f - t < 9: k = f - t; c = M1.translation; [(setattr(ST[(3 * i + n_) % 12], "location", c + V(((.09 + .012 * k) * math.cos(1.0 + n_ * 1.1), -.08, (.09 + .012 * k) * math.sin(.4 + n_ * 1.1)))), show(ST[(3 * i + n_) % 12], .030 * math.sin(math.pi * (k + 1) / 10))) for n_ in range(3)]
        for i, o in enumerate(HRT): u = (f - LOVE - i * 3.) / 26; a = (-1) ** i; show(o, 1.5 * math.sin(math.pi * clamp(u)) ** .6 if 0 < u < 1 else 0); o.location = (bh.x + a * (.30 + .05 * (i % 3) + .10 * u), .86, 1.44 + .75 * u + .02 * i); o.rotation_euler = (0, .25 * math.sin(f * .15 + i), 0)
        burst(ST, f, SLAP, fcp, .16, .27, .040, 9) if f < 797 else None
        glide(f, K1, 0, 8, V((-.44, .3, .97)).lerp(V((.1, .8, 1.2)), fade(f, 748, 762))); PW2.set(0); PW.set((f - 827) / 20. if f >= 827 else 0); CW.set(0); return
    # ================= the vice president
    PW.set(0); hide(P1, False); [setattr(e, "matrix_local", M) for e, M in zip(PS, PSL)]; cl = abs(math.sin(f * .55)); cp = fade(f, 1280, 1284) * (1 - fade(f, 1330, 1342)); scared = f >= O1
    jo = max(bump(f, q + 3, 4) for q in (O1, O2, O3)); bz = .09 * abs(math.sin((f - 1282) * .33)) * cp + .10 * jo; bx = -.42; BO.at(bx, .50, 42, bz); r_ = lambda x, y, z: V((bx + x, .50 + y, z + bz)); mid = r_(.12, -.22, .74); s_ = V((.05, .05, 0)) * (.4 + 1.6 * cl) * cp
    BO.pose(f, pick(f, "smile", (1266, "ck_awe"), (1281, "dl_joy"), (O1, "shock"), (O3 + 8, "pt_fear")), armL=(mid + s_).lerp(r_(.22, -.10, 1.0), fade(f, O1, O1 + 4)), armR=(mid - s_).lerp(r_(-.10, -.26, 1.0), fade(f, O1, O1 + 4)), head_yaw=.35 * fade(f, O1, O1 + 5), nb=f > O1)
    sp = clamp((f - SPIN0) / (SPIN1 - SPIN0)); spu = sp * sp * (3 - 2 * sp) * .5 + .5 * (1 - (1 - sp) ** 3); ang = 180 + 540 * spu + 7 * damp(f - SPIN1, 7, .7) + 6 * math.sin((f - 1247) * .30) * (1 - fade(f, SPIN0 - 6, SPIN0)); CH.rotation_euler = (0, 0, D2(ang)); up_ = fade(f, FEET - 5, FEET) * (1 - fade(f, HOP0 - 4, HOP0)); hop = clamp((f - HOP0) / (HOP1 - HOP0))
    if f < HOP1:
        ez = lerp(.26, 0, hop) + .22 * 4 * hop * (1 - hop); tk = V((.085, -.24, .34)); fd = V((.075, -.47, .605 + .012 * math.sin(f * .3))); gnd = V((.085, 0, 0)); lf = [tuple(V((s * tk.x, tk.y, tk.z)).lerp(V((s * fd.x, fd.y, fd.z)), up_).lerp(V((s * .085, -.10, .42)), min(1, hop * 5)).lerp(V((s * .085, 0, 0)), fade(hop, .62, 1))) for s in (1, -1)]
        px, py = lerp(.62, 1.05, hop), lerp(1.16, 1.12, hop); yaw = ang + 80 * ss(hop); bh_ = fade(f, FEET, FEET + 8) * (1 - fade(f, O1 - 1, O1 + 3)); lapL, lapR = V((.15, -.16, .60)), V((-.15, -.16, .60)); beh = V((.20, .02, 1.12)); aL = tuple(lapL.lerp(V((.24, -.06, 1.02)), bh_).lerp(V((.26, -.16, 1.05)), jo)); aR = tuple(lapR.lerp(V((-.24, -.06, 1.02)), bh_).lerp(V((-.26, -.16, 1.05)), jo))
        EA.at(px, py, yaw, ez + .05 * jo * (f < HOP0)); EA.pose(f, pick(f, "smile", (1281, "tn_glad"), (1300, "ip_sly"), (1318, "smug"), (O1, "shock"), (1350, "bs_huh"), (O2, "pt_scream"), (1361, "worried"), (O3 - 1, "pt_scream")), armL=aL, armR=aR, legs=lf, head_yaw=.62 * fade(f, O1, O1 + 4) * (1 - hop), head_tilt=.07 * math.sin(f * .13) * up_, nb=f > O1)
    else:
        n_ = fade(f, GRAB - 1, GRAB + 3); kw = dict(expr=pick(f, "pt_scream", (GRAB, "angry")), nb=True); WK.go(EA, f, yaw_end=150, yaw0=80, armL=(.2, -.2, .7), armR=(-.2, -.2, .7), **kw); a = EA.yaw; fw = V((math.sin(a), -math.cos(a), 0)); rt = V((math.cos(a), math.sin(a), 0)); c = V((EA.x, EA.y, .86)) + fw * .34; bw = V((1.40, 1.72, .60)); hl, hr = c + rt * .22 - fw * .02, c - rt * .22 - fw * .02
        ph = lerp(0, 1, fade(f, HOP1 + 1, GRAB - 1)); WK.go(EA, f, yaw_end=150, yaw0=80, armL=(V((EA.x, EA.y, .75)) + fw * .3 + rt * .15).lerp(bw + V((-.02, -.08, .06)) if f < GRAB else hl, ph), armR=(V((EA.x, EA.y, .75)) + fw * .3 - rt * .15).lerp(V((EA.x, EA.y, .8)) + fw * .32 if f < GRAB else hr, ph), **kw)
    gr = fade(f, GRAB, GRAB + 4) if f >= GRAB else 0; hide(BP, False); M0 = Matrix.Translation((1.40, 1.725, .475)) @ Matrix.Rotation(-.10, 4, "X") @ Matrix.Rotation(math.pi / 2, 4, "Y")
    if gr > 0: M1 = Matrix.Translation(c) @ Matrix.Rotation(a + math.pi, 4, "Z"); BP.matrix_world = Matrix.Translation(M0.translation.lerp(M1.translation, gr)) @ M0.to_quaternion().slerp(M1.to_quaternion(), gr).to_matrix().to_4x4()
    else: BP.matrix_world = M0
    # confetti, only behind everybody
    for o, a_, b_, c_ in CF:
        t = (f - 1279 - 18 * a_); L_ = 44 + 16 * b_
        if 0 < t < L_: o.location = (-.75 + 2.3 * c_ + .05 * math.sin(t * .2 + 9 * a_), 1.62 + .10 * b_, 2.62 - .034 * t); o.rotation_euler = (t * .2 + a_ * 6, t * .13, t * .17 + b_ * 6); show(o, min(1, t / 4, (L_ - t) / 6))
    burst(ST, f, SPIN1, (.62, .9, 1.30), .46, .66, .07, 16)
    # ---------------- ouch behind the door
    jt = sum(damp(f - q, 4, 1.7) for q in (O1, O2, O3)); op = eo((f - OPEN) / 9, 2.); LEAF.rotation_euler = (0, 0, -.045 * abs(jt) - D2(96) * op)
    ups = [ss((f - q) / 3) * (1 - (ss((f - q - 11) / 5) if q != O3 else 0)) if q != O3 else ss((f - q) / 3) for q in (O1, O2, O3)]; hu = max(ups[0] * (f < O2 - 1), ups[1] * (f < O3 - 1), ups[2]) if f < O3 else ups[2]; k3 = 1 if f >= O3 else 0; H.pose(frame_m((DXM - .02 + .03 * math.sin(f * 1.3) * hu, 2.42, lerp(.62, 1.10, hu)), (.12 * math.sin(f * .9), 0, 1), (0, -1, 0)), red=(.95 if f >= O2 else .1, .95 if f >= O1 else 0, .95 if k3 else 0, .95 if k3 else 0, .95 if k3 else 0), fat=(1.3 if f >= O2 else 1, 1.4, 1.25 if k3 else 1, 1.25 if k3 else 1, 1.2 if k3 else 1), face=("open",) * 5, wide=(1.15,) * 5, f=f)
    for q in (O1, O2, O3): burst(ST, f, q, (DXM - .37 + .37, YB - .25, WZ), .34, .52, .06, 11) if q <= f < q + 14 else None
    on = max(fade(f, q, q + 2) * (1 - fade(f, q + 9, q + 16)) for q in (O1, O2)) if f < O3 else fade(f, O3, O3 + 3)
    if f > O1 - 2: steam(PF, f, (DX0 + .02, YB - .14, 1.86), (-.35, -.2, 1), .020, .085, 15, on, 0, .6); steam(PF2, f, (DX1 - .02, YB - .14, 1.86), (.35, -.2, 1), .020, .085, 15, on, 4, .6); steam(PF3, f, (DXM, YB - .16, .06), (0, -1, .25), .026, .075, 14, on * (1 - fade(f, 1376, 1382)), 2, 5.)
    glide(f, K2, 0, 8, V((.6, 1., 1.2)).lerp(V((2.1, 1.7, 1.2)), fade(f, 1330, 1372))); PW2.set((f - 1236.5) / 20. if f < 1257 else 0); CW.set((f - 1388) / 18.)
bpy.context.view_layer.update(); PSL = [e.matrix_local.copy() for e in PS]
KICKS += [(SLAP, .5), (LOVE, .4), (SPIN1, .4), (O1, .6), (O2, .6), (O3, .9)] + [(q, .2) for q in FL]
if __name__ == "__main__": run2(anim)
