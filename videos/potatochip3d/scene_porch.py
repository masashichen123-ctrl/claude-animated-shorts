# 971-1120 "What we do know is, his town made them famous. People even called them Saratoga chips!"
# The great white hotel of Saratoga: the camera glides in from the lawn, ladies and gentlemen with paper cones crunch in one rhythm; on "Saratoga" a banner rolls down from the balcony.
import os; os.environ["BLIGHT"] = "porch"
from pkit import *; from pkit import _em, _hull, _cyl, _solid
WHT_ = mk("powh", "#fffaf0", shade=(.74, .74, .92)); WHB = mk("powb", "#f4ecff", shade=(.74, .74, .92)); RF = mk("porf", "#e8584a", shade=(.62, .46, .64)); GRN = mk("pogr", "#2f9a7a", shade=(.56, .60, .74)); WY = 2.6; DZ = .30
# ================================================================ sky, lawn
SKY = picture("sky", tex("po_sky", (1600, 1600), lambda d, S: gradient(d, S, "#1f86e8", "#5ab8ff", "#c8ecff")), 90, 90, (0, 60, 20), d=.02); CM = mk("pocl", "#ffffff", shade=(.80, .86, 1.))
for i, (x, y, z, k) in enumerate(((-13, 50, 21, 3.4), (10, 52, 24, 4.0), (-2, 54, 28, 3.0), (17, 52, 15, 3.2), (-20, 52, 13, 3.4))): o = puffball(f"cd{i}", [(0, 0, 0, 1), (1.0, 0, -.15, .72), (-1.05, 0, -.12, .75), (.45, 0, .45, .72), (-.45, 0, .38, .62), (1.7, 0, -.3, .45), (-1.75, 0, -.28, .48)], CM, .014, .6, 18); o.location = (x, y, z); o.scale = (k, k * .5, k * .7); o.visible_shadow = False
o = T.box("lawn", (60, 30, .1), (0, -5, -.05), tn("po_gr", "#ffffff", tex=P.asphalt("pch_lawn", "#7ed04a")), c="noline"); T.uv_box(o, 3.); o = T.box("path", (1.7, 9, .06), (0, -5.35, -.018), tn("po_pt", "#ffffff", tex=P.asphalt("pch_path", "#ffd89a")), c="noline"); T.uv_box(o, 2.)
def tree(n, x, y, h, c): o = puffball(n, [(0, 0, h * .72, h * .26), (h * .20, .1, h * .60, h * .20), (-h * .20, 0, h * .60, h * .20), (h * .10, 0, h * .92, h * .18), (-h * .11, 0, h * .88, h * .17)], T.toon("lkt" + c[1:], "#ffffff", tex=leafpaint("lkt" + c[1:], c), shadow=(.60, .50, .74)), .022, .7, 18); o.location = (x, y, 0); ic(n + "t", .06 * h, h * .6, (x, y, h * .22), WOODD, None, .012)
for i, a in enumerate(((-6.6, 3.5, 6.4, "#4ab85a"), (6.8, 3.8, 6.0, "#58c050"), (-8.6, 8, 7.5, "#3aa858"), (9, 8, 7.5, "#4ab85a"))): tree(f"tr{i}", *a)
# ================================================================ hotel: floor, wall with tall windows, two galleries, columns, roof with cupolas
floor_ = T.box("dk", (11, 3.2, DZ), (0, 1.15, DZ / 2), woodtex("po_dk", "#e8b078", "#a86a4a", 8, True), c="noline"); T.uv_box(floor_, 1.5); ib("dke", 11.1, .10, .10, (0, -.47, DZ - .036), WHT_, .012, .010)
ib("dkf", 11, .06, DZ - .08, (0, -.43, (DZ - .08) / 2), WHB, .0, .008); [ib(f"st{i}", 2.62 - .10 * i, .30, .10 + .0 * i, (0, -.62 - .26 * i, DZ - .15 - .10 * i), WHT_, .010, .009) for i in range(2)]
def hall(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff0c8")
    for i in range(24): y = i * h / 24; d.rectangle((0, y, w, y + 5), fill="#ecd4a4")
    for i in range(6):
        x = w * (i + .5) / 6; d.rounded_rectangle((x - 62, h * .20, x + 62, h * .92), 60, fill="#5a4a7a"); d.rounded_rectangle((x - 52, h * .215, x + 52, h * .92), 52, fill="#8ad0f0"); d.rectangle((x - 5, h * .2, x + 5, h * .92), fill="#fffaf0"); [d.rectangle((x - 52, h * z, x + 52, h * z + 9), fill="#fffaf0") for z in (.45, .68)]; [d.rounded_rectangle((x + s * 90 - 24, h * .22, x + s * 90 + 24, h * .92), 5, fill="#2f9a7a", outline="#1f6a5a", width=5) for s in (-1, 1)]; [d.line((x + s * 90 - 16, h * (.26 + .04 * k), x + s * 90 + 16, h * (.26 + .04 * k)), fill="#247a66", width=5) for s in (-1, 1) for k in range(16)]
HL = T.toon("po_hall", "#ffffff", tex=tex("po_hallp", (2048, 700), hall), shadow=(.78, .72, .90))
for k in range(3): o = box(f"hw{k}", 10.6, .1, 2.45, (0, WY + .05, DZ + 1.22 + 2.55 * k), HL, 0); uvplane(o)
F1, F2 = DZ + 2.50, DZ + 5.05
for k, z in enumerate((F1, F2)): ib(f"gf{k}", 11.2, 3.0, .12, (0, 1.12, z), WHT_, .012, .011); ib(f"gc{k}", 11.3, .20, .22, (0, -.32, z - .10), WHT_, .012, .010); lattice(f"gr{k}", [(-5.4 + .16 * i, -5.4 + .16 * i + .035) for i in range(68)], [(z + .14, z + .20), (z + .66, z + .74)], -.36, -.31, WHT_, .008)
CX_ = (-4.8, -3.2, -1.6, 1.6, 3.2, 4.8)
for k, z in enumerate((DZ, F1 + .06, F2 + .06)):
    for i, x in enumerate(CX_): lth(f"co{k}{i}", [(0, 0), (.15, 0), (.15, .08), (.105, .12), (.095, 2.08), (.14, 2.16), (.15, 2.24), (0, 2.24)], WHT_, (x, -.30, z + (.0 if k else .002)), .011, None, 26)
ib("rf", 11.8, 3.5, .20, (0, 1.10, DZ + 7.55), WHT_, .02, .013); o = T.mesh_obj("rfp", (lambda bm: ([bm.verts.new(p) for p in ((-5.9, -.6, 0), (5.9, -.6, 0), (5.9, 2.9, 0), (-5.9, 2.9, 0), (-4.9, .7, 1.1), (4.9, .7, 1.1), (4.9, 1.8, 1.1), (-4.9, 1.8, 1.1))], bm.verts.ensure_lookup_table(), [bm.faces.new([bm.verts[i] for i in q]) for q in ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0))], bm)[-1])(bmesh.new()), RF, "noline", smooth=False); o.location = (0, 0, DZ + 7.66); _hull(o, .016, taper=0)
for i, x in enumerate((-3.6, 0, 3.6)):
    k = 1.25 if i == 1 else .9; z = DZ + 8.5; ib(f"cp{i}", 1.1 * k, 1.1 * k, 1.1 * k, (x, 1.2, z + .5 * k), WHT_, .02, .013); lth(f"cr{i}", [(.0, 0), (.86 * k, 0), (.80 * k, .10 * k), (.50 * k, .45 * k), (.12 * k, .70 * k), (.03 * k, .90 * k), (0, .90 * k)], RF, (x, 1.2, z + 1.04 * k), .014, None, 40); ir(f"fp{i}", (x, 1.2, z + 1.8 * k), (x, 1.2, z + 3.0 * k), .035, GOLD, .010); picture(f"cw{i}", tex("po_win", (200, 260), lambda d, S: (d.rectangle((0, 0, *S), fill="#5a4a7a"), d.rectangle((16, 16, 184, 244), fill="#8ad0f0"), d.rectangle((94, 0, 106, 260), fill="#fffaf0"))), .42 * k, .56 * k, (x, 1.2 - .55 * k - .02, z + .55 * k), d=.02)
