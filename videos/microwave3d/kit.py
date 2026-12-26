# Microwave Short in the Blender look: the melting chocolate bar, the radar tube, the huge first oven, small microwaves, popcorn rain, the cast. Import after setting BLIGHT.
# Builds on coins3d/kit.py (engine, run2, glow, stars, atomic texture files) and lifts single helpers out of pencap3d, elevator3d and coins3d/scene_museum.
import os, sys, ast, importlib.util as _iu
if len(sys.argv) > 3: os.environ["BSCALE"] = sys.argv[3]      # the engine reads it while loading
_D = os.path.dirname(os.path.abspath(__file__)); _me = sys.modules.get("kit")
_s = _iu.spec_from_file_location("coin_kit", os.path.join(_D, "..", "coins3d", "kit.py")); _k = _iu.module_from_spec(_s); sys.modules["coin_kit"] = _k; _s.loader.exec_module(_k)
globals().update({k: v for k, v in vars(_k).items() if not k.startswith("__") and k not in ("_D", "_me", "_s", "_k", "_iu")})
if _me: sys.modules["kit"] = _me
import numpy as np, char3d as C
from pc2 import _em, _hull, _cyl, _add, _tor
def lift(path, *names):
    """take single functions / classes out of another Short without running that Short"""
    src = open(os.path.join(_D, "..", path)).read()
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names: exec(compile(ast.get_source_segment(src, n), path, "exec"), globals())
HULLM = C._ink_hull_mat()
lift("elevator3d/ekit.py", "Dyn", "tube"); lift("pencap3d/kit.py", "coat", "glasses", "bun", "sign", "trim_mat", "W3"); lift("coins3d/scene_museum.py", "lattice")
PO.P["vig"] = .06
TOT = 1135
CHOC = soft("mw_choc", "#a35a2c", shade=(.62, .48, .60), lo=0., hi=1.15, gloss=.45); CHOCD = soft("mw_chocd", "#87441f", shade=(.62, .48, .60), lo=0., hi=1.15, gloss=.35)
FOIL = sf("foil", "#ffc62e", gloss=.6); WRAP = sf("wrap", "#e2332f", gloss=.35); STL = sf("ovsteel", "#c3cee2", gloss=.45); STLD = sf("ovsteeld", "#8c9bbd", gloss=.3); DARK = sf("mdark", "#33305a", gloss=.3)
OR_ = {n: T.flat("mw_glow" + n, c, 1.0) for n, c in (("off", "#5a3a55"), ("low", "#ff8a2e"), ("hi", "#ffb93a"), ("max", "#ffe27a"))}
# ---------------- skins that are reshaped every frame, with their own ink outline
class Skin:
    def __init__(s, name, nv, faces, mat, ol=.008, par=None):
        s.ol = ol; s.F = np.array([q if len(q) == 4 else (*q, q[2]) for q in faces]); s.a = Dyn(name, nv, faces, mat); s.b = Dyn(name + "_i", nv, [tuple(q)[::-1] for q in faces], HULLM); s.b.o.visible_shadow = False; s.o = s.a.o; s.b.o.parent = s.o; s.o.parent = par
    def set(s, co):
        co = np.asarray(co, float); a, b, c, d = (co[s.F[:, i]] for i in range(4)); n = np.cross(c - a, d - b); m = np.cross(b - a, c - a); n = np.where((np.linalg.norm(n, axis=1) < 1e-12)[:, None], m, n); N_ = np.zeros_like(co)
        for i in range(4): np.add.at(N_, s.F[:, i], n)
        N_ /= np.maximum(np.linalg.norm(N_, axis=1, keepdims=True), 1e-12); s.a.set(co); s.b.set(co + N_ * s.ol)
def _cubedirs(n=12):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2.); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=n, use_grid_fill=True); bm.verts.index_update(); bm.normal_update()
    v = np.array([q.co[:] for q in bm.verts]); f = [tuple(x.index for x in q.verts) for q in bm.faces]; bm.free(); return v, f
class FacePatch:
    """expression picture on a soft surface; set(co) with n x n points, row by row from the bottom left"""
    N = 15
    def __init__(s, name, par):
        n = s.N; F_ = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]; m = T.decal_mat(name + "_fm", os.path.join(C.FACES, "smile_0_1.png")); s.d = Dyn(name + "_fc", n * n, F_, m, uv=True); s.o = s.d.o; s.o.parent = par; s.o.visible_shadow = False; s.nd = m.node_tree.nodes["face"]; s.cur = None
        g = np.linspace(-1, 1, n); s.A, s.B = (q.ravel() for q in np.meshgrid(g, g)); s.uv = np.stack([.5 + s.A * .40, .5 + s.B * .40], 1)
    def set(s, co): s.d.set(co, s.uv)
    def ex(s, e, bl=0, look=0):
        k = f"{e}_{int(bl)}_{int(look) + 1}.png"
        if k != s.cur: s.nd.image = bpy.data.images.load(os.path.join(C.FACES, k), check_existing=True); s.cur = k
