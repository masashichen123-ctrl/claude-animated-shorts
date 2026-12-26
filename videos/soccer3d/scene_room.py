# Grandma's living room, 1970s, in full colour; only the picture in the old television is grey.
# 67-121 "Blame your grandparents' TV."   234-446 "But on a black and white TV, a brown ball on green grass is just gray on gray. Where is it? Nobody knows."
# 632-746 "Now when it rolled, it flickered. You could spot it all the way from the couch."   821-1062 "But here's the funny part ... just as new ones showed up."
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl, _tor
F0 = FRAMES_ARG()[0]; PART = 1 if F0 < 122 else 2 if F0 < 500 else 3 if F0 < 800 else 4
# ---------------- set
YB = 1.55; TVY, CZ = .55, .42; r0 = random.Random(3)
def paper(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#35a79c"); q = w / 2
    for i in range(-1, 3):
        for j in range(-1, 3):
            cx, cy = (i + .5 * (j % 2)) * q, j * q
            for r, c in ((.46, "#2f988f"), (.37, "#4fbbaa"), (.27, "#2f988f")): d.ellipse((cx - r * q, cy - r * q, cx + r * q, cy + r * q), fill=c)
            for k in range(8): a = k * math.tau / 8; x, y = cx + .145 * q * math.cos(a), cy + .145 * q * math.sin(a); d.ellipse((x - .06 * q, y - .06 * q, x + .06 * q, y + .06 * q), fill="#ffcf5a")
            d.ellipse((cx - .07 * q, cy - .07 * q, cx + .07 * q, cy + .07 * q), fill="#f0803a")
WL = T.toon("rm_wall", "#ffffff", tex=tex("rm_paper", (1024, 1024), paper), shadow=(.60, .56, .84)); w_ = T.box("bwall", (12, .15, 4), (0, YB + .08, 1.6), WL); T.uv_box(w_, 1.5)
WNP = T.toon("rm_wain", "#ffffff", tex=P.planks("rm_wainp", "#c9803f", "#8f5028", 8, size=512, knots=False, nails=False), shadow=SH); q = T.box("wain", (12, .06, .92), (0, YB - .01, .46), WNP); T.uv_box(q, 1.2); T.box("wainr", (12, .11, .07), (0, YB - .03, .95), sf("rm_rail", "#8f4a2a")); T.box("skirt", (12, .10, .12), (0, YB - .03, .06), sf("rm_rail", "#8f4a2a"))
FL = T.toon("rm_floor", "#ffffff", tex=P.planks("rm_floorp", "#d98f4f", "#9a5a30", 6, joints=True, size=1024), shadow=SH); f_ = T.box("floor", (14, 20, .1), (0, -6, -.05), FL); T.uv_box(f_, 1.8)
T.box("ceil", (14, 20, .1), (0, -6, 3.12), T.toon("rm_ceil", "#ffe9c4", shadow=SH)); T.box("corn", (12, .14, .14), (0, YB - .05, 3.02), sf("rm_rail", "#8f4a2a")); [T.box(f"cb{i}", (12, .16, .12), (0, -1.0 - 2.1 * i, 3.03), sf("rm_beam", "#b06a3a")) for i in range(6)]
def rug(d, S):
    w, h = S
    for i, c in enumerate(("#ff9a4a", "#fff0cf", "#e2466a", "#ffcf5a", "#fff0cf", "#e2466a")): q = i * .078; d.rounded_rectangle((w * q, h * q, w * (1 - q), h * (1 - q)), radius=int(w * (.16 - q * .3)), fill=c)
    r = random.Random(2)
    for _ in range(2600): x, y = r.uniform(0, w), r.uniform(0, h); d.line((x, y, x + r.uniform(-6, 6), y + r.uniform(-6, 6)), fill=((255, 255, 255), (190, 70, 90), (240, 150, 60))[r.randrange(3)], width=2)
RUGM = T.toon("rm_rug", "#ffffff", tex=tex("rm_rugp", (1024, 1024), rug), shadow=SH)
def rugat(n, x, y, w, h):
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); f = bm.faces.new([bm.verts.new((a * w / 2, b * h / 2, 0)) for a, b in rrect(2, 2, .34, 6)]); [setattr(l[uvl], "uv", (l.vert.co.x / w + .5, l.vert.co.y / h + .5)) for l in f.loops]; o = T.mesh_obj(n, bm, RUGM, "noline", smooth=False); o.location = (x, y, .012); return o
rugat("rug", 0, -1.05, 3.3, 2.1)
def hb(n, *a, ol=.009, **k): o = box(n, *a, **k); _hull(o, ol, taper=0); return o
# sideboard under the television
SB = sf("rm_side", "#a85a34", gloss=.3); hb("side", 1.86, .56, .30, (0, TVY + .24, .275), SB, .02); [hb(f"sd{i}", .54, .03, .20, (-.59 + .59 * i, TVY - .045, .275), sf("rm_sided", "#d9853f"), .012, ol=.006) for i in range(3)]; [_hull(T.ell(f"sk{i}", (.020,) * 3, (-.59 + .59 * i, TVY - .072, .275), GLD, c="noline", seg=12, rings=8), .005, taper=0) for i in range(3)]
for x in (-.80, .80):
    for y in (.06, .44): _hull(rod(f"sl{x}{y}", V((x, TVY + y, .14)), V((x * 1.03, TVY + y, 0)), .024, sf("rm_rail", "#8f4a2a"), c="noline"), .007, taper=0)
