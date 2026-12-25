# The legend, played as a pop-up storybook: paper village on the two pages of a giant open book. 101-340 "Long ago, people kept coins in jars of a clay called pygg, with a Y. Then a potter got confused, and made an actual pig. Lovely story."
import os, sys; os.environ["BLIGHT"] = "day"
from kit import *
from kit import _em, _hull, _cyl
F0 = 101; C1, C2, C3 = 141, 158, 171; LY, LG = 209, 215; PIGF = 295; TADA = 316
# ---------------- the open book: pages, page stack, cover, table around it
GT = T.toon("vl_ground", "#ffffff", tex=tex("vl_ground", (2400, 1312), book_ground), shadow=(.70, .62, .86)); LINEP = T.flat("vl_line", "#b98d5a")
def page(n, x0, x1):
    """one page, curling down into the gutter at x = 0"""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new(); m = 26; xs = [lerp(x0, x1, (i / m) ** (1.6 if x0 == 0 else 1)) if x0 == 0 else lerp(x1, x0, (i / m) ** 1.6) for i in range(m + 1)]; zf = lambda x: -.16 * math.exp(-abs(x) / .10); rows = [(bm.verts.new((x, PY0, zf(x))), bm.verts.new((x, PY1, zf(x)))) for x in xs]
    for (a, b), (c, d) in zip(rows, rows[1:]):
        f = bm.faces.new((a, c, d, b) if x0 == 0 else (c, a, b, d))
        for l in f.loops: l[uv].uv = ((l.vert.co.x + PW) / (2 * PW), (l.vert.co.y - PY0) / (PY1 - PY0))
    return T.mesh_obj(n, bm, GT, W)
page("pgR", 0, PW); page("pgL", -PW, 0)
for s in (-1, 1):
    b = T.box(f"stk{s}", (PW - .02, PY1 - PY0, .34), (s * PW / 2, (PY0 + PY1) / 2, -.35), PAGEE); T.box(f"cov{s}", (PW + .16, PY1 - PY0 + .36, .08), (s * (PW + .16) / 2, (PY0 + PY1) / 2, -.56), COVR)
    for i in range(6): T.box(f"stl{s}{i}", (PW - .01, .006, .010), (s * PW / 2, PY0 - .004, -.22 - .05 * i), LINEP); T.box(f"stm{s}{i}", (.006, PY1 - PY0, .010), (s * (PW + .002), (PY0 + PY1) / 2, -.22 - .05 * i), LINEP)
tb = T.box("table", (60, 40, .2), (0, 4, -.70), T.toon("vl_table", "#ffffff", tex=P.planks("vl_table", "#a8583a", "#5a2a26", 5, vertical=False, size=1024), shadow=SH)); T.uv_box(tb, 3.2)
# far behind the book: the big shelves of the hall, only seen when the camera pulls back
R = random.Random(8); BC = ("#d8463c", "#2f8f8a", "#e8a03a", "#5a4fb0", "#4f9a4a", "#c86a9a", "#3f6fb0"); mb = {c: MB() for c in BC}; sh = MB()
for j in range(9):
    z = -.6 + 1.5 * j; sh.box((40, 1.2, .16), (0, 12.6, z)); x = -20
    while x < 20: t = R.uniform(.16, .40); h = R.uniform(.85, 1.25); mb[R.choice(BC)].box((t, .8, h), (x + t / 2, 12.4, z + .08 + h / 2)); x += t + .02
sh.obj("shv", T.toon("vl_shelf", "#8a4a2e", shadow=SH), FAR); [m.obj("sb" + c[1:], T.toon("vlb" + c[1:], c, shadow=SH), FAR) for c, m in mb.items()]; T.box("shb", (40, .2, 16), (0, 13.3, 6), T.toon("vl_shb", "#4a2434", shadow=SH), c=FAR)
# paper sky: a tall folded panel standing on the far edge of the pages
def skyp(d, P_, k):
    (x0, y1), (x1, y0) = P_(-PW, 0), P_(PW, 5.4); w, h = x1 - x0, y1 - y0
    for y in range(int(h) + 2): q = clamp(y / h); d.line((x0, y0 + y, x1, y0 + y), fill=(int(lerp(60, 190, q)), int(lerp(158, 232, q)), int(lerp(240, 250, q))))
    for i in range(14): x = x0 + w * (i + .5) / 14; d.line((x, y0, x, y1), fill=(255, 255, 255) if i % 2 else (70, 160, 235), width=3)
    R = random.Random(4); [d.ellipse((x - r, y - r, x + r, y + r), fill="#d8f2ff") for x, y, r in ((x0 + R.uniform(0, w), y0 + R.uniform(0, h * .8), R.uniform(3, 9)) for _ in range(160))]
