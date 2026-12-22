# Shared toon-3D kit: scene init, materials, buildings, props, camera helpers and the American main street.
# Import it once per process. BSCALE (env) = render scale. Split out of demo.py so every Short can build its own sets.
import bpy, sys, os, math, time, random, bmesh
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector, Matrix
import toon3d as T, paint as P, faces as F, look as LK, post as PO
from char3d import Char, TOR_C, HEAD_C

scale = float(os.environ.get("BSCALE", "1.0"))
if not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces", "shock_0_1.png")):
    F.write_all(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces"))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = T.scene_setup((int(1080 * scale), int(1920 * scale)))
for c in ("world", "chars", "noline", "rigs", "far"): T.coll(c)
LOOK = LK.setup(sc, scale, os.environ.get("BLIGHT", "day")); sun = LOOK["sun"]
rng = random.Random(11)

def emit_tex(name, path, strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    o = N.new("ShaderNodeOutputMaterial"); i = N.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(path)
    e = N.new("ShaderNodeEmission"); e.inputs["Strength"].default_value = strength
    L.new(i.outputs[0], e.inputs[0]); L.new(e.outputs[0], o.inputs[0]); return m

def uvplane(o):  # 0..1 UVs on every face of a box, projected on its dominant axis (mirrored faces flipped to read)
    me = o.data
    if not me.uv_layers: me.uv_layers.new()
    uv = me.uv_layers.active.data
    for p in me.polygons:
        n = p.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        vs = [me.vertices[me.loops[li].vertex_index].co for li in p.loop_indices]
        idx = [(1, 2), (0, 2), (0, 1)][ax]
        lo = [min(v[k] for v in vs) for k in idx]; hi = [max(v[k] for v in vs) for k in idx]
        flip = (ax == 1 and n[1] > 0) or (ax == 0 and n[0] < 0)
        for li, v in zip(p.loop_indices, vs):
            u = (v[idx[0]] - lo[0]) / max(1e-6, hi[0] - lo[0]); w = (v[idx[1]] - lo[1]) / max(1e-6, hi[1] - lo[1])
            uv[li].uv = (1 - u if flip else u, w)

def tc(col, shadow=T.SHADOW):  # cached toon colour material
    return T.toon("c_" + col.lstrip("#") + ("" if shadow == T.SHADOW else "s"), col, shadow=shadow)

def torus(name, R, r, loc, rot, mat, c="world", seg=32, rs=8):
    bm = bmesh.new(); verts = []
    for i in range(seg):
        a = 2 * math.pi * i / seg; ring = []
        for j in range(rs):
            b = 2 * math.pi * j / rs
            ring.append(bm.verts.new(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b))))
        verts.append(ring)
    for i in range(seg):
        for j in range(rs):
            bm.faces.new((verts[i][j], verts[(i + 1) % seg][j], verts[(i + 1) % seg][(j + 1) % rs], verts[i][(j + 1) % rs]))
    o = T.mesh_obj(name, bm, mat, c); o.location = loc; o.rotation_euler = rot; return o

def rod(name, a, b, r, mat, c="world"):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=1, radius2=1, depth=1)
    o = T.mesh_obj(name, bm, mat, c); T.stick(o, a, b, r); return o

# ---------------------------------------------------------------- materials
M = dict(
    brick=T.toon("brick", "#ffffff", tex=P.brick("brick", "#b9614a", "#77504a")),
    brick2=T.toon("brick2", "#ffffff", tex=P.brick("brick2", "#7a3d34", "#4a2a26", seed=7)),
    trim=T.toon("trim", "#f3ecdf"),
    pave=T.toon("pave", "#ffffff", tex=P.tiles("pave", "#bba890", "#7f6d5f", 4, bond=0.5)),
    plinth=T.toon("plinth", "#ffffff", tex=P.tiles("plinth", "#463f5a", "#1f1a29", 4, bond=0.5, cracks=0.25, stains=6)),
    road=T.toon("road", "#ffffff", tex=P.asphalt("road", "#5e5b6b")),
    curb=T.toon("curb", "#c9c3bb"),
    wood=T.toon("wood", "#ffffff", tex=P.planks("door", "#2f5f7a", "#1b3444", 4)),
    bench=T.toon("benchw", "#ffffff", tex=P.planks("benchw", "#b5733f", "#5a321c", 3, vertical=False)),
    awn=T.toon("awn", "#ffffff", tex=P.awning("awning")),
    awn2=T.toon("awn2", "#ffffff", tex=P.awning("awning2", ("#2f8f6a", "#f4eee4"))),
    awn3=T.toon("awn3", "#ffffff", tex=P.awning("awning3", ("#e0a23a", "#f4eee4"))),
    green=T.toon("green", "#ffffff", tex=P.leaves("leafA", "#5a9a3e", seed=9), shadow=(0.42, 0.5, 0.7)),
    green2=T.toon("green2", "#ffffff", tex=P.leaves("leafB", "#3c7a3a", seed=10), shadow=(0.42, 0.5, 0.7)),
    pot=T.toon("pot", "#c46a3c"),
    metal=T.toon("metal", "#c9ccd6", shadow=(0.55, 0.55, 0.78)),
    dark=T.toon("dark", "#3a3446"),
    red=T.toon("redp", "#d8323a"),
    pole=T.toon("polemat", "#ffffff", tex=P.stripes("pole", ("#d8323a", "#fbf6ee", "#2f5fb3", "#fbf6ee"), 2), shadow=(0.7, 0.66, 0.85)),
    globe=T.flat("globe", "#fff7e8", 3.0),
    lampg=T.flat("lampg", "#fff1d0", 2.2),
    win=emit_tex("win", P.glass("gwarm_shop", "warm", panes=(1, 1), seed=3, curtains=False), 1.0),
    win2=emit_tex("win2", P.window("win2", "#8fb3d8", "#efe6d4", panes=(2, 3)), 1.0),
    glass=T.flat("carglass", "#3e5f86", 1.0),
    sign=emit_tex("signm", P.sign("sign", "BARBER"), 1.0),
    blade=emit_tex("bladem", P.sign("blade", "CUTS", bg="#c8323a", fg="#fbf3e4", size=(512, 256)), 1.0),
    board=T.toon("boardm", "#ffffff", tex=P.sign("board", "SHAVE", bg="#2b2b33", fg="#f4f0e6", size=(512, 256))),
)

