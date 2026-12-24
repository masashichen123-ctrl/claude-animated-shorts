# "Why is a baker's dozen thirteen?" - the medieval bakery: dough shrinks in the oven, loaves of every size, the idea,
# the thirteenth loaf, and the bailiff's scales.
import os; os.environ["BLIGHT"] = "interior"
from common import *
from common import _em, _hull, _cyl

# ================================================================ timing: the only numbers to change when the voice moves
F0, F1 = 618, 989
PUSH0, PUSH1 = 621, 649         # the peel slides into the oven ("The problem was" 626-637)
CUT2 = 653                      # inside the oven ("bread" 656)
SHR0, SHR1 = 659, 686           # the dough shrinks and browns ("shrinks" 661, "in the oven" 673-682)
CUT3 = 695                      # tray of loaves ("and nobody" 696)
PLONK = 700                     # tray hits the table ("nobody" 701)
PICK = 726                      # takes the biggest and the smallest ("every loaf" 726-737)
SAME = 751                      # gives up ("same" 753)
CUT4 = 767                      # brooding ("So the story goes" 769)
SPOT = 803                      # sees the loaf ("bakers" 805)
TAKE = 813                      # picks it up ("found" 812)
TRICK = 822                     # the idea ("trick" 824)
CUT5 = 836                      # the townswoman's basket ("twelve" 840)
TWELVE = 846                    # twelfth loaf goes in
SHOW13 = 858                    # out comes one more ("and they" 859)
THROW = 868                     # it leaves his hand ("threw in" 867-875)
LAND = 878                      # it lands ("one" 880)
SAFE = 903                      # dusts his hands ("just to be safe" 902-914)
CUT6 = 930                      # the scales ("Now" 935)
DROP = 937                      # bailiff lets go
THUMP = 942                     # bread side is down ("bread" 943)
SHRUG = 955                     # ("never" 958)
THUMB = 971                     # thumb up, brow wiped ("too light" 971-977)

def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def k1(f, *ks): return key(f, ks)[0]
def kv(f, *ks): return V(key(f, [(k, *p) for k, p in ks]))
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def ring(t, w=.8, d=6.0): return math.exp(-t / d) * math.sin(t * w) if t > 0 else 0.0
INKM = T.flat("limb_ink", INK)
def sm(n, c, **k): k = {**dict(shade=(.56, .50, .70), lo=0., hi=1.25), **k}; return soft(n + c[1:], c, **k)

# ================================================================ painted pictures
def pic(name, fn, size=(512, 512)):
    from PIL import Image, ImageDraw
    p = os.path.join(P.OUT, name + ".png"); s = 2; im = Image.new("RGB", (size[0] * s, size[1] * s)); fn(ImageDraw.Draw(im), size[0] * s, size[1] * s); im = im.resize(size, Image.LANCZOS); im.save(p); return p
def _wicker(d, W_, H_):
    d.rectangle((0, 0, W_, H_), fill="#7a4524"); n, m = 8, 8; w, h = W_ / n, H_ / m
    for j in range(m):
        for i in range(-1, n + 1):
            x = (i + .5 * (j % 2)) * w; d.rounded_rectangle((x + 5, j * h + 5, x + w - 5, (j + 1) * h - 5), radius=h * .42, fill=("#e0a050", "#d08c3e", "#eab062")[(i * 5 + j * 3) % 3], outline="#5a3018", width=5); d.line((x + 24, j * h + h * .32, x + w - 24, j * h + h * .32), fill="#f6cf88", width=7)
def _glow(d, W_, H_):
    """glowing bricks: hot at the bottom, darker on top"""
    r = random.Random(4); n, m = 12, 9; w, h = W_ / n, H_ / m
    for y in range(H_): k = (y / H_) ** 1.1; d.line((0, y, W_, y), fill=tuple(int(lerp(a, b, k)) for a, b in zip((120, 34, 30), (255, 170, 60))))
    for j in range(m):
        k = (j + .5) / m
        for i in range(-1, n + 1):
            q = min(1, max(0, k + r.uniform(-.10, .10))); c = tuple(int(lerp(a, b, q)) for a, b in zip((160, 48, 36), (255, 122, 36))); x = (i + .5 * (j % 2)) * w; d.rounded_rectangle((x + 6, j * h + 6, x + w - 6, (j + 1) * h - 6), radius=14, fill=c)

# ================================================================ the room
XL, XR, YB, ZC = -2.75, 2.75, 2.35, 3.05
WX0, WX1, WZ0, WZ1 = -1.98, -.98, 1.20, 2.12
LIME = T.toon("k_lime", "#ffffff", tex=P.plaster("k_lime2", "#86ccbc", seed=61, patches=1, cracks=5), shadow=(.62, .74, .84)); STONE = T.toon("k_stone", "#ffffff", tex=P.tiles("k_stone2", "#c4b8c6", "#7a6c84", 6, bond=.5, seed=23, jit=12, size=512))
FLOOR = T.toon("k_floor", "#ffffff", tex=P.tiles("k_floor2", "#d58560", "#8a4a3c", 6, bond=.5, seed=9, jit=12)); BRK = T.toon("k_brick", "#ffffff", tex=P.brick("k_brick", "#d9603a", "#f0c08a", 10, 5, size=512, seed=6))
WD = T.toon("k_wood", "#ffffff", tex=P.planks("k_wood", "#c47c40", "#5a321e", 5, size=512, vertical=False, grain=1.1)); BEAM = T.toon("k_beam", "#ffffff", tex=P.planks("k_beam", "#7d4a2c", "#3a2016", 4, size=512, vertical=False, nails=False)); BEAMV = T.toon("k_beamv", "#ffffff", tex=P.planks("k_beamv", "#7d4a2c", "#3a2016", 4, size=512, nails=False))
SACK = sm("k_sack", "#ecd2a0", shade=(.70, .60, .70)); ROPE = sm("k_rope", "#d9a860", shade=(.62, .50, .58)); PEELM = sm("k_peel", "#d99a58", shade=(.62, .48, .58))
def outside():
    T.box("o_gr", (60, 40, .1), (0, 23, -.3), tc("#7fc24a", (.55, .60, .70)), c=FAR)
    for i, (x, y, r, h, c) in enumerate(((-9, 26, 12, 4.0, "#6fb84e"), (3, 32, 14, 5.2, "#8ccc58"), (-20, 34, 14, 6, "#6fb8a0"))): T.ell(f"o_h{i}", (r, r * .6, h), (x, y, -.5), tc(c, (.65, .70, .82)), c=FAR, seg=28, rings=14)
    for i, (x, y, w, c) in enumerate(((-3.6, 9.5, 2.0, "#fbe6b8"), (-6.4, 11, 2.2, "#f6c890"))):
        T.box(f"o_c{i}", (w, 1.6, 1.5), (x, y, .75), tc(c), c=FAR); m = MB(); m.tri([(x - w / 2 - .25, 1.45), (x + w / 2 + .25, 1.45), (x, 2.9)], y - .95, y + .95); m.obj(f"o_r{i}", tc("#d9583c"), FAR); m = MB(); m.box((.08, .05, 1.5), (x - w / 2 + .04, y - .82, .75)); m.box((.08, .05, 1.5), (x + w / 2 - .04, y - .82, .75)); m.box((w, .05, .08), (x, y - .82, .9)); m.box((.4, .05, .8), (x - .3, y - .82, .4)); m.obj(f"o_t{i}", tc("#6a3d28"), FAR)
    for i, a in enumerate(((-16, 60, 15, 3), (-26, 70, 24, 4))): cloud(f"cl{i}", *a, 200 + i)
def room():
    fl = T.box("floor", (6.4, 9.4, .1), (0, -2.2, -.05), FLOOR); T.uv_box(fl, 1.7)
    def sheet(n, xs, zs, hole, mat, k):                                           # one welded sheet with the window cut out: no seams for the ink to find
        bm = bmesh.new(); G = [[bm.verts.new((x, YB, z)) for z in zs] for x in xs]
        for i in range(len(xs) - 1):
            for j in range(len(zs) - 1):
                if (i, j) != hole: bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]))
        if hole:
            i, j = hole; q = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; r = [bm.verts.new(v.co + V((0, .18, 0))) for v in q]; [bm.faces.new((q[m], r[m], r[(m + 1) % 4], q[(m + 1) % 4])) for m in range(4)]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); f0 = next(fc for fc in bm.faces if abs(fc.normal.y) > .9)
        if f0.normal.y > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
        o = T.mesh_obj(n, bm, mat, W, smooth=False); T.uv_box(o, k); o.visible_shadow = False
    sheet("bw_u", (XL, WX0, WX1, XR), (.95, WZ0, WZ1, ZC), (1, 1), LIME, 1.6); sheet("bw_l", (XL, XR), (0, .95), None, STONE, 1.5)
    for s, x in ((-1, XL - .05), (1, XR + .05)):
        o = T.box(f"sw{s}", (.1, 9.4, ZC - .95), (x, -2.2, .95 + (ZC - .95) / 2), LIME); T.uv_box(o, 1.6); q = T.box(f"swn{s}", (.1, 9.4, .95), (x, -2.2, .475), STONE); T.uv_box(q, 1.5); o.visible_shadow = q.visible_shadow = False
    t = MB(); yy = YB - .03
    for x in (XL + .08, WX0 - .16, WX1 + .16, .25, XR - .08): t.box((.15, .12, ZC - .95), (x, yy, .95 + (ZC - .95) / 2))
    t.obj("tb_v", BEAMV, W, .9); t = MB(); t.box((XR - XL, .16, .15), (0, YB - .05, .97)); t.box((XR - XL, .14, .16), (0, YB - .04, 2.62)); t.beam((WX1 + .24, 2.55), (.18, 1.05), .12, .10, yy); t.box((WX1 - WX0 + .5, .30, .08), ((WX0 + WX1) / 2, YB - .10, WZ0 - .04)); t.box((WX1 - WX0 + .3, .14, .10), ((WX0 + WX1) / 2, YB - .02, WZ1 + .05)); t.obj("tb_h", BEAM, W, .9)
    for s, x in ((-1, XL + .04), (1, XR - .04)):
        m = MB()
        for z in (.97, 2.62): m.box((.12, 9.4, .15), (x, -2.2, z))
        for y in (1.0, -.6, -2.2): m.box((.12, .15, ZC - .95), (x, y, .95 + (ZC - .95) / 2))
        o = m.obj(f"tb_s{s}", BEAM, W, .9); o.visible_shadow = False
    c = T.box("ceil", (5.7, 9.4, .08), (0, -2.2, ZC + .04), WD); T.uv_box(c, 1.6); c.visible_shadow = False
    for i, y in enumerate((1.55, .45, -.75, -2.0)): T.box(f"beam{i}", (5.6, .20, .22), (0, y, ZC - .11), BEAM).visible_shadow = False
    m = MB()                                                                      # window: wooden bars, shutters swung open
    for q in (1 / 3, 2 / 3): m.box((.045, .06, WZ1 - WZ0), (lerp(WX0, WX1, q), YB + .05, (WZ0 + WZ1) / 2))
    m.box((WX1 - WX0, .06, .045), ((WX0 + WX1) / 2, YB + .05, (WZ0 + WZ1) / 2)); m.obj("wbar", BEAMV, W, .8)
    for i, (x, h, c) in enumerate(((-1.80, .17, "#e8573c"), (-1.52, .22, "#3f8fd0"), (-1.20, .14, "#ffc23a"))): lathe(f"wj{i}", [(0, 0), (.055, 0), (.075, h * .45), (.045, h * .82), (.055, h), (0, h)], tc(c), W, 18, smooth=True).location = (x, YB - .13, WZ0)
