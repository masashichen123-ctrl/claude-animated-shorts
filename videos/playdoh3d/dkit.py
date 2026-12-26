# Play-Doh Short in the Blender look: soft dough, dough snakes and hats, soot that spreads and is wiped off, tins and tubs, stove, heater, cat, the cast. Import after setting BLIGHT.
# (called dkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
# Every object is in "noline" with its own ink hull, so the line pass stays off (see run2 in teddybear3d/tkit.py) and no line can blink.
import os, sys, ast
_D = os.path.dirname(os.path.abspath(__file__)); [sys.path.append(os.path.join(_D, "..", p)) for p in ("teddybear3d", "popcorn3d")]; sys.path.insert(1, os.path.join(_D, "..", "barber3d"))
import look as _LK
_LK.PRESETS["home"] = dict(top="#3a90ea", mid="#8accff", hor="#dcf2ff", gnd="#9a90a8", sun=(.50, .74, -.62), col="#fff1d4", tint=(1.05, 1., .93), k=1.)
_LK.PRESETS["coal"] = dict(top="#2a2050", mid="#4a3468", hor="#7a4a60", gnd="#3a2844", sun=(.62, .66, -.58), col="#ffdca4", tint=(1.10, .98, .82), k=1.)
_LK.PRESETS["works"] = dict(top="#20306e", mid="#3a5aa0", hor="#6a90c8", gnd="#2a2c58", sun=(-.50, .72, -.60), col="#fff0d0", tint=(1.05, 1., .92), k=1.)
_LK.PRESETS["school"] = dict(top="#2f86e8", mid="#86caff", hor="#e4f4ff", gnd="#a890a0", sun=(.46, .70, -.66), col="#fff4d6", tint=(1.05, 1.01, .92), k=1.)
from tkit import *
from tkit import _em, _hull, _cyl, _add, _tor, _solid
import numpy as np, char3d as C
TOT = 1083; HULLM = C._ink_hull_mat(); _ink_hull_mat = C._ink_hull_mat; TAU = math.tau
def lift(path, *names):
    """take single functions / classes out of another Short without running that Short"""
    src = open(os.path.join(_D, "..", path)).read()
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names: exec(compile(ast.get_source_segment(src, n), path, "exec"), globals())
_Dyn0 = Dyn
lift("elevator3d/ekit.py", "Dyn", "tube", "Cat"); lift("slinky3d/kit.py", "tn", "mt", "hb", "lth", "hrod", "tubeobj", "framed", "pot", "pendant"); lift("coins3d/kit.py", "stars", "burst"); lift("microwave3d/kit.py", "campath", "pick", "_cubedirs", "Skin")
WHTF = T.flat("pd_white", "#ffffff"); GLD2 = mk("pdgold", "#ffbf2e", shade=(.70, .50, .56), gloss=.45)
def lerpv(a, b, k): return V(a).lerp(V(b), k)
def camk(f, K, fst=6, foc=None):
    """gliding camera through keys (frame, position, look at, field of view[, roll])"""
    p = campath(f, K); q = V(p[3:6]); cams(f, [(f, 0, f + 1, V(p[:3]), q, p[6], V(p[:3]), q, p[6], p[7], fst, foc or q, 0)])
def spring(u, w=9., d=5.): return 0. if u <= 0 else 1 - math.exp(-d * u) * math.cos(w * u)
def on(o, k): [setattr(q, "hide_render", not k) for q in [o, *o.children_recursive]]
# ================================================================ soot: every painted surface can turn black from a point outwards, and clean again behind a front in x
SOOT = dict(R=[], X=[], K=[]); SORG = V((0, 0, 0))
def _val(N, v): n = N.new("ShaderNodeValue"); n.outputs[0].default_value = v; return n
def _m(N, L, op, a, b=None, c=None, clampit=False):
    n = N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clampit
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L.new(v, n.inputs[i])
    return n.outputs[0]
def _sm(N, L, x, a, b):
    n = N.new("ShaderNodeMapRange"); n.interpolation_type = "SMOOTHSTEP"; n.inputs[1].default_value = a; n.inputs[2].default_value = b; L.new(x, n.inputs[0]); return n.outputs[0]
def sootfac(N, L, org, scale=6., amp=.9, wall=False):
    g = N.new("ShaderNodeNewGeometry"); d = N.new("ShaderNodeVectorMath"); d.operation = "DISTANCE"; L.new(g.outputs["Position"], d.inputs[0]); d.inputs[1].default_value = org; x = N.new("ShaderNodeSeparateXYZ"); L.new(g.outputs["Position"], x.inputs[0])
    ns = N.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = scale; ns.inputs["Detail"].default_value = 1.5
    if wall: L.new(g.outputs["Position"], ns.inputs["Vector"])
    else: tc = N.new("ShaderNodeTexCoord"); L.new(tc.outputs["Object"], ns.inputs["Vector"])
    q = _m(N, L, "MULTIPLY", _m(N, L, "SUBTRACT", ns.outputs[0], .5), amp); R = _val(N, -9.); X = _val(N, 99.); K = _val(N, 1.); SOOT["R"].append(R); SOOT["X"].append(X); SOOT["K"].append(K)
    a = _sm(N, L, _m(N, L, "ADD", _m(N, L, "SUBTRACT", R.outputs[0], d.outputs["Value"]), q), -.05, .08); b = _sm(N, L, _m(N, L, "ADD", _m(N, L, "SUBTRACT", X.outputs[0], x.outputs[0]), q), -.05, .10)
    h = _m(N, L, "MULTIPLY_ADD", _sm(N, L, ns.outputs[0], .40, .56), .42, .58)          # uneven cover
    return _m(N, L, "MULTIPLY", _m(N, L, "MULTIPLY", _m(N, L, "MULTIPLY", a, b), K.outputs[0]), h), K
