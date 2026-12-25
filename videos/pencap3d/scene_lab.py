# The test lab, and next door the doctor. 643-816 "An international standard even says how much: about eight liters a minute. That buys time to reach a doctor. And ..."
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl
STD, SAYS, MUCH, EIGHT, MINUTE, BUYS, TIME, REACH, DOC, WIPE_ = 660, 689, 706, 714, 748, 763, 772, 788, 797, 808
XD = 3.30              # middle of the doctor's room
LW = T.toon("lb_wall", "#ffffff", tex=tex("pk_lbwall", (1024, 1024), lambda d, S: (d.rectangle((0, 0, *S), fill="#5a56c8"), [d.rounded_rectangle((i * 128 + 4, j * 128 + 4, i * 128 + 124, j * 128 + 124), 14, fill=("#6a68da", "#6462d2", "#7270e0")[(i * 3 + j * 5) % 3]) for i in range(8) for j in range(8)]))); LF = T.toon("lb_floor", "#ffffff", tex=P.tiles("lb_floor", "#bfe6ea", "#7fa9c4", 6, seed=21, cracks=0., stains=2, jit=4)); DW = T.toon("dr_wall", "#ffffff", tex=tex("pk_drwall", (1024, 1024), lambda d, S: (d.rectangle((0, 0, *S), fill="#ffd36a"), [d.rectangle((i * 128, 0, i * 128 + 64, 1024), fill="#ffc954") for i in range(8)], [d.ellipse((i * 128 + 86, j * 128 + 50 + 64 * (i % 2), i * 128 + 106, j * 128 + 70 + 64 * (i % 2)), fill="#fff0b8") for i in range(8) for j in range(-1, 8)]))); DF = T.toon("dr_floor", "#ffffff", tex=P.planks("dr_floor", "#d27a52", "#83402c", 6, joints=True, size=1024)); CRM = trim_mat("#fff6e6"); MINT = sf("lb_mint", "#38c9b4", gloss=.35); NAVY = sf("lb_navy", "#3a3f8a", gloss=.3); ORG = sf("lb_org", "#ff7a2e", gloss=.35)
XP = XD / 2 + .02
box("lw", XP + 3, .1, 9.0, ((XP - 3) / 2, 1.75, 4.4), LW, 0, c=W); box("lf", XP + 3, 7, .1, ((XP - 3) / 2, -1.4, -.05), LF, 0, c=W); box("lsk", XP + 3, .06, .16, ((XP - 3) / 2, 1.68, .08), CRM, 0, c=W); box("lsw", .1, 7, 9.0, (-2.2, -1.4, 4.4), LW, 0, c=W)
box("dw", 4, .1, 9.0, (XP + 2, 1.75, 4.4), DW, 0, c=W); box("df", 4, 7, .1, (XP + 2, -1.4, -.05), DF, 0, c=W); box("dsk", 4, .06, .16, (XP + 2, 1.68, .08), CRM, 0, c=W); box("dsw", .1, 7, 9.0, (XP + 3.6, -1.4, 4.4), DW, 0, c=W)
box("part", .14, 3.2, 9.0, (XP, .10, 4.4), CRM, 0, c=W); box("parte", .20, .10, 9.0, (XP, -1.52, 4.4), ORG, .02, c=W)
# ---- lab: blower, giant cap, flow tube with a ball
BZ = .46; box("bn", 1.30, .56, .07, (0, 0, BZ - .035), CRM, .02, c=W); box("bnb", 1.16, .46, BZ - .07, (0, .02, (BZ - .07) / 2), NAVY, .02, c=W); [box(f"bnd{i}", .34, .02, .26, ((i - 1) * .38, -.222, .20), MINT, .015, c=W) for i in range(3)]; [T.ell(f"bnk{i}", (.02, .02, .02), ((i - 1) * .38, -.245, .28), GLD, c="noline", seg=12, rings=8) for i in range(3)]
BX = _em("blow"); BX.location = (0, 0, BZ); A(BX, box("blb", .56, .42, .24, (0, 0, .12), ORG, .04), .010); A(BX, _cyl("blr", .25, .04, (0, 0, .25), STEEL2), .008); q = _cyl("blg", .085, .02, (-.12, -.213, .125), HOLE, (math.pi / 2, 0, 0)); q.parent = BX; FAN = _em("fan"); FAN.parent = BX; FAN.location = (-.12, -.226, .125); [setattr(A(FAN, box(f"fnb{i}", .13, .006, .032, (0, 0, 0), STEEL2, .003), 0), "rotation_euler", (0, i * math.pi / 3, 0)) for i in range(3)]; q = torus("blt", .092, .012, (-.12, -.222, .125), (math.pi / 2, 0, 0), STEEL2, c="noline", seg=36, rs=8); A(BX, q, .005); LEV = _em("lev"); LEV.parent = BX; LEV.location = (.14, -.215, .10); A(LEV, rod("levr", V((0, 0, 0)), V((0, -.03, .11)), .012, STEEL2, c="noline"), .3); A(LEV, T.ell("levk", (.026,) * 3, (0, -.03, .12), RED, c="noline", seg=14, rings=10), .005)
RC, LC = .24, .48; CP = cap("cp", RC, LC, True, None, .010); CP.location = (0, 0, BZ + .27); CP.rotation_euler = (0, 0, -.5); TZ0 = BZ + .27 + LC; TH = 1.02; RT = .118
GLS = T.flat("glass", "#dff6ff", .9, .22); q = _cyl("tb", RT, TH, (0, 0, TZ0 + .05 + TH / 2), GLS); q.visible_shadow = False
for z in (TZ0 + .03, TZ0 + .05 + TH): A(_em(f"tc{z:.2f}"), _cyl(f"tcc{z:.2f}", RT + .035, .06, (0, 0, z), STEEL2), .008)
for s in (-1, 1): q = rod(f"tbe{s}", V((s * RT, 0, TZ0 + .05)), V((s * RT, 0, TZ0 + .05 + TH)), .007, INKT, c="noline"); q.visible_shadow = False
zq = lambda n: TZ0 + .13 + (TH - .22) * n / 10            # height of a mark
SCL = _em("scl"); A(SCL, box("sclb", .15, .03, TH, (RT + .125, .0, TZ0 + .05 + TH / 2), WHT, .01), .008)
for n in range(0, 11, 2): q = picture(f"nm{n}", tex(f"pk_n{n}", (160, 110), lambda d, S, n=n: (d.rectangle((0, 0, *S), fill="#ffd21f" if n == 8 else "#fffaf0"), word(d, S, str(n), "#e2332f" if n == 8 else "#2a2240", .92, -.02))), .115, .080, (RT + .135, -.020, zq(n)), SCL)
for n in range(11): q = box(f"tk{n}", .035 if n % 2 == 0 else .022, .006, .009, (RT + .058, -.018, zq(n)), INKT, 0, c="noline")
BALL = T.ell("ball", (.088,) * 3, (0, 0, zq(0)), sf("ball", "#ffd21f", gloss=.6), c="noline", seg=28, rings=18); _hull(BALL, .008, taper=0); ARW = _em("arw"); A(ARW, T.mesh_obj("arwm", (lambda bm: (bm.faces.new([bm.verts.new(p) for p in ((0, 0, 0), (.13, 0, .075), (.13, 0, -.075))]), bm)[1])(bmesh.new()), RED, "noline", smooth=False), 0); A(ARW, box("arwb", .10, .012, .05, (.17, .004, 0), RED, 0), 0)
SG = sign("lmin", "8 L / min", .98, .24, "#e2332f", "#fff6c8", GLD, .70, .03); SG.location = (0, .15, TZ0 + TH + .36); [A(SG, rod(f"sgr{k}", V((k * .36, .02, .14)), V((k * .36, .02, 6.5)), .010, INKT, c="noline"), 0) for k in (-1, 1)]; BLB = [bulb(f"sb{i}", (-.45 + .10 * i, -.045, .155), .024, SG) for i in range(10)] + [bulb(f"sc{i}", (-.45 + .10 * i, -.045, -.155), .024, SG) for i in range(10)]
# ---- the standard: a long paper with the drawing of a cap, unrolls on the wall; a globe; a clock with one hand
def paper(d, S):
    w, h = S; u = w / 100; ink = "#2a2240"; d.rectangle((0, 0, w, h), fill="#fffbee"); d.rectangle((4 * u, 4 * u, w - 4 * u, h - 4 * u), outline="#3f7fe0", width=int(2 * u))
    d.rounded_rectangle((28 * u, 34 * u, 72 * u, 100 * u), int(7 * u), fill="#3f8cff", outline=ink, width=int(2.5 * u)); d.ellipse((28 * u, 24 * u, 72 * u, 46 * u), fill="#a9ccff", outline=ink, width=int(2.5 * u)); d.ellipse((40 * u, 29 * u, 60 * u, 41 * u), fill=ink)
    for x in (43, 50, 57): d.line((x * u, 26 * u, x * u, 13 * u), fill="#e2332f", width=int(2.5 * u)); d.polygon([(x * u, 9 * u), ((x - 3) * u, 15 * u), ((x + 3) * u, 15 * u)], fill="#e2332f")
    d.line((80 * u, 34 * u, 80 * u, 100 * u), fill=ink, width=int(1.5 * u)); [d.line((77 * u, (34 + 11 * i) * u, 83 * u, (34 + 11 * i) * u), fill=ink, width=int(1.5 * u)) for i in range(7)]; [d.line((14 * u, (114 + 7 * i) * u, (60 if i == 2 else 86) * u, (114 + 7 * i) * u), fill="#8d94c8", width=int(2 * u)) for i in range(3)]; d.ellipse((66 * u, 122 * u, 88 * u, 144 * u), fill="#22b35a", outline=ink, width=int(2 * u)); d.line((71 * u, 133 * u, 76 * u, 138 * u, 84 * u, 127 * u), fill="#ffffff", width=int(3 * u), joint="curve")
