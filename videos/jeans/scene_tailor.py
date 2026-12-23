# "Why do jeans have that tiny pocket?" - Jacob Davis' tailor shop in Reno, 1870s: ripped pocket, copper rivets off the
# horse blanket, hammered onto the pants, then the handshake over the 1873 patent paper.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _cyl

# ================================================================ timing: the only numbers to change when the voice moves
F0, F1 = 480, 816
RIP = 518                       # the pocket tears off ("ripping" 520)
CUT2 = 542                      # Davis at his bench ("a tailor" 544)
IDEA = 574                      # he spots the bowl ("Davis" 576)
GRAB = 588                      # hand in the rivets ("grabbed" 587)
SHOWN = 602                     # rivet held up ("copper" 604)
CUT3 = 627                      # horse blanket ("used" 634, "horse blankets" 649)
TAP = 650                       # rivet touches the one on the blanket
CUT4 = 676                      # hammering ("hammered" 685)
HITS = (684, 697, 710, 722)
CUT5 = 731                      # Levi walks in with the paper ("1873" 736)
CUT6 = 768                      # closer ("and Levi Strauss" 767-777)
SHAKE = 775                     # hands meet

def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def kv(f, ks, e=ss): return V(key(f, [(k, *p) for k, p in ks], e))
INKM = T.flat("limb_ink", INK)
def sm(n, c, **k): k = {**dict(shade=(.56, .50, .70), lo=0., hi=1.25), **k}; return soft(n + c[1:], c, **k)

# ================================================================ painted pictures
def pic(name, fn, size=(512, 512)):
    from PIL import Image, ImageDraw
    p = os.path.join(P.OUT, name + ".png"); s = 2; im = Image.new("RGB", (size[0] * s, size[1] * s)); fn(ImageDraw.Draw(im), size[0] * s, size[1] * s); im = im.resize(size, Image.LANCZOS); im.save(p); return p
def _wallpaper(d, W_, H_):
    n = 8; w = W_ / n
    for i in range(n): d.rectangle((i * w, 0, i * w + w, H_), fill=("#f6c45e", "#efb245")[i % 2]); d.rectangle((i * w - 3, 0, i * w + 3, H_), fill="#d98f34")
    for i in range(n):
        for j in range(8):
            if (i + j) % 2: continue
            x, y = (i + .5) * w, (j + .5) * H_ / 8
            for q in range(4): a = math.tau * q / 4; d.ellipse((x + 11 * math.cos(a) - 9, y + 11 * math.sin(a) - 9, x + 11 * math.cos(a) + 9, y + 11 * math.sin(a) + 9), fill="#dd6a3c")
            d.ellipse((x - 7, y - 7, x + 7, y + 7), fill="#fff0c0")
def _font(px):
    from PIL import ImageFont
    return ImageFont.truetype(os.path.join(HERE, "..", "barberpole", "assets", "Nunito-Black.ttf"), px)
def _patent(d, W_, H_):
    ik = "#4a2c22"; d.rectangle((0, 0, W_, H_), fill="#fff1c9"); d.rectangle((26, 26, W_ - 26, H_ - 26), outline="#b8482e", width=12); d.rectangle((48, 48, W_ - 48, H_ - 48), outline=ik, width=4)
    d.text((W_ / 2, H_ * .185), "1873", font=_font(int(H_ * .27)), fill="#7a1f1a", anchor="mm", stroke_width=5, stroke_fill="#7a1f1a")
    def squig(x0, x1, y, a, w=9, k=.085): d.line([(x, y + a * math.sin(x * k + y) + a * .6 * math.sin(x * k * 2.3)) for x in np.arange(x0, x1, 4)], fill=ik, width=w, joint="curve")
    squig(W_ * .20, W_ * .80, H_ * .355, 12, 11)
    for i in range(5): squig(W_ * .10, W_ * (.50 if i < 4 else .38), H_ * (.44 + .075 * i), 8, 7)
    x0, y0, x1, y1 = W_ * .57, H_ * .42, W_ * .89, H_ * .70                      # little drawing of a riveted pocket
    d.polygon([(x0, y0), (x1, y0), (x1, y1 - 60), ((x0 + x1) / 2, y1), (x0, y1 - 60)], fill="#5b8fdc", outline=ik); d.line([(x0, y0), (x1, y0), (x1, y1 - 60), ((x0 + x1) / 2, y1), (x0, y1 - 60), (x0, y0)], fill=ik, width=9)
    d.line([(x0 + 20, y0 + 26), (x1 - 20, y0 + 26)], fill="#ffb52e", width=7)
    for x in (x0, x1): d.ellipse((x - 21, y0 - 21, x + 21, y0 + 21), fill="#e07a3c", outline=ik, width=6)
    squig(W_ * .10, W_ * .42, H_ * .90, 16, 8, .05)
def _rugp(d, W_, H_): pass

# ================================================================ the shop
XL, XR, YB, ZC = -2.75, 2.65, 2.0, 3.10          # walls, ceiling
WX0, WX1, WZ0, WZ1 = -1.92, -.68, .98, 2.22      # open window
DX0, DX1, DZ1 = 1.36, 2.18, 2.10                 # doorway
BX0, BX1, BY0, BY1, BZ = -.60, 1.02, -.30, .60, .62   # bench top
WD = T.toon("t_wood", "#ffffff", tex=P.planks("t_wood", "#b9713c", "#5a321e", 5, size=512, vertical=False, grain=1.1)); WDV = T.toon("t_woodv", "#ffffff", tex=P.planks("t_woodv", "#a8602f", "#52301c", 5, size=512, grain=1.1))
TEAL = T.toon("t_teal", "#ffffff", tex=P.planks("t_teal", "#23879a", "#12404e", 9, size=512, nails=False, grain=.6)); TRM = tc("#7a3f24"); BRASS = sm("t_br", "#f2b632", gloss=.6)
CLO = ["#e0343c", "#2f6fd0", "#ffc62e", "#2fa56a", "#8a4fc0", "#f0792e", "#f3e6c8", "#e8609a", "#28b0b8", "#3a4a9a"]
def outside():
    """sunny frontier street: sand, false-front shops without signs, snow-topped mountains"""
    T.box("o_sand", (80, 60, .1), (0, 32.2, -.12), tc("#eec27e", (.70, .56, .72)), c=FAR)
    for i, (x, w, h, c, t) in enumerate(((-9.5, 3.4, 3.7, "#d8584a", "#fbe8c0"), (-6.0, 3.2, 4.3, "#3fa39a", "#fbe8c0"), (-2.7, 3.5, 3.6, "#f0b040", "#8a3f2c"), (.9, 3.2, 4.4, "#5f86c8", "#fbe8c0"), (4.2, 3.4, 3.7, "#d8584a", "#fbe8c0"), (7.7, 3.4, 4.2, "#6fa850", "#fbe8c0"))):
        y = 11; b = T.box(f"o_h{i}", (w, 3, h), (x + w / 2, y + 1.5, h / 2), T.toon(f"o_m{i}", "#ffffff", tex=P.planks(f"o_m{i}", c, "#3a2420", 9, size=256, vertical=False, nails=False, grain=.5)), c=FAR); T.uv_box(b, 2)
        m = MB(); m.box((w + .16, .3, .2), (x + w / 2, y - .1, h)); m.box((w, .12, .12), (x + w / 2, y - .06, h - .55)); m.box((w, 1.3, .1), (x + w / 2, y - .65, 2.25)); m.box((w, 1.4, .16), (x + w / 2, y - .7, .02))
        for q in (.1, w - .1): m.box((.12, .12, 2.2), (x + q, y - 1.2, 1.1))
        m.obj(f"o_t{i}", tc(t), FAR, 1.0); g = MB()
        for q in (.25, .75): g.box((.7, .06, .9), (x + w * q, y - .02, 1.25)); g.box((.55, .06, .7), (x + w * q, y - .02, 2.95))
        g.obj(f"o_g{i}", tc("#5a3a4a"), FAR); T.box(f"o_d{i}", (.62, .07, 1.7), (x + w / 2, y - .03, .85), tc("#6a3524"), c=FAR)
    for i, (x, y, r, h, c) in enumerate(((-26, 95, 24, 25, "#7f8fd0"), (4, 105, 28, 31, "#8a9ae0"), (34, 95, 24, 24, "#7f8fd0"), (-50, 100, 26, 22, "#8a9ae0"))):
        T.cyl(f"o_mt{i}", r, h, (x, y, h / 2 - 1), tc(c, (.78, .74, .92)), c=FAR, seg=7, r2=.1); T.cyl(f"o_ms{i}", r * .335, h * .33, (x, y - .3, h * .84 - 1), tc("#ffffff", (.82, .84, .96)), c=FAR, seg=7, r2=.08)
    for i, a in enumerate(((-22, 120, 44, 7), (14, 125, 50, 8), (40, 120, 40, 7))): cloud(f"cl{i}", *a, 200 + i)
    for i, (x, y) in enumerate(((2.6, 8.6), (-3.9, 9.0))): barrel(f"o_b{i}", x, y, c=FAR, s_=1.1)
