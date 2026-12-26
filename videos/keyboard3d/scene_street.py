# A sunny shopping street. 777-946 "Then it was sold everywhere, and everybody learned it. Even the inventor kept trying new layouts. Too late."
import os; os.environ["BLIGHT"] = "golden"
from kit import *; from kit import _em, _hull, _cyl
PO.P["curve"] = [(0., .012), (.1, .085), (.25, .275), (.5, .575), (.75, .785), (.9, .895), (1., .985)]; PO.P["sat"] = 1.16      # bright evening sun: softer curve and richer colour, so that nothing washes out
SH1, SH2, NO, LATE = 885, 906, 929, 935
# ---------------- set: the street runs along x, the camera follows it from the shop (x 0) to the square (x 5)
YF = 1.9; PAVE = T.toon("sr_pave", "#ffffff", tex=P.tiles("sr_pavep", "#e8c8a8", "#b08a7a", 5, bond=.5, size=512), shadow=SH); ROAD = T.toon("sr_road", "#ffffff", tex=P.tiles("sr_roadp", "#6a5a9c", "#453a78", 7, bond=.5, size=512), shadow=SH); CURB = T.toon("sr_curb", "#fff0d8", shadow=SH)
g_ = T.box("pave", (22, 4.4, .1), (3, .3, -.05), PAVE); T.uv_box(g_, 1.7); T.box("curb", (22, .16, .40), (3, -1.96, -.20), CURB); T.uv_box(T.box("road", (22, 5, .1), (3, -4.43, -.17), ROAD), 1.2)
def house(x0, x1, base, trim, k, tw_=True):
    w = x1 - x0; xm = (x0 + x1) / 2; m = T.toon("hs" + base[1:], "#ffffff", tex=P.planks("hsp" + base[1:], base, "#%02x%02x%02x" % tuple(int(int(base[i:i + 2], 16) * .78) for i in (1, 3, 5)), 7, vertical=False, knots=False, nails=False, grain=.12, size=512), shadow=SH); q = T.box(f"h{k}", (w, .5, 7), (xm, YF + .25, 3.5), m); T.uv_box(q, 1.8); tr = sf("tr" + trim[1:], trim)
    T.box(f"hb{k}", (w + .02, .56, .34), (xm, YF + .22, .17), tr); T.box(f"hc{k}", (w + .02, .62, .16), (xm, YF + .2, 2.72), tr); [T.box(f"hp{k}{s}", (.15, .58, 7), (x0 + .075 if s < 0 else x1 - .075, YF + .22, 3.5), tr) for s in (-1, 1)]
    n = max(1, round(w / 1.25))
    for i in range(n): x = x0 + w * (i + .5) / n; T.box(f"uw{k}{i}", (.62, .05, .96), (x, YF - .02, 3.62), WHT); q = picture(f"ug{k}{i}", UW, .48, .80, (x, YF - .05, 3.62), c=W, d=.02); [T.box(f"us{k}{i}{s}", (.20, .05, .96), (x + s * .43, YF - .02, 3.62), tr) for s in (-1, 1)]; T.box(f"ul{k}{i}", (.82, .16, .07), (x, YF - .07, 3.10), WHT)
def glassp(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((90, 170, 230), (190, 235, 250)))) for y in range(h)]; d.polygon([(w * .1, h), (w * .5, 0), (w * .72, 0), (w * .32, h)], fill="#d8f4ff"); d.line((w / 2, 0, w / 2, h), fill="#fffaf0", width=int(w * .07)); d.line((0, h * .5, w, h * .5), fill="#fffaf0", width=int(w * .07))
UW = tex("sr_uw", (300, 500), glassp)
def shopp(d, S, bg):
    w, h = S; d.rectangle((0, 0, w, h), fill=bg); d.rectangle((0, h * .84, w, h), fill="#b0673a"); d.rectangle((0, h * .40, w, h * .44), fill="#b0673a")
    for j, (y, k) in enumerate(((.40, 5), (.84, 4))):
        for i in range(k): x = w * (i + .5) / k; c = ("#e2466a", "#2f7fe0", "#ffc23a", "#2fa39a", "#8e5bd0")[(i * 2 + j) % 5]; q = w * .055; d.rounded_rectangle((x - q, h * y - q * (2.0 + (i % 2)), x + q, h * y), 12, fill=c, outline="#2a2240", width=6)
    d.polygon([(w * .08, h), (w * .36, 0), (w * .50, 0), (w * .22, h)], fill=tuple(min(255, int(int(bg[i:i + 2], 16) * 1.12)) for i in (1, 3, 5)))