PPR = _em("ppr"); PPR.location = (-.60, 1.66, 2.62); PSH = _em("psh"); PSH.parent = PPR; picture("psp", tex("pk_paper", (600, 900), paper), .62, .93, (0, 0, -.465), PSH); PBT = _em("pbt"); PBT.parent = PPR; A(PBT, rod("pbr", V((-.36, 0, 0)), V((.36, 0, 0)), .030, GLD, c="noline"), .20); A(PPR, rod("ptr", V((-.38, 0, 0)), V((.38, 0, 0)), .034, GLD, c="noline"), .20)
CK = _em("ck"); CK.location = (.80, 1.64, 1.74); A(CK, _cyl("ckf", .26, .06, (0, 0, 0), MINT, (math.pi / 2, 0, 0)), .011); A(CK, _cyl("ckw", .215, .02, (0, -.035, 0), WHT, (math.pi / 2, 0, 0)), 0); CKH = _em("ckh"); CKH.parent = CK; A(CKH, box("ckhb", .020, .012, .18, (0, -.055, .075), RED, .005), 0); q = T.ell("ckc", (.024, .014, .024), (0, -.06, 0), INKT, c="noline", seg=14, rings=8); q.parent = CK
for i in range(12): a = math.tau * i / 12; q = box(f"ckt{i}", .014, .01, .040 if i % 3 == 0 else .022, (.180 * math.sin(a), -.05, .180 * math.cos(a)), INKT, 0, c="noline"); q.rotation_euler = (0, a, 0); q.parent = CK
GLB = _em("glb"); GLB.location = (1.08, 1.05, 0); A(GLB, rod("gls", V((0, 0, 0)), V((0, 0, .62)), .03, GLD, c="noline"), .2); A(GLB, _cyl("glf", .16, .04, (0, 0, .02), GLD), .008); GS = _em("gs"); GS.parent = GLB; GS.location = (0, 0, .86); GS.rotation_euler = (0, .35, 0); A(GS, T.ell("glo", (.22,) * 3, (0, 0, 0), sf("sea", "#3fa0ff", gloss=.4), c="noline", seg=40, rings=24), .010)
for i, (la, lo, r) in enumerate(((20, 0, .11), (-15, 40, .09), (35, 80, .10), (0, 130, .10), (40, 175, .11), (-25, 215, .08), (15, 270, .12), (-35, 310, .07))): n = V((math.cos(D2(la)) * math.cos(D2(lo)), math.cos(D2(la)) * math.sin(D2(lo)), math.sin(D2(la)))); q = T.ell(f"ld{i}", (r, r * .75, .03), n * .203, sf("land", "#5fc25a"), c="noline", seg=20, rings=10); q.rotation_mode = "QUATERNION"; q.rotation_quaternion = n.to_track_quat("Z", "Y"); q.parent = GS
CLP = []
for i in range(3): e = _em(f"cl{i}"); A(e, box(f"clb{i}", .17, .014, .22, (0, 0, 0), WOODP, .008), .007); A(e, box(f"clp{i}", .145, .006, .18, (0, -.011, -.008), WHT, 0), 0); [A(e, box(f"cll{i}{k}", .09, .004, .008, (.015, -.0155, .045 - .04 * k), BLU, 0), 0) for k in range(3)]; A(e, box(f"clc{i}", .06, .02, .025, (0, -.012, .10), STEEL2, .004), .004); CLP.append(e)
TA = [Tiny(f"ta{i}", "air", legs=False) for i in range(3)]
# ---- doctor's room
box("dbk", .74, .44, .06, (XD + .62, .95, .62), WOODP, .02, c=W); box("dbb", .66, .36, .58, (XD + .62, .97, .30), MINT, .01, c=W); [T.ell(f"apl{i}", (.05, .05, .048), (XD + .50 + .10 * i, .90, .70), (COL["r"], COL["g"])[i % 2], c="noline", seg=18, rings=12) for i in range(2)]
q = _em("mcr"); q.location = (XD + .42, 1.66, 2.56); A(q, _cyl("mcc", .27, .05, (0, 0, 0), WHT, (math.pi / 2, 0, 0)), .011); [A(q, box(f"mcb{k}", (.34, .11)[k], .03, (.11, .34)[k], (0, -.035, 0), COL["g"], .005), 0) for k in (0, 1)]
q = _em("eye"); q.location = (XD + .20, 1.66, 1.78); A(q, box("eyb", .56, .04, .78, (0, 0, 0), sf("eyf", "#ff7f5c"), .02), .010); picture("eyp", tex("pk_eye", (500, 700), lambda d, S: (d.rectangle((0, 0, *S), fill="#fffdf4"), [d.ellipse((250 + (j - i / 2) * (150 - 26 * i) - (46 - 8 * i), 90 + 125 * i - (46 - 8 * i), 250 + (j - i / 2) * (150 - 26 * i) + (46 - 8 * i), 90 + 125 * i + (46 - 8 * i)), outline="#2a2240", width=22 - 3 * i) for i in range(5) for j in range(i + 1)])), .48, .70, (0, -.028, 0), q)
VWD = emit_tex("dr_view", tex("pk_drview", (512, 512), lambda d, S: ([d.line((0, y, 512, y), fill=tuple(int(lerp(a, b, y / 512)) for a, b in zip((90, 185, 245), (215, 242, 255)))) for y in range(512)], [d.ellipse((x - r, y - r * .6, x + r, y + r * .6), fill="#ffffff") for x, y, r in ((120, 130, 60), (180, 150, 50), (380, 90, 55), (430, 105, 40))], [d.ellipse((x - r, 512 - r * .9, x + r, 512 + r), fill=c) for x, r, c in ((90, 200, "#58b85c"), (340, 240, "#46a354"), (520, 160, "#74c860"))])), 1.05)
def window(n, x, z, w, h, mat, yb=1.70):
    q = box(n + "v", w, .02, h, (x, yb, z), mat, 0, c="noline"); uvplane(q); q.visible_shadow = False
    for a, b, l, m in ((0, h / 2, w + .16, .09), (0, -h / 2, w + .22, .09), (-w / 2, 0, .09, h), (w / 2, 0, .09, h), (0, 0, .045, h), (0, 0, w, .045)): box(f"{n}{a:.2f}{b:.2f}{l:.2f}", l, .07, m, (x + a, yb - .03, z + b), CRM, .008, c=W)
