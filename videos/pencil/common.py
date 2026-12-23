# Shared engine for the pencil Short. A scene file does:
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
def top_hat(ch, col="#3b2f52", band="#d8463c"):
    m = soft(f"toph_{ch.name}", col, shade=(0.55, 0.50, 0.75), lo=0.0, hi=1.4, gloss=0.4); z = RZ * 0.62
    o = lathe(f"{ch.name}_th", [(0, z), (RX * 1.28, z), (RX * 1.30, z + .02), (RX * 0.86, z + .035), (RX * 0.80, z + .20), (RX * 0.88, z + .36), (0, z + .37)], m, "chars", 40); o.location = (0, 0.012, 0); _add(ch, o)
    b = lathe(f"{ch.name}_thb", [(RX * 0.865, z + .037), (RX * 0.845, z + .095)], soft(f"tophb_{ch.name}", band), "chars", 40); b.location = (0, 0.012, 0); _add(ch, b, 0)
def maker(name="mk", seed=1):
    """our hero, the pencil maker (1800s): plum top hat with a red band, blue shirt, moustache"""
    a = Act(Char(name, shirt="#2f7fd6", hair="#4a3326", hair_style="none", moustache=True), seed); top_hat(a.ch); return a
def kid(name="kid", seed=3):
    """today's pupil: brown mop of hair, red shirt"""
    return Act(Char(name, shirt="#e2453b", hair="#5a3a26"), seed)
WOODP = soft("pwood", "#eab67c", shade=(0.72, 0.52, 0.55), lo=0.0, hi=1.2)
LEAD = soft("plead", "#3a3a4a", shade=(0.5, 0.5, 0.7), lo=0.0, hi=1.2, gloss=0.6)
GOLDP = soft("pgold", "#ffc53a", shade=(0.70, 0.48, 0.42), lo=0.0, hi=1.2, gloss=0.9)
def pencil(name="pc", col="#ffc928", L=0.34, r=0.017, end="gold", c="noline", ol=0.006, sharp=True):
    """six-sided pencil. Root empty at its middle, point toward +Y (as hold() wants), so put a hand near local y = +0.2 L to write.
    col=None = bare wood. end: "gold" (1889 dipped end) | "eraser" (today) | None. r and L scale freely (giant pencils); ol = own outline, 0 if c="world"."""
    root = _em(name); body = WOODP if col is None else soft("pp" + col[1:], col, shade=(0.78, 0.55, 0.48), lo=0.0, hi=1.2, gloss=0.6); h = L / 2; t = r * 5.0 if sharp else 0; P_ = []
    def add(n, prof, m, seg): o = lathe(f"{name}_{n}", prof, m, c, seg); o.rotation_euler = (-math.pi / 2, 0, 0); P_.append(o); return o     # z -> +y
    z0 = -h + (r * 5 if end == "eraser" else r * 6 if end == "gold" else 0)
    add("body", [(0, z0), (r, z0), (r, h - t), (0, h - t)] if not sharp else [(0, z0), (r, z0), (r, h - t)], body, 6)
    if sharp: add("cone", [(r, h - t), (r * 0.30, h - t * 0.30)], WOODP, 6); add("tip", [(r * 0.30, h - t * 0.30), (r * 0.03, h)], LEAD, 12)
    if end == "gold": add("gold", [(0, -h), (r * 0.7, -h), (r * 1.02, -h + r * 0.5), (r * 1.02, z0), (0, z0)], GOLDP, 6)
    if end == "eraser":
        add("fer", [(0, -h + r * 1.8), (r * 1.10, -h + r * 1.8), (r * 1.10, -h + r * 3), (r * 1.02, -h + r * 3.2), (r * 1.10, -h + r * 3.4), (r * 1.10, z0 + .001), (0, z0 + .001)], soft("pfer", "#b9c4cf", shade=(0.5, 0.52, 0.7), gloss=0.8), 16)
        add("ers", [(0, -h), (r * 0.8, -h), (r, -h + r * 0.4), (r, -h + r * 1.9)], soft("pers", "#f07a86", shade=(0.75, 0.5, 0.6)), 16)
    for o in P_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    return root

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
