# 640-798. Years later on the seaside boardwalk: grown Frank sells his ice pops from a cart; he mashes his name badge and an icicle together and out comes the ice pop.
import os, sys; os.environ["BLIGHT"] = "day"
from ikit import *; from ikit import _em, _hull, _cyl, _hx
def n_(o, k=.012): _hull(o, k, taper=0); return o
# ---------------- boardwalk, sea, sky
FL = T.toon("pi_floor", "#ffffff", tex=P.planks("pi_floorp", "#f0b878", "#a8683e", 7, joints=True, size=1024, seed=11), shadow=(.62, .50, .80)); f_ = T.box("floor", (12, 7.6, .1), (0, -1.9, -.05), FL); T.uv_box(f_, 1.7); WH = T.toon("pi_white", "#fff4e2", shadow=(.68, .64, .88)); TQ = T.toon("pi_tq", "#ff6a4d", shadow=(.60, .46, .74))
YB = 1.78; box("pedge", 12, .12, .16, (0, 1.90, -.08), TQ, .012, c=W); box("ptop", 12, .20, .075, (0, YB, .80), TQ, .016, c=W); box("plow", 12, .08, .07, (0, YB, .22), WH, .01, c=W); box("pmid", 12, .07, .06, (0, YB, .51), WH, .01, c=W)
for i in range(-4, 5): box(f"pp{i}", .15, .15, .90, (i * 1.18 + .55, YB, .44), WH, .018, c=W); k = T.ell(f"ppk{i}", (.085,) * 3, (i * 1.18 + .55, YB, .93), TQ, c="noline", seg=20, rings=12); n_(k, .009)
def sea(d, S):
    r = random.Random(3); w, h = S; d.rectangle((0, 0, w, h), fill="#1f9fd8")
    for i in range(130): x, y, l = r.randint(-60, w), r.randint(0, h), r.randint(50, 170); c = r.choice(("#4fc4ee", "#4fc4ee", "#167fbe", "#d8f6ff")); d.arc((x, y, x + l, y + 22), 200, 340, fill=c, width=7)
SE = T.toon("pi_sea", "#ffffff", tex=tex("pi_sea", (1024, 1024), sea), shadow=(.6, .6, .85), ao=False); s_ = T.box("sea", (90, 60, .1), (0, 32, -1.4), SE); T.uv_box(s_, 5.5); sky = backdrop("pi_sky", lambda d, S: (grad(d, S, ((0, "#fff0c8"), (.20, "#ffe2b8"), (.34, "#9fe0f4"), (.60, "#38a8ee"), (1, "#1c6fdc"))), puffy(d, S, ((.36, .52, 1.0), (.62, .40, 1.35), (.46, .28, .8), (.82, .54, 1.), (.18, .34, 1.1)), ("#9ed0f4", "#ffffff"))), 58, 84, -16)
# the far beach with tents and the big wheel stands on a pier of its own
box("dock", 40, 9, .5, (0, 16.5, -.55), T.toon("pi_sand", "#ffd98a", shadow=(.66, .56, .80)), .02, c="noline"); n_(bpy.data.objects["dock"], .03)
for i in range(-9, 10): n_(rod(f"dk{i}", V((i * 2.1, 12.2, -2)), V((i * 2.1, 12.2, -.5)), .13, T.toon("pi_pole", "#8a5a48", shadow=(.55, .5, .78)), c="noline"), .025)
FW = _em("wheel"); FC = V((-3.3, 17.0, 5.0)); FW.location = FC; RD = T.toon("pi_red", "#ff4f5e", shadow=(.62, .46, .76)); YL = T.toon("pi_yel", "#ffd23f", shadow=(.70, .54, .72))
for y in (-.35, .35): o = torus(f"fwr{y}", 3.3, .085, (0, y, 0), X90, RD, c="noline", seg=72, rs=8); A(FW, o, .03); o = torus(f"fwi{y}", 1.5, .06, (0, y, 0), X90, YL, c="noline", seg=48, rs=8); A(FW, o, .025)
for i in range(8): a = TAU * i / 8; A(FW, rod(f"fws{i}", V((.2 * math.cos(a), -.35, .2 * math.sin(a))), V((3.25 * math.cos(a), -.35, 3.25 * math.sin(a))), .055, WH, c="noline"), .025)
A(FW, _cyl("fwh", .34, .9, (0, 0, 0), YL, X90), .03); GO = []
for i in range(8):
    g = _em(f"gon{i}"); c = T.toon(f"pi_g{i % 4}", ("#ffb52e", "#3fc8a8", "#a86af0", "#ff7ab0")[i % 4], shadow=(.62, .54, .80)); A(g, lathe(f"gob{i}", [(0, -.62), (.30, -.60), (.44, -.40), (.44, -.28), (0, -.28)], c, "noline", 20), .025); A(g, lathe(f"gor{i}", [(.50, .06), (.10, .22), (0, .24), (0, .06)], c, "noline", 20), .025); A(g, rod(f"gop{i}", V((0, 0, -.3)), V((0, 0, .1)), .05, WH, c="noline"), .02); GO.append(g)
