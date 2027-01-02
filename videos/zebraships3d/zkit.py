# "Why warships were painted like zebras" in the Blender look of the popcorn Short: the dazzle ships, submarine, periscope, gull, fish and the cast. Import after setting BLIGHT.
# Sea, sky, clouds, splashes, wipes and the ink made of geometry come from rubberduck3d/rkit.py; no Freestyle line pass is used, so no line can blink. No scipy here.
import os, sys
_Z = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(1, os.path.join(_Z, "..", "barber3d")); sys.path.append(os.path.join(_Z, "..", "rubberduck3d"))
import look as _LK
_LK.PRESETS["zday"] = dict(top="#1668e0", mid="#48aaf6", hor="#d8f4ff", gnd="#1fb0c8", sun=(.42, .80, -.60), col="#fff2d8", tint=(1.05, 1., .93), k=1.)
_LK.PRESETS["zstudio"] = dict(top="#2a3a68", mid="#3a5088", hor="#54709c", gnd="#2a2a48", sun=(.50, .72, -.60), col="#ffe6bc", tint=(1.08, .99, .86), k=1.)
_LK.PRESETS["zsub"] = dict(top="#10221f", mid="#16322e", hor="#1c403a", gnd="#10201e", sun=(.36, .80, -.54), col="#e2fff0", tint=(1.0, 1.02, .94), k=1.)
_LK.PRESETS["zlib"] = dict(top="#1c1a44", mid="#2a2660", hor="#3a3478", gnd="#1c1a38", sun=(-.44, .76, -.58), col="#ffdca6", tint=(1.09, .98, .82), k=1.)
from cast3d import _bvh; from char3d import _ink_hull_mat; from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx, _knob, _grp, _face, _wide, _big
N = 1305
def ctex(name, size, fn):
    """painted once per size and version, then taken from disk"""
    p = os.path.join(P.OUT, f"zb_{name}.png"); return p if os.path.exists(p) and not os.environ.get("REPAINT") else tex("zb_" + name, size, fn)
# ================================================================ dazzle patterns: fn(u, z) in metres along the side (0 = middle of the ship) and above the water -> index into the palette
tri = lambda x: np.abs((x % 1.) * 2 - 1)
band = lambda x, w: (np.floor(x / w) % 2).astype(int)
ZW = .66; ZIG = lambda z: .58 * tri((z - .20) / 1.30)                      # the zigzag at both ends
STRIPE = 12                                                               # number of the stripe that is painted last
def zebra(u, z):
    a = np.abs(u); k = np.floor((a + ZIG(z)) / ZW); r = (k % 2 == 0).astype(int)
    m = band(a * .80 + z * .95, .60); r = np.where(a < 5.2 - .55 * z, m, r); m2 = band(z * 1.0 - a * .62 + 8, .52); return np.where(a < 2.1 + .35 * z, m2, r)
def zebra0(u, z): a = np.abs(u); k = np.floor((a + ZIG(z)) / ZW); return np.where((k == STRIPE) & (u > 0) & (z < 9), 0, zebra(u, z))
def pblue(u, z): r = band(u * .75 + z * 1.1, .95) * 2; return np.where(band(u * .42 - z * .9 + 20, 1.5) == 1, r, np.where(r == 2, 1, 0))
def pgreen(u, z): q = np.hypot(u - 6, (z + 2.5) * 1.5); r = band(q, 1.0); r = np.where(u < .6 + .7 * z, 2 * band(np.hypot(u + 7, (z + 1.5) * 1.4), .85), r); return r
def porange(u, z): r = band(np.abs(u - 1.5) + ZIG(z) * 1.6, 1.05); return np.where((np.abs(u - 4.2 - .5 * z) < .75) | (np.abs(u + 6 + .7 * z) < .6), 2, r)
def pwave(u, z): return (np.floor((z + .42 * np.sin(u * 1.05)) / .50) % 3).astype(int)
def pcheck(u, z): a = np.floor((u + z * .8) / 1.35); b = np.floor((u - z * 1.3) / 1.6); return ((a + b) % 2 + ((a % 5) == 2) * 1).astype(int).clip(0, 2)
BLK, WHI = "#262033", "#fffaf0"
PAT = dict(zebra=(zebra, (WHI, BLK)), zebra0=(zebra0, (WHI, BLK)), blue=(pblue, (WHI, BLK, "#2f7fe8")), green=(pgreen, (WHI, BLK, "#2fae7a")), orange=(porange, (WHI, "#2b3f86", "#ff8a2a")), wave=(pwave, (WHI, "#5aa8f0", BLK)), check=(pcheck, ("#d9ecff", BLK, "#3a66c8")))
UW, ZH = 24., 9.                                                           # the texture covers u = -12..12, z = 0..9
def ptex(key, w=4096):
    def fn(d, S):
        f, pal = PAT[key]; W_, H_ = S; ss_ = 2; c = np.array([[int(q[i:i + 2], 16) for i in (1, 3, 5)] for q in pal], "f4"); out = np.zeros((H_, W_, 3), "f4")
        for a in range(ss_):
            for b in range(ss_):
                u = ((np.arange(W_) + (a + .5) / ss_) / W_ - .5) * UW; z = (1 - (np.arange(H_) + (b + .5) / ss_) / H_) * ZH; U_, Z_ = np.meshgrid(u.astype("f4"), z.astype("f4")); out += c[f(U_, Z_)]
        d._image.paste(Image.fromarray((out / ss_ ** 2 + .5).astype("uint8")))
    return ctex(f"p_{key}_{w}", (w, int(w * ZH / UW)), fn)
SHD = (.58, .56, .86)
def pmat(key, w=2048): return T.toon("zb_" + key, "#ffffff", tex=ptex(key, w), shadow=SHD, ao=False, grad=.5)
def wipemat(name, ta, tb, au, av, wob=.10, col=None):
    """two paintings of the same surface; where au * u + av * z (metres) + a little wobble < knob the second one shows. Returns material, knob"""
    m = T.toon(name, "#ffffff", tex=ta, shadow=SHD, ao=False, grad=.5); N_, L = m.node_tree.nodes, m.node_tree.links; M_ = lambda op, a, b=None: T._math(N_, L, op, a, b); im = next(n for n in N_ if n.bl_idname == "ShaderNodeTexImage"); to = im.outputs[0].links[0].to_socket
    i2 = N_.new("ShaderNodeTexImage"); i2.image = bpy.data.images.load(tb, check_existing=True); uv = N_.new("ShaderNodeUVMap"); sp = N_.new("ShaderNodeSeparateXYZ"); L.new(uv.outputs[0], sp.inputs[0]); u = M_("MULTIPLY", M_("SUBTRACT", sp.outputs["X"], .5), UW); z = M_("MULTIPLY", sp.outputs["Y"], ZH)
    w = M_("ADD", M_("MULTIPLY", M_("SINE", M_("ADD", M_("MULTIPLY", z, 7. * abs(au) + .01), M_("MULTIPLY", u, 7. * abs(av)))), wob), M_("MULTIPLY", M_("SINE", M_("ADD", M_("MULTIPLY", z, 17. * abs(au) + .01), M_("MULTIPLY", u, 15. * abs(av)))), wob * .5)); t = M_("ADD", M_("ADD", M_("MULTIPLY", u, au), M_("MULTIPLY", z, av)), w); kn = N_.new("ShaderNodeValue"); kn.outputs[0].default_value = -99
    mr = N_.new("ShaderNodeMapRange"); L.new(M_("SUBTRACT", kn.outputs[0], t), mr.inputs[0]); mr.inputs[1].default_value = -.008; mr.inputs[2].default_value = .008; c = T._mix(N_, L, im.outputs[0], i2.outputs[0], mr.outputs[0]); L.new(c, to); return m, kn.outputs[0]
