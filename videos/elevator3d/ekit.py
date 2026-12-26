# "Why are there mirrors in elevators?" in the Blender look of the popcorn Short: true mirrors, elevator parts, wheelchair, cast. Import after setting BLIGHT.
# (called ekit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
# THE MIRROR: everything in the room is also linked into the collection "mir", and an instance of that collection, scaled -1 across the mirror plane, stands behind the wall.
# It is seen only through the hole of MirrorWall, so reflections are geometry: they match position, eyeline, hands, text and lights from every camera angle, with no copying per frame.
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "popcorn3d"))
from pc2 import *; from pc2 import _em, _hull, _cyl, _add, _tor
import importlib.util as _iu
HULLM = C._ink_hull_mat(); TINT = T.flat("ev_tint", "#cfeaf6", 1.0, .05); GLEAMS = T.flat("ev_gleam", "#ffffff", 1.0, .10)
def light(d, energy=None, col=None):
    """turn the key light: d = direction it shines to"""
    sun.rotation_euler = V(d).normalized().to_track_quat("-Z", "Y").to_euler()
    if energy: sun.data.energy = T.KEY * energy
    if col: sun.data.color = T.hexrgb(col)[:3]
# ---------------- meshes that are reshaped every frame
class Dyn:
    """grid mesh whose points are set by hand; outl = also an ink hull"""
    def __init__(s, name, nv, faces, mat, uv=False, smooth=True, c="noline"):
        me = bpy.data.meshes.new(name); me.from_pydata([(0, 0, 0)] * nv, [], faces); [me.materials.append(m) for m in (mat if isinstance(mat, (list, tuple)) else [mat])]
        if smooth: me.shade_smooth()
        s.o = bpy.data.objects.new(name, me); T.link(s.o, c); s.uv = me.uv_layers.new() if uv else None; s.li = [l.vertex_index for l in me.loops]
    def set(s, co, uv=None):
        s.o.data.vertices.foreach_set("co", np.asarray(co, "f4").ravel()); s.o.data.update()
        if s.uv is not None: s.o.data.uv_layers[0].data.foreach_set("uv", np.asarray(uv, "f4")[s.li].ravel())
def rrect(hw, hh, r, k=10, e=7):
    """rounded rectangle, counter-clockwise from its lower left corner; 4 * (k + e) points; fixed order, so shapes can be blended"""
    P_ = []; r = min(r, hw * .999, hh * .999); cs = ((-hw + r, -hh + r, 180), (hw - r, -hh + r, 270), (hw - r, hh - r, 0), (-hw + r, hh - r, 90))
    for i, (cx, cz, a0) in enumerate(cs):
        for j in range(k): a = D2(a0 + 90 * j / (k - 1)); P_.append((cx + r * math.cos(a), cz + r * math.sin(a)))
        nx, nz, na = cs[(i + 1) % 4]; p, a = P_[-1], D2(na); q = (nx + r * math.cos(a), nz + r * math.sin(a))
        for j in range(1, e + 1): u = j / (e + 1); P_.append((lerp(p[0], q[0], u), lerp(p[1], q[1], u)))
    return np.array(P_)
