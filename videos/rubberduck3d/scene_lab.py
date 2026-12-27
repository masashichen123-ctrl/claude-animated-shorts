# The scientist's room. 616-787: "Then a scientist got very happy, because these toys were showing him how the ocean moves. So he asked" and 847-864: "call me!" Opens out of a pair of dark sunglasses, ends diving into the blue of the wall map.
import os, sys; os.environ["BLIGHT"] = "study"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx
DZ = .60; YW = 2.0; t_ = lambda n, c, s=(.56, .46, .78), **k: T.toon("lb_" + n, c, shadow=s, ao=False, **k)
WOOD_ = T.toon("lb_wood", "#ffffff", tex=P.planks("lb_woodp", "#b8703c", "#6a3a26", 5, joints=False, size=1024, seed=4), shadow=(.56, .46, .74), ao=False); FLR = T.toon("lb_floor", "#ffffff", tex=P.planks("lb_floorp", "#c88850", "#7e4a30", 8, joints=True, size=1024, seed=9), shadow=(.56, .46, .78))
def paper(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#1f8f86")
    for i in range(9): d.rectangle((w * i / 9, 0, w * (i + .5) / 9, h), fill="#279d92")
    for i in range(9):
        for j in range(9): x, y = w * (i + .25) / 9, h * (j + (.5 if i % 2 else 0) + .25) / 9; [d.ellipse((x + a - 9, y + b - 9, x + a + 9, y + b + 9), fill="#5cc4b0") for a, b in ((0, -10), (10, 4), (-10, 4))]
WALL = T.toon("lb_wall", "#ffffff", tex=tex("lb_paper", (1024, 1024), paper), shadow=(.60, .54, .82), ao=False); CREAM = t_("cream", "#ffeccb", (.70, .62, .86)); DARK_ = t_("dark", "#7c4428")
f_ = T.box("floor", (6.6, 9, .1), (0, -2.0, -.05), FLR); T.uv_box(f_, 1.8); w_ = box("wall", 6.6, .1, 4.4, (0, YW + .08, 2.1), WALL); T.uv_box(w_, 1.6)
for s in (-1, 1): w_ = box(f"wall{s}", .1, 9, 4.4, (s * 3.0, -2.2, 2.1), WALL); T.uv_box(w_, 1.6)
ib("wains", 6.4, .08, .62, (0, YW, .36), WOOD_, .014); T.uv_box(bpy.data.objects["wains"], 1.2); ib("wrail", 6.4, .13, .07, (0, YW - .01, .70), CREAM, .012); ib("ceil", 6.6, 9, .1, (0, -2, 4.25), CREAM, 0)
for i in (-1, 0, 1): ib(f"beam{i}", .24, 8.0, .22, (i * 1.7, -1.8, 4.06), DARK_, .016)
RUG = _cyl("rug", 1.75, .024, (0, -.1, .016), t_("rug", "#d8436a")); I(RUG, .014); I(_cyl("rug2", 1.42, .024, (0, -.1, .028), t_("rug2", "#ffb84a")), 0); I(_cyl("rug3", 1.25, .024, (0, -.1, .040), t_("rug", "#d8436a")), 0)
# ---------------- the wall map: the North Pacific, simplified by hand
MW, MH, MC = 2.62, 2.46, V((0, YW - .05, 1.96)); L0, L1, B0, B1 = 130., 250., 10., 80.
def mp(lo, la): return V((MC.x + ((lo - L0) / (L1 - L0) - .5) * MW, MC.y - .035, MC.z + ((la - B0) / (B1 - B0) - .5) * MH))
ASIA = [(124, 84), (124, 41), (130, 42), (135, 45), (140, 50), (141, 54), (136, 55), (142, 59), (152, 59), (156, 62), (162, 61), (159, 57), (155, 52), (158, 51), (163, 55), (164, 59), (171, 60), (179, 62), (183, 65), (189, 66), (181, 69), (170, 70), (160, 70), (150, 72), (140, 73), (124, 74)][1:]; JAP = [(141, 46), (146, 43), (142, 40), (141, 35), (136, 33.5), (130, 31), (131, 34.5), (137, 37), (139, 41)]
AMER = [(194, 66), (199, 64), (195, 61), (198, 59), (203, 59), (200, 57), (195, 54), (203, 56), (209, 59), (212, 61), (217, 60), (222, 59), (226, 56), (231, 52), (236, 48), (236, 41), (238, 37), (242, 33), (245, 28), (249, 22), (256, 18), (256, 72), (240, 70), (225, 70), (214, 71), (204, 71), (197, 69)]
def mapt(d, S_):
    w, h = S_; q = lambda P_: [((a - L0) / (L1 - L0) * w, h - (b - B0) / (B1 - B0) * h) for a, b in P_]; d.rectangle((0, 0, w, h), fill="#2f9fdc")
    r = random.Random(3)
    for c, R in (("#45b4e8", 11), ("#5cc6ee", 6)):
        for a, b in ((186, 47), (178, 45), (196, 46), (204, 49), (170, 46), (213, 51), (188, 50), (150, 24), (172, 22), (222, 24), (232, 34), (196, 26)): x, y = q([(a, b)])[0]; k = R / 120 * w; d.ellipse((x - k * 1.3, y - k * .8, x + k * 1.3, y + k * .8), fill=c)
    d.polygon([(0, 0), (w, 0), (w, h * .045), *[(w * i / 14, h * (.045 + .02 * (i % 2))) for i in range(13, 0, -1)], (0, h * .05)], fill="#eefaff")
    for P_, c, e in ((ASIA, "#ffc85a", "#e8963c"), (JAP, "#ff8f6a", "#d8604a"), (AMER, "#8ed45e", "#56a648")):
        g = q(P_); d.line(g + g[:1], fill="#d8f6ff", width=46, joint="curve"); d.polygon(g, fill=c); d.line(g + g[:1], fill="#5a3426", width=15, joint="curve")
    for a, b, k in ((205, 19.6, 26), (201.6, 21.4, 17), (199, 22.6, 12)): x, y = q([(a, b)])[0]; k *= w / 1500; d.ellipse((x - k, y - k, x + k, y + k), fill="#8ed45e", outline="#5a3426", width=8)
    for a, b in ((148, 66), (138, 62), (134, 50), (172, 66)): x, y = q([(a, b)])[0]; d.polygon([(x - 44, y + 32), (x, y - 40), (x + 44, y + 32)], fill="#ffffff", outline="#5a3426"); d.line([(x - 44, y + 32), (x, y - 40), (x + 44, y + 32)], fill="#5a3426", width=10)
    for a, b in ((224, 65), (236, 62), (243, 54), (246, 45), (230, 60), (244, 66), (243, 38)): x, y = q([(a, b)])[0]; d.polygon([(x - 28, y + 32), (x, y - 40), (x + 28, y + 32)], fill="#3a9a52", outline="#5a3426", width=8)
    x, y = q([(143, 19)])[0]; R = w * .055; d.ellipse((x - R, y - R, x + R, y + R), fill="#fff2d2", outline="#5a3426", width=12)
    for i in range(8): a = TAU * i / 8; k = R * (1.35 if i % 2 == 0 else .75); b = .32; d.polygon([(x, y), (x + R * .28 * math.sin(a - b), y - R * .28 * math.cos(a - b)), (x + k * math.sin(a), y - k * math.cos(a)), (x + R * .28 * math.sin(a + b), y - R * .28 * math.cos(a + b))], fill="#e8433c" if i % 2 == 0 else "#2f5fb0", outline="#5a3426")
    d.rectangle((0, 0, w - 1, h - 1), outline="#fff2d2", width=30)
MAPM = T.toon("lb_map", "#ffffff", tex=tex("lb_map", (2048, 1920), mapt), shadow=(.62, .60, .86), ao=False); o = box("map", MW, .04, MH, MC, MAPM); uvplane(o); I(o, 0)
for s in (-1, 1): ib(f"mfv{s}", .10, .10, MH + .20, (s * (MW / 2 + .04), YW - .05, MC.z), WOOD_, .014); ib(f"mfh{s}", MW + .18, .11, .10, (0, YW - .055, MC.z + s * (MH / 2 + .04)), WOOD_, .014)
PIN = [I(balls(f"pin{i}", [(mp(a, b) + V((0, -.03, 0)), .030)], sf(f"pin{i % 3}", c, gloss=.5), 16, 10), .008) for i, (a, b, c) in enumerate(((225.5, 57.5, "#ff3f5a"), (236.5, 45, "#ffd02e"), (141, 38, "#4a6fe8")))]
SPILL = (178, 45); LOOP = [SPILL, (190, 47), (203, 50), (215, 54), (221, 56.5), (214, 57.5), (205, 55), (194, 51.5), (180, 50.5), (168, 51), (163, 47), (168, 42), (180, 40), (194, 41), (207, 45), (216, 50), (221.5, 55)]; ARC = [SPILL, (184, 51), (184, 57), (187, 62), (191.6, 66.5), (191, 71), (197, 75), (207, 75.5)]
def path(P_, st=.052):
    p = [mp(*q) for q in P_]; out = []; n = len(p)
    for i in range(n - 1):                                                  # a smooth line through the points
        a, b, c, e = p[max(0, i - 1)], p[i], p[i + 1], p[min(n - 1, i + 2)]
        for k in range(24): t = k / 24; out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - a - 3 * c + e) * t ** 3))
    q, L = [out[0]], 0
    for a, b in zip(out, out[1:]):
        L += (b - a).length
        if L >= st: q.append(b); L = 0
    return q