def plain(key, col): return ctex(f"c_{key}_{col[1:]}", (64, 64), lambda d, S: d.rectangle((0, 0, *S), fill=col))
# ================================================================ the ship: both ends alike, + x = its bow, water line z = 0, deck about z = 2
LB = lambda u: 9.1 + 1.0 * np.maximum(u, 0) ** 1.2                          # half length at height share u
ZT = lambda s: 2.0 + .75 * np.abs(s) ** 3                                   # edge of the deck
def HW(s, u): return 1.95 * (.80 + .20 * np.clip(u, 0, 1)) * np.maximum(0, 1 - np.abs(s) ** 2.5) ** .85 + .03
_S = np.linspace(0, 1, 400); _x, _y = _S * LB(1.), HW(_S, 1.); _ARC = np.concatenate([[0], np.cumsum(np.hypot(np.diff(_x), np.diff(_y)))])
def s2u(s): return float(np.sign(s) * np.interp(abs(s), _S, _ARC))
def u2s(u): return float(np.sign(u) * np.interp(abs(u), _ARC, _S))
def side(u, z, sg=-1, off=0.):
    """point on the ship's side (ship's own metres) at pattern place u, height z; off = distance from the plate; returns point, normal"""
    def p(s, z): q = z / ZT(s); return V((s * LB(q), sg * HW(s, q), z))
    s = u2s(u); a = p(s, z); n = (p(s + .004, z) - p(s - .004, z)).cross(p(s, z + .02) - p(s, z - .02)).normalized(); n = n if n.y * sg > 0 else -n; return a + n * off, n
def uvs(o, off=(0, 0, 0)):
    """planar uv in ship metres; faces that look along the ship carry the picture on round the corner"""
    me = o.data; lay = me.uv_layers.active or me.uv_layers.new(); uv = lay.data; off = V(off)
    for p in me.polygons:
        for li in p.loop_indices: v = me.vertices[me.loops[li].vertex_index].co + off; n = p.normal; e = (v.y + 1.2) * (1 if n.x > 0 else -1) if abs(n.x) > .72 else 0; uv[li].uv = ((v.x + e) / UW + .5, v.z / ZH)
DECKM = T.toon("zb_deck", "#ffffff", tex=P.planks("zb_deckp", "#d9a066", "#8f5c3c", 9, joints=True, size=1024, seed=7), shadow=(.60, .50, .80)); BOOT = T.toon("zb_boot", "#b8323e", shadow=(.60, .46, .74), ao=False, grad=.4); RAILM = T.toon("zb_rail", "#fff4e2", shadow=(.70, .68, .92), ao=False); BLKM = T.toon("zb_blk", "#3a3350", shadow=(.60, .56, .80), ao=False)
WINS = lambda: T.toon("zb_win", "#ffffff", tex=ctex("wins", (1024, 200), _wins), shadow=(.66, .66, .90), ao=False)
def _wins(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#3a3350")
    for i in range(6): x = w * (i + .5) / 6; a = w * .066; d.rounded_rectangle((x - a, h * .16, x + a, h * .84), 16, fill="#8fd8ff"); d.polygon([(x - a * .6, h * .74), (x - a * .1, h * .74), (x + a * .5, h * .26), (x, h * .26)], fill="#dff6ff")
class Ship:
    """root = middle of the water line. mat = dazzle material. s.guns = turrets. rails=False for far away"""
    def __init__(s, name, mat, ol=.030, rails=True, n=49, guns=True):
        s.n = name; e = s.root = _em(name); st = np.sin(np.linspace(-1, 1, n) * math.pi / 2); vz = [None, 0., .18, .40, .62, .82, 1.]; bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); G = []
        for a in st:
            row = []
            for sg in (-1, 1):
                q_ = []
                for k in vz: z = -1.1 if k is None else .22 + (ZT(a) - .22) * k; u = z / ZT(a); q_.append(bm.verts.new((a * LB(u), sg * HW(a, u), z)))
                row.append(q_)
            G.append(row)
        for i, (p, q) in enumerate(zip(G, G[1:])):
            for j in (0, 1):
                for k in range(len(vz) - 1):
                    vs = (p[j][k], q[j][k], q[j][k + 1], p[j][k + 1]); fc = bm.faces.new(vs if j == 0 else vs[::-1]); fc.material_index = 1 if k == 0 else 0; fc.smooth = True; us = {p[j][k]: s2u(st[i]), p[j][k + 1]: s2u(st[i]), q[j][k]: s2u(st[i + 1]), q[j][k + 1]: s2u(st[i + 1])}
                    for l in fc.loops: l[uvl].uv = (us[l.vert] / UW + .5, l.vert.co.z / ZH)
            fc = bm.faces.new((p[0][-1], q[0][-1], q[1][-1], p[1][-1])); fc.material_index = 2
            for l in fc.loops: l[uvl].uv = (l.vert.co.x / 2., l.vert.co.y / 2.)
        for row, r in ((G[0], 1), (G[-1], -1)): vs = [*row[0], *row[1][::-1]]; fc = bm.faces.new(vs[::r]); fc.material_index = 3; [setattr(l[uvl], "uv", (.02 if r > 0 else .98, l.vert.co.z / ZH)) for l in fc.loops]
        bm.normal_update(); o = T.mesh_obj(name + "_hl", bm, [mat, BOOT, DECKM, BLKM], "noline", smooth=False); I(o, ol, e, True, 40); s.hull = o
        for p in o.data.polygons: p.use_smooth = p.material_index != 2
        def B(nm, sx, sy, sz, loc, m=mat, k=1.): q = box(f"{name}_{nm}", sx, sy, sz, loc, m); (uvs(q, loc) if m is mat else uvplane(q)); I(q, ol * .72 * k, e); return q
        B("dh", 7.6, 2.3, .95, (0, 0, 2.42))
        for g in (-1, 1):
            B(f"tw{g}", 1.7, 1.9, 1.55, (g * 2.55, 0, 3.62)); B(f"tp{g}", 2.0, 2.5, .72, (g * 2.60, 0, 4.72)); B(f"tb{g}", 2.05, 2.55, .34, (g * 2.60, 0, 4.76), WINS(), .7); B(f"tr{g}", 2.3, 2.8, .13, (g * 2.60, 0, 5.15))
            f_ = loft(f"{name}_fu{g}", [(0, 0, .52, .46), (0, 2.75, .50, .44)], mat, "noline", 28); f_.location = (g * .92, 0, 2.8); f_.rotation_euler = (0, 0, 0); uvs(f_, f_.location); I(f_, ol * .72, e); t = loft(f"{name}_ft{g}", [(0, 0, .56, .50), (0, .40, .56, .50)], BLKM, "noline", 28); t.location = (g * .92, 0, 5.35); I(t, ol * .7, e)
            m = tubes(f"{name}_ma{g}", [((g * 4.05, 0, 2.0), (g * 4.05, 0, 7.2)), ((g * 4.05, -.85, 6.2), (g * 4.05, .85, 6.2))], .065, BLKM, 8); m.parent = e
            if rails: r_ = tubes(f"{name}_ri{g}", [((g * 4.05, 0, 7.1), (g * 9.4, 0, 2.85)), ((g * 4.05, 0, 7.1), (0, 0, 6.2))], .016, INKT, 5); r_.parent = e
        s.guns = []
        for g in (-1, 1) if guns else ():
            t = _em(f"{name}_g{g}"); t.parent = e; t.location = (g * 5.45, 0, 2.02 + .12); b = lathe(f"{name}_gb{g}", [(0, 0), (.82, 0), (.80, .42), (.56, .62), (0, .64)], mat, "noline", 12); uvs(b, t.location); I(b, ol * .7, t)
            for y in (-.24, .24): c = rod(f"{name}_gr{g}{y}", V((g * .55, y, .34)), V((g * 1.75, y, .50)), .085, BLKM, c="noline"); I(c, ol * .45, t, False)
            s.guns.append(t)
        if rails:
            for g in (-1, 1):
                for sg in (-1, 1):
                    P_ = [V((a * (LB(1.) - .10), sg * (float(HW(a, 1.)) - .09), float(ZT(a)))) for a in (g * q for q in (.66, .73, .80, .86, .915, .955))]; h = .44
                    r_ = tubes(f"{name}_rl{g}{sg}", [(p + V((0, 0, h)), q + V((0, 0, h))) for p, q in zip(P_, P_[1:])] + [(p + V((0, 0, h * .5)), q + V((0, 0, h * .5))) for p, q in zip(P_, P_[1:])] + [(p - V((0, 0, .06)), p + V((0, 0, h))) for p in P_], .026, RAILM, 7); r_.visible_shadow = True; I(r_, .011, e, False)
        bpy.context.view_layer.update(); s.all = [e, *e.children_recursive]
    def funnel(s, g): return s.root.matrix_world @ V((g * .92, 0, 5.75))
    def hide(s, h=True): [setattr(o, "hide_render", h) for o in s.all]