def ringf(n, m, flip=False): F_ = [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n) for j in range(m)]; return [q[::-1] for q in F_] if flip else F_
class Mirror:
    """one mirror hole in slab (x0, x1, z0, z1) of a wall in the plane y; shape(cx, cz, hw, hh, r, rot) every frame or once. w = frame width"""
    PR = [(-.004, .012), (-.004, -.030), (.25, -.055), (.55, -.045), (.80, -.060), (1.0, -.030), (1.0, .012)]
    def __init__(s, name, slab, y, wall, frame=None, w=.085, uvs=2.0, ol=.010, uv0=(0, 0)):
        s.slab, s.y, s.w, s.uvs, s.ol, s.uv0 = slab, y, w, uvs, ol, uv0; n = s.n = 68; m = s.m = len(s.PR)
        s.wall = Dyn(name + "_wall", 2 * n, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], wall, uv=True, smooth=False, c="noline"); s.wall.o.visible_shadow = False
        s.fr = Dyn(name + "_fr", n * m, ringf(n, m, True), frame or GLD); s.fr.o.visible_shadow = False; s.ink = Dyn(name + "_fri", n * m, ringf(n, m), HULLM); s.ink.o.visible_shadow = False
        s.gl = Dyn(name + "_gl", n, [tuple(range(n))], TINT, smooth=False); s.st = Dyn(name + "_st", 8, [(0, 1, 2, 3), (4, 5, 6, 7)], GLEAMS, smooth=False); s.objs = [s.wall.o, s.fr.o, s.ink.o, s.gl.o, s.st.o]
        for o in (s.gl.o, s.st.o): o.visible_shadow = False; NOINK.append(o)
        NOMIR.extend(s.objs)
    def shape(s, cx, cz, hw, hh, r=.06, rot=0.0, gleam=0.0, glass=True):
        q = rrect(hw, hh, r); k = 10 + 7; x0, x1, z0, z1 = s.slab; co, si = math.cos(rot), math.sin(rot); R_ = np.array([[co, si], [-si, co]]); H_ = q @ R_ + (cx, cz)
        out = []; cr = ((x0, z0), (x1, z0), (x1, z1), (x0, z1))
        for i in range(4):
            for j in range(k): u = max(0, (j - 5) / (k - 5 + 5 - 0.0)) if j >= 5 else 0; out.append((i, j))
        P_ = []
        for i, j in out:           # outer points: the middle of each rounded corner sits on the slab corner
            t = (j - 4.5) / k; a, b = (cr[i], cr[(i + 1) % 4]) if t >= 0 else (cr[i - 1], cr[i]); t = t if t >= 0 else 1 + t; P_.append((lerp(a[0], b[0], t), lerp(a[1], b[1], t)))
        for i in range(4): P_[i * k + 4] = cr[i]; P_[i * k + 5] = cr[i]
        O_ = np.array(P_); al = np.concatenate([H_, O_]); s.wall.set(np.stack([al[:, 0], np.full(2 * s.n, s.y), al[:, 1]], 1), (al - s.uv0) / s.uvs)
        d = np.roll(q, -1, 0) - np.roll(q, 1, 0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); N_ = np.stack([d[:, 1], -d[:, 0]], 1)
        def ring(g):
            v = []
            for a, y in s.PR: off = a * s.w + (g if a > .9 else -g if a < .05 else 0); w_ = (q + N_ * off) @ R_ + (cx, cz); v.append(np.stack([w_[:, 0], np.full(s.n, s.y + y - (g if y < 0 else 0)), w_[:, 1]], 1))
            return np.stack(v, 1).reshape(-1, 3)
        s.fr.set(ring(0)); s.ink.set(ring(s.ol)); g = H_; s.gl.set(np.stack([g[:, 0], np.full(s.n, s.y - .004), g[:, 1]], 1)); s.gl.o.hide_render = not glass
        ln = []                    # two slanted gleams that slide over the glass
        for a, b in ((-.62, -.36), (-.26, -.16)):
            for u, v in ((a, -1), (b, -1), (b, 1), (a, 1)): x = max(-.985, min(.985, u + gleam + .30 * v)) * hw; ln.append((x, .985 * v * hh))
        L_ = np.array(ln) @ R_ + (cx, cz); s.st.set(np.stack([L_[:, 0], np.full(8, s.y - .006), L_[:, 1]], 1)); s.st.o.hide_render = not glass
    def vis(s, on): [setattr(o, "hide_render", not on) for o in s.objs]
NOINK, NOMIR, MIRONLY = [], [], []           # objects without line pass / not reflected / seen only as a reflection (what stands behind the camera)
MROOT = []
def plate(*names, g=.013):
    """outline for flat things that exist only in the reflection (the line pass does not see instances): a slightly larger ink box set back into the wall"""
    for n in names:
        o = bpy.data.objects[n]; d = o.dimensions; bm = T.bm_box(d.x + 2 * g, d.y, d.z + 2 * g); p = T.mesh_obj(n + "_plt", bm, INKT, "noline", smooth=False); p.location = o.location - V((0, .008, 0)) if n not in REARF else o.location + V((0, .008, 0)); p.visible_shadow = False; MIRONLY.append(p)
