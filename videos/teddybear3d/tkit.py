# "Why is it called a teddy bear?" in the Blender look of the popcorn Short: the plush bear, the old forest bear, Roosevelt, the cast, autumn forest parts. Import after setting BLIGHT.
# (called tkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
import os, sys, importlib.util as _iu
_H = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_H, "..", "popcorn3d")); sys.path.insert(1, os.path.join(_H, "..", "barber3d"))
from PIL import Image as _PI
def _save(im, fp, *a, _o=_PI.Image.save, **k):      # several render processes paint the same texture files: write aside, then swap in
    if not (isinstance(fp, str) and fp.endswith(".png")): return _o(im, fp, *a, **k)
    q = f"{fp}.{os.getpid()}.png"; _o(im, q, *a, **k); os.replace(q, fp)
_PI.Image.save = _save
import look as _LK
_LK.PRESETS["evening"] = dict(top="#241c52", mid="#3a2f78", hor="#5a4590", gnd="#2a2450", sun=(.55, .72, -.60), col="#ffdcae", tint=(1.08, .97, .84), k=1.)
_LK.PRESETS["autumn"] = dict(top="#5a8fd8", mid="#ffd08a", hor="#ffe6b0", gnd="#b8743c", sun=(.60, .66, -.58), col="#ffe0a8", tint=(1.10, .98, .82), k=1.)
_LK.PRESETS["studio"] = dict(top="#16305e", mid="#24508a", hor="#3f78b0", gnd="#1c2a50", sun=(.58, .70, -.60), col="#fff0cf", tint=(1.06, .99, .88), k=1.)
_LK.PRESETS["candy"] = dict(top="#2f86e8", mid="#7cc4ff", hor="#d8f0ff", gnd="#a08f98", sun=(.52, .74, -.62), col="#fff2d8", tint=(1.04, 1., .94), k=1.)
_LK.PRESETS["office"] = dict(top="#3a2030", mid="#5a3038", hor="#7a4040", gnd="#3a2030", sun=(.66, .64, -.52), col="#ffd49a", tint=(1.10, .96, .80), k=1.)
_sp = _iu.spec_from_file_location("pigkit", os.path.join(_H, "..", "piggybank3d", "kit.py")); PK = _iu.module_from_spec(_sp); sys.modules["pigkit"] = PK; _sp.loader.exec_module(PK)
globals().update({k: v for k, v in vars(PK).items() if not k.startswith("__") and k not in ("_H", "_iu", "_sp")})
from pc2 import _em, _hull, _cyl, _add, _tor
import numpy as np
C.ARM_L = .235                                  # slightly longer arms, so that hands really reach
PO.P["vig"] = .08
ASSET = os.path.join(_H, "assets"); INKM = T.flat("limb_ink", INK)
_Act0 = Act
class Act(_Act0):
    """like the shared one, but right for scaled characters too; off(k) = stands on a height"""
    def loc(s, p): q = to_local(s.x, s.y, s.yaw, p); q.z -= s.z; return tuple(q / s.ch.scale)
def hide(o, on=True): tagv(o, not on)
def flatm(n, c, s=1., a=None): return T.flat("tb_" + n, c, s, a)
def light(d, energy=None, col=None):
    sun.rotation_euler = V(d).normalized().to_track_quat("-Z", "Y").to_euler()
    if energy: sun.data.energy = T.KEY * energy
    if col: sun.data.color = T.hexrgb(col)[:3]
def glow(name, loc, r, col="#ffd86a", a=.5, flat=False):
    """soft light halo that fades to nothing at its edge; faces -y, or lies on the floor"""
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=40, radius=1); m = T.flat(f"tb_glow{col[1:]}{a}", col, 1., a); N, L = m.node_tree.nodes, m.node_tree.links; mx = next(n for n in N if n.bl_idname == "ShaderNodeMixShader")
    if not mx.inputs[0].is_linked:
        tc_ = N.new("ShaderNodeTexCoord"); ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(tc_.outputs["Object"], ln.inputs[0]); mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHERSTEP"; L.new(ln.outputs["Value"], mr.inputs[0])
        for i, v in ((1, 0.), (2, 1.), (3, a), (4, 0.)): mr.inputs[i].default_value = v
        L.new(mr.outputs[0], mx.inputs[0])
    o = T.mesh_obj(name, bm, m, "noline", smooth=False); o.location = loc; o.scale = (r,) * 3 if not isinstance(r, tuple) else (r[0], r[1], 1); o.rotation_euler = (0 if flat else math.pi / 2, 0, 0); o.visible_shadow = False; return o
class Dyn:
    """mesh whose points are set by hand; outl = also an ink hull"""
    def __init__(s, name, nv, faces, mat, smooth=True, c="noline"):
        me = bpy.data.meshes.new(name); me.from_pydata([(0, 0, 0)] * nv, [], faces); [me.materials.append(m) for m in (mat if isinstance(mat, (list, tuple)) else [mat])]
        if smooth: me.shade_smooth()
        s.o = bpy.data.objects.new(name, me); T.link(s.o, c)
    def set(s, co): s.o.data.vertices.foreach_set("co", np.asarray(co, "f4").ravel()); s.o.data.update()
class Tube:
    """rope or thread through points, redrawn every frame, with its own ink"""
    def __init__(s, name, n, r, mat, ol=.006, seg=8):
        s.n, s.r, s.ol, s.seg = n, r, ol, seg; F_ = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(n - 1) for j in range(seg)] + [tuple(range(seg))[::-1], tuple(range((n - 1) * seg, n * seg))]
        s.a = Dyn(name, n * seg, [q[::-1] for q in F_], mat); s.b = Dyn(name + "_ol", n * seg, F_, C._ink_hull_mat()); s.b.o.visible_shadow = False
    def set(s, pts, on=True):
        hide(s.a.o, not on); hide(s.b.o, not on)
        if not on: return
        P_ = np.array([tuple(p) for p in pts], float); d = np.gradient(P_, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); up = np.tile((0., 0., 1.), (len(P_), 1)); up[np.abs(d[:, 2]) > .97] = (1, 0, 0)
        u = np.cross(d, up); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-9); w = np.cross(u, d); t = np.arange(s.seg) * math.tau / s.seg; off = u[:, None] * np.cos(t)[None, :, None] + w[:, None] * np.sin(t)[None, :, None]
        s.a.set(P_[:, None] + off * s.r); Q = P_.copy(); Q[0] -= d[0] * s.ol; Q[-1] += d[-1] * s.ol; s.b.set(Q[:, None] + off * (s.r + s.ol))
def resample(pts, n):
    P_ = np.array([tuple(p) for p in pts], float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]); t = np.linspace(0, L[-1], n); return np.stack([np.interp(t, L, P_[:, i]) for i in range(3)], 1)
