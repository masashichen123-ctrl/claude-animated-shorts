# The real George Crum. 560-690 "[Now,] the chef was real. George Crum, a famous cook in Saratoga Springs, New York."
# 560 = the closed curtain of scene_stage (same camera). George walks in front of it, the curtain opens on his own restaurant at the lake, the camera travels with him. 690 ends on the red cover of a cookery book, where scene_england begins.
import os; os.environ["BLIGHT"] = "lake"
from theatre import *; from theatre import _em, _hull, _cyl
import mkit as _MK
CUR = theatre(False)
# ================================================================ terrace, shore, lake
o = T.box("dk", (16, 5.4, .1), (3, 2.70, -.056), woodtex("dk", "#d88a4a", "#8a4a34", 8, False), c="noline"); T.uv_box(o, 1.7)
ib("dke", 16, .16, .5, (3, 5.42, -.25), WOODD, .02, .012); o = T.box("grs", (60, 7, .1), (3, 8.9, -.42), tn("lk_gr", "#ffffff", tex=P.asphalt("pch_grass", "#7cc048")), c="noline"); T.uv_box(o, 3.); o = T.box("rod", (60, 1.9, .06), (3, 8.0, -.36), tn("lk_rd", "#ffffff", tex=P.asphalt("pch_road", "#e8b478")), c="noline"); T.uv_box(o, 3.)
def wav(d, S):
    w, h = S; gradient(d, S, "#ffcf8a", "#7ab4e0", "#3f86d0"); R = random.Random(2)
    for i in range(150): y = h * R.random() ** .8; k = .25 + y / h; x = R.uniform(0, w); L = R.uniform(26, 80) * k; d.rounded_rectangle((x, y, x + L, y + 5 * k + 2), 4, fill=("#fff0c8", "#a8dcff", "#d8f0ff")[i % 3])
T.box("lk", (120, 40, .1), (0, 32, -.60), tn("lk_w0", "#5a9ad8"), c="noline"); o = picture("lkp", tex("lk_wav", (2048, 700), wav), 70, 24, (3, 24, -.50), d=.02); o.rotation_euler = (-math.pi / 2 + .001, 0, 0)
for i, (x, y, r, z, c) in enumerate(((-16, 46, 15, -5, "#5a9a7a"), (4, 50, 18, -7, "#4a8a86"), (24, 46, 16, -6, "#6aa86a"), (-34, 50, 18, -7, "#4a8a86"), (42, 50, 18, -7, "#5a9a7a"))): o = T.ell(f"hl{i}", (r, 5, r * .62), (x, y, z), mk("lkh%d" % i, c, shade=(.80, .62, .84)), c="noline", seg=48, rings=20); _hull(o, .05, taper=0)
SUNP = T.ell("sunb", (3.6, .4, 3.6), (9.5, 60, 9.5), T.flat("lk_sun", "#fff0a8", 1.15), c="noline", seg=40, rings=20)
CM = mk("lkcl", "#fff0d8", shade=(1., .74, .76))
for i, (x, y, z, k) in enumerate(((-9, 58, 15, 3.4), (4, 60, 20, 4.2), (17, 58, 14.5, 3.2), (-1, 60, 27, 3.8), (24, 58, 24, 4.))): o = puffball(f"cd{i}", [(0, 0, 0, 1), (1.0, 0, -.15, .72), (-1.05, 0, -.12, .75), (.45, 0, .45, .72), (-.45, 0, .38, .62), (1.7, 0, -.3, .45), (-1.75, 0, -.28, .48)], CM, .014, .6, 18); o.location = (x, y, z); o.scale = (k, k * .5, k * .7); o.visible_shadow = False
def tree(n, x, y, h, c): o = puffball(n, [(0, 0, h * .72, h * .26), (h * .20, .1, h * .60, h * .20), (-h * .20, 0, h * .60, h * .20), (h * .10, 0, h * .92, h * .18), (-h * .11, 0, h * .88, h * .17)], T.toon("lkt" + c[1:], "#ffffff", tex=leafpaint("lkt" + c[1:], c), shadow=(.60, .50, .74)), .022, .7, 18); o.location = (x, y, -.4); ic(n + "t", .06 * h, h * .6, (x, y, h * .22 - .4), WOODD, None, .012)
for i, (x, y, h, c) in enumerate(((-6.2, 11, 4.6, "#4aa85a"), (-3.4, 11.6, 3.6, "#8ac44a"), (9.4, 11.2, 4.8, "#4aa85a"), (12.2, 11.8, 4.0, "#ffa03a"), (7.2, 11.8, 3.2, "#8ac44a"))): tree(f"tr{i}", x, y, h, c)
# railing (one welded solid), posts, beam, lanterns
PAL = mk("lkpal", "#fff6e2", shade=(.80, .68, .86)); RY_ = 4.55
for k in range(4):
    x0 = -4.2 + 3.6 * k; R = lattice(f"ral{k}", [(x0 + .10 + .34 * i, x0 + .15 + .34 * i) for i in range(11)], [(.10, .17), (.70, .78)], RY_ - .03, RY_ + .03, PAL, .009)
