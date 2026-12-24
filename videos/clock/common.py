# Shared pieces for the clock Short. Everything of ../bakersdozen/common.py (engine in ../jeans/common.py, box() and hats in ../trafficlight/common.py) plus clocks and the shadow stick.
# A scene file does:   import os; os.environ["BLIGHT"] = "day"   # day | golden | interior
#                      from common import *   ... set, cast, props ...   def anim(f): ...; cams(f, SHOTS)     run(anim, soft={objects reshaped every frame})
# Render: python scene_x.py <out_dir> <a-b | list> [scale]        PREVIEW=1 = fast, no ink; SKIP=1 = resume
import os, sys, importlib.util as _iu
_h = os.path.dirname(os.path.abspath(__file__)); _s = _iu.spec_from_file_location("bd_common", os.path.join(_h, "..", "bakersdozen", "common.py")); BD = _iu.module_from_spec(_s); sys.modules["bd_common"] = BD; _s.loader.exec_module(BD)
globals().update({k: v for k, v in vars(BD).items() if not k.startswith("__") and k not in ("_h", "_s", "_iu")}); HERE = _h
CREAM = soft("ckcream", "#fff3d6", shade=(.80, .74, .86), lo=0., hi=1.2); BRS = soft("ckbrass", "#f0b83c", shade=(.72, .48, .46), lo=0., hi=1.25, gloss=.5); CINK = tc("#2a2338"); SHD = T.flat("ckshade", "#34406e", 1.0)
STONE = soft("ckstone", "#b9b3c4", shade=(.62, .58, .78), lo=0., hi=1.2)

# ------------------------------------------------ clocks
def glyph(name, txt, size, mat, depth=.012):
    """upright 3D lettering, front to -y, centred on its origin"""
    cu = bpy.data.curves.new(name + "_c", "FONT"); cu.body = txt; cu.size = size; cu.extrude = depth / 2; cu.offset = size * .032; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.resolution_u = 5
    t = bpy.data.objects.new(name + "_t", cu); bpy.context.scene.collection.objects.link(t); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]; c = V(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, 0))
    for v in bm.verts: p = v.co - c; v.co = V((p.x, -p.z, p.y))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, "noline", smooth=False)
def pt(a, r, y=0.0):
    """point on a dial: angle a in radians, CLOCKWISE from 12 as the viewer sees it (viewer on the -y side)"""
    return V((math.sin(a) * r, y, math.cos(a) * r))
ROMAN = ("XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI")
class Dial:
    """clock face, front to -y, root in the middle, radius r. numbers: "arabic" | "roman" | None. mirror=True puts 1 to the LEFT of 12 (the Bolivian clock; digits themselves stay readable).
    set(hour_angle, minute_angle) in radians clockwise as seen from the front; time(h) sets both hands for h hours (decimal), backwards on a mirrored dial. hh / mh are the hands; tip(which) = world point of a hand's tip."""
    def __init__(s, name="dl", r=.5, numbers="arabic", mirror=False, rim=BRS, face=CREAM, hand=CINK, depth=.10, minute=True):
        s.root = _em(name); s.r = r; s.mirror = mirror; X = (math.pi / 2, 0, 0); P_ = []
        P_.append((_cyl(name + "_f", r * .97, depth, (0, depth / 2, 0), face, X), 0)); P_.append((torus(name + "_rm", r, r * .085, (0, .01, 0), X, rim, c="noline", seg=64, rs=12), .009))
        for i in range(12):
            a = i * math.tau / 12 * (-1 if mirror else 1); big = i % 3 == 0; w = r * (.045 if big else .025); q = box(f"{name}_k{i}", w, .012, r * (.12 if big else .08), pt(a, r * .83, -.008), hand); q.rotation_euler = (0, a, 0); P_.append((q, 0))
            if numbers: g = glyph(f"{name}_n{i}", str(i or 12) if numbers == "arabic" else ROMAN[i], r * (.25 if numbers == "arabic" else .19), hand); g.location = pt(a, r * .63, -.010); P_.append((g, 0))
        for o, ol in P_: o.parent = s.root; _hull(o, ol, taper=0.0) if ol else None
        s.hh = s._hand(name + "_hh", r * .46, r * .075, hand, -.030); s.mh = s._hand(name + "_mh", r * .74, r * .050, hand, -.050) if minute else None
        c = _cyl(name + "_pin", r * .07, .05, (0, -.055, 0), rim, X); c.parent = s.root; _hull(c, .005, taper=0.0); s.set(0, 0)
    def _hand(s, n, L, w, m, y):
        bm = bmesh.new(); P_ = [(-w * .55, -L * .20), (w * .55, -L * .20), (w * .5, L * .55), (w * 1.25, L * .62), (0, L), (-w * 1.25, L * .62), (-w * .5, L * .55)]
        bm.faces.new([bm.verts.new((x, 0, z)) for x, z in P_]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, m, "noline", smooth=False); o.location = (0, y, 0); o.parent = s.root; s.L = getattr(s, "L", {}); s.L[n[-2:]] = L; return o
    def set(s, h, m):
        s.hh.rotation_euler = (0, h, 0)
        if s.mh: s.mh.rotation_euler = (0, m, 0)
    def time(s, h): d = -1 if s.mirror else 1; s.set(d * h / 12 * math.tau, d * h * math.tau)
    def tip(s, which="mh"): o = getattr(s, which); bpy.context.view_layer.update(); return o.matrix_world @ V((0, 0, s.L[which]))
