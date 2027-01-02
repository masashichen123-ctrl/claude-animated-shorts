# The rope hall in the blue morning. 931-1053 "And in the morning? No alarm clock. No breakfast. No good morning, sir." (opens the eyelids of scene_night, ends in the black keyhole; scene_writer begins in the black ink)
# 1132-1365 "At five o'clock, a man walks in. They call him the valet! ... And then he cuts the rope!" (begins on the dial that the writer drew, ends with the camera of frame 0)
import os; os.environ["BLIGHT"] = "ropemorn"
from rbkit import *; from rbkit import _em, _hull, _cyl
H = Hall(False); L = [lodger(i) for i in range(8)]; HE = L[1]; RP = Cable("rope", 240); RS = Cable("rshort", 60); TL = Cable("tail", 90); VA = valet(); Z1 = ZZ("za"); LD = Lids(); RO = Rooster("ro", H.E); MO = Mouse("mo", H.tb); PN = [penny(f"pe{i}", .055) for i in range(2)]; ZR = ZZ("zr", 2)
SC, SCS = scissors("shear", 1.15, "#e2463a"); SPK = star("spk", "#fff2a0"); SPK.visible_shadow = False; _hull(SPK, .10, taper=0)
SPI = _em("spi"); A(SPI, T.ell("spb", (.030, .028, .030), O_, mk("rb_spi", "#5a3f8a", shade=(.6, .54, .8)), c="noline", seg=18, rings=12), .005); [setattr(q, "parent", SPI) for q in [T.ell(f"spe{s}", (.010, .006, .012), (s * .011, -.026, .006), WHTF, c="noline", seg=12, rings=8) for s in (-1, 1)] + [T.ell(f"spp{s}", (.0045, .004, .006), (s * .011, -.032, .005), INKT, c="noline", seg=10, rings=6) for s in (-1, 1)]]
for s in (-1, 1): [setattr(tubeobj(f"spl{s}{i}", [V((s * .022, 0, .004)), V((s * .058, -.004, .030 - .020 * i)), V((s * .070, -.006, -.012 - .022 * i))], .0042, INKT, 0), "parent", SPI) for i in range(3)]
STR = Tube("spstr", 6, .0028, T.flat("rb_str", "#ffffff"), .0014)
finish_uv()
FIVE, OPEN, STEPIN, VAL, LOOK0, LOOK1, SMILE, SHOW, SNIP, ROPE = 1135, 1158, 1167, 1210, 1222, 1281, 1282, 1306, 1335, 1350
ASLEEP = {0: "smile", 2: "tm_yawn", 3: "bored", 4: "smile", 5: "tm_yawn", 6: "neutral", 7: "smile"}; FALLEN = {0: "shock", 2: "pt_scream", 3: "shock", 4: "pt_scream", 5: "tn_dizzy", 6: "shock", 7: "pt_scream"}
END = {0: (-.05, -.46, .37), 1: (.0, -.42, .37), 2: (.05, -.50, .36), 3: (-.03, -.43, .39), 4: (.04, -.49, .37), 5: (-.03, -.44, .38), 6: (.04, -.50, .37), 7: (.0, -.44, .38)}
EP = H.E.matrix_world.copy()
def ew(x, y, z): return Matrix.Translation((XE, 0, 0)) @ Matrix.Rotation(-math.pi / 2, 4, "Z") @ V((x, y, z))
WX, WZ, WW, WH = H.W; RX, RZ = WX - .32, .85; DX, DW, DH = H.D; KH = ew(H.kw[0], -.02, H.kw[1]); CL = ew(DX, -.09, DH + .50); TB = ew(.33, -.36, .72); WI = ew(WX, .16, WZ - WH / 2 + .25)
def closed(a, ex): a.ch.set_face(ex, 1, 0)
KA = [(931, (-1.40, -1.62, 1.0), (HX, -.12, .90), 36), (940, (-1.34, -1.95, 1.06), (HX + .12, -.10, .86), 44), (949, (-.10, -1.95, 1.34), (1.6, .0, 1.02), 50), (960, (1.62, -.92, 1.66), (XE, .34, 1.62), 48), (975, (2.02, -.10, 1.60), (XE, .50, 1.52), 46), (984, (2.05, -.55, 1.36), (XE, .02, 1.10), 47), (994, (2.12, -.98, 1.08), (TB.x, TB.y, .80), 38), (1008, (2.16, -.90, 1.02), (TB.x, TB.y, .80), 34), (1019, (1.55, -1.32, 1.12), (XE, -.92, 1.05), 50), (1034, (1.75, -1.25, 1.06), (XE, DX * -1 + .06, .98), 46), (1046, (2.75, KH.y + .04, .86), (XE, KH.y, .80), 26), (1053, (3.26, KH.y, KH.z), (XE + .2, KH.y, KH.z), 6.0)]
KB_ = [(1132, (2.80, CL.y, CL.z), (XE, CL.y, CL.z), 34.), (1138, (2.70, CL.y, CL.z - .02), (XE, CL.y, CL.z), 36.), (1150, (1.55, -1.35, 1.55), (XE, -1.18, 1.50), 52), (1166, (1.10, -1.60, 1.12), (XE, -1.20, .98), 50), (1186, (.95, -1.95, 1.10), (2.76, -1.28, .92), 48), (1211, (1.22, -2.20, 1.10), (2.56, -1.36, .97), 46), (1222, (1.02, -2.40, 1.10), (2.32, -1.28, .94), 47), (1236, (-.05, -2.80, 1.12), (1.62, -1.0, .84), 50), (1250, (-1.25, -2.85, 1.12), (.45, -1.0, .84), 50), (1266, (-2.40, -2.90, 1.12), (-.75, -1.0, .84), 49), (1284, (-2.85, -3.0, 1.12), (-1.95, -1.25, .98), 42), (1293, (-2.70, -3.05, 1.11), (-2.02, -1.15, .95), 44), (1303, (-2.35, -3.04, 1.10), (-2.46, -.80, .88), 47), (1312, (-2.05, -2.98, 1.08), (-2.62, -.30, .82), 50), (1334, (-2.08, -2.86, 1.04), (-2.60, -.26, .80), 49), (1342, (-2.38, -2.60, 1.10), (-1.95, -.35, .62), 53), (1351, (-2.62, -2.42, 1.14), (-1.52, -.42, .54), 56), (1358, (-2.68, -2.34, 1.18), (-1.52, -.40, .56), 55), (1366, (-2.86, -2.10, 1.27), (-1.34, -.28, .64), 55)]
KICKS += [(FIVE, .5), (VAL, .4), (SNIP + 1, .9), (ROPE, 1.0)]
def sleeper(i, f):
    p = i * 1.9; br = math.sin(f * .105 + p); return dict(hang=(-.16 + .10 * math.sin(f * .021 + p), .13 * math.sin(p * 1.7) + .05 * math.sin(f * .037 + p), .17 + .045 * br), bob=.006 * br)
