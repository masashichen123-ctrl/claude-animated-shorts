"""
COASTAL CLIFF SUNSET  |  15 s red sports car commercial  |  Blender 5.2 blockout
-------------------------------------------------------------------------------
Builds and animates the whole shot from simple shapes. Nothing is rendered.

Run headless:   blender -b -P coastal_cliff_car_blockout.py
(add  -a  after the script name to render the animation in the same command,
 or save the .blend from your own pipeline)

THE SHOT (one continuous move, frames 1-361 @ 24 fps, 28 mm lens)
  0.0-4.2 s   High drone over the ocean, behind and seaward of the car. Sun just
              above the sea horizon, road sweeping left along the cliffs, sea stacks.
  4.2-7.2 s   Drone glides down and crosses in behind the car into a low chase view.
  7.2-10.2 s  Swings round the inland side into a tracking side profile with the
              ocean and the sunset behind the car.
  10.2-15 s   Pulls ahead and settles into a low front 3/4 hero tracking shot,
              coastline curving away behind the car.

Units: metres. World +X is the general direction of travel, ocean is on -Y,
hills on +Y. The car drives in the seaward lane, right beside the cliff edge.
"""

import bpy
import bmesh
import math
import random
from bisect import bisect_right
from mathutils import Vector, Matrix

# =============================================================================
# 0. SETTINGS
# =============================================================================
FPS = 24
FRAME_START, FRAME_END = 1, 361
NUM_FRAMES = FRAME_END - FRAME_START + 1
CAR_SPEED = 22.0            # m/s (about 80 km/h)
ROAD_HALF = 4.0             # 8 m wide two-lane road
LANE = -1.9                 # car lane centre: the seaward lane, right beside the cliff edge
CAR_START_X = 260.0         # start of a long left-hand sweeper (keeps the sun over the sea)
SEC_STEP = 2.5              # spacing of terrain cross-sections (m)
LENS_MM = 28.0
SUN_ELEVATION_DEG = 4.0
SUN_RIGHT_OF_ROAD_DEG = 6.0 # sun sits slightly right of the road heading, over the sea
TAU = 2.0 * math.pi
rng = random.Random(7)


# =============================================================================
# 1. CLEAN START
# =============================================================================
scene = bpy.context.scene
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
for coll in list(bpy.data.collections):
    bpy.data.collections.remove(coll)
for blocks in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    for block in list(blocks):
        if block.users == 0:
            blocks.remove(block)


def new_collection(name):
    coll = bpy.data.collections.new(name)
    scene.collection.children.link(coll)
    return coll


COL_SKY = new_collection("Sky_And_Ocean")
COL_TERRAIN = new_collection("Terrain")
COL_ROAD = new_collection("Road")
COL_CAR = new_collection("Car")
COL_CAM = new_collection("Camera")
COL_LIGHT = new_collection("Lights")


# =============================================================================
# 2. MATERIALS (solid colours, diffuse_color drives the Workbench preview)
# =============================================================================
def srgb_to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def make_mat(name, srgb, emission=0.0):
    lin = [srgb_to_linear(c) for c in srgb]
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (lin[0], lin[1], lin[2], 1.0)
    mat.roughness = 0.6
    # Mirror the colour into the Principled BSDF so EEVEE/Cycles match too.
    try:
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs["Base Color"].default_value = (lin[0], lin[1], lin[2], 1.0)
            if emission > 0.0:
                bsdf.inputs["Emission Color"].default_value = (lin[0], lin[1], lin[2], 1.0)
                bsdf.inputs["Emission Strength"].default_value = emission
    except Exception:
        pass
    return mat


M = {
    "ocean":      make_mat("MAT_Ocean",          (0.09, 0.26, 0.40)),
    "foam":       make_mat("MAT_SurfFoam",       (0.90, 0.92, 0.93)),
    "cliff":      make_mat("MAT_CliffSandstone", (0.74, 0.47, 0.28)),
    "grass":      make_mat("MAT_DryGrass",       (0.55, 0.52, 0.27)),
    "hill":       make_mat("MAT_CoastalScrub",   (0.40, 0.44, 0.22)),
    "shrub":      make_mat("MAT_Shrub",          (0.24, 0.33, 0.15)),
    "gravel":     make_mat("MAT_GravelShoulder", (0.62, 0.56, 0.47)),
    "asphalt":    make_mat("MAT_Asphalt",        (0.17, 0.17, 0.18)),
    "paint":      make_mat("MAT_RoadPaint",      (0.94, 0.94, 0.92)),
    "rail":       make_mat("MAT_Guardrail",      (0.74, 0.76, 0.78)),
    "post":       make_mat("MAT_GuidePost",      (0.96, 0.96, 0.96)),
    "car_red":    make_mat("MAT_Car_Red",        (0.80, 0.03, 0.04)),
    "car_glass":  make_mat("MAT_Car_Glass",      (0.06, 0.07, 0.09)),
    "car_black":  make_mat("MAT_Car_Black",      (0.05, 0.05, 0.05)),
    "tyre":       make_mat("MAT_Car_Tyre",       (0.04, 0.04, 0.04)),
    "rim":        make_mat("MAT_Car_Rim",        (0.80, 0.80, 0.82)),
    "spoke_gap":  make_mat("MAT_Car_RimGap",     (0.10, 0.10, 0.11)),
    "headlight":  make_mat("MAT_Car_Headlight",  (1.00, 0.97, 0.88), emission=3.0),
    "taillight":  make_mat("MAT_Car_Taillight",  (1.00, 0.08, 0.06), emission=2.0),
    "sun":        make_mat("MAT_SunDisc",        (1.00, 0.95, 0.72), emission=20.0),
    "sun_glow":   make_mat("MAT_SunGlow",        (1.00, 0.80, 0.50), emission=6.0),
    "cloud_pink": make_mat("MAT_Cloud_Pink",     (0.93, 0.60, 0.58), emission=1.0),
    "cloud_mauve": make_mat("MAT_Cloud_Mauve",   (0.70, 0.48, 0.60), emission=1.0),
}


