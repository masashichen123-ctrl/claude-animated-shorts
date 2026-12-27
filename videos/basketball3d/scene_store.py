# frames 376-543 of basketball3d: the store room. "Two boxes?" the janitor shakes his head, opens the cupboard full of junk and pulls out two peach baskets; peaches roll everywhere
import os; os.environ["BLIGHT"] = "store"
from bkit import *
from bkit import _em
JN, JA = naismith(), janitor(); mo_len(JA, 1.5); C0 = V((.05, .55, 0))       # middle of the cupboard's front edge
def wall(d, S):
    boards(d, 0, 0, *S, 22, ("#a85ab0", "#9c50a6", "#b265ba"), "#5a2a60", 6, 5); k = S[0] / 5.2; Y = lambda z: S[1] - z * k; d.rectangle((0, Y(.9), S[0], S[1]), fill="#7a3a80"); boards(d, 0, Y(.86), S[0], S[1], 22, ("#7a3f92", "#723a8a"), "#4a2050", 6, 6); d.rectangle((0, Y(.96), S[0], Y(.84)), fill="#d88ad0"); [d.line((0, Y(z), S[0], Y(z)), fill="#4a2050", width=6) for z in (.96, .84)]
def flo(d, S): boards(d, 0, 0, *S, 15, ("#c8804a", "#bf7844", "#d08a54"), "#7a4030", 6, 8)
def plane(n, sx, sy, sz, loc, m): o = box(n, sx, sy, sz, loc, m, 0, c="noline"); uvplane(o); return quiet(o)
WM = T.toon("bb_swall", "#ffffff", tex=pic("swall", (2080, 1480), wall), shadow=(.64, .56, .82), ao=False)
box_f = plane("fl", 5.2, 8.6, .1, (0, -2.9, -.05), T.toon("bb_sflo", "#ffffff", tex=pic("sflo", (1500, 2400), flo), shadow=SH)); plane("wb", 5.2, .1, 3.7, (0, 1.45, 1.85), WM); [plane(f"ws{s}", .1, 8.6, 3.7, (s * 2.45, -2.9, 1.85), WM) for s in (-1, 1)]; plane("ce", 5.2, 8.6, .1, (0, -2.9, 3.72), T.toon("bb_sce", "#6a3f8a", shadow=SH, ao=False)); [hb(f"cb{i}", 5.1, .16, .2, (0, .6 - i * 1.5, 3.6), bm_("cbm", "#8a4a5a"), .02, .011) for i in range(4)]
# the cupboard: open box with two shelves, doors on hinges
CW = bm_("cup", "#3fb0a0"); CI = bm_("cupi", "#2a7a7a"); CD = bm_("cupd", "#ffb84a"); W2, D_, H_ = .86, .62, 2.36; cx, cy = C0.x, C0.y
for n, a in (("l", (-1, 0)), ("r", (1, 0))): hb("cs" + n, .07, D_, H_, (cx + a[0] * (W2 + .035), cy + D_ / 2, H_ / 2 + .06), CW, .01, .010)
hb("ct", 2 * W2 + .24, D_ + .10, .10, (cx, cy + D_ / 2 - .02, H_ + .11), CW, .02, .011); hb("cbk", 2 * W2 + .10, .05, H_, (cx, cy + D_ - .0, H_ / 2 + .06), CI, 0, .008); hb("cbo", 2 * W2 + .02, D_ - .04, .10, (cx, cy + D_ / 2 + .02, .10), CI, 0, .008)
SHZ = (.72, 1.52); [hb(f"csh{i}", 2 * W2 + .02, D_ - .12, .05, (cx, cy + D_ / 2 + .05, z - .025), CD, .006, .008) for i, z in enumerate(SHZ)]
DR = []
for s in (-1, 1):
    e = _em(f"dr{s}"); e.location = (cx + s * (W2 + .03), cy - .04, 0); w = W2 + .02; hb(f"dra{s}", w, .055, H_ - .02, (-s * w / 2, 0, H_ / 2 + .07), CW, .010, .010, e); [hb(f"drp{s}{i}", w - .26, .030, h, (-s * w / 2, -.036, z), bm_("cupp", "#62ccb8"), .010, .008, e) for i, (z, h) in enumerate(((.66, .86), (1.72, .92)))]; ell_(f"drk{s}", (.036,) * 3, (-s * (w - .07), -.075, 1.16), bm_("brass", "#ffc23a", gloss=.5), .007, e); DR.append((e, s))