def tail(f):
    r = V((PA, RY_ + .045, RZ_)); return smooth_line([r + V((.012, 0, 0)), r + V((-.045, -.010, .004)), r + V((-.085, -.020, -.06)), r + V((-.090, -.02 + .004 * math.sin(f * .1), -.22)), r + V((-.085, -.02 + .006 * math.sin(f * .1), -.38))], 80)
def rope(f, rp):
    """one rope made of two pieces that meet where the shears close"""
    t = f - SNIP; X = [rp(x) for x in np.linspace(PA, CUTX, 26)]; Y = [rp(x) for x in np.linspace(CUTX, PB, 150)]; s0 = sum((b - a).length for a, b in zip(X, X[1:]))
    if t > 0:
        k = e2(t, 0, 7); w = math.exp(-t / 9) * math.sin(t * .8); r = X[0]; X = [r + V((.26 * u * (1 - k * .80), -.02 * u, 0)) + V((0, 0, -.25 * k * u - .02 * u * w)) + V((0, .05 * w * u, 0)) for u in np.linspace(0, 1, 26)]; o = []
        for x in np.linspace(CUTX, PB, 150):
            d = max(0, (x - CUTX)) * 1.9; u = clamp((t - d) / 9.); xx = x + .16 * e2(t, 0, 6) * max(0, 1 - (x - CUTX) / .8); q = min(1., max(0., PB - x) / .5); q = q * q * (3 - 2 * q); p = rp(x)
            a = key(u, (0, V((0, 0, 0))), (.30, V((0, .0, -.085))), (.66, V((0, -.235, -.20))), (1, V((0, -.325, -.500))), e=lambda v: v); o.append(V((xx, p.y + a.y * q + .03 * w * math.sin(x * 9) * q, max(.036, p.z + a.z * q))))
        Y = o
    RS.set(X, 0.); RP.set(Y, s0)