def bakeship(sh, name):
    """the whole ship as one mesh; swap its paint per object with paintof()"""
    class _t: root = sh.root
    me = bake(_t, name); [bpy.data.objects.remove(o) for o in sh.all]; return me
def paintof(o, old, new):
    for sl in o.material_slots:
        if sl.material and sl.material.name == old.name: sl.link = "OBJECT"; sl.material = new
def flow(waves, U):
    """the same waves seen from a ship that runs with U metres a frame along + x"""
    return [(a, l, d, v - U * math.cos(D2(d)), p, k) for a, l, d, v, p, k in waves]
class BowWave:
    """white foam along both sides of a hull. set(f, dirn, k): dirn = +1 running to + x; k = strength 0..1"""
    def __init__(s, name, sea, ol=.028, R=1.):
        s.sea = sea; s.d = []; n, m = 90, 9; s.nm = n, m; F_ = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]
        for sg in (-1, 1): a = Dyn(f"{name}{sg}", n * m, [q if sg > 0 else q[::-1] for q in F_], FOAMM); b = Dyn(f"{name}i{sg}", n * m, [q[::-1] if sg > 0 else q for q in F_], HULLM); a.o.visible_shadow = b.o.visible_shadow = False; s.d.append((a, b, sg))
        s.ol = ol; s.objs = [q.o for a, b, _ in s.d for q in (a, b)]
    def set(s, f, dirn=1., k=1., M=None, U=.10, y0=0., x0=0., zf=None):
        n, m = s.nm; t = np.linspace(0, 1, n) ** 1.35; sx = dirn * (1.0 - 1.96 * t); X = sx * 9.35; ph = (X * dirn + U * f)
        w = (.16 + .62 * np.exp(-t * 3.2) * (1 - np.exp(-t * 40)) + .10 * np.sin(ph * 2.1) * np.exp(-t * 1.5) + .06 * np.sin(ph * 4.7 + 1)) * k; h = (.10 + .62 * np.exp(-((t - .035) / .055) ** 2) + .20 * np.exp(-t * 4.) + .05 * np.sin(ph * 3.3)) * k; w *= np.clip((1 - t) / .10, 0, 1) ** .5; h *= np.clip((1 - t) / .10, 0, 1) ** .5; hy = HW(np.clip(sx, -1, 1), .1)
        for a, b, sg in s.d:
            A_, B_ = [], []
            for j in range(m):
                q = math.pi * j / (m - 1); y = sg * (hy - .12 + (w + .12) * (1 - math.cos(q)) / 2); z = h * math.sin(q) ** .8 + .02 - .10 * (j == m - 1) - .10 * (j == 0); x_, y_ = X + x0, y + y0; zz = s.sea.h(x_, y_, f) if zf is None else zf(x_, y_); A_.append(np.stack([x_, y_, zz + z], 1)); e = s.ol; B_.append(np.stack([x_, y_ + sg * e * (-math.cos(q)) * 1., zz + z + e * (math.sin(q) + .2)], 1))
            a.set(np.stack(A_, 1).reshape(-1, 3)); b.set(np.stack(B_, 1).reshape(-1, 3)); a.o.hide_render = b.o.hide_render = k < .02
class Smoke:
    """round puffs from a funnel, drifting back. go(f, src, vel, k): k = how much smoke 0..1 (size), age decides everything else"""
    def __init__(s, name, n=22, col="#4a4260", ol=.030, life=64): m = soft("smk" + col[1:], col, shade=(.66, .62, .84), lo=-.1, hi=1.1); s.life = life; s.o = [I(blob(f"{name}{i}", (1, 1, .92), (0, 0, 0), m, "noline", i + 3, 18, 12), .055, e=False) for i in range(n)]; [setattr(o, "visible_shadow", False) for o in s.o]
    def go(s, f, src, vel, k=1., r0=.26, r1=1.15, kf=None, wind=None):
        """src(f0), vel(f0) are taken at the birth of a puff so that puffs keep their own way; kf(f0) = size at birth"""
        n = len(s.o); st = s.life / n
        for i, o in enumerate(s.o):
            c = math.floor((f / st - i) / n); b = (c * n + i) * st; t = f - b; u = t / s.life; q = random.Random(int(c * n + i) * 13 + 7); kk = kf(b) if kf else k; p = V(src(b)) + V(vel(b)) * t * (1 + .25 * q.uniform(-1, 1)) + V((q.uniform(-.25, .25), q.uniform(-.25, .25), 0)) * u * 1.6
            o.location = p; r = kk * lerp(r0, r1, u ** .7) * q.uniform(.85, 1.2) * min(1, t / 5) * (1 - ss((u - .72) / .28)); show(o, r if r > .01 else 0); o.rotation_euler = (0, 0, i * 1.7)
