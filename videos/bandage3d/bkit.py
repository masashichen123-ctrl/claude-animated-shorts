# "Who invented the sticky bandage?" in the Blender look: the big comic hand with five finger faces, plasters, gauze that winds round people, the cast, the kitchen things with a will of their own, wipes. Import after setting BLIGHT.
# (called bkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
import os, sys
_HB = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_HB, "..", "velcro3d")); sys.path.insert(1, os.path.join(_HB, "..", "barber3d"))
if len(sys.argv) > 2: os.environ["BSCALE"] = sys.argv[3] if len(sys.argv) > 3 else "1.0"
import look as _LB
_LB.PRESETS["kitchen"] = dict(top="#5a3a4a", mid="#8a5a58", hor="#c08a68", gnd="#6a4448", sun=(.48, .74, -.62), col="#ffe6ba", tint=(1.08, .99, .86), k=1.02)
_LB.PRESETS["lampnight"] = dict(top="#141a48", mid="#1e2458", hor="#2c2f68", gnd="#1a1c44", sun=(.30, .80, -.60), col="#ffd38a", tint=(1.12, .95, .74), k=.98)
_LB.PRESETS["boss"] = dict(top="#3a2030", mid="#5a3038", hor="#7a4a44", gnd="#40242e", sun=(.60, .66, -.56), col="#ffdca4", tint=(1.09, .97, .82), k=1.02)
_LB.PRESETS["store"] = dict(top="#2f7ae0", mid="#7cbcf4", hor="#d8f0ff", gnd="#a08f98", sun=(.52, .72, -.62), col="#fff0d0", tint=(1.05, 1.0, .92), k=1.02)
_LB.PRESETS["plant"] = dict(top="#1c2a5a", mid="#2c4a86", hor="#4a78b0", gnd="#24305a", sun=(.56, .70, -.60), col="#fff0d0", tint=(1.06, 1.0, .90), k=1.03)
_LB.PRESETS["camp"] = dict(top="#141a52", mid="#2c2f7a", hor="#6a4a9a", gnd="#241f50", sun=(-.55, .66, -.62), col="#ffd8a0", tint=(1.08, .97, .86), k=.98)
_LB.PRESETS["play"] = dict(top="#2f86e8", mid="#7cc4ff", hor="#d8f0ff", gnd="#a08f98", sun=(.54, .72, -.62), col="#fff2d2", tint=(1.05, 1., .92), k=1.02)
import vkit as VK
globals().update({k: v for k, v in vars(VK).items() if not k.startswith("__") and k not in ("_HV", "_iu", "_sp")})
from vkit import _em, _hull, _cyl, _solid, _add, _tor, _ink_hull_mat, _tube_bm
import numpy as np
def bm_(n, c, **k): return mk("bd" + n, c, **k)
def matmix(m):
    """the colour mix node of a soft() material: change A / B for a smooth change of colour"""
    return next(n for n in m.node_tree.nodes if n.bl_idname == "ShaderNodeMix")
def tint(m, c0, c1, u, sh=(.86, .80, .92)): a, b = T.hexrgb(c0), T.hexrgb(c1); c = [lerp(a[i], b[i], u) for i in range(3)]; q = matmix(m); q.inputs["A"].default_value = (*c, 1); q.inputs["B"].default_value = (*[c[i] * sh[i] for i in range(3)], 1)
def seen(o, on): tagv(o, on)
def frame_m(o, z, y):
    """matrix with +z along z and -y (front) along y"""
    z = V(z).normalized(); b = -V(y); b = (b - z * b.dot(z)); b = b.normalized() if b.length > 1e-4 else z.orthogonal().normalized(); x = b.cross(z); M = Matrix((x, b, z)).transposed().to_4x4(); M.translation = V(o); return M
# ---------------------------------------------------------------- plasters
SKINP, PADP = "#f4a869", "#fff8ec"
def plaster_tex(kind="tan"):
    base, dot, edge = dict(tan=("#f4a869", "#d98848", "#e0924f"), pink=("#ff8fb0", "#e66a92", "#ee789c"), blue=("#62b4f4", "#3f8fd6", "#4fa0e4"), green=("#7ad06a", "#54ac48", "#62bc54"), yellow=("#ffd23f", "#e8aa24", "#f0b830"))[kind]
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=base); d.rectangle((0, 0, w, h * .07), fill=edge); d.rectangle((0, h * .93, w, h), fill=edge)
        for x in list(range(5)) + list(range(13, 18)):
            for j in range(4): cx, cy = w * (x + .75 + .25 * (j % 2)) / 18.5, h * (.20 + .20 * j); d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=dot)
        a = (w * .335, h * .13, w * .665, h * .87); d.rounded_rectangle(a, 26, fill=PADP, outline="#d9b8a0", width=7)
        for i in range(1, 7): x = lerp(a[0], a[2], i / 7); d.line((x, a[1] + 16, x, a[3] - 16), fill="#eadfd4", width=4)
        for i in range(1, 5): y = lerp(a[1], a[3], i / 5); d.line((a[0] + 14, y, a[2] - 14, y), fill="#eadfd4", width=4)
    return tex("bd_pl_" + kind, (900, 280), fn)
def plaster_mat(kind="tan"): return T.toon("bd_plm_" + kind, "#ffffff", tex=plaster_tex(kind), shadow=(.74, .62, .80), ao=False, grad=.35)
def _pl_shape(L, w, nx=28, ny=6):
    """grid (x, z) of a strip with round ends, and its uv"""
    r = w / 2; X = [-L / 2 + r * (1 - math.cos(math.pi / 2 * i / 6)) for i in range(7)]; X[0] += r * .02; X += [lerp(-L / 2 + r, L / 2 - r, i / (nx - 12)) for i in range(1, nx - 12)]; X += [-x for x in X[:7][::-1]]
    G = []
    for x in X: q = max(0, abs(x) - (L / 2 - r)); h = math.sqrt(max(1e-6, r * r - q * q)); G.append([(x, h * (-1 + 2 * j / ny)) for j in range(ny + 1)])
    return G
