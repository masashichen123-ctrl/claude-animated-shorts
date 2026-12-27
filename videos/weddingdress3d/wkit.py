# Wedding dress Short in the Blender look: moving cloth (gowns, veils, curtains, whirls, paper), lace, crowns of flowers, the cast. Import after setting BLIGHT (hall | village | shop | court | press | gallery).
import os, sys, importlib.util as _iu
_WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_WH, "..", "barber3d"))
if len(sys.argv) > 2: os.environ['BSCALE'] = sys.argv[3] if len(sys.argv) > 3 else '1.0'
import look as _LK4
_LK4.PRESETS["hall"] = dict(top="#3a9ae8", mid="#9adcfa", hor="#fff0d0", gnd="#6aa04a", sun=(.48, .74, -.62), col="#fff0d8", tint=(1.05, 1., .93), k=1.)
_LK4.PRESETS["village"] = dict(top="#2f86e0", mid="#8fd0f8", hor="#fff2d0", gnd="#7aa84a", sun=(-.50, .72, -.60), col="#fff0cc", tint=(1.06, 1., .88), k=1.)
_LK4.PRESETS["shop"] = dict(top="#3a2a5a", mid="#5a3f7a", hor="#7a5a8a", gnd="#3a2a40", sun=(.52, .72, -.62), col="#ffe8c8", tint=(1.07, .98, .88), k=1.)
_LK4.PRESETS["court"] = dict(top="#2a2a5a", mid="#3a3a7a", hor="#5a5090", gnd="#3a3050", sun=(-.46, .74, -.64), col="#fff0d8", tint=(1.05, 1., .93), k=1.)
_LK4.PRESETS["press"] = dict(top="#4a4ab8", mid="#f08a9a", hor="#ffd49a", gnd="#8a6a80", sun=(.56, .70, -.54), col="#ffe2b8", tint=(1.09, .98, .86), k=1.)
_LK4.PRESETS["gallery"] = dict(top="#1f3a3a", mid="#2f5a50", hor="#4a6a5a", gnd="#3a3038", sun=(.50, .74, -.62), col="#fff0d4", tint=(1.06, 1., .90), k=1.)
_sp4 = _iu.spec_from_file_location("hhkit", os.path.join(_WH, "..", "highheels3d", "hkit.py")); HK = _iu.module_from_spec(_sp4); sys.modules["hhkit"] = HK; _sp4.loader.exec_module(HK)
globals().update({k: v for k, v in vars(HK).items() if not k.startswith("__") and k not in ("_HH", "_iu", "_sp3", "_sp4")})
import numpy as np
CK = sys.modules['coinkit']
def wm(n, c, **k): return soft("wd_" + n, c, **{**dict(shade=(.64, .54, .76), lo=0., hi=1.2), **k})
def wt(n, p, sh=SH, **k): return T.toon("wd_" + n, "#ffffff", tex=p, shadow=sh, **k)
# ================================================================ cloth that moves
class Skin:
    """thin cloth over a grid of points, given new points every frame: two sides, edges and its own steady outline.
    closed = every row is a ring. set(G) with G[row, column] = point; with rows running down and columns running clockwise seen from above the outside is the outside."""
    def __init__(s, name, nu, nv, mats, closed=True, t=.012, ol=.0095, par=None, uv=False, inner=None):
        s.nu, s.nv, s.cl, s.t, s.ol = nu, nv, closed, t, ol; mats = list(mats) if isinstance(mats, (list, tuple)) else [mats]; s.nin = inner if inner is not None else 0; m = nu if closed else nu - 1; s.m = m; N = nu * nv; idx = lambda l, j, i: l * N + j * nu + i % nu
        Fo = [(idx(0, j, i), idx(0, j, i + 1), idx(0, j + 1, i + 1), idx(0, j + 1, i)) for j in range(nv - 1) for i in range(m)]; Fi = [(idx(1, j, i), idx(1, j + 1, i), idx(1, j + 1, i + 1), idx(1, j, i + 1)) for j in range(nv - 1) for i in range(m)]
        Fr = [(idx(0, 0, i + 1), idx(0, 0, i), idx(1, 0, i), idx(1, 0, i + 1)) for i in range(m)] + [(idx(0, nv - 1, i), idx(0, nv - 1, i + 1), idx(1, nv - 1, i + 1), idx(1, nv - 1, i)) for i in range(m)]
        if not closed: Fr += [(idx(0, j, 0), idx(0, j + 1, 0), idx(1, j + 1, 0), idx(1, j, 0)) for j in range(nv - 1)] + [(idx(0, j + 1, nu - 1), idx(0, j, nu - 1), idx(1, j, nu - 1), idx(1, j + 1, nu - 1)) for j in range(nv - 1)]
        F = Fo + Fi + Fr; s.no, s.nf = len(Fo), len(F); s.o = []
        for nm, ff, mm in ((name, F, mats), (name + "_ol", [q[::-1] for q in F], [_ink_hull_mat()])):
            if nm.endswith("_ol") and not ol: continue
            me = bpy.data.meshes.new(nm); me.from_pydata([(0, 0, 0)] * (2 * N), [], ff); [me.materials.append(q) for q in mm]; me.shade_smooth(); o = bpy.data.objects.new(nm, me); T.link(o, "noline"); o.parent = par; s.o.append(o)
        if ol: s.o[1].visible_shadow = False
        me = s.o[0].data; edge = lambda v: (v // nu % nv in (0, nv - 1)) or (not closed and v % nu in (0, nu - 1)); sh = np.zeros(len(me.edges), bool); ev = np.zeros(2 * len(me.edges), "i4"); me.edges.foreach_get("vertices", ev)
        for k, (a, b) in enumerate(ev.reshape(-1, 2)): ja, jb, ia, ib = a // nu % nv, b // nu % nv, a % nu, b % nu; sh[k] = (a // N != b // N) or (ja == jb and ja in (0, nv - 1)) or (not closed and ia == ib and ia in (0, nu - 1))
        me.edges.foreach_set("use_edge_sharp", sh)
        if uv:
            u = me.uv_layers.new(name="UVMap"); vi = np.zeros(len(me.loops), "i4"); me.loops.foreach_get("vertex_index", vi); q = vi % N; U = (q % nu) / (nu if closed else nu - 1); Vv = 1 - (q // nu) / (nv - 1)
            if closed: st = np.zeros(len(me.polygons), "i4"); me.polygons.foreach_get("loop_start", st); pid = np.repeat(np.arange(len(st)), 4); mx = np.maximum.reduceat(U, st); U = np.where((U == 0) & (mx[pid] > .5), 1., U)
            u.data.foreach_set("uv", np.stack([U, Vv], 1).astype("f4").ravel())
        s.paint(np.zeros((nv - 1, m), int))
    def paint(s, mi):
        """material number of every cell, rows x columns"""
        mi = np.broadcast_to(np.asarray(mi), (s.nv - 1, s.m)); q = np.zeros(s.nf, "i4"); q[:s.no] = mi.ravel(); q[s.no:2 * s.no] = mi.ravel() if not s.nin else s.nin; k = 2 * s.no; q[k:k + s.m] = mi[0]; q[k + s.m:k + 2 * s.m] = mi[-1]
        if not s.cl: k += 2 * s.m; q[k:k + s.nv - 1] = mi[:, 0]; q[k + s.nv - 1:] = mi[:, -1]
        s.o[0].data.polygons.foreach_set("material_index", q); s.o[0].data.update()
    def set(s, G):
        G = np.asarray(G, float).reshape(s.nv, s.nu, 3); s.G = G
        if s.cl: du = np.roll(G, -1, 1) - np.roll(G, 1, 1)
        else: du = np.gradient(G, axis=1)
        dv = np.gradient(G, axis=0); n = -np.cross(du, dv); n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9); n = -n; s.n = n; o = s.o[0]; o.data.vertices.foreach_set("co", np.concatenate([G, G - n * s.t]).astype("f4").ravel()); o.data.update()
        if s.ol:
            e = np.zeros_like(G); uv_ = dv / np.maximum(np.linalg.norm(dv, axis=2, keepdims=True), 1e-9); e[0] -= uv_[0] * s.ol; e[-1] += uv_[-1] * s.ol
            if not s.cl: uu = du / np.maximum(np.linalg.norm(du, axis=2, keepdims=True), 1e-9); e[:, 0] -= uu[:, 0] * s.ol; e[:, -1] += uu[:, -1] * s.ol
            o = s.o[1]; o.data.vertices.foreach_set("co", np.concatenate([G + n * s.ol + e, G - n * (s.t + s.ol) + e]).astype("f4").ravel()); o.data.update()
    def vis(s, on): [setattr(o, "hide_render", not on) for o in s.o]
    def at(s, u, v, off=0.):
        """(point, outward normal) of the cloth, u across 0..1, v down 0..1, in its own space"""
        x = clamp(u) * (s.nu - 1); y = clamp(v) * (s.nv - 1); i, j = min(int(x), s.nu - 2), min(int(y), s.nv - 2); a, b = x - i, y - j; q = lambda A_: (A_[j, i] * (1 - a) + A_[j, i + 1] * a) * (1 - b) + (A_[j + 1, i] * (1 - a) + A_[j + 1, i + 1] * a) * b; n = V(q(s.n)).normalized(); return V(q(s.G)) + n * off, n
def sst(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
GZ = [.030, .10, .22, .36, .50, .60, .655, .74, .80, .858]                                  # height .. radius of a floor-long gown
GR = [.345, .338, .320, .288, .232, .182, .160, .156, .152, .146]
def gown_pts(nu, nv, top=.858, hem=.03, R=1., grow=0., ang=None, pleat=11, amp=.030, twist=0., flare=0., sway=(0., 0.), lean=0., ph=0., scal=0.):
    """points of a gown round a standing figure. twist turns the folds towards the hem, flare lifts and widens the skirt, sway moves the hem"""
    v = np.linspace(0, 1, nv); z = top + (hem - top) * v; r = np.interp(z, GZ, GR); q = np.clip((.62 - z) / .59, 0, 1); r = np.where(z < .62, .176 + (r - .176) * R, r); r = r * (1 + flare * q ** 1.3) + grow; a = -math.tau * np.arange(nu) / nu if ang is None else np.asarray(ang); A_ = a[None] + (twist * q ** 1.2)[:, None]; k = 1 + (amp * sst((.60 - z) / .35))[:, None] * np.cos(pleat * A_ + ph)
    x = r[:, None] * k * np.cos(A_); y = r[:, None] * k * np.sin(A_) * .88; zz = z[:, None] + (flare * .16 * q ** 2)[:, None] + scal * np.cos(pleat * A_) * (v ** 6)[:, None]; ln = np.where(z > .6, z - .6, 0)
    return np.stack([x + (sway[0] * q ** 1.5)[:, None], y + (sway[1] * q ** 1.5)[:, None] - (ln * math.tan(lean))[:, None], np.broadcast_to(zz, x.shape)], 2)
def lacetex(name, bg="#fff3d4", ink="#d9a65c", cells=12):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=bg); q = w / cells
        for i in range(cells):
            c = (i + .5) * q; y = h * .60; [d.ellipse((c + q * .20 * math.cos(b) - q * .125, y + q * .20 * math.sin(b) - q * .125, c + q * .20 * math.cos(b) + q * .125, y + q * .20 * math.sin(b) + q * .125), fill=ink) for b in (math.tau * k / 5 + .3 for k in range(5))]; d.ellipse((c - q * .10, y - q * .10, c + q * .10, y + q * .10), fill=bg)
            for s in (0, 1): d.ellipse((i * q + s * q - q * .10, h * .30 - q * .10, i * q + s * q + q * .10, h * .30 + q * .10), fill=ink)
            d.arc((c - q * .46, h * .60 - q * .46, c + q * .46, h * .60 + q * .46), 20, 160, fill=ink, width=max(4, int(q * .06)))
        d.rectangle((0, h * .05, w, h * .12), fill=ink)
    return tex("wd_" + name, (1536, 256), fn)
class Gown:
    """floor-long gown on a character, moved every frame with pose(); lace = a wide lace flounce, collar = lace round the shoulders"""
    def __init__(s, ch, col, trim=None, R=1., hem=.03, nu=66, nv=22, lace=False, collar=True, sash=None, pleat=11, amp=.030, grow=0., tex_=None, cg=0.):
        s.cg = cg; s.ch, s.R, s.hem, s.pl, s.amp, s.gr = ch, R, hem, pleat, amp, grow; n = ch.name; m = [wt("gt" + n, tex_) if tex_ else wm("g" + col[1:], col), wm("g" + (trim or col)[1:], trim or col)]; s.g = Skin(n + "_gw", nu, nv, m, par=ch.root, ol=.011, uv=bool(tex_))
        if trim: mi = np.zeros((nv - 1, nu), int); mi[-1:] = 1; s.g.paint(mi)
        s.lc = Skin(n + "_lc", 144, 8, wt("lace", lacetex("lace")), par=ch.root, ol=.0075, uv=True, t=.008) if lace else None
        s.co = Skin(n + "_co", 72, 5, wt("lace2", lacetex("lace2", cells=14)) if lace else wm("ruf", "#fffaf0", shade=(.80, .76, .92)), par=ch.root, ol=.0065, uv=True, t=.008) if collar else None
        s.sa = Skin(n + "_sh", 48, 4, wm("s" + sash[1:], sash), par=ch.root, ol=.006, t=.008) if sash else None; s.pose()
    def pose(s, twist=0., flare=0., sway=(0., 0.), lean=0., ph=0., R=None):
        k = dict(R=R or s.R, twist=twist, flare=flare, sway=sway, lean=lean, ph=ph, pleat=s.pl); s.g.set(gown_pts(s.g.nu, s.g.nv, hem=s.hem, amp=s.amp, grow=s.gr, **k))
        if s.lc: s.lc.set(gown_pts(144, 8, top=.47, hem=.235, amp=s.amp, grow=s.gr + .016, scal=.016, **k))
        if s.co:
            a = -math.tau * np.arange(72) / 72; rr = np.array([.118, .160, .178, .190, .196]) + s.gr * .6 + s.cg * np.array([0, .3, .7, 1., 1.]); zz = np.array([.888, .880, .855, .826, .800]); w = np.array([0, .02, .04, .06, .08])[:, None] * np.cos(12 * a)[None]; s.co.set(np.stack([rr[:, None] * (1 + w) * np.cos(a), rr[:, None] * (1 + w) * np.sin(a) * .88 - ((zz - .6) * math.tan(lean))[:, None], np.broadcast_to(zz[:, None], (5, 72)) - .012 * np.cos(12 * a)[None] * np.array([0, 0, .2, .6, 1.])[:, None]], 2))
        if s.sa: a = -math.tau * np.arange(48) / 48; rr = np.array([.150, .180, .180, .150]) + s.gr; zz = np.array([.690, .684, .640, .634]); s.sa.set(np.stack([rr[:, None] * np.cos(a), rr[:, None] * np.sin(a) * .88 - ((zz - .6) * math.tan(lean))[:, None], np.broadcast_to(zz[:, None], (4, 48))], 2))
    def vis(s, on): [q.vis(on) for q in (s.g, s.lc, s.co, s.sa) if q]
def veil_pts(nu, nv, flare=0., sway=0., L=.62, lift=0., k=1.):
    """veil behind the head, in head space"""
    v = np.linspace(0, 1, nv); r = np.interp(v, [0, .10, .26, .5, 1], [.055, .185, .262, .285, .315 * k]) * (1 + flare * v); z = np.interp(v, [0, .10, .26, .5, 1], [.262, .243, .10, -.12, -L]) + lift * v * v; a = np.linspace(D2(91), D2(269), nu); w = 1 + .045 * sst((v - .2) / .5)[:, None] * np.cos(np.linspace(0, math.tau * 6, nu))[None]
    return np.stack([r[:, None] * w * np.sin(a) + sway * (v ** 2)[:, None], .03 - r[:, None] * w * .90 * np.cos(a), np.broadcast_to(z[:, None], (nv, nu))], 2)
class Veil:
    def __init__(s, ch, col="#fffaf6", L=.62, k=1., lace=False): s.L, s.k = L, k; s.g = Skin(ch.name + "_ve", 40, 14, [wm("veil" + col[1:], col, shade=(.84, .80, .96)), wm("vhem", "#ffe3b0")], closed=False, par=ch.head, ol=.009, t=.008); mi = np.zeros((13, 39), int); mi[-1:] = 1; s.g.paint(mi); s.pose()
    def pose(s, flare=0., sway=0., lift=0.): s.g.set(veil_pts(40, 14, flare, sway, s.L, lift, s.k))
# ================================================================ hair and things for the head
def parted(ch, col, k=1.07, bunz=None, knots=True):
    """smooth hair with a middle parting, rolls over the ears, a knot at the back"""
    shell_hat(ch, "hr", col, .60, -.80, -.20, k, (((0, -.35, .93), .05, 40, 1.2),), .25); m = wm("hr" + col[1:], col, gloss=.2)
    if knots: [ell_(f"{ch.name}_hk{s}", (.058, .085, .080), (s * RX * 1.02, .03, -.055), m, .010, ch.head, (0, s * .15, 0)) for s in (-1, 1)]
    if bunz is not None: ell_(ch.name + "_hb", (.10, .095, .085), (0, .10, RZ * bunz), m, .011, ch.head)
    tubeobj(ch.name + "_hp", [V((0, -RY * 1.085 * math.cos(a), RZ * 1.085 * math.sin(a) ** .62 + .004)) for a in (D2(46 + 5 * i) for i in range(9))], .005, INKT, 0, ch.head, 6).visible_shadow = False
def wreath(ch, z=.62, r=1.10, n=11, c="#ffffff", heart_="#ff9a2a", leaf="#4fae5a", s_=1., front=True):
    """orange blossoms with leaves round the head"""
    e = _em(ch.name + "_wr"); e.parent = ch.head; e.location = (0, .012, RZ * z); e.rotation_euler = (.10, 0, 0); q = torus(ch.name + "_wrt", RX * r * .92, .020 * s_, (0, 0, 0), (0, 0, 0), wm("leaf" + leaf[1:], leaf), c="noline", seg=44, rs=10); A(e, q, .006); R0 = RX * r * .95
    for i in range(n):
        a = math.tau * (i + .25) / n; p = V((R0 * math.cos(a), R0 * math.sin(a), 0)); b = _em(f"{ch.name}_wb{i}"); b.parent = e; b.location = p * 1.02; b.rotation_euler = (0, 0, a + math.pi / 2)
        blob(f"{ch.name}_wf{i}", [((.030 * s_ * math.cos(t), -.008, .030 * s_ * math.sin(t)), (.026 * s_, .016 * s_, .026 * s_), O_) for t in (math.tau * j / 5 + .3 for j in range(5))], wm("blo" + c[1:], c, shade=(.82, .78, .94)), .0055, b); ell_(f"{ch.name}_wh{i}", (.016 * s_, .012 * s_, .016 * s_), (0, -.024 * s_, 0), wm("bh" + heart_[1:], heart_), .004, b, seg=12, rings=8)
        t = math.tau * (i + .75) / n; ell_(f"{ch.name}_wl{i}", (.034 * s_, .012 * s_, .017 * s_), (R0 * 1.05 * math.cos(t), R0 * 1.05 * math.sin(t), .018 * s_ * (-1) ** i), wm("leaf" + leaf[1:], leaf), .005, e, (0, .5 * (-1) ** i, t + math.pi / 2), 14, 10)
    return e
def minicrown(ch, z=.25, k=.62, y=.03): e = crown(ch, z); e.scale = (k,) * 3; e.location = (0, y, z); e.name = ch.name + "_mc"; return e
def monocle(ch, side=1):
    """monocle as a loose thing: returns its root, resting place in head space"""
    e = _em(ch.name + "_mo"); torus(ch.name + "_mor", .062, .009, (0, 0, 0), X90, GOLDM, c="noline", seg=30, rs=8).parent = e; q = lth(ch.name + "_mog", [(0, -.002), (.058, -.002), (.058, .002), (0, .002)], T.flat("wd_mono", "#d8f4ff", 1., .35), (0, 0, 0), 0, e, 30, rot=X90); q.visible_shadow = False; return e
def beard(ch, col, k=1.):
    m = wm("bd" + col[1:], col); return melt(ch.name + "_bdr", [((0, -RY * .72, -RZ * .72), (.105 * k, .055, .070 * k), O_), ((-.085, -RY * .62, -RZ * .52), (.050, .045, .075), O_), ((.085, -RY * .62, -RZ * .52), (.050, .045, .075), O_), ((0, -RY * .66, -RZ * 1.02), (.065 * k, .045, .060 * k), O_)], m, .014, 3, ch.head, .009)
def epaul(ch, col="#ffc62e"): [ell_(f"{ch.name}_ep{s}", (.052, .050, .028), (s * .112, 0, .125), wm("ep" + col[1:], col, gloss=.4), .007, ch.torso, (0, s * .35, 0), 18, 12) for s in (-1, 1)]
# ================================================================ cast (same clothes in every scene)
class WAct(Act):
    """character with a gown and a veil that swing along"""
    gw = None; ve = None
    def cloth(s, twist=0., flare=0., sway=(0., 0.), lean=0., vf=0., vs=0., vl=0., ph=0.):
        s.gw.pose(twist, flare, sway, lean, ph) if s.gw else None; s.ve.pose(vf, vs, vl) if s.ve else None
def woman(name, col, hair, seed=5, trim=None, sash=None, style="bun", R=1., scale=1., lace=False, collar=True, veil=None, hem=.03, tex_=None, skin="#fbf8f4", nu=66, amp=.030, bunz=None):
    a = WAct(Char(name, shirt=col if tex_ is None else sash or col, hair=hair, hair_style="mop" if style == "bun" else "none"), seed); a.gw = Gown(a.ch, col, trim, R, hem, sash=sash, lace=lace, collar=collar, tex_=tex_, nu=nu, amp=amp)
    if style == "bun": bun(a.ch, hair)
    elif style == "part": parted(a.ch, hair, bunz=bunz)
    elif style == "up": updo(a.ch, hair)
    if veil: a.ve = Veil(a.ch, *veil) if isinstance(veil, tuple) else Veil(a.ch)
    return scaled(a, scale) if scale != 1 else a
def bride(name="br", seed=5):
    """today's bride (also the great-great-grandmother of frame 0): white gown, veil, flowers in the chestnut hair"""
    a = woman(name, "#ffffff", "#9a4a2a", seed, None, "#ffd9e2", "part", bunz=None); a.gw.cg = .034; a.gw.pose(); a.ve = Veil(a.ch, "#fffaf6", .70); wreath(a.ch, .60, 1.12, 10, "#ff8fb0", "#ffd23f"); return a
def victoria(name="vi", seed=4, col="#fffdf8", lace=True, hair="#7a4a30", crown_=False, sash=None, scale=.90, fl=True, veil=True, R=1.06):
    a = woman(name, col, hair, seed, None, sash, "part", R, 1., lace, True, bunz=None); parted_bun = ell_(name + "_kn", (.095, .085, .080), (0, .17, .13), wm("hr" + hair[1:], hair, gloss=.2), .011, a.ch.head)
    if veil: a.ve = Veil(a.ch, "#fff6e4", .60)
    if fl: wreath(a.ch, .62, 1.12, 11)
    if crown_: minicrown(a.ch, .235, .60)
    return scaled(a, scale)
def mary(name="mq", seed=7):
    a = woman(name, "#fffdf8", "#d0622a", seed, "#ffc62e", "#ffc62e", "part", 1.04, 1., False, False); ruff(a.ch, .215); minicrown(a.ch, .225, .72); q = ell_(name + "_pe", (.020, .016, .028), (0, -RY * .93, RZ * .66), wm("pearl", "#ffffff", gloss=.6), .005, a.ch.head, seg=14, rings=10); return a
LORDS = (("#3f56c8", "#ffc62e", "#e8483a", "#5a3526", "moust"), ("#8a3fa8", "#ffe08a", "#2fa89a", "#d8d4e0", "beard"), ("#2a8f6a", "#ffc62e", "#ffb52e", "#c8602a", "moust2"), ("#c83a4a", "#fff0d8", "#3f7fe0", "#3a2a30", "side"))
def lord(i, name=None, seed=None):
    """gentleman at court: long coat with gold edge, sash, shoulder pieces"""
    c, t, s, h, m = LORDS[i % 4]; a = Act(Char(name or f"lo{i}", shirt=c, hair=h, hair_style="mop"), seed or 6 + 5 * i); coat_tail(a.ch, c, t, .36, .178); sash(a.ch, s); buttons(a.ch); epaul(a.ch)
    if m.startswith("moust"): moust(a.ch, h, 1. if m == "moust" else 1.15)
    elif m == "beard": beard(a.ch, h)
    else: [ell_(f"{a.ch.name}_sb{q}", (.030, .055, .080), (q * RX * .93, -.045, -.045), wm("hr" + h[1:], h), .009, a.ch.head) for q in (-1, 1)]
    return a
def groom(name="gr", seed=9, coat="#33407f"): a = Act(Char(name, shirt=coat, hair="#33262e"), seed); coat_tail(a.ch, coat, "#ffc62e", .40, .172); tie(a.ch, "#ff8fb0", bow=True); return a
def steps(a, f, x, y, yaw, d, m=1., st=.24, z=0., sw=.045, **k):
    """walk in a long gown: small planted steps, the skirt swings along; d = way gone, m = how much walking"""
    a.at(x, y, yaw, z); ph = d / (2 * st) / a.ch.scale; lg = [tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(ph, st, .05), ((.085, 0, 0), (-.085, 0, 0)))]; s = math.sin(ph * math.tau) * m; vs = k.pop("vs", 0.); fl = k.pop("flare", 0.); tw = k.pop("twist", 0.)
    k.setdefault("armL", (.24, -.02 + .05 * s, .56)); k.setdefault("armR", (-.24, -.02 - .05 * s, .56)); ln = k.pop("lean", .03 * m); a.pose(f, legs=lg, bob=.014 * abs(s), lean=ln, **k); a.cloth(sway=(sw * s, .05 * m), lean=ln, vs=-.03 * s + vs, vl=.05 * m, flare=fl, twist=tw) if isinstance(a, WAct) else None