REARF = set()               # names of plates that face -y (door wall seen from the hallway side): set back towards +y
def reflect(y=None):
    """call once after the set is built: builds the mirrored world behind the plane y; without y only the line-free objects are sorted"""
    s0 = PO.setup; f0 = PO.fast_ink
    def setup(sc_, k):
        s0(sc_, k); fast = os.environ.get("FASTINK"); PO.fast_ink = lambda q: None
        if fast: f0(sc_)
        hc = bpy.data.collections.new("hulls"); sc_.collection.children.link(hc)       # line-free objects only; character outlines stay in the line pass
        for o in NOINK: [k_.objects.unlink(o) for k_ in list(o.users_collection)]; hc.objects.link(o)
        if y is None: (bpy.context.view_layer.layer_collection.children.__getitem__("hulls").__setattr__("indirect_only", True) if fast else None); return
        ex = set(NOMIR) | {c for o in NOMIR for c in o.children_recursive}; only = set(MIRONLY) | {c for o in MIRONLY for c in o.children_recursive}; mir = bpy.data.collections.new("mir"); mih = bpy.data.collections.new("mirh")
        for o in list(bpy.data.objects):
            if o in ex or o.type not in ("MESH",): continue
            h = o.data.materials and o.data.materials[0] and o.data.materials[0].name == "char_outline" or o in NOINK; (mih if h else mir).objects.link(o)
        for o in only: [k_.objects.unlink(o) for k_ in list(o.users_collection) if k_ not in (mir, mih)]
        for nm, c_, home in (("mirror_world", mir, sc_.collection), ("mirror_hulls", mih, hc)):
            e = bpy.data.objects.new(nm, None); e.instance_type = "COLLECTION"; e.instance_collection = c_; e.location = (0, 2 * y, 0); e.scale = (1, -1, 1); home.objects.link(e); MROOT.append(e)
        if fast: bpy.context.view_layer.layer_collection.children["hulls"].indirect_only = True
    PO.setup = setup
def mirror_on(on): [setattr(e, "hide_render", not on) for e in MROOT]
# ---------------- small building helpers
def wbox(name, sx, sy, sz, loc, mat, uv=None):
    o = T.box(name, (sx, sy, sz), loc, mat); T.uv_box(o, uv) if uv else None; return o
def glow(name, x, y, z, rx, rz, col="#ffe08a", a=.55, ry=0.0):
    """soft round light on a wall facing -y (or on the floor with ry = 1)"""
    p = os.path.join(P.OUT, f"ev_glow{col[1:]}.png")
    if not os.path.exists(p):
        n = 256; q = np.linspace(-1, 1, n); d = np.clip(1 - np.hypot(*np.meshgrid(q, q)), 0, 1) ** 1.6; c = [int(col[i:i + 2], 16) for i in (1, 3, 5)]; im = np.zeros((n, n, 4), "u1"); im[..., :3] = c; im[..., 3] = (255 * d * a).astype("u1"); t_ = f"{p}.{os.getpid()}.png"; Image.fromarray(im).save(t_); os.replace(t_, p)
    m = bpy.data.materials.get("ev_gl" + col[1:])
    if not m: m = T.decal_mat("ev_gl" + col[1:], p); m.surface_render_method = "BLENDED"
    me = bpy.data.meshes.new(name); me.from_pydata([(-rx, 0, -rz), (rx, 0, -rz), (rx, 0, rz), (-rx, 0, rz)] if not ry else [(-rx, -rz, 0), (rx, -rz, 0), (rx, rz, 0), (-rx, rz, 0)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], "uv", q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m)
    o = bpy.data.objects.new(name, me); T.link(o, "noline"); o.location = (x, y, z); o.visible_shadow = False; NOINK.append(o); return o