def plaster(name, L=.30, w=.095, R=None, th=.012, kind="tan", ol=.006, back="#fff1e0"):
    """sticky bandage, front to -y, root in its middle; R = radius of the round thing it lies on (it bends to +y at the ends)"""
    G = _pl_shape(L, w); bm = bmesh.new(); uv = bm.loops.layers.uv.new(); P_ = lambda x, z, o: (x, -o, z) if R is None else ((R + o) * math.sin(x / R), R - (R + o) * math.cos(x / R), z); nx, ny = len(G), len(G[0]) - 1; A_ = [[[bm.verts.new(P_(x, z, o)) for x, z in g] for g in G] for o in (th, 0)]
    def face(vs, m=0): f_ = bm.faces.new([v for v, _ in vs]); f_.material_index = m; f_.smooth = True; [setattr(l[uv], "uv", q) for l, (_, q) in zip(f_.loops, vs)]
    U = lambda i, j: (G[i][j][0] / L + .5, G[i][j][1] / w + .5)
    for i in range(nx - 1):
        for j in range(ny): c = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)); face([(A_[0][a][b], U(a, b)) for a, b in c]); face([(A_[1][a][b], U(a, b)) for a, b in c[::-1]], 1)
    rim = [(i, 0) for i in range(nx)] + [(nx - 1, j) for j in range(1, ny + 1)] + [(i, ny) for i in range(nx - 2, -1, -1)] + [(0, j) for j in range(ny - 1, 0, -1)]
    for a, b in zip(rim, rim[1:] + rim[:1]): face([(A_[0][a[0]][a[1]], (.02, .02)), (A_[1][a[0]][a[1]], (.02, .02)), (A_[1][b[0]][b[1]], (.02, .02)), (A_[0][b[0]][b[1]], (.02, .02))])
    o = T.mesh_obj(name, bm, [plaster_mat(kind), bm_("plb" + back[1:], back, shade=(.80, .70, .82))], "noline"); _hull(o, ol, taper=0) if ol else None; return o
# ---------------------------------------------------------------- gauze: a ribbon that winds round somebody and runs on to the roll
def gauze_tex():
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#fffaf0")
        for i in range(24): x = w * i / 24; d.line((x, 0, x, h), fill="#efe6dc", width=5)
        for j in range(1, 8): y = h * j / 8; d.line((0, y, w, y), fill="#efe6dc", width=5)
        d.rectangle((0, h * .86, w, h), fill="#ddd0dc"); d.rectangle((0, 0, w, h * .055), fill=INK); d.rectangle((0, h * .945, w, h), fill=INK)
    return tex("bd_gauze", (512, 256), fn)
GAUZ = T.toon("bd_gauzem", "#ffffff", tex=gauze_tex(), shadow=(.80, .74, .90), ao=False, grad=.30); GZ = bm_("gz", "#fffaf0", shade=(.82, .76, .90)); GZL = bm_("gzl", "#d8ccd8", shade=(.80, .74, .88))
class Ribbon:
    """band given by centre points P, unit side vectors S (n x 3) and normals N; hull=True adds an ink shell outside"""
    def __init__(s, name, n, w, mat=None, hull=False, ol=.011, uvl=.30):
        s.n, s.w, s.ol, s.hull = n, w, ol, hull; F_ = [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(n - 1)]; s.a = Dyn(name, n * 2, F_, mat or GAUZ); s.uv = s.a.o.data.uv_layers.new().data; s.li = np.array([l.vertex_index for l in s.a.o.data.loops]); s.uvl = uvl
        if hull: s.h = Dyn(name + "_ol", n * 2, F_, _ink_hull_mat(), False); s.h.o.visible_shadow = False
    def set(s, P_, S_, N_, L=None):
        P_, S_, N_ = (np.asarray(q, float) for q in (P_, S_, N_)); s.a.set(np.stack([P_ - S_ * s.w / 2, P_ + S_ * s.w / 2], 1)); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]) / s.uvl if L is None else L; uv = np.stack([np.repeat(u, 2), np.tile([1., 0.], s.n)], 1)[s.li]; s.uv.foreach_set("uv", uv.astype("f4").ravel())
        if s.hull: s.h.set(np.stack([P_ - S_ * (s.w / 2 + s.ol) + N_ * s.ol, P_ + S_ * (s.w / 2 + s.ol) + N_ * s.ol], 1))
    def show(s, on): hide(s.a.o, not on); (hide(s.h.o, not on) if s.hull else None)
class Winding:
    """gauze round a person. set(M, k, turns, prof, end): M = matrix of the person, k = 0..1 how much is wound (from the bottom up), prof(z) = (radius x, radius y), end = world point where the free end is held"""
    def __init__(s, name, z0=.36, z1=1.37, turns=4.4, w=.27, prof=None, slit=None, nw=300, nl=26, ph=0., uvl=.30, zmap=None):
        s.z0, s.z1, s.turns, s.prof, s.slit, s.nw, s.nl, s.ph = z0, z1, turns, prof, slit, nw, nl, ph; s.zm = zmap; s.r = Ribbon(name, nw + nl, w, hull=True, uvl=uvl); s.w = w
        t = np.linspace(0, 1, nw); s.t = t
    def zz(s, t): return s.z0 + (s.z1 - s.z0) * t if s.zm is None else np.interp(np.asarray(t) * s.turns, *s.zm)
    def pt(s, t):
        z = s.zz(t); a = s.ph + math.tau * s.turns * t; rx, ry = s.prof(z); g = 1 + .035 * t; c, n = np.cos(a), np.sin(a)
        if s.slit: zs, hz = s.slit; dip = np.exp(-((z - zs) / hz) ** 6) * np.clip((-n - .30) / .30, 0, 1); g = g * (1 - .45 * dip)
        return np.stack([rx * c * g, ry * n * g, z], -1), np.stack([c, n, 0 * z], -1)
    def set(s, M, k, end=None, sag=.05, on=True):
        s.r.show(on and k > .002)
        if not (on and k > .002): return
        t = np.minimum(s.t, k); P_, N_ = s.pt(t); e = 1e-3; A_, _ = s.pt(np.minimum(t, 1) * 0 + t); zz = s.zz(t); r1 = s.prof(zz + .02); r0 = s.prof(zz - .02); dr = (np.asarray(r1[0]) - np.asarray(r0[0])) / .04; dr = np.clip(dr, -3., 3.); S_ = N_ * dr[:, None] + np.array([0, 0, 1.]); S_ /= np.linalg.norm(S_, axis=1, keepdims=True); NN = N_ - np.array([0, 0, 1.]) * dr[:, None]; NN /= np.linalg.norm(NN, axis=1, keepdims=True)
        R_ = np.array(M.to_3x3()); T_ = np.array(M.translation); W = lambda q: q @ R_.T; P_ = W(P_) + T_; S_ = W(S_); NN = W(NN); u = np.linspace(0, 1, s.nl)[:, None]
        if end is None: q = np.repeat(P_[-1:], s.nl, 0); S2 = np.repeat(S_[-1:], s.nl, 0)
        else: q = P_[-1:] * (1 - u) + np.array([tuple(end)]) * u; q[:, 2] -= sag * 4 * u[:, 0] * (1 - u[:, 0]); S2 = S_[-1:] * (1 - u) + np.array([[0, 0, 1.]]) * u; S2 *= np.linalg.norm(S_[-1]) / np.linalg.norm(S2, axis=1, keepdims=True)
        s.r.set(np.concatenate([P_, q]), np.concatenate([S_, S2]), np.concatenate([NN, np.repeat(NN[-1:], s.nl, 0)])); s.tip = V(P_[-1])