def front(x, w, k, bg, awn): picture(f"sg{k}", tex(f"sr_sh{k}", (900, 700), lambda d, S: shopp(d, S, bg)), w, 1.30, (x, YF - .02, 1.12), c=W, d=.03); [box(f"sf{k}{s}", .09, .12, 1.44, (x + s * (w / 2 + .03), YF - .04, 1.12), WHT, .012, c=W) for s in (-1, 1)]; box(f"sfb{k}", w + .26, .26, .10, (x, YF - .10, .43), WHT, .012, c=W); awning(f"aw{k}", x, w + .30, awn)
def awning(n, x, w, col):
    m = 9; A_, B_ = sf("aw" + col[1:], col), WHT
    for i in range(m): x_ = x - w / 2 + w * (i + .5) / m; q = box(f"{n}{i}", w / m, .80, .035, (x_, YF - .40, 2.16), (A_, B_)[i % 2], 0, c=W); q.rotation_euler = (.50, 0, 0); q = _cyl(f"{n}s{i}", w / m / 2, .035, (x_, YF - .752, 1.97), (A_, B_)[i % 2], UP, c=W)
def door(x, k, col): box(f"dr{k}", .74, .10, 1.80, (x, YF - .02, .92), sf("dr" + col[1:], col), .02, c=W); box(f"drf{k}", .92, .06, 1.98, (x, YF, .99), WHT, .01, c=W); box(f"drg{k}", .46, .12, .66, (x, YF - .02, 1.36), sf("drg", "#9fe0ff"), .02, c=W); T.ell(f"drk{k}", (.035,) * 3, (x + .28, YF - .10, .90), GOLD, c=W, seg=12, rings=8)
house(-5.2, -1.6, "#4f7fe6", "#ffc23a", 0); house(-1.6, 1.7, "#ff7f52", "#2a9d98", 1); house(1.7, 4.3, "#6cc890", "#d8604a", 2); house(4.3, 7.4, "#ffd27a", "#8e5bd0", 3); house(7.4, 11, "#f08ab0", "#fff0d8", 4)
front(-.35, 1.7, 0, "#ffe2a0", "#e2332f"); door(1.12, 0, "#2f7fe0"); front(2.62, 1.3, 1, "#ffd0b8", "#ffc23a"); door(3.72, 1, "#8e3f5a"); door(4.95, 2, "#2fa39a"); front(6.25, 1.6, 2, "#d8f0ff", "#8e5bd0"); front(-3.0, 1.9, 3, "#ffe2a0", "#2fa39a")
def signw(d, S): d.rectangle((0, 0, *S), fill="#2a4a8f"); d.rounded_rectangle((14, 14, S[0] - 14, S[1] - 14), 24, outline="#ffc23a", width=9); word(d, S, "TYPEWRITERS", "#fff3cf", .52, .05)
box("sgb", 1.96, .10, .36, (-.35, YF - .10, 2.72), GLD, .02, c=W); picture("sgn", tex("sr_sign", (1100, 180), signw), 1.86, .29, (-.35, YF - .16, 2.72), c=W, d=.02)
def lampost(x, k): q = lathe(f"lp{k}", [(0, 0), (.12, 0), (.12, .10), (.06, .16), (.035, .30), (.030, 2.35), (0, 2.35)], sf("lpp", "#3a4a7a"), W, 20); q.location = (x, 1.25, 0); q = lathe(f"lpg{k}", [(0, 0), (.07, 0), (.13, .22), (0, .22)], T.flat("lpg", "#fff2b0", 1.1), W, 20); q.location = (x, 1.25, 2.36); q = lathe(f"lpt{k}", [(.16, 0), (.05, .12), (0, .16)], sf("lpp", "#3a4a7a"), W, 20); q.location = (x, 1.25, 2.58)
lampost(1.72, 0); lampost(5.45, 1)
def tub(x, y, k, c):
    q = lathe(f"tb{k}", [(0, 0), (.17, 0), (.22, .32), (.24, .32), (.24, .38), (0, .38)], sf("tub", "#d8604a"), W, 28); q.location = (x, y, 0); o = blob(f"tbl{k}", (.28, .26, .24), (x, y, .56), sf("bush", "#4fae5a"), W, 3 + k); r = random.Random(k)
    for i in range(9): a = i * 2.4; T.ell(f"tbf{k}{i}", (.045, .035, .045), (x + .25 * math.cos(a) * (.4 + .6 * r.random()), y - .20 - .05 * r.random(), .56 + .20 * math.sin(a)), sf("fl" + c[1:], c), c="noline", seg=10, rings=8)
