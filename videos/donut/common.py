# Shared engine for the donut Short. A scene file does:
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
from sets import *; from cast3d import *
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
def sailor_cap(ch, col="#fbf8f0", band="#2f5fc4"):
    """round white sailor cap with a blue band, sits level on the crown"""
    m = soft(f"scap_{ch.name}", col, shade=(0.78, 0.78, 0.92), lo=0.0, hi=1.3); z = RZ * 0.60
    b = lathe(f"{ch.name}_scb", [(RX * 0.90, z - .045), (RX * 1.02, z - .045), (RX * 0.98, z + .085), (RX * 0.86, z + .085)], soft(f"scapb_{ch.name}", band), "chars", 40); b.location = (0, 0.012, 0); _add(ch, b)
    o = lathe(f"{ch.name}_sct", [(0, z + .08), (RX * 0.90, z + .08), (RX * 1.10, z + .13), (RX * 1.06, z + .17), (RX * 0.5, z + .20), (0, z + .205)], m, "chars", 40, smooth=True); o.location = (0, 0.012, 0); _add(ch, o)
def hanson(name="hg", seed=1):
    """our hero, the teenage sailor (1847): white cap with a blue band, ginger hair, navy shirt"""
    a = Act(Char(name, shirt="#2f5fc4", hair="#d9702a"), seed); sailor_cap(a.ch); return a
def sailor(name="sl", shirt="#d8463c", hair="#3a2a24", seed=4, moustache=True):
    """other sailors: knitted cap instead of the white one (give each their own shirt colour)"""
    a = Act(Char(name, shirt=shirt, hair=hair, hair_style="none", moustache=moustache), seed); shell_hat(a.ch, "knit", "#3f7f6a", 0.55, -0.20, 0.10, 1.09); return a
def kid(name="kid", seed=3):
    """today's kid: brown mop of hair, red shirt"""
    return Act(Char(name, shirt="#e2453b", hair="#5a3a26"), seed)
