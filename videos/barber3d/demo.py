# 5 s look demo: barbershop street, a customer and the barber, toon 3D in EEVEE.
# usage: python demo.py <out_dir> <frames a-b or list> [scale]
# Staging: the street runs along X. The camera stands low on the sidewalk at -X and looks down the street (+X),
# angled into the shop facade, so the facade recedes on the left, the road and the far end of the street
# (buildings, trees, hills, sky) recede on the right/centre. Collection "far" holds background and foreground-blur
# objects: they get no Freestyle ink (Freestyle strokes are not DOF-blurred) so lens blur reads cleanly.
import bpy, sys, os, math, time, random, bmesh
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector, Matrix
import toon3d as T, paint as P, faces as F, look as LK, post as PO
from char3d import Char

out_dir = sys.argv[1]; spec = sys.argv[2]; scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
frames = list(range(int(spec.split("-")[0]), int(spec.split("-")[1]) + 1)) if "-" in spec else [int(x) for x in spec.split(",")]
os.makedirs(out_dir, exist_ok=True)
if not os.path.exists(os.path.join(F.__file__.rsplit("/", 1)[0], "faces", "shock_0_1.png")):
    F.write_all(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces"))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = T.scene_setup((int(1080 * scale), int(1920 * scale)))
for c in ("world", "chars", "noline", "rigs", "far"): T.coll(c)
LOOK = LK.setup(sc, scale); sun = LOOK["sun"]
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
    brick2=T.toon("brick2", "#ffffff", tex=P.brick("brick2", "#8f6aa8", "#5a4466", seed=7)),
    trim=T.toon("trim", "#f3ecdf"),
    pave=T.toon("pave", "#ffffff", tex=P.tiles("pave", "#bba890", "#7f6d5f", 4, bond=0.5)),
    plinth=T.toon("plinth", "#ffffff", tex=P.tiles("plinth", "#463f5a", "#1f1a29", 4, bond=0.5, cracks=0.25, stains=6)),
    road=T.toon("road", "#ffffff", tex=P.asphalt("road", "#5e5b6b")),
    curb=T.toon("curb", "#c9c3bb"),
    wood=T.toon("wood", "#ffffff", tex=P.planks("door", "#3f6db0", "#21365e", 4)),
    bench=T.toon("benchw", "#ffffff", tex=P.planks("benchw", "#b5733f", "#5a321c", 3, vertical=False)),
    awn=T.toon("awn", "#ffffff", tex=P.awning("awning")),
    awn2=T.toon("awn2", "#ffffff", tex=P.awning("awning2", ("#2f8f6a", "#f4eee4"))),
    awn3=T.toon("awn3", "#ffffff", tex=P.awning("awning3", ("#e0a23a", "#f4eee4"))),
    green=T.toon("green", "#5fae4a", shadow=(0.42, 0.5, 0.7)),
    green2=T.toon("green2", "#3e8c44", shadow=(0.42, 0.5, 0.7)),
    pot=T.toon("pot", "#c46a3c"),
    metal=T.toon("metal", "#c9ccd6", shadow=(0.55, 0.55, 0.78)),
    dark=T.toon("dark", "#3a3446"),
    red=T.toon("redp", "#d8323a"),
    pole=T.toon("polemat", "#ffffff", tex=P.stripes("pole", ("#d8323a", "#fbf6ee", "#2f5fb3", "#fbf6ee"), 2), shadow=(0.7, 0.66, 0.85)),
    globe=T.flat("globe", "#fff7e8", 3.0),
    lampg=T.flat("lampg", "#fff1d0", 2.2),
    win=emit_tex("win", P.window("win", "#ffcf8a", "#f2ead8"), 1.15),
    win2=emit_tex("win2", P.window("win2", "#8fb3d8", "#efe6d4", panes=(2, 3)), 1.0),
    glass=T.flat("carglass", "#9cc8e8", 1.0),
    sign=emit_tex("signm", P.sign("sign", "BARBER"), 1.0),
    blade=emit_tex("bladem", P.sign("blade", "CUTS", bg="#c8323a", fg="#fbf3e4", size=(512, 256)), 1.0),
    board=T.toon("boardm", "#ffffff", tex=P.sign("board", "SHAVE", bg="#2b2b33", fg="#f4f0e6", size=(512, 256))),
)