def skyo(): return [(-PW + .1, 0), (PW - .1, 0)] + [(PW - .1 - (2 * PW - .2) * i / 28, 4.55 + .16 * abs(math.sin(math.pi * i / 4)) + .5 * math.sin(math.pi * i / 28)) for i in range(29)]
SKYC = card("sky", skyo(), skyp, None, .05, 1500, .07, W, 0); SKYC.location = (0, PY1 - .05, 0)
def hill(n, w, h, col, dk, loc, sd):
    pts = [(-w / 2, 0), (w / 2, 0)] + [(w / 2 - w * i / 30, h * (.18 + .82 * math.sin(math.pi * i / 30) ** .8)) for i in range(31)]
    def dr(d, P_, k):
        d.polygon([P_(*p) for p in pts], fill=col); R = random.Random(sd)
        for i in range(5): q = [P_(-w / 2 + w * j / 20, h * (.12 + .16 * i) + .05 * math.sin(j * .9 + i)) for j in range(21)]; d.line(q, fill=dk, width=8, joint="curve")
    o = card(n, pts, dr, None, .04, 900, .045, W, 0); o.location = loc
hill("h0", 4.4, 1.9, "#6fc3b0", "#58ab98", (-1.9, 2.12, 0), 1); hill("h1", 4.2, 1.6, "#7fce8a", "#66b872", (1.7, 2.02, 0), 2); hill("h2", 3.2, 1.05, "#a5d85f", "#8bc048", (-.2, 1.90, 0), 3)
HS = []
for i, (x, y, w, h, c, r) in enumerate(((-3.05, 1.55, .95, .92, "#ffd98a", "#e2566a"), (-1.95, 1.72, .80, 1.10, "#ffb59a", "#5a78d8"), (-.95, 1.52, .86, .80, "#fff0c4", "#3fa38a"), (.85, 1.62, .84, 1.02, "#ffc6d0", "#8a5ac8"), (1.80, 1.74, .80, .84, "#d8ecff", "#e88a3a"), (3.0, 1.55, .95, 1.0, "#ffe08f", "#d8463c"))): o = c_house(f"hs{i}", w, h, c, r, par=None); o.location = (x, y, 0); HS.append((o, x))
TR = []
for i, (x, y, r, c, sx) in enumerate(((-2.50, 1.35, .30, "#4fae5a", 1.), (-1.42, 1.38, .26, "#7cc24a", 1.), (-.20, 1.42, .32, "#3f9f66", 1.), (.32, 1.30, .24, "#8fce4e", 1.), (1.30, 1.36, .28, "#4fae5a", 1.), (2.38, 1.40, .30, "#6fbe48", 1.), (-3.45, 1.2, .26, "#8fce4e", 1.), (3.48, 1.2, .26, "#3f9f66", 1.))): o = c_blob(f"tr{i}", r, c, "#d8f0a0", None, sx=sx, seed=i + 1, stem=.42); o.location = (x, y, r + .42); TR.append(o)
# hanging things: clouds and a sun on strings
CL = []
def hang(o, x, y, z, top=7.0): e = _em(o.name + "_h"); e.location = (x, y, z); o.parent = e; q = rod(o.name + "_s", V((0, 0, .1)), V((0, 0, top - z)), .007, T.flat("vl_str", "#fff6e0"), c="noline"); q.parent = e; q.visible_shadow = False; CL.append(e); [n.inputs["Strength"].__setattr__("default_value", 1.8) for n in o.data.materials[0].node_tree.nodes if n.type == "EMISSION"]; return e
for i, (x, y, z, r) in enumerate(((-2.7, 1.6, 3.15, .34), (-1.3, 1.9, 3.75, .30), (.25, 1.7, 3.35, .36), (1.55, 1.9, 3.9, .28), (3.0, 1.5, 3.2, .34))): hang(c_blob(f"cl{i}", r, "#ffffff", "#bfe0f5", None, sx=1.9, seed=i + 3, em=True), x, y, z)
def sunf(u): a = math.tau * u; q = .40 * (1 + .20 * max(0, math.cos(12 * a))); return (q * math.cos(a), q * math.sin(a))
def dsun(d, P_, k): d.polygon([P_(*sunf(i / 96)) for i in range(96)], fill="#ffb52e"); a, b = P_(-.32, .32), P_(.32, -.32); d.ellipse((*a, *b), fill="#ffd84a"); [d.arc((*P_(s * .12 - .06, .10), *P_(s * .12 + .06, -.02)), 200, 340, fill=INK, width=9) for s in (-1, 1)]; d.arc((*P_(-.12, .02), *P_(.12, -.16)), 20, 160, fill=INK, width=9); [d.ellipse((*P_(s * .21 - .045, -.03), *P_(s * .21 + .045, -.10)), fill="#ff8a5a") for s in (-1, 1)]
SUNC = hang(card("suncard", outline(sunf, 96), dsun, None, .03, 700, .03, em=True), -.55, 1.45, 4.05)
# rainbow on a stick
def rbo(): return [(1.25 * math.cos(math.pi * i / 40), 1.25 * math.sin(math.pi * i / 40)) for i in range(41)] + [(.62 * math.cos(math.pi * i / 40), .62 * math.sin(math.pi * i / 40)) for i in range(40, -1, -1)]
def drb(d, P_, k):
    for i, c in enumerate(("#ff5f6a", "#ff9a3a", "#ffd84a", "#6fd06a", "#4fb0f0", "#9a6ae0")): r = 1.21 - .095 * i; d.pieslice((*P_(-r, r), *P_(r, -r)), 180, 360, fill=c)
    d.pieslice((*P_(-.64, .64), *P_(.64, -.64)), 180, 360, fill="#fffaf0")
