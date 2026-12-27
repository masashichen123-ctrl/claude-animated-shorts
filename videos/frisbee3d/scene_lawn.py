# The flight over the little town and the college lawn. 319-508 "(And it) flew! Soon, college students were tossing pie tins all over the lawn, and they yelled: FRISBIE!"
import os; os.environ["BLIGHT"] = "day"
from fkit import *; from fkit import _em, _hull, _cyl, _add
# ---------------- set: hills, sky, town, lawn
skypic("lw_sky", ("#1f78e2", "#46a0f4", "#9ad6fc", "#eaf8ff"), ((.40, .66, .7), (.55, .60, .9), (.66, .68, .7), (.30, .58, .6), (.50, .40, .6), (.62, .34, .5), (.37, .30, .5)), w=170, h=86, y=108, z=26)
G1 = ttex("lw_gr", tex("fb_grass", (768, 768), grass)); wbx("gr", 90, 130, .1, (0, 48, -.05), G1, 1.7)
for i, (x, y, rx, h, c) in enumerate(((-20, 84, 22, 8.5, 1), (18, 88, 26, 10, 3), (0, 80, 18, 6, 0), (38, 80, 18, 8, 2), (-42, 80, 20, 8.6, 4))): hillsolid(f"hl{i}", x, y, rx, 7, h, LEAFG[c])
ROAD = tn("lw_rd", "#ffdf9e"); hb("road", 2.1, 26, .06, (0, 17.5, .0), ROAD, .012, .02); hb("road2", 16, 1.7, .05, (0, 11.5, .0), ROAD, .012, .02)
WIN, WFR, DOOR = tn("lw_win", "#8fd4f8"), tn("lw_wfr", "#fff6e2"), tn("lw_dr", "#c8453a")
def house(name, x, y, w, d, h, rh, col, roof, door=0., side=1, ch=True):
    """little house, gable to the left and right, front to -y; painted windows sit well in front of the wall"""
    m, r = mt("h" + col[1:], col), mt("r" + roof[1:], roof); hb(name, w, d, h + .1, (x, y, h / 2 - .05), m, .02, .022)
    H(xprism(name + "g", [(y - d / 2, h - .02), (y, h + rh), (y + d / 2, h - .02)], x - w / 2 + .03, x + w / 2 - .03, m), .012)
    for s in (-1, 1):
        L = math.hypot(d / 2 + .18, rh * (1 + .36 / d)); a = math.atan2(rh, d / 2); hb(f"{name}r{s}", w + .36, L, .12, (x, y + s * (d / 4 + .09), h + rh / 2 - .5 * rh * .36 / d + .05), r, .02, .022, rot=(-s * a, 0, 0))
    n = max(2, int(w / 1.0))
    for i in range(n):
        wx = x - w / 2 + w * (i + .5) / n
        if i == int(door * n): hb(f"{name}d", .46, .14, .95, (wx, y - d / 2 - .02, .45), DOOR, .015, .014); continue
        hb(f"{name}w{i}", .56, .14, .66, (wx, y - d / 2 - .01, h * .52), WFR, .012, .012); hb(f"{name}v{i}", .42, .06, .52, (wx, y - d / 2 - .10, h * .52), WIN, .008, .010); hb(f"{name}b{i}", .035, .03, .52, (wx, y - d / 2 - .14, h * .52), WFR, 0, 0)
    if ch: hb(name + "c", .34, .34, 1.0, (x + side * w * .28, y + d * .16, h + rh * .9), mt("lw_ch", "#c8543c"), .015, .018); return V((x + side * w * .28, y + d * .16, h + rh * .9 + .5))