def bun(n, x, y, z, r, sq=.72, c="#e39a45", rot=0.0):
    """background bread, light geometry"""
    o = T.ell(n, (r * 1.15, r, r * sq), (x, y, z + r * sq * .82), tc(c, (.66, .44, .50)), seg=16, rings=10); o.rotation_euler = (0, 0, rot); return o
def shelves():
    x0, x1 = -.72, .12; s = MB()
    for z in (1.30, 1.72, 2.14): s.box((x1 - x0, .34, .05), ((x0 + x1) / 2, YB - .22, z))
    for x in (x0 + .05, x1 - .05):
        for z in (1.21, 1.63, 2.05): s.box((.05, .22, .13), (x, YB - .18, z))
    s.obj("shf", WD, W, .8); r = random.Random(3)
    for j, z in enumerate((1.325, 1.745, 2.165)):
        for i in range(4 if j < 2 else 0): bun(f"bb{j}{i}", x0 + .12 + .20 * i, YB - .22, z, .095 + r.uniform(-.012, .010), .72, ("#e39a45", "#d98a3a", "#eeb058")[(i + j) % 3], r.uniform(-.4, .4))
        for i in range(2 if j < 1 else 0): bun(f"bc{j}{i}", x0 + .23 + .22 * i, YB - .22, z + .125, .085)
    for i, (x, rr, h, c) in enumerate(((-.60, .09, .24, "#3f8fd0"), (-.36, .075, .17, "#ffc23a"), (-.10, .095, .26, "#d9503c"))): lathe(f"sj{i}", [(0, 0), (rr * .7, 0), (rr, h * .4), (rr * .6, h * .8), (rr * .72, h), (0, h)], tc(c), W, 20, smooth=True).location = (x, YB - .22, 2.165)
    # left wall: long shelf with bread and bowls (seen from inside the oven too)
    s = MB()
    for z in (1.35, 1.80): s.box((.32, 2.3, .05), (XL + .20, -.75, z))
    s.obj("shl", WD, W, .8)
    for i in range(8): bun(f"bl{i}", XL + .20, .25 - .28 * i, 1.375, .105, .74, ("#e39a45", "#eeb058", "#d98a3a")[i % 3])
    for i in range(6): lathe(f"bw{i}", [(0, 0), (.05, 0), (.12, .11), (.105, .11), (0, .03)], tc(("#3f8fd0", "#ffc23a", "#d9503c", "#58a858")[i % 4]), W, 18, smooth=True).location = (XL + .20, .15 - .36 * i, 1.825)