FG = []
for i, (x, k, c) in enumerate(((-3.6, .9, "#ffd23f"), (0, 1.25, "#ff4f5f"), (3.6, .9, "#ffd23f"))): D_ = Dyn(f"fg{i}", 2 * 13, [(a, a + 1, 13 + a + 1, 13 + a) for a in range(12)], mk("fg" + c[1:], c)); FG.append((D_, x, DZ + 8.5 + 3.0 * k - .42, k))
# hanging baskets, flower boxes, rockers
for i, x in enumerate((-2.4, -.80, .80, 2.4)): e = pot(f"hb{i}", (x, -.16, 1.98), .9, ("#ff7a5a", "#ffc23a")[i % 2], "#3ab860", 11, 3 + i); ir(f"hs{i}", (x, -.16, 2.15), (x, -.16, F1 - .02), .008, INKT, 0); [(lambda o: _hull(o, .006, taper=0))(T.ell(f"hf{i}{k}", (.040, .034, .040), (x + .15 * math.cos(k * 2.4), -.16 + .15 * math.sin(k * 2.4), 2.22 + .035 * (k % 3)), mk("pof" + "ab"[k % 2], ("#ff5f8a", "#fff0f6")[k % 2]), c="noline", seg=14, rings=10)) for k in range(6)]
for s in (-1, 1):
    for i in range(5): x = s * (1.35 + .55 * i); o = puffball(f"bu{s}{i}", [(0, 0, .16, .24), (.20, .02, .12, .18), (-.20, .02, .12, .18)], T.toon("lkt4ab85a", "#ffffff", tex=leafpaint("lkt4ab85a", "#4ab85a"), shadow=(.60, .50, .74)), .010, .7, 16); o.location = (x, -.78, .0); [(lambda q: _hull(q, .006, taper=0))(T.ell(f"bf{s}{i}{k}", (.045, .035, .045), (x - .20 + .13 * k, -.985 + .03 * abs(k - 1.5), .16 + .07 * ((k * 2 + i) % 3)), mk("pof" + "abc"[(i + k) % 3], ("#ff5f8a", "#fff0f6", "#ffc23a")[(i + k) % 3]), c="noline", seg=14, rings=10)) for k in range(4)]