W, B, FAR = "world", "chars", "far"
XN, XF = -40.0, 90.0                     # street extent
class MB:
    """accumulate boxes into one mesh (one object per material and building: far fewer objects for Freestyle)."""
    def __init__(self): self.bm = bmesh.new(); self.n = 0
    def box(self, size, loc):
        r_ = bmesh.ops.create_cube(self.bm, size=1.0)
        for v in r_["verts"]: v.co = Vector((v.co.x * size[0] + loc[0], v.co.y * size[1] + loc[1], v.co.z * size[2] + loc[2]))
        self.n += 1
    def beam(self, a, b, w, d, y):
        """flat timber from a=(x,z) to b=(x,z) in a facade plane; w = width, d = depth, y = centre depth"""
        dx, dz = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dz); th = math.atan2(dz, dx); c_, s_ = math.cos(th), math.sin(th)
        r_ = bmesh.ops.create_cube(self.bm, size=1.0)
        for v in r_["verts"]:
            u, q = v.co.x * L, v.co.z * w
            v.co = Vector(((a[0] + b[0]) / 2 + u * c_ - q * s_, y + v.co.y * d, (a[1] + b[1]) / 2 + u * s_ + q * c_))
        self.n += 1
    def tri(self, p, y0, y1):
        """prism: triangle p = 3 (x, z) points extruded from y0 to y1"""
        f_ = [self.bm.verts.new((x, y0, z)) for x, z in p]; b_ = [self.bm.verts.new((x, y1, z)) for x, z in p]
        self.bm.faces.new(f_); self.bm.faces.new(b_[::-1])
        for i in range(3): j = (i + 1) % 3; self.bm.faces.new((f_[i], b_[i], b_[j], f_[j]))
        bmesh.ops.recalc_face_normals(self.bm, faces=self.bm.faces[:]); self.n += 1
    def obj(self, name, mat, c, uv=None):
        if not self.n: self.bm.free(); return None
        self.bm.normal_update(); o = T.mesh_obj(name, self.bm, mat, c, smooth=False)
        if uv == "plane": uvplane(o)
        else: T.uv_box(o, uv or 1.0)
        return o

GLASS = {}
def glass_mat(kind, panes, seed):
    key = (kind, panes, seed % 3)
    if key not in GLASS:
        nm = f"g_{kind}_{panes[0]}{panes[1]}_{seed % 3}"
        GLASS[key] = emit_tex(nm, P.glass(nm, kind, panes=panes, seed=seed % 3 + (7 if kind == "warm" else 0)), 1.0)
    return GLASS[key]

def window3d(fr, gl, x, y, z, w, h, side, hood=True, sill=True, sh=None, ft=0.08):
    """framed window on a facade whose front face is at y (side +1: faces -Y, -1: faces +Y).
    fr / gl / sh: MB builders for frame+trim, glass, shutters."""
    o = -side
    gl.box((w, 0.03, h), (x, y + o * 0.015, z))
    fd = 0.11
    fr.box((w + 2 * ft, fd, ft), (x, y + o * fd / 2, z + h / 2 + ft / 2)); fr.box((w + 2 * ft, fd, ft), (x, y + o * fd / 2, z - h / 2 - ft / 2))
    fr.box((ft, fd, h), (x - w / 2 - ft / 2, y + o * fd / 2, z)); fr.box((ft, fd, h), (x + w / 2 + ft / 2, y + o * fd / 2, z))
    if hood:
        fr.box((w + 0.34, 0.17, 0.12), (x, y + o * 0.085, z + h / 2 + ft + 0.06))
        fr.box((w + 0.22, 0.12, 0.06), (x, y + o * 0.06, z + h / 2 + ft + 0.15))
    if sill:
        fr.box((w + 0.30, 0.24, 0.08), (x, y + o * 0.12, z - h / 2 - ft - 0.04))
        fr.box((w + 0.10, 0.08, 0.10), (x, y + o * 0.04, z - h / 2 - ft - 0.13))
    if sh is not None:
        for sx in (-1, 1):
            sh.box((w * 0.5, 0.05, h + 0.12), (x + sx * (w / 2 + ft + w * 0.27), y + o * 0.04, z))

def facade(x0, x1, h, mat, scale_uv=2.0, y=1.6, c=W, depth=0.3):
    o = T.box(f"fac_{x0}_{y}", (x1 - x0, depth, h), ((x0 + x1) / 2, y + (depth / 2 if y > 0 else -depth / 2), h / 2), mat, c=c)
    T.uv_box(o, scale_uv); return o
# coherent street palette: brick reds, warm creams, muted teal / olive / ochre / slate, varied values
# (kind, base colour, trim colour, glass kind, shutter colour or None)
FAC = [("p", "#e9d6b0", "#5a3b30", "blue", "#3f6b5e"), ("b", "#a9503d", "#efe4cc", "teal", None),
       ("p", "#6e9c92", "#f1e7d0", "blue", None), ("p", "#d6a050", "#efe4cc", "teal", "#7a3d34"),
       ("p", "#8f9a5e", "#efe4cc", "warm", None), ("b", "#7a3d34", "#e9dcc0", "blue", None),
       ("p", "#c9765a", "#f1e7d0", "teal", "#2f4f5a"), ("p", "#e3cba0", "#3e5a52", "blue", None),
       ("c", "#7f9ab0", "#f1e7d0", "warm", None), ("p", "#3f6f6c", "#e9dcc0", "blue", None),
       ("p", "#d9a58c", "#f1e7d0", "teal", "#5a6a3c"), ("b", "#b5604a", "#efe4cc", "blue", None),
       ("p", "#bdb48a", "#5a3b30", "teal", "#8a3b3f"), ("p", "#5d7a9a", "#efe4cc", "warm", None)]
