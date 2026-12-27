# scene_wheel.py: frames 237-517 of "treadmill": eight men on the giant wheel. Step up x 3, six hours a day, the mountain with the goat, dinner out of reach
import os; os.environ["BLIGHT"] = "yard"
from tmkit import *
from tmkit import _em, _hull, _cyl, _solid
WH, HANDS = wheelset(); XM = [-2.03 + .58 * i for i in range(8)]; M = [prisoner(i) for i in range(8)]; EN = engineer_(); GU = guard_(); CV = Card("cv", plan_tex()); CV2 = m_("rope", "#e0b070", shade=(.68, .56, .66))
pot("p0", (-4.4, -2.0, 0), 2.1, "#ff7a4a"); pot("p1", (-4.9, 3.2, 0), 2.1, "#8a5cf0")
for i, (x, y, k) in enumerate(((-4.3, 2.6, 1.), (-4.9, 1.9, .9))): lath(f"ba{i}", [(0, 0), (.27 * k, 0), (.34 * k, .30 * k), (.34 * k, .46 * k), (.27 * k, .76 * k), (0, .76 * k)], WOODK, (x, y, 0), .013, None, 32); [A(None, torus(f"bh{i}{z}", (.332 if z == .52 else .325) * k, .018 * k, (x, y, z * k), (0, 0, 0), IRONB, c="noline", seg=36, rs=8), .006) for z in (.24, .52)]
# ---------------- mountain that grows behind the wall; ledges for the goat
MT = _em("mt"); MY = 9.4; ROCK, SNOW = m_("rock", "#8f86d8", shade=(.60, .54, .80)), m_("snow", "#ffffff", shade=(.74, .78, .96)); R_ = random.Random(5)
def lump(name, prof, mat, seg=40, wob=.10, ol=.03, seed=1.):
    o = lathe(name, prof, mat, "noline", seg, smooth=False)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + wob * (math.sin(a * 5 + seed + v.co.z * 1.7) + .6 * math.sin(a * 9 + seed * 2 - v.co.z * 2.3)); v.co.x *= k; v.co.y *= k
    A(MT, o, ol); return o
lump("mt0", [(0, 7.55), (.42, 7.1), (.95, 6.1), (1.35, 5.3), (1.95, 4.3), (2.5, 3.4), (3.3, 2.2), (4.6, 0), (0, 0)], ROCK); o = lathe("mt1", [(0, 7.72), (.50, 7.18), (1.06, 6.12), (1.22, 5.62), (1.10, 5.62), (0, 6.0)], SNOW, "noline", 48, smooth=False)
for v in o.data.vertices:
    a = math.atan2(v.co.y, v.co.x); k = 1 + .10 * (math.sin(a * 5 + 1 + v.co.z * 1.7) + .6 * math.sin(a * 9 + 2 - v.co.z * 2.3)); v.co.x *= k; v.co.y *= k
    if v.co.z < 5.8: v.co.z += .22 * math.sin(a * 7)
A(MT, o, .03)
_pr = ((7.55, 0), (7.1, .42), (6.1, .95), (5.3, 1.35), (4.3, 1.95), (3.4, 2.5), (2.2, 3.3)); rz = lambda z: float(np.interp(z, [p[0] for p in _pr[::-1]], [p[1] for p in _pr[::-1]]))
LG = [V(((rz(z) + .16) * math.sin(D2(a)), -(rz(z) + .16) * math.cos(D2(a)), z)) for a, z in ((-58, 3.40), (-36, 4.0), (-14, 4.6), (14, 5.15), (46, 5.7), (24, 6.45))] + [V((-.05, -.55, 7.42))]
for i, p in enumerate(LG[:-1]): E_(f"lg{i}", (.52, .42, .20), p - V((0, 0, .17)), ROCK if i < 4 else SNOW, MT, .026)
A(MT, _cyl("fp", .035, 1.5, (.35, -.05, 8.1), WOODD), .014); FLG = Dyn("flag", 26, [(i, i + 1, i + 14, i + 13) for i in range(12)], m_("flagm", "#ff3f4a", shade=(.66, .48, .66))); GT = Goat("goat", 1.75); MT2 = [puffball(f"cl{i}", [(0, 0, 0, .42), (.5, 0, -.08, .30), (-.5, 0, -.06, .32), (.1, -.1, .2, .34)], m_("cloudw", "#ffffff", shade=(.80, .86, .98)), .024, .8, 20) for i in range(2)]
# ---------------- soup on a rope
BW = _em("bw"); lath("bw0", [(0, 0), (.13, 0), (.24, .09), (.27, .17), (.24, .17), (.21, .10), (0, .05)], m_("bowl", "#3fa0f0", gloss=.4), (0, 0, 0), .011, BW, 40); q = _cyl("bw1", .235, .02, (0, 0, .135), m_("soup", "#ff9a2e", shade=(.76, .56, .56), gloss=.3)); q.parent = BW; [E_(f"bv{i}", (.045, .045, .025), (.12 * math.cos(i * 2.2), .12 * math.sin(i * 2.2), .148), (REDK, m_("pea", "#5ac84a"), CREAM)[i % 3], BW, .006) for i in range(5)]
tubes("bwr", [[V((-.262, 0, .155)), V((0, 0, .62))], [V((.262, 0, .155)), V((0, 0, .62))], [V((0, 0, .60)), V((0, 0, 5.))]], .016, CV2, .007, BW, 10); STM = [puffball(f"stm{i}", [(0, 0, 0, .5), (.3, 0, .2, .36), (-.26, 0, .25, .34)], m_("steam", "#ffffff", shade=(.86, .86, .96)), .06, 1., 12) for i in range(5)]; DP = [E_(f"sw{i}", (.026, .02, .038), (0, 0, 0), m_("sweat", "#7ad4ff"), None, .006) for i in range(16)]
finish_uv()
def qf(f):
    if f < 374: return key(f, (290, 0), (298, .5), (306, .54), (331, 1.), (340, 1.), (347, 1.5), (353, 2.), (354, 2.), (362, 2.5), (374, 3.), e=lambda t: t * t * (3 - 2 * t))
    return 3. + (f - 374 + 5 * (math.exp(-(f - 374) / 5) - 1)) / 13.