for k in range(5): x = -4.2 + 3.6 * k; ib(f"pst{k}", .16, .16, 3.2, (x, RY_ + .02, 1.5), WOODK, .02, .011); ib(f"psc{k}", .26, .26, .10, (x, RY_ + .02, .86), WOODL, .02, .009); [ir(f"psb{k}{s}", (x + s * .04, RY_ + .02, 2.45), (x + s * .52, RY_ + .02, 2.96), .036, WOODK, .009) for s in (-1, 1)]
ib("bem", 16.2, .20, .22, (3, RY_ + .02, 3.06), WOODK, .02, .012); ib("bem2", 16.6, .34, .08, (3, RY_ + .02, 3.24), mk("lkrf", "#d8483f"), .02, .010)
LN = []
def lantern(i, x, y, z, c):
    e = _em(f"ln{i}"); e.location = (x, y, z); A(e, tubeobj(f"lns{i}", [V((0, 0, 0)), V((0, 0, -.30))], .007, INKT, 0), None); o = lathe(f"lnb{i}", [(0, -.29), (.05, -.29), (.055, -.31), (.125, -.36), (.150, -.44), (.125, -.52), (.055, -.57), (.05, -.59), (0, -.59)], T.flat("lkl" + c[1:], c, 1.12), "noline", 26, smooth=True); A(e, o, .010); q = lathe(f"lnr{i}", [(.128, -.365), (.156, -.44), (.128, -.515)], T.flat("lklr" + c[1:], "#fff6c8", 1.1), "noline", 6); q.scale = (.99, .99, .6); q.location = (0, 0, -.176); q.parent = e; glow(f"lng{i}", (x, y - .17, z - .44), .42, "#ffd86a", .40); LN.append(e)
for i in range(11): lantern(i, -3.4 + 1.2 * i, RY_ - .16, 2.97, ("#ff7a5a", "#ffc84a", "#7ad0b0", "#ff9ac0")[i % 4])
fn = lambda u, a, b, s: V(a).lerp(V(b), u) - V((0, 0, 4 * s * u * (1 - u)))
for j, (a, b) in enumerate((((-1.7, 1.9, 3.3), (2.0, 2.0, 3.35)), ((2.0, 2.0, 3.35), (6.2, 2.1, 3.3)))): tubeobj(f"gar{j}", [fn(i / 24, a, b, .28) for i in range(25)], .010, INKT, 0); [(lambda p, i=i: bulb(f"gb{j}{i}", (p.x, p.y, p.z - .045), .045))(fn((i + .5) / 9, a, b, .28)) for i in range(9)]
for i, (x, y, c) in enumerate(((-1.15, 4.1, "#ff5f7e"), (4.6, 4.1, "#ffd23f"), (1.05, 4.15, "#ff8a2a"))): pot(f"pt{i}", (x, y, 0), 1.35, c, "#38b45e", 10, 5 + i)
# ================================================================ tables, guests
TB = [(-.75, 3.05), (1.55, 3.15), (3.85, 3.05)]; G_ = []
for i, (x, y) in enumerate(TB):
    roundtable(f"tb{i}", x, y, .36, .70, "#fffaf0", ("#f0403c", "#2f9ad8", "#ffb52e")[i]); q = plate(f"tp{i}", .15); q.location = (x, y - .10, .703); fo = [((-.05, 0, .055), .052), ((.05, .02, .055), .050), ((0, -.04, .06), .046)]
    for j, (p, r) in enumerate(fo): o = T.ell(f"fo{i}{j}", (r * 1.2, r, r * .8), p, mk(("fd0", "fd1", "fd2")[(i + j) % 3], ("#c8783a", "#5ab84a", "#f0a040")[(i + j) % 3], gloss=.3), c="noline", seg=20, rings=12); o.parent = q; _hull(o, .006, taper=0)
    lth(f"cnd{i}", [(0, 0), (.022, 0), (.022, .13), (0, .13)], CRE, (x + .16, y + .08, .705), .005); T.ell(f"cnf{i}", (.013, .013, .026), (x + .16, y + .08, .865), T.flat("lkfl", "#ffd23f", 1.3), c="noline", seg=12, rings=8)
    G_ += [(lady(i, f"la{i}"), x - .40, y + .36, 12, i), (gent(i, f"ge{i}"), x + .42, y + .36, -12, i)]
