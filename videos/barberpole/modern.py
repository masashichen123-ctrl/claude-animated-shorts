# Modern street (from the Blender demo) with a barbershop, its spinning pole and a US flag.
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, Euler
from blib import (MB, ob, empty, principled, nodes, rgb, M, BRICKS, WIN, building, street, lamp, tree, hydrant, mailbox,
                  bench, planter, trashcan, cloud)
from rig import BRASS, STEEL

def pole_mat(name, cols, n=4, pitch=0.55):
    """helical stripes in object space: v = fract(n * (angle/2pi + z/pitch)) -> constant ramp."""
    m = principled(name, cols[0], 0.3, coat=0.8); nt, ns, ln, b = nodes(m)
    tc = ns.new('ShaderNodeTexCoord'); g = ns.new('ShaderNodeTexGradient'); g.gradient_type = 'RADIAL'
    ln.new(tc.outputs['Object'], g.inputs['Vector'])
    sx = ns.new('ShaderNodeSeparateXYZ'); ln.new(tc.outputs['Object'], sx.inputs[0])
    dz = ns.new('ShaderNodeMath'); dz.operation = 'MULTIPLY'; dz.inputs[1].default_value = 1 / pitch; ln.new(sx.outputs[2], dz.inputs[0])
    ad = ns.new('ShaderNodeMath'); ad.operation = 'ADD'; ln.new(g.outputs['Fac'], ad.inputs[0]); ln.new(dz.outputs[0], ad.inputs[1])
    mu = ns.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = n / len(cols) * len(cols) / n * 1.0
    ln.new(ad.outputs[0], mu.inputs[0])
    fr = ns.new('ShaderNodeMath'); fr.operation = 'FRACT'; ln.new(mu.outputs[0], fr.inputs[0])
    r = ns.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'
    k = len(cols); r.color_ramp.elements[0].color = rgb(cols[0]); r.color_ramp.elements[0].position = 0
    r.color_ramp.elements[1].color = rgb(cols[1]); r.color_ramp.elements[1].position = 1 / k
    for i in range(2, k): e = r.color_ramp.elements.new(i / k); e.color = rgb(cols[i])
    ln.new(fr.outputs[0], r.inputs[0]); ln.new(r.outputs[0], b.inputs['Base Color'])
    return m

POLE_RW = pole_mat('pole_rw', ['#d22a24', '#f6f3ea', '#d22a24', '#f6f3ea'])
POLE_RWB = pole_mat('pole_rwb', ['#d22a24', '#f6f3ea', '#1f4fa8', '#f6f3ea'])
GLASSC = principled('glassc', '#ffffff', 0.02); GLASSC.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 1.0
GLOBE = principled('globe', '#fff6e0', 0.2, emit='#fff1d0', es=1.2)

def barber_pole(parent, loc, height=1.2, r=0.11):
    """wall pole: bracket, chrome caps, white globe, glass tube, and two striped cores (red-white / red-white-blue)."""
    root = empty('bpole', loc, parent=parent)
    s = MB(); s.cyl(r + 0.035, 0.12, (0, 0, -0.06), STEEL, 32); s.cyl(r + 0.035, 0.12, (0, 0, height + 0.06), STEEL, 32)
    s.cyl(r + 0.05, 0.03, (0, 0, -0.13), STEEL, 32); s.cyl(r + 0.05, 0.03, (0, 0, height + 0.13), STEEL, 32)
    s.sph(r + 0.04, (0, 0, height + 0.25), GLOBE, seg=28); s.cyl(0.04, 0.12, (0, 0, -0.2), STEEL, 12, r2=0.01)
    for z in (0.1, height - 0.1): s.box((0.36, 0.05, 0.05), (-0.18, 0, z), STEEL)
    ob('bpole_frame', s.mesh('bpf'), parent=root)
    s = MB(); s.cyl(r + 0.022, height, (0, 0, height / 2), GLASSC, 40); g = ob('bpole_glass', s.mesh('bpg'), parent=root); g.visible_shadow = False
    cores = {}
    for k, m in (('rw', POLE_RW), ('rwb', POLE_RWB)):
        s = MB(); s.cyl(r, height, (0, 0, height / 2), m, 48)
        cores[k] = ob('bpole_' + k, s.mesh('bpc' + k), parent=root)
    return root, cores

