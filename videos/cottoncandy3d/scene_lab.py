# New Orleans, some twenty years later. 858-1089 "And years later, somebody else built his own machine, and gave it the name we use today: Cotton candy. His job? Also a DENTIST!"
# Starts out of the pink of the fair, on a clock whose hands race; ends in a big white tooth (scene_biz goes on from it).
import os, sys; os.environ["BLIGHT"] = "evening"
from ckit import *; from ckit import _em, _hull, _cyl, _solid
LATER, LID, SHOW, SMASH, TURN, DEN, DROP, DIVE = 870, 943, 957, 1016, 1041, 1062, 1072, 1074
YB = 2.1; X0, Y0 = -.30, -.10; MX, MY = .42, .62
VIO = mk("lb_vi", "#5a3fa0", shade=(.54, .50, .84)); VI2 = mk("lb_v2", "#7a58c8", shade=(.56, .52, .84)); GLD = mk("lb_gd", "#ffbf38", shade=(.76, .50, .54), gloss=.7); CRM = mk("lb_cr", "#fff0d4", shade=(.74, .64, .84)); TEA = mk("lb_te", "#1fa59c", shade=(.52, .52, .82)); ROS = mk("lb_ro", "#ff5f7f", shade=(.66, .46, .74)); CHR = mk("lb_ch", "#dfe8f8", shade=(.54, .56, .88), gloss=.95); NAV = mk("lb_nv", "#2f4fa8", shade=(.52, .50, .82), gloss=.4)
def wallp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#2f5fa8"); n = 4; q = w / n
    for j in range(n + 1):
        for i in range(n + 1):
            cx, cy = (i + (j % 2) * .5) * q, (j + 1) * q
            for k, c in ((.50, "#3a74c0"), (.40, "#2f5fa8"), (.32, "#4a8ad0"), (.22, "#2f5fa8"), (.13, "#ffc65a")): d.pieslice((cx - q * k, cy - q * k, cx + q * k, cy + q * k), 180, 360, fill=c)
def floorp(d, S): n = 6; q = S[0] / n; d.rectangle((0, 0, *S), fill="#e8c89a"); [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill="#8a5aa8") for i in range(n) for j in range(n) if (i + j) % 2]
room("lb", -4.6, 4.6, YB, 4.6, tex("cc_labwall", (1024, 1024), wallp), tex("cc_labfloor", (1024, 1024), floorp), VIO, GLD, .92, uvw=1.5, uvf=2.2, yf=-7.)
for i in range(-4, 5): ib(f"lbp{i}", .74, .035, .56, (i * .92 + .1, YB - .07, .47), VI2, .02, .006)
ib("lbc", 9.2, .22, .18, (0, YB - .09, 4.05), GLD, .02, .010)
def view(d, S):
    w, h = S; gradient(d, S, "#2a1f78", "#8a3f9c", "#ff8a6a"); R = random.Random(3); [d.ellipse((x, y, x + r, y + r), fill="#fff3c0") for x, y, r in [(R.uniform(0, w), R.uniform(0, h * .4), R.uniform(4, 9)) for _ in range(28)]]; d.ellipse((w * .56, h * .12, w * .86, h * .12 + w * .30), fill="#fff0b0"); d.ellipse((w * .50, h * .10, w * .77, h * .10 + w * .27), fill="#4a2a88")
    x = -10
    for c, z0 in (("#5a2f86", .55), ("#3a2168", .70)):
        x = -20
        while x < w: b = R.uniform(90, 150); t = h * (z0 + R.uniform(-.05, .05)); d.rectangle((x, t, x + b, h), fill=c); d.rectangle((x - 6, t - 12, x + b + 6, t), fill="#7a4aa0"); [d.rectangle((x + b * q, t + 30 + 64 * k, x + b * q + 20, t + 64 + 64 * k), fill="#ffd76a") for q in (.2, .6) for k in range(3)]; x += b