FMAT = {}
def fac_mat(k):
    kind, col = FAC[k % len(FAC)][:2]
    if (kind, col) not in FMAT:
        nm = f"fac{k % len(FAC)}"
        if kind == "b": tex = P.brick(nm, col, "#4a2a26", seed=20 + k % len(FAC), size=512)
        elif kind == "c": tex = P.planks(nm, col, "#2a3440", 8, vertical=False, size=512, knots=False, nails=False, grain=0.6)
        else: tex = P.plaster(nm, col, seed=30 + k, courses=6 if k % 3 == 0 else 0)
        FMAT[(kind, col)] = T.toon(nm, "#ffffff", tex=tex)
    return FMAT[(kind, col)]
TRIMS = {}
def trim_mat(col):
    if col not in TRIMS:
        TRIMS[col] = T.toon("trim" + col.lstrip("#"), "#ffffff", tex=P.plaster("trimt" + col.lstrip("#"), col, seed=3, cracks=1, patches=0), gloss=0.2)
    return TRIMS[col]
SHUT = {}
def shut_mat(col):
    if col not in SHUT:
        SHUT[col] = T.toon("shut" + col.lstrip("#"), "#ffffff", tex=P.planks("shut" + col.lstrip("#"), col, "#1c1820", 5, size=256, knots=False))
    return SHUT[col]
AWN = [M["awn"], M["awn2"], M["awn3"]]
DOORC = ["#2f5a4e", "#7a2f2c", "#2f4a6b", "#b07a2a"]

def building(x0, x1, h, side, k):
    """side +1: north row (front at y=1.6, faces -Y); -1: south row (front at y=-16.3, faces +Y)."""
    y = 1.6 if side > 0 else -16.3
    far = side < 0 or x1 < -6 or x0 > 6
    c = FAR if far else W
    kind, col, tcol, gk, scol = FAC[k % len(FAC)]
    facade(x0, x1, h, fac_mat(k), y=y, c=c, depth=6.0, scale_uv=2.4)
    o = -side; fy = y + o * 0.0
    fr, gl, gw, sh, tr = MB(), MB(), MB(), MB(), MB()
    tr.box((x1 - x0 + 0.3, 0.45, 0.28), ((x0 + x1) / 2, y + o * 0.2, h))            # cornice
    tr.box((x1 - x0 + 0.1, 0.28, 0.14), ((x0 + x1) / 2, y + o * 0.12, h - 0.24))
    tr.box((x1 - x0, 0.14, 0.16), ((x0 + x1) / 2, y + o * 0.07, 2.95))               # string course over the shop
    for xe in (x0 + 0.12, x1 - 0.12): tr.box((0.24, 0.12, h - 0.3), (xe, y + o * 0.06, h / 2 - 0.1))   # pilasters
    nwin = max(1, int((x1 - x0) / 1.9))
    wh = 1.35 if h > 6.5 else 1.2
    for j, z in enumerate(np.arange(3.9, h - 0.9, 2.3)):
        for i in range(nwin):
            x = x0 + (i + 0.5) * (x1 - x0) / nwin
            window3d(fr, gl, x, y, z, 0.85, wh, side, sh=sh if scol else None)
            if (i + j + k) % 3 == 0 and not far:             # little balcony / flower box
                tr.box((0.95, 0.3, 0.2), (x, y + o * 0.27, z - wh / 2 - 0.25))
    # ground floor: big warm shop window, door with transom
    sx0, sx1 = x0 + 0.35, x0 + (x1 - x0) * 0.66
    window3d(fr, gw, (sx0 + sx1) / 2, y, 1.4, sx1 - sx0, 1.5, side, hood=False, ft=0.12)
    fr.box((x1 - x0 - 0.2, 0.2, 0.45), ((x0 + x1) / 2, y + o * 0.1, 0.22))            # stall riser / plinth
    dxc = x0 + (x1 - x0) * 0.82
    window3d(fr, gl, dxc, y, 2.35, 0.8, 0.28, side, hood=False, sill=False, ft=0.07)   # transom
    fr.box((1.0, 0.12, 0.09), (dxc, y + o * 0.06, 2.15))
    for sxx in (-1, 1): fr.box((0.09, 0.12, 2.1), (dxc + sxx * 0.5, y + o * 0.06, 1.05))
    dm = T.toon("door" + DOORC[k % 4].lstrip("#"), "#ffffff", tex=P.planks("door" + DOORC[k % 4].lstrip("#"), DOORC[k % 4], "#16121a", 3, size=256), gloss=0.25)
    dd = T.box(f"sd{k}{side}", (0.9, 0.06, 2.05), (dxc, y + o * 0.03, 1.03), dm, c=c); uvplane(dd)
    tr.obj(f"tr{k}{side}", trim_mat(tcol), c, 1.0); fr.obj(f"wf{k}{side}", trim_mat(tcol), c, 1.0)
    gl.obj(f"wg{k}{side}", glass_mat(gk, (2, 2), k), c, "plane"); gw.obj(f"ws{k}{side}", glass_mat("warm", (3, 1), k), c, "plane")
    if scol: sh.obj(f"wsh{k}{side}", shut_mat(scol), c, "plane")
    if k % 2 == 0:
        a = T.box(f"aw{k}{side}", ((x1 - x0) * 0.7, 1.1, 0.06), (x0 + (x1 - x0) * 0.42, y - 0.58 * side, 2.62), AWN[k % 3],
                  c=c, rot=(math.radians(-22 * side), 0, 0)); uvplane(a)
    if k % 3 == 2:
        T.box(f"chim{k}{side}", (0.5, 0.5, 1.2), (x0 + 0.8, y + 2.0 * side, h + 0.6), M["brick2"], c=c)

LEAF = [T.toon(f"leaf{i}", "#ffffff", tex=P.leaves(f"leafT{i}", col, seed=60 + i), shadow=(0.36, 0.48, 0.74), gloss=0.12)
        for i, col in enumerate(("#4f8f3a", "#3a7a3c", "#6f9e3a"))]
