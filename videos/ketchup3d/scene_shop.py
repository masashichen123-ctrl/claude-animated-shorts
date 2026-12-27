# The shop in the evening. 324-442 "Soon, you could even buy tomato pills. And people went crazy for them."
# 324 begins inside the red of a pill (scene_doctor ends in tomato red), 442 ends in the red of a pill that flies into the lens (scene_stalls begins on a pill).
import os; os.environ["BLIGHT"] = "shop"
from town import *; from mkit import _em, _hull, _cyl
DROP, LAND, CRAZY, END = 354, 361, 403, 442
YW = 2.2; CY = .55; CZ = .78; JR, JH = .32, .74
# ---------------- shop
PAP = tn("sh_wall", "#ffffff", tex=tex("sh_pap", (1024, 1024), lambda d, S: flowers(d, S, "#2f9a9a", "#38a8a6", "#ffd25a", "#ff7a5a", "#1f7a80", 4))); WD, WDL, WDD = mk("shwd", "#b8653a", shade=(.60, .48, .66), gloss=.15), mk("shwl", "#e0985a", shade=(.66, .50, .64)), mk("shwk", "#7a3f34", shade=(.58, .48, .70))
floor("shf", -4.2, 4.2, -6.5, YW + .2, tn("sh_floor", "#ffffff", tex=boards("shfl", "#d88a50", "#7a4030")))
WX, WZ0, WZ1 = 1.22, .92, 2.16
for n, x0, x1, z0, z1 in (("a", -4.2, -WX, 0, 4.8), ("b", WX, 4.2, 0, 4.8), ("c", -WX, WX, WZ1, 4.8), ("d", -WX, WX, 0, WZ0)): o = T.box("shw" + n, (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, YW + .08, (z0 + z1) / 2), PAP, c="noline"); T.uv_box(o, 1.7)
lattice("shwn", [(-WX - .11, -WX + .01), (-.025, .025), (WX - .01, WX + .11)], [(WZ0 - .10, WZ0 + .01), (WZ1 - .012, WZ1 + .11)], YW - .09, YW + .10, WDL, .011); ib("shws", WX * 2 + .5, .26, .06, (0, YW - .13, WZ0 - .12), WDL, .012, .009)
for n, x0, x1 in (("l", -4.2, 4.2),): ib("shda" + n, x1 - x0, .07, .74, ((x0 + x1) / 2, YW - .02, .37), WD, .0, .008); [ib(f"shdp{i}", .50, .04, .48, (-3.6 + .62 * i, YW - .07, .38), WDL, .012, .007) for i in range(12) if True]; ib("shdb", 8.4, .12, .14, (0, YW - .06, .07), WDD, .01, .008)
ib("shcn", 8.4, .28, .22, (0, YW - .08, 4.35), WDL, .03, .011); [ib(f"shbm{i}", .16, 6., .20, (x, -.9, 4.15), WDD, .01, .012) for i, x in enumerate((-2.0, 0, 2.0))]
framed("shsg", pill_pic(), 1.02, .60, (0, YW, 2.88), "#ffc23a"); [cloth(f"shcu{s}", s * 1.52 - .20, s * 1.52 + .20, YW - .20, .80, 2.44, 3, .035, mk("shcur", "#ff8a3a", shade=(.70, .48, .60)), .009) for s in (-1, 1)]; hrod("shcr", V((-1.85, YW - .20, 2.47)), V((1.85, YW - .20, 2.47)), .032, GLD2, .013)
# shelves with jars left and right
R1 = random.Random(6)
for s in (-1, 1):
    for j, z in enumerate((1.02, 1.62, 2.22, 2.82)):
        ib(f"shs{s}{j}", 1.35, .30, .06, (s * 2.55, YW - .17, z), WDL, .01, .008); x = s * 2.55 - .52
        for i in range(5):
            c = ("#ffcf3a", "#4fb8f0", "#ff7a9a", "#7ad06a", "#b88af0", "#ff9a4a")[(i * 2 + j + (s > 0)) % 6]; r = R1.uniform(.07, .10); h = R1.uniform(.20, .34); lth(f"shj{s}{j}{i}", [(0, 0), (r, 0), (r, h * .72), (r * .6, h * .84), (r * .6, h * .90), (0, h * .90)], mk("shj" + c[1:], c, gloss=.6), (x + .26 * i, YW - .17, z + .034), .007, None, 24); lth(f"shk{s}{j}{i}", [(0, h * .88), (r * .72, h * .88), (r * .72, h), (0, h)], WDD, (x + .26 * i, YW - .17, z + .034), .005, None, 20)
    ib(f"shch{s}", 1.35, .36, .92, (s * 2.55, YW - .20, .44), WD, .01, .010); [(ib(f"shdr{s}{i}{j}", .38, .04, .23, (s * 2.55 - .43 + .43 * i, YW - .395, .20 + .28 * j), WDL, .012, .007), T.ell(f"shkn{s}{i}{j}", (.022,) * 3, (s * 2.55 - .43 + .43 * i, YW - .43, .20 + .28 * j), GOLD, c="noline", seg=12, rings=8)) for i in range(3) for j in range(3)]
