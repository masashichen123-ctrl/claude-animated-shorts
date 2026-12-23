# "Why are pencils yellow?" - the 1950s office test: yellow and green pencils are handed out, the green ones come back, both are the same inside.
# Thrown pencils are a rigid-body simulation baked to office_sim.json: after any change of the S2 timing or throws run  BAKE=1 python scene_office.py /tmp/x 0
import os; os.environ["BLIGHT"] = "interior"
from common import *; from common import _em, _hull, _add
import json
from mathutils import Quaternion as Q

# ================================================================ timing: everything hangs on these frames
F0 = 842                  # first frame of the range
HAND = 872                # "handed out": the clerk grabs the first pencil
YEL = 944                 # "half yellow"
GRN = 969                 # "half green"
BACK = 988                # cut: "sent the green ones back"
JUNK = 1055               # "junk"
BUT = 1069                # cut: "But they were ..."
SAME = 1094               # "exact same": the cut is through
END = 1126                # last frame

# ================================================================ small helpers
def key(f, ks, e=ss):
    """piecewise eased keys: ((frame, value...), ...)"""
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def show(o, on):
    for q in (o, *o.children_recursive): q.hide_render = not on
def grip(act, name, f, s, w):
    d = (act.ch.hand_world(s) - w).length
    if d > 0.015: print(f"REACH {f} {name}{s} {d:.3f}", flush=True)
def joined(name, root):
    """one mesh out of a prop and its outline hulls, so that many copies are cheap"""
    bpy.context.view_layer.update(); bm = bmesh.new(); mats = []; inv = root.matrix_world.inverted()
    for o in root.children_recursive:
        if o.type != "MESH": continue
        me = o.data.copy(); me.transform(inv @ o.matrix_world); mi = [mats.index(m) if m in mats else (mats.append(m) or len(mats) - 1) for m in me.materials]
        n = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
        for fc in bm.faces[n:]: fc.material_index = mi[fc.material_index]
        bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    for o in list(root.children_recursive) + [root]: bpy.data.objects.remove(o)
    return me
def inst(name, me, loc=(0, 0, 0), rot=None, c="noline"):
    o = bpy.data.objects.new(name, me); T.link(o, c); o.rotation_mode = "QUATERNION"; o.location = loc
    if rot is not None: o.rotation_quaternion = rot
    return o
YC, GC = "#ffc928", "#25b24a"; PL, PR = 0.50, 0.028
YM = joined("pcY", pencil("pcy_", YC, PL, PR, "eraser", ol=0.007)); GM = joined("pcG", pencil("pcg_", GC, PL, PR, "eraser", ol=0.007))
def aimq(d, roll=0.0): return V((0, 1, 0)).rotation_difference(V(d).normalized()) @ Q((0, 1, 0), roll)
def put(o, c, d, roll=0.0): o.location = c; o.rotation_quaternion = aimq(d, roll)
def on(o, g, toward, out=0.030):
    """world point of a hand on pencil o at local height g, on the side facing `toward`"""
    ax = o.rotation_quaternion @ V((0, 1, 0)); p = V(o.location) + ax * g; q = V(toward) - p; q -= ax * q.dot(ax); return p + q.normalized() * out

import common
OFF_ = {1: 11, 2: 40, 3: 63, 4: 5, 5: 29, 6: 52}
common.blink = lambda f, seed, off=False: 0 if off else int((f + OFF_[seed]) % 74 in (0, 1, 2))    # nobody blinks in step
def sunny():
    """bright view through the office windows: sky, clouds, a few town roofs"""
    from PIL import Image, ImageDraw
    fn = os.path.join(P.OUT, "of_view.png")
    if not os.path.exists(fn):
        im = Image.new("RGB", (400, 470)); d = ImageDraw.Draw(im)
        for y in range(470): u = y / 470; d.line((0, y, 400, y), fill=tuple(int(a + (b - a) * u) for a, b in zip((70, 160, 240), (205, 236, 252))))
        for x, y, k in ((90, 210, 1.0), (300, 260, 1.2)):
            for a, b, q in ((-45, 6, 24), (-15, -10, 34), (22, -4, 30), (50, 8, 20)): d.ellipse((x + k * (a - q), y + k * (b - q * .7), x + k * (a + q), y + k * (b + q * .7)), fill=(255, 253, 246))
        for x, w, h, c in ((0, 90, 120, (233, 140, 96)), (90, 70, 170, (196, 92, 78)), (160, 100, 105, (240, 190, 120)), (260, 60, 150, (150, 120, 178)), (320, 80, 115, (226, 120, 90))):
            d.rectangle((x, 470 - h, x + w, 470), fill=c, outline=(40, 26, 46), width=3)
            for i in range(2):
                for j in range(3): d.rectangle((x + w * (.2 + .4 * i), 482 - h + 34 * j, x + w * (.4 + .4 * i), 500 - h + 34 * j), fill=(255, 238, 190))
        for q in (0, 1): d.polygon([(40 + 190 * q, 470), (150 + 190 * q, 470), (260 + 190 * q, 0), (150 + 190 * q, 0)], fill=None)
        d.rectangle((196, 0, 204, 470), fill=(246, 234, 210), outline=(40, 26, 46)); d.rectangle((0, 226, 400, 235), fill=(246, 234, 210), outline=(40, 26, 46))
        im.save(fn + f".{os.getpid()}.png"); os.replace(fn + f".{os.getpid()}.png", fn)
    return fn
VIEW = emit_tex("of_view", sunny(), 1.0)
# ================================================================ set (camera looks toward +y)
BW, SX = 4.3, 2.95                                                                  # back wall y, side walls x
WALL = T.toon("of_wall", "#ffffff", tex=P.plaster("of_wall", "#74b6dc", seed=61, patches=0, cracks=1))
WAIN = T.toon("of_wain", "#ffffff", tex=P.planks("of_wain", "#c9713f", "#6b321c", 7, size=512, knots=False, nails=False))
FLOOR = T.toon("of_floor", "#ffffff", tex=P.tiles("of_floor", "#f0dcb8", "#a07f66", 6, seed=62, cracks=0.05, stains=5, jit=5))
DESK = T.toon("of_desk", "#ffffff", tex=P.planks("of_desk", "#d9853f", "#7a3f1c", 5, size=512, vertical=False, nails=False)); DESK2 = T.toon("of_desk2", "#ffffff", tex=P.planks("of_desk2", "#b9602f", "#5f2c16", 5, size=512, vertical=False, nails=False))
CAB = [T.toon("of_cab0", "#5b7fa6", gloss=0.3), T.toon("of_cab1", "#e0704a", gloss=0.3)]; CARD = T.toon("of_card", "#ffffff", tex=P.plaster("of_card", "#d8a56a", seed=63, patches=0, cracks=0))
CREAM = trim_mat("#f6ead2")
def typewriter(name, x, y, z, yaw=0.0, col="#2f8f9a"):
    r = grp_root(name, x, y, W, yaw); m = T.toon("tw" + col[1:], col, gloss=0.4); b = MB(); b.box((0.30, 0.26, 0.07), (0, 0, 0.035)); b.box((0.28, 0.13, 0.08), (0, -0.05, 0.11)); ps = [b.obj(name + "b", m, W)]
    k = MB()
    for j in range(3):
        for i in range(7): k.box((0.024, 0.024, 0.03), (-0.105 + 0.035 * i, 0.105 - 0.035 * j, 0.075))
    ps += [k.obj(name + "k", M["trim"], "noline"), T.cyl(name + "r", 0.032, 0.36, (0, -0.06, 0.175), M["dark"], seg=16, rot=(0, D2(90), 0)), T.box(name + "p", (0.20, 0.006, 0.20), (0, -0.075, 0.27), M["trim"], rot=(0.15, 0, 0))]
    for p in ps: p.parent = r
    r.location.z = z
def phone(name, x, y, z, col="#d8323a"):
    r = grp_root(name, x, y, W, 0.3); m = T.toon("ph" + col[1:], col, gloss=0.5)
    ps = [T.cyl(name + "b", 0.085, 0.07, (0, 0, 0.035), m, seg=20, r2=0.055), T.cyl(name + "d", 0.045, 0.02, (0, -0.045, 0.06), M["trim"], seg=18, rot=(D2(50), 0, 0)), rod(name + "h", (-0.09, 0, 0.105), (0.09, 0, 0.105), 0.016, m)]
    for s in (-1, 1): ps.append(T.ell(f"{name}e{s}", (0.03, 0.03, 0.026), (s * 0.09, 0, 0.095), m, seg=14, rings=8))
    for p in ps: p.parent = r
    r.location.z = z
def desk_lamp(name, x, y, z, col="#e2574a", s=1):
    m = T.toon("dl" + col[1:], col, gloss=0.4); T.cyl(name + "b", 0.07, 0.025, (x, y, z + 0.0125), m, seg=20); rod(name + "a", (x, y, z + 0.02), (x + 0.06 * s, y, z + 0.27), 0.010, M["dark"])
    T.cyl(name + "s", 0.095, 0.10, (x + 0.02 * s, y, z + 0.30), m, seg=20, r2=0.035); T.ell(name + "g", (0.04, 0.04, 0.03), (x + 0.02 * s, y, z + 0.245), M["lampg"], c="noline", seg=12, rings=8)
DZ = 0.56
def desk(i, x, y, m, w=1.15, tw=True, lampc="#e2574a", twc="#2f8f9a"):
    """office desk seen from the visitor's side: panel in front, drawers' backs, legs"""
    b = MB(); b.box((w, 0.62, 0.05), (x, y, DZ - 0.025)); b.box((w - 0.10, 0.03, 0.36), (x, y - 0.22, DZ - 0.23))
    for s in (-1, 1): b.box((0.06, 0.52, DZ - 0.05), (x + s * (w / 2 - 0.05), y, (DZ - 0.05) / 2))
    b.box((w - 0.3, 0.02, 0.24), (x, y - 0.245, DZ - 0.23)); b.obj(f"dk{i}", m, W, 0.9)
    if tw: typewriter(f"tw{i}", x - 0.30, y + 0.02, DZ, 0.0, twc)
    desk_lamp(f"dlm{i}", x + 0.48 * (1 if i % 2 else -1), y - 0.12, DZ, lampc, -1 if i % 2 else 1)
    pp = MB()
    for q in range(5): pp.box((0.17, 0.22, 0.012), (x + 0.26 + 0.006 * (q % 3), y - 0.12 + 0.005 * (q % 2), DZ + 0.007 + 0.013 * q))
    pp.obj(f"pp{i}", M["trim"], W)