window("lw", .95, 2.30, 1.0, 1.55, YB, tex("cc_labview", (620, 960), view), CRM, 1.05, 1, 2)
[cloth(f"lcu{s}", .95 + s * .56 - .16, .95 + s * .56 + .16, YB - .24, 1.30, 3.30, 3, .035, ROS) for s in (-1, 1)]; ir("lcr", (.20, YB - .24, 3.34), (1.70, YB - .24, 3.34), .026, GLD, .008); [T.ell(f"lcb{s}", (.055,) * 3, (.95 + s * .78, YB - .24, 3.34), GLD, c="noline", seg=18, rings=12) for s in (-1, 1)]
# the clock: hands race through the years
CKX, CKZ = -.62, 2.42; q = _cyl("ck1", .40, .13, (CKX, YB - .07, CKZ), GLD, X90); _hull(q, .012, taper=0)
def face(d, S): w, h = S; d.ellipse((0, 0, w, h), fill="#fff8e4"); [d.line((w / 2 + w * .36 * math.sin(a), h / 2 - h * .36 * math.cos(a), w / 2 + w * .44 * math.sin(a), h / 2 - h * .44 * math.cos(a)), fill="#3a2a5a", width=22 if k % 3 == 0 else 11) for k in range(12) for a in [math.tau * k / 12]]
def disc(name, r, path, y, x, z):
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=48, radius=r); bm.transform(Matrix.Rotation(math.pi / 2, 4, "X")); o = T.mesh_obj(name, bm, emit_tex(name + "m", path, 1.), "noline", smooth=False); uv = o.data.uv_layers.new().data
    for p in o.data.polygons:
        for li in p.loop_indices: v = o.data.vertices[o.data.loops[li].vertex_index].co; uv[li].uv = (.5 + v.x / r / 2, .5 + v.z / r / 2)
    o.location = (x, y, z); return o