# counter
ib("cnb", 3.0, .60, .72, (0, .70, .36), WD, .01, .011); ib("cnt", 3.16, .74, .065, (0, .69, CZ - .034), WDL, .015, .010); [ib(f"cnp{i}", .50, .04, .46, (-1.16 + .58 * i, .385, .38), mk("shpn", "#2f9a9a"), .012, .008) for i in range(5)]
ib("cr0", .36, .28, .26, (.98, .74, CZ + .13), GLD2, .02, .009); lth("crb", [(0, 0), (.05, 0), (.045, .03), (.02, .05), (0, .05)], GLD2, (.98, .74, CZ + .26), .006)
pendant("shp1", (-1.35, .2, 3.0), 1.2, "#ffc23a", 1.3); pendant("shp2", (1.35, .2, 3.0), 1.2, "#ffc23a", 1.3)
# giant jar
j = _em("jr"); j.location = (0, CY, CZ); GL = T.flat("sh_glass", "#d8f4ff", 1., .14); g = lathe("jrg", [(JR * .98, .02), (JR, .06), (JR, JH * .84), (JR * .86, JH * .95), (JR * .84, JH)], GL, "noline", 56, smooth=True); g.parent = j; g.visible_shadow = False
A(j, lathe("jrb", [(0, 0), (JR * 1.02, 0), (JR * 1.04, .03), (JR * 1.0, .055), (0, .055)], mk("jrb", "#bfe6f4", gloss=.6), "noline", 56), .010); A(j, torus("jrr", JR * .85, .028, (0, 0, JH), (0, 0, 0), mk("jrb", "#bfe6f4", gloss=.6), c="noline", seg=56, rs=10), .009)
for s in (-1, 1): q = tubeobj(f"jre{s}", [V((s * JR * 1.005, -.02, .06)), V((s * JR * 1.005, -.02, JH * .84)), V((s * JR * .88, -.02, JH * .95))], .009, INKT, 0, j)
q = box("jrh", .035, .012, .44, (-JR * .70, -JR * .74, JH * .48), T.flat("sh_glint", "#ffffff", 1., .75), .005); q.parent = j; q.rotation_euler = (0, 0, -.76); q.visible_shadow = False
PR = .086; HP = []; R2 = random.Random(3)
for l in range(5):
    for i in range(9 if l % 2 == 0 else 8):
        n_ = 7 if l % 2 == 0 else 6; a = TAU * i / n_ + l * .4
        if i < n_: HP.append((.215 * math.cos(a), .215 * math.sin(a), .055 + PR + l * .132, PR))
        elif i == n_ and l < 3: HP.append((0, 0, .06 + PR + l * .132, PR))
