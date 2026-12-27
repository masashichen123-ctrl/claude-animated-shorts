# Today's kitchen. 1212-1311 "So if your kid draws a purple carrot, don't laugh. They're right... because" and round to frame 0.
# The drawing is composed like frame 0; over the last frames it melts into photos/frame0.png (= frame 0 of this film: make it again after changing scene_garden or the carrots).
import os; os.environ["BLIGHT"] = "fridge"
from ckit import *; from ckit import _em, _hull, _cyl, _solid
import numpy as np
from PIL import Image, ImageDraw
DONE, TADA, LAUGH, ALIVE, PUSH = 1244, 1248, 1277, 1284, 1290; W, H = .60, .60 * 16 / 9; FY, PCZ = .30, 1.03; F0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos", "frame0.png")
# ---------------- kitchen
def tiles(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#a8e4e0"); n = 6
    for i in range(n):
        for j in range(n): d.rounded_rectangle((w * i / n + 5, h * j / n + 5, w * (i + 1) / n - 5, h * (j + 1) / n - 5), 12, fill=("#c4f2ec", "#b6ece6", "#c4f2ec")[(i * 2 + j) % 3])
o = T.box("wl", (12, .2, 4.4), (0, 1.35, 2.2), tn("kf_wl", "#ffffff", tex=tex("cr_ktile", (768, 768), tiles)), c="noline"); T.uv_box(o, 1.35)
def chk(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#ffd9a0"); [d.rectangle((w * i / 4, h * j / 4, w * (i + 1) / 4, h * (j + 1) / 4), fill="#ff9f6a") for i in range(4) for j in range(4) if (i + j) % 2]
floor("fl", -6, 6, -8, 1.4, tn("kf_fl", "#ffffff", tex=tex("cr_kchk", (512, 512), chk)), 1.7)
CB, CB2, TOP = mk("kf_cb", "#ff7a5a", shade=(.70, .50, .62)), mk("kf_cb2", "#ff9a78", shade=(.72, .52, .62)), mk("kf_top", "#fff4dc", shade=(.76, .70, .86), gloss=.4)
for s in (-1, 1):
    ib(f"cb{s}", 2.4, .72, .86, (s * 1.95, .92, .45), CB, .02, .012); ib(f"ct{s}", 2.5, .82, .07, (s * 1.95, .90, .915), TOP, .02, .010); ib(f"uc{s}", 2.4, .44, .84, (s * 1.95, 1.08, 2.42), CB, .02, .012)
    for i in range(4): x = s * (1.02 + .60 * i); ib(f"cd{s}{i}", .50, .08, .66, (x, .550, .46), CB2, .02, .008); ib(f"cu{s}{i}", .50, .08, .70, (x, .850, 2.42), CB2, .02, .008); q = T.ell(f"ck{s}{i}", (.024,) * 3, (x + s * .18, .494, .68), GOLD, c="noline", seg=14, rings=10); _hull(q, .006, taper=0); q = T.ell(f"cq{s}{i}", (.024,) * 3, (x + s * .18, .794, 2.16), GOLD, c="noline", seg=14, rings=10); _hull(q, .006, taper=0)
lth("bow", [(0, 0), (.10, 0), (.12, .02), (.24, .13), (.25, .16), (.23, .16), (.11, .05), (0, .05)], mk("bow", "#3f8ff0", gloss=.5), (-1.12, .80, .955), .010, None, 44)
for i, (a, b, s, c) in enumerate(((-.10, .0, -.95, "o"), (.08, .03, .9, "o"), (.0, -.06, .15, "o"), (.02, .09, -.3, "o"))): e = plant(f"bo{i}", c, None, .52); e.location = (-1.12 + a * 1.3, .80 + b, 1.24); e.rotation_euler = (.1, s, i)
lth("ptp", [(0, 0), (.10, 0), (.14, .20), (.155, .20), (.155, .24), (.12, .24), (.11, .20), (0, .20)], mk("ptp", "#ffc23a", gloss=.2), (1.02, .84, .955), .010, None, 36); q = puffball("ptl", [(0, 0, .0, .17), (.12, 0, .10, .13), (-.11, .02, .11, .14), (.02, 0, .22, .13)], T.toon("cr_kpl", "#ffffff", tex=leafpaint("cr_kpl", "#4fc05a"), shadow=(.48, .52, .76)), .012, .8, 18); q.location = (1.02, .84, 1.30)
# ---------------- fridge
FR, FRD = mk("fr", "#fff8e8", shade=(.78, .76, .92), gloss=.45), mk("frd", "#b8b4d0", shade=(.7, .68, .86)); ib("frb", 1.22, .82, 2.10, (0, FY + .47, 1.06), FRD, .05, .013); ib("frl", 1.24, .10, 1.62, (0, FY + .05, .85), FR, .04, .012); ib("fru", 1.24, .10, .44, (0, FY + .05, 1.92), FR, .04, .012)
for z, h in ((1.15, .34), (1.90, .20)): tubeobj(f"frh{z}", [V((-.545, FY + .02, z - h / 2)), V((-.545, FY - .055, z - h / 2 + .03)), V((-.545, FY - .055, z + h / 2 - .03)), V((-.545, FY + .02, z + h / 2))], .018, mk("frh", "#9aa6c8", gloss=.7), .007)
for i, (x, z, c) in enumerate(((-.14, PCZ + H / 2 + .052, "#ff4f6a"), (.14, PCZ + H / 2 + .052, "#3f8ff0"), (.50, .55, "#ffc23a"), (.42, 1.92, "#58c848"), (-.20, 1.90, "#ff8a3a"))): q = _cyl(f"mg{i}", .040, .026, (x, FY - (.040 if i < 2 else .022), z), mk("mg" + c[1:], c, gloss=.5), X90); _hull(q, .007, taper=0)
ib("pap", W + .075, .06, H + .075, (0, FY + .018, PCZ), WHTF, 0, .008)
ib("sto", .40, .34, .14, (.42, -.02, .07), mk("sto", "#3fb8a8"), .02, .010)
# ---------------- the drawing, 1080 x 1920, wax crayon
_R = np.random.RandomState(7); GRN = np.asarray(Image.fromarray((_R.rand(480, 270) * 255).astype("u1")).resize((1080, 1920), Image.BICUBIC), "f4") / 255; GR2 = np.asarray(Image.fromarray((_R.rand(960, 540) * 255).astype("u1")).resize((1080, 1920), Image.BILINEAR), "f4") / 255; GRN = np.clip((GRN * .6 + GR2 * .4 - .30) * 4.5, .15, 1)
def wob(p, a, seed, n=14):
    R = random.Random(seed); out = []
    for q, r in zip(p, p[1:]):
        m = max(1, int(math.dist(q, r) / 60)); out += [(lerp(q[0], r[0], i / m) + R.uniform(-a, a), lerp(q[1], r[1], i / m) + R.uniform(-a, a)) for i in range(m)]
    return out + [p[-1]]
def cray(A_, lines, col, w, op=.95):
    m = Image.new("L", (1080, 1920), 0); d = ImageDraw.Draw(m)
    for p in lines: d.line(p, fill=255, width=w, joint="curve"); [d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=255) for x, y in (p[0], p[-1])]
    k = (np.asarray(m, "f4") / 255 * GRN * op)[..., None]; c = np.array([int(col[i:i + 2], 16) for i in (1, 3, 5)], "f4"); A_[:] = A_ * (1 - k) + c * k
def zig(x0, x1, y0, y1, st, seed): 
    p = []; y = y0; s = 0; R = random.Random(seed)
    while y < y1: p.append(((x0, x1)[s] + R.uniform(-14, 14), y + R.uniform(-6, 6))); s = 1 - s; y += st
    return p
BODY = [(300, 690), (270, 790), (290, 900), (490, 1560), (540, 1595), (590, 1560), (790, 900), (810, 790), (770, 690), (660, 655), (420, 655), (300, 690)]
def bx(y): return (np.interp(y, (690, 790, 900, 1560), (300, 270, 290, 490)), np.interp(y, (690, 790, 900, 1560), (770, 810, 790, 590)))
FILL = []; _y = 690.; _s = 0
while _y < 1545: a_, b_ = bx(_y); FILL.append(((a_ + 26, b_ - 26)[_s], _y)); _s = 1 - _s; _y += 17
FILL = wob(FILL, 7, 5)
_BASE = [None]
def base():
    """background and outline: already on the paper when the scene starts"""
    if _BASE[0] is None:
        A_ = np.full((1920, 1080, 3), 252., "f4"); A_[..., 2] = 244
        cray(A_, [zig(20, 1060, 20, 620, 34, 1)], "#7cc8f8", 26, .75); cray(A_, [zig(20, 1060, 650, 930, 30, 2)], "#58c858", 26, .85); cray(A_, [zig(20, 1060, 940, 1385, 32, 3)], "#86d84a", 26, .85); cray(A_, [zig(20, 1060, 1400, 1900, 28, 4)], "#a8623a", 28, .95); cray(A_, [wob([(20, 1520), (1060, 1524)], 5, 8), wob([(20, 1734), (1060, 1716)], 5, 9)], "#5a3020", 13)
        cray(A_, [wob([(240, 40), (300, 110), (440, 130), (560, 140), (700, 120), (830, 80), (850, 20)], 6, 6)] + [wob([(260 + 80 * i, 20), (300 + 80 * i, 100)], 5, i) for i in range(7)], "#ffffff", 40)
        for i, x in enumerate((-50, 135, 315, 670, 845, 1022)): cray(A_, [zig(x + 14, x + 86, 880, 1340, 22, 20 + i)], "#ffffff", 28, 1.); cray(A_, [wob([(x, 1345), (x, 870), (x + 50, 806), (x + 100, 870), (x + 100, 1345)], 4, 30 + i)], "#4a3a6a", 9)
        cray(A_, [zig(330, 760, 1770, 1890, 26, 41)], "#7a4028", 30)
        for i, (a, b) in enumerate((((520, 650), (120, 500)), ((520, 650), (205, 260)), ((530, 650), (395, 270)), ((540, 650), (565, 80)), ((550, 650), (690, 260)), ((560, 650), (905, 235)), ((560, 650), (1010, 520)))):
            a, b = V((*a, 0)), V((*b, 0)); dr = (b - a).normalized(); n = V((-dr.y, dr.x, 0)); L = (b - a).length; ls = [wob([(a.x, a.y), (b.x, b.y)], 4, 50 + i)]
            for t in range(7): c = a.lerp(b, .38 + .092 * t); q = lerp(92, 44, t / 6); ls += [[(c.x, c.y), (c.x + (dr.x * .8 + s * n.x) * q, c.y + (dr.y * .8 + s * n.y) * q)] for s in (-1, 1)]
            cray(A_, ls, ("#2fa84a", "#1f8a40")[i % 2], 30, 1.)
        cray(A_, [wob(BODY, 4, 70)], "#3a1f5a", 16, 1.); _BASE[0] = A_
    return _BASE[0].copy()
def drawing(p, al):
    """p = how much of the purple is filled in, al = 0 stiff kid's figure .. 1 alive: hands on the hips, smug"""
    A_ = base(); n = max(2, int(len(FILL) * p)); cray(A_, [FILL[:n]], "#a03cf0", 32, 1.); cray(A_, [wob(BODY, 4, 70)], "#3a1f5a", 14, 1.); K = "#2e1838"
    mix_ = lambda a, b: (lerp(a[0], b[0], al), lerp(a[1], b[1], al))
    if p >= 1: 
        for s in (-1, 1): sx = lambda x: 540 + s * (x - 540); e = mix_((sx(960), 1010), (sx(890), 1216)); h = mix_((sx(1040), 860), (sx(695), 1296)); cray(A_, [wob([(sx(755), 1070), e, h], 2, 80)], K, 30, 1.); cray(A_, [[h, (h[0] + 1, h[1])]], K, 58, 1.); cray(A_, [wob([(sx(595), 1540), (sx(640), 1800)], 3, 82 + s)], K, 28, 1.)
    if p >= .3:
        if al < .5: q = al * 2; lid = lerp(1, .12, q); [cray(A_, [[(x - 4, 960 - 34 * lid), (x + 4, 960 + 34 * lid)]], K, 40, 1.) for x in (462, 628)]; cray(A_, [[(470 + 14 * i, 1050 + 40 * math.sin(math.pi * i / 10)) for i in range(11)]], K, 17, 1.)
        else: q = al * 2 - 1; [cray(A_, [[(x - 66, 954), (x + 66, 950)]], K, 17, 1.) or cray(A_, [[(x, 966), (x, 966 + 10 * q)]], K, 48, 1.) for x in (462, 628)]; cray(A_, [[(530 + 9 * i, 1060 + 14 * math.sin(math.pi * i / 10) - 1.2 * i) for i in range(11)]], K, 20, 1.); cray(A_, [[(405, 852), (520, 848 + 4 * q)], [(575, 836 - 6 * q), (690, 812 - 4 * q)]], K, 20, 1.)
    return A_
def paint(f):
    p = lerp(.42, 1., clamp((f - 1212) / (DONE - 1212))); al = ss((f - ALIVE) / 5); A_ = drawing(p, al); m = ss((f - 1297) / 13)
    if m > 0: A_ = A_ * (1 - m) + np.asarray(Image.open(F0).convert("RGB").resize((1080, 1920)), "f4") * m
    q = os.path.join(P.OUT, f"cr_draw_{f}.{os.getpid()}.png"); Image.fromarray(np.clip(A_ + .5, 0, 255).astype("u1")).save(q); return q
DRW = pic("drw", F0, W, H, (0, FY - .014, PCZ)); NT = next(n for n in bpy.data.materials["tbp_drw"].node_tree.nodes if n.bl_idname == "ShaderNodeTexImage")
def onp(x, y): return V(((x / 1080 - .5) * W, FY - .02, PCZ + (.5 - y / 1920) * H))
finish_uv()
# ---------------- cast
KD, DD = today_kid(), today_dad(); CY = _em("cy"); A(CY, _cyl("cy0", .017, .13, (0, 0, .075), PUR), .006); A(CY, lathe("cy1", [(0, 0), (.005, 0), (.016, .018), (0, .018)], PUR, "noline", 18), .004); S1 = stars(8, "fa")
D_ = H / 2 / math.tan(D2(43) / 2); KS = [(1210, (.22, -4.55, 1.62), (.02, .2, 1.10), 43), (1230, (.10, -4.40, 1.54), (.0, .2, 1.08), 43), (1252, (.0, -4.55, 1.50), (0, .2, 1.07), 43), (1280, (-.03, -4.40, 1.44), (-.01, .2, 1.06), 43), (1291, (.0, -3.75, 1.34), (0, .2, 1.05), 43), (1311, (0, FY - .018 - D_ * .992, PCZ), (0, FY, PCZ), 43)]
KICKS += [(TADA + 1, .4), (ALIVE + 1, .5)]
def turnhand(a, grip, off):
    """the hand leaves the paper carried along by the turning body, round it and never through it"""
    y0 = lerp(-128, -8, ss(clamp(1 / 9))); g = Matrix.Rotation(-D2(y0), 3, "Z") @ (grip - V((.42, -.02, .14))) / a.ch.scale; h = V((.27, -.20, .60))
    r = lerp(math.hypot(g.x, g.y), math.hypot(h.x, h.y), off); t0 = math.atan2(g.x, -g.y); t1 = math.atan2(h.x, -h.y); t = lerp(t0, t1, off); return fol(a, 0, (r * math.sin(t), -r * math.cos(t), lerp(g.z, h.z, off)))
_last = [None]
def anim(f):
    C.ARM_L = .27; [show(o, 0) for o in S1]; q = paint(f); im = bpy.data.images.load(q); im.pack(); NT.image = im; os.remove(q)
    if _last[0] is not None: bpy.data.images.remove(_last[0])
    _last[0] = im
    # ---- the kid colours in, hops down, shows it
    j = clamp((f - DONE - 1) / 8); p = lerp(.42, 1., clamp((f - 1212) / (DONE - 1212))); x0 = V((.42, -.02, .14)); x1 = V((.70, -.22, 0)); po = x0.lerp(x1, ss(j)); po.z = lerp(.14, 0, ss(j)) + 4 * .10 * j * (1 - j); yaw = lerp(-128, -8, ss(clamp((f - DONE + 1) / 9))); a = KD; a.at(po.x, po.y, yaw, po.z)
    pt = onp(*FILL[min(len(FILL) - 1, max(1, int(len(FILL) * p)) - 1)]); off = ss((f - DONE) / 5); d = V((.55, -.75, .20)).normalized(); grip = pt + d * .085; hold = wpt(a, (.27, -.20, .60)); ho = grip.lerp(hold, off) if f <= DONE else turnhand(a, grip, off); cd = d.lerp(V((.15, -.35, 1)), off).normalized(); CY.location = ho - cd * .085; CY.rotation_euler = cd.to_track_quat("Z", "Y").to_euler()
    up = fade(f, TADA - 2, TADA + 3) * (1 - fade(f, 1272, 1278)); hp = fade(f, ALIVE + 2, ALIVE + 6); wv = .03 * math.sin(f * .5); far = wpt(a, (-.21, -.10, .60)).lerp(V((.40, -.10, 1.18 + wv)), up); far = far.lerp(wpt(a, (-.33, -.14, 1.12 + wv)), hp); near = wpt(a, (.27, -.20, .60)); ho2 = ho.lerp(wpt(a, (.33, -.16, 1.05 - wv)), max(up * .6, hp)) if off >= 1 else ho
    KD.pose(f, pick(f, "cc_munch", (1226, "ck_awe"), (1236, "cc_munch"), (DONE, "dl_joy"), (1262, "tn_glad"), (1270, "worried"), (LAUGH + 1, "bs_beg"), (ALIVE + 2, "hh_star")), armL=ho2, armR=far if off >= 1 else wpt(a, (-.21, -.10, .60)).lerp(far, off), lean=.04 * (1 - off), bob=.03 * abs(math.sin(f * .4)) * max(up, hp), head_nod=-.10 * (1 - off) + .02 * math.sin(f * .5) * (1 - off), head_tilt=.06 * math.sin(f * .15) - .10 * bump(f, LAUGH + 4, 6), head_yaw=.35 * fade(f, 1266, 1272) * 0, squash=1 + .05 * bump(f, TADA + 1, 4) - .06 * bump(f, DONE + 9, 3) + .05 * bump(f, ALIVE + 5, 4)); halo(S1, f, TADA, (0, -.02, PCZ + .34), .36, .52, .060, 18, 8, 172)
    CY.location = KD.ch.hand_world("L") - cd * .085     # the crayon sits in the real hand
    # ---- the parent tries not to laugh, laughs, stops
    sh = fade(f, 1266, 1270) * (1 - fade(f, ALIVE + 1, ALIVE + 3)); lg = fade(f, LAUGH - 2, LAUGH + 2) * (1 - fade(f, ALIVE + 1, ALIVE + 3)); st = bump(f, ALIVE + 4, 5); sc = fade(f, ALIVE + 1, ALIVE + 5); jt = math.sin(f * 1.6) * .010 * sh + math.sin(f * 1.1) * .016 * lg; X, Y = -.71, -.06; DD.at(X - .06 * sc, Y, lerp(38, 30, sc))
    mo = V((X + .10, Y - .30, 1.03)); hR = wpt(DD, (-.17, -.10, .60)).lerp(mo, sh * (1 - lg)); hL = wpt(DD, (.17, -.10, .60)).lerp(V((X + .40, Y + .02, 1.02 + jt)), lg).lerp(wpt(DD, (.33, -.16, 1.04)), sc); hR = hR.lerp(wpt(DD, (-.06, -.20, .62)), lg).lerp(wpt(DD, (-.33, -.16, 1.04)), sc)
    DD.pose(f, pick(f, "smile", (1230, "ip_sly"), (TADA, "ck_awe"), (1258, "bs_huh"), (1266, "cc_munch"), (LAUGH - 1, "laugh"), (ALIVE + 1, "pt_scream"), (1294, "nervous")), armL=hL, armR=hR, lean=-.05 * lg + .05 * sh * (1 - lg) - .12 * st, bob=jt + .04 * st, head_nod=.10 * lg - .08 * sh * (1 - lg) - .05 * bump(f, 1236, 7), head_tilt=.05 * math.sin(f * .11) + .12 * bump(f, 1260, 6), squash=1 + .07 * bump(f, ALIVE + 3, 4) + jt)
    camk(f, KS, 9, V((0, FY, 1.05)))
run2(anim)
