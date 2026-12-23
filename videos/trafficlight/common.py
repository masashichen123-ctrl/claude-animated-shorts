# Shared pieces for the traffic light Short. The engine (Act, Walk, cams, KICKS, lathe, loft, patch, run ...) is ../jeans/common.py: read its header and helpers.
# A scene file does:   import os; os.environ["BLIGHT"] = "day"   # day | golden | interior
#                      from common import *   ... set, cast, props ...   def anim(f): ...; cams(f, SHOTS)     run(anim, soft={objects reshaped every frame})
# Render: python scene_x.py <out_dir> <a-b | list> [scale]        PREVIEW=1 = fast, no ink; SKIP=1 = resume
import os, sys, importlib.util as _iu
_h = os.path.dirname(os.path.abspath(__file__)); _s = _iu.spec_from_file_location("jeans_common", os.path.join(_h, "..", "jeans", "common.py")); J = _iu.module_from_spec(_s); sys.modules["jeans_common"] = J; _s.loader.exec_module(J)
globals().update({k: v for k, v in vars(J).items() if not k.startswith("__")}); HERE = _h
INKF = T.flat("limb_ink", INK)
ON = {"red": "#ff2b2b", "yellow": "#ffd21f", "green": "#19e36b", "white": "#fffdf0"}; OFF = {"red": "#6e2233", "yellow": "#7a5a22", "green": "#1d5a48", "white": "#8f8f9c"}
LIT = {k: T.flat("lit_" + k, v) for k, v in ON.items()}; DIM = {k: T.flat("dim_" + k, v) for k, v in OFF.items()}; GLEAM = T.flat("gleam", "#ffffff")
CASE = soft("sigcase", "#2f3350", shade=(0.55, 0.52, 0.80), lo=0.0, hi=1.3, gloss=0.4); PLATE = soft("sigplate", "#ffc22e", shade=(0.72, 0.52, 0.46), lo=0.0, hi=1.2)
NAVY = "#2c4a8f"; BRASS = GOLD
def _slot(o, m): o.data.materials[0] = m
def box(name, sx, sy, sz, loc, mat, bev=0.0, c="noline"):
    bm = T.bm_box(sx, sy, sz)
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=3, affect="EDGES", profile=.5)
    o = T.mesh_obj(name, bm, mat, c, smooth=False); o.location = loc; return o
def visor(name, r, d, mat):
    """sun hood over a lens: open half tube, axis along -y"""
    bm = bmesh.new(); n = 18; R = []
    for i in range(n + 1):
        a = math.pi * (-.08 + 1.16 * i / n); k = math.sin(max(0, min(math.pi, a))); R.append([bm.verts.new((q * math.cos(a), -y, q * math.sin(a))) for q, y in ((r, 0), (r, d * (.45 + .55 * k)), (r * 1.10, d * (.45 + .55 * k)), (r * 1.10, 0))])
    for p, q in zip(R, R[1:]):
        for i in range(3): bm.faces.new((p[i], p[i + 1], q[i + 1], q[i]))
    for e in (R[0], R[-1]): bm.faces.new(e)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, "noline")
class Light:
    """three-colour traffic light, red on top, front to -y, root in the middle; about 0.40 x 0.98 at s=1. set("red") / set("green", "yellow") / set() = all dark.  lens["red"] is the glass object, pos["red"] its local place"""
    def __init__(s, name="tl", k=1.0, plate=True):
        s.root = _em(name); P_ = []; s.lens = {}; s.pos = {}
        if plate: P_.append((box(name + "_pl", .46, .03, 1.02, (0, .055, 0), PLATE, .012), .008))
        P_.append((box(name + "_b", .34, .17, .90, (0, 0, 0), CASE, .035), .008))
        for z, c in ((.285, "red"), (0, "yellow"), (-.285, "green")):
            P_.append((_cyl(f"{name}_r{c}", .124, .02, (0, -.088, z), INKF, (math.pi / 2, 0, 0)), 0))
            l = lathe(f"{name}_l{c}", [(0, .030), (.05, .026), (.085, .014), (.110, 0), (0, 0)], DIM[c], "noline", 36, smooth=True); l.rotation_euler = (math.pi / 2, 0, 0); l.location = (0, -.096, z); P_.append((l, 0)); s.lens[c] = l; s.pos[c] = V((0, -.10, z)) * k
            g = lathe(f"{name}_g{c}", [(0, .004), (.017, 0), (0, 0)], GLEAM, "noline", 16); g.scale = (1.5, .8, 1); g.rotation_euler = (math.pi / 2, .6, 0); g.location = (-.045, -.127, z + .045); P_.append((g, 0))
            h = visor(f"{name}_v{c}", .122, .15, CASE); h.location = (0, -.08, z); P_.append((h, .006))
        for o, ol in P_:
            o.parent = s.root
            if ol: _hull(o, ol, taper=0.0)
        s.root.scale = (k, k, k)
    def set(s, *on):
        for c, l in s.lens.items(): _slot(l, LIT[c] if c in on else DIM[c])