class Choco:
    """the star: a chocolate bar with a face, root in the middle of its foot, front to -y, w wide, h high. shape(m): 0 = crisp bar .. 1 = a soft heap; lean / fwd bend the upper part; foil=True: lower part in gold foil and red paper; tiny arms if arms=True"""
    def __init__(s, name="cb", w=.135, h=.29, t=.050, foil=False, ol=.0065, arms=False):
        s.n, s.w, s.h, s.t = name, w, h, t; s.root = _em(name); s.D, F_ = _cubedirs(); s.sk = Skin(name + "_b", len(s.D), F_, CHOC, ol, s.root); s.fp = FacePatch(name, s.root); s.tl = []; s.foil = foil; s.arms = []
        s.lip = None; s.g = [(i, u, 1) for i in (-1, 0, 1) for u in ((.915,) if foil else (.915, .10))]
        for k, (i, u, q) in enumerate(s.g): o = box(f"{name}_t{k}", w * .255, .016, h * .115, (0, 0, 0), CHOCD, .0045); _hull(o, .0035, taper=0); o.parent = s.root; s.tl.append(o)
        if foil:
            A(s.root, box(name + "_w", w * 1.10, t * 1.30, h * .30, (0, 0, h * .145), WRAP, .006), .005); q = box(name + "_wl", w * .62, .006, h * .13, (0, -t * .65 - .004, h * .13), WHT, .002); q.parent = s.root
            bm = bmesh.new(); n = 12; X = [w * .575 * (-1 + 2 * i / n) for i in range(n + 1)]; Z = [h * (.405 if i % 2 else .345) for i in range(n + 1)]; R = [[bm.verts.new((x, y, z)) for x, z in zip(X, zz)] for y, zz in ((-t * .72, [h * .24] * (n + 1)), (-t * .72, Z), (t * .72, Z), (t * .72, [h * .24] * (n + 1)))]
            for a, b in zip(R, R[1:] + R[:1]): [bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])) for i in range(n)]
            for i in (0, n): bm.faces.new([r[i] for r in R])
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(s.root, T.mesh_obj(name + "_f", bm, FOIL, "noline", smooth=False), .004)
        if arms: s.arms = [T.mesh_obj(f"{name}_a{i}", T.bm_cyl(1, 1, 10), INKT, "noline") for i in range(4)] + [T.ell(f"{name}_h{i}", (.0125,) * 3, (0, 0, 0), INKT, c="noline", seg=12, rings=8) for i in range(2)]; [setattr(o, "parent", s.root) for o in s.arms]
    def warp(s, P_, m, lean, fwd, ph):
        x, y, z = P_[:, 0], P_[:, 1], P_[:, 2]; u = np.clip(z / s.h, 0, 1); k = (1 - u) ** 1.3 if s.lip is None else (1 - u) ** 1.2 * 1.45 * np.clip((u - s.lip) / .12, 0, 1) ** .8
        X = x * (1 + m * (.75 * k - .16 * u)) + m * .010 * np.sin(u * 8 + ph) * u; Y = y * (1 + 1.5 * m * k + .3 * m); Z = z * (1 - .55 * m * (.35 + .65 * u)); b = u ** 1.8; X = X + lean * s.h * b; Z = Z - abs(lean) * .35 * s.h * b - abs(fwd) * .30 * s.h * b; Y = Y - fwd * s.h * b; return np.stack([X, Y, Z], 1)
    def shape(s, m=0., lean=0., fwd=0., ph=0., ex="smile", bl=0, look=0, wave=None):
        e = lerp(9., 2.7, ss(m)); d = np.abs(s.D); r = (d ** e).sum(1) ** (-1 / e); half = np.array([s.w / 2, s.t / 2, s.h / 2]); s.sk.set(s.warp(s.D * r[:, None] * half + np.array([0, 0, s.h / 2]), m, lean, fwd, ph)); s.last = (m, lean, fwd, ph, e)
        a, b = s.fp.A, s.fp.B; k = s.w / 2 * .98; uc = .635 if s.foil else .575; s.fp.set(s.warp(s.front(a * k * .98, uc * s.h + b * k, .0025), m, lean, fwd, ph)); s.fp.ex(ex, bl, look)
        for o, (i, u, q) in zip(s.tl, s.g):
            p = s.warp(s.front(np.array([i * s.w * .300]), np.array([u * s.h]), .0), m, lean, fwd, ph)[0]; g = max(0, 1 - 1.5 * m); o.location = p; show(o, 1); o.scale = (max(.0, g ** .4), max(0, g), max(0, g ** .4)); o.rotation_euler = (fwd * 1.2, lean * 1.3, 0)
        if s.arms:
            for i, sx in enumerate((1, -1)):
                p = V(s.warp(np.array([[sx * s.w * .48, 0, s.h * .52]]), m, lean, fwd, ph)[0]); q = p + V((sx * s.w * .42, -.02, -s.h * .10)) if not wave or i == 0 else p + V((sx * s.w * .40, -.02, s.h * (.24 + .05 * wave))) + V((wave * .02, 0, 0)); md = (p + q) / 2 + V((sx * .012, 0, -.014)); T.stick(s.arms[i * 2], p, md, .0048); T.stick(s.arms[i * 2 + 1], md, q, .0048); s.arms[4 + i].location = q
    def front(s, x, z, out):
        e = s.last[4]; q = np.clip(1 - np.abs(x / (s.w / 2)) ** e - np.abs((z - s.h / 2) / (s.h / 2)) ** e, .02, 1) ** (1 / e); return np.stack([x, -s.t / 2 * q - out, z], 1)
    def at(s, x, z): m, le, fw, ph, e = s.last; return s.root.matrix_world @ V(s.warp(s.front(np.array([x]), np.array([z]), 0), m, le, fw, ph)[0])
class Puddle:
    """flat pool of chocolate with two round eyes, root on the floor"""
    def __init__(s, name="pd", R=.26, h=.035, eyes=True, ol=.007):
        nr, na = 7, 40; s.nr, s.na = nr, na; F_ = [(0, 1 + j, 1 + (j + 1) % na) for j in range(na)] + [(1 + i * na + j, 1 + (i + 1) * na + j, 1 + (i + 1) * na + (j + 1) % na, 1 + i * na + (j + 1) % na) for i in range(nr - 1) for j in range(na)]; s.root = _em(name); s.R, s.h = R, h; s.sk = Skin(name + "_b", 1 + nr * na, F_, CHOC, ol, s.root); s.e = []
        if eyes:
            for x in (-1, 1): q = _em(f"{name}_e{x}"); q.parent = s.root; A(q, T.ell(f"{name}_ew{x}", (.040, .034, .044), (0, 0, 0), WHT, c="noline", seg=20, rings=14), .006); p = T.ell(f"{name}_ep{x}", (.017, .010, .021), (0, -.031, .0), INKT, c="noline", seg=14, rings=10); p.parent = q; s.e.append((q, p))
    def set(s, p, g, f=0, look=0., k=1.):
        """g = 0..1 grown"""
        s.root.location = p; show(s.root, 1 if g > .01 else 0); a = np.arange(s.na) * math.tau / s.na; rr = s.R * g * (1 + .16 * np.sin(3 * a + .6) + .09 * np.sin(5 * a + 2)); co = [(0, 0, s.h * k)]
        for i in range(1, s.nr + 1): q = i / s.nr; co += [(r * q * math.cos(t), r * q * math.sin(t) * .72, s.h * k * (1 - q ** 3.5) ** .5 - .004 * (i == s.nr)) for r, t in zip(rr, a)]
        s.sk.set(co)
        for i, (q, e) in enumerate(s.e): b = 1 if (f % 53) not in (0, 1, 2) else .15; q.location = ((i * 2 - 1) * .052, -.02, s.h * k + .024); gg = ss((g - .55) / .45); q.scale = (gg, gg, gg * b); e.location = (look * .016, -.031, 0)