OLD = Set("tv", .96, legs=0, depth=.50); OLD.root.location = (0, TVY, CZ + .004); ZS = CZ + .004 + OLD.zc; TOP = CZ + .004 + OLD.h
for o in [*OLD.ant, bpy.data.objects["tvab"]]: o.location.y = .425
# evening window with curtains, starburst clock, framed pictures, floor lamp, plants, hanging lamp
def dusk(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((62, 58, 150), (255, 150, 110)))) for y in range(h)]
    d.ellipse((w * .55, h * .12, w * .80, h * .12 + w * .25), fill="#fff0c0")
    for cx, q, c in ((.2, .45, "#6a4a90"), (.85, .5, "#54407f")): d.ellipse(((cx - q) * w, h * .72, (cx + q) * w, h * 1.5), fill=c)
    for i in range(5): x = .1 + .19 * i; d.rectangle((x * w, h * (.80 + .03 * (i % 2)), (x + .11) * w, h), fill="#3f3068"); d.rectangle(((x + .03) * w, h * .88, (x + .055) * w, h * .92), fill="#ffd86a")
WX = -2.05; FW = sf("rm_win", "#fff0d0"); picture("win", tex("rm_win", (640, 700), dusk), 1.10, 1.24, (WX, YB - .02, 1.90), c=W, d=.02); frame("winf", 1.08, 1.22, .10, (WX, YB - .06, 1.90), -.05, .04, FW); lattice("winx", ((-.02, .02),), ((-.60, -.60), (-.02, .02), (.60, .60)), -.04, .02, FW, c="noline").location = (WX, YB - .05, 1.90)
CU = sf("rm_curt", "#ff7a4a"); [drape(f"dr{s}", WX + s * .62 - .20, WX + s * .62 + .20, YB - .20, 1.02, 2.72, 3, .05, CU) for s in (-1, 1)]; _hull(rod("crod", V((WX - 1.0, YB - .20, 2.75)), V((WX + 1.0, YB - .20, 2.75)), .022, GLD, c="noline"), .007, taper=0)
CK_ = V((-1.02, YB - .06, 2.30)); [_hull(rod(f"sb{i}", CK_ + V((.10 * math.cos(i * math.tau / 12), 0, .10 * math.sin(i * math.tau / 12))), CK_ + V(((.27 if i % 2 else .21) * math.cos(i * math.tau / 12), 0, (.27 if i % 2 else .21) * math.sin(i * math.tau / 12))), .011, GLD, c="noline"), .006, taper=0) for i in range(12)]; _hull(_cyl("ckb", .135, .05, CK_, sf("rm_ck", "#e2466a", gloss=.4), X90), .008, taper=0); _cyl("ckf", .105, .02, CK_ + V((0, -.028, 0)), sf("rm_ckf", "#fff6dc"), X90)
HAND = [rod(f"ckh{i}", V((0, 0, 0)), V((0, 0, (.085, .055)[i])), .008, INKT, c="noline") for i in range(2)]; [setattr(o, "location", CK_ + V((0, -.048, 0))) for o in HAND]
def flowers(c0, c1, c2):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=c0)
        for x, y, q in ((.32, .36, .17), (.66, .30, .14), (.52, .62, .19)):
            d.line((x * w, y * h, .5 * w, h), fill="#2f8f5a", width=9)
            for k in range(7): a = k * math.tau / 7; X, Y = x * w + q * .62 * w * math.cos(a), y * h + q * .62 * w * math.sin(a); d.ellipse((X - q * .42 * w, Y - q * .42 * w, X + q * .42 * w, Y + q * .42 * w), fill=c1)
            d.ellipse((x * w - q * .3 * w, y * h - q * .3 * w, x * w + q * .3 * w, y * h + q * .3 * w), fill=c2)
    return fn
