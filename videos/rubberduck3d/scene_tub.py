# 1174-1255: "So next time you lose something in the tub, relax." A kid digs through the foam for the toy that sits on its own head, shrugs; the drain gurgles and the camera dives into the foam.
import os, sys; os.environ["BLIGHT"] = "bath"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx
t_ = lambda n, c, s=(.58, .56, .84), **k: T.toon("tb_" + n, c, shadow=s, ao=False, **k); YW = 1.75
def tile(a, b, line):
    def go(d, S_):
        w, h = S_; n = 6; d.rectangle((0, 0, w, h), fill=line)
        for i in range(n):
            for j in range(n): x, y = w * i / n, h * j / n; c = b if (i * 5 + j * 3) % 7 == 0 else a; d.rounded_rectangle((x + 7, y + 7, x + w / n - 7, y + h / n - 7), 16, fill=c); d.line((x + 24, y + 22, x + 62, y + 22), fill="#ffffff", width=8)
    return go
TW = T.toon("tb_wall", "#ffffff", tex=tex("tb_wall", (1024, 1024), tile("#54c8cc", "#7adcd8", "#e6fbf6")), shadow=(.58, .58, .86), ao=False); TW2 = T.toon("tb_wall2", "#ffffff", tex=tex("tb_paper", (512, 512), lambda d, S_: (d.rectangle((0, 0, *S_), fill="#ffc9a8"), [d.rectangle((S_[0] * i / 6, 0, S_[0] * (i + .5) / 6, S_[1]), fill="#ffd8bc") for i in range(6)])), shadow=(.68, .58, .84), ao=False)
def check(d, S_):
    w, h = S_; n = 6
    for i in range(n):
        for j in range(n): d.rectangle((w * i / n, h * j / n, w * (i + 1) / n, h * (j + 1) / n), fill="#fff4e4" if (i + j) % 2 else "#ff9a76", outline="#b8604e", width=5)