# ---------------------------------------------------------------- the bears
KINDS = dict(plush=dict(col="#f0a04a", sh=(.76, .52, .60), belly="#ffd796", muz="#ffe6b4", inn="#ffc98a", brow="#8a4a2a"),
             honey=dict(col="#f7c04a", sh=(.78, .56, .56), belly="#ffe6a4", muz="#fff0c0", inn="#ffdf98", brow="#9a5a20"),
             rose=dict(col="#e8806a", sh=(.76, .50, .62), belly="#ffc6a8", muz="#ffdcc4", inn="#ffb49c", brow="#8a3a3a"),
             old=dict(col="#8a6c5e", sh=(.62, .56, .74), belly="#b8988a", muz="#d9cdc8", inn="#b88f86", brow="#e4dcdc"),
             brown=dict(col="#a8643a", sh=(.66, .50, .66), belly="#d79a62", muz="#e8bd8a", inn="#d08a5a", brow="#5a2f22"),
             dark=dict(col="#6a4a5a", sh=(.62, .56, .78), belly="#9a7480", muz="#c9a8a4", inn="#a87a80", brow="#3a2434"))
EYEB = soft("tb_eye", "#24141f", shade=(.6, .6, .7), lo=0., hi=1.3); GLW = flatm("glw", "#ffffff"); NOSEM = soft("tb_nose", "#3a2230", shade=(.6, .5, .7), lo=0., hi=1.2, gloss=.7); MTH = flatm("mth", "#6a2434"); TNG = flatm("tng", "#f0708a")
def merged(name, parts, mat, c="noline"):
    """several bmeshes in one object"""
    bm = bmesh.new()
    for b in parts:
        vm = {v: bm.verts.new(v.co) for v in b.verts}
        for f_ in b.faces: g = bm.faces.new([vm[v] for v in f_.verts]); g.smooth = True
        b.free()
    return T.mesh_obj(name, bm, mat, c)
def spikes(name, items, mat):
    """locks of fur: items = (root point, direction, length, width)"""
    out = []
    for p, d, L, w in items:
        d = V(d).normalized(); b = T.bm_sphere(1, 12, 10); q = d.to_track_quat("Z", "Y").to_matrix()
        for v in b.verts: t = (v.co.z + 1) / 2; k = (1 - t) ** .75 * (.35 + t * 1.3) * 1.7; r_ = math.hypot(v.co.x, v.co.y) or 1e-6; v.co = V(p) + q @ V((v.co.x / r_ * w * k * min(1, r_ * 4), v.co.y / r_ * w * .55 * k * min(1, r_ * 4), (t - .25) * L))
        out.append(b)
    return merged(name, out, mat)
