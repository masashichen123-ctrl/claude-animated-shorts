# The grave: buried, opened, BOOM; then the bomb. 791-1035 "Bury it. Good night. And if somebody pulls the body out - BOOM! But three years later, another man says that's too small. He buries a BOMB on top."
# 791 begins looking down on the closed lid (as scene_studio ends), 1035 ends on the newspaper page that flew into the lens (scene_street begins on it).
import os; os.environ["BLIGHT"] = "grave"
from yard import *; from yard import _em, _hull, _cyl
FULL, SWAP, BOOM, HAT, SMALL, BOMBF, COVER = 802, 816, 874, 902, 959, 1000, 1012
HX = (-.90, .90, .06, .88, .90); GY, CZ0 = .46, -.72; ground("gr", (-16, 16), (-3.8, 12), [HX]); MO = far(0, 1.0, 9., 2.7, -5.2); MI = mists(0)
fence("fe", -9, 9, 6.2, 0); bare("t1", -3.3, 4.0, 1.25, 1); bare("t2", 3.5, 4.4, 1.35, 2, -1)
for i, (x, y, w, h, k, yw, tl, m) in enumerate(((-1.75, 1.75, .28, .80, 2, 8, .05, 1), (1.35, 2.35, .28, .80, 1, -6, -.05, 0), (-.95, 2.95, .26, .74, 0, 0, .04, 3), (2.35, 1.75, .28, .80, 3, -10, .06, 1), (-2.8, 2.5, .28, .80, 0, 10, -.05, 2), (.75, 3.9, .26, .74, 2, 0, .04, 2), (-1.9, 4.6, .26, .74, 1, 0, -.04, 0), (3.4, 3.0, .28, .8, 0, -8, -.05, 3))): stone(f"s{i}", x, y, w, h, k, yw, tl, m)
SXX, SYY, SHH = .02, 1.32, .92; stone("big", SXX, SYY, .36, SHH, 0, 0, 0, 2, .18)
TG = cm("tuft", "#3f8f9a", shade=(.52, .52, .88)); R_ = random.Random(3); tuft("tf", [(R_.uniform(-3.6, 3.6), y, R_.uniform(.8, 1.3)) for y in (-1.4, -1.0, -.7, 1.7, 2.2, 2.8) for _ in range(5)], TG, .18, 2); [bushp(f"bu{i}", p, k, c) for i, (p, k, c) in enumerate((((-2.5, 1.5, 0), .8, "#2a7a88"), ((2.8, 2.3, 0), .95, "#33689a"), ((-.2, 4.9, 0), 1., "#2a7a88")))]
CF = Coffin("cf"); CF.r.location = (0, GY, CZ0); GN = Gun("gn", .95); FT, FF = feet("ft"); FT.rotation_mode = "QUATERNION"; LEG = [Tube(f"leg{i}", 9, .060, cm("trous", "#4a6ae0", shade=(.58, .50, .82)), .009, 16) for i in (0, 1)]
FIL = mound("fil", 1.06, .56, .28, EARTH, 3); FIL2 = mound("fil2", 1.10, .62, .47, EARTH, 6); HEAP = mound("heap", .56, .42, .40, EARTH, 2); HEAP.location = (1.75, 1.05, 0)
CLD = [clods(f"cl{i}", [(0, 0, 0, .060 + .018 * (i % 3)), (.05, 0, .01, .045), (-.04, .02, -.01, .04)], (EARTH, EARTH2)[i % 2], .008) for i in range(14)]
NE = ned("ned"); HT = hatobj("hth", hole=True); HT.rotation_mode = "XYZ"; HW = howell(); BO = Bomb("bo", .30); SH = shovel("sh", 1.); OW = Owl("ow"); BG = Bang("bg", 14); RG = Ring("rg"); PF = puffs("pf", 5, "#c9b8f0"); PS = puffs("ps", 7, "#8f88b8"); PT = puffs("pt", 5, "#b08a78"); ST = stars(8, "st")
PG = Sheet("page", pagetex(), .9, 1.4, 14, 20, ol=.006); FLSH = _em("flsh"); q = plate("flshp", [((.62 if i % 2 else .30) * math.cos(TAU * i / 22), (.62 if i % 2 else .30) * math.sin(TAU * i / 22)) for i in range(22)], -.01, .01, fl("flash", "#ffe45a", 1.2)); q.rotation_euler = (math.pi / 2, 0, 0); A(FLSH, q, .02); q2 = plate("flshq", [((.40 if i % 2 else .20) * math.cos(TAU * i / 22), (.40 if i % 2 else .20) * math.sin(TAU * i / 22)) for i in range(22)], .02, .035, fl("flash2", "#fffbe0", 1.2)); q2.rotation_euler = (math.pi / 2, 0, 0); q2.parent = FLSH
finish_uv()
KC = [(788, (.12, .37, .85), (.12, .46, -.36), 45), (791, (.12, .36, .86), (.12, .46, -.36), 45), (796, (.06, -.85, 1.50), (.05, .46, -.10), 45), (803, (.02, -3.5, 1.45), (.02, .6, .92), 45), (809, (.02, -3.8, 1.40), (.02, .6, 1.7), 45), (815, (-.05, -4.0, 1.35), (-.03, .6, 3.05), 45), (819, (-.30, -4.1, 1.34), (-.30, .6, 2.6), 45), (827, (-.90, -4.0, 1.32), (-.92, .5, .84), 45), (856, (-1.00, -3.6, 1.28), (-1.02, .5, .78), 45), (872, (-.94, -4.0, 1.30), (-.96, .5, .84), 45), (886, (-.92, -4.7, 1.45), (-.92, .5, 1.12), 45), (903, (.10, -4.5, 1.40), (.10, .5, .98), 45), (922, (.68, -4.0, 1.36), (.70, .5, .92), 45), (946, (.92, -3.2, 1.34), (.95, .4, 1.06), 45), (972, (.92, -3.1, 1.34), (.95, .4, 1.04), 45), (986, (.78, -4.0, 1.38), (.80, .4, .88), 45), (1001, (.56, -3.9, 1.36), (.58, .4, .78), 45), (1016, (.62, -3.7, 1.34), (.64, .4, .80), 45), (1036, (.66, -3.4, 1.32), (.68, .4, .92), 45)]
KICKS += [(FULL - 2, .25), (BOOM, 1.35), (BOMBF, .75)]
TUG = [828, 840, 852, 863]
RN = Go([(-1.62, .34), (-2.3, .10), (-4.6, -.1)], 889, 916, .46)
def anim(f):
    C.ARM_L = .31; [show(q, 0) for q in ST]; nopuff(PF, PS, PT); drift(MI, f); cp = campath(f, KC); before = f < SWAP
    MO.location = (cp[0] + (.1 if before else lerp(.1, 3.4, ez(f, 818, 830)) if f < 880 else lerp(3.4, -3.6, ez(f, 878, 888))), 34, lerp(6.5, 15.2, ez(f, 799, 815)) if before else lerp(15.2, 9.6, ez(f, 816, 828))); camk(f, KC, 10, V((0, .4, .3)) if f < 806 else V((0, 30, 8)) if f < 821 else V((-.8, .3, .8)) if f < 890 else V((.8, .3, .9)))
    # ---------------- earth: over the coffin at once, later over the bomb
    u = ez(f, 792, FULL); on(FIL, before and f >= 792); FIL.location = (0, .47, lerp(-1.0, 0, u)); FIL.scale = (1, 1, 1 + .20 * damp(f - FULL, 3, 1.) * (f > FULL)); c = ez(f, COVER, COVER + 15); on(FIL2, f >= COVER); FIL2.location = (0, .47, lerp(-.62, 0, c)); on(HEAP, not before); HEAP.scale = (1, 1, 1 - .25 * c)
    for i, q in enumerate(CLD):
        if f < 806: t = (f - 790.5 - i * .75) / 5.; a = V((-.6 + 1.25 * ((i * 5) % 9) / 8, .22 + .42 * ((i * 7) % 5) / 4, 0)); on(q, 0 < t < 1); q.location = a + V((0, -.1 * (1 - t), lerp(1.0, lerp(-.32, .16, u), t * t))); q.rotation_euler = (t * 4, i, 0)
        elif f >= COVER - 4: g = i % 2; t = (f - (COVER, COVER + 9)[g] - ((i * 5) % 7) * .28) / 9.; on(q, 0 < t < 1); a = V((.80, -.10 + .04 * (i % 3), 1.06 + .04 * ((i * 3) % 4))); b = V((-.45 + .85 * ((i * 5) % 13) / 12, .22 + .10 * (i % 5), .28)); q.location = a.lerp(b, t) + V((0, 0, (1.1 + .22 * ((i * 3) % 5)) * t * (1 - t))); q.rotation_euler = (t * 5, i, 0)
        else: on(q, False)
    if f < 812: puff(PT, f, FULL - 3, (0, .1, .06), .80, .13, 14, .16)
    # ---------------- coffin, feet, gun
    lid = 1.72 * (1 - ez(f, 897, 903)) + .16 * damp(f - 903, 3, 1.) * (f > 903) if not before else 0.; CF.side(max(0, lid)); tg = sum(ez(f, t - 2, t + 3) * (1 - .35 * ez(f, t + 4, t + 9)) for t in TUG) if f < BOOM else 2.6; st = sum(bump(f, t + 2, 6) for t in TUG); fall = ez(f, BOOM + 1, BOOM + 8)
    ank = V((-1.02, .42, .34)) + V((-.10, 0, .115)) * tg; sd = V((-.62, 0, .78)).lerp(V((-.80, 0, .60)), tg / 2.6).normalized(); ank = ank.lerp(V((-.50, GY, -.52)), fall); sd = sd.lerp(V((-1, 0, .05)), fall).normalized(); on(FT, SWAP <= f < 906); track(FT, -sd); FT.location = ank
    for i, k in enumerate(FF): k.rotation_euler = (.18 * math.sin(f * .5 + i * 2) * (1 - fall), (.14 * math.sin(f * .43 + i * 1.7) + .10) * (1 - fall), 0)
    e = ank - sd * .30; b = V((-.30, GY, -.50)).lerp(V((.10, GY, -.52)), fall)
    for i, l in enumerate(LEG): y = (-1, 1)[i] * .080; l.set([e.lerp(b, j / 8) + V((0, y, -.10 * math.sin(math.pi * j / 8) * (1 - fall))) for j in range(9)], SWAP <= f < 906)
    gr = ez(f, 855, 871); gk = bump(f, BOOM + 1, 4); gdn = ez(f, 886, 896); gd = V((-1, 0, .10)).lerp(V((-.50, -.22, .84)), gr).lerp(V((1, 0, 0)), gdn).normalized(); GN.aim(V((.18, GY - .02, -.50)).lerp(V((.02, .34, -.10)), gr).lerp(V((.10, GY, -.52)), gdn) - gd * .10 * gk, gd); GN.h.rotation_euler = (0, -.75 * ez(f, 864, 868) * (1 - ez(f, BOOM - 1, BOOM)), 0); on(GN.r, SWAP <= f < 906)
    if f >= 906: [on(o, False) for o in (FT, GN.r)]
    mth = GN.mouth()
    # ---------------- Ned pulls and pulls; the gun rises; BOOM: hat with a hole, sooty and quick on his feet again
    hurt = f >= BOOM; on(NE.hat, not hurt)
    if before or f > 916: NE.hide()
    elif not hurt:
        lb = -.10 - .12 * st + .08 * ez(f, 866, 870); see = ez(f, 865, 868); px = -1.50 - .05 * tg; NE.at(px, .34, lerp(58, 40, see)).pose(f, pick(f, "ip_sly", (TUG[0] - 1, "ck_strain"), (TUG[0] + 7, "cc_teeth"), (TUG[1] - 1, "ck_strain"), (TUG[1] + 7, "happy"), (TUG[2] - 1, "ck_strain"), (866, "bs_huh"), (870, "pt_scream")), armL=ank + V((0, .085, .035)) + sd * .02, armR=ank + V((0, -.115, .035)) + sd * .02, lean=lb, head_yaw=-.35 + .25 * see, head_tilt=-.05 * st, head_nod=-.05 * st, bob=-.03 * st, legs=((.10, -.12, 0), (-.10, .12, 0)), nb=True)
        NE.hat.location = V(HATP) + V((0, 0, .03 * bump(f, 867, 4)))
    else:
        dz = .30 * math.sin(math.pi * clamp((f - BOOM) / 9)); run = f >= 889
        ex = pick(f, "shock", (BOOM + 7, "ck_dizzy"), (889, "pt_scream"))
        if not run: NE.at(lerp(-1.62, -1.62, 0) - .0, .34, lerp(40, 4, ez(f, BOOM, BOOM + 5)) , dz).pose(f, ex, armL=V((-1.62 + .34, .20, dz + .95)).lerp(V((-1.34, .16, .62)), ez(f, BOOM + 8, BOOM + 13)), armR=V((-1.62 - .34, .20, dz + .95)).lerp(V((-1.90, .16, .62)), ez(f, BOOM + 8, BOOM + 13)), head_tilt=.18 * math.sin((f - BOOM) * .55) * ez(f, BOOM + 6, BOOM + 10), nb=True)
        else: RN.go(NE, f, 4, -90, turn=6, expr=ex, armL=None, armR=None, head_yaw=.35) if False else RN.go(NE, f, 4, -90, turn=6, expr=ex, head_yaw=.35)
        for i, q in enumerate(PS):                             # smoking trousers
            t = ((f - BOOM - 6) - i * 3.2) / 15
            if 0 < t < 1: g = BOOM + 6 + i * 3.2; p = RN.pos(RN.dist(g)); q.location = V((p.x + .10 + .10 * math.sin(i * 2), p.y + .12, .50 + .62 * t)); show(q, .13 * math.sin(math.pi * t ** .6)); q.rotation_euler = (0, i, t)
    # hat
    t = clamp((f - BOOM) / (HAT - BOOM)); h0 = V((-1.55, .30, 1.32)); top = V((SXX, SYY, SHH + .015)); on(HT, hurt); HT.location = h0.lerp(top, ss(t) * .4 + t * .6) + V((0, 0, 4 * 1.35 * t * (1 - t) - .0)); q = 1 - ez(f, HAT - 5, HAT); HT.rotation_euler = (.10 * damp(f - HAT, 4, .9) * (f > HAT), (TAU * 2 * t + .3) * q if t < 1 else .16 * damp(f - HAT, 5, .8), .3 * q)
    if t < 1: HT.rotation_euler.y = -TAU * 2 * (1 - eo(t, 2))
    # the shot
    s_ = f - BOOM; on(FLSH, 0 <= s_ < 4); FLSH.location = mth + gd * .30; k = (1.0, 1.5, 1.2, .6)[int(clamp(s_, 0, 3))]; FLSH.scale = (k,) * 3; FLSH.rotation_euler = (0, .5 * s_, 0)
    if s_ >= 0: BG.set(f, BOOM - .5, tuple(V((-.15, .22, .55))), .62, 16, .44)
    else: BG.set(-99, 0, O_)
    v = clamp(s_ / 26); RG.set(tuple(V((-.42, .10, 1.0)) + V((-.25, -.10, 1.15)) * eo(v, 2)) if 0 < s_ < 26 else None, V((-.35, -.75, .55)), lerp(.16, .52, eo(v, 2)), .085 * (1 - ss((v - .35) / .65)) + .001, f * .1)
    burst(ST, f, BOOM, V((-.30, -.05, 1.15)), .45, .95, .085, 13)
    for g, x, y in ((TUG[0], -1.6, .1), (TUG[1], -1.65, .1), (TUG[2], -1.7, .1), (892, -1.75, .2), (BOMBF, 0, .05)):
        if g < f < g + 14 and not before: puff(PF, f, g, (x, y, .03), .55 if g == BOMBF else .22, .13 if g == BOMBF else .08, 13, .16)
    # ---------------- owl on the neighbour's stone
    jp = bump(f, BOOM + 4, 7); dk = ez(f, 915, 922); OW.pose(f, (1.35, 2.34 + .34 * ez(f, 914, 918), .795 + .25 * jp + .20 * math.sin(math.pi * dk) - .75 * ez(f, 917, 926)), -8, (-.7 * ez(f, 830, 836) * (1 - ez(f, 893, 899)) + .5 * ez(f, 918, 924) * (1 - ez(f, 1002, 1006))), (-.4 if 826 < f < 895 else .3 if f > 915 else 0, .1), 1. if 800 < f < 812 else 0, 1 + .15 * jp)
    # ---------------- the second man
    if f < 892: HW.hide(); BO.r.location = (40, 0, 0); SH.location = (1.72, 1.02, .60); hold(SH, V((1.80, 1.02, .72)), V((.14, .05, 1)))
    else:
        d = GOH.dist(f); yw = -24 if f < 973 else lerp(-24, 62, ez(f, 973, 978)) if f < 980 else lerp(62, -66, ez(f, 981, 989)) if f < 1003 else lerp(-66, -22, ez(f, 1003, 1009)); hx, hy = 1.28, .28; wv = ez(f, 922, 930) * (1 - ez(f, 973, 977)); pn = ez(f, SMALL - 4, SMALL) * (1 - ez(f, 973, 977)); W = lambda a, b, c: V((hx + a, hy + b, c))
        aL, aR = W(.20, -.12, .56), W(-.20, -.12, .56); ln_ = .05 * bump(f, 940, 14); by = 0
        # points at the grave, then shows how small
        pt_ = V((hx - .36, hy - .12, .66 + .03 * math.sin(f * .5))); aR = aR.lerp(pt_, wv).lerp(W(-.075, -.33, .98), pn); aL = aL.lerp(W(.22, -.20, .66), wv).lerp(W(.02, -.33, .98 - .025 * math.sin(f * .6)), pn)
        # bomb: waits outside the picture, is hugged, swung round and let go over the grave
        b0 = V((2.12, .10, .30)); g1 = ez(f, 975, 980); lf = ez(f, 980, 986); rd = ez(f, 981, 989); an = D2(yw); fr_ = V((math.sin(an), -math.cos(an), 0)); hug = V((hx, hy, 0)) + fr_ * .50 + V((0, 0, .30 + .52 * lf)); rl = 993; tt = clamp((f - rl) / (BOMBF - rl)); bp = b0.lerp(hug, ez(f, 978, 982)) if f < rl else None
        if bp is None: a0 = V((hx, hy, .82)) + V((math.sin(D2(-66)), -math.cos(D2(-66)), 0)) * .50; bp = a0.lerp(V((0, .46, .0)), tt) + V((0, 0, .95 * tt * (1 - tt))) + V((0, 0, .05 * abs(damp(f - BOMBF, 3, .8)) * (f > BOMBF)))
        BO.r.location = bp; BO.r.rotation_quaternion = Quaternion((0, 1, 0), -.35 * math.sin(math.pi * tt)); BO.press(.0)
        if 975 < f < rl + 3: side = V((fr_.y, -fr_.x, 0)) * -1; hh = ez(f, 976, 980) * (1 - ez(f, rl, rl + 3)); aL = aL.lerp(bp + side * -.0 + V((math.cos(an), math.sin(an), 0)) * .29 + V((0, 0, -.08)), hh); aR = aR.lerp(bp - V((math.cos(an), math.sin(an), 0)) * .29 + V((0, 0, -.08)), hh); ln_ = .22 * (1 - lf) * hh - .10 * lf * hh; by = -.10 * hh * (1 - lf)
        # shovel: two good loads, then he leans on it
        sg = ez(f, 1004, 1009); sw = [ez(f, t - 4, t + 1) * (1 - ez(f, t + 2, t + 6)) for t in (COVER, COVER + 9)]; sm = max(sw); rest = ez(f, COVER + 13, COVER + 17); sp = V((1.72, 1.02, .72)).lerp(W(.10, -.36, .66), sg); sdv = V((.14, .05, 1)).lerp(V((.80, .25, .62)), sg).lerp(V((.80, -.05, -.34)), sm).lerp(V((-.05, .10, 1)), rest); sp = sp.lerp(W(-.02, -.38, .84), sm).lerp(W(.18, -.30, .50), rest); hold(SH, sp, sdv); un = SH.rotation_quaternion @ V((0, 0, 1))
        if f >= 1004: gg = ez(f, 1005, 1009); aL = aL.lerp(sp + un * .26, gg); aR = aR.lerp((sp - un * .06).lerp(W(-.24, -.14, .60), rest), gg)
        k_ = dict(expr=pick(f, "smile", (921, "bs_huh"), (936, "skeptical"), (SMALL - 1, "tn_cross"), (973, "ip_sly"), (988, "cc_teeth"), (BOMBF - 1, "dl_joy"), (COVER - 2, "cc_whistle"), (COVER + 15, "smug")), head_yaw=(-.10 * wv + .10 * pn), head_nod=.12 * wv * (1 - pn) + .05 * math.sin(f * .2) * pn, head_tilt=.08 * pn + .05 * math.sin(f * .12))
        if f < 920: GOH.go(HW, f, -70, -24, **k_)
        else: HW.at(hx, hy, yw).pose(f, k_.pop("expr"), armL=aL, armR=aR, lean=ln_, bob=by + .012 * sm, **k_)
        if f < 1004: hold(SH, V((1.72, 1.02, .72)), V((.14, .05, 1)))
    # ---------------- the newspaper sails into the lens
    on_ = f >= 1016
    if on_:
        bpy.context.view_layer.update(); q = cam_quad(.62, cp[6]); w_ = ez(f, 1022, 1034.5); t = lin(f, 1016, 1034); c0 = V((lerp(-1.7, .45, t), lerp(1.1, -1.5, t), 2.02 - .45 * t + .16 * math.sin(t * 7))); a = 2.6 * (1 - t) ** 1.2; ax, az = V((math.cos(a), .35 * math.sin(a), .3 * math.sin(a * 1.3))), V((.25 * math.sin(a * 1.1), .5 * math.sin(a * .9), 1)).normalized()
        def fn(u, v):
            wv_ = .10 * math.sin(u * 4 + f * .55) * (1 - w_); p = c0 + ax * ((u - .5) * .60) - az * ((v - .5) * .93) + V((0, -wv_, 0)); return p.lerp(q(.5 + (u - .5) * (900 / 1400) / (9 / 16), v, lerp(1., 1.05, w_)), w_)
        PG.shape(fn)
    else: PG.shape(None, False)
GOH = Go([(2.75, .62), (2.0, .40), (1.28, .28)], 892, 920, .33)
run2(anim)