BASE = ("bored", "neutral", "worried", "skeptical", "angry", "confused", "neutral", "bored"); TIRED = ("tm_pant", "ck_strain", "worried", "tm_pant", "rm_dead", "ck_dizzy", "tn_down", "tm_pant")
def anim(f):
    q = qf(f); WH.turn(q); u = q % 1
    d1 = V((0, .02, 3.42)); din = ss((f - 482) / 10); bz = lerp(8.8, 2.98, eo(clamp((f - 478) / 13), 2.4)) + .05 * damp(f - 491, 6, .5) * (f > 490); bs = .06 * math.sin((f - 486) * .23) * ss((f - 484) / 8)
    BW.location = (bs, .10 - .12 * between(f, 497, 512, 6), bz); BW.rotation_euler = (0, bs * .35, 0); on(BW, f > 440)
    for i, o in enumerate(STM): ph = ((f + i * 6) % 30) / 30; o.location = (BW.location.x + .09 * math.sin(i * 2.5 + ph * 3), .1, bz + .20 + .34 * ph); show(o, .10 * math.sin(math.pi * ph) if f > 440 else 0)
    gx = lambda h: lerp(-6, 0, h)
    for i, (a, x) in enumerate(zip(M, XM)):
        e = BASE[i]
        if f > 300 + i: e = ("ck_strain", "neutral", "pt_huh", "bored", "angry", "worried", "confused", "bored")[i]
        if f > 350 + i: e = "ck_strain" if i % 2 else "pained"
        if f > 392 + i * 2: e = TIRED[i]
        if 449 + i < f < 480: e = ("gr_awe", "shock", "confused", "gr_awe", "shock", "worried", "gr_awe", "bored")[i]
        if f > 484 + abs(i - 3.5): e = ("bs_drool", "bs_want", "bs_drool", "bs_beg", "bs_drool", "bs_want", "bs_drool", "bs_beg")[i]
        d = math.degrees(math.atan2(BW.location.x - x, 1.085 - .1)); hy = d * .8 * din - 34 * between(f, 280, 352, 14)
        if 448 + i < f < 481: hy = (55 if x > 0 else -55) * between(f, 449 + i, 478, 6)          # look round for the goat
        k = {}
        reach = between(f, 494, 512, 5) if i in (2, 5) else 0.
        if reach:
            s_, v0 = ("armL", V((x + .185, RAILY + .012, RAILZ + .04))) if i == 2 else ("armR", V((x - .185, RAILY + .012, RAILZ + .04))); k[s_] = v0.lerp(V((BW.location.x * .4 + (x + (.36 if i == 2 else -.36)), .50, 3.10 + .03 * math.sin(f * .9))), reach); o_ = "armR" if i == 2 else "armL"; k[o_] = V((x + (-.185 if i == 2 else .185), RAILY + .012, RAILZ + .04))
        climb(a, f, x, q, WH, expr=e, head_yaw=hy, head_tilt=(5 * math.sin(math.pi * q + i * .5)), head_nod=(6 if f > 392 and din < .1 else 0) + 8 * between(f, 292, 335, 8), lean=.05 + .05 * reach, **k)
    for i, o in enumerate(DP):          # drops of sweat jump off their heads
        j = i % 8; t = (f + i * 11) % 32 / 20; ok = 392 < f < 492 and t < 1; h = M[j].ch.root.location; on(o, ok)
        if ok: s_ = 1 if i < 8 else -1; o.location = (XM[j] + s_ * (.24 + .16 * t), .98, h.z + 1.25 + .34 * t - .62 * t * t)
    # engineer in front is proud; bored guard yawns
    EN.at(-3.5, -2.0, lerp(150, -48, ss((f - 243) / 10))); EN.pose(f, "grin", armL=(.24, -.10, .98 + .02 * math.sin(f * .3)), armR=(-.17, -.10, .60), bob=.012 * math.sin(f * .3)); GU.at(1.75, -2.9, -16); GU.pose(f, "bored" if f % 120 < 90 else "tm_yawn", armL=(.12, -.19, .70), armR=(-.12, -.19, .68), bob=.006 * math.sin(f * .1))
    # clock hands: six hours in a wink, again and again
    t = max(0, f - 372); h = .8 + (t * t * .004 if t < 16 else 1.024 + (t - 16) * .128); HANDS[1].rotation_euler = (0, h * TAU, 0); HANDS[0].rotation_euler = (0, h * TAU / 12 + 3.3, 0)
    # mountain and goat
    up = spr((f - 436) / 30, 5.2, 8.) if f > 436 else 0; MT.location = (0, MY, lerp(-9.4, -.35, up)); on(MT, f > 430); FL = []; o_ = MT.location
    FP = [(o_.x + .38 + .95 * i / 12, o_.y - .05 + .10 * math.sin(i * .55 - f * .5) * i / 12, o_.z + 8.82 - .52 * j + .03 * math.sin(i * .5 - f * .5)) for j in range(2) for i in range(13)]; FLG.set(FP); hide(FLG.o, f <= 430)
    H0 = 448; HP = 5.4; k = clamp((f - H0) / HP, 0, len(LG) - 1 - 1e-6); i = int(k); w = k - i; a, b = LG[i], LG[i + 1]; w2 = ss(clamp((w - .12) / .76)); p = a.lerp(b, w2); fin = f >= H0 + HP * (len(LG) - 1)
    if fin: p = LG[-1]
    hop = 0 if fin else .42 * math.sin(math.pi * clamp((w - .12) / .76)); yw = 90 if b.x > a.x else -90
    if fin: yw = lerp(-90, -8, ss((f - H0 - HP * 6) / 5))
    elif i == 4: yw = lerp(90, -90, ss(w * 1.6))
    GT.pose(f, o_.x + p.x, o_.y + p.y, o_.z + p.z + hop, yw, "stand", mouth="smile", nod=-.12, wag=1); on(GT.root, 430 < f)
    for i, (o, x) in enumerate(zip(MT2, (-2.9, 2.6))): o.location = (x + .012 * (f - 440), MY - 3.0, o_.z + 5.6 + i * .8); on(o, f > 430)
    K = [(236, (-7.2, -5.9, 3.0), (-.95, .2, 2.25), 48), (252, (-7.1, -5.6, 3.1), (-.95, .2, 2.27), 48), (272, (-6.4, -4.0, 3.6), (-1.2, .5, 2.42), 48), (290, (-5.0, -1.7, 4.1), (-1.5, 1.0, 2.72), 47), (302, (-4.75, -.5, 4.0), (-1.45, 1.05, 2.72), 46), (330, (-4.45, -.75, 3.95), (-1.35, 1.05, 2.75), 45), (346, (-3.6, -1.5, 3.95), (-1.05, 1.05, 3.0), 46), (366, (-1.9, -2.2, 3.95), (-.2, 1.1, 3.12), 47), (392, (.75, -2.5, 3.95), (1.45, 1.2, 3.30), 47), (412, (1.65, -3.1, 4.0), (1.95, 1.4, 3.5), 47), (434, (.9, -5.0, 4.25), (.7, 2.0, 4.0), 48), (452, (.2, -6.5, 4.35), (.0, 3.0, 4.70), 50), (472, (.0, -6.3, 4.35), (.0, 3.0, 4.75), 49), (488, (.0, -4.3, 4.0), (.0, 1.0, 3.55), 47), (503, (.15, -3.6, 3.85), (.05, 1.0, 3.42), 46), (510, (1.5, -3.5, 3.4), (1.75, .5, 3.0), 46), (518, (5.3, -3.6, 2.3), (5.55, 0, 2.2), 46)]
    camk(f, K, 8)
    if f < 252:
        bpy.context.view_layer.update(); Q = cam_quad(.30, cams_fov()); k = f - 237; dr = 1.75 * (clamp((k - 1) / 13) ** 1.9); CV.put(lambda u, v: Q(.5 + (u - .5) * 2.36 + .10 * dr * (v - .5), .5 + (v - .485) * 1.50 + dr, 1.) + V((0, .02 * dr * math.sin(u * 3), 0)))
    else: CV.put(None)
def cams_fov(): return math.degrees(cam.data.angle)
run2(anim)