def flag_mat():
    m = principled('usflag', '#b22234', 0.75); nt, ns, ln, b = nodes(m)
    tc = ns.new('ShaderNodeTexCoord'); sx = ns.new('ShaderNodeSeparateXYZ'); ln.new(tc.outputs['UV'], sx.inputs[0])
    # stripes: 13 bands over v
    mu = ns.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 6.5; ln.new(sx.outputs[1], mu.inputs[0])
    fr = ns.new('ShaderNodeMath'); fr.operation = 'FRACT'; ln.new(mu.outputs[0], fr.inputs[0])
    gt = ns.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.5; ln.new(fr.outputs[0], gt.inputs[0])
    st = ns.new('ShaderNodeMix'); st.data_type = 'RGBA'; ln.new(gt.outputs[0], st.inputs['Factor'])
    st.inputs[6].default_value = rgb('#b22234'); st.inputs[7].default_value = rgb('#f5f2ea')
    # canton: u < 0.4 and v > 6/13
    cu = ns.new('ShaderNodeMath'); cu.operation = 'LESS_THAN'; cu.inputs[1].default_value = 0.4; ln.new(sx.outputs[0], cu.inputs[0])
    cv = ns.new('ShaderNodeMath'); cv.operation = 'GREATER_THAN'; cv.inputs[1].default_value = 6 / 13; ln.new(sx.outputs[1], cv.inputs[0])
    ca = ns.new('ShaderNodeMath'); ca.operation = 'MULTIPLY'; ln.new(cu.outputs[0], ca.inputs[0]); ln.new(cv.outputs[0], ca.inputs[1])
    # stars: dot grid
    mp = ns.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (15, 11.5, 1); ln.new(tc.outputs['UV'], mp.inputs[0])
    vo = ns.new('ShaderNodeTexVoronoi'); vo.inputs['Randomness'].default_value = 0.0; vo.inputs['Scale'].default_value = 1.0; ln.new(mp.outputs[0], vo.inputs['Vector'])
    dl = ns.new('ShaderNodeMath'); dl.operation = 'LESS_THAN'; dl.inputs[1].default_value = 0.22; ln.new(vo.outputs['Distance'], dl.inputs[0])
    can = ns.new('ShaderNodeMix'); can.data_type = 'RGBA'; ln.new(dl.outputs[0], can.inputs['Factor'])
    can.inputs[6].default_value = rgb('#2a3a78'); can.inputs[7].default_value = rgb('#f5f2ea')
    fin = ns.new('ShaderNodeMix'); fin.data_type = 'RGBA'; ln.new(ca.outputs[0], fin.inputs['Factor']); ln.new(st.outputs[2], fin.inputs[6]); ln.new(can.outputs[2], fin.inputs[7])
    ln.new(fin.outputs[2], b.inputs['Base Color'])
    return m
FLAG = flag_mat()

def us_flag(parent, loc):
    root = empty('flag', loc, (0, math.radians(40), 0), parent=parent)     # staff leaning out from the wall (+x local)
    s = MB(); s.cyl(0.025, 2.4, (0, 0, 1.2), principled('staffw', '#e8e2d6', 0.4), 12); s.sph(0.05, (0, 0, 2.42), BRASS, seg=12)
    ob('fstaff', s.mesh('fstaff'), parent=root)
    me = bpy.data.meshes.new('flagcloth'); bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=40, y_segments=24, size=0.5)
    uvl = bm.loops.layers.uv.verify()
    for f in bm.faces:
        for l in f.loops: l[uvl].uv = (l.vert.co.x + 0.5, l.vert.co.y + 0.5)
    for v in bm.verts: v.co = Vector((v.co.x * 1.5 + 0.75, 0, v.co.y * 0.95))
    bm.to_mesh(me); bm.free(); me.materials.append(FLAG)
    for p in me.polygons: p.use_smooth = True
    # the cloth hangs from the top of the staff, perpendicular to it
    cl = ob('flagcloth', me, (0.0, 0, 1.9), (0, -math.radians(40), 0), parent=root)
    w = cl.modifiers.new('wave', 'WAVE'); w.use_normal = False; w.use_x = True; w.use_y = True
    w.height = 0.07; w.width = 0.5; w.narrowness = 1.2; w.speed = 0.06; w.start_position_x = 0.0; w.falloff_radius = 0
    w2 = cl.modifiers.new('wave2', 'WAVE'); w2.use_y = False; w2.height = 0.04; w2.width = 0.35; w2.speed = 0.09
    sol = cl.modifiers.new('s', 'SOLIDIFY'); sol.thickness = 0.008
    return root