# ================================================================ submarine and periscope (made up, no marks)
SUBM = soft("zb_sub", "#5a7a78", shade=(.56, .58, .82), lo=0., hi=1.2, gloss=.35); SUBD = soft("zb_subd", "#3f5a5c", shade=(.56, .58, .82), lo=0., hi=1.2); BRASSM = sf("zbrass", "#f0b03a", gloss=.5); EYEL = soft("zb_eyel", "#4a6866", shade=(.56, .58, .82), lo=0., hi=1.2)
class Peri:
    """periscope with a curious eye, looks to -y at yaw 0; root = where it leaves the water; h = height of the eye"""
    def __init__(s, name, h=1.5, k=1., ol=.016):
        s.root = _em(name); e = s.e = _em(name + "e"); e.parent = s.root; s.h = h; I(rod(name + "p", V((0, 0, -1.6)), V((0, 0, h - .12)), .11, SUBM, c="noline"), ol, e, False); I(_cyl(name + "c", .155, .16, (0, 0, h - .55), SUBD), ol * .8, e, False)
        b = lathe(name + "b", [(0, -.26), (.15, -.25), (.19, -.18), (.235, .10), (.30, .20), (.30, .30), (.25, .30), (.25, .26), (0, .26)], SUBM, "noline", 36, smooth=False); b.rotation_euler = (math.pi / 2, 0, 0); b.location = (0, -.06, h); [setattr(p, "use_smooth", True) for p in b.data.polygons]; I(b, ol, e, False); s.eye = Eye(e, name + "y", (0, -.30, h), (.235, .12, .235), EYEL, ol * .9, 0., .44); t = _cyl(name + "t", .17, .10, (0, .05, h + .24), SUBD); I(t, ol * .7, e, False); s.root.scale = (k,) * 3; s.all = [s.root, *s.root.children_recursive]; s.k = k
    def put(s, p, yaw=0., up=1., tilt=0., nod=0.): s.root.location = V(p) - V((0, 0, (1 - up) * (s.h + .55) * s.k)); s.e.rotation_euler = (D2(nod), D2(tilt), D2(yaw))
    def act(s, lid=.25, look=(0, 0), ltilt=0.): s.eye.set(lid, look, ltilt)
class Sub:
    """surfaced submarine, bow to + x, about 9 long, deck at z = .42, tower with an open hatch at .hatch"""
    def __init__(s, name, ol=.026):
        e = s.root = _em(name); bm = bmesh.new(); n, m = 40, 20; R = []
        for i in range(n): a = -1 + 2 * i / (n - 1); r = .80 * (1 - abs(a) ** 2.8) ** .55 + .02; R.append([bm.verts.new((a * 4.6, r * math.cos(TAU * j / m), min(.42, r * .72 * math.sin(TAU * j / m)) - .06)) for j in range(m)])
        for p, q in zip(R, R[1:]): [bm.faces.new((p[j], p[(j + 1) % m], q[(j + 1) % m], q[j])) for j in range(m)]
        bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); I(T.mesh_obj(name + "h", bm, SUBM, "noline"), ol, e, False)
        ib(name + "dk", 6.6, .62, .07, (0, 0, .39), SUBD, ol * .5, e); t = loft(name + "tw", [(0, 0, .95, .50), (0, .95, .85, .46)], SUBM, "noline", 36); t.location = (-.2, 0, .40); I(t, ol * .8, e); I(torus(name + "rm", .44, .05, (-.05, 0, 1.36), (0, 0, 0), SUBD, c="noline", seg=36, rs=10), ol * .5, e, False); q = _cyl(name + "ho", .40, .02, (-.05, 0, 1.352), INKT); q.parent = e
        s.hatch = V((-.05, 0, 1.36)); I(rod(name + "g", V((1.9, 0, .4)), V((1.9, 0, .72)), .12, SUBD, c="noline"), ol * .5, e, False); I(rod(name + "g2", V((1.7, 0, .74)), V((2.9, 0, .88)), .07, SUBD, c="noline"), ol * .5, e, False); r_ = tubes(name + "wi", [((-.75, 0, 1.9), (4.3, 0, .45)), ((-.95, 0, 1.9), (-4.3, 0, .45)), ((-.85, 0, 1.3), (-.85, 0, 1.95))], .018, INKT, 5); r_.parent = e; s.all = [e, *e.children_recursive]
def subshape(name, mat, k=1.):
    """flat shape of a submarine seen from above, one point grid to be laid on the water: returns Dyn and its points (x, y)"""
    n, m = 60, 9; X, Y = [], []
    for i in range(n):
        a = -1 + 2 * i / (n - 1); r = .62 * max(0, 1 - abs(a) ** 2.8) ** .55 + .015; r = max(r, .62 * math.exp(-((a + .93) / .03) ** 2)); [(X.append(a * 4.6 * k), Y.append(r * k * (-1 + 2 * j / (m - 1)))) for j in range(m)]
    d = Dyn(name, n * m, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], mat); d.o.visible_shadow = False; return d, np.array(X), np.array(Y)
class Torpedo:
    """fat toy torpedo with sleepy eyes, nose to -y; root = its middle; about 1.5 long"""
    def __init__(s, name, ol=.014):
        e = s.root = _em(name); s.b = _em(name + "b"); s.b.parent = e; m = sf("zb_tor", "#ff9a2e", gloss=.45); m2 = sf("zb_tor2", "#e8443c", gloss=.45); g = lathe(name + "g", [*[(.265 * math.sin(a), -.30 - .46 * math.cos(a)) for a in (i * math.pi / 24 for i in range(12))], (.265, -.30), (.265, .35), (.22, .60), (.12, .80), (0, .82)], m, "noline", 40, smooth=True); g.rotation_euler = (-math.pi / 2, 0, 0); I(g, ol, s.b, False)
        for i, (y, r) in enumerate(((-.16, .272), (.42, .262))): t = torus(f"{name}r{i}", r - .016, .030, (0, y, 0), X90, m2, c="noline", seg=40, rs=8); t.parent = s.b
        s.p = _em(name + "p"); s.p.parent = s.b; s.p.location = (0, .88, 0); I(_cyl(name + "ph", .05, .10, (0, 0, 0), BLKM, X90), ol * .6, s.p, False)
        for i in range(3): w = T.ell(f"{name}pb{i}", (.075, .018, .15), (0, 0, 0), BRASSM, c="noline", seg=16, rings=10); a = TAU * i / 3; w.location = (.15 * math.sin(a), 0, .15 * math.cos(a)); w.rotation_euler = (.35, a, 0); I(w, ol * .6, s.p, False)
        for a in (0, 1): f_ = box(f"{name}f{a}", .05 if a else .74, .22, .74 if a else .05, (0, .62, 0), m2, .012); I(f_, ol * .7, s.b, False)
        s.ey = [Eye(s.b, f"{name}y{q}", (q * .112, -.50, .165), (.112, .085, .122), m, ol * .8, q * .25) for q in (-1, 1)]; [setattr(y.e, 'rotation_euler', (-.80, 0, q * .22)) for y, q in zip(s.ey, (-1, 1))]; s.mo = pline(name + "mo", [_on(.09 * math.sin(a), -.075 - .028 * math.cos(a), (0, -.30, 0), (.265, .46, .265), 1.02) for a in (lerp(-1.4, 1.4, i / 10) for i in range(11))], ol * .6); s.mo.parent = s.b; s.all = [e, *e.children_recursive]
    def put(s, p, yaw=0., pitch=0., k=1., spin=0., roll=0.): s.root.location = p; s.root.rotation_euler = (D2(pitch), 0, D2(yaw)); s.root.scale = (max(k, 1e-4),) * 3; s.p.rotation_euler = (0, spin, 0); s.b.rotation_euler = (0, D2(roll), 0)
    def act(s, lid=.5, look=(0, 0), ltilt=0.): [y.set(lid, look, ltilt if i else -ltilt) for i, y in enumerate(s.ey)]
