# Medieval town street (timber-framed houses, cobbles) and the barber-surgeon's room.
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, Euler
from blib import MB, ob, empty, principled, nodes, world_uv, dirt, stucco_mat, leaf_mat, text, rgb, M, LEAVES, cloud
from rig import WOOD, BRASS, STEEL

FACE = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))).to_euler()   # text on a facade: reads along +y, normal +x

def cobble_mat():
    m = principled('cobble', '#8d8478', 0.85); nt, ns, ln, b = nodes(m)
    uv = world_uv(nt, ns, ln, 'floor'); v = ns.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 5.5
    ln.new(uv, v.inputs['Vector'])
    v2 = ns.new('ShaderNodeTexVoronoi'); v2.inputs['Scale'].default_value = 5.5; ln.new(uv, v2.inputs['Vector'])
    r = ns.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = rgb('#9a8f80'); r.color_ramp.elements[1].color = rgb('#cfc3b0')
    ln.new(v2.outputs['Color'], r.inputs[0])
    g = ns.new('ShaderNodeValToRGB'); g.color_ramp.elements[0].color = rgb('#5a5048'); g.color_ramp.elements[1].position = 0.05; g.color_ramp.elements[1].color = (1, 1, 1, 1)
    ln.new(v.outputs['Distance'], g.inputs[0])
    mx = ns.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
    ln.new(r.outputs[0], mx.inputs[6]); ln.new(g.outputs[0], mx.inputs[7]); ln.new(dirt(nt, ns, ln, mx.outputs[2], 0.2, 0.25), b.inputs['Base Color'])
    cl = ns.new('ShaderNodeMath'); cl.operation = 'MINIMUM'; cl.inputs[1].default_value = 0.09; ln.new(v.outputs['Distance'], cl.inputs[0])
    bp = ns.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.6; bp.inputs['Distance'].default_value = 0.4
    ln.new(cl.outputs[0], bp.inputs['Height']); ln.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def tiles_mat(name, col):
    m = principled(name, col, 0.8); nt, ns, ln, b = nodes(m)
    tc = ns.new('ShaderNodeTexCoord'); t = ns.new('ShaderNodeTexBrick'); t.offset = 0.5
    c = rgb(col); t.inputs['Color1'].default_value = c; t.inputs['Color2'].default_value = [c[0] * 0.75, c[1] * 0.72, c[2] * 0.72, 1]
    t.inputs['Mortar'].default_value = [c[0] * 0.35, c[1] * 0.3, c[2] * 0.3, 1]; t.inputs['Scale'].default_value = 1
    t.inputs['Mortar Size'].default_value = 0.012; t.inputs['Brick Width'].default_value = 0.28; t.inputs['Row Height'].default_value = 0.16
    ln.new(tc.outputs['UV'], t.inputs['Vector'])
    ln.new(dirt(nt, ns, ln, t.outputs['Color'], 0.25, 0.6), b.inputs['Base Color'])
    bp = ns.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5; bp.invert = True
    ln.new(t.outputs['Fac'], bp.inputs['Height']); ln.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def planks_mat(name, col, w=0.16, vertical=True):
    m = principled(name, col, 0.7); nt, ns, ln, b = nodes(m)
    tc = ns.new('ShaderNodeTexCoord'); t = ns.new('ShaderNodeTexBrick'); t.offset = 0.0
    c = rgb(col); t.inputs['Color1'].default_value = c; t.inputs['Color2'].default_value = [c[0] * 0.8, c[1] * 0.8, c[2] * 0.8, 1]
    t.inputs['Mortar'].default_value = [c[0] * 0.3, c[1] * 0.3, c[2] * 0.3, 1]; t.inputs['Scale'].default_value = 1
    t.inputs['Mortar Size'].default_value = 0.006; t.inputs['Brick Width'].default_value = w if not vertical else 50; t.inputs['Row Height'].default_value = 50 if not vertical else w
    sx = ns.new('ShaderNodeSeparateXYZ'); cb = ns.new('ShaderNodeCombineXYZ'); ln.new(tc.outputs['Object'], sx.inputs[0])
    if vertical:  # boards run up: use (z, x+y)
        ad = ns.new('ShaderNodeMath'); ad.operation = 'ADD'; ln.new(sx.outputs[0], ad.inputs[0]); ln.new(sx.outputs[1], ad.inputs[1])
        ln.new(sx.outputs[2], cb.inputs[0]); ln.new(ad.outputs[0], cb.inputs[1])
    else:
        ad = ns.new('ShaderNodeMath'); ad.operation = 'ADD'; ln.new(sx.outputs[0], ad.inputs[0]); ln.new(sx.outputs[1], ad.inputs[1])
        ln.new(ad.outputs[0], cb.inputs[0]); ln.new(sx.outputs[2], cb.inputs[1])
    ln.new(cb.outputs[0], t.inputs['Vector'])
    n = ns.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.5; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = 0.6
    mp = ns.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 14) if vertical else (14, 1, 1); ln.new(tc.outputs['Object'], mp.inputs[0]); ln.new(mp.outputs[0], n.inputs['Vector'])
    gr = ns.new('ShaderNodeValToRGB'); gr.color_ramp.elements[0].color = (0.72, 0.72, 0.72, 1); gr.color_ramp.elements[1].color = (1, 1, 1, 1); ln.new(n.outputs['Fac'], gr.inputs[0])
    mx = ns.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
    ln.new(t.outputs['Color'], mx.inputs[6]); ln.new(gr.outputs[0], mx.inputs[7]); ln.new(mx.outputs[2], b.inputs['Base Color'])
    bp = ns.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; bp.invert = True
    ln.new(t.outputs['Fac'], bp.inputs['Height']); ln.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def flags_mat():  # big stone floor slabs
    m = principled('flags', '#a89c8a', 0.8); nt, ns, ln, b = nodes(m)
    uv = world_uv(nt, ns, ln, 'floor'); t = ns.new('ShaderNodeTexBrick'); t.offset = 0.5
    t.inputs['Color1'].default_value = rgb('#b1a593'); t.inputs['Color2'].default_value = rgb('#958a79')
    t.inputs['Mortar'].default_value = rgb('#5c544a'); t.inputs['Scale'].default_value = 1
    t.inputs['Mortar Size'].default_value = 0.015; t.inputs['Brick Width'].default_value = 0.9; t.inputs['Row Height'].default_value = 0.6
    ln.new(uv, t.inputs['Vector']); ln.new(dirt(nt, ns, ln, t.outputs['Color'], 0.25, 0.8), b.inputs['Base Color'])
    bp = ns.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.4; bp.invert = True
    ln.new(t.outputs['Fac'], bp.inputs['Height']); ln.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