def cabinet(i, x, y, h, col, yaw=0.0, n=4):
    r = grp_root(f"cb{i}", x, y, W, yaw); b = MB(); b.box((0.50, 0.55, h), (0, 0, h / 2)); d, k = MB(), MB(); dh = (h - 0.08) / n
    for j in range(n): z = 0.05 + dh * (j + 0.5); d.box((0.44, 0.03, dh - 0.04), (0, -0.285, z)); k.box((0.14, 0.03, 0.025), (0, -0.31, z)); k.box((0.10, 0.012, 0.05), (0, -0.303, z + 0.07))
    for p in (b.obj(f"cbb{i}", CAB[col], W), d.obj(f"cbd{i}", CAB[col], W), k.obj(f"cbk{i}", M["trim"], W)): p.parent = r
def binders(name, x0, y, z, n, seed, c=W):
    rr = random.Random(seed); C_ = ("#d8453a", "#2f6fb0", "#f0e2c4", "#e8893a", "#7a4fae"); x = x0
    for i in range(n): w = rr.uniform(0.05, 0.09); h = rr.uniform(0.20, 0.27); T.box(f"{name}{i}", (w - 0.006, 0.18, h), (x + w / 2, y, z + h / 2), tc(C_[rr.randrange(5)]), c=c); x += w
FAN = None
def office():
    global FAN
    g = T.box("floor", (2 * SX, 11, 0.1), (0, 0.0, -0.05), FLOOR, c="noline"); T.uv_box(g, 2.4)
    H = 3.25
    w = T.box("bw", (2 * SX, 0.2, H), (0, BW + 0.1, H / 2), WALL); T.uv_box(w, 2.4); wn = MB(); tr = MB()
    wn.box((2 * SX, 0.05, 0.95), (0, BW - 0.025, 0.475)); tr.box((2 * SX, 0.09, 0.08), (0, BW - 0.045, 0.98)); tr.box((2 * SX, 0.08, 0.14), (0, BW - 0.05, 0.07)); tr.box((2 * SX, 0.12, 0.14), (0, BW - 0.06, H - 0.08))
    for s in (-1, 1):
        o = T.box(f"sw{s}", (0.2, 9, H), (s * (SX + 0.1), 0.0, H / 2), WALL); T.uv_box(o, 2.4); o.visible_shadow = False
        q = MB(); q.box((0.05, 9, 0.95), (s * (SX - 0.025), 0, 0.475)); o = q.obj(f"swn{s}", WAIN, W, 1.2); o.visible_shadow = False
        q = MB(); q.box((0.09, 9, 0.08), (s * (SX - 0.045), 0, 0.98)); q.box((0.12, 9, 0.14), (s * (SX - 0.06), 0, H - 0.08)); o = q.obj(f"swt{s}", CREAM, W); o.visible_shadow = False
    wn.obj("wain", WAIN, W, 1.2)
    ce = T.box("ceil", (2 * SX, 9, 0.1), (0, 0, H + 0.05), T.toon("of_ceil", "#f7e6c8", grad=0.3)); ce.visible_shadow = False
    bm_ = MB()
    for y in (3.2, 1.6, 0.0, -1.6): bm_.box((2 * SX, 0.20, 0.16), (0, y, H - 0.08))
    o = bm_.obj("beams", DESK2, W, 1.0); o.visible_shadow = False
    # windows with half-drawn blinds
    fr, gl, bl = MB(), MB(), MB()
    for x in (-1.25, 1.25):
        window3d(fr, gl, x, BW, 1.98, 1.15, 1.35, 1, hood=False, ft=0.09)
        for q in range(8): bl.box((1.13, 0.05, 0.035), (x, BW - 0.075, 2.60 - 0.062 * q))
    fr.obj("wf", CREAM, W); gl.obj("wg", VIEW, W, "plane"); bl.obj("wbl", tc("#f3c98a"), "noline"); tr.obj("trm", CREAM, W)
    T.cyl("clk", 0.27, 0.07, (0, BW - 0.04, 2.55), M["dark"], seg=32, rot=(D2(90), 0, 0)); T.cyl("clkf", 0.225, 0.03, (0, BW - 0.085, 2.55), T.flat("clkfm", "#fffbee"), seg=32, rot=(D2(90), 0, 0))
    for a, l, w_ in ((-50, 0.13, 0.026), (62, 0.185, 0.018)): rod(f"ch{a}", (0, BW - 0.107, 2.55), (l * math.sin(D2(a)), BW - 0.107, 2.55 + l * math.cos(D2(a))), w_ / 2, M["dark"], c="noline")
    # charts on the wall between the windows
    T.box("chart", (0.80, 0.03, 0.62), (0, BW - 0.03, 1.70), CREAM); ch = MB(); ch2 = MB()
    for i, h in enumerate((0.12, 0.2, 0.17, 0.28, 0.36)): ch.box((0.08, 0.012, h), (-0.27 + 0.13 * i, BW - 0.05, 1.47 + h / 2))
    ch2.box((0.70, 0.012, 0.014), (0, BW - 0.05, 1.465)); ch2.box((0.014, 0.012, 0.44), (-0.34, BW - 0.05, 1.68)); ch.obj("chart_b", tc("#e2574a"), "noline"); ch2.obj("chart_a", M["dark"], "noline")
    # filing cabinets, binders, coat stand, water cooler, plants
    for i, (x, h, c) in enumerate(((-2.62, 1.45, 0), (-2.09, 1.45, 1), (0.30, 1.10, 0), (-0.24, 1.10, 1), (2.12, 1.45, 0), (2.65, 1.45, 0))): cabinet(i, x, BW - 0.34, h, c, n=4 if h > 1.2 else 3)
    cabinet(8, SX - 0.34, 2.9, 1.45, 1, D2(-90)); cabinet(9, SX - 0.34, 2.36, 1.45, 0, D2(-90)); binders("bi", -2.8, BW - 0.34, 1.45, 8, 3); binders("bj", 1.95, BW - 0.34, 1.45, 9, 5); binders("bk", 0.10, BW - 0.34, 1.10, 6, 7)
    T.ell("globe_", (0.13, 0.13, 0.13), (-0.27, BW - 0.34, 1.28), tc("#3f86c4"), seg=20, rings=12); T.cyl("globe_b", 0.07, 0.05, (-0.27, BW - 0.34, 1.125), M["bench"], seg=16)
    cx, cy = -2.42, 1.35                                                            # water cooler
    T.box("wc_b", (0.36, 0.36, 0.88), (cx, cy, 0.44), M["trim"]); T.cyl("wc_t", 0.17, 0.46, (cx, cy, 1.20), T.toon("wc_w", "#5fc0ee", gloss=0.7), seg=24); T.cyl("wc_n", 0.17, 0.10, (cx, cy, 0.92), T.toon("wc_w", "#5fc0ee"), seg=24, r2=0.17); T.ell("wc_c", (0.17, 0.17, 0.08), (cx, cy, 1.43), T.toon("wc_w", "#5fc0ee"), seg=24, rings=10)
    T.box("wc_tap", (0.05, 0.07, 0.06), (cx, cy - 0.21, 0.74), M["red"]); T.box("wc_tr", (0.22, 0.10, 0.03), (cx, cy - 0.22, 0.58), M["metal"])
    hx, hy = -2.35, 2.45; rod("hs", (hx, hy, 0), (hx, hy, 1.75), 0.03, M["bench"]); T.cyl("hsb", 0.20, 0.05, (hx, hy, 0.025), M["bench"], seg=20)
    for i in range(4):
        a = i * 1.571 + 0.5; e = (hx + 0.17 * math.cos(a), hy + 0.17 * math.sin(a), 1.72); rod(f"hsp{i}", (hx, hy, 1.60), e, 0.014, M["bench"])
        if i in (2, 3): T.cyl(f"hsh{i}", 0.17, 0.02, (e[0], e[1], 1.74), tc(("#8a5a3a", "#4a4f66")[i % 2]), seg=24); T.cyl(f"hsc{i}", 0.10, 0.11, (e[0], e[1], 1.80), tc(("#8a5a3a", "#4a4f66")[i % 2]), seg=24, r2=0.085)
    blob("coat", (0.15, 0.10, 0.36), (hx + 0.12, hy - 0.10, 1.22), tc("#b8433a"), W, 9, seg=16, rings=12)
    planter("plA", 2.45, 1.45, r=0.24, h=0.42); planter("plB", -1.55, BW - 0.45, r=0.22, h=0.42, flowers="#ff8a6a")
    # desks: two rows
    desk(0, -1.05, 1.72, DESK, twc="#d8743a", lampc="#e2574a"); desk(1, 1.05, 1.72, DESK2, twc="#5a4fa0", lampc="#3f7fc8"); desk(2, -1.15, 3.05, DESK2, twc="#2f7f9a", lampc="#f0893a"); desk(3, 1.15, 3.05, DESK, twc="#b8433a", lampc="#d8453a")
    phone("ph0", -0.62, 1.55, DZ); phone("ph1", 0.68, 1.55, DZ, "#2b2b38"); phone("ph3", 0.78, 2.88, DZ)
    for i, (x, y) in enumerate(((-1.05, 2.22), (1.05, 2.22), (-1.15, 3.55), (1.15, 3.55))):         # chairs
        T.box(f"cs{i}", (0.40, 0.36, 0.06), (x, y, 0.37), tc("#8a4f9a")); T.box(f"cbk_{i}", (0.42, 0.05, 0.34), (x, y + 0.21, 0.62), tc("#8a4f9a")); rod(f"cl{i}", (x, y, 0.0), (x, y, 0.34), 0.035, M["dark"]); T.cyl(f"cf{i}", 0.19, 0.04, (x, y, 0.02), M["dark"], seg=16)
    # ceiling fan and lamps
    FAN = _em("fan"); FAN.location = (0.0, 0.9, 2.62); hub = T.cyl("fan_h", 0.13, 0.13, (0, 0, 0), tc("#b07a3a"), seg=20); hub.parent = FAN; rod("fan_r", (0, 0.9, 2.68), (0, 0.9, H), 0.022, M["dark"])
    for i in range(4):
        e = _em(f"fan{i}"); e.parent = FAN; e.rotation_euler = (0, 0, i * math.pi / 2); b = T.box(f"fanb{i}", (0.72, 0.17, 0.02), (0.50, 0, -0.01), DESK, rot=(0.16, 0, 0)); b.parent = e
    for i, (x, y) in enumerate(((-1.45, 1.5), (1.45, 1.5), (-1.3, 3.0), (1.3, 3.0))):
        rod(f"lr{i}", (x, y, 2.66), (x, y, H), 0.012, M["dark"]); T.cyl(f"ls{i}", 0.26, 0.15, (x, y, 2.60), tc("#e2574a"), seg=24, r2=0.07); T.ell(f"lg{i}", (0.10, 0.10, 0.07), (x, y, 2.52), M["lampg"], seg=16, rings=8)
    for o in bpy.data.objects:
        if o.name.startswith(("fan", "ls", "lr", "lg")): o.visible_shadow = False
    T.cyl("rug", 1.55, 0.004, (0, -0.25, 0.003), tc("#b8433f"), seg=48, c="noline"); T.cyl("rug2", 1.42, 0.004, (0, -0.25, 0.006), tc("#f3d9a8"), seg=48, c="noline"); T.cyl("rug3", 1.34, 0.004, (0, -0.25, 0.009), tc("#3f6fa8"), seg=48, c="noline")