def body_prof(z):
    """round the whole of Josephine: skirt, body, head"""
    zz = [.20, .36, .50, .66, .80, .92, 1.02, 1.14, 1.26, 1.35, 1.40, 1.46]; rr = [.262, .262, .270, .268, .272, .276, .292, .302, .290, .235, .160, .07]; r = np.interp(z, zz, rr); return r, r * .97
def big_roll(name, r=.27, w=.30, ol=.010, m=None):
    """roll of gauze, axis along x, root in its middle"""
    e = _em(name); o = lathe(name + "b", [(0, -w / 2 + .012), (r * .30, -w / 2 + .012), (r * .32, -w / 2), (r * .97, -w / 2), (r, -w / 2 + .015), (r, w / 2 - .015), (r * .97, w / 2), (r * .32, w / 2), (r * .30, w / 2 - .012), (0, w / 2 - .012)], m or GZ, "noline", 48, smooth=False); o.rotation_euler = (0, math.pi / 2, 0); A(e, o, ol)
    for s in (-1, 1):
        sp = [V((s * (w / 2 + .003), r * (.34 + .60 * i / 90) * math.cos(i * math.tau * 3.6 / 90), r * (.34 + .60 * i / 90) * math.sin(i * math.tau * 3.6 / 90))) for i in range(91)]; q = tubes(f"{name}s{s}", [sp], r * .016, GZL if r > .1 else INKM, 0, e, 6); q.visible_shadow = False
        q = _cyl(f"{name}h{s}", r * .30, .012, (s * (w / 2 - .004), 0, 0), bm_("rollh", "#c98a5a"), (0, math.pi / 2, 0)); q.parent = e
    return e
# ---------------------------------------------------------------- the big comic hand: five fingers, five little faces
FSK = "#fff6ee"; FRED = "#ff4a3c"; FSH = (.86, .80, .92)
class Hand:
    """left hand of Josephine. root = wrist, fingers along +z, palm to -y, thumb at -x, about .95 high at size 1. Finger 0 = thumb .. 4 = little finger.
    pose(M, bend = [5 angles sideways], curl = [5], red = [5], fat = [5], face = [5 names: smile | open | sad | none | sleep], gauze = [5 sizes], strip = [5 sizes], look)"""
    FG = [((-.215, -.02, .17), -52, .33, .098), ((-.185, 0, .44), -15, .40, .092), ((-.062, 0, .49), -4.5, .45, .095), ((.068, 0, .475), 6.5, .42, .092), ((.182, 0, .41), 19, .34, .083)]
    def __init__(s, name="hn", k=.21, ol=.034, kinds=("tan",) * 5, sw=1.45):
        s.e = _em(name); s.k = k; s.name = name; s.pm = soft(name + "_palm", FSK, shade=FSH, lo=.02, hi=1.35); b = T.bm_sphere(1, 40, 28)
        for v in b.verts: x, y, z = v.co; v.co = V((x * .262 * (1 + .06 * z), y * .125 * (1 - .15 * z), z * .27 + .27))
        A(s.e, T.mesh_obj(name + "_p", b, s.pm, "noline"), ol); s.f = []; q = lathe(name + "_cf", [(0, -.06), (.150, -.06), (.168, -.03), (.168, .05), (.150, .075), (0, .075)], bm_("cuff", "#2f8fd8", shade=(.58, .58, .84)), "noline", 32, smooth=True); q.scale = (1, .82, 1); A(s.e, q, ol * .9); s.cuff = q
        q = tubes(name + "_ln", [[V((-.13 + .024 * i, -.128 + .020 * abs(i - 5) / 5, .30 - .05 * math.sin(math.pi * i / 10))) for i in range(11)], [V((-.115 + .016 * i, -.128 + .0015 * i, .10 + .024 * i - .0016 * i * i)) for i in range(9)]], .0075, bm_("pline", "#d9b0b4"), 0, s.e, 6); q.visible_shadow = False
        for i, (p, a, L, r) in enumerate(s.FG):
            e = _em(f"{name}_f{i}"); e.parent = s.e; e.location = p; m = soft(f"{name}_fm{i}", FSK, shade=FSH, lo=.02, hi=1.35); b = T.bm_sphere(1, 28, 24)
            for v in b.verts:
                x, y, z = v.co; q = math.sqrt(max(1e-9, x * x + y * y)); zz = z; rr = (1 - abs(zz) ** 2.6) ** (1 / 2.6) if abs(zz) < 1 else 0; bulge = 1 + .07 * max(0, zz); v.co = V((x / q * rr * r * bulge if q > 1e-4 else 0, y / q * rr * r * bulge if q > 1e-4 else 0, zz * (L / 2 + r * .6) + L / 2 - r * .1))
            fg = T.mesh_obj(f"{name}_fg{i}", b, m, "noline"); A(e, fg, ol); zf = L * .80; F = dict(e=e, m=m, fg=fg, L=L, r=r)
            ey = Eyes(f"{name}_e{i}", r * .34, 1.02, e); ey.e.location = (0, -r * 1.02, zf + r * .10); F["ey"] = ey; mo = F["mo"] = {}; fy = lambda x, z, r=r: -math.sqrt(max(1e-6, (r * 1.045) ** 2 - x * x)) - .004; zm = zf - r * .50
            def ln(nm, pts, w=.0105): q = tubes(f"{name}_{nm}{i}", [[V((x, fy(x, z), z)) for x, z in pts]], w, INKM, 0, e, 8); q.visible_shadow = False; mo[nm] = [q]
            ln("smile", [(r * .36 * u, zm - r * .17 * (1 - u * u)) for u in np.linspace(-1, 1, 9)]); ln("sad", [(r * .30 * u, zm - r * .18 + r * .17 * (1 - u * u)) for u in np.linspace(-1, 1, 9)]); ln("wave", [(r * .36 * u, zm - r * .08 + r * .07 * math.sin(u * 8)) for u in np.linspace(-1, 1, 15)])
            oe = _em(f"{name}_oe{i}"); oe.parent = e; oe.location = (0, fy(0, 0) + .012, zm - r * .10); q = T.ell(f"{name}_om{i}", (r * .28, .020, r * .26), ZERO, MTH, c="noline", seg=20, rings=14); A(oe, q, .012); q.visible_shadow = False; q = T.ell(f"{name}_ot{i}", (r * .17, .012, r * .10), (0, -.014, -r * .12), TNG, c="noline", seg=16, rings=10); q.parent = oe; q.visible_shadow = False; mo["open"] = [oe]
            # gauze lump with a bow, and the sticky strip
            gz = _em(f"{name}_gz{i}"); gz.parent = e; gz.location = (0, 0, L * .36); h = L * .30; pr = [(0, -h)] + [(r * (1.30 + .13 * abs(math.sin(j * math.pi / 2)) + .12 * math.sin(math.pi * j / 8)) if 0 < j < 8 else r * 1.12, -h + 2 * h * j / 8) for j in range(9)] + [(0, h)]; o = lathe(f"{name}_gb{i}", pr, GZ, "noline", 30, smooth=True); A(gz, o, ol * .85)
            q = tubes(f"{name}_gl{i}", [[V(((r * 1.50) * math.cos(t), (r * 1.50) * math.sin(t), -h * .62 + zz + .10 * h * math.sin(t))) for t in np.linspace(0, math.tau, 30)] for zz in (0, h * .62, h * 1.24)], .007, bm_("gzd", "#9a8aa0"), 0, gz, 6); q.visible_shadow = False
            for sx in (-1, 1): q = T.ell(f"{name}_bw{i}{sx}", (r * .62, r * .20, r * .34), (sx * r * .58, -r * 1.55, h * .1), GZ, c="noline", seg=20, rings=12); q.rotation_euler = (0, -sx * .45, 0); A(gz, q, ol * .7)
            q = T.ell(f"{name}_bk{i}", (r * .24,) * 3, (0, -r * 1.68, h * .1), GZ, c="noline", seg=16, rings=10); A(gz, q, ol * .6); F["gz"] = gz
            st = _em(f"{name}_st{i}"); st.parent = e; st.location = (0, 0, L * .30); R_ = r * 1.055; o = plaster(f"{name}_sp{i}", 2 * math.pi * R_ * .97, r * sw, R_, .020, kinds[i], ol * .62); o.location = (0, -R_, 0); o.parent = st; F["st"] = st; F["pl"] = o; s.f.append(F)
        s.pose(Matrix.Identity(4))
    def pose(s, M, bend=(0,) * 5, curl=(0,) * 5, red=(0,) * 5, fat=(1,) * 5, face=("smile",) * 5, gauze=(0,) * 5, strip=(0,) * 5, look=(0, 0), wide=(1,) * 5, brow=(None,) * 5, f=0, on=True, blink_=True, gone=()):
        tagv(s.e, on)
        if not on: return
        s.e.matrix_world = M @ Matrix.Scale(s.k, 4)
        for i, F in enumerate(s.f):
            p, a, L, r = s.FG[i]; F["e"].rotation_euler = (D2(curl[i]), D2(a + bend[i]), 0); k = fat[i]; F["e"].scale = (k, k, 1 + .45 * (k - 1)); tint(F["m"], FSK, FRED, clamp(red[i]), FSH); kn = face[i]; n = (f + 23 * i) % 71; op = 0 if kn == "sleep" else .12 if n < 3 and blink_ and kn != "open" else 1
            F["ey"].pose(max(op, .001), look if isinstance(look[0], (int, float)) else look[i], brow[i], wide[i]); tagv(F["ey"].e, kn != "none" and op > .03)
            for nm, L_ in F["mo"].items(): [tagv(q, nm == ("smile" if kn == "sleep" else kn)) for q in L_]
            tagv(F["gz"], gauze[i] > .01); show(F["gz"], max(gauze[i], .001)); tagv(F["st"], strip[i] > .01); show(F["st"], max(strip[i], .001))
    def tip(s, i, z=.9): bpy.context.view_layer.update(); F = s.f[i]; return F["e"].matrix_world @ V((0, 0, F["L"] * z))