# junk that stays inside: clubs, jars, a globe-like ball; junk that falls out
PIN = lambda n, loc, c: lth(n, [(0, 0), (.05, 0), (.085, .12), (.075, .20), (.035, .32), (.042, .40), (.03, .46), (0, .47)], bm_("pin" + c[1:], c), loc, .009, None, 24)
[PIN(f"pn{i}", (cx + x, cy + .34, SHZ[1]), c) for i, (x, c) in enumerate(((-.74, "#e8453c"), (-.53, "#ffc62e")))]; [lth(f"jar{i}", [(0, 0), (.09, 0), (.10, .03), (.10, .20), (.07, .24), (.075, .28), (0, .28)], bm_(f"jar{i}", c), (cx + x, cy + .30, z), .009, None, 24) for i, (x, z, c) in enumerate(((-.62, .15, "#ff8a5a"), (-.32, .15, "#8ac83c"), (.30, .15, "#b48af0"), (.62, .15, "#ff8a5a")))]
FB = [oldball("fb0"), oldball("fb1")]; BU = _em("bu"); lth("bua", [(0, 0), (.12, 0), (.165, .27), (.18, .27), (.18, .29), (.150, .29), (.108, .02), (0, .02)], bm_("buck", "#5a9af0", gloss=.4), (0, 0, -.14), .010, BU, 30); tubeobj("bub", [V((.17 * math.cos(a), -.10 * math.sin(a) - .02, .13 + .02 * math.sin(a))) for a in (math.pi * i / 10 for i in range(11))], .010, bm_("iron", "#7f8cb0", gloss=.5), .006, BU, 8)
RP = [torus(f"rp{i}", .15, .032, ZERO, ZERO, bm_("rope", "#ffd08a"), c="noline", seg=36, rs=10) for i in range(2)]; [A(None, o, .009) if False else None for o in RP]
from bkit import _hull
[_hull(o, .009, taper=0) for o in RP]
# room things: barrel, broom, lamp, wall hooks
lth("bar", [(0, 0), (.27, 0), (.33, .22), (.345, .42), (.33, .62), (.27, .84), (0, .84)], bm_("bar", "#c87a44"), (-1.95, .85, 0), .014, None, 40); [lth(f"barh{i}", [(r, z), (r + .02, z), (r + .02, z + .055), (r, z + .055)], bm_("iron", "#7f8cb0", gloss=.5), (-1.95, .85, 0), .008, None, 40) for i, (r, z) in enumerate(((.322, .20), (.322, .60)))]
hrod("brm", V((1.55, 1.18, .30)), V((1.72, 1.33, 1.75)), .022, bm_("hnd", "#ffb03a"), .008); lth("brh", [(0, .34), (.05, .34), (.07, .28), (.17, .0), (0, .0)], bm_("brs", "#ffd86a"), (1.545, 1.17, .02), .010, None, 26)
LP = _em("lp"); LP.location = (-1.15, -.2, 3.6); hrod("lpw", V((0, 0, 0)), V((0, 0, -.62)), .012, INKT, 0, LP); lth("lps", [(.03, 0), (.26, -.18), (.26, -.21), (.03, -.05)], bm_("lps", "#e2433a"), (0, 0, -.58), .010, LP, 36); q = ell_("lpb", (.09, .09, .10), (0, 0, -.79), T.flat("bb_bulb", "#fff2b0", 1.1), .006, LP)
def sign(d, S): d.rectangle((0, 0, *S), fill="#fff0c8"); word(d, S, "?", "#e2433a", .8)
BK = [Basket(f"pb{i}") for i in range(2)]; PE = [[peach(f"p{b}_{i}", .088, i) for i in range(9)] for b in range(2)]; SHP = [[shade_(f"s{b}_{i}", .08, .30) for i in range(9)] for b in range(2)]
LOC = [(0, 0, -.10), (.17, .05, -.12), (-.16, .07, -.12), (.05, -.18, -.12), (-.10, -.15, -.13), (.09, .19, -.13), (-.06, .02, .03), (.10, -.03, .04), (.00, .13, .02)]
ST = [ell_(f"df{i}", (.09, .09, .08), ZERO, bm_("dust", "#ffe9cf"), .008) for i in range(8)]
finish_uv()
def ja_path(f):
    x = spl(f, (479, .58), (489, .05), (499, .05), (513, .20)); y = spl(f, (479, -.85), (489, -.42), (494, -.42), (499, -.38), (513, -.80)); yaw = spl(f, (474, -22), (484, -165), (488, -180), (502, -180), (514, -352)); d = spl(f, (479, 0), (489, .72), (500, .74), (513, 1.2)); return x, y, yaw, d