def foreground():
    m = T.toon("of_bin", "#4a6a8f", gloss=0.3); lathe("bin", [(0, 0), (0.15, 0), (0.20, 0.36), (0.215, 0.36), (0.215, 0.385), (0.185, 0.385), (0.14, 0.03)], m, W, 28).location = (-0.98, -1.42, 0)
    for i, (x, y, z, k) in enumerate(((-1.03, -1.42, 0.36, 0.085), (-0.90, -1.45, 0.37, 0.08), (-0.97, -1.34, 0.41, 0.075), (-0.62, -1.62, 0.055, 0.06), (-0.80, -1.80, 0.055, 0.06))): blob(f"crum{i}", (k, k, k), (x, y, z), M["trim"], W, 70 + i, seg=9, rings=6)
    for i, (x, y, z, w, h, yw, c) in enumerate(((1.00, -1.42, 0, 0.56, 0.32, 0.18, YC), (0.98, -1.40, 0.32, 0.46, 0.26, -0.12, GC))):
        g = grp_root(f"ct{i}", x, y, W, yw); a = T.box(f"ct{i}a", (w, 0.42, h), (0, 0, h / 2), CARD); q = T.box(f"ct{i}b", (0.09, 0.426, h + 0.004), (0, 0, h / 2), tc("#f3dcae")); l = T.box(f"ct{i}c", (w * 0.62, 0.01, h * 0.40), (0, -0.216, h * 0.5), tc(c))
        for o in (a, q, l): o.parent = g
        g.location.z = z
office(); foreground()

def open_box(name, x, y, z, w, d, h, mat, band=None, t=0.018, sign=None):
    """open crate; root = grp so that it can be hidden per shot"""
    r = grp_root(name, x, y, W, 0.0); r.location.z = z; b = MB()
    b.box((w, d, t), (0, 0, t / 2)); b.box((w, t, h), (0, -d / 2 + t / 2, h / 2)); b.box((w, t, h), (0, d / 2 - t / 2, h / 2))
    for s in (-1, 1): b.box((t, d - 2 * t, h), (s * (w / 2 - t / 2), 0, h / 2))
    p = [b.obj(name + "_b", mat, W, 0.7)]
    if band: q = MB(); q.box((w + 0.006, 0.006, h * 0.42), (0, -d / 2 - 0.001, h * 0.48)); p.append(q.obj(name + "_l", tc(band), W))
    if sign: o = T.box(name + "_s", (w * 0.86, 0.008, h * 0.46), (0, -d / 2 - 0.004, h * 0.50), sign); uvplane(o); p.append(o)
    for o in p: o.parent = r
    return r
# --- shot 1: hand-out table with the two full boxes
TZ1 = 0.44; BXW, BXD, BXH = 0.36, 0.30, 0.24; TY = -0.36
tb = MB(); tb.box((0.92, 0.42, 0.045), (0, TY, TZ1 - 0.0225)); tb.box((0.84, 0.03, 0.10), (0, TY - 0.17, TZ1 - 0.095)); tb.box((0.84, 0.03, 0.10), (0, TY + 0.17, TZ1 - 0.095))
for sx in (-0.41, 0.41):
    for sy in (-0.16, 0.16): tb.box((0.055, 0.055, TZ1 - 0.045), (sx, TY + sy, (TZ1 - 0.045) / 2))
TABLE = tb.obj("table1", DESK, W, 0.8); SET1 = [TABLE]; PB = {}
for nm, bx, me, col in (("Y", -0.225, YM, YC), ("G", 0.225, GM, GC)):
    SET1.append(open_box("box" + nm, bx, TY, TZ1, BXW, BXD, BXH, CARD, col)); rr = random.Random(5); PB[nm] = {}
    for j in range(4):
        for i in range(5):
            x = bx + (i - 2) * 0.066; y = TY + (j - 1.5) * 0.066; lean = V((0.05 * (i - 2) + rr.uniform(-.03, .03), 0.05 * (j - 1.5) + rr.uniform(-.03, .03), 1)).normalized()
            o = inst(f"p{nm}{i}{j}", me); put(o, V((x, y, TZ1 + 0.022 + PL / 2 + rr.uniform(0, 0.03))) - V((lean.x, lean.y, 0)) * 0.02, lean, rr.uniform(0, 1)); PB[nm][(i, j)] = o; SET1.append(o)
# --- shot 2: RETURNS box on a low crate
RX2, RY2 = -0.06, -0.42; RZ2 = 0.24; RW2, RD2, RH2 = 0.66, 0.50, 0.34
ck = MB(); ck.box((0.80, 0.60, RZ2), (RX2, RY2, RZ2 / 2)); CRATE = ck.obj("rcrate", T.toon("of_cr", "#ffffff", tex=P.planks("of_cr", "#c98a4a", "#5e3719", 3, vertical=False, size=256)), W, "plane")
RSIGN = emit_tex("of_sign", P.sign("of_returns", "RETURNS", bg="#c8323a", fg="#fff3dc", size=(768, 256)), 1.0)
SET2 = [CRATE, open_box("rbox", RX2, RY2, RZ2, RW2, RD2, RH2, CARD, sign=RSIGN)]
# --- shot 3: table with the big sliced pencils
TZ3 = 0.50
tb = MB(); tb.box((1.70, 0.90, 0.06), (0, -0.40, TZ3 - 0.03)); tb.box((1.6, 0.04, 0.14), (0, -0.80, TZ3 - 0.13))
for sx in (-0.78, 0.78):
    for sy in (-0.78, -0.02): tb.box((0.08, 0.08, TZ3 - 0.06), (sx, sy, (TZ3 - 0.06) / 2))
SET3 = [tb.obj("table3", DESK, W, 0.9)]
for o in (lathe("mug", [(0, 0), (0.052, 0), (0.056, 0.11), (0.046, 0.11), (0.044, 0.09), (0, 0.09)], T.toon("of_mug", "#e2574a", gloss=0.4), W, 24), torus("mugh", 0.032, 0.009, (0.062, 0, 0.055), (D2(90), 0, 0), T.toon("of_mug", "#e2574a"), seg=20), T.cyl("mugc", 0.046, 0.004, (0, 0, 0.088), tc("#5a3322"), seg=20)):
    o.location += V((0.60, -0.34, TZ3)); SET3.append(o)
q = MB()
for i in range(4): q.box((0.24, 0.31, 0.010), (0.57 + 0.012 * (i % 2), -0.64 - 0.01 * (i % 3), TZ3 + 0.006 + 0.0105 * i))
SET3.append(q.obj("paps", M["trim"], W)); q = MB()
for i in range(6): q.box((0.17 if i % 3 else 0.10, 0.008, 0.002), (0.57 if i % 3 else 0.54, -0.55 - 0.035 * i, TZ3 + 0.0445))
SET3.append(q.obj("papl", tc("#7a88b8"), "noline"))
for i, o in enumerate((T.cyl("ink1", 0.05, 0.07, (-0.66, -0.12, TZ3 + 0.035), T.toon("of_ink", "#2f4fa8", gloss=0.6), seg=20), T.cyl("ink2", 0.026, 0.03, (-0.66, -0.12, TZ3 + 0.085), M["dark"], seg=16))): SET3.append(o)
finish_uv()