def pot(name, x, y, k=1.0, col="#e2703a", leaf=0, par=None):
    """round plant pot with a bush"""
    e = _em(name); e.location = (x, y, 0); m = sf("pot" + col[1:], col, gloss=.25); A(e, lathe(name + "p", [(0, 0), (.13, 0), (.17, .26), (.20, .26), (.20, .33), (.16, .33), (.15, .29), (0, .29)], m, "noline", 32), .009)
    for i, (dx, dy, z, r) in enumerate(((0, 0, .60, .20), (.13, .03, .50, .15), (-.13, -.02, .52, .15), (.02, -.08, .46, .14), (.05, .02, .77, .13))): b = blob(f"{name}l{i}", (r, r, r * 1.05), (dx, dy, z), LEAF[(leaf + i) % 3], "noline", 31 * i + leaf); A(e, b, .008)
    e.scale = (k,) * 3; return e
def tube(name, mat, n=16, m=14, ol=.012):
    """bendable tube (quiff, tail): .bend(points, radii, flat)"""
    F_ = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)] + [tuple(range(m))[::-1], tuple(n * m + j for j in range(m))]
    a, b = Dyn(name, (n + 1) * m, F_, mat, c="noline"), Dyn(name + "_i", (n + 1) * m, [q[::-1] for q in F_], HULLM); b.o.visible_shadow = False; b.o.parent = a.o
    def bend(P_, rad, side=V((1, 0, 0)), fl=1.0, groove=0.0, ng=5, tw=0.0):
        for d, g in ((a, 0), (b, ol)):
            co = []
            for i, (p, r) in enumerate(zip(P_, rad)):
                t = (P_[min(n, i + 1)] - P_[max(0, i - 1)]).normalized(); u = (side - t * side.dot(t)).normalized(); w = t.cross(u); p = p + t * (g if i == n else -g if i == 0 else 0)
                for j in range(m): q = math.tau * j / m; k = r * (1 + groove * (abs(math.cos(ng * .5 * q + tw * i / n)) ** .8 - .6)) + g; co.append(p + u * (k * math.cos(q)) + w * (k * fl * math.sin(q)))
            d.set([tuple(q) for q in co])
    a.bend = bend; return a
# ---------------- the wheelchair
CHR = sf("chair", "#ff3b3b", gloss=.5); TYRE = soft("ev_tyre", "#3a3350", shade=(.6, .55, .8), lo=0., hi=1.2); RIM = sf("rim", "#dfe5f2", gloss=.5); SEATM = sf("cseat", "#3b3f7a")
class Chair:
    """sporty red wheelchair, front to -y, root on the floor under the axle; big wheels turn by the way they really roll"""
    R, HW, AY, AZ = .270, .245, .06, .270
    def __init__(s, name="wc"):
        e = s.root = _em(name); s.w = []
        A(e, box(name + "_s", .36, .36, .045, (0, -.05, .375), SEATM, .015), .007); b = box(name + "_b", .35, .035, .34, (0, .165, .575), SEATM, .015); b.rotation_euler = (-.10, 0, 0); A(e, b, .007)
        for x in (-1, 1):
            q = lambda i, a, b_, r=.0125, m=CHR: A(e, rod(f"{name}_t{x}{i}", V(a), V(b_), r, m, c="noline"), .0055); X = x * .178
            q(0, (X, .15, .355), (X, -.27, .345)); q(1, (X, -.27, .345), (X * .80, -.39, .10)); q(2, (X, .145, .355), (X, .20, .80)); q(3, (X, .20, .80), (X, .285, .815), .016, INKT); q(4, (X, -.14, .345), (X, -.20, .115)); q(5, (X, .06, .27), (X, .06, .36))
            k = _em(f"{name}_c{x}"); k.parent = e; k.location = (X, -.225, .062); s.w.append((k, 0, .062)); A(k, _cyl(f"{name}_ct{x}", .062, .032, (0, 0, 0), TYRE, (0, math.pi / 2, 0)), .005); A(k, _cyl(f"{name}_cr{x}", .034, .036, (0, 0, 0), RIM, (0, math.pi / 2, 0)), .002)
            w = _em(f"{name}_w{x}"); w.parent = e; w.location = (x * s.HW, s.AY, s.AZ); w.rotation_euler = (0, 0, 0); s.w.append((w, x, s.R)); A(w, torus(f"{name}_wt{x}", s.R - .020, .020, (0, 0, 0), (0, math.pi / 2, 0), TYRE, c="noline", seg=44, rs=8), .006)
            A(w, torus(f"{name}_wh{x}", s.R - .052, .0085, (x * .034, 0, 0), (0, math.pi / 2, 0), RIM, c="noline", seg=40, rs=6), .004); A(w, _cyl(f"{name}_wb{x}", .036, .055, (0, 0, 0), CHR, (0, math.pi / 2, 0)), .005)
            for i in range(10): a = math.tau * i / 10; A(w, rod(f"{name}_sp{x}{i}", V((0, .03 * math.cos(a), .03 * math.sin(a))), V((0, .235 * math.cos(a), .235 * math.sin(a))), .0055, RIM, c="noline"), 0)
        A(e, box(name + "_f", .29, .13, .022, (0, -.405, .085), CHR, .008), .006); A(e, rod(name + "_ax", V((-.24, .06, .27)), V((.24, .06, .27)), .014, IRONP, c="noline"), .004)
    def put(s, x, y, yaw, d=0.0, tilt=0.0):
        """yaw in degrees, d = way rolled forward so far"""
        a = D2(yaw); s.root.location = (x, y, 0); s.root.rotation_euler = (tilt, 0, a)
        for w, sx, r in s.w: w.rotation_euler = ((d - sx * a * s.HW) / r, 0, 0)       # rolling to -y turns the top of the wheel to -y
    def rim(s, side, a):
        """world point on the push rim; a = angle from the top, + towards the front"""
        bpy.context.view_layer.update(); r = s.R - .045; return s.root.matrix_world @ V((side * (s.HW + .036), s.AY - r * math.sin(a), s.AZ + r * math.cos(a)))
