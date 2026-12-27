# "Ketchup was once sold as medicine" in the Blender look: the ketchup bottle, tomatoes, giant pills, folding stalls, the horse, the cast. Import after setting BLIGHT.
# (called mkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
# Everything is in "noline" with its own ink hull, so the line pass stays off and no line can blink.
import os, sys, ast
_M = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_M, "..", "playdoh3d")); sys.path.insert(1, os.path.join(_M, "..", "barber3d"))
import look as _LK
_LK.PRESETS["ohio"] = dict(top="#1f78e0", mid="#6cc0ff", hor="#fff0c8", gnd="#c89a70", sun=(.28, .66, -.80), col="#fff0cc", tint=(1.06, 1.0, .90), k=1.)
_LK.PRESETS["fair"] = dict(top="#4a58d0", mid="#ff9a72", hor="#ffe08a", gnd="#b87a68", sun=(-.30, .68, -.74), col="#ffdca0", tint=(1.10, .98, .82), k=1.)
_LK.PRESETS["shop"] = dict(top="#1c2468", mid="#5a3f98", hor="#ff8a6a", gnd="#3a2a58", sun=(.50, .72, -.60), col="#ffd89a", tint=(1.10, .97, .80), k=1.)
_LK.PRESETS["harbour"] = dict(top="#0f5a7a", mid="#1fa0a0", hor="#ffb25a", gnd="#2a5060", sun=(.60, .62, -.58), col="#ffe0a8", tint=(1.08, .99, .84), k=1.)
_LK.PRESETS["gallery"] = dict(top="#3a1f70", mid="#6a3fb0", hor="#9a6ae0", gnd="#40286a", sun=(.52, .74, -.62), col="#fff0d4", tint=(1.05, 1., .92), k=1.)
_LK.PRESETS["diner"] = dict(top="#2f9ae8", mid="#8adcff", hor="#e8fbff", gnd="#8aa0b0", sun=(.52, .72, -.62), col="#fff2d8", tint=(1.05, 1., .92), k=1.)
from dkit import *
from dkit import _em, _hull, _cyl, _add, _tor, _solid
import dkit as _DK
N = TOT = 1278; INKF = INKT
def grab(path, *names):
    """take functions / classes out of another Short without running it (into this module)"""
    src = open(os.path.join(_M, "..", path)).read()
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names: exec(compile(ast.get_source_segment(src, n), path, "exec"), globals())
grab("pencap3d/kit.py", "coat"); grab("trafficlight/scene_london.py", "sm", "par", "rhull", "melt", "Horse")
KETM = mk("ket", "#ee2a1e", shade=(.66, .40, .60), gloss=.55); KETB = T.flat("kt_redfull", "#e0241c"); CRE = mk("kcream", "#fff4dc", shade=(.80, .72, .84)); GRN = mk("kgreen", "#3db14c", shade=(.52, .56, .72), gloss=.35); GRN2 = mk("kgreen2", "#2c8f42", shade=(.52, .56, .72)); SILV = mk("ksilv", "#dfe8f4", shade=(.62, .62, .82), gloss=.8); NAVY = mk("knavy", "#3a3f8c", shade=(.60, .56, .80), gloss=.2)
WOODK = mk("kwood", "#b8733c", shade=(.62, .48, .64)); WOODL = mk("kwoodl", "#e0a860", shade=(.68, .52, .62)); WOODD = mk("kwoodd", "#8a4f34", shade=(.60, .48, .68))
# ================================================================ the ketchup bottle
KP = [(0, 0), (.185, 0), (.222, .010), (.240, .035), (.247, .08), (.250, .16), (.252, .28), (.251, .38), (.246, .45), (.236, .505), (.218, .55), (.190, .592), (.158, .628), (.132, .655), (.118, .675), (.118, .70), (0, .70)]
def krad(z): z = max(.012, min(.70, z)); return float(np.interp(z, [p[1] for p in KP[2:-1]], [p[0] for p in KP[2:-1]]))
def kfront(x, z): r = krad(z); return -math.sqrt(max(1e-4, r * r - x * x))
def roundrows(w, z0, z1, r, n=7):
    """rows (x0, x1, z) of a rounded rectangle, for patch()"""
    out = []
    for i in range(n + 1): a = math.pi / 2 * i / n; x = w - r + r * math.sin(a); out.append((-x, x, z1 - r + r * math.cos(a)))
    k = 8; out += [(-w, w, lerp(z1 - r, z0 + r, i / k)) for i in range(1, k)]
    for i in range(n + 1): a = math.pi / 2 * i / n; x = w - r + r * math.cos(a); out.append((-x, x, z0 + r - r * math.sin(a)))
    return out
