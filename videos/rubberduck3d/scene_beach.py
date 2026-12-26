# Alaska. 435-615: "Ten months later, the first ones washed up on a beach in Alaska. Huh, a duck. Another duck. And ... a BEAVER!" Comes out of the foam, ends inside the dark sunglasses of the beaver.
import os, sys; os.environ["BLIGHT"] = "alaska"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx
WV = [(.20, 7.0, 260, .05, .6, 1.5), (.09, 3.7, 225, .04, 2.0, 1.4)]
WM, _ = watermat("w", ("#1a5f9c", "#2c9ac8", "#7fdce4"), ("#1a5f9c", "#2c9ac8", "#7fdce4"), z=(-.45, .42), hz=(22., 70.), haze=("#bfe2ee", "#bfe2ee"), fade=(16., 40.))
gz = lambda y: -.20 * max(0., y - 1.5) if y < 9 else -1.5                                             # the beach falls into the water
def tide(x, f): return -.13 + .05 * np.sin(f * .075 + .5 * np.sin(x * .7)) + .07 * bump(f, 500, 17)
def flat(x, y, z, f):
    w = np.clip((y - 2.6) / 6, 0, 1); w = w * w * (3 - 2 * w); q = lerp(12.5, 2.7, max(0, min(1, (f - 456) / 40))); a = .42 * ss((f - 452) / 12) * (1 - ss((f - 493) / 8)); return z * w + tide(x, f) + a * np.exp(-((y - q - .25 * np.sin(x * .8)) / .85) ** 2)
S = Sea("sea", WV, WM, c=(0., 5.), R=110., n=190, s_=4.8, inkr=(12., 34.), flat=flat)
# ---------------- pebble beach
def peb(d, S_):
    w, h = S_; r = random.Random(5); d.rectangle((0, 0, w, h), fill="#b9a7a6")
    for i in range(520):
        x, y, a = r.randint(0, w), r.randint(0, h), r.randint(16, 40); b = a * r.uniform(.6, .8); c = r.choice(("#cdbdb8", "#a99a9e", "#d9c9bf", "#b3a4ac", "#c4aea2", "#98909c"))
        for ox in (-w, 0, w):
            for oy in (-h, 0, h): d.ellipse((x + ox - a, y + oy - b, x + ox + a, y + oy + b), fill=c, outline="#837482", width=4)
PB = T.toon("be_peb", "#ffffff", tex=tex("be_peb", (1024, 1024), peb), shadow=(.60, .54, .84), ao=False)
ys = [-14, -6, -3, -1.5, 0, 1, 1.5, 2, 2.6, 3.4, 5, 9]; bm = bmesh.new(); G = [[bm.verts.new((x, y, gz(y))) for x in np.linspace(-26, 26, 27)] for y in ys]; [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for p, q in zip(G, G[1:]) for i in range(26)]; g_ = T.mesh_obj("beach", bm, PB, "noline"); T.uv_box(g_, 2.4)
r = random.Random(7); PM = [soft(f"be_s{i}", c, shade=(.62, .56, .84), lo=0., hi=1.25, gloss=.15) for i, c in enumerate(("#d9cbc6", "#a4a0b4", "#c9a898", "#8c90a8"))]; IT = [[] for _ in PM]
for i in range(150):
    x, y = r.uniform(-5.5, 5.5), r.uniform(-1.9, 2.0); s = r.uniform(.045, .12)
    if -.55 < y < .85 and -5 < x < .75 or -.1 < x < 1.5 and y < -.2: continue                                    # his way stays free
    IT[i % 4].append(((x, y, gz(y) + s * .18), (s, s * r.uniform(.7, .95), s * .55)))