def room():
    fl = T.box("floor", (6.4, 8.6, .1), (0, -2.1, -.05), T.toon("t_floor", "#ffffff", tex=P.planks("t_floor", "#cf8d54", "#6e4228", 7, vertical=True, size=1024, joints=True))); T.uv_box(fl, 2.0)
    wp = T.toon("t_wp", "#ffffff", tex=pic("t_wp", _wallpaper)); w, wn = MB(), MB(); yb = YB + .09
    def seg(x0, x1, z0, z1):
        if z0 < 1.0: wn.box((x1 - x0, .18, min(1.0, z1) - z0), ((x0 + x1) / 2, yb, (z0 + min(1.0, z1)) / 2))
        if z1 > 1.0: z0 = max(z0, 1.0); w.box((x1 - x0, .18, z1 - z0), ((x0 + x1) / 2, yb, (z0 + z1) / 2))
    seg(XL, WX0, 0, ZC); seg(WX0, WX1, 0, WZ0); seg(WX0, WX1, WZ1, ZC); seg(WX1, DX0, 0, ZC); seg(DX0, DX1, DZ1, ZC); seg(DX1, XR, 0, ZC)
    w.obj("bwall", wp, W, 1.15).visible_shadow = False; wn.obj("bwain", TEAL, W, 1.0).visible_shadow = False
    for s, x in ((-1, XL - .05), (1, XR + .05)):
        o = T.box(f"sw{s}", (.1, 8.6, ZC - 1), (x, -2.1, 1 + (ZC - 1) / 2), wp); T.uv_box(o, 1.15); q = T.box(f"swn{s}", (.1, 8.6, 1), (x, -2.1, .5), TEAL); T.uv_box(q, 1.0); o.visible_shadow = q.visible_shadow = False
        for z, h in ((1.02, .09), (.08, .16)): T.box(f"swr{s}{z}", (.06, 8.6, h), (x - s * .06, -2.1, z), TRM).visible_shadow = False
    t = MB()
    for a, b in ((XL, WX0 - .1), (WX1 + .1, DX0 - .1), (DX1 + .1, XR)): t.box((b - a, .07, .09), ((a + b) / 2, YB - .03, 1.02)); t.box((b - a, .05, .16), ((a + b) / 2, YB - .02, .08))
    for x in (WX0 - .06, WX1 + .06): t.box((.13, .26, WZ1 - WZ0 + .1), (x, YB + .02, (WZ0 + WZ1) / 2))
    t.box((WX1 - WX0 + .34, .28, .14), ((WX0 + WX1) / 2, YB + .02, WZ1 + .07)); t.box((WX1 - WX0 + .36, .42, .08), ((WX0 + WX1) / 2, YB - .02, WZ0 - .02))
    for x in (DX0 - .06, DX1 + .06): t.box((.13, .26, DZ1), (x, YB + .02, DZ1 / 2))
    t.box((DX1 - DX0 + .34, .28, .15), ((DX0 + DX1) / 2, YB + .02, DZ1 + .07)); t.obj("trim", TRM, W, .8)
    c = T.box("ceil", (5.6, 8.6, .08), (0, -2.1, ZC + .04), WDV); T.uv_box(c, 1.6); c.visible_shadow = False
    for i, y in enumerate((1.35, .15, -1.1, -2.3)): b = T.box(f"beam{i}", (5.5, .17, .2), (0, y, ZC - .10), T.toon("t_beam", "#ffffff", tex=P.planks("t_beam", "#7d4526", "#3a2016", 3, size=256, vertical=False))); b.visible_shadow = False
    for s in (-1, 1):                                                             # open casements, red curtains
        x = (WX0 - .10 if s < 0 else WX1 + .10); bm = bmesh.new(); n = 18; vv = []
        for i in range(n + 1): u = i / n; vv.append([bm.verts.new((x - s * .05 + s * lerp(-.13, .13, u) * (1 - .30 * math.sin(math.pi * min(1, v * 1.25))), YB - .16 + .028 * math.sin(u * 20), lerp(2.36, .90, v))) for v in [j / 10 for j in range(11)]])
        for i in range(n):
            for j in range(10): bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
        T.mesh_obj(f"cur{s}", bm, T.toon("t_cur", "#d8323f", ao=False), W); T.box(f"curt{s}", (.22, .09, .05), (x - s * .05, YB - .165, 1.43), BRASS, c="noline")
    rod("curr", (WX0 - .32, YB - .16, 2.38), (WX1 + .30, YB - .16, 2.38), .022, BRASS)
    for i, x in enumerate((WX0 - .33, WX1 + .31)): T.ell(f"curk{i}", (.045,) * 3, (x, YB - .16, 2.38), BRASS, seg=14, rings=8)
    # door leaf standing open against the wall outside
    d = T.box("doorl", (.05, .78, 2.02), (DX0 + .02, YB + .56, 1.03), T.toon("t_door", "#ffffff", tex=P.planks("t_door", "#2f9a62", "#154a30", 4, size=256))); d.rotation_euler = (0, 0, .18)
def rolls():
    """tall shelf behind the bench packed with rolls of cloth, seen from their ends"""
    x0, x1, y = -.42, 1.16, YB - .20; s = MB(); r = random.Random(7); zs = (.50, .90, 1.30, 1.70, 2.10)
    for z in zs: s.box((x1 - x0, .40, .045), ((x0 + x1) / 2, y, z))
    for x in (x0, (x0 + x1) / 2, x1): s.box((.05, .40, 2.12), (x, y, 1.06))
    s.box((x1 - x0 + .10, .44, .07), ((x0 + x1) / 2, y, 2.14)); s.obj("shf", WD, W, .8); T.box("shb", (x1 - x0, .02, 2.1), ((x0 + x1) / 2, YB - .015, 1.05), tc("#6a3420"))
    k = 0
    for zi, z in enumerate(zs[:-1]):
        for half in (0, 1):
            xa = x0 + .03 + half * (x1 - x0) / 2; wd = (x1 - x0) / 2 - .06
            if (zi + half) % 3 == 1:                                              # folded cloth in two piles
                for p in range(2):
                    for q in range(5): T.box(f"fd{zi}{half}{p}{q}", (wd / 2 - .03, .32, .055), (xa + wd * (.25 + .5 * p) + r.uniform(-.01, .01), y - .03, z + .053 + .058 * q), tc(CLO[(k * 3 + q * 2 + p) % 10]))
                k += 1; continue
            n = 4; R = wd / n / 2
            for row, cnt in ((0, n), (1, n - 1)):
                for q in range(cnt):
                    cx = xa + R * (1 + row) + q * 2 * R; cz = z + .025 + R + row * R * 1.74; c = CLO[(k * 7 + q * 3 + row * 4) % 10]; yy = y - .03 + r.uniform(-.03, .02)
                    T.cyl(f"rl{k}{row}{q}", R * .96, .36, (cx, yy, cz), tc(c), seg=16, rot=(math.pi / 2, 0, 0))
                    T.cyl(f"rm{k}{row}{q}", R * .60, .004, (cx, yy - .183, cz), T.toon("rlm" + c[1:], C._mix_hex(c, "#ffffff", .35)), seg=14, rot=(math.pi / 2, 0, 0), c="noline"); T.cyl(f"rc{k}{row}{q}", R * .27, .03, (cx, yy - .19, cz), tc("#8a5030"), seg=10, rot=(math.pi / 2, 0, 0), c="noline")
            k += 1
    # on top: hat boxes, a basket, folded blankets, boots
    for i, (x, rr, h, c, l) in enumerate(((-.24, .16, .24, "#e8609a", "#fbf0d8"), (.12, .13, .18, "#28b0b8", "#ffc62e"), (.52, .17, .27, "#8a4fc0", "#ffc62e"), (.96, .15, .20, "#e0343c", "#fbf0d8"))): T.cyl(f"hb{i}", rr, h, (x, y, 2.175 + h / 2), tc(c), seg=22); T.cyl(f"hbl{i}", rr * 1.07, .06, (x, y, 2.175 + h), tc(l), seg=22)
    T.cyl("hb9", .11, .15, (.12, y, 2.175 + .29), tc("#ffc62e"), seg=20); T.cyl("hb9l", .12, .05, (.12, y, 2.175 + .37), tc("#e0343c"), seg=20)
def bench():
    t = T.box("bn_top", (BX1 - BX0, BY1 - BY0, .06), ((BX0 + BX1) / 2, (BY0 + BY1) / 2, BZ - .03), WD); T.uv_box(t, .9)
    b = MB(); xm = (BX0 + BX1) / 2; b.box((BX1 - BX0 - .10, BY1 - BY0 - .10, .50), (xm, (BY0 + BY1) / 2, .31)); b.obj("bn_b", tc("#c8553a"), W); q = MB()
    for x in (BX0 + .07, BX1 - .07):
        for y in (BY0 + .06, BY1 - .06): q.box((.08, .08, .56), (x, y, .28))
    q.box((BX1 - BX0 - .06, BY1 - BY0 - .06, .06), (xm, (BY0 + BY1) / 2, .05)); q.obj("bn_l", TRM, W, .8)
    for i in range(3):
        for j in range(2): x = BX0 + .29 + .50 * i; z = .20 + .22 * j; T.box(f"bn_d{i}{j}", (.44, .03, .18), (x, BY0 + .042, z), tc("#e2744a")); T.ell(f"bn_k{i}{j}", (.022,) * 3, (x, BY0 + .012, z), BRASS, seg=12, rings=8)
def spool(n, x, y, z, c, s=1.0):
    T.cyl(n + "a", .034 * s, .014 * s, (x, y, z + .007 * s), tc("#e8b878"), seg=16); T.cyl(n + "b", .026 * s, .06 * s, (x, y, z + .044 * s), tc(c), seg=16); T.cyl(n + "c", .034 * s, .014 * s, (x, y, z + .081 * s), tc("#e8b878"), seg=16)
def benchtop():
    for i, (x, y, c) in enumerate(((.62, .46, "#e0343c"), (.71, .40, "#ffc62e"), (.80, .47, "#28b0b8"), (.90, .41, "#8a4fc0"), (.89, .50, "#2fa56a"))): spool(f"sp{i}", x, y, BZ, c, 1.15)
    for i, c in enumerate(("#2f6fd0", "#f3e6c8", "#e8609a")): T.box(f"bf{i}", (.26 - .02 * i, .18, .045), (.82 + .01 * i, .24, BZ + .024 + .046 * i), tc(c)).rotation_euler = (0, 0, .1 * i - .05)
    T.ell("pinc", (.055, .055, .042), (.52, .50, BZ + .035), tc("#e0343c"), seg=18, rings=10)
    for i in range(5): a = i * 1.25; p = V((.52 + .03 * math.cos(a), .50 + .03 * math.sin(a), BZ + .06)); rod(f"pn{i}", p, p + V((.02 * math.cos(a), .02 * math.sin(a), .05)), .003, M["metal"], c="noline"); T.ell(f"pnk{i}", (.010,) * 3, p + V((.02 * math.cos(a), .02 * math.sin(a), .055)), tc(CLO[i]), c="noline", seg=8, rings=6)
    sc_, bl_ = scissors(); sc_.location = (.10, -.10, BZ + .016); sc_.rotation_euler = (0, 0, 2.2); sc_.scale = (1.15,) * 3; bl_[0].rotation_euler.z, bl_[1].rotation_euler.z = .24, -.24
    for i, (x, y, c, a) in enumerate(((-.16, -.17, "#fff4dc", .4), (-.10, -.21, "#ff9fc0", 1.3), (-.20, -.23, "#8fd8f0", 2.2))): o = T.box(f"chk{i}", (.055, .026, .016), (x, y, BZ + .009), tc(c), rot=(0, 0, a)); 
    for i, (x, y, c, a) in enumerate(((.36, -.23, "#ffc62e", .3), (.45, -.21, "#e0343c", -.4))): T.box(f"scr{i}", (.15, .10, .008), (x, y, BZ + .005 + .008 * i), tc(c), rot=(0, 0, a))
    T.cyl("tpr", .045, .03, (-.50, -.12, BZ + .016), tc("#ffd23f"), seg=24); T.cyl("tpr2", .018, .034, (-.50, -.12, BZ + .017), tc("#e0343c"), seg=16); T.box("tpr3", (.20, .004, .026), (-.40, -.162, BZ + .015), tc("#ffd23f"))
    spool("spf0", -.30, -.20, BZ, "#e8609a", 1.2); spool("spf1", .58, -.24, BZ, "#2fa56a", 1.2)