def petals(n, name="pe", cols=("#ff7fa8", "#fff0f4", "#ffd23f")):
    out = []
    for i in range(n): o = ell_(f"{name}{i}", (.030, .010, .022), (0, 0, 0), wm("pt" + cols[i % len(cols)][1:], cols[i % len(cols)]), .0055, None, seg=12, rings=8); o.visible_shadow = False; out.append(o)
    return out
def rain(ps, f, x0, x1, y0, y1, top, v=.022, floor=0., seed=0, keep=None):
    """petals that always fall (each on its own loop; the loop starts and ends out of sight above and below)"""
    for i, o in enumerate(ps):
        r = random.Random(seed * 100 + i); T_ = (top - floor) / v; t = (f + r.random() * T_) % T_; x, y = r.uniform(x0, x1), r.uniform(y0, y1); w = r.uniform(.05, .09); p = V((x + .10 * math.sin(t * w + i), y, top - v * t))
        o.location = p; o.rotation_euler = (t * .11 + i, t * .07, i); show(o, min(1, (p.z - floor) / .15) if keep is None or keep(p) else 0)
class Whirl:
    """the storm of cloth that winds up round a gown while its colour changes: two broad ribbons on a screw"""
    def __init__(s, ch, n="wh", mats=1): s.r = [Skin(f"{n}{i}", 46, 6, mats, closed=False, par=ch.root, ol=.009, t=.010) for i in range(2)]; [q.vis(False) for q in s.r]
    def pose(s, u, spin, w=.30, mi=0):
        """u 0..1 from the hem to the shoulders"""
        on = 0 < u < 1; [q.vis(on) for q in s.r]
        if not on: return
        for i, q in enumerate(s.r):
            zc = lerp(-.02, .80, u); k = math.sin(math.pi * u) ** .5; A_ = np.linspace(0, 1, 46); a = -(A_ * 4.6 + i * math.pi) + spin; h = w * k * np.sin(math.pi * np.clip(A_, .02, .98)) ** .8; vv = np.linspace(.5, -.5, 6); z = zc + .16 * (A_ - .5)[None] * k + vv[:, None] * h[None]; z = np.maximum(z, .02 + .004 * np.arange(6)[::-1, None]); r = np.interp(z, GZ, GR) * (1.10 + .28 * sst((.45 - z) / .35)) + .050 + .055 * k * np.sin(A_ * 9 + spin * 2)[None] ** 2 + .05 * A_[None]; s.r[i].paint(mi); q.set(np.stack([r * np.cos(a), r * np.sin(a) * .92, z], 2))