for i, q in enumerate(IT): I(balls(f"bs{i}", q, PM[i], 16, 10), .011)
for i, (x, y, s) in enumerate(((-2.7, 2.1, .62), (-3.5, 1.6, .42), (3.1, 2.5, .75), (3.9, 1.7, .5), (2.45, 1.75, .30))): o = blob(f"rock{i}", (s, s * .8, s * .62), (x, y, gz(y) + s * .2), PM[1 + 2 * (i % 2)], "noline", i, 26, 16); I(o, .022)
LOG = rod("log", V((1.5, .95, .10)), V((3.2, 1.35, .13)), .12, T.toon("be_log", "#d8b48e", shadow=(.60, .52, .80), ao=False), c="noline"); I(LOG, .016); I(rod("log2", V((2.2, 1.12, .15)), V((2.35, 1.25, .52)), .05, bpy.data.materials["be_log"], c="noline"), .014)
EDG = Dyn("foamedge", 91 * 8, [(i * 8 + j, (i + 1) * 8 + j, (i + 1) * 8 + (j + 1) % 8, i * 8 + (j + 1) % 8) for i in range(90) for j in range(8)], FOAMM); EDG.o.visible_shadow = False
def edge(f):
    co = []
    for i in range(91):
        x = -12 + 24 * i / 90; y = 1.5 - float(tide(x, f)) / .20 + .10 * math.sin(x * 1.9) + .06 * math.sin(x * 4.3 + 1); w = .13 + .05 * math.sin(x * 3.1) + .035 * math.sin(x * 7.3)
        for j in range(8): b = TAU * j / 8; co.append((x, y - w * math.cos(b), gz(y) + .02 + .045 * math.sin(b)))
    EDG.set(co)