def bask(f, b):
    """rim middle and lean of basket b (0 = left in the cupboard)"""
    s = -1 if b == 0 else 1; P0 = V((cx + s * .40, cy + .345, SHZ[0] + Basket.H + .02)); x, y, yaw, d = ja_path(f); r = Matrix.Rotation(D2(yaw), 3, "Z"); loc_ = V((-s * .53, -.10, lerp(1.10, 1.28, ss((f - 508) / 7)) + .025 * math.sin(f * .5) * ss((f - 516) / 4) + .30 * bump(f, 519, 6))); W1 = V((x, y, 0)) + r @ loc_
    u = ss((f - 499) / 5); P1 = V((cx + s * .52, cy - .62, 1.24)); v = ss((f - 503) / 4); p = P0.lerp(P1, u).lerp(W1, v); tl = .72 * ss((f - 512) / 6) * (1 - ss((f - 527) / 7)); return p, D2(yaw + 180) * v, tl
def bmat(f, b): p, y, t = bask(f, b); return Matrix.LocRotScale(p, (Matrix.Rotation(t, 3, "X") @ Matrix.Rotation(y, 3, "Z")).to_euler(), None)
T0 = [[516, 520, 519, 515, 517, 524, 512, 513, 514], [518, 517, 522, 516, 514, 525, 513, 512, 515]]
LAND = [[(-.42, -1.65), (-.65, -1.35), (-.10, -1.55), (-.35, -1.30), (-.62, -1.9), (-.18, -1.95), (-.50, -1.25), (-.28, -1.75), (-.75, -1.65)], [(.95, -1.35), (1.25, -1.1), (.62, -1.6), (.80, -1.8), (1.10, -1.7), (1.3, -1.45), (.72, -1.35), (1.0, -1.95), (.55, -1.9)]]
def put_peach(f, b, i):
    t = T0[b][i]; M_ = bmat(min(f, t), b); p0 = M_ @ V(LOC[i]); p, d = drop_path(p0, t, LAND[1 - b][i], f, .080, roll=((-.006 if b else .010) + .010 * math.sin(i * 2.1), -.055 - .016 * (i % 4))); o = PE[b][i]
    if f <= t: o.location = p; o.rotation_quaternion = (M_.to_quaternion() @ Euler((.3 * math.sin(i), .4 * math.cos(i * 2), i)).to_quaternion())
    else: q0 = M_.to_quaternion() @ Euler((.3 * math.sin(i), .4 * math.cos(i * 2), i)).to_quaternion(); o.location = p; o.rotation_quaternion = Quaternion((1, .15 * math.sin(i), 0), .13 * min(f - t, 14) + d / .08) @ q0
    s = SHP[b][i]; s.location = (p.x, p.y, .006); k = clamp(1.1 - .5 * p.z, 0, 1) * ss((f - t) / 3); s.scale = (.085 * max(k, .01), .085 * max(k, .01), 1); vis(s, k > .02)