MM = dict(
    cobble=cobble_mat(), roof=tiles_mat('roof', '#9a4a32'), roof2=tiles_mat('roof2', '#7d5a44'), roof3=tiles_mat('roof3', '#8c3f30'),
    beam=principled('beam', '#4a3020', 0.75), door=planks_mat('door', '#6b4228'), floor=planks_mat('floorb', '#7a5236', 0.22, False),
    flags=flags_mat(), shutter=planks_mat('shutter', '#3f6a55', 0.12), shutter2=planks_mat('shutter2', '#8a3a2a', 0.12),
    plaster=[stucco_mat('pl0', '#efe6d2'), stucco_mat('pl1', '#e9d9b8'), stucco_mat('pl2', '#f2e8d8'), stucco_mat('pl3', '#e4cfae')],
    stonewall=stucco_mat('stonewall', '#b9ae9c'), lead=principled('lead', '#2a3340', 0.15), iron=principled('iron', '#2a2a2c', 0.5, 0.7),
    candle=principled('candle', '#f4ecd6', 0.5), flame=principled('flame', '#ffb347', 0.5, emit='#ffb347', es=12),
    jar=[principled('jar0', '#3c6e8f', 0.15), principled('jar1', '#7a8f3c', 0.15), principled('jar2', '#8f4a3c', 0.15), principled('jar3', '#c9b48a', 0.4)],
    cloth=principled('cloth', '#f4f0e6', 0.9), redcloth=principled('redcloth', '#c42a24', 0.85), hay=principled('hay', '#d8b45a', 0.95),
    sign=planks_mat('signb', '#7a4a2a', 0.14, False), gold=principled('goldpaint', '#e8c35a', 0.4, 0.3),
    leadglass=principled('leadglass', '#2c3f4f', 0.08, emit='#ffcf8a', es=0.25),
)

