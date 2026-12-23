# "Why do jeans have that tiny pocket?" - the odd rivet: jeans on a camp clothes line, three cowboys crouch by the fire, copper gets hot, the rivet goes.
# Two lights with their own colour: blue moon from behind, orange fire from the front. night() lets every painted material react to both.
import os, sys; os.environ["BLIGHT"] = "camp"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "barber3d"))
import look, toon3d
look.PRESETS["camp"] = dict(top="#0f2496", mid="#1f49c8", hor="#a85cc0", gnd="#5a3a78", sun=(0.46, -0.40, -0.72), col="#b4c8ff", tint=(1.0, 1.0, 1.0), k=0.95)
COOL, WARM = (.62, .76, 1.10), (1.08, .87, .58)
def night(m):
    """tint a finished toon material by the colour of the light that hits it: moonlight blue, firelight orange"""
    if m.get("night"): return m
    N, L = m.node_tree.nodes, m.node_tree.links; s = next((n for n in N if n.bl_idname == "ShaderNodeShaderToRGB" and n.inputs[0].links and n.inputs[0].links[0].from_node.bl_idname == "ShaderNodeBsdfDiffuse"), None)
    if not s: return m
    sp = N.new("ShaderNodeSeparateColor"); L.new(s.outputs[0], sp.inputs[0]); mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"; mr.inputs["From Min"].default_value = .04; mr.inputs["From Max"].default_value = .75
    L.new(toon3d._math(N, L, "SUBTRACT", sp.outputs[0], sp.outputs[2]), mr.inputs["Value"]); t = toon3d._mix(N, L, COOL, WARM, mr.outputs[0])
    for e in [n for n in N if n.bl_idname == "ShaderNodeEmission"]:
        i = e.inputs["Color"]; src = i.links[0].from_socket if i.links else tuple(i.default_value); L.new(toon3d._mix(N, L, src, t, 1.0, "MULTIPLY"), i)
    m["night"] = 1; return m
_toon = toon3d.toon; toon3d.toon = lambda *a, **k: night(_toon(*a, **k))
import char3d
_soft = char3d.soft; char3d.soft = lambda *a, **k: night(_soft(*a, **k))
from common import *
from common import _em, _hull
import common
from cast3d import pliers, puffs, pose_puffs, star, drop, hold

# ================================================================ timing
F0, F1 = 809, 1075
TING = 842                # he taps the rivet ("rivet" 843)
CUTB = 877                # campfire, wide ("The story goes" 879)
DOWN = 924                # they start to crouch, down by 936 ("crouched" 935)
CUTC = 955                # closer, across the fire ("campfire" 959)
GLOW = 972                # the rivets start to glow, full by 994 ("copper" 998)
EYES = 990                # eyes go wide
CUTD = 999; LEAP = 1002   # up they go
LAND, JUMP2, SPLASH = 1010, 1013, 1021    # third man lands, jumps again, sits in the tub ("hot" 1015)
CUTE = 1037               # the line again ("Today" 1033)
BITE = 1045; POP = 1056   # pliers close; the rivet comes off ("gone" 1059)
FIRE = V((0, -.30, 0)); LN = V((4.30, .85, 0)); TUB = V((.90, -.46, 0))

def key(f, ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def bell(f, a, b): u = (f - a) / (b - a); return math.sin(math.pi * u) if 0 < u < 1 else 0.0
common.blink = lambda f, seed, off=False: 0 if off else int((f + {1: 10, 2: 33, 3: 52}.get(seed, 0)) % 74 in (0, 1, 2))
def grip(act, f, s, w):
    d = (act.ch.hand_world(s) - w).length
    if d > 0.02: print(f"REACH {f} {act.ch.name}{s} {d:.3f}", flush=True)

# ================================================================ materials
SAND = T.toon("cp_sand", "#ffffff", tex=P.plaster("cp_sand", "#e8955c", seed=31, patches=0, cracks=0), ao=.5)
WOOD = T.toon("cp_wood", "#ffffff", tex=P.planks("cp_wood", "#b56c3a", "#5a2f1c", 4, size=512, vertical=False, nails=False)); WOODB = T.toon("cp_woodb", "#c07a42"); DKW = T.toon("cp_dkw", "#7a4630")
BLUE = T.toon("cp_blue", "#ffffff", tex=P.planks("cp_blue", "#2f8fd0", "#174a78", 3, size=512, vertical=False)); RED = T.toon("cp_red", "#e2453b"); CANV = T.toon("cp_canv", "#fff0cf", shadow=(.62, .60, .92)); ROPE = T.toon("cp_rope", "#f0d49a")
CACT = [T.toon(f"cp_cac{i}", c, shadow=(.40, .55, .80)) for i, c in enumerate(("#35b266", "#2a9c74"))]; STONE = [tc(c) for c in ("#b58aa0", "#9a86b8", "#d09a8a")]; IRON = T.toon("cp_iron", "#6a6f96", gloss=.4); TIN = soft("cp_tin", "#cfd8ee", shade=(.55, .58, .82), lo=0, hi=1.2, gloss=.7)
GLOWM = T.flat("cp_glow", "#ffd36a", 2.2); BLK = T.flat("limb_ink", INK)
def halo_mat(name, col, k):
    m = T.flat(name, col, 1.0, k); N = m.node_tree.nodes; L = m.node_tree.links; mx = next(n for n in N if n.bl_idname == "ShaderNodeMixShader")
    tc_ = N.new("ShaderNodeTexCoord"); ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(tc_.outputs["Object"], ln.inputs[0]); mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHERSTEP"
    mr.inputs["From Min"].default_value = 1; mr.inputs["From Max"].default_value = 0; mr.inputs["To Max"].default_value = k; L.new(ln.outputs["Value"], mr.inputs["Value"]); L.new(mr.outputs[0], mx.inputs[0]); return m
HALOS = []
def halo(name, loc, r, mat):
    """round soft glow, turned to the camera every frame"""
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=40, radius=1); o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.location = loc; o.scale = (r,) * 3; o.visible_shadow = False; HALOS.append(o); return o
HFIRE = halo_mat("cp_hfire", "#ff8a1e", .24); HLAMP = halo_mat("cp_hlamp", "#ffb84a", .55); HRIV = halo_mat("cp_hriv", "#ff6a10", .62); HWISP = halo_mat("cp_hwisp", "#fff2e6", .42)
def melt(name, bms, mat, vox=.018, c=W, it=8):
    """several bmeshes melted into one smooth body"""
    b = bmesh.new()
    for q in bms: me = bpy.data.meshes.new("t"); q.to_mesh(me); q.free(); b.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj(name, b, mat, c); m = o.modifiers.new("v", "REMESH"); m.mode = "VOXEL"; m.voxel_size = vox; m.use_smooth_shade = True; s = o.modifiers.new("s", "SMOOTH"); s.iterations = it; s.factor = .5
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    if not me.materials: me.materials.append(mat)
    return o
def bell_(loc, rad, seg=20, rings=12):
    b = T.bm_sphere(1, seg, rings)
    for v in b.verts: v.co = V((v.co.x * rad[0] + loc[0], v.co.y * rad[1] + loc[1], v.co.z * rad[2] + loc[2]))
    return b
