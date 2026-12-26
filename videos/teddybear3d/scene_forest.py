# Mississippi, autumn 1902. 121-585 "In 1902, President Theodore Roosevelt, Teddy to the newspapers, went hunting in Mississippi. Everybody else found a bear. He found... trees. So his helpers caught an old bear, and tied it up for him. Go on, Mister President! He refused! That's not fair!"
# No gun anywhere; the bear stays loosely tied, nothing says what became of it. SKETCH=1..5 renders the closing picture with a smaller and smaller bear (for make_sheets.py).
import os, sys; os.environ["BLIGHT"] = "autumn"
from tkit import *; from tkit import _em, _hull, _cyl, _solid
F0, F1 = 121, 585; PAPER_, TOSS, HB1, HB2, HB3, HUG, OWL, NET, YAWN, ROPE, BOW, PUSH, EYES, STOMP, FAIR = 206, 236, 298, 304, 311, 343, 352, 396, 409, 431, 449, 476, 502, 518, 559
SK = int(os.environ.get("SKETCH", 0))
# ---------------- set: ground, far wood in the mist, trunks, bushes
def ground(d, S):
    R = random.Random(3); d.rectangle((0, 0, *S), fill="#d98a44")
    for i in range(700):
        x, y, r, a = R.uniform(0, S[0]), R.uniform(0, S[1]), R.uniform(9, 19), R.uniform(0, 6.3); c = R.choice(("#e79a4c", "#cf7c3a", "#e8a850", "#c9703a", "#f0b45c", "#d2603a"))
        for ox in (-S[0], 0, S[0]):
            for oy in (-S[1], 0, S[1]): X, Y = x + ox, y + oy; d.polygon([(X + r * u * math.cos(a) - r * v * math.sin(a), Y + r * u * math.sin(a) + r * v * math.cos(a)) for u, v in ((-1, 0), (-.3, .42), (.4, .36), (1, 0), (.4, -.36), (-.3, -.42))], fill=c) if -30 < X < S[0] + 30 and -30 < Y < S[1] + 30 else None
gr = T.box("ground", (60, 24, .1), (8, 5, -.05), T.toon("fo_gr", "#ffffff", tex=tex("fo_ground", (1024, 1024), ground), shadow=(.60, .46, .74)), c="noline"); T.uv_box(gr, 2.6)
def farwood(d, S):
    w, h = S; a, b = (255, 236, 176), (250, 186, 104)
    for y in range(h): q = y / h; d.line((0, y, w, y), fill=tuple(int(lerp(u, v, abs(q - .45) * 1.6)) for u, v in zip(a, b)))
    for k, (c, n, W0, W1) in enumerate((("#f7c684", 60, 14, 30), ("#eeae6e", 44, 20, 44), ("#dd9060", 28, 30, 60))):
        R = random.Random(40 + k); top = h * (.30 - .08 * k); pts = [(0, 0)]
        for i in range(61): pts.append((w * i / 60, top + h * .05 * math.sin(i * 1.7 + k) + R.uniform(-.02, .02) * h))
        d.polygon(pts + [(w, 0)], fill=c)
        for i in range(120): x = R.uniform(0, w); y = top + h * R.uniform(-.03, .06); r = R.uniform(26, 58); d.ellipse((x - r, y - r, x + r, y + r), fill=c)
        for i in range(n): x = R.uniform(0, w); q = R.uniform(W0, W1) / 2; d.polygon([(x - q * .7, 0), (x + q * .7, 0), (x + q, h), (x - q, h)], fill=c)
        d.rectangle((0, h * (.90 - .02 * k), w, h), fill=c) if k < 2 else None
fw = pic("farw", tex("fo_far", (4096, 1100), farwood), 46, 12.4, (8, 13, 6.0)); fw.visible_shadow = False
R = random.Random(12); WOOD = []
FAR_T = [T.toon("fo_ft0", "#ffffff", tex=barktex("#c98a68", "#ad6c5c", "#dca27c"), shadow=(.78, .66, .82)), BARKF]
for i in range(26):                             # middle wood, paler with distance
    y = 4.2 + (i % 3) * 1.9 + R.uniform(-.4, .4); x = -8.6 + 1.28 * i + R.uniform(-.25, .25); trunk(f"mt{i}", x, y, R.uniform(.15, .25), 7.5, FAR_T[0 if y > 6.5 else 1], i, .012 if y < 6 else .008)
def crown(name, x, y, z, s, seed, n=9):
    r = random.Random(seed); o = puffball(name, [(r.uniform(-1.1, 1.1) * s, r.uniform(-.4, .5) * s, r.uniform(-.35, .55) * s, r.uniform(.5, .85) * s) for _ in range(n)], CROWN[seed % 5], .016, .55, 18); o.location = (x, y, z); return o