def sooty(mats, org, val=.13, scale=6., amp=.9):
    """insert soot into finished toon / soft materials; returns their own strength nodes"""
    out = []
    for m in mats:
        if m is None or not m.use_nodes or m.get("soot"): continue
        N, L = m.node_tree.nodes, m.node_tree.links; em = next((n for n in N if n.bl_idname == "ShaderNodeEmission" and n.inputs["Color"].is_linked), None)
        if em is None or not any(n.bl_idname == "ShaderNodeShaderToRGB" for n in N): continue
        src = em.inputs["Color"].links[0].from_socket; F, K = sootfac(N, L, org, scale, amp); hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = .35; hs.inputs["Value"].default_value = val; L.new(src, hs.inputs["Color"])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(F, mx.inputs["Factor"]); L.new(src, mx.inputs["A"]); L.new(hs.outputs[0], mx.inputs["B"]); L.new(mx.outputs["Result"], em.inputs["Color"]); m["soot"] = 1; out.append(K)
    return out
def soot(R, X=99.): [setattr(n.outputs[0], "default_value", R) for n in SOOT["R"]]; [setattr(n.outputs[0], "default_value", X) for n in SOOT["X"]]
def strength(ks, v): [setattr(n.outputs[0], "default_value", v) for n in ks]
def wallmat(name, clean, over, rect, org=None, sh=SH, uvs=1.6):
    """painted wall whose dirt picture (RGBA, laid over the world rectangle x0, x1, z0, z1; None = soot everywhere) is wiped off where the point attribute "cl" is negative"""
    m = T.toon(name, "#ffffff", tex=clean, shadow=sh); N, L = m.node_tree.nodes, m.node_tree.links; im = next(n for n in N if n.bl_idname == "ShaderNodeTexImage"); outs = [l.to_socket for l in im.outputs[0].links]
    at = N.new("ShaderNodeAttribute"); at.attribute_name = "cl"; F = _sm(N, L, at.outputs["Fac"], -.006, .006); mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(im.outputs[0], mx.inputs["A"])
    if over:
        g = N.new("ShaderNodeNewGeometry"); s = N.new("ShaderNodeSeparateXYZ"); L.new(g.outputs["Position"], s.inputs[0]); c = N.new("ShaderNodeCombineXYZ"); x0, x1, z0, z1 = rect; L.new(_m(N, L, "MULTIPLY_ADD", s.outputs[0], 1 / (x1 - x0), -x0 / (x1 - x0)), c.inputs[0]); L.new(_m(N, L, "MULTIPLY_ADD", s.outputs[2], 1 / (z1 - z0), -z0 / (z1 - z0)), c.inputs[1])
        o = N.new("ShaderNodeTexImage"); o.image = bpy.data.images.load(over, check_existing=True); o.extension = "CLIP"; L.new(c.outputs[0], o.inputs[0]); L.new(o.outputs[0], mx.inputs["B"]); L.new(_m(N, L, "MULTIPLY", F, o.outputs[1]), mx.inputs["Factor"])
    else:
        hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = .30; hs.inputs["Value"].default_value = .085; L.new(im.outputs[0], hs.inputs["Color"]); f2, _ = sootfac(N, L, org, 3.2, .9, True); L.new(hs.outputs[0], mx.inputs["B"]); L.new(_m(N, L, "MULTIPLY", F, f2), mx.inputs["Factor"])
    [L.new(mx.outputs["Result"], q) for q in outs]; return m
class Wall:
    """back wall as a fine grid (step g) at y, with the wipe field: .wipe(points, half height) = clean stripe along the points"""
    def __init__(s, name, x0, x1, z1, y, mat, g=.03, uv=1.6, z0=0., zf=99.):
        nx, nz = int((x1 - x0) / g), int((min(z1, zf) - z0) / g); X = np.linspace(x0, x1, nx + 1); Z = np.linspace(z0, min(z1, zf), nz + 1); Z = np.append(Z, z1) if z1 > zf else Z; nz = len(Z) - 1; s.x, s.z = (q.ravel() for q in np.meshgrid(X, Z)); n = nx + 1
        F = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(nz) for i in range(nx)]; me = bpy.data.meshes.new(name); me.from_pydata([(a, y, b) for a, b in zip(s.x, s.z)], [], F); me.materials.append(mat); s.o = bpy.data.objects.new(name, me); T.link(s.o, "noline")
        uvl = me.uv_layers.new().data; li = np.array([l.vertex_index for l in me.loops]); uvl.foreach_set("uv", np.stack([s.x[li] / uv, s.z[li] / uv], 1).astype("f4").ravel()); s.at = me.attributes.new("cl", "FLOAT", "POINT"); s.at.data.foreach_set("value", np.ones(len(s.x), "f4")); s.me = me
    def wipe(s, strokes):
        """strokes = [(points (x, z), half height)]"""
        d = np.full(len(s.x), 1.)
        for P_, h in strokes:
            if len(P_) == 1: P_ = [P_[0], (P_[0][0] + .001, P_[0][1])]
            for (ax, az), (bx, bz) in zip(P_, P_[1:]):
                ex, ez = bx - ax, bz - az; L2 = ex * ex + ez * ez + 1e-9; t = np.clip(((s.x - ax) * ex + (s.z - az) * ez) / L2, 0, 1); d = np.minimum(d, np.hypot((s.x - ax - t * ex) * .62 if h > .15 else s.x - ax - t * ex, s.z - az - t * ez) - h)
        s.at.data.foreach_set("value", (d + .010 * np.sin(s.x * 23) + .007 * np.sin(s.x * 41 + s.z * 17)).astype("f4")); s.me.update()