SITZ = -.155
def sit(a, ch, f, x, y, yaw, d=0., expr="smile", push=None, armL=None, armR=None, tilt=0., **k):
    """seat the driver in her chair; push = stroke phase (hands ride the rims), else hands rest on the rims"""
    ch.put(x, y, yaw, d, tilt); a.at(x, y, yaw, SITZ); h = {}
    for s, n in ((1, "L"), (-1, "R")):
        t = armL if n == "L" else armR
        if t is None: t = ch.rim(s, .25 if push is None else push)
        h[n] = t
    k.setdefault("poles", {"L": V((.35, .45, .0)), "R": V((-.35, .45, .0))}); a.pose(f, expr, armL=h["L"], armR=h["R"], legs=((.075, -.385, .255), (-.075, -.385, .255)), **k)
def roller(f0, f1, start, dfn, yfn):
    """integrates the chair's path so that it never slides sideways: start (x, y) at f0, dfn(f) = way rolled, yfn(f) = yaw in degrees. returns table f -> (x, y, yaw, d)"""
    tb = {}; x, y = start; n = 6; pd = dfn(f0); tb[f0] = (x, y, yfn(f0), pd)
    for f in range(f0, f1):
        for i in range(n): g = f + (i + 1) / n; d = dfn(g); a = D2(yfn(g - .5 / n)); x += (d - pd) * math.sin(a); y -= (d - pd) * math.cos(a); pd = d
        tb[f + 1] = (x, y, yfn(f + 1), pd)
    return lambda f: tb[max(f0, min(f1, f))]