def gear(name, r, n=12, th=.05, mat=None, spokes=4):
    """toothed wheel in the xz plane, front to -y; turn it with rotation_euler.y. Meshing pair: turns opposite ways, speed ratio = tooth ratio"""
    mat = mat or BRS; bm = bmesh.new(); ro = []; ri = []
    for i in range(n * 4): k = r * (1.09 if i % 4 in (0, 1) else .93); a = math.tau * (i + (.15 if i % 4 in (0, 2) else -.15)) / (n * 4); ro.append((math.sin(a) * k, math.cos(a) * k)); ri.append((math.sin(a) * r * .72, math.cos(a) * r * .72))
    Q = [[bm.verts.new((x, y, z)) for x, z in P_] for P_, y in ((ro, -th / 2), (ro, th / 2), (ri, th / 2), (ri, -th / 2))]; N = n * 4
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
        for i in range(N): bm.faces.new((Q[a][i], Q[a][(i + 1) % N], Q[b][(i + 1) % N], Q[b][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline", smooth=False); _hull(o, .006, taper=0.0)
    for i in range(spokes): q = box(f"{name}_s{i}", r * .13, th * .7, r * 1.5, (0, 0, 0), mat); q.rotation_euler = (0, math.pi * i / spokes, 0); q.parent = o
    h = _cyl(name + "_h", r * .17, th * 1.5, (0, 0, 0), mat, (math.pi / 2, 0, 0)); h.parent = o; _hull(h, .004, taper=0.0); return o

# ------------------------------------------------ the stick and its shadow
class Stick:
    """stick in the ground with a drawn shadow, root at ground level. set(a, L): a = compass angle of the shadow in radians, CLOCKWISE SEEN FROM ABOVE, 0 = towards +y; L = length in metres.
    Growing a = northern hemisphere = the way a clock turns; falling a = southern. ring() lays n stones round it. tip() = world point of the shadow's end."""
    def __init__(s, name="sk", h=.95, r=.035):
        s.root = _em(name); s.h = h; k = lathe(name + "_k", [(0, h), (r * .7, h - .02), (r * .8, h * .6), (r * 1.05, h * .3), (r, 0), (0, 0)], OAK, "noline", 14, smooth=True)
        for v in k.data.vertices: v.co.x += .018 * math.sin(v.co.z * 7); v.co.y += .012 * math.sin(v.co.z * 5 + 1)
        k.parent = s.root; k.visible_shadow = False; _hull(k, .007, taper=0.0); [setattr(c, "visible_shadow", False) for c in k.children]
        t = rod(name + "_tw", V((.01, 0, h * .62)), V((.13, -.02, h * .80)), .014, OAK, c="noline"); t.parent = s.root; t.visible_shadow = False
        bm = bmesh.new(); w = r * 1.6; bm.faces.new([bm.verts.new((x, y, 0)) for x, y in ((-w, 0), (w, 0), (w * .9, .93), (w * .45, .99), (0, 1), (-w * .45, .99), (-w * .9, .93))]); s.sh = T.mesh_obj(name + "_sh", bm, SHD, "noline", smooth=False); s.sh.parent = s.root; s.sh.location = (0, 0, .006); s.sh.visible_shadow = False; s.set(0, 1.2)
    def set(s, a, L): s.sh.rotation_euler = (0, 0, -a); s.sh.scale = (1, max(.01, L), 1); s.a, s.Ln = a, L
    def tip(s): bpy.context.view_layer.update(); return s.root.matrix_world @ V((math.sin(s.a) * s.Ln, math.cos(s.a) * s.Ln, .02))
    def ring(s, R=1.45, n=12, k=.085):
        s.stones = []
        for i in range(n): a = math.tau * i / n; b = blob(f"{s.root.name}_st{i}", (k * (1.3 if i % 3 == 0 else 1), k, k * .75), (math.sin(a) * R, math.cos(a) * R, k * .3), STONE, "noline", 700 + i, seg=16, rings=10); b.parent = s.root; _hull(b, .006, taper=0.0); s.stones.append(b)
        return s.stones
class Sun:
    """big cartoon sun, flat side to -y: root moves it, spin(f) turns the rays slowly. Shines by itself, casts nothing"""
    def __init__(s, name="sun", r=.5):
        s.root = _em(name); a = T.flat("sunrim", "#ffb52e", 1.0); b = T.flat("sunface", "#ffe45c", 1.0); s.rays = _em(name + "_r"); s.rays.parent = s.root; X = (math.pi / 2, 0, 0)
        for i in range(12):
            bm = bmesh.new(); q = 1.62 if i % 2 == 0 else 1.40; bm.faces.new([bm.verts.new((x * r, 0, z * r)) for x, z in ((-.20, 1.12), (.20, 1.12), (0, q))]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.02); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{name}_y{i}", bm, a, "noline", smooth=False); o.rotation_euler = (0, math.tau * i / 12, 0); o.parent = s.rays; _hull(o, .012 * r / .5, taper=0.0); o.visible_shadow = False
        for n, q, y, m in (("a", 1.0, 0, a), ("b", .88, -.03, b)): o = _cyl(f"{name}_{n}", r * q, .03, (0, y, 0), m, X); o.parent = s.root; o.visible_shadow = False; _hull(o, .014 * r / .5, taper=0.0) if n == "a" else None
    def spin(s, f): s.rays.rotation_euler = (0, f * .012, 0)

# ------------------------------------------------ recurring cast (use these, do not restyle them)
def kid(name="kd", seed=3): return Act(Char(name, shirt="#ff8a3c", hair="#3a2a30"), seed)                      # today's narrator figure: orange shirt, dark hair
def ancient(name="an", shirt="#c9a06a", hair="#7a4a2a", seed=5, moustache=False): return Act(Char(name, shirt=shirt, hair=hair, moustache=moustache), seed)      # long ago: rough tan tunic; vary tunic and hair
def clockmaker(name="cm", seed=7):
    """medieval European clockmaker: grey moustache, green felt hat, plum tunic, leather apron"""
    a = Act(Char(name, shirt="#7d4a8c", hair="#a9a4b0", hair_style="none", moustache=True), seed); felt_hat(a.ch, "#3f8a5a", "#e0b040"); apron(a.ch, "#b8763a"); return a
def ranger(name="rg", seed=4):
    """Australian: wide brown hat, sand shirt"""
    a = Act(Char(name, shirt="#e0b45a", hair="#5a3a26", hair_style="none"), seed); stetson(a.ch, "#a8683a", "#3a2a2a"); return a
def fitter(name="ft", seed=6):
    """the worker who flips the clock in La Paz: yellow helmet-style cap, blue work shirt"""
    a = Act(Char(name, shirt="#2f7fd0", hair="#2b2430", hair_style="none"), seed); shell_hat(a.ch, "helm", "#ffc928", .30, .10, .16, 1.10, gloss=.4); return a
def local(name="lc", shirt="#e2466a", hair="#2b2430", seed=8): return Act(Char(name, shirt=shirt, hair=hair), seed)      # passers-by, vary the shirts