# ================================================================ dough
PALE, MAGENTA = "#fbe6b8", "#ff3f86"; DCOL = dict(red="#ff4038", blue="#2f8cff", yellow="#ffc91f", green="#3fc85a", pink=MAGENTA, orange="#ff8a2a", violet="#9a5cf0", pale=PALE)
def dmat(name, col, gloss=.22): return soft("dough_" + name, col, shade=(.76, .56, .72) if col != PALE else (.80, .66, .74), lo=-.05, hi=1.15, gloss=gloss)
def setcol(m, col, shade=(.76, .56, .72)):
    c = T.hexrgb(col) if isinstance(col, str) else col
    for n in m.node_tree.nodes:
        if n.bl_idname == "ShaderNodeMix" and n.data_type == "RGBA" and not n.inputs["A"].is_linked and not n.inputs["B"].is_linked: n.inputs["A"].default_value = c; n.inputs["B"].default_value = tuple(q * k for q, k in zip(c, shade)) + (1,); return
def mixcol(a, b, k): a, b = T.hexrgb(a), T.hexrgb(b); return tuple(lerp(p, q, k) for p, q in zip(a, b))
class Dough:
    """soft lump, root in its middle. shape(s=(sx, sy, sz), seed, amp, dents=[(direction, width, depth)], floor=None): dents press in and push up a rim round them; negative depth = bulge"""
    CD = {}
    def __init__(s, name, r=.2, col=MAGENTA, ol=.010, n=12, mat=None):
        if n not in s.CD: v, F_ = _cubedirs(n); s.CD[n] = (v / np.linalg.norm(v, axis=1, keepdims=True), F_)
        s.d, F_ = s.CD[n]; s.r = r; s.root = _em(name); s.m = mat or dmat(name, col); s.sk = Skin(name + "_s", len(s.d), F_, s.m, ol, s.root); s.shape()
    def shape(s, sc=(1, 1, 1), seed=0., amp=.06, dents=(), floor=None, twist=0.):
        d = s.d; r = 1 + amp * (np.sin(d[:, 0] * 3.1 + seed) * np.sin(d[:, 2] * 2.7 + seed * 1.7) + .6 * np.sin(d[:, 1] * 4.3 + d[:, 2] * 2.1 + seed * .6))
        for v, w, k in dents: v = np.array(V(v).normalized()); q = (1 - d @ v) / w; r = r * (1 - k * np.exp(-q * q) + (.30 * k * np.exp(-((q - 1.55) / .55) ** 2) if k > 0 else 0))
        co = d * r[:, None] * s.r * np.array(sc)
        if floor is not None: z = co[:, 2]; lo = z < floor; w = np.clip((floor - z) / (s.r * sc[2]), 0, 1); co[:, 0] *= 1 + .28 * w; co[:, 1] *= 1 + .28 * w; co[lo, 2] = floor
        s.sk.set(co)
    def at(s, p, rot=(0, 0, 0), k=1.): s.root.location = p; s.root.rotation_euler = rot; show(s.root, k)