W, B, FAR = "world", "chars", "far"
XN, XF = -40.0, 90.0                     # street extent
# ---------------------------------------------------------------- ground
pv = T.box("sidewalk", (XF - XN, 4.2, 0.12), ((XN + XF) / 2, -0.5, -0.06), M["pave"]); T.uv_box(pv, 1.6)
T.box("curb", (XF - XN, 0.22, 0.16), ((XN + XF) / 2, -2.66, -0.04), M["curb"])
rd = T.box("road", (XF - XN, 10.0, 0.1), ((XN + XF) / 2, -7.8, -0.17), M["road"]); T.uv_box(rd, 3.0)
for i in range(18):                                     # dashed centre line
    T.box(f"dash{i}", (1.6, 0.14, 0.02), (-6 + i * 5.0, -7.8, -0.11), T.flat("dashm", "#f1e9cf", 0.9), c=FAR)
pv2 = T.box("sidewalk2", (XF - XN, 3.5, 0.12), ((XN + XF) / 2, -14.55, -0.06), M["pave"], c=FAR); T.uv_box(pv2, 1.6)
T.box("curb2", (XF - XN, 0.22, 0.16), ((XN + XF) / 2, -12.85, -0.04), M["curb"], c=FAR)
T.box("plaza", (60, 60, 0.1), (XF + 28, -6, -0.12), tc("#86b55a"), c=FAR)   # park at the end of the street

# ---------------------------------------------------------------- the barber shop (x -2.6 .. 2.6, faces -Y)
def facade(x0, x1, h, mat, scale_uv=2.0, y=1.6, c=W, depth=0.3):
    o = T.box(f"fac_{x0}_{y}", (x1 - x0, depth, h), ((x0 + x1) / 2, y + (depth / 2 if y > 0 else -depth / 2), h / 2), mat, c=c)
    T.uv_box(o, scale_uv); return o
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
for i, x in enumerate((-1.6, 0.0, 1.6)):
    o = T.box(f"uw{i}", (0.9, 0.05, 1.3), (x, 1.58, 4.8), M["win2"]); uvplane(o)
    T.box(f"uws{i}", (1.1, 0.25, 0.1), (x, 1.5, 4.1), M["trim"])
    T.box(f"fb{i}", (1.0, 0.35, 0.22), (x, 1.42, 4.25), tc("#c8323a"))         # flower box
    for k in range(4): T.ell(f"fl{i}{k}", (0.12, 0.1, 0.1), (x - 0.36 + 0.24 * k, 1.38, 4.42), M["green"] if k % 2 else tc("#f2a0c0"))
# barber pole on a bracket between window and door
PX, PY = 1.1, 1.22
T.box("pbr", (0.08, 0.5, 0.08), (PX, PY + 0.2, 2.5), M["metal"]); T.box("pbr2", (0.08, 0.5, 0.08), (PX, PY + 0.2, 0.95), M["metal"])
T.cyl("pcap_t", 0.11, 0.12, (PX, PY, 2.42), M["metal"]); T.cyl("pcap_b", 0.11, 0.12, (PX, PY, 1.0), M["metal"])
pole = T.cyl("pole", 0.085, 1.32, (PX, PY, 1.71), M["pole"], seg=32)
me = pole.data; me.uv_layers.new(); uvl = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        v = me.vertices[me.loops[li].vertex_index].co
        uvl[li].uv = ((math.atan2(v.y, v.x) / (2 * math.pi)) % 1.0, (v.z + 0.66) / 1.32 * 1.4)
T.ell("globe", (0.11, 0.11, 0.11), (PX, PY, 2.6), M["globe"])

# ---------------------------------------------------------------- the rest of the street (both sides)
PAL = ["#efdcbc", "#9ec7c0", "#e8a07a", "#c7b6e0", "#f2cf7a", "#a9c98a", "#e6b8b0", "#8fb8de", "#f0e6d2", "#d98b6a"]
AWN = [M["awn"], M["awn2"], M["awn3"]]
DOORC = ["#3f6db0", "#2f8f6a", "#a8432f", "#5a4466"]