def flask(n, x, y, z, col, kind=0, k=1.):
    e = _em(n); e.location = (x, y, z); m = sf("fl" + col[1:], col, gloss=.6); pr = ([(0, 0), (.085, 0), (.095, .02), (.035, .15), (.030, .21), (0, .21)], [(0, 0), (.05, .01), (.085, .07), (.05, .135), (.028, .15), (.028, .22), (0, .22)], [(0, 0), (.060, 0), (.062, .20), (0, .20)])[kind]
    A(e, lathe(n + "b", [(r * k, h * k) for r, h in pr], m, "noline", 28, smooth=kind == 1), .008); A(e, _cyl(n + "c", (.034, .032, .066)[kind] * k, .03 * k, (0, 0, pr[-1][1] * k + .012 * k), (WOODP, WOODP, CRM)[kind]), .006)
window("dwi", XD - .82, 1.86, .84, 1.0, VWD)
for s in (-1, 1): drape(f"dcu{s}", XD - .82 + s * .56 - .13, XD - .82 + s * .56 + .13, 1.60, 1.28, 2.50, 2, .035, COL["r"], hem=False)
rod("dcr", V((XD - 1.60, 1.58, 2.52)), V((XD - .06, 1.58, 2.52)), .022, GLD)
box("cob", .98, .50, .16, (XD - .62, 1.24, .52), COL["p"], .05, c=W); box("cot", .98, .50, .08, (XD - .62, 1.24, .64), WHT, .03, c=W); box("cop", .26, .40, .10, (XD - 1.00, 1.24, .72), BLU, .04, c=W); [box(f"col{a}{b}", .06, .06, .46, (XD - .62 + a * .42, 1.24 + b * .18, .23), STEEL2, .01, c=W) for a in (-1, 1) for b in (-1, 1)]
box("dsh", .92, .24, .05, (XD + .84, 1.58, 1.46), WOODP, .01, c=W); [flask(f"df{i}", XD + .50 + .17 * i, 1.55, 1.485, ("#e2433a", "#3fa0ff", "#22b35a", "#ffb01f", "#8a4fd0")[i], (2, 0, 2, 1, 2)[i], .95) for i in range(5)]
q = _em("hrt"); q.location = (XD + .98, 1.66, 2.18); A(q, box("hrf", .46, .04, .56, (0, 0, 0), BLU, .02), .010); picture("hrp", tex("pk_heart", (400, 500), lambda d, S: (d.rectangle((0, 0, *S), fill="#ffeef0"), d.ellipse((70, 120, 215, 265), fill="#e8313f"), d.ellipse((185, 120, 330, 265), fill="#e8313f"), d.polygon([(82, 232), (318, 232), (200, 390)], fill="#e8313f"), d.line((20, 255, 130, 255, 160, 200, 200, 310, 232, 235, 255, 255, 380, 255), fill="#ffffff", width=16, joint="curve"))), .38, .48, (0, -.028, 0), q)
q = T.cyl("rug", .92, .018, (XD - .06, .12, .010), COL["g"], c="noline", seg=64); q.scale.y *= .62; _hull(q, .010, taper=0); q = T.cyl("rug2", .72, .010, (XD - .06, .12, .022), CRM, c="noline", seg=64); q.scale.y *= .60; q = T.cyl("rug3", .60, .010, (XD - .06, .12, .028), COL["g"], c="noline", seg=64); q.scale.y *= .58
for n, x, y, z in (("dl", XD + .05, .75, 2.52), ("ll", -.98, .60, 2.62), ("lr", 1.08, .60, 2.62)): e = _em(n); e.location = (x, y, z); A(e, rod(n + "r", V((0, 0, .15)), V((0, 0, 6.2)), .010, INKT, c="noline"), 0); A(e, lathe(n + "s", [(.05, .17), (.22, 0), (.21, 0), (.04, .155)], RED if n == "dl" else MINT, "noline", 32), .009); q = T.ell(n + "g", (.08, .08, .065), (0, 0, .01), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=18, rings=10); q.parent = e
# ---- lab: tiled lower wall, windows, shelves full of glass, pipes
box("lwb", XP + 2.2, .04, .86, ((XP - 2.2) / 2, 1.68, .56), T.toon("lb_band", "#ffffff", tex=P.tiles("lb_band", "#8fe3dc", "#5aa9b8", 8, seed=5, cracks=0., stains=0, jit=3)), 0, c=W); box("lwt", XP + 2.2, .08, .06, ((XP - 2.2) / 2, 1.66, 1.01), CRM, .01, c=W)
window("lw1", 0, 4.55, 1.10, 1.25, VWD)
for r_, (x, z, w, n) in enumerate(((-1.02, 4.95, .86, 4), (-1.02, 4.25, .86, 4), (1.02, 4.95, .86, 4), (1.02, 4.25, .86, 4), (0., 3.36, 2.9, 12), (-1.35, 1.52, .72, 3), (1.36, 2.30, .62, 3))):
    box(f"ls{r_}", w, .26, .05, (x, 1.58, z), WOODP, .01, c=W)
    for i in range(n): c = ("#ff5a4f", "#ffc21f", "#22c36a", "#ff6fa3", "#38d0ff", "#ff8a1f", "#b06cf0")[(i * 3 + r_ * 2) % 7]; flask(f"lf{r_}{i}", x - w / 2 + w * (i + .5) / n, 1.55, z + .025, c, (i + r_) % 3, 1.0 + .35 * ((i * 7 + r_) % 3) / 2)