def prism(s, w, d, h, base_z, m, cx=0.0, cy=0.0, ridge_axis='y', over=0.35):
    """gable roof: footprint w (x) by d (y), ridge along ridge_axis, overhang on all sides."""
    bm = s.bm; old = set(bm.faces)
    W, D = w / 2 + over, d / 2 + over
    if ridge_axis == 'y':
        P = [(-W, -D, 0), (W, -D, 0), (W, D, 0), (-W, D, 0), (0, -D, h), (0, D, h)]
        F = [(0, 1, 4), (3, 5, 2), (0, 4, 5, 3), (1, 2, 5, 4), (0, 3, 2, 1)]
    else:
        P = [(-W, -D, 0), (W, -D, 0), (W, D, 0), (-W, D, 0), (-W, 0, h), (W, 0, h)]
        F = [(0, 4, 3), (1, 2, 5), (0, 1, 5, 4), (3, 4, 5, 2), (0, 3, 2, 1)]
    vs = [bm.verts.new((cx + x, cy + y, base_z + z)) for x, y, z in P]
    for f in F: bm.faces.new([vs[i] for i in f])
    s._tag(old, m)
    # uv for tile texture: project slopes
    uvl = bm.loops.layers.uv.verify()
    for f in bm.faces:
        if f in old: continue
        for l in f.loops:
            co = l.vert.co
            l[uvl].uv = ((co.y if ridge_axis == 'y' else co.x) * 1.0, (co.z + abs(co.x if ridge_axis == 'y' else co.y)) * 1.0)

def tudor(X, y0, L, floors=2, side=1, roof_kind='front', seed=0, shop=None):
    """facade at x = X; side +1 means the house is on the +x side of the street (facade normal -x).
    built in local frame: facade x=0, normal +x, length along +y."""
    rnd = random.Random(seed)
    if side > 0: root = empty('tud', (X, y0 + L, 0), (0, 0, math.pi))
    else: root = empty('tud', (X, y0, 0))
    D = 8.0; GH = 3.0; FH = 2.7; J = 0.45
    pl = rnd.choice(MM['plaster']); s = MB()
    # ground floor (stone plinth + plaster)
    s.box((D, L, GH), (-D / 2, L / 2, GH / 2), MM['stonewall'] if rnd.random() < 0.5 else pl)
    tops = GH
    for k in range(1, floors):
        off = J * k
        s.box((D, L, FH), (-D / 2 + off, L / 2, tops + FH / 2), pl)
        s.box((0.26, L + 0.1, 0.22), (off - 0.05, L / 2, tops + 0.05), MM['beam'])      # jetty bressumer
        for jy in [0.2 + i * (L - 0.4) / max(1, int(L / 1.1)) for i in range(int(L / 1.1) + 1)]:  # joist ends
            s.box((J + 0.05, 0.14, 0.14), (off - J / 2, jy, tops - 0.1), MM['beam'])
        # timber frame
        n = max(2, int(L / 0.95)); dy = L / n
        for i in range(n + 1): s.box((0.1, 0.16, FH), (off + 0.04, i * dy, tops + FH / 2), MM['beam'])
        s.box((0.1, L, 0.14), (off + 0.04, L / 2, tops + FH * 0.48), MM['beam'])
        s.box((0.1, L, 0.16), (off + 0.04, L / 2, tops + FH - 0.08), MM['beam'])
        for i in range(n):
            if (i + k) % 3 == 0:
                ln_ = math.hypot(dy, FH * 0.48); ang = math.atan2(FH * 0.48, dy)
                s.box((0.09, ln_, 0.12), (off + 0.04, i * dy + dy / 2, tops + FH * 0.24), MM['beam'], rot=(ang if i % 2 else -ang, 0, 0))
        # windows: leaded casements with shutters
        for i in range(n):
            if i % 2 == 1 or n <= 2:
                cy = i * dy + dy / 2; zc = tops + FH * 0.72
                s.box((0.06, dy * 0.62, 0.62), (off + 0.03, cy, zc), MM['leadglass'])
                s.box((0.08, 0.05, 0.66), (off + 0.07, cy, zc), MM['beam']); s.box((0.08, dy * 0.66, 0.05), (off + 0.07, cy, zc), MM['beam'])
                s.box((0.14, dy * 0.75, 0.07), (off + 0.08, cy, zc - 0.36), MM['beam'])
                if rnd.random() < 0.6:  # open shutters
                    sh = rnd.choice([MM['shutter'], MM['shutter2']])
                    for sg in (-1, 1): s.box((0.04, dy * 0.32, 0.7), (off + 0.12, cy + sg * dy * 0.5, zc), sh)
                if rnd.random() < 0.5:  # flower box
                    s.box((0.28, dy * 0.6, 0.18), (off + 0.2, cy, zc - 0.48), WOOD)
                    for fx in range(3): s.sph(0.11, (off + 0.25, cy - dy * 0.2 + fx * dy * 0.2, zc - 0.33), LEAVES[fx % 3], (1, 1, 0.8), 12)
        tops += FH
    # ground floor timber + door + window
    s.box((0.12, 0.2, GH), (0.06, 0.1, GH / 2), MM['beam']); s.box((0.12, 0.2, GH), (0.06, L - 0.1, GH / 2), MM['beam'])
    dy0 = L * 0.3 if shop is None else L * 0.62
    s.box((0.12, 1.1, 2.15), (0.06, dy0, 1.075), MM['door']); s.box((0.16, 1.35, 0.16), (0.08, dy0, 2.22), MM['beam'])
    s.cyl(0.035, 0.04, (0.14, dy0 + 0.35, 1.05), MM['iron'], 10, rot=(0, math.pi / 2, 0))
    wy = L * 0.68 if shop is None else L * 0.24
    s.box((0.06, 1.4, 1.0), (0.03, wy, 1.55), MM['leadglass']); s.box((0.12, 1.6, 0.12), (0.06, wy, 2.1), MM['beam']); s.box((0.2, 1.6, 0.1), (0.1, wy, 1.0), MM['beam'])
    s.box((0.08, 0.06, 1.0), (0.06, wy, 1.55), MM['beam'])
    # roof
    rm = rnd.choice([MM['roof'], MM['roof2'], MM['roof3']]); RH = rnd.choice([2.6, 3.0, 3.4])
    off = J * (floors - 1)
    if roof_kind == 'front':   # gable faces the street
        prism(s, D, L, RH, tops, rm, cx=off - D / 2, cy=L / 2, ridge_axis='x', over=0.3)
        s.box((0.1, 0.14, RH * 0.9), (off + 0.05, L / 2, tops + RH * 0.45), MM['beam'])   # king post in the gable
        s.box((0.1, L * 0.9, 0.12), (off + 0.05, L / 2, tops + 0.5), MM['beam'])
    else:
        prism(s, D, L, RH, tops, rm, cx=off - D / 2, cy=L / 2, ridge_axis='y', over=0.35)
    s.box((0.7, 0.7, RH + 1.2), (-D * 0.55, L * (0.25 + 0.5 * rnd.random()), tops + (RH + 1.2) / 2), MM['stonewall'])
    o = ob('tudor', s.mesh('tudor'), parent=root, bevel=0.018)
    return root

