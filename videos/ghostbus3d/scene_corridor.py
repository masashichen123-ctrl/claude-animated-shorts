# Frames 485-734: the corridor of the home: she slips into her coat (one button wrong), takes her bag, opens the door, turns round; the photographs of her children. One camera.
import os; os.environ["BLIGHT"] = "home"
from gkit import *; from gkit import _em, _hull
YW = 1.20; DX = 2.05; DW = .50; H = 2.70                                                       # back wall, middle and half width of the door, height
def papr(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#4fa8b0"); q = w / 6
    for i in range(6):
        d.rectangle((i * q, 0, i * q + q * .5, h), fill="#5ab4ba")
        for j in range(6): x, y = (i + .25 + .5 * (j % 2)) * q, (j + .5) * h / 6; [d.ellipse((x + 15 * math.cos(a) - 9, y + 15 * math.sin(a) - 9, x + 15 * math.cos(a) + 9, y + 15 * math.sin(a) + 9), fill="#a8e0d8") for a in (0, 1.26, 2.51, 3.77, 5.03)]; d.ellipse((x - 7, y - 7, x + 7, y + 7), fill="#ffd87a")
def boards(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#7a4632"); r = random.Random(5); n = 8
    for i in range(n):
        o = r.random() * w
        for k in (-1, 0, 1): x = o + k * w; d.rectangle((x + 4, i * h / n + 4, x + w - 4, (i + 1) * h / n - 4), fill=r.choice(("#c87e50", "#d08858", "#c07448")))
def rug(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#c83a5a"); d.rectangle((0, h * .08, w, h * .13), fill="#ffd27a"); d.rectangle((0, h * .87, w, h * .92), fill="#ffd27a")
    for i in range(4): x = (i + .5) * w / 4; d.polygon([(x, h * .26), (x + w * .09, h * .5), (x, h * .74), (x - w * .09, h * .5)], fill="#ff8a7a"); d.polygon([(x, h * .38), (x + w * .045, h * .5), (x, h * .62), (x - w * .045, h * .5)], fill="#ffd27a")
def garden(d, S): grad(d, S, "#7ab8f0", "#ffe6a8")
WT = gm("trim", "#fff4e2", shade=(.74, .70, .90)); PW = gt("hpap", tex("gb_hpap", (900, 900), papr)); X0, X1 = -4.2, 9.2
for n, a, b, z0, z1 in (("a", X0, DX - DW, 0, H), ("b", DX + DW, X1, 0, H), ("c", DX - DW, DX + DW, 2.08, H)): wb("wall" + n, b - a, .16, z1 - z0, ((a + b) / 2, YW + .08, (z0 + z1) / 2), PW, 1.25, c="noline")
wb("floor", X1 - X0, 5.4, .1, ((X0 + X1) / 2, YW - 2.7, -.05), gt("hfl", tex("gb_hfl", (1000, 1000), boards)), 1.6, c="noline"); wb("ceil", X1 - X0, 5.4, .1, ((X0 + X1) / 2, YW - 2.7, H + .05), gm("ceil", "#ffeccc"), None, c="noline"); wb("wl", .12, 5.4, H, (X0, YW - 2.7, H / 2), PW, 1.25, c="noline"); wb("wr", .12, 5.4, H, (X1, YW - 2.7, H / 2), PW, 1.25, c="noline")
for i, (a, b) in enumerate(((X0, DX - DW - .07), (DX + DW + .07, X1))): hb(f"sk{i}", b - a, .07, .17, ((a + b) / 2, YW - .015, .075), WT, .012, .010); hb(f"cn{i}", X1 - X0 if i == 0 else .01, .12, .12, ((X0 + X1) / 2, YW - .02, H - .05), WT, .02, .010) if i == 0 else None; hrod(f"hr{i}", V((a + (.1 if i else .0), YW - .11, .74)), V((b - (.1 if i == 0 else 0), YW - .11, .74)), .028, gm("rail", "#e8a050", gloss=.4), .010); [hrod(f"hb{i}{k}", V((x, YW - .11, .71)), V((x, YW + .02, .66)), .012, INKT, 0) for k, x in enumerate(np.arange(a + .4, b - .2, 1.2))]
q = wb("runner", X1 - X0 - 1, 1.35, .024, ((X0 + X1) / 2, .22, .008), gt("rug", tex("gb_rug", (1400, 620), rug)), None, c="noline"); uvp = q.data.uv_layers.active or q.data.uv_layers.new()
for lp in q.data.loops: c = q.data.vertices[lp.vertex_index].co; w_ = q.matrix_world @ c; uvp.data[lp.index].uv = (c.x / 3.0, (c.y + 1.35 / 2) / 1.35)
PN = gm("panel", "#ffe0a8", shade=(.72, .64, .82)); PN2 = gm("panel2", "#f4c888", shade=(.72, .64, .82))
for i, (a, b) in enumerate(((X0, DX - DW - .06), (DX + DW + .06, X1))):
    hb(f"wp{i}", b - a, .05, .62, ((a + b) / 2, YW + .005, .33), PN, .006, 0); hb(f"wpt{i}", b - a, .09, .05, ((a + b) / 2, YW - .005, .645), WT, .010, .009); n = max(1, int((b - a) / .62)); w_ = (b - a) / n
    [hb(f"wq{i}{k}", w_ - .16, .02, .34, (a + (k + .5) * w_, YW - .026, .38), PN2, .008, .007) for k in range(n)]
def sconce(n, x, z=1.62):
    lth(n + "p", [(0, -.01), (.045, -.01), (.045, .02), (0, .02)], GOLDM, (x, YW - .01, z - .10), .007, None, 24, rot=X90); tubeobj(n + "a", [V((x, YW - .02, z - .10)), V((x, YW - .09, z - .12)), V((x, YW - .12, z - .06))], .010, GOLDM, .006); lth(n + "s", [(.085, -.06), (.055, .08), (.048, .08), (.078, -.06)], T.flat("gb_lsh", "#ffe9a0", 1.15), (x, YW - .12, z), .009, None, 28).visible_shadow = False; T.point(n + "l", (x, YW - .30, z), "#ffce78", 6, .15)
[sconce(f"sc{i}", x) for i, x in enumerate((-.62, 3.56, 4.74, 7.60))]
# door: frame, leaf that swings outward, the golden garden behind
o = lattice("dfr", [(DX - DW - .10, DX - DW + .02), (DX + DW - .02, DX + DW + .10)], [(2.06, 2.18)], YW - .06, YW + .17, WT, "noline"); _hull(o, .012, taper=0); LF = _em("leaf"); LF.location = (DX - DW + .025, YW + .12, 0); hb("lfd", 2 * DW - .05, .06, 2.03, (DW - .025, 0, 1.03), gm("dor", "#ff9a3a", gloss=.2), .01, .012, LF); [hb(f"lfp{z}", .56, .02, h_, (DW - .025, -.035, z), gm("dor2", "#ffb868"), .008, .008, LF) for z, h_ in ((.55, .62),)]; q = hb("lfg", .56, .02, .62, (DW - .025, -.035, 1.45), T.flat("gb_dgl", "#ffe9a0", 1.1), .008, .009, LF); ell_("lfk", (.034,) * 3, (.84, -.06, .98), GOLDM, .009, LF, None, 18, 12)
q = box("gar", 5.0, .05, 4.2, (DX + .3, YW + 3.0, 1.55), emit_tex("gb_garm", tex("gb_gar", (1200, 1010), garden), 1.12), 0, c="noline"); uvplane(q); q.visible_shadow = False
strip("ghl", YW + 2.55, [-1.2 + .3 * i for i in range(22)], lambda x: .75 + .22 * math.sin(x * 1.3 + 1), gm("ghl", "#f0a848", shade=(.66, .54, .76)), .014, .25, 3); wb("glw", 5, 1.4, .1, (DX + .3, YW + 2.1, -.050), gm("glw", "#9aba48"), None, c="noline"); tree("gt0", DX - .42, YW + 2.35, .62, "#e0522e"); tree("gt1", DX + .78, YW + 2.2, .70, "#f2b02a"); cloud("gcl", (DX + .1, YW + 2.88, 2.35), .42)
[CK.prism(f"gfc{i}", [(DX - .9 + .17 * i - .035, 0), (DX - .9 + .17 * i + .035, 0), (DX - .9 + .17 * i + .035, .40), (DX - .9 + .17 * i, .46), (DX - .9 + .17 * i - .035, .40)], YW + 1.75, .025, WT, None, .008) for i in range(13) if i not in (5, 6)]
wb("gfl", 5, 3.0, .1, (DX + .3, YW + 1.6, -.065), gm("gfl", "#e8d0a0"), None, c="noline"); LT = T.point("doorlight", (DX, YW + .9, 1.5), "#ffd070", 0, .5)
# hooks with the coat, console with bag and lamp, plant, rollator, photographs, clock
hb("hk", 1.05, .05, .13, (.05, YW - .02, 1.04), gm("rail", "#e8a050", gloss=.4), .01, .010); [(hrod(f"hkp{i}", V((x, YW - .02, 1.03)), V((x, YW - .12, 1.05)), .013, GOLDM, .006), ell_(f"hkk{i}", (.022,) * 3, (x, YW - .125, 1.052), GOLDM, .006)) for i, x in enumerate((-.36, .02, .40))]
SC = Skin("scarf", 5, 14, [gm("scf", "#ffc23a")], closed=False, ol=.008, t=.014); SC.set(np.array([[(-.36 + .05 * (i - 2) * (.45 + .55 * min(1, j / 4)), YW - .145 - .02 * math.cos(i * 1.6), 1.05 - .038 * j) for i in range(5)] for j in range(14)]))
CX, CT = .98, .62; WD = gm("wood", "#9a5636", gloss=.3); hb("cot", .62, .30, .05, (CX, YW - .19, CT - .025), WD, .012, .010); hb("cob", .54, .24, .12, (CX, YW - .19, CT - .11), WD, .01, .009); ell_("cok", (.018,) * 3, (CX, YW - .325, CT - .11), GOLDM, .006); [hrod(f"col{a}{b}", V((CX + a * .25, YW - .19 + b * .09, CT - .06)), V((CX + a * .27, YW - .19 + b * .10, 0)), .020, WD, .008) for a in (-1, 1) for b in (-1, 1)]
lth("lmb", [(0, CT), (.075, CT), (.070, CT + .02), (.03, CT + .05), (.018, CT + .22), (0, CT + .22)], GOLDM, (CX + .21, YW - .15, 0), .008); q = lth("lms", [(.13, CT + .20), (.075, CT + .40), (.068, CT + .40), (.12, CT + .20)], T.flat("gb_lsh", "#ffe9a0", 1.15), (CX + .21, YW - .15, 0), .010); q.visible_shadow = False; T.point("lamp", (CX + .21, YW - .45, CT + .42), "#ffd080", 9, .2)
lth("pot", [(0, 0), (.15, 0), (.19, .30), (.21, .31), (.21, .35), (.17, .35), (0, .33)], gm("pot", "#ffb52e", gloss=.3), (-1.15, YW - .30, 0), .010); [ell_(f"plf{i}", (.055, .022, .27), (-1.15 + .20 * math.sin(a), YW - .30 + .06 * math.cos(3 * a), .62 + .12 * math.cos(a)), gm("plnt", "#3fa85a"), .009, None, (0, a, 0), 16, 12) for i, a in enumerate((-1.0, -.6, -.2, .2, .6, 1.0))]
PX = (DX + .96, 4.15, 5.33, 6.72); framed("ph0", famtex("kids"), .42, .50, (PX[0], YW, 1.24), "#ffc62e"); framed("ph1", famtex("teens"), .56, .667, (PX[1], YW, 1.24), "#ff7a4a"); framed("ph2", famtex("mid"), .56, .667, (PX[2], YW, 1.24), "#8a5ac8"); framed("ph3", famtex("grey"), .70, .833, (PX[3], YW, 1.26), "#ffc62e")
CL = _em("clk"); CL.location = (6.02, YW - .02, 1.52); lth("clkb", [(0, 0), (.19, 0), (.19, .05), (.165, .06), (0, .06)], gm("clkr", "#e8483a", gloss=.4), (0, 0, 0), .010, CL, 40, rot=X90); lth("clkf", [(0, .061), (.155, .061), (.155, .066), (0, .066)], gm("clkf", "#fffaf0"), (0, 0, 0), 0, CL, 40, rot=X90); [ell_(f"ckt{i}", (.010, .006, .010), (.125 * math.cos(i * math.pi / 6), -.068, .125 * math.sin(i * math.pi / 6)), INKT, 0, CL, None, 10, 6) for i in range(12)]; HM, HH = _em("chm"), _em("chh")
for e, l, w_, y in ((HM, .115, .010, -.080), (HH, .075, .014, -.074)): e.parent = CL; e.location = (0, y, 0); hrod(e.name + "r", V((0, 0, -.02)), V((0, 0, l)), w_ * .7, INKT, 0, e)
for i, x in enumerate((-1.6, 1.0, 4.9, 7.6)): lth(f"cl{i}", [(0, H - .16), (.20, H - .13), (.24, H - .04), (.10, H + .0), (0, H)], T.flat("gb_cl", "#fff0c0", 1.15), (x, -.1, 0), .010).visible_shadow = False
for i, x in enumerate((3.52, 7.7)): lth(f"vs{i}", [(0, 0), (.13, 0), (.17, .20), (.11, .42), (.13, .50), (.10, .50), (0, .45)], gm("vs" + str(i), ("#e8486a", "#5a8ae0")[i], gloss=.4), (x + .02, YW - .22, 0), .010); [(hrod(f"vst{i}{j}", V((x + .02, YW - .22, .45)), V((x + .02 + .16 * a, YW - .22, .74 + .05 * (j % 2))), .010, gm("plnt", "#3fa85a"), .005), setattr(flower(f"vsf{i}{j}", (x + .02 + .16 * a, YW - .25, .76 + .05 * (j % 2)), ("#ffd23f", "#ff8a3a", "#ffffff")[j], 1.05), "rotation_euler", (-.2, 0, 0))) for j, a in enumerate((-.8, .05, .85))]
finish_uv()
RO = lady(coat=False); RO.co.vis(True); [vis(q, True) for q in RO.bt]; BG = handbag(); BG0 = V((CX - .10, YW - .20, CT + .288)); LR = [leafo(f"lr{i}", LEAFC[(i * 2) % 5], 1.15) for i in range(7)]; LF_ = [leafo(f"lf{i}", LEAFC[i], 1.0) for i in range(5)]
HY = YW - .27                                                                                  # where the coat hangs
def coat(k, gap, mis, flare=0., sway=(0, 0), lean=0.):
    """k 0 = hangs on its hook, 1 = on her shoulders"""
    a = RO.yaw * (1 - k); G = RO.co.pts(gap=gap, mis=mis, flare=flare, sway=sway, lean=lean * k); s = RO.ch.scale; d = V((.02 - RO.x, HY - RO.y, 0)); d = Matrix.Rotation(-RO.yaw, 3, "Z") @ d / s * (1 - k); c, q = math.cos(-a), math.sin(-a); X, Y = G[..., 0].copy(), G[..., 1].copy(); G[..., 0] = c * X - q * Y + d.x; G[..., 1] = q * X + c * Y + d.y; G[..., 2] += .13 * (1 - k); RO.co.set(G); RO.buttons_(gap, mis)
def anim(f):
    p1 = path([(-1.35, .30), (-.55, .28), (.02, .30)], 478, 507, f); p2 = path([(.02, .42), (.55, .50), (1.35, .40), (DX, .72)], 550, 579, f); out = path([(DX, .72), (DX, 1.6), (DX + .1, 2.6), (DX + 1.2, 3.2)], 634, 668, f)
    if f < 507: x, y, yaw, d, m = p1[0], p1[1], p1[2], p1[3], p1[4]; yaw = lerp(yaw * .72, 0, ss((f - 497) / 10)); m *= 1
    elif f < 550: x, y, yaw, d, m = .02, lerp(.30, .56, ss((f - 508) / 13)) - .14 * ss((f - 534) / 14), 0, 0, bump(f, 514, 7) * .6; d = (y - .3) * 1.
    elif f < 634: x, y, yaw, d, m = p2; yaw = lerp(0, yaw, ss((f - 547) / 8)) * (1 - ss((f - 572) / 11)); m = m if f < 579 else 0
    else: x, y, yaw, d, m = out; yaw = lerp(0, 180, ss((f - 632) / 10)) if f < 652 else 180 - 60 * ss((f - 654) / 10)
    kw = ss((f - 511) / 12); gap = 1 - ss((f - 521) / 13); mis = .032 * ss((f - 541) / 7); RO.at(x, y, yaw); sw = .035 * math.sin(d / RO.ch.scale / .48 * math.tau) * m; coat(1 if f > 524 else kw, gap, mis, .05 * bump(f, 527, 9), (sw + .008 * math.sin(f * .12), .03 * m), .05 * m)
    # hands: hold the edges, close them, buttons, bag, talk
    e0 = RO.co.g.at(.02, .22, .012)[0]; e1 = RO.co.g.at(.98, .22, .012)[0]; nat = lambda s: V((s * .24, -.03, .54)); hold = ss((f - 514) / 7) * (1 - ss((f - 535) / 5)); LH, RH = nat(1).lerp(V(e1), hold), nat(-1).lerp(V(e0), hold)
    think = ss((f - 496) / 7) * (1 - ss((f - 510) / 5)); RH = RH.lerp(V((-.10, -.27, .90)), think)
    bu = ss((f - 535) / 5) * (1 - ss((f - 550) / 5)); zb = key(f, (535, .56), (541, .56), (546, .68), (551, .68)); LH = LH.lerp(V((.035, -.235 - .01 * math.sin(f * 1.3), zb)), bu); RH = RH.lerp(V((-.040, -.235 + .01 * math.sin(f * 1.3), zb - .01)), bu)
    # bag: lies on the console, is lifted by the left hand while she passes, changes to the right hand in front of her
    tk = ss((f - 553) / 5) * (1 - ss((f - 561) / 6)); hold2 = f >= 559; LW = V(RO.loc(BG0)); LH = LH.lerp(LW, tk if f < 559 else tk) if f < 559 else V(RO.loc(BG0)).lerp(nat(1), ss((f - 559) / 7)) if f < 572 else LH
    sp = ss((f - 576) / 6) * (1 - ss((f - 588) / 7)); LH = LH.lerp(V((.028, -.25, .62)), sp); RH = RH.lerp(V((-.028, -.25, .62)), sp)
    push = ss((f - 562) / 5) * (1 - ss((f - 574) / 5)); RH = RH.lerp(V((-.16, -.34, .82)), push)
    tl = ss((f - 592) / 5) * (1 - ss((f - 606) / 6)); LH = LH.lerp(V((.33, -.10, .92 + .03 * math.sin(f * .6))), tl); pt = ss((f - 611) / 6) * (1 - ss((f - 630) / 6)); LH = LH.lerp(V((.46, .02, 1.02 + .012 * math.sin(f * .7))), pt)
    ex = "smile" if f < 496 else "cc_whistle" if f < 508 else "gr_awe" if f < 522 else "happy" if f < 535 else "rk_peek" if f < 550 else "ip_sly" if f < 578 else talk(f, "ip_sly", "gr_awe", 583, 594, 5) if f < 596 else "bs_want" if f < 608 else talk(f, "rm_adore", "happy", 614, 634, 5)
    RO.pose(f, expr=ex, armL=tuple(LH), armR=tuple(RH), legs=[tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(d / .48 / RO.ch.scale, .24, .05), ((.085, 0, 0), (-.085, 0, 0)))], bob=.012 * abs(math.sin(d / .48 * math.tau)) * m, lean=.05 * m + .06 * bu, look=(1 if f < 496 else 0 if f < 611 else 1 if f < 632 else 0), head_yaw=key(f, (485, -.50), (496, -.45), (503, -.25), (512, .10), (522, 0), (550, 0), (557, -.75), (570, -.75), (580, 0), (590, .08), (598, .30), (606, 0), (613, .32), (622, .10), (631, .30), (638, 0)), head_nod=key(f, (485, 0.), (534, 0), (539, .24), (549, .24), (553, 0), (578, 0), (590, -.05), (597, .05), (606, -.05), (640, 0)), head_tilt=.05 * math.sin(f * .12) + .10 * bump(f, 597, 8) + .12 * bump(f, 620, 10), squash=1 - .04 * bump(f, 599, 4) + .02 * math.sin(f * .16))
    RO.dr.pose(lean=.05 * m + .06 * bu, sway=(sw, .03 * m)); vis(RO.ch.root, f < 667)
    hL, hR = hw(RO, "L"), hw(RO, "R"); BG.location = BG0 if not hold2 else hL.lerp(hR, ss((f - 582) / 5)); a_ = D2(90) * 0 if not hold2 else RO.yaw; BG.rotation_euler = (0, .16 * math.sin(f * .25) * ss((f - 560) / 6) * (.4 + m), lerp(0, a_, ss((f - 559) / 6)))
    op = ss((f - 563) / 14); LF.rotation_euler = (0, 0, D2(98) * op); LT.data.energy = 150 * op
    for i, o in enumerate(LF_):                                                               # leaves blow in through the open door and settle
        u = clamp((f - 570 - 5 * i) / 46); a = V((DX - .5 + .25 * i, YW + 2.0, 3.0 + .1 * i)); b = V((DX + (-.55, .62, -.25, .40, -.80)[i], (-.10, .10, -.35, -.25, .25)[i], .030)); o.location = a.lerp(b, .5 * u + .5 * ss(u)) + V((.12 * math.sin(u * 9 + i) * (1 - u), 0, .25 * math.sin(u * math.pi) * (.5 + .5 * math.sin(u * 7 + i)))); o.rotation_euler = (lerp(u * 9, math.pi / 2 + 4 * math.pi, ss(u)), 0, i + 2 * u)
    for i, o in enumerate(LR):
        q = lambda f: gpos(clamp(f, 640, 735), PATH)[3]; x = q(f - 5) + (-.42, .30, -.10, .46, -.28, .10, .60)[i] + .16 * math.sin(f * .05 + 2 * i) + 1.9 * (ss((646 - f) / 40) if f < 646 else 0); o.location = (x, YW - .34 - .05 * (i % 3), .58 + .05 * (i % 3) + .10 * math.sin(f * .11 + 1.7 * i)); o.rotation_euler = (.5 * math.sin(f * .13 + i), f * .10 + i, .6 * math.sin(f * .09 + 2 * i)); vis(o, f > 625)
    t = ss((f - 655) / 60) * 60 + (f - 485) * .02; HM.rotation_euler = (0, t, 0); HH.rotation_euler = (0, .8 + t / 12, 0)
    glide(f, PATH, 0, 9, V(gpos(f, PATH)[3:6]))
PATH = [(485, (-1.05, -2.60, 1.42), (-.80, .6, 1.02), 46), (504, (-.25, -1.85, 1.24), (-.06, .5, 1.02), 46), (522, (-.02, -1.90, 1.16), (.05, .6, .92), 46), (540, (.08, -1.62, 1.12), (.08, .6, .84), 46), (553, (.38, -1.95, 1.20), (.40, .7, .90), 47), (568, (1.30, -2.35, 1.24), (1.42, .9, 1.00), 48), (584, (1.95, -1.75, 1.26), (2.02, .8, 1.04), 47), (600, (2.12, -1.35, 1.22), (2.10, .9, 1.04), 47), (615, (2.46, -1.95, 1.22), (2.44, 1.0, 1.06), 48), (630, (2.62, -1.75, 1.22), (2.60, 1.1, 1.10), 47), (650, (2.98, -.42, 1.26), (3.01, 1.1, 1.20), 44), (658, (3.10, -.40, 1.26), (3.16, 1.1, 1.20), 44), (675, (4.08, -.68, 1.27), (4.15, 1.1, 1.20), 44), (694, (5.24, -.68, 1.27), (5.34, 1.1, 1.22), 44), (715, (6.55, -.90, 1.28), (6.68, 1.1, 1.24), 45), (735, (6.70, -.52, 1.28), (6.72, 1.1, 1.24), 44)]
if __name__ == "__main__": go(anim)
