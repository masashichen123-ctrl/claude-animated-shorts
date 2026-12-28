# Philip Clover's studio. 529-790 "And then, an artist named Philip Clover has an idea. What if Grandpa could guard HIMSELF? So he puts a little shotgun inside the coffin. Close the lid."
# 529 begins on the yellow ground of the portrait (scene_robbers ends in the yellow lantern), 790 ends looking down on the closed lid (scene_boom begins there, in the grave).
import os; os.environ["BLIGHT"] = "atelier"
from cgkit import *; from cgkit import _em, _hull, _cyl
IDEA, DRAW, SELF, GUN_, IN_, SHUT, SHUT2 = 598, 612, 653, 714, 744, 767, 782
# ---------------- room
def planksp(d, S):
    w, h = S; R = random.Random(3); n = 8
    for i in range(n): c = ("#b8683a", "#a85c36", "#c27244")[i % 3]; d.rectangle((0, h * i / n, w, h * (i + 1) / n), fill=c); d.line((0, h * i / n, w, h * i / n), fill="#6a3430", width=5); x = R.uniform(.1, .9) * w; d.line((x, h * i / n, x, h * (i + 1) / n), fill="#6a3430", width=5)
    for i in range(26): x, y, r = R.uniform(0, w), R.uniform(0, h), R.uniform(8, 22); d.ellipse((x - r, y - r * .7, x + r, y + r * .7), fill=R.choice(("#ff5a5a", "#ffd23f", "#3dbb6a", "#4a8ff0", "#fff0d8")))
def wallp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#2f7a88"); R = random.Random(5)
    for i in range(6): d.rectangle((w * i / 6, 0, w * (i + .06) / 6, h), fill="#276a7a")
floor("fl", -5, 7, -6, 2.2, tn("sfl", "#ffffff", tex=tex("cg_splank", (1024, 1024), planksp)), 1.9)
WX0, WX1, WZ0, WZ1, WY = -.35, 1.05, 2.05, 3.25, 1.75; holewall("wl", -5, 7, 6.5, WY, (WX0, WX1, WZ0, WZ1), tn("swl", "#ffffff", tex=tex("cg_swall", (900, 900), wallp)), 2.0)
WW_ = cm("strim", "#f0c890", shade=(.68, .58, .80)); frame3("wf", WX0, WX1, WZ0, WZ1, WY - .06, WW_, 1, 1, .09); bx("skb", 12, .08, .22, (1, WY - .03, .09), WW_, .012); bx("sha", 12, .08, .10, (1, WY - .03, 1.02), WW_, .010)
def eve(d, S): gradient(d, S, "#1a1f78", "#4a3fb0", "#a05ac8", "#ff9a8a"); R = random.Random(4); [d.ellipse((x - r, y - r, x + r, y + r), fill="#f0ecff") for x, y, r in ((R.uniform(0, S[0]), R.uniform(0, S[1] * .6), R.uniform(2, 5)) for _ in range(34))]
pic("sky", tex("cg_eve", (700, 700), eve), 9, 9, (.5, 9, 3.0)); MO = moon("moon", (.95, 7.5, 3.95), .42, 2.0)
# small paintings on the wall
def art(k):
    def fn(d, S):
        w, h = S
        if k == 0: d.rectangle((0, 0, w, h), fill="#8ad0f0"); d.ellipse((w * .62, h * .10, w * .84, h * .10 + w * .22), fill="#ffe27a"); d.polygon([(0, h), (0, h * .62), (w * .35, h * .40), (w * .7, h * .66), (w, h * .5), (w, h)], fill="#3dbb6a"); d.polygon([(w * .2, h), (w * .6, h * .7), (w, h * .82), (w, h)], fill="#2a9a78")
        if k == 1: d.rectangle((0, 0, w, h), fill="#ff8a6a"); d.polygon([(w * .3, h * .9), (w * .36, h * .55), (w * .64, h * .55), (w * .70, h * .9)], fill="#4a6fe8"); [(d.line((w * .5, h * .55, w * x, h * y), fill="#2a8a5a", width=10), d.ellipse((w * x - w * .11, h * y - w * .11, w * x + w * .11, h * y + w * .11), fill=c)) for x, y, c in ((.3, .3, "#ffe27a"), (.5, .2, "#ffffff"), (.72, .32, "#e8507a"))]
        if k == 2: d.rectangle((0, 0, w, h), fill="#ffd25a"); d.ellipse((w * .2, h * .3, w * .8, h * .8), fill="#8a5ad8"); d.polygon([(w * .24, h * .45), (w * .26, h * .16), (w * .44, h * .32)], fill="#8a5ad8"); d.polygon([(w * .76, h * .45), (w * .74, h * .16), (w * .56, h * .32)], fill="#8a5ad8"); [d.ellipse((w * x - 16, h * .5 - 20, w * x + 16, h * .5 + 20), fill="#fff8e0") for x in (.38, .62)]; [d.ellipse((w * x - 7, h * .5 - 14, w * x + 7, h * .5 + 14), fill="#241726") for x in (.38, .62)]
    return fn
