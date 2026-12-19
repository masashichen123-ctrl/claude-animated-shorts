# Shared Blender building blocks (materials, mesh builder, modern-street set). Import after a factory reset.
import bpy, bmesh, math, random
from mathutils import Matrix, Vector, Euler
sc = bpy.context.scene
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
SHOPC_ALL = SHOPC + ['#1d3b6e']
SIGN = {c: principled('sign' + c, c, 0.5, coat=0.3) for c in SHOPC_ALL}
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

def building(side, y0, L, floors, depth=12, tank=False, shop=True, name=None, color=None, info=None):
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
        c = color or random.choice(SHOPC); sw = min(L - 1.6, 7.5); cy = L / 2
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
        name = name or SHOPS[shop_i[0] % len(SHOPS)]; shop_i[0] += 1
        if info is not None: info.update(root=root, door=dy, cy=cy, sw=sw, GF=GF)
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