def btube(a, b, r0, r1, seg=14):
    a, b = V(a), V(b); q = T.bm_cyl(r0, (b - a).length, seg, r1); bmesh.ops.transform(q, matrix=Matrix.Translation((a + b) / 2) @ (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4(), verts=q.verts[:]); return q

# ================================================================ ground, sky, far desert
g = T.box("gnd", (44, 34, .1), (2, 8, -.05), SAND, c="noline"); T.uv_box(g, 2.6)
T.box("gndf", (260, 200, .1), (0, 120, -.08), tc("#c86a6a"), c=FAR)
rr = random.Random(4)
def mesa(name, x, y, w, h, col, seed):
    """flat-topped rock with steps and slanted scree"""
    r_ = random.Random(seed); o = lathe(name, [(w * 1.45, -1), (w * 1.18, h * .22), (w * 1.02, h * .34), (w * .98, h * .62), (w * .88, h * .66), (w * .84, h * .98), (w * .80, h), (0, h)], tc(col, (.62, .55, .95)), FAR, 22)
    for v in o.data.vertices: k = 1 + .10 * math.sin(math.atan2(v.co.y, v.co.x) * 5 + seed) + .05 * math.sin(math.atan2(v.co.y, v.co.x) * 11 + seed * 2); v.co.x *= k; v.co.y *= k
    for k in (1.18, .80): o.data.materials.append(tc("#" + "".join(f"{min(255, int(int(col[q:q + 2], 16) * k)):02x}" for q in (1, 3, 5)), (.62, .55, .95)))
    b3 = bmesh.new(); b3.from_mesh(o.data)
    for z in (.42, .50, .72, .80, .90): bmesh.ops.bisect_plane(b3, geom=b3.verts[:] + b3.edges[:] + b3.faces[:], plane_co=(0, 0, h * z), plane_no=(0, 0, 1))
    for q in b3.faces: z = q.calc_center_median().z / h; q.material_index = 1 if .42 < z < .50 or .80 < z < .90 else 2 if .72 < z < .80 or .22 < z < .34 else 0
    b3.to_mesh(o.data); b3.free(); o.location = (x, y, 0); return o
for i, a in enumerate(((-9, 34, 4.2, 9, "#d8604e"), (-19, 40, 5, 12, "#b8507a"), (5.5, 40, 3.0, 8, "#c8567a"), (13, 34, 4.4, 10.5, "#e06a4a"), (25, 38, 5.5, 13, "#c05a86"), (36, 32, 5, 10, "#d8604e"), (-32, 32, 6, 11, "#d06058"), (0, 60, 12, 6, "#8a5ab8"), (20, 64, 14, 8, "#7a56b8"), (-24, 62, 13, 9, "#7a56b8"))): mesa(f"mesa{i}", *a, i)
for i in range(9): T.ell(f"dune{i}", (rr.uniform(4, 7), 2.4, rr.uniform(.5, 1.0)), (-18 + 5.4 * i, rr.uniform(16, 23), -.1), tc(("#e08a62", "#d87a6a")[i % 2]), c=FAR, seg=28, rings=12)
STARS = []
def stars():
    r_ = random.Random(12); bs = [bmesh.new() for _ in range(3)]
    for i in range(420):
        az = r_.uniform(-75, 75); el = r_.uniform(9, 64); d = V((math.sin(D2(az)) * math.cos(D2(el)), math.cos(D2(az)) * math.cos(D2(el)), math.sin(D2(el)))); p = V((2, 0, 1)) + d * 85; big = i % 14 == 0; s = r_.uniform(.7, 1.05) if big else r_.uniform(.10, .26)
        q = d.to_track_quat("Y", "Z"); n = 8 if big else 6; b = bs[i % 3]; b.faces.new([b.verts.new(p + q @ V((math.sin(math.tau * j / n), 0, math.cos(math.tau * j / n))) * s * ((1 if j % 2 == 0 else .26) if big else 1)) for j in range(n)])
    for i, b in enumerate(bs): o = T.mesh_obj(f"stars{i}", b, T.flat(f"cp_star{i}", ("#fff6d8", "#cfe4ff", "#ffe9a8")[i], 1.5).copy(), "noline", smooth=False); o.visible_shadow = False; STARS.append(o)
stars()
MOON = T.cyl("moon", 2.7, .2, (-10, 70, 23), T.flat("cp_moon", "#fff2b4", 1.25), c=FAR, seg=56, rot=(D2(90), 0, 0)); halo("moonh", (-10, 71, 23), 9.5, halo_mat("cp_hmoon", "#ffe9a0", .45))
for i, (x, z, r_) in enumerate(((-.9, .8, .55), (.9, -.2, .75), (-.4, -1.2, .4))): T.cyl(f"moonc{i}", r_, .1, (-10 + x, 69.85, 23 + z), T.flat("cp_moon2", "#ffe08a", 1.1), c=FAR, seg=28, rot=(D2(90), 0, 0))
CLM = T.toon("cp_cl", "#4f7af0", shadow=(.60, .62, .95), soft=.25, ao=False)
for i, (x, y, z, s_) in enumerate(((13, 60, 25, 2.2), (-22, 60, 20, 2.4), (30, 58, 21, 2.6), (2, 62, 38, 2.4))):
    for k in range(6): blob(f"ncl{i}{k}", (s_ * 1.5, s_ * .8, s_ * (.42 + .16 * math.sin(k * 1.9))), (x + (k - 2.5) * s_ * 1.05, y, z), CLM, FAR, i * 9 + k)

# ================================================================ props of the camp
def tube(name, path, rad, mat, ribs=9, c=W, seg=40, parent=None):
    """ribbed cactus limb along a path in the xz plane, round at the tip"""
    pts = []; 
    for a, b in zip(path, path[1:]): pts += [V(a).lerp(V(b), k / 6) for k in range(6)]
    pts.append(V(path[-1])); r_ = [rad] * len(pts); tip = pts[-1]; d = (pts[-1] - pts[-2]).normalized()
    for k in range(1, 6): a = k / 5 * math.pi / 2; pts.append(tip + d * rad * math.sin(a)); r_.append(max(.004, rad * math.cos(a)))
    bm = bmesh.new(); R = []
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(0, i - 1)]).normalized(); n = t.cross(V((0, 1, 0))).normalized(); R.append([bm.verts.new(p + (n * math.cos(a) + V((0, 1, 0)) * math.sin(a)) * r_[i] * (1 + .085 * math.cos(ribs * a))) for a in [math.tau * j / seg for j in range(seg)]])
    for p, q in zip(R, R[1:]):
        for j in range(seg): bm.faces.new((p[j], p[(j + 1) % seg], q[(j + 1) % seg], q[j]))
    sb = bmesh.new()                                                              # cream spines along the ribs
    for i in range(1, len(pts) - 3):
        t = (pts[i + 1] - pts[i - 1]).normalized(); n = t.cross(V((0, 1, 0))).normalized(); L_ = (pts[i + 1] - pts[i]).length
        for q in range(max(1, round(L_ / .10))):
            p = pts[i] + (pts[i + 1] - pts[i]) * (q + .5) / max(1, round(L_ / .10))
            for k in range(ribs):
                a = math.tau * k / ribs; d = n * math.cos(a) + V((0, 1, 0)) * math.sin(a); u_ = t.cross(d); b = p + d * rad * 1.088
                for g in (-1, 1): sb.faces.new([sb.verts.new(b + w) for w in (t * .007, -t * .007, u_ * g * .030 + d * .012 + t * .016)])
    T.mesh_obj(name + "_sp", sb, T.toon("cp_spine", "#fff0b8", shadow=(.75, .80, .95), ao=False), "noline", smooth=False)
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c)
def cactus(name, x, y, h, r=.17, arms=((1, .45, .55), (-1, .62, .40)), m=0, c=W, flower=True):
    v = V((x, y, 0)); mat = CACT[m]; tube(name, [v, v + V((0, 0, h * .5)), v + V((0, 0, h - r))], r, mat, c=c, ribs=10); q = r * .68
    for i, (s, z, up) in enumerate(arms):
        a = v + V((0, 0, h * z)); b = a + V((s * (r + .22), 0, .02)); tube(f"{name}a{i}", [a, a + V((s * (r + .08), 0, 0)), b + V((s * .07, 0, .06)), b + V((s * .10, 0, .18)), b + V((s * .10, 0, .18 + h * up * .5))], q, mat, c=c, ribs=8)
        if flower: T.ell(f"{name}fl{i}", (.05, .05, .04), b + V((s * .10, 0, .18 + h * up * .5 + q)), tc("#ff5f9e"), c=c, seg=10, rings=8)
    if flower:
        for k in range(3): T.ell(f"{name}ft{k}", (.055, .055, .045), v + V((.07 * (k - 1), -.03 * (k == 1), h + .015)), tc(("#ff5f9e", "#ffd24a", "#ff7fb0")[k]), c=c, seg=10, rings=8)
def pear(name, x, y, s=1.0, c=W, m=1):
    """prickly pear: flat pads with pink fruit"""
    for i, (dx, dz, a, r_) in enumerate(((0, .17, 0, .17), (-.15, .38, -.5, .13), (.15, .40, .55, .14), (.02, .52, .05, .12), (-.26, .55, -.6, .09))):
        o = T.ell(f"{name}{i}", (r_ * s * .85, .05 * s, r_ * s * 1.15), (x + dx * s, y + .015 * i, dz * s), CACT[m], c=c, seg=20, rings=12); o.rotation_euler = (0, a, 0)
        for k in (-1, 1): T.ell(f"{name}f{i}{k}", (.024 * s,) * 3, V((x + dx * s, y + .015 * i, dz * s)) + V((math.sin(a + k * .5), 0, math.cos(a + k * .5))) * r_ * 1.12 * s, tc("#ff5f9e"), c=c, seg=8, rings=6)
def tuft(name, x, y, s=1.0, col="#8fbf4a"):
    bm = bmesh.new(); r_ = random.Random(name)
    for i in range(9): a = r_.uniform(0, math.tau); d = V((math.cos(a), math.sin(a), 0)); n = V((-d.y, d.x, 0)) * .016 * s; t = d * r_.uniform(.05, .13) * s + V((0, 0, r_.uniform(.12, .24) * s)); bm.faces.new([bm.verts.new(q) for q in (d * .02 * s - n, d * .02 * s + n, t)])
    o = T.mesh_obj(name, bm, tc(col), "noline", smooth=False); o.location = (x, y, 0)
def rock(name, x, y, r_, i=0, c=W): return blob(name, (r_ * 1.2, r_, r_ * .8), (x, y, r_ * .30), STONE[i % 3], c, i + 3, 14, 10)
def lantern(name, p, s=1.0, c=W):
    x, y, z = p; T.cyl(name + "b", .085 * s, .04 * s, (x, y, z), RED, seg=14, c=c); gl = T.cyl(name + "g", .060 * s, .15 * s, (x, y, z + .095 * s), GLOWM, c="noline", seg=14, r2=.052 * s); gl.visible_shadow = False
    T.cyl(name + "t", .078 * s, .06 * s, (x, y, z + .20 * s), RED, seg=14, r2=.035 * s, c=c); torus(name + "h", .075 * s, .007 * s, (x, y, z + .24 * s), (math.pi / 2, 0, 0), IRON, c=c, seg=20, rs=6); halo(name + "hl", (x, y, z + .10 * s), .42 * s, HLAMP)
