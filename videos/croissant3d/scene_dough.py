# A French bakery kitchen, about 1900. 843-1161 "But the best part came later. They took the dough and added butter. Then they folded it. More butter. Fold it AGAIN. And BOOM. Layers. Crispy, flaky, all over your shirt."
# 843 begins on the yellow of a block of butter (scene_copy ends in the moon), 1161 ends behind a white sheet of paper (scene_rich begins behind it).
import os; os.environ["BLIGHT"] = "bake"
from crkit import *; from crkit import _em, _hull, _cyl, _tor
DGH, B1, F1, F1B, SWP, B2, G1, G2, BOOM_, LAY, CRI, BITE, OVR, SHT = 906, 930, 961, 972, 985, 989, 1008, 1016, 1042, 1071, 1093, 1112, 1133, 1145; TT = .74; OX = 2.75; EX = 6.4
W_ = tn("cr_tile", "#ffffff", tex=P.tiles("cr_tl", "#7fd0c8", "#f4fff8", 10)); o = box("wl", 13, .2, 4.2, (2.6, 2.55, 2.0), W_, 0); T.uv_box(o, .5); ib("wl2", 13, .12, .14, (2.6, 2.42, 1.02), WOODL, .01, .010); o = floor("fl", -5, 10, -4, 2.6, tn("cr_pl", "#ffffff", tex=P.planks("cr_plk", "#c8865a", "#8a5236")), .7)
picture2("wn", tex("cr_win", (600, 700), lambda d, S: (d.rectangle((0, 0, *S), fill="#8fd4ff"), d.ellipse((-120, 480, 420, 900), fill="#7ccf6a"), d.ellipse((260, 520, 800, 940), fill="#5ab868"), d.ellipse((60, 90, 260, 180), fill="#ffffff"), d.ellipse((160, 60, 400, 180), fill="#ffffff"), d.rectangle((0, 330, S[0], 356), fill="#fff4dc"), d.rectangle((286, 0, 314, S[1]), fill="#fff4dc"))), 1.0, 1.15, (-.85, 2.43, 1.95), None); ib("wns", 1.2, .22, .07, (-.85, 2.36, 1.32), WOODL, .01, .009); [ib(f"wnf{i}", *a, .01, .009) for i, a in enumerate(((1.16, .08, .08, (-.85, 2.41, 2.56), WOODL), (.08, .08, 1.26, (-1.39, 2.41, 1.95), WOODL), (.08, .08, 1.26, (-.31, 2.41, 1.95), WOODL)))]
for j, z in enumerate((1.46, 1.92)):
    ib(f"sh{j}", 1.5, .28, .05, (.98, 2.30, z), WOODK, .01, .009)
    for i in range(4): x = .44 + .36 * i; (lth(f"jr{j}{i}", [(0, 0), (.09, 0), (.10, .03), (.10, .17), (.075, .20), (.075, .23), (0, .23)], mk("jar" + str((i + j) % 3), ("#ff8a5a", "#ffd24a", "#5ab8e8")[(i + j) % 3], gloss=.4), (x, 2.28, z + .026), .008) if (i + j) % 2 else rbread(f"rb{j}{i}", .115, (x, 2.28, z + .026)))
