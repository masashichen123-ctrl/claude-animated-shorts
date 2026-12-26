# Coins Short in the Blender look: the giant ridged coin, tools, silver shavings, the cast. Import instead of pc2 after setting BLIGHT (day | golden | interior | night | cellar).
import os, sys
_H = os.path.dirname(os.path.abspath(__file__)); [sys.path.append(os.path.join(_H, "..", p)) for p in ("popcorn3d",)]; sys.path.insert(0, os.path.join(_H, "..", "barber3d"))
from PIL import Image as _PI
def _save(im, fp, *a, _o=_PI.Image.save, **k):      # several render processes paint the same texture files: write aside, then swap in, so that no other process ever reads half a picture (it would render magenta)
    if not (isinstance(fp, str) and fp.endswith(".png")): return _o(im, fp, *a, **k)
    q = f"{fp}.{os.getpid()}.png"; _o(im, q, *a, **k); os.replace(q, fp)
_PI.Image.save = _save
import look as _LK, importlib.util as _iu
_me = sys.modules.get("kit")            # the shared engine has a module "kit" too: give it that name while it loads, take it back at the end
_LK.PRESETS["night"] = dict(top="#16245e", mid="#2f3f9a", hor="#6a62c0", gnd="#2a2850", sun=(-.55, .70, -.62), col="#cfd8ff", tint=(.80, .88, 1.16), k=1.0)
_LK.PRESETS["cellar"] = dict(top="#2a2430", mid="#3a3038", hor="#4a3c3c", gnd="#3a3038", sun=(.60, .66, -.60), col="#ffd9a0", tint=(1.08, .93, .78), k=1.0)
_sp = _iu.spec_from_file_location("kit", os.path.join(_H, "..", "barber3d", "kit.py")); _bk = _iu.module_from_spec(_sp); sys.modules["kit"] = _bk; _sp.loader.exec_module(_bk)
from pc2 import *
from pc2 import _em, _hull, _cyl, _add
import numpy as np
from char3d import _ink_hull_mat, _edge_band
from cast3d import _bvh
import sys as _sys
BD = _sys.modules["bd_common"]; apron, bakers_cap, kerchief, hood, loaf, LINEN = BD.apron, BD.bakers_cap, BD.kerchief, BD.hood, BD.loaf, BD.LINEN
NIGHTSH = (.50, .50, .84)
# ---------------- metals
def _met(n, c, sh, g=.55): return soft("cn_" + n, c, shade=sh, lo=0., hi=1.25, gloss=g)
SILVER = _met("silver", "#dfe5f0", (.60, .64, .84)); SILV2 = _met("silver2", "#a3adc6", (.58, .60, .82), .2); SGRV = _met("sgroove", "#5f6886", (.62, .62, .84), 0.)
COPR = _met("copper", "#ea8a4c", (.66, .50, .60)); COPR2 = _met("copper2", "#c4663a", (.62, .48, .62), .2); CGRV = _met("cgroove", "#8a4030", (.62, .52, .66), 0.); SFLD = _met("sfield", "#b4c0d8", (.62, .66, .86), .35); CFLD = _met("cfield", "#d9713c", (.66, .50, .60), .35); RELS = _met("relief", "#f3f6fc", (.66, .70, .88), .3); RELC = _met("reliefc", "#ffab6c", (.70, .54, .62), .3)
def prism(name, pts, y, h, mat, par, ol=.006):
    """flat shape in x/z standing out h in front of y (towards -y)"""
    bm = bmesh.new(); a = [bm.verts.new((x, y - h, z)) for x, z in pts]; b = [bm.verts.new((x, y, z)) for x, z in pts]; bm.faces.new(a); n = len(pts)
    for i in range(n): bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n]))
    bm.faces.new(b[::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.parent = par; _hull(o, ol, taper=0) if ol else None; o.visible_shadow = False; return o
def oval(cx, cz, rx, rz, n=36): return [(cx + rx * math.cos(math.tau * i / n), cz + rz * math.sin(math.tau * i / n)) for i in range(n)]
class Coin:
    """coin with n real ridges, axis along y, face to -y, root in its middle. put(p, yaw, spin, tilt); edge(ridge, rad): both a number or one value per ridge (index = angle from +x to +z)"""
    def __init__(s, name, R=.72, h=.10, design="cat", metal="silver", n=119, ridge=1., stripe=False, ol=.012, depth=.030, relief=True):
        s.R, s.h, s.n, s.ol, s.dep, s.stripe = R, h, n, ol, depth * R, stripe; s.root = _em(name); s.root.rotation_mode = "YXZ"; cop = metal == "copper"
        M_ = [COPR, COPR2, CGRV, COPR, CGRV, CFLD] if cop else [SILVER, SILV2, SGRV, COPR, CGRV, SFLD]
        if metal == "iron": M_ = [IRONP, IRONP, SGRV, IRONP, SGRV, IRONP]
        q = .17; s.ang = np.array([math.tau * (i + d) / n for i in range(n) for d in (0., .50, .50 + q, 1 - q)]); s.g = np.tile([0., 0., 1., 1.], n); s.idx = np.repeat(np.arange(n), 4); m = 4 * n; s.m = m
        rec = min(.022, h * .25); cu = h * .30; ch = min(.018, h * .3); r_ = np.array([.875, .905, .980, 1, 1]); y_ = np.array([-(h - rec), -h, -h, -h + ch, -cu]); s.r0 = np.concatenate([r_, r_[::-1]]) * R; s.y0 = np.concatenate([y_, -y_[::-1]]); s.fl = np.array([0, 0, .55, 1, 1, 1, 1, .55, 0, 0]); K = 10
        F = [tuple(i * K for i in range(m)), tuple(i * K + 9 for i in range(m))[::-1]]; s.seg = []
        for i in range(m):
            j = (i + 1) % m
            for k in range(K - 1): F.append((i * K + k, i * K + k + 1, j * K + k + 1, j * K + k)); s.seg.append((i, k))
        s.seg = np.array(s.seg); me = bpy.data.meshes.new(name); me.from_pydata([(0, 0, 0)] * (m * K), [], F); [me.materials.append(x) for x in M_]; s.me = me; o = bpy.data.objects.new(name + "_b", me); T.link(o, "noline"); o.parent = s.root; s.o = o
        s.edge(0, 1); vol = sum(p.normal.dot(p.center) for p in me.polygons)
        if vol < 0: me.flip_normals()
        hm = bpy.data.meshes.new(name + "_ol"); hm.from_pydata([(0, 0, 0)] * (m * K), [], [tuple(p.vertices)[::-1] for p in me.polygons]); hm.materials.append(_ink_hull_mat()); s.hm = hm; ho = bpy.data.objects.new(name + "_olo", hm); T.link(ho, "noline"); ho.parent = s.root; ho.visible_shadow = False
        s.edge(ridge, 1); s.soft = (o, ho); s.deco = _em(name + "_d"); s.deco.parent = s.root
        if relief: [s.face(design, sd, RELC if cop else RELS, -(h - rec)) for sd in (0, 1)]
    def edge(s, ridge=1., rad=1.):
        rg = np.broadcast_to(np.asarray(ridge, float), (s.n,))[s.idx]; ra = np.broadcast_to(np.asarray(rad, float), (s.n,)); nx = np.roll(ra, -1); fr = np.tile([0, .5, .67, .83], s.n); ra = ra[s.idx] * (1 - fr) + nx[s.idx] * fr
        cut = s.R * (ra - 1); r = s.r0[None] + cut[:, None] - (s.dep * rg * s.g)[:, None] * s.fl[None]; c, z = np.cos(s.ang)[:, None], np.sin(s.ang)[:, None]
        co = np.stack([r * c, np.broadcast_to(s.y0[None], r.shape), r * z], 2); s.me.vertices.foreach_set("co", co.astype("f4").ravel())
        i, k = s.seg[:, 0], s.seg[:, 1]; j = (i + 1) % s.m; g2 = s.g[i] + s.g[j]; on = rg[i] > .25; rim = (k >= 2) & (k <= 6); mi = np.where(rim & on, np.where(g2 == 2, 2, np.where(g2 == 1, 1, 0)), 0)
        if s.stripe: mi = np.where(k == 4, np.where(mi >= 1, 4, 3), mi)
        s.me.polygons.foreach_set("material_index", np.concatenate([[5, 5], np.where((k == 0) | (k == 8), 5, mi)]).astype("i4")); s.me.update()
        if hasattr(s, "hm"):
            dy = np.sign(s.y0) * np.array([1, 1, 1, .7, 0, 0, .7, 1, 1, 1]) * s.ol; ro = s.r0[None] + cut[:, None] + s.ol; co = np.stack([ro * c, np.broadcast_to((s.y0 + dy)[None], r.shape), ro * z], 2); s.hm.vertices.foreach_set("co", co.astype("f4").ravel()); s.hm.update()
    def face(s, kind, sd, m, y):
        e = _em(f"{s.root.name}_f{sd}"); e.parent = s.deco; e.rotation_euler = (0, 0, math.pi * sd); R = s.R; N = f"{s.root.name}f{sd}"; k = R / .72; H = .020 * k; ol = .0125 * k; X = lambda P_: [(a * R, b * R) for a, b in P_]
        for i in range(24):
            a = math.tau * (i + .5) / 24; o = T.ell(f"{N}bd{i}", (.026 * R, .018 * R, .026 * R), (.775 * R * math.cos(a), y, .775 * R * math.sin(a)), m, c="noline", seg=10, rings=6); o.parent = e; o.visible_shadow = False; _hull(o, .009 * k, taper=0)
        if kind == "mouse":
            for x in (-1, 1): prism(f"{N}e{x}", X(oval(x * .33, .30, .23, .23)), y, H * .7, m, e, ol); prism(f"{N}i{x}", X(oval(x * .33, .30, .13, .13)), y - H * .7, H * .2, COPR2, e, 0)
            prism(N + "h", X(oval(0, -.08, .40, .37)), y, H * 1.6, m, e, ol)
        else:
            for x in (-1, 1): prism(f"{N}e{x}", X([(x * .10, .24), (x * .40, .56), (x * .47, .02)][::x]), y, H * .8, m, e, ol); prism(f"{N}i{x}", X([(x * .22, .28), (x * .36, .43), (x * .39, .18)][::x]), y - H * .8, H * .2, SILV2, e, 0)
            prism(N + "h", X(oval(0, -.06, .50, .40)), y, H * 1.6, m, e, ol)
            if kind == "king": prism(N + "c", X([(-.24, .25), (-.32, .60), (-.13, .44), (0, .68), (.13, .44), (.32, .60), (.24, .25)]), y, H * 2.4, m, e, ol)
        t = y - H * 1.6
        for x in (-1, 1):
            prism(f"{N}y{x}", X(oval(x * .19, -.01, .052, .080, 20)), t, .003 * k, INKT, e, 0); prism(f"{N}g{x}", X(oval(x * .19 - .012, .025, .018, .022, 12)), t - .003 * k, .002 * k, T.flat("cn_gl", "#ffffff"), e, 0)
            for w in (-1, 1) if kind != "mouse" else (-1, 1): q = rod(f"{N}w{x}{w}", V((x * .27 * R, t, (-.155 + w * .035) * R)), V((x * .60 * R, t - .004 * k, (-.155 + w * .095) * R)), .012 * R, INKT, c="noline"); q.parent = e; q.visible_shadow = False
            P_ = [(x * (.055 + .060 * math.cos(D2(180 + 180 * i / 6)) * -1), -.205 + .055 * math.sin(D2(180 + 180 * i / 6))) for i in range(7)]
            for i, (a, b) in enumerate(zip(P_, P_[1:])): q = rod(f"{N}m{x}{i}", V((a[0] * R, t, a[1] * R)), V((b[0] * R, t, b[1] * R)), .012 * R, INKT, c="noline"); q.parent = e; q.visible_shadow = False
        prism(N + "n", X([(-.05, -.125), (.05, -.125), (0, -.195)]), t, .004 * k, INKT, e, 0)
    def put(s, p, yaw=0, spin=0, tilt=0, k=1.): s.root.location = p; s.root.rotation_euler = (D2(tilt), spin, D2(yaw)); s.root.scale = (max(k, 0),) * 3; s._f = (V(p), D2(yaw), D2(tilt), k)
    def rim(s, a, y=0., out=0.):
        """world point on the edge at angle a (deg, 0 = the +x side, 90 = top), whatever the spin"""
        p, yw, ti, k = s._f; q = V(((s.R + out) * math.cos(D2(a)), y, (s.R + out) * math.sin(D2(a)))) * k; return p + Matrix.Rotation(yw, 3, "Z") @ (Matrix.Rotation(ti, 3, "X") @ q)
    def flat_cut(s, a0, w):
        """radius factors for a straight cut of half width w (deg) around local angle a0 (deg), and the ridges left"""
        a = np.degrees(np.arange(s.n) * math.tau / s.n) + 180 / s.n; d = np.abs((a - a0 + 180) % 360 - 180); c = math.cos(D2(w)); return np.where(d < w, c / np.cos(np.radians(np.minimum(d, 89))), 1.), np.where(d < w, 0., 1.)
# ---------------- tools and silver
def grab(o, a, s, off=(0, 0, 0), k=1.): o.location = a.ch.hand_world(s) + V(off); show(o, k)
def filetool(name="ft"):
    """file: root = grip, blade along +x, teeth down"""
    e = _em(name); A(e, rod(name + "h", V((-.075, 0, 0)), V((.055, 0, 0)), .024, sf("fhandle", "#e2433a", gloss=.4), c="noline"), .007); A(e, rod(name + "f", V((.050, 0, 0)), V((.075, 0, 0)), .027, GLD, c="noline"), .006); A(e, box(name + "b", .40, .050, .020, (.27, 0, 0), IRONP, .004), .007)
    for i in range(13): q = box(f"{name}t{i}", .007, .056, .022, (.10 + .028 * i, 0, 0), SGRV); q.parent = e; q.rotation_euler = (0, 0, .5)
    return e
def magnifier(name="mg", r=.20):
    """root = grip, glass above it, facing -y"""
    e = _em(name); A(e, rod(name + "h", V((0, 0, -.07)), V((0, 0, .13)), .021, sf("mhandle", "#7a3f8f", gloss=.4), c="noline"), .007); c = (0, 0, .15 + r); A(e, torus(name + "r", r, .022, c, (math.pi / 2, 0, 0), GLD, c="noline", seg=48, rs=10), .008)
    g = _cyl(name + "g", r * .98, .006, c, T.flat("cn_glass", "#c8f0ff", 1.0, .26), (math.pi / 2, 0, 0)); g.parent = e; g.visible_shadow = False
    for i, (a, b) in enumerate((((-.5, .15), (.05, .62)), ((-.28, .02), (.22, .45)))): q = rod(f"{name}s{i}", V((a[0] * r, -.012, c[2] + a[1] * r)), V((b[0] * r, -.012, c[2] + b[1] * r)), .012 - .005 * i, T.flat("cn_shine", "#ffffff", 1., .75), c="noline"); q.parent = e; q.visible_shadow = False
    return e
def curls(name, items, ol=.005):
    """silver shavings, one mesh: items = (position, size, seed)"""
    bm = bmesh.new()
    for p, sz, sd in items:
        r = random.Random(sd); q = Euler((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 6))).to_matrix(); G = []; n = 9; w = sz * r.uniform(.22, .34); tw = r.uniform(3.6, 5.6)
        for i in range(n + 1): a = tw * i / n; k = sz * (.42 + .30 * i / n); G.append([bm.verts.new(V(p) + q @ V((k * math.cos(a), dy * w + sz * .06 * i, k * math.sin(a))) + q @ V((t * math.cos(a), 0, t * math.sin(a)))) for dy, t in ((-1, 0), (1, 0), (1, sz * .09), (-1, sz * .09))])
        for a, b in zip(G, G[1:]):
            for i in range(4): bm.faces.new((a[i], b[i], b[(i + 1) % 4], a[(i + 1) % 4]))
        bm.faces.new(G[0]); bm.faces.new(G[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, SILVER, "noline"); _hull(o, ol, taper=.2); return o
def curlheap(name, r, h, sz, seed=1, ol=.005):
    R_ = random.Random(seed); it = []; n = int(2.4 * (r / sz) ** 2); e = _em(name)
    for i in range(n): a = i * 2.39996; q = math.sqrt((i + .5) / n); it.append((V((q * r * .93 * math.cos(a), q * r * .93 * math.sin(a), h * (1 - q ** 2.0) + R_.uniform(.1, .5) * sz)), sz * R_.uniform(.8, 1.2), seed * 100 + i))
    b = lathe(name + "b", [(r * math.sin(D2(6 * i)) * 1.0, h * math.cos(D2(6 * i))) for i in range(16)] + [(0, 0)], SILV2, "noline", 32); b.parent = e; _hull(b, ol, taper=.2); c = curls(name + "c", it, ol); c.parent = e; return e
def lump(name="lm", r=.24):
    """a big knobbly nugget of squeezed shavings, root in its middle"""
    from mathutils import noise
    e = _em(name); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1); R_ = random.Random(5); rad = lambda n: r * (1 + .16 * noise.noise(n * 2.1 + Vector((3, 1, 7))))
    for v in bm.verts: n = v.co.normalized(); v.co = n * rad(n); v.co.z *= .86
    o = T.mesh_obj(name + "b", bm, soft("cn_lump", "#c9d6ee", shade=(.58, .62, .84), lo=-.1, hi=.9), "noline", smooth=True); A(e, o, .011)
    for i in range(34):
        z = 1 - 2 * (i + .5) / 34; a = i * 2.39996; n = Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z)); p = n * rad(n) * .995; p.z *= .86
        t = torus(f"{name}c{i}", r * R_.uniform(.10, .17), r * .026, (0, 0, 0), (0, 0, 0), SILV2 if i % 3 else SGRV, c="noline", seg=18); t.parent = e; t.location = p; t.rotation_mode = "QUATERNION"; t.rotation_quaternion = n.to_track_quat("Z", "Y") @ Euler((R_.uniform(-.35, .35), R_.uniform(-.35, .35), 0)).to_quaternion(); t.visible_shadow = False
    return e