class Jo:
    """Josephine with her big hand. pose(): hand = dict for Hand.pose, hup = direction of the fingers, hpal = direction the palm looks (world)"""
    def __init__(s, name="jo", seed=5, k=.21, kinds=("tan",) * 5, big=True, sw=1.45):
        s.a = Act(Char(name, shirt="#2f8fd8", hair="#c2562c"), seed); bun(s.a.ch, "#c2562c"); skirt(s.a.ch, "#2f8fd8"); apron(s.a.ch, "#fff3dc"); s.h = Hand(name + "h", k, kinds=kinds, sw=sw) if big else None; s.ch = s.a.ch
        for z in (.150,): tie(s.a.ch, "#ffd23f", bow=True)
    def at(s, *a, **k): s.a.at(*a, **k); return s
    def hand(s, f, hup=None, hpal=(0, -1, 0), **k):
        """after the pose of the body"""
        p = s.ch.hand_world("L"); el = s.ch.root.matrix_world @ s.ch.joint["elbowL"].location; up = V(hup) if hup is not None else (p - el); s.h.pose(frame_m(p, up, hpal), f=f, **k)
    def hide(s): s.a.hide(); s.h.pose(Matrix.Identity(4), on=False)
# ---------------------------------------------------------------- cast (same clothes in every scene)
def earle(name="ea", seed=4): a = Act(Char(name, shirt="#3fa564", hair="#4a3026", hair_style="none"), seed); felt_hat(a.ch, "#b9743c", "#ffd23f"); tie(a.ch, "#e2332f", bow=True); braces(a.ch, "#2f5a48"); return a
def boss(name="bs", seed=8):
    """a tiny man with a big moustache and a monocle"""
    a = Act(Char(name, shirt="#7a3f8f", hair="#e8e2ea", hair_style="none", scale=.78), seed); walrus(a.ch, "#e8e2ea"); tie(a.ch, "#ffc23a"); bpy.context.view_layer.update()
    for i, (x, y, z, r) in enumerate(((RX * .96, .03, .02, .058), (-RX * .92, .03, .02, .058), (RX * .86, .10, .09, .062), (-RX * .82, .10, .09, .062))): o = T.ell(f"{name}_tf{i}", (r * .7, r, r), (x, y, z), bm_("wh", "#e8e2ea", shade=(.76, .72, .88)), c="noline", seg=20, rings=14); _add(a.ch, o, .010)
    return a