BARK = T.toon("bark", "#ffffff", tex=P.planks("bark", "#6e4a32", "#2a1a14", 7, size=256, knots=True, nails=False, grain=1.6))
def blob(name, rad, loc, mat, c, seed, seg=18, rings=12):
    """lumpy leaf volume: an ellipsoid with a few soft bulges (reads as clustered foliage under toon light)."""
    rr = random.Random(seed); bm_ = T.bm_sphere(1.0, seg, rings)
    bumps = [(Vector((rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(-0.3, 1))).normalized(), rr.uniform(0.10, 0.2)) for _ in range(7)]
    for v in bm_.verts:
        n = v.co.normalized(); k = 1.0 + sum(a * max(0.0, n.dot(d) - 0.55) / 0.45 for d, a in bumps)
        if n.z < -0.2: k *= 1.0 - 0.25 * (-n.z - 0.2)                    # flatter underside
        v.co = Vector((n.x * rad[0] * k, n.y * rad[1] * k, n.z * rad[2] * k))
    o = T.mesh_obj(name, bm_, mat, c); o.location = loc; return o

def tree(name, x, y, h=2.6, c=W, r=1.0, seed=0, low=False):
    rr = random.Random(seed + 101)
    T.cyl(f"{name}_t", 0.13 * r, h + 0.3, (x, y, (h + 0.3) / 2), BARK, c=c, seg=10, r2=0.07 * r)
    for k in range(2):
        a = rr.uniform(0, math.tau)
        rod(f"{name}_br{k}", (x, y, h * 0.72), (x + math.cos(a) * 0.5 * r, y + math.sin(a) * 0.5 * r, h + 0.35 * r), 0.045 * r, BARK, c=c)
    cz = h + 0.75 * r
    lay = [(0, 0, 0.35, 0.95), (0.62, 0.15, -0.05, 0.68), (-0.6, -0.1, 0.0, 0.7), (0.1, -0.62, 0.05, 0.66), (-0.1, 0.6, 0.0, 0.68),
           (0.3, -0.2, 0.75, 0.6), (-0.35, 0.25, 0.62, 0.58), (0.45, 0.45, 0.35, 0.55), (-0.45, -0.5, 0.4, 0.55)]
    if low: lay = lay[:5]
    for k, (dx, dy, dz, rad) in enumerate(lay):
        rad *= r * rr.uniform(0.92, 1.08)
        blob(f"{name}_c{k}", (rad, rad, rad * 0.9), (x + dx * r, y + dy * r, cz + dz * r), LEAF[(k + seed) % 3], c, seed * 13 + k,
             seg=14 if low else 18, rings=9 if low else 12)
    T.cyl(f"{name}_g", 0.45 * r, 0.05, (x, y, 0.025), M["dark"], c=c, seg=16)

CLOUD = T.toon("cloud", "#ffffff", shadow=(0.70, 0.76, 0.97), soft=0.25, ao=False)
def cloud(name, x, y, z, s_, seed):
    rr = random.Random(seed)
    blob(f"{name}_base", (2.0 * s_, 1.0 * s_, 0.42 * s_), (x, y, z), CLOUD, FAR, seed, seg=20, rings=10)
    for k in range(rr.randint(5, 7)):
        dx = rr.uniform(-1.5, 1.5) * s_; rad = rr.uniform(0.55, 0.95) * s_ * (1.0 - 0.35 * abs(dx) / (1.5 * s_))
        blob(f"{name}_p{k}", (rad, rad * 0.9, rad * 0.85), (x + dx, y + rr.uniform(-0.4, 0.4) * s_, z + rad * 0.35), CLOUD, FAR, seed * 7 + k, seg=16, rings=10)

def lamp(name, x, y, c=W):
    T.cyl(f"{name}_b", 0.1, 0.35, (x, y, 0.175), M["dark"], c=c, seg=12)
    T.cyl(f"{name}_p", 0.045, 3.6, (x, y, 1.8), M["dark"], c=c, seg=12)
    T.box(f"{name}_a", (0.05, 0.6, 0.05), (x, y + 0.28, 3.55), M["dark"], c=c)
    T.cyl(f"{name}_h", 0.17, 0.12, (x, y + 0.55, 3.5), M["dark"], c=c, seg=12, r2=0.05)
    T.ell(f"{name}_g", (0.12, 0.12, 0.14), (x, y + 0.55, 3.36), M["lampg"], c=c)

def grp_root(name, x, y, c, yaw):
    root = bpy.data.objects.new(name, None); T.link(root, c); root.location = (x, y, 0); root.rotation_euler = (0, 0, yaw)
    return root

def bench(name, x, y, c=W, yaw=0.0):
    root = grp_root(name, x, y, c, yaw)
    parts = [T.box(f"{name}_s", (1.6, 0.42, 0.06), (0, 0, 0.45), M["bench"], c=c),
             T.box(f"{name}_bk", (1.6, 0.05, 0.36), (0, 0.22, 0.72), M["bench"], c=c, rot=(math.radians(-10), 0, 0))]
    for sx in (-0.7, 0.7):
        parts.append(T.box(f"{name}_l{sx}", (0.06, 0.42, 0.45), (sx, 0, 0.225), M["dark"], c=c))
        parts.append(T.box(f"{name}_r{sx}", (0.05, 0.05, 0.42), (sx, 0.22, 0.65), M["dark"], c=c))
    for o in parts: o.parent = root

def hydrant(name, x, y, c=W):
    T.cyl(f"{name}_base", 0.16, 0.08, (x, y, 0.04), M["red"], c=c, seg=16)
    T.cyl(f"{name}_body", 0.12, 0.5, (x, y, 0.33), M["red"], c=c, seg=16)
    T.cyl(f"{name}_ring", 0.15, 0.06, (x, y, 0.6), M["red"], c=c, seg=16)
    T.ell(f"{name}_cap", (0.12, 0.12, 0.1), (x, y, 0.64), M["red"], c=c, seg=16, rings=8)
    T.cyl(f"{name}_nut", 0.03, 0.06, (x, y, 0.75), M["metal"], c=c, seg=8)
    for k, d in enumerate(((1, 0), (-1, 0), (0, -1))):
        T.cyl(f"{name}_n{k}", 0.05, 0.1, (x + d[0] * 0.14, y + d[1] * 0.14, 0.42), M["metal"] if k == 2 else M["red"], c=c, seg=12,
              rot=(math.radians(90) if d[1] else 0, math.radians(90) if d[0] else 0, 0))