def sewing(x, y, yaw=0.0):
    """treadle sewing machine: iron legs, belt wheel, black machine with gold lines"""
    r = grp_root("sewm", x, y, W, yaw); bl = T.toon("t_iron", "#3a3450", gloss=.6); ps = [T.box("sm_t", (.80, .40, .05), (0, 0, .62), WD)]
    for s in (-1, 1): ps += [rod(f"sm_l{s}{q}", (s * .32, q * .16, 0), (s * .32, -q * .16, .60), .020, bl) for q in (-1, 1)] + [rod(f"sm_f{s}", (s * .32, -.19, .03), (s * .32, .19, .03), .024, bl)]
    ps += [rod("sm_c", (-.32, 0, .30), (.32, 0, .30), .018, bl), T.box("sm_p", (.36, .24, .03), (0, -.03, .10), bl, rot=(.18, 0, 0)), torus("sm_w", .17, .018, (.25, .02, .30), (0, math.pi / 2, 0), bl, seg=28)]
    ps += [rod(f"sm_s{q}", (.25, .02 - .16 * math.cos(q * math.pi / 3), .30 - .16 * math.sin(q * math.pi / 3)), (.25, .02 + .16 * math.cos(q * math.pi / 3), .30 + .16 * math.sin(q * math.pi / 3)), .008, bl, c="noline") for q in range(3)]
    ps += [T.box("sm_b", (.42, .17, .04), (.02, 0, .665), bl), T.box("sm_a", (.10, .10, .22), (.17, 0, .78), bl), T.box("sm_h", (.36, .09, .08), (.02, 0, .90), bl), T.box("sm_n", (.07, .09, .15), (-.14, 0, .84), bl), rod("sm_nd", (-.14, 0, .77), (-.14, 0, .69), .006, M["metal"], c="noline"), T.cyl("sm_hw", .072, .03, (.24, 0, .90), BRASS, seg=22, rot=(0, math.pi / 2, 0)), T.box("sm_g", (.24, .094, .012), (.04, 0, .90), BRASS, c="noline"), T.cyl("sm_sp", .025, .07, (.08, 0, .975), tc("#e0343c"), seg=14)]
    c = T.box("sm_cl", (.34, .26, .012), (-.18, -.06, .692), tc("#ffc62e")); d = T.box("sm_cd", (.34, .012, .30), (-.18, -.205, .55), tc("#ffc62e")); ps += [c, d]
    for p in ps: p.parent = r
def dressform(x, y, yaw=0.0):
    r = grp_root("dform", x, y, W, yaw); o = lathe("df_b", [(0, .60), (.10, .60), (.165, .66), (.175, .74), (.115, .92), (.150, 1.06), (.150, 1.14), (.085, 1.22), (.045, 1.25), (.045, 1.31), (0, 1.32)], tc("#e8609a"), W, 26, smooth=True); o.scale.y = .78; ps = [o, T.cyl("df_p", .022, .56, (0, 0, .33), TRM, seg=12), T.ell("df_k", (.04, .04, .05), (0, 0, 1.35), BRASS, seg=14, rings=8)]
    for i in range(3): a = i * math.tau / 3 + .5; ps.append(rod(f"df_l{i}", (0, 0, .16), (.20 * math.cos(a), .20 * math.sin(a), .015), .020, TRM))
    ps.append(lathe("df_w", [(.125, .895), (.135, .91), (.128, .945), (.118, .93)], BRASS, "noline", 26)); ps[-1].scale.y = .80
    v = lathe("df_v", [(.172, .70), (.183, .74), (.124, .92), (.158, 1.06), (.156, 1.13), (.10, 1.205), (.088, 1.20)], T.toon("t_vest", "#2f6fd0"), W, 26, smooth=True); v.scale.y = .80; ps.append(v)
    ps += [T.ell(f"df_n{i}", (.013,) * 3, (0, -.80 * q - .004, z), BRASS, c="noline", seg=10, rings=6) for i, (q, z) in enumerate(((.176, .78), (.140, .88), (.135, .97), (.158, 1.06)))]
    for p in ps: p.parent = r
def shirt(n, x, y, z, c, s=1.0, yaw=0.0):
    """shirt on a hanger, z = top of the hook"""
    r = grp_root(n, x, y, W, yaw); r.location.z = z; pts = [(-.05, -.09), (-.13, -.12), (-.24, -.30), (-.17, -.34), (-.125, -.25), (-.13, -.56), (.13, -.56), (.125, -.25), (.17, -.34), (.24, -.30), (.13, -.12), (.05, -.09), (0, -.13)]; bm = bmesh.new(); f_ = bm.faces.new([bm.verts.new((a * s, 0, b * s)) for a, b in pts])
    bmesh.ops.triangulate(bm, faces=[f_]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.05); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n + "_m", bm, tc(c), W, smooth=False); h = torus(n + "_h", .025, .006, (0, .02, -.03), (math.pi / 2, 0, 0), M["dark"], c="noline", seg=14, rs=5); k = rod(n + "_k", (0, .02, -.05), (0, .02, -.12), .006, M["dark"], c="noline")
    for p in (o, h, k): p.parent = r
    return r
def lantern(n, x, y, z, drop=.35):
    rod(n + "_r", (x, y, z + .17), (x, y, z + .17 + drop), .008, M["dark"], c="noline"); T.cyl(n + "_b", .075, .05, (x, y, z - .12), tc("#e0343c"), seg=18); g = T.cyl(n + "_g", .055, .17, (x, y, z), T.flat("t_lamp", "#ffe08a", 1.15), c="noline", seg=16); _hull(g, .006, taper=0); T.cyl(n + "_t", .08, .07, (x, y, z + .11), tc("#e0343c"), seg=18, r2=.03); torus(n + "_h", .05, .008, (x, y, z + .16), (math.pi / 2, 0, 0), M["dark"], c="noline", seg=16, rs=6)
def clutter():
    # right side: machine, form, a rail of finished shirts, framed cloth samples; left side: spool rack, barrel of rolls, stove
    sewing(2.02, .62, -.45); dressform(1.17, 1.30, .3)
    rod("rail", (2.48, 1.5, 1.92), (2.48, -1.9, 1.92), .02, BRASS)
    for i in range(7): shirt(f"sh{i}", 2.44, 1.25 - .42 * i, 1.94, ("#e0343c", "#f3e6c8", "#2f6fd0", "#ffc62e", "#8a4fc0", "#2fa56a", "#f0792e")[i], 1.15, math.pi / 2 - .5)
    rk = MB()
    for j in range(5): rk.box((.12, 1.5, .03), (XL + .09, .95, 1.18 + .20 * j))
    for y in (.2, 1.7): rk.box((.12, .04, .95), (XL + .09, y, 1.58))
    rk.obj("sprk", WD, W, .8)
    for j in range(5):
        for i in range(9): spool(f"sk{j}{i}", XL + .11, .30 + .163 * i, 1.195 + .20 * j, CLO[(i * 3 + j * 4) % 10], 1.5)
    barrel("brl", -2.28, 1.45, s_=.95)
    for i, (dx, dy, h, c) in enumerate(((-.09, .02, 1.25, "#e0343c"), (.08, .05, 1.42, "#2f6fd0"), (.0, -.09, 1.15, "#ffc62e"), (.10, -.07, 1.02, "#2fa56a"))): a = V((-2.28 + dx, 1.45 + dy, .35)); b = V((-2.28 + dx * 1.9, 1.45 + dy * 1.9, h)); rod(f"brr{i}", a, b, .062, tc(c)); rod(f"brc{i}", b, b + (b - a) * .03, .025, tc("#8a5030"), c="noline")
    for i, (x, y, c, c2) in enumerate(((-2.15, .35, "#e8b060", "#e0343c"),)):   # basket of scraps
        lathe(f"bk{i}", [(0, 0), (.17, 0), (.22, .25), (.20, .25), (.16, .02), (0, .02)], tc(c), W, 22).location = (x, y, 0)
        for q in range(7): a = q * 2.4; T.ell(f"bks{i}{q}", (.075, .075, .05), (x + .10 * math.cos(a) * (q > 0), y + .10 * math.sin(a) * (q > 0), .24 + .02 * (q % 3)), tc(CLO[(q * 3 + i) % 10]), seg=12, rings=8)
    for i, (x, z, w, h, c, m) in enumerate(((-2.36, 1.62, .42, .52, "#2f6fd0", "#ffc62e"),)): pass
    # clock between shelf and door top, rug, crate, irons
    T.cyl("clk", .135, .05, (1.77, YB - .05, 2.50), TRM, seg=28, rot=(math.pi / 2, 0, 0)); T.cyl("clkf", .105, .01, (1.77, YB - .08, 2.50), tc("#fff7e2"), seg=28, rot=(math.pi / 2, 0, 0), c="noline"); rod("clk1", (1.77, YB - .09, 2.50), (1.77, YB - .09, 2.575), .008, INKM, c="noline"); rod("clk2", (1.77, YB - .09, 2.50), (1.82, YB - .09, 2.47), .010, INKM, c="noline")
    for q, (r_, c) in enumerate(((1.30, "#f2b632"), (1.24, "#c22f3c"), (1.0, "#f2b632"), (.965, "#2f6f9a"), (.62, "#f2b632"), (.585, "#d8434a"))): T.cyl(f"rug{q}", r_, .004, (.05, -.98, .003 + .0025 * q), tc(c), seg=56, c=W if q == 0 else "noline").scale = (1, .62, 1)
    for i, (x, y, z) in enumerate(((-.92, -.35, 2.42), (.98, .35, 2.45), (-2.0, -.6, 2.40), (1.9, -1.2, 2.40))): lantern(f"ln{i}", x, y, z)
    line_ = [V((-1.9 + 3.8 * i / 12, 1.22, 2.80 - .16 * math.sin(math.pi * i / 12))) for i in range(13)]
    for i, (a, b) in enumerate(zip(line_, line_[1:])): rod(f"gl{i}", a, b, .008, M["dark"], c="noline"); c = CLO[(i * 3) % 10]; bm = bmesh.new(); q = [bm.verts.new((a + b) / 2 + V((x, 0, z))) for x, z in ((-.11, 0), (.11, 0), (.10, -.20), (.0, -.17), (-.10, -.21))]; bm.faces.new(q); T.mesh_obj(f"gls{i}", bm, T.toon("gs" + c[1:], c, ao=False), W, smooth=False)      # cloth samples on a string
    T.box("crt", (.42, .34, .28), (1.35, .15, .14), WD).rotation_euler = (0, 0, .15)
    for i, (dx, c) in enumerate(((-.11, "#e0343c"), (.01, "#ffc62e"), (.12, "#28b0b8"))): rod(f"crr{i}", (1.35 + dx, .10, .10), (1.35 + dx * 1.4, .20, .58), .055, tc(c)); rod(f"crc{i}", (1.35 + dx * 1.4, .20, .58), (1.35 + dx * 1.43, .202, .60), .022, tc("#8a5030"), c="noline")

