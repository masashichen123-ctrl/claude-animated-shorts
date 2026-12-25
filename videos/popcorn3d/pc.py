# Popcorn Short in the Blender look of the pencil Short: shared pieces (popcorn, buckets, cinema seats, curtains). Import after setting BLIGHT.
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bubblewrap"))
from common import *; from common import _em, _hull, _cyl, _add, _tor
SH = (.62, .56, .78)
def sf(n, c, **k): return soft("pc_" + n, c, shade=(.66, .54, .72), lo=0., hi=1.2, **k)
KERN = soft("pc_kern", "#fff6dc", shade=(.86, .74, .66), lo=0., hi=1.1); BUTR = soft("pc_butter", "#ffcf45", shade=(.86, .62, .50), lo=0., hi=1.1)
RED = sf("red", "#e2332f", gloss=.25); WHT = soft("pc_white", "#fffaf0", shade=(.80, .74, .86), lo=0., hi=1.2); INKT = T.flat("limb_ink", INK)
def kernels(name, items, ol=.0055):
    """popped corn, one mesh: items = (position, size, seed)"""
    bm = bmesh.new()
    for p, s, sd in items:
        r = random.Random(sd); q = Euler((r.uniform(0, 6), r.uniform(0, 6), r.uniform(0, 6))).to_matrix()
        for i, (o, rad) in enumerate((((0, 0, 0), .60), ((.55, .1, .15), .50), ((-.45, .30, .1), .52), ((-.1, -.50, .25), .50), ((.05, .1, .62), .46), ((.1, -.05, -.52), .38))):
            b = T.bm_sphere(rad * s, 8, 6); vm = {v: bm.verts.new(V(p) + q @ (v.co + V(o) * s)) for v in b.verts}
            for fc in b.faces: g = bm.faces.new([vm[v] for v in fc.verts]); g.material_index = int(i == 5); g.smooth = True
            b.free()
    o = T.mesh_obj(name, bm, [KERN, BUTR], "noline"); _hull(o, ol, taper=.2); return o
def mound(name, r, h, s, seed=1, ol=.0055):
    """heap of popcorn on a disc of radius r, its foot at z = 0"""
    R = random.Random(seed); it = []; n = int(2.6 * (r / s) ** 2)
    for i in range(n):
        a = i * 2.39996; q = math.sqrt((i + .5) / n); it.append((V((q * r * .93 * math.cos(a), q * r * .93 * math.sin(a), h * (1 - q ** 2.2) + R.uniform(-.3, .3) * s)), s * R.uniform(.85, 1.15), seed * 100 + i))
    return kernels(name, it, ol)
def bucket(name, r0, r1, h, seg=40, ol=.008, stripes=10):
    o = lathe(name, [(0, 0), (r0, 0), (r1, h - .02), (r1 + .010, h - .015), (r1 + .010, h), (r1 - .006, h), (r1 - .02, h - .03), (0, h - .03)], RED, "noline", seg); o.data.materials.append(WHT)
    for p in o.data.polygons:
        a = math.atan2(p.center.x, -p.center.y) / math.tau * stripes + .5; p.material_index = 1 if p.center.z > h - .025 or math.floor(a) % 2 == 0 else 0
        p.use_smooth = False
    _hull(o, ol, taper=.2); return o
VELV = T.toon("pc_velv", "#d8302f", shadow=SH); VELD = T.toon("pc_velvd", "#a81f3a", shadow=SH); GOLDW = T.toon("pc_goldw", "#ffc23a", shadow=(.72, .52, .50))
def seat(name, x, y, z, w=.58):
    box(name + "b", w - .04, .11, .56, (x, y + .24, z + .57), VELV, .045, c=W); box(name + "p", w - .20, .03, .36, (x, y + .19, z + .58), VELD, .012, c=W)
    box(name + "s", w - .10, .46, .13, (x, y, z + .275), VELV, .04, c=W); box(name + "f", w - .12, .38, .20, (x, y + .02, z + .10), VELD, .01, c=W)
    for s in (-1, 1): box(f"{name}a{s}", .07, .46, .055, (x + s * w / 2, y + .02, z + .50), GOLDW, .02, c=W); box(f"{name}l{s}", .05, .36, .47, (x + s * w / 2, y + .04, z + .235), VELD, .01, c=W)