def grocer(name="gr", seed=8): return shopman(name, seed)
def client(name="cl", seed=3): a = Act(Char(name, shirt="#ffb52e", hair="#2b2430", hair_style="none", moustache=True), seed); bowler(a.ch, "#4a3a6a", "#e2466a"); tie(a.ch, "#2f6fc8"); return a
def lady2(name="l2", seed=6): a = Act(Char(name, shirt="#e2466a", hair="#5a3026", hair_style="none"), seed); felt_hat(a.ch, "#8e5bd0", "#ffd23f", feather="#ffd23f"); skirt(a.ch, "#e2466a"); return a
def camp_hat(ch, col="#c8a05a", band="#7a4a2a"):
    """broad flat-brimmed hat with a pinched top, plain"""
    m = bm_("chat" + col[1:], col, shade=(.62, .52, .68)); z0 = RZ * .52; o = lathe(ch.name + "_cht", [(0, .215), (RX * .22, .205), (RX * .52, .150), (RX * .84, .075), (RX * .92, .016), (RX * 1.52, .012), (RX * 1.54, .000), (RX * 1.50, -.010), (RX * .92, -.012), (0, -.012)], m, "chars", 48, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 - .10 * max(0, math.cos(4 * a)) * ss((v.co.z - .05) / .08); v.co.x *= q; v.co.y *= q
    o.location = (0, .012, z0); _add(ch, o); b = lathe(ch.name + "_chb", [(RX * .905, .014), (RX * .960, .014), (RX * .905, .052), (RX * .86, .052)], bm_("chb" + band[1:], band), "chars", 48); b.location = (0, .012, z0); _add(ch, b, 0)
def scout(i, name):
    c = (("#5a8f4a", "#e2332f"), ("#5a8f4a", "#ffc23a"), ("#5a8f4a", "#3f8fe0"))[i % 3]; a = Act(Char(name, shirt=c[0], hair=("#7a3f22", "#2b2430", "#d9843a")[i % 3], hair_style="none", scale=(.80, .86, .74)[i % 3]), 3 + 4 * i); camp_hat(a.ch)
    k = lathe(name + "_nk", [(0, .014), (.062, .012), (.082, -.012), (.052, -.050), (.018, -.082), (0, -.084)], bm_("nk" + c[1][1:], c[1], shade=(.66, .50, .68)), "noline", 24, smooth=True); k.scale.y = .70; fr = _tor(a.ch); k.location = (0, fr(0, .15) + .030, .172); k.parent = a.ch.torso; _hull(k, .005, taper=0); return a
def child(name="kd", seed=5): a = Act(Char(name, shirt="#ff7a45", stripes="#fff1c8", hair="#5a3026", scale=.86), seed); return a
# ---------------------------------------------------------------- kitchen things with a will of their own
class Carrot:
    """carrot on two legs; root on the ground, about .34 high at k = 1. run(d) = way gone"""
    def __init__(s, name="ca", k=1.):
        s.e = _em(name); s.k = k; s.b = _em(name + "_b"); s.b.parent = s.e; s.b.location = (0, 0, .07); m = bm_("carrot", "#ff8a2a", shade=(.78, .50, .52)); pr = [(0, 0), (.022, .004), (.038, .04), (.058, .12), (.072, .19), (.074, .225), (.055, .250), (0, .258)]; o = lathe(name + "_c", pr, m, "noline", 32, smooth=True); A(s.b, o, .008); R_ = lambda z: np.interp(z, [p[1] for p in pr[:-1]], [p[0] for p in pr[:-1]])
        for i, (a, z) in enumerate(((.9, .06), (2.4, .10), (.5, .13), (2.7, .045), (1.6, .035))): ink_line(f"{name}_r{i}", [((R_(z) + .001) * math.cos(a + t), -(R_(z) + .001) * math.sin(a + t), z) for t in (-.28, -.14, 0, .14, .28)], .0028, s.b)
        s.g = _em(name + "_g"); s.g.parent = s.b; s.g.location = (0, 0, .245)
        for i, (a, h) in enumerate(((-.5, .10), (0, .13), (.5, .10), (-.22, .115), (.25, .12))): q = T.ell(f"{name}_l{i}", (.020, .012, h / 2), (.5 * h * math.sin(a), .012 * (i % 3 - 1), .5 * h * math.cos(a)), bm_("cleaf", "#4aa83c", shade=(.54, .56, .72)), c="noline", seg=14, rings=12); q.rotation_euler = (0, a, 0); A(s.g, q, .006)
        s.ey = Eyes(name + "_e", .024, 1.05, s.b); s.ey.e.location = (0, -.070, .190); s.mo = {}
        s.mo["smile"] = ink_line(name + "_ms", [(x, -math.sqrt(max(1e-6, .0655 ** 2 - x * x)) - .002, .142 - .012 * (1 - (x / .026) ** 2)) for x in np.linspace(-.026, .026, 9)], .0040, s.b)
        e = s.mo["open"] = _em(name + "_mo"); e.parent = s.b; e.location = (0, -.056, .137); q = T.ell(name + "_mm", (.024, .016, .021), ZERO, MTH, c="noline", seg=20, rings=12); A(e, q, .005); q = box(name + "_mt", .032, .010, .010, (0, -.0125, .011), WHT, .003); q.parent = e
        s.lg = []
        for x in (-1, 1): l = T.mesh_obj(f"{name}_g{x}", T.bm_cyl(1, 1, 10), INKM, "noline"); l.parent = s.e; ft = T.ell(f"{name}_ft{x}", (.016, .026, .012), ZERO, INKM, c="noline", seg=12, rings=8); ft.parent = s.e; s.lg.append((l, ft, x))
    def pose(s, p, yaw=0, d=0., m=0., f=0, mouth="smile", brow=None, wide=1., look=(0, 0), tilt=0., lean=0., sq=1., hop=0., on=True, k=1.):
        tagv(s.e, on)
        if not on: return
        s.e.location = p; s.e.rotation_euler = (0, 0, D2(yaw)); s.e.scale = (s.k * k,) * 3; st = .11; b = .012 * abs(math.sin(d / st * math.pi)) * m; s.b.location = (0, 0, .066 + b + hop); s.b.rotation_euler = (lean, tilt, 0); s.b.scale = (sq ** -.5, sq ** -.5, sq); s.g.rotation_euler = (0, .25 * math.sin(f * .5) * (.3 + m), 0); s.ey.pose(1 if (f + 11) % 61 > 2 else .1, look, brow, wide)
        for n, e in s.mo.items(): tagv(e, n == mouth)
        for (l, ft, x), ph in zip(s.lg, (0, .5)):
            c = (d / (2 * st) + ph) % 1; q = V((x * .026, -(-st / 2 + st * ss(c * 2)) if c < .5 else -(st / 2 - st * (c - .5) * 2), .035 * math.sin(math.pi * c * 2) if c < .5 else 0)); q = V((x * .026, 0, 0)).lerp(q, m) + V((0, 0, .010 + hop)); T.stick(l, V((x * .020, 0, .085 + b + hop)), q, .0062); ft.location = q + V((0, -.010, 0))
class Pan:
    """frying pan with teeth: root = middle of its bottom, handle along +x, lid opens like a mouth; eyes on the lid"""
    def __init__(s, name="pn", r=.20):
        s.e = _em(name); s.r = r; m = bm_("pan", "#3c4468", shade=(.54, .52, .80), gloss=.5); s.m = m; A(s.e, lathe(name + "_b", [(0, 0), (r * .84, 0), (r, .075), (r * 1.03, .078), (r * .97, .066), (r * .80, .014), (0, .014)], m, "noline", 44), .009); s.hd = _em(name + "_hd"); s.hd.parent = s.e; tubes(name + "_h", [[V((r * .98, 0, .056)), V((r * 1.5, 0, .085)), V((r * 2.25, 0, .100))]], .020, m, .008, s.hd, 14); q = tubes(name + "_h2", [[V((r * 1.75, 0, .092)), V((r * 2.35, 0, .102))]], .027, bm_("panh", "#e2463a", shade=(.66, .48, .66)), .008, s.hd, 14)
        s.l = _em(name + "_l"); s.l.parent = s.e; s.l.location = (0, r * .98, .082); q = lathe(name + "_lb", [(0, .070), (r * .5, .062), (r * .88, .030), (r * 1.02, .006), (r * 1.02, -.004), (0, -.004)], bm_("panl", "#5a6496", shade=(.54, .52, .80), gloss=.5), "noline", 44, smooth=True); q.location = (0, -r * .98, 0); A(s.l, q, .009); q = _cyl(name + "_kn", .030, .036, (0, -r * .98, .085), bm_("panh", "#e2463a"), None); A(s.l, q, .007)
        W_ = bm_("tooth", "#ffffff", shade=(.80, .80, .94))
        def teeth(nm, par, off, up):
            bm = bmesh.new()
            for i in range(9):
                a = D2(-160 + 17.5 * i); c = V((r * .93 * math.cos(a), r * .93 * math.sin(a), 0)); t = V((-math.sin(a), math.cos(a), 0)); n = V((math.cos(a), math.sin(a), 0)); w = r * .125; h = .062 * up; b = [bm.verts.new(c + t * w * x + n * .010 * y) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; tp = bm.verts.new(c + V((0, 0, h))); bm.faces.new(b); [bm.faces.new((b[j], b[(j + 1) % 4], tp)) for j in range(4)]
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(nm, bm, W_, "noline", smooth=False); o.location = off; A(par, o, .005)
        teeth(name + "_tl", s.e, (0, 0, .070), 1); teeth(name + "_tu", s.l, (0, -r * .98, .002), -1); s.ey = Eyes(name + "_e", .036, 1.1, s.l); s.ey.e.location = (0, -r * 1.62, .085)
        q = _cyl(name + "_in", r * .84, .004, (0, 0, .024), MTH); q.parent = s.e; s.tg = T.ell(name + "_tg", (r * .34, r * .52, .018), (0, -r * .28, .036), TNG, c="noline", seg=24, rings=12); s.tg.parent = s.e
    def pose(s, open_=0., brow="angry", look=(0, 0), wide=1., jump=0., hot=0.): s.l.rotation_euler = (-D2(58) * open_, 0, 0); s.ey.pose(1, look, brow, wide); s.ey.e.rotation_euler = (D2(58) * open_ * .75, 0, 0); tint(s.m, "#3c4468", "#c8402c", hot, (.54, .48, .66))
def knife(name="kf", L=.24):
    """root = grip, blade along +x, edge down"""
    e = _em(name); A(e, box(name + "h", .13, .028, .036, (0, 0, 0), bm_("kfh", "#e2463a", shade=(.66, .48, .66)), .010), .006); bm = bmesh.new(); pr = [(.060, .026), (.060, -.046), (.060 + L * .80, -.046), (.060 + L * .95, -.020), (.060 + L, .026)]; a = [bm.verts.new((x, -.006, z)) for x, z in pr]; b = [bm.verts.new((x, .006, z)) for x, z in pr]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % 5], a[(i + 1) % 5])) for i in range(5)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(name + "b", bm, STEEL2, "noline", smooth=False), .006); return e
