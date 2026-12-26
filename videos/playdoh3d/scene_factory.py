# The factory. 488-544 "no more customers. Uh-oh!" (towers of unsold tins, a silent telephone) and 788-889 "So the company took out the soap, added color, and gave it a new name."
# 488 begins on a tin (scene_old ends on one), 544 ends with a tin flying at the lens (scene_class begins on a tin); 788 begins inside pale dough, 889 ends inside pink dough.
import os; os.environ["BLIGHT"] = "works"
from dkit import *; from dkit import _em, _hull, _cyl
YW = 1.3; BX = 6.0; PICK, LISTEN, SPID, DROP = 498, 506, 528, 534; SOAP, POUR, LIDS_, NAME = 806, 831, 866, 879
# ---------------- set
def bricks(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ffb98a"); n, m = 4, 8
    for j in range(m):
        for i in range(-1, n): x = (i + .5 * (j % 2)) * w / n; d.rounded_rectangle((x + 7, j * h / m + 7, x + w / n - 7, (j + 1) * h / m - 7), 9, fill=("#ffc79c", "#ffc093", "#ffcca4")[(i * 2 + j * 3) % 3])
o = T.box("fw", (15.6, .1, 4.4), (3.0, YW + .05, 2.1), T.toon("fa_wall", "#ffffff", tex=tex("fa_br", (1024, 1024), bricks), shadow=SH), c="noline"); T.uv_box(o, 1.5)
floor("fwf", -4.8, 10.8, -6., YW + .1, T.toon("fa_floor", "#ffffff", tex=boards("fafl", "#7f9ad8", "#4a62a8", 5), shadow=SH)); TEAL = mk("fatl", "#1fae9f", shade=(.58, .60, .82)); YEL = mk("fayl", "#ffc62e", shade=(.74, .56, .60), gloss=.3); RED = mk("fard", "#ff5a4a", gloss=.3); ib("fdd", 15.6, .06, .98, (3., YW - .01, .49), TEAL, .01, .007); ib("fdr", 15.6, .12, .08, (3., YW - .05, 1.01), YEL, .015, .012); WD = mk("fawd", "#a85c34", shade=(.62, .52, .70), gloss=.2)
def sky(d, S):
    w, h = S; gradient(d, S, "#4a8af0", "#9fd0ff", "#ffe6c8"); [d.rectangle((w * x, h * y, w * (x + .09), h), fill="#c8584a") for x, y in ((.12, .42), (.30, .52), (.78, .46))]; [d.rectangle((w * x - 6, h * y - 26, w * (x + .09) + 6, h * y), fill="#fff0d8") for x, y in ((.12, .42), (.30, .52), (.78, .46))]; d.rectangle((0, h * .74, w, h), fill="#8a5a9a"); d.polygon([(0, h * .74), (w * .2, h * .62), (w * .2, h * .74), (w * .4, h * .62), (w * .4, h * .74), (w * .6, h * .62), (w * .6, h * .74), (w * .8, h * .62), (w * .8, h * .74), (w, h * .62), (w, h * .74)], fill="#8a5a9a")
SK = tex("fa_sky", (900, 900), sky)
import dkit; dkit.WOL, dkit.WBK = .024, -.060   # far windows: the frame ends in front of the glass, so its outline shows at full width and does not shimmer
for i, x in enumerate((-2.9, 2.55, 8.6)): window(f"fwn{i}", x, 2.15, 1.5, 1.5, YW, SK, CREAM if "CREAM" in globals() else WHT, 1.8, 2, 2)
for s in (-1, 1): window(f"fwm{s}", BX + s * .88, 2.16, .92, 1.45, YW, SK, WHT, 1.1, 1, 2)
tubeobj("fpp", [V((-4.7, YW - .16, 3.30)), V((3.7, YW - .16, 3.30)), V((3.85, YW - .16, 3.2)), V((3.85, YW - .16, .3))], .085, RED, .010, None, 18); tubeobj("fpp2", [V((4.15, YW - .16, .3)), V((4.15, YW - .16, 3.35)), V((4.3, YW - .16, 3.5)), V((10.7, YW - .16, 3.5))], .07, TEAL, .010, None, 18)
# ---------------- office: shelves and towers of unsold tins, a falling chart
N_ = [0]
def tn_(x, y, z, r=0.): N_[0] += 1; t = tin(f"t{N_[0]}", .10, .20); t.location = (x, y, z); t.rotation_euler = (0, 0, r); return t
for j, z in enumerate((1.20, 1.68, 2.16)):
    for x0, x1 in ((-1.95, -.62), (.62, 1.95)):
        ib(f"fsh{j}{x0}", x1 - x0, .30, .05, ((x0 + x1) / 2, YW - .17, z), WD, .012, .007)
        for i in range(5): tn_(x0 + .14 + .262 * i, YW - .17, z + .028, .3 * math.sin(i * 3 + j)); (tn_(x0 + .27 + .262 * i, YW - .18, z + .230, .2 * i) if i < 4 and j == 2 else None)
def chart(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fffaf0"); [d.line((40, y, w - 30, y), fill="#cfd8ea", width=5) for y in range(70, h - 30, 70)]; d.line((44, 30, 44, h - 40, w - 24, h - 40), fill="#2a2240", width=12); P_ = [(60, 80), (140, 110), (200, 95), (270, 190), (330, 175), (400, 330), (450, 360)]; d.line(P_, fill="#ff3f4a", width=22, joint="curve"); d.polygon([(486, 398), (400, 392), (462, 318)], fill="#ff3f4a")
framed("fch", tex("fa_ch", (520, 460), chart), .84, .74, (0, YW, 1.92), "#a85c34", .05)
for i, (x, y, n) in enumerate(((-.98, .30, 9), (-.74, .42, 7), (-1.22, .42, 8), (-1.06, -.10, 5), (.98, .34, 8), (.76, .46, 5), (1.22, .44, 9), (1.10, -.06, 6), (-1.30, .0, 3), (1.34, -.02, 3))):
    for k in range(n): tn_(x + .012 * math.sin(k * 2.1 + i), y + .010 * math.cos(k * 1.7 + i), .205 * k, k * .7 + i)
DKZ = .60; ib("fdk", 1.30, .52, .07, (0, -.30, DKZ - .035), WD, .015, .009); [ib(f"fdl{s}", .30, .44, DKZ - .07, (s * .47, -.30, (DKZ - .07) / 2), mk("fawd2", "#8a4a30", shade=(.62, .52, .70)), .01, .008) for s in (-1, 1)]; [ib(f"fdh{s}{z}", .22, .03, .15, (s * .47, -.53, z), WD, .01, .005) for s in (-1, 1) for z in (.16, .38)]
TT = [tn_(-.40 + .01 * (i % 2), -.32, DKZ + .003 + .205 * i, i * 1.1) for i in range(3)]; FT = tn_(-.40, -.32, DKZ + .618, .5); FT0 = V((-.40, -.32, DKZ + .618))
# telephone
PH = mk("phone", "#ff4a5a", gloss=.5); PB = _em("phb"); PB.location = (.36, -.36, DKZ + .004); A(PB, lathe("phb0", [(0, 0), (.135, 0), (.140, .02), (.105, .075), (.070, .105), (0, .105)], PH, "noline", 36), .008); q = _cyl("phd", .062, .014, (0, -.088, .066), WHT, (.86, 0, 0)); A(PB, q, .005); q = _cyl("phd2", .026, .022, (0, -.096, .074), PH, (.86, 0, 0)); A(PB, q, 0); [A(PB, box(f"phc{s}", .025, .04, .035, (s * .062, 0, .115), PH, .006), .005) for s in (-1, 1)]
HS = _em("phh"); hsb = tubeobj("phh0", [V((-.115, 0, -.030)), V((-.085, 0, .012)), V((-.03, 0, .026)), V((.03, 0, .026)), V((.085, 0, .012)), V((.115, 0, -.030))], .017, PH, .007, HS, 12); [A(HS, _cyl(f"phe{s}", .036, .030, (s * .118, 0, -.042), PH, (0, 0, 0)), .006) for s in (-1, 1)]; CORD = Snake("cord", n=40, m=8, ol=.005, eyes=False, mat=INKM)
WEBM = mk("web", "#ffffff", shade=(.86, .84, .96)); WB = _em("webr"); WB.location = (.36 + .10, -.34, DKZ + .10)
def strand(n, a, b, sag=0., r=.0042): a, b = V(a), V(b); o = tubeobj(n, [a.lerp(b, i / 6) - V((0, 0, sag * 4 * (i / 6) * (1 - i / 6))) for i in range(7)], r, WEBM, 0, WB, 6); o.visible_shadow = False
R_ = [V((.21, 0, -.095)), V((.20, .0, .02)), V((.135, 0, .125)), V((.02, 0, .165))]
for i, d_ in enumerate(R_): strand(f"wr{i}", (0, 0, 0), d_)
for j, t in enumerate((.42, .70, .97)): [strand(f"wa{j}{i}", R_[i] * t, R_[i + 1] * t, .010 * t) for i in range(3)]
SPI = _em("spi"); SPB = mk("spb", "#8a4fe0", gloss=.4); A(SPI, T.ell("spb0", (.062, .054, .066), (0, 0, 0), SPB, c="noline", seg=24, rings=16), .007); A(SPI, T.ell("sph0", (.044, .042, .040), (0, -.030, -.068), SPB, c="noline", seg=20, rings=14), .006)
for s in (-1, 1):
    q = T.ell(f"spe{s}", (.020, .012, .022), (s * .020, -.066, -.064), WHTF, c="noline", seg=14, rings=10); q.parent = SPI; q = T.ell(f"spp{s}", (.0095, .006, .011), (s * .018, -.077, -.064), INKT, c="noline", seg=10, rings=8); q.parent = SPI
    for i in range(4): a = -.8 + .52 * i; tubeobj(f"spl{s}{i}", [V((s * .045, 0, .01 - .02 * i)), V((s * .105, -.01, .055 - a * .055)), V((s * .150, -.02, -.030 - a * .075))], .0065, INKM, 0, SPI, 6)
STH = _em("spth"); q = tubeobj("spt0", [V((0, 0, 0)), V((0, 0, 3.))], .0042, WEBM, 0, STH, 6); q.visible_shadow = False
# ---------------- mixing corner
q = lathe("bwl", [(0, .10), (.20, .10), (.23, .14), (.13, .22), (.14, .30), (.40, .38), (.58, .55), (.64, .74), (.67, .76), (.67, .80), (.61, .80), (.57, .74), (.50, .56), (0, .44)], mk("bowl", "#c9d8f4", shade=(.62, .62, .82), gloss=.6), "noline", 64); q.location = (BX, 0, 0); _hull(q, .011, taper=0); q = lathe("bws", [(.560, .52), (.612, .64)], YEL, "noline", 64, smooth=True); q.location = (BX, 0, 0); q.scale = (1.012, 1.012, 1); q.hide_render = True; q = lathe("bwf", [(0, 0), (.34, 0), (.34, .06), (.22, .11), (0, .11)], RED, "noline", 40); q.location = (BX, 0, 0); _hull(q, .010, taper=0)
CC = ("#ff3f86", "#ffc91f", "#2f8cff"); DL = [Dough(f"bd{i}", (.33, .29, .29)[i], mat=dmat(f"bd{i}", PALE, .15), ol=.010, n=20) for i in range(3)]; DP = [V((BX, -.15, .80)), V((BX - .27, .12, .84)), V((BX + .27, .12, .83))]
SOP = _em("soap"); A(SOP, box("sop0", .22, .11, .14, (0, 0, 0), mk("sopm", "#4fe0c8", shade=(.60, .70, .86), gloss=.5), .035), .009); q = T.ell("sop1", (.062, .012, .036), (0, -.054, 0), mk("sopm2", "#c8fff0", gloss=.5), c="noline"); q.parent = SOP; FOM = [puffball(f"fom{i}", [(0, 0, 0, .055), (.055, .01, -.01, .04), (-.05, 0, 0, .042), (.0, -.02, .035, .035)], WHT, .007, 1., 12) for i in range(4)]; [setattr(o, "parent", SOP) for o in FOM]; [setattr(o, "location", p) for o, p in zip(FOM, ((-.10, -.04, .07), (.09, -.05, .06), (-.02, -.03, .095), (.10, -.03, -.06)))]
BU = bubbles("bub", 12); RAIL = _em("rail"); hrod("rl0", V((-.55, 0, 0)), V((.55, 0, 0)), .022, YEL, .007, RAIL); [hrod(f"rl{s}", V((s * .50, 0, 0)), V((s * .50, 0, 2.6)), .020, YEL, .007, RAIL) for s in (-1, 1)]; CAN = []; STRM = []
for i, x in enumerate((0, -.27, .27)):
    e = _em(f"can{i}"); e.parent = RAIL; e.location = (x, 0, -.005); A(e, lathe(f"cn{i}", [(0, -.17), (.082, -.17), (.082, .0), (.088, .0), (.088, .012), (.074, .012), (.074, -.05), (0, -.05)], WHT, "noline", 30), .007); q = lathe(f"cs{i}", [(.0850, -.135), (.0850, -.045)], mk("cn" + CC[i][1:], CC[i], gloss=.3), "noline", 30, smooth=True); q.parent = e; q = _cyl(f"cp{i}", .072, .01, (0, 0, -.030), mk("cn" + CC[i][1:], CC[i], gloss=.3)); q.parent = e; CAN.append(e); STRM.append(Snake(f"strm{i}", n=20, m=12, ol=.006, eyes=False, mat=mk("cn" + CC[i][1:], CC[i], gloss=.3)))
# belt in front with tubs
BZ, BY = .40, -1.22; ib("blt", 8., .36, .05, (BX, BY, BZ - .03), mk("bltm", "#4a4a78", shade=(.62, .60, .80)), .02, .008); ib("bls", 8., .05, .16, (BX, BY - .20, BZ - .10), YEL, .015, .008); [ib(f"blg{i}", .10, .30, BZ - .14, (BX - 3.2 + 1.6 * i + .8, BY, (BZ - .14) / 2), RED, .01, .008) for i in range(5)]; WHL = [_em(f"wh{i}") for i in range(12)]
for i, e in enumerate(WHL): e.location = (BX - 2.75 + .5 * i, BY - .235, BZ - .10); A(e, _cyl(f"whc{i}", .052, .02, (0, 0, 0), WHT, X90), .006); q = box(f"whb{i}", .075, .012, .016, (0, -.014, 0), RED, .003); q.parent = e
TC = ("#ff3f86", "#2f8cff", "#ffc91f", "#3fc85a", "#ff7a2a", "#9a5cf0"); TB, LD = [], []
for i in range(9):
    c = TC[i % 6]; t = tub(f"tub{i}", c, 1.9, lid=False); TB.append(t); m = dmat(f"tbd{i % 6}", c, .2) if f"dough_tbd{i % 6}" not in bpy.data.materials else bpy.data.materials[f"dough_tbd{i % 6}"]; A(t, T.ell(f"tbdo{i}", (.054, .054, .034), (0, 0, .110), m, c="noline", seg=24, rings=14), .005)
    e = _em(f"tl{i}"); A(e, lathe(f"tll{i}", [(0, .044), (.060, .044), (.071, .038), (.073, 0), (0, 0)], mk("tub" + c[1:], c, gloss=.4), "noline", 30), .0065); e.scale = (1.9,) * 3; LD.append(e)
BAN = _em("ban"); hrod("banr", V((-.60, 0, 0)), V((.60, 0, 0)), .024, WD, .007, BAN); BN2 = _em("ban2"); BN2.parent = BAN
def banner(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#5a3fd8"); [d.ellipse((x * w - r, y * h - r, x * w + r, y * h + r), fill=c) for x, y, r, c in ((.10, .16, 44, "#ff3f86"), (.90, .16, 44, "#ffc91f"), (.10, .82, 44, "#2fd07a"), (.90, .82, 44, "#2f9cff"))]
ib("banc", 1.10, .03, .78, (0, 0, -.41), T.toon("fa_ban", "#ffffff", tex=tex("fa_ban", (900, 640), banner), shadow=SH, ao=False), .004, .008, BN2); q = bpy.data.objects["banc"]
uvl = q.data.uv_layers.new().data if not q.data.uv_layers else q.data.uv_layers.active.data
for l in q.data.loops: v = q.data.vertices[l.vertex_index].co; uvl[l.index].uv = (v.x / 1.10 + .5, v.z / .78 + .5)
STB = star("bstar", "#ffe04a"); _hull(STB, .06, taper=0.); STB.parent = BN2; STB.location = (0, -.05, -.41); TW = stars(8, "fs"); finish_uv()
DL_ROOTS = [D_.root for D_ in DL]; BO, TE = boss(), teacher()
K1 = [(487, (-.40, -.94, 1.355), (-.40, -.32, 1.325), 40), (496, (-.20, -1.75, 1.22), (-.18, -.2, 1.08), 44), (510, (.05, -2.95, 1.10), (.05, .1, .99), 47), (526, (.10, -2.75, 1.10), (.10, .1, 1.01), 47), (536, (.05, -2.70, 1.10), (.05, .1, 1.03), 47), (545, (.0, -2.60, 1.10), (.0, .1, 1.03), 47)]
K2 = [(787, (BX, -.72, .90), (BX, -.1, .82), 40), (799, (BX - .03, -3.30, 1.18), (BX - .03, .2, 1.04), 47), (809, (BX - .14, -3.25, 1.18), (BX - .10, .2, 1.06), 47), (822, (BX - .04, -3.4, 1.22), (BX - .03, .2, 1.10), 47), (842, (BX, -3.35, 1.24), (BX, .2, 1.10), 47), (856, (BX, -3.55, 1.16), (BX, .2, 1.04), 48), (868, (BX, -3.90, 1.08), (BX, .2, 1.04), 48), (881, (BX, -3.75, 1.10), (BX, .2, 1.05), 48), (890, (BX, -.80, .94), (BX, -.1, .83), 40)]
def office(f):
    C.ARM_L = .25; on(RAIL, 0); on(SPI, 1); on(STH, 1); [on(e, 1) for e in DL_ROOTS]; bx, by = 0., .14; lif = ss((f - PICK) / 6); dn = ss((f - 520) / 6); up_ = lif * (1 - dn); sh = .05 * math.sin((f - LISTEN) * .95) * (LISTEN + 2 < f < 519)
    BO.at(bx, by, 0); base = V((.36, -.36, DKZ + .160)); ear = V((.40, -.10, 1.06 + sh * .5)); H = base.lerp(ear, up_) + V((0, -.12 * math.sin(math.pi * up_), .06 * math.sin(math.pi * up_))); HS.location = H; HS.rotation_euler = (0, lerp(0, D2(72), up_) + sh * 3, 0); sg = ss((f - SPID + 1) / 3)
    tap = .03 * abs(math.sin(f * .5)); e = pick(f, "bored", (PICK + 3, "pt_huh"), (513, "worried"), (SPID, "shock"), (DROP + 2, "pt_scream"))
    BO.pose(f, e, nb=f > 515, armL=(H + V((.02, -.03, 0))) if f < 526 else V((.36, -.36, DKZ + .19)).lerp(V((.33, -.22, DKZ + .05)), sg), armR=V((-.22, -.18, DKZ + .035 + tap)).lerp(V((-.40, -.04, 1.0)), ss((f - DROP) / 3)), head_tilt=.13 * up_ + .04 * math.sin(f * .3) * (1 - sg), head_yaw=.28 * up_ + .22 * sg * (1 - ss((f - DROP) / 3)) - .30 * ss((f - DROP) / 3), head_nod=.14 * (1 - up_) * (1 - sg), bob=.05 * bump(f, SPID + 1, 6) + .04 * bump(f, DROP + 2, 6), lean=-.06 * sg)
    cb = V((.49, -.33, DKZ + .05)); hp = HS.location + V((.07, 0, -.10)); CORD.set([cb.lerp(hp, t) + V((.05 * math.sin(math.pi * t), 0, -.10 * math.sin(math.pi * t) * (1 - .3 * up_) + .012 * math.sin(t * 40))) for t in [i / 40 for i in range(41)]] if up_ > .02 else [cb.lerp(hp, t) + V((.04 * math.sin(math.pi * t), 0, .02 * math.sin(math.pi * t))) for t in [i / 40 for i in range(41)]], .008, tail=1.)
    on(WB, 1); u = clamp((f - SPID + 5) / 6); z = lerp(3.0, 1.12, u) + (.10 * math.exp(-(f - SPID - 1) / 5) * math.sin((f - SPID - 1) * .8) if f > SPID + 1 else 0); SPI.location = (.55, -.12, z); SPI.rotation_euler = (0, .10 * math.sin(f * .5), .4 * math.sin(f * .21)); STH.location = (.55, -.12, z + .05)
    v = f - DROP; w = ss((f - 522) / 10); FT.location = FT0 + V((-.012 * math.sin(f * .9) * w, 0, .0)); FT.rotation_euler = (0, .10 * math.sin(f * .9) * w, .5)
    if v > 0: k = clamp(v / 10.5); p0 = FT0 + V((0, 0, .10)); p1 = V((.0, -2.27, 1.075)); q = p0.lerp(p1, k ** 1.25) + V((0, 0, .34 * math.sin(math.pi * k))); r = V((.9 * k * 7 * (1 - k), 0, 0)); rx = -TAU * (1 - (1 - k) ** 1.4); E = __import__("mathutils").Euler((rx, .5 * math.sin(math.pi * k), .5 * (1 - k))); FT.rotation_euler = E; FT.location = q - E.to_matrix() @ V((0, 0, .10))
def mixing(f):
    C.ARM_L = .27; ch = f * .22; [on(t, 1) for t in TB]; on(RAIL, 1); on(BAN, 1); on(WB, 1); on(FT, 1)
    for i, D_ in enumerate(DL):
        t0 = POUR + 2 + (0, 3, 6)[i]; k = ss((f - t0) / 9); setcol(D_.m, mixcol(PALE, CC[i], k)); sq = .07 * math.sin(ch + i * 2.1); pop = .16 * bump(f, t0 + 7, 7); a = ss((f - 806) / 5) * (1 - ss((f - 814) / 6)); D_.at(DP[i] + V((0, 0, .02 * math.sin(ch + i) + .07 * pop)), (0, 0, .25 * math.sin(f * .06 + i))); D_.shape((1 + sq, 1 + sq * .6, .92 - sq + pop), 1.4 * i + f * .05, .11, [((.3, -.6, .8), .13, .16), ((-.5, -.2, .9), .12, .14)])
    BO.at(BX - .66, .44, 10); u1 = ss((f - SOAP + 1) / 6); th = ss((f - 818) / 4); kn = .04 * math.sin(f * .7)
    dip = V((BX - .30, -.02, .98 + kn)); hold = V((BX - .24, -.16, 1.34)); hL = dip.lerp(hold, u1).lerp(V((BX - .16, -.10, 1.50)), th).lerp(V((BX - .42, .02, 1.02)), ss((f - 826) / 6)); ch2 = ss((f - NAME + 3) / 5); hL = hL.lerp(V((BX - .40, .20, 1.40)), ch2)
    BO.pose(f, pick(f, "ck_strain", (SOAP + 3, "ck_awe"), (819, "grin"), (POUR + 3, "tn_awe"), (850, "happy"), (NAME - 1, "dl_joy")), nb=True, armL=hL, armR=V((BX - .84, .16, .86 + kn)).lerp(V((BX - 1.06, .20, 1.36)), ch2), head_yaw=.42 * (1 - ch2), head_nod=.10 * (1 - u1) - .06 * u1, head_tilt=.06 * math.sin(f * .35), bob=.045 * abs(math.sin((f - NAME) * .36)) * ch2)
    if f < 819: on(SOP, f >= SOAP - 2); SOP.location = hL + V((.07, -.05, .06 * u1)); SOP.rotation_euler = (0, .25 * math.sin(f * .4), .2)
    else: v = f - 819; p = V((BX - .09, -.15, 1.56)); SOP.location = p + V((.012 * v, .02 * v, .215 * v - .0065 * v * v)); SOP.rotation_euler = (v * .3, v * .35, 0); on(SOP, v < 11)
    for i, b in enumerate(BU): t0 = SOAP + 2 + i * 1.3; v = (f - t0) / 23; x = (-.10, .16, .02, .30, -.20, .10, .24, -.02, .33, -.14, .20, .06)[i]; on(b, 0 < v < 1); b.location = (BX + x + .05 * math.sin(f * .13 + i), -.30 - .02 * i, 1.0 + 1.35 * clamp(v)); show(b, (.045 + .016 * (i % 4)) * min(1, 6 * v) * (1 if v < .93 else 1.25)) if 0 < v < 1 else None
    # colour cans on a rail
    rz = lerp(3.1, 1.62, ss((f - 814) / 11)) + 1.7 * ss((f - 850) / 9); on(RAIL, rz < 3.0); RAIL.location = (BX, -.02, rz)
    for i, (c, s) in enumerate(zip(CAN, STRM)):
        t0 = POUR - 3 + (0, 3, 6)[i]; k = ss((f - t0) / 4) * (1 - ss((f - t0 - 12) / 4)); c.rotation_euler = (1.95 * k, 0, 0); lip = V((BX + (0, -.27, .27)[i], -.02, rz)) + V((0, .012 * math.cos(1.95 * k) * 0 - .0 - .09 * math.sin(1.2 * k), -.02 - .07 * k)); fl = ss((f - t0 - 2) / 3); en = ss((f - t0 - 11) / 4); bot = V((lip.x, lip.y - .02, DP[i].z + .22))
        s.set([(lip.lerp(bot, lerp(en, fl, j / 10))) + V((.004 * math.sin(j + f), 0, 0)) for j in range(11)], .030 + .004 * math.sin(f), tail=1., vis=fl > .03 and en < .95)
    # teacher shows how it is done
    TE.at(BX + .66, .44, -10); cl = .05 + .045 * abs(math.sin(f * .5)); TE.pose(f, pick(f, "happy", (SOAP + 5, "ck_awe"), (826, "smile"), (POUR + 4, "rm_adore"), (NAME - 2, "dl_joy")), nb=True, armL=V((BX + .88, .16, .84)).lerp(V((BX + 1.08, .20, 1.36)), ch2), armR=V((BX + .50, -.12, .845 + .5 * abs(kn))).lerp(V((BX + .44, .20, 1.40)), ch2), head_yaw=-.42 * (1 - ch2), head_tilt=.07 * math.sin(f * .31), bob=.045 * abs(math.sin((f - NAME) * .36 + .8)) * ch2)
    # tubs on the belt; lids plop on
    sp = .022
    for e in WHL: e.rotation_euler = (0, sp * f / .052, 0)
    for i, (t, l) in enumerate(zip(TB, LD)):
        x = BX + 1.16 - .29 * i - .30 + sp * (f - 868); t.location = (x, BY, BZ - .002); t0 = LIDS_ + 2 * i - (6 if i < 3 else 0); u = clamp((f - t0 + 6) / 6); b = bump(f, t0 + 1, 4) * (f >= t0); t.scale = (1.9 * (1 + .10 * b), 1.9 * (1 + .10 * b), 1.9 * (1 - .14 * b)); l.location = (x, BY, BZ + .098 * 1.9 * (1 - .14 * b) + 1.5 * (1 - u * u)); on(l, u > 0); l.scale = (1.9 * (1 + .10 * b),) * 2 + (1.9 * (1 - .14 * b),)
    dr = spring((f - NAME + 7) / 14, 11, 5.5); BAN.location = (BX, YW - .22, lerp(4.4, 2.76, ss((f - NAME + 14) / 8))); on(BAN, f > NAME - 15); BN2.scale = (1, 1, max(.02, dr)); show(STB, .24 * spring((f - NAME + 1) / 12, 10, 5)); burst(TW, f, NAME, (BX, YW - .30, 2.35), .50, .78, .08, 11)
def anim(f):
    [show(q, 0) for q in TW]
    if f < 600: office(f); on(SOP, 0); [on(b, 0) for b in BU]; [s.set(((0, 0, 0), (0, 0, 1)), .01, vis=False) for s in STRM]; TE.at(BX + .76, .42, 0); TE.pose(f, "happy"); [on(l, 0) for l in (*LD, *TB)]; on(BAN, 0); [D_.at(p) for D_, p in zip(DL, DP)]
    else: mixing(f); on(SPI, 0); on(STH, 0)
    camk(f, K1 if f < 600 else K2, 7)
KICKS += [(SPID + 1, .6), (DROP, .4), (SOAP + 4, .5), (POUR + 2, .4), (LIDS_, .3), (NAME, .8)]
if __name__ == "__main__": run2(anim)
