# The giant keyboard on a desk today. 0-88 "Why aren't keyboards in ABC order? They used to be."   947-1186 "Today, there are no metal arms ... Typewriter. Go on, try it!", which runs back into frame 0
import os; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl
END = 1187; PULL, BACK = 967, 998; FLOP = 1012; PH = 1037
# ---------------- set: a desk seen by somebody very small
YW = 3.7; DSK = T.toon("dk_top", "#ffffff", tex=P.planks("dk_topp", "#e79a55", "#b0673a", 5, vertical=False, knots=False, nails=False, grain=.25, size=1024), shadow=SH); WL = T.toon("dk_wall", "#ffffff", tex=P.planks("dk_wallp", "#ffc24d", "#f0a83a", 7, knots=False, nails=False, grain=.10, size=512), shadow=(.84, .60, .62))
d_ = T.box("desk", (14, 6.6, .3), (0, -.7, -.15), DSK); T.uv_box(d_, 3.0); T.box("deskb", (14, .12, .42), (0, 2.62, -.02), sf("dkb", "#a45f34")); w_ = T.box("bwall", (18, .2, 11), (0, YW + .1, 3.2), WL); T.uv_box(w_, 3.0)
def winp(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((74, 160, 240), (190, 232, 255)))) for y in range(h)]
    for cx, cy, r in ((.28, .26, .10), (.40, .22, .13), (.53, .27, .10), (.70, .50, .08), (.80, .47, .11), (.91, .51, .08)): d.ellipse(((cx - r) * w, (cy - r * .8) * h, (cx + r) * w, (cy + r * .8) * h), fill="#ffffff")
    for cx, r, c in ((.1, .30, "#6fc46a"), (.5, .36, "#5ab45f"), (.95, .34, "#7bd070")): d.ellipse(((cx - r) * w, h * (1.10 - r * .7), (cx + r) * w, h * 1.6), fill=c)
WF = sf("winf", "#fffaf0"); WX, WZ = -1.45, 3.0; picture("win", tex("kd_win", (700, 800), winp), 2.1, 2.4, (WX, YW - .02, WZ), c=W, d=.02)
for s in (-1, 1): box(f"wf{s}", .16, .16, 2.7, (WX + s * 1.10, YW - .06, WZ), WF, .02, c=W); box(f"wg{s}", 2.36, .16, .16, (WX, YW - .06, WZ + s * 1.27), WF, .02, c=W)
box("wh", .09, .09, 2.4, (WX, YW - .06, WZ), WF, .01, c=W); box("wi", 2.1, .09, .09, (WX, YW - .06, WZ + .15), WF, .01, c=W); box("ws", 2.7, .34, .10, (WX, YW - .14, WZ - 1.40), WF, .02, c=W)
for i, z in enumerate((2.35, 3.75)): shelf(f"sh{i}", .55, 4.2, YW, z, d=.62); books(f"bo{i}", .75, YW - .34, z + .03, 13, 3 + i * 4, .86, d=.46, k=3.2)
def pot(n, x, y, r, col):
    o = lathe(n, [(0, 0), (r * .72, 0), (r * .98, r * 1.25), (r * 1.10, r * 1.25), (r * 1.10, r * 1.5), (r * .92, r * 1.5), (r * .9, r * 1.35), (0, r * 1.35)], sf("pot" + col[1:], col), "noline", 40); o.location = (x, y, 0); _hull(o, .012, taper=.2)
    G_ = sf("leaf", "#3fae5a")
    for i in range(11): a = i * 2.4; t = .15 + .55 * (i % 4) / 3; L = r * (2.3 - .5 * t); q = T.mesh_obj(f"{n}l{i}", T.bm_sphere(1, 16, 10), G_, "noline"); q.scale = (r * .22, r * .07, L * .5); dr = V((math.cos(a) * math.sin(t), math.sin(a) * math.sin(t), math.cos(t))); q.rotation_mode = "QUATERNION"; q.rotation_quaternion = dr.to_track_quat("Z", "Y"); q.location = V((x, y, r * 1.35)) + dr * L * .48; _hull(q, .05, taper=0)
