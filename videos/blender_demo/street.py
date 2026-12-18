# Native Blender demo: a fully modelled 3D street (no three.js export).
# /tmp/claude-0/bpyenv/bin/python street.py <outdir> <frames "a-b"> [scale=1] [samples=24]
import bpy, bmesh, math, random, sys, os
from mathutils import Matrix, Vector, Euler

outdir = sys.argv[1]; fa, fb = map(int, sys.argv[2].split('-'))
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
samples = int(sys.argv[4]) if len(sys.argv) > 4 else 24
os.makedirs(outdir, exist_ok=True)
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
FPS, NF = 30, 150
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, NF

# ---------------- materials ----------------
def rgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]

def principled(name, col, rough=0.6, metal=0.0, coat=0.0, emit=None, es=0.0):
    m = bpy.data.materials.new(name); nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = rgb(col) if isinstance(col, str) else col
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if coat: b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = rgb(emit); b.inputs['Emission Strength'].default_value = es
    return m

def nodes(m):
    nt = m.node_tree; return nt, nt.nodes, nt.links, nt.nodes['Principled BSDF']

def world_uv(nt, ns, ln, mode):
    """2D texture coords from world position. 'wall' -> (X+Y, Z), 'floor' -> (X, Y)."""
    g = ns.new('ShaderNodeNewGeometry'); s = ns.new('ShaderNodeSeparateXYZ'); ln.new(g.outputs['Position'], s.inputs[0])
    c = ns.new('ShaderNodeCombineXYZ')
    if mode == 'wall':
        a = ns.new('ShaderNodeMath'); a.operation = 'ADD'; ln.new(s.outputs[0], a.inputs[0]); ln.new(s.outputs[1], a.inputs[1])
        ln.new(a.outputs[0], c.inputs[0]); ln.new(s.outputs[2], c.inputs[1])
    else:
        ln.new(s.outputs[0], c.inputs[0]); ln.new(s.outputs[1], c.inputs[1])
    return c.outputs[0]

def dirt(nt, ns, ln, col_socket_from, amt=0.25, sc_=0.35):
    """multiply a colour by a soft large-scale noise (weathering)."""
    n = ns.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc_; n.inputs['Detail'].default_value = 6
    r = ns.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (1 - amt, 1 - amt, 1 - amt, 1); r.color_ramp.elements[1].color = (1, 1, 1, 1)
    ln.new(n.outputs['Fac'], r.inputs[0])
    mx = ns.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
    ln.new(col_socket_from, mx.inputs[6]); ln.new(r.outputs[0], mx.inputs[7])
    return mx.outputs[2]