FLR = T.toon("tb_floor", "#ffffff", tex=tex("tb_floor", (1024, 1024), check), shadow=(.62, .54, .82)); f_ = T.box("floor", (5.6, 8, .1), (0, -1.9, -.05), FLR); T.uv_box(f_, 1.8)
def wall(n, sx, sy, x, y): a = box(n + "a", sx, sy, 1.55, (x, y, .775), TW); T.uv_box(a, 1.5); b = box(n + "b", sx, sy, 2.4, (x, y, 2.75), TW2); T.uv_box(b, 1.2)
wall("w0", 5.6, .1, 0, YW + .05); wall("w1", .1, 8, -2.6, -2.2); wall("w2", .1, 8, 2.6, -2.2); CR = t_("cream", "#fff2dc", (.72, .66, .90)); ib("rail", 5.4, .10, .10, (0, YW - .01, 1.56), t_("rose", "#ff6f8e"), .014); ib("skirt", 5.4, .08, .16, (0, YW, .08), t_("rose", "#ff6f8e"), .014); ib("ceil", 5.6, 8, .1, (0, -1.9, 3.98), CR, 0)
# window with the sky, shelf with bottles, towel, mirror, plant, mat
picture("winp", tex("tb_win", (700, 900), lambda d, S_: (grad(d, S_, ((0, "#bfeeff"), (1, "#3f9cf0"))), puffy(d, S_, ((.35, .40, 2.6), (.72, .62, 2.2)), ("#b8dcf8", "#ffffff")))), .74, .98, (-1.02, YW - .03, 2.36)); WD = t_("wood", "#e8a860")
for s in (-1, 1): ib(f"wv{s}", .09, .12, 1.16, (-1.02 + s * .41, YW - .03, 2.36), WD, .012); ib(f"wh{s}", .92, .12 if s > 0 else .24, .09, (-1.02, YW - .03 - (.06 if s < 0 else 0), 2.36 + s * .53), WD, .012)
ib("wm", .05, .07, .98, (-1.02, YW - .035, 2.36), WD, .008); ib("shf", 1.05, .26, .06, (1.02, YW - .14, 2.02), WD, .012)
for i, (x, h, r_, c) in enumerate(((.62, .30, .070, "#8a5cf0"), (.82, .22, .085, "#ff6fa8"), (1.02, .34, .060, "#3fb87a"), (1.22, .20, .080, "#ffc82e"), (1.40, .28, .062, "#4a7fe8"))): o = lathe(f"bot{i}", [(0, 0), (r_, 0), (r_ * 1.05, h * .1), (r_, h * .66), (r_ * .45, h * .78), (r_ * .45, h * .86), (r_ * .62, h * .86), (r_ * .62, h), (0, h)], sf(f"bot{i}", c, gloss=.5), "noline", 30); o.location = (x, YW - .15, 2.05); I(o, .010)
MIR = _em("mir"); MIR.location = (1.02, YW - .02, 2.92); I(_cyl("mira", .40, .06, (0, 0, 0), WD, X90), .014, MIR); I(_cyl("mirb", .33, .07, (0, -.01, 0), selflit("mir", "#c8f0ff"), X90), .006, MIR); q = tubes("mirg", [((-.16, -.055, -.06), (.02, -.055, .16)), ((-.06, -.055, -.12), (.12, -.055, .10))], .016, GLN); q.parent = MIR
I(rod("trl", V((-.46, YW - .10, 1.98)), V((.30, YW - .10, 1.98)), .020, GLD, c="noline"), .008); TWL = shape("twl", t_("towel", "#6a74f4", (.62, .58, .80)), lambda x, y, z: (x * .24 * (1 + .03 * math.cos(z * 9)) - .08, y * .05 + YW - .10, max(-1, min(1, z * 1.25)) * .34 + 1.70), 30, 20); I(TWL, .012); ib("twl2", .49, .115, .06, (-.08, YW - .10, 1.52), t_("rose", "#ff6f8e"), .008)
MAT = _cyl("mat", .78, .035, (.1, -1.45, .02), t_("mat", "#8a6af0")); MAT.scale.y = .62; I(MAT, .014); PL = _em("plant"); PL.location = (-1.72, .95, 0); I(lathe("ppot", [(0, 0), (.20, 0), (.28, .40), (.31, .40), (.31, .48), (0, .48)], t_("pot", "#ff8a5a"), "noline", 34), .014, PL)
for i in range(9): a = TAU * i / 9; l = .62 + .12 * (i % 3); o = shape(f"pl{i}", t_(f"leaf{i % 2}", ("#3fb45a", "#2f9a58")[i % 2], (.48, .56, .78)), lambda u, v, w, l=l: ((u + 1) * l * .5, v * .10 * (1 - u * u * .4), (u + 1) * l * (.75 - .28 * (u + 1)) + w * .02 - .05 * abs(v)), 24, 10); o.rotation_euler = (0, 0, a); o.location = (0, 0, .46); I(o, .012, PL)
# ---------------- the tub
TX, TY = 1.02, .60; TBM = soft("tubw", "#fffdf6", shade=(.74, .76, .97), lo=0., hi=1.25, gloss=.3); o = lathe("tub", [(0, .13), (.62, .13), (.80, .22), (.92, .44), (.955, .58), (.985, .645), (1.045, .685), (1.075, .72), (1.05, .755), (.96, .75), (.90, .70), (.84, .46), (.70, .28), (0, .22)], TBM, "noline", 72); o.scale = (TX, TY, 1); TUB = _em("tubr"); I(o, .018, TUB, False)
for i in range(4): a = TAU * (i + .5) / 4; x, y = .74 * math.cos(a) * TX * 1.1, .70 * math.sin(a) * TY; I(balls(f"ft{i}", [((x, y, .15), (.09, .08, .13)), ((x + .02 * (1 if x > 0 else -1), y - .03, .055), (.10, .11, .055))], GLD, 20, 12), .011, TUB)
for s in (-1, 1): I(_cyl(f"tap{s}", .045, .10, (1.26, .30 + s * .12, .98), t_("tap" + str(s), "#ff5a6e" if s > 0 else "#4a8ff0")), .009)
I(tubes("spout", [((1.26, .30, 0), (1.26, .30, 1.02)), ((1.26, .30, 1.02), (1.06, .22, 1.08)), ((1.06, .22, 1.08), (.92, .16, .98))], .040, GLD, 16), .009)
WTR = _cyl("wtr", .90, .03, (0, 0, .60), t_("water", "#6fd4f4", (.62, .66, .94))); WTR.scale = (TX, TY, 1); WTR.parent = TUB
r = random.Random(3); FO = []; LUM = soft("ice_foam2", "#ffffff", shade=(.76, .82, 1.), lo=-.05, hi=1.1); NC = 9
for c in range(NC):
    it = []; e = _em(f"fo{c}")
    for i in range(13): a = r.uniform(0, TAU); q = math.sqrt(r.random()); a0 = TAU * c / (NC - 1); R0 = .60 if c < NC - 1 else 0; x, y = R0 * math.cos(a0) + .30 * q * math.cos(a), R0 * math.sin(a0) + .30 * q * math.sin(a); s = r.uniform(.075, .150) * (1 - .25 * q); d = math.hypot(x, y); x, y = (x, y) if d < .80 else (x * .80 / d, y * .80 / d); it.append(((x * TX, y * TY, r.uniform(-.01, .10) * (1 - .4 * q)), s))
    I(balls(f"fob{c}", it, LUM, 22, 14), .013, e, False); FO.append((e, a0, R0))
