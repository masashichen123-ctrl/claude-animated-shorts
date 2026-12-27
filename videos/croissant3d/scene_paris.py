# Today's Paris, a cafe table. 1426-1496 "So next time you order one in Paris, whisper" and 0-117 "The croissant is not from FRANCE. It started in AUSTRIA."
# 1496 leads straight into 0 (t = f - 1497 for f > 1000). 1426 begins behind a pigeon that flies off the lens (scene_rich ends on it); 117 ends in the white snow of the peak (scene_vienna begins on a snowy roof).
import os; os.environ["BLIGHT"] = "paris"
from crkit import *; from crkit import _em, _hull, _cyl
TZ, HK, PZ = .72, .84, .748                                                  # table top, size of the hero, top of the plate
FR, AU, LAND = 41, 89, 87
# ---------------- ground, table
floor("fl", -9, 9, -5, 16, tn("cob", "#ffffff", tex=tex("cr_cob", (1024, 1024), cobble)), 2.4)
MARB = mk("marb", "#fff8ee", shade=(.78, .74, .90), gloss=.4); lth("tb", [(0, -.045), (.50, -.045), (.52, -.030), (.52, -.008), (.505, 0), (0, 0)], MARB, (0, 0, TZ), .010, seg=64); lth("tbr", [(.50, -.060), (.535, -.056), (.540, -.028), (.52, -.022)], GOLD, (0, 0, TZ), .006, seg=64); ic("tbl", .035, TZ - .05, (0, 0, (TZ - .05) / 2), IRON); lth("tbf", [(0, 0), (.26, 0), (.24, .03), (.05, .06), (0, .06)], IRON, (0, 0, 0), .009)
lth("pl", [(0, 0), (.20, 0), (.29, .014), (.375, .030), (.380, .038), (.29, .024), (.20, .016), (0, .016)], mk("plate", "#ffffff", shade=(.78, .78, .94), gloss=.4), (0, 0, TZ + .006), .008, seg=64); lth("plr", [(.318, .0215), (.350, .0275), (.348, .0355), (.318, .0305)], mk("plbl", "#3f7fe8"), (0, 0, TZ + .006), 0, seg=64)
CUP = _em("cup"); CUP.location = (.335, -.265, TZ + .004); CUP.rotation_euler = (0, 0, -.5); A(CUP, lathe("cus", [(0, 0), (.05, 0), (.095, .012), (.097, .018), (.05, .012), (0, .010)], MARB, "noline", 40), .005); A(CUP, lathe("cuc", [(0, .014), (.032, .014), (.052, .045), (.057, .080), (.052, .080), (.047, .050), (0, .046)], mk("cupr", "#ff5a4a", gloss=.4), "noline", 40, smooth=True), .0055); A(CUP, _cyl("cuf", .049, .006, (0, 0, .068), mk("coffee", "#6a3a22")), 0); A(CUP, tubeobj("cuh", [V((.050 + .034 * math.sin(a), 0, .046 + .020 * math.cos(a))) for a in np.linspace(.1, math.pi - .1, 9)], .0065, mk("cupr", "#ff5a4a", gloss=.4), 0), .004); CS = [Wisp(f"cw{i}", "#ffffff", .5) for i in range(2)]
# ---------------- the street: three groups that make room for the mountains
GL, GR, GT, GA = _em("GL"), _em("GR"), _em("GT"), _em("GA")
for i, (y, w, fl, pal, sh, aw) in enumerate(((3.9, 2.9, 3, 0, 0, ("#e8324a", "#fff4dc")), (7.0, 3.2, 3, 3, 2, ("#3f7fe8", "#fff4dc")), (10.4, 3.4, 4, 4, 1, None), (13.9, 3.2, 3, 1, 3, ("#ffb52e", "#fff4dc")), (17.3, 3.4, 3, 5, 5, None))): paris(f"L{i}", -2.45, y, 90, w, fl, pal, sh, aw, i).parent = GL
for i, (y, w, fl, pal, sh, aw) in enumerate(((3.7, 3.0, 3, 1, 3, ("#2fa86a", "#fff4dc")), (6.9, 3.2, 4, 2, 5, None), (10.3, 3.4, 3, 5, 4, ("#ff7a3a", "#fff4dc")), (13.8, 3.3, 3, 0, 1, None), (17.3, 3.4, 4, 3, 2, ("#e8324a", "#fff4dc")))): paris(f"R{i}", 2.45, y, -90, w, fl, pal, sh, aw, i + 9).parent = GR
def tree(n, x, y, k, par, c="#4fb85a"): e = _em(n); e.location = (x, y, 0); e.parent = par; ir(n + "t", (0, 0, -.05), (0, 0, 1.5 * k), .06 * k, WOODD, .010, e); o = puffball(n + "c", [(0, 0, 1.95, .46), (.30, 0, 1.75, .33), (-.32, 0, 1.78, .32), (.05, -.1, 2.28, .32)], T.toon("cr_tree" + c[1:], c, shadow=(.50, .60, .80), ao=False, grad=.4), .016); o.scale = (k,) * 3; o.parent = e; return e
tree("t0", -1.42, 5.6, 1., GL); tree("t1", -1.42, 9.4, 1.05, GL, "#6cc45a"); tree("t2", 1.42, 8.0, 1.05, GR); tree("t3", 1.42, 12.2, 1., GR, "#6cc45a"); lamppost("lp1", -1.30, 7.4).parent = GL; lamppost("lp2", 1.34, 5.0).parent = GR
tw = tower("etw", (.45, 46, -.3), 17.5); tw.parent = GT; [setattr(q, 'parent', GT) for q in [puffball(f'gt{i}', [(-4.2 + 1.4 * j + .5 * i, 0, .5 + .25 * math.sin(j * 2.3 + i), 1.15 + .2 * math.sin(j * 1.7)) for j in range(8)], T.toon('cr_tree' + c[1:], c, shadow=(.50, .60, .80), ao=False, grad=.4), .035) for i, c in enumerate(('#6cc45a', '#4fb85a'))]]; bpy.data.objects['gt0'].location = (0, 40, 0); bpy.data.objects['gt1'].location = (0, 36, -.75)
CL = [cloudc("c0", (-5.5, 60, 22), 4.6), cloudc("c1", (7.5, 62, 17), 4.), cloudc("c2", (-6, 58, 11), 3.2)]
# the Alps: meadow hills, firs, a little wooden house, white peaks
def hill(n, y, h, x0, x1, col, ph, dep=4.):
    X = np.linspace(x0, x1, 40); G = []
    for v in np.linspace(0, 1, 9): G.append([V((x, y + dep * v, -.6 + (h * (1 + .22 * math.sin(x * .8 + ph) + .10 * math.sin(x * 1.9 + ph * 2)) + .6) * math.sin(v * math.pi / 2))) for x in X])
    G.append([V((x, y + dep * 1.4, -.8)) for x in X]); return grid_obj(n, G, T.toon("cr_hl" + col[1:], col, shadow=(.56, .66, .80), ao=False, grad=.4), ol=.02, par=GA)
