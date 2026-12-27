# The wedding hall. 0-178 "Your great-great-grandmother may have gotten married in BROWN! Or red. Or blue. Or even BLACK!"   1337-1461 "So next time you see a perfect white dress, keep the soup away. And remember..."
# One continuous camera: g = f - 1462 for the end, so the last frame runs straight into frame 0.
import os; os.environ["BLIGHT"] = "hall"
from wkit import *; from wkit import _em, _hull
N = 1462; BX = .75
BROWN, RED_, BLUE, BLACK = 73, 103, 125, 154
PERF, NOTICE, BUMP, JUMP, HIT = 1370 - N, 1390 - N, 1414 - N, 1417 - N, 1427 - N
YW = 3.3
# ---------------- hall
def tiles(d, S):
    w, h = S; n = 4; q = w / n; d.rectangle((0, 0, w, h), fill="#ffe2bc")
    for i in range(n):
        for j in range(n):
            x, y = i * q, j * q; d.rectangle((x, y, x + q, y + q), fill=("#ffe6c4", "#f6bd92")[(i + j) % 2], outline="#c98a68", width=7); c = ("#f6bd92", "#ffe6c4")[(i + j) % 2]; d.polygon([(x + q / 2, y + q * .32), (x + q * .68, y + q / 2), (x + q / 2, y + q * .68), (x + q * .32, y + q / 2)], fill=c)
def wall(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#38b0b4"); q = w / 6
    for i in range(6): d.rectangle((i * q, 0, i * q + q * .5, h), fill="#46bcbe")
    for i in range(6):
        for j in range(4): x, y = (i + .25 + .5 * (j % 2)) * q, (j + .5) * h / 4; [d.ellipse((x + 15 * math.cos(a) - 11, y + 15 * math.sin(a) - 11, x + 15 * math.cos(a) + 11, y + 15 * math.sin(a) + 11), fill="#8fdcd6") for a in (math.tau * k / 5 for k in range(5))]; d.ellipse((x - 8, y - 8, x + 8, y + 8), fill="#ffe08a")
def garden(d, S):
    w, h = S; grad(d, S, "#3f9ff0", "#9adcfa", "#fff2d4"); [d.ellipse((w * x - r, h * y - r * .5, w * x + r, h * y + r * .5), fill="#ffffff") for x, y, r in ((.22, .20, 90), (.36, .17, 110), (.50, .21, 80), (.80, .33, 90), (.92, .31, 70))]; d.ellipse((-w * .3, h * .58, w * .8, h * 1.3), fill="#8fcf6a"); d.ellipse((w * .3, h * .64, w * 1.4, h * 1.4), fill="#6fb85a")
    for x, y, r, c in ((.12, .58, 80, "#3f9a56"), (.24, .62, 66, "#52ae5e"), (.80, .60, 92, "#3f9a56"), (.92, .64, 74, "#52ae5e")): d.rectangle((w * x - 9, h * y, w * x + 9, h * y + 120), fill="#8a5236"); d.ellipse((w * x - r, h * y - r * 1.2, w * x + r, h * y + r * .8), fill=c)
    R_ = random.Random(3); [d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=R_.choice(("#ff7fa8", "#ffd23f", "#ffffff"))) for x, y in ((R_.uniform(0, w), R_.uniform(.84, .99) * h) for _ in range(60))]