def flyu(i, f): return clamp((f - SNIP - 1 - 1.35 * i) / 10.)
def va_path(f):
    """place, direction and length of the valet's way"""
    P0, P1, P2, P3 = V((3.95, -1.22, 0)), V((2.45, -1.36, 0)), V((-1.98, -1.42, 0)), V((-2.98, -.46, 0))
    if f < 1200: u = e2(f, STEPIN - 3, 1196); return P0.lerp(P1, u), 1.5 * u
    if f < 1290: u = clamp((f - LOOK0) / (LOOK1 - LOOK0)); u = u * .75 + .25 * ss(u); return P1.lerp(P2, u), 1.5 + 4.45 * u
    u = e2(f, 1294, 1313); p = P2.lerp(P3, u) + V((-.32 * math.sin(math.pi * u), -.10 * math.sin(math.pi * u), 0)); return p, 5.95 + 1.55 * u
def scene_a(f):
    sw = .018 * math.sin(f * .115); rp = ropeline(f, 1., sw)
    for i, a in enumerate(L):
        kw = sleeper(i, f); ex = ASLEEP.get(i, "rm_dead")
        if i == 1: kw["hang"] = (.06 * math.sin(f * .05), .06, .24 - .20 * e2(f, 936, 944)); ex = pick(f, "rm_dead", (939, "cr_peek"))
        fall(a, f, XS[i], 0, ex, rp, nb=True, **kw)
        if i != 1 or f < 939: closed(a, ex)
    rope(f, rp); TL.set(tail(f)); VA.hide(); SC.location = (0, 0, -30); show(SPK, 0); [setattr(p, "location", (0, 0, -30)) for p in PN]; H.door.rotation_euler = O_; H.clk.hand(4.35)
    RO.root.location = (RX, .20, WZ - WH / 2 + .055); RO.pose(f, .28 * bump(f, 971, 9), 1.02); RO.root.rotation_euler = (0, .10 * math.sin((f - 971) * .5) * math.exp(-max(0, f - 971) / 8) * (f > 971), RZ)
    ZR.at(f, ew(WX - .34, .08, WZ + .02), 44, e2(f, 948, 956)); Z1.at(f, L[5].ch.head.matrix_world.translation + V((.1, -.1, .2)), 60)
    lk = pick(f, (0, -1), (992, (0, .2)), (1006, (0, .5))); MO.root.location = (.02, .0, .702); MO.root.scale = (1.25,) * 3; MO.root.rotation_euler = (0, 0, D2(18)); MO.pose(f, 0., lerp(.42, -.10, e2(f, 988, 994)), .16 * math.sin((f - 994) * .5) * e2(f, 996, 999) * (1 - e2(f, 1008, 1012)), lk, e2(f, 995, 1000) * (1 - e2(f, 1010, 1016)), .006 * abs(math.sin(f * .25)))
    dz = lerp(.02, .62, e2(f, 1016, 1030)) + .012 * math.sin(f * .3); sp = V((DX + .10, -.17, DH - .10 - dz)); SPI.parent = H.E; SPI.location = sp; SPI.scale = (1.5,) * 3; SPI.rotation_euler = (0, .12 * math.sin(f * .17), .25 * math.sin(f * .11)); STR.a.o.parent = H.E; STR.b.o.parent = H.E; STR.set([V((DX + .10, -.17, lerp(DH + .02, sp.z + .03, u))) for u in np.linspace(0, 1, 6)])
    camk(f, KA, 9, HE.ch.head.matrix_world.translation if f < 947 else WI if f < 984 else TB if f < 1014 else V((XE, -1.2, .9)))