class Bear:
    """sitting bear, root = floor under it, front to -y, u = its measure (3.25 u high). Built once at size 1 and scaled.
    pose(): yaw / pitch / tilt of the head (deg; pitch > 0 looks up), lid 0 open .. .5 half .. 1 closed, wide = size of the eyes, look = (x, z) drift, brow = None | sad | angry | up | flat, mouth = stitch | smile | sad | open | o, arms = local points in u (or world Vectors), sq = squash, ear = wiggle, breathe"""
    HP = V((0, -.04, 1.62)); HC = V((0, -.06, .58)); HR = (1., .90, .90); SH = (.62, -.10, 1.42)
    def __init__(s, name, kind="plush", u=.31, ol=.011, seams=None, shaggy=None):
        k = KINDS[kind]; s.name, s.u, s.kind = name, u, kind; old = kind in ("old", "brown", "dark") if shaggy is None else shaggy; seams = not old if seams is None else seams; s.old = old; o_ = ol / u; s.ol = o_
        s.m = m = soft("tb_f_" + kind, k["col"], shade=k["sh"], lo=0., hi=1.2); bl = soft("tb_b_" + kind, k["belly"], shade=k["sh"], lo=0., hi=1.2); mz = soft("tb_m_" + kind, k["muz"], shade=(.80, .66, .76), lo=0., hi=1.2); inn = soft("tb_i_" + kind, k["inn"], shade=k["sh"], lo=0., hi=1.2); br = soft("tb_w_" + kind, k["brow"], shade=(.7, .64, .8), lo=0., hi=1.2)
        s.root = _em(name); s.root.scale = (u,) * 3; s.b = _em(name + "_b"); s.b.parent = s.root; R = random.Random(len(name) * 7 + int(u * 1000))
        def put(o, par, h=o_, tp=.25): o.parent = par; _hull(o, h, taper=tp) if h else None; return o
        def E(nm, r, loc, mt, par, h=o_, seg=32, rings=20): return put(T.ell(f"{name}_{nm}", r, loc, mt, c="noline", seg=seg, rings=rings), par, h)
        bo = T.mesh_obj(name + "_bo", T.bm_sphere(1, 40, 26), m, "noline")
        for v in bo.data.vertices: z = v.co.z; q = 1 + .16 * max(0, -z) - .10 * max(0, z); v.co = V((v.co.x * .84 * q, v.co.y * .72 * q, max(-.86, z) * .98 + .88))
        s.body = put(bo, s.b); bf = lambda x, z: -.72 * (1 + .16 * max(0, -(z - .88) / .98) - .10 * max(0, (z - .88) / .98)) * math.sqrt(max(0, 1 - (x / .84) ** 2 - ((z - .88) / .98) ** 2)); s.bf = bf
        # belly: a patch that follows the body
        bm = bmesh.new(); G = []; n = 40; pt = lambda q, t: (lambda x, z: bm.verts.new((x, bf(x, z) - .045 * (1 - q ** 4) - .002, z)))(q * .52 * math.cos(t), .82 + q * .62 * math.sin(t))
        for q in (.12, .3, .5, .7, .85, .95, 1.): G.append([pt(q, math.tau * i / n) for i in range(n)])
        bm.faces.new(G[0]); [bm.faces.new((p[i], q[i], q[(i + 1) % n], p[(i + 1) % n])) for p, q in zip(G, G[1:]) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        if sum(f_.normal.y for f_ in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
        o = T.mesh_obj(name + "_be", bm, bl, "noline"); o.parent = s.b; o.visible_shadow = False
        TH_ = flatm("thr", "#a8582c")
        def dashes(nm, pts, par, r=.013):
            q = resample(pts, 60); 
            for i in range(0, 58, 6): t = rod(f"{name}_{nm}{i}", V(q[i]), V(q[i + 3]), r, TH_, c="noline"); t.parent = par; t.visible_shadow = False
        if seams: dashes("sb", [V((0, bf(0, z) - .055, z)) for z in np.linspace(.32, 1.34, 24)], s.b)
        # head
        s.h = _em(name + "_h"); s.h.parent = s.b; s.h.location = s.HP; hd = T.mesh_obj(name + "_hd", T.bm_sphere(1, 48, 30), m, "noline"); a, b, c = s.HR
        for v in hd.data.vertices: z = v.co.z; q = 1 + .10 * max(0, -z) * (1 + z) * 2; v.co = V((v.co.x * a * q, v.co.y * b, z * c)) + s.HC
        put(hd, s.h); hf = lambda x, z: s.HC.y - b * math.sqrt(max(0, 1 - (x / a) ** 2 - (z / c) ** 2)); s.hf = hf; zc = s.HC.z
        s.ears = []
        for sx in (-1, 1):
            e = _em(f"{name}_er{sx}"); e.parent = s.h; e.location = (sx * .70, .02, zc + .62); s.ears.append(e); E(f"ea{sx}", (.36, .17, .36), (sx * .06, 0, .10), m, e, o_ * .9, 28, 18); E(f"ei{sx}", (.22, .08, .22), (sx * .05, -.125, .09), inn, e, 0, 22, 14)
        E("mz", (.47, .40, .35), (0, hf(0, -.24) + .13, zc - .24), mz, s.h, o_ * .7); my = hf(0, -.24) + .13; mf = lambda x, z: my - .40 * math.sqrt(max(0, 1 - (x / .47) ** 2 - ((z + .24) / .35) ** 2)); s.mf = mf
        E("no", (.170, .115, .118), (0, mf(0, -.06) + .02, zc - .055), NOSEM, s.h, o_ * .5, 24, 14); g = T.ell(name + "_ng", (.05, .02, .028), (-.05, mf(0, -.06) - .085, zc - .010), GLW, c="noline", seg=12, rings=8); g.parent = s.h; g.visible_shadow = False
        s.eyes, s.lids, s.brow = [], [], []
        for sx in (-1, 1):
            e = _em(f"{name}_ey{sx}"); e.parent = s.h; s.eyes.append(e); o = T.ell(f"{name}_eb{sx}", (.135, .070, .165), (0, 0, 0), EYEB, c="noline", seg=28, rings=18); o.parent = e; o.visible_shadow = False
            for i, (r_, x, z) in enumerate(((.050, -.042, .062), (.026, .048, -.060))): g = T.ell(f"{name}_eg{sx}{i}", (r_, .016, r_ * 1.1), (x, -.070 + .012 * i, z), GLW, c="noline", seg=14, rings=8); g.parent = e; g.visible_shadow = False
            l = _em(f"{name}_li{sx}"); l.parent = e; bm = bmesh.new(); G = []
            for i in range(17):                         # upper lid: a quarter ball that turns down over the eye
                a_ = D2(-90 + 180 * i / 16); G.append([bm.verts.new((.165 * math.sin(a_) , -.200 * math.cos(a_) * math.cos(D2(t)), .200 * math.cos(a_) * math.sin(D2(t)))) for t in range(0, 121, 12)])
            for p, q in zip(G, G[1:]): [bm.faces.new((p[j], q[j], q[j + 1], p[j + 1])) for j in range(10)]
            bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            if sum((f_.normal.dot(f_.calc_center_median()) for f_ in bm.faces)) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
            o = T.mesh_obj(f"{name}_lm{sx}", bm, m, "noline"); o.parent = l; o.visible_shadow = False; s.lids.append(l)
            ln = [V((.172 * math.sin(D2(t)), -.207 * math.cos(D2(t)), 0)) for t in range(-84, 85, 12)]
            for i, (p, q) in enumerate(zip(ln, ln[1:])): o = rod(f"{name}_le{sx}{i}", p, q, .020, INKM, c="noline"); o.parent = l; o.visible_shadow = False
            w = _em(f"{name}_bw{sx}"); w.parent = s.h; s.brow.append(w)
            if old: o = spikes(f"{name}_bq{sx}", [((-sx * .10 + sx * .07 * i, 0, .0), (sx * .7, -.3, .25 - .20 * i), .20, .055) for i in range(4)], br); put(o, w, o_ * .5)
            else: o = T.ell(f"{name}_bq{sx}", (.125, .035, .034), (0, 0, 0), br, c="noline", seg=18, rings=10); o.parent = w
            o.visible_shadow = False
        L_ = lambda nm, pts, r=.020: [setattr(q, "parent", par) or setattr(q, "visible_shadow", False) for par in [s.mouths.setdefault(nm.split("_")[0], _em(f"{name}_mo_{nm.split('_')[0]}"))] for q in [rod(f"{name}_{nm}{i}", V((p[0], mf(*p) - .010, zc + p[1])), V((q[0], mf(*q) - .010, zc + q[1])), r, INKM, c="noline") for i, (p, q) in enumerate(zip(pts, pts[1:]))]]
        s.mouths = {}; arc_ = lambda cx, cz, rx, rz, a0, a1, n=8: [(cx + rx * math.cos(D2(lerp(a0, a1, i / n))), cz + rz * math.sin(D2(lerp(a0, a1, i / n)))) for i in range(n + 1)]
        for nm in ("stitch", "smile", "sad"): L_(nm + "_v", [(0, -.15), (0, -.30)])
        L_("stitch_l", arc_(-.085, -.30, .085, .055, 180, 360)); L_("stitch_r", arc_(.085, -.30, .085, .055, 180, 360)); L_("smile_a", arc_(0, -.25, .235, .165, 195, 345, 12)); L_("sad_a", arc_(0, -.44, .15, .10, 20, 160, 10))
        e = _em(name + "_mo_open"); s.mouths["open"] = e; s.op = e; o = T.ell(name + "_moo", (.20, .10, .20), (0, 0, 0), MTH, c="noline", seg=24, rings=16); o.parent = e; _hull(o, .024, taper=0); o.visible_shadow = False; o = T.ell(name + "_mot", (.125, .06, .085), (0, -.055, -.095), TNG, c="noline", seg=18, rings=10); o.parent = e; o.visible_shadow = False
        for e in s.mouths.values(): e.parent = s.h
        s.op.location = (0, mf(0, -.42) + .03, zc - .42)
        for sx in (-1, 1): x, z = sx * .60, -.16; o = T.ell(f"{name}_ck{sx}", (.13, .03, .085), (x, hf(x, z) - .004 + .012, zc + z), flatm("ck" + kind, k["inn"]) if old else flatm("ckp", "#ff9a7a"), c="noline", seg=18, rings=8); o.rotation_euler = (0, 0, sx * .72); o.parent = s.h; o.visible_shadow = False; hide(o, old)
        if seams: dashes("sh", [V((0, s.HC.y - .915 * math.cos(D2(t)), zc + .915 * math.sin(D2(t)))) for t in range(28, 130, 6)], s.h)
        # limbs: arms hang from the shoulder along -z, legs point forward
        s.arm, s.leg = [], []
        for sx in (1, -1):
            e = _em(f"{name}_ar{sx}"); e.parent = s.b; e.location = (sx * s.SH[0], s.SH[1], s.SH[2]); s.arm.append(e); o = T.mesh_obj(f"{name}_am{sx}", T.bm_sphere(1, 26, 20), m, "noline")
            for v in o.data.vertices: z = v.co.z; q = 1 + .22 * max(0, -z) - .10 * max(0, z); v.co = V((v.co.x * .225 * q, v.co.y * .225 * q, z * .60 - .42))
            put(o, e, o_ * .9)
            if seams: E(f"ap{sx}", (.13, .05, .15), (0, -.215, -.78), inn, e, 0, 18, 10)
            e = _em(f"{name}_lg{sx}"); e.parent = s.b; e.location = (sx * .50, -.20, .34); s.leg.append(e); o = T.mesh_obj(f"{name}_lm_{sx}", T.bm_sphere(1, 28, 20), m, "noline")
            for v in o.data.vertices: y = v.co.y; v.co = V((v.co.x * .31, y * .56 - .42, v.co.z * .31))
            put(o, e, o_ * .9); o = T.mesh_obj(f"{name}_ft{sx}", T.bm_sphere(1, 28, 20), m, "noline")
            for v in o.data.vertices: v.co = V((v.co.x * .335, v.co.y * .20 - .93, v.co.z * .43 + .14))
            put(o, e, o_ * .9); E(f"so{sx}", (.21, .055, .28), (0, -1.105, .14), inn, e, 0, 22, 12)
            if old: [E(f"tw{sx}{i}", (.045, .075, .055), ((i - 1) * .16, -1.10, .56 - .05 * abs(i - 1)), NOSEM, e, 0, 10, 8) for i in range(3)]
        if old:
            it = [((sx * .93 * math.cos(D2(t)), .02, zc + .86 * math.sin(D2(t))), (sx * math.cos(D2(t - 34)), .1, math.sin(D2(t - 34))), (.46 + .08 * R.random()), .15) for sx in (-1, 1) for t in (-48, -24, 0)] + [((x, -.06, zc + .84), (x * 2, -.2, 1), .30, .085) for x in (-.16, 0, .17)]
            put(spikes(name + "_fu", it, m), s.h).visible_shadow = False; it = [((sx * .80, -.05, z), (sx, -.1, -.9), .34, .12) for sx in (-1, 1) for z in (.42, .66, .92)]; put(spikes(name + "_fb", it, m), s.b)
            put(spikes(name + "_fc", [((x, bf(x, 1.36) - .01, 1.40), (x * 1.2, -.42, -1), .32, .10) for x in (-.26, -.09, .09, .26)], bl), s.b, o_ * .6)
        s.at(0, 0); s.pose()
    def at(s, x, y, z=0, yaw=0): s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, D2(yaw)); return s
    def aim(s, i, p, k=1.):
        """arm i (0 = its left, +x) points to p: local in u, or a world Vector"""
        e = s.arm[i]
        if isinstance(p, V): bpy.context.view_layer.update(); p = s.b.matrix_world.inverted() @ p
        d = V(p) - V(e.location); L = d.length; e.rotation_mode = "QUATERNION"; e.rotation_quaternion = d.to_track_quat("-Z", "Y"); q = max(.80, min(1.35, L / 1.0)) if k is None else k; e.scale = (1, 1, q)
    def pose(s, yaw=0, pitch=0, tilt=0, lid=0., wide=1., look=(0, 0), brow=None, mouth="stitch", open_=1., arms=((.92, -.62, .74), (-.92, -.62, .74)), sq=1., ear=0., lean=0., roll=0., legs=(0, 0), k=1., hz=0., lids=None, armk=1.):
        s.root.scale = (max(k, 0) * s.u,) * 3; s.b.scale = (sq ** -.5, sq ** -.5, sq); s.b.rotation_euler = (D2(lean), D2(roll), 0); s.h.rotation_euler = (-D2(pitch), D2(tilt), D2(yaw)); s.h.location = s.HP + V((0, 0, hz)); zc = s.HC.z
        for i, (sx, e, l, w) in enumerate(zip((-1, 1), s.eyes, s.lids, s.brow)):
            x, z = sx * (.385 + .05 * (wide - 1)) + look[0] * .06, .14 + look[1] * .05 + .03 * (wide - 1); e.location = (x, s.hf(x, z) + .015, zc + z); e.rotation_euler = (-.12, 0, sx * .42); e.scale = (wide, 1, wide); q = lids[i] if lids else lid; l.rotation_euler = (D2(-lerp(100, -48, clamp(q))) , 0, 0); hide(l, q < .02)
            hide(w, brow is None); bz, ba = dict(sad=(.47, -.40), angry=(.40, .40), up=(.54, -.12), flat=(.40, .02)).get(brow, (.4, 0)); bz += .10 * (wide - 1); bx = sx * .385; w.location = (bx, s.hf(bx, bz) - .03, zc + bz); w.rotation_euler = (0, -sx * ba, sx * .36)
        for n, e in s.mouths.items(): hide(e, n != ("open" if mouth == "o" else mouth))
        if mouth in ("open", "o"): q = .55 if mouth == "o" else 1.; s.op.scale = (q * (.8 + .35 * open_), 1, q * (.35 + 1.05 * open_))
        for sx, e in zip((-1, 1), s.ears): e.rotation_euler = (0, sx * (.10 + ear), 0)
        for i, p in enumerate(arms): s.aim(i, p, armk) if p is not None else None
        for sx, e, a in zip((1, -1), s.leg, legs): e.rotation_euler = (-D2(a), 0, sx * .30)
    def hw(s, i): bpy.context.view_layer.update(); return s.arm[i].matrix_world @ V((0, 0, -.90))
    def w(s, p): bpy.context.view_layer.update(); return s.b.matrix_world @ V(p)
def bblink(f, seed=0, per=83): n = (f + seed * 31) % per; return (0, .5, 1, 1, .5)[n] if n < 5 else 0
def bake(bear, name):
    """one mesh out of a posed bear, in units of u: hundreds of copies cost nearly nothing"""
    bpy.context.view_layer.update(); inv = bear.root.matrix_world.inverted(); bm = bmesh.new(); mats = []
    for o in bear.root.children_recursive:
        if o.type != "MESH" or o.hide_render: continue
        t = o.data.copy(); t.transform(inv @ o.matrix_world); mp = []
        for m in o.data.materials:
            if m not in mats: mats.append(m)
            mp.append(mats.index(m))
        n = len(bm.faces); bm.from_mesh(t); bm.faces.ensure_lookup_table()
        for q in bm.faces[n:]: q.material_index = mp[min(q.material_index, len(mp) - 1)]
        bpy.data.meshes.remove(t)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in mats]; [setattr(p, "use_smooth", True) for p in me.polygons]; return me