def flower(n, loc, c, k=1., stem=.0, par=None, heart_="#ffd23f"):
    e = _em(n); e.location = loc; e.parent = par; e.scale = (k,) * 3
    if stem: hrod(n + "s", V((0, 0, -stem)), V((0, 0, 0)), .008, wm("stem", "#3f9a4a"), .004, e)
    blob(n + "p", [((.050 * math.cos(t), 0, .050 * math.sin(t)), (.040, .020, .040), O_) for t in (math.tau * j / 6 for j in range(6))], wm("fl" + c[1:], c), .007, e); ell_(n + "h", (.028, .020, .028), (0, -.016, 0), wm("fl" + heart_[1:], heart_), .005, e, seg=14, rings=10); return e
def garland(n, a, b, sag, k=1., cols=("#ff7fa8", "#fff4ec", "#ffc93a"), every=.17, leaf="#4fae5a"):
    """leafy swag with flowers between two points"""
    L_ = sagline(a, b, sag, 26); tubeobj(n + "t", L_, .045 * k, wm("leaf" + leaf[1:], leaf, shade=(.52, .58, .74)), .010, None, 10); D = sum((q - p).length for p, q in zip(L_, L_[1:])); m = max(3, int(D / every))
    for i in range(m + 1): u = i / m * 26; j = min(25, int(u)); p = L_[j].lerp(L_[j + 1], u - j); ell_(f"{n}f{i}", (.070 * k, .060 * k, .070 * k), p + V((0, -.030 * k, .015 * (-1) ** i)), wm("fl" + cols[i % len(cols)][1:], cols[i % len(cols)]), .009, None, seg=16, rings=12)
