# The nursery school. 545-787 "But a nursery school teacher had an idea. She gave the wall cleaner to her class, and the kids went WILD! Snakes! Hats! And more snakes!"
# 545 begins on the tin (scene_factory's 544 ends on a flying tin), 787 ends inside pale dough (scene_factory's 788 begins inside pale dough).
import os; os.environ["BLIGHT"] = "school"
from dkit import *; from dkit import _em, _hull, _cyl
YW = 1.75; IDEA, OPEN, GIVE, WILD, SNK, HAT, BIG = 598, 622, 634, 697, 731, 745, 763; TX = -3.1
# ---------------- set
def dots(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#8ec8ff"); q = w / 6
    for i in range(6):
        for j in range(6): x, y = (i + .25 + .5 * (j % 2)) * q, (j + .5) * q; r = q * .13; d.ellipse((x - r, y - r, x + r, y + r), fill="#b4dcff")
o = T.box("cw", (12.6, .1, 4.6), (-1.0, YW + .05, 2.2), T.toon("cl_wall", "#ffffff", tex=tex("cl_dots", (1024, 1024), dots), shadow=SH), c="noline"); T.uv_box(o, 1.5)
floor("cwf", -7.3, 5.3, -7., YW + .1, T.toon("cl_floor", "#ffffff", tex=boards("clfl", "#f0b878", "#a86a44"), shadow=SH)); COR = mk("clcor", "#ff7a5c", shade=(.72, .52, .68)); SUN = mk("clsun", "#ffd02e", shade=(.76, .56, .62), gloss=.25); GRN = mk("clgrn", "#2fbf6a", gloss=.25); BLU = mk("clblu", "#3f7af0", gloss=.25); WD = mk("clwd", "#c87a44", shade=(.64, .52, .70), gloss=.2)
ib("cdd", 12.6, .06, .80, (-1., YW - .01, .40), COR, .01, .007); ib("cdr", 12.6, .12, .07, (-1., YW - .05, .83), WHT, .015, .013)
rugell("crg", 0, -.35, 1.75, 1.45, ((1., "#ff4f7a"), (.93, "#ffe27a"), (.86, "#35b56a"), (.70, "#5fd08a"), (.66, "#35b56a"))); rugell("crg2", TX, -.30, 1.05, .80, ((1., "#3f7af0"), (.92, "#ffe27a"), (.85, "#6a9cff")))
def board_(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#1f6a55"); c = "#f4fff0"; d.ellipse((w * .70, h * .10, w * .84, h * .10 + w * .14), outline="#ffe27a", width=12); [d.line((w * .77 + 85 * math.cos(a), h * .10 + w * .07 + 85 * math.sin(a), w * .77 + 120 * math.cos(a), h * .10 + w * .07 + 120 * math.sin(a)), fill="#ffe27a", width=11) for a in [i * TAU / 8 for i in range(8)]]
    d.rectangle((w * .12, h * .50, w * .36, h * .84), outline=c, width=11); d.line((w * .08, h * .52, w * .24, h * .26, w * .40, h * .52), fill="#ff9ab0", width=13, joint="curve"); d.rectangle((w * .20, h * .64, w * .27, h * .84), outline=c, width=9); d.line((w * .04, h * .86, w * .96, h * .86), fill="#8ff0a0", width=12); [(d.line((w * x, h * .86, w * x, h * .70), fill="#8ff0a0", width=9), d.ellipse((w * x - 30, h * .64 - 26, w * x + 30, h * .64 + 34), outline=k, width=11)) for x, k in ((.52, "#ff9ab0"), (.64, "#9ad0ff"), (.88, "#ffb870"))]
framed("cbd", tex("cl_bd", (1100, 760), board_), 1.75, 1.18, (TX, YW, 1.68), "#c87a44", .06); ib("cbt", 1.7, .12, .05, (TX, YW - .08, 1.01), WD, .012, .006)
def yard(d, S): w, h = S; gradient(d, S, "#3f9af0", "#9ad4ff", "#e8f8ff"); [d.ellipse((x * w - r, y * h - r * .5, x * w + r, y * h + r * .5), fill="#ffffff") for x, y, r in ((.2, .2, 110), (.32, .24, 90), (.82, .3, 100))]; d.rectangle((0, h * .72, w, h), fill="#6ad060"); d.rectangle((w * .64, h * .45, w * .69, h * .80), fill="#a86a44"); [d.ellipse((w * .665 - r + x, h * y - r, w * .665 + r + x, h * y + r), fill=c) for x, y, r, c in ((-70, .42, 95, "#3fae50"), (70, .40, 100, "#48bc58"), (0, .30, 110, "#5acc64"))]; d.line((w * .08, h * .84, w * .20, h * .52, w * .32, h * .84), fill="#ff5a4a", width=16, joint="curve"); d.line((w * .20, h * .52, w * .44, h * .84), fill="#ffd02e", width=18)
window("cwn", .0, 2.05, 1.70, 1.35, YW, tex("cl_yd", (1100, 880), yard), WHT, 1.7, 2, 1)
for s in (-1, 1): cloth(f"ccu{s}", s * 1.12 - .20, s * 1.12 + .20, YW - .19, 1.15, 2.95, 3, .036, mk("clcu", "#ffd02e", shade=(.76, .56, .62)), .009)
hrod("ccr", V((-1.45, YW - .19, 2.98)), V((1.45, YW - .19, 2.98)), .025, GLD2, .012)
def kidpic(k):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=("#fff8e0", "#ffe9f0", "#e8fbe8", "#eaf0ff")[k % 4]); c = ("#ff4f5a", "#3f7af0", "#2fae5a", "#ff9a1f")[k % 4]
        if k % 4 == 0: d.ellipse((w * .25, h * .2, w * .75, h * .6), outline=c, width=16); d.line((w * .5, h * .6, w * .5, h * .92), fill=c, width=16)
        elif k % 4 == 1: d.line([(w * (.1 + .8 * i / 20), h * (.5 + .16 * math.sin(i * .9))) for i in range(21)], fill=c, width=24, joint="curve"); d.ellipse((w * .80, h * .42, w * .95, h * .57), fill=c)
        elif k % 4 == 2: d.polygon([(w * .5, h * .12), (w * .15, h * .7), (w * .85, h * .7)], outline=c, width=16); d.rectangle((w * .42, h * .7, w * .58, h * .92), fill="#a86a44")
        else: [d.ellipse((w * x - 50, h * y - 50, w * x + 50, h * y + 50), outline=q, width=14) for x, y, q in ((.3, .35, c), (.68, .32, "#9a5cf0"), (.5, .7, "#2fae5a"))]
    return tex(f"cl_kp{k}", (360, 300), fn)
for i, (x, z, r) in enumerate(((-1.62, 1.30, .05), (1.62, 1.28, -.05), (-1.66, 1.78, -.04), (1.64, 1.76, .05), (-1.60, 2.26, .03), (1.66, 2.26, -.03), (2.25, 1.52, .03), (2.28, 2.02, -.04))): e = framed(f"ckp{i}", kidpic(i), .40, .34, (x, YW, z), ("#ff4f7a", "#ffd02e", "#2fbf6a", "#3f7af0")[(i + i // 2) % 4], .03); e.rotation_euler = (0, r, 0)
# paper garland high up
hrod("cgl", V((-6.5, .95, 3.02)), V((4.5, .95, 3.02)), .012, WHT, .005)
for i in range(30):
    bm = bmesh.new(); q = [bm.verts.new(p) for p in ((-.13, 0, 0), (.13, 0, 0), (0, 0, -.27), (-.13, .02, 0), (.13, .02, 0), (0, .02, -.27))]; [bm.faces.new([q[j] for j in s]) for s in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0))]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"cfl{i}", bm, (mk("cp1", "#ff4f7a"), SUN, GRN, BLU)[i % 4], "noline", smooth=False); o.location = (-5.9 + .36 * i, .94, 3.0); o.rotation_euler = (0, .06 * math.sin(i * 2.3), 0); _hull(o, .008, taper=0)
# toy shelf between board and table, a globe, blocks
ib("csh", 1.05, .36, .06, (3.2, YW - .24, .86), WD, .012, .008); ib("csh2", 1.05, .36, .66, (3.2, YW - .24, .42), WD, .015, .008); pot("cpt", (3.2, YW - .26, .895), .9, "#ff7a5c", "#2fae5a"); pot("cpt2", (-4.6, YW - .5, 0), 1.6, "#3f7af0", "#2fae5a", 11, 4)
for i, (x, y, z, m) in enumerate(((-1.72, .95, .10, SUN), (-1.50, 1.0, .10, BLU), (-1.61, .97, .285, mk("cp1", "#ff4f7a")), (1.55, 1.0, .10, GRN), (1.76, .95, .10, mk("cp1", "#ff4f7a")), (1.65, .98, .285, SUN))): q = ib(f"cbl{i}", .17, .17, .17, (x, y, z), m, .016, .007); q.rotation_euler = (0, 0, .5 * math.sin(i * 2.))
bl_ = T.ell('cball', (.13, .13, .13), (.34, -1.16, .15), COR, c='noline', seg=30, rings=20); _hull(bl_, .008, taper=0); q = torus('cballr', .131, .014, (.34, -1.16, .15), (.5, .4, 0), WHT, c='noline', seg=40, rs=6)
for i, (x, y, m) in enumerate(((-.36, -1.18, BLU), (-.14, -1.26, SUN))): q = ib(f'cbf{i}', .15, .15, .15, (x, y, .097), m, .015, .007); q.rotation_euler = (0, 0, .35 - .8 * i)
# table
TBZ = .44; ib("ctb", 1.12, .66, .06, (0, 0, TBZ - .03), SUN, .02, .010); [hrod(f"ctl{x}{y}", V((x * .47, y * .25, .02)), V((x * .47, y * .25, TBZ - .06)), .030, BLU, .008) for x in (-1, 1) for y in (-1, 1)]
finish_uv()
# ---------------- cast and props
TE = teacher(); KP = ((-.30, .60, 10), (.30, .60, -10), (-.61, -.74, 44), (.61, -.74, -44)); KD = [pupil(i, f"p{i}") for i in range(4)]; TN = tin("tn", .10, .20); LID = LIDS["tn"]; DO = [Dough(f"dl{i}", .105, PALE, ol=.0085, n=14) for i in range(4)]; SN = [Snake(f"sn{i}", n=44, m=12, ol=.008) for i in range(4)]; BS = Snake("bigs", n=90, m=20, ol=.012); BITS = [Dough(f"bt{i}", .058, PALE, ol=.006, n=6) for i in range(12)]; ST = stars(9, "cs")
HM = dmat("hat", PALE, .2); HT = [dhat(KD[0].ch, "cone", HM), dhat(KD[1].ch, "crown", HM), dhat(KD[2].ch, "coil", HM), dhat(KD[3].ch, "bowl", HM), dhat(TE.ch, "horn", HM)]
BU = _em("bulb"); bm_ = T.flat("cl_bulb", "#ffe04a", 1.15); q = T.ell("bub", (.115, .115, .125), (0, 0, .13), bm_, c="noline", seg=30, rings=20); A(BU, q, .010); A(BU, lathe("bus", [(0, -.075), (.030, -.07), (.050, -.05), (.052, .0), (.060, .035), (0, .035)], mk("clsc", "#aab4d0", gloss=.6), "noline", 26), .008); q = T.ell("bug", (.022, .012, .036), (-.045, -.100, .165), WHTF, c="noline"); q.parent = BU; GW = glow("bugl", (0, .14, .13), .42, "#ffe680", .60); GW.parent = BU
RAY = [_em(f"ry{i}") for i in range(7)]
for i, e in enumerate(RAY): e.parent = BU; a = D2(-12 + 34 * i); e.location = (.215 * math.cos(a), 0, .13 + .215 * math.sin(a)); e.rotation_euler = (0, -a, 0); A(e, rod(f"ryr{i}", V((0, 0, 0)), V((.075, 0, 0)), .014, SUN, c="noline"), .006)
GT = Go([(TX, .30), (-2.0, .55), (-.75, 1.05), (0, 1.06)], 606, 632, .40, .10)
SZ = .24; ib('stool', .52, .40, SZ, (0, 1.06, SZ / 2), COR, .02, .009)
K = [(544, (TX, -.53, .745), (TX, .0, .745), 40), (558, (TX + .02, -2.35, 1.10), (TX + .02, .3, 1.03), 47), (580, (TX + .06, -2.15, 1.10), (TX + .06, .3, 1.07), 47), (602, (TX + .08, -2.45, 1.16), (TX + .08, .3, 1.16), 47), (612, (TX + .55, -2.9, 1.16), (TX + .7, .4, 1.08), 48), (631, (-.03, -4.05, 1.62), (-.02, .0, .80), 50), (660, (.0, -3.80, 1.56), (0, .0, .78), 50), (690, (.02, -3.72, 1.52), (0, .0, .80), 50), (702, (0, -4.15, 1.62), (0, .0, .92), 51), (729, (0, -3.92, 1.56), (0, .0, .92), 51), (746, (0, -3.88, 1.56), (0, .0, .96), 51), (764, (0, -4.05, 1.58), (0, .0, .95), 51), (788, (0, -3.95, 1.50), (0, .0, .92), 51)]
PK = (.55, .55, .35, .35)
HOLD = [V((x + .24 * math.sin(D2(yw)) * 1., y - .24 * math.cos(D2(yw)), .55)) for x, y, yw in KP]
def anim(f):
    C.ARM_L = .27; [show(q, 0) for q in ST]; [on(q.root, 0) for q in BITS]
    # ---------------- teacher
    tx, ty = (TX, .30) if f < 606 else tuple(GT.pos(GT.dist(f)))[:2]; idea = ss((f - IDEA) / 4); jump = bump(f, IDEA + 2, 8); look_ = math.sin((f - 545) * .16)
    tl = V((tx, ty - .33, .665)); sk_ = ss((f - 563) / 5) * (1 - ss((f - 583) / 6)); tl += V((.034 * math.sin(f * 1.25), 0, .075 + .012 * math.sin(f * 2.5))) * sk_; tl.z += .04 * jump; gv = ss((f - 628) / 5); dn = ss((f - 658) / 8); pr = V((0, .72, .91)); tl = tl.lerp(pr, gv).lerp(V((.0, .74, .89)), dn); tip = 0
    for k in range(4): tip += bump(f, GIVE + 5 * k + 1, 4) * (.55 if k % 2 else -.55)
    TN.location = tl; TN.rotation_euler = (0, tip, .12 * math.sin(f * .2) * (f < 606)); on(TN, f < 694); lo = ss((f - OPEN) / 4); LID.location = V((0, 0, .197)) + V((.5 * lo * 1.0, .1 * lo, 1.6 * lo - 1.3 * lo * lo)) if lo < 1 else V((0, 0, .2)); LID.rotation_euler = (0, 5 * lo, 0); on(LID, f < OPEN + 4)
    hh = .115; wd = ss((f - WILD) / 5); hz = ss((f - 690) / 5); hold = dict(armL=tl + V((hh, -.02, .09)), armR=tl + V((-hh, -.02, .09)))
    e = pick(f, "rm_puzzle", (572, "pt_huh"), (IDEA, "dl_joy"), (640, "happy"), (WILD, "pt_ooh"), (712, "worried"), (SNK, "ck_awe"), (HAT + 1, "dl_joy"), (BIG + 6, "shock"))
    if f < 606: TE.at(tx, ty, 0); TE.pose(f, e, nb=True, head_tilt=.13 * look_ * (1 - idea) + .10 * sk_, head_nod=.16 * (1 - idea), bob=.07 * jump, **hold)
    elif f < 634: GT.go(TE, f, 0, 0, 9, expr=e, nb=True, z=SZ * ss((f - 626) / 5), head_yaw=-.85 * math.sin(math.pi * clamp((f - 604) / 29)) ** .6, **hold)
    else:
        w = math.sin(f * .42); up_ = V((.40, -.10, 1.22 + .05 * w)), V((-.40, -.10, 1.22 - .05 * w)); g = ss((f - SNK + 2) / 6); ck = V((.22, -.24, .88)), V((-.22, -.24, .88)); aL = tl + V((hh, -.02, .09)); aR = tl + V((-hh, -.02, .09)); O = V((0, 1.06, SZ)); aL = V(aL).lerp(O + ck[0], hz).lerp(O + up_[0], g); aR = V(aR).lerp(O + ck[1], hz).lerp(O + up_[1], g)
        TE.at(0, 1.06, 0, SZ); TE.pose(f, e, nb=True, armL=aL, armR=aR, head_nod=.12 * (1 - g) * (f < 690), head_tilt=.08 * math.sin(f * .33), bob=.05 * bump(f, WILD, 6) + .045 * abs(math.sin(f * .36)) * g)
    s = spring((f - IDEA + 1) / 12, 11, 5) * (1 - ss((f - 611) / 5)); BU.location = (tx, ty - .02, 1.70 + .03 * math.sin(f * .3)); show(BU, max(0, s) if f >= IDEA - 1 else 0); [setattr(r, "scale", (1 + .35 * math.sin(f * .6 + i * 2),) * 1 + (1, 1)) for i, r in enumerate(RAY)]
    # ---------------- the class
    for i, (a, (x, y, yw), d_, sn, h) in enumerate(zip(KD, KP, DO, SN, HT)):
        t0 = GIVE + 5 * i; land = t0 + 7; got = ss((f - land) / 2); ph = i * 1.7; ju = abs(math.sin((f - WILD) * .27 + ph)) * wd; hop = .23 * ju * (1 if i < 2 else .8); ft = V((math.sin(D2(yw)), -math.cos(D2(yw)), 0)); sd = V((math.cos(D2(yw)), math.sin(D2(yw)), 0)); O = V((x, y, 0)); H = O + ft * .30 + V((0, 0, .56)); sq = .5 + .5 * math.sin(f * .40 + ph)
        wild = f >= WILD; up = ss((f - SNK + 5) / 5); r_ = V((0, 0, hop)); g0 = ss((f - 618) / 8)
        # lump: flies out of the tin, is squeezed, pounded, stretched into a snake
        src = V((0, .60, 1.08))
        if f < t0: on(d_.root, 0)
        elif f < land: u = (f - t0) / 7; on(d_.root, 1); d_.at(src.lerp(H, u) + V((0, 0, (.10 if i < 2 else .02) * math.sin(math.pi * u))), (u * 3, 0, i)); d_.shape((.95, .95, 1.05), i, .08); show(d_.root, .55 + .45 * u)
        elif f < SNK - 4: on(d_.root, 1); b = bump(f, land, 5); q = sq * (.12 + .16 * wd) + .3 * b; pd = max(0, math.sin((f - WILD) * .52 + ph)) * wd; d_.at(H + r_ + V((0, 0, .30 * pd * PK[i])), (0, .3 * math.sin(f * .3 + ph) * wd, D2(yw))); d_.shape((1 + q, 1 - .2 * q, 1 - .55 * q), i + f * .08, .09, [((1, 0, 0), .14, .10), ((-1, 0, 0), .14, .10)])
        else: on(d_.root, 0)
        P_ = H + r_ + (V((0, 0, .30 * PK[i] * max(0, math.sin((f - WILD) * .52 + ph)))) if wild else V((0, 0, 0))); wl = .120 + .02 * sq
        reach_ = V((0, 0, 0)); hL, hR = P_ + sd * wl, P_ - sd * wl
        if f < land - 2: k = ss((f - 640 + 14) / 8); hL, hR = O + ft * .20 + sd * .22 + V((0, 0, .40)), O + ft * .20 - sd * .22 + V((0, 0, .40)); hL = hL.lerp(H + sd * .13, ss((f - land + 9) / 6)); hR = hR.lerp(H - sd * .13, ss((f - land + 9) / 6))
        gL = (hL, hR); wv = math.sin(f * .38 + ph); C.ARM_L = lerp(.27, .39 if i > 1 else .345, up); top = O + ft * .16 + V((0, 0, (1.24 if i > 1 else 1.12) + hop)); uL, uR = top + sd * (.36) + V((0, 0, .05 * wv)), top - sd * (.36) - V((0, 0, .05 * wv)); hL, hR = hL.lerp(uL, up), hR.lerp(uR, up)
        if i < 2: so = -1 if i == 0 else 1; b0 = V((x + so * .20, y - .30, .74 + hop)); hL, hR = P_ + sd * wl, P_ - sd * wl; hL = hL if f >= land - 2 else H; k_ = b0 + V((so * .02, -.02, .05)), b0 + V((-so * .02, -.02, -.10)); m_ = (k_[0], k_[1]) if so > 0 else (k_[1], k_[0]); hi = ss((f - HAT + 6) / 5); m_ = tuple(q.lerp(O + (V((z_ * .37, -.10, 1.12 + hop)) if z_ == so else V((z_ * .215, -.17, .52 + hop))), hi) for q, z_ in zip(m_, (1, -1))); base_ = (H0[0], H0[1]) if (H0 := (hL, hR) if f >= land - 2 else gL) else 0; hL, hR = base_[0].lerp(m_[0], up), base_[1].lerp(m_[1], up)
        ex = pick(f, ("happy", "smile", "rm_puzzle", "happy")[i], (land, ("pt_ooh", "ck_awe", "pt_huh", "dl_joy")[i]), (668 + 3 * i, ("ip_sly", "happy", "grin", "ip_lick" if 0 else "happy")[i]), (WILD - 1, ("dl_joy", "laugh", "dl_joy", "gr_awe")[i]), (HAT + 2, ("grin", "dl_joy", "laugh", "dl_joy")[i]), (BIG + 5, ("ck_awe", "dl_joy", "pt_ooh", "laugh")[i]))
        yv = yw * (1 - .55 * up); a.at(x, y, yv, hop); a.pose(f, ex, nb=True, armL=hL, armR=hR, head_yaw=(0, 0, .55, -.55)[i] * (0 if not wild else 0) - D2(yv) * .45 * (1 if i > 1 else 0), head_nod=.10 * got * (1 - wd), head_tilt=.10 * math.sin(f * .30 + ph) * (.4 + .6 * wd))
        # small snakes, thrown up and away before the hats come down
        gw = ss((f - SNK + 5) / 7); fly = clamp((f - HAT + 6) / 9)
        if gw > .02 and fly < 1:
            cc = (uL + uR) / 2; L_ = .10 + .34 * gw; pts = [cc + sd * ((t - .5) * 2 * L_) + V((0, 0, .07 * math.sin(t * 9 - f * .5 + ph) * gw + .16 * gw * (math.sin(math.pi * t)) - .06 * gw * abs(t - .5) * 2 + (.20 * gw * ss((t - .80) / .20)))) for t in [j / 30 for j in range(31)]]
            if i < 2: pts = [b0 + V((so * (.30 * t + .055 * math.sin(t * 9 - f * .5) * min(1, 3 * t)), 0, -.20 + (.30 + .85 * gw) * t)) for t in [j / 30 for j in range(31)]]
            pts = [p + V((0, 0, 2.7 * fly * fly + .3 * fly)) for p in pts]; sn.set(pts if i != 3 else pts[::-1], .054, tail=.5)
        else: sn.set(((0, 0, 0), (0, 0, 1)), .01, vis=False)
        # hats
    for i, h in enumerate(HT):
        t0 = HAT + (0, 1, 2, 1, 4)[i]; u = clamp((f - t0 + 6) / 6); on(h, f >= t0 - 6); b = bump(f, t0 + 1, 5) * (f >= t0); hs = (1.07, 1.12, 1., 1.07, 1.)[i]; h.scale = (hs * (1 + .14 * b), hs * (1 + .14 * b), (1.16, 1.12, 1., 1.16, 1.)[i] * (1 - .30 * b)); h.location = (0, .012, RZ * .44 + (.035, .075, 0, .035, 0)[i] + 2.4 * (1 - u * u)); h.rotation_euler = (0, .5 * (1 - u) + (.05 * math.sin(f * .4 + i) if u >= 1 else 0), 0)
    # bits of dough fly when it all goes off
    for i, q in enumerate(BITS):
        v = (f - WILD - (i % 3)) / 22; a = D2(18 + 11 * i if i < 6 else 162 - 11 * (i - 6)); on(q.root, 0 < v < 1)
        if 0 < v < 1: q.at(V((1.35 * v * math.cos(a) + (.25 if i < 6 else -.25), 1.36 + .05 * math.sin(i * 5), .95 + 2.6 * v * (.35 + math.sin(a)) - 1.9 * v * v)), (v * 9, v * 7, i), min(1, 7 * v) * (1 - ss((v - .8) / .2))); q.shape((1.2, .9, .8), i, .12)
    burst(ST, f, WILD, (0, .9, 1.95), .55, 1.05, .085, 13); burst(ST, f, HAT + 1, (0, .9, 2.1), .55, 1.0, .08, 12) if f > HAT else None
    # ---------------- and one enormous snake
    if f >= BIG - 5:
        PT = [V(q) for q in ((3.6, .95, 1.75), (2.4, .85, 2.0), (1.45, .55, 2.15), (.75, .30, 2.02), (.10, .05, 2.10), (-.75, -.30, 2.05), (-1.28, -.75, 1.70), (-1.12, -1.25, .95), (-.35, -1.55, .42), (.35, -1.80, .45), (.55, -2.20, .85), (.36, -2.70, 1.20), (.10, -3.15, 1.38), (.02, -3.6, 1.46), (.0, -4.2, 1.50), (.0, -5.0, 1.50))]
        cr = []; [cr.extend(__import__("mathutils").geometry.interpolate_bezier(b_, b_ + (c_ - a_) / 6, c_ - (d_ - b_) / 6, c_, 9)[:-1]) for a_, b_, c_, d_ in zip([PT[0]] + PT[:-2], PT[:-1], PT[1:], PT[2:] + [PT[-1]])]; cl = np.concatenate([[0], np.cumsum([(q - p).length for p, q in zip(cr, cr[1:])])]); u = clamp((f - BIG + 5) / (787 - BIG + 5)); hd = lerp(1.6, cl[-1] - .02, .55 * u + .45 * u ** 2.6); arr = np.array([tuple(p) for p in cr])
        s_ = np.linspace(max(0, hd - 6.5), hd, 90); P_ = np.stack([np.interp(s_, cl, arr[:, i]) for i in range(3)], 1); P_[:, 2] += .035 * np.sin(s_ * 5 - f * .5) * np.clip((hd - s_) / .5, 0, 1); BS.set(P_, lerp(.115, .150, ss((f - 776) / 10)), tail=.6)
    else: BS.set(((0, 0, 0), (0, 0, 1)), .01, vis=False)
    camk(f, K, 7)
KICKS += [(IDEA + 1, .5), (OPEN, .3), (WILD + 1, 1.4), (SNK, .5), (HAT + 1, .9), (BIG + 4, .7)]
if __name__ == "__main__": run2(anim)