def barrel(x, y, rot=0.0, sc_=1.0):
    s = MB(); s.cyl(0.32 * sc_, 0.9 * sc_, (0, 0, 0.45 * sc_), WOOD, 20)
    for z in (0.12, 0.45, 0.78): s.cyl(0.335 * sc_, 0.05 * sc_, (0, 0, z * sc_), MM['iron'], 20)
    ob('barrel', s.mesh('barrel'), (x, y, 0), (0, 0, rot))

def crate(x, y, z=0.0, rot=0.0, w=0.6):
    s = MB(); s.box((w, w, w), (0, 0, w / 2), MM['sign'])
    for a in (-1, 1): s.box((w + 0.02, 0.06, 0.06), (0, a * (w / 2 - 0.03), w / 2), MM['beam']); s.box((0.06, w + 0.02, 0.06), (a * (w / 2 - 0.03), 0, w - 0.04), MM['beam'])
    ob('crate', s.mesh('crate'), (x, y, z), (0, 0, rot), bevel=0.01)

def cart(x, y, rot=0.0):
    root = empty('cart', (x, y, 0), (0, 0, rot)); s = MB()
    s.box((1.3, 2.2, 0.08), (0, 0, 0.75), MM['sign'])
    for sg in (-1, 1): s.box((0.06, 2.2, 0.35), (sg * 0.65, 0, 0.95), MM['sign']); s.box((0.07, 1.8, 0.07), (sg * 0.35, 1.9, 0.7), WOOD)
    s.box((1.3, 0.06, 0.35), (0, -1.1, 0.95), MM['sign'])
    for sg in (-1, 1):
        s.cyl(0.55, 0.08, (sg * 0.72, -0.2, 0.55), WOOD, 24, rot=(0, math.pi / 2, 0)); s.cyl(0.12, 0.14, (sg * 0.72, -0.2, 0.55), MM['iron'], 12, rot=(0, math.pi / 2, 0))
    s.sph(0.45, (0, -0.3, 0.95), MM['hay'], (1.2, 1.4, 0.6), 16)
    ob('cart', s.mesh('cart'), parent=root, bevel=0.012)

