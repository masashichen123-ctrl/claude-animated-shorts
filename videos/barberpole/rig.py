# Stickman rig (house style: round white head, capsule torso, thin black limbs) + hand props.
import bpy, bmesh, math
from mathutils import Vector, Matrix, Euler
from blib import MB, ob, empty, principled, text, M, rgb

def _mat(name, col, rough=0.55, **k):
    m = bpy.data.materials.get(name)
    return m or principled(name, col, rough, **k)

class Rig:
    pass

def make_man(name, shirt='#2e8f8a', hat='cap', hatcol='#2b3f73', apron=None, mustache=False, wig=False, bowtie=None, coat=False, scale=1.0):
    R = Rig(); R.name = name
    R.root = empty(name); R.root.scale = (scale,) * 3
    R.body = empty(name + '_body', parent=R.root)
    shirt_m = _mat('shirt_' + name, shirt, 0.6)
    s = MB(); s.sph(0.165, (0, 0, 1.0), shirt_m, (1, 0.86, 1.9), 28)
    if apron:
        am = _mat('apron_' + name, apron, 0.75)
        s.sph(0.166, (0, -0.012, 0.93), am, (0.92, 0.84, 1.55), 28)
    if coat:
        s.box((0.36, 0.05, 0.42), (0, 0.11, 0.66), shirt_m, rot=(0.12, 0, 0))   # coat tails
        s.box((0.04, 0.02, 0.5), (0, -0.142, 1.02), _mat('btn', '#d8b45a', 0.3, metal=0.8))
    s.cyl(0.032, 0.18, (0, 0, 1.34), M['black'], 10)
    ob(name + '_torso', s.mesh(name + '_torso'), parent=R.body)
    # head
    R.neck = empty(name + '_neck', (0, 0, 1.36), parent=R.body)
    R.head = empty(name + '_head', (0, 0, 0), parent=R.neck)
    h0 = MB(); h0.sph(0.33, (0, 0, 0.29), M['skin'], (1, 1, 0.97), 36)
    hair = MB(); hm_ = _mat('hair', '#4a2e1e', 0.8)
    for k in range(7):
        a_ = k * 2 * math.pi / 7; hair.sph(0.09, (0.17 * math.cos(a_), 0.17 * math.sin(a_) + 0.03, 0.56), hm_, (1, 1, 0.7), 12)
    hair.sph(0.12, (0, 0.02, 0.6), hm_, (1, 1, 0.6), 14)
    R.hair = ob(name + '_hair', hair.mesh(name + '_hair'), parent=R.head)
    h = MB()
    if hat == 'cap':
        hm = _mat('hat_' + name, hatcol, 0.6); h.cyl(0.345, 0.04, (0, 0, 0.53), hm, 32); h.sph(0.3, (0, 0, 0.53), hm, (1, 1, 0.58), 28); h.box((0.32, 0.22, 0.03), (0, -0.34, 0.535), hm)
    elif hat == 'coif':  # medieval cloth cap
        hm = _mat('hat_' + name, hatcol, 0.8); h.sph(0.31, (0, 0.03, 0.47), hm, (1.04, 1.04, 0.62), 28); h.cyl(0.33, 0.06, (0, 0.02, 0.5), hm, 32)
    elif hat == 'tricorn':
        hm = _mat('hat_' + name, hatcol, 0.7); h.sph(0.27, (0, 0, 0.58), hm, (1, 1, 0.55), 24)
        for a in range(3):
            ang = a * 2 * math.pi / 3 + math.pi / 2
            h.box((0.5, 0.06, 0.15), (0.26 * math.cos(ang), 0.26 * math.sin(ang), 0.6), hm, rot=(0.0, 0, ang + math.pi / 2))
    elif hat == 'bald':
        pass
    if wig:
        wm = _mat('wig', '#eeeae2', 0.9)
        for side in (-1, 1):
            for k in range(2): h0.sph(0.085, (side * 0.31, 0.05, 0.22 - k * 0.14), wm, (0.8, 1, 0.9), 16)
        h0.sph(0.07, (0, 0.33, 0.2), wm, (1, 1, 1.4), 14)
    if mustache:
        h0.sph(0.09, (-0.07, -0.31, 0.2), M['black'], (1, 0.35, 0.4), 14, rot=(0, 0.35, 0)); h0.sph(0.09, (0.07, -0.31, 0.2), M['black'], (1, 0.35, 0.4), 14, rot=(0, -0.35, 0))
    if bowtie:
        bm_ = _mat('bow_' + name, bowtie, 0.5); h0.sph(0.05, (-0.05, -0.17, -0.06), bm_, (1, 0.5, 0.7), 12); h0.sph(0.05, (0.05, -0.17, -0.06), bm_, (1, 0.5, 0.7), 12)
    ob(name + '_headm', h0.mesh(name + '_head'), parent=R.head)
    R.hat = ob(name + '_hatm', h.mesh(name + '_hat'), parent=R.head) if h.bm.faces else None
    if R.hat is None: h.bm.free()
    R.hair.hide_render = R.hat is not None
    R.eyes = []
    for x in (-0.11, 0.11):
        e = MB(); e.sph(0.045, (0, 0, 0), M['black'], (1, 0.5, 1.25), 14)
        R.eyes.append(ob(name + '_eye', e.mesh('eye'), (x, -0.3, 0.33), parent=R.head))
    R.brows = []
    for x in (-0.11, 0.11):
        b = MB(); b.box((0.1, 0.02, 0.022), (0, 0, 0), M['black'])
        R.brows.append(ob(name + '_brow', b.mesh('brow'), (x, -0.305, 0.43), parent=R.head, bevel=0.008))
    # mouths
    R.mouths = {}
    def arc(nm, pts, depth=0.014):
        cu = bpy.data.curves.new(nm, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = depth; cu.materials.append(M['black'])
        sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
        for k, p in enumerate(pts): sp.points[k].co = (*p, 1)
        return ob(name + '_' + nm, cu, parent=R.head)
    def mouthpts(curv, wdt=0.14, y=-0.318, z=0.2):
        return [(wdt * math.sin(a), y, z + curv * math.cos(a)) for a in [math.radians(-55 + k * 110 / 8) for k in range(9)]]
    R.mouths['smile'] = arc('smile', [(x, y, z + 0.05) for x, y, z in mouthpts(-0.05)])
    R.mouths['frown'] = arc('frown', [(x, y, z - 0.04) for x, y, z in mouthpts(0.04, 0.11)])
    R.mouths['flat'] = arc('flat', [(-0.08, -0.322, 0.19), (0.08, -0.322, 0.19)])
    o = MB(); o.sph(0.06, (0, 0, 0), M['black'], (1, 0.4, 1.25), 16); R.mouths['open'] = ob(name + '_open', o.mesh('mo'), (0, -0.305, 0.18), parent=R.head)
    g = MB(); g.sph(0.1, (0, 0, 0), M['black'], (1, 0.4, 0.55), 16); g.box((0.13, 0.02, 0.035), (0, -0.035, 0.022), M['white'])
    R.mouths['grin'] = ob(name + '_grin', g.mesh('mg'), (0, -0.3, 0.19), parent=R.head)
    # limbs: shoulder -> elbow -> hand ; hip -> knee -> foot
    R.sh, R.el, R.hand, R.hip, R.knee = {}, {}, {}, {}, {}
    for side, x in (('L', -0.17), ('R', 0.17)):
        sh = empty(f'{name}_sh{side}', (x, 0, 1.24), parent=R.body)
        a = MB(); a.cyl(0.032, 0.3, (0, 0, -0.15), M['black'], 10); a.sph(0.034, (0, 0, -0.3), M['black'], seg=10)
        ob(f'{name}_ua{side}', a.mesh('ua'), parent=sh)
        el = empty(f'{name}_el{side}', (0, 0, -0.3), parent=sh)
        a = MB(); a.cyl(0.03, 0.27, (0, 0, -0.135), M['black'], 10); a.sph(0.052, (0, 0, -0.29), M['black'], seg=14)
        ob(f'{name}_fa{side}', a.mesh('fa'), parent=el)
        hd = empty(f'{name}_hand{side}', (0, 0, -0.3), parent=el)
        hip = empty(f'{name}_hip{side}', (x * 0.55, 0, 0.72), parent=R.body)
        l = MB(); l.cyl(0.033, 0.36, (0, 0, -0.18), M['black'], 10); l.sph(0.035, (0, 0, -0.36), M['black'], seg=10)
        ob(f'{name}_th{side}', l.mesh('th'), parent=hip)
        kn = empty(f'{name}_kn{side}', (0, 0, -0.36), parent=hip)
        l = MB(); l.cyl(0.032, 0.34, (0, 0, -0.17), M['black'], 10); l.sph(0.075, (0, -0.06, -0.35), M['black'], (0.9, 1.6, 0.6), 14)
        ob(f'{name}_sn{side}', l.mesh('sn'), parent=kn)
        R.sh[side], R.el[side], R.hand[side], R.hip[side], R.knee[side] = sh, el, hd, hip, kn
    R.objs = [o for o in bpy.data.objects if o.name.startswith(name)]
    pose(R)
    return R

def show(R, vis):
    def rec(o):
        o.hide_render = not vis
        for c in o.children: rec(c)
    rec(R.root)

def pose(R, loc=None, face=0.0, walk=None, amp=0.5, arms=None, head=(0, 0), mouth='smile', blink=0.0, brow=0.0, bob=0.0, lean=0.0, sit=False):
    """face: heading angle (0 = looking -y). walk: phase in radians or None.
    arms: {'L': (forward, out, elbow), 'R': ...} in radians (forward raises toward the face direction)."""
    if loc is not None: R.root.location = loc
    R.root.rotation_euler = (0, 0, face)
    ph = walk
    if ph is not None:
        R.body.location = (0, 0, 0.035 * abs(math.cos(ph)) + bob)
        R.body.rotation_euler = (lean, 0, 0.05 * math.sin(ph))
        for side, sg in (('L', 1), ('R', -1)):
            s_ = math.sin(ph) * sg
            R.hip[side].rotation_euler = (-amp * s_, 0, 0)
            R.knee[side].rotation_euler = (max(0.0, amp * 1.3 * math.cos(ph + (0 if sg > 0 else math.pi))), 0, 0)
    else:
        R.body.location = (0, 0, bob); R.body.rotation_euler = (lean, 0, 0)
        for side in 'LR':
            R.hip[side].rotation_euler = (0, 0, 0); R.knee[side].rotation_euler = (0, 0, 0)
    if sit:
        R.body.location = (0, 0, -0.17 + bob)
        for side, sg in (('L', 1), ('R', -1)):
            R.hip[side].rotation_euler = (-math.pi / 2 + 0.05, 0, 0.12 * sg); R.knee[side].rotation_euler = (math.pi / 2 - 0.05, 0, 0)
    A = {'L': (0.0, 0.12, 0.1), 'R': (0.0, 0.12, 0.1)}
    if ph is not None and not arms:
        A = {'L': (-0.45 * math.sin(ph) * 1, 0.12, 0.25), 'R': (0.45 * math.sin(ph), 0.12, 0.25)}
    if arms: A.update(arms)
    for side, sg in (('L', 1), ('R', -1)):
        fw, out, elb = A[side]
        R.sh[side].rotation_mode = 'QUATERNION'; R.sh[side].rotation_quaternion = Euler((-fw, out * sg, 0), 'YXZ').to_quaternion()
        R.el[side].rotation_euler = (-elb, 0, 0)
    R.head.rotation_euler = (head[1], 0, head[0])
    for k, o in R.mouths.items(): o.hide_render = (k != mouth)
    for e in R.eyes: e.scale = (1, 1, max(0.08, 1 - blink))
    for i, b in enumerate(R.brows):
        b.rotation_euler = (0, (0.35 if i == 0 else -0.35) * brow, 0); b.location.z = 0.43 + 0.03 * abs(brow)

# ---------------- hand props ----------------
STEEL = principled('steel', '#c9ccd2', 0.22, 1.0)
BRASS = principled('brass', '#c9a24a', 0.25, 1.0)
WOOD = principled('wood', '#8a5a34', 0.6)

def scissors():
    s = MB()
    for a in (0.18, -0.18):
        s.box((0.025, 0.02, 0.22), (0, 0, -0.13), STEEL, rot=(0, a, 0))
    for x in (-0.04, 0.04):
        bm = s.bm; old = set(bm.faces)
        bmesh.ops.create_cone(bm, cap_ends=False, segments=12, radius1=0.035, radius2=0.035, depth=0.02, matrix=Matrix.Translation((x, 0, 0.03)) @ Euler((math.pi / 2, 0, 0)).to_matrix().to_4x4())
        s._tag(old, BRASS)
    return s.mesh('scissors')

def pliers():
    s = MB()
    for a in (0.12, -0.12): s.box((0.03, 0.025, 0.34), (0, 0, -0.12), STEEL, rot=(0, a, 0))
    s.box((0.06, 0.04, 0.06), (0, 0, 0.04), STEEL)
    return s.mesh('pliers')

def lancet():
    s = MB(); s.cyl(0.015, 0.14, (0, 0, -0.05), WOOD, 8); s.box((0.012, 0.004, 0.07), (0, 0, -0.15), STEEL)
    return s.mesh('lancet')

def bowl(r=0.2):
    me = bpy.data.meshes.new('bowl'); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=14, radius=r)
    for v in [v for v in bm.verts if v.co.z > 0.0]: bm.verts.remove(v)
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free(); me.materials.append(BRASS)
    o = ob('bowl', me); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = 0.012
    return o