def wagon(x, y, yaw):
    r = grp_root("wag", x, y, W, D2(yaw)); P_ = [T.box("wgb", (2.5, 1.0, .10), (0, 0, .74), WOOD)]
    for s in (-1, 1): P_ += [T.box(f"wgs{s}", (2.6, .07, .36), (0, .50 * s, .95), BLUE), T.box(f"wgr{s}", (2.66, .10, .06), (0, .505 * s, 1.15), WOODB), T.box(f"wge{s}", (.07, 1.0, .36), (1.27 * s, 0, .95), BLUE)]
    for i, (wx, wr) in enumerate(((-.82, .42), (.80, .54))):
        P_.append(rod(f"wax{i}", (wx, -.68, wr), (wx, .68, wr), .035, DKW))
        for s in (-1, 1):
            P_.append(torus(f"wh{i}{s}", wr - .04, .042, (wx, .66 * s, wr), (math.pi / 2, 0, 0), RED, seg=36, rs=8)); P_.append(T.cyl(f"whh{i}{s}", .09, .14, (wx, .67 * s, wr), T.toon("cp_yel", "#ffc53a"), rot=(math.pi / 2, 0, 0), seg=16))
            for q in range(5): a = math.pi * q / 5 + .2; d = V((math.cos(a), 0, math.sin(a))) * (wr - .05); c_ = V((wx, .66 * s, wr)); P_.append(rod(f"whk{i}{s}{q}", c_ - d, c_ + d, .020, WOODB))
    bm = bmesh.new(); NU, NA = 48, 20; G = []
    for i in range(NU + 1):
        u = -1 + 2 * i / NU; sag = .045 * abs(math.sin(u * 2 * math.pi)) ; fl = 1.05 + .12 * abs(u) ** 6; row = []
        for j in range(NA + 1): a = math.pi * j / NA; row.append(bm.verts.new((u * 1.36 + .16 * u * math.sin(a) * abs(u) ** 3, .54 * math.cos(a) * fl * (1 - sag * math.sin(a)), 1.14 + .98 * (math.sin(a) ** .82 if 0 < j < NA else 0) * fl * (1 - sag))))
        G.append(row)
    for p, q in zip(G, G[1:]):
        for j in range(NA): bm.faces.new((p[j], q[j], q[j + 1], p[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.03); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); P_.append(T.mesh_obj("wgc", bm, CANV, W))
    for s in (-1, 1):
        bm = bmesh.new(); bm.faces.new([bm.verts.new((1.18 * s, .50 * math.cos(math.pi * j / 16), 1.12 + .95 * math.sin(math.pi * j / 16) ** .82)) for j in range(17)]); P_.append(T.mesh_obj(f"wgi{s}", bm, T.flat("cp_wgi", "#c9703a"), "noline", smooth=False))
    for i, u in enumerate((-1.02, -.5, .5, 1.02)):                                  # bows showing through the cloth
        q = [V((u * 1.30, .575 * math.cos(math.pi * j / 18), 1.14 + 1.03 * (math.sin(math.pi * j / 18) ** .82 if 0 < j < 18 else 0))) for j in range(19)]; P_ += [rod(f"wgh{i}{j}", a, b, .016, ROPE, c="noline") for j, (a, b) in enumerate(zip(q, q[1:]))]
    for s in (-1, 1):
        for i, (u, z, c_) in enumerate(((-.28, 1.42, "#2fa7a0"), (.92, 1.52, "#ff8a3c"), (-1.02, 1.50, "#e2453b"))): P_.append(T.box(f"wgpt{s}{i}", (.24, .05, .22), (u, .565 * s, z), tc(c_), rot=(.10 * s, .12 - .1 * i, 0)))
    P_.append(rod("wgt", (-1.3, 0, .55), (-2.3, 0, .30), .04, WOODB)); P_.append(barrel("wbr", .0, -.80, s_=.55)); 
    for q in bpy.data.objects:
        if q.name.startswith("wbr_h"): P_.append(q)
    for o in P_:
        if o.name.startswith("wbr"): o.location.z += .42
        o.parent = r
    return r
def horse(name, x, y, yaw, col, mane, sock, blanket, s=1.0):
    """toy horse, nose to -x of its root; returns the nodding head and the tail"""
    r = grp_root(name, x, y, W, D2(yaw)); r.scale = (s,) * 3; m = T.toon("h_" + col[1:], col); mm = T.toon("hm_" + mane[1:], mane); P_ = []
    b = [bell_((0, 0, .98), (.60, .27, .29), 28, 16), bell_((-.38, 0, 1.0), (.27, .25, .30)), bell_((.38, 0, 1.0), (.29, .27, .30)), btube((-.44, 0, 1.02), (-.72, 0, 1.46), .22, .135)]
    for sx, sy in ((-.42, -.14), (-.42, .14), (.44, -.15), (.44, .15)): b += [btube((sx, sy, .92), (sx + .02, sy, .42), .12, .066), btube((sx + .02, sy, .45), (sx, sy, .06), .066, .062)]
    P_.append(melt(name + "_b", b, m, .030, it=5))
    for i, (sx, sy) in enumerate(((-.42, -.14), (-.42, .14), (.44, -.15), (.44, .15))): P_ += [T.cyl(f"{name}_s{i}", .077, .16, (sx + .005, sy, .20), tc(sock), seg=16, r2=.074), T.cyl(f"{name}_f{i}", .095, .12, (sx - .005, sy, .06), M["dark"], seg=16, r2=.078)]
    P_.append(T.mesh_obj(name + "_bl", bell_((0, 0, 1.0), (.27, .295, .315), 28, 16), blanket, W)); P_.append(T.mesh_obj(name + "_bl2", bell_((0, 0, 1.0), (.17, .305, .325), 28, 16), T.toon("cp_yel", "#ffc53a"), W)); P_.append(melt(name + "_sd", [bell_((.0, 0, 1.33), (.21, .19, .07)), bell_((-.17, 0, 1.40), (.05, .07, .09)), bell_((.17, 0, 1.38), (.05, .16, .10))], T.toon("cp_sad", "#a0522e", gloss=.3), .02))
    for i in range(6): u = i / 5; P_.append(blob(f"{name}_m{i}", (.085, .055, .12), (lerp(-.46, -.66, u), 0, lerp(1.26, 1.62, u)), mm, W, i))
    H = _em(name + "_hd"); H.parent = r; H.location = (-.72, 0, 1.50); Q = [melt(name + "_h", [bell_((0, 0, .02), (.175, .145, .165)), btube((-.04, 0, .0), (-.27, 0, -.17), .13, .095), bell_((-.30, 0, -.18), (.125, .115, .105))], m, .016)]
    Q.append(T.mesh_obj(name + "_mz", bell_((-.335, 0, -.195), (.105, .122, .095)), tc(sock), W)); Q.append(blob(name + "_fl", (.08, .07, .07), (-.06, 0, .17), mm, W, 9))
    for s_ in (-1, 1):
        e = T.cyl(f"{name}_e{s_}", .050, .15, (.03, .085 * s_, .21), m, seg=12, r2=.008); e.rotation_euler = (-.25 * s_, 0, 0); Q.append(e)
        Q += [T.ell(f"{name}_y{s_}", (.050, .020, .056), (-.085, .137 * s_, .055), T.flat("cp_eye", "#ffffff"), seg=16, rings=10), T.ell(f"{name}_p{s_}", (.026, .012, .032), (-.095, .153 * s_, .050), BLK, c="noline", seg=12, rings=8), T.ell(f"{name}_n{s_}", (.016, .010, .020), (-.385, .100 * s_, -.175), BLK, c="noline", seg=10, rings=6)]
    for o in (torus(name + "_br", .125, .012, (-.20, 0, -.115), (0, D2(-52), 0), RED, seg=28, rs=6),): Q.append(o)
    for o in Q: o.parent = H
    TL = _em(name + "_tl"); TL.parent = r; TL.location = (.62, 0, 1.14)
    for i in range(6): q = blob(f"{name}_t{i}", (.075 + .02 * math.sin(i), .07, .12), (.05 + .06 * math.sin(i * .6), 0, -.02 - .12 * i), mm, W, i + 20); q.parent = TL
    for o in P_: o.parent = r
    return H, TL
def bedroll(name, x, y, yaw, c1, c2, c=W):
    r = grp_root(name, x, y, c, D2(yaw)); P_ = []
    def pad(n, s, loc, mat, b=.03): bm = T.bm_box(*s); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=3, profile=.5, affect="EDGES"); o = T.mesh_obj(n, bm, mat, c); o.location = loc; P_.append(o)
    pad(name + "a", (.62, 1.45, .09), (0, 0, .045), T.toon("br" + c1[1:], c1))
    for i in range(4): pad(f"{name}s{i}", (.635, .13, .095), (0, -.50 + .30 * i, .048), T.toon("br" + c2[1:], c2), .02)
    o = T.cyl(name + "p", .10, .52, (0, .62, .17), CANV, rot=(0, math.pi / 2, 0), seg=20, c=c); P_.append(o)
    for o in P_: o.parent = r