def lantern(x, y, z, rot):
    s = MB(); s.box((0.5, 0.04, 0.04), (0.25, 0, 0), MM['iron']); s.box((0.2, 0.2, 0.28), (0.5, 0, -0.2), MM['iron'])
    s.box((0.16, 0.16, 0.22), (0.5, 0, -0.2), MM['flame']); s.cyl(0.14, 0.12, (0.5, 0, -0.01), MM['iron'], 4, r2=0.02, smooth=False)
    ob('lantern', s.mesh('lantern'), (x, y, z), (0, 0, rot))

def hanging_sign(root_parent, y, z, label, icon='bowl'):
    """iron bracket from the facade (local frame) with a swinging board."""
    s = MB(); s.box((1.1, 0.05, 0.05), (0.55, y, z), MM['iron']); s.box((0.05, 0.05, 0.5), (0.1, y, z - 0.25), MM['iron'], rot=(0, -0.8, 0))
    ob('bracket', s.mesh('br'), parent=root_parent)
    piv = empty('signpiv', (0.75, y, z), parent=root_parent)
    b = MB(); b.box((0.85, 0.06, 0.6), (0, 0, -0.42), MM['sign']); b.box((0.02, 0.02, 0.12), (-0.3, 0, -0.06), MM['iron']); b.box((0.02, 0.02, 0.12), (0.3, 0, -0.06), MM['iron'])
    ob('board', b.mesh('board'), parent=piv, bevel=0.015)
    if icon == 'bowl':  # painted basin on both faces
        for sg in (-1, 1): ob('icon', bpy.data.meshes.get('bowlicon') or _bowlicon(), (0, sg * 0.035, -0.45), (0, 0, 0 if sg < 0 else math.pi), parent=piv)
    if label:
        for sg in (-1, 1):
            t = text(label, 0.11, MM['gold'], (0, sg * 0.04, -0.66), (math.pi / 2, 0, 0 if sg < 0 else math.pi), piv, 0.008)
    return piv

def _bowlicon():
    s = MB(); s.sph(0.17, (0, 0, 0), MM['gold'], (1, 0.1, 0.55), 20); s.box((0.3, 0.02, 0.03), (0, 0, 0.09), MM['gold'])
    return s.mesh('bowlicon')