# =============================================================================
# 3. GEOMETRY HELPERS
# =============================================================================
def mesh_object(name, verts, faces, coll, mats, mat_index=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    me.update()
    for m in mats:
        me.materials.append(m)
    if mat_index:
        me.polygons.foreach_set("material_index", mat_index)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    return ob


def bm_object(name, bm, coll, mats, parent=None, location=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(m)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    ob.location = location
    if parent:
        ob.parent = parent
    return ob


def add_box(verts, faces, center, ax, ay, az, hx, hy, hz):
    """Append an oriented box (outward normals) to verts/faces lists."""
    b = len(verts)
    for sx, sy, sz in ((-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
                       (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)):
        verts.append(center + ax * (hx * sx) + ay * (hy * sy) + az * (hz * sz))
    for f in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        faces.append(tuple(b + i for i in f))


def box_object(name, coll, mat, center, half, parent=None):
    verts, faces = [], []
    add_box(verts, faces, Vector((0, 0, 0)), Vector((1, 0, 0)), Vector((0, 1, 0)),
            Vector((0, 0, 1)), *half)
    ob = mesh_object(name, verts, faces, coll, [mat])
    ob.location = center
    if parent:
        ob.parent = parent
    return ob


def smoothstep(e0, e1, x):
    t = max(0.0, min(1.0, (x - e0) / (e1 - e0)))
    return t * t * (3.0 - 2.0 * t)


# =============================================================================
# 4. THE COAST ROAD (centre line, arc-length table, cross-section frames)
# =============================================================================
X_MIN, X_MAX, DX = -3500.0, 5500.0, 0.5


def road_y(x):
    y = 30.0 * math.sin(TAU * x / 480.0) + 7.0 * math.sin(TAU * x / 220.0 + 0.8)
    if x < -350.0:                         # behind the car the coast swings out to sea
        t = -(x + 350.0)
        y -= 0.00012 * t * t if t < 1500.0 else 270.0 + 0.36 * (t - 1500.0)
    return y


def end_taper(x):
    """Land sinks into the sea at both far ends so the coastline never just stops."""
    return smoothstep(X_MIN, X_MIN + 900.0, x) * smoothstep(X_MAX, X_MAX - 900.0, x)


def road_z(x):
    base = 55.0 + 4.0 * math.sin(TAU * x / 700.0 + 0.3) + 1.2 * math.sin(TAU * x / 300.0 + 1.7)
    return base * end_taper(x)


TAB_P, TAB_S = [], []
_acc, _prev = 0.0, None
for k in range(int((X_MAX - X_MIN) / DX) + 1):
    x = X_MIN + k * DX
    p = Vector((x, road_y(x), road_z(x)))
    if _prev is not None:
        _acc += (p - _prev).length
    TAB_P.append(p)
    TAB_S.append(_acc)
    _prev = p
ROAD_LEN = TAB_S[-1]


def road_point(s):
    s = min(max(s, 0.0), ROAD_LEN)
    k = min(max(bisect_right(TAB_S, s) - 1, 0), len(TAB_S) - 2)
    t = (s - TAB_S[k]) / (TAB_S[k + 1] - TAB_S[k])
    return TAB_P[k].lerp(TAB_P[k + 1], t)


def road_frame(s):
    """Centre point, 3D tangent, horizontal tangent, horizontal left normal."""
    p = road_point(s)
    t3 = (road_point(s + 0.75) - road_point(s - 0.75)).normalized()
    th = Vector((t3.x, t3.y, 0.0)).normalized()
    left = Vector((-th.y, th.x, 0.0))
    return p, t3, th, left


def s_at_x(xq):
    k = int(round((xq - X_MIN) / DX))
    return TAB_S[max(0, min(k, len(TAB_S) - 1))]


# Cross-sections. Far-off profile points use a heavily smoothed frame so the
# wide hillside never folds over itself on the inside of a bend.
SECS = []
for i in range(int(ROAD_LEN // SEC_STEP) + 1):
    s = i * SEC_STEP
    p, t3, th, left = road_frame(s)
    SECS.append({"s": s, "p": p, "th": th, "left": left})

_win = int(120.0 / SEC_STEP)
_px = [0.0]
_py = [0.0]
for sec in SECS:
    _px.append(_px[-1] + sec["p"].x)
    _py.append(_py[-1] + sec["p"].y)
for i, sec in enumerate(SECS):
    a, b = max(0, i - _win), min(len(SECS), i + _win + 1)
    sec["ps"] = Vector(((_px[b] - _px[a]) / (b - a), (_py[b] - _py[a]) / (b - a), 0.0))
for i, sec in enumerate(SECS):
    a, b = max(0, i - 2), min(len(SECS) - 1, i + 2)
    tt = SECS[b]["ps"] - SECS[a]["ps"]
    tt = tt.normalized() if tt.length > 1e-6 else sec["th"]
    sec["ls"] = Vector((-tt.y, tt.x, 0.0))


def place(sec, d, z):
    pos = sec["p"] + sec["left"] * d
    w = smoothstep(15.0, 60.0, abs(d))
    if w > 0.0:
        pos = pos.lerp(sec["ps"] + sec["ls"] * d, w)
    return Vector((pos.x, pos.y, z))


HEADLANDS = []   # (s, how far it juts out to sea, length), filled in once the car start is known


def headland_bump(s):
    return sum(a * math.exp(-((s - sh) / w) ** 2) for sh, a, w in HEADLANDS)


def cliff_top_w(s):
    return 8.5 + 1.2 * math.sin(s / 23.0) + 0.6 * math.sin(s / 7.3) + headland_bump(s)


def cliff_run(s):
    return 16.0 + 9.0 * math.sin(s / 53.0) + 5.0 * math.sin(s / 17.0 + 1.3)


def hill_k(s):
    return 1.0 + 0.25 * math.sin(s / 71.0) + 0.15 * math.sin(s / 29.0 + 0.5)


def sea_profile(sec):
    """(offset, height) pairs from far out at sea up to the road edge."""
    s, zr = sec["s"], sec["p"].z
    ct, run = cliff_top_w(s), cliff_run(s)
    d_base = -(ct + run + 2.0)
    lip_z = zr - 0.9 - 0.12 * headland_bump(s)          # headland tops slope gently down
    mid_z = min(zr * 0.5 + 4.0 * math.sin(s / 11.0), lip_z - 6.0)
    return [
        (d_base - 55.0, -10.0),                                     # 0 sea floor
        (d_base - 12.0, 0.25),                                      # 1 wave-cut rock shelf
        (d_base, min(2.5 + 1.5 * math.sin(s / 9.0), mid_z - 1.0)),  # 2 cliff base
        (-(ct + 0.4 * run + 1.0), mid_z),                           # 3 mid cliff face
        (-(ct + 0.6), lip_z - 2.1),                                 # 4 under the lip
        (-ct, lip_z),                                               # 5 cliff lip
        (-6.4, zr - 0.15),                                          # 6 gravel shoulder
        (-ROAD_HALF, zr - 0.02),                                    # 7 road edge
    ]


def land_profile(sec):
    """(offset, height) pairs from the road edge up into the hills."""
    s, zr = sec["s"], sec["p"].z
    k = hill_k(s) * (zr / 55.0)
    return [
        (ROAD_HALF, zr - 0.02),                                     # 0 road edge
        (5.6, zr - 0.12),                                           # 1 shoulder
        (7.0, zr + 0.4),                                            # 2 foot of road cutting
        (9.0 + 1.0 * math.sin(s / 19.0), zr + 6.0 * k),             # 3 top of cutting
        (24.0, zr + 12.0 * k),
        (60.0, zr + 24.0 * k),
        (120.0, zr + 38.0 * k),
        (210.0, zr + 48.0 * k),                                     # 7 hill crest
    ]


def set_smooth(ob):
    ob.data.polygons.foreach_set("use_smooth", [True] * len(ob.data.polygons))
    ob.data.update()


def build_strip(name, coll, mat, profile_fn, cols, gaps=(), wrap=False):
    """Loft a grid along the road. cols = indices of profile points to use."""
    verts, faces = [], []
    rows = 0
    for sec in SECS:
        prof = profile_fn(sec)
        for c in cols:
            d, z = prof[c]
            verts.append(place(sec, d, z))
        rows += 1
    nc = len(cols)
    for r in range(rows - 1):
        for c in range(nc if wrap else nc - 1):
            if c in gaps:
                continue
            c2 = (c + 1) % nc
            a = r * nc
            faces.append((a + c, a + nc + c, a + nc + c2, a + c2))
    return mesh_object(name, verts, faces, coll, [mat])


# =============================================================================
# 5. TERRAIN
# =============================================================================
s_car_start = s_at_x(CAR_START_X)
HEADLANDS.extend([
    (s_car_start + 650.0, 120.0, 90.0),     # layered headlands ahead (opening shot)
    (s_car_start + 1300.0, 220.0, 140.0),
    (s_car_start + 2200.0, 320.0, 220.0),
    (s_car_start + 3300.0, 260.0, 260.0),
    (s_car_start - 560.0, 150.0, 100.0),    # headlands behind (seen in the hero shot)
    (s_car_start - 1250.0, 260.0, 170.0),
    (s_car_start - 2300.0, 300.0, 240.0),
])

set_smooth(build_strip("Terrain_CliffFace", COL_TERRAIN, M["cliff"], sea_profile, [0, 1, 2, 3, 4, 5]))
build_strip("Terrain_CliffTopGrass", COL_TERRAIN, M["grass"], sea_profile, [5, 6])
build_strip("Terrain_Shoulder_Seaward", COL_TERRAIN, M["gravel"], sea_profile, [6, 7])
build_strip("Terrain_Shoulder_Landward", COL_TERRAIN, M["gravel"], land_profile, [0, 1])
build_strip("Terrain_RoadCutting", COL_TERRAIN, M["cliff"], land_profile, [1, 2, 3])
set_smooth(build_strip("Terrain_Hillside", COL_TERRAIN, M["hill"], land_profile, [3, 4, 5, 6, 7]))


def surf_profile(sec):
    ct, run = cliff_top_w(sec["s"]), cliff_run(sec["s"])
    d_base = -(ct + run + 2.0)
    return [(d_base - 19.0, 0.06), (d_base - 12.5, 0.06)]


build_strip("Ocean_SurfFoam", COL_SKY, M["foam"], surf_profile, [0, 1])

# Shrubs on the landward slope (one mesh of low-poly blobs, gives parallax + scale)
bm = bmesh.new()
s_cursor = s_car_start - 300.0
while s_cursor < s_car_start + 900.0:
    i = int(s_cursor / SEC_STEP)
    sec = SECS[i]
    prof = land_profile(sec)
    d = rng.uniform(10.5, 45.0)
    for j in range(len(prof) - 1):
        if prof[j][0] <= d <= prof[j + 1][0]:
            t = (d - prof[j][0]) / (prof[j + 1][0] - prof[j][0])
            z = prof[j][1] + (prof[j + 1][1] - prof[j][1]) * t
            break
    r = rng.uniform(0.9, 2.4)
    pos = place(sec, d, z + r * 0.35)
    mtx = Matrix.Translation(pos) @ Matrix.Diagonal((1.0, 1.0, 0.7, 1.0))
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r, matrix=mtx)
    s_cursor += rng.uniform(5.0, 12.0)
bm_object("Hillside_Shrubs", bm, COL_TERRAIN, [M["shrub"]])

# Sea stacks (rock pillars standing in the ocean below the cliffs)
for n, (ds, out, h, rad) in enumerate([
        (-330, 60, 46, 11), (-170, 85, 38, 9), (40, 70, 52, 12), (210, 95, 34, 8),
        (360, 65, 44, 10), (520, 110, 30, 9), (700, 80, 50, 13), (980, 120, 40, 11)]):
    sec = SECS[int((s_car_start + ds) / SEC_STEP)]
    ct, run = cliff_top_w(sec["s"]), cliff_run(sec["s"])
    d = -(ct + run + 2.0) - out
    base = place(sec, d, -6.0)
    bm = bmesh.new()
    mtx = (Matrix.Translation(base + Vector((0, 0, (h + 6.0) * 0.5)))
           @ Matrix.Rotation(rng.uniform(0, TAU), 4, "Z"))
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=9,
                          radius1=rad, radius2=rad * 0.62, depth=h + 6.0, matrix=mtx)
    bm_object(f"SeaStack_{n + 1:02d}", bm, COL_TERRAIN, [M["cliff"]])


# =============================================================================
# 6. ROAD, MARKINGS, GUARDRAIL, GUIDE POSTS
# =============================================================================
def road_profile(sec):
    zr = sec["p"].z
    return [(-ROAD_HALF, zr), (ROAD_HALF, zr)]


def edge_line_profile(sec):
    z = sec["p"].z + 0.03
    return [(-3.85, z), (-3.68, z), (3.68, z), (3.85, z)]


def rail_profile(sec):
    z = sec["p"].z
    return [(-5.45, z + 0.80), (-5.45, z + 0.45), (-5.58, z + 0.45), (-5.58, z + 0.80)]


build_strip("Road_Asphalt", COL_ROAD, M["asphalt"], road_profile, [0, 1])
build_strip("Road_EdgeLines", COL_ROAD, M["paint"], edge_line_profile, [0, 1, 2, 3], gaps=(1,))
build_strip("Road_Guardrail_Seaward", COL_ROAD, M["rail"], rail_profile, [0, 1, 2, 3], wrap=True)

# Dashed centre line: 3 m dash, 6 m gap
verts, faces = [], []
s = 0.0
while s + 3.0 < ROAD_LEN:
    for ss in (s, s + 3.0):
        p, t3, th, left = road_frame(ss)
        z = p.z + 0.03
        verts.append(Vector((p.x, p.y, z)) - left * 0.06)
        verts.append(Vector((p.x, p.y, z)) + left * 0.06)
    b = len(verts) - 4
    faces.append((b, b + 2, b + 3, b + 1))
    s += 9.0
mesh_object("Road_CentreLine_Dashed", verts, faces, COL_ROAD, [M["paint"]])

# Guardrail posts (seaward) every 4 m and white guide posts (landward) every 20 m
UP = Vector((0, 0, 1))
gv, gf, pv, pf = [], [], [], []
s = 0.0
while s < ROAD_LEN:
    p, t3, th, left = road_frame(s)
    add_box(gv, gf, Vector((p.x, p.y, p.z + 0.27)) - left * 5.6, th, left, UP, 0.06, 0.06, 0.48)
    if int(round(s)) % 20 == 0:
        add_box(pv, pf, Vector((p.x, p.y, p.z + 0.5)) + left * 6.0, th, left, UP, 0.05, 0.05, 0.5)
    s += 4.0
mesh_object("Road_GuardrailPosts", gv, gf, COL_ROAD, [M["rail"]])
mesh_object("Road_GuidePosts_Landward", pv, pf, COL_ROAD, [M["post"]])


# =============================================================================
# 7. THE CAR (sports coupe from simple shapes; +X forward, origin on the ground)
# =============================================================================
car = bpy.data.objects.new("CAR", None)
car.empty_display_type = "ARROWS"
car.empty_display_size = 2.5
COL_CAR.objects.link(car)
body = bpy.data.objects.new("CAR_BodyRoll", None)   # body parts hang here so they can roll in corners
body.empty_display_type = "PLAIN_AXES"
body.empty_display_size = 1.0
COL_CAR.objects.link(body)
body.parent = car
body.rotation_mode = "XYZ"


def extruded_profile(name, profile_xz, half_width_fn, mat):
    bm = bmesh.new()
    lv = [bm.verts.new((x, half_width_fn(z), z)) for x, z in profile_xz]
    rv = [bm.verts.new((x, -half_width_fn(z), z)) for x, z in profile_xz]
    n = len(profile_xz)
    bm.faces.new(lv)
    bm.faces.new(list(reversed(rv)))
    for k in range(n):
        k2 = (k + 1) % n
        bm.faces.new((lv[k], lv[k2], rv[k2], rv[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm_object(name, bm, COL_CAR, [mat], parent=body)


# Low wedge body with long hood and ducktail
extruded_profile("Car_Body", [
    (-2.28, 0.30), (2.18, 0.26), (2.34, 0.40), (2.26, 0.58), (1.55, 0.72),
    (0.85, 0.80), (-1.55, 0.86), (-2.15, 0.93), (-2.32, 0.78), (-2.36, 0.45)],
    lambda z: 0.98 - max(0.0, z - 0.60) * 0.35, M["car_red"])

# Fastback glasshouse, set back for long-hood proportions
extruded_profile("Car_Cabin", [
    (0.98, 0.79), (0.05, 1.19), (-0.78, 1.21), (-1.72, 0.86), (-1.45, 0.79), (0.60, 0.78)],
    lambda z: 0.80 - (z - 0.78) * 0.45, M["car_glass"])

box_object("Car_Headlight_L", COL_CAR, M["headlight"], (2.17, 0.62, 0.60), (0.12, 0.22, 0.035), body)
box_object("Car_Headlight_R", COL_CAR, M["headlight"], (2.17, -0.62, 0.60), (0.12, 0.22, 0.035), body)
box_object("Car_FrontIntake", COL_CAR, M["car_black"], (2.30, 0.0, 0.36), (0.05, 0.62, 0.07), body)
box_object("Car_TaillightBar", COL_CAR, M["taillight"], (-2.33, 0.0, 0.72), (0.04, 0.85, 0.04), body)
box_object("Car_RearDiffuser", COL_CAR, M["car_black"], (-2.31, 0.0, 0.38), (0.06, 0.75, 0.08), body)
box_object("Car_SideSkirt_L", COL_CAR, M["car_black"], (0.05, 0.97, 0.31), (1.0, 0.03, 0.05), body)
box_object("Car_SideSkirt_R", COL_CAR, M["car_black"], (0.05, -0.97, 0.31), (1.0, 0.03, 0.05), body)
box_object("Car_Mirror_L", COL_CAR, M["car_red"], (0.78, 1.00, 0.90), (0.08, 0.07, 0.045), body)
box_object("Car_Mirror_R", COL_CAR, M["car_red"], (0.78, -1.00, 0.90), (0.08, 0.07, 0.045), body)
box_object("Car_RearWing", COL_CAR, M["car_black"], (-2.05, 0.0, 1.06), (0.14, 0.80, 0.02), body)
box_object("Car_RearWing_Post_L", COL_CAR, M["car_black"], (-2.02, 0.42, 0.99), (0.04, 0.02, 0.07), body)
box_object("Car_RearWing_Post_R", COL_CAR, M["car_black"], (-2.02, -0.42, 0.99), (0.04, 0.02, 0.07), body)

WHEEL_R = 0.35
WHEELS = []
for wname, wx, wy in (("Wheel_FL", 1.40, 0.84), ("Wheel_FR", 1.40, -0.84),
                      ("Wheel_RL", -1.33, 0.84), ("Wheel_RR", -1.33, -0.84)):
    bm = bmesh.new()
    axis = Matrix.Rotation(math.radians(90.0), 4, "X")   # cylinder axis along Y
    parts = []
    r = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=28,
                              radius1=WHEEL_R, radius2=WHEEL_R, depth=0.30, matrix=axis)
    parts.append((r, 0))
    r = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=28,
                              radius1=0.24, radius2=0.24, depth=0.305, matrix=axis)
    parts.append((r, 1))
    for k in range(5):                                   # 5 dark spoke gaps so the spin reads
        a = TAU * k / 5.0
        mtx = (Matrix.Rotation(a, 4, "Y") @ Matrix.Translation((0.0, 0.0, 0.13))
               @ Matrix.Diagonal((0.035, 0.155, 0.09, 1.0)))
        r = bmesh.ops.create_cube(bm, size=2.0, matrix=mtx)
        parts.append((r, 2))
    for res, mi in parts:
        for v in res["verts"]:
            for f in v.link_faces:
                f.material_index = mi
    w = bm_object(wname, bm, COL_CAR, [M["tyre"], M["rim"], M["spoke_gap"]],
                  parent=car, location=(wx, wy, WHEEL_R))
    w.rotation_mode = "XYZ"
    WHEELS.append(w)


# =============================================================================
# 8. CAR MOTION (constant speed along the seaward lane, pitch follows grade)
# =============================================================================
car_s, car_pos, car_eul, car_head = [], [], [], []
prev_eul = None
for i in range(NUM_FRAMES):
    s = s_car_start + CAR_SPEED * i / FPS
    p, t3, th, left = road_frame(s)
    up = t3.cross(left).normalized()
    rot = Matrix((t3, left, up)).transposed()
    eul = rot.to_euler("XYZ", prev_eul) if prev_eul else rot.to_euler("XYZ")
    prev_eul = eul
    car_s.append(s)
    car_pos.append(p + left * LANE)
    car_eul.append(eul.copy())
    car_head.append(math.atan2(th.y, th.x))

for i in range(1, NUM_FRAMES):                            # unwrap heading
    while car_head[i] - car_head[i - 1] > math.pi:
        car_head[i] -= TAU
    while car_head[i] - car_head[i - 1] < -math.pi:
        car_head[i] += TAU


# =============================================================================
# 9. CAMERA MOVE (designed relative to the car, then smoothed)
# =============================================================================
def odd_ext(vals, j):
    n = len(vals)
    if j < 0:
        return 2.0 * vals[0] - vals[min(-j, n - 1)]
    if j >= n:
        return 2.0 * vals[-1] - vals[max(2 * (n - 1) - j, 0)]
    return vals[j]


def gauss_smooth(vals, sigma_fn):
    """Gaussian smoothing with per-frame sigma; odd reflection keeps end velocity."""
    out = []
    for i in range(len(vals)):
        sg = sigma_fn(i)
        rad = int(3 * sg) + 1
        acc, wsum = 0.0, 0.0
        for j in range(i - rad, i + rad + 1):
            w = math.exp(-0.5 * ((j - i) / sg) ** 2)
            acc += w * odd_ext(vals, j)
            wsum += w
        out.append(acc / wsum)
    return out


def mono_spline(times, values):
    """Monotone cubic Hermite (no overshoot); zero slope at both ends."""
    n = len(times)
    h = [times[k + 1] - times[k] for k in range(n - 1)]
    dl = [(values[k + 1] - values[k]) / h[k] for k in range(n - 1)]
    m = [0.0] * n
    for k in range(1, n - 1):
        if dl[k - 1] * dl[k] > 0.0:
            w1, w2 = 2 * h[k] + h[k - 1], h[k] + 2 * h[k - 1]
            m[k] = (w1 + w2) / (w1 / dl[k - 1] + w2 / dl[k])

    def f(t):
        if t <= times[0]:
            return values[0]
        if t >= times[-1]:
            return values[-1]
        k = max(i for i in range(n - 1) if times[i] <= t)
        u = (t - times[k]) / h[k]
        return ((2 * u ** 3 - 3 * u ** 2 + 1) * values[k] + (u ** 3 - 2 * u ** 2 + u) * h[k] * m[k]
                + (-2 * u ** 3 + 3 * u ** 2) * values[k + 1] + (u ** 3 - u ** 2) * h[k] * m[k + 1])
    return f


# Camera keys, in the car's (smoothed) frame:  along (+ahead), side (+landward), height
#   t=0.00  high over the sea, behind and seaward of the car (sun + coastline reveal)
#   t=0.28  descending, closing in from the ocean side
#   t=0.48  low chase position right behind the car, road ahead
#   t=0.68  alongside on the inland shoulder: side profile with the ocean behind the car
#   t=0.85  pulling ahead
#   t=1.00  low front 3/4 hero, camera car ahead in the other lane, coastline behind
KEY_T = [0.00, 0.28, 0.48, 0.68, 0.85, 1.00]
CAM_ALONG = mono_spline(KEY_T, [-75.0, -36.0, -15.0, -2.5, 4.8, 7.0])
CAM_SIDE = mono_spline(KEY_T, [-26.0, -13.0, 1.0, 7.4, 5.8, 3.4])
CAM_UP = mono_spline(KEY_T, [24.0, 10.0, 4.0, 2.0, 1.4, 1.05])
# Aim point, in the same frame: lead ahead of the car, side shift, height
AIM_LEAD = mono_spline(KEY_T, [130.0, 45.0, 14.0, 1.0, 0.3, -0.2])
AIM_SIDE = mono_spline(KEY_T, [0.0, 0.0, 0.0, -1.0, -0.6, -0.5])
AIM_UP = mono_spline(KEY_T, [0.0, 0.5, 0.6, 0.55, 0.62, 0.72])

# A drone does not swing with every bend: heading is heavily smoothed early,
# tighter at the end when the camera car is locked onto the sports car.
cam_head = gauss_smooth(car_head, lambda i: 70.0 + (18.0 - 70.0) * i / (NUM_FRAMES - 1))

raw_cam, raw_aim = [], []
for i in range(NUM_FRAMES):
    u = i / (NUM_FRAMES - 1)
    F = Vector((math.cos(cam_head[i]), math.sin(cam_head[i]), 0.0))
    L = Vector((-F.y, F.x, 0.0))
    a = CAM_ALONG(u)
    ground = road_point(car_s[i] + a).z           # height is above the road under the camera
    c = car_pos[i] + F * a + L * CAM_SIDE(u)
    raw_cam.append(Vector((c.x, c.y, ground + CAM_UP(u))))
    raw_aim.append(car_pos[i] + F * AIM_LEAD(u) + L * AIM_SIDE(u) + Vector((0, 0, AIM_UP(u))))


def smooth_vectors(vecs, sigma):
    comps = [gauss_smooth([v[k] for v in vecs], lambda i: sigma) for k in range(3)]
    return [Vector((comps[0][i], comps[1][i], comps[2][i])) for i in range(len(vecs))]


cam_pos = smooth_vectors(raw_cam, 5.0)
cam_aim = smooth_vectors(raw_aim, 5.0)

cam_data = bpy.data.cameras.new("CAM")
cam_data.lens = LENS_MM
cam_data.sensor_fit = "HORIZONTAL"
cam_data.sensor_width = 36.0
cam_data.clip_start = 0.3
cam_data.clip_end = 30000.0
cam = bpy.data.objects.new("CAM", cam_data)
COL_CAM.objects.link(cam)
cam.rotation_mode = "XYZ"
scene.camera = cam


# =============================================================================
# 10. SUN, SKY, OCEAN
# =============================================================================
sun_az = cam_head[0] - math.radians(SUN_RIGHT_OF_ROAD_DEG)
sun_el = math.radians(SUN_ELEVATION_DEG)
SUN_DIR = Vector((math.cos(sun_el) * math.cos(sun_az), math.cos(sun_el) * math.sin(sun_az),
                  math.sin(sun_el)))
SKY_CENTER = Vector((car_pos[NUM_FRAMES // 2].x, car_pos[NUM_FRAMES // 2].y, 0.0))

# Ocean
ov = [Vector((SKY_CENTER.x + x, SKY_CENTER.y + y, 0.0))
      for x, y in ((-30000, -30000), (30000, -30000), (30000, 30000), (-30000, 30000))]
mesh_object("Ocean", ov, [(0, 1, 2, 3)], COL_SKY, [M["ocean"]])

# Sky dome: banded sunset gradient (golden horizon to deep blue zenith)
SKY_STOPS = [(-3.0, (1.00, 0.74, 0.44)), (0.0, (1.00, 0.72, 0.42)), (3.0, (1.00, 0.64, 0.38)),
             (7.0, (0.97, 0.56, 0.40)), (12.0, (0.90, 0.50, 0.46)), (19.0, (0.78, 0.46, 0.54)),
             (28.0, (0.60, 0.42, 0.60)), (40.0, (0.44, 0.38, 0.60)), (58.0, (0.30, 0.32, 0.56)),
             (90.0, (0.20, 0.25, 0.48))]


def sky_colour(el):
    for k in range(len(SKY_STOPS) - 1):
        e0, c0 = SKY_STOPS[k]
        e1, c1 = SKY_STOPS[k + 1]
        if e0 <= el <= e1:
            t = (el - e0) / (e1 - e0)
            return tuple(c0[j] + (c1[j] - c0[j]) * t for j in range(3))
    return SKY_STOPS[-1][1]


SKY_R, SEG, RINGS = 18000.0, 96, 48


def make_sky_material():
    """One smooth emissive gradient for the whole dome, worked out per pixel from the view
    elevation, plus a warm glow around the sun. Replaces the old one-colour-per-ring bands."""
    mat = bpy.data.materials.new("MAT_Sky_Gradient")
    mid = sky_colour(15.0)
    mat.diffuse_color = tuple(srgb_to_linear(c) for c in mid) + (1.0,)   # Workbench preview
    try:
        mat.use_nodes = True
    except Exception:
        pass
    nt = mat.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    geo = N("ShaderNodeNewGeometry")
    centre = N("ShaderNodeVectorMath"); centre.operation = "SUBTRACT"
    centre.inputs[1].default_value = SKY_CENTER
    dirn = N("ShaderNodeVectorMath"); dirn.operation = "NORMALIZE"
    sep = N("ShaderNodeSeparateXYZ")
    # Ramp input: sine of the elevation, from -3 deg (0) to straight up (1)
    lo = math.sin(math.radians(-3.0))
    fac = N("ShaderNodeMapRange")
    fac.inputs["From Min"].default_value = lo
    fac.inputs["From Max"].default_value = 1.0
    ramp = N("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "EASE"
    els = ramp.color_ramp.elements
    for k, (el, col) in enumerate(SKY_STOPS):
        pos = (math.sin(math.radians(el)) - lo) / (1.0 - lo)
        e = els[k] if k < 2 else els.new(pos)
        e.position = pos
        e.color = tuple(srgb_to_linear(c) for c in col) + (1.0,)
    # Sun glow: a tight hot core and a wide soft halo from the angle to the sun
    dot = N("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = SUN_DIR
    clamp = N("ShaderNodeMath"); clamp.operation = "MAXIMUM"; clamp.inputs[1].default_value = 0.0
    halo = N("ShaderNodeMath"); halo.operation = "POWER"; halo.inputs[1].default_value = 12.0
    core = N("ShaderNodeMath"); core.operation = "POWER"; core.inputs[1].default_value = 220.0
    halo_k = N("ShaderNodeMath"); halo_k.operation = "MULTIPLY"; halo_k.inputs[1].default_value = 0.55
    core_k = N("ShaderNodeMath"); core_k.operation = "MULTIPLY"; core_k.inputs[1].default_value = 1.6
    glow = N("ShaderNodeMath"); glow.operation = "ADD"
    glow_col = N("ShaderNodeMix"); glow_col.data_type = "RGBA"; glow_col.blend_type = "ADD"
    glow_col.inputs["B"].default_value = (1.0, 0.62, 0.30, 1.0)
    emit = N("ShaderNodeEmission"); emit.inputs["Strength"].default_value = 1.0
    out = N("ShaderNodeOutputMaterial")
    L(geo.outputs["Position"], centre.inputs[0]); L(centre.outputs["Vector"], dirn.inputs[0])
    L(dirn.outputs["Vector"], sep.inputs[0]); L(sep.outputs["Z"], fac.inputs["Value"])
    L(fac.outputs["Result"], ramp.inputs["Fac"])
    L(dirn.outputs["Vector"], dot.inputs[0]); L(dot.outputs["Value"], clamp.inputs[0])
    L(clamp.outputs[0], halo.inputs[0]); L(clamp.outputs[0], core.inputs[0])
    L(halo.outputs[0], halo_k.inputs[0]); L(core.outputs[0], core_k.inputs[0])
    L(halo_k.outputs[0], glow.inputs[0]); L(core_k.outputs[0], glow.inputs[1])
    L(glow.outputs[0], glow_col.inputs["Factor"]); L(ramp.outputs["Color"], glow_col.inputs["A"])
    L(glow_col.outputs["Result"], emit.inputs["Color"]); L(emit.outputs[0], out.inputs["Surface"])
    return mat


sv, sf = [], []
for k in range(RINGS + 1):
    e = math.radians(-3.0 + 92.5 * k / RINGS)
    for j in range(SEG):
        a = TAU * j / SEG
        sv.append(SKY_CENTER + Vector((SKY_R * math.cos(e) * math.cos(a),
                                       SKY_R * math.cos(e) * math.sin(a), SKY_R * math.sin(e))))
for k in range(RINGS):
    for j in range(SEG):
        j2 = (j + 1) % SEG
        sf.append((k * SEG + j, (k + 1) * SEG + j, (k + 1) * SEG + j2, k * SEG + j2))   # normals face inward
sky = mesh_object("Sky_Dome", sv, sf, COL_SKY, [make_sky_material()])
set_smooth(sky)

# Sun disc, a flat disc facing the scene (its glow is part of the sky shader)
for name, dist, radius, mat in (("Sun_Disc", 15000.0, 330.0, M["sun"]),):
    bm = bmesh.new()
    mtx = (Matrix.Translation(SKY_CENTER + SUN_DIR * dist)
           @ SUN_DIR.to_track_quat("-Z", "Y").to_matrix().to_4x4())
    bmesh.ops.create_circle(bm, cap_ends=True, cap_tris=False, segments=48, radius=radius,
                            matrix=mtx)
    bm_object(name, bm, COL_SKY, [mat])

# Thin sunset cloud streaks facing the scene, kept clear of the sun itself.
# Each is a unit disc in its own space; the material fades it out toward a ragged
# noise edge, so the clouds read as soft wisps instead of hard flat ellipses.
def make_cloud_material(name, srgb, seed):
    mat = bpy.data.materials.new(name)
    lin = tuple(srgb_to_linear(c) for c in srgb)
    mat.diffuse_color = lin + (1.0,)
    try:
        mat.use_nodes = True
    except Exception:
        pass
    try:
        mat.blend_method = "BLEND"
    except Exception:
        pass
    nt = mat.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    tc = N("ShaderNodeTexCoord")
    stretch = N("ShaderNodeMapping"); stretch.inputs["Scale"].default_value = (1.0, 1.6, 1.0)
    dist = N("ShaderNodeVectorMath"); dist.operation = "LENGTH"
    noise = N("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 2.2
    noise.noise_dimensions = "4D"
    noise.inputs["Detail"].default_value = 5.0; noise.inputs["W"].default_value = seed
    nk = N("ShaderNodeMath"); nk.operation = "MULTIPLY_ADD"
    nk.inputs[1].default_value = 0.55; nk.inputs[2].default_value = -0.27
    edge = N("ShaderNodeMath"); edge.operation = "ADD"
    fade = N("ShaderNodeMapRange"); fade.interpolation_type = "SMOOTHSTEP"
    fade.inputs["From Min"].default_value = 1.0; fade.inputs["From Max"].default_value = 0.45
    dens = N("ShaderNodeMath"); dens.operation = "MULTIPLY"; dens.inputs[1].default_value = 1.0
    emit = N("ShaderNodeEmission"); emit.inputs["Color"].default_value = lin + (1.0,)
    emit.inputs["Strength"].default_value = 1.0
    clear = N("ShaderNodeBsdfTransparent")
    mix = N("ShaderNodeMixShader")
    out = N("ShaderNodeOutputMaterial")
    L(tc.outputs["Object"], stretch.inputs["Vector"]); L(stretch.outputs["Vector"], dist.inputs[0])
    L(tc.outputs["Object"], noise.inputs["Vector"]); L(noise.outputs["Fac"], nk.inputs[0])
    L(dist.outputs["Value"], edge.inputs[0]); L(nk.outputs[0], edge.inputs[1])
    L(edge.outputs[0], fade.inputs["Value"]); L(fade.outputs["Result"], dens.inputs[0])
    L(dens.outputs[0], mix.inputs["Fac"]); L(clear.outputs[0], mix.inputs[1]); L(emit.outputs[0], mix.inputs[2])
    L(mix.outputs[0], out.inputs["Surface"])
    return mat


CLOUD_COLS = {"cloud_pink": (0.96, 0.66, 0.60), "cloud_mauve": (0.76, 0.54, 0.64)}
for n, (daz, del_, dist, length, height, mat) in enumerate([
        (-24.0, 7.5, 11000.0, 1500.0, 110.0, "cloud_pink"),
        (-9.0, 10.5, 12000.0, 1900.0, 130.0, "cloud_mauve"),
        (13.0, 6.0, 10000.0, 1200.0, 90.0, "cloud_pink"),
        (25.0, 12.0, 12500.0, 2100.0, 150.0, "cloud_mauve"),
        (-40.0, 14.0, 12000.0, 1600.0, 140.0, "cloud_mauve"),
        (4.0, 16.5, 13000.0, 2300.0, 160.0, "cloud_pink")]):
    az = sun_az + math.radians(daz)
    el = math.radians(del_)
    pos = SKY_CENTER + Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az),
                               math.sin(el))) * dist
    facing = (SKY_CENTER - pos).normalized().to_track_quat("Z", "Y").to_matrix().to_4x4()
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, cap_tris=False, segments=32, radius=1.0)
    ob = bm_object(f"Cloud_{n + 1:02d}", bm, COL_SKY,
                   [make_cloud_material(f"MAT_Cloud_{n + 1:02d}", CLOUD_COLS[mat], n * 3.7)])
    ob.matrix_world = Matrix.Translation(pos) @ facing @ Matrix.Diagonal((length * 1.25, height * 3.2, 1.0, 1.0))

# Sun lamp for EEVEE/Cycles users (Workbench ignores it)
sun_light = bpy.data.lights.new("Sun_Light", "SUN")
sun_light.energy = 4.0
sun_light.color = (1.0, 0.66, 0.42)
sun_light.angle = math.radians(1.0)
sun_ob = bpy.data.objects.new("Sun_Light", sun_light)
sun_ob.rotation_euler = SUN_DIR.to_track_quat("Z", "Y").to_euler()
COL_LIGHT.objects.link(sun_ob)

world = bpy.data.worlds.new("World_Sunset")
world.color = tuple(srgb_to_linear(c) for c in (0.98, 0.62, 0.42))
scene.world = world


# =============================================================================
# 10b. SURFACE LOOK (render engines) AND BODY ROLL
# =============================================================================
def tune(mat, **inputs):
    """Set Principled BSDF inputs by name; silently skips ones this Blender lacks."""
    try:
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
    except Exception:
        return
    if not bsdf:
        return
    for k, v in inputs.items():
        key = k.replace("_", " ")
        if key in bsdf.inputs:
            bsdf.inputs[key].default_value = v


tune(M["car_red"], Roughness=0.32, Coat_Weight=1.0, Coat_Roughness=0.03)
tune(M["car_glass"], Roughness=0.04, Specular_IOR_Level=0.9, Coat_Weight=1.0, Coat_Roughness=0.0)
tune(M["car_black"], Roughness=0.35)
tune(M["rim"], Metallic=1.0, Roughness=0.22)
tune(M["tyre"], Roughness=0.9)
tune(M["rail"], Metallic=0.8, Roughness=0.35)
tune(M["asphalt"], Roughness=0.85)
tune(M["ocean"], Roughness=0.22, Specular_IOR_Level=0.5)

# Gentle swell on the sea so the low sun lays a glittering path across it
try:
    nt = M["ocean"].node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wav = nt.nodes.new("ShaderNodeTexNoise")
    wav.inputs["Scale"].default_value = 0.25
    wav.inputs["Detail"].default_value = 8.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.45
    nt.links.new(tc.outputs["Object"], wav.inputs["Vector"])
    nt.links.new(wav.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
except Exception:
    pass

# Bevelled edges catch highlights, so the body and glasshouse stop reading as hard blocks
for name in ("Car_Body", "Car_Cabin"):
    ob = bpy.data.objects[name]
    bev = ob.modifiers.new("Bevel", "BEVEL")
    bev.width = 0.03
    bev.segments = 3
    bev.limit_method = "ANGLE"

# Body roll: lean to the outside of each bend in proportion to sideways
# acceleration (v^2 x curvature), smoothed so it settles like real suspension.
ROLL_PER_G = math.radians(4.0)
curv = [0.0] * NUM_FRAMES
step = CAR_SPEED / FPS
for i in range(NUM_FRAMES):
    a, b = max(0, i - 2), min(NUM_FRAMES - 1, i + 2)
    curv[i] = (car_head[b] - car_head[a]) / (step * (b - a))
lat_g = [CAR_SPEED ** 2 * k / 9.81 for k in curv]
body_roll = gauss_smooth([ROLL_PER_G * g for g in lat_g], lambda i: 6.0)


# =============================================================================
# 11. KEYFRAMES
# =============================================================================
prev = None
for i in range(NUM_FRAMES):
    f = FRAME_START + i
    car.location = car_pos[i]
    car.rotation_euler = car_eul[i]
    car.keyframe_insert("location", frame=f)
    car.keyframe_insert("rotation_euler", frame=f)

    body.rotation_euler = (body_roll[i], 0.0, 0.0)          # +X roll drops the right side: outside of a left bend
    body.keyframe_insert("rotation_euler", index=0, frame=f)

    spin = CAR_SPEED * (i / FPS) / WHEEL_R                 # rolling without slipping
    for w in WHEELS:
        w.rotation_euler = (0.0, spin, 0.0)
        w.keyframe_insert("rotation_euler", index=1, frame=f)

    direction = cam_aim[i] - cam_pos[i]
    q = direction.to_track_quat("-Z", "Y")
    e = q.to_euler("XYZ", prev) if prev else q.to_euler("XYZ")
    prev = e
    cam.location = cam_pos[i]
    cam.rotation_euler = e
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)


def make_linear(ob):
    ad = ob.animation_data
    if not ad or not ad.action:
        return
    fcurves = []
    try:
        from bpy_extras import anim_utils
        cb = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
        if cb:
            fcurves = list(cb.fcurves)
    except Exception:
        fcurves = list(getattr(ad.action, "fcurves", []))
    for fc in fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"


for ob in [car, body, cam] + WHEELS:
    make_linear(ob)


# =============================================================================
# 12. SCENE / RENDER SETTINGS (Workbench preview, nothing is rendered here)
# =============================================================================
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.pixel_aspect_x = 1.0
scene.render.pixel_aspect_y = 1.0
scene.render.fps = FPS
scene.render.fps_base = 1.0
scene.frame_start = FRAME_START
scene.frame_end = FRAME_END
scene.frame_set(FRAME_START)

try:
    scene.render.engine = "BLENDER_WORKBENCH"
except Exception:
    pass
try:
    shading = scene.display.shading
    shading.light = "STUDIO"
    shading.color_type = "MATERIAL"
    shading.show_specular_highlight = False
    shading.show_shadows = False
    shading.show_cavity = False
    scene.display.render_aa = "8"
except Exception:
    pass
try:
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.35
except Exception:
    pass

print("Coastal cliff blockout built: CAR + CAM animated over frames "
      f"{FRAME_START}-{FRAME_END} at {FPS} fps.")
