# 977-1090. A messy kitchen today: the kid mixes everything, a parent looks in, he puts on his goggles like an inventor, opens the freezer, and the camera flies to a giant-looking ice pop: the picture of frame 0.
import os, sys; os.environ["BLIGHT"] = "day"
from ikit import *; from ikit import _em, _hull, _cyl, _hx, _add
def n_(o, k=.009): _hull(o, k, taper=0); return o
SHD = (.60, .52, .80); YW = 1.50
def checks(d, S):
    w, h = S; n = 4; q = w / n
    for i in range(n):
        for j in range(n): d.rectangle((i * q, j * q, i * q + q, j * q + q), fill="#fff0d0" if (i + j) % 2 else "#ff9a5a")
    for i in range(n + 1): d.line((i * q, 0, i * q, h), fill="#d9703c", width=6); d.line((0, i * q, w, i * q), fill="#d9703c", width=6)
FL = T.toon("ki_floor", "#ffffff", tex=tex("ki_floor", (1024, 1024), checks), shadow=SHD); f_ = T.box("floor", (8, 6.4, .1), (0, -1.5, -.05), FL); T.uv_box(f_, 1.5)
def tl(d, S):
    w, h = S; n = 6; q = w / n; r = random.Random(2); d.rectangle((0, 0, w, h), fill="#e8f6f0")
    for i in range(n):
        for j in range(n): c = r.choice(("#8fe0cc", "#8fe0cc", "#a4ead8", "#7ad4c0")); d.rounded_rectangle((i * q + 6, j * q + 6, i * q + q - 6, j * q + q - 6), 14, fill=c); d.line((i * q + 24, j * q + 26, i * q + 70, j * q + 26), fill="#d8fff4", width=7)