tub(-1.55, 1.45, 0, "#ff7ab0"); tub(4.85, 1.45, 1, "#fff0a0"); tub(7.3, 1.4, 2, "#ff7ab0")
# long table with the goods in front of the shop
box("tb", 1.75, .56, .07, (-.45, .72, .56), sf("tbt", "#e79a55"), .012, c=W); box("tbc", 1.66, .50, .40, (-.45, .73, .33), sf("tbc", "#2f7fe0"), .01, c=W); [box(f"tbl{s}", .09, .09, .50, (-.45 + s * .78, .55, .26), sf("tbl", "#b0673a"), .01, c=W) for s in (-1, 1)]
# ---------------- typewriters: one is built in full, the others are baked copies in other colours
QS = QWERTY; _t = TW("t0", "#e2332f", "#a81f3a", QS); bpy.context.view_layer.update(); KEYS = [o for k in _t.ks.values() for o in [k, *k.children_recursive]]; KT = {c: _t.ks[c].matrix_world @ V((0, 0, .02)) for c in _t.ks}
FULL = bake("b0", _t.root); NOK = bake("n0", _t.root, KEYS); KM = {}
def tint(o, a, b): [o.data.materials.__setitem__(i, sf("tw" + a[1:], a, gloss=.4) if m.name == sf_n1 else sf("twd" + b[1:], b)) for i, m in enumerate(o.data.materials) if m.name in (sf_n1, sf_n2)]
sf_n1, sf_n2 = sf("twe2332f", "#e2332f", gloss=.4).name, sf("twda81f3a", "#a81f3a").name
def copy(src, n, a, b): o = bpy.data.objects.new(n, src.data.copy()); T.link(o, "noline"); tint(o, a, b); return o
KO = {}
for c, k in _t.ks.items():
    KO[c] = bake("ko" + c, k)