def sack(n, x, y, s=1.0, tie=True, yaw=0.0, z=0.0):
    o = lathe(n, [(0, 0), (.17, .0), (.225, .06), (.235, .20), (.21, .36), (.13, .455), (.055, .49)] + ([(.10, .555), (.085, .575), (0, .545)] if tie else [(0, .49)]), SACK, W, 24, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 + .05 * math.sin(a * 3 + x * 9) + .035 * math.sin(a * 5 + y * 7); v.co.x *= q; v.co.y *= q * .86
    o.scale = (s,) * 3; o.location = (x, y, z); o.rotation_euler = (0, 0, yaw)
    if tie: torus(n + "_t", .060 * s, .016 * s, (x, y, z + .492 * s), (0, 0, 0), sm("k_tie", "#d8463c"), c="noline", seg=18, rs=6)
    return o
def candle(n, x, y, z):
    rod(n + "_c", (x, y, z + .20), (x, y, ZC - .2), .008, IRON, c="noline"); lathe(n + "_h", [(0, 0), (.10, 0), (.125, .035), (.11, .035), (0, .012)], IRON, W, 20).location = (x, y, z); rod(n + "_a", (x - .10, y, z + .03), (x, y, z + .21), .007, IRON, c="noline"); rod(n + "_b", (x + .10, y, z + .03), (x, y, z + .21), .007, IRON, c="noline"); T.cyl(n + "_w", .028, .10, (x, y, z + .065), tc("#fff3d6"), seg=12); f_ = T.ell(n + "_f", (.022, .022, .048), (x, y, z + .155), T.flat("k_flame", "#ffd860", 1.4), c="noline", seg=12, rings=8)
def clutter():
    # dough trough under the window, dough swelling over the edge under a cloth
    tr = lathe("tr", [(0, .0), (.30, 0), (.40, .24), (.37, .24), (.28, .05), (0, .05)], WD, W, 4); tr.rotation_euler = (0, 0, 0); tr.scale = (1.55, .95, 1); tr.location = (-1.55, 1.72, .52)
    for sx in (-1, 1): rod(f"trl{sx}a", (-1.55 + sx * .30, 1.55, .54), (-1.55 + sx * .42, 1.45, 0), .035, BEAM); rod(f"trl{sx}b", (-1.55 + sx * .30, 1.90, .54), (-1.55 + sx * .42, 2.0, 0), .035, BEAM)
    T.ell("trd", (.40, .24, .17), (-1.55, 1.72, .72), sm("k_dough", "#fff0cf", shade=(.84, .72, .72)), c=W, seg=26, rings=14)
    for i, (x, y, s, a) in enumerate(((-2.36, 1.72, 1.15, .2), (-2.42, 1.15, 1.05, 1.2), (-2.40, -.62, 1.10, .4), (-2.05, 1.32, .92, 2.0))): sack(f"sk{i}", x, y, s, True, a)
    b = lathe("bk_a", [(0, 0), (.19, 0), (.26, .28), (.24, .28), (.18, .03), (0, .03)], T.toon("k_wick2", "#ffffff", tex=pic("k_wicker", _wicker), tex_scale=(2.2, 2.2, 1)), W, 24); b.location = (-2.28, .45, 0)
    for i in range(6): rod(f"bg{i}", (-2.28 + .06 * math.cos(i * 1.05), .45 + .06 * math.sin(i * 1.05), .1), (-2.28 + .17 * math.cos(i * 1.05), .45 + .17 * math.sin(i * 1.05), .62 + .05 * (i % 3)), .038, tc("#e0923c")); T.ell(f"bgt{i}", (.038,) * 3, (-2.28 + .17 * math.cos(i * 1.05), .45 + .17 * math.sin(i * 1.05), .62 + .05 * (i % 3)), tc("#e0923c"), seg=12, rings=8)
    for i, (x, c) in enumerate(((-2.52, 0), (-.42, 1), (.02, 2))):                 # herbs, onions and garlic from the beam
        for q in range(6): T.ell(f"on{i}{q}", (.055, .055, .055), (x + .045 * math.cos(q * 2.4), 1.50 + .045 * math.sin(q * 2.4), 2.70 - .068 * q), tc(("#d8653c", "#fff0d8", "#8fbf4a")[c]), seg=12, rings=8)
        rod(f"ons{i}", (x, 1.5, 2.35), (x, 1.5, 2.85), .010, ROPE, c="noline")
    for i, (x, y) in enumerate(((-1.0, .35), (1.05, -.85), (-1.75, -1.2))): candle(f"cd{i}", x, y, 2.32)
    # firewood stacked at the right wall, a barrel, spare peels leaning in the corner
    for j in range(4):
        for i in range(5 - j): x, z = 2.05 + .155 * i + .078 * j, .078 + .135 * j; T.cyl(f"fw{j}{i}", .075, .62, (x, -.45, z), tc(("#9a5c34", "#7d4a2c", "#b06c3c")[(i + j) % 3]), seg=14, rot=(math.pi / 2, 0, 0)); T.cyl(f"fe{j}{i}", .058, .006, (x, -.764, z), tc("#f0c080"), seg=14, rot=(math.pi / 2, 0, 0), c="noline"); T.cyl(f"fr{j}{i}", .026, .008, (x, -.766, z), tc("#d99a58"), seg=10, rot=(math.pi / 2, 0, 0), c="noline")
    barrel("brl", 2.35, -1.45, s_=1.05); bun("brb", 2.35, -1.45, .74, .13)
    for i in range(16): r = random.Random(i); a = r.uniform(0, 6.28); x, y = r.uniform(-2.0, 1.8), r.uniform(-3.4, -.2); rod(f"st{i}", (x, y, .006), (x + .13 * math.cos(a), y + .13 * math.sin(a), .010), .006, tc("#f6cf5a"), c="noline")
# ---------------------------------------------------------------- the oven: local mouth at the origin facing -y, hearth top z = HZ
OX, OY, OTH = .62, .62, D2(-60); HZ = .72; HWM, SPR = .37, .22                  # mouth half width, height of the upright part
OV = None
def oloc(x, y, z): return V((OX, OY, 0)) + Matrix.Rotation(OTH, 3, "Z") @ V((x, y, z))
ODIR = Matrix.Rotation(OTH, 3, "Z") @ V((0, -1, 0))                             # out of the mouth
def flame(n, x, y, z, s):
    r = _em(n); r.parent = OV; r.location = (x, y, z); pr = [(0, 0), (.055, .015), (.085, .07), (.070, .14), (.035, .22), (0, .30)]
    for i, (k, c) in enumerate(((1, "#ff6a1e"), (.70, "#ffb52a"), (.42, "#fff0a0"))): o = lathe(f"{n}_{i}", [(a * k, b * k) for a, b in pr], T.flat("k_fl" + c[1:], c, 1.15), "noline", 16, smooth=True); o.parent = r; o.location = (0, -.012 * i, .004 * i)
    r["s"] = s; r["p"] = (x, y, z); return r
def oven():
    global OV
    OV = _em("oven"); OV.location = (OX, OY, 0); OV.rotation_euler = (0, 0, OTH); body, inner = [], []
    def add(o, l=body): o.parent = OV; l.append(o); return o
    b = lathe("ov_b", [(1.0, 0), (1.0, HZ - .07), (0, HZ - .07)], STONE, W, 40); b.scale = (1, .92, 1); b.location = (0, .86, 0); T.uv_box(b, 1.5); add(b)
    h = lathe("ov_h", [(0, HZ - .07), (1.05, HZ - .07), (1.05, HZ - .001), (0, HZ - .001)], tc("#e6c698"), W, 40); h.scale = (1, .92, 1); h.location = (0, .86, 0); add(h)
    ld = T.box("ov_l", (1.14, .50, .075), (0, .06, HZ - .038), tc("#e6c698")); add(ld); lb = T.box("ov_lb", (1.04, .40, HZ - .075), (0, .08, (HZ - .075) / 2), STONE); T.uv_box(lb, 1.5); add(lb)
    bm = T.bm_sphere(1, 56, 28); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.001], context="VERTS")      # brick dome with a hole behind the mouth
    for v in bm.verts: v.co = V((v.co.x * .95, .86 + v.co.y * .86, v.co.z * 1.02))
    bmesh.ops.delete(bm, geom=[fc for fc in bm.faces if fc.calc_center_median().y < .7 and abs(fc.calc_center_median().x) < HWM + .04 and fc.calc_center_median().z < SPR + HWM + .02], context="FACES")
    uv = bm.loops.layers.uv.new()
    for fc in bm.faces:
        A = [math.atan2(l.vert.co.x, -(l.vert.co.y - .86)) for l in fc.loops]; c = fc.calc_center_median(); ac = math.atan2(c.x, -(c.y - .86))
        for l, a in zip(fc.loops, A):
            a += math.tau * round((ac - a) / math.tau); a = ac if l.vert.co.z > 1.019 else a; l[uv].uv = (a * .95 / 1.05, math.asin(min(1, l.vert.co.z / 1.02)) / 1.05)
    d = T.mesh_obj("ov_d", bm, BRK, W); d.location = (0, 0, HZ); add(d)
    n = 13; R0, R1 = HWM, HWM + .16; y0, y1 = -.10, .34; pts = []                # arch of single stones
    def wedge(nm, q, c):
        bm = bmesh.new(); f_ = [bm.verts.new((x, y0, z)) for x, z in q]; g = [bm.verts.new((x, y1, z)) for x, z in q]; bm.faces.new(f_); bm.faces.new(g[::-1])
        for i in range(4): j = (i + 1) % 4; bm.faces.new((f_[i], g[i], g[j], f_[j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.010, segments=2, affect="EDGES", profile=.5); o = T.mesh_obj(nm, bm, tc(c, (.62, .46, .60)), "noline", smooth=False); o.location = (0, 0, HZ); add(o); _hull(o, .006, taper=0)
    cs = ("#e8703e", "#f3b070", "#d95a34")
    for s in (-1, 1): wedge(f"ov_j{s}", [(s * R0, 0), (s * R1, 0), (s * R1, SPR - .005), (s * R0, SPR - .005)], "#f3b070")
    for i in range(n): a, b_ = math.pi * i / n, math.pi * (i + 1) / n; e = .008; k = .05 if i == n // 2 else 0; wedge(f"ov_w{i}", [(R0 * math.cos(a + e), SPR + R0 * math.sin(a + e)), ((R1 + k) * math.cos(a + e), SPR + (R1 + k) * math.sin(a + e)), ((R1 + k) * math.cos(b_ - e), SPR + (R1 + k) * math.sin(b_ - e)), (R0 * math.cos(b_ - e), SPR + R0 * math.sin(b_ - e))], cs[i % 2] if i != n // 2 else "#ffd08a")
    ch = T.box("ov_c", (.62, .56, 1.6), (0, 1.0, HZ + .85 + .75), BRK); T.uv_box(ch, 1.05); add(ch); cb = T.box("ov_cb", (.74, .68, .10), (0, 1.0, HZ + 1.03), tc("#e6c698")); add(cb)
    nk = T.box("ov_n", (.60, .02, .42), (0, -.125, .24), T.flat("k_dark", "#3a1c22"), c="noline"); add(nk)                # wood store under the hearth
    for i, (x, z) in enumerate(((-.21, .10), (-.07, .10), (.07, .10), (.21, .10), (-.14, .22), (0, .22), (.14, .22), (-.05, .34), (.09, .34))): o = T.cyl(f"ov_f{i}", .064, .05, (x, -.15, z), tc("#8a5030"), seg=14, rot=(math.pi / 2, 0, 0)); add(o); o = T.cyl(f"ov_g{i}", .048, .052, (x, -.152, z), tc("#f0c080"), seg=14, rot=(math.pi / 2, 0, 0), c="noline"); add(o)
    # glowing inside
    GL = emit_tex("k_glow", pic("k_glow", _glow, (1024, 512)), 1.05); bm = T.bm_sphere(1, 48, 24); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.001], context="VERTS")
    for v in bm.verts: v.co = V((v.co.x * .80, .86 + v.co.y * .74, (abs(v.co.z) ** .85) * .74))
    bmesh.ops.delete(bm, geom=[fc for fc in bm.faces if fc.calc_center_median().y < .7 and abs(fc.calc_center_median().x) < HWM and fc.calc_center_median().z < SPR + HWM * .92], context="FACES"); uv = bm.loops.layers.uv.new()
    for fc in bm.faces:
        c = fc.calc_center_median(); ac = math.atan2(c.x, -(c.y - .86))
        for l in fc.loops: a = math.atan2(l.vert.co.x, -(l.vert.co.y - .86)); a += math.tau * round((ac - a) / math.tau); l[uv].uv = (a / 2.6, l.vert.co.z / .75)
    bk = bm.copy(); bmesh.ops.delete(bm, geom=[fc for fc in bm.faces if fc.calc_center_median().y > 1.02], context="FACES"); bmesh.ops.delete(bk, geom=[fc for fc in bk.faces if fc.calc_center_median().y <= 1.02], context="FACES")
    o = T.mesh_obj("ov_i", bm, GL, "noline"); o.location = (0, 0, HZ); add(o, inner); o = T.mesh_obj("ov_ib", bk, GL, "noline"); o.location = (0, 0, HZ); add(o, inner)
    hf = T.cyl("ov_hf", 1.0, .006, (0, .80, HZ + .002), emit_tex("k_hearth", P.tiles("k_hearth", "#f08a3c", "#a8401e", 5, bond=.5, seed=31, size=512), 1.0), c="noline", seg=40); hf.scale = (.80, .74, 1); T.uv_box(hf, 1.0); add(hf, inner)
    bm = bmesh.new(); uv = bm.loops.layers.uv.new(); G = []                      # only for the inside view: the chamber goes on past the camera
    for j in range(9): G.append([bm.verts.new((.80 * math.copysign(abs(math.cos(a)) ** .9, math.cos(a)), .84 + .30 * j, .74 * math.sin(a) ** .85 if 0 < i < 24 else 0)) for i, a in [(i, math.pi * i / 24) for i in range(25)]])
    for j in range(8):
        for i in range(24):
            fc = bm.faces.new((G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]))
            for l, (a, b) in zip(fc.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))): l[uv].uv = (.30 * b / 1.2, 1 - abs(a / 12 - 1) if False else min(a, 24 - a) / 12.5)
    o = T.mesh_obj("ov_v", bm, GL, "noline"); o.location = (0, 0, HZ); add(o, []); hv = T.box("ov_vf", (1.6, 2.2, .004), (0, 1.9, HZ + .001), bpy.data.materials["k_hearth"], c="noline"); T.uv_box(hv, 1.0); add(hv, [])
    tn = []; bm = bmesh.new(); prof = [(HWM - .002, 0), (HWM - .002, SPR)] + [((HWM - .002) * math.cos(math.pi * i / 20), SPR + (HWM - .002) * math.sin(math.pi * i / 20)) for i in range(1, 20)] + [(-HWM + .002, SPR), (-HWM + .002, 0)]
    A = [bm.verts.new((x, .30, z)) for x, z in prof]; B_ = [bm.verts.new((x, -.02, z)) for x, z in prof]; [bm.faces.new((A[i], A[i + 1], B_[i + 1], B_[i])) for i in range(len(prof) - 1)]; o = T.mesh_obj("ov_t", bm, T.toon("k_tun", "#f07a36", shadow=(.80, .52, .46)), "noline"); o.location = (0, 0, HZ); add(o, inner)
    fl = []
    for i, (x, y, s) in enumerate(((-.60, .62, 1.0), (-.52, .86, 1.35), (-.63, .98, .9), (.60, .66, 1.05), (.53, .90, 1.30), (.64, 1.02, .9), (-.42, 1.10, .8), (.42, 1.12, .8))): fl.append(flame(f"fl{i}", x, y, HZ + .035, s))
    for i, (x, y, a) in enumerate(((-.58, .78, 1.3), (-.52, .95, 1.8), (.58, .80, 1.8), (.52, .98, 1.3))): o = T.cyl(f"ov_lg{i}", .042, .42, (x, y, HZ + .045), sm("k_log", "#6a2c20"), seg=12, rot=(math.pi / 2, 0, a - math.pi / 2), c="noline"); add(o, inner); _hull(o, .006, taper=0)
    return body, inner, fl