# ---------------- cast (same clothes in every scene)
GINGER = soft("ev_ginger", "#ff8b1f", shade=(.78, .50, .48), lo=0., hi=1.2, gloss=.45)
class HairMan(Act):
    """violet jacket, yellow bow tie and a huge ginger quiff"""
    def __init__(s, name="hm", seed=5):
        super().__init__(Char(name, shirt="#8e4fd0", hair="#ff8b1f", hair_style="none", scale=1.0), seed); shell_hat(s.ch, "hs", "#ff8b1f", .60, -.80, -.02, 1.07); tie(s.ch, "#ffd23f", bow=True); s.q = [tube(f"{name}_quiff{i}", GINGER, 14, 16, .011) for i in range(len(s.LOCK))]; [setattr(q.o, "parent", s.ch.head) for q in s.q]; s.quiff()
    LOCK = ((-.135, .02, .27, .110, -.55), (-.060, -.06, .40, .118, -.28), (.030, -.02, .50, .125, -.02), (.110, -.07, .38, .112, .24), (.165, .01, .26, .095, .62), (.02, -.13, .30, .100, .10))      # x, y at the root, length, thickness, lean
    def quiff(s, flop=0.0, wob=0.0, wy=0.0):
        """flop 0 = proud, 1 = hangs down beside the ear; wob = sideways wobble"""
        k = max(0, min(1.2, flop)); n = 14
        for i, (q, (x, y, L, r, a0)) in enumerate(zip(s.q, s.LOCK)):
            p = V((x, y, .10 + .06 * (1 - abs(x) / .17))); P_ = [p]
            for j in range(1, n + 1): u = j / n; a = lerp(a0 - .25 + 1.45 * u * u, .55 + .12 * i + 2.35 * u ** .8, k) + wob * u * 1.1; b_ = -.25 * u + wy * u * .8; p = p + V((math.sin(a), b_ * .8, math.cos(a))) * (L * lerp(1, 1.12, k) / n); P_.append(p)
            q.bend(P_, [r * ((1 - u) ** .72 * (1 + .55 * u)) + .003 for u in (j / n for j in range(n + 1))], V((0, 1, 0)), 1.0)
def comb(name="cb"):
    """tiny comb: root = grip, teeth to -z, long side along x"""
    e = _em(name); m = sf("comb", "#19c2b8", gloss=.3); A(e, box(name + "b", .17, .018, .030, (.02, 0, .0), m, .006), .005); [A(e, box(f"{name}t{i}", .0085, .012, .045, (-.055 + .019 * i, 0, -.034), m), .003) for i in range(9)]; return e
class Driver(Act):
    """the expert: midnight-blue bob, red headband, sun-yellow jumper, red driving gloves"""
    def __init__(s, name="dv", seed=7):
        super().__init__(Char(name, shirt="#ffc62e", hair="#2f2a63", hair_style="none"), seed); shell_hat(s.ch, "bob", "#3a3580", .60, -.92, -.62, 1.09, (((.25, -.45, .85), .06, 45, 1.4),), .35)
        b = tube(name + "_band", sf("band", "#ff3b3b"), 24, 10, .005); b.bend([V((.262 * math.cos(q), .02 + .03 * math.sin(q), -.02 + .275 * math.sin(q))) for q in (D2(-4 + 188 * i / 24) for i in range(25))], [.017] * 25, V((0, 1, 0)), .6); b.o.parent = s.ch.head; GL = sf("glove", "#ff3b3b", gloss=.4)
        for q in "LR": g = T.mesh_obj(f"{name}_gl{q}", T.bm_sphere(.040, 18, 12), GL, "noline"); g.parent = s.ch.hand[q]; _hull(g, .007, taper=.2)
