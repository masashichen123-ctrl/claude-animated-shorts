# scene_gym.py: frames 0-80 and 1045-1364 of "treadmill": today's gym. One set, one flowing time g (g = f, and f - 1365 at the end), so the last frame runs into frame 0
import os; os.environ["BLIGHT"] = "gym"
from tmkit import *
from tmkit import _em, _hull, _cyl, _solid
g_ = lambda f: f if f < 200 else f - N
# ---------------------------------------------------------------- the room
YB, XL, XR, H = 2.75, -8.2, 4.4, 3.9; WAL = m_("gwall", "#28b8c8", shade=(.56, .60, .80)); WA2 = m_("gwall2", "#ffd23a", shade=(.74, .56, .60)); FRW = m_("gframe", "#fff6e4", shade=(.78, .74, .88)); PLN = ttex("gplank", P.planks("tm_gplank", "#f2c088", "#cf9660", 7, seed=3), sh=(.66, .54, .76)); MAT_ = m_("gmat", "#6a5ad0", shade=(.58, .56, .80))
slab("gfl", XR - XL + .6, 12, .1, ((XL + XR) / 2, -2.6, -.05), PLN, 2.2); slab("gmt", 6.9, 2.75, .05, (-2.85, .06, .0), MAT_, 1, .012); slab("gm2", 1.6, 2.75, .05, (3.45, .06, .0), MAT_, 1, .012)
WX = (-5.9, -3.1, -.1); WW, WZ0, WZ1 = 2.05, 1.18, 2.92; DX, DW, DH = 1.92, 1.06, 2.36
Tk = .34; yc = YB + Tk / 2
def wall_(n, x0, x1, z0, z1, m=WAL): box(n, x1 - x0, Tk, z1 - z0, ((x0 + x1) / 2, yc, (z0 + z1) / 2), m, 0)
ED = [XL - .3]
for x in WX: ED += [x - WW / 2, x + WW / 2]
ED += [DX - DW / 2, DX + DW / 2, XR + .3]
for i in range(0, len(ED), 2): wall_(f"wp{i}", ED[i], ED[i + 1], -.1, H + .1)
for i, x in enumerate(WX):
    wall_(f"wb{i}", x - WW / 2, x + WW / 2, -.1, WZ0); wall_(f"wt{i}", x - WW / 2, x + WW / 2, WZ1, H + .1); a, b = x - WW / 2, x + WW / 2
    lattice(f"wf{i}", [(a - .10, a + .03), (b - .03, b + .10)], [(WZ0 - .10, WZ0 + .03), (WZ1 - .03, WZ1 + .10)], YB - .07, YB + .10, FRW, .012)
wall_("wd", DX - DW / 2, DX + DW / 2, DH, H + .1)
def bolt(d, S):          # one big zigzag stripe right through the wall
    w, h = S; d.rectangle((0, 0, w, h), fill="#ff7ab0"); n = 26; p = [(w * i / n, h * (.30 if i % 2 else .04)) for i in range(n + 1)]; q = [(x, y + h * .66) for x, y in p[::-1]]; d.polygon(p + q, fill="#ffd23a"); d.line(p, fill="#3a2f6a", width=9); d.line(q, fill="#3a2f6a", width=9)
