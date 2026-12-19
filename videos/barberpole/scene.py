# Why do barber poles have red and white stripes? -- Blender-native short.
# /tmp/claude-0/bpyenv/bin/python scene.py <outdir> <frames "a-b" | "a,b,c"> [scale=1] [samples=12]
import bpy, bmesh, math, random, sys, os, json
from mathutils import Vector, Matrix, Euler, Quaternion
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
outdir = sys.argv[1]; spec = sys.argv[2]
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
samples = int(sys.argv[4]) if len(sys.argv) > 4 else 12
FRAMES = [int(x) for x in spec.split(',')] if ',' in spec else list(range(int(spec.split('-')[0]), int(spec.split('-')[1]) + 1))
os.makedirs(outdir, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(3)
import blib, rig, env
from blib import MB, ob, empty, principled, M
from rig import make_man, pose, ik, show
import modern, medieval
from medieval import MM

FPS = 30
W = json.load(open(os.path.join(HERE, 'voice/words.json')))
def wf(word, after=0.0):
    for x in W:
        if x['w'].lower().strip('.,?!') == word.lower() and x['s'] >= after: return round(x['s'] * FPS)
    raise KeyError(word)
DUR = round((W[-1]['e'] + 0.75) * FPS)
S = dict(A=0, B=wf('because'), C=wf('patient'), D=wf('afterwards'), E=wf('in', 23.5), F=wf('in', 27.6), END=DUR)
K = dict(snip=wf('cut'), pulled=wf('pulled'), teeth=wf('teeth'), blood=wf('bloodletting'), squeezed=wf('squeezed'), bulge=wf('bulge'),
         hung=wf('hung'), dry=wf('dry'), wind=wf('wind'), twisted=wf('twisted'), spiral=wf('spiral'), spinning=wf('spinning'), sign=wf('sign'),
         split=wf('split'), kept=wf('kept'), blue=wf('blue'), flag=wf('flag'), so=wf('so', 30), spin2=wf('spinning', 31), remember=wf('remember'),
         bandage=wf('bandage'), surgeon=wf('surgeon'), middle=wf('middle'))
json.dump(dict(S=S, K=K, DUR=DUR), open(os.path.join(HERE, 'keys.json'), 'w'))

cam, sun, bg = env.setup(samples, scale)
MX, RX = 1000.0, 2000.0                    # medieval street, barber-surgeon's room
HM = modern.build(); HS = medieval.build_street(MX); HR = medieval.build_room(RX)

# ---------------- cast ----------------
cust = make_man('cust', '#2e8f8a', 'cap', '#2b3f73')
barb = make_man('barb', '#efe6d2', 'coif', '#a8322a', apron='#6b4a2e', mustache=True)
surg = make_man('surg', '#23252b', 'tricorn', '#1b1b1f', wig=True, coat=True)
abarb = make_man('abarb', '#f6f4ee', 'bald', apron=None, mustache=True, bowtie='#c42a24')
walkers = [make_man('w1', '#7a3a5a', 'coif', '#3a5f8a', apron='#c9b48a'), make_man('w2', '#4a6b2a', 'coif', '#8a5a34')]
moderns = [make_man('m1', '#c4862b', 'cap', '#3d3d3d'), make_man('m2', '#7a2e3b', 'bald')]
CAST = [cust, barb, surg, abarb] + walkers + moderns

def prop(mesh_or_obj, parent=None):
    o = ob(mesh_or_obj.name, mesh_or_obj) if isinstance(mesh_or_obj, bpy.types.Mesh) else mesh_or_obj
    if parent: o.parent = parent
    return o
SCIS = prop(rig.scissors(), barb.hand['L']); PLI = prop(rig.pliers(), barb.hand['L']); LAN = prop(rig.lancet(), barb.hand['L'])
for o in (SCIS, PLI, LAN): o.location = (0, 0, -0.04)
BOWL = rig.bowl(0.2); TOOTH = ob('tooth', rig.tooth()); QM = rig.qmark()
BAG = MB(); BAG.box((0.34, 0.16, 0.24), (0, 0, -0.16), principled('bag', '#2a1a14', 0.5)); BAG.cyl(0.02, 0.2, (0, 0, -0.02), MM['iron'], 8, rot=(0, math.pi / 2, 0))
BAG = ob('bag', BAG.mesh('bag'), parent=surg.hand['L'], bevel=0.02)
hairbits = []
for k in range(7):
    s = MB(); s.sph(0.025, (0, 0, 0), blib.bpy.data.materials['hair'], (1, 1, 0.5), 8); hairbits.append(ob('hb', s.mesh('hb')))
sparks = []
for k in range(6):
    s = MB(); s.sph(0.03, (0, 0, 0), principled('spark', '#fff3b0', 0.3, emit='#fff3b0', es=8) if k == 0 else bpy.data.materials['spark'], (1, 1, 1), 8); sparks.append(ob('sp', s.mesh('sp')))
puffs = []
PUFFM = principled('puff', '#f4f1ea', 0.95)
for k in range(9):
    s = MB(); s.sph(0.25, (0, 0, 0), PUFFM, (1, 1, 0.9), 16); puffs.append(ob('puff', s.mesh('puff')))
leaves = []
for k in range(14):
    s = MB(); s.sph(0.07, (0, 0, 0), blib.LEAVES[k % 3] if k % 4 else principled('dryleaf', '#c98a3a', 0.7) if k == 0 else bpy.data.materials['dryleaf'], (1, 0.5, 0.12), 10)
    leaves.append(ob('leaf', s.mesh('leaf')))

# medieval grip staff (room) and the pole outside the shop
STAFF = HR['staff']
PX, PY = MX + 3.72, 1.15                  # pole by the barber's door (street, right side)
st = MB(); st.cyl(0.07, 2.4, (0, 0, 1.2), rig.WOOD, 16); st.cyl(0.2, 0.08, (0, 0, 0.04), MM['stonewall'], 18)
OPOLE = ob('opole', st.mesh('opole'), (PX, PY, 0))
PAINTM = modern.pole_mat('pole_med', ['#c42a24', '#f2ece0', '#c42a24', '#f2ece0'], pitch=0.6)
st = MB(); st.cyl(0.075, 2.4, (0, 0, 1.2), PAINTM, 32)
PPOLE = ob('ppole', st.mesh('ppole'), (PX, PY, 0))
st = MB(); st.cyl(0.2, 0.08, (0, 0, 0.04), MM['stonewall'], 18); st.cyl(0.11, 0.08, (0, 0, 2.44), rig.BRASS, 18); st.sph(0.2, (0, 0, 2.62), rig.BRASS, (1, 1, 0.45), 24)
PBASE = ob('pbase', st.mesh('pbase'), (PX, PY, 0))
TUB = MB(); TUB.cyl(0.42, 0.45, (0, 0, 0.225), rig.WOOD, 24); TUB.cyl(0.43, 0.04, (0, 0, 0.1), MM['iron'], 24); TUB.cyl(0.43, 0.04, (0, 0, 0.38), MM['iron'], 24)
TUB.cyl(0.39, 0.02, (0, 0, 0.4), principled('water', '#6f93a8', 0.05), 24)
TUB = ob('tub', TUB.mesh('tub'), (MX + 3.6, -0.5, 0))
for k in range(3):  # wet cloths draped on the tub rim
    s = MB(); s.box((0.12, 0.5, 0.02), (0, 0, 0), MM['cloth'] if k != 1 else MM['redcloth']); ob('drape', s.mesh('dr'), (MX + 3.6 + 0.25 * (k - 1), -0.5 - 0.38, 0.44), (0.3, 0, 0.2 * (k - 1)))
RIB = [medieval.ribbon_obj('ribW', MM['cloth'], 60), medieval.ribbon_obj('ribR', MM['redcloth'], 60)]
# a SURGEON sign across the street for 1745
SGN2 = medieval.hanging_sign(empty('sg2root', (MX - 4.5, -6.0, 0)), 0.0, 3.3, 'SURGEON', icon=None)

# ---------------- helpers ----------------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def E(f, a, b): return ease((f - a) / max(1e-6, b - a))
def mix(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(len(a)))
def heading(dx, dy): return math.atan2(dx, -dy)
def popscale(f, a, d=8):
    t = (f - a) / d
    if t <= 0: return 0.0
    if t < 1: return ease(t) * 1.2
    return 1 + 0.2 * math.exp(-(t - 1) * 3) * math.cos((t - 1) * 6)

def catmull(keys, f):
    """keys: list of (frame, value-tuple). smooth through all keys; eased overall."""
    fs = [k[0] for k in keys]
    if f <= fs[0]: return keys[0][1]
    if f >= fs[-1]: return keys[-1][1]
    i = max(j for j in range(len(fs) - 1) if fs[j] <= f)
    t = (f - fs[i]) / (fs[i + 1] - fs[i])
    p0 = keys[max(0, i - 1)][1]; p1 = keys[i][1]; p2 = keys[i + 1][1]; p3 = keys[min(len(keys) - 1, i + 2)][1]
    if i == 0: p0 = tuple(2 * a - b for a, b in zip(p1, p2))
    if i + 2 >= len(keys): p3 = tuple(2 * a - b for a, b in zip(p2, p1))
    t2, t3 = t * t, t * t * t
    return tuple(0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3) for a, b, c, d in zip(p0, p1, p2, p3))