def build_street(X0):
    """street along +y centred on x = X0. returns dict of handles."""
    H = {}
    s = MB(); s.box((9.0, 90, 0.2), (X0, 20, -0.1), MM['cobble']); ob('cobbles', s.mesh('cobbles'))
    s = MB(); s.box((0.35, 90, 0.03), (X0, 20, 0.0), MM['beam']); ob('gutter', s.mesh('gutter'))
    y = -22; i = 0
    while y < 62:
        L = [5.5, 6.5, 7.0, 6.0, 5.0][i % 5]
        if not (-1 < y < 7):
            tudor(X0 + 4.5, y, L, 2 + (i % 2) + (1 if i % 4 == 3 else 0), 1, 'front' if i % 3 else 'side', seed=100 + i)
        y += L; i += 1
    y = -20; i = 0
    while y < 62:
        L = [6.0, 5.0, 7.0, 6.5, 5.5][i % 5]
        tudor(X0 - 4.5, y, L, 2 + ((i + 1) % 2) + (1 if i % 4 == 1 else 0), -1, 'side' if i % 3 else 'front', seed=200 + i)
        y += L; i += 1
    # the barber-surgeon's house (right side, y 0..7)
    H['shop'] = tudor(X0 + 4.5, -0.5, 7.5, 3, 1, 'front', seed=7, shop=True)
    # shop window display + hanging sign
    H['sign'] = hanging_sign(H['shop'], 2.2, 3.35, 'BARBER', 'bowl')
    # far end: a church tower closes the vista
    s = MB(); s.box((7, 7, 16), (X0 + 0.5, 70, 8), MM['stonewall']); prism(s, 7, 7, 7, 16, MM['roof2'], X0 + 0.5, 70, 'x', 0.3)
    s.box((2.2, 0.3, 3.6), (X0 + 0.5, 66.4, 10), MM['leadglass']); s.cyl(0.9, 0.1, (X0 + 0.5, 66.4, 13.5), MM['gold'], 24, rot=(math.pi / 2, 0, 0))
    ob('church', s.mesh('church'), bevel=0.03)
    for x, yy, z, s_ in [(X0 - 25, 140, 40, 5), (X0 + 20, 170, 52, 6), (X0 - 2, 200, 62, 7), (X0 + 40, 130, 34, 4)]: cloud(x, yy, z, s_)
    # props
    barrel(X0 + 3.7, 9.2); barrel(X0 + 3.6, 10.0, 0.4); crate(X0 + 3.6, 11.0, 0, 0.2); crate(X0 + 3.65, 11.0, 0.6, 0.6, 0.45)
    barrel(X0 - 3.7, 4.5); crate(X0 - 3.6, 5.5, 0, 0.3); cart(X0 - 2.8, 16, 0.15); barrel(X0 - 3.7, 24, 0.2)
    crate(X0 + 3.6, -4.5, 0, 0.1); barrel(X0 + 3.7, -6.0)
    for yy in (-8, 12, 30): lantern(X0 + 4.4, yy, 3.6, math.pi)
    for yy in (2, 20, 38): lantern(X0 - 4.4, yy, 3.6, 0)
    return H

def ribbon_obj(name, mat, n=60):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [(bm.verts.new((0, 0, -i * 0.04)), bm.verts.new((0.1, 0, -i * 0.04))) for i in range(n)]
    for i in range(n - 1): bm.faces.new([vs[i][0], vs[i][1], vs[i + 1][1], vs[i + 1][0]])
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free(); me.materials.append(mat)
    o = ob(name, me); sol = o.modifiers.new('s', 'SOLIDIFY'); sol.thickness = 0.008
    return o