RB = _em("rb"); card("rbc", rbo(), drb, RB, .03, 900, .03); A(RB, rod("rbs", V((1.0, .02, .1)), V((1.0, .02, -1.6)), .022, WOODP, c="noline"), .006); A(RB, rod("rbs2", V((-1.0, .02, .1)), V((-1.0, .02, -1.6)), .022, WOODP, c="noline"), .006)
# plank with the row of jars
JX = (-2.95, -2.20, -1.45); JZ = .34; PLK = T.toon("vl_plk", "#ffffff", tex=P.planks("vl_plk", "#d98f4e", "#8a4e26", 2, vertical=False, size=256), shadow=SH); o = box("plk", 2.50, .40, .07, (-2.20, -.02, JZ - .035), PLK, .01, c=W); T.uv_box(o, .8)
for x in (-3.25, -1.15): box(f"plg{x}", .10, .34, JZ - .07, (x, -.02, (JZ - .07) / 2), WOODP, .01, c=W)
JR = [jar(f"jr{i}", .20) for i in range(3)]
for x, j in zip(JX, JR): j.location = (x, -.02, JZ)
JF = jar("jf", .24); JF.location = (.0, 0, -9)
# the sign: a painted beam on two posts, letters hang from it on cords
SX, SZ = .32, 1.62; SGW = mk("sgw", "#c97a3e")
for s in (-1, 1): o = rod(f"sgp{s}", V((SX + s * .86, .62, 0)), V((SX + s * .86, .62, 2.12)), .045, SGW, c="noline"); _hull(o, .009, taper=0); T.ell(f"sgk{s}", (.07, .07, .07), (SX + s * .86, .62, 2.16), GOLDW)
o = rod("sgb", V((SX - .98, .62, 2.02)), V((SX + .98, .62, 2.02)), .038, SGW, c="noline"); _hull(o, .009, taper=0)
def tile(n, ch, bg):
    e = _em(n); q = box(n + "b", .36, .05, .46, (0, 0, 0), mk("tl" + bg[1:], bg, shade=(.74, .60, .74)), .02); A(e, q, .010); picture(n + "p", tex("vl_t" + n, (360, 460), lambda d, S: (d.rectangle((0, 0, *S), fill="#fff6dc"), d.rectangle((14, 14, S[0] - 14, S[1] - 14), outline=bg, width=16), d.text((S[0] / 2, S[1] / 2 + 6), ch, font=ImageFont.truetype(FONT, 380), fill="#33244a", anchor="mm"))), .32, .42, (0, -.028, 0), e)
    for s in (-1, 1): r = rod(f"{n}c{s}", V((s * .11, 0, .22)), V((s * .11, 0, 3.4)), .007, INKT, c="noline"); r.visible_shadow = False; r.parent = e; e[f"c{s}"] = r.name
    return e