def dashring(name, r, n=22, col="#ffd21f", w=.012):
    e = _em(name); m = T.flat("cn_d" + col[1:], col)
    for i in range(n): a, b = math.tau * i / n, math.tau * (i + .55) / n; q = rod(f"{name}{i}", V((r * math.cos(a), 0, r * math.sin(a))), V((r * math.cos(b), 0, r * math.sin(b))), w, m, c="noline"); A(e, q, .006); q.visible_shadow = False
    return e
def sack(name, col="#b98a52", k=1.):
    """tied money bag, root at the neck (where the hand holds it)"""
    e = _em(name); m = sf("sack" + col[1:], col); o = lathe(name + "b", [(0, -.36), (.10, -.355), (.165, -.30), (.175, -.22), (.13, -.12), (.055, -.05), (.040, 0), (.075, .055), (.06, .06), (0, .02)], m, "noline", 28, smooth=True); A(e, o, .009); A(e, torus(name + "t", .046, .014, (0, 0, -.008), (0, 0, 0), RED, c="noline", seg=20), .005); e.scale = (k,) * 3; return e
def glow(name, loc, r, col="#ffd86a", a=.5, flat=False):
    """soft light halo that fades to nothing at its edge; faces -y, or lies on the floor"""
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=40, radius=1);
    m = T.flat(f"cn_glow{col[1:]}{a}", col, 1., a); N, L = m.node_tree.nodes, m.node_tree.links; mx = next(n for n in N if n.bl_idname == "ShaderNodeMixShader")
    if not mx.inputs[0].is_linked:
        tc = N.new("ShaderNodeTexCoord"); ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(tc.outputs["Object"], ln.inputs[0]); mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHERSTEP"; L.new(ln.outputs["Value"], mr.inputs[0])
        for i, v in ((1, 0.), (2, 1.), (3, a), (4, 0.)): mr.inputs[i].default_value = v
        L.new(mr.outputs[0], mx.inputs[0])
    o = T.mesh_obj(name, bm, m, "noline", smooth=False); o.location = loc; o.scale = (r,) * 3; o.rotation_euler = (0 if flat else math.pi / 2, 0, 0); o.visible_shadow = False; return o