KICKS.extend([(487, .8), (513, .6)])
CAM = [(376, (-.55, -5.7, 1.35), (-.16, -.5, 1.16), 45), (425, (.02, -5.15, 1.32), (-.10, -.5, 1.13), 45), (470, (.18, -4.9, 1.34), (-.06, -.45, 1.15), 45), (492, (.05, -5.3, 1.40), (-.03, .0, 1.18), 47), (513, (-.06, -5.6, 1.25), (.0, -.4, 1.06), 48), (544, (-.10, -5.0, .82), (.0, -.7, .94), 50)]
def anim(f):
    glide(f, CAM, 0, 9)
    # the teacher: draws a box in the air, holds up two fingers, waits
    m = 1 - ss((f - 384) / 6); d = max(0, (390 - f)) * .03; JN.arm = .27; t = clamp((f - 393) / 22, 0, 1); q = ss((f - 390) / 4) * (1 - ss((f - 419) / 6)); sq = lambda u: (V((.10, 0, 1.0)), V((.29, 0, 1.0)), V((.29, 0, .70)), V((.10, 0, .70)))[min(3, int(u * 3.999))]
    a_ = lerp(.0, 1, t); hx_, hz_ = spl(f, (392, (.06, 1.0)), (399, (.30, 1.0)), (406, (.30, .68)), (413, (.06, .68)), (418, (.24, .84)) ) if False else (key(f, (392, .06), (399, .30), (406, .30), (413, .08), (419, .28)), key(f, (392, 1.0), (399, 1.0), (406, .68), (413, .68), (419, .84)))
    hap = ss((f - 508) / 5); sad = ss((f - 462) / 6) * (1 - ss((f - 488) / 5)); al = V((.19, 0, .55)).lerp(V((hx_, -.27, hz_)), q); ar = V((-.19, 0, .55)).lerp(V((-hx_, -.27, hz_)), q); al = al.lerp(V((.12, -.24, .84)), hap); ar = ar.lerp(V((-.29, -.05, 1.30 + .05 * math.sin(f * .7 + 1))), hap); duck = bump(f, 490, 7)
    ar = ar.lerp(V((-.20, -.22, 1.02 + .03 * math.sin(f * .8))), ss((f - 424) / 4) * (1 - ss((f - 436) / 5))); L = look(JN, (.5, -1.5, 1.15), .7); stroll(JN, f, -.80 - .55 * (1 - ss((f - 372) / 18)) - .10 * ss((f - 487) / 6), -.72, 22, d, m, .30, z=hop(f, 512, .10, 10) + hop(f, 524, .08, 10), expr=ex(f, (0, "smile"), (392, "happy"), (421, "bs_want"), (445, "worried"), (464, "tn_down"), (487, "shock"), (499, "pt_huh"), (508, "dl_joy")), armL=tuple(al), armR=tuple(ar), **{**L, "head_nod": L["head_nod"] + .22 * sad}, squash=1 - .08 * sad - .05 * duck, nb=486 < f < 500)
    # the janitor
    x, y, yaw, dd = ja_path(f); JA.arm = .33; mm = ss((f - 479) / 3) * (1 - ss((f - 487) / 3)) + ss((f - 503) / 3) * (1 - ss((f - 511) / 3)); shake = .55 * math.sin((f - 444) * .42) * ss((f - 443) / 4) * (1 - ss((f - 470) / 8)); JA.at(x, y, yaw)
    base = {"L": V((.17, -.12, .70)), "R": V((-.17, -.12, .70))}; H = {}
    for s_, e, sd in (("R", DR[0][0], -1), ("L", DR[1][0], 1)):
        s_ = "L" if sd < 0 else "R"; w = V(JA.W(base[s_])); kn = e.matrix_world @ V((-sd * (W2 - .05), -.10, 1.16)); w = w.lerp(kn, ss((f - 482) / 4) * (1 - ss((f - 492) / 4)))
        b = 0 if sd < 0 else 1; M_ = bmat(f, b); g_ = M_ @ (V((-sd * .20, -.27, .015)) if f < 505 else V((-sd * .20, -.27, .015))); H[s_] = (w, M_, sd)
    # hands on the baskets: inner side of each rim, on the janitor's side
    for s_ in ("L", "R"):
        w, M_, sd = H[s_]; c = M_.translation; to = (V((x, y, 0)) - V((c.x, c.y, 0))).normalized(); fr = Matrix.Rotation(D2(yaw), 3, "Z") @ V((0, -1, 0)); dr = (to * .8 + fr * .6).normalized(); ld = M_.to_3x3().inverted() @ dr; ld.z = 0; ld.normalize(); H[s_] = w.lerp(M_ @ (ld * (HR + .0) + V((0, 0, .02))), ss((f - 495) / 4))
    J_e = ex(f, (0, "neutral"), (398, "bs_huh"), (420, "skeptical"), (443, "tn_cross"), (470, "smug"), (488, "ck_strain"), (505, "happy"), (516, "dl_joy")); L = look(JA, (-.7, -1.6, 1.15), .7 * (1 - ss((f - 474) / 6))); stroll(JA, f, x, y, yaw, dd, mm, .28, expr=J_e, armL=H["L"], armR=H["R"], poles=dict(L=(.6, .2, -.25), R=(-.6, .2, -.25)), head_yaw=L["head_yaw"] + shake, head_nod=L["head_nod"] - .12 * ss((f - 512) / 4), head_tilt=.10 * bump(f, 408, 10), squash=1 - .06 * bump(f, 488, 5))
    for i, (e, sd) in enumerate(DR): o_ = .0 + 1.95 * eo(clamp((f - 486) / 9, 0, 1), 3) - .10 * bump(f, 499, 6); e.rotation_euler = (0, 0, sd * o_)
    # junk
    J_ = [(FB[0], (cx - .24, cy + .22, SHZ[1] + .157), 487, (-.52, -.05), .155, (-.004, -.012)), (FB[1], (cx + .38, cy + .20, SHZ[1] + .157), 487, (.72, -.10), .155, (.016, -.012)), (BU, (cx + .69, cy + .24, SHZ[1] + .145), 489, (.98, .05), .15, (.014, -.012)), (RP[0], (cx + .08, cy + .22, SHZ[1] + .105), 488, (-.62, .0), .036, (-.012, -.010)), (RP[1], (cx + .08, cy + .22, SHZ[1] + .037), 490, (-1.02, .10), .036, (-.004, -.004))]
    for i, (o, p0, t, l, z, ro) in enumerate(J_):
        e_ = V((p0[0] + .3 * (l[0] - p0[0]), cy - .20, p0[2])); p, d_ = drop_path(e_, t + 4, l, f, z, g=.032, b=.38, roll=ro); p = p if f > t + 4 else V(p0).lerp(e_, clamp((f - t) / 4, 0, 1) ** 1.5); o.location = p
        if i < 2: o.rotation_quaternion = Quaternion((1, .3, 0), .12 * clamp(f - t, 0, 12) + d_ / .155)
        elif i == 2: u = ss((f - t) / 12); o.rotation_euler = (u * 1.45, 0, u * .7 + d_ * 1.5); o.location.z = lerp(p.z, max(p.z, .165), u)
        else: u = clamp((f - t) / 14, 0, 1); o.rotation_euler = (math.tau * u, .25 * (1 - u) + 0, 0)
    for b in (0, 1): M_ = bmat(f, b); BK[b].r.matrix_world = M_; [put_peach(f, b, i) for i in range(9)]
    for i, o in enumerate(ST): u = (f - 488 - i % 3) / 18; sd = -1 if i % 2 else 1; o.location = (cx + sd * (.55 + .5 * u + .1 * (i // 2)), cy - .30 - .2 * u, .14 + .10 * (i // 2) + .25 * u); show(o, 1.2 * math.sin(math.pi * u) if 0 < u < 1 else 0)
    LP.rotation_euler = (.05 * math.sin(f * .09), .04 * math.sin(f * .07) + .12 * math.exp(-max(0, f - 488) / 18) * math.sin(max(0, f - 488) * .3), 0)
    glide(f, CAM, 0, 9)
if __name__ == "__main__": run2(anim)