PL, PA = path(LOOP), path(ARC); DOT = {0: selflit("dot0", "#fff04a"), 1: selflit("dot1", "#ff4f6a")}; DTS = []
for k, Q_ in enumerate((PL, PA)): DTS.append([I(T.ell(f"dt{k}_{i}", (.0145, .010, .0145), p, DOT[k], c="noline", seg=12, rings=8), .0055, e=False) for i, p in enumerate(Q_)])
# ---------------- shelves left and right with books and toys, globe, lamp
r = random.Random(12); BK = [t_(f"bk{i}", c) for i, c in enumerate(("#e8505a", "#ffb53a", "#4a7fe8", "#8a5cf0", "#3fb87a", "#ff8fb0"))]
for s in (-1, 1):
    X = s * 2.22; ib(f"shb{s}", 1.25, .05, 3.0, (X, YW - .02, 1.52), DARK_, .010)
    for q in (-1, 1): ib(f"shs{s}{q}", .07, .36, 3.0, (X + q * .62, YW - .20, 1.52), WOOD_, .012)
    for j in range(5):
        z = .10 + j * .70; ib(f"shp{s}{j}", 1.18, .34, .06, (X, YW - .20, z), WOOD_, .010); x = X - .54
        while x < X + .50 and j < 4:
            if r.random() < .22: x += .16; continue
            w, h = r.uniform(.055, .11), r.uniform(.34, .52); ib(f"bk{s}{j}{x:.2f}", w - .008, .24, h, (x + w / 2, YW - .20, z + .035 + h / 2), BK[r.randrange(6)], .006); x += w + .008