# ---------------- headlands, firs, a red cabin, the mountains
LAND = T.toon("be_land", "#6fae72", shadow=(.52, .54, .84), ao=False); LND2 = T.toon("be_land2", "#8a86a8", shadow=(.60, .56, .84), ao=False)
def isle(n, x, y, rx, ry, h): I(blob(n + "a", (rx, ry, h * .7), (x, y, -.75), LND2, "noline", 3, 40, 20), .05); I(blob(n + "b", (rx * .93, ry * .9, h * .62), (x, y, -.22), LAND, "noline", 5, 40, 20), .05)
isle("isr", 7.6, 15, 5.0, 4.0, 1.6); isle("isl", -8.4, 18, 5.6, 4.4, 1.7)
FI = [(5.0, 13.4, 2.9), (6.2, 15.4, 3.6), (7.4, 13.0, 3.2), (4.4, 16.0, 2.6), (8.6, 15.2, 3.9), (9.6, 13.4, 3.0), (-4.9, 16.6, 2.8), (-6.0, 18.6, 3.7), (-7.0, 15.8, 3.2), (-8.4, 17.8, 4.0), (-9.8, 16.2, 3.3), (-4.4, 19.2, 2.7)]
for i, (x, y, h) in enumerate(FI): e = fir(f"fir{i}", h, h * .30, True, ("#1f7a5c", "#2a8a62", "#1c6a5a")[i % 3], .032, 3); e.location = (x, y, .35)
CAB = _em("cab"); CAB.location = (5.55, 11.9, .20); CAB.scale = (1.15,) * 3; RDW = T.toon("be_red", "#d8433c", shadow=(.60, .46, .76), ao=False); WHT = T.toon("be_wh", "#fff6ea", shadow=(.70, .70, .94), ao=False); ib("cb", 1.3, 1.1, .9, (0, 0, .45), RDW, .026, CAB); bm = bmesh.new(); R_ = [[bm.verts.new((x, y, z)) for x, z in ((-.88, .80), (0, 1.52), (.88, .80), (.88, .92), (0, 1.68), (-.88, .92))] for y in (-.72, .72)]; bm.faces.new(R_[0]); bm.faces.new(R_[1][::-1]); [bm.faces.new((R_[0][k], R_[1][k], R_[1][(k + 1) % 6], R_[0][(k + 1) % 6])) for k in range(6)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); I(T.mesh_obj("cbr", bm, WHT, "noline", smooth=False), .026, CAB); ib("cbg", 1.1, .9, .55, (0, 0, 1.0), RDW, 0, CAB); ib("cbd", .30, .06, .55, (-.25, -.56, .28), WOODP, .018, CAB); ib("cbw", .32, .06, .30, (.30, -.56, .52), T.toon("be_win", "#ffd86a", shadow=(.8, .7, .8), ao=False), .018, CAB); ib("cbc", .20, .20, .7, (.45, .2, 1.55), LND2, .02, CAB); SMK = [I(blob(f"smk{i}", (1, 1, 1), (0, 0, 0), FOAMM, "noline", i, 16, 10), .05, None, False) for i in range(4)]
mountain("mtb", ((-22, 17), (-9, 23), (4, 19), (17, 25), (30, 18)), 74, "#8fa0dc", ol=.10, depth=6., base=-3.); mountain("mta", ((-27, 13), (-15, 15), (-3.5, 11.5), (9, 15.5), (21, 13), (33, 14)), 56, "#6478c0", ol=.09, depth=5., base=-3.)
CL = [cloud_("c0", (-13, 66, 27.), 4.2, 2), cloud_("c1", (13, 70, 35), 5., 4), cloud_("c2", (3, 66, 21.), 3.2, 6)]
# ---------------- people and toys
WK = Kid(Char("wk", shirt="#e8443a", hair="#7a4526", hair_style="none", scale=1.0), 5); coat(WK.ch, "#ffae2b", 1.24, "#fff1dc"); beanie(WK.ch, "#8a4fe0", "#ffffff")
KD, KB = .27, .37; D1, D2_, BV = Toy("duck", "d1", .015), Toy("duck", "d2", .015), Toy("beaver", "bv", .015, True); OT = [(Toy("duck", "o0", .015, fine=.7), (1.02, 1.15), 38, 0., .27), (Toy("beaver", "o1", .015, fine=.7), (-.95, 1.30), -30, 2., .28), (Toy("frog", "o2", .015, fine=.7), (2.15, .45), -28, 4., .27)]
P1, P2 = V((.50, -.12, 0)), V((-.52, -.22, 0)); PBV = V((.40, -.80, 0)); PB0 = V((1.42, -.45, 0)); SPL = Splash("sp", 16, .05, .008); GU = []
for i in range(2):
    e = _em(f"gu{i}"); I(T.ell(f"gub{i}", (.30, .11, .11), (0, 0, 0), WHT, c="noline"), .018, e, False); I(T.ell(f"guk{i}", (.07, .035, .03), (.33, 0, 0), BILL, c="noline"), .012, e, False); L = []
    for s in (-1, 1): w = _em(f"guw{i}{s}"); w.parent = e; I(T.ell(f"guq{i}{s}", (.14, .34, .024), (0, s * .32, 0), WHT, c="noline"), .016, w, False); L.append((w, s))
    GU.append((e, L))
WP = Wipe()
finish_uv(); tinted(()); KICKS += [(596, 1.1)]
def land(t, f, j, x0, p, yaw, k, st=0.):
    """rides in on the wave, is thrown on the pebbles, bounces and settles; j = frame of the throw"""
    q = lerp(12.5, 2.7, max(0, min(1, (f - 456) / 40))) - .10; x = lerp(x0, p[0], .5); y1 = max(q, 3.0); z = lambda y, g: float(S.h(x, y, g)); T_ = 9
    if f < j: t.put(V((x, y1, z(y1, f))), yaw * .3 + 10 * math.sin(f * .2 + st), k, S.n(x, y1, f, .3), pitch=8 * math.sin(f * .25 + st), roll=8 * math.sin(f * .21 + st)); return
    qj = max(lerp(12.5, 2.7, max(0, min(1, (j - 456) / 40))) - .10, 3.0); a = V((x, qj, z(qj, j))); b = V((p[0], p[1], gz(p[1]) + .14 * k)); u = min(1, (f - j) / T_); c = a.lerp(b, u); c.z += 4 * .42 * u * (1 - u); g = f - j - T_; bo = max(0, .10 * math.sin(math.pi * g / 6)) * (0 < g < 6) + max(0, .035 * math.sin(math.pi * (g - 6) / 4)) * (6 < g < 10); c.z += bo
    t.put(c, yaw * (.3 + .7 * u), k, None, pitch=-360 * u if st < 3 else 0, roll=0, sq=1 - .22 * bump(f, j + T_, 2.5))
