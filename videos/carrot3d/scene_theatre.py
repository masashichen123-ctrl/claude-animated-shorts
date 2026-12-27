# A little theatre, its archive, its back room. 682-933 "Now, some people say it was for a prince, William of Orange. Great story! But nobody ever found proof. Maybe they just liked a good carrot."
# 682 = close on the orange curtain (scene_holland ends inside an orange carrot). The prince is a cardboard figure in a play: a story, not a fact.
import os; os.environ["BLIGHT"] = "stage"
from ckit import *; from ckit import _em, _hull, _cyl, _solid
OPEN, PRIN, WILL, ORAN, GREAT, SHUT, PROOF, MOTH, BITE, SHRUG = 686, 743, 764, 776, 797, 805, 857, 864, 920, 927; SZ = .50; PY = .86
MAR = mk("th_mar", "#8a2f6a", shade=(.56, .46, .70)); GLDT = mk("th_gold", "#ffc23a", shade=(.74, .54, .56), gloss=.5); WD = mk("th_wd", "#c07a48", shade=(.60, .48, .66)); WDD = mk("th_wdd", "#7a4636", shade=(.58, .48, .70)); CRD = mk("th_crd", "#d8a468", shade=(.66, .54, .64)); OCUR = mk("th_ocur", "#ff6a10", shade=(.66, .40, .56), gloss=.12)
floor("fl", -5, 12, -8, 2.6, tn("th_fl", "#ffffff", tex=boards("th_fl", "#a8603c", "#6a3630")))
# ---------------- stage
def damask(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#5a3a9a")
    for i in range(4):
        for j in range(4): x, y = w * (i + .25 + .5 * (j % 2)) / 4, h * (j + .5) / 4; [d.ellipse((x + a - 22, y + b - 34, x + a + 22, y + b + 34), fill="#6c4ab4") for a, b in ((0, -30), (-34, 12), (34, 12))]; d.ellipse((x - 12, y - 12, x + 12, y + 12), fill="#ffc23a")
WALLP = tn("th_wall", "#ffffff", tex=tex("cr_damask", (768, 768), damask)); OW, OH = 1.36, 2.42
for n, x0, x1, z0, z1 in (("a", -4.5, -OW, 0, 4.6), ("b", OW, 2.45, 0, 4.6), ("c", -OW, OW, SZ + OH, 4.6)): o = T.box("pw" + n, (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, .0, (z0 + z1) / 2), WALLP, c="noline"); T.uv_box(o, 1.5)
lattice("pro", [(-OW - .20, -OW + .02), (OW - .02, OW + .20)], [(SZ - .02, SZ + .02), (SZ + OH - .02, SZ + OH + .22)], -.17, .10, GLDT, .013); lattice("pr2", [(-OW - .30, -OW - .17), (OW + .17, OW + .30)], [(SZ - .06, SZ - .02), (SZ + OH + .19, SZ + OH + .32)], -.13, .08, MAR, .012)
q = T.ell("prk", (.22, .10, .22), (0, -.16, SZ + OH + .18), GLDT, c="noline", seg=30, rings=18); _hull(q, .012, taper=0); e = _em("prc"); e.location = (0, -.30, SZ + OH + .30); CTOP = plant("prcc", "o", e, .52); CTOP.rotation_euler = (0, .0, 0)
ib("stf", 2 * OW + .9, .50, SZ - .02, (0, -.26, (SZ - .02) / 2), MAR, .02, .012); ib("stt", 2 * OW + 1.0, .62, .07, (0, -.28, SZ - .005), GLDT, .015, .010); [ib(f"stp{i}", .40, .05, .28, (-1.44 + .48 * i, -.525, .24), mk("th_mar2", "#b0408a", shade=(.56, .46, .70)), .012, .008) for i in range(7)]
o = T.box("stg", (4.6, 2.5, .12), (0, 1.22, SZ - .07), tn("th_st", "#ffffff", tex=boards("th_st", "#e0a060", "#a86a40")), c="noline"); T.uv_box(o, 1.3)
def bdrop(d, S):
    w, h = S; grad(d, S, ((0, "#4a9af0"), (.62, "#c8ecff"), (1, "#ffe6b0"))); [d.polygon([(w / 2 + 40 * math.cos(a), h * .30 + 40 * math.sin(a))] + [(w / 2 + 1600 * math.cos(a + t), h * .30 + 1600 * math.sin(a + t)) for t in (-.09, .09)], fill="#a0d8ff") for a in [TAU * i / 14 for i in range(14)]]; d.rectangle((0, h * .80, w, h), fill="#7ac850")
    d.ellipse((-w * .3, h * .60, w * .6, h * 1.2), fill="#5fb84a"); d.ellipse((w * .4, h * .64, w * 1.4, h * 1.3), fill="#8ad05a"); K = "#3a2a5a"
    for x, t in ((.70, .30), (.80, .22), (.90, .34)): d.rectangle((w * (x - .035), h * (.66 - t), w * (x + .035), h * .70), fill="#ffe0a8", outline=K, width=7); d.polygon([(w * (x - .05), h * (.66 - t)), (w * x, h * (.52 - t)), (w * (x + .05), h * (.66 - t))], fill="#ff7a3a", outline=K); d.rectangle((w * (x - .01), h * (.72 - t), w * (x + .01), h * (.77 - t)), fill=K)
    d.rectangle((w * .70, h * .52, w * .90, h * .70), fill="#ffeac0", outline=K, width=7); d.pieslice((w * .77, h * .58, w * .83, h * .80), 180, 360, fill="#8a4a3a")
pic("bdr", tex("cr_bdrop", (1400, 1100), bdrop), 4.4, 3.5, (0, 2.35, SZ + 1.55), toon_=True, d=.04); o = T.box("bdk", (7.3, .1, 4.7), (-1.1, 2.52, 2.3), mk("th_dk", "#3a2a5a"), c="noline")
[cloth(f"wing{s}{i}", s * (1.62 - .16 * i) - .28, s * (1.62 - .16 * i) + .28, 1.05 + .5 * i, SZ, SZ + 3.1, 3, .05, mk("th_wing", "#c8325a", shade=(.54, .42, .68)), .010) for s in (-1, 1) for i in range(2)]
CLD = []
for i, (x, z, k) in enumerate(((-.70, 2.62, 1.), (.62, 2.72, .8))):
    e = _em(f"cld{i}"); e.location = (x, 1.6, z + .9); pts = [(-.34, 0), (.34, 0)] + [(.34 * math.cos(a) * 1.0 + 0, .02 + (.16 + .05 * abs(math.sin(2.5 * a))) * math.sin(a)) for a in [math.pi * j / 24 for j in range(1, 24)]]; q = prism_(f"cl{i}", [(a * k, b * k - .9) for a, b in pts], .03, WHTF); A(e, q, .010); [hrod(f"cls{i}{s}", V((s * .2 * k, 0, -.78)), V((s * .2 * k, 0, .9)), .006, INKT, 0) or 0 for s in ()]; CLD.append(e)
    for s in (-1, 1): r = tubeobj(f"clr{i}{s}", [V((s * .2 * k, .0, -.76)), V((s * .2 * k, .0, 1.2))], .006, INKT, 0, e)
[lth(f"foot{i}", [(0, 0), (.080, 0)] + [(.088 * math.cos(a), .020 + .068 * math.sin(a)) for a in [math.pi * j / 20 for j in range(1, 10)]] + [(0, .088)], GLDT, (-1.05 + .70 * i, -.42, SZ + .03), .008, None, 40) for i in range(4)]
CUR = Curtain("cur", 2 * OW + .06, OH + .02, .20, SZ - .01, OCUR, n=9)
# ---------------- the cardboard prince: flat plates on a stand, one arm on a pin
PR = _em("pr"); Pp = lambda n, pts, m, i, ol=.009: A(PR, prism_("pr" + n, pts, .026, m), ol) and setattr(bpy.data.objects["pr" + n], "location", (0, -.032 * i, 0)); EL = lambda cx, cz, rx, rz, n=36, a0=0, a1=TAU: [(cx + rx * math.cos(a0 + (a1 - a0) * j / n), cz + rz * math.sin(a0 + (a1 - a0) * j / n)) for j in range(n + (a1 - a0 < TAU))]
PO = mk("pr_o", "#ff8a1a", shade=(.74, .50, .56)); PO2 = mk("pr_o2", "#e0560a", shade=(.72, .48, .58)); PW_ = mk("pr_w", "#fffaf0", shade=(.80, .76, .90)); PBR = mk("pr_b", "#7a4428"); PGD = GLDT
Pp("bk", [(-.05, -.02), (.05, -.02), (.05, 1.2), (-.05, 1.2)], CRD, -1.2); ib("prst", .62, .34, .07, (0, .02, .035), CRD, .01, .009, PR)
Pp("lg1", [(-.16, .06), (-.05, .06), (-.05, .46), (-.17, .46)], PW_, 0); Pp("lg2", [(.05, .06), (.16, .06), (.17, .46), (.05, .46)], PW_, 0); Pp("sh1", EL(-.13, .09, .11, .045), PBR, 1); Pp("sh2", EL(.13, .09, .11, .045), PBR, 1)
Pp("br", [(-.24, .42), (-.03, .38), (0, .50), (.03, .38), (.24, .42), (.22, .66), (-.22, .66)], PO2, 1); Pp("db", [(-.21, .60), (.21, .60), (.25, 1.02), (.12, 1.10), (-.12, 1.10), (-.25, 1.02)], PO, 2); Pp("be", [(-.215, .60), (.215, .60), (.215, .67), (-.215, .67)], PGD, 3, .006); [Pp(f"bt{i}", EL(0, .74 + .09 * i, .020, .020, 14), PGD, 3, .005) for i in range(3)]
Pp("al", [(-.24, 1.03), (-.36, .74), (-.31, .62), (-.23, .66), (-.20, .80), (-.16, 1.0)], PO2, 1); Pp("hl", EL(-.29, .63, .045, .045, 18), PW_, 3)
Pp("hr", EL(0, 1.33, .27, .25), PBR, 1); Pp("ru", [(.245 * (1 + .10 * math.cos(12 * a)) * math.cos(a), 1.10 + .085 * (1 + .10 * math.cos(12 * a)) * math.sin(a)) for a in [TAU * j / 96 for j in range(96)]], PW_, 3); Pp("hd", EL(0, 1.32, .215, .225), PW_, 4)
Pp("ht", EL(0, 1.50, .36, .055), PO2, 5); Pp("hc", [(-.20, 1.50), (.20, 1.50), (.17, 1.70), (.05, 1.74), (-.10, 1.73), (-.18, 1.68)], PO, 6); Pp("hb", [(-.202, 1.52), (.202, 1.52), (.196, 1.57), (-.196, 1.57)], PGD, 7, .006); Pp("fe", [(.14, 1.56), (.26, 1.66), (.40, 1.70), (.52, 1.64), (.44, 1.78), (.30, 1.82), (.18, 1.74)], PW_, 8)
PF_ = decal("prf", .36, .36, (0, -.032 * 4 - .024, 1.300), PR); AR = _em("ar"); AR.parent = PR; AR.location = (.20, -.032 * 4.2, .98); AL_ = .50
q = prism_("ar0", [(-.055, .05), (-.05, -.38), (.05, -.38), (.055, .05), (0, .075)], .026, PO2); A(AR, q, .009); q = prism_("ar1", [(-.065, -.37), (-.065, -.43), (.065, -.43), (.065, -.37)], .030, PW_); q.location = (0, -.034, 0); A(AR, q, .008); q = prism_("ar2", EL(0, -AL_, .052, .058, 20), .026, PW_); A(AR, q, .008); q = T.ell("ar3", (.022, .012, .022), (0, -.030, 0), PGD, c="noline", seg=14, rings=8); A(AR, q, .005)
def cushion(n):
    e = _em(n); bm = T.bm_sphere(1, 40, 20)
    for v in bm.verts: x, y, z = v.co; sg = lambda a, p: math.copysign(abs(a) ** p, a); v.co = V((sg(x, .55) * .21, sg(y, .55) * .17, z * .055 * (1 - .35 * max(abs(x), abs(y)) ** 4)))
    A(e, T.mesh_obj(n + "c", bm, mk("cush", "#8a3fd8", shade=(.54, .44, .74), gloss=.2), "noline"), .010); [A(e, T.ell(f"{n}t{a}{b}", (.028, .028, .034), (a * .20, b * .155, -.005), GLDT, c="noline", seg=14, rings=10), .006) for a in (-1, 1) for b in (-1, 1)]; return e
CU = cushion("cu")
# ---------------- the archive: a wall of drawers behind the partition
ib("pt1", .22, 4.2, 4.6, (2.56, .52, 2.3), mk("th_part", "#4a2f7a", shade=(.6, .5, .74)), .02, .016); ib("pt1b", .28, .10, 4.6, (2.56, -1.60, 2.3), WD, .02, .013); YB = 1.50
o = T.box("abk", (3.3, .1, 4.6), (4.25, 1.98, 2.3), tn("th_abk", "#ffffff", tex=tex("cr_abk", (512, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#2f5a7a"), [d.rectangle((64 * i, 0, 64 * i + 32, 512), fill="#356488") for i in range(8)]))), c="noline"); T.uv_box(o, 1.4)
CAB = mk("th_cab", "#8a5238", shade=(.56, .48, .70)); CAF = mk("th_caf", "#c8864e", shade=(.60, .50, .68)); LAB = mk("th_lab", "#fff2d0", shade=(.80, .74, .86)); DX, DZ = 4.42, 1.17; NC, NR = 6, 7; CW_, CH_ = .52, .33; DZA = DZ - CH_; X0 = DX - 3 * CW_
bars = lattice("cabf", [(X0 - .26 + CW_ * i - .028, X0 - .26 + CW_ * i + .028) for i in range(NC + 1)], [(DZ - 3.5 * CH_ + CH_ * j + .165 - .165 - .024, DZ - 3.5 * CH_ + CH_ * j + .024) for j in range(NR + 1)], YB - .02, YB + .40, CAB, .010); ib("cabk", NC * CW_, .08, NR * CH_ + .1, (X0 - .26 + NC * CW_ / 2, YB + .36, DZ - .02), CAB, .0, 0); ib("cabt", NC * CW_ + .24, .56, .10, (X0 - .26 + NC * CW_ / 2, YB + .17, DZ + 3.5 * CH_ + .06), CAF, .02, .011)
def dface(n, x, y, z, par=None):
    ib(n + "a", CW_ - .085, .05, CH_ - .075, (x, y, z), CAF, .010, .007, par); ib(n + "b", .17, .02, .075, (x, y - .032, z + .055), LAB, .004, .005, par); q = T.ell(n + "c", (.026, .024, .026), (x, y - .045, z - .045), GLDT, c="noline", seg=14, rings=10); _hull(q, .006, taper=0); q.parent = par
for i in range(NC):
    for j in range(NR):
        x, z = X0 + CW_ * i, DZ - 3 * CH_ + CH_ * j
        if abs(x - DX) < .1 and abs(z - DZA) < .1: ib("dhole", CW_ - .05, .02, CH_ - .05, (x, YB + .30, z), mk("th_dkh", "#3a2238"), 0, 0); continue
        dface(f"d{i}_{j}", x, YB - .02, z)
DR = _em("dr"); dface("dr_", 0, 0, 0, DR); W2, H2, L2 = CW_ - .10, .17, .46
for n, sx, sy, sz, p in (("b", W2, L2, .02, (0, L2 / 2, -.105)), ("l", .02, L2, H2, (-W2 / 2 + .01, L2 / 2, -.03)), ("r", .02, L2, H2, (W2 / 2 - .01, L2 / 2, -.03)), ("k", W2, .02, H2, (0, L2, -.03))): ib("dr" + n, sx, sy, sz, p, mk("th_drw", "#e8b880", shade=(.62, .52, .68)), .003, .005, DR)
lth("glob", [(0, 0), (.16, 0), (.15, .04), (.03, .07), (.03, .40), (0, .40)], WDD, (3.02, .95, 0), .010); [ib(f"fbk{i}", .34 - .02 * i, .25, .075, (5.55 + .01 * (-1) ** i, .80, .04 + .083 * i), mk("fbk" + str(i % 4), ("#d8433a", "#2f8f9a", "#ffb52e", "#7a4fc0")[i % 4]), .01, .008) for i in range(6)]; q = T.ell("globb", (.17,) * 3, (3.02, .95, .55), mk("glb_", "#4f9ad8", gloss=.4), c="noline", seg=28, rings=18); _hull(q, .010, taper=0)
[o_ for o_ in ()]; cob = tubeobj("cob", [V((5.85, 1.44, 2.45)), V((5.65, 1.44, 2.62)), V((5.45, 1.44, 2.72))], .004, WHTF, 0)
# ---------------- the back room with straw and a door to the field
ib("pt2", .22, 4.2, 4.6, (6.06, .52, 2.3), mk("th_part", "#4a2f7a"), .02, .016); ib("pt2b", .28, .10, 4.6, (6.06, -1.60, 2.3), WD, .02, .013)
o = T.box("bwl", (5.2, .1, 4.6), (8.76, 1.80, 2.3), tn("th_bwl", "#ffffff", tex=P.planks("cr_bwl", "#d88a50", "#8a4a34", 6, vertical=True, knots=False, size=768)), c="noline"); T.uv_box(o, 1.7)
def fieldp(d, S):
    w, h = S; grad(d, S, ((0, "#4aa6f0"), (.60, "#d8f2ff"), (1, "#ffeab8"))); d.rectangle((0, h * .62, w, h), fill="#7cc850"); [d.rectangle((0, h * (.68 + .07 * i), w, h * (.70 + .07 * i)), fill=("#ff5a6a", "#ffd23f", "#ff8ac0", "#ffffff")[i % 4]) for i in range(5)]; K = "#3a2a4a"; d.polygon([(w * .56, h * .64), (w * .60, h * .36), (w * .72, h * .36), (w * .76, h * .64)], fill="#c88a54", outline=K); d.pieslice((w * .58, h * .28, w * .74, h * .44), 180, 360, fill="#2f8a6a", outline=K); [d.line((w * .66, h * .35, w * .66 + 150 * math.cos(a), h * .35 + 150 * math.sin(a)), fill=K, width=16) for a in (.5, 2.07, 3.64, 5.21)]; [d.line((w * .66, h * .35, w * .66 + 146 * math.cos(a), h * .35 + 146 * math.sin(a)), fill="#fff4dc", width=8) for a in (.5, 2.07, 3.64, 5.21)]
window("wd", 8.18, 1.55, .92, 1.0, 1.75, tex("cr_field", (800, 860), fieldp), WD, em=1.15, nx=1, nz=1)
lth("brl", [(0, 0), (.24, 0), (.30, .18), (.31, .32), (.29, .48), (.24, .62), (.20, .62), (.20, .58), (0, .58)], WD, (6.52, 1.15, 0), .011, None, 36); [A(None, torus(f"brr{i}", r, .014, (6.52, 1.15, z), (0, 0, 0), mk("brr", "#5a5f86", gloss=.4), c="noline", seg=44, rs=6), .005) for i, (z, r) in enumerate(((.14, .290), (.46, .300)))]
for i, (a, b, s) in enumerate(((-.07, .02, .2), (.08, -.04, -.25), (.0, .09, .05))): e = plant(f"brc{i}", "o", None, .72); e.location = (6.52 + a, 1.15 + b, .88); e.rotation_euler = (.05, s, i)
ib("hay", .92, .56, .46, (8.10, 1.22, .23), mk("hay", "#f0c04a", shade=(.74, .56, .56)), .06, .012); [ib(f"hays{s}", .045, .59, .49, (8.10 + s * .24, 1.22, .235), mk("hayr", "#a86a34"), .01, .006) for s in (-1, 1)]; hrod("fkh", V((8.85, 1.30, 0)), V((8.72, 1.66, 1.5)), .022, WD, .009)
finish_uv()
# ---------------- cast
FA, FT = dutch(0, "n0"), dutch(1, "n1"); DE = detective(); AU = [guest("g0", 8, "#4fb05a", "#5a3a26"), today_kid("g1"), lady("g2"), guest("g3", 4, "#3f7fd8", "#c8582c")]; KC = plant("kc", "o", None, .62); LN, LG = lantern("ln"); MO, MW = moth("mo"); show(MO, 1.6); S1 = stars(8, "ta"); CF = confetti("cf", 46, 4); PU = puffs("pu", 5, "#d8c8d8")
EC, EB = plant("ec", "o", None, .74), bitten("eb", "o", -.36, .74); CRM = Clods("crm", 8, .014, ORA)
KS = [(680, (0, -.62, 1.62), (0, .3, 1.60), 43), (690, (0, -1.5, 1.66), (0, .3, 1.58), 43), (712, (0, -4.25, 1.90), (0, .5, 1.52), 43), (742, (-.06, -4.30, 1.92), (-.04, .5, 1.50), 43), (776, (.0, -4.15, 1.88), (-.03, .5, 1.50), 43), (800, (0, -4.3, 1.94), (0, .5, 1.44), 43), (816, (.30, -4.2, 1.92), (.36, .5, 1.38), 43), (846, (4.02, -3.55, 1.80), (4.06, .6, 1.14), 43), (858, (4.16, -3.15, 2.30), (4.17, .7, .98), 43), (880, (4.22, -2.95, 2.26), (4.20, .7, .98), 43), (900, (7.10, -3.3, 1.62), (7.14, .5, 1.06), 43), (918, (7.22, -2.75, 1.50), (7.20, .4, 1.04), 43), (934, (7.22, -2.55, 1.46), (7.20, .4, 1.05), 43)]
KICKS += [(PRIN + 1, .7), (ORAN + 1, .5), (PROOF + 1, .4), (BITE + 1, .6)]
def anim(f):
    C.ARM_L = .27; nopuff(PU); CRM.reset(); [show(o, 0) for o in S1]
    CUR.set(ss((f - OPEN) / 16) * (1 - ss((f - SHUT) / 12)), f); [setattr(e, "rotation_euler", (0, .04 * math.sin(f * .09 + i), 0)) for i, e in enumerate(CLD)]
    # ---- the play
    if f < 832:
        xp = key(f, (PRIN - 9, -2.35), (PRIN, -.64), e=lambda u: u * u * (3 - 2 * u)); wb = .13 * math.exp(-(f - PRIN) / 7) * math.sin((f - PRIN) * .75) if f > PRIN else .05 * fade(f, PRIN - 9, PRIN - 5); bow = .10 * bump(f, GREAT + 5, 7); PR.location = (xp, PY, SZ); PR.rotation_euler = (bow, wb + .012 * math.sin(f * .2), 0)
        aa = key(f, (WILL - 2, .20), (WILL + 7, 1.30), (ORAN - 5, 1.30), (ORAN + 1, 2.62), (ORAN + 6, 2.38), (GREAT, 2.45)) + .05 * math.sin(f * .3) * (f > ORAN + 6); AR.rotation_euler = (0, -aa, 0); PF_(pick(f, "smile", (WILL, "gr_awe"), (ORAN - 2, "dl_joy"), (GREAT, "grin")))
        bpy.context.view_layer.update(); hd = AR.matrix_world @ V((0, -.05, -AL_))
        # farmer with the cushion
        x = .72; a = FA; look = fade(f, PRIN - 6, PRIN); yaw = lerp(-14, -58, look) + 30 * bump(f, GREAT + 8, 8); a.at(x, PY - .02, yaw, SZ); bw = .16 * fade(f, PRIN + 6, PRIN + 13) * (1 - fade(f, ORAN - 2, ORAN + 4)) + .22 * bump(f, GREAT + 5, 7); c0 = V((.30, PY - .19, SZ + .745 + .010 * math.sin(f * .2))); c1 = V((.24, PY - .19, 1.215)); cc = c0.lerp(c1, fade(f, PRIN + 4, WILL - 2)); cc = cc.lerp(V((.34, PY - .20, 1.20)), fade(f, ORAN - 1, ORAN + 5)); CU.location = cc; CU.rotation_euler = (0, 0, 0); got = f >= ORAN - 6
        kp = cc + V((-.18, 0, .118)); g = hd + V((.012, -.03, -.01)); 
        if got: u = fade(f, ORAN - 6, ORAN - 3); up = fade(f, ORAN - 5, ORAN + 2); put(KC, kp.lerp(g, u), V((-1, 0, .10)).lerp(V((.25, 0, 1)), up).normalized(), .62)
        else: put(KC, kp, V((-1, 0, .10)).normalized(), .62)
        wv = fade(f, ORAN + 5, ORAN + 10) * (1 - fade(f, SHUT, SHUT + 6)); hL = cc + V((.12, -.13, -.035)); hR = cc + V((.12, .15, -.035)); hL, hR = (hL, hR)
        FA.pose(f, pick(f, "nervous", (704, "tn_glad"), (722, "tn_cross"), (PRIN - 1, "ck_awe"), (WILL, "bs_beg"), (ORAN - 5, "pt_ooh"), (ORAN, "laugh"), (GREAT + 1, "grin")), armL=hL, armR=hR, lean=bw, bob=.02 * abs(math.sin(f * .35)) * (f > ORAN + 4), head_tilt=.06 * math.sin(f * .16), head_yaw=-.35 * bump(f, 726, 8), head_nod=-.10 * fade(f, PRIN + 6, PRIN + 13) * (1 - fade(f, ORAN - 4, ORAN)), squash=1 + .05 * bump(f, PRIN + 2, 4) + .05 * bump(f, ORAN + 2, 4)); FA.cl.follow()
        halo(S1, f, ORAN, (hd.x + .02, PY - .25, hd.z), .22, .44, .080, 20, 5, 125)
        # the audience from behind, sunk into its seats
        for i, (b, xx) in enumerate(zip(AU, (-.92, -.30, .30, .92))):
            cl = fade(f, GREAT - 1, GREAT + 2) * (1 - fade(f, 816, 822)); w = .05 + .10 * abs(math.sin(f * .75 + i)); b.at(xx, -1.62 + .06 * (i % 2), 180 + 6 * math.sin(f * .05 + i), -.52 + .05 * cl * abs(math.sin(f * .5 + i))); b.pose(f, "smile", armL=(lerp(.20, w, cl), lerp(-.10, -.16, cl), lerp(.60, 1.44, cl)), armR=(-lerp(.20, w, cl), lerp(-.10, -.16, cl), lerp(.60, 1.44, cl)), head_tilt=.08 * math.sin(f * .1 + i * 2) + .10 * bump(f, PRIN + 5, 7) * (-1) ** i, bob=.02 * bump(f, PRIN + 3, 5))
    for i, (o, a, b, c) in enumerate(CF):
        t = f - ORAN - 1 - 10 * c; z = SZ + 2.55 - .020 * max(0, t) - .06 * math.sin(max(0, t) * .1 + i); x = -1.15 + 2.3 * a + .06 * math.sin(max(0, t) * .13 + i); y = 1.02 + .5 * b; ok = t > 0; z = max(z, SZ + .02 + .002 * (i % 5)); o.location = (x, y, z); o.rotation_euler = (t * .21 * (z > SZ + .04) + i, t * .16 * (z > SZ + .04), i); show(o, .9 if ok and f < 830 else 0)
    # ---- the archive
    op = key(f, (PROOF - 7, 0.), (PROOF - 4, .05), (PROOF, .43)) - .03 * bump(f, PROOF + 4, 4); DR.location = (DX, YB - .02 - op, DZA); kn = V((DX, YB - .02 - op - .065, DZA - .045))
    if True:
        go = Go([(3.05, .75), (3.86, .62)], 824, 846, .30); rl = (-.36, -.18, .78 + .02 * math.sin(f * .12)); gr = fade(f, 846, 851); dead = fade(f, 868, 873); hold = dict(armR=rl, expr=pick(f, "skeptical", (840, "tn_cross"), (PROOF, "ck_awe"), (PROOF + 5, "pt_huh"), (MOTH, "tn_awe"), (872, "rm_dead")), head_nod=-.16 * fade(f, PROOF, PROOF + 4) * (1 - fade(f, MOTH, MOTH + 4)) + .10 * bump(f, MOTH + 5, 5), head_yaw=.45 * fade(f, PROOF - 8, PROOF - 3) * (1 - dead), lean=.14 * fade(f, PROOF - 9, PROOF - 4) * (1 - dead) + .06 * fade(f, PROOF, PROOF + 4) * (1 - fade(f, MOTH, MOTH + 4)) - .10 * bump(f, PROOF, 5), look=0)
        go.go(DE, f, 60, 24, **hold)
        if gr > 0: DE.at(3.86, .62, lerp(24, 10, dead)); DE.pose(f, hold.pop("expr"), armL=wpt(DE, (.175, 0, .53)).lerp(kn + V((-.01, -.03, 0)), gr), **hold)
        LN.location = DE.ch.hand_world("R") + V((0, -.01, -.02)); LN.rotation_euler = (.05 * math.sin(f * .2), .06 * math.sin(f * .17), 0); LG.scale = (.62 * (1 + .05 * math.sin(f * .8)),) * 3
        puff(PU, f, PROOF + 1, (DX, YB - .28, DZA + .06), .10, .055, 16, .20)
        MO.location = V((DX + .04, YB + .20 - op, DZA - .05)) if f < MOTH else way(f, (MOTH - 1, (DX + .04, YB - .23, DZA - .05)), (MOTH + 5, (DX + .06, .92, DZ + .30)), (MOTH + 11, (DX + .28, .80, DZ + .62)), (MOTH + 17, (DX + .12, .70, DZ + .86)), (MOTH + 26, (DX + .55, .72, DZ + 1.5)), (MOTH + 34, (DX + 1.0, .7, DZ + 2.2))); MO.rotation_euler = (.3, .3 * math.sin(f * .4), .4 * math.sin(f * .23)); flap(MW, f)
    # ---- the farmer in the back room: a good carrot, that is all
    if True:
        X, Y = 7.18, .42; FT.at(X, Y, 4 * math.sin(f * .06)); bt = bump(f, BITE, 5); up = fade(f, 904, BITE - 2) * (1 - fade(f, SHRUG - 3, SHRUG + 1)); bit = f >= BITE + 1; mo = V((X - .045, Y - .245 + .02 * bt, 1.085)); td = V((-.42, -.62, -.42)).normalized(); show_ = V((X - .34, Y - .26, .96)); sd = V((-.25, -.25, 1)).normalized(); cr = show_.lerp(mo + td * (.455 * .74 - .02 + .10 * (1 - fade(f, 912, BITE - 1)) + .16 * fade(f, BITE + 2, BITE + 6)), up); sh = fade(f, SHRUG - 1, SHRUG + 2); cr = cr.lerp(V((X - .42, Y - .20, .92)), sh); cd = sd.lerp(td, up).normalized(); put(EC, cr, cd, 0 if bit else .74); put(EB, cr, cd, .74 if bit else 0); hR = cr - cd * .06; s_ = .06 * bump(f, SHRUG + 2, 6)
        FT.pose(f, pick(f, "smile", (896, "rm_adore"), (912, "bs_want"), (BITE - 1, "cc_munch"), (BITE + 4, "bs_chewa" if (f // 3) % 2 else "bs_chewb"), (SHRUG + 1, "smug")), armR=hR, armL=V((X + .22, Y - .12, .60)).lerp(V((X + .42, Y - .20, .92)), sh), head_tilt=.08 * math.sin(f * .12) + .16 * sh, head_yaw=-.20 * fade(f, 890, 896) * (1 - fade(f, 906, 912)), head_nod=-.08 * bt - .06 * abs(math.sin(f * .5)) * (f > BITE + 3), lean=.05 * bt, bob=.03 * sh, squash=1 + .05 * bump(f, BITE + 2, 4)); FT.cl.follow(); CRM.burst(f, BITE, V((X - .13, Y - .33, .95)), .016, .018, .0085, 20, .02)
    camk(f, KS, 9, V((clamp((f - 812) / 34) * 4.1 + clamp((f - 882) / 18) * 3.1, .5, 1.2)))
run2(anim)