# ================================================================ sliced pencils
SL, SR = 0.57, 0.070
WOODC = T.toon("of_cutwood", "#f9d3a0", grad=0.3, ao=False); LEADC = T.flat("of_cutlead", "#37364a")
def half(name, col, side):
    """one half (side -1 = front, toward -y; +1 = back) of a standing pencil cut lengthwise along y = 0; origin at the foot of the cut, point up"""
    r = SR; h = SL; ze, zf, zc, zl = r * 1.0, r * 1.9, h - r * 2.9, h - r * 0.75; rl = r * 0.17
    body = soft("pp" + col[1:], col); fer = soft("pfer", "#b9c4cf"); ers = soft("pers", "#f07a86"); mats = [body, WOODP, LEAD, fer, ers, WOODC, LEADC, T.flat("limb_ink", INK)]
    prof = [(r * 0.80, 0, 4), (r, r * 0.25, 4), (r, ze, 4), (r * 1.10, ze, 3), (r * 1.10, r * 1.35, 3), (r * 1.02, r * 1.45, 3), (r * 1.10, r * 1.55, 3), (r * 1.10, zf, 3), (r, zf, 3), (r, zc, 0), (rl, zl, 1), (r * 0.03, h, 2)]
    bm = bmesh.new(); N = 6; rows = []
    for i in range(N + 1):
        a = math.pi * i / N; q = 1 / math.cos((a % (math.pi / 3)) - math.pi / 6) * math.cos(math.pi / 6)      # hexagon, corner on the cut plane
        rows.append([bm.verts.new((R_ * (q if (k > 7 and k < 11) else 1) * math.cos(a), side * R_ * (q if (k > 7 and k < 11) else 1) * math.sin(a), z)) for k, (R_, z, m) in enumerate(prof)])
    for i in range(N):
        for k in range(len(prof) - 1): fc = bm.faces.new((rows[i][k], rows[i + 1][k], rows[i + 1][k + 1], rows[i][k + 1])); fc.material_index = prof[k + 1][2]
        fc = bm.faces.new((*[rows[q][0] for q in (i, i + 1)], bm.verts.new((0, 0, 0)))); fc.material_index = 4
    def cutface(pts, m, y=0.0):
        fc = bm.faces.new([bm.verts.new((x, side * y, z)) for x, z in pts]); fc.material_index = m
        fc.normal_update()
        if fc.normal.y * side > 0: fc.normal_flip()
    cutface([(-r, 0), (r, 0), (r, ze), (-r, ze)], 4); cutface([(-r * 1.1, ze), (r * 1.1, ze), (r * 1.1, zf), (-r * 1.1, zf)], 3)
    cutface([(-r, zf), (r, zf), (r, zc), (-r, zc)], 0); cutface([(-r, zc), (r, zc), (rl, zl), (-rl, zl)], 5); cutface([(-rl, zl), (rl, zl), (0, h)], 6)
    e = -0.0012; q = r * 0.76                                                         # wood and lead lie a hair above the paint-coloured cut
    cutface([(-r * 0.92, ze), (r * 0.92, ze), (r * 0.92, zf), (-r * 0.92, zf)], 4, e); cutface([(-q, zf + 0.004), (q, zf + 0.004), (q, zc), (-q, zc)], 5, e)
    cutface([(-rl * 1.18, zf + 0.004), (rl * 1.18, zf + 0.004), (rl * 1.18, zl), (-rl * 1.18, zl)], 7, 1.6 * e); cutface([(-rl, zf + 0.01), (rl, zf + 0.01), (rl, zl), (0, h - 0.004), (-rl, zl)], 6, 2.4 * e)
    keep = [fc for fc in bm.faces]
    o = T.mesh_obj(name, bm, mats, "noline", smooth=False)
    # outline from the closed outer shape only
    hb = bmesh.new(); rows = []
    for i in range(N + 1):
        a = math.pi * i / N; q = 1 / math.cos((a % (math.pi / 3)) - math.pi / 6) * math.cos(math.pi / 6)
        rows.append([hb.verts.new((R_ * (q if 0 < k < 5 else 1) * math.cos(a), side * R_ * (q if 0 < k < 5 else 1) * math.sin(a), z)) for k, (R_, z) in enumerate(((r * 0.85, 0), (r, r * 0.25), (r * 1.06, ze), (r * 1.06, zf), (r, zc), (r * 0.05, h)))])
    c0 = [hb.verts.new((0, 0, 0)), hb.verts.new((0, 0, h))]
    for i in range(N):
        for k in range(5): hb.faces.new((rows[i][k], rows[i + 1][k], rows[i + 1][k + 1], rows[i][k + 1]))
        hb.faces.new((rows[i][0], rows[i + 1][0], c0[0])); hb.faces.new((rows[i][5], rows[i + 1][5], c0[1]))
    hb.faces.new([rw for rw in rows[0]] + [c0[1]] + [rw for rw in rows[N]][::-1] + [c0[0]]); bmesh.ops.recalc_face_normals(hb, faces=hb.faces[:])
    tmp = T.mesh_obj(name + "_t", hb, None, "noline", smooth=False); hl = _hull(tmp, 0.009, taper=0.0); hl.parent = o; bpy.data.objects.remove(tmp); return o
