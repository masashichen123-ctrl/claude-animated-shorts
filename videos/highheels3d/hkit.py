# High heels Short in the Blender look: the shoe (one lofted solid with lining, sole and heel), the horse, ruffs, wigs, gowns, the cast. Import after setting BLIGHT (party | persia | city | garden | palace | wedding).
import os, sys, importlib.util as _iu
_HH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_HH, "..", "barber3d"))
if len(sys.argv) > 2: os.environ['BSCALE'] = sys.argv[3] if len(sys.argv) > 3 else '1.0'
import look as _LK3
_LK3.PRESETS["party"] = dict(top="#2a1a5e", mid="#4a2a8a", hor="#7a3fa8", gnd="#2a1c50", sun=(.50, .74, -.62), col="#fff0dc", tint=(1.05, .99, .92), k=1.)
_LK3.PRESETS["persia"] = dict(top="#1f86d8", mid="#6cc4f0", hor="#ffe9b8", gnd="#d8a050", sun=(.52, .72, -.58), col="#ffe8b8", tint=(1.08, 1., .86), k=1.)
_LK3.PRESETS["city"] = dict(top="#2f7fe0", mid="#8fc8f6", hor="#fff0d8", gnd="#a08f88", sun=(.46, .76, -.62), col="#fff0d8", tint=(1.04, 1., .93), k=1.)
_LK3.PRESETS["garden"] = dict(top="#3a9ae8", mid="#a0dcfa", hor="#fff4dc", gnd="#6aa04a", sun=(-.48, .74, -.62), col="#fff2d4", tint=(1.05, 1., .91), k=1.)
_LK3.PRESETS["palace"] = dict(top="#2a2430", mid="#3a3038", hor="#4a3c3c", gnd="#3a3038", sun=(.50, .74, -.62), col="#ffe9c4", tint=(1.07, .99, .87), k=1.)
_LK3.PRESETS["wedding"] = dict(top="#5a5ac8", mid="#ff9f8a", hor="#ffdf9a", gnd="#7a8a4a", sun=(.60, .70, -.52), col="#ffe0ac", tint=(1.10, .98, .84), k=1.)
_sp3 = _iu.spec_from_file_location("slkit", os.path.join(_HH, "..", "slinky3d", "kit.py")); SK = _iu.module_from_spec(_sp3); sys.modules["slkit"] = SK; _sp3.loader.exec_module(SK)
globals().update({k: v for k, v in vars(SK).items() if not k.startswith("__") and k not in ("_H0", "_iu", "_sp2", "_mine")})
import numpy as np
from PIL import Image as _PI2, ImageDraw as _ID2
from char3d import _ink_hull_mat
from cast3d import _bvh
def hm(n, c, **k): return soft("hh_" + n, c, **{**dict(shade=(.64, .54, .76), lo=0., hi=1.2), **k})
def ht_(n, p, sh=SH, **k): return T.toon("hh_" + n, "#ffffff", tex=p, shadow=sh, **k)
def tone(n, c, sh=SH, **k): return T.toon("hh_" + n, c, shadow=sh, **k)
def vis(o, on): [setattr(q, "hide_render", not on) for q in [o, *o.children_recursive]]
def rtex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png"); im = _PI2.new("RGBA", size, (0, 0, 0, 0)); fn(_ID2.Draw(im), size); im = im.resize((size[0] // 2, size[1] // 2), _PI2.LANCZOS); im.save(p); return p
def ell_(n, r, loc, m, ol=.007, par=None, rot=None, seg=24, rings=16):
    o = T.ell(n, r, loc, m, c="noline", seg=seg, rings=rings); o.parent = par
    if rot: o.rotation_euler = rot
    if ol:
        bm = bmesh.new(); bm.from_mesh(o.data)          # shell kept even on squashed balls
        h = _hull(o, ol, taper=.2); bm.free()
    return o
def melt(name, balls, mat, vox=.03, it=6, par=None, ol=.012):
    """balls of clay melted into one skin"""
    bm = bmesh.new()
    for c, r, rot in balls:
        q = T.bm_sphere(1, 20, 12); q.transform(Matrix.Translation(V(c)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*r, 1))); me = bpy.data.meshes.new("_t"); q.to_mesh(me); q.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj(name, bm, mat, "noline"); a = o.modifiers.new("v", "REMESH"); a.mode = "VOXEL"; a.voxel_size = vox; a.use_smooth_shade = True; b = o.modifiers.new("s", "SMOOTH"); b.iterations = it; b.factor = .5; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    if not me.materials: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    o.parent = par; _hull(o, ol, taper=.2) if ol else None; return o
def grid_obj(name, G, mat, closed=False, ol=.006, par=None, smooth=True, two=False):
    """skin over rows of points; closed = every row is a ring"""
    bm = bmesh.new(); R_ = [[bm.verts.new(p) for p in r] for r in G]
    for a, b in zip(R_, R_[1:]):
        n = len(a)
        for i in range(n if closed else n - 1): j = (i + 1) % n; bm.faces.new((a[i], b[i], b[j], a[j]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-6)
    if closed: [bm.faces.new(q) if len({v for v in q if v.is_valid}) > 2 and all(v.is_valid for v in q) else None for q in (R_[0], R_[-1])]
    if two: bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=two)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline", smooth=smooth); o.parent = par; _hull(o, ol, taper=0) if ol else None; return o
# ================================================================ THE SHOE
def _pch(xs, ys, x):
    """monotone cubic through the points (same values as scipy's PchipInterpolator, which the render machines lack)"""
    n = len(xs); h = [xs[i + 1] - xs[i] for i in range(n - 1)]; m = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    def end(h0, h1, m0, m1):
        d = ((2 * h0 + h1) * m0 - h0 * m1) / (h0 + h1)
        return 0. if d * m0 <= 0 else 3 * m0 if m0 * m1 <= 0 and abs(d) > 3 * abs(m0) else d
    if n == 2: d = [m[0]] * 2
    else:
        d = [end(h[0], h[1], m[0], m[1])]
        for i in range(1, n - 1): a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]; d.append(0. if m[i - 1] * m[i] <= 0 else (a + b) / (a / m[i - 1] + b / m[i]))
        d.append(end(h[-1], h[-2], m[-1], m[-2]))
    i = 0
    while i < n - 2 and x >= xs[i + 1]: i += 1
    t = x - xs[i]; c = (3 * m[i] - 2 * d[i] - d[i + 1]) / h[i]; e = (d[i] + d[i + 1] - 2 * m[i]) / h[i] ** 2
    return ys[i] + t * (d[i] + t * (c + t * e))
