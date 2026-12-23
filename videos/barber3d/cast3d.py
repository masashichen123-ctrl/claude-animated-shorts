# Hats, wigs and hand props for Char (char3d.py).
from kit import *
import char3d as C
from char3d import soft, _shell, _hull, _edge_band, _head_bm, RX, RY, RZ, INK, OUTLINE
from mathutils.bvhtree import BVHTree

def _bvh(): return BVHTree.FromBMesh(_head_bm())
def _add(ch, o, ol=OUTLINE * 0.8, shell=False):
    o.parent = ch.head
    if ol: _hull(o, ol, shell=shell)
    return o
def shell_hat(ch, nm, col, front=0.55, back=-0.35, side=0.05, k=1.07, bumps=(), gloss=0.15):
    """cap of cloth/hair: rim height (fraction of RZ) front / side / back"""
    bvh = _bvh()
    def z0(th):
        c = math.cos(th); return (side + (front - side) * max(0, c) ** 0.8 + (back - side) * max(0, -c)) * RZ
    m = soft(f"{nm}_{ch.name}", col, shade=(0.62, 0.60, 0.76), lo=0.0, hi=1.4, gloss=gloss); band = T.flat("limb_ink", INK)
    o = T.mesh_obj(f"{ch.name}_{nm}", _shell(k, lambda p: z0(math.atan2(p.x, -p.y)), bvh, bumps), [m, band], "chars"); _add(ch, o, shell=True)
    b = T.mesh_obj(f"{ch.name}_{nm}l", _edge_band(bvh, lambda t: z0(t) * k, 0.018), band, "noline"); b.parent = ch.head
    return o, m
def coif(ch, col="#f2ead6"): return shell_hat(ch, "coif", col, 0.58, -0.45, -0.30, 1.05)
def felt_hat(ch, col="#a8332f", band="#e0b040", brim=1.36, feather=None):
    """round medieval felt hat: soft dome and a rolled brim, sits level on the crown"""
    m = soft(f"felt_{ch.name}", col, shade=(0.55, 0.50, 0.70), lo=0.0, hi=1.4, gloss=0.25)
    d = T.mesh_obj(f"{ch.name}_dome", T.bm_sphere(1, 32, 18), m, "chars"); 
    for v in d.data.vertices: v.co = Vector((v.co.x * RX * 0.90, v.co.y * RY * 0.90, max(-0.15, v.co.z) * RZ * 0.80))
    d.location = (0, 0.015, RZ * 0.62); _add(ch, d)
    r = torus(f"{ch.name}_brim", RX * 0.93, 0.036, (0, 0.012, RZ * 0.56), (0.07, 0, 0), m, c="chars", seg=48, rs=12); _add(ch, r)
    if feather:
        bm = T.bm_sphere(1, 14, 10); f = T.mesh_obj(f"{ch.name}_fea", bm, soft(f"fea_{ch.name}", feather), "chars")
        for v in f.data.vertices: v.co = Vector((v.co.x * 0.03 * (1 - 0.5 * v.co.z) + 0.05 * v.co.z ** 2, v.co.y * 0.012, v.co.z * 0.13))
        f.location = (-RX * 0.86, -0.03, RZ * 1.0); f.rotation_euler = (0, -0.5, 0); _add(ch, f, 0.009)
def wig(ch, col="#efe9de"):
    o, m = shell_hat(ch, "wig", col, 0.62, -0.75, -0.10, 1.10, (((0.0, -0.25, 0.97), 0.10, 50, 1.3),), 0.1)
    for s in (-1, 1):
        for k in range(3):
            e = T.mesh_obj(f"{ch.name}_curl{s}{k}", T.bm_sphere(1, 18, 12), m, "chars")
            for v in e.data.vertices: v.co = Vector((v.co.x * 0.040, v.co.y * 0.085, v.co.z * 0.038))
            e.location = (s * (RX * 1.02 - 0.012 * k), 0.02, RZ * (0.06 - 0.33 * k)); _add(ch, e, 0.010)