drop_tree(_t.root); CL = [("#e2332f", "#a81f3a"), ("#2f7fe0", "#1f4f9e"), ("#ffb52e", "#c9803a"), ("#8e5bd0", "#5f3a9a"), ("#2fb87a", "#1f7a52"), ("#ff7ab0", "#c9466f")]
GOODS = [copy(FULL, f"gd{i}", *CL[i]) for i in range(3)]; GK = .42
for i, o in enumerate(GOODS): o.scale = (GK,) * 3; o.location = (-1.02 + .57 * i, .72, .595)
FULL.location = (0, 40, 0); NOK.location = (0, 40, 0); [setattr(o, "location", (0, 40, 0)) for o in KO.values()]
finish_uv()
# buyers walk off with one each
BY = [guest("b1", 5, "#e2466a", "#e2b84a"), guest("b2", 13, "#3f8fe0", "#3a2a30"), lady("b3", 21, "#8e5bd0", "#2fa39a")]; BT = [copy(FULL, f"bt{i}", *CL[(i + 3) % 6]) for i in range(3)]; SELL = seller("sl", 7)
# everybody learned it: four typists at their own machines
class Typist:
    K = .60
    def __init__(s, i, act, x, y, col, z=0.): s.a = act; s.x, s.y, s.i, s.z = x, y, i, z; s.o = copy(NOK, f"ty{i}", *CL[col]); s.o.scale = (s.K,) * 3; s.TZ = .60 + z; s.o.location = (x, y, s.TZ); n0 = set(bpy.data.objects); bench(f"tyb{i}", .82, .62, .60, x, y, *(("#b0673a", "#8a4a2c"), ("#6a5ac0", "#4a3a94"), ("#d8604a", "#9a3f3a"), ("#2fa39a", "#1f7470"))[i]); [setattr(q.location, "z", q.location.z + z) for q in set(bpy.data.objects) - n0]; s.k = {}; s.p = {}
    def keys(s):
        for c, src in KO.items(): o = bpy.data.objects.new(f"tk{s.i}{c}", src.data); T.link(o, "noline"); o.parent = s.o; s.k[c] = o; s.p[c] = KL[c]
    def play(s, f, ph, stop=0.):
        """types all the time: a key goes down every 5 frames, the hands follow"""
        sq = ("QASWZEADXS", "AWSEQZDSXA", "SQDAEWZSCA", "EASQWDZAXS")[s.i]; n = (f + ph) / 5; bpy.context.view_layer.update(); H_ = []
        for c, o in s.k.items(): o.location = s.p[c]
        for h in (0, 1):
            m = (n - h) / 2; i = int(math.floor(m)); u = m - i; a, b = sq[(2 * i + h) % 10], sq[(2 * i + 2 + h) % 10]; W_ = lambda c: s.o.matrix_world @ (s.p[c] + TN_ * .03); dn = (1 - ss(abs(u) / .25) if u < .25 else 0) * (1 - stop); s.k[a].location = s.p[a] - TN_ * .034 * dn; q = W_(a).lerp(W_(b), ss((u - .25) / .75)); q.z += .05 * math.sin(math.pi * max(0, (u - .25) / .75)) + .05 * stop; H_.append(q)
        return H_