# ================================================================ the horse at the window, in its riveted blanket
HX = -1.35
def rv(name, loc, rot, r=.030, par=None):
    o = lathe(name, [(0, 0), (r, 0), (r * 1.02, r * .22), (r * .72, r * .55), (0, r * .66)], COPPER, "noline", 18, smooth=True); _hull(o, max(.0025, r * .13), taper=0); o.location = loc; o.rotation_euler = rot; o.parent = par; return o
def melt(name, balls, mat, vox=.016, it=10):
    bm = bmesh.new()
    for c, r, rot in balls:
        q = T.bm_sphere(1, 24, 14); m = Matrix.Translation(V(c)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*r, 1)); q.transform(m); me = bpy.data.meshes.new("_t"); q.to_mesh(me); q.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj(name, bm, mat, "noline"); a = o.modifiers.new("v", "REMESH"); a.mode = "VOXEL"; a.voxel_size = vox; a.use_smooth_shade = True; b = o.modifiers.new("s", "SMOOTH"); b.iterations = it; b.factor = .5; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    if not me.materials: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return o
def horse():
    B_ = sm("hbr", "#c47238", shade=(.62, .46, .60)); D_ = sm("hdk", "#4a2a34"); MZ = sm("hmz", "#f0c49a", shade=(.72, .58, .66)); CR = sm("hcr", "#fff4de", shade=(.82, .76, .84))
    r = _em("horse"); r.location = (HX, YB, -.26); r.scale = (1.22,) * 3; nk = _em("h_nk"); nk.parent = r; nk.location = (0, .62, 1.02)                        # neck pivot, outside the window
    b = melt("h_body", [((0, 1.25, .95), (.38, .85, .42), (0, 0, 0)), ((0, .62, .98), (.30, .34, .36), (0, 0, 0))], B_, .03); b.parent = r; _hull(b, .012, taper=0)
    for i, (x, y) in enumerate(((-.2, .55), (.2, .55), (-.22, 1.8), (.22, 1.8))): l = rod(f"h_l{i}", (x, y, .7), (x, y, 0), .075, B_, c="noline"); l.parent = r; _hull(l, .1, taper=0)
    n = melt("h_neck", [((0, .02, .02), (.20, .24, .24), (0, 0, 0)), ((0, -.14, .16), (.16, .20, .20), (0, 0, 0)), ((0, -.30, .30), (.135, .17, .18), (0, 0, 0)), ((0, -.42, .42), (.125, .16, .16), (0, 0, 0))], B_, .016); n.parent = nk; _hull(n, .011, taper=0)
    hd = _em("h_hd"); hd.parent = nk; hd.location = (0, -.44, .46)                                                             # head pivot at the poll
    h = melt("h_head", [((0, -.02, .0), (.135, .14, .145), (0, 0, 0)), ((0, -.10, -.08), (.125, .12, .13), (0, 0, 0)), ((0, -.17, -.18), (.105, .10, .12), (0, 0, 0)), ((0, -.235, -.29), (.100, .10, .10), (0, 0, 0))], B_, .012, 6); h.parent = hd; _hull(h, .011, taper=0)
    bm = bmesh.new(); bm.from_mesh(h.data); bv = BVHTree.FromBMesh(bm); bm.free(); fr = lambda x, z: (bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0] or V((0, -.2, 0))).y
    o = patch("h_blz", [(-.006, .006, .075), (-.026, .026, .045), (-.030, .030, .02), (-.026, .026, -.03), (-.022, .022, -.08), (-.022, .022, -.13), (-.026, .026, -.19), (-.030, .030, -.24)], fr, .010, CR); o.parent = hd
    m = T.ell("h_mz", (.118, .108, .098), (0, -.250, -.305), MZ, c="noline", seg=30, rings=18); m.parent = hd; _hull(m, .010, taper=0)
    jw = T.ell("h_jw", (.082, .075, .048), (0, -.225, -.385), MZ, c="noline", seg=24, rings=14); jw.parent = hd; _hull(jw, .009, taper=0)
    for s in (-1, 1):
        q = T.ell(f"h_no{s}", (.017, .010, .024), (s * .048, -.346, -.285), D_, c="noline", seg=12, rings=8); q.parent = hd; q.rotation_euler = (0, s * .5, s * .35)
        e = T.ell(f"h_ew{s}", (.040, .024, .050), (s * .088, -.150, -.020), T.flat("h_ewm", "#ffffff"), c="noline", seg=20, rings=12); e.rotation_euler = (0, 0, s * .55); e.parent = hd; _hull(e, .008, taper=0)
        p = T.ell(f"h_ep{s}", (.019, .010, .026), (-s * .010, -.021, -.004), INKM, c="noline", seg=14, rings=8); p.parent = e; g = T.ell(f"h_eg{s}", (.006, .004, .008), (s * .002, -.032, .008), T.flat("h_ewm", "#ffffff"), c="noline", seg=8, rings=6); g.parent = e
        ear = _em(f"h_ear{s}"); ear.parent = hd; ear.location = (s * .082, .0, .115); a = T.mesh_obj(f"h_ea{s}", T.bm_sphere(1, 16, 12), B_, "noline")
        for v in a.data.vertices: x, y, z = v.co; k = 1 - .55 * max(0, z); v.co = V((x * .040 * k, y * .026 * k, z * .085 + .06))
        a.parent = ear; _hull(a, .009, taper=0); a2 = T.ell(f"h_ei{s}", (.018, .008, .048), (0, -.021, .055), MZ, c="noline", seg=12, rings=8); a2.parent = ear
    mn = melt("h_mane", [((.012, -.105, .125), (.040, .040, .055), (.5, 0, .3)), ((-.030, -.095, .115), (.034, .036, .055), (.4, 0, -.4)), ((0, -.03, .155), (.050, .075, .050), (0, 0, 0)), ((.0, .07, .13), (.045, .09, .075), (0, 0, 0))], D_, .010, 4); mn.parent = hd; _hull(mn, .009, taper=0)
    mk = melt("h_mane2", [((0, -.26 + .13 * i, .56 - .115 * i), (.050, .10, .085), (-.7, 0, 0)) for i in range(5)], D_, .012, 4); mk.parent = nk; _hull(mk, .009, taper=0)
    # blanket: open in front, thick yellow hem with copper rivets
    for nm, k, mat in (("h_bl", 1.0, sm("bl1", "#d8323f")), ("h_bs", 1.012, sm("bl2", "#2f56b8"))):
        q = T.bm_sphere(1, 40, 24)
        for v in q.verts: v.co = V((v.co.x * .425 * k, 1.12 + v.co.y * .98 * k, .96 + v.co.z * .47 * k))
        cut = [((0, .42, 0), (0, -1, -.25))] if nm == "h_bl" else [((0, .60, 0), (0, -1, -.25)), ((0, .72, 0), (0, 1, .25))]
        for co, no in cut: bmesh.ops.bisect_plane(q, geom=q.verts[:] + q.edges[:] + q.faces[:], plane_co=co, plane_no=no, clear_outer=True)
        o = T.mesh_obj(nm, q, mat, "noline"); o.parent = r; _hull(o, .012, taper=0)
    pts = []
    for i in range(33): a = math.tau * i / 32; cy = (.42 - 1.12) / .98; y_ = .42 + .25 * 0; z = .96 + .47 * .72 * math.sin(a); y_ = .42 - .25 * (z - .0) * 1.0 + 0; q = max(.05, 1 - ((y_ - 1.12) / .98) ** 2) ** .5; pts.append(V((.425 * q * math.cos(a), y_, .96 + .47 * q * math.sin(a))))
    pts = [V((p.x, .42 - .25 * p.z, p.z)) for p in pts]
    for i, (a, b) in enumerate(zip(pts, pts[1:])): o = rod(f"h_hm{i}", a, b, .026, sm("bl3", "#ffc62e"), c="noline"); o.parent = r; _hull(o, .3, taper=0)
    for i in range(0, 32, 2): p = pts[i]; rv(f"h_rv{i}", p + V((0, -.020, 0)), (math.pi / 2, 0, 0), .024, r)
    return dict(neck=nk, head=hd, jaw=jw, ears=[bpy.data.objects["h_ear-1"], bpy.data.objects["h_ear1"]], eyes=[bpy.data.objects["h_ew-1"], bpy.data.objects["h_ew1"]])
def pose_horse(f, yaw=0.0, nod=0.0, chew=1.0):
    H["neck"].rotation_euler = (.03 * math.sin(f * .06) + nod * .4, 0, .04 * math.sin(f * .043) + yaw * .3); H["head"].rotation_euler = (.04 * math.sin(f * .09 + 1) + nod, .05 * math.sin(f * .05) , yaw * .7 + .05 * math.sin(f * .047)); H["jaw"].location = (.016 * math.sin(f * .42) * chew, -.225, -.385 + .010 * math.cos(f * .42) * chew)
    for i, e in enumerate(H["ears"]): fl = max(0, math.sin(f * .11 + i * 2.1)) ** 12; e.rotation_euler = (0, (-1, 1)[i] * (.28 + .5 * fl), 0)
    for e in H["eyes"]: e.scale.z = .12 if (f + 20) % 67 in (0, 1, 2) else 1