def burst(ST, f, t0, c, r0=.3, r1=.6, s=.09, life=16):
    """ring of stars popping out round c"""
    for i, o in enumerate(ST): u = (f - t0 - i % 3) / life; a = math.tau * (i + .3) / len(ST); q = r0 + (r1 - r0) * eo(max(0, u), 2); o.location = V(c) + V((q * math.cos(a), -.05, q * math.sin(a))); show(o, s * math.sin(math.pi * max(0, min(1, u)))) if 0 < u < 1 else None; o.rotation_euler = (0, u * 1.2 + i, 0)
def stars(n, name="st", col="#ffe04a"):
    L = [star(f"{name}{i}", col) for i in range(n)]
    for o in L: _hull(o, .12, taper=0.); o.visible_shadow = False
    return L
class Rig:
    """small loose shavings thrown from a point; call reset() first every frame"""
    def __init__(s, name="sv", n=16, k=.030): s.o = [curls(f"{name}{i}", [((0, 0, 0), k * (1 + .25 * (i % 3)), 20 + i)], .004) for i in range(n)]
    def reset(s): [show(o, 0) for o in s.o]
    def spray(s, f, f0, f1, org, floor, every=2, v=(.010, -.008), life=22):
        """org(t) = where the file touches at frame t"""
        n = len(s.o)
        for j in range(int((f1 - f0) / every)):
            t0 = f0 + j * every; t = f - t0
            if not 0 < t <= life: continue
            r = random.Random(j * 13 + f0); o = s.o[j % n]; p = V(org(t0)); vx, vy, vz = v[0] * r.uniform(-.6, 1.5), v[1] * r.uniform(.3, 1.4), r.uniform(.012, .034); g = .0050; z = p.z + vz * t - g * t * t / 2; tt = t
            if z < floor: tt = (vz + math.sqrt(vz * vz + 2 * g * max(0, p.z - floor))) / g; z = floor
            o.location = V((p.x + vx * tt, p.y + vy * tt, z)); o.rotation_euler = (tt * .3, tt * .25 + j, j); show(o, min(1, t / 2) * (1 - ss((t - life + 5) / 5)))