def rolled(name, x, y, z, yaw, c1, c2):
    r = grp_root(name, x, y, W, D2(yaw)); r.location.z = z; P_ = [T.cyl(name + "a", .13, .60, (0, 0, .13), T.toon("br" + c1[1:], c1), rot=(0, math.pi / 2, 0), seg=24)]
    for i, q in enumerate((-.19, .19)): P_.append(torus(f"{name}r{i}", .131, .014, (q, 0, .13), (0, math.pi / 2, 0), DKW, seg=24, rs=6))
    for s in (-1, 1): P_ += [torus(f"{name}e{s}{k}", k, .010, (.302 * s, 0, .13), (0, math.pi / 2, 0), T.toon("br" + c2[1:], c2), seg=20, rs=6) for k in (.035, .075, .108)]
    for o in P_: o.parent = r
def log(name, a, b, r_):
    T.stick(T.mesh_obj(name, T.bm_cyl(1, 1, 18), WOODB, W), a, b, r_); d = (V(b) - V(a)).normalized()
    for i, p in enumerate((V(a) - d * .004, V(b) + d * .004)): o = T.cyl(f"{name}e{i}", r_ * .86, .012, p, tc("#ffd9a0"), seg=18); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o = torus(f"{name}k{i}", r_ * .45, .006, p + d * (.008 if i else -.008), (0, 0, 0), DKW, c="noline", seg=18, rs=5); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
def tent(x, y, yaw):
    r = grp_root("tent", x, y, W, D2(yaw)); P_ = []; w, h, d = .95, 1.55, 1.9; a = math.atan2(h, w); Ls = math.hypot(w, h) + .12
    for s in (-1, 1):
        for i in range(5): o = T.box(f"tn{s}{i}", (Ls, d / 5, .035), (s * (w / 2 + .02), -d / 2 + d / 5 * (i + .5), h / 2), (T.toon("cp_t1", "#ff8a3c"), CANV)[i % 2], rot=(0, s * a, 0)); P_.append(o)
    bm = bmesh.new(); bm.faces.new([bm.verts.new(q) for q in ((-w + .06, -d / 2 + .25, 0), (w - .06, -d / 2 + .25, 0), (0, -d / 2 + .25, h - .08))]); P_.append(T.mesh_obj("tnin", bm, T.flat("cp_tin2", "#ffb04a"), "noline", smooth=False))
    P_ += [rod("tnp", (0, -d / 2 - .03, 0), (0, -d / 2 - .03, h + .22), .03, WOODB), T.ell("tnk", (.05,) * 3, (0, -d / 2 - .03, h + .24), RED, seg=12, rings=8)]
    for o in P_: o.parent = r
wagon(-1.55, 3.9, 52)
HORSES = [horse("hsa", 1.50, 3.10, 28, "#c96a36", "#ffe0a0", "#fff2dc", T.toon("cp_hb1", "#2fa7a0"), 1.05), horse("hsb", 2.65, 4.0, 18, "#8f6ad0", "#3a2f6a", "#e8e0ff", T.toon("cp_hb2", "#e2453b"), 1.05)]
for i, x in enumerate((.10, 1.05)): rod(f"hr{i}", (x, 2.35 + .3 * i, 0), (x, 2.35 + .3 * i, .95), .05, WOODB)
rod("hrb", (-.05, 2.30, .82), (1.2, 2.70, .82), .042, WOODB); rod("rein0", (.62, 2.49, .84), (.59, 2.72, 1.42), .010, RED)
cactus("ca0", -2.10, 1.75, 2.35, .19); cactus("ca1", 2.55, 1.95, 2.0, .17, ((-1, .42, .5), (1, .58, .42)), 1); cactus("ca2", .35, 6.2, 3.2, .24, m=1); cactus("ca3", -4.2, 6.0, 3.4, .25); cactus("ca4", 5.35, 3.6, 2.9, .22, ((-1, .5, .5), (1, .4, .6))); cactus("ca5", 7.3, 3.0, 2.3, .19, m=1); cactus("ca6", 3.9, 7.0, 3.3, .25, ((1, .45, .5),)); cactus("ca7", 9.4, 5.8, 3.3, .25); cactus("ca8", -1.55, -.30, 1.05, .12, ((1, .45, .4),), 1)
pear("pp0", -1.55, .85, 1.25); pear("pp1", 1.75, .95, 1.1, m=0); pear("pp2", 5.95, 1.7, 1.4); pear("pp3", 3.2, 2.3, 1.2, m=0); pear("pp4", 2.75, -.55, 1.1); pear("pp5", 6.4, .3, 1.2, m=0)
bedroll("bd0", -1.30, 1.95, -12, "#e2453b", "#ffd24a"); bedroll("bd1", -.50, 2.15, -6, "#2f7fd0", "#fff0cf"); bedroll("bd2", 3.45, 2.15, 24, "#8a4fc8", "#ffd24a"); rolled("rl0", 1.35, 1.55, 0, 20, "#2fa7a0", "#fff0cf"); rolled("rl1", 1.38, 1.60, .25, 8, "#ff8a3c", "#fff0cf"); rolled("rl2", 5.55, 1.05, 0, -25, "#e2453b", "#ffd24a"); rolled("rl3", 3.05, .95, 0, 25, "#ffc53a", "#e2453b")
log("lg0", (-1.55, .35, .12), (-1.10, 1.05, .12), .125); log("lg1", (1.15, .62, .12), (1.62, .20, .12), .12)
tent(7.0, 4.6, -12); barrel("br0", 5.75, 2.35, s_=.95); barrel("br1", -2.05, 1.05, s_=.85)
bx = MB(); bx.box((.46, .42, .40), (3.15, 1.75, .20)); bx.box((.34, .32, .28), (3.13, 1.77, .54)); bx.obj("crt", WOOD, W, .7); lantern("la0", (3.13, 1.74, .70), 1.1); lantern("la1", (5.75, 2.35, .70), 1.2); lantern("la2", (-2.05, 1.05, .63), 1.1)
for i in range(26): x, y = rr.uniform(-3, 7.5), rr.uniform(-1.6, 4.5); (rock(f"rk{i}", x, y, rr.uniform(.03, .08), i) if min((V((x, y, 0)) - q).length for q in (FIRE, TUB, LN + V((0, -.3, 0)), V((0, .7, 0)), V((-.7, .3, 0)))) > .55 else None)
for i, (x, y, r_) in enumerate(((-2.75, 1.2, .30), (3.25, 2.95, .34), (2.15, .85, .16), (6.65, 1.2, .30), (-1.05, -.85, .11), (1.55, -.95, .10), (3.35, -.55, .12), (5.35, -.45, .12))): rock(f"rkb{i}", x, y, r_, i + 1)
for i, (x, y) in enumerate(((-1.0, -.55), (.55, -1.0), (1.72, -.35), (-.2, -1.25), (-2.4, .3), (2.2, 1.35), (3.45, .35), (5.1, .15), (4.8, 1.9), (4.0, -.55), (.9, 1.95), (-1.0, 1.35), (6.1, .85), (4.55, 2.7), (-.55, 3.2))): tuft(f"tf{i}", x, y, rr.uniform(.8, 1.3), ("#9fcf52", "#d8c24a", "#6fc27a")[i % 3])
for i, (x, y, s_) in enumerate(((3.55, -.95, 1.5), (5.35, -.85, 1.4), (4.75, -1.15, .9), (3.9, -1.25, 1.0), (-.75, -1.55, 1.2), (.95, -1.55, 1.1), (.1, -1.75, .9), (1.6, -1.25, 1.2))): tuft(f"tg{i}", x, y, s_, ("#9fcf52", "#6fc27a", "#d8c24a")[i % 3])
for i in range(60): x, y = rr.uniform(-2.2, 6.6), rr.uniform(-2.0, 1.6); (T.ell(f"pb{i}", (rr.uniform(.012, .035), rr.uniform(.012, .03), .012), (x, y, .004), STONE[i % 3], c="noline", seg=10, rings=6) if (V((x, y, 0)) - FIRE).length > .5 else None)
for i in range(16):                                                                # wind ripples in the sand
    x, y = -1.9 + .55 * i + rr.uniform(-.2, .2), rr.uniform(-1.7, -.45); w_ = rr.uniform(.25, .5); q = [V((x + w_ * (k / 6 - .5), y + .035 * math.sin(k * 1.1 + i), .002)) for k in range(7)]; [rod(f"rp{i}{k}", a, b, .006, tc("#d8854e"), c="noline") for k, (a, b) in enumerate(zip(q, q[1:]))] if (V((x, y, 0)) - FIRE).length > .75 else None