pot("pl", 1.72, 1.55, .34, "#e2466a")
MG = lathe("mug", [(0, 0), (.36, 0), (.40, .03), (.40, .86), (.42, .90), (.38, .90), (.36, .80), (0, .80)], sf("mug", "#2fb0a0", gloss=.4), "noline", 48); MG.location = (-1.62, 1.25, 0); _hull(MG, .013, taper=.2); q = torus("mugh", .23, .055, (-2.03, 1.25, .46), UP, sf("mug", "#2fb0a0", gloss=.4), c="noline", seg=32, rs=12); _hull(q, .013, taper=.2)
def pencil(n, a, b, r, col): a, b = V(a), V(b); u = (b - a).normalized(); [_hull(rod(f"{n}{i}", p, q, r, sf("pn" + c[1:], c), c="noline"), .011, taper=0) for i, (p, q, c) in enumerate(((a, b - u * .22, col), (a - u * .10, a, "#ff8fb0"), (a - u * .02, a + u * .05, "#cfd6e4")))]; k = T.cyl(n + "t", r, .24, (0, 0, 0), sf("pnt", "#ffe0b0"), c="noline", seg=20, r2=.012); k.rotation_mode = "QUATERNION"; k.rotation_quaternion = u.to_track_quat("Z", "Y"); k.location = b - u * .10; _hull(k, .011, taper=0); t = T.ell(n + "p", (.026,) * 3, b + u * .005, INK2, c="noline")
pencil("p1", (-1.72, 1.20, .5), (-1.95, 1.25, 1.72), .060, "#ff5a4a"); pencil("p2", (-1.55, 1.35, .5), (-1.40, 1.45, 1.86), .060, "#ffc62e"); pencil("p3", (-1.50, 1.10, .5), (-1.18, 1.05, 1.52), .055, "#8e5bd0")
pencil("p4", (-.95, -1.36, .065), (.55, -1.14, .065), .062, "#4fb05a")
box("nt", .52, .52, .03, (1.12, -.98, .015), sf("note", "#ff9ec4"), .004).rotation_euler = (0, 0, -.16); box("nt2", .50, .50, .02, (1.13, -.97, .04), sf("note2", "#ffb8d4"), .004).rotation_euler = (0, 0, -.06); box("er", .34, .20, .14, (-1.28, -.95, .07), sf("er", "#fffaf0"), .03).rotation_euler = (0, 0, .4); box("er2", .20, .212, .152, (-1.215, -.922, .07), sf("er2", "#3b78c9"), .02).rotation_euler = (0, 0, .4)
for n in ("nt", "nt2", "er", "er2"): _hull(bpy.data.objects[n], .009, taper=0)
# the monitor
MY, MZ, SW, SHH = 1.42, 2.02, 2.36, 1.36; FR = sf("mon", "#3a3f63", gloss=.3); _hull(box("mo", SW + .20, .16, SHH + .20, (0, MY, MZ), FR, .05), .013, taper=.2); SCR = box("ms", SW, .02, SHH, (0, MY - .085, MZ), T.flat("scr", "#eaf6ff", 1.0), 0); SCR.visible_shadow = False; _hull(box("mst", .34, .10, .8, (0, MY + .12, 1.0), FR, .02), .011, taper=0); _hull(lathe("msb", [(0, 0), (.55, 0), (.55, .05), (.50, .08), (0, .08)], FR, "noline", 40), .011, taper=0); bpy.data.objects["msb"].location = (0, MY + .05, .0)
SY = MY - .099; LW = [glyph(f"tw{i}", c, .215, INK2, None, (-.99 + .22 * i, SY, MZ + .36), UP) for i, c in enumerate(WORD)]; COLS = [ACC["A"], ACC["B"], ACC["C"]]
LA = [glyph(f"ab{i}", c, .46, T.flat("ab" + k[1:], k, 1.0), None, (-.78 + .52 * i, SY, MZ + .34), UP) for i, (c, k) in enumerate(zip("ABC?", ("#ff4a3a", "#2fb84f", "#2a94f0", "#2a2240")))]; CUR = box("cur", .030, .004, .27, (0, SY, MZ + .36), INK2, 0); CUR.visible_shadow = False
# a little picture on the monitor: the metal arms, crossed out
JM = _em("jm"); JM.location = (.05, SY, MZ + .02); JX = []
def _jp(o, z): o.parent = JM; o.location = (o.location.x, z, o.location.z); o.visible_shadow = False
for i in range(9):
    a = math.radians(14 + 19 * i); u = V((math.cos(a), 0, math.sin(a))); q = box(f"ja{i}", .34, .004, .034, u * .36, T.flat("jarm", "#7f8bb8", 1.0), 0); q.rotation_euler = (0, -a, 0); _jp(q, 0); q = T.cyl(f"jd{i}", .062, .006, u * .56, T.flat("jd" + str(i % 3), ("#ff4a3a", "#2fb84f", "#2a94f0")[i % 3], 1.0), c="noline", seg=28); q.rotation_euler = (math.pi / 2, 0, 0); _jp(q, -.004)