GL = [glassup(f"gl{k}", ("#ffd86a", "#ff8a9a")[k % 2]) for k in range(6)]
# ================================================================ carriage
HR = _em("hr"); HR.scale = (.92,) * 3; H = Nag("ng", HR, "#b8683a", "#4a2430"); CR = _em("cr"); VI = mk("crv", "#5a3ab8", shade=(.56, .50, .76), gloss=.5); WH = []
A(CR, lathe("crb", [(0, 0), (.50, .0), (.72, .22), (.76, .52), (.72, .52), (.66, .24), (0, .12)], VI, "noline", 40, smooth=True), .012); CR.children[0].scale = (1.05, .62, 1); CR.children[0].location = (0, 0, .62); q = torus("crg", .76, .022, (0, 0, 1.14), (0, 0, 0), GD, c="noline", seg=48, rs=8); q.scale = (1.05, .63, 1); A(CR, q, .007)
for i, (x, r) in enumerate(((-.55, .46), (.62, .36))):
    for y in (-.56, .56):
        w = _em(f"w{i}{y > 0}"); w.parent = CR; w.location = (x, y, r); WH.append((w, r)); A(w, torus(f"wt{i}{y > 0}", r - .03, .032, (0, 0, 0), X90, GD, c="noline", seg=40, rs=8), .009); A(w, _cyl(f"wh{i}{y > 0}", .07, .12, (0, 0, 0), KETM, X90), .008); [A(w, rod(f"ws{i}{y > 0}{k}", V((0, 0, 0)), V(((r - .03) * math.cos(TAU * k / 8), 0, (r - .03) * math.sin(TAU * k / 8))), .016, GD, c="noline"), .006) for k in range(8)]
    ir(f"crx{i}", (x, -.56, r), (x, .56, r), .03, IRONP, .008, CR); ir(f"cry{i}", (x, 0, r), (x * .8, 0, .72), .035, IRONP, .008, CR)