PX = {"Y": -0.43, "G": -0.205}; PY = -0.035
HALF = {(n, s): half(f"half{n}{s}", c, s) for n, c in (("Y", YC), ("G", GC)) for s in (-1, 1)}
def knife():
    """long bread-knife-like blade: handle at the origin, blade toward -x, edge down"""
    r = _em("knife"); bm = bmesh.new(); pts = [(-0.05, 0.030), (-0.66, 0.030), (-0.70, 0.005), (-0.67, -0.035), (-0.05, -0.040)]
    f_ = [bm.verts.new((x, -0.004, z)) for x, z in pts]; b_ = [bm.verts.new((x, 0.004, z)) for x, z in pts]; bm.faces.new(f_); bm.faces.new(b_[::-1])
    for i in range(5): j = (i + 1) % 5; bm.faces.new((f_[i], b_[i], b_[j], f_[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("kn_b", bm, soft("kn_st", "#cfd9e6", shade=(0.6, 0.65, 0.8), gloss=0.9), "noline", smooth=False); o.parent = r; _hull(o, 0.007, taper=0.0)
    h = T.box("kn_h", (0.17, 0.030, 0.050), (0.03, 0, 0), soft("kn_w", "#c8323a", shade=(0.6, 0.4, 0.55)), c="noline"); h.parent = r; _hull(h, 0.007, taper=0.0); return r
KNIFE = knife()

for i, (me, x, y, a) in enumerate(((GM, -0.46, -0.755, 92), (YM, 0.12, -0.50, 118), (GM, 0.08, -0.64, 112), (YM, 0.16, -0.80, 88))):            # a few ordinary ones lying about
    SET3.append(inst(f"lie{i}", me, (x, y, TZ3 + PR * 1.0), Q((0, 0, 1), D2(a)) @ Q((1, 0, 0), D2(-0.6)) @ Q((0, 1, 0), D2(30))))
# ================================================================ cast
def fedora(ch, col="#8a5a3a", band="#2c2430"):
    m = soft(f"fed_{ch.name}", col, shade=(0.55, 0.50, 0.75), lo=0.0, hi=1.4, gloss=0.25); z = RZ * 0.60
    o = lathe(f"{ch.name}_fd", [(0, z), (RX * 1.20, z), (RX * 1.24, z + .018), (RX * 0.98, z + .034), (RX * 0.93, z + .13), (RX * 0.78, z + .185), (RX * 0.45, z + .165), (0, z + .16)], m, "chars", 40, smooth=True); o.location = (0, 0.012, 0); _add(ch, o)
    b = lathe(f"{ch.name}_fdb", [(RX * 1.0, z + .035), (RX * 0.965, z + .085)], soft(f"fedb_{ch.name}", band), "chars", 40); b.location = (0, 0.012, 0); _add(ch, b, 0)
def tie(ch, col, bow=False):
    m = soft(f"tie_{ch.name}", col, shade=(0.6, 0.5, 0.65)); bm = bmesh.new(); y = -TOR_RY_ - 0.006
    shapes = [[(0, 0.13), (-0.062, 0.165), (-0.062, 0.095)], [(0, 0.13), (0.062, 0.165), (0.062, 0.095)]] if bow else [[(-0.02, 0.15), (0.02, 0.15), (0.013, 0.115), (-0.013, 0.115)], [(-0.013, 0.115), (0.013, 0.115), (0.032, -0.05), (0, -0.09), (-0.032, -0.05)]]
    for s in shapes:
        a = [bm.verts.new((x, y + 1.6 * max(0, z - 0.02) ** 2 - 0.006, z)) for x, z in s]; b = [bm.verts.new((x, y + 1.6 * max(0, z - 0.02) ** 2 + 0.02, z)) for x, z in s]; bm.faces.new(a); bm.faces.new(b[::-1])
        for i in range(len(s)): j = (i + 1) % len(s); bm.faces.new((a[i], b[i], b[j], a[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{ch.name}_tie", bm, m, "chars", smooth=False); o.parent = ch.torso; _hull(o, 0.007, taper=0.0)
from char3d import TOR_RY as TOR_RY_
CL = Act(Char("clerk", shirt="#f4f1ea", hair="#3a2a50"), 1); tie(CL.ch, "#e0303a", True)
AN = Act(Char("ann", shirt="#ff6f4e", hair="#a8401f", hair_style="none"), 2); shell_hat(AN.ch, "hr", "#b04a22", 0.50, -0.85, -0.60, 1.08, (((-0.45, -0.45, 0.77), 0.07, 40, 1.2),), 0.25)
_o = T.mesh_obj("ann_bun", T.bm_sphere(0.085, 24, 14), soft("hr_ann", "#b04a22"), "chars"); _o.location = (0.02, 0.10, RZ * 1.16); _add(AN.ch, _o); _o = torus("ann_rib", 0.055, 0.016, (0.02, 0.08, RZ * 1.02), (-0.35, 0, 0), soft("ann_ribm", "#2f7fd6"), c="chars", seg=24); _add(AN.ch, _o, 0.008)
BO = Act(Char("bob", shirt="#3f74d8", hair="#5a3a26", hair_style="none", moustache=True), 3); fedora(BO.ch); tie(BO.ch, "#ffb03a")
CA = Act(Char("cal", shirt="#c23b6e", hair="#2a2430"), 4); tie(CA.ch, "#2c2a4a")
DO = Act(Char("dot", shirt="#8a55c8", hair="#7a3420", hair_style="none"), 5); shell_hat(DO.ch, "wave", "#8a3a24", 0.55, -0.9, -0.70, 1.10, (((0.5, -0.35, 0.8), 0.10, 40, 1.2),), 0.25)
ED = Act(Char("ed", shirt="#f08a2e", hair="#caa060", hair_style="none", moustache=True), 6); fedora(ED.ch, "#5a6076", "#d8453a"); tie(ED.ch, "#3a3a6a")
CAST = (CL, AN, BO, CA, DO, ED)
PAD = _em("pad"); _o = T.box("pad_b", (0.24, 0.19, 0.014), (0, 0, 0), soft("pad_m", "#fffaf0", shade=(0.8, 0.8, 0.92)), c="noline"); _o.parent = PAD; _hull(_o, 0.007, taper=0.0)
_o = T.box("pad_c", (0.24, 0.03, 0.02), (0, 0.085, 0.002), soft("pad_r", "#d8453a"), c="noline"); _o.parent = PAD
SCRIB = [T.box(f"scr{i}", (0.17, 0.007, 0.003), (0, 0.045 - 0.028 * i, 0.009), T.flat("scrm", "#4a5a8a"), c="noline") for i in range(4)]
for _s in SCRIB: _s.parent = PAD
STARS = [star(f"st{i}") for i in range(6)]
P1Y, P1G = PB["Y"][(1, 3)], PB["G"][(3, 3)]                                          # the two pencils that are handed over
P1Y0, P1G0 = [(V(o.location), o.rotation_quaternion @ V((0, 1, 0))) for o in (P1Y, P1G)]
DESKP = [inst("dpA", YM), inst("dpC", GM), inst("dpD", GM)]                            # pencils of the people at the desks
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def rest(a, s): return wp(a, REST[s])
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def pop(i, p, f, f0, k=0.06, n=12):
    u = (f - f0) / n; s = STARS[i]; s.scale = (0,) * 3 if not 0 < u < 1 else (k * math.sin(math.pi * min(1, u * 1.15 + 0.12)),) * 3
    s.location = V(p) + V((0, -0.03, 0.05 * u)); s.rotation_euler = (D2(-10), 0.6 * u, 0)
def camp(): return V((0, -4, 1.4))


# ================================================================ shot 1: handing out
for k_, q_ in (("Y", (0, 3)), ("G", (4, 3))): o = PB[k_].pop(q_); SET1.remove(o); bpy.data.objects.remove(o)      # gap where the first pencils come out
WA = Walk([(-1.02, -0.10), (-0.70, -0.30)], F0 - 6, F0 + 26); WB = Walk([(1.06, -0.10), (0.70, -0.30)], F0, F0 + 40)
Y_GIVE, G_GRAB, G_GIVE, WRITE = HAND + 24, HAND + 39, HAND + 56, YEL + 14
def pcl_keys(o, f, ks):
    c, d = key(f, ks); put(o, c, d); return o
def pad_at(p, n=(0.15, -0.22, 0.95), r=0.35): PAD.location = p; PAD.rotation_mode = "QUATERNION"; PAD.rotation_quaternion = V((0, 0, 1)).rotation_difference(V(n).normalized()) @ Q((0, 0, 1), r)
def shot_hand(f):
    # ---- pencils
    up = V((0, 0, 1)); wr = ss((f - WRITE) / 8); w = 0.030 * math.sin((f - WRITE) * 0.62) * wr; row = min(3, max(0, int((f - WRITE - 4) / 11))); lin = ((f - WRITE - 4) % 11) / 11
    padp = V((-0.61, -0.515, 0.79)); tip = padp + V((-0.07 + 0.13 * lin + w * 0.3, 0.05 - 0.028 * row, 0.028 + 0.004 * abs(math.sin(f * 1.3)))); wd = V((-0.72, 0.16, -0.62)).normalized()
    love = V((-0.47, -0.50, 1.13 + 0.012 * math.sin(f * 0.35)))
    hy, hg, hup = V((-0.37, -0.19, 1.01)), V((0.37, -0.19, 1.01)), V((-0.47, -0.50, 1.17))
    pcl_keys(P1Y, f, ((HAND, P1Y0[0], P1Y0[1]), (HAND + 13, V((-0.28, -0.23, 1.10)), V((-0.05, 0, 1))), (Y_GIVE - 7, V((-0.28, -0.25, 1.11)), V((0.10, 0, 1))), (Y_GIVE + 1, hy, V((-0.35, 0, 1))), (Y_GIVE + 5, hy, V((-0.35, 0, 1))), (Y_GIVE + 14, love, V((0.12, 0, 1))),
             (YEL - 6, love, V((-0.05, 0, 1))), (YEL - 1, hup, V((0.10, 0, 1))), (WRITE - 5, hup, V((-0.05, 0, 1))), (WRITE + 1, V((-0.47, -0.43, 0.99)), V((-0.75, 0.10, 0.10))), (WRITE + 7, tip - wd * PL / 2, wd)))
    if f > WRITE + 7: put(P1Y, tip - (wd + V((w, 0, 0))).normalized() * PL / 2, wd + V((w, 0, 0)))
    glare = V((0.47, -0.50, 1.10)); gr = f - GRN; shk = 0.016 * math.sin(f * 1.5) * ss((gr - 8) / 5)
    pcl_keys(P1G, f, ((G_GRAB, P1G0[0], P1G0[1]), (G_GRAB + 9, V((0.29, -0.23, 1.10)), V((0.1, 0, 1))), (G_GIVE, hg, V((0.35, 0, 1))), (G_GIVE + 4, hg, V((0.35, 0, 1))), (G_GIVE + 14, glare, V((-0.12, 0, 1))),
             (GRN - 6, glare, V((0.12, 0, 1))), (GRN, glare + V((-0.03, 0, 0)), V((-0.20, 0, 1))), (GRN + 7, glare + V((-0.03, 0, 0)), V((-0.20, 0, 1))), (GRN + 14, glare + V((-0.02, 0.0, -0.05)), V((-0.65, 0, 0.75)))))
    P1G.location.x += shk
    # ---- clerk
    CL.at(0.0, 0.0, 0); CL.pose(f); bob = 0.006 * math.sin(f * 0.3)
    show_ = ss((f - F0) / 8); tL, tR = V((0.40, -0.10, 1.10 + bob)), V((-0.40, -0.10, 1.10 - bob)); idleL, idleR = V((0.12, -0.17, 0.70)), V((-0.12, -0.17, 0.70))
    gY, gG = on(P1Y, 0.02, (0, 0.6, 1.0)), on(P1G, 0.02, (0, 0.6, 1.0))
    aR = mix(tR, gY, ss((f - HAND + 12) / 11)); aR = mix(aR, idleR, ss((f - Y_GIVE - 3) / 9))
    aL = mix(tL, idleL, ss((f - HAND + 6) / 10)); aL = mix(aL, gG, ss((f - G_GRAB + 11) / 10)); aL = mix(aL, idleL, ss((f - G_GIVE - 2) / 8))
    CL.pose(f, "grin" if f < HAND - 4 else "smile" if f < Y_GIVE else "grin" if f < G_GRAB else "smile" if f < GRN + 3 else "confused", armL=aL, armR=aR,
            look=0 if f < HAND - 8 else -1 if f < G_GRAB - 6 or YEL - 6 <= f < GRN - 5 else 1, head_yaw=key(f, ((HAND - 10, 0.0), (HAND, -0.30), (HAND + 13, -0.2), (Y_GIVE - 2, -0.5), (G_GRAB - 9, -0.45), (G_GRAB, 0.30), (G_GIVE, 0.55), (YEL - 10, 0.5), (YEL - 2, -0.5), (GRN - 9, -0.45), (GRN - 1, 0.55)))[0], head_nod=key(f, ((HAND - 10, 0.0), (HAND, 0.16), (HAND + 12, 0.0), (G_GRAB - 9, 0.0), (G_GRAB + 2, 0.12), (G_GRAB + 10, 0.0)))[0],
            lean=0.10 * (ss((f - HAND + 9) / 8) - ss((f - HAND - 3) / 8)) + 0.10 * (ss((f - G_GRAB + 8) / 7) - ss((f - G_GRAB - 1) / 7)), head_tilt=0.04 * math.sin(f * 0.13))
    if HAND <= f <= Y_GIVE + 3: grip(CL, "clerk", f, "R", gY)
    if G_GRAB <= f <= G_GIVE + 2: grip(CL, "clerk", f, "L", gG)
    # ---- ann (left): loves the yellow one and starts writing
    tY = on(P1Y, -0.13, (-0.75, -0.9, 1.0)) if f < WRITE - 2 else on(P1Y, lerp(-0.13, 0.10, ss((f - WRITE + 2) / 8)), (-0.75, -0.9, 1.0)); idle = lambda a: rest(a, "L")
    ex_ = math.sin((f - HAND) * 0.30) * ss((f - HAND - 6) / 5) * (1 - ss((f - Y_GIVE + 12) / 5))
    ek = dict(expr="smile" if f < Y_GIVE + 4 else "happy" if f < YEL - 4 else "grin" if f < WRITE + 2 else "happy", head_nod=key(f, ((YEL, 0.0), (WRITE, 0.0), (WRITE + 8, 0.20)))[0], look=1)
    WA_done = f >= F0 + 26; WA.go(AN, f, yaw_end=60) if not WA_done else AN.at(-0.70, -0.30, 60)
    pk = wp(AN, (-0.03, -0.24, 0.79)); pad_at(mix(pk, padp, ss((f - WRITE + 8) / 8))); hp = V(PAD.location) + V((-0.10, -0.05, -0.022))
    aL = mix(rest(AN, "L"), tY, ss((f - Y_GIVE + 9) / 9)); hug = math.sin(f * 0.35) * ss((f - Y_GIVE - 10) / 5) * (1 - ss((f - WRITE + 4) / 5))
    if WA_done: AN.pose(f, armL=aL, armR=hp, head_yaw=key(f, ((F0 + 24, -0.35), (Y_GIVE, -0.2), (Y_GIVE + 12, -0.45), (YEL, -0.45), (WRITE + 8, -0.35)))[0], head_tilt=0.07 * hug + 0.05 * ex_, bob=0.012 * abs(hug) + 0.022 * abs(ex_), **ek)
    else: WA.go(AN, f, yaw_end=60, armR=hp, head_yaw=-0.35 * ss((f - F0) / 20), expr="smile", look=1)
    if f >= Y_GIVE: grip(AN, "ann", f, "L", tY)
    grip(AN, "annpad", f, "R", hp)
    for i, s_ in enumerate(SCRIB): s_.scale = (max(0.001, min(1, (f - WRITE - 4) / 11 - i)), 1, 1); s_.location.x = -0.085 * (1 - s_.scale.x)
    for i, (dx, dz, dt) in enumerate(((-0.16, 0.24, 0), (0.17, 0.12, 2), (0.10, 0.30, 5))): pop(i, hup + V((dx, -0.05, dz)), f, YEL - 1 + dt, 0.075, 13)
    # ---- bob (right): gets the green one and hates it
    tG = on(P1G, -0.13, (0.75, -0.9, 1.0))
    if f < F0 + 40: WB.go(BO, f, yaw_end=-60, expr="smile", look=-1, head_yaw=0.35 * ss((f - F0) / 30))
    else:
        BO.at(0.70, -0.30, -60); aR = mix(rest(BO, "R"), tG, ss((f - G_GIVE + 9) / 8)); q = ss((f - GRN - 5) / 7)
        BO.pose(f, "smile" if f < G_GIVE + 7 else "confused" if f < GRN - 8 else "skeptical" if f < GRN - 1 else "angry", armR=aR, armL=mix(rest(BO, "L"), wp(BO, (0.24, -0.02, 0.70)), q), look=-1, head_yaw=key(f, ((F0 + 40, 0.35), (G_GIVE - 4, 0.25), (G_GIVE + 12, 0.45), (GRN, 0.45), (GRN + 12, 0.5)))[0], lean=-0.10 * ss((f - GRN - 1) / 5), head_nod=0.05 * q, head_tilt=0.04 * math.sin(f * 1.5) * q + 0.07 * math.sin((f - G_GIVE - 10) * 0.2) * ss((f - G_GIVE - 10) / 6) * (1 - ss((f - GRN + 6) / 6)))
        if f >= G_GIVE: grip(BO, "bob", f, "R", tG)
    # ---- people at the desks write or type
    for a, x, s_, p, m_ in ((CA, -1.05, 1, DESKP[1], 0), (DO, 1.05, 2, DESKP[2], 1)):
        a.at(x, 2.20, 0, -0.16); k = 0.03 * math.sin(f * 0.9 + s_); hl, hr = V((x - 0.24, 1.86, 0.66 + max(0, k))), V((x - 0.38, 1.86, 0.66 + max(0, -k)))
        a.pose(f, "neutral" if s_ == 1 else "smile", armL=hl, armR=hr, legs=tuple((u, v, w_ + 0.16) for u, v, w_ in SIT), head_nod=0.10, look=-1, head_yaw=-0.15)

# ================================================================ shot 2: the green ones come back
SX2 = {"ed": (-0.82, -0.22, 62), "cal": (-1.02, 2.24, 14), "dot": (1.02, 2.24, -14)}
THROWS = [  # who, hand, release frame after BACK, target on the box, flight frames, turns
    ("ed", "R", 5, (RX2 + 0.05, RY2), 14, 0.5), ("cal", "R", 9, (RX2 - 0.10, RY2 + 0.05), 29, 1.5), ("dot", "L", 15, (RX2 + 0.12, RY2), 29, 1.5), ("ed", "L", 27, (RX2 - 0.02, RY2 + 0.04), 14, 0.5), ("dot", "R", 37, (RX2 + 0.02, RY2 - 0.06), 29, 1.5), ("cal", "L", 44, (RX2 + 0.04, RY2), 29, 1.5)]
XTRA = [  # from colleagues outside the picture: start, target, frame, flight
    ((1.9, -0.9, 1.0), (0.10, 0.0), 1, 21), ((-1.7, -1.35, 1.0), (-0.12, 0.05), 8, 23), ((1.9, 0.9, 1.2), (0.05, 0.03), 18, 24), ((-1.8, -1.0, 1.0), (0.0, -0.05), 22, 21), ((1.9, -1.45, 1.0), (-0.08, 0.0), 30, 22), ((-1.9, 0.2, 1.1), (0.14, 0.02), 35, 23), ((1.8, -1.6, 1.0), (0.16, -0.08), 45, 23), ((-1.9, -0.6, 1.1), (-0.20, -0.06), 50, 22), ((1.8, -1.1, 1.0), (0.02, -0.10), 55, 21),
    ((1.9, 0.2, 1.0), (0.20, 0.05), 6, 22), ((-1.7, -1.6, 1.0), (-0.22, 0.0), 13, 22), ((-1.5, -1.8, 1.0), (-0.16, -0.02), 32, 25), ((1.8, -1.55, 1.0), (0.16, -0.05), 40, 21), ((-1.9, -0.9, 1.0), (-0.16, -0.12), 42, 22)]
SLAM = JUNK - BACK; G_ = 9.81 / 900                                                    # gravity per frame^2
WB2 = Walk([(1.75, -0.62), (0.66, -0.44)], BACK + 14, JUNK - 10)
def frame_of(n): return BACK + n
def thr(who, hand): x, y, yaw = SX2[who]; a = {"ed": ED, "cal": CA, "dot": DO}[who]; return a, x, y, yaw
def arm_throw(a, s, n):
    """hand and pencil direction around the release (n = frames after it), character already placed"""
    sg = 1 if s == "L" else -1; h = key(n, ((-14, V((0.24 * sg, -0.22, 0.80))), (-6, V((0.33 * sg, 0.12, 1.02))), (-3, V((0.33 * sg, 0.12, 1.04))), (0, V((0.25 * sg, -0.26, 1.09))), (4, V((0.10 * sg, -0.32, 0.78))), (13, REST[s])))[0]
    d = key(n, ((-14, V((0.1 * sg, -0.35, 1))), (-6, V((0.0, 0.75, 0.7))), (-3, V((0.0, 0.75, 0.7))), (0, V((0.0, -0.35, 0.94)))))[0]; R3 = Matrix.Rotation(a.yaw, 3, "Z"); return wp(a, h), R3 @ d.normalized()
GR = -0.10                                                                          # where throwers hold the pencil
def launch(i):
    """start point, direction, velocity per frame, spin axis and rate of throw i"""
    if i < len(THROWS):
        who, s, n0, tg, T_, turns = THROWS[i]; a, x, y, yaw = thr(who, s); a.at(x, y, yaw); h, d = arm_throw(a, s, 0); p = h - d * GR - hand_off(h, d)
    elif i < len(THROWS) + len(XTRA):
        p, tg, n0, T_ = XTRA[i - len(THROWS)]; tg = (RX2 + tg[0], RY2 + tg[1]); d = V((0.3 * (-1) ** i, 0.2, 1)).normalized(); turns = 1.0 + 0.5 * (i % 2)
    else: n0 = SLAM; p, d = V((RX2 + 0.16, RY2 + 0.0, 0.92)), V((-1, 0.10, 0.05)).normalized(); return n0, p, d, V((0, 0, -0.045)), V((0, 1, 0)), 0.0
    p = V(p); e = V((*tg, 0.78)); v = (e - p) / T_ + V((0, 0, G_ * T_ / 2)); hz = V((v.x, v.y, 0)).normalized(); ax = V((0, 0, 1)).cross(hz); return n0, p, d, v, ax, turns * math.tau / T_
def hand_off(h, d): q = V((0, -4, 1.3)) - h; q -= d * q.dot(d); return q.normalized() * 0.030
NT = len(THROWS) + len(XTRA) + 1; NPRE = 20; SIMF = os.path.join(HERE, "office_sim.json")
def bake():
    """drop the first pencils into the box, then throw all the others; write every pose from the cut on"""
    PRE = 360; s2 = bpy.data.scenes.new("sim"); w2 = bpy.data.worlds.new("w2"); s2.world = w2; bpy.context.window.scene = s2 if bpy.context.window else s2
    with bpy.context.temp_override(scene=s2, view_layer=s2.view_layers[0]):
        bpy.ops.rigidbody.world_add(); rw = s2.rigidbody_world; rw.collection = bpy.data.collections.new("rb"); rw.substeps_per_frame = 40; rw.solver_iterations = 60; s2.render.fps = 30
        s2.frame_start = 1; s2.frame_end = PRE + BUT - BACK + 30; rw.point_cache.frame_start = 1; rw.point_cache.frame_end = s2.frame_end
        def body(o, kind, shape="CONVEX_HULL"):
            s2.collection.objects.link(o) if o.name not in s2.collection.objects else None
            with bpy.context.temp_override(scene=s2, view_layer=s2.view_layers[0], object=o, active_object=o, selected_objects=[o]): bpy.ops.rigidbody.object_add(type=kind)
            r = o.rigid_body; r.collision_shape = shape; r.friction = 0.65; r.restitution = 0.12; r.use_margin = True; r.collision_margin = 0.001; r.linear_damping = 0.02; r.angular_damping = 0.12; return r
        def wall(n, size, loc): o = bpy.data.objects.new(n, bpy.data.meshes.new(n)); bm = T.bm_box(*size); bm.to_mesh(o.data); o.location = loc; body(o, "PASSIVE", "BOX")
        t = 0.03; h = RH2; x, y, z = RX2, RY2, RZ2
        wall("f", (8, 8, 0.2), (0, 0, -0.1)); wall("c", (0.80, 0.60, RZ2 + 0.018), (x, y, (RZ2 + 0.018) / 2))
        for sg in (-1, 1): wall(f"a{sg}", (RW2, t, h), (x, y + sg * (RD2 / 2 - t / 2 + 0.004), z + h / 2)); wall(f"b{sg}", (t, RD2, h), (x + sg * (RW2 / 2 - t / 2 + 0.004), y, z + h / 2))
        wall("clerk", (0.34, 0.28, 0.96), (CX2, CY2, 0.48)); wall("clerkh", (0.50, 0.50, 0.5), (CX2, CY2, 1.2))
        for nm, sz, z_ in (("bobb", (0.28, 0.28, 0.96), 0.48), ("bobh", (0.50, 0.50, 0.55), 1.22)):       # bob walks through the scene: he pushes pencils aside instead of passing through them
            o = bpy.data.objects.new(nm, bpy.data.meshes.new(nm)); bm = T.bm_box(*sz); bm.to_mesh(o.data); body(o, "PASSIVE", "BOX"); o.rigid_body.kinematic = True
            for k in range(14, SLAM + 6): q = WB2.pos(WB2.dist(BACK + k)); o.location = (q.x, q.y, z_); o.keyframe_insert("location", frame=PRE + k)
        mb = bpy.data.meshes.new("cap"); bm = T.bm_cyl(PR * 1.12, PL, 8); bm.to_mesh(mb); bodies = []; rr = random.Random(12); zq = V((0, 0, 1)).rotation_difference(V((0, 1, 0)))
        for i in range(NPRE + NT):
            o = bpy.data.objects.new(f"s{i}", mb); o.rotation_mode = "QUATERNION"; r = body(o, "ACTIVE"); r.mass = 0.1; r.use_deactivation = False
            if i < NPRE: n0, p, d, v, ax, w_ = -PRE + 12 + 11 * i, V((x + rr.uniform(-.07, .07), y + rr.uniform(-.08, .08), 0.92)), V((1, rr.uniform(-.5, .5), rr.uniform(-.25, .25))).normalized(), V((0, 0, -0.03)), V((1, 0, 0)), 0
            else: n0, p, d, v, ax, w_ = launch(i - NPRE)
            f0 = PRE + n0; q0 = aimq(d); r.kinematic = True; o.location = (30 + i, 30, 5); o.keyframe_insert("location", frame=1); o.keyframe_insert("location", frame=f0 - 4); r.keyframe_insert("kinematic", frame=1)
            for k in (-3, -2, -1, 0): o.location = p + v * k; o.keyframe_insert("location", frame=f0 + k); o.rotation_quaternion = Q(ax, w_ * k) @ q0 @ zq.inverted(); o.keyframe_insert("rotation_quaternion", frame=f0 + k)
            r.kinematic = False; r.keyframe_insert("kinematic", frame=f0 + 1)
            for lay in o.animation_data.action.layers:
                for st in lay.strips:
                    for cb in st.channelbags:
                        for fc in cb.fcurves:
                            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT" if fc.data_path.endswith("kinematic") or kp.co.x < f0 - 3 else "LINEAR"
            bodies.append((o, n0))
        out = [[] for _ in bodies]
        for f in range(1, s2.frame_end + 1):
            s2.frame_set(f); dg = s2.view_layers[0].depsgraph; dg.update()
            if f >= PRE:
                for i, (o, n0) in enumerate(bodies):
                    if f < PRE + max(0, n0): continue
                    m = o.evaluated_get(dg).matrix_world; q = m.to_quaternion() @ zq; out[i].append([round(a, 4) for a in (*m.translation, *q)])
        json.dump([dict(n0=max(0, n0), tr=tr) for (o, n0), tr in zip(bodies, out)], open(SIMF, "w")); print("baked", len(out), "pencils", flush=True)
CX2, CY2 = 0.02, 0.17
def clearance():
    """how close does every flying pencil come to a head? (negative = goes through it)"""
    for i, q in enumerate(json.load(open(SIMF))):
        worst = (9, "", 0)
        for k, t in enumerate(q["tr"]):
            n = q["n0"] + k; d = Q(t[3:]) @ V((0, 1, 0)); c = V(t[:3]); bp = WB2.pos(WB2.dist(BACK + n)) if BACK + n >= BACK + 14 else V((5, 0, 0))
            if i >= NPRE and k < 4 or n > BUT - BACK: continue
            for nm, h, rad in (("ed", V((-0.82, -0.22, 1.20)), 0.26), ("clerk", V((CX2, CY2, 1.19)), 0.245), ("cal", V((-1.02, 2.24, 1.19)), 0.25), ("dot", V((1.02, 2.24, 1.19)), 0.25), ("bob", V((bp.x, bp.y, 1.22)), 0.27)):
                a = c - d * PL / 2; u = max(0, min(PL, (h - a).dot(d))); g = (a + d * u - h).length - rad - PR
                if g < worst[0]: worst = (g, nm, n)
        if worst[0] < 0.02: print(f"CLOSE pencil {i - NPRE} {worst[1]} at n={worst[2]}: {worst[0]:.3f}")
if os.environ.get("BAKE"): bake(); clearance(); sys.exit()
SIM = json.load(open(SIMF)); RETP = [inst(f"ret{i}", GM) for i in range(len(SIM))]
def sim_pose(i, n):
    tr = SIM[i]["tr"]; k = max(0, min(len(tr) - 1, n - SIM[i]["n0"])); RETP[i].location = tr[k][:3]; RETP[i].rotation_quaternion = tr[k][3:]
def shot_back(f):
    n = f - BACK
    for i in range(len(SIM)):
        on_ = i < NPRE or n >= SIM[i]["n0"]; RETP[i].hide_render = not on_
        if on_: sim_pose(i, n)
    # ---- throwers: one pencil in each hand
    for who in ("ed", "cal", "dot"):
        a, x, y, yaw = thr(who, "R"); mine = [(i, t) for i, t in enumerate(THROWS) if t[0] == who]; T0, T1 = [t[2] for _, t in mine]
        n1 = min((n - t for t in (T0, T1)), key=abs); push = math.exp(-((n1 - 0) / 3.0) ** 2) - 0.7 * math.exp(-((n1 + 5) / 3.0) ** 2)
        a.at(x, y, yaw + (0)); arms = {}
        for i, t in mine:
            h, d = arm_throw(a, t[1], n - t[2]); arms[t[1]] = h; o = RETP[NPRE + i]
            if n < t[2]: o.hide_render = False; put(o, h - d * GR - hand_off(h, d), d)
        a.pose(f, "angry" if (n // 4) % 9 or who != "dot" else "pained", armL=arms["L"], armR=arms["R"], look={"ed": 1, "cal": 1, "dot": -1}[who], lean=0.16 * push, head_yaw={"ed": -0.35, "cal": 0.1, "dot": -0.1}[who], bob=0.02 * max(0, push), head_tilt=0.03 * math.sin(n * 0.5))
        for s in "LR": grip(a, who, f, s, arms[s])
    # ---- clerk: reaches out, then ducks and covers, stares at the pile
    CL.at(CX2, CY2, 0); hit = [t[2] + t[4] for t in THROWS] + [t[2] + t[3] for t in XTRA] + [SLAM]; fl = max(math.exp(-max(0, n - q) / 4.0) * (n >= q - 1) for q in hit); sl = ss((n - SLAM) / 3)
    wav = math.sin(f * 0.55); hL, hR = V((CX2 + 0.33, 0.0, 1.02 + 0.03 * wav)), V((CX2 - 0.33, 0.0, 1.02 - 0.03 * wav)); cL, cR = V((CX2 + 0.30, 0.02, 1.18)), V((CX2 - 0.30, 0.02, 1.18)); k = ss((n - 30) / 8)
    CL.pose(f, "confused" if n < 12 else "worried" if n < 32 else "nervous" if n < SLAM - 1 else "shock" if n < SLAM + 12 else "worried", armL=mix(hL, cL, k), armR=mix(hR, cR, k), look=(-1 if (n // 9) % 2 else 1) if n < SLAM - 14 else 1, head_yaw=0.35 * math.sin(n * 0.17) * (1 - ss((n - SLAM + 16) / 8)) + 0.3 * ss((n - SLAM + 16) / 8), bob=-0.035 * fl * k - 0.02 * k, squash=1 - 0.05 * fl * k, head_nod=0.10 * fl + 0.04)
    # ---- bob marches up and slams his down
    slp, sld = V((RX2 + 0.16, RY2, 0.92)), V((-1, 0.10, 0.05)).normalized(); o = RETP[NPRE + NT - 1]; g_ = 0.12; m = SLAM - n
    carry = lambda: V((BO.x - 0.16, BO.y - 0.10, 1.30))
    ex = "angry" if n < SLAM + 14 else "smug"
    def bobpose(first):
        w0, wd0 = V((BO.x - 0.26, BO.y - 0.20, 1.02)), V((-0.35, 0, 0.94)); up_ = V((RX2 + 0.27, RY2 - 0.06, 1.15)); c, d = key(n, ((SLAM - 13, w0, wd0), (SLAM - 5, up_, V((-0.9, 0.05, 0.5)).normalized()), (SLAM - 3, up_, V((-0.9, 0.05, 0.5)).normalized()), (SLAM, slp, sld)), lambda u: ss(u)); g = -0.14
        if n < SLAM: o.hide_render = False; put(o, c, d); return on(o, g, (0.3, -4, 1.4))
        rel = slp - sld * 0.14 + V((0, -0.03, 0)); rel = V((rel.x, rel.y, rel.z)); return mix(rel, wp(BO, (-0.24, -0.02, 0.70)), ss((n - SLAM - 2) / 9), 0.08)
    if f < JUNK - 10: WB2.go(BO, f, yaw_end=-68, expr=ex, look=-1); hR = bobpose(1); WB2.go(BO, f, yaw_end=-68, expr=ex, look=-1, armR=hR, head_yaw=0.25)
    else:
        BO.at(0.66, -0.44, -68); hR = bobpose(0); st = math.exp(-abs(n - SLAM) / 4.0); BO.pose(f, ex, armR=hR, armL=mix(rest(BO, "L"), wp(BO, (0.24, -0.02, 0.70)), ss((n - SLAM - 2) / 9)), look=-1, lean=0.20 * st, head_yaw=0.35, head_nod=0.12 * st, bob=-0.02 * st)
    if n < SLAM: grip(BO, "bob2", f, "R", hR)

# ================================================================ shot 3: the same inside
CUT0, CUT1 = SAME - 11, SAME - 3                                                     # the blade goes from tip to foot
JAW = SAME + 11
def half_fall(o, x, a):
    """front half tips over its own foot edge toward the camera, a = 0 standing .. 1 flat"""
    th = a * math.pi / 2; ap = SR * 0.866; y0 = -ap * 0.8; r = Matrix.Rotation(th, 3, "X"); o.rotation_euler = (th, 0, 0); o.location = V((x, PY + y0 - 0.012 * min(1, a * 4), TZ3 + 0.001 + ap * 0.31 * math.sin(th))) - r @ V((0, y0, 0))
def shot_same(f):
    n = f - SAME; cx, cy = 0.30, 0.175
    # ---- knife: held up, swings up a bit more, goes down through both, is lowered
    ks = ((BUT, V((0.0, PY - 0.05, 1.10)), -0.22, 0.0), (CUT0 - 8, V((0.0, PY - 0.02, 1.13)), -0.10, 0.0), (CUT0 - 2, V((0.0, PY, 1.145)), 0.0, 0.05), (CUT0, V((0.0, PY, 1.135)), 0.0, 0.05))
    if f <= CUT0: p, tilt, tip_ = key(f, ks)
    else: p, tilt, tip_ = key(f, ((CUT0, V((0.0, PY, 1.135)), 0.0, 0.05), (CUT1, V((0.0, PY, TZ3 + 0.047)), 0.0, 0.0)), lambda u: u ** 1.5)
    rest_k = V((0.07, -0.20, TZ3 + 0.047))
    KNIFE.location = p; KNIFE.rotation_euler = (0, tilt, 0)
    if f > CUT1 + 3:                                                                 # swings back up out of the gap, over to his side, and drops flat on the table
        q = f - CUT1 - 3; u = ss(q / 7); fw = D2(34) * ss((q - 4.5) / 2.5) * (1 - ss((q - 9.5) / 3.5)); u2 = max(0.0, min(1.0, (q - 6) / 8)); tilt = D2(88) * u + D2(92) * u2 ** 1.6; fl = ss((q - 11) / 4)
        KNIFE.location = V((lerp(0.0, 0.06, ss(q / 9)), PY - 0.085 * ss(q / 6), lerp(lerp(p.z, TZ3 + 0.16, u), TZ3 + 0.027, ss((q - 8) / 6)))); KNIFE.rotation_euler = (Matrix.Rotation(D2(90) * fl + fw, 3, "X") @ Matrix.Rotation(tilt, 3, "Y")).to_euler()
    # ---- halves
    cutz = p.z - 0.04
    for i, k in enumerate(("Y", "G")):
        a = max(0.0, (f - CUT1 - 1 - i) / 9); a = min(1.0, a) ** 2.2 if a < 1 else 1.0; b = f - CUT1 - 10 - i
        if 0 < b < 6: a = 1 - 0.05 * math.sin(math.pi * b / 6)
        half_fall(HALF[(k, -1)], PX[k], a); o = HALF[(k, 1)]; wob = 0.012 * math.sin(max(0, f - CUT1) * 1.1) * math.exp(-max(0, f - CUT1) / 6) * (f > CUT1); o.location = (PX[k], PY, TZ3 + 0.001); o.rotation_euler = (0, wob, 0)
    # ---- clerk
    CL.at(cx, cy, -8, 0.05 * (ss((f - CUT0 + 9) / 6) - ss((f - CUT0 - 1) / 5))); up = ss((f - CUT0 + 8) / 6); dn = ss((f - CUT0 - 1) / 6); jaw = f >= JAW; J = ss((f - JAW) / 4)
    kq = f - CUT1 - 3; hR = V(KNIFE.location) + KNIFE.rotation_euler.to_matrix() @ V((0.03, 0, 0)) + V((0, -0.012, 0.012)); hR = mix(hR, V((cx - 0.31, cy - 0.12, 1.02 - 0.02 * math.sin(f * 0.8))), ss((kq - 12) / 6))
    shr = V((cx + 0.30, cy - 0.12, 1.02 + 0.02 * math.sin(f * 0.8) * J)); tab = V((cx + 0.17, cy - 0.21, 0.70)); hL = mix(V((cx + 0.23, cy - 0.10, 0.70)), shr, J)
    hop = 0.045 * math.sin(math.pi * max(0, min(1, (f - JAW) / 8)))
    CL.z += hop * 0.0
    CL.pose(f, "skeptical" if f < CUT0 - 6 else "angry" if f < CUT1 + 2 else "confused" if not jaw else "shock", nb=jaw, armL=hL, armR=hR, look=-1 if f < SAME + 20 else 0, head_yaw=key(f, ((BUT, -0.25), (CUT0, -0.35), (SAME, -0.45), (SAME + 14, -0.40), (SAME + 17, -0.40), (SAME + 23, 0.10)))[0], head_nod=key(f, ((BUT, 0.08), (CUT0 - 2, 0.0), (CUT1, 0.24), (JAW - 1, 0.24), (JAW + 3, -0.06), (JAW + 9, 0.10), (SAME + 23, 0.0)))[0],
            lean=0.10 * dn * (1 - J) + 0.02, bob=-0.03 * dn * (1 - J), squash=1 + 0.05 * math.sin(math.pi * max(0, min(1, (f - JAW) / 8))), head_tilt=0.03 * math.sin(f * 0.9) * J * math.exp(-max(0, f - JAW) / 18))
    CL.ch.head.scale = (1 - 0.05 * J, 1, 1 + 0.07 * J + 0.07 * math.sin(math.pi * max(0, min(1, (f - JAW) / 7))))
    if kq < 12: grip(CL, "clerk3", f, "R", hR)
    # ---- bob and ann watch from behind
    for a, x, y, yw, t in ((BO, -0.62, 0.72, 12, 12), (AN, -0.08, 1.12, -4, 15)):
        s = ss((f - SAME - t) / 4); a.at(x, y, yw); w_ = 0.02 * math.sin(f * 0.7 + t) * s; a.pose(f, ("skeptical" if a is BO else "smile") if f < CUT1 + 2 else "confused" if f < SAME + t else "shock", armL=mix(rest(a, "L"), wp(a, (0.32, -0.08, 1.0 + w_)), s), armR=mix(rest(a, "R"), wp(a, (-0.32, -0.08, 1.0 - w_)), s), look=0, lean=0.10 * ss((f - CUT1) / 6) * (1 - s), head_nod=0.10 * (1 - s), bob=0.02 * s)
    for i, (x, z, t) in enumerate(((PX["Y"] - 0.13, 0.42, 3), (PX["G"] + 0.12, 0.50, 5), (-0.315, 0.62, 7))): pop(i, V((x, PY - 0.10, TZ3 + z)), f, SAME + t, 0.07, 13)

# ================================================================ story
KICKS += [(JUNK, 0.7), (CUT1, 0.8)]
SHOTS = [(F0, 0, BACK, (0.22, -4.75, 1.75), (0.0, 0.0, 0.96), 55, (-0.10, -4.0, 1.55), (0.0, -0.15, 0.86), 53.5, -0.6, 3.2, V((0, -0.3, 1.0)), 0.35),
         (BACK, 0, BUT, (-0.40, -4.35, 1.75), (-0.05, 0.0, 0.88), 56, (0.30, -4.00, 1.72), (-0.05, -0.1, 0.82), 55, 0.8, 3.2, V((0, -0.3, 0.9)), 0.2),
         (BUT, 0, END, (-0.20, -2.90, 1.85), (-0.08, 0.0, 0.76), 52, (0.02, -2.42, 1.80), (-0.08, 0.0, 0.76), 52, -0.8, 3.2, V((-0.1, -0.1, 0.9)), 0.3)]
def anim(f):
    s = 1 if f < BACK else 2 if f < BUT else 3
    for o in SET1: show(o, s == 1)
    for o in SET2: show(o, s == 2)
    for o in SET3 + list(HALF.values()) + [KNIFE]: show(o, s == 3)
    show(PAD, s == 1)
    for o in DESKP: o.hide_render = True
    for o in STARS: o.scale = (0,) * 3
    for o in RETP: o.hide_render = True
    CL.ch.head.scale = (1, 1, 1)
    for a, w in ((AN, (1, 3)), (ED, (2,)), (CA, (1, 2)), (DO, (1, 2)), (BO, (1, 2, 3))): show(a.ch.root, s in w)
    FAN.rotation_euler = (0, 0, f * 0.21); (shot_hand if s == 1 else shot_back if s == 2 else shot_same)(f); cams(f, SHOTS)
def drop_unseen():
    """static props that no camera position ever sees only cost line-drawing time: take them out once, before the first frame"""
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); keep = set(); rig = {q for a in CAST for q in (a.ch.root, *a.ch.root.children_recursive)}
    st = [o for o in bpy.data.objects if o.type == "MESH" and o not in rig and not o.name.startswith(("fan", "st", "pad", "scr")) and any(c.name in ("world", "noline") for c in o.users_collection)]
    st = [o for o in st if o not in RETP and o not in DESKP]; pts = {o: [o.matrix_world @ V(b) for b in o.bound_box] for o in st}
    for f in range(F0, END + 1, 4):
        cams(f, SHOTS)
        for o in st:
            if o in keep: continue
            q = [wv(sc, cam, p) for p in pts[o]]
            if any(p.z <= 0 for p in q) or (max(p.x for p in q) > -0.06 and min(p.x for p in q) < 1.06 and max(p.y for p in q) > -0.06 and min(p.y for p in q) < 1.06): keep.add(o)
    own = {q for g in SET1 + SET2 + SET3 + list(HALF.values()) + [KNIFE] for q in (g, *g.children_recursive)}; gone = [o for o in st if o not in keep and o not in own]
    print("unseen props removed:", len(gone), sorted({o.name for o in gone})[:60], flush=True)
    for o in gone: bpy.data.objects.remove(o)
drop_unseen()
if os.environ.get("POLY"): dg = bpy.context.evaluated_depsgraph_get(); print("POLY", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH" and o.users_scene))
if __name__ == "__main__": run(anim)