class Drip:
    """a runny strand: hang(a, length, r): from point a straight down, thicker at the end"""
    def __init__(s, name, ol=.0055): s.t = tube(name, CHOC, 12, 12, ol); s.o = s.t.o; s.n = name
    def hang(s, a, L, r=.013, bend=0.):
        a = V(a); on = L > .004; s.o.hide_render = not on; [setattr(c, "hide_render", not on) for c in s.o.children]
        if on: P_ = [a + V((bend * (i / 12) ** 2, 0, -L * i / 12)) for i in range(13)]; e = min(1, L / .05); s.t.bend(P_, [r * ((.95 - .25 * u + .55 * e * math.exp(-((u - .84) / .13) ** 2)) * (1 if u < .92 else math.sqrt(max(.03, 1 - ((u - .92) / .085) ** 2)))) for u in (i / 12 for i in range(13))])
    def link(s, a, b, r0, r1, sag=0., mid=.55):
        a, b = V(a), V(b); s.o.hide_render = False; [setattr(c, "hide_render", False) for c in s.o.children]; s.t.bend([a.lerp(b, i / 12) - V((0, 0, 4 * sag * (i / 12) * (1 - i / 12))) for i in range(13)], [lerp(r0, r1, u) * (1 - (1 - mid) * math.sin(math.pi * u)) for u in (i / 12 for i in range(13))], V((1, 0, 0)) if abs((b - a).normalized().x) < .8 else V((0, 1, 0)))
    def off(s): s.o.hide_render = True; [setattr(c, "hide_render", True) for c in s.o.children]
def bead(name, r=.018): o = T.ell(name, (r, r, r * 1.25), (0, 0, 0), CHOC, c="noline", seg=18, rings=12); _hull(o, .0055, taper=0); return o
def fall(f, f0, z0, z1, g=.0105): t = max(0, f - f0); return max(z1, z0 - g * t * t / 2)
# ---------------- radar tube: copper block with cooling fins, ring of glowing holes, glass dome with a filament
class Tube:
    """root on the bench under its middle, about .52 wide and .80 high; glow(k 0..1.3)"""
    def __init__(s, name="tu"):
        e = s.root = _em(name); X = (math.pi / 2, 0, 0); A(e, box(name + "f", .50, .34, .06, (0, 0, .03), DARK, .012), .008); A(e, box(name + "f2", .34, .24, .10, (0, 0, .09), IRONP, .012), .007)
        for i in range(9):
            if i != 4: A(e, box(f"{name}n{i}", .020, .30, .30, (-.20 + .05 * i, .02, .29), COPR2 if i % 2 else COPR, .004), .0055)
        A(e, _cyl(name + "b", .165, .30, (0, -.02, .29), COPR, X), .010); A(e, torus(name + "r", .150, .018, (0, -.175, .29), X, GLD, c="noline", seg=48, rs=8), .005); s.h = []
        for i in range(8): a = math.tau * i / 8; q = _cyl(f"{name}h{i}", .025, .012, (.095 * math.cos(a), -.176, .29 + .095 * math.sin(a)), OR_["low"], X); q.parent = e; _hull(q, .0045, taper=0); s.h.append(q)
        q = _cyl(name + "hc", .042, .014, (0, -.177, .29), OR_["hi"], X); A(e, q, .005); s.h.append(q)
        A(e, _cyl(name + "c", .085, .07, (0, -.0, .485), GLD), .006); g = lathe(name + "g", [(.070, 0), (.078, .02), (.092, .12), (.080, .20), (.048, .245), (0, .262)], T.flat("mw_glass", "#bfeaff", 1., .30), "noline", 32, smooth=True); g.location = (0, 0, .515); g.parent = e; g.visible_shadow = False; _hull(g, .006, taper=0)
        s.fil = []; P_ = [V((-.036, 0, .52)), V((-.036, 0, .64)), V((-.018, 0, .69)), V((0, 0, .63)), V((.018, 0, .69)), V((.036, 0, .64)), V((.036, 0, .52))]; [s.fil.append(rod(f"{name}w{i}", a, b, .0075, OR_["max"], c="noline")) for i, (a, b) in enumerate(zip(P_, P_[1:]))]; [setattr(o, "parent", e) for o in s.fil]
        s.gl = glow(name + "gl", (0, -.20, .29), .3, "#ffb347", .55); s.gl.parent = e; s.g2 = glow(name + "g2", (0, .06, .64), .25, "#ffd86a", .55); s.g2.parent = e
        for x in (-1, 1): A(e, rod(f"{name}p{x}", V((x * .11, .12, .12)), V((x * .11, .12, .52)), .014, GLD, c="noline"), .005)
    def glow(s, k):
        m = OR_["low"] if k < .45 else OR_["hi"] if k < .85 else OR_["max"]; [q.data.materials.__setitem__(0, m) for q in s.h]; show(s.gl, .22 + .26 * k); show(s.g2, .16 + .16 * k)