pear("pf0", -1.02, -1.62, .85); rolled("rf0", -.62, -1.72, 0, 24, "#ff9a3c", "#fff0cf"); rock("rkf0", 1.42, -1.62, .13, 1); rock("rkf1", 1.22, -1.72, .08, 0); lantern("laf", (1.95, -1.05, .02), 1.15); rock("rkf2", -.62, -1.80, .09, 2); pear("pf1", 1.62, -1.55, .8, m=0)
# fire: ring of stones, crossed logs, flames, embers, coffee pot
for i in range(11): a = math.tau * i / 11; blob(f"fs{i}", (.085, .070, .062), FIRE + V((math.cos(a) * .33, math.sin(a) * .33, .035)), STONE[i % 3], W, i, 14, 10).rotation_euler = (0, 0, a + 1.57)
T.cyl("ash", .30, .02, FIRE + V((0, 0, .008)), T.toon("cp_ash", "#6a4a5a"), c="noline", seg=30)
for i in range(4): a = math.pi * i / 4 + .4; d = V((math.cos(a), math.sin(a), 0)) * .25; rod(f"fl{i}", FIRE + d + V((0, 0, .05)), FIRE - d * .75 + V((0, 0, .19 + .01 * i)), .036, DKW)
FLM = []
for i, (dx, dy, r_, h, col, k) in enumerate(((-.13, .02, .10, .40, "#f2501a", 1), (.13, .03, .10, .43, "#f2501a", 1), (0, .05, .155, .62, "#ee4416", 1), (-.07, -.03, .080, .35, "#ff9a20", 1.1), (.075, -.03, .082, .38, "#ff9a20", 1.1), (0, -.045, .10, .44, "#ffb02a", 1.15), (.0, -.10, .060, .24, "#ffe88a", 1.3))):
    o = lathe(f"flm{i}", [(0, 0), (r_ * .75, .02 * h), (r_, h * .20), (r_ * .82, h * .45), (r_ * .38, h * .76), (r_ * .10, h * .94), (0, h)], T.flat(f"cp_f{col[1:]}", col, k), "noline", 18, smooth=True); o.location = FIRE + V((dx, dy, .06)); o.visible_shadow = False; FLM.append(o)
EMB = [T.ell(f"emb{i}", (.011, .011, .011), (0, 0, -5), T.flat("cp_emb", "#ffb43a", 2.0), c="noline", seg=8, rings=6) for i in range(18)]
for o in EMB: o.visible_shadow = False
halo("fhalo", FIRE + V((0, .10, .32)), .80, HFIRE)
POT = lathe("pot", [(0, 0), (.095, 0), (.100, .02), (.080, .15), (.062, .19), (.066, .20), (.02, .225), (.02, .245), (0, .25)], T.toon("cp_pot", "#3f8fe0", gloss=.5), W, 24); POT.location = FIRE + V((-.52, -.10, .0)); rod("pots", POT.location + V((.075, -.02, .09)), POT.location + V((.15, -.04, .18)), .018, T.toon("cp_pot", "#3f8fe0")); torus("poth", .055, .011, POT.location + V((-.10, .02, .11)), (math.pi / 2, 0, .2), T.toon("cp_pot", "#3f8fe0"), seg=18, rs=6)
FL = T.point("fire", FIRE + V((0, .10, .55)), "#ff8a2c", 120, .12, True); FL2 = T.point("fire2", LN + V((-.5, -1.7, 1.25)), "#ff8f34", 0, .15, True)

# ================================================================ water tub
TR, TH = .27, .27
WTUB = lathe("tub", [(0, 0), (TR * .84, 0), (TR * 1.02, TH), (TR * .93, TH), (TR * .78, .03), (0, .03)], T.toon("cp_tub", "#ffffff", tex=P.planks("cp_tub", "#e0954a", "#7a4524", 5, size=512, nails=False)), W, 30); WTUB.location = TUB
WTUB.data.uv_layers.new() if not WTUB.data.uv_layers else None
for p in WTUB.data.polygons:
    for li in p.loop_indices: v = WTUB.data.vertices[WTUB.data.loops[li].vertex_index].co; WTUB.data.uv_layers.active.data[li].uv = ((math.atan2(v.y, v.x) / math.tau) % 1 * 3, v.z)
for i, z in enumerate((.06, .20)): torus(f"tubh{i}", TR * (.86 + .60 * z), .012, TUB + V((0, 0, z)), (0, 0, 0), IRON, seg=36, rs=6)
WATER = T.cyl("water", TR * .925, .01, TUB + V((0, 0, .215)), T.toon("cp_wat", "#3fb8f0", gloss=.6), c="noline", seg=30)
SPL = [drop(f"dr{i}", ("#8fe0ff", "#d8f6ff")[i % 2], 1.0) for i in range(70)]
STEAM = [puffs(12), puffs(12)]
STAR5 = [star(f"sr{i}", "#fff0a0") for i in range(8)]

# ================================================================ clothes line
JS, LZ = 1.12, 1.33          # jeans scale, height of the line
for i, x in enumerate((-1.45, 1.40)): rod(f"po{i}", LN + V((x, 0, 0)), LN + V((x, 0, 1.75)), .055, WOODB); rod(f"poc{i}", LN + V((x - .22, 0, 1.42)), LN + V((x + .22, 0, 1.42)), .035, WOODB); rock(f"por{i}", LN.x + x + .12, LN.y - .08, .10, i)
def linez(x): return LZ + .10 * ((x / 1.42) ** 2)
lp = [LN + V((x, 0, linez(x))) for x in np.linspace(-1.45, 1.40, 15)]
for i, (a, b) in enumerate(zip(lp, lp[1:])): rod(f"cl{i}", a, b, .012, ROPE, c="noline"); 
lantern("la3", tuple(LN + V((-1.62, -.02, 1.10))), 1.0)
JR = _em("jr"); JR.location = LN + V((0, 0, LZ)); JN, JP = jeans("jn", JS, crotch=True); JN.parent = JR; JN.location = (0, .118 * JS, -.040 * JS)
PEGM = T.toon("cp_peg", "#ffdf9a")
def pegs(n, xs):
    for i, x in enumerate(xs): z = linez(x); T.box(f"{n}{i}", (.030, .040, .125), LN + V((x, -.026, z - .018)), PEGM); T.box(f"{n}s{i}", (.036, .046, .014), LN + V((x, -.026, z - .01)), IRON, c="noline")
pegs("pgj", (-.155, .155))
def longjohns(x, s, c):
    """red long johns with white buttons"""
    r = _em("lj"); r.location = LN + V((x, .02, linez(x) - .02)); b = [bell_((0, .0, -.20), (.17, .075, .26)), bell_((0, 0, -.40), (.165, .075, .14))]
    for q in (-1, 1): b += [btube((q * .085, 0, -.44), (q * .11, 0, -.92), .085, .052), btube((q * .13, 0, -.07), (q * .30, 0, -.38), .062, .042)]
    P_ = [melt("ljb", b, T.toon("cp_lj", c), .014)] 
    for i in range(4): P_.append(T.ell(f"ljk{i}", (.013, .010, .013), (0, -.078, -.10 - .09 * i), T.flat("cp_btn", "#fff4dc"), c="noline", seg=10, rings=6))
    for o in P_: o.parent = r
    r.scale = (s,) * 3; return r
LJ = longjohns(.86, .98, "#e8443c"); pegs("pgl", (.80, .92))
def blanket(x0, x1):
    bm = bmesh.new(); ul = None; G = [[bm.verts.new((lerp(x0, x1, i / 12), .025 * math.sin(i * 1.1) - .012, linez(lerp(x0, x1, i / 12)) - .0 - j * .062)) for i in range(13)] for j in range(13)]; fs = {}
    for j in range(12):
        for i in range(12): fc = bm.faces.new((G[j][i], G[j + 1][i], G[j + 1][i + 1], G[j][i + 1])); fc.material_index = (0, 1, 2, 0, 3, 3, 0, 2, 1, 0, 0, 1)[j]
    o = T.mesh_obj("blk", bm, [T.toon("cp_k0", "#2fb0a8"), T.toon("cp_k1", "#ffd24a"), T.toon("cp_k2", "#e2453b"), T.toon("cp_k3", "#fff0cf")], W); o.location = LN; m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .012; return o
blanket(-1.22, -.62); pegs("pgb", (-1.12, -.92, -.72))
bpy.data.objects["jn_cr"].hide_render = True
for q in bpy.data.objects["jn_cr"].children: q.hide_render = True
RV = rivet("orv", .034)                                      # the odd rivet, big enough to read on a phone
RVL = V((0, .118 * JS, -.040 * JS)) + JP["crotch"]           # where it sits, in the space of JR
HOLE = T.cyl("hole", .011, .004, RVL + V((0, .006, 0)), BLK, rot=(math.pi / 2, 0, 0), c="noline", seg=14); HOLE.parent = JR
PL, PLJ = pliers(); PL.scale = (1.55,) * 3; PLT = .200 * 1.55

# ================================================================ cast: three cowboys, plates, spoons, their own hot rivet
A_ = cowboy("cc", "#ee4338", "#e0a050", seed=1); L_ = cowboy("cl", "#22b3a4", "#fff0cf", "#7a4a26", seed=2, moustache=True); R_ = cowboy("cr", "#ffb92e", "#a85a3a", "#2b211e", seed=3)
SPOT = {"cc": (0, .74, 0), "cl": (-.64, .30, 26), "cr": (.64, .30, -26)}
def hot_rivet(a):
    bv = BVHTree.FromBMesh(C._bean_bm(C.TOR_RX * 1.045, C.TOR_RY * 1.045, C.TOR_RZ * 1.02)); h, n, *_ = bv.ray_cast(V((0, -1, -.135)), V((0, 1, 0))); m = T.flat(f"hot_{a.ch.name}", "#c9692e", 1.0)
    o = T.cyl(a.ch.name + "_hr", .025, .016, h + n * .010, m, c="noline", seg=18); o.rotation_euler = n.to_track_quat("Z", "Y").to_euler(); o.parent = a.ch.torso; _hull(o, .004, taper=0)
    hl = halo(a.ch.name + "_hh", (0, 0, 0), .10, HRIV); w = [halo(f"{a.ch.name}_w{i}", (0, 0, -5), .05, HWISP) for i in range(3)]
    for q in w: q.visible_shadow = False
    return o, m, hl, w