disc("ckf", .345, tex("cc_clock", (720, 720), face), YB - .150, CKX, CKZ); H1, H2 = _em("h1"), _em("h2")
for e, L, w_, m in ((H1, .20, .038, NAV), (H2, .285, .026, ROS)): e.location = (CKX, YB - (.185 if e is H1 else .215), CKZ); ib(e.name + "b", w_, .016, L, (0, 0, L / 2 - .02), m, .006, .005, e)
q = _cyl("ckn", .030, .07, (CKX, YB - .22, CKZ), GLD, X90); _hull(q, .005, taper=0); PEN = _em("pen"); PEN.location = (CKX, YB - .10, CKZ - .38); ir("pn1", (0, 0, 0), (0, 0, -.42), .014, GLD, .005, PEN); q = _cyl("pn2", .085, .04, (0, 0, -.46), GLD, X90); A(PEN, q, .008)
# workbench left with jars, tools and drawings; shelf above
ib("bn1", 1.35, .62, .08, (-1.55, 1.25, .82), CRM, .02, .010); [ib(f"bn2{s}", .10, .50, .78, (-1.55 + s * .55, 1.25, .39), TEA, .015, .008) for s in (-1, 1)]; ib("bn3", 1.10, .46, .30, (-1.55, 1.25, .55), TEA, .015, .008); [T.ell(f"bnk{s}", (.03,) * 3, (-1.55 + s * .28, 1.00, .55), GLD, c="noline", seg=16, rings=10) for s in (-1, 1)]
bottle("lbo1", -1.90, 1.25, .86, "#5fd0f0", .075, .26); bottle("lbo2", -1.70, 1.30, .86, "#ff8a4a", .06, .20); bottle("lbo3", -1.22, 1.32, .86, "#a5e05a", .07, .23); o = lathe("lcu", [(0, 0), (.080, 0), (.095, .17), (.082, .17), (0, .15)], ROS, "noline", 26, smooth=True); o.location = (-1.44, 1.16, .86); _hull(o, .007, taper=0)
for i, c in enumerate(("#ffc93a", "#5fd07a", "#4ab8f0")): b = brush(f"lbb{i}", .24, c, .005); b.location = (-1.49 + .05 * i, 1.16, .98); b.rotation_euler = (0, (i - 1) * .22, .3 * (i - 1))
def bluep(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#2f6fd8"); [d.line((0, y, w, y), fill="#4a86e4", width=3) for y in range(0, h, 40)]; [d.line((x, 0, x, h), fill="#4a86e4", width=3) for x in range(0, w, 40)]; d.arc((w * .15, h * .2, w * .85, h * .75), 0, 180, fill="#ffffff", width=9); d.line((w * .15, h * .47, w * .85, h * .47), fill="#ffffff", width=9); d.rectangle((w * .44, h * .74, w * .56, h * .9), outline="#ffffff", width=9); d.ellipse((w * .42, h * .3, w * .58, h * .46), outline="#ffffff", width=9)
for i, (x, z, r) in enumerate(((-1.62, 1.72, .05), (-1.18, 1.52, -.07))): q = pic(f"lbl{i}", tex("cc_blue", (420, 520), bluep), .36, .44, (x, YB - .05 - .025 * i, z), em=1., d=.012); q.rotation_euler = (0, r, 0); _hull(q, .008, taper=0)
for i, (x, y, z, c, r) in enumerate(((-1.15, .55, 2.95, "#ffc93a", .24), (1.25, .55, 2.85, "#ff6f8a", .22))): lampshade(f"ll{i}", x, y, z, r, c, .85)
q = lathe("lrug", [(0, .0), (1.15, .0), (1.15, .018), (0, .018)], GLD, "noline", 64); q.location = (.08, .20, 0); _hull(q, .008, taper=0); q = lathe("lrug2", [(0, .019), (1.02, .019), (1.02, .028), (0, .028)], TEA, "noline", 64); q.location = (.08, .20, 0); q = lathe("lrug3", [(0, .029), (.72, .029), (.72, .038), (0, .038)], mk("lb_r3", "#2f7fb8", shade=(.52, .52, .82)), "noline", 64); q.location = (.08, .20, 0)
def pot(x, y, k):
    o = lathe(f"pt{x}", [(0, 0), (.16, 0), (.22, .30), (.25, .32), (.25, .38), (.20, .38), (0, .34)], ROS, "noline", 32, smooth=False); o.location = (x, y, 0); o.scale = (k,) * 3; _hull(o, .010, taper=0); bm = bmesh.new(); G = mk("lb_lf", "#2fb06a", shade=(.50, .56, .74))
    for i in range(9):
        a = i * 2.4; L = .62 + .10 * (i % 3); lean = .30 + .10 * (i % 4); pr = None
        for j in range(8): u = j / 7; c = V((lean * u ** 1.6 * math.cos(a) * L * 1.5, lean * u ** 1.6 * math.sin(a) * L * 1.5, .34 + L * u * (1.25 - .45 * u))); s = V((-math.sin(a), math.cos(a), 0)) * (.065 * math.sin(math.pi * min(1, .12 + u * .88)) + .003); cur = [bm.verts.new(c - s), bm.verts.new(c + s)]; pr and bm.faces.new((pr[0], pr[1], cur[1], cur[0])); pr = cur
    q = T.mesh_obj(f"pl{x}", bm, G, "noline", smooth=False); _solid(q, .016); q.location = (x, y, 0); q.scale = (k,) * 3; _hull(q, .009, taper=0)
pot(1.42, 1.45, 1.15); pot(-2.45, .5, 1.2)
# ---------------- the sleek new machine: chrome, stepped, with a ring of bulbs
MC = _em("sleek"); MC.location = (MX, MY, .036); A(MC, lathe("sl1", [(0, 0), (.40, 0), (.40, .07), (.33, .09), (.33, .15), (.26, .17), (.26, .60), (.33, .63), (.33, .69), (.40, .72), (.40, .80), (0, .80)], NAV, "noline", 48, smooth=False), .010)
for z in (.24, .34, .44, .54): A(MC, lathe(f"sl2{z}", [(.25, z - .020), (.285, z - .020), (.285, z + .020), (.25, z + .020)], CHR, "noline", 48), .005)
A(MC, lathe("sl3", [(0, .79), (.34, .79), (.50, .92), (.55, 1.03), (.565, 1.06), (.53, 1.06), (.51, 1.03), (.44, .93), (.30, .86), (0, .86)], CHR, "noline", 60, smooth=True), .010); A(MC, torus("sl4", .545, .024, (0, 0, 1.055), (0, 0, 0), GLD, c="noline", seg=60, rs=10), .006)
BUL = [T.ell(f"slb{i}", (.030,) * 3, (.415 * math.cos(math.tau * i / 14), .415 * math.sin(math.tau * i / 14), .76), flatm(f"lb_bu{i % 2}", ("#fff2b0", "#ffb0d0")[i % 2], 1.3), c="noline", seg=14, rings=10) for i in range(14)]; [(setattr(o, "parent", MC), _hull(o, .006, taper=0)) for o in BUL]
HEAD = _em("slh"); HEAD.parent = MC; HEAD.location = (0, 0, .87); A(HEAD, lathe("sh1", [(0, 0), (.115, 0), (.125, .02), (.125, .13), (.10, .16), (.03, .17), (.03, .21), (0, .21)], GLD, "noline", 36, smooth=False), .007); [par(ib(f"shf{i}", .03, .11, .05, (.12 * math.cos(a), .12 * math.sin(a), .07), CHR, .006, .003), HEAD).__setattr__("rotation_euler", (0, 0, a + math.pi / 2)) for i in range(4) for a in [math.tau * i / 4]]
finish_uv()
LA = lascaux(); ST, SP = Stars("st", 12), Stars("sp", 8, "#ffd84a"); PU = Puffs("pu", 18, .07); GS = Stars("gs", 5, "#ffffff"); BLN = Candy("lens", r=.62, L=.6, n=24, seed=8, ol=.010)
WR = _em("wr"); par(ib("wr1", .045, .030, .30, (0, 0, .08), CHR, .010, 0), WR, .006); A(WR, torus("wr2", .050, .020, (0, 0, .27), X90, CHR, c="noline", seg=24, rs=8), .005)
CB = _em("cotton"); A(CB, puffball("cbw", [(0, 0, .16, .085), (-.075, 0, .13, .065), (.075, 0, .13, .065), (.0, -.03, .215, .062), (.0, .05, .14, .07)], mk("lb_cw", "#ffffff", shade=(.80, .78, .96)), .008, 1.), 0); A(CB, rod("cbs", V((0, 0, -.12)), V((0, 0, .10)), .012, WOODP, c="noline"), .006); [A(CB, T.ell(f"cbl{s}", (.062, .012, .030), (s * .055, -.004, .055), mk("lb_lf", "#2fb06a"), c="noline", seg=18, rings=10), .006) for s in (-1, 1)]
LO = _em("lo"); A(LO, rod("lo1", V((0, 0, -.12)), V((0, 0, .10)), .013, CRM, c="noline"), .006); A(LO, _cyl("lo2", .105, .045, (0, 0, .19), ROS, X90), .009); q = Tube("lo3", 50, .012, CRM, .0001, 6); q.set([V(((.010 + .080 * i / 49) * math.cos(i * .34), -.026, .19 + (.010 + .080 * i / 49) * math.sin(i * .34))) for i in range(50)]); q.b.o.hide_render = True; q.a.o.parent = LO; q2 = q.a.o.copy(); T.link(q2, "noline"); q2.parent = LO; q2.location = (0, .052, 0)
CC = Candy("cc", r=.25, L=.36, n=20, seed=12); BT = _em("bigtooth"); q = tooth("bt", .34, .012); q.parent = BT; ir("btc", (0, 0, .30), (0, 0, 3.), .014, GLD, .005, BT)
CL = floss("clab", .34, 1.2, 1., .8, 16, 15, "pink", .012, .46, 1.0, 22)
TP = V((.16, -.22, 1.98))
def anim(f):
    ST.reset(); SP.reset(); PU.reset(); GS.reset(); off(WR, CB, LO, CC.root, BLN.root, BT, CL); w = math.sin(f * .19)
    run = ss((f - 862) / 14); t = max(0, f - 862); a = 4. + 1.05 * (t * (t < 60) + 60 * (t >= 60)) * 1. if t < 40 else 4. + 42 + 5. * (1 - math.exp(-(t - 40) / 5.)) * 1.05; H2.rotation_euler = (0, a, 0); H1.rotation_euler = (0, a / 12 + 1, 0); PEN.rotation_euler = (0, .22 * math.sin(f * (.24)), 0)
    lid = drop(f, LID, .55, 6) if f > LID - 9 else .0; on = f >= LID; HEAD.rotation_euler = (0, 0, max(0, f - LID) * .5); MC.scale = (1, 1, 1 - .05 * math.exp(-max(0, f - LID) / 3) * math.cos((f - LID) * 1.1)) if on else (1, 1, 1)
    for i, o in enumerate(BUL): k = ss((f - LID - i * .5) / 3); o.scale = (lerp(.8, 1.18, k),) * 3
    if on: at(CL, V((MX, MY, 1.20 + .02 * w)), pop((f - LID - 12) / 14), (0, 0, f * .04))
    # the man, first only his back
    u = ss((f - TURN) / 18); yaw = lerp(180, 360 - 4, u); wk = f < LID - 1; hit = abs(math.sin((f - 890) * .34)); sh = ss((f - SHOW + 6) / 7); jn = ss((f - SMASH + 4) / 4); hd = f >= SMASH
    LA.at(X0 + .10 * (1 - ss((f - 948) / 10)), Y0 + .12 * (1 - ss((f - 948) / 10)), yaw); x, y = LA.x, LA.y
    # in his world: screen right hand = R while his back is to us
    rR = V((MX - .24, MY - .32, .74 + .14 * hit)); rL = V((MX - .44, MY - .34, 1.02))
    top = ss((f - LID + 8) / 5) * (1 - ss((f - LID - 12) / 8)); rR = rR.lerp(V((MX - .12, MY - .30, 1.10 + .7 * lid)), top)
    cR = V((x + .40, y + .06, 1.17 + .025 * math.sin(f * .3))); cL = V((x - .40, y + .06, 1.17 + .025 * math.sin(f * .3 + 1.5))); up1 = .16 * bump(f, 966, 9) + .12 * bump(f, 1000, 9); up2 = .16 * bump(f, 983, 9) + .08 * bump(f, 1007, 7); cL.z += up1; cR.z += up2; mid = V((x, y + .20, 1.48))
    rR = rR.lerp(cR, sh).lerp(mid + V((.03, 0, 0)), jn); rL = rL.lerp(cL, sh).lerp(mid + V((-.03, 0, 0)), jn)
    if hd: g = ss((f - SMASH - 5) / 8); rR = (mid + V((.03, 0, 0))).lerp(V((x + .30, y - .02, 1.02)), g); rL = (mid + V((-.03, 0, 0))).lerp(V((x - .26, y, .80)), g)
    if f >= TURN:                                  # carried round with the turn: hands in his own frame
        q = ss((f - TURN) / 5); r = D2(yaw); loc = lambda lx, ly, z: V((x + lx * math.cos(r) - ly * math.sin(r), y + lx * math.sin(r) + ly * math.cos(r), z)); shr = ss((f - 1060) / 7); rR = loc(lerp(-.30, -.34, u), lerp(.02, -.10, u), lerp(1.02, .98, u)); rL = loc(lerp(.26, .24, u), lerp(0, -.12, u), lerp(.80, .72, u)).lerp(loc(.36, -.12, 1.16), shr)
    ex = "smile" if f < TURN + 12 else "cc_narrow" if f < DEN - 2 else "cc_shine" if f < DROP else "cc_teeth"
    LA.pose(f, ex, nb=True, armR=rR, armL=rL, head_tilt=.07 * w + .05 * hit * wk, head_nod=.10 * wk + .08 * bump(f, DEN + 3, 5), head_yaw=.35 * ss((f - 1034) / 5) * (1 - ss((f - TURN - 3) / 9)), bob=.03 * bump(f, SMASH + 2, 7) + .025 * abs(math.sin((f - DEN) * .45)) * (f > DEN), lean=.08 * wk, squash=1 - .05 * bump(f, DEN - 1, 4))
    if f < LID - 8: track(WR, V((.25, .55, .8 - .9 * hit))); WR.location = LA.ch.hand_world("R"); show(WR, 1)
    if 890 < f < LID - 8:
        for j in range(5): ST_ = 895 + 9.24 * j; SP.ring(f, ST_, V((MX - .20, MY - .42, .80)), .04, .20, .030, 8, ids=[(j * 2 + q) % 8 for q in range(3)], a0=70 * j, a1=70 * j + 200)
    HEAD.location = (0, 0, .87 + lid); hide(HEAD, f < LID - 9)
    if LID <= f < LID + 14: ST.ring(f, LID + 1, V((MX, MY - .3, 1.22)), .30, .26, .05, 13, ids=range(6))
    if f > 950 and f < SMASH: k = pop((f - 953) / 8); CB.location = LA.ch.hand_world("L"); CB.rotation_euler = (0, -.14 + .10 * w, 0); show(CB, k * 1.3); LO.location = LA.ch.hand_world("R"); LO.rotation_euler = (0, .14 + .10 * w, 0); show(LO, k * 1.3)
    if f >= SMASH: k = lerp(.35, 1., pop((f - SMASH + 1) / 10)); CC.at(LA.ch.hand_world("R"), (0, .16 * (1 - u) * 1. - .16 * u + .04 * w, 0), k); PU.burst(f, SMASH - 1, (mid.x, mid.y - .1, mid.z + .25), v=.050, vz=.030, life=30, sy=.4); ST.ring(f, SMASH, mid + V((0, -.2, .25)), .30, .40, .06, 15, ids=range(8))
    if f >= 1035: glint(GS, 0, f, DEN + 3, face_pt(LA, .20, -.30, 1.06), .042, 12); glint(GS, 1, f, 1070, LA.ch.mir.matrix_world.translation + V((.05, -.05, .05)), .05, 14); ST.ring(f, DEN, V((x, y + .25, 1.25)), .34, .22, .05, 15, ids=range(8, 12), a0=30, a1=150)
    if f >= DROP - 12: BT.location = TP + V((0, 0, drop(f, DROP, 1.9, 9))); BT.rotation_euler = (0, .10 * math.exp(-max(0, f - DROP) / 9) * math.sin((f - DROP) * .5), 0); show(BT, 1)
    S = [(858, 0, 896, (-.50, -.95, 2.34), (-.56, YB, 2.40), 46, (-.40, -2.25, 1.80), (-.36, YB, 2.02), 46, 0, 8, lambda: V((CKX, YB, CKZ)), .1), (884, 22, 950, (.12, -2.95, 1.42), (.04, 0, 1.20), 46, (.20, -2.65, 1.36), (.08, 0, 1.18), 46, 0, 7, lambda: V((0, 0, 1.1)), .0), (934, 22, 1034, (-.30, -3.15, 1.40), (-.23, 0, 1.30), 46, (-.25, -2.95, 1.36), (-.25, 0, 1.30), 46, 0, 7, lambda: V((-.2, 0, 1.1)), .0), (1028, 18, 1076, (-.26, -2.85, 1.34), (-.26, 0, 1.32), 46, (-.24, -2.62, 1.34), (-.24, 0, 1.36), 46, 0, 7, lambda: V((-.2, 0, 1.1)), .0), (DIVE, 15, 1090, (-.10, -2.5, 1.45), (-.10, 0, 1.50), 46, TP + V((0, -.44, .07)), TP + V((0, 0, .07)), 46, 0, 9, TP, .0)]
    cams(f, S); bpy.context.view_layer.update(); M = cam.matrix_world
    if f < 878: u = ss((f - 858) / 17); BLN.at(M @ V((lerp(.0, -.95, u), lerp(-.54, -1.15, u), lerp(-.70, -1.3, u))), (0, -.3 * u, 0), 1.)
KICKS += [(LID, .3), (SMASH, .4), (DROP, .3)]
if __name__ == "__main__": run2(anim)