# ================================================================ work table (a dough chest: closed front, so legs never show)
TX, TY, TZ = 0.0, -.88, .62
def table():
    m = MB(); m.box((1.86, .60, .07), (TX, TY, TZ - .035)); a = m.obj("tb_t", WD, W, .9); m = MB(); m.box((1.66, .46, TZ - .07), (TX, TY, (TZ - .07) / 2)); b = m.obj("tb_b", T.toon("k_chest", "#ffffff", tex=P.planks("k_chest", "#3f8c86", "#1d4a4c", 6, size=512)), W, .9); m = MB()
    for x in (-.80, 0, .80): m.box((.10, .50, TZ - .16), (TX + x, TY, .09 + (TZ - .16) / 2))
    m.box((1.74, .53, .10), (TX, TY, .05)); c = m.obj("tb_c", BEAMV, W, .8); return [a, b, c]

def fore():
    """things on the floor in front, one group per camera position"""
    k = set(bpy.data.objects); sack("fa0", -.70, -1.50, .80, True, .4); sack("fa1", .78, -1.46, .74, True, 1.4); lathe("fa2", [(0, 0), (.13, 0), (.19, .15), (.175, .15), (.12, .02), (0, .02)], tc("#3f8fd0"), W, 24).location = (.36, -1.52, 0); T.ell("fa3", (.155, .155, .10), (.36, -1.52, .13), sm("k_dough", "#fff0cf", shade=(.84, .72, .72)), seg=22, rings=12); a = [o for o in bpy.data.objects if o not in k]
    k = set(bpy.data.objects); sack("fb0", -1.02, -1.30, .86, True, .4); barrel("fb1", .72, -1.42, s_=.62); bun("fb2", .72, -1.42, .435, .115); T.cyl("fb3", .15, .20, (.24, -1.66, .10), WD, seg=20, r2=.18); T.cyl("fb4", .155, .012, (.24, -1.66, .197), tc("#59b7e8"), seg=20, c="noline"); b = [o for o in bpy.data.objects if o not in k]
    k = set(bpy.data.objects); sack("fc0", 1.05, -2.62, .66, True, .4); w = lathe("fc1", [(0, 0), (.15, 0), (.20, .15), (.185, .15), (.14, .02), (0, .02)], bpy.data.materials["k_wick2"], W, 24); w.location = (.52, -2.60, 0)
    for i in range(5): bun(f"fc2{i}", .52 + .085 * math.cos(i * 1.57) * (i < 4), -2.60 + .085 * math.sin(i * 1.57) * (i < 4), .10 + .075 * (i == 4), .082)
    lathe("fc3", [(0, 0), (.13, 0), (.20, .15), (.185, .15), (.12, .02), (0, .02)], tc("#3f8fd0"), W, 24).location = (-.66, -2.72, 0); T.ell("fc4", (.165, .165, .11), (-.66, -2.72, .13), sm("k_dough", "#fff0cf", shade=(.84, .72, .72)), seg=22, rings=12)
    rod("fc5", (-.42, -2.86, .032), (-.06, -2.74, .032), .032, WD); rod("fc6", (-.50, -2.887, .032), (.02, -2.713, .032), .013, BEAM)
    c = [o for o in bpy.data.objects if o not in k]; return a, b, c
# ================================================================ props
def peel(n="pe", L=1.35):
    """root = middle of the blade, handle towards +y"""
    r = _em(n); bm = bmesh.new(); N = 28; pts = [(.27 * math.copysign(abs(math.cos(a)) ** .75, math.cos(a)), .25 * math.copysign(abs(math.sin(a)) ** .75, math.sin(a))) for a in [math.tau * i / N for i in range(N)]]; f_ = bm.faces.new([bm.verts.new((x, y, 0)) for x, y in pts]); e = bmesh.ops.extrude_face_region(bm, geom=[f_])
    for v in e["geom"]:
        if isinstance(v, bmesh.types.BMVert): v.co.z += .022
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); a = T.mesh_obj(n + "_b", bm, PEELM, "noline", smooth=False); b = _cyl(n + "_h", .019, L + .05, (0, .225 + L / 2, .012), PEELM, (math.pi / 2, 0, 0)); a.parent = b.parent = r; _hull(a, .007, taper=0); _hull(b, .007, taper=0)
    return r
class Dough:
    """one lump: pale and puffy at k=0, a small brown loaf at k=1"""
    R = .235
    def __init__(s):
        s.root = loaf("dg", s.R, ol=.011); s.m = []
        for nm, a, b in (("dg_b", "#fff0cc", "#d98432"), ("dg_s0", "#fff8e4", "#fbe0a6"), ("dg_s1", "#fff8e4", "#fbe0a6")):
            m = soft("dgm_" + nm, a, shade=(.86, .72, .70), lo=0.0, hi=1.2); bpy.data.objects[nm].data.materials[0] = m; q = next(x for x in m.node_tree.nodes if x.bl_idname == "ShaderNodeMix"); s.m.append((q, T.hexrgb(a), T.hexrgb(b)))
    def pose(s, loc, k, sq=1.0, yaw=0.0):
        z = lerp(1.0, .42, k); s.root.location = loc; s.root.rotation_euler = (0, 0, yaw); s.root.scale = (z / math.sqrt(sq), z / math.sqrt(sq), z * sq * lerp(1.0, .98, k)); c = min(1, k * 1.15)
        for q, a, b in s.m: w = tuple(lerp(x, y, c) for x, y in zip(a, b)); q.inputs["A"].default_value = w; q.inputs["B"].default_value = (w[0] * .84, w[1] * lerp(.70, .52, c), w[2] * lerp(.68, .46, c), 1)
BW, BD, BH = .455, .185, .165; LR = .078                                         # basket half length, half depth, height; loaf radius
def rrect(a, b, r, n=10):
    out = []
    for cx, cy, a0 in ((a - r, b - r, 0), (-a + r, b - r, 90), (-a + r, -b + r, 180), (a - r, -b + r, 270)): out += [(cx + r * math.cos(D2(a0 + 90 * i / n)), cy + r * math.sin(D2(a0 + 90 * i / n))) for i in range(n + 1)]
    return out