for i, (x, c) in enumerate(((-1.62, ORG), (1.60, ORG))): q = rod(f"pp{i}", V((x, 1.56, .0)), V((x, 1.56, 8)), .055, c, c="noline"); _hull(q, .16, taper=0); [A(_em(f"ppf{i}{k}"), _cyl(f"ppg{i}{k}", .080, .07, (x, 1.56, 1.2 + 1.25 * k), GLD), .008) for k in range(5)]
q = rod("pph", V((-1.62, 1.60, 3.02)), V((1.60, 1.60, 3.02)), .045, ORG, c="noline"); _hull(q, .16, taper=0)
for x in (-.55, .62): q = torus(f"vlv{x}", .10, .018, (x, 1.50, 3.02), (math.pi / 2, 0, 0), RED, c="noline", seg=36, rs=10); _hull(q, .008, taper=0); [setattr(box(f"vls{x}{k}", .19, .015, .022, (x, 1.50, 3.02), RED, 0, c="noline"), "rotation_euler", (0, k * math.pi / 2, 0)) for k in range(2)]
q = _em("plt"); q.location = (XD - 1.32, .95, 0); A(q, lathe("plp", [(0, 0), (.13, 0), (.17, .28), (.14, .28), (0, .24)], RED, "noline", 32), .010); [A(q, setattr_ := T.ell(f"plv{i}", (.06, .03, .24), (.13 * math.cos(i * 1.26), .13 * math.sin(i * 1.26), .50), COL["g"], c="noline", seg=18, rings=12), .008) or setattr(setattr_, "rotation_euler", (.45 * -math.sin(i * 1.26), .45 * math.cos(i * 1.26), 0)) for i in range(5)]
def hourglass(n, h=.30):
    e = _em(n); r = h * .27
    for z in (-h / 2, h / 2): A(e, _cyl(f"{n}p{z:.2f}", r * 1.25, h * .09, (0, 0, z), WOODP), .007)
    for s in (-1, 1): A(e, rod(f"{n}r{s}", V((s * r * 1.08, 0, -h / 2)), V((s * r * 1.08, 0, h / 2)), .009, GLD, c="noline"), .25)
    g = lathe(n + "g", [(r * .9, -h * .45), (r * .92, -h * .30), (r * .10, 0), (r * .92, h * .30), (r * .9, h * .45)], T.flat("glass2", "#c9efff", 1.0, .45), "noline", 32, smooth=True); g.parent = e; g.visible_shadow = False; m = sf("sand", "#ffb52e")
    t = lathe(n + "t", [(0, .0), (r * .09, .008), (r * .80, h * .29), (0, h * .29)], m, "noline", 28); t.parent = e; b = lathe(n + "b", [(0, 0), (r * .84, 0), (r * .70, h * .10), (0, h * .24)], m, "noline", 28); b.parent = e; b.location = (0, 0, -h * .455); q = rod(n + "s", V((0, 0, -h * .40)), V((0, 0, 0)), .005, m, c="noline"); q.parent = e; return e, t, b