HOT = {a.ch.name: hot_rivet(a) for a in (A_, L_, R_)}
_c0, _c1 = V(T.hexrgb("#c9692e")[:3]), V(T.hexrgb("#ff9a2a")[:3])
def heat(a, f, g):
    o, m, hl, w = HOT[a.ch.name]; e = next(n for n in m.node_tree.nodes if n.bl_idname == "ShaderNodeEmission"); fl = 1 + .10 * math.sin(f * 1.1 + a.seed); e.inputs["Color"].default_value = (*_c0.lerp(_c1, g), 1); e.inputs["Strength"].default_value = 1 + 1.7 * g * fl
    bpy.context.view_layer.update(); p = o.matrix_world.translation; d = (cam.matrix_world.translation - p).normalized(); hl.location = p + d * .035; hl.scale = (max(1e-4, .155 * g * fl),) * 3
    for i, q in enumerate(w):
        u = ((f + i * 5 + a.seed * 3) % 20) / 20; q.location = p + d * .06 + V(((-1) ** i * (.09 + .10 * u) + .02 * math.sin(u * 7 + i * 2 + a.seed), 0, .03 + .34 * u)); k = max(0, g - .45) * 1.7 * math.sin(math.pi * u); q.scale = (max(1e-4, k * (.05 + .09 * u)),) * 3
def mk_plate(n):
    r = _em("pl_" + n); o = lathe(f"pl_{n}0", [(0, 0), (.085, 0), (.135, .028), (.130, .034), (.083, .008), (0, .008)], TIN, "noline", 28); o.parent = r; _hull(o, .006, taper=0); b = blob(f"pl_{n}b", (.075, .070, .030), (0, 0, .018), tc("#c8552e"), "noline", 5, 16, 10); b.parent = r
    for i in range(6): q = T.ell(f"pl_{n}c{i}", (.017, .013, .012), (.045 * math.cos(i * 1.1), .045 * math.sin(i * 1.1), .042), tc("#ff8f4a"), c="noline", seg=10, rings=6); q.parent = r
    s = _em("sp_" + n); a = rod(f"sp_{n}h", (0, -.05, 0), (0, .11, 0), .008, TIN, c="noline"); a.parent = s; b = T.ell(f"sp_{n}t", (.025, .034, .010), (0, .135, 0), TIN, c="noline", seg=14, rings=8); b.parent = s
    for q in (a, b): _hull(q, .004, taper=0)
    return r, s
DISH = {k: mk_plate(k) for k in ("cc", "cl", "cr")}
DUST = [puffs(5) for _ in range(3)]

def legs2(a, lg, pole):
    """same legs, knees pointed where a squat needs them"""
    ch = a.ch; Mt = ch.torso.matrix_basis
    for s, sx, ft in (("L", 1, lg[0]), ("R", -1, lg[1])):
        hip = Mt @ V((.055 * sx, 0, -C.TOR_RZ * .8)); k, t = ch.ik(hip, V(ft) + V((0, 0, .022)), C.LEG_L, C.LEG_L, hip + V((pole[0] * sx, pole[1], pole[2]))); T.stick(ch.seg[f"thigh{s}"], hip, k, C.LIMB_R); T.stick(ch.seg[f"shin{s}"], k, t, C.LIMB_R); ch.joint[f"knee{s}"].location = k; ch.foot[s].location = ft