REDS = hm("red", "#f0202e", shade=(.66, .34, .52), gloss=.75, gloss_lo=.22, gloss_hi=.42); LINING = hm("lin", "#ffdca8", shade=(.80, .62, .66)); SOLE = hm("sole", "#4a2436"); GOLDM = hm("gold", "#ffc62e", shade=(.78, .52, .52), gloss=.5)
class Shoe:
    """one shoe, length L (toe to -y), sole on z = 0, its middle at the root. kind: pump (thin heel) or court (thick waisted heel, for the men). s runs 0 toe .. 1 heel"""
    def __init__(s, name, L=1., H=.40, kind="pump", up=None, heel=None, sole=None, lin=None, ol=.006, trim=None, orn=None, par=None, ns=44, na=30, glint=True):
        s.r = _em(name); s.r.parent = par; s.L, s.H, s.kind = L, H, kind; up = up or REDS; lin = lin or LINING; heel = heel or up; sole = sole or SOLE; s.t = .024
        c = kind == "court"; s.wk = ([0, .06, .14, .28, .45, .62, .80, .93, 1], [.10, .118, .140, .158, .132, .108, .118, .108, .096]) if c else ([0, .06, .14, .28, .45, .62, .80, .93, 1], [.070, .098, .126, .148, .118, .088, .104, .096, .084])
        s.hk = ([0, .12, .30, .45, .70, .90, 1], [.10, .155, .250, .290, .330, .400, .430]) if c else ([0, .12, .30, .45, .70, .90, 1], [.085, .130, .205, .215, .250, .330, .360])
        S_ = [.5 - .5 * math.cos(math.pi * i / ns) for i in range(ns + 1)]; g = lambda inn: [[V(s.pt(q, a / na * 2 - 1, inn)) * L for a in range(na + 1)] for q in S_]
        O_, I_ = g(0), g(1); bm = bmesh.new(); vo = [[bm.verts.new(p) for p in r] for r in O_]; vi = [[bm.verts.new(p) for p in r] for r in I_]
        for i in range(ns):
            for j in range(na): bm.faces.new((vo[i][j], vo[i][j + 1], vo[i + 1][j + 1], vo[i + 1][j])); q = bm.faces.new((vi[i][j], vi[i + 1][j], vi[i + 1][j + 1], vi[i][j + 1])); q.material_index = 1
            if s.phi(S_[i + 1]) < math.pi - 1e-6:
                for j in (0, na): q = bm.faces.new((vo[i][j], vo[i + 1][j], vi[i + 1][j], vi[i][j])); q.material_index = 2
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=L * 1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = s.body = T.mesh_obj(name + "u", bm, [up, lin, trim or up], "noline"); o.parent = s.r; _hull(o, ol, taper=.15)
        # ink along the edge of the opening
        op = [q for q in (.5 - .5 * math.cos(math.pi * i / 90) for i in range(91)) if s.phi(q) < math.pi - 1e-6]; L_ = [V(s.pt(q, 1, 0)) * L for q in op]; R_ = [V(s.pt(q, -1, 0)) * L for q in op]; e = [V((0, L_[0].y - .004 * L, L_[0].z))] + L_[:-1] + [V((0, L_[-1].y, L_[-1].z))] + R_[:-1][::-1]
        q = tubeobj(name + "e", e, ol * (.55 if trim is None else 1.5), INKT if trim is None else trim, 0 if trim is None else ol * .6, s.r, 8, closed=True); q.visible_shadow = False
        # sole
        G = []
        for q in S_:
            y, w, z = (q - .5) * L, (s.hw(q) + .008) * L * (1 if 0 < q < 1 else .3), (s.zs(q) + s.t) * L
            y += (-.006 if q < .5 else .004) * L; G.append([V((-w, y, z + .004 * L)), V((w, y, z + .004 * L)), V((w, y, z - s.t * L)), V((-w, y, z - s.t * L))])
        so = grid_obj(name + "s", G, sole, True, ol, s.r, smooth=False)
        # heel
        G = []; top = s.zs(.92) * L + .006 * L; K = ((0., 1.), (.12, .92), (.35, .72 if c else .50), (.65, .66 if c else .33), (.94, .80 if c else .29), (1., .82 if c else .29)); yb = .405 if c else .430
        for t, k in [(u, _pch([q[0] for q in K], [q[1] for q in K], u)) for u in (1., .97, .94, .85, .76, .67, .58, .49, .40, .31, .22, .12, .06, 0.)]:
            z = lerp(top, 0, t); cy = lerp(.415, yb, ss(t)) * L; rx = (.098 if c else .088) * k * L; ry = (.100 if c else .082) * k * L; G.append([V((rx * math.cos(a), cy + ry * math.sin(a) * (.75 if math.sin(a) < 0 else 1), z)) for a in (math.tau * i / 22 for i in range(22))])
        he = grid_obj(name + "h", G, heel, True, ol, s.r); he.data.set_sharp_from_angle(angle=.9); s.heel = he
        if glint:
            for k, (q0, q1, a, w) in enumerate(((.07, .25, .50, .050), (.275, .33, .50, .045), (.80, .95, .50, .040))):
                G = []
                for i in range(13): u = i / 12; q = lerp(q0, q1, u); d = w * math.sin(math.pi * u) ** .6 + 1e-4; G.append([V(s.pt(q, -(a + v * d), 0, .0035)) * L for v in (-1, 0, 1)])
                g_ = grid_obj(f"{name}g{k}", G, T.flat("hh_gli", "#ffffff", 1., .82), ol=0, par=s.r); g_.visible_shadow = False
        if orn: s.ornament(orn, ol)
    def zs(s, q): return s.H * ss((q - .27) / .56)
    def hw(s, q): return _pch(*s.wk, q) * (math.sqrt(max(0, 1 - (1 - q / .10) ** 2)) if q < .10 else math.sqrt(max(0, 1 - ((q - .90) / .10) ** 2)) if q > .90 else 1)
    def phi(s, q): return math.pi - 1.32 * ss((q - .27) / .26) if q > .27 else math.pi
    def pt(s, q, v, inn=0, off=0.):
        """point of the skin (length 1): v = -1 .. 1 round from one edge of the opening under the foot to the other; inn = lining, off = lifted off"""
        w, h = s.hw(q), _pch(*s.hk, q) * (.55 + .45 * math.sqrt(max(0, 1 - (1 - q / .10) ** 2)) if q < .10 else 1); a = v * s.phi(q); z0 = s.zs(q) + s.t; y = q - .5; tk = .014
        if inn: w = max(0, w - tk) if 0 < q < 1 else 0; h -= 2 * tk * min(1, q * 8); z0 += tk; y *= .972
        x = (w + off) * math.copysign(abs(math.sin(a)) ** .75, math.sin(a)); z = z0 + h * (.5 - .5 * math.copysign(abs(math.cos(a)) ** .85, math.cos(a)))
        if a and not inn: z = max(z, z0 - .002)
        return (x, y, z + off * .8 * (1 if abs(v) > .4 else 0))
    def ornament(s, kind, ol):
        L = s.L; p = V(s.pt(.285, 1, 0)) * L; e = _em(s.r.name + "_or"); e.parent = s.r; e.location = p + V((0, .0, .012 * L)); e.rotation_euler = (-.5, 0, 0); n = s.r.name; s.orn = e
        if kind == "bow" or kind == "rose":
            m = hm("bow" + ("r" if kind == "bow" else "g"), "#ff5fa0" if kind == "bow" else "#ffd23f")
            for x in (-1, 1): ell_(f"{n}bw{x}", (.085 * L, .040 * L, .055 * L), (x * .078 * L, 0, .01 * L), m, ol * .8, e, (0, x * .25, 0))
            ell_(n + "bk", (.036 * L, .036 * L, .036 * L), (0, -.022 * L, .008 * L), GOLDM if kind == "bow" else hm("bowk", "#ff5fa0"), ol * .8, e, seg=16, rings=10)
        elif kind == "buckle": q = tubeobj(n + "bu", [V((x * .062 * L, -.02 * L, z * .045 * L)) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .012 * L, GOLDM, ol * .7, e, 8, closed=True)
    def put(s, p, yaw=0, rot=None, k=1.): s.r.location = p; s.r.rotation_euler = rot or (0, 0, D2(yaw)); s.r.scale = (max(k, 0),) * 3
SPOT_ = .80             # where the ankle stands, as part of the length
def fit(a, up, heel=None, L=.27, H=.36, orn=None, trim=None, kind="court", lin=None, lift=True, ns=22, na=18):
    """put heeled shoes on an actor: they ride on its feet and lift it by the height of the heel"""
    a.shoes = {}
    for k in "LR":
        ft = a.ch.foot[k]; ft.hide_render = True; sh = Shoe(f"{a.ch.name}sh{k}", L, H, kind, up, heel, lin=lin, ol=.0055, orn=orn, trim=trim, ns=ns, na=na, glint=False); sh.r.parent = ft; z = (sh.zs(SPOT_) + .030) * L; sh.r.location = (0, -(SPOT_ - .5) * L, -z); a.shoes[k] = sh
    a.lift = z if lift else 0; return a
class Act(Act):
    """an actor who may stand on heels (.lift); world targets land right for scaled actors too"""
    lift = 0.; _hid = False
    def at(s, x, y, yaw, z=0.):
        if s._hid: s.hide(False)
        super().at(x, y, yaw, z + s.lift * s.ch.scale); return s
    def loc(s, p): return tuple(V(super().loc(p)) / s.ch.scale)
    def feet(s, L=(0, 0), R=(0, 0)):
        """(pitch, roll) of each shoe"""
        for k, sx, (p, r) in (("L", 1, L), ("R", -1, R)): s.ch.foot[k].rotation_euler = (p, r, -sx * .28)
    def hide(s, on=True): s._hid = on; vis(s.ch.root, not on); [setattr(o, "hide_render", True) for o in s.ch.foot.values()] if hasattr(s, "shoes") else None
def step(a, f, x, y, yaw, d, m=1., st=.30, z=0., **k):
    """walk on heels, feet planted; d = way gone, m = how much walking"""
    a.at(x, y, yaw, z); ph = d / (2 * st) / a.ch.scale; F_ = walk_feet(ph, st, .075); lg = [tuple(V(b).lerp(V(q), m)) for q, b in zip(F_, ((.085, 0, 0), (-.085, 0, 0)))]; s = .11 * math.sin(ph * math.tau) * m
    k.setdefault("armL", (.185, s, .53)); k.setdefault("armR", (-.185, -s, .53)); a.pose(f, legs=lg, bob=.016 * abs(math.sin(ph * math.tau)) * m, lean=k.pop("lean", .04 * m), **k); a.feet(*[(-.35 * min(1, q[2] / .075) * m, 0) for q in F_])
# ================================================================ clothes
def ruff(ch, r=.225, col="#ffffff"):
    m = hm("ruff", col, shade=(.74, .74, .92)); n = 72; G = []
    for q, z in ((.075, .0), (r * .80, .030), (r, .012), (r * .985, -.012), (r * .78, -.034), (.075, -.02)): G.append([V((q * math.cos(a) * (1 + .02 * math.cos(a * 18)), q * math.sin(a) * .95, z + (.020 * math.sin(a * 18) if q > .1 else 0))) for a in (math.tau * i / n for i in range(n))])
    o = grid_obj(ch.name + "_ru", G, m, True, .0065, ch.torso); o.location = (0, 0, .165); o.rotation_euler = (.06, 0, 0); return o
def breeches(ch, col, k=1.):
    m = hm("br" + col[1:], col)
    for x in (-1, 1): o = ell_(f"{ch.name}_br{x}", (.098 * k, .098 * k, .115 * k), (x * .070, 0, .545), m, .009, ch.root); 
    for x in (-1, 1): q = torus(f"{ch.name}_bk{x}", .052, .013, (x * .070, 0, .445), (0, 0, 0), GOLDM, c="noline", seg=24); A(ch.root, q, .005)
def buttons(ch, m=None, n=3):
    fr = _tor(ch)
    for i in range(n): z = .085 - .062 * i; q = T.ell(f"{ch.name}_bu{i}", (.0135, .010, .0135), (0, fr(0, z) - .005, z), m or GOLDM, c="noline", seg=12, rings=8); q.parent = ch.torso; _hull(q, .004, taper=0)
def bighat(ch, col, band, plume, k=1.):
    """wide-brimmed hat with a big curled feather"""
    m = hm("bh" + col[1:], col); z = RZ * .60; n = 48; G = []
    for r, dz in ((RX * .70, .03), (RX * 1.45 * k, .0), (RX * 1.45 * k, -.022), (RX * .70, .0)): G.append([V((r * math.cos(a), r * math.sin(a) + .012, z + dz + (r > RX) * (.055 * max(0, math.cos(a - .3)) ** 2 + .018 * math.sin(a * 2)))) for a in (math.tau * i / n for i in range(n))])
    o = grid_obj(ch.name + "_bh", G, m, True, .011, ch.head); d = lathe(ch.name + "_bd", [(RX * .93, z - .02), (RX * .90, z + .06), (RX * .84, z + .135), (RX * .66, z + .185), (0, z + .20)], m, "noline", 40, smooth=True); d.location.y = .012; A(ch.head, d, .011); b = lathe(ch.name + "_bb", [(RX * .94, z + .022), (RX * .945, z + .062), (RX * .90, z + .064)], hm("bb" + band[1:], band), "noline", 40); b.location.y = .012; A(ch.head, b, .005)
    pm = hm("pl" + plume[1:], plume, shade=(.74, .62, .82)); N_ = 40; P_ = [V((-RX * .78 - .17 * math.sin(u * 1.75), .05 + .10 * u, z + .05 + .30 * math.sin(u * 1.9) - .13 * u * u)) for u in (i / N_ for i in range(N_ + 1))]; G = []
    for i, p in enumerate(P_):
        u = i / N_; d = (P_[min(i + 1, N_)] - P_[max(i - 1, 0)]); nx = V((-d.z, 0, d.x)).normalized(); w = .010 + .062 * math.sin(math.pi * min(1, u * .90 + .08)) ** .75; sr = 1 - .26 * ((u * 9) % 1)
        G.append([p + nx * w * sr * math.cos(a) + V((0, 1, 0)) * w * .26 * math.sin(a) for a in (math.tau * q / 12 for q in range(12))])
    grid_obj(ch.name + "_plu", G, pm, True, .008, ch.head); q = tubeobj(ch.name + "_plq", [p + V((0, -.020 * math.sin(math.pi * min(1, .1 + i / N_)), 0)) for i, p in enumerate(P_[:36])], .0045, INKT, 0, ch.head, 6); q.visible_shadow = False
def moust(ch, col="#4a2a1e", k=1.):
    """proud moustache with curled tips"""
    bv = _bvh(); m = hm("ms" + col[1:], col, gloss=.3); z0 = -RZ * .27
    for s in (-1, 1):
        G = []
        for i in range(17):
            u = i / 16; x = s * (.004 + .118 * k * u); z = z0 + (-.020 * math.sin(u * math.pi * .8) + .055 * max(0, u - .55) ** 1.1 * 2.0) * k; h = bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0]; y = (h.y if h else -.2) - .012; r = (.0235 * (1 - u) ** .55 * (.55 + 1.5 * min(u, .3)) + .0035) * k; G.append([V((x + r * .25 * math.cos(a) * s, y - r * .6 * math.sin(a), z + r * math.cos(a))) for a in (math.tau * j / 10 for j in range(10))])
        o = grid_obj(f"{ch.name}_mu{s}", G, m, True, .005, ch.head); o.visible_shadow = False
