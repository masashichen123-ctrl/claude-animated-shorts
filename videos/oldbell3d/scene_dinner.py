# 425-555 "Your phone is dead by DINNER! This thing has done it about ten BILLION times!"  A dining table today; the camera travels through the wall to the counting machine beside the bell, and on into the bell
import os; os.environ["BLIGHT"] = "dinner"
from okit import *; from okit import _em, _hull
DEAD, DIN, BIL = 443, 463, 523; TZ = .56; YB = 1.75; XW = 1.42; X2 = 3.05; TP = .36
# ---------------- the dining room of today, warm
def stripes(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#e8663f"); q = w / 8
    for i in range(8): d.rectangle((i * q, 0, i * q + q * .5, h), fill="#ee7a4c"); [d.ellipse((i * q + q * .75 - 11, (j + .5 * (i % 2)) * h / 6 - 11, i * q + q * .75 + 11, (j + .5 * (i % 2)) * h / 6 + 11), fill="#ffc46a") for j in range(7)]
def boards(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#a85a34"); q = h / 6
    for i in range(6): d.rectangle((0, i * q + 4, w, (i + 1) * q - 4), fill=("#c0703e", "#b5673a")[i % 2]); x = w * ((i * .37) % 1); d.rectangle((x, i * q, x + 7, (i + 1) * q), fill="#8a4628")
def bluep(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#1f8a96"); q = w / 5
    for i in range(6):
        for j in range(6): x, y = (i + .5 * (j % 2)) * q, (j + .5) * h / 6; d.polygon([(x, y - 46), (x + 34, y), (x, y + 46), (x - 34, y)], fill="#2598a4"); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill="#7fd8d0")
wb("fl1", 5.6, 8, .1, (XW - 2.8, 0, -.05), ot("boards", tex("ob_boards", (1000, 1000), boards)), 1.7, c="noline"); wb("fl2", 6, 8, .1, (XW + 3.0, 0, -.052), ot("parq2", tex("ob_parq2", (1000, 1000), lambda d, S: (d.rectangle((0, 0, *S), fill="#5a3f9a"), [d.rectangle((x * 250 + 5, y * 250 + 5, x * 250 + 245, y * 250 + 245), fill=("#6a4cb0", "#5f44a4")[(x + y) % 2]) for x in range(4) for y in range(4)]))), 1.6, c="noline")
W1 = ot("wl1", tex("ob_stripes", (1000, 1000), stripes)); W2 = ot("wl2", tex("ob_bluep", (1000, 1100), bluep)); HOLE = (-.98, .46, 1.12, 1.95); wallbits("wa", -5.5, XW, 0, 4.6, YB, W1, 1.5, HOLE); CRM = om("cream", "#fff0d8", shade=(.82, .70, .80)); archframe("wf", HOLE, YB - .01, CRM, r=.045, bars=1, rows=2)
wb("wb2", 6, .24, 4.6, (XW + 3.0, YB + .12, 2.3), W2, 1.5, c="noline"); SKY = lambda d, S: (grad(d, S, "#3a2f80", "#8a4f9a", "#ff8a6a", "#ffc86a"), [d.rectangle((x, S[1] - h_, x + 118, S[1]), fill="#4a2f7a") for x, h_ in ((0, 300), (130, 420), (262, 260), (400, 500), (530, 340), (660, 440))], [d.rounded_rectangle((x + 20 + 44 * a, S[1] - h_ + 36 + 60 * b, x + 42 + 44 * a, S[1] - h_ + 70 + 60 * b), 5, fill="#ffd86a") for x, h_ in ((0, 300), (130, 420), (262, 260), (400, 500), (530, 340), (660, 440)) for a in range(2) for b in range(3) if (a * 3 + b + x // 100) % 3])
picture("vw", tex("ob_dusk", (780, 1100), SKY), 1.6, 2.2, (-.98, YB + .9, 1.75))
wb("mid", .20, 3.2, 4.6, (XW, YB - 1.5, 2.3), oc("wallcut", "#f0b070"), None, c="noline"); wb("mid1", .012, 3.18, 4.6, (XW - .108, YB - 1.49, 2.3), W1, 1.5, c="noline"); wb("mid2", .012, 3.18, 4.6, (XW + .108, YB - 1.49, 2.3), W2, 1.5, c="noline"); hb("post", .27, .10, 4.7, (XW, YB - 3.10, 2.3), CRM, .015, .012)
hb("sk1", 5, .08, .15, (XW - 2.66, YB - .03, .075), CRM, .012, .008); hb("sk2", 5, .08, .15, (XW + 2.68, YB - .03, .075), WOODD, .012, .008); hb("rl2", 5, .07, .06, (XW + 2.68, YB - .02, .90), BRASD, .012, .008)
framed("pic", tex("ob_still", (500, 420), lambda d, S: (grad(d, S, "#8fd8e8", "#d8f4e0"), d.rectangle((0, 290, 500, 420), fill="#5a8ae0"), d.ellipse((90, 170, 230, 310), fill="#ff5a4a"), d.ellipse((190, 190, 320, 315), fill="#ffb02a"), d.ellipse((290, 180, 420, 310), fill="#6cc04a"))), .52, .44, (.62, YB, 1.78), "#c07a24")
shelf("sd", .62, YB, 1.28, .82, "pj", col="#8a3f2e", seed=6); pendant("pn", (.02, .1, 2.12), 2.6, "#1fa89a", 1.15); [setattr(glow(f"gl{i}", (.02, .35 + .5 * i, 2.06), r, "#ffe08a", a), "visible_shadow", False) for i, (r, a) in enumerate(((.48, .5), (1.1, .25)))]
# table with a cloth, soup, bread, glass, chair
def checks(d, S):
    d.rectangle((0, 0, *S), fill="#fff6e8"); q = S[0] / 8; [d.rectangle((x * q, y * q, x * q + q, y * q + q), fill=("#ff9a8a" if (x + y) % 2 else "#f2604f")) for x in range(8) for y in range(8) if x % 2 == 0 or y % 2 == 0]; [d.rectangle((x * q, y * q, x * q + q, y * q + q), fill="#fff6e8") for x in range(8) for y in range(8) if x % 2 and y % 2]; [d.rectangle((x * q, y * q, x * q + q, y * q + q), fill="#f2604f") for x in range(8) for y in range(8) if x % 2 == 0 and y % 2 == 0]
CL = ot("cloth", tex("ob_checks", (800, 800), checks)); o = wb("tc", 1.66, .96, .19, (.02, 0, TZ + .011 - .095), CL, .64, c="noline"); _hull(o, .010, taper=0)
[hb(f"tl{i}", .07, .07, .42, (.02 + a * .70, b * .36, .215), WOODD, .012, .009) for i, (a, b) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1)))]; TT = TZ + .012
lth("bw", [(0, 0), (.06, 0), (.065, .012), (.125, .070), (.138, .078), (.130, .084), (.115, .074), (0, .066)], om("bowl", "#3fb0e8", gloss=.6), (-.27, -.16, TT), .008, None, 40); lth("sp", [(0, 0), (.1155, 0), (.1155, .006), (0, .006)], om("soup", "#ff9a2a", hi=1.3), (-.27, -.16, TT + .070), 0, None, 36); [ell_(f"bs{i}", (.016, .012, .008), (-.27 + x, -.16 + y, TT + .080), om("herb", "#5ab04a"), .003, None, None, 10, 8) for i, (x, y) in enumerate(((.04, -.05), (-.05, -.03), (.0, .03)))]
lth("pl", [(0, 0), (.10, 0), (.165, .016), (.165, .022), (.10, .008), (0, .008)], om("plate", "#fff6e8"), (-.27, -.16, TT - .004), .006, None, 44) if 0 else None
lth("wg", [(0, 0), (.042, 0), (.050, .13), (.046, .13), (.040, .012), (0, .012)], T.flat("ob_wg", "#bfe8ff", 1., .55), (.10, .22, TT), .006, None, 28); [ell_(f"brd{i}", (.075, .042, .040), (.02 + .07 * i, -.30 + .03 * i, TT + .036), om("bread", "#e09a4a"), .008, None, (0, 0, .5 + .3 * i), 18, 12) for i in range(2)]
lth("pm", [(0, 0), (.040, 0), (.044, .02), (.026, .06), (.030, .15), (.040, .17), (.030, .20), (.034, .235), (.018, .27), (0, .275)], WOODD, (.47, .10, TT), .007, None, 28); hb("chb", .46, .06, .62, (-.42, .72, .62), om("chs", "#1fa89a"), .03, .010, None, (0, 0, -.45))
# the phone, leaned on the pepper mill; its screen = a smiling battery that runs empty
PW, PH = .20, .36; PN = _em("pn_"); PN.location = (.40, -.02, TT + .004); PN.rotation_mode = "XYZ"; PN.rotation_euler = (-.20, 0, D2(-34)); hb("pnb", PW, .024, PH, (0, 0, PH / 2), om("phone", "#2b2f5a", gloss=.6), .012, .008, PN)
def scr(face, bg, ink):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=bg)
        if face < 0: d.polygon([(w * .10, h * .55), (w * .52, h * .06), (w * .72, h * .06), (w * .10, h * .80)], fill="#2a3350"); return
        x0, x1, y0, y1 = w * .16, w * .84, h * .26, h * .84; d.rounded_rectangle((w * .38, h * .19, w * .62, h * .28), 14, fill=ink); d.rounded_rectangle((x0, y0, x1, y1), 44, fill="#ffffff", outline=ink, width=17); m = 32; f_ = (.95, .42, .13)[face]; c = ("#4fd06a", "#ffb52e", "#ff3f4a")[face]; d.rounded_rectangle((x0 + m, lerp(y1 - m, y0 + m, f_), x1 - m, y1 - m), 20, fill=c); cy = h * .50
        for s in (-1, 1): X = w * .5 + s * w * .13; d.ellipse((X - 19, cy - 27, X + 19, cy + 27), fill="#1f1a30"); d.ellipse((X - 11, cy - 20, X + 1, cy - 6), fill="#ffffff"); (d.line([(X - s * 22, cy - 62), (X + s * 24, cy - 44)], fill="#1f1a30", width=11) if face == 2 else None)
        (d.arc((w * .37, h * .50, w * .63, h * .62), 15, 165, fill="#1f1a30", width=13) if face == 0 else d.arc((w * .39, h * .58, w * .61, h * .68), 195, 345, fill="#1f1a30", width=13))
    return fn
SC_ = [picture(f"scr{i}", tex(f"ob_scr{i}", (440, 800), scr(*a)), PW - .022, PH - .030, (0, -.0135, PH / 2), PN, d=.004) for i, a in enumerate(((0, "#bff0ff", "#2b3f7a"), (1, "#ffe9a8", "#7a4a1e"), (2, "#ffb0a8", "#8a1f2e"), (-1, "#12162a", "#12162a")))]; PG_ = glow("pgl", (.36, -.10, TT + .20), .27, "#bff0ff", .28); PG_.visible_shadow = False; PF = puffs(7)
STM = [tubeobj(f"st{i}", [V((.018 * math.sin(k * 1.1 + i), 0, .035 * k)) for k in range(6)], .006, T.flat("ob_steam", "#ffffff", 1., .55), 0) for i in range(3)]; [setattr(o, "visible_shadow", False) for o in STM]
SPN = _em("spn"); hrod("spn0", V((0, 0, -.10)), V((0, 0, .06)), .0070, om("steel", "#cfd6e4", shade=(.58, .60, .84), gloss=.6), .005, SPN); ell_("spn1", (.030, .012, .038), (0, 0, -.13), om("steel", "#cfd6e4", shade=(.58, .60, .84), gloss=.6), .005, SPN, None, 16, 12)
# ---------------- the counting machine beside the bell
B = Bell("bl_"); B.put(X2, -.42, TP); plinth("pl2", X2, -.42); rug("rg2", X2, -.2, 1.35, ("#b8304a", "#ffd23f", "#9a2440"))
MC = _em("mc"); MC.location = (X2, .62, 0); MB_ = om("mcb", "#c8324a", gloss=.3); hb("mc0", 1.50, .52, 1.90, (0, 0, .96), MB_, .03, .012, MC); hb("mc1", 1.58, .60, .09, (0, 0, .05), BRASD, .015, .010, MC); hb("mc2", 1.60, .60, .08, (0, 0, 1.92), BRASS, .02, .010, MC); prism("mc3", [(-.62, 1.95), (.62, 1.95), (.42, 2.14), (.0, 2.24), (-.42, 2.14)], .16, .32, MB_, MC, .012); hb("mcp", 1.44, .05, .34, (0, -.268, 1.690), BRASS, .02, .009, MC); hb("mcq", 1.36, .05, .235, (0, -.282, 1.690), INKT, .01, 0, MC)
R0 = .150; ND = 11; WD = .096; GAP = .028; XS = []; x = 0.
for i in range(ND): XS.append(x + WD / 2); x += WD + .010 + (GAP if (ND - 1 - i) % 3 == 0 and i < ND - 1 else 0)
XS = [q - x / 2 + .005 for q in XS]
def digits(d, S):
    w, h = S; q = h / 10; d.rectangle((0, 0, w, h), fill="#fffaf0"); f = ImageFont.truetype(FONT, int(q * .86))
    for i in range(10): y = h - (i + .5) * q; d.text((w / 2, y), str(i), font=f, fill="#2a1d50", anchor="mm"); d.line([(0, y + q / 2), (w, y + q / 2)], fill="#d8c8b0", width=5)
def smear(d, S):
    w, h = S; R_ = random.Random(2); d.rectangle((0, 0, w, h), fill="#cfc2d8")
    for i in range(20): y = h * i / 20; d.rectangle((0, y, w, y + h / 20 * R_.uniform(.35, .75)), fill=("#fff6e6", "#b3a3c8", "#e6dcea")[i % 3]); x_ = R_.uniform(.15, .4) * w; d.rectangle((x_, y, x_ + w * .35, y + h / 26), fill="#6a5a92")
MD, MS = ot("digits", tex("ob_digits", (240, 2700), digits)), ot("smear", tex("ob_smear", (240, 1600), smear))
def drum(n, m, x):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("uv"); K = 60; rows = [[bm.verts.new((sx * WD / 2, -R0 * math.cos(math.tau * k / K), R0 * math.sin(math.tau * k / K))) for sx in (-1, 1)] for k in range(K)]
    for k in range(K):
        fc = bm.faces.new([rows[k][0], rows[k][1], rows[(k + 1) % K][1], rows[(k + 1) % K][0]]); fc.smooth = True
        for l, (u, v) in zip(fc.loops, ((0, k), (1, k), (1, k + 1), (0, k + 1))): l[uv].uv = (u, v / K)
    o = T.mesh_obj(n, bm, m, "noline"); o.parent = MC; o.location = (x, -.175, 1.690); return o
DR = [(drum(f"dr{i}", MD, x), drum(f"ds{i}", MS, x)) for i, x in enumerate(XS)]
[ell_(f"cm{i}", (.013, .010, .022), ((XS[i] + XS[i + 1]) / 2, -.326, 1.612), T.flat("ob_cm", "#ffd23f"), .004, MC, (0, .35, 0), 12, 10) for i in range(ND - 1) if (ND - 1 - i) % 3 == 0]
def gear(n, r, t, loc, mat, par, k=12):
    P_ = [((r if (j % 4) in (0, 1) else r * .82) * math.cos(math.tau * (j + .5) / (4 * k)), (r if (j % 4) in (0, 1) else r * .82) * math.sin(math.tau * (j + .5) / (4 * k))) for j in range(4 * k)]; e = _em(n); e.parent = par; e.location = loc; prism(n + "g", P_, 0, t, mat, e, .008); lth(n + "h", [(0, 0), (r * .30, 0), (r * .26, .03), (0, .03)], BRASD, (0, -t, 0), .006, e, 20, rot=X90); [ell_(f"{n}o{i}", (r * .12, .008, r * .12), (r * .55 * math.cos(math.tau * i / 5), -t - .001, r * .55 * math.sin(math.tau * i / 5)), INKT, 0, e, None, 14, 8) for i in range(5)]; return e
GR = [(gear("g0", .190, .05, (-.38, -.262, .80), BRASS, MC), 1, 12), (gear("g1", .125, .05, (-.078, -.262, .712), om("gr1", "#3fb0e8", gloss=.3), MC, 8), -12 / 8, 8), (gear("g2", .165, .05, (.40, -.262, .80), BRASS, MC, 10), 1.1, 10)]
lth("ch0", [(0, 0), (.05, 0), (.055, .18), (.085, .22), (.085, .25), (0, .25)], BRASS, (.44, .05, 2.02), .009, MC, 24); LV = _em("lv"); LV.parent = MC; LV.location = (.80, -.05, 1.25); hrod("lv0", V((-.06, 0, 0)), V((.05, 0, 0)), .030, BRASD, .007, LV); hrod("lv1", V((.03, 0, 0)), V((.03, 0, .30)), .014, BRASS, .006, LV); ell_("lv2", (.042,) * 3, (.03, 0, .33), om("knob", "#3fb0e8", gloss=.6), .008, LV)
PFM = [ell_(f"pf{i}", (.10, .09, .085), (0, 0, 0), om("smoke", "#fff4ea", shade=(.84, .80, .92)), .010, None, None, 20, 14) for i in range(6)]
framed("oldp", tex("ob_oldp", (420, 520), lambda d, S: (grad(d, S, "#e8c88a", "#c89a5a"), d.ellipse((130, 90, 290, 270), fill="#fbf3e4"), d.rectangle((120, 270, 300, 520), fill="#5a3a7a"), d.rectangle((130, 40, 290, 110), fill="#3a2a4a"), d.rectangle((100, 100, 320, 122), fill="#3a2a4a"), [d.ellipse((x - 9, 170, x + 9, 194), fill="#2a1d30") for x in (180, 240)], d.arc((165, 180, 255, 245), 20, 160, fill="#2a1d30", width=8))), .50, .62, (X2 - 1.02, YB, 2.02), "#ffc23a"); shelf("sh2", X2 + 1.05, YB, 1.75, .75, "gb", seed=7)
finish_uv()
# ---------------- cast
WM = Act(Char("wm", shirt="#ffc22e", hair="#8a3f22"), 7); m_ = om("wmh", "#8a3f22", shade=(.62, .46, .62)); [blob(f"wmt{q}", [((q * RX * 1.16, .05, -.02), (.060, .060, .075), O_), ((q * RX * 1.24, .05, -.105), (.048, .050, .070), O_), ((q * RX * 1.22, .05, -.18), (.028, .030, .045), O_)], m_, .010, WM.ch.head) for q in (-1, 1)]; [A(WM.ch.head, torus(f"wmr{q}", .030, .012, (q * RX * 1.08, .05, .045), (0, math.pi / 2, 0), om("pinkt", "#ff5f9a"), c="noline", seg=18), .005) for q in (-1, 1)]
PI, PR = pip(), prof(); STR = stars(6); SWM = [ell_(f"sw{i}", (.014, .011, .020), (0, 0, 0), T.flat("ob_sweat", "#8fd8ff"), .005, None, None, 12, 10) for i in range(3)]
PATH = [(405, (.10, -2.75, 1.30), (.0, .05, .92), 45), (425, (.06, -2.66, 1.26), (.0, .05, .92), 45), (446, (.0, -2.42, 1.18), (.02, .05, .90), 45), (463, (.06, -2.22, 1.12), (.05, .05, .89), 45), (474, (.36, -2.42, 1.14), (.36, .1, .92), 45), (492, (2.40, -2.85, 1.22), (2.62, .2, 1.04), 45), (507, (X2 - .10, -3.25, 1.30), (X2, .2, 1.18), 45), (526, (X2 - .02, -3.12, 1.34), (X2, .2, 1.26), 45), (541, (X2 + .02, -2.50, 1.14), (X2, 0, 1.0), 45), (556, (X2 + .0, -1.72, .98), (X2, -.42, .735), 45), (580, (X2, -1.2, .9), (X2, -.42, .7), 45)]
STOP = [503 + 1.75 * i for i in range(ND)]; TGT = [1] + [0] * 10
def anim(f):
    v = gpos(f, PATH); a = (V(v[:3]), V(v[3:6]), v[6]); cams(f, [(f - 1, 0, f + 1, *a, *a, 0, 9, (.1, .2, .8) if f < 478 else (X2, .1, .9), 0)]); B.run(f); B.face(); [show(o, 0) for o in (*STR, *SWM)]; pose_puffs(PF, (0, 0, -9), .1, 0)
    # the phone
    s_ = 0 if f < 434 else 1 if f < DEAD else 2 if f < DIN else 3; [vis(o, i == s_) for i, o in enumerate(SC_)]; jig = .05 * math.sin(f * 2.6) * ss((f - DEAD) / 2) * (1 - ss((f - DIN) / 3)); PN.rotation_euler = (-.20, jig, D2(-34)); g_ = 1 - ss((f - DEAD) / 3) * .30; show(PG_, g_); vis(PG_, f < DIN)
    if DIN - 1 <= f < DIN + 16: pose_puffs(PF, (.40, -.04, TT + .40), .14, (f - DIN + 1) / 17, .16)
    for i, o in enumerate(STM): t = (f * .035 + i / 3) % 1; o.location = (-.27 + .05 * (i - 1), -.14, TT + .10 + .16 * t); show(o, .9 * math.sin(math.pi * t))
    if f < 500:
        t = math.sin(f * .13); sh = ss((f - DEAD + 1) / 5); go = ss((f - DIN + 1) / 5); a = WM; a.at(-.36, .46, 26, -.20); eat = ss((f - 424) / 9); mouth = V((-.205, .205, .90)); bow = V((-.24, -.10, .80)); hd = bow.lerp(mouth + V((-.06, -.06, .03)), .5 + .5 * math.sin((f - 425) * .30) if f < 437 else .55); hd = hd.lerp(V((-.44, -.02, .82 + .010 * math.sin(f * 1.7))), sh)
        a.pose(f, "smile" if f < 434 else "cr_peek" if f < DEAD else "pt_scream" if f < DIN else "rm_dead" if f > DIN + 13 else "pt_fear", armR=hd, armL=V((.06, .10, .62)).lerp(V((.10, .02, .92)), sh * (1 - .0 * go)).lerp(V((.16, .02, .62)), go), legs=((.09, -.26, .212), (-.09, -.26, .212)), look=1 if 434 <= f < DEAD else 0, head_yaw=-.18 + .22 * ss((f - 432) / 4), head_nod=.06 + .10 * go, head_tilt=.05 * t + .14 * go, squash=1 + .06 * bump(f, DEAD, 5) - .05 * bump(f, DIN + 1, 6), lean=.04 + .05 * sh, nb=f > 432)
        bpy.context.view_layer.update(); h = a.ch.hand_world("R"); point_(SPN, h, V((-.25, .30, .95)).lerp(V((-.5, .2, .8)), sh)); vis(SPN, True)
    vis(WM.ch.root, f < 500); vis(SPN, f < 500)
    # the machine: the wheels race, then stop one after the other: 1 0 0 0 ... ; the last two never stop
    sk = ss((f - 478) / 10); shk = .010 * sk * (1 - .55 * ss((f - 524) / 8)); MC.location = (X2 + shk * math.sin(f * 2.3), .62, abs(shk * math.sin(f * 2.9)) * .7); MC.rotation_euler = (0, shk * .6 * math.sin(f * 1.7), 0)
    for i, (d_, m_) in enumerate(DR):
        t = f - STOP[i]; run_ = i > 8 or t < 0; vis(d_, not run_); vis(m_, run_); m_.rotation_euler = (f * (.83 + .11 * (i % 4)) + i, 0, 0); e = 1.9 * math.exp(-max(0, t) / 2.0) * math.cos(max(0, t) * .8); d_.rotation_euler = (math.tau * (TGT[i] + .5 + e) / 10, 0, 0)
    for e, k, n in GR: e.rotation_euler = (0, (f - 480) * .115 * k + (math.pi / 8 if k < 0 else 0), 0)
    LV.rotation_euler = (.35 * math.sin(f * .55), 0, 0)
    for i, o in enumerate(PFM): t = ((f * .045 + i / 6) % 1); o.location = MC.matrix_world @ V((.44 + .16 * t * math.sin(i * 2.1), .05, 1.98 + .55 * t)) if False else V((X2 + .44 + .20 * t * math.sin(i * 2.1), .67, 2.30 + .55 * t)); show(o, .25 + 1.1 * t if t < .75 else 1.075 * (1 - (t - .75) / .25))
    vis(PI.ch.root, f > 466); vis(PR.ch.root, f > 466)
    if f > 466:
        w = math.sin(f * .16); jt = V((shk * 1.5 * math.sin(f * 2.3), 0, 0)); st = 505 <= f
        for a, q, exs in ((PR, -1, ("ck_dizzy", "ck_awe")), (PI, 1, ("tn_dizzy", "gr_awe"))):
            up = ss((f - BIL + 5) / 7); y, n = look_at(a, (X2, .36, 1.6)); a.at(X2 + q * .545, .02, -q * 30); ex = exs[0] if f < BIL - 4 else exs[1]
            hx = X2 + q * .545; near = V((hx - q * .20, -.10, .98 + .03 * math.sin(f * 1.1 + q))).lerp(V((hx - q * .24, -.12, 1.42 + .03 * math.sin(f * .7 + q))), up); far = V((hx + q * .24, -.10, .84 + .03 * math.sin(f * 1.1))).lerp(V((hx + q * .30, -.10, 1.46 + .03 * math.sin(f * .7))), up)
            a.pose(f, ex, armL=near if q < 0 else far, armR=far if q < 0 else near, head_tilt=.08 * math.sin(f * .33 + q) * (1 - up), head_yaw=.12 * q * (1 - up), head_nod=-.05 * up, bob=abs(.04 * math.sin((f - BIL) * .34)) * up, nb=True)
    if BIL - 1 <= f < BIL + 18: burst(STR, f, BIL - 1, (X2, .22, 1.72), .60, .80, .075, 16)
KICKS += [(DEAD, .3), (DIN, .6), (BIL, .7)]
if __name__ == "__main__": run2(anim)
