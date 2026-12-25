# The inventor's workshop. 89-451 "The first typewriters had the letters almost in order ... Stuck. So the story goes, they shuffled the letters to stop the jams."
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl
INS, OUT, CUT, IDEA = 164, 246, 357, 374; HI = 235
# ---------------- set
YB = 1.55; TZ = .50; WL = T.toon("wk_wall", "#ffffff", tex=P.planks("wk_wallp", "#4fa36c", "#357a52", 6, knots=False, nails=False, grain=.2, size=512), shadow=SH); FLR = T.toon("wk_floor", "#ffffff", tex=P.planks("wk_floorp", "#c98450", "#7d4326", 6, joints=True, size=1024), shadow=SH); WDD = sf("wdd", "#8a4a2c")
f_ = T.box("floor", (12, 8, .1), (0, -1.4, -.05), FLR); T.uv_box(f_, 1.6); w_ = T.box("bwall", (12, .15, 7), (0, YB + .08, 3.4), WL); T.uv_box(w_, 1.5); T.box("skirt", (12, .06, .20), (0, YB - .02, .10), WDD); T.box("rail", (12, .10, .10), (0, YB - .04, 2.62), WDD)
for x in (-1.98, 1.62): T.box(f"post{x}", (.18, .14, 6), (x, YB - .05, 3), WDD)
T.box("rug", (2.7, 1.9, .02), (-.1, -.15, .012), sf("rug", "#d8533f")); T.box("rug2", (2.5, 1.7, .02), (-.1, -.15, .018), sf("rug2", "#f0b45a")); T.box("rug3", (2.3, 1.5, .02), (-.1, -.15, .024), sf("rug", "#d8533f"))
bench("bn", 1.32, 1.04, TZ)
def winw(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((120, 200, 250), (255, 240, 190)))) for y in range(h)]
    for cx, r, c in ((.2, .5, "#7bc46a"), (.8, .55, "#5fae5a")): d.ellipse(((cx - r) * w, h * .74, (cx + r) * w, h * 1.5), fill=c)
    d.rectangle((w * .56, h * .52, w * .84, h * .80), fill="#d8604a"); d.polygon([(w * .50, h * .54), (w * .70, h * .36), (w * .90, h * .54)], fill="#7d3a4a")