TN_ = Matrix.Rotation(TW.TILT, 3, "X") @ V((0, 0, 1)); _s = slots(QS, TW.KP); KL = {c: V((sl[0], (-.185, -.285, -.385)[sl[1]], (.315, .258, .201)[sl[1]])) for c, sl in _s.items()}
for o in KO.values(): o.data.transform(Matrix.Rotation(TW.TILT, 4, "X"))
TY = [Typist(0, guest("t1", 9, "#ffc531", "#6a3a2a"), 2.45, -.30, 1), Typist(1, lady("t2", 15, "#e2466a", "#ffd23f"), 3.62, -.42, 4), Typist(2, guest("t3", 25, "#4fb05a", "#2b2430"), 2.98, .86, 5, .34), Typist(3, Act(Char("t4", shirt="#2c4a8f", hair="#7a4a2a", moustache=True), 33), 4.12, .86, 2, .34)]; [t.keys() for t in TY]
T.box("stg", (2.75, 1.22, .28), (3.22, .84, .14), sf("stg", "#e79a55")); T.box("stgt", (2.83, 1.28, .06), (3.22, .83, .31), sf("stgt", "#fff0d8"))
# the inventor and his board on an easel
I = inventor(); EX, EY, EZ = 5.30, .02, .92; BD = _em("bd"); BD.location = (EX, EY, EZ); BD.rotation_euler = (-.16, 0, 0); A(BD, slab("bdb", [(.55, .27, 0), (.56, .28, .02), (.56, .28, .05), (.55, .27, .06)], .06, sf("bdm", "#8e5bd0", gloss=.3)), .010).rotation_euler = UP; WDE = sf("ease", "#b0673a")
for s in (-1, 1): _hull(rod(f"el{s}", V((EX + s * .20, EY + .06, 1.52)), V((EX + s * .44, EY - .10, 0)), .024, WDE, c="noline"), .007, taper=0)
_hull(rod("elb", V((EX, EY + .10, 1.46)), V((EX, EY + .62, 0)), .024, WDE, c="noline"), .007, taper=0); _hull(box("elt", 1.06, .16, .05, (EX, EY - .05, EZ - .31), WDE, .01), .008, taper=0)
BL = [EARLY, MIX2, NEW]; BS = {l: slots(l, .101) for l in BL}; BK = {}
for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ": BK[c] = disc_key("bk" + c, c, .046, None)[0]
FALL = {c: LATE + 1.6 * i for i, c in enumerate("PCXHMRTAEDSO")}; ST = stars(6)
def bslot(l, c): x, j = BS[l][c]; return V((x, -.085, .155 - .155 * j))
def coin(n): e = _em(n); A(e, _cyl(n + "a", .052, .018, (0, 0, 0), GOLD, UP), .006); return e
CN = [coin(f"cn{i}") for i in range(4)]
def prism(n, x, y, z, m):
    import bmesh
    b = bmesh.new(); a = [[b.verts.new((x + u, y + d, z + v)) for u, v in ((-.12, 0), (.12, 0), (0, -.24))] for d in (0, .02)]; b.faces.new(a[0]); b.faces.new(a[1][::-1]); [b.faces.new((a[0][i], a[0][(i + 1) % 3], a[1][(i + 1) % 3], a[1][i])) for i in range(3)]; bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); return T.mesh_obj(n, b, m, W)
# depth: bunting across the street, flower boxes, planters at the kerb, a soft shadow under everyone and everything
for j, (y, z) in enumerate(((.55, 3.42), (-.25, 3.72))):
    for i in range(46):
        x = -3.6 + .30 * i; zz = z - .20 * math.sin(math.pi * ((x + 3.6 + j * 1.2) % 2.6) / 2.6); q = prism(f"bt{j}{i}", x, y, zz, (sf("bt0", "#e2332f"), sf("bt1", "#ffc23a"), sf("bt2", "#2f7fe0"), sf("bt3", "#8e5bd0"))[(i + j) % 4])
for i, x in enumerate((-2.55, -.45, 1.45, 3.35, 4.45, 6.75, 8.4)):
    box(f"pl{i}", .74, .26, .24, (x, -1.72, .12), sf("plb", "#b0673a"), .02, c=W); r = random.Random(i)
    for k in range(9): T.ell(f"plf{i}{k}", (.085, .08, .075), (x - .30 + .075 * k, -1.74 + .05 * (-1) ** k, .27 + .025 * r.random()), (sf("bush", "#4fae5a"), sf(f"plr{i % 3}", ("#ff5a8a", "#ffd23f", "#ff8a3a")[i % 3]))[k % 2], c=W, seg=14, rings=10)