class Snake:
    """dough snake through points: round ends, optional pinched tail and two eyes on its head (the last point). set(points, r)"""
    def __init__(s, name, col=PALE, n=44, m=14, ol=.009, eyes=True, mat=None):
        s.n, s.k, s.ol = n, m, ol; F_ = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)] + [tuple(range(m))[::-1], tuple(range((n - 1) * m, n * m))]; s.m = mat or dmat(name, col)
        s.a = Dyn(name, n * m, F_, s.m); s.b = Dyn(name + "_i", n * m, [q[::-1] for q in F_], HULLM); s.b.o.visible_shadow = False; s.e = []
        t = (1 - np.cos(np.linspace(0, math.pi, n))) / 2; u = np.linspace(0, 1, n); s.t = .35 * t + .65 * u; s.t[1] = min(s.t[1], .012); s.t[-2] = max(s.t[-2], .988)
        if eyes:
            for x in (-1, 1): e = _em(f"{name}_e{x}"); A(e, T.ell(f"{name}_w{x}", (.5, .42, .55), (0, 0, 0), WHTF, c="noline", seg=18, rings=12), .10); q = T.ell(f"{name}_p{x}", (.25, .16, .30), (0, -.34, .04), INKT, c="noline", seg=14, rings=8); q.parent = e; s.e.append(e)
    def set(s, pts, r, up=(0, 0, 1), tail=.55, vis=True):
        for o in (s.a.o, s.b.o, *s.e): hide(o, not vis)
        if not vis: return
        P_ = np.array([tuple(p) for p in pts], float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]); Q = np.stack([np.interp(s.t * L[-1], L, P_[:, i]) for i in range(3)], 1); d = np.gradient(Q, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        sl = s.t * L[-1]; R = r * (tail + (1 - tail) * np.clip(sl / (.45 * L[-1] + 1e-9), 0, 1) ** .7); e0 = np.clip(sl / (r * tail), 0, 1); e1 = np.clip((L[-1] - sl) / (r * 1.1), 0, 1); R = R * np.sqrt(np.maximum(1 - (1 - e0) ** 2, .02)) * np.sqrt(np.maximum(1 - (1 - e1) ** 2, .02)); R = R * (1 + .10 * np.exp(-((L[-1] - sl) / r - 1.6) ** 2 / 1.2))
        u = np.cross(d[0], up); u = np.cross(d[0], (1, 0, 0)) if np.linalg.norm(u) < 1e-3 else u; u /= np.linalg.norm(u); U = []
        for t in d: u = u - t * (u @ t); u = u / max(np.linalg.norm(u), 1e-9); U.append(u)
        U = np.array(U); W_ = np.cross(d, U); a = np.arange(s.k) * TAU / s.k; off = U[:, None] * np.cos(a)[None, :, None] + W_[:, None] * np.sin(a)[None, :, None]; s.a.set((Q[:, None] + off * R[:, None, None]).reshape(-1, 3)); q = Q.copy(); q[0] -= d[0] * s.ol; q[-1] += d[-1] * s.ol; s.b.set((q[:, None] + off * (R + s.ol)[:, None, None]).reshape(-1, 3))
        if s.e:
            i = int(np.searchsorted(sl, L[-1] - r * 1.05)); p, t = V(Q[i]), V(d[i]); c = (cam.matrix_world.translation - p); zz = V(up); side = t.cross(zz); side = side.normalized() if side.length > .1 else V((1, 0, 0)); top = side.cross(t).normalized(); s.p = p
            for x, e in zip((-1, 1), s.e): n_ = (side * (x * .62) + top * .78).normalized(); e.location = p + n_ * R[i] * .92; lookd = (t * .8 + V((0, -1.4, 0))).normalized(); e.rotation_euler = lookd.to_track_quat("-Y", "Z").to_euler(); show(e, r * .62)
def wavy(a, b, amp, waves, ph, n=30, ax=(0, 0, 1), env=True): a, b = V(a), V(b); ax = V(ax); return [a.lerp(b, i / n) + ax * (amp * math.sin(waves * TAU * i / n + ph) * (math.sin(math.pi * i / n) ** .5 if env else 1)) for i in range(n + 1)]
def _wob(o, k=.05, seed=1.):
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 + k * math.sin(a * 5 + seed + v.co.z * 21) + k * .7 * math.sin(a * 3 - seed * 2 + v.co.z * 13); v.co.x *= q; v.co.y *= q
def dhat(ch, kind, mat, mat2=None):
    """hat of dough on a head; returns its root (show(root, k) lets it plop on)"""
    e = _em(f"{ch.name}_dh{kind}"); e.parent = ch.head; e.location = (0, .012, RZ * .44); n = f"{ch.name}_dh{kind}"; m2 = mat2 or mat; B = RX * 1.10
    if kind == "cone":
        o = lathe(n + "a", [(0, .47), (.020, .465), (.045, .43), (.075, .34), (.115, .22), (.165, .11), (.205, .045), (B * 1.16, .030), (B * 1.24, .002), (B * 1.16, -.026), (B * .98, -.030), (0, -.030)], mat, "noline", 40, smooth=True)
        for v in o.data.vertices: q = max(0, v.co.z - .12); v.co.x += 1.1 * q * q
    elif kind == "crown":
        bm = bmesh.new(); N_ = 60; pr = lambda i: .10 + .115 * abs(math.sin(5 * math.pi * i / N_)) ** .8; R = [[bm.verts.new((q * math.cos(TAU * i / N_), q * math.sin(TAU * i / N_), z)) for q, z in ((B * 1.08, -.03), (B * 1.13, .02), (B * 1.08, pr(i) * .7), (B * 1.12, pr(i)), (B * 1.04, pr(i) + .012), (B * .96, pr(i) * .8), (B * .96, -.03))] for i in range(N_)]
        for i in range(N_): [bm.faces.new((R[i][j], R[(i + 1) % N_][j], R[(i + 1) % N_][(j + 1) % 7], R[i][(j + 1) % 7])) for j in range(7)]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n + "a", bm, mat, "noline")
        for i in range(5): a = TAU * (i + .5) / 5 + math.pi * .5 - math.pi / 5 * 0; A(e, T.ell(f"{n}k{i}", (.026,) * 3, (B * 1.08 * math.cos(a), B * 1.08 * math.sin(a), .235), m2, c="noline", seg=14, rings=10), .007)
    elif kind == "coil":
        P_ = []; rr = .060
        for i in range(110): t = i / 109; a = 3.55 * TAU * t; q = lerp(B * .90, .035, t ** 1.15); P_.append((q * math.cos(a - 1.2), q * math.sin(a - 1.2), .015 + .255 * t ** .95))
        sn = Snake(n + "a", n=120, m=12, ol=.009, eyes=True, mat=mat); sn.set(P_, rr, tail=.7); [setattr(o_, "parent", e) for o_ in (sn.a.o, sn.b.o, *sn.e)]
        c = lathe(n + "c", [(0, .20), (.10, .16), (B * .86, .03), (B * .86, -.02), (0, -.02)], mat, "noline", 30, smooth=True); c.parent = e; o = None
    elif kind == "bowl":
        o = lathe(n + "a", [(0, .20), (.06, .198), (.13, .175), (.19, .125), (B * 1.0, .06), (B * 1.06, .0), (B * 1.02, -.035), (B * .9, -.04), (0, -.04)], mat, "noline", 44, smooth=True); s_ = T.ell(n + "p", (.052, .052, .050), (0, 0, .235), m2, c="noline", seg=20, rings=12); A(e, s_, .008)
        for i in range(7): a = TAU * i / 7 + .3; A(e, T.ell(f"{n}d{i}", (.034, .034, .024), (.150 * math.cos(a), .150 * math.sin(a), .138), m2, c="noline", seg=14, rings=8), .006)
    elif kind == "horn":
        o = lathe(n + "a", [(0, .15), (.10, .145), (.18, .11), (B * 1.02, .05), (B * 1.07, .0), (B * 1.0, -.035), (0, -.035)], mat, "noline", 44, smooth=True)
        for x in (-1, 1): h = Snake(f"{n}h{x}", n=20, m=12, ol=.008, eyes=False, mat=m2); h.set([(x * .30 + x * .05 * math.sin(3 * t), 0, .33 - .02 * t) if t == 0 else (x * (.30 - .16 * t), 0, .33 - .22 * t ** .7) for t in [i / 9 for i in range(10)]], .040, tail=.45); h.a.o.parent = h.b.o.parent = e
    if o: _wob(o, .022, len(ch.name) * 1.3 + ord(kind[0])); A(e, o, .010)
    return e