class Cat:
    """round grey cat, front to -y"""
    def __init__(s, name="cat", col="#ff9a3c"):
        e = s.root = _em(name); m = sf("cat" + col[1:], col); w = sf("catw", "#fff3dc"); s.body = _em(name + "_b"); s.body.parent = e; b = T.ell(name + "_bd", (.095, .16, .10), (0, .03, .17), m, c="noline"); A(s.body, b, .010)
        for i in range(3): A(s.body, torus(f"{name}_st{i}", .088 - .006 * i, .010, (0, .03 + .055 * i, .178), (math.pi / 2, 0, 0), sf("catd", "#c9601f"), c="noline", seg=24, rs=6), 0)
        h = s.head = _em(name + "_h"); h.parent = s.body; h.location = (0, -.14, .29); A(h, T.ell(name + "_hd", (.105, .090, .088), (0, 0, 0), m, c="noline"), .010); A(h, T.ell(name + "_mz", (.045, .03, .030), (0, -.075, -.028), w, c="noline", seg=18, rings=10), 0)
        for x in (-1, 1):
            k = lathe(f"{name}_er{x}", [(.042, 0), (.004, .085), (0, .085), (0, 0)], m, "noline", 12, smooth=True); k.scale.y = .55; k.location = (x * .062, .0, .055); k.rotation_euler = (0, x * .28, 0); A(h, k, .008)
            A(h, T.ell(f"{name}_ey{x}", (.017, .010, .024), (x * .040, -.082, .014), INKT, c="noline", seg=14, rings=8), 0); A(h, T.ell(f"{name}_eg{x}", (.006, .004, .008), (x * .040 - .005, -.092, .022), T.flat("gleam", "#ffffff"), c="noline", seg=8, rings=6), 0)
            for i in (-1, 1): A(h, rod(f"{name}_wk{x}{i}", V((x * .05, -.085, -.028)), V((x * .135, -.075, -.028 + .022 * i)), .0030, INKT, c="noline"), 0)
        A(h, T.ell(name + "_ns", (.011, .008, .008), (0, -.105, -.014), sf("nose", "#e2466a"), c="noline", seg=10, rings=8), 0); s.leg = []
        for x in (-1, 1):
            for y in (-1, 1): l = _em(f"{name}_l{x}{y}"); l.parent = e; l.location = (x * .055, .03 + y * .095, .13); A(l, rod(f"{name}_lg{x}{y}", V((0, 0, 0)), V((0, 0, -.115)), .024, m, c="noline"), .008); s.leg.append((l, x * y))
        s.tail = tube(name + "_tl", m, 12, 10, .008); s.tail.o.parent = s.body
    def pose(s, x, y, yaw, f, d=None, look=0.0, z=0.0, sc_=1.0):
        s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, D2(yaw)); s.root.scale = (sc_,) * 3; w = math.sin(f * .16)
        for l, p in s.leg: l.rotation_euler = (.5 * math.sin(d / .055 + (p > 0) * math.pi) if d is not None else 0, 0, 0)
        s.head.rotation_euler = (0, .06 * w, look); s.tail.bend([V((.10 * math.sin(u * 2.4 + f * .16) * u, .16 + .10 * math.sin(u * 1.5), .18 + .30 * u)) for u in (i / 12 for i in range(13))], [.024 * (1 - .35 * i / 12) for i in range(13)])
def banana(name="bn"):
    e = _em(name); m = sf("banana", "#ffd92e"); A(e, lathe(name + "k", [(0, .13), (.014, .13), (.018, .10), (.045, .035), (.05, .01), (0, 0)], m, "noline", 18, smooth=True), .008)
    for i in range(4):
        a = math.tau * i / 4 + .4; t = tube(f"{name}{i}", m, 8, 8, .007); t.o.parent = e; d = V((math.cos(a), math.sin(a), 0)); t.bend([d * (.02 + .19 * u) + V((0, 0, .055 + .04 * math.sin(u * 3.0) - .045 * u)) for u in (j / 8 for j in range(9))], [.034 * (1 - (j / 8) ** 3 * .8) for j in range(9)], V((-d.y, d.x, 0)), .35)
    return e
def snail(name="sn", k=1.0):
    """snail crawling to +x, side view to -y, foot at z = 0"""
    e = _em(name); m = sf("snail", "#ffd98a"); s_ = sf("shell", "#e2466a", gloss=.4); b = T.ell(name + "b", (.17, .055, .040), (0, 0, .035), m, c="noline"); A(e, b, .009); n = T.ell(name + "n", (.042, .040, .075), (.135, 0, .085), m, c="noline"); n.rotation_euler = (0, .35, 0); A(e, n, .009)
    A(e, _cyl(name + "s", .105, .085, (-.025, 0, .125), s_, (math.pi / 2, 0, 0)), .011); P_ = [V((-.025 + r * math.cos(a), -.046, .125 + r * math.sin(a))) for r, a in ((.012 + .0042 * i, i * .42) for i in range(20))]; [A(e, rod(f"{name}sp{i}", p, q, .008, T.flat("limb_ink", INK), c="noline"), 0) for i, (p, q) in enumerate(zip(P_, P_[1:]))]
    for y in (-.018, .022): A(e, rod(f"{name}e{y}", V((.160, y, .14)), V((.200, y, .215)), .008, m, c="noline"), .005); A(e, T.ell(f"{name}y{y}", (.021,) * 3, (.202, y, .225), WHT, c="noline", seg=14, rings=8), .005); A(e, T.ell(f"{name}p{y}", (.010,) * 3, (.210, y - .015, .227), INKT, c="noline", seg=10, rings=6), 0)
    e.scale = (k,) * 3; return e