def inst(name, me, u=.1, loc=(0, 0, 0), yaw=0, c="noline"): o = bpy.data.objects.new(name, me); T.link(o, c); o.scale = (u,) * 3; o.location = loc; o.rotation_euler = (0, 0, D2(yaw)); return o
# ---------------------------------------------------------------- the cast (same clothes in every scene)
def plump(ch, k=1.30):
    """a round belly for the torso bean and its outline"""
    for o in (ch.torso, *[q for q in ch.torso.children if q.type == "MESH"]):
        for v in o.data.vertices: z = v.co.z / C.TOR_RZ; q = 1 + (k - 1) * math.exp(-((z + .28) / .62) ** 2); v.co.x *= q; v.co.y *= q
    bv = BVHTree.FromObject(ch.torso, bpy.context.evaluated_depsgraph_get()) if False else None
    bm = bmesh.new(); bm.from_mesh(ch.torso.data); bv = BVHTree.FromBMesh(bm); bm.free(); return lambda x, z: (bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0] or V((0, -.05, 0))).y
def walrus(ch, col="#7a4420"):
    """big friendly brush moustache"""
    m = soft("tb_mo" + col[1:], col, shade=(.62, .50, .68), lo=0., hi=1.2, gloss=.25); P_ = []
    for s in (-1, 1):
        b = T.bm_sphere(1, 24, 14)
        for v in b.verts: x, y, z = v.co; t = (x + 1) / 2; q = 1 - .62 * t ** 2; v.co = V((s * (x * .066 + .054), y * .026 * q, (z * .030 * q - .026 * t * t + .010 * math.sin(math.pi * t)))) 
        if s < 0: bmesh.ops.reverse_faces(b, faces=b.faces[:])
        P_.append(b)
    o = merged(ch.name + "_wal", P_, m, "noline"); o.location = (.005, -RY * .985, -RZ * .355); o.rotation_euler = (.06, 0, 0); _add(ch, o, .009)