for s in (-1, 1): n_(rod(f"fl{s}", FC + V((s * 2.0, -.62, -5.3)), FC + V((0, -.62, 0)), .12, T.toon("pi_leg", "#2f8fe0", shadow=(.54, .54, .82)), c="noline"), .03)
for i, (x, y, r, h, m) in enumerate(((1.7, 15, 1.35, 1.5, 1), (4.4, 14.6, 1.15, 1.3, 2), (7.2, 15.4, 1.4, 1.6, 0), (-8.6, 15, 1.3, 1.5, 2))):
    e = _em(f"tent{i}"); e.location = (x, y, -.3); c = T.toon(f"pi_t{m}", ("#ff5a6e", "#2fa8e8", "#ffb52e")[m], shadow=(.62, .52, .78)); o = lathe(f"tn{i}", [(r * .94, 0), (r * .94, 1.55), (r * 1.10, 1.45), (r * 1.10, 1.62), (r * .30, 1.62 + h * .75), (0, 1.62 + h)], c, "noline", 48); o.data.materials.append(WH)
    for p in o.data.polygons: p.material_index = int(math.floor((math.atan2(p.center.y, p.center.x) / TAU + 1) * 12 + .001) % 2)
    A(e, o, .03); A(e, rod(f"tnp{i}", V((0, 0, 1.6 + h)), V((0, 0, 2.3 + h)), .035, WH, c="noline"), .02); bm = bmesh.new(); bm.faces.new([bm.verts.new(q) for q in ((.03, 0, 2.28 + h), (.62, 0, 2.10 + h), (.03, 0, 1.92 + h))]); q = T.mesh_obj(f"tnf{i}", bm, YL, "noline", smooth=False); bmesh.ops; q.parent = e
# two lamp posts with bunting between them
BP = []
for s in (-1, 1): e = _em(f"lp{s}"); e.location = (s * 1.62, 1.45, 0); A(e, lathe(f"lpb{s}", [(0, 0), (.10, 0), (.10, .10), (.05, .16), (.036, .30), (.030, 2.62), (0, 2.62)], TQ, "noline", 24), .010); A(e, T.ell(f"lpg{s}", (.12, .12, .13), (0, 0, 2.74), T.toon("pi_glob", "#fff3b8", shadow=(.80, .72, .80)), c="noline"), .010); A(e, T.ell(f"lpk{s}", (.05, .05, .04), (0, 0, 2.88), TQ, c="noline"), .007)
for i in range(11):
    u0, u1 = i / 11, (i + 1) / 11; q = lambda u: V((lerp(-1.60, 1.60, u), 1.38, 2.50 - .42 * (1 - (2 * u - 1) ** 2))); a, b = q(u0 + .008), q(u1 - .008); c = (a + b) / 2 + V((0, 0, -.27)); bm = bmesh.new(); A_ = [[bm.verts.new(p + V((0, y, 0))) for p in (a, b, c)] for y in (-.008, .008)]; bm.faces.new(A_[0]); bm.faces.new(A_[1][::-1]); [bm.faces.new((A_[0][k], A_[1][k], A_[1][(k + 1) % 3], A_[0][(k + 1) % 3])) for k in range(3)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"bt{i}", bm, T.toon(f"pi_b{i % 4}", ("#ffd23f", "#ff5a8a", "#3fc8ff", "#8ae05a")[i % 4], shadow=(.66, .56, .80)), "noline", smooth=False); n_(o, .007); n_(rod(f"btr{i}", q(u0), q(u1), .009, IRONP, c="noline"), .002)
