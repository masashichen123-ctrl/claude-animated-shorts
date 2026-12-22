# 3D toon characters built from scratch, to the measured house construction:
#   big white head (H/W 0.93, egg -0.125, pointed crown n_top 1.70, fuller jaw n_bot 2.26, +x cheek bulge),
#   soft grey/lavender crescent shading, thick plum inverted-hull outline (heavier on the bottom / shadow side),
#   small coloured bean torso (~0.65 W wide, strong smooth gradient), thin dark stroke limbs (~0.06 W),
#   ink-dot hands (~0.12 W), small round-capped feet. ~3.3 head-heights tall, legs ~1.35 HH.
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix
from mathutils.bvhtree import BVHTree
from toon3d import toon, flat, decal_mat, mesh_obj, bm_sphere, link, coll, stick, hexrgb

W = 0.47                       # head width (m)
RX, RY, RZ = W / 2, W / 2 * 0.95, W / 2 * 0.93
TOR_RX, TOR_RY, TOR_RZ = 0.136, 0.115, 0.212
TOR_BOT = 0.56                 # torso bottom above the soles (1.37 HH of legs)
TOR_C = TOR_BOT + TOR_RZ       # torso centre
CHIN = TOR_BOT + 0.86 * 2 * RZ  # chin: ~0.86 HH of visible torso below the head
HEAD_C = CHIN + RZ             # head centre (top of head at HEAD_C + RZ)
HIP = TOR_BOT                  # kept for old callers
LIMB_R = 0.0135                # ~0.06 W stroke
HAND_R = 0.026                 # ink dot ~0.12 W
ARM_L, LEG_L = 0.20, 0.30
INK = "#241726"
OUTLINE = 0.016                # inverted-hull thickness (m) at the median; x1.5 at the bottom-right, x0.5 top-left
FACES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces")