def specs(ch, R=.061, col="#4a2f3a"):
    m = soft("tb_sp" + col[1:], col, shade=(.7, .6, .8), lo=0., hi=1.2)
    for s in (-1, 1):
        o = torus(f"{ch.name}_gl{s}", R, .0085, (.004 + s * .064, -RY * 1.045, .002), X90, m, c="noline", seg=36, rs=8); o.rotation_euler = (math.pi / 2, 0, s * .20); o.parent = ch.head; o.visible_shadow = False
        g = _cyl(f"{ch.name}_gs{s}", R * .97, .002, (.004 + s * .064, -RY * 1.030, .002), T.flat("tb_lens", "#dff4ff", 1., .05)); g.rotation_euler = (math.pi / 2, 0, s * .20); g.parent = ch.head; g.visible_shadow = False
        a = rod(f"{ch.name}_ga{s}", V((s * .124, -RY * 1.00, .004)), V((s * RX * .86, -RY * .62, .014)), .0075, m, c="noline"); a.parent = ch.head; a.visible_shadow = False
    b = rod(f"{ch.name}_gb", V((-.008, -RY * 1.058, .012)), V((.012, -RY * 1.058, .012)), .0080, m, c="noline"); b.parent = ch.head; b.visible_shadow = False
def roosevelt(name="tr", seed=4, hat=True):
    """our president: round, tan hunting jacket, red neckerchief, round glasses, brush moustache, broad hat"""
    a = Act(Char(name, shirt="#c98a3e", hair="#8a5426", hair_style="none" if hat else "mop"), seed); ch = a.ch; fr = plump(ch); specs(ch); walrus(ch); a.fr = fr
    if hat: stetson(ch, "#d9b070", "#7a3a2a")
    dk = mk("trd", "#9a5f28", shade=(.62, .52, .68))
    for sx in (-1, 1): o = patch(f"{name}_lap{sx}", [tuple(sorted((sx * .012, sx * .050))) + (.165,), tuple(sorted((sx * .010, sx * .066))) + (.120,), tuple(sorted((sx * .008, sx * .040))) + (.060,), tuple(sorted((sx * .006, sx * .012))) + (.015,)], fr, .009, dk, n=6); o.parent = ch.torso; _hull(o, .0035, taper=0)
    k = lathe(name + "_nk", [(0, .012), (.060, .010), (.074, -.010), (.050, -.042), (.016, -.066), (0, -.068)], mk("trk", "#e2443a", shade=(.66, .48, .66)), "noline", 24, smooth=True); k.scale.y = .62; k.location = (0, fr(0, .15) + .022, .172); k.parent = ch.torso; _hull(k, .004, taper=0)
    for z in (-.012, -.052): q = _cyl(f"{name}_bt{z}", .0125, .012, (0, fr(0, z) - .004, z), GOLD, X90); q.parent = ch.torso; _hull(q, .003, taper=0)
    o = patch(name + "_blt", [(-.150, .150, -.082), (-.150, .150, -.112)], fr, .008, mk("trb", "#6a3a26", shade=(.62, .5, .7)), n=24); o.parent = ch.torso; _hull(o, .003, taper=0); o = box(name + "_bk", .040, .014, .040, (0, fr(0, -.097) - .013, -.097), GOLD, .004); o.parent = ch.torso; _hull(o, .003, taper=0); return a
def braces(ch, col="#5a3a26"):
    fr = _tor(ch); m = mk("brc" + col[1:], col)
    for sx in (-1, 1): o = patch(f"{ch.name}_br{sx}", [(sx * .060 - .010, sx * .060 + .010, z) for z in (.16, .10, .04, -.02, -.08, -.13)], fr, .008, m, n=3); o.parent = ch.torso; _hull(o, .003, taper=0)
def helper1(name="ha", seed=7): a = Act(Char(name, shirt="#3fa564", hair="#d99a4a", hair_style="none"), seed); felt_hat(a.ch, "#f2d27a", "#d8463c"); braces(a.ch, "#8a4a2a"); return a
def helper2(name="hb", seed=2): a = Act(Char(name, shirt="#4a86e0", hair="#3a2a30", hair_style="none", moustache=True), seed); bowler(a.ch, "#7a4a8a", "#ffc23a"); braces(a.ch, "#3a2f6a"); return a
def kid(name="kd", seed=5):
    """today's kid in striped pyjamas"""
    return Act(Char(name, shirt="#38b8a4", stripes="#fff1c8", hair="#7a3a24", scale=.92), seed)
def artist(name="at", seed=6): a = Act(Char(name, shirt="#8a5bd8", hair="#2b2430", hair_style="none", moustache=True), seed); beret(a.ch, "#e2466a", "#ffd23f"); apron(a.ch, "#fff3d8"); tie(a.ch, "#ffc23a", bow=True); return a
def skirt(ch, col, z0=-.05, L=.30, r=.215):
    m = mk("sk" + col[1:], col); o = lathe(ch.name + "_sk", [(0, z0), (.118, z0), (.150, z0 - .07), (r * .93, z0 - L * .75), (r, z0 - L), (r * .90, z0 - L), (0, z0 - L * .6)], m, "noline", 44, smooth=True); 
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 + .05 * math.sin(a * 9) * clamp((z0 - v.co.z) / L); v.co.x *= q; v.co.y *= q * .92
    o.parent = ch.torso; _hull(o, .010, taper=.2); return o
def shopman(name="sm", seed=8): a = Act(Char(name, shirt="#e8503f", hair="#3a2430", moustache=True), seed); apron(a.ch, "#fff6e4"); tie(a.ch, "#2f6fc8", bow=True); return a
def shopwoman(name="sw", seed=3): a = Act(Char(name, shirt="#3f7fe0", hair="#b0502c"), seed); bun(a.ch, "#b0502c"); skirt(a.ch, "#3f7fe0"); apron(a.ch, "#ffd9e4"); return a
def citizen(i, name):
    c = [("#ffb52e", "#7a3f22", None), ("#e2466a", "#2b2430", "f"), ("#5ab85a", "#d9843a", None), ("#8a5bd8", "#5a3a26", "b"), ("#3fa8d8", "#e8b04a", "s"), ("#f07a34", "#3a2a30", None)][i % 6]; a = Act(Char(name, shirt=c[0], hair=c[1], hair_style="none" if c[2] in ("f", "b") else "mop", scale=(.92, 1, .86, 1, 1, .92)[i % 6]), 3 + 5 * i)
    if c[2] == "f": felt_hat(a.ch, "#ffd98a", "#e2466a", feather="#3fa8d8")
    if c[2] == "b": bowler(a.ch, "#4a3a6a", "#ffc23a")
    if c[2] == "s": bun(a.ch, c[1]); skirt(a.ch, c[0])
    return a