def gown(ch, col, trim, L=.115, R=.30, over=None):
    """wide court dress down to the shoes"""
    pr = [(.105, .74), (.150, .665), (.205, .60), (R * .86, .48), (R * .97, .34), (R * 1.03, L + .055), (R * 1.035, L + .048), (R * 1.05, L), (R * .92, L + .002), (.10, L + .06)]; o = lathe(ch.name + "_go", pr, [hm("go" + col[1:], col), hm("got" + trim[1:], trim), hm("goo" + (over or trim)[1:], over or trim)], "noline", 64, smooth=True); o.scale.y = .82; o.parent = ch.root
    for p in o.data.polygons: a = abs(math.atan2(p.center.x, -p.center.y)); p.material_index = 1 if p.center.z < L + .05 else 2 if a < .42 and p.center.z < .64 else 0
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .035 * math.cos(a * 12) * ss((.60 - v.co.z) / .3); v.co.x *= k; v.co.y *= k
    _hull(o, .012, taper=.2); return o
def sash(ch, col, z=-.075):
    q = lathe(ch.name + "_sa", [(.10, .028), (.140, .028), (.148, 0), (.140, -.030), (.10, -.030)], hm("sa" + col[1:], col), "noline", 36, smooth=True); q.scale.y = .86; q.location = (0, 0, z); q.parent = ch.torso; _hull(q, .006, taper=0)
def coat_tail(ch, col, trim, L=.30, R=.20):
    """skirt of a long coat"""
    pr = [(.118, .72), (.140, .65), (R * .86, .50), (R * .97, L + .05), (R, L + .044), (R * 1.03, L), (R * .9, L), (.09, L + .05)]; o = lathe(ch.name + "_ct", pr, [hm("ct" + col[1:], col), hm("ctt" + trim[1:], trim)], "noline", 48, smooth=True); o.scale.y = .88; o.parent = ch.root
    for p in o.data.polygons: a = abs(math.atan2(p.center.x, -p.center.y)); p.material_index = int(p.center.z < L + .047 or a < .11)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .03 * math.cos(a * 9) * ss((.62 - v.co.z) / .3); v.co.x *= k; v.co.y *= k
    _hull(o, .010, taper=.2); return o
def turban(ch, col="#fff4e0", cap="#d8323a", gem="#2fb8c8"):
    """wound cloth round a tall cap, with a jewel and a plume"""
    m = hm("tu" + col[1:], col, shade=(.76, .70, .86)); z = RZ * .58; c = lathe(ch.name + "_tc", [(RX * .80, z), (RX * .72, z + .13), (RX * .46, z + .235), (RX * .20, z + .285), (0, z + .295)], hm("tuc" + cap[1:], cap), "noline", 36, smooth=True); A(ch.head, c, .010)
    for i, (r, h, t, ro) in enumerate(((.92, .012, .050, (.10, .05, 0)), (.90, .058, .048, (-.06, -.16, 0)), (.83, .100, .044, (.08, .17, 0)), (.73, .140, .038, (-.05, -.10, 0)))): q = torus(f"{ch.name}_tr{i}", RX * r, t, (0, .008, z + h), ro, m, c="noline", seg=44, rs=12); A(ch.head, q, .0085)
    g = ell_(ch.name + "_tg", (.032, .018, .038), (0, -RX * .93 - .035, z + .085), hm("gem" + gem[1:], gem, gloss=.7), .006, ch.head, seg=18, rings=12); q = torus(ch.name + "_tgr", .040, .009, (0, -RX * .93 - .028, z + .085), (math.pi / 2, 0, 0), GOLDM, c="noline", seg=24); A(ch.head, q, .004)
    G = []
    for i in range(12): u = i / 11; w = .010 + .034 * math.sin(math.pi * min(1, u * .9 + .08)); p = V((0, -RX * .93 - .02 + .10 * u * u, z + .11 + .21 * u)); G.append([p + V((w * math.cos(a), w * .35 * math.sin(a), 0)) for a in (math.tau * j / 10 for j in range(10))])
    grid_obj(ch.name + "_tpl", G, hm("tupl", "#ffffff", shade=(.78, .76, .92)), True, .006, ch.head)
def bigwig(ch, col="#4a2a22", crown_=True):
    """the king's mountain of curls"""
    m = hm("wg" + col[1:], col, shade=(.52, .46, .66), gloss=.25); B_ = []
    for s in (-1, 1):
        for i, (x, y, z, r) in enumerate(((.085, .0, .215, .125), (.185, .02, .150, .105), (.232, .03, .055, .092), (.250, .03, -.045, .090), (.256, .02, -.150, .090), (.252, .00, -.255, .088), (.238, -.02, -.355, .080), (.150, .12, -.05, .15), (.150, .13, -.22, .14))): B_.append(((s * x, y + .02, z), (r, r * .95, r * .92), (0, 0, 0)))
    B_ += [((0, .02, .275), (.125, .12, .095), (0, 0, 0)), ((0, .14, .05), (.20, .13, .20), (0, 0, 0)), ((0, .15, -.18), (.18, .12, .18), (0, 0, 0))]; o = melt(ch.name + "_wg", B_, m, .020, 3, ch.head, .013)
    R_ = random.Random(4); im = T.flat("hh_curl" + col[1:], C._mix_hex(col, "#120818", .55))
    for s in (-1, 1):                              # painted-on curls
        for i, (x, z, r) in enumerate(((.085, .235, .050), (.195, .150, .045), (.245, .050, .040), (.262, -.050, .040), (.268, -.155, .040), (.262, -.262, .038))):
            P_ = [V((s * x + r * (1 - u * .75) * math.cos(u * 7.5) * s, 0, z + r * (1 - u * .75) * math.sin(u * 7.5))) for u in (j / 22 for j in range(23))]; dg = bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); Q = []
            for p in P_: h = o.ray_cast(V((p.x, -1, p.z)), V((0, 1, 0))); Q.append(V((p.x, (h[1].y if h[0] else -.05) - .003, p.z)))
            q = tubeobj(f"{ch.name}_cu{s}{i}", Q, .0055, im, 0, ch.head, 6); q.visible_shadow = False
    if crown_: crown(ch, .33)
