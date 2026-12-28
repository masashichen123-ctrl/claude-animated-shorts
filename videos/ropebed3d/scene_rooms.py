# The three beds of the lodging house, one long walk past open rooms. 269-536 "One penny gets you a bench. You sit up. No lying down. Four pennies? A real bed! It's just shaped like a coffin. But you have two pennies."
# 269 begins on the bench (the price board of scene_street ends on the drawn bench), 536 ends in the dark door under the rope sign (scene_night begins in the dark hall).
import os; os.environ["BLIGHT"] = "roperooms"
from rbkit import *; from rbkit import _em, _hull, _cyl
PENNY, BENCH, SITUP, NOLY, DOWN, FOUR, REAL, BED, SHAPE, COFF, BUT, TWO = 274, 298, 333, 351, 368, 394, 424, 436, 468, 487, 505, 521; YB = 1.25; YF = -.55; HT = 2.75; BX_ = 3.35; CX = 6.15
# ---------------- shell: one floor, back walls with their own colour, thick partitions, a beam along the front
fl = T.box("fl", (12, 6.2, .1), (3.2, YB - 3.0, -.05), T.toon("rr_fl", "#ffffff", tex=planktex("rr_flt", 3., 3., ("#9a6a7a", "#8c5e70", "#a67684"), 12, None, 5), shadow=(.62, .54, .82), ao=False), c="noline"); T.uv_box(fl, 1.2)
def back(n, x0, x1, cols, sd, warm): o = flatwall(n, x1 - x0, HT, planktex("rr_" + n, x1 - x0, HT, cols, 11, warm, sd)); o.location += V((x0, YB, 0)); ib(n + "s", x1 - x0, .09, .20, ((x0 + x1) / 2, YB - .02, .08), mk("rr_sk", "#4a3f86", shade=(.6, .56, .84)), .01, .008); return o
back("ba", -2.2, 1.66, ("#4f8a9a", "#477e90", "#5896a4"), 3, [(1.2, .55, 1.0)]); back("bb", 1.66, 5.22, ("#b0607a", "#a4566e", "#bc6c84"), 6, [(2.94, .55, 1.05)]); PTM = T.toon("rr_pt", "#5a4a9a", shadow=(.60, .56, .84), ao=False, grad=.35)
for i, x in enumerate((-1.95, 1.66)): ib(f"pt{i}", .15, YB - YF, HT, (x, (YB + YF) / 2, HT / 2), PTM, 0, .012)
ib("bmf", 12, .20, .24, (3.2, YF - .02, HT + .02), mk("rb_beam", "#8a5a4a", shade=(.60, .48, .70)), .01, .010); ce = T.box("ce", (12, 6, .1), (3.2, YB - 2.9, HT + .20), T.flat("rr_ce", "#2f2866"), c="noline"); ce.visible_shadow = False
# ---------------- room 1: the bench
def bench(n, x0, x1, y): ib(n + "0", x1 - x0, .36, .06, ((x0 + x1) / 2, y + .05, SEAT - .035), WOODL, .012, .010); ib(n + "1", x1 - x0 - .14, .05, .13, ((x0 + x1) / 2, y + .16, SEAT - .11), WOODK, .008, .007); [ib(f"{n}l{i}", .08, .30, SEAT - .05, (x, y + .06, (SEAT - .05) / 2), WOODK, .01, .008) for i, x in enumerate((x0 + .16, x1 - .16))]
BY = .42; bench("bn", -1.80, 1.02, BY); S1 = hangsign("sg1", "bench", 1, (-.30, YF - .02, HT - .08), .86, .42); LA = lantern3("la", (-1.0, .75, HT + .1), .50, 1.0); GA = glow("ga", (-1.0, .70, HT - .60), .75, "#ffd070", .48)
sash("wfa", .92, 1.62, .56, .70, mk("rb_wfr", "#ffe2b0", shade=(.72, .60, .76)), None).location.y = YB; pic("wva", roofs_pic("rb_roofsTrue", True), .60, .74, (.92, YB - .008, 1.62), None); snowcap("wsa", [(.68, 1.29), (1.16, 1.29)], YB - .05, YB + .0, .05)
SI = {-.77: lodger(3), -1.36: lodger(6)}; HE = hero(); WA = warden(); BR = broom(); Z = ZZ("za", 2); PN = [penny(f"pe{i}", .055) for i in range(2)]
# ---------------- room 2: beds like coffins
CF = [Coffin("c0", BX_ - .98, -.05, Act(Char("lx", shirt="#e86a9a", hair="#e08a3a", hair_style="mop"), 7), "#4fa0d8"), Coffin("c1", BX_, -.05, lodger(4), "#ff9a3a"), Coffin("c2", BX_ + .98, -.05, lodger(0), "#5fb87a")]; S2 = hangsign("sg2", "coffin", 4, (BX_ - .32, YF - .02, HT - .08), .86, .42); LB = lantern3("lb", (BX_ + 1.25, .85, HT + .1), .50, 1.0); GB = glow("gb", (BX_ + 1.25, .80, HT - .60), .75, "#ffd070", .48)
SLP = ("tm_yawn", "smile", "smile"); ZC = ZZ("zc", 3)
# ---------------- the wall with the dark door
DW, DH = 1.02, 1.92; WL = lattice("wd", [(5.22, CX - DW / 2), (CX + DW / 2, 8.4)], [(DH, HT + .1)], YF - .02, YF + .14, T.toon("rr_wd", "#ffffff", tex=planktex("rr_wdt", 3., 3., ("#7a5a9a", "#6e5090", "#8866a6"), 12, None, 8), shadow=(.60, .56, .84), ao=False, grad=.3), .0); T.uv_box(WL, 1.2)
q = lattice("dfr", [(CX - DW / 2 - .12, CX - DW / 2 + .02), (CX + DW / 2 - .02, CX + DW / 2 + .12)], [(DH - .02, DH + .13)], YF - .09, YF + .06, mk("rb_door", "#c8503a", shade=(.60, .44, .64)), .010); S3 = hangsign("sg3", "rope", 2, (CX - .20, YF - .14, HT - .02), .66, 1.04)
dk = T.box("dk", (2.4, .1, 2.8), (CX, YB + .9, 1.2), emit_tex("rr_dk", tex("rr_dkt", (400, 800), lambda d, S: gradient(d, S, "#161c50", "#24306e", "#1a1440"))), c="noline"); uvplane(dk); [setattr(T.box(f"dkw{s}", (.1, 2.6, 2.8), (CX + s * .72, YB - .35, 1.2), T.flat("rr_dkw", "#1c235c"), c="noline"), "visible_shadow", False) for s in (-1, 1)]; dkf = T.box("dkf", (1.5, 2.6, .1), (CX, YB - .4, -.03), T.flat("rr_dkf", "#2a2358"), c="noline")
RP = Cable("rope", 70); RP.set([V((CX - .70 + 1.4 * u, .55, .74 - .05 * math.sin(math.pi * u))) for u in np.linspace(0, 1, 70)]); ZD = ZZ("zd", 3); finish_uv()
KC = [(269, (-.20, -1.62, .70), (-.20, BY, .62), 36), (284, (-.30, -2.35, 1.00), (-.39, .2, .92), 46), (299, (-.32, -3.05, 1.22), (-.42, .2, 1.16), 50), (320, (-.16, -3.0, 1.14), (-.22, .2, 1.04), 47), (334, (.50, -3.75, 1.12), (.56, .1, .96), 51), (346, (.56, -3.80, 1.10), (.63, .1, .92), 51), (367, (.56, -3.75, 1.10), (.62, .1, .93), 51), (384, (.92, -3.60, 1.12), (1.02, .0, .96), 49), (400, (2.66, -3.75, 1.14), (2.84, -.2, .94), 48), (430, (2.64, -3.45, 1.16), (2.78, -.2, .94), 48), (458, (2.72, -3.50, 1.28), (2.82, -.1, .88), 49), (474, (2.76, -3.50, 2.30), (2.82, .0, .66), 51), (490, (2.78, -3.40, 2.55), (2.84, .0, .64), 51), (502, (3.62, -3.50, 1.80), (3.76, -.4, .92), 50), (513, (5.18, -3.10, 1.14), (5.30, -.5, 1.00), 47), (524, (5.36, -2.75, 1.14), (5.50, -.5, 1.02), 46), (531, (5.86, -2.10, 1.16), (6.02, 0, 1.06), 46), (537, (CX, -.95, 1.12), (CX, 1.0, 1.02), 46)]
KICKS += [(DOWN - 8, .4), (COFF, .5)]
# the hero's way: bench, past the partition, along the beds, to the dark door
WAY = lambda f: key(f, (375, -.15), (398, 2.46), (492, 2.46), (512, 5.34), e=lambda v: v * .45 + .55 * ss(v))
def anim(f):
    for i, o in enumerate(Z.o): show(o, 0)
    # ---------------- room 1
    for i, (x, a) in enumerate(SI.items()):
        st = e2(f, SITUP - 3 + 2 * i, SITUP + 3 + 2 * i); dz = 1 - st; br = math.sin(f * .11 + i * 2); ex = pick(f, ("neutral", "bored")[i], (300, ("bored", "tm_yawn")[i]), (SITUP - 1 + 2 * i, "shock"), (346, "neutral"), (NOLY + 4 + i, "bs_huh"), (380, "bored")); sl = e2(f, 300, 318) * dz
        a.at(x, BY, 0, ZS).pose(f, ex, armL=V((x + .115, BY - .235, .47)), armR=V((x - .115, BY - .235, .47)), lean=.02 + .22 * sl, head_nod=.02 * br + .30 * sl - .05 * bump(f, SITUP + 2 * i, 6), head_tilt=(.10 + .03 * br) * sl * (-1) ** i, head_yaw=.42 * e2(f, NOLY + 2, NOLY + 8) * (1 - e2(f, 376, 386)), legs=((.09, -.335, -ZS), (-.09, -.335, -ZS)), bob=.05 * bump(f, SITUP + 2 + 2 * i, 5))
        if sl > .8: a.ch.set_face(ex, 1, 0)
    HX_ = -.15; tip = e2(f, 338, 349) * (1 - e2(f, NOLY + 5, DOWN - 5))
    x = WAY(f); wf = f >= 375; vel = max(0, WAY(f + 1) - x) if wf else 0; mv = clamp(vel / .02); d = x + .15
    pc = e2(f, 505, 512)
    if not wf:
        ex = pick(f, "happy", (BENCH - 1, "grin"), (308, "tm_yawn"), (SITUP - 2, "shock"), (340, "ip_sly"), (345, "smile"), (NOLY + 3, "pt_scream"), (DOWN - 2, "bs_huh")); dz = e2(f, 312, 324) * (1 - e2(f, SITUP - 3, SITUP)); r = HE.ch.root
        A_ = {"L": V((HX_ + .115, BY - .235, .47)), "R": V((HX_ - .115, BY - .235, .47))}
        HE.at(HX_, BY, 0, ZS).pose(f, ex, armL=A_["L"], armR=A_["R"], lean=.02 + .24 * dz, head_nod=.30 * dz + .03 * math.sin(f * .3) * (f < 306) - .06 * bump(f, DOWN - 3, 5), head_tilt=.10 * dz, head_yaw=.42 * e2(f, DOWN - 6, DOWN) + .25 * math.sin((f - 270) * .16) * (f < 306) * (1 - e2(f, 296, 306)), legs=((.09, -.335, -ZS), (-.09, -.335, -ZS)), bob=.05 * bump(f, SITUP, 5) + .07 * bump(f, DOWN - 4, 5) + .035 * abs(math.sin((f - 285) * .32)) * e2(f, 285, 288) * (1 - e2(f, 303, 307)), nb=ex in ("happy", "grin", "smile"))
        if tip > 0:                                # he lies down sideways on the bench: turned about the seat
            th = 1.36 * tip; M = Matrix.Translation(V((HX_, BY, SEAT + .02))) @ Matrix.Rotation(th, 4, "Y") @ Matrix.Translation(-V((HX_, BY, SEAT + .02))) @ Matrix.Translation(V((HX_ + 0 * tip, BY, ZS + .10 * tip))); r.location = M.translation; r.rotation_euler = (0, th, 0)
        if ex in ("tm_yawn", "smile") and (dz > .6 or tip > .6): HE.ch.set_face(ex, 1, 0)
    else:
        off = e2(f, 375, 383); y = lerp(BY - .335, -1.24, e2(f, 375, 385)); y = lerp(y, -.98, e2(f, 393, 404)); y = lerp(y, -1.02, e2(f, 494, 505)); yw = key(f, (375, 0), (381, 72), (390, 72), (398, 60), (440, 60), (446, 52), (462, 66), (478, 66), (486, 18), (492, 18), (497, 80), (508, 74), (514, 4), (522, 4), (529, 118)); hop = .09 * abs(math.sin((f - REAL) * .30)) * e2(f, REAL - 2, REAL + 2) * (1 - e2(f, 446, 450)); hop += .12 * bump(f, COFF + 2, 5)
        ex = pick(f, "bs_huh", (386, "worried"), (FOUR, "tn_awe"), (REAL - 2, "rm_adore"), (450, "happy"), (SHAPE - 1, "bs_huh"), (COFF - 2, "shock"), (495, "pt_fear"), (BUT - 1, "worried"), (TWO - 2, "ip_pout"), (529, "pt_huh"))
        W_ = V((x, y, 0)); Rz = Matrix.Rotation(D2(yw), 3, "Z"); ph = d / .62; sw = .11 * math.sin(ph * TAU) * mv; cl = e2(f, REAL - 3, REAL + 1) * (1 - e2(f, 452, 460)); sc_ = e2(f, COFF - 3, COFF + 1) * (1 - e2(f, 494, 499)); hl = W_ + Rz @ V((.175, sw, .53)); hr = W_ + Rz @ V((-.175, -sw, .53)); hl = hl.lerp(W_ + Rz @ V((.05, -.24, .84 + hop)), cl).lerp(W_ + Rz @ V((.225, -.17, 1.08 + hop)), sc_); hr = hr.lerp(W_ + Rz @ V((-.05, -.24, .84 + hop)), cl).lerp(W_ + Rz @ V((-.225, -.17, 1.08 + hop)), sc_); pk_ = e2(f, 497, 502) * (1 - e2(f, 505, 509)); hr = hr.lerp(W_ + Rz @ V((-.10, -.30, .80 + .02 * math.sin(f * .3))), pc).lerp(W_ + Rz @ V((-.02, 0, .70)), pk_)
        walk(HE, f, x, y, yw, d, mv, .31, expr=ex, armL=hl, armR=hr, head_yaw=(-.45 * e2(f, 384, 392) * (1 - e2(f, 396, 400)) - .30 * cl - .16 * e2(f, 396, 402) * (1 - e2(f, 484, 488)) - .10 * e2(f, SHAPE - 6, SHAPE) * (1 - e2(f, 480, 486)) - .40 * e2(f, 497, 501) * (1 - e2(f, 507, 513))), head_nod=.18 * e2(f, 514, 518) * (1 - e2(f, 526, 530)) + .10 * e2(f, SHAPE - 4, SHAPE + 3) * (1 - e2(f, 484, 488)), nb=ex in ("happy", "rm_adore", "shock"))
        HE.ch.root.location.z = hop + 0.; lift = (1 - off) * (1 - 1)
    # two pennies: his hand goes into the coat pocket; they wait inside the coat and come out in the hand
    for j, o in enumerate(PN):
        h = HE.ch.hand_world("R"); o.location = h + V((-.034 + .068 * j, -.020 - .014 * j, lerp(.0, .048 - .008 * j, pc))); o.rotation_euler = (0, .2 * (j - .5), 0); show(o, 1 if f >= 503 else 0)
    # the warden and his broom, from the right
    inn = e2(f, 317, SITUP - 1); on_ = 312 < f < 412; wx = lerp(2.75, 1.14, inn)
    if on_:
        tp = e2(f, SITUP - 5, SITUP) * (1 - e2(f, SITUP + 1, SITUP + 7)); pk = e2(f, NOLY - 5, NOLY + 3) * (1 - e2(f, DOWN, DOWN + 7)); BR.scale = (.86,) * 3; Lb = .78
        th = 1.36 * tip; hc = V((HX_, BY, SEAT + .02)) + V((math.sin(th) * .60, 0, math.cos(th) * .60)); t1 = V((HX_ + .37, BY - .06, .74)); t2 = hc + V((.31, -.06, -.02 - .10 * tip)); d0 = V((-.22, .10, .97)).normalized(); d1 = V((-.62, .78, .10)).normalized(); g0 = V((wx - .20, -.74, .74)); w = max(tp, pk); tt = t1 if tp > pk else t2; dr = (d0 * (1 - w) + d1 * w).normalized(); gr = g0.lerp(tt - d1 * Lb, w)
        BR.rotation_mode = "QUATERNION"; BR.rotation_quaternion = dr.to_track_quat("Z", "Y"); BR.location = gr
        ex = pick(f, "angry", (SITUP + 6, "ip_sly"), (NOLY - 6, "bs_huh"), (NOLY - 1, "pc2_yell"), (DOWN + 2, "smug")); wxx = gr.x + .22; wy = gr.y + .06 - .02 * w; WA.at(wxx, wy, -62).pose(f, ex, armL=gr - dr * .26, armR=gr + dr * .02, lean=.03 + .08 * w, legs=((.10, 0, 0), (-.10, 0, 0)), head_yaw=.22, nb=ex == "pc2_yell", poles={"L": (.4, -.4, -.4), "R": (-.4, -.2, -.4)})
    else: WA.hide(); BR.location = (0, 0, -30)
    # ---------------- room 2
    for i, c in enumerate(CF):
        wk = e2(f, COFF - 6, COFF) if i == 1 else 0; ex = SLP[i] if wk < .5 else "happy"; wv = wk * (1 if f < 505 else 1); br = math.sin(f * .10 + i * 1.7); hr = V((-.15, -.32, .93)).lerp(V((-.40 + .07 * math.sin(f * .75), -.34, 1.30)), wv); c.lie(f, ex, armR=tuple(hr), head_tilt=.10 * math.sin(i * 2 + 1) * (1 - wk) + .10 * wk, head_nod=.10 + .12 * wk + .02 * br, head_yaw=(.14, 0, -.12)[i], nb=True); c.bl.scale = (1, 1 + .035 * br, 1)
        if wk < .5: c.a.ch.set_face(ex, 1, 0)
    ZC.at(f, V((BX_ + 1.02, .80, 1.10)), 50); ZD.at(f, V((CX + .10, .4, 1.0)), 46)
    for i, g in enumerate((GA, GB)): k = 1 + .035 * math.sin(f * .31 + i * 2); g.scale = (.75 * k,) * 3
    [setattr(e, "rotation_euler", (0, .030 * math.sin(f * .10 + i), 0)) for i, e in enumerate((S1, S2, S3))]
    hd = HE.ch.head.matrix_world.translation; camk(f, KC, 8, hd if f < 460 else V((3.2, -.1, .8)) if f < 494 else hd if f < 527 else V((CX, .5, 1.)))
run2(anim)