def scissors(name="sc", k=1., col="#e2463a"):
    """root = pivot, blades along +z, rings at -z, faces to -y. returns (root, set(angle)) ; tips .30 above, rings .20 below at k = 1"""
    e = _em(name); e.scale = (k,) * 3; H_ = []; m = bm_("sch" + col[1:], col, shade=(.66, .48, .66), gloss=.3)
    for s in (-1, 1):
        h = _em(f"{name}h{s}"); h.parent = e; bm = bmesh.new(); y0 = -.010 if s > 0 else .004; pr = [(-.018 * s, -.03), (.020 * s, -.03), (.024 * s, .05), (.004 * s, .30), (-.014 * s, .05)]; a = [bm.verts.new((x, y0, z)) for x, z in pr]; b = [bm.verts.new((x, y0 + .008, z)) for x, z in pr]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % 5], a[(i + 1) % 5])) for i in range(5)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(h, T.mesh_obj(f"{name}b{s}", bm, STEEL2, "noline", smooth=False), .006 / k ** .4)
        tubes(f"{name}k{s}", [[V((0, y0 + .004, -.01)), V((-s * .020, y0 + .004, -.06)), V((-s * .040, y0 + .004, -.095))]], .013, m, .006 / k ** .4, h, 10); q = torus(f"{name}r{s}", .045, .013, (-s * .052, y0 + .004, -.145), X90, m, c="noline", seg=28, rs=10); q.scale = (1, 1.15, 1); A(h, q, .006 / k ** .4); H_.append((h, s))
    A(e, _cyl(name + "p", .013, .030, (0, -.002, 0), GLD, X90), .004)
    def set_(a): [setattr(h, "rotation_euler", (0, s * a, 0)) for h, s in H_]
    set_(0); return e, set_
def ring_of(e, s, a, k=1.):
    """local place of a scissors ring when the blades are open by a"""
    c, n = math.cos(s * a), math.sin(s * a); x, z = -s * .052, -.145; return V(((x * c + z * n) * k, -.02, (-x * n + z * c) * k))
def steam_blobs(name, n=8, col="#ffffff"): L_ = puffs(n) if col == "#ffffff" else puffs(n); return L_
def steam(PF, f, src, up=V((0, 0, 1)), sp=.030, k=.07, per=16, on=1., seed=0, spread=.5):
    """steam stream: puffs leave src, grow, and shrink away"""
    for i, o in enumerate(PF):
        if on <= .01: show(o, 0); continue
        t = (f + i * per / len(PF) + seed) % per; u = t / per; o.location = V(src) + V(up) * sp * t + V((math.sin(i * 2.4) * .02 + .03 * spread * math.sin(i * 1.7) * u * 3, .02 * math.cos(i * 1.9), 0)); q = k * on * (.35 + 1.1 * u) * min(1, (1 - u) * 3); show(o, q); o.rotation_euler = (0, .4 * math.sin(i * 2), math.radians(-68) * 0)