def tricorn(ch, col="#2e2a3a", trim="#d9a83a"):
    m = soft(f"tri_{ch.name}", col, shade=(0.6, 0.55, 0.8), lo=0.0, hi=1.4, gloss=0.3); g = soft(f"trit_{ch.name}", trim)
    d = T.mesh_obj(f"{ch.name}_tdome", T.bm_sphere(1, 28, 14), m, "chars")
    for v in d.data.vertices: v.co = Vector((v.co.x * RX * 0.72, v.co.y * RY * 0.72, max(0, v.co.z) * RZ * 0.55))
    d.location = (0, 0, RZ * 0.98); _add(ch, d)
    bm = bmesh.new(); N = 60; rows = []
    for i in range(N):
        a = 2 * math.pi * i / N; tri = abs(math.cos(1.5 * (a + math.pi / 2)))      # 1 at the three corners
        row = []
        for q in (0.0, 0.5, 1.0):
            r = RX * (0.70 + q * (0.30 + 0.38 * tri ** 2.0)); z = RZ * (0.92 + 0.34 * q * (1 - tri ** 1.5) + 0.02)
            row.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z)))
        rows.append(row)
    for i in range(N):
        a, b = rows[i], rows[(i + 1) % N]
        for q in (0, 1): bm.faces.new((a[q], b[q], b[q + 1], a[q + 1]))
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.016); bm.normal_update(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = T.mesh_obj(f"{ch.name}_tbrim", bm, m, "chars"); _add(ch, o, 0.010)

# ------------------------------------------------ hand props: empties with +Y pointing away from the hand, +Z to camera
def _em(name): o = bpy.data.objects.new(name, None); T.link(o, "rigs"); return o
def _p(o, root, ol=0.007):
    o.parent = root
    if ol: _hull(o, ol, taper=0.2)
    return o
STEEL = lambda: soft("scis_steel", "#a9b4c8", shade=(0.36, 0.40, 0.58), lo=0.05, hi=1.15, gloss=0.9, gloss_lo=0.40, gloss_hi=0.50)
def pliers():
    r = _em("pliers"); parts = []
    for g in (1, -1):
        e = _em(f"pl{g}"); e.parent = r
        a = rod(f"plh{g}", (0, 0.10, 0), (0.035 * g, -0.03, 0), 0.012, soft("scis_red", "#e0303a", shade=(0.55, 0.35, 0.55)), c="noline"); _p(a, e, 0)
        b = T.mesh_obj(f"plj{g}", T.bm_sphere(1, 16, 10), STEEL(), "noline")
        for v in b.data.vertices: v.co = Vector((-g * (0.012 + 0.018 * (1 - v.co.y ** 2)) + v.co.x * 0.012, 0.15 + v.co.y * 0.06, v.co.z * 0.014))
        _p(b, e); parts.append(e)
    pv = T.mesh_obj("plp", T.bm_sphere(0.02, 14, 8), T.flat("limb_ink", INK), "noline"); pv.location = (0, 0.10, 0); pv.parent = r
    return r, parts
def saw():
    r = _em("saw"); bm = bmesh.new(); N = 12; pts = [(0.0, 0.05), (0.0, 0.46), (-0.07, 0.46)]
    for i in range(N): y = 0.46 - (i + 0.5) * 0.41 / N; pts += [(-0.115 + 0.03 * 0, y), (-0.085, y - 0.017)]
    pts += [(-0.10, 0.05)]
    t = [bm.verts.new((x, y, 0.006)) for x, y in pts]; b = [bm.verts.new((x, y, -0.006)) for x, y in pts]
    bm.faces.new(t); bm.faces.new(b[::-1])
    for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((t[i], b[i], b[j], t[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); _p(T.mesh_obj("sawb", bm, STEEL(), "noline", smooth=False), r, 0.009)
    h = T.box("sawh", (0.11, 0.10, 0.03), (-0.04, 0.0, 0), OAKM(), c="noline"); _p(h, r, 0.009); return r
def OAKM(): return soft("handle", "#a8683a", shade=(0.55, 0.45, 0.6))
def bowl():
    r = _em("bowl"); bm = bmesh.new(); N = 28; prof = [(0.03, -0.055), (0.085, -0.04), (0.115, 0.0), (0.125, 0.035), (0.112, 0.035), (0.10, 0.005), (0.0, -0.02)]
    rows = [[bm.verts.new((a * math.cos(2 * math.pi * i / N), a * math.sin(2 * math.pi * i / N), z)) for a, z in prof] for i in range(N)]
    for i in range(N):
        a, b = rows[i], rows[(i + 1) % N]
        for q in range(len(prof) - 1): bm.faces.new((a[q], b[q], b[q + 1], a[q + 1]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    _p(T.mesh_obj("bowlm", bm, soft("brass", "#dfa53a", shade=(0.55, 0.42, 0.5), gloss=0.7), "noline"), r, 0.008)
    L = T.cyl("bowll", 0.098, 0.004, (0, 0, 0.0), T.flat("bloodm", "#b3222c"), c="noline"); L.parent = r; return r, L
def tooth():
    bm = T.bm_sphere(1, 20, 14)
    for v in bm.verts:
        x, y, z = v.co; k = 1 - 0.35 * max(0, -z)
        v.co = Vector((x * 0.055 * k + (0.012 * math.copysign(1, x) if z < -0.3 else 0), y * 0.04 * k, z * 0.065 - (0.03 * max(0, abs(x) - 0.25) if z < 0 else -0.012 * (abs(x)))))
    o = T.mesh_obj("tooth", bm, soft("toothm", "#fffdf4", shade=(0.80, 0.80, 0.92)), "noline"); _hull(o, 0.010, taper=0.3); return o
def drop(name, col="#c4242e", s=1.0):
    bm = T.bm_sphere(1, 14, 10)
    for v in bm.verts: kk = 1 - max(0, v.co.z) * 0.85; v.co = Vector((v.co.x * 0.02 * s * kk, v.co.y * 0.02 * s * kk, v.co.z * 0.032 * s))
    return T.mesh_obj(name, bm, soft("drop" + col[1:], col, gloss=0.5), "noline")
def cloth(name, col):
    bm = bmesh.new(); vv = [[bm.verts.new((0.05 * (i - 2) * (1 - 0.1 * j) + 0.012 * math.sin(j), 0.02 * math.sin(i * 1.8 + j * 0.7), -0.045 * j)) for i in range(5)] for j in range(8)]
    for j in range(7):
        for i in range(4): bm.faces.new((vv[j][i], vv[j][i + 1], vv[j + 1][i + 1], vv[j + 1][i]))
    return T.mesh_obj(name, bm, T.toon("rib" + col[1:], col, shadow=(0.72, 0.66, 0.84), ao=False), "world")
def bag():
    r = _em("bag"); _p(T.mesh_obj("bagm", T.bm_box(0.26, 0.12, 0.17), soft("bagmm", "#7a4a2c", shade=(0.5, 0.42, 0.6)), "noline", smooth=False), r, 0.010).location = (0, 0, -0.16)
    t = torus("bagh", 0.05, 0.010, (0, 0, -0.06), (math.radians(90), 0, 0), T.flat("limb_ink", INK), c="noline"); t.parent = r; return r
def puffs(n=9):
    """little cartoon clouds: four overlapping balls in one mesh, so the outline only shows on the outside"""
    m = soft("puffm", "#ffffff", shade=(0.86, 0.86, 0.96)); out = []
    for i in range(n):
        bm = bmesh.new()
        for q, (x, z, r) in enumerate(((-0.55, -0.12, 0.52), (0.0, 0.16, 0.68), (0.58, -0.08, 0.55), (0.05, -0.30, 0.5))):
            b = T.bm_sphere(r, 20, 14); vm = {v: bm.verts.new(v.co + Vector((x * (-1 if i % 2 else 1), 0.05 * q, z))) for v in b.verts}
            for fc in b.faces: bm.faces.new([vm[v] for v in fc.verts])
            b.free()
        o = T.mesh_obj(f"puff{i}", bm, m, "noline"); _hull(o, 0.09, taper=0.2); out.append(o)
    return out
def pose_puffs(ps, c, r, u, up=0.0):
    """dust burst: u 0..1, bursts open, then the clouds shrink away as they drift"""
    for i, o in enumerate(ps):
        if u <= 0 or u >= 1: o.scale = (0, 0, 0); continue
        a = i * 2.399; e = eo(u, 3); z = math.sin(i * 1.7) * 0.75
        o.location = Vector(c) + Vector((math.cos(a) * r * 0.8 * e, math.sin(a) * r * 0.8 * e, z * r * (0.7 + 0.5 * e) + up * e))
        k = r * 0.36 * max(0.0, 1 - u) ** 1.3 * min(1, u * 6 + 0.35); o.rotation_euler = (0, 0.25 * math.sin(i * 2.1) + u * 0.3, math.radians(-68)); o.scale = (k, k, k)
def star(name, col="#ffd84a"):
    bm = bmesh.new(); pts = [((1.0 if q % 2 == 0 else 0.42) * math.sin(q * math.pi / 4), (1.0 if q % 2 == 0 else 0.42) * math.cos(q * math.pi / 4)) for q in range(8)]
    bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pts]); return T.mesh_obj(name, bm, T.flat("star" + col[1:], col, 1.0), "noline")
def qmark():
    c = bpy.data.curves.new("q", "FONT"); c.body = "?"; f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../barberpole/assets/Nunito-Black.ttf")
    c.font = bpy.data.fonts.load(f); c.size = 0.5; c.extrude = 0.035; c.bevel_depth = 0.008; c.align_x = "CENTER"
    o = bpy.data.objects.new("qt", c); T.link(o, "noline"); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o); bpy.data.objects.remove(o); bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4); bmesh.ops.rotate(bm, verts=bm.verts[:], matrix=Matrix.Rotation(math.radians(90), 3, "X")); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    q = T.mesh_obj("qmark", bm, soft("qm", "#ffc93a", shade=(0.8, 0.5, 0.45)), "noline", smooth=False); return q

def hold(o, pos, d, face):
    """put a prop at pos: its +Y along d, its +Z turned toward the point `face`"""
    d = Vector(d).normalized(); z = Vector(face) - Vector(pos); z = z - d * z.dot(d); z = z.normalized() if z.length > 1e-4 else Vector((0, -1, 0))
    o.location = pos; o.rotation_euler = Matrix((d.cross(z), d, z)).transposed().to_euler()