for i in (0, 1): q = box(f"jx{i}", .92, .004, .080, (0, 0, .30), T.flat("jx", "#e0283a", 1.0), 0); q.rotation_euler = (0, (-1) ** i * .62, 0); _jp(q, -.012 - .003 * i); JX.append(q)
# the phone
PF_ = _em("ph"); A(PF_, box("phb", .98, .10, 1.74, (0, 0, 1.12), sf("phone", "#2a2240", gloss=.5), .06), .012); A(PF_, box("phst", .62, .34, .56, (0, .02, -.04), GLD, .03), .010); q = box("phs", .87, .012, 1.56, (0, -.054, 1.12), T.flat("phs", "#dff1ff", 1.0), 0); q.parent = PF_; q.visible_shadow = False
for i, (x, z, w, c) in enumerate(((-.12, 1.68, .52, "#ffffff"), (.12, 1.46, .52, "#5fd07a"))): q = box(f"phm{i}", w, .012, .16, (x, -.062, z), T.flat("phm" + c[1:], c, 1.0), .0); q.parent = PF_; q.visible_shadow = False; [setattr(k, "parent", PF_) or setattr(k, "visible_shadow", False) for k in [box(f"phl{i}{j}", w * (.74 - .25 * j), .010, .022, (x - w * .07 - (w * .125) * j, -.070, z + .030 - .058 * j), T.flat("phl" + str(i), ("#b9c4dc", "#e8fff0")[i], 1.0), 0) for j in range(2)]]
PK = {}; q = box("phk", .87, .010, .50, (0, -.061, .62), T.flat("phk", "#a9bcdc", 1.0), 0); q.parent = PF_; q.visible_shadow = False
PW_, PH_ = T.flat("phkw", "#ffffff", 1.0), T.flat("phkh", "#ffd021", 1.0)
for c, (x, j) in slots(QWERTY, .084).items(): x = x * .98 - (0, -.02, -.06)[j] * .084 * 4 + (0, 0, 0)[j]; q = box("pk" + c, .070, .010, .108, (x, -.068, .775 - .128 * j), PW_, 0); q.parent = PF_; q.visible_shadow = False; g = glyph("pg" + c, c, .060, INK2, PF_, (x, -.0745, .775 - .128 * j), UP); PK[c] = q
q = box("pks", .46, .010, .07, (0, -.068, .415), PW_, 0); q.parent = PF_; q.visible_shadow = False
finish_uv()
# ---------------- cast
K = Keyboard("kb", 0, .155); SQ, SA = slots(QWERTY, K.P_), slots(ABC, K.P_); H = hero(); ST = stars(8); RY_ = Ray("ry", 10); RS = Ray("rs", 7); DOT = lathe("dome", [(0, 0), (.055, 0), (.045, .03), (.022, .05), (0, .055)], sf("dome", "#ff8fb0"), "noline", 24); _hull(DOT, .005, taper=0); DOT.location = K.M @ (K.loc(SQ["H"]) + V((0, 0, .005))); DOT.rotation_euler = (K.TH, 0, 0)
HOPS = [(-10, "G"), *HOPS0]
H2 = [(947, "G"), (FLOP, "G"), (1024, "G"), (1034, "D"), *TYPE, (1164, "R"), (1182, "G"), (1200, "G")]
P0 = K.top(K.loc(SQ["G"]))
HSH = shadow("hsh", .20, .13)
def hshade(p, h):
    """shadow of the hero on the keys: small and tight high up, wide when he lands"""
    HSH.matrix_world = Matrix.Translation(p + V((0, -.02, .012))) @ K.M.to_3x3().normalized().to_4x4() @ Matrix.Diagonal((*(3 * (1.15 - .50 * min(1, h),)),)).to_4x4()