for s in (-1, 1): ir(f"crs{s}", (.6, s * .22, .60), (2.35, s * .24, .92), .026, WOODD, .008, CR)
RD = [lady(3, "rd0"), gent(3, "rd1")]
# ================================================================ the cookery book at the end of the walk
BKX, BKY = 3.55, 1.02; ib("bkt", .74, .56, .05, (BKX, BKY + .06, .74), WOODL, .012, .009); [ir(f"bkl{a}{b}", (BKX + a * .30, BKY + .06 + b * .2, -.02), (BKX + a * .30, BKY + .06 + b * .2, .73), .026, WOODK, .008) for a in (-1, 1) for b in (-1, 1)]; e = bookstand("bs"); e.location = (BKX, BKY, .768); BK = OldBook("bk"); BK.root.location = (BKX, BKY, .80)
finish_uv()
# ================================================================ George
GE = george("ge"); WK = whisk("wk"); BW = bowl("bw", .105, "#4fb0f0")
IN = Go([(-1.55, -1.38), (0, -1.38)], 559, 584, .40); PA = Go([(0, -1.38), (.08, .10), (.35, 1.22)], 596, 646, .42, .16); PB = Go([(.35, 1.22), (1.2, 1.72), (3.0, 1.80)], 647, 694, .42, .14)
KC = [(560, (.0, -3.10, 1.20), (.0, -.75, 1.05), 46), (578, (.02, -3.42, 1.24), (.02, -1.0, 1.04), 46), (598, (.03, -3.48, 1.27), (.03, -.8, 1.06), 46), (620, (.05, -2.75, 1.32), (.10, .3, 1.10), 46), (640, (.22, -1.42, 1.33), (.34, 1.4, 1.10), 47), (654, (.58, -.84, 1.33), (.72, 1.6, 1.12), 48), (668, (1.50, -.62, 1.32), (1.62, 1.7, 1.13), 48), (680, (2.72, -.50, 1.27), (2.78, 1.5, 1.14), 47.5), (690, (3.55, .28, 1.15), (3.55, .98, 1.135), 47), (692, (3.55, .34, 1.15), (3.55, .98, 1.135), 47)]
def anim(f):
    CUR.set(ss((f - 588) / 26), f); C.ARM_L = .235
    st = .10 * f * TAU * .9
    ex = pick(f, "smile", (577, "happy"), (590, "smile"), (606, "smug"), (622, "happy"), (636, "smile"), (654, "happy"), (668, "smile"))
    pw = ss((f - 640) / 12); k = dict(expr=ex, bob=.004 * math.sin(f * .1), poles={q: V((.4 * s, .25, -.2)).lerp(V((1.0 * s, -.25, -.25)), pw) for q, s in (("L", 1), ("R", -1))}); L_, R_ = (.115, -.175, .665), None
    sh_ = 0; rr = .030; R_ = (-.02 + .115 - .02 + rr * math.cos(st), -.185 + rr * .7 * math.sin(st), .905)
    nod = .14 * bump(f, 581, 7)
    if f < 592: IN.go(GE, f, 78, 0, 9, armL=L_, armR=R_, head_nod=nod, head_yaw=-.6 * (1 - ss((f - 574) / 6)), **k)
    else:
        sh_ = ss((f - 612) / 8) * (1 - ss((f - 634) / 9)); R_ = tuple(V(R_).lerp(V((-.33, -.20, 1.12)), sh_)); k["head_tilt"] = .06 * math.sin((f - 600) * .14)
        if f < 647: PA.go(GE, f, 0, 0, 7, face=0, armL=L_, armR=R_, head_nod=.10 * bump(f, 607, 6) + .10 * bump(f, 640, 6), lean=-.03, **k)
        else:
            PB.go(GE, f, 0, 90, 12, armL=L_, armR=R_, **k); c = V(campath(f, KC)[:3]) - V((GE.x, GE.y, 0)); y = clamp((math.atan2(c.x, -c.y) - GE.yaw + math.pi) % TAU - math.pi, -1.25, 1.25); PB.go(GE, f, 0, 90, 12, armL=L_, armR=R_, head_yaw=y, **k)
    upd(); M_ = GE.ch.root.matrix_world; BW.matrix_world = M_ @ Matrix.Translation((.0, -.185, .665)) @ Matrix.Scale(1., 4); h = hw(GE, "R"); put(WK, h, (0, 0, 0)); d = V(h) - (M_ @ V((.0, -.185, .71))); d = d.normalized().lerp((V((.55, .15, -.8))).normalized() * 1.0 + V((.3, -.2, 0)) * math.sin(math.pi * sh_), sh_); WK.rotation_euler = (V((0, 0, 1)).lerp(d.normalized(), .75)).to_track_quat("Z", "Y").to_euler()
    # guests: follow George with their eyes, clap, raise their glasses
    for j, (a, x, y, yaw, i) in enumerate(G_):
        t0 = 626 + 6 * j; up = ss((f - t0) / 8) * (1 - ss((f - t0 - 34) / 9)); a.at(x, y, yaw); yy, nn = look_at(a, V((GE.x, GE.y, 1.2))); s = 1 if a is G_[j - j % 2][0] else -1; TX, TY = TB[i]
        rest = V((x + s * .10, y - .22, .735)); hi = V((x + s * .16, y - .26, 1.02 + .02 * math.sin(f * .3 + j))); g_ = rest.lerp(hi, up); o_ = V((x - s * .22, y - .20, .73)); wv = V((x - s * .30, y - .10, 1.12 + .05 * math.sin(f * .55 + j)))
        a.pose(f, pick(f, "smile", (t0 - 4, "happy"), (t0 + 6, "grin"), (t0 + 34, "smile")) if j % 3 else pick(f, "tn_glad", (t0, "dl_joy"), (t0 + 30, "happy")), armL=g_ if s > 0 else o_.lerp(wv, up), armR=g_ if s < 0 else o_.lerp(wv, up), head_yaw=clamp(yy, -.75, .75) * .9, head_nod=.06 * math.sin(f * .10 + j), bob=.010 * up * abs(math.sin(f * .3 + j))); upd(); q = hw(a, "L" if s > 0 else "R"); put(GL[j], q + V((0, -.006, .015)), (0, .10 * s * up, 0))
    # carriage rolls along the shore road
    dist = (f - 596) * .058; cx = -2.1 + dist; HR.location = (cx + 2.1, 8.0, -.33); H.pose(f, dist / .92, 1., nod=.03 * math.sin(f * .2)); H.look(-.6, 0, .30 if (f + 9) % 67 > 3 else 1., .10); CR.location = (cx, 8.0, -.33 + .012 * math.sin(dist * 9)); [setattr(w, "rotation_euler", (0, dist / r, 0)) for w, r in WH]
    for j, a in enumerate(RD): a.at(cx - .26 + .52 * j, 7.92, 10, .22 + .012 * math.sin(dist * 9)).pose(f, ("happy", "grin")[j], armL=(.30, -.10, .92 + .06 * math.sin(f * .5)) if j == 0 else (.20, -.12, .72), armR=(-.20, -.12, .72), legs=SIT)
    for i, e in enumerate(LN): e.rotation_euler = (0, .05 * math.sin(f * .08 + i), 0)
    camk(f, KC, 9 if f < 684 else 20, V((GE.x, GE.y, 1.1)) if f < 676 else V((BKX, .96, 1.1)))
run2(anim)