def planter(name, x, y, c=W, r=0.32, h=0.5, flowers="#f2a0c0"):
    T.cyl(f"{name}_pot", r, h, (x, y, h / 2), M["pot"], c=c, seg=20, r2=r * 0.78)
    T.cyl(f"{name}_rim", r * 1.08, 0.07, (x, y, h - 0.02), tc("#a8532c"), c=c, seg=20)
    T.ell(f"{name}_b", (r * 1.05, r * 1.05, r * 0.95), (x, y, h + r * 0.55), M["green"], c=c)
    T.ell(f"{name}_b2", (r * 0.7, r * 0.7, r * 0.8), (x + r * 0.35, y - r * 0.2, h + r * 0.95), M["green2"], c=c)
    for k in range(6):
        a = k * 1.1
        T.ell(f"{name}_f{k}", (0.05, 0.05, 0.05), (x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, h + r * (0.6 + 0.4 * (k % 2))),
              tc(flowers), c=c, seg=10, rings=6)

def sandwich(name, x, y, c=W, yaw=0.0):
    root = grp_root(name, x, y, c, yaw)
    for k, s_ in enumerate((-1, 1)):
        b = T.box(f"{name}_p{k}", (0.55, 0.04, 0.85), (0, s_ * 0.13, 0.42), M["board"], c=c, rot=(math.radians(-s_ * 9), 0, 0)); uvplane(b)
        b.parent = root
        f_ = T.box(f"{name}_fr{k}", (0.62, 0.05, 0.06), (0, s_ * 0.2, 0.02), M["bench"], c=c); f_.parent = root

def bike(name, x, y, c=W, yaw=0.0):
    root = grp_root(name, x, y, c, yaw)
    fm = tc("#2fa7a0"); parts = []
    for k, bx in enumerate((-0.52, 0.52)):
        parts.append(torus(f"{name}_w{k}", 0.33, 0.025, (bx, 0, 0.35), (math.radians(90), 0, 0), M["dark"], c=c))
        parts.append(T.cyl(f"{name}_hub{k}", 0.04, 0.05, (bx, 0, 0.35), M["metal"], c=c, seg=8, rot=(math.radians(90), 0, 0)))
    pts = dict(rh=(-0.52, 0, 0.35), fh=(0.52, 0, 0.35), bb=(-0.05, 0, 0.32), st=(-0.17, 0, 0.78), hd=(0.38, 0, 0.82))
    for a, b in (("rh", "bb"), ("bb", "st"), ("rh", "st"), ("st", "hd"), ("bb", "hd"), ("hd", "fh")):
        parts.append(rod(f"{name}_{a}{b}", pts[a], pts[b], 0.022, fm, c=c))
    parts.append(T.box(f"{name}_seat", (0.22, 0.09, 0.05), (-0.2, 0, 0.84), M["dark"], c=c))
    parts.append(rod(f"{name}_bar", (0.36, -0.22, 0.95), (0.36, 0.22, 0.95), 0.018, M["dark"], c=c))
    parts.append(rod(f"{name}_stem", (0.38, 0, 0.82), (0.36, 0, 0.95), 0.02, fm, c=c))
    parts.append(T.box(f"{name}_bsk", (0.24, 0.28, 0.16), (0.55, 0, 0.92), tc("#d9a45a"), c=c))
    for o in parts: o.parent = root

def car(name, x, y, col, c=W, yaw=0.0):
    root = grp_root(name, x, y, c, yaw)
    cm = tc(col); parts = [T.box(f"{name}_body", (3.6, 1.6, 0.62), (0, 0, 0.62), cm, c=c),
                           T.box(f"{name}_cab", (1.9, 1.45, 0.62), (-0.15, 0, 1.22), cm, c=c),
                           T.box(f"{name}_wsl", (1.6, 1.47, 0.42), (-0.15, 0, 1.24), M["glass"], c=c),
                           T.box(f"{name}_wsf", (1.96, 1.2, 0.42), (-0.15, 0, 1.24), M["glass"], c=c),
                           T.box(f"{name}_bmp", (3.75, 1.5, 0.16), (0, 0, 0.36), M["metal"], c=c)]
    for k, (wx, wy) in enumerate(((-1.15, -0.8), (1.15, -0.8), (-1.15, 0.8), (1.15, 0.8))):
        parts.append(T.cyl(f"{name}_wh{k}", 0.34, 0.24, (wx, wy, 0.34), M["dark"], c=c, seg=20, rot=(math.radians(90), 0, 0)))
        parts.append(T.cyl(f"{name}_hc{k}", 0.16, 0.26, (wx, wy, 0.34), M["metal"], c=c, seg=16, rot=(math.radians(90), 0, 0)))
    for sy in (-0.55, 0.55):
        parts.append(T.ell(f"{name}_hl{sy}", (0.04, 0.14, 0.1), (1.8, sy, 0.72), M["lampg"], c=c, seg=12, rings=8))
    for o in parts: o.parent = root

def finish_uv():
    # spherical UVs for every mesh without UVs (leaf / plant volumes get their painted texture)
    for o in list(bpy.data.objects):
        if o.type != "MESH" or o.data.uv_layers: continue
        me_ = o.data; me_.uv_layers.new(); uvl_ = me_.uv_layers.active.data
        for p_ in me_.polygons:
            us = []
            for li in p_.loop_indices:
                v = me_.vertices[me_.loops[li].vertex_index].co
                us.append(((math.atan2(v.y, v.x) / (2 * math.pi)) % 1.0, v.z))
            if max(u for u, _ in us) - min(u for u, _ in us) > 0.5: us = [((u + 0.5) % 1.0 - 0.5, w) for u, w in us]
            sc_ = max(0.3, max(o.dimensions) / 1.2)
            for li, (u, w) in zip(p_.loop_indices, us): uvl_[li].uv = (u * 3 * sc_, w * 2.2)