for i in range(15): crown(f"cr{i}", -7.5 + 2.15 * i, 4.6 + (i % 3) * 1.2, 4.35 + .35 * (i % 2), 1.0, i)
BX = [(-4.6, 2.9), (-2.4, 2.5), (.2, 3.0), (2.2, 2.6), (3.9, 3.1), (8.2, 3.0), (10.9, 2.8), (12.4, 3.1), (16.4, 2.7), (18.4, 3.2), (-6.6, 3.3)]
for i, (x, y) in enumerate(BX): s = .8 + .25 * (i % 3); puffball(f"bu{i}", [(0, 0, .30 * s, .46 * s), (.52 * s, .05, .22 * s, .36 * s), (-.50 * s, .08, .20 * s, .34 * s), (.1 * s, -.22 * s, .16 * s, .30 * s)], BUSHM[i % 3], .013).location = (x, y, 0)
for i, (x, y, r) in enumerate(((-3.4, 1.9, .24), (.95, 2.15, .27), (4.05, 1.75, .22), (8.15, 1.9, .24), (11.8, 2.0, .25), (17.3, 1.9, .26), (-6.2, 2.2, .3))): trunk(f"nt{i}", x, y, r, 7.5, None, 50 + i)
HX, HY = 9.75, .62; trunk("hugt", HX, HY, .235, 7.5, None, 77, roots=5); TX, TY = 14.55, 1.18; trunk("bigt", TX, TY, .36, 7.5, None, 81, .016, 7)
for i, (x, y, z, s) in enumerate(((9.4, .9, 4.3, .95), (14.7, 1.4, 4.5, 1.2), (13.1, 2.1, 4.75, .9), (6.4, 2.2, 4.5, .9), (1.6, 2.4, 4.6, .9), (-2.6, 2.2, 4.5, .9), (17.2, 2.0, 4.5, 1.))): crown(f"nc{i}", x, y, z, s, 60 + i)
def tuft(name, x, y, s, m):                      # ferns and grass, one object with thick blades
    r = random.Random(name); o = spikes(name, [((r.uniform(-.05, .05) * s, r.uniform(-.05, .05) * s, .02), (math.cos(a) * .8, math.sin(a) * .5 - .1, 1.0), s * r.uniform(.30, .48), s * .050) for a in [math.tau * k / 9 for k in range(9)]], m); o.location = (x, y, 0); _hull(o, .007, taper=0); return o
GRS = [mk("gr1", "#c9a23a", shade=(.66, .54, .70)), mk("gr2", "#8fa044", shade=(.60, .56, .74)), mk("gr3", "#e08a3a", shade=(.68, .50, .68))]
for i in range(30): x = -6 + .86 * i; y = (1.35, 2.4, -1.75, 1.9, -2.15)[i % 5] + .2 * math.sin(i * 2.1); tuft(f"tf{i}", x, y, .8 + .3 * (i % 3), GRS[i % 3]) if abs(x - TX) > 1.0 or y < 0 or y > 1.6 else None
MUSH = mk("mush", "#e2443a", gloss=.3)
for i, (x, y) in enumerate(((1.45, 1.05), (1.62, 1.2), (8.75, 1.15), (12.5, 1.3), (12.7, 1.2), (16.0, .9), (-2.8, 1.2))):
    h = .10 + .04 * (i % 2); o = lathe(f"ms{i}", [(0, -.02), (.026, -.02), (.020, h), (0, h)], WHT, "noline", 16, smooth=True); o.location = (x, y, 0); _hull(o, .005, taper=0); o = lathe(f"mh{i}", [(0, h + .055), (.035, h + .048), (.065, h + .020), (.070, h - .004), (.02, h - .006), (0, h - .004)], MUSH, "noline", 24, smooth=True); o.location = (x, y, 0); _hull(o, .006, taper=0)
r_ = random.Random(8); lf = [[] for _ in range(3)]
for i in range(520): lf[i % 3].append(((r_.uniform(-7, 20), r_.uniform(-2.9, 3.2), .012 + .004 * (i % 5)), r_.uniform(.030, .055), (r_.uniform(-.25, .25), r_.uniform(-.25, .25), r_.uniform(0, 6))))
for i, c in enumerate(("#f7cf4a", "#dc4a2c", "#f0862c")): leaf_mesh(f"lit{i}", lf[i], mk("lit" + c[1:], c, shade=(.70, .52, .68)))
for i in range(7): o = glow(f"mist{i}", (-5 + 4.2 * i, 3.55 + .3 * (i % 2), .75), (3.4, .95), "#fff0c8", .42)
SHAFT = flatm("shaft", "#fff2c0", 1., .13)
for i, x in enumerate((-3.2, .6, 3.0, 7.4, 11.4, 15.8)):       # sun beams between the trunks
    bm = bmesh.new(); q = [bm.verts.new(p) for p in ((x - 1.9, 2.75 + .05 * i, 6.5), (x - 1.2, 2.75 + .05 * i, 6.5), (x + .75, 2.75 + .05 * i, .05), (x - .25, 2.75 + .05 * i, .05))]; bm.faces.new(q); o = T.mesh_obj(f"sh{i}", bm, SHAFT, "noline", smooth=False); o.visible_shadow = False