wb("floor", 20, 11, .1, (.5, 0, -.05), wt("tiles", tex("wd_tiles", (1200, 1200), tiles)), 2.4, c="noline"); wb("wall", 20, .3, 6.4, (.5, YW + .15, 3.2), wt("wall", tex("wd_wall", (1200, 1000), wall)), 2.4, c="noline")
WHI = wm("trim", "#fff6ea", shade=(.76, .72, .90)); hb("dado", 20, .10, .74, (.5, YW - .02, .37), WHI, .01, 0); hb("dadot", 20, .20, .08, (.5, YW - .05, .78), WHI, .02, .011); hb("corn", 20, .5, .26, (.5, YW - .1, 4.7), WHI, .05, .014); wb("ceil", 20, 7, .2, (.5, 0, 6.2), wm("ceil", "#7ad0cc"), None, c="noline")
for i in range(-7, 9): tubeobj(f"dp{i}", [V((i * 1.1 + a, YW - .085, z)) for a, z in ((-.42, .14), (.42, .14), (.42, .62), (-.42, .62))], .014, wm("trim2", "#f2c48a"), .005, None, 8, closed=True)
GAR = T.flat("wd_gar", "#ffffff"); GARM = emit_tex("wd_gard", tex("wd_garden", (900, 1300), garden), 1.0)
def arch(w, z0, z1, n=14): return [(-w, z0), (-w, z1)] + [(-w * math.cos(math.pi * i / n), z1 + w * math.sin(math.pi * i / n)) for i in range(1, n)] + [(w, z1), (w, z0)]
def bigwin(n, x):
    AP = arch(.80, .95, 2.75); bm = bmesh.new(); f_ = bm.faces.new([bm.verts.new((x + a, YW - .03, z)) for a, z in AP]); bm.normal_update()
    if f_.normal.y > 0: bmesh.ops.reverse_faces(bm, faces=[f_])
    o = T.mesh_obj(n, bm, GARM, "noline", smooth=False); u = o.data.uv_layers.new(name="UVMap"); o.visible_shadow = False
    for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = ((c.x - x) / 1.6 + .5, (c.z - .95) / 2.6)
    tubeobj(n + "f", [V((x + a, YW - .10, z)) for a, z in AP], .070, WHI, .016, None, 8, closed=True); hrod(n + "v", V((x, YW - .07, .97)), V((x, YW - .07, 3.50)), .024, WHI, .010); [hrod(f"{n}h{k}", V((x - .80, YW - .075, z)), V((x + .80, YW - .075, z)), .024, WHI, .010) for k, z in enumerate((1.60, 2.25, 2.90))]; hb(n + "s", 1.9, .30, .08, (x, YW - .12, .90), WHI, .02, .011)
for i, x in enumerate((-4.35, -1.80, .75, 3.30, 5.85)):
    bigwin(f"wn{i}", x); lth(f"wp{i}", [(0, 0), (.10, 0), (.13, .16), (0, .16)], wm("pot", "#ff8a5a"), (x, YW - .17, .95), .008, None, 22); [flower(f"wf{i}{k}", (x + (k - 1) * .10, YW - .20, 1.22 + .05 * (k == 1)), ("#ff5f8a", "#ffd23f", "#ff8fc0")[(i + k) % 3], .9, .16) for k in range(3)]