# ================================================================ blanket on its rack: striped wool, hem, straps, copper rivets
RKX0, RKX1, RKY, RKZ = -1.62, -.92, 1.02, .90
def rack():
    for i, x in enumerate((RKX0 - .06, RKX1 + .06)):
        for s in (-1, 1): rod(f"rk{i}{s}", (x, RKY + s * .17, 0), (x, RKY, RKZ), .022, TRM)
    rod("rkb", (RKX0 - .10, RKY, RKZ), (RKX1 + .10, RKY, RKZ), .025, TRM); cols = ["#ffc62e", "#d8323f", "#d8323f", "#2f56b8", "#fbf0d8", "#2f56b8", "#d8323f", "#d8323f", "#ffc62e"]; ms = [sm("bk", c) for c in cols]
    R_ = .040; L_ = .52; nx = 24; bm = bmesh.new(); rows = []
    def pt(u, s):                                                                 # s = distance from the top line, front negative y
        x = lerp(RKX0, RKX1, u); a = abs(s) / R_
        if a < math.pi / 2: return V((x, RKY + math.copysign(R_ * math.sin(a), s), RKZ + R_ * math.cos(a)))
        d = abs(s) - R_ * math.pi / 2; w = d * .06 * math.sin(u * 13 + (s > 0)); return V((x, RKY + math.copysign(R_ + .02 * d + abs(w), s), RKZ - d))
    sv = [-L_ + 2 * L_ * i / 40 for i in range(41)]; us = sorted(set([0, .07, .30, .44, .56, .70, .93, 1] + [i / nx for i in range(nx + 1)])); G = [[bm.verts.new(pt(u, s)) for s in sv] for u in us]; ed = [.07, .30, .44, .56, .70, .93, 1.01]; cid = [0, 1, 3, 4, 3, 1, 0]
    for i in range(len(us) - 1):
        mi = cid[next(k for k, e in enumerate(ed) if (us[i] + us[i + 1]) / 2 < e)]
        for j in range(40): fc = bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1])); fc.material_index = 0 if j in (0, 1, 38, 39) else mi
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("bkt", bm, ms, "noline"); _hull(o, .010, taper=0)
    out = []
    for i, u in enumerate((.035, .27, .50, .73, .965)): p = pt(u, -L_ + .028); out.append(rv(f"bkr{i}", p + V((0, -.014, 0)), (math.pi / 2, 0, 0), .024))
    for i, u in enumerate((.035, .965)):
        for j, s in enumerate((-.38, -.22, -.09)): p = pt(u, s); out.append(rv(f"bkq{i}{j}", p + V((0, -.014, 0)), (math.pi / 2, 0, 0), .024))
    return pt
# ================================================================ bowl of rivets
BWL = V((-.36, .40, BZ))
def rivet_bowl():
    o = lathe("bwl", [(0, .0), (.075, .0), (.085, .012), (.135, .075), (.148, .115), (.136, .115), (.122, .078), (.07, .03), (0, .025)], sm("bwm", "#3fa3d8", gloss=.5), "noline", 32, smooth=True); o.location = BWL; _hull(o, .010, taper=0)
    b = lathe("bwb", [(.1445, .088), (.1500, .102), (.1525, .112), (.146, .108)], tc("#fbf0d8"), "noline", 32); b.location = BWL
    f_ = T.cyl("bwf", .125, .05, BWL + V((0, 0, .075)), sm("bwc", "#b85a2c"), c="noline", seg=24); r = random.Random(3)
    for i in range(24): a = i * 2.4; q = .108 * math.sqrt(i / 24); z = .112 + .045 * (1 - (q / .108) ** 2); rv(f"bwr{i}", BWL + V((q * math.cos(a), q * math.sin(a), z)), (r.uniform(-.7, .7), r.uniform(-.7, .7), 0), .026)

# ================================================================ trousers: jeans() with a sewn-on patch pocket, baked into one mesh
PKX = (.050, .212); PKT = (-.046, -.232)          # patch pocket: x range, top and bottom z
def pants(name, s, fn, flap=False, keep_r=True):
    """bake jeans() through fn(point); returns (object, bvh front function at scale 1)"""
    root, pt = jeans(name, 1.0, rivets=False, tiny=False); bpy.context.view_layer.update(); body = bpy.data.objects[name + "_body"]
    b3 = bmesh.new(); b3.from_mesh(body.data); bv = BVHTree.FromBMesh(b3); b3.free(); fr = lambda x, z: (bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0] or V((0, -.03, 0))).y
    for o in list(root.children_recursive):
        if o.name.startswith((name + "_pk1", name + "_ps1")): bpy.data.objects.remove(o, do_unlink=True)
    a, b = PKX; t, u = PKT; add = []
    if flap:                                                                      # darker cloth that was hidden, with broken stitches
        add.append(patch(name + "_un", [(a + .006 + .01 * k, b - .006 - .008 * k, lerp(t - .008, u + .008, k)) for k in np.linspace(0, 1, 8)], fr, .003, sm("dnu", "#234a94")))
        for i in range(7): k = (i + .5) / 7; [add.extend(line(f"{name}_br{i}{q}", [(x0, lerp(t, u, k)), (x0 + (.010 if i % 2 else -.010), lerp(t, u, k) - .010)], fr, .005, .0020, STITCH)) for q, x0 in enumerate((a + .008 + .01 * k, b - .008 - .008 * k))]
    else:
        add.append(patch(name + "_pp0", [(a - .005 + .01 * k, b + .005 - .008 * k, lerp(t + .004, u - .006, k)) for k in np.linspace(0, 1, 8)], fr, .004, INKM)); add.append(patch(name + "_pp1", [(a + .01 * k, b - .008 * k, lerp(t, u, k)) for k in np.linspace(0, 1, 8)], fr, .008, DENIM2))
        q = lambda k, d: (a + .01 * k + d, lerp(t, u, k)); w = lambda k, d: (b - .008 * k - d, lerp(t, u, k))
        add += line(name + "_ppa", [q(.02, .010), q(.33, .010), q(.66, .010), q(.94, .010), w(.94, .010), w(.66, .010), w(.33, .010), w(.02, .010)], fr, .0115, .0018, STITCH); add += line(name + "_ppb", [(lerp(a + .012, b - .012, i / 6), t - .014) for i in range(7)], fr, .0115, .0018, STITCH)
    for o in add: o.parent = root
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); mats = []
    for o in [root, *root.children_recursive]:
        if o.type != "MESH": continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); m = o.data.materials[0]
        if m not in mats: mats.append(m)
        n0 = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table(); k = mats.index(m)
        for f_ in bm.faces[n0:]: f_.material_index = k; f_.smooth = True
        bpy.data.meshes.remove(me)
    for v in bm.verts: v.co = fn(v.co * s)
    for o in [*root.children_recursive, root]: bpy.data.objects.remove(o, do_unlink=True)
    ob = T.mesh_obj(name, bm, mats, "noline"); return ob, fr
SB = .86; PW0 = V((.01, .44, 0)); FLAT = .34; TH = D2(50); PAX, PLG = V((math.cos(TH), math.sin(TH), 0)), V((math.sin(TH), -math.cos(TH), 0))      # pants on the bench: scale, middle of the waist, flattening, slant
def on_bench(p):
    """lying on its back across the bench, waist in front of the tailor, legs to his left"""
    h = max(0, (.118 * SB - p.y)) * FLAT + .004; return PW0 + PAX * p.x - PLG * p.z + V((0, 0, BZ + h))