hill("hl0", 3.0, .85, -9, 9, "#7ccf52", .4); hill("hl1", 6.5, 2.0, -12, 12, "#56b85a", 2.2, 5.); hill("hl2", 12, 3.6, -16, 16, "#3f9f6a", 4.0, 6.)
mountain("alp", [(-9, 11), (-3.6, 14.5), (2.6, 18.5), (8.6, 13), (14, 10), (-14, 9)], 30, "#7f92dc", ol=.10, depth=5.).parent = GA; mountain("alq", [(-6.2, 8.4), (.0, 9.2), (6.0, 8.0)], 24, "#6a84d0", ol=.08, depth=4.).parent = GA
grab("rubberduck3d/rkit.py", "fir"); WOODP = WOODD
import crkit as _K; _K.WOODP = WOODD; _K.grab("rubberduck3d/rkit.py", "fir"); fir = _K.fir
for i, (x, y, z, h) in enumerate(((-1.7, 5.6, .72, 2.0), (-2.5, 6.4, .95, 2.5), (1.95, 5.9, .75, 2.2), (2.8, 6.8, 1.0, 2.6), (-1.1, 9.4, 1.7, 1.7), (1.2, 10.2, 1.85, 1.9), (3.3, 9.6, 1.75, 2.2), (-3.4, 9.8, 1.8, 2.1))): q = fir(f"fr{i}", h, h * .30, True); q.location = (x, y, z - .15); q.parent = GA
HT = _em("hut"); HT.location = (-.55, 8.6, 1.55); HT.rotation_euler = (0, 0, D2(18)); HT.parent = GA; ib("hb", 1.15, .9, .60, (0, 0, .30), WOODK, .01, .012, HT); ib("hb0", 1.2, .95, .26, (0, 0, .02), STONE, .01, .010, HT); o = prism("hg", [(-.575, .58), (.575, .58), (0, 1.02)], -.45, .45, WOODK); A(HT, o, .010)
for s in (-1, 1): o = box(f"hr{s}", .86, 1.25, .09, (s * .33, 0, .84), mk("hroof", "#a8482e", shade=(.6, .46, .66)), .01); o.rotation_euler = (0, s * .655, 0); A(HT, o, .011); picture2(f"hw{s}", dormer(), .22, .24, (s * .28, -.462, .36), HT); ib(f"hf{s}", .30, .10, .07, (s * .28, -.50, .20), mk("hflow", "#ff4a5a"), .02, .006, HT)
finish_uv()
# ---------------- cast
H = Cres("cro"); MU = curl(H); BR = beret3("brt", .98); AH, FE = alpine("alpn", .92); PG = Pigeon("pg", "#7fa0e8", False); PG2 = Pigeon("pg2", "#b8a8e0", False, 5); ST = stars(9, "ds"); PF = puffs("pf", 6, "#ffffff")
WA = waiter(); GU = guest2(); W1 = madame(1, "w1"); W2 = Act(Char("w2", shirt="#ffb52e", hair="#5a2f22", scale=.98), 12)
CAM0 = ((-.06, -2.36, 1.20), (.02, .02, 1.12), 41)
KC = [(-72, (.10, -3.05, 1.52), (.02, .3, 1.20), 47), (-52, (.05, -3.00, 1.46), (.0, .3, 1.20), 46), (-30, (-.05, -2.92, 1.36), (.0, .3, 1.18), 45), (-14, (-.10, -2.60, 1.24), (0, .1, 1.12), 43), (0, *CAM0), (20, (.02, -2.24, 1.18), (.02, .02, 1.13), 41), (38, (.06, -2.32, 1.12), (.02, .02, 1.17), 42), (56, (.02, -2.62, 1.08), (.0, .02, 1.22), 44), (74, (-.10, -2.72, 1.05), (0, .02, 1.22), 45), (90, (-.10, -2.58, 1.04), (.02, .02, 1.20), 45), (101, (-.02, -2.50, 1.06), (.10, .8, 1.32), 44), (108, (.10, -2.0, 2.0), (1.0, 9, 5.2), 40), (117, (2.9, 22.5, 14.6), (3.25, 29.0, 15.4), 20), (118, (3.0, 23.3, 15.0), (3.27, 29., 15.5), 18)]
KICKS += [(FR, .5), (LAND, .5)]
walkL = Go([(-.95, 9.0), (-.85, 4.6), (-3.9, 2.0)], 0, 78, .33); 
def anim(f):
    t = f - TOT if f > 1000 else f; C.ARM_L = .27; [show(q, 0) for q in ST]; nopuff(PF)
    # scenery
    u = ss((t - 71) / 17); v = 1.06 * ss((t - 69) / 19) - .06 * ss((t - 88) / 9); GL.location = (-7.5 * u, 0, 0); GR.location = (7.5 * u, 0, 0); GT.location = (0, 0, -30 * ss((t - 71) / 14)); GA.location = (0, 0, lerp(-21, 0, v)); [on(g, u < 1) for g in (GL, GR, GT)]; on(GA, t > 70)
    for i, c in enumerate(CL): c.location.x = (-5.5, 7.5, -6)[i] + .012 * t
    [q.set([V((.335 - .009 + .018 * i, -.265, TZ + .085 + .20 * a)) + V((.018 * math.sin(a * 6 - t * TAU / 71 * 2 + i * 2) * (.3 + a), 0, 0)) for a in np.linspace(0, 1, 12)], .010) for i, q in enumerate(CS)]
    # the hero
    up = ss((t + 11) / 10) if t < 0 else 1.; lg = lerp(.035, H.LEG, up); legs = ((lerp(.13, .095, up), lerp(-.21, 0, up), 0), (lerp(-.13, -.095, up), lerp(-.21, 0, up), 0)); sq = 1 + .05 * bump(t, 1, 5) if t < 41 else 1.
    if t < 0: sq = 1 + .012 * math.sin(t * .20) - .07 * bump(t, -11, 5) + .05 * bump(t, 1, 5)
    if t >= 0:
        sq *= 1 - .10 * bump(t, FR - 3, 4) + .10 * bump(t, FR + 2, 4) - .22 * bump(t, LAND + 1, 4.5) + .09 * bump(t, LAND + 6, 4) - .04 * bump(t, LAND + 11, 5)
    ex = pick(t, "smug", (-16, "cr_peek"), (0, "smug"), (18, "ip_sly"), (25, "bs_huh"), (34, "skeptical"), (FR, "shock"), (57, "nervous"), (70, "tn_cross"), (80, "tn_awe"), (LAND, "ck_strain"), (LAND + 4, "tn_glad"), (LAND + 13, "dl_joy")); slp = 1 if t < -16 else None
    jump = .16 * math.sin(math.pi * clamp((t - 44) / 10)) if 44 < t < 54 else 0.
    tw_ = ss((t + 2) / 7) * (1 - ss((t - 18) / 7)); base = [V((.43, -.24, lg + .03)), V((-.43, -.24, lg + .03))]; hip = [V((.40, -.20, lg + .10)), V((-.40, -.20, lg + .10))]; aL, aR = [a.lerp(b, up) for a, b in zip((V((.40, -.27, .035)), V((-.40, -.27, .035))), hip)]
    aR = aR.lerp(V((-.125 - .012 * math.sin(t * .8), -.335, lg + .232 + .010 * math.cos(t * .8))), tw_)
    q = ss((t - 24) / 6) * (1 - ss((t - 34) / 5)); aL, aR = aL.lerp(V((.47, -.22, lg + .22)), q), aR.lerp(V((-.47, -.22, lg + .22)), q)                      # "not": shrug
    q = ss((t - FR) / 4) * (1 - ss((t - 53) / 5)); aL, aR = aL.lerp(V((.36, -.12, lg + .60)), q), aR.lerp(V((-.36, -.12, lg + .60)), q)              # grabs after the beret
    q = ss((t - 54) / 6) * (1 - ss((t - 76) / 6)); aL, aR = aL.lerp(V((.20, -.20, lg + .505)), q), aR.lerp(V((-.20, -.20, lg + .505)), q)              # hides the bare top
    q = ss((t - LAND - 4) / 5); aL, aR = aL.lerp(V((.47, -.18, lg + .42 + .03 * math.sin(t * .5))), q), aR.lerp(V((-.40, -.20, lg + .10)), q)
    H.pose(f, 0, 0, PZ + jump * HK, 4 * math.sin(t * .05) * up, ex, tuple(aL), tuple(aR), legs, sq, .03 * math.sin(t * .11) * up + .05 * bump(t, 30, 7), .04 * bump(t, 62, 8), 0, k=HK, leg=lg, bl=slp, look=pick(t, 0, (25, 1), (34, 0), (57, -1), (64, 1), (70, 0)), pol=(V((.6, .1, -.2)), V((-.6, .1, -.2))) if t < 41 or t > 91 else None)
    # beret: sits, springs off, spins away over the roofs
    if t < FR: H.wear(BR, 1, (0, 0, .004 * bump(t, 1, 5)))
    elif t < 70:
        s = t - FR; p = H.root.matrix_world @ V((0, 0, H.LEG + .48)); BR.matrix_world = Matrix.Translation(V((0, 0, PZ + (H.LEG + .47) * HK)) + V((.0009 * s * s + .004 * s, .010 * s, .082 * s - .0016 * s * s))) @ Euler((.10 * s * .3, .32 * s, .10 * s)).to_matrix().to_4x4() @ Matrix.Scale(HK, 4)
    on(BR, t < 70); burst(ST, t, FR, (0, -.1, PZ + .66), .22, .62, .05, 13)
    # green hat drops out of the sky
    if 66 < t < LAND: s = LAND - t; AH.matrix_world = Matrix.Translation((.05 * math.sin(s * .4), 0, PZ + (H.LEG + .47) * HK + .055 * s + .0022 * s * s)) @ Euler((0, .12 * math.sin(s * .5), .08 * s)).to_matrix().to_4x4() @ Matrix.Scale(HK, 4)
    elif t >= LAND: s = t - LAND; w = math.exp(-s / 6) * math.cos(s * .9); H.wear(AH, 1, (0, 0, .03 * bump(t, LAND + 6, 4)), (0, .06 * w, 0)); FE.rotation_euler = (.18, .30 + .5 * w, -.2)
    on(AH, 66 < t)
    if LAND < t < LAND + 16: puff(PF, t, LAND, (0, -.05, PZ + .55), .26, .055, 14, .12)
    # guest whispers, waiter bends down; both step back when the croissant gets up
    if t < 0 or t < 3:
        wh = ss((t + 62) / 12) * (1 - ss((t + 14) / 7)); st = ss((t + 12) / 12); gx = lerp(-.60, -1.06, st); wx = lerp(.60, 1.08, st); d = .5 * st
        lgs = lambda s_: [tuple(q) for q in walk_feet(-d / .33 * .75, .16, .05)] if 0 < st < 1 else None
        GU.at(gx, .66, lerp(24, 44, wh)).pose(f, pick(t, "happy", (-56, "nervous"), (-40, "ip_sly"), (-24, "confused"), (-13, "shock")), armL=V((-.27, .36, 1.30)).lerp(V((gx + .22, .40, .75)), 1 - wh), armR=V((-.56, .30, TZ + .04)).lerp(V((gx - .2, .45, .62)), st), lean=.24 * wh, head_tilt=-.12 * wh, legs=lgs(0), look=pick(t, 0, (-40, 1), (-30, 0)), head_nod=.03 * math.sin(t * .5) * wh)
        WA.at(wx, .70, lerp(-18, -38, wh)).pose(f, pick(t, "smile", (-58, "bs_huh"), (-34, "ck_awe"), (-13, "shock")), armL=(.23, -.13, .70), armR=(-.20, -.06, .56), lean=.26 * wh, head_tilt=.16 * wh, legs=lgs(1), look=pick(t, 0, (-34, -1), (-13, -1)))
    else: GU.hide(); WA.hide()
    # people of the street
    if t < 78:
        d = (t + 71) * .024; wk(W1, t, -.98, 10.5 - d * 1.1, 0, d * 1.1, expr="happy") if t < 71 else W1.hide(); wk(W2, t, 1.00, 6.2 + d, 180, d, expr="smile") if t < 71 else W2.hide()
        if t >= 60:      # goes with the houses
            pass
    else: W1.hide(); W2.hide()
    if t > 58: e_ = ss((t - 58) / 14); [setattr(a.ch.root, "location", a.ch.root.location + V((q * 5 * e_, 0, 0))) for a, q in ((W1, -1), (W2, 1)) if a.ch.root.location.z > -5]
    # the pigeon that opens the scene leaves the lens
    if t < -40:
        s = t + 72; a, b = V((.092, -2.755, 1.488)), V((1.6, 3.4, 3.7)); p = a.lerp(b, clamp(s / 30) ** 1.3) - Euler((.35, 0, D2(150))).to_matrix() @ V((0, .02, .165)) * lerp(1.7, 1, ss(s / 14)); PG.pose(f, p.x, p.y, 150, p.z, flap=.55 + .55 * math.sin(s * 1.5), k=lerp(1.7, 1, ss(s / 14))); PG.root.rotation_euler = (.35, 0, D2(150))
    else: PG.root.location = (0, 0, -30)
    s = t + 71; PG2.pose(f, -.72, 2.4, 40 + 20 * math.sin(s * .05), 0, peck=max(0, math.sin(s * .16)) ** 2 * (t < 62), look=(.4, 0)) if t < 71 else setattr(PG2.root, "location", (0, 0, -30))
    camk(t, KC, 7 if t < 100 else 16, V((0, -.1, 1.05)) if t < 101 else V((2, 20, 9)))
run2(anim)
