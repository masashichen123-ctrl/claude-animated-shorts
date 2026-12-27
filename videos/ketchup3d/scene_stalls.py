# The same street on a fair day. 443-905 "So of course, other sellers jumped in. More pills! They cure everything! There was just one tiny problem. Some of those tomato pills had no tomato in them at all. And no, they did not cure everything. So the pill craze fell apart. But the ketchup stayed."
# 443 begins on the red of a giant pill (scene_shop ends there), 905 ends on the bottle in front of a shut red curtain (scene_harbour goes on with it).
import os; os.environ["BLIGHT"] = "fair"
from town import *; from mkit import _em, _hull, _cyl
town("fair", bunting=True)
POPS = (0, 467, 476, 484, 491); MORE, OFFER, DOUBT = 511, 536, 552; PROB, OPEN, MO0, MO1, LENSL = 573, 673, 681, 713, 718; NOPE, DROPP, LEAVE = 740, 768, 786; FOLD = (826, 832, 838, 843, 849); KET, STAY, CURT = 873, 883, 890
SX = [(-.82, 1.50, 14), (.86, 1.70, -14), (-.92, 3.85, 12), (.94, 4.15, -12), (0., 6.1, 0)]
COL = [(("#ff4a4a", "#fff4dc"), "#2f9ad8"), (("#8a5af0", "#ffe27a"), "#ff8a3a"), (("#22b08a", "#fff4dc"), "#e8508a"), (("#ff9a1f", "#fff4dc"), "#5a6af0"), (("#2f8ff0", "#fff4dc"), "#ffc22e")]
ST = [Stall(f"st{i}", c, b).at(*SX[i]) for i, (c, b) in enumerate(COL)]
def nearheap(i, side): x, y, yw = SX[i]; e = _em(f"nh{i}"); e.location = (x + side * .02, y, 0); e.rotation_euler = (0, 0, D2(yw)); pillheap(f"nhp{i}", tower(4, .085, (side * .20, -.60, 0)), e, i + 3); return e
NH_ = [nearheap(0, -1.35), nearheap(1, 1.35)]
TOP = [pill(f"tp{i}", .13) for i in range(5)]
# clerk's barrel, pill, magnifier, moth
QX, QY = .82, -1.42; bar = barrel2("cb", QX, QY, 1.35); lth("cbl", [(0, .655), (.262, .655), (.262, .70), (0, .70)], WOODL, (QX, QY, 0), .009, None, 36, False); HPI = HalfPill("hp", .165); MG = magnifier("mg", .125); MGE = _em("mge"); MGE.parent = MG; MGE.location = (0, -.012, .275); q = _cyl("mg1", .085, .006, (0, 0, 0), WHTF, X90); A(MGE, q, .008); q2 = _cyl("mg2", .042, .006, (0, -.008, 0), mk("mgi", "#4a8fe0"), X90); q2.parent = MGE; q3 = _cyl("mg3", .024, .006, (.0, -.013, 0), INKT, X90); q3.parent = MGE; q4 = _cyl("mg4", .009, .006, (-.012, -.018, .012), WHTF, X90); q4.parent = MGE
MOTH, MW = moth("mo"); MR = _em("mor"); MOTH.parent = MR; MR.scale = (1.55,) * 3
HR = _em("hr"); HR.scale = (.85,) * 3; H = Nag("ng", HR); HX, HY = -.98, -1.90
CUR = Curtain("cu", 5.2, 4.2, .95, -.03); K = Ketch("kb", mirror=False, steth=True); TW = tumble("tw", .27); PF = [puffs(f"pf{i}", 6, "#f4cfa4") for i in range(3)]; OP = pill("op", .15)
finish_uv()
# ---------------- cast
SE = [hawker(0, "s0"), hawker(1, "s1"), hawker(2, "s2"), helper1("s3"), helper2("s4")]; SL = (.30, -.30, .30, -.30, .38); SP = [(x + math.cos(D2(w)) * l + .60 * math.sin(D2(w)), y + math.sin(D2(w)) * l - .60 * math.cos(D2(w))) for (x, y, w), l in zip(SX, SL)]; RUN = [Go([p, (p[0] + d * .5, p[1] - .12), (d * 2.45, p[1] - .1)], q + 9, q + 25, .36, .2) for p, q, d in zip(SP, FOLD, (-1, 1, -1, 1, 1))]; RIN = [Go([(d * 2.4, p[1] - .15), p], q - 3, q + 11, .34, .2) if q else None for p, q, d in zip(SP, POPS, (-1, 1, -1, 1, 1))]; OF = hawker(3, "of"); CL = clerk(); B = belly(); NHW = nothungry()
CR = [(B, .24, -.48), (NHW, -.21, -.30), (folk(0, "f0"), 1.32, -.42), (folk(3, "f1"), .56, .22), (folk(4, "f2"), .04, .42), (folk(5, "f3"), -.70, .18), (folk(7, "f4"), 1.06, .42)]
CP = {1: pill("cp1", .11), 2: pill("cp2", .11), 4: pill("cp4", .11), 5: pill("cp5", .10)}
IN_ = [Go([((-1.85 if x < .3 else 1.95), y + .25), (x, y)], 484 + i * 2, 506 + i * 2, .28, .25) for i, (a, x, y) in enumerate(CR)]
OUTP = [[(.24, -.48), (-.70, -1.05), (-2.5, -1.30)], [(-.21, -.30), (-1.1, -.68), (-2.5, -.90)], [(1.32, -.42), (1.8, -.60), (2.6, -.80)], [(.56, .22), (1.3, -.12), (2.6, -.35)], [(.04, .42), (-1.0, .02), (-2.5, -.45)], [(-.70, .18), (-1.6, .16), (-2.5, .10)], [(1.06, .42), (1.7, .36), (2.6, .15)]]
GO = [Go(p, LEAVE + (0, 1, 1, 6, 7, 3, 5)[i], LEAVE + (0, 1, 1, 6, 7, 3, 5)[i] + 27, .34, .22) for i, p in enumerate(OUTP)]; GC = Go([(QX, QY + .42), (1.35, -1.02), (2.6, -1.25)], LEAVE + 2, LEAVE + 27, .34, .2); GOF = Go([(1.75, -1.75), (.42, -1.93)], 512, 532, .30, .25); GOB = Go([(.42, -1.93), (1.0, -2.25), (2.3, -2.7)], 564, 582, .38, .2); GK = Go([(0, 6.75), (.0, 4.6), (0, .20)], 852, 876, .42, .2)
KS = [(442, (.015, .60, 1.378), (.018, .87, 1.378), 46), (449, (-.02, .26, 1.36), (-.05, .85, 1.335), 46), (458, (-.18, -.75, 1.42), (-.34, 1.2, 1.18), 47), (470, (-.16, -1.95, 2.05), (-.12, 1.8, .98), 48), (484, (0, -2.75, 2.75), (0, 2.6, .85), 48), (499, (0, -3.75, 3.05), (0, 2.6, .72), 48), (513, (-.08, -4.75, 2.65), (-.08, .4, 1.0), 48), (530, (-.05, -5.15, 1.50), (-.07, -1.9, 1.15), 47), (552, (-.08, -5.0, 1.38), (-.09, -1.9, 1.16), 46), (571, (-.12, -4.65, 1.34), (-.12, -1.9, 1.16), 46), (592, (.76, -4.05, 1.32), (.78, -1.3, 1.12), 46), (618, (.82, -3.45, 1.28), (.82, -1.2, 1.10), 45), (654, (.80, -3.30, 1.26), (.81, -1.2, 1.08), 45), (686, (.70, -3.50, 1.34), (.76, -1.1, 1.22), 45), (706, (.52, -4.05, 1.40), (.50, -.7, 1.20), 46), (724, (.34, -4.45, 1.44), (.30, -.3, 1.12), 46), (752, (.12, -5.25, 1.52), (.07, -.1, 1.10), 47), (786, (.08, -5.25, 1.60), (.02, .4, 1.08), 47), (815, (0, -4.90, 1.85), (0, 1.8, 1.0), 48), (846, (0, -3.70, 1.92), (0, 2.6, .85), 48), (864, (0, -2.50, 1.22), (0, 1.2, .86), 47), (882, (0, -2.34, 1.02), (0, .2, .82), 46), (894, (0, -2.22, .98), (0, .2, .81), 46), (906, (0, -1.98, .93), (0, .2, .80), 45)]
KICKS += [(POPS[i] + 3, .5) for i in range(1, 5)] + [(q + 6, .55) for q in FOLD] + [(LENSL, .3)]
def spr(u): return 0 if u <= 0 else 1 - math.exp(-5.5 * u) * math.cos(9.5 * u)
def anim(f):
    C.ARM_L = .27; [nopuff(p) for p in PF]; [show(o, 0) for o in (*TOP, *CP.values(), OP, MR)]; on(MG, 0); on(HPI.root, 0); [on(e, 0) for e in NH_]; pn = 0
    # ---------------- stalls
    for i, s in enumerate(ST):
        x, y, yw = SX[i]; t0 = POPS[i]
        if f < FOLD[i]:
            k = 1. if i == 0 else spr((f - t0) / 14); sh_ = .035 * math.sin(f * 1.7 + i) * ss((f - 812) / 8); bo = .035 * math.sin((f - MORE) * .5 + i * 1.4) * (ss((f - 500) / 6) * (1 - ss((f - 566) / 8))); s.pop(k * (1 + bo), .10 * math.exp(-(f - t0) / 7) * math.sin((f - t0) * .8) * (i > 0) + sh_); show(TOP[i], .15 * min(1.1, k) if k > .3 else 0); TOP[i].location = s.wp((0, -.02, 1.20 if k > .5 else 1.1)) ; TOP[i].rotation_euler = (math.pi / 2 if f < 446 and i == 0 else lerp(math.pi / 2, .25, ss((f - 446) / 10)) if i == 0 else .25, .3 * i, 0)
        else:
            u = (f - FOLD[i]) / 13; s.pop(1); s.fold(clamp(u), (-1, 1)[i % 2]); v = f - FOLD[i]; d_ = (-1, 1)[i % 2] * (1 if i < 4 else .8); p = V((x + d_ * (.12 + .028 * v), y - .3 - .02 * v, 0)); z = max(.13, 1.2 + .03 * v - .0075 * v * v); show(TOP[i], .13 * (1 - ss((v - 24) / 5))); TOP[i].location = (p.x, p.y, z); TOP[i].rotation_euler = (v * .3, 0, 0)
        if i and t0 <= f < t0 + 18: puff(PF[i % 3], f, t0, (x, y - .35, 0), .75, .17, 14)
        if FOLD[i] + 5 <= f < FOLD[i] + 24: puff(PF[i % 3], f, FOLD[i] + 5, (x, y - .35, 0), .85, .20, 16)
        # sellers
        a = SE[i]; c, sn = math.cos(D2(yw)), math.sin(D2(yw)); px, py = SP[i]; up = 1.; on(a.ch.root, up > .02); lo = ss((f - 566) / 10); ner = ss((f - 748) / 8); wv = .06 * math.sin(f * .55 + i * 2)
        z = -1.05 * (1 - up) + .055 * abs(math.sin(f * .36 + i)) * (1 - lo); fl = ss((f - FOLD[i] - 2) / 7)
        if f >= RUN[i].f1 + 1 or up <= .02: a.hide(); continue
        if f >= RUN[i].f0: RUN[i].go(a, f, yw, 0, expr="ck_strain", armL=(.28, -.16, .98), armR=(-.28, -.16, .98)); continue
        if i and f <= RIN[i].f1:
            if f < RIN[i].f0: a.hide(); continue
            RIN[i].go(a, f, 0, yw, expr="laugh", armL=(.33, -.20, 1.2), armR=(-.33, -.20, 1.2)); continue
        a.at(px, py, yw + 6 * math.sin(f * .1 + i), z); lw = lerp(1.24, .82, max(lo, 0)); arm = lambda s_: (s_ * lerp(.33, .24, lo), -.20, lw + wv * s_ * (1 - lo) - .10 * ner)
        if fl > 0: arm = lambda s_: (s_ * .30, -.16, lerp(.78, 1.02, fl))
        aL_, aR_ = arm(1), arm(-1)
        if i == 0 and f < FOLD[0]: aL_ = (.35, -.20, 1.16 + .02 * math.sin(f * .3))
        a.pose(f, pick(f + i, ("laugh", "dl_joy", "tn_glad", "laugh", "grin")[i], (MORE, ("grin", "laugh", "laugh", "dl_joy", "laugh")[i]), (570, "smug"), (NOPE + 4, "nervous"), (LEAVE, "worried"), (FOLD[i], "shock"), (FOLD[i] + 8, "ck_dizzy")), armL=aL_, armR=aR_, head_tilt=.09 * math.sin(f * .3 + i * 2), look=0, head_nod=-.05 * (1 - lo))
        if i == 0 and f < FOLD[0]: bpy.context.view_layer.update(); TOP[0].location = a.ch.hand_world("L") + V((.01, -.02, .165)); show(TOP[0], .15)

    for i, e in enumerate(NH_):
        k = spr((f - MORE - 3 * i) / 13); on(e, k > .02 and f < FOLD[i] + 12); sq = 1 - ss((f - FOLD[i] - 3) / 8) * .98; e.scale = (max(.01, k), max(.01, k), max(.01, k * sq))
    # ---------------- horse and the offered pill
    ph = f - OFFER; hm = ss((f - DOUBT) / 7); sn = bump(f, 545, 7); walk_ = ss((f - LEAVE - 2) / 5); hd = max(0, f - LEAVE - 2) * .105; HR.location = (HX + hd, HY, 0); shake = .42 * math.sin((f - NOPE) * .72) * ss((f - NOPE + 2) / 4) * (1 - ss((f - 774) / 6)); H.pose(f, hd, walk_, rear=.0, nod=.04 * math.sin(f * .2) - .10 * sn)
    tolens = max(hm * (1 - ss((f - 578) / 8)), ss((f - LENSL + 4) / 5) * (1 - ss((f - LEAVE) / 6))); H.h.rotation_euler = (0, H.h.rotation_euler.y + .10 * tolens - .22 * ss((f - OFFER - 2) / 6) * (1 - ss((f - 578) / 8)), -.95 * tolens + shake + .10 * math.sin(f * .07)); H.look(lerp(0, -.9, tolens * .35) if f > DOUBT else -.1, 0, lerp(.25, .52, tolens) if (f + 9) % 71 > 3 else 1., .22 * tolens)
    if f < 583:
        if f < 534: p = GOF.go(OF, f, -90, -90, face=-90, armL=(.12, -.34, .72), armR=(-.12, -.34, .72), expr="grin")
        elif f >= 558: az = ss((f - 557) / 9); ay, ah = lerp(-.36 - .05 * math.sin((f - 540) * .5) * (1 - az), -.34, az), lerp(.93, .72, az); p = GOB.go(OF, f, -60, 70, turn=12, expr="bs_huh" if f < 566 else "ip_pout", armL=(.12, ay, ah), armR=(-.12, ay, ah))
        else:
            r_ = ss((f - 532) / 5); push = .05 * math.sin((f - 540) * .5) * ss((f - 538) / 4) * (1 - ss((f - 575) / 8)); OF.at(.42, -1.93, -90 + 30 * ss((f - 532) / 6)); q = (0, -.36 - push, lerp(.72, .93, r_ * (1 - ss((f - 582) / 10)))); OF.pose(f, pick(f, "grin", (548, "dl_joy"), (560, "bs_huh"), (580, "smile"), (640, "bs_huh"), (MO0 + 4, "shock"), (LENSL, "nervous")), armL=(.12, q[1], q[2]), armR=(-.12, q[1], q[2]), lean=.08 * r_, look=1 if f > 580 else 0)
        bpy.context.view_layer.update(); l, r = OF.ch.hand_world("L"), OF.ch.hand_world("R"); m = (l + r) / 2; fw = Matrix.Rotation(OF.yaw, 3, "Z") @ V((0, -1, 0)); show(OP, .15 if f > 508 else 0); OP.location = m + fw * .085 + V((0, 0, .035)); OP.rotation_euler = (.3, 0, OF.yaw)
    else: OF.hide()
    # ---------------- clerk with the magnifying glass
    cw = lambda x, y, z: V((QX + x, QY + .42 + y, z)); look_ = ss((f - 586) / 6) * (1 - ss((f - 646) / 8)); op = ss((f - OPEN) / 7); oq = op * (1 - ss((f - 752) / 10)); lid = V((.30 * oq, 0, .10 * math.sin(math.pi * oq) - .02 * oq)); cl_on = f < LEAVE + 28
    if f < LEAVE + 2:
        L = cw(.24, -.20, .74).lerp(cw(.10, -.40, .70 + .165 + .02), ss((f - 652) / 10)); L = L.lerp(V((QX, QY + .02, .863)) + lid + V((.17 * math.cos(.9 * oq), -.03, .05 - .13 * math.sin(.9 * oq))), ss((f - 662) / 8)); L = L.lerp(cw(.32, -.20, .60), ss((f - 764) / 7))
        R = cw(-.30, -.16, .66).lerp(cw(-.27, -.42, .93), look_); sc_n = math.sin((f - 596) * .21) * ss((f - 598) / 6) * look_; R.x += .045 * sc_n; R.z += .02 * math.cos((f - 596) * .42) * look_; tap_ = sum(bump(f, q, 2.6) for q in (624, 631, 638)); L.z += .07 * tap_; L.x += .03 * tap_; R = R.lerp(cw(-.33, -.20, .74), ss((f - 648) / 8)); CL.at(QX, QY + .42, 4 * math.sin(f * .05))
        CL.pose(f, pick(f, "smile", (PROB, "bs_huh"), (600, "tn_awe"), (617, "confused"), (646, "bs_huh"), (OPEN - 4, "ck_strain"), (OPEN + 5, "shock"), (700, "bs_huh"), (LENSL, "skeptical"), (NOPE + 8, "worried")), armL=L, armR=R, lean=.12 * look_ + .05, head_nod=.12 * look_ - .10 * ss((f - MO0) / 8) * (1 - ss((f - MO1) / 5)), look=1 if MO0 < f < 706 else 0, head_tilt=.05 * math.sin(f * .13))
        if f > 440:
            on(MG, 1); h = CL.ch.hand_world("R"); MG.location = h; MG.rotation_euler = (.12, lerp(-.55, .72, look_), 0); on(MGE, look_ > .85); MGE.scale = (1 + .16 * bump(f, 604, 8) + .10 * bump(f, 628, 14),) * 3; MGE.rotation_euler = (0, 0, 0); q2.location.x = q3.location.x = .016 * math.sin(f * .3)
    else: GC.go(CL, f, 0, 0, expr="worried", armL=(.20, -.12, .55), armR=(-.20, -.12, .55)) if cl_on else CL.hide()
    on(HPI.root, f > 440); HPI.root.location = (QX, QY + .02, .70 + .165 * 1.05 - .01); wq = sum(math.exp(-(f - q) / 4) * math.sin((f - q) * 1.2) for q in (625, 632, 639) if f > q); HPI.root.rotation_euler = (.10, .10 * wq * (f < 664), 0); HPI.h[1].location = lid; HPI.h[1].rotation_euler = (0, .9 * oq, 0)
    if f >= MO0 - 2:
        hair = CL.ch.head.matrix_world @ V((.05, -.02, RZ * 1.10 + .03)); src = V((QX, QY + .02, .90)); fr = f - MO0
        if f < MO1: u = clamp(fr / (MO1 - MO0)); b_ = src.lerp(hair, ss(u)); b_ += V((-.30 * math.sin(math.pi * u) ** .5 + .03 * math.sin(f * .6) * math.sin(math.pi * u), .50 * math.sin(math.pi * u) ** .5 * (1 - .5 * u), .34 * math.sin(math.pi * u) + .025 * math.sin(f * .9))); sc_ = 1.9 * ss((fr + 2) / 4)
        else:
            b_ = hair; sc_ = 1.9
            if f > 762: v = f - 762; b_ = hair + V((.012 * v + .06 * math.sin(v * .4), -.004 * v, .024 * v + .03 * math.sin(v * .8))); sc_ = 1.9 * (1 - ss((v - 40) / 8))
        flap(MW, f, 1.9 if f < MO1 or f > 762 else .35, .95 if f < MO1 or f > 762 else .45); MR.location = b_; show(MR, sc_); MR.rotation_euler = (.35, .25 * math.sin(f * .3), .3 * math.sin(f * .17))
    # ---------------- the crowd
    ls = ss((f - LENSL + 1) / 4); nop = ss((f - NOPE) / 4) * (1 - ss((f - 766) / 5))
    for i, (a, x, y) in enumerate(CR):
        t_out = GO[i].f0
        if f < 480: a.hide(); continue
        if f >= GO[i].f1 + 1: a.hide(); continue
        c = CP.get(i); hold = c is not None and f < DROPP + i * 2; al, ar = (.115, -.33, .70), (-.115, -.33, .70); cheer = ss((f - 508 - i) / 6) * (1 - ss((f - 566) / 8)); 
        if not hold: g_ = ss((f - DROPP - 2 * i) / 5) if c else 0; al = V((.20, -.10, .55)).lerp(V((.30, -.14, 1.20 + .06 * math.sin(f * .5 + i))), cheer); ar = V((-.20, -.10, .55)).lerp(V((-.30, -.14, 1.20 - .06 * math.sin(f * .5 + i))), cheer); al, ar = tuple(al), tuple(ar)
        if i == 0 and f > 706: q = ss((f - 706) / 7); al = tuple(V(al).lerp(V((.05, -.215, .66)), q)); ar = tuple(V(ar).lerp(V((-.06, -.215, .72)), q))
        if f <= IN_[i].f1: IN_[i].go(a, f, 90 if x < .3 else -90, (168, 195, 170, 160, 185, 150, 205)[i], expr="laugh", armL=al, armR=ar)
        elif f >= t_out: GO[i].go(a, f, 0, 0, expr=("pained", "tn_cross", "bored", "ip_pout", "skeptical", "tn_down", "bored")[i], armL=al, armR=ar)
        else:
            y0 = (168, 195, 170, 160, 185, 150, 205)[i]; yc = (42, 60, -44, 14, 40, 66, -16)[i]; yy = lerp(y0, yc, ss((f - 580 - 2.2 * i) / 12)); yy = lerp(yy, (4, 8, -8, 0, 4, 12, -6)[i], ls); hop = .10 * abs(math.sin(f * .34 + i * 1.3)) * cheer; a.at(x, y, yy, hop); lk = (1, 1, -1, 1, 1, 1, -1)[i] if f < LENSL else 0
            a.pose(f, pick(f + (i * 3) % 7 * (f < 700), "laugh", (582, "smile"), (606, ("bs_huh", "confused", "skeptical", "bs_huh", "worried", "confused", "bs_huh")[i]), (OPEN + 6, "shock"), (LENSL, ("pained", "skeptical", "bored", "bs_huh", "skeptical", "tn_cross", "bored")[i]), (NOPE, ("pained", "tn_cross", "ip_pout", "skeptical", "tn_down", "ip_pout", "skeptical")[i])), armL=al, armR=ar, look=lk, head_yaw=.42 * math.sin((f - NOPE) * .62) * nop, head_tilt=.05 * math.sin(f * .09 + i), lean=.10 * ls * (i == 0))
        if c:
            show(c, .11 if i != 5 else .10)
            if hold: m = (a.ch.hand_world("L") + a.ch.hand_world("R")) / 2; c.location = m + Matrix.Rotation(a.yaw, 3, "Z") @ V((0, -.055, .035)); c.rotation_euler = (.3, .4, a.yaw)
            else:
                v = f - DROPP - 2 * i; s_ = a.ch.scale; p0 = V((x, y, 0)) + Matrix.Rotation(D2((4, 8, -8, 0, 4, 12, -6)[i]), 3, "Z") @ V((0, -.385, .735)) * s_; z = p0.z - .008 * v * v; g0 = .105; vb = math.sqrt(max(0, (p0.z - g0) / .008))
                if v > vb: w = v - vb; z = g0 + .16 * abs(math.sin(min(w * .34, math.pi * 2))) * math.exp(-w / 9)
                c.location = (p0.x + .010 * v * (1 if x > 0 else -1) * .5, p0.y - .012 * v, z); c.rotation_euler = (.3 + v * .12, .4, 0); show(c, .11 * (1 - ss((f - 838) / 6)))
    # ---------------- tumbleweed, the bottle, the curtain
    tv = f - 848; on(TW, 0 <= tv < 44); xx = -2.1 + .098 * tv; bz = .22 * abs(math.sin(tv * .17)); TW.location = (xx, 2.6 - .012 * tv, .27 + bz); TW.rotation_euler = (0, xx / .27, .1 * math.sin(tv * .2))
    if f < FOLD[4] - 1: K.hide()
    elif f < 877: d = GK.dist(f); p = GK.pos(d); m = min(ss((f - 852) / 4), 1 - ss((f - 873) / 4)); K.walk(f, p.x, p.y, 0, d, m, st=.20, ex=pick(f, "tn_glad", (866, "smile")))
    else:
        s_ = ss((f - STAY + 4) / 5) * (1 - ss((f - 897) / 7)); K.pose(f, 0, .20, 4 * math.sin(f * .08), pick(f, "smile", (STAY - 4, "bs_huh"), (897, "smug")), aL=(lerp(.335, .47, s_), -.10, lerp(.31, .66, s_)), aR=(-lerp(.335, .47, s_), -.10, lerp(.31, .66, s_)), sq=1 + .05 * bump(f, STAY, 6) - .04 * bump(f, 875, 4), tilt=.09 * s_, look=0)
    k = 1 - ss((f - CURT) / 14); CO = [o for q, sk in CUR.o for o in (sk.a.o, sk.b.o)]; [setattr(o, "hide_render", f < CURT) for o in CO]
    if f >= CURT:
        CUR.set(0, f, 1.0)
        for q, sk in CUR.o: sk.o.location = (q * 2.9 * k, 0, 0)
    foc = V((-.8, 1.4, 1.2)) if f < 462 else V((0, 2., 1.)) if f < 512 else V((-.2, -1.9, 1.15)) if f < 578 else V((QX, QY + .3, 1.)) if f < 706 else V((.2, -.4, 1.1)) if f < 800 else V((0, 2.2, .8)) if f < 856 else V((0, .2, .8)); camk(f, KS, 14 if f < 462 or 500 > f or 790 < f < 860 else 10, foc)
run2(anim)