class Lamp:
    """1800s railway signal lantern, front to -y, root in the middle of the glass; about 0.40 wide at s=1. glass(c) = coloured glass in the frame; glass(None) = empty frame, only the plain white flame light.
    disc is the loose glass with its own thin rim: parent it back or animate it falling by hand (set disc.parent = None and place it in world space)"""
    def __init__(s, name="lamp", k=1.0, col="#30355a"):
        s.root = _em(name); m = soft("lamp" + col[1:], col, shade=(0.55, 0.52, 0.80), lo=0.0, hi=1.3, gloss=0.4); X = (math.pi / 2, 0, 0)
        P_ = [(box(name + "_b", .34, .26, .40, (0, .15, 0), m, .03), .008), (lathe(name + "_c", [(0, .15), (.05, .15), (.06, .10), (.12, .09), (.20, 0), (0, 0)], m, "noline", 28), .008), (torus(name + "_h", .06, .010, (0, .15, .385), (math.pi / 2, 0, 0), IRONP, c="noline", seg=24), .004),
              (_cyl(name + "_w", .128, .02, (0, .012, 0), LIT["white"], X), 0), (torus(name + "_f", .142, .022, (0, 0, 0), X, BRASS, c="noline", seg=40, rs=10), .006)]
        P_[1][0].location = (0, .15, .20); s.disc = _em(name + "_disc"); s.g = lathe(name + "_g", [(0, .030), (.07, .024), (.105, .010), (.126, 0), (0, 0)], LIT["red"], "noline", 40, smooth=True); s.g.rotation_euler = X; s.g.parent = s.disc
        q = torus(name + "_gr", .126, .008, (0, 0, 0), X, IRONP, c="noline", seg=40, rs=8); q.parent = s.disc; _hull(q, .003, taper=0.0)
        g = lathe(name + "_gl", [(0, .004), (.018, 0), (0, 0)], GLEAM, "noline", 16); g.scale = (1.6, .8, 1); g.rotation_euler = (math.pi / 2, .6, 0); g.location = (-.05, -.030, .05); g.parent = s.disc; s.disc.location = (0, -.012, 0); s.disc.parent = s.root; s.parts = [s.g, q, g, *q.children]
        for o, ol in P_: o.parent = s.root; _hull(o, ol, taper=0.0) if ol else None
        s.root.scale = (k, k, k)
    def glass(s, c):
        for o in s.parts: o.hide_render = c is None
        if c: _slot(s.g, LIT[c])
def gleamstar(name, col="#fff6c8"): return star(name, col)

# ------------------------------------------------ recurring cast: use these, do not restyle them
def _tor(ch):
    bv = BVHTree.FromBMesh(C._bean_bm(C.TOR_RX, C.TOR_RY, C.TOR_RZ)); return lambda x, z: (bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0] or V((0, -.05, 0))).y
def uniform(ch, belt="#231f33"):
    """double row of brass buttons and a belt with a buckle"""
    fr = _tor(ch); o = patch(ch.name + "_ub", [(-.122, .122, -.055), (-.122, .122, -.092)], fr, .007, soft("ubelt" + belt[1:], belt), n=20); o.parent = ch.torso
    b = box(ch.name + "_ubk", .042, .012, .040, (0, fr(0, -.073) - .013, -.073), BRASS); b.parent = ch.torso; _hull(b, .003, taper=0.0)
    for sx in (-1, 1):
        for i in range(3):
            z = .12 - i * .055; q = _cyl(f"{ch.name}_bt{sx}{i}", .0105, .010, (sx * .036, fr(sx * .036, z) - .004, z), BRASS, (math.pi / 2, 0, 0)); q.parent = ch.torso; _hull(q, .0025, taper=0.0)
def badge(ch, z, y, r=.034):
    o = star(ch.name + "_bdg", "#ffd23f"); d = max(o.dimensions) or 1; o.scale = (r * 2 / d,) * 3; o.location = (0, y, z); o.parent = ch.head; return o
def bobby_hat(ch, col=NAVY):
    """tall rounded London police helmet with a short brim and a brass plate"""
    m = soft("bobby", col, shade=(0.55, 0.52, 0.80), lo=0.0, hi=1.4, gloss=0.35); z0 = RZ * .48; H = RZ * 1.18
    p = [(0, H)] + [(RX * .97 * math.sin(a) ** .82, H * math.cos(a) ** .80) for a in [math.pi / 2 * i / 12 for i in range(2, 12)]] + [(RX * .98, .02), (RX * 1.20, -.012), (RX * 1.22, -.026), (RX * .96, -.022), (0, -.022)]
    o = lathe(ch.name + "_bh", p, m, "chars", 48, smooth=True); o.scale.y = 1.02; o.location = (0, .012, z0); _add(ch, o)
    b = lathe(ch.name + "_bhb", [(RX * .965, .022), (RX * 1.01, .022), (RX * .99, .050), (RX * .945, .050)], soft("bobbyb", "#1c2140"), "chars", 48); b.scale.y = 1.02; b.location = (0, .012, z0); _add(ch, b, 0)
    k = lathe(ch.name + "_bhk", [(0, .05), (.018, .045), (.026, .02), (.018, 0), (0, 0)], BRASS, "chars", 20, smooth=True); k.location = (0, .012, z0 + H - .004); _add(ch, k, .004)
    q = _cyl(ch.name + "_bhp", .044, .014, (0, 0, 0), BRASS, (math.pi / 2 - .22, 0, 0), "chars"); q.location = (0, -RY * 1.00, z0 + H * .42); _add(ch, q, .005)