def basket():
    """long bread basket, base at z=0, rope loops at the ends; loaves lie in it in two rows of six"""
    r = _em("bskt"); wk = T.toon("k_wick", "#ffffff", tex=P.OUT + "/k_wicker.png"); bm = bmesh.new(); uv = bm.loops.layers.uv.new(); R = []; lv = [(0, -.035), (.05, -.012), (.10, .0), (BH, .012)]
    for z, g in lv: R.append([bm.verts.new((x, y, z)) for x, y in rrect(BW + g, BD + g, .10)])
    n = len(R[0]); cl = [0.0]
    for i in range(n): cl.append(cl[-1] + (R[2][(i + 1) % n].co - R[2][i].co).length)
    for j in range(3):
        for i in range(n):
            fc = bm.faces.new((R[j][i], R[j][(i + 1) % n], R[j + 1][(i + 1) % n], R[j + 1][i]))
            for l, (u, w) in zip(fc.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))): l[uv].uv = (cl[u] / .34, lv[w][0] / .22)
    bm.faces.new(R[0][::-1]); o = T.mesh_obj("bskt_b", bm, wk, "noline"); o.parent = r; _hull(o, .009, taper=0)
    bm = bmesh.new(); pts = rrect(BW + .012, BD + .012, .10, 14); m = len(pts); k = 8; V_ = []                                     # braided rim
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[(i + 1) % m]; x0, y0 = pts[i - 1]; t = V((x2 - x0, y2 - y0, 0)).normalized(); nn = V((t.y, -t.x, 0)); rr = .021; V_.append([bm.verts.new(V((x, y, BH)) + nn * rr * math.cos(math.tau * q / k) + V((0, 0, rr * math.sin(math.tau * q / k)))) for q in range(k)])
    for i in range(m):
        for q in range(k): bm.faces.new((V_[i][q], V_[(i + 1) % m][q], V_[(i + 1) % m][(q + 1) % k], V_[i][(q + 1) % k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("bskt_r", bm, sm("k_rim", "#c9803a"), "noline"); o.parent = r; _hull(o, .007, taper=0)
    bm = bmesh.new(); q = rrect(BW + .004, BD + .004, .10); bm.faces.new([bm.verts.new((x, y, .108)) for x, y in q]); o = T.mesh_obj("bskt_c", bm, sm("k_cloth", "#e8573c"), "noline", smooth=False); o.parent = r      # red cloth inside
    for s in (-1, 1): t = torus(f"bskt_h{s}", .055, .014, (s * (BW + .035), 0, BH + .015), (math.pi / 2, 0, 0), ROPE, c="noline", seg=22, rs=8); t.parent = r; _hull(t, .005, taper=0)
    return r
def lpos(i): return V((-.365 + .146 * (i % 6), (-.080, .080)[i // 6], .112 + (.022 if i > 5 else 0)))
def weight(n="wg"):
    r = _em(n); a = lathe(n + "_a", [(0, 0), (.115, 0), (.125, .02), (.105, .15), (.085, .175), (0, .175)], IRON, "noline", 28); b = torus(n + "_r", .050, .015, (0, 0, .215), (math.pi / 2, 0, 0), IRON, c="noline", seg=22, rs=8); c = lathe(n + "_g", [(.122, .045), (.128, .047), (.121, .085), (.117, .083)], GOLD, "noline", 28)
    for o in (a, b, c): o.parent = r; _hull(o, .006, taper=0) if o is not c else None
    return r

def fine(root, r):
    """same loaf, finer round profile, for close-ups"""
    b = bpy.data.objects[root.name + "_b"]; h = r * .92; pr = [(0, h), (r * .30, h * .97), (r * .62, h * .82), (r * .88, h * .54), (r, h * .26), (r * .95, h * .07), (r * .80, 0)]; q = [(-pr[1][0], pr[1][1])] + pr + [(r * .6, -h * .02)]; out = []
    for i in range(1, len(q) - 2):
        for j in range(5): t = j / 5; out.append(tuple(.5 * (2 * q[i][k] + (q[i + 1][k] - q[i - 1][k]) * t + (2 * q[i - 1][k] - 5 * q[i][k] + 4 * q[i + 1][k] - q[i + 2][k]) * t * t + (3 * q[i][k] - q[i - 1][k] - 3 * q[i + 1][k] + q[i + 2][k]) * t ** 3) for k in (0, 1)))
    out = [(max(0, x), z) for x, z in out] + [(r * .80, 0), (0, 0)]; m = b.data.materials[0]; n = lathe("tmpl", out, m, "noline", 64, smooth=True); b.data = n.data; bpy.data.objects.remove(n); ol = b.children[0]; bm = bmesh.new(); bm.from_mesh(b.data); bm.normal_update(); th = .0115 if r > .2 else .008
    for v in bm.verts: v.co = v.co + v.normal * th
    bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); ml = ol.data.materials[0]; ol.data = bpy.data.meshes.new("tmpo"); bm.to_mesh(ol.data); bm.free(); ol.data.materials.append(ml); [setattr(p, "use_smooth", True) for p in ol.data.polygons]; return root
def dust(c, rx, u, s=.085, ry=.12):
    """flour kicked out sideways, low over the surface"""
    for i, o in enumerate(PUFF):
        if not 0 < u < 1: o.scale = (0,) * 3; continue
        x = -1 + 2 * i / 8; e = eo(u, 3); k = s * (.75 + .25 * math.sin(i * 2.3)) * (1 - u) ** 1.1 * min(1, u * 8 + .3); o.location = V(c) + V((x * rx * (.55 + .55 * e), ry * math.sin(i * 2.4) * e, (.05 + .05 * math.sin(i * 1.9)) * e + k * .4)); o.scale = (k,) * 3; o.rotation_euler = (0, .4 * math.sin(i * 2.1), math.radians(-68))
# ================================================================ build
random.seed(5); pic("k_wicker", _wicker)
outside(); room(); shelves(); clutter(); OBODY, OINNER, FLAMES = oven(); TABLE = table(); FA, FB, FC = fore(); finish_uv()
LIGHT = T.point("ovl", oloc(0, -.05, HZ + .50), "#ffb070", 0, .12); LIGHT2 = T.point("ovg", oloc(0, -.35, HZ + .35), "#ff9a50", 9, .15)
bk = baker(); tw = townswoman("tw", "#7a4fa0", "#3f9fe0"); bl = bailiff()
PEEL = peel(); DG = Dough(); fine(DG.root, Dough.R); BSK = basket(); L12 = [loaf(f"lf{i}", LR if i < 12 else .096, ol=.006) for i in range(13)]
TR = [.105, .185, .075, .050, .145]; TRX = [-.535, -.215, .075, .230, .455]        # the tray: five loaves, all different
TRAY = _em("tray"); _o = box("tray_b", 1.38, .42, .030, (0, 0, .015), PEELM, .010); _o.parent = TRAY; _hull(_o, .007, taper=0)
TL = [loaf(f"tl{i}", r, ol=.007) for i, r in enumerate(TR)]; [fine(o, r) for o, r in zip(TL, TR)]
SK = 1.7; SCX, SCY = 0.0, -1.62; SCL = Scales("sc", SK); SCL.root.location = (SCX, SCY, 0); WG = weight(); LG_ = [rod(f"sling{i}", (0, 0, 0), (0, 0, 1), .009, ROPE, c="noline") for i in range(2)]
for o in list(SCL.pan[0].children): [bpy.data.objects.remove(q, do_unlink=True) for q in [*o.children, o]]       # the bread side carries the basket itself, on ropes
HOOK = torus("hook", .030, .010, (0, 0, 0), (math.pi / 2, 0, 0), IRON, c="noline", seg=18, rs=8); _hull(HOOK, .004, taper=0)
LSK = T.mesh_obj("lsk", T.bm_sphere(1, 40, 24), SACK, "noline")
for v in LSK.data.vertices: x, y, z = v.co; g = lambda q, e: math.copysign(abs(q) ** e, q); v.co = V((g(x, .75) * .40 * (1 + .04 * math.sin(z * 5 + y * 4)), g(y, .75) * .23 * (1 + .05 * math.sin(x * 6)), g(z, .70) * .115))
_hull(LSK, .008, taper=0); _q = lathe("lsk_e", [(0, 0), (.03, 0), (.028, .03), (.075, .10), (.06, .115), (0, .08)], SACK, "noline", 20, smooth=True); _q.rotation_euler = (0, -math.pi / 2, 0); _q.location = (-.375, 0, .01); _q.parent = LSK; _hull(_q, .007, taper=0); _q = torus("lsk_t", .034, .012, (-.392, 0, .01), (0, math.pi / 2, 0), sm("k_tie", "#d8463c"), c="noline", seg=18, rs=6); _q.parent = LSK
PUFF = puffs(9); FIST = _em("fist"); FIST.scale = (1.4,) * 3; _q = T.ell("fist_a", (.040, .034, .036), (0, 0, 0), INKM, c="noline", seg=18, rings=12); _q.parent = FIST; _q = rod("fist_b", (0, 0, .01), (0, 0, .085), .0165, INKM, c="noline"); _q.parent = FIST; _q = T.ell("fist_c", (.0165,) * 3, (0, 0, .085), INKM, c="noline", seg=12, rings=8); _q.parent = FIST
RAG = T.ell("rag", (.052, .030, .044), (0, 0, 0), sm("k_rag", "#58a8e0"), c="noline", seg=18, rings=12); _hull(RAG, .006, taper=0); DROPS = [drop(f"sw{i}", "#8fd4ff", .9) for i in range(5)]
RAYS = [(rod(f"ray{i}", (0, 0, 0), (0, 0, 1), .02, T.flat("rayy", "#ffe03a", 1.1), c="noline"), rod(f"rayi{i}", (0, 0, 0), (0, 0, 1), .02, INKM, c="noline")) for i in range(7)]
STARS = [star(f"ts{i}", c) for i, c in enumerate(("#ffffff", "#fff3a0", "#ffd84a", "#ffffff", "#fff3a0"))]
def twinkle(i, p, f, f0, k=.05, n=14):
    u = (f - f0) / n
    if 0 <= u < 1: d = cam.matrix_world.translation - V(p); q = k * math.sin(math.pi * min(1, u * .92 + .10)); o = STARS[i]; o.scale = (q,) * 3; o.location = p; o.rotation_euler = (0, .9 * u + i, math.atan2(d.x, -d.y))
class Wisp:
    """a curl of steam: a tube whose thickness swells and dies while it climbs"""
    N, K = 22, 8
    def __init__(s, i):
        bm = bmesh.new(); G = [[bm.verts.new((j, q, i)) for q in range(s.K)] for j in range(s.N)]; [bm.faces.new((G[j][q], G[j + 1][q], G[j + 1][(q + 1) % s.K], G[j][(q + 1) % s.K])) for j in range(s.N - 1) for q in range(s.K)]; s.i = i; s.o = T.mesh_obj(f"wsp{i}", bm, T.flat("k_steam", "#fffdf6"), "noline")
    def pose(s, base, u, h, r):
        co = []; g = eo(min(1, u * 1.3), 2)
        for j in range(s.N):
            v = j / (s.N - 1); w = r * math.sin(math.pi * v) ** .7 * math.sin(math.pi * u) ** .6; z = h * (g * .55 + v * .62); c = V(base) + V((.028 * math.sin(v * 7.5 + s.i * 2 + u * 3), 0, z))
            for q in range(s.K): a = math.tau * q / s.K; co += [c.x + w * math.cos(a), c.y + w * math.sin(a), c.z]
        s.o.data.vertices.foreach_set("co", co); s.o.data.update()
STEAM = [Wisp(i) for i in range(5)]
def show(on, *os_):
    for r in os_:
        r = r.ch.root if isinstance(r, Act) else r
        for o in [r, *r.children_recursive]: o.hide_render = not on
def grip(a, f, **t):
    for s in "LR":
        if t.get(s) is not None:
            d = (a.ch.hand_world(s) - t[s]).length
            if d > .015: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def rays(c, f, f0, n=16, r0=.17, r1=.31):
    u = (f - f0) / n; A = cam.matrix_world.to_3x3(); ax, az = A @ V((1, 0, 0)), A @ V((0, 1, 0))
    for i, (o, k) in enumerate(RAYS):
        on = 0 <= u < 1; o.hide_render = k.hide_render = not on
        if on: a = D2(62 + 180 * i / 6); d = ax * math.cos(a) + az * math.sin(a); g = eo(u, 3); p, q = V(c) + d * lerp(.10, r0 + .05 * u, g), V(c) + d * lerp(.12, r1, g) ; q = q.lerp(p, ss((u - .55) / .45) * .97); w = .017 * (1 - .5 * u); T.stick(o, p, q, w); b = (V(c) - cam.matrix_world.translation).normalized() * .012; T.stick(k, p - d * .008 + b, q + d * .008 + b, w + .008)
def steam(f, src, f0, f1, up=.30, s=.011):
    for i, w in enumerate(STEAM):
        u = (f - f0 - i * 5) / 26; on = f < f1 and u > 0 and i < len(src) * 2; u %= 1
        w.o.hide_render = not on or not .02 < u < .98
        if on: w.pose(src[i % len(src)], u, up, s)

# ================================================================ shot 1: the peel goes into the oven
FY = 30; FD = V((math.sin(D2(FY)), -math.cos(D2(FY)), 0)); PZ = HZ + .012
def shot_peel(f):
    show(False, tw, bl, BSK, TRAY, *TL, *L12, SCL.root, WG, *LG_, HOOK, LSK, FIST, RAG, *TABLE); show(True, bk, PEEL, DG.root)
    st = [PUSH0 + 2, PUSH0 + 8, PUSH0 + 14, PUSH0 + 20]; q = [ss((f - a) / 6) for a in st]; hop = [math.sin(math.pi * max(0, min(1, (f - a) / 6))) * .05 for a in st]; S = .20; fl = S * (q[0] + q[2]); fr = S * (q[1] + q[3]); bd = (fl + fr) / 2
    adv = lerp(0, 1.10, ss((f - PUSH0) / (PUSH1 - PUSH0))); out = .58 - adv                       # distance of the blade in front of the mouth
    jig = .010 * math.sin(f * .55) * (1 - ss((f - PUSH1 + 6) / 6)); ax = lambda d, z=0: V((OX, OY, PZ + z)) + ODIR * d
    PEEL.location = ax(out); PEEL.rotation_euler = (0, 0, OTH + math.pi); sq = 1 + .05 * math.sin(f * .55 + .6) + .10 * ring(f - PUSH1, .9, 4); DG.pose(ax(out, .022 + max(0, jig)), 0, sq)
    ANCH = 1.42; b0 = ax(ANCH) - FD * .27; b0.z = 0; p = b0 - ODIR * bd; bk.at(p.x, p.y, FY); w = lambda s_, d, z: bk.loc(b0 + Matrix.Rotation(D2(FY), 3, "Z") @ V((s_ * .095, 0, 0)) - ODIR * d + V((0, 0, z)))
    hL, hR = ax(ANCH - .19 - bd + lerp(.10, -.12, ss((f - PUSH0) / (PUSH1 - PUSH0))), .012), ax(ANCH + .17 - bd + lerp(.10, -.06, ss((f - PUSH0) / (PUSH1 - PUSH0))), .012)
    bk.pose(f, "smile" if f < PUSH1 - 6 else "grin", armL=hL, armR=hR, legs=(w(1, fl, hop[0] + hop[2]), w(-1, fr, hop[1] + hop[3])), head_yaw=-.22 + .26 * ss((f - PUSH0 - 4) / 14), head_tilt=.05 * math.sin(f * .2), lean=.05, look=1, bob=.012 * math.sin(f * .55)); grip(bk, f, L=hL, R=hR)

# ================================================================ shot 2: from inside the oven
def shot_oven(f):
    show(False, tw, bl, PEEL, BSK, TRAY, *TL, *L12, SCL.root, WG, *LG_, HOOK, LSK, FIST, RAG, *TABLE); show(True, bk, DG.root); show(False, *OBODY, bpy.data.objects["ov_ib"]); show(True, bpy.data.objects["ov_v"], bpy.data.objects["ov_vf"])
    for o, (x, y, s_) in zip(FLAMES, ((-.50, .20, 1.0), (-.44, .38, 1.15), (-.56, .40, 1.5), (.50, .22, 1.05), (.45, .40, 1.1), (.57, .42, 1.5), (-.40, .58, .7), (.41, .60, .7))): o.location = (x, y, HZ + .03); o.scale = [v * s_ * .82 / o["s"] for v in o.scale]; o.rotation_euler.z = math.pi
    show(True, *[o for o in OBODY if o.name.startswith(("ov_j", "ov_w", "ov_l"))])
    LIGHT.data.energy = 14 + 2 * math.sin(f * .9) + math.sin(f * 1.7)
    u = (f - SHR0) / (SHR1 - SHR0); st = 0 if u <= 0 else min(1, (min(3, math.floor(u * 3)) + eo(min(1, (u * 3 - math.floor(u * 3)) * 1.5), 3)) / 3) if u < 1 else 1.0; ph = u * 3 % 1 if 0 < u < 1 else 0
    sq = 1 + .05 * math.sin(f * .45) * (1 - st) + (.16 * math.sin(ph * math.pi * 2) * math.exp(-ph * 3) if 0 < u < 1 else 0) + .10 * ring(f - SHR1, .9, 5); DG.pose(oloc(0, .50, HZ + .006), st, sq, OTH + .3)
    p = oloc(.0, -.40, 0); e = "happy" if f < SHR0 + 3 else "confused" if f < SHR0 + 14 else "shock" if f < SHR1 + 2 else "worried"; dz = k1(f, (SHR0, 0), (SHR0 + 6, .015), (SHR1 - 6, .0), (SHR1, -.025))
    bk.at(p.x, p.y, math.degrees(OTH) + 180, -.245 + dz); bk.pose(f, e, lean=.10 + .06 * ss((f - SHR0 - 4) / 10), head_nod=.10, head_tilt=k1(f, (SHR0, 0), (SHR0 + 8, .16), (SHR0 + 16, -.05), (SHR1 + 6, -.12)), armL=oloc(-.30, -.13, HZ + .03), armR=oloc(.30, -.13, HZ + .03))
    steam(f, [oloc(-.165, .5, HZ + .05), oloc(.165, .5, HZ + .05)], SHR0 + 3, F1, .30, .012)

# ================================================================ shots 3 and 4: the loaves on the table
BKY = -.40
TRY = [0, 0, .02, .10, 0]
def tray_home(i): return V((TRX[i], TY - .01 + TRY[i], TZ + .031))
def shot_tray(f):
    show(False, tw, bl, PEEL, DG.root, BSK, *L12, SCL.root, WG, *LG_, HOOK, LSK, FIST, RAG); show(True, bk, TRAY, *TL, *TABLE); t = f - PLONK; dn = ss((f - CUT3 + 4) / (PLONK - CUT3 + 4)) if f < PLONK else 1; h = .30 * (1 - dn) ** .8
    TRAY.location = (0, TY - .01 + .10 * (h / .30), TZ + h + .02 * abs(ring(t, .9, 3))); bk.at(0, BKY, 0); lift = ss((f - PICK - 4) / 9) * (1 - ss((f - SAME) / 6)); g = ss((f - PICK + 6) / 9)
    sl = ss((f - SAME) / 7); wob = .045 * math.sin((f - PICK - 10) * .34) * (1 if f > PICK + 10 else 0) * (1 - sl)
    hb = mix(tray_home(1) + V((-.02, .19, .05)), V((-.345, BKY - .28, .84 - wob)), lift, .02); hs = mix(tray_home(3) + V((.0, .065, .03)), V((.33, BKY - .27, 1.00 + wob)), lift, .02)
    for i, o in enumerate(TL):
        p = V((TRX[i], TRAY.location.y + TRY[i], TRAY.location.z + .031)); b = (0, .035, .10, .14, .06)[i]; u = t / (6 + b * 40)
        if 0 < u < 1: p.z += b * 4 * u * (1 - u)
        if i == 1: p = mix(p, hb + V((0, -.02, .022)), min(1, lift / .12))
        if i == 3: p = mix(p, hs + V((0, -.01, .024)), min(1, lift / .12))
        o.location = p; o.rotation_euler = (0, (.25 * math.sin(math.pi * u) * (-1) ** i if 0 < u < 1 else 0) + (.10 * math.sin(f * .34) * lift if i == 1 else 0), i * .7)
    edge = lambda s_: V((s_ * .28, TRAY.location.y + .20, TRAY.location.z + .02)); aR, aL = mix(edge(-1), hb, g, .03), mix(edge(1), hs, g, .06)
    if f > SAME + 5: k = ss((f - SAME - 5) / 7); aR, aL = mix(hb, V((-.30, BKY - .24, TZ + .03)), k), mix(hs, V((.30, BKY - .24, TZ + .03)), k)
    e = "smile" if f < PLONK else "shock" if t < 6 else "confused" if f < PICK + 6 else "skeptical" if f < SAME else "pained"
    hy = k1(f, (PLONK + 5, 0), (PLONK + 12, -.42), (PICK - 4, .42), (PICK + 8, -.35), (PICK + 14, -.35), (PICK + 20, .38), (SAME - 3, .38), (SAME + 3, 0)); bk.pose(f, e, armL=aL, armR=aR, head_yaw=hy, look=0 if abs(hy) < .15 else (1 if hy > 0 else -1), lean=.04 + .16 * sl, head_nod=.10 + .16 * sl, head_tilt=.10 * sl * math.sin((f - SAME) * .5), squash=1 - .06 * sl + .04 * ring(t, .9, 4)); grip(bk, f, L=aL, R=aR)
    dust((0, TY - .20, TZ + .01), .72, t / 13, .075, .05); steam(f, [tray_home(i) + V((0, 0, TR[i] * .95)) for i in (0, 1, 2, 4)], PLONK + 3, PICK + 2, .30, .011)
ID = 0                                                                            # the loaf that gives him the idea
def shot_idea(f):
    show(False, tw, bl, PEEL, DG.root, BSK, *L12, SCL.root, WG, *LG_, HOOK, LSK, FIST, RAG); show(True, bk, TRAY, *TL, *TABLE); TRAY.location = (0, TY - .01, TZ); t = f - TRICK; up = ss((f - TRICK + 3) / 6)
    sg = .5 + .5 * math.sin((f - CUT4) * .16); zz = lerp(-.175 - .008 * sg, 0, up) + (.05 * math.sin(math.pi * max(0, min(1, t / 9)))); bk.at(-.02, BKY - .02, 0, zz)
    rst = ss((f - TAKE + 7) / 7); tk = ss((f - TAKE) / 6); home = tray_home(ID) + V((.02, .06, .01)); near = V((-.27, BKY - .30, TZ + .20)); high = V((-.36, BKY - .13, 1.17 + .010 * math.sin(f * .3)))
    ck = lambda s_: wp(bk, (s_ * .200, -.27, .965)); aR = mix(ck(-1), home, rst, .05); aR = mix(aR, near, tk); aR = mix(aR, high, up); aL = mix(ck(1), wp(bk, (.30, -.12, .60)), up, .0)
    for i, o in enumerate(TL): o.location = tray_home(i); o.rotation_euler = (0, 0, i * .7)
    if f >= TAKE: TL[ID].location = mix(tray_home(ID), aR + V((0, -.005, .024)), min(1, (f - TAKE) / 3))
    for i, o in enumerate(TL):
        if i != ID and 0 < t < 9: o.location.z += (.05, .02, .06, .08, .03)[i] * math.sin(math.pi * t / 9)
    sg2 = ss((f - CUT4 - 9) / 7) * (1 - ss((f - CUT4 - 20) / 6)); e = "worried" if CUT4 + 9 < f < CUT4 + 21 else "bored" if f < SPOT - 4 else "neutral" if f < SPOT + 6 else "skeptical" if f < TRICK - 2 else "shock" if f < TRICK + 3 else "laugh"
    hy = k1(f, (CUT4 + 4, .22), (CUT4 + 14, -.10), (CUT4 + 21, -.10), (CUT4 + 27, .30), (SPOT - 6, .30), (SPOT, -.42), (TRICK - 2, -.42), (TRICK + 4, -.05)); bk.pose(f, e, armL=aL, armR=aR, head_yaw=hy, look=0 if abs(hy) < .15 else (1 if hy > 0 else -1), head_nod=lerp(.16 - .20 * sg2, -.04, up), squash=1 + .05 * sg2 - .05 * math.sin(math.pi * max(0, min(1, (f - CUT4 - 21) / 9))), head_tilt=lerp(.05 * math.sin((f - CUT4) * .08) + .05, .06 * math.sin(f * .3), up), lean=lerp(.16, .0, up), breathe=False); rays(TL[ID].location + V((0, 0, .05)), f, TRICK, 18)

# ================================================================ shot 5: twelve and one more
BX_, BY_ = .02, -.88
def basket_at(p, tilt=0.0, drop13=True, hop=None, tip=0.0):
    BSK.location = p; BSK.rotation_euler = (tip, tilt, 0); bpy.context.view_layer.update()
    for i, o in enumerate(L12[:12]): o.location = BSK.matrix_world @ (lpos(i) + V((0, 0, hop(i) if hop else 0))); o.rotation_euler = (Matrix.Rotation(tip, 3, "X") @ Euler((0, tilt, i * 1.3)).to_matrix()).to_euler()
    if drop13: L12[12].location = BSK.matrix_world @ P13; L12[12].rotation_euler = (0, tilt, .4)
P13 = V((0, -.01, .186)); TIP = .24
def shot_dozen(f):
    show(False, bl, PEEL, DG.root, TRAY, *TL, SCL.root, WG, *LG_, HOOK, LSK, FIST, RAG); show(True, bk, tw, BSK, *L12, *TABLE); t = f - LAND; bk.at(-.44, BKY - .04, 22); tw.at(.46, BKY - .04, -22)
    def hop(i):
        u = t / (7 + abs(lpos(i).x) * 8); return (.085 * math.exp(-abs(lpos(i).x) * 3.0) * 4 * u * (1 - u) if 0 < u < 1 else 0) + (.02 * math.sin(math.pi * (f - TWELVE) / 6) * (i in (0, 1, 7)) if 0 < f - TWELVE < 6 else 0)
    basket_at(V((BX_, BY_, TZ + .003 + (BD - .035) * math.sin(TIP) + .018 * abs(ring(t, .7, 5)))), .035 * ring(t, .8, 6), False, hop, TIP); sl0 = 0
    # the twelfth goes in at the baker's end
    pl = BSK.matrix_world @ lpos(6); h0 = V((-.42, BKY - .34, .98)); u = ss((f - CUT5) / (TWELVE - CUT5)); held12 = mix(h0, pl + V((0, .0, .025)), u, .05); off = V((-.030, .035, -.012)); aR = None
    if f < TWELVE: L12[6].location = held12; L12[6].rotation_euler = (0, .3 * (1 - u), 0)
    # one more: up from below the table between the two of them, a proud look, a toss
    rm = lambda s_, y=.0: BSK.matrix_world @ V((s_ * (BW - .05), BD + .03 + y, BH + .025)); LOW = V((-.16, BKY - .07, TZ - .04)); prou = V((-.085, BKY - .24, 1.045 + .008 * math.sin(f * .3))); wind = V((-.085, BKY - .24, .93)); rel = V((-.075, BKY - .25, 1.12)); fol = V((-.12, BKY - .22, 1.08)); idle = wp(bk, (.20, -.07, .60))
    LL = mix(idle, LOW, ss((f - TWELVE + 3) / 6)) if f < TWELVE + 5 else mix(LOW, prou, ss((f - TWELVE - 5) / (SHOW13 - TWELVE - 5))) if f < SHOW13 else mix(prou, wind, ss((f - SHOW13 - 3) / 5)) if f < THROW - 3 else mix(wind, rel, min(1, (f - THROW + 3) / 3)) if f < THROW else mix(rel, fol, eo((f - THROW) / 4))
    dst = ss((f - LAND - 14) / 8); cl = V((-.37, BKY - .32, .95)); cp = .055 * abs(math.sin((f - SAFE) * math.pi / 7)) if SAFE - 7 < f < SAFE + 21 else .0; d1 = ss((f - SAFE - 21) / 9); hipR, hipL = wp(bk, (-.185, -.06, .66)), wp(bk, (.185, -.06, .66)); BR = Matrix.Rotation(D2(22), 3, "Z") @ V((1, 0, 0))
    aR = held12 + off if f < TWELVE else mix(pl + off, rm(-1), ss((f - TWELVE) / 6)); aR = mix(mix(aR, cl - BR * (cp + .022), dst), hipR, d1); aL = mix(mix(LL, cl + BR * (cp + .022), dst), hipL, d1)
    L = L12[12]
    if f < TWELVE + 5: L.location = (0, 0, -5)
    elif f < THROW: L.location = LL + V((.0, -.012, .026)); L.rotation_euler = (0, 0, .4)
    else:
        a, b = rel + V((0, -.012, .026)), BSK.matrix_world @ P13; q = min(1, (f - THROW) / (LAND - THROW)); L.location = a.lerp(b, q) + V((0, -.05 * math.sin(math.pi * q), .34 * 4 * q * (1 - q))); L.rotation_euler = (TIP * q, math.tau * q, .4)
        if t > 0: v = min(1, t / 9); w = min(1, max(0, (t - 9) / 6)); L.location = b + V((0, 0, .12 * 4 * v * (1 - v) + .03 * 4 * w * (1 - w))); L.rotation_euler = (TIP, .25 * math.sin(math.tau * v), .4)
    e = "smile" if f < SHOW13 - 3 else "smug" if f < THROW - 2 else "grin" if f < LAND + 12 else "smug" if f < SAFE + 16 else "happy"
    hy = k1(f, (TWELVE, .05), (SHOW13 - 8, .30), (SHOW13 + 2, .30), (THROW, .30), (LAND + 14, .10), (SAFE, -.25), (SAFE + 14, -.25), (SAFE + 24, .25)); bk.pose(f, e, armR=aR, armL=aL, head_yaw=hy, head_tilt=.05 * math.sin(f * .13) + (.10 if SAFE - 2 < f < SAFE + 16 else 0), lean=.05); grip(bk, f, R=aR, L=aL)
    j = .05 * math.sin(math.pi * min(1, max(0, (t - 2) / 9))) + (.03 * math.sin(math.pi * min(1, max(0, (t - 12) / 8)))); clp = ss((t - 1) / 6) * (1 - ss((f - SAFE - 4) / 12)); wR = BSK.matrix_world @ V((.20, BD + .03, BH + .025)); wL = BSK.matrix_world @ V((BW - .02, BD + .02, BH + .025))
    e = "smile" if f < SHOW13 + 2 else "skeptical" if f < THROW else "shock" if f < LAND + 3 else "laugh" if f < SAFE + 6 else "happy"; tw.at(.46, BKY - .04, -22, j); up1, up2 = wp(tw, (-.27, -.18, 1.00 + .02 * math.sin(f * .6))), wp(tw, (.27, -.18, 1.00 - .02 * math.sin(f * .6))); aa, ab = mix(wR, up1, clp, .03), mix(wL, up2, clp, .03)
    tw.pose(f, e, armR=aa, armL=ab, head_yaw=k1(f, (THROW - 8, -.15), (THROW, -.42), (LAND, .12), (SAFE, -.05), (SAFE + 14, -.30)), head_nod=k1(f, (THROW, 0), (THROW + 5, -.10), (LAND, .12), (LAND + 10, .0)), head_tilt=.05 * math.sin(f * .14 + 2), look=0); grip(tw, f, R=aa, L=ab)
    dust((BX_, BY_ - .21, TZ), .50, t / 11, .050, .04)
    for i, (dx, dz, t0) in enumerate(((-.13, .10, 5), (.14, .13, 10), (.0, .20, 16), (-.16, .16, 24), (.13, .05, 31))): twinkle(i, BSK.matrix_world @ P13 + V((dx, -.12, dz)), f, LAND + t0)
    if SAFE <= f < SAFE + 12: dust(cl + V((0, -.02, -.03)), .11, (f - SAFE) / 11, .040, .05)

# ================================================================ shot 6: the scales
ARM = .30 * SK; BZ_ = .60 * SK; RP = .42; AD = -.30                               # beam arm, height, rope drop, final tilt
def beam_a(f):
    a0 = .13; t = f - DROP
    if t <= 0: return a0 + .012 * math.sin(f * .3)
    if f < THUMP: return lerp(a0, AD, (t / (THUMP - DROP)) ** 1.8)
    n = f - THUMP; return AD + .13 * abs(math.sin(n * .42)) * math.exp(-n / 5)
def shot_scales(f):
    show(False, tw, PEEL, DG.root, TRAY, *TL); show(True, bk, bl, BSK, *L12, SCL.root, WG, *LG_, HOOK, LSK, RAG, *TABLE); show(f >= THUMB - 6, FIST); a = beam_a(f); t = f - THUMP; SCL.tilt(a); y = SCY - .03 * SK
    ap = V((SCX - ARM * math.cos(a), y, BZ_ + ARM * math.sin(a))); HOOK.location = ap - V((0, 0, .028)); hz = ap.z - .05 - RP - BH - .02; sway = .02 * ring(t, .5, 9)
    def hop(i): u = t / 8; return .035 * (1 + (i % 3)) * .6 * 4 * u * (1 - u) if 0 < u < 1 else 0
    basket_at(V((ap.x + sway, y, hz)), .04 * ring(t, .6, 7), True, hop)
    if 0 < t < 10: u = t / 10; L12[12].location.z += .11 * 4 * u * (1 - u)
    for i, s_ in enumerate((-1, 1)): T.stick(LG_[i], ap - V((0, 0, .05)), BSK.matrix_world @ V((s_ * (BW + .035), 0, BH + .062)), .010)
    sq = 1 - .10 * math.exp(-max(0, t) / 5) * (t >= 0); LSK.location = (SCX - ARM * math.cos(AD), y + .01, .118 * sq); LSK.scale = (1, 1, sq)
    # weight: thrown up by the pan, lands again
    pw = SCL.pan[1].matrix_basis @ V((0, 0, 0)); bpy.context.view_layer.update(); pz = SCL.pan[1].matrix_world.translation + V((0, 0, .008)); n = f - THUMP + 1; WG.location = pz
    if 0 < n < 13: WG.location.z = max(pz.z, pz.z + .24 * 4 * (n / 13) * (1 - n / 13))
    WG.rotation_euler = (0, .16 * math.sin(max(0, n) * .5) * math.exp(-max(0, n) / 8) * (n > 0), 0)
    rim = lambda s_: BSK.matrix_world @ V((s_ * .17 - .08, BD + .03, BH + .020)); bl.at(-.68, SCY + .43, 12); let = ss((f - DROP) / 5); sh = ss((f - SHRUG) / 6) * (1 - ss((f - SHRUG - 13) / 6)); tu = ss((f - THUMB + 6) / 6)
    op = lambda s_: wp(bl, (s_ * .27, -.16, .80)); aL, aR = mix(rim(1), op(1), let), mix(rim(-1), op(-1), let)
    if f >= DROP + 3: aL, aR = mix(aL, wp(bl, (.35, -.12, .92)), sh), mix(aR, wp(bl, (-.35, -.12, .92)), sh)
    tp = wp(bl, (.31, -.20, .985)); aL = mix(aL, tp, tu); aR = mix(aR, wp(bl, (-.185, -.05, .66)), tu); aL += V((0, 0, .012 * math.sin((f - THUMB) * .5) * tu))
    e = "neutral" if f < DROP else "shock" if f < THUMP + 8 else "confused" if f < SHRUG + 2 else "skeptical" if f < THUMB - 5 else "smile" if f < THUMB else "grin"; hy = k1(f, (THUMP, .05), (THUMP + 8, .05), (SHRUG, .28), (THUMB - 4, .28), (THUMB + 4, -.02))
    bl.pose(f, e, armL=aL, armR=aR, head_yaw=hy, head_nod=k1(f, (DROP, .10), (THUMP, .20), (SHRUG, 0)), head_tilt=.16 * sh, lean=k1(f, (THUMP, .08), (SHRUG, .0)), bob=.030 * sh); grip(bl, f, L=aL, R=aR); FIST.scale = (lerp(.62, 1.4, tu),) * 3; FIST.location = bl.ch.hand_world("L"); FIST.rotation_euler = (0, .10 * math.sin(f * .3), 0)
    # the baker: chews his nails, then relief
    bk.at(.80, SCY + .47, -14); wi = ss((f - THUMP - 14) / 10); br = lerp(0, 1, ss((f - THUMB + 6) / 12)); sweep = wp(bk, (lerp(-.27, -.185, br), lerp(-.13, -.235, br), 1.19)); chew = [wp(bk, (s_ * .05, -.285, .90 + .008 * math.sin(f * 1.3 + s_))) for s_ in (-1, 1)]
    flick = ss((f - THUMB - 8) / 6); aR = mix(mix(chew[0], sweep, wi, .02), wp(bk, (-.30, -.14, .98)), flick); aL = mix(chew[1], wp(bk, (.19, -.05, .58)), ss((f - THUMP - 5) / 8)); e = "nervous" if f < THUMP else "shock" if f < THUMP + 9 else "worried" if f < THUMP + 16 else "happy" if f < THUMB + 8 else "laugh"
    bk.pose(f, e, armR=aR, armL=aL, head_yaw=k1(f, (THUMP, -.25), (THUMP + 12, -.30), (THUMB, .05)), head_tilt=-.26 * wi * (1 - flick), head_nod=.10 * wi * (1 - flick), lean=k1(f, (THUMP, .06), (THUMP + 5, .0)), bob=.004 * math.sin(f * 1.3) * (f < THUMP) + .03 * math.sin(math.pi * min(1, max(0, (t - 1) / 8))))
    RAG.location = bk.ch.hand_world("R") + V((.0, -.018, .01)); RAG.scale = (1,) * 3; show(True, RAG)
    for i, o in enumerate(DROPS):
        u = (f - THUMB - 11 - i * .6) / 11
        if 0 < u < 1: o.scale = (1 - u * .3,) * 3; o.location = wp(bk, (-.32, -.16, 1.0)) + V((-.05 - (.16 + .05 * i) * u, -.02 * i, (.16 + .04 * (i % 3)) * u - .34 * u * u))
    dust((LSK.location.x, y - .12, .10), .62, (t + 1) / 17 if t >= 0 else 0, .115, .16)

# ================================================================ cameras
CAMS = [(F0, 0, CUT2, (-.75, -5.20, 1.42), (-.17, .10, .97), 38, (-.42, -4.70, 1.34), (-.03, .15, .98), 38, -.5, 4.5, lambda: DG.root.location, .1),
        (CUT2, 0, CUT3, oloc(.08, 1.98, 1.22), oloc(0, .20, .97), 54, oloc(-.06, 1.80, 1.17), oloc(0, .20, .96), 54, .5, 6.0, oloc(0, .35, .9), .15),
        (CUT3, 0, CUT4, (.42, -4.75, 1.72), (0, -.70, .93), 38, (.10, -4.30, 1.64), (0, -.70, .92), 38, .5, 4.5, V((0, -.75, .9)), .1),
        (CUT4, 0, CUT5, (-.75, -4.00, 1.48), (-.07, -.60, .93), 38, (-.50, -3.55, 1.40), (-.10, -.60, .95), 38, -.5, 4.0, V((0, -.70, .9)), .1),
        (CUT5, 0, CUT6, (.28, -4.75, 2.20), (.0, -.72, .95), 38, (-.12, -4.35, 2.08), (.0, -.72, .94), 38, .5, 4.5, V((0, -.80, .9)), .1),
        (CUT6, 0, F1, (-.25, -7.45, 2.10), (-.01, -1.45, .97), 38, (.08, -7.10, 2.02), (-.005, -1.45, .97), 38, -.4, 5.0, V((0, -1.4, .9)), .15)]
KICKS += [(PLONK, .40), (TRICK, .30), (LAND, .30), (THUMP, .60)]
def anim(f):
    for s in DROPS + PUFF + STARS: s.scale = (0,) * 3
    for w in STEAM: w.o.hide_render = True
    for a, b in RAYS: a.hide_render = b.hide_render = True
    LIGHT.data.energy = 0; show(True, *OBODY, *OINNER, *FLAMES); show(False, bpy.data.objects["ov_v"], bpy.data.objects["ov_vf"])
    for o in FLAMES: o.location = o["p"]
    for i, o in enumerate(FLAMES): s = o["s"]; k = 1 + .14 * math.sin(f * .55 + i * 2.1) + .08 * math.sin(f * 1.13 + i * 4); o.scale = (s * 1.25 * (2 - k) ** .5, s * 1.25, s * k * 1.05); o.rotation_euler = (.0, .10 * math.sin(f * .4 + i * 1.7), 0)
    show(CUT3 <= f < CUT6, *FA); show(f < CUT2, *FB); show(f >= CUT6, *FC)
    (shot_peel if f < CUT2 else shot_oven if f < CUT3 else shot_tray if f < CUT4 else shot_idea if f < CUT5 else shot_dozen if f < CUT6 else shot_scales)(f)
    cams(f, CAMS)
    if f >= CUT4 and f < CUT5: rays(TL[ID].location + V((0, 0, .05)), f, TRICK, 18)
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects))
    run(anim)