GL = _em("globe"); GL.location = (.84, 1.18, .90); GL.rotation_euler = (0, .35, 0); GLR = _em("globeR"); GLR.parent = GL
def globt(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#2f9fdc"); r = random.Random(2); d.rectangle((0, 0, w, h * .08), fill="#eefaff"); d.rectangle((0, h * .93, w, h), fill="#eefaff")
    for x, y, a, b, c in ((.16, .34, .10, .17, "#8ed45e"), (.24, .66, .06, .19, "#8ed45e"), (.52, .30, .07, .10, "#ffc85a"), (.55, .56, .08, .18, "#ffb04a"), (.72, .30, .16, .15, "#ffc85a"), (.86, .70, .06, .07, "#ff8f6a")): P_ = [(w * (x + a * math.cos(TAU * i / 18) * r.uniform(.75, 1.15)), h * (y + b * math.sin(TAU * i / 18) * r.uniform(.75, 1.15))) for i in range(18)]; d.polygon(P_, fill=c); d.line(P_ + P_[:1], fill="#5a3426", width=9, joint="curve")
GM = T.toon("lb_globe", "#ffffff", tex=tex("lb_globe", (1536, 768), globt), shadow=(.58, .54, .84), ao=False, gloss=.2); bm = T.bm_sphere(.40, 48, 28); o = T.mesh_obj("glb", bm, GM, "noline"); uv = o.data.uv_layers.new()
for p in o.data.polygons:
    c = p.center; a0 = math.atan2(c.y, c.x)
    for li in p.loop_indices: v = o.data.vertices[o.data.loops[li].vertex_index].co; a = math.atan2(v.y, v.x) if v.xy.length > 1e-4 else a0; a += TAU * round((a0 - a) / TAU); uv.data[li].uv = (.5 + a / TAU, .5 + math.asin(max(-1, min(1, v.z / .40))) / math.pi)
I(o, .014, GLR); I(torus("glr", .455, .022, (0, 0, 0), X90, GLD, c="noline", seg=60, rs=10), .010, GL); I(rod("gla", V((0, 0, -.47)), V((0, 0, .47)), .018, GLD, c="noline"), .008, GL); I(lathe("glf", [(0, 0), (.24, 0), (.24, .04), (.07, .10), (.05, .30), (.07, .42), (0, .46)], WOOD_, "noline", 32), .012); bpy.data.objects["glf"].location = (.84, 1.18, 0)
LP = _em("lamp"); LP.location = (.35, .45, 3.02); I(lathe("lps", [(.34, 0), (.30, .10), (.12, .26), (.05, .30), (0, .30)], sf("lampsh", "#ffc23a", gloss=.3), "noline", 40), .012, LP); o = T.ell("lpb", (.10, .10, .11), (0, 0, .03), selflit("bulb", "#fff6c8", 1.15), c="noline"); o.parent = LP; I(rod("lpc", V((0, 0, .28)), V((0, 0, 1.3)), .010, INKT, c="noline"), 0, LP)
# ---------------- desk with three telephones
ib("dk", 1.96, .74, .07, (0, 0, DZ - .035), WOOD_, .014); T.uv_box(bpy.data.objects["dk"], 1.1); ib("dkf", 1.78, .05, .44, (0, -.30, .32), WOOD_, .012); T.uv_box(bpy.data.objects["dkf"], .9)
for s in (-1, 1): ib(f"dks{s}", .07, .62, .55, (s * .90, 0, .275), WOOD_, .012)
for i in range(3): ib(f"dkd{i}", .52, .03, .30, ((i - 1) * .57, -.335, .36), t_("draw", "#d98c50"), .010); I(T.ell(f"dkk{i}", (.026,) * 3, ((i - 1) * .57, -.37, .37), GLD, c="noline"), .006)
PH = []
for i, (x, y, c, a) in enumerate(((-.40, -.08, "#ee4a4a", 12), (.50, .15, "#3fb87a", -12), (-.72, .10, "#4a7fe8", 20))):
    e = _em(f"ph{i}"); e.location = (x, y, DZ); e.rotation_euler = (0, 0, D2(a)); m = sf(f"tel{i}", c, gloss=.5); bm = T.bm_box(.24, .20, .11)
    for v in bm.verts:
        if v.co.z > 0: v.co.x *= .66; v.co.y = v.co.y * .55 + .025
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.016, segments=3, affect="EDGES", profile=.5); b = T.mesh_obj(f"phb{i}", bm, m, "noline"); b.location = (0, 0, .055); I(b, .008, e); d_ = _em(f"phd{i}"); d_.parent = e; d_.location = (0, -.066, .062); d_.rotation_euler = (math.radians(52), 0, 0); I(_cyl(f"phe{i}", .052, .012, (0, 0, .008), CREAM), .005, d_); q = balls(f"phn{i}", [((.034 * math.cos(TAU * k / 9), .034 * math.sin(TAU * k / 9), .015), (.008, .008, .004)) for k in range(9)], INKT, 8, 6); q.parent = d_; I(box(f"phc{i}", .13, .035, .03, (0, .025, .122), m, .008), .006, e)
    h = _em(f"hs{i}"); h.rotation_mode = "QUATERNION"; hb = tube(f"hsb{i}", m, 12, 14, .007); hb.bend([V((lerp(-.105, .105, k / 12), 0, .034 * math.sin(math.pi * k / 12))) for k in range(13)], [.021] * 13); hb.o.parent = h; [I(_cyl(f"hse{i}{s}", .036, .035, (s * .10, 0, -.018), m), .007, h) for s in (-1, 1)]; cd = tube(f"cord{i}", m, 18, 8, .004); PH.append((e, h, cd, V((x, y, DZ)), D2(a)))