def brick_mat(name, col, mortar='#cfc6b8', bw=0.25, rh=0.085):
    m = principled(name, col, 0.85); nt, ns, ln, b = nodes(m)
    uv = world_uv(nt, ns, ln, 'wall'); t = ns.new('ShaderNodeTexBrick')
    t.offset = 0.5; t.squash = 1
    c = rgb(col); t.inputs['Color1'].default_value = c; t.inputs['Color2'].default_value = [c[0] * 0.78, c[1] * 0.78, c[2] * 0.8, 1]
    t.inputs['Mortar'].default_value = rgb(mortar); t.inputs['Scale'].default_value = 1
    t.inputs['Mortar Size'].default_value = 0.009; t.inputs['Bias'].default_value = 0
    t.inputs['Brick Width'].default_value = bw; t.inputs['Row Height'].default_value = rh
    ln.new(uv, t.inputs['Vector'])
    ln.new(dirt(nt, ns, ln, t.outputs['Color'], 0.22), b.inputs['Base Color'])
    bp = ns.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; bp.invert = True
    ln.new(t.outputs['Fac'], bp.inputs['Height']); ln.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def stucco_mat(name, col):
    m = principled(name, col, 0.8); nt, ns, ln, b = nodes(m)
    cn = ns.new('ShaderNodeRGB'); cn.outputs[0].default_value = rgb(col)
    ln.new(dirt(nt, ns, ln, cn.outputs[0], 0.15), b.inputs['Base Color'])
    n = ns.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 60; n.inputs['Detail'].default_value = 8
    bp = ns.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.08
    ln.new(n.outputs['Fac'], bp.inputs['Height']); ln.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def asphalt_mat():
    m = principled('asphalt', '#4a4a50', 0.9); nt, ns, ln, b = nodes(m)
    n = ns.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 90; n.inputs['Detail'].default_value = 10
    r = ns.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = rgb('#3a3a40'); r.color_ramp.elements[1].color = rgb('#5c5c62')
    ln.new(n.outputs['Fac'], r.inputs[0]); ln.new(dirt(nt, ns, ln, r.outputs[0], 0.18, 0.12), b.inputs['Base Color'])
    bp = ns.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.25
    ln.new(n.outputs['Fac'], bp.inputs['Height']); ln.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def slab_mat():
    m = principled('slab', '#c9c2b6', 0.8); nt, ns, ln, b = nodes(m)
    uv = world_uv(nt, ns, ln, 'floor'); t = ns.new('ShaderNodeTexBrick'); t.offset = 0.0
    t.inputs['Color1'].default_value = rgb('#d2cbbf'); t.inputs['Color2'].default_value = rgb('#bdb5a8')
    t.inputs['Mortar'].default_value = rgb('#8d877d'); t.inputs['Scale'].default_value = 1
    t.inputs['Mortar Size'].default_value = 0.012; t.inputs['Brick Width'].default_value = 1.2; t.inputs['Row Height'].default_value = 1.2
    ln.new(uv, t.inputs['Vector']); ln.new(dirt(nt, ns, ln, t.outputs['Color'], 0.15, 0.5), b.inputs['Base Color'])
    bp = ns.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.3; bp.invert = True
    ln.new(t.outputs['Fac'], bp.inputs['Height']); ln.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def glass_mat():
    """window glass: reflective, with a warm lived-in interior on some windows (per-object random)."""
    m = principled('glass', '#1d2a38', 0.06, coat=0.0); nt, ns, ln, b = nodes(m)
    b.inputs['Specular IOR Level'].default_value = 0.8
    oi = ns.new('ShaderNodeObjectInfo'); r = ns.new('ShaderNodeValToRGB')
    r.color_ramp.interpolation = 'CONSTANT'; r.color_ramp.elements[0].color = (0, 0, 0, 1)
    e = r.color_ramp.elements.new(0.55); e.color = (0.35, 0.35, 0.35, 1); r.color_ramp.elements[1].position = 0.8; r.color_ramp.elements[1].color = (1, 1, 1, 1)
    ln.new(oi.outputs['Random'], r.inputs[0])
    b.inputs['Emission Color'].default_value = rgb('#ffcf8a'); ln.new(r.outputs[0], b.inputs['Emission Strength'])
    # glancing reflection of the sky
    return m

def stripe_mat(name, c1, c2, period=0.45):
    m = principled(name, c1, 0.75); nt, ns, ln, b = nodes(m)
    g = ns.new('ShaderNodeTexCoord'); s = ns.new('ShaderNodeSeparateXYZ'); ln.new(g.outputs['Object'], s.inputs[0])
    mu = ns.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = math.pi / period
    ln.new(s.outputs[1], mu.inputs[0]); si = ns.new('ShaderNodeMath'); si.operation = 'SINE'; ln.new(mu.outputs[0], si.inputs[0])
    gt = ns.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0; ln.new(si.outputs[0], gt.inputs[0])
    mx = ns.new('ShaderNodeMix'); mx.data_type = 'RGBA'; ln.new(gt.outputs[0], mx.inputs['Factor'])
    mx.inputs[6].default_value = rgb(c1); mx.inputs[7].default_value = rgb(c2); ln.new(mx.outputs[2], b.inputs['Base Color'])
    return m