for i, x in enumerate((-3.07, -.53, 2.03, 4.57)): tubeobj(f"scb{i}", [V((x, YW - .02, 2.2)), V((x, YW - .20, 2.15)), V((x, YW - .24, 2.28))], .018, GOLDM, .007); q = ell_(f"scg{i}", (.12, .12, .14), (x, YW - .24, 2.42), T.flat("wd_lamp", "#fff0b0", 1.25), .010); q.visible_shadow = False
for i, (a, b) in enumerate(zip((-4.35, -3.07, -1.80, -.53, .75, 2.03, 3.30, 4.57), (-3.07, -1.80, -.53, .75, 2.03, 3.30, 4.57, 5.85))): garland(f"ga{i}", (a, YW - .28, 4.05), (b, YW - .28, 4.05), .32)
# wooden bower with a curtain rail, right behind the bride
WOOD = wm("wood", "#f0b878", shade=(.68, .54, .68)); YC = .82; ZR = 2.27
for x in (BX - .74, BX + .74): hb(f"bo{x}", .10, .10, 2.52, (x, YC, 1.26), WOOD, .012, .011); hb(f"bb{x}", .20, .20, .12, (x, YC, .06), WOOD, .02, .011); ell_(f"bk{x}", (.085,) * 3, (x, YC, 2.62), GOLDM, .010); [ell_(f"bf{x}{k}", (.085, .075, .085), (x + .05 * (-1) ** k, YC - .06, 2.30 - .16 * k), wm("fl" + c[1:], c), .009, None, seg=16, rings=12) for k, c in enumerate(("#ff7fa8", "#fff4ec", "#ffc93a", "#ff7fa8"))]
hb("bt", 1.62, .09, .10, (BX, YC, 2.50), WOOD, .012, .011); garland("bg", (BX - .74, YC - .05, 2.60), (BX + .74, YC - .05, 2.60), .13, 1.05, every=.15); hrod("rail", V((BX - .74, YC, ZR)), V((BX + .74, YC, ZR)), .017, GOLDM, .008); [torus(f"rg{i}", .034, .008, (BX - .42 + .12 * i, YC, ZR - .012), (0, math.pi / 2, 0), GOLDM, c="noline", seg=18) for i in range(8)]
# buffet on the left, tall flowers
hb("bfa", 2.3, .70, .74, (-2.0, 1.95, .37), wm("clothb", "#fff8f0", shade=(.78, .72, .90)), .03, .012); hb("bfb", 2.42, .82, .07, (-2.0, 1.95, .775), wm("clothp", "#ff8fb0"), .03, .011)
[lth(f"ck{i}", [(0, z), (r, z), (r, z + .22), (0, z + .22)], wm("cake", "#fff4ec", shade=(.80, .72, .88)), (-1.55, 1.95, 0), .010, None, 32) for i, (r, z) in enumerate(((.33, .805), (.23, 1.015), (.14, 1.225)))]; [ell_(f"ci{i}{k}", (.032,) * 3, (-1.55 + r * math.cos(a), 1.95 + r * math.sin(a), z), wm("ice", "#ff7fa8"), .006, seg=12, rings=8) for i, (r, z, m) in enumerate(((.33, .84, 12), (.23, 1.05, 9), (.14, 1.26, 6))) for k, a in enumerate(math.tau * q / m for q in range(m))]; ell_("cktop", (.07, .06, .07), (-1.55, 1.95, 1.50), wm("ruby", "#f0202e", gloss=.6), .008)
lth("tur", [(0, .81), (.12, .81), (.15, .84), (.25, .93), (.27, 1.05), (.25, 1.10), (.12, 1.19), (.03, 1.21), (0, 1.27)], wm("tureen", "#6fc0f0", gloss=.5), (-2.45, 1.92, 0), .010, None, 32)
for i, (x, y) in enumerate(((2.55, 2.25), (-.62, 2.55))):
    lth(f"fv{i}", [(0, 0), (.20, 0), (.20, .05), (.07, .10), (.05, .70), (.10, .80), (.19, 1.0), (.17, 1.0), (0, .95)], WHI, (x, y, 0), .011, None, 26); blob(f"fb{i}", [((.17 * math.cos(a), .15 * math.sin(a), .06 * (k % 2)), (.14,) * 3, O_) for k, a in enumerate(math.tau * q / 7 for q in range(7))] + [((0, 0, .15), (.17,) * 3, O_)], wm("leaf4fae5a", "#4fae5a"), .012, None).location = (x, y, 1.12); [ell_(f"fc{i}{k}", (.070, .065, .070), (x + .22 * math.cos(a) * math.cos(b), y + .22 * math.sin(a) * math.cos(b), 1.16 + .24 * math.sin(b)), wm("fl" + c[1:], c), .008, None, seg=14, rings=10) for k, (a, b, c) in enumerate(((D2(-90), .1, "#ff7fa8"), (D2(-40), .4, "#ffc93a"), (D2(-140), .4, "#fff4ec"), (D2(-75), .9, "#fff4ec"), (D2(-20), -.1, "#ff7fa8"), (D2(-160), -.1, "#ffc93a"), (D2(-110), .7, "#ff7fa8"), (D2(-60), -.3, "#ffc93a"), (D2(-120), -.35, "#fff4ec")))]
