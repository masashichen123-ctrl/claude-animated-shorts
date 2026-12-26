# A show stage at night. 747-820 "Even its name was short for television star."
import os; os.environ["BLIGHT"] = "night"
from kit import *; from kit import _em, _hull, _cyl, _tor
def hb(n, *a, ol=.010, **k): o = box(n, *a, **k); _hull(o, ol, taper=0); return o
YB = 1.9
def back(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((58, 60, 190), (190, 90, 220)))) for y in range(h)]; r = random.Random(4)
    for k in range(16): a, b = math.tau * k / 16, math.tau * (k + .5) / 16; c = (w / 2, h * .62); d.polygon([c, (c[0] + 2 * w * math.cos(a), c[1] + 2 * w * math.sin(a)), (c[0] + 2 * w * math.cos(b), c[1] + 2 * w * math.sin(b))], fill="#7a5ae0")
    for _ in range(46):
        x, y, q = r.uniform(0, w), r.uniform(0, h * .9), r.uniform(5, 15); d.polygon([(x + (q if i % 2 == 0 else q * .4) * math.sin(i * math.pi / 5), y - (q if i % 2 == 0 else q * .4) * math.cos(i * math.pi / 5)) for i in range(10)], fill="#ffe27a")
picture("back", tex("sh_back", (1400, 1200), back), 6.4, 5.2, (0, YB, 2.2), c=W, d=.02)
FL = T.toon("sh_floor", "#ffffff", tex=P.planks("sh_floorp", "#c86a4a", "#7a3550", 7, joints=True, size=1024), shadow=NIGHTSH); f_ = T.box("floor", (9, 3.6, .1), (0, .72, -.05), FL); T.uv_box(f_, 1.7); T.box("front", (9, .10, .80), (0, -1.14, -.42), sf("sh_front", "#5a2a8a")); hb("edge", 9, .16, .10, (0, -1.13, .0), GLD, .02)
T.box("pit", (12, 6, .1), (0, -4.2, -.95), sf("sh_pit", "#2a2458"), c="noline")
CU = sf("sh_curt", "#e2335a"); [drape(f"dc{s}", s * 1.75 - .62, s * 1.75 + .62, .55, .03, 4.2, 7, .09, CU) for s in (-1, 1)]; valance("va", -2.6, 2.6, .30, 3.55, .62, 9) if False else None
FB = [_hull(_cyl(f"fl{i}", .055, .08, (-1.5 + .5 * i, -1.0, .085), sf("sh_fl", "#fff0cf"), (.5, 0, 0)), .008, taper=0) for i in range(7)]
PAN = [T.flat("sh_beam" + str(i), c, 1., .16) for i, c in enumerate(("#fff3b0", "#ffb0e0", "#a0e0ff"))]
def beam(n, m):
    """cone of light: root = lamp, +x.. points down -z, length 1"""
    bm = bmesh.new(); a = [bm.verts.new((.05 * s, 0, 0)) for s in (-1, 1)]; b = [bm.verts.new((s * .30, 0, -1)) for s in (1, -1)]; bm.faces.new((a[0], a[1], b[0], b[1])); o = T.mesh_obj(n, bm, m, "noline", smooth=False); o.visible_shadow = False; return o