def scissors():
    """pivot at the origin, blades along +Y in the XY plane (the plane that opens; its normal +Z is turned to the
    camera), red finger rings behind the pivot (-Y). blades[k].rotation_euler.z = +/- half opening angle."""
    from char3d import soft, _hull
    met = soft("scis_steel", "#a9b4c8", shade=(0.36, 0.40, 0.58), lo=0.05, hi=1.15, gloss=0.9, gloss_lo=0.40, gloss_hi=0.50)
    red = soft("scis_red", "#e0303a", shade=(0.55, 0.35, 0.55), lo=-0.1, hi=1.3, gloss=0.6, gloss_lo=0.40, gloss_hi=0.6)
    ink = T.flat("limb_ink", "#241726")
    o = bpy.data.objects.new("scis", None); T.link(o, "rigs")
    L, Wd, TH, N = 0.18, 0.060, 0.012, 22
    parts = []
    for k, g in ((0, 1), (1, -1)):          # g=+1 opens with +z rotation: tip swings to -x, so its back edge is on -x
        bm_ = bmesh.new(); top, bot = [], []
        prof = []
        for i in range(N + 1):               # outer back edge (curved, widest near the pivot), then the straight cutting edge
            y = -0.02 + (L + 0.02) * i / N; u = (y + 0.02) / (L + 0.02)
            w = Wd * (math.sin(math.pi * min(1.0, u * 1.25) ** 0.8) * 0.65 + 0.35) * (1 - u ** 2.2)
            bend = 0.012 * u * u
            prof.append((-g * (w + bend * 0.3), y))
        for i in range(N, -1, -1):
            y = -0.02 + (L + 0.02) * i / N; u = (y + 0.02) / (L + 0.02)
            prof.append((g * (0.004 - 0.006 * u * u) , y))
        zc = 0.008 * g
        for (x, y) in prof: top.append(bm_.verts.new((x, y, zc + TH / 2))); bot.append(bm_.verts.new((x, y, zc - TH / 2)))
        n = len(prof)
        bm_.faces.new(top); bm_.faces.new(bot[::-1])
        for i in range(n):
            j = (i + 1) % n; bm_.faces.new((top[i], bot[i], bot[j], top[j]))
        bmesh.ops.recalc_face_normals(bm_, faces=bm_.faces[:])
        b = T.mesh_obj(f"blade{k}", bm_, met, "noline", smooth=False); b.parent = o
        _hull(b, 0.0105, taper=0.2)
        # shank from the pivot back to this blade's ring (the ring sits on +g x behind the pivot)
        rx, ry = 0.034 * g, -0.080
        sh = rod(f"shank{k}", (0, -0.01, zc), (rx * 0.55, ry + 0.03, zc), 0.0085, red, c="noline"); sh.parent = b
        r = torus(f"ring{k}", 0.030, 0.0115, (rx, ry, zc), (0, 0, 0), red, c="noline", seg=24, rs=10); r.parent = b
        _hull(r, 0.006, taper=0.2)
        parts.append(b)
    pv = T.mesh_obj("scis_pivot", T.bm_sphere(1.0, 16, 8), ink, "noline")
    for v in pv.data.vertices: v.co = Vector((v.co.x * 0.016, v.co.y * 0.016, v.co.z * 0.022))
    pv.parent = o
    return o, parts
def ss(t): t = max(0.0, min(1.0, t)); return t * t * t * (t * (6 * t - 15) + 10)
def eo(t, k=4.0): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** k          # ease-out burst
def lerp(a, b, t): return a + (b - a) * t
def vl(a, b, t): return Vector(a).lerp(Vector(b), t)

def walk_feet(phase, stride=0.22, lift=0.07):
    out = []
    for s_, sx in ((0, 1), (1, -1)):
        ph = (phase + 0.5 * s_) % 1.0
        if ph < 0.5: f_ = -stride / 2 + stride * ss(ph / 0.5); z_ = math.sin(ph / 0.5 * math.pi) * lift
        else: f_ = stride / 2 - stride * ((ph - 0.5) / 0.5); z_ = 0
        out.append((0.075 * sx, -f_, z_))
    return out

def to_local(ch_x, ch_y, yaw, p):
    d = Vector(p) - Vector((ch_x, ch_y, 0)); c_, s_ = math.cos(-yaw), math.sin(-yaw)
    return Vector((d.x * c_ - d.y * s_, d.x * s_ + d.y * c_, d.z))

def head_c(ch): return ch.head.matrix_world.translation.copy()

cam = T.camera(30)

def fit_lens(p, tgt, roll, lens, pts, mx=0.86, my=0.90, recentre=1.0):
    """aim, then cap the focal length so every key point stays inside the frame (no cropped heads / hands)."""
    hx = 0.5 * 24 * sc.render.resolution_x / sc.render.resolution_y
    tgt = Vector(tgt)
    for _ in range(2):                    # recentre horizontally on the key points
        T.aim(cam, p, tgt, roll=roll, lens=lens); bpy.context.view_layer.update()
        inv = cam.matrix_world.inverted()
        xs = [(inv @ Vector(q)).x / max(0.05, -(inv @ Vector(q)).z) for q in pts]
        off = (max(xs) + min(xs)) / 2
        right = cam.matrix_world.to_3x3() @ Vector((1, 0, 0))
        tgt = tgt + right * off * (tgt - Vector(p)).length * recentre
    inv = cam.matrix_world.inverted(); L = lens
    for q in pts:
        v = inv @ Vector(q); z = -v.z
        if z <= 0.05: continue
        if abs(v.x) > 1e-4: L = min(L, hx * mx / (abs(v.x) / z))
        if abs(v.y) > 1e-4: L = min(L, 12 * my / (abs(v.y) / z))
    cam.data.lens = L
    return L