def peak_cap(ch, col=NAVY, band="#1c2140", peak="#1f1b2b", brass=True):
    """flat topped cap with a shiny peak: American policeman, railway man"""
    n = ch.name; m = soft("cap" + col[1:], col, shade=(0.55, 0.52, 0.80), lo=0.0, hi=1.4, gloss=0.2); z0 = RZ * .50
    o = lathe(n + "_cp", [(0, .150), (RX * .80, .146), (RX * 1.16, .128), (RX * 1.20, .108), (RX * .98, .046), (RX * .97, -.012), (0, -.012)], m, "chars", 48, smooth=True); o.rotation_euler = (.10, 0, 0); o.location = (0, .012, z0); _add(ch, o)
    b = lathe(n + "_cpb", [(RX * .965, -.008), (RX * 1.015, -.008), (RX * 1.015, .046), (RX * .97, .046)], soft("capb" + band[1:], band), "chars", 48); b.rotation_euler = (.10, 0, 0); b.location = (0, .012, z0); _add(ch, b, 0)
    bm = bmesh.new(); N = 24; R = []
    for i in range(N + 1):
        a = math.pi * (1.10 + .80 * i / N); w = math.sin(math.pi * i / N) ** .6; R.append([bm.verts.new(((RX * (.96 + u * .36 * w)) * math.cos(a), (RY * (.98 + u * .52 * w)) * math.sin(a), -.004 - .050 * u * w)) for u in (0, .5, 1)])
    for p, q in zip(R, R[1:]):
        for i in range(2): bm.faces.new((p[i], p[i + 1], q[i + 1], q[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    v = T.mesh_obj(n + "_cpv", bm, soft("peak" + peak[1:], peak, gloss=.8), "chars"); v.location = (0, .012, z0); _add(ch, v)
    if brass: q = _cyl(n + "_cpk", .036, .014, (0, 0, 0), BRASS, (math.pi / 2 + .45, 0, 0), "chars"); q.location = (0, -RY * 1.16, z0 + .078); _add(ch, q, .005)
def scarf(ch, col="#e23b3b"):
    """knotted neckerchief"""
    fr = _tor(ch); m = soft("scarf" + col[1:], col); o = patch(ch.name + "_sc", [(-.085, .085, .165), (-.060, .060, .130), (-.028, .028, .095), (-.004, .004, .070)], fr, .012, m); o.parent = ch.torso; _hull(o, .005, taper=0.0)
def hero(name="hr", seed=3):
    """today's driver: chestnut hair, orange sweater"""
    return Act(Char(name, shirt="#ff8a2b", hair="#5a2f22"), seed)
def engineer(name="en", seed=5, shirt="#3f74c9", cap="#5b86d6", moustache=True):
    """1800s train driver: blue work cap, red neckerchief, big moustache"""
    a = Act(Char(name, shirt=shirt, hair="#6a4528", hair_style="none", moustache=moustache), seed); peak_cap(a.ch, cap, "#2b3a78", "#2b3a78", brass=False); scarf(a.ch); return a
def signalman(name="sm", seed=8):
    """railway signalman: green waistcoat, dark cap with a brass plate"""
    a = Act(Char(name, shirt="#2f9d72", hair="#2b211e", hair_style="none"), seed); peak_cap(a.ch, "#6a3d7c", "#3b2350", "#241a35"); return a
def bobby(name="bb", seed=2):
    """London policeman of 1868: tall helmet, navy coat, brass buttons, moustache"""
    a = Act(Char(name, shirt=NAVY, hair="#7a4a2a", hair_style="none", moustache=True), seed); bobby_hat(a.ch); uniform(a.ch); return a
def potts(name="wp", seed=6):
    """William Potts, Detroit policeman of 1920: peaked cap, navy coat, brass buttons"""
    a = Act(Char(name, shirt=NAVY, hair="#2b211e", hair_style="none"), seed); peak_cap(a.ch); uniform(a.ch, "#5a3422"); return a
def gent(name="gt", seed=4, shirt="#8a3f9a", hat="#4a3a52", band="#e23b3b", moustache=True):
    """Victorian passer-by or passenger in a bowler; vary the colours"""
    a = Act(Char(name, shirt=shirt, hair="#4a2f22", hair_style="none", moustache=moustache), seed); bowler(a.ch, hat, band); return a