# ================================================================ tins and tubs (no words, no real packaging)
def tinpic(d, S):
    """label: a roller of dough leaves a clean flowered path on a dark wall"""
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff0c8"); I = "#2a2240"; u = h / 100
    for k in range(3):
        cx = w * (k + .5) / 3; d.rounded_rectangle((cx - 60 * u, 16 * u, cx + 60 * u, 84 * u), 10 * u, fill="#5a5470", outline=I, width=int(4 * u)); d.rectangle((cx - 56 * u, 34 * u, cx + 14 * u, 66 * u), fill="#8fe0c8")
        for q in (-38, -14): [d.ellipse((cx + (q + 6 * math.cos(a)) * u - 5 * u, (50 + 6 * math.sin(a)) * u - 5 * u, cx + (q + 6 * math.cos(a)) * u + 5 * u, (50 + 6 * math.sin(a)) * u + 5 * u), fill="#ff6a7a") for a in (0, 1.57, 3.14, 4.71)]
        d.ellipse((cx + 6 * u, 26 * u, cx + 42 * u, 74 * u), fill="#fbe6b8", outline=I, width=int(4 * u))
def cyl_uv(o, z0, z1):
    me = o.data; uv = me.uv_layers.new().data if not me.uv_layers else me.uv_layers.active.data
    for p in me.polygons:
        ac = math.atan2(p.center.x, -p.center.y) / TAU
        for li in p.loop_indices: v = me.vertices[me.loops[li].vertex_index].co; a = math.atan2(v.x, -v.y) / TAU; a -= round(a - ac); uv[li].uv = (a + .5, (v.z - z0) / (z1 - z0))
