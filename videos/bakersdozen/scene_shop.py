# "Why is a baker's dozen thirteen?" - today's donut shop. Part A = the opening (the 13th donut is plonked on the box), part B = the ending (the old baker begs).
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull
from char3d import FACES
from PIL import Image, ImageDraw

# ================================================================ timing (words -> beats; beats land 0-3 frames before the word)
A0, A1 = 0, 87                      # part A
A_LIFT = 6                          # the 13th donut comes up from behind the box
A_SLAM = 33                         # "thirteen": it lands on the twelve
A_COUNT = 58                        # "and not": shopper starts counting on the fingers
A_CAM = 67                          # "twelve": puzzled look to camera
B0, B1 = 982, 1175                 # part B
B_GLEE = 1017                       # "donut": the shopper hops for joy with it
B_GIFT = 1034                       # "not a gift": the clerk gives us a sly look
B_POP = 1064                        # "very (old baker)": the medieval baker springs up behind the counter
B_KNEEL = 1106                      # "begging": lands on his knees on the counter
B_PUSH = 1118                       # "not to": shoves one more donut forward
B_COP = 1138                        # "police": the bailiff is up in the window
B_DIVE = 1144                       # the baker dives behind the counter
B_BITE = 1153                       # the shopper bites
B_SHRUG = 1162                      # shrug to camera
B_HOLD = 1167                       # quiet last picture

# ================================================================ extra faces, same pen as the others (bs_ prefix = this file only)
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
def _shine(d, x, y, rx, ry):
    F.ell(d, x, y, rx, ry); F.ell(d, x - rx * .34, y - ry * .38, rx * .40, ry * .36, fill=F.WHITE); F.ell(d, x + rx * .34, y + ry * .40, rx * .22, ry * .20, fill=F.WHITE)
def _want(drool):
    def fn(im, d, b, lk):
        """huge shiny eyes, mouth hanging open"""
        sx = .10 * lk + .02
        for s in (-1, 1):
            x, y = s * .27 + sx, -.03; F.ell(d, x + s * .15, .24, .10, .055, fill=(255, 158, 160, 255))
            if b: F.eye_happy(d, x, y)
            else: _shine(d, x, y, .165, .205)
            F.brow(d, x, -.40, s, -.05, 0.0, .05)
        F.open_mouth(im, .12 * lk + .03, .28, .19, .20)
        if drool: x = .12 * lk + .17; F.ell(d, x, .57, .055, .115, fill=(120, 205, 255, 255), outline=F.INK, width=.022)
    return fn
def _beg(im, d, b, lk):
    """wet puppy eyes, steep worried brows"""
    sx = .09 * lk + .02
    for s in (-1, 1):
        x, y = s * .26 + sx, -.02
        if b: F.eye_closed(d, x, y)
        else: _shine(d, x, y, .165, .195); F.stroke(d, F.arc(x, y + .06, .17, .16, 40, 140), .045, col=(120, 205, 255, 255), taper=.4)
        F.brow(d, x, -.34, s, -.12, .06, 0.0)
    F.stroke(d, F.arc(.11 * lk + .03, .58, .12, .09, 200, 340), F.MW, taper=.35)
def _gape(im, d, b, lk):
    """mouth wide open for a bite"""
    for s in (-1, 1):
        x, y = s * .25 + .02, -.09; F.ell(d, x, y, .17, .18, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x - s * .02, y + .085, .055, .06); F.brow(d, x, -.355, s, -.03, 0.0, .05)
    F.open_mouth(im, .02, .14, .27, .42, teeth=.09)
def _chew(k):
    def fn(im, d, b, lk):
        """full cheeks, calm eyes"""
        for s in (-1, 1):
            x = s * .26 + .02
            if b: F.eye_closed(d, x, .0)
            else: F.eye_lidded(im, x, .02, s, .9 * lk, heavy=.24)
            F.brow(d, x, -.36, s, -.09, .04, .03); F.ell(d, x + s * .14, .27, .12, .07, fill=(255, 158, 160, 255))
        F.stroke(d, [(-.13, .38 + .035 * k), (-.04, .42 - .035 * k), (.06, .38 + .035 * k), (.16, .42 - .035 * k)], F.MW, taper=.4)
    return fn
def _huh(im, d, b, lk):
    """straight at the camera: one brow up, small round pupils, crooked mouth"""
    for s in (-1, 1):
        x, y = s * .26 + .02, -.02
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x, y, .185, .195, fill=F.WHITE, outline=F.INK, width=.05); F.ell(d, x + .07 * lk, y + .07 * abs(lk), .070, .076)
        F.brow(d, x, -.42 if s > 0 else -.30, s, .02 if s > 0 else .05, -.02, .06 if s > 0 else 0.0)
    F.stroke(d, [(-.10, .43), (-.02, .38), (.07, .42), (.16, .36)], F.MW, taper=.35)
for n_, g_ in (("bs_want", _want(0)), ("bs_drool", _want(1)), ("bs_beg", _beg), ("bs_gape", _gape), ("bs_chewa", _chew(1)), ("bs_chewb", _chew(-1)), ("bs_huh", _huh)): _face(n_, g_)

# ================================================================ materials
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
def _wall(im, d, k):                                                                # warm orange with big soft dots
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#ff9f3d")
    for i in range(3):
        for j in range(3):
            for ox, oy in ((0, 0), (.5, .5)): x, y, r = (i - .5 + ox) * S / 2 + S / 4, (j - .5 + oy) * S / 2 + S / 4, S * .062; d.ellipse((x - r, y - r, x + r, y + r), fill="#ffbb66")
def _tiles(im, d, k):                                                               # raspberry wall tiles
    S = im.size[0]; n = 8; r = random.Random(2)
    for j in range(n):
        for i in range(n + 1): x, y, t = (i - .5 * (j % 2)) * S / n, j * S / n, r.randint(-8, 8); d.rectangle((x, y, x + S / n, y + S / n), fill=(232 + t, 62 + t, 116 + t), outline=(168, 34, 84), width=3 * k); d.line((x + 8 * k, y + 8 * k, x + S / n - 10 * k, y + 8 * k), fill=(255, 140, 176), width=3 * k)
def _check(im, d, k):
    S = im.size[0]
    for j in range(4):
        for i in range(4): x, y = i * S / 4, j * S / 4; d.rectangle((x, y, x + S / 4, y + S / 4), fill="#fff3e0" if (i + j) % 2 else "#a98bf0", outline="#7f63c4", width=2 * k)