def build_room(X0):
    """barber-surgeon's room centred at (X0, 0). camera looks +y. window in the -x wall."""
    H = {}
    W, D, HT = 7.6, 6.4, 3.3
    s = MB()
    s.box((W + 0.6, D + 0.6, 0.2), (X0, 0, -0.1), MM['flags'])                      # floor
    s.box((W + 0.6, D + 0.6, 0.2), (X0, 0, HT + 0.1), MM['floor'])                  # ceiling boards
    s.box((W, 0.3, HT), (X0, D / 2 + 0.15, HT / 2), MM['plaster'][1])               # back wall
    s.box((W, 0.3, HT), (X0, -D / 2 - 3.2, HT / 2), MM['plaster'][1])               # front wall (behind camera, far)
    s.box((0.3, D + 3.4, HT), (X0 + W / 2 + 0.15, -1.6, HT / 2), MM['plaster'][1])  # right wall
    # left wall with a window opening (y -0.9..0.9, z 1.0..2.4)
    s.box((0.3, (D / 2 + 3.2) - 0.9, HT), (X0 - W / 2 - 0.15, (-0.9 - D / 2 - 3.2) / 2, HT / 2), MM['plaster'][1])
    s.box((0.3, D / 2 - 0.9, HT), (X0 - W / 2 - 0.15, (0.9 + D / 2) / 2, HT / 2), MM['plaster'][1])
    s.box((0.3, 1.8, 1.0), (X0 - W / 2 - 0.15, 0, 0.5), MM['plaster'][1]); s.box((0.3, 1.8, HT - 2.4), (X0 - W / 2 - 0.15, 0, 2.4 + (HT - 2.4) / 2), MM['plaster'][1])
    s.box((0.36, 1.9, 0.1), (X0 - W / 2 - 0.1, 0, 1.0), MM['beam']); s.box((0.36, 1.9, 0.14), (X0 - W / 2 - 0.15, 0, 2.42), MM['beam'])
    s.box((0.08, 0.06, 1.4), (X0 - W / 2 - 0.15, 0, 1.7), MM['beam']); s.box((0.08, 1.8, 0.06), (X0 - W / 2 - 0.15, 0, 1.7), MM['beam'])
    # beams + posts
    for x in (-2.4, 0.0, 2.4): s.box((0.26, D + 3.4, 0.3), (X0 + x, -1.6, HT - 0.15), MM['beam'])
    for x, y in ((-W / 2 + 0.15, D / 2 - 0.15), (W / 2 - 0.15, D / 2 - 0.15), (-W / 2 + 0.15, -1.5), (W / 2 - 0.15, -1.5)):
        s.box((0.26, 0.26, HT), (X0 + x, y, HT / 2), MM['beam'])
    s.box((W, 0.1, 0.18), (X0, D / 2 - 0.02, 1.0), MM['beam'])                       # dado rail
    for k in range(7):                                                               # wall studs on back wall
        s.box((0.14, 0.08, HT), (X0 - W / 2 + 0.6 + k * 1.07, D / 2 - 0.01, HT / 2), MM['beam'])
    ob('room', s.mesh('room'), bevel=0.015)
    # shelves with jars on the back wall
    s = MB()
    for z in (1.55, 2.15):
        s.box((2.6, 0.32, 0.05), (X0 + 1.6, D / 2 - 0.2, z), WOOD)
        for k in range(8):
            jm = MM['jar'][(k + int(z * 10)) % 4]; h_ = 0.18 + 0.08 * ((k * 7) % 3)
            s.cyl(0.07 + 0.015 * (k % 2), h_, (X0 + 0.45 + k * 0.32, D / 2 - 0.2, z + 0.025 + h_ / 2), jm, 16)
            s.cyl(0.04, 0.05, (X0 + 0.45 + k * 0.32, D / 2 - 0.2, z + 0.05 + h_), MM['beam'], 10)
    for k in range(3): s.box((0.06, 0.04, 0.3), (X0 + 0.5 + k * 1.1, D / 2 - 0.14, 1.4), MM['iron'], rot=(0.5, 0, 0))
    ob('shelves', s.mesh('shelves'))
    # work table with tools, candles, basin
    s = MB(); tx, ty = X0 + 2.3, 1.5
    s.box((1.6, 0.8, 0.07), (tx, ty, 0.85), WOOD)
    for dx in (-0.7, 0.7):
        for dy in (-0.32, 0.32): s.box((0.08, 0.08, 0.85), (tx + dx, ty + dy, 0.425), WOOD)
    s.cyl(0.05, 0.25, (tx - 0.5, ty + 0.2, 1.0), MM['candle'], 12); s.cyl(0.05, 0.18, (tx + 0.55, ty + 0.25, 0.97), MM['candle'], 12)
    s.sph(0.03, (tx - 0.5, ty + 0.2, 1.16), MM['flame'], (1, 1, 1.8), 10); s.sph(0.03, (tx + 0.55, ty + 0.25, 1.09), MM['flame'], (1, 1, 1.8), 10)
    s.cyl(0.18, 0.1, (tx + 0.1, ty + 0.1, 0.93), BRASS, 24, r2=0.12)
    s.box((0.4, 0.28, 0.06), (tx - 0.1, ty - 0.2, 0.92), MM['cloth'])
    s.box((0.02, 0.2, 0.01), (tx + 0.35, ty - 0.2, 0.895), STEEL); s.box((0.03, 0.26, 0.015), (tx + 0.45, ty - 0.15, 0.895), STEEL, rot=(0, 0, 0.4))
    ob('table', s.mesh('table'), bevel=0.01)
    for (lx, ly, lz) in ((tx - 0.5, ty + 0.2, 1.22), (tx + 0.55, ty + 0.25, 1.15)):
        L = bpy.data.lights.new('candle', 'POINT'); L.energy = 6; L.color = (1, 0.7, 0.4); L.shadow_soft_size = 0.05; ob('candleL', L, (lx, ly, lz))
    # barber chair
    s = MB(); cx, cy = X0 - 0.2, 0.9
    s.box((0.7, 0.65, 0.08), (cx, cy, 0.48), WOOD); s.box((0.7, 0.08, 0.85), (cx, cy + 0.3, 0.95), WOOD)
    for dx in (-0.31, 0.31):
        for dy in (-0.28, 0.28): s.box((0.07, 0.07, 0.48), (cx + dx, cy + dy, 0.24), WOOD)
        s.box((0.07, 0.65, 0.06), (cx + dx, cy, 0.75), WOOD); s.box((0.06, 0.06, 0.27), (cx + dx, cy - 0.28, 0.62), WOOD)
    s.box((0.6, 0.06, 0.12), (cx, cy + 0.32, 1.32), MM['redcloth'])
    s.box((0.66, 0.15, 0.04), (cx, cy - 0.38, 0.135), WOOD)   # footrest
    ob('chair', s.mesh('chair'), bevel=0.012)
    H['chair'] = (cx, cy)
    # grip staff for bloodletting (stands to the patient's right = +x side)
    s = MB(); s.cyl(0.045, 1.9, (0, 0, 0.95), WOOD, 14); s.cyl(0.16, 0.06, (0, 0, 0.03), WOOD, 18)
    H['staff'] = ob('staff', s.mesh('staff'), (cx + 0.95, cy - 0.25, 0))
    # herbs hanging from the beam, a basin stand, stool, bench
    s = MB()
    for k in range(5):
        hx = X0 - 2.4 + (k - 2) * 0.35
        s.box((0.01, 0.01, 0.4), (hx, -0.4, HT - 0.5), MM['beam']); s.sph(0.1, (hx, -0.4, HT - 0.75), LEAVES[k % 3], (0.8, 0.8, 1.6), 10)
    s.cyl(0.04, 0.9, (X0 - 2.6, 2.2, 0.45), WOOD, 10); s.cyl(0.25, 0.06, (X0 - 2.6, 2.2, 0.0 + 0.03), WOOD, 16); s.cyl(0.3, 0.12, (X0 - 2.6, 2.2, 0.95), BRASS, 24, r2=0.2)
    s.cyl(0.22, 0.05, (X0 + 1.0, -0.6, 0.48), WOOD, 18)
    for a in range(3): s.cyl(0.025, 0.48, (X0 + 1.0 + 0.15 * math.cos(a * 2.09), -0.6 + 0.15 * math.sin(a * 2.09), 0.24), WOOD, 8)
    s.box((2.2, 0.45, 0.06), (X0 - 2.2, D / 2 - 0.5, 0.48), WOOD)
    for dx in (-0.95, 0.95): s.box((0.08, 0.4, 0.48), (X0 - 2.2 + dx, D / 2 - 0.5, 0.24), WOOD)
    ob('props', s.mesh('props'), bevel=0.01)
    # a framed chart on the back wall
    s = MB(); s.box((0.9, 0.04, 1.1), (X0 - 0.6, D / 2 - 0.03, 2.1), MM['beam']); s.box((0.75, 0.05, 0.95), (X0 - 0.6, D / 2 - 0.04, 2.1), MM['cloth'])
    ob('chart', s.mesh('chart'))
    t = text('HUMOURS', 0.09, MM['beam'], (X0 - 0.6, D / 2 - 0.075, 2.45), (math.pi / 2, 0, 0), None, 0.004)
    for k, c in enumerate(['#c42a24', '#e8c35a', '#3a5f8a', '#3d3d3d']):
        m_ = principled('hum%d' % k, c, 0.6); q = MB(); q.cyl(0.09, 0.01, (0, 0, 0), m_, 20, rot=(math.pi / 2, 0, 0))
        ob('hum', q.mesh('hum'), (X0 - 0.8 + (k % 2) * 0.4, D / 2 - 0.07, 2.15 - (k // 2) * 0.35))
    # window light: sky + sun come in through the opening; a soft fill
    L = bpy.data.lights.new('win', 'AREA'); L.energy = 450; L.size = 1.8; L.size_y = 1.4; L.shape = 'RECTANGLE'; L.color = (1.0, 0.93, 0.82)
    ob('winL', L, (X0 - W / 2 - 0.6, 0, 1.7), (0, -math.pi / 2, 0))
    L = bpy.data.lights.new('fill', 'AREA'); L.energy = 160; L.size = 4; L.color = (1.0, 0.85, 0.7)
    ob('fillL', L, (X0 + 0.5, -2.5, HT - 0.2), (0.35, 0, 0))
    # outside the window: a strip of street so the window isn't a void
    s = MB(); s.box((12, 20, 0.2), (X0 - W / 2 - 6.5, 0, -0.1), MM['cobble']); s.box((0.3, 20, 6), (X0 - W / 2 - 9, 0, 3), MM['plaster'][0])
    ob('outside', s.mesh('outside'))
    return H