def _mix_hex(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{int(round(x + (y - x) * t)):02x}" for x, y in zip(ca, cb))

def _luma(h):
    h = h.lstrip("#"); r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return 0.299 * r + 0.587 * g + 0.114 * b

# ---------------------------------------------------------------- materials
def soft(name, col, shade=(0.88, 0.86, 0.94), lo=0.05, hi=1.1, edge=0.0, edge_lo=0.55, edge_hi=0.95,
         gloss=0.0, gloss_rough=0.25, gloss_lo=0.35, gloss_hi=0.55, rim=0.0):
    """Smooth gradient toon: lit colour -> shade colour over a wide light range (no hard cel edge),
    optional crescent darkening toward the silhouette (edge), a sharp glossy highlight (gloss) and a light rim."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    dif = N.new("ShaderNodeBsdfDiffuse"); dif.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = N.new("ShaderNodeShaderToRGB"); L.new(dif.outputs[0], s2r.inputs[0])
    bw = N.new("ShaderNodeRGBToBW"); L.new(s2r.outputs[0], bw.inputs[0])
    lit = N.new("ShaderNodeMapRange"); lit.interpolation_type = "SMOOTHSTEP"
    lit.inputs["From Min"].default_value = lo; lit.inputs["From Max"].default_value = hi
    L.new(bw.outputs[0], lit.inputs["Value"])
    dark = N.new("ShaderNodeMath"); dark.operation = "SUBTRACT"; dark.inputs[0].default_value = 1.0
    L.new(lit.outputs[0], dark.inputs[1]); fac = dark.outputs[0]
    if edge > 0:
        lw = N.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.5
        er = N.new("ShaderNodeMapRange"); er.interpolation_type = "SMOOTHSTEP"
        er.inputs["From Min"].default_value = edge_lo; er.inputs["From Max"].default_value = edge_hi
        er.inputs["To Max"].default_value = edge
        L.new(lw.outputs["Facing"], er.inputs["Value"])
        # crescent mostly on the side away from the light: edge * (1 - 0.6 * lit)
        k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY_ADD"; k.inputs[1].default_value = -0.6; k.inputs[2].default_value = 1.0
        L.new(lit.outputs[0], k.inputs[0])
        e2 = N.new("ShaderNodeMath"); e2.operation = "MULTIPLY"; L.new(er.outputs[0], e2.inputs[0]); L.new(k.outputs[0], e2.inputs[1])
        mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"; mx.use_clamp = True
        L.new(fac, mx.inputs[0]); L.new(e2.outputs[0], mx.inputs[1]); fac = mx.outputs[0]
    base = hexrgb(col) if isinstance(col, str) else col
    sh = tuple(base[i] * shade[i] for i in range(3)) + (1,)
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
    L.new(fac, mix.inputs["Factor"]); mix.inputs["A"].default_value = base; mix.inputs["B"].default_value = sh
    colr = mix.outputs["Result"]
    if rim > 0:   # thin light rim just inside the shadow-side silhouette
        lw2 = N.new("ShaderNodeLayerWeight"); lw2.inputs["Blend"].default_value = 0.15
        rr = N.new("ShaderNodeMapRange"); rr.interpolation_type = "SMOOTHSTEP"
        rr.inputs["From Min"].default_value = 0.55; rr.inputs["From Max"].default_value = 0.8; rr.inputs["To Max"].default_value = rim
        L.new(lw2.outputs["Fresnel"], rr.inputs["Value"])
        rk = N.new("ShaderNodeMath"); rk.operation = "MULTIPLY"; L.new(rr.outputs[0], rk.inputs[0]); L.new(fac, rk.inputs[1])
        rm = N.new("ShaderNodeMix"); rm.data_type = "RGBA"; L.new(rk.outputs[0], rm.inputs["Factor"])
        L.new(colr, rm.inputs["A"]); rm.inputs["B"].default_value = tuple(min(1, b * 0.55 + 0.45) for b in base[:3]) + (1,)
        colr = rm.outputs["Result"]
    if gloss > 0:   # painted highlight: where the surface is lit AND faces the viewer (one clean soft blob, no env speckle)
        lw3 = N.new("ShaderNodeLayerWeight"); lw3.inputs["Blend"].default_value = 0.5
        fr = N.new("ShaderNodeMapRange"); fr.interpolation_type = "SMOOTHSTEP"
        fr.inputs["From Min"].default_value = gloss_hi; fr.inputs["From Max"].default_value = gloss_lo
        L.new(lw3.outputs["Facing"], fr.inputs["Value"])
        lr = N.new("ShaderNodeMapRange"); lr.interpolation_type = "SMOOTHSTEP"
        lr.inputs["From Min"].default_value = hi * 0.75; lr.inputs["From Max"].default_value = hi * 1.05
        L.new(bw.outputs[0], lr.inputs["Value"])
        gm = N.new("ShaderNodeMath"); gm.operation = "MULTIPLY"; L.new(fr.outputs[0], gm.inputs[0]); L.new(lr.outputs[0], gm.inputs[1])
        gs = N.new("ShaderNodeMath"); gs.operation = "MULTIPLY"; gs.inputs[1].default_value = gloss; L.new(gm.outputs[0], gs.inputs[0])
        ad = N.new("ShaderNodeMix"); ad.data_type = "RGBA"; L.new(gs.outputs[0], ad.inputs["Factor"])
        L.new(colr, ad.inputs["A"]); ad.inputs["B"].default_value = tuple(min(1, b * 0.35 + 0.65) for b in base[:3]) + (1,)
        colr = ad.outputs["Result"]
    em = N.new("ShaderNodeEmission"); L.new(colr, em.inputs["Color"]); em.inputs["Strength"].default_value = 1.0
    L.new(em.outputs[0], out.inputs[0])
    return m

def _ink_hull_mat():
    m = bpy.data.materials.get("char_outline")
    if m: return m
    m = flat("char_outline", INK)
    m.use_backface_culling = True
    try: m.use_backface_culling_shadow = True
    except Exception: pass
    return m

# ---------------------------------------------------------------- shapes
def _sesq(c, n):  # signed superellipse power
    return math.copysign(abs(c) ** (2.0 / n), c)

def _head_bm():
    """superellipse head: pointed crown, fuller jaw, egg-narrow chin, slightly fuller +x cheek."""
    bm = bm_sphere(1.0, 48, 28)
    for v in bm.verts:
        x, y, z = v.co
        h = math.sqrt(x * x + y * y)
        n = 1.70 if z > 0 else 2.26
        Z = _sesq(z, n); Hh = abs(h) ** (2.0 / n)
        Hh *= (1 + 0.125 * Z)                      # egg: narrower at the chin (Z=-1 -> 0.875)
        if h > 1e-6: x, y = x / h * Hh, y / h * Hh
        else: x, y = 0.0, 0.0
        if x > 0: x *= 1 + 0.06 * (0.6 + 0.4 * max(0.0, -Z))   # cheek/jaw bulge on the facing (+x) side
        v.co = Vector((x * RX, y * RY, Z * RZ))
    return bm

def _bean_bm(rx, ry, rz, n_top=2.2, n_bot=2.6, egg=0.12, seg=36, rings=22):
    """vertical bean/capsule: narrower top, widest low, fully round bottom."""
    bm = bm_sphere(1.0, seg, rings)
    for v in bm.verts:
        x, y, z = v.co
        h = math.sqrt(x * x + y * y)
        n = n_top if z > 0 else n_bot
        Z = _sesq(z, n); Hh = h ** (2.0 / n)
        Hh *= (1 - egg * Z)                        # wider toward the bottom
        if h > 1e-6: x, y = x / h * Hh, y / h * Hh
        v.co = Vector((x * rx, y * ry, Z * rz))
    return bm

def _copy_bm(bm):
    me = bpy.data.meshes.new("_tmp"); bm.to_mesh(me); b2 = bmesh.new(); b2.from_mesh(me); bpy.data.meshes.remove(me); return b2

def _hull(src, thick=OUTLINE, name=None, shift=(0.45, 0.0, -0.9), taper=0.5, shell=False):
    """inverted-hull outline: copy of src pushed out along normals, faces flipped, backface-culled flat ink.
    Thicker toward `shift` (local bottom/right = away from the key light), thinner on the opposite side."""
    bm = bmesh.new(); bm.from_mesh(src.data); bm.normal_update()
    sd = Vector(shift).normalized()
    for v in bm.verts:
        n = v.normal
        t = thick * (1 + taper * n.dot(sd))
        if shell and n.z < -0.35: t *= 0.15          # flat underside of a hair/cap shell: stay tight to the head
        v.co = v.co + n * t
    bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    o = mesh_obj(name or f"{src.name}_ol", bm, _ink_hull_mat(), "noline")
    o.parent = src
    try: o.visible_shadow = False
    except Exception: pass
    return o

def _raycast_front(bvh, x, z, back=1.0):
    hit = bvh.ray_cast(Vector((x, -back, z)), Vector((0, 1, 0)))
    return hit[0]

def _decal_bm(head_bm):
    """front shell over the face (-Y side) hugging the head surface; planar UVs cover x,z in [-RX, RX] x [-RZ, RZ]."""
    bvh = BVHTree.FromBMesh(head_bm)
    bm = bmesh.new(); n = 44; uvl = bm.loops.layers.uv.new()
    grid = {}
    for i in range(n + 1):
        for j in range(n + 1):
            u = -1 + 2 * i / n; w = -1 + 2 * j / n
            if u * u + w * w > 0.80: continue
            x, z = u * RX, w * RZ
            p = _raycast_front(bvh, x, z)
            if p is None: continue
            grid[(i, j)] = (bm.verts.new((x, p.y - 0.004, z)), (u + 1) / 2, (w + 1) / 2)
    for i in range(n):
        for j in range(n):
            ks = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if all(k in grid for k in ks):
                f = bm.faces.new([grid[k][0] for k in ks])
                for lp, k in zip(f.loops, ks): lp[uvl].uv = (grid[k][1], grid[k][2])
    return bm, bvh

def _crown_bm(scale, zfront, zback, sag=0.0, scallop=0.0):
    """the head's own crown pushed out by `scale`, cut by a plane that is lower at the back (hair/cap shell).
    `sag` bends the front edge into a shallow smile following the skull."""
    bm = _head_bm(); bm.verts.index_update(); clamped = set()
    for v in bm.verts:
        x, y, z = v.co
        yy = max(-1.0, min(1.0, y / RY))
        z0 = (zfront + (zback - zfront) * (yy + 1) / 2 - sag * (1 - min(1.0, (x / RX) ** 2)) * max(0.0, -yy)) * RZ
        if scallop: z0 -= scallop * RZ * max(0.0, math.cos(math.atan2(x, -y) * 5.0)) ** 0.7 * max(0.0, -yy)
        if z < z0: clamped.add(v.index)
        v.co = Vector((x * scale, y * scale, max(z, z0) * scale))
    _ink_underside(bm, clamped)
    return bm


def _sstep(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)

def _hair_z0(th):
    """hairline height (fraction of RZ) at azimuth th (0 = face front, +x = facing side): a fringe of pointed
    locks that never drops below 0.47 RZ over the face (brows at face y -0.32..-0.45 stay clear),
    dropping to sideburns at the sides and to the nape at the back."""
    a = abs(th)
    z = 0.59 - 0.54 * _sstep(0.80, 1.50, a) - 0.30 * _sstep(1.6, 2.7, a)
    k = (th + 0.20) / 0.42; fr = k - math.floor(k); tri = 1 - abs(2 * fr - 1)
    z -= 0.11 * tri ** 1.5 * (1 - _sstep(0.65, 1.05, a))          # pointed fringe locks
    return z

_HAIR_BUMPS = (   # (direction, amplitude (x radius), half-width deg, sharpness): swoop + crown tufts
    ((0.34, -0.50, 0.80), 0.085, 48, 1.4),
    ((0.10, -0.30, 0.95), 0.05, 30, 1.2),
    ((-0.20, 0.18, 0.96), 0.20, 12, 2.0),
    ((0.14, 0.30, 0.94), 0.16, 11, 2.0),
    ((-0.46, 0.02, 0.89), 0.12, 11, 2.0),
    ((0.05, 0.62, 0.78), 0.10, 11, 2.0),
)

def _ink_underside(bm, clamped):
    for f in bm.faces:
        if all(v.index in clamped for v in f.verts): f.material_index = 1

def _shell(scale, z0fun, bvh, bumps=(), seg=96, rings=56, ring=None):
    """hair/cap shell: the head shape pushed out by `scale` (plus direction bumps for tufts) above the rim z0fun(p)
    (m, head-local, p = unscaled head-surface point). Everything below the rim collapses onto a ring just inside the
    head surface at rim height, so the shell ends in a short inward ledge (ink, material 1) with no hidden skirt."""
    bm = bm_sphere(1.0, seg, rings); bm.verts.index_update(); clamped = set()
    bumps = [(Vector(d).normalized(), amp, math.cos(math.radians(w)), sh) for d, amp, w, sh in bumps]
    for v in bm.verts:
        d0 = v.co.normalized()
        x, y, z = v.co
        h = math.sqrt(x * x + y * y); n = 1.70 if z > 0 else 2.26
        Z = _sesq(z, n); Hh = abs(h) ** (2.0 / n); Hh *= (1 + 0.125 * Z)
        if h > 1e-6: x, y = x / h * Hh, y / h * Hh
        else: x, y = 0.0, 0.0
        if x > 0: x *= 1 + 0.06 * (0.6 + 0.4 * max(0.0, -Z))
        p = Vector((x * RX, y * RY, Z * RZ))
        z0 = z0fun(p)
        if p.z < z0:
            th = math.atan2(p.x, -p.y); d = Vector((math.sin(th), -math.cos(th), 0.0))
            zc = ring(th) if ring else z0 * scale          # one ring height per azimuth (no sloped skirt over the band)
            hit = bvh.ray_cast(Vector((0, 0, zc)), d)
            q = hit[0] if hit[0] is not None else Vector((d.x * RX, d.y * RY, zc))
            hq = Vector((q.x, q.y, 0.0)); hq -= hq.normalized() * 0.006
            v.co = Vector((hq.x, hq.y, zc)); clamped.add(v.index)
            continue
        k = scale
        for bd, amp, cw, sh in bumps:
            c = d0.dot(bd)
            if c > cw: k += amp * ((c - cw) / (1 - cw)) ** sh
        v.co = p * k
    _ink_underside(bm, clamped)
    return bm

def _edge_band(bvh, zfun, w, out=0.009, tuck=0.004, n=400):
    """ink band on the head surface just under a hair/cap rim, offset perpendicular to the rim curve so its width
    stays even along the pointed fringe locks. zfun(th) -> rim height (m)."""
    R = RX; ths = [-math.pi + 2 * math.pi * i / n for i in range(n)]; zs = [zfun(t) for t in ths]
    bm = bmesh.new(); rows = []
    def surf(th, z):
        d = Vector((math.sin(th), -math.cos(th), 0.0))
        hit = bvh.ray_cast(Vector((0, 0, z)), d)
        p = hit[0] if hit[0] is not None else Vector((d.x * RX, d.y * RY, z))
        hp = Vector((p.x, p.y, 0)); hp += hp.normalized() * out
        return bm.verts.new((hp.x, hp.y, z))
    for i in range(n):
        tx = (ths[(i + 1) % n] - ths[i - 1]) % (2 * math.pi) * R; tz = zs[(i + 1) % n] - zs[i - 1]
        L = math.hypot(tx, tz) or 1e-6; nx, nz = tz / L, -tx / L          # normal pointing down
        rows.append((surf(ths[i] - nx * tuck / R, zs[i] - nz * tuck), surf(ths[i] + nx * w / R, zs[i] + nz * w)))
    for i in range(n):
        a, b = rows[i], rows[(i + 1) % n]
        bm.faces.new([a[0], b[0], b[1], a[1]])
    return bm

def _cap_bill(cap_bm, z_e, length=0.125, phim=70, droop=5, curl=0.022, thick=0.020):
    """curved peak: a fan from the cap's front rim, longest at the centre, drooping forward, edges curled down."""
    bvh = BVHTree.FromBMesh(cap_bm)
    bm = bmesh.new(); ns, nt = 36, 8; vv = {}
    for i in range(ns + 1):
        s = -1 + 2 * i / ns; phi = math.radians(phim) * s
        d = Vector((math.sin(phi), -math.cos(phi), 0))
        hit = bvh.ray_cast(Vector((0, 0, z_e)), d)
        p0 = (hit[0] if hit[0] is not None else d * RX) - d * 0.05
        L = length * max(0.0, 1 - abs(s) ** 2.2) ** 0.6 + 0.053
        for j in range(nt + 1):
            t = j / nt; q = p0 + d * (L * t)
            q.z = z_e - L * t * math.tan(math.radians(droop)) - curl * s * s * t
            vv[(i, j)] = bm.verts.new(q)
    for i in range(ns):
        for j in range(nt):
            bm.faces.new([vv[(i, j)], vv[(i + 1, j)], vv[(i + 1, j + 1)], vv[(i, j + 1)]])
    bm.normal_update()
    for f in bm.faces:
        if f.normal.z < 0: f.normal_flip()
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    bm.normal_update()
    return bm

class Char:
    def __init__(self, name, shirt="#d8463c", skin="#fbf8f4", hair="#3a2a24", hair_style="mop", hat=None, hat_col="#c8323a",
                 pants="#1e1a22", stripes=None, moustache=False, scale=1.0, apron=None, coll_name="chars", vest=None, outline=True):
        self.name = name; self.scale = scale
        self.root = bpy.data.objects.new(name, None); link(self.root, "rigs")
        self.mats = {}
        # a white shirt under a white apron reads as one big white blob: put a coloured vest under a smaller apron
        if apron and vest is None and _luma(shirt) > 0.75: vest = "#2f8478"
        if vest: shirt = vest
        skin_m = soft(f"skin_{name}", skin, shade=(0.86, 0.84, 0.93), lo=0.10, hi=1.6, edge=0.85, edge_lo=0.45, edge_hi=0.92)
        shirt_m = soft(f"shirt_{name}", shirt, shade=(0.58, 0.60, 0.72), lo=0.0, hi=1.5, rim=0.35)
        hair_m = soft(f"hair_{name}", _mix_hex(hair, "#8a6a58", 0.18), shade=(0.50, 0.50, 0.68), lo=0.0, hi=1.3, gloss=0.20, gloss_lo=0.30, gloss_hi=0.55)
        ink_m = flat("limb_ink", INK)
        arm_m = leg_m = ink_m          # every limb is a thin dark ink stroke (reference), never shirt-coloured
        self.outline = outline
        # torso: small coloured bean, top hidden under the head
        self.torso = mesh_obj(f"{name}_torso", _bean_bm(TOR_RX, TOR_RY, TOR_RZ), shirt_m, coll_name)
        self.torso.parent = self.root; self.torso_base = Vector((0, 0, TOR_C))
        if outline: _hull(self.torso, OUTLINE * 0.85)
        if apron:
            # front-only bib apron: a panel projected onto the torso front, narrow at the chest, wider and round at the hem
            tb_ = _bean_bm(TOR_RX, TOR_RY, TOR_RZ); tbvh = BVHTree.FromBMesh(tb_)
            ab = bmesh.new(); grid = {}; nu, nw = 32, 44
            z_top, z_bot = TOR_RZ * 0.40, -TOR_RZ * 0.90
            for i in range(nu + 1):
                for j in range(nw + 1):
                    u = -1 + 2 * i / nu; t = j / nw                      # t: 0 hem .. 1 bib top
                    z = z_bot + (z_top - z_bot) * t
                    hw = TOR_RX * (0.70 - 0.28 * max(0.0, t - 0.45) / 0.55)
                    if t < 0.18: hw *= math.sqrt(max(0.0, 1 - ((0.18 - t) / 0.18) ** 2)) * 0.9 + 0.1   # rounded hem
                    x = u * hw
                    p = _raycast_front(tbvh, x, z)
                    if p is None: p = _raycast_front(tbvh, x + 1.3e-4, z + 0.7e-4)   # ray grazing an edge: retry
                    if p is None: continue
                    grid[(i, j)] = (x, z, p.y)
            def panel(grow, dy):
                pb = bmesh.new(); vv = {}
                for k, (x, z, y) in grid.items():
                    sx_ = 1 + grow / max(1e-4, TOR_RX * 0.7)
                    vv[k] = pb.verts.new((x * sx_, y - dy, z + (grow if k[1] == nw else (-grow if k[1] == 0 else 0))))
                for i in range(nu):
                    for j in range(nw):
                        ks = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                        if all(k in vv for k in ks): pb.faces.new([vv[k] for k in ks])
                return pb
            tb_.free(); ab.free()
            ap_m = soft(f"apron_{name}", apron, shade=(0.80, 0.80, 0.92), lo=0.0, hi=1.5)
            ap = mesh_obj(f"{name}_apron", panel(0.0, 0.007), ap_m, "noline"); ap.parent = self.torso
            ape = mesh_obj(f"{name}_apron_ink", panel(0.007, 0.003), flat("limb_ink", INK), "noline"); ape.parent = self.torso
        if stripes:
            sm = soft(f"stripe_{name}", stripes, shade=(0.58, 0.60, 0.72), lo=0.0, hi=1.5)
            for k in range(3):
                s = mesh_obj(f"{name}_str{k}", _bean_bm(TOR_RX * 1.02, TOR_RY * 1.02, 0.025, 2, 2, 0), sm, "noline")
                s.parent = self.torso; s.location = (0, 0, -0.12 + 0.09 * k)
        # neck pivot (torso top) + head
        self.neck = bpy.data.objects.new(f"{name}_neck", None); link(self.neck, "rigs"); self.neck.parent = self.torso
        self.neck.location = (0, 0, TOR_RZ)
        hbm = _head_bm(); hcopy = _copy_bm(hbm)
        self.head = mesh_obj(f"{name}_head", hbm, skin_m, coll_name); self.head.parent = self.neck
        self.head.location = (0, 0, HEAD_C - (TOR_C + TOR_RZ))
        if outline: _hull(self.head, OUTLINE)
        self.face_m = decal_mat(f"face_{name}", os.path.join(FACES, "neutral_0_1.png"))
        dbm, bvh = _decal_bm(hcopy); hcopy.free()
        self.face = mesh_obj(f"{name}_face", dbm, self.face_m, "noline"); self.face.parent = self.head
        try: self.face.visible_shadow = False
        except Exception: pass
        self.face_img = self.face_m.node_tree.nodes["face"]; self.cur_face = None
        def front_y(x, z, off=0.0):
            p = _raycast_front(bvh, x, z); return (p.y if p is not None else -RY) - off
        band_m = flat("limb_ink", INK)
        if hair_style == "mop":
            HS = 1.07
            hh = mesh_obj(f"{name}_hair", _shell(HS, lambda p: _hair_z0(math.atan2(p.x, -p.y)) * RZ, bvh, _HAIR_BUMPS), [hair_m, band_m], coll_name); hh.parent = self.head
            if outline: _hull(hh, OUTLINE * 0.8, shell=True)
            hb_ = mesh_obj(f"{name}_hairline", _edge_band(bvh, lambda th: _hair_z0(th) * RZ * HS, 0.020), band_m, "noline")
            hb_.parent = self.head
            try: hb_.visible_shadow = False
            except Exception: pass
        if hat == "cap":
            hm = soft(f"hat_{name}", hat_col, shade=(0.55, 0.50, 0.70), lo=0.0, hi=1.4, gloss=0.55, gloss_lo=0.40, gloss_hi=0.62)
            CS, CF = 1.05, 0.66
            def zrim(th, CF=CF, CS=CS):
                z = CF * RZ; d = Vector((math.sin(th), -math.cos(th), 0.0))
                for _ in range(3):   # the planar cut z0(y) meets the head surface: fixed point on the rim
                    hit = bvh.ray_cast(Vector((0, 0, z)), d); yy = max(-1.0, min(1.0, (hit[0].y if hit[0] is not None else d.y * RY) / RY))
                    z = (CF + (0.05 - CF) * (yy + 1) / 2) * RZ
                return z * CS
            cz0 = lambda p: (CF + (0.05 - CF) * (max(-1.0, min(1.0, p.y / RY)) + 1) / 2) * RZ
            cbm = _shell(CS, cz0, bvh, (), 64, 40, ring=zrim)
            c = mesh_obj(f"{name}_cap", _copy_bm(cbm), [hm, band_m], coll_name); c.parent = self.head
            if outline: _hull(c, OUTLINE * 0.8, shell=True)
            vm = soft(f"visor_{name}", _mix_hex(hat_col, INK, 0.08), shade=(0.60, 0.52, 0.74), lo=-0.25, hi=1.2, gloss=0.5, gloss_lo=0.40, gloss_hi=0.62)
            b = mesh_obj(f"{name}_brim", _cap_bill(cbm, zrim(0.0) + 0.003), vm, "noline"); b.parent = self.head
            if outline: _hull(b, 0.013, taper=0.3)      # own thin hull: Freestyle strokes on both edges of a thin peak fill it black
            cbm.free()
            bt = mesh_obj(f"{name}_capbtn", bm_sphere(0.016, 16, 10), hm, "noline"); bt.parent = self.head
            bt.location = (0, 0.01, RZ * CS + 0.002)
            if outline: _hull(bt, 0.007, taper=0.2)
            cb_ = mesh_obj(f"{name}_capline", _edge_band(bvh, zrim, 0.022), band_m, "noline"); cb_.parent = self.head
            try: cb_.visible_shadow = False
            except Exception: pass
        if moustache:
            mm_m = soft(f"mo_{name}", hair, shade=(0.55, 0.55, 0.7), lo=0.0, hi=1.3, gloss=0.4, gloss_lo=0.45, gloss_hi=0.7)
            for s in (-1, 1):   # two tapered commas
                mb = bm_sphere(1.0, 20, 12)
                for v in mb.verts:
                    x, y, z = v.co
                    k = 1 - 0.55 * max(0.0, x)                 # taper toward the tip
                    v.co = Vector((x * 0.045, y * 0.018 * k, z * 0.022 * k + 0.012 * x * x))
                mz = -RZ * 0.27; mx_ = s * 0.04 + 0.012
                mo = mesh_obj(f"{name}_mo{s}", mb, mm_m, coll_name); mo.parent = self.head
                mo.location = (mx_, front_y(mx_, mz, 0.006), mz); mo.rotation_euler = (0, 0, 0) if s > 0 else (0, 0, math.pi)
        # limbs: unit cylinders scaled per frame, hands = ink dots, feet = short round-capped strokes
        def unit(nm, mat):
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=1, radius2=1, depth=1)
            o = mesh_obj(nm, bm, mat, "noline"); o.parent = self.root; return o
        self.seg = {}
        for k in ("uarmL", "farmL", "uarmR", "farmR"): self.seg[k] = unit(f"{name}_{k}", arm_m)
        for k in ("thighL", "shinL", "thighR", "shinR"): self.seg[k] = unit(f"{name}_{k}", leg_m)
        self.joint = {}
        for k in ("elbowL", "elbowR", "kneeL", "kneeR"):
            j = mesh_obj(f"{name}_{k}", bm_sphere(LIMB_R, 12, 8), arm_m if "elbow" in k else leg_m, "noline"); j.parent = self.root
            self.joint[k] = j
        self.hand = {}
        for s in "LR":
            h = mesh_obj(f"{name}_hand{s}", bm_sphere(HAND_R, 18, 12), ink_m, "noline"); h.parent = self.root; self.hand[s] = h
        self.foot = {}
        for s, sx in (("L", 1), ("R", -1)):
            fb = bm_sphere(1.0, 18, 10)
            for v in fb.verts:
                x, y, z = v.co; v.co = Vector((x * 0.030, y * 0.052 - 0.022, max(z, -0.35) * 0.024 + 0.006))
            f = mesh_obj(f"{name}_foot{s}", fb, ink_m, "noline"); f.parent = self.root; self.foot[s] = f
            f.rotation_euler = (0, 0, -sx * 0.35)       # toes turned outward
        self.root.scale = (scale,) * 3
        self.props = {}

    # ------------------------------------------------------------ posing
    def set_face(self, expr, blink=0, look=0):
        key = f"{expr}_{int(blink)}_{int(round(look)) + 1}.png"
        if key != self.cur_face:
            self.face_img.image = bpy.data.images.load(os.path.join(FACES, key), check_existing=True); self.cur_face = key

    @staticmethod
    def ik(a, t, l1, l2, pole):
        a, t, pole = Vector(a), Vector(t), Vector(pole)
        d = t - a; L = min(d.length, l1 + l2 - 1e-4); dn = d.normalized() if d.length > 1e-6 else Vector((0, 0, -1))
        t = a + dn * L
        ca = (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L); ca = max(-1, min(1, ca)); sa = math.sqrt(1 - ca * ca)
        side = (pole - a) - dn * (pole - a).dot(dn)
        side = side.normalized() if side.length > 1e-6 else Vector((0, -1, 0))
        e = a + dn * (l1 * ca) + side * (l1 * sa)
        return e, t

    def pose(self, x, y, yaw=0.0, z=0.0, bob=0.0, lean=0.0, head_yaw=0.0, head_tilt=0.0, head_nod=0.0,
             expr="neutral", blink=0, look=0, armL=None, armR=None, legs=None, squash=1.0, poles=None, arm_space="root"):
        """arm targets: hand position in root-local metres (x right, -y front, z up). legs: (footL, footR) local or None."""
        self.root.location = (x, y, z); self.root.rotation_euler = (0, 0, yaw)
        tb = self.torso_base + Vector((0, 0, bob))
        self.torso.location = tb; self.torso.rotation_euler = (lean, 0, 0); self.torso.scale = (1 / math.sqrt(squash), 1 / math.sqrt(squash), squash)
        self.neck.rotation_euler = (head_nod, head_tilt, head_yaw)
        self.set_face(expr, blink, look)
        Mt = self.torso.matrix_basis
        def tl(p): return Mt @ Vector(p)
        for s, sx, tgt in (("L", 1, armL), ("R", -1, armR)):
            sh = tl((0.105 * sx, 0, 0.10))
            if tgt is not None and arm_space == "torso": tgt = tl(Vector(tgt) - Vector((0, 0, TOR_C)))   # rides the torso lean
            hand = Vector(tgt) if tgt is not None else tl((0.175 * sx, 0.0, -0.255))
            if tgt is not None:      # a target inside the (bigger) head is pushed out to its side so the dot hand stays visible
                hc = tl((0, 0, HEAD_C - TOR_C)); d = hand - hc
                q = Vector((d.x / (RX + HAND_R), d.y / (RY + HAND_R), d.z / (RZ + HAND_R)))
                if q.length < 1.0:
                    side = sx if abs(d.x) < 0.02 else math.copysign(1.0, d.x)
                    hz = max(d.z, 0.15 * RZ)
                    hx = (RX + HAND_R) * math.sqrt(max(0.15, 1 - (hz / (RZ + HAND_R)) ** 2))
                    hand = hc + Vector((side * hx, 0.3 * d.y, hz))
            pv = Vector(poles[s]) if poles and s in poles else Vector((0.4 * sx, 0.25, -0.2))
            e, t = self.ik(sh, hand, ARM_L, ARM_L, sh + pv)
            stick(self.seg[f"uarm{s}"], sh, e, LIMB_R); stick(self.seg[f"farm{s}"], e, t, LIMB_R)
            self.joint[f"elbow{s}"].location = e
            self.hand[s].location = t
        fl = legs or ((0.085, 0, 0), (-0.085, 0, 0))
        for s, sx, ft in (("L", 1, fl[0]), ("R", -1, fl[1])):
            hip = tl((0.055 * sx, 0, -TOR_RZ * 0.8))
            ft = Vector(ft); fpos = ft + Vector((0, 0, 0.022))
            k, t = self.ik(hip, fpos, LEG_L, LEG_L, hip + Vector((0.15 * sx, -0.6, -0.2)))
            stick(self.seg[f"thigh{s}"], hip, k, LIMB_R); stick(self.seg[f"shin{s}"], k, t, LIMB_R)
            self.joint[f"knee{s}"].location = k
            self.foot[s].location = ft
        bpy.context.view_layer.update()

    def hand_world(self, s):
        return self.root.matrix_world @ self.hand[s].location
