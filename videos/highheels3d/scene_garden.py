# The palace garden, 722-834. "And that was the point. It said: look at me, I never have to work!"  one take: the count on his day bed, two cheerful servants fan him
import os; os.environ["BLIGHT"] = "garden"
from hkit import *; from hkit import _em, _hull
POINT, LOOK, NEV = 744, 776, 805
# ---------------- garden
def lawn(d, S):
    w, h = S; n = 8
    for i in range(n): d.rectangle((i * w / n, 0, (i + 1) * w / n, h), fill=("#8fd04a", "#7fc443")[i % 2])
    r = random.Random(3)
    for i in range(70): x, y = r.uniform(.03, .97) * w, r.uniform(.03, .97) * h; d.line((x, y, x + 8, y - 22), fill="#5fa838", width=6); d.line((x + 12, y, x + 14, y - 26), fill="#5fa838", width=6)
def paving(d, S):
    w, h = S; n = 4; q = w / n
    for i in range(n):
        for j in range(n): d.rectangle((i * q, j * q, i * q + q, j * q + q), fill=("#ffe9d0", "#f0b8a8")[(i + j) % 2], outline="#b98a90", width=8); d.line((i * q + 26, j * q + 24, i * q + q * .4, j * q + 24), fill="#fff8ec", width=8)
wb("lawn", 50, 34, .1, (0, 14, -.05), ht_("ga_lawn", tex("hh_ga_lawn", (1400, 1400), lawn)), 4.4, c="noline"); wb("terr", 8.4, 7.4, .12, (0, -.6, .0), ht_("ga_pav", tex("hh_ga_pav", (1200, 1200), paving)), 2.4, c="noline"); hb("tedge", 8.7, 7.7, .10, (0, -.6, -.03), hm("stone", "#f2e4e0", shade=(.70, .66, .84)), .02, .014)
HED = hm("hedge", "#3f9a4a", shade=(.50, .58, .74)); HED2 = hm("hedge2", "#58b84e", shade=(.52, .60, .74)); STO = hm("stone", "#f2e4e0", shade=(.70, .66, .84))
for i, (x, y, w, d, h) in enumerate(((-4.6, 5.0, 5.2, .7, .75), (4.6, 5.0, 5.2, .7, .75), (-5.2, 9.2, 6.4, .8, 1.0), (5.2, 9.2, 6.4, .8, 1.0), (-8.5, 14.5, 12, 1, 2.6), (8.5, 14.5, 12, 1, 2.6))): hb(f"hg{i}", w, d, h, (x, y, h / 2 - .03), (HED, HED2, HED, HED2, HED, HED)[i], .10, .018)
def topiary(n, x, y, k=1., kind=0):
    e = _em(n); e.location = (x, y, 0); lth(n + "p", [(0, 0), (.22, 0), (.27, .34), (.30, .34), (.30, .42), (0, .40)], hm("tpot", "#e8a070"), (0, 0, 0), .012, e, 28); lth(n + "t", [(0, .3), (.05, .3), (.05, 1.0), (0, 1.0)], hm("trk", "#8a5236"), (0, 0, 0), .010, e, 12)
    if kind == 0: [ell_(f"{n}b{i}", (r,) * 3, (0, 0, z), HED2, .014, e) for i, (r, z) in enumerate(((.36, .86), (.27, 1.42), (.18, 1.82)))]
    else: lth(n + "c", [(0, .55), (.36, .56), (.40, .66), (.05, 1.98), (0, 2.02)], HED, (0, 0, 0), .014, e, 28); ell_(n + "g", (.08,) * 3, (0, 0, 2.06), GOLDM, .010, e)
    e.scale = (k,) * 3