# clock on the wall: its hands whirl on "came later"
CK = _em("ck"); CK.location = (.06, 2.40, 2.02); [setattr(q, "rotation_euler", X90) for q in (A(CK, lathe("ckr", [(0, 0), (.25, 0), (.27, .03), (.27, .07), (.225, .08), (.215, .055), (0, .055)], REDB, "noline", 48, smooth=False), .010),) if q is not None]
bpy.data.objects["ckr"].rotation_euler = X90; [setattr(q, "rotation_euler", X90) for q in CK.children]; [ib(f"ckt{i}", .018, .012, .045, (.17 * math.sin(TAU * i / 12), -.058, .17 * math.cos(TAU * i / 12)), INKT, 0, 0, CK) for i in (0, 3, 6, 9)]; CKH = []
for i, (l, w) in enumerate(((.15, .020), (.10, .028))): e = _em(f"ckh{i}"); e.parent = CK; e.location = (0, -.072 - .014 * i, 0); ib(f"ckb{i}", w, .008, l, (0, 0, l / 2 - .015), INKT, .003, 0, e); CKH.append(e)
A(CK, T.ell("ckk", (.018, .010, .018), (0, -.096, 0), GOLD, c="noline", seg=14, rings=8), .004)
# the table
TB = _em("tb"); ib("tbt", 2.5, 1.0, .08, (0, 0, TT - .04), WOODL, .02, .012, TB); [ib(f"tbl{a}{b}", .09, .09, TT - .08, (a * 1.12, b * .40, (TT - .08) / 2), WOODK, .01, .010, TB) for a in (-1, 1) for b in (-1, 1)]; ib("tba", 2.2, .04, .12, (0, -.42, TT - .14), WOODK, .005, .008, TB)
lth("mrb", [(0, 0), (.18, 0), (.19, .008), (.19, .022), (.18, .028), (0, .028)], mk("marb", "#fff8ee", shade=(.78, .74, .90), gloss=.4), (.75, .02, TT + .004), .008, seg=48); SK = [sack("sk0", (-1.75, .9, 0), 1.25), sack("sk1", (-1.42, 1.55, 0), 1.1)]
OV = Oven("ov", OX, 1.35, 1.7, 2.1, .52, 1.02)
# second place: a corner table by the window for the one who eats
ib("t2", 1.6, .7, .07, (EX, .06, TT - .035), WOODL, .02, .012); [ib(f"t2l{a}", .08, .08, TT - .07, (EX + a * .70, .2, (TT - .07) / 2), WOODK, .01, .010) for a in (-1, 1)]; ib("cnt", 3.4, .7, 1.05, (EX + .2, 2.0, .52), mk("cntr", "#e8584a", shade=(.6, .44, .66)), .02, .012); ib("cntt", 3.5, .8, .07, (EX + .2, 1.98, 1.08), WOODL, .02, .010); [rbread(f"cb{i}", .13, (EX - 1.0 + .5 * i, 1.85, 1.12)) for i in range(5)]
finish_uv()
FE = [_em("fe0"), _em("fe1")]; FD = [FoldD("fd0", .50, .44, FE[0]), FoldD("fd1", .50, .44, FE[1])]; BT = [butter("bt0", .29, .22, .095), butter("bt1", .28, .21, .09)]; RP = pin("rp", 1.45); BG = Bang("bg", 13, 4); FP = puffs("fp", 9, "#fffaf2"); ST = stars(10, "st")
BA = [frbaker(1, "b1"), frbaker(0, "b0"), frbaker(2, "b2")]; C0 = dict(KIP); C1 = dict(Rx=.40, Rz=.25, r=.236, span=108, lobes=7, ridge=.16, slant=.035, pw=1.9, q=.60)
CRX = _em("crx"); CR = Roll("cr", CROM, .0125, CRX, **C1)
RAY = Dyn("ray", 24, [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(8)], T.flat("cr_ray", "#ffe9a0", 1., .55), False); RAY.o.visible_shadow = False
PEEL = _em("peel"); ib("pea", .95, .62, .03, (0, 0, -.02), WOODL, .012, .010, PEEL); ir("peb", (0, .30, -.02), (0, .95, -.02), .024, WOODL, .008, PEEL)
G = guest2("gs"); KW, KB = kip("kw", .56, "cro", False), bitten("kb", .56, "cro", .16); CRB = [crumb(f"cb_{i}", i, .016 + .006 * (i % 4)) for i in range(70)]; R_ = random.Random(8)
PAP = Sheet("pap", tex("cr_pap0", (600, 840), lambda d, S: (d.rectangle((0, 0, *S), fill="#fffaf0"), d.rectangle((40, 40, 560, 130), fill="#3a3048"), [d.rectangle((40 + 270 * c, 170 + 40 * r, 290 + 270 * c, 184 + 40 * r), fill="#b8b0c0") for r in range(16) for c in range(2)])), .8, 1.12)
KC = [(842, (.80, -.52, .845), (.76, .02, .822), 5), (846, (.82, -.66, .92), (.75, .02, .84), 16), (860, (.52, -2.70, 1.50), (.10, .3, 1.12), 44), (882, (.12, -3.18, 1.62), (.0, .3, 1.16), 44), (904, (-.20, -3.05, 1.64), (.0, .2, 1.14), 44), (930, (.10, -2.85, 1.66), (.0, .2, 1.12), 44), (952, (.26, -2.60, 1.68), (.0, .16, 1.10), 44), (974, (-.16, -2.52, 1.66), (.0, .16, 1.10), 44), (992, (-.04, -2.66, 1.62), (.0, .16, 1.10), 44), (1012, (.18, -2.48, 1.62), (.0, .16, 1.10), 44), (1020, (.25, -2.6, 1.55), (.2, .2, 1.0), 44), (1032, (2.52, -3.70, 1.44), (OX, 1.3, 1.18), 46), (1041, (2.70, -3.60, 1.40), (OX, 1.3, 1.18), 46), (1051, (2.80, -5.05, 1.44), (OX - .03, .6, 1.10), 46), (1072, (2.84, -4.80, 1.42), (OX - .03, .1, 1.10), 46), (1090, (2.62, -2.75, 1.34), (OX, .0, 1.18), 43), (1099, (2.70, -1.35, 1.24), (OX, .0, 1.16), 33), (1104, (OX, -.86, 1.22), (OX, 0, 1.20), 11)]
KD = [(1105, (EX - .10, -1.00, 1.14), (EX - .10, -.24, 1.13), 9), (1110, (EX + .03, -1.75, 1.18), (EX - .02, 0, 1.12), 40), (1118, (EX + .10, -2.10, 1.24), (EX - .03, .1, 1.08), 43), (1134, (EX - .05, -2.15, 1.24), (EX - .04, .1, 1.05), 42), (1148, (EX - .10, -1.75, 1.18), (EX - .02, .1, 1.02), 41), (1162, (EX - .02, -1.85, 1.22), (EX, .1, 1.06), 42)]
KICKS += [(DGH, .6), (B1, .9), (F1, .2), (B2, .7), (G2, .8), (BOOM_, 1.4), (BITE, .8), (SHT, .3)]
T1, T2 = Go([(OX - 2.0, -.05), (OX - .74, .42)], 1024, 1036, .30, .10), Go([(OX + 2.1, -.1), (OX + .74, .42)], 1025, 1037, .30, .10)
def hop_(f, t0, t1, a, b, h): u = clamp((f - t0) / (t1 - t0)); return V(a).lerp(V(b), u) + V((0, 0, 4 * h * u * (1 - u))), u
def anim(f):
    C.ARM_L = .27; [show(q, 0) for q in ST]; nopuff(FP); g = lambda t, w=5: bump(f, t, w)
    wh = 9 * TAU * eo(clamp((f - 850) / 46), 2.2) + .01 * (f - 850); CKH[0].rotation_euler = (0, wh, 0); CKH[1].rotation_euler = (0, 1.1 + wh / 12, 0); CK.rotation_euler = (0, .05 * math.sin(f * 1.3) * ss((f - 850) / 5) * (1 - ss((f - 880) / 12)), 0)
    # ---- dough
    s0 = f < SWP; ju = -.012 * g(B1 + 1, 3)
    dz = 1.7 * max(0, 1 - (f - 890) / 16) ** 1.0 if f >= 890 else 1.7; dz = max(0, (DGH - f) * .085 + (DGH - f) ** 2 * .004) if f < DGH else 0
    base = V((0, .02, TT + .004)); a1, a2 = math.pi * ss((f - F1 + 11) / 11), math.pi * ss((f - F1B + 9) / 9)
    if f < SWP:
        wob = .05 * math.exp(-max(0, f - DGH) / 5) * math.cos((f - DGH) * .9) * (f >= DGH); fl_ = ss((f - 975) / 9); FD[0].set(a1, a2, .034 - .012 * fl_, .068, .092, .50 * (1 + wob), .44 * (1 - wob * .6))
    on(FE[0], 889 < f < SWP); on(FE[1], SWP <= f < 1040); sq = 1 - .55 * ss((f - 975) / 9); FE[0].location = base + V((0, 0, dz)); FE[0].scale = (1 + .35 * ss((f - 975) / 9), 1, sq)
    b1, b2 = math.pi * ss((f - G1 + 8) / 8), math.pi * ss((f - G2 + 6) / 6); FD[1].set(b1, b2, .040, .070, .096, .50, .44); FE[1].location = base; bz = 1 - .16 * g(G2 + 1, 4); FE[1].scale = (1 / bz ** .5, 1, bz)
    # butter: sits on the marble, jumps onto the dough; the second block falls from above
    if f < B1 - 16: p = V((.75, .02, TT + .034)); r = 0
    else: p, r = hop_(f, B1 - 16, B1, (.75, .02, TT + .034), base + V((0, 0, .036)), .20)
    z1 = 1 - .30 * g(B1 + 1, 4) + .10 * g(B1 + 7, 4) - .16 * g(B1 - 17, 4); fl_ = 1 - .45 * ss((f - F1 + 6) / 14); z1 *= fl_ * sq; BT[0].location = p; BT[0].scale = (z1 ** -.35 if f < F1 - 6 else 1., z1 ** -.35 if f < F1 - 6 else 1., z1); BT[0].rotation_euler = (0, -TAU * r if 0 < r < 1 else 0, 0); on(BT[0], f < SWP)
    s = B2 - f; p = base + V((0, 0, .042 + (max(0, s) * .10 + max(0, s) ** 2 * .003))); z2 = (1 - .34 * g(B2 + 1, 4) + .10 * g(B2 + 7, 4)) * (1 - .30 * ss((f - G1 + 5) / 10)); BT[1].location = p; BT[1].scale = (1, 1, z2); BT[1].rotation_euler = (0, .10 * s if s > 0 else 0, 0); on(BT[1], B2 - 16 < f < 1040)
    for t0, r in ((870, .22), (879, .24), (DGH, .62), (F1, .40), (F1B, .40), (G2, .55)):
        if t0 <= f < t0 + 15: puff(FP, f, t0, base + V((0, -.20, .02)) if t0 > 890 else V((0, .16, TT + .16)), r * .85, .058, 12, .06)
    if SWP - 5 < f < SWP + 14: BG.set(f, SWP - 5, base + V((0, -.12, .06)), .42, 13, .30, TT + .25)
    elif f >= BOOM_: BG.set(f if f < BOOM_ + 26 else -99, BOOM_ - .5, (OX, .75, 1.12), .85, 17, .40)
    else: BG.set(-99, 0, O_)
    # stars only where no face is near
    burst(ST, f, B1, base + V((0, -.40, -.14)), .30, .50, .05, 12) if f < 960 else burst(ST, f, G2, base + V((0, -.42, -.14)), .30, .50, .05, 12) if f < 1035 else burst(ST, f, LAY, (OX, -.55, 1.18), .62, .92, .06, 15) if f < 1090 else burst(ST, f, CRI + 1, (OX, -.55, 1.18), .60, .80, .05, 9)
    # rolling pin: rolls the first folded packet flat, stands aside otherwise
    ro = ss((f - 973) / 3) * (1 - ss((f - 984) / 4)); rx = .34 * math.sin((f - 973) * .62); rest = V((-.70, .02, TT + .080)); p = rest.lerp(V((rx, .0, TT + .28 - .10 * ss((f - 975) / 9))), ro); hold(RP, p, V((.08, 1, 0)).lerp(V((0, 1, 0)), ro).normalized() if ro < .99 else V((0, 1, 0)), (0, 0, 1))
    # ---- bakers
    b, t_, s_ = BA
    if f < 1031:
        W = lambda x, y, z: V((x, y, TT + z)); th = ss((f - 893) / 6) * (1 - ss((f - DGH - 6) / 6)); hi = min(dz + .10, .62)
        def fold(t0, w, sd): u = ss((f - t0 + w) / w); k = ss((f - t0 + w + 5) / 5) * (1 - ss((f - t0 - 3) / 6)); an = math.pi * u; x = sd * (.20 + .28 * math.cos(an)); return W(clamp(x, -.38, .38), .02, .07 + .34 * math.sin(an)), k
        cp = ss((f - 859) / 5) * (1 - ss((f - 886) / 5)); cl_ = .10 * abs(math.cos((f - 866) * math.pi / 9)); aL, aR = W(.26, .32, .05).lerp(W(.02 + cl_, .24, .20), cp), W(-.26, .32, .05).lerp(W(-.02 - cl_, .24, .20), cp); aL = aL.lerp(W(.24, .30, hi), th); aR = aR.lerp(W(-.24, .30, hi), th)
        for (t0, w, sd) in ((F1, 11, 1), (G1, 8, 1)): q, k = fold(t0, w, sd); aL = aL.lerp(q + V((0, .22, 0)), k)
        for (t0, w, sd) in ((F1B, 9, -1), (G2, 6, -1)): q, k = fold(t0, w, sd); aR = aR.lerp(q + V((0, .22, 0)), k)
        aL, aR = aL.lerp(V((rx + .05, .36, TT + .22)), ro), aR.lerp(V((rx - .05, .36, TT + .22)), ro)
        cl = ss((f - G2 - 4) / 5); aL, aR = aL.lerp(W(.30, .42, .62), cl), aR.lerp(W(-.30, .42, .62), cl)
        b.at(0, .62, 0, .16).pose(f, pick(f, "smile", (872, "ip_sly"), (DGH - 8, "ck_strain"), (DGH + 3, "happy"), (B1 - 12, "ck_awe"), (B1 + 2, "ip_lick"), (F1 - 11, "smile"), (973, "ck_strain"), (B2 - 2, "ck_awe"), (G1 - 6, "ck_strain"), (G2 + 2, "dl_joy")), armL=aL, armR=aR, lean=.10 * (ss((f - F1 + 14) / 6) - cl) + .08 * g(DGH, 5), head_nod=-.10 * (f > 893) * (1 - cl), bob=.03 * g(G2 + 7, 5))
        b0 = ss((f - B1 + 24) / 6) * (1 - ss((f - B1 + 13) / 5)); t_.at(.585, .70, -12, .05).pose(f, pick(f, "ip_lick", (880, "smile"), (DGH, "ck_awe"), (B1 - 16, "tn_glad"), (B1, "happy"), (B2 - 4, "tn_awe"), (B2 + 2, "ip_lick"), (G2, "dl_joy")), armL=V((.86, .38, TT + .05)).lerp(V((.90, .22, TT + .12)), b0), armR=V((.44, .42, TT + .05)).lerp(V((.60, .22, TT + .12)), b0), look=-1, head_yaw=-.15, bob=.03 * g(B1 + 4, 5) + .04 * g(G2 + 6, 6))
        s_.at(-.585, .70, 12, .10).pose(f, pick(f, "bs_want", (DGH, "shock"), (DGH + 8, "laugh"), (B1, "shock"), (B1 + 8, "bs_drool"), (F1, "ck_awe"), (B2, "shock"), (B2 + 8, "ip_lick"), (G2, "dl_joy")), armL=V((-.42, .42, TT + .05)).lerp(V((-.36, .44, TT + .50)), g(B1 + 3, 9) + g(G2 + 6, 9)), armR=V((-.86, .40, TT + .05)).lerp(V((-.90, .44, TT + .50)), g(B1 + 3, 9) + g(G2 + 6, 9)), look=1, bob=.03 * abs(math.sin(f * .24)) + .05 * g(DGH + 3, 5))
    elif f < 1105:
        k = ss((f - BOOM_) / 4); hp = clamp((f - BOOM_ - 1) / 9); hx = .29 * ss(hp); hy = -.30 * ss(hp); jy = .05 * abs(math.sin(f * .3)) + .16 * math.sin(math.pi * hp); b.hide(); (T1.go(t_, f, 0, 24, expr="ck_awe") if f < 1041 else t_.at(OX - .74 - hx, .42 + hy, 24, 0).pose(f, pick(f, "ck_awe", (BOOM_, "shock"), (LAY - 6, "hh_star"), (CRI, "rm_adore")), armL=V((OX - .52 - hx, .22 + hy, .98 + .25 * k + jy)), armR=V((OX - .98 - hx, .26 + hy, .85 + .38 * k + jy)), look=1, bob=jy)); (T2.go(s_, f, 0, -24, expr="ck_awe") if f < 1041 else s_.at(OX + .74 + hx, .42 + hy, -24, 0).pose(f, pick(f, "ck_awe", (BOOM_, "shock"), (LAY - 6, "hh_star"), (CRI, "ip_lick")), armR=V((OX + .52 + hx, .22 + hy, .90 + .25 * k + jy)), armL=V((OX + .97 + hx, .26 + hy, .78 + .36 * k + jy)), look=-1, bob=jy))
    else: b.hide(); t_.hide(); s_.hide()
    # ---- oven: shakes, glows, bursts open; the croissant rides out on a wooden peel, swells and opens its layers
    k = ss((f - 1022) / 16) * (f < BOOM_); OV.e.location = (OX + .022 * k * math.sin(f * 2.3), 1.35, 0); OV.e.rotation_euler = (0, .012 * k * math.sin(f * 2.9), 0); q = spring((f - BOOM_) / 22, 6, 4) if f >= BOOM_ else .17 * k * abs(math.sin(f * 1.1)); OV.d.rotation_euler = (-1.95 * q, 0, 0); setem(OV.gm, mixcol("#ff9a3a", "#fff0a0", ss((f - BOOM_ + 2) / 4) * (1 - .6 * ss((f - 1066) / 18))), 1.1)
    gr = spring((f - BOOM_) / 26, 4.5, 4) if f >= BOOM_ else 0; o_ = ss((f - BOOM_) / 13); la = spring((f - LAY + 1) / 20, 6, 4) if f >= LAY - 1 else 0; cz = 1.17; k_ = lerp(.45, 1.22, clamp(gr, 0, 1.15)); mixp = {a: lerp(C0[a], C1[a], ss((f - BOOM_ - 4) / 14)) for a in ("Rx", "Rz", "r", "span", "ridge", "slant", "pw", "q")}
    CR.set(lobes=7, step=.16 * la, fan=.85 * la * (1 + .10 * math.sin(f * .35) * (f > LAY + 14)), **{**mixp, "ridge": mixp["ridge"] + .16 * la, "Rx": mixp["Rx"] * (1 + .10 * la)}); wp = .010 * math.sin(f * .16)
    yy = lerp(1.95, .0, o_); CRX.location = (OX, yy, 1.02 + .05 + wp); CRX.scale = (k_ * (1 - .05 * g(CRI, 3)), k_, k_ * (1 - .16 * g(CRI, 3) + .06 * g(CRI + 5, 3))); CRX.rotation_euler = (0, .05 * math.sin(f * .12) * la, 0); PEEL.location = (OX, yy + .02, .98 + wp); on(PEEL, 1030 < f < 1105); on(CRX, BOOM_ <= f < 1105)
    # beams of light around the mouth of the oven
    if BOOM_ <= f < BOOM_ + 22:
        n = f - BOOM_; L = 1.1 * eo(clamp(n / 6), 2); wd = .12 * (1 - ss((n - 8) / 14)); co = []
        for i in range(8): a = -.25 + (math.pi + .5) * i / 7 + .02 * n; d = V((math.cos(a), 0, math.sin(a))); c = V((OX, 1.18, 1.05)) + d * .56; e = d.cross(V((0, 1, 0))); co += [tuple(c), tuple(c + d * L + e * wd), tuple(c + d * L - e * wd)]
        RAY.set(co); on(RAY.o, True)
    else: on(RAY.o, False)
    # crumbs: spring off the crust when it is tapped, explode at the bite, stay on the shirt
    bt = f - BITE; hx, hz = EX, 1.215
    if f >= 1105:
        bi = f >= BITE; dn = ss((f - BITE - 4) / 7); lk = ss((f - SHT + 6) / 6); hld = V((EX - .115, -.20, 1.085)).lerp(V((EX - .17, -.27, .98)), dn).lerp(V((EX - .36, -.22, .96)), lk)
        G.at(EX, .13, 0, .14).pose(f, pick(f, "bs_gape", (BITE, "ck_strain"), (BITE + 5, "cc_munch"), (BITE + 15, "rm_adore"), (SHT - 8, "pt_huh"), (SHT + 2, "pained"), (SHT + 10, "nervous")), armL=(hld + V((.14, .07, -.03))).lerp(V((EX + .26, -.10, .98)), dn), armR=hld + V((-.21, .07, -.01)), head_nod=.07 * g(BITE - 4, 4) - .22 * lk, squash=1 - .05 * g(BITE + 1, 4), lean=.05 * g(BITE, 4))
        for q in (KW, KB): q.location = hld; q.rotation_euler = (.10, .12, 0)
        on(KW, not bi); on(KB, bi)
    else: G.hide(); on(KW, False); on(KB, False)
    bpy.context.view_layer.update(); TM = G.ch.torso.matrix_world
    for i, q in enumerate(CRB):
        rnd = random.Random(i * 7 + 1); a = TAU * i / 70 * 13; v = rnd.random()
        if CRI <= f < 1105 and i < 24: t = f - CRI; fly(q, t, (OX + .45 * math.cos(a), -.28, 1.20 + .25 * abs(math.sin(a))), (.030 * math.cos(a), -.010 - .012 * v, .028 + .03 * v), .0040, .05, (.2 + .1 * v, .3, .1), 1.4, 40); continue
        if bt < 0 or f < 1105: show(q, 0); continue
        if i < 40: fly(q, bt - (i % 3), (EX + math.copysign(.17, math.cos(a)) + .03 * math.cos(a), -.22, 1.06), (math.copysign(.010 + .050 * v, math.cos(a)), -.006 - .010 * v, .018 + .044 * rnd.random()), .0036, .05, (.2 + .2 * v, .3, .15), 1.25, 60)
        else:                                                                                        # these stick to the shirt and the table
            j = i - 40; t0 = 6 + 1.0 * j; u = clamp((bt - t0) / 7)
            if j < 22: x = -.095 + .19 * ((j * .7549) % 1); z = -.06 + .20 * ((j * .5698) % 1); w = TM @ V((x, SHF(x, z) - .008, z))
            else: x = -.30 + .60 * ((j * .618) % 1); w = V((EX + x, -.20 + .08 * v, TT + .010 + .62 * (.016 + .006 * (i % 4))))
            p = V((EX + .06 * math.cos(a), -.17, 1.05)).lerp(w, u) + V((0, -.05 * 4 * u * (1 - u), .16 * 4 * u * (1 - u) * .5)); q.location = p; show(q, 1.15 * ss((bt - t0 + 1) / 2)); q.rotation_euler = (i, i * 2 + (1 - u) * 3, i * 3)
    # a sheet of newspaper blows across the lens
    if PAP:
        u = (f - 1150) / 11
        PAP.shape(lambda a, b: V((0, 0, -20 + a)), f >= 1149)
    camk(f, KC if f < 1105 else KD, 9 if f < 1024 else 7 if f < 1098 else 10, V((0, .2, 1.0)) if f < 1024 else V((OX, .2, 1.2)) if f < 1105 else V((EX, 0, 1.1)))
    if PAP and f >= 1149:
        bpy.context.view_layer.update(); M_ = cam.matrix_world; d_ = .42; H_ = 2 * d_ * math.tan(cam.data.angle_y / 2); W2 = H_ * 9 / 16; u = ss((f - 1149) / 12); cx_ = lerp(1.9, 0, u); cy_ = lerp(.55, 0, u); an = lerp(-.7, 0, u); sc_ = lerp(.75, 1.75, u); cr = .20 * (1 - u)
        def fn(a, b): x, y = (a - .5) * W2 * sc_ * 1.02, (.5 - b) * H_ * sc_ * .92; X = x * math.cos(an) - y * math.sin(an) + cx_ * W2; Y = x * math.sin(an) + y * math.cos(an) + cy_ * H_; return M_ @ V((X, Y, -d_ - cr * .30 * math.sin(a * 5 + f * .7) - .06 * cr * math.cos(b * 7 + f * .5)))
        PAP.shape(fn)
SHF = _tor(G.ch)
run2(anim)
