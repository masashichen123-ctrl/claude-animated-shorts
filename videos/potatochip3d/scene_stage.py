# The little theatre: hook and legend. 0-559 "An angry chef did NOT invent potato chips! ... LOVES it!" and 1346-1362 (the giant chip leaves the lens again; 1362 runs straight into 0).
# 559 ends on the closed red curtain, scene_lake begins on the same curtain with the same camera. 1345 (scene_couch) ends on the same chip filling the lens.
import os; os.environ["BLIGHT"] = "stage"
from theatre import *; from theatre import _em, _hull, _cyl
CUR = theatre()
STAMP, SPLIT, THROW, WALK = 35, 60, 90, 97
# ================================================================ painted scenery
def backpic(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ff9a6a"); I = "#4a2440"
    for i in range(0, 13): d.rectangle((i * w / 13, 0, i * w / 13 + w / 26, h), fill="#ffa97a")
    d.rectangle((0, h * .70, w, h), fill="#b8486a"); d.rectangle((0, h * .685, w, h * .71), fill="#ffd86a", outline=I, width=6); [d.rounded_rectangle((w * (.02 + .125 * i), h * .75, w * (.115 + .125 * i), h * .97), 16, fill="#d0607e", outline=I, width=6) for i in range(8)]
    for cx in (.20, .80):
        x0, x1, y0, y1 = w * (cx - .135), w * (cx + .135), h * .20, h * .62; r = (x1 - x0) / 2; d.pieslice((x0 - 22, y0 - 22, x1 + 22, y0 + 2 * r + 22), 180, 360, fill=I); d.rectangle((x0 - 22, y0 + r, x1 + 22, y1 + 22), fill=I); d.pieslice((x0 - 14, y0 - 14, x1 + 14, y0 + 2 * r + 14), 180, 360, fill="#fff0cc"); d.rectangle((x0 - 14, y0 + r, x1 + 14, y1 + 14), fill="#fff0cc"); d.pieslice((x0, y0, x1, y0 + 2 * r), 180, 360, fill="#8fd8ff"); d.rectangle((x0, y0 + r, x1, y1), fill="#8fd8ff")
        z = lambda k: lerp(y0, y1, k); d.polygon([(x0, z(.66)), (x0, z(.48)), (lerp(x0, x1, .3), z(.32)), (lerp(x0, x1, .55), z(.52)), (lerp(x0, x1, .8), z(.38)), (x1, z(.50)), (x1, z(.66))], fill="#58b86a"); d.rectangle((x0, z(.66), x1, y1), fill="#3a8fe0"); [d.arc((lerp(x0, x1, .1 + .27 * k), z(.76 + .08 * (k % 2)), lerp(x0, x1, .3 + .27 * k), z(.82 + .08 * (k % 2))), 200, 340, fill="#d0f0ff", width=9) for k in range(3)]
        d.ellipse((lerp(x0, x1, .52), z(.12), lerp(x0, x1, .74), z(.12) + (x1 - x0) * .22), fill="#ffe25a"); d.rectangle(((x0 + x1) / 2 - 7, y0, (x0 + x1) / 2 + 7, y1), fill="#fff0cc"); d.rectangle((x0, z(.44), x1, z(.44) + 14), fill="#fff0cc")
    x0, x1, y0, y1 = w * .39, w * .61, h * .16, h * .46; d.rectangle((x0, y0, x1, y1), fill="#ffc63a", outline=I, width=9); d.rectangle((x0 + 34, y0 + 34, x1 - 34, y1 - 34), fill="#5a4ac0", outline=I, width=7); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 16; d.ellipse((cx - 92, cy - 30, cx + 92, cy + 62), fill="#ffffff", outline=I, width=7); d.pieslice((cx - 78, cy - 88, cx + 78, cy + 56), 180, 360, fill="#c8d0e8", outline=I, width=7); d.ellipse((cx - 13, cy - 112, cx + 13, cy - 86), fill="#ffd23f", outline=I, width=6)
BY = 1.55; T.box("bkf", (4.6, .05, 3.7), (0, BY, 1.75), tn("st_bk", "#ffffff"), c="noline"); picture("bkp", tex("st_back", (1700, 1320), backpic), 4.55, 3.55, (0, BY - .035, 1.77)); bpy.data.objects["bkp"].data.materials[0] = T.toon("st_bkm", "#ffffff", tex=tex("st_back", (1700, 1320), backpic), shadow=SH, ao=False)
for s in (-1, 1): ib(f"bkb{s}", .10, .12, 3.7, (s * 2.30, BY - .06, 1.75), WOODL, .01, .010)
floor("stf", -4.5, 4.5, 0., 3.2, woodtex("thf", "#e0a058", "#8f5230", 8, True), 1.6); T.box("stb", (9, .1, 6), (0, 3.0, 2.5), tn("st_dark", "#3a2458"), c="noline")
def flat_col(n, x, y, yaw):
    """painted column on a board with a wooden prop behind"""
    def dr(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#ffe6b8"); [d.rectangle((w * (.16 + .19 * i), h * .13, w * (.25 + .19 * i), h * .88), fill="#f2c890") for i in range(4)]; d.rectangle((0, 0, w, h * .10), fill="#ffc63a"); d.rectangle((0, h * .10, w, h * .115), fill="#4a2440"); d.rectangle((0, h * .90, w, h), fill="#ffc63a"); d.rectangle((0, h * .885, w, h * .90), fill="#4a2440")
    e = _em(n); e.location = (x, y, 0); e.rotation_euler = (0, 0, D2(yaw)); ib(n + "b", .46, .05, 2.75, (0, 0, 1.36), WOODL, .008, .011, e); picture(n + "p", tex("st_col", (300, 1500), dr), .43, 2.70, (0, -.034, 1.36), e, d=.008); ir(n + "s", (0, .05, 1.7), (0, .65, -.03), .022, WOODK, .007, e)
flat_col("fl0", -1.50, .72, 12); flat_col("fl1", 1.62, .95, -12)
# hanging board: chandelier on two strings
HA = _em("ha"); HA.location = (0, .95, 3.4)
def chandpic(d, S):
    w, h = S; I = "#4a2440"; d.rectangle((0, 0, w, h), fill="#ffc63a"); d.ellipse((w * .44, h * .55, w * .56, h * .85), fill="#fff0b0", outline=I, width=7)
    for i in range(5): x = w * (.12 + .19 * i); d.rectangle((x - 20, h * .24, x + 20, h * .52), fill="#fffaf0", outline=I, width=6); d.ellipse((x - 17, h * .03, x + 17, h * .23), fill="#ff8a2a", outline=I, width=6)
    d.line((w * .06, h * .54, w * .94, h * .54), fill=I, width=12)
ib("hab", .95, .04, .42, (0, 0, -.72), WOODL, .008, .010, HA); picture("hap", tex("st_chand", (950, 420), chandpic), .91, .38, (0, -.030, -.72), HA, d=.008); [ir(f"has{x}", (x * .32, 0, -.53), (x * .32, 0, .6), .008, INKT, 0, HA) for x in (-1, 1)]
# ================================================================ the long counter
TZ = .665; TW = 1.12
def chk(d, S):
    w, h = S; n = 14
    for i in range(n):
        for j in range(4): d.rectangle((i * w / n, j * h / 4, (i + 1) * w / n, (j + 1) * h / 4), fill=("#fff6e6", "#f0564c")[(i + j) % 2])
ib("cnb", 2 * TW - .10, .46, .62, (0, .0, .31), mk("cnt", "#2f8fd8", gloss=.2), .012, .011); ib("cnt", 2 * TW, .60, .05, (0, 0, TZ - .025), WOODL, .012, .009)
ib("cnc", 2 * TW - .16, .03, .22, (0, -.245, .50), CRE, .008, .008); picture("cncp", tex("st_chk", (1400, 200), chk), 2 * TW - .20, .18, (0, -.266, .50), d=.008); [ib(f"cnp{i}", .36, .03, .24, (-.80 + .40 * i, -.240, .21), mk("cnt2", "#4fb0f0"), .010, .007) for i in range(5)]
BD = V((.62, -.02, TZ + .004)); ib("bd", .34, .24, .028, BD + V((0, 0, .012)), WOODK, .010, .007); BZ = BD.z + .027
# burner and pan
PN = V((.935, -.02, TZ + .10)); lth("bn", [(0, 0), (.105, 0), (.115, .015), (.095, .035), (.085, .075), (.10, .085), (0, .085)], IRONP, (PN.x, PN.y, TZ + .002), .007); FL = [T.ell(f"fl{i}", (.016, .016, .028), (0, 0, 0), T.flat("st_fla", "#ff8a2a"), c="noline", seg=10, rings=8) for i in range(7)]
PAN = _em("pan"); PANM = mk("panm", "#4a4a6a", shade=(.56, .54, .80), gloss=.6); A(PAN, lathe("panb", [(0, 0), (.115, 0), (.150, .050), (.143, .050), (.110, .012), (0, .012)], PANM, "noline", 44), .008); A(PAN, tubeobj("panh", [V((.02, -.135, .040)), V((.05, -.24, .055)), V((.075, -.33, .062))], .014, WOODD, 0), .006); PH = V((.066, -.30, .060)); OIL = lathe("oil", [(0, 0), (.114, 0), (.114, .004), (0, .004)], mk("oil", "#ffd24a", gloss=.6), "noline", 36); OIL.parent = PAN; OIL.location = (0, 0, .013); OIL.visible_shadow = False
# plates, thick fries
P1 = plate("p1"); FR = [fry(f"fr{i}", .070, .27) for i in range(4)]; P2 = plate("p2", .165, .007, mk("plg", "#ffc23a", gloss=.4)); HERO = FR[3]
FS = [((-.0, -.048, .054), .06), ((.0, .048, .054), -.05), ((.01, .0, .132), .10), ((-.005, .0, .211), -.07)]
# potato, knife, slices, salt
class Pot:
    """potato that gets shorter from its right end: cut(c), c = -1.3 .. 1.4 along its length"""
    def __init__(s):
        bm = T.bm_sphere(1, 28, 20); bm.verts.ensure_lookup_table(); F_ = [tuple(v.index for v in f.verts) for f in bm.faces]; c = []
        for v in bm.verts: x, y, z = v.co; q = 1 + .05 * math.sin(3 * x + 1) * math.cos(2.6 * z) + .03 * math.sin(4 * y + 2 * z); c.append((x * 1.40 * q, y * .95 * q, z * .92 * q))
        s.c = np.array(c) * .080; bm.free(); s.r = _em("pot"); s.sk = Skin("pots", len(c), F_, mk("potat", "#d89a54", shade=(.68, .52, .62)), .007, s.r); s.d = T.ell("potc", (1, 1, 1), (0, 0, 0), mk("potin", "#fff0bc", shade=(.80, .68, .62)), c="noline", seg=26, rings=8); s.d.parent = s.r; s.d.visible_shadow = False
    def cut(s, c):
        co = s.c.copy(); k = c * .080; co[:, 0] = np.minimum(co[:, 0], k); s.sk.set(co); w = math.sqrt(max(0, 1 - min(1, abs(c / 1.40)) ** 2)); s.d.location = (k + .0065, 0, 0); s.d.scale = (.0022, .070 * w + 1e-4, .068 * w + 1e-4)
POT = Pot(); PZ = BZ + .070; KN = _em("kn"); A(KN, box("knb", .012, .19, .066, (0, -.10, 0), SILV, .003), .005); A(KN, box("knh", .024, .115, .034, (0, .052, .012), WOODD, .008), .006)
NS = 16; SL, setraw = slices("sl", NS, .056); DM = [(V(p), e) for p, r, e, k in sorted(dome(.105, .105, .060, .056, 3, NS, .42), key=lambda q: q[0][2])]; R_ = random.Random(5); PS = [(V((.075 * math.sqrt((i + .5) / NS) * math.cos(i * 2.4), .075 * math.sqrt((i + .5) / NS) * math.sin(i * 2.4), .030 + .0045 * i)), (R_.uniform(-.25, .25), R_.uniform(-.25, .25), i)) for i in range(NS)]
SHK = _em("shk"); A(SHK, lathe("shkb", [(0, 0), (.040, 0), (.044, .01), (.034, .11), (0, .11)], PLT, "noline", 28), .006); A(SHK, lathe("shkt", [(.034, .108), (.040, .112), (.036, .142), (.018, .156), (0, .158)], SILV, "noline", 28), .005); [setattr(T.ell(f"shkd{i}", (.004, .004, .003), (.014 * math.cos(i * 2.1), .014 * math.sin(i * 2.1), .157), INKT, c="noline", seg=8, rings=6), "parent", SHK) for i in range(3)]; SH0 = V((.80, -.20, TZ + .003))
SA = [T.ell(f"salt{i}", (.0075,) * 3, (0, 0, 0), T.flat("st_salt", "#ffffff"), c="noline", seg=8, rings=6) for i in range(46)]
for o in SA: _hull(o, .0028, taper=0)
SIZ = [puffball(f"siz{i}", [(0, 0, 0, .6), (.42, .1, -.06, .42), (-.40, 0, -.05, .42)], mk("steam", "#ffffff", shade=(.80, .80, .95)), .09, 1., 14) for i in range(7)]; [setattr(o, "visible_shadow", False) for o in SIZ]
SPOT_ = [glow("sp0", (0, -.55, .012), (.62, .42), "#fff0b0", .0, True)]
finish_uv()
# ================================================================ cast, hook props
CH = chef("ch"); GU = dandy("gu"); ST = Steam("steam"); GC = Giant("gc", .018); GSC = .40
STP = _em("stp"); A(STP, lathe("stpb", [(0, 0), (.150, 0), (.155, .012), (.155, .045), (.145, .055), (0, .055)], mk("stpr", "#f0202c", shade=(.62, .36, .56)), "noline", 40), .009); A(STP, lathe("stpw", [(0, .05), (.130, .05), (.130, .085), (.045, .11), (.036, .16), (.055, .21), (.050, .25), (0, .262)], WOODL, "noline", 32, smooth=True), .009); ARM = arm_("arm", "#2f7fe0")
SB = [stars(9, f"fw{i}", c) for i, c in enumerate(("#ffe04a", "#ff6a9a", "#6fe0ff"))]; HRT = [heart(f"hrt{i}") for i in range(4)] if "heart" in globals() else []; CRK = [chip(f"crk{i}", i, .022) for i in range(8)]
MARCH = Go([(0, -1.35), (.60, -1.22), (.84, -.55), (1.29, -.30), (1.30, .30), (1.15, .42), (.62, .42)], WALK, 154, .36)
# ================================================================ camera
CAM0 = ((0, -3.70, 1.26), (0, -1.32, 1.00), 46)
KC = [(-17, (0, -2.04, .72), (0, -1.5, .705), 46), (-12, (0, -2.45, .86), (0, -1.4, .79), 46), (-6, (0, -3.20, 1.10), (0, -1.35, .92), 46), (0, *CAM0), (18, (.02, -3.80, 1.28), (0, -1.32, 1.02), 46), (36, (.05, -3.72, 1.26), (0, -1.32, 1.00), 46), (62, (.04, -3.62, 1.22), (0, -1.32, .98), 46), (92, (0, -4.05, 1.32), (0, -1.2, 1.00), 46), (124, (.03, -6.30, 1.62), (.03, 0, 1.30), 46), (142, (0, -6.05, 1.60), (0, 0, 1.22), 46), (166, (-.42, -3.00, 1.26), (-.46, .2, 1.04), 46), (200, (-.50, -2.62, 1.22), (-.49, .2, 1.02), 46), (222, (-.40, -2.90, 1.26), (-.36, .2, 1.00), 46), (238, (.05, -3.55, 1.34), (.04, .2, 1.00), 46), (258, (.12, -3.50, 1.33), (.12, .2, 1.00), 46), (284, (.50, -2.75, 1.22), (.55, .3, 1.08), 46), (306, (.58, -2.60, 1.20), (.60, .3, 1.08), 47), (326, (.72, -2.60, 1.34), (.74, .2, 1.00), 48), (362, (.80, -2.75, 1.42), (.76, .2, 1.00), 49), (392, (.80, -2.55, 1.40), (.78, .2, .98), 48), (408, (.70, -2.70, 1.40), (.72, .2, 1.00), 49), (434, (.62, -2.45, 1.36), (.66, .2, 1.00), 48), (452, (.38, -3.05, 1.35), (.40, .2, 1.06), 49), (466, (.02, -3.30, 1.32), (.0, .2, 1.02), 48), (486, (-.18, -3.15, 1.28), (-.19, .2, 1.00), 47), (508, (-.22, -3.02, 1.26), (-.23, .2, 1.04), 47), (526, (-.12, -3.60, 1.36), (-.05, .2, 1.12), 49), (544, (.04, -3.70, 1.36), (.0, 0, 1.10), 48), (559, (.0, -3.10, 1.20), (.0, -.75, 1.05), 46)]
KICKS += [(STAMP, 1.0), (213, .7), (302, .5), (467, 1.0), (512, .4)]
def anim(f):
    g = f - TOT if f >= 1346 else f; upd_ = upd
    [show(o, 0) for o in (*SA, *SIZ, *CRK, *HRT, *[q for L in SB for q in L])]; C.ARM_L = .235
    # ---------------- curtain
    CUR.set(lerp(0, 1, ss((g - 90) / 26)) * (1 - ss((g - 540) / 15)), g)
    HA.rotation_euler = (0, .05 * math.sin(g * .07), 0)
    # ================ hook: giant chip in front of the lens
    G0 = V((0, -1.67, .70)); hot = clamp(1 - (g - 104) / 40) if g < 200 else ss((g - 268) / 34) * (1 - ss((g - 514) / 14)); tint(CH, hot)
    hold = g < THROW; jit = (.010 * math.sin(g * 2.1) + .006 * math.sin(g * 3.3)) * (1 - ss((g - 36) / 6)) if g < 60 else 0
    sp = ss((g - SPLIT) / 16); hit = bump(g, STAMP + 1, 4)
    if g < STAMP: GC.whole(True); GC.root.location = G0 + V((jit, 0, .012 * math.sin(g * .5))); GC.root.rotation_euler = (math.pi / 2, .05 * math.sin(g * .23), 0); GC.root.scale = (GSC,) * 3; hl = hr = None
    else:
        base = G0 + V((0, .05 * hit, -.02 * hit)); GC.root.location = (0, 0, 0); GC.root.rotation_euler = (0, 0, 0); GC.root.scale = (1, 1, 1); GC.whole(False)
        for q, h in ((-1, GC.h[0]), (1, GC.h[1])):
            c0 = base + V((q * (.008 + .10 * sp), 0, -.0 * sp)); rot = Euler((math.pi / 2, q * .30 * sp, 0)); M_ = Matrix.Translation(c0) @ rot.to_matrix().to_4x4()
            if g >= THROW:          # dropped: falls flat on the stage and stays there
                t = g - THROW; u = clamp(t / 9); z = lerp(c0.z, .040, u * u); fl = Euler((lerp(math.pi / 2, 0, ss(u)) + .0, q * .30 * (1 - u), q * .5 * u)); bo = .10 * max(0, math.sin(math.pi * clamp((t - 9) / 8))) if t > 9 else 0; M_ = Matrix.Translation((c0.x + q * .10 * u, c0.y - .10 * u, z + bo)) @ fl.to_matrix().to_4x4()
            M_ = M_ @ Matrix.Diagonal((GSC, GSC, GSC, 1)); loc, rq, sc_ = M_.decompose(); h.location = loc; h.rotation_mode = "QUATERNION"; h.rotation_quaternion = rq; h.scale = sc_
    if hold:
        if g < STAMP: rt = GC.root.matrix_basis; gr = [rt @ V((q * .955, .02, .0)) for q in (1, -1)]
        else: upd(); gr = [GC.h[i].matrix_basis @ V((q * .955, .02, 0)) for q, i in ((1, 1), (-1, 0))]
        gr = [p + V((0, .012, 0)) for p in gr]
        ex = pick(g, "pc2_rage", (6, "pc2_yell"), (20, "pc2_rage"), (STAMP + 1, "shock"), (58, "pt_scream"), (80, "pc2_rage")); wob = .02 * math.sin(g * 1.7) * (g < STAMP)
        look = -1 if 62 <= g < 69 else 1 if 69 <= g < 77 else 0
        CH.at(0, -1.35, 0).pose(g, ex, armL=gr[0], armR=gr[1], look=look, head_tilt=wob + .12 * (-ss((g - 60) / 5) + 2 * ss((g - 67) / 5) - ss((g - 75) / 5)), head_nod=.10 * ss((g - 58) / 8) * (1 - ss((g - 80) / 6)) - .06 * hit, bob=.006 * math.sin(g * .9), nb=True)
    elif g < 156:
        u = ss((g - THROW) / 6)
        if g < WALK: CH.at(0, -1.35, 0).pose(g, "pc2_yell", armL=V((.38, -1.62, .70)).lerp(V((.34, -1.40, .98)), u), armR=V((-.38, -1.62, .70)).lerp(V((-.34, -1.40, .98)), u), nb=True)
        else:
            a = 1 - ss((g - WALK) / 7); MARCH.go(CH, g, 0, 0, 6, expr="pc2_rage" if g < 146 else "tn_cross", nb=True, **({} if a <= 0 else {"armL": (.175 + .165 * a, -.05 * a, .53 + .45 * a), "armR": (-.175 - .165 * a, -.05 * a, .53 + .45 * a)}))
    # stamp
    if 24 <= g < 52:
        on(STP, 1); [on(o, 1) for o in ARM]; far = V((1.15, -2.55, 1.02)); hitp = G0 + V((0, -.055, 0)); u = ss((g - 25) / (STAMP - 25)) ** 1.6 if g < STAMP else 1 - ss((g - STAMP - 2) / 12); p = far.lerp(hitp, u); p.z += .10 * math.sin(math.pi * u); STP.location = p; STP.rotation_euler = (math.pi / 2, 0, lerp(.75, 0, u)); upd(); q = STP.matrix_world @ V((0, 0, .235)); pose_arm(ARM, q + V((.95, -.10, -.42)), q)
    else: on(STP, 0); [on(o, 0) for o in ARM]
    if STAMP <= g < STAMP + 26:
        for i, o in enumerate(CRK): t = g - STAMP; a = TAU * (i + .3) / 8; put(o, G0 + V((.016 * t * math.cos(a) + .10 * math.cos(a), -.10 - .010 * t, .20 * math.sin(a) + .030 * t - .0032 * t * t)), (t * .3 + i, t * .2, i), .022)
    # ================ the legend
    CX = .62; CYY = .42; GX = -.50; GYY = .40
    # plate 1 with the thick fries
    s1, s2, s3 = ss((g - 227) / 9), ss((g - 239.5) / 7), ss((g - 248) / 9); px = lerp(GX, .22, s1); px = lerp(px, GX, s2) if g >= 239.5 else px; px = lerp(px, .22, s3) if g >= 248 else px
    dr = bump(g, 214, 4) * .5; P1.location = (px, .0, TZ + .004 + .012 * max(0, math.sin(math.pi * clamp((g - 213) / 6)))); v = (s1 - (lerp(GX, .22, ss((g - 228) / 9)) - GX) / .72) if g < 239 else 0; P1.rotation_euler = (0, .10 * math.sin(math.pi * clamp((g - 235) / 6)) - .10 * math.sin(math.pi * clamp((g - 245) / 6)) + .10 * math.sin(math.pi * clamp((g - 256) / 7)), 0); upd()
    for i, o in enumerate(FR):
        p, a = FS[i]; w = 0 if i < 2 else (i - 1) * .035; k = w * (math.sin(math.pi * clamp((g - 234) / 7)) - math.sin(math.pi * clamp((g - 244.5) / 7)) + math.sin(math.pi * clamp((g - 255) / 8))); q = P1.matrix_world @ V((p[0] + k, p[1], p[2])); o.location = q; o.rotation_euler = (0, 0, a)
    lf = 0.
    if 162 <= g < 214:
        up = ss((g - 162) / 16) * .11 + .055 * ss((g - 192) / 12); lf = up if g < 208 else up * (1 - ((g - 208) / 6) ** 2); a = FS[3][1]; tr = .006 * math.sin(g * 2.3) * (g < 208) * ss((g - 170) / 8); HERO.location = V((px + FS[3][0][0] + tr, FS[3][0][1] - .02 * ss((g - 162) / 12) * (1 if g < 208 else 1 - (g - 208) / 6), TZ + .004 + FS[3][0][2] + lf)); HERO.rotation_euler = (0, .10 * math.sin(g * .23) * ss((g - 170) / 8) * (1 - ss((g - 200) / 8)), a)
    # ---------------- the guest
    armL = armR = None; k_ = {}; lookg = 0; exg = "smug"; gx = GX; gn = 0.; gt = 0.
    if g < 226:
        gp = ss((g - 151) / 9); rl = ss((g - 208) / 5); upd(); hL, hR = (HERO.matrix_world @ V((q * .118, -.0, -.045)) for q in (1, -1)); t0 = V((GX + .24, .14, TZ + .05)), V((GX - .24, .14, TZ + .05)); up_ = V((GX + .30, .16, 1.02)), V((GX - .30, .16, 1.02)); armL, armR = t0[0].lerp(hL, gp), t0[1].lerp(hR, gp)
        if g >= 208: armL, armR = (HERO.matrix_world @ V((0, 0, 0))).lerp(up_[0], 1) if False else V((GX + .118, 0, TZ + .33)).lerp(up_[0], rl), V((GX - .118, 0, TZ + .33)).lerp(up_[1], rl); q = ss((g - 217) / 7); armL, armR = armL.lerp(t0[0], q), armR.lerp(V((GX - .20, .06, TZ + .07)), q)
        exg = pick(g, "smug", (158, "bs_huh"), (172, "ck_strain"), (186, "skeptical"), (192, "ck_strain"), (208, "ip_pout"), (214, "tn_cross"), (220, "smug")); gn = .10 * ss((g - 160) / 10) * (1 - ss((g - 172) / 8))
    elif g < 268:
        rim = lambda x: V((x - .178, .03, TZ + .055)); rest = V((GX - .20, .06, TZ + .07)); hr = rest
        if g < 232: hr = rim(px)
        elif g < 246: hr = rim(lerp(GX, .22, ss((232 - 227) / 9))).lerp(rim(GX), ss((g - 232) / 8))
        elif g < 253: hr = rim(px)
        else: hr = rim(lerp(GX, .22, ss((253 - 248) / 9))).lerp(rest, ss((g - 253) / 8))
        armR = hr; armL = V((GX + .24, .14, TZ + .05)); exg = pick(g, "smug", (238, "skeptical"), (246, "ip_pout"), (256, "smug")); lookg = 1; gt = -.05 * bump(g, 232, 6) - .05 * bump(g, 253, 6)
    elif g < 460: armL, armR = V((GX + .12, .16, TZ + .045)), V((GX - .12, .16, TZ + .045)); exg = pick(g, "smug", (300, "bs_huh"), (340, "shock"), (380, "confused")); lookg = 1; k_ = dict(head_yaw=.35)
    else:
        a0 = V((GX + .12, .16, TZ + .045)), V((GX - .12, .16, TZ + .045)); j = bump(g, 470, 5); exg = pick(g, "confused", (467, "shock"), (484, "bs_huh"), (505, "pt_ooh"), (511, "bs_chewa"), (516, "hh_star"), (534, "rm_adore")); armL, armR = a0; k_ = dict(head_yaw=.30 * (1 - ss((g - 470) / 8)), head_nod=.12 * ss((g - 482) / 8) * (1 - ss((g - 500) / 8)), bob=.03 * j)
    # ---------------- the chef behind the counter
    if g >= 156:
        cx, cy = CX, CYY; eL, eR = V((CX + .22, .16, TZ + .05)), V((CX - .20, .16, TZ + .05)); ex = "tn_cross"; look = 0; kw = {}
        if g < 325:
            rr = lambda x: V((x + .178, .03, TZ + .055)); rest = V((CX - .20, .14, TZ + .05))
            r = rest.lerp(rr(.22), ss((g - 230) / 6)) if g < 239.5 else rr(px) if g < 243 else rr(lerp(.22, GX, ss((243 - 239.5) / 7))).lerp(rr(.22), ss((g - 243) / 8)) if g < 262 else rr(.22).lerp(rest, ss((g - 262) / 8)); eR = r
            ex = pick(g, "tn_cross", (180, "confused"), (212, "shock"), (222, "bs_huh"), (240, "angry"), (247, "shock"), (262, "angry"), (283, "pc2_rage"), (300, "pc2_yell"), (314, "cc_narrow")); look = -1 if g < 275 else 0
            m = ss((g - 278) / 16) * (1 - ss((g - 306) / 10)); shk = .012 * math.sin(g * 2.4) * m; cx += shk; eL = eL.lerp(V((CX + .33, .30, .98)), m); eR = eR.lerp(V((CX - .33, .30, .98)), m); kw = dict(head_tilt=.06 * math.sin(g * 1.9) * m, bob=.012 * m * math.sin(g * 1.3))
            # takes the knife (L) and the potato (R)
            q = ss((g - 314) / 9); eL = eL.lerp(V((CX + .135, .055, BZ + .16)), q); eR = eR.lerp(V((CX - .10, .03, BZ + .085)), q)
        elif g < 374:
            ex = pick(g, "cc_narrow", (330, "pc2_rage"), (352, "pc2_yell"), (366, "pc2_rage"))
        # knife and potato
        c0, c1 = 1.02, -1.02; T0, DT = 328, 2.5; n = clamp((g - T0) / DT, 0, NS); cut = lerp(c0, c1, n / NS); POT.cut(1.42 if g < T0 else cut); ph = (g - T0) / DT % 1 if T0 <= g < T0 + NS * DT else 0; kx = CX + cut * .080 + .016; kz = BZ + .036 + .105 * abs(math.sin(math.pi * ph)) if T0 <= g < T0 + NS * DT else BZ + .105
        rk = V((CX + .165, .02, BZ + .016)); kp = V((kx, -.0, kz))
        if g < 323: KN.location = (CX + .165, -.05, BZ + .012); KN.rotation_euler = (0, math.pi / 2, .0)
        elif g < T0: q = (g - 323) / (T0 - 323); KN.location = V((CX + .165, -.05, BZ + .012)).lerp(V((CX + 1.02 * .08 + .016, 0, BZ + .105)), q); KN.rotation_euler = (0, math.pi / 2 * (1 - q), 0)
        elif g < T0 + NS * DT: KN.location = kp; KN.rotation_euler = (.35 * abs(math.sin(math.pi * ph)), 0, 0)
        else: q = ss((g - T0 - NS * DT) / 7); KN.location = V((CX + c1 * .08 + .016, 0, BZ + .105)).lerp(V((.44, -.20, TZ + .012)), q); KN.rotation_euler = (0, math.pi / 2 * q, 0)
        upd(); kh = KN.matrix_world @ V((0, .06, .012))
        if 323 <= g < 377: eL = V(kh)
        if 323 <= g < 328 + NS * DT: eR = V((CX - .085, .035, BZ + .080)); look = 0
        # the last bit of the potato flies into the pan as well
        TE = T0 + NS * DT; q = clamp((g - TE - 1) / 11); POT.r.location = par_((CX, -.0, PZ), PN + V((.02, .02, .045)), .34, q) if g >= TE + 1 else V((CX, 0, PZ)); POT.r.rotation_euler = (0, q * 5.8 if g >= TE + 1 else 0, 0)
        show(POT.r, 1.); e_ = V((CX - .085, .035, BZ + .080))
        # frying
        tilt = 0.; po_ = PN.copy()
        if g >= 377:
            ex = pick(g, "pc2_rage", (388, "cc_narrow"), (401, "pc2_yell"), (414, "pc2_rage"), (440, "bs_huh"), (448, "pc2_rage"), (453, "laugh"), (463, "pc2_yell"), (474, "ip_sly"), (496, "bs_huh"), (512, "shock"), (526, "bs_gape"), (540, "worried")); look = 0
        fry_ = ss((g - 384) / 6) * (1 - ss((g - 402) / 4)); sh_ = .022 * math.sin((g - 384) * .9) * fry_; to = ss((g - 400) / 4) * (1 - ss((g - 407) / 5)); po_ += V((sh_, 0, .012 * fry_ * abs(math.sin(g * .9)) + .06 * to)); PAN.location = po_; PAN.rotation_euler = (0, -.55 * to, 0); upd()
        ph_ = PAN.matrix_world @ PH; setraw(1 - ss((g - 380) / 22))
        if g >= 374: q = ss((g - 377) / 7); eL = V(kh).lerp(V(ph_) + V((0, .02, .015)), q) if g < 412 else V(ph_) + V((0, .02, .015)); eR = e_.lerp(V((CX - .18, .14, TZ + .05)), ss((g - TE) / 7))
        # plate 2: fetched from under the counter, set on the board
        und = V((CX - .06, .34, .42)); setp = V((CX - .02, -.03, BZ + .006)); p2 = und.copy(); q = 0.
        if g >= 386:
            q0 = ss((g - 384) / 6); q1 = clamp((g - 391) / 9); p2 = und.lerp(V((CX - .06, .30, TZ + .20)), ss(q1 / .5)) if q1 < .5 else V((CX - .06, .30, TZ + .20)).lerp(setp, ss((q1 - .5) / .5)); eR = V((CX - .18, .14, TZ + .05)).lerp(V((CX - .20, .30, TZ + .10)), ss((g - 384) / 3)).lerp(und + V((-.16, 0, .03)), ss((g - 387) / 4)) if g < 391 else p2 + V((-.165, .0, .035)) if g < 402 else (setp + V((-.165, 0, .035))).lerp(V((CX - .20, .14, TZ + .05)), ss((g - 402) / 6))
        # salt
        sx = V((CX + .03, -.03, BZ + .40)); s_ = SH0.copy(); srot = 0.; g1 = ss((g - 419) / 6)
        if g >= 412:
            hp = lambda p, r: V(p) + Euler((0, r, 0)).to_matrix() @ V((0, .036, .055)); eL = (V(ph_) + V((0, .02, .015))).lerp(SH0 + V((0, .036, .055)), ss((g - 412) / 6)) if g < 418.5 else eL
        if g >= 418.5:
            srot = -2.55 * g1; sk = math.sin((g - 424) * 1.45) * ss((g - 424) / 3) * (1 - ss((g - 446) / 3)); s_ = SH0.lerp(sx, g1); s_.z += .05 * sk; s_.x += .05 * math.sin((g - 424) * .5) * ss((g - 424) / 3)
            bk = ss((g - 446) / 7); s_ = s_.lerp(SH0, bk); srot *= 1 - bk; s_.z += .10 * math.sin(math.pi * bk) * 0; eL = hp(s_, srot)
            if g >= 453: eL = hp(SH0, 0)
        SHK.location = s_; SHK.rotation_euler = (0, srot, 0); upd(); mo = SHK.matrix_world @ V((0, 0, .16))
        for i, o in enumerate(SA):
            tb = 424 + i * .42; t = g - tb
            if 0 < t < 60:
                r = random.Random(i); a = r.uniform(0, 6.3); q = r.uniform(0, .10); tgt = V((CX - .02 + q * math.cos(a), -.03 + q * math.sin(a) - .02, BZ + .085 + .03 * (1 - q / .10))); st = V((CX + .03 + .05 * math.sin((tb - 424) * .5) - .07, -.03, BZ + .33)); dt = 13.; u = t / dt
                if u < 1: o.location = st.lerp(tgt, u) + V((.015 * math.sin(t * .5 + i), 0, 0)); show(o, 1)
                elif t < dt + 5: o.location = tgt; show(o, 1 - (t - dt) / 5)
        # ---------------- lifts the plate, slams it down in front of the guest
        CXC = CX
        if g >= 453:
            st1 = ss((g - 454) / 11); CXC = lerp(CX, .10, st1); cx = CXC; hi = V((CXC - .02, .10, 1.02)); q = ss((g - 453) / 7); SLX = -.22
            p2 = setp.lerp(hi, ss((g - 456) / 6)) if g < 463 else hi.lerp(V((SLX, .0, TZ + .004)), clamp((g - 463) / 4) ** 1.6) if g < 467 else V((lerp(SLX, GX + .015, ss((g - 474) / 9)), 0, TZ + .004 + .035 * math.sin(math.pi * clamp((g - 467) / 5)) * (g < 472)))
            pr = lambda s: p2 + V((s * .168, .015, .034)); eL = hp(SH0, 0).lerp(setp + V((.168, .015, .034)), ss((g - 453) / 3)) if g < 456 else pr(1); eR = V((CX - .20, .14, TZ + .05)).lerp(setp + V((-.168, .015, .034)), ss((g - 453) / 3)) if g < 456 else pr(-1)
            if g >= 468: rl = ss((g - 468) / 6); eR = pr(-1).lerp(V((CXC - .24, .20, .80)), rl); eL = pr(1) if g < 479 else V((lerp(SLX, GX + .015, ss((479 - 474) / 9)) + .168, .015, TZ + .04)).lerp(V((CXC + .24, .20, .80)), ss((g - 479) / 7)); eL = V((SLX + .168, .015, TZ + .04)).lerp(eL, 1) if g < 474 else eL
            if g >= 512: eL, eR = eL.lerp(V((CXC + .19, .36, .53)), ss((g - 520) / 10)), eR.lerp(V((CXC - .19, .36, .53)), ss((g - 520) / 10))
            look = -1 if g >= 470 else 0; kw = dict(head_yaw=-.35 * ss((g - 470) / 8), head_nod=.16 * ss((g - 524) / 10), bob=-.03 * ss((g - 522) / 12) + .012 * math.sin(g * 1.2) * ss((g - 453) / 3) * (1 - ss((g - 462) / 3)), squash=1 - .08 * ss((g - 522) / 12))
        CH.hat.location = (0, .012, RZ * .52 - .085 * ss((g - 524) / 12)) if g > 400 else (0, .012, RZ * .52 + .10 * math.sin(math.pi * clamp((g - 299) / 9)) + .004 * math.sin(g * 2.2) * ss((g - 282) / 8) * (g < 325)); CH.hat.rotation_euler = (-.10 * ss((g - 524) / 12) * 0, 0, 0)
        CH.at(cx, cy, 0).pose(g, ex, armL=eL, armR=eR, look=look, nb=ex.startswith("pc2"), **kw)
        # hug: plate goes up to the guest's chest
        hu = ss((g - 521) / 9); hugp = V((GX + .0, .155, .835)); pt = 0.
        if g >= 484: p2 = V((GX + .015, 0, TZ + .004)).lerp(hugp, hu) + V((0, 0, .012 * math.sin(g * .55) * hu)); pt = .55 * hu
        P2.location = p2; P2.rotation_euler = (0, 0, 0); on(P2, 1); upd()
        # slices: potato -> pan -> plate
        for i, o in enumerate(SL):
            tc = T0 + (i + 1) * DT; j = i; pp, pe = PS[i]; tp = PN + pp
            if g < tc: show(o, 0); o.location = (CX, 0, PZ); continue
            show(o, .056); t = (g - tc) / 13.
            st = V((CX + lerp(c0, c1, i / NS) * .080 + .012, 0, PZ))
            if t < 1: put(o, par_(st, tp, .40 + .10 * (i % 3) + .05 * math.sin(i * 1.7), t) + V((0, -.10 * math.sin(math.pi * t) * math.sin(i * 2.3), 0)), Euler((t * 7 + pe[0], lerp(math.pi / 2, TAU, t) + pe[1] - TAU * 0, pe[2] * t))); continue
            in_ = PAN.matrix_world @ (pp + V((0, 0, .006 * fry_ * abs(math.sin(g * 1.1 + i))))); tt = clamp((g - 402 - .25 * i) / 9.)
            slot, se = DM[i]; dst = p2 + slot + V((0, 0, .018))
            if tt <= 0: put(o, in_, pe)
            elif tt < 1: put(o, par_(PN + pp + V((0, 0, .06)), dst, .34 + .012 * (i % 5), tt), (pe[0] + tt * (6.2832 + se[0] - pe[0]), lerp(pe[1], se[1], tt), lerp(pe[2], se[2], tt)))
            else: put(o, dst, se)
        # the crumb end of the potato stays in the pan
        if g >= TE + 12: POT.r.location = PAN.matrix_world @ V((.02, .02, .045))
        # sizzle
        for i, o in enumerate(SIZ):
            u = ((g + i * 3.1) % 18) / 18; a = ss((g - 383) / 5) * (1 - ss((g - 404) / 6))
            if a > 0: o.location = PN + V((.10 * math.cos(i * 2.2), .04 * math.sin(i * 2.2), .06 + .34 * u)); show(o, .075 * a * (.4 + u) * (1 - ss((u - .6) / .4)))
        for i, o in enumerate(FL): a = TAU * i / 7; o.location = (PN.x + .085 * math.cos(a), PN.y + .085 * math.sin(a), TZ + .085); show(o, .8 + .25 * math.sin(g * 1.1 + i * 2)); o.scale = V((1, 1, 1)) * (.75 + .25 * math.sin(g * 1.1 + i * 2)) * (.6 + .6 * ss((g - 376) / 8) * (1 - ss((g - 410) / 10)))
        # ---------------- the guest tastes
        if g >= 460:
            top = SL[NS - 1]; slot, se = DM[NS - 1]; tp = P2.matrix_world @ (slot + V((0, 0, .018)))
            GU.at(gx, GYY, 0); lm = V((GX + .01, GYY - RY - .06, 1.155 - RZ * .45)); a = ss((g - 489) / 8); up2 = ss((g - 499) / 9)
            if 497 <= g: cp = tp.lerp(lm, up2); put(top, cp, (se[0] + 1.2 * up2, se[1], se[2]), .056 * (1 - ss((g - 511) / 3)))
            hd = (tp if g < 499 else V(top.location)) + V((-.03, .0, -.012)); armR = V(armR).lerp(hd, a) if g < 514 else lm.lerp(V((GX - .20, .16, .95)), ss((g - 514) / 6))
            if g >= 519: armL, armR = V(armL).lerp(p2 + V((.150, -.02, .03)), ss((g - 516) / 5)), V((GX - .20, .16, .95)).lerp(p2 + V((-.150, -.02, .03)), ss((g - 518) / 4)); k_["head_tilt"] = .10 * hu * math.sin(g * .30); k_["head_nod"] = .10 * hu
    else:
        P2.location = (.56, .34, .42); POT.cut(1.42); POT.r.location = (CX, 0, PZ); show(POT.r, 1.); [show(o, 0) for o in SL]; SHK.location = SH0; SHK.rotation_euler = (0, 0, 0); PAN.location = PN; PAN.rotation_euler = (0, 0, 0); KN.location = (CX + .165, -.05, BZ + .012); KN.rotation_euler = (0, math.pi / 2, 0); setraw(1); CH.hat.location = (0, .012, RZ * .52); [show(o, .6) or setattr(o, "location", (PN.x + .085 * math.cos(TAU * i / 7), PN.y + .085 * math.sin(TAU * i / 7), TZ + .085)) for i, o in enumerate(FL)]
    GU.at(gx, GYY, 0).pose(g, exg, armL=armL, armR=armR, look=lookg, head_nod=k_.pop("head_nod", gn), head_tilt=k_.pop("head_tilt", gt), **k_)
    # steam
    k = (1 - ss((g - 34) / 5)) if g < 60 else ss((g - 84) / 5) * (1 - ss((g - 140) / 10)) if g < 200 else ss((g - 286) / 8) * (1 - ss((g - 446) / 8)); ST.set(f if f < 1346 else f - TOT, CH, k) if k > .01 else ST.off()
    # fireworks
    if g >= 510:
        for j, (L, t0, c, r) in enumerate(zip(SB, (511, 517, 523), ((-.72, .8, 1.85), (.42, .9, 2.02), (-.15, .85, 2.20)), (.34, .38, .36))): burst(L, g, t0, c, .08, r, .12, 20)
        for i, o in enumerate(HRT):
            u = ((g - 524 - 5 * i) / 22)
            if 0 < u < 1: put(o, V((GX - .34 + .02 * math.sin(g * .3 + i) + (.66 if i % 2 else 0), .15, 1.15 + .45 * u)), (0, .2 * math.sin(g * .2 + i), 0)); show(o, .07 * math.sin(math.pi * u) ** .6)
    camk(g, KC, 40 if g < -6 else 9, V((0, -1.6, 1.0)) if g < 97 else V((KC and campath(g, KC)[3], 0, 1.0)))
run2(anim)
