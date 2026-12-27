# Small Ohio town of the 1830s, shared by scene_doctor and scene_stalls. The street runs along +y, houses left and right at |x| = 2.5, church at the end. Import after setting BLIGHT.
from mkit import *; from mkit import _em, _hull, _cyl
import mkit as _MK
def clap(n, c, d): return tn("cl_" + n, "#ffffff", tex=P.planks("kt_cl_" + n, c, d, 9, vertical=False, knots=False, nails=False, size=512))
WALLS = [clap("y", "#ffd05a", "#c88a2a"), clap("b", "#6fb8f0", "#3a78b8"), clap("r", "#f0705a", "#a83a34"), clap("g", "#7fd09a", "#3a8a5c"), clap("w", "#fff2d8", "#c0a890"), clap("p", "#f79ac0", "#b8587e"), clap("v", "#a890f0", "#6450b0")]
SHING = [tn("shg%d" % i, "#ffffff", tex=P.tiles("kt_sh%d" % i, a, b, 7, bond=.5, seed=9 + i)) for i, (a, b) in enumerate((("#8a5fa8", "#553872"), ("#c8604a", "#803430"), ("#4f7fb0", "#2f4f7c")))]
WTR = mk("twtr", "#fffaf0", shade=(.74, .70, .88)); DOORS = [mk("twd%d" % i, c, gloss=.2) for i, c in enumerate(("#2f8f7a", "#d8433a", "#3f5fc0", "#ffb52e"))]; BWALK = tn("bwalk", "#ffffff", tex=P.planks("kt_bw", "#d89a5c", "#8a5434", 7, vertical=True, knots=False, size=512))
def winpic(kind):
    def dr(d, S):
        w, h = S; gradient(d, S, *(("#3a5fb0", "#7ac0f0") if kind == 0 else ("#6a3f7a", "#ffb060"))); d.polygon([(w * .1, h), (w * .45, 0), (w * .62, 0), (w * .27, h)], fill="#a8dcff" if kind == 0 else "#ffd890")
        for s in (0, 1): d.polygon([(w * s, 0), (w * (.34 if s == 0 else .66), 0), (w * (.12 if s == 0 else .88), h * .75), (w * s, h * .75)], fill="#fff4e0")
    return tex(f"kt_win{kind}", (300, 420), dr)
def signpic(k):
    def dr(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=("#fff2d0", "#ffe0a0", "#d8f0ff", "#ffe4ec")[k]); I = "#3a2440"
        if k == 0: d.rounded_rectangle((w * .16, h * .34, w * .84, h * .74), 60, fill="#e09a4a", outline=I, width=11); [d.line((w * (.32 + .18 * i), h * .42, w * (.26 + .18 * i), h * .62), fill=I, width=9) for i in range(3)]
        if k == 1: d.polygon([(w * .36, h * .16), (w * .58, h * .16), (w * .58, h * .56), (w * .82, h * .68), (w * .82, h * .82), (w * .36, h * .82)], fill="#8a4a2a", outline=I); d.line([(w * .36, h * .16), (w * .58, h * .16), (w * .58, h * .56), (w * .82, h * .68), (w * .82, h * .82), (w * .36, h * .82), (w * .36, h * .16)], fill=I, width=11)
        if k == 2: d.arc((w * .27, h * .14, w * .73, h * .80), 130, 410, fill=I, width=70); d.arc((w * .29, h * .17, w * .71, h * .77), 132, 408, fill="#8a9ab8", width=48)
        if k == 3: d.ellipse((w * .22, h * .2, w * .62, h * .6), fill="#ff6a8a", outline=I, width=11); d.line((w * .6, h * .56, w * .82, h * .86), fill=I, width=16); d.line((w * .30, h * .30, w * .54, h * .50), fill="#fff0f4", width=12)
    return tex(f"kt_sign{k}", (420, 340), dr)
def capture(root, fn):
    a = set(bpy.data.objects); fn()
    for o in set(bpy.data.objects) - a:
        if o.parent is None and o is not root: o.parent = root