for i, (x, y, k, q) in enumerate(((-2.75, 4.0, 1.05, 1), (2.75, 4.0, 1.05, 1), (-1.95, 7.2, 1.0, 0), (1.95, 7.2, 1.0, 0), (-1.95, 11.2, 1.1, 1), (1.95, 11.2, 1.1, 1), (-4.6, 7.4, 1.1, 0), (4.6, 7.4, 1.1, 0))): topiary(f"to{i}", x, y, k, q)
q = wb("path", 2.6, 16, .1, (0, 10, -.036), ht_("ga_path", tex("hh_ga_path", (600, 600), lambda d, S: grad(d, S, "#ffe8c0", "#fbdcae", "#ffe8c0"))), 2, c="noline")
def palace(x, y):
    """long pale palace far off, painted windows"""
    def fr(d, S):
        w, h = S; grad(d, S, "#fff0d8", "#ffe2c4", "#f8d0b0")
        for r_ in range(2):
            for i in range(17): cx = (i + .5) * w / 17; y0 = h * (.12 + .46 * r_); d.rounded_rectangle((cx - 46, y0, cx + 46, y0 + h * .30), 40, fill="#6fb8e8", outline="#c89a7a", width=12); d.line((cx, y0, cx, y0 + h * .30), fill="#fff4e0", width=9); d.line((cx - 46, y0 + h * .15, cx + 46, y0 + h * .15), fill="#fff4e0", width=9); d.rectangle((cx + 62, y0 - 20, cx + 86, y0 + h * .36), fill="#fff8ea")
            d.rectangle((0, h * (.50 + .46 * r_), w, h * (.54 + .46 * r_)), fill="#e8b890")
    o = T.box("pal", (24, 1, 6), (x, y, 3), ht_("ga_pal", tex("hh_ga_pal", (2600, 700), fr)), c="noline"); uvplane(o); _hull(o, .035, taper=0); hb("palr", 24.6, 2, 1.2, (x, y + .3, 6.55), hm("slate", "#6a7ac8"), .1, .03); hb("palc", 6, 1.6, 7.4, (x, y - .2, 3.7), hm("palw", "#ffe8cc", shade=(.72, .64, .80)), .05, .03)
    lth("pald", [(2.4, 7.3), (2.3, 8.4), (1.4, 9.6), (.35, 10.1), (.3, 10.8), (0, 11)], hm("slate", "#6a7ac8"), (x, y, 0), .035, None, 40)
    for s in (-1, 0, 1): o = T.box(f"palw{s}", (1.1, .06, 3.4), (x + 1.75 * s, y - 1.04, 3.2), hm("glass", "#6fb8e8", gloss=.3), c="noline"); _hull(o, .03, taper=0)
palace(0, 26)
for i, (x, y, z, k) in enumerate(((-7, 30, 13, 2.4), (6.5, 31, 15, 2.6), (15, 30, 12, 2.2), (-16, 30, 15, 2.3))): cloud(f"cl{i}", (x, y, z), k)
# fountain on the axis
lth("gf1", [(0, 0), (1.0, 0), (1.0, .34), (1.08, .38), (1.08, .46), (.88, .46), (.88, .30), (0, .30)], STO, (0, 8.6, 0), .016, None, 44); lth("gf2", [(0, .28), (.90, .28), (.90, .37), (0, .37)], hm("water", "#5fc0f0", gloss=.5), (0, 8.6, 0), 0, None, 36); lth("gf3", [(0, .3), (.16, .3), (.10, .9), (.34, 1.08), (.36, 1.15), (.07, 1.08), (0, 1.3)], STO, (0, 8.6, 0), .013, None, 32)
for i in range(7): a = i * math.tau / 7 + .3; tubeobj(f"gw{i}", [V((math.cos(a) * .72 * u, 8.6 + math.sin(a) * .72 * u, 1.3 + 1.7 * u - 2.6 * u * u)) for u in (j / 9 for j in range(10))], .024, T.flat("hh_wat", "#b8e8ff"), .007)
# balustrade behind the bed
hb("bt", 6.9, .22, .10, (0, 2.75, .92), STO, .03, .013); hb("bb", 6.9, .24, .12, (0, 2.75, .11), STO, .03, .013)
for i in range(17): lth(f"bl{i}", [(0, .14), (.055, .14), (.055, .20), (.085, .38), (.04, .60), (.04, .76), (.065, .80), (.065, .90), (0, .90)], STO, (-3.2 + .4 * i, 2.75, 0), .010, None, 16)
for s in (-1, 1): hb(f"bp{s}", .42, .42, 1.12, (s * 3.45, 2.75, .56), STO, .04, .014); pot(f"bpp{s}", (s * 3.45, 2.75, 1.10), 1.5, "#ff7a9a", "#3fae5a", 10, 5)
# ---------------- day bed
BD = _em("bed"); WD = hm("gold", "#ffc62e", shade=(.78, .52, .52), gloss=.5); VEL = hm("velv", "#e8387a", shade=(.62, .42, .66)); VEL2 = hm("velv2", "#ff9ac0"); CUS = [hm("cus" + str(i), c) for i, c in enumerate(("#7a4fe0", "#ffb52e", "#2fb0b8"))]
hb("bdf", 2.30, .92, .14, (0, 0, .36), WD, .04, .012, BD); hb("bdm", 2.22, .86, .17, (0, 0, .49), VEL, .07, .012, BD)
G = []                                           # rolled head end at the left
for i in range(15): u = i / 14; a = -.3 + 3.4 * u; G.append((-.98 - .34 * ss(u * 1.6) - .16 * math.sin(a) * u, .42 + .62 * u ** .8 + .10 * u * math.cos(a)))
P_ = [V((x, 0, z)) for x, z in G]; o = grid_obj("bdh", [[p + V((0, y, 0)) + V((dx, 0, 0)) for y, dx in ((-.43, -.05), (.43, -.05), (.43, .06), (-.43, .06))] for p in P_], VEL, True, .012, BD, smooth=False)
[tubeobj(f"bdt{s}", [p + V((.005, s * .44, 0)) for p in P_], .045, WD, .010, BD) for s in (-1, 1)]
for x in (-.95, .95):
    for y in (-.36, .36): lth(f"bdl{x}{y}", [(0, 0), (.035, 0), (.03, .06), (.065, .17), (.05, .31), (0, .31)], WD, (x, y, 0), .010, BD, 18)