def rail(d, S): d.rectangle((0, 0, *S), fill="#ffd23a")
for i, (x0, x1) in enumerate(((XL, DX - DW / 2 - .12), (DX + DW / 2 + .12, XR))): ib(f"sk{i}", x1 - x0, .06, .16, ((x0 + x1) / 2, YB - .03, .08), FRW, .01, .010); ib(f"ch{i}", x1 - x0, .07, .12, ((x0 + x1) / 2, YB - .035, .86), WA2, .012, .010)
ib("cor", XR - XL + .2, .16, .20, ((XL + XR) / 2, YB - .08, H - .10), FRW, .02, .012)
CEI = m_("gceil", "#fff0dc", shade=(.80, .74, .86)); box("ceil", XR - XL + .8, 10.4, .1, ((XL + XR) / 2, YB - 4.9, H + .05), CEI, 0)
for i, y in enumerate((1.3, -1.0, -3.4)): ib(f"bm{i}", XR - XL + .4, .20, .22, ((XL + XR) / 2, y, H - .10), m_("gbeam", "#ff9a5a"), .02, .012)
for x, nm in ((XL, "L"), (XR, "R")):
    s_ = -1 if nm == "L" else 1; box("sw" + nm, .3, 11, H + .2, (x + s_ * .15, YB - 4.9, H / 2), WAL, 0); ib("ss" + nm, .06, 10.8, .16, (x - s_ * .03, YB - 5.2, .08), FRW, .01, .010); ib("sc" + nm, .07, 10.8, .12, (x - s_ * .035, YB - 5.2, .86), WA2, .012, .010)
    for j in range(5):          # lockers along the side walls
        c = ("#ff7a5a", "#ffd23a", "#5ac86a", "#ff8fb8", "#8a7af0")[j]; q = ib(f"lk{nm}{j}", .42, .60, 1.86, (x - s_ * .22, 1.6 - j * .66, .93), m_("lk" + c[1:], c), .03, .013); ib(f"lh{nm}{j}", .03, .05, .20, (x - s_ * .45, 1.80 - j * .66, 1.0), STEELB, .008, .007)
# outside: garden with sky, hedge and a path in the sun
def gsky(d, S): gradient(d, S, "#3a9cf2", "#8ed4ff", "#e4f8ff"); clouds_(d, S, ((.12, .30, .55), (.37, .20, .5), (.62, .36, .6), (.86, .22, .5)))
o = pic("sky", tex("tm_gsky", (2400, 1100), gsky), 44, 20, (0, 24, 5), d=.02); slab("lawn", 44, 22, .1, (0, YB + Tk + 11, -.09), ttex("glawn", tex("tm_lawn", (1024, 1024), lambda d, S: meadow(d, S)), sh=(.52, .62, .74)), 2.4)
slab("path", 1.3, 14, .04, (DX, YB + Tk + 7, -.045), m_("gpath", "#ffe6a8", shade=(.74, .60, .70)), 1, .012)
for i, (x, y, r) in enumerate(((-9, 9, 1.3), (-6.2, 10, 1.5), (-3.6, 9, 1.2), (-1.2, 10, 1.5), (4.8, 9.2, 1.4), (7.6, 10, 1.6), (10, 9, 1.3))): puffball(f"bs{i}", [(x - r * .7, y, .5, r * .6), (x + r * .7, y, .5, r * .62), (x, y, .85, r * .8)], m_("bush" + str(i % 2), ("#4fc05a", "#38a860")[i % 2], shade=(.50, .60, .74)), .030, .8, 20)
def tree(n, x, y, h, c):
    e = _em(n); e.location = (x, y, 0); A(e, _cyl(n + "t", .13, h * .6, (0, 0, h * .28), WOODD), .02); q = puffball(n + "c", [(0, 0, h * .80, h * .26), (-h * .20, 0, h * .66, h * .20), (h * .20, 0, h * .67, h * .21), (0, -.05, h * .60, h * .19)], m_("tr" + c[1:], c, shade=(.50, .60, .74)), .026, .8, 22); q.parent = e; return e