def building(x0, x1, h, side, k):
    """side +1: north row (front at y=1.6, faces -Y); -1: south row (front at y=-16.3, faces +Y)."""
    y = 1.6 if side > 0 else -16.3
    far = side < 0 or x1 < -6 or x0 > 6
    c = FAR if far else W
    if k % 4 == 1 and not far: mat = M["brick2"]
    elif k % 5 == 3: mat = M["brick"]
    else: mat = tc(PAL[k % len(PAL)])
    facade(x0, x1, h, mat, y=y, c=c, depth=6.0)
    fy = y - 0.08 * side                                 # just in front of the facade (towards the street)
    T.box(f"corn{k}{side}", (x1 - x0 + 0.3, 0.45, 0.28), ((x0 + x1) / 2, fy, h), M["trim"], c=c)
    wm = M["win2"] if k % 3 else M["win"]
    nwin = max(1, int((x1 - x0) / 1.9))
    for j, z in enumerate(np.arange(3.6, h - 0.9, 2.4)):
        for i in range(nwin):
            x = x0 + (i + 0.5) * (x1 - x0) / nwin
            o = T.box(f"bw{k}_{side}_{i}_{j}", (0.9, 0.05, 1.3), (x, fy + 0.04 * side, z), wm, c=c); uvplane(o)
            T.box(f"bws{k}_{side}_{i}_{j}", (1.1, 0.22, 0.1), (x, fy, z - 0.7), M["trim"], c=c)
    o = T.box(f"sw{k}{side}", ((x1 - x0) * 0.55, 0.05, 1.5), (x0 + (x1 - x0) * 0.4, fy + 0.04 * side, 1.3), M["win"], c=c); uvplane(o)
    T.box(f"sd{k}{side}", (0.9, 0.05, 2.1), (x0 + (x1 - x0) * 0.82, fy + 0.04 * side, 1.05), tc(DOORC[k % 4]), c=c)
    if k % 2 == 0:
        a = T.box(f"aw{k}{side}", ((x1 - x0) * 0.7, 1.1, 0.06), (x0 + (x1 - x0) * 0.42, fy - 0.5 * side, 2.55), AWN[k % 3],
                  c=c, rot=(math.radians(-22 * side), 0, 0)); uvplane(a)
    if k % 3 == 2:
        T.box(f"chim{k}{side}", (0.5, 0.5, 1.2), (x0 + 0.8, y + 2.0 * side, h + 0.6), tc("#a8432f"), c=c)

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
far_tree_m = (tc("#5aa04a", (0.42, 0.5, 0.7)), tc("#3e8c44", (0.42, 0.5, 0.7)), tc("#7cbf5a", (0.42, 0.5, 0.7)))
for i in range(22):
    tx, ty = XF + 2 + rng.uniform(0, 30), rng.uniform(-22, 8)
    hh = rng.uniform(3.0, 6.0)
    T.cyl(f"ptr{i}", 0.2, hh, (tx, ty, hh / 2), tc("#7a5236"), c=FAR, seg=8)
    T.ell(f"ptc{i}", (1.8, 1.8, 2.0) if i % 2 else (2.2, 2.2, 1.8), (tx, ty, hh + 0.8), far_tree_m[i % 3], c=FAR, seg=16, rings=10)
TWX, TWY = XF + 26, -10
T.box("tower", (4.0, 4.0, 22.0), (TWX, TWY, 11.0), tc("#e8d2b0"), c=FAR)
T.box("towtop", (4.6, 4.6, 0.6), (TWX, TWY, 22.3), M["trim"], c=FAR)
T.cyl("towroof", 3.3, 5.0, (TWX, TWY, 25.1), tc("#3f6db0"), c=FAR, seg=4, r2=0.05, rot=(0, 0, math.radians(45)))
T.cyl("clock", 1.3, 0.1, (TWX - 2.05, TWY, 18.0), T.flat("clockm", "#fff6e0", 1.0), c=FAR, rot=(0, math.radians(90), 0))
for i, (hx, hy, rx, rz, col) in enumerate(((XF + 120, 30, 70, 26, "#7fae8c"), (XF + 150, -60, 90, 34, "#8fa9c8"),
                                         (XF + 100, -20, 50, 14, "#93c07a"), (XF + 200, 10, 120, 50, "#a2b4d6"))):
    T.ell(f"hill{i}", (rx, rx * 0.8, rz), (hx, hy, -2), tc(col, (0.75, 0.75, 0.88)), c=FAR, seg=32, rings=16)

# ---------------------------------------------------------------- street furniture
def tree(name, x, y, h=2.6, c=W, r=1.0):
    T.cyl(f"{name}_t", 0.11, h, (x, y, h / 2), tc("#7a5236"), c=c, seg=12)
    T.ell(f"{name}_c", (1.0 * r, 1.0 * r, 1.1 * r), (x, y, h + 0.5 * r), M["green2"], c=c)
    T.ell(f"{name}_c2", (0.7 * r, 0.7 * r, 0.7 * r), (x + 0.5 * r, y - 0.3 * r, h + 0.1), M["green"], c=c)
    T.cyl(f"{name}_g", 0.45, 0.05, (x, y, 0.025), M["dark"], c=c, seg=16)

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