BE = [beam(f"be{i}", PAN[i]) for i in range(3)]; LP = [V((0, .95, 4.0)), V((-1.9, 1.05, 3.7)), V((1.9, 1.15, 3.7))]; POOL = [glow(f"po{i}", (0, 0, .022 + .004 * i), 1, ("#fff3b0", "#ffb0e0", "#a0e0ff")[i], .75, flat=True) for i in range(3)]
# the huge television: a frame that comes down behind the ball, with bulbs, legs and an antenna
FR = _em("fr"); WW, HH = 1.26, 1.02; ZC = .70; fr = ringsolid("frm", rrect(WW, HH, .16), rrect(WW + .34, HH + .34, .22), -.12, .12, sf("sh_frame", "#ffb52e", gloss=.4), .013, FR); fr.location = (0, 0, ZC); fi = ringsolid("frm2", rrect(WW - .03, HH - .03, .15), rrect(WW + .10, HH + .10, .19), -.150, -.02, sf("sh_frame2", "#fff3d8"), .009, FR); fi.location = (0, 0, ZC)
def scr(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#3fa8f0")
    for i in range(12): d.rectangle((0, h * i / 12, w, h * i / 12 + h / 24), fill="#58b8f8")
    for k in range(12): a, b = math.tau * k / 12, math.tau * (k + .5) / 12; c = (w / 2, h * .55); d.polygon([c, (c[0] + w * math.cos(a), c[1] + w * math.sin(a)), (c[0] + w * math.cos(b), c[1] + w * math.sin(b))], fill="#8ad4ff")
picture("frs", tex("sh_scr", (900, 730), scr), WW + .06, HH + .06, (0, .02, ZC), FR, d=.02)
BU = []
for i in range(24):
    a = i / 24 * 2 * (WW + HH + .34); W2, H2 = WW + .20, HH + .20; t = i / 24 * 2 * (W2 + H2); p = (-W2 / 2 + t, H2 / 2) if t < W2 else (W2 / 2, H2 / 2 - (t - W2)) if t < W2 + H2 else (W2 / 2 - (t - W2 - H2), -H2 / 2) if t < 2 * W2 + H2 else (-W2 / 2, -H2 / 2 + (t - 2 * W2 - H2)); b_ = bulb(f"b{i}", (p[0] * 1.015, -.145, ZC + p[1] * 1.015), .036, FR); BU.append(b_)
A(FR, _cyl("ab", .12, .07, (0, 0, ZC + HH / 2 + .195), sf("sh_ab", "#3b3450")), .009); AN = []
for s in (-1, 1): q = _em(f"an{s}"); q.parent = FR; q.location = (s * .05, 0, ZC + HH / 2 + .21); A(q, rod(f"anr{s}", V((0, 0, 0)), V((0, 0, .62)), .015, STEEL2, c="noline"), .007); A(q, T.ell(f"ant{s}", (.042,) * 3, (0, 0, .64), sf("sh_knob", "#ff5a8a", gloss=.4), c="noline", seg=18, rings=12), .008); AN.append(q); A(FR, rod(f"rope{s}", V((s * .60, .0, ZC + HH / 2 + .14)), V((s * .60, .0, 7)), .012, sf("sh_rope", "#fff0cf"), c="noline"), .006)
# the big star
STAR = _em("bst"); bm = bmesh.new(); P5 = [((.40 if k % 2 == 0 else .19) * math.sin(k * math.pi / 5), (.40 if k % 2 == 0 else .19) * math.cos(k * math.pi / 5)) for k in range(10)]
for y_, zz in ((-1, -.05), (1, .05)): c_ = bm.verts.new((0, zz * 2.0, 0)); r_ = [bm.verts.new((x, zz * .7, z)) for x, z in P5]; [bm.faces.new((c_, r_[i], r_[(i + 1) % 10])) for i in range(10)]; R0_ = r_ if y_ < 0 else R0_; [bm.faces.new((R0_[i], R0_[(i + 1) % 10], r_[(i + 1) % 10], r_[i])) for i in range(10)] if y_ > 0 else None
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); q = T.mesh_obj("bstar", bm, sf("sh_star", "#ffd21f", gloss=.6), "noline", smooth=False); A(STAR, q, .014)

# heads of the audience
SK = soft("sh_skin", "#e4e2ff", shade=(.6, .58, .84), lo=0., hi=1.2); HD = []
for i, (x, y, c, k) in enumerate(((-1.02, -2.25, "#5a3420", 1), (-.50, -2.05, "#c8752e", .92), (.02, -2.30, "#2b2430", 1), (.55, -2.08, "#ffcf5a", .95), (1.08, -2.28, "#7a3f8f", 1))):
    e = _em(f"au{i}"); e.location = (x, y, -.34); e.scale = (k,) * 3; A(e, T.ell(f"auh{i}", (.215, .20, .205), (0, 0, .30), SK, c="noline", seg=32, rings=20), .012); A(e, T.ell(f"aub{i}", (.17, .13, .30), (0, .02, -.14), soft("sh_b" + c[1:], ("#e8453f", "#2fa39a", "#ffb52e", "#4a63d8", "#3fae5a")[i], shade=(.6, .56, .8), lo=0., hi=1.2), c="noline", seg=24, rings=14), .011); h = T.ell(f"auc{i}", (.230, .218, .215), (0, -.022, .330), soft("sh_h" + c[1:], c, shade=(.6, .56, .8), lo=0., hi=1.2), c="noline", seg=32, rings=20); A(e, h, .011); HD.append(e)