SH_ = .80                                                                         # pants held up in shot 1
def held(p): return V((p.x, p.y * .62, p.z))
NU, NV = 10, 12
class Flap:
    """the torn patch pocket: hinged along its bottom seam"""
    def __init__(s, name, fr, root):
        s.fr = fr; s.o = []; a, b = PKX; t, u = PKT
        for k, (mat, gr) in enumerate(((DENIM2, 0), (INKM, .006), (STITCH, 0), (sm("lin", "#a9c8ee", shade=(.62, .60, .78)), 0))):
            bm = bmesh.new()
            if k != 2: G = [[bm.verts.new((i, j, 0)) for j in range(NV + 1)] for i in range(NU + 1)]; [bm.faces.new((G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j])) for i in range(NU) for j in range(NV)]
            else: [bm.faces.new([bm.verts.new((i, q, 0)) for q in range(4)]) for i in range(36)]
            o = T.mesh_obj(f"{name}{k}", bm, mat, "noline"); o.parent = root; s.o.append(o)
        s.o[0].data.materials.append(DENIM2)
    def pose(s, pull, grip_x, ang, twist=0.0, curl=0.0):
        """pull = offset (m, world axes) of the mouth at the hand; ang = 0 sewn on .. pi hanging down"""
        a, b = PKX; t, u = PKT; H_ = (t - u) * SH_; Pp = {}
        for i in range(NU + 1):
            U = i / NU
            for j in range(NV + 1):
                v = j / NV; x = lerp(a + .01 * v, b - .008 * v, U); z = lerp(t, u, v); base = held(V((x, s.fr(x, z) - .009, z)) * SH_); hz = held(V((lerp(a + .01, b - .008, U), s.fr(lerp(a + .01, b - .008, U), u) - .011, u)) * SH_); d = (1 - v) * H_
                th = ang * (1 + twist * (U - .5)); w = 0
                if ang > .001:                                                    # rolls open over a small bend at the hinge
                    q = 0.; p = V(hz); n = 10; st = d / n
                    for m in range(n): al = th * min(1, (m + 1) / 4) + curl * (m / n) * math.sin(U * math.pi); p = p + V((0, -math.sin(al), math.cos(al))) * st
                    p.x += (x - lerp(a + .01, b - .008, U)) * SH_; k = min(1, ang / .5); p = base.lerp(p, k)
                else: p = base
                g = math.exp(-((x - grip_x) / .055) ** 2) * (1 - v) ** 1.35; p = p + V(pull) * g; Pp[i, j] = p
        co = []; nrm = {}
        for i in range(NU + 1):
            for j in range(NV + 1):
                e1 = Pp[min(NU, i + 1), j] - Pp[max(0, i - 1), j]; e2 = Pp[i, max(0, j - 1)] - Pp[i, min(NV, j + 1)]; n = e1.cross(e2); nrm[i, j] = n.normalized() if n.length > 1e-9 else V((0, -1, 0)); co += Pp[i, j][:]
        s.o[0].data.vertices.foreach_set("co", co); s.o[0].data.update(); co = []
        for i in range(NU + 1):
            for j in range(NV + 1): c = Pp[i, j]; m = Pp[NU // 2, NV // 2]; q = c - nrm[i, j] * .0035; ex = V((0, 0, 0)); ex += (Pp[1, j] - Pp[0, j]).normalized() * ((i == NU) - (i == 0)) * .006; ex += (Pp[i, 0] - Pp[i, 1]).normalized() * ((j == 0) - (j == NV)) * .006; co += (q + ex)[:]
        s.o[1].data.vertices.foreach_set("co", co); s.o[1].data.update(); co = []
        for i in range(NU + 1):                                                   # pale lining on the inside
            for j in range(NV + 1): co += (Pp[i, j] - nrm[i, j] * .0065)[:]
        s.o[3].data.vertices.foreach_set("co", co if ang > .15 else [0, 0, -9] * ((NU + 1) * (NV + 1))); s.o[3].data.update(); co = []
        def pt(U, v): x, y = U * NU, v * NV; i, j = min(NU - 1, int(x)), min(NV - 1, int(y)); fx, fy = x - i, y - j; return (Pp[i, j].lerp(Pp[i + 1, j], fx)).lerp(Pp[i, j + 1].lerp(Pp[i + 1, j + 1], fx), fy), nrm[i, j]
        path = [(.09, lerp(.04, .92, k / 12)) for k in range(13)] + [(lerp(.09, .91, k / 10), .92) for k in range(1, 11)] + [(.91, lerp(.92, .04, k / 12)) for k in range(1, 13)]
        for k in range(36):                                                       # yellow stitches as thin strips, on the outside only
            if k >= len(path) - 1: co += [0, 0, -9] * 4; continue
            (p, n), (q, n2) = pt(*path[k]), pt(*path[k + 1]); w = (q - p).cross(n).normalized() * .0019; p, q = p + n * .0025, q + n * .0025; co += [*(p - w), *(q - w), *(q + w), *(p + w)]
        s.o[2].data.vertices.foreach_set("co", co); s.o[2].data.update(); s.P = Pp

# ================================================================ the patent paper: cream sheet, ribbon and wax seal
PW, PH = .36, .46
def paper():
    r = _em("patent"); m = T.toon("patm", "#ffffff", tex=pic("patent", _patent, (720, 920)), shadow=(.80, .74, .86), ao=False, grad=.4); n = 10; bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); c = lambda u, v: V(((u - .5) * PW, .018 * math.cos((u - .5) * math.pi) * -1 + .012 * math.sin(v * 5), (v - .5) * PH))
    G = [[bm.verts.new(c(i / n, j / n)) for j in range(n + 1)] for i in range(n + 1)]
    for i in range(n):
        for j in range(n):
            f_ = bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
            for lp, (a, b) in zip(f_.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))): lp[uvl].uv = (a / n, b / n)
    o = T.mesh_obj("pat_s", bm, m, "noline"); o.parent = r; bm = bmesh.new(); g = .007
    G = [[bm.verts.new(c(i / n, j / n) + V((g * ((i == n) - (i == 0)), .004, g * ((j == n) - (j == 0))))) for j in range(n + 1)] for i in range(n + 1)]; [bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1])) for i in range(n) for j in range(n)]
    o = T.mesh_obj("pat_i", bm, INKM, "noline"); o.parent = r; sx, sz = .098, -.135; y = -.026
    for i, (dx, c_) in enumerate(((-.026, "#2f6fd0"), (.026, "#ffc62e"))):         # ribbon tails
        bm = bmesh.new(); q = [bm.verts.new((sx + dx * k + w, y - .001 * i, sz - h)) for k, w, h in ((0, -.017, 0), (0, .017, 0), (1.5, .017, .125), (1.5, 0, .105), (1.5, -.017, .125))]; bm.faces.new((q[0], q[4], q[3], q[2], q[1])); o = T.mesh_obj(f"pat_r{i}", bm, T.toon("rb" + c_[1:], c_, ao=False), "noline", smooth=False); o.parent = r
        bm = bmesh.new(); q = [bm.verts.new((sx + dx * k + w * 1.38, y + .003, sz - h * 1.045)) for k, w, h in ((0, -.017, 0), (0, .017, 0), (1.5, .017, .125), (1.5, 0, .105), (1.5, -.017, .125))]; bm.faces.new((q[0], q[4], q[3], q[2], q[1])); o = T.mesh_obj(f"pat_q{i}", bm, INKM, "noline", smooth=False); o.parent = r
    bm = bmesh.new(); N = 40; v = [bm.verts.new(((.047 + .004 * math.cos(i * math.tau / 8)) * math.cos(math.tau * i / N), -.010 * k, (.047 + .004 * math.cos(i * math.tau / 8)) * math.sin(math.tau * i / N))) for k in (0, 1) for i in range(N)]; bm.faces.new(v[N:]); [bm.faces.new((v[i], v[(i + 1) % N], v[N + (i + 1) % N], v[N + i])) for i in range(N)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    s = T.mesh_obj("pat_w", bm, sm("wax", "#d8232f", gloss=.5), "noline", smooth=False); s.parent = r; s.location = (sx, y - .003, sz); _hull(s, .005, taper=0); t = torus("pat_t", .030, .0045, (sx, y - .014, sz), (math.pi / 2, 0, 0), sm("wax2", "#ff6a5a"), c="noline", seg=26, rs=6); t.parent = r; q = star("pat_st", "#ff8a78"); q.scale = (.018,) * 3; q.location = (sx, y - .0145, sz); q.parent = r
    return r

# ================================================================ build
outside(); room(); rolls(); bench(); benchtop(); clutter(); H = horse(); BKP = rack(); rivet_bowl(); finish_uv()
PB, frB = pants("pb", SB, on_bench)
HP = _em("heldp"); PA, frA = pants("pa", SH_, held, flap=True); PA.parent = HP; FL = Flap("flp", frA, HP)
RVP = [(PKX[1] - .006, PKT[0] - .006), (PKX[0] + .006, PKT[0] - .006), (-.092, -.046), (-.216, -.112)]    # four corners to rivet (unit jeans x, z), from his left hand to his right
RR = .028
def cloth_at(x, z): return on_bench(V((x, frB(x, z) - (.009 if x > 0 else .001), z)) * SB)
RVW = [cloth_at(*q) for q in RVP]; RVO = [rivet(f"pr{i}", RR) for i in range(4)]
HM = hammer("hm", .25); HL_ = .25; RVH = rivet("rvh", .042); PAT = paper(); PAT.scale = (1.08,) * 3
jd = davis(); ls = levi(); cu = miner("cu", shirt="#f0862e", hat="#7a5a48", hair="#4a2f22", seed=11)
BOWL = [o for o in bpy.data.objects if o.name.startswith(("bwl", "bwb", "bwf", "bwr")) and o.parent is None]
stars = [star(f"ts{i}", c) for i, c in enumerate(("#ffffff", "#fff3a0", "#ffd84a") * 5)]
rays = []
for i in range(7): rays.append((rod(f"ray{i}", (0, 0, 0), (0, 0, 1), .02, T.flat("rayy", "#ffe03a", 1.1), c="noline"), rod(f"rayi{i}", (0, 0, 0), (0, 0, 1), .02, INKM, c="noline")))
thr = [T.mesh_obj(f"thr{i}", T.bm_box(.034, .004, .0055), STITCH, "noline", smooth=False) for i in range(12)]
fall = [rivet(f"fr{i}", .026) for i in range(4)]
def show(on, *os_):
    for r in os_:
        r = r.ch.root if isinstance(r, Act) else r
        for o in [r, *r.children_recursive]: o.hide_render = not on

# ================================================================ acting helpers
def grip(a, f, **t):
    for s in "LR":
        if t.get(s) is not None:
            d = (a.ch.hand_world(s) - t[s]).length
            if d > .012: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def face_cam(o, p): d = cam.matrix_world.translation - p; o.rotation_euler = (0, 0, math.atan2(d.x, -d.y))
def twinkle(i, p, f, f0, k=.07, n=11, drift=(0, 0, 0)):
    u = (f - f0) / n; s = stars[i]
    if 0 <= u < 1: q = k * math.sin(math.pi * min(1, u * .92 + .10)); s.scale = (q,) * 3; s.location = V(p) + V(drift) * eo(u, 2); s.rotation_euler = (0, .9 * u + i, cam_yaw(p))
def cam_yaw(p): d = cam.matrix_world.translation - V(p); return math.atan2(d.x, -d.y)

# ================================================================ shot 1: the pocket rips
def shot_rip(f):
    show(False, ls, HM, RVH, PAT, PB, *RVO, *BOWL); show(True, jd, cu, HP); t = f - RIP
    sw = .012 * math.sin(f * .16); jolt = math.exp(-max(0, t) / 5) * math.sin(max(0, t) * .9) if t > 0 else 0
    tug = key(f, ((480, .25), (487, .25), (492, 1), (497, .35), (502, 1.0), (508, .55), (RIP - 1, 1.9)))[0] if t < 0 else 0
    hp = V((-.235 + .010 * tug + sw - .03 * jolt, -1.00 - .010 * tug, .885 + .006 * math.sin(f * .11) + .02 * jolt)); HP.location = hp; HP.rotation_euler = (.0, .02 * math.sin(f * .16) - .04 * tug * .5 + .10 * jolt, .06)
    bpy.context.view_layer.update(); mw = HP.matrix_world; gx = lerp(*PKX, .62); g0 = V((gx, frA(gx, PKT[0]) - .009, PKT[0])) * SH_; pl = V((.040, -.035, .012)) * tug
    if t < 0: FL.pose(pl, gx, 0)
    else:
        ang = 2.95 - 2.95 * math.exp(-t / 5.5) * math.cos(t * .36) + .06 * math.sin(f * .35) * min(1, t / 10); FL.pose(V((.078, -.066, .023)) * max(0, 1 - t / 3) ** 2, gx, max(.02, min(3.02, ang)), .10 * math.sin(f * .3) + .16, .18 * math.sin(f * .4))
    bpy.context.view_layer.update()
    lgp = mw @ (held(g0) + V((.0, -.018, .006)) + pl)
    hl, hr = mw @ V((.232 * SH_, -.030, .004)), mw @ V((-.232 * SH_, -.030, .004))
    jd.at(-.235, -.70, 3); k = ss(t / 6)
    jd.pose(f, "worried" if f < 494 else "nervous" if t < 0 else "shock" if t < 17 else "worried", armL=hl, armR=hr, look=1 if t < 0 else 0, head_yaw=lerp(.16, .02, k) + .03 * math.sin(f * .1), head_nod=.10 * (1 - k) + .02, head_tilt=.05 * math.sin(f * .09) + .10 * jolt, lean=-.03 * jolt)
    grip(jd, f, L=hl, R=hr)
    cu.at(.335, -.93, lerp(-26, -14, k)); rec = wp(cu, (-.30, -.10, .93)); pt_ = wp(cu, (-.24, -.27, .80 + .012 * math.sin(f * .6))); hc = lgp if t < 0 else mix(lgp if t == 0 else mw @ (held(g0) + V((.078, -.084, .03))), rec, eo(t / 5, 2)) if t < 9 else mix(rec, pt_, ss((t - 9) / 6))
    hip = V((.165, -.045, .66)); sh_ = V((.29, -.17, .90 + .02 * math.sin(f * .3))); hv = tuple(hip.lerp(sh_, ss((t - 8) / 7)))
    cu.pose(f, "angry" if t < 0 else "shock" if t < 9 else "angry", armR=hc, armL=hv, look=-1, head_yaw=-.12, head_tilt=-.05 * tug + .06 * math.sin(f * .2) * k, lean=-.05 * tug + .10 * jolt, head_nod=.05)
    if t < 0: grip(cu, f, R=hc)
    for i, o in enumerate(thr):                                                   # broken stitches fly off and fall
        u = t; vx, vy, vz = .012 * math.cos(i * 2.4) + .004, -.010 - .004 * (i % 3), .020 + .006 * (i % 4); p0 = mw @ (held(V((lerp(*PKX, (i % 6) / 5), frA(.12, -.1) - .01, lerp(*PKT, .1 + .7 * (i % 4) / 3))) * SH_)); z = p0.z + vz * u - .0030 * u * u
        o.location = (p0.x + vx * u, p0.y + vy * u, max(.012, z)) if u >= 0 else (0, 0, -20); o.rotation_euler = (0, i + (u * .5 if z > .012 else 0), i * .7) if z > .012 else (math.pi / 2, 0, i)
    if 0 <= t < 12:
        for i in range(4): a = -.4 + i * 1.0; p = mw @ (g0 + V((0, -.05, 0))); twinkle(i, p, f, RIP, .055, 9, (.17 * math.cos(a), -.03, .17 * math.sin(a)))
# ================================================================ hammer, rivets on the bench
def rivets_at(f):
    for i, o in enumerate(RVO):
        on = f >= HITS[i]; p = RVW[i]; o.location = p + V((0, 0, .0 if on else .024)); o.rotation_euler = (0, 0, 0) if on else (.06 * (i - 1), .07 * (1 - i % 2 * 2), 0)
def rest_hammer(): hold(HM, (-.44, .10, BZ + .017), (.72, -.60, .075), (-3, -5, BZ + .017))
JY = .80
def shot_idea(f):
    show(False, ls, cu, HP, PAT, *RVO); show(True, jd, PB, HM, RVH); rest_hammer()
    tm = ss((f - IDEA) / 5); gr = ss((f - GRAB + 9) / 8); up = ss((f - GRAB - 4) / 9); hop = .05 * math.sin(math.pi * min(1, max(0, (f - IDEA - 1) / 9)))
    jd.at(.0 - .055 * gr * (1 - .4 * up), JY, 0); chin = wp(jd, (-.262 + .012 * math.sin(f * .75), -.07, 1.185 + .014 * math.sin(f * .75))); pat_ = wp(jd, (.12, -.335, .715 + .008 * abs(math.sin(f * .25))))
    dv = BWL + V((.035, .045, .140)); dv.x += .012 * math.sin(f * .9) * (GRAB - 1 <= f < GRAB + 4); hold_ = V((-.335, .52, 1.05)) + V((.004 * math.sin(f * .2), 0, .008 * math.sin(f * .13)))
    hr = mix(mix(chin, dv + V((0, .0, .10)), gr, .02) if f < GRAB - 2 else mix(dv + V((0, 0, .10 * max(0, (GRAB - f) / 2))), dv, 1), hold_, up, .02)
    lu = wp(jd, (.25, -.20, 1.02 + .015 * math.sin(f * .4))); hl = mix(pat_, lu, tm * (1 - ss((f - IDEA - 12) / 8))); hl = mix(hl, pat_, 0)
    e = "confused" if f < IDEA else "shock" if f < IDEA + 11 else "grin" if f < SHOWN + 3 else "happy"
    jd.pose(f, e, armL=hl, armR=hr, look=0 if f < IDEA - 8 or f > SHOWN + 2 else -1, bob=hop + .004 * math.sin(f * .1), head_yaw=lerp(.10, -.20, tm) * (1 - .6 * up) , head_nod=lerp(.13, .04, tm) + .06 * gr * (1 - up), head_tilt=lerp(.10, -.03, tm) + .03 * math.sin(f * .1), lean=.08 * gr * (1 - up))
    grip(jd, f, R=hr, L=hl if f > IDEA + 21 or f < IDEA else None)
    q = hr + V((0, -.012, lerp(-.075, .050, ss((f - GRAB - 2) / 7)))); RVH.location = q if f >= GRAB + 2 else (0, 0, -20); RVH.rotation_euler = (.95, .0, .12 + .25 * math.sin(f * .12))
    for i, o in enumerate(fall):                                                  # a few rivets slide off his hand back into the bowl
        t0 = GRAB + 5 + 2 * i; u = f - t0; o.location = (0, 0, -20)
        if 0 <= u:
            s0 = mix(dv, hold_, ss((t0 - GRAB - 4) / 9), .02); x = lerp(s0.x, BWL.x - .06 + .05 * i, min(1, u / 8)); y = lerp(s0.y - .03, BWL.y - .04 * (i % 2), min(1, u / 8)); z = max(BWL.z + .158, s0.z + .01 * u - .0045 * u * u); o.location = (x, y, z); o.rotation_euler = (u * .4 if z > BWL.z + .159 else .5, .3 * i, 0)
    hc = head(jd); u = (f - IDEA) / 16
    for i, o in enumerate(rays):
        a = (i - 3) * .42; k = eo(u * 1.6, 3) * (1 - ss((u - .55) / .45)) if 0 < u < 1 else 0; k = k if k > .22 else 0; d = V((math.sin(a), 0, math.cos(a))); c = hc + V((0, .12, 0)); r0 = .325 + .05 * eo(u, 2); L_ = (.13 if i % 2 else .18) * k; [(T.stick(q_, c + d * (r0 - e_) + V((0, e_ * 3, 0)), c + d * (r0 + max(L_, .001) + e_) + V((0, e_ * 3, 0)), .013 * min(1, k * 1.5) + 1e-5 + e_), setattr(q_, "hide_render", k < .03)) for q_, e_ in zip(o, (0, .007))]
    for i, (o_, dx, dz, k) in enumerate(((-2, -.055, .055, .055), (4, .055, .06, .040), (9, -.065, -.01, .045), (15, .0, .075, .045))): twinkle(i, q + V((dx, -.06, dz)), f, SHOWN + o_, k)
    for i, (dx, dy) in enumerate(((-.05, -.06), (.06, -.02), (.0, .05))): twinkle(5 + i, BWL + V((dx, dy - .05, .19)), f, IDEA - 6 + 4 * i, .055)
# ================================================================ shot 3: blanket and horse
def shot_blanket(f):
    show(False, ls, cu, HP, PAT, *RVO); show(True, jd, PB, HM, RVH); rest_hammer()
    tgt = bpy.data.objects["bkq12"].matrix_world.translation; jd.at(-.655, .62, -28)
    a = V((-.90, .45, 1.0)); b = tgt + V((.040, -.075, .035)); k = ss((f - TAP + 15) / 14); tap = .016 * max(0, math.sin((f - TAP) * .5)) if TAP <= f < TAP + 13 else 0; hr = mix(a, b, k, .02) + V((0, -tap, 0)) + V((0, 0, .006 * math.sin(f * .2) * (1 - k)))
    pr = ss((f - TAP + 4) / 7); hl = mix(wp(jd, (.20, -.13, .62)), wp(jd, (.27, -.12, 1.03 + .012 * math.sin(f * .35))), pr, .02)
    jd.pose(f, "smug" if f < TAP - 2 else "grin" if f < TAP + 13 else "happy", armR=hr, armL=hl, look=-1 if f < TAP + 8 else 0, head_yaw=lerp(-.28, .22, ss((f - TAP - 5) / 8)), head_nod=.07 * (1 - pr), head_tilt=.05 * math.sin(f * .12) - .04 * k, lean=.05 * k, bob=.010 * abs(math.sin(f * .3)) * pr)
    grip(jd, f, R=hr); RVH.location = hr + V((-.030, .012, .030)) ; RVH.rotation_euler = (1.45, 0, -.15)
    for i, (dx, dz) in enumerate(((-.05, .06), (-.09, -.01), (.0, .09), (-.05, -.07))): twinkle(i, tgt + V((dx, -.10, dz)), f, TAP + (0, 3, 6, 9)[i], .075)
    for i, n in enumerate((0, 2, 4, 1, 3)): p = bpy.data.objects[f"bkr{n}"].matrix_world.translation; twinkle(6 + i, p + V((.0, -.05, .02)), f, TAP + 2 + 3 * i, .055)
# ================================================================ shot 4: hammering
DIRS = [V((.985, -.17, 0)), V((.80, -.60, 0)), V((.55, -.83, 0)), V((.25, -.97, 0))]
def swing(f):
    """(which rivet, angle of the hammer above contact, blend from the last place)"""
    i = next((k for k, h in enumerate(HITS) if f <= h), 3); h = HITS[i]; h0 = HITS[i - 1] if i else CUT4 - 5
    if f > HITS[3]: u = min(1, (f - HITS[3]) / 8); return 3, 1.05 * ss(u) + .16 * math.sin(min(1, u * 2) * math.pi) * 0, 1
    n = h - h0; u = (f - h0) / n; dn = 4 / n                                       # bounce up, hang, slam down in four frames
    a = 1.18 * eo(u / (1 - dn), 2.2) if u < 1 - dn else 1.18 * (1 - ((u - 1 + dn) / dn) ** 2.0)
    return i, a, ss(u / (1 - dn) * 1.15)
def shot_hammer(f):
    show(False, ls, cu, HP, PAT, RVH); show(True, jd, PB, HM, *RVO); rivets_at(f); i, a, k = swing(f); j = max(0, i - 1) if f <= HITS[3] else 3
    P1, P0 = [RVW[q] + V((0, 0, RR * .52 + .0015)) for q in (i, j)]; d = DIRS[j].lerp(DIRS[i], k).normalized(); tp = P0.lerp(P1, k); up = V((0, 0, 1)); ca, sa = math.cos(a), math.sin(a)
    hc_ = tp - d * HL_ + up * .065; hn = hc_ + up * .10 * sa - d * .02 * sa                                                           # hand height with the swing
    Y = (d * ca + up * sa + V((-.62, 0, 0)) * sa * sa).normalized(); Z = up * ca - d * sa; Z = (Z - Y * Z.dot(Y)).normalized(); X = Y.cross(Z); HM.location = hn; HM.rotation_euler = Matrix((X, Y, Z)).transposed().to_euler()
    bx = lerp(.12, .0, ss((f - 686) / 34)); jd.at(bx, JY, 0)
    lt = [V(q) + V((0, 0, BZ + .090)) for q in ((.235, .475, 0), (.130, .478, 0), (.125, .475, 0), (.122, .470, 0))]; hl = mix(lt[j], lt[i], ss(k * 1.3 - .1), .035)
    dn_ = f > HITS[3] + 2; imp = max(0, 1 - min(abs(f - h) for h in HITS) / 3); fin = ss((f - HITS[3] - 2) / 6); hl = mix(hl, wp(jd, (.25, -.20, 1.04)), fin, .02)
    jd.pose(f, "angry" if f < HITS[0] - 3 else "grin" if not dn_ else "laugh", armR=hn, armL=hl, look=0, head_nod=.17 - .06 * imp - .16 * fin, head_yaw=lerp(-.10, .06, k) * (1 - fin) * (1 if i % 2 else -1) * .5, head_tilt=.04 * math.sin(f * .24), lean=.06 + .05 * imp - .06 * fin, bob=-.012 * imp)
    grip(jd, f, R=hn, L=hl if not dn_ else None)
    for h_, p in zip(HITS, RVW):
        if h_ <= f < h_ + 11:
            for q in range(6): b_ = q * math.tau / 6 + .35; twinkle(q + (6 if HITS.index(h_) % 2 else 0), p + V((0, -.03, .035)), f, h_ - 2, (.060, .042)[q % 2], 11, (.17 * math.cos(b_), -.05, .13 * abs(math.sin(b_)) + .03))
    if fin > .3:
        for q in range(3): twinkle(12 + q, RVW[(0, 2, 3)[q]] + V((.0, -.03, .035)), f, HITS[3] + 5 + 2 * q, .06, 8)
# ================================================================ shots 5 and 6: Levi and the patent
WK = Walk([(.92, -.86), (.42, -.90)], CUT5 - 12, CUT5 + 16)
def hold_paper(c, yaw, tilt=0.0): PAT.location = c; PAT.rotation_euler = (tilt, 0, yaw); bpy.context.view_layer.update(); return PAT.matrix_world
def shot_enter(f):
    show(False, cu, HP, RVH); show(True, jd, ls, PB, PAT, HM, *RVO); rivets_at(F1); rest_hammer(); t = f - CUT5; arr = ss((f - CUT5 - 17) / 10)
    d = WK.dist(f); p = WK.pos(d); wav = .010 * math.sin(f * .3) * (1 - arr); c = V((p.x - .10 - .03 * arr, p.y - .235 - .02 * arr, .715 + .018 * abs(math.sin(d * 9)) * (1 - arr) + wav)); mw = hold_paper(c, .10 * (1 - arr) - .05, -.10); hl = mw @ V((PW * .47, -.005, .0)); lead = ss((f - CUT5 - 20) / 12)
    hr = None
    if f < CUT5 + 16: WK.go(ls, f, yaw_end=-50, turn=9, expr="grin", armL=hl, head_yaw=.85, look=0)
    else: ls.at(p.x, p.y, -50); hr = mix(wp(ls, (-.175, 0, .53)), V((.08, -1.0, .86)), lead, .02); ls.pose(f, "grin", armL=hl, armR=hr, head_yaw=lerp(.55, .10, lead), head_tilt=.04 * math.sin(f * .13), lean=.03 * lead)
    grip(ls, f, L=hl)
    s = ss((f - CUT5 - 4) / 8); jd.at(-.36, -.88, lerp(20, lerp(46, 40, ss((f - CUT5 - 20) / 6)), s)); wow = f < CUT5 + 21; dr = mix(wp(jd, (-.20, -.16, .60)), wp(jd, (-.245, -.15, 1.0)), ss((f - CUT5 - 6) / 7)); dr = mix(dr, V((-.10, -1.04, .85)), ss((f - CUT5 - 20) / 12)); dl = mix(wp(jd, (.19, -.05, .56)), wp(jd, (.245, -.15, 1.0)), ss((f - CUT5 - 6) / 7)); dl = mix(dl, wp(jd, (.19, -.09, .60)), ss((f - CUT5 - 20) / 8))
    jd.pose(f, "smile" if t < 6 else "shock" if wow else "happy", armR=dr, armL=dl, look=1 if wow else 0, head_yaw=lerp(.0, -.12, s) - .30 * ss((f - CUT5 - 19) / 6), head_tilt=.05 * math.sin(f * .14), bob=.03 * math.sin(math.pi * min(1, max(0, (t - 7) / 8))), lean=.03 * lead)
    for i, (dx, dz) in enumerate(((-.22, .20), (.21, .27), (-.20, -.12))): twinkle(i, c + V((dx, -.05, dz)), f, CUT5 + 6 + 5 * i, .06)
def shot_shake(f):
    show(False, cu, HP, RVH); show(True, jd, ls, PB, PAT, HM, *RVO); rivets_at(F1); rest_hammer(); t = f - SHAKE; m = ss((t + 7) / 6.5) if t < 0 else 1
    pump = .034 * math.sin(max(0, t) * .62) * math.exp(-max(0, t - 12) / 9) if t > 0 else 0; cl = V((-.018, -1.055, .925 + pump))
    c = V((.0, -1.165, .585 + .006 * math.sin(f * .1))); mw = hold_paper(c, .02 * math.sin(f * .09), -.10); pl, pr = mw @ V((PW * .46, -.012, PH * .33)), mw @ V((-PW * .46, -.012, PH * .33))
    sq = .5 + .5 * math.sin(f * .09); y1 = 50; jd.at(-.325, -.88, 48); ls.at(.325, -.90, -48); a, b = cl + V((-.021, .002, .004)), cl + V((.021, .004, -.004)); a0, b0 = V((-.13, -1.03, .84)), V((.10, -1.02, .86)); ha, hb = mix(a0, a, m), mix(b0, b, m)
    tc_ = ss((f - 790) / 9); nod = .05 * math.sin(max(0, t) * .62) * (t < 22)
    jd.pose(f, "happy" if t < 0 else "laugh" if t < 16 else "happy", armR=ha, armL=pr, look=0, head_yaw=lerp(-.10, -.52, tc_), head_nod=nod, head_tilt=.06 * math.sin(f * .11) - .05 * tc_, lean=.10)
    ls.pose(f, "grin" if t < 16 else "smug" if t < 24 else "grin", armR=hb, armL=pl, look=0, head_yaw=lerp(.10, .50, tc_), head_nod=-nod, head_tilt=.05 * math.sin(f * .12 + 2) + .05 * tc_, lean=.08)
    grip(jd, f, R=ha, L=pr); grip(ls, f, R=hb, L=pl)
    for i in range(6): a_ = i * math.pi / 5; twinkle(i, cl + V((0, -.06, .02)), f, SHAKE, .042, 12, (.13 * math.cos(a_), -.02, .03 + .10 * math.sin(a_)))
    for i, (dx, dz, t0) in enumerate(((.10, -.11, 6), (.15, -.17, 12), (-.23, .20, 18), (.23, .22, 24), (.10, -.12, 33))): twinkle(7 + i, c + V((dx, -.06, dz)), f, SHAKE + t0, .055)

# ================================================================ cameras
CAMS = [(F0, 0, CUT2, (-.62, -4.20, 1.42), (.06, -.92, .98), 38, (-.36, -3.95, 1.36), (.06, -.92, .97), 38, -.6, 4.0, V((.05, -.95, 1.0)), .15),
        (CUT2, 0, IDEA + 6, (.40, -2.80, 1.84), (-.06, .5, 1.0), 38, (.30, -2.60, 1.78), (-.06, .5, 1.0), 38, .6, 4.0, V((0, .55, 1.0)), .1),
        (IDEA + 2, 18, CUT3, (.30, -2.60, 1.78), (-.06, .5, 1.0), 38, (-.05, -1.95, 1.58), (-.14, .5, 1.02), 38, .6, 3.6, V((-.15, .5, 1.0)), .2),
        (CUT3, 0, CUT4, (-.62, -2.75, 1.52), (-.98, .85, 1.12), 38, (-.92, -2.40, 1.46), (-.98, .85, 1.12), 38, -.6, 4.5, V((-1.0, .75, 1.0)), .15),
        (CUT4, 0, CUT5, (-.55, -1.75, 2.10), (.11, .40, .92), 38, (-.08, -1.60, 2.0), (.11, .40, .94), 38, .8, 2.8, V((.08, .5, .8)), .15),
        (CUT5, 0, CUT6, (-.70, -4.50, 1.40), (.11, -.9, .97), 38, (-.44, -4.20, 1.36), (.035, -.9, .96), 39.5, -.5, 4.0, V((.05, -.95, 1.0)), .2),
        (CUT6, 0, F1, (.12, -3.90, 1.36), (.03, -.95, .94), 40.5, (-.10, -3.74, 1.32), (.035, -.95, .94), 40.5, .6, 4.0, V((0, -.98, .95)), .15)]
KICKS += [(RIP, .45), (IDEA + 1, .25), *[(h, .38) for h in HITS], (SHAKE, .30)]
def anim(f):
    cams(f, CAMS)
    for s in stars: s.scale = (0,) * 3
    for o in thr + fall: o.location = (0, 0, -20)
    for o in rays: o[0].hide_render = o[1].hide_render = True
    pose_horse(f, *((.55 * ss((f - CUT3 - 6) / 12), .10 * max(0, math.sin((f - TAP) * .35)) * (TAP < f < TAP + 18), 1) if CUT3 <= f < CUT4 else (.25, 0, 1)))
    show(f < CUT6, *BOWL)
    (shot_rip if f < CUT2 else shot_idea if f < CUT3 else shot_blanket if f < CUT4 else shot_hammer if f < CUT5 else shot_enter if f < CUT6 else shot_shake)(f)
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects))
    run(anim)