WX, WZ = -1.18, 1.92; FW = sf("winw", "#ffe2a8"); picture("win", tex("wk_win", (500, 600), winw), .86, 1.02, (WX, YB - .02, WZ), c=W, d=.02)
for s in (-1, 1): box(f"wf{s}", .09, .10, 1.18, (WX + s * .46, YB - .05, WZ), FW, .012, c=W); box(f"wg{s}", 1.02, .10, .09, (WX, YB - .05, WZ + s * .55), FW, .012, c=W)
box("wh", .05, .06, 1.02, (WX, YB - .05, WZ), FW, .008, c=W); box("wi", .86, .06, .05, (WX, YB - .05, WZ + .10), FW, .008, c=W); box("wsl", 1.14, .22, .06, (WX, YB - .10, WZ - .62), FW, .012, c=W)
shelf("sh1", -.42, 1.40, YB, 2.12); books("b1", -.32, YB - .12, 2.145, 9, 2, .26); books("b2", .72, YB - .12, 2.145, 5, 8, .24); G0 = lathe("vase", [(0, 0), (.07, 0), (.10, .10), (.05, .20), (.07, .25), (0, .25)], sf("vase", "#2f7fe0", gloss=.4), W, 28); G0.location = (.55, YB - .12, 2.145)
box("clk", .30, .16, .34, (1.20, YB - .12, 2.32), WDD, .03, c=W)
_c = _cyl("clkf", .11, .02, (1.20, YB - .21, 2.33), sf("clkf", "#fff6dc"), UP, c=W); [rod(f"clkh{i}", V((1.20, YB - .225, 2.33)), V((1.20 + .075 * math.sin(a), YB - .225, 2.33 + .075 * math.cos(a) * k)), .008, INK2, c="noline") for i, (a, k) in enumerate(((.6, 1), (4.2, .7)))]
def plan(d, S, k):
    w, h = S; d.rectangle((0, 0, w, h), fill="#2f6fb8"); [d.line((0, y, w, y), fill="#4a86c8", width=3) for y in range(0, h, 40)]; [d.line((x, 0, x, h), fill="#4a86c8", width=3) for x in range(0, w, 40)]; I = "#eaf6ff"
    if k == 0:
        for j, n in enumerate((9, 9, 8)):
            for i in range(n): x = w * .5 + (i - (n - 1) / 2) * w * .096; y = h * (.62 + .11 * j); r = w * .036; d.ellipse((x - r, y - r, x + r, y + r), outline=I, width=6)
        d.arc((w * .24, h * .02, w * .76, h * .50), 10, 170, fill=I, width=8); [d.line((w * .5 + w * .16 * math.cos(a), h * .26 + h * .15 * math.sin(a), w * .5 + w * .25 * math.cos(a), h * .26 + h * .235 * math.sin(a)), fill=I, width=5) for a in [math.pi * (i + 1) / 14 for i in range(13)]]; d.rounded_rectangle((w * .07, h * .08, w * .93, h * .93), 26, outline=I, width=8)
    else:
        for cx, cy, r, n in ((.38, .36, .20, 10), (.66, .66, .15, 8)): d.polygon([(w * cx + w * r * (1.18 if i % 4 < 2 else .92) * math.cos(math.tau * i / (4 * n)), h * cy + w * r * (1.18 if i % 4 < 2 else .92) * math.sin(math.tau * i / (4 * n))) for i in range(4 * n)], outline=I, width=7); d.ellipse((w * cx - w * r * .35, h * cy - w * r * .35, w * cx + w * r * .35, h * cy + w * r * .35), outline=I, width=7)