def leaf_mat(name, col):
    m = principled(name, col, 0.7); nt, ns, ln, b = nodes(m)
    n = ns.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3; n.inputs['Detail'].default_value = 4
    r = ns.new('ShaderNodeValToRGB'); c = rgb(col)
    r.color_ramp.elements[0].color = [x * 0.55 for x in c[:3]] + [1]; r.color_ramp.elements[1].color = [min(1, x * 1.35) for x in c[:3]] + [1]
    ln.new(n.outputs['Fac'], r.inputs[0]); ln.new(r.outputs[0], b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value = 0.15
    return m

M = dict(
    asphalt=asphalt_mat(), slab=slab_mat(), curb=principled('curb', '#b5b0a8', 0.85),
    paint=principled('paint', '#f2efe6', 0.6), ypaint=principled('ypaint', '#f0c33c', 0.6),
    glass=glass_mat(), frame=principled('frame', '#f3eee2', 0.45), stone=stucco_mat('stone', '#e6dccb'),
    darkwood=principled('darkwood', '#4a2e1e', 0.55), metal=principled('metal', '#2f4a3a', 0.4, 0.6),
    black=principled('black', '#111114', 0.35), white=principled('white', '#f7f5f0', 0.45),
    lamp=principled('lamp', '#fff1cf', 0.3, emit='#ffd89a', es=1.6), trunk=principled('trunk', '#5c3f2a', 0.9),
    soil=principled('soil', '#3e2c20', 1.0), tankwood=principled('tankwood', '#8a5a36', 0.8),
    yellow=principled('yellow', '#f6c21c', 0.28, coat=0.6), chrome=principled('chrome', '#d8d8d8', 0.15, 1.0),
    tire=principled('tire', '#1b1b1d', 0.8), hl=principled('hl', '#fffbe8', 0.1, emit='#fff4d0', es=3),
    tl=principled('tl', '#c2201c', 0.2, emit='#ff3020', es=1.5), checker=stripe_mat('checker', '#111111', '#f6f2e4', 0.18),
    skin=principled('skin', '#fbfaf6', 0.45), shirt=principled('shirt', '#2e8f8a', 0.6), hat=principled('hat', '#2b3f73', 0.6),
    hydrant=principled('hydrant', '#c8302a', 0.35, coat=0.4), mailbox=principled('mailbox', '#2a59a8', 0.4, coat=0.4),
    cloud=principled('cloud', '#ffffff', 1.0),
)
BRICKS = [brick_mat('b0', '#b5553b'), brick_mat('b1', '#c77a52'), brick_mat('b2', '#9e4a36'), brick_mat('b3', '#d9a27a'), brick_mat('b4', '#a8644a')]
STUCCO = [stucco_mat('s0', '#efe1c2'), stucco_mat('s1', '#d9c7a3'), stucco_mat('s2', '#e8cfae')]
SHOPC = ['#2f6b4f', '#7a2e3b', '#24476e', '#c4862b', '#3d3d3d', '#8a4f2a']
SIGN = {c: principled('sign' + c, c, 0.5, coat=0.3) for c in SHOPC}
AWN = [stripe_mat('aw0', '#c8302a', '#f4eee0'), stripe_mat('aw1', '#2a6a4a', '#f4eee0'), stripe_mat('aw2', '#2a4f8a', '#f4eee0'), stripe_mat('aw3', '#d98a1f', '#f4eee0')]
LEAVES = [leaf_mat('lf0', '#6aa83f'), leaf_mat('lf1', '#5a9a3a'), leaf_mat('lf2', '#7fb548')]

# ---------------- mesh building ----------------
class MB:
    def __init__(s): s.bm = bmesh.new(); s.mats = []
    def mi(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def _tag(s, old, m):
        i = s.mi(m)
        for f in s.bm.faces:
            if f not in old: f.material_index = i
    def box(s, size, loc, m, rot=None):
        old = set(s.bm.faces); mat = Matrix.Translation(loc) @ (Euler(rot).to_matrix().to_4x4() if rot else Matrix()) @ Matrix.Diagonal((*size, 1))
        bmesh.ops.create_cube(s.bm, size=1, matrix=mat); s._tag(old, m); return s
    def cyl(s, r, d, loc, m, seg=20, rot=None, r2=None, smooth=True):
        old = set(s.bm.faces); mat = Matrix.Translation(loc) @ (Euler(rot).to_matrix().to_4x4() if rot else Matrix())
        bmesh.ops.create_cone(s.bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=d, matrix=mat)
        s._tag(old, m)
        if smooth:
            for f in s.bm.faces:
                if f not in old and len(f.verts) == 4: f.smooth = True
        return s
    def sph(s, r, loc, m, sca=(1, 1, 1), seg=24, rot=None):
        old = set(s.bm.faces); mat = Matrix.Translation(loc) @ (Euler(rot).to_matrix().to_4x4() if rot else Matrix()) @ Matrix.Diagonal((*sca, 1))
        bmesh.ops.create_uvsphere(s.bm, u_segments=seg, v_segments=seg // 2, radius=r, matrix=mat); s._tag(old, m)
        for f in s.bm.faces:
            if f not in old: f.smooth = True
        return s
    def mesh(s, name):
        me = bpy.data.meshes.new(name); s.bm.to_mesh(me); s.bm.free()
        for m in s.mats: me.materials.append(m)
        return me

def ob(name, data, loc=(0, 0, 0), rot=(0, 0, 0), parent=None, bevel=0.0, seg=2):
    o = bpy.data.objects.new(name, data); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    if parent: o.parent = parent
    if bevel:
        b = o.modifiers.new('bv', 'BEVEL'); b.width = bevel; b.segments = seg; b.limit_method = 'ANGLE'; b.harden_normals = False
    return o

def empty(name, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    return ob(name, None, loc, rot, parent)

def text(body, size, mat, loc, rot, parent=None, ext=0.025):
    cu = bpy.data.curves.new(body, 'FONT'); cu.body = body; cu.size = size; cu.extrude = ext
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.materials.append(mat)
    try:
        cu.font = bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
    except Exception:
        pass
    return ob('t_' + body, cu, loc, rot, parent)

# facade-facing text: reading along +y, normal +x (building local frame)
FACE = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))).to_euler()

# ---- shared window mesh (facade at x=0, normal +x) ----
def window_mesh(w=1.05, h=1.55):
    s = MB(); t = 0.08; d = 0.12
    s.box((0.03, w - 2 * t, h - 2 * t), (0.015, 0, 0), M['glass'])
    for yy in (-(w - t) / 2, (w - t) / 2): s.box((d, t, h), (d / 2, yy, 0), M['frame'])
    for zz in (-(h - t) / 2, (h - t) / 2): s.box((d, w, t), (d / 2, 0, zz), M['frame'])
    s.box((0.06, 0.05, h - 2 * t), (0.05, 0, 0), M['frame']); s.box((0.06, w - 2 * t, 0.05), (0.05, 0, 0.15), M['frame'])
    s.box((0.2, w + 0.22, 0.08), (0.1, 0, -h / 2 - 0.04), M['stone'])
    s.box((0.12, w + 0.3, 0.18), (0.06, 0, h / 2 + 0.12), M['stone'])
    return s.mesh('window')
WIN = window_mesh()

def tank_mesh():
    s = MB(); s.cyl(1.0, 1.8, (0, 0, 2.1), M['tankwood'], 24)
    s.cyl(1.08, 0.7, (0, 0, 3.35), M['tankwood'], 24, r2=0.05, smooth=False)
    for k in range(3): s.cyl(1.02, 0.06, (0, 0, 1.5 + k * 0.6), M['black'], 24)
    for a in range(4):
        x, y = 0.7 * math.cos(a * math.pi / 2 + 0.78), 0.7 * math.sin(a * math.pi / 2 + 0.78); s.cyl(0.06, 1.2, (x, y, 0.6), M['metal'], 8)
    return s.mesh('tank')
TANK = tank_mesh()

SHOPS = ['BAKERY', 'BOOKS', 'CAFE', 'FLOWERS', 'DELI', 'HATS', 'TOYS', 'MUSIC', 'SHOES', 'DINER']
shop_i = [0]

def building(side, y0, L, floors, depth=12, tank=False, shop=True):
    """side +1 = right side of the street (x=+7), -1 = left (x=-7). Built in a local frame: facade x=0, normal +x."""
    if side > 0: root = empty('bld', (7, y0 + L, 0), (0, 0, math.pi))
    else: root = empty('bld', (-7, y0, 0))
    GF = 3.9; FH = 3.1; H = GF + FH * (floors - 1) + 0.9
    wall = random.choice(BRICKS + BRICKS + STUCCO)
    s = MB(); s.box((depth, L, H), (-depth / 2, L / 2, H / 2), wall)
    s.box((0.28, L + 0.12, 0.28), (0.1, L / 2, GF), M['stone'])                 # belt course
    s.box((0.55, L + 0.3, 0.32), (0.2, L / 2, H - 0.25), M['stone'])           # cornice
    s.box((0.32, L + 0.16, 0.14), (0.1, L / 2, H - 0.5), M['stone'])
    for k in range(int(L / 0.55)):                                              # dentils
        s.box((0.12, 0.18, 0.12), (0.06, 0.3 + k * 0.55, H - 0.65), M['stone'])
    s.box((0.3, 0.45, H - 0.4), (0.1, 0.22, (H - 0.4) / 2), M['stone']); s.box((0.3, 0.45, H - 0.4), (0.1, L - 0.22, (H - 0.4) / 2), M['stone'])  # pilasters
    if shop:
        c = random.choice(SHOPC); sw = min(L - 1.6, 7.5); cy = L / 2
        s.box((0.12, L - 0.9, GF - 0.2), (0.06, cy, (GF - 0.2) / 2), SIGN[c])          # painted shopfront
        s.box((0.05, sw - 1.6, 2.1), (0.14, cy - 0.6, 1.65), M['glass'])               # display window
        for yy in (cy - 0.6 - (sw - 1.6) / 2, cy - 0.6 + (sw - 1.6) / 2):
            s.box((0.16, 0.1, 2.2), (0.16, yy, 1.65), M['frame'])
        s.box((0.18, sw - 1.4, 0.1), (0.17, cy - 0.6, 0.6), M['frame']); s.box((0.18, sw - 1.4, 0.1), (0.17, cy - 0.6, 2.7), M['frame'])
        s.box((0.4, sw - 1.3, 0.55), (0.2, cy - 0.6, 0.3), M['stone'])                # stall riser
        dy = cy + (sw - 1.6) / 2 + 0.25
        s.box((0.1, 1.05, 2.45), (0.1, dy, 1.225), M['darkwood']); s.box((0.03, 0.6, 1.0), (0.16, dy, 1.6), M['glass'])
        s.box((0.18, sw, 0.75), (0.2, cy, GF - 0.48), SIGN[c])                         # sign board
        ob('bmesh', s.mesh('bld'), parent=root, bevel=0.025)
        name = SHOPS[shop_i[0] % len(SHOPS)]; shop_i[0] += 1
        text(name, 0.5, M['frame'], (0.31, cy, GF - 0.5), FACE, root, 0.03)
        # awning: sloped striped canopy with a valance
        a = MB(); aw = sw - 0.6; am = random.choice(AWN)
        bm = a.bm; vs = [bm.verts.new(v) for v in [(0.25, -aw / 2, 0), (0.25, aw / 2, 0), (1.55, aw / 2, -0.75), (1.55, -aw / 2, -0.75)]]
        bm.faces.new(vs); a.mi(am)
        a.box((0.03, aw, 0.28), (1.55, 0, -0.89), am)
        aw_o = ob('awning', a.mesh('awn'), (0, cy, GF - 0.62), parent=root)
        sol = aw_o.modifiers.new('s', 'SOLIDIFY'); sol.thickness = 0.03
    else:
        ob('bmesh', s.mesh('bld'), parent=root, bevel=0.025)
    nc = max(1, int((L - 1.2) / 2.35)); sp = (L - 1.2) / nc
    for f in range(1, floors):
        z = GF + 0.4 + (f - 1) * FH + 0.95 + 0.25
        for i in range(nc): ob('win', WIN, (0.0, 0.6 + (i + 0.5) * sp, z), parent=root)
    if tank: ob('tank', TANK, (-depth * 0.45, L * 0.5, H), parent=root)
    return H

# ---------------- street ----------------
Y0, Y1 = -30, 175
def street():
    s = MB(); s.box((8, Y1 - Y0, 0.2), (0, (Y0 + Y1) / 2, -0.1), M['asphalt']); ob('road', s.mesh('road'))
    for sd in (-1, 1):
        s = MB(); s.box((3, Y1 - Y0, 0.15), (sd * 5.5, (Y0 + Y1) / 2, 0.075), M['slab']); ob('walk', s.mesh('walk'))
        s = MB(); s.box((0.25, Y1 - Y0, 0.18), (sd * 4.12, (Y0 + Y1) / 2, 0.09), M['curb']); ob('curb', s.mesh('curb'), bevel=0.03)
        s = MB(); s.box((40, Y1 - Y0, 0.1), (sd * 27, (Y0 + Y1) / 2, 0.0), M['slab']); ob('lot', s.mesh('lot'))
    s = MB(); y = Y0
    while y < Y1:
        if not (52 < y < 66): s.box((0.14, 2.2, 0.01), (0, y, 0.005), M['ypaint'])
        y += 4.5
    for xx in (-3.85, 3.85): s.box((0.12, Y1 - Y0, 0.01), (xx, (Y0 + Y1) / 2, 0.005), M['paint'])
    for k in range(9):  # crosswalks before and after the cross street
        for yc in (50.5, 67.5): s.box((0.55, 2.6, 0.012), (-3.4 + k * 0.85, yc, 0.006), M['paint'])
    ob('lines', s.mesh('lines'))
    # cross street (gap between blocks)
    s = MB(); s.box((80, 14, 0.2), (0, 59, -0.099), M['asphalt']); ob('xroad', s.mesh('xroad'))

def lamp(x, y, rot):
    s = MB(); s.cyl(0.11, 0.5, (0, 0, 0.25), M['metal'], 16); s.cyl(0.06, 4.2, (0, 0, 2.5), M['metal'], 12)
    s.box((0.07, 0.07, 0.9), (0, 0.4, 4.45), M['metal'], rot=(math.radians(60), 0, 0))
    s.cyl(0.24, 0.45, (0, 0.75, 4.5), M['lamp'], 12, r2=0.16); s.cyl(0.3, 0.12, (0, 0.75, 4.78), M['metal'], 12, r2=0.05)
    ob('lamp', s.mesh('lamp'), (x, y, 0.15), (0, 0, rot))

def tree(x, y, k):
    s = MB(); s.box((1.2, 1.2, 0.04), (0, 0, 0.0), M['soil']); s.box((1.3, 0.1, 0.12), (0, 0.6, 0.02), M['metal']); s.box((1.3, 0.1, 0.12), (0, -0.6, 0.02), M['metal'])
    s.cyl(0.13, 3.2, (0, 0, 1.6), M['trunk'], 10, r2=0.08)
    ob('trunk', s.mesh('tr'), (x, y, 0.15))
    lm = LEAVES[k % 3]
    for j, (dx, dy, dz, r) in enumerate([(0, 0, 3.8, 1.35), (0.6, 0.3, 3.3, 0.95), (-0.55, -0.35, 3.4, 1.0), (0.1, -0.5, 4.5, 0.9), (-0.2, 0.55, 4.3, 0.85)]):
        me = bpy.data.meshes.new('cr'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r); bm.to_mesh(me); bm.free(); me.materials.append(lm)
        for p in me.polygons: p.use_smooth = True
        o = ob('crown', me, (x + dx, y + dy, 0.15 + dz))
        tx = bpy.data.textures.new('cl%d' % k, 'CLOUDS'); tx.noise_scale = 0.45; tx.noise_depth = 3
        d = o.modifiers.new('d', 'DISPLACE'); d.texture = tx; d.strength = 0.45; d.mid_level = 0.5
        o.rotation_euler = (random.random(), random.random(), random.random())

def hydrant(x, y):
    s = MB(); s.cyl(0.17, 0.1, (0, 0, 0.05), M['hydrant']); s.cyl(0.13, 0.55, (0, 0, 0.37), M['hydrant']); s.sph(0.14, (0, 0, 0.66), M['hydrant'], (1, 1, 0.8))
    s.cyl(0.06, 0.38, (0, 0, 0.45), M['hydrant'], 12, rot=(math.pi / 2, 0, 0)); s.cyl(0.04, 0.1, (0, 0, 0.8), M['hydrant'], 8)
    ob('hyd', s.mesh('hyd'), (x, y, 0.15))

def mailbox(x, y):
    s = MB(); s.box((0.5, 0.55, 0.7), (0, 0, 0.75), M['mailbox']); s.cyl(0.275, 0.5, (0, 0, 1.1), M['mailbox'], 20, rot=(0, math.pi / 2, 0))
    for dx in (-0.2, 0.2):
        for dy in (-0.22, 0.22): s.box((0.05, 0.05, 0.4), (dx, dy, 0.2), M['metal'])
    ob('mail', s.mesh('mail'), (x, y, 0.15), bevel=0.02)

def bench(x, y, rot):
    s = MB()
    for k in range(3): s.box((1.8, 0.12, 0.05), (0, -0.15 + k * 0.15, 0.45), M['darkwood'])
    for k in range(2): s.box((1.8, 0.05, 0.12), (0, 0.24, 0.62 + k * 0.17), M['darkwood'])
    for dx in (-0.75, 0.75): s.box((0.06, 0.5, 0.45), (dx, 0, 0.225), M['metal']); s.box((0.06, 0.05, 0.45), (dx, 0.26, 0.65), M['metal'])
    ob('bench', s.mesh('bench'), (x, y, 0.15), (0, 0, rot), bevel=0.012)

def planter(x, y, k):
    s = MB(); s.cyl(0.38, 0.55, (0, 0, 0.275), M['stone'], 20, r2=0.3); s.cyl(0.33, 0.06, (0, 0, 0.53), M['soil'])
    ob('pot', s.mesh('pot'), (x, y, 0.15))
    me = bpy.data.meshes.new('bush'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=0.42); bm.to_mesh(me); bm.free(); me.materials.append(LEAVES[k % 3])
    for p in me.polygons: p.use_smooth = True
    o = ob('bush', me, (x, y, 0.95)); tx = bpy.data.textures.new('bs', 'CLOUDS'); tx.noise_scale = 0.2
    d = o.modifiers.new('d', 'DISPLACE'); d.texture = tx; d.strength = 0.18

def trashcan(x, y):
    s = MB(); s.cyl(0.28, 0.85, (0, 0, 0.425), M['metal'], 20); s.cyl(0.31, 0.06, (0, 0, 0.88), M['metal'], 20)
    for k in range(3): s.cyl(0.29, 0.04, (0, 0, 0.2 + k * 0.25), M['black'], 20)
    ob('can', s.mesh('can'), (x, y, 0.15))

def cloud(x, y, z, sz):
    s = MB()
    for dx, dz, r in [(0, 0, 1), (1.1, -0.2, 0.75), (-1.1, -0.25, 0.7), (0.5, 0.45, 0.7), (-0.5, 0.35, 0.65), (1.8, -0.4, 0.5), (-1.8, -0.45, 0.45)]:
        s.sph(r * sz, (dx * sz, 0, dz * sz), M['cloud'], (1, 0.6, 0.85), 20)
    ob('cloud', s.mesh('cloud'), (x, y, z))

# ---- populate ----
street()
for sd in (-1, 1):
    y = -26
    while y < 150:
        if 51 < y + 2 and y < 67: y = 67; continue
        L = random.choice([9, 10, 11, 12, 13, 14]); L = min(L, 51 - y) if y < 51 else L
        if L < 6: y = 67; continue
        building(sd, y, L - 0.3, random.choice([3, 4, 4, 5, 5, 6]), tank=random.random() < 0.35)
        y += L
# terminating vista + cross-street blocks
building(1, 150, 20, 7, shop=True); building(-1, 150, 20, 6, shop=True)
end = empty('end', (-12, 176, 0), (0, 0, -math.pi / 2))
s = MB(); s.box((10, 24, 26), (-5, 12, 13), BRICKS[3]); ob('endb', s.mesh('endb'), parent=end, bevel=0.03)
for f in range(1, 8):
    for i in range(9): ob('win', WIN, (0.0, 1.4 + i * 2.6, 1.5 + f * 3.1), parent=end)
for sd in (-1, 1):
    for i, y in enumerate(range(-22, 150, 11)):
        if 48 < y < 70 or (sd > 0 and -4 < y + 4 < 13): continue
        tree(sd * 4.85, y + 4, i + (sd > 0))
    for y in range(-20, 150, 22):
        if 48 < y < 70 or (sd > 0 and -4 < y < 13): continue
        lamp(sd * 4.55, y, -math.pi / 2 * sd)
tree(4.85, 14.5, 2); lamp(4.55, -3.2, -math.pi / 2); hydrant(4.7, 1.0); mailbox(6.4, -1.5); bench(6.5, 14, math.pi / 2); trashcan(4.75, 9.2); planter(6.6, 6.0, 0); planter(6.55, 20.5, 2)
hydrant(-4.75, 16); bench(-6.5, 8, -math.pi / 2); trashcan(-4.75, 24); planter(-6.55, 3, 1); mailbox(-6.4, 28)
for x, y, z, s_ in [(-30, 230, 48, 5), (25, 260, 60, 6.5), (-6, 300, 70, 7), (40, 200, 40, 4), (-55, 260, 55, 5.5)]: cloud(x, y, z, s_)

# ---------------- taxi ----------------
def taxi():
    root = empty('taxi')
    s = MB(); s.box((1.85, 4.3, 0.62), (0, 0, 0.62), M['yellow']); s.box((1.62, 2.2, 0.62), (0, 0.25, 1.22), M['yellow'])
    s.box((1.66, 1.9, 0.5), (0, 0.25, 1.2), M['glass'])
    s.box((1.87, 3.9, 0.12), (0, 0, 0.78), M['checker'])
    s.box((0.7, 0.32, 0.28), (0, 0.25, 1.66), M['white'])
    s.box((1.9, 0.18, 0.16), (0, -2.18, 0.42), M['chrome']); s.box((1.9, 0.18, 0.16), (0, 2.18, 0.42), M['chrome'])
    s.box((1.0, 0.04, 0.22), (0, -2.16, 0.66), M['chrome'])
    for xx in (-0.65, 0.65): s.sph(0.13, (xx, -2.14, 0.7), M['hl'], (1, 0.5, 1), 16); s.box((0.3, 0.05, 0.14), (xx, 2.16, 0.72), M['tl'])
    ob('tbody', s.mesh('tbody'), parent=root, bevel=0.1, seg=3)
    text('TAXI', 0.17, M['black'], (0, 0.075, 1.68), (math.pi / 2, 0, math.pi), root, 0.01).location = (0, 0.25 - 0.165, 1.66)
    wheels = []
    for xx in (-0.86, 0.86):
        for yy in (-1.35, 1.4):
            w = MB(); w.cyl(0.37, 0.26, (0, 0, 0), M['tire'], 28, rot=(0, math.pi / 2, 0)); w.cyl(0.2, 0.28, (0, 0, 0), M['chrome'], 20, rot=(0, math.pi / 2, 0))
            w.box((0.3, 0.06, 0.32), (0, 0, 0), M['chrome'])
            wheels.append(ob('wheel', w.mesh('wh'), (xx, yy, 0.37), parent=root, bevel=0.03))
    return root, wheels
TX, TW = taxi()

# ---------------- stickman ----------------
def stickman():
    root = empty('man'); body = empty('body', (0, 0, 0), parent=root)
    s = MB(); s.sph(0.33, (0, 0, 1.62), M['skin'], (1, 1, 0.97), 32)
    s.sph(0.045, (-0.11, -0.3, 1.66), M['black'], (1, 0.5, 1.2), 12); s.sph(0.045, (0.11, -0.3, 1.66), M['black'], (1, 0.5, 1.2), 12)
    s.cyl(0.36, 0.04, (0, 0, 1.86), M['hat'], 28, rot=(0.0, 0, 0)); s.sph(0.29, (0, 0.0, 1.86), M['hat'], (1, 1, 0.6), 24)
    s.box((0.3, 0.2, 0.03), (0, -0.33, 1.865), M['hat'])
    s.sph(0.16, (0, 0, 1.0), M['shirt'], (1, 0.85, 1.9), 24)
    s.cyl(0.03, 0.16, (0, 0, 1.33), M['black'], 10)
    ob('torso', s.mesh('torso'), parent=body)
    mouth = bpy.data.curves.new('mouth', 'CURVE'); mouth.dimensions = '3D'; mouth.bevel_depth = 0.014; mouth.materials.append(M['black'])
    sp = mouth.splines.new('POLY'); sp.points.add(6)
    for k in range(7):
        a = math.radians(-50 + k * 100 / 6); sp.points[k].co = (0.14 * math.sin(a), -0.322 + 0.03 * (1 - math.cos(a)) * 0, 1.53 - 0.06 * math.cos(a) + 0.06, 1)
    ob('mouth', mouth, parent=body)
    limbs = {}
    for nm, x, z, ln_ in [('legL', -0.09, 0.7, 0.66), ('legR', 0.09, 0.7, 0.66), ('armL', -0.17, 1.22, 0.55), ('armR', 0.17, 1.22, 0.55)]:
        p = empty(nm, (x, 0, z), parent=body); m = MB(); m.cyl(0.032, ln_, (0, 0, -ln_ / 2), M['black'], 10)
        if nm.startswith('leg'): m.sph(0.07, (0, -0.06, -ln_), M['black'], (0.9, 1.6, 0.6), 14)
        else: m.sph(0.05, (0, 0, -ln_), M['black'], (1, 1, 1), 12)
        ob(nm + 'm', m.mesh(nm), parent=p); limbs[nm] = p
        if nm.startswith('arm'): p.rotation_euler.y = 0.18 * (1 if x > 0 else -1)
    return root, body, limbs
MAN, MBODY, LIMBS = stickman()

# ---------------- light, world, camera ----------------
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; wn = w.node_tree
bg = wn.nodes['Background']; sky = wn.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'
sky.sun_disc = False; sky.sun_elevation = math.radians(40); sky.sun_rotation = math.radians(250); sky.altitude = 200
wn.links.new(sky.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0.17
sun_d = bpy.data.lights.new('sun', 'SUN'); sun_d.energy = 6.0; sun_d.angle = math.radians(2.5); sun_d.color = (1.0, 0.86, 0.68)
sun = ob('sun', sun_d); D = Vector((0.38, 0.72, -0.58)).normalized(); sun.rotation_euler = D.to_track_quat('-Z', 'Y').to_euler()

cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 30; cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36
cam = ob('cam', cam_d); sc.camera = cam
tgt = empty('tgt'); tc = cam.constraints.new('TRACK_TO'); tc.target = tgt; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 1.8; cam_d.dof.focus_object = MBODY

def ease(t): return t * t * (3 - 2 * t)
def lerp(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
C0, C1 = (2.9, -5.5, 1.1), (3.5, -1.2, 1.75)
T0, T1 = (5.2, 12.0, 2.9), (5.6, 8.0, 1.9)

def pose(f):
    t = (f - 1) / (NF - 1); e = ease(t)
    cam.location = lerp(C0, C1, e); tgt.location = lerp(T0, T1, e)
    # stickman walks toward camera along the right sidewalk
    y = 10.2 - 1.25 * (f - 1) / FPS; ph = (f - 1) / FPS * 2 * math.pi * 0.95
    MAN.location = (5.05, y, 0.15); MBODY.location.z = 0.03 * abs(math.cos(ph))
    MBODY.rotation_euler.z = 0.06 * math.sin(ph)
    LIMBS['legL'].rotation_euler.x = 0.5 * math.sin(ph); LIMBS['legR'].rotation_euler.x = -0.5 * math.sin(ph)
    LIMBS['armL'].rotation_euler.x = -0.45 * math.sin(ph); LIMBS['armR'].rotation_euler.x = 0.45 * math.sin(ph)
    # taxi coming down the far lane
    ty = 70 - 13.0 * (f - 1) / FPS
    TX.location = (-2.0, ty, 0.0)
    for wh in TW: wh.rotation_euler.x = -(70 - ty) / 0.37

# ---------------- render ----------------
r = sc.render; r.engine = 'CYCLES'; sc.cycles.device = 'CPU'
r.resolution_x, r.resolution_y = int(1080 * scale), int(1920 * scale); r.resolution_percentage = 100
sc.cycles.samples = samples; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.03
sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 2; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
r.use_persistent_data = True
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'; sc.view_settings.exposure = 0.1
r.image_settings.file_format = 'PNG'; r.film_transparent = False
frames = range(fa, fb + 1)
for f in frames:
    p = os.path.join(outdir, 'f%05d.png' % f)
    if os.path.exists(p): continue
    sc.frame_set(f); pose(f); bpy.context.view_layer.update()
    r.filepath = p; bpy.ops.render.render(write_still=True); print('frame', f, flush=True)
