# The records hall, warm evening sun: the storybook shuts, the experts search the shelves, the PYGG drawer is empty. 341-491 "One small problem. Word experts searched the old books. They found no pygg jars with a Y."
import os, sys; os.environ["BLIGHT"] = "golden"
from kit import *
from kit import _em, _hull, _cyl
F0, F1 = 341, 491; SLAM = 354; PLAND = 364; HIT = (391, 404, 416); PULL = 437; XE = 4.3; YW = 1.15; TOP = .62
# ---------------- floor, shelves (painted books, real boards), drawers, windows
fl = T.box("floor", (40, 14, .1), (4, -2.2, -.05), T.toon("ha_fl", "#ffffff", tex=P.planks("ha_floor", "#b5653a", "#6a3426", 6, vertical=False, size=512), shadow=SH)); T.uv_box(fl, 1.8)
def rug(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#c23a4a"); d.rectangle((0, 24, w, 44), fill="#ffc85a"); d.rectangle((0, h - 44, w, h - 24), fill="#ffc85a"); [d.polygon([(x, h / 2 - 60), (x + 50, h / 2), (x, h / 2 + 60), (x - 50, h / 2)], outline="#ffc85a", fill="#a82a40", width=8) for x in range(64, w, 128)]
r_ = T.box("rug", (24, 1.7, .012), (4, -.35, .006), T.toon("ha_rug", "#ffffff", tex=tex("ha_rug", (1024, 512), rug), shadow=SH)); T.uv_box(r_, 1.7)
WD = mk("hallwood", "#9a4a2c", shade=(.62, .46, .66)); WDL = mk("hallwoodl", "#c46a3a", shade=(.64, .48, .66)); BC = ("#d8463c", "#2f8f8a", "#e8a03a", "#5a4fb0", "#4f9a4a", "#c86a9a", "#3f6fb0", "#f0d9a0")
def books(d, S, seed):
    w, h = S; R = random.Random(seed); d.rectangle((0, 0, w, h), fill="#4a2030"); x = 6
    while x < w - 20:
        t = min(R.randint(34, 76), w - 6 - x); q = R.uniform(.66, .92) * h; c = R.choice(BC); d.rectangle((x, h - q, x + t, h), fill=c, outline=INK, width=6); e = R.choice(("#ffe2a0", "#fff6e0", "#ffc23a"))
        if t > 40: [d.rectangle((x + 6, h - q + z, x + t - 6, h - q + z + 9), fill=e) for z in (26, 44, q - 50)]; d.rectangle((x + t * .3, h - q * .62, x + t * .7, h - q * .42), fill=e)
        x += t + (R.randint(26, 60) if R.random() < .10 else 0)
BKM = [T.toon(f"ha_bk{i}", "#ffffff", tex=tex(f"ha_books{i}", (1200, 300), lambda d, S, i=i: books(d, S, 20 + i)), shadow=SH, ao=False) for i in range(5)]
def drw(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#33204a")
    for i in range(5):
        for j in range(2): x, y = i * w / 5, j * h / 2; d.rounded_rectangle((x + 8, y + 8, x + w / 5 - 8, y + h / 2 - 8), 10, fill="#7354a8", outline=INK, width=6); d.line((x + 20, y + 20, x + w / 5 - 20, y + 20), fill="#9a7bd0", width=6); d.rectangle((x + w * .055, y + h * .10, x + w * .145, y + h * .22), fill="#fff0cc", outline=INK, width=5); d.ellipse((x + w * .1 - 15, y + h * .31, x + w * .1 + 15, y + h * .31 + 30), fill="#ffc23a", outline=INK, width=5)
DRM = T.toon("ha_dr", "#ffffff", tex=tex("ha_drawers", (1500, 620), drw), shadow=SH, ao=False)
def plane(n, x0, x1, z0, z1, y, m, c="world"):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new(); f = bm.faces.new([bm.verts.new(p) for p in ((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1))])
    for l, q in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
    return T.mesh_obj(n, bm, m, c, smooth=False)
WINX = (-1.62, .55, 7.6); DH = 1.36; bays = [(-6.6, -4.4), (-4.4, -2.2), (-1.04, -.03), (1.13, 2.34), (2.34, 3.55), (3.55, 5.07), (5.07, 7.02), (8.18, 10.4), (10.4, 12.6)]; k_ = 0; DX, DZ = XE + .06, 1.19
hole = (DX - .24, DX + .24, DZ - .17, DZ + .17)
for i, (a, b) in enumerate(bays):
    plane(f"drb{i}", a + .05, b - .05, .10, DH - .04 if not a < DX < b else DZ - .17, YW, DRM)
    if a < DX < b: plane("drbl", a + .05, hole[0], hole[2], DH, YW, tn("hdr", "#7354a8")); plane("drbr", hole[1], b - .05, hole[2], DH, YW, tn("hdr", "#7354a8"))
    box(f"bd{i}", b - a, .40, .06, ((a + b) / 2, YW + .12, DH + .03), WDL, .01, c=W); box(f"bs{i}", b - a, .16, .10, ((a + b) / 2, YW + .02, .05), WD, .01, c=W)
    for j in range(5): z = DH + .06 + .47 * j; plane(f"bk{i}{j}", a + .05, b - .05, z, z + .42, YW + .12, BKM[k_ % 5]); k_ += 1; box(f"sb{i}{j}", b - a, .34, .05, ((a + b) / 2, YW + .14, z + .445), WD, .008, c=W)
    for x in (a, b): box(f"pl{i}{x}", .11, .42, 4.0, (x, YW + .10, 2.0), WDL, .012, c=W); box(f"pc{i}{x}", .18, .48, .10, (x, YW + .10, 2.62), COVD, .012, c=W)
def pane(d, S):
    w, h = S
    for y in range(h): q = y / h; d.line((0, y, w, y), fill=(255, int(lerp(196, 240, q)), int(lerp(92, 176, q))))
    d.ellipse((w * .25, h * .30, w * .75, h * .30 + w * .5), fill="#fffbe0"); d.ellipse((-w * .4, h * .80, w * .8, h * 1.3), fill="#e88a4a"); d.ellipse((w * .3, h * .84, w * 1.5, h * 1.4), fill="#f0a85a")
PNM = emit_tex("ha_pane", tex("ha_pane", (400, 900), pane)); FRW = mk("hfr", "#f3d9a8", shade=(.70, .58, .76))
for i, x in enumerate(WINX):
    plane(f"wn{i}", x - .54, x + .54, .75, 4.0, YW + .25, PNM); box(f"wl{i}", 1.16, .2, .75, (x, YW + .10, .375), WDL, .01, c=W); box(f"wi{i}", 1.16, .34, .06, (x, YW + .03, .78), FRW, .01, c=W)
    for u in (-.18, .18): box(f"wv{i}{u}", .04, .06, 3.3, (x + u, YW + .20, 2.4), FRW, .006, c=W)
    for z in (1.35, 1.95, 2.55, 3.15): box(f"wh{i}{z}", 1.08, .06, .04, (x, YW + .20, z), FRW, .006, c=W)
    for s in (-1, 1): box(f"wj{i}{s}", .07, .30, 3.4, (x + s * .55, YW + .08, 2.45), FRW, .008, c=W); drape(f"hc{i}{s}", x + s * .58 - .12, x + s * .58 + .12, YW - .10, .80, 3.4, 2, .04, mk("hcur", "#2f8f7a", shade=(.58, .48, .70)))
    T.ell(f"glb{i}", (.17, .17, .17), (x - .22, YW - .02, 1.05), mk("hglobe", "#4aa6c8", gloss=.6), seg=24, rings=16); T.cyl(f"glc{i}", .09, .06, (x - .22, YW - .02, .84), GOLDW)
    T.cyl(f"vs{i}", .07, .22, (x + .26, YW - .02, .92), mk("hvase", "#e2566a", gloss=.4)); blob(f"vsg{i}", (.15, .13, .15), (x + .26, YW - .02, 1.14), mk("hgreen", "#5fae48"), W, 4)
rod("rail", V((1.18, YW - .24, 2.50)), V((13, YW - .24, 2.50)), .022, GLD)
# ---------------- book cart
CT = _em("cart"); q = box("cta", 1.32, .56, .055, (0, 0, TOP - .028), T.toon("ha_ct", "#ffffff", tex=P.planks("vl_table", "#a8583a", "#5a2a26", 5, vertical=False, size=1024), shadow=SH), .01); T.uv_box(q, .5); A(CT, q, .009)
A(CT, box("ctb", 1.26, .52, .045, (0, 0, .22), WDL, .01), .008); WHL = []
for sx in (-1, 1):
    for sy in (-1, 1): A(CT, box(f"ctl{sx}{sy}", .055, .055, TOP - .16, (sx * .61, sy * .23, .10 + (TOP - .16) / 2), WDL, .008), .007); w = _em(f"ctw{sx}{sy}"); w.parent = CT; w.location = (sx * .61, sy * .23, .07); A(w, _cyl(f"ctwo{sx}{sy}", .07, .045, (0, 0, 0), IRONP, X90), .006); A(w, box(f"ctwx{sx}{sy}", .09, .05, .02, (0, 0, 0), GOLD), 0); WHL.append(w)
A(CT, rod("cth", V((-.80, -.20, .80)), V((-.80, .20, .80)), .022, GOLD, c="noline"), .006); [A(CT, rod(f"cths{s}", V((-.64, s * .20, .60)), V((-.80, s * .20, .80)), .016, GOLD, c="noline"), .006) for s in (-1, 1)]
for i in range(9): b = closed_book(f"cb{i}", .06, .30 + .02 * (i % 3), .0, BC[i % 7]) if 0 else box(f"cb{i}", .075, .32, .25 + .03 * (i % 3), (-.48 + .105 * i, 0, .2425 + (.25 + .03 * (i % 3)) / 2), mk("cbk" + BC[(i * 3) % 7][1:], BC[(i * 3) % 7]), .006); A(CT, b, .006)
# ---------------- the storybook, small: K times the life-size one, gutter at BX
K = .1217; BX = -.09; BT, CTH = .036, .010; BL, BR = _em("bl"), _em("br"); HZ = CTH + BT
for s, e in ((-1, BL), (1, BR)): e.parent = CT; e.location = (BX, 0, TOP + HZ); A(e, box(f"bkc{s}", PW * K + .02, (PY1 - PY0) * K + .04, CTH, (s * (PW * K + .02) / 2, .03, -HZ + CTH / 2), COVR, .003), .006); q = box(f"bkp{s}", PW * K, (PY1 - PY0) * K, BT, (s * PW * K / 2, .036, -BT / 2 - .001), PAGEE); q.parent = e
GT = T.toon("vl_ground", "#ffffff", tex=tex("vl_ground", (2400, 1312), book_ground), shadow=(.70, .62, .86))
for s, e in ((-1, BL), (1, BR)):
    q = plane(f"bpg{s}", min(0, s * PW * K), max(0, s * PW * K), 0, (PY1 - PY0) * K, 0, GT, "noline"); q.rotation_euler = (-math.pi / 2, 0, 0); q.location = (0, PY0 * K, .001); q.parent = e
    for l in q.data.uv_layers[0].data: l.uv[0] = .5 * l.uv[0] + (.5 if s > 0 else 0)
CD = []   # folding cards: (hinge, delay)
def pop(e, o, x, y, d=0): h = _em(o.name + "_h"); h.parent = e; h.location = (x * K, y * K, .003 + .0012 * len(CD)); o.parent = h; o.scale = (K,) * 3; CD.append((h, d)); return h
def skp(d, P_, k):   # the same picture as the last village frame: hills, rainbow, puffy clouds, smiling sun
    (x0, y1), (x1, y0) = P_(-PW, 0), P_(PW, 5.4); el = lambda x, z, a, b, c, **q: d.ellipse((*P_(x - a, z + b), *P_(x + a, z - b)), fill=c, **q)
    for y in range(int(y1 - y0) + 2): q = clamp(y / (y1 - y0)); d.line((x0, y0 + y, x1, y0 + y), fill=(int(lerp(50, 150, q)), int(lerp(158, 222, q)), int(lerp(236, 250, q))))
    [el((abs(math.sin(i * 12.9898)) * 4375.85) % 1 * 2 * PW - PW, 1.9 + (abs(math.sin(i * 78.233)) * 2543.31) % 1 * 2.6, .022, .022, "#ffffff") for i in range(60)]
    [el(x, z, a, b, c) for x, z, a, b, c in ((-2.3, .2, 1.9, 2.05, "#5fd0a4"), (2.9, .1, 1.9, 1.85, "#5fd0a4"), (.2, .1, 1.5, 1.45, "#8fdcae"))]
    [el(1.02, 1.30, 1.36 - .11 * i, 1.36 - .11 * i, c) for i, c in enumerate(("#ffffff", "#f4574e", "#ff9a3c", "#ffe04a", "#5fcf62", "#4aa8f0", "#9a6ae0", "#a8e4f6"))]
    d.rectangle((*P_(-PW, 1.12), *P_(PW, 0)), fill="#79cf6a")
    for x, z, r in ((-1.45, 3.35, .36), (1.35, 3.55, .30), (.30, 2.95, .40), (2.95, 2.95, .34), (-3.1, 2.75, .34)): [el(x + a * r, z + b * r, c * r, c * r * .86, "#ffffff") for a, b, c in ((-1.1, -.1, .62), (-.35, .25, .85), (.5, .15, .78), (1.2, -.12, .55), (0, -.25, .8))]
    d.polygon([P_(-.40 + (.44 if i % 2 else .35) * math.cos(D2(i * 11.25)), 3.98 + (.44 if i % 2 else .35) * math.sin(D2(i * 11.25))) for i in range(32)], fill="#ffb52e"); el(-.40, 3.98, .31, .31, "#ffd84a"); d.arc((*P_(-.52, 4.0), *P_(-.28, 3.82)), 20, 160, fill=INK, width=5); [el(-.40 + q * .11, 4.03, .022, .035, INK) for q in (-1, 1)]
for s, e in ((-1, BL), (1, BR)):
    pts = [(-PW + .1, 0), (0, 0)] if s < 0 else [(0, 0), (PW - .1, 0)]; pts += [(x, 4.55 + .16 * abs(math.sin(math.pi * (x + PW) * 1.05)) + .5 * math.cos(x / PW * 1.5)) for x in [(0 if s < 0 else PW - .1) - (PW - .1) * i / 14 for i in range(15)]]
    pop(e, card(f"mvt{s}", pts, skp, None, .05, 1100, .035, ol=.05), 0, PY1 - .05, 0)
for i, (x, y, w, h, c, r) in enumerate(((-3.05, 1.55, .95, .92, "#ffd98a", "#e2566a"), (-1.95, 1.72, .80, 1.10, "#ffb59a", "#5a78d8"), (-.95, 1.52, .86, .80, "#fff0c4", "#3fa38a"), (.85, 1.62, .84, 1.02, "#ffc6d0", "#8a5ac8"), (1.80, 1.74, .80, .84, "#d8ecff", "#e88a3a"), (3.0, 1.55, .95, 1.0, "#ffe08f", "#d8463c"))): pop(BL if x < 0 else BR, c_house(f"mh{i}", w * 1.15, h * 1.15, c, r, par=None, ol=.05), x, y, 1 + i % 2)
def pers(c, hc, jar):
    def dr(d, P_, k):
        el = lambda x, z, a, b, c, **q: d.ellipse((*P_(x - a, z + b), *P_(x + a, z - b)), fill=c, **q); d.rectangle((*P_(-1, 2), *P_(1, 0)), fill="#fffaf0")
        [d.line((P_(s * .07, .45), P_(s * .08, .03)), fill=INK, width=9) for s in (-1, 1)]; el(0, .64, .155, .27, c, outline=INK, width=6); el(0, 1.20, .27, .29, hc, outline=INK, width=7); el(0, 1.13, .23, .22, "#ffffff", outline=INK, width=4); [el(s * .08, 1.17, .024, .045, INK) for s in (-1, 1)]; d.chord((*P_(-.09, 1.12), *P_(.09, .97)), 0, 180, fill="#7a2438")
        if jar: [d.line((P_(s * .14, .72), P_(s * .20, .50)), fill=INK, width=8) for s in (-1, 1)]; el(0, .32, .24, .25, "#f0902e", outline=INK, width=6); d.rounded_rectangle((*P_(-.17, .60), *P_(.17, .50)), 8, fill="#ffb45a", outline=INK, width=5)
        else: [d.line((P_(s * .14, .74), P_(s * .26, .50)), fill=INK, width=8) for s in (-1, 1)]
    return dr
def man(jar): r = [(.31 * math.cos(D2(a)), 1.19 + .34 * math.sin(D2(a))) for a in range(-50, 231, 14)]; w = .27 if jar else .20; return [(-w, 0), (w, 0), (w + .02, .45), (w, .72)] + r + [(-w, .72), (-w - .02, .45)]
for i, (x, y, c, hc, jar) in enumerate(((-2.95, .3, "#b05ae8", "#ffd98a", 1), (-2.2, .3, "#3f7fe8", "#e8453a", 1), (-1.45, .3, "#e2466a", "#6fd8cc", 1), (1.12, .5, "#6fb83a", "#5a4fd0", 0), (2.1, .5, "#2f9d8a", "#f0b93a", 1))): pop(BL if x < 0 else BR, card(f"mq{i}", man(jar), pers(c, hc, jar), None, .03, 460, .03, ol=.04), x, y, 2)
def sgn(d, P_, k):   # the four letter tiles on their frame
    d.rectangle((*P_(-1, 2.4), *P_(1, 0)), fill="#8fdcae"); [d.rectangle((*P_(x - .05, 2.2), *P_(x + .05, 0)), fill="#d98a3e", outline=INK, width=4) for x in (-.76, .76)]; d.rectangle((*P_(-.84, 2.14), *P_(.84, 2.04)), fill="#e89a4a", outline=INK, width=4)
    for i, c in enumerate(("#f4574e", "#ffb52e", "#4aa8f0", "#9a6ae0")): x = -.525 + .35 * i; d.rectangle((*P_(x - .16, 1.96), *P_(x + .16, 1.50)), fill="#fff6dc", outline=c, width=9); d.text(P_(x, 1.72), "PYGG"[i], font=ImageFont.truetype(FONT, int(.36 * k)), fill="#33244a", anchor="mm")
pop(BR, card("mtl", [(-.84, 0), (-.68, 0), (-.68, 1.46), (.68, 1.46), (.68, 0), (.84, 0), (.84, 2.18), (-.84, 2.18)], sgn, None, .03, 800, .02, ol=.04), .92, 1.1, 1)
# cover plate that shows on top once the book is shut (it is the underside of the right half)
plt = picture("cvp", tex("ha_cover", (700, 780), lambda d, S: (d.rectangle((0, 0, *S), fill="#c8283c"), d.rectangle((30, 30, 670, 750), outline="#ffc23a", width=16), d.rectangle((58, 58, 642, 722), outline="#ffc23a", width=5))), PW * K, (PY1 - PY0) * K, (PW * K / 2, .036, -HZ - .004), BR, d=.002); plt.rotation_euler = (math.pi / 2, 0, 0)
# ---------------- ladder, drawer
LD = _em("lad"); lp = lambda s, z: V((s * .20, .52 + .125 * z, z))
for s in (-1, 1): A(LD, rod(f"ldr{s}", lp(s, .06), lp(s, 2.95), .026, WDL, c="noline"), .007); A(LD, _cyl(f"ldw{s}", .055, .04, (s * .20, .52, .055), IRONP, (0, math.pi / 2, 0)), .005)
RG = [.24 * i for i in range(1, 12)]; [A(LD, rod(f"ldg{i}", lp(-1, z), lp(1, z), .018, WDL, c="noline"), .006) for i, z in enumerate(RG)]
DW = _em("drw"); DM = mk("hdrf", "#8a66c4", shade=(.62, .52, .78)); DW.location = (DX, YW, DZ); A(DW, box("dwf", .47, .035, .33, (0, -.018, 0), DM, .012), .010); DD = tn("hdin", "#5f4590"); DDK = tn("hdink", "#46306e")
for n, s_, l_ in (("a", (.018, .62, .24), (-.20, .31, -.02)), ("b", (.018, .62, .24), (.20, .31, -.02)), ("d", (.42, .018, .24), (0, .61, -.02))): A(DW, box("dw" + n, *s_, l_, DD), .006)
q = box("dwc", .40, .62, .016, (0, .31, -.135), DDK); q.parent = DW; plane("dwbk", *hole, YW + .02, T.flat("hdark", "#2a1220"))
A(DW, box("dwl", .32, .012, .13, (0, -.040, .045), GOLD, .008), .006); picture("dwt", tex("ha_pygg", (600, 220), lambda d, S: (d.rectangle((0, 0, *S), fill="#fff6dc"), d.text((300, 112), "PYGG", font=ImageFont.truetype(FONT, 190), fill="#33244a", anchor="mm"))), .28, .10, (0, -.049, .045), DW); [A(DW, T.ell(f"dwk{s}", (.028, .028, .028), (s * .17, -.065, -.085), GOLD, c="noline", seg=16, rings=10), .006) for s in (-1, 1)]
finish_uv()
# ---------------- cast
E0, E1 = expert(0, "e0"), expert(1, "e1"); CP = Pig("cp", "clay", .17, wob=.035); PF = puffs(9); PF2 = puffs(7); MO, MW = moth(); TB = [closed_book(f"tb{i}", .34, .25, .078, c) for i, c in enumerate(("#3f6fb0", "#4f9a4a", "#c86a9a"))]; CF = confetti("cf", 26, 5); QM = qmark(); _hull(QM, .012, taper=0)
CXK = lambda f: XE * (.0 if f <= 376 else clamp(key(f, (376, 0.), (391, .16), (424, .80), (436, 1.), e=lambda u: u)))
def cxs(f): return sum(CXK(f + d) for d in range(-5, 6)) / 11      # smoothed: no jerk in the push
def exx(f): c = cxs(f); return c + lerp(.02, -.43, ss((f - 422) / 13))
def exy(f): return key(f, (345, .62), (350, .50), (366, .50), (376, .54), (424, .54), (434, .85), (446, .85), (455, .72))
DIST = [0.]; [DIST.append(DIST[-1] + math.hypot(exx(f) - exx(f - 1), exy(f) - exy(f - 1))) for f in range(F0 + 1, F1 + 2)]
def ldx(f): return max(1.45, cxs(f) + .62) if f < 420 else lerp(max(1.45, cxs(f) + .62), XE + .52, ss((f - 420) / 14))
def anim(f):
    for o in [*PF, *PF2, QM]: show(o, 0)
    w = math.sin(f * .3); c = cxs(f); CT.location = (c, 0, 0); [setattr(q, "rotation_euler", (0, c / .07, 0)) for q in WHL]; jig = .006 * math.sin(f * 1.7) * clamp((cxs(f + 1) - cxs(f)) / .06)
    # the book folds and slams
    for h, d in CD: u = clamp((f - 343 - d) / (6 - d * .5)) ** 2; h.rotation_euler = (math.pi / 2 * .985 * u, 0, 0)
    an = math.pi * key(f, (346, 0.), (SLAM, 1.), e=lambda u: u ** 2.2) if f < SLAM else math.pi - .10 * bump(f, SLAM + 3, 3); BR.rotation_euler = (0, -an, 0); [tagv(h, an < 3.0) for h, _ in CD]
    ed = V((BX + math.cos(an) * PW * K, .02, TOP + HZ + math.sin(an) * PW * K))
    # pig: out of the book, on the cover
    bt = TOP + 2 * HZ + .004; n = f - PLAND; tk = f - 355
    if tk < 0: CP.hide()
    else:
        u = clamp(tk / (PLAND - 355)); k = 1.15 * lerp(.25, 1, ss(u * 1.3)); z = bt + 4 * .34 * u * (1 - u); hop = sum(.05 * bump(f, h + 2, 4) for h in HIT); CP.at(c + lerp(BX, BX - .23, u), .0, z + hop + abs(jig), lerp(330, -32, u)); sq = 1 - .20 * math.exp(-n / 4.5) * math.cos(n * .8) if n >= 0 else 1.08
        hb = max((bump(f, h + 2, 5) for h in HIT)); ld = ss((f - 438) / 6) * (1 - ss((f - 471) / 5)); us = ss((f - 472) / 6)
        CP.pose(sq * (1 - .06 * hb), k=k, yaw=(26 * ld if f > 430 else 22 * bump(f, 398, 34)) + 16 * us, pitch=4 - 2 * us + 14 * ld + 8 * hb, tilt=3 * w, blink=max(pblink(f, 1, 47), hb > .6), brow="angry" if PLAND <= f < 384 else "up" if f < 452 else "sad" if f < 474 else "smug", look=(.7 * ld, .5 * ld), mouth="flat" if f < 474 else "smile")
    if SLAM <= f < SLAM + 22: pose_puffs(PF, (BX - .2, -.10, TOP + .06), .55, (f - SLAM) / 20, .06)
    for i, (o, a, b, d_) in enumerate(CF):
        t = f - SLAM; 
        if t <= 0 or t > 60: show(o, 0); continue
        s = 1 if i % 2 else -1; z = TOP + .06 + (.05 + .035 * b) * t - .0040 * t * t if t < 9 else TOP + .06 + (.05 + .035 * b) * 9 - .324 - .017 * (t - 9); x = BX - .2 + s * (.25 + .75 * a) * (1 - math.exp(-t / 9)); y = -.30 - .35 * d_; o.location = (x, y, max(.02, z)); o.rotation_euler = (t * .3 + i, t * .2, i); show(o, .7 * (1 - ss((t - 52) / 8)))
    # thrown books
    lx = ldx(f); zR = .96 - .24 * ss((f - 418) / 4) - .24 * ss((f - 428) / 4); zL = .96 - .48 * ss((f - 422) / 6); zH = 1.68 - .24 * ss((f - 420) / 4) - .24 * ss((f - 429) / 4); fz = (zR + zL) / 2 + .02; LD.location = (lx, 0, 0); ty = lp(0, fz).y - .10; hR0 = V((lx - .28, ty - .10, fz + .80)); hR = hR0.copy(); hL = V((lx + .20, lp(1, zH).y - .015, zH)); tw = 0
    for i, (b, h) in enumerate(zip(TB, HIT)):
        t = f - (h - 9); loc = V((.36 + .02 * (-1) ** i, .0, TOP + .001 + .079 * i)); slot = V((lx - .28, YW - .02, fz + .98)); up = V((lx - .26, ty - .20, fz + 1.02))
        if f < h - 17: b.location = (0, 0, -9); continue
        if t <= 0: u = ss((f - h + 17) / 7); b.location = slot.lerp(up, u) ; b.rotation_euler = (0, .5 * u, .3); hR = b.location + V((.05, .0, -.02)); tw = max(tw, 1 - u)
        elif f < h: u = t / 9; p0 = V((ldx(h - 9) - .26 - cxs(h - 9), up.y, .96 + 1.02)); q = p0.lerp(loc, u); q.z = lerp(p0.z, loc.z, u) + 4 * .16 * u * (1 - u); b.location = q + V((c, 0, 0)); b.rotation_euler = (0, .5 - .5 * u - math.tau * u, .3 + .1 * i); hR = hR.lerp(V((lx - .34, ty - .24, fz + .70)), 1 - u)
        else: m_ = .02 * bump(f, h + 2, 3); b.location = loc + V((c, 0, m_)); b.rotation_euler = (0, 0, .10 * (-1) ** i * (1 + i * .4))
    if any(0 <= f - h < 10 for h in HIT): h = [h for h in HIT if 0 <= f - h][-1]; pose_puffs(PF2, (c + .36, -.12, TOP + .08 * HIT.index(h)), .32, (f - h) / 10, .035)
    # man on the ladder
    lk = ss((f - 432) / 8); us = ss((f - 472) / 6); ex_ = lx - .08 * lk; E0.at(ex_, ty, lerp(-12 + 30 * tw, 26, lk), fz); hR = hR.lerp(V((DX + .235, YW - .42, DZ + .13)), lk * ss((f - 442) / 6))
    yr = E0.ch.root.rotation_euler.z
    def ft(sx, z, f, t0, n):          # foot on its rung, lifted off a little while it changes rungs
        off = .05 * bump(f, t0 + n / 2, n / 2) + (.05 * bump(f, 430, 2) if n == 4 else 0); wv = V((lx + sx, lp(0, z).y - .035 - off, z + .018)) - V((ex_, ty, fz)); return tuple(Matrix.Rotation(-yr, 3, "Z") @ wv)
    E0.pose(f, "smile" if f < 384 else "ck_strain" if any(-17 < f - h < -8 for h in HIT) else "grin" if f < 440 else "gr_awe" if f < 447 else "shock" if f < 456 else "rm_puzzle" if f < 474 else "pt_huh", nb=f > 446, armL=hL, armR=hR, head_nod=.30 * lk * (1 - us) + .10, head_yaw=.15 * lk * (1 - us) - .45 * us, head_tilt=.06 * w + .10 * us, legs=[ft(.075, zL, f, 422, 6), ft(-.075, zR, f, 418, 4)]); reach(f, E0, 'L', hL)
    # woman: shuts the book, pushes the cart, pulls the drawer
    x, y = exx(f), exy(f); i_ = f - F0; dd = DIST[i_]; sp = DIST[min(i_ + 1, len(DIST) - 1)] - dd; mv = clamp(sp / .03); yw = 46 * ss((f - 372) / 6) * (1 - ss((f - 422) / 10)); rs = -.42 * (1 - ss((f - 341) / 7))
    hc = V((x + .13, .27, TOP + .02)); hc2 = V((x - .10, .27, TOP + .02)); hold = ss((f - 376) / 4) * (1 - ss((f - 424) / 4)); restL, restR = V((x + .20, y - .12, .72)), V((x - .20, y - .12, .72)); hl, hr = restL.copy(), restR.copy()
    if f < 366: g = ss((f - 345) / 3) * (1 - ss((f - 357) / 6)); hl = restL.lerp(ed + V((0, .06, .02)) if f < SLAM else V((BX - .12, .16, bt + .01)), g); hr = restR.lerp(V((BX - .30, .22, TOP + .10)), g * ss((f - 350) / 4))
    hl = hl.lerp(hc, hold); hr = hr.lerp(hc2, hold)
    # drawer
    op = key(f, (PULL, 0.), (445, .50), (448, .46), (460, .47)) ; dip = .16 * op / .47; DW.location = (DX, YW - op, DZ - .05 * op / .47); DW.rotation_euler = (dip, 0, 0); kn = V((DX - .17, YW - op - .075, DZ - .085 - .05 * op / .47)); gd = ss((f - 432) / 5) * (1 - ss((f - 452) / 6)); hl = hl.lerp(kn, gd); eg = ss((f - 453) / 6); hl = hl.lerp(V((DX - .23, YW - .34, DZ + .13)), eg); shr = ss((f - 474) / 5); hr = hr.lerp(V((x - .30, y - .10, .98)), shr)
    if 434 < f < 450: reach(f, E1, "L", kn)
    if 382 < f < 420: reach(f, E1, "L", hc); reach(f, E1, "R", hc2)
    walk(E1, f, x, y, yw, dd, mv, armL=hl, armR=hr, expr="smile" if f < 350 else "angry" if f < SLAM else "bored" if f < PLAND - 5 else "confused" if f < 376 else "ck_strain" if f < 391 else "grin" if f < 424 else "neutral" if f < PULL else "ck_strain" if f < 444 else "gr_awe" if f < 455 else "worried" if f < 474 else "skeptical", nb=f > 448, head_nod=.16 + .05 * ss((f - 445) / 5) * (1 - us), head_yaw=.34 * ss((f - 443) / 5) * (1 - us), head_tilt=-.10 * us + .03 * w, lean=.10 * hold)
    if rs: E1.ch.root.location.z = rs
    # moth
    t = f - 446
    if 0 <= t < 46: a = t * .22; MO.location = V((DX + .02 + .13 * math.sin(a) - .10 * ss(t / 30), YW - .42 - .012 * t, DZ + .10 + .32 * (1 - math.exp(-t / 9)) + .035 * math.sin(t * .5) + .006 * t)); flap(MW, f); show(MO, 1.5 * ss(t / 4))
    else: show(MO, 0)
    if 444 <= f < 462: pose_puffs(PF, (DX, YW - .40, DZ + .06), .26, (f - 444) / 18, .03)
    fp = lambda: V((c - .2, -.1, .9)); ox = .10 * bump(f, 386, 13) + .13 * bump(f, 429, 13); bk = .45 * bump(f, 386, 14) + .40 * bump(f, 429, 15); tr = lambda dz: ((c + .22 + ox, -3.65 - bk, 1.86 + .1 * bk), (c + .15 + ox, .3, 1.20), 45)
    cams(f, [(341, 0, 376, (BX, 0 - 11.5 * K, TOP + HZ + 6.4 * K), (BX, .6 * K, TOP + HZ + 1.15 * K), 46, (-.02, -2.5, 1.70), (-.10, .1, .98), 45, 0, 5, fp, .1), (372, 18, 434, *tr(0), *tr(0), 0, 5, fp, 0), (428, 16, 492, (XE + .08, -2.95, 2.30), (XE + .03, .2, 1.02), 45, (XE + .03, -2.50, 2.34), (XE + .035, .2, 1.00), 45, 0, 5, lambda: V((XE, .2, 1.05)), .2)])
KICKS += [(SLAM, .8), (PLAND, .25), *((h, .3) for h in HIT), (445, .3)]
if __name__ == "__main__": run(anim, cut=False)