def crouch(f, hops, lens):
    """1 just before the feet leave the key"""
    for (t, c), (t2, c2) in zip(hops, hops[1:]):
        if t <= f < t2: dx = abs(K.loc(SQ[c2]).x - K.loc(SQ[c]).x) / .4; L = min(lens + dx, t2 - t - 1) if t2 - t < lens + 3 else lens + dx; q = t2 - L - f; return ss(1 - q / 4) if 0 <= q < 4 and t2 - t > lens + 3 else 0
    return 0
def jlegs(u):
    """legs of a jump: push off (feet trail), tuck at the top, reach for the landing"""
    k = math.sin(math.pi * u) ** 2; r = ss((u - .5) / .4); b = (1 - r) * ss(u / .2); return [(.045 + .03 * r, .12 * b - .07 * r * (1 - u) * 4, .05 * b + .17 * k), (-.045 - .03 * r, .07 * b - .05 * r * (1 - u) * 4, .02 * b + .20 * k)]
def flight(f, hops, S, lens=9):
    """(position, height, side) of the hero: he stands on a key, then jumps so that he lands on the frame of the next one"""
    i = max([j for j, (t, c) in enumerate(hops) if t <= f], default=0); t, c = hops[i]; a = K.loc(S[c])
    pr = lambda n: .30 + .70 * math.exp(-max(0, n) / 3)
    if i + 1 < len(hops):
        t2, c2 = hops[i + 1]; b = K.loc(S[c2]); L = min(lens + 1.0 * abs(b.x - a.x) / .4, t2 - t - 1 if t2 - t < lens + 3 else lens + 1.0 * abs(b.x - a.x) / .4); u = (f - t2 + L) / L
        if u > 0: h = (.15 + .22 * abs(b.x - a.x) + (.10 if L > 8 else 0)) * 4 * u * (1 - u); return K.top(a, .3 * (1 - u)).lerp(K.top(b, .3 * u), u), h, (1 if b.x > a.x else -1) * (abs(b.x - a.x) > .05), c, 0., u
    n = f - t; return K.top(a, pr(n)), 0., 0, c, pr(n), 0.