def slab(name, a, b, y0, y1, t, mat, par, uv=1.2, ol=.013):
    """sloping board between two (x, z) points, y0..y1 deep"""
    (xa, za), (xb, zb) = a, b; n = V((-(zb - za), 0, xb - xa)).normalized(); n = n if n.z > 0 else -n; bm = bmesh.new(); vs = [bm.verts.new((x + n.x * k, y, z + n.z * k)) for y in (y0, y1) for x, z, k in ((xa, za, 0), (xb, zb, 0), (xb, zb, t), (xa, za, t))]
    for q in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)): bm.faces.new([vs[i] for i in q])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline", smooth=False); T.uv_box(o, uv); o.parent = par; _hull(o, ol, taper=0); return o
def house(n, x, y, yaw, w, h, wall, roof, kind="gable", door=0, sign=None, awn=None, wk=0, dep=3.4):
    """front to local -y at y = 0"""
    r = _em(n); r.location = (x, y, 0); r.rotation_euler = (0, 0, D2(yaw)); g = w * .42 if kind == "gable" else 0; pts = [(-w / 2, -.1), (w / 2, -.1), (w / 2, h)] + ([(0, h + g)] if g else []) + [(-w / 2, h)]
    bm = bmesh.new(); a = [bm.verts.new((px, 0, z)) for px, z in pts]; b = [bm.verts.new((px, dep, z)) for px, z in pts]; bm.faces.new(a); bm.faces.new(b[::-1]); m = len(pts); [bm.faces.new((a[i], b[i], b[(i + 1) % m], a[(i + 1) % m])) for i in range(m)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n + "w", bm, wall, "noline", smooth=False); T.uv_box(o, 1.5); o.parent = r; _hull(o, .014, taper=0)
    if g:
        e = .22; k = g / (w / 2)
        for s in (-1, 1): slab(f"{n}r{s}", (s * (w / 2 + e), h - k * e + .02), (-s * .02, h + g + .02), -.26, dep + .1, .10, roof, r)
        ib(n + "ch", .34, .34, .95, (w * .26, dep * .45, h + g * .75), mk("twch", "#c8604a"), .01, .010, r); ib(n + "ch2", .42, .42, .09, (w * .26, dep * .45, h + g * .75 + .50), WTR, .01, .008, r)
    else:
        ib(n + "ff", w + .10, .16, .95, (0, -.04, h + .30), wall, .01, .012, r); T.uv_box(bpy.data.objects[n + "ff"], 1.5); ib(n + "cn", w + .30, .34, .13, (0, -.08, h + .82), WTR, .02, .010, r); ib(n + "cn2", w + .16, .22, .07, (0, -.06, h - .14), WTR, .01, .008, r); [ib(f"{n}bk{i}", .09, .16, .13, (-w / 2 + .18 + (w - .36) * i / 6, -.10, h + .70), WTR, .01, .006, r) for i in range(7)]
    for s in (-1, 1): ib(f"{n}cb{s}", .13, .10, h + .06, (s * (w / 2 - .03), -.02, h / 2 - .05), WTR, .01, .008, r)
    dx = (-.30 if door % 2 else .30) * w; ib(n + "d", .66, .07, 1.44, (dx, -.03, .82), DOORS[door % 4], .015, .009, r); ib(n + "d0", .86, .05, 1.60, (dx, -.012, .86), WTR, .01, .008, r); [ib(f"{n}dp{i}", .22, .025, .46, (dx - .15 + .30 * (i % 2), -.075, .52 + .62 * (i // 2)), DOORS[door % 4], .012, .006, r) for i in range(4)]; A(r, T.ell(n + "k", (.032,) * 3, (dx + .25, -.10, .78), GOLD, c="noline", seg=12, rings=8), .005); ib(n + "ds", .94, .34, .10, (dx, -.17, .06), WOODD, .01, .008, r)
    def wins():
        wx = -dx * .72; window(n + "W0", wx, 1.02, w * .36, .92, 0, winpic(wk), WTR, 1.0, 1, 1)
        if h > 2.5: [window(f"{n}W{i + 1}", q * w, 2.30, .56, .78, 0, winpic(wk), WTR, 1.0, 1, 1) for i, q in enumerate((-.27, .27))]
        if g and h <= 2.5: window(n + "Wg", 0, h + g * .32, .46, .56, 0, winpic(wk), WTR, 1.0, 1, 1)
    capture(r, wins)
    if h > 2.5: [ib(f"{n}sh{i}{s}", .20, .05, .86, (q * w + s * .47, -.03, 2.30), DOORS[(door + 1) % 4], .01, .007, r) for i, q in enumerate((-.27, .27)) for s in (-1, 1)]
    if awn: a = awn_mesh(n + "aw", w * .94, .80, .30, awn, n=8); a.location = (0, -.03, 1.98); a.parent = r
    if sign is not None: e = _em(n + "sg"); e.parent = r; e.location = (0, -.03, 2.32 if awn and h <= 2.5 else h + .28); ib(n + "sgb", .92, .07, .74, (0, -.09, 0), WOODK, .02, .010, e); picture(n + "sgp", signpic(sign), .80, .62, (0, -.135, 0), e)
    return r
def fir(n, x, y, h, c="#3aa05a"): A_ = [(-.0, 0, h * .34, h * .26), (-.10, .1, h * .55, h * .22), (.12, 0, h * .60, h * .21), (0, 0, h * .80, h * .17), (.18, .1, h * .40, h * .20), (-.2, 0, h * .40, h * .20)]; o = puffball(n, [(p[0] * h * .8, p[1], p[2], p[3]) for p in A_], TREEM[c], .022, .7, 18); o.location = (x, y, 0); ic(n + "t", .055 * h, h * .4, (x, y, h * .15), WOODD, None, .012)
TREEM = {c: T.toon("tw_tr" + c[1:], "#ffffff", tex=leafpaint("tw" + c[1:], c), shadow=(.48, .50, .78)) for c in ("#3aa05a", "#7cc048", "#ff9a3a")}
def barrel2(n, x, y, k=1., par=None): e = _em(n); e.location = (x, y, 0); e.parent = par; lth(n + "b", [(0, -.03), (.17, -.03), (.205, .12), (.215, .24), (.205, .36), (.175, .50), (.15, .50), (.15, .46), (0, .46)], WOODK, (0, 0, 0), .010, e, 28, False); [lth(f"{n}h{i}", [(q, z), (q + .012, z), (q + .012, z + .04), (q, z + .04)], IRONP, (0, 0, 0), .004, e, 28) for i, (q, z) in enumerate(((.196, .08), (.196, .36)))]; e.scale = (k,) * 3; return e
def hillpic(cols):
    def dr(d, S):
        w, h = S
        for i, (c, z, a) in enumerate(cols): d.polygon([(0, h)] + [(x * w / 60, h * (z + a * math.sin(x * .21 + i * 2) + a * .5 * math.sin(x * .47 + i))) for x in range(61)] + [(w, h)], fill=c)
    p = os.path.join(P.OUT, "kt_hill.png"); return p, dr
def town(mood="ohio", bunting=False, wk=0):
    """everything; the road is free for |x| < 1.85"""
    DR = "#e2ac74" if mood == "ohio" else "#d8946a"; o = T.box("rd", (5.2, 46, .1), (0, 13, -.05), tn("rd" + mood, "#ffffff", tex=P.asphalt("kt_dirt" + mood, DR)), c="noline"); T.uv_box(o, 2.6); o = T.box("gr", (90, 90, .1), (0, 30, -.10), tn("gr", "#ffffff", tex=P.asphalt("kt_grass", "#86c452")), c="noline"); T.uv_box(o, 4.)
    for s in (-1, 1):       # wheel tracks and a board walk
        for j in range(9): q = lathe(f"trk{s}{j}", [(0, 0), (1, 0), (1, .004), (0, .004)], mk("trk" + mood, "#c98f5c" if mood == "ohio" else "#bd7a58"), "noline", 30); q.location = (s * .62 + .08 * math.sin(j * 2.1 + s), -4 + 2.3 * j, .001); q.scale = (.10, 1.0, 1); q.visible_shadow = False
        o = box(f"bw{s}", .86, 25, .20, (s * 2.28, 8.2, .0), BWALK, 0); T.uv_box(o, 1.3); _hull(o, .012, taper=0)
    H = [(-1, -2.9, 3.0, 2.45, 2, 0, "ff", 1, 2, ("#3f8fe0", "#fff4dc")), (-1, .2, 3.0, 2.95, 0, 1, "gable", 0, None, None), (-1, 3.3, 3.0, 2.45, 3, 0, "ff", 1, 0, ("#ff5a4a", "#fff4dc")), (-1, 6.5, 3.2, 2.9, 5, 2, "gable", 2, None, None), (-1, 9.9, 3.2, 2.45, 1, 1, "ff", 3, 1, ("#ffb52e", "#fff4dc")), (-1, 13.3, 3.2, 2.4, 4, 0, "gable", 0, None, None),
         (1, -2.7, 3.0, 2.95, 4, 1, "gable", 3, None, None), (1, .4, 3.0, 2.45, 1, 0, "ff", 0, 3, ("#ff7aa8", "#fff4dc")), (1, 3.5, 3.0, 2.95, 6, 2, "gable", 1, None, None), (1, 6.7, 3.2, 2.45, 2, 0, "ff", 2, 1, ("#35b08a", "#fff4dc")), (1, 10.1, 3.2, 2.9, 3, 1, "gable", 0, None, None), (1, 13.5, 3.2, 2.45, 0, 2, "ff", 1, 0, ("#8a6af0", "#fff4dc"))]
    for i, (s, y, w, h, wl, rf, kd, dr, sg, aw) in enumerate(H): house(f"H{i}", s * 2.70, y, 90 if s < 0 else -90, w - .16, h, WALLS[wl], SHING[rf], "gable" if kd == "gable" else "flat", dr, sg, aw, wk)
    # church and far houses close the street
    cx, cy = .55, 21.; house("chu", cx, cy, 0, 3.6, 3.0, WALLS[4], SHING[0], "gable", 1, None, None, wk, 5.); ib("cht", 1.15, 1.15, 4.6, (cx, cy + .2, 3.4), WALLS[4], .02, .016); T.uv_box(bpy.data.objects["cht"], 1.5); ib("cht2", 1.36, 1.36, .16, (cx, cy + .2, 5.76), WTR, .02, .012)
    o = lathe("chs", [(0, 2.7), (.05, 2.6), (.92, 0), (0, 0)], SHING[2], "noline", 4); o.rotation_euler = (0, 0, 0); o.location = (cx, cy + .2, 5.84); T.uv_box(o, 1.); _hull(o, .018, taper=0); T.ell("chg", (.13,) * 3, (cx, cy + .2, 8.6), GOLD, c="noline", seg=14, rings=10); ic("chc", .34, .05, (cx, cy - .42, 4.7), WTR, X90, .012); ic("chc2", .26, .05, (cx, cy - .45, 4.7), mk("twcl", "#ffd86a"), X90, .008); [ir(f"chh{i}", (cx, cy - .50, 4.7), (cx + a, cy - .50, 4.7 + b), .022, INKT, 0) for i, (a, b) in enumerate(((.0, .20), (.13, .05)))]
    house("fa0", -3.7, 19.5, 20, 3.2, 2.45, WALLS[3], SHING[1], "gable", 2, None, None, wk); house("fa1", 4.9, 19.3, -20, 3.2, 2.45, WALLS[2], SHING[0], "gable", 0, None, None, wk)
    for i, (x, y, h, c) in enumerate(((-1.65, 17.4, 2.6, "#7cc048"), (3.2, 17.2, 2.9, "#3aa05a"), (-5.6, 23, 4.4, "#3aa05a"), (-1.9, 25, 4.8, "#3aa05a"), (4.0, 26, 5.2, "#7cc048"), (7.2, 22, 4.6, "#3aa05a"), (-8, 20, 4.6, "#7cc048"))): fir(f"tr{i}", x, y, h, c if mood == "ohio" else ("#ff9a3a" if i % 2 else c))
    for i, (x, y, r, z, c) in enumerate(((-14, 62, 17, -7, "#5fae5a"), (10, 66, 20, -9, "#4a9a68"), (30, 60, 16, -7, "#6fbe5a"), (-34, 60, 16, -6, "#4a9a68"), (-2, 80, 26, -9, "#6a9fc0"))): o = T.ell(f"hl{i}", (r, 6, r * .8), (x, y, z), mk("hl%d%s" % (i, mood), c if mood == "ohio" else ("#d88a5a", "#a86a80", "#e0a05a", "#a86a80", "#9a70a8")[i], shade=(.70, .68, .90)), c="noline", seg=48, rings=20); _hull(o, .05, taper=0)
    CM = mk("twcloud" + mood, "#ffffff" if mood == "ohio" else "#ffe4c8", shade=(.80, .84, 1.) if mood == "ohio" else (1., .72, .80))
    for i, (x, y, z, k) in enumerate(((-13, 70, 27, 4.6), (12, 72, 33, 5.4), (1, 75, 44, 5.), (26, 70, 22, 4.4), (-27, 72, 38, 5.))): o = puffball(f"cd{i}", [(0, 0, 0, 1), (1.0, 0, -.15, .72), (-1.05, 0, -.12, .75), (.45, 0, .45, .72), (-.45, 0, .38, .62), (1.7, 0, -.3, .45), (-1.75, 0, -.28, .48)], CM, .012, .6, 18); o.location = (x, y, z); o.scale = (k, k * .5, k * .8); o.visible_shadow = False
    # street things along the walks
    barrel2("ba0", -1.72, 1.55, 1.05); barrel2("ba1", 1.74, 2.10, 1.05); barrel2("ba2", 1.60, 5.2, 1.1); barrel2("ba3", -1.68, 4.9, 1.1); barrel2("ba4", 1.72, -1.2)
    for i, (x, y) in enumerate(((-1.72, 7.0), (1.72, 7.4))): [ir(f"hp{i}{k}", (x, y + k * 1.0, -.03), (x, y + k * 1.0, .72), .040, WOODD, .008) for k in (0, 1)]; ir(f"hpb{i}", (x, y - .15, .64), (x, y + 1.15, .64), .030, WOODK, .008)
    for i, (x, y) in enumerate(((-1.95, 2.7), (1.95, 4.3), (-1.95, 9.2), (1.95, 11.2))): ir(f"lp{i}", (x, y, 0), (x, y, 2.05), .036, NAVY, .009); lth(f"lpg{i}", [(0, 0), (.08, 0), (.13, .24), (0, .24)], T.flat("twlg", "#ffe08a", 1.1), (x, y, 2.06), .009, None, 6, False); lth(f"lpt{i}", [(0, .16), (.03, .13), (.17, 0), (0, 0)], NAVY, (x, y, 2.31), .008, None, 6, False)
    for i, (x, y, c) in enumerate(((-2.35, .55, "#ff5f7e"), (2.38, 3.2, "#ffd23f"), (-2.40, 6.9, "#ff8a2a"), (2.40, 9.9, "#ff5f7e"))): pot(f"tp{i}", (x, y, .10), 1.1, c, "#38b45e", 9, 4 + i)
    if bunting:
        cols = ("#ff4a4a", "#ffd23f", "#3f9ae8", "#fff4dc", "#35b56a")
        for j, (y, z) in enumerate(((3.0, 3.55), (8.2, 3.7), (13.0, 3.8))):
            fn = lambda u: V((lerp(-2.65, 2.65, u), y, z - .75 * 4 * u * (1 - u) * .8)); tubeobj(f"bn{j}", [fn(i / 24) for i in range(25)], .012, INKT, 0)
            for i in range(13):
                u = (i + .5) / 13; p = fn(u); bm = bmesh.new(); vs = [bm.verts.new((x, yy, zz)) for yy in (-.012, .012) for x, zz in ((-.15, 0), (.15, 0), (0, -.34))]; [bm.faces.new([vs[k] for k in q]) for q in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0))]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"bn{j}f{i}", bm, mk("bnt" + cols[(i + j) % 5][1:], cols[(i + j) % 5]), "noline", smooth=False); o.location = p; _hull(o, .010, taper=0)
