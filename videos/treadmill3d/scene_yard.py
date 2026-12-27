# scene_yard.py: frames 81-236 of "treadmill": the prison yard of 1818. Eight men sit in a row and yawn, the engineer has his idea and unrolls the plan
import os; os.environ["BLIGHT"] = "yard"
from tmkit import *
from tmkit import _em, _hull, _cyl, _solid
yardset(); XS = [-2.31 + .66 * i for i in range(8)]; BY, BZ = 3.05, .50
# the long bench in front of the wall
ib("bench", 5.9, .44, .09, (0, BY, BZ - .045), WOODL, .02, .012); [ib(f"bl{x}", .12, .36, .46, (x, BY, .20), WOODK, .015, .010) for x in (-2.6, -.9, .9, 2.6)]
# things of the yard: sign with the year, pump, barrels, flower tubs, washing line with stripy shirts
def sign(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#ffe9a8"); d.rectangle((14, 14, w - 14, h - 14), outline="#e0a040", width=12); word(d, S, "1818", "#c83a3a", .70)
SG = _em("sg"); SG.location = (0, YW - .11, 2.55); A(SG, box("sgb", 1.62, .10, .82, (0, .045, 0), WOODK, .03), .014); picture("sgp", tex("tm_1818", (1000, 470), sign), 1.46, .66, (0, -.024, 0), SG); [A(SG, tubes(f"sgr{x}", [[V((x, .03, .36)), V((x, .03, .78))]], .022, IRONB, 0, None, 10), .008) for x in (-.6, .6)]
for i, (x, y, k) in enumerate(((3.75, 3.6, 1.), (4.45, 3.35, .9), (-3.9, 3.7, 1.))):
    lath(f"ba{i}", [(0, 0), (.27 * k, 0), (.34 * k, .30 * k), (.34 * k, .46 * k), (.27 * k, .76 * k), (0, .76 * k)], WOODK, (x, y, 0), .013, None, 32); [A(None, torus(f"bh{i}{z}", (.332 if z == .52 else .325) * k, .018 * k, (x, y, z * k), (0, 0, 0), IRONB, c="noline", seg=36, rs=8), .006) for z in (.24, .52)]
pot("p0", (-4.6, 3.3, 0), 2.1, "#ff7a4a"); pot("p1", (3.2, 3.95, 0), 1.9, "#8a5cf0"); pot("p2", (5.3, 2.9, 0), 2.1, "#22b0a0")
# ---------------------------------------------------------------- people
M = [prisoner(i) for i in range(8)]; EN = engineer_(); GU = guard_(); PLN = plan_tex(); SH = Sheet("plan", PLN, .86, 1.53, 10, 26); ROLL = tubes("roll", [[V((-.46, 0, 0)), V((.46, 0, 0))]], .034, m_("rollp", "#fff0cc"), .009, None, 16); IDEA = starset(8, "id", "#ffd83a"); FL = [] ; CV = Card("cv", PLN); finish_uv()
STV = [V((1.15 + .0, -0.6, 0)), V((.42, -1.15, 0))]; GO = Go([(3.7, .15), (2.2, -.35), (1.0, -.62)], 104, 143, st=.34); FEET = V((1.0, -.62, 0)); IDEA_ = 139; T0 = 190; T1 = 201
def yawn(f, i):
    """a yawn that goes along the row: returns 0..1"""
    out = 0
    for t0 in (76, 162): t = f - t0 - 5.0 * i; out = max(out, ss(t / 7) * (1 - ss((t - 17) / 7)))
    return out
def sit(a, f, i, x):
    y = yawn(f, i); s = math.sin(f * .05 + i * 1.9); fall = 0
    lean = .10 - .22 * y; e = "tm_yawn" if y > .45 else ("bored", "neutral", "bored", "skeptical", "bored", "confused", "bored", "neutral")[i]; look = 0
    if 199 <= f: e = ("confused", "gr_awe", "worried", "confused", "gr_awe", "shock", "worried", "confused")[i] if f > 199 + i else e
    hand = ss((y - .2) / .5) if i % 2 else 0.; sc_ = a.ch.scale; z = BZ + .10 - .60 * sc_; a.at(x, BY - .04, 0, z); hz = (BZ + .06 - z) / sc_
    st = ss((y - .1) / .8) if i % 2 == 0 else 0.; L0, R0 = V((.13, -.20, hz + .02)), V((-.13, -.20, hz + .02)); up = 1.02
    L_ = L0.lerp(V((.26, .02, up + .24)), st); R_ = R0.lerp(V((-.26, .02, up + .24)), st).lerp(V((-.10, -.29, 1.02)), hand)
    sw = .035 * math.sin(f * .13 + i * 2.3) * (i % 3 == 0); fz = -z / sc_
    a.pose(f, e, armL=tuple(L_), armR=tuple(R_), legs=((.09, -.30 - sw, fz + max(0, sw) * .3), (-.09, -.30 + sw, fz + max(0, -sw) * .3)), lean=lean, bob=.012 * s, head_nod=-14 * y + 5 * (1 - y), head_tilt=5 * s * (1 - y) + (14 if i == 4 and y < .3 else 0) * 1., head_yaw=(18 if f > 146 else 0) * 0 + 14 * ss((f - 200) / 8) * (1 if x < .6 else -1), look=0)
def anim(f):
    reset(IDEA)
    for i, (a, x) in enumerate(zip(M, XS)): sit(a, f, i, x)
    # bored guard leaning beside his little hut
    GU.at(-3.35, 2.2, 24); q = yawn(f, 3); GU.pose(f, "tm_yawn" if q > .45 else "bored", armL=(.14, -.19, .66), armR=(-.14, -.19, .64), head_nod=-10 * q + 4, head_tilt=4 * math.sin(f * .06), bob=.006 * math.sin(f * .1))
    # engineer
    ex = between(f, IDEA_, 168, 6); un = eo(clamp((f - T0) / (T1 - T0)), 2.2); hold = ss((f - 178) / 10); e = "neutral" if f < 118 else "rm_puzzle" if f < IDEA_ - 1 else "gr_awe" if f < 168 else "ip_sly" if f < T0 else "grin"
    if f < 144: GO.go(EN, f, -70, 6, 9, expr=e, armR=(-.24, -.18, .66), head_yaw=lerp(-10, 48, between(f, 112, 134, 6)), head_tilt=6 * math.sin(f * .12))
    PC = V((1.0, -1.02, 1.03)); hl, hr = V((1.0 + .335, -.99, 1.050)), V((1.0 - .335, -.99, 1.050))
    if f >= 144:
        j = math.sin(math.pi * clamp((f - IDEA_ - 5) / 8)) * 0; aL = V((1.20, -.66, .50)).lerp(V((1.36, -.70, 1.22)), ex).lerp(V((1.0 + .22, -.93, .92)), hold * (1 - ex)); aR = V((.76, -.80, .66)).lerp(V((.56, -.76, 1.12)), ex).lerp(V((1.0 - .22, -.93, .92)), hold * (1 - ex)); aL = aL.lerp(hl, ss((f - T0 + 3) / 9)); aR = aR.lerp(hr, ss((f - T0 + 3) / 9))
        EN.at(1.0, -.62, lerp(6, 0, ss((f - 170) / 10))); EN.pose(f, e, armL=aL, armR=aR, legs=((.085, 0, 0), (-.085, 0, 0)), bob=.035 * spr((f - IDEA_) / 26, 5, 12) * ex + .012 * math.sin(f * .2), head_yaw=lerp(0, -20, ss((f - 170) / 8)) * (1 - ss((f - 186) / 6)), head_tilt=5 * math.sin(f * .1), head_nod=0)
    for i, o in enumerate(IDEA):          # sparks in a half ring over his hat
        u = (f - IDEA_ - i % 2 * 2) / 20; an = math.pi * (i + .5) / 8; q = .42 + .34 * eo(max(0, u), 2)
        if 0 < u < 1: o.location = (1.0 + q * math.cos(an), -.60, 1.62 + q * math.sin(an)); show(o, .10 * math.sin(math.pi * u)); o.rotation_euler = (0, u + i, 0)
    # plan: comes rolled up from inside his coat pocket, then falls open downwards
    grow = ss((f - 168) / 10)
    vis = f >= 146; w_ = .43; Z0 = 0.
    L_ = lerp(.03, 1.0, un) * .92; wob = .018 * math.exp(-max(0, f - T1) / 7) * math.sin((f - T1) * .9) if f > T1 else 0; up_ = 1 - hold; yaw = 0.
    if f < 144: bpy.context.view_layer.update(); c = EN.ch.root.matrix_world @ V((-.24, -.18, .66)); yaw = EN.ch.root.rotation_euler.z
    else: c = V((aR.x + .22 * hold + .001, aR.y - .025 * hold, aR.z)).lerp(V((1.0, -1.02, 1.045)), ss((f - T0 + 3) / 9))
    ROLL.location = c - V((0, 0, L_ - .03)) if un > 0 else c; ROLL.rotation_euler = (0, D2(78) * up_, yaw); on(ROLL, 1)
    SH.shape(lambda u, v: (c.x + (u - .5) * .82, c.y - .037 - wob * v * v, c.z - v * L_), un > .02)
    K = [(80, (-1.65, 2.18, .74), (-1.65, 3.0, .74), 46), (84, (-1.72, 1.92, .76), (-1.65, 3.0, .78), 46), (100, (-2.5, -1.2, 1.35), (-.75, 2.9, 1.45), 48), (116, (-1.7, -3.7, 1.75), (.15, 1.9, 1.45), 49), (138, (.0, -4.1, 1.70), (.62, .0, 1.24), 47), (152, (.62, -3.55, 1.62), (.85, .0, 1.30), 46), (166, (.12, -3.75, 1.62), (.52, .8, 1.10), 48), (183, (.42, -3.6, 1.52), (.74, .4, 1.06), 48), (200, (.85, -3.5, 1.40), (.98, -.9, .92), 45), (216, (.98, -2.75, 1.08), (1.0, -1.0, .74), 44), (232, (1.0, -1.98, .66), (1.0, -1.0, .60), 44), (237, (1.0, -1.72, .60), (1.0, -1.0, .60), 44)]
    camk(f, K, 7)
run2(anim)