CH = [house("h0", -2.9, 8.6, 3.2, 2.6, 2.1, 1.25, "#ffd98a", "#e2553d", .4), house("h1", 3.1, 9.8, 3.4, 2.6, 2.3, 1.2, "#9fdcd0", "#3f6fc0", .7, -1), house("h2", -3.2, 14.4, 3.4, 2.7, 2.3, 1.3, "#ff9f8a", "#7a4aa8", .2), house("h3", 3.3, 16.0, 3.3, 2.7, 2.0, 1.3, "#ffe6b0", "#d8743a", .5), house("h4", -3.4, 20.6, 3.4, 2.7, 2.2, 1.2, "#a8d86a", "#c8453a", .6, -1), house("h5", 3.4, 22.2, 3.4, 2.7, 2.3, 1.3, "#f7a8c4", "#2f8f86", .2, -1), house("h6", -8.2, 11.5, 3.4, 2.7, 2.2, 1.3, "#f4c65a", "#5a6fc8", .5), house("h7", 8.6, 13.5, 3.4, 2.7, 2.2, 1.3, "#e89a6a", "#4a9a5a", .5), house("h8", -8.6, 19, 3.4, 2.7, 2.2, 1.3, "#9fc8ee", "#e2553d", .5), house("h9", 9.0, 21, 3.4, 2.7, 2.2, 1.3, "#ffd98a", "#7a4aa8", .5)]
for i, (x, y, s) in enumerate(((-2.0, 4.2, 1.2), (2.4, 5.0, 1.25), (-4.6, 5.6, 1.4), (5.0, 6.4, 1.4), (-5.8, 9.0, 1.2), (5.9, 11.2, 1.2), (-5.9, 16.5, 1.3), (6.0, 18.6, 1.3), (-5.6, 24.6, 1.4), (5.8, 25.6, 1.4), (-3.0, 27.5, 1.3), (3.2, 28.2, 1.3), (-7.5, 31, 1.5), (7.2, 32, 1.5), (-5.2, 45.5, 1.5), (5.2, 46.0, 1.5), (-6.6, 40, 1.5), (6.6, 41, 1.5), (-11, 47, 1.7), (11, 47, 1.7), (-10, 27, 1.6), (10.5, 29, 1.6))): tree(f"tr{i}", x, y, s, i + 1)
for i, (x, y, s, c) in enumerate(((-1.55, 7.0, .8, "#ff7fa8"), (1.55, 8.1, .8, "#ffffff"), (-1.6, 12.8, .8, "#ffd23f"), (1.6, 14.4, .8, "#ff7fa8"), (-1.75, 19.0, .8, "#ffffff"), (1.75, 20.6, .8, "#ffd23f"), (-3.6, 47.2, 1.1, "#ff7fa8"), (-2.3, 47.6, 1., "#ffffff"), (2.3, 47.6, 1., "#ff7fa8"), (3.6, 47.2, 1.1, "#ffd23f"), (-4.4, 38.0, 1.1, "#ff7fa8"), (4.4, 38.4, 1.1, "#ffffff"))): bush(f"bu{i}", x, y, s, i + 1, c)
SMK = [Steam(f"sk{i}", 4) for i in range(4)]
# a delivery truck of the pie bakery, a pie on its side for a sign
TRK = _em("truck")
def tk_(o): o.parent = TRK; return o
RD_, CRMT = mt("lw_trr", "#e2553d", gloss=.3), mt("lw_trc", "#fff0d0"); hb("tk0", 1.0, 1.75, 1.05, (0, 0, .92), CRMT, .03, .016, TRK); hb("tk1", .96, .85, .62, (0, 1.24, .68), RD_, .05, .016, TRK); hb("tk2", .90, .62, .50, (0, 1.10, 1.16), RD_, .05, .016, TRK); hb("tk3", 1.06, 2.75, .10, (0, .35, .38), mt("lw_trk", "#4a4a6e"), .02, .014, TRK); hb("tk4", 1.08, 1.83, .10, (0, 0, 1.48), RD_, .03, .014, TRK)
for i, (x, y) in enumerate(((-.50, -.45), (.50, -.45), (-.50, 1.25), (.50, 1.25))): q = lathe(f"tw{i}", [(0, -.08), (.22, -.08), (.25, -.05), (.25, .05), (.22, .08), (0, .08)], mt("lw_ty", "#3a3450"), "noline", 28, smooth=True); q.rotation_euler = (0, math.pi / 2, 0); q.location = (x, y, .25); q.parent = TRK; H(q, .012)
q = Disc("tksign", "tin", pie="cherry", k=1.25); q.put((0, -.92, .98), (0, -1, 0)); q.root.parent = TRK
# the college: brick, white columns, clock tower. No name, no crest.
CB = ttex("lw_br", P.brick("fb_brick2", "#d9694a", "#a84e42", 14, 5, seed=9)); CW = tn("lw_cw", "#fff4dc"); CR = mt("lw_cr", "#4a6fc0"); CY = 52.
q = wbx("col", 15, 4, 5.3, (0, CY + 2, 2.6), CB, 2.2); H(q, .05); hb("colc", 15.4, 4.4, .30, (0, CY + 2, 5.3), CW, .03, .046); H(xprism("colr", [(CY - .3, 5.42), (CY + 2, 7.0), (CY + 4.3, 5.42)], -7.7, 7.7, CR), .046)
for i in range(3): hb(f"stp{i}", 5.4 - .3 * i, 2.6 - .4 * i, .20, (0, CY - .7 + .2 * i, .10 + .18 * i), CW, .02, .022)
for i, x in enumerate((-2.0, -.72, .72, 2.0)): lth(f"cl{i}", [(0, 0), (.27, 0), (.27, .10), (.19, .20), (.17, 2.9), (.26, 3.02), (.26, 3.14), (0, 3.14)], CW, (x, CY - 1.0, .50), .037, seg=28)
hb("ent", 5.0, 1.7, .34, (0, CY - .75, 3.78), CW, .02, .040); PD = xprism("ped", [(-2.5, 3.93), (0, 4.95), (2.5, 3.93)], CY - 1.6, CY + .2, CW); PD.rotation_euler = (0, 0, math.pi / 2); H(PD, .040)
hb("dorf", 1.30, .24, 2.35, (0, CY - .06, 1.65), CW, .02, .034); [hb(f"dor{s}", .50, .10, 2.0, (s * .27, CY - .20, 1.52), DOOR, .02, .012) for s in (-1, 1)]
for j, z in enumerate((1.45, 3.75)):
    for x in (-6.6, -5.2, -3.8, 3.8, 5.2, 6.6) + ((-1.9, 1.9) if j == 0 else ()):
        hb(f"cw{j}{x}", .92, .26, 1.45, (x, CY - .06, z), CW, .02, .034); hb(f"cv{j}{x}", .70, .10, 1.22, (x, CY - .21, z), WIN, .01, .014); hb(f"cx{j}{x}", .06, .06, 1.22, (x, CY - .28, z), CW, 0, 0); hb(f"cy{j}{x}", .70, .06, .06, (x, CY - .28, z + .1), CW, 0, 0)