I(box("pap1", .30, .22, .012, (.12, .10, DZ + .012), t_("pap", "#fff8e6", (.76, .70, .90))), .005); bpy.data.objects["pap1"].rotation_euler = (0, 0, .2)
MUG = lathe("mug", [(0, 0), (.05, 0), (.055, .02), (.055, .12), (.045, .12), (.045, .03), (0, .03)], sf("mug", "#8a5cf0", gloss=.4), "noline", 28); MUG.location = (.80, .02, DZ); I(MUG, .007)
# ---------------- the scientist, his magnifier, the duck
SC = Kid(Char("sc", shirt="#ff8a35", hair="#7a4a2a", hair_style="none"), 7); wildhair(SC.ch, "#8a5230"); specs(SC.ch, "#3a2a6a"); tie(SC.ch, "#3a5fe0", bow=True)
MG = _em("mag"); I(torus("mgr", .125, .014, (0, 0, 0), X90, GLD, c="noline", seg=44, rs=10), .007, MG); I(rod("mgh", V((0, 0, -.135)), V((0, 0, -.33)), .019, sf("mgh", "#c8384a", gloss=.4), c="noline"), .007, MG); o = _cyl("mgg", .118, .010, (0, 0, 0), EYEW, X90); o.parent = MG; EYP = _em("eyp"); EYP.parent = MG; o = T.ell("mgp", (.056, .010, .060), (0, -.010, 0), INKT, c="noline", seg=28, rings=14); o.parent = EYP
for i, (x, z, g) in enumerate(((-.018, .022, .018), (.020, -.022, .008))): o = T.ell(f"mgq{i}", (g, .006, g), (x, -.022, z), GLN, c="noline", seg=14, rings=8); o.parent = EYP
LDM = soft("mglid", "#ffffff", shade=(.84, .82, .94), lo=0., hi=1.); BRW = pline("mgb", [V((lerp(-.09, .09, i / 8), -.03, .150 + .032 * math.sin(math.pi * i / 8))) for i in range(9)], .010); BRW.parent = MG
DK = Toy("duck", "dk_", .015, True); BV = Toy("beaver", "bv_", .015, fine=.7); ST = stars(9, "st", "#ffe04a"); KD = .30; PD = V((.24, -.14, DZ + .14 * KD))
RING = [tubes(f"rg{i}", [((-.03, 0, 0), (.03, 0, 0))], .009, INKT) for i in range(9)]; [setattr(o, "visible_shadow", False) for o in RING]
finish_uv(); tinted(()); KICKS += [(668, .7), (683, .9)]
CT0, CT1 = path(LOOP, .01), path(ARC, .01)
def anim(f):
    AMB.default_value = (1, 1, 1, 1); light((.50, .72, -.60), 1.); [show(o, 0) for o in (*ST, *RING)]; GLR.rotation_euler = (0, 0, f * .035); LP.rotation_euler = (.03 * math.sin(f * .06), .03 * math.sin(f * .05 + 1), 0); call = f >= 840; W = SC.W
    jz, spin, sq = 0., 0., 1.
    for a, b, h, s_ in ((655, 668, .40, 0), (671, 683, .52, 360)):
        u = (f - a) / (b - a)
        if 0 < u < 1: jz = 4 * h * u * (1 - u); spin = s_ * ss(u)
        sq *= (1 - .16 * bump(f, a - 1.5, 3)) * (1 - .15 * bump(f, b + 1.5, 3)) * (1 + .08 * bump(f, a + 2, 3))
    rat = max(bump(f, 670, 3), bump(f, 685, 3)); HS = {}
    LR = [V((.175, -.02, .53)), V((-.175, -.02, .53))]
    if not call:
        go, bk = ss((f - 704) / 14), ss((f - 752) / 14); a, b, c = V((-.12, .66, 0)), V((-.42, .98, 0)), V((-.22, .64, 0)); p = a.lerp(b, go).lerp(c, bk); p = V((p.x, p.y, jz)); mv = (0 < go < 1) or (0 < bk < 1); d = 1.0 * go + .80 * bk; hd = math.degrees(math.atan2((b - a).x, -(b - a).y)) if bk == 0 else math.degrees(math.atan2((c - b).x, -(c - b).y))
        ywt = key(f, (703, 0.), (707, hd if bk == 0 else 0), (714, hd if bk == 0 else 0), (720, 160.)) if f < 740 else key(f, (747, 24.), (752, 45.), (762, 40.), (768, 0.))
        if f < 740: hd = math.degrees(math.atan2((b - a).x, -(b - a).y)); hd = hd % 360 - 360 if hd > 180 else hd; ywt = key(f, (702, 0.), (707, -72.), (714, -72.), (721, 24.))      # turns by his right side to the map
        SC.at(p.x, p.y, ywt + spin, p.z); m = max(bump(f, 711, 7), bump(f, 759, 7)); ph = d / .66; lg = [tuple(V(q).lerp(V(k), m)) for k, q in zip(walk_feet(ph, .33, .085), ((.085, 0, 0), (-.085, 0, 0)))]; s = .10 * math.sin(ph * TAU) * m
        lk = 1 - ss((f - 646) / 6); aL, aR = V(LR[0]), V(LR[1]); aL.y += s; aR.y -= s; up = ss((f - 652) / 4) * (1 - ss((f - 686) / 7)); wv = .05 * math.sin(f * .9)
        aL = aL.lerp(V((.30, -.06, 1.18 + wv)), up); aR = aR.lerp(V((-.30, -.06, 1.18 - wv)), up); ex = "bs_gape" if f < 640 else "gr_awe" if f < 652 else "laugh" if f < 690 else "dl_joy" if f < 721 else "tn_awe" if f < 735 else "dl_joy" if f < 752 else "dl_joy" if f < 770 else "tn_glad"; hy = hn = ht = le = 0.
        if f < 660: mg = V((lerp(.13, .10, ss((f - 636) / 10)) + .03 * math.sin(f * .16), .33, 1.02 + .012 * math.sin(f * .21))); mgp = mg.lerp(V((.02, -.24, DZ + .03)), ss((f - 644) / 8)); hn = .10 * lk; le = .16 * lk; hy = .10 * lk
        # picks the duck up, carries it to the map and lets it swim there
        pk, thr = ss((f - 687) / 6), ss((f - 717) / 8); sp = mp(*SPILL)
        carry = W((.28, -.27, .80)); hand = V(W(aL)).lerp(PD + V((-.02, .10, -.02)), pk * (f < 694)) if f < 694 else (PD + V((-.02, .10, -.02))).lerp(carry, ss((f - 694) / 6)) if f < 717 else V(W((.30, .16, 1.20))).lerp(W((.36, .20, 1.10)), .5 + .5 * math.sin((f - 720) * .16)); 
        if 717 <= f < 721: hand = carry.lerp(hand, (f - 717) / 4)
        tL = hand if f >= 687 else W(aL)
        if f >= 748: tL = V(hand).lerp(W(aL), ss((f - 748) / 6))
        if f >= 720 and f < 756: hy = (.42 + .20 * math.sin((f - 720) * .13)) * (1 - bk); hn = -.24 * (1 - bk); ht = .06 * math.sin(f * .3)
        tR = W(aR)
        if f < 660: tR = (mgp + V((0, 0, -.24))).lerp(W(aR), ss((f - 652) / 5))
        MG.location = mgp if f < 656 else V((.02, -.24, DZ + .03)); MG.rotation_euler = (lerp(0, -math.pi / 2, ss((f - 645) / 7)), 0, lerp(0, .7, ss((f - 645) / 7))); EYP.location = (.022 * math.sin(f * .13), 0, -.03 + .010 * math.sin(f * .19)); EYP.scale = (1, 1, max(.08, 1 - bump(f, 632, 3)) if f < 645 else .08) if f < 647 else (1e-4,) * 3; show(BRW, 1 if f < 645 else 0)
        # the telephone
        ta, li = ss((f - 767) / 4), ss((f - 771) / 5)
        if f >= 767: e0 = PH[0]; g0 = PH[0][0].matrix_world @ V((0, .025, .150)); ear = W((-.315, -.03, .90)); HS[0] = (g0.lerp(ear, li), li); tR = W(aR).lerp(g0 + V((0, .0, .03)), ta).lerp(ear + V((-.02, -.01, 0)), li); ht = -.10 * li; hy = -.12 * li + .06 * math.sin(f * .3) * li; ex = "gr_awe" if f < 778 else "dl_joy"
        SC.pose(f, ex, armL=tL, armR=tR, nb=True, legs=lg if not jz else ((.09, .06, .05), (-.09, .02, .02)), bob=-.05 * (1 - sq) * 2 + .016 * abs(math.sin(ph * TAU)) * m, squash=sq, lean=le + .05 * m, head_yaw=hy, head_nod=hn, head_tilt=ht + .10 * math.sin(f * .5) * up)
        # duck
        if f < 687: DK.put(PD + V((0, 0, .05 * rat)), -10 * ss((f - 640) / 14), KD, None); DK.act(lid=.46, tilt=7 * bump(f, 676, 16) * math.sin(f * .45), yaw=0, nod=0, beak=.8 * bump(f, 665, 7), wing=.15 + .8 * up * (.6 + .4 * math.sin(f * .9)))
        elif f < 717: q = max(0, min(1, (f - 693) / 1)); base = hand + V((.02, -.10, .02)); DK.put(PD.lerp(base, q), key(f, (694, -10.), (704, 0.), (716, math.degrees(SC.yaw) + 0.)), KD, None); DK.act(lid=.46, tilt=6 * math.sin(f * .3), wing=.2, beak=.7 * bump(f, 701, 5))
        else:
            u = max(0, min(1, (f - 717) / 8)); i = int(max(0, min(1, (f - 725) / 41)) * (len(CT0) - 1)); s0 = W((.28, -.27, .80)) + V((.02, -.10, .02)); q = s0.lerp(CT0[i] + V((0, -.07, -.03)), u) if u < 1 else CT0[i] + V((0, -.07, -.03)); q.z += 4 * .12 * u * (1 - u); q.y -= 4 * .25 * u * (1 - u)
            dx = (CT0[min(len(CT0) - 1, i + 6)] - CT0[max(0, i - 6)]).normalized().x; DK.put(q, lerp(24, 40 * dx, ss(u)) if u < 1 else 40 * dx, lerp(KD, .155, ss(u)), None, roll=7 * math.sin(f * .45) * u); DK.act(lid=.46, beak=.5 * bump(f, 727, 6), wing=.25 + .15 * math.sin(f * .6), nod=0)
        n0 = max(0, min(1, (f - 725) / 41)) * (len(PL) - 1) if f >= 725 else -1; n1 = max(0, min(1, (f - 745) / 20)) * (len(PA) - 1) if f >= 745 else -1
        j = int(max(0, min(1, (f - 745) / 20)) * (len(CT1) - 1)); q = CT1[j] + V((0, -.07, -.03)); BV.hide(f < 742); BV.put(q, 20 * math.sin(f * .2), .155 * ss((f - 741) / 5), None, roll=7 * math.sin(f * .45 + 2)); BV.act(lid=.2 if f < 764 else .42, wing=.3 + .5 * bump(f, 766, 6))
    else:
        n0 = n1 = 999; DK.put(CT0[-1] + V((0, -.07, -.03)), 20 * math.sin(f * .2), .155, None, roll=7 * math.sin(f * .45)); DK.act(lid=.46); BV.hide(False); BV.put(CT1[-1] + V((0, -.07, -.03)), 0, .155, None, roll=7 * math.sin(f * .45 + 2)); BV.act(lid=.42, wing=.3); MG.location = (.02, -.24, DZ + .03); MG.rotation_euler = (-math.pi / 2, 0, .7); EYP.scale = (1e-4,) * 3; show(BRW, 0)
        g = f - 847; SC.at(-.04, .64, 4 * math.sin(f * .4), .05 * abs(math.sin(g * .5))); ta, li = ss((f - 848) / 3), ss((f - 851) / 4); tL, tR = W((.26, -.10, .72)), W((-.26, -.10, .72))
        for i, sx in ((1, 1), (0, -1)):
            g0 = PH[i][0].matrix_world @ V((0, .025, .150)); ear = W((sx * .315, -.03, .90)); HS[i] = (g0.lerp(ear, li), li); q = (W((sx * .26, -.10, .72))).lerp(g0 + V((0, 0, .03)), ta).lerp(ear + V((sx * .02, -.01, 0)), li)
            if sx > 0: tL = q
            else: tR = q
        SC.pose(f, "gr_awe" if f < 851 else "laugh" if f < 858 else "dl_joy", armL=tL, armR=tR, nb=True, head_tilt=.13 * math.sin(f * .55) * li, head_nod=-.05, squash=1 + .05 * math.sin(g * .8), look=0)
    for k, n in enumerate((n0, n1)):
        for i, o in enumerate(DTS[k]): u = max(0, min(1, (n - i) / 2.)); show(o, (1.4 * ss(u) - .4 * ss(u * u)) if n >= 0 else 0)
    # telephones: rattle with the jumps, dance when everybody calls
    for i, (e, h, cd, p, a) in enumerate(PH):
        rg = (f >= 840) * (1 if i == 2 else 1 - ss((f - 848) / 3)); hop = .05 * rat + .075 * abs(math.sin((f - 840) * .62 + i)) * rg; e.location = p + V((0, 0, hop)); e.rotation_euler = (0, .13 * math.sin(f * 1.25 + i) * rg, a)
        M_ = Matrix.Translation(e.location) @ e.rotation_euler.to_matrix().to_4x4(); rest = M_ @ V((0, .025, .160 + .05 * rg * abs(math.sin(f * 1.1 + i)))); q0 = e.rotation_euler.to_quaternion()
        if i in HS: q, li = HS[i]; sx = 1 if (q - V((SC.x, SC.y, 0))).x > 0 else -1; qe = Euler((0, 0, SC.yaw)).to_quaternion() @ Euler((0, math.pi / 2 * sx, 0)).to_quaternion(); h.location = q if li > 0 else rest; h.rotation_quaternion = q0.slerp(qe, li)
        else: h.location = rest; h.rotation_quaternion = q0
        z0 = M_ @ V((-.10, .06, .02)); lo = -1 if (h.location.x < p.x or i == 0) else 1; z1 = h.location + h.rotation_quaternion @ V((-.10 if i == 0 else .10, 0, -.036)); L_ = (z1 - z0).length; pts = []
        for k in range(19): u = k / 18; c = z0.lerp(z1, u); c.z = max(DZ + .012, c.z - (.05 + .16 * min(1, L_ / .5)) * 4 * u * (1 - u)) if L_ > .18 else c.z - .035 * math.sin(math.pi * u); pts.append(c)
        cd.bend(pts, [.0085] * 19)
        if rg > .3:
            for j in range(3): o = RING[i * 3 + j]; b = (j - 1) * .75; q = .20 + .03 * math.sin(f * 1.3); o.location = e.location + V((q * math.sin(b), -.02, .17 + q * math.cos(b) * .8)); o.rotation_euler = (0, b - math.pi / 2, 0); show(o, rg)
    burst(ST, f, 656, V((-.12, .8, 1.25)), .55, .95, .075, 14, -.2, math.pi + .2); 
    # ---- camera
    if f < 640: bpy.context.view_layer.update(); LN = DK.gl.matrix_world @ V((.128 * 1.10, -.028, .002)); fw = (DK.gl.matrix_world.to_3x3() @ V((0, -1, 0))).normalized()
    else: LN, fw = PD, V((0, -1, 0))
    sp = MC + V((.08, 0, .02))
    if call: cams(f, [(840, 0, 860, (.0, -2.45, 1.26), (-.02, .4, .92), 43, (.0, -2.15, 1.22), (-.02, .4, .94), 42, 1.2, 7, V((-.04, .5, .95)), .0), (857, 8, 864, (.05, -.2, 2.0), mp(186, 46), 38, mp(187, 46) + V((0, -.42, 0)), mp(187, 46), 34, 0, 9, mp(187, 46), .0)])
    else: cams(f, [(612, 0, 615, LN + fw * .105, LN, 20, LN + fw * .105, LN, 20, 0, 9, LN, .0), (616, 17, 654, (.16, -1.52, 1.10), (.12, .2, .90), 42, (.08, -1.80, 1.14), (.06, .2, .94), 42, -.8, 6, V((.1, .2, .9)), .0), (648, 14, 706, (-.02, -2.55, 1.30), (-.05, .5, 1.22), 43, (.0, -2.30, 1.26), (-.05, .5, 1.12), 42, .8, 7, V((-.1, .6, 1.)), .0),
                    (703, 24, 768, (-.10, -2.85, 1.72), (-.04, 1.9, 1.72), 42, (.06, -2.55, 1.78), (.02, 1.9, 1.86), 41, -.8, 9, V((0, 1.9, 1.9)), .0), (759, 18, 790, (-.16, -2.25, 1.24), (-.24, .5, .98), 42, (-.18, -1.98, 1.18), (-.26, .5, .98), 42, .8, 7, V((-.2, .6, 1.)), .0)])
if __name__ == "__main__": finish(anim)