def crown(ch, z, r=.105):
    e = _em(ch.name + "_cr"); e.parent = ch.head; e.location = (0, .0, z); n = 60; G = []
    top = lambda a: .058 + .070 * (1 - abs(((a / math.tau * 6) % 1) * 2 - 1)) ** 1.0
    for ri, zf in ((r, lambda a: 0), (r * 1.12, top), (r * 1.02, top), (r * .90, lambda a: 0)): G.append([V((ri * math.cos(a), ri * math.sin(a), zf(a))) for a in (math.tau * i / n for i in range(n))])
    bm = bmesh.new(); R_ = [[bm.verts.new(p) for p in g] for g in G]
    for k in range(4):
        for i in range(n): bm.faces.new((R_[k][i], R_[(k + 1) % 4][i], R_[(k + 1) % 4][(i + 1) % n], R_[k][(i + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(ch.name + "_crb", bm, GOLDM, "noline", smooth=False); A(e, o, .007)
    for i in range(6): a = math.tau * (i + .5) / 6; ell_(f"{ch.name}_crk{i}", (.017,) * 3, (r * 1.10 * math.cos(a), r * 1.10 * math.sin(a), .138), GOLDM, .005, e, seg=12, rings=8); q = ell_(f"{ch.name}_crg{i}", (.012,) * 3, (r * 1.05 * math.cos(a), r * 1.05 * math.sin(a), .032), hm("crg" + str(i % 2), ("#f0202e", "#2f8fe8")[i % 2], gloss=.6), .004, e, seg=12, rings=8)
    return e
def mantle(ch, col="#2f49c8", L=.10, spread=.30):
    """royal cloak: hangs from the shoulders behind the body, ermine edge"""
    G, H_ = [], []; N_ = 40
    for z, r in ((.93, .13), (.86, .185), (.70, .215), (.45, .25), (.25, .28), (L, spread)): G.append([V((r * math.sin(a) * (1 + .03 * math.cos(a * 11) * (z < .6)), -r * .80 * math.cos(a) + .02, z)) for a in (D2(80) + (math.tau - 2 * D2(80)) * i / N_ for i in range(N_ + 1))])
    o = grid_obj(ch.name + "_ma", G, hm("ma" + col[1:], col), ol=.010, par=ch.root, two=.016); W_ = hm("erm", "#fffaf0", shade=(.78, .76, .92))
    for k, i in ((0, 0), (1, N_)): tubeobj(f"{ch.name}_me{k}", [g[i] + V((0, -.012, 0)) for g in G], .026, W_, .007, ch.root, 10)
    tubeobj(ch.name + "_mh", G[-1], .028, W_, .007, ch.root, 10); q = lathe(ch.name + "_mc", [(.09, .03), (.165, .015), (.185, -.03), (.160, -.05), (.09, -.03)], W_, "noline", 40, smooth=True); q.scale.y = .86; q.location = (0, 0, .165); q.parent = ch.torso; _hull(q, .008, taper=0)
    for i in range(9): a = D2(-80 + 20 * i); q = ell_(f"{ch.name}_sp{i}", (.008, .006, .016), (.176 * math.sin(a), -.151 * math.cos(a) - .006, .148), INKT, 0, ch.torso, seg=10, rings=6)
def updo(ch, col, k=1.):
    """tall pinned-up court hair with a bow"""
    m = hm("up" + col[1:], col, shade=(.66, .58, .76), gloss=.2); o = melt(ch.name + "_up", [((0, .02, .20), (.19, .17, .11), (0, 0, 0)), ((0, .03, .31), (.145, .13, .12), (0, 0, 0)), ((0, .035, .41), (.095, .09, .085), (0, 0, 0)), ((-.205, .05, .05), (.055, .10, .13), (0, 0, 0)), ((.205, .05, .05), (.055, .10, .13), (0, 0, 0)), ((0, .14, .02), (.19, .11, .20), (0, 0, 0)), ((-.215, .02, -.10), (.045, .05, .07), (0, 0, 0)), ((.215, .02, -.10), (.045, .05, .07), (0, 0, 0))], m, .020, 4, ch.head, .012); return o
def horselock(ch): pass
# ================================================================ THE HORSE (nose to -y at yaw 0, hooves on z = 0)
def _mouth(kind):
    I, W_, D_, TN_ = (36, 23, 38, 255), (255, 253, 246, 255), (110, 36, 50, 255), (236, 110, 122, 255)
    def fn(d, S_):
        w, h = S_; X = lambda a: w * (a + 120) / 240; Y = lambda e: h * (45 - e) / 115
        for s in (-1, 1): d.ellipse((X(s * 24) - 34, Y(27) - 40, X(s * 24) + 34, Y(27) + 44), fill=(150, 84, 84, 255)); d.ellipse((X(s * 24) - 20, Y(27) - 24, X(s * 24) + 20, Y(27) + 34), fill=I)
        def band(top, bot, a0, n=60, fill=W_, lw=22):
            A_ = [-a0 + 2 * a0 * i / n for i in range(n + 1)]; U_ = [(X(a), Y(top(a / a0))) for a in A_]; L_ = [(X(a), Y(bot(a / a0))) for a in A_]; d.polygon(U_ + L_[::-1], fill=fill); return U_, L_
        def ink(P_, lw): d.line(P_, fill=I, width=lw, joint="curve"); [d.ellipse((p[0] - lw / 2, p[1] - lw / 2, p[0] + lw / 2, p[1] + lw / 2), fill=I) for p in (P_[0], P_[-1])]
        if kind in ("grin", "laugh"):
            a0 = 78; dp = 40 if kind == "grin" else 52; tp = lambda u: -22 + 26 * u * u; bt = lambda u: tp(u) - dp * (1 - u * u) ** .6; U_, L_ = band(tp, bt, a0, fill=W_ if kind == "grin" else D_)
            if kind == "laugh": m = lambda u: tp(u) - 17 * (1 - u * u) ** .5; band(tp, m, a0); ink([(X(a), Y(m(a / a0))) for a in range(-76, 77, 4)], 10); d.ellipse((X(-34), Y(-52), X(34), Y(-80)), fill=TN_)
            else: ink([(X(a), Y((tp(a / a0) + bt(a / a0)) / 2)) for a in range(-76, 77, 4)], 11)
            for a in range(-60, 61, 15): u = a / a0; ink([(X(a), Y(tp(u))), (X(a), Y(bt(u) if kind == "grin" else tp(u) - 17 * (1 - u * u) ** .5))], 9)
            ink(U_ + L_[::-1] + U_[:1], 24)
            for s in (-1, 1): ink([(X(s * 74), Y(12)), (X(s * 84), Y(4)), (X(s * 84), Y(-6))], 18)
        elif kind == "smile": ink([(X(a), Y(-30 + 26 * (a / 72) ** 2)) for a in range(-72, 73, 4)] and [(X(a), Y(-34 + 30 * (abs(a) / 96) ** 1.7)) for a in range(-96, 97, 4)], 24)
        elif kind == "sweat":
            a0 = 62; tp = lambda u: -18 - 5 * u * u + 3 * math.sin(u * 16); bt = lambda u: tp(u) - 27 * (1 - u ** 4) ** .5; U_, L_ = band(tp, bt, a0); ink([(X(a), Y((tp(a / a0) + bt(a / a0)) / 2)) for a in range(-58, 59, 3)], 11)
            for a in range(-45, 46, 15): u = a / a0; ink([(X(a), Y(tp(u))), (X(a), Y(bt(u)))], 9)
            ink(U_ + L_[::-1] + U_[:1], 24)
        elif kind == "ooh": d.ellipse((X(-22), Y(-14), X(22), Y(-56)), fill=I); d.ellipse((X(-14), Y(-22), X(14), Y(-50)), fill=D_)
    return rtex("hh_mouth_" + kind, (2400, 1150), fn)
MOUTHS = {}
class Horse:
    """expr(mouth, look, brow, lid); gallop / stand; head turns by yaw, nod (+ down), tilt"""
    def __init__(s, n="hs", col="#c8743a", mane="#5a2a22", sock="#fff2dc", tack=True, legs=True, saddle=True, body=True):
        B_, D_, MZ = hm("hc" + col[1:], col, shade=(.66, .50, .68)), hm("hm" + mane[1:], mane), hm("hz", "#ffe0b8", shade=(.82, .66, .72)); O = (0, 0, 0); s.n = n; s.r = _em(n); s.b = _em(n + "b"); s.b.parent = s.r; s.B, s.D = B_, D_
        s.b.location = (0, 0, .98); s.has = legs
        if body: melt(n + "bd", [((0, 0, 0), (.235, .46, .255), O), ((0, -.34, .03), (.215, .24, .26), O), ((0, .36, .03), (.235, .25, .26), O), ((0, -.52, .20), (.150, .18, .22), O), ((0, -.63, .37), (.125, .15, .20), O), ((0, -.70, .50), (.115, .12, .14), O)], B_, .028, 5, s.b, .014)
        s.h = _em(n + "h"); s.h.parent = s.b; s.h.location = (0, -.74, .56); s.hb = _em(n + "hb"); s.hb.parent = s.h
        melt(n + "hd", [((0, .0, .08), (.150, .150, .165), O), ((0, -.10, .04), (.138, .15, .14), O), ((0, -.19, -.02), (.122, .13, .12), O)], B_, .018, 4, s.hb, .013); s.mc, s.mr = V((0, -.275, -.075)), V((.152, .150, .130)); ell_(n + "mz", s.mr, s.mc, MZ, .012, s.hb, seg=36, rings=24)
        na, ne = 41, 21; G, uv = [], []; me = bpy.data.meshes.new(n + "mo"); vs = []; F_ = []
        for j in range(ne):
            for i in range(na): a = D2(-120 + 240 * i / (na - 1)); e = D2(-70 + 115 * j / (ne - 1)); vs.append(s.mc + V((s.mr.x * math.sin(a) * math.cos(e), -s.mr.y * math.cos(a) * math.cos(e), s.mr.z * math.sin(e))) * 1.0125); uv.append((i / (na - 1), j / (ne - 1)))
        for j in range(ne - 1):
            for i in range(na - 1): F_.append((j * na + i, j * na + i + 1, (j + 1) * na + i + 1, (j + 1) * na + i))
        me.from_pydata(vs, [], F_); L_ = me.uv_layers.new(name="UVMap"); [setattr(L_.data[lp.index], "uv", uv[lp.vertex_index]) for lp in me.loops]
        for k in ("grin", "laugh", "smile", "sweat", "ooh"): MOUTHS[k] = MOUTHS.get(k) or _mouth(k)
        s.mm = T.decal_mat(n + "_mouth", MOUTHS["smile"]); me.materials.append(s.mm); q = bpy.data.objects.new(n + "mo", me); T.link(q, "noline"); q.parent = s.hb; q.visible_shadow = False; s.cur = None
        s.ey, s.bw = [], []
        for x in (-1, 1):
            e = _em(f"{n}e{x}"); e.parent = s.hb; e.location = (x * .082, -.105, .185); e.rotation_euler = (0, 0, x * .32); w = T.ell(f"{n}ew{x}", (.074, .058, .096), (0, 0, 0), T.flat("hh_eyew", "#ffffff"), c="noline", seg=26, rings=16); w.parent = e; _hull(w, .0115, taper=0); w.visible_shadow = False
            p = _em(f"{n}ep{x}"); p.parent = e; q = T.ell(f"{n}eq{x}", (.033, .020, .045), (0, -.046, 0), INKT, c="noline", seg=18, rings=12); q.parent = p; q2 = T.ell(f"{n}er{x}", (.012, .010, .015), (-.010, -.064, .018), T.flat("hh_eyew", "#ffffff"), c="noline", seg=12, rings=8); q2.parent = p; s.ey.append((e, p, x))
            b = _em(f"{n}bw{x}"); b.parent = s.hb; b.location = (x * .088, -.140, .315); q = tubeobj(f"{n}bq{x}", [V((x * u * .070, 0, .020 * (1 - u * u))) for u in (-1, -.5, 0, .5, 1)], .0135, INKT, 0, b, 8); q.visible_shadow = False; s.bw.append((b, x))
            a = _em(f"{n}a{x}"); a.parent = s.hb; a.location = (x * .095, .055, .205); o = melt(f"{n}ar{x}", [((0, 0, .06), (.044, .030, .075), O), ((0, 0, .13), (.026, .020, .060), O)], B_, .012, 3, a, .010); i = ell_(f"{n}ai{x}", (.022, .012, .055), (0, -.022, .075), hm("ear", "#ffb0a0"), 0, a, seg=14, rings=10); setattr(s, "ear" + ("R" if x < 0 else "L"), a)
        melt(n + "fl", [((0, .0, .235), (.085, .10, .060), O), ((-.02, -.085, .235), (.055, .055, .070), O), ((.03, -.105, .200), (.036, .035, .060), O)], D_, .016, 3, s.hb, .010)
        if body: melt(n + "mk", [((0, -.575 + .062 * i, .665 - .085 * i - .012 * i * i), (.060, .085, .115), O) for i in range(6)] + [((0, -.62, .74), (.055, .09, .10), O)], D_, .022, 4, s.b, .011)
        s.t = _em(n + "t"); s.t.parent = s.b; s.t.location = (0, .585, .14)
        if body: melt(n + "tl", [((0, .05, .01), (.055, .08, .055), O), ((0, .14, -.07), (.065, .08, .10), O), ((0, .19, -.22), (.080, .085, .14), O), ((0, .20, -.38), (.065, .065, .13), O), ((0, .19, -.50), (.035, .035, .08), O)], D_, .022, 4, s.t, .011)
        s.tack(tack, saddle and body); s.L = []
        if legs:
            for i, (lx, ly) in enumerate(((.125, -.36), (-.125, -.36), (.135, .40), (-.135, .40))):
                u, d = [T.mesh_obj(f"{n}l{i}{k}", T.bm_cyl(1, 1, 16, r2=r2), B_, "noline") for k, r2 in (("u", .72), ("d", .86))]; ol = []
                for k, r2 in (("U", .72), ("D", .86)): bm = T.bm_cyl(1.20, 1, 16, r2=r2 + .20); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); q = T.mesh_obj(f"{n}l{i}{k}", bm, _ink_hull_mat(), "noline"); q.visible_shadow = False; ol.append(q)
                kn = ell_(f"{n}k{i}", (.058,) * 3, (0, 0, 0), B_, .011, seg=16, rings=12); f_ = _em(f"{n}f{i}"); lth(f"{n}fs{i}", [(0, .16), (.052, .16), (.064, .05), (.064, .04), (0, .04)], hm("sock", sock), (0, 0, 0), .010, f_, 22); lth(f"{n}ff{i}", [(0, .055), (.066, .055), (.086, 0), (0, 0)], hm("hoof", "#4a3040"), (0, 0, 0), .010, f_, 22)
                for q in (u, d, *ol, kn, f_): q.parent = s.r
                s.L.append((lx, ly, u, d, *ol, kn, f_))
        s.expr()
    def tack(s, on, saddle):
        n = s.n; LT = hm("lea", "#8a2f3a", gloss=.2)
        if on:
            for i, (r, y, z, a) in enumerate(((.158, -.165, -.015, .55), (.172, -.02, .06, 1.25))): t = torus(f"{n}st{i}", r, .0125, (0, y, z), (math.pi / 2 - .15 * (1 - i), 0, 0), LT, c="noline", seg=36, rs=8); t.scale = (.96, .92, 1); A(s.hb, t, .005)
            for x in (-1, 1): q = torus(f"{n}rg{x}", .026, .008, (x * .158, -.165, -.05), (0, math.pi / 2, 0), GOLDM, c="noline", seg=18); A(s.hb, q, .004)
        s.sd = _em(n + "sd"); s.sd.parent = s.b; s.stz = {}
        if not saddle: return
        G = []
        for i in range(13): y = lerp(-.26, .34, i / 12); G.append([V((.262 * math.sin(a), y, .285 * math.cos(a) - .012 + .02 * (abs(y - .04) > .28))) for a in (D2(-118 + 236 * j / 30) for j in range(31))])
        def rug(d, S_):
            w, h = S_; d.rectangle((0, 0, w, h), fill="#d8283c"); [d.rectangle((q, q, w - q, h - q), outline=c, width=v) for q, c, v in ((0, "#ffc62e", 34), (48, "#1f8fa8", 26), (90, "#ffe9b8", 10))]
            for i in range(7):
                for j in range(3): x, y = w * (.17 + .11 * i), h * (.30 + .20 * j); c = ("#ffc62e", "#38c0c8", "#ffe9b8")[(i + j) % 3]; d.polygon([(x - 38, y), (x, y - 38), (x + 38, y), (x, y + 38)], fill=c, outline="#5a1a34"); d.ellipse((x - 12, y - 12, x + 12, y + 12), fill="#5a1a34")
        m = T.toon("hh_rug", "#ffffff", tex=tex("hh_rug", (1000, 520), rug), shadow=SH); o = grid_obj(n + "rug", G, m, ol=0, par=s.sd, two=0); u = o.data.uv_layers.new(name="UVMap")
        for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = ((math.degrees(math.atan2(c.x, c.z + .012)) + 118) / 236, (c.y + .26) / .60)
        q = o.copy(); q.data = o.data.copy(); T.link(q, "noline"); bpy.data.objects.remove(q); e = [g[0] for g in G] + G[-1][1:] + [g[-1] for g in G[::-1]][1:] + G[0][::-1][1:-1]; tubeobj(n + "rge", e, .013, GOLDM, .006, s.sd, 8, closed=True)
        melt(n + "sa", [((0, .03, .275), (.150, .21, .045), O_), ((0, -.16, .325), (.090, .045, .070), O_), ((0, .22, .320), (.130, .050, .065), O_), ((.15, .02, .20), (.045, .15, .10), O_), ((-.15, .02, .20), (.045, .15, .10), O_)], hm("sadl", "#7a3f2a", gloss=.25), .020, 3, s.sd, .009)
        tr = torus(n + "gi", .262, .015, (0, -.02, -.005), (math.pi / 2, 0, 0), LT, c="noline", seg=40, rs=8); tr.scale = (.97, .95, 1); A(s.sd, tr, .005)
    def expr(s, mouth="smile", look=(0, 0), brow=0., lid=0., f=None):
        """look = (sideways to +x, up) -1..1; brow > 0 worried, < 0 cheeky; lid 0 open .. 1 shut"""
        if mouth != s.cur: s.mm.node_tree.nodes["face"].image = bpy.data.images.load(MOUTHS[mouth], check_existing=True); s.cur = mouth
        if f is not None and (f + 23) % 71 < 3: lid = max(lid, .9)
        for e, p, x in s.ey: e.scale = (1, 1, 1 - .88 * lid); p.location = (.034 * look[0], .012 * abs(look[0]), .040 * look[1])
        for b, x in s.bw: b.rotation_euler = (0, x * .42 * brow, 0); b.location = (x * .088, -.140, .312 + .020 * abs(brow) - .035 * lid)
    def head(s, yaw=0., nod=0., tilt=0., stretch=0.): s.h.rotation_euler = (nod, tilt, yaw); s.h.location = (0, -.74 - stretch, .56)
    def at(s, x, y, yaw=0., z=0.): s.r.location = (x, y, z); s.r.rotation_euler = (0, 0, D2(yaw)); return s
    def legs(s, tg):
        """tg = four hoof places in root space with (y, z) each, or None = standing"""
        Mb = Matrix.Translation(s.b.location) @ s.b.rotation_euler.to_matrix().to_4x4()
        for i, (lx, ly, u, d, U, D, kn, ft) in enumerate(s.L):
            y, z = (tg[i] if tg else (ly, 0)); hip = Mb @ V((lx, ly, -.10)); t = V((lx, y, z + .10)); k, t = C.Char.ik(hip, t, .40, .41, hip + V((0, (-.9 if i < 2 else .9), -.3)))
            for o in (u, U): T.stick(o, hip, k, .078)
            for o in (d, D): T.stick(o, k, t, .054)
            kn.location = k; ft.location = t - V((0, 0, .10)); ft.rotation_euler = (min(1.1, z * 3.2) * (1 if i < 2 else 1), 0, 0)
    def gallop(s, f, d, m=1., cyc=1.75):
        """d = way run; hooves stay planted while they touch the ground"""
        ph = d / cyc; w = ph * math.tau; s.b.location = (0, 0, 1.0 + .055 * math.sin(w + .6) * m); s.b.rotation_euler = (.075 * math.sin(w) * m, 0, 0); tg = []
        for i, o in enumerate((.0, .10, .52, .64)):
            p = (ph + o) % 1; ly = s.L[i][1] if s.L else 0; q = .36; R_ = q * cyc
            if p < q: y, z = -R_ / 2 + p * cyc, 0
            else: u = (p - q) / (1 - q); y = R_ / 2 - R_ * ss(u) ; z = .30 * math.sin(math.pi * u) ** .9
            tg.append((ly + y * m, z * m))
        s.legs(tg); s.t.rotation_euler = (.75 * m + .16 * math.sin(w + 1), .12 * math.sin(f * .3), 0); return w
    def stand(s, f, paw=0.): s.b.location = (0, 0, .985 + .006 * math.sin(f * .09)); s.b.rotation_euler = (0, 0, 0); s.legs([(ly, .12 * paw if i == 0 else 0) for i, (_, ly, *q) in enumerate(s.L)]) if s.L else None; s.t.rotation_euler = (.10 * math.sin(f * .16), .22 * math.sin(f * .11), 0)
    def seat(s): return s.b.matrix_world @ V((0, .03, .33))
O_ = (0, 0, 0)
# ================================================================ cast (same clothes in every scene)
BEIGE = hm("beige", "#ffb84a", shade=(.70, .52, .62), gloss=.35); TEALS = hm("teals", "#22b0a0", gloss=.35); PURPS = hm("purps", "#9a4fe0", gloss=.35); GREENS = hm("greens", "#1f9a5a", shade=(.52, .56, .70), gloss=.35); HEELW = hm("heelw", "#c8703a"); CREMS = hm("crems", "#fff0d8", shade=(.78, .70, .84), gloss=.3)
def _gent(name, seed, shirt, br, hat, band, plume, shoe, mo, shoes=True):
    a = Act(Char(name, shirt=shirt, hair="#4a2a1e", hair_style="none"), seed); bighat(a.ch, hat, band, plume); moust(a.ch, mo); ruff(a.ch); breeches(a.ch, br); buttons(a.ch); return fit(a, shoe, HEELW, orn="rose") if shoes else a
def count(name="co", seed=4, shoes=True): return _gent(name, seed, "#1fa8a0", "#ffb52e", "#5a2f9a", "#ffc62e", "#ff5f8a", REDS if False else BEIGE, "#4a2418", shoes)     # our hero: teal doublet, yellow breeches, violet hat with a pink feather
def gent2(name="g2", seed=9, shoes=True): return _gent(name, seed, "#d8303f", "#7a2f9a", "#2f6fd0", "#fff0c8", "#ffd23f", TEALS, "#c8702a", shoes)
def gent3(name="g3", seed=15, shoes=True): return _gent(name, seed, "#6a48d0", "#f07a2a", "#2a9a58", "#ffc62e", "#ffffff", PURPS, "#2b1a24", shoes)
def rider(name="ri", seed=6, coat="#2456c8", trim="#ffc62e", sa="#e8483a", cap="#d8323a", gem="#2fb8c8", shoe=None, ns=22):
    """Persian horseman: long coat with a gold edge, sash, turban, green heeled riding shoes"""
    a = Act(Char(name, shirt=coat, hair="#2b1a1e", hair_style="none", moustache=True), seed); turban(a.ch, "#fff4e0", cap, gem); coat_tail(a.ch, coat, trim); sash(a.ch, sa); buttons(a.ch, n=2); return fit(a, shoe or GREENS, HEELW, trim=GOLDM, ns=ns, na=ns)
def king(name="kg", seed=3):
    a = Act(Char(name, shirt="#fff0d0", hair="#4a2a22", hair_style="none"), seed); bigwig(a.ch); mantle(a.ch); breeches(a.ch, "#ffc62e", .95); a.ch_ = None
    cr = lathe(name + "_cv", [(0, 0), (.034, 0), (.070, -.11), (.060, -.125), (0, -.12)], hm("ruff", "#ffffff", shade=(.74, .74, .92)), "noline", 24); cr.scale.y = .5; cr.location = (0, -.110, .150); cr.parent = a.ch.torso; _hull(cr, .005, taper=0); return fit(a, CREMS, REDS, L=.30, H=.40, orn="bow")
def guard(name="gd", seed=8): a = Act(Char(name, shirt="#2f62d8", hair="#5a3526", hair_style="none", moustache=True), seed); bighat(a.ch, "#24388a", "#ffc62e", "#ffffff"); coat_tail(a.ch, "#2f62d8", "#ffc62e", .40, .185); sash(a.ch, "#fff0d8"); buttons(a.ch); return a
def lady(i, name):
    c, t, h = (("#ff6f9a", "#fff0d8", "#e8b04a"), ("#3f9be8", "#ffe08a", "#8a4a2a"), ("#8ed04a", "#fff6e0", "#c8502a"))[i % 3]; a = Act(Char(name, shirt=c, hair=h, hair_style="none"), 5 + 6 * i); updo(a.ch, h); gown(a.ch, c, t); q = ell_(name + "_bow", (.034, .02, .028), (0, -.112, .10), hm("got" + t[1:], t), .005, a.ch.torso); return fit(a, (REDS, PURPS, BEIGE)[i % 3], kind="pump", H=.42, L=.27)
def servant(name="sv", k=0): a = Act(Char(name, shirt=("#ff8a3a", "#4a9ae8")[k], hair=("#8a4a26", "#2b2430")[k]), 7 + 5 * k); buttons(a.ch); sash(a.ch, "#fff0d8"); return a
def bride_guest(name="wg", seed=11):
    a = Act(Char(name, shirt="#a86af0", hair="#c8502a"), seed); bun(a.ch, "#c8502a"); dress(a.ch, "#a86af0", "#ffe08a", L=.27); return a
def drops(n=6, name="dr"):
    out = []
    for i in range(n): o = lathe(f"{name}{i}", [(0, -.030), (.018, -.024), (.024, -.008), (.018, .010), (.006, .034), (0, .046)], T.flat("hh_drop", "#7fd0ff"), "noline", 14, smooth=True); _hull(o, .006, taper=0); o.visible_shadow = False; out.append(o)
    return out
def facep(a, p, m=1.): y, n = look_at(a, p); return dict(head_yaw=clamp(y, -.8, .8) * m, head_nod=clamp(n, -.4, .4) * m)
def hop(f, f0, h=.12, n=12): u = (f - f0) / n; return 4 * h * u * (1 - u) if 0 < u < 1 else 0
def mixp(*ks): return lambda f: key(f, *ks)
class Pool:
    """n copies of one built thing, thrown or falling"""
    def __init__(s, o): s.o = o
def dup(root, name):
    """linked copy of a whole little tree"""
    M_ = {}
    for o in [root, *root.children_recursive]: q = o.copy(); q.name = name + "_" + o.name; [c.objects.link(q) for c in o.users_collection]; M_[o] = q
    for o, q in M_.items():
        if o.parent in M_: q.parent = M_[o.parent]; q.matrix_parent_inverse = o.matrix_parent_inverse
    M_[root].parent = None; return M_[root]
def nl(o, ol=.010, taper=0):
    """take an object out of the line pass: it gets its own steady shell outline instead"""
    [c.objects.unlink(o) for c in list(o.users_collection)]; T.link(o, "noline"); _hull(o, ol, taper=taper) if ol else None; return o
def scaled(a, k): a.ch.scale = k; a.ch.root.scale = (k,) * 3; return a
def curtain(name, x0, x1, y, z0, z1, n, mat, amp=.06, hem=None, ol=.010, yaw=0.):
    """hanging cloth in folds, gathered a little at the top, its own outline and painted fold lines"""
    nx = n * 12; zs = [0, .05, .10, .4, .7, 1]; G = [[V((lerp(x0, x1, i / nx), y + amp * math.sin(i / 12 * math.tau) * (1.1 - .3 * v), lerp(z0, z1, v))) for i in range(nx + 1)] for v in zs]; o = grid_obj(name, G, [mat, hem or GOLDM], ol=ol)
    for p in o.data.polygons: p.material_index = int(p.index // nx == 1 and hem is not False)
    for k in range(n): x = lerp(x0, x1, (k + .5) / n); q = tubeobj(f"{name}f{k}", [V((x, y + (amp * math.sin(((k + .5) * 12) / 12 * math.tau)) * (1.1 - .3 * v) - .004, lerp(z0 + .02, z1, v))) for v in (0, .3, .6, .95)], .006, INKT, 0); q.visible_shadow = False
    return o

# ================================================================ ropes that move, riding
class Cord:
    """round cord with a steady outline, given new points every frame"""
    def __init__(s, name, n, r, mat, ol=.005, m=8):
        s.n, s.m, s.r, s.ol, s.o = n, m, r, ol, []; F = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)] + [tuple(range(m))[::-1], tuple((n - 1) * m + j for j in range(m))]
        for nm, ff, mm in ((name, F, mat), (name + "_ol", [q[::-1] for q in F], _ink_hull_mat())): me = bpy.data.meshes.new(nm); me.from_pydata([(0, 0, 0)] * (n * m), [], ff); me.materials.append(mm); me.shade_smooth(); o = bpy.data.objects.new(nm, me); T.link(o, "noline"); s.o.append(o)
        s.o[1].visible_shadow = False
    def set(s, P_):
        P_ = [V(p) for p in P_]; n = len(P_); L = [0.]
        for a, b in zip(P_, P_[1:]): L.append(L[-1] + (b - a).length)
        x = np.linspace(0, L[-1], s.n); P_ = np.stack([np.interp(x, L, [p[i] for p in P_]) for i in range(3)], 1); D = np.gradient(P_, axis=0); D /= np.maximum(np.linalg.norm(D, axis=1, keepdims=True), 1e-9); up = np.array(V(D[0]).orthogonal().normalized()); U = []
        for d in D: up = up - d * up.dot(d); up = up / max(np.linalg.norm(up), 1e-9); U.append(up)
        U = np.array(U); Q = np.cross(D, U); a = math.tau * np.arange(s.m) / s.m
        for o, r in zip(s.o, (s.r, s.r + s.ol)): e = np.zeros(s.n); e[0], e[-1] = -(r - s.r), r - s.r; co = (P_ + D * e[:, None])[:, None] + (U[:, None] * np.cos(a)[None, :, None] + Q[:, None] * np.sin(a)[None, :, None]) * r; o.data.vertices.foreach_set("co", co.astype("f4").ravel()); o.data.update()
def sagline(a, b, s, n=14): a, b = V(a), V(b); return [a.lerp(b, i / n) - V((0, 0, 4 * s * (i / n) * (1 - i / n))) for i in range(n + 1)]
class Ride:
    """rider + horse: saddle straps, stirrups, reins. pose() after the horse has been posed"""
    def __init__(s, a, h, n="rd"):
        s.a, s.h = a, h; s.st, s.sp, s.rn = {}, {}, []; m = hm("lea", "#8a2f3a", gloss=.2); s.ct = bpy.data.objects.get(a.ch.name + "_ct")
        for k, x in (("L", 1), ("R", -1)):
            e = _em(n + "si" + k); w, h_ = .060, .125; P_ = [V((-w, 0, 0)), V((0, 0, -.004)), V((w, 0, 0)), V((w * 1.08, 0, .035)), V((w * .86, 0, .080)), V((w * .45, 0, .112)), V((0, 0, h_)), V((-w * .45, 0, .112)), V((-w * .86, 0, .080)), V((-w * 1.08, 0, .035))]
            Q_ = []
            for i in range(len(P_)): p0, p1, p2, p3 = P_[i - 1], P_[i], P_[(i + 1) % 10], P_[(i + 2) % 10]; Q_ += [.5 * ((2 * p1) + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3) for t in (0, .25, .5, .75)] if i not in (0, 1) else [p1]
            tubeobj(n + "sa" + k, Q_, .0095, GOLDM, .0055, e, 10, closed=True); hb(n + "tr" + k, .118, .040, .012, (0, 0, .001), GOLDM, .004, .0055, e); s.st[k] = e; s.sp[k] = Cord(n + "sp" + k, 8, .012, m, .0055)
        s.rn = [Cord(f"{n}rn{i}", 14, .009, m, .0045) for i in range(2)]
    def pose(s, f, up=0., lean=0., tilt=0., yaw=0., slide=0., dy=0., arms=True, sw=0., **k):
        """up 0 sits .. 1 stands in the stirrups; slide = the camera-side (R) foot pulled back out of the stirrup, m; tilt = whole body leans to the camera side"""
        a, h = s.a, s.h; bpy.context.view_layer.update(); M = h.b.matrix_world; k_ = a.ch.scale; hs = h.r.scale.x; Y0 = M.to_euler().z; zf = -.045; F_ = {}
        for q, x in (("L", 1), ("R", -1)): F_[q] = V((x * (.350 + .03 * abs(tilt)), -.03, zf + .02 * (1 - up)))                                     # tread, in the horse's body
        yw = Y0 + yaw; hipz = zf + a.lift * k_ / hs + (.402 + .205 * up) * k_ / hs; rz = hipz - .602 * k_ / hs; p = M @ V((0, .05 - .02 * up + dy, rz)); a.at(p.x, p.y, math.degrees(yw), p.z - a.lift * k_)
        if s.ct: q = lerp(.42, .72, up); s.ct.scale = (1.28 - .22 * up, .88 * (1.30 - .25 * up), q); s.ct.location.z = .72 * (1 - q)
        if arms: k.setdefault("armL", (.10, -.26, .66 - .05 * up)); k.setdefault("armR", (-.10, -.26, .66 - .05 * up))
        a.pose(f, lean=lean, **k); R_ = a.ch.root
        if tilt: c = M @ F_["R"]; ax = M.to_3x3() @ V((0, 1, 0)); Rt = Matrix.Rotation(tilt, 4, ax.normalized()); R0 = Matrix.LocRotScale(R_.location, R_.rotation_euler, R_.scale); N_ = Matrix.Translation(c) @ Rt @ Matrix.Translation(-c) @ R0; R_.location, R_.rotation_euler = N_.translation, N_.to_euler()
        W_ = Matrix.LocRotScale(R_.location, R_.rotation_euler, R_.scale); I_ = W_.inverted(); ch = a.ch; Mt = ch.torso.matrix_basis
        for q, x in (("L", 1), ("R", -1)):
            sh = a.shoes[q]; fd = V((0, 1, 0)) * (slide if q == "R" else 0); tread = F_[q]; an = Euler((sw if q == "R" else 0, 0, 0)).to_matrix()
            # the arch of the sole lies on the tread just in front of the heel
            sL = .27 * k_ / hs; ank = tread + fd + V((0, (SPOT_ - .655) * sL, .008 + a.lift * k_ / hs - (sh.zs(.655)) * sL + .0)); w = M @ ank; t = I_ @ w; hip = Mt @ V((.055 * x, 0, -.17)); kn, t2 = C.Char.ik(hip, t + V((0, 0, .022)), .30, .30, hip + V((x * .9, -.55, .1))); T.stick(ch.seg["thigh" + q], hip, kn, .0135 if False else ch.seg["thigh" + q].scale.x); T.stick(ch.seg["shin" + q], kn, t2, ch.seg["shin" + q].scale.x); ch.joint["knee" + q].location = kn; ch.foot[q].location = t2 - V((0, 0, .022)); ch.foot[q].rotation_euler = (I_.to_3x3() @ M.to_3x3()).to_euler()
            e = s.st[q]; tw = M @ (tread + V((0, 0, -.006))); e.location = tw; e.rotation_euler = M.to_euler(); e.scale = (hs * 1.12,) * 3; top = M @ V((x * .222, -.03, .225)); s.sp[q].set(sagline(top, M @ (tread + V((0, 0, .128 * 1.12))), 0))
        kn = M @ V((0, -.50, .47)); Mh = h.b.matrix_world @ Matrix.LocRotScale(h.h.location, h.h.rotation_euler, h.h.scale)
        for i, x in enumerate((-1, 1)): A_ = Mh @ V((x * .168, -.150, -.05)); mid = M @ V((x * .215, -.62, .34)); L_ = [A_.lerp(mid, u / 8) - V((0, 0, .10 * u / 8 * (1 - u / 8))) for u in range(9)] + [mid.lerp(M @ V((x * .13, -.36, .40)), u / 6) for u in range(1, 7)] + [(M @ V((x * .13, -.36, .40))).lerp(M @ V((0, -.33, .385)), 1.)]; s.rn[i].set(L_)
        bpy.context.view_layer.update()
def cypress(n, loc, h=2.6, col="#2f8a5a"):
    e = _em(n); e.location = loc; m = hm("cy" + col[1:], col, shade=(.50, .56, .76)); lth(n + "a", [(0, .28), (.20, .32), (.30, .62), (.27, 1.15), (.17, 1.85), (.05, 2.42), (0, 2.6)], m, (0, 0, 0), .014, e, 22); lth(n + "b", [(0, 0), (.055, 0), (.055, .4), (0, .4)], hm("trk", "#8a5236"), (0, 0, 0), .010, e, 12); e.scale = (h / 2.6,) * 3; return e
def palm(n, loc, h=2.6, seed=1):
    e = _em(n); e.location = loc; r = random.Random(seed); b = r.uniform(-.3, .3); P_ = [V((b * (i / 8) ** 2, 0, h * i / 8)) for i in range(9)]; tubeobj(n + "t", P_, .075, hm("palmt", "#b87a42"), .012, e, 10); m = hm("palml", "#3fae5a", shade=(.50, .60, .74))
    for i in range(9):
        a = i * math.tau / 9 + r.random() * .3; L = r.uniform(.85, 1.1); G = []
        for j in range(9): u = j / 8; w = .13 * math.sin(math.pi * min(1, u * .88 + .1)); c = V((b, 0, h)) + V((math.cos(a), math.sin(a), 0)) * L * u + V((0, 0, .36 * math.sin(u * 2.6) - .55 * u * u)); sd = V((-math.sin(a), math.cos(a), 0)); G.append([c - sd * w - V((0, 0, .05 * w / .13)), c + V((0, 0, .02)), c + sd * w - V((0, 0, .05 * w / .13)), c - V((0, 0, .025))])
        grid_obj(f"{n}l{i}", G, m, True, .010, e)
    return e
def cloud(n, loc, k=1.):
    o = blob(n, [((-.62, 0, -.02), (.50, .18, .30), O_), ((0, 0, .12), (.62, .2, .46), O_), ((.62, 0, -.02), (.52, .18, .32), O_), ((.05, 0, -.14), (.95, .16, .20), O_)], T.toon("hh_cloud", "#ffffff", shadow=(.84, .86, .98), ao=False), 0, None); o.location = loc; o.scale = (k,) * 3; o.visible_shadow = False; return o
def strip(name, y, xs, hf, mat, ol=.03, d=2.5, tile=8., z0=-.3):
    """a long rolling hill: front slope rising to the height hf(x), painted by its own coordinates"""
    vs = [0, .12, .28, .45, .62, .78, .90, 1.]; G = [[V((x, y + d * v, z0 + (hf(x) - z0) * math.sin(v * math.pi / 2))) for x in xs] for v in vs] + [[V((x, y + d * 1.6, z0 + (hf(x) - z0) * .6)) for x in xs]]; o = grid_obj(name, G, mat, ol=ol); u = o.data.uv_layers.new(name="UVMap") if not o.data.uv_layers else o.data.uv_layers[0]
    for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = (c.x / tile, (c.z - z0) / 3.)
    return o
def padlock(n="lock"):
    e = _em(n); hb(n + "a", .22, .08, .18, (0, 0, 0), GOLDM, .03, .009, e); s = _em(n + "s"); s.parent = e; tubeobj(n + "b", [V((.068 * math.cos(a), 0, .09 + .06 * (1 if 0 < i < 12 else 0) + .068 * math.sin(a) - (.02 if i in (0, 12) else 0))) for i, a in ((i, math.pi * i / 12) for i in range(13))], .019, hm("steel", "#c8d4ee", gloss=.6), .009, s, 10); q = ell_(n + "k", (.026, .012, .026), (0, -.040, .018), INKT, 0, e, seg=16, rings=10); hb(n + "k2", .020, .012, .055, (0, -.042, -.022), INKT, .004, 0, e); e.children_recursive and [setattr(o, "visible_shadow", False) for o in e.children_recursive]; return e, s

# ================================================================ old town houses
def facade(d, S, col, tim, fl, nw, dcol, sd=0, date=None):
    """painted house front, 240 px a metre"""
    w, h = S; q = 240; r = random.Random(sd); d.rectangle((0, 0, w, h), fill=col); d.rectangle((0, h - .42 * q, w, h), fill="#a89aa8")
    for i in range(int(w / 90) + 1): d.rectangle((i * 90 + 4, h - .40 * q, i * 90 + 82, h - .22 * q), outline="#8a7c90", width=6); d.rectangle((i * 90 - 40, h - .20 * q, i * 90 + 38, h - 4), outline="#8a7c90", width=6)
    fh = 1.25 * q; z0 = h - 1.62 * q
    if tim:
        for k in range(fl + 2): y = z0 - k * fh + 10; d.rectangle((0, y, w, y + 34), fill=tim)
        n = nw + 1
        for k in range(fl + 2):
            y1 = z0 - k * fh + 10; y0 = y1 - fh + 34
            for i in range(n + 1): x = min(w - 26, i * w / n - (0 if i == 0 else 13)); d.rectangle((x, y0, x + 26, y1), fill=tim)
            for i in range(n):
                if (i + k) % 2: x0, x1 = i * w / n + 20, (i + 1) * w / n - 20; d.line((x0, y1, x1, y0 + 34), fill=tim, width=22)
    for k in range(fl):
        for i in range(nw):
            cx = (i + .5) * w / nw; cy = z0 - k * fh - .50 * fh; a, b = .27 * q, .38 * q; d.rectangle((cx - a - 16, cy - b - 16, cx + a + 16, cy + b + 16), fill="#fff4dc"); d.rectangle((cx - a, cy - b, cx + a, cy + b), fill="#3f8fd0" if r.random() < .6 else "#ffd66a"); d.polygon([(cx - a, cy + b * .2), (cx - a, cy - b), (cx + a * .3, cy - b)], fill="#a8dcf6" if r.random() < 2 else 0)
            for u in (-.33, .33): d.line((cx + a * u, cy - b, cx + a * u, cy + b), fill="#5a3a3a", width=9)
            for v in (-.5, 0, .5): d.line((cx - a, cy + b * v, cx + a, cy + b * v), fill="#5a3a3a", width=9)
            d.rectangle((cx - a, cy - b, cx + a, cy + b), outline="#4a2c38", width=12)
            for s in (-1, 1): x = cx + s * (a + 52); d.rectangle((x - 34, cy - b - 8, x + 34, cy + b + 8), fill=dcol, outline="#4a2c38", width=8); [d.line((x - 24, cy - b + 22 + j * 30, x + 24, cy - b + 22 + j * 30), fill="#4a2c38", width=5) for j in range(int(2 * b / 30))]
    dx = w * (.28 if sd % 2 else .70); a = .36 * q; d.rounded_rectangle((dx - a - 18, h - 1.50 * q, dx + a + 18, h), 60, fill="#fff0d0"); d.rounded_rectangle((dx - a, h - 1.42 * q, dx + a, h + 60), 50, fill=dcol, outline="#4a2c38", width=12); [d.line((dx + a * u, h - 1.36 * q, dx + a * u, h), fill="#4a2c38", width=7) for u in (-.4, 0, .4)]; d.ellipse((dx + a * .62 - 12, h - .72 * q, dx + a * .62 + 12, h - .72 * q + 24), fill="#ffd23f", outline="#4a2c38", width=4)
    wx = w - dx; a = .42 * q; d.rectangle((wx - a - 16, h - 1.36 * q, wx + a + 16, h - .52 * q), fill="#fff4dc"); d.rectangle((wx - a, h - 1.30 * q, wx + a, h - .58 * q), fill="#ffdf8a", outline="#4a2c38", width=12); [d.line((wx + a * u, h - 1.30 * q, wx + a * u, h - .58 * q), fill="#5a3a3a", width=9) for u in (-.4, 0, .4)]; d.line((wx - a, h - .95 * q, wx + a, h - .95 * q), fill="#5a3a3a", width=9)
    if date:
        from PIL import ImageFont; f_ = ImageFont.truetype(os.path.join(_HH, "../barberpole/assets/Nunito-Black.ttf"), 130); cy = z0 - fl * fh - .30 * fh; d.rounded_rectangle((w / 2 - 210, cy - 95, w / 2 + 210, cy + 95), 30, fill="#fff4dc", outline="#4a2c38", width=14); d.text((w / 2, cy), date, font=f_, fill="#4a2c38", anchor="mm")
def oldhouse(n, x, y, w, fl, col, tim, roof, dcol, nw=2, sd=0, date=None, dep=2.2, awn=None, gable=None):
    """tall narrow house with a gable toward -y"""
    hz = 1.62 + 1.25 * fl + .05; gh = gable or w * .62; H_ = hz + gh; P_ = tex(f"hh_fc_{n}", (int(w * 240), int(H_ * 240)), lambda d, S: facade(d, S, col, tim, fl, nw, dcol, sd, date)); bm = bmesh.new(); pr = [(-w / 2, 0), (w / 2, 0), (w / 2, hz), (0, H_), (-w / 2, hz)]
    R_ = [[bm.verts.new((x + a, q, b)) for a, b in pr] for q in (y, y + dep)]; bm.faces.new(R_[0]); bm.faces.new(R_[1])
    for i in range(5): bm.faces.new((R_[0][i], R_[0][(i + 1) % 5], R_[1][(i + 1) % 5], R_[1][i])).material_index = 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, [ht_("fc" + n, P_), hm("hw" + col[1:], col)], "noline", smooth=False); u = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = ((c.x - x) / w + .5, c.z / H_)
    _hull(o, .034, taper=0); L = math.hypot(w / 2, gh); a = math.atan2(gh, w / 2); m = hm("rf" + roof[1:], roof, shade=(.60, .50, .72))
    for s in (-1, 1): ov = .22; hb(f"{n}rf{s}", L + ov, dep + .5, .13, (x + s * (w / 4 + ov / 2 * math.cos(a)), y + dep / 2 - .05, hz + gh / 2 - ov / 2 * math.sin(a) + .075), m, .03, .016, None, (0, s * a, 0))
    hb(n + "ch", .34, .34, .95, (x + w * .26, y + dep * .5, hz + gh * .5 + .45), hm("chim", "#c8644a"), .03, .014)
    for i in range(nw): cx = x - w / 2 + (i + .5) * w / nw; hb(f"{n}fb{i}", .62, .20, .15, (cx, y - .10, 1.62 + 1.25 * .5 - .42), hm("fbx", "#a8583a"), .02, .010); blob(f"{n}fl{i}", [((-.22 + .11 * j, 0, .02 * (j % 2)), (.085, .08, .085), O_) for j in range(5)], hm("fl" + str((i + sd) % 3), ("#ff5f8a", "#ffd23f", "#ff8a3a")[(i + sd) % 3]), .009, None).location = (cx, y - .11, 1.62 + 1.25 * .5 - .29)
    if awn: wx = x + (w / 2 - w * (.28 if sd % 2 else .70)); awning(n + "aw", wx, y, 1.46, 1.15, awn)
def awning(n, x, y, z, w, col):
    G = [[V((x - w / 2 + w * i / 24, y - .62 * v, z - .26 * v - (.07 * (1 + math.cos(i / 24 * math.tau * 4)) if v > 1 else 0) - (.10 if v > 1 else 0))) for i in range(25)] for v in (0, .5, 1, 1.001)]; o = grid_obj(n, G, [hm("aw" + col[1:], col), hm("awh", "#fff4e0")], ol=.010, two=.02)
    for p in o.data.polygons: p.material_index = int((p.center.x - x + w / 2) / w * 8) % 2
def cobble(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#b9a6b4"); n = 14; r = random.Random(4); q = w / n
    for j in range(n):
        for i in range(-1, n + 1):
            k = (i % n) * 31 + j; rr = random.Random(k); x, y = (i + .5 * (j % 2)) * q, j * q; c = rr.choice(("#d6c2c4", "#cdb8c0", "#dccac6", "#c6b2be", "#d2bfca")); d.rounded_rectangle((x + 6, y + 6, x + q - 5, y + q - 5), 30, fill=c); d.arc((x + 16, y + 14, x + q - 16, y + q - 16), 185, 265, fill="#eee0dc", width=6)
def fountain(x, y):
    m = hm("stone", "#e6d8dc", shade=(.70, .66, .84)); lth("fo1", [(0, 0), (1.05, 0), (1.05, .10), (.95, .14), (.95, .46), (1.04, .50), (1.04, .58), (.84, .58), (.84, .40), (0, .40)], m, (x, y, 0), .016, None, 48); lth("fo2", [(0, .38), (.86, .38), (.86, .47), (0, .47)], hm("water", "#5fc0f0", gloss=.5), (x, y, 0), 0, None, 40); lth("fo3", [(0, .4), (.20, .4), (.13, .7), (.13, 1.15), (.50, 1.35), (.54, 1.44), (.44, 1.44), (.1, 1.36), (.09, 1.75), (.16, 1.80), (0, 2.0)], m, (x, y, 0), .014, None, 40)
    for i in range(6): a = i * math.tau / 6 + .2; o = tubeobj(f"fw{i}", [V((x + math.cos(a) * (.46 + .26 * u), y + math.sin(a) * (.46 + .26 * u), 1.42 + .22 * u - 1.18 * u * u)) for u in (j / 8 for j in range(9))], .022, T.flat("hh_wat", "#b8e8ff"), .006)
def sockfoot(ch, k, c0="#fff0d8", c1="#ff5f6f"):
    ft = ch.foot[k]; e = _em(ch.name + "_sk" + k); e.parent = ft; o = melt(ch.name + "_so" + k, [((0, 0, .055), (.036, .038, .060), O_), ((0, -.045, .006), (.037, .072, .034), O_)], hm("sk" + c0[1:], c0), .008, 2, e, .007); o.data.materials.append(hm("sk" + c1[1:], c1))
    for p in o.data.polygons: c = p.center; p.material_index = int(c.y < -.085 or int((c.z + 1) / .026) % 2 == 0 and c.z > .02 or (c.y > .012 and c.z < .02))
    return e