def girlkid(name="gk", seed=9): a = Act(Char(name, shirt="#ff8fb4", hair="#e0a040", scale=.86), seed); pigtails(a.ch, "#e0a040", "#4ab0ff"); skirt(a.ch, "#ff8fb4"); return a
# ---------------------------------------------------------------- forest parts
AUT = ("#f0862c", "#ffb52e", "#dc4a2c", "#f7cf4a", "#c8642a")
def leafpaint(name, base, size=512):
    """painted crowd of leaves for crowns and bushes"""
    def fn(d, S):
        R = random.Random(name); d.rectangle((0, 0, *S), fill=base); c0 = tuple(int(base[i:i + 2], 16) for i in (1, 3, 5))
        for i in range(330):
            x, y, r, a = R.uniform(0, S[0]), R.uniform(0, S[1]), R.uniform(13, 24), R.uniform(0, 6.3); k = R.choice((.86, .93, 1.07, 1.13)); c = tuple(min(255, int(q * k)) for q in c0)
            for ox in (-S[0], 0, S[0]):
                for oy in (-S[1], 0, S[1]):
                    X, Y = x + ox, y + oy
                    if -40 < X < S[0] + 40 and -40 < Y < S[1] + 40: d.polygon([(X + r * u * math.cos(a) - r * v * math.sin(a), Y + r * u * math.sin(a) + r * v * math.cos(a)) for u, v in ((-1, 0), (-.3, .42), (.4, .36), (1, 0), (.4, -.36), (-.3, -.42))], fill=c)
    return tex("tb_leaf_" + name, (size, size), fn)
CROWN = [T.toon(f"tb_cr{i}", "#ffffff", tex=leafpaint(f"c{i}", c), shadow=(.66, .44, .66)) for i, c in enumerate(AUT)]; BUSHM = [T.toon(f"tb_bu{i}", "#ffffff", tex=leafpaint(f"b{i}", c), shadow=(.52, .50, .74)) for i, c in enumerate(("#8a9a3a", "#c08a34", "#6f8a44"))]
def sph_uv(o, k=1.):
    """leaf texture on round things, no seam pinch in view"""
    me = o.data; uv = me.uv_layers.new().data if not me.uv_layers else me.uv_layers.active.data
    for p in me.polygons:
        n = p.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        for li in p.loop_indices: v = me.vertices[me.loops[li].vertex_index].co; uv[li].uv = {0: (v.y, v.z), 1: (v.x, v.z), 2: (v.x, v.y)}[ax] if k == 1 else tuple(q * k for q in {0: (v.y, v.z), 1: (v.x, v.z), 2: (v.x, v.y)}[ax])
def puffball(name, parts, mat, ol=.018, uvk=.8, seg=22):
    """cloud of lumpy balls in one object, outline only outside: parts = (x, y, z, r)"""
    R = random.Random(name); L_ = []
    for x, y, z, r in parts:
        b = T.bm_sphere(1, seg, seg * 2 // 3); ph = [R.uniform(0, 6) for _ in range(3)]
        for v in b.verts: n = v.co.normalized(); q = 1 + .05 * math.sin(n.x * 7 + ph[0]) + .05 * math.sin(n.z * 8 + ph[1]) + .04 * math.sin(n.y * 7 + ph[2]); v.co = n * r * q + V((x, y, z))
        L_.append(b)
    o = merged(name, L_, mat); sph_uv(o, uvk); _hull(o, ol, taper=.2); return o
def barktex(base="#8a5238", dark="#5a3030", light_="#a86a48"):
    def fn(d, S):
        R = random.Random(4); w, h = S; d.rectangle((0, 0, w, h), fill=base)
        for i in range(34):
            x = R.uniform(0, w); y = R.uniform(-h * .2, h); L = R.uniform(.12, .5) * h; c = R.choice((dark, dark, light_)); W_ = R.uniform(5, 11)
            for ox in (-w, 0, w):
                for oy in (-h, 0): q = [(x + ox + 9 * math.sin(j * .9 + i), y + oy + L * j / 8) for j in range(9)]; d.line(q, fill=c, width=int(W_), joint="curve")
    return tex("tb_bark" + base[1:], (512, 512), fn)
BARKM = T.toon("tb_bark", "#ffffff", tex=barktex(), shadow=(.56, .46, .74)); BARKF = T.toon("tb_barkf", "#ffffff", tex=barktex("#a06a58", "#7e4c50", "#b98268"), shadow=(.66, .56, .80))
def trunk(name, x, y, r=.2, h=5., mat=None, seed=1, ol=.014, roots=5):
    """trunk with a flared foot and roots, no underside in sight"""
    R = random.Random(seed); seg = 40; bm = bmesh.new(); uv = bm.loops.layers.uv.new(); zs = [-.12, 0, .06, .14, .26, .45, .8, 1.3, 2., 2.9, h]; G = []; ph = R.uniform(0, 6); lx, ly = R.uniform(-.05, .05), R.uniform(-.03, .03)
    for z in zs:
        q = max(0, 1 - max(z, 0) / .5); row = []
        for i in range(seg): a = math.tau * i / seg; rr = r * (1 - .035 * max(0, z)) * (1 + q ** 2.2 * (.42 + .55 * max(0, math.cos(a * roots + ph)) ** 2)) * (1 + .03 * math.sin(a * 3 + z * 1.7 + ph)); row.append(bm.verts.new((rr * math.cos(a) + lx * z, rr * math.sin(a) + ly * z, z)))
        G.append(row)
    for j in range(len(zs) - 1):
        for i in range(seg):
            f_ = bm.faces.new((G[j][i], G[j][(i + 1) % seg], G[j + 1][(i + 1) % seg], G[j + 1][i])); f_.smooth = True
            for l, (a, z) in zip(f_.loops, ((i, zs[j]), (i + 1, zs[j]), (i + 1, zs[j + 1]), (i, zs[j + 1]))): l[uv].uv = (a / seg * max(1, round(r * 7)), z * .55)
    bm.faces.new(G[-1]); o = T.mesh_obj(name, bm, mat or BARKM, "noline"); o.location = (x, y, 0); _hull(o, ol, taper=.2); return o
def leaf_mesh(name, items, mat):
    """many loose leaves in one object: items = (position, size, euler)"""
    bm = bmesh.new(); sh = [(0, -1), (.42, -.45), (.95, -.25), (.50, .15), (.62, .75), (0, .55), (-.62, .75), (-.50, .15), (-.95, -.25), (-.42, -.45)]
    for p, s_, e in items: q = Euler(e).to_matrix(); bm.faces.new([bm.verts.new(V(p) + q @ V((x * s_, y * s_, .10 * s_ * abs(x)))) for x, y in sh])
    return T.mesh_obj(name, bm, mat, "noline", smooth=False)
LEAFM = [mk("lf" + c[1:], c, shade=(.74, .56, .66)) for c in AUT]
class Leaves:
    """falling or whirling single leaves with ink"""
    def __init__(s, name, n, size=.055):
        s.o = []
        for i in range(n): o = leaf_mesh(f"{name}{i}", [((0, 0, 0), size * (.8 + .4 * ((i * 7) % 5) / 4), (0, 0, 0))], LEAFM[i % 5]); _solid(o, size * .10); _hull(o, .005, taper=0); s.o.append(o)
    def reset(s): [show(o, 0) for o in s.o]
    def fall(s, f, box_, sp=.018, seed=1, wind=.006):
        """endless gentle fall inside box_ = (x0, x1, y0, y1, z0, z1); each leaf shrinks to nothing at the ends of its way"""
        x0, x1, y0, y1, z0, z1 = box_; H = z1 - z0
        for i, o in enumerate(s.o): r = random.Random(i * 11 + seed); v = sp * r.uniform(.7, 1.4); T_ = H / v; t = (f + r.uniform(0, T_)) % T_; u = t / T_; x = r.uniform(x0, x1) + wind * t + .10 * math.sin(t * .09 + i); o.location = (x, r.uniform(y0, y1), z1 - v * t); o.rotation_euler = (1.1 + .7 * math.sin(t * .11 + i), .6 * math.sin(t * .13 + i * 2), t * .05 + i); show(o, min(1, u * 9, (1 - u) * 9))
def _solid(o, t):
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=t); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free()
# ---------------------------------------------------------------- pictures on paper
def pic(name, path, w, h, loc, par=None, em=1., d=.004, toon_=False, c="noline"):
    """thin upright board with a picture on its front (-y)"""
    m = bpy.data.materials.get("tbp_" + name) or (T.toon("tbp_" + name, "#ffffff", tex=path, shadow=(.72, .66, .86), ao=False, grad=.3) if toon_ else emit_tex("tbp_" + name, path, em)); o = box(name, w, d, h, loc, m, 0, c=c); uvplane(o); o.parent = par; o.visible_shadow = False; return o
