# The painter's studio. 408-597: "So a painter named Norman Wilkinson says: stop hiding! Stripes! Zigzags! The crazier, the better!" Opens out of black smoke, ends in splashes of paint.
import os, sys; os.environ["BLIGHT"] = "zstudio"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zkit import *; from zkit import _em, _hull, _cyl, _hx
t_ = lambda n, c, s=(.56, .50, .82), **k: T.toon("st_" + n, c, shadow=s, ao=False, **k); YW, TZ = 2.0, .48
WOOD_ = T.toon("st_wood", "#ffffff", tex=P.planks("st_woodp", "#c07a44", "#6e3e2a", 5, joints=False, size=1024, seed=4), shadow=(.56, .46, .74), ao=False); FLR = T.toon("st_floor", "#ffffff", tex=P.planks("st_floorp", "#b8805a", "#6e4636", 8, joints=True, size=1024, seed=9), shadow=(.56, .46, .78)); DARK_ = t_("dark", "#6e4030"); CREAM = t_("cream", "#ffeccb", (.70, .62, .86))
def paper(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#2b7f94")
    for i in range(8): d.rectangle((w * i / 8, 0, w * (i + .5) / 8, h), fill="#338ca0")
    for i in range(8):
        for j in range(8): x, y = w * (i + .25) / 8, h * (j + (.5 if i % 2 else 0) + .25) / 8; d.line([(x, y - 24), (x, y + 22)], fill="#6cc0c8", width=8); d.arc((x - 20, y - 10, x + 20, y + 24), 10, 170, fill="#6cc0c8", width=8); d.line([(x - 13, y - 12), (x + 13, y - 12)], fill="#6cc0c8", width=8)
WALL = T.toon("st_wall", "#ffffff", tex=ctex("st_paper", (1024, 1024), paper), shadow=(.60, .56, .86), ao=False)
f_ = T.box("floor", (7.4, 10, .1), (0, -2.4, -.05), FLR); T.uv_box(f_, 1.8); w_ = box("wall", 7.4, .1, 4.4, (0, YW + .08, 2.1), WALL); T.uv_box(w_, 1.6)
for s in (-1, 1): w_ = box(f"wall{s}", .1, 10, 4.4, (s * 3.4, -2.6, 2.1), WALL); T.uv_box(w_, 1.6)
ib("wains", 7.2, .08, .62, (0, YW, .36), WOOD_, .014); T.uv_box(bpy.data.objects["wains"], 1.2); ib("wrail", 7.2, .13, .07, (0, YW - .01, .70), CREAM, .012); ib("ceil", 7.4, 10, .1, (0, -2.4, 3.55), CREAM, 0)
for i in (-1, 0, 1): ib(f"beam{i}", .24, 9.0, .22, (i * 1.7, -2.2, 3.36), DARK_, .016)
# ---------------- window with the harbour, pictures of the sea
def harb(d, S_):
    w, h = S_
    for i in range(48): u = i / 47; d.rectangle((0, h * .62 * u, w, h * .62 * u + h / 60), fill="#%02x%02x%02x" % tuple(int(lerp(a, b, u)) for a, b in zip((86, 170, 240), (255, 236, 206))))
    for x, y, r in ((.2, .16, .07), (.28, .13, .09), (.37, .17, .06), (.72, .27, .06), (.80, .24, .08), (.88, .28, .055)): d.ellipse((w * (x - r), h * y - w * r * .7, w * (x + r), h * y + w * r * .7), fill="#ffffff")
    d.rectangle((0, h * .60, w, h), fill="#2f8fd0"); d.polygon([(0, h * .60), (0, h * .53), (w * .2, h * .50), (w * .38, h * .57), (w * .5, h * .60)], fill="#7fb87a")
    for x, k, c in ((.30, .9, "#8f98ac"), (.72, 1.3, "#7f889c")):
        X, Y, L = w * x, h * (.62 + .03 * k), w * .16 * k; d.polygon([(X - L, Y - L * .24), (X + L, Y - L * .24), (X + L * .84, Y), (X - L * .84, Y)], fill=c, outline="#2a2440"); d.rectangle((X - L * .45, Y - L * .46, X + L * .3, Y - L * .22), fill=c, outline="#2a2440", width=4); [d.rectangle((X + L * q - L * .07, Y - L * .85, X + L * q + L * .07, Y - L * .44), fill="#4a4660") for q in (-.25, .08)]
    for i in range(16): x, y = w * ((i * .37) % 1), h * (.70 + .28 * ((i * .61) % 1)); d.arc((x - 40, y - 14, x + 40, y + 22), 200, 340, fill="#a8dcf4", width=8)
WX, WZ = -.02, 1.78; o = box("win", 1.50, .03, 1.42, (WX, YW - .01, WZ), selflit("winp", "#ffffff", 1.0) if 0 else T.toon("st_win", "#ffffff", tex=ctex("st_harb", (1024, 970), harb), shadow=(.96, .96, 1.), ao=False)); uvplane(o)
for s in (-1, 1): ib(f"wv{s}", .10, .12, 1.60, (WX + s * .79, YW - .05, WZ), CREAM, .012); ib(f"wh{s}", 1.68, .12 + .10 * (s < 0), .10, (WX, YW - .05 - .05 * (s < 0), WZ + s * .75), CREAM, .012)
ib("wm", .05, .06, 1.44, (WX, YW - .05, WZ), CREAM, .010); ib("wm2", 1.50, .05, .05, (WX, YW - .05, WZ + .16), CREAM, .010)
def seap(k):
    def fn(d, S_):
        w, h = S_; a, b, c = (("#ffb25a", "#ff7a6a", "#3f5fae"), ("#bfe4ff", "#8fc4f0", "#1f8f9c"), ("#5a4a9c", "#b87ac8", "#2a3a7c"))[k]; d.rectangle((0, 0, w, h), fill=a); d.rectangle((0, h * .25, w, h * .5), fill=b); d.ellipse((w * .62, h * .16, w * .80, h * .16 + w * .18), fill="#fff2c0"); d.rectangle((0, h * .55, w, h), fill=c)
        for j in range(4): y = h * (.55 + .12 * j); d.polygon([(0, h)] + [(w * i / 16, y + 16 * math.sin(i * 1.2 + j * 2)) for i in range(17)] + [(w, h)], fill="#%02x%02x%02x" % tuple(min(255, int(v * (1 + .16 * j))) for v in (int(c[1:3], 16), int(c[3:5], 16), int(c[5:], 16)))); d.line([(w * i / 16, y + 16 * math.sin(i * 1.2 + j * 2)) for i in range(17)], fill="#eaf8ff", width=7)
        x, y = w * .36, h * .60; d.polygon([(x - 120, y - 40), (x + 120, y - 40), (x + 90, y + 14), (x - 90, y + 14)], fill="#5a3426"); d.polygon([(x, y - 210), (x, y - 50), (x + 100, y - 50)], fill="#fff6e0"); d.polygon([(x - 10, y - 190), (x - 10, y - 50), (x - 90, y - 50)], fill="#ffe0b0")
    return T.toon(f"st_pic{k}", "#ffffff", tex=ctex(f"st_pic{k}", (640, 512), fn), shadow=(.66, .62, .90), ao=False)
def pic(n, k, w, h, x, z): o = box(n, w, .03, h, (x, YW - .045, z), seap(k)); uvplane(o); I(o, 0); [ib(f"{n}v{s}", .06, .07, h + .12, (x + s * (w / 2 + .02), YW - .05, z), GLD, .010) for s in (-1, 1)]; [ib(f"{n}h{s}", w + .09, .075, .06, (x, YW - .052, z + s * (h / 2 + .02)), GLD, .010) for s in (-1, 1)]
pic("pa", 0, .62, .50, -1.30, 2.12); pic("pb", 2, .50, .40, -1.36, 1.42); pic("pc", 1, .74, .58, 1.36, 2.32); pic("pd", 0, .46, .38, 2.30, 2.30)
# ---------------- shelf with grey models
PAT["zgrey"] = (lambda u, z: (np.abs(z - 1.2) < .05).astype(int), ("#a4adc0", "#838ca2")); PAT["zstr"] = (lambda u, z: band(u + z * .35 + 40, .95), (WHI, BLK)); PAT["zzig"] = (lambda u, z: band(np.abs(u) * 1. + 1.6 * tri((z - .15) / 1.6) + 40, .86), (WHI, BLK))
GREY = pmat("zgrey"); sm_ = Ship("sm0", GREY, .055, False, 25); SME = bakeship(sm_, "smm")
ib("shf", 1.75, .30, .05, (1.72, YW - .20, 1.42), WOOD_, .012); [ib(f"shk{s}", .05, .22, .20, (1.72 + s * .7, YW - .16, 1.30), DARK_, .010) for s in (-1, 1)]
def model(n, me, k, p, yaw=0.):
    o = inst(n, me); o.rotation_mode = "XYZ"; o.scale = (k,) * 3; o.location = V(p) + V((0, 0, .062)); o.rotation_euler = (0, 0, D2(yaw)); [ib(f"{n}s{s}", .035, .12, .055, V(p) + Matrix.Rotation(D2(yaw), 3, "Z") @ V((s * .22 * k / .036, 0, .030)), DARK_, .007) for s in (-1, 1)]; return o
for i, (x, k) in enumerate(((1.30, .036), (2.12, .036))): model(f"mo{i}", SME, k, (x, YW - .20, 1.445))
# ---------------- the table, the wave made of cardboard, pots
TX = .42; ib("tt", 3.3, .98, .07, (TX, -.20, TZ - .035), WOOD_, .014); T.uv_box(bpy.data.objects["tt"], 1.1); ib("tb", 3.1, .80, .40, (TX, -.20, .20), DARK_, .012); [ib(f"td{i}", .70, .03, .28, (TX + (i - 1.5) * .77, -.61, .22), t_("draw", "#d98c50"), .010) for i in range(4)]; [I(T.ell(f"tk{i}", (.028,) * 3, (TX + (i - 1.5) * .77, -.645, .23), GLD, c="noline"), .006) for i in range(4)]
MX, MY, MK = -.10, -.02, .048; Q1, Q2, Q3 = ptex("zgrey", 2048), ptex("zstr", 2048), ptex("zzig", 2048); PM, PK = wipemat("st_model", Q1, Q2, 1., 0., .5); sm1 = Ship("mz", PM, .040, False, 41); MZ = sm1.root; MZ.scale = (MK,) * 3; IMS = [n for n in PM.node_tree.nodes if n.bl_idname == "ShaderNodeTexImage"]; IMG = [bpy.data.images.load(q, check_existing=True) for q in (Q1, Q2, Q3)]
IA = next(n for n in IMS if n.image.filepath.endswith(os.path.basename(Q1))); IB = next(n for n in IMS if n != IA); [ib(f"mzs{s}", .04, .15, .075, (MX + s * .24, MY, TZ + .036), GLD, .008) for s in (-1, 1)]
def wavb(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#1f7fd0")
    for j, c in enumerate(("#3a9ae4", "#1f7fd0", "#125fae")): y = h * (.30 + .24 * j); d.polygon([(0, h)] + [(w * i / 60, y + h * .06 * math.sin(i * .62 + j * 2)) for i in range(61)] + [(w, h)], fill=c); d.line([(w * i / 60, y + h * .06 * math.sin(i * .62 + j * 2)) for i in range(61)], fill="#d8f4ff", width=9)
BD = _em("bd"); BD.location = (MX, -.24, TZ + .014); BH = .31; bm = bmesh.new(); top_ = lambda x: BH - .035 + .035 * abs(math.sin(x * TAU / .36)) ; xs = [(-.53 + 1.06 * i / 60) for i in range(61)]; v0 = [[bm.verts.new((x, y, z)) for x in xs for z in (0, top_(x))] for y in (-.010, .010)]
for i in range(60): a = 2 * i; bm.faces.new((v0[0][a], v0[0][a + 2], v0[0][a + 3], v0[0][a + 1])).material_index = 0; [setattr(bm.faces.new(q), "material_index", 1) for q in ((v0[1][a], v0[1][a + 1], v0[1][a + 3], v0[1][a + 2]), (v0[0][a + 1], v0[0][a + 3], v0[1][a + 3], v0[1][a + 1]), (v0[0][a], v0[1][a], v0[1][a + 2], v0[0][a + 2]))]
bm.faces.new((v0[0][0], v0[0][1], v0[1][1], v0[1][0])).material_index = 1; bm.faces.new((v0[0][-2], v0[1][-2], v0[1][-1], v0[0][-1])).material_index = 1; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); CARD = t_("card", "#e0b070"); o = T.mesh_obj("bdm", bm, [T.toon("st_wave", "#ffffff", tex=ctex("st_wave", (1024, 300), wavb), shadow=(.62, .58, .90), ao=False), CARD], "noline", smooth=False); uv = o.data.uv_layers.new()
for l in o.data.loops: v = o.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x / 1.06 + .5, v.z / BH)
I(o, .009, BD); [ib(f"bds{s}", .05, .014, .24, (s * .30, .019, .13), WOOD_, .006, BD) for s in (-1, 1)]
def pot(n, x, y, cols, z=TZ, r=.055):
    o = lathe(n, [(0, 0), (r * .9, 0), (r, .13), (r * .88, .13), (r * .84, .03), (0, .03)], sf("pt" + n, "#fff0dc", gloss=.4), "noline", 28); o.location = (x, y, z); I(o, .007)
    for i, c in enumerate(cols): a = i * 2.1 + .4; b = brush(f"{n}b{i}", .26, .045, c, .005); aimy(b, V((x + .022 * math.sin(a), y + .02 * math.cos(a), z + .05)), (.22 * math.sin(a), .16 * math.cos(a), 1))