# ---------------------------------------------------------------- boxes, first aid tin, sign
def heart_pts(k=1., n=44): return [(k * 16 * math.sin(t) ** 3 / 16, k * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in [math.tau * i / n for i in range(n)]]
def box_tex(kind=0):
    """our own made-up packet: violet with a sun-yellow stripe, a heart and one plaster; no words"""
    a, b = (("#7a4fc0", "#ffc23a"), ("#2fa39a", "#ffe08a"), ("#e2564a", "#ffd98a"))[kind % 3]
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=a); d.rectangle((0, h * .72, w, h * .86), fill=b); d.rounded_rectangle((w * .30, h * .20, w * .92, h * .54), int(h * .17), fill="#f4a869", outline=INK, width=10); d.rectangle((w * .50, h * .22, w * .72, h * .52), fill="#fff8ec", outline=INK, width=6); d.polygon([(w * .15 + x * h * .17, h * .38 - z * h * .17) for x, z in heart_pts()], fill="#ff5f7a", outline=INK)
    return tex(f"bd_box{kind % 3}", (700, 360), fn)
def packet(name, w=.34, h=.17, d=.10, kind=0, ol=.007):
    """box, root in the middle of its bottom, picture to -y"""
    e = _em(name); c = ("#7a4fc0", "#2fa39a", "#e2564a")[kind % 3]; A(e, box(name + "b", w, d, h, (0, 0, h / 2), bm_("pk" + c[1:], c), .006), ol); q = pic(name + "p", box_tex(kind), w * .95, h * .92, (0, -d / 2 - .004, h / 2), e, d=.006, toon_=True); return e
def tin_tex():
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#e2402f"); d.rounded_rectangle((26, 26, w - 26, h - 26), 40, outline="#ffd98a", width=16); d.ellipse((w / 2 - h * .30, h * .20, w / 2 + h * .30, h * .80), fill="#fff8ec", outline=INK, width=10); d.polygon([(w / 2 + x * h * .19, h * .51 - z * h * .19) for x, z in heart_pts()], fill="#ff5f7a", outline=INK)
    return tex("bd_tin", (640, 460), fn)
class Tin:
    """first aid tin: root in the middle of its bottom, lid hinged at the back edge; open_ 0..1"""
    def __init__(s, name="tn", w=.36, d=.26, h=.12, ol=.007, n=5):
        s.e = _em(name); m = bm_("tin", "#e2402f", shade=(.66, .46, .66), gloss=.3); mi = bm_("tini", "#ffd98a"); t = .014; s.w, s.d, s.h = w, d, h; o = lattice(name + "w", [(-w / 2, -w / 2 + t), (w / 2 - t, w / 2)], [(-d / 2, -d / 2 + t), (d / 2 - t, d / 2)], 0, h, m, 0); o.rotation_euler = (-math.pi / 2, 0, 0); bpy.context.view_layer.update(); me = o.data; me.transform(o.matrix_basis); o.matrix_basis = Matrix.Identity(4); [setattr(v, "co", V((v.co.x, v.co.y, abs(v.co.z)))) for v in me.vertices]
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(me); bm.free(); A(s.e, o, ol); A(s.e, box(name + "f", w - .01, d - .01, .012, (0, 0, .008), mi), 0); s.l = _em(name + "l"); s.l.parent = s.e; s.l.location = (0, d / 2, h + .006); A(s.l, box(name + "lb", w + .012, d + .012, .026, (0, -d / 2, .012), m, .006), ol); q = box(name + "lp", w * .92, d * .92, .004, (0, -d / 2, .0275), T.toon("bd_tinm", "#ffffff", tex=tin_tex(), shadow=(.68, .56, .78), ao=False), 0); uvplane(q); q.parent = s.l; q = box(name + "lg", .05, .014, .03, (0, -d - .008, .010), GLD, .004); A(s.l, q, ol * .6); s.in_ = []
        for i in range(n): q = plaster(f"{name}i{i}", w * .50, .062, None, .008, ("tan", "pink", "tan", "blue", "tan")[i % 5], .004); q.parent = s.e; q.location = (-.05 + .10 * (i % 2), -d * .30 + d * .60 * i / max(1, n - 1), .050 + .012 * i); q.rotation_euler = (-math.pi / 2 + .25, 0, .15 * (-1) ** i); s.in_.append(q)
    def open(s, k): s.l.rotation_euler = (-D2(112) * k, 0, 0)
# ---------------------------------------------------------------- wipes right in front of the lens
def lens_k(D): return D * math.tan(cam.data.angle / 2)
class PlasterWipe:
    """a giant plaster is slapped on the lens. set(u): 0 = away (right, tilted), .5 = everything covered, 1 = pulled off to the left"""
    def __init__(s, name="pw", kind="tan", D=.5):
        s.D = D; s.e = _em(name); s.o = plaster(name + "o", 7.2, 3.1, None, .02, kind, .035); s.o.parent = s.e; s.o.visible_shadow = False; [setattr(q, "visible_shadow", False) for q in s.o.children]; s.o.data.materials[0] = emit_tex(name + "_m", plaster_tex(kind)); s.o.data.materials[1] = flatm("pwb", "#fff1e0")
    def set(s, u):
        on = 0 < u < 1; tagv(s.e, on)
        if not on: return
        bpy.context.view_layer.update(); k = lens_k(s.D); x = lerp(6.0, 0, u * 2) if u < .5 else lerp(0, -6.0, u * 2 - 1); r = lerp(.55, .30, min(1, u * 2)) if u < .5 else lerp(.30, .05, u * 2 - 1); s.e.matrix_world = cam.matrix_world @ Matrix.Translation((x * k * .72, .35 * x * k * .72, -s.D)) @ Matrix.Rotation(-math.pi / 2, 4, "X") @ Matrix.Rotation(-r, 4, "Y") @ Matrix.Scale(k, 4)
def gauze_cloth():
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#fff8ee")
        for i in range(46): x = w * i / 46; d.line((x, 0, x, h), fill="#eadfd8", width=5)
        for j in range(72): y = h * j / 72; d.line((0, y, w, y), fill="#eadfd8", width=5)
        for i in range(5): x = w * (i + .5) / 5; d.line([(x + 18 * math.sin(j * .5 + i), h * j / 30) for j in range(31)], fill="#d8c8d4", width=16, joint="curve")
    return tex("bd_gcloth", (700, 1100), fn)
def lid_tex():
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#e2402f"); d.rounded_rectangle((20, 20, w - 20, h - 20), 60, outline="#ffd98a", width=18); r = w * .30; d.ellipse((w / 2 - r, h / 2 - r, w / 2 + r, h / 2 + r), fill="#fff8ec", outline=INK, width=12); d.polygon([(w / 2 + x * r * .62, h * .51 - z * r * .62) for x, z in heart_pts()], fill="#ff5f7a", outline=INK)
    return tex("bd_lid", (640, 1167), fn)