class Ketch:
    """walking ketchup bottle, root at its feet, 1.13 m high (k = 1). pose(): hands aL / aR are world points (Vector) or local tuples; nod, tilt = lean of the body (rad), turn = its yaw (deg)"""
    AL, LL, LEG = .245, .125, .215
    def __init__(s, name="kb", mirror=True, steth=True, gown=False, seed=3):
        s.n, s.seed = name, seed; s.root = _em(name); s.b = _em(name + "_c"); s.b.parent = s.root; n = name; b = s.b; s.steth, s.mirror = steth, mirror
        o = lathe(n + "bd", KP, KETM, "noline", 64, smooth=True); A(b, o, .0125)
        lb = patch(n + "lb", roundrows(.205, .050, .540, .085), kfront, .007, CRE, n=22); lb.parent = b; _hull(lb, .0055, taper=0); lb.visible_shadow = False
        s._face(n)
        # sticker: little tomato under the face
        s.st = _em(n + "stk"); s.st.parent = b; s.st.location = (0, -krad(.125) - .016, .125); q = T.ell(n + "sa", (.034, .010, .029), (0, 0, 0), KETM, c="noline", seg=22, rings=12); A(s.st, q, .0055); q = star(n + "sb", "#3db14c"); q.scale = (.018,) * 3; q.location = (0, -.010, .025); q.parent = s.st; q.visible_shadow = False
        # screw cap like a tomato stalk, with the spout
        s.cap = _em(n + "cp"); s.cap.parent = b; A(s.cap, lathe(n + "c0", [(0, .672), (.150, .672), (.158, .682), (.158, .735), (.148, .752), (.075, .775), (.058, .800), (.030, .905), (.026, .925), (.018, .930), (0, .930)], GRN, "noline", 40, smooth=False), .0105)
        for i in range(14): a = TAU * i / 14; q = box(f"{n}cr{i}", .014, .018, .052, (.158 * math.cos(a), .158 * math.sin(a), .708), GRN2, .004); q.rotation_euler = (0, 0, a + math.pi / 2); A(s.cap, q, .0035)
        for i in range(6):      # sepals falling over the shoulder
            a = TAU * (i + .5) / 6; bm = T.bm_sphere(1, 14, 10)
            for v in bm.verts: t = (v.co.z + 1) / 2; w = .046 * math.sin(math.pi * min(1, .20 + .80 * t)) ** .8; r0 = lerp(.120, .216, t); z = lerp(.690, .600, t ** 1.4); v.co = V((r0 + .012 * v.co.x, w * v.co.y, z + .016 * v.co.x * 1.0 + .012))
            q = T.mesh_obj(f"{n}sp{i}", bm, GRN, "noline"); q.rotation_euler = (0, 0, a - math.pi / 2); A(s.cap, q, .006)
        # head mirror: band round the shoulder, silver disc in front
        s.mir = _em(n + "mir"); s.mir.parent = b; A(s.mir, lathe(n + "mb", [(krad(.552) + .004, .548), (krad(.552) + .017, .552), (krad(.582) + .017, .586), (krad(.582) + .004, .590)], NAVY, "noline", 56), .005); d = _em(n + "md"); d.parent = s.mir; d.location = (0, -.262, .600); d.rotation_euler = (math.pi / 2 - .20, 0, 0); s.disc = d
        A(d, lathe(n + "m0", [(0, .004), (.030, .006), (.068, .020), (.078, .024), (.082, .016), (.074, -.006), (.03, -.018), (0, -.02)], SILV, "noline", 40, smooth=True), .0075); q = _cyl(n + "m1", .015, .020, (0, 0, .012), INKT); q.parent = d
        # stethoscope: over the shoulders, down beside the label, round metal piece in front
        s.ste = _em(n + "ste"); s.ste.parent = b
        def on_(a, z, off=.013): r = krad(z) + off; return V((r * math.sin(a), -r * math.cos(a), z))
        side = lambda q: [on_(q * a, z) for a, z in ((2.6, .575), (2.1, .572), (1.6, .54), (1.25, .47), (1.12, .38), (1.08, .28), (1.02, .18), (.86, .10), (.62, .062), (.42, .052))]
        P_ = side(1) + side(-1)[::-1]; Q = []
        for i in range(len(P_) - 1):
            p0, p1, p2, p3 = P_[max(0, i - 1)], P_[i], P_[i + 1], P_[min(len(P_) - 1, i + 2)]
            Q += [.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3) for t in (0, .25, .5, .75)]
        s.tb = tubeobj(n + "tb", Q + [P_[-1]], .0125, NAVY, .0055, s.ste, 10); s.pc = _em(n + "pc"); s.pc.parent = s.ste; s.pc.location = (.0, -krad(.05) - .022, .050); A(s.pc, _cyl(n + "p0", .040, .022, (0, 0, 0), SILV, X90), .0065); A(s.pc, _cyl(n + "p1", .024, .012, (0, -.016, 0), GOLD, X90), .004)
        # graduation hat
        s.grad = None
        if gown:
            g = s.grad = _em(n + "gr"); g.parent = b; m = mk("kgown", "#4a35b0", shade=(.58, .52, .78), gloss=.2); A(g, lathe(n + "g0", [(0, .60), (.200, .585), (.208, .60), (.170, .70), (0, .71)], m, "noline", 44, smooth=True), .009); q = box(n + "g1", .46, .46, .030, (0, 0, .725), m, .008); q.rotation_euler = (0, 0, D2(38)); A(g, q, .011); A(g, T.ell(n + "g2", (.022,) * 3, (0, 0, .748), GOLD, c="noline", seg=14, rings=8), .005)
            s.tas = _em(n + "g3"); s.tas.parent = g; s.tas.location = (.255, -.145, .745); A(s.tas, tubeobj(n + "g4", [V((0, 0, 0)), V((.012, -.012, -.05)), V((.014, -.014, -.13))], .0085, GOLD, 0), .005); A(s.tas, lathe(n + "g5", [(0, -.12), (.016, -.125), (.028, -.21), (0, -.215)], GOLD, "noline", 14, smooth=True), .005); g2 = tubeobj(n + "g6", [V((0, 0, .748)), V((.13, -.075, .748)), V((.255, -.145, .748))], .0085, GOLD, .005, g)
        s.seg = []; s.dot = []
        for i in range(8): q = T.mesh_obj(f"{n}_s{i}", T.bm_cyl(1, 1, 12), INKT, "noline"); q.parent = s.root; s.seg.append(q)
        for i in range(8): q = T.ell(f"{n}_h{i}", ((.031,) * 3, (.0145,) * 3, (.040, .062, .025), (.0145,) * 3)[i // 2], (0, 0, 0), INKT, c="noline", seg=16, rings=10); q.parent = s.root; s.dot.append(q)
        s.glove = []
    def _face(s, n):
        m = T.decal_mat(n + "_fm", os.path.join(C.FACES, "smile_0_1.png")); bm = bmesh.new(); k = 34; uvl = bm.loops.layers.uv.new(); G = {}; W_, H_, z0 = .272, .256, .322
        for i in range(k + 1):
            for j in range(k + 1):
                u, w = -1 + 2 * i / k, -1 + 2 * j / k
                if u * u + w * w > .62: continue
                x, z = u * W_, z0 + w * H_; G[i, j] = (bm.verts.new((x, kfront(x, z) - .013, z)), (u + 1) / 2, (w + 1) / 2)
        for i in range(k):
            for j in range(k):
                ks = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                if all(q in G for q in ks):
                    f = bm.faces.new([G[q][0] for q in ks])
                    for lp, q in zip(f.loops, ks): lp[uvl].uv = (G[q][1], G[q][2])
        o = T.mesh_obj(n + "_face", bm, m, "noline"); o.parent = s.b; o.visible_shadow = False; s.face = m.node_tree.nodes["face"]
    def set(s, ex, bl=0, look=0): s.face.image = bpy.data.images.load(os.path.join(C.FACES, f"{ex}_{int(bl)}_{int(look) + 1}.png"), check_existing=True)
    def hide(s): s.root.location = (0, 0, -30)
    def pose(s, f, x, y, yaw=0, ex="smile", z=0., aL=None, aR=None, legs=None, sq=1., tilt=0., nod=0., turn=0., bob=0., look=0, nb=False, k=1., leg=None, rx=0., ry=0., pol=None, wide=1.):
        s.root.location = (x, y, z); s.root.rotation_euler = (rx, ry, D2(yaw)); s.root.scale = (k,) * 3; lg = s.LEG if leg is None else leg
        s.set(ex, blink(f, s.seed, nb or ex in ("shock", "grin", "laugh", "pained", "happy", "ck_strain", "rm_dead")), look); zc = lg + bob + .004 * math.sin(f * .09 + s.seed); w = sq ** -.5; s.zc, s.wd = zc, w
        s.b.location = (0, 0, zc); s.b.rotation_euler = (nod, tilt, D2(turn)); s.b.scale = (w * wide, w, sq); on(s.ste, s.steth); on(s.mir, s.mirror)
        if s.grad: on(s.cap, 0)
        bpy.context.view_layer.update(); inv = s.root.matrix_world.inverted(); B = Matrix.Translation(s.b.location) @ s.b.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((w * wide, w, sq, 1))
        L_ = legs or ((.095, 0, 0), (-.095, 0, 0))
        for i, (sx, a) in enumerate(((1, aL), (-1, aR))):
            sh = B @ V((sx * .243, -.02, .335)); h = (inv @ a) if isinstance(a, V) else V(a) if a is not None else V((sx * (.335 * w), -.07, zc + .10)); pv = V(pol[i]) if pol and pol[i] else V((sx * .45, .20, -.25)); e, h = Char.ik(sh, h, s.AL, s.AL, sh + pv)
            T.stick(s.seg[i * 2], sh, e, .0145); T.stick(s.seg[i * 2 + 1], e, h, .0145); s.dot[i].location = h; s.dot[2 + i].location = e
        for i, sx in enumerate((1, -1)):
            hp = B @ V((sx * .095, 0, .012)); ft = V(L_[i]); fp = ft + V((0, 0, .022)); kn, fp = Char.ik(hp, fp, s.LL, s.LL, hp + V((sx * .15, -.6, -.1))); T.stick(s.seg[4 + i * 2], hp, kn, .0150); T.stick(s.seg[5 + i * 2], kn, fp, .0150); s.dot[4 + i].location = fp + V((0, -.024, -.010)); s.dot[4 + i].rotation_euler = (0, 0, -sx * .3); s.dot[6 + i].location = kn
        bpy.context.view_layer.update()
    def hand(s, side): return s.root.matrix_world @ s.dot[0 if side == "L" else 1].location
    def w(s, p): return s.b.matrix_world @ V(p)
    def tip(s): return s.b.matrix_world @ V((0, 0, .93))
    def walk(s, f, x, y, yaw, d, m=1., st=.15, k=1., **kw):
        """d = metres walked so far; feet stay planted"""
        ph = d / k / (2 * st); lg = [tuple(V(b).lerp(V((q[0] / .075 * .095, q[1], q[2])), m)) for q, b in zip(walk_feet(ph, st, .05), ((.095, 0, 0), (-.095, 0, 0)))]; a = .10 * math.sin(ph * TAU) * m; z = kw.pop("zz", .30)
        kw.setdefault("aL", (.335, -.05 - a, z)); kw.setdefault("aR", (-.335, -.05 + a, z)); s.pose(f, x, y, yaw, k=k, legs=lg, bob=.012 * abs(math.sin(ph * TAU)) * m, tilt=kw.pop("tilt", 0) + .06 * math.sin(ph * TAU) * m, **kw)
# ================================================================ spoon, blobs, tomatoes
def spoon(name, k=1.):
    """root = the end of the handle; handle along +x, bowl open to +z round (.40, 0, 0)"""
    e = _em(name); A(e, tubeobj(name + "h", [V((-.03, 0, 0)), V((.12, 0, .004)), V((.24, 0, .010)), V((.31, 0, .012))], .0125, SILV, 0), .006); o = lathe(name + "b", [(0, -.052), (.045, -.046), (.080, -.022), (.097, .012), (.104, .014), (.104, .006), (.090, -.026), (.050, -.056), (0, -.063)], SILV, "noline", 40, smooth=True); o.location = (.40, 0, 0); o.scale = (1.12, 1, 1); A(e, o, .007); e.scale = (k,) * 3; return e
_TM = {}
def _tomato_me():
    if _TM: return
    bm = T.bm_sphere(1, 32, 20)
    for v in bm.verts:
        x, y, z = v.co; a = math.atan2(y, x); h = math.hypot(x, y); q = 1 + .055 * math.cos(6 * a) * h * (.4 + .6 * max(0, z)); zz = z * .82 - .16 * math.exp(-(h / .26) ** 2) * (z > 0) + .05 * math.exp(-(h / .2) ** 2) * (z < 0); v.co = V((x * q, y * q, zz))
    o = T.mesh_obj("_tmt", bm, KETM, "noline"); h = _hull(o, .058, taper=0)
    P_ = []
    for i in range(6):
        a = TAU * i / 6 + .2; b = T.bm_sphere(1, 10, 8)
        for v in b.verts: t = (v.co.x + 1) / 2; w = .13 * math.sin(math.pi * min(1, .25 + .75 * t)); L = .03 + .60 * t; z = .69 + .10 * math.sin(2.6 * t) - .10 * t * t + .028 * v.co.z; X, Y = L, w * v.co.y; v.co = V((X * math.cos(a) - Y * math.sin(a), X * math.sin(a) + Y * math.cos(a), z))
        P_.append(b)
    s_ = T.bm_cyl(.055, .30, 10); s_.transform(Matrix.Translation((0, 0, .84))); P_.append(s_); c = merged("_tmc", P_, GRN, "noline"); hc = _hull(c, .038, taper=0); _TM.update(b=o.data, bi=h.data, c=c.data, ci=hc.data); [bpy.data.objects.remove(q) for q in (h, hc, o, c)]
def tomato(name, r=.12):
    """tomato, root in its middle; all share one mesh. Its scale is its radius"""
    _tomato_me(); e = _em(name)
    for k, me in _TM.items(): o = bpy.data.objects.new(f"{name}_{k}", me); T.link(o, "noline"); o.parent = e; o.visible_shadow = k in "bc"
    e.scale = (r,) * 3; e.rotation_mode = "QUATERNION"; return e
def roll_q(fn, f, f0, r, step=1.):
    """turning of a ball of radius r that rolls along fn(f) since frame f0"""
    q = Quaternion(); t = f0; p = V(fn(t))
    while t < f - 1e-6:
        t2 = min(f, t + step); p2 = V(fn(t2)); d = p2 - p; d.z = 0
        if d.length > 1e-7: q = Quaternion(V((0, 0, 1)).cross(d).normalized(), d.length / r) @ q
        t, p = t2, p2
    return q
from mathutils import Quaternion
def spinq(ax, a, q=None): r = Quaternion(V(ax).normalized(), a); return r @ q if q else r
def arc(a, b, h, u): p = V(a).lerp(V(b), u); p.z += 4 * h * u * (1 - u); return p
# ================================================================ giant pills: red ball with a cream belt
PILLM = mk("pill", "#ff3440", shade=(.70, .42, .64), gloss=.85); PILLB = mk("pillb", "#fff0d0", shade=(.80, .70, .82), gloss=.3); PILLI = mk("pilli", "#ffd9c0", shade=(.70, .56, .72)); _PL = {}
def _pill_me():
    if _PL: return
    o = T.ell("_pl", (1, 1, 1), (0, 0, 0), PILLM, c="noline", seg=36, rings=20); h = _hull(o, .058, taper=0); b = lathe("_plb", [(.98, -.13), (1.045, -.10), (1.045, .10), (.98, .13)], PILLB, "noline", 44); hb_ = _hull(b, .030, taper=0); _PL.update(b=o.data, bi=h.data, r=b.data, ri=hb_.data); [bpy.data.objects.remove(q) for q in (h, hb_, o, b)]
def pill(name, r=.12):
    _pill_me(); e = _em(name)
    for k, me in _PL.items(): o = bpy.data.objects.new(f"{name}_{k}", me); T.link(o, "noline"); o.parent = e; o.visible_shadow = k == "b"
    e.scale = (r,) * 3; return e
def pillheap(name, pts, par=None, seed=1, ol=.055):
    """many pills in one object: pts = (x, y, z, r)"""
    R = random.Random(seed); bm = bmesh.new()
    for x, y, z, r in pts:
        M_ = Matrix.Translation((x, y, z)) @ Euler((R.uniform(-.9, .9), R.uniform(-.9, .9), 0)).to_matrix().to_4x4() @ Matrix.Diagonal((r, r, r, 1))
        for k, b in enumerate((T.bm_sphere(1, 20, 12), None)):
            if b is None:
                P_ = [(.97, -.14), (1.05, -.10), (1.05, .10), (.97, .14)]; G = [[bm.verts.new(M_ @ V((q * math.cos(TAU * i / 24), q * math.sin(TAU * i / 24), zz))) for q, zz in P_] for i in range(24)]
                for i in range(24):
                    for j in range(3): fc = bm.faces.new((G[i][j], G[(i + 1) % 24][j], G[(i + 1) % 24][j + 1], G[i][j + 1])); fc.material_index = 1; fc.smooth = True
            else:
                vm = {v: bm.verts.new(M_ @ v.co) for v in b.verts}
                for fc in b.faces: g = bm.faces.new([vm[v] for v in fc.verts]); g.smooth = True
                b.free()
    o = T.mesh_obj(name, bm, [PILLM, PILLB], "noline"); _hull(o, ol * pts[0][3], taper=0); o.parent = par; return o
def tower(n, r, base=(0, 0, 0)):
    """pyramid of balls: n on each side at the bottom, 3-sided layers"""
    out = []; x0, y0, z0 = base
    for l in range(n):
        m = n - l
        for i in range(m):
            for j in range(m - i): out.append((x0 + r * 2.0 * (i + j / 2 - (m - 1) / 2 + 0) , y0 + r * 1.74 * (j - (m - 1) / 3), z0 + r + l * r * 1.64, r))
    return out
class HalfPill:
    """two hollow halves; open(u, axis) lifts the top half off. root in the middle"""
    def __init__(s, name, r=.15):
        s.root = _em(name); s.r = r; s.h = []
        for q in (-1, 1):
            e = _em(f"{name}{q}"); e.parent = s.root; P_ = [(r * math.cos(a), q * r * math.sin(a)) for a in [math.pi / 2 * (1 - i / 14) for i in range(15)]]; o = lathe(f"{name}o{q}", P_ + [(r * .90, 0), (r * .82, q * r * .36), (r * .50, q * r * .72), (0, q * r * .86)], PILLM, "noline", 44, smooth=True); o.data.materials.append(PILLI)
            for p in o.data.polygons:
                c = p.center; p.material_index = 1 if c.length < r * .955 else 0
            A(e, o, .009); A(e, lathe(f"{name}b{q}", [(r * .99, q * .002), (r * 1.045, q * .002), (r * 1.045, q * r * .10), (r * .985, q * r * .13)], PILLB, "noline", 44), .004); s.h.append(e)
    def open(s, lift=0., tip=0.): s.h[0].location = (0, 0, 0); s.h[1].location = (tip * .10, 0, lift); s.h[1].rotation_euler = (0, tip, 0)
# ================================================================ folding stalls
def awn_mesh(name, w, d, drop, cols, ol=.010, lip=.13, n=8):
    """striped sloping cloth roof with a scalloped lip; back edge at y = 0, front at y = -d"""
    ms = [mk("aw" + c[1:], c, shade=(.68, .54, .74)) for c in cols]; bm = bmesh.new(); m = 6
    for i in range(n):
        x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; top = [(0, 0), (-d * .5, -drop * .42), (-d, -drop)]; rows = [[bm.verts.new((lerp(x0, x1, q / m), y, z)) for q in range(m + 1)] for y, z in top]; rows.append([bm.verts.new((lerp(x0, x1, q / m), -d - .015, -drop - lip * (.35 + .65 * math.sin(math.pi * q / m)))) for q in range(m + 1)])
        for a, b in zip(rows, rows[1:]):
            for q in range(m): fc = bm.faces.new((a[q], a[q + 1], b[q + 1], b[q])); fc.material_index = i % 2
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, ms, "noline", smooth=False); _solid(o, .02); _hull(o, ol, taper=0); return o
class Stall:
    """striped stand, front to -y, 1.25 wide; pop(k) springs up from flat, fold(u) falls flat again"""
    def __init__(s, name, cols=("#ff4a4a", "#fff4dc"), body="#2f9ad8", pic_=None, w=1.25, heap=5, pr=.060, sign=True):
        e = s.root = _em(name); s.b = _em(name + "b"); s.b.parent = e; b = s.b; m = mk("st" + body[1:], body); s.w = w; n = name
        ib(n + "c", w, .50, .60, (0, 0, .30), m, .012, .010, b); ib(n + "t", w + .12, .62, .055, (0, -.02, .625), WOODL, .012, .009, b); s.top = .655
        for i in range(4): ib(f"{n}p{i}", w / 4 - .055, .030, .44, (-w / 2 + w * (i + .5) / 4, -.255, .31), CRE if i % 2 else mk("st2" + cols[0][1:], cols[0]), .010, .006, b)
        s.up = _em(n + "u"); s.up.parent = b
        for x in (-1, 1): ir(f"{n}q{x}", (x * (w / 2 - .02), .20, .55), (x * (w / 2 - .02), .20, 1.78), .024, WOODK, .007, s.up); ir(f"{n}r{x}", (x * (w / 2 - .02), -.33, .60), (x * (w / 2 - .02), -.33, 1.50), .020, WOODK, .007, s.up)
        a = awn_mesh(n + "a", w + .22, .78, .32, cols); a.location = (0, .24, 1.82); a.parent = s.up
        if sign: s.sg = _em(n + "sg"); s.sg.parent = s.up; s.sg.location = (0, .10, 2.03); ib(n + "sb", .62, .05, .40, (0, 0, 0), mk("stg", "#ffc93a", gloss=.3), .02, .010, s.sg); picture(n + "sp", pic_ or pill_pic(), .53, .31, (0, -.034, 0), s.sg); [ir(f"{n}sl{x}", (x * .2, 0, -.32), (x * .2, 0, -.18), .016, WOODK, .006, s.sg) for x in (-1, 1)]
        s.hp = _em(n + "hp"); s.hp.parent = b
        if heap: pillheap(n + "h", tower(heap, pr, (0, -.02, .653)), s.hp, len(name))
        s.pop(1)
    def at(s, x, y, yaw=0, z=0.): s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, D2(yaw)); return s
    def pop(s, k, lean=0.): on(s.root, k > .02); k = max(k, .02); s.b.scale = (lerp(1.25, 1, min(k, 1.4)), 1, k); s.b.rotation_euler = (0, lean, 0); s.up.location = (0, 0, 0); s.up.rotation_euler = (0, 0, 0)
    def fold(s, u, side=1):
        """0 = standing .. 1 = flat pile of boards"""
        a = ss(clamp(u / .42)); b = clamp((u - .30) / .70); b = b * b * (3 - 2 * b); s.up.rotation_euler = (.0, side * .16 * math.sin(math.pi * clamp(u / .8)), 0); s.up.location = (0, 0, -.10 * a); s.b.scale = (1 + .10 * b, 1 + .10 * b, max(.055, 1 - .945 * b)); s.b.rotation_euler = (0, side * .10 * math.sin(math.pi * u), 0); on(s.hp, u < .30)
    def wp(s, p): bpy.context.view_layer.update(); return s.b.matrix_world @ V(p)