def spin(f, f0, f1, turns=1.): return 360 * turns * ss((f - f0) / (f1 - f0))
def spinv(f, f0, f1, turns=1.): return spin(f + .5, f0, f1, turns) - spin(f - .5, f0, f1, turns)
def tree(n, x, y, k, c, z=0.): e = _em(n); e.location = (x, y, z); e.scale = (k,) * 3; lth(n + "t", [(0, 0), (.16, 0), (.10, .5), (.10, 1.4), (0, 1.4)], wm("trk", "#8a5236"), (0, 0, 0), .012, e, 14); melt(n + "c", [((0, 0, 2.0), (.80, .75, .75), O_), ((-.55, 0, 1.75), (.55, .5, .5), O_), ((.55, .1, 1.7), (.55, .5, .5), O_), ((.1, -.2, 2.55), (.5, .5, .45), O_)], wm("tr" + c[1:], c, shade=(.56, .52, .76)), .07, 3, e, .02); return e
class Goose:
    """goose, beak to -y at yaw 0, feet on the ground; neck(nod) 0 upright .. 1 beak on the ground"""
    def __init__(s, n, k=1., col="#ffffff"):
        W_, O2 = wm("gs" + col[1:], col, shade=(.78, .76, .94)), wm("gbeak", "#ff9a2a"); s.r = _em(n); s.k = k; s.r.scale = (k,) * 3; s.b = _em(n + "b"); s.b.parent = s.r; s.b.location = (0, 0, .235)
        melt(n + "bd", [((0, 0, 0), (.125, .19, .115), O_), ((0, .17, .055), (.070, .12, .055), (-.5, 0, 0)), ((0, -.12, .02), (.095, .09, .10), O_)], W_, .018, 4, s.b, .010); [ell_(f"{n}w{q}", (.030, .14, .075), (q * .118, .03, .02), W_, .007, s.b, (.25, 0, q * .1)) for q in (-1, 1)]
        s.n = _em(n + "n"); s.n.parent = s.b; s.n.location = (0, -.15, .05); tubeobj(n + "nk", [V((0, 0, -.03)), V((0, -.050, .06)), V((0, -.045, .15)), V((0, -.02, .23)), V((0, -.03, .29))], .042, W_, .008, s.n, 12); ell_(n + "hd", (.056, .070, .056), (0, -.055, .315), W_, .008, s.n); ell_(n + "bk", (.028, .062, .020), (0, -.145, .302), O2, .006, s.n, (.15, 0, 0), 16, 10)
        for q in (-1, 1): e = ell_(f"{n}e{q}", (.008, .013, .017), (q * .049, -.085, .330), INKT, 0, s.n, None, 12, 8); e.visible_shadow = False
        s.f = [_em(f"{n}f{q}") for q in (-1, 1)]
        for e, q in zip(s.f, (-1, 1)): e.parent = s.r; hrod(e.name + "l", V((0, 0, .02)), V((0, .01, .17)), .012, O2, .005, e); ell_(e.name + "p", (.040, .058, .013), (0, -.025, .014), O2, .005, e, None, 14, 8)
    def pose(s, f, x, y, yaw, nod=0., walk=0., d=0., tilt=0., hop=0.):
        p = d / .16; s.r.location = (x, y, hop); s.r.rotation_euler = (0, 0, D2(yaw)); s.b.rotation_euler = (.42 * nod, .10 * math.sin(p * math.tau) * walk + tilt, 0); s.b.location.z = .235 - .02 * nod; s.n.rotation_euler = (1.75 * nod + .05 * math.sin(f * .2 + x * 5), 0, .10 * math.sin(f * .11 + x * 3))
        for i, (e, (a, b, c)) in enumerate(zip(s.f, walk_feet(p, .08, .035))): e.location = V(((-1, 1)[i] * .055, 0, 0)).lerp(V(((-1, 1)[i] * .055, b, c)), walk)