def W_(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
SQ = -.30
def by_fire(a, f, q, expr, bite=0.0, look=0, hy=0.0, nod=0.0, shake=0.0, talk=0.0):
    """crouched (q = 1) or standing (q = 0) at the fire, plate in the left hand, spoon in the right"""
    n = a.ch.name; x, y, yaw = SPOT[n]; z = SQ * q; a.at(x, y, yaw, z); sx = .115 + .02 * q; lg = ((sx, -.02, -z), (-sx, -.02, -z)); w = .006 * math.sin(f * .16 + a.seed * 2)
    hl = W_(a, (.200, -.265 - .02 * q, lerp(.74, .81, q) + w)); pc = hl + Matrix.Rotation(a.yaw, 3, "Z") @ V((-.105, -.015, .012)); dish = pc + V((0, 0, .035)); mouth = W_(a, (-.02, -.275, 1.055))
    tip = dish.lerp(mouth, ss(bite)); hr = W_(a, (-.200, -.275, .86 + w)).lerp(W_(a, (-.165, -.330, .985)), ss(bite)) + V((0, 0, .012 * math.sin(f * .5 + a.seed) * (1 - bite) * (q > .9)))
    a.pose(f, expr, armL=hl, armR=hr, legs=lg, lean=.05 + .09 * q, look=look, head_yaw=hy, head_nod=nod, head_tilt=.03 * math.sin(f * .09 + a.seed * 2) + shake * .05 * math.sin(f * 2.4) + talk * .06 * math.sin(f * .45))
    legs2(a, lg, (.42, -.6, -.05)); PLT_, SP = DISH[n]; PLT_.location = pc; PLT_.rotation_euler = (0, 0, a.seed); hold(SP, hr, tip - hr, cam.matrix_world.translation); grip(a, f, "L", hl); grip(a, f, "R", hr)
def hop(a, f, t0, per, h, x, y, yaw, expr, amp=1.0, seed=0):
    """jumps from foot to foot, hands flapping air at the hips"""
    n = f - t0; k, u = divmod(max(0, n), per); u /= per; z = h * 4 * u * (1 - u) * (1.35 if k == 0 else 1); up = 1 if k % 2 else -1; sw = .10 * math.sin(math.pi * u)
    if k == 0: lf = rf = V((.0, -.0, 0)); lg = ((.12 + sw, -.05 * math.sin(math.pi * u), .04 * math.sin(math.pi * u)), (-.12 - sw, -.05 * math.sin(math.pi * u), .04 * math.sin(math.pi * u)))
    else: lift = .16 * math.sin(math.pi * min(1, u * 1.15)); lg = ((.11, -.10 * (up > 0) * lift / .16, lift * (up > 0)), (-.11, -.10 * (up < 0) * lift / .16, lift * (up < 0)))
    fl = f * 2.3 + seed; a.at(x, y, yaw, z); g = ss(n / 5 - .4) if k == 0 else 1; ups = 1 - g
    hl = V((.255 + .045 * math.sin(fl), -.06, .60 + .055 * math.cos(fl))).lerp(V((.34, -.05, .98)), ups); hr = V((-.255 - .045 * math.sin(fl), -.06, .60 + .055 * math.cos(fl))).lerp(V((-.34, -.05, .98)), ups)
    a.pose(f, expr, armL=tuple(hl), armR=tuple(hr), legs=lg, lean=.04, head_tilt=.10 * math.sin(f * .55 + seed), head_yaw=.18 * math.sin(f * .3 + seed), squash=1 + .06 * math.sin(math.pi * u) - (.06 if u < .1 and k else 0), breathe=False)
    return k, u
def toss(n, f, p0, v, spin):
    """plate flung up at the leap: up, over, lands on the sand"""
    t = max(0, f - LEAP - 1); p = V(p0) + V(v) * t - V((0, 0, .0085)) * t * t; PLT_, SP = DISH[n]
    tl = (v[2] + math.sqrt(v[2] ** 2 + 4 * .0085 * (p0[2] - .03))) / (2 * .0085); q = min(t, tl); g_ = V(p0) + V(v) * q - V((0, 0, .0085)) * q * q; PLT_.location = V((g_.x, g_.y, max(.03, g_.z))); u = q / tl; PLT_.rotation_euler = (math.tau * u * spin, .3 * math.sin(math.pi * u), u * 3)
    s0 = V(p0) + V((-.10, -.02, .06)); vs = V(v) * .9 + V((-.012, -.006, .012)); tl2 = (vs.z + math.sqrt(vs.z ** 2 + 4 * .0085 * (s0.z - .02))) / (2 * .0085); q = min(t, tl2); SP.location = s0 + vs * q - V((0, 0, .0085)) * q * q; SP.rotation_euler = (math.pi * 4 * q / tl2, 0, 1 + q * .1 / 1)

# ================================================================ shots
def show_line(on):
    for o in LINEOBJ: o.hide_render = not on
def park(*acts):
    for a in acts: a.hide()
def rivet_on(f, off=None):
    """rivet head faces us; root sits under the head, stem goes into the cloth"""
    RV.rotation_mode = "QUATERNION"; J = JR.matrix_basis
    if off is None: RV.location = J @ (RVL + V((0, .008, 0))); RV.rotation_quaternion = (J.to_3x3() @ Matrix.Rotation(math.pi / 2, 3, "X")).to_quaternion()
    return J @ RVL
def shot_look(f):
    """he bends to the jeans, taps the odd rivet, looks at us: really?"""
    t = f - F0; ring = math.exp(-(f - TING) / 9) if f >= TING else 0; JR.rotation_euler = (D2(1.4 * math.sin(f * .07) - 5.0 * ring * math.sin((f - TING) * .55)), 0, D2(1.5 * math.sin(f * .05))); rp = rivet_on(f)
    tap = rp + V((-.030, -.062, .004)); near = rp + V((-.13, -.17, -.01)); low = LN + V((-.13, -.62, .80)); chin = None
    A_.at(LN.x - .41, LN.y - .40, 42); hl = key(f, ((816, low), (828, near), (837, near + V((-.02, -.02, .0))), (TING, tap), (TING + 3, tap), (TING + 9, near), (858, near), (866, near + V((-.03, -.05, -.02)))))
    if TING + 9 < f < 862: hl = hl + V((.012, .008, 0)) * math.sin((f - TING - 9) * .8)
    hr = W_(A_, (-.15, -.250, .905 + .006 * math.sin(f * .2)))                    # knuckles at the chin
    ex = "neutral" if f < 818 else "skeptical" if f < TING else "confused" if f < 860 else "skeptical"; back = ss((f - 857) / 8); lean = key(f, ((812, .04), (826, .20), (TING, .23), (854, .20), (866, .08)))
    A_.pose(f, ex, armL=hl, armR=hr, legs=((.10, -.02, 0), (-.10, .03, 0)), lean=lean, look=1 if f < 857 else 0, head_yaw=lerp(.12, -.42, back), head_nod=lerp(.06, -.03, back), head_tilt=key(f, ((818, 0), (832, .10), (TING + 2, .02), (850, -.12), (868, .12))))
    grip(A_, f, "L", hl); grip(A_, f, "R", hr); n = f - TING; glint(rp, n, .15)
    n = f - 868; 
    if 0 <= n < 12: glint(rp, n, .13, big=False)
def glint(p, n, r, big=True):
    for i, o in enumerate(STAR5):
        q = i / 8 * math.tau + .2; u = n / 11; big_ = big and i == 0; o.location = p + (V((0, -.06, 0)) if big_ else V((math.cos(q), -.35, math.sin(q))) * (.05 + r * eo(u, 3))); k = (.105 * math.sin(math.pi * min(1, (n + 1.5) / 12)) if big_ else .036 * (1 - u) ** .7) if 0 <= n < 11 else 0; o.scale = (k,) * 3; o.rotation_euler = (0, n * .05 + i, D2(8))
def fire_talk(f):
    """standing round the fire, joking; then all three go down on their heels"""
    qs = [ss((f - DOWN - d) / 11) for d in (0, 2, 1)]; b = lambda *t: sum(bell(f, x, x + 16) for x in t)
    by_fire(A_, f, qs[0], "laugh" if f < 902 else "grin" if f < 926 else "smile", bite=b(938), talk=1 if f < 902 else 0)
    by_fire(L_, f, qs[1], "smile" if f < 890 else "laugh" if f < 914 else "happy", bite=b(941), hy=.12)
    by_fire(R_, f, qs[2], "grin" if f < 908 else "smile", bite=b(896, 940), hy=-.12)
    for a in (A_, L_, R_): heat(a, f, 0)
def fire_hot(f):
    """supper is good, then something warms up"""
    b = lambda *t: sum(bell(f, x, x + 15) for x in t)
    for a, d, bt, hy in ((A_, 0, (957,), 0), (L_, 3, (962,), .02), (R_, -3, (955,), -.20)):
        e = EYES + d; g = ss((f - GLOW - d) / 20); ex = "happy" if f < GLOW + d - 2 else "smile" if f < GLOW + d + 5 else "confused" if f < e - 5 else "worried" if f < e else "shock"; sh = ss((f - e) / 3)
        by_fire(a, f, 1, ex, bite=b(*bt), hy=hy, look=0, nod=-.05 * sh, shake=sh + .35 * ss((f - GLOW - d - 6) / 8)); heat(a, f, g)
def ouch(f):
    """up they go; two hop about, the third finds the water tub"""
    if f < LEAP:
        for a, hy in ((A_, 0), (L_, .02), (R_, -.1)): a_ = ss((f - CUTD + 1) / 3); by_fire(a, f, 1, "shock", hy=hy, shake=1); heat(a, f, 1)
        for d in DUST: pose_puffs(d, (0, 0, -5), .1, 0)
    else:
        k, u = hop(A_, f, LEAP, 9, .20, .0 + .05 * math.sin((f - LEAP) * .2), .74, 4, "shock" if f < 1009 else "pained", seed=0); k2, u2 = hop(L_, f, LEAP, 8, .19, -.62 - .03 * ss((f - LEAP) / 12), .32, 22, "shock" if f < 1007 else "pained" if f < 1024 else "shock", seed=2)
        for a in (A_, L_): heat(a, f, 1 - .35 * ss((f - 1016) / 16))
        for d, a, per, kk in ((DUST[0], A_, 9, k), (DUST[1], L_, 8, k2)): n = (f - LEAP) - per * max(1, (f - LEAP) // per); pose_puffs(d, (a.x, a.y - .08, .03), .15, n / 7 if kk else 0, .02)
        x0, y0 = SPOT["cr"][:2]
        if f < LAND: u = (f - LEAP) / (LAND - LEAP); hop(R_, f, LEAP, LAND - LEAP, .21, x0, y0, lerp(-26, -10, u), "shock", seed=4)
        elif f < SPLASH:
            u = max(0, (f - JUMP2) / (SPLASH - JUMP2)); cr = ss((f - LAND) / 2) * (1 - ss((f - JUMP2) / 2)); p = V((x0, y0, 0)).lerp(TUB, u); zz = lerp(0, -.445, u) + .62 * 4 * u * (1 - u) * .8 - .16 * cr; R_.at(p.x, p.y, lerp(-10, -34, u), zz); fz = max(0, -zz) if u == 0 else 0; s_ = ss(u * 2)
            lg = tuple(tuple(V((q * .11, -.02, fz)).lerp(V((q * .15, -.50, .92 - .0)), s_)) for q in (1, -1)); R_.pose(f, "shock", armL=tuple(V((.24, -.05, .60)).lerp(V((.33, -.04, 1.02)), s_)), armR=tuple(V((-.24, -.05, .60)).lerp(V((-.33, -.04, 1.02)), s_)), legs=lg, lean=lerp(.05, -.05, u), breathe=False); legs2(R_, lg, (.25, -.6, .5))
        else:
            n = f - SPLASH; dip = -.05 * math.exp(-n / 3) * math.cos(n * .9); R_.at(TUB.x, TUB.y, -34, -.445 + dip); lg = ((.15, -.50, .92 + .02 * math.sin(n * .5)), (-.15, -.50, .92 - .02 * math.sin(n * .5))); rel = ss((n - 6) / 6)
            hL, hR = W_(R_, V((.33, -.04, 1.02)).lerp(V((.295, -.02, .445 + TH + .02 - 0)), rel)), W_(R_, V((-.33, -.04, 1.02)).lerp(V((-.295, -.02, .445 + TH + .02)), rel))
            R_.pose(f, "shock" if n < 5 else "happy", armL=hL, armR=hR, legs=lg, lean=-.05, head_nod=-.10 * rel, head_tilt=.08 * math.sin(n * .25) * rel, breathe=False); legs2(R_, lg, (.25, -.6, .5))
        heat(R_, f, 1 if f < SPLASH else 0); n = f - LAND; pose_puffs(DUST[2], (x0, y0 - .08, .03), .16, n / 8, .02)
        for nme, v, sp in (("cc", (.010, -.004, .135), 2), ("cl", (-.020, -.018, .125), 2), ("cr", (-.008, -.045, .140), 3)):
            x, y, yw = SPOT[nme]; c_ = V((x, y, 0)) + Matrix.Rotation(D2(yw), 3, "Z") @ V((.045, -.30, 0)); toss(nme, f, (c_.x, c_.y, .43), v, sp)
    splash(f)
def splash(f):
    n = f - SPLASH
    for i, o in enumerate(SPL):
        r_ = random.Random(i + 50); a = r_.uniform(0, math.tau); m = n - r_.randint(0, 2); sp = r_.uniform(.012, .042); p = TUB + V((math.cos(a) * .22, math.sin(a) * .22, TH)) + V((math.cos(a) * sp, math.sin(a) * sp, r_.uniform(.05, .115))) * m - V((0, 0, .0092)) * m * m; o.location = p; q = r_.uniform(.6, 1.3); o.scale = (q,) * 3 if 0 <= m < 26 and p.z > .015 else (0,) * 3
    for j, st in enumerate(STEAM):
        for i, o in enumerate(st):
            m = n + 1 - j * 4 - (i % 4) * 1.2; u = m / 26
            if not 0 < u < 1: o.scale = (0,) * 3; continue
            a = i * 2.399 + j; side = V((math.cos(a), math.sin(a) * .35 + .20, 0)); e = eo(u, 2); o.location = TUB + V((0, .26, .30)) + side * (.24 + .26 * e) + V((0, 0, .15 + 1.15 * e + .10 * math.sin(i * 1.7))); k = (.21 + .05 * math.sin(i * 2.3)) * min(1, u * 7) * (1 - u) ** .6; o.scale = (k,) * 3; o.rotation_euler = (0, .3 * math.sin(i) + u, D2(-68))
def shot_pull(f):
    """pliers bite, three tugs, pop: the rivet is off and held up like a prize"""
    tug = (sum(bell(f, t, t + 5) * k for t, k in ((1047, .35), (1051, .6))) + (ss((f - 1055) / 1.6) if f >= 1055 else 0)) if f < POP else 0; n = f - POP; sw = 9 * math.exp(-n / 7) * math.cos(n * .55) if n >= 0 else 0
    JR.rotation_euler = (D2(1.0 * math.sin(f * .07) - 7.5 * tug + sw), 0, D2(1.2 * math.sin(f * .05)))           # cloth follows the pliers, then swings back
    rp = JR.matrix_basis @ RVL; dv = V((-.62, .74, .10)).normalized(); bx, by = LN.x + .47, LN.y - .56; lb = .10 * ss((f - 1046) / 3)
    out = eo(n / 5, 3) if n >= 0 else 0; up = ss((n - 4) / 7) if n >= 0 else 0
    A_.at(bx, by, -40); appr = ss((f - CUTE + 2) / (BITE - CUTE)); rtip = rp + V((0, -.012, 0)); tip = rtip + V((.10, -.14, .0)) * (1 - appr)
    hd = tip - dv * PLT; d2 = dv
    if n >= 0:                                                                    # hand springs back toward us, then lifts the prize beside the face
        h0 = LN + V((0, 0, LZ)) + RVL + V((0, -.012, 0)) - dv * PLT; sho = W_(A_, (-.300, -.20, .900)); hd = h0.lerp(h0 + V((-.01, -.10, -.11)), out).lerp(sho, up); d2 = dv.lerp(V((-.50, -.15, .85)).normalized(), up).normalized()
    hl = W_(A_, (.175, -.20, .64)).lerp(W_(A_, (.27, -.10, .60)), up)
    ex = "smug" if f < 1046 else "angry" if n < 0 else "shock" if n < 4 else "grin"
    A_.pose(f, ex, armL=hl, armR=hd, legs=((.11, .03, 0), (-.10, -.03, 0)), lean=lerp(.13, -.02, max(lb * 5 * tug, out)) , look=-1 if f < POP + 5 else 0, head_yaw=lerp(-.10, .30, up), head_nod=.06 * (1 - up), head_tilt=.10 * tug - .10 * up)
    grip(A_, f, "R", hd); grip(A_, f, "L", hl); hw = A_.ch.hand_world("R"); hold(PL, hw, d2, cam.matrix_world.translation if up > .5 else V((LN.x - .3, LN.y - 3, 1.9)))
    op = .30 * (1 - ss((f - BITE + 5) / 4)) + .02
    for g_, e in zip((1, -1), PLJ): e.rotation_euler = (0, 0, g_ * -op)
    if n < 0: rivet_on(f)
    else:
        RV.rotation_mode = "QUATERNION"; bpy.context.view_layer.update(); RV.location = PL.matrix_world @ V((0, .200, .0)); q0 = Matrix.Rotation(math.pi / 2, 3, "X").to_quaternion(); fc = (cam.matrix_world.translation - RV.location).normalized(); RV.rotation_quaternion = q0.slerp((fc + V((-.35, 0, .25))).to_track_quat("Z", "Y"), up)
    glint(rp + V((0, -.03, 0)), n, .22)
    if n > 11: glint(RV.location, n - 12, .13, big=False)
def env(f):
    for i, o in enumerate(FLM): o.scale = (1 + .12 * math.sin(f * .55 + i * 2), 1, .84 + .17 * math.sin(f * .42 + i * 1.7) + .08 * math.sin(f * .9 + i)); o.rotation_euler = (0, .10 * math.sin(f * .33 + i * 1.3), 0)
    for i, o in enumerate(EMB):
        r_ = random.Random(i); T_ = r_.randint(34, 60); u = ((f + r_.randint(0, 60)) % T_) / T_; o.location = FIRE + V(((-1 if i % 2 else 1) * (.10 + .42 * u ** .7) + .06 * math.sin(u * 6 + i), .08 + r_.uniform(-.05, .12), .35 + 1.9 * u)); k = r_.uniform(.5, 1.0) * (1 - u) ** .5 * min(1, u * 8); o.scale = (k,) * 3
    for i, o in enumerate(STARS): next(n for n in o.data.materials[0].node_tree.nodes if n.bl_idname == "ShaderNodeEmission").inputs["Strength"].default_value = 1.35 + .35 * math.sin(f * .17 + i * 2.1)
    fk = 1 + .07 * math.sin(f * .5) + .05 * math.sin(f * .83); FL.data.energy = 115 * fk; line = f < CUTB or f >= CUTE; FL2.data.energy = 95 * (1 + .03 * math.sin(f * .5)) if line else 0
    j = f >= CUTD and f < CUTE
    for i, (H, TL) in enumerate(HORSES): H.rotation_euler = (0, D2(5 * math.sin(f * .06 + i * 2) + (10 if j else 0)), D2(4 * math.sin(f * .045 + i))); TL.rotation_euler = (D2(16 * math.sin(f * .13 + i)), 0, 0)
    LJ.rotation_euler = (D2(2.2 * math.sin(f * .07 + 1)), D2(1.2 * math.sin(f * .05)), 0); WATER.location.z = .215
DISHOBJ = [o for r in DISH.values() for e in r for o in (e, *e.children_recursive)]; HOTOBJ = [q for k in HOT.values() for q in (k[0], *k[0].children, k[2], *k[3])]
LINEOBJ = [PL, *PL.children_recursive]
HP = lambda a: (lambda: head(a))
CAMS = [(F0, 0, CUTB, (LN.x + 1.05, LN.y - 3.35, 1.36), (LN.x - .20, LN.y - .2, .98), 47, (LN.x + .72, LN.y - 2.80, 1.24), (LN.x - .20, LN.y - .2, 1.00), 47, 0, 4.0, HP(A_), .15),
        (CUTB, 0, CUTC, (-.95, -3.95, 1.62), (.05, .4, .92), 49, (-.35, -3.55, 1.25), (.05, .4, .80), 49, 0, 4.0, HP(A_), .1),
        (CUTC, 0, CUTD, (1.15, -3.55, 1.04), (.06, .3, .78), 48, (.80, -3.42, 1.00), (.06, .3, .78), 48, 0, 4.0, HP(A_), .15),
        (CUTD, 0, CUTE, (.30, -3.95, 1.25), (.04, .3, .90), 50, (.72, -4.55, 1.20), (.22, .2, .90), 50, 0, 4.5, HP(R_), .2),
        (CUTE, 0, F1, (LN.x - .95, LN.y - 3.15, 1.30), (LN.x + .24, LN.y - .2, 1.00), 47, (LN.x - .58, LN.y - 2.90, 1.24), (LN.x + .30, LN.y - .2, 1.02), 47, 0, 4.0, HP(A_), .15)]
KICKS += [(SPLASH, .7), (POP, .5)]
STATE = [None]; DYN = [*SPL, *EMB, *STAR5, *[o for q in (*STEAM, *DUST) for o in q]]
bpy.context.view_layer.update(); NOCULL = {FL, FL2, cam, sun, *DYN, *DISHOBJ, *HOTOBJ, *LINEOBJ, *JN.children_recursive, *RV.children_recursive, HOLE}
STATIC = [(o, sum(((o.matrix_world @ V(b)) for b in o.bound_box), V()) / 8) for o in bpy.data.objects if o.type == "MESH" and o not in NOCULL and not any(c.name == "far" for c in o.users_collection)]
CASTOBJ = {q for a in (A_, L_, R_) for q in a.ch.root.children_recursive}; STATIC = [(o, p) for o, p in STATIC if o not in CASTOBJ and not o.name.startswith(("stars", "gnd", "moon"))]
def cull(s):
    """leave out what a shot can never show: the ink pass would still pay for it"""
    for o, p in STATIC: near = p.y < 5.5; o.hide_render = near and (p.x < (3.0 if s == 4 else 1.0) if s in (0, 4) else p.x > 3.4)
    for a in (L_, R_):
        for o in a.ch.root.children_recursive: o.hide_render = s in (0, 4)
    for o in (*JN.children_recursive, *RV.children_recursive): o.hide_render = s not in (0, 4) or o.name.startswith("jn_cr")
def anim(f):
    s = 0 if f < CUTB else 1 if f < CUTC else 2 if f < CUTD else 3 if f < CUTE else 4; ln = s in (0, 4)
    if STATE[0] != s:
        for o in DISHOBJ + HOTOBJ: o.hide_render = ln
        for o in LINEOBJ: o.hide_render = s != 4
        cull(s); STATE[0] = s
    cams(f, CAMS); env(f); [setattr(o, "scale", (0, 0, 0)) for o in STAR5]
    if s != 3:
        for d in DUST: pose_puffs(d, (0, 0, -5), .1, 0)
        splash(-999)
    if ln: L_.at(*SPOT["cl"]); by = [park(L_, R_)]
    else: JR.rotation_euler = (D2(1.4 * math.sin(f * .07)), 0, 0); rivet_on(f)
    HOLE.hide_render = f < POP
    (shot_look, fire_talk, fire_hot, ouch, shot_pull)[s](f)
    for o in DYN:
        h = o.scale.x < 1e-3
        for w in (o, *o.children): w.hide_render = h
    cams(f, CAMS); q = cam.matrix_world.to_quaternion()
    for o in HALOS: o.rotation_mode = "QUATERNION"; o.rotation_quaternion = q
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"))
    run(anim, soft=set())