for i, (k, x, z, w, h) in enumerate(((0, -1.55, 1.95, .72, .52), (1, 1.62, 1.75, .46, .60), (2, 2.42, 1.95, .50, .50), (0, 3.3, 1.8, .6, .46), (2, -2.5, 1.8, .5, .6), (1, -1.05, 1.42, .30, .38))): pic(f"art{i}", tex(f"cg_art{k}{i}", (int(w * 600), int(h * 600)), art(k)), w, h, (x, WY - .05, z), d=.03); lattice(f"arf{i}", [(x - w / 2 - .055, x - w / 2 + .01), (x + w / 2 - .01, x + w / 2 + .055)], [(z - h / 2 - .055, z - h / 2 + .01), (z + h / 2 - .01, z + h / 2 + .055)], WY - .10, WY - .02, (BRAS, WOODC2)[i % 2], .010)
# canvases leaning at the wall, jars of paint on a stool
for i, (x, w, h, c) in enumerate(((-1.75, .62, .80, "#fff0d8"), (-1.35, .46, .56, "#ff9a7a"), (1.05, .5, .62, "#9ad8f0"))): o = bx(f"lc{i}", w, .04, h, (x, WY - .30 - .06 * i, h / 2 - .01), cm(f"lcv{i}", c, shade=(.72, .66, .86)), .011, None, .006); o.rotation_euler = (-.16, 0, .05 * (i - 1))
lth("sto", [(0, .44), (.20, .44), (.21, .47), (.21, .50), (0, .50)], WOODL, (-1.42, -.10, 0), .010, None, 36); [ir(f"stl{i}", (-1.42 + .13 * math.cos(a), -.10 + .13 * math.sin(a), .45), (-1.42 + .19 * math.cos(a), -.10 + .19 * math.sin(a), 0), .020, WOODD, .008) for i, a in enumerate((.5, 2.1, 3.7, 5.3))]
for i, (x, y, c) in enumerate(((-1.53, -.12, "#ff4a5a"), (-1.40, -.20, "#4a8ff0"), (-1.30, -.06, "#3dbb6a"))): lth(f"jar{i}", [(0, 0), (.052, 0), (.055, .02), (.052, .10), (.042, .115), (0, .115)], cm("jar" + c[1:], c, gloss=.4), (x, y, .50), .007, None, 24); [ir(f"jb{i}{j}", (x, y, .56), (x + .03 * (j * 2 - 1), y + .02, .78), .009, WOODL, .004) for j in range(2)]
# ---------------- easel with the portrait of Grandpa: every state is painted by its numbers
CX, CY, CZ, CW_, CH_ = .30, .10, 1.24, .94, 1.20; ES = _em("es")
bx("eab", CW_ + .06, .05, CH_ + .06, (CX, CY + .055, CZ), WOODL, .012); bx("ledge", CW_ + .22, .15, .05, (CX, CY - .01, CZ - CH_ / 2 - .055), WOODD, .010); bx("etop", .14, .12, .08, (CX, CY + .03, CZ + CH_ / 2 + .06), WOODD, .010); [ir(f"el{s}", (CX + s * .10, CY + .13, CZ + CH_ / 2 + .16), (CX + s * .48, CY + .13, 0), .028, WOODD, .009) for s in (-1, 1)]; ir("elb", (CX, CY + .16, CZ + CH_ / 2 + .10), (CX, CY + .95, 0), .026, WOODD, .009)
PX = (752, 960)
def fc(ex): return Image.open(os.path.join(C.FACES, ex + "_0_1.png")).convert("RGBA")
def paint(box, gun, sal, ex):
    """portrait: box 0..1 = coffin painted from left to right, gun 0..1, sal 0..1 = the salute"""
    fp = os.path.join(P.OUT, f"cg_pp_{int(box * 100)}_{int(gun * 100)}_{int(sal * 100)}_{ex}.png")
    if os.path.exists(fp): return fp
    k = 2; w, h = PX[0] * k, PX[1] * k; im = Image.new("RGB", (w, h), "#ffe27a"); d = ImageDraw.Draw(im); I_ = "#241726"; R = random.Random(6)
    for i in range(46): x, y = R.uniform(0, w), R.uniform(0, h); L = R.uniform(120, 300); d.line((x, y, x + L, y - L * .35), fill=R.choice(("#ffdc68", "#ffe88c", "#ffd95e")), width=int(R.uniform(26, 60)))
    def E(cx, cy, rx, ry, f): d.ellipse(((cx - rx) * k, (cy - ry) * k, (cx + rx) * k, (cy + ry) * k), fill=f)
    def EO(cx, cy, rx, ry, f, o=10): E(cx, cy, rx + o, ry + o, I_); E(cx, cy, rx, ry, f)
    def Ln(p, f, wd): d.line([(x * k, y * k) for x, y in p], fill=f, width=int(wd * k), joint="curve"); [E(x, y, wd / 2, wd / 2, f) for x, y in p]
    def Pg(p, f, o=10): Ln(p + p[:2], I_, 2 * o); d.polygon([(x * k, y * k) for x, y in p], fill=f)
    EO(376, 700, 150, 200, "#3f6fe0"); d.ellipse(((376 - 120) * k, 540 * k, (376 - 20) * k, 800 * k), fill="#5a88f0")
    for y in (640, 710): EO(376, y, 11, 11, "#ffc62e", 5)
    Pg([(330, 545), (376, 566), (330, 590)], "#ff5a4a", 7); Pg([(422, 545), (376, 566), (422, 590)], "#ff5a4a", 7)
    ey = lerp(0, 1, sal); q = [(252, 610), (lerp(190, 118, ey), lerp(730, 520, ey)), (lerp(236, 196, ey), lerp(800, 306, ey))]; Ln(q, I_, 20); E(q[2][0], q[2][1], 26, 26, I_)
    for s in (-1, 1): EO(376 + s * 196, 330, 46, 62, "#f4f0ff", 9)
    EO(376, 330, 200, 190, "#ffffff", 12); fi = fc(ex); sz = int(400 * k); im.paste(fi.resize((sz, sz), Image.LANCZOS), (int((376 - 200) * k), int((330 - 196) * k)), fi.resize((sz, sz), Image.LANCZOS)); d = ImageDraw.Draw(im)
    for s in (-1, 1): Pg([(376, 392), (376 + s * 60, 384), (376 + s * 112, 418), (376 + s * 60, 424), (376, 410)], "#f4f0ff", 7)
    if box > 0:                                                   # the coffin he sits in
        x1 = lerp(40, 712, box); y0 = 730; n = 14; edge = [(x1 + (12 if i % 2 else -10) * (box < 1), lerp(y0, 940, i / n)) for i in range(n + 1)]; Pg([(40, y0)] + edge + [(40, 940)], "#b8662e", 11)
        for y in (800, 870): Ln([(56, y), (x1 - 16, y)], "#8f4a26", 7)
        for hx in (180, 560):
            if x1 > hx + 60: Ln([(hx - 44, 790), (hx - 36, 830), (hx + 36, 830), (hx + 44, 790)], I_, 24); Ln([(hx - 44, 790), (hx - 36, 830), (hx + 36, 830), (hx + 44, 790)], "#ffc02e", 12)
    if gun > 0:                                                   # brass gun over his shoulder; muzzle up right
        a, b = V((470, 712)), V((640, 520)); e = a.lerp(b, min(1, gun * 1.35)); u = (b - a).normalized(); n = V((-u.y, u.x)); Pg([tuple(a + n * 20), tuple(e + n * 26), tuple(e - n * 26), tuple(a - n * 20)], "#ffc02e", 10)
        if gun > .72: g = (gun - .72) / .28; m = b + u * 74 * g; Pg([tuple(b + n * 26), tuple(m + n * (26 + 48 * g)), tuple(m - n * (26 + 48 * g)), tuple(b - n * 26)], "#ffc02e", 10); Ln([tuple(m + n * 70 * g), tuple(m - n * 70 * g)], "#6a3430", 14 * g + 1)
    q_ = f"{fp}.{os.getpid()}.png"; im.resize(PX, Image.LANCZOS).save(q_); os.replace(q_, fp); return fp