[shadow(f"sht{i}", rx, ry, (x, y, .004 + .0004 * i)) for i, (x, y, rx, ry) in enumerate([(-.45, .66, 1.05, .42), (EX, .12, .62, .38), (-1.55, 1.40, .32, .22), (4.85, 1.40, .32, .22), (1.72, 1.2, .22, .15), (5.45, 1.2, .22, .15)] + [(t.x, t.y, .52, .32) for t in TY if t.z == 0])]
SW_ = [shadow(f"shw{i}", .27, .16) for i in range(3)]; SS_ = shadow("shs", .26, .16, (-1.52, .40, .0075)); SI_ = shadow("shi", .27, .16, (6.07, -.24, .0075)); [shadow(f"shy{t.i}", .26, .16, (t.x - .57, t.y - .24, t.z + .0085)) for t in TY]
def anim(f):
    for i, o in enumerate(SW_): x_ = -.10 + .98 * i - (f - 777) * .034; o.location = (x_, (-.52, -.72, -.60)[i] - .02, .0085); o.hide_render = x_ < -4.5
    for o in (*ST, *CN): show(o, 0)
    w = math.sin(f * .33)
    # shop: one after the other walks away to the right with a typewriter in the arms
    SELL.at(-1.52, .42, 40); SELL.pose(f, "happy" if f % 36 < 20 else "grin", nb=True, armL=V((-1.18, .30, 1.02 + .05 * w)), armR=V((-1.78, .10, 1.20 + .06 * math.sin(f * .5))), head_tilt=.07 * w)
    for i, (a, o) in enumerate(zip(BY, BT)):
        d = (f - 777) * .034; x = -.10 + .98 * i - d; y = (-.52, -.72, -.60)[i]; walk(a, f, x, y, -76, d + .16 * i, expr=("happy", "grin", "laugh")[i], nb=True, armR=V((x - .46, y + .10, .66)), armL=V((x - .40, y - .20, .64)), head_yaw=.55, head_tilt=.05 * w); bpy.context.view_layer.update(); o.scale = (.40,) * 3; o.location = (x - .37, y - .05, .655 + .014 * abs(math.sin((d + .16 * i) / .66 * math.tau))); o.rotation_euler = (0, 0, D2(-26)); vis = x > -4.5; [setattr(q, "hide_render", not vis) for q in (o,)]
    for i, c in enumerate(CN):
        u = (f - 782 - 9 * i) / 14
        if 0 < u < 1: p = V((-.45 + .3 * (i % 2), -.35, 1.0)).lerp(V((-1.20, .28, 1.02)), u); p.z += .45 * math.sin(math.pi * u); c.location = p; show(c, 1.35 * min(1, u * 8, (1 - u) * 8)); c.rotation_euler = (0, u * 9, .3)
    # typists
    no = ss((f - NO) / 5)
    for t in TY:
        hl, hr = t.play(f, t.i * 13, no); b = .02 * abs(math.sin((f + t.i * 4) * math.pi / 10)) * (1 - no); a = t.a; a.at(t.x - .57, t.y - .22, 38 + 10 * no, t.z); shk = .38 * math.sin((f - NO) * .55) * no; ex = ("happy", "grin", "smile", "happy")[t.i] if f < NO else "skeptical" if t.i % 2 else "smug"
        a.pose(f, ex, nb=True, armL=hr, armR=hl, lean=.16, bob=b, head_tilt=.08 * math.sin((f + t.i * 9) * .2) * (1 - no), head_yaw=.25 * no + shk, head_nod=.05 * math.sin(f * .63 + t.i) * (1 - no))
    # the inventor's new layouts
    k = 0 if f < SH2 else 1; t0 = (SH1, SH2)[k]; la, lb = BL[k], BL[k + 1]; BD.rotation_euler = (-.16, .025 * math.exp(-max(0, f - 896) / 5) * math.sin(f), 0); M = Matrix.Translation(BD.location) @ Matrix.Rotation(-.16, 4, "X")
    for i, c in enumerate(sorted(BK)):
        u = max(0, min(1, (f - t0 - (i * 5) % 4) / 13)); m = math.sin(math.pi * u); g_ = i * 2.39996; r_ = math.sqrt((i + .5) / 26); p = bslot(la, c).lerp(bslot(lb, c), ss(u)).lerp(V((.66 * r_ * math.cos(g_), -.30 - .06 * (i % 3), .20 + .42 * r_ * math.sin(g_))), .9 * m ** 1.3); q = M @ p; rx = math.pi / 2 - .16; rz = 0
        if c in FALL and f > FALL[c]:
            n = f - FALL[c]; g = .0085; h0 = q.z - .02; tl = math.sqrt(2 * h0 / g); vy = -.012 - .003 * (i % 4); vx = .006 * ((i * 3) % 5 - 2); m_ = min(n, tl); q = q + V((vx * m_, vy * m_, -g * m_ * m_ / 2))
            if n > tl: v = (n - tl) / 9; q.z = .025 + .10 * 4 * v * (1 - v) if v < 1 else .025; q.x += vx * min(n - tl, 9); q.y += vy * min(n - tl, 9)
            rx = lerp(math.pi / 2 - .16, 0, ss(n / tl))
        BK[c].location = q; BK[c].rotation_euler = (rx, 0, .4 * m * (-1) ** i)
    X, Y = 6.07, -.22; pr = ss((f - 914) / 6); sad = ss((f - NO - 3) / 6); fl = max(bump(f, SH1 + 2, 9), bump(f, SH2 + 2, 9)); hR = V((EX + .60, EY - .12, 1.02 + .02 * w)); hL = V((X + .30, Y - .14, .74)); hR = hR.lerp(V((EX + .50, EY - .26, 1.38)), fl).lerp(V((EX + .57, EY - .16, 1.20)), pr * (1 - sad)).lerp(V((X - .20, Y - .12, .54)), sad); hL = hL.lerp(V((X + .34, Y - .16, 1.24 + .04 * w)), max(fl, pr * (1 - sad))).lerp(V((X + .18, Y - .14, .52)), sad)
    I.at(X, Y, lerp(-34, -14, pr)); I.pose(f, "smile" if f < SH1 - 2 else "pt_ooh" if f < SH1 + 13 else "confused" if f < SH2 - 3 else "pt_ooh" if f < SH2 + 9 else "laugh" if f < NO + 3 else "worried" if f < 938 else "bs_beg", nb=f > SH1, armR=hR, armL=hL, lean=.10 * sad, head_tilt=.06 * w * (1 - sad) + .10 * sad, head_nod=.16 * sad, squash=1 + .04 * fl - .05 * sad, bob=.04 * pr * (1 - sad) * abs(math.sin(f * .33)))
    for i, o in enumerate(ST): v = (f - 916 - i % 3) / 15; a = math.pi * i / 5; o.location = V((EX + .75 * math.cos(a), EY - .1, 1.25 + .45 * math.sin(a) + .08 * v)); show(o, .10 * math.sin(math.pi * max(0, min(1, v)))); o.rotation_euler = (0, v * 2, 0)
    fx = key(f, (777, -.45), (806, .20), (836, 2.62), (858, 2.95), (880, 5.42), (946, 5.42), e=lambda u: u * u * (3 - 2 * u)); fk = lambda: V((fx, -.25, 1.0))
    cams(f, [(777, 0, 814, (-1.05, -6.3, 1.95), (-.58, .3, 1.44), 50, (-.10, -6.0, 1.75), (-.30, .3, 1.42), 50, 1.2, 5, fk, .1), (806, 24, 874, (2.6, -6.35, 2.0), (3.02, .3, 1.42), 50, (3.45, -6.1, 1.85), (3.10, .3, 1.40), 50, -1.0, 5, fk, .1), (864, 22, 930, (5.0, -4.9, 1.70), (5.38, .1, 1.05), 46, (5.75, -4.6, 1.60), (5.46, .1, 1.05), 46, 1.2, 5, fk, .1), (924, 14, 947, (5.45, -6.25, 1.95), (5.05, .2, 1.50), 52, (5.2, -6.1, 1.90), (5.03, .2, 1.48), 52, -1.2, 5, fk, .1)])
KICKS += [(LATE, .4)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim)