class Sheet:
    """sheet of paper w x h that can bend: shape(fn) with fn(u, v) -> world point (u from left, v from top); front texture, plain back, ink rim"""
    def __init__(s, name, path, w, h, nx=14, ny=18, back="#fff3d8", ol=.007):
        s.w, s.h, s.nx, s.ny = w, h, nx, ny; F_ = [(j * (nx + 1) + i, (j + 1) * (nx + 1) + i, (j + 1) * (nx + 1) + i + 1, j * (nx + 1) + i + 1) for j in range(ny) for i in range(nx)]; n = (nx + 1) * (ny + 1); s.uv = np.array([(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)])
        m = T.toon("tbs_" + name, "#ffffff", tex=path, shadow=(.76, .70, .88), ao=False, grad=.25); m.use_backface_culling = True; b = T.toon("tbs_bk" + back[1:], back, shadow=(.76, .70, .88), ao=False, grad=.25); b2 = b if b.use_backface_culling else b; b2.use_backface_culling = True
        s.m = m; s.f = Dyn(name + "_f", n, F_, m); me = s.f.o.data; uv = me.uv_layers.new().data; li = [l.vertex_index for l in me.loops]; uv.foreach_set("uv", np.stack([s.uv[li][:, 0], 1 - s.uv[li][:, 1]], 1).astype("f4").ravel()); s.b = Dyn(name + "_b", n, [q[::-1] for q in F_], b2)
        rim = [i for i in range(nx + 1)] + [j * (nx + 1) + nx for j in range(1, ny + 1)] + [ny * (nx + 1) + i for i in range(nx - 1, -1, -1)] + [j * (nx + 1) for j in range(ny - 1, 0, -1)]; s.rim = rim; s.t = Tube(name + "_r", len(rim) + 1, ol, INKM, 0.0001, 6); s.t.b.o.hide_render = True; s.b.o.visible_shadow = False
    def shape(s, fn, on=True):
        for q in (s.f.o, s.b.o, s.t.a.o): hide(q, not on)
        if not on: return
        co = np.array([tuple(fn(u, v)) for u, v in s.uv]); s.f.set(co); s.b.set(co); r = co[s.rim + s.rim[:1]]; s.t.set(r); s.t.b.o.hide_render = True
    def tex(s, path):
        for n in s.m.node_tree.nodes:
            if n.bl_idname == "ShaderNodeTexImage": n.image = bpy.data.images.load(path, check_existing=True)
def cam_quad(d, fov, asp=9 / 16):
    """picture plane at distance d in front of the camera: fn(u, v) -> world point (fills the frame exactly at 1)"""
    M = cam.matrix_world; h = d * math.tan(D2(fov) / 2); return lambda u, v, k=1.: M @ V(((u - .5) * 2 * h * asp * k, (.5 - v) * 2 * h * k, -d))
# ---------------------------------------------------------------- rooms: everything "noline" with its own ink hull, so no line can flicker
def ib(name, sx, sy, sz, loc, mat, bev=.012, ol=.008, par=None):
    b_ = loc[2] - sz / 2
    if par is None and -.03 < b_ < .015: sz += b_ + .07; loc = (loc[0], loc[1], loc[2] - (b_ + .07) / 2)      # stands on the floor: goes a little into it, so its lower edge never flashes there
    o = box(name, sx, sy, sz, loc, mat, bev, c="noline"); _hull(o, ol, taper=0) if ol else None; o.parent = par; return o
