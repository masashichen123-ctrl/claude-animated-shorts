# The big department store before Christmas. 763-864 "So right before Christmas, they showed it off in a big Philadelphia store."   865-984 "One ramp. One little push. And they sold out in ninety minutes!"
import os; os.environ["BLIGHT"] = "xmas"
from kit import *; from kit import _em, _hull, _cyl, _ink_hull_mat
CRM = tn("xs_crm", "#ffeccb", (.78, .70, .86)); RED = mt("xs_red", "#d8303c"); GRN = mt("xs_grn", "#1f8f52"); GOL = mt("xs_gol", "#ffc83a", gloss=.5); YB = 5.0
WA = ttex("xs_wa", P.planks("sl_xs_wa", "#c2405a", "#96304a", 6, knots=False, nails=False, grain=.10, size=512)); FL = ttex("xs_fl", P.tiles("sl_xs_fl", "#ffe6b4", "#c8704a", n=6))
wb("floor", 14, 11, .1, (1, .6, -.05), FL, 2.2); wb("lw", .16, 11, 6, (-4.6, .6, 3), WA, 1.6); wb("rw", .16, 11, 6, (6.4, .6, 3), WA, 1.6); wb("ceil", 12, 11, .1, (1, .6, 6.0), CRM)
# tall windows onto the snowy night
def night(d, S_):
    grad(d, S_, "#14205e", "#3348a8", "#8a7fd8"); w, h = S_; r = random.Random(3); [d.ellipse((x - 3, y - 3, x + 3, y + 3), fill="#fff0b0") for x, y in ((r.random() * w, r.random() * h * .45) for _ in range(34))]; d.ellipse((w * .70, h * .10, w * .70 + 110, h * .10 + 110), fill="#fff2c0")
    for i in range(9): x = w * i / 9; t = h * (.52 + .12 * ((i * 5) % 4) / 4); d.rectangle((x, t, x + w / 9 - 8, h), fill=("#2a2a78", "#38348a", "#242468")[i % 3]); d.rectangle((x - 5, t - 16, x + w / 9 - 3, t + 6), fill="#eef2ff"); [d.rectangle((x + 22 + 48 * a, t + 40 + 62 * b, x + 46 + 48 * a, t + 72 + 62 * b), fill="#ffd45a") for a in range(2) for b in range(5) if (a * 3 + b * 5 + i) % 3]
picture("ngt", tex("sl_xs_ngt", (1500, 900), night), 12.5, 7.4, (.9, YB + 2.2, 2.9), c="noline", d=.05)
WXS = (-2.35, -.35, 1.65, 3.65); W2, Z1, Z2 = .62, 1.15, 3.75; xs = [-4.6] + [q for x in WXS for q in (x - W2, x + W2)] + [6.4]
for i in range(0, len(xs), 2): wb(f"bw{i}", xs[i + 1] - xs[i], .16, 6, ((xs[i] + xs[i + 1]) / 2, YB + .08, 3), WA, 1.6)
for i, x in enumerate(WXS):
    wb(f"bl{i}", 2 * W2 + .02, .16, Z1 + .02, (x, YB + .08, Z1 / 2), WA, 1.6); wb(f"bh{i}", 2 * W2 + .02, .16, 6 - Z2, (x, YB + .08, (6 + Z2) / 2), WA, 1.6)
    lattice(f"wn{i}", ((x - W2 - .10, x - W2 + .05), (x - .03, x + .03), (x + W2 - .05, x + W2 + .10)), ((Z1 - .10, Z1 + .05), (Z1 + .85, Z1 + .91), (Z1 + 1.72, Z1 + 1.78), (Z2 - .05, Z2 + .10)), YB - .10, YB + .05, CRM); wb(f"ws{i}", 2 * W2 + .4, .26, .08, (x, YB - .10, Z1 - .14), CRM)
    wr = torus(f"wr{i}", .20, .062, (x, YB - .20, 3.02), X90, GRN, c="noline", seg=30); _hull(wr, .012, taper=0); q = T.ell(f"wb{i}", (.075, .04, .06), (x, YB - .27, 2.84), RED, c="noline", seg=16, rings=10); _hull(q, .010, taper=0)