# ---------------- hiding places of the other two bears (and a cub)
BSH = [puffball("hb1", [(0, 0, .34, .50), (.48, .06, .24, .38), (-.48, .04, .26, .40), (0, -.20, .16, .34)], BUSHM[0], .014), puffball("hb2", [(0, 0, .34, .52), (.50, .06, .22, .36), (-.50, .04, .26, .38), (.1, -.20, .16, .34)], BUSHM[2], .014)]
PC = 4.0; P1, P2 = V((PC - .50, .98, 0)), V((PC + .50, .98, 0)); BSH[0].location = P1; BSH[1].location = P2
HB = [Bear("bb1", "brown", .36), Bear("bb2", "dark", .34), Bear("bb3", "honey", .22, shaggy=False, seams=False)]
# ---------------- the owl in the hugged tree
HOL = T.ell("hol", (.105, .03, .135), (HX, HY - .235, 1.93), flatm("hole", "#3a2030"), c="noline"); HOL.visible_shadow = False; HR = torus("holr", .118, .022, (HX, HY - .232, 1.93), X90, BARKF, c="noline", seg=32, rs=8); HR.scale = (1, 1.28, 1); _hull(HR, .007, taper=0)
OW = _em("owl"); OW.location = (HX, HY - .24, 1.90); A(OW, T.ell("owb", (.085, .06, .10), (0, 0, 0), mk("owl", "#b98a6a"), c="noline"), .006); OWE = []
for s in (-1, 1): q = _em(f"owe{s}"); q.parent = OW; q.location = (s * .036, -.055, .030); OWE.append(q); o = T.ell(f"owa{s}", (.036, .012, .036), (0, 0, 0), WHT, c="noline", seg=20, rings=10); A(q, o, .005); o = T.ell(f"owp{s}", (.017, .010, .019), (0, -.010, 0), EYEB, c="noline", seg=14, rings=8); o.parent = q
o = spikes("owk", [((0, -.062, .008), (0, -.5, -1), .035, .012)], GLD); o.parent = OW; o = spikes("ows", [((s * .045, 0, .075), (s * .5, 0, 1), .06, .020) for s in (-1, 1)], mk("owl", "#b98a6a")); A(OW, o, .005)
# ---------------- cast and props
TR, H1, H2 = roosevelt(), helper1(), helper2(); BU = [.46, .46, .37, .29, .21, .15, .15, .15][SK]; OB = Bear("ob", "old", BU); OBX, OBY = TX - .10, TY - .84 + .38 * (.46 - BU)
def facepage(d, S):
    """front page: our president as a cartoon, lines instead of words"""
    w, h = S; I = "#33243a"; d.rectangle((0, 0, w, h), fill="#fff3d6")
    for y, a, b, t in ((.05, .10, .90, 26), (.105, .22, .78, 10)): d.rectangle((w * a, h * y, w * b, h * y + t), fill=I)
    d.rectangle((w * .10, h * .16, w * .90, h * .70), fill="#ffd98a", outline=I, width=8); x, y, r = w * .5, h * .47, w * .215; d.ellipse((x - r * 1.0, y - r, x + r * 1.0, y + r), fill="#ffffff", outline=I, width=10)
    d.polygon([(x - r * 1.75, y - r * .56), (x - r * .8, y - r * .72), (x - r * .72, y - r * 1.6), (x, y - r * 1.38), (x + r * .72, y - r * 1.6), (x + r * .8, y - r * .72), (x + r * 1.75, y - r * .56), (x, y - r * .40)], fill="#c98a4a", outline=I, width=9)
    for s in (-1, 1): a = x + s * r * .38; d.ellipse((a - r * .30, y - r * .32, a + r * .30, y + r * .28), outline=I, width=11, fill="#ffffff"); d.ellipse((a - 10, y - 14, a + 14, y + 12), fill=I); d.pieslice((x + (0 if s > 0 else -r * .82), y + r * .20, x + (r * .82 if s > 0 else 0), y + r * .74), 180, 360, fill="#8a5426", outline=I, width=5)
    d.chord((x - r * .45, y + r * .15, x + r * .45, y + r * .82), 0, 180, fill="#ffffff", outline=I, width=8); [d.line((x + i * r * .15, y + r * .50, x + i * r * .15, y + r * .80), fill=I, width=5) for i in (-1, 0, 1)]
    for c in (0, 1, 2):
        for i in range(5): x0 = w * (.10 + .28 * c); d.line((x0, h * (.755 + .043 * i), x0 + w * (.24 if i < 4 else .15), h * (.755 + .043 * i)), fill="#9a8a92", width=9)