def ir(name, a, b, r, mat, ol=.006, par=None): o = rod(name, V(a), V(b), r, mat, c="noline"); _hull(o, ol, taper=0) if ol else None; o.parent = par; return o
def ic(name, r, h, loc, mat, rot=None, ol=.007, par=None): o = _cyl(name, r, h, loc, mat, rot); _hull(o, ol, taper=0) if ol else None; o.parent = par; return o
def lattice(name, vs, hs, y0, y1, m, ol=.008):
    """window frame as ONE welded solid; vs / hs = (from, to) of each bar"""
    X = sorted({q for b in vs for q in b}); Z = sorted({q for b in hs for q in b}); n, k = len(X) - 1, len(Z) - 1; bm = bmesh.new(); G = {}
    def v(i, j, y):
        if (i, j, y) not in G: G[i, j, y] = bm.verts.new((X[i], (y0, y1)[y], Z[j]))
        return G[i, j, y]
    on = lambda i, j: 0 <= i < n and 0 <= j < k and (any(a <= X[i] and X[i + 1] <= b for a, b in vs) or any(a <= Z[j] and Z[j + 1] <= b for a, b in hs))
    for i in range(n):
        for j in range(k):
            if not on(i, j): continue
            bm.faces.new((v(i, j, 0), v(i + 1, j, 0), v(i + 1, j + 1, 0), v(i, j + 1, 0))); bm.faces.new((v(i, j, 1), v(i, j + 1, 1), v(i + 1, j + 1, 1), v(i + 1, j, 1)))
            for a, b, o in (((i, j), (i + 1, j), (i, j - 1)), ((i + 1, j), (i + 1, j + 1), (i + 1, j)), ((i + 1, j + 1), (i, j + 1), (i, j + 1)), ((i, j + 1), (i, j), (i - 1, j))):
                if not on(*o): bm.faces.new((v(*a, 0), v(*a, 1), v(*b, 1), v(*b, 0)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = T.mesh_obj(name, bm, m, "noline", smooth=False); _hull(o, ol, taper=0) if ol else None; return o
def window(name, x, z, w, h, y, path, m, em=1.2, nx=1, nz=1, sill=True):
    """picture of the outside behind a frame with nx x nz crossbars; y = the wall"""
    o = pic(name + "v", path, w, h, (x, y - .012, z), em=em, d=.02); b, c = .075, .032
    lattice(name + "f", [(x - w / 2 - b, x - w / 2 + .01)] + [(x - w / 2 + w * i / (nx + 1) - c / 2, x - w / 2 + w * i / (nx + 1) + c / 2) for i in range(1, nx + 1)] + [(x + w / 2 - .01, x + w / 2 + b)], [(z - h / 2 - b, z - h / 2 + .01)] + [(z - h / 2 + h * i / (nz + 1) - c / 2, z - h / 2 + h * i / (nz + 1) + c / 2) for i in range(1, nz + 1)] + [(z + h / 2 - .01, z + h / 2 + b)], y - .085, y + .02, m)
    if sill: ib(name + "s", w + .30, .20, .055, (x, y - .09, z - h / 2 - b - .010), m, .012)
    return o
def wallpaint(d, S, base, stripe=None, dot=None, n=8):
    w, h = S; d.rectangle((0, 0, w, h), fill=base)
    if stripe: [d.rectangle((w * i / n, 0, w * (i + .5) / n, h), fill=stripe) for i in range(n)]
    if dot: [d.ellipse((w * (i + .25) / n - 9, h * (j + .5 * (i % 2) + .25) / n - 9, w * (i + .25) / n + 9, h * (j + .5 * (i % 2) + .25) / n + 9), fill=dot) for i in range(n) for j in range(n)]
def room(name, x0, x1, y, h, wall, floor, dado=None, trim=None, dh=.8, uvw=1.6, uvf=1.7, sh=SH, yf=-7.):
    """back wall + floor (+ dado with moulding); wall / floor = texture files"""
    o = T.box(name + "w", (x1 - x0, .15, h), ((x0 + x1) / 2, y + .075, h / 2), T.toon(name + "_w", "#ffffff", tex=wall, shadow=sh), c="noline"); T.uv_box(o, uvw); o = T.box(name + "f", (x1 - x0, y - yf, .1), ((x0 + x1) / 2, (y + yf) / 2, -.05), T.toon(name + "_f", "#ffffff", tex=floor, shadow=sh), c="noline"); T.uv_box(o, uvf)
    if dado: ib(name + "d", x1 - x0, .06, dh, ((x0 + x1) / 2, y - .01, dh / 2), dado, 0, .006); ib(name + "t", x1 - x0, .11, .07, ((x0 + x1) / 2, y - .02, dh + .02), trim, .01, .007); ib(name + "b", x1 - x0, .10, .13, ((x0 + x1) / 2, y - .02, .055), trim, .01, .007)
def cloth(name, x0, x1, y, z0, z1, n, amp, mat, ol=.009):
    """hanging curtain with folds and ink"""
    bm = bmesh.new(); nx, zs = n * 10, (0, .1, .4, .7, 1); G = [[bm.verts.new((lerp(x0, x1, i / nx), y + amp * math.sin(i / 10 * math.tau) * (1.1 - .3 * v), lerp(z0, z1, v))) for i in range(nx + 1)] for v in zs]
    [bm.faces.new((G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i])) for j in range(4) for i in range(nx)]; o = T.mesh_obj(name, bm, mat, "noline"); _solid(o, .012); _hull(o, ol, taper=0); return o
def lampshade(name, x, y, z, r=.20, col="#ffc93a", cord=2.):
    e = _em(name); o = lathe(name + "s", [(0, .16), (.05, .16), (.06, .12), (r, 0), (r * .94, -.004), (.045, .10), (0, .10)], mk("lsh" + col[1:], col, gloss=.2), "noline", 36, smooth=True); A(e, o, .008); o = T.ell(name + "b", (.055, .055, .06), (0, 0, .0), flatm("bulbw", "#fffbe0", 1.6), c="noline", seg=18, rings=12); o.parent = e; o.visible_shadow = False; ir(name + "c", (0, 0, .15), (0, 0, .15 + cord), .008, INKM, 0, e); e.location = (x, y, z); g = glow(name + "g", (0, -.02, -.05), .62, "#ffe9a0", .55); g.parent = e; return e
def gradient(d, S, *cs):
    w, h = S; c = [tuple(int(q[i:i + 2], 16) for i in (1, 3, 5)) for q in cs]
    for y in range(h): t = y / h * (len(c) - 1); i = min(len(c) - 2, int(t)); d.line((0, y, w, y), fill=tuple(int(lerp(a, b, t - i)) for a, b in zip(c[i], c[i + 1])))
def bottle(name, x, y, z, col, r=.045, h=.13, cork=True):
    o = lathe(name, [(0, 0), (r, 0), (r, h * .62), (r * .42, h * .82), (r * .42, h), (0, h)], mk("bo" + col[1:], col, gloss=.6), "noline", 24, smooth=True); o.location = (x, y, z); _hull(o, .006, taper=0)
    if cork: q = _cyl(name + "k", r * .36, .035, (0, 0, h + .012), WOODP); q.parent = o; _hull(q, .004, taper=0)
    return o
# ---------------------------------------------------------------- run
def crossed(a, k=1., side=0, lift=0.):
    """hand targets for folded arms, blended in with k from hanging arms"""
    f = lambda p, q: tuple(V(p).lerp(V(q), k)); return dict(armL=f((.20, -.02, .55), (-.085, -.225, .80 + lift)), armR=f((-.20, -.02, .55), (.085, -.250, .745 + lift)), poles={"L": (.62, -.25, -.30), "R": (-.62, -.25, -.30)} if k > .02 else None)
def run2(anim, soft=(), cut=True):
    """PREVIEW=1: true materials and light, no colour grade, no line pass, no depth of field; GRADE=1 as well: with grade"""
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
    if os.environ.get("PREVIEW"):
        cam.data.dof.use_dof = False; os.environ["SAMPLES"] = "1"; a0 = anim; st = {}
        def anim(f):
            if not st: st[0] = 1; sc.render.use_compositing = os.environ.get("GRADE") == "1"
            sc.eevee.taa_render_samples = 1; a0(f)
    elif not os.environ.get("OLDINK"):
        # every outline of this film is a hull (all objects are in "noline"), so the slow line pass would only draw nothing: it stays off
        a1 = anim; st1 = {}
        def anim(f):
            if not st1:
                st1[0] = 1; sc.render.use_freestyle = False; ng = sc.compositing_node_group; ao_ = [n for n in ng.nodes if n.bl_idname == "CompositorNodeAlphaOver"][0]
                for l in list(ao_.inputs["Foreground"].links): ng.links.remove(l)
                ao_.inputs["Foreground"].default_value = (0, 0, 0, 0)
            a1(f)
    run(anim, soft=soft, cut=cut)