def tooth():
    s = MB(); s.sph(0.05, (0, 0, 0.02), M['white'], (1, 0.9, 1.0), 14)
    for x in (-0.022, 0.022): s.cyl(0.018, 0.06, (x, 0, -0.03), M['white'], 8, r2=0.006)
    return s.mesh('tooth')

def qmark():
    m = principled('qm', '#ffd23a', 0.35, coat=0.5)
    cu = bpy.data.curves.new('q', 'FONT'); cu.body = '?'; cu.size = 0.6; cu.extrude = 0.06; cu.bevel_depth = 0.012
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.materials.append(m)
    try: cu.font = bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', check_existing=True)
    except Exception: pass
    return ob('qmark', cu)


def ik(R, side, tgt, pole=(0.0, 0.35, -1.0), reach=0.57):
    """two-bone arm IK: put R.hand[side] on world point tgt. pole: elbow hint in body space."""
    bpy.context.view_layer.update()
    sh = R.sh[side]; B = R.body.matrix_world; S = R.root.scale.x
    t = (B.inverted() @ Vector(tgt)) - sh.location
    a, b = 0.3, 0.3
    d = max(0.08, min(t.length, (a + b) * 0.995))
    u = t.normalized()
    ca = (a * a + d * d - b * b) / (2 * a * d); al = math.acos(max(-1, min(1, ca)))
    cc = (a * a + b * b - d * d) / (2 * a * b); bend = math.pi - math.acos(max(-1, min(1, cc)))
    p = Vector(pole); n = (p - p.dot(u) * u)
    if n.length < 1e-4: n = Vector((0, 1, 0)) - Vector((0, 1, 0)).dot(u) * u
    n.normalize()
    up = (math.cos(al) * u + math.sin(al) * n).normalized()
    Z = -up; Y = (n - n.dot(Z) * Z).normalized(); X = Y.cross(Z)
    m = Matrix((X, Y, Z)).transposed()
    sh.rotation_mode = 'QUATERNION'; sh.rotation_quaternion = m.to_quaternion()
    R.el[side].rotation_euler = (-bend, 0, 0)