for i, (x, z, w, h, c) in enumerate(((1.02, 2.36, .50, .62, ("#fff0cf", "#e2466a", "#ffcf5a")), (1.60, 2.08, .40, .48, ("#2f4f8f", "#ffcf5a", "#f0803a")), (.98, 1.72, .34, .34, ("#ffcf5a", "#ffffff", "#e2466a")))): picture(f"pi{i}", tex(f"rm_pi{i}", (400, int(400 * h / w)), flowers(*c)), w, h, (x, YB - .02, z), c=W, d=.02); frame(f"pf{i}", w - .02, h - .02, .05, (x, YB - .05, z), -.03, .04, sf("rm_pf" + str(i % 2), ("#8f4a2a", "#fff0d0")[i % 2]))
LX, LY = 1.52, .75; _hull(_cyl("lb", .17, .04, (LX, LY, .02), GLD), .008, taper=0); _hull(rod("lp", V((LX, LY, .02)), V((LX, LY, 1.50)), .018, GLD, c="noline"), .007, taper=0); o = lathe("ls", [(.15, .36), (.27, 0), (.255, 0), (.135, .355)], T.flat("rm_shade", "#ffd884", 1.15), "noline", 40, smooth=True); o.location = (LX, LY, 1.42); _hull(o, .010, taper=0); [setattr(_hull(torus(f"lr{i}", r, .012, (LX, LY, z), (0, 0, 0), sf("rm_lr", "#f0803a"), c="noline", seg=40), .005, taper=0), "visible_shadow", False) for i, (r, z) in enumerate(((.268, 1.425), (.150, 1.775)))]; glow("lg", (LX, LY + .3, 1.6), .85, "#ffd86a", .55)
def plant(n, x, y, h, seed, pc="#f0803a"):
    o = lathe(n + "p", [(0, 0), (.13, 0), (.18, .25), (.195, .25), (.195, .30), (.165, .30), (.15, .24), (0, .24)], sf("rm_pot" + pc[1:], pc, gloss=.4), "noline", 32); o.location = (x, y, 0); _hull(o, .009, taper=0); r = random.Random(seed)
    for i in range(9):
        a = i * 2.4; L = h * r.uniform(.75, 1.0); bm = bmesh.new(); G = []; out = r.uniform(.22, .42)
        for k in range(9): u = k / 8; wd = .062 * math.sin(math.pi * (u * .92 + .06)) + .006; c = V((out * u ** 1.6 * math.cos(a), out * u ** 1.6 * math.sin(a), .22 + L * math.sin(u * 1.75) / math.sin(1.57))); t = V((-math.sin(a), math.cos(a), 0)); G.append([bm.verts.new(c + t * wd * s + V((0, 0, -.018 if s else 0))) for s in (-1, 0, 1)])
        [bm.faces.new((p[j], p[j + 1], q[j + 1], q[j])) for p, q in zip(G, G[1:]) for j in (0, 1)]; bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{n}l{i}", bm, sf("rm_leaf" + str(i % 2), ("#3fae5a", "#2f9450")[i % 2]), "noline"); o.location = (x, y, 0); _hull(o, .008, taper=0)
plant("pa", -1.38, .98, .92, 1); plant("pb", 2.25, .55, .75, 4, "#e2466a")
o = rod("pc", V((0, -1.75, 3.1)), V((0, -1.75, 2.80)), .012, INKT, c="noline"); o = lathe("pl", [(.03, .20), (.10, .18), (.26, .02), (.27, -.02), (.25, -.02), (.09, .15)], sf("rm_pl", "#ff9a3a", gloss=.4), "noline", 40); o.location = (0, -1.75, 2.64); _hull(o, .010, taper=0); T.ell("plb", (.10,) * 3, (0, -1.75, 2.64), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=20, rings=12)
hb("mag1", .36, .27, .03, (-1.02, -.98, .030), sf("rm_m1", "#4a8fe0"), .004, ol=.006).rotation_euler = (0, 0, .3); hb("mag2", .33, .25, .03, (-1.00, -.96, .068), sf("rm_m2", "#ffcf5a"), .004, ol=.006).rotation_euler = (0, 0, -.1)
# the couch, seen from behind, only when the camera has flown over it
if PART == 3:
    CY = -3.05; CM = sf("rm_couch", "#e8703a"); CM2 = sf("rm_couch2", "#c9552a"); hb("co_b", 2.62, .26, .70, (0, CY - .16, .50), CM, .08, ol=.013); hb("co_s", 2.5, .66, .30, (0, CY + .25, .28), CM2, .05, ol=.012); [hb(f"co_a{s}", .24, .92, .52, (s * 1.34, CY + .12, .36), CM, .08, ol=.013) for s in (-1, 1)]; [_hull(rod(f"co_l{s}{y}", V((s * 1.25, CY + y, .16)), V((s * 1.28, CY + y, 0)), .03, sf("rm_rail", "#8f4a2a"), c="noline"), .008, taper=0) for s in (-1, 1) for y in (-.22, .48)]
    rugat("rug2", .1, CY - 1.55, 2.5, 1.5); _ob = old_ball("fb", .15, .0085); _ob.location = (.78, CY - 1.05, .165); _ob.rotation_quaternion = spinq((0, 0, 1), .5)
    for i, (x, y, a, c) in enumerate(((-.62, -1.10, .3, "#4a8fe0"), (-.44, -1.02, -.1, "#4a8fe0"))): q = T.ell(f"slp{i}", (.062, .125, .035), (x, CY + y, .045), sf("rm_slp", c), c="noline", seg=20, rings=12); q.rotation_euler = (0, 0, a); _hull(q, .007, taper=0); q = T.ell(f"slq{i}", (.045, .050, .02), (x + .06 * math.sin(a), CY + y - .06 * math.cos(a), .068), sf("rm_slq", "#2b2440"), c="noline", seg=16, rings=8); q.rotation_euler = (0, 0, a)
    def granny(d, S):
        w, h = S; n = 5; q = w / n; cs = ("#ffcf5a", "#fff0cf", "#e2466a", "#35a79c", "#6a4ab8")
        for i in range(n):
            for j in range(3):
                for k, r in enumerate((.5, .40, .28, .15)): x, y = (i + .5) * q, (j + .5) * q; d.rectangle((x - r * q, y - r * q, x + r * q, y + r * q), fill="#3b2440" if k == 0 else cs[(i * 2 + j + k) % 5])
    BKT_ = T.toon("rm_blanket", "#ffffff", tex=tex("rm_granny", (1000, 600), granny), shadow=SH); bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); G = []
    for k in range(13): u = k / 12; y, z = (CY - .318, lerp(.42, .80, u / .7)) if u < .7 else (lerp(CY - .318, CY + .0, (u - .7) / .3), .80 + .085 * math.sin(min(1, (u - .7) / .12) * math.pi / 2)); G.append([(bm.verts.new((x + (.012 * math.sin(x * 9) if u < .1 else 0), y - .004 * math.sin(x * 14) * (u < .7), z + (.012 * math.cos(x * 9) if k == 0 else 0))), (x + .55) / 1.1, u) for x in (-.55 + 1.1 * i / 20 for i in range(21))])
    for a, b in zip(G, G[1:]):
        for i in range(20): k = (a[i], a[i + 1], b[i + 1], b[i]); f = bm.faces.new([q[0] for q in k]); [setattr(l[uvl], "uv", (q[1], q[2])) for l, q in zip(f.loops, k)]
    o = T.mesh_obj("blanket", bm, BKT_, "noline"); o.location.x = -.42; SPL = [T.ell(f"pcn{i}", (.030, .026, .026), (0, 0, -9), sf("rm_pc", "#fff3c4"), c="noline", seg=10, rings=7) for i in range(34)]; [_hull(o, .006, taper=0) for o in SPL]
