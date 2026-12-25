# Shared engine for the jeans Short. A scene file does:
#   import os; os.environ["BLIGHT"] = "day"        # day | golden | interior
#   from common import *
#   ... build the set, characters, props ...
#   def anim(f): ... pose everything for frame f, then cams(f, SHOTS)
#   run(anim, soft={objects reshaped every frame})
# Render: python scene_x.py <out_dir> <a-b | list> [scale]        PREVIEW=1 = fast, no ink; SKIP=1 = resume
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "barber3d"))
out_dir, spec = sys.argv[1:3]; os.environ["BSCALE"] = sys.argv[3] if len(sys.argv) > 3 else "1.0"
frames = list(range(int(spec.split("-")[0]), int(spec.split("-")[1]) + 1)) if "-" in spec else [int(x) for x in spec.split(",")]
os.makedirs(out_dir, exist_ok=True)
from sets import *; from cast3d import *; import char3d as C; from mathutils import Euler, Matrix; from mathutils.bvhtree import BVHTree
from cast3d import _em, _p, _hull, _add, RX, RY, RZ, INK, OUTLINE, soft
D2 = math.radians; V = Vector

# ------------------------------------------------ helpers
def blink(f, seed, off=False): return 0 if off else (1 if (f + seed * 37) % 74 in (0, 1, 2) else 0)
class Act:
    """keeps where a character stands so world-space hand targets can be converted"""
    def __init__(s, ch, seed): s.ch = ch; s.seed = seed; s.x = s.y = s.yaw = s.z = 0
    def at(s, x, y, yaw, z=0.0): s.x, s.y, s.yaw, s.z = x, y, D2(yaw), z; return s
    def loc(s, p): q = to_local(s.x, s.y, s.yaw, p); q.z -= s.z; return tuple(q)
    def pose(s, f, expr="neutral", armL=None, armR=None, look=0, nb=False, breathe=True, **k):
        L = lambda a: None if a is None else (s.loc(a) if isinstance(a, V) else a)
        k.setdefault("bob", 0.005 * math.sin(f * 0.075 + s.seed) if breathe else 0)
        s.ch.pose(s.x, s.y, yaw=s.yaw, z=s.z, expr=expr, blink=blink(f, s.seed, nb or expr in ("shock", "grin", "laugh", "pained", "happy")), look=look, armL=L(armL), armR=L(armR), **k)
    def hide(s): s.ch.pose(0, 0, z=-20)
REST = {"L": V((0.18, 0.0, 0.52)), "R": V((-0.18, 0.0, 0.52))}
SIT = ((0.085, -0.30, 0.012), (-0.085, -0.30, 0.012))
class Walk:
    def __init__(s, pts, f0, f1, stride=0.33):
        s.p = [V((*q, 0)) for q in pts]; s.f0, s.f1 = f0, f1; s.cl = [0.0]
        for a, b in zip(s.p, s.p[1:]): s.cl.append(s.cl[-1] + (b - a).length)
        s.L = s.cl[-1]; s.n = max(1, round(s.L / (2 * stride))); s.st = s.L / (2 * s.n)
        v = [max(0.0, min(1.0, i / 200 / 0.12, (1 - i / 200) / 0.16)) for i in range(201)]; s.g = [0.0]
        for i in range(1, 201): s.g.append(s.g[-1] + (v[i] + v[i - 1]) / 2)
    def dist(s, f):
        x = max(0.0, min(1.0, (f - s.f0) / (s.f1 - s.f0))) * 200; i = min(199, int(x)); return s.L * (s.g[i] + (s.g[i + 1] - s.g[i]) * (x - i)) / s.g[-1]
    def pos(s, d):
        for i in range(len(s.p) - 1):
            if d <= s.cl[i + 1] or i == len(s.p) - 2: return s.p[i].lerp(s.p[i + 1], (d - s.cl[i]) / max(1e-6, s.cl[i + 1] - s.cl[i]))
    def go(s, act, f, yaw_end=None, yaw0=None, turn=8, **k):
        """yaw in degrees at the end; feet stay planted"""
        d = s.dist(f); p = s.pos(d); a, b = s.pos(max(0, d - 0.12)), s.pos(min(s.L, d + 0.12)); w = math.degrees(math.atan2(b.x - a.x, -(b.y - a.y)))
        y = w
        if yaw0 is not None and f < s.f0 + turn: y = lerp(yaw0, w, ss((f - s.f0) / turn))
        if yaw_end is not None:
            dy = (yaw_end - w + 180) % 360 - 180; y = y + dy * ss((f - s.f1 + turn * 0.6) / turn)
        act.at(p.x, p.y, y); st = ((0.085, 0, 0), (-0.085, 0, 0)); ph = d / (2 * s.st)
        lg = [V(q) for q in walk_feet(ph, s.st, 0.085)]; m = min(ss((f - s.f0) / 4), 1 - ss((f - s.f1) / 4)); lg = [tuple(V(b_).lerp(a_, m)) for a_, b_ in zip(lg, st)]
        sw = 0.11 * math.sin(ph * 2 * math.pi) * m
        k.setdefault("armL", (0.175, sw, 0.53)); k.setdefault("armR", (-0.175, -sw, 0.53))
        act.pose(f, legs=lg, bob=0.016 * abs(math.sin(ph * 2 * math.pi)) * m, lean=0.05 * m, **k)