for i, x in enumerate((-1.35, .65, 2.65, 4.85)):
    lth(f"col{i}", [(0, 0), (.22, 0), (.22, .16), (.15, .22), (.14, 4.4), (.22, 4.6), (0, 4.6)], mt("xs_col", "#fff2da", shade=(.76, .70, .88)), (x, YB - .32, 0), .012, seg=28); pts = [V((x + .185 * math.cos(t * 1.25), YB - .32 + .185 * math.sin(t * 1.25), .35 + t * .19)) for t in np.linspace(0, 21, 90)]; tubeobj(f"colg{i}", pts, .036, GRN, .008, m=8)
SN = [T.ell(f"sn{i}", (.036, .02, .036), (0, 0, 0), T.flat("xs_sn", "#ffffff", 1.0), c="noline", seg=12, rings=8) for i in range(34)]; SR = random.Random(9); SPOS = [(SR.uniform(-3.4, 4.8), SR.uniform(5.4, 6.9), SR.random(), SR.uniform(.011, .017)) for _ in SN]
# garland with bulbs across the hall
GX = [(-4.4, -.35), (-.35, 3.0), (3.0, 6.2)]
for g, (a, b) in enumerate(GX):
    sg = lambda u: V((lerp(a, b, u), 3.4, 3.72 - .62 * 4 * u * (1 - u))); tubeobj(f"ga{g}", [sg(i / 26) for i in range(27)], .055, GRN, .011, m=8)
    for i in range(9): u = (i + .5) / 9; q = T.ell(f"gb{g}{i}", (.062,) * 3, sg(u) + V((0, -.05, -.085)), mt("xs_b" + str(i % 3), ("#ffd23f", "#e2332f", "#5fc8f0")[i % 3], gloss=.6), c="noline", seg=18, rings=12); _hull(q, .009, taper=0)