def spanner(name="sp", L=.62):
    """giant spanner: root = grip in the lower third, +z along the handle to the jaw, flat side to -y"""
    e = _em(name); m = STEEL2; A(e, box(name + "h", .055, .024, L, (0, 0, L * .22), m, .010), .007)
    bm = bmesh.new(); pts = [(.105 * math.cos(D2(a)), .105 * math.sin(D2(a))) for a in range(130, 411, 14)]; pts = [(x, z) for x, z in pts] + [(.045, .035), (.045, -.02), (-.045, -.02), (-.045, .035)]
    f_ = [bm.verts.new((x, -.017, z)) for x, z in pts]; g_ = [bm.verts.new((x, .017, z)) for x, z in pts]; bm.faces.new(f_); bm.faces.new(g_[::-1]); [bm.faces.new((f_[i], g_[i], g_[(i + 1) % len(pts)], f_[(i + 1) % len(pts)])) for i in range(len(pts))]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    j = T.mesh_obj(name + "j", bm, m, "noline", smooth=False); j.location = (0, 0, L * .22 + L / 2 + .07); A(e, j, .008); return e
_ms = _iu.spec_from_file_location  # hard hat from the manhole Short (only this function is needed)
import ast
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "manhole", "common.py")).read()
for _n in ast.parse(_src).body:
    if isinstance(_n, ast.FunctionDef) and _n.name == "hard_hat": exec(ast.get_source_segment(_src, _n), globals())
def boss(name="en", seed=4): a = Act(Char(name, shirt="#2f7fe0", hair="#5a3a26", hair_style="none", moustache=True), seed); hard_hat(a.ch, "#ffcf33"); tie(a.ch, "#e2332f"); return a          # engineer with the plans
def mate(name="e2", seed=11): a = Act(Char(name, shirt="#2fa36a", hair="#5a3a26", hair_style="none"), seed); hard_hat(a.ch, "#ff7a2e"); return a                                          # engineer with the spanner
def caretaker(name="ct", seed=9):
    """somebody else: dungarees, mustard shirt, green cap, grey moustache"""
    a = Act(Char(name, shirt="#f0a92e", hair="#b9b4c6", hair_style="none", moustache=True), seed); wear(a.ch, tiny=False, belt="#2a4a8f"); apron(a.ch, "#3f74c9"); peak_cap(a.ch, "#2f9a63", "#1f6b48", "#174a35", brass=False); return a
def crowd():
    """five people of the old office tower"""
    a = Act(Char("c1", shirt="#d8433f", hair="#2b211e", hair_style="none", moustache=True), 3); bowler(a.ch, "#4a3a72", "#ffd23f"); tie(a.ch, "#fff3cf", bow=True)
    b = Act(Char("c2", shirt="#e85a9a", hair="#d9843a", hair_style="none"), 8); felt_hat(b.ch, "#2fa39a", "#ffd23f", feather="#ffd23f")
    c = Act(Char("c3", shirt="#2f8fd0", hair="#7a3f22", scale=.80), 12); tie(c.ch, "#ffb52e")
    d = Act(Char("c4", shirt="#6fae3a", hair="#5a3a26", hair_style="none"), 17); felt_hat(d.ch, "#8a5a3a", "#e2332f")
    e = Act(Char("c5", shirt="#f0a92e", hair="#b9b4c6", hair_style="none"), 23); bowler(e.ch, "#2f4a6b", "#e85a9a"); tie(e.ch, "#7a3f8f"); return [a, b, c, d, e]
