# The library at night. 1095-1183: "Did it really save ships? People still argue about it." Two old professors pull at the same striped model. Opens out of splashes of blue, ends close on the stripes (the next picture is the real ship).
import os, sys; os.environ["BLIGHT"] = "zlib"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zkit import *; from zkit import _em, _hull, _cyl, _hx
t_ = lambda n, c, s=(.52, .44, .78), **k: T.toon("lp_" + n, c, shadow=s, ao=False, **k); YW, TZ = 2.0, .52
WOOD_ = T.toon("lp_wood", "#ffffff", tex=P.planks("lp_woodp", "#a85a38", "#5e3026", 5, joints=False, size=1024, seed=4), shadow=(.54, .44, .74), ao=False); FLR = T.toon("lp_floor", "#ffffff", tex=P.planks("lp_floorp", "#a86a48", "#5e3a34", 8, joints=True, size=1024, seed=9), shadow=(.54, .44, .78)); DARK_ = t_("dark", "#5e342e"); CREAM = t_("cream", "#ffe2b0", (.66, .56, .82))
WALL = T.toon("lp_wall", "#ffffff", tex=ctex("lp_paper", (1024, 1024), lambda d, S_: (d.rectangle((0, 0, *S_), fill="#5a3f8c"), [d.rectangle((S_[0] * i / 10, 0, S_[0] * (i + .5) / 10, S_[1]), fill="#634799") for i in range(10)], [d.polygon([(x, y - 26), (x + 18, y), (x, y + 26), (x - 18, y)], fill="#8a6cc0") for i in range(10) for j in range(8) for x, y in [(S_[0] * (i + .25) / 10, S_[1] * (j + (.5 if i % 2 else 0) + .25) / 8)]])), shadow=(.56, .50, .84), ao=False)
f_ = T.box("floor", (7.0, 10, .1), (0, -2.4, -.05), FLR); T.uv_box(f_, 1.8); w_ = box("wall", 7.0, .1, 4.4, (0, YW + .08, 2.1), WALL); T.uv_box(w_, 1.6)
for s in (-1, 1): w_ = box(f"wall{s}", .1, 10, 4.4, (s * 3.2, -2.6, 2.1), WALL); T.uv_box(w_, 1.6)
ib("ceil", 7.0, 10, .1, (0, -2.4, 3.65), CREAM, 0); RUG = _cyl("rug", 1.9, .024, (0, -.2, .016), t_("rug", "#c23a5a")); I(RUG, .014); I(_cyl("rug2", 1.62, .024, (0, -.2, .028), t_("rug2", "#f2a83a")), 0); I(_cyl("rug3", 1.48, .024, (0, -.2, .040), t_("rug", "#c23a5a")), 0)
# ---------------- board: a ship, a question mark, as many votes for yes as for no
def board(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#1f5a50"); r = random.Random(2); c = "#f4fff4"
    for _ in range(26): x, y = r.uniform(0, w), r.uniform(0, h); d.ellipse((x - 120, y - 24, x + 120, y + 24), fill="#24635a")
    F = lambda s: ImageFont.truetype(FONT, s); X, Y, L = w * .5, h * .33, w * .34; d.line([(X - L, Y - L * .20), (X + L, Y - L * .20), (X + L * .82, Y + L * .06), (X - L * .82, Y + L * .06), (X - L, Y - L * .20)], fill=c, width=12, joint="curve")
    for i in range(-6, 7): a = X + i * L * .135; d.line([(a - 12, Y - L * .19), (a + 26, Y - L * .07), (a - 12, Y + L * .05)], fill=c, width=14, joint="curve")
    for g in (-1, 1): d.rectangle((X + g * L * .34 - L * .12, Y - L * .42, X + g * L * .34 + L * .12, Y - L * .20), outline=c, width=11); d.rectangle((X + g * L * .11 - L * .05, Y - L * .52, X + g * L * .11 + L * .05, Y - L * .20), outline=c, width=11)
    d.text((w * .5, h * .72), "?", font=F(int(h * .40)), fill="#ffe04a", anchor="mm")
    for x, tx in ((w * .20, "YES"), (w * .80, "NO")):
        d.text((x, h * .58), tx, font=F(int(h * .125)), fill=c, anchor="mm")
        for j in range(4): a = x - w * .072 + j * w * .048; d.line([(a, h * .69), (a - 4, h * .85)], fill=c, width=12)
        d.line([(x - w * .11, h * .83), (x + w * .11, h * .70)], fill=c, width=12)
from PIL import ImageFont
BW_, BH, BC = 1.72, 1.22, V((0, YW - .06, 2.02)); o = box("board", BW_, .04, BH, BC, T.toon("lp_board", "#ffffff", tex=ctex("lp_board", (1720, 1220), board), shadow=(.62, .60, .86), ao=False)); uvplane(o); I(o, 0); [ib(f"bfv{s}", .08, .10, BH + .16, (s * (BW_ / 2 + .03), YW - .06, BC.z), WOOD_, .012) for s in (-1, 1)]; [ib(f"bfh{s}", BW_ + .14, .11 + .10 * (s < 0), .08, (0, YW - .065 - .05 * (s < 0), BC.z + s * (BH / 2 + .03)), WOOD_, .012) for s in (-1, 1)]
# ---------------- book shelves, window with the moon, clock
r = random.Random(12); BK = [t_(f"bk{i}", c) for i, c in enumerate(("#d8484f", "#f2a83a", "#3f6fd8", "#2fa07a", "#e87aa0", "#f4e2c0"))]
def shelf(n, X, w, z0=0., z1=3.4, k=6):
    ib(n + "b", w + .06, .05, z1 - z0, (X, YW - .02, (z0 + z1) / 2), DARK_, .010); [ib(f"{n}s{q}", .07, .36, z1 - z0, (X + q * (w / 2 + .03), YW - .20, (z0 + z1) / 2), WOOD_, .012) for q in (-1, 1)]; dz = (z1 - z0 - .1) / k
    for j in range(k + 1):
        z = z0 + .06 + j * dz; ib(f"{n}p{j}", w, .34, .05, (X, YW - .20, z), WOOD_, .010); x = X - w / 2 + .04
        while x < X + w / 2 - .12 and j < k:
            if r.random() < .13: x += .10; continue
            a, h = r.uniform(.050, .10), r.uniform(.62, .84) * dz; ib(f"{n}{j}{x:.2f}", a - .008, .24, h, (x + a / 2, YW - .20, z + .028 + h / 2), BK[r.randrange(6)], .006); x += a + .008
shelf("sa", -1.62, 1.20); shelf("sb", 1.62, 1.20); shelf("sc", 0, 1.86, 0., 1.26, 2)
LP = _em("lamp"); LP.location = (0, -.05, 2.62); I(lathe("lps", [(.34, 0), (.30, .10), (.12, .24), (.05, .28), (0, .28)], sf("lampgr", "#2fae7a", gloss=.4), "noline", 40), .012, LP); o = T.ell("lpb", (.10, .10, .11), (0, 0, .02), selflit("bulb", "#fff6c8", 1.15), c="noline"); o.parent = LP; I(rod("lpc", V((0, 0, .26)), V((0, 0, 1.8)), .012, INKT, c="noline"), 0, LP)
# ---------------- table with books, the grey model, a candle and papers
ib("tt", 2.3, .92, .07, (0, -.20, TZ - .035), WOOD_, .014); T.uv_box(bpy.data.objects["tt"], 1.1); ib("tb", 2.1, .74, .43, (0, -.20, .215), DARK_, .012); [ib(f"td{i}", .62, .03, .28, ((i - 1) * .68, -.585, .23), t_("draw", "#c07a48"), .010) for i in range(3)]; [I(T.ell(f"tk{i}", (.026,) * 3, ((i - 1) * .68, -.615, .24), GLD, c="noline"), .006) for i in range(3)]
STK = []
for i, (x, y, w, h, c, a) in enumerate(((-.84, -.22, .30, .075, 0, 12), (-.85, -.21, .27, .060, 2, -8), (-.83, -.22, .24, .055, 1, 20), (.84, -.30, .32, .07, 3, -10), (.83, -.31, .26, .06, 4, 14))): z = TZ + sum(q[2] for q in STK if q[1] == (x > 0)) ; o = ib(f"sbk{i}", w, .21, h - .006, (x, y, z + h / 2), BK[c], .008, rot=(0, 0, D2(a))); STK.append((o, x > 0, h, z + h / 2, D2(a)))
o = lathe("dls", [(0, 0), (.12, 0), (.12, .02), (.03, .05), (.018, .10), (.018, .50), (0, .50)], BRASSM, "noline", 32); o.location = (.95, .10, TZ); I(o, .009); DL_ = _em("dl"); DL_.location = (.95, .10, TZ + .44); I(lathe("dlh", [(.20, 0), (.17, .09), (.08, .17), (.03, .19), (0, .19)], sf("lampgr", "#2fae7a", gloss=.4), "noline", 40), .010, DL_); o = T.ell("dlb", (.07, .07, .075), (0, 0, .0), selflit("bulb", "#fff6c8", 1.15), c="noline"); o.parent = DL_
PAT["zgrey"] = (lambda u, z: (np.abs(z - 1.2) < .05).astype(int), ("#a4adc0", "#838ca2")); g_ = Ship("g0", pmat("zgrey"), .060, False, 33).root; g_.scale = (.022,) * 3; [ib(f"gs{s}", .03, .11, .05, (.30 + s * .10, -.44, TZ + .025), GLD, .006) for s in (-1, 1)]; [ib(f"pp{i}", .26, .19, .004, (x, y, TZ + .006 + .006 * i), CREAM, .004, rot=(0, 0, a)) for i, (x, y, a) in enumerate(((-.36, -.44, .2), (-.30, -.40, -.15)))]
MK = .036; SM_ = Ship("mz", pmat("zebra", 4096), .034, True, 49); MZ = SM_.root; MZ.scale = (MK,) * 3
P1, P2 = prof1("p1", 3), prof2("p2", 8); PP = [box(f"fl{i}", .17, .12, .003, (0, 0, 0), CREAM, .0) for i in range(5)]; [I(o, .005) for o in PP]
C3 = Cover("cblu", "#12b4d0", "#6cf0e4", seed=8); finish_uv(); tinted(()); KICKS += [(1144, .6), (1158, 1.2), (1168, .8)]
E_ = lambda f, *ks: next((k[1] for k in reversed(ks) if f >= k[0]), ks[0][1])
def anim(f):
    AMB.default_value = (1, 1, 1, 1); light((-.44, .76, -.58), 1.); LP.rotation_euler = (.03 * math.sin(f * .06), .05 * math.sin(f * .09), 0)
    tg = ss((f - 1144) / 5); arg = ss((f - 1156) / 4); pull = (.045 * math.sin((f - 1144) * .38) * (1 - arg) + .125 * math.sin((f - 1157) * .52) * arg) * tg; shk = .008 * math.sin(f * 2.3) * arg
    # ---- the model: shown proudly, then grabbed at the other end
    up = 1 - ss((f - 1132) / 12); wv = math.sin(f * .21); q = V((-.10 * (1 - tg) + pull, .10, .70 + .055 * up + .02 * wv * up + .02 * abs(pull) * 4)); MZ.location = q; MZ.rotation_euler = (.10 * up * math.sin(f * .17), -.10 * up * wv + .5 * pull * math.cos(f * .4) + shk * 3, .04 * math.sin(f * .3) * tg); bpy.context.view_layer.update(); EN = {s: [MZ.matrix_world @ V((s * a, -.55 * (1 if a > 7.5 else -1) * .8, 1.15)) for a in (9.0, 6.6)] for s in (-1, 1)}
    # ---- first professor (left), holds his end from the beginning
    nd = bump(f, 1104, 7) + bump(f, 1118, 7); P1.at(-.50 + .30 * pull, .44, 34 - 8 * up); P1.pose(f, E_(f, (1095, "dl_joy"), (1112, "laugh"), (1124, "smug"), (1141, "pt_huh"), (1149, "tn_cross"), (1157, "pc2_rage"), (1175, "pc2_yell")), armL=EN[-1][1], armR=EN[-1][0], lean=.06 - .5 * pull - .06 * arg, head_nod=.16 * nd + .05 * math.sin(f * .9) * arg, head_tilt=-.05 + .05 * math.sin(f * .2) - .08 * arg, head_yaw=.10 * math.sin(f * .13), nb=True, look=0)
    # ---- second professor: no, no, no; then takes the other end
    no = (1 - ss((f - 1136) / 6)); gr = ss((f - 1138) / 6); fg = V((.20 + .055 * math.sin(f * .75), .06, 1.06)); rs = V((.46, .08, .62)); P2.at(.50 + .30 * pull, .44, -34); P2.pose(f, E_(f, (1095, "skeptical"), (1110, "tn_cross"), (1124, "skeptical"), (1138, "angry"), (1157, "pc2_yell"), (1175, "pc2_rage")), armR=fg.lerp(EN[1][1], gr), armL=V((.78, .17, .62)).lerp(EN[1][0], gr), lean=.06 + .5 * pull - .06 * arg, head_yaw=.28 * math.sin(f * .52) * no, head_nod=.05 * math.sin(f * .9 + 1) * arg, head_tilt=.05 + .04 * math.sin(f * .17) + .08 * arg, nb=True, look=0)
    # ---- the table feels it, papers fly up
    hp = .018 * abs(math.sin((f - 1158) * .55)) * arg; [(setattr(o, "location", (o.location.x, o.location.y, z + hp * (1 + .5 * k))), setattr(o, "rotation_euler", (0, .04 * math.sin(f * .9 + k) * arg, a))) for k, (o, _s, _h, z, a) in enumerate(STK)]; g_.location = (.30, -.44, TZ + .05 + .022 + hp * 1.4); g_.rotation_euler = (0, .05 * math.sin(f * 1.1) * arg, .0)
    for i, o in enumerate(PP):
        t = f - 1156 - i * 1.5; x0, y0 = (-.36, -.42, .02, .06, .58)[i], -.46 + .04 * i; vx = (-.014, -.010, -.028, .030, .008)[i]; k = ss(t / 5); hgt = max(0, .078 * t - .0048 * t * t) if t > 0 else 0; o.location = (x0 + vx * max(0, t), y0 - .012 * max(0, t) * .6, TZ + .022 + .005 * i + hgt * (.55 + .09 * i)); o.rotation_euler = (1.1 * math.sin(max(0, t) * .24 + i) * k, 1.2 * math.sin(max(0, t) * .19 + i * 2) * k, i * .5 + .09 * max(0, t))
    # ---- camera
    cams(f, [(1095, 0, 1140, (.26, -2.95, 1.42), (.02, .4, 1.06), 46, (-.05, -2.85, 1.34), (.02, .4, 1.03), 48, 1.0, 7, V((0, .3, 1.)), .0), (1132, 18, 1174, (-.04, -2.85, 1.28), (.02, .3, 1.00), 48, (.06, -2.72, 1.22), (.02, .3, .97), 48, -1.2, 7, V((0, .3, 1.)), .0), (1168, 15, 1184, (.05, -1.7, 1.02), V((pull * .3, .05, .84)), 44, (.0, -.36, .80), V((pull * .3, .05, .775)), 34, 0, 7, V((0, .0, .75)), .0)])
    C3.set(1 - (f - 1095) / 9 if f < 1104 else 0)
if __name__ == "__main__": big_noshadow(); finish(anim)