class Waves:
    """arcs of radar heat running from the tube along +x; set(f, a, b, on): from world point a to b"""
    def __init__(s, name="wv", n=5):
        m = T.flat("mw_wave", "#ffe14a", 1.); s.o = []
        for i in range(n):
            bm = bmesh.new(); N = 18; R = []
            for j in range(N + 1): a = D2(-46 + 92 * j / N); w = .016 * math.cos(D2(-80 + 160 * j / N)) ** .5; R.append([bm.verts.new((r * math.cos(a) - .8, y, r * math.sin(a))) for r, y in ((1 - w, -.012), (1 + w, -.012), (1 + w, .012), (1 - w, .012))])
            for p, q in zip(R, R[1:]): [bm.faces.new((p[k], q[k], q[(k + 1) % 4], p[(k + 1) % 4])) for k in range(4)]
            bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{name}{i}", bm, m, "noline", smooth=False); _hull(o, .017, taper=0); o.visible_shadow = False; s.o.append(o)
    def set(s, f, a, b, on, sp=.045, k0=.10, k1=.30):
        a, b = V(a), V(b); d = b - a
        for i, o in enumerate(s.o): u = (f * sp + i / len(s.o)) % 1; o.location = a.lerp(b, u); o.rotation_euler = (0, -math.atan2(d.z, d.x), math.atan2(d.y, d.x)); show(o, lerp(k0, k1, u) * min(1, u * 6) * min(1, (1 - u) * 5) * on)
# ---------------- popcorn that flies once and then stays where it lands
_KM = {}
def kern(name, k=.040, sd=0, ol=.0065):
    """one popped kernel; pieces share six meshes"""
    q = sd % 6
    if q not in _KM: o = kernels(f"kmesh{q}", [((0, 0, 0), .040, 70 + q)], ol); o.scale = (0, 0, 0); _KM[q] = (o.data, o.children[0].data)
    a, b = (bpy.data.objects.new(name + e, m) for e, m in zip(("", "_i"), _KM[q])); T.link(a, "noline"); T.link(b, "noline"); b.parent = a; b.visible_shadow = False; a.scale = (0, 0, 0); return a
class Rain:
    """items = (frame thrown, from, to, height of the arc, size, seed); every piece flies from -> to and stays (bounces once)"""
    def __init__(s, name, items, dur=lambda h: 10 + 15 * h): s.it = items; s.dur = dur; s.o = [kern(f"{name}{i}", 1, i * 7 + q[5]) for i, q in enumerate(items)]
    def set(s, f, k=1.):
        for i, (o, (t0, a, b, h, z, sd)) in enumerate(zip(s.o, s.it)):
            t = f - t0; D = s.dur(h)
            if t <= 0: show(o, 0); continue
            u = min(1, t / D); a, b = V(a), V(b); p = a.lerp(b, u); p.z += 4 * h * u * (1 - u); v = (t - D) / 7
            if 0 < v < 1: p.z += .07 * 4 * v * (1 - v)
            w = min(t, D) * (.20 + .03 * (i % 5)) + min(max(0, t - D), 7) * .1; o.location = p; o.rotation_euler = (w + i, w * .7 + i * 2, i); show(o, z / .040 * min(1, t / 2.5) * k)
class PopWipe:
    """popcorn tumbles over the lens: set(f, a, b): it covers the whole picture at the middle frame"""
    def __init__(s, name="pw"):
        s.o = []; s.p = []; r = random.Random(4)
        for j in range(9):
            for i in range(5): o = kern(f"{name}{i}{j}", 1, i * 5 + j); s.o.append(o); s.p.append(((i - 2 + .5 * (j % 2)) * .21, (j - 4) * .145, r.uniform(0, 6)))
        bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((-1.2, -1, 0), (1.2, -1, 0), (1.2, 1, 0), (-1.2, 1, 0))]); s.b = T.mesh_obj(name + "bk", bm, T.flat("mw_popbk", "#ffefc0", 1.), "noline", smooth=False); s.b.visible_shadow = False
    def set(s, f, a, b):
        u = (f - a) / (b - a); M = cam.matrix_world; on = 0 < u < 1; k = 12 / cam.data.lens; show(s.b, 0)
        for o, (x, y, r) in zip(s.o, s.p):
            if not on: show(o, 0); continue
            dy = lerp(1.62, -1.62, u) * 1.0; o.location = M @ V((x * k * 1.25, (y + dy) * k * 1.25 * 1.0, -1.0)); o.rotation_euler = (r + f * .10, r * 2 + f * .07, r); show(o, 3.35 * k)