hb("tw", 2.1, 2.1, 4.2, (0, CY + 2, 7.8), CB, .02, .034); T.uv_box(bpy.data.objects["tw"], 2.2); hb("twc", 2.5, 2.5, .26, (0, CY + 2, 9.95), CW, .03, .030); lth("twb", [(0, 0), (.86, 0), (.86, 1.15), (0, 1.15)], CW, (0, CY + 2, 10.0), .028, seg=28); lth("twd", [(1.05, 0), (1.05, .12), (.92, .5), (.60, .95), (.16, 1.25), (.10, 1.7), (0, 1.9)], CR, (0, CY + 2, 11.1), .030, seg=32)
lth("tck", [(0, 0), (.70, 0), (.78, -.06), (.78, -.16), (0, -.16)], CW, (0, CY + .93, 8.75), .022, seg=40, rot=(math.pi / 2, 0, 0)); [tubeobj(f"tch{i}", [V((0, CY + .80, 8.75)), V((L * math.sin(a), CY + .80, 8.75 + L * math.cos(a)))], .045, INKM, 0) for i, (a, L) in enumerate(((1.05, .36), (.0, .54)))]
hb("path", 1.6, 4.4, .05, (0, 48.4, .0), ROAD, .012, .014)
LY = 40.
for i in range(34): r = random.Random(i); x, y = r.uniform(-3.4, 3.4), r.uniform(37.2, 46.5); tuftg(f"tf{i}", x, y, r.uniform(.7, 1.1), ("#4fae44", "#5fc04e")[i % 2])
for i in range(12): r = random.Random(i + 60); flower(f"fw{i}", r.choice((-1, 1)) * r.uniform(1.15, 3.2), r.uniform(37.6, 44.5), ("#ff5f8a", "#ffffff", "#ffd23f")[i % 3], .17)
def plaid(d, S):
    d.rectangle((0, 0, *S), fill="#fff4e0"); n = 8; w = S[0] / n
    for i in range(n):
        for j in range(n):
            c = ("#fff4e0", "#f08a7a", "#e2453d")[(i % 2) + (j % 2)]; d.rectangle((i * w, j * w, (i + 1) * w, (j + 1) * w), fill=c)