I(balls("fdrip", [((-.55, -.60, .70), (.13, .07, .10)), ((-.44, -.62, .66), (.10, .06, .13)), ((-.60, -.60, .60), (.06, .05, .11)), ((.52, -.61, .71), (.12, .07, .08)), ((.62, -.59, .67), (.09, .06, .12))], LUM, 20, 12), .012, TUB, False)
# ---------------- the kid with a hill of foam and a duck on its head
KID = Kid(Char("kd", shirt="#ffffff", hair="#5a3222", hair_style="none", scale=1.0), 9); hairdo(KID.ch, "#5a3222", .56); HF = _em("hf"); HF.parent = KID.ch.head; I(balls("hfb", [((0, .02, RZ * 1.02), (.20, .17, .10)), ((-.14, .0, RZ * .93), (.11, .11, .09)), ((.14, .0, RZ * .93), (.11, .11, .09)), ((-.06, -.08, RZ * 1.10), (.11, .10, .08)), ((.08, -.07, RZ * 1.12), (.10, .10, .08)), ((.0, .08, RZ * 1.12), (.13, .10, .08))], LUM, 22, 14), .012, HF, False)
D = Toy("duck", "du", .030, True); BRS = _em("brs"); I(tubes("brsb", [((0, 0, -.16), (0, 0, .10))], .024, t_("brs", "#ff8a35"), 14), .008, BRS); I(balls("brsh", [((0, 0, .15), (.055, .045, .08))], t_("brsh", "#fff2dc"), 18, 12), .008, BRS)
SO = _em("sock"); m = t_("sock", "#e8505a"); I(balls("sockb", [((0, 0, 0), (.055, .05, .13)), ((-.05, 0, -.12), (.10, .05, .055))], m, 20, 14), .009, SO, False)
PUF = [I(blob(f"puf{i}", (1, 1, 1), (0, 0, 0), LUM, "noline", i, 18, 12), .10, None, False) for i in range(18)]; BUB = []
for i in range(9): e = _em(f"bub{i}"); I(T.ell(f"bba{i}", (1, 1, 1), (0, 0, 0), soft("bub", "#d4f4ff", shade=(.74, .80, 1.), lo=0., hi=1.1, gloss=.8), c="noline", seg=20, rings=14), .09, e, False); BUB.append(e)
WP = Wipe(); finish_uv(); tinted(()); KICKS += [(1247, .5)]
def anim(f):
    AMB.default_value = (1, 1, 1, 1); light((.50, .74, -.66), 1.); [show(o, 0) for o in PUF]; gur = ss((f - 1240) / 14); W = KID.W
    # ---- foam bobs, sinks and turns when the plug is out
    for i, (e, a0, R0) in enumerate(FO): e.location = (0, 0, .70 + .014 * math.sin(f * .16 + i * 1.7) + .05 * bump(f, (1184, 1192, 1201, 1211, 1220)[i % 5], 6) - .05 * gur + .02 * gur * math.sin(f * 1.3 + i))
    sh = ss((f - 1231) / 5); KID.at(0, .06, 5 * math.sin(f * .14) * (1 - sh), .10)
    s1 = f - 1174; dig = (1 - ss((f - 1223) / 6)); a = math.sin(s1 * .36); b = math.sin(s1 * .36 + math.pi)
    pull = [(1194, 1205, 1), (1209, 1221, -1)]; tL, tR = V(W((.34, -.26, .60 + .16 * max(0, a)))), V(W((-.34, -.26, .60 + .16 * max(0, b)))); hy = .30 * math.sin(s1 * .18) * dig; hn = .18 * dig * (1 if f < 1194 else .4); ex = "bs_huh" if f < 1194 else "pt_huh"; show(BRS, 0); show(SO, 0)
    for (g0, g1, s), o in zip(pull, (BRS, SO)):
        q = ss((f - g0) / 5) * (1 - ss((f - g1) / 4)); up = V(W((s * .40, -.28, 1.02 + .02 * math.sin(f * .6)))); h = tL if s > 0 else tR; h = h.lerp(up, q)
        if s > 0: tL = h
        else: tR = h
        if g0 - 1 < f < g1 + 7:
            t = f - g1; show(o, 1)
            if t < 0: o.location = h + V((0, -.01, .10 if s > 0 else -.04)); o.rotation_euler = (0, s * .20 + .12 * math.sin(f * .5), 0)
            else: o.location = up + V((s * .10 * t, .02 * t, .06 + .11 * t - .013 * t * t)); o.rotation_euler = (0, s * .5 * t, 0)
        hy += s * .30 * q; ex = "skeptical" if q > .5 else ex; hn -= .10 * q
    shr = V(W((.42, -.14, .86))), V(W((-.42, -.14, .86))); tL, tR = tL.lerp(shr[0], sh), tR.lerp(shr[1], sh); lift = .035 * sh * (1 - .4 * ss((f - 1241) / 5)); ex = ex if f < 1230 else "smug" if f < 1246 else "tn_down"
    KID.pose(f, ex, armL=tL, armR=tR, nb=f > 1190, look=0, head_yaw=hy * (1 - sh), head_nod=hn * (1 - sh) + .16 * ss((f - 1246) / 4), head_tilt=.14 * sh * (1 - ss((f - 1245) / 4)) + .05 * math.sin(s1 * .36) * dig, bob=lift + .012 * abs(a) * dig, lean=.10 * dig)
    # ---- the lost toy
    bpy.context.view_layer.update(); H = KID.ch.head.matrix_world; dp = ss((f - 1180) / 9); p = H @ V((0, .01, RZ * lerp(.96, 1.16, dp))); up = (H.to_3x3() @ V((0, 0, 1))).normalized(); D.put(p, math.degrees(KID.yaw) + 14 * math.sin(f * .10), .33, up, roll=5 * math.sin(f * .19)); D.act(lid=.46, slip=0, yaw=20 * math.sin(f * .09), beak=.7 * max(bump(f, 1206, 5), bump(f, 1239, 5)), wing=.12 + .6 * bump(f, 1239, 7), tilt=-10 * sh * (1 - ss((f - 1245) / 4)))
    # ---- foam thrown about, bubbles
    for i, o in enumerate(PUF):
        s = 1 if i % 2 else -1; t0 = 1175 + i * 2.75 + (0 if i < 17 else 0); t = f - t0; q = random.Random(i)
        if 0 < t < 24 and t0 < 1226: vz = q.uniform(.075, .105); o.location = (s * (.36 + q.uniform(.022, .040) * t), -.22 - q.uniform(.0, .018) * t, .74 + vz * t - .0062 * t * t); show(o, q.uniform(.045, .080) * min(1, t / 2.5) * (1 - ss((t - 17) / 7)))
    for i, e in enumerate(BUB): q = random.Random(i + 40); T_ = q.uniform(46, 70); t = ((f + q.uniform(0, 70)) % T_) / T_; e.location = (q.uniform(-.95, .95) + .06 * math.sin(f * .09 + i), q.uniform(.45, .9) if abs(e.location.x) < .5 else q.uniform(-.3, .6), .80 + 1.7 * t); show(e, q.uniform(.035, .065) * ss(t / .12) * (1 - ss((t - .90) / .08)))
    TUB.rotation_euler = (0, .006 * math.sin(f * 1.9) * gur, 0)
    cams(f, [(1165, 0, 1232, (-.42, -3.75, 1.62), (.0, .1, 1.06), 43, (.18, -3.10, 1.42), (.0, .1, 1.10), 42, -1., 7, V((0, 0, 1.1)), .0), (1226, 14, 1250, (.10, -2.95, 1.34), (.0, .1, 1.12), 42, (.0, -2.65, 1.30), (.0, .1, 1.10), 41, .8, 7, V((0, 0, 1.1)), .0), (1244, 11, 1256, (.0, -1.9, 1.30), (.0, -.25, .72), 40, (.0, -1.05, 1.12), (.0, -.22, .70), 38, 0, 9, V((0, -.2, .75)), .0)])
    WP.set(.5 + .5 * (f - 1173) / 11 if f < 1184 else .5 * (f - 1246.5) / 8.5 if f > 1246.5 else 0)
if __name__ == "__main__": finish(anim)