def shotcam(f, f0, f1, keys, lens_keys=None, focus=None, fstop=2.0):
    """keys as (u in 0..1, pos, tgt); u is eased shot time."""
    u = ease((f - f0) / (f1 - f0)) * 0.85 + 0.15 * (f - f0) / (f1 - f0)   # mostly eased, never fully stopped
    P = catmull([(k[0], k[1]) for k in keys], u); T = catmull([(k[0], k[2]) for k in keys], u)
    lens = catmull([(k[0], (k[3],)) for k in keys], u)[0] if len(keys[0]) > 3 else 30
    fd = (Vector(focus) - Vector(P)).length if focus is not None else (Vector(T) - Vector(P)).length
    env.look(cam, P, T, lens, fd, fstop)

def blinkv(f, seed):
    ph = (f + seed * 37) % 97
    return 1.0 if ph < 3 else 0.0

def hide_all():
    for R in CAST: show(R, False)
    for o in [QM, TOOTH, BOWL, OPOLE, PPOLE, PBASE, *RIB, *hairbits, *sparks, *puffs, *leaves, SCIS, PLI, LAN, HM['flag'], *HM['flag'].children]:
        o.hide_render = True
    for c in HM['flag'].children_recursive: c.hide_render = True

def puff_at(f, f0, center, n=9, size=1.0, dur=16):
    t = (f - f0) / dur
    if not (0 <= t <= 1): return
    rnd = random.Random(int(center[0] * 13 + center[1] * 7))
    for k, p in enumerate(puffs[:n]):
        a = k * 2 * math.pi / n; r = size * (0.15 + 0.55 * ease(t)); up = rnd.uniform(-0.2, 0.4)
        p.hide_render = False
        p.location = (center[0] + r * math.cos(a), center[1] + r * math.sin(a) * 0.6, center[2] + up * size + 0.3 * t * size)
        p.scale = (size * (0.6 + 0.8 * t) * (1 - t ** 3),) * 3

