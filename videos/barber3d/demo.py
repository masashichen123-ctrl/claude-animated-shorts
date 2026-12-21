# 5 s look demo: barbershop street, a customer and the barber, toon 3D in EEVEE.
# usage: python demo.py <out_dir> <frames a-b or list> [scale]
import bpy, sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
import toon3d as T, paint as P, faces as F
from char3d import Char

out_dir = sys.argv[1]; spec = sys.argv[2]; scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
frames = list(range(int(spec.split("-")[0]), int(spec.split("-")[1]) + 1)) if "-" in spec else [int(x) for x in spec.split(",")]
os.makedirs(out_dir, exist_ok=True)
if not os.path.exists(os.path.join(F.__file__.rsplit("/", 1)[0], "faces", "shock_0_1.png")):
    F.write_all(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces"))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = T.scene_setup((int(1080 * scale), int(1920 * scale)))
for c in ("world", "chars", "noline", "rigs"): T.coll(c)
T.sky(top="#3f7fd6", horizon="#cfe2f4", ground="#a59b94")
sun = T.sun((0.55, 0.75, -0.62), energy=4.2, col="#fff0d6", angle=2.0)
T.ink(world_px=2.6 * scale, char_px=4.4 * scale)

def emit_tex(name, path, strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    o = N.new("ShaderNodeOutputMaterial"); i = N.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(path)
    e = N.new("ShaderNodeEmission"); e.inputs["Strength"].default_value = strength
    L.new(i.outputs[0], e.inputs[0]); L.new(e.outputs[0], o.inputs[0]); return m

def uvplane(o):  # 0..1 UVs on the largest face of a box
    me = o.data
    if not me.uv_layers: me.uv_layers.new()
    uv = me.uv_layers.active.data
    for p in me.polygons:
        n = p.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        vs = [me.vertices[me.loops[li].vertex_index].co for li in p.loop_indices]
        idx = [(1, 2), (0, 2), (0, 1)][ax]
        lo = [min(v[k] for v in vs) for k in idx]; hi = [max(v[k] for v in vs) for k in idx]
        for li, v in zip(p.loop_indices, vs):
            uv[li].uv = ((v[idx[0]] - lo[0]) / max(1e-6, hi[0] - lo[0]), (v[idx[1]] - lo[1]) / max(1e-6, hi[1] - lo[1]))

# ---------------------------------------------------------------- materials
M = dict(
    brick=T.toon("brick", "#ffffff", tex=P.brick("brick", "#b9614a", "#77504a")),
    brick2=T.toon("brick2", "#ffffff", tex=P.brick("brick2", "#8f6aa8", "#5a4466", seed=7)),
    plaster=T.toon("plaster", "#efdcbc"),
    plaster2=T.toon("plaster2", "#9ec7c0"),
    trim=T.toon("trim", "#f3ecdf"),
    pave=T.toon("pave", "#ffffff", tex=P.tiles("pave", "#d3c6b6", "#968a80", 6)),
    road=T.toon("road", "#ffffff", tex=P.asphalt("road", "#5e5b6b")),
    curb=T.toon("curb", "#c9c3bb"),
    wood=T.toon("wood", "#ffffff", tex=P.planks("door", "#3f6db0", "#21365e", 4)),
    awn=T.toon("awn", "#ffffff", tex=P.awning("awning")),
    green=T.toon("green", "#5fae4a", shadow=(0.42, 0.5, 0.7)),
    green2=T.toon("green2", "#3e8c44", shadow=(0.42, 0.5, 0.7)),
    pot=T.toon("pot", "#c46a3c"),
    metal=T.toon("metal", "#c9ccd6", shadow=(0.55, 0.55, 0.78)),
    dark=T.toon("dark", "#3a3446"),
    pole=T.toon("polemat", "#ffffff", tex=P.stripes("pole", ("#d8323a", "#fbf6ee", "#2f5fb3", "#fbf6ee"), 2), shadow=(0.7, 0.66, 0.85)),
    globe=T.flat("globe", "#fff7e8", 3.0),
    win=emit_tex("win", P.window("win", "#ffcf8a", "#f2ead8"), 1.15),
    win2=emit_tex("win2", P.window("win2", "#8fb3d8", "#efe6d4", panes=(2, 3)), 1.0),
    sign=emit_tex("signm", P.sign("sign", "BARBER"), 1.0),
)

W, B = "world", "chars"
# ground
pv = T.box("sidewalk", (30, 4.2, 0.12), (0, -0.5, -0.06), M["pave"]); T.uv_box(pv, 1.6)
T.box("curb", (30, 0.22, 0.16), (0, -2.66, -0.04), M["curb"])
rd = T.box("road", (30, 14, 0.1), (0, -9.8, -0.17), M["road"]); T.uv_box(rd, 3.0)
# shop facade (x -2.6..2.6) + neighbours
def facade(x0, x1, h, mat, scale_uv=2.0, y=1.6):
    o = T.box(f"fac_{x0}", (x1 - x0, 0.3, h), ((x0 + x1) / 2, y + 0.15, h / 2), mat); T.uv_box(o, scale_uv); return o
facade(-2.6, 2.6, 6.6, M["brick"])
facade(-9.0, -2.6, 8.2, M["plaster"])
facade(2.6, 9.0, 7.4, M["brick2"])
T.box("cornice", (5.4, 0.45, 0.25), (0, 1.55, 6.6), M["trim"])
T.box("cornice2", (6.6, 0.4, 0.22), (-5.8, 1.58, 8.2), M["trim"])
T.box("cornice3", (6.6, 0.4, 0.22), (5.8, 1.58, 7.4), M["trim"])
# shop front: big window, door, sign, awning
w = T.box("shopwin", (2.0, 0.05, 1.6), (1.2, 1.58, 1.35), M["win"]); uvplane(w)
T.box("winframe_b", (2.2, 0.22, 0.12), (1.2, 1.52, 0.5), M["trim"]); T.box("winframe_t", (2.2, 0.2, 0.12), (1.2, 1.52, 2.2), M["trim"])
T.box("winframe_l", (0.12, 0.2, 1.8), (0.15, 1.52, 1.35), M["trim"]); T.box("winframe_r", (0.12, 0.2, 1.8), (2.25, 1.52, 1.35), M["trim"])
T.box("plinth", (5.2, 0.2, 0.45), (0, 1.5, 0.22), M["dark"])
d = T.box("door", (0.95, 0.08, 2.15), (-1.5, 1.56, 1.08), M["wood"]); uvplane(d)
T.box("door_t", (1.15, 0.2, 0.12), (-1.5, 1.5, 2.2), M["trim"])
T.box("knob", (0.07, 0.07, 0.07), (-1.15, 1.5, 1.05), M["metal"])
s = T.box("sign", (2.8, 0.08, 0.7), (0.15, 1.5, 3.25), M["sign"]); uvplane(s)
aw = T.box("awning", (3.2, 1.0, 0.06), (0.4, 1.05, 2.55), M["awn"], rot=(math.radians(-22), 0, 0)); uvplane(aw)
for i in range(8):
    T.box(f"awv{i}", (0.4, 0.04, 0.18), (0.4 - 1.4 + 0.4 * i, 0.56, 2.3), M["awn"] if i % 2 else M["trim"])
# upper windows
for i, x in enumerate((-1.4, 0.2, 1.8)):
    o = T.box(f"uw{i}", (0.9, 0.05, 1.3), (x, 1.58, 4.6), M["win2"]); uvplane(o)
    T.box(f"uws{i}", (1.1, 0.25, 0.1), (x, 1.5, 3.9), M["trim"])
for i, x in enumerate((-7.5, -4.2, 4.2, 7.5)):
    for j, z in enumerate((1.6, 4.2)):
        o = T.box(f"nw{i}{j}", (1.0, 0.05, 1.4), (x, 1.58, z), M["win2"]); uvplane(o)
        T.box(f"nws{i}{j}", (1.2, 0.25, 0.1), (x, 1.5, z - 0.75), M["trim"])
# barber pole on a bracket right of the window
PX, PY = -0.42, 1.22
T.box("pbr", (0.08, 0.5, 0.08), (PX, PY + 0.2, 2.5), M["metal"]); T.box("pbr2", (0.08, 0.5, 0.08), (PX, PY + 0.2, 0.95), M["metal"])
T.cyl("pcap_t", 0.11, 0.12, (PX, PY, 2.42), M["metal"]); T.cyl("pcap_b", 0.11, 0.12, (PX, PY, 1.0), M["metal"])
pole = T.cyl("pole", 0.085, 1.32, (PX, PY, 1.71), M["pole"], seg=32)
me = pole.data; me.uv_layers.new(); uvl = me.uv_layers.active.data
for p in me.polygons:
    for li in p.loop_indices:
        v = me.vertices[me.loops[li].vertex_index].co
        uvl[li].uv = ((math.atan2(v.y, v.x) / (2 * math.pi)) % 1.0, (v.z + 0.66) / 1.32 * 1.4)
glob = T.ell("globe", (0.11, 0.11, 0.11), (PX, PY, 2.6), M["globe"])
# street props: planters, bushes, lamp post, bench
for i, x in enumerate((-2.2, 3.4, -3.6)):
    T.box(f"pot{i}", (0.6, 0.45, 0.42), (x, 1.15, 0.21), M["pot"])
    T.ell(f"bush{i}", (0.36, 0.28, 0.3), (x, 1.15, 0.58), M["green"])
T.cyl("lamp", 0.05, 3.6, (-3.2, -1.9, 1.8), M["dark"], seg=12)
T.ell("lamph", (0.16, 0.16, 0.22), (-3.2, -1.9, 3.7), T.flat("lampg", "#fff1d0", 1.6))
for i, x in enumerate((-6.4, 6.0)):
    T.cyl(f"tr{i}", 0.12, 2.4, (x, -1.6, 1.2), T.toon("trunk", "#7a5236"), seg=12)
    T.ell(f"tc{i}", (1.1, 1.1, 1.2), (x, -1.6, 3.0), M["green2"])

# ---------------------------------------------------------------- cast
cust = Char("cust", shirt="#3a6fd0", hair="#2b211e", hair_style="mop")
barb = Char("barb", shirt="#f4f0e8", hat="cap", hat_col="#c8323a", moustache=True, hair="#4a3326", hair_style="none", apron="#ffffff")
# scissors prop
def scissors():
    met = M["metal"]; o = bpy.data.objects.new("scis", None); T.link(o, "rigs")
    parts = []
    for k in (0, 1):
        b = T.box(f"blade{k}", (0.025, 0.16, 0.012), (0, -0.08, 0), met, c="chars"); b.parent = o
        rgm = bpy.data.meshes.new(f"ring{k}"); import bmesh
        bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=16, radius=0.035)
        bm.to_mesh(rgm); bm.free(); r = bpy.data.objects.new(f"ring{k}", rgm); T.link(r, "chars"); rgm.materials.append(T.toon("handle", "#d8323a"))
        r.parent = b; r.location = (0, 0.1, 0); r.rotation_euler = (math.pi / 2, 0, 0)
        parts.append(b)
    return o, parts
scis, blades = scissors()
# sweat drop
import bmesh
bm = T.bm_sphere(1.0, 20, 12)
for v in bm.verts:
    x, y, z = v.co; k = 1 - max(0, z) * 0.85; v.co = Vector((x * 0.035 * k, y * 0.02 * k, z * 0.05))
sweat = T.mesh_obj("sweat", bm, T.toon("sweatm", "#8fd0ff", shadow=(0.7, 0.75, 0.95)), "chars")

cam = T.camera(32)

# ---------------------------------------------------------------- animation
def ss(t): t = max(0.0, min(1.0, t)); return t * t * t * (t * (6 * t - 15) + 10)
def eo(t, k=4.0): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** k          # ease-out burst
def lerp(a, b, t): return a + (b - a) * t
def vl(a, b, t): return Vector(a).lerp(Vector(b), t)

def walk_feet(phase, stride=0.22, lift=0.07):
    """foot targets for a walk toward local -Y; phase in steps"""
    out = []
    for s, sx in ((0, 1), (1, -1)):
        ph = (phase + 0.5 * s) % 1.0
        if ph < 0.5: f = -stride / 2 + stride * ss(ph / 0.5); z = math.sin(ph / 0.5 * math.pi) * lift   # swing
        else: f = stride / 2 - stride * ((ph - 0.5) / 0.5); z = 0                                      # stance
        out.append((0.075 * sx, -f, z))
    return out

SNAP = 86
def frame(f):
    t = f / 30.0
    # pole spins (stripes climb)
    pole.rotation_euler = (0, 0, -f * 0.09)
    # customer
    shock = f >= SNAP
    hy = lerp(0.55, -0.35, ss((f - 40) / 12)) if f < 70 else -0.35
    expr = "confused" if f < 52 else ("smile" if f < SNAP else "shock")
    blink = 1 if f in (24, 25, 26, 120, 121, 122) else 0
    lean = 0.0 if not shock else -0.12 * eo((f - SNAP) / 6)
    bob = 0.006 * math.sin(t * 2.6) + (0.02 * math.exp(-(f - SNAP) / 5) * math.cos((f - SNAP) * 1.4) if shock else 0)
    armR = None
    if f < 52: armR = (-0.08, -0.12, 0.98)      # scratches head
    cust.pose(0.25, 0.2, yaw=math.radians(-12), bob=bob, lean=lean, head_yaw=hy, head_tilt=0.08 if f < 52 else 0,
              expr=expr, blink=blink, look=1 if f < 52 else -1, armR=armR,
              armL=(0.26, -0.05, 0.62) if shock else None)
    # sweat drop
    if shock:
        k = eo((f - SNAP) / 4); hw = cust.head.matrix_world @ Vector((-0.2, -0.05, 0.1))
        sweat.location = hw + Vector((0, 0, -0.04 * ss((f - SNAP) / 40))); sweat.scale = (k, k, k)
    else:
        sweat.scale = (0, 0, 0)
    # barber steps out of the door, raises scissors
    u = ss((f - 18) / 40)
    bx, by = lerp(-1.5, -0.72, u), lerp(1.25, 0.28, u)
    walking = 18 < f < 58
    legs = walk_feet((f - 18) / 13.0) if walking else None
    raise_k = ss((f - 62) / 18)
    snip = 0.5 + 0.5 * math.sin((f - 80) * 1.2) if f > 80 else 1.0
    hand = vl((-0.2, -0.05, 0.28), (-0.2, -0.14, 0.95), raise_k)
    barb.pose(bx, by, yaw=math.radians(25) * u, bob=(0.012 * abs(math.sin((f - 18) / 13.0 * math.pi)) if walking else 0.005 * math.sin(t * 2.2)),
              expr="smile" if f < 62 else "grin", blink=1 if f in (70, 71, 72) else 0, look=1, armR=hand, legs=legs)
    hw = barb.hand_world("R"); scis.location = hw; scis.rotation_euler = (math.radians(-60), 0, barb.root.rotation_euler.z + 0.3)
    blades[0].rotation_euler = (0, 0, 0.35 * snip); blades[1].rotation_euler = (0, 0, -0.35 * snip)
    # camera: ease-out burst in, creeping push, snap zoom + flip shake on the shock
    a = (2.4, -5.2, 1.7); b = (1.5, -3.6, 1.45)
    p = vl(a, b, eo(f / 14, 3)) + (Vector(b) - Vector(a)) * 0.004 * max(0, f - 14)
    tgt = Vector((-0.3, 0.6, 1.3)).lerp(Vector((-0.2, 0.4, 1.12)), eo((f - SNAP) / 8, 3) if shock else 0)
    lens = 30 + (4.5 * eo((f - SNAP) / 8, 3) if shock else 0)
    if shock and f - SNAP < 8:
        s = (1 if (f - SNAP) % 2 else -1) * 0.02 * (1 - (f - SNAP) / 8); p = p + Vector((s, 0, s * 0.6))
    T.aim(cam, p, tgt, roll=math.radians(-3), lens=lens, focus=(Vector((0.25, 0.2, 1.1)) - p).length, fstop=2.0)

for f in frames:
    sc.frame_set(f); frame(f)
    sc.render.filepath = os.path.join(out_dir, f"f{f:04d}.png")
    t0 = time.time(); bpy.ops.render.render(write_still=True); print("frame", f, round(time.time() - t0, 1), flush=True)