tree("t0", -7.4, 11.5, 3.2, "#46b85a"); tree("t1", -3.0, 12.5, 3.6, "#6ac84a"); tree("t2", .2, 11.6, 3.1, "#46b85a"); tree("t3", 4.4, 12.5, 3.4, "#6ac84a")
SUNF = E_("sunf", (.62,) * 3, (2.35, 20, 7.4), T.flat("gsun", "#ffe45a", 1.25), None, .035); SUNF.visible_shadow = False
# door: wide open to the outside, welcome mat, warm light on the floor
lattice("df", [(DX - DW / 2 - .12, DX - DW / 2 + .03), (DX + DW / 2 - .03, DX + DW / 2 + .12)], [(DH - .03, DH + .12), (-.07, .012)], YB - .07, YB + Tk + .04, FRW, .012)
D_ = _em("door"); D_.location = (DX + DW / 2 - .02, YB + Tk + .06, 0); D_.rotation_euler = (0, 0, D2(-104)); A(D_, box("d0", DW - .06, .07, DH - .06, (-(DW - .06) / 2, 0, DH / 2), m_("gdoor", "#ff5a5a"), .012), .012); A(D_, box("d1", .62, .11, .80, (-.52, 0, 1.55), m_("wing2", "#bdeaff"), .01), .010); A(D_, E_("d2", (.045,) * 3, (-.92, -.08, 1.05), GOLDK, D_, 0), .008)
M_ = box("sunp", 1, 1, .004, (0, 0, 0), T.flat("sunpatch", "#ffe680", 1.12, .55), 0); M_.data = M_.data; me = M_.data
for v in me.vertices: t = (v.co.y + .5); v.co = V((DX + lerp(-.98, .0, 1 - t) * .0 + (v.co.x * lerp(1.5, 1.02, t)) - lerp(.55, .0, t), lerp(.55, YB - .05, t), .010 + (.004 if v.co.z > 0 else 0)))
M_.visible_shadow = False
SG = pic("exit", tex("tm_exit", (600, 260), lambda d, S: (d.rectangle((0, 0, *S), fill="#22b05a"), word(d, S, "EXIT", "#ffffff", .62))), .50, .22, (DX, YB - .115, DH + .30)); hb("exf", .57, .06, .29, (DX, YB - .075, DH + .30), FRW, .012, .009)
pot("pt0", (1.02, 2.40, 0), 1.9, "#ff7a4a"); pot("pt1", (2.92, 2.40, 0), 1.9, "#8a5cf0"); pot("pt2", (-4.5, 2.42, 0), 1.7, "#ffc22e"); pot("pt3", (-1.6, 2.42, 0), 1.7, "#ff5f8a")
# towels on hooks, dumbbell rack, gym ball, bench
for i, (x, c) in enumerate(((-1.72, "#ff7ab0"), (-1.40, "#fff4dc"))): ib(f"tw{i}", .24, .05, .60, (x, YB - .05, 1.62), m_("tw" + c[1:], c), .02, .008); E_(f"th{i}", (.035,) * 3, (x, YB - .07, 1.95), GOLDK, None, .007)
ib("rk", 1.5, .36, .10, (3.75, 2.2, .52), DARKK, .02, .011); [ib(f"rl{x}", .10, .34, .54, (3.75 + x, 2.2, .24), DARKK, .02, .010) for x in (-.62, .62)]
for i in range(3): e = _em(f"db{i}"); e.location = (3.28 + i * .46, 2.12, .68); [A(e, _cyl(f"db{i}{x}", .10, .10, (x, 0, 0), m_("dbl" + str(i), ("#ff5a5a", "#ffd23a", "#3aa0ff")[i]), Y90), .009) for x in (-.11, .11)]; A(e, _cyl(f"db{i}m", .026, .16, (0, 0, 0), STEELB, Y90), .006)
E_("ball", (.42,) * 3, (-6.75, 2.05, .42), m_("gball", "#ff8fb8", gloss=.4), None, .014, seg=36, rings=24)
LAMPS = [pendant(f"pl{i}", (x, y, 3.05), .85, c, 1.5) for i, (x, y, c) in enumerate(((-5.0, .9, "#ff5a5a"), (-2.5, .9, "#ffc22e"), (0.9, .9, "#ff5a5a"), (-3.7, -1.9, "#ffc22e"), (-1.2, -1.9, "#ff5a5a"), (2.4, -1.2, "#ffc22e")))]
# prison bars that come down inside the windows
BARS = _em("bars")
for i, x in enumerate(WX): tubes(f"br{i}", [[V((x + WW * k, YB + .16, WZ0 - .03)), V((x + WW * k, YB + .16, WZ1 + .02))] for k in (-.36, -.18, 0, .18, .36)], .048, IRONB, .012, BARS, 14); tubes(f"bq{i}", [[V((x - WW / 2 + .0, YB + .16, WZ0 + .55)), V((x + WW / 2 - .0, YB + .16, WZ0 + .55))]], .036, IRONB, .011, BARS, 12)
# ---------------------------------------------------------------- people on their machines
COLS = ("#22b0a0", "#e8437a", "#ffc22e", "#8a5cf0"); XS = (-4.6, -3.45, -2.3, -1.15); HM = Mill("hm", "#ff7a2e", eyes=True); HM.at(0, 0); HH = hero()
ROW = [(Mill(f"ml{i}", COLS[i]).at(x, 0), gymmer(i, f"gy{i}")) for i, x in enumerate(XS)] + [(Mill("ml4", "#2f9ae8").at(3.45, 0), gymmer(4, "gy4"))]
ROWST = [stripes(a.ch, GYM_[i][0]) for i, (m, a) in enumerate(ROW)]; RATE = (1 / 27, 1 / 25, 1 / 28, 1 / 26, 1 / 27)
CN = [Coins(f"cn{i}_") for i in range(6)]
for n_ in ('ceil', 'swL', 'swR', 'bm0', 'bm1', 'bm2'): bpy.data.objects[n_].visible_shadow = False
finish_uv()
# hero: how fast he goes at every moment, summed up once, so each frame knows where his feet and his belt are
G0, G1 = 1045 - N, 82
def rate(g): return pl(g, (-320, 1 / 25), (-204, 1 / 25), (-190, 0), (-78, 0), (-68, 1 / 26), (-50, 1 / 24), (-24, 1 / 15), (82, 1 / 14.5))
runk = lambda g: ss((g + 58) / 34); gait = lambda g: (lerp(.30, .36, runk(g)), lerp(.5, .37, runk(g)))
PH, BL = {}, {}; ph = bl = 0.
for g in range(G0, G1): PH[g], BL[g] = ph, bl; r_ = (rate(g) + rate(g + 1)) / 2; s_, d_ = gait(g + .5); bl += r_ * s_ / d_; ph += r_
ph0 = PH[0]; PH = {g: v - PH[0] + .10 for g, v in PH.items()}
HOP1, HOP2 = -182, -83; OUT, FAR = (.78, .22), (.95, .50); WK1 = Go([OUT, (.88, .36), FAR], -171, -150, st=.30); WK2 = Go([FAR, (.88, .36), OUT], -100, -84, st=.32)
def exprow(i, f): return ("bored", "neutral", "tn_glad", "ck_strain", "smile")[i]
def hero_pose(f, g):
    s, d = gait(g); r = runk(g)
    if g < HOP1 or g >= HOP2 + 13:
        st = ss((g - HOP1 + 12) / 9) if g < 0 and g < HOP1 else 1 - ss((g - HOP2 - 13) / 7) if g < 0 else 0
        if g < -300: e = "bored"
        elif g < -232: e = "bored" if g < -262 else "neutral"
        elif g < -190: e = "grin" if g < -216 else "gr_awe"
        elif g < HOP1: e = "gr_awe"
        elif g < -56: e = "rm_dead"
        elif g < -40: e = "worried"
        elif g < -28: e = "nervous"
        elif g < 44: e = "tm_pant"
        elif g < 58: e = "shock"
        else: e = "tm_pant"
        ey = -62 * ss((g + 214) / 9) * (g < HOP1) if g < 0 else 0          # looks back at the open door
        sp = PH[g]; HM.belt(BL[g]); HH.at(0, .02, 0, BELTZ); q = math.sin(sp * TAU); b = abs(math.sin(sp * TAU + .5)); m = 1 - st
        F_ = [tuple(V(a_).lerp(V((x_, 0, 0)), st)) for a_, x_ in zip(run_feet(sp, s, lerp(.09, .15, r), .075, d), (.075, -.075))]
        aL = V((lerp(.19, .235, r), -.06 - lerp(.10, .15, r) * -q * m, lerp(.55, .74, r) + .04 * r * q)); aR = V((-lerp(.19, .235, r), -.06 - lerp(.10, .15, r) * q * m, lerp(.55, .74, r) - .04 * r * q))
        HH.pose(f, e, legs=F_, armL=tuple(aL), armR=tuple(aR), bob=(.010 + .028 * r) * b * m, lean=(.05 + .08 * r) * m, head_yaw=-ey, head_tilt=4 * q * r, look=0); return
    HM.belt(BL[g])
    if g < HOP1 + 11 or g >= HOP2:          # hop down beside the machine / back up
        dn = g < 0 and g < HOP1 + 11; u = clamp((g - HOP1) / 10) if dn else 1 - clamp((g - HOP2) / 12); a, b = V((0, .02, BELTZ)), V((*OUT, 0)); w = ss(clamp((u - .15) / .7)); p = a.lerp(b, w); air = math.sin(math.pi * clamp((u - .12) / .76)); cr = math.sin(math.pi * clamp(u / .3)) * (u < .3) + math.sin(math.pi * clamp((1 - u) / .3)) * (u > .7)
        p.z += .24 * air; yw = lerp(0, 100, ss(u * 1.2)) if dn else lerp(0, -75, ss(u * 1.2)); HH.at(p.x, p.y, yw, p.z); HH.pose(f, "happy" if dn else "rm_dead", legs=((.075, .02, .07 * air), (-.075, -.02, .04 * air)), armL=(.24, -.05, .62 + .32 * air), armR=(-.24, -.05, .62 + .32 * air), bob=-.05 * cr, head_yaw=0, lean=0); return
    if g < -150: WK1.go(HH, g, 100, 112, expr="happy", head_yaw=lerp(0, -58, ss((g + 174) / 6))); return
    if g < -100:
        k = ss((g + 129) / 9); free = between(g, -149, -132, 5); gu = ss((g + 117) / 5); sh = gu * (1 - ss((g + 106) / 6)); HH.at(*FAR, lerp(112, 60, ss((g + 122) / 10)), 0)
        HH.pose(f, "dl_joy" if g < -133 else "neutral" if g < -124 else "worried" if g < -114 else "pained" if g < -104 else "ip_pout", armL=tuple(V((.18, -.03, .52)).lerp(V((.20, -.10, 1.02 + .03 * math.sin(g * .7))), free).lerp(V((.12, -.17, .70)), sh)), armR=tuple(V((-.18, -.03, .52)).lerp(V((-.20, -.10, 1.02 - .03 * math.sin(g * .7))), free).lerp(V((-.12, -.17, .70)), sh)), head_yaw=lerp(-58, -62, k), head_tilt=6 * gu, head_nod=5 * gu, bob=-.012 * gu + .012 * abs(math.sin(g * .35)) * free); return
    WK2.go(HH, g, 60, 285, expr="ip_pout", head_nod=8)