# the tree
TX, TY = -2.05, 3.0; tr = _em("tree"); tr.location = (TX, TY, 0); lth("trp", [(0, 0), (.24, 0), (.30, .34), (0, .34)], RED, (0, 0, 0), .012, tr); hrod("trt", V((0, 0, .3)), V((0, 0, .7)), .07, mt("xs_trk", "#8a4f34"), .010, tr); TG = mt("xs_tg", "#1f9a56", shade=(.50, .60, .74)); TR3 = ((1.0, .55, 1.25), (.80, 1.15, 1.78), (.60, 1.70, 2.28), (.38, 2.20, 2.78))
for i, (r, z0, z1) in enumerate(TR3):
    o = lathe(f"trc{i}", [(0, z0 + .06), (r * .6, z0 + .04), (r, z0), (r * .96, z0 + .05), (r * .40, z0 + (z1 - z0) * .62), (.03, z1)], TG, "noline", 44, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .06 * math.cos(a * 11) * ss(math.hypot(v.co.x, v.co.y) / r); v.co.x *= k; v.co.y *= k
    A(tr, o, .014)
    for j in range(7 - i): a = j * math.tau / (7 - i) + i * .6; q = T.ell(f"trb{i}{j}", (.068,) * 3, (r * .93 * math.cos(a), r * .93 * math.sin(a), z0 + .02), mt("xs_b" + str((i + j) % 3), ("#ffd23f", "#e2332f", "#5fc8f0")[(i + j) % 3], gloss=.6), c="noline", seg=18, rings=12); A(tr, q, .010)
ts = star("trs", .20, "#ffe04a") if False else prism("trs", [((.24 if i % 2 == 0 else .11) * math.sin(i * math.pi / 5), (.24 if i % 2 == 0 else .11) * math.cos(i * math.pi / 5)) for i in range(10)], 0, .07, mt("xs_star", "#ffe04a", gloss=.4), tr, .012); ts.location = (0, -.02, 2.92)
for i, (x, y, k, c, a) in enumerate(((-2.75, 2.0, 1.7, ("#2f7fe0", "#ffd23f", "#fff"), 12), (-2.25, 1.80, 1.3, ("#8e5bd0", "#fff0c8", "#fff"), -15), (-1.72, 2.1, 1.5, ("#e2332f", "#ffd23f", "#fff"), 8), (-2.42, 1.92, .0, ("#22a35a", "#e2332f", "#fff"), 0))): toy(f"gi{i}", "gift", (x, y, 0), k, a, (c[0], c[1], "#ffffff")) if k else None
# side counters with goods
def side(n, x, y, w, kinds, seed):
    hb(n + "a", w, .60, .72, (x, y, .36), mt("xs_ct", "#7a4fc0"), .015, .012); hb(n + "b", w + .10, .70, .06, (x, y, .75), GOL, .012, .010); R0 = random.Random(seed); [toy(f"{n}{i}", kd, (x - w / 2 + (i + .5) * w / len(kinds), y, .78), 1.1, R0.uniform(-15, 15), (("#e2332f", "#ffc23a", "#2f9fd8"), ("#c8783c", "#ffc23a", "#2f9fd8"), ("#3fb060", "#ff8a2a", "#e2466a"))[(i + seed) % 3]) for i, kd in enumerate(kinds)]
side("s1", .55, 3.55, 1.9, ("rocket", "gift", "drum", "teddy", "ball"), 1); side("s2", 4.75, 3.1, 1.5, ("robot", "rings", "gift", "duck"), 2)
[pendant(f"pl{i}", (x, 2.3, 3.35), 2.6, "#ffc23a", 1.3) for i, x in enumerate((-.9, 1.25, 3.4))]
# ---------------- show counter with the ramp
CZ = .34; hb("cn", 2.42, .54, CZ, (0, .30, CZ / 2), RED, .015, .011); hb("cnt", 2.54, .62, .05, (0, .305, CZ + .012), GOL, .012, .010); [prism(f"cnd{i}", [(-.10, 0), (0, .10), (.10, 0), (0, -.10)], 0, .02, GOL, None, .006) for i in range(5)]; [setattr(bpy.data.objects[f"cnd{i}"], "location", (-.92 + .46 * i, .022, .17)) for i in range(5)]
AN = math.radians(10.); RY = .34; RL = 2.02; RM = Matrix.Translation((-.99, RY, CZ + .037 + .055 + RL * math.sin(AN))) @ Matrix.Rotation(AN, 4, "Y"); rp = _em("ramp"); rp.matrix_world = RM; hb("rpb", RL, .50, .045, (RL / 2, 0, -.0225), mt("xs_rp", "#2f9fd8"), .010, .010, rp); [hb(f"rpe{s}", RL, .035, .075, (RL / 2, s * .262, -.012), mt("xs_rpe", "#fff2da"), .008, .008, rp) for s in (-1, 1)]; hb("prop", .20, .42, RL * math.sin(AN) * .93, (-.86, RY, CZ + .03 + RL * math.sin(AN) * .465), mt("xs_rpe", "#fff2da"), .010, .009)
# ---------------- the shelf that sells out
SX, SY = 3.0, 1.55; hb("shb", 1.50, .06, 1.92, (SX, SY + .24, .98), mt("xs_shb", "#2f8fd0"), .012, .010); [hb(f"shs{s}", .08, .50, 1.98, (SX + s * .75, SY + .02, .99), GOL, .012, .011) for s in (-1, 1)]; SZ = (.22, .74, 1.26); [hb(f"shh{i}", 1.44, .44, .05, (SX, SY + .02, z), GOL, .010, .010) for i, z in enumerate(SZ)]; hb("sht", 1.66, .56, .09, (SX, SY + .02, 2.0), RED, .015, .011); tubeobj("shg", [V((SX - .82 + 1.64 * i / 20, SY - .30, 2.05 - .13 * abs(math.sin(math.pi * i / 10)))) for i in range(21)], .036, GRN, .009, m=8)
hb("stp", .56, .40, .18, (-1.04, .84, .09), mt("xs_stp", "#7a4fc0"), .012, .010); hb("stp2", .60, .42, .03, (-1.04, .845, .175), GOL, .008, .008)
finish_uv()
# ---------------- cast
R_, B_ = richard(), betty(); CR = [shopper(i) for i in range(7)]; KD = kid(); SP = Spring(R=.155, ra=.0130, rr=.021, ol=.0066, N=10); ST = stars(10)
D_ = .385; G = [V((.24 + D_ * i, 0, 0)) for i in range(5)]; T0, PER = 899, 8.6
#        target x, y, side, t0, t1
SEATS = [(-.42, 1.14, -1, 772, 814), (.40, 1.14, 1, 770, 816), (-.86, 1.72, -1, 790, 832), (.02, 1.72, 1, 786, 838), (.86, 1.14, 1, 794, 840), (.60, 1.72, 1, 806, 852), (-.40, 1.78, -1, 816, 856)]
STOCK = [Spring(f"k{i}", N=8, R=.155, ra=.0125, rr=.020, ol=.0068, seg=30) for i in range(9)]; ARC = ("#e2466a", "#2f7fe0", "#ffb52e", "#8e5bd0", "#22a08f", "#ff7a4a"); ARMS = [arm_(f"ar{i}", c) for i, c in enumerate(ARC)]; NOTE = [_em(f"nt{i}") for i in range(8)]
for i, e in enumerate(NOTE): hb(f"nta{i}", .17, .012, .085, (0, 0, .05), mt("xs_note", "#5fc07a"), .003, .005, e); hb(f"ntb{i}", .055, .016, .050, (0, 0, .05), mt("xs_note2", "#d6f2c8"), .002, .003, e)
DUST = [T.ell(f"du{i}", (.016 + .010 * (i % 3), .012, .014 + .008 * (i % 3)), (0, 0, 0), mt("xs_du", "#d8ccd8"), c="noline", seg=12, rings=8) for i in range(16)]; [_hull(o, .005, taper=0) for o in DUST]
SLOT = [(SX + (j - 1) * .46, SY - .02, SZ[i] + .030) for i in range(3) for j in range(3)]
#        arm: side, row; grabs = (slot, frame)
GRAB = {0: (0, 956), 3: (1, 954), 6: (2, 957), 2: (3, 955), 5: (4, 952), 8: (5, 956), 1: (0, 966), 4: (4, 963), 7: (5, 967)}
PATH = [(763, (-1.15, -3.65, 2.55), (-1.10, 2.4, 1.95), 50), (790, (-.80, -3.75, 2.15), (-.70, 1.8, 1.48), 49), (826, (-.40, -3.50, 1.78), (-.32, 1.2, 1.02), 48), (862, (-.58, -2.95, 1.58), (-.54, .9, .94), 47), (893, (-.60, -2.72, 1.50), (-.54, .9, .92), 47), (915, (-.40, -2.90, 1.50), (-.36, .9, .92), 47), (936, (.42, -2.98, 1.46), (.40, 1.0, .92), 47), (951, (2.72, -2.55, 1.28), (2.86, 1.4, 1.04), 47), (962, (3.02, -2.40, 1.22), (3.01, 1.5, 1.02), 47), (985, (3.08, -1.95, 1.16), (3.0, 1.5, 1.00), 47)]
def anim(f):
    w = math.sin(f * .33); [show(o, 0) for o in ST]
    for o, (x, y, p, v) in zip(SN, SPOS): u = (p + f * v * .55) % 1; o.location = (x + .10 * math.sin(f * .06 + p * 9), y, 4.3 - 4.4 * u)
    SP.X = RM; j, u = SP.walk(f, G, T0, PER) if f >= 880 else (0, 0); c = SP.at(5)
    # ---- Richard: shows, sets the spring on top of the ramp (865), pushes (900)
    x = -1.02; hp = .09 * abs(math.sin((f - 930) * .30)) * (930 < f < 951); R_.at(x, .73, 24, hp + .19); top = RM @ V((.24, 0, 0)); hs = SP.h * .5; put = ss((f - 858) / 9); cr = V((-1.10, .41, .80 + .03 * math.sin(f * .3))); pc = cr.lerp(top + V((0, 0, .0)), put) + V((0, 0, .02 * math.sin(math.pi * put)))
    if f < 880: SP.X = None; SP.X = Matrix.Translation(pc) @ Matrix.Rotation(AN * put, 4, "Y"); SP.stack((0, 0, 0), 1 + .10 * math.sin(f * .3) * (1 - put), yaw=0); c = SP.at(5)
    up = SP.X.to_3x3() @ V((0, 0, 1)); m0 = V(SP.X.translation) + up * (SP.h * .45); s_ = SP.R + SP.rr + .012; hL, hR = m0 + V((.55, .82, 0)).normalized() * s_ if False else m0 + V((.62, .78, 0)) * s_, m0 + V((-1.0, .10, 0)) * s_
    rl = ss((f - 871) / 6); rR, rL = wpt(R_, (-.20, -.12, .60)), wpt(R_, (.20, -.12, .60)); pr = wpt(R_, (.36, -.18, .84 + .05 * math.sin(f * .28))); ps = ss((f - 889) / 6) * (1 - ss((f - 905) / 5)); tp = top + up * (SP.h + .03) + V((lerp(-.13, .06, eo(clamp((f - 897) / 5), 2)), .09, 0)); ch = ss((f - 916) / 6); hi = [wpt(R_, (.30, -.10, 1.33 + .05 * math.sin(f * .9))), wpt(R_, (-.30, -.10, 1.33 + .05 * math.sin(f * .9 + 1)))]
    aL = hL.lerp(rL, rl).lerp(tp, ps).lerp(hi[0], ch); aR = hR.lerp(rR, rl).lerp(hi[1], ch); a, b = look_at(R_, c); cw = ss((f - 780) / 6) * (1 - ss((f - 848) / 6))
    R_.pose(f, "smile" if f < 784 else "grin" if f < 820 else "happy" if f < 850 else "pt_ooh" if f < 872 else "smug" if f < 890 else "grin" if f < 908 else "dl_joy", armL=aL, armR=aR, head_yaw=lerp(clamp(a, -.6, .6) * .8, .10 + .28 * math.sin(f * .09), cw), head_nod=clamp(b, -.2, .3) * (1 - cw) + .04 * w, head_tilt=.06 * math.sin(f * .19), lean=.05 + .10 * put * (1 - rl) + .12 * ps, nb=f > 890); reach(f, R_, "L", tp) if 896 < f < 903 else None; (reach(f, R_, "L", hL), reach(f, R_, "R", hR)) if f < 868 else None
    # ---- Betty at the low end
    hp = .08 * abs(math.sin((f - 928) * .30)) * (f > 928); B_.at(1.34, .92, -30, hp); a, b = look_at(B_, c); wv = ss((f - 776) / 6) * (1 - ss((f - 846) / 8)); cl = abs(math.sin(f * .9)) * .06 * ss((f - 908) / 5); ga = ss((f - 862) / 5) * (1 - ss((f - 884) / 6))
    B_.pose(f, "happy" if f < 800 else "smile" if f < 862 else "grin" if f < 896 else "gr_awe" if f < 926 else "dl_joy", armL=wpt(B_, (.18, -.12, .58)).lerp(wpt(B_, (.30, -.12, 1.16 + .06 * math.sin(f * .5))), wv).lerp(wpt(B_, (.05 + cl, -.30, .84)), ss((f - 906) / 6)), armR=wpt(B_, (-.18, -.12, .58)).lerp(wpt(B_, (-.32, -.20, .72)), ga).lerp(wpt(B_, (-.05 - cl, -.30, .84)), ss((f - 906) / 6)), head_yaw=clamp(a, -.7, .7) * ss((f - 846) / 8), head_nod=clamp(b, -.2, .3) * ss((f - 846) / 8), head_tilt=.07 * math.sin(f * .21), nb=f > 895)
    # ---- the crowd
    F0 = ("smile", "neutral", "happy", "skeptical", "smile", "neutral", "grin"); F1 = ("pt_huh", "skeptical", "smile", "skeptical", "confused", "pt_huh", "smile"); F2 = ("gr_awe", "pt_ooh", "tn_awe", "shock", "gr_awe", "tn_awe", "pt_ooh"); F3 = ("dl_joy", "grin", "laugh", "dl_joy", "laugh", "grin", "dl_joy")
    for i, (a_, (tx, ty, sd, t0, t1)) in enumerate(zip(CR, SEATS)):
        x, y, yw, d, m = go(a_, f, t0, t1, sd * 2.75 + (tx - .0) * .15, tx, ty, -8 * tx * 4); jp = .10 * abs(math.sin((f - 928 - i * 2) * .29 + i)) * ss((f - 926 - i) / 4); a_.at(x, y, yw, jp); a, b = look_at(a_, c); st = ss((f - t1) / 8); up_ = ss((f - 924 - i * 1.5) / 5); aw = ss((f - 903 - i) / 5)
        rr, ll = wpt(a_, (-.18, -.10, .57)), wpt(a_, (.18, -.10, .57)); rr = rr.lerp(wpt(a_, (-.17, -.24, .80 + .02 * w)), aw).lerp(wpt(a_, (-.30, -.14, 1.30 + .06 * math.sin(f * .7 + i))), up_); ll = ll.lerp(wpt(a_, (.17, -.24, .80 - .02 * w)), aw).lerp(wpt(a_, (.28, -.20, 1.08 + .05 * math.sin(f * .8 + i * 2))), up_)
        ex = F0[i] if f < t1 + 4 else F1[i] if f < 899 + i else F2[i] if f < 922 + i else F3[i]; kw = dict(expr=ex, head_yaw=clamp(a, -.8, .8) * st, head_nod=clamp(b, -.1, .32) * st, head_tilt=.07 * math.sin(f * .15 + i * 2) * st, armL=ll, armR=rr, lean=.05 + .06 * aw * (1 - up_), nb=f > 895)
        a_.pose(f, **kw) if jp > 0 else walk(a_, f, x, y, yw, d, m, st=.30, **kw)
        NOTE[i].location = a_.ch.hand_world("R") + V((0, -.03, .0)); NOTE[i].rotation_euler = (0, .25 * math.sin(f * .7 + i), .1); show(NOTE[i], ss((f - 922 - i * 1.5) / 4))
    x, y, yw, d, m = go(KD, f, 800, 846, 2.9, 1.02 if False else 1.72, 1.40, -40); a, b = look_at(KD, c); KD.at(x, y, yw); cg = ss((f - 908) / 6); walk(KD, f, x, y, yw, d / .86, m, st=.26, expr="happy" if f < 899 else "gr_awe" if f < 920 else "dl_joy", head_yaw=clamp(a, -.8, .8) * ss((f - 846) / 8), head_nod=clamp(b, -.2, .3) * ss((f - 846) / 8), armL=wpt(KD, (.18, -.1, .56)).lerp(wpt(KD, (.28, -.1, 1.28 + .05 * w)), cg), armR=wpt(KD, (-.18, -.1, .56)).lerp(wpt(KD, (-.28, -.1, 1.28 - .05 * w)), cg)); show(NOTE[7], 0)
    if f >= 899: burst(ST, f, 934, RM @ V((G[4].x, -.10, .06)), .20, .46, .06, 13) if 934 <= f < 947 else None
    # ---- sold out: arms from both sides empty the shelf
    vis = f >= 945; gx = gpos(f, PATH)[3]
    for i, a_ in enumerate(ARMS):
        sd = -1 if i < 3 else 1; row = i % 3; home = V((gx + sd * 1.28, SY - .50, SZ[row] + .10)); base = V((gx + sd * 1.62, SY - .72, SZ[row] + .02)); q = home; gs = sorted((t, s) for s, (k, t) in GRAB.items() if k == i)
        for t, s in gs:
            sl = V(SLOT[s]) + V((sd * .06, -.02, .15)); v = ss((f - t + 5) / 5) * (1 - ss((f - t - 1) / 7)); vx, vy = ss(clamp(v * 1.8)), ss(clamp((v - .45) / .55)); q = V((lerp(q.x, sl.x, vx), lerp(q.y, sl.y, vy), lerp(q.z, sl.z, vx) + .04 * math.sin(math.pi * v)))
        if i == 4 and f > 970: v = ss((f - 970) / 4) * (1 - ss((f - 981) / 5)); q = home.lerp(V((SX + .10 + .16 * math.sin((f - 969) * .55), SY - .08, SZ[1] + .055 + .035 * abs(math.sin((f - 969) * .8)))), v)
        [setattr(o, "hide_render", not vis) for o in a_]; pose_arm(a_, base, q)
        for t, s in gs:
            if f >= t: g = V(SLOT[s]) - (V(SLOT[s]) + V((sd * .06, -.02, .15))) + q; n = f - t; STOCK[s].stack(g, 1 + .30 * math.sin(n * 1.1) * math.exp(-n / 5), top=V((sd * -.05 * ss(n / 3), 0, 0)), yaw=-90) if n < 9 else STOCK[s].hide()
            else: STOCK[s].stack(SLOT[s], 1 + .05 * math.sin(f * .5 + s), yaw=-90)
    for i, o in enumerate(DUST): t = 968 + (i * 7) % 8; n = f - t; o.location = (SX - .60 + (i * .377 % 1) * 1.2 + .03 * math.sin(f * .2 + i), SY - .28, max(SZ[(i % 3)] + .035, 1.92 - .3 * (i % 4) * .5 - .055 * n - (i % 3) * .1)); o.rotation_euler = (0, f * .15 + i, 0); show(o, ss(n / 3) if n > 0 else 0)
    glide(f, PATH, .3 * math.sin(f * .03), 8, (lerp(-.3, 3.0, ss((f - 938) / 14)), 1.0, .9))
KICKS += [(868, .3), (900, .3), (936, .4)]
if __name__ == "__main__": run2(anim, soft=set(SP.o))