def _street(im, d, k):                                                              # sunny street outside
    W_, H_ = im.size; d.rectangle((0, 0, W_, H_), fill="#5fb9ff"); d.rectangle((0, H_ * .35, W_, H_), fill="#9ad6ff")
    for x, y, r in ((.18, .16, .07), (.25, .13, .09), (.33, .17, .06), (.72, .24, .06), (.79, .21, .08), (.86, .25, .05)): d.ellipse(((x - r) * W_, (y - r * .7) * H_, (x + r) * W_, (y + r * .7) * H_), fill="#ffffff")
    for i, (x, w, h, c) in enumerate(((-.02, .22, .52, "#ff8a5c"), (.20, .19, .62, "#ffe08a"), (.39, .23, .48, "#7fd6a0"), (.62, .20, .60, "#ff9fc0"), (.82, .22, .50, "#8fa8ff"))):
        d.rectangle((x * W_, (1 - h) * H_, (x + w) * W_, H_), fill=c, outline="#4a3a52", width=4 * k); d.rectangle(((x - .01) * W_, (.97 - h) * H_, (x + w + .01) * W_, (1.01 - h) * H_), fill="#fff6e6", outline="#4a3a52", width=3 * k)
        for a in (.25, .75):
            for b in (.10, .30): u, v = (x + w * a) * W_, (1 - h + b) * H_; d.rectangle((u - .027 * W_, v - .05 * H_, u + .027 * W_, v + .05 * H_), fill="#4a7fc4", outline="#fff6e6", width=5 * k)
    for x, y, r in ((.36, .86, .11), (.44, .80, .12), (.90, .88, .13)): d.ellipse(((x - r) * W_, (y - r) * H_, (x + r) * W_, (y + r) * H_), fill="#3fae5a", outline="#2a6e44", width=4 * k)
WALL = T.toon("bs_wall", "#ffffff", tex=tex("bs_wall", (512, 512), _wall), emit=.30, ao=False); TILE = T.toon("bs_tile", "#ffffff", tex=tex("bs_tile", (512, 512), _tiles)); FLOOR = T.toon("bs_fl", "#ffffff", tex=tex("bs_fl", (512, 512), _check))
WHITE = tc("#fff8ee"); VIOLET = tc("#7650d8"); MINT = tc("#38c9a6"); RED = tc("#ef3f5f"); CREAM = tc("#ffe9c8"); GOLDT = T.toon("bs_gold", "#f7b733", gloss=.6); CHROME = T.toon("bs_chr", "#b9c8d6", gloss=.6); WOODT = T.toon("bs_wd", "#ffffff", tex=P.planks("bs_wd", "#d98f50", "#84482c", 3, vertical=False, size=512, nails=False))
PBOX = soft("pbox", "#ff8fc0", shade=(.80, .58, .80), lo=0.0, hi=1.2); PIN = soft("pboxin", "#ffc6de", shade=(.84, .68, .84), lo=0.0, hi=1.2); INKM = T.flat("limb_ink", INK)

# ================================================================ small background donuts (one shared mesh per icing)
ICE = ("#ff5f9e", "#6b3a26", "#fff3e2", "#4fd6b0", "#ffcf3a", "#6f9cff", "#b96fe6", "#ff8a3a")
def _mini_mesh(k):
    """light ring donut lying flat, crust + wavy icing; its sprinkles are a second mesh without drawn lines. R + r = 1"""
    bm = bmesh.new(); R, r = .66, .34; rr = random.Random(k)
    def ring(rad, lo, hi, m, n, wav=0.0):
        rows = []
        for i in range(n):
            t = math.tau * i / n; a = lo - wav * math.sin(t * 5 + k); b = hi + wav * math.sin(t * 5 + k); rows.append([bm.verts.new(((R + rad * math.cos(lerp(a, b, j / 8))) * math.cos(t), (R + rad * math.cos(lerp(a, b, j / 8))) * math.sin(t), rad * math.sin(lerp(a, b, j / 8)))) for j in range(9)])
        for i in range(n):
            for j in range(8): f_ = bm.faces.new((rows[i][j], rows[(i + 1) % n][j], rows[(i + 1) % n][j + 1], rows[i][j + 1])); f_.material_index = m; f_.smooth = True
    ring(r, 0, math.tau, 0, 24); ring(r * 1.07, .05, math.pi - .05, 1, 24, .16); b2 = bmesh.new()
    for q in range(12):
        t = q * math.tau / 12 + rr.uniform(-.2, .2); p = rr.uniform(.8, 2.3); c = V(((R + r * 1.1 * math.cos(p)) * math.cos(t), (R + r * 1.1 * math.cos(p)) * math.sin(t), r * 1.1 * math.sin(p))); n0 = len(b2.faces)
        bmesh.ops.create_cube(b2, size=1, matrix=Matrix.Translation(c) @ Matrix.Rotation(rr.uniform(0, 3), 4, "Z") @ Matrix.Diagonal((.17, .06, .05, 1))); b2.faces.ensure_lookup_table()
        for f_ in b2.faces[n0:]: f_.material_index = 2 + q % 3
    out = []
    for nm, b_ in (("", bm), ("s", b2)): me = bpy.data.meshes.new(f"bmini{k}{nm}"); b_.to_mesh(me); b_.free(); out.append(me)
    for me in out:
        for m in (T.toon("bs_crust", "#e39a45"), T.toon(f"bs_ic{k}", ICE[k], gloss=.5), tc("#ffffff"), tc("#ffd23f" if k != 4 else "#ff4f6d"), tc("#3fa7ff" if k != 5 else "#ff4f6d")): me.materials.append(m)
    return out
MINI = [_mini_mesh(k) for k in range(8)]; _mn = [0]
def mini(k, loc, s=.10, rot=(0, 0, 0), c=W):
    o = bpy.data.objects.new(f"mn{_mn[0]}", MINI[k % 8][0]); q = bpy.data.objects.new(f"mns{_mn[0]}", MINI[k % 8][1]); _mn[0] += 1; T.link(o, c); T.link(q, "noline")
    for e in (o, q): e.location = loc; e.scale = (s,) * 3; e.rotation_euler = rot
    return o

# ================================================================ set: camera looks toward +y. Island counter in the middle, window + shelves on the back wall
XL, XR, YB, HC = -1.95, 1.95, 1.75, 3.05
CT, CX0, CX1, CY0, CY1 = .50, -.43, 1.90, -1.06, -.17                                # counter: top height, left/right end, front/back edge
WX0, WX1, WZ0, WZ1 = -1.02, -.16, 1.40, 2.36                                        # window opening
def wuv(o, s):
    """wall texture by world position, so pieces around the window line up"""
    me = o.data; uv = (me.uv_layers.active or me.uv_layers.new()).data
    for p in me.polygons:
        for li in p.loop_indices: q = o.location + me.vertices[me.loops[li].vertex_index].co; uv[li].uv = ((q.x if abs(p.normal.x) < .5 else q.y) / s, (q.z if abs(p.normal.z) < .5 else q.y) / s)