pillheap("jrp", HP, j, 5, .05); GLO = glow("jrgl", (0, CY + .42, CZ + .45), .95, "#ffb85a", .40); GLF = glow("jrgf", (0, .30, CZ + .004), .5, "#ff7a5a", .3, True)
# ---------------- evening street behind the window
o = T.box("ogr", (40, 24, .1), (0, YW + 12.2, -.12), tn("ogr", "#ffffff", tex=P.asphalt("kt_dirteve", "#a87a8a")), c="noline"); T.uv_box(o, 2.6)
for i, (x, w, h, wl, rf, kd, aw) in enumerate(((-4.3, 2.9, 2.45, 1, 0, "flat", ("#ffb52e", "#fff4dc")), (-1.3, 2.9, 2.9, 5, 2, "gable", None), (1.75, 2.9, 2.45, 0, 1, "flat", ("#ff5a4a", "#fff4dc")), (4.8, 2.9, 2.9, 3, 0, "gable", None))): house(f"oh{i}", x, 8.4, 0, w, h, WALLS[wl], SHING[rf], kd, i, 1 if aw else None, aw, 1)
for i, x in enumerate((-2.7, .3, 3.2)): fir(f"otr{i}", x, 13., 5.2, "#3aa05a")
finish_uv()
# ---------------- cast
CL = clerk(); OUT = [(folk(i, f"o{i}"), x, z) for i, (x, z) in enumerate(((-.92, 0), (.05, 0), (.98, 0), (-.47, 0), (.52, 0), (-.72, .20), (.30, .30), (.78, .28)))]
INS = [(citizen(i, f"i{i}"), x, y, yw) for i, (x, y, yw) in enumerate(((-.84, -.62, 160), (.86, -.70, 205), (-1.08, -1.45, 140), (1.10, -1.55, 220), (-.42, -1.95, 172), (.46, -2.05, 190)))]
PL = pill("hero", .16); FP = [pill(f"fp{i}", .10) for i in range(14)]; BIG = pill("bigp", .2); PF = puffs("pf", 6, "#ffd8b0"); S1 = stars(8, "ss")
KS = [(323, (0, .24, 1.86), (0, .55, 1.86), 46), (330, (0, .02, 1.85), (-.01, .55, 1.84), 46), (346, (-.10, -1.75, 1.66), (-.12, .7, 1.56), 47), (362, (-.06, -2.35, 1.60), (-.06, .7, 1.42), 47), (384, (.08, -2.95, 1.76), (0, .9, 1.36), 47), (402, (.06, -3.10, 1.98), (0, .9, 1.26), 48), (424, (-.06, -4.0, 2.32), (0, .6, 1.10), 49), (443, (-.02, -4.55, 2.42), (0, .5, 1.04), 49)]
KICKS += [(LAND, .5), (CRAZY + 1, .9)]
TG = [(i, "L" if i % 2 == 0 else "R") for i in range(6)]
def anim(f):
    C.ARM_L = .27; nopuff(PF); [show(o, 0) for o in (*S1, *FP, BIG, PL)]; cz = ss((f - CRAZY) / 5)
    # ---------------- clerk drops the last pill
    hx = V((0, CY, 1.86)); d = f - DROP; up = 1 - ss((f - 364) / 8); X, Y, Z = -.53, .80, .52
    CL.at(X, Y, key(f, (336, 24), (346, 14), (372, 4)), Z); hr = lambda x, y, z: CL.ch.root and V((X + x, Y + y, Z + z)); L = V((-.19, CY + .02, 1.84)) if f < DROP else V((-.19, CY + .02, 1.84)).lerp(V((-.26, CY - .05, 1.95)), ss((f - DROP) / 3)); L = L.lerp(V((-.27, CY - .14, 1.545)), 1 - up); L = L.lerp(hr(.33, -.20, 1.22 + .05 * math.sin(f * .9)), cz)
    R = hr(-.36, -.08, .62).lerp(hr(-.42, -.20, 1.00 + .03 * math.sin(f * .3)), ss((f - 364) / 7)); R = R.lerp(hr(-.36, -.15, 1.22 - .05 * math.sin(f * .9)), cz)
    CL.pose(f, pick(f, "tn_awe", (340, "ck_awe"), (LAND, "dl_joy"), (386, "smug"), (396, "bs_huh"), (CRAZY, "shock"), (424, "nervous")), armL=L, armR=R, lean=.05 + .04 * bump(f, LAND + 1, 5), look=1 if f < 366 else 0, bob=.02 * abs(math.sin(f * .5)) * cz, head_nod=.10 * (f < LAND) * ss((f - 330) / 9))
    if f < CRAZY + 3:
        rz_ = CZ + .06 + PR + 3 * .132 + .165; w = .012 * math.sin(f * .25) * (f < DROP - 4); z = 1.86 + w if d <= 0 else max(rz_, 1.86 - (1.86 - rz_) * (d / (LAND - DROP)) ** 2); b_ = .05 * abs(math.sin((f - LAND) * .55)) * math.exp(-(f - LAND) / 5) if f > LAND else 0; go = ss((f - CRAZY) / 3); show(PL, .16 * (1 - go)); PL.location = (0, CY, z + b_ + .3 * go); PL.rotation_euler = (lerp(math.pi / 2, .30, ss((f - 326) / 12)), .25 * ss((f - 328) / 12), 0)
    # the jar shines and shakes
    pu = .5 + .5 * math.sin(f * .28); k = .55 + .30 * ss((f - LAND) / 6) + .12 * pu + .25 * bump(f, LAND + 2, 9) + .2 * cz; GLO.scale = (.95 * k + .35,) * 3; GLF.scale = (.35 + .4 * k, .28 + .26 * k, 1); sh_ = math.exp(-(f - LAND) / 5) * math.sin((f - LAND) * 1.4) * .05 if f >= LAND else 0; sq = 1 + .5 * sh_ + .02 * math.sin(f * 1.3) * cz; j.scale = (sq ** -.5, sq ** -.5, sq); j.rotation_euler = (0, .35 * sh_ + .02 * math.sin(f * 1.7) * cz, 0)
    burst(S1, f, LAND, (.24, CY - .35, CZ + .98), .14, .40, .075, 15)
    # ---------------- noses on the window
    for i, (a, x, z) in enumerate(OUT):
        row = 1 if z else 0; m = lerp(.30, 1., ss((f - 386) / 10)); m = m * (1 + .5 * cz); hop = z + (.10 + .05 * row) * m * abs(math.sin(f * (.24 + .03 * (i % 3)) + i * 1.9)) * (.55 if not row else 1); y = YW + .10 + .275 + (.42 * row); hz = 1.30 + .10 * (i % 2); pr = .5 + .5 * math.sin(f * .19 + i * 2.2); a.at(x, y, 6 * math.sin(f * .11 + i), hop)
        q = a.ch.scale; hw = lambda s_: V((x + s_ * .30, YW + .135 if not row else y - .26, min(WZ1 - .10, hop + hz * q + .10 * m * math.sin(f * .33 + i + s_)))); a.pose(f, pick(f + (i * 5) % 9, ("ck_awe", "bs_want", "tn_awe", "rm_adore", "bs_gape", "ck_awe", "bs_want", "rm_adore")[i], (398, ("laugh", "bs_beg", "dl_joy", "bs_drool", "laugh", "shock", "dl_joy", "ck_awe")[i])), armL=hw(1), armR=hw(-1), head_tilt=.12 * math.sin(f * .16 + i * 1.7), squash=1 - .04 * pr * m, look=0)
    # ---------------- customers inside: seen when the camera floats back over their heads
    for i, (a, x, y, yw) in enumerate(INS):
        hop = .17 * abs(math.sin((f - CRAZY) * .36 + i * 1.1)) * cz + .04 * abs(math.sin(f * .3 + i)) * (1 - cz); got = ss((f - 420 - i) / 5); ya = lerp(yw, (18, -18, 24, -24, 12, -12)[i] + (360 if yw > 180 else 0), ss((f - 416 - 1.4 * i) / 9)); a.at(x, y, ya, hop); up = max(.45 * (f > 392) * ss((f - 392) / 6), cz)
        aL = lambda s_: (s_ * lerp(.20, .31, up), -.12, lerp(.55, 1.27 + .05 * math.sin(f * .5 + i + s_), up)); a.pose(f, pick(f + i, "ck_awe", (CRAZY, "laugh"), (424, ("dl_joy", "laugh", "tn_glad", "ck_awe", "dl_joy", "laugh")[i])), armL=aL(1), armR=aL(-1), head_tilt=.08 * math.sin(f * .3 + i * 2))
    # ---------------- pills fountain out of the jar into the raised hands
    for i, o in enumerate(FP):
        t0 = CRAZY + (i % 6) * 1.5 + (i // 6) * 8; T_ = 15.; u = (f - t0) / T_
        if u <= 0 or i in (10, 11): continue
        src = V((0, CY, CZ + JH + .05)); k = i % 6; a = INS[k][0]; hs = "L" if (i // 6) == 0 else "R"
        if i < 12:
            h = a.ch.hand_world(hs); tgt = h + V((0, 0, .125)); p = arc(src, tgt, .75, u) if u < 1 else tgt; r_ = .10
        else: p = arc(src, V(((-1.5, 1.5)[i - 12], .3, .1)), 1.1, u) if u < 1 else V(((-1.5, 1.5)[i - 12], .3, -3)); r_ = .10
        show(o, r_ * min(1, .3 + u * 5)); o.location = p; o.rotation_euler = (.4 + min(u, 1) * 7, i + min(u, 1) * 3, 0)
    if f > 425: cp, ct = V((-.02, -4.55, 2.42)), V((0, .5, 1.04)); dr_ = (ct - cp).normalized(); u = (f - 425) / (END - 425); p = arc(V((0, CY, CZ + JH + .1)), cp + dr_ * .36, 0.75, u); show(BIG, .28 * ss(u * 5 + .2)); BIG.location = p; BIG.rotation_euler = ((f - END) * .30 + 1.05, 0, 0)
    for i, o in enumerate(PF):
        u = (f - CRAZY - i % 3) / 14.
        if 0 < u < 1: a = TAU * i / 6; o.location = V((.55 * eo(u, 2) * math.cos(a), CY + .1 + .3 * eo(u, 2) * math.sin(a), CZ + .10 + .25 * u)); show(o, .16 * math.sin(math.pi * u ** .6))
    camk(f, KS, 9 if f > 334 else 16, V((0, CY, 1.4)))
run2(anim)