# ---------------- first oven and small microwaves
def rbox(name, w, d, h, loc, mat, bev, par, ol=.008): return A(par, box(name, w, d, h, loc, mat, bev), ol)
class Oven:
    """the first oven: a steel cupboard, .92 wide, .78 deep, 1.66 high; root on the floor in its middle, front to -y. s.b = the part that can be tilted / squashed"""
    W, D, H = .92, .78, 1.66
    def __init__(s, name="ov"):
        s.root = _em(name); e = s.b = _em(name + "_b"); e.parent = s.root; X = (math.pi / 2, 0, 0); w, d, h = s.W, s.D, s.H; y = -d / 2; n = name
        for x in (-1, 1):
            for q in (-1, 1): A(e, _cyl(f"{n}ft{x}{q}", .050, .08, (x * .36, q * .28, .045), INKT if 0 else IRONP), .007)
        rbox(n + "bd", w, d, h - .10, (0, 0, .08 + (h - .10) / 2), STL, .045, e, .013); rbox(n + "bs", w + .05, d + .05, .10, (0, 0, .13), DARK, .02, e, .010); rbox(n + "tp", w + .05, d + .05, .07, (0, 0, h - .055), STLD, .02, e, .010)
        rbox(n + "dr", .74, .05, .66, (-.045, y - .018, 1.10), STLD, .03, e, .009); rbox(n + "wf", .54, .05, .42, (-.075, y - .040, 1.13), GLD, .04, e, .007)      # door and window
        s.win = box(n + "wn", .46, .05, .34, (-.075, y - .052, 1.13), OR_["low"], .035); A(e, s.win, .006); s.gl = glow(n + "gl", (-.075, y - .12, 1.13), .5, "#ffb347", .5); s.gl.parent = e
        for i in range(2): q = rod(f"{n}sh{i}", V((-.235 + .11 * i, y - .082, 1.03)), V((-.105 + .11 * i, y - .082, 1.25)), .014 - .004 * i, T.flat("cn_shine", "#ffffff", 1., .75), c="noline"); q.parent = e; q.visible_shadow = False
        A(e, rod(n + "h1", V((.265, y - .10, .92)), V((.265, y - .10, 1.30)), .024, RED, c="noline"), .007); [A(e, rod(f"{n}h{k}", V((.265, y - .03, z)), V((.265, y - .10, z)), .016, GLD, c="noline"), .005) for k, z in ((2, .95), (3, 1.27))]
        for i, (x, z) in enumerate(((-.25, .60), (.0, .60), (.25, .60))):
            A(e, _cyl(f"{n}ga{i}", .088, .05, (x, y - .018, z), GLD, X), .007); q = _cyl(f"{n}gb{i}", .070, .05, (x, y - .026, z), WHT, X); q.parent = e
            for k in range(5): a = D2(210 - 60 * k); q = box(f"{n}gt{i}{k}", .007, .006, .018, (x + .054 * math.cos(a), y - .054, z + .054 * math.sin(a)), INKT); q.rotation_euler = (0, math.pi / 2 - a, 0); q.parent = e
        s.nd = []
        for i, x in enumerate((-.25, .0, .25)): q = _em(f"{n}ne{i}"); q.parent = e; q.location = (x, y - .058, .60); k = box(f"{n}nb{i}", .013, .008, .062, (0, 0, .022), RED, .003); k.parent = q; s.nd.append(q)
        for i in range(5): A(e, box(f"{n}vn{i}", .56, .03, .022, (0, y - .008, .28 + .045 * i), DARK, .006), .004)
        s.lm = [A(e, T.ell(f"{n}lm{i}", (.030, .026, .030), (.385, y - .012, .94 + .14 * i), LAMPS[c], c="noline", seg=16, rings=10), .006) for i, c in enumerate(("red", "amber", "green"))]
        A(e, _cyl(n + "ch", .10, .10, (-.22, .12, h + .015), GLD), .007); P_ = [V((.12, .10, h - .04)), V((.12, .10, h + .15)), V((.17, .10, h + .20)), V((.36, .10, h + .20)), V((.41, .10, h + .15)), V((.41, .10, h - .04))]; t = tube(n + "pi", COPR, 10, 12, .007); t.o.parent = e; Q = [P_[0], P_[0].lerp(P_[1], .5), P_[1], P_[1].lerp(P_[2], .5) + V((-.010, 0, .010)), P_[2], P_[2].lerp(P_[3], .5), P_[3], P_[3].lerp(P_[4], .5) + V((.010, 0, .010)), P_[4], P_[4].lerp(P_[5], .5), P_[5]]; t.bend(Q, [.030] * 11, V((0, 1, 0)))
        for x in (-1, 1): A(e, box(f"{n}hd{x}", .05, .34, .05, (x * (w / 2 + .045), 0, .86), RED, .015), .007); [A(e, box(f"{n}hs{x}{q}", .06, .04, .04, (x * (w / 2 + .012), q * .13, .86), GLD, .008), .005) for q in (-1, 1)]
    def glow(s, k, f=0):
        s.win.data.materials[0] = OR_["off"] if k < .1 else OR_["low"] if k < .5 else OR_["hi"] if k < .95 else OR_["max"]; show(s.gl, .42 * k); [setattr(q, "rotation_euler", (0, (-.9 + 1.6 * min(1.2, k)) * (1, .8, 1.1)[i] + .10 * math.sin(f * .7 + i * 2) * k, 0)) for i, q in enumerate(s.nd)]