for i, (x, z, w, h, r) in enumerate(((.10, 1.60, .74, .56, -.03), (.98, 1.52, .56, .62, .04))): q = picture(f"pl{i}", tex(f"wk_pl{i}", (int(900 * w), int(900 * h)), lambda d, S, i=i: plan(d, S, i)), w, h, (x, YB - .03, z), c=W, d=.015); q.rotation_euler = (0, r, 0); [T.ell(f"pin{i}{s}", (.022,) * 3, (x + s * w * .44, YB - .05, z + h * .43 - r * s * w * .44), sf("pin", "#ff5a4a"), c=W, seg=12, rings=8) for s in (-1, 1)]
GR = [gear("ge0", .34, 12, sf("ge0", "#ffb52e", gloss=.3)), gear("ge1", .22, 8, sf("ge1", "#ff7a45", gloss=.3)), gear("ge2", .27, 10, sf("ge2", "#4ab4ff", gloss=.3))]
for o, p in zip(GR, ((2.02, YB - .10, 2.95), (1.52, YB - .10, 3.18), (-.35, YB - .10, 3.05))): o.location = p
box("cr", .56, .46, .46, (1.42, .75, .23), sf("crate", "#d98f4e"), .02, c=W); [box(f"crb{i}", .60, .50, .07, (1.42, .75, z), WDD, .01, c=W) for i, z in enumerate((.05, .42))]; [_hull(rod(f"roll{i}", V((1.28 + .12 * i, .72 + .06 * (i % 2), .3)), V((1.22 + .17 * i, .78, .92 + .08 * (i % 2))), .045, sf("rollp", "#eaf2ff"), c="noline"), .007, taper=0) for i in range(3)]
box("cab", .62, .42, .92, (-1.62, 1.22, .46), WDD, .02, c=W); [box(f"cad{i}", .52, .03, .24, (-1.62, 1.0, .18 + .28 * i), WOODP, .015, c=W) for i in range(3)]; [T.ell(f"cak{i}", (.025,) * 3, (-1.62, .97, .18 + .28 * i), GOLD, c=W, seg=12, rings=8) for i in range(3)]; books("b3", -1.86, 1.2, .925, 7, 5, .22)
BALLS = [blob(f"pb{i}", (.075, .075, .065), (x, y, .085), sf("pball", "#fff6e2"), "noline", 5 + i) for i, (x, y) in enumerate(((.92, -.55), (1.10, -.20), (.86, -.95), (-1.28, .30), (-1.45, -.28)))]; [_hull(o, .007, taper=.2) for o in BALLS]
LC = V((-.55, .35, 2.95)); rod("lcord", LC, LC + V((0, 0, 3)), .012, INK2, c="noline"); lathe("lsh", [(.04, .16), (.06, .15), (.26, -.02), (.25, -.03), (.03, .10)], sf("lsh", "#e2466a", gloss=.4), W, 36).location = LC; T.ell("lbl", (.08,) * 3, LC + V((0, 0, -.02)), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=18, rings=12)
finish_uv()
# ---------------- cast
I = inventor(); M_ = TW("tw", "#e2332f", "#a81f3a", EARLY); M_.root.location = (0, .02, TZ); PF = puffs(7); RY = Ray("ry", 11); RY2 = Ray("rz", 7); ST = stars(6); PG = Page(); RL, RR = V((-.36, -.34, TZ + .37)), V((-.55, -.42, TZ + .33))
SWP = ("N", "M", "Z", "Y")
def anim(f):
    for o in (*PF, *ST): show(o, 0)
    for i, o in enumerate(GR): o.rotation_euler = (0, (f * .03 if f < CRASH or f > SHUF else (CRASH if f < CUT else SHUF) * .03) * (-1) ** i / (1, .65, .8)[i], 0)
    w = math.sin(f * .33); j = f - CRASH; late = f >= CUT; hits = W_NEW if f >= SHUF + 22 else [] if late else W_FAST if f >= OUT - 4 else W_SLOW
    if f < SHUF: M_.lay(EARLY)
    else: M_.lay(EARLY, QWERTY, lambda c: max(0, min(1, (f - SHUF - (ord(c) * 7 % 6)) / 19)), .55)
    for c in M_.arms: M_.arm(c, 0)
    if 133 < f < 156:                       # almost in order: two pairs sit the wrong way round
        for i, c in enumerate(SWP): u = (f - 136 - 6 * (i // 2)) / 14; k = M_.ks[c]; m = math.sin(math.pi * max(0, min(1, u))); k.location += V((0, -.02 * m, .035 * m)); k.rotation_euler.z = .35 * m * math.sin((f + i) * 1.1); M_.f[c].data.materials[0] = HIT if .05 < u < .95 else CREAM
    elif f < OUT: [setattr(M_.f[c].data.materials, "x", 0) if False else M_.f[c].data.materials.__setitem__(0, CREAM) for c in SWP]
    L = "".join(EARLY); order = sorted(M_.sl[EARLY], key=lambda c: (M_.sl[EARLY][c][0], M_.sl[EARLY][c][1]))
    if INS < f < OUT + 6:                   # every letter is a little metal arm: a wave runs through them, then A says hello
        for i, c in enumerate(order): u = (f - 188 - 1.0 * i) / 11; M_.arm(c, .17 * math.sin(math.pi * max(0, min(1, u))), 0)
        g = ss((f - 221) / 9) * (1 - ss((f - OUT + 3) / 7)); g and M_.arm("A", .20 * g, .42 * g * math.sin((f - 225) * .55))
    M_.play(hits, f, 4 if hits is W_FAST else 6)
    tx = ([(0, c) for c in "ABCDEFGHI"] + hits_done(W_SLOW, f) + hits_done(W_FAST, f)) if not late else [(0, c) for c in "ABC"] + hits_done(W_NEW, f); M_.typed(tx, f)
    jam = 1 if CRASH <= f < SHUF else 1 - ss((f - SHUF) / 7) if f >= SHUF else 0
    if jam: [M_.arm(c, ((.80, .72, .86, .77, .90)[i] + .05 * math.exp(-max(0, j) / 5) * math.sin(j * 2 + i)) * jam, (.10, -.16, .20, -.22, .05)[i] * jam) for i, c in enumerate(JAMMED)]
    # the machine jumps at the crash and rattles when he shakes it
    sk = ss((f - 317) / 4) * (1 - ss((f - 337) / 3)); hop = .09 * abs(math.sin(j * .42)) * math.exp(-j / 6) if j >= 0 and not late else 0; M_.b.location = (0, 0, hop); M_.b.rotation_euler = (0, .05 * math.exp(-max(j, 0) / 5) * math.sin(j * .9) * (0 <= j < 30) + .035 * sk * math.sin(f * 1.05), .05 * sk * math.sin(f * 1.05 + .6)); M_.b.scale = (1, 1, 1 + .008 * math.sin(f * .9) * ss((f - 262) / 20) * (f < CRASH))
    bpy.context.view_layer.update()
    a, b = two(hits); hl, hr = finger(M_, a, f, RL + V((0, 0, .02 * w))), finger(M_, b, f, RR - V((0, 0, .02 * w))); X, Y, yaw = -.80, -.40, 38; kw = dict(nb=True, lean=.12)
    if f < INS: kw.update(expr="smile" if f < 134 else "pt_huh" if f < 146 else "nervous" if f < 158 else "grin", head_nod=.10 * bump(f, 141, 12), head_tilt=.05 * w); hl = hl.lerp(V((-.30, -.62, TZ + .62)), bump(f, 146, 11) * .0)
    elif f < OUT: kw.update(expr="grin", head_tilt=.06 * w); q = ss((f - 214) / 6) * (1 - ss((f - 240) / 6)); hr = hr.lerp(V((-1.02, -.55, 1.12 + .05 * math.sin(f * .55))), q)
    elif f < CRASH: r = ss((f - 262) / 26); kw.update(expr="happy" if f < 268 else "laugh", lean=.12 + .10 * r, head_nod=.10 * r * math.sin(f * 1.1), head_tilt=.05 * w + .04 * r * math.sin(f * 1.7), squash=1 + .02 * r * math.sin(f * 1.3))
    elif not late:                          # crash, tugging, stuck
        e = eo(j / 6, 2) * (1 - ss((f - 309) / 7)); X -= .08 * e; up = e; jl, jr = (M_.b.matrix_world @ V(p) for p in ((-.605, .02, .56), (-.605, -.08, .40))); g = ss((f - 311) / 6) * (1 - ss((f - 337) / 5)); sag = ss((f - 338) / 6)
        hl, hr = V((-.56, -.42, 1.28 + .03 * w)).lerp(jl, g) if f < 330 else V((-.58, -.42, .78)).lerp(jl, g), (V((-1.10, -.62, 1.26 - .03 * w)) if f < 330 else V((-1.0, -.52, .78))).lerp(jr, g); hl, hr = hl.lerp(V((-.60, -.52, 1.0)), sag), hr.lerp(V((-1.12, -.62, 1.0)), sag)
        kw.update(expr="pt_scream" if f < 312 else "ck_strain" if f < 338 else "skeptical", lean=-.16 * e + .10 * g, head_tilt=.10 * sk * math.sin(f * 1.05) + .10 * sag, head_nod=-.15 * e + .08 * sag, squash=1 + .05 * e - .04 * sag); yaw = 38 + 14 * g - 26 * sag
        pose_puffs(PF, M_.C_ + V((0, -.16, TZ - .02)), .36, (f - CRASH) / 17, .18); RY.set(f, CRASH, V((0, -.25, TZ + .72)), .50, 10, 0, 360)
    elif f < SHUF + 22:                     # an idea: shuffle them
        q = ss((f - IDEA + 3) / 5); fl = ss((f - SHUF + 5) / 5); yaw = 22 + 10 * fl; hr = V((-.92, -.63, .98)).lerp(V((-1.02, -.58, 1.42)), q).lerp(V((-1.14, -.46, 1.24 + .04 * math.sin(f * .7))), fl); hl = V((-.60, -.55, .84)).lerp(V((-.52, -.46, 1.22 - .04 * math.sin(f * .7))), fl); bk = ss((f - 412) / 8)
        hl, hr = hl.lerp(RL, bk), hr.lerp(RR, bk); hop_ = .05 * abs(math.sin((f - SHUF) * .33)) * fl * (1 - bk); kw.update(expr="skeptical" if f < IDEA - 2 else "pt_ooh" if f < SHUF - 6 else "tn_glad" if f < 412 else "grin", lean=.04 + .08 * bk, head_tilt=.10 * (1 - q) + .06 * w, bob=hop_ * .5, squash=1 + .05 * bump(f, IDEA, 5)); yaw = lerp(yaw, 38, bk)
        RY2.set(f, IDEA, head(I) + V((0, 0, .30)), .28, 12, 20, 180)
    else: kw.update(expr="happy" if f < 436 else "laugh", head_tilt=.07 * w, head_nod=.05 * w)
    if f >= SHUF: [(setattr(o, "location", V((-.62 + .25 * i, -.15, TZ + 1.02 + .30 * math.sin(math.pi * (i + .5) / 6) + .012 * max(0, f - 413)))), show(o, .085 * math.sin(math.pi * max(0, min(1, (f - 413 - i % 3) / 18)))), setattr(o, "rotation_euler", (0, f * .08 + i, 0))) for i, o in enumerate(ST)]
    if f < CRASH or f >= CUT + 0: RY.set(-9, 0, V((0, 0, 0)))
    if not (CUT <= f < SHUF + 22): RY2.set(-9, 0, V((0, 0, 0)))
    I.at(X, Y, yaw); ex = kw.pop("expr"); I.pose(f, ex, armL=hl, armR=hr, **kw)
    fk = lambda: V((-.1, -.15, 1.05)); b = V((0, 0, TZ))
    if not late: cams(f, [(89, 0, 136, (.10, -2.30, 1.72), (-.04, -.25, .84), 34, (.02, -2.0, 1.62), (-.04, -.25, .84), 34, -1.0, 7, fk, .1), (98, 32, 172, (.10, -4.6, 1.80), (-.30, 0, 1.02), 41, (.35, -4.3, 1.66), (-.27, 0, 1.03), 41, 1.0, 6, fk, .1), (INS - 2, 26, 252, (.10, -2.40, 1.60), (-.02, .05, 1.09), 32, (-.16, -2.22, 1.52), (-.09, .05, 1.07), 34, -1.2, 9, fk, .1), (OUT, 20, 306, (-.10, -4.5, 1.70), (-.32, 0, 1.06), 42, (.20, -4.1, 1.58), (-.35, 0, 1.08), 42, 1.2, 6, fk, .1), (302, 18, 358, (.25, -4.5, 1.66), (-.38, 0, 1.08), 42, (.0, -4.0, 1.55), (-.40, 0, 1.10), 42, -1.4, 6, fk, .1)])
    else: cams(f, [(CUT, 0, 420, (.45, -4.75, 1.72), (-.34, 0, 1.08), 42, (.05, -4.4, 1.75), (-.30, 0, 1.06), 42, 1.2, 6, fk, .1), (408, 22, 452, (-.05, -4.1, 1.72), (-.30, 0, 1.04), 42, (.25, -3.85, 1.66), (-.30, 0, 1.03), 42, -1.0, 6, fk, .1)])
    PG.set((f - 352) / 10 if f < 370 else (f - 446) / 10)
KICKS += [(CRASH, 1.1), (SHUF, .4)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim)