SHT = Sheet("cvs", paint(0, 0, 0, "smug"), CW_, CH_, 2, 2, ol=.009); FN = lambda u, v: V((CX + (u - .5) * CW_, CY + .012, CZ + (.5 - v) * CH_)); SHT.shape(FN)
def cv(x, y): return V((CX + (x / PX[0] - .5) * CW_, CY + .004, CZ + (.5 - y / PX[1]) * CH_))
# ---------------- lamp above his head: the idea
LX, LY, LZ_ = -.62, .15, 1.86; LS = lampshade("lp", LX, LY, LZ_, .24, "#3dbb6a", 5.); bpy.data.objects["lpb"].hide_render = True; lth("oil", [(0, -.20), (.05, -.20), (.095, -.165), (.10, -.13), (.06, -.10), (.045, -.085), (0, -.085)], BRAS, (LX, LY, LZ_), .009, None, 32); lth("ogl", [(0, -.09), (.045, -.09), (.062, -.04), (.055, .03), (.036, .08), (0, .08)], fl("lnglass", "#ffe27a", 1.15), (LX, LY, LZ_), .007, None, 28); [ir(f"ow{s}", (LX + s * .10, LY, LZ_ - .15), (LX + s * .215, LY, LZ_ + .02), .008, BRAS, .004) for s in (-1, 1)]
OFL = lathe("ofl", [(.022 * math.sin(t) * math.sin(t / 2) ** .8 if t < 3.1 else 0, .04 + .04 * math.cos(t)) for t in np.linspace(math.pi, 0, 15)], fl("lnfl", "#ffffff", 1.2), "noline", 18, smooth=True); OFL.location = (LX, LY - .066, LZ_ - .075); OFL.visible_shadow = False
LG = glow("lg", (LX, LY + .12, LZ_ - .02), .8, "#ffd87a", .55); LG2 = glow("lg2", (LX, WY - .13, 1.7), 1.7, "#ffc860", .34)
# ---------------- the workbench: open coffin on trestles, brass gun on a stool
BX, BY, BZ = 1.86, .42, .50; CF = Coffin("cf"); CF.r.location = (BX, BY, BZ)
for s in (-1, 1): bx(f"tr{s}", .11, .78, .10, (BX + s * .40, BY, BZ - .055), WOODL, .011); [ir(f"trl{s}{t}", (BX + s * .40, BY + t * .30, BZ - .06), (BX + s * .40 + .10 * s, BY + t * .36, 0), .026, WOODL, .009) for t in (-1, 1)]
SX_, SY_ = 3.24, .42; lth("gst", [(0, .50), (.22, .50), (.23, .53), (.23, .56), (0, .56)], WOODL, (SX_, SY_, 0), .010, None, 36); [ir(f"gsl{i}", (SX_ + .14 * math.cos(a), SY_ + .14 * math.sin(a), .51), (SX_ + .20 * math.cos(a), SY_ + .20 * math.sin(a), 0), .020, WOODD, .008) for i, a in enumerate((.5, 2.1, 3.7, 5.3))]
bx("cus", 1.02, .26, .04, (BX + .02, BY, BZ + .068), cm("cush", "#ff6a8a", shade=(.68, .46, .72)), .006); GN = Gun("gn", .86); BR = _em("brush"); BR.rotation_mode = "QUATERNION"; A(BR, tubeobj("bra", [V((0, 0, -.06)), V((0, 0, .27))], .0125, cm("brh", "#ff5a4a"), 0), .005); A(BR, tubeobj("brf", [V((0, 0, .27)), V((0, 0, .31))], .017, SILV, 0), .005); BRT = lathe("brt", [(0, .305), (.017, .31), (.021, .335), (.010, .37), (0, .385)], cm("brt", "#b8662e"), "noline", 18, smooth=True); A(BR, BRT, .005); BL = .38; BREST, BRD, PREST = V((-.10, -.02, .602)), V((1, .02, .0)), V((-1.36, -.34, .512))
PAL = _em("palette"); q = plate("pala", [(.17 * math.cos(a), .125 * math.sin(a)) for a in np.linspace(0, TAU, 28, endpoint=False)], 0, .016, WOODL); A(PAL, q, .008); [setattr(T.ell(f"pd{i}", (.026, .024, .012), (.10 * math.cos(a), .072 * math.sin(a), .020), cm("pd" + c[1:], c), c="noline", seg=16, rings=8), "parent", PAL) for i, (a, c) in enumerate(zip((.3, 1.2, 2.1, 3.0, 5.2), ("#ff4a5a", "#ffc62e", "#3dbb6a", "#4a8ff0", "#b8662e")))]
CL_ = clover(); ST = stars(7, "st"); PF = puffs("pf", 4, "#ffe8c8"); finish_uv()
KC = [(520, (-.03, -.16, 1.65), (-.03, .1, 1.65), 45), (529, (-.03, -.18, 1.65), (-.03, .1, 1.65), 45), (541, (-.14, -3.5, 1.36), (-.14, .1, 1.26), 45), (570, (-.18, -3.7, 1.34), (-.18, .1, 1.24), 45), (598, (-.42, -2.55, 1.36), (-.44, .1, 1.36), 45), (609, (-.36, -2.6, 1.34), (-.36, .1, 1.32), 45), (628, (-.03, -3.6, 1.30), (-.02, .1, 1.24), 45), (644, (.0, -3.45, 1.30), (.02, .1, 1.24), 45), (653, (.14, -2.8, 1.32), (.14, .1, 1.28), 45), (664, (.22, -2.5, 1.32), (.26, .1, 1.28), 45), (680, (1.20, -3.3, 1.36), (1.30, .1, 1.10), 45), (694, (2.38, -3.5, 1.36), (2.42, .3, .98), 45), (716, (2.42, -3.05, 1.36), (2.44, .3, 1.02), 45), (738, (2.38, -2.95, 1.75), (2.38, .4, .92), 45), (750, (2.34, -2.75, 2.08), (2.34, .4, .84), 45), (766, (2.30, -2.85, 1.95), (2.30, .4, .88), 45), (778, (2.12, -2.1, 1.98), (2.12, .4, .86), 45), (786, (1.98, -.10, 2.18), (1.98, .42, .86), 45), (790, (1.98, .33, 2.06), (1.98, .42, .86), 45), (792, (1.98, .38, 2.04), (1.98, .42, .86), 45)]
TIPS = [(529, 300, 402), (536, 340, 398), (542, 300, 412), (549, 350, 392), (556, 292, 408), (563, 330, 402), (570, 296, 398), (578, 330, 404)]
DR = [(DRAW - 5, 60, 770), (DRAW, 44, 800), (DRAW + 5, 200, 790), (DRAW + 10, 380, 880), (DRAW + 16, 560, 790), (DRAW + 21, 706, 850), (DRAW + 26, 480, 700), (DRAW + 34, 640, 520), (DRAW + 37, 694, 460)]
RUNP = Go([(-.52, -.52), (.6, -.60), (1.9, -.16), (2.76, .02)], 662, 694, .40)
KICKS += [(IN_, .22), (SHUT2, .55)]
def itp(K, f, j): return float(np.interp(f, [k[0] for k in K], [k[j] for k in K]))
def anim(f):
    C.ARM_L = .31; [show(q, 0) for q in ST]; nopuff(PF); fl_ = ez(f, IDEA - 2, IDEA + 2); fk = .03 * math.sin(f * .7) + .02 * math.sin(f * 1.3)
    sg = (.62 + .55 * fl_ + .30 * bump(f, IDEA + 2, 5) + fk * .5); show(LG, sg); show(LG2, 1.25 + .55 * fl_ + .3 * bump(f, IDEA + 2, 6) + fk); OFL.scale = (.8 + .5 * fl_, .25, .8 + .7 * fl_ + .10 * math.sin(f * .7)); MO.location.x = .95 - .0018 * (f - 529)
    box = lin(f, DRAW, DRAW + 21); gun = lin(f, DRAW + 25, DRAW + 37); sal = ez(f, SELF - 3, SELF + 2) * (1. if f < 700 else 1.); SHT.tex(paint(round(box, 2), round(gun, 2), round(sal, 2), pick(f, "smug", (SELF - 2, "tn_glad"))))
    if f <= 664:
        tp = cv(itp(TIPS, f, 1), itp(TIPS, f, 2)) if f < 584 else cv(itp(DR, f, 1), itp(DR, f, 2)); on_c = 1 - ez(f, 579, 586) + ez(f, DRAW - 5, DRAW) - ez(f, DRAW + 38, DRAW + 42); up = V((-.30, -.62, 1.52 if f < DRAW else 1.30)); d1 = V((.80, .55, .22)).normalized(); d2 = V((.25, -.15, 1.)).normalized(); d = d2.lerp(d1, on_c).normalized(); jit = V((0, -.012 * abs(math.sin(f * 1.1)), .010 * math.sin(f * .9)))
        dwn = ez(f, SELF + 2, SELF + 8); tip = up.lerp(tp + jit, on_c); h = (tip - d * BL).lerp(BREST, dwn); d = d.lerp(BRD, dwn).normalized(); sx = .30 * ss((tp.x - CX + .30) / .8) * (f >= DRAW - 5) * on_c if f >= DRAW - 8 else 0; x = -.66 + sx; yw = lerp(34, 6, bump(f, IDEA + 2, 12)); q = -.02 * bump(f, IDEA + 1, 6)
        CL_.at(x, -.34 - .30 * sx, yw).pose(f, pick(f, "happy", (546, "smile"), (566, "bored"), (582, "confused"), (IDEA - 1, "ck_awe"), (IDEA + 6, "hh_star"), (DRAW - 1, "ip_sly"), (DRAW + 14, "cc_teeth"), (SELF + 1, "dl_joy")), armL=h, armR=V((x - .25, -.56 - .30 * sx, .78)).lerp(V((-1.20, -.44, .54)), dwn), head_yaw=.42 * on_c + .10 * math.sin(f * .07) * (1 - on_c), look=pick(f, 1, (582, 0), (DRAW, 1), (SELF + 4, 0)), head_nod=-.16 * bump(f, 590, 10) - .05 * fl_, head_tilt=.07 * math.sin(f * .16) * on_c + .14 * bump(f, 590, 10), bob=.05 * bump(f, IDEA + 2, 5) - q)
        bpy.context.view_layer.update(); hold(BR, CL_.ch.hand_world("L"), (tip - CL_.ch.hand_world("L")).lerp(BRD, dwn)) if f < SELF + 8 else hold(BR, BREST, BRD)
    elif f < 694:
        RUNP.go(CL_, f, 30, -52, expr=pick(f, "dl_joy", (680, "laugh")), head_yaw=lerp(-.45, .05, ez(f, 684, 692))); bpy.context.view_layer.update()
        hold(BR, BREST, BRD)
    else:
        W = V((2.76, .02, 0)); fa = lambda p: V((BX, BY, BZ)) + V(p); rest = V((SX_ - .02, SY_ - .04, .635)); show_ = V((2.42, -.24, .86)); inp = fa((.36, 0, .185)); ov = V((2.40, .28, 1.10))
        g1 = ez(f, 698, 704); g2 = ez(f, GUN_ - 9, GUN_); g3 = ez(f, 729, 737); g4 = ez(f, 736, IN_); gp = rest.lerp(show_, g2).lerp(ov, g3).lerp(inp, g4) + V((0, -.10 * math.sin(math.pi * g2), .10 * math.sin(math.pi * g2))); gd = V((-1, -.12, .06)).lerp(V((-.80, -.38, .36 + .05 * math.sin(f * .3))), g2).lerp(V((-.55, .10, .55)), g3).lerp(V((-1, 0, .02)), g4).normalized(); GN.aim(gp, gd); GN.h.rotation_euler = (0, -.6 * ez(f, 720, 724), 0)
        pt = bump(f, SHUT2 + 3, 3) + bump(f, 789, 3); a = 1.72 * (1 - ez(f, SHUT, SHUT2)) + .05 * damp(f - SHUT2, 3, 1.3) * (f > SHUT2) * 0; CF.side(a); bpy.context.view_layer.update(); lidp = CF.l.matrix_world @ V((.52, -.02 + .06 * ez(f, SHUT, SHUT2), CT_ + .028)); lid0 = CF.l.matrix_world @ V((.56, .02, CT_ + .028)); lidu = CF.l.matrix_world @ V((.56, .02, -.03))
        hr0, hl0 = V((2.52, -.06, .62)), V((2.98, -.10, .60)); hh = GN.r.matrix_world @ V((.07, 0, -.05)) if g1 > 0 else rest; hh2 = GN.r.matrix_world @ V((-.13, 0, -.06))
        rel = ez(f, IN_ + 3, IN_ + 9); aL = hl0.lerp(hh2 + V((0, -.03, 0)), g1).lerp(hl0, rel); aR = hr0.lerp(hh + V((-.02, -.05, 0)), ez(f, GUN_ - 9, GUN_ - 3)).lerp(hr0, rel); cl_ = ez(f, 760, SHUT); aR = aR.lerp(lidp + V((0, 0, .03 * pt)), cl_)
        ln_ = .10 * bump(f, IN_, 10) + .16 * ez(f, 758, SHUT) * (1 - ez(f, SHUT + 4, SHUT2))
        CL_.at(W.x - .06 * ez(f, 756, 764), W.y + .06 * ez(f, 756, 764), lerp(-52, -60, ez(f, 756, 764))).pose(f, pick(f, "laugh", (702, "ip_sly"), (GUN_ - 1, "hh_star"), (731, "cc_whistle"), (IN_, "tn_glad"), (756, "ip_sly"), (SHUT2, "dl_wink")), armL=aL, armR=aR, lean=ln_, head_nod=.12 * bump(f, IN_, 14) + .06 * cl_, head_yaw=.30 * ez(f, 698, 703) * (1 - ez(f, GUN_ - 8, GUN_ - 2)) + .05 * math.sin(f * .1), look=pick(f, 0, (729, -1), (GUN_ + 44, 0)), bob=.03 * bump(f, GUN_, 5), poles={"L": (.5, -.1, -.4), "R": (-.5, -.1, -.4)})
        burst(ST, f, GUN_ - 1, GN.mouth() + V((-.02, -.05, .02)), .13, .24, .038, 14); burst(ST, f, IN_, fa((.36, -.32, .34)), .05, .24, .040, 13) if f > GUN_ + 16 else None
        bpy.context.view_layer.update(); hold(BR, BREST, BRD)
        if f >= SHUT2: puff(PF, f, SHUT2, (BX + .05, BY - .36, BZ + .32), .42, .05, 9, .06)
    if f < 694: CF.side(1.72); GN.aim(V((SX_ - .02, SY_ - .04, .635)), V((-1, -.12, .06)))
    PAL.parent = None; bpy.context.view_layer.update(); hr = CL_.ch.hand_world("R")
    dwn = ez(f, SELF + 2, SELF + 8); PAL.location = (hr + V((-.02, -.03, .03))).lerp(PREST, dwn) if f < SELF + 9 else PREST; PAL.rotation_euler = (.62 * (1 - dwn), -.10 * (1 - dwn), .3)
    camk(f, KC, 9 if f > 536 else 14, V((-.2, -.1, 1.3)) if f < 672 else V((2.2, .3, .9)))
run2(anim)
