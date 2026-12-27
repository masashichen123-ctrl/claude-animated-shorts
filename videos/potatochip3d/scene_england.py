# "in a cookbook in 1817". 691-852 "But thin fried potato slices were already in a cookbook in 1817, before George was even born!"
# 691 = the red cover fills the picture (scene_lake ends on it). The book opens on an English kitchen table, a cook fries the same thin slices as in the drawing; a stork brings a bundle with a tiny cook's cap, looks at its watch: too early.
import os; os.environ["BLIGHT"] = "england"
from pkit import *; from pkit import _em, _hull, _cyl, _solid
TZ = .70; R0 = TZ + .041
# ================================================================ kitchen: plaster wall with a real window hole, beams, hearth, flagstones
def plaster(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ffe2ae"); R = random.Random(8)
    for i in range(26): x, y, r = R.uniform(0, w), R.uniform(0, h), R.uniform(40, 130); d.ellipse((x - r, y - r * .5, x + r, y + r * .5), fill=R.choice(("#ffe8bc", "#fbd99e", "#ffe5b4")))
    for x, y in ((130, 160), (620, 700), (820, 330)):
        for k in range(5): X, Y = x + (k % 3) * 62 + (k // 3) * 30, y + (k // 3) * 36; d.rounded_rectangle((X, Y, X + 54, Y + 28), 7, fill=("#e08a62", "#d87850", "#ea9a70")[k % 3], outline="#a8583a", width=4)
def flags(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#7a6a80"); R = random.Random(3)
    for j in range(4):
        for i in range(-1, 4): x, y = (i + .5 * (j % 2)) * w / 4 * 1.0, j * h / 4; d.rounded_rectangle((x + 6, y + 6, x + w / 4 - 6, y + h / 4 - 6), 22, fill=("#b8a4a8", "#a898a6", "#c4b0aa", "#b09cac")[(i * 3 + j) % 4])
WL = tn("en_w", "#ffffff", tex=tex("en_plas", (1024, 1024), plaster)); FM = tn("en_f", "#ffffff", tex=tex("en_flag", (1024, 1024), flags)); WY = 2.1; HX0, HX1, HZ0, HZ1 = -1.02, -.02, 1.36, 2.36
def wl(n, x0, x1, z0, z1): o = T.box(n, (x1 - x0, .24, z1 - z0), ((x0 + x1) / 2, WY + .12, (z0 + z1) / 2), WL, c="noline"); T.uv_box(o, 1.5)
wl("w0", -4.5, HX0, -.05, 4.2); wl("w1", HX1, 4.5, -.05, 4.2); wl("w2", HX0 - .02, HX1 + .02, -.05, HZ0); wl("w3", HX0 - .02, HX1 + .02, HZ1, 4.2); floor("fl", -4.5, 4.5, -5., WY + .1, FM, 1.7)
FRM = lattice("wfr", [(HX0 - .10, HX0 + .02), (HX1 - .02, HX1 + .10)], [(HZ0 - .10, HZ0 + .02), (HZ1 - .02, HZ1 + .10)], WY - .06, WY + .05, WOODL, .010); ib("wsl", 1.36, .26, .06, (-.52, WY - .10, HZ0 - .12), WOODL, .012, .010)
def sky(d, S):
    w, h = S; gradient(d, S, "#5ab0ff", "#a8dcff", "#e8f8ff"); K_ = "#fffdf6"
    for x, y, r in ((.20, .25, 60), (.28, .22, 80), (.37, .26, 56), (.66, .12, 50), (.74, .10, 66), (.82, .13, 46)): d.ellipse((x * w - r, y * h - r * .7, x * w + r, y * h + r * .7), fill=K_)
    for cx, cy, rx, ry, c in ((.2, 1.05, .5, .42, "#8ad06a"), (.8, 1.08, .5, .50, "#6abf5a"), (.5, 1.16, .7, .42, "#4fae52")): d.ellipse(((cx - rx) * w, (cy - ry) * h, (cx + rx) * w, (cy + ry) * h), fill=c)
    X, Y = .63 * w, .60 * h; d.rectangle((X, Y - 70, X + 46, Y + 40), fill="#e8d8c0", outline="#6a5a6a", width=5); d.polygon([(X - 8, Y - 70), (X + 23, Y - 170), (X + 54, Y - 70)], fill="#7a8ac0", outline="#6a5a6a"); d.rectangle((X + 46, Y - 30, X + 140, Y + 40), fill="#f4e6cc", outline="#6a5a6a", width=5)
picture("sky", tex("en_sky", (1200, 1200), sky), 5.4, 5.4, (-.70, 6.6, 2.2), d=.02)
for s, x in ((-1, HX0 - .06), (1, HX1 + .06)):        # casements, folded back against the wall
    e = _em(f"cs{s}"); e.location = (x, WY - .085, (HZ0 + HZ1) / 2); e.rotation_euler = (0, 0, s * .22); A(e, lattice(f"csl{s}", [(min(0, s * .46), min(0, s * .46) + .05), (min(0, s * .46) + .205, min(0, s * .46) + .255), (min(0, s * .46) + .41, min(0, s * .46) + .46)], [(-.50, -.44), (-.03, .03), (.44, .50)], -.02, .02, WOODK, .008), None); q = T.box(f"csg{s}", (.40, .010, .92), (s * .23, 0, 0), T.flat("en_glass", "#bfe6ff", .95), c="noline"); q.parent = e; q.visible_shadow = False
[ib(f"bm{i}", .20, .22, 4.4, (x, WY - .03, 2.1), WOODK, .02, .012) for i, x in enumerate((-1.95, 2.55))]; ib("bmt", 9, .30, .24, (0, WY - .10, 3.04), WOODK, .02, .013); [ib(f"bmc{i}", .20, 3.4, .22, (x, .75, 3.26), WOODK, .02, .013) for i, x in enumerate((-1.2, .35, 1.9))]
# hearth on the right with a fire and a kettle
STO = tn("en_st", "#ffffff", tex=P.asphalt("en_stone", "#c89a88")); HR_ = 1.25
for s in (-1, 1): ib(f"hs{s}", .26, .46, 1.36, (HR_ + s * .62, WY - .20, .66), mk("stn", "#d8a890", shade=(.66, .54, .70)), .02, .012)
ib("hst", 1.66, .56, .26, (HR_, WY - .22, 1.44), mk("stn2", "#c88f78", shade=(.66, .54, .70)), .02, .012); ib("hsm", 1.80, .66, .07, (HR_, WY - .24, 1.60), WOODK, .012, .010); ib("hsc", 1.16, .40, 1.6, (HR_, WY - .10, 2.42), mk("stn", "#d8a890"), .02, .012); T.box("hso", (1.04, .10, 1.34), (HR_, WY - .02, .64), T.flat("en_sooth", "#3a2038", 1.), c="noline")
FI = []
for i, (x, k) in enumerate(((-.20, .9), (-.02, 1.25), (.17, 1.0), (.30, .7))):
    r = _em(f"fi{i}"); r.location = (HR_ + x, WY - .26, .15)
    for j, (q, c) in enumerate(((1, "#ff6a1e"), (.70, "#ffb52a"), (.42, "#fff0a0"))): o = lathe(f"fi{i}_{j}", [(a * q * 1.5, b * q * 1.5) for a, b in [(0, 0), (.055, .015), (.085, .07), (.070, .14), (.035, .22), (0, .30)]], T.flat("en_fl" + c[1:], c, 1.15), "noline", 16, smooth=True); o.parent = r; o.location = (0, -.014 * j, .005 * j); o.visible_shadow = False
    r["s"] = k; FI.append(r)
[ir(f"lg{i}", (HR_ - .36 + .05 * i, WY - .34 + .12 * i, .07 + .05 * i), (HR_ + .36, WY - .20 - .06 * i, .09), .055, WOODD, .009) for i in range(2)]; glow("fig", (HR_, WY - .62, .40), .8, "#ff9a3a", .40)
ir("kh", (HR_, WY - .28, 1.34), (HR_, WY - .28, .98), .012, INKT, 0); lth("kt", [(0, 0), (.13, .01), (.17, .08), (.16, .17), (.10, .21), (.03, .22), (.02, .26), (0, .26)], IRONP, (HR_, WY - .28, .74), .010)
# mantel shelf and wall: copper pans, plates, onions
COP = mk("copr", "#f08a4a", shade=(.66, .48, .60), gloss=.6)
for i, x in enumerate((.32, .60)): lth(f"cp{i}", [(0, 0), (.13 - .02 * i, 0), (.14 - .02 * i, .05), (.12 - .02 * i, .05), (.11 - .02 * i, .015), (0, .015)], COP, (x + .02, WY - .015, 1.98), .009, None, 36, True, X90); ir(f"cph{i}", (x + .02, WY - .05, 2.10 - .02 * i), (x + .02, WY - .05, 2.36), .014, IRONP, .007)
for i, x in enumerate((.72, 1.06, 1.42, 1.76)): q = plate(f"mp{i}", .13, .007, (GOLD, PLTB)[i % 2]); q.location = (x, WY - .20, 1.775); q.rotation_euler = (math.pi / 2 - .16, 0, 0)
for i in range(6): T.ell(f"on{i}", (.062, .058, .060), (-1.45 + .035 * (-1) ** i, WY - .10, 2.36 - .10 * i), mk("oni", "#e8a24a", shade=(.70, .50, .62), gloss=.4), c="noline", seg=20, rings=14); _hull(bpy.data.objects[f"on{i}"], .008, taper=0)
ir("ons", (-1.45, WY - .10, 2.70), (-1.45, WY - .10, 1.82), .010, WOODD, 0)
# ================================================================ table
ib("tt", 2.9, .80, .06, (.30, .02, TZ - .03), WOODL, .014, .010); ib("tta", 2.66, .60, .13, (.30, .02, TZ - .11), WOODK, .010, .009); [ib(f"tl{i}{j}", .12, .12, TZ - .10, (.30 + i * 1.24, .02 + j * .26, (TZ - .10) / 2 - .02), WOODK, .014, .009) for i in (-1, 1) for j in (-1, 1)]
st = bookstand("bs", 1.06); st.location = (-.25, -.01, TZ + .002); BK = OldBook("bk", True); BK.root.location = (0, -.02, R0)
bk_ = lathe("bsk", [(0, 0), (.13, 0), (.17, .10), (.175, .115), (.155, .115), (0, .07)], mk("bask", "#d8944a", shade=(.62, .48, .64)), "noline", 30, smooth=True); bk_.location = (1.22, -.02, TZ + .003); _hull(bk_, .009, taper=0)
for i, (x, y, z) in enumerate(((-.07, .0, .13), (.07, .02, .135), (.0, -.06, .15), (.01, .05, .20))): q = potato(f"po{i}", .062); q.location = (1.22 + x, -.02 + y, TZ + z); q.rotation_euler = (0, .3 * i, i * 1.3)
# brazier, pan, slices
PN = V((.66, -.06, TZ + .125)); lth("br", [(0, 0), (.10, 0), (.11, .02), (.06, .035), (.07, .055), (.125, .09), (.13, .112), (.115, .112), (0, .08)], IRONP, (PN.x, PN.y, TZ + .002), .008); FL = [T.ell(f"cl{i}", (.018, .018, .026), (0, 0, 0), T.flat("en_coal", "#ff8a2a"), c="noline", seg=10, rings=8) for i in range(8)]
PAN = _em("pan"); PANM = mk("panm", "#4a4a6a", shade=(.56, .54, .80), gloss=.6); A(PAN, lathe("panb", [(0, 0), (.125, 0), (.160, .045), (.153, .045), (.120, .012), (0, .012)], PANM, "noline", 44), .008); A(PAN, tubeobj("panh", [V((.145, .02, .036)), V((.23, .06, .060)), V((.32, .10, .072))], .014, WOODD, 0), .006); PH = V((.29, .087, .069)); o = lathe("oil", [(0, 0), (.124, 0), (.124, .004), (0, .004)], mk("oil", "#ffd24a", gloss=.6), "noline", 36); o.parent = PAN; o.location = (0, 0, .013); o.visible_shadow = False
SL = [chip(f"sl{i}", i, .050) for i in range(12)]; R_ = random.Random(6); SP = [(V((.092 * math.sqrt((i + .4) / 12) * math.cos(i * 2.4), .092 * math.sqrt((i + .4) / 12) * math.sin(i * 2.4), .030 + .005 * i)), R_.uniform(0, 6)) for i in range(12)]
FO = _em("fo"); A(FO, tubeobj("foh", [V((.09, 0, 0)), V((-.07, 0, 0))], .008, WOODK, 0), .005); A(FO, lattice("fot", [(-.150, -.068)], [(-.018, -.011), (-.0035, .0035), (.011, .018)], -.003, .003, SILV, .0035), None); A(FO, box("fob", .012, .008, .040, (-.066, 0, 0), SILV, .002), .0035); HC = chip("hc", 1, .060)
SIZ = [puffball(f"siz{i}", [(0, 0, 0, .6), (.42, .1, -.06, .42), (-.40, 0, -.05, .42)], mk("steam", "#ffffff", shade=(.80, .80, .95)), .09, 1., 14) for i in range(6)]; [setattr(o, "visible_shadow", False) for o in SIZ]
# ================================================================ the cook: mob cap, 1810s
CO = Act(Char("co", shirt="#3f6fe0", hair="#b0602c", hair_style="none"), 6)
def mobcap(ch):
    e = _em("mob"); e.parent = ch.head; e.location = (0, .015, RZ * .60); m = mk("mobc", "#fffdf4", shade=(.78, .76, .92)); B = RX * .93
    o = lathe("mobl", [(0, .215), (B * .5, .205), (B * .95, .155), (B * 1.12, .085), (B * 1.02, .030), (B * 1.03, .012), (B * 1.24, -.018), (B * 1.26, -.030), (B * 1.0, -.012), (0, -.012)], m, "noline", 84, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = ss((v.co.xy.length - B * 1.04) / .04) if v.co.z < .02 else 0; v.co.z += .014 * math.sin(a * 16) * k; q = 1 + .025 * math.sin(a * 12) * (v.co.z > .05); v.co.x *= q; v.co.y *= q
    A(e, o, .010); A(e, lathe("mobr", [(B * 1.02, .008), (B * 1.055, .010), (B * 1.055, .046), (B * 1.02, .046)], mk("mobr", "#ff5f7e"), "noline", 60, smooth=True), .005); e.rotation_euler = (-.06, 0, 0)
mobcap(CO.ch); skirt(CO.ch, "#3f6fe0"); apron(CO.ch, "#fffaf0")
# ================================================================ the stork
class Stork:
    """root = hip (top of the legs), looks to +x; put(...) sets everything"""
    LEG = .20
    def __init__(s):
        W_ = mk("stkw", "#ffffff", shade=(.76, .78, .96)); BL = mk("stkb", "#3a3560", shade=(.58, .54, .80)); OR = mk("stko", "#ff7a2a", shade=(.74, .48, .56), gloss=.3); s.root = _em("sk"); s.body = _em("skb"); s.body.parent = s.root
        bm = T.bm_sphere(1, 36, 24)
        for v in bm.verts: x, y, z = v.co; t = clamp((-x - .2) / .8); v.co = V((x * .185, y * .108 * (1 - .55 * t), z * .115 * (1 - .60 * t) + .045 * x + .03 * t))
        A(s.body, T.mesh_obj("skbd", bm, W_, "noline"), .010); o = T.ell("sktl", (.075, .045, .022), (-.215, 0, -.012), BL, c="noline", seg=20, rings=12); o.rotation_euler = (0, .15, 0); A(s.body, o, .009)
        s.neck = Tube("skn", 12, .034, W_, .010, 12); s.hd = _em("skh"); A(s.hd, T.ell("skhd", (.078, .066, .068), (0, 0, 0), W_, c="noline", seg=26, rings=18), .010)
        bk = lathe("skbk", [(0, 0), (.032, 0), (.024, .08), (.010, .20), (0, .215)], OR, "noline", 18, smooth=True); bk.rotation_euler = (0, math.pi / 2, 0); bk.location = (.055, 0, -.008); A(s.hd, bk, .008); s.ey = []
        for q in (-1, 1): A(s.hd, T.ell(f"ske{q}", (.027, .014, .030), (.026, q * .056, .020), mk("skew", "#ffffff", shade=(.9, .9, 1.)), c="noline", seg=18, rings=12), .005); p = T.ell(f"skp{q}", (.012, .006, .015), (.032, q * .0705, .018), INKT, c="noline", seg=12, rings=8); p.parent = s.hd; s.ey.append((p, q))
        s.wg = []
        for q in (-1, 1):
            w = _em(f"skw{q}"); w.parent = s.body; w.location = (.045, q * .085, .045); w.rotation_mode = "QUATERNION"; bm = T.bm_sphere(1, 34, 16)
            for v in bm.verts: x, y, z = v.co; t = (y + 1) / 2; X = x * (.095 - .035 * t) * (1 + .10 * math.sin(t * 26) * t); v.co = V((X - .05 * t * t, t * .40, z * .015))
            o = T.mesh_obj(f"skwm{q}", bm, W_, "noline"); o.data.materials.append(BL)
            for p in o.data.polygons: p.material_index = int(p.center.y > .235)
            if q < 0:
                for v in o.data.vertices: v.co.y *= -1
                o.data.flip_normals()
            A(w, o, .009); s.wg.append((w, q))
        s.lg = []
        for q in (-1, 1): l = _em(f"skl{q}"); l.parent = s.root; l.location = (0, q * .040, 0); A(l, rod(f"sklr{q}", V((0, 0, .03)), V((0, 0, -s.LEG)), .011, OR, c="noline"), .006); A(l, T.ell(f"sklk{q}", (.018,) * 3, (0, 0, -.10), OR, c="noline", seg=12, rings=8), .005); [A(l, rod(f"sklt{q}{k}", V((0, 0, -s.LEG + .004)), V((.050 * math.cos(k), .050 * math.sin(k), -s.LEG + .002)), .009, OR, c="noline"), .005) for k in (-.6, .0, .6, 3.14)]; s.lg.append((l, q))
    def put(s, p, pitch, yaw, headp, headr, wings, legs, eye=(0, 0)):
        """p = hip; headp = head in body space; headr = (roll, pitch, yaw); wings = ((elevation, forward sweep, pitch) right, left); legs = angle back"""
        s.root.location = p; s.root.rotation_euler = (0, 0, yaw); s.body.rotation_euler = (0, pitch, 0); s.body.location = (0, 0, .085); upd(); M_ = s.body.matrix_world; a = V((.125, 0, .055)); h = V(headp); s.M = M_
        P_ = [a, a + V((.06, 0, .05)), h + V((-.055, 0, -.10)), h + V((-.012, 0, -.02))]; b = lambda u: P_[0] * (1 - u) ** 3 + P_[1] * 3 * u * (1 - u) ** 2 + P_[2] * 3 * u * u * (1 - u) + P_[3] * u ** 3; s.neck.set([M_ @ b(i / 11) for i in range(12)])
        s.hd.matrix_world = M_ @ Matrix.Translation(h) @ Euler(headr).to_matrix().to_4x4()
        for (w, q), (el, sw, pt) in zip(s.wg, wings): w.rotation_quaternion = Quaternion((0, 0, 1), -q * sw) @ Quaternion((1, 0, 0), q * el) @ Quaternion((0, 1, 0), pt)
        for l, q in s.lg: l.rotation_euler = (0, legs, 0)
        for e, q in s.ey: e.location = (.032 + .009 * eye[0], q * .0705, .018 + .010 * eye[1])
        upd()
    def tip(s, i, d=.385): w, q = s.wg[i]; return w.matrix_world @ V((-.05, q * d, 0))
    def beak(s): return s.hd.matrix_world @ V((.225, 0, -.010))
SK = Stork()
BU = _em("bu"); CLO = mk("buc", "#8fd0ff", shade=(.66, .62, .90)); A(BU, lathe("bub", [(0, -.235), (.055, -.225), (.090, -.175), (.092, -.125), (.060, -.075), (.022, -.038), (.012, -.010), (.034, .022), (.020, .026), (0, .006)], CLO, "noline", 34, smooth=True), .009)
BB = _em("bb"); BB.parent = BU; BB.location = (0, -.052, -.120); A(BB, T.ell("bbh", (.056, .052, .053), (0, 0, 0), mk("bbw", "#fbf8f4", shade=(.86, .84, .93)), c="noline", seg=26, rings=18), .007); [setattr(T.ell(f"bbe{q}", (.006, .004, .009), (q * .020, -.0505, -.002), INKT, c="noline", seg=10, rings=8), "parent", BB) for q in (-1, 1)]; [setattr(T.ell(f"bbc{q}", (.011, .003, .007), (q * .034, -.041, -.020), T.flat("bbch", "#ff9a9a"), c="noline", seg=12, rings=8), "parent", BB) for q in (-1, 1)]
q = tubeobj("bbs", [V((-.011, -.0505, -.020)), V((0, -.0515, -.026)), V((.011, -.0505, -.020))], .0032, INKT, 0); q.parent = BB; A(BB, lathe("bbcp", [(0, .062), (.030, .060), (.050, .046), (.052, .030), (.044, .014), (.043, 0), (0, 0)], mk("mobc", "#fffdf4"), "noline", 30, smooth=True), .006); bpy.data.objects["bbcp"].location = (0, .002, .030); bpy.data.objects["bbcp"].rotation_euler = (.12, .10, 0)
WT = _em("wt"); A(WT, _cyl("wtb", .062, .022, (0, 0, 0), GOLD, X90), .007); A(WT, torus("wtr", .017, .005, (0, 0, .078), X90, GOLD, c="noline", seg=20, rs=8), .004)
def dial(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fffdf0"); [d.line((w / 2 + w * .36 * math.sin(a), h / 2 - h * .36 * math.cos(a), w / 2 + w * .45 * math.sin(a), h / 2 - h * .45 * math.cos(a)), fill="#3a2f5a", width=16) for a in [TAU * i / 12 for i in range(12)]]
q = _cyl("wtd", .052, .005, (0, -.0125, 0), T.toon("en_dial", "#ffffff", tex=tex("en_dialp", (256, 256), lambda d, S: d.rectangle((0, 0, *S), fill="#fffdf0"))), X90); q.parent = WT
for i in range(12): a = TAU * i / 12; o = box(f"wtk{i}", .004, .004, .010, (.043 * math.sin(a), -.0165, .043 * math.cos(a)), INKT, 0); o.rotation_euler = (0, a, 0); o.parent = WT
HN = []
for i, (L, r, c) in enumerate(((.026, .0036, INKT), (.036, .0028, mk("en_red", "#e8303a")))): e = _em(f"wh{i}"); e.parent = WT; e.location = (0, -.0185 - .004 * i, 0); o = box(f"whb{i}", r * 2, .003, L, (0, 0, L / 2 - .004), c, 0); o.parent = e; HN.append(e)
CHN = Tube("chn", 16, .0055, GOLD, .003, 6)
finish_uv()
# ================================================================ camera
Bz = R0
KC = [(689, (0, -.70, Bz + .347), (0, -.06, Bz + .333), 47), (691, (0, -.735, Bz + .350), (0, -.06, Bz + .335), 47), (702, (-.01, -1.25, Bz + .43), (-.01, -.05, Bz + .34), 47), (714, (.01, -1.72, Bz + .50), (.01, -.05, Bz + .35), 47), (728, (.07, -1.78, Bz + .50), (.06, -.05, Bz + .36), 47), (748, (.37, -2.62, 1.46), (.35, .1, 1.09), 47), (776, (.34, -2.42, 1.40), (.33, .1, 1.09), 47), (798, (.31, -2.60, 1.48), (.30, .2, 1.17), 47), (816, (.22, -2.98, 1.70), (.22, .3, 1.45), 47), (838, (.27, -2.66, 1.76), (.27, .2, 1.50), 47), (853, (.28, -2.50, 1.80), (.28, .1, 1.54), 47)]
PER = V((-.10, .02, R0 + .692 + Stork.LEG))           # standing on top of the open book
FLY = [(788, V((-.78, 6.2, 4.3))), (798, V((-.72, 5.4, 2.75))), (806, V((-.62, 3.8, 2.02))), (814, V((-.52, 2.1, 1.72))), (822, V((-.38, .85, 2.06))), (830, V((-.14, .06, PER.z + .10))), (833, PER), (900, PER)]
def fly(f):
    F_ = [k[0] for k in FLY]; i = max(0, min(len(FLY) - 2, max([j for j in range(len(FLY)) if FLY[j][0] <= f] or [0]))); a, b = FLY[i], FLY[i + 1]; u = clamp((f - a[0]) / (b[0] - a[0])); tan = lambda j: V((0, 0, 0)) if j >= 6 else (FLY[min(j + 1, 6)][1] - FLY[max(j - 1, 0)][1]) / (F_[min(j + 1, 6)] - F_[max(j - 1, 0)]); h = b[0] - a[0]; return a[1] * (2 * u ** 3 - 3 * u * u + 1) + tan(i) * h * (u ** 3 - 2 * u * u + u) + b[1] * (3 * u * u - 2 * u ** 3) + tan(i + 1) * h * (u ** 3 - u * u)
KICKS += [(833, .35)]
def anim(f):
    C.ARM_L = .235; BK.open(1.02 * eo(clamp((f - 697) / 21), 2.2) - .02 * ss((f - 716) / 6))
    # pan on the coals, slices hop
    a = f - 691; sh = (.016 * math.sin(a * .62)) * (1 - ss((f - 742) / 8) * (1 - ss((f - 782) / 8))) * (1 - ss((f - 806) / 6)); PAN.location = PN + V((sh, 0, .010 * abs(math.sin(a * .62)) * abs(sh) / .016)); upd()
    for i, (o, (p, w)) in enumerate(zip(SL, SP)):
        hp = max(0, math.sin(a * .62 + i * 1.9)) ** 2 * (.06 + .03 * (i % 3)) * abs(sh) / .016 * clamp(abs(sh) * 200); put(o, PAN.matrix_world @ (p + V((0, 0, hp))), (.22 * math.sin(i * 2.) + hp * 9 * math.sin(i), .2 * math.cos(i * 3.), w))
    for i, o in enumerate(FL): t = TAU * i / 8; o.location = (PN.x + .088 * math.cos(t), PN.y + .088 * math.sin(t), TZ + .112); o.scale = V((1, 1, 1)) * (.85 + .2 * math.sin(a * 1.1 + i * 2))
    for i, o in enumerate(SIZ): u = ((a + i * 3.4) % 20) / 20; o.location = PN + V((.10 * math.cos(i * 2.2), .03 * math.sin(i * 2.2) - .02, .07 + .20 * u)); show(o, .042 * (.4 + u) * min(1, u * 6) * (1 - ss((u - .55) / .45)))
    for i, r in enumerate(FI): k = r["s"]; r.scale = (k * (1 + .06 * math.sin(a * .9 + i)), k, k * (1 + .16 * math.sin(a * .7 + i * 2.1)))
    # the cook: fries, spears a slice, holds it next to the drawing, nods; the stork makes her look up
    CO.at(.66, .43, 0); gr = PAN.matrix_world @ PH; hy = 0.; nod = .10
    rest = V((.44, .10, TZ + .10)); fk = V((.50, -.02, TZ + .25)); cmp_ = V((.440, .0, 1.115)); eat = V((.60, .15, 1.045))
    u0 = ss((f - 728) / 9); u1 = ss((f - 739) / 9); hp = rest.lerp(fk, u0).lerp(cmp_, u1); hp.z += .05 * math.sin(math.pi * u1) + .006 * math.sin(a * .2) * u1; dn = ss((f - 786) / 11); hp = hp.lerp(V((.455, .10, TZ + .30)), dn); hp.z += .012 * bump(f, 760, 5) + .012 * bump(f, 775, 5)
    sp = f >= 735; tw = lerp(.9, 0, u1) if f >= 735 else lerp(.35, .9, u0); FO.location = hp; FO.rotation_euler = (0, -tw, 0); upd(); tipw = FO.matrix_world @ V((-.125, -.012, 0))
    in_ = PAN.matrix_world @ V((-.05, -.02, .072)); g_ = ss((f - 733) / 3); put(HC, in_.lerp(tipw + V((-.03, 0, 0)), g_) if f < 736 else tipw + V((-.03, 0, 0)), (lerp(.2, math.pi / 2, ss((f - 734) / 9)), .15, 0)); show(HC, .058)
    hy = -.55 * ss((f - 742) / 7) * (1 - ss((f - 786) / 8)); look = -1 if 744 <= f < 756 or 762 <= f < 772 else 0; nod = .12 * (1 - ss((f - 740) / 6)) + .10 * ss((f - 788) / 6) * (1 - ss((f - 806) / 5)) + .12 * bump(f, 776, 5)
    up = ss((f - 814) / 7); hy += -.40 * up; nod += -.30 * up; lift_ = ss((f - 816) / 8); gL = V(gr) + V((0, .016, .012))
    ex = pick(f, "smile", (738, "cc_shine"), (752, "happy"), (772, "grin"), (788, "smile"), (812, "pt_huh"), (820, "tn_awe"), (842, "pt_ooh"))
    CO.pose(f, ex, armL=gL.lerp(V((1.00, .20, 1.08)), lift_), armR=hp + V((.045, .010, 0)) if True else None, head_yaw=hy, head_nod=nod, look=look, bob=.006 * math.sin(a * .35) + .02 * bump(f, 818, 4), head_tilt=.05 * math.sin(a * .12))
    # ---------------- the stork
    p = fly(f); l = ss((f - 824) / 8); fl = 1 - ss((f - 830) / 6); ph = (f - 800) * .62; el = (.15 + .85 * math.sin(ph)) * fl + (1 - fl) * -1.32; pit = lerp(-.10, .10, l) - .35 * bump(f, 828, 6); legs = lerp(1.35, 0, ss((f - 820) / 9)); yaw = lerp(-math.pi / 2, -.18, ss((f - 818) / 13)); dip = -.030 * bump(f, 835, 3)
    lk = ss((f - 834) / 6); sho = bump(f, 844, 4); hd = V((.155, 0, .30)).lerp(V((.250, 0, .125)), 1 - l) + V((-.012, 0, -.018)) * lk + V((-.02, 0, .045)) * ss((f - 840) / 3); nr = (-.10 * lk, .10 * (1 - l) + .30 * lk - .16 * ss((f - 840) / 3), .0)
    wr = (lerp(el, -.22, lk), .95 * lk + 0, lerp(.0, -.2, lk)); wl_ = (el, 0, 0) if lk <= 0 else (lerp(el, -1.32, 1), .0, 0)
    SK.put(p + V((0, 0, dip)), pit, yaw, hd, nr, (wr, wl_), legs, (-.4 * lk + 1.2 * lk, -.9 * lk + .7 * ss((f - 840) / 3)))
    # watch on its chain round the neck: hangs on the chest, the wing lifts it up in front of the eye
    nk = SK.M @ V((.150, -.0, .105)); hang = SK.M @ V((.185, -.055, -.010)); hang.z -= .03; tp = SK.tip(0) + V((.02, -.035, .055)); wp = hang.lerp(tp, ss((f - 834) / 5)); sw = .25 * math.sin(ph) * fl; WT.location = wp; WT.rotation_euler = (0, sw, 0); upd(); rg = WT.matrix_world @ V((0, 0, .095))
    A_, B_ = SK.M @ V((.165, .0, .115)), rg; CHN.set([A_.lerp(B_, i / 15) + V((0, -.050 * math.sin(math.pi * i / 15) * (1 - .3 * lk), -.035 * math.sin(math.pi * i / 15))) for i in range(16)]); HN[0].rotation_euler = (0, .9 + .01 * a, 0); HN[1].rotation_euler = (0, a * .16, 0)
    # bundle hangs from the beak
    b = SK.beak(); BU.location = b + V((-.012, 0, -.012)); BU.rotation_euler = (.55 * (1 - ss((f - 818) / 14)) * 0 + .06 * math.sin(a * .3), .20 * math.sin((f - 830) * .42) * math.exp(-max(0, f - 830) * .07) + .05 * math.sin(a * .31), 0)
    vis = f >= 788; [on(o, vis) for o in (SK.root, SK.hd, BU, WT)]; [on(o, vis) for o in (SK.neck.a.o, SK.neck.b.o, CHN.a.o, CHN.b.o)]
    camk(f, KC, 10, V((0, -.05, 1.1)) if f < 730 else V((.3, .1, 1.1)).lerp(V((.05, 0, 1.6)), ss((f - 808) / 14)))
run2(anim)