def rib_face(): return cam.matrix_world.translation
def kick(f, f0, g=1.0): n = f - f0; return g * (1 if n % 2 else -1) * (1 - n / 7) ** 1.5 if 0 <= n < 7 else 0.0
KICKS = []      # scene files append (frame, strength) for a camera hit
LENS = lambda fov: 12 / math.tan(math.radians(fov) / 2)
def cams(f, shots):
    """shots: (f_start, blend_frames, f_end, posA, lookA, fovA, posB, lookB, fovB, roll_deg, fstop, focus(point fn), ease)"""
    def ev(s, f):
        u = max(0.0, min(1.0, (f - s[0]) / max(1, s[2] - s[0]))); e = s[12] if len(s) > 12 else 0.45
        k = e * eo(u, 3) + (1 - e) * u
        return [V(s[3]).lerp(V(s[6]), k), V(s[4]).lerp(V(s[7]), k), lerp(s[5], s[8], k), s[9] * (1 + 0.25 * u), s[10], V(s[11]() if callable(s[11]) else s[11])]
    i = max(j for j, s in enumerate(shots) if f >= s[0] or j == 0); c = ev(shots[i], f)
    if shots[i][1] and f < shots[i][0] + shots[i][1] and i:
        a = ev(shots[i - 1], f); w = ss((f - shots[i][0]) / shots[i][1]); c = [x.lerp(y, w) if isinstance(x, V) else lerp(x, y, w) for x, y in zip(a, c)]
    p, t, fov, roll, fs, foc = c; a = sum(kick(f, *q) for q in KICKS); t = t + V((0.012, 0, 0.018)) * a * (t - p).length * 0.35
    T.aim(cam, p, t, roll=D2(roll + a * 0.4), lens=LENS(fov), focus=(foc - p).length, fstop=fs); bpy.context.view_layer.update()
def head(a): return head_c(a.ch)