def spin_cores(f):
    for c in HM['cores'].values(): c.rotation_euler.z = -f * 0.12

def ribbons(f, t_wrap, sway_amp=1.0, gust=0.0):
    """t_wrap 0 = hanging from the pole top, 1 = wound around the pole as a two-colour helix."""
    top = Vector((PX, PY, 2.32)); r = 0.082; L = 2.2; n = 60; turns = 3.6; pitch = L / turns
    for j, o in enumerate(RIB):
        me = o.data; co = []
        for i in range(n):
            s_ = i / (n - 1)
            # hanging: drapes down-street (+y) in the breeze, with a flutter
            fl = math.sin(f * 0.22 + s_ * 6 + j * 1.7) * (0.05 + 0.1 * s_) * sway_amp
            tw = math.sin(f * 0.15 + s_ * 4 + j) * 0.6 * s_
            wv = gust * math.sin(s_ * 9 - f * 0.7 + j * 2) * 0.26 * s_
            hang = top + Vector(((0.11 if j else -0.11) + wv * 0.6 + fl * 0.5 + 0.06 * math.sin(s_ * 3 + j), 0.06 + s_ * (0.12 + 1.7 * gust) + fl, -s_ * 1.85 * (1 - 0.7 * gust) + wv))
            ang = j * math.pi + s_ * turns * 2 * math.pi; z = top.z - 0.05 - s_ * (turns * pitch * 0.62)
            hel = Vector((PX + r * math.cos(ang), PY + r * math.sin(ang), z))
            k = clamp(t_wrap * 1.6 - s_ * 0.6)      # wraps from the top down
            k = ease(k)
            p = hang.lerp(hel, k)
            # strip width direction: horizontal while hanging, along the pole axis when wrapped
            wd_h = Vector((math.cos(tw), math.sin(tw), 0)); wd_w = Vector((0, 0, 1))
            wd = wd_h.lerp(wd_w, k).normalized() * (0.075 * (1 - k) + 0.21 * k)
            co.append(p - wd * 0.5); co.append(p + wd * 0.5)
        flat = [c for v in co for c in v]
        me.vertices.foreach_set('co', flat); me.update()

def walk_to(R, f, f0, f1, a, b, speed_phase=0.32, **kw):
    t = clamp((f - f0) / max(1, f1 - f0)); p = mix(a, b, t)
    moving = f0 <= f <= f1 and a != b
    face = kw.pop('face', heading(b[0] - a[0], b[1] - a[1]) if a != b else 0)
    pose(R, p, face, walk=(f * speed_phase) if moving else None, **kw)
    return p