def church(x, y, k=1.):
    """white village church, front to -y"""
    e = _em("church"); e.location = (x, y, 0); e.scale = (k,) * 3; WL, RF, ST_ = wm("chw", "#fff2dc", shade=(.72, .66, .86)), wm("chr", "#c8503f"), wm("chs", "#d8b89a"); prof = [(-1.7, 0), (1.7, 0), (1.7, 2.6), (0, 4.1), (-1.7, 2.6)]; bm = bmesh.new(); R_ = [[bm.verts.new((a, q, b)) for a, b in prof] for q in (0, 4.)]; bm.faces.new(R_[0]); bm.faces.new(R_[1]); [bm.faces.new((R_[0][i], R_[0][(i + 1) % 5], R_[1][(i + 1) % 5], R_[1][i])) for i in range(5)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("chb", bm, WL, "noline", smooth=False); o.parent = e; _hull(o, .026, taper=0)
    a = math.atan2(1.5, 1.7); [hb(f"chrf{s}", 2.75, 4.5, .14, (s * 1.03, 1.95, 3.27), RF, .03, .018, e, (0, s * a, 0)) for s in (-1, 1)]; hb("cht", 1.15, 1.15, 3.2, (0, .30, 4.7), WL, .03, .024, e); hb("cht2", 1.35, 1.35, .16, (0, .30, 6.25), ST_, .03, .018, e); q = lth("chsp", [(.95, 6.33), (.42, 7.3), (0, 9.2)], RF, (0, .30, 0), .024, e, 4, False); q.rotation_euler = (0, 0, math.pi / 4)
    def ap(w, h, n=10): return [(-w, 0), (-w, h)] + [(-w * math.cos(math.pi * i / n), h + w * math.sin(math.pi * i / n)) for i in range(1, n)] + [(w, h), (w, 0)]
    CK.prism("chd0", [(p, z + .16) for p, z in ap(.62, 1.25)], .02, .10, ST_, e, .016); CK.prism("chd1", [(p, z + .16) for p, z in ap(.48, 1.22)], -.06, .10, wm("chdo", "#3f7fb0"), e, .012); [hrod(f"chdl{i}", V((q, -.17, .18)), V((q, -.17, 1.75 if abs(q) < .1 else 1.6)), .010, INKT, 0, e) for i, q in enumerate((-.24, 0, .24))]; [ell_(f"chk{s}", (.035,) * 3, (s * .07, -.20, .85), GOLDM, .007, e, None, 14, 10) for s in (-1, 1)]
    lth("chro", [(0, -.04), (.42, -.04), (.42, .08), (0, .08)], ST_, (0, 0, 2.75), .014, e, 36, rot=X90); lth("chro2", [(0, .06), (.31, .06), (.31, .11), (0, .11)], wm("chgl", "#5fb8f0", gloss=.4), (0, 0, 2.75), .008, e, 36, rot=X90); [hrod(f"chrl{i}", V((-.29 * math.cos(q), -.125, 2.75 - .29 * math.sin(q))), V((.29 * math.cos(q), -.125, 2.75 + .29 * math.sin(q))), .014, ST_, .004, e) for i, q in enumerate((0, math.pi / 3, 2 * math.pi / 3))]
    CK.prism("chbo", [(p, z + 4.75) for p, z in ap(.34, .55)], -.26, .04, wm("chdk", "#5a4a78"), e, .014); b = _em("bell"); b.parent = e; b.location = (0, -.50, 5.55); lth("bellb", [(0, 0), (.06, 0), (.10, -.10), (.13, -.30), (.21, -.42), (0, -.40)], GOLDM, (0, 0, 0), .012, b, 26); ell_("bellc", (.05,) * 3, (0, 0, -.43), GOLDM, .008, b, None, 14, 10); hb("chst", 1.9, .9, .16, (0, -.40, .06), ST_, .02, .016, e); return b
def fiddle(n="fd"):
    e = _em(n); m = wm("fid", "#c8642a", gloss=.5); blob(n + "b", [((0, 0, 0), (.075, .024, .070), O_), ((0, 0, .105), (.062, .024, .058), O_)], m, .008, e); hrod(n + "n", V((0, -.012, .14)), V((0, -.012, .33)), .013, wm("fidn", "#4a2a24"), .005, e); ell_(n + "s", (.020, .020, .028), (0, -.012, .345), m, .005, e, None, 12, 8); b = _em(n + "w"); hrod(n + "w1", V((0, 0, -.24)), V((0, 0, .24)), .007, wm("bowb", "#8a4a2a"), .0045, b); return e, b
def lantern(n, loc, c, k=1.): q = ell_(n, (.115 * k, .115 * k, .13 * k), loc, T.flat("wd_ln" + c[1:], c, 1.12), .010, None, None, 20, 14); q.visible_shadow = False; [lth(f"{n}r{z}", [(0, 0), (.05 * k, 0), (.05 * k, .025 * k), (0, .025 * k)], GOLDM, V(loc) + V((0, 0, z * k)), .005, None, 14) for z in (-.145, .12)]; return q
class Form:
    """gown on a dressmaker's stand"""
    def __init__(s, n, loc, col, trim=None, R=1.12, lace=False, collar=True, k=1., sash_=None, hem=.03, base="#a8603a"):
        s.e = _em(n); s.e.location = loc; s.e.scale = (k,) * 3; WD = wm("fb" + base[1:], base); lth(n + "b", [(0, 0), (.17, 0), (.15, .03), (.03, .05), (.025, .70), (0, .70)], WD, (0, 0, 0), .008, s.e, 20); lth(n + "t", [(0, .60), (.10, .62), (.138, .74), (.130, .84), (.085, .89), (.045, .92), (.045, .975), (0, .975)], wm("fbu", "#f0d0a8"), (0, 0, 0), .008, s.e, 28); ell_(n + "k", (.035, .035, .040), (0, 0, 1.005), WD, .007, s.e, None, 16, 10)
        m = [wm("g" + col[1:], col), wm("g" + (trim or col)[1:], trim or col)]; s.g = Skin(n + "_gw", 66, 22, m, par=s.e, ol=.011); s.R, s.hem = R, hem
        if trim: mi = np.zeros((21, 66), int); mi[-1:] = 1; s.g.paint(mi)
        a = -math.tau * np.arange(72) / 72; w = np.array([0, .02, .04, .06, .08])[:, None] * np.cos(12 * a)[None]; rr = np.array([.118, .160, .178, .190, .196]); zz = np.array([.888, .880, .855, .826, .800])
        if collar: q = Skin(n + "_co", 72, 5, wt("lace2", lacetex("lace2", cells=14)) if lace else wm("ruf", "#fffaf0", shade=(.80, .76, .92)), par=s.e, ol=.0065, uv=True, t=.008); q.set(np.stack([rr[:, None] * (1 + w) * np.cos(a), rr[:, None] * (1 + w) * np.sin(a) * .88, np.broadcast_to(zz[:, None], (5, 72))], 2))
        s.lc = Skin(n + "_lc", 144, 8, wt("lace", lacetex("lace")), par=s.e, ol=.0075, uv=True, t=.008) if lace else None; s.pose()
    def pose(s, **k): s.g.set(gown_pts(66, 22, hem=s.hem, R=s.R, **k)); s.lc.set(gown_pts(144, 8, top=.47, hem=.235, R=s.R, grow=.016, scal=.016, **k)) if s.lc else None
    def world(s, u, v, off=0.): p, n = s.g.at(u, v, off); return V(s.e.location) + p * s.e.scale.x, n
class Stain:
    """a wet patch that grows on a gown and follows its folds"""
    def __init__(s, n, form, mat, u0=.25, v0=.6): s.f, s.u, s.v = form, u0, v0; s.g = Skin(n, 48, 6, mat, par=form.e, ol=.006, t=.004); s.g.vis(False)
    def pose(s, r):
        s.g.vis(r > .004)
        if r <= .004: return
        G = np.zeros((6, 48, 3))
        for j, q in enumerate((.012, .05, .35, .68, .92, 1.)):
            for i in range(48): a = -math.tau * i / 48; k = r * q * (1 + .22 * math.sin(a * 5 + 1) + .10 * math.sin(a * 3)); G[j, i] = s.f.g.at(s.u + k * math.cos(a) / 1.9, s.v - k * math.sin(a) / .84, (.014, .014, .014, .013, .010, .005)[j])[0]
        s.g.set(G)
def heart(n, c):
    P_ = [(.052 * math.sin(t) ** 3, .0032 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in (math.tau * i / 32 for i in range(32))]; e = _em(n); CK.prism(n + "p", P_, 0, .022, wm("hea" + c[1:], c, gloss=.4), e, .008); return e