for i, xx in enumerate((-9.5, 4.8, 12.0, 19.5, 27.0, 34.5, 42.0)):
    tree(f"tr{i}", xx, -2.1, 2.6, c=FAR)
for i, xx in enumerate((-13.0, 8.6, 16.0, 23.5, 31.0, 38.5, 46.0)):
    lamp(f"lp{i}", xx, -2.2, c=FAR)
for i, xx in enumerate((6.5, 14.0, 22.0, 30.0, 40.0, 52.0, 64.0)):
    tree(f"tro{i}", xx, -13.4, 2.8, c=FAR, r=1.1)
    lamp(f"lpo{i}", xx + 3.5, -13.4, c=FAR)
bench("bench0", 4.4, 1.0, c=FAR, yaw=math.radians(180))
bike("bike0", 6.2, -1.95, c=FAR, yaw=math.radians(8))
hydrant("hyd0", 2.6, -2.25)
sandwich("board0", -2.0, 0.65, yaw=math.radians(-70))
planter("pl0", 3.0, 1.15, c=FAR, flowers="#f6d24a"); planter("pl1", -2.45, 1.15, flowers="#f2a0c0")
planter("pl2", 6.3, 1.1, c=FAR, flowers="#e8584a"); planter("pl3", -6.5, 1.1, c=FAR)
car("car0", 9.0, -3.75, "#e8584a", c=FAR); car("car1", 22.0, -3.75, "#5cc7b2", c=FAR); car("car2", 35.0, -11.7, "#f2c14a", c=FAR, yaw=math.pi)
car("car3", -9.0, -3.75, "#7a8fd8", c=FAR)
# foreground props near the camera (blurred by DOF)
planter("fg0", -3.0, -0.55, c=FAR, r=0.26, h=0.42, flowers="#f2a0c0")

# ---------------------------------------------------------------- cast
cust = Char("cust", shirt="#3a6fd0", hair="#2b211e", hair_style="mop")
barb = Char("barb", shirt="#f4f0e8", hat="cap", hat_col="#c8323a", moustache=True, hair="#4a3326", hair_style="none", apron="#ffffff")
def scissors():
    """hinge at the origin, blades along +Y (tapered to a point), red finger rings behind the hinge (-Y)."""
    met = T.toon("steel", "#aab3c8", shadow=(0.5, 0.52, 0.75)); o = bpy.data.objects.new("scis", None); T.link(o, "rigs")
    parts = []
    for k in (0, 1):
        bm_ = T.bm_box(0.055, 0.36, 0.02)
        for v in bm_.verts:
            yy = v.co.y + 0.18; v.co = Vector((v.co.x * (1.0 - 0.8 * yy / 0.36) + (0.012 if k else -0.012), yy, v.co.z + (0.006 if k else -0.006)))
        b = T.mesh_obj(f"blade{k}", bm_, met, "chars", smooth=False); b.parent = o
        r = torus(f"ring{k}", 0.042, 0.013, (0.045 * (1 if k else -1), -0.07, 0), (0, 0, 0), T.toon("handle", "#d8323a"), c="chars", seg=20, rs=8)
        r.parent = b
        parts.append(b)
    return o, parts
scis, blades = scissors()
bm = T.bm_sphere(1.0, 20, 12)
for v in bm.verts:
    x_, y_, z_ = v.co; kk = 1 - max(0, z_) * 0.85; v.co = Vector((x_ * 0.035 * kk, y_ * 0.02 * kk, z_ * 0.05))
sweat = T.mesh_obj("sweat", bm, T.toon("sweatm", "#8fd0ff", shadow=(0.7, 0.75, 0.95)), "chars")

cam = T.camera(30)

# ---------------------------------------------------------------- animation helpers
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

# ---------------------------------------------------------------- staging
SNAP = 86
CX, CY, CYAW = -0.9, -1.15, math.radians(-75)            # customer on the sidewalk, 3/4 to camera
DOOR = (DX, 2.05)                                          # barber starts inside the shop
BEND = (-0.72, -0.56)                                      # barber ends just behind the customer's right shoulder
BYAW_END = math.radians(-50)