def anim(f):
    AMB.default_value = (1, 1, 1, 1); light((.60, .66, -.52), 1.); SPL.off(); edge(f)
    for i, (e, L) in enumerate(GU): u = (f - 435) / 100; e.location = (lerp(-3.5, 6.5, u) + 1.1 * i, 7 + i, 3.7 + .5 * i + .2 * math.sin(f * .08 + i)); show(e, .8); [setattr(w, "rotation_euler", (s * (.25 + .5 * math.sin(f * .42 + i)), 0, 0)) for w, s in L]
    for i, o in enumerate(SMK): u = (f * .012 + i / 4) % 1; o.location = CAB.matrix_world @ V((.45 + .5 * u, .2, 2.0 + 1.5 * u)); show(o, .26 * math.sin(math.pi * u) ** .7)
    # ---- the walker
    d = 4.6 * max(0, min(1, (f - 462) / 66)); m = ss((f - 462) / 4) * (1 - ss((f - 525) / 5)); X, Y = -4.6 + d, .22; tr = ss((f - 527) / 7); WK.at(X, Y, lerp(90, 14, tr)); lift = ss((f - 541) / 5); W = WK.W
    if f < 527: stride(WK, f, X, Y, 90, d, m, expr="smile" if f < 497 else "gr_awe", head_yaw=-.35 * ss((f - 484) / 8), head_nod=.0)
    else:
        rg, lg = ss((f - 530) / 5), ss((f - 556) / 5); l1 = ss((f - 536) / 6); l2 = ss((f - 562) / 6)
        dn = rg * (1 - l1) + lg * (1 - l2); yw = 14 - 6 * lg; WK.at(X, Y, yw)
        h1 = V((.40, Y - .34, .60)); h1b = V((.36, Y - .30, .82)); hs = h1.lerp(h1b, .5 + .5 * math.sin((f - 545) * .10)); q1 = P1 + V((-.08, .06, .05)); al = V(W((.17, -.05, .52))).lerp(q1, rg).lerp(hs, l1)
        h2 = V((-.40, Y - .32, .78 + .03 * math.sin(f * .13))); q2 = P2 + V((.08, .06, .05)); ar = V(W((-.17, -.05, .52))).lerp(q2, lg).lerp(h2, l2); sh = ss((f - 594) / 3)
        ex = "gr_awe" if f < 537 else "pt_huh" if f < 553 else "tn_glad" if f < 558 else "pt_ooh" if f < 573 else "bs_huh" if f < 595 else "pt_scream" if f < 604 else "tn_awe"
        hy = .42 * rg * (1 - ss((f - 555) / 4)) - .45 * lg * (1 - ss((f - 583) / 6)) + .30 * ss((f - 588) / 5); hn = .30 * dn + .10 * l1 * (1 - lg) + .26 * sh
        WK.pose(f, ex, armL=al, armR=ar, nb=True, look=1 if f < 555 or f > 588 else -1, head_yaw=hy, head_nod=hn, head_tilt=.10 * bump(f, 546, 9) - .10 * bump(f, 570, 8), lean=.42 * dn - .10 * sh, bob=-.17 * dn + .03 * bump(f, 597, 4))
    # ---- the toys
    if f < 537: land(D1, f, 489, .5, P1, 24, KD, 0.); D1.act(lid=.30, look=(0, .2), yaw=10 * math.sin(f * .1))
    else: hL = al; D1.put(P1.lerp(hL + V((.02, -.05, .06)), l1) if l1 < 1 else hL + V((.02, -.05, .06)), lerp(24, 2, l1) - 30 * bump(f, 577, 9), KD, None, roll=8 * math.sin(f * .2) * (l1 > .5)); D1.act(lid=.42 if f < 594 else .05, look=(-.5 * bump(f, 578, 10), .2 - .6 * ss((f - 594) / 3)), beak=.8 * bump(f, 553, 5), wing=.2 + .7 * bump(f, 546, 7), yaw=-35 * bump(f, 578, 10))
    if f < 563: land(D2_, f, 494, -.3, P2, -20, KD, 1.); D2_.act(lid=.30, look=(0, .2), yaw=8 * math.sin(f * .11 + 1))
    else: D2_.put(P2.lerp(ar + V((-.02, -.05, .06)), l2) if l2 < 1 else ar + V((-.02, -.05, .06)), lerp(-20, 8, l2), KD, None, roll=-8 * math.sin(f * .2) * (l2 > .5)); D2_.act(lid=.42 if f < 594 else .05, look=(.5 * bump(f, 578, 10), .2 - .6 * ss((f - 594) / 3)), beak=.8 * bump(f, 570, 5), wing=.2 + .7 * bump(f, 571, 7), yaw=35 * bump(f, 578, 10))
    tn = ss((f - 588) / 7); hp = .30 * math.sin(math.pi * max(0, min(1, (f - 588) / 7))); sl = 1 - ss((f - 588) / 1)
    if f < 520: land(BV, f, 498, 1.15, PB0, 200, KB, 2.)
    else: BV.put(PB0.lerp(PBV, max(0, min(1, (f - 588) / 7))) + V((0, 0, .14 * KB + hp)), 200 - 188 * tn, KB, None, sq=1 + .14 * bump(f, 591, 3) - .16 * bump(f, 596, 3) - .12 * bump(f, 586, 3))
    BV.act(lid=.46, look=(0, 0), yaw=-6 * ss((f - 596) / 4), tilt=8 * bump(f, 601, 6), nod=-5 * ss((f - 594) / 3) + 7 * bump(f, 601, 5), wing=.1 + .9 * ss((f - 593) / 3), ltilt=0)
    for t, p, yw_, st, k in OT: land(t, f, 490 + int(st * 2), p[0] * .8, p, yw_, k, st); t.act(lid=.25, look=(0, .1), yaw=9 * math.sin(f * .08 + st), beak=0)
    SPL.go(f, 492, (.1, 2.7, float(S.h(.1, 2.7, f))), .95, 20, v=.12, vz=.17, g=.0135, rk=.0)
    # ---- camera: down from the mountains to the wave, along with him, then into the dark glasses
    if f >= 600: bpy.context.view_layer.update(); LN = BV.gl.matrix_world @ V((.130 * 1.10, -.028, .002)); fw = (BV.gl.matrix_world.to_3x3() @ V((0, -1, 0))).normalized()
    else: LN, fw = V((.45, -.95, .33)), V((0, -1, 0))
    cams(f, [(420, 0, 478, (-3.2, -7.6, 4.2), (-.6, 9, 4.2), 47, (-1.0, -5.2, 1.75), (.1, 3.5, 1.15), 45, -1.2, 8, V((0, 3, .5)), .0), (468, 26, 527, (-1.6, -4.9, 1.45), (-.75, 1.4, .72), 45, (-.05, -3.9, 1.20), (.05, .5, .70), 43, .8, 8, V((-.4, .3, .7)), .0), (520, 18, 592, (.10, -3.55, 1.12), (.02, 0, .68), 42, (-.05, -3.05, 1.00), (.0, 0, .72), 40, -.8, 6, V((0, .1, .8)), .0),
             (587, 9, 606, (.34, -2.75, .52), (.22, -.4, .57), 42, (.36, -2.55, .49), (.24, -.4, .56), 41, 1.0, 6, V((.44, -.9, .35)), .0), (606, 8, 615, LN + fw * .5 + V((0, 0, .03)), LN, 30, LN + fw * .105, LN, 20, 0, 9, LN, .0)])
    S.set(f); WP.set(.5 + .5 * (f - 435) / 13 if f < 448 else 0)
if __name__ == "__main__": finish(anim)