TINM = mk("tin", "#22a8a0", shade=(.60, .60, .80), gloss=.45); TINL = mk("tinl", "#ffcf4a", shade=(.74, .56, .60), gloss=.45); _TIN = {}
def tin(name, r=.10, h=.20, lid=True, ol=.007):
    """closed tin of the wall cleaner, foot at z = 0; .lid = its lid (own empty)"""
    e = _em(name); key = (round(r, 3), round(h, 3), ol)
    if key not in _TIN:
        b = lathe(name + "b", [(0, 0), (r * 1.04, 0), (r * 1.05, h * .03), (r, h * .06), (r, h * .92), (r * 1.05, h * .95), (r * 1.04, h * .985), (r * .94, h * .985), (r * .94, h * .80), (0, h * .80)], TINM, "noline", 36); lb = lathe(name + "l", [(r * 1.012, h * .16), (r * 1.012, h * .84)], T.toon("pd_tinlab", "#ffffff", tex=tex("pd_tinlab", (1536, 320), tinpic), shadow=SH, ao=False), "noline", 36, smooth=True); cyl_uv(lb, h * .16, h * .84); lb.data.flip_normals() if lb.data.polygons[0].normal.dot(lb.data.polygons[0].center) < 0 else None
        hb_ = _hull(b, ol, taper=0); l = lathe(name + "k", [(0, h * .02), (r * .80, h * .02), (r * .88, h * .055), (r * 1.09, h * .055), (r * 1.10, 0), (r * 1.10, -h * .05), (r * 1.03, -h * .05), (r * 1.02, -.001), (0, -.001)], TINL, "noline", 36); hl = _hull(l, ol, taper=0); _TIN[key] = [q.data for q in (b, lb, hb_, l, hl)]; [bpy.data.objects.remove(q) for q in (hb_, hl, b, lb, l)]
    M_ = _TIN[key]; mkob = lambda nm, me, par, sh=True: (lambda o: (T.link(o, "noline"), setattr(o, "parent", par), setattr(o, "visible_shadow", sh), o)[3])(bpy.data.objects.new(nm, me))
    mkob(name + "b", M_[0], e); mkob(name + "l", M_[1], e, False); mkob(name + "bi", M_[2], e, False); e2 = _em(name + "_lid"); e2.parent = e; e2.location = (0, 0, h * .985); mkob(name + "k", M_[3], e2); mkob(name + "ki", M_[4], e2, False); LIDS[name] = e2
    if not lid: on(e2, 0)
    return e
LIDS = {}
def tub(name, col, k=1., lid=True):
    """little round tub, white with a lid in the colour of its dough and a star; foot at z = 0, .13 wide, .15 high"""
    e = _em(name); m = mk("tub" + col[1:], col, gloss=.4); A(e, lathe(name + "b", [(0, 0), (.050, 0), (.056, .006), (.066, .105), (.0, .105)], WHT, "noline", 30), .0065); q = lathe(name + "r", [(.0602, .028), (.0660, .082)], m, "noline", 30, smooth=True); q.parent = e; q.visible_shadow = False
    if lid: A(e, lathe(name + "l", [(0, .142), (.060, .142), (.071, .136), (.073, .098), (.0, .098)], m, "noline", 30), .0065)
    st = star(name + "s", "#fff6d8"); st.scale = (.026,) * 3; st.location = (0, -.074, .056); st.parent = e; st.visible_shadow = False; e.scale = (k,) * 3; return e
# ================================================================ room things
def flowers(d, S, base, stripe, petal, heart_, leaf, n=4):
    """old flowered wallpaper, repeats"""
    w, h = S; d.rectangle((0, 0, w, h), fill=base); q = w / n
    for i in range(n): d.rectangle((i * q, 0, i * q + q * .5, h), fill=stripe)
    for i in range(n):
        for j in range(n):
            x, y = (i + .25 + .5 * (j % 2)) * q, (j + .5) * h / n
            for ox in (0, -w, w):
                X = x + ox; r = q * .15
                for s in (-1, 1): d.ellipse((X + s * r * 1.5 - r * .75, y + r * 1.1, X + s * r * 1.5 + r * .75, y + r * 1.9), fill=leaf)
                [d.ellipse((X + r * math.cos(a) - r * .72, y + r * math.sin(a) - r * .72, X + r * math.cos(a) + r * .72, y + r * math.sin(a) + r * .72), fill=petal) for a in (.31, 1.57, 2.83, 4.08, 5.34)]; d.ellipse((X - r * .55, y - r * .55, X + r * .55, y + r * .55), fill=heart_)
def boards(name, c, dark, n=6): return P.planks("pd_" + name, c, dark, n, vertical=False, knots=False, nails=False, size=512)
def floor(name, x0, x1, y0, y1, mat, uv=1.7): o = T.box(name, (x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, -.05), mat, c="noline"); T.uv_box(o, uv); return o
def rugell(name, x, y, rx, ry, cols, z=.002):
    for i, (k, c) in enumerate(cols): q = lathe(f"{name}{i}", [(0, 0), (1, 0), (1, .008), (0, .008)], mk("rg" + c[1:], c, shade=(.62, .52, .72)), "noline", 96); q.location = (x, y, z + .007 * i); q.scale = (rx * k, ry * k * (1.0 if k > .9 else 1), 1); q.visible_shadow = False
def books(name, x0, x1, y, z, cols, seed=1, dep=.22, hh=(.26, .38), ol=.006):
    r = random.Random(seed); x = x0; i = 0
    while x < x1 - .05:
        t = r.uniform(.05, .085); h = r.uniform(*hh); ib(f"{name}{i}", t, dep, h, (x + t / 2, y, z + h / 2 + .004), mk("bk" + cols[(i * 3 + seed) % len(cols)][1:], cols[(i * 3 + seed) % len(cols)]), .008, ol); x += t + .016; i += 1
