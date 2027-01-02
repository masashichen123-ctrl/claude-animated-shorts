# The world round the bus stop: road that ends in a flower bed, bench, pole, hedge, far road, the nursing home with its warm window. Used by scene_stop, scene_pole and scene_wait.
import os; os.environ["BLIGHT"] = "autumn"
from gkit import *; from gkit import _em, _hull
XS, YS = -.92, .52                     # foot of the pole
XB, YB = 0., .62                        # bench
YH = 7.6; HX0, HX1 = 1.55, 7.35; OX0, OX1, OZ0, OZ1 = 3.05, 5.95, .42, 2.42      # home front and its big window
SUN = bpy.data.objects["sun"]
def sunat(az, el, col=(1., .74, .40), e=None):
    """az = where the light comes from, degrees (0 = from the camera side, + = from the left); el = height"""
    a, b = D2(az), D2(el); SUN.rotation_euler = V((math.sin(a) * math.cos(b), math.cos(a) * math.cos(b), -math.sin(b))).to_track_quat("-Z", "Y").to_euler()
def grass(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#a8b848"); r = random.Random(3)
    for i in range(90): x, y = r.uniform(.03, .97) * w, r.uniform(.03, .97) * h; d.line((x, y, x + 7, y - 20), fill="#839a38", width=6); d.line((x + 12, y, x + 13, y - 24), fill="#839a38", width=6)
    for i in range(46): x, y = r.uniform(.04, .96) * w, r.uniform(.04, .96) * h; a = r.uniform(0, 3); c = r.choice(LEAFC[:4]); d.polygon([(x + 17 * math.cos(a), y + 17 * math.sin(a)), (x + 8 * math.cos(a + 1.5), y + 8 * math.sin(a + 1.5)), (x - 15 * math.cos(a), y - 15 * math.sin(a)), (x + 8 * math.cos(a - 1.5), y + 8 * math.sin(a - 1.5))], fill=c)
def paving(d, S):
    w, h = S; n = 4; q = w / n; r = random.Random(7); d.rectangle((0, 0, w, h), fill="#8d7f9c")
    for i in range(n):
        for j in range(-1, n): x, y = i * q, j * q + (i % 2) * q / 2; d.rounded_rectangle((x + 5, y + 5, x + q - 5, y + q - 5), 14, fill=r.choice(("#d8c4bc", "#e2d0c4", "#cfb8b4", "#dcc8bc")))
def tarmac(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#6f6890"); r = random.Random(2)
    for i in range(170): x, y, a = r.uniform(0, w), r.uniform(0, h), r.uniform(3, 8); d.ellipse((x - a, y - a, x + a, y + a), fill=r.choice(("#655e86", "#7a739c", "#5f5880")))
def bricks(d, S, a="#e8a878", b="#c87a58", c=("#eeb084", "#e2a070", "#f2ba90")):
    w, h = S; r = random.Random(4); n = 14; m = 7; d.rectangle((0, 0, w, h), fill=b)
    for i in range(n):
        for j in range(-1, m + 1): x = (j + .5 * (i % 2)) * w / m; d.rectangle((x + 4, i * h / n + 4, x + w / m - 4, (i + 1) * h / n - 4), fill=r.choice(c))
def wallpaper(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ffc85a"); q = w / 8
    for i in range(8): d.rectangle((i * q, 0, i * q + q * .42, h), fill="#ffd678")
    for i in range(8):
        for j in range(6): x, y = (i + .71) * q, (j + .3 + .5 * (i % 2)) * h / 6; d.ellipse((x - 11, y - 11, x + 11, y + 11), fill="#f08a4a")
def cat(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ff9ab8"); I = "#3a2030"; d.ellipse((w * .22, h * .62, w * .78, h * 1.5), fill="#e8943a"); d.ellipse((w * .27, h * .24, w * .73, h * .80), fill="#f2a84a")
    for q in (-1, 1): X = lambda a: w * (.5 + q * a); d.polygon([(X(.21), h * .42), (X(.20), h * .10), (X(.06), h * .28)], fill="#f2a84a"); d.ellipse((X(.09) - 20, h * .44, X(.09) + 20, h * .44 + 52), fill=I); d.arc((X(.035) - 26, h * .56, X(.035) + 26, h * .65), 0, 180, fill=I, width=9)
    d.polygon([(w * .47, h * .565), (w * .53, h * .565), (w * .50, h * .60)], fill="#e0506a")
HOMEO = []
def _home():
    BR = gt("brick", tex("gb_brick", (1000, 1000), bricks)); TR = gm("trim", "#fff4e2", shade=(.74, .70, .90)); RF = gm("roof", "#c8483a", shade=(.58, .46, .70)); W_ = HX1 - HX0; XM = (HX0 + HX1) / 2; H1 = 5.35
    # front wall in pieces round the big window (joints covered by corner stones and trims)
    for n, x0, x1, z0, z1 in (("a", HX0, OX0, 0, H1), ("b", OX1, HX1, 0, H1), ("c", OX0, OX1, 0, OZ0), ("d", OX0, OX1, OZ1, H1)): q = wb("hw" + n, x1 - x0, .24, z1 - z0, ((x0 + x1) / 2, YH + .12, (z0 + z1) / 2), BR, 2.0, c="noline"); q.data.materials[0] = BR
    wb("hside", .24, 3.2, H1, (HX0 + .12, YH + 1.82, H1 / 2), BR, 2.0, c="noline"); wb("hside2", .24, 3.2, H1, (HX1 - .12, YH + 1.82, H1 / 2), BR, 2.0, c="noline")
    for x in (HX0 - .02, HX1 + .02): hb(f"hc{x}", .22, .30, H1 + .1, (x, YH + .06, H1 / 2), TR, .02, .020)
    hb("hband", W_ + .1, .12, .14, (XM, YH - .02, 2.98), TR, .02, .018); hb("hplinth", W_ + .12, .14, .24, (XM, YH - .02, .10), gm("plin", "#9a86a8"), .02, .018)
    bm = bmesh.new(); pr = [(HX0 - .35, H1 - .05), (HX1 + .35, H1 - .05), (HX1 - .9, H1 + 1.7), (HX0 + .9, H1 + 1.7)]; A_ = [bm.verts.new((x, YH - .35 + (1.4 if i > 1 else 0), z)) for i, (x, z) in enumerate(pr)]; B_ = [bm.verts.new((x, YH + 3.8 - (1.4 if i > 1 else 0), z)) for i, (x, z) in enumerate(pr)]; bm.faces.new(A_); bm.faces.new(B_); [bm.faces.new((A_[i], A_[(i + 1) % 4], B_[(i + 1) % 4], B_[i])) for i in range(4)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("hroof", bm, RF, "noline", smooth=False); _hull(o, .032, taper=0)
    hb("hgut", W_ + .8, .18, .14, (XM, YH - .38, H1 - .06), TR, .03, .018)
    for i, x in enumerate((HX0 + 1.5, HX1 - 1.5)): hb(f"hdm{i}", 1.0, 1.2, .95, (x, YH + .55, H1 + .65), TR, .02, .022); hb(f"hdg{i}", .62, .05, .60, (x, YH - .06, H1 + .66), GLOW, .01, .016); q = hb(f"hdr{i}", 1.3, 1.5, .16, (x, YH + .5, H1 + 1.20), RF, .03, .022)
    hb("hch", .5, .5, 1.3, (XM + .3, YH + 1.7, H1 + 2.0), gm("chim", "#b8604a"), .03, .022)
    # upper windows, lit
    for i in range(4):
        x = lerp(HX0 + .85, HX1 - .85, i / 3); q = box(f"hg{i}", .92, .05, 1.20, (x, YH - .005, 4.15), GLOW, 0, c="noline"); q.visible_shadow = False; b = .06; o = lattice(f"hl{i}", [(x - .52, x - .44), (x - .035, x + .035), (x + .44, x + .52)], [(3.50, 3.58), (4.20, 4.27), (4.72, 4.80)], YH - .13, YH - .02, TR, "noline"); _hull(o, .015, taper=0); hb(f"hs{i}", 1.22, .24, .09, (x, YH - .08, 3.46), TR, .02, .015)
        blob(f"hfb{i}", [((-.42 + .14 * j, 0, .03 * (j % 2)), (.105, .09, .10), O_) for j in range(7)], gm("fl" + str(i % 2), ("#ff5a4a", "#ffb52e")[i % 2]), .014, None).location = (x, YH - .20, 3.60)
        [setattr(ell_(f"hcu{i}{s}", (.15, .03, .52), (x + s * .33, YH - .036, 4.16), gm("cur", "#ff9a5a"), 0), "visible_shadow", False) for s in (-1, 1)]
    # door of the home, wide open porch
    hb("hdoor", .92, .10, 1.98, (2.28, YH - .01, .99), gm("hdoor", "#1f8f8a"), .02, .016); hb("hdf", 1.14, .06, 2.12, (2.28, YH - .005, 1.04), TR, .02, .016); q = box("hdw", .56, .13, .70, (2.28, YH - .012, 1.42), GLOW, .01, c="noline"); ell_("hdk", (.045,) * 3, (2.60, YH - .10, .95), GOLDM, .012); hb("hdr", 1.5, .95, .10, (2.28, YH - .42, 2.36), RF, .03, .018); hb("hst", 1.3, .7, .12, (2.28, YH - .30, .05), gm("step", "#b8a4b4"), .02, .015)
    # big window frame
    o = lattice("bw", [(OX0 - .10, OX0 + .02), (OX0 + .96, OX0 + 1.03), (OX1 - 1.03, OX1 - .96), (OX1 - .02, OX1 + .10)], [(OZ0 - .10, OZ0 + .02), (OZ1 - .50, OZ1 - .44), (OZ1 - .02, OZ1 + .10)], YH - .12, YH + .10, TR, "noline"); _hull(o, .015, taper=0); hb("bws", OX1 - OX0 + .5, .34, .09, ((OX0 + OX1) / 2, YH - .12, OZ0 - .13), TR, .02, .015)
    # the room behind it
    XC = (OX0 + OX1) / 2; WP = emit_tex("gb_wpm", tex("gb_wp", (1000, 1000), wallpaper), 1.0); q = box("rw", 4.6, .1, 3.0, (XC, YH + 3.0, 1.5), WP, 0, c="noline"); uvplane(q); q.visible_shadow = False
    for s in (-1, 1): q = box(f"rs{s}", .1, 2.8, 3.0, (XC + s * 2.2, YH + 1.62, 1.5), T.flat("gb_rs", "#e8a44a"), 0, c="noline"); q.visible_shadow = False
    q = box("rf", 4.6, 2.8, .1, (XC, YH + 1.62, .05), T.flat("gb_rfl", "#c8703a"), 0, c="noline"); q.visible_shadow = False; q = box("rc", 4.6, 2.8, .1, (XC, YH + 1.62, 2.92), T.flat("gb_rc", "#ffe2a0"), 0, c="noline"); q.visible_shadow = False
    framed("rp1", tex("gb_cat", (700, 575), cat), .56, .46, (XC - .95, YH + 2.94, 1.85), "#8a4a2a"); q = framed("rp2", tex("gb_sea", (700, 520), lambda d, S: (grad(d, S, "#8fd0f8", "#fff0c8"), d.rectangle((0, S[1] * .6, *S), fill="#3f9ad8"), d.polygon([(S[0] * .45, S[1] * .62), (S[0] * .45, S[1] * .2), (S[0] * .72, S[1] * .58)], fill="#fff6e8"), d.polygon([(S[0] * .28, S[1] * .64), (S[0] * .74, S[1] * .64), (S[0] * .66, S[1] * .76), (S[0] * .36, S[1] * .76)], fill="#c8483a"))), .70, .50, (XC + .75, YH + 2.94, 1.80), "#ffc62e")
    lth("rl", [(.05, .30), (.10, .28), (.34, .02), (.32, 0), (.06, .24), (0, .26)], gm("rlamp", "#e8483a", gloss=.3), (XC, YH + 1.55, 1.98), .010); hrod("rlc", V((XC, YH + 1.55, 2.26)), V((XC, YH + 1.55, 2.9)), .012, INKT, 0); q = ell_("rlb", (.09,) * 3, (XC, YH + 1.55, 2.03), T.flat("gb_bulb", "#fff8c8", 1.4), 0); q.visible_shadow = False
    P_ = T.point("roomlight", (XC, YH + 1.0, 1.95), "#ffd890", 34, .3); return XC
def _front(home=True):
    global GLOW
    wb("lawn", 70, 46, .1, (4, 22.55, -.09), gt("grass", tex("gb_grass", (1400, 1400), grass)), 4., c="noline"); wb("lawn2", 34, 26, .1, (19.1, -13.4, -.10), gt("grass", ""), 4., c="noline")
    wb("pave", 26, 2.10, .16, (-9.6 + .0, .62, -.08), gt("pave", tex("gb_pave", (1000, 1000), paving)), 1.7, c="noline"); wb("pave2", 9, 2.10, .16, (7.9, .62, -.08), gt("pave", ""), 1.7, c="noline")
    hb("kerb", 36, .16, .20, (-5.6, -.50, -.085), gm("kerb", "#cbb9c8"), .02, .009); rd = wb("road", 16.0, 6.4, .1, (-5.9, -3.78, -.165), gt("road", tex("gb_road", (1000, 1000), tarmac)), 3., c="noline")
    [hb(f"dash{i}", .72, .11, .012, (-8.4 + 1.5 * i, -2.75, -.112), gm("dash", "#fff2d0"), .003, 0) for i in range(7)]
    # the bay for the bus: yellow line along the kerb
    hb("bay", 5.6, .09, .012, (-1.2, -.72, -.112), gm("bayl", YEL), .003, 0)
def flowerbed():
    """the road simply ends here"""
    X0 = 2.1; q = blob("soil", [((0, 0, 0), (1.9, 3.1, .16), O_)], gm("soil", "#8a5236", shade=(.60, .50, .70)), .014, None); q.location = (X0 + 2.0, -3.4, -.10); q.visible_shadow = True
    R_ = random.Random(6); cols = ("#ff4f6a", "#ffd23f", "#ffffff", "#ff8a3a", "#c86ae0")
    for i in range(11): a = D2(94 + 172 * i / 10); ell_(f"stn{i}", (.17, .15, .12), (X0 + 2.0 + 1.93 * math.cos(a), -3.4 + 3.10 * math.sin(a), -.05), gm("stn" + str(i % 2), ("#d8c8d8", "#c4b0c8")[i % 2]), .010, None, (0, 0, i), 20, 12)
    k = 0
    for j in range(9):
        for i in range(8):
            x = X0 + .42 + .41 * i + .18 * (j % 2); y = -.95 - .60 * j + R_.uniform(-.10, .10); e = ((x - X0 - 2.0) / 1.74) ** 2 + ((y + 3.4) / 2.85) ** 2
            if e > 1: continue
            kk = R_.uniform(1.5, 2.1); st_ = .19; fl = flower(f"bd{k}", (x, y, .04 + st_ * kk), cols[(i + 2 * j) % 5], kk, st_); fl.rotation_euler = (-.45, 0, R_.uniform(-1.3, -.3)); ell_(f"bdl{k}", (.12, .05, .035), (x + .08, y, .10), gm("leafg", "#3f9a4a"), .008, None, (0, -.6, .4), 14, 8); k += 1
class Set:
    def __init__(s, pole=True):
        global GLOW
        GLOW = T.flat("gb_glow", "#ffd872", 1.12); gt("pave", tex("gb_pave", (1000, 1000), paving)); _front(); flowerbed()
        b4 = set(bpy.data.objects); s.XC = _home(); s.home = [o for o in bpy.data.objects if o not in b4]
        s.stop = Stop(); s.stop.r.location = (XS, YS, 0); s.bench = benchset("bn", XB, YB)
        HG = gm("hedge", "#3f8f56", shade=(.48, .52, .76)); r = random.Random(8)
        for n, x0, x1 in (("a", -.62, 1.45), ("b", 3.28, 8.7)):
            it = []; m = int((x1 - x0) / .30)
            for i in range(m + 1):
                for z, q in ((.35, .42), (.85, .44), (1.32, .40), (1.62, .32)): it.append(((x0 + .30 * i + r.uniform(-.05, .05), 2.35 + r.uniform(-.06, .06), z + r.uniform(-.05, .05)), (q * .85, q, q * .85), O_))
            melt("hdg" + n, it, HG, .045, 4, None, .016)
        for i in range(30): x = r.uniform(-.75, 1.5) if i < 14 else r.uniform(3.2, 8.4); z = r.uniform(.25, 1.75); ell_(f"hlf{i}", (.075, .035, .055), (x, 1.93 - .02 * abs(z - .9), z), gm("lf" + LEAFC[i % 4][1:], LEAFC[i % 4], shade=(.70, .56, .70)), .008, None, (0, r.uniform(-1, 1), 0), 12, 8)
        # garden gate between the hedges
        TL = gm("gate", "#2a9a9a", shade=(.50, .54, .78)); [hb(f"gp{x}", .16, .16, 1.60, (x, 2.30, .80), gm("gpost", "#fff0dc", shade=(.74, .70, .90)), .02, .013) for x in (1.72, 2.72)]; [ell_(f"gb{x}", (.11,) * 3, (x, 2.30, 1.68), GOLDM, .010) for x in (1.72, 2.72)]
        s.gate = _em("gate"); s.gate.location = (1.81, 2.30, 0); [CK.prism(f"gs{i}", [(x - .07, .10), (x + .07, .10), (x + .07, 1.08 + .18 * math.sin(math.pi * (x + .0) / .82)), (x - .07, 1.08 + .18 * math.sin(math.pi * x / .82))], .02, .035, TL, s.gate, .009) for i, x in enumerate((.09, .25, .41, .57, .73))]; [hb(f"gr{z}", .82, .035, .10, (.41, .055, z), TL, .008, .009, s.gate) for z in (.32, .90)]
        # far country
        xs = [-34 + 1. * i for i in range(70)]; q = strip("bank", 12.0, xs, lambda x: 1.80, gm("bank", "#c8b850", shade=(.62, .56, .76)), .022, 3.0, z0=-.3); wb("froad", 60, 1.9, .06, (-6, 13.75, 1.80), gm("frd", "#8a80a8"), None, c="noline"); [hb(f"fd{i}", 1.1, .10, .02, (-20 + 2.4 * i, 13.75, 1.84), gm("dash", "#fff2d0"), .003, 0) for i in range(10)]
        strip("hil1", 19, xs, lambda x: 3.6 + .8 * math.sin(x * .31 + 2) + .3 * math.sin(x * .8), gm("hil1", "#e8a04a", shade=(.66, .54, .76)), .03, 4); strip("hil2", 30, xs, lambda x: 5.6 + 1.3 * math.sin(x * .2 + 3), gm("hil2", "#b88ac8", shade=(.70, .66, .90)), .04, 5)
        for i, (x, y, z, k) in enumerate(((-9.5, 36, 13.5, 2.3), (-2.5, 38, 16.5, 2.6), (6, 38, 15, 2.3), (14, 38, 17.5, 2.6), (-17, 37, 15, 2.4))): cloud(f"cl{i}", (x, y, z), k)
        for i, (x, y, k, c) in enumerate(((1.72, 5.5, 1.62, "#f08a2e"), (-6.3, 9.4, 1.7, "#e0522e"), (-10.2, 10.5, 1.9, "#f2b02a"), (-5.5, 18.0, 1.5, "#d8722e"), (-1.2, 18.4, 1.7, "#f2b02a"), (-10.5, 18.0, 1.7, "#e0522e"), (9.2, 6.8, 2.1, "#f2a02a"), (-13.6, 11.0, 2.0, "#d8522e"), (10.4, 11, 2.6, "#e0522e"))): tree(f"tr{i}", x, y, k, c)
        # the country beyond the flower bed (seen when we look along the road)
        for n, d_, h_, c_ in (("s1", 15., 2.0, "#7fae4a"), ("s2", 24., 5.2, "#e8a04a")): q = strip("hl" + n, d_, [-26 + 1. * i for i in range(48)], lambda x, h_=h_: h_ * (.8 + .25 * math.sin(x * .33 + h_)), gm("hl" + n, c_, shade=(.62, .56, .76)), .03, 4); q.rotation_euler = (0, 0, -math.pi / 2)
        for i, (x, y, k, c) in enumerate(((10.4, -1.2, 1.5, "#e0522e"), (11.8, -3.7, 1.9, "#f2b02a"), (10.0, -6.3, 1.4, "#f08a2e"), (12.6, -9.0, 2.0, "#d8522e"), (13.5, 1.8, 1.8, "#f2a02a"))): t_ = tree(f"ts{i}", x, y, k, c); t_.rotation_euler = (0, 0, -math.pi / 2)
        for i, (y, z, k) in enumerate(((-9, 11, 2.0), (1.5, 13.5, 2.3))): cloud(f"cs{i}", (32, y, z), k).rotation_euler = (0, 0, -math.pi / 2)
        for i, (x, y, w, c, t, r_, dc, sd) in enumerate(((-13.8, 20.5, 3.0, "#ffe0b0", "#8a4a34", "#c8503f", "#2f8f8a", 1), (-2.9, 21.5, 3.0, "#fff0d0", "#7a4632", "#b8443a", "#3f6fc0", 2))): oldhouse(f"vh{i}", x, y, w, 1, c, t, r_, dc, 2, sd)
        # left of the stop: low fence, bin, mushrooms
        m = gm("fence", "#fff0dc", shade=(.74, .68, .88)); [CK.prism(f"fc{i}", [(-.75 - .34 * i - .055, .06), (-.75 - .34 * i + .055, .06), (-.75 - .34 * i + .055, .54), (-.75 - .34 * i, .64), (-.75 - .34 * i - .055, .54)], 2.4, .035, m, None, .011) for i in range(26)]; [hb(f"fr{z}", 9.2, .035, .06, (-5.2, 2.43, z), m, .008, .010) for z in (.20, .42)]
        lth("bin", [(0, 0), (.15, 0), (.19, .56), (.205, .57), (.205, .60), (.17, .60), (.15, .50), (0, .5)], gm("bin", "#2f7fc0"), (-1.72, .95, 0), .010, None, 30)
        hb("path", 1.0, 5.2, .06, (2.27, 4.9, -.025), gm("gpath", "#e8c8a0"), .02, 0); finish_uv()
        s.LV = [leafo(f"lv{i}", LEAFC[i % 5], 1.15) for i in range(26)]; s.LB = [leafo(f"lb{i}", LEAFC[(i * 2) % 5], 1.2) for i in range(20)]; s.LG = []
        for i in range(34):
            o = leafo(f"lg{i}", LEAFC[(i * 3) % 5], r.uniform(.9, 1.25)); x = r.uniform(-2.6, 2.0); y = r.choice((r.uniform(.98, 1.6), r.uniform(-.38, .15), r.uniform(-1.9, -.8))); o.location = (x, y, .012 if y > -.6 else -.100); o.rotation_euler = (math.pi / 2 + r.uniform(-.12, .12), r.uniform(-.1, .1), r.uniform(0, 6)); s.LG.append(o)
        for i, (x, y, z, a) in enumerate(((-.58, .58, SEAT + .008, .4), (.55, .70, SEAT + .008, 2.), (.36, .50, SEAT + .008, 4.))): o = leafo(f"ls{i}", LEAFC[i], 1.1); o.location = (x, y, z); o.rotation_euler = (math.pi / 2, 0, a); s.LG.append(o)
        s.web = web("wb1", (XS + .05, YS - .01, .98), [(XS + .04, YS - .01, 1.62 - .30), (XS + .30, YS + .24, .80), (XS + .26, YS + .15, .42), (XS + .04, YS, .46)], 4)
    def leaves(s, f): drift(s.LV, f, -3.6, 1.4, 1.15, 5.0, 3.6, .017, 1); drift(s.LB, f, 1.2, 7.4, 2.9, 6.8, 5.0, .020, 2)