# ---------------- cast (same clothes in every scene)
class Thief(Act):
    def pose(s, f, expr="smug", **k): super().pose(f, "th_" + expr, nb=k.pop("nb", expr not in ("smug", "bored", "worried")), **k)
def thief(name="th", seed=5):
    a = Thief(Char(name, shirt="#8a5be0", stripes="#3a2768", hair="#2b2440", hair_style="none"), seed); shell_hat(a.ch, "beanie", "#2f2a4e", .64, -.30, .12, 1.07); bv = _bvh(); m = T.flat("cn_mask", "#4a348a")
    for z, w, q, o_ in ((.075, .144, T.flat("limb_ink", INK), .0008), (.067, .128, m, .0022)):
        bm = bmesh.new(); G = []
        for i in range(61):                  # the band round the sides and the back; the front is painted on the face
            t = lerp(1.0, math.tau - 1.0, i / 60); d = V((math.sin(t), -math.cos(t), 0)); G.append([bm.verts.new((bv.ray_cast(V((0, 0, z - w * j / 4)), d)[0] or d * RX) + d * o_) for j in range(5)])
        for p, k in zip(G, G[1:]):
            for j in range(4): bm.faces.new((p[j], k[j], k[j + 1], p[j + 1]))
        o = T.mesh_obj(f"{name}_mk{w}", bm, q, "noline"); o.parent = a.ch.head; o.visible_shadow = False
    return a