NP = Sheet("npf", tex("fo_page", (620, 860), facepage), .46, .60, 10, 12)
GLS = magnifier("mgl", .115); NT = _em("net"); A(NT, rod("nth", V((0, 0, 0)), V((0, 0, .50)), .018, WOODP, c="noline"), .006); NH = _em("nethead"); NH.parent = NT; NH.location = (0, 0, .50); A(NH, torus("ntr", .48, .018, (0, -.48, 0), (0, 0, 0), RED, c="noline", seg=44, rs=8), .006)
NB = T.mesh_obj("ntb", bmesh.new(), T.flat("fo_net", "#fff6e0", 1., .55), "noline"); bm = bmesh.new(); G = [[bm.verts.new((.48 * math.cos(D2(a)) * math.cos(math.tau * i / 28), -.48 + .48 * math.cos(D2(a)) * math.sin(math.tau * i / 28), .62 * math.sin(D2(a)))) for i in range(28)] for a in (0, 12, 25, 38, 52, 66, 80)]
[bm.edges.new((g[i], g[(i + 1) % 28])) for g in G for i in range(28)]; [bm.edges.new((p[i], q[i])) for p, q in zip(G, G[1:]) for i in range(0, 28, 2)]; vs = [(e.verts[0].co.copy(), e.verts[1].co.copy()) for e in bm.edges]; bm.free(); bpy.data.objects.remove(NB); nb = []
for a, b in vs: q = T.bm_cyl(.0055, (b - a).length + .004, 5); q.transform(Matrix.Translation((a + b) / 2) @ (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4()); nb.append(q)
o = merged("ntb", nb, mk("netw", "#fff3d8", shade=(.80, .72, .84))); o.parent = NH; o.visible_shadow = False
ROPEM = mk("rope", "#f2c878", shade=(.72, .56, .62)); RP = Tube("rope", 220, .021, ROPEM, .0065); TAILS = [Tube(f"rt{i}", 14, .021, ROPEM, .0065) for i in range(2)]; LOOPS = [Tube(f"rl{i}", 22, .021, ROPEM, .0065) for i in range(2)]; KN = T.ell("knot", (.045, .040, .045), (0, 0, -9), ROPEM, c="noline", seg=18, rings=12); _hull(KN, .0065, taper=0)
CANE = None; ZZ = [T.ell(f"snz{i}", (.05,) * 3, (0, 0, -9), T.flat("fo_bub", "#cfeeff", 1., .75), c="noline", seg=22, rings=14) for i in range(1)]; _hull(ZZ[0], .10, taper=0); sg = T.ell("snzg", (.25, .1, .3), (-.35, -.8, .4), GLW, c="noline", seg=12, rings=8); sg.scale = (1,) * 3; sg.parent = ZZ[0]
for v in ZZ[0].data.vertices: v.co *= 20
for v in ZZ[0].children[0].data.vertices: v.co = v.co.normalized() * 1.12
LV = Leaves("lv", 26, .06); LW = Leaves("lw", 26, .085); ST = [star(f"st{i}", "#fff0a0") for i in range(6)]; [_hull(o, .12, taper=0) for o in ST]
finish_uv()
# loops of rope round bear and tree: hull of two circles, k = rope drawn so far
def ring_path(k, turns=2.25, n=220, u=BU):
    R1, R2, c1, c2 = u * 1.10, .43, V((OBX, OBY, 0)), V((TX, TY, 0)); th = [math.asin((R1 - R2) / (c2 - c1).length)]; ax = math.atan2(c2.y - c1.y, c2.x - c1.x); out = []
    P_ = [c1 + V((math.cos(a), math.sin(a), 0)) * R1 for a in np.linspace(ax + math.pi / 2 - th[0], ax + 3 * math.pi / 2 + th[0], 40)] + [c2 + V((math.cos(a), math.sin(a), 0)) * R2 for a in np.linspace(ax - math.pi / 2 + th[0], ax + math.pi / 2 - th[0], 40)]
    q = resample(P_ + P_[:1], 400); i0 = int(np.argmin(np.abs(q[:, 0] - (OBX + .02)) + 10 * (q[:, 1] > OBY)))          # starts in front of the belly
    for i in range(n): t = i / (n - 1) * k * turns; j = (i0 + t * 399) % 399; p = q[int(j)] * (1 - j % 1) + q[min(399, int(j) + 1)] * (j % 1); fr = clamp((OBY + .25 - p[1]) / .3); out.append((p[0], p[1], u * 1.02 + (.085 * min(1, u / .3)) * (t - 1.1) + .02 * math.sin(t * 9) - .05 * fr * math.sin(t * math.pi) ** 2))
    return out
def bow(k):
    """bow in front of the belly: springs open with k"""
    c = V((OBX + .02, OBY - BU * 1.10 - .035, BU * 1.02 - .02)); s = min(1., BU / .33)
    for i, sx in enumerate((-1, 1)):
        q = [c + V((sx * (.24 * math.sin(math.pi * t / 21) * 1.0) * s, -.03 - .03 * math.sin(math.pi * t / 21), (.085 * math.sin(math.tau * t / 21) * -sx * (-sx) + .055 * math.sin(math.pi * t / 21)) * s)) * 1 if k > 0 else c for t in range(22)]; q = [c + (V(p) - c) * k for p in q]; LOOPS[i].set(q, k > .03); q = [c + V((sx * (.055 + .10 * t / 13) * k * s, -.035 - .01 * t / 13, (-.24 * (t / 13) ** 1.2 * k) * s)) for t in range(14)]; TAILS[i].set(q, k > .03)
    KN.location = c + V((0, -.02, 0)); show(KN, k * s)
W1 = lambda f, a, x0, x1, f0, f1: x0 + (x1 - x0) * clamp((f - f0) / (f1 - f0))
VX = 5.0 / 150                                    # speed of the march
def smooth_go(f, f0, f1, x0, x1):                # way gone with soft start and stop
    T_ = f1 - f0; t = clamp(f - f0, 0, T_); r = min(8, T_ / 3); v = (x1 - x0) / (T_ - r); s = v * t * t / (2 * r) if t < r else v * (t - r / 2) if t < T_ - r else (x1 - x0) - v * (T_ - t) ** 2 / (2 * r); m = clamp(min(t, T_ - t) / r); return x0 + s, abs(s), m
def anim(f):
    cams(f, SHOTS)                               # the camera first: things that follow it must not see the frame rendered before
    if SK: f = 585
    LV.fall(f, (cam.location.x - 1.6, cam.location.x + 1.6, .80, 2.4, 0, 3.6), .017); LW.reset()
    [show(o, 0) for o in ST]; NP.shape(None, False); show(GLS, 0); show(NT, 0); show(ZZ[0], 0); RP.set([], False); bow(0)
    def mgl(a): bpy.context.view_layer.update(); GLS.location = a.ch.hand_world("R"); GLS.rotation_euler = (-.1, .55, .5); show(GLS)
    for i, b in enumerate(HB): b.root.location.z = -20
    TR.hide(); H1.hide(); H2.hide(); OB.root.location.z = -20
    if f < 330:                                   # ---- the march
        x = -.35 + VX * (f - 121); d = VX * (f - 121)
        up = ss((f - 160) / 9) * (1 - ss((f - 190) / 9)); rd = ss((f - PAPER_ + 8) / 7) * (1 - ss((f - TOSS - 1) / 5)); lk = ss((f - 246) / 8); w = math.sin(d / .66 * math.tau)
        aL = V((x + .10 + .11 * w, -.32, .60)); aR = V((x - .10 - .11 * w, -.30, .60)); yaw = 62
        if f < 330:
            tip = V((x - .36, -.26, 1.20 + .05 * math.sin(f * .55))); aR = aR.lerp(tip, up) if f < 200 else aR
            hp = V((x + .22, -.42, .70 + .012 * math.sin(f * .5))); half = .20; tl = 24
            if rd > 0: yaw = lerp(62, 22, rd); aL = aL.lerp(hp + V((half, .02, .02)), rd); aR = aR.lerp(hp + V((-half, -.02, .02)), rd)
            if lk > 0 and f >= 242: aR = V((x - .11 - .11 * w, -.30, .60)).lerp(V((x + .33, -.36, .80 + .01 * w)), lk)
            ex = "smile" if f < 158 else "smug" if f < 200 else "gr_awe" if f < 214 else "tn_down" if f < 222 else "angry" if f < 247 else "bs_huh"
            if f < 312: walk(TR, f, x, -.10, yaw, d, 1., expr=ex, nb=True, armL=aL, armR=aR, head_nod=.02 if f < 205 else .16 * rd, head_yaw=-.35 if f < 200 else -.30 * (1 - rd) - (.25 if f > 246 else 0), head_tilt=-.05 * up, look=0); mgl(TR) if lk > .6 else None
            # the newspaper sails in, is read, is thrown away
            if PAPER_ - 22 < f < TOSS + 26:
                u = clamp((f - PAPER_ + 22) / 20); s0 = V((x + 1.25, -.9, .10)); c = s0.lerp(hp + V((0, 0, .02)), eo(u, 2)) + V((0, 0, .12 * math.sin(u * math.pi))); rz, rx, ry = D2(12) + 1.6 * (1 - u), .22 + 1.2 * (1 - u) * math.sin(f * .5), .6 * (1 - u); cur = .05 + .10 * (1 - u)
                if f > TOSS: t = f - TOSS; h0 = V((x - VX * t + .22, -.42, .72)); c = h0 + V((.110 * t, -.006 * t, .066 * t - .0030 * t * t)); rz, rx, ry = D2(12) + .10 * t, .22 + .21 * t, .10 * t; cur = .10
                M = Matrix.Translation(c) @ Euler((-rx, ry, rz)).to_matrix().to_4x4(); NP.shape(lambda a, b: M @ V(((a - .5) * .40, -cur * math.sin(math.pi * a) + .02 * math.sin(a * 6 + f * .4) * (1 - u), (.5 - b) * .52)), f < TOSS + 25)
        for i, (h, x1) in enumerate(((H2, P2.x + .20), (H1, P1.x - .20))):          # the two helpers keep step behind him and stop at their bushes
            off = (-.80, -1.50)[i]; fs = 121 + (x1 - .35 * 0 - (-.35 + off)) / VX; hx = min(-.35 + off + VX * (f - 121), x1); go = 1 - ss((f - fs + 4) / 5); dd = hx - off + .35 * i; yh = .16 + .04 * i
            if f < fs + 1 or go > .01: ww = math.sin((dd / .66) * math.tau); walk(h, f, hx, yh, lerp(0, 64, go), dd, go, expr=("smile", "happy")[i] if f < 240 else "neutral" if f < 292 else "gr_awe", nb=True, head_yaw=-.3 * go, armL=V((hx + .12 + .11 * ww * go, yh - .22, .60)), armR=V((hx - .16 - .11 * ww * go, yh - .18, .60)))
            else:
                t0 = (HB2, HB1)[i]; j = ss((f - t0) / 5); sd = 1; hop = abs(math.sin((f - t0) * .32)) * .05 * j * (1 - ss((f - t0 - 24) / 8)); h.at(hx, yh, lerp(0, (-34, 34)[i], j)); h.pose(f, "neutral" if f < t0 - 1 else "dl_joy", nb=f > t0 - 3, bob=hop, legs=((.085, 0, max(0, hop - .02)), (-.085, 0, max(0, hop - .02))), armL=V((hx + .18, yh - .10, .60)).lerp(V((hx + .30, yh - .02, (.62, .92)[i])), j), armR=V((hx - .18, yh - .10, .60)).lerp(V((hx - .30, yh - .02, (.92, .62)[i])), j), head_tilt=(.10, -.10)[i] * j)
        if f > 285:
            for i, (b, t0, p) in enumerate(((HB[0], HB1, P1 + V((.05, .20, 0))), (HB[1], HB2, P2 + V((-.05, .20, 0))), (HB[2], HB3, V((PC, .10, 0))))):
                u = clamp((f - t0 + 2) / 7); k = 1 - math.exp(-u * 4) * math.cos(u * 7.5) if u < 1 else 1.; z = lerp(-1.35, (.34, .36)[i], k) if i < 2 else 0; wv = math.sin(f * .42 + i); uu = clamp((f - t0 + 3) / 9); b.at(p.x, p.y if i < 2 else lerp(1.60, p.y, uu), z if i < 2 else (-20 if uu <= 0 else .85 * math.sin(math.pi * uu)), (12, -12, 0)[i]); b.pose(yaw=6 * wv, tilt=5 * wv, wide=1.12, mouth="open" if f < t0 + 22 else "smile", open_=.7, arms=((1.15 + .15 * wv, -.35, 2.15), (-1.05, -.55, 1.30)) if i != 1 else ((1.05, -.55, 1.30), (-1.15 - .15 * wv, -.35, 2.15)), lid=bblink(f, i))
                if z > -1.3 and u < .9: BSH[min(i, 1)].scale = (1 + .06 * math.sin(f * 2.2),) * 3
                else: BSH[min(i, 1)].scale = (1,) * 3
    if 312 <= f < 380:                            # ---- he found trees
        x, d, m = smooth_go(f, 312, 336, 6.8, HX - .62) if f < 338 else (HX - .62, 0, 0); j = ss((f - HUG + 5) / 6); xx = lerp(x, HX - .455, j); yy = lerp(-.12, .40, j); hop = .10 * math.sin(math.pi * clamp((f - HUG + 5) / 6)); pe = ss((f - OWL - 6) / 6)
        if f < HUG - 5: g = V((x + .34, -.38, 1.12)); walk(TR, f, x, -.12, lerp(70, 30, ss((f - 333) / 6)), d, m, st=.22, expr="rm_puzzle" if f < 336 else "gr_awe", nb=True, armR=V((x + .33, -.38, .80)), armL=V((x + .16, -.10, .62)), head_nod=.08, head_yaw=.2 * math.sin(f * .3) - .15); mgl(TR)
        else:
            TR.at(xx, yy, lerp(50, 66, j)); s_ = .02 * math.sin(f * .5) * j * (1 - pe); TR.pose(f, "gr_awe" if f < HUG - 1 else "dl_joy" if f < OWL + 3 else "tn_awe" if f < 368 else "nervous", nb=True, bob=hop + s_, legs=((.085, 0, max(0, hop - .02)), (-.085, .05, max(0, hop - .02))), armL=V((x + .24, -.2, .7)).lerp(V((HX + .265, HY - .06, .84 + s_)), j), armR=V((x + .33, -.38, .80)).lerp(V((HX + .13, HY - .27, .98 + s_)), j), head_tilt=.16 * j * (1 - pe), head_nod=-.22 * pe, head_yaw=-.62 * j)
            fl = f - HUG + 5; p = V((x + .33, -.42, .80)); GLS.location = p + V((-.02 * fl, -.02 * fl, -.0063 * fl * fl)); lq = min(1, fl / 11); GLS.rotation_euler = (-.1 + 1.6 * lq, .55 * (1 - lq), .5 - 1.4 * lq)
            if fl >= 11: GLS.location = (x + .11, -.64, .038); GLS.rotation_euler = (1.5, 0, -.9)
            show(GLS)
        for i, o in enumerate(ST): u = (f - HUG - i % 2) / 12; a = D2(8 + 32 * i); o.location = (HX + (.40 + .35 * u) * math.cos(a), HY - .30, 1.0 + (.62 + .3 * u) * math.sin(a) * 1.2); show(o, .06 * math.sin(math.pi * clamp(u))) if i in (0, 1, 5) and 0 < u < 1 else None
    if 312 <= f < 400:
        k = ss((f - OWL) / 4) * (1 - ss((f - 372) / 5)); OW.location = (HX, HY - .23 - .05 * k, 1.80 + .115 * k); hide(OW, k < .02); q = 1 - (1 if f % 34 in (30, 31) else 0) * .9; [setattr(e, "scale", (1 + .15 * k, 1, q)) for e in OWE]; OW.rotation_euler = (.25 * k, .35 * math.sin((f - OWL) * .16) * k, -.5 * k)
    else: hide(OW)
    if f >= 356 or SK:                            # ---- the old bear
        cap = f < 424; dz = f < YAWN - 10; br = math.sin(f * .10); OB.at(OBX, OBY, 0, -10)
        yw = ss((f - YAWN) / 6) * (1 - ss((f - YAWN - 17) / 6)); ls = ss((f - 462) / 14); ey = ss((f - EYES) / 5); eyes = 1 + .50 * ey
        if SK: OB.pose(yaw=-22 if SK < 5 else -14, pitch=9, lid=float(SK == 6), tilt=(12 if SK == 7 else 0), ear=.25 * (SK == 7), wide=[1, 1.45, 1.55, 1.7, 1.85, 1.75, 1.75, 1.85][SK], brow="sad", mouth="sad" if SK < 5 else "smile", look=(-.4, .5) if SK < 5 else (0, .2), arms=((.80, -.70, .62), (-.80, -.70, .62)) if SK < 5 else ((.55, -.95, 1.05), (-1.02, -.55, 2.0 + .3 * (SK == 7))))
        else:
            tl = -9 * (1 - ss((f - 470) / 12)) + 9 * ss((f - 528) / 12) - 7 * ss((f - 556) / 10); lid = 1. if dz else lerp(1, .52, ss((f - YAWN + 6) / 5)) * (1 - ls) + ls * .30 * (1 - ey) if f < EYES + 6 else bblink(f, 3, 47)
            if yw > .1: lid = max(lid, yw)
            shk = 9 * math.sin((f - 532) * .52) * ss((f - 530) / 4) * (1 - ss((f - 550) / 6)); OB.pose(yaw=shk - 19 * ls + (3 * br if not dz else 0), pitch=-15 * (1 - ss((f - YAWN) / 5)) + 13 * yw + 9 * ls, tilt=tl + 2 * br, lid=lid, wide=eyes, brow="flat" if not ey else "sad", mouth="stitch" if yw < .06 and ey < .3 else "open" if yw >= .06 else "sad", open_=yw * 1.15, sq=1 + .018 * br + .04 * yw, look=(-.5 * ls, .5 * ls), ear=.12 * math.sin(f * .9) * bump(f, 484, 8), arms=((.80, -.70, .62), (-.80, -.70, .62)))
        if dz: p = OB.w((.0, -1.25, 2.02)); q = .5 + .5 * math.sin(f * .21); ZZ[0].location = p + V((.06, -.02, -.02)) ; ZZ[0].location = OB.w((.20, -1.10, 1.52)) + V((.05 * q, -.03, .02 * q)); show(ZZ[0], .035 + .055 * q)
    if 374 <= f < 473:                            # ---- caught, tied
        # helper 1 with the net, helper 2 with the rope
        x1 = OBX - 1.35; hx, d, m = smooth_go(f, 372, 392, x1 - .95, x1) if f < 424 else smooth_go(f, 424, 448, x1, x1 - 1.7); sw = ss((f - 386) / 9); off = ss((f - 421) / 9); H1y = -.02
        yw_ = bump(f, YAWN + 11, 12); th = lerp(-.10, 1.10, sw) * (1 - off) - .25 * off; g = V((hx + .42 * (1 - off) + .20 * off, H1y - .16, lerp(.95, 1.18, sw * (1 - off)) + .06 * yw_))
        walk(H1, f, hx, H1y, lerp(66, 58, sw) if f < 422 else lerp(58, -60, ss((f - 422) / 6)), d, m, st=.24, expr="smug" if f < 394 else "dl_joy" if f < 432 else "happy", nb=True, armL=g + V((math.sin(th), 0, math.cos(th))) * .13, armR=g) ; bpy.context.view_layer.update()
        NT.location = H1.ch.hand_world("R"); vL = H1.ch.hand_world("L") - NT.location; tgt = OB.w((0, -.05, 2.55)); dirn = V((math.sin(th), .0, math.cos(th)))
        if sw > .6 and off < 1: pass
        NT.rotation_mode = "QUATERNION"; dn = dirn; NH.rotation_euler = (-max(th, 0) * sw, 0, 0); s3 = Matrix((V((0, 1, 0)).cross(dn).normalized() * -1, V((0, 1, 0)), dn)); ax = dn; rad = (V((1, 0, 0)) - ax * ax.x).normalized(); yv = -rad; xv = yv.cross(ax); M3 = Matrix((xv, yv, ax)).transposed(); NT.rotation_quaternion = M3.to_quaternion(); show(NT)
        rx1 = OBX + .94; r0, d2, m2 = smooth_go(f, 414, 428, rx1 + 1.1, rx1) if f < 455 else smooth_go(f, 455, 472, rx1, rx1 + 1.3); pull = ss((f - BOW + 5) / 5) * (1 - ss((f - BOW - 4) / 7)); k = ss((f - ROPE) / 15)
        if f >= 414: hd = V((r0 - .36, -.26, .90 + .10 * pull)) if f < 455 else V((r0 + .2, -.22, .7)); walk(H2, f, r0, -.02, lerp(-62, 60, ss((f - 453) / 6)), d2, m2, expr="smile" if f < 446 else "grin", nb=True, armR=hd + V((.02, -.02, .03)), armL=hd + V((.14, .02, -.06)), lean=.05 - .12 * pull)
        if f >= 426:
            kk = max(.02, k); pt = ring_path(kk); end = V(pt[-1]); RP.set(pt)
            if f < BOW: h = H2.ch.hand_world("R"); TAILS[0].set([end.lerp(h, t / 13) - V((0, 0, .16 * math.sin(math.pi * t / 13) * (1 - pull))) for t in range(14)], True)
    if 470 <= f and SK < 5: RP.set(ring_path(1.))
    if (f >= BOW - 1 or SK) and SK < 5: u = f - BOW + 1; bow(1. if SK or u > 14 else 1 - math.exp(-u / 2.6) * math.cos(u * .8))
    if f >= 462 or SK:                            # ---- "Go on, Mister President!"
        xt = OBX - .98; x, d, m = smooth_go(f, 464, 492, xt - 1.65, xt); arr = f >= 492; fold = ss((f - STOMP + 6) / 6); fg = ss((f - FAIR + 4) / 6) * (1 - ss((f - 574) / 7)); turn = ss((f - STOMP + 5) / 6)
        ph = d / .56 * math.tau; dig = m * .16
        if not arr: walk(TR, f, x, -.12, 62, d, m, st=.28, expr="pt_huh" if f < 484 else "nervous", nb=True, lean=-.16 * m, head_yaw=.10, armL=V((x + .36, -.30, .80 + .03 * math.sin(f))), armR=V((x + .10, -.45, .72)))
        else:
            sh = math.sin((f - 520) * .62) * (1 - ss((f - 545) / 8)) * ss((f - 519) / 3); sh2 = math.sin((f - FAIR) * .55) * fg; st = clamp((f - STOMP + 8) / 8); lf_ = .16 * math.sin(math.pi * st) if st < 1 else 0; yw = lerp(62, 14, turn) + 14 * fg; cr = crossed(TR, fold)
            arL = cr["armL"]; arR = cr["armR"]
            if fg > 0 and f > STOMP: arL = tuple(V(arL).lerp(V((.27, -.30, 1.02 + .05 * sh2)), fg))
            ex = "dl_joy" if SK > 2 else "nervous" if f < 498 else "worried" if f < STOMP - 4 else "angry" if f < 582 else "angry"; TR.at(xt, -.12, yw); TR.pose(f, ex, nb=f < STOMP, legs=((.085, 0, lf_), (-.085, 0, 0)), armL=arL, armR=arR, poles=cr["poles"] if fg < .5 else {"R": (-.62, -.25, -.30)}, head_yaw=(.0 if f < STOMP else .26 * sh + .22 * sh2), head_nod=.22 if SK > 2 else .0, head_tilt=.0, bob=.012 * math.sin(f * .1) if f > 530 else 0)
        for i, (h, dx, dy) in enumerate(((H2, -.62, .10),)):
            hx, dh, mh = smooth_go(f, 464, 492, xt - 1.65 + dx, xt + dx * 1.04); rel = ss((f - 494) / 7); sho = ss((f - STOMP + 1) / 4); sad = ss((f - FAIR - 3) / 8)
            if f >= 496:
                hx, dh, mh = smooth_go(f, 496, 514, xt + dx * 1.04, xt - 2.6)
                if f < 516: walk(h, f, hx, dy, lerp(66, -62, ss((f - 496) / 5)), dh, mh, st=.28, expr="smile", nb=True)
            elif f < 497: walk(h, f, hx, dy, 66, dh, mh, st=.28, expr="ck_strain" if i == 0 else "laugh", nb=True, lean=.24 * mh, armL=V((x - .17, -.02 + dy * .3, .84)) if i == 0 else V((hx + .34, dy - .22, .84)), armR=V((x - .19, -.16, .74)) if i == 0 else V((hx + .22, dy - .26, .74)))
            else:
                go_ = bump(f, 502, 9); aL = V((x - .17, -.02 + dy * .3, .84)) if i == 0 else V((hx + .34, dy - .22, .84)); aL = aL.lerp(V((hx + .32, dy - .30, .92 + .10 * math.sin(f * .5))), rel).lerp(V((hx + .20, dy - .20, 1.24)), sho * (1 - sad)).lerp(V((hx + .10, dy - .24, .66)), sad); aR = V((x - .19, -.16, .74)) if i == 0 else V((hx + .22, dy - .26, .74)); aR = aR.lerp(V((hx - .18, dy - .06, .60)), rel).lerp(V((hx - .20, dy - .20, 1.22)), sho * (1 - sad)).lerp(V((hx - .02, dy - .28, .66)), sad)
                h.at(hx, dy, lerp(66, 36, rel)); h.pose(f, "smile" if f < STOMP else "pt_scream" if f < FAIR - 4 else "tn_cross" if f < FAIR + 5 else "worried", nb=f > STOMP - 3, armL=aL, armR=aR, head_nod=.18 * sad, bob=.05 * bump(f, STOMP + 3, 4))
    # leaves sweep over the lens where the scene starts
    if f < 142:
        fq = cam_quad(1.05, 46); bpy.context.view_layer.update()
    S = SHOTS; cams(f, S)
    if f < 140:
        fq = cam_quad(1.0, 46)
        for i, o in enumerate(LW.o): r = random.Random(i * 5 + 1); t = (f - 121) / 17; u0 = r.uniform(-.1, 1.1); v0 = r.uniform(-.05, 1.05); o.location = fq(u0 - (1.5 + r.uniform(0, .5)) * ss(t * .5 + .0) * 2 * (.3 + t), v0 - .25 * t + .1 * math.sin(i + t * 4)); o.rotation_euler = (t * 5 + i, t * 4, i); show(o, 1.0)
CX = lambda f: -.35 + VX * (f - 121)
DT = lambda: V((TR.x, -.1, 1.0)); DB = lambda: V((OBX, OBY, .9))
SHOTS = [(121, 0, 168, (-.45, -4.7, 1.16), (-.45, 0, 1.22), 47, (CX(168) - .30, -3.75, 1.22), (CX(168) - .36, 0, 1.10), 46, 0, 5, DT, .0),
         (162, 24, 212, (CX(162) + .16, -3.1, 1.22), (CX(162) + .02, 0, 1.04), 44, (CX(212) + .30, -2.55, 1.10), (CX(212) + .16, 0, .98), 44, 0, 4.5, DT, .0),
         (214, 26, 256, (CX(214) + .30, -2.6, 1.10), (CX(214) + .16, 0, .99), 44, (CX(256) - .10, -3.75, 1.22), (CX(256) - .24, 0, 1.08), 45, 0, 4.5, DT, .0),
         (252, 40, 326, (CX(252) - .10, -3.75, 1.22), (CX(252) - .24, 0, 1.08), 45, (PC + .10, -4.35, 1.24), (PC + .04, .3, .98), 45, 0, 5, lambda: V((PC, .2, 1.0)), .35),
         (314, 20, 372, (HX - 1.0, -3.6, 1.24), (HX - .85, .2, 1.10), 45, (HX - .24, -2.75, 1.30), (HX - .14, .2, 1.26), 44, 0, 4.5, lambda: V((HX, .1, 1.1)), .3),
         (365, 26, 426, (OBX - .75, -4.5, 1.40), (OBX - .64, .3, 1.10), 46, (OBX - .58, -4.35, 1.26), (OBX - .56, .3, 1.02), 46, 0, 5, DB, .3),
         (416, 16, 470, (OBX + .30, -4.35, 1.26), (OBX + .34, .3, 1.02), 46, (OBX + .12, -3.25, 1.14), (OBX + .10, .3, .92), 45, 0, 5, DB, .25),
         (460, 26, 500, (OBX - .76, -5.2, 1.25), (OBX - .68, .2, 1.04), 46, (OBX - .74, -4.95, 1.20), (OBX - .66, .2, 1.02), 46, 0, 5, lambda: V((OBX - .6, 0, 1.0)), .1),
         (494, 20, 560, (OBX - .52, -4.35, 1.14), (OBX - .46, .1, 1.0), 46, (OBX - .47, -3.95, 1.10), (OBX - .43, .1, .99), 46, 0, 5, lambda: V((OBX - .5, 0, 1.0)), .2),
         (556, 26, 600, (OBX - .47, -4.0, 1.10), (OBX - .43, .1, .99), 46, (OBX - .42, -4.25, 1.10), (OBX - .42, .1, 1.02), 46, 0, 5, lambda: V((OBX - .5, 0, 1.0)), .1)]
if SK > 4: SHOTS = [(0, 0, 600, (OBX - .02, -1.42, .36), (OBX - .02, .3, .29), 34, (OBX - .02, -1.42, .36), (OBX - .02, .3, .29), 34, 0, 9, DB, 0.)]
KICKS += [(HB1, .25), (HUG, .5), (NET, .3), (BOW, .3), (STOMP, .7)]
if __name__ == "__main__": run2(anim)