pot("po1", -.86, -.02, ("#e8443c", "#2f7fe8", "#ffc23a")); pot("po2", 1.86, -.30, ("#2fae7a", "#ff8a2a"))
for i, (x, y, c) in enumerate(((-.74, -.46, "#2f7fe8"), (-.93, -.40, "#ffb52e"), (.62, -.50, "#e8443c"))): o = _cyl(f"tin{i}", .062, .085, (x, y, TZ + .0425), sf("ptin", "#cfd6e4", gloss=.4)); I(o, .007); o = _cyl(f"tinp{i}", .054, .012, (x, y, TZ + .087), sf(f"ptp{i}", c, gloss=.5)); I(o, 0)
# ---------------- easel with the sea
EA = _em("ea"); EA.location = (-1.02, .62, 0); EA.rotation_euler = (0, 0, D2(52)); o = box("eac", .62, .035, .50, (0, 0, 1.02), seap(1)); uvplane(o); I(o, .010, EA); ib("eal", .74, .10, .04, (0, -.03, .74), WOOD_, .008, EA)
for i, (a, b) in enumerate((((-.30, .05, 0), (-.06, .06, 1.62)), ((.30, .05, 0), (.06, .06, 1.62)), ((0, .55, 0), (0, .10, 1.55)))): I(rod(f"ear{i}", V(a), V(b), .020, WOOD_, c="noline"), .008, EA, False)
LP = _em("lamp"); LP.location = (.55, .25, 2.36); I(lathe("lps", [(.36, 0), (.32, .10), (.12, .26), (.05, .30), (0, .30)], sf("lampsh", "#ffc23a", gloss=.3), "noline", 40), .012, LP); o = T.ell("lpb", (.10, .10, .11), (0, 0, .03), selflit("bulb", "#fff6c8", 1.15), c="noline"); o.parent = LP; I(rod("lpc", V((0, 0, .28)), V((0, 0, 1.2)), .010, INKT, c="noline"), 0, LP)
# ---------------- people
NW = wilkinson("nw", 2); B1 = brush("b1", .30, .075, BLK, .006); B2 = brush("b2", .30, .075, "#2f7fe8", .006); AD = [admiral("a1", "#aaa2d2", 1.25, 4, .75), admiral("a2", "#d8762a", 1.35, 9, .95), admiral("a3", "#5a4a48", 1.25, 13, .6)]; AP = [(.77, .50), (1.39, .60), (2.01, .50)]; TC, CU, TE = teacup("tc")
STR = _cyl("strm", .017, 1., (0, 0, -.5), sf("ztea", "#c87a2e")); STE = _em("ste"); STR.parent = STE; I(STR, .005, STE, False); PUD = [I(T.ell(f"pud{i}", (r_, r_ * .8, .006), (0, 0, 0), sf("ztea", "#c87a2e"), c="noline", seg=30, rings=8), .006, e=False) for i, r_ in enumerate((.17, .07, .05))]
r = random.Random(5); DR = [[(I(T.ell(f"dr{k}{i}", (.017, .017, .017), (0, 0, 0), sf("zbb" + c[1:], c), c="noline", seg=14, rings=10), .005, e=False), V((r.uniform(-.030, .030), r.uniform(-.028, .004), r.uniform(.012, .034))), r.uniform(.7, 1.3)) for i in range(13)] for k, c in enumerate((BLK, "#2f7fe8"))]
ST = stars(8, "st", "#ffe04a"); C1_ = Cover("csmk", "#3a3350", "#4c4468"); C2_ = Cover("cpnt", "#fffaf0", BLK, seed=5); finish_uv(); tinted(()); KICKS += [(491, .8), (524, 1.3), (539, 1.5), (582, .8)]
E_ = lambda f, *ks: next((k[1] for k in reversed(ks) if f >= k[0]), ks[0][1])
def path(f, *k):
    """smooth way through points: (frame, point)"""
    if f <= k[0][0]: return V(k[0][1])
    for (a, p), (b, q) in zip(k, k[1:]):
        if f <= b: return V(p).lerp(V(q), ss((f - a) / (b - a)))
    return V(k[-1][1])