WL = T.toon("ki_wall", "#ffd84a", shadow=(.72, .58, .74)); TI = T.toon("ki_tile", "#ffffff", tex=tex("ki_tile", (1024, 1024), tl), shadow=SHD); WHT_ = T.toon("ki_white", "#fff8ec", shadow=(.72, .68, .88)); CO = T.toon("ki_coral", "#ff6a5a", shadow=(.62, .48, .76)); BLK = T.toon("ki_blue", "#3a8af0", shadow=(.54, .54, .82)); WOOD = T.toon("ki_wood", "#e09a50", shadow=(.62, .50, .74))
DX0, DX1, DZ = -1.18, -.50, 1.92; bm = bmesh.new(); pts = [(-4, 0), (DX0, 0), (DX0, DZ), (DX1, DZ), (DX1, 0), (4, 0), (4, 3.2), (-4, 3.2)]; A_ = [[bm.verts.new((x, YW + y, z)) for x, z in pts] for y in (0, .12)]; bm.faces.new(A_[0]); bm.faces.new(A_[1][::-1]); [bm.faces.new((A_[0][k], A_[1][k], A_[1][(k + 1) % 8], A_[0][(k + 1) % 8])) for k in range(8)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj("wall", bm, WL, W, smooth=False)
[T.box(f"sd{s}", (.12, 6, 3.2), (s * 2.6, -1.4, 1.6), WL) for s in (-1, 1)]; T.box("hall", (2.2, .1, 3.0), (-1.0, YW + 1.35, 1.5), T.toon("ki_hall", "#b07af0", shadow=(.66, .58, .84))); picture("hpic", tex("ki_hp", (400, 400), lambda d, S: (d.rectangle((0, 0, *S), fill="#ffe9b0"), d.ellipse((90, 90, 310, 310), fill="#ff7a5a"))), .40, .40, (-.62, YW + 1.27, 1.55))
for i, (sx, sz, x, z) in enumerate(((.10, DZ + .05, DX0 - .04, DZ / 2 + .02), (.10, DZ + .05, DX1 + .04, DZ / 2 + .02), (DX1 - DX0 + .18, .11, (DX0 + DX1) / 2, DZ + .05))): n_(box(f"df{i}", sx, .20, sz, (x, YW + .04 - .012 * (i == 2), z), WHT_, .014, c="noline"))
bs = T.box("bspl", (2.9, .05, .58), (1.05, YW - .03, 1.12), TI); T.uv_box(bs, .75); CB = T.toon("ki_cab", "#38b8a8", shadow=(.54, .54, .80)); box("bc", 3.0, .52, .78, (1.10, YW - .28, .40), CB, .014, c=W); box("bct", 3.06, .60, .06, (1.09, YW - .30, .82), WHT_, .014, c=W)
for i in range(2): n_(box(f"bcd{i}", .40, .03, .56, (-.14 + .46 * i, YW - .555, .42), T.toon("ki_cab2", "#54d0be", shadow=(.56, .56, .80)), .016, c="noline"), .007); n_(rod(f"bch{i}", V((.0 + .46 * i - .02, YW - .60, .52)), V((.0 + .46 * i - .02, YW - .60, .64)), .012, GLD, c="noline"), .005)
WX, WZ = .02, 1.74; n_(box("wnf", .74, .08, .64, (WX, YW - .03, WZ), WHT_, .02, c="noline"), .010)
def garden(d, S): w, h = S; grad(d, S, ((0, "#d8f4ff"), (1, "#4fb0f0"))); puffy(d, S, ((.62, .30, 2.6),), ("#a8d4f4", "#ffffff")); d.ellipse((-w * .3, h * .62, w * .7, h * 1.5), fill="#5fc04a"); d.ellipse((w * .3, h * .70, w * 1.4, h * 1.6), fill="#46a83c"); d.rectangle((w * .20, h * .52, w * .25, h * .72), fill="#8a5a38"); d.ellipse((w * .08, h * .28, w * .38, h * .58), fill="#3f9a3a")
picture("wnp", tex("ki_gard", (600, 520), garden), .62, .52, (WX, YW - .075, WZ)); [n_(box(f"wnb{k}", *(((.035, .02, .54)) if k else (.64, .02, .035)), (WX, YW - .100 - .004 * k, WZ), WHT_, 0, c="noline"), .005) for k in (0, 1)]
SHF = box("shf", .80, .22, .045, (WX, YW - .13, 1.335), WOOD, .01, c=W)
for i, (x, c, h) in enumerate(((-.30, "#ff5a8a", .13), (-.14, "#ffb52e", .10), (.02, "#7a5af0", .14), (.18, "#5fc84a", .11), (.32, "#ff6a4a", .13))): o = lathe(f"jr{i}", [(0, 0), (.050, 0), (.056, .02), (.056, h * .8), (.040, h), (.046, h + .012), (.046, h + .035), (0, h + .035)], T.toon("ki_j" + c[1:], c, shadow=(.62, .54, .80)), "noline", 24); o.location = (WX + x, YW - .15, 1.36); n_(o, .007)
# hanging lamp
LM = _em("lm"); LM.location = (-.30, .25, 2.34); A(LM, lathe("lm1", [(0, .16), (.03, .15), (.05, .10), (.20, -.02), (.20, -.035), (0, -.02)], CO, "noline", 36), .009); A(LM, rod("lm2", V((0, 0, .14)), V((0, 0, 1.2)), .010, IRONP, c="noline"), .003); A(LM, T.ell("lm3", (.06,) * 3, (0, 0, -.03), selflit("bulb", "#fff6c0", 1.1), c="noline"), .006)
# ---------------- fridge with the freezer on top
FX, FY, FW, FD, Z0, Z1, ZT = .84, .82, .76, .70, 1.02, 1.74, 1.84; YF = FY - FD / 2; FM = soft("ki_fr", "#ff7a6a", shade=(.62, .50, .78), lo=0., hi=1.25, gloss=.3); A(None, box("fr1", FW, FD, Z0 - .02, (FX, FY, (Z0 - .02) / 2 + .02), FM, .04), .011); n_(box("fr1d", FW + .01, .06, Z0 - .12, (FX, YF - .035, (Z0 - .02) / 2 + .02), FM, .03, c="noline"), .010); n_(rod("fr1h", V((FX - .28, YF - .10, .55)), V((FX - .28, YF - .10, .88)), .016, WHT_, c="noline"), .006)
ICEW = T.flat("lit_fz", "#ffffff", 1.); t_ = .05
def fzw(d, S): w, h = S; grad(d, S, ((0, "#f4fdff"), (.30, "#c8f0ff"), (.62, "#86d8fa"), (1, "#4fb4f0"))); r = random.Random(6); [d.line((x, y, x + r.randint(-26, 26), y + r.randint(-26, 26)), fill="#dcf6ff", width=3) for x, y in ((r.randint(0, w), r.randint(0, h)) for _ in range(36))]
FZM = emit_tex("lit_fzw", tex("ki_fzw", (512, 512), fzw)); q = T.box("fzb", (FW - .02, .04, Z1 - Z0 + .06), (FX, FY + FD / 2 - .02, (Z0 + Z1) / 2), FZM, c="noline"); uvplane(q)
for i, (sx, sz, x, z) in enumerate(((t_, ZT - Z0, FX - FW / 2 + t_ / 2, (Z0 + ZT) / 2), (t_, ZT - Z0, FX + FW / 2 - t_ / 2, (Z0 + ZT) / 2), (FW, ZT - Z1, FX, (ZT + Z1) / 2))): n_(box(f"fzs{i}", sx, FD - .004 * i, sz, (x, FY, z), FM, .012, c="noline"), .010)
for i, (sx, sz, x, z, c) in enumerate(((.012, Z1 - Z0, FX - FW / 2 + t_ + .008, (Z0 + Z1) / 2, "#7ccff4"), (.012, Z1 - Z0, FX + FW / 2 - t_ - .008, (Z0 + Z1) / 2, "#9adcf8"), (FW - .1, .012, FX, Z1 - .008, "#5fbcf0"))): box(f"fzi{i}", sx, FD - .06, sz, (x, FY + .01, z), selflit(f"fzi{i}", c), 0, c="noline")
SNW = T.toon("lit_none", "#ffffff"); SNO = blob("snow", (.36, .32, .045), (FX, FY - .02, Z0 + .010), soft("ice_snow", "#ffffff", shade=(.66, .84, 1.), lo=0., hi=1.1), "noline", 3); n_(SNO, .006); [n_(blob(f"sn{i}", (r, r * .8, r * .7), (FX + x, FY + y, Z0 + .03), bpy.data.materials["ice_snow"], "noline", 9 + i), .006) for i, (x, y, r) in enumerate(((-.27, .16, .10), (.27, .18, .11), (-.05, .26, .08), (.13, .27, .07)))]
IK = [icicle(f"fic{i}", .018 + .007 * (i % 3), .08 + .06 * ((i * 5) % 4) / 3) for i in range(8)]; [setattr(e, "location", (FX - .29 + .083 * i, FY - .16 + .28 * (i % 2), Z1 - .01)) for i, e in enumerate(IK)]
KP_ = .25; GO = V((FX, FY - .02, Z0 + .045)); GP = Pop("gp", glints=10); CT0 = V((.06, 0, .012)); GP.put(GO + CT0 * KP_, (0, 0, 0), KP_)
DR = _em("fzd"); DR.location = (FX + FW / 2, YF - .01, 0); A(DR, box("fzd1", FW + .01, .07, ZT - Z0 - .01, (-FW / 2, -.035, (Z0 + ZT) / 2 + .005), FM, .03), .010); A(DR, box("fzd2", FW - .12, .03, ZT - Z0 - .14, (-FW / 2, .010, (Z0 + ZT) / 2), selflit("fzdi", "#d8f4ff"), .02), .006); A(DR, rod("fzd3", V((-FW + .07, -.10, Z0 + .07)), V((-FW + .07, -.10, Z0 + .34)), .016, WHT_, c="noline"), .006); [A(DR, rod(f"fzd4{i}", V((-FW + .07, -.10, z)), V((-FW + .07, -.05, z)), .012, WHT_, c="noline"), .004) for i, z in enumerate((Z0 + .10, Z0 + .31))]
for i, (x, z, c) in enumerate(((-.30, Z0 + .52, "#ffd23f"), (-.18, Z0 + .60, "#5fd04a"), (-.22, Z0 + .42, "#3aa0ff"))): A(DR, _cyl(f"mag{i}", .032, .02, (x, -.082, z), T.toon("ki_m" + c[1:], c, shadow=SHD), X90), .006)
# ---------------- the island with the mess
TX, TY, TZ = -.32, -.14, .60; box("isl", 1.30, .50, .52, (TX, TY, .27), BLK, .02, c=W); box("ist", 1.42, .62, .06, (TX, TY, TZ - .03), WOOD, .016, c=W); [n_(box(f"isd{i}", .36, .03, .34, (TX - .42 + .42 * i, TY - .262, .28), T.toon("ki_blue2", "#5aa4ff", shadow=(.56, .56, .84)), .014, c="noline"), .007) for i in range(3)]
def liquid(par, k, h, col):
    r = lambda z: .925 * k * lerp(.096, .117, z / .30); o = lathe(par.name + "lq", [(0, 0), (r(.03), 0), (r(.03 + h), h * k), (0, h * k)], T.toon("ki_l" + col[1:], col, shadow=(.72, .58, .82)), "noline", 32); o.location = (0, 0, .03 * k); o.parent = par; o.visible_shadow = False
def straw(par, k, col, a, h=.40):
    q = _em(par.name + "sw"); q.parent = par; q.location = (-.03 * k, 0, .04 * k); q.rotation_euler = (.05, a, 0)
    for i in range(8): o = rod(f"{par.name}st{i}", V((0, 0, h * k * i / 8)), V((0, 0, h * k * (i + 1) / 8)), .0085, T.toon("ki_s" + (col[1:] if i % 2 else "w"), col if i % 2 else "#ffffff", shadow=SHD), c="noline"); o.parent = q; _hull(o, .0035, taper=0)
GLS = []
for i, (x, y, k, h, c, sw) in enumerate(((-.94, -.22, .66, .22, "#ff4f8a", ("#3aa0ff", .28)), (-.80, .02, .80, .17, "#5fd04a", None), (-.62, -.30, .56, .20, "#ffc21f", ("#ff5a5a", -.26)), (-.10, -.32, .62, .23, "#3aa0ff", ("#ffb52e", .26)), (.08, -.14, .78, .20, "#ff8a1e", None), (.24, -.30, .56, .16, "#a45cf0", ("#5fd04a", .30)), (.28, .02, .66, .22, "#ff4f8a", None))): e = tumbler(f"g{i}", .105 * k, .30 * k, .012 * k); e.location = (x, y, TZ); liquid(e, k, h, c); straw(e, k, sw[0], sw[1]) if sw else None; GLS.append(e)
# knobs, and a striped towel over the last door
[n_(T.ell(f"knb{i}", (.021, .021, .021), (TX - .42 + .42 * i - .13, TY - .292, .39), T.toon("ki_knob", "#ffd23f", shadow=(.7, .54, .7)), c="noline"), .006) for i in range(3)]
def twl(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff4e4")
    for k in range(5): d.rectangle((0, h * (.06 + .2 * k), w, h * (.15 + .2 * k)), fill="#ff5a6e")
b = box("twl", .17, .022, .25, (TX + .44, TY - .300, .315), T.toon("ki_twl", "#ffffff", tex=tex("ki_twl", (256, 384), twl), shadow=(.72, .60, .80)), .008, c="noline"); T.uv_box(b, .25); n_(b, .007); n_(rod("twr", V((TX + .32, TY - .312, .445)), V((TX + .56, TY - .312, .445)), .011, T.toon("ki_knob", "#ffd23f"), c="noline"), .005)
RLN = (.075, .045, .085, .12, .06, .068, .045)
FALL = tumbler("gf", .068, .20, .008); PRZ = [patch(f"sp{i}", rx, ry, i + 2, c, .006) for i, (rx, ry, c) in enumerate(((.17, .085, "#ff7ab0"), (.13, .06, "#8ae070"), (.11, .055, "#ffd84a")))]; [setattr(e, "location", (x, y, TZ + .001)) for e, x, y in zip(PRZ, (-.40, -.80, .10), (-.33, -.36, -.40))]
DRP = [T.ell(f"dr{i}", (.014, .014, .020), (0, 0, 0), T.toon("ki_drop", "#ff7ab0", shadow=(.7, .56, .8)), c="noline") for i in range(3)]; [n_(o, .005) for o in DRP]; RUN = [n_(T.ell(f"run{i}", (.026, .024, l), (x, TY - .312, TZ - l * .72), bpy.data.materials["ki_drop"], c="noline"), .005) for i, (x, l) in enumerate(zip((-.80, -.735, -.46, -.385, -.32, .0, .20), RLN))]
for i, (x, y, r, c) in enumerate(((-.70, -.16, .055, "#ff8a3a"), (.0, .06, .045, "#a45cf0"), (.18, -.40, .035, "#ff4f8a"))): n_(lathe(f"pwd{i}", [(0, r * .75), (r * .3, r * .6), (r, .004), (r * 1.1, 0), (0, 0)], T.toon("ki_p" + c[1:], c, shadow=(.7, .56, .8)), "noline", 24), .005).location = (x, y, TZ)
BWL = lathe("bwl", [(0, 0), (.06, 0), (.10, .03), (.135, .10), (.142, .10), (.130, .085), (0, .085)], T.toon("ki_bowl", "#ffffff", shadow=(.70, .68, .9)), "noline", 36); BWL.location = (-.34, -.10, TZ); n_(BWL, .008); BWQ = _cyl("bwq", .128, .008, (-.34, -.10, TZ + .088), T.toon("ki_goo", "#5fe0c8", shadow=(.6, .6, .84)))
CAN = [n_(_cyl(f"can{i}", .040, .10, (x, y, TZ + .05), T.toon("ki_c" + c[1:], c, shadow=SHD)), .007) for i, (x, y, c) in enumerate(((-.52, .06, "#ff5a5a"), (.30, -.18, "#ffd23f")))]
BUB = [T.ell(f"bub{i}", (1, 1, 1), (0, 0, 0), T.toon("ki_goo", "#5fe0c8"), c="noline", seg=16, rings=10) for i in range(6)]; [_hull(o, .16, taper=0) for o in BUB]
# ---------------- cast
K = Kid(Char("kd", shirt="#8ae04a", hair="#ff7a2a", scale=.86), 31); M_ = Kid(Char("mo", shirt="#ff7ac0", hair="#5a2f6a", hair_style="none"), 33); hairdo(M_.ch, "#5a2f6a"); bow(M_.ch, "#ffe04a", 0, 1.06, 1.1)
bn = T.ell("mobun", (.10, .095, .10), (0, .02, RZ * 1.18), bpy.data.materials["hr_mo"] if "hr_mo" in bpy.data.materials else soft("ki_hr", "#5a2f6a"), c="noline"); _add(M_.ch, bn, .010)
GG = _em("gg"); GG.parent = K.ch.head; LEN = T.flat("lit_lens", "#a8f0ff", 1., .22)
for s in (-1, 1): A(GG, torus(f"ggr{s}", .078, .017, (s * .066, 0, 0), X90, sf("ggr", "#8a5a38", gloss=.4), c="noline", seg=36, rs=10), .006); l = T.ell(f"ggl{s}", (.074, .006, .074), (s * .066, -.004, 0), LEN, c="noline"); l.parent = GG; l.visible_shadow = False; g = T.ell(f"ggg{s}", (.010, .003, .024), (s * .066 - .036, -.014, .026), SHINE, c="noline"); g.rotation_euler = (0, .5, 0); g.parent = GG
STR = torus("ggs", 1., .05, (0, 0, 0), (0, 0, 0), sf("ggs", "#3a2a5a"), c="noline", seg=60, rs=8); STR.parent = K.ch.head; STR.scale = (RX * 1.045, RY * 1.045, .30)
BK = tumbler("bk", .070, .19, .008); liquid(BK, .66, .20, "#3aa0ff"); SPN = _em("spn"); A(SPN, rod("spn1", V((0, 0, 0)), V((0, 0, .20)), .010, WOODP, c="noline"), .005); A(SPN, T.ell("spn2", (.030, .012, .042), (0, 0, -.02), WOODP, c="noline"), .006)
MI = Mist("mi", 10, "#eafaff"); PUF = [T.ell(f"pf{i}", (1, 1, 1), (0, 0, 0), T.toon("ki_puff" + str(i % 4), ("#ff7ab0", "#ffd84a", "#7ae0ff", "#a8f070")[i % 4], shadow=(.8, .74, .92)), c="noline", seg=20, rings=12) for i in range(8)]; [_hull(o, .11, taper=0) for o in PUF]; ST = stars(8); SPK = [spark(f"sk{i}") for i in range(14)]
finish_uv(); tinted(())
KICKS += [(986, .5), (1045, .9), (1058, .5)]
C0 = (V((.02, -3.34, 1.02)), V((-.13, 0, .86)), 42.5)                            # the camera of frame 0
def anim(f):
    co = ss((f - 1058) / 16); AMB.default_value = (1 - .14 * co, 1 - .03 * co, 1., 1); ICEA.default_value = (1, 1, 1, 1); light((.62, .44, -.66), 1. - .15 * co, "#fff2dc"); [hide(o) for o in (*ST, *PUF, *SPK, *DRP)]; MI.off()
    # ---- a glass falls over
    q = ss((f - 980) / 6); bo = .10 * math.sin((f - 986) * 1.1) * math.exp(-max(0, f - 986) / 4) * (f >= 986); FALL.location = (-.44 + .02 * q, -.28, TZ + .076 * q); FALL.rotation_mode = "XYZ"; FALL.rotation_euler = (0, (math.pi / 2 - .10) * q - abs(bo), -.25 * q); PRZ[0].scale = (max(.02, ss((f - 984) / 10)),) * 2 + (1,)
    for i, o in enumerate(RUN): o.scale.z = max(1e-3, ss((f - (990 + 4 * i if 1 < i < 5 else 940)) / 14)) * (1 + .10 * ss((f - 977 - 9 * i) / 60)); o.location.z = TZ + .004 - o.scale.z * RLN[i] * .72; show_ = 1
    for i, o in enumerate(DRP): u = ((f - 1000 - 9 * i) % 27) / 9; (setattr(o, "location", (-.38, TY - .318, TZ - .20 - .38 * u * u)), show(o, 1), setattr(o, "scale", (.014, .014, .020))) if f > 1002 and 0 < u < 1 else None
    for i, o in enumerate(BUB): u = (f * .045 + i * .37) % 1; o.location = (-.34 + .075 * math.cos(i * 2.4), -.10 + .06 * math.sin(i * 2.4), TZ + .092); r = .026 * math.sin(math.pi * u) ** .6 * (1 + .3 * (i % 2)); o.scale = (max(1e-4, r),) * 3
    # ---- kid
    mv = ss((f - 1050) / 7); kx, ky = lerp(-.31, .13, mv), lerp(.32, .30, mv); yw = lerp(0, 58, ss((f - 1049) / 5)); kz = .15 * (1 - ss((f - 1050) / 5)); K.at(kx, ky, yw, kz); rl, rr = K.W((.17, -.05, .56)), K.W((-.17, -.05, .56)); sp, sd = V((.0, .0, -5)), V((0, 0, 1)); bkp, bkr = V((.0, .10, TZ)), 0.
    hold = lambda e: e + V((.085, .0, .10)); a = f * .55; ex, hy, ht, hn, le, sq = "dl_joy", 0., 0., .08, .03, 1.; BW = V((-.34, -.10, TZ + .12)); gy = 0.
    spd = V((.10 * math.cos(a), .05 * math.sin(a), 0)); sth = BW + V((.05, .06, .20)) + spd * .5 * 1.; AR = sth; AL = V((-.12, .10, TZ + .16))
    if f < 1031:                                # stirs with one hand, pours with the other; then caught
        fr = ss((f - 1014) / 4); a1 = min(f, 1016) * .55; spd = V((.09 * math.cos(a1), .045 * math.sin(a1), 0)); tip = BW + V((0, 0, .0)) + spd * .7; sth = BW + V((-.05, .10, .15)) + spd * .5; AR = sth; up = ss((f - 978) / 5) * (1 - ss((f - 1008) / 6)); bkp = V((.02, .10, TZ)).lerp(V((-.10, .02, TZ + .34)), up); bkr = -1.15 * ss((f - 985) / 6) * (1 - ss((f - 1004) / 5)); AL = bkp + V((.085, .0, .10)); ex = "dl_joy" if f < 1000 else "happy" if f < 1012 else "shock" if f < 1021 else "nervous"; hy = -.50 * ss((f - 1014) / 3) * (1 - ss((f - 1021) / 5)); sq = 1 + .07 * bump(f, 1015, 4) + .015 * math.sin(a); ht = .06 * math.sin(f * .28) * (1 - fr); sp = tip; sd = (sth - tip).normalized()
        if f > 1026: ex = "ip_sly"
        AR = AR.lerp(sth, 1)
    else:
        bkp = V((.02, .10, TZ)); tip = BW; sth = BW + V((-.05, .10, .15)); sp, sd = tip, (sth - tip).normalized()
        gd = ss((f - 1034) / 4); gr = ss((f - 1030) / 3) * (1 - ss((f - 1039) / 3)); gc = lambda s: K.ch.head.matrix_world @ V((s * .150, -RY * 1.02, lerp(RZ * .60, -.012, gd))); K.pose(f, "ip_sly"); bpy.context.view_layer.update(); AL, AR = AL.lerp(gc(1), gr), rr.lerp(gc(-1), gr) if f > 1033 else sth.lerp(gc(-1), gr); AL = V((-.02, .08, TZ + .12)).lerp(AL, 1) if f < 1034 else rl.lerp(gc(1), gr)
        rs = ss((f - 1040) / 4) * (1 - ss((f - 1049) / 4)); bk0 = V((.02, .10, TZ)); AL = AL.lerp(K.W((.20, -.16, 1.22)), rs); AR = AR.lerp(K.W((-.20, -.14, 1.20)), rs); ex = "ip_sly" if f < 1040 else "dl_joy"; hn = .05 - .10 * rs; sq = 1 + .08 * bump(f, 1045, 4) + .04 * bump(f, 1038, 3); gy = gd; ht = -.06 * rs
        if f >= 1050:
            DR.rotation_euler = (0, 0, (eo((f - 1057) / 11, 2.6) if f > 1057 else 0) * 1.98)      # the door first: the hand follows it
            hp = DR.matrix_basis @ V((-FW + .07, -.10, Z0 + .16)); t = ss((f - 1052) / 5); lt = 1 - ss((f - 1066) / 6); AL = rl.lerp(K.W((.20, -.10, 1.10)), ss((f - 1063) / 4)); AR = rr.lerp(hp + V((-.018, -.015, 0)), t * lt); ex = "dl_joy" if f < 1062 else "gr_awe"; hy = .10; le = .05 - .12 * bump(f, 1059, 5); sq = 1.
    if f < 1031: K.pose(f, ex, armL=AL, armR=AR, head_yaw=hy, head_tilt=ht, head_nod=hn, lean=le, squash=sq, nb=0 if ex in ("shock",) else None)
    elif mv in (0., 1.): K.pose(f, ex, armL=AL, armR=AR, head_yaw=hy, head_tilt=ht, head_nod=hn, lean=le, squash=sq, nb=0)
    else: stride(K, f, kx, ky, yw, .44 * mv, 1 - abs(2 * mv - 1) ** 4, expr=ex, st=.30, z=kz, armL=AL, armR=AR)
    GG.location = (0, lerp(-RY * .86, -RY * 1.03, gy), lerp(RZ * .60, -.012, gy)); GG.rotation_euler = (lerp(-.55, 0, gy), 0, 0); STR.location = (0, .012, lerp(RZ * .42, .0, gy)); STR.rotation_euler = (lerp(-.18, 0, gy), 0, 0); STR.scale = (RX * lerp(.99, 1.045, gy), RY * lerp(1.03, 1.045, gy), .30)
    BK.location = bkp; BK.rotation_mode = "XYZ"; BK.rotation_euler = (0, bkr, 0); SPN.location = sp; SPN.rotation_mode = "XYZ"; SPN.rotation_euler = sd.to_track_quat("Z", "Y").to_euler()
    # ---- "inventing": a puff of colours behind his head
    for i, o in enumerate(PUF): u = (f - 1044 - (i % 3)) / 20; an = math.pi * (i + .5) / 8; r = .20 + .30 * eo(max(0, u), 2); (setattr(o, "location", V((kx, ky + .14, 1.14)) + V((r * 1.12 * math.cos(an), .02, r * math.sin(an)))), setattr(o, "scale", (max(1e-4, .085 * math.sin(math.pi * u) ** .6),) * 3)) if 0 < u < 1 else None
    burst(ST, f, 1045, V((kx, ky - .05, 1.22)), .36, .56, .055, 14, .25, math.pi - .25)
    # ---- parent in the doorway
    w = ss((f - 1006) / 7); mx = lerp(-1.70, -.93, w); d = .78 * w; aw = ss((f - 1046) / 4); M_.at(mx, YW + .42, lerp(70, 22, ss((f - 1010) / 6))); hip = lambda s: M_.W((s * .165, -.03, .64)); hd_ = lambda s: M_.W((s * .12, -.20, .95)); stride(M_, f, mx, YW + .42, lerp(70, 22, ss((f - 1010) / 6)), d, 1 - ss((f - 1010) / 4), expr="smile" if f < 1011 else "pt_scream" if f < 1021 else "th_angry" if f < 1036 else "skeptical" if f < 1046 else "ck_awe", armL=hip(1).lerp(M_.W((.24, -.18, 1.12)), bump(f, 1015, 7)).lerp(hd_(1), aw), armR=hip(-1).lerp(M_.W((-.24, -.18, 1.12)), bump(f, 1015, 7)).lerp(hd_(-1), aw), head_tilt=.14 * ss((f - 1036) / 5) * (1 - aw), squash=1 + .07 * bump(f, 1014, 4), nb=None)
    # ---- the freezer
    op = eo((f - 1057) / 11, 2.6) if f > 1057 else 0; DR.rotation_euler = (0, 0, op * 1.98)
    for i in range(10):
        u = (f - 1059 - i * 2.4) / 22
        if 0 < u < 1: MI.puff(i, V((FX - .26 + .52 * ((i * .382) % 1), YF - .04 - .34 * u, Z0 + .06 - .22 * u + .05 * (i % 3))), .04 + .075 * u, .42 * math.sin(math.pi * u) * (1 - ss((f - 1076) / 8)))
    for i, o in enumerate(SPK): u = ((f * .03 + i * .271) % 1); o.location = GO + V((-.24 + .48 * ((i * .618) % 1), -.10 + .30 * (i % 2), .05 + .56 * ((i * .37 + u * .15) % 1))); show(o, .013 * math.sin(math.pi * u) * ss((f - 1058) / 5))
    kk = KP_; c1, l1 = GO + C0[0] * kk, GO + C0[1] * kk
    cams(f, [(977, 0, 1058, (-.82, -2.55, 1.30), (-.40, .1, .90), 42, (-.14, -2.62, 1.22), (-.27, .3, .95), 42, -.5, 5, lambda: V((-.3, 0, .8)), 0), (1046, 16, 1068, (-.10, -2.60, 1.26), (.10, .3, 1.02), 42, (.18, -2.05, 1.32), (.42, .4, 1.16), 42, 0, 5, lambda: V((.3, .3, 1.)), 0), (1060, 27, 1090, tuple(c1 + V((-.10, -1.15, .02))), tuple(l1), 42.5, tuple(c1), tuple(l1), C0[2], 0, 5, lambda: GO + V((0, 0, .2)), 0)])
    GP.twinkle(f - 1091 + 6)
if __name__ == "__main__": finish(anim)