HG, HGT, HGB = hourglass("hg", .27)
finish_uv()
# ---------------- cast
INS = [grown(6), grown(5)]; [coat(a.ch) for a in INS]; BO, DC = boss(), doctor()
STH = torus("sth", .085, .010, (0, 0, 0), (0, 0, 0), INKT, c="noline", seg=32, rs=8); STC = _cyl("stc", .030, .018, (0, 0, 0), STEEL2); _hull(STC, .005, taper=0); STR = [T.mesh_obj(f"str{i}", T.bm_cyl(1, 1, 10), INKT, "noline") for i in range(2)]
WP = T.mesh_obj("wipe", T.bm_sphere(1, 48, 24), T.flat("wipeb", "#3fa0ff"), "noline"); WP.visible_shadow = False; _hull(WP, .05, taper=0)
def anim(f):
    w = math.sin(f * .33); run_ = ss((f - 692) / 8)
    for t in TA: t.hide()
    show(WP, 0); gain(1, 1, 1)
    # ---- lab
    lev = ss((f - SAYS - 1) / 4); LEV.rotation_euler = (.95 - .85 * lev, 0, 0); FAN.rotation_euler = (0, .9 * max(0, f - SAYS - 3) * run_, 0); BX.location = (.004 * math.sin(f * 2.3) * run_, 0, BZ)
    u = ss((f - 697) / (EIGHT - 697)); n = 8 * u + 1.1 * math.exp(-max(0, f - EIGHT) / 6) * math.sin((f - EIGHT) * .55) * (f > EIGHT) + .10 * math.sin(f * .45) * (f > EIGHT); BALL.location = (.006 * math.sin(f * .9) * run_, 0, zq(max(n, 0) * 1.0)); BALL.rotation_euler = (0, f * .2 * run_, 0)
    ak = ss((f - EIGHT + 1) / 3); ARW.location = (RT + .235 + .025 * abs(math.sin(f * .25)), -.03, zq(8)); show(ARW, ak * (1 + .5 * math.exp(-max(0, f - EIGHT) / 3)))
    on = f >= EIGHT; [lit(b, on and (f // 5 + i) % 3 != 0) for i, b in enumerate(BLB)]; k = ss((f - 700) / 7); SG.location = (0, .15, TZ0 + TH + .36 + 5.2 * (1 - k) + .05 * math.exp(-max(0, f - 706) / 5) * math.sin((f - 706) * .7) * (f > 706)); SG.scale = (1 + .08 * bump(f, EIGHT + 2, 6),) * 3
    un = ss((f - 652) / 11); wob = .03 * math.exp(-max(0, f - 663) / 6) * math.sin((f - 663) * .8) * (f > 663); PSH.scale = (1, 1, max(.02, un + wob)); PBT.location = (0, -.01, -.93 * max(.02, un + wob))
    GS.rotation_euler = (0, .35, f * .055); CKH.rotation_euler = (0, math.tau * ss((f - 722) / 30), 0); CK.scale = (.82 + .07 * bump(f, 736, 16) + .10 * bump(f, 752, 4),) * 3
    for i, t in enumerate(TA):            # the air that goes through: small puffs whirl up in the tube
        v = ((f - 696) / 22 + i / 3) % 1; up = (f - 696) / 22 + i / 3 >= 1 - .001 + 0 * i
        if f > 698 and up: zz = lerp(TZ0 - .02, BALL.location.z - .12, v); a = f * .35 + i * 2; t.pose(f, V((.028 * math.cos(a), .02 * math.sin(a) - .02, zz - .02)), "dl_joy", yaw=0, k=.26 * min(1, v * 5) * min(1, (1 - v) * 6), sq=1.25, nar=.85, legs=0, aL=(.20, -.08, .52), aR=(-.20, -.08, .52), nb=True)
    ck = lambda t: .05 * abs(math.sin((f - t) * .32)) * (t < f < t + 28)
    for i, a in enumerate(INS):
        x, y, yw = ((-.60, .42, 26), (.62, .40, -26), (.36, 1.18, -10))[i]; hp = ck(EIGHT + i * 2); look = ss((f - 652) / 8) * (1 - ss((f - 684) / 8)); a.at(x, y, yw)
        ex = ("smile", "skeptical", "smile")[i] if f < 650 + i * 3 else ("tn_awe", "pt_ooh", "tn_awe")[i] if f < 684 else ("smile", "tn_down", "smile")[i] if f < 699 else ("tn_awe", "pt_ooh", "tn_awe")[i] if f < EIGHT else ("dl_joy", "grin", "happy")[i] if f < EIGHT + 30 else ("smile", "happy", "tn_glad")[i]
        if i == 0: free, cs = "L", "R"
        else: free, cs = "R", "L"
        sx = 1 if cs == "L" else -1; cw = W3(a, (sx * .13, -.30, .72)); e = CLP[i]; e.location = cw + V((0, 0, .06 + hp)); e.rotation_euler = (-.25, 0, a.yaw + .1 * w * (f > EIGHT))
        g = W3(a, (-sx * .20, -.12, .56)); g2 = W3(a, (-sx * .24, -.18, 1.24))
        fh = g.lerp(V((LEV.location.x + .01, -.27, BZ + .10 + .115)), ss((f - SAYS + 7) / 6) * (1 - ss((f - SAYS - 5) / 6))) if i == 1 else g.lerp(V((-.40, 1.0, 1.42)) if 0 else W3(a, (-sx * .10, -.32, 1.08)), look) if i == 0 else g
        fh = fh.lerp(g2 + V((0, 0, hp)), ss((f - EIGHT - i) / 5) * (1 - ss((f - EIGHT - 30) / 8))); reach = ss((f - SAYS + 7) / 6) * (1 - ss((f - SAYS - 5) / 6)) if i == 1 else 0
        if reach: a.at(lerp(x, .44, reach), lerp(y, .12, reach) if 0 else y, yw)
        a.pose(f + i * 11, ex, **{"arm" + free: fh, "arm" + cs: cw + V((0, .0, -.03 + hp))}, head_yaw=(-.55, .35, -.1)[i] * look + (.12, -.12, 0)[i], head_nod=-.22 * look - .12 * ss((f - 700) / 8) + .10 * bump(f, 744, 8), lean=.10 * reach, bob=hp, head_tilt=.05 * math.sin(f * .2 + i * 2))
    # ---- next door: he strolls in with his hourglass, breathing in small puffs
    X0, X1 = XD - 1.10, XD - .30; u = max(0, min(1, (f - 752) / 42)); d = (X1 - X0) * (u if u < .85 else .85 + .15 * ss((u - .85) / .15) * 1.0); m = ss((f - 752) / 4) * (1 - ss((f - 789) / 6)); x = X0 + d; y = .22; hg = V((x + .13, y - .32, .84 + .012 * w)); meet = ss((f - 792) / 6)
    yw = lerp(38, 30, meet); ex = "smile" if f < 768 else "happy" if f < 776 else "smile" if f < DOC - 4 else "dl_joy"; BO.at(x, y, yw); ar = W3(BO, (-.17, -.27, .70)); al = W3(BO, (.18, -.05 - .08 * math.sin(d / .33 * math.pi) * m, .55)); walk(BO, f, x, y, yw, d, m, expr=ex, armL=al, armR=ar, head_tilt=.05 * w, head_nod=.10 * bump(f, DOC, 6)) if m > .001 else BO.pose(f, ex, armL=al, armR=ar, head_tilt=.05 * w, head_nod=.10 * bump(f, DOC, 6))
    hl = BO.ch.hand_world("R"); HG.location = hl + V((.0, -.050, .03)); HG.rotation_euler = (0, .10 * w * m, 0); s_ = max(0, min(1, (f - 750) / 90)); HGT.scale = ((1 - s_) ** .5,) * 2 + (1 - s_,); HGB.scale = (.7 + .3 * s_, .7 + .3 * s_, .25 + .75 * s_); kp = 1 + .25 * bump(f, TIME, 7); HG.scale = (kp,) * 3
    for i in range(3):               # each breath a small puff
        t0 = 757 + i * 15; v = (f - t0) / 15
        if 0 < v < 1: p = mouth(BO, -.40, .0, .05) + V((.08 + (.22, .22, .03)[i] * v, -.02 - .16 * v, (.10 * v * v, .10 * v * v, .52 * v)[i] - .06)); TA[i].pose(f, p, "smile", yaw=20, k=.30 * min(1, v * 4) * min(1, (1 - v) * 5), legs=0, nb=True)
    gr = ss((f - 779) / 6); DC.at(XD + .36, .24, lerp(-14, -34, gr)); wave = V((XD + .14, .02, 1.12 + .06 * math.sin(f * .55))); sp = ss((f - DOC + 5) / 6); tc_ = BO.ch.hand_world("L") if 0 else V((x + .045, y - .165, .66)); rr_ = W3(DC, (-.19, -.12, .56)); rh = rr_.lerp(wave, gr).lerp(V((x + .20, y - .17, .67)), sp)
    DC.pose(f, "smile" if f < 778 else "tn_glad" if f < DOC - 4 else "happy", armR=rh, armL=W3(DC, (.19, -.12, .56)), lean=.05 + .06 * sp, head_nod=.10 * sp, head_tilt=.05 * math.sin(f * .3), head_yaw=-.15)
    nk = DC.ch.torso.matrix_world @ V((0, -.02, .16)); STH.location = nk; STH.rotation_euler = (.45, 0, DC.yaw); ch_ = W3(DC, (.03, -.14, .68)).lerp(DC.ch.hand_world("R") + V((-.05, -.01, .0)), max(gr * 0, sp)); STC.location = ch_; STC.rotation_euler = (math.pi / 2, 0, D2(60) * sp); a_ = W3(DC, (0, -.11, .80)); md = (a_ + ch_) / 2 + V((0, -.02, -.05 * sp)); T.stick(STR[0], a_, md, .008); T.stick(STR[1], md, ch_, .008)
    fl = lambda: V((0, 0, 1.3)); fd = lambda: V((XD, .1, 1.0))
    cams(f, [(643, 0, 650, (-.25, -3.6, 4.5), (0, .4, 4.6), 46, (-.35, -3.8, 3.3), (0, .3, 3.2), 46, 0, 4.5, fl, 0), (643, 11, 700, (-.75, -4.25, 1.95), (0, .25, 1.45), 46, (.50, -4.05, 1.48), (.02, .2, 1.40), 46, .8, 4.5, fl, .3), (690, 24, 758, (.58, -3.50, 1.50), (.06, .1, 1.60), 46, (-.06, -3.22, 1.72), (.06, .1, 1.58), 46, -.8, 4.5, fl, 0),
             (748, 20, 817, (XD - .24, -4.15, 1.26), (XD - .14, .2, 1.04), 45, (XD + .06, -2.95, 1.16), (XD + .04, .2, .99), 45, .8, 4.5, fd, 0)])
    if f >= WIPE_:                         # a drop of ink takes over the picture
        v = (f - WIPE_) / 9; m4 = cam.matrix_world; p = m4 @ V((lerp(.10, 0, ss(v)), lerp(1.0, 0, ss(v)), -1.6)); WP.location = p; show(WP, lerp(.16, 1.25, ss(v) ** 1.6)); cam.data.dof.use_dof = f < WIPE_ + 4
    elif cam.data.dof: cam.data.dof.use_dof = not os.environ.get("QUICK")
KICKS += [(663, .4), (EIGHT, .7)]
if __name__ == "__main__": run(anim)