CRUST = soft("crust", "#d98a3a", shade=(0.62, 0.40, 0.42), lo=0.0, hi=1.2, gloss=0.35)
CRUMB = soft("crumb", "#f7d79a", shade=(0.80, 0.60, 0.55), lo=0.0, hi=1.2)
RAW = soft("rawdough", "#fff3d2", shade=(0.82, 0.76, 0.72), lo=0.0, hi=1.2, gloss=0.8)
SPR = ("#ff4f6d", "#ffd23f", "#3fa7ff", "#4fd07a", "#ffffff")
def donut(name="dn", R=0.11, r=0.054, icing="#ff7fb0", sprinkles=26, c="noline", ol=0.007):
    """ring donut lying flat (hole along z), root empty at its centre. icing=None = plain fried ring (1847). ol=0 if c="world" (big ones)."""
    root = _em(name); P_ = [torus(name + "_b", R, r, (0, 0, 0), (0, 0, 0), CRUST, c=c, seg=48, rs=20)]
    if icing:
        bm = bmesh.new(); N, M = 64, 12; rows = []
        for i in range(N):
            t = math.tau * i / N; lo = -0.10 + 0.30 * math.sin(t * 5 + 1) * math.sin(t * 3); row = []       # wavy drip line
            for j in range(M + 1):
                p = lerp(lo, math.pi - lo, j / M); k = r * 1.05 + 0.004; row.append(bm.verts.new(((R + k * math.cos(p)) * math.cos(t), (R + k * math.cos(p)) * math.sin(t), k * math.sin(p))))
            rows.append(row)
        for i in range(N):
            for j in range(M): bm.faces.new((rows[i][j], rows[(i + 1) % N][j], rows[(i + 1) % N][j + 1], rows[i][j + 1]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); P_.append(T.mesh_obj(name + "_ic", bm, soft("ic" + icing[1:], icing, shade=(0.72, 0.50, 0.68), lo=0.0, hi=1.2, gloss=0.8), c))
        rr = random.Random(7)
        for q in range(sprinkles):
            t = rr.uniform(0, math.tau); p = rr.uniform(0.7, 2.4); k = r * 1.05 + 0.007; d = V((math.cos(p) * math.cos(t), math.cos(p) * math.sin(t), math.sin(p)))
            tan = d.cross(V((rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(-1, 1)))).normalized() * r * 0.17; ce = V((R * math.cos(t), R * math.sin(t), 0)) + d * k
            P_.append(rod(f"{name}_s{q}", ce - tan, ce + tan, r * 0.065, T.flat("spr" + SPR[q % 5][1:], SPR[q % 5]), c=c))
    for i, o in enumerate(P_):
        o.parent = root
        if ol and i < 2: _hull(o, ol if i == 0 else ol * 0.7, taper=0.0)
    return root
def dough_ball(name="db", r=0.13, half=False, c="noline", ol=0.007):
    """the old solid donut: a fat, slightly squashed fried ball. half=True = cut open facing -y, showing a cooked rim and a wet raw middle."""
    root = _em(name); bm = T.bm_sphere(1, 36, 22)
    for v in bm.verts: v.co = V((v.co.x * r, v.co.y * r, v.co.z * r * 0.80)) * (1 + 0.025 * math.sin(v.co.x * 7) * math.cos(v.co.z * 6 + v.co.y * 5))
    P_ = []
    if half:
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, -1, 0), clear_outer=True)
        def disc(nm, k, y, m):
            b2 = bmesh.new(); n = 40; vs = [b2.verts.new((k * r * math.cos(math.tau * i / n), y, k * r * 0.80 * math.sin(math.tau * i / n))) for i in range(n)]; b2.faces.new(vs); bmesh.ops.recalc_face_normals(b2, faces=b2.faces[:])
            if b2.faces[:][0].normal.y > 0: bmesh.ops.reverse_faces(b2, faces=b2.faces[:])
            o = T.mesh_obj(nm, b2, m, c, smooth=False); P_.append(o)
        disc(name + "_rim", 0.97, -0.001, CRUMB); disc(name + "_raw", 0.62, -0.003, RAW)
    P_.insert(0, T.mesh_obj(name + "_b", bm, CRUST, c))
    for i, o in enumerate(P_):
        o.parent = root
        if ol and i == 0: _hull(o, ol, taper=0.0)
    return root
TIN = soft("tin", "#7d8fa8", shade=(0.42, 0.44, 0.66), lo=0.0, hi=1.2, gloss=0.55); BRASS = soft("pb_brass", "#e8a520", shade=(0.62, 0.45, 0.42), lo=0.0, hi=1.2, gloss=0.5)
def pepper_box(name="pb", r=0.045, h=0.13):
    """tin pepper box standing on z=0: returns (box root, lid root). The lid is a round tin cup, open side down, its origin at its rim; parent or place it on the box at z=h."""
    b = _em(name); _p(lathe(name + "_t", [(0, 0), (r, 0), (r * 1.04, .006), (r, .012), (r, h), (0, h)], TIN, "noline", 28), b, 0.006)
    _p(lathe(name + "_b", [(r * 0.98, h * .30), (r * 1.05, h * .30), (r * 1.05, h * .48), (r * 0.98, h * .48)], BRASS, "noline", 28), b, 0.004)   # brass band: reads as the same box in every scene
    l = _em(name + "_lid"); _p(lathe(name + "_l", [(r * 1.0, 0), (r * 1.10, 0), (r * 1.10, .035), (r * 0.7, .062), (0, .070), (0, .064), (r * 0.66, .056), (r * 1.0, .032), (r * 1.0, 0)], TIN, "noline", 28), l, 0.006)
    for i in range(7):
        a = i * math.tau / 6; q = 0 if i == 6 else r * 0.36; d = T.cyl(f"{name}_h{i}", 0.0035, 0.004, (q * math.cos(a), q * math.sin(a), .0685 if i == 6 else .066), T.flat("limb_ink", INK), c="noline"); d.parent = l
    return b, l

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