finish_uv()
# ---------------- cast
B = bride(); NG = 97; COLS = ["#6e3a1c", "#e8202e", "#2458e0", "#2c2636"]; MT = [wm("g" + c[1:], c, shade=(.56, .46, .66)) for c in COLS] + [wm("ghem", "#ffc23a")]
CU = Skin("curt", NG, 26, MT, closed=False, par=B.ch.root, ol=.011, t=.012); WH = Whirl(B.ch, "wh", MT[:4]); ANG = D2(90) - D2(368) * np.linspace(0, 1, NG)
GR_ = groom(); LG = woman("lg", "#ff7a4a", "#5a3526", 8, "#ffe08a", "#ffe08a", "up"); OG = Act(Char("og", shirt="#8a5bd8", hair="#d8d0dc"), 13); buttons(OG.ch); moust(OG.ch, "#d8d0dc"); tie(OG.ch, "#ffc93a", bow=True)
PT = petals(34); ST = stars(9); SPK = stars(5, "sk", "#fff6c0")
# trolley with the soup
TR = _em("tr"); CR_ = wm("trol", "#e8483a", gloss=.3)
for k, z in enumerate((.30, .72)): hb(f"tr{k}", .74, .46, .045, (0, 0, z), CR_, .015, .010, TR)
for a in (-1, 1):
    for b in (-1, 1): hrod(f"tl{a}{b}", V((a * .33, b * .19, .09)), V((a * .33, b * .19, .75)), .017, GOLDM, .007, TR)
tubeobj("thn", [V((-.36, -.19, .73)), V((-.50, -.19, .90)), V((-.50, .19, .90)), V((-.36, .19, .73))], .018, GOLDM, .007, TR); WL_ = []
for a in (-1, 1):
    for b in (-1, 1): w = _em(f"tw{a}{b}"); w.parent = TR; w.location = (a * .33, b * .225, .085); A(w, torus(f"twt{a}{b}", .066, .019, (0, 0, 0), X90, wm("tyre", "#4a3a5a"), c="noline", seg=26), .007); [A(w, hrod(f"tws{a}{b}{q}", V((-.06 * math.cos(q), 0, -.06 * math.sin(q))), V((.06 * math.cos(q), 0, .06 * math.sin(q))), .007, GOLDM, 0), 0) for q in (0, 1.05, 2.1)]; WL_.append(w)
ell_("jar", (.105, .105, .095), (.12, 0, .412), wm("jar", "#ffc93a"), .008, TR); lth("jar2", [(0, .325), (.07, .325), (.07, .47), (0, .49)], wm("jar2", "#5fc0a8"), (-.14, .02, 0), .008, TR, 22)
SOUP = wm("soup", "#ff8a1e", shade=(.82, .56, .52), gloss=.5); PL = _em("plate"); lth("pla", [(0, 0), (.08, 0), (.09, .015), (.16, .065), (.235, .085), (.235, .098), (.15, .082), (.10, .030), (0, .025)], wm("plate", "#ffffff", shade=(.76, .76, .94), gloss=.4), (0, 0, 0), .009, PL, 40); lth("plr", [(.205, .0905), (.222, .0985), (.222, .102), (.200, .095)], wm("plr", "#3f7fe0"), (0, 0, 0), 0, PL, 40)
SO = lth("sou", [(0, -.004), (.142, -.004), (.146, .006), (0, .012)], SOUP, (0, 0, .066), 0, PL, 36); GLOB = blob("glob", [((0, 0, 0), (.12, .10, .10), O_), ((-.12, .02, -.03), (.08, .07, .07), O_), ((.09, 0, .07), (.07, .06, .06), O_), ((-.20, 0, -.07), (.045, .04, .04), O_)], SOUP, .010, None); GD_ = [ell_(f"gd{i}", (.028, .026, .034), (0, 0, 0), SOUP, .006, None, seg=12, rings=8) for i in range(9)]
def splat():
    bm = bmesh.new(); c = bm.verts.new((0, 0, 0)); R_ = random.Random(2); P_ = []
    for i in range(48): a = math.tau * i / 48; r = .13 + .05 * abs(math.sin(a * 3.5)) ** 3 + (.03 * math.sin(a * 2 + 1)) ; P_.append(bm.verts.new((r * math.cos(a), 0, r * math.sin(a) - (.05 if math.sin(a) < -.6 else 0))))
    for i in range(48): bm.faces.new((c, P_[i], P_[(i + 1) % 48]))
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("splat", bm, SOUP, "noline"); _hull(o, .008, taper=0); o.visible_shadow = False; return o
SPL = splat(); SPL.parent = B.ch.root
# ---------------- the curtain that turns into a gown
def curtain_pts(g):
    """points in the bride's own space"""
    if g >= -18: return None
    u = np.linspace(0, 1, NG)[None]; v = np.linspace(0, 1, 26)[:, None]; hv = ss((g - HIT) / 2) * (1 - ss((g - HIT - 3) / 4)); x = lerp(BX + .46, BX - .46, u) + 0 * v; y = YC + .052 * np.sin(u * 7 * math.tau) * (1 - .25 * v) + .16 * hv * np.exp(-((u - .55) / .22) ** 2 - ((v - .45) / .28) ** 2) + .010 * math.sin(g * .11) * v; z = 2.225 - 2.09 * v + 0 * u; H = np.stack([x, y, z], 2)
    li, wr, dr = ss((g + 33) / 5), ss((g + 30) / 6), ss((g + 25) / 7)
    back = lambda H: (H - np.array([B.x, B.y, B.z])) @ np.array(Matrix.Rotation(B.yaw, 3, 'Z'))      # hangs in the room, not on her
    if li <= 0: return back(H)
    zr = lerp(2.34, 1.66, v); H[:, :, 2] = lerp(H[:, :, 2], zr + .05 * np.sin(u * 5 * math.tau + g) * li, li); H = back(H); H[:, :, 1] -= .10 * li * v * (1 - wr)
    a = ANG[None]; R = .45 + .03 * np.sin(u * 9 * math.tau + g * .7) * v; Q = np.stack([R * np.cos(a) + 0 * v, R * np.sin(a) * .96 + 0 * v, H[:, :, 2]], 2); H = H * (1 - wr) + Q * wr
    if dr > 0:                                  # drops over head and arms, then draws in round the shoulders
        E = over(0.); z = lerp(H[:, :, 2], E[:, :, 2], dr); k = sst((1.06 - z[0:1]) / .22) * ss((g + 21) / 4); H = np.stack([H[:, :, 0] * (1 - k) + E[:, :, 0] * k, H[:, :, 1] * (1 - k) + E[:, :, 1] * k, z], 2)
    return H