# ---------------- the cart
CRT = _em("cart"); CB = soft("pi_cb", "#28b8d8", shade=(.54, .52, .82), lo=0., hi=1.25, gloss=.3); CW = soft("pi_cw", "#fff2da", shade=(.70, .62, .84), lo=0., hi=1.2); CR = soft("pi_cr", "#ff4a5a", shade=(.62, .46, .74), lo=0., hi=1.25, gloss=.3); CT = .80
A(CRT, box("cb1", 1.02, .52, .46, (0, 0, .50), CB, .04), .011); A(CRT, box("cb2", 1.10, .60, .055, (0, 0, .765), CW, .016), .009); A(CRT, box("cb3", 1.06, .56, .05, (0, 0, .275), CR, .012), .007)
def sign(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff2c8")
    for i, c in enumerate(("#ff3d66", "#ff9a2e", "#5fd04a", "#3aa0ff", "#a45cf0")):
        x = w * (.12 + .19 * i); d.rounded_rectangle((x - 9, h * .60, x + 9, h * .94), 8, fill="#d79a5a", outline="#2a1a3c", width=5); d.rounded_rectangle((x - 38, h * .10, x + 38, h * .68), 32, fill=c, outline="#2a1a3c", width=7); d.line((x - 16, h * .24, x - 16, h * .50), fill="#ffffff", width=9)
A(CRT, box("cs0", .84, .02, .31, (0, -.262, .52), CR, .008), .006); picture("csg", tex("pi_sign", (900, 310), sign), .78, .265, (0, -.279, .52), CRT); WHL = []
for s in (-1, 1):
    w = _em(f"cw{s}"); w.parent = CRT; w.location = (s * .34, -.335, .215); WHL.append(w); A(w, torus(f"cwt{s}", .185, .026, (0, 0, 0), X90, CR, c="noline", seg=40, rs=10), .008); A(w, _cyl(f"cwh{s}", .05, .06, (0, 0, 0), YL, X90), .006)
    for i in range(8): a = TAU * i / 8; A(w, rod(f"cws{s}{i}", V((.04 * math.cos(a), 0, .04 * math.sin(a))), V((.175 * math.cos(a), 0, .175 * math.sin(a))), .012, CW, c="noline"), .004)
A(CRT, rod("cpl", V((-.44, .20, .78)), V((-.44, .20, 2.12)), .020, CW, c="noline"), .007); UM = _em("um"); UM.parent = CRT; UM.location = (-.10, .16, 1.86); UM.rotation_euler = (.02, .06, 0); stripe_roof("umb", .86, .34, UM, .78, 12); A(UM, T.ell("umk", (.04,) * 3, (0, 0, .36), GLD, c="noline"), .007)
A(CRT, rod("cpl2", V((-.44, .20, 2.08)), V((-.12, .165, 2.14)), .016, CW, c="noline"), .005); RK = _em("rack"); RK.parent = CRT; RK.location = (-.30, -.10, .795); A(RK, box("rkb", .40, .13, .06, (0, 0, .03), sf("rackw", "#d9904a"), .012), .007); RP = []
for i, c in enumerate(("orange", "lime", "blue", "grape")): q = Pop(f"rp{i}", r=.036, h=.105, sl=.05, flav=c, glints=2, bub=0, ol=.0055); q.root.parent = RK; q.put((-.145 + .097 * i, 0, .215), (0, math.pi, 0)); RP.append(q)
JAR = _em("jar"); JAR.parent = CRT; JAR.location = (.40, -.14, .795); A(JAR, lathe("jr", [(0, 0), (.055, 0), (.062, .02), (.062, .10), (.050, .115), (.054, .125), (0, .125)], soft("pi_jar", "#ffd23f", shade=(.72, .56, .74), lo=0., hi=1.2, gloss=.5), "noline", 28), .006)
def coin(n): e = _em(n); A(e, _cyl(n + "a", .030, .010, (0, 0, 0), GOLD, X90), .005); return e
CN = [coin(f"cn{i}") for i in range(2)]
# ---------------- people
F_B = frankbig(); G1 = Kid(Char("g1", shirt="#ff5a8a", hair="#ffb03a", hair_style="none", scale=.78), 11); hairdo(G1.ch, "#ffb03a"); bunches(G1.ch, "#ffb03a"); bow(G1.ch, "#3aa0ff"); G2 = Kid(Char("g2", shirt="#5fc84a", hair="#3a2a4a", scale=.80), 14); G3 = Kid(Char("g3", shirt="#8a5cf0", hair="#8a4a2a", hair_style="none", moustache=True), 17); hairdo(G3.ch, "#8a4a2a"); bowler(G3.ch, "#4a3a72", "#ffd23f")
P0 = Pop("pp0", r=.100, h=.235, sl=.17, glints=8, bub=9); PC = Pop("ppc", r=.060, h=.155, sl=.10, glints=5, bub=6); PO_ = Pop("ppo", r=.060, h=.155, sl=.10, flav="orange", glints=5, bub=6)
BDG = disc("bdg", .115, .022, tex("pi_face", (512, 512), portrait), GLD); ICI = icicle("ici", .050, .30, .008); ST = stars(9); SQ = _em("sq"); A(SQ, blob("sqb", (.095, .085, .085), (0, 0, 0), soft("pi_sq", "#ffe9a0", shade=(.7, .6, .85), lo=0., hi=1.2), "noline", 5), .010); PF = Mist("pf", 7, "#ffffff"); TG = Tongue(); MI = [spark(f"gl{i}") for i in range(7)]
def gull(n):
    e = _em(n); A(e, T.ell(n + "b", (.20, .07, .07), (0, 0, 0), CW, c="noline"), .012); L = []
    for s in (-1, 1): w = _em(f"{n}w{s}"); w.parent = e; A(w, T.ell(f"{n}q{s}", (.09, .22, .016), (0, s * .20, 0), CW, c="noline"), .012); L.append((w, s))
    A(e, T.ell(n + "k", (.04, .02, .02), (.21, 0, 0), YL, c="noline"), .008); return e, L
GU = [gull("gu0"), gull("gu1")]
finish_uv(); tinted(())
KICKS += [(746, 1.), (774, .7)]
FX, FY = -.02, .42
def give(f, t, pop, src, dst):
    pass
def anim(f):
    AMB.default_value = (1, 1, 1, 1); ICEA.default_value = (1, 1, 1, 1); light((-.60, .34, -.66), 1., "#fff2dc"); [hide(o) for o in (*ST, *CN, SQ, *MI)]; PF.off(); TG.hide()
    a0 = f * .011
    FW.rotation_euler = (0, a0, 0); [setattr(g, "location", FC + V((3.3 * math.cos(TAU * i / 8 - a0), 0, 3.3 * math.sin(TAU * i / 8 - a0)))) for i, g in enumerate(GO)]; UM.rotation_euler = (.02, .06 + .010 * math.sin(f * .07), 0)
    for i, (e, L) in enumerate(GU): u = (f - 640) / 160; e.location = (lerp(-2.6, 3.4, u) + i * .9, 6.5 + i, 3.55 + .4 * i + .12 * math.sin(f * .08 + i)); [setattr(w, "rotation_euler", (s * (.25 + .45 * math.sin(f * .45 + i)), 0, 0)) for w, s in L]
    # ---- Frank
    K = F_B; K.at(FX, FY, 0); rl, rr = K.W((.17, -.05, .56)), K.W((-.17, -.05, .56)); AL, AR = V((.30, .10, CT + .02)), V((-.12, .12, CT + .02)); LC, RC = V(AL), V(AR); ex, hy, ht, hn, le, sq, yaw = "happy", 0., 0., 0., .02, 1., 0.
    show(P0.root, 0); P0.put((0, 0, -9)); hl = lambda c, p, d, k=1.: c.hold(p, d, k, .55, (0, -1, 0))
    M1 = V((.45, -.04, 1.00)); M2 = V((.50, -.02, 1.00)); bp, bs, br = V((-.075, FY - .155, .80)), .42, 0.; ip, ir, iv = V((.2, .3, .5)), 0., 0
    yaw = lerp(24, 0, ss((f - 650) / 8))
    if f < 660:                                 # the same lick, the same cap: only the moustache is new
        lk = .5 - .5 * math.cos((f - 640) * TAU / 14); out = 1 - ss((f - 648) / 3); K.at(FX, FY, yaw); g = V((.165, .06, .885)).lerp(V((.29, .02, .94)), ss((f - 650) / 7)); AR = g; hl(P0, g, V((.20, -.10, 1))); AL = LC; ex = "ip_lick" if f < 650 else "dl_joy"; hy = -.30 * (1 - ss((f - 650) / 6)); ht = -.06 * lk
    elif f < 694:                               # sells: one for the girl, one for the boy
        t0 = 660 if f < 677 else 677; pc = PC if f < 677 else PO_; w = f - t0; tk, gv, bk = ss(w / 3.5), ss((w - 2.5) / 5), ss((w - 9.5) / 4); gp = V((.29, .02, .94)) if t0 == 660 else V((.24, .04, .98)); AR = (V((.29, .02, .94)) if t0 == 660 else RC).lerp(gp, tk).lerp(M1 + V((-.02, .045, -.005)), gv).lerp(RC, bk); AL = LC; ex = "dl_joy" if w < 10 else "happy"; hy = .42 * gv * (1 - bk * .5); le = .02 + .20 * gv * (1 - bk); yaw = 22 * gv * (1 - bk)
        if t0 == 660: hl(P0, V((.29, .02, .94)).lerp(V((.16, .30, .66)), ss(w / 3)), V((.20, -.10, 1))) if w < 3 else None
    else:                                       # his own badge + an icicle, mashed
        tk = ss((f - 695) / 4); up = ss((f - 700) / 7); wd = ss((f - 737) / 5); cl = ss((f - 742) / 4); kn = f >= 746; op = ss((f - 767) / 6)
        LB, RB = V((-.30, .02, 1.16)), V((.30, .02, 1.16)); C = V((-.0, -.05, .955)); ex = "smile" if f < 704 else "grin" if f < 722 else "ip_sly" if f < 740 else "ck_strain" if f < 764 else "gr_awe" if f < 770 else "dl_joy"
        AR = RC.lerp(bp + V((-.03, -.03, 0)), tk); 
        if f >= 699: bp = V((-.075, FY - .155, .80)).lerp(LB, up); bs = lerp(.42, 1., up); br = .25 * math.sin(up * math.pi); AR = bp + V((-.05 - .06 * up, .0, -.02))
        ic = ss((f - 718) / 4); iu = ss((f - 723) / 7); AL = LC.lerp(V((.26, .30, .88)), ic)
        if f >= 722: iv = 1; ih = V((.26, .30, .88)).lerp(RB, iu); ip = ih + V((0, -.02, .10)); ir = .10 * math.sin(f * .4) * (1 - wd); AL = ih
        hy = -.28 * up * (1 - ic) + .30 * iu * (1 - wd); ht = .06 * math.sin((f - 700) * .16) * (1 - wd)
        if f >= 737:
            wl, wr = LB + V((-.12, .02, .06)), RB + V((.12, .02, .06)); bp = LB.lerp(wl, wd).lerp(C + V((-.05, 0, .0)), cl); q = RB.lerp(wr, wd).lerp(C + V((.05, 0, 0)), cl); AR = bp + V((-.11, 0, -.02)); AL = q; ip = q + V((0, -.02, .10)); sq = 1 + .05 * wd * (1 - cl) - .10 * bump(f, 747, 3); hn = .03 * cl
        if kn:                                  # kneads the lump
            iv = 0; bs = 0; j = f - 746; a = j * .95; s_ = 1 - op; SQ.location = C; wz = .22 * math.sin(a); k = ss(j / 2) * (1 - ss((f - 770) / 2)); SQ.scale = (max(1e-4, k * (1 + wz)), max(1e-4, k), max(1e-4, k * (1 - wz))); SQ.rotation_euler = (0, a * .3, 0); hw = .085 * (1 + wz); AR = C + V((-hw - .015, -.01, .035 * math.sin(a * .5))); AL = C + V((hw + .015, -.01, -.035 * math.sin(a * .5))); ht = .07 * math.sin(a * .5) * s_; hn = .03 * s_; hy = 0
            for i in range(7):
                u = (f - 747 - i * 3.1) / 9; an = .35 + i * 2.4
                if 0 < u < 1 and f < 772: PF.puff(i, C + V((.17 * math.cos(an) * (1 + .6 * u), -.05, .04 + .10 * abs(math.sin(an)) * u - .04)), .030 + .030 * u, .75 * (1 - u))
            [burst(q_, f, 746, C + V((0, -.08, .02)), .24, .44, .045, 11, a_, a_ + .62) for q_, a_ in ((ST[:4], .0), (ST[4:], math.pi - .62))]
            if f >= 770:
                hi = V((.33, .02, 1.12)); g = C.lerp(hi, eo((f - 770) / 6, 3)); tw = .10 * math.sin((f - 776) * .28) * ss((f - 776) / 4); hl(P0, g, V((.12 + tw, -.05, 1)), eo((f - 769.5) / 4, 2)); AL = g; AR = AR.lerp(K.W((-.33, -.16, 1.16)), ss((f - 772) / 5)); sq = 1 + .07 * bump(f, 775, 5); ht = -.08 * op; hy = .10 * op
                for i, o in enumerate(MI): u = ((f - 774 - i * 3) % 20) / 20; an = i * .9; o.location = V((.38, -.12, 1.32)) + V((.19 * math.cos(an), 0, .20 * math.sin(an))); o.rotation_euler = (0, .3 * u, 0); show(o, .038 * math.sin(math.pi * u) if f >= 774 + i * 3 and math.cos(an) > -.35 else 0)
    K.cap.location = (0, 0, .020); K.cap.rotation_euler = (-.12, 0, 0)      # cap pushed back a little: the eyes stay free
    if f >= 660: K.at(FX, FY, yaw)
    K.pose(f, ex, armL=AL, armR=AR, head_yaw=hy, head_tilt=ht, head_nod=hn, lean=le, squash=sq, nb=0 if ex in ("ip_lick", "ck_strain", "gr_awe", "dl_joy") else None)
    if f < 652 and out > .03:                   # the tongue, once the head is where it belongs
        bpy.context.view_layer.update(); m = mouth(K, .04, .36); c = V(P0.root.matrix_basis @ V((0, 0, .15))); sd = (m - c); ax = V((.20, -.10, 1)).normalized(); sd = (sd - ax * sd.dot(ax)).normalized(); t = c + sd * .088 + ax * lerp(-.03, .06, lk); TG.set(m - (t - m).normalized() * .03, m.lerp(t, max(.05, out)), .032)
    BDG.location = bp; BDG.scale = (max(1e-4, bs),) * 3; BDG.rotation_euler = (0, br, .10 * math.sin(f * .2) * (bs > .9)); ICI.location = ip; ICI.scale = (max(1e-4, iv),) * 3; ICI.rotation_euler = (0, ir, 0)
    # ---- girl: takes the first one, skips off to the left in front of the cart
    hop = lambda s, n=.35: abs(math.sin(f * n + s)); q1, q2 = V((.74, -.06, 0)), V((1.02, .30, 0)); q3 = V((1.34, .62, 0)); cheer = ss((f - 774) / 3)
    PC.put((0, 0, -9)); PO_.put((0, 0, -9))
    if f < 673:
        G1.at(q1.x, q1.y, -72); rch = ss((f - 663) / 4); hd = G1.W((.20, -.20, .62)).lerp(M1 + V((.03, -.02, -.02)), rch); G1.pose(f, "ck_awe" if f < 668 else "dl_joy", armR=hd, armL=G1.W((.20, -.24, .74)), bob=.03 * hop(0, .5) * (f < 663), head_yaw=.30, head_nod=-.10, nb=0 if f > 666 else None)
        bpy.context.view_layer.update(); g = F_B.ch.hand_world("R").lerp(G1.ch.hand_world("R"), ss((f - 667) / 4)) + V((0, -.012, 0))      # from hand to hand
        if f >= 660: hl(PC, g, V((.05, -.05, 1)), ss((f - 660) / 2)) 
    else:
        wk = ss((f - 673) / 3) * (1 - ss((f - 716) / 4)); u = max(0, min(1, (f - 674) / 44)); u = u * .75 + ss(u) * .25; way = lambda u: V((lerp(q1.x, -.62, u), -.06 - .54 * ss(u / .28) + .16 * ss((u - .7) / .3), 0)); pth = way(u); d = sum((way(u * (i + 1) / 24) - way(u * i / 24)).length for i in range(24))
        yaw = lerp(-72, -40, bump(f, 678, 6)) - 14 * ss((f - 676) / 6) + 250 * ss((f - 712) / 10) * 0 + 196 * ss((f - 711) / 9); r_ = hop(1); G1.at(pth.x, pth.y, yaw); hd = G1.W((-.08, -.27, 1.00)).lerp(G1.W((-.10, -.30, .72)), ss((f - 681) / 5)); stride(G1, f, pth.x, pth.y, yaw, d, wk, expr="ip_lick" if False else "dl_joy" if f < 700 else "happy" if f < 746 else "shock" if f < 760 else "ck_awe" if f < 774 else "dl_joy", st=.32, armR=hd, armL=G1.W((.20, -.05, .56)).lerp(G1.W((.26, -.10, 1.25)), cheer), head_yaw=.45 * wk + .45 * ss((f - 716) / 6), head_nod=-.10 * ss((f - 740) / 6), nb=0 if f > 746 else None); hl(PC, hd, V((-.08, -.12, 1)))
    # ---- boy: steps up, takes the second, stays and watches
    st = ss((f - 674) / 8); p = q2.lerp(q1 + V((.02, .02, 0)), st); d = st * .46; rch = ss((f - 680) / 4); G2.at(p.x, p.y, -72); hd = G2.W((-.20, -.20, .62)).lerp(M1 + V((.03, -.02, -.02)), rch).lerp(G2.W((-.08, -.30, .72)), ss((f - 687) / 5)); lkk = ss((f - 696) / 5) * (1 - ss((f - 740) / 5)); jy = .05 * hop(0, .45) * cheer
    G2.at(p.x, p.y, -72, jy); G2.pose(f, "rm_adore" if f < 684 else "dl_joy" if f < 694 else "happy" if f < 746 else "shock" if f < 760 else "ck_awe" if f < 774 else "dl_joy", armR=hd, armL=G2.W((.18, -.06, .56)).lerp(G2.W((.26, -.12, 1.25)), cheer), legs=[tuple(V((.085, 0, 0)).lerp(V(walk_feet(d / .5, .3, .085)[0]), bump(f, 678, 5))), tuple(V((-.085, 0, 0)).lerp(V(walk_feet(d / .5, .3, .085)[1]), bump(f, 678, 5)))], head_yaw=.25, head_nod=-.10, head_tilt=.08 * math.sin(f * .2), nb=None)
    bpy.context.view_layer.update()
    if 677 <= f: hl(PO_, F_B.ch.hand_world("R").lerp(G2.ch.hand_world("R"), ss((f - 684) / 4)) + V((0, -.012, 0)), V((-.03, -.08, 1)), ss((f - 677) / 2))
    # ---- man with the bowler
    st = ss((f - 680) / 12); p = q3.lerp(q2 + V((.16, .12, 0)), st); jy = .04 * hop(2, .40) * cheer; stride(G3, f, p.x, p.y, -66, st * .33, bump(f, 686, 7), expr="smile" if f < 700 else "skeptical" if f < 746 else "shock" if f < 762 else "happy" if f < 774 else "dl_joy", z=jy, head_yaw=.20, armR=G3.W((-.18, -.10, .60)).lerp(G3.W((-.24, -.10, 1.28)), cheer), nb=None)
    # ---- coins fly into the jar
    for i, t in enumerate((669, 686)):
        u = (f - t) / 10
        if 0 < u < 1: a = V((.62, -.10, .92)); b = V((.40, -.14, .93)); CN[i].location = a.lerp(b, u) + V((0, -.05, .55 * u * (1 - u) * 1.6)); show(CN[i], 1); CN[i].rotation_euler = (0, 0, u * 14)
    JAR.scale = (1, 1, 1 + .10 * bump(f, 680, 3) + .10 * bump(f, 697, 3))
    cams(f, [(640, 0, 664, (.30, -1.44, 1.22), (.11, .30, 1.10), 42, (.18, -2.10, 1.36), (.12, .20, 1.06), 42, .4, 5, lambda: V((0, .2, 1.1)), 0), (656, 22, 716, (.10, -3.30, 1.70), (.20, .1, .97), 42, (-.10, -2.95, 1.66), (.02, .1, 1.00), 42, 0, 5, lambda: V((0, .1, 1.)), 0),
             (706, 30, 762, (-.06, -2.05, 1.30), (.0, .2, 1.12), 42, (.06, -1.92, 1.24), (.0, .2, 1.13), 42, 0, 5, lambda: V((0, .1, 1.1)), 0), (764, 18, 799, (.06, -3.30, 1.44), (.05, .2, 1.06), 42, (-.04, -3.72, 1.38), (.04, .2, 1.02), 42, -.3, 5, lambda: V((0, .1, 1.1)), 0)])
    for q in (P0, PC, PO_, *RP): q.twinkle(f, .9)
if __name__ == "__main__": finish(anim)