class Micro:
    """small microwave on a counter, front to -y, root under its middle: w x d x h; the door has a real window and swings on its left edge; the hollow inside is lit"""
    def __init__(s, name, body, face, w=.62, d=.40, h=.36, knob="dial"):
        s.root = e = _em(name); n = name; s.w, s.h, s.d = w, h, d; pw = w * .24; dw = w - pw; t = .022; x0, x1 = -w / 2, w / 2 - pw; y = -d / 2; IN = T.flat(n + "_in", "#ffdf8c", 1.); IN2 = T.flat(n + "_in2", "#ffc95e", 1.); IN3 = T.flat(n + "_in3", "#f2b04a", 1.); s.inn = (IN, IN2, IN3); s.x0, s.x1 = x0, x1; s.cx = (x0 + x1) / 2
        lattice(n + "sh", ((x0, x0 + t), (x1 - t, w / 2)), ((.02, .02 + t), (h - t, h)), y, y + d - .02, body).parent = e; o = bpy.data.objects[n + "sh"]; [c.objects.unlink(o) for c in list(o.users_collection)]; T.link(o, "noline"); _hull(o, .008, taper=0)
        A(e, box(n + "bk", w - .01, .03, h - .03, (0, d / 2 - .01, h / 2 + .008), body, .006), .007)
        for nm, sz, lo, m in (("ib", (dw - t, .008, h - .04), (s.cx, d / 2 - .035, h / 2 + .01), IN), ("ifl", (dw - t, d - .06, .008), (s.cx, -.01, .02 + t + .004), IN2), ("it", (dw - t, d - .06, .008), (s.cx, -.01, h - t - .004), IN2), ("il", (.008, d - .06, h - .04), (x0 + t + .004, -.01, h / 2 + .01), IN3), ("ir", (.008, d - .06, h - .04), (x1 - t - .004, -.01, h / 2 + .01), IN3)): q = box(n + nm, *sz, lo, m); q.parent = e; q.visible_shadow = False
        [A(e, _cyl(f"{n}ft{a}{b}", .024, .035, (a * w * .40, b * d * .36, .010), DARK), .005) for a in (-1, 1) for b in (-1, 1)]
        A(e, box(n + "pn", pw - .012, .022, h - .05, (w / 2 - pw / 2, y - .004, h / 2 + .01), face, .006), .005); s.dg = None
        if knob == "dial":
            for i, z in enumerate((h * .70, h * .36)): A(e, _cyl(f"{n}k{i}", pw * .29, .035, (w / 2 - pw / 2, y - .026, z), GLD, (math.pi / 2, 0, 0)), .005); q = box(f"{n}kn{i}", .008, .008, pw * .24, (w / 2 - pw / 2, y - .046, z + .012), RED); q.parent = e
        else:
            s.dg = box(n + "dg", pw * .74, .010, h * .17, (w / 2 - pw / 2, y - .019, h * .80), emit_tex(n + "_dg", tex("mw_dig", (260, 150), lambda d_, S: (d_.rectangle((0, 0, *S), fill="#12303a"), word(d_, S, "2:00", "#5affc8", .62, .03)))), 0); uvplane(s.dg); A(e, s.dg, .003)
            for i in range(12): A(e, box(f"{n}k{i}", pw * .19, .014, h * .070, (w / 2 - pw / 2 + (i % 3 - 1) * pw * .25, y - .020, h * (.60 - .12 * (i // 3))), WHT if i < 11 else COL_G, .003), .003)
        s.dr = _em(n + "_d"); s.dr.parent = e; s.dr.location = (x0, y - .004, 0); fw = .040; q = lattice(n + "df", ((.002, fw), (dw - fw, dw - .006)), ((.022, .022 + fw), (h - fw - .002, h - .002)), -.026, .0, face); [c.objects.unlink(q) for c in list(q.users_collection)]; T.link(q, "noline"); A(s.dr, q, .006); s.fw = fw; s.dw = dw
        s.gs = box(n + "gs", dw - 2 * fw + .01, .004, h - 2 * fw, (dw / 2 - .002, -.010, h / 2 + .010), T.flat(n + "_gs", "#dff6ff", 1., .05)); s.gs.parent = s.dr; s.gs.visible_shadow = False
        A(s.dr, rod(n + "hd", V((dw - .022, -.055, h * .24)), V((dw - .022, -.055, h * .80)), .011, GLD if knob == "dial" else STEEL2, c="noline"), .004); [A(s.dr, rod(f"{n}hh{k}", V((dw - .022, -.02, h * k)), V((dw - .022, -.055, h * k)), .008, STEEL2, c="noline"), .003) for k in (.30, .74)]
        s.tt = _em(n + "_tt"); s.tt.parent = e; s.tt.location = (s.cx, -.01, .02 + t + .016); A(s.tt, _cyl(n + "tp", min(dw, d) * .36, .012, (0, 0, 0), T.flat(n + "_pl", "#fff6da", 1.)), .004)
    def door(s, a): s.dr.rotation_euler = (0, 0, -D2(a))
    def lamp(s, k):
        for m, (a, b) in zip(s.inn, (("#7a6a86", "#ffe9a6"), ("#65587a", "#ffd270"), ("#564a6e", "#ffb94f"))):
            c = tuple(lerp(x, y, k) for x, y in zip(T.hexrgb(a), T.hexrgb(b))); nd = next(q for q in m.node_tree.nodes if q.bl_idname == "ShaderNodeEmission"); nd.inputs["Color"].default_value = c
COL_G = sf("mgreen", "#35c46a", gloss=.4)
# ---------------- dust, floor cracks, camera
class Dust:
    """soft clouds rolling away along the floor from a point"""
    def __init__(s, name="du", n=10, col="#fff3e2"):
        m = soft("mw_dust" + col[1:], col, shade=(.80, .74, .90), lo=0., hi=1.2); s.o = []
        for i in range(n):          # every cloud is a clump of balls in one mesh
            r = random.Random(i * 3 + 1); bm = bmesh.new()
            for k, (x, y, z, q) in enumerate(((0, 0, .02, .085), (.085, .01, -.005, .062), (-.088, .01, -.01, .060), (.036, -.03, .072, .058), (-.045, -.02, .060, .054), (.150, .02, -.03, .038))):
                b = T.bm_sphere(1, 16, 10); R = r.uniform(.9, 1.1)
                for v in b.verts: v.co = V((x + v.co.x * q * R, y + v.co.y * q * R, z + v.co.z * q * R))
                vm = {v: bm.verts.new(v.co) for v in b.verts}; [bm.faces.new([vm[v] for v in fc.verts]) for fc in b.faces]; b.free()
            o = T.mesh_obj(f"{name}{i}", bm, m, "noline"); o.rotation_euler = (0, 0, r.uniform(-.4, .4)); _hull(o, .009, taper=0.); show(o, 0); s.o.append(o)
    def set(s, f, t0, c, r0=.45, r1=.95, life=22, sq=.55):
        for i, o in enumerate(s.o): u = (f - t0 - (i % 3)) / (life + 3 * (i % 3)); a = math.tau * (i + .3) / len(s.o); q = lerp(r0, r1, eo(max(0, min(1, u)), 2)); o.location = V(c) + V((q * math.cos(a), q * sq * math.sin(a), .05 + .10 * max(0, u))); show(o, (.85 + .25 * (i % 3)) * math.sin(math.pi * max(0, min(1, u)) ** .6) if 0 < u < 1 else 0)
def campath(f, K):
    """gliding camera through keys (frame, position, look at, field of view[, roll]): one smooth curve (cubic, tangents from the neighbours), so it never stops dead"""
    K = [(k[0], np.array([*k[1], *k[2], k[3], k[4] if len(k) > 4 else 0.], float)) for k in K]; n = len(K); f = max(K[0][0], min(K[-1][0], f)); i = max(j for j in range(n - 1) if K[j][0] <= f or j == 0)
    def tan(j):
        if j == 0: return (K[1][1] - K[0][1]) / (K[1][0] - K[0][0]) * .6
        if j == n - 1: return (K[-1][1] - K[-2][1]) / (K[-1][0] - K[-2][0]) * .5
        a, b = (K[j][1] - K[j - 1][1]) / (K[j][0] - K[j - 1][0]), (K[j + 1][1] - K[j][1]) / (K[j + 1][0] - K[j][0]); return np.where(a * b > 0, 2 * a * b / np.where(np.abs(a + b) < 1e-9, 1, a + b), 0)
    (fa, a), (fb, b) = K[i], K[i + 1]; h = fb - fa; u = (f - fa) / h; p = (2 * u ** 3 - 3 * u * u + 1) * a + (u ** 3 - 2 * u * u + u) * h * tan(i) + (-2 * u ** 3 + 3 * u * u) * b + (u ** 3 - u * u) * h * tan(i + 1); return p
def camk(f, K, fst=5, foc=None, roll=None):
    p = campath(f, K); q = V(p[3:6]); cams(f, [(f, 0, f + 1, V(p[:3]), q, p[6], V(p[:3]), q, p[6], p[7], fst, foc or q, 0)])
def sway(f, a=.02): return a * math.sin(f * .061)
def pick(f, *ks):
    """expression that holds from its frame on: pick(f, 'smile', (120, 'shock'), ...)"""
    r = ks[0]
    for t, e in ks[1:]: r = e if f >= t else r
    return r
# ---------------- cast (same clothes in every scene)
class Percy(Act):
    """white coat, light shirt, red tie, round glasses, blue trousers with one deep pocket on the side of the tube"""
    def __init__(s, name="py", hair="#6a4028", seed=4):
        super().__init__(Char(name, shirt="#8fd0ff", hair=hair), seed); ch = s.ch; wear(ch, tiny=False, belt="#7a4a2c"); fr = _tor(ch); m = soft("coatw", "#fffdf6", shade=(.78, .78, .92), lo=0., hi=1.2)
        for sx in (-1, 1): o = patch(f"{name}_ct{sx}", [(sx * .040, sx * .074, .150), (sx * .030, sx * .090, .10), (sx * .028, sx * .100, .05), (sx * .030, sx * .108, .0), (sx * .034, sx * .110, -.024)], fr, .010, m, n=10); o.parent = ch.torso; _hull(o, .0045, taper=0.)
        tie(ch, "#e2332f"); glasses(ch, "#3a2440"); s.PX, s.PZ = -.030, -.108
        s.pk = _em(name + "_pk"); s.pk.parent = ch.torso; s.pk.location = (s.PX, -.112, s.PZ); PM = sf("pocket", "#4a7fd4"); w, h, d = .166, .120, .092; A(s.pk, box(name + "_pb", w, d, h, (0, 0, 0), PM, .020), .007); A(s.pk, box(name + "_pl", w + .012, d + .012, .026, (0, 0, h / 2 - .006), sf("pocketl", "#6b9cf0"), .008), .005)
        for x in (-1, 1): q = rod(f"{name}_ps{x}", V((x * w * .38, -d / 2 - .002, h * .30)), V((x * w * .38, -d / 2 - .002, -h * .36)), .0022, STITCH, c="noline"); q.parent = s.pk
        q = rod(name + "_ps0", V((-w * .38, -d / 2 - .002, -h * .36)), V((w * .38, -d / 2 - .002, -h * .36)), .0022, STITCH, c="noline"); q.parent = s.pk
        s.st = T.ell(name + "_st", (.066, .010, .046), (0, -d / 2 - .001, -.012), CHOCD, c="noline", seg=28, rings=12); s.st.parent = s.pk; s.st.visible_shadow = False; s.stain(0)
    def stain(s, k): s.st.scale = (max(0, k), 1 if k > 0 else 0, max(0, k))
    def lip(s, x=0., out=0.): return s.pk.matrix_world @ V((x, -.056 - out, .060))
    def pin(s, x=0., z=.05): return s.pk.matrix_world @ V((x, 0, z))
def _col(name, shirt, hair, seed, **k): a = Act(Char(name, shirt=shirt, hair=hair, **k), seed); coat(a.ch); return a
def ward(name="wd"): a = _col(name, "#35b56a", "#8d8896", 9, moustache=True); tie(a.ch, "#ffc21f", bow=True); return a             # polite colleague with the trousers
def rose(name="ro"): a = _col(name, "#ff5f93", "#e08a3a", 14); bun(a.ch, "#e08a3a"); return a
def tiny(name="ty"): a = _col(name, "#ffb51f", "#2b2430", 21, scale=.84); return a
def bigboss(name="bo"):
    a = Act(Char(name, shirt="#8a4fd8", hair="#2b2430", hair_style="none", moustache=True), 6); tie(a.ch, "#ffc21f"); h = a.hat = _em(name + "_hat"); m = sf("bohat", "#5a2f8f", gloss=.35)
    o = lathe(name + "_h1", [(0, .185), (RX * .45, .178), (RX * .78, .140), (RX * .92, .075), (RX * .94, .014), (RX * 1.24, .024), (RX * 1.30, .036), (RX * 1.27, .006), (RX * .94, -.012), (0, -.012)], m, "noline", 48, smooth=True); A(h, o, .012); b = lathe(name + "_h2", [(RX * .92, .018), (RX * .975, .018), (RX * .955, .062), (RX * .90, .062)], sf("bohatb", "#ffc21f"), "noline", 48); b.parent = h
    a.puton = lambda up=0., rx=0., ry=0.: (setattr(h, "matrix_world", a.ch.head.matrix_world @ Matrix.Translation((0, .012, RZ * .56 + up + .09)) @ Euler((rx, ry, 0)).to_matrix().to_4x4() @ Matrix.Translation((0, 0, -.09)))); return a
def eater(name="et"): return Act(Char(name, shirt="#ff7a45", hair="#5a3526"), 3)
def lady60(name="la"): a = Act(Char(name, shirt="#ff5f93", hair="#e2b84a"), 12); bun(a.ch, "#e2b84a"); return a
def housewife(name="hw"): a = Act(Char(name, shirt="#ffc531", hair="#a8482a"), 17); bun(a.ch, "#a8482a"); apron(a.ch, "#fffaf0"); return a

# ---------------- paper bag of kernels, plate, trousers
def grains(name, items, ol=.0035):
    """unpopped corn, one mesh: items = (position, size, seed)"""
    bm = bmesh.new()
    for p, z, sd in items:
        r = random.Random(sd); q = Euler((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 6))).to_matrix(); b = T.bm_sphere(1, 8, 6)
        for v in b.verts: k = 1 - .35 * max(0, v.co.z); v.co = V(p) + q @ V((v.co.x * z * .72 * k, v.co.y * z * .52 * k, v.co.z * z))
        vm = {v: bm.verts.new(v.co) for v in b.verts}; [bm.faces.new([vm[v] for v in fc.verts]) for fc in b.faces]; b.free()
    o = T.mesh_obj(name, bm, sf("grain", "#ffb81f", gloss=.4), "noline"); _hull(o, ol, taper=.2); return o
def grainheap(name, r, h, z, sd=1):
    n = int(1.9 * (r / z) ** 2); it = [(V((r * .93 * math.sqrt((i + .5) / n) * math.cos(i * 2.39996), r * .93 * math.sqrt((i + .5) / n) * math.sin(i * 2.39996), h * (1 - (i + .5) / n))), z, sd * 50 + i) for i in range(n)]; return grains(name, it)
def cornpic(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff6dc"); cx, cy = w / 2, h * .47; I = "#2a2240"; u = w / 100
    d.ellipse((cx - 17 * u, cy - 36 * u, cx + 17 * u, cy + 30 * u), fill="#ffc42e", outline=I, width=int(3 * u))
    for j in range(7):
        for i in range(-1, 2): y = cy - 26 * u + j * 8 * u; x = cx + i * 9.5 * u; d.ellipse((x - 4 * u, y - 3.4 * u, x + 4 * u, y + 3.4 * u), fill="#ffe27a", outline="#d98a1a", width=int(1.2 * u))
    for s in (-1, 1): d.polygon([(cx, cy + 38 * u), (cx + s * 13 * u, cy + 28 * u), (cx + s * 28 * u, cy - 8 * u), (cx + s * 15 * u, cy + 6 * u), (cx + s * 2 * u, cy + 20 * u)], fill="#3cb65a", outline=I, width=int(2.5 * u))
def cornbag(name="bag"):
    """paper bag full of kernels, root at its foot, .19 wide and .26 high, front to -y; .gr = the corn on top"""
    e = _em(name); m = sf("bagp", "#e2433a"); bm = bmesh.new(); P_ = [(.085, .052, 0), (.095, .060, .02), (.095, .060, .235), (.099, .064, .26), (.088, .053, .26), (.084, .050, .20)]; R = [[bm.verts.new((x * a, y * b, z)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for x, y, z in P_]
    for a, b in zip(R, R[1:]): [bm.faces.new((a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i])) for i in range(4)]
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(name + "b", bm, m, "noline", smooth=False), .007); picture(name + "p", tex("mw_corn", (400, 460), cornpic), .145, .165, (0, -.0635, .125), e, d=.008)
    r = random.Random(3); g = grains(name + "g", [(V((r.uniform(-.070, .070), r.uniform(-.038, .038), .222 + r.uniform(0, .026))), .020, i) for i in range(34)]); g.parent = e; return e

def clear(items, K, heads, dur=lambda h: 10 + 15 * h, sd=5, rad=.30):
    """moves the landing places of flying pieces until none of them passes between the lens and a face; heads = (x, y, z, scale)"""
    r = random.Random(sd); out = []
    def bad(it):
        t0, a, b, h, z, _ = it; a, b = V(a), V(b); D = dur(h)
        for k in range(1, 100, 2):
            f = t0 + k; u = min(1, k / D); p = a.lerp(b, u); p.z += 4 * h * u * (1 - u); c = V(campath(f, K)[:3]); dp = p - c
            for x, y, zz, sc in heads:
                dh = V((x, y, zz)) - c
                if (p - V((x, y, zz))).length < .36 * sc: return True
                if dp.length < dh.length + .2 and dp.angle(dh) < rad * sc / dh.length + z / dp.length: return True
            if u >= 1: return False
        return False
    for it in items:
        for n in range(60):
            if not bad(it): out.append(it); break
            b = V(it[2]); it = (it[0], it[1], (b.x + r.uniform(-.35, .35) * (1 + n / 20), b.y + r.uniform(-.25, .25) if b.z < .1 else b.y, b.z), r.uniform(.5, 1.9), it[4], it[5]); 
            if b.z > .1: it = (it[0], it[1], (max(-1.3, min(.22, it[2][0])), it[2][1], b.z), *it[3:])
    print("clear", len(items), "->", len(out)); return out
class Sheet:
    """paper that unrolls downwards: root at the middle of its top edge, front to -y; .set(L) = visible part 0..1"""
    def __init__(s, name, path, w, h, n=26):
        s.w, s.h, s.n = w, h, n; s.root = _em(name); mk = lambda nm, mat, ww: (T.mesh_obj(nm, s._bm(ww), mat, "noline", smooth=False))
        s.m = mk(name + "m", emit_tex(name + "_t", path), w); s.k = mk(name + "k", T.flat("mw_ink", "#2a2040"), w + .022); s.r = rod(name + "r", V((-w / 2 - .004, 0, 0)), V((w / 2 + .004, 0, 0)), 1., sf("paperr", "#ffe9bd"), c="noline");
        for o in (s.m, s.k, s.r): o.parent = s.root
        s.rh = rod(name + "rh", V((-w / 2 - .014, 0, 0)), V((w / 2 + .014, 0, 0)), 1., HULLM, c="noline"); s.rh.parent = s.root; s.rh.data.flip_normals(); s.rh.visible_shadow = False
    def _bm(s, w):
        bm = bmesh.new(); R = [[bm.verts.new((x * w / 2, 0, -s.h * i / s.n)) for x in (-1, 1)] for i in range(s.n + 1)]; uv = bm.loops.layers.uv.new("UVMap")
        for i in range(s.n):
            fc = bm.faces.new((R[i + 1][0], R[i + 1][1], R[i][1], R[i][0]))
            for l, q in zip(fc.loops, ((0, 1 - (i + 1) / s.n), (1, 1 - (i + 1) / s.n), (1, 1 - i / s.n), (0, 1 - i / s.n))): l[uv].uv = q
        return bm
    def set(s, L, f=0, wave=.012):
        r = .012 + .030 * (1 - L) ** .6; z1 = -s.h * L
        for o, dy, ex in ((s.m, 0, 0), (s.k, .008, .011)):
            for i in range(s.n + 1):
                z = max(z1, -s.h * i / s.n) + (ex if i == 0 else -ex * (L > .99) if i == s.n else 0); y = dy + wave * math.sin(z * 9 + f * .22) * min(1, -z / .2 if z < 0 else 0)
                for k in (0, 1): v = o.data.vertices[i * 2 + k].co; v.y = y; v.z = z
            o.data.update()
        y = -r * .9 + wave * math.sin(z1 * 9 + f * .22) * min(1, -z1 / .2); on = L < .995
        for o, q, e in ((s.r, r, .004), (s.rh, r + .008, .012)):
            T.stick(o, V((-s.w / 2 - e, y, z1)), V((s.w / 2 + e, y, z1)), q); o.hide_render = not on
        return z1