HIT = [V((-.26, -.20, .86)), V((.05, -.20, .86))]; REST = [V((-.42, -.42, TZ + .046)), V((.20, -.40, TZ + .046))]; RA = [V((.8, -.45, 0)), V((-.75, -.5, 0))]
def anim(f):
    AMB.default_value = (1, 1, 1, 1); light((.50, .72, -.60), 1.); LP.rotation_euler = (.03 * math.sin(f * .06), .035 * math.sin(f * .05 + 1), 0)
    # ---- the model on its stand, painted by two throws
    IA.image, IB.image = (IMG[0], IMG[1]) if f < 534 else (IMG[1], IMG[2]); PK.default_value = lerp(-13.5, 13.5, ss((f - 522) / 6)) if f < 534 else lerp(-13.5, 13.5, ss((f - 537) / 6)); q = max(bump(f, 526, 5), bump(f, 541, 5)); MZ.location = (MX, MY, TZ + .062 + .05); MZ.scale = (MK * (1 + .10 * q), MK * (1 + .10 * q), MK * (1 - .12 * q)); MZ.rotation_euler = (.10 * q * math.sin(f * 2.), 0, 0)
    fb = f - 490; ang = 0 if fb < 0 else (math.pi / 2 + .0) * min(1, (fb / 7) ** 2); bo = .16 * math.sin(math.pi * (fb - 7) / 5) if 7 < fb < 12 else 0; BD.rotation_euler = (ang - bo, 0, 0)
    # ---- Wilkinson
    tn = ss((f - 428) / 11); x, y = -.27, .46; yw = lerp(-72, 6, tn) + 4 * math.sin(f * .07); le = .10 * bump(f, 490, 10) + .07 * bump(f, 521, 6) + .07 * bump(f, 536, 6); NW.at(x, y, yw); st = math.sin(f * .42)
    R0 = V((-.60, .56, .98 + .10 * st)); R = path(f, (408, R0), (427, R0), (438, (-.60, .22, .92)), (460, (-.60, .22, .98)), (468, (-.58, .20, 1.16)), (482, (-.58, .22, 1.10)), (490, (-.38, .06, .98)), (497, (-.38, .04, .88)), (505, (-.60, .14, 1.06)), (513, (-.66, .36, 1.26)), (519, (-.60, .06, 1.12)), (526, (-.48, .05, .86)), (536, (-.56, .16, .82)), (546, (-.60, .18, 1.30)))
    if f < 428: R = R0
    L = path(f, (408, (-.12, .30, .70)), (428, (-.12, .30, .70)), (438, (.05, .22, .80)), (482, (.05, .22, .82)), (505, (.06, .16, 1.04)), (524, (.08, .16, 1.02)), (529, (.14, .36, 1.26)), (534, (.09, .06, 1.12)), (541, (-.02, .05, .86)), (550, (.09, .18, 1.30)))
    if f > 440: R.z += .025 * math.sin(f * .3) * (1 - ss((f - 484) / 4) + ss((f - 498) / 5) * (f < 512)); L.z += .02 * math.sin(f * .27 + 1) * (f < 520)
    if f > 546: R.z += .05 * math.sin((f - 546) * .7) * ss((f - 546) / 5); L.z += .05 * math.sin((f - 546) * .7 + 1.4) * ss((f - 550) / 4)
    NW.pose(f, E_(f, (408, "cc_whistle"), (430, "smile"), (445, "dl_joy"), (461, "smug"), (486, "grin"), (500, "ip_sly"), (516, "pc2_yell"), (526, "dl_joy"), (531, "pc2_yell"), (541, "laugh")), armL=L, armR=R, nb=True, head_yaw=.10 * math.sin(f * .09) * tn, head_tilt=.07 * math.sin(f * .16) + .06 * math.sin(f * .6) * ss((f - 541) / 4), head_nod=.12 * bump(f, 492, 10) + .10 * bump(f, 523, 7) + .10 * bump(f, 538, 7), lean=le, look=0)
    # ---- the two brushes: in the hand, in the air, on the table
    for i, (b, s, rel, hit) in enumerate(((B1, "R", 519, 524), (B2, "L", 534, 539))):
        h = hl(NW, s); up = V(((-.25, .25)[i], -.35, 1)).normalized()
        if i == 0: d = V((-1, .02, .10)).lerp(up, ss((f - 430) / 7)).normalized() if f < 484 else up.lerp(V((.12, -1, -.12)), ss((f - 482) / 7) * (1 - ss((f - 497) / 7))).normalized()
        else: d = up
        d = d.lerp(V((0, .55, .85)), ss((f - rel + 9) / 5)).lerp(V(((.35, -.30)[i], -.5, .6)), ss((f - rel + 3) / 3)).normalized() if f >= rel - 9 else d
        if f <= rel: aimy(b, h, d, (0, -1, .2)); b["r"] = 1
        else:
            P0 = V(((-.60, .06, 1.12), (.09, .06, 1.12))[i]); d0 = V(((.35, -.30)[i], -.5, .6)).normalized()
            if f < hit: u = (f - rel) / (hit - rel); p = P0.lerp(HIT[i], u); p.z += .10 * 4 * u * (1 - u) * .5; p.y = lerp(P0.y, HIT[i].y, u ** .6); an = u * 1.0
            else: u = min(1, (f - hit) / 11); p = HIT[i].lerp(REST[i], u); p.z += 4 * .16 * u * (1 - u); an = 1 + u
            tv = RA[i].normalized(); a = an * math.pi; dz = 1. if u < 1 or f < hit else 0
            if f < hit: dd = (d0 * math.cos(u * 2.2) + V((0, .08, -1)).normalized() * math.sin(u * 2.2)).normalized()
            else: dS = (d0 * math.cos(2.2) + V((0, .08, -1)).normalized() * math.sin(2.2)).normalized(); dd = dS.lerp(tv, ss(u)).normalized()
            aimy(b, p, dd, V((0, -1, .2)).lerp(V((0, -.05, 1)), ss(u) if f >= hit else 0))
    for k, hit in enumerate((524, 539)):
        for o, v, s_ in DR[k]:
            t = f - hit; p = HIT[k] + V((0, -.02, -.16)) + v * t + V((0, 0, -.0042)) * t * t; land = p.z < TZ + .02; p.z = max(p.z, TZ + .035); show(o, 0 if t <= 0 or t > 16 else s_ * (1 - ss((t - 9) / 7))); o.location = p
    # ---- three admirals: lean in, stare, one forgets his tea
    for i, (a, (ax, ay)) in enumerate(zip(AD, AP)):
        li = ss((f - 556 - 3 * i) / 9); gs = bump(f, 541 + 2 * i, 6); hp = bump(f, 583, 5) * (i != 1); a.at(ax - .04 * li, ay - .06 * li, -3 + 2 * i - 5 * i * li); a.z = .03 * hp; ex = (E_(f, (408, "skeptical"), (524, "pt_huh"), (558, "pt_ooh"), (581, "laugh")), E_(f, (408, "skeptical"), (526, "pt_ooh"), (560, "gr_awe"), (587, "nervous")), E_(f, (408, "skeptical"), (528, "pt_huh"), (562, "shock"), (584, "laugh")))[i]
        aL, aR = ((.20, -.06, .60), (-.20, -.06, .60)); 
        if i == 1: aL = (.13, -.27 - .05 * li, .60 + .02 * li + .008 * math.sin(f * .2)); aR = tuple(V((-.15, -.06, .46)).lerp(V((-.15, -.20, .50)), li))
        if i == 0: aL = (.15, -.06, .46); aR = tuple(V(aR).lerp(V((-.20, -.30, .70 + .03 * math.sin(f * .5))), li)); aL = tuple(V(aL).lerp(V((.13, -.25, .78 + .06 * hp)), ss((f - 580) / 4)))
        if i == 2: aL = tuple(V(aL).lerp(V((.27, -.10, 1.08 + .05 * math.sin(f * .7))), ss((f - 566) / 6))); aR = tuple(V(aR).lerp(V((-.27, -.10, 1.08 + .05 * math.sin(f * .7 + 2))), ss((f - 566) / 6)))
        a.pose(f, ex, armL=aL, armR=aR, lean=.02 + .07 * li, head_nod=-.20 - .10 * li + .06 * math.sin(f * .22 + i), head_tilt=(.08 * math.sin(f * .14 + i * 2)) + (.05, -.04, .05)[i] * li, head_yaw=-.05 * li + .1 * math.sin(f * .08 + i), look=0)
    h = hl(AD[1], "L"); ti = ss((f - 573) / 8) - .55 * ss((f - 590) / 6); TC.location = h + V((0, -.015, .022)); TC.rotation_euler = (.16 * ti, 0, 0); CU.rotation_euler = (.95 * ti, 0, 0); TE.scale = (1, 1, 1); TE.location = (0, 0, lerp(.072, .052, ti)); TE.rotation_euler = (-.55 * ti, 0, 0)
    PX, PY = 1.417, .02; bpy.context.view_layer.update(); lip = CU.matrix_world @ V((0, -.071, .087)); fl = f - 578; b0 = lip.z - .009 * max(0, fl) ** 2 * 1.3 - .02; b0 = max(b0, TZ + .004); tp = lip.z; on = 0 < fl < 16; th = (1 - ss((f - 588) / 5)); STE.location = (lip.x, lip.y - .012, tp); show(STE, 1 if on else 0); STE.scale = (max(.02, th), max(.02, th), max(.01, tp - b0)) if on else (1e-4,) * 3
    for i, (o, (dx, dy, t0)) in enumerate(zip(PUD, ((0, 0, 583), (.27, -.07, 585), (-.20, -.13, 586)))): o.location = (PX + dx, PY + dy, TZ + .009); u = ss((f - t0) / 9); show(o, 1); o.scale = (max(1e-4, u),) * 2 + (1 if u > 0 else 1e-4,)
    burst(ST, f, 540, V((MX, .16, .98)), .5, .9, .07, 13, -.35 * math.pi, 1.35 * math.pi) if 0 else [show(o, 0) for o in ST]
    # ---- camera
    cams(f, [(408, 0, 455, (.12, -1.95, 1.12), (-.43, .5, .92), 47, (-.10, -1.88, 1.10), (-.33, .5, .92), 46, .8, 7, V((-.3, .4, 1.)), .0), (446, 22, 515, (-.08, -2.32, 1.24), (-.26, .3, .85), 46, (-.20, -2.32, 1.22), (-.30, .3, .84), 49, -.8, 7, V((-.2, .2, .9)), .0), (512, 10, 556, (-.24, -2.27, 1.24), (-.17, .2, .84), 47, (.02, -2.12, 1.18), (-.10, .2, .84), 45, .8, 7, V((-.2, .1, .8)), .0),
             (551, 20, 598, (1.10, -3.05, 1.46), (1.34, .5, .99), 52, (1.32, -2.95, 1.40), (1.40, .5, .95), 53, -1.0, 8, V((1.1, .5, 1.)), .0)])
    C1_.set(1 - (f - 408) / 9 if f < 417 else 0); C2_.set(max(0, (f - 590) / 7))
if __name__ == "__main__": big_noshadow(); finish(anim)