# ---------------- shots ----------------
def shot_A(f):  # hook: the spinning pole on a modern street; a customer wonders why
    show(cust, True); cust.hat.hide_render = False; cust.hair.hide_render = True
    for c in HM['cores'].values(): c.hide_render = True
    HM['cores']['rw'].hide_render = False; spin_cores(f)
    a, b = (4.7, -0.25, 0.15), (4.7, 1.25, 0.15)
    if f < 34:
        walk_to(cust, f, -6, 34, a, b, blink=blinkv(f, 1))
    else:
        look = E(f, 34, 46)
        pose(cust, b, heading(1.85, 1.0) * look + math.pi * (1 - look), head=(0, -0.38 * look), mouth='flat' if f < 50 else 'open',
             brow=0.8 * E(f, 44, 52), blink=blinkv(f, 1), arms={'R': (0.6 * E(f, 48, 60), 0.15, 1.9 * E(f, 48, 60)), 'L': (0, 0.12, 0.15)})
    if f >= 46:
        QM.hide_render = False; bpy.context.view_layer.update(); hp = cust.head.matrix_world.translation; QM.location = (hp.x + 0.05 * math.sin(f * 0.3), hp.y, hp.z + 0.95 + 0.12 * E(f, 46, 58)); QM.rotation_euler = (math.pi / 2, 0, cam.rotation_euler.z + math.pi * 0 - 0 + 0)
        QM.rotation_euler = (math.pi / 2, 0.15 * math.sin(f * 0.25), cam.rotation_euler.z); QM.scale = (popscale(f, 46, 8),) * 3
    for i, m in enumerate(moderns):  # passers-by down the street
        show(m, True); yy = 14 - (f + 40 * i) * 0.045 if i == 0 else -2 + (f) * 0.05 + 18
        walk_to(m, f, -100, 300, (-5.6 if i else 5.3, 22 - i * 4, 0.15), (-5.6 if i else 5.3, 6 - i * 4 if i == 0 else 40, 0.15), blink=blinkv(f, 5 + i))
    shotcam(f, S['A'], S['B'], [(0, (4.25, -3.2, 0.95), (5.75, 1.6, 1.75), 32), (0.55, (4.0, -2.7, 1.2), (5.7, 1.75, 1.8), 33), (1, (3.7, -2.1, 1.4), (5.6, 1.7, 1.85), 34)],
            focus=(4.7, 1.1, 1.6), fstop=2.0)

def rest_hands(R, cx, cy, sides='LR'):
    for side, sg in (('L', -1), ('R', 1)):
        if side in sides: ik(R, side, Vector((cx + sg * 0.3, cy - 0.12, 0.84)), pole=(sg * 0.3, 0.6, -1))

def room_patient(f, grip=0.0):
    cx, cy = HR['chair']
    show(cust, True); cust.hat.hide_render = True; cust.hair.hide_render = False
    return cx, cy