class Stove:
    """round black coal stove on claw feet, 1.05 high, root on the floor, door to -y; .grips = (left, right) carrying points"""
    def __init__(s, name="stv"):
        e = s.root = _em(name); IR_ = mk("stove", "#5a5f86", shade=(.56, .54, .80), gloss=.5); BR = GLD2; A(e, lathe(name + "b", [(0, .10), (.23, .10), (.27, .16), (.255, .22), (.235, .30), (.235, .74), (.255, .80), (.285, .84), (.285, .88), (.20, .93), (.12, .98), (.12, 1.04), (0, 1.04)], IR_, "noline", 48, smooth=False), .012)
        for i in range(4): a = D2(45 + 90 * i); o = Snake(f"{name}f{i}", n=16, m=10, ol=.007, eyes=False, mat=IR_); o.set([(.20 * math.cos(a), .20 * math.sin(a), .14), (.27 * math.cos(a), .27 * math.sin(a), .10), (.27 * math.cos(a), .27 * math.sin(a), .04), (.32 * math.cos(a), .32 * math.sin(a), .025)], .032, tail=1.); o.a.o.parent = o.b.o.parent = e
        A(e, box(name + "d", .27, .06, .25, (0, -.235, .47), IR_, .02), .008); s.win = box(name + "w", .19, .05, .15, (0, -.252, .47), T.flat("pd_fire", "#ff9a2a"), .015); A(e, s.win, .006); [A(e, box(f"{name}g{i}", .016, .02, .155, (-.055 + .055 * i, -.282, .47), IR_, .003), .004) for i in range(3)]; A(e, rod(name + "h", V((.155, -.29, .43)), V((.155, -.29, .52)), .014, BR, c="noline"), .005); A(e, box(name + "a", .22, .05, .07, (0, -.262, .245), IR_, .01), .006)
        for z, r in ((.80, .262), (.26, .250)): A(e, torus(f"{name}r{z}", r, .014, (0, 0, z), (0, 0, 0), BR, c="noline", seg=48, rs=8), .005)
        for x in (-1, 1): A(e, rod(f"{name}c{x}", V((x * .22, 0, .66)), V((x * .345, 0, .66)), .020, BR, c="noline"), .006)
        s.gl = glow(name + "gl", (0, -.31, .47), .34, "#ffb347", .55); s.gl.parent = e
    def grip(s, side): return s.root.matrix_world @ V((side * .335, 0, .66))
class Heater:
    """small modern gas heater: cream case with a glowing front, .62 wide, .52 high, root on the floor"""
    def __init__(s, name="htr"):
        e = s.root = _em(name); CR = mk("heatc", "#fff2d6", shade=(.74, .66, .80), gloss=.4); A(e, box(name + "b", .62, .24, .44, (0, 0, .29), CR, .05), .010); A(e, box(name + "t", .56, .20, .05, (0, 0, .525), mk("heatt", "#ff6a4a", gloss=.3), .015), .007); s.fr = box(name + "f", .44, .04, .22, (0, -.115, .32), T.flat("pd_heat0", "#6a4a62"), .02); A(e, s.fr, .006); s.on = [T.flat("pd_heat0", "#6a4a62"), T.flat("pd_heat1", "#ff8a2e")]
        [A(e, box(f"{name}g{i}", .018, .02, .23, (-.16 + .08 * i, -.142, .32), CR, .004), .004) for i in range(5)]; [A(e, box(f"{name}l{x}", .07, .20, .08, (x * .23, 0, .04), mk("heatt", "#ff6a4a", gloss=.3), .015), .006) for x in (-1, 1)]; A(e, _cyl(name + "k", .026, .03, (.24, -.128, .16), GLD2, (math.pi / 2, 0, 0)), .005); s.gl = glow(name + "gl", (0, -.17, .32), .42, "#ffb060", .55); s.gl.parent = e
    def lit(s, k): m = s.on[1].node_tree.nodes; s.fr.data.materials[0] = s.on[1]; next(n for n in m if n.bl_idname == "ShaderNodeEmission").inputs["Color"].default_value = mixcol("#6a4a62", "#ff8a2e", k); show(s.gl, .42 * k)
def bubbles(name, n, seed=1):
    """soap bubbles: thin tinted balls with a gleam"""
    m = T.flat("pd_bub", "#c8f4ff", 1., .30); O = []; r = random.Random(seed)
    for i in range(n): e = _em(f"{name}{i}"); q = T.ell(f"{name}b{i}", (1, 1, 1), (0, 0, 0), m, c="noline", seg=22, rings=14); q.parent = e; q.visible_shadow = False; h = torus(f"{name}h{i}", 1.03, .055, (0, 0, 0), X90, INKM, c="noline", seg=36, rs=8); h.parent = e; h.visible_shadow = False; g = T.ell(f"{name}g{i}", (.24, .08, .15), (-.38, -.80, .42), WHTF, c="noline", seg=12, rings=8); g.rotation_euler = (0, .7, 0); g.parent = e; g.visible_shadow = False; O.append(e)
    return O