def anim(f):
    g = g_(f); pk = ss((g - 45) / 9) if g > 0 else 0.          # punishment: bars, stripes, cooler light
    BARS.location = (0, 0, lerp(WZ1 - WZ0 + .12, 0, (ss((g - 43) / 6) if g > 0 else 0)) + (.04 * math.exp(-(g - 49) / 3) * abs(math.sin((g - 49) * .9)) if g > 49 else 0))
    HH.stripe(pk); [w(pk) for w in ROWST]; light((.50, .74, -.62), lerp(1., .80, pk), "#fff2d8"); sun.data.color = [lerp(a, b, pk) for a, b in zip(T.hexrgb("#fff2d8")[:3], T.hexrgb("#c8d4ff")[:3])]
    for i, l in enumerate(LAMPS): l.rotation_euler = (0, .10 * damp(g - 49, 9, .45) if g > 0 else 0, 0)
    hero_pose(f, g)
    for i, (m, a) in enumerate(ROW):
        ph = g * RATE[i] + .23 * i + 20; q = math.sin(ph * TAU); hy = 0
        if g > 0: e = "shock" if 46 < g < 70 else exprow(i, f)
        else: e = "ip_pout" if i == 3 and -118 < g < -80 else exprow(i, f)
        tread(a, f, m, ph, expr=e, head_tilt=3 * q, head_yaw=(-40 * between(g, -205, -150, 9) if i == 3 else 0), lift=.09)
        for c in (CN[i],):
            c.reset()
            if g < -140 or -95 < g < -60:
                for j in range(2):          # one coin leaves the pocket with every step
                    u = (ph * 2 + j) % 2 / 2; u = u * 2 / 1.55
                    x, y = m.root.location.x, 0.
                    c.fly(j, u, (x - .05, .02, .15 + .70), (x - .56, -.16, .40), h=.30 + .02 * j, side=-.10)
    c = CN[5]; c.reset()
    if g < -204:
        for j in range(2): u = ((PH[g] * 2 + j + 20) % 2 / 2) * 2 / 1.55; c.fly(j, u, (-.05, .02, .85), (-.56, -.16, .40), h=.32, side=-.10)
    # the treadmill's sad look
    w = ss((g + 134) / 9) * (1 - ss((g + 66) / 12)) if g < 0 else 0; sadn = w; op = 1 if g % 88 not in (3, 4) else .2; shy = .06 * math.sin(g * .32) * w
    HM.con.rotation_euler = (.10 * w, .10 * math.sin(g * .16) * w, D2(46) * w + shy); HM.eyes.pose(op, (.5 * w, .25 * w) if g < 0 else (0, .1), "sad" if w > .02 or g > 44 else None, 1 + .30 * w)
    K = [(-320, (-5.9, 1.9, 1.90), (-5.85, 3.9, 2.33), 32), (-315, (-6.1, -.4, 1.98), (-5.2, 2.4, 1.70), 44), (-309, (-6.5, -3.1, 1.80), (-3.9, .2, 1.08), 48), (-300, (-6.1, -3.4, 1.72), (-3.4, .1, 1.02), 47), (-272, (-4.7, -3.2, 1.62), (-2.75, .1, 1.0), 47), (-245, (-2.7, -3.1, 1.55), (-1.45, .1, 1.0), 46), (-222, (-1.1, -3.1, 1.5), (-.1, .1, 1.08), 46), (-196, (-.35, -3.3, 1.55), (.62, .5, 1.14), 48), (-170, (.0, -3.4, 1.55), (.95, .8, 1.10), 47), (-146, (.45, -3.5, 1.45), (.80, .6, 1.04), 46), (-128, (1.02, -3.75, 1.34), (.36, 0, .88), 49), (-110, (1.10, -3.45, 1.24), (.30, 0, .92), 50), (-90, (1.04, -3.5, 1.32), (.34, 0, .94), 50), (-70, (.35, -2.7, 1.38), (.05, 0, 1.05), 44), (-44, (.10, -2.35, 1.34), (.0, 0, 1.12), 42), (-18, (.10, -1.85, 1.24), (.0, 0, 1.20), 42), (0, (.16, -1.42, 1.13), (.0, 0, 1.33), 50), (14, (.46, -2.0, 1.22), (.0, 0, 1.22), 47), (36, (1.0, -3.2, 1.62), (-.12, .2, 1.22), 47), (54, (.72, -3.3, 1.60), (-.05, .3, 1.36), 46), (66, (.25, -2.3, 1.38), (.0, 0, 1.15), 46), (76, (.02, -1.02, 1.08), (.0, 0, .98), 46), (82, (.0, -.50, .99), (.0, 0, .955), 46)]
    camk(g, K, 6.5); kick = damp(g - 49, 5, 1.2) * .012 if g > 0 else 0; cam.location.z += kick
run2(anim)