def pill_pic():
    def dr(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#fff4dc"); I = "#2a1630"
        for x, r, y in ((.5, .33, .52), (.18, .19, .62), (.82, .19, .62)): R_ = r * h; X, Y = x * w, y * h; d.ellipse((X - R_ - 8, Y - R_ - 8, X + R_ + 8, Y + R_ + 8), fill=I); d.ellipse((X - R_, Y - R_, X + R_, Y + R_), fill="#ff3440"); d.rectangle((X - R_, Y - R_ * .16, X + R_, Y + R_ * .16), fill="#fff0d0"); d.ellipse((X - R_ * .62, Y - R_ * .72, X - R_ * .22, Y - R_ * .38), fill="#ffb0b0")
    return tex("kt_pillpic", (680, 400), dr)
def tom_pic(name="kt_tompic", bg="#fff4dc"):
    def dr(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=bg); X, Y, R_ = w / 2, h * .56, h * .34; d.ellipse((X - R_ * 1.12 - 9, Y - R_ - 9, X + R_ * 1.12 + 9, Y + R_ + 9), fill="#2a1630"); d.ellipse((X - R_ * 1.12, Y - R_, X + R_ * 1.12, Y + R_), fill="#ee2a1e")
        for i in range(5): a = -math.pi / 2 + (i - 2) * .75; d.polygon([(X, Y - R_ * .95 + 8), (X + R_ * .75 * math.cos(a) - 14, Y - R_ * .9 + R_ * .5 * math.sin(a) * .6 + 18), (X + R_ * .75 * math.cos(a) + 14, Y - R_ * .9 + R_ * .5 * math.sin(a) * .6 + 26)], fill="#3db14c")
        d.ellipse((X - R_ * .70, Y - R_ * .55, X - R_ * .35, Y - R_ * .15), fill="#ff9a90")
    return tex(name, (640, 480), dr)
# ================================================================ dust, curtain, tumbleweed
def puffs(name, n=6, col="#fff0d8"): return [puffball(f"{name}{i}", [(0, 0, 0, .6), (.45, .1, -.08, .42), (-.42, 0, -.06, .44), (.05, -.1, .35, .42)], mk("puff" + col[1:], col, shade=(.80, .72, .86)), .09, 1., 14) for i in range(n)]
def puff(PF, f, f0, c, r=.4, s=.16, life=15, up=.25):
    """ring of dust at the ground round c; call after hiding all"""
    for i, o in enumerate(PF):
        u = (f - f0 - (i % 2)) / life
        if 0 <= u < 1: a = TAU * (i + .35) / len(PF); q = r * (.5 + .9 * eo(u, 2)); o.location = V(c) + V((q * math.cos(a), q * .5 * math.sin(a), up * u + .05)); show(o, s * math.sin(math.pi * u ** .6)); o.rotation_euler = (0, i, u)
        elif PF and u < 0 or u >= 1: pass
def nopuff(*G): [show(o, 0) for g in G for o in g]
VEL = mk("kvel", "#d8283a", shade=(.52, .40, .68), gloss=.12)
class Curtain:
    """two stage curtains at y; set(k): 0 = shut, 1 = open. Each half is a fold mesh that gathers"""
    def __init__(s, name, w, h, y, z0=0., mat=None, gold=True, n=9):
        s.w, s.h, s.y, s.z0, s.k = w, h, y, z0, n * 12; s.Z = np.linspace(0, 1, 9); F_ = [(j * (s.k + 1) + i, j * (s.k + 1) + i + 1, (j + 1) * (s.k + 1) + i + 1, (j + 1) * (s.k + 1) + i) for j in range(8) for i in range(s.k)]; s.o = []; s.nf = n
        for q in (-1, 1): sk = Skin(f"{name}{q}", (s.k + 1) * 9, F_ if q > 0 else [t[::-1] for t in F_], mat or VEL, .011); s.o.append((q, sk))
    def set(s, k, f=0., lo=.13):
        for q, sk in s.o:
            u = np.linspace(0, 1, s.k + 1); co = []
            for z in s.Z:
                wd = s.w / 2 * lerp(1.055, lo, k); wv = .012 * math.sin(f * .13 + z * 4) * (1 - z); x = s.w / 2 * 1.03 - u * (wd + wv); amp = lerp(.050, .10, k) * (1.15 - .25 * z); co.append(np.stack([q * x, s.y + q * .035 * (1 - k) + amp * np.cos(u * TAU * s.nf) + .02 * k, np.full(s.k + 1, s.z0 + s.h * z)], 1))
            sk.set(np.concatenate(co))
def tumble(name, r=.26):
    e = _em(name); m = mk("tumb", "#d89a4a", shade=(.62, .48, .62)); R = random.Random(5); b = T.ell(name + "c", (r * .62,) * 3, (0, 0, 0), mk("tumb2", "#a86a38", shade=(.6, .46, .62)), c="noline", seg=20, rings=12); A(e, b, .008)
    for i in range(9): ax = V((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(); o = torus(f"{name}{i}", r * R.uniform(.72, .98), .011, (0, 0, 0), ax.to_track_quat("Z", "Y").to_euler(), m, c="noline", seg=26, rs=6); A(e, o, .006)
    return e
# ================================================================ the horse
class Nag(Horse):
    """cart horse with big doubtful eyes on top of its head, straw hat; heads to +x"""
    def __init__(s, n, root, col="#c98a5a", mane="#5a3040"):
        super().__init__(n, root, 0, 0, col, mane); [setattr(o, "hide_render", True) for o in [q for q in s.h.children_recursive] if any(o.name.startswith(n + t) for t in ("e-1", "e1", "p-1", "p1"))]
        s.ey = []; H_ = mk("nagh", col, shade=(.56, .50, .74))
        for q in (-1, 1): e = _em(f"{n}E{q}"); e.parent = s.h; e.location = (.115, q * .072, .125); A(e, T.ell(f"{n}Ew{q}", (.062, .060, .072), (0, 0, 0), WHTF, c="noline", seg=22, rings=14), .009); p = T.ell(f"{n}Ep{q}", (.014, .026, .032), (.055, 0, 0), INKT, c="noline", seg=16, rings=10); p.parent = e; l = T.ell(f"{n}El{q}", (.068, .066, .078), (0, 0, 0), H_, c="noline", seg=22, rings=14); bm = bmesh.new(); bm.from_mesh(l.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, -1), clear_outer=True); bm.to_mesh(l.data); bm.free(); lp = _em(f"{n}EL{q}"); lp.parent = e; A(lp, l, .008); s.ey.append((q, e, p, lp))
        s.mo = tubeobj(n + "mo", [V((.395, .062, -.115)), V((.405, .03, -.122)), V((.408, 0, -.118)), V((.405, -.03, -.122)), V((.395, -.062, -.115))], .0065, INKT, 0, s.h)
    def look(s, side=0., up=0., lid=.35, tilt=0.):
        """side -1 .. 1 = to -y .. +y; lid 0 open .. 1 shut"""
        for q, e, p, lp in s.ey: a = side * .75; p.location = (.054 * math.cos(a) * math.cos(up), .052 * math.sin(a), .060 * math.sin(up)); p.rotation_euler = (0, 0, a); lp.rotation_euler = (0, lerp(-1.15, .75, lid), 0) ; lp.rotation_euler = (q * tilt, lerp(-1.15, .75, lid), 0)
# ================================================================ cast (same clothes in every scene)
def doctor(name="dc"):
    """travelling doctor of the 1830s: invented, no name"""
    a = Act(Char(name, shirt="#3a4fb8", hair="#8a4a26", hair_style="none"), 4); top_hat(a.ch, "#4a2f86", "#ffc23a"); walrus(a.ch, "#8a4a26"); tie(a.ch, "#ff4a4a", bow=True); return a
def belly(name="bl"): a = Act(Char(name, shirt="#ffa62e", hair="#5a2f22", hair_style="none"), 7); plump(a.ch, 1.35); felt_hat(a.ch, "#f2d68a", "#2f8f6a"); return a
def nothungry(name="nh"): a = Act(Char(name, shirt="#22a88f", hair="#d86a2c"), 11); bun(a.ch, "#d86a2c"); skirt(a.ch, "#22a88f"); return a
def clerk(name="cl"): a = Act(Char(name, shirt="#ff6a8a", hair="#2f2a3c"), 9); apron(a.ch, "#fff8ea"); glasses(a.ch, "#3a2f8c"); return a
def hawker(i, name):
    """the other sellers"""
    c = (("#e8413a", "#2b2430", 1), ("#8a4fe0", "#c8642a", 0), ("#2fa85a", "#3a2a30", 1), ("#ff8a1f", "#e0b040", 0))[i % 4]; a = Act(Char(name, shirt=c[0], hair=c[1], hair_style="none", moustache=bool(c[2])), 5 + 6 * i); (bowler if i % 2 == 0 else felt_hat)(a.ch, ("#3a2f6a", "#ffd23f", "#8a3a2a", "#3f7fd8")[i % 4], ("#ffc23a", "#e2332f", "#fff0c8", "#fff0c8")[i % 4]); braces(a.ch, "#fff0c8"); return a
TF_ = (("#4f8fe8", "#7a3f22", "f"), ("#ff5f7e", "#3a2430", "s"), ("#f2b52a", "#c8562c", None), ("#7a55d8", "#e2b04a", "s"), ("#35b06a", "#2b2430", "b"), ("#ff7f3a", "#5a3a26", "p"), ("#1fa8b8", "#8a4a2a", "h"), ("#c8478f", "#d8953a", None))
def folk(i, name):
    """townspeople of the 1830s"""
    sh, hr, k = TF_[i % 8]; a = Act(Char(name, shirt=sh, hair=hr, hair_style="none" if k in ("f", "b", "h") else "mop", scale=(1, .97, .93, 1, 1.02, .82, 1, .96)[i % 8]), 3 + 5 * i)
    if k == "f": felt_hat(a.ch, "#e8c884", "#7a3a2a")
    if k == "b": bowler(a.ch, "#5a4436", "#ffc23a")
    if k == "h": hd = sys.modules["bd_common"]; hd.kerchief(a.ch, "#fff0c8"); skirt(a.ch, sh)
    if k == "s": bun(a.ch, hr); skirt(a.ch, sh)
    if k == "p": pigtails(a.ch, hr, "#ffd23f"); skirt(a.ch, sh)
    return a
def fol(a, rot, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ (V(p) * a.ch.scale)
def feet0(f, seed=0, k=1.):
    """standing on the spot, small shifts of weight"""
    return None