def noshadow(*o):
    for q in o: q.visible_shadow = False
def room():
    f = T.box("floor", (6, 9, .1), (0, 0, -.05), FLOOR); T.uv_box(f, 1.5); noshadow(f)
    bm = bmesh.new(); X_, Z_ = (XL, WX0, WX1, XR), (1.16, WZ0, WZ1, HC); vv = {(i, j, k): bm.verts.new((x, YB + .12 * k, z)) for i, x in enumerate(X_) for j, z in enumerate(Z_) for k in (0, 1)}      # one mesh with the window hole: no seams
    for i in range(3):
        for j in range(3):
            if (i, j) != (1, 1): [bm.faces.new([vv[q] for q in ((i, j, k), (i + 1, j, k), (i + 1, j + 1, k), (i, j + 1, k))]) for k in (0, 1)]
    for a, b in (((1, 1), (2, 1)), ((2, 1), (2, 2)), ((2, 2), (1, 2)), ((1, 2), (1, 1))): bm.faces.new((vv[(*a, 0)], vv[(*b, 0)], vv[(*b, 1)], vv[(*a, 1)]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("bwall", bm, WALL, W, smooth=False); wuv(o, 1.0)
    if sum(p.normal.y for p in o.data.polygons if abs(p.center.y - YB) < .01) > 0: o.data.flip_normals()
    p = T.box("btile", (XR - XL, .15, 1.16), (0, YB + .045, .58), TILE); T.uv_box(p, .9); T.box("btrim", (XR - XL, .07, .06), (0, YB - .03, 1.17), WHITE)
    for s, x in ((1, XR), (-1, XL)):
        o = T.box(f"sw{s}", (.12, 8, HC), (x + s * .06, YB - 4, HC / 2), WALL); wuv(o, 1.0); noshadow(o); o = T.box(f"st{s}", (.03, 8, 1.16), (x - s * .015, YB - 4, .58), TILE); T.uv_box(o, .9); noshadow(o)
    noshadow(T.box("ceil", (XR - XL + .3, 8, .1), (0, YB - 4, HC + .05), tc("#fff1dc")))
    # window: frame, bars, sill with flower box, awning outside is not seen; painted street behind
    cx, cz, w, h = (WX0 + WX1) / 2, (WZ0 + WZ1) / 2, WX1 - WX0, WZ1 - WZ0
    b = MB()
    for s in (-1, 1): b.box((.08, .16, h + .16), (cx + s * (w / 2 + .03), YB - .01, cz)); b.box((w + .14, .16, .08), (cx, YB - .01, cz + s * (h / 2 + .03)))
    b.obj("wfr", WHITE, W, .8); T.box("wsill", (w + .30, .22, .05), (cx, YB - .10, WZ0 - .07), WHITE)
    o = T.box("street", (4.6, .02, 3.0), (cx, YB + 1.7, 1.75), emit_tex("bs_street", tex("bs_street", (920, 600), _street), .98)); uvplane(o); noshadow(o)
    for i in range(6):                                                              # scalloped valance over the window
        x = WX0 - .06 + (i + .5) * (w + .12) / 6; c = (RED, WHITE)[i % 2]; r_ = (w + .12) / 12; bm = bmesh.new(); f_ = bm.faces.new([bm.verts.new((x + a, YB - .24, WZ1 + b)) for a, b in ((-r_, .25), *((-r_ * math.cos(math.pi * q / 12), .05 - r_ * math.sin(math.pi * q / 12)) for q in range(13)), (r_, .25))])
        g = bmesh.ops.extrude_face_region(bm, geom=[f_]); bmesh.ops.translate(bm, verts=[v for v in g["geom"] if isinstance(v, bmesh.types.BMVert)], vec=(0, .20, 0)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj(f"va{i}", bm, c, W, smooth=False)
    # shelves with standing donuts on the right, giant donut sign with bulbs above
    for j, z in enumerate((1.40, 1.78)):
        T.box(f"wsh{j}", (1.74, .26, .045), (.98, YB - .14, z), WOODT)
        for i in range(6): mini(i * 3 + 1 + j * 2, (.25 + i * .29, YB - .15, z + .155), .135, (D2(78), 0, .2 * math.sin(i * 2 + j)))
    s = .36; sx, sz = .74, 2.46; o = mini(0, (sx, YB - .16, sz), s, (D2(88), .3, 0)); T.cyl("sg_b", s * 1.24, .05, (sx, YB - .03, sz), VIOLET, seg=48, rot=(D2(90), 0, 0)); torus("sg_r", s * 1.24, .030, (sx, YB - .06, sz), (D2(90), 0, 0), GOLDT, seg=48)
    for i in range(16): a = i * math.tau / 16; T.ell(f"bulb{i}", (.030,) * 3, (sx + s * 1.24 * math.cos(a), YB - .10, sz + s * 1.24 * math.sin(a)), M["lampg"], seg=10, rings=6)
    for i, x in enumerate((-1.45, 1.52)):                                           # pendant lamps
        a = (rod(f"lc{i}", (x, .9, HC), (x, .9, 2.55), .012, INKM), T.cyl(f"ls{i}", .20, .15, (x, .9, 2.50), (MINT, RED)[i], seg=24, r2=.05), T.ell(f"lg{i}", (.085,) * 3, (x, .9, 2.43), M["lampg"], seg=16, rings=10)); noshadow(*a)
    # back counter with coffee machine and jars
    T.box("bk", (2.1, .42, .84), (.95, YB - .24, .42), MINT); T.box("bkt", (2.2, .48, .05), (.95, YB - .26, .865), WOODT)
    T.box("esp", (.46, .30, .34), (.40, YB - .24, 1.06), CHROME); T.box("esp2", (.48, .10, .09), (.40, YB - .41, 1.17), RED)
    for i, c in enumerate(("#ff8fb4", "#ffd23f", "#6fd6ff")): T.cyl(f"jar{i}", .07, .22, (.92 + .20 * i, YB - .25, 1.00), tc(c), seg=18); T.cyl(f"jarl{i}", .075, .05, (.92 + .20 * i, YB - .25, 1.135), WHITE, seg=18)
def counter():
    """island display counter, full of donuts at the front and at its left end. No glass faces (they would hide the drawn lines): glints only"""
    x0, x1, y0, y1 = CX0 + .02, CX1, CY0 + .02, CY1 - .02; xm, w, ym, d = (x0 + x1) / 2, x1 - x0, (y0 + y1) / 2, y1 - y0
    T.box("c_top", (w + .04, d + .04, .045), (xm, ym, CT - .0225), T.toon("bs_top", "#b9f2e4", emit=.08)); T.box("c_ed", (w + .05, d + .05, .016), (xm, ym, CT - .052), GOLDT); T.box("c_base", (w, d, .10), (xm, ym, .05), VIOLET); T.box("c_back", (w - .30, d - .34, .37), (xm + .15, ym + .17, .27), CREAM)
    fr = MB()
    for x in (x0 + .015, *np.arange(x0 + .62, x1, .62)): fr.box((.026, .026, .36), (x, y0 + .015, .28))
    fr.box((.026, .026, .36), (x0 + .015, y1 - .015, .28)); fr.obj("c_fr", GOLDT, W, .8); T.box("c_sh", (w, .28, .014), (xm, y0 + .15, .272), CHROME); T.box("c_sh2", (.28, d, .014), (x0 + .15, ym, .271), CHROME)
    for j, z in enumerate((.10, .279)):
        for i in range(11): mini((i * 3 + j * 5) % 8, (x0 + .12 + i * .205, y0 + .11, z + .070), .092, (D2(50), 0, .15 * math.sin(i * 1.7 + j)))
        for i in range(3): mini((i * 5 + j * 3 + 2) % 8, (x0 + .11, y0 + .32 + i * .205, z + .070), .092, (D2(50), 0, D2(-90)))
    for i in range(12): T.cyl(f"c_dot{i}", .026, .012, (x0 + .10 + i * .19, y0 - .004, .05), WHITE, seg=18, rot=(D2(90), 0, 0))
    m = T.flat("bs_glint", "#ffffff", 1.0, alpha=.28)
    for i, x in enumerate((-.30, .36, 1.0)):
        for q, w_ in ((0, .06), (.10, .022)):
            bm = bmesh.new(); a = x + q; bm.faces.new([bm.verts.new(p_) for p_ in ((a, y0 - .006, .11), (a + w_, y0 - .006, .11), (a + w_ + .13, y0 - .006, .44), (a + .13, y0 - .006, .44))]); noshadow(T.mesh_obj(f"c_gl{i}{q}", bm, m, "noline", smooth=False))
def corner():
    """little round table with donuts and a stool in the left corner"""
    x, y = -1.25, .95; T.cyl("tb_t", .36, .035, (x, y, .56), WHITE, seg=40); T.cyl("tb_e", .365, .03, (x, y, .535), RED, seg=40); rod("tb_p", (x, y, .03), (x, y, .52), .035, CHROME); T.cyl("tb_f", .20, .03, (x, y, .015), CHROME, seg=28)
    T.cyl("tb_s", .085, .02, (x, y, .59), MINT, seg=28); rod("tb_sp", (x, y, .59), (x, y, .74), .018, MINT); T.cyl("tb_s2", .19, .02, (x, y, .745), MINT, seg=32)
    for i in range(5): a = i * math.tau / 5; mini(i + 3, (x + .105 * math.cos(a), y + .105 * math.sin(a), .785), .075, (.1, 0, a))
    mini(0, (x, y, .838), .075); T.cyl("mk", .05, .13, (x + .25, y - .10, .64), WHITE, seg=24, r2=.06); T.cyl("mkb", .0585, .035, (x + .25, y - .10, .645), RED, seg=24)
    for i, (a, b) in enumerate(((-1.25, .30), (-.80, 1.15))): T.cyl(f"sl{i}", .15, .06, (a, b, .42), RED, seg=28); T.cyl(f"slb{i}", .155, .022, (a, b, .39), GOLDT, seg=28); rod(f"slp{i}", (a, b, .03), (a, b, .39), .024, CHROME); T.cyl(f"slf{i}", .13, .03, (a, b, .015), CHROME, seg=24)
def clutter():
    """on the counter: cake dome stand, napkins, tip jar"""
    x, y = 1.22, -.55; T.cyl("cs_f", .09, .02, (x, y, CT + .01), MINT, seg=24); rod("cs_p", (x, y, CT + .01), (x, y, CT + .14), .02, MINT); T.cyl("cs_t", .21, .022, (x, y, CT + .15), MINT, seg=32)
    for i in range(5): a = i * math.tau / 5; mini(i + 2, (x + .115 * math.cos(a), y + .115 * math.sin(a), CT + .195), .082, (.1, 0, a))
    mini(4, (x, y, CT + .255), .082)
sun.rotation_euler = V((.42, .80, -1.0)).to_track_quat("-Z", "Y").to_euler()
room(); counter(); corner(); clutter(); finish_uv()

# ================================================================ the pink box: root = front bottom edge, +y up the slope, +z out of the box; lid hinged at the front
BW_, BD, BH, STEP = .765, .575, .095, .181; DR, Dr = .0535, .0355; TILT = 46
BOX = _em("bx"); LID = _em("bxl"); LID.parent = BOX; TH = .010
def _part(o, par, ol=.006): o.parent = par; _hull(o, ol, taper=0.0); return o
_part(box("bx_b", BW_, BD, TH, (0, BD / 2, TH / 2), PIN), BOX)
for s in (-1, 1): _part(box(f"bx_s{s}", TH, BD, BH, (s * BW_ / 2, BD / 2, BH / 2), PBOX), BOX); _part(box(f"bx_f{s}", BW_ + TH, TH, BH, (0, BD / 2 + s * BD / 2, BH / 2), PBOX), BOX)
_part(box("bxl_p", BW_ + .01, BD, TH, (0, -BD / 2, 0), PBOX), LID); q = box("bxl_i", BW_ - .02, BD - .03, .004, (0, -BD / 2, .007), PIN); q.parent = LID
for s in (-1, 1): _part(box(f"bxl_s{s}", TH, BD, .055, (s * (BW_ / 2 + .008), -BD / 2, .028), PBOX), LID)
_part(box("bxl_f", BW_ + .026, TH, .055, (0, -BD, .028), PBOX), LID)
LIDP = []                                                                           # print inside the lid: a ring of pale donut shapes (no text)
for i in range(4):
    for j in range(3): o = torus(f"bxl_d{i}{j}", .042, .017, (-.27 + .18 * i, -.11 - .175 * j, .010), (0, 0, 0), soft("pprint", "#ff9cc6", shade=(.84, .66, .84), lo=0.0, hi=1.2), c="noline", seg=28, rs=6); o.scale.z = .15; o.parent = LID; LIDP.append(o)
BOW = _em("bow")                                                                    # ribbon for the closed box in part B (on the outside of the lid)
RIB = soft("ribbon", "#7650d8", shade=(.60, .50, .80), lo=0.0, hi=1.2, gloss=.5)
for o in (box("bw_x", BW_ + .03, .055, .006, (0, BD / 2, 0), RIB), box("bw_y", .055, BD + .03, .006, (0, BD / 2, .001), RIB)): o.parent = BOW
for s in (-1, 1): o = torus(f"bw_l{s}", .060, .020, (s * .072, BD / 2, .040), (D2(70), 0, 0), RIB, c="noline", seg=28, rs=8); o.scale = (1.25, .8, 1.5); _part(o, BOW)
o = T.ell("bw_k", (.032, .032, .028), (0, BD / 2, .036), RIB, c="noline"); _part(o, BOW)
STAND = _em("std")                                                                  # wedge the box leans on
bm = bmesh.new(); c_, s_ = math.cos(D2(TILT)), math.sin(D2(TILT)); w_ = BW_ / 2 - .03; vs = [[bm.verts.new((x, y, z)) for y, z in ((.03, 0), (.50 * c_, 0), (.50 * c_, .50 * s_ - .004), (.03, .03 * s_ / c_ - .004))] for x in (-w_, w_)]
bm.faces.new(vs[0]); bm.faces.new(vs[1]); [bm.faces.new((vs[0][i], vs[0][(i + 1) % 4], vs[1][(i + 1) % 4], vs[1][i])) for i in range(4)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); _part(T.mesh_obj("std_w", bm, soft("stdm", "#7650d8"), "noline", smooth=False), STAND)
ICES = ("#7a4128", "#f0384f", "#ffc62e", "#54d8b4", "#6f9cff", "#ff7d3c", "#fff3e2", "#b96fe6", "#ffc62e", "#54d8b4", "#7a4128", "#6f9cff")
DZ = []
for i in range(12):
    d = donut(f"dz{i}", DR, Dr, ICES[i], 20, ol=.006); d.parent = BOX; x, y = (i % 4 - 1.5) * STEP, BD / 2 + (i // 4 - 1) * STEP; d.location = (x, y, TH + Dr); d.rotation_euler = (0, 0, i * 1.3); DZ.append((d, x, y))
R13, r13 = .066, .044; D13 = donut("d13", R13, r13, "#ff4f9a", 34, ol=.0075); LAND = V((0, BD / 2 + STEP / 2, .124))
D14 = donut("d14", .060, .040, "#ffc62e", 26, ol=.007); PH = .115
PED = _em("ped"); _part(lathe("ped_l", [(0, 0), (.075, 0), (.070, .014), (.020, .030), (.017, .085), (.045, .096), (.112, .100), (.115, PH), (0, PH)], soft("pedm", "#ef3f5f", shade=(.6, .48, .7), lo=0.0, hi=1.2, gloss=.4), "noline", 40, smooth=True), PED)   # little cake stand with one more donut
def bitten(src, name):
    """copy of a donut with a bite taken out at local angle 90 deg (+y), crumb inside"""
    root = _em(name); K = [V((s * .034, R13 + r13 * .80, z)) for s in (-1, 1) for z in (0,)] + [V((0, R13 + r13 * .35, 0))]; rad = .050; inb = lambda p: any((p - k).length < rad for k in K)
    bm = bmesh.new()
    for k in K: b = T.bm_sphere(rad, 20, 14); b.transform(Matrix.Translation(k)); me = bpy.data.meshes.new("t"); b.to_mesh(me); bm.from_mesh(me)
    cut = T.mesh_obj(name + "_cut", bm, CRUMB, "rigs")
    for o in src.children:
        if o.type != "MESH": continue
        if "_s" in o.name:
            if inb(sum((o.matrix_basis @ V(b) for b in o.bound_box), V((0, 0, 0))) / 8): continue
            q = o.copy(); T.link(q, "noline"); q.parent = root; continue
        body = o.name.endswith("_b"); q = bpy.data.objects.new(name + ("_b" if body else "_i"), o.data.copy()); T.link(q, "noline"); q.parent = root
        if body: q.data.materials.append(CRUMB); m = q.modifiers.new("b", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"; m.solver = "EXACT"; m.material_mode = "TRANSFER"; m.use_self = True; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); q.modifiers.clear(); q.data = me
        else: b = bmesh.new(); b.from_mesh(q.data); bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=1, use_grid_fill=True); bmesh.ops.delete(b, geom=[v for v in b.verts if inb(v.co)], context="VERTS"); b.to_mesh(q.data); b.free()
        _hull(q, .0075 if body else .005, taper=0.0)
    bpy.data.objects.remove(cut); return root
D13B = bitten(D13, "d13b")

# ================================================================ cast
sh, ck, bk, bl = shopper(), clerk(), baker(), bailiff(); PO.P["vig"] *= .5
for a in (ck, bk):                                                                  # hat band: outline by hull, the drawn line stopped half way round
    o = bpy.data.objects[a.ch.name + "_bcb"]; q = torus(a.ch.name + "_bcl", RX * 1.030, .0062, (0, 0, -.035), (0, 0, 0), T.flat("limb_ink", INK), c="noline", seg=56, rs=8); q.parent = o
FR = .0105
class Fingers:
    """five short ink fingers on a hand dot, raised one by one"""
    def __init__(s, n): s.g = [rod(f"{n}_{q}", (0, 0, 0), (0, 0, 1), FR, INKM, c="noline") for q in range(5)]; s.t = [T.ell(f"{n}_t{q}", (FR,) * 3, (0, 0, 0), INKM, c="noline", seg=12, rings=8) for q in range(5)]
    def put(s, p, k, flip=1, L=.062, sp=1.0):
        for q in range(5):
            u = max(0, min(1, k - q)); a = D2(flip * (52 - 26 * q)) * sp; e = V(p) + V((math.sin(a), -.10, math.cos(a))) * (L * (1.0 - .08 * abs(q - 2)) + .012) * max(.05, u); T.stick(s.g[q], V(p), e, FR); s.t[q].location = e
    def hide(s): s.put((0, 0, -9), 0)
FG = [Fingers("fgR"), Fingers("fgL")]
HOP = []; rr = random.Random(5)                                                     # sprinkles thrown up by the landing
for i in range(18): a = rr.uniform(0, math.tau); HOP.append((rod(f"hop{i}", (-.013, 0, 0), (.013, 0, 0), .0052, T.flat("spr" + SPR[i % 5][1:], SPR[i % 5]), c="noline"), V((math.cos(a) * rr.uniform(.05, .26), rr.uniform(-.22, .05), rr.uniform(.22, .42))), rr.uniform(9, 15), rr.uniform(0, 6)))
RAYS = [star(f"ray{i}", "#ffffff") for i in range(6)]; TWK = [star(f"twk{i}", "#fffbe0") for i in range(4)]; noshadow(*RAYS, *TWK, *[h[0] for h in HOP]); PUFF = puffs(8)
KICKS.append((A_SLAM, 1.3))
def world(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def key(f, ks, e=ss):
    """smooth path through (frame, value or point) keys"""
    if f <= ks[0][0]: return V(ks[0][1]) if isinstance(ks[0][1], (tuple, V)) else ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: u = e((f - a) / (b - a)); return V(p).lerp(V(q), u) if isinstance(p, (tuple, V)) else lerp(p, q, u)
    return V(ks[-1][1]) if isinstance(ks[-1][1], (tuple, V)) else ks[-1][1]
def ring(f, f0, w=.8, d=5.0): n = f - f0; return math.exp(-n / d) * math.sin(n * w) if n >= 0 else 0.0
def off(*obs):
    for o in obs: o.location = (0, 0, -9)
def reach(f, a, s, w, n=""):
    e = (a.ch.hand_world(s) - w).length
    if e > .015: print(f"REACH {f} {a.ch.name} {s} {e:.3f} {n}", flush=True)

# ================================================================ part A
BP = V((-.005, -.625, CT + .003))
def part_a(f):
    off(D13B, D14, PED, BOW); STAND.location = BP; LID.location = (0, 0, 0); bk.hide(); bl.hide(); pose_puffs(PUFF, (0, 0, -9), .1, 0)
    n = f - A_SLAM; hop = max(0, .055 * math.sin(math.pi * n / 7)) if 0 <= n < 7 else max(0, .016 * math.sin(math.pi * (n - 7) / 5)) if 7 <= n < 12 else 0
    BOX.location = BP + V((0, -.3 * hop, hop)); BOX.rotation_euler = (D2(TILT) + .045 * ring(f, A0 - 3, .62, 7) - .10 * ring(f, A_SLAM, .75, 4), 0, .012 * ring(f, A_SLAM, .9, 5)); LID.rotation_euler = (-D2(TILT) - .012 - .10 * max(0, ring(f, A_SLAM + 1, .55, 5)), 0, 0); bpy.context.view_layer.update()
    for i, (d, x, y) in enumerate(DZ):                                              # every donut hops and settles again
        k = (n - .6 * math.hypot(x, y - LAND.y) / .1) / (8 + i % 3); hi_ = max(0, .022 * math.sin(f * .62 - x * 5)) * math.exp(-f / 8); d.location = (x, y, TH + Dr + (.045 * math.sin(math.pi * k) if 0 < k < 1 else hi_)); d.scale = (1, 1, 1 - .16 * max(0, ring(f, A_SLAM + 8, .9, 3)))
    Mb = BOX.matrix_world; Rb = Mb.to_3x3(); up, nn = (Rb @ V((0, 1, 0))).normalized(), (Rb @ V((0, 0, 1))).normalized()
    # clerk: free hand on the box, the other one brings up number thirteen
    sway = math.sin(f * .16 + .5); lift = ss((f - A_LIFT) / 10); wind = ss((f - A_SLAM + 12) / 8) * (1 - ss((f - A_SLAM + 4) / 4)); dn = ss((f - A_SLAM + 4) / 4) ** 1.5
    ck.at(.232, -.005, -8, .055); proud = 1 - ss((f - A_SLAM + 12) / 8); sq = 1 + .05 * wind - .07 * math.exp(-max(0, n) / 4) * (n >= 0)
    back = ss((f - A_SLAM - 9) / 9)
    tgt = Mb @ LAND; hi = V((.020, -.31, .975)); lo = V((.05, -.12, .72)); c = lo.lerp(hi, lift) + V((.010 * sway, 0, .012 * math.sin(f * .3))) * lift * (1 - wind) + V((.01, .03, .075)) * wind; c = c.lerp(tgt, dn) if n < 0 else tgt
    spin = .8 + (1 - dn) * .5; D13.location = c; D13.rotation_euler = (BOX.matrix_world.to_3x3() @ Matrix.Rotation(spin, 3, "Z")).to_euler(); sq13 = 1 - .28 * ring(f, A_SLAM, .8, 3.5) if n >= 0 else 1.0; D13.scale = (1 + (1 - sq13) * .4, 1 + (1 - sq13) * .4, sq13)
    grip = c + up * (R13 + r13 * 1.0) + nn * .022; rest = world(ck, (-.185, -.17, .965)); hr = grip.lerp(rest, back) + V((0, -.03, .05)) * math.sin(math.pi * back)
    hl = Mb @ V((BW_ / 2 + .022, BD * .86, BH * .7))
    ck.pose(f, expr="happy" if n < -8 else "grin" if n < 34 else "smug", look=-1 if n > -6 else 0, armR=hr, armL=hl, lean=.05 + .07 * dn * (1 - back) - .04 * wind, squash=sq, head_yaw=lerp(-.05, -.22, ss((f - A_SLAM + 6) / 6)), head_tilt=.07 * sway * proud + .05 * back, head_nod=-.05 * proud + .10 * dn * (1 - back) - .05 * back, poles={"R": (-.35, .05, -.25), "L": (.4, .1, -.2)}); reach(f, ck, "L", hl); reach(f, ck, "R", hr) if n < 9 else None
    # shopper: dazzled, jumps at the plonk, then the fingers do not add up
    cnt = ss((f - A_COUNT + 4) / 8); look = ss((f - A_CAM + 4) / 6); jump = max(0, .07 * math.sin(math.pi * n / 9)) if 0 <= n < 9 else .022 * abs(math.sin(f * .30)) if n < -4 else 0
    sh.at(-.305, -.005, lerp(16, 6, look), .02 + jump); ex, lk = ("bs_drool", 1) if n < -3 else ("shock", 1) if n < 13 else ("bs_want", 1) if cnt < .3 else ("confused", 0) if look < .5 else ("bs_huh", 0)
    w1 = V((-.405, -.29, 1.00)); w2 = V((-.185, -.29, 1.00)); r0, l0 = Mb @ V((-BW_ / 2, BD * .80, BH + .018)), Mb @ V((-.20, BD, BH + .018)); beat = .012 * abs(math.sin((f - A_COUNT) * .52)) * cnt * (1 - look)
    aR, aL = r0.lerp(w1, cnt) + V((0, 0, beat)), l0.lerp(w2, cnt) + V((0, 0, .012 * cnt - beat))
    sh.pose(f, expr=ex, look=lk, nb=n > -4 and n < 14, armR=aR, armL=aL, lean=.10 * (1 - cnt) - .10 * math.exp(-max(0, n) / 8) * (n >= 0), head_yaw=lerp(.10, -.06, cnt), head_tilt=.04 * math.sin(f * .13) * (1 - cnt) + .15 * look, head_nod=.10 * (1 - cnt) * (n < 0) + .10 * cnt * (1 - look), poles={"R": (-.4, .1, -.3), "L": (.4, .1, -.3)})
    if cnt > .3: FG[0].put(sh.ch.hand_world("R"), key(f, ((A_COUNT, 0.), (A_COUNT + 5, 5.))), -1); FG[1].put(sh.ch.hand_world("L"), key(f, ((A_COUNT + 4, 0.), (A_CAM - 2, 4.), (A_CAM, 4.)), lambda u: u))
    else: [g.hide() for g in FG]
    for i, (o, v, T_, r) in enumerate(HOP):                                         # flying sprinkles come down on the donuts and the lid, and stay there
        p0 = Mb @ (LAND + V((v.x * .3, 0, .03))); u = max(0, min(1, n / T_)); land = V((p0.x + v.x, max(-1.0, p0.y - .34 + v.y), CT + .034))
        if n < 0: off(o); continue
        o.location = p0.lerp(land, u) + V((0, 0, 4 * v.z * u * (1 - u))); o.rotation_euler = (math.pi / 2 + r * u * (1 - u) * 4, r * 2 * u * (1 - u) * 4, r)
    for i, o in enumerate(RAYS):
        u = (n + .5) / 7; a = D2(20 + 28 * i); k = .045 * math.sin(math.pi * min(1, u + .15)) if 0 < u < 1 else 0; o.scale = (k * .55, k, k * 1.3); o.location = tgt + V((math.cos(a), -.35, math.sin(a) * .8)) * (.15 + .12 * eo(u, 3)); o.rotation_euler = (0, math.pi / 2 - a, 0)
    for i, o in enumerate(TWK):                                                     # glints on the icing
        d, x, y = DZ[(9, 7, 0, 3)[i]]; ph = ((f + 8 + 13 * i) % 46) / 16; k = .026 * math.sin(math.pi * ph) if ph < 1 else 0; o.scale = (k,) * 3; q = Mb @ V((x - .03, y + .02, .10)); o.location = q + (cam.location - q).normalized() * .12; o.rotation_euler = (0, ph * .8, 0)

# ================================================================ part B
def part_b(f):
    off(D13, *[h[0] for h in HOP], *RAYS, *TWK, STAND); [g.hide() for g in FG]
    BOX.location = (.90, -.58, CT + .003); BOX.rotation_euler = (0, 0, D2(-8)); LID.rotation_euler = (math.pi, 0, 0); LID.location = (0, 0, BH + .006); BOW.parent = BOX; BOW.location = (0, 0, BH + .018)
    for i, (d, x, y) in enumerate(DZ): d.location = (x, y, TH + Dr); d.scale = (1, 1, 1)
    t = f - B0; pop = f - B_POP; cop = f - B_COP; end = ss((f - B_HOLD) / 8); bite = f - B_BITE
    # clerk: beaming, then bumped aside
    m = ss((pop + 2) / 8); cx = lerp(.22, .60, m); cz = .055 + .10 * math.sin(math.pi * m); ck.at(cx, .06, lerp(-22, -20, m), cz); scare = m * (1 - ss((pop - 24) / 8))
    ex, lk = ("happy", 0) if f < B_GIFT else ("smug", 0) if pop < -2 else ("shock", -1) if pop < 24 else ("skeptical", -1) if cop < 6 else ("smug", -1) if bite < 4 else ("neutral", -1)
    ck.pose(f, expr=ex, look=lk, head_yaw=-.12, head_tilt=.06 * math.sin(t * .14) * (1 - m) + .10 * scare, lean=-.12 * scare, armL=V((cx + .035, -.20, .86)).lerp(V((cx + .20, -.10, .62 + .10 * scare)), m), armR=V((cx - .035, -.20, .86)).lerp(V((cx - .15, -.17, .60)), m).lerp(V((cx - .055, -.20, .74)), ss((f - B_DIVE) / 6)))
    # the medieval baker: springs up, hops on the counter, begs on his knees, dives
    BX = .13; hopu = max(0, min(1, (f - B_KNEEL + 9) / 9)); kn = ss((f - B_KNEEL + 8) / 7); dv = f - B_DIVE; dive = max(0, min(1, dv / 9)); shake = math.sin((f - B_KNEEL) * .95) * ss((f - B_KNEEL - 3) / 4) * (1 - ss((dv + 6) / 3))
    KY, KZ = -.50, CT - .485                                                        # root while kneeling on the counter
    if pop < 0: bk.hide()
    else:
        if dv < 0:
            z0 = key(f, ((B_POP, -.95), (B_POP + 6, .22), (B_POP + 10, .04), (B_POP + 14, .075), (B_POP + 17, .055))); y = lerp(.07, KY, hopu); z = lerp(z0, KZ, hopu) + .20 * 4 * hopu * (1 - hopu); yaw = lerp(-6, -24, kn)
        else: y = key(f, ((B_DIVE, KY), (B_DIVE + 7, .08))); z = key(f, ((B_DIVE, KZ), (B_DIVE + 4, KZ + .16), (B_DIVE + 7, -.05), (B_DIVE + 10, -.90), (B_DIVE + 13, -.665)), lambda u: u); yaw = lerp(-24, -5, dive)
        fear = ss((dv - 10) / 3); bk.at(BX + .15 * dive + .006 * math.sin(f * 1.7) * fear * (1 - .6 * end), y, yaw, z); fold = kn * (1 - ss((dv - 5) / 3))
        st = V((.085, 0, 0)); kf = V((.105, .03, .47)); legs = [tuple(V((s * st.x, 0, 0)).lerp(V((s * kf.x, kf.y, kf.z)), fold)) for s in (1, -1)]
        push = key(f, ((B_PUSH - 5, 0.), (B_PUSH, 1.), (B_PUSH + 6, 1.), (B_PUSH + 12, 0.)))
        up_ = [V((s * .20, -.16, 1.00)) for s in (1, -1)]; cl = [V((s * .021, -.300, .865 + .018 * shake)) for s in (1, -1)]; g = ss((f - B_KNEEL + 3) / 5) * (1 - ss((dv + 6) / 4)); wv = .05 * math.sin(f * .9) * (1 - kn) * ss((pop - 5) / 5)
        aL, aR = up_[0].lerp(cl[0], g) + V((0, 0, wv)), up_[1].lerp(cl[1], g) + V((0, 0, -wv))
        ex, lk = ("grin", 0) if f < B_KNEEL - 9 else ("bs_beg", -1) if cop < 3 else ("shock", 1 if dv < -2 else 0)
        kw = dict(expr=ex, look=lk, nb=cop > 0 or pop < 12, legs=legs, head_yaw=lerp(0, -.08, kn) if cop < 3 else -.05, head_tilt=.10 * g + .03 * shake, head_nod=-.02 + .05 * shake * g, lean=lerp(.02, .13, g) + .12 * push, squash=1 + .06 * math.exp(-max(0, pop - 5) / 4) * math.cos(pop * .8), poles={"L": (.4, .05, -.3), "R": (-.4, .05, -.3)})
        bk.pose(f, armL=tuple(aL), armR=tuple(aR), **kw)
        if push > .01: w_ = bk.ch.hand_world("L").lerp(PD(f) + V((.092, .035, .01)), push); g *= 1 - push; bk.pose(f, armL=w_, armR=tuple(aR), **kw); reach(f, bk, "L", w_, "push") if push > .9 else None
        if g > .6: [FG[i].put(bk.ch.hand_world(q), 5 * (g - .6) / .4, 1, .075, .16) for i, q in enumerate("RL")]     # praying hands
    D14.location = PD(f); D14.rotation_euler = (.12, 0, .6); PED.location = PD(f) - V((0, 0, PH + .043))
    pose_puffs(PUFF, (BX, .30, .72), .46, (pop + 2) / 18, .10)
    # bailiff behind the window
    bl.at(-.52, YB + .42, 10, key(f, ((B_COP - 11, -.30), (B_COP - 2, .16), (B_COP + 5, .16), (B_COP + 12, .60)))) ; bl.pose(f, expr="skeptical" if cop < 26 else "angry", look=1 if cop < 24 else 0, head_yaw=.10 + .10 * math.sin(cop * .13) * (1 - end), head_nod=.12)
    if cop < -12: bl.hide()
    # shopper with number thirteen
    lean = .13 * ss((pop - 1) / 4) * (1 - ss((pop - 22) / 10)); sx, sy = -.36, -1.15; sh.at(sx, sy, lerp(18, 0, ss((bite + 12) / 8)) + 10 * m * (1 - ss((bite + 12) / 8)), max(0, .055 * math.sin(math.pi * ((f - B_GLEE) % 9) / 9)) if 0 <= f - B_GLEE < 18 else 0)
    hug = 1 - ss((bite + 9) / 7); up1 = ss((bite + 9) / 7) * (1 - ss((f - B_SHRUG + 5) / 6)); shr = ss((f - B_SHRUG + 5) / 6); love = 1 - ss((pop + 1) / 3); w1 = math.sin(t * .15) * love
    mouth = world(sh, (.02, -.30, 1.055)); cH = world(sh, (.03 + .012 * w1, -.235, .800 + .012 * abs(w1))); cS = world(sh, (.115, -.245, .790)); c = cH * hug + (mouth + V((0, 0, -R13 - .012))) * up1 + cS * shr; c = c if hug + up1 + shr > .99 else c / (hug + up1 + shr)
    c.y -= .02 * math.sin(math.pi * min(1, max(0, (bite + 9) / 7)))
    d_ = D13 if bite < 1 else D13B; off(D13B if bite < 1 else D13); tilt = V((0, -1, .22)).lerp(V((.10, -1, .15)), shr).normalized(); x_ = V((0, 0, 1)).cross(tilt).normalized(); d_.location = c; d_.rotation_euler = Matrix((x_, tilt.cross(x_), tilt)).transposed().to_euler(); d_.rotation_euler = (d_.rotation_euler.to_matrix() @ Matrix.Rotation(-.55 * shr, 3, "Z")).to_euler(); d_.scale = (1,) * 3
    RR = R13 + r13; hA = c + V((-RR * .80, .012, -RR * .62)); hB = c + V((RR * .80, .012, -RR * .62)); hBs = c + V((RR * .62, -.004, -RR * .80)); rest = world(sh, (-.250, -.20, .95))
    aR = hA.lerp(rest, shr); aL = hB.lerp(hBs, shr); rise = .030 * shr * (1 - .5 * end)
    ex, lk = ("bs_want", 1) if pop < 0 else ("shock", 1) if pop < 26 else ("skeptical", 1) if cop < 0 else ("shock", 1) if cop < 8 else ("bs_huh", 1) if bite < -6 else ("bs_gape", 0) if bite < 0 else ("pained", 0) if bite < 3 else (("bs_chewa", "bs_chewb")[(bite // 4) % 2], 0) if f < B_HOLD else ("bs_chewa", 0)
    sh.pose(f, expr=ex, look=lk, nb=pop > -3 and pop < 26 or bite > -8 and bite < 4, breathe=True, armR=aR, armL=aL, lean=.04 - lean + .08 * up1 * (abs(bite) < 4), bob=rise + .004 * math.sin(f * .075), head_yaw=.10 * hug, head_tilt=(.10 + .05 * w1) * love - .06 * m * hug + .16 * shr, head_nod=.06 * love + .06 * up1, poles={"R": (-.4, .1, -.3), "L": (.4, .1, -.3)}); reach(f, sh, "R", aR); reach(f, sh, "L", aL)
def PD(f): return V((.165, -.74, CT + PH + .043)).lerp(V((-.020, -.80, CT + PH + .043)), key(f, ((B_PUSH, 0.), (B_PUSH + 6, 1.))))

def anim(f):
    fa = lambda: V((0, -.42, .9)); fb = lambda: V((-.1, -.55, 1.0))
    cams(f, [(A0, 0, A1, (.02, -3.72, 1.72), (-.010, 0, .850), 32, (.05, -3.56, 1.68), (-.008, 0, .870), 32, -.5, 3.2, fa, .15),
             (B0, 0, B_POP, (-.22, -4.75, 1.42), (-.14, 0, .84), 32, (-.18, -4.62, 1.40), (-.14, 0, .86), 32, 1.0, 3.2, fb, .1),
             (B_POP - 11, 17, B1, (-.08, -5.45, 1.42), (.045, 0, 1.00), 32, (-.04, -5.32, 1.40), (.045, 0, 1.01), 32, 0.0, 3.4, fb, .1)])
    (part_a if f <= (A1 + B0) / 2 else part_b)(f)
if __name__ == "__main__": run(anim)
