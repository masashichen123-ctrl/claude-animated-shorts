# "The croissant is not French" in the Blender look: the croissant, the moon, crescent rolls, dough, Paris houses, pigeons, the cast. Import after setting BLIGHT.
# (called crkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
# Everything is in "noline" with its own ink hull, so the line pass stays off and no line can blink. No scipy anywhere.
import os, sys, ast
_CR = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_CR, "..", "ketchup3d")); sys.path.insert(1, os.path.join(_CR, "..", "barber3d"))
import look as _LK
_LK.PRESETS["paris"] = dict(top="#2a86ea", mid="#86ccff", hor="#fff0cc", gnd="#b8a0a0", sun=(-.42, .72, -.62), col="#fff0cc", tint=(1.06, 1.0, .91), k=1.)
_LK.PRESETS["vienna"] = dict(top="#17235e", mid="#3450a0", hor="#8a86d8", gnd="#4a4078", sun=(.46, .70, -.62), col="#ffd9a0", tint=(1.09, .98, .82), k=1.)
_LK.PRESETS["road"] = dict(top="#2f7ee0", mid="#8ccfff", hor="#ffe7b0", gnd="#a8a060", sun=(-.36, .70, -.70), col="#ffeec4", tint=(1.07, 1.0, .88), k=1.)
_LK.PRESETS["opening"] = dict(top="#3f6fe0", mid="#ffb48a", hor="#ffe6a8", gnd="#b8909a", sun=(-.50, .66, -.60), col="#ffe4b0", tint=(1.09, .99, .85), k=1.)
_LK.PRESETS["dusk"] = dict(top="#1a1f66", mid="#4a3fa8", hor="#ff9a86", gnd="#4a3a78", sun=(.42, .72, -.62), col="#ffdcb0", tint=(1.05, .98, .90), k=1.)
_LK.PRESETS["bake"] = dict(top="#2a5fa8", mid="#5a9ad8", hor="#ffe0b0", gnd="#8a6070", sun=(-.46, .74, -.60), col="#fff0d0", tint=(1.07, 1., .88), k=1.)
_LK.PRESETS["riches"] = dict(top="#23307a", mid="#4f5fc0", hor="#f0b0c0", gnd="#4a3a70", sun=(.44, .74, -.62), col="#ffeccc", tint=(1.06, 1., .90), k=1.)
from mkit import *
from mkit import _em, _hull, _cyl, _add, _tor, _solid
from cast3d import _bvh
import mkit as _MK
N = TOT = 1497
def grab(path, *names):
    """take functions / classes out of another Short without running it (into this module)"""
    src = open(os.path.join(_CR, "..", path)).read()
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names: exec(compile(ast.get_source_segment(src, n), path, "exec"), globals())
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in n.targets): exec(compile(ast.get_source_segment(src, n), path, "exec"), globals())
O_ = (0, 0, 0)
grab("highheels3d/hkit.py", "hm", "ht_", "grid_obj", "moust", "coat_tail", "cobble"); grab("trafficlight/scene_london.py", "wheel", "prism"); grab("rubberduck3d/rkit.py", "balls", "I", "mountain"); grab("elevator3d/ekit.py", "Dyn"); grab("microwave3d/kit.py", "Skin")
IRON = mk("iron", "#4a4668", shade=(.60, .58, .82), gloss=.35); GRNH = mk("grnhat", "#2f9a4a", shade=(.50, .54, .72), gloss=.15); REDB = mk("beret", "#e8324a", shade=(.60, .44, .68), gloss=.15)
def rgba(c): return T.hexrgb(c) if isinstance(c, str) else c
def wob(f, a=.02, w=.07, p=0.): return a * math.sin(f * w + p)
# ================================================================ crescents: one skin for the croissant, the roll and the moon
NU, NV = 150, 36
def cres_co(Rx=.40, Rz=.25, r=.235, span=108, lobes=7, ridge=.16, slant=.035, dep=.92, nu=NU, nv=NV, pw=1.9, q=.60, step=0., flat=0., fan=0., bend=1., tw=0., seed=0.):
    """points of a crescent, horns down, thick middle on top; bend 0 = straight roll .. 1 = moon; fan opens the layers. Second result: the place along the roll used for paint"""
    s = np.linspace(-1, 1, nu + 1)[:, None]; v = np.linspace(math.pi, -math.pi, nv + 1)[None, :]; sg = np.sign(s) * np.minimum(1, np.abs(s) * 6)
    s2 = s + slant * np.sin(v) * (1 - s ** 4); L = lobes / 2.; t = s2 * L + (.5 if lobes % 2 else 0.); p = t - np.floor(t); lb = np.floor(t); out = np.abs(s2)
    env = r * np.maximum(1 - np.abs(s) ** pw, 0) ** q; puff = np.sqrt(np.maximum(0, 1 - (2 * p - 1) ** 2)); inn = np.where(sg >= 0, 1 - p, p)                 # inn: 1 at the edge towards the middle
    rho = env * (1 + ridge * (puff - .55) + step * (inn - .5)) * (1 + fan * .10 * np.sin(lb * 2.1 + seed)); a = s * math.radians(span) * max(bend, .02); k = 1. / max(bend, .02)
    Cx = Rx * k * np.sin(a) if bend < 1 else Rx * np.sin(a); Cz = Rz * (k * (np.cos(a) - 1) + 1) if bend < 1 else Rz * np.cos(a); n0, n1 = np.sin(a) * Rz, np.cos(a) * Rx; n0 = np.where(np.abs(n0) + np.abs(n1) < 1e-9, 0, n0); m = np.hypot(n0, n1); n0, n1 = n0 / m, n1 / m
    c = np.cos(v); c = np.where(c < 0, c * (.92 if bend >= 1 else 1.), c); X = Cx + rho * c * n0; Z = Cz + rho * c * n1 * (1 - flat); Y = rho * dep * np.sin(v) + np.zeros_like(X)
    return np.stack([np.broadcast_to(X, Y.shape), Y, np.broadcast_to(Z, Y.shape)], 2).reshape(-1, 3), np.stack([(np.broadcast_to(s2, Y.shape) + 1.1) / 2.2, np.broadcast_to((v + math.pi) / math.tau, Y.shape)], 2).reshape(-1, 2)
def cres_faces(nu=NU, nv=NV): return [(i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1) for i in range(nu) for j in range(nv)]
class Roll:
    """crescent whose shape may change every frame: set(**cres_co arguments)"""
    def __init__(s, name, mat, ol=.010, par=None, nu=NU, nv=NV, **k):
        s.nu, s.nv = nu, nv; s.sk = Skin(name, (nu + 1) * (nv + 1), [q[::-1] for q in cres_faces(nu, nv)], mat, ol, par); s.o = s.sk.o; s.me = s.o.data; s.me.uv_layers.new(name="UVMap"); s.li = np.array([l.vertex_index for l in s.me.loops]); s.set(**k)
    def set(s, **k): s.co, uv = cres_co(nu=s.nu, nv=s.nv, **k); s.sk.set(s.co); s.me.uv_layers[0].data.foreach_set("uv", uv[s.li].astype("f4").ravel()); s.me.update()
    def bvh(s): return BVHTree.FromPolygons([tuple(p) for p in s.co], cres_faces(s.nu, s.nv))