def main_street(us_pole=None, fg=False):
    """the American street of the demo. returns the pole object, hinge, constants"""
    global GLOBE
    pv = T.box("sidewalk", (XF - XN, 4.2, 0.12), ((XN + XF) / 2, -0.5, -0.06), M["pave"]); T.uv_box(pv, 1.6)
    T.box("curb", (XF - XN, 0.22, 0.16), ((XN + XF) / 2, -2.66, -0.04), M["curb"])
    rd = T.box("road", (XF - XN, 10.0, 0.1), ((XN + XF) / 2, -7.8, -0.17), M["road"]); T.uv_box(rd, 3.0)
    for i in range(18):                                     # dashed centre line
        T.box(f"dash{i}", (1.6, 0.14, 0.02), (-6 + i * 5.0, -7.8, -0.11), T.flat("dashm", "#f1e9cf", 0.9), c=FAR)
    pv2 = T.box("sidewalk2", (XF - XN, 3.5, 0.12), ((XN + XF) / 2, -14.55, -0.06), M["pave"], c=FAR); T.uv_box(pv2, 1.6)
    T.box("curb2", (XF - XN, 0.22, 0.16), ((XN + XF) / 2, -12.85, -0.04), M["curb"], c=FAR)
    T.box("plaza", (60, 60, 0.1), (XF + 28, -6, -0.12), tc("#86b55a"), c=FAR)   # park at the end of the street

    facade(-2.6, 2.6, 6.6, M["brick"], depth=6.0)
    T.box("cornice", (5.4, 0.45, 0.25), (0, 1.55, 6.6), M["trim"])
    DX = 1.95                                                 # door x
    WX = -0.6                                                # shop window centre x
    w = T.box("shopwin", (2.3, 0.05, 1.6), (WX, 1.58, 1.35), M["win"]); uvplane(w)
    T.box("winframe_b", (2.5, 0.24, 0.12), (WX, 1.52, 0.5), M["trim"]); T.box("winframe_t", (2.5, 0.22, 0.12), (WX, 1.52, 2.2), M["trim"])
    T.box("winframe_l", (0.12, 0.22, 1.8), (WX - 1.2, 1.52, 1.35), M["trim"]); T.box("winframe_r", (0.12, 0.22, 1.8), (WX + 1.2, 1.52, 1.35), M["trim"])
    T.box("winframe_m", (0.06, 0.12, 1.6), (WX, 1.55, 1.35), M["trim"])
    po = T.box("plinth", (5.2, 0.2, 0.45), (0, 1.5, 0.22), M["plinth"]); T.uv_box(po, 1.8)
    T.box("doorway", (0.95, 0.02, 2.15), (DX, 1.585, 1.08), T.flat("doorwaym", "#2a2230", 1.0), c="noline")   # dark interior
    hinge = bpy.data.objects.new("hinge", None); T.link(hinge, W); hinge.location = (DX + 0.475, 1.54, 0)
    d = T.box("door", (0.95, 0.06, 2.15), (DX, 1.54, 1.08), M["wood"]); uvplane(d)
    T.box("door_t", (1.15, 0.22, 0.12), (DX, 1.5, 2.2), M["trim"])
    T.box("door_l", (0.1, 0.2, 2.15), (DX - 0.55, 1.52, 1.08), M["trim"]); T.box("door_r", (0.1, 0.2, 2.15), (DX + 0.55, 1.52, 1.08), M["trim"])
    kn = T.box("knob", (0.07, 0.07, 0.07), (DX - 0.33, 1.49, 1.05), M["metal"])
    for o in (d, kn):
        o.parent = hinge; o.matrix_parent_inverse = Matrix.Translation(-hinge.location)
    s = T.box("sign", (4.2, 0.08, 0.8), (-0.2, 1.5, 3.3), M["sign"]); uvplane(s)
    aw = T.box("awning", (4.6, 1.2, 0.06), (-0.3, 0.98, 2.6), M["awn"], rot=(math.radians(-22), 0, 0)); uvplane(aw)
    for i in range(11):
        T.box(f"awv{i}", (0.42, 0.04, 0.2), (-0.3 - 2.1 + 0.42 * i, 0.43, 2.33), M["awn"] if i % 2 else M["trim"])
    # projecting blade sign (reads along the street)
    T.box("bladearm", (0.06, 1.0, 0.06), (-2.3, 1.1, 3.05), M["dark"])
    bs = T.box("bladesign", (0.06, 0.9, 0.45), (-2.3, 1.05, 2.75), M["blade"]); uvplane(bs)
    _fr, _gl = MB(), MB()
    for i, x in enumerate((-1.6, 0.0, 1.6)):
        window3d(_fr, _gl, x, 1.6, 4.85, 0.9, 1.3, +1)
        T.box(f"fb{i}", (1.0, 0.32, 0.22), (x, 1.32, 4.08), T.toon("fbox", "#ffffff", tex=P.planks("fbox", "#2f5a4e", "#16302a", 5, vertical=False)))
        for k in range(4): T.ell(f"fl{i}{k}", (0.13, 0.1, 0.11), (x - 0.36 + 0.24 * k, 1.3, 4.25), M["green"] if k % 2 else tc(("#e8584a", "#f6d24a", "#f2a0c0")[(i + k) % 3]))
    _fr.obj("shop_wfr", M["trim"], W); _gl.obj("shop_wgl", glass_mat("blue", (2, 2), 0), W, "plane")
    # barber pole on a bracket between window and door
    PX, PY = 1.1, 1.22
    PL, PZ = 1.32, 1.71                       # pole length / centre height
    T.box("pbr", (0.08, 0.5, 0.08), (PX, PY + 0.2, PZ + PL / 2 + 0.17), M["metal"]); T.box("pbr2", (0.08, 0.5, 0.08), (PX, PY + 0.2, PZ - PL / 2 - 0.08), M["metal"])
    T.cyl("pcap_t", 0.11, 0.12, (PX, PY, PZ + PL / 2 + 0.05), M["metal"]); T.cyl("pcap_b", 0.11, 0.12, (PX, PY, PZ - PL / 2 - 0.05), M["metal"])
    pole = T.cyl("pole", 0.085, PL, (PX, PY, PZ), M["pole"], seg=32)
    me = pole.data; me.uv_layers.new(); uvl = me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co
            uvl[li].uv = ((math.atan2(v.y, v.x) / (2 * math.pi)) % 1.0, (v.z + PL / 2) / 1.32 * 1.4)
    T.ell("globe", (0.11, 0.11, 0.11), (PX, PY, PZ + PL / 2 + 0.2), M["globe"])

    x = 2.6; k = 0
    for wdt, h in ((5.8, 7.4), (4.6, 5.2), (6.2, 8.6), (3.8, 4.4), (5.4, 6.8), (4.8, 9.6), (6.0, 5.6), (4.4, 7.2), (5.6, 6.0),
                   (5.0, 8.0), (4.2, 5.0), (6.4, 7.6), (5.0, 6.2), (4.6, 9.0), (5.4, 5.4), (5.0, 7.0), (4.6, 6.0)):
        building(x, x + wdt, h, +1, k); x += wdt; k += 1
    x = -2.6
    for wdt, h in ((6.4, 8.2), (5.0, 5.6), (5.6, 7.0), (6.0, 6.0), (5.0, 8.4), (6.0, 6.4)):
        building(x - wdt, x, h, +1, k); x -= wdt; k += 1
    x = -30
    for wdt, h in ((6.0, 6.8), (5.0, 9.2), (6.6, 5.8), (4.8, 7.6), (5.6, 6.4), (6.2, 8.8), (5.0, 5.4), (5.8, 7.0), (4.6, 6.0),
                   (6.0, 9.4), (5.2, 6.2), (5.6, 7.8), (6.0, 5.8), (5.4, 8.2), (5.2, 6.6), (6.0, 7.2), (5.0, 5.6), (6.0, 8.6),
                   (5.4, 6.4), (5.8, 7.4), (5.0, 6.0), (6.2, 8.0)):
        building(x, x + wdt, h, -1, k); x += wdt; k += 1
    # street end: park trees, a clock tower, rolling hills
    PARK = []
    for i in range(22):
        PARK.append((XF + 2 + rng.uniform(0, 30), rng.uniform(-22, 8), rng.uniform(3.0, 6.0), rng.uniform(1.6, 2.3)))
    TWX, TWY = XF + 26, -10
    T.box("tower", (4.0, 4.0, 22.0), (TWX, TWY, 11.0), tc("#e8d2b0"), c=FAR)
    T.box("towtop", (4.6, 4.6, 0.6), (TWX, TWY, 22.3), M["trim"], c=FAR)
    T.cyl("towroof", 3.3, 5.0, (TWX, TWY, 25.1), tc("#3f6db0"), c=FAR, seg=4, r2=0.05, rot=(0, 0, math.radians(45)))
    T.cyl("clock", 1.3, 0.1, (TWX - 2.05, TWY, 18.0), T.flat("clockm", "#fff6e0", 1.0), c=FAR, rot=(0, math.radians(90), 0))
    for i, (hx, hy, rx, rz, col) in enumerate(((XF + 120, 30, 70, 26, "#7fae8c"), (XF + 150, -60, 90, 34, "#8fa9c8"),
                                             (XF + 100, -20, 50, 14, "#93c07a"), (XF + 200, 10, 120, 50, "#a2b4d6"))):
        T.ell(f"hill{i}", (rx, rx * 0.8, rz), (hx, hy, -2), tc(col, (0.75, 0.75, 0.88)), c=FAR, seg=32, rings=16)

    for i, xx in enumerate((-9.5, 4.8, 12.0, 19.5, 27.0, 34.5, 42.0)):
        tree(f"tr{i}", xx, -2.1, 2.6, c=FAR, seed=i)
    for i, xx in enumerate((-13.0, 8.6, 16.0, 23.5, 31.0, 38.5, 46.0)):
        lamp(f"lp{i}", xx, -2.2, c=FAR)
    for i, xx in enumerate((6.5, 14.0, 22.0, 30.0, 40.0, 52.0, 64.0)):
        tree(f"tro{i}", xx, -13.4, 2.8, c=FAR, r=1.1, seed=10 + i)
        lamp(f"lpo{i}", xx + 3.5, -13.4, c=FAR)
    bench("bench0", 4.4, 1.0, c=FAR, yaw=math.radians(180))
    bike("bike0", 6.2, -1.95, c=FAR, yaw=math.radians(8))
    hydrant("hyd0", 2.6, -2.25)
    sandwich("board0", -2.0, 0.65, yaw=math.radians(-70))
    planter("pl0", 3.0, 1.15, c=FAR, flowers="#f6d24a"); planter("pl1", -2.45, 1.15, flowers="#f2a0c0")
    planter("pl2", 6.3, 1.1, c=FAR, flowers="#e8584a"); planter("pl3", -6.5, 1.1, c=FAR)
    car("car0", 9.0, -3.75, "#b8413a", c=FAR); car("car1", 22.0, -3.75, "#4f8a80", c=FAR); car("car2", 35.0, -11.7, "#d9a441", c=FAR, yaw=math.pi)
    car("car3", -9.0, -3.75, "#4d6390", c=FAR)
    for i, (tx, ty, hh, rr_) in enumerate(PARK):
        tree(f"ptr{i}", tx, ty, hh, c=FAR, r=rr_, seed=30 + i, low=True)
    for i, (cx_, cy_, cz_, cs_) in enumerate(((175, 30, 40, 8), (240, 42, 66, 12), (150, 14, 30, 5), (270, -2, 58, 12),
                                             (205, 64, 52, 9), (125, 34, 36, 4.5), (300, 20, 90, 14), (160, 95, 60, 9))):
        cloud(f"cl{i}", cx_, cy_, cz_, cs_, 200 + i)

    return dict(pole=pole, hinge=hinge, PX=PX, PY=PY, PZ=PZ, PL=PL, DX=DX)