finish_uv()
GY = Guy("gy", .30, ("tv",)); ST = stars(14); GSH = shade("gsh", .27, .19, (0, 0, .034), .40); TVF, STF = 787, 800; ZT_ = ZC + HH / 2 + .17
CONF = [];
for i in range(60): c = ("#ff4f5f", "#ffd23f", "#2fa0ff", "#3fd06a", "#ff8ad0", "#ffffff")[i % 6]; o = box(f"cf{i}", .060, .010, .042, (0, 0, 0), T.flat("cf" + c[1:], c)); _hull(o, .006, taper=0); o.visible_shadow = False; CONF.append(o)
def anim(f):
    w = math.sin(f * .33); [show(o, 0) for o in ST]; [lit(b_, (i + f // 4) % 3 != 0) for i, b_ in enumerate(BU)]
    # he strolls on, bows; the frame drops round him; the star lands on top
    d = 1.02 * eo(clamp((f - 740) / 33), 1.2); X = -1.02 + d; wk = 1 - ss((f - 767) / 6); hit = bump(f, TVF + 1, 4); hs = bump(f, STF + 1, 4); ta = ss((f - STF - 1) / 5); sq = 1 - .10 * hit - .10 * hs + .06 * bump(f, STF + 7, 4); wv = ss((f - 768) / 5) * (1 - ss((f - 782) / 4)); lk = bump(f, 793, 7); ex = "smug" if f < 768 else "dl_wink" if f < 783 else "pt_ooh" if f < 799 else "grin"
    aL = V((.44, -.06, .86 + .07 * math.sin(f * .7) * wv)) if wv > 0 else V((.42, -.06, .42)); aL = V((.42, -.08, .40)).lerp(V((.45, -.06, .88 + .06 * math.sin(f * .7))), wv).lerp(V((.45, -.10, .96)), ta); aR = V((-.42, -.08, .40)).lerp(V((-.45, -.10, .96)), ta)
    if wk > .02 and f < 773: GY.walk(f, X, -.10, lerp(8, 50, wk), d, wk, ex=ex, sq=sq, body="tv")
    else: GY.pose(f, X, -.10, 0, ex, aL=tuple(aL), aR=tuple(aR), sq=sq, nod=-.16 * lk, tilt=.07 * w * ta + .05 * wv * w, bob=.03 * abs(w) * ta, body="tv")
    GSH.location = (X, -.12, .034)
    fz = 3.4 * (1 - clamp((f - 773) / (TVF - 773)) ** 2) + .05 * abs(math.sin((f - TVF) * .7)) * math.exp(-max(0, f - TVF) / 3) * (f >= TVF); FR.location = (0, .52, max(fz, 0) + .012); wob = math.exp(-max(0, f - TVF) / 6) * math.sin((f - TVF) * 1.1) * (f >= TVF) + .7 * math.exp(-max(0, f - STF) / 5) * math.sin((f - STF) * 1.3) * (f >= STF); [setattr(o, "rotation_euler", (0, s * .62 + .22 * wob, 0)) for s, o in zip((-1, 1), AN)]
    u = clamp((f - 789) / (STF - 789)); zs = lerp(5.4, ZT_ + .36, u * u) if f < STF else ZT_ + .36 + .13 * abs(math.sin((f - STF) * .42)) * math.exp(-(f - STF) / 6); k = 1 + .10 * math.sin(f * .3) * ta; STAR.location = (0, .52 - .20, zs); STAR.rotation_euler = (0, .20 * math.sin(f * .2) * ta + (1 - u) * 4, 0); q_ = 1 - .16 * hs; STAR.scale = (k / q_ ** .5, 1, k * q_); show(STAR, 1) if f < 789 else None
    burst(ST, f, STF, (0, .10, ZT_ + .34), .34, .72, .10, 18)
    for i, (b, p, m) in enumerate(zip(BE, LP, POOL)):
        tg = V((X, -.05, 0)) if i == 0 else V((X * .4 + (.95 if i == 1 else -.95) * (.55 + .45 * math.sin(f * .07 + i)) * (1 - ta) * .8, .35, 0)); v = tg - p; b.location = p; b.rotation_euler = (0, 0, 0); b.rotation_mode = "QUATERNION"; b.rotation_quaternion = v.to_track_quat("-Z", "Y"); b.scale = (2.1 if i == 0 else 1.5, 1, v.length); m.location = (tg.x, tg.y, .022 + .004 * i); m.scale = ((.72, .42, 1) if i == 0 else (.5, .28, 1))
    for i, e in enumerate(HD): e.location.z = -.34 + .06 * abs(math.sin(f * (.16 + .10 * (f > TVF)) + i * 1.3)) + .05 * hit; e.rotation_euler = (0, .07 * math.sin(f * .12 + i), 0)
    for i, o in enumerate(CONF):
        r = random.Random(i); x0, y0 = r.uniform(-1.9, 1.9), r.uniform(.35, 1.5); s = r.uniform(.026, .044); t = f - STF - r.uniform(0, 7); z = 3.9 - s * t - .25; o.location = (x0 + .10 * math.sin(f * .09 + i), y0 + .7 if abs(x0) < .9 else y0, z); o.rotation_euler = (f * .13 + i, f * .09 + i * 2, i); show(o, 1 if t > 0 and z > .05 else 0)
    cams(f, [(747, 0, 792, (-.55, -4.45, 1.0), (-.12, .2, 1.02), 46, (.20, -4.55, 1.05), (0, .2, 1.10), 46, 1.0, 7, lambda: V((X, -.1, .7)), .1), (782, 22, 821, (.28, -4.60, 1.05), (0, .2, 1.18), 46, (.0, -4.0, 1.12), (0, .2, 1.20), 46, -1.0, 7, lambda: V((0, 0, .9)), .1)])
KICKS += [(TVF, .7), (STF, .8)]
if __name__ == "__main__": run2(anim)