BLK = wbx("blk", 1.25, .86, .05, (.42, 37.62, .0), ttex("lw_pl", tex("fb_plaid", (512, 512), plaid)), 1.0); BLK.rotation_euler = (0, 0, .12); H(BLK, .008)
q = Disc("pcp", "tin", pie="cherry"); q.put((.30, 37.62, .085), (0, 0, 1), .4); [hb(f"pb{i}", .26, .19, .045, (.80, 37.72, .048 + .045 * i), mt("lw_pb" + c[1:], c), .006, .006, rot=(0, 0, .3 + .35 * i)) for i, c in enumerate(("#2f6fd8", "#ffc23a", "#2f9d5a"))]
finish_uv()
# ---------------- cast: who stands where, and which tin goes from whom to whom (fr -> to, let go, caught, height of the arc)
ST = [student(i) for i in range(6)]; PR = professor(); A_, B_, C_, E_, D_, F_ = 0, 1, 2, 3, 4, 5
HOME = {A_: (-1.03, 40.75), B_: (1.08, 40.2), C_: (-.72, 42.8), D_: (.74, 43.0), E_: (-.02, 41.3), F_: (.36, 44.6)}
TN = [Disc(f"t{i}", "tin") for i in range(5)]; TR = [Trail(f"tr_{i}") for i in range(5)]
FLY = [(319, (0, 0, 3.0)), (330, (.42, 5.6, 5.0)), (342, (-.30, 15.0, 6.0)), (354, (.25, 26.5, 4.9)), (366, (.62, 35.6, 1.60)), (372, (1.0, 38.0, 1.02)), (377, (1.08, 39.84, .80))]
PLAY = [[(None, B_, 319, 377, 0), (B_, A_, 390, 402, .55), (A_, E_, 411, 425, .3), (E_, D_, 437, 450, .7), (D_, None, 493, 509, 0)],
        [(C_, D_, 383, 396, .75), (D_, C_, 407, 420, .8), (C_, A_, 431, 443, .7), (A_, C_, 454, 466, .7), (C_, None, 478, 502, 0)],
        [(F_, C_, 388, 401, .8), (C_, F_, 409, 422, .8), (F_, B_, 430, 443, .9), (B_, F_, 456, 469, .9), (F_, None, 484, 506, 0)]]
OWN = [None, C_, F_]; HIT = 487
EY1 = 38.35; EP = [(437, HOME[E_]), (446, HOME[E_]), (474, (-.32, EY1))]
def place(c, f):
    """ground place of a student and how much of a stride he is in"""
    x, y = HOME[c]
    if c == E_:
        u = ss((f - 448) / 26); return lerp(x, -.32, u), lerp(y, EY1, u), pulse(f, 448, 474, 4) if 447 < f < 475 else 0
    return x, y, 0
