# Home, one long set that the camera travels along. 398-500 "He ran home and told his wife, Betty: I can make a toy out of this!"   501-594 "Getting the steel just right took about two years."   595-668 "Betty opened the dictionary and found the perfect name."
import os; os.environ["BLIGHT"] = "golden"
from kit import *; from kit import _em, _hull, _cyl, _ink_hull_mat
CRM = tn("hm_crm", "#fff0d2", (.80, .72, .84)); WD = tn("hm_wd", "#a85a34"); XA, XB_, XC, XE = 4.30, 7.62, 11.32, 15.2; YB = 2.6; HC = 2.78
# ---------------- street
def sky(d, S_):
    grad(d, S_, "#2f8bee", "#86c9fb", "#fff0d0"); w, h = S_
    for x, y, r in ((.10, .30, .05), (.15, .26, .07), (.21, .31, .05), (.44, .16, .05), (.50, .14, .06), (.80, .30, .06), (.86, .27, .07)): d.ellipse((w * (x - r), h * y - w * r * .5, w * (x + r), h * y + w * r * .4), fill="#ffffff")
picture("sky", tex("sl_hm_sky", (1400, 900), sky), 34, 20, (1, 24, 7.2), c="noline", d=.05); wb("lawn", 26, 27, .1, (-1, 10.3, -.06), tn("hm_lawn", "#6cc04a")); wb("walk", 13, 1.25, .04, (-2.2, .72, .0), ttex("hm_walk", P.tiles("sl_hm_walk", "#f0d6a8", "#e6c48e", n=4), ), 1.3); wb("front", 13, 3.6, .1, (-2.2, -1.72, -.035), tn("hm_front", "#5fb445"))
bm = bmesh.new()                                                              # picket fence, one mesh of separate solid pickets
for i in range(30):
    x = XA - .32 - i * .27; q = [(-.075, 0), (.075, 0), (.075, .62), (0, .74), (-.075, .62)]; a = [bm.verts.new((x + u, 1.62, v)) for u, v in q]; b = [bm.verts.new((x + u, 1.68, v)) for u, v in q]; bm.faces.new(a[::-1]); bm.faces.new(b)
    for j in range(5): bm.faces.new((a[j], a[(j + 1) % 5], b[(j + 1) % 5], b[j]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); fe = T.mesh_obj("fence", bm, mt("hm_fen", "#fff6e2", shade=(.76, .72, .88)), "noline", smooth=False); _hull(fe, .010, taper=0); [hb(f"fr{i}", 8.2, .05, .08, (XA - 4.2, 1.72, z), mt("hm_fen2", "#e8d8c8"), .01, .008) for i, z in enumerate((.20, .50))]
def tree(n, x, y, k, c): hrod(n + "t", V((x, y, -.1)), V((x, y, 1.3 * k)), .10 * k, mt("hm_trunk", "#8a4f34"), .012); e = _em(n); e.location = (x, y, 1.75 * k); blob(n + "l", [((0, 0, 0), (.62 * k, .55 * k, .58 * k), (0, 0, 0)), ((-.42 * k, 0, -.20 * k), (.42 * k, .4 * k, .36 * k), (0, 0, 0)), ((.44 * k, 0, -.16 * k), (.42 * k, .4 * k, .38 * k), (0, 0, 0))], mt("lf" + c[1:], c, shade=(.55, .66, .74)), .018, e)
tree("t1", .7, 3.4, 1.15, "#4fb04a"); tree("t2", 3.1, 4.2, 1.3, "#3fa356"); tree("t3", -1.9, 3.6, 1.2, "#f0a92e")
def house(n, x, y, c, r):
    e = _em(n); e.location = (x, y, 0); hb(n + "b", 2.6, 2.2, 1.9, (0, 0, .95), mt("ho" + c[1:], c), .02, .02, e); p = prism(n + "r", [(-1.55, 1.8), (1.55, 1.8), (.9, 3.0), (-.9, 3.0)], 0, 2.5, mt("hr" + r[1:], r), e, .02); p.location.y = 0
    for i in (-1, 1): hb(f"{n}w{i}", .56, .08, .66, (i * .70, -1.13, 1.05), CRM_, .012, .014, e); hb(f"{n}g{i}", .42, .08, .52, (i * .70, -1.17, 1.05), mt("hm_gl", "#5fb4ea"), .01, .010, e)
CRM_ = mt("hm_crm2", "#fff2da"); house("h1", -.6, 7.6, "#ef7a5a", "#7a4fc0"); house("h2", 3.0, 8.0, "#ffc94a", "#c8405a"); house("h3", -4.2, 7.8, "#5fbdb0", "#c8643c")
bm_ = lth("mail", [(0, .02), (.10, .02), (.10, .26), (.07, .32), (0, .33)], mt("hm_mail", "#e2332f", gloss=.3), (3.62, 1.36, .66), .008); hrod("mailp", V((3.62, 1.36, -.02)), V((3.62, 1.36, .70)), .028, WD, .008)
for i in range(6): pot(f"fl{i}", (XA - .75 - i * 1.15, 2.05, -.12), .9, "#c8643c", "#3fa356", 7, i)
# ---------------- the house: floors, back walls, cut walls with openings, roof
def stripes(a, b, n=6):
    def fn(d, S_): w, h = S_; d.rectangle((0, 0, w, h), fill=a); [d.rectangle((w * i / n, 0, w * (i + .5) / n, h), fill=b) for i in range(n)]
    return fn
WL = ttex("hm_wl", tex("sl_hm_wl", (512, 512), stripes("#ff8f7a", "#ff9f88"))); WG = ttex("hm_wg", P.planks("sl_hm_wg", "#5fb09a", "#458f80", 6, knots=False, nails=False, grain=.12, size=512)); WP = ttex("hm_wp", tex("sl_hm_wp", (512, 512), stripes("#6a3f9e", "#7447a8")))
FA = ttex("hm_fa", P.planks("sl_hm_fa", "#d98a46", "#8e4e2c", 6, joints=True, size=1024)); FB_ = ttex("hm_fb", P.tiles("sl_hm_fb", "#f2dfb8", "#d8705a", n=4)); FC = ttex("hm_fc", P.planks("sl_hm_fc", "#b5623a", "#733622", 6, joints=True, size=1024))
WIN = ((5.62, 1.0), (9.45, 1.35)); WZ, WH = 1.80, 1.0
def back(n, x0, x1, m, hole=None):
    if not hole: wb(n, x1 - x0, .14, HC + .1, ((x0 + x1) / 2, YB + .07, HC / 2), m, 1.4); return
    c, w = hole; wb(n + "a", c - w / 2 - x0, .14, HC + .1, ((x0 + c - w / 2) / 2, YB + .07, HC / 2), m, 1.4); wb(n + "b", x1 - c - w / 2, .14, HC + .1, ((x1 + c + w / 2) / 2, YB + .07, HC / 2), m, 1.4); wb(n + "c", w, .14, WZ - WH / 2 + .05, (c, YB + .07, (WZ - WH / 2) / 2 - .025), m, 1.4); z = WZ + WH / 2; wb(n + "d", w, .14, HC + .05 - z, (c, YB + .07, (HC + .05 + z) / 2), m, 1.4)
    lattice(n + "l", ((c - w / 2 - .09, c - w / 2 + .03), (c - .025, c + .025), (c + w / 2 - .03, c + w / 2 + .09)), ((WZ - WH / 2 - .09, WZ - WH / 2 + .03), (WZ + .02, WZ + .07), (WZ + WH / 2 - .03, WZ + WH / 2 + .09)), YB - .08, YB + .04, CRM); wb(n + "s", w + .3, .18, .06, (c, YB - .08, WZ - WH / 2 - .12), CRM)
back("bl", XA, XB_, WL, WIN[0]); back("bg", XB_, XC, WG, WIN[1]); back("bp", XC, XE, WP)
for i, (a, b, m, c) in enumerate(((XA, XB_, FA, "#fff0d2"), (XB_, XC, FB_, "#fff0d2"), (XC, XE, FC, "#ffc94a"))):
    wb(f"fl_{i}", b - a, 5.9, .1, ((a + b) / 2, -.30, -.035), m, 1.5); wb(f"sk{i}", b - a, .06, .16, ((a + b) / 2, YB - .02, .09), tn("sk" + c[1:], c)); wb(f"cr{i}", b - a, .07, .12, ((a + b) / 2, YB - .025, HC - .05), tn("sk" + c[1:], c))
ENDC = tn("hm_end", "#ffe9c4", (.82, .74, .86)); TR = mt("hm_tr", "#fff2da"); OY0, OY1, OZ = .22, 1.42, 1.86
def cutwall(n, x, t, m):
    """wall across the picture, open towards us, with a door hole and a frame round it"""
    wb(n + "a", t, OY0 + .30, HC, (x, (OY0 - .30) / 2, HC / 2), m); wb(n + "b", t, YB - OY1 + .1, HC, (x, (OY1 + YB + .1) / 2, HC / 2), m); wb(n + "c", t, OY1 - OY0 + .04, HC - OZ, (x, (OY0 + OY1) / 2, (HC + OZ) / 2), m); wb(n + "e", t + .03, .05, HC, (x, -.315, HC / 2), ENDC)
    for s, y in (("l", OY0 + .02), ("r", OY1 - .02)): wb(n + "f" + s, t + .10, .09, OZ + .05, (x, y, OZ / 2), CRM)
    wb(n + "ft", t + .10, OY1 - OY0 + .06, .09, (x, (OY0 + OY1) / 2, OZ + .02), CRM)
cutwall("wa", XA, .16, tn("hm_wa", "#ffd884")); cutwall("wb", XB_, .14, tn("hm_wb", "#ffb09a")); cutwall("wc", XC, .14, tn("hm_wc", "#8a66c0"))
wb("ceil", XE - XA + .2, 3.2, .10, ((XA + XE) / 2, 1.25, HC + .05), CRM); rf = prism("roof", [(XA - .62, HC + .08), (XE, HC + .08), (XE, HC + 1.5), (XA + .75, HC + 1.5)], 1.2, 3.5, mt("hm_roof", "#c8405a"), None, .014)
DOOR = _em("door"); DOOR.location = (XA + .02, OY1 - .06, 0); hb("dp", .055, OY1 - OY0 - .14, OZ - .06, (0, -(OY1 - OY0 - .14) / 2, OZ / 2 - .01), mt("hm_door", "#2f9c96"), .012, .009, DOOR); [hb(f"dpp{i}{s}", .02, .66, .56, (s * .034, -.52, z), mt("hm_door2", "#46b8b0"), .008, .005, DOOR) for i, z in enumerate((.50, 1.28)) for s in (-1, 1)]; [T.ell(f"dk{s}", (.035,) * 3, (s * .07, -.97, .88), GLD, c="noline", seg=16, rings=10) for s in (-1, 1)]; [setattr(bpy.data.objects[f"dk{s}"], "parent", DOOR) for s in (-1, 1)]
# living room
def garden(d, S_): grad(d, S_, "#54aef4", "#c8ecff"); w, h = S_; d.ellipse((-w * .3, h * .55, w * .7, h * 1.6), fill="#5fbf5a"); d.ellipse((w * .4, h * .62, w * 1.4, h * 1.6), fill="#3fa050"); d.ellipse((w * .62, h * .28, w * .92, h * .66), fill="#4fb04a"); d.rectangle((w * .75, h * .6, w * .79, h * .8), fill="#8a4f34")
picture("gv", tex("sl_hm_gv", (700, 700), garden), 1.12, 1.12, (WIN[0][0], YB + .30, WZ), c="noline", d=.03)
SOF = mt("hm_sof", "#3f7fd8"); SOF2 = mt("hm_sof2", "#5f9ae8"); hb("so1", 1.42, .60, .30, (6.72, 2.10, .25), SOF, .06, .012); hb("so2", 1.42, .20, .72, (6.72, 2.38, .50), SOF, .07, .012); [hb(f"so3{s}", .20, .62, .52, (6.72 + s * .74, 2.09, .30), SOF, .07, .012) for s in (-1, 1)]; [hb(f"so4{s}", .60, .48, .15, (6.72 + s * .31, 2.04, .44), SOF2, .05, .009) for s in (-1, 1)]; c_ = hb("cu", .34, .12, .32, (6.32, 2.10, .66), mt("hm_cu", "#ffd23f"), .05, .009, rot=(-.25, 0, .2))
def fam(d, S_): w, h = S_; d.rectangle((0, 0, w, h), fill="#ffd98a"); [(d.ellipse((w * x - 70, h * .22, w * x + 70, h * .22 + 130), fill="#ffffff", outline="#2a2240", width=8), d.ellipse((w * x - 55, h * .22 + 135, w * x + 55, h * .95), fill=c, outline="#2a2240", width=8), d.pieslice((w * x - 74, h * .17, w * x + 74, h * .22 + 100), 180, 360, fill=hc, outline="#2a2240", width=8)) for x, c, hc in ((.32, "#3f9be6", "#7a4526"), (.68, "#22a35a", "#c2502a"))]
framed("fam", tex("sl_hm_fam", (520, 420), fam), .54, .44, (6.90, YB, 1.74), "#8a5ad0"); rug = lathe("rug", [(0, .012), (.95, .012), (.95, -.02), (0, -.02)], tn("hm_rug", "#2f9c96"), "noline", 60); rug.scale.y = .62; rug.location = (5.95, .72, .016); _hull(rug, .009, taper=0); rg2 = lathe("rug2", [(0, .001), (.80, .001), (.80, -.01), (0, -.01)], tn("hm_rug2", "#ffd86a"), "noline", 60); rg2.scale.y = .62; rg2.location = (5.95, .72, .0345)
hb("stn", .40, .36, .62, (7.17, 1.18, .33), mt("hm_stn", "#c8643c"), .015, .009); lth("vas", [(0, 0), (.05, 0), (.085, .08), (.05, .18), (.06, .21), (0, .20)], mt("hm_vas", "#ffd23f", gloss=.4), (7.17, 1.16, .66), .007)
for i in range(5): a = i * 1.256; hrod(f"vs{i}", V((7.17, 1.16, .84)), V((7.17 + .11 * math.cos(a), 1.16 + .10 * math.sin(a), 1.06 + .03 * (i % 2))), .008, mt("hm_stem", "#3fa356"), .004); q = T.ell(f"vf{i}", (.048, .048, .040), (7.17 + .12 * math.cos(a), 1.16 + .11 * math.sin(a), 1.09 + .03 * (i % 2)), mt("hm_vf" + str(i % 2), ("#ffffff", "#ff5f8a")[i % 2]), c="noline", seg=14, rings=10); _hull(q, .006, taper=0)
pendant("pe1", (5.6, 1.2, 2.32), .42, "#ffc23a")
# ---------------- home workshop: long bench, years going by in the window
SW = 1.66
def seasons(d, S_):
    w, h = S_; n = 4; k = w / n
    for i, (a, b, g1, g2, tr) in enumerate((("#4fa8f2", "#cdeeff", "#7fd05a", "#5fb84a", "#ff9fc0"), ("#2f8bee", "#a8dcff", "#4fae3f", "#3f9a3a", "#2f8f3f"), ("#f2a24a", "#ffe6b0", "#d9a03f", "#c07f30", "#e2602a"), ("#7f9be0", "#dfe8fb", "#ffffff", "#e8effa", "#eef4ff"))):
        x = int(i * k); [d.rectangle((x, y, x + k, y + 3), fill=tuple(int(lerp(int(a[j:j + 2], 16), int(b[j:j + 2], 16), y / h)) for j in (1, 3, 5))) for y in range(0, h, 3)]
        d.polygon([(x, h), (x, h * .66), (x + k * .3, h * .56), (x + k * .7, h * .66), (x + k, h * .60), (x + k, h)], fill=g1); d.polygon([(x, h), (x, h * .82), (x + k * .5, h * .74), (x + k, h * .84), (x + k, h)], fill=g2); d.rectangle((x + k * .58, h * .44, x + k * .63, h * .78), fill="#7a4a34"); [d.ellipse((x + k * (.60 + u) - k * r, h * v - k * r, x + k * (.60 + u) + k * r, h * v + k * r), fill=tr) for u, v, r in ((-.09, .42, .10), (.08, .40, .11), (0, .30, .12))]
        if i == 3: [d.ellipse((x + k * ((j * .377) % 1) - 7, h * ((j * .211) % .9) - 7, x + k * ((j * .377) % 1) + 7, h * ((j * .211) % .9) + 7), fill="#ffffff") for j in range(26)]
SEA = _em("sea"); picture("seap", tex("sl_hm_sea", (2400, 640), seasons), SW * 4, 1.12, (0, YB + .30, WZ), SEA, c="noline", d=.03)
BY, BZ = .72, .54; BEN = mt("hm_ben", "#e39a4e"); hb("ben", 2.95, .56, .07, (9.42, BY, BZ - .035), BEN, .012, .010); [hb(f"bel{i}", .10, .10, .58, (x, y, .27), WD_ if False else mt("hm_bel", "#a85a34"), .012, .009) for i, (x, y) in enumerate(((8.05, .52), (10.78, .52), (8.05, .94), (10.78, .94)))]; hb("beb", 2.66, .05, .16, (9.42, .50, .39), mt("hm_bel", "#a85a34"), .01, .008)
hb("sh1", 1.0, .24, .05, (10.70, YB - .14, 1.42), BEN, .01, .009)
for i, (x, c, h) in enumerate(((10.34, "#e2332f", .20), (10.60, "#ffc23a", .26), (10.86, "#3f7fd8", .18), (11.08, "#8e5bd0", .24))): lth(f"can{i}", [(0, 0), (.09, 0), (.09, h), (0, h)], mt("can" + c[1:], c), (x, YB - .15, 1.45), .008, seg=24)
peg = wb("peg", .70, .04, .80, (8.30, YB - .025, 1.72), tn("hm_peg", "#ffd890")); 
for i, x in enumerate((8.10, 8.30, 8.50)): hrod(f"tl{i}", V((x, YB - .09, 1.42)), V((x, YB - .09, 1.80)), .018, mt("hm_tl", "#c8405a"), .007); hb(f"th{i}", (.16, .06, .10)[i], .06, (.08, .20, .12)[i], (x, YB - .09, 1.86), mt("hm_ir", "#8792ac"), .012, .007)
REEL = lth("reel", [(0, -.09), (.17, -.09), (.17, -.06), (.10, -.05), (.10, .05), (.17, .06), (.17, .09), (0, .09)], mt("hm_reel", "#c8643c"), (8.02, 2.28, .20), .009, rot=X90); [torus(f"rw{i}", .115 + .006 * (i % 2), .014, (8.02, 2.28 + (i - 1.5) * .024, .20), X90, COILI, c="noline", seg=30) for i in range(4)]
hb("box", .34, .40, .15, (10.13, BY, BZ + .075), mt("hm_box", "#7a4fc0"), .012, .009); pendant("pe2", (9.35, 1.6, 2.34), .42, "#c8405a")
# ---------------- study: desk, giant dictionary, wall of books
hb("bc", 2.5, .34, 2.3, (13.15, YB - .20, 1.15), mt("hm_bc", "#8a4530"), .015, .010); R0 = random.Random(5)
for r in range(4):
    z = .16 + r * .54; wb(f"bcd{r}", 2.34, .05, .47, (13.15, YB - .375, z + .235), tn("hm_bcd", "#4a2438"), c="noline"); hb(f"bcs{r}", 2.36, .12, .05, (13.15, YB - .40, z - .02), mt("hm_bcs", "#c8643c"), .008, .007); x = 12.05
    while x < 14.2: w = R0.uniform(.10, .15); h = R0.uniform(.30, .42); c = R0.choice(("#e2466a", "#ffc23a", "#2f9c96", "#3f7fd8", "#ff7a4a", "#fff0c8", "#5fb84a")); x += w + (.10 if R0.random() < .12 else .006); hb(f"bo{r}{int(x * 1000)}", w - .008, .10, h, (x - w / 2, YB - .43, z + .005 + h / 2), mt("bo" + c[1:], c), .012, .006) if x < 14.24 else None
DX, DY, DZ = 12.55, .72, .60; hb("dk", 1.72, .66, .07, (DX, DY, DZ - .035), mt("hm_dk", "#ffb04a"), .015, .010); [hb(f"dkl{s}", .42, .58, .54, (DX + s * .60, DY + .02, .26), mt("hm_dkl", "#d8743c"), .012, .010) for s in (-1, 1)]; [hb(f"dkd{s}{i}", .32, .03, .19, (DX + s * .60, DY - .285, .15 + .23 * i), mt("hm_dkd", "#f09a58"), .01, .006) for s in (-1, 1) for i in (0, 1)]
lth("la1", [(0, 0), (.09, 0), (.09, .02), (.018, .04), (.018, .34), (0, .34)], GLD, (13.24, .84, DZ), .007); lth("la2", [(.05, .20), (.17, .02), (.155, .02), (.04, .19)], mt("hm_la", "#3fc07a", gloss=.4), (13.24, .84, DZ + .28), .008); GL = glow("lg", (13.24, .70, DZ + .28), .34, "#ffe08a", .32)
BW, BD = .36, .46; COV = mt("hm_cov", "#d8323a"); PAG = mt("hm_pag", "#fff4da", shade=(.80, .74, .86)); BK = _em("bk"); BK.location = (DX, DY - .02, DZ + .012)
def ptex(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#fff6de")
    for c in (0, 1):
        for i in range(17): x = w * (.07 + .47 * c); L = w * (.38 if i % 5 else .24); y = h * (.06 + .053 * i); d.rectangle((x, y, x + L, y + h * .018), fill="#b8a8b4" if i % 5 else "#6a5470")
PT = T.toon("sl_page", "#ffffff", tex=tex("sl_hm_page", (512, 640), ptex), shadow=(.82, .76, .88))
hb("bc0", BW + .03, BD + .04, .016, (-(BW + .03) / 2, 0, -.002), COV, .004, .007, BK); hb("bcsp", .05, BD + .04, .016, (0, 0, -.003), COV, .004, .007, BK); CV = _em("cv"); CV.parent = BK; hb("bc1", BW + .03, BD + .04, .016, (-(BW + .03) / 2, 0, 0), COV, .004, .007, CV); hb("bc1g", BW * .6, BD * .12, .006, (-(BW) / 2, .08, .009), GLD, .002, .003, CV)
BLK = [hb(f"blk{s}", BW, BD, 1., (0, 0, .5), PAG, 0.0001, 0, BK) for s in (0, 1)]; BLH = []
for s, o in enumerate(BLK): bq = T.bm_box(BW + .014, BD + .014, 1.); bmesh.ops.reverse_faces(bq, faces=bq.faces[:]); h_ = T.mesh_obj(f"blh{s}", bq, _ink_hull_mat(), "noline", smooth=False); h_.visible_shadow = False; BLH.append(h_); h_.parent = BK
def sheet(n):
    me = bpy.data.meshes.new(n); m = 10; F = [(i, i + 1, i + 1 + m + 1, i + m + 1) for i in range(m)]; me.from_pydata([(0, 0, 0)] * (2 * m + 2), [], F); uv = me.uv_layers.new(name="UVMap"); [setattr(uv.data[l], "uv", ((me.loops[l].vertex_index % (m + 1)) / m, me.loops[l].vertex_index // (m + 1))) for l in range(len(me.loops))]; me.materials.append(PT); me.shade_smooth(); o = bpy.data.objects.new(n, me); T.link(o, "noline"); o.parent = BK; return o
def bend_sheet(o, phi, curl, z, w=BW, d=BD):
    """phi 0 = lying on her right hand side (-x), pi = lying on the other side"""
    P_ = []; x = z_ = 0; m = 10; L = [(0, 0)]
    for i in range(m): a = phi + curl * ((i + .5) / m - .35); x -= math.cos(a) * w / m; z_ += math.sin(a) * w / m; L.append((x, z_))
    co = [(x, y, z + max(q, 0)) for y in (-d / 2, d / 2) for x, q in L]; o.data.vertices.foreach_set("co", np.array(co, "f4").ravel()); o.data.update()
TOPS = [sheet("tp0"), sheet("tp1")]; FLY_ = [sheet(f"fp{i}") for i in range(9)]
def fold_outline(o): return None
HL = _em("hl"); GWS = None; hb("hlb", .10, .026, .004, (0, 0, 0), T.flat("hm_hl", "#ffe04a", 1.2), 0, 0, HL); GW = glow("gw", (DX - .17, DY - .22, DZ + .17), .17, "#fff0a0", .34)
GWS = V(GW.scale)
finish_uv()
# ---------------- cast
R_ = richard(); B_ = betty(); SP = Spring(R=.165, ra=.0135, rr=.022, ol=.0068); kw = dict(N=10, R=.135, ra=.012, rr=.020, ol=.0065); S1 = Spring("s1", mat=(RUSTY, RUSTI), **{**kw, "N": 9, "ra": .015, "rr": .025}); S2 = Spring("s2", **{**kw, "N": 9, "rr": .012, "ra": .009}); S3 = Spring("s3", mat=(RUSTY, RUSTI), **kw); S4 = Spring("s4", **{**kw, "ra": .0125}); ST = stars(10); PF = puffs(5, "pf") if False else None
RUN = lambda f: 1.55 + .148 * (f - 398); X1 = 5.50; F1 = 398 + (X1 - 1.55) / .148 + 4
def runx(f): u = (f - 398) / (F1 - 398); return 1.55 + (X1 - 1.55) * (u if u < .7 else .7 + .3 * (1 - (1 - (u - .7) / .3) ** 2) * .5 * 2 * (1.0) if False else clamp(u) * (1.35 - .35 * clamp(u) ** 2.0) / 1.0 if False else 1 - (1 - clamp(u)) ** 1.25)
PATH = [(398, (1.60, -3.25, 1.20), (1.78, .8, 1.12), 47), (412, (3.72, -3.25, 1.24), (3.90, .8, 1.12), 47), (425, (5.22, -3.05, 1.28), (5.42, .8, 1.10), 47), (452, (5.92, -2.62, 1.22), (5.93, .8, 1.04), 47), (484, (6.02, -2.40, 1.20), (5.98, .8, 1.02), 47), (500, (6.42, -2.62, 1.26), (6.50, .8, 1.04), 47), (511, (7.62, -2.75, 1.30), (7.72, .8, 1.03), 47), (522, (8.62, -2.62, 1.30), (8.72, .8, 1.00), 47), (546, (9.28, -2.45, 1.32), (9.30, .8, 1.00), 47), (576, (10.15, -2.50, 1.30), (10.12, .8, 1.00), 47), (592, (11.55, -2.75, 1.36), (11.70, .8, .98), 47), (608, (12.45, -2.45, 1.56), (12.52, .8, .92), 47), (630, (12.44, -2.00, 1.58), (12.46, .8, .94), 47), (650, (12.26, -2.12, 1.48), (12.28, .8, .97), 47), (669, (12.20, -2.22, 1.40), (12.24, .8, .98), 47)]
def held(sp, a, off, st=1., bend=0., k=.8, tilt=0., f=0): h = (a.ch.hand_world("L") + a.ch.hand_world("R")) / 2; sp.free(Matrix.Translation(h + V(off)) @ Euler((0, tilt, a.yaw)).to_matrix().to_4x4(), st, bend, k)
def anim(f):
    [show(o, 0) for o in ST]; w = math.sin(f * .33); SEA.location.x = WIN[1][0] + 1.5 * SW - 3 * SW * sum(ss((f - t) / 13) for t in (531, 551, 571)) / 3
    DOOR.rotation_euler = (0, 0, 1.45 * eo(clamp((f - 411) / 6), 2.5) - .10 * math.exp(-max(0, f - 417) / 6) * math.sin(max(0, f - 417) * .9)); burst(ST, f, 416, (XA + .62, 1.62, 1.86), .16, .34, .07, 13) if f < 430 else None
    [show(o, 0) for o in FLY_]; show(GW, 0); show(HL, 0)
    for s in (S1, S2, S3, S4): s.on(f > 494)
    # ---- Richard
    if f < 492:
        x = runx(f); d = x - 1.55; m = 1 - ss((f - F1 + 5) / 5); yw = 76 - 38 * ss((f - F1 + 5) / 7); y = .78; ph = (f - 398)
        R_.at(x, y, yw)
        if f < F1:
            walk(R_, f, x, y, yw, d, m, st=.40, expr="dl_joy" if f < 412 else "laugh" if f < 418 else "dl_joy", lean=.20 * m, armR=wpt(R_, (-.24, -.27, .80 + .03 * math.sin(d * 7.8))), armL=wptf2(R_, (.20, -.16, .72), (.10, -.36, .86), ss((f - 409) / 4) * (1 - ss((f - 417) / 5))), head_yaw=-.42, nb=True)
            h = R_.ch.hand_world("R"); b = .9 + .5 * math.sin(ph * .7); SP.free(Matrix.Translation(h + V((.05, -.05, .02 + .02 * math.sin(ph * .8)))) @ Euler((0, -.9 + .22 * math.sin(ph * .8), 0)).to_matrix().to_4x4(), 1.25 + .15 * math.sin(ph * .8), b, .82)
        else:
            t = f - F1; q = ss((f - 443) / 10); s_ = math.sin((f - 446) * .30) * q; a1, a2 = [wpt(R_.at(X1, y, 38) or R_, (sx * .23, -.27, .53 + sx * .12 * s_)) for sx in (1, -1)]; hp = .07 * abs(math.sin((f - 470) * .30)) * (470 < f < 470 + 21)
            R_.at(X1, y, 38, hp); wh = 1 - ss((f - F1) / 6); a1, a2 = V(a1) + V((0, 0, hp)), V(a2) + V((0, 0, hp)); ex = "dl_joy" if f < 455 else "grin" if f < 466 else "dl_joy" if f < 490 else "happy"
            hd = wpt(R_, (-.24, -.27, .80)); R_.pose(f, ex, armL=a1.lerp(wpt(R_, (.20, -.16, .72)), wh), armR=a2.lerp(hd, wh), head_yaw=.22 + .10 * math.sin(f * .16), head_nod=.12 * bump(f, 458, 8) + .05 * w, head_tilt=.10 * math.sin(f * .15), lean=.05 + .03 * w, nb=True)
            hL, hR = R_.ch.hand_world("L"), R_.ch.hand_world("R"); g = ss((f - F1) / 7); up = V((0, 0, .05))
            if g < 1: b = lerp(.9 + .5 * math.sin((F1 - 398) * .7), 2.6, g); M0 = hR + V((.05, -.05, .03)); mid = M0.lerp((hL + hR) / 2 + V((0, 0, .14)), g); SP.free(Matrix.Translation(mid) @ Euler((0, lerp(-.9, -math.pi / 2, g), lerp(0, R_.yaw, g))).to_matrix().to_4x4(), lerp(1.25, 1.35, g), b, lerp(.82, .72, g))
            else: SP.arc(hR + up, hL + up, (0, 0, 1), (0, 0, -1), .22 + .03 * s_, side=tuple(Matrix.Rotation(R_.yaw, 3, "Z") @ V((0, 1, 0))), k=.72, even=.35)
    elif f < 522:                                                    # off to the workshop with it
        u = clamp((f - 492) / 26); u = u * .8 + .2 * ss(u); x = lerp(X1, 8.72, u); y = lerp(.78, .36, ss((x - X1) / .55)) + .79 * ss((x - 6.75) / 1.15); d = (x - X1); m = ss((f - 492) / 3) * (1 - ss((f - 515) / 4)); yw = 38 + 42 * ss((f - 492) / 4) + 26 * bump(f, 505, 6) - 80 * ss((f - 513) / 6); R_.at(x, y, yw); walk(R_, f, x, y, yw, d, m, st=.40, expr="dl_joy" if f < 508 else "grin", lean=.16 * m, armR=wpt(R_, (-.13, -.30, .72)), armL=wpt(R_, (.13, -.30, .72)), head_yaw=-.42 * m, nb=True); held(SP, R_, (.0, -.0, .06), 1.05, .2, lerp(.72, .82, ss((f - 492) / 12)), 0, f)
    elif f < 598:
        xs = lerp(8.72, 9.24, ss((f - 535) / 8)); xs = lerp(xs, 9.53, ss((f - 551) / 6)); xs = lerp(xs, 9.76, ss((f - 568) / 6)); y = 1.15; mv = bump(f, 539, 5) + bump(f, 554, 4) + bump(f, 571, 4); yw = 22 * mv; pt = lambda a, b, c: V((a, b, c)); rL, rR = wpt(R_.at(xs, y, yw), (.20, -.12, .60)), wpt(R_, (-.20, -.12, .60)); hL, hR, ex, nod, tilt, lean = rL, rR, "neutral", .1, 0, .05
        if f < 537: q = ss((f - 521) / 3) * (1 - ss((f - 533) / 3)); jt = .012 * math.sin(f * 2.4) * q; hL, hR = rL.lerp(pt(8.80, .78, BZ + S1.h + .035 + jt), q), rR.lerp(pt(8.64, .78, BZ + S1.h + .035 + jt), q); ex, nod, tilt = ("ck_strain" if f < 533 else "angry"), .22, .10 * math.sin(f * .9) * q; lean = .05 + .16 * q
        elif f < 553: q = ss((f - 538) / 4) * (1 - ss((f - 548) / 2)); hR = rR.lerp(pt(9.10, .74, .99), q); ex = "pt_ooh" if f < 541 else "skeptical" if f < 548 else "worried"; nod = .12
        elif f < 571: q = ss((f - 552) / 3) * (1 - ss((f - 559) / 2)); hL, hR = rL.lerp(pt(9.80, .80, BZ + S3.h * (.98 - .34 * ss((f - 554) / 4)) + .03), q), rR; z_ = ss((f - 559) / 2) * (1 - ss((f - 567) / 4)); hL, hR = hL.lerp(wpt(R_, (.32, -.18, .92)), z_), hR.lerp(wpt(R_, (-.32, -.18, .92)), z_); ex = "ck_strain" if f < 559 else "shock"; tilt = -.22 * z_; lean = .12 * q - .16 * z_; nod = .1 - .25 * z_
        else: q = ss((f - 571) / 3) * (1 - ss((f - 578) / 3)); hL = rL.lerp(pt(9.98, .76, BZ + .15 + S4.h + .03), q); j_ = ss((f - 582) / 4); hL, hR = hL.lerp(wpt(R_, (.30, -.10, 1.32)), j_), rR.lerp(wpt(R_, (-.30, -.10, 1.32)), j_); ex = "nervous" if f < 577 else "gr_awe" if f < 583 else "dl_joy"; nod = .14 * (1 - j_)
        c4 = S4.at(5) if f > 575 else V((9.98, .7, .8)); walk(R_, f, xs, y, yw, xs, min(1, mv), st=.24, expr=ex, armL=hL, armR=hR, head_nod=nod, head_tilt=tilt, lean=lean, head_yaw=.18 * (f > 575), nb=f > 536)
        if 538 < f < 553 or 520 < f < 537: reach(f, R_, "R", hR)
        q = ss((f - 521) / 3); hh = V((8.30, .70, BZ)); SP.stack(hh, 1, k=.82) if q >= 1 else SP.free(Matrix.Translation(V((8.72, .84, .80)).lerp(hh + V((0, 0, SP.h * .41)), q) + V((0, 0, .10 * math.sin(math.pi * q)))), 1.05 - .05 * q, .2 * (1 - q), .82)
    else:                                                            # comes to the desk with the good one
        u = clamp((f - 636) / 15); R_.at(0, 0, 0); x = lerp(10.9, 11.94, u * .7 + .3 * ss(u)); m = ss((f - 636) / 3) * (1 - ss((f - 648) / 4)); yw = 80 - 52 * ss((f - 645) / 7); hp = .09 * abs(math.sin((f - 653) * .30)) * (653 < f < 653 + 11); R_.at(x, .98, yw); walk(R_, f, x, .98, yw, x, m, st=.30, expr="pt_ooh" if f < 644 else "gr_awe" if f < 652 else "dl_joy", armL=wpt(R_, (.14, -.30, .78)), armR=wpt(R_, (-.14, -.30, .78)), head_yaw=.15, lean=.10 * m, nb=True); hu = ss((f - 650) / 5); held(S4, R_, (0, 0, .03), 1.15 + .35 * math.sin(f * .5) * hu, .3 * math.sin(f * .4), .72)
    # ---- springs on the bench
    if 494 < f:
        S1.stack((8.72, .70, BZ), 1 + .012 * math.sin(f * 2.4) * (522 < f < 535), top=V((.02 * math.sin(f * 1.4) * math.exp(-max(0, f - 534) / 5) * (f > 533), 0, 0)))
        if f < 538: S2.stack((9.24, .70, BZ), .9)
        elif f < 549: q = ss((f - 538) / 4); h = R_.ch.hand_world("R"); S2.pull(V((9.26, .70, BZ + .02)), V((9.24, .70, BZ + S2.h)).lerp(h + V((.06, -.02, .0)), q), sag=.10 * q, wob=.05 * q, ph=f * .8)
        else: q = ss((f - 548) / 5); e = V((9.16, .72, .99)).lerp(V((9.50, .66, BZ + .15)), q); S2.arc((9.24, .70, BZ + .02), e, (-.2 * q, 0, 1), (.6, 0, -.9), .20 + .06 * q + .02 * math.exp(-max(0, f - 552) / 5) * math.sin(f), side=(0, 1, 0), even=.6)
        if f < 559: S3.stack((9.80, .70, BZ), 1 - .34 * ss((f - 554) / 4))
        elif f < 578: n = f - 559; S3.free(Matrix.Translation((9.86 + .205 * n, .62 - .02 * n, BZ + .22 + .33 * n - .012 * n * n)) @ Euler((0, .5 + .55 * n, 0)).to_matrix().to_4x4(), 1.5 + .5 * math.sin(n * 1.2), .5 * math.sin(n * .9)); burst(ST, f, 559, (9.92, .50, BZ + .10), .16, .40, .06, 11)
        else: S3.hide()
        if f < 640:
            if f < 598: S4.walk(f, [V((10.13, .70, BZ + .15)), V((10.50, .70, BZ))], 575, 13); burst(ST, f, 583, (10.48, .55, BZ + .12), .18, .42, .06, 12)
            else: S4.stack((10.50, .70, BZ)) if f < 634 else None
    # ---- Betty
    if f < 530:
        s0 = ss((f - 414) / 5); t = f - 417; B_.at(6.38, .86, lerp(62, -34, s0), .05 * math.sin(math.pi * clamp(t / 7))); a, b = look_at(B_, SP.at(5.5)); clap = ss((f - 466) / 6); s_ = math.sin(f * .9) * .035
        flw = [V((7.06, 1.05, 1.00 + .02 * w)), V((6.98, .98, .92))]; sur = [wpt(B_, (.27, -.16, .98)), wpt(B_, (-.27, -.16, .98))]; rel = ss((f - 432) / 8); idl = [wpt(B_, (.13, -.20, .60)), wpt(B_, (-.13, -.20, .60))]; cl = [wpt(B_, (.05 + abs(s_) * 2, -.30, .82)), wpt(B_, (-.05 - abs(s_) * 2, -.30, .82))]
        H = [(flw[i].lerp(sur[i], s0)).lerp(idl[i], rel).lerp(cl[i], clap) for i in (0, 1)]; ex = "happy" if f < 416 else "shock" if f < 430 else "pt_huh" if f < 446 else "rm_puzzle" if f < 462 else "pt_ooh" if f < 470 else "dl_joy"
        B_.pose(f, ex, armL=H[0], armR=H[1], head_yaw=clamp(a, -.6, .6) * s0, head_nod=clamp(b, -.25, .25) * s0, head_tilt=.12 * bump(f, 448, 12) + .06 * math.sin(f * .2) * clap, nb=f > 412, lean=.03 - .10 * bump(f, 420, 6))
    else:
        bx = DX; hp = .07 * abs(math.sin((f - 645) * .30)) * (645 < f < 645 + 21); B_.at(bx, 1.10, 0, hp); fz = .118; tgt = V((DX - .17, .80, DZ + fz + .030)); land = clamp((f - 624) / 5) ** 2; circ = V((DX - .16 + .10 * math.sin(f * .45), .80 + .05 * math.cos(f * .45), DZ + .30 + .02 * math.sin(f * .9)))
        op = clamp((f - 595) / 6); hold_ = wpt(B_, (-.20, -.26, .66)); cvp = V((DX - math.cos(math.pi * op) * (BW - .02), .80, DZ + .16 + math.sin(math.pi * op) * (BW - .02)))
        aR = hold_.lerp(cvp, ss((f - 590) / 4)) if f < 601 else cvp.lerp(circ, ss((f - 601) / 6)).lerp(tgt, land); aL = wpt(B_, (.22, -.22, .66)).lerp(V((DX + .30, .92, DZ + .10)), ss((f - 603) / 6)); up = ss((f - 643) / 5); aL = aL.lerp(wpt(B_, (.30, -.10, 1.34 + .04 * math.sin(f * .9))), up)
        ex = "smile" if f < 597 else "pt_ooh" if f < 607 else "skeptical" if f < 618 else "pt_huh" if f < 629 else "gr_awe" if f < 643 else "dl_joy"
        B_.pose(f, ex, armL=aL, armR=aR + V((0, 0, hp * 0)), head_nod=.24 - .20 * ss((f - 640) / 5) - .10 * bump(f, 631, 5), head_yaw=.10 * math.sin(f * .45) * (607 < f < 627) - .22 * ss((f - 648) / 6), head_tilt=.05 * math.sin(f * .3), lean=.14 - .06 * up, squash=1 + .05 * bump(f, 631, 5)); reach(f, B_, "R", tgt) if 629 <= f < 645 else None
        gl = ss((f - 629) / 4); show(HL, gl); HL.location = (DX - .17, .775, DZ + fz + .022); GW.scale = tuple(GWS * (gl * (1 + .10 * math.sin(f * .5)))); burst(ST, f, 630, (DX - .1, .50, DZ + .10), .16, .28, .055, 14); burst(ST, f, 650, (DX + .30, .45, DZ + .12), .12, .26, .055, 14) if f > 646 else None
    # ---- the dictionary
    op = clamp((f - 595) / 6); CV.location = (0, 0, lerp(.165, .010, ss(op))); CV.rotation_euler = (0, math.pi * ss(op), 0); part = .55 * ss((f - 600) / 26); T_ = .150; hR, hL_ = T_ * (1 - part), max(.002, T_ * part)
    for i, (o, o2, h_, sx) in enumerate(((BLK[0], BLH[0], hR, -1), (BLK[1], BLH[1], hL_, 1))): o.location = (sx * BW / 2, 0, .008); o.scale = (1, 1, h_ + 1e-4); o2.location = (sx * BW / 2, 0, .008 + h_ / 2); o2.scale = (1, 1, h_ + .012) ; o.hide_render = o2.hide_render = (i == 1 and part < .04)
    bend_sheet(TOPS[0], 0, 0, .008 + hR + .0045); bend_sheet(TOPS[1], math.pi, 0, .008 + hL_ + .0045); TOPS[1].hide_render = part < .04
    for i, o in enumerate(FLY_):
        for t0 in (599 + i * 1.3, 611 + i * 1.6):
            u = (f - t0) / 7.
            if 0 < u < 1: show(o, 1); p = math.pi * (u * .6 + .4 * ss(u)); bend_sheet(o, p, 1.5 * math.sin(p) * (1 if u < .5 else .6), .012 + lerp(hR, hL_, u))
    roll = .3 * math.sin(f * .04); glide(f, PATH, roll, 8, (lerp(2, 12.4, clamp((f - 398) / 215)), .8, 1.0))
_burst = burst
def burst(ST_, f, t, *a, **k): _burst(ST_, f, t, *a, **k) if t <= f < t + 15 else None
def wptf2(a, p, q, m): return V(wpt(a, p)).lerp(wpt(a, q), m)
KICKS += [(417, .6), (560, .5), (630, .35)]
if __name__ == "__main__": run2(anim, soft=set(SP.o))