def scene_b(f):
    sw = .016 * math.sin(f * .115) * (f < SNIP) + .016 * math.sin(SNIP * .115) * (f >= SNIP); rp = ropeline(f, 1., sw)
    for i, a in enumerate(L):
        kw = sleeper(i, min(f, SNIP)); u = flyu(i, f); ex = ASLEEP.get(i, "rm_dead"); e_ = dict(end=END[i], rz=.16 * math.sin(i * 2.6), head=-.75 * e2(f, SNIP + 10 + 1.35 * i * .8, SNIP + 16 + 1.35 * i * .8))
        if i == 1:
            kw["hang"] = (.0, .06, .20); pp = e2(f, 1352, 1360)
            if u > 0: e_ = dict(end=tuple(lerp(p, q, pp) for p, q in zip(END[1], (.0, -.40, .47))), head=lerp(0, -.75, pp), rz=lerp(0, -.45, pp)); ex = pick(f, "pt_scream", (1353, "bs_huh"), (1357, "rm_dead" if False else "bs_beg"))
            hn = V((HX - .10, -.98, .10)).lerp(V((HX - .10, -1.03, .47)), pp) if f > 1346 else None
            fall(a, f, XS[1], u, ex, rp, nb=True, arms={"R": hn} if hn is not None else None, **{**kw, **e_})
        else:
            if u > 0: ex = FALLEN[i]
            fall(a, f, XS[i], u, ex, rp, nb=True, **{**kw, **(e_ if u > 0 else {})})
        if u <= 0: closed(a, ex)
    for j, b in enumerate(H.bu):
        q = 0
        for i in range(8): q = max(q, e2(f, SNIP + 8.0 + 1.35 * i, SNIP + 12. + 1.35 * i) * max(0, 1 - abs(b.location.x - XS[i] - END[i][0]) / .30))
        wob = .10 * q * math.exp(-max(0, f - 1350) / 5) * math.sin((f - 1350) * 1.1) * (f > 1350); b.scale = (1 + .12 * q, 1 + .12 * q, 1 - .42 * q + wob)
    rope(f, rp); TL.set(tail(f)); [show(z, 0) for z in ZR.o]; Z1.at(f, L[5].ch.head.matrix_world.translation + V((.1, -.1, .2)), 60, 1 - e2(f, SNIP - 12, SNIP - 2)); RO.root.location = (RX, .20, WZ - WH / 2 + .055); RO.pose(f); MO.root.location = (.02, 0, .702); MO.root.scale = (1.25,) * 3; MO.pose(f, 0, 0, 0, (0, 0)); SPI.location = (0, 0, -30); STR.set([(0, 0, 0)] * 6, False)
    bp_ = bump(f, FIVE + 1, 5) + bump(f, 1147, 5); H.clk.hand(5.0); H.clk.e.scale = (1 + .06 * bp_,) * 3; H.clk.e.rotation_euler = (0, .05 * math.sin(f * 1.6) * bp_, 0)
    H.door.rotation_euler = (0, 0, 1.75 * e2(f, OPEN, OPEN + 12))
    # the valet
    p, d = va_path(f); d2 = va_path(f + 1)[1] - d; mv = clamp(d2 / .02); yaw = key(f, (STEPIN, -90), (1197, -78), (1206, -34), (LOOK0 - 3, -34), (LOOK0 + 4, -90), (LOOK1 - 5, -90), (LOOK1 + 3, -22), (1294, -22), (1300, -100), (1306, -178), (1314, -284)); fast = LOOK0 <= f < 1290
    st = .40 if fast else .31; ph = d / (2 * st); lg = [tuple(V((q * .085, 0, 0)).lerp(V((w[0], w[1], w[2] + (.012 if fast else 0))), mv)) for q, w in zip((1, -1), walk_feet(ph, st, .13 if fast else .085))]
    bow = e2(f, VAL - 3, VAL + 4) * (1 - e2(f, VAL + 8, VAL + 13)); hy = 0.
    if fast and f < LOOK1: hy = -.30 - .26 * math.sin((f - LOOK0) * .22)
    hy = lerp(hy, -.42, e2(f, 1306, 1315))
    ex = pick(f, "smug", (1186, "ip_sly"), (VAL - 2, "happy"), (LOOK0 - 2, "rk_peek"), (1236, "ip_sly"), (1250, "rk_peek"), (1266, "ip_sly"), (SMILE - 1, "happy"), (1292, "ip_sly"), (SHOW + 8, "rk_peek"), (1326, "cc_narrow"), (SNIP, "cc_shine"))
    lean = .34 * bow + (.16 if fast else 0) * mv + .05 * mv; back = 1 - e2(f, SHOW - 3, SHOW + 9); W_ = V((p.x, p.y, 0)); Rz = Matrix.Rotation(D2(yaw), 3, "Z"); bob = .018 * abs(math.sin(ph * TAU)) * mv - (.045 if fast else 0) * mv
    pv0 = W_ + Rz @ V((.0, .240, .81 + bob)); up_ = Rz @ V((0, .10, 1)); ap = lerp(.0, .42, e2(f, 1319, 1328)) * (1 - e2(f, SNIP - 2.2, SNIP)); tgt = V((CUTX - .21, RY_ - .085, RZ_ + .010)); side_ = W_ + Rz @ V((-.36, -.05, .70)); high = V((-2.62, -.50, .82))
    pv = key(f, (SHOW - 3, pv0), (SHOW + 3, side_), (SHOW + 10, high), (1318, high), (1329, tgt)); dr_ = key(f, (SHOW - 3, up_), (SHOW + 3, Rz @ V((-.3, -.1, 1))), (SHOW + 10, V((.45, 0, .9))), (1318, V((.45, 0, .9))), (1329, V((1, 0, -.06)))).normalized()
    n_ = V((0, -1, 0)) - dr_ * V((0, -1, 0)).dot(dr_); n_ = n_.normalized() if f >= SHOW else (Rz @ V((0, 1, 0)) - dr_ * (Rz @ V((0, 1, 0))).dot(dr_)).normalized()
    if SHOW - 3 < f < SHOW + 4: t = e2(f, SHOW - 3, SHOW + 3); a_ = (Rz @ V((0, 1, 0))); b_ = V((0, -1, 0)); n_ = (a_ * (1 - t) + b_ * t + Rz @ V((-1, 0, 0)) * math.sin(math.pi * t)); n_ = (n_ - dr_ * n_.dot(dr_)).normalized()
    x_ = (-n_).cross(dr_) * -1; x_ = dr_.cross(n_) * -1; M_ = Matrix((x_, -n_, dr_)).transposed(); M_ = M_ if M_.determinant() > 0 else Matrix((-x_, -n_, dr_)).transposed(); SC.rotation_mode = "QUATERNION"; SC.rotation_quaternion = M_.to_quaternion(); SC.location = pv; SCS(ap); q1, q2 = (pv + M_ @ (ring_of(None, s, ap, 1.15)) for s in (1, -1)); q1, q2 = pv + M_ @ ring_of(None, 1, ap, 1.15), pv + M_ @ ring_of(None, -1, ap, 1.15)
    hl, hr = (q1, q2) if (Rz.transposed() @ (q1 - W_)).x > (Rz.transposed() @ (q2 - W_)).x else (q2, q1)
    VA.at(p.x, p.y, yaw).pose(f, ex, armL=hl, armR=hr, legs=lg, lean=lean, bob=bob, head_yaw=hy, head_nod=.10 * bow, nb=ex in ("happy", "cc_shine"), poles={"L": (.5, lerp(-.1, .25, back), -.2), "R": (-.5, lerp(-.1, .25, back), -.2)})
    t = f - SHOW - 9; k = bump(f, SHOW + 11, 5); SPK.location = pv + dr_ * .34 + V((0, -.06, 0)); SPK.rotation_euler = (0, f * .12, 0); show(SPK, .10 * k)
    for j, o in enumerate(PN):
        if f > 1339:                              # they slip out of his coat and slide down the arm into the hand
            h = HE.ch.hand_world("R") + V((-.030 + .062 * j, -.024 - .012 * j, .052 - .010 * j)); o.location = (HE.ch.torso.matrix_world @ V((-.02 + .04 * j, 0, -.02))).lerp(h, e2(f, 1341 + j, 1347 + j)); o.rotation_euler = (0, .2 * (j - .5), D2(-40))
        else: o.location = (0, 0, -30)
    camk(f, KB_, 9, V((XE, CL.y, CL.z)) if f < 1155 else VA.ch.head.matrix_world.translation if f < 1300 else V((-2.3, -.3, .7)) if f < 1342 else HE.ch.head.matrix_world.translation)
def anim(f):
    if f < 1100: scene_a(f); LD.set(1 - e2(f, 931, 940))
    else: LD.set(0); scene_b(f)
    H.at(f)
def ring_of(e, s, a, k=1.): c, n = math.cos(s * a), math.sin(s * a); x, z = -s * .052, -.145; return V(((x * c + z * n) * k, -.02, (-x * n + z * c) * k))
run2(anim)