def jump(c, f):
    if c == E_ and 417 < f < 434: u = (f - 417) / 17; return .62 * 4 * u * (1 - u)
    r = {A_: ((377, 9), (468, 10)), B_: ((402, 9), (478, 11)), C_: ((377, 10),), D_: ((377, 10), (458, 9), (470, 9)), F_: ((374, 10), (448, 9)), E_: ((377, 9), (388, 9))}[c]
    for t, L in r:
        if t < f < t + L: u = (f - t) / L; return .22 * 4 * u * (1 - u)
    return 0
def chest(c, f): x, y, _ = place(c, f); return V((x, y - .36, .80 + jump(c, f)))
CAPX = lambda f: lerp(2.35, .46, clamp((f - 438) / 50) if f < 488 else 1.) - .0 * f; PY_ = 39.05
def seg(k, s, t):
    a, b, t0, t1, h = PLAY[k][s]; u = clamp((t - t0) / (t1 - t0))
    if k == 0 and s == 0: return path(t, FLY)
    if b is None:
        q0 = side(a, t0, (0, 30, 0)); M = GPOS(t1)
        if k == 0: u = clamp((t - t0) / 13.5); q1 = V((M[0], M[1], M[2])) + (V(M[3:6]) - V(M[:3])).normalized() * .30; return q0.lerp(q1, u ** 1.25) + V((.35 * math.sin(math.pi * u), 0, .55 * math.sin(math.pi * u) * (1 - u) ** .4))
        if k == 1: K2 = [(t0, q0), (HIT, (.46, PY_ - .02, 1.43)), (496, (1.6, 38.2, 2.1)), (t1, (3.4, 37.2, 2.8))]; return path(t, K2)
        return q0.lerp(V((3.6, 41.0, 3.2)), u) + V((0, 0, .6 * math.sin(math.pi * u)))
    p, q = side(a, t0, chest(b, t1)), chest(b, t1); return p.lerp(q, u) + V((0, 0, 4 * h * u * (1 - u)))
def side(c, f, to): x, y, _ = place(c, f); s = 1 if to[0] > x else -1; return V((x + s * .40, y - .30, .98 + jump(c, f)))
GPOS = lambda f: gpos(f, KN)
KN = [(319, (-.18, -2.45, 2.68), (.04, 1.0, 2.98), 48), (330, (.05, 1.7, 5.05), (.25, 6.5, 4.75), 49), (342, (.10, 10.6, 7.1), (-.05, 16.5, 5.45), 51), (354, (.05, 21.8, 6.3), (.15, 29.0, 4.15), 50), (366, (.02, 30.4, 3.3), (.18, 37.0, 1.95), 49), (378, (-.10, 33.4, 1.75), (.05, 40.0, 1.22), 48), (398, (-.26, 34.45, 1.55), (-.06, 40.4, 1.22), 48), (424, (.16, 34.95, 1.42), (.02, 40.8, 1.30), 48), (448, (.08, 35.1, 1.38), (.02, 40.0, 1.17), 48), (474, (.02, 35.28, 1.36), (.03, 39.0, 1.16), 48), (496, (.03, 35.46, 1.36), (.05, 39.0, 1.17), 48), (509, (.04, 35.58, 1.36), (.05, 39.0, 1.18), 48)]
YAW = lambda c, f, to: clamp(math.atan2(to[0] - place(c, f)[0], -(to[1] - place(c, f)[1]) + .6), -1.05, 1.05)
BIRD = _em("bird"); q = T.ell("bdb", (.16, .24, .15), (0, 0, 0), mt("bdy", "#3f6fd8"), c="noline", seg=28, rings=18); A(BIRD, q, .010); q = T.ell("bdh", (.12, .12, .115), (0, .22, .09), mt("bdy", "#3f6fd8"), c="noline", seg=24, rings=16); A(BIRD, q, .009); q = T.ell("bdt", (.055, .16, .02), (0, -.28, .03), mt("bdy", "#3f6fd8"), c="noline", seg=16, rings=10); A(BIRD, q, .008); BW = []
for s in (-1, 1):
    e = _em(f"bw{s}"); e.parent = BIRD; e.location = (s * .11, .02, .05); q = T.ell(f"bwm{s}", (.21, .12, .022), (s * .19, -.02, 0), mt("bdw", "#6fa8ff"), c="noline", seg=20, rings=12); q.parent = e; H(q, .009); BW.append(e)