TL = {k: tile("t" + k, k[0], c) for k, c in (("P", "#e2566a"), ("I", "#3f8fe8"), ("G", "#3fae6a"), ("Y", "#ff8a2e"), ("G2", "#8a5ac8"))}
def cords(e, z):
    """cords go up to the beam, or on to the flies above for the letters that travel"""
    for s in (-1, 1): r = bpy.data.objects[e[f"c{s}"]]; L = z - e.location.z - .22; r.scale.z = max(.01, L); r.location.z = .22 + L / 2
# small paper animals and props on the sand in front (standing cut-outs, puppet style)
def smooth_(q, n=6):
    out = []; m = len(q)
    for i in range(m):
        a, b, c, d = [V((*q[(i + j) % m], 0)) for j in (-1, 0, 1, 2)]
        for t in [j / n for j in range(n)]: p = .5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - 3 * c + d - a) * t ** 3); out.append((p.x, p.y))
    return out
HENP = smooth_([(-.02, 0), (.05, 0), (.08, .07), (.15, .13), (.16, .22), (.20, .25), (.155, .29), (.15, .36), (.09, .37), (.05, .30), (-.03, .235), (-.10, .27), (-.17, .34), (-.215, .27), (-.18, .15), (-.09, .075), (-.06, 0)])
def hend(body, wing):
    def dr(d, P_, k):
        e = lambda x, z, a, b, c, **q: d.ellipse((*P_(x - a, z + b), *P_(x + a, z - b)), fill=c, **q); d.polygon([P_(*p) for p in HENP], fill=body); e(.10, .355, .035, .028, "#e8323c"); e(.065, .345, .025, .024, "#e8323c"); d.polygon([P_(.145, .275), P_(.205, .25), P_(.145, .235)], fill="#ff9a2e"); e(.105, .275, .015, .020, INK); e(-.03, .165, .075, .050, wing, outline=INK, width=4); [d.line((P_(x, .075), P_(x, .015)), fill="#e07a2a", width=7) for x in (-.02, .035)]; d.arc((*P_(-.19, .30), *P_(-.10, .16)), 100, 260, fill=wing, width=6)
    return dr
HEN = card("hen", HENP, hend("#ffffff", "#ffd98a"), None, .02, 420, .016, W, .007); CHK = []
CHP = smooth_([(-.02, 0), (.03, 0), (.055, .04), (.06, .085), (.085, .10), (.06, .125), (.02, .14), (-.02, .115), (-.06, .095), (-.065, .05), (-.035, .02)])
def chkd(d, P_, k): d.polygon([P_(*p) for p in CHP], fill="#ffd84a"); d.ellipse((*P_(.022, .112), *P_(.038, .094)), fill=INK); d.polygon([P_(.055, .11), P_(.085, .098), P_(.055, .088)], fill="#ff8a2e"); d.ellipse((*P_(-.045, .078), *P_(.005, .042)), fill="#ffb52e")
for i in range(3): CHK.append(card(f"chk{i}", CHP, chkd, None, .015, 260, .009, W, .005))
def barrow(d, P_, k): d.polygon([P_(-.20, .22), P_(.20, .22), P_(.13, .09), P_(-.13, .09)], fill="#d98f4e", outline=INK, width=5); d.pieslice((*P_(-.17, .36), *P_(.17, .10)), 180, 360, fill="#ffd05a", outline=INK, width=5); [d.line((P_(x, .32 - abs(x) * .3), P_(x + .02, .24)), fill="#e0a02e", width=5) for x in (-.1, -.04, .02, .08)]; d.ellipse((*P_(-.06, .11), *P_(.06, 0)), fill="#e2566a", outline=INK, width=6)
o = card("barw", smooth_([(-.08, -.0), (.08, 0), (.15, .08), (.23, .24), (.15, .34), (0, .39), (-.15, .34), (-.23, .24), (-.15, .08)]), barrow, None, .02, 460, .018, W, .007); o.location = (-1.02, -.62, 0); o.rotation_euler = (0, 0, .15)
def tulips(c):
    def dr(d, P_, k): [(d.line((P_(x, 0), P_(x * 1.25, z)), fill="#4fae5a", width=8), d.ellipse((*P_(x * 1.25 - .035, z + .04), *P_(x * 1.25 + .035, z - .03)), fill=c, outline=INK, width=4)) for x, z in ((-.09, .15), (0, .21), (.09, .16))]; d.polygon([P_(-.13, 0), P_(-.09, .10), P_(0, .05), (P_(.09, .10)), P_(.13, 0)], fill="#5fbe5a")
    return dr