finish_uv()
# ---------------- cast and props
GM = grandma() if PART != 9 else None; BO = boy(); GP = grandpa() if PART < 4 else None; GI = girl() if PART < 4 else None; ST = stars(10)
def crouch(a, f, x, y, yaw, ex, d=.30, **k): a.at(x, y, yaw); a.pose(f, ex, bob=-d + k.pop("bob", 0), legs=((.13, .02, 0), (-.13, .02, 0)), **k)
def stand(a, f, x, y, yaw, ex, z=0, **k): a.at(x, y, yaw, z); a.pose(f, ex, **k)
CL = lambda d, dx=0: (V((dx, TVY - d, ZS)), V((0, TVY, ZS)))
def always(f):
    for o in ST: show(o, 0)
    HAND[0].rotation_euler = (0, f * .010, 0); HAND[1].rotation_euler = (0, 1.9 + f * .001, 0)
def part1(f):
    always(f); w = math.sin(f * .33); OLD.pic(tvf("a", f)); t = ss((f - 78) / 6); slap = bump(f, 97, 4); sh = ss((f - 104) / 6); wob = math.exp(-max(0, f - 97) / 5) * math.sin((f - 97) * 1.5) * (f >= 97)
    OLD.root.rotation_euler = (0, .012 * wob, 0); [setattr(o, "rotation_euler", (0, s * .55 + .16 * wob, 0)) for s, o in zip((-1, 1), OLD.ant)]
    stand(GM, f, -.86, .22, lerp(66, 18, t), "dl_joy" if f < 79 else "nervous" if f < 104 else "ck_awe" if False else "smile", armL=V((-.62, -.02, .82)).lerp(V((-.60, .20, 1.02 + .02 * w)), t), armR=V((-1.10, .10, .70)).lerp(V((-1.18, .02, .92)), t * (1 - sh)).lerp(V((-1.22, -.02, 1.02 + .03 * w)), sh), head_tilt=-.07 * t + .06 * w * sh, head_yaw=.10 * t, bob=.012 * abs(w))
    hd = V((.592, .36, 1.12)); stand(GP, f, .87, .22, lerp(-66, -20, t), "happy" if f < 79 else "smug" if f < 93 else "grin" if f < 104 else "nervous", armR=V((.66, 0, .80)).lerp(V((.70, .06, 1.30)), ss((f - 86) / 6) * (1 - ss((f - 94) / 3))).lerp(hd, ss((f - 94) / 3)), armL=V((1.12, .10, .72)).lerp(V((1.22, 0, .98 + .03 * w)), sh), head_tilt=.08 * t - .05 * w * sh, lean=.06 * slap, bob=.012 * abs(w))
    pt = ss((f - 82) / 5); j1 = .025 * math.sin(f * .8) * pt; crouch(BO, f, -.46, -.85, lerp(150, 28, t), "happy" if f < 80 else "tn_cross" if f < 100 else "skeptical", armL=V((-.24, -1.05, .48)), armR=V((-.68, -.95, .48)).lerp(V((-.93, -1.02, .80 + j1)), pt), head_yaw=-.25 * pt, bob=.02 * abs(w) * pt)
    crouch(GI, f, .46, -.85, lerp(-150, -28, t), "happy" if f < 81 else "tn_cross" if f < 102 else "smug", armR=V((.24, -1.05, .48)), armL=V((.68, -.95, .48)).lerp(V((.93, -1.02, .80 - j1)), pt), head_yaw=.25 * pt, bob=.02 * abs(w) * pt)
    burst(ST, f, 96, (.585, .30, 1.42), .14, .30, .05, 12) if f > 96 else None
    c0, l0 = CL(.78); c1, l1 = CL(2.6); cams(f, [(67, 0, 82, c0, l0, 46, V((.05, -4.6, 1.42)), V((0, TVY, 1.05)), 46, 0, 9, lambda: V((0, TVY, ZS)), .35), (78, 12, 122, V((.08, -4.75, 1.46)), V((0, .5, 1.03)), 46, V((-.20, -5.05, 1.56)), V((0, .5, 1.03)), 46, .6, 8, lambda: V((0, .4, 1)), .1)])