def frame(f):
    t = f / 30.0
    pole.rotation_euler = (0, 0, -f * 0.09)
    shock = f >= SNAP
    # ---- customer
    hy = lerp(0.35, -0.45, ss((f - 40) / 12)) if f < 70 else -0.45
    expr = "confused" if f < 52 else ("smile" if f < SNAP else "shock")
    blink = 1 if f in (24, 25, 26, 120, 121, 122) else 0
    lean = 0.0 if not shock else -0.12 * eo((f - SNAP) / 6)
    bob = 0.006 * math.sin(t * 2.6) + (0.02 * math.exp(-(f - SNAP) / 5) * math.cos((f - SNAP) * 1.4) if shock else 0)
    armR = (-0.08, -0.12, 0.98) if f < 52 else None       # scratches head
    armL = None
    if shock:
        k = eo((f - SNAP) / 5)
        armL = tuple(vl((0.17, 0.0, 0.43), (0.15, -0.16, 0.95), k))   # hands fly up to the cheeks
        armR = tuple(vl((-0.17, 0.0, 0.43), (-0.1, -0.17, 0.66), k))
    cust.pose(CX, CY, yaw=CYAW, bob=bob, lean=lean, head_yaw=hy, head_tilt=0.08 if f < 52 else 0,
              expr=expr, blink=blink, look=1 if f < 52 else -1, armR=armR, armL=armL)
    if shock:
        k = eo((f - SNAP) / 4); hw = cust.head.matrix_world @ Vector((-0.2, -0.05, 0.1))
        sweat.location = hw + Vector((0, 0, -0.04 * ss((f - SNAP) / 40))); sweat.scale = (k, k, k)
    else:
        sweat.scale = (0, 0, 0)
    # ---- barber: out of the door (-Y), curves towards the customer, turns, raises scissors, snips at the hair
    hinge.rotation_euler = (0, 0, math.radians(105) * eo((f - 6) / 10, 3))      # door swings open outwards
    u = ss((f - 12) / 44)
    mid = Vector((DOOR[0], DOOR[1] - 1.3, 0))
    p0, p2 = Vector((DOOR[0], DOOR[1], 0)), Vector((BEND[0], BEND[1], 0))
    bp = (1 - u) ** 2 * p0 + 2 * (1 - u) * u * mid + u * u * p2           # quadratic bezier path
    du = (2 * (1 - u) * (mid - p0) + 2 * u * (p2 - mid))
    walking = 12 < f < 56
    wyaw = math.atan2(du.x, -du.y) if du.length > 1e-4 else 0.0
    turn = ss((f - 52) / 12)
    yaw = lerp(wyaw, BYAW_END, turn) if f > 12 else 0.0
    legs = walk_feet((f - 12) / 12.0) if walking else None
    bbob = 0.012 * abs(math.sin((f - 12) / 12.0 * math.pi)) if walking else 0.005 * math.sin(t * 2.2)
    ch = head_c(cust)
    side = (Vector((bp.x, bp.y, 0)) - Vector((ch.x, ch.y, 0)))
    side = side.normalized() if side.length > 1e-4 else Vector((1, 0, 0))
    hair_pt = ch + side * 0.1 + Vector((0, 0, 0.16))                      # crown hair on the barber's side
    hand_pt = Vector((bp.x, bp.y, 0)).lerp(Vector((ch.x, ch.y, 0)), 0.5) + Vector((0, 0, ch.z + 0.2))   # brow height, between heads
    raise_k = ss((f - 60) / 14)
    up_pt = to_local(bp.x, bp.y, yaw, Vector((bp.x, bp.y, 1.18)) + (Vector((ch.x, ch.y, 0)) - Vector((bp.x, bp.y, 0))) * 0.25)
    rest = Vector((0.17, 0.0, 0.43))
    snip_k = ss((f - 76) / 8)
    tgt_l = rest.lerp(up_pt, raise_k)
    if f > 76:
        tgt_l = up_pt.lerp(to_local(bp.x, bp.y, yaw, hand_pt), snip_k)
        if f > 84: tgt_l = tgt_l + Vector((0, 0, 0.015 * math.sin((f - 84) * 1.3)))
    snip = 0.5 + 0.5 * math.cos((f - 84) * 1.25) if f > 84 else 1.0
    barb.pose(bp.x, bp.y, yaw=yaw, bob=bbob, expr="smile" if f < 62 else "grin", blink=1 if f in (70, 71, 72) else 0,
              look=1, armL=tuple(tgt_l), legs=legs, head_yaw=0.25 * ss((f - 66) / 10))
    hw = barb.hand_world("L"); scis.location = hw
    dirv = (hair_pt - hw); dirv = dirv.normalized() if dirv.length > 1e-3 else Vector((0, 0, 1))
    dirv = (dirv + Vector((0, 0, 1.2 * (1 - snip_k)))).normalized()      # blades up, then pointing into the hair
    scis.rotation_euler = dirv.to_track_quat("Y", "Z").to_euler()
    blades[0].rotation_euler = (0, 0, 0.3 + 0.2 * snip); blades[1].rotation_euler = (0, 0, -0.3 - 0.2 * snip)
    # ---- camera: ease-out burst in (0-14), slow push, small burst on the smile (52), snap zoom + flip shake (86)
    hc, hb = head_c(cust), head_c(barb)
    grp = (hc + hb) / 2
    A = Vector((-7.2, -2.4, 1.3)); Bp = Vector((-4.7, -1.75, 1.0))
    p = A.lerp(Bp, eo(f / 14, 3)) + Vector((1, 0.08, -0.02)) * 0.004 * max(0, f - 14)
    p = p + Vector((0.32, 0.08, -0.02)) * eo((f - 52) / 10, 3)
    aim_t = Vector((CX + 0.6, CY + 0.75, 0.8)).lerp(Vector((grp.x, grp.y, 0.86)), ss((f - 20) / 40))
    lens = lerp(24, 30, eo(f / 14, 3)) + 2.0 * eo((f - 52) / 10, 3)
    roll = math.radians(-2.5)
    fst = lerp(2.4, 1.6, eo((f - 52) / 10, 3))
    if shock:
        k = eo((f - SNAP) / 7, 3)
        aim_t = aim_t.lerp(Vector((grp.x, grp.y, grp.z - 0.18)), k)
        orb = Matrix.Rotation(math.radians(15) * k, 4, "Z")                # orbit so the barber tucks in behind
        p = grp + orb @ (p - grp); p.z = p.z
        fwd = (aim_t - p); fwd.z = 0; fwd.normalize()
        p = p + fwd * 0.8 * k + Vector((0, 0, -0.1 * k))          # dolly in + drop with the snap
        lens += 22 * k; roll = math.radians(lerp(-2.5, -7.0, k)); fst = lerp(fst, 1.1, k)
        if f - SNAP < 8:
            s_ = (1 if (f - SNAP) % 2 else -1) * 0.025 * (1 - (f - SNAP) / 8); p = p + Vector((0, s_, s_ * 0.6))
    pts = []
    for ch_ in (cust, barb):
        c_ = head_c(ch_)
        pts += [c_ + Vector((0, 0, 0.36)), c_ + Vector((0.24, 0, 0)), c_ + Vector((-0.24, 0, 0)), c_ + Vector((0, 0.24, 0)),
                c_ + Vector((0, -0.24, 0))]
        pts += [h + Vector((0, 0, 0.05)) for h in (ch_.hand_world("L"), ch_.hand_world("R")) if h.z > 0.55]   # raised hands only
        for nm in ("uarmL", "uarmR", "farmL", "farmR"):                                                  # elbows
            sg = ch_.seg[nm]; a_ = sg.matrix_world @ Vector((0, 0, 0.5)); b_ = sg.matrix_world @ Vector((0, 0, -0.5))
            pts += [q for q in (a_, b_) if q.z > 0.6]
    pts.append(scis.location + dirv * 0.38)
    pts += [Vector((CX, CY, -0.06)), Vector((bp.x, bp.y, -0.06))]                   # keep the feet (plus a sliver of ground) in frame
    fit_lens(p, aim_t, roll, lens, pts, mx=0.86 if not shock else 0.93, recentre=ss((f - 40) / 30))
    cam.data.dof.focus_distance = (hc - p).length
    cam.data.dof.aperture_fstop = fst

PO.setup(sc, scale)
if os.environ.get("PREVIEW"):          # quick framing check: no ink, few samples
    sc.render.use_freestyle = False; sc.eevee.taa_render_samples = 4
for f in frames:
    sc.frame_set(f); frame(f)
    print("frame", f, "lens", round(cam.data.lens, 1), flush=True)
    sc.render.filepath = os.path.join(out_dir, f"f{f:04d}.png")
    t0 = time.time(); bpy.ops.render.render(write_still=True); print("frame", f, round(time.time() - t0, 1), flush=True)