class LidWipe:
    """the red lid of the tin shuts over the lens and opens again. set(u): 0 = open above, .5 = shut, 1 = open"""
    def __init__(s, name="lw", D=.5):
        s.D = D; e = s.e = _em(name); m = emit_tex(name + "_m", lid_tex()); q = box(name + "b", 2.6, .10, 2.7, (0, 0, -1.30), flatm("lidr", "#e2402f"), .05); A(e, q, .03); p = box(name + "p", 1.02, .02, 1.86, (0, -.065, -1.05), m, 0); uvplane(p); p.parent = e; [setattr(o, "visible_shadow", False) for o in e.children_recursive]
        for x in (-.75, .75): pass
    def set(s, u):
        on = 0 < u < 1; tagv(s.e, on)
        if not on: return
        bpy.context.view_layer.update(); k = lens_k(s.D); g = min(u, 1 - u) * 2; a = lerp(D2(96), 0, g); s.e.matrix_world = cam.matrix_world @ Matrix.Translation((0, 1.20 * k + (1 - g) * .35 * k, -s.D - .02)) @ Matrix.Rotation(-math.pi / 2, 4, "X") @ Matrix.Rotation(a, 4, "X") @ Matrix.Scale(k, 4)
class CloudWipe:
    """the picture fills with thick comic steam and clears again. set(u): 0 = clear, .5 = all white, 1 = clear"""
    def __init__(s, name="cw", D=.5):
        s.D = D; s.e = _em(name); s.P = []; r = random.Random(5); M3 = [flatm(f"cwm{i}", c) for i, c in enumerate(("#fffdfa", "#efe8fb", "#ddd4f4"))]; m = M3[2]; s.b = box(name + "bk", 8, 8, .01, (0, 0, -.30), m, 0); s.b.parent = s.e; s.b.visible_shadow = False
        for i in range(24): x, y = (i % 4 - 1.5) * .40, (i // 4 - 2.5) * .66; o = T.ell(f"{name}{i}", (.52, .56, .10), (x + r.uniform(-.06, .06), y + r.uniform(-.1, .1), .06 * (i % 3) + .002 * i), M3[2 - i % 3], c="noline", seg=30, rings=18); A(s.e, o, .028); o.visible_shadow = False; [setattr(q, "visible_shadow", False) for q in o.children]; s.P.append((o, (i // 4) / 5 * .5 + r.uniform(0, .25)))
    def set(s, u):
        on = 0 < u < 1; tagv(s.e, on)
        if not on: return
        bpy.context.view_layer.update(); s.e.matrix_world = cam.matrix_world @ Matrix.Translation((0, 0, -s.D)) @ Matrix.Scale(lens_k(s.D), 4); tagv(s.b, .36 < u < .64)
        for o, d in s.P: q = ss((u * 2 - d * .35) / .74) if u < .5 else 1 - ss((u * 2 - 1 - (.75 - d) * .35) / .74); show(o, 1.04 * q)
def window(name, x, z, w, h, y, path, m, em=1.2, nx=1, nz=1, sill=True):
    """picture of the outside behind a frame with nx x nz crossbars; y = the wall. Stouter ink than in tkit: it stays wide enough from far away"""
    o = pic(name + "v", path, w, h, (x, y - .012, z), em=em, d=.02); b, c = .075, .044
    lattice(name + "f", [(x - w / 2 - b, x - w / 2 + .01)] + [(x - w / 2 + w * i / (nx + 1) - c / 2, x - w / 2 + w * i / (nx + 1) + c / 2) for i in range(1, nx + 1)] + [(x + w / 2 - .01, x + w / 2 + b)], [(z - h / 2 - b, z - h / 2 + .01)] + [(z - h / 2 + h * i / (nz + 1) - c / 2, z - h / 2 + h * i / (nz + 1) + c / 2) for i in range(1, nz + 1)] + [(z + h / 2 - .01, z + h / 2 + b)], y - .085, y + .02, m, .015)
    if sill: ib(name + "s", w + .30, .20, .055, (x, y - .09, z - h / 2 - b - .010), m, .012, .012)
    return o
class Moony:
    """round yellow friend with a sleepy face: the moon of the camp and the balloon of the playroom look the same. r = 1; a plaster sits at PLM"""
    PL = (.47, .52, -.62)
    def __init__(s, name, balloon=False):
        s.e = _em(name); m = T.toon(name + "_m", "#ffe07a", shadow=(.96, .86, .84), ao=False, grad=.2); o = T.ell(name + "b", (1, 1, 1), ZERO, m, c="noline", seg=72, rings=48); A(s.e, o, .030); o.visible_shadow = False; s.ey = Eyes(name + "e", .125, 1.75, s.e); s.ey.e.location = (0, -.965, .10); f = lambda x, z, k=1.008: -math.sqrt(max(1e-6, k * k - x * x - z * z))
        s.sm = ink_line(name + "sm", [(x, f(x, z), z) for x, z in [(.20 * u, -.24 - .10 * (1 - u * u)) for u in np.linspace(-1, 1, 13)]], .017, s.e); s.sm.visible_shadow = False
        for i, (x, z, q) in enumerate(((-.52, .42, .15), (-.62, -.36, .11), (.60, -.30, .13), (.08, .70, .10), (-.22, -.66, .12))):
            c = V((x, f(x, z, 1.0), z)); d = T.ell(f"{name}c{i}", (q, .012, q * .92), ZERO, bm_("mspot", "#ffcf52", shade=(.96, .86, .84)), c="noline", seg=28, rings=12); d.parent = s.e; d.visible_shadow = False; d.matrix_local = Matrix.Translation(c * .996) @ (-c).to_track_quat("Y", "Z").to_matrix().to_4x4()
    def spot(s, x, z, rot=0.):
        """matrix (local) of a plaster lying on the ball at x, z"""
        c = V((x, -math.sqrt(max(1e-6, 1 - x * x - z * z)), z)); return Matrix.Translation(c * 1.004) @ (-c).to_track_quat("Y", "Z").to_matrix().to_4x4() @ Matrix.Rotation(rot, 4, "Y")
def path_arc(a, b, h, u): u = clamp(u); return V(a).lerp(V(b), u) + V((0, 0, h * 4 * u * (1 - u)))
def pop(f, t0, n=7, o=.35): u = (f - t0) / n; return 0. if u <= 0 else 1. if u >= 1.8 else ss(u) if u < 0 else (1 - math.exp(-4.5 * u) * math.cos(u * 7.5)) * (1 if u > 0 else 0)
def pick(f, *q):
    """face by frame: pick(f, first, (frame, face), ...)"""
    r = q[0]
    for t, e in q[1:]:
        if f >= t: r = e
    return r