OB = old_ball("rob", .15, .0075) if PART == 2 else None
def part2(f):
    always(f); w = math.sin(f * .33); OLD.pic(tvf("b", f)); se = ss((f - 352) / 14); shr = ss((f - 411) / 5); lk = math.sin((f - 360) * .16) * se * (1 - shr); pk = ss((f - 396) / 5) * (1 - ss((f - 408) / 4)); back = ss((f - 406) / 4)
    # they watch; then all noses go to the glass; then nobody knows
    ln = .22 * se * (1 - shr)
    stand(GM, f, -.92 + .06 * se * (1 - shr), .20, lerp(58, 12, shr), "dl_joy" if f < 300 else "pt_huh" if f < 352 else "rm_puzzle" if f < 412 else "bs_huh", armL=V((-.62, -.05, .78)).lerp(V((-.56, .16, 1.0)), se).lerp(V((-.56, -.10, .98 + .02 * w)), shr), armR=V((-1.10, .06, .72)).lerp(V((-1.20, -.10, .98 + .02 * w)), shr), lean=ln, head_nod=.10 * lk, head_tilt=.05 * lk - .10 * shr, bob=.012 * abs(w) + .02 * shr, head_yaw=.10 * lk)
    tip = OLD.at(.40, .15) + V((.012, -.022, 0)); stand(GP, f, .92 - .10 * se * (1 - shr), .20, lerp(-58, -12, shr), "happy" if f < 300 else "confused" if f < 352 else "pt_huh" if f < 396 else "grin" if f < 405 else "shock" if f < 412 else "bs_huh", armR=V((.62, -.05, .78)).lerp(V((.60, .12, 1.02)), se).lerp(tip + V((0, -.03 * abs(math.sin(f * .9)) * (f > 402), 0)), pk).lerp(V((.58, -.10, .98 - .02 * w)), shr), armL=V((1.12, .06, .72)).lerp(V((1.20, -.10, .98 - .02 * w)), shr), lean=ln - .16 * back * (1 - shr), head_nod=-.08 * lk, head_tilt=-.05 * lk + .10 * shr, bob=.012 * abs(w) + .02 * shr)
    # the boy holds the brown ball next to the picture: in colour you can see it
    up = ss((f - 280) / 7) * (1 - ss((f - 340) / 8)); BX = V((-.40, -.80, .50)).lerp(V((-.36, -.74, .84 + .012 * w)), up); OB.location = BX; OB.rotation_quaternion = spinq((0, 0, 1), .5 * math.sin(f * .05) + .4 * up, spinq((1, 0, 0), .25)); crouch(BO, f, -.62, -.52, lerp(48, 26, max(up, shr)), "grin" if f < 284 else "pt_ooh" if f < 312 else "bs_huh" if f < 352 else "rm_puzzle" if f < 412 else "pt_huh", armL=BX + V((.145, -.01, -.03)), armR=BX + V((-.145, .02, -.03)), head_yaw=.25 * math.sin(f * .10) * (f > 300), head_tilt=.09 * shr + .05 * lk, bob=.02 * abs(w) * (f < 280))
    crouch(GI, f, .64, -.52, lerp(-48, -14, shr), "laugh" if f < 296 else "pt_huh" if f < 352 else "confused" if f < 412 else "tn_down", armR=V((.42, -.62, .52)).lerp(V((.34, -.74, .70 + .02 * w)), shr), armL=V((.84, -.60, .46)).lerp(V((.96, -.72, .70 - .02 * w)), shr), head_yaw=-.10 * lk, head_tilt=-.10 * shr, head_nod=.06 * lk, bob=.02 * abs(w) * (f < 296))
    c0, l0 = CL(.78); cams(f, [(234, 0, 266, c0, l0, 46, V((.0, TVY - 1.75, ZS + .05)), V((0, TVY, ZS)), 46, 0, 9, lambda: V((0, TVY, ZS)), .0), (256, 24, 352, V((.04, -4.95, 1.42)), V((0, .3, 1.02)), 46, V((.20, -5.20, 1.55)), V((0, .3, 1.02)), 46, .8, 8, lambda: V((0, .1, 1)), .1), (346, 24, 447, V((.10, -5.20, 1.42)), V((0, .3, 1.02)), 46, V((-.10, -4.90, 1.32)), V((0, .3, 1.02)), 46, -.8, 8, lambda: V((0, .1, 1)), .1)])