from mathutils.bvhtree import BVHTree
def _bake(lobes, base, pale, dark, deep, lines=5, sd=1):
    """painted crust: every wrap pale at its edges, browned in its middle, fine layers"""
    def dr(d, S):
        w, h = S; R = random.Random(sd); a, b, c, e = (np.array(T.hexrgb(q)[:3]) ** (1 / 2.2) * 255 for q in (pale, base, dark, deep)); im = d._image; X = ((np.arange(w) + .5) / w * 2.2 - 1.1)[None, :]; Yv = ((np.arange(h) + .5) / h)[:, None]; ang = (1 - Yv) * math.tau - math.pi
        t = X * lobes / 2 + (.5 if lobes % 2 else 0); p = t - np.floor(t); lb = np.floor(t); top = .5 + .5 * np.cos(ang); wv = .05 * np.sin(ang * 5 + lb * 2) + .03 * np.sin(ang * 11 + lb)
        m = np.clip((1 - np.abs(2 * (p + wv) - 1)) * 2.1, 0, 1); m = m * m * (3 - 2 * m); k = np.clip((m - .35) * 1.3, 0, 1) * (.30 + .70 * top); q = a + (b - a) * m[..., None]; q = q + (c - q) * (k * .80)[..., None]
        for i in range(lines): l = (i + 1) / (lines + 1); z = np.exp(-(((p + wv * 1.3 - l) * w / lobes / 2.2) / 4.2) ** 2) * (.55 if i % 2 else .40) * np.where(lb == (lobes - 1) // 2 + (0 if lobes % 2 else 0) - (lobes - 1) // 2, .35, 1.) * np.clip(np.sin(ang * 3 + i * 1.7 + lb) + .9, 0, 1); q = q + (e - q) * z[..., None]
        z = np.exp(-((np.minimum(p, 1 - p) * w / lobes / 2.2) / 6.) ** 2) * .90; q = q + (e * .72 - q) * z[..., None]; im.paste(Image.fromarray(np.clip(q, 0, 255).astype("uint8")))
    return dr
from PIL import Image
CROM = T.toon("cr_crust", "#ffffff", tex=tex("cr_crust", (2048, 512), _bake(7, "#f7a934", "#ffdf94", "#d9701f", "#9a4418")), shadow=(.74, .50, .56), ao=False, grad=.25, gloss=.16)
KIPM = T.toon("cr_kip", "#ffffff", tex=tex("cr_kip", (1024, 256), _bake(5, "#f8b44a", "#ffe2a0", "#e08a30", "#b0642a", 2, 3)), shadow=(.74, .52, .58), ao=False, grad=.25, gloss=.35)
DOUM = mk("cr_dough", "#ffe9bf", shade=(.80, .66, .74)); BUTM = mk("cr_butter", "#ffd63a", shade=(.80, .60, .56), gloss=.55); FLOM = mk("cr_flour", "#fffaf2", shade=(.80, .76, .92))
MOOM = T.toon("cr_moon", "#fff0a8", shadow=(.90, .74, .66), ao=False, grad=.3, emit=.35)
KIP = dict(Rx=.40, Rz=.30, r=.165, span=112, lobes=5, ridge=.10, slant=.05, pw=2.2, q=.62)
class Cres:
    """crescent with a face on its thick middle. root = under the middle of the body; b = body. kind: "cro" (arms, legs, room for hats) or "moon" (turned: horns to the right)"""
    AL, LL, LEG = .215, .110, .185
    def __init__(s, name, kind="cro", seed=3, limbs=True, mat=None, ol=.0125):
        s.n, s.kind, s.seed, s.limbs = name, kind, seed, limbs; s.root = _em(name); s.b = _em(name + "_c"); s.b.parent = s.root; s.g = _em(name + "_g"); s.g.parent = s.b
        s.P = dict(Rx=.40, Rz=.25, r=.236, span=108) if kind == "cro" else dict(Rx=.34, Rz=.34, r=.205, span=128, lobes=1, ridge=0., slant=0., pw=2.0, q=.72, dep=.80); s.R = Roll(name + "_b", mat or (CROM if kind == "cro" else MOOM), ol, s.g, **s.P); s.sk = s.R
        bv = s.R.bvh(); s.rot = Matrix.Identity(3)
        if kind == "moon": s.g.rotation_euler = (0, -math.pi / 2, 0); s.rot = Euler((0, -math.pi / 2, 0)).to_matrix()
        ri = s.rot.inverted()
        def fr(x, z):
            h = bv.ray_cast(ri @ V((x, -2, z)), ri @ V((0, 1, 0)))[0]; return (s.rot @ h).y if h else -.05
        s.front = fr; s.c = (0, .262) if kind == "cro" else (-.345, 0.); s.fw = .315 if kind == "cro" else .225; s._face()
        s.seg, s.dot = [], []
        if limbs:
            for i in range(8): q = T.mesh_obj(f"{name}_s{i}", T.bm_cyl(1, 1, 12), INKT, "noline"); q.parent = s.root; s.seg.append(q)
            for i in range(8): q = T.ell(f"{name}_h{i}", ((.029,) * 3, (.0135,) * 3, (.038, .058, .024), (.0135,) * 3)[i // 2], O_, INKT, c="noline", seg=16, rings=10); q.parent = s.root; s.dot.append(q)
    def _face(s):
        n = s.n; m = T.decal_mat(n + "_fm", os.path.join(C.FACES, "smile_0_1.png")); bm = bmesh.new(); k = 34; uvl = bm.loops.layers.uv.new(); G = {}; cx, cz = s.c
        ys = {}
        for i in range(k + 1):
            for j in range(k + 1):
                u, w = -1 + 2 * i / k, -1 + 2 * j / k
                if u * u * 1.15 + w * w <= .60: ys[i, j] = s.front(cx + u * s.fw, cz + w * s.fw * .95)
        for _ in range(3): ys = {q: min(y, sum(ys.get((q[0] + a, q[1] + b), y) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) / 4) for q, y in ys.items()}     # bridges the grooves between the wraps
        for (i, j), y in ys.items(): u, w = -1 + 2 * i / k, -1 + 2 * j / k; G[i, j] = (bm.verts.new((cx + u * s.fw, y - .013, cz + w * s.fw * .95)), (u + 1) / 2, (w + 1) / 2)
        for i in range(k):
            for j in range(k):
                ks = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                if all(q in G for q in ks):
                    f = bm.faces.new([G[q][0] for q in ks])
                    for lp, q in zip(f.loops, ks): lp[uvl].uv = (G[q][1], G[q][2])
        o = T.mesh_obj(n + "_face", bm, m, "noline"); o.parent = s.b; o.visible_shadow = False; s.face = m.node_tree.nodes["face"]; s.fo = o; s.ys = ys
    def fy(s, x, z):
        """front of the face skin at (x, z)"""
        k = 34; i = clamp(round((((x - s.c[0]) / s.fw) + 1) / 2 * k), 0, k); j = clamp(round((((z - s.c[1]) / (s.fw * .95)) + 1) / 2 * k), 0, k); return s.ys.get((i, j), s.front(x, z)) - .013
    def set(s, ex, bl=0, look=0): s.face.image = bpy.data.images.load(os.path.join(C.FACES, f"{ex}_{int(bl)}_{int(look) + 1}.png"), check_existing=True)
    def pose(s, f, x, y, z=0., yaw=0, ex="smile", aL=None, aR=None, legs=None, sq=1., tilt=0., nod=0., turn=0., bob=0., look=0, nb=False, k=1., leg=None, rx=0., ry=0., pol=None, bl=None):
        s.root.location = (x, y, z); s.root.rotation_euler = (rx, ry, D2(yaw)); s.root.scale = (k,) * 3; lg = (s.LEG if leg is None else leg) if s.limbs else 0.
        s.set(ex, bl if bl is not None else blink(f, s.seed, nb or ex in ("shock", "grin", "laugh", "pained", "happy", "ck_strain", "cr_peek")), look); zc = lg + bob + .004 * math.sin(f * .09 + s.seed); w = max(sq, .05) ** -.5
        s.b.location = (0, 0, zc); s.b.rotation_euler = (nod, tilt, D2(turn)); s.b.scale = (w, w, sq); bpy.context.view_layer.update()
        if not s.limbs: return
        inv = s.root.matrix_world.inverted(); B = Matrix.Translation(s.b.location) @ s.b.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((w, w, sq, 1)); L_ = legs or ((.095, 0, 0), (-.095, 0, 0))
        for i, (sx, a) in enumerate(((1, aL), (-1, aR))):
            sh = B @ V((sx * .285, -.155, .215)); h = (inv @ a) if isinstance(a, V) else V(a) if a is not None else V((sx * .43, -.24, zc + .03)); pv = V(pol[i]) if pol and pol[i] else V((sx * .45, -.10, -.25)); e, h = Char.ik(sh, h, s.AL, s.AL, sh + pv)
            T.stick(s.seg[i * 2], sh, e, .0135); T.stick(s.seg[i * 2 + 1], e, h, .0135); s.dot[i].location = h; s.dot[2 + i].location = e
        for i, sx in enumerate((1, -1)):
            hp = B @ V((sx * .095, 0, .075)); ft = V(L_[i]); fp = ft + V((0, 0, .022)); kn, fp = Char.ik(hp, fp, s.LL + .03, s.LL + .03, hp + V((sx * .15, -.6, -.1))); T.stick(s.seg[4 + i * 2], hp, kn, .0145); T.stick(s.seg[5 + i * 2], kn, fp, .0145); s.dot[4 + i].location = fp + V((0, -.024, -.010)); s.dot[4 + i].rotation_euler = (0, 0, -sx * .3); s.dot[6 + i].location = kn
        bpy.context.view_layer.update()
    def hand(s, side): return s.root.matrix_world @ s.dot[0 if side == "L" else 1].location
    def w(s, p): return s.b.matrix_world @ V(p)
    def wear(s, hat, k=1., off=O_, rot=O_):
        """hat stands on the head; k, off, rot in the space of the body"""
        hat.matrix_world = s.b.matrix_world @ Matrix.Translation(V(s.top) + V(off)) @ Euler(V(rot) + V(s.hrot)).to_matrix().to_4x4() @ Matrix.Scale(k, 4)
    top = (0, .0, .478); hrot = (0, 0, 0)
    def hide(s): s.root.location = (0, 0, -40)
def curl(c, col="#3a2016", k=1., z=None):
    """thin proud moustache with curled tips on a crescent's face"""
    e = _em(c.n + "_mst"); e.parent = c.b; cx, cz = c.c; z0 = cz - .078 if z is None else z; m = mk("cr_mst", col, gloss=.3)
    for s in (-1, 1):
        G = []
        for i in range(21):
            u = i / 20; a = u * math.pi * 1.15; x = cx + s * (.004 + .098 * k * min(1, u * 1.18) - .020 * k * max(0, u - .80) * 5 * .55); zz = z0 + (-.016 * math.sin(min(1, u * 1.4) * math.pi * .8) + .062 * max(0, u - .50) ** 1.2 * 1.6) * k; y = c.fy(x, zz) - .010; r = (.0150 * (1 - u) ** .6 * (.6 + 1.6 * min(u, .25)) + .0040) * k; G.append([V((x + r * .25 * math.cos(q) * s, y - r * .7 * math.sin(q), zz + r * math.cos(q))) for q in (TAU * j / 10 for j in range(10))])
        o = grid_obj(f"{c.n}_mu{s}", G, m, True, .0045, e); o.visible_shadow = False
    return e
def beret3(name="brt", k=1.):
    """red beret; root under its middle, lying a little to one side"""
    e = _em(name); g = _em(name + "g"); g.parent = e; g.scale = (k,) * 3; g.rotation_euler = (.10, .20, 0); o = lathe(name + "a", [(0, .118), (.06, .118), (.14, .104), (.205, .070), (.228, .034), (.205, .004), (.150, -.012), (.135, -.045), (0, -.045)], REDB, "noline", 48, smooth=True); A(g, o, .0115); A(g, lathe(name + "b", [(.128, -.052), (.148, -.048), (.150, -.018), (.140, -.012)], mk("brtb", "#a81e3a", shade=(.60, .44, .70)), "noline", 48, smooth=True), .006); A(g, tubeobj(name + "c", [V((0, 0, .11)), V((.004, 0, .14)), V((.014, 0, .160))], .0095, REDB, 0), .006); return e
def alpine(name="alp", k=1.):
    """green felt hat with a cord and a feather; root under its middle"""
    e = _em(name); g = _em(name + "g"); g.parent = e; g.scale = (k,) * 3; g.rotation_euler = (.04, -.10, 0); o = lathe(name + "a", [(0, .205), (.050, .222), (.088, .215), (.125, .150), (.150, .055), (.158, .030), (.235, .022), (.262, .040), (.262, .026), (.235, -.002), (.150, -.004), (0, -.004)], GRNH, "noline", 52, smooth=True)
    for v in o.data.vertices:
        if v.co.z > .19: v.co.z -= .030 * math.exp(-(v.co.x / .035) ** 2)
    A(g, o, .0115); A(g, lathe(name + "b", [(.146, .034), (.164, .038), (.160, .072), (.140, .074)], mk("alpb", "#ffc62e", gloss=.4), "noline", 48, smooth=True), .0055)
    fe = s_ = _em(name + "f"); fe.parent = g; fe.location = (.150, -.055, .050); fe.rotation_euler = (.18, .30, -.2); W = mk("alpf", "#fff8ea", shade=(.78, .74, .92)); R_ = mk("alpf2", "#ff4a3a", shade=(.66, .46, .62))
    for i, (m, a, b) in enumerate(((W, .02, .235), (R_, .19, .335))):
        bm = T.bm_sphere(1, 18, 14)
        for v in bm.verts: t = (v.co.z + 1) / 2; z = lerp(a, b, t); u = z / .335; w = .040 * math.sin(math.pi * min(1, .12 + .88 * u)) ** .7; v.co = V((v.co.x * (w if i == 0 else w * 1.05) + .11 * u * u, v.co.y * .010, z))
        A(fe, T.mesh_obj(f"{name}f{i}", bm, m, "noline"), .006)
    q = tubeobj(name + "q", [V((.11 * u * u, -.012, .335 * u)) for u in (0, .2, .4, .6, .8)], .0035, INKT, 0); q.parent = fe; return e, fe
# ================================================================ small crescent rolls that share their mesh
_KP = {}
def _kipme(kind):
    if kind in _KP: return _KP[kind]
    P_ = dict(kip=(KIPM, KIP), cro=(CROM, dict(Rx=.40, Rz=.25, r=.236, span=108)), raw=(DOUM, {**KIP, "ridge": .05}))[kind]; r = Roll("_kp" + kind, P_[0], .017, None, 72, 20, **P_[1]); a, b = r.o.data, r.sk.b.o.data
    for me in (a, b): me.transform(Matrix.Translation((0, 0, -.12)))
    [bpy.data.objects.remove(o) for o in (r.sk.b.o, r.o)]; _KP[kind] = (a, b); return _KP[kind]
def kip(name, k=.2, kind="kip", lie=True, par=None):
    """roll about k * 1.05 wide, root in its middle; lie: flat on the table with its horns to the front"""
    e = _em(name); g = _em(name + "g"); g.parent = e; e.parent = par
    for i, me in enumerate(_kipme(kind)): o = bpy.data.objects.new(f"{name}_{i}", me); T.link(o, "noline"); o.parent = g; o.visible_shadow = i == 0
    g.rotation_euler = (math.pi / 2, 0, 0) if lie else O_; g.scale = (k,) * 3; g.location = (0, 0, .15 * k) if lie else O_; e["k"] = k; return e
# ================================================================ steam, flour, crumbs
class Wisp:
    """curl of warm smell or steam: ribbon through points, soft and see-through"""
    def __init__(s, name, col="#fff6dc", a=.60, n=26): s.n = n; s.d = Dyn(name, 2 * n, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], T.flat("cr_wisp" + col[1:] + str(a), col, 1., a)); s.d.o.visible_shadow = False
    def set(s, pts, w, on=True):
        hide(s.d.o, not on)
        if not on: return
        P_ = [V(p) for p in pts]; cp = cam.matrix_world.translation; L = [i / (len(P_) - 1) for i in range(len(P_))]; Q = [V([np.interp(i / (s.n - 1), L, [p[a] for p in P_]) for a in range(3)]) for i in range(s.n)]; co = []
        for i, p in enumerate(Q): d = Q[min(s.n - 1, i + 1)] - Q[max(0, i - 1)]; sd = d.cross(p - cp); sd = sd.normalized() if sd.length > 1e-7 else V((1, 0, 0)); u = i / (s.n - 1); ww = w * math.sin(math.pi * min(1, .04 + .94 * u)) ** .7; co += [tuple(p + sd * ww), tuple(p - sd * ww)]
        s.d.set(co)
def steam(W, f, p, h=.42, w=.022, sp=.05, on=1.):
    """a few wisps rising over p"""
    for i, q in enumerate(W): t = f * sp + i * 2.1; x = (i - (len(W) - 1) / 2) * w * 3.6; q.set([V(p) + V((x + .030 * math.sin(u * 6 - t * 2 + i) * (.3 + u), -.01 * i, h * u * (.86 + .10 * math.sin(t + i)))) for u in np.linspace(0, 1, 14)], w * .55 * on, on > .03)
CRUM = [mk("crum" + c[1:], c, shade=(.70, .50, .58)) for c in ("#f7a934", "#ffdf94", "#d9701f")]
def crumb(name, i=0, s=.02): o = box(name, s, s * .62, s * .85, O_, CRUM[i % 3], s * .22); _hull(o, s * .20, taper=0); return o
# ================================================================ Paris
SLATE = mk("slate", "#5f74b8", shade=(.60, .56, .80)); STONE = mk("stone", "#fff2d6", shade=(.78, .70, .84)); STONE2 = mk("stone2", "#e8d4c0", shade=(.74, .66, .82)); CHIM = mk("chimn", "#e07a50", shade=(.62, .48, .66))
def pfac(d, S, w, fl, nw, wall, sh, gh, sd, lit):
    """painted front above the shop: tall windows with shutters, balconies; 150 px a metre"""
    q = 150; W, H = S; R = random.Random(sd); lo = tuple(int(c * .90) for c in _px(wall)); d.rectangle((0, 0, W, H), fill=wall); I_ = "#4a3a58"
    for j in range(int(H / 48) + 1):
        for i in range(int(W / 110) + 2):
            if R.random() < .22: x = i * 110 - (55 if j % 2 else 0); d.rounded_rectangle((x + 4, j * 48 + 4, x + 104, j * 48 + 43), 7, fill=lo)
    for k in range(fl):
        z1 = H - k * 1.32 * q
        d.rectangle((0, z1 - 16, W, z1), fill="#fffaf0"); d.rectangle((0, z1 - 21, W, z1 - 16), fill=lo)
        for i in range(nw):
            cx = (i + .5) * W / nw; a = .23 * q; t, b = z1 - 1.10 * q, z1 - .20 * q; g = R.random() < lit
            for s in (-1, 1): x = cx + s * (a + 27); d.rounded_rectangle((x - 21, t - 2, x + 21, b), 4, fill=sh, outline=I_, width=5); [d.line((x - 13, t + 14 + 15 * j, x + 13, t + 14 + 15 * j), fill=I_, width=3) for j in range(int((b - t - 20) / 15))]
            d.rounded_rectangle((cx - a - 9, t - 14, cx + a + 9, b + 4), 10, fill="#fffaf0", outline=I_, width=4); d.rectangle((cx - a, t, cx + a, b), fill="#ffdf80" if g else "#5aa6e8"); d.polygon([(cx - a, b - 30), (cx - a, t), (cx + a * .5, t)], fill="#fff0b0" if g else "#a8dcfa")
            d.line((cx, t, cx, b), fill="#fffaf0", width=8); [d.line((cx - a, y, cx + a, y), fill="#fffaf0", width=6) for y in (lerp(t, b, .36), lerp(t, b, .68))]; d.rectangle((cx - a, t, cx + a, b), outline=I_, width=5)
            y0 = b - .30 * q; d.rectangle((cx - a - 14, y0, cx + a + 14, y0 + 7), fill=I_); d.rectangle((cx - a - 14, b + 2, cx + a + 14, b + 10), fill=I_); [d.line((cx - a - 10 + (2 * a + 20) * j / 6, y0, cx - a - 10 + (2 * a + 20) * j / 6, b + 4), fill=I_, width=5) for j in range(7)]
def _px(c): c = c.lstrip("#"); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
def pshop(d, S, col, trim, kind):
    """painted shop front; kind: bread, books, flowers, cheese"""
    W, H = S; I_ = "#4a3a58"; d.rectangle((0, 0, W, H), fill=col); dk = tuple(int(c * .80) for c in _px(col)); lt = tuple(min(255, int(c * 1.12 + 18)) for c in _px(col)); d.rectangle((0, H - 62, W, H), fill=dk); dw = 150; dx = W - dw - 60; x0, x1, y0, y1 = 50, dx - 60, 66, H - 92; ym = lerp(y0, y1, .50)
    d.rectangle((x0 - 14, y0 - 14, x1 + 14, y1 + 14), fill=trim, outline=I_, width=6); d.rectangle((x0, y0, x1, y1), fill="#ffe08a", outline=I_, width=6); d.rectangle((x0 + 6, ym, x1 - 6, ym + 9), fill=trim); R = random.Random(kind); n = max(3, int((x1 - x0) / 74))
    d.polygon([(x0 + 6, y1 - 8), (x0 + 6, y0 + 6), (x0 + 110, y0 + 6)], fill="#fff2c0")
    for yb in (ym, y1 - 6):
        for i in range(n):
            x = lerp(x0, x1, (i + .5) / n)
            if kind == "bread": d.ellipse((x - 26, yb - 40, x + 26, yb), fill="#d9822a", outline=I_, width=4); [d.line((x - 12 + 12 * j, yb - 32, x - 17 + 12 * j, yb - 14), fill="#ffe0a0", width=5) for j in range(3)]
            elif kind == "books": [d.rectangle((x - 26 + 18 * j, yb - 58 + 7 * (j % 2), x - 10 + 18 * j, yb), fill=("#e2503a", "#3f8fd8", "#2fa86a")[(i + j) % 3], outline=I_, width=3) for j in range(3)]
            elif kind == "flowers": d.rectangle((x - 14, yb - 26, x + 14, yb), fill="#e07a50", outline=I_, width=3); [d.ellipse((x - 26 + 17 * j, yb - 58 - 8 * (j % 2), x - 4 + 17 * j, yb - 34 - 8 * (j % 2)), fill=("#ff5f8a", "#ffd23f", "#ffffff")[(i + j) % 3], outline=I_, width=3) for j in range(3)]
            else: d.pieslice((x - 34, yb - 56, x + 34, yb + 56), 200, 340, fill="#ffc62e", outline=I_, width=4)
    d.rounded_rectangle((dx - 12, 44, dx + dw + 12, H), 10, fill=trim, outline=I_, width=6); d.rectangle((dx, 58, dx + dw, H - 8), fill=lt, outline=I_, width=6); d.rectangle((dx + 22, 78, dx + dw - 22, H - 160), fill="#ffe08a", outline=I_, width=5); d.rectangle((dx + 22, H - 124, dx + dw - 22, H - 34), fill=dk, outline=I_, width=5); d.ellipse((dx + 4, H - 152, dx + 22, H - 134), fill="#ffd23f", outline=I_, width=3)
PAL = (("#ffe9c4", "#4f8fd0"), ("#ffd6c0", "#3f9d86"), ("#fff4e0", "#7a86c8"), ("#ffe0a0", "#c8584a"), ("#f4dcf0", "#5a7ad8"), ("#e2f0f0", "#d87a3a"))
SHOPS = (("#c83a4a", "#fff0d0", "bread"), ("#2f7f6a", "#ffe9b0", "books"), ("#4a5fc0", "#fff0d0", "flowers"), ("#e0912a", "#fff6e0", "cheese"), ("#7a4aa8", "#ffe9c0", "books"), ("#2f8fb8", "#fff4d8", "bread"))
FINE = {}  # house name -> how many times finer its front is painted (for close cameras)
class Big:
    """draws the same picture k times larger"""
    def __init__(s, d, k): s.d, s.k = d, k
    def _p(s, p): return [tuple(c * s.k for c in q) if isinstance(q, (tuple, list)) else q * s.k for q in p]
    def rectangle(s, p, fill=None, outline=None, width=1): s.d.rectangle(s._p(p), fill=fill, outline=outline, width=width * s.k)
    def rounded_rectangle(s, p, r=0, fill=None, outline=None, width=1): s.d.rounded_rectangle(s._p(p), r * s.k, fill=fill, outline=outline, width=width * s.k)
    def polygon(s, p, fill=None): s.d.polygon(s._p(p), fill=fill)
    def line(s, p, fill=None, width=1): s.d.line(s._p(p), fill=fill, width=width * s.k)
def paris(n, x, y, yaw=0, w=3.2, fl=3, pal=0, shop=0, awn=None, sd=0, dep=2.6, lit=.15, nw=None, ol=.018, up=False):
    """town house with a shop and a slate mansard roof; its front looks to local -y"""
    r = _em(n); r.location = (x, y, 0); r.rotation_euler = (0, 0, D2(yaw)); wall, sh = PAL[pal % 6]; nw = nw or max(2, round(w / 1.15)); gh = 1.85; h = gh + 1.32 * fl; K_ = FINE.get(n, 1); Z_ = (int(w * 150), int((h - gh) * 150)); p = tex(f"cr_f_{n}" + (f"_{K_}x" if K_ > 1 else ""), (Z_[0] * K_, Z_[1] * K_), lambda d, S: pfac(Big(d, K_) if K_ > 1 else d, Z_, w, fl, nw, wall, sh, gh, sd + 3, lit))
    m = mk("wl" + wall[1:], wall, shade=(.76, .66, .82)); ib(n + "b", w, dep, h + .1 - (gh if up else 0), (0, dep / 2, h / 2 - .05 + (gh / 2 if up else 0)), m, 0, ol, r); picture2(n + "fp", p, w - .02, h - gh, (0, -.012, gh + (h - gh) / 2), r)
    if shop is not None and not up: c = SHOPS[shop % 6]; q = tex(f"cr_s_{n}", (int(w * 200), 360), lambda d, S: pshop(d, S, *c)); ib(n + "sb", w + .02, .16, gh, (0, -.02, gh / 2), mk("sh" + c[0][1:], c[0]), .01, .010, r); picture2(n + "sp", q, w - .10, gh - .10, (0, -.112, gh / 2 - .02), r)
    ib(n + "c0", w + .16, .34, .16, (0, -.04, gh + .02), STONE, .02, .010, r); ib(n + "c1", w + .26, .40, .17, (0, -.05, h), STONE, .02, .011, r); ib(n + "c2", w + .12, .24, .08, (0, -.03, h - .16), STONE, .01, .008, r)
    rh = 1.05; o = prism(n + "rf", [(-w / 2 - .04, h + .08), (w / 2 + .04, h + .08), (w / 2 - .22, h + rh), (-w / 2 + .22, h + rh)], -.02, dep, SLATE); o.parent = r; bv = .0
    for v in o.data.vertices:
        if v.co.z > h + .5: v.co.y = v.co.y + (.34 if v.co.y < dep / 2 else -.2)
    _hull(o, ol, taper=0); ib(n + "rt", w - .34, dep - .42, .09, (0, dep / 2 + .06, h + rh + .02), STONE2, .01, .010, r)
    for i in range(nw): cx = -w / 2 + (i + .5) * w / nw; ib(f"{n}d{i}", .50, .46, .62, (cx, .16, h + .46), STONE, .015, .009, r); picture2(f"{n}dw{i}", dormer(), .34, .44, (cx, -.085, h + .46), r); lathe_ = ib(f"{n}dr{i}", .60, .56, .09, (cx, .14, h + .80), SLATE, .02, .009, r)
    for s, a in ((-1, .34), (1, .28)): ib(f"{n}ch{s}", .56, .40, .78, (s * w * a, dep * .55, h + rh + .34), STONE2, .012, .010, r); [ic(f"{n}cp{s}{j}", .068, .26, (s * w * a - .15 + .15 * j, dep * .55, h + rh + .84), CHIM, None, .007, r) for j in range(3)]
    if awn: a = awn_mesh(n + "aw", w * .92, .86, .34, awn, n=8); a.location = (0, -.10, gh - .03); a.parent = r
    return r
def picture2(name, path, w, h, loc, par):
    """painted, shaded picture lying on a wall"""
    m = bpy.data.materials.get("crp_" + name) or T.toon("crp_" + name, "#ffffff", tex=path, shadow=(.74, .64, .84), ao=False, grad=.15); o = box(name, w, .012, h, loc, m, 0, c="noline"); uvplane(o); o.parent = par; o.visible_shadow = False; return o
def dormer():
    def dr(d, S): W, H = S; d.rectangle((0, 0, W, H), fill="#fffaf0"); d.rectangle((14, 14, W - 14, H), fill="#5aa6e8"); d.polygon([(14, H * .8), (14, 14), (W * .7, 14)], fill="#a8dcfa"); d.line((W / 2, 14, W / 2, H), fill="#fffaf0", width=12); d.line((14, H * .5, W - 14, H * .5), fill="#fffaf0", width=10); d.rectangle((10, 10, W - 10, H), outline="#4a3a58", width=8)
    return _once("cr_dorm", (170, 220), dr)
_ON = {}
def _once(n, S, fn):
    if n not in _ON: _ON[n] = tex(n, S, fn)
    return _ON[n]
def tower(name="etw", loc=(0, 60, 0), h=22., col="#7f86c8"):
    """our own simple iron tower, far away: one welded cut-out with a painted lattice"""
    e = _em(name); e.location = loc; hw = lambda z: .30 * math.exp(-z * 3.4) + .016 + .010 * (1 - z); n = 26; Zs = [i / n for i in range(n + 1)]; pts = [(hw(z) * h, z * h) for z in Zs] + [(0, h * 1.04)] + [(-hw(z) * h, z * h) for z in Zs[::-1]]; ar = [(-.185 * h * math.cos(a), .155 * h * math.sin(a)) for a in np.linspace(0, math.pi, 13)]
    pts = [(p[0], p[1]) for p in pts[:-0 or None]]; pts = pts + ar; I_ = "#5a5a98"
    def fn(d, S):
        W, H = S; k = H / (h * 1.04); d.rectangle((0, 0, W, H), fill=col); P_ = lambda x, z: (W / 2 + x * k, H - z * k)
        for i in range(17):
            z0, z1 = (1 - .84 ** i) * h, (1 - .84 ** (i + 1)) * h; a, b = hw(z0 / h) * h, hw(z1 / h) * h; w = max(3, int(16 * .9 ** i))
            for s in (-1, 1): d.line((*P_(s * a, z0), *P_(s * (b * .34), z1)), fill=I_, width=w); d.line((*P_(s * a * .34, z0), *P_(s * b, z1)), fill=I_, width=w)
        for z, t in ((.20, .030), (.44, .024)): a = hw(z) * h + .3; d.rectangle((*P_(-a, (z + t) * h), *P_(a, z * h)), fill="#a8aee8", outline=I_, width=5)
    W_ = .66 * h; p = tex("cr_tow", (900, int(900 * 1.04 / .66)), fn); bm = bmesh.new(); f_ = [bm.verts.new((x, 0, z)) for x, z in pts]; b_ = [bm.verts.new((x, .5, z)) for x, z in pts]; m = len(pts); bm.faces.new(f_); bm.faces.new(b_[::-1]); [bm.faces.new((f_[i], b_[i], b_[(i + 1) % m], f_[(i + 1) % m])) for i in range(m)]; uv = bm.loops.layers.uv.new(); [setattr(l[uv], "uv", (l.vert.co.x / W_ + .5, l.vert.co.z / (h * 1.04))) for q in bm.faces for l in q.loops]; bm.normal_update(); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = T.mesh_obj(name + "a", bm, emit_tex("crm_tow", p, 1.), "noline", smooth=False); A(e, o, .055); o.visible_shadow = False
    for z, t in ((.20, .034), (.44, .026)): ib(f"{name}p{z}", 2 * hw(z) * h + .8, 1.2, t * h, (0, .2, (z + t / 2) * h), T.flat("cr_towp", "#a8aee8"), .05, .05, e)
    return e
def cloudc(name, loc, k=1., seed=1): o = puffball(name, [(0, 0, 0, .52), (.52, .02, -.10, .40), (-.52, 0, -.12, .38), (.95, 0, -.20, .24), (-.92, 0, -.22, .22), (.18, 0, .20, .40)], T.toon("cr_cld", "#ffffff", shadow=(.86, .88, 1.), ao=False, grad=.2), .030); o.location = loc; o.scale = (k, k * .5, k * .8); o.visible_shadow = False; return o
def lamppost(name, x, y, k=1.):
    e = _em(name); e.location = (x, y, 0); e.scale = (k,) * 3; A(e, lathe(name + "a", [(0, -.05), (.14, -.05), (.13, .10), (.07, .16), (.05, .50), (.035, .56), (.028, 2.2), (.05, 2.24), (.05, 2.30), (0, 2.30)], IRON, "noline", 24, smooth=False), .009); A(e, lathe(name + "b", [(0, 2.30), (.07, 2.30), (.125, 2.62), (0, 2.62)], T.flat("cr_lamp", "#ffe9a0", 1.1), "noline", 6), .009); A(e, lathe(name + "c", [(0, 2.62), (.155, 2.62), (.05, 2.76), (.03, 2.84), (0, 2.85)], IRON, "noline", 6), .009); return e
def snowcap(name, pts, y0, y1, th=.14, par=None):
    """soft snow lying along a line of (x, z)"""
    G = []; n = 40; L = [i / n for i in range(n + 1)]; X = [p[0] for p in pts]; Z = [p[1] for p in pts]
    for u in L:
        x = lerp(X[0], X[-1], u); z = float(np.interp(x, X, Z)); t = th * (.75 + .25 * math.sin(x * 5.1) + .16 * math.sin(x * 11 + 1)) * min(1, 6 * min(u, 1 - u) + .25); G.append([V((x, (y0 + y1) / 2 + (y1 - y0) / 2 * math.cos(a) * 1.0, z - .03 + (t + .03) * max(0, math.sin(a)) ** .7 - .05 * max(0, -math.sin(a)))) for a in np.linspace(math.pi, -math.pi, 18, endpoint=False)])
    o = grid_obj(name, G, mk("snowc", "#ffffff", shade=(.74, .80, 1.)), True, .010, par); return o
# ================================================================ pigeons
class Pigeon:
    """plump round pigeon with a napkin, front to -y, .36 high; root at its feet"""
    def __init__(s, name, col="#8f9ed8", napkin=True, seed=1):
        s.seed = seed; e = s.root = _em(name); m = mk("pg" + col[1:], col, shade=(.60, .58, .82), gloss=.15); s.b = _em(name + "b"); s.b.parent = e; b = T.ell(name + "bd", (.105, .150, .110), (0, .02, .165), m, c="noline", seg=30, rings=18)
        for v in b.data.vertices:
            if v.co.y > .05: q = (v.co.y - .05) / .10; v.co.z += .03 * q; v.co.x *= 1 - .45 * q; v.co.y += .06 * q
        A(s.b, b, .008); W = mk("pgw" + col[1:], "#%02x%02x%02x" % tuple(int(c * .78) for c in _px(col)), shade=(.60, .58, .82)); s.wing = []
        for q in (-1, 1): w = _em(f"{name}w{q}"); w.parent = s.b; w.location = (q * .098, -.02, .195); o = T.ell(f"{name}wg{q}", (.022, .105, .062), (q * .006, .075, -.022), W, c="noline", seg=20, rings=12); A(w, o, .006); s.wing.append((q, w))
        h = s.h = _em(name + "h"); h.parent = s.b; h.location = (0, -.090, .245); N_ = mk("pgn", "#3fb89a", shade=(.56, .56, .84), gloss=.4); A(h, T.ell(name + "nk", (.058, .056, .062), (0, .012, -.028), N_, c="noline", seg=22, rings=14), .007); A(h, T.ell(name + "hd", (.066, .064, .064), (0, 0, .050), m, c="noline", seg=26, rings=16), .0075); s.eye = []
        for q in (-1, 1): A(h, T.ell(f"{name}ew{q}", (.026, .014, .029), (q * .029, -.052, .066), WHTF, c="noline", seg=18, rings=12), .005); p = T.ell(f"{name}ep{q}", (.011, .008, .013), O_, INKT, c="noline", seg=12, rings=8); p.parent = h; s.eye.append((q, p))
        s.bu = _em(name + "bu"); s.bu.parent = h; s.bu.location = (0, -.060, .036); K_ = mk("pgbk", "#ff9a2a", shade=(.74, .52, .56)); bk = lathe(name + "bk", [(0, .058), (.006, .054), (.020, .012), (.022, 0), (0, -.004)], K_, "noline", 16, smooth=True); bk.rotation_euler = (math.pi / 2 + .18, 0, 0); bk.scale = (1, .55, 1); A(s.bu, bk, .005); s.jw = _em(name + "jw"); s.jw.parent = s.bu; bj = lathe(name + "bj", [(0, .044), (.004, .041), (.015, .010), (.016, 0), (0, -.004)], K_, "noline", 14, smooth=True); bj.rotation_euler = (math.pi / 2 + .30, 0, 0); bj.scale = (1, .45, 1); bj.location = (0, .002, -.012); A(s.jw, bj, .004)
        if napkin: nb = grid_obj(name + "nb", [[V((x * w_, -.078 - .034 * (1 - (x * 1.0) ** 2) - .026 * i_ + .010 * i_ * abs(x), z)) for x in np.linspace(-1, 1, 9)] for i_, (w_, z) in enumerate(((.062, .235), (.072, .200), (.080, .160), (.052, .120), (.010, .088)))], mk("pgnb", "#ff5a4a", shade=(.66, .46, .64)), ol=.005, par=s.b, two=.006)
        s.leg = []
        for q in (-1, 1): l = _em(f"{name}l{q}"); l.parent = e; l.location = (q * .042, .015, 0); A(l, rod(f"{name}lr{q}", V((0, 0, .010)), V((0, .012, .085)), .0075, K_, c="noline"), .004); [A(l, rod(f"{name}lt{q}{j}", V((0, 0, .010)), V((.034 * math.sin(a), -.034 * math.cos(a), .008)), .0065, K_, c="noline"), .0035) for j, a in enumerate((-.6, 0, .6))]; s.leg.append(l)
    def pose(s, f, x, y, yaw=0, z=0., peck=0., head=0., tilt=0., look=(0, 0), flap=0., jaw=0., hop=0., k=1.):
        """peck 0 .. 1 = beak to the ground"""
        s.root.location = (x, y, z + hop); s.root.rotation_euler = (0, 0, D2(yaw)); s.root.scale = (k,) * 3; s.b.location = (0, 0, .003 * math.sin(f * .2 + s.seed)); s.b.rotation_euler = (.62 * peck, 0, 0); s.b.location.z -= .055 * peck; s.b.location.y = .05 * peck; s.h.rotation_euler = (.55 * peck, tilt, head); s.jw.rotation_euler = (.55 * jaw, 0, 0)
        for q, w in s.wing: w.rotation_euler = (-.10 - .3 * flap, -q * (.05 + 1.5 * flap), 0)
        for q, p in s.eye: p.location = (q * .029 + .009 * look[0], -.064, .066 + .009 * look[1])
# ================================================================ cast
def zang(name="zg", coat=True):
    """August Zang: young Austrian officer of the artillery, brown coat, red collar, golden buttons, curled moustache"""
    a = Act(Char(name, shirt="#b8562a", hair="#4a2a1e", hair_style="mop"), 4); ch = a.ch; coat_tail(ch, "#b8562a", "#e23a3a"); moust(ch, "#4a2a1e", .95); fr = _tor(ch)
    for sx in (-1, 1):
        for i, z in enumerate((.115, .050, -.015, -.080)): x = sx * (.062 - .006 * i); q = T.ell(f"{name}bt{sx}{i}", (.0125, .007, .0125), (x, fr(x, z) - .006, z), GOLD, c="noline", seg=14, rings=8); A(ch.torso, q, .0038)
        ep = _em(f"{name}ep{sx}"); ep.parent = ch.torso; ep.location = (sx * .118, 0, .150); A(ep, T.ell(f"{name}epa{sx}", (.052, .058, .020), O_, GOLD, c="noline", seg=20, rings=10), .006); [A(ep, tubeobj(f"{name}epf{sx}{i}", [V((sx * .040 * math.cos(b), .052 * math.sin(b), -.004)), V((sx * .052 * math.cos(b), .064 * math.sin(b), -.040))], .0075, GOLD, 0), .0035) for i, b in enumerate((-1.1, -.55, 0, .55, 1.1))]
    o = lathe(name + "co", [(.088, .165), (.124, .160), (.130, .135), (.122, .108), (.10, .104)], mk("zgcol", "#e23a3a", shade=(.62, .44, .66)), "noline", 36, smooth=True); o.scale.y = .92; A(ch.torso, o, .006)
    o = lathe(name + "be", [(.128, -.088), (.142, -.084), (.144, -.118), (.130, -.122)], mk("zgbelt", "#fff4dc", shade=(.78, .70, .84)), "noline", 40, smooth=True); o.scale.y = .90; A(ch.torso, o, .005); return a
def shako(ch, name=None):
    """officer's cap: dark, golden band, peak and a yellow-black plume; no emblem"""
    n = name or ch.name + "_sk"; e = _em(n); e.parent = ch.head; e.location = (0, .015, RZ * .50); m = mk("shako", "#3a3560", shade=(.60, .56, .82), gloss=.3); B = RX * 1.02; A(e, lathe(n + "a", [(0, .275), (B * 1.04, .275), (B * 1.08, .262), (B * .96, .10), (B * 1.0, -.02), (B * .9, -.03), (0, -.03)], m, "noline", 48, smooth=False), .010); A(e, lathe(n + "b", [(B * .99, -.024), (B * 1.045, -.020), (B * 1.03, .030), (B * .97, .032)], GOLD, "noline", 48), .006); A(e, lathe(n + "b2", [(B * 1.03, .232), (B * 1.105, .236), (B * 1.11, .268), (B * 1.03, .272)], GOLD, "noline", 48), .006)
    G = [[V((x * B * .80, -(B * .96 * math.sqrt(max(0, 1 - (x * .80) ** 2)) + .105 * v * math.sqrt(max(0, 1 - x * x)) ** .6), -.012 - .035 * v)) for x in np.linspace(-1, 1, 17)] for v in (0, .5, 1)]; grid_obj(n + "p", G, INKT, ol=0, par=e, two=.014); d = T.ell(n + "d", (.040, .014, .040), (0, -B * 1.02, .145), GOLD, c="noline", seg=22, rings=12); A(e, d, .006); A(e, balls(n + "pl", [((0, -B * .86, .30 + .045 * i), (.034 - .002 * i, .030, .036)) for i in range(4)], mk("plume", "#ffd23f", shade=(.76, .56, .56)), 16, 10), .007); return e
def frbaker(i, name):
    """the three French bakers: tall thin, round, small"""
    c = (("#3f7fe0", "#2b2430", 1.03), ("#e8503f", "#b0642a", .97), ("#2fa88a", "#5a3a26", .88))[i % 3]; a = Act(Char(name, shirt=c[0], hair=c[1], hair_style="none", scale=c[2], moustache=i == 1), 4 + 7 * i)
    if i % 3 == 1: plump(a.ch, 1.35)
    sys.modules["bd_common"].bakers_cap(a.ch) if i % 3 != 2 else sys.modules["bd_common"].beret(a.ch, c[0], None) if False else sys.modules["bd_common"].bakers_cap(a.ch)
    if i % 3 != 1: apron(a.ch, "#fff8ea")
    if i % 3 == 0: moust(a.ch, "#2b2430", .8)
    kerch(a.ch, ("#ffd23f", "#3a4fb8", "#ff7a3a")[i % 3]); return a
def kerch(ch, col):
    o = lathe(ch.name + "_kc", [(.09, .162), (.126, .156), (.136, .134), (.122, .110), (.09, .106)], mk("kc" + col[1:], col), "noline", 36, smooth=True); o.scale.y = .92; A(ch.torso, o, .006)
def vbaker(name="vb"):
    """Viennese baker of long ago"""
    a = Act(Char(name, shirt="#e0452f", hair="#c87a34", hair_style="none"), 6); plump(a.ch, 1.30); sys.modules["bd_common"].bakers_cap(a.ch); walrus(a.ch, "#c87a34"); return a
def madame(i, name):
    """ladies and gentlemen of 1838"""
    c = (("#ff5f8a", "#7a3f22", "#8a4fe0"), ("#22a8a0", "#d8842c", "#ffc23a"), ("#8a5bea", "#3a2430", "#ff7a4a"), ("#ffa62e", "#5a2f22", "#3f7fe0"))[i % 4]; a = Act(Char(name, shirt=c[0], hair=c[1], hair_style="none"), 5 + 6 * i); bun(a.ch, c[1]); skirt(a.ch, c[0], L=.36, r=.25); felt_hat(a.ch, c[2], "#fff4dc"); return a
def monsieur(i, name):
    c = (("#3a4fb8", "#2b2430", "#3b2f52", "#ffc23a"), ("#2fa85a", "#b0642a", "#6a3f2a", "#ff6a4a"), ("#c8453a", "#d8a03a", "#2f3f7a", "#ffd23f"), ("#e08a2a", "#3a2a30", "#4a2f6a", "#ffffff"))[i % 4]; a = Act(Char(name, shirt=c[0], hair=c[1], hair_style="none", moustache=i % 2 == 0), 8 + 5 * i); top_hat(a.ch, c[2], c[3]); tie(a.ch, c[3], bow=True); return a
def waiter(name="wa"): a = Act(Char(name, shirt="#2f2a4a", hair="#2b2430"), 9); apron(a.ch, "#fffaf0"); tie(a.ch, "#e8324a", bow=True); moust(a.ch, "#2b2430", .7); return a
def guest2(name="gs"): a = Act(Char(name, shirt="#2fa3e0", hair="#e08a34", stripes="#ffffff"), 6); return a
class Snow:
    """falling flakes inside the box lo .. hi; they leave and enter outside the picture"""
    def __init__(s, name, n, lo, hi, r=.022, v=.022, seed=1):
        R = random.Random(seed); m = T.flat("cr_flake", "#ffffff"); o0 = T.ell(name + "0", (1, 1, 1), O_, m, c="noline", seg=8, rings=6); s.lo, s.hi, s.v = V(lo), V(hi), v; s.o = []; s.sz = {}
        for i in range(n): o = o0 if i == 0 else bpy.data.objects.new(f"{name}{i}", o0.data); i and T.link(o, "noline"); o.visible_shadow = False; o.scale = (r * R.uniform(.6, 1.3),) * 3; s.sz[o.name] = o.scale.x; s.o.append((o, R.random(), R.random(), R.random(), R.uniform(.8, 1.25), R.uniform(0, 6)))
    def at(s, f):
        d = s.hi - s.lo
        for o, a, b, c, v, p in s.o: o.location = s.lo + V((d.x * a + .10 * math.sin(f * .05 + p), d.y * b, d.z * (1 - ((c + f * s.v * v / d.z) % 1.)))); near = (o.location - cam.matrix_world.translation).length; o.scale = (s.sz[o.name] * ss((near - .8) / .9) + 1e-5,) * 3
def frame3(name, x0, x1, z0, z1, y, mat, nx=1, nz=1, b=.09): return lattice(name, [(x0 - b, x0 + .02)] + [(lerp(x0, x1, i / (nx + 1)) - .02, lerp(x0, x1, i / (nx + 1)) + .02) for i in range(1, nx + 1)] + [(x1 - .02, x1 + b)], [(z0 - b, z0 + .02)] + [(lerp(z0, z1, i / (nz + 1)) - .02, lerp(z0, z1, i / (nz + 1)) + .02) for i in range(1, nz + 1)] + [(z1 - .02, z1 + b)], y - .07, y + .07, mat, .012)
def holewall(name, x0, x1, z1, y, hole, mat, uv=1.7, th=.16, z0=-.05):
    """wall as one welded sheet with a window hole (x0, x1, z0, z1)"""
    o = lattice(name, ((x0, hole[0]), (hole[1], x1)), ((z0, hole[2]), (hole[3], z1)), y, y + th, mat, 0); T.uv_box(o, uv); return o
def loaf(name, L=.30, r=.075, loc=O_, par=None, yaw=0.):
    """long bread with cuts"""
    e = _em(name); e.location = loc; e.rotation_euler = (0, 0, D2(yaw)); e.parent = par; A(e, T.ell(name + "a", (L / 2, r, r * .85), (0, 0, r * .7), mk("loaf", "#e08a34", shade=(.72, .50, .56), gloss=.2), c="noline", seg=26, rings=14), .008); n = max(3, int(L / .09))
    for i in range(n): x = L * .72 * ((i + .5) / n - .5); q = T.ell(f"{name}c{i}", (.013, r * .62, .012), (x, 0, r * .70 + r * .83 * math.sqrt(max(0, 1 - (2 * x / L) ** 2))), mk("loafc", "#ffdf98", shade=(.80, .62, .62)), c="noline", seg=12, rings=8); q.rotation_euler = (0, 0, .5); q.parent = e
    return e
def rbread(name, r=.12, loc=O_, par=None): e = _em(name); e.location = loc; e.parent = par; A(e, lathe(name + "a", [(0, 0), (r * .8, 0), (r, r * .28), (r * .88, r * .62), (r * .5, r * .86), (0, r * .92)], mk("loaf", "#e08a34", shade=(.72, .50, .56), gloss=.2), "noline", 32, smooth=True), .008); [setattr(q, "parent", e) for q in [T.ell(f"{name}c{i}", (r * .55, .012, .010), (0, (i - .5) * r * .5, r * .90), mk("loafc", "#ffdf98", shade=(.80, .62, .62)), c="noline", seg=14, rings=8) for i in range(2)]]; return e
def sack(name, loc, k=1., par=None, col="#f2dcb4"):
    e = _em(name); e.location = loc; e.scale = (k,) * 3; e.parent = par; o = lathe(name + "a", [(0, -.03), (.19, -.03), (.235, .06), (.24, .24), (.20, .42), (.12, .50), (.10, .53), (.17, .60), (.14, .61), (0, .56)], mk("sack", col, shade=(.74, .62, .74)), "noline", 36, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 + .05 * math.sin(a * 5 + v.co.z * 6) + .05 * math.sin(a * 9) * (v.co.z > .45); v.co.x *= q; v.co.y *= q * .9
    A(e, o, .010); A(e, torus(name + "r", .112, .014, (0, 0, .515), O_, WOODD, c="noline", seg=26, rs=8), .005); return e
class Oven:
    """brick bread oven with a round mouth, front to -y; door swings up; glow(k)"""
    def __init__(s, name, x, y, w=1.3, h=1.9, r=.42, zc=.98, door=True, chim=True):
        e = s.e = _em(name); e.location = (x, y, 0); s.zc, s.r = zc, r; B = tn("cr_brick", "#ffffff", tex=P.brick("cr_brk", "#d8674a", "#f0c8a8")); n = 28; bm = bmesh.new(); I_ = [(r * math.cos(a), zc + r * math.sin(a)) for a in [math.pi * i / n for i in range(n + 1)]]; I_ = [(r, zc - .30)] + I_ + [(-r, zc - .30)]
        O2 = [(w / 2, -.06), (w / 2, h), (-w / 2, h), (-w / 2, -.06)]
        def ring(y_): return [bm.verts.new((a, y_, b)) for a, b in I_], [bm.verts.new((a, y_, b)) for a, b in O2]
        a, b = ring(0); c, d = ring(.9); m = len(I_); mid = m // 2
        bm.faces.new((b[0], b[3], a[-1], a[0])); bm.faces.new([b[0], *a[:mid + 1], b[1]]); bm.faces.new([b[1], a[mid], b[2]]); bm.faces.new([b[2], *a[mid:], b[3]])
        for i in range(m): j = (i + 1) % m; bm.faces.new((a[i], c[i], c[j], a[j])).material_index = 1
        for i in range(4): j = (i + 1) % 4; bm.faces.new((b[i], b[j], d[j], d[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name + "b", bm, [B, mk("oveni", "#7a3a3a", shade=(.6, .42, .6))], "noline", smooth=False); T.uv_box(o, 1.1); A(e, o, .013)
        A(e, tubeobj(name + "ar", [V((x_, -.02, z_)) for x_, z_ in I_], .055, mk("ovar", "#ffd9a8", shade=(.76, .60, .72)), 0), .009); s.gm = T.flat("cr_fire" + name, "#ff9a3a", 1.1); q = box(name + "g", 2 * r + .02, .03, r + .34, (0, .80, zc + r / 2 - .16), s.gm, 0); q.parent = e; q.visible_shadow = False; ib(name + "sh", 2 * r + .34, .34, .08, (0, -.12, zc - .34), STONE2, .015, .009, e); ib(name + "tp", w + .16, 1.0, .10, (0, .44, h + .03), STONE2, .015, .010, e)
        if chim: ib(name + "ch", w * .52, .5, 2.4, (0, .52, h + 1.2), mk("ovch", "#c8584a"), .01, .011, e)
        s.d = None
        if door: s.d = _em(name + "d"); s.d.parent = e; s.d.location = (0, -.085, zc + r + .02); pts = [(q[0] * 1.06, q[1] - zc - r) for q in I_]; bm = bmesh.new(); f_ = [bm.verts.new((x_, -.02, z_)) for x_, z_ in pts]; b_ = [bm.verts.new((x_, .02, z_)) for x_, z_ in pts]; bm.faces.new(f_); bm.faces.new(b_[::-1]); k = len(pts); [bm.faces.new((f_[i], b_[i], b_[(i + 1) % k], f_[(i + 1) % k])) for i in range(k)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(s.d, T.mesh_obj(name + "da", bm, IRON, "noline", smooth=False), .010); A(s.d, tubeobj(name + "dh", [V((-.10, -.02, -r - .02)), V((-.10, -.075, -r - .02)), V((.10, -.075, -r - .02)), V((.10, -.02, -r - .02))], .014, GOLD, 0), .006)
grab("rubberduck3d/rkit.py", "fir"); WOODP = WOODD
def tree3(n, x, y, k=1., c="#4fb85a", par=None, z=0.):
    """round tree"""
    e = _em(n); e.location = (x, y, z); e.scale = (k,) * 3; e.parent = par; ir(n + "t", (0, 0, -.05), (0, 0, 1.5), .06, WOODD, .010, e); o = puffball(n + "c", [(0, 0, 1.95, .46), (.30, 0, 1.75, .33), (-.32, 0, 1.78, .32), (.05, -.1, 2.28, .32)], T.toon("cr_tree" + c[1:], c, shadow=(.50, .60, .80), ao=False, grad=.4), .016); o.parent = e; return e
def hill3(n, y, h, x0, x1, col, ph, dep=4., par=None, z0=-.6, ol=.02):
    """long rolling hill"""
    X = np.linspace(x0, x1, 40); G = []
    for v in np.linspace(0, 1, 9): G.append([V((x, y + dep * v, z0 + (h * (1 + .22 * math.sin(x * .8 + ph) + .10 * math.sin(x * 1.9 + ph * 2)) - z0) * math.sin(v * math.pi / 2))) for x in X])
    G.append([V((x, y + dep * 1.4, z0 - .2)) for x in X]); return grid_obj(n, G, T.toon("cr_hl" + col[1:], col, shadow=(.56, .66, .80), ao=False, grad=.4), ol=ol, par=par)
def pin(name, k=1.):
    """rolling pin along local z, root in its middle, .52 long"""
    e = _em(name); e.scale = (k,) * 3; e.rotation_mode = "QUATERNION"; A(e, lathe(name + "a", [(0, -.17), (.040, -.17), (.050, -.155), (.050, .155), (.040, .17), (0, .17)], WOODL, "noline", 28, smooth=True), .007)
    for s in (-1, 1): A(e, lathe(f"{name}h{s}", [(.012, s * .15), (.014, s * .19), (.022, s * .21), (.020, s * .25), (0, s * .262)][::s], mk("pinh", "#e8453a", gloss=.4), "noline", 20, smooth=True), .0055)
    return e
def sword(name):
    """officer's sabre along local z: root = the grip, blade up"""
    e = _em(name); e.rotation_mode = "QUATERNION"; G = [[V((-.020 * (1 - .5 * u) + .06 * u * u, 0, .05 + .62 * u)), V((.06 * u * u, -.006, .05 + .62 * u)), V((.018 * (1 - .75 * u) + .06 * u * u, 0, .05 + .62 * u)), V((.06 * u * u, .006, .05 + .62 * u))] for u in np.linspace(0, 1, 12)]; grid_obj(name + "b", G, SILV, True, .006, e, smooth=False); ir(name + "g", (0, 0, -.06), (0, 0, .05), .016, INKT, .004, e); A(e, tubeobj(name + "h", [V((-.045, 0, .05)), V((.030, 0, .05)), V((.060, 0, .02)), V((.050, 0, -.04)), V((.008, 0, -.065))], .009, GOLD, 0), .005); return e
def hold(o, p, d, up=(0, -1, 0)):
    """o's local z points along d at the place p"""
    z = V(d).normalized(); x = V(up).cross(z); x = x.normalized() if x.length > 1e-4 else V((1, 0, 0)); y = z.cross(x); o.location = p; o.rotation_quaternion = Matrix((x, y, z)).transposed().to_quaternion()
class Floured:
    """own copies of all coloured materials below some objects; set(k): 0 clean .. 1 white with flour"""
    def __init__(s, roots):
        s.m = {}
        for r in roots:
            for o in [r, *r.children_recursive]:
                if o.type != "MESH": continue
                for i, m in enumerate(o.data.materials):
                    if m is None or not m.use_nodes or m.name.startswith("skin_"): continue
                    if m.name in s.m: o.data.materials[i] = s.m[m.name][0]; continue
                    nd = next((n for n in m.node_tree.nodes if n.bl_idname == "ShaderNodeMix" and n.data_type == "RGBA" and not n.inputs["A"].is_linked and not n.inputs["B"].is_linked), None)
                    if nd is None or not any(n.bl_idname == "ShaderNodeShaderToRGB" for n in m.node_tree.nodes): continue
                    c = m.copy(); q = c.node_tree.nodes[nd.name]; s.m[m.name] = (c, q, tuple(q.inputs["A"].default_value), tuple(q.inputs["B"].default_value)); s.m[c.name] = s.m[m.name]; o.data.materials[i] = c
        s.k = None
    def set(s, k):
        if k == s.k: return
        s.k = k; w, d = T.hexrgb("#fffaf2"), T.hexrgb("#c4bcdc")
        for c, q, a, b in s.m.values(): q.inputs["A"].default_value = tuple(lerp(x, y, k) for x, y in zip(a, w)); q.inputs["B"].default_value = tuple(lerp(x, y, k) for x, y in zip(b, d))
class Bang:
    """big white flour cloud made of lumpy balls: set(f, t0, c, r, life)"""
    def __init__(s, name, n=12, seed=2):
        s.o = [puffball(f"{name}{i}", [(0, 0, 0, .62), (.48, .1, -.10, .44), (-.46, 0, -.06, .46), (.05, -.1, .38, .44), (.10, .05, -.38, .40)], FLOM, .028, 1., 26) for i in range(n)]; R = random.Random(seed); s.d = []
        for i in range(n): a = TAU * i / n * 1.618; s.d.append((V((math.cos(a) * R.uniform(.5, 1), -.25 + R.uniform(-.3, .3), .15 + .75 * math.sin(a) * R.uniform(.5, 1))), R.uniform(.8, 1.25), R.randrange(4)))
    def set(s, f, t0, c, r=.6, life=22, k=.5, floor=-9):
        for i, (o, (d, q, l)) in enumerate(zip(s.o, s.d)):
            u = (f - t0) / (life + l)
            if 0 < u < 1: o.location = V(c) + d * r * eo(u, 3) + V((0, 0, .10 * u)); o.location.z = max(o.location.z, floor); show(o, k * q * min(1, eo(clamp(u * 6), 2)) * (1 - ss((u - .22) / .78))); o.rotation_euler = (i, u * .6, i * 2)
            else: show(o, 0)

def setem(m, col, k=None):
    """colour of a flat material"""
    for n in m.node_tree.nodes:
        if n.bl_idname == "ShaderNodeEmission": n.inputs["Color"].default_value = rgba(col); k is not None and setattr(n.inputs["Strength"], "default_value", k)
def fork(name, k=1.):
    """fork along local z, root = the grip, tines up at .30"""
    e = _em(name); e.scale = (k,) * 3; e.rotation_mode = "QUATERNION"; A(e, tubeobj(name + "a", [V((0, 0, -.09)), V((0, 0, .02)), V((0, 0, .17))], .0085, SILV, 0), .004); bm = [T.bm_box(.062, .012, .020)]; bm[0].transform(Matrix.Translation((0, 0, .180)))
    for x in (-.024, 0, .024): b = T.bm_box(.011, .010, .10); b.transform(Matrix.Translation((x, 0, .235))); bm.append(b)
    A(e, merged(name + "b", bm, SILV), .0035); return e
def bitten(name, k=.2, kind="kip", x=.10):
    """the same roll with its right end bitten off"""
    e = kip(name, k, kind, False)
    for o in e.children[0].children:
        me = o.data.copy(); o.data = me; bm = bmesh.new(); bm.from_mesh(me); g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(x + (.012 if o.visible_shadow is False else 0), 0, 0), plane_no=(1, 0, .15), clear_outer=True); ed = [q for q in g["geom_cut"] if isinstance(q, bmesh.types.BMEdge)]
        if o.visible_shadow: me.materials.append(mk("bite", "#ffe7ae", shade=(.80, .66, .70))); fs = bmesh.ops.holes_fill(bm, edges=ed, sides=0)["faces"]; [setattr(q, "material_index", 1) for q in fs]
        bm.to_mesh(me); bm.free()
    return e
class Band:
    """flat ribbon through points, drawn anew every frame, with ink"""
    def __init__(s, name, n, w, mat, ol=.007): s.n, s.w, s.ol = n, w, ol; F_ = [(4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j) for i in range(n - 1) for j in range(4)] + [(3, 2, 1, 0), tuple(4 * (n - 1) + j for j in range(4))]; s.a = Dyn(name, 4 * n, F_, mat, False); s.b = Dyn(name + "_i", 4 * n, [q[::-1] for q in F_], HULLM, False); s.b.o.visible_shadow = False
    def set(s, pts, up=(0, 0, 1)):
        P_ = [V(p) for p in pts]; L = np.linspace(0, 1, len(P_)); Q = [V([float(np.interp(i / (s.n - 1), L, [p[a] for p in P_])) for a in range(3)]) for i in range(s.n)]; A_, B_ = [], []
        for i, p in enumerate(Q):
            d = (Q[min(s.n - 1, i + 1)] - Q[max(0, i - 1)]).normalized(); u = V(up); u = (u - d * u.dot(d)); u = u.normalized() if u.length > 1e-3 else V((1, 0, 0)); n_ = d.cross(u); q = p + d * (s.ol if i == s.n - 1 else -s.ol if i == 0 else 0)
            for co, c, h, t in ((A_, p, s.w / 2, .006), (B_, q, s.w / 2 + s.ol, .006 + s.ol)): co += [tuple(c + u * a * h + n_ * b * t) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        s.a.set(A_); s.b.set(B_)
def moonsign(name, kind="kip", col="#c83a4a", k=.46):
    """bracket with a hanging golden roll; returns (root, swinging part); it hangs out to local -y"""
    e = _em(name); ir(name + "r", (0, .06, .18), (0, -.62, .18), .018, IRON, .007, e); ir(name + "s", (0, .05, -.14), (0, -.40, .18), .014, IRON, .006, e); g = _em(name + "g"); g.parent = e; g.location = (0, -.42, .17); A(g, lathe(name + "d", [(0, -.026), (.30, -.026), (.30, .026), (0, .026)], mk("sg" + col[1:], col, gloss=.2), "noline", 48, smooth=False), .010); d = bpy.data.objects[name + "d"]; d.rotation_euler = X90; d.location = (0, 0, -.42); t = torus(name + "t", .285, .020, (0, 0, -.42), X90, GOLD, c="noline", seg=48, rs=8); A(g, t, .005); ir(name + "c", (0, 0, .02), (0, 0, -.13), .010, IRON, .004, g)
    for s in (-1, 1): q = kip(f"{name}k{s}", k, kind, False, g); q.location = (0, s * .062, -.44); q.scale = (1, .8, 1)
    return e, g
class FoldD:
    """sheet of dough as wide as 2*L along x and deep D along y; set(aR, aL, th, rR, rL): its right, then its left third turns over by the angles aR, aL (0 .. pi) around bends of radius rR, rL"""
    def __init__(s, name, L=.60, D=.46, par=None, n=72, mat=None):
        s.L, s.D, s.n = L, D, n; m = 10; s.m = m; N_ = (n + 1) * m; F_ = [(i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n) for j in range(m)] + [(k, k + 1, 8 - k, 9 - k) for k in range(4)] + [tuple(n * m + j for j in (9 - k, 8 - k, k + 1, k)) for k in range(4)]; s.sk = Skin(name, N_, F_, mat or DOUM, .009, par); s.o = s.sk.o; s.set(0, 0)
    def set(s, aR=0., aL=0., th=.034, rR=.05, rL=.075, L=None, D=None, hx=.36):
        L, D = L or s.L, D or s.D; h = L * hx; U = np.linspace(-L, L, s.n + 1); P_ = []
        for u in U:
            sg, a, r = (1, aR, rR) if u >= 0 else (-1, aL, rL); q = abs(u)
            if q <= h or a < 1e-4: x, z, t = q, 0., 0.
            else:
                w = q - h; t = min(a, w / r); x, z = h + r * math.sin(t), r * (1 - math.cos(t)); w -= r * t
                if w > 0: x += w * math.cos(t); z += w * math.sin(t)
            P_.append((sg * x, z, sg * t))
        co = []; c = .012
        for i, (x, z, t) in enumerate(P_):
            e = min(1, .35 + .65 * min(i, s.n - i) / 2.); hh = th / 2 * e; nx, nz = -math.sin(t), math.cos(t); d = D / 2 - .010 * (1 - e)
            for y, k in ((-d + c * .3, -.95), (-d - 0, -.45), (-d - 0, .45), (-d + c, 1.), (-d * .3, 1.), (d * .3, 1.), (d - c, 1.), (d, .45), (d, -.45), (d - c * .3, -.95)): co.append((x + nx * hh * k, y, z + th / 2 + nz * hh * k))
        s.sk.set(np.array(co))
def butter(name, w=.34, d=.26, h=.10):
    """big block of butter with rounded edges, root under it"""
    e = _em(name); ib(name + "b", w, d, h, (0, 0, h / 2), BUTM, .022, .009, e); return e