# ================================================================ cast (same clothes in every scene)
def kid(name="kd"): return Act(Char(name, shirt="#ff8a1f", hair="#5a2f22", scale=.84), 3)
def mum(name="mu"): a = Act(Char(name, shirt="#9a5cf0", hair="#c8502c"), 12); bun(a.ch, "#c8502c"); skirt(a.ch, "#9a5cf0"); return a
def dad(name="da"): a = Act(Char(name, shirt="#2f8fe8", hair="#3a2a30"), 7); tie(a.ch, "#ffc92e"); return a
def oldpa(name="pa"): a = Act(Char(name, shirt="#e8502f", hair="#5a3526", moustache=True), 5); tie(a.ch, "#2a4a8f", bow=True); return a
def wiper(name="wi"): a = Act(Char(name, shirt="#2f8fd8", hair="#8a4a26", hair_style="none"), 9); BD_ = sys.modules["bd_common"]; BD_.kerchief(a.ch, "#ffd23f"); skirt(a.ch, "#2f8fd8"); BD_.apron(a.ch, "#fffaf0"); return a
def mover(i, name): a = Act(Char(name, shirt=("#35b56a", "#f0a92e")[i], hair="#5a3a26", hair_style="none", moustache=i == 0), 4 + 7 * i); sys.modules["tl_common"].peak_cap(a.ch, ("#2a5fb8", "#d8433a")[i], "#1c2140", "#241a35", brass=False); return a
def boss(name="bo"): a = Act(Char(name, shirt="#3b4fc0", hair="#b9b4c6", moustache=True), 6); tie(a.ch, "#ff4a4a"); return a
def teacher(name="te"): a = Act(Char(name, shirt="#ff4f7a", hair="#e8a53a"), 10); bun(a.ch, "#e8a53a"); skirt(a.ch, "#ff4f7a"); glasses(a.ch, "#3a2f8c"); return a
def pupil(i, name):
    c = [("#ffc21f", "#3a2a30"), ("#35b5f0", "#c8582c"), ("#58c848", "#5a3526"), ("#b06af0", "#2b2430"), ("#ff8a2a", "#e0a040")][i]; a = Act(Char(name, shirt=c[0], hair=c[1], scale=(.80, .76, .82, .78, .80)[i]), 5 + 9 * i)
    if i in (1, 4): pigtails(a.ch, c[1], ("#ffd23f", "#35b5f0")[i == 4])
    return a
class Go:
    """walk along points from frame f0 to f1; feet stay planted for scaled characters too. go(act, f, yaw0, yaw1, **pose)"""
    def __init__(s, pts, f0, f1, st=.33, soft=.12): s.p = [V((*q, 0)) for q in pts]; s.f0, s.f1, s.st = f0, f1, st; s.cl = [0.]; [s.cl.append(s.cl[-1] + (b - a).length) for a, b in zip(s.p, s.p[1:])]; s.L = s.cl[-1]; v = np.clip(np.minimum(np.linspace(0, 1, 401) / soft, (1 - np.linspace(0, 1, 401)) / soft), 0, 1); s.g = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2)]); s.g /= s.g[-1]; s.v = v
    def dist(s, f): return s.L * float(np.interp(clamp((f - s.f0) / (s.f1 - s.f0)), np.linspace(0, 1, 401), s.g))
    def pos(s, d):
        i = max(j for j in range(len(s.p) - 1) if s.cl[j] <= d + 1e-9); return s.p[i].lerp(s.p[i + 1], clamp((d - s.cl[i]) / max(1e-6, s.cl[i + 1] - s.cl[i])))
    def go(s, a, f, yaw0=0, yaw1=0, turn=7, face=None, z=0., **k):
        d = s.dist(f); p = s.pos(d); q, r = s.pos(max(0, d - .10)), s.pos(min(s.L, d + .10)); w = math.degrees(math.atan2(r.x - q.x, -(r.y - q.y))) if face is None else face
        m = min(ss((f - s.f0) / 4), 1 - ss((f - s.f1 + 1) / 4)); g = lambda a_, b_, t: a_ + ((b_ - a_ + 180) % 360 - 180) * t; y = g(yaw0, w, ss((f - s.f0 + turn / 2) / turn)); y = g(y, yaw1, ss((f - s.f1 + turn / 2) / turn)); wk(a, f, p.x, p.y, y, d, m, s.st, z=z, back=face is not None and abs((face - math.degrees(math.atan2(r.x - q.x, -(r.y - q.y))) + 180) % 360 - 180) > 90, **k); return p
def wk(a, f, x, y, yaw, d, m=1., st=.33, z=0., back=False, **k):
    a.at(x, y, yaw, z); k_ = a.ch.scale; n = d / k_ / (2 * st); ph = -n if back else n; B = ((.085, 0, 0), (-.085, 0, 0)); lg = [tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(ph, st, .085), B)]; s = .11 * math.sin(ph * TAU) * m
    k.setdefault("armL", (.175, s, .53)); k.setdefault("armR", (-.175, -s, .53)); a.pose(f, k.pop("expr", "neutral"), legs=lg, bob=k.pop("bob", 0) + .016 * abs(math.sin(ph * TAU)) * m, lean=k.pop("lean", .05 * m), **k)
WOL, WBK = .013, .02      # outline of a window frame, and where the frame ends (behind or in front of the glass)
def _thickwin():
    """tkit's window with outlines thick enough to stay solid from far away (they shimmered at 2 pixels)"""
    s = open(os.path.join(_D, "..", "teddybear3d", "tkit.py")).read(); n = next(q for q in ast.parse(s).body if isinstance(q, ast.FunctionDef) and q.name == "window"); s = ast.get_source_segment(s, n).replace("y - .085, y + .02, m)", "y - .085, y + WBK, m, WOL)").replace("m, .012)", "m, .012, .013)"); assert s.count(".013") == 1 and s.count("WOL") == 1; exec(s, globals())
_thickwin()
