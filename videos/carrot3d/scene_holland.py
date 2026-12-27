# Holland in the 1600s. 389-681 "Then orange ones showed up. And in the 1600s, Dutch farmers went ALL IN. They picked the best ones, planted the seeds, picked again. Sweeter. Fatter. ORANGER."
# 389 begins on brown soil (scene_soup ends on brown soup); cut at 521; 681 = the lens is inside the orange of the carrot (scene_theatre begins on an orange curtain).
import os; os.environ["BLIGHT"] = "dutch"
from ckit import *; from ckit import _em, _hull, _cyl, _solid
OUT, RUN, STAB, CUT, P1, BEST, TOSS, SEED, SPROUT, P2, HERO, SW_, FAT, ORG = 395, 440, 500, 521, 523, 535, 549, 560, 575, 593, 599, 626, 649, 662; HZ = .15
sky_("dutch", ((0, "#fff2c8"), (.34, "#ffe9b0"), (.46, "#cfe8f4"), (.66, "#7fbff0"), (1, "#3f8ee0")), ((.38, .44, 1.1), (.60, .40, 1.2), (.50, .55, .9), (.76, .50, 1.2), (.24, .52, 1.0), (.64, .62, .7)), ("#ffe4c0", "#fffaf0"))
GR = grassmat("cr_dg", "#8ad04e", ("#9adc5c", "#78bc42", "#a6e268", "#6cae3c")); o = T.box("gr", (70, 15.8, .1), (0, -2.1, -.05), GR, c="noline"); T.uv_box(o, 1.9); o = T.box("gr2", (90, 40, .1), (0, 27.9, -.05), GR, c="noline"); T.uv_box(o, 2.4)
SM = soilmat(); o = T.box("bed", (12, 5.4, .1), (0, -.40, -.038), SM, c="noline"); T.uv_box(o, 1.); ridge("r0", -6, 6, 0, HZ, .66, SM, 5); ridge("r1", -6, 6, 1.75, .16, .60, SM, 6)
# ---------------- canal
def water(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#3f9ae0"); R = random.Random(3)
    for i in range(46): x, y, l = R.uniform(0, w), R.uniform(8, h - 8), R.uniform(40, 150); [d.rounded_rectangle((x + o, y, x + o + l, y + 8), 4, fill=("#7cc4f4", "#2f82cc", "#a8dcfa")[i % 3]) for o in (-w, 0)]
o = T.box("can", (90, 2.6, .1), (0, 7.0, -.22), tn("dcan", "#ffffff", tex=tex("cr_can", (1024, 512), water)), c="noline"); T.uv_box(o, 3.)
BRK = mk("dbk", "#c8705a", shade=(.62, .48, .66)); ib("cb0", 90, .22, .34, (0, 5.80, -.07), BRK, .03, .014); ib("cb1", 90, .22, .36, (0, 8.22, -.05), BRK, .03, .014)
# ---------------- tulip fields: green strip, stems, heads
TL = {c: mk("tul" + c[1:], c, gloss=.2) for c in ("#ff4f6a", "#ffd23f", "#ff8ac0", "#ffffff", "#c84ae0")}
for j, (y, c) in enumerate(((2.75, "#ff4f6a"), (3.35, "#ffd23f"), (3.95, "#ff8ac0"), (4.55, "#ffffff"), (5.15, "#c84ae0"))):
    P_ = []; H_ = []; R = random.Random(j)
    for i in range(44):
        x = -5.2 + .24 * i + .12 * (j % 2) + R.uniform(-.03, .03); h = .30 + R.uniform(-.03, .03); b = T.bm_sphere(1, 10, 8); b.transform(Matrix.Translation((x, y, h * .45)) @ Matrix.Rotation(.3 * (-1) ** i, 4, "Y") @ Matrix.Diagonal((.045, .03, h * .55, 1))); P_.append(b); b = T.bm_sphere(1, 12, 10)
        for v in b.verts: t = (v.co.z + 1) / 2; v.co = V((x + v.co.x * .062 * (1 - .25 * t), y + v.co.y * .055, h + .06 + v.co.z * .078 + .018 * t * abs(math.sin(math.atan2(v.co.y, v.co.x) * 1.5))))
        H_.append(b)
    _hull(merged(f"tls{j}", P_, LEAF2, "noline"), .008, taper=0); _hull(merged(f"tlh{j}", H_, TL[c], "noline"), .010, taper=0)
# ---------------- windmill
def mill(n, x, y, k):
    e = _em(n); e.location = (x, y, 0); e.scale = (k,) * 3; BD = tn("mlb", "#ffffff", tex=tex("cr_mlb", (512, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#9a5a3a"), [d.line((0, 64 * i, S[0], 64 * i), fill="#7a4430", width=8) for i in range(9)]))); TH = mk("mlt", "#d8a860", shade=(.64, .50, .62)); WH = mk("mlw", "#fff4dc", shade=(.76, .72, .88)); GRN = mk("mlg", "#2f8a6a", shade=(.50, .52, .70))
    o = lathe(n + "a", [(1.02, -.1), (.92, 1.0), (.0, 1.0)], BD, "noline", 8, smooth=False); T.uv_box(o, 1.0); A(e, o, .022); A(e, lathe(n + "b", [(0, .96), (1.25, .96), (1.25, 1.06), (0, 1.06)], WH, "noline", 8, smooth=False), .016); A(e, lathe(n + "c", [(.86, 1.0), (.56, 2.9), (0, 2.9)], TH, "noline", 8, smooth=False), .022); A(e, lathe(n + "d", [(0, 2.86), (.66, 2.86), (.66, 2.98), (0, 2.98)], WH, "noline", 8, smooth=False), .016); q = T.ell(n + "f", (.60, .72, .52), (0, 0, 3.02), GRN, c="noline", seg=28, rings=18); A(e, q, .020)
    arched(n + "g", .46, .84, .12, GRN, e, (0, -.98, 0), .012); [arched(f"{n}h{i}", .28, .36, .10, mk("mlk", "#3a3f6a"), e, (0, yy, z), .010) for i, (yy, z) in enumerate(((-.80, 1.5), (-.68, 2.1)))]
    s = _em(n + "s"); s.parent = e; s.location = (0, -.98, 3.08); A(e, _cyl(n + "x", .09, .55, (0, -.74, 3.08), TH, X90), .012); A(s, T.ell(n + "y", (.15, .10, .15), (0, -.02, 0), WH, c="noline", seg=18, rings=12), .012)
    for i in range(4):
        q = _em(f"{n}s{i}"); q.parent = s; q.rotation_euler = (0, TAU * i / 4, 0); l = lattice(f"{n}l{i}", [(-.04, .04), (.40, .46)], [(.02, .10), (.55, .62), (1.10, 1.17), (1.65, 1.72), (2.20, 2.28)], -.05, .0, mk("mlf", "#8a5236"), .012); l.parent = q; [setattr(o_, "parent", q) for o_ in bpy.data.objects if o_.name.startswith(f"{n}l{i}") and o_.parent is None]; c = box(f"{n}c{i}", .36, .02, 1.70, (.22, .03, 1.42), WH); c.parent = q; c.visible_shadow = False
    return s
def arched(n, w, h, d, mat, par=None, loc=(0, 0, 0), ol=.008):
    pts = [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(a), h - w * .55 + w * .55 * math.sin(a)) for a in [math.pi * i / 12 for i in range(13)]]; o = prism_(n, pts, d, mat); o.location = loc; o.parent = par; _hull(o, ol, taper=0) if ol else None; return o
ML = mill("ml", -2.3, 11.2, 1.32); ML2 = mill("mm", 6.8, 19., 1.15)
# ---------------- stepped gables along the canal
def gab(n, x, y, w, h, wall, roof, door):
    e = _em(n); e.location = (x, y, 0); st = 4; pts = [(-w / 2, -.1), (w / 2, -.1), (w / 2, h)]; sx, sz = w / 2 / (st + .6), .30
    for i in range(st): pts += [(w / 2 - sx * (i + 1), h + sz * i), (w / 2 - sx * (i + 1), h + sz * (i + 1))]
    pts += [(-px, z) for px, z in pts[3:][::-1]] + [(-w / 2, h)]; pts = [q for i, q in enumerate(pts) if i == 0 or q != pts[i - 1]]; o = prism_(n + "f", pts, .26, wall); T.uv_box(o, 1.2); A(e, o, .018); bd = prism_(n + "b", [(-w / 2 + .06, -.1), (w / 2 - .06, -.1), (w / 2 - .06, h - .05), (0, h + sz * 3.4), (-w / 2 + .06, h - .05)], 2.4, roof); bd.location = (0, 1.4, 0); A(e, bd, .018)
    WH = mk("gbw", "#fff8e6", shade=(.76, .72, .88)); GL_ = mk("gbg", "#4a78b8", shade=(.6, .6, .8), gloss=.4); ib(n + "c", w + .10, .34, .10, (0, -.02, h - .02), WH, .01, .010, e)
    for i, (wx, z, ww, wh) in enumerate(((-w * .24, h * .62, .40, .56), (w * .24, h * .62, .40, .56), (0, h + .52, .34, .44), (w * .24, .72, .40, .60))): ib(f"{n}w{i}", ww + .12, .10, wh + .12, (wx, -.13, z), WH, .01, .009, e); ib(f"{n}v{i}", ww, .10, wh, (wx, -.155, z), GL_, .006, .005, e); ib(f"{n}u{i}", .035, .06, wh + .02, (wx, -.20, z), WH, 0, 0, e); [ib(f"{n}t{i}{s}", .15, .07, wh + .08, (wx + s * (ww / 2 + .13), -.15, z), door, .008, .007, e) for s in (-1, 1)]
    ib(n + "d0", .56, .10, 1.10, (-w * .24, -.13, .50), WH, .01, .009, e); ib(n + "d1", .42, .10, 1.00, (-w * .24, -.16, .46), door, .01, .007, e)
BK = [tn("gbk%d" % i, "#ffffff", tex=tex("cr_gbk%d" % i, (512, 512), lambda d, S, a=a, b=b: (d.rectangle((0, 0, *S), fill=a), [d.line((0, 64 * j, 512, 64 * j), fill=b, width=6) for j in range(9)], [d.line((128 * q + 64 * (j % 2), 64 * j, 128 * q + 64 * (j % 2), 64 * j + 64), fill=b, width=6) for j in range(8) for q in range(5)]))) for i, (a, b) in enumerate((("#d8644a", "#b84a3a"), ("#c87a4a", "#a85f38"), ("#a84a48", "#883838"), ("#e08a5a", "#c06c42")))]; RF = [mk("grf%d" % i, c) for i, c in enumerate(("#7a4a7a", "#4a5a8a", "#8a4a4a"))]; DO = [mk("gdo%d" % i, c) for i, c in enumerate(("#2f8a5a", "#3f6fc8", "#d8433a", "#2f8a9a"))]
for i, (x, w, h) in enumerate(((.55, 1.9, 2.0), (2.65, 1.8, 2.5), (4.65, 1.9, 2.1), (6.75, 1.9, 2.6), (-5.6, 1.9, 2.2), (-7.7, 1.9, 2.6))): gab(f"gb{i}", x, 9.6, w, h, BK[i % 4], RF[i % 3], DO[i % 4])
for i, (x, y, h) in enumerate(((-4.3, 9.4, 2.6), (-.95, 9.9, 2.3), (-9.3, 9.6, 2.8), (8.9, 9.6, 2.8))): q = puffball(f"tr{i}", [(0, 0, h * .58, h * .20), (.24, 0, h * .50, h * .15), (-.26, 0, h * .50, h * .16), (.02, 0, h * .78, h * .14)], T.toon("cr_dtr%d" % (i % 2), "#ffffff", tex=leafpaint("cr_dtr%d" % (i % 2), ("#4fae4a", "#78c048")[i % 2]), shadow=(.48, .52, .76)), .022, .8, 18); q.location = (x, y, 0); ir(f"trt{i}", (x, y, -.05), (x, y, h * .45), .08, mk("trk", "#8a5a3a"), .014)
# a sailing barge on the canal
BO = _em("boat"); hb_ = prism_("bh", [(-1.05, .34), (-.90, -.02), (.86, -.02), (1.12, .40), (.95, .36), (-.95, .30)], .60, mk("bh", "#7a4436")); A(BO, hb_, .016); ib("bh2", 1.9, .64, .07, (0, 0, .28), mk("bhy", "#ffc23a"), .01, .008, BO); ir("bm", (.10, 0, .2), (.10, 0, 2.5), .035, mk("trk", "#8a5a3a"), .010, BO); sl = prism_("bs", [(.18, .50), (1.05, .62), (.62, 2.05), (.18, 2.35)], .04, mk("bsl", "#fff0d0", shade=(.76, .70, .86))); A(BO, sl, .012); s2 = prism_("bs2", [(.02, .55), (.02, 2.15), (-.80, .62)], .04, mk("bsl2", "#e0584a")); A(BO, s2, .012)
# ---------------- props on the field
BSK = basket("bsk", 1.62, 2.25, 1.55); CRT = mk("crate", "#d89a5a", shade=(.62, .50, .64)); CR = _em("cr"); ib("cr0", .62, .46, .30, (0, 0, .15), CRT, .012, .010, CR); [ib(f"cr{i}", .66, .035, .070, (0, -.235, .05 + .095 * (i - 1)), mk("crl", "#eab878"), .008, .006, CR) for i in (1, 2, 3)]
def shovel(n):
    e = _em(n); W_ = mk("shw", "#c98a4a", shade=(.62, .48, .62)); tubeobj(n + "h", [V((0, 0, -.50)), V((0, 0, .46))], .019, W_, .008, e); tubeobj(n + "g", [V((-.075, 0, .47)), V((.075, 0, .47))], .021, W_, .007, e); b = prism_(n + "b", [(-.105, 0), (.105, 0), (.110, -.20), (.0, -.31), (-.110, -.20)], .03, SILV); b.location = (0, 0, -.46); A(e, b, .009); return e
SV = [shovel(f"sv{i}") for i in range(3)]
BM = glow("bm", (.12, .75, 1.2), (1., 1.), "#fff0a0", .62); BM.rotation_euler = (math.pi / 2, .14, 0); GLB = glow("glb", (0, 0, HZ + .03), .9, "#fff0a0", .45, True)
finish_uv()
# ---------------- cast
CCOL["h"] = mk("hero_h", "#ff9a3c", shade=(.80, .54, .56), gloss=.65); HA_, HB_ = mk("hero_a", "#ffa552", shade=(.80, .54, .56), gloss=.65), mk("hero_b", "#ff5a00", shade=(.90, .50, .42), gloss=.65); WRK["h"] = mk("cwr_h", "#d86a20"); SHN["h"] = SHN["o"]
F3 = [dutch(i, f"n{i}") for i in range(3)]; HR = Car("hr", "h", 12); CL = Clods("cl", 14); CP3 = [Clods(f"c{'abc'[i]}", 10) for i in range(3)]; HO = hole("ho", 0, 0, HZ + .01, .13); H3 = [hole(f"h{i}", x, 0, HZ + .01, .12) for i, x in enumerate((-.72, 0, .72))]; S1, S2 = stars(9, "ha"), stars(8, "hb"); PF = puffs("pf", 6, "#e8c8a0")
A1 = [plant(f"a{i}", "o", None, 1.) for i in range(3)]; A2 = [plant(f"b{i}", "o", None, 1.) for i in range(3)]; SEE = [T.ell(f"se{i}", (.022, .015, .034), (0, 0, 0), mk("seed", "#fff0b8"), c="noline", seg=10, rings=8) for i in range(18)]; [_hull(o, .005, taper=0) for o in SEE]; HG = glow("hg", (0, -.52, .95), 1., "#ffb02a", .75)
KS = [(388, (0, -.66, .78), (0, .02, .12), 43), (396, (0, -1.55, .85), (0, 0, .48), 43), (412, (.0, -2.35, .98), (0, 0, .62), 43), (430, (.06, -3.5, 1.40), (0, .3, .95), 43), (452, (.12, -5.2, 2.15), (-.02, .8, 1.35), 43), (480, (.02, -4.9, 2.20), (0, .6, 1.10), 43), (501, (-.04, -4.6, 2.12), (0, .5, .96), 43), (522, (-.06, -4.45, 2.08), (0, .5, .94), 43)]
KB = [(520, (-.10, -4.45, 1.70), (0, .4, .90), 43), (536, (-.04, -4.35, 1.74), (0, .45, .92), 43), (552, (.10, -4.5, 1.86), (.08, .5, 1.0), 43), (576, (-.04, -4.25, 1.80), (0, .35, .80), 43), (594, (0, -4.25, 1.90), (0, .3, .82), 43), (610, (.02, -4.2, 2.12), (0, .1, .80), 43), (640, (.0, -4.0, 2.10), (0, .05, .80), 43), (662, (0, -3.9, 2.05), (0, .05, .82), 43), (670, (0, -3.55, 1.80), (0, -.1, .76), 43), (682, (.0, -1.19, .585), (0, -.70, .58), 30)]
KICKS += [(OUT + 1, .5), (STAB + 1, 1.0), (P1, .5), (P2, .5), (HERO + 1, .5), (HERO + 11, .4), (FAT + 1, .6), (ORG + 1, .8)]
GO = [Go([(-3.9, .95), (-1.6, .75), (-.76, .66)], 426, 462, .36), Go([(4.4, 1.05), (1.7, .85), (.76, .66)], 429, 467, .38), Go([(-5.6, 1.20), (-1.6, 1.16), (0, 1.05)], 424, 471, .42)]
X3 = (-.72, 0, .72); Y3 = .56
def hand2(p, d, s): return p + d * .10 + V((s * .028, 0, .010 * s))
def anim(f):
    C.ARM_L = .27; CL.reset(); [c.reset() for c in CP3]; nopuff(PF); [show(o, 0) for o in (*S1, *S2, *SEE)]; b = f >= CUT
    ML.rotation_euler = (0, f * .035, 0); ML2.rotation_euler = (0, -f * .03 + .4, 0); BO.location = (-3.4 + .0125 * (f - 389), 7.0, -.17 + .015 * math.sin(f * .1)); BO.rotation_euler = (0, .015 * math.sin(f * .08), 0)
    show(BSK, 1.55); bg = fade(f, 390, 402) * (1 - fade(f, 430, 450)); BM.scale = (.85 * max(1e-4, bg), 2.5 * max(1e-4, bg), 1); show(GLB, .9 * bg); matmix(CCOL["h"], HA_, HB_, fade(f, ORG - 3, ORG + 6)); on(CR, b)
    for o in A1 + A2: show(o, 0)
    if not b:
        [show(h, 0) for h in H3]; show(HO, fade(f, OUT - 4, OUT)); show(HG, 0)
        # ---- the orange one shoots up into a sunbeam
        t = f - OUT; z = lerp(-.95, .05, ss((t + 3) / 4)) if t < 1 else max(0, .24 * 4 * (t + 1.2) / 11 * (1 - (t + 1.2) / 11)) if t < 9.8 else 0; pr = fade(f, 408, 416); st_ = bump(f, STAB + 3, 5)
        if t < -3: HR.root.location = (0, 0, -9)
        else: HR.pose(f, 0, 0, 14 * math.sin((f - 420) * .07) * fade(f, 416, 426) * (1 - fade(f, 486, 494)), pick(f, "ck_strain", (OUT + 1, "laugh"), (408, "smug"), (432, "dl_wink"), (446, "tn_awe"), (478, "dl_joy"), (STAB, "shock"), (508, "nervous")), z=HZ + z + .05 * st_, k=.58, sq=1 + .12 * bump(f, OUT, 4) - .15 * bump(f, OUT + 11, 4) + .05 * bump(f, OUT + 16, 4) + .10 * bump(f, STAB + 3, 4), aL="hip" if pr > .5 else (.38, -.08, .86), aR="hip" if pr > .5 else (-.38, -.08, .86), tilt=.05 * math.sin(f * .11), lag=.2 * bump(f, OUT + 11, 5) + .2 * st_, turn=0)
        CL.burst(f, OUT - 1, V((0, -.04, HZ + .02)), .034, .085, .0085, 36, .02); halo(S1, f, OUT + 1, (0, .2, HZ + .62), .36, .62, .080, 20)
        # ---- three farmers come running, look, and go all in
        for i, (a, g, yw) in enumerate(zip(F3, GO, (16, -16, 0))):
            m = 1 - fade(f, g.f1 - 6, g.f1); lf = fade(f, 486, 495); dn = fade(f, STAB - 3, STAB); sg = (1, -1, 1)[i]; gz = lerp(lerp(.72, 1.02, lf), .60, dn); hx = -.34
            a1 = (hx, -.26, gz + .16); a2 = (hx, -.24, gz - .04); wv = .06 * math.sin(f * .7 + i); ga = fade(f, 480, 484) * (1 - fade(f, 487, 491)); aL = V((.24, -.10, .62)).lerp(V((.30, -.22, 1.02 + wv * .5)), ga).lerp(V((hx + .05, -.27, gz + .20)), fade(f, 487, 493))
            ex = pick(f, "bs_want" if i != 1 else "smile", (g.f1 - 4, ("ck_awe", "hh_star", "gr_awe")[i]), (490, "tn_cross"), (STAB, ("laugh", "dl_joy", "cc_teeth")[i])); g.go(a, f, 90 if i != 1 else -90, yw, expr=ex, armR=a1, armL=tuple(aL), lean=.10 * m + .16 * dn * (1 - fade(f, 508, 516)) - .10 * lf * (1 - dn), head_nod=-.12 * (1 - m) * (1 - lf)); a.cl.follow()
            G_ = wpt(a, (hx, -.25, gz)); dg = a.ch.hand_world("R") - wpt(a, a1); G_ = G_ + V((dg.x, dg.y, 0)) * lf; SV[i].location = G_ + V((0, 0, .0)); SV[i].rotation_euler = (0, 0, D2(a.yaw)); show(SV[i], 1)
            if f >= STAB: CP3[i].burst(f, STAB, V((G_.x, G_.y, .04)), .020, .060, .0085, 24, .02, seed=i)
        [puff(PF[2 * i:2 * i + 2], f, STAB, V((wpt(a, (-.34, -.25, 0)).x, wpt(a, (-.34, -.25, 0)).y - .05, .02)), .16, .09, 14) for i, a in enumerate(F3)]
        camk(f, KS, 9, V((0, lerp(0, .6, fade(f, 430, 470)), .9))); return
    # ================================================================ after the cut: pick, plant, grow, pick
    show(HO, 0); CR.location = (0, -.86, 0); CR.scale = (1.04, 1, .8); [show(h, 1) for h in H3]; [(setattr(o, "location", p), setattr(o, "rotation_euler", (.12, r, .2)), show(o, 1)) for o, p, r in zip(SV, ((-1.32, 1.0, .58), (1.30, .95, .58), (1.50, 1.05, .56)), (.08, -.07, .10))]
    for i, (a, x) in enumerate(zip(F3, X3)):
        kc = (.80, .96, .78)[i]; c0 = V((x, 0, HZ + .05)); hold = V((x + .02, .12, .69 + .07 * (i == 1) * fade(f, BEST - 3, BEST + 2))); up1 = clamp((f - P1 + 1) / 6); up1 = 1 - (1 - up1) ** 3 + .10 * math.sin(math.pi * clamp((f - P1 - 3) / 8)); up1 = up1 if f >= P1 - 1 else 0; tt = TOSS + i
        # first carrot
        if f < tt - 6: p = c0.lerp(hold, up1); d = V((.05 * math.sin(f * .3 + i) * min(1, up1), .06, 1)); d = d.lerp(V((.16, .06, 1)), min(1, up1))
        else:
            tg = V((1.62 + (-.14, .02, .16)[i], 2.25 + (-.08, .10, -.04)[i], .52)); p = way(f, (tt - 6, hold), (tt, (x + .34, .10, .74)), (tt + 5, (x + .36, .55, 2.12)), (tt + 14, tg)); w = clamp((f - tt - 4) / 10); d = Matrix.Rotation(-ss(w) * 5.6, 3, "Y") @ V((0, 0, 1)) if w < 1 else Matrix.Rotation(-5.6, 3, "Y") @ V((0, 0, 1))
        put(A1[i], p, d, kc)
        # second carrot: sprouts, is pulled (the middle one comes out by itself: the hero)
        t2 = P2 if i != 1 else HERO; gr = fade(f, SPROUT + 1 + i, SPROUT + 11 + i); gr += .12 * bump(f, SPROUT + 12 + i, 4) if gr > 0 else 0; k2 = 1.0; hold2 = V((x + (.06, 0, -.06)[i], .12, .74)); up2 = clamp((f - t2 + 1) / 6); up2 = (1 - (1 - up2) ** 3 + .10 * math.sin(math.pi * clamp((f - t2 - 3) / 8))) if f >= t2 - 1 else 0
        tug = .04 * (bump(f, t2 - 6, 4) + (bump(f, t2 - 12, 4) if i == 1 else 0)); q = c0 + V((0, 0, tug - .10 * (1 - min(1, gr)))); q = q.lerp(hold2, up2 if i != 1 else 0); e2 = V((.05 * math.sin(f * .2 + i) * min(1, up2) + (.14, 0, -.14)[i] * min(1, up2), .06, 1)); put(A2[i], q, e2, 0 if gr <= 0 or (i == 1 and f >= HERO - 1) else k2 * lerp(.30, 1, min(1.12, gr)))
        # body
        dn1 = 1 - fade(f, P1 - 1, P1 + 4); sd = fade(f, SEED - 2, SEED + 2) * (1 - fade(f, SPROUT - 1, SPROUT + 4)); lk = fade(f, SPROUT, SPROUT + 4) * (1 - fade(f, 584, 588)); dn2 = fade(f, 584, 589) * (1 - fade(f, t2 - 1, t2 + 4)); dn = max(dn1, dn2)
        rest = lambda s: V((x + s * .24, Y3 - .06, .60)); hip = lambda s: V((x + s * .17, Y3 - .10, .58)); hL, hR = rest(1), rest(-1)
        if f < tt + 1: hL, hR = hand2(p, d, 1), hand2(p, d, -1) if f < tt - 6 else hand2(hold, V((0, 0, 1)), -1).lerp(rest(-1), fade(f, tt - 6, tt))
        else: th = V((x + .36, Y3 - .28, 1.18)); hL = th.lerp(rest(1), fade(f, tt + 3, tt + 9))
        spr = V((x - .07 + .05 * math.sin(f * .9 + i), .12, .50 + .02 * math.sin(f * 1.4))); hR = hR.lerp(spr, sd); hL = hL.lerp(V((x + .20, .34, .60)), sd); hL = hL.lerp(hip(1) + V((0, -.12, .02)), lk); hR = hR.lerp(hip(-1) + V((0, -.12, .02)), lk)
        gb = fade(f, 585, 589)
        if gb > 0 and (i != 1 or f < HERO): hL, hR = hL.lerp(hand2(q, e2, 1), gb), hR.lerp(hand2(q, e2, -1), gb)
        if i == 1 and f >= HERO: v_ = fade(f, HERO, HERO + 5); fl = fade(f, HERO + 10, HERO + 18); wv = .04 * math.sin(f * .6); hL, hR = hand2(c0, V((0, 0, 1)), 1).lerp(V((x + .38, Y3 - .12, 1.02 + wv)), v_).lerp(V((x + .20, Y3 - .20, .74)), fl), hand2(c0, V((0, 0, 1)), -1).lerp(V((x - .38, Y3 - .12, 1.02 - wv)), v_).lerp(V((x - .20, Y3 - .20, .74)), fl)
        bl = fade(f, ORG, ORG + 4); hs = V((x + (.20, .24, -.20)[i], Y3 - .30, 1.30))          # a hand against the glare
        if i == 2: hR = hR.lerp(hs, bl)
        else: hL = hL.lerp(hs, bl)
        fx = pick(f, "ck_strain", (P1, ("dl_joy", "laugh", "tn_glad")[i]), (BEST - 1, ("bs_huh", "hh_star", "pt_huh")[i]), (TOSS - 4, "cc_teeth"), (SEED, "tn_down"), (SPROUT + 2, "ck_awe"), (586, "ck_strain"), (t2, ("laugh", "shock", "dl_joy")[i]), (HERO + 2, ("gr_awe", "shock", "gr_awe")[i]), (SW_, ("rm_adore", "bs_drool", "bs_want")[i]), (FAT - 1, ("pt_ooh", "bs_gape", "ck_awe")[i]), (ORG, "ck_strain"))
        hy = (.30, 0, -.30)[i] * fade(f, BEST - 3, BEST) * (1 - fade(f, TOSS - 7, TOSS - 4)); a.at(x, Y3, 4 * math.sin(f * .07 + i), 0); a.pose(f, fx, armL=hL, armR=hR, lean=.56 * dn + .26 * sd + .10 * lk - .16 * bump(f, tt, 6) - .10 * bump(f, t2 + 3, 6) - .08 * bl - .10 * bump(f, FAT + 3, 6), bob=-.09 * dn - .05 * sd - .05 * lk + .03 * bump(f, FAT + 3, 5) + .02 * abs(math.sin(f * .35)) * (HERO + 14 < f < FAT), head_nod=-.18 * dn - .20 * sd - .22 * lk - .10 * fade(f, HERO + 6, HERO + 12), head_yaw=hy, head_tilt=.06 * math.sin(f * .15 + i * 2), legs=((.12, .02, 0), (-.12, .02, 0)), squash=1 + .05 * bump(f, P1 + 3, 4) + .05 * bump(f, t2 + 3, 4)); a.cl.follow()
        CP3[i].burst(f, P1 - 1, V((x, -.02, HZ + .03)), .022, .070, .0085, 26, .02, seed=i); 
        if f >= t2 - 1: CP3[i].burst(f, t2 - 1, V((x, -.02, HZ + .03)), .022, .070, .0085, 28, .02, seed=i + 7)
        if SEED <= f < SPROUT + 3:
            for j in range(6):
                t = f - SEED - 1 - 2.2 * j; h0 = V((x - .07 + .05 * math.sin((f - max(0, t)) * .9 + i), .10, .47)); z = h0.z - .012 * t - .0045 * t * t
                if t > 0 and z > HZ - .02: s_ = SEE[i * 6 + j]; s_.location = (h0.x + (.006 * (j % 3 - 1)) * t, h0.y - .008 * t, z); s_.rotation_euler = (t * .5, j, 0); show(s_, 1)
    # ---- the hero: sweeter, fatter, oranger
    t = f - HERO; HZ2 = .242; fat = fade(f, FAT - 1, FAT + 3) + .30 * bump(f, FAT + 4, 4) - .14 * bump(f, FAT + 9, 4); oz = fade(f, ORG - 1, ORG + 4) + .25 * bump(f, ORG + 4, 4)
    if t < -1: HR.root.location = (0, 0, -9)
    else:
        u = clamp((t + 1) / 11); p = V((0, 0, HZ - .30)).lerp(V((0, -.86, HZ2)), u); p.z = lerp(HZ - .35, HZ2, u) + 4 * .62 * u * (1 - u); up = 1 - fade(f, HERO + 12, HERO + 18); bb = fade(f, FAT + 1, FAT + 5) * (1 - fade(f, ORG - 4, ORG)); ar = max(up, fade(f, ORG - 1, ORG + 3)); wv = .04 * math.sin(f * .6); r_ = .30; k_ = .67 + .09 * oz; hw = .5 * bb
        hd = lambda s: (s * lerp(lerp(.285, .30, bb), .42, ar), lerp(-.05, -.20, bb), lerp(lerp(.46, .52, bb), .92, ar) + wv * ar) ; HR.pose(f, p.x, p.y, 0, pick(f, "laugh", (HERO + 12, "smug"), (SW_ - 1, "ip_lick"), (SW_ + 11, "dl_wink"), (FAT - 1, "pt_ooh"), (FAT + 6, "cc_munch"), (ORG - 1, "hh_star")), z=p.z, k=k_, wide=1 + .50 * fat, sq=(1 + .12 * bump(f, HERO + 2, 4) - .16 * bump(f, HERO + 12, 4) + .05 * bump(f, HERO + 17, 4) - .07 * bump(f, FAT - 2, 3) + .08 * bump(f, ORG + 2, 4)) * (1 - .06 * fat), aL="hip" if bb < .01 and ar < .01 else hd(1), aR="hip" if bb < .01 and ar < .01 else hd(-1), tilt=.06 * math.sin(f * .16) * (1 - bb) + .035 * math.sin(f * .5) * bb, lag=.25 * bump(f, HERO + 12, 5) + .15 * bump(f, FAT + 4, 5), legs=((.088 + .03 * fat, 0, 0), (-.088 - .03 * fat, 0, 0)))
        halo(S1[:4], f, SW_ - 1, (.10, -.60, .62), .30, .50, .085, 22, -30, 42); halo(S1[4:8], f, SW_ - 1, (-.10, -.60, .62), .30, .50, .085, 22, 138, 210)
    HG.location = (0, -.54, .72); show(HG, .70 * fade(f, ORG - 1, ORG + 4) * (1 + .05 * math.sin(f * .7))) ; camk(f, KB, 9, V((0, lerp(.3, -.8, fade(f, 604, 612)), .8)))
run2(anim)