def over(tw, fl=0., sw=(0, 0), R=1.04): G = gown_pts(NG, 26, top=.808, hem=.022, R=R, grow=.032, ang=ANG, twist=tw, flare=fl, sway=sw, amp=.034, pleat=11); G[:, :, :2] *= (1 + .035 * (np.linspace(0, 1, NG) - .5))[None, :, None]; return G
def level(f):
    """rows of the gown with their colour while the whirl climbs"""
    v = (np.arange(25) + .5) / 25; z = .808 - .79 * v; mi = np.zeros(25, int)
    for k, (c, w) in enumerate(((RED_, 10), (BLUE, 10), (BLACK, 12))): u = (f - c + w - 1) / w; mi = np.where(z < lerp(-.02, .86, u), k + 1, mi) if u > 0 else mi
    mi[-2:] = 4; return np.repeat(mi[:, None], NG - 1, 1)
PATH = [(-140, (-.30, -4.3, 1.50), (.12, .2, 1.24), 45), (-120, (-.05, -3.9, 1.38), (.16, .2, 1.16), 45), (-92, (.10, -3.35, 1.22), (.12, .1, 1.02), 45), (-74, (-.10, -4.0, 1.28), (-.28, .1, .98), 45), (-56, (-.06, -4.45, 1.36), (-.44, .1, 1.04), 45), (-42, (.30, -4.5, 1.42), (.40, .2, 1.18), 45), (-30, (.62, -4.2, 1.45), (.66, .2, 1.26), 45), (-18, (.76, -3.35, 1.32), (.75, .0, 1.06), 45), (0, (.80, -2.42, 1.22), (.75, 0, 1.03), 45), (22, (.86, -2.42, 1.20), (.75, 0, 1.02), 45), (50, (.84, -2.95, 1.12), (.75, 0, .96), 45), (76, (.62, -3.15, .98), (.75, 0, .90), 45), (106, (.36, -3.35, 1.05), (.74, 0, .90), 45), (132, (.72, -3.45, 1.12), (.75, 0, .90), 45), (156, (1.12, -3.20, 1.10), (.76, 0, .92), 45), (190, (1.75, -2.75, 1.20), (.78, 0, .98), 45)]
TP = lambda g: (lerp(-3.1, -.98, (lambda u: u * 1.0 if u < 1 else 1.)(clamp((g + 92) / 42)) ** .9), -.12)
def bride_act(f, g):
    w = math.sin(g * .13); k = dict(nb=False); tw = fl = 0.; vf = vl = vs = 0.; sw = (0., 0.); z = 0.; yaw = 0.; ln = 0.; hy = ht = hn = 0.; lg = None; look = 0; sq = 1.
    aL, aR = V((.27, -.10, .60)), V((-.27, -.10, .60)); up = lambda s: V((s * .34, -.04, 1.20)); x = 0. if g < 0 else BX
    if g < -18:                                      # ---- today, in white
        ex = "rm_adore" if g < PERF - 6 else "dl_joy" if g < NOTICE - 2 else "pt_ooh" if g < NOTICE + 4 else "pt_fear" if g < JUMP - 1 else "pt_scream" if g < -22 else "shock"
        yaw = spin(g, PERF - 6, PERF + 14) + 14 * math.sin((g + 125) * .05) * (1 - ss((g - PERF + 14) / 6)); s = spinv(g, PERF - 6, PERF + 14) / 28; tw = -.55 * s; fl = .20 * s; vf = .30 * s; vl = .25 * s; a_ = ss((g - PERF + 8) / 7) * (1 - ss((g - PERF - 12) / 8)); aL, aR = aL.lerp(V((.47, -.05, .84)), a_), aR.lerp(V((-.47, -.05, .84)), a_)
        nt = ss((g - NOTICE + 1) / 6); lean_ = ss((g - NOTICE - 8) / 10); hy = -.75 * nt * (1 - ss((g - JUMP) / 5)); hn = .10 * nt; ln = -.02 - .06 * lean_; aL = aL.lerp(V((.22, -.24, .80 + .01 * math.sin(g * 1.3))), nt); aR = aR.lerp(V((-.16, -.30, .82 - .01 * math.sin(g * 1.3))), nt)
        u = (g - JUMP) / 8; x = lerp(0, BX, clamp(u)); z = .20 * 4 * clamp(u) * (1 - clamp(u)); sq = 1 - .12 * bump(g, JUMP - 2, 3) - .10 * bump(g, JUMP + 9, 3); j = math.sin(math.pi * clamp(u)); lg = ((.10 + .06 * j, -.04 * j, .07 * j), (-.10 - .06 * j, .05 * j, .10 * j)); sw = (-.16 * j + .06 * bump(g, JUMP + 10, 5), 0); vs = -.12 * j; vl = .18 * j; aL = aL.lerp(V((.46, -.05, .95)), j); aR = aR.lerp(V((-.46, -.05, .95)), j)
        r = ss((g + 35) / 5); aL, aR = aL.lerp(up(1), r), aR.lerp(up(-1), r); hn = lerp(hn, -.28, ss((g + 36) / 4)) * (1 - ss((g + 24) / 6)); vl = max(vl, .92 * ss((g + 34) / 4)); vf = max(vf, .02)
    else:
        x = BX; vl = .92 * (1 - ss((g + 18) / 8)); d_ = ss((g + 17) / 10); aL, aR = up(1).lerp(aL, d_), up(-1).lerp(aR, d_)
        ex = "shock" if g < -13 else "pt_huh" if g < -6 else "rm_adore" if g < 28 else "dl_wink" if g < 42 else "rm_adore" if g < 64 else "dl_joy" if g < 92 else "smile" if g < 97 else "dl_joy" if g < 114 else "rm_adore" if g < 134 else "ip_sly" if g < 145 else "smug" if g < 166 else "dl_wink"
        lk = ss((g + 13) / 4) * (1 - ss((g + 7) / 5)); hn = .30 * lk; ht = .07 * w; hy = .06 * math.sin(g * .07); aL.z += .015 * w; aR.z -= .015 * w
        wv = ss((g - 14) / 7) * (1 - ss((g - 40) / 8)); aL = aL.lerp(V((.42, -.16, 1.04 + .03 * math.sin(g * .7))), wv)                              # a little wave
        cu = ss((g - 62) / 7) * (1 - ss((g - 82) / 8)); aL, aR = aL.lerp(V((.44, -.10, .50)), cu), aR.lerp(V((-.44, -.10, .50)), cu); fl += .16 * cu; sq = 1 - .10 * bump(g, BROWN, 6); hn += .10 * cu; ht += .10 * cu                       # BROWN: she spreads the skirt
        for c, t0, t1, n in ((RED_, 86, 106, 1), (BLUE, 108, 128, 1), (BLACK, 134, 157, 2)):
            yaw += spin(g, t0, t1, n); s = spinv(g, t0, t1, n) / 30; tw -= .60 * s; fl += .22 * s; vf += .30 * s; vl += .30 * s; q = ss((g - t0 + 4) / 7) * (1 - ss((g - t1 + 2) / 8)); aL, aR = aL.lerp(V((.44, -.08, 1.05)), q), aR.lerp(V((-.44, -.08, 1.05)), q)
        pz = ss((g - 163) / 6); aL, aR = aL.lerp(V((.225, -.09, .60)), pz), aR.lerp(V((-.40, -.18, 1.02)), pz); yaw += 18 * pz
    B.at(x, 0, yaw, z); B.pose(f, ex, armL=tuple(aL), armR=tuple(aR), lean=ln, head_yaw=hy, head_tilt=ht, head_nod=hn, squash=sq, legs=lg, look=look, breathe=False, bob=.004 * w, nb=ex in ("dl_wink",)); B.cloth(tw, fl, sw, ln, vf, vs, vl)
    H = curtain_pts(g); CU.set(H if H is not None else over(tw, fl, sw)); CU.paint(level(f if g >= 0 else 0))
    for c, w_ in ((RED_, 10), (BLUE, 10), (BLACK, 12)):
        u = (g - c + w_ - 1) / w_
        if 0 < u < 1: WH.pose(u, u * 5., .34, 1 + (RED_, BLUE, BLACK).index(c)); break
    else: WH.pose(0, 0)
    show(SPL, 0)
    if HIT <= g < -14: p, n = CU.at(.17, .215, .010); q = min(1, (g - HIT + 1) / 3); SPL.location = p; SPL.rotation_euler = n.to_track_quat("-Y", "Z").to_euler(); show(SPL, q * (1 - ss((g + 22) / 7)))