def kid(name="kd", seed=3): return Act(Char(name, shirt="#ff6a3d", hair="#5a3526"), seed)
def baker(name="bk", seed=9): a = Act(Char(name, shirt="#2fa36a", hair="#8a4a2a", hair_style="none", moustache=True), seed); bakers_cap(a.ch, "#fff6e0"); apron(a.ch, "#fffaf0"); return a
def master(name="ms", seed=7): a = Act(Char(name, shirt="#2f7fd0", hair="#d9d4e2", hair_style="none", moustache=True), seed); tricorn(a.ch, "#c8323a", "#ffc23a"); apron(a.ch, "#c98d4e"); return a
def guard(name="gd", seed=4): a = Act(Char(name, shirt="#d8323a", hair="#2b211e", hair_style="none", moustache=True), seed); tricorn(a.ch, "#2c3a7a", "#ffc23a"); uniform(a.ch); return a
def newton(name="nw", seed=6):
    a = Act(Char(name, shirt="#b5552f", hair="#efe9de", hair_style="none"), seed); wig(a.ch, "#f4efe6"); bv = 0
    for i in range(3): q = _cyl(f"{name}_b{i}", .012, .010, (0, -.115 + .004 * abs(i - 1), .10 - .055 * i), GOLD, (math.pi / 2, 0, 0)); q.parent = a.ch.torso; _hull(q, .003, taper=0)
    cr = lathe(name + "_cv", [(0, 0), (.028, 0), (.058, -.09), (.050, -.10), (0, -.10)], soft("cravat", "#ffffff", shade=(.80, .78, .92), lo=0, hi=1.2), "noline", 20); cr.scale.y = .5; cr.location = (0, -.095, .185); cr.parent = a.ch.torso; _hull(cr, .004, taper=0); return a