# ================================================================ banner
def ban(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#d8283a"); d.rectangle((26, 26, w - 26, h - 26), outline="#ffd24a", width=12)
    for r, s in ((0, "SARATOGA"), (1, "CHIPS")):
        f = ImageFont.truetype(FONT, 205 if r == 0 else 235); d.text((w / 2, h * (.30 if r == 0 else .70)), s, font=f, fill="#fff6dc", anchor="mm")
    for s in (0, 1): X = w * (.12 if s == 0 else .88); Y = h * .70; d.ellipse((X - 80, Y - 66, X + 80, Y + 66), fill="#7a1424"); d.ellipse((X - 72, Y - 58, X + 72, Y + 58), fill="#ffb93a"); [d.ellipse((X + a - 11, Y + b - 9, X + a + 11, Y + b + 9), fill="#fff0a0") for a, b in ((-34, -18), (18, -28), (0, 14), (38, 12), (-28, 30))]
BW_, BH_ = 1.92, .86; BN = Sheet("ban", tex("po_ban", (1340, 600), ban), BW_, BH_, 10, 46, "#b8202f", .007); BZ_ = F1 + .02; BY = -.475; ir("bnr", (-BW_ / 2 - .06, BY + .02, BZ_ + .02), (BW_ / 2 + .06, BY + .02, BZ_ + .02), .024, GOLD, .008); [T.ell(f"bnk{s}", (.045,) * 3, (s * (BW_ / 2 + .08), BY + .02, BZ_ + .02), GOLD, c="noline", seg=18, rings=12) for s in (-1, 1)]
finish_uv()
# ================================================================ guests with paper cones: front row on the porch edge, second row on a bench step
ib("rs", 4.6, .62, .20, (0, .92, DZ + .098), mk("pors", "#f0a070", shade=(.70, .54, .68)), .012, .010)
G_ = [(lady(0, "g0"), -.70, .02, DZ + .002, 8), (gent(0, "g1"), .0, -.06, DZ + .002, 0), (lady(1, "g2"), .70, .02, DZ + .002, -8), (gent(3, "g3"), -1.06, .90, DZ + .20, 8), (lady(3, "g4"), -.36, .90, DZ + .20, 4), (gent(1, "g5"), .36, .90, DZ + .20, -4), (lady(2, "g6"), 1.06, .90, DZ + .20, -8)]
CN = [cone(f"cn{i}", 1.05, (CONEB, mk("conec", "#3f8fe0"), mk("coned", "#ffb52e"))[i % 3], 8, i + 1) for i in range(7)]; CH = [chip(f"ch{i}", i, .046) for i in range(7)]; CRB = [chip(f"cb{i}", i, .013) for i in range(21)]
HITS = [1004, 1020, 1036, 1052, 1068, 1084, 1100, 1116, 1132]
KC = [(971, (-2.2, -13.6, 2.3), (-.2, 1., 5.2), 47), (990, (-1.25, -9.6, 1.85), (-.1, 1, 3.7), 47), (1012, (-.35, -5.6, 1.64), (-.03, .5, 1.85), 47), (1036, (.0, -4.12, 1.60), (.0, .3, 1.42), 47), (1062, (.05, -4.02, 1.58), (.03, .3, 1.42), 47), (1080, (.05, -4.35, 1.60), (.02, .1, 1.66), 47), (1096, (.0, -4.95, 1.62), (.0, 0, 1.86), 47), (1121, (-.04, -4.70, 1.64), (-.01, 0, 1.86), 47)]
def anim(f):
    C.ARM_L = .235
    for D_, x, z, k in FG: D_.set([(x + .03 + .09 * k * i, 1.2 + .10 * k * math.sin(f * .30 - i * .7) * i / 12, z + j * .42 - .012 * i * 0 + .02 * math.sin(f * .3 - i * .6)) for j in (0, 1) for i in range(13)])
    # banner rolls down on "Saratoga"
    u = ss((f - 1077) / 9); L = .015 + (BH_ - .015) * (u + .05 * math.sin(math.pi * clamp((f - 1086) / 8)) * 0); sw = .035 * math.sin((f - 1086) * .55) * math.exp(-max(0, f - 1086) * .08) * (f > 1080)
    def sh(uu, v):
        s = v * BH_; x = (uu - .5) * BW_
        if s <= L: return V((x, BY - .012 - sw * (s / BH_) ** 1.5 + .010 * math.sin(uu * 9 + f * .16) * (s / BH_), BZ_ - s))
        r = .030; a = (s - L) / r; r *= 1 - .008 * a; return V((x, BY - .012 - sw * (L / BH_) ** 1.5 + .030 - r * math.cos(a), BZ_ - L - r * math.sin(a)))
    BN.shape(sh)
    [show(o, 0) for o in CRB]
    for i, (a, x, y, z, yaw) in enumerate(G_):
        dl = 0; ph = (f - 988 - dl) % 16; n = (f - 988 - dl) // 16; act = f >= 990      # 0 = crunch, hand to the cone, grips at 6, up, mouth at 15
        s = 1 if i % 2 else -1; cj = .012 * math.sin(f * .39 + i); cp = V((x - s * .13, y - .27, z + .80 + cj)); a.at(x, y, yaw, z); q = ss((ph - 1) / 5) if ph < 7 else 1 - ss((ph - 8) / 6); hit = max(0, 1 - ph / 4) if act else 0
        a.ch.pose  # (head first, so that the mouth is known)
        ex = pick(f, "smile", (990 + i % 3, "cc_teeth")); ex = ("cc_munch" if ph < 7 else "bs_gape" if ph >= 11 else "happy") if f >= 1000 else "smile" if i % 2 else "happy"
        if f >= 1100 and ph < 9: ex = ("laugh", "grin", "dl_joy")[i % 3]
        kw = dict(head_nod=.12 * hit + .05 * q - .05, bob=-.020 * hit + .010 * math.sin(math.pi * clamp((ph - 4) / 10)), head_tilt=.05 * math.sin(TAU * (f - 988) / 64 + i)); sd = "R" if s > 0 else "L"
        def P_(h): a.pose(f, ex, **({"armL": h, "armR": cp + V((0, .0, -.02))} if s < 0 else {"armR": h, "armL": cp + V((0, 0, -.02))}), nb=True, **kw)
        cp = V((x + s * .10, y - .27, z + .78 + cj)); cone_hand = cp; P_(cp); upd(); M_ = mouthp(a, .020); top = cp + V((-s * .01, -.01, .135)); wait = V((x - s * .24, y - .16, z + .72)); h = top.lerp(M_ + V((-s * .030, -.012, -.030)), 1 - q); g_ = ss((f - 990) / 7); h = wait.lerp(h, g_) if f < 1000 else h; P_(h); upd(); hd = hw(a, sd)
        put(CN[i], hw(a, "L" if s > 0 else "R") + V((0, -.030, .012)), (.10, s * .10, i))
        vis = f >= 996 and ph >= 6; k = 1 if ph < 14 else 1 - .45 * (ph - 13) / 2; put(CH[i], hd + V((s * .034, -.020, .030)), (1.2, .3 * s, .3 * i)); show(CH[i], .046 * k if vis else (.046 * max(0, .55 - .35 * ph) if act and f >= 1004 and ph < 2 else 0))
        if f >= 1004 and ph < 9:
            for j in range(3): o = CRB[3 * i + j]; v = (j - 1) * .010; o.location = M_ + V((v * ph, -.02 - .006 * ph, .016 * ph * (.8 + .3 * j) - .0034 * ph * ph)); o.rotation_mode = "XYZ"; o.rotation_euler = (ph * .5 + j, ph * .3, 0); show(o, .013 * (1 - ss((ph - 5) / 4)))
    KICKS[:] = KICKS
    camk(f, KC, 14 if f < 1015 else 10, V((0, .0, 1.4)))
KICKS += [(h, .16) for h in HITS if 1030 < h < 1121] + [(1086, .25)]
run2(anim)