def cushion(n, loc, rot, w, h, d, m): o = grid_obj(n, [[V((w * math.copysign(abs(math.cos(a)) ** .55, math.cos(a)) * math.cos(b) ** .5, d * math.sin(b), h * math.copysign(abs(math.sin(a)) ** .55, math.sin(a)) * math.cos(b) ** .5)) for a in (math.tau * i / 32 for i in range(32))] for b in (-1.55, -1.3, -.9, -.45, 0, .45, .9, 1.3, 1.55)], m, True, .010, BD); o.location = loc; o.rotation_euler = rot; return o
cushion("cu1", (-.80, .0, .86), (0, .95, math.pi / 2), .38, .30, .14, CUS[0]); cushion("cu2", (-.42, .30, .84), (.35, .25, .2), .19, .19, .09, CUS[1]); cushion("cu3", (-1.0, .30, 1.0), (.2, .5, .3), .20, .20, .10, CUS[2])
BD.location = (.20, .15, .30); BD.rotation_euler = (0, 0, -D2(30)); TOP = .875
lth("dais", [(0, 0), (1.95, 0), (1.95, .15), (1.70, .15), (1.70, .29), (0, .29)], STO, (0, .35, .03), .015, None, 72, False); lth("dais2", [(0, .28), (1.575, .28), (1.575, .30), (0, .30)], hm("carp", "#7a4fe0"), (0, .35, .03), 0, None, 72, False); lth("dais3", [(1.555, .27), (1.625, .27), (1.625, .325), (1.555, .325)], WD, (0, .35, .03), 0, None, 72, False)
# little table with grapes
lth("tb", [(0, 0), (.20, 0), (.20, .03), (.03, .07), (.03, .52), (.30, .55), (.30, .60), (0, .60)], WD, (1.30, -1.05, .06), .011, None, 32); lth("dish", [(0, .60), (.10, .60), (.21, .67), (.225, .67), (.20, .66), (0, .625)], hm("dish", "#ffffff", gloss=.4), (1.30, -1.05, .06), .008, None, 28); grp = blob("grp", [((.045 * (i % 3 - 1) + .02 * (i // 6), .045 * ((i // 3) % 2) - .02, .035 + .05 * (i // 6)), (.036,) * 3, O_) for i in range(14)], hm("grap", "#8a3fd0", gloss=.6), .007, None); grp.location = (1.30, -1.05, .72)
finish_uv()
# ---------------- cast: the count lies back; servants with long feather fans
C0 = scaled(count(), 1.2); SV = [servant("sv0", 0), servant("sv1", 1)]; FAN = []; ST = stars(8); GL = [star(f"gl{i}", "#ffffff") for i in range(4)]; [_hull(o, .10, taper=0) for o in GL]; [setattr(o, "visible_shadow", False) for o in GL]
for i in range(2):
    e = _em(f"fan{i}"); hrod(f"fr{i}", V((0, 0, -.75)), V((0, 0, .78)), .020, WD, .007, e); ell_(f"fk{i}", (.10, .05, .08), (0, 0, .80), WD, .008, e)
    for j in range(7):
        a = (j - 3) * .42; dr = V((math.sin(a), 0, math.cos(a))); sd = V((math.cos(a), 0, -math.sin(a))); G = []
        for q in range(12): u = q / 11; w = .016 + .092 * math.sin(math.pi * min(1, u * .84 + .12)) ** .8; c = V((0, .012 * (j % 2), .82)) + dr * (.04 + .52 * u) + V((0, -.10 * u * u, 0)); G.append([c + sd * w * math.cos(b) + V((0, 1, 0)) * w * .20 * math.sin(b) for b in (math.tau * k / 10 for k in range(10))])
        grid_obj(f"ff{i}{j}", G, hm("fea" + str((i + j) % 2), (("#ffffff", "#ff8ab8"), ("#fff4c0", "#48c0c8"))[i][(i + j) % 2] if False else ("#ff8ab8", "#fff6ea")[(i + j) % 2]), True, .008, e)
    FAN.append(e)
PATH = [(712, (1.60, -5.45, 1.93), (-.03, .2, 1.46), 45), (744, (1.08, -5.3, 1.62), (-.05, .2, 1.48), 45), (776, (.76, -4.85, 1.38), (-.01, .1, 1.40), 45), (799, (.60, -4.75, 1.31), (-.01, .1, 1.40), 45), (840, (-.18, -5.2, 1.48), (-.04, .2, 1.50), 45)]
def anim(f):
    [show(o, 0) for o in (*ST, *GL)]; w = math.sin(f * .12)
    # ---- the count: leans on the head end, legs along the bed; swings one shoe up on "look at me"
    kick = ss((f - LOOK + 9) / 8) * (1 - ss((f - 826) / 7)); flr = .045 * math.sin((f - LOOK) * .42) * kick; Lx = -.42; a = C0; lie = -.46
    k_ = 1.2; c30 = BD.matrix_world @ V((-.34, 0, 0)); a.at(c30.x, c30.y, 60, TOP + .07 - .634 * k_ - a.lift * k_); m0 = (TOP - (TOP + .07 - .634 * k_)) / k_; R_ = a.ch.root; pt = ss((f - LOOK + 4) / 5) * (1 - ss((f - NEV + 6) / 6)); nv = ss((f - NEV + 5) / 5)
    ex = "bored" if f < 736 else "smug" if f < LOOK - 6 else "dl_joy" if f < NEV - 6 else "laugh" if f < 822 else "smug"; fl = math.sin(f * .55)
    # hip on the mattress: body leans back, feet on the bed
    aL = V((.30, -.16, .86)).lerp(V((.27, -.30, .84 + .012 * fl)), pt).lerp(V((.35, -.10, .98 + .05 * fl)), nv); aR = V((-.25, .12, 1.0)).lerp(V((-.36, -.06, 1.00 - .05 * fl)), nv)
    sway = .05 * math.sin(f * .16)
    a.pose(f, ex, lean=lie, legs=((.080, -.62 + .02 * kick, m0 + .045 + .20 * kick + flr), (-.080, -.63 + .015 * w, m0 + .045)), armL=tuple(aL), armR=tuple(aR), head_yaw=-.48 + .10 * math.sin(f * .07), head_nod=.0 - .05 * fl * nv, head_tilt=.06 * w, bob=0); a.feet((-.95 - .25 * kick + .12 * fl * kick, 0), (-.95, 0))
    # ---- the servants
    for i, (s, e) in enumerate(zip(SV, FAN)):
        x, y = ((-1.25, 1.10), (1.0, 1.30))[i]; sg = (1, -1)[i]; ph = f * .20 + i * math.pi + .25 * i; sw = math.sin(ph); s.at(x, y, 22 * sg, .33); P0 = V((x + sg * .20, y - .30, 1.27)); d = V((sg * (.32 + .30 * sw), -.22 - .05 * sw, 1.)).normalized(); e.location = P0 + V((0, 0, .06)); e.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); m_ = e.matrix_basis if False else None
        e.rotation_euler = Matrix((V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1)))).to_euler(); qx = V((d.z, 0, -d.x)).normalized(); qy = d.cross(qx).normalized(); M3 = Matrix((qx, qy, d)).transposed(); e.rotation_euler = M3.to_euler(); g1 = e.location + d * -.14; g2 = e.location + d * .09
        hy = clamp(look_at(s, V((-.45, 0, 1.6)))[0], -.7, .7); lau = bump(f, NEV + 6, 14)
        s.pose(f, "happy" if i == 0 else ("smile" if f < POINT else "dl_joy"), nb=True, armL=V(g2 if sg > 0 else g1), armR=V(g1 if sg > 0 else g2), head_yaw=hy * (.6 + .3 * math.sin(f * .05 + i)), head_tilt=.06 * sw * sg, lean=.05 + .03 * sw, bob=.012 * abs(math.sin(ph)))
        reach(f, s, "L", g2 if sg > 0 else g1); reach(f, s, "R", g1 if sg > 0 else g2)
    # ---- glints on the shown shoe
    bpy.context.view_layer.update(); sh = a.shoes["L"].r.matrix_world.translation
    for i, o in enumerate(GL): t = (f - LOOK - 2 - 9 * i) / 11; o.location = sh + V(((.12, -.10, .03, -.05)[i], -.12, (.10, .13, -.06, .02)[i])); o.rotation_euler = (0, t * .8, 0); show(o, .085 * math.sin(math.pi * clamp(t)) if 0 < t < 1 else 0)
    glide(f, PATH, 0, 8, V((0, 0, 1.0)))
KICKS += [(LOOK + 1, .35)]
if __name__ == "__main__": run2(anim)