from rkit import _on
class Fish:
    """round fish that stands up in the water, front to -y, about .8 high, water line at z = 0"""
    def __init__(s, name, col, belly="#fff0c8", ol=.013):
        e = s.root = _em(name); b = s.b = _em(name + "b"); b.parent = e; m = sf("zf" + col[1:], col, gloss=.4); w = sf("zfb" + belly[1:], belly); fi = sf("zff" + col[1:], "#" + "".join(f"{int(int(col[i:i + 2], 16) * .78):02x}" for i in (1, 3, 5)), gloss=.3)
        I(shape(name + "bd", m, lambda x, y, z: (x * .27 * (1 - .10 * z), y * .24, z * .46 + .12)), ol, b, False); I(shape(name + "bl", w, lambda x, y, z: (x * .19, y * .10 - .155, z * .28 - .06), 26, 16), ol * .4, b, False); s.ey = [Eye(b, f"{name}y{q}", (q * .125, -.185, .30), (.118, .080, .135), m, ol, q * .28) for q in (-1, 1)]
        lp = sf("zlip", "#ff7a86", gloss=.4); s.lp = _em(name + "lp"); s.lp.parent = b; s.lp.location = (0, -.255, .115); I(torus(name + "l", .042, .026, (0, 0, 0), X90, lp, c="noline", seg=24, rs=10), ol * .6, s.lp, False); q_ = _cyl(name + "lh", .036, .012, (0, .004, 0), T.flat("zb_mouth", "#6a1f33"), X90); q_.parent = s.lp
        I(shape(name + "tf", fi, lambda x, y, z: (x * .035, y * .15 + .10, (z * .5 + .5) * .20 * (1 - .5 * y) + .48), 20, 12), ol * .8, b, False); s.w = []
        for q in (-1, 1): g = _em(f"{name}w{q}"); g.parent = b; g.location = (q * .25, -.04, .06); I(shape(f"{name}f{q}", fi, lambda x, y, z, q=q: (q * (x * .11 + .09), y * .03, z * .075 * (1 + .5 * x) - .02), 18, 12), ol * .8, g, False); s.w.append((g, q))
        s.all = [e, *e.children_recursive]
    def put(s, p, yaw=0., k=1., tilt=0., nod=0.): s.root.location = p; s.root.rotation_euler = (0, 0, D2(yaw)); s.root.scale = (max(k, 1e-4),) * 3; s.b.rotation_euler = (D2(nod), D2(tilt), 0)
    def act(s, lid=.2, look=(0, 0), lips=1., flap=0., ltilt=0.): [y.set(lid, look, ltilt if i else -ltilt) for i, y in enumerate(s.ey)]; s.lp.scale = (lips, 1, lips); [setattr(g, "rotation_euler", (0, -q * flap, 0)) for g, q in s.w]