# ------------------------------------------------ recurring cast and props: use these, do not restyle them
def lathe(name, prof, mat, c=W, seg=24, smooth=False):
    """surface of revolution about z from (radius, z) points"""
    bm = bmesh.new(); m = len(prof); rows = [[bm.verts.new((r * math.cos(math.tau * (i + .5) / seg), r * math.sin(math.tau * (i + .5) / seg), z)) for r, z in prof] for i in range(seg)]
    for i in range(seg):
        a, b = rows[i], rows[(i + 1) % seg]
        for q in range(m - 1): bm.faces.new((a[q], b[q], b[q + 1], a[q + 1]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c, smooth=smooth)
DENIM = soft("denim", "#3565b8", shade=(0.50, 0.48, 0.72), lo=0.0, hi=1.25); DENIM2 = soft("denim2", "#4a7fd4", shade=(0.50, 0.50, 0.74), lo=0.0, hi=1.25)
STITCH = T.flat("stitch", "#ffb52e"); COPPER = soft("copper", "#e07a3c", shade=(0.62, 0.42, 0.46), lo=0.0, hi=1.15, gloss=0.8)
GOLD = soft("wgold", "#f5b92e", shade=(0.66, 0.46, 0.40), lo=0.0, hi=1.15, gloss=0.7); IRONP = soft("ironp", "#8a93aa", shade=(0.42, 0.42, 0.64), lo=0.0, hi=1.2, gloss=0.6)
WOODP = soft("woodp", "#b9743c", shade=(0.58, 0.44, 0.56), lo=0.0, hi=1.2)
def _cyl(name, r, h, loc, mat, rot=None, c="noline"): return T.cyl(name, r, h, loc, mat, rot=rot or (0, 0, 0), c=c)
def loft(name, rows, mat, c="noline", seg=40, caps=True):
    """closed tube through ellipses (cx, z, rx, ry)"""
    bm = bmesh.new(); R = [[bm.verts.new((x + rx * math.cos(math.tau * i / seg), ry * math.sin(math.tau * i / seg), z)) for i in range(seg)] for x, z, rx, ry in rows]
    for p, q in zip(R, R[1:]):
        for i in range(seg): bm.faces.new((p[i], p[(i + 1) % seg], q[(i + 1) % seg], q[i]))
    if caps: bm.faces.new(R[0]); bm.faces.new(R[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c)
def patch(name, pts, front, off, mat, c="noline", n=10):
    """cloth panel lying on a curved front: pts = outline as (left x, right x, z) rows from top to bottom"""
    bm = bmesh.new(); G = [[bm.verts.new((lerp(x0, x1, i / n), front(lerp(x0, x1, i / n), z) - off, z)) for i in range(n + 1)] for x0, x1, z in pts]
    for p, q in zip(G, G[1:]):
        for i in range(n): bm.faces.new((p[i], q[i], q[i + 1], p[i + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if sum(f.normal.y for f in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    return T.mesh_obj(name, bm, mat, c)
def line(name, pts, front, off, r, mat, c="noline"):
    """raised seam that follows the cloth"""
    q = [V((x, front(x, z) - off, z)) for x, z in pts]; P_ = [rod(f"{name}{i}", a, b, r, mat, c=c) for i, (a, b) in enumerate(zip(q, q[1:]))]; return P_
def jeans(name="jn", s=1.0, rivets=True, tiny=True, crotch=False):
    """blue jeans standing/hanging upright, front to -y. Root = middle of the waist. Height 1.0*s, waist about 0.46*s wide. The tiny pocket sits inside the wearer's right (-x) front pocket.
    returns (root, points) with points = local positions: tiny, pocketL, pocketR, crotch, knee"""
    root = _em(name); INKM = T.flat("limb_ink", INK); P_ = []
    HZ = [(0, .225, .105), (-.06, .232, .110), (-.14, .248, .118), (-.24, .254, .120), (-.30, .236, .108)]
    lg = [[(sx * .112, -.22, .122, .104), (sx * .122, -.34, .126, .103), (sx * .128, -.55, .108, .092), (sx * .134, -.80, .100, .086), (sx * .138, -.965, .104, .090)] for sx in (-1, 1)]
    body = bmesh.new()                      # hips and legs melted into one cloth surface
    for i, rows in enumerate([[(0, z, a, b) for z, a, b in HZ], *lg]):
        t_ = loft(f"{name}_tmp{i}", rows, DENIM); body.from_mesh(t_.data); bpy.data.objects.remove(t_)
    o = T.mesh_obj(name + "_body", body, DENIM, "noline"); m_ = o.modifiers.new("v", "REMESH"); m_.mode = "VOXEL"; m_.voxel_size = .009; m_.use_smooth_shade = True; q_ = o.modifiers.new("s", "SMOOTH"); q_.iterations = 14; q_.factor = .5
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    if not me.materials: me.materials.append(DENIM)
    b3 = bmesh.new(); b3.from_mesh(me); BV = BVHTree.FromBMesh(b3); b3.free(); P_.append((o, .008))
    for i, sx in enumerate((-1, 1)): P_.append((loft(f"{name}_cuff{i}", [(sx * .138, -.935, .110, .096), (sx * .139, -1.0, .113, .099)], DENIM2), .006))
    def front(x, z):
        h = BV.ray_cast(V((x, -1, min(z, -.012))), V((0, 1, 0)))[0]; return h.y if h else -.02
    P_.append((loft(f"{name}_wb", [(0, .035, .226, .108), (0, -.030, .234, .115)], DENIM2), .006))
    for z in (.024, -.020): P_ += [(o, 0) for o in line(f"{name}_ws{z}", [(-.20 + .04 * i, z) for i in range(11)], front, .0125, .0016, STITCH)]
    P_ += [(o, 0) for o in line(name + "_fly", [(0, -.03), (0, -.26)], front, .001, .0024, INKM)]
    P_ += [(o, 0) for o in line(name + "_flys", [(.036, -.03), (.036, -.15), (.026, -.19), (.004, -.215)], front, .002, .0018, STITCH)]
    bt = _cyl(name + "_btn", .017, .012, (0, front(0, 0) - .014, .002), COPPER, (math.pi / 2, 0, 0), "noline"); P_.append((bt, .003))
    mouth = [(.098, -.030), (.104, -.062), (.128, -.090), (.164, -.106), (.205, -.110), (.238, -.110)]
    for i, sx in enumerate((-1, 1)):
        P_ += [(o, 0) for o in line(f"{name}_pk{i}", [(sx * x, z) for x, z in mouth], front, .001, .0032, INKM)]
        for g in (.010, .018): P_ += [(o, 0) for o in line(f"{name}_ps{i}{g}", [(sx * (x - g * .8), z - g) for x, z in mouth[:-1]], front, .002, .0015, STITCH)]
        if rivets:
            for q, (x, z) in enumerate(((.088, -.044), (.222, -.122))):
                P_.append((_cyl(f"{name}_rv{i}{q}", .0095, .009, (sx * x, front(sx * x, z) - .003, z), COPPER, (math.pi / 2, 0, -sx * x * 3), "noline"), .0025))
    if tiny:
        t = [(-.206, -.122, -.044), (-.205, -.123, -.066), (-.203, -.124, -.090), (-.200, -.126, -.112), (-.196, -.129, -.128)]
        P_.append((patch(name + "_tpi", [(a - .005, b + .005, z + (.004 if i == 0 else -.005 if i == 4 else 0)) for i, (a, b, z) in enumerate(t)], front, .0035, INKM), 0)); P_.append((patch(name + "_tp", t, front, .0065, DENIM2), 0))
        P_ += [(o, 0) for o in line(name + "_ts", [(-.199, -.050), (-.193, -.122), (-.132, -.122), (-.128, -.050), (-.199, -.050)], front, .0100, .0018, STITCH)]
        for q, x in enumerate((-.202, -.126)): P_.append((_cyl(f"{name}_tr{q}", .0075, .009, (x, front(x, -.05) - .008, -.050), COPPER, (math.pi / 2, 0, .5), "noline"), .002))
    if crotch: P_.append((_cyl(name + "_cr", .012, .012, (0, front(0, -.262) - .004, -.262), COPPER, (math.pi / 2, 0, 0), "noline"), .003))
    for o, ol in P_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    root.scale = (s, s, s)
    f3 = lambda x, z: V((x, front(x, z) - .01, z)) * s
    return root, dict(tiny=f3(-.164, -.085), pocketL=f3(-.17, -.13), pocketR=f3(.17, -.13), crotch=f3(0, -.262), knee=V((-.128, -.09, -.55)) * s)
def wear(ch, tiny=True, belt="#7a4a2c"):
    """denim on a character: lower body in blue with belt, buckle, front seam, tiny pocket and copper rivets"""
    k = 1.045; TC = C.TOR_C; bm = C._bean_bm(C.TOR_RX * k, C.TOR_RY * k, C.TOR_RZ * 1.02); zt = -.035
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, zt), plane_no=(0, 0, 1), clear_outer=True)
    bv = BVHTree.FromBMesh(bm); o = T.mesh_obj(ch.name + "_den", bm, DENIM, "chars"); o.parent = ch.torso; _hull(o, OUTLINE * 0.8)
    def front(x, z): h = bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0]; return h.y if h else 0.0
    P_ = [patch(ch.name + "_blt", [(-.128, .128, zt + .004), (-.128, .128, zt - .014), (-.128, .128, zt - .030)], front, .007, soft("belt" + belt[1:], belt), n=20)]
    P_ += [T.mesh_obj(ch.name + "_bkl", T.bm_box(.034, .010, .032), GOLD, "noline", smooth=False)]; P_[-1].location = (0, front(0, zt - .015) - .012, zt - .014)
    if tiny:
        P_.append(patch(ch.name + "_tpi", [(-.098, -.044, zt - .040), (-.096, -.046, zt - .092)], front, .004, T.flat("limb_ink", INK))); P_.append(patch(ch.name + "_tp", [(-.094, -.048, zt - .044), (-.092, -.050, zt - .088)], front, .007, DENIM2))
        P_ += [_cyl(f"{ch.name}_tr{i}", .0055, .008, (x, front(x, zt - .046) - .008, zt - .046), COPPER, (math.pi / 2, 0, 0), "noline") for i, x in enumerate((-.092, -.050))]
    P_ += line(ch.name + "_sm", [(0, zt - .03), (0, zt - .13)], front, .001, .0022, T.flat("limb_ink", INK))
    for q in P_: q.parent = ch.torso
    return o
def watch(name="wt", r=0.07, broken=False):
    """gold pocket watch, face to -y, root at its centre; ring on top at (0, 0, 1.42 r) for the chain. broken = cracked glass, bent hands, spring popping out"""
    root = _em(name); P_ = []; X = (math.pi / 2, 0, 0); INKM = T.flat("limb_ink", INK)
    P_ += [(_cyl(name + "_c", r, r * .34, (0, 0, 0), GOLD, X, "noline"), .006), (_cyl(name + "_f", r * .84, r * .06, (0, -r * .17, 0), T.flat("wface", "#fff7e2"), X, "noline"), 0), (_cyl(name + "_k", r * .13, r * .24, (0, 0, r * 1.10), GOLD, None, "noline"), .004)]
    ri = torus(name + "_r", r * .20, r * .045, (0, 0, r * 1.40), X, GOLD, c="noline", seg=24, rs=8); P_.append((ri, .003))
    for i in range(12):
        a = math.tau * i / 12; q = lambda k: V((math.sin(a) * r * k, -r * .215, math.cos(a) * r * k)); P_.append((rod(f"{name}_t{i}", q(.62 if i % 3 == 0 else .70), q(.77), r * (.030 if i % 3 == 0 else .018), INKM, c="noline"), 0))
    for i, (a, k) in enumerate((((-.9, .40), (.75, .58)) if not broken else ((2.4, .40), (3.4, .50)))): P_.append((rod(f"{name}_h{i}", V((0, -r * .235, 0)), V((math.sin(a) * r * k, -r * .235, math.cos(a) * r * k)), r * .035, INKM, c="noline"), 0))
    if broken:
        for i, z_ in enumerate((((-.1, .1), (.25, .30), (.30, .62), (.55, .74)), ((-.1, .1), (-.42, .22), (-.55, .50)), ((-.1, .1), (.12, -.30), (.42, -.42), (.50, -.66)), ((-.1, .1), (-.30, -.35), (-.35, -.70)))):
            for j, (a, b) in enumerate(zip(z_, z_[1:])): P_.append((rod(f"{name}_x{i}{j}", V((a[0] * r, -r * .245, a[1] * r)), V((b[0] * r, -r * .245, b[1] * r)), r * .018, INKM, c="noline"), 0))
        sp = [V((r * (.30 + .15 * math.cos(t * .9) + t * .030), -r * (.28 + .10 * math.sin(t * .9)), r * (.35 + t * .060))) for t in range(22)]
        for j, (a, b) in enumerate(zip(sp, sp[1:])): P_.append((rod(f"{name}_sp{j}", a, b, r * .050, IRONP, c="noline"), .0022))
    for o, ol in P_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    return root
class Chain:
    """gold watch chain: call hang(a, b, sag) every frame with world points"""
    def __init__(s, name="ch", n=16, r=.0085):
        s.r = r; s.o = [torus(f"{name}{i}", r, r * .32, (0, 0, 0), (0, 0, 0), GOLD, c="noline", seg=12, rs=6) for i in range(n)]; [_hull(o, .0022, taper=0.0) for o in s.o]
    def hang(s, a, b, sag=.08):
        a, b = V(a), V(b); n = len(s.o); k = max(.6, ((b - a).length + 2.6 * sag * sag / max(.05, (b - a).length)) / n / (2 * s.r) * 1.25)      # links stretch to stay joined
        for i, o in enumerate(s.o):
            u = (i + .5) / n; o.location = a.lerp(b, u) - V((0, 0, sag * 4 * u * (1 - u))); d = (b - a) - V((0, 0, sag * 4 * (1 - 2 * u))); o.scale.x = k; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("X", "Z") @ Euler(((math.pi / 2) * (i % 2) + .4, 0, 0)).to_quaternion()
    def hide(s, h=True):
        for o in s.o: o.hide_render = h; [setattr(q, "hide_render", h) for q in o.children]
def pickaxe(name="pick", L=0.62):
    """root = grip, +Y runs along the handle to the head, points along +-Z of the root"""
    root = _em(name); P_ = [(rod(name + "_h", V((0, -.12, 0)), V((0, L, 0)), .017, WOODP, c="noline"), .006)]
    bm = bmesh.new(); N = 14; W_ = .26; R = []
    for i in range(N + 1):
        t = i / N * 2 - 1; k = max(.10, 1 - abs(t) ** 1.7); y = L - .02 - .07 * t * t; R.append([bm.verts.new((x * .026 * (.45 + .55 * k), y + q * .030 * k, t * W_)) for x, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for p, q in zip(R, R[1:]):
        for i in range(4): bm.faces.new((p[i], p[(i + 1) % 4], q[(i + 1) % 4], q[i]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); P_.append((T.mesh_obj(name + "_b", bm, IRONP, "noline", smooth=False), .006))
    for o, ol in P_: o.parent = root; _hull(o, ol, taper=0.0)
    return root
def hammer(name="hm", L=0.26):
    """root = grip, +Y along the handle, striking face to -Z"""
    root = _em(name); a = rod(name + "_h", V((0, -.05, 0)), V((0, L, 0)), .013, WOODP, c="noline"); b = _cyl(name + "_b", .034, .13, (0, L, 0), IRONP, None, "noline")
    for o in (a, b): o.parent = root; _hull(o, .006, taper=0.0)
    return root
def rivet(name="rv", r=0.03):
    """one copper rivet, head up (+z), stem down; root under the head"""
    root = _em(name); a = lathe(name + "_h", [(0, 0), (r, 0), (r * 1.02, r * .16), (r * .72, r * .42), (0, r * .52)], COPPER, "noline", 24, smooth=True); b = _cyl(name + "_s", r * .36, r * 1.0, (0, 0, -r * .5), COPPER, None, "noline")
    for o in (a, b): o.parent = root; _hull(o, max(.002, r * .10), taper=0.0)
    return root
def stetson(ch, col="#c98d4e", band="#5a2f22"):
    """cowboy hat: tall pinched crown, wide brim rolled up at the sides"""
    m = soft(f"stet_{ch.name}", col, shade=(0.62, 0.50, 0.62), lo=0.0, hi=1.4, gloss=0.2); z0 = RZ * .56
    d = T.mesh_obj(f"{ch.name}_stc", T.bm_sphere(1, 40, 24), m, "chars")
    for v in d.data.vertices:
        x, y, z = v.co; z = max(-.12, z); q = abs(z) ** .55 * (1 if z > 0 else -1); w = 1 - .10 * max(0, z); dent = .20 * math.exp(-(x / .30) ** 2) * max(0, z) ** 2; v.co = V((x * RX * .90 * w * (1 + .10 * max(0, z)), y * RY * .92 * w, (q - dent) * RZ * .92))
    d.location = (0, .012, z0); _add(ch, d)
    bm = bmesh.new(); N = 64; R = []
    for i in range(N):
        a = math.tau * i / N; side = abs(math.cos(a)) ** 2.2; R.append([bm.verts.new(((RX * (.80 + u * .74)) * math.cos(a) * (1 - .10 * side * u), (RY * (.80 + u * .66)) * math.sin(a), RZ * (.05 + .52 * side * u ** 2 - .10 * (1 - side) * u))) for u in (0, .35, .7, 1)])
    for i in range(N):
        for q in range(3): bm.faces.new((R[i][q], R[(i + 1) % N][q], R[(i + 1) % N][q + 1], R[i][q + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.018); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = T.mesh_obj(f"{ch.name}_stb", bm, m, "chars"); o.location = (0, .012, z0 - RZ * .05); _add(ch, o)
    b = lathe(f"{ch.name}_std", [(RX * .885, .004), (RX * .935, .004), (RX * .925, .050), (RX * .87, .050)], soft(f"stetb_{ch.name}", band), "chars", 40); b.scale.y = .975; b.location = (0, .012, z0 + .006); _add(ch, b, 0)
def bowler(ch, col="#4a3a52", band="#c8323a"):
    """round city hat for the businessman"""
    m = soft(f"bow_{ch.name}", col, shade=(0.60, 0.55, 0.78), lo=0.0, hi=1.4, gloss=0.35); z0 = RZ * .56
    o = lathe(f"{ch.name}_bw", [(0, .175), (RX * .45, .168), (RX * .76, .130), (RX * .90, .070), (RX * .92, .012), (RX * 1.22, .022), (RX * 1.27, .034), (RX * 1.24, .008), (RX * .92, -.012), (0, -.012)], m, "chars", 48, smooth=True); o.location = (0, .012, z0); _add(ch, o)
    b = lathe(f"{ch.name}_bwb", [(RX * .90, .016), (RX * .955, .016), (RX * .935, .056), (RX * .88, .056)], soft(f"bowb_{ch.name}", band), "chars", 48); b.location = (0, .012, z0); _add(ch, b, 0)
def tape(ch):
    """yellow measuring tape round the tailor's neck, both ends hanging down the front"""
    bv = BVHTree.FromBMesh(C._bean_bm(C.TOR_RX, C.TOR_RY, C.TOR_RZ)); fr = lambda x, z: (bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0] or V((0, -.05, 0))).y; m = soft("tape", "#ffd23f")
    for i, (sx, zb) in enumerate(((-1, -.08), (1, -.02))):
        o = patch(f"{ch.name}_tape{i}", [(sx * .062 - .013, sx * .062 + .013, z) for z in (.17, .12, .06, 0, zb)], fr, .008, m, n=3); o.parent = ch.torso
        for q in range(5): k = rod(f"{ch.name}_tk{i}{q}", V((sx * .062 - .012, fr(sx * .062, .12 - q * .035) - .010, .12 - q * .035)), V((sx * .062 - .001, fr(sx * .062, .12 - q * .035) - .010, .12 - q * .035)), .0016, T.flat("limb_ink", INK), c="noline"); k.parent = ch.torso
def teen(name="tn", seed=3):
    """today's hero: black hair, yellow T-shirt, blue jeans with the tiny pocket"""
    a = Act(Char(name, shirt="#ffc42e", hair="#2b2430"), seed); wear(a.ch); return a
def miner(name="mn", shirt="#d8463c", hair="#6a4528", seed=1, moustache=True, hat="#8a6a4a"):
    """1870s miner: battered felt hat, work shirt, jeans"""
    a = Act(Char(name, shirt=shirt, hair=hair, hair_style="none", moustache=moustache), seed); felt_hat(a.ch, hat); wear(a.ch, belt="#4a2f22"); return a
def davis(name="jd", seed=5):
    """Jacob Davis, the tailor: brown hair, green waistcoat, moustache, measuring tape"""
    a = Act(Char(name, shirt="#2f9d72", hair="#7a4a2a", moustache=True), seed); tape(a.ch); return a
def levi(name="ls", seed=8):
    """Levi Strauss, the businessman: dark bowler with a red band, plum suit"""
    a = Act(Char(name, shirt="#7a3f8f", hair="#2b211e", hair_style="none"), seed); bowler(a.ch); return a
def cowboy(name="cb", shirt="#d8463c", hat="#c98d4e", hair="#5a3a26", seed=2, moustache=False):
    """cowboy: big hat, jeans; give each one their own shirt and hat colour"""
    a = Act(Char(name, shirt=shirt, hair=hair, hair_style="none", moustache=moustache), seed); stetson(a.ch, hat); wear(a.ch); return a

# ------------------------------------------------ render loop
def slice_long(soft_=()):
    """Freestyle ignores faces that run past the camera as covers, so hidden lines shine through: cut long static pieces across x"""
    n = 0
    for o in list(bpy.data.objects):
        if o in soft_ or o.type != "MESH" or o.parent or any(c.name != "world" for c in o.users_collection): continue
        mw = o.matrix_world; xs = [(mw @ V(b)).x for b in o.bound_box]
        if max(xs) - min(xs) < 1.4 or min(xs) > 4 or max(xs) < -3.4: continue
        bm = bmesh.new(); bm.from_mesh(o.data); inv = mw.inverted(); nrm = (mw.to_3x3().transposed() @ V((1, 0, 0))).normalized()
        for x in (-3.0, -2.2, -1.4, -0.6, 0.2, 1.0, 1.8, 2.6):
            if min(xs) + 0.05 < x < max(xs) - 0.05: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=inv @ V((x, 0, 0)), plane_no=nrm, dist=1e-5)
        bm.to_mesh(o.data); bm.free(); n += 1
    print("sliced", n, flush=True)
def run(anim, soft=(), cut=True):
    bpy.context.view_layer.update()
    if cut: slice_long(soft); bpy.context.view_layer.update()
    PO.setup(sc, float(os.environ["BSCALE"])); sc.eevee.taa_render_samples = int(os.environ.get("SAMPLES", "8"))
    if os.environ.get("FASTINK"): PO.fast_ink(sc)
    if os.environ.get("PREVIEW"):
        sc.render.use_freestyle = False; sc.eevee.taa_render_samples = 3
        ng = sc.compositing_node_group; ao_ = [n for n in ng.nodes if n.bl_idname == "CompositorNodeAlphaOver"][0]
        for l in list(ao_.inputs["Foreground"].links): ng.links.remove(l)
        ao_.inputs["Foreground"].default_value = (0, 0, 0, 0)
    for f in frames:
        fn = os.path.join(out_dir, f"f{f:05d}.png")
        if os.environ.get("SKIP") and os.path.exists(fn): continue
        sc.frame_set(f); anim(f); bpy.context.view_layer.update(); sc.render.filepath = fn + ".tmp.png"
        t0 = time.time(); bpy.ops.render.render(write_still=True); os.replace(fn + ".tmp.png", fn); print("frame", f, round(time.time() - t0, 1), flush=True)