def walk_path(R, f, f0, f1, pts, end_face=None, turn=8, **kw):
    """walk R along a polyline at constant speed between frames f0..f1; heading eases around corners."""
    segs = [(Vector(pts[i]), Vector(pts[i + 1])) for i in range(len(pts) - 1)]
    L = [(q - p).length for p, q in segs]; tot = sum(L)
    def at(fr):
        d = clamp((fr - f0) / max(1, f1 - f0)) * tot
        for (p, q), l in zip(segs, L):
            if d <= l or (p, q) == segs[-1]: return p + (q - p) * min(1.0, d / max(l, 1e-6))
            d -= l
    def hd(fr):
        fr = min(max(fr, f0 + 1), f1 - 0.5); v = at(fr + 0.5) - at(fr - 0.5)
        return math.atan2(v.x, -v.y)
    def blend(h0, h1, t): return h0 + ((h1 - h0 + math.pi) % (2 * math.pi) - math.pi) * t
    # average heading over a small window so corners turn smoothly
    hs = [hd(f + k) for k in range(-turn // 2, turn // 2 + 1)]
    sx = sum(math.sin(h) for h in hs); cx_ = sum(math.cos(h) for h in hs); face = math.atan2(sx, cx_)
    if end_face is not None and f > f1 - turn:
        face = blend(hd(f1 - turn), end_face, E(f, f1 - turn, f1 + 4))
    moving = f0 <= f <= f1
    p = at(f)
    pose(R, tuple(p), face, walk=(f * 0.32) if moving else None, **kw)
    return p

def shot_B(f):  # the barber-surgeon's room: hair, teeth, bloodletting
    cx, cy = room_patient(f)
    mouth = 'flat'
    if K['pulled'] - 4 <= f < K['teeth'] + 14: mouth = 'open'
    elif f >= K['teeth'] + 14: mouth = 'frown'
    pose(cust, (cx, cy + 0.05, 0.0), 0, sit=True, mouth=mouth, brow=(0.9 if f >= K['teeth'] else 0.4), blink=blinkv(f, 2),
         head=(0.25 * E(f, S['B'] + 20, S['B'] + 40) - 0.25 * E(f, K['pulled'] - 10, K['pulled']), -0.1 if f > K['pulled'] else 0))
    rest_hands(cust, cx, cy)
    # barber walks in from the table, in front of the patient's feet, and steps up beside him
    show(barb, True)
    bback, bfront = (cx - 0.6, cy + 0.4, 0), (cx - 0.55, cy - 0.15, 0)
    face_b, face_c = heading(0.28, -0.45), heading(1, -0.2)
    step0, step1 = K['snip'] + 9, K['pulled'] - 6
    if f <= step0:
        p = walk_path(barb, f, S['B'] - 12, S['B'] + 50, [(RX + 1.55, 0.0, 0), (RX + 0.75, -0.05, 0), (cx - 0.62, -0.05, 0), bback],
                      end_face=face_b, mouth='grin', blink=blinkv(f, 3))
    else:
        p = walk_path(barb, f, step0, step1, [bback, (cx - 0.66, cy + 0.1, 0), bfront], end_face=face_c, turn=6, mouth='grin', blink=blinkv(f, 3))
    walking = f <= S['B'] + 50 or step0 < f <= step1
    head_top = Vector((cx, cy + 0.05, 1.78)); mouthp = Vector((cx, cy - 0.27, 1.37))
    tool = None
    up = E(f, S['B'] + 46, S['B'] + 60)
    if f < K['pulled'] - 12:
        tool = SCIS
        sn = math.sin((f - K['snip']) * 0.9) if f >= K['snip'] - 10 else 0
        if f >= K['snip'] - 14:
            tgt = Vector((cx - 0.33 + 0.03 * sn, cy - 0.02, 1.56 + 0.03 * sn))
        else:
            tgt = Vector((p[0] + 0.12, p[1] - 0.3, 1.15 + 0.3 * up))
        if not walking: ik(barb, 'L', tgt, pole=(-0.5, 0.4, -1))
        SCIS.rotation_euler = (0, 0.3 * sn, 0)
        if f >= K['snip'] - 6:  # hair clippings fall
            for k, hb in enumerate(hairbits):
                t0 = K['snip'] - 6 + k * 4; tt = (f - t0) / 22
                if 0 <= tt <= 1:
                    hb.hide_render = False; hb.location = head_top + Vector((0.1 * math.sin(k * 2.1) - 0.2, -0.15 + 0.08 * math.cos(k), -1.3 * tt * tt - 0.1))
                    hb.rotation_euler = (tt * 5 + k, tt * 3, 0)
    elif f < K['blood'] - 8:
        tool = PLI
        pull = E(f, K['teeth'] - 2, K['teeth'] + 6)
        reach = E(f, step1, step1 + 8)
        tgt = (Vector((p[0] + 0.3, p[1] - 0.28, 1.45)).lerp(mouthp + Vector((-0.2, -0.1, 0.0)), reach)
               + Vector((-0.05 * pull, -0.3 * pull, 0.12 * pull)))
        ik(barb, 'L', tgt, pole=(-0.5, 0.4, -1))
        PLI.rotation_euler = (0, -math.pi / 2 + 0.25, 0)
        if f >= K['teeth'] + 2:   # the tooth flies, with a sparkle
            tt = (f - K['teeth'] - 2) / 26
            if tt <= 1:
                TOOTH.hide_render = False
                TOOTH.location = mouthp + Vector((0.2 * tt + 0.05, -0.5 - 0.6 * tt, 0.35 + 1.1 * tt - 1.9 * tt * tt))
                TOOTH.rotation_euler = (tt * 9, tt * 6, 0); TOOTH.scale = (1.3,) * 3
                for k, sp in enumerate(sparks):
                    a = k * math.pi / 3; rr = 0.1 + 0.3 * tt
                    sp.hide_render = tt > 0.45; sp.location = mouthp + Vector((rr * math.cos(a), -0.32, 0.12 + rr * math.sin(a))); sp.scale = (1.5 * (1 - tt * 2),) * 3
    else:
        tool = LAN
        lift = E(f, K['blood'] - 8, K['blood'] + 6)
        ik(barb, 'L', Vector((p[0] + 0.3, p[1] - 0.3, 1.25 + 0.5 * lift)), pole=(-0.5, 0.4, -1))
        LAN.rotation_euler = (0, 0, 0)
        BOWL.hide_render = False
        BOWL.parent = barb.hand['R']; BOWL.location = (0, -0.05, -0.12); BOWL.rotation_euler = (0, 0, 0)
        ik(barb, 'R', Vector((p[0] + 0.2, p[1] - 0.35, 1.0)), pole=(0.6, 0.3, -1))
    for o in (SCIS, PLI, LAN): o.hide_render = (o is not tool)
    shotcam(f, S['B'], S['C'], [(0, (RX + 0.9, -4.8, 1.75), (RX + 0.1, 1.2, 1.15), 26), (0.4, (RX + 0.1, -3.2, 1.6), (RX - 0.4, 0.95, 1.3), 28),
                               (0.6, (RX - 1.3, -2.3, 1.55), (RX - 0.5, 0.95, 1.4), 30), (0.82, (RX + 0.4, -2.3, 1.5), (RX - 0.25, 0.85, 1.3), 30),
                               (1, (RX + 0.5, -2.25, 1.45), (RX - 0.1, 0.85, 1.25), 30)], focus=(cx - 0.2, cy, 1.4), fstop=2.4)

def shot_C(f):  # the patient squeezes the staff; his arm bulges
    cx, cy = room_patient(f)
    sq = (0.5 + 0.5 * math.sin((f - K['squeezed']) * 0.55)) * E(f, K['squeezed'] - 4, K['squeezed'] + 10)
    bul = E(f, K['bulge'] - 12, K['bulge'] + 4)
    pose(cust, (cx, cy + 0.05, 0.0), 0, sit=True, mouth='flat' if f < K['bulge'] - 6 else 'open', brow=0.6 + 0.4 * sq, blink=max(blinkv(f, 2), 0.7 * sq),
         head=(0.35, 0.05), arms={'L': (0.55, 0.15, 0.95), 'R': (0.4, 1.1, 0.1)}, bob=0.01 * sq)
    rest_hands(cust, cx, cy, 'L')
    hand = Vector((cx + 0.58, cy - 0.22, 1.02))
    ik(cust, 'R', hand, pole=(0.3, 0.6, -1))
    STAFF.location = (hand.x + 0.025, hand.y + 0.01, 0)
    th = 1 + 0.25 * sq + 0.55 * bul
    for side_obj in [o for o in cust.sh['R'].children_recursive if o.type == 'MESH']:
        side_obj.scale = (th, th, 1)
    BOWL.parent = None; BOWL.hide_render = False; BOWL.location = (hand.x - 0.05, hand.y - 0.45, 0.2); BOWL.rotation_euler = (0, 0, 0)
    show(barb, True); pose(barb, (cx - 1.3, cy + 0.9, 0), heading(0.5, -1), mouth='smile', blink=blinkv(f, 3), arms={'L': (0.9, 0.1, 1.4), 'R': (0.2, 0.1, 0.3)})
    LAN.hide_render = False; SCIS.hide_render = True; PLI.hide_render = True
    shotcam(f, S['C'], S['D'], [(0, (RX + 2.0, -1.3, 1.2), (cx + 0.65, cy - 0.25, 1.1), 32), (0.5, (RX + 1.6, -1.7, 1.3), (cx + 0.45, cy - 0.2, 1.2), 31),
                               (1, (RX + 1.0, -2.0, 1.4), (cx + 0.25, cy - 0.1, 1.3), 30)], focus=(cx + 0.55, cy - 0.25, 1.1), fstop=2.0)

def shot_D(f):  # bandages hung on the pole outside; the wind winds them into a spiral; it becomes the sign
    show(barb, True)
    painted = f >= K['spinning'] - 4
    OPOLE.hide_render = painted; PPOLE.hide_render = not painted; PBASE.hide_render = not painted
    for o in RIB: o.hide_render = painted
    if painted: PPOLE.rotation_euler.z = -(f - K['spinning']) * 0.1
    gust = E(f, K['wind'] - 2, K['wind'] + 8) * (1 - E(f, K['twisted'] + 6, K['twisted'] + 20))
    wrap = E(f, K['twisted'], K['spiral'] + 22)
    if not painted: ribbons(f, wrap, 1.0 + 2.5 * gust, gust)
    puff_at(f, K['spinning'] - 10, (PX, PY - 0.1, 1.3), 9, 1.0, 18)
    # leaves blow through on the gust
    for k, lf in enumerate(leaves):
        t0 = K['wind'] - 6 + k * 2; tt = (f - t0) / 34
        lf.hide_render = not (0 <= tt <= 1)
        if 0 <= tt <= 1:
            lf.location = (PX - 2.6 + (k % 5) * 0.6 + 0.3 * math.sin(tt * 6 + k), PY - 4 + 9 * tt, 0.4 + (k % 4) * 0.5 + 0.6 * math.sin(tt * 5 + k))
            lf.rotation_euler = (tt * 12 + k, tt * 8, tt * 5)
    # barber: comes out, hangs up the strips, holds his coif in the gust, then admires the pole
    bp = (PX - 0.75, PY + 0.55, 0)
    if f < K['hung'] - 6:
        p = walk_to(barb, f, S['D'] - 10, K['hung'] - 6, (MX + 3.9, 2.5, 0), bp, mouth='smile', blink=blinkv(f, 3))
    else:
        face = heading(0.9, -0.5) if f < K['spinning'] else heading(-0.4, -1)
        arms = {'L': (0.1, 0.15, 0.2), 'R': (0.1, 0.15, 0.2)}
        mouth = 'smile'
        if f < K['wind'] - 2:
            pose(barb, bp, face, mouth=mouth, blink=blinkv(f, 3), head=(0, -0.25)); ik(barb, 'R', Vector((PX - 0.08, PY, 2.25)), pole=(0.5, 0.5, -1))
        elif f < K['spinning'] - 6:
            pose(barb, bp, face, mouth='open', brow=0.8, blink=blinkv(f, 3), head=(0, -0.2), lean=-0.08 * gust)
            ik(barb, 'L', Vector(bp) + Vector((-0.1, 0.05, 1.98)), pole=(-0.6, 0.2, -1)); ik(barb, 'R', Vector(bp) + Vector((0.12, 0.05, 1.98)), pole=(0.6, 0.2, -1))
        else:
            th = E(f, K['spinning'] + 8, K['spinning'] + 18)
            pose(barb, bp, face, mouth='grin', blink=blinkv(f, 3), arms={'R': (0.1 + 2.0 * th, 0.4, 1.6 * th), 'L': (0.2, 0.2, 0.4)})
    # the hanging sign swings on 'sign'
    HS['sign'].rotation_euler = (0.25 * math.sin((f - K['sign']) * 0.35) * math.exp(-max(0, f - K['sign']) / 30) if f > K['sign'] else 0.03 * math.sin(f * 0.1), 0, 0)
    for i, wk in enumerate(walkers):
        show(wk, True); walk_to(wk, f, S['D'] - 60, S['E'] + 80, (MX - 1.6 - i * 0.8, 26 - i * 6, 0), (MX - 1.6 - i * 0.8, 10 - i * 6 if i else 40, 0), blink=blinkv(f, 6 + i))
    shotcam(f, S['D'], S['E'], [(0, (MX + 0.9, -3.6, 1.55), (PX - 0.1, PY + 0.6, 1.6), 26), (0.35, (MX + 1.5, -2.6, 1.5), (PX - 0.3, PY, 1.7), 28),
                               (0.65, (MX + 2.3, -2.2, 2.1), (PX - 0.35, PY + 0.3, 1.9), 29), (1, (MX + 1.7, -1.4, 2.6), (PX + 0.1, PY + 2.4, 2.75), 26)],
            focus=(PX, PY, 1.7), fstop=2.2)

def shot_E(f):  # 1745: barbers and surgeons part ways; the barber keeps the pole
    PPOLE.hide_render = False; PBASE.hide_render = False; PPOLE.rotation_euler.z = -(f - K['spinning']) * 0.1
    show(barb, True); show(surg, True)
    door = (MX + 3.4, 2.4, 0)
    sp0 = (MX + 2.4, 2.0, 0); bp0 = (MX + 2.4, 1.1, 0)
    if f < K['split']:
        t = (f - S['E'])
        pose(surg, sp0, heading(-0.3, -1), mouth='flat', blink=blinkv(f, 4), arms={'L': (0.1, 0.1, 0.3)}, head=(-0.4, 0))
        pose(barb, bp0, heading(0.3, -1), mouth='flat', blink=blinkv(f, 3), head=(0.4, 0))
    else:
        # back to back, then they walk apart: surgeon to his own shop across the street, barber to the pole
        walk_to(surg, f, K['split'], K['split'] + 70, sp0, (MX - 2.4, 5.5, 0), mouth='flat', blink=blinkv(f, 4), arms={'L': (0.1, 0.1, 0.3)})
        if f < K['kept'] - 4:
            walk_to(barb, f, K['split'] + 2, K['kept'] - 4, bp0, (PX - 0.45, PY - 0.05, 0), mouth='smile', blink=blinkv(f, 3))
        else:
            hp = (PX - 0.45, PY - 0.05, 0)
            pose(barb, hp, heading(0.95, 0.1), mouth='grin', blink=1.0 if f > K['kept'] + 6 else 0.0, head=(0.3, 0.15))
            ik(barb, 'L', Vector((PX - 0.06, PY - 0.09, 1.25)), pole=(-0.7, 0, -1)); ik(barb, 'R', Vector((PX - 0.06, PY + 0.09, 1.1)), pole=(0.7, 0, -1))
    shotcam(f, S['E'], S['F'], [(0, (MX + 0.2, -3.6, 1.55), (MX + 2.4, 1.5, 1.35), 30), (0.5, (MX - 0.2, -4.8, 1.65), (MX + 1.4, 0.0, 1.35), 26),
                               (1, (MX + 0.6, -3.4, 1.6), (PX - 0.6, PY - 0.2, 1.3), 28)], focus=None, fstop=2.6)

def shot_F(f):  # America adds blue; the customer finds out what the stripes really are
    rwb = f >= K['blue'] - 3
    for c in HM['cores'].values(): c.hide_render = True
    HM['cores']['rwb' if rwb else 'rw'].hide_render = False; spin_cores(f)
    for c in [HM['flag'], *HM['flag'].children_recursive]: c.hide_render = False
    pw = Vector((6.55, 2.25, 2.0))
    puff_at(f, K['blue'] - 9, (6.4, 2.25, 2.0), 9, 0.7, 16)
    show(abarb, True)
    th = E(f, K['blue'] + 6, K['blue'] + 16) * (1 - E(f, K['so'] + 10, K['so'] + 24))
    pose(abarb, (6.15, 3.3, 0.15), heading(-1, -0.45), mouth='grin', blink=blinkv(f, 7), arms={'R': (0.2 + 2.1 * th, 0.35, 1.7 * th), 'L': (0.1, 0.15, 0.3)})
    show(cust, True); cust.hat.hide_render = False; cust.hair.hide_render = True
    a, b = (4.95, 7.0, 0.15), (5.25, 1.55, 0.15)
    if f < K['spin2'] - 6:
        walk_to(cust, f, K['so'] - 30, K['spin2'] - 6, a, b, blink=blinkv(f, 1))
    else:
        gross = E(f, K['bandage'] - 4, K['bandage'] + 6)
        look = E(f, K['spin2'] - 6, K['spin2'] + 6)
        h0 = heading(1.3, 0.7); h1 = heading(-1.55, -4.95); dh = (h1 - h0 + math.pi) % (2 * math.pi) - math.pi
        pose(cust, b, h0 + dh * gross, head=(0, -0.35 * look * (1 - gross) + 0.12 * gross),
             mouth='flat' if f < K['bandage'] - 4 else 'frown', brow=0.4 + 0.6 * gross, blink=blinkv(f, 1),
             arms={'L': (0.9 * gross, 0.1, 1.6 * gross), 'R': (0.1, 0.12, 0.15)}, lean=0.06 * gross)
    for i, m in enumerate(moderns):
        show(m, True); walk_to(m, f, S['F'] - 50, S['END'] + 50, (-5.6, 30 - i * 9, 0.15), (-5.6, 2 - i * 9, 0.15), blink=blinkv(f, 5 + i))
    shotcam(f, S['F'], S['END'], [(0, (4.6, -1.2, 3.3), (6.4, 2.2, 3.7), 26), (0.25, (4.4, -1.5, 2.2), (6.4, 2.25, 2.1), 28), (0.55, (4.3, -1.3, 1.65), (6.3, 2.0, 1.9), 28),
                                 (1, (3.7, -3.4, 1.75), (5.9, 2.2, 1.85), 28)], focus=(5.3, 1.6, 1.7), fstop=2.2)

SHOTS = [('A', shot_A), ('B', shot_B), ('C', shot_C), ('D', shot_D), ('E', shot_E), ('F', shot_F)]
def frame(f):
    hide_all(); BOWL.parent = None
    for R in CAST:
        for o in R.sh['R'].children_recursive:
            if o.type == 'MESH': o.scale = (1, 1, 1)
    STAFF.location = (HR['chair'][0] + 0.95, HR['chair'][1] - 0.25, 0)
    names = [n for n, _ in SHOTS]
    for i, (n, fn) in enumerate(SHOTS):
        nxt = S[names[i + 1]] if i + 1 < len(names) else S['END'] + 1
        if S[n] <= f < nxt: fn(f); break

if __name__ == '__main__':
    sc = bpy.context.scene
    for f in FRAMES:
        p = os.path.join(outdir, 'f%05d.png' % f)
        if os.path.exists(p): continue
        sc.frame_set(f); frame(f); bpy.context.view_layer.update()
        sc.render.filepath = p; bpy.ops.render.render(write_still=True); print('frame', f, flush=True)