def part3(f):
    always(f); w = math.sin(f * .33); OLD.pic(tvf("c", f)); JP = 727; up = ss((f - JP + 5) / 6); ju = abs(math.sin((f - JP) * .30)) * (f > JP) * .14
    PP = [(GI, -.95, "pt_scream", "laugh"), (GM, -.33, "tn_glad", "dl_joy"), (GP, .33, "happy", "laugh"), (BO, .95, "grin", "grin")]
    for i, (a, x, e1, e2) in enumerate(PP):
        k = .86 if i in (0, 3) else 1.; tu = ss((f - JP + 9 - i % 2 * 2) / 8); yw = 180 - (180 - (-12 if x > 0 else 12)) * tu if x < 0 else 180 + (180 - 12) * tu; jj = abs(math.sin((f - JP) * .30 + i * .8)) * (f > JP) * .10; sway = .05 * math.sin(f * .11 + i * 1.4); zz = lerp(-.24 if k == 1 else -.10, .10 if k == 1 else .30, up) + jj
        pt = V((-.98 + .0, 0, 0)); aL = V((.40, -.06, 1.24 + .08 * math.sin(f * .5 + i))); aR = V((-.40, -.06, 1.24 - .08 * math.sin(f * .5 + i))); a.at(x, CY + .22, yw, zz)
        a.pose(f, e1 if f < JP + 9 else e2, armL=tuple(V((.20, -.22, .66)).lerp(aL, up)), armR=tuple(V((-.20, -.22, .66)).lerp(aR, up)), legs=tuple(tuple(V((s * .085, -.36, .32)).lerp(V((s * .085, 0, 0)), up)) for s in (1, -1)), head_tilt=sway + .05 * w * up, bob=.02 * abs(math.sin(f * .16 + i)) * (1 - up))
    for i, o in enumerate(SPL):                                 # popcorn shoots up in the gaps between them
        r = random.Random(i); t = f - JP - (i % 5); x = (-.67, 0, .67)[i % 3] + r.uniform(-.05, .05); vz = r.uniform(.070, .135)
        if t < 0 or t > 34: show(o, 0); continue
        z = 1.05 + vz * t - .0036 * t * t; o.location = (x + r.uniform(-.016, .016) * t, CY + .62 + r.uniform(-.004, .008) * t, z); o.rotation_euler = (t * .3, i, t * .2); show(o, 1 if z > .5 else 0)
    c0, l0 = CL(.95); l0 = l0 + V((0, 0, -.12)); c0 = c0 + V((0, 0, -.12)); M1, M2 = V((.10, -2.2, 1.55)), V((.20, -8.25, 2.05)); u = clamp((f - 632) / 74); u = .75 * ss(u) + .25 * u; p = c0.lerp(M1, clamp(u / .33)).lerp(M1.lerp(M2, clamp((u - .0) / 1.)), ss(u / .5)); g = clamp((f - 700) / 47); p = p + V((-.38 * g, .30 * g, -.05 * g)); l = l0.lerp(V((0, -1.2, 1.12)), ss(u * 1.15))
    cams(f, [(632, 0, 9999, p, l, 46, p, l, 46, .5 * math.sin((f - 632) * .025), 8, lambda: V((0, TVY, ZS)).lerp(V((0, CY, 1.1)), ss((f - 690) / 20)), 0.)])
if PART == 4:
    PO_ = porter(); NEW = Set("tn", .66, col="#e2466a", bez="#fff6e0", legs=0, chin=.17, side=.07, top=.06, depth=.32, new=True, knobs="#ffcf5a"); GY = Guy("gy", .30, ("tv",)); SX_, SY_, SH_ = .80, .235, .40
    o = lathe("stool", [(0, 0), (.16, 0), (.15, SH_ - .07), (.175, SH_ - .06), (.175, SH_), (0, SH_)], sf("rm_stool", "#6a4ab8", gloss=.3), "noline", 32); o.location = (SX_, SY_, 0); _hull(o, .009, taper=0); [setattr(_hull(torus(f"stl{i}", r, .010, (SX_, SY_, z), (0, 0, 0), sf("rm_stl", "#ffcf5a"), c="noline", seg=36), .004, taper=0), "visible_shadow", False) for i, (r, z) in enumerate(((.160, .06), (.153, .28)))]
    GLW = [glow(f"cg{i}", (x, YB - .16 - .01 * i, z), .80, c, .62) for i, (x, z, c) in enumerate(((-.55, 2.25, "#ff5a8a"), (.55, 2.45, "#4ad0ff"), (.0, 2.25, "#ffe04a")))]; GSH = shade("gsh", .30, .22, (0, 0, .026)); PSH = shade("psh", .2, .15, (0, 0, .020))