def towns(name, k, seed=8):
    s, h = (("#e2466a", "#fff0cf"), ("#ff9a2e", "#6a4fb0"), ("#4f8fe0", "#d8453a"), ("#8a5bb0", "#ffd86a"))[k % 4]; a = Act(Char(name, shirt=s, hair="#8a4a26", hair_style="none", moustache=k % 4 == 2), seed); (kerchief if k % 2 == 0 else hood)(a.ch, h); return a
def run2(anim, soft=(), cut=True):
    """PREVIEW=1: true materials and light without the colour grade; FAST=1 as well: plain colours only, for checking movement"""
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
    if os.environ.get("PREVIEW"):
        sc.render.use_compositing = os.environ.get("GRADE") == "1"; cam.data.dof.use_dof = False
        sc.eevee.taa_render_samples = 1; os.environ["SAMPLES"] = "1"
        if os.environ.get("FAST"):
            sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "TEXTURE"; sh.show_backface_culling = True; sc.display.render_aa = "OFF"
            for m in bpy.data.materials:
                c = None
                for n in m.node_tree.nodes if m.node_tree else []:
                    if n.bl_idname == "ShaderNodeRGB": c = tuple(n.outputs[0].default_value)
                    elif n.bl_idname == "ShaderNodeMix" and n.data_type == "RGBA" and c is None and not n.inputs[6].is_linked: c = tuple(n.inputs[6].default_value)
                    elif n.bl_idname == "ShaderNodeEmission" and c is None and not n.inputs["Color"].is_linked: c = tuple(n.inputs["Color"].default_value)
                    if n.bl_idname == "ShaderNodeTexImage": m.node_tree.nodes.active = n
                    if n.bl_idname == "ShaderNodeMixShader" and not n.inputs[0].is_linked: c = (*(c or (1, 1, 1))[:3], n.inputs[0].default_value)
                if c: m.diffuse_color = c
        a0 = anim; anim = lambda f: (setattr(sc.eevee, "taa_render_samples", 1), a0(f))
    run(anim, soft=soft, cut=cut)
sys.modules["kit"] = _me