def anim(f):
    for o in [*ST]: show(o, 0)
    end = f > 900; w = math.sin(f * .30); PF_.location = (6, .98, 0); [setattr(q.data.materials, "__setitem__", None) if False else q.data.materials.__setitem__(0, PW_) for q in PK.values()]
    S = SQ; press = {}; litk = {}
    if not end:
        # ---- keys
        if f >= ORDER - 2: S = SA
        for i, c in enumerate(sorted(SQ)):
            land = {"A": 77, "B": 79, "C": 81}.get(c, 79 + (i * 5) % 6); go = ORDER - 1 + (i * 7) % 4; u = max(0, min(1, (f - go) / (land - go))); a, b = K.loc(SQ[c]), K.loc(SA[c]); m = math.sin(math.pi * u); g_ = i * 2.39996; r_ = math.sqrt((i + .5) / 26); p = a.lerp(b, ss(u)).lerp(V((1.12 * r_ * math.cos(g_), .30 + .42 * r_ * math.sin(g_), .72 + .12 * (i % 3))), .9 * m ** 1.2)
            sh = .010 * math.sin(f * 2.6 + i * 2) * (56 < f < go) * ss((f - 56) / 6); K.put(c, p + V((sh, 0, abs(sh))), -.0 + .8 * math.exp(-max(0, f - land) / 2.5) * (f >= land), .35 * m * (-1) ** i)
        for c, t in ((x[1], x[0]) for x in HOPS0): litk[c] = t <= f < ORDER
        T0, T1 = ORDER, 85
        if f <= T0:
            p, h, sd, c, pr, u = flight(f, HOPS, SQ); K.put(c, K.loc(SQ[c]), pr) if u == 0 and f < ORDER - 1 else None
            air = min(1, h * 6); tk = ss((f - 14) / 6) * (1 - ss((f - 22) / 3))
            q = V((-.10, -.24, .84)), V((.24, -.05, .66))
            hshade(p, h); H.at(p.x, p.y, 8 + 26 * sd * air, p.z + h); up = lambda s: V((s * .33, -.08, 1.05)); wav = .04 * w
            shr = ss((f - 54) / 4); aR = q[0].lerp(V((-.34, -.10, .84)), shr); aL = q[1].lerp(V((.34, -.10, .84)), max(shr, 0)); pt = bump(f, 16, 9); aL = aL.lerp(V((.30, -.30, .66)), pt)
            H.pose(f, "confused" if f < 24 else "pt_huh" if f < 33 else "grin" if f < 52 else "skeptical" if f < 60 else "pt_ooh", nb=f > 8, armL=tuple(aL.lerp(up(1), air)), armR=tuple(aR.lerp(up(-1), air)), legs=jlegs(u) if u > 0 else ((.045, 0, 0), (-.045, 0, 0)), head_tilt=(.10 + .05 * w) * (1 - air), head_nod=.12 * pt + .10 * (1 - air) * (33 <= f < 54), squash=1 - .13 * crouch(f, HOPS, 9) + .09 * air * (u < .35) - .13 * pr * (pr > .35) * (f > 30) + .05 * air, lean=.04)
        else:
            u = (f - T0) / (T1 - T0); a, b = K.top(K.loc(SQ["C"])), K.top(K.loc(SA["N"])) ; pr = .8 * math.exp(-max(0, f - T1) / 3) if f >= T1 else 0
            if f < T1: p = a.lerp(b, u); p.y += .34 * math.sin(math.pi * u); h = 1.05 * 4 * u * (1 - u)
            else: K.put("N", K.loc(SA["N"]), pr); p = K.top(K.loc(SA["N"]), pr); h = 0
            air = min(1, h * 3); fl = .10 * math.sin(f * 1.3); hshade(p, h); H.at(p.x, p.y, 30 * math.sin(u * 5) * (f < T1), p.z + h); H.pose(f, "pt_scream" if f < 78 else "tn_glad" if f < T1 else "grin", nb=True, armL=tuple(V((.30, -.06, .95)).lerp(V((.40, -.05, 1.12 + fl)), air)), armR=tuple(V((-.30, -.06, .95)).lerp(V((-.40, -.05, 1.12 - fl)), air)), legs=[(x + (.03 if x > 0 else -.03) * air, y, z + fl * (.4 if x > 0 else -.4) * air) for x, y, z in (jlegs(u) if u < 1 else [(.055, 0, 0), (-.055, 0, 0)])], squash=1 - .15 * pr + .05 * air + .07 * air * (u < .3), head_tilt=.12 * math.sin(f * .5) * air)
        for c, k in K.k.items(): k.lit(litk.get(c, False))
        for i, o in enumerate(LA): e = 1 + .16 * math.exp(-max(f - 33 - 3 * i, 0) / 4) * (f >= 33 + 3 * i) + .03 * math.sin(f * .2 + i) - 0; show(o, .46 * e); o.rotation_euler = (math.pi / 2, .06 * math.sin(f * .15 + i * 1.3), 0)
        [show(o, 0) for o in LW]; show(CUR, 0); show(JM, 0); show(DOT, 0); RY_.set(f, ORDER + 1, K.top(K.loc(SQ["G"])) + V((0, -.2, .3)), .9, 10); RS.set(f, 85, K.top(K.loc(SA["N"])) + V((0, -.25, .02)), .3, 8, 10, 170)
    else:
        show(DOT, 1); kx = {}
        lift = ss((f - PULL) / 8) * (1 - ss((f - BACK + 7) / 7)); cr = max(bump(f, PULL - 1, 8), bump(f, BACK - 2, 7)); p, h, sd, c0, pr, u = flight(f, H2, SQ, 9 if f < 1090 or f > 1166 else 20)
        for i, c in enumerate(sorted(SQ)):
            l = K.loc(SQ[c]); k = 0.
            t = f - FLOP - ((SQ[c][0] - SQ["G"][0]) ** 2 + (K.y[SQ[c][1]] - .395) ** 2) ** .5 * 7; k = max(k, 1.1 * math.sin(math.pi * max(0, min(1, t / 9)))) - .35 * math.sin(math.pi * max(0, min(1, (t - 9) / 8)))
            if c in QWERTY[0]: t = f - 1077 - 1.5 * QWERTY[0].index(c); k = max(k, .7 * math.sin(math.pi * max(0, min(1, t / 8)))); litk[c] = 0 < t < 9 or 1098 <= f < 1102 and False
            K.put(c, l, k); kx[c] = k
        for t, c in TYPE: litk[c] = litk.get(c, False) or t <= f < t + 5
        fl = f - FLOP; sit = ss((f - FLOP + 7) / 7) * (1 - ss((f - FLOP - 5) / 7)) if f < 1024 else 0
        if u == 0 and not (FLOP - 10 < f < FLOP + 12): K.put(c0, K.loc(SQ[c0]), max(pr if f > 949 else .3, kx.get(c0, 0)))
        air = min(1, h * 5); up = lambda s: V((s * .34, -.08, 1.06 + .03 * w * s)); aL, aR = V((.20, -.08, .62)), V((-.20, -.08, .62)); ex = "smile"; yaw = 28 * sd * air; lean = .04; legs = [(.045, 0, .07 * air), (-.045, 0, .11 * air)]; bob = 0; nod = tilt = 0.; sq = 1 - .14 * pr * (pr > .35) + .05 * air; z = 0.; nb = False
        if f < FLOP - 12:                       # "Today, there are no metal arms."
            op = ss((f - 947) / 7) * (1 - ss((f - PULL + 7) / 6)); aL, aR = aL.lerp(V((.38, -.12, .92)), op), aR.lerp(V((-.38, -.12, .92)), op); ex = "grin" if f < PULL - 3 else "bs_huh" if f < 974 else "pt_huh" if f < 984 else "grin"; nb = True; sq = 1; yaw = 6 + 20 * cr; bob = -.27 * cr; lean = .04 + .55 * cr
            kc, km = K.loc(SQ["H"]), V((P0.x + .02, P0.y - .27, P0.z + .74)); foot = K.M @ kc; tl = 0
            if lift > 0:
                kk = K.k["H"].root; m = foot.lerp(km + V((0, .06, 0)), lift); m += V((.10, -.16, 0)) * math.sin(math.pi * lift); kk.location = m; kk.rotation_euler = (lerp(K.TH, math.pi / 2, lift), 0, .10 * math.sin(f * .35) * lift)
            if PULL - 8 < f < BACK + 6:
                kk = K.k["H"].root; g = ss((f - PULL + 8) / 7) * (1 - ss((f - BACK) / 6)); R_ = Euler(kk.rotation_euler).to_matrix(); aL = aL.lerp(H.at(P0.x, P0.y, yaw, P0.z) and V(H.loc(kk.location + R_ @ V((.105, 0, .055)))), g); aR = aR.lerp(V(H.loc(kk.location + R_ @ V((-.105, 0, .055)))), g); nod = .16 * bump(f, 979, 8); tilt = .10 * math.sin(f * .28)
        elif f < 1024:                          # "Nothing can jam."
            u = max(0, min(1, (f - FLOP + 11) / 11)); n = fl; bz = max(0, min(1, (f - FLOP - 5) / 7)); h = .95 * 4 * u * (1 - u) + .22 * 4 * bz * (1 - bz); s_ = ss((u - .35) / .5) * (1 - ss(bz)); z = -.44 * s_ - .03 * math.exp(-max(0, n) / 3) * (n >= 0); air = min(1, h * 3); ex = "tn_glad" if n < 0 else "laugh"; nb = True
            legs = [tuple(V((c * .05, 0, .05 * air)).lerp(V((c * .14, -.36, .47 + .04 * c)), s_)) for c in (1, -1)]; aL, aR = V((.30, -.06, .80)).lerp(up(1), max(air, .4)), V((-.30, -.06, .80)).lerp(up(-1), max(air, .4)); p = P0.copy(); sq = 1 - .16 * math.exp(-max(0, n) / 2.5) * (0 <= n < 8) + .05 * air; lean = -.12 * s_; yaw = 4
        elif f < 1084:                          # "But your phone still does it"
            g = ss((f - 1036) / 6) * (1 - ss((f - 1072) / 6)); yaw = yaw * (1 - g) + 30 * g; aR = aR.lerp(V((-.20, -.04, .64)), g); aL = aL.lerp(V((.36, -.26 + .02 * w, .94)), g).lerp(up(1), air); aR = aR.lerp(up(-1), air); ex = "grin" if f < 1036 else "pt_ooh" if f < 1047 else "grin" if f < 1070 else "smile"; nb = True; tilt = .07 * math.sin(f * .22) * g
        elif f < 1168:                          # one very long word
            aL, aR = V((.24, -.10, .74)).lerp(up(1), air), V((-.24, -.10, .74)).lerp(up(-1), air); ex = "smile" if f < 1094 else "happy" if f < TYPE[-1][0] else "laugh"; nb = True; tilt = -.10 * sd * air
            if f >= TYPE[-1][0]: j = f - TYPE[-1][0]; q = ss(j / 4); aL, aR = aL.lerp(V((.32, -.06, 1.12 + .03 * w)), q), aR.lerp(V((-.32, -.06, 1.12 - .03 * w)), q); yaw = 0
        else:                                   # "Go on, try it!"
            g = ss((f - 1166) / 5) * (1 - ss((f - 1181) / 5)); q = ss((f - 1178) / 7); aL, aR = V((.24, -.05, .66)), V((-.22, -.08, .70)).lerp(V((-.10, -.24, .84)), q); aR = aR.lerp(V((-.13, -.42, .92 + .02 * w)), g * (1 - q)); aL = aL.lerp(up(1), air * .6); ex = "laugh" if f < 1172 else "grin" if f < 1183 else "confused"; nb = True; tilt = (.10 + .05 * w) * q; yaw = 8 * q + yaw * .5
        if TYPE[-1][0] < f < 1168: h *= .35      # stay below the word
        if u > 0 and not (FLOP - 12 <= f < 1024): legs = jlegs(u); sq += .07 * (u < .35)
        sq -= .13 * crouch(f, H2, 9 if f < 1090 or f > 1166 else 20) * (f >= 1024 or f < FLOP - 12); hshade(p, h); H.at(p.x, p.y, yaw, p.z + h + z); H.pose(f, ex, nb=nb, armL=tuple(aL), armR=tuple(aR), legs=legs, bob=bob, lean=lean, head_nod=nod, head_tilt=tilt, squash=sq)
        for c, k in K.k.items(): k.lit(bool(litk.get(c)))
        # phone: comes in with two hops and leaves the same way
        a = max(0, min(1, (f - PH + 10) / 10)); b = max(0, min(1, (f - 1068) / 10)); q = a - b; hp = abs(math.sin(math.tau * (a if b == 0 else b))) * .16 * (0 < q < 1); PF_.location = (.66 + 2.3 * (1 - q), 1.0, .32 + hp); PF_.rotation_euler = (0, .08 * math.sin(math.tau * (a + b)) + .05 * math.exp(-max(0, f - PH) / 4) * math.cos((f - PH) * .9) * (f >= PH and b == 0), -.12)
        for i, c in enumerate("HELLOQWERTY"): t = 1043 + 2.6 * i; PK[c].data.materials[0] = PH_ if t <= f < t + 3 or PK[c].data.materials[0] == PH_ else PW_
        # monitor
        e = ss((f - 951) / 6) * (1 + .22 * bump(f, 959, 5)) * (1 - ss((f - 1024) / 6)) * (1 + .10 * bump(f, FLOP + 1, 6)); show(JM, e * (1 + .02 * math.sin(f * .25))); JM.rotation_euler = (0, .035 * math.sin(f * .19) + .10 * math.exp(-max(0, f - 971) / 4) * math.cos((f - 971) * 1.1) * (f >= 971), 0)
        for i, o in enumerate(JX): t = 970 + 4 * i; k = ss((f - t) / 3); o.scale = (k, 1, k * (1 + .5 * bump(f, t + 3, 3)))
        done = [t for t, c in TYPE if t <= f]; n = len(done); al = f >= 1174
        for i, o in enumerate(LW): t = TYPE[i][0]; j = f - TYPE[-1][0] - i * .8; e = (1 + .5 * math.exp(-max(0, f - t) / 2.5) + .16 * math.sin(math.pi * max(0, min(1, j / 9)))) * (f >= t) * (1 - ss((f - 1168 - .5 * i) / 4)); show(o, .215 * e)
        for i, o in enumerate(LA): t = 1174 + 2.4 * i; g = f - 1187; e = (1 + .03 * math.sin(g * .2 + i)) * ss((f - t) / 4) * (1 + .3 * bump(f, t + 4, 4)); show(o, .46 * e); o.rotation_euler = (math.pi / 2, .06 * math.sin(g * .15 + i * 1.3), 0)
        show(CUR, 1 if 1030 < f < 1174 and (f // 8 % 2 == 0 or n and f < 1160) else 0); CUR.location.x = -.99 + .22 * n - .11 + .02
        TL = TYPE[-1][0]; hx = K.top(K.loc(SQ["R"])); RY_.set(f, TL + 1, V((0, SY - .05, MZ + .44)), .85, 10, 24, 174); RS.set(f, FLOP, K.top(K.loc(SQ["G"])) + V((0, .28, .34)), .78, 9, 12, 194)
        for i, o in enumerate(ST): v = (f - TL - 1 - i % 3) / 20; a = math.pi * (.17 + .66 * i / 7); o.location = V((1.15 * math.cos(a) * (.8 + .3 * v), SY - .12, MZ + .15 + .85 * math.sin(a) * (.8 + .3 * v))); show(o, .15 * math.sin(math.pi * max(0, min(1, v)))); o.rotation_euler = (0, v * 2 + i, 0)
    K.sp.root.location = (0, -.05, .10); fk = lambda: head(H); CA, CB = (.30, -4.55, 2.55), (.0, .35, 1.12)
    if not end: cams(f, [(0, 0, 64, CA, CB, 46, (-.20, -4.35, 2.50), (-.10, .35, 1.12), 45, -1.2, 5, fk, .15), (62, 12, 89, (-.10, -4.75, 2.70), (0, .35, 1.22), 47, (-.25, -4.30, 2.75), (-.08, .30, 1.10), 46, 1.0, 5, fk, .1)])
    else: cams(f, [(945, 0, 1004, (-.75, -4.20, 2.55), (.05, .3, 1.12), 45, (-.15, -3.75, 2.25), (.05, .3, 1.08), 44, -1.4, 5, fk, .1), (998, 14, 1036, (.10, -4.6, 2.65), (0, .35, 1.16), 46, (.25, -4.5, 2.45), (.04, .35, 1.12), 46, 1.0, 5, fk, .1), (1030, 14, 1078, (.05, -4.4, 2.25), (.06, .45, 1.20), 46, (.45, -4.2, 2.15), (.10, .45, 1.20), 46, 1.4, 6, fk, .1), (1070, 18, 1166, (-.25, -4.85, 2.75), (0, .4, 1.20), 48, (.15, -4.55, 2.60), (0, .4, 1.22), 48, -1.0, 6, fk, .1), (1160, 27, 1187, (.45, -4.65, 2.60), (.0, .35, 1.14), 46, CA, CB, 46, -1.2, 5, fk, 0.)])
KICKS += [(ORDER + 1, .6), (85, .4), (FLOP, .8), (PH, .3), (TYPE[-1][0], .5)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim)