TUL = []
for i, (x, y, c) in enumerate(((-3.28, -.82, "#ff6f91"), (-2.42, -.94, "#ffd23f"), (-1.62, -.90, "#8a5ac8"), (-.42, -.84, "#ff8a2e"), (.92, -.88, "#ff6f91"), (1.42, -.92, "#ffd23f"), (3.2, -1.05, "#8a5ac8"))): o = card(f"tul{i}", smooth_([(-.14, 0), (.14, 0), (.16, .15), (.09, .24), (0, .28), (-.09, .24), (-.16, .15)]), tulips(c), None, .015, 330, .014, W, .006); o.location = (x, y, 0); TUL.append(o)
# the potter's wheel
WX, WY, WT = 2.10, .10, .46; A_ = lathe("whs", [(0, 0), (.30, 0), (.30, .06), (.10, .10), (.07, .24), (.07, WT - .06), (0, WT - .06)], mk("whs", "#b0673a"), "noline", 32); A_.location = (WX, WY, 0); _hull(A_, .009, taper=0)
WH = _em("wh"); WH.location = (WX, WY, WT - .06); A(WH, lathe("whd", [(0, 0), (.25, 0), (.25, .06), (0, .06)], mk("whd", "#d98f4e"), "noline", 40), .009); [setattr(rod(f"whl{i}", V((.05 * math.cos(i * 1.57), .05 * math.sin(i * 1.57), .061)), V((.23 * math.cos(i * 1.57), .23 * math.sin(i * 1.57), .061)), .006, T.flat("vl_whl", "#9a5a30"), c="noline"), "parent", WH) for i in range(4)]
LUMP = blob("lump", (.17, .17, .15), (0, 0, 0), mk("clayl", "#f08a35", shade=(.74, .50, .58), gloss=.12), "noline", 4, 32, 22); _hull(LUMP, .009, taper=.2)
bk = lathe("bkt", [(0, 0), (.13, 0), (.17, .24), (.155, .24), (.14, .20), (0, .20)], mk("bkt", "#7a9ad8"), "noline", 28); bk.location = (1.42, .10, 0); _hull(bk, .008, taper=0); q = blob("bktc", (.13, .13, .09), (1.42, .10, .22), LUMP.data.materials[0], "noline", 6); _hull(q, .008, taper=0)
finish_uv()
# ---------------- cast
VL = [villager(i, f"v{i}") for i in range(4)]; PO = potter(); CP = Pig("cp", "clay", .22, wob=.035); RP = Pig("rp", "real", .24, slot=False); CN = [coin(f"cn{i}", .055, .018) for i in range(3)]; PF = puffs(9); CF = confetti("cf", 70); HT = [heart(f"ht{i}") for i in range(3)]; ST = [star(f"st{i}", "#ffe04a") for i in range(8)]; [_hull(o, .10, taper=0) for o in ST]
QM = qmark(); _hull(QM, .012, taper=0)
def swing(f, i, a=.05): return a * math.sin(f * .07 + i * 1.7)
def anim(f):
    for o in [*CN, *PF, *HT, *ST, QM]: show(o, 0)
    for i, e in enumerate(CL): e.rotation_euler = (0, swing(f, i, .035), 0)
    for i, o in enumerate(TR): o.rotation_euler = (0, .03 * math.sin(f * .09 + i), 0)
    w = math.sin(f * .33)
    # hen and chicks hop along in front, then stay by the sign and peck
    for i, o in enumerate([HEN, *CHK]):
        q = (f - i * 2) / 9; n_, u = math.floor(q), q % 1; step = lambda n: -3.05 + .165 * clamp(n - 13, 0, 3) + .30 * clamp(n - 16, 0, 9); x0, x1 = step(n_), step(n_ + 1); hx = lerp(x0, x1, ss(u)) - (0, .27, .43, .60)[i]; mv_ = x1 > x0
        o.location = (hx, -.66 - .05 * (i % 2), .055 * math.sin(math.pi * u) * mv_); o.rotation_euler = (0, .10 * math.sin(math.tau * u) if mv_ else .42 * bump((f + 11 * i) % 34, 8, 6), 0)
    for i, o in enumerate(TUL): o.rotation_euler = (0, .05 * math.sin(f * .11 + i * 1.3), 0)
    # three villagers drop their coins
    for i, (a, x, hit) in enumerate(zip(VL[:3], JX, (C1, C2, C3))):
        jz = JZ + .42; top = V((x + .02, -.02, jz + .20)); mv = ss((f - hit + 26) / 14); aft = ss((f - hit - 1) / 9); drop = hit - 7; ch = V((x - .20, .10, .66)).lerp(top, mv); r_ = ss((f - TADA + 4) / 8)
        hR = ch + V((0, .02, .055)); hR = hR.lerp(V((x - .22, .12, .70)), aft); hop = .05 * abs(math.sin((f - hit) * .32)) * (0 < f - hit < 30)
        yw = 0; ex = "smile" if f < hit - 2 else "grin" if f < hit + 40 else "happy"; hL = V((x + .20, .12, .66))
        if f >= TADA - 4: c_ = .05 * math.sin(f * 1.15 + i); hL = hL.lerp(V((x + .055 + c_, .02, .92)), r_); hR = hR.lerp(V((x - .015 - c_, .02, .92)), r_); ex = "dl_joy"; hop = .06 * abs(math.sin(f * .33 + i)) * r_; yw = 30 * r_
        a.at(x, .36, yw, hop); a.pose(f, ex, nb=f > hit, armL=hL, armR=hR, head_nod=.18 * mv * (1 - aft), head_tilt=.05 * math.sin(f * .2 + i))
        c = CN[i]; reach(f, a, "R", hR) if f < hit else None
        if f < drop: c.location = ch; show(c, 1.15)
        else: u = f - drop; c.location = top - V((0, 0, .0050 * u * u)); show(c, 1.15 if c.location.z > jz - .06 else 0)
        c.rotation_euler = (0, 0, .5 + .3 * math.sin(f * .2 + i)); n = f - hit; sq = 1 - .10 * math.exp(-n / 4) * math.cos(n * .9) if n >= 0 else 1; JR[i].scale = (sq ** -.5, sq ** -.5, sq)
    # the letters
    px = lambda e, x, z: setattr(e, "location", V((SX + x, .575, z)))
    g3 = ss((f - LY - 1) / 5); bn = lambda f0: .06 * math.exp(-max(0, f - f0) / 5) * math.cos((f - f0) * .8) * (f >= f0); b0 = .05 * bump(f, 188, 5) - bn(LY) * .6
    px(TL["P"], lerp(-.40, -.60, g3), SZ + b0); px(TL["G"], lerp(.40, .20, g3), SZ + b0 - .4 * bn(LG)); px(TL["I"], 0, SZ + b0 + 2.6 * ss((f - 198) / 9) ** 1.2); iy = 1 - clamp((f - LY + 8) / 8) ** 2; px(TL["Y"], lerp(0, -.20, g3), SZ + 2.6 * iy - bn(LY)); ig = 1 - clamp((f - LG + 8) / 8) ** 2; px(TL["G2"], .60, SZ + 2.6 * ig - bn(LG))
    for k, e in TL.items(): e.rotation_euler = (0, .05 * math.sin(f * .16 + ord(k[0])) * (.4 + bump(f, LY + 3, 12)), 0); cords(e, 2.02 if k in "PG" else 5.6); tagv(e, not (k == "I" and f > 209) and not (k == "Y" and f < LY - 9) and not (k == "G2" and f < LG - 9))
    for i, o in enumerate(ST[:5]): u = (f - LY - 1 - i % 2) / 12; a = 1.25 * i + .4; o.location = V((SX - .16, .66, SZ)) + V(((.34 + .16 * u) * math.cos(a), 0, (.34 + .16 * u) * math.sin(a))); show(o, .06 * math.sin(math.pi * clamp(u)))
    # the fourth villager cheers at the sign, later at the pig
    v = VL[3]; vg = ss((f - 221) / 16); vx = lerp(SX + .46, .96, vg); vy = lerp(.28, .50, vg); vd = math.hypot(vx - SX - .46, vy - .28); av = ss((f - 230) / 10); pt = ss((f - 186) / 8)
    walk(v, f, vx, vy, lerp(-12, 48, vg), vd, bump(f, 229, 9) ** .4, expr="smile" if f < 199 else "gr_awe" if f < LY + 2 else "grin" if f < TADA - 20 else "dl_joy", nb=f > 199, armL=V((vx - .02 + .26, vy - .12, .66)).lerp(V((vx + .10, vy - .33, .92 + .04 * math.sin(f * 1.15))), av), armR=V((SX + .28, .10, .62)).lerp(V((SX + .16, .24, 1.10)), pt).lerp(V((vx + .01, vy - .35, .92 - .04 * math.sin(f * 1.15))), av), head_nod=-.22 * pt * (1 - vg), head_tilt=.05 * w)
    if f > TADA: v.ch.root.location.z = .05 * abs(math.sin(f * .33))
    # potter, lump, pigs
    spin = max(0, f - 214) * .30 - .5 * max(0, f - 262) * -.35; spin = min(spin, 60); WH.rotation_euler = (0, 0, -spin if f < PIGF else -(PIGF - 214) * .3 - 5.6); RX_, RY_ = 2.72, -.36; hp = .12 * abs(math.sin((f - 298) * .30)) * (298 < f < 330) * 1.0
    lift = key(f, (286, 0.), (290, .20), (292, .20), (PIGF, 0.), e=lambda u: clamp(u) ** 1.0); n = f - PIGF; sq = 1 - .22 * math.exp(-n / 4.5) * math.cos(n * .8) if n >= 0 else 1.05; pk = ss((f - 283) / 5); base = V((WX, WY, WT + lift))
    if f < 286: k = 1 - .35 * ss((f - 279) / 6); wb = .06 * math.sin(f * .9); m_ = ss((f - 264) / 12); LUMP.location = (WX, WY, WT + .13 * k); LUMP.scale = (k * (1 + wb + .25 * m_), k * (1 - wb + .10 * m_), k * (1.0 + .20 * math.sin(f * .45) * m_)); LUMP.rotation_euler = (0, 0, -spin)
    else: LUMP.location.z = -9
    CP.at(*base, -30) if f >= 283 else CP.hide(); CP.pose(sq, k=pk, blink=0 if f < 300 else pblink(f, 1, 60), brow="up" if f < 305 else "smug", mouth="flat" if f < 305 else "smile", yaw=6, pitch=4)
    lk = ss((f - 254) / 6) * (1 - ss((f - 262) / 5)); lk2 = ss((f - 228) / 6) * (1 - ss((f - 246) / 7)); ex = "smile" if f < 240 else "confused" if f < 250 else "rm_puzzle" if f < 262 else "ck_strain" if f < PIGF - 8 else "angry" if f < PIGF else "tn_glad" if f < TADA else "happy"
    hy = .55 * lk - .60 * lk2; PO.at(WX, .52, 0); wk = ss((f - 261) / 4) * (1 - ss((f - 283) / 4)); hL = V((WX + .165, WY + .12, WT + .16)); hR = V((WX - .165, WY + .12, WT + .16)); sc_ = ss((f - 246) / 5) * (1 - ss((f - 258) / 5)); hR = hR.lerp(V((WX - .27, .46, 1.32 + .02 * math.sin(f * 1.3))), sc_)
    if wk: hL += V((.03 * math.sin(f * 2.1), .03 * math.cos(f * 2.1), .07 * math.sin(f * 1.7))) * wk; hR += V((-.03 * math.sin(f * 1.9), .03 * math.cos(f * 2.3), .07 * math.cos(f * 1.6))) * wk
    gp = ss((f - 282) / 4) * (1 - ss((f - PIGF - 4) / 6)); g_ = lambda s: base + V((s * .20, .085, .27)); hL = hL.lerp(g_(1), gp); hR = hR.lerp(g_(-1), gp); up = ss((f - PIGF - 5) / 8); hL = hL.lerp(V((WX + .31, .40, 1.10 + .03 * w)), up); hR = hR.lerp(V((WX - .31, .40, 1.10 - .03 * w)), up)
    if 283 < f < PIGF + 3: reach(f, PO, "L", hL); reach(f, PO, "R", hR)
    PO.pose(f, ex, nb=f > 246, armL=hL, armR=hR, head_yaw=hy, head_nod=.16 * (1 - lk) * (1 - up) * (1 - lk2), head_tilt=.10 * sc_ + .05 * w * up, lean=.05, bob=.012 * math.sin(f * 1.4) * wk + .02 * bump(f, 291, 4))
    fl = ss((f - 300) / 6); RP.at(RX_, RY_, hp, lerp(-30, -46, fl)); lkp = ss((f - 256) / 6); RP.pose(1 + .05 * math.sin(f * .6) * (hp > 0), yaw=lerp(0, -20, lkp * (1 - fl)), pitch=10 * lkp, blink=pblink(f, 2, 61), brow=None if f < 256 else "up", mouth="smile" if f > 298 else "flat", look=(-.7 * lkp * (1 - fl), .3 * lkp))
    for i, o in enumerate(HT): u = (f - 301 - 6 * i) / 22; o.location = (RX_ - .10 + .14 * i + .03 * math.sin(f * .3 + i), RY_ - .1, .58 + hp * .5 + .55 * u); show(o, 1.3 * math.sin(math.pi * clamp(u)) ** .6 if 0 < u < 1 else 0)
    if 248 <= f < 266: u = f - 248; show(QM, .62 * ss(u / 4) * (1 - ss((f - 262) / 3))); QM.location = (WX + .30, .40, 1.52 + .02 * w); QM.rotation_euler = (0, .15 * math.sin(f * .4), 0)
    if 268 < f < 292:
        for i, o in enumerate(PF[:6]): p = ((f - 268) / 9 + i / 6) % 1; a = i * 1.05 + (f - 268) // 9; e_ = min(1, (f - 268) / 4) * (1 - ss((f - 286) / 6)); o.location = (WX + (.12 + .20 * p) * math.cos(a), WY - .10 + .14 * math.sin(a), WT + .05 + .34 * p); o.rotation_euler = (0, p, 0); show(o, .11 * math.sin(math.pi * p) * e_)
    if f >= PIGF: pose_puffs(PF, (WX, WY - .05, WT + .04), .55, (f - PIGF) / 16, .05)
    for i, o in enumerate(ST): 
        if f >= PIGF: u = (f - PIGF - 1 - i % 2) / 13; a = math.tau * i / 8; o.location = V((WX, WY - .22, WT + .25)) + V(((.40 + .22 * u) * math.cos(a), 0, (.40 + .22 * u) * math.sin(a))); show(o, .075 * math.sin(math.pi * clamp(u)) * (i != 2))
    # confetti shot from both sides, rainbow
    for i, (o, a, b, c) in enumerate(CF):
        s = 1 if i % 2 else -1; t = f - TADA + 1 - i % 5; x0 = 1.3 + s * 2.1; fz = .02; 
        if t <= 0: show(o, 0); continue
        vx = -s * (.03 + .055 * a); z = .5 + (.13 + .07 * b) * t - .0046 * t * t if t < 18 else .5 + (.13 + .07 * b) * 18 - .0046 * 324 - .035 * (t - 18); x = x0 + vx * (1 - math.exp(-t / 14)) * 14 * 2.4 + .06 * math.sin(t * .3 + i); o.location = (x, -.5 + 1.5 * c, max(fz, z)); o.rotation_euler = (t * .3 + i, t * .21, i); show(o, 1)
    rb = ss((f - TADA) / 10); RB.location = (.9, 1.05, -2.2 + 3.75 * rb - .10 * bump(f, TADA + 12, 5)); RB.rotation_euler = (0, .04 * math.sin(f * .25), 0); tagv(RB, f >= TADA)
    fk = lambda: V((-2.2, 0, .9)); f2 = lambda: V((SX, .5, 1.3)); f3 = lambda: V((WX, .2, 1))
    lk_ = lambda f: key(f, (120, -2.55), (143, -2.50), (158, -1.96), (172, -1.56), (184, -1.10), e=lambda u: u); lx_ = sum(lk_(f + d) for d in range(-6, 7)) / 13; tr_ = ((lx_ - .37 * clamp((-1.2 - lx_) / 1.3), -3.35, 1.55), (lx_, .15, .94), 45)
    cams(f, [(101, 0, 120, (JX[0] - .02, -.50, .60), (JX[0], .0, .58), 44, (-2.90, -3.35, 1.55), (-2.53, .15, .94), 45, 0, 5, fk, 1.0), (114, 12, 178, *tr_, *tr_, 0, 5, fk, .15), (172, 18, 224, (.10, -3.9, 1.35), (.12, .3, 1.36), 45, (.48, -3.6, 1.20), (.36, .3, 1.36), 45, 0, 5, f2, .15),
        (218, 20, 284, (2.42, -3.2, 1.85), (2.34, .1, .80), 45, (2.62, -2.8, 1.85), (2.42, .05, .78), 45, 0, 5, f3, .1), (284, 7, 314, (2.46, -2.45, 1.85), (2.37, .05, .80), 45, (2.22, -2.30, 1.80), (2.38, .05, .80), 45, 0, 5, f3, .1), (311, 29, 340, (1.7, -4.6, 1.7), (1.5, .2, 1.15), 46, (.0, -11.5, 6.4), (.0, .6, 1.15), 46, 0, 7, lambda: V((1, .2, 1)), .0)])
KICKS += [(LY, .35), (LG, .35), (PIGF, 1.0)]
if __name__ == "__main__": run(anim, cut=False)