def drape(name, x0, x1, y, z0, z1, n=6, amp=.055, mat=None, hem=True):
    bm = bmesh.new(); nx, zs = n * 10, [0, .05, .10, .4, .7, 1]; G = [[bm.verts.new((lerp(x0, x1, i / nx), y + amp * math.sin(i / 10 * math.tau) * (1.1 - .3 * v), lerp(z0, z1, v))) for i in range(nx + 1)] for v in zs]
    for j in range(len(zs) - 1):
        for i in range(nx): q = bm.faces.new((G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i])); q.material_index = int(j == 1 and hem)
    return T.mesh_obj(name, bm, [mat or VELV, GOLDW], W)
def valance(name, x0, x1, y, z, drop, n):
    """swags of cloth with a gold edge"""
    w = (x1 - x0) / n
    for i in range(n):
        bm = bmesh.new(); m = 14; G = [[bm.verts.new((x0 + w * (i + k / m), y - .10 * math.sin(math.pi * k / m) - .04 * v, z - v * drop * (.45 + .55 * math.sin(math.pi * k / m)))) for k in range(m + 1)] for v in (0, .35, .7, .88, 1)]
        for j in range(4):
            for k in range(m): q = bm.faces.new((G[j][k], G[j + 1][k], G[j + 1][k + 1], G[j][k + 1])); q.material_index = int(j == 3)
        T.mesh_obj(f"{name}{i}", bm, [VELV, GOLDW], W)
def sconce(name, x, y, z):
    box(name + "p", .10, .04, .26, (x, y - .02, z), GOLDW, .015, c=W); o = lathe(name + "s", [(.05, 0), (.15, .20), (.14, .20), (.04, .01)], T.toon("pc_shade", "#fff0c0", shadow=(.95, .80, .6)), W, 24); o.location = (x, y - .13, z + .02)
    T.ell(name + "g", (.10, .10, .03), (x, y - .13, z + .21), T.flat("pc_glow", "#fff2a8", 1.4), c=W, seg=18, rings=8)
def fan_glow(name, x, y, z, r, a=.20):
    bm = bmesh.new(); c = bm.verts.new((x, y, z)); P_ = [bm.verts.new((x + r * math.cos(D2(20 + 140 * i / 16)), y, z + 1.3 * r * math.sin(D2(20 + 140 * i / 16)))) for i in range(17)]
    for i in range(16): bm.faces.new((c, P_[i], P_[i + 1]))
    o = T.mesh_obj(name, bm, T.flat("pc_fan", "#ffe08a", 1.0, a), "noline"); o.visible_shadow = False
def tag(o, on):
    for q in [o, *o.children_recursive]: q.hide_render = not on
def top_hat(ch, col="#3b2f52", band="#d8463c"):
    m = soft(f"toph_{ch.name}", col, shade=(0.55, 0.50, 0.75), lo=0.0, hi=1.4, gloss=0.4); z = RZ * 0.62
    o = lathe(f"{ch.name}_th", [(0, z), (RX * 1.28, z), (RX * 1.30, z + .02), (RX * 0.86, z + .035), (RX * 0.80, z + .20), (RX * 0.88, z + .36), (0, z + .37)], m, "chars", 40); o.location = (0, 0.012, 0); _add(ch, o)
    b = lathe(f"{ch.name}_thb", [(RX * 0.865, z + .037), (RX * 0.845, z + .095)], soft(f"tophb_{ch.name}", band), "chars", 40); b.location = (0, 0.012, 0); _add(ch, b, 0)