def build():
    H = {}
    random.seed(7)
    street()
    # right side: fixed blocks so the barbershop sits at y 1..12
    for y, L, fl in [(-26, 13, 4), (-13, 13.6, 5)]:
        building(1, y, L - 0.3, fl, tank=(fl == 5))
    info = {}
    building(1, 1, 10.7, 4, name='BARBER', color='#1d3b6e', info=info)
    for y, L, fl in [(12, 12, 5), (24, 13, 4), (37, 13.5, 6)]:
        building(1, y, L - 0.3, fl, tank=(fl != 4))
    y = 67
    while y < 150:
        L = random.choice([9, 10, 11, 12, 13, 14]); building(1, y, L - 0.3, random.choice([3, 4, 5, 6]), tank=random.random() < 0.35); y += L
    y = -26
    while y < 150:
        if 51 < y + 2 and y < 67: y = 67; continue
        L = random.choice([9, 10, 11, 12, 13, 14]); L = min(L, 51 - y) if y < 51 else L
        if L < 6: y = 67; continue
        building(-1, y, L - 0.3, random.choice([3, 4, 4, 5, 5, 6]), tank=random.random() < 0.35); y += L
    building(1, 150, 20, 7); building(-1, 150, 20, 6)
    end = empty('end', (-12, 176, 0), (0, 0, -math.pi / 2))
    s = MB(); s.box((10, 24, 26), (-5, 12, 13), BRICKS[3]); ob('endb', s.mesh('endb'), parent=end, bevel=0.03)
    for f in range(1, 8):
        for i in range(9): ob('win', WIN, (0.0, 1.4 + i * 2.6, 1.5 + f * 3.1), parent=end)
    for sd in (-1, 1):
        for i, yy in enumerate(range(-22, 150, 11)):
            if 48 < yy < 70 or (sd > 0 and -6 < yy + 4 < 16): continue
            tree(sd * 4.85, yy + 4, i + (sd > 0))
        for yy in range(-20, 150, 22):
            if 48 < yy < 70 or (sd > 0 and -4 < yy < 13): continue
            lamp(sd * 4.55, yy, -math.pi / 2 * sd)
    tree(4.85, 17.5, 2); lamp(4.55, -4.5, -math.pi / 2); hydrant(4.7, -7.5); bench(6.5, 15.5, math.pi / 2); trashcan(4.75, 13.5)
    planter(6.6, 0.2, 0); planter(6.55, 22.5, 2); mailbox(6.4, -3.5)
    hydrant(-4.75, 16); bench(-6.5, 8, -math.pi / 2); trashcan(-4.75, 24); planter(-6.55, 3, 1); mailbox(-6.4, 28)
    for x, yy, z, s_ in [(-30, 230, 48, 5), (25, 260, 60, 6.5), (-6, 300, 70, 7), (40, 200, 40, 4), (-55, 260, 55, 5.5)]: cloud(x, yy, z, s_)
    # barber pole between the window and the door (local frame of the shop: facade x=0, normal +x)
    root = info['root']; dy = info['door']
    H['pole'], H['cores'] = barber_pole(root, (0.45, dy + 0.9, 1.25), 1.5, 0.14)
    H['flag'] = us_flag(root, (0.25, dy - 0.2, 3.3))
    H['shop'] = root; H['door_y'] = dy
    return H