ON = 926; LAND = 900
def part4(f):
    always(f); w = math.sin(f * .33); OLD.pic(tvf("c", f)); NEW.pic(tvf("c", f, True) if f >= ON else dark()); on = ss((f - ON + 1) / 3)
    # the delivery man: walks in, steps on the stool, heaves the new set on top of the old one, turns the knob
    d = .80 * clamp((f - 820) / 42); hp = clamp((f - 862) / 9); x = 2.00 - d if hp == 0 else lerp(1.20, SX_, ss(hp)); z = SH_ * ss(hp * 1.25) + .10 * 4 * hp * (1 - hp) * (hp < 1); y = SY_ - .06 * (1 - ss(hp))
    if f < 862: x = 2.00 - d
    cr = V((x - .13, y - .58, z + .20 + .012 * abs(math.sin(d / .66 * math.pi)))); K = [(874, V((SX_ - .13, SY_ - .58, SH_ + .20))), (883, V((.26, -.40, 1.02))), (891, V((.10, -.05, TOP + .10))), (897, V((0, TVY + .02, TOP + .09))), (LAND, V((0, TVY + .02, TOP + .004)))]
    T_ = cr if f < 874 else key(f, *K); NEW.root.location = T_; wob = math.exp(-max(0, f - LAND) / 4) * math.sin((f - LAND) * 1.4) * (f >= LAND); NEW.root.rotation_euler = (0, .02 * wob, 0); [setattr(o, "rotation_euler", (0, s * (1.46 - .91 * ss((f - LAND - 3) / 3) + .3 * math.exp(-max(0, f - LAND - 6) / 5) * math.sin((f - LAND - 6) * 1.2) * (f > LAND + 6)), 0)) for s, o in zip((-1, 1), NEW.ant)]; OLD.root.scale = (1, 1, 1 - .012 * max(0, wob))
    side = lambda s, dy, dz: T_ + V((s * (NEW.w / 2 + .012), dy, dz)); sw_ = ss((f - 877) / 6); rel = ss((f - LAND - 4) / 6); kn = ss((f - 917) / 6) * (1 - ss((f - 930) / 6)); kp = T_ + V((.25 * .66 + .06, -.03, .17 * .5)); jo = ss((f - 931) / 6)
    R_ = side(-1, .16, .26).lerp(side(1, .10, .06), sw_).lerp(V((SX_ - .22, SY_ - .10, SH_ + .72)), rel).lerp(kp, kn).lerp(V((SX_ - .32, SY_ - .16, SH_ + 1.16 + .04 * w)), jo); L_ = side(1, .16, .26).lerp(side(1, .0, .03), sw_).lerp(V((SX_ + .24, SY_ - .06, SH_ + .62)), rel).lerp(V((SX_ + .38, SY_ - .06, SH_ + 1.20 - .04 * w)), jo)
    ex = "ck_strain" if f < LAND + 3 else "smug" if f < ON else "grin"; yw = lerp(-28, -50, sw_) if f < LAND + 4 else lerp(-50, -24, rel)
    if f < 862: walk(PO_, f, x, y, -40, d, 1, armL=L_, armR=R_, expr=ex, head_yaw=.2) if False else (PO_.at(x, y, -34), PO_.pose(f, ex, legs=[(q[0], q[1], q[2]) for q in walk_feet(d / .66, .33, .085)], bob=.016 * abs(math.sin(d / .66 * math.pi)), lean=-.06, armL=L_, armR=R_))
    else: stand(PO_, f, x, y, yw, ex, z=z, armL=L_, armR=R_, lean=-.05 * (f < LAND) + .05 * kn, bob=.03 * abs(w) * jo, head_tilt=.05 * w * jo)
    PSH.location = (x, y - .02, .020 if f < 866 else -1)
    # grandma and the boy
    e = f >= ON; look = ss((f - 838) / 10); stand(GM, f, -.88, .16, lerp(56, 30, look), "pt_huh" if f < 838 else "ck_awe" if f < 890 else "pt_fear" if f < LAND + 2 else "smile" if not e else "tn_awe" if f < 942 else "dl_joy", armL=V((-.64, -.08, .78)).lerp(V((-.62, -.14, 1.02)), ss((f - 886) / 6)).lerp(V((-.60, -.02, 1.24 + .04 * w)), on), armR=V((-1.12, .02, .74)).lerp(V((-1.24, -.10, 1.02)), ss((f - 886) / 6)).lerp(V((-1.28, .0, 1.24 - .04 * w)), on), bob=.05 * abs(w) * on, head_nod=-.10 * ss((f - 886) / 8), head_tilt=.05 * w * on)
    crouch(BO, f, -.72, -.55, lerp(50, 34, look), "bored" if f < 836 else "pt_ooh" if f < ON else "rm_adore" if f < 960 else "grin", d=lerp(.30, .16, on), armL=V((-.56, -.72, .50)).lerp(V((-.44, -.66, 1.02 + .04 * w)), on), armR=V((-.98, -.66, .46)).lerp(V((-1.12, -.62, 1.02 - .04 * w)), on), head_nod=-.10 * look, bob=.03 * abs(w) * on)
    # colour!
    pu = on * (1 + .10 * math.sin(f * .35)); [show(o, max(.001, pu * (1.0 + .15 * math.sin(f * .21 + 2 * i)))) for i, o in enumerate(GLW)]
    if f >= ON - 1 and f < 948: burst(ST, f, ON - 1, T_ + V((0, -.10, .40)), .50, .80, .085, 18)
    # the ball jumps out of the old set in its television dress
    GY.hide(); GSH.location.z = -1
    if f >= 949:
        J, LD = 949, 960; u = clamp((f - J) / (LD - J)); P0, P1 = V((0, TVY - .45, ZS - .20)), V((0, -1.05, 0)); p = P0.lerp(P1, u); p.z = lerp(P0.z, 0, u * u) + .10 * 4 * u * (1 - u); k = lerp(.32, 1, ss(u)); sq = 1 - .14 * bump(f, LD + 1, 4) + .05 * bump(f, LD + 7, 4)
        tw = ss((f - 963) / 13); pt = ss((f - 976) / 6) * (1 - ss((f - 1008) / 6)); up = ss((f - 1024) / 6) * (1 - ss((f - 1038) / 5)); dn = ss((f - 1039) / 5) * (1 - ss((f - 1047) / 5)); aw = ss((f - 1046) / 4); yw = 360 * tw + 20 * pt + 22 * up
        ex = "grin" if f < 975 else "dl_wink" if f < 992 else "smug" if f < 1016 else "smile" if f < 1026 else "bs_gape" if f < 1040 else "pt_huh" if f < 1047 else "nervous"; b = .5 + .5 * math.sin(f * .45)
        aL, aR = V((.42, -.10, .60 + .05 * w)), V((-.42, -.10, .60 - .05 * w)); aL = aL.lerp(V((.44, -.08, .92)), max(1 - u, tw * (1 - tw) * 4)).lerp(V((.46, .02, .84 + .03 * w)), pt).lerp(V((.36, -.22, .72)), up).lerp(V((.34, -.26, .42)), max(dn, aw)); aR = aR.lerp(V((-.44, -.08, .92)), max(1 - u, tw * (1 - tw) * 4)).lerp(V((-.40, -.10, .34)), pt).lerp(V((-.36, -.22, .72)), up).lerp(V((-.34, -.26, .42)), max(dn, aw))
        GY.pose(f, p.x, p.y, yw, ex, z=p.z, aL=tuple(aL), aR=tuple(aR), sq=sq, k=k, bob=.018 * abs(w) - .02 * dn, nod=-.26 * up + .24 * dn, tilt=.06 * w * (1 - up) + .10 * aw, turn=0, body="tv"); GSH.location = (0, p.y, .026); GSH.scale = (.30 * k, .20 * k, 1)
        if f < 962: burst(ST, f, 949, (0, TVY - .12, ZS), .36, .58, .07, 13)
        elif 964 < f < 984: burst(ST, f, 965, (0, -1.0, .60), .42, .60, .06, 18)
    zn = TOP + .004 + NEW.zc; A_, B_ = (V((.10, -4.85, 1.45)), V((-.02, .3, 1.05))), (V((.16, -4.75, 1.62)), V((0, .3, 1.36))); C_ = (V((-.10, -4.95, 1.55)), V((0, .3, 1.26)))
    cams(f, [(821, 0, 880, *A_, 46, V((.22, -4.85, 1.52)), V((.02, .3, 1.16)), 46, .6, 8, lambda: V((0, .2, 1.2)), .1), (868, 26, 952, *B_, 46, V((-.10, -4.45, 1.60)), V((0, .3, 1.38)), 46, -.5, 8, lambda: V((0, .3, 1.5)), .1), (944, 18, 1051, *C_, 46, V((.04, -4.92, 1.46)), V((0, .3, 1.24)), 46, .6, 8, lambda: V((0, -.8, .8)), .1), (1051, 5, 1062, V((.04, -4.89, 1.47)), V((0, .3, 1.27)), 46, V((0, TVY - .50, zn)), V((0, TVY, zn)), 46, 0, 9, lambda: V((0, TVY, zn)), .0)])
KICKS += [(97, .5), (404, .3), (727, .5), (LAND, .8), (ON, .5), (960, .4)]
anim = (part1, part2, part3, part4)[PART - 1]
if __name__ == "__main__": run2(anim)