# ================================================================ the gull: stands with its feet at z = 0, front to -y; its body can be painted
GW = soft("zb_gullw", "#ffffff", shade=(.74, .78, .96), lo=-.1, hi=1.); GG = soft("zb_gullg", "#a9b6d2", shade=(.62, .64, .88), lo=0., hi=1.2); ORG = sf("zb_bill", "#ffa21f", gloss=.3)
class Gull:
    def __init__(s, name, ol=.012, stripes=False):
        e = s.root = _em(name); b = s.b = _em(name + "b"); b.parent = e; b.location = (0, 0, .16); s.K = None; m = GW
        if stripes: m, s.K = wipemat(name + "_m", plain("gull", "#ffffff"), ctex("gullst", (512, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#ffffff"), [d.polygon([(0, y), (128, y + 22), (256, y), (384, y + 22), (512, y), (512, y + 26), (384, y + 48), (256, y + 26), (128, y + 48), (0, y + 26)], fill=BLK) for y in range(-20, 512, 64)])), 0., -1., .10)
        o = shape(name + "bd", m, lambda x, y, z: (x * .155, y * .24 + .02 + .05 * z, z * .165 + .16 - .07 * max(0, y)), 34, 22); I(o, ol, b, False); h = s.h = _em(name + "h"); h.parent = b; h.location = (0, -.135, .36); o2 = shape(name + "hd", m, lambda x, y, z: (x * .118, y * .118, z * .125 + .05 - (z < 0) * .05), 30, 20); I(o2, ol, h, False)
        for q, z0, z1 in ((o, 0., .33), (o2, .0, .20)):
            lay = q.data.uv_layers.active or q.data.uv_layers.new()
            for l in q.data.loops: v = q.data.vertices[l.vertex_index].co; lay.data[l.index].uv = (.5 + math.atan2(v.x, -v.y) / TAU, (v.z - z0 + (.34 if q is o2 else 0)) / .56)
        s.ey = [Eye(h, f"{name}y{q}", (q * .056, -.083, .080), (.054, .040, .062), GW, ol * .8, q * .3, .42) for q in (-1, 1)]; I(shape(name + "bi", ORG, lambda x, y, z: (x * .038 * (1 - .45 * -min(0, y)), y * .10 - .165, z * .030 + .028 - .028 * max(0, -y) ** 2), 22, 14), ol * .8, h, False); s.w = []
        for q in (-1, 1): g = _em(f"{name}w{q}"); g.parent = b; g.location = (q * .135, .00, .22); I(shape(f"{name}wg{q}", GG, lambda x, y, z: (x * .030, y * .20 + .10, z * .095 * (1 - .45 * y) - .03 * y), 24, 14), ol * .9, g, False); s.w.append((g, q))
        t = tubes(name + "lg", [((q * .055, 0, .03), (q * .055, .01, .20)) for q in (-1, 1)] + [((q * .055, .01, .02), (q * .055 + d, -.075, .015)) for q in (-1, 1) for d in (-.03, 0, .03)], .0115, ORG, 6); t.parent = e; s.lg = t; s.all = [e, *e.children_recursive]
    def put(s, p, yaw=0., k=1., sq=1., roll=0., pitch=0.): s.root.location = p; s.root.rotation_euler = (D2(pitch), D2(roll), D2(yaw)); s.root.scale = (max(k, 1e-4) * sq ** -.5, max(k, 1e-4) * sq ** -.5, max(k, 1e-4) * sq)
    def act(s, lid=.2, look=(0, 0), yaw=0., nod=0., tilt=0., wing=0., ltilt=0., stretch=0.): s.h.rotation_euler = (D2(nod), D2(tilt), D2(yaw)); s.h.location = (0, -.135, .36 + stretch); [y.set(lid, look, ltilt if i else -ltilt) for i, y in enumerate(s.ey)]; [setattr(g, "rotation_euler", (0, -q * wing * 1.3, q * wing * .5)) for g, q in s.w]
class FlyGull:
    """gull on the wing, beak to + x"""
    def __init__(s, name, k=1.):
        e = s.root = _em(name); s.k = k; I(shape(name + "b", GW, lambda x, y, z: (x * .34, y * .115 * (1 - .3 * abs(x)), z * .115 * (1 - .3 * abs(x)) + .03 * x), 24, 14), .017, e, False); I(T.ell(name + "k", (.09, .038, .032), (.38, 0, .02), ORG, c="noline", seg=16, rings=10), .010, e, False); s.w = []; p = balls(name + "e", [((.24, q * .078, .05), (.022, .012, .026)) for q in (-1, 1)], INKT, 10, 8); p.parent = e
        for q in (-1, 1):
            a = _em(f"{name}w{q}"); a.parent = e; a.location = (.02, q * .06, .04); I(shape(f"{name}1{q}", GW, lambda x, y, z, q=q: (x * .125, q * (y * .21 + .20), z * .022), 20, 12), .014, a, False); c = _em(f"{name}v{q}"); c.parent = a; c.location = (0, q * .38, 0); I(shape(f"{name}2{q}", GG, lambda x, y, z, q=q: (x * .10 * (1 - .45 * y) - .06 * (y + 1), q * (y * .19 + .15), z * .018), 20, 12), .013, c, False); s.w.append((a, c, q))
        s.all = [e, *e.children_recursive]
    def put(s, p, yaw=0., f=0., flap=1., bank=0., rate=.42): s.root.location = p; s.root.rotation_euler = (D2(bank), 0, D2(yaw)); show(s.root, s.k); a = math.sin(f * rate) * flap; b = math.sin(f * rate - 1.0) * flap; [(setattr(g, "rotation_euler", (q * (.18 + .50 * a), 0, 0)), setattr(c, "rotation_euler", (q * (-.22 + .45 * b), 0, 0))) for g, c, q in s.w]
# ================================================================ cast (same clothes in every scene)
def stache(ch, col, k=1.6, dz=0., curl=.55):
    """the big moustaches of the admirals: two fat commas, ends turned up"""
    bv = _bvh(); m = soft("st" + col[1:] + ch.name, col, shade=(.60, .56, .74), lo=0., hi=1.2, gloss=.25)
    for q in (-1, 1):
        def fn(x, y, z, q=q): t = (x + 1) / 2; X = q * (.004 + t * .112 * k); Z = -RZ * (.30 + dz) - .012 * k * math.sin(math.pi * t) * 1.4 + curl * .085 * k * t ** 3; r = (.026 * (1 - t ** 2.2) + .007) * k; s = math.sqrt(max(0, 1 - x * x)) ** .0 ; f_ = bv.ray_cast(V((X, -1, max(-.18, Z))), V((0, 1, 0)))[0]; Y = (f_.y if f_ else -RY * .5) - .010; n_ = math.hypot(y, z); return (X, Y + y * r * .75, Z + z * r)
        _add(ch, shape(f"{ch.name}_st{q}", m, fn, 22, 26), .0085)
def beard(ch, col):
    it = [((.115 * math.sin(a), -RY * .62 * math.cos(a) - .055, -RZ * .93 - .040 * math.cos(a)), (.060, .052, .062)) for a in (lerp(-1.5, 1.5, i / 6) for i in range(7))]; _add(ch, balls(ch.name + "_brd", it, soft("bd" + col[1:], col, shade=(.70, .68, .88), lo=0., hi=1.2), 18, 12), .011)
def collar(ch, col="#ffd23f"):
    """gold shoulder pieces"""
    m = soft("epau" + col[1:], col, shade=(.70, .54, .56), lo=0., hi=1.2, gloss=.4)
    for q in (-1, 1): o = T.ell(f"{ch.name}_ep{q}", (.052, .044, .020), (q * .112, 0, .108), m, c="noline", seg=20, rings=10); o.rotation_euler = (0, q * .55, 0); o.parent = ch.torso; _hull(o, .008, taper=0.)
def zberet(ch, col="#c8323a"):
    m = soft("zber" + col[1:], col, shade=(.60, .48, .72), lo=0., hi=1.3, gloss=.15); z0 = RZ * .52; o = lathe(ch.name + "_br", [(0, .120), (RX * .60, .116), (RX * 1.15, .090), (RX * 1.30, .058), (RX * 1.20, .026), (RX * .97, .010), (RX * .96, -.012), (0, -.012)], m, "noline", 56, smooth=True)
    for v in o.data.vertices: q = ss((v.co.z - .005) / .03); v.co.z += -.20 * v.co.x * q; v.co.x += .035 * q
    o.location = (0, .012, z0); _add(ch, o, .012); t = rod(ch.name + "_brt", V((.03, .012, z0 + .105)), V((.045, .012, z0 + .150)), .010, m, c="noline"); _add(ch, t, .006)
def splots(ch, n=9, seed=3, cols=("#2f7fe8", "#ffb52e", "#e8443c", "#2fae7a", BLK)):
    """dabs of paint on the smock"""
    fr = _tor(ch); r = random.Random(seed)
    for i in range(n):
        x, z = r.uniform(-.075, .075), r.uniform(-.15, .10); o = T.ell(f"{ch.name}_sp{i}", (r.uniform(.010, .020), .004, r.uniform(.010, .022)), (x, fr(x, z) - .001, z), T.flat("zdab" + cols[i % len(cols)][1:], cols[i % len(cols)]), c="noline", seg=12, rings=8); o.parent = ch.torso; o.visible_shadow = False
from common import _tor
def sailor_cap(ch, col="#fbf8f0", band="#2f5fc4"):
    """round white sailor cap with a blue band, sits level on the crown"""
    m = soft(f"scap_{ch.name}", col, shade=(0.78, 0.78, 0.92), lo=0.0, hi=1.3); z = RZ * 0.60
    b = lathe(f"{ch.name}_scb", [(RX * 0.90, z - .045), (RX * 1.02, z - .045), (RX * 0.98, z + .085), (RX * 0.86, z + .085)], soft(f"scapb_{ch.name}", band), "noline", 40); b.location = (0, 0.012, 0); _add(ch, b)
    o = lathe(f"{ch.name}_sct", [(0, z + .08), (RX * 0.90, z + .08), (RX * 1.10, z + .13), (RX * 1.06, z + .17), (RX * 0.5, z + .20), (0, z + .205)], m, "noline", 40, smooth=True); o.location = (0, 0.012, 0); _add(ch, o)
def sleeves(ch, col):
    """blue sleeves with their own ink line, so that the arms stay visible in front of the dark stripes"""
    for k in ("uarmL", "farmL", "uarmR", "farmR", "elbowL", "elbowR"):
        src = ch.joint[k] if "elbow" in k else ch.seg[k]; R = 1. if "elbow" in k else None
        for tag, q, m in (("sl", 1.60, sf("zslv", col)), ("so", 2.45, None)):
            bm = bmesh.new(); bm.from_mesh(src.data)
            for v in bm.verts: v.co = V((v.co.x * q, v.co.y * q, v.co.z * (q if R else 1.)))
            if m is None: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
            o = T.mesh_obj(f"{src.name}_{tag}", bm, m or _ink_hull_mat(), "noline"); o.parent = src; o.visible_shadow = m is not None
def sailor1(name="s1", seed=3): a = Act(Char(name, shirt="#f4f0ff", hair="#d9702a", hair_style="none"), seed); hairdo(a.ch, "#d9702a", .40); sailor_cap(a.ch, band="#2f5fc4"); jumper(a.ch, "#2f5fc4"); sleeves(a.ch, "#3f86f0"); return a
def sailor2(name="s2", seed=8): a = Act(Char(name, shirt="#e8505a", hair="#3a2a24", hair_style="none", moustache=True), seed); hairdo(a.ch, "#3a2a24", .40); sailor_cap(a.ch, band="#8a2f3a"); return a
def captain(name="ca", seed=5): a = Act(Char(name, shirt="#24408f", hair="#f2eef8", hair_style="none"), seed); hairdo(a.ch, "#f2eef8", .34); peak_cap(a.ch, "#ffffff", "#24408f", "#1f1b2b", brass=True); beard(a.ch, "#f2eef8"); uniform(a.ch); return a
def wilkinson(name="nw", seed=2): a = Act(Char(name, shirt="#fff3dc", hair="#5a3420", hair_style="none", moustache=True), seed); hairdo(a.ch, "#5a3420", .42); zberet(a.ch); splots(a.ch); scarf(a.ch, "#24408f"); return a
def admiral(name="a1", mo="#f2eef8", k=1.55, seed=4, curl=.55): a = Act(Char(name, shirt="#24408f", hair=mo, hair_style="none"), seed); hairdo(a.ch, mo, .34); peak_cap(a.ch, "#24408f", "#ffc23a", "#1f1b2b", brass=True); uniform(a.ch); collar(a.ch); stache(a.ch, mo, k, 0., curl); return a
def subcap(name="uc", seed=6): a = Act(Char(name, shirt="#6a6f7c", hair="#c89a4a", hair_style="none", moustache=True), seed); hairdo(a.ch, "#c89a4a", .36); peak_cap(a.ch, "#f4f0e6", "#3a3f4c", "#1f1b2b", brass=False); scarf(a.ch, "#d8a53a"); return a
def crew(name="c1", shirt="#4a6a8f", cap="#2f3f5a", seed=7, moustache=False): a = Act(Char(name, shirt=shirt, hair="#4a3428", hair_style="none", moustache=moustache), seed); beanie(a.ch, cap, cap); return a
def fisher(name="fi", seed=9): a = Act(Char(name, shirt="#ffc02e", hair="#b8763a", hair_style="none", moustache=True), seed); hairdo(a.ch, "#b8763a", .36); felt_hat(a.ch, "#ffc02e", "#ffc02e"); return a
def prof1(name="p1", seed=3): a = Act(Char(name, shirt="#9a5a34", hair="#f4f2fa", hair_style="none"), seed); wildhair(a.ch, "#f4f2fa"); specs(a.ch); tie(a.ch, "#e2332f", bow=True); return a
def prof2(name="p2", seed=8): a = Act(Char(name, shirt="#2f7d62", hair="#b9b4c8", hair_style="none"), seed); beard(a.ch, "#b9b4c8"); hairdo(a.ch, "#b9b4c8", .60, -.70, .05, 1.05); tie(a.ch, "#ffc23a", bow=True); return a
# ================================================================ small props
def brush(name="br", L=.34, w=.07, paint=BLK, ol=.007):
    """flat paint brush: root = the hand, bristles to + y at .tip"""
    e = _em(name); I(rod(name + "h", V((0, -.05, 0)), V((0, L * .62, 0)), .013, sf("zbh", "#e8a24a", gloss=.3), c="noline"), ol, e, False); I(box(name + "f", w, .055, .030, (0, L * .66, 0), BRASSM, .006), ol, e, False); I(box(name + "b", w * .95, L * .26, .034, (0, L * .85, 0), sf("zbb" + paint[1:], paint), .010), ol, e, False); e["tip"] = L * .98; return e
def bucket_(name, col=BLK, r=.085, h=.15, ol=.008):
    """paint pot with a handle; root = the hand holding the handle"""
    e = _em(name); z = -h - .10; o = lathe(name + "b", [(0, 0), (r * .86, 0), (r, h), (r * .92, h), (r * .90, h - .02), (0, h - .02)], sf("zpot", "#cfd6e4", gloss=.4), "noline", 32); o.location = (0, 0, z); I(o, ol, e); p = _cyl(name + "p", r * .90, .012, (0, 0, z + h - .012), sf("zbb" + col[1:], col)); p.parent = e; d = [balls(name + "d", [((r * .93 * math.sin(a), -r * .93 * math.cos(a), z + h - .03 - l / 2), (.012, .010, l)) for a, l in ((-.5, .035), (.1, .055), (.55, .030))], sf("zbb" + col[1:], col), 10, 8)]; d[0].parent = e
    pline(name + "h", [V((r * .97 * math.cos(a), 0, z + h + (.10 + .0) * math.sin(a) * 1.0 - .0)) for a in (lerp(0, math.pi, i / 12) for i in range(13))], .006).parent = e; return e
def lifering(name, txt="1917", R=.36, r=.095, ol=.013):
    """white and red ring facing -y with the year on it, big enough to look through"""
    e = _em(name); o = torus(name + "t", R, r, (0, 0, 0), X90, sf("zring", "#fff8ee"), c="noline", seg=64, rs=16); o.data.materials.append(sf("zringr", "#e8443c"))
    for p in o.data.polygons: a = math.atan2(p.center.y, p.center.x); p.material_index = int(abs(((a / (math.pi / 2) + .5) % 1) - .5) > .33)
    I(o, ol, e, False)
    if txt:
        import PIL.ImageFont as IF
        def fn(d, S):
            im = d._image; w, h = S; f = IF.truetype(FONT, int(w * .115))
            for i, c in enumerate(txt):
                a = D2(-27 + 18 * i); q = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); ImageDraw.Draw(q).text((150, 150), c, font=f, fill="#24408f", anchor="mm"); q = q.rotate(-math.degrees(a), Image.BICUBIC); k = w * .5 * R / (R + r); im.paste(q, (int(w / 2 + k * math.sin(a) - 150), int(h / 2 - k * math.cos(a) - 150)), q)
    e["R"] = R; return e
def glyphs(name, txt, R, size, mat, y, span=18):
    """letters standing round the top of a ring"""
    e = _em(name)
    for i, c in enumerate(txt):
        cu = bpy.data.curves.new(name + str(i), "FONT"); cu.body = c; cu.font = bpy.data.fonts.load(FONT, check_existing=True); cu.size = size; cu.extrude = .008; cu.align_x = "CENTER"; cu.align_y = "CENTER"; t = bpy.data.objects.new(name + "t", cu); T.link(t, "noline"); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t); bpy.data.objects.remove(t); me.materials.clear(); me.materials.append(mat); o = bpy.data.objects.new(f"{name}{i}", me); T.link(o, "noline"); a = D2(span * (i - (len(txt) - 1) / 2)); o.location = (R * math.sin(a), y, R * math.cos(a)); o.rotation_euler = (math.pi / 2, a, 0); o.parent = e; o.visible_shadow = False
    return e
def teacup(name, ol=.007):
    """cup and saucer, root = bottom of the saucer; .cup tilts, .tea = surface"""
    e = _em(name); m = sf("zcup", "#ffffff", gloss=.4); g = sf("zcupb", "#4a8ff0"); I(lathe(name + "s", [(0, 0), (.055, 0), (.105, .020), (.108, .026), (.05, .012), (0, .012)], m, "noline", 32), ol, e, False); c = _em(name + "c"); c.parent = e; c.location = (0, 0, .014); I(lathe(name + "u", [(0, 0), (.032, 0), (.060, .040), (.070, .085), (.064, .085), (.055, .045), (0, .040)], m, "noline", 32, smooth=True), ol, c, False); r = torus(name + "b", .0665, .006, (0, 0, .066), (0, 0, 0), g, c="noline", seg=32, rs=6); r.parent = c; h = torus(name + "h", .026, .008, (.080, 0, .048), X90, m, c="noline", seg=20, rs=8); I(h, ol * .7, c, False); t = _cyl(name + "t", .0625, .006, (0, 0, .072), sf("ztea", "#c87a2e")); t.parent = c; return e, c, t
def anchor(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ (V(p) * a.ch.scale)
def handpos(a, s): bpy.context.view_layer.update(); return a.ch.hand_world(s)
def aimy(o, pos, d, face=(0, -1, 0)):
    """prop with + y along d, its flat side turned to `face` (a direction)"""
    d = V(d).normalized(); z = V(face) - d * V(face).dot(d); z = z.normalized() if z.length > 1e-4 else V((0, 0, 1)); o.location = pos; o.rotation_euler = Matrix((d.cross(z), d, z)).transposed().to_euler()
def noshadow(*L): [setattr(o, "visible_shadow", False) for o in L]
def blend(f, a, b, *v):
    """v[0] before a, v[1] after b"""
    return lerp(v[0], v[1], ss((f - a) / (b - a)))
def hl(a, s):
    """hand in the space the figure is parented to"""
    r = a.ch.root; return Matrix.LocRotScale(r.location, r.rotation_euler, r.scale) @ a.ch.hand[s].location
def ride(a, par):
    a.ch.root.parent = par; return a
class FSea(Sea):
    """sea seen from something that has already travelled .D metres along + x"""
    D = 0.
    def h(s, x, y, f): return Sea.h(s, x + s.D, y, f)
def reach(sh, tip, L):
    """hand point and direction for a tool of length L whose end is at tip, held by an arm that starts at sh"""
    d = (V(tip) - V(sh)).normalized(); return V(tip) - d * L, d

class Cover:
    """round clouds of one colour right in front of the lens that close (u 0 -> 1) or open (1 -> 0) the picture; call set(u) after cams()"""
    def __init__(s, name, col, col2, n=11, seed=3):
        r = random.Random(seed); s.e = _em(name); s.e.parent = cam; s.o = []; it = [(0, 0)] + [(.30 * math.cos(i * 2.39996) * math.sqrt(i / n) * 1.05, .52 * math.sin(i * 2.39996) * math.sqrt(i / n) * 1.1) for i in range(1, n)]
        for i, (x, z) in enumerate(it):
            o = T.ell(f"{name}{i}", (1, 1, .06), (0, 0, 0), selflit(name + str(i % 3 == 1), col2 if i % 3 == 1 else col), c="noline", seg=36, rings=10); _hull(o, .05, taper=0); o.parent = s.e; o.visible_shadow = False; s.o.append((o, x, z, .30 + r.uniform(0, .05), r.uniform(0, .35)))
        b = T.ell(name + "f", (2, 2, .02), (0, 0, -.09), selflit(name + "False", col), c="noline"); b.parent = s.e; b.visible_shadow = False; s.b = b
    def set(s, u):
        z = 12 / cam.data.lens * .5; s.e.location = (0, 0, -.5); s.e.scale = (z,) * 3
        for i, (o, x, y, r, d) in enumerate(s.o): k = eo(max(0, (u - d * .8)) / (1 - d * .8), 2); q = r * k * 1.5; o.location = (x * 1.75, y * 1.75, .013 * i); o.scale = (max(q, 1e-5) * 1.35, max(q, 1e-5) * 1.35, .05 if q > 1e-3 else 1e-5); [setattr(w, "hide_render", u <= 0) for w in (o, *o.children)]
        s.b.hide_render = u < .97
        if u > 0: cam.data.dof.aperture_fstop = 400      # everything sharp, or the discs at the lens turn to fog
class Iris:
    """black with a round hole in front of the lens; set(r, x, y): r = radius of the hole in half picture heights (0 = all black, > 1.3 = open)"""
    def __init__(s, name="iris", col="#120c1c", rim=None):
        n = 96; bm = bmesh.new(); a = [bm.verts.new((math.cos(TAU * i / n), math.sin(TAU * i / n), 0)) for i in range(n)]; b = [bm.verts.new((400 * math.cos(TAU * i / n), 400 * math.sin(TAU * i / n), 0)) for i in range(n)]; [bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n])) for i in range(n)]
        s.e = _em(name); s.e.parent = cam; m = selflit(name, col); s.o = T.mesh_obj(name + "o", bm, m, "noline", smooth=False); s.o.parent = s.e; s.o.visible_shadow = False; s.d = T.ell(name + "d", (1, 1, .01), (0, 0, -.004), m, c="noline"); s.d.parent = s.e; s.d.visible_shadow = False
    def set(s, r, x=0., y=0.):
        z = 12 / cam.data.lens * .5; s.e.location = (x * z, y * z, -.5); s.o.scale = (max(r, .004) * z,) * 2 + (1,); s.o.hide_render = r > 2.4; s.d.scale = (.02 * z, .02 * z, 1); s.d.hide_render = r > .008
        if r <= 2.4: cam.data.dof.aperture_fstop = 400
if os.environ.get("NOSH"): bpy.context.scene.eevee.use_shadows = False      # still quicker previews of movement only
def big_noshadow(lim=2.6):      # a room's shell and far things must not keep the light out
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o.type == "MESH" and max(o.dimensions) > lim: o.visible_shadow = False
def air_noshadow():      # smoke and flying gulls: no soft smudges on the hull
    for o in bpy.data.objects:
        if o.type == "MESH" and (o.name.startswith("fg") or o.name.startswith("sm")): o.visible_shadow = False