for s in (-1, 1): q = T.ell(f"bey{s}", (.036, .03, .042), (s * .085, .155, .15), flatm("bdey", "#ffffff"), c="noline", seg=16, rings=12); A(BIRD, q, .006); q = T.ell(f"bep{s}", (.016,) * 3, (s * .105, .133, .152), INKM, c="noline", seg=12, rings=8); q.parent = BIRD
BOOK = _em("book"); hb("bk0", .30, .035, .22, (0, 0, 0), mt("lw_bk", "#c8453a"), .006, .006, BOOK); hb("bk1", .27, .03, .19, (0, .022, 0), CW, 0, .004, BOOK)
def anim(f):
    glide(f, KN, .8 * math.sin((f - 319) * .09) * (1 - ss((f - 350) / 20)), 9, (0, 40, 1.)); cp = V(gpos(f, KN)[:3]); far = False
    TRK.location = (.10, 9.0 + .115 * (f - 319), .03); [st.up(f + 9 * i, CH[(0, 1, 3, 4)[i]] + V((0, 0, .1)), 2.0, .8, .13, 50, float(f < 372)) for i, st in enumerate(SMK)]
    # ---- the bird next to the tin
    u = clamp((f - 326) / 26); b = path(f, FLY) + V((lerp(-1.6, -.62, ss(u * 2)) - 3.4 * ss((f - 341) / 9), .15 + .5 * u, .12 + .10 * math.sin(f * .5) + 1.5 * ss((f - 341) / 9))); BIRD.location = b; tagv(BIRD, 326 < f < 351); BIRD.rotation_euler = (.1, .2, -.50 + 1.2 * ss((f - 340) / 5)); [setattr(e, "rotation_euler", (0, -s * (.25 + .75 * math.sin(f * 1.5)), 0)) for e, s in zip(BW, (-1, 1))]
    # ---- tins
    held = {}; hits = {}; pos = {}
    for k in range(3):
        P_ = PLAY[k]; T0 = P_[0][2]; cur = next((s for s, q in enumerate(P_) if q[2] <= f < q[3] and (f > q[2] or q[2] == 319)), None); TR[k].off()
        if cur is not None:
            p = seg(k, cur, f); t0 = P_[cur][2]; up = V((.16 * math.sin(f * .6 + k), -.24 if k or cur else -.22 - .25 * ss((f - 322) / 6) * (1 - ss((f - 362) / 10)), -1)); TN[k].put(p, up, .70 * f); TR[k].draw(f, lambda t, k=k, cur=cur: seg(k, cur, t), 6, .9 * (ss((f - 321) / 5) if t0 == 319 else 1), f0=t0); pos[k] = p; b_ = P_[cur][1]
            if b_ is not None and P_[cur][3] - f < 9: hits[b_] = (k, ss((9 - P_[cur][3] + f) / 6), P_[cur][3])
            if k == 0 and cur == 4: TN[k].put(p, V((0, .0, -1)).lerp(V(cam.matrix_world.to_3x3() @ V((0, 0, -1))), ss((f - 495) / 9)), .4 * f)
            continue
        last = max((s for s, q in enumerate(P_) if q[3] <= f), default=None); c = OWN[k] if last is None else P_[last][1]
        if c is None: show(TN[k].root, 0); continue
        nx = P_[0] if last is None else P_[last + 1]; to = chest(nx[1], nx[3]) if nx[1] is not None else V((0, 30, 1)); g = ss((f - nx[2] + 4) / 4); wd = pulse(f, nx[2] - 8, nx[2] - 3, 3); s_ = 1 if to[0] > place(c, f)[0] else -1
        p = mix(chest(c, f) + V((-s_ * .20 * wd, 0, -.03 * wd)), side(c, f, to), g); TN[k].put(p, V((0, -.25, -1)), .70 * nx[2] * 0 + .7 * (P_[last][3] if last is not None else 0)); held[c] = (k, p, g, s_, to, wd); pos[k] = p
    for k, (t0, a, b, h) in ((3, (396, (-3.6, 44.6, 2.2), (4.2, 45.4, 2.6), .8)), (4, (428, (4.2, 44.0, 2.4), (-4.4, 45.2, 2.8), .9))):
        fn = lambda t: V(a).lerp(V(b), clamp((t - t0) / 26)) + V((0, 0, 4 * h * clamp((t - t0) / 26) * (1 - clamp((t - t0) / 26)))); TR[k].off()
        if t0 < f < t0 + 26: TN[k].put(fn(f), (0, -.3, -1), .7 * f); TR[k].draw(f, fn, 6, .9, f0=t0)
        else: show(TN[k].root, 0)
    # ---- students
    near = min(pos, key=lambda k: (pos[k] - V((0, 38, 1))).length)
    for c, a in enumerate(ST):
        tagv(a.ch.root, not far)
        if far: continue
        x, y, m = place(c, f); z = jump(c, f); th = next((q for q in PLAY for q in q if q[0] == c and q[2] <= f < q[2] + 10), None); w = math.sin(f * .31 + c * 1.7)
        tgt = held[c][4] if c in held else (seg(hits[c][0], next(s for s, q in enumerate(PLAY[hits[c][0]]) if q[1] == c and q[3] == hits[c][2]), f) if c in hits else V((0, 36, 1)))
        yw = .55 * YAW(c, f, tgt) * (held[c][2] * .9 + .1 if c in held else hits[c][1] if c in hits else 0); yw += .18 * w * (c not in held)
        if c == E_: yw = lerp(yw, .16, ss((f - 470) / 8))
        a.at(x, y, D2(math.degrees(yw)), z); A0 = {}
        lo = [wpt(a, (sx * .185, -.08, .57 + .02 * w)) for sx in (1, -1)]; hi = [wpt(a, (sx * .34, -.16, 1.14 + .04 * math.sin(f * .55 + sx))) for sx in (1, -1)]; hp = clamp(z * 6); ha = [mix(l, h, hp) for l, h in zip(lo, hi)]
        if c in hits: q = hits[c]; ct = chest(c, f); ha = [mix(h, ct + V((sx * .25, 0, .06)), q[1]) for h, sx in zip(ha, (1, -1))]
        if c in held:
            k, p, g, s_, to, wd = held[c]; i0 = 0 if s_ > 0 else 1; ha = [p + V((sx * .238, 0, .010)) for sx in (1, -1)]; ha[1 - i0] = mix(ha[1 - i0], lo[1 - i0], ss(g * 1.6)); ha[i0] = mix(ha[i0], p + V((-s_ * .238, 0, .010)), ss(g * 1.4) if False else 0) if g < .05 else mix(ha[i0], p + V((-s_ * .20, -.10, -.02)), min(1, g * 1.5))
        if th: u = ss((f - th[2]) / 9); s_ = 1 if (chest(th[1], th[3])[0] if th[1] is not None else 0) > x else -1; i0 = 0 if s_ > 0 else 1; ha[i0] = mix(V((x + s_ * .34, y - .38, 1.02 + z)), ha[i0], u) if c not in hits else ha[i0]
        foc = pos[hits[c][0]] if c in hits else pos[next(k for k in range(3) for q in PLAY[k] if q is th)] if th else pos.get(near, V((0, 36, 1.2))) if c not in held else held[c][4]
        hy, hn = look_at(a, foc); hy = clamp(hy, -.55, .55); hn = clamp(hn, -.3, .25) * .7; sh = 0
        ex = pick((f * 1 + c * 23) % 96, (0, "happy"), (26, "dl_joy"), (50, "laugh"), (72, "tn_glad")); ex = "ck_awe" if c in hits else "grin" if c in held and held[c][5] > .3 else ex
        if f >= 455: sh = pulse(f, 482, 499, 3); ex = "pt_scream" if 484 <= f < 499 and c in (E_, A_, C_) else ex
        if c == E_ and f > 440:
            cu = ss((f - 474) / 7) * (1 - ss((f - 499) / 6)); ha = [mix(h, wpt(a, (sx * .165, -.385, 1.03 + .012 * math.sin(f * 1.9))), cu) for h, sx in zip(ha, (1, -1))]; hy, hn = lerp(hy, -.02, ss((f - 466) / 8)), lerp(hn, -.10 * sh + .05, ss((f - 466) / 8)); ex = "pt_ooh" if 477 <= f < 484 else "pt_scream" if 484 <= f < 499 else "happy" if f >= 499 else ex
        sq = 1 + .05 * bump(f, 484, 6) * (c == E_) - .05 * pulse(f, 477, 482, 3) * (c == E_)
        if m > 0: walk(a, f, x, y, a.yaw, 2.68 * ss((f - 448) / 26), m, st=.30, expr=ex, armL=ha[0], armR=ha[1], head_yaw=hy, head_nod=hn)
        else: a.pose(f, ex, armL=ha[0], armR=ha[1], head_yaw=hy, head_nod=hn, head_tilt=.05 * w, squash=sq, lean=.03 + .05 * sh * (c == E_), nb=f > 400)
    # ---- the professor reads and walks; a tin takes his hat along
    tagv(PR.ch.root, f > 425); tagv(PR.hat, f > 425); tagv(BOOK, f > 425); QT = bpy.data.objects['pr_q']; [tagv(o, f >= HIT) for o in (QT, *QT.children_recursive)]
    if f > 425:
        x = CAPX(min(f, 488)); m = 1 - ss((f - 484) / 4); PR.at(x, PY_, lerp(-.95, -.12, ss((f - 484) / 6))); bk = wpt(PR, (0, -.36, .80)); a, b = look_at(PR, seg(1, 4, f)) if f >= HIT else (0, .30); lk = ss((f - HIT - 4) / 6); tp = ss((f - 497) / 5)
        walk(PR, f, x, PY_, PR.yaw, CAPX(438) - x, m, st=.16, expr="smile" if f < HIT + 1 else "shock" if f < 500 else "pt_huh", armL=bk + V((.13, .02, -.02)), armR=mix(bk + V((-.13, .02, -.02)), wpt(PR, (-.12, -.10, 1.40)), tp), head_yaw=lerp(0, clamp(a, -.6, .6), lk), head_nod=lerp(.24, -.10, lk), squash=1 - .08 * bump(f, HIT, 6)); BOOK.location = bk; BOOK.rotation_euler = (-.55, 0, PR.yaw)
        if f < HIT: worn(PR.hat, PR)
        else:
            q = seg(1, 4, f); d0 = seg(1, 4, HIT); PR.hat.rotation_quaternion = Euler((.2 * math.sin(f), .15, .55 * (f - HIT))).to_quaternion(); PR.hat.scale = (1,) * 3; PR.hat.location = q + V((0, 0, .035 - RZ * .50 + .02))
KICKS += [(325, .5), (484, .6), (HIT, .4)]
if __name__ == "__main__": run2(anim)