def guests(f, g):
    t = lambda a, w=.11: math.sin(g * w + a); sh = -44 < g < -8; say = [bump(g, c + 3, 9) for c in (BROWN, RED_, BLUE)]; c_ = max(say) if g > 0 else 0; bl = ss((g - BLACK - 1) / 5) if g > 0 else 0; fear = ss((g - NOTICE - 6) / 6) * (1 - ss((g + 6) / 6)) if g < 0 else 0
    st_ = ss((g + 33) / 7) if g < 0 else 1; GR_.at(BX - .64 + .24 * (1 - st_), 1.72, 10, .10 * math.sin(math.pi * st_)); up = .22 * abs(math.sin(g * .22)) * c_
    GR_.pose(f, "pt_scream" if sh else "nervous" if fear > .4 else "shock" if bl > .3 else "tn_glad" if c_ > .2 else "rm_adore", armL=tuple(V((.20, -.18, .62 + .02 * t(0))).lerp(V((.36, -.10, 1.12)), max(c_, fear))), armR=tuple(V((-.20, -.18, .62 - .02 * t(0))).lerp(V((-.36, -.10, 1.12)), max(c_, fear))), head_yaw=.25, head_tilt=.06 * t(1), bob=up * .3)
    LG.at(BX + .64, 1.72, -10); LG.pose(f, "shock" if sh or bl > .3 else "hh_star" if c_ > .2 else "happy", armL=(.12, -.26, .80 + .03 * abs(t(2, .5))), armR=(-.10, -.27, .80 - .03 * abs(t(2, .5))), head_yaw=-.2, head_tilt=.07 * t(2)); LG.cloth(sway=(.015 * t(2), 0))
    OG.at(2.35, 1.6, -30); OG.pose(f, "pt_ooh" if sh else "skeptical" if bl > .3 else "laugh" if c_ > .2 else "smile", head_yaw=-.25, head_tilt=.05 * t(3), armL=(.18, -.10, .60), armR=tuple(V((-.18, -.10, .60)).lerp(V((-.34, -.14, 1.05 + .04 * t(1, .6))), c_)))
def trolley(f, g):
    on = g < -10; vis(TR, on); vis(PL, on); show(GLOB, 0); [show(o, 0) for o in GD_]
    if not on: return
    x, y = TP(g); s = 1 - ss((g - BUMP + 1) / 3); jt = .010 * math.sin(g * 1.7) * s * (g > -92); kn = .10 * bump(g, BUMP + 1, 4); TR.location = (x, y, 0); TR.rotation_euler = (jt * .6, kn, 0); [setattr(w, "rotation_euler", (0, x / .085, 0)) for w in WL_]; bpy.context.view_layer.update()
    wob = .10 * math.sin(g * .9) * s * (g > -92); L_ = BUMP + 1; t = g - L_
    if t <= 0: PL.location = TR.matrix_world @ V((.12 + .05 * math.sin(g * .45) * s, 0, .750 + .5 * abs(wob) * .10)); PL.rotation_euler = (wob * .7, wob, 0); SO.rotation_euler = (-wob * 1.2, -wob * 1.1, 0); show(SO, 1)
    else:
        p0 = V((-.86, -.12, .752)); T_ = 14; u = clamp(t / T_); p = p0.lerp(V((-.36, .28, .012)), u); p.z = lerp(.752, .012, u * u) + .55 * u * (1 - u); q = max(0, t - T_); wb_ = .5 * math.exp(-q / 7.) * (q > 0); PL.location = p + V((0, 0, .10 * abs(math.sin(q * .55)) * math.exp(-q / 5.))); a = 2 * math.pi * ss(u) ; PL.rotation_euler = (wb_ * .5 * math.sin(q * .9), a * 1.0 + wb_ * .5 * math.cos(q * .9), 0); show(SO, max(0, 1 - t / 3))
        T2 = HIT - L_; v = t / T2; e0 = V((-.74, -.08, .86)); e1 = V((BX + .30, YC - .07, 1.78))
        if v < 1: p = e0.lerp(e1, v) + V((0, 0, 1.1 * v * (1 - v))); GLOB.location = p; GLOB.rotation_euler = (0, -.6 + 1.6 * v, 0); show(GLOB, min(1, t / 3) * (1 + .1 * math.sin(t)))
        else: show(GLOB, max(0, 1 - (t - T2) / 2)); GLOB.location = e1
        for i, o in enumerate(GD_):
            if i < 4: a = .7 * i; q = v - .10 - .05 * i; p = e0.lerp(e1, clamp(q)) + V((.05 * math.sin(a * 3), .05 * math.cos(a), 1.1 * q * (1 - q) + .08 * math.sin(a * 5))); o.location = p; show(o, (1 - ss((q - .9) / .1)) * min(1, q * 10)) if q > 0 else None
            else: q = t - T2; r = random.Random(i); p = e1 + V((r.uniform(-.045, .045) * q, -.03 - .012 * q, .05 * q * r.uniform(.3, 1) - .009 * q * q)); o.location = p; show(o, 1.0 * min(1, p.z / .2) * (1 - ss((q - 9) / 6))) if 0 < q < 15 and p.z > .03 else None
def anim(f):
    g = f if f < 700 else f - N; [show(o, 0) for o in (*ST, *SPK)]; bride_act(f, g); guests(f, g); trolley(f, g)
    rain(PT, g + 5000, -1.4, 2.8, .30, 2.6, 4.2, .017, 0, 0, lambda p: not (abs(p.x - BX) < .62 and p.y < 1.05) and not (p.y < .9 and p.x < .2 and g < -10))
    for c in (BROWN, RED_, BLUE, BLACK): burst(ST, g, c, V((BX, .30, .95)), .62, .95, .085, 17) if c <= g < c + 22 else None
    if PERF - 4 < g < PERF + 20: burst(SPK, g, PERF, V((0, .42, 1.0)), .55, .80, .08, 18)
    glide(f if f < 700 else f, [(k[0] + (0 if f < 700 else N), *k[1:]) for k in PATH], 0, 8, V((gpos(g, PATH)[3], .1, 1.)))
KICKS += [(BROWN, .35), (BLACK, .4), (HIT + N, .4), (1440, .35)]
if __name__ == "__main__": run2(anim)
