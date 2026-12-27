# "Carrots used to be purple" in the Blender look: the walking carrots, carrot plants, rabbit, frog, soil, skies, the cast. Import after setting BLIGHT.
# (called ckit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
# Everything is in "noline" with its own ink hull, so the line pass stays off and no line can blink. No scipy.
import os, sys, ast
_C = os.path.dirname(os.path.abspath(__file__)); [sys.path.append(os.path.join(_C, "..", p)) for p in ("ketchup3d", "playdoh3d")]; sys.path.insert(1, os.path.join(_C, "..", "barber3d"))
import look as _LK
_LK.PRESETS["garden"] = dict(top="#1f86f0", mid="#5ab4ff", hor="#c8ecff", gnd="#a08a80", sun=(.48, .72, -.60), col="#fff2d0", tint=(1.05, 1.0, .92), k=1.)
_LK.PRESETS["terrace"] = dict(top="#1f7ae0", mid="#64b4f4", hor="#ffe8c0", gnd="#b89a78", sun=(-.46, .70, -.64), col="#ffeec4", tint=(1.07, 1.0, .88), k=1.)
_LK.PRESETS["hearth"] = dict(top="#3a2050", mid="#6a3a58", hor="#c87850", gnd="#4a2c48", sun=(.52, .72, -.62), col="#ffd89c", tint=(1.12, .98, .80), k=1.)
_LK.PRESETS["dutch"] = dict(top="#2f7fd8", mid="#8ac8f4", hor="#ffe6a8", gnd="#94a070", sun=(-.52, .66, -.62), col="#ffe8b4", tint=(1.09, 1.0, .86), k=1.)
_LK.PRESETS["stage"] = dict(top="#2a1a5a", mid="#4a2f80", hor="#7a4a90", gnd="#33204f", sun=(.40, .78, -.60), col="#fff0d0", tint=(1.07, .99, .88), k=1.)
_LK.PRESETS["podium"] = dict(top="#2a78e8", mid="#66c0ff", hor="#fff0c0", gnd="#9a94a8", sun=(.50, .68, -.66), col="#fff0cc", tint=(1.05, 1.0, .92), k=1.)
_LK.PRESETS["market"] = dict(top="#123a4a", mid="#1f6a70", hor="#ffc27a", gnd="#2a3a50", sun=(-.44, .74, -.62), col="#ffeaba", tint=(1.09, .99, .84), k=1.)
_LK.PRESETS["fridge"] = dict(top="#2f9ae8", mid="#8adcff", hor="#e8fbff", gnd="#8aa0b0", sun=(.50, .72, -.64), col="#fff2d8", tint=(1.05, 1., .92), k=1.)
from mkit import *
from mkit import _em, _hull, _cyl, _add, _tor, _solid
N = TOT = 1312
def grab2(path, *names):
    """take functions / classes out of another Short without running it (into this module)"""
    src = open(os.path.join(_C, "..", path)).read()
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names: exec(compile(ast.get_source_segment(src, n), path, "exec"), globals())
grab2("icepop3d/ikit.py", "grad", "puffy", "backdrop"); grab2("frisbee3d/fkit.py", "grass"); grab2("velcro3d/vkit.py", "damp"); grab2("slinky3d/kit.py", "mt"); grab2("frisbee3d/fkit.py", "spikes", "tuftg", "flower", "H"); YELD = mk("yeld", "#ffd23f")
def fade(f, a, b): return ss((f - a) / (b - a))
def halo(ST, f, t0, c, r0=.3, r1=.6, s=.09, life=16, a0=-15, a1=195):
    """stars that pop out above and beside c, never below it"""
    for i, o in enumerate(ST):
        u = (f - t0 - i % 3) / life; a = D2(lerp(a0, a1, (i + .5) / len(ST))); q = r0 + (r1 - r0) * eo(max(0, u), 2)
        if 0 < u < 1: o.location = V(c) + V((q * math.cos(a), 0, q * math.sin(a))); show(o, s * math.sin(math.pi * u)); o.rotation_euler = (0, u * 1.2 + i, 0)
def hop(f, f0, h=.12, n=12): u = (f - f0) / n; return 4 * h * u * (1 - u) if 0 < u < 1 else 0.
# ================================================================ carrots
PUR = mk("car_p", "#9238ea", shade=(.52, .42, .74), gloss=.75); YEL = mk("car_y", "#ffcf26", shade=(.84, .60, .52), gloss=.6); WHI = mk("car_w", "#fff3da", shade=(.82, .74, .86), gloss=.5); ORA = mk("car_o", "#ff7a14", shade=(.76, .46, .56), gloss=.65)
LEAF = mk("car_g", "#3fc04a", shade=(.44, .56, .70), gloss=.25); LEAF2 = mk("car_g2", "#2a9a48", shade=(.44, .56, .72)); CCOL = dict(p=PUR, y=YEL, w=WHI, o=ORA); WRK = dict(p=mk("cwr_p", "#5a1fa8"), y=mk("cwr_y", "#d8922a"), w=mk("cwr_w", "#d8b896"), o=mk("cwr_o", "#c84a10")); SHN = dict(p=T.flat("csh_p", "#dcb4ff"), y=T.flat("csh_y", "#fff6b8"), w=T.flat("csh_w", "#ffffff"), o=T.flat("csh_o", "#ffd0a0"))
CP = [(0, 0), (.020, .003), (.038, .028), (.058, .10), (.090, .20), (.126, .31), (.164, .43), (.199, .54), (.224, .63), (.235, .70), (.228, .755), (.200, .795), (.146, .820), (.070, .826), (.045, .812), (0, .810)]
def _round(p, n=2):
    """corner cutting: a smooth outline through the same shape"""
    for _ in range(n): p = [p[0]] + [q for a, b in zip(p, p[1:]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))] + [p[-1]]
    return p
CPS = _round(CP); _im = max(range(len(CPS)), key=lambda i: CPS[i][1]); _CR = CPS[:_im + 1]
def crads(z): return float(np.interp(max(.004, min(.80, z)), [p[1] for p in _CR], [p[0] for p in _CR]))
def crad(z): z = max(.004, min(.795, z)); return float(np.interp(z, [p[1] for p in CP[1:12]], [p[0] for p in CP[1:12]]))
def cfront(x, z): r = crads(z); return -math.sqrt(max(1e-4, r * r - x * x))
def frond(L=.40, bend=.10, n=5, w=1., seg=10):
    """one feathery leaf of a carrot along +z that bends to +x; list of bmeshes"""
    P_ = []; q = lambda u: V((bend * u * u, 0, L * u)); m = 6
    for i in range(m):
        a, b = q(i / m), q(min(1, (i + 1.12) / m)); d = b - a; r_ = .0125 * (1.25 - .6 * i / m) * w; c = T.bm_cyl(r_, d.length, 8 if seg < 12 else 14); c.transform(Matrix.Translation((a + b) / 2) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()); P_.append(c)
        if seg >= 12: c = T.bm_sphere(1, 14, 10); c.transform(Matrix.Translation(b) @ Matrix.Diagonal((r_ * 1.03,) * 3 + (1,))); P_.append(c)
    def leaf(c, d, l, b): s = T.bm_sphere(1, seg, 8 if seg < 12 else 14); s.transform(Matrix.Translation(c + d * l * .8) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4() @ Matrix.Diagonal((b, b * .55, l, 1))); P_.append(s)
    for i in range(n):
        u = lerp(.34, .90, i / max(1, n - 1)); l = lerp(.066, .040, i / max(1, n - 1)) * w
        for s in (-1, 1): leaf(q(u), V((s * .86, 0, .62)).normalized(), l, l * .52)
    leaf(q(.96), V((.25, 0, 1)).normalized(), .056 * w, .030 * w); return P_
class Car:
    """walking carrot, root at its feet, 1.03 m high plus leaves (k = 1). pose(): hands aL / aR are world points (Vector), local tuples or "hip"; tilt / nod = lean (rad), turn = yaw of the body (deg), wide = belly"""
    AL, LL, LEG = .245, .152, .215; HIP_ = .27
    def __init__(s, name="pc", col="p", seed=3, shades=False, medal=False):
        s.n, s.seed, n = name, seed, name; s.root = _em(n); s.b = _em(n + "_c"); s.b.parent = s.root; b = s.b; A(b, lathe(n + "bd", CPS, CCOL[col], "noline", 72, smooth=True), .0125); m = T.decal_mat(n + "_fm", os.path.join(C.FACES, "smile_0_1.png"))
        bm = bmesh.new(); k = 34; uvl = bm.loops.layers.uv.new(); G = {}; W_, H_, z0 = .262, .246, .585
        for i in range(k + 1):
            for j in range(k + 1):
                u, w = -1 + 2 * i / k, -1 + 2 * j / k
                if u * u + w * w > .60: continue
                x, z = u * W_, z0 + w * H_
                if abs(x) > crads(z) - .012: continue
                G[i, j] = (bm.verts.new((x, cfront(x, z) - .011, z)), (u + 1) / 2, (w + 1) / 2)
        for i in range(k):
            for j in range(k):
                ks = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                if all(q in G for q in ks):
                    fc = bm.faces.new([G[q][0] for q in ks])
                    for lp, q in zip(fc.loops, ks): lp[uvl].uv = (G[q][1], G[q][2])
        o = T.mesh_obj(n + "_face", bm, m, "noline"); o.parent = b; o.visible_shadow = False; s.face = m.node_tree.nodes["face"]
        def on_(a, z, off): r = crads(z) + off; return V((r * math.sin(a), -r * math.cos(a), z))
        for i, (z, a0, a1) in enumerate(((.335, -.95, -.25), (.285, .30, 1.15), (.215, -1.0, -.05), (.155, .15, 1.2), (.45, .85, 1.45), (.70, -1.65, -1.15), (.095, -.9, .1), (.40, -1.7, -1.25))): q = tubeobj(f"{n}wr{i}", [on_(lerp(a0, a1, t / 8), z + .010 * math.sin(math.pi * t / 8), .000) for t in range(9)], .0062, WRK[col], 0, b, 6); q.visible_shadow = False
        q = tubeobj(n + "sh", [on_(-1.02 + .10 * math.sin(t * .5), lerp(.755, .56, t / 8), .000) for t in range(9)], .0125, SHN[col], 0, b, 8); q.visible_shadow = False; q = T.ell(n + "sh2", (.013, .013, .016), on_(-1.0, .515, .0), SHN[col], c="noline", seg=12, rings=8); q.parent = b; q.visible_shadow = False
        s.hr = _em(n + "hr"); s.hr.parent = b; s.hr.location = (0, 0, .800); A(s.hr, lathe(n + "h0", [(0, .045), (.040, .040), (.066, .012), (.070, -.01), (0, -.01)], LEAF2, "noline", 20, smooth=True), .008); s.fr = []
        for i, (a, L, y, bd, w) in enumerate(((-.98, .30, .02, -.09, 1.), (-.52, .39, .030, -.06, 1.1), (.0, .44, .038, .03, 1.2), (.50, .40, .026, .07, 1.1), (.96, .31, .012, .10, 1.), (-.26, .29, -.028, -.03, .95), (.27, .30, -.032, .04, .95))):
            e = _em(f"{n}f{i}"); e.parent = s.hr; e.location = (.030 * math.sin(a), y, .015); A(e, merged(f"{n}fr{i}", frond(L, bd, 5, w, 16), LEAF if i % 2 == 0 else LEAF2, "noline"), .0085); s.fr.append((e, a, i))
        s.gl = None
        if shades:
            g = s.gl = _em(n + "gl"); g.parent = b; g.location = (0, 0, .625); GM = mk("shglass", "#2a1838", shade=(.6, .5, .8), gloss=.5); FR = GOLD
            for sx in (-1, 1):
                e = _em(f"{n}ge{sx}"); e.parent = g; e.location = (sx * .095, -.232, 0); e.rotation_euler = (0, 0, sx * .38); A(e, prism_(f"{n}gx{sx}", [(-.080, .040), (.080, .046), (.082, .0), (.058, -.050), (-.044, -.052), (-.080, -.004)], .016, FR), .009); q = prism_(f"{n}gy{sx}", [(-.066, .030), (.066, .034), (.068, .0), (.048, -.038), (-.036, -.040), (-.066, -.002)], .012, GM); q.parent = e; q.location = (0, -.012, 0); q = tubeobj(f"{n}gz{sx}", [V((-.040, -.022, .016)), V((-.006, -.022, -.024))], .006, WHTF, 0, e, 6); q.visible_shadow = False
                tubeobj(f"{n}gt{sx}", [V((sx * .168, -.205, .02)), V((sx * .232, -.09, .02)), V((sx * .236, .03, .02))], .009, FR, .005, g)
            tubeobj(n + "gb", [V((-.034, -.250, .012)), V((0, -.258, .020)), V((.034, -.250, .012))], .010, FR, .006, g)
        s.md = None
        if medal:
            g = s.md = _em(n + "md"); g.parent = b; tubeobj(n + "m0", [on_(q * a, z, .012) for q, a, z in ((-1, 1.25, .50), (-1, .8, .42), (-1, .30, .335), (1, .30, .335), (1, .8, .42), (1, 1.25, .50))], .013, mk("medr", "#3a7ff0"), .005, g); e = _em(n + "me"); e.parent = g; e.location = (0, -crad(.29) - .020, .285); A(e, _cyl(n + "m1", .058, .022, (0, 0, 0), GOLD, X90), .008); q = star(n + "m2", "#fff0a0"); q.scale = (.030,) * 3; q.location = (0, -.016, 0); q.parent = e; q.visible_shadow = False
        s.seg = []; s.dot = []
        for i in range(8): q = T.mesh_obj(f"{n}_s{i}", T.bm_cyl(1, 1, 12), INKT, "noline"); q.parent = s.root; s.seg.append(q)
        for i in range(8): q = T.ell(f"{n}_h{i}", ((.032,) * 3, (.0148,) * 3, (.042, .064, .026), (.0148,) * 3)[i // 2], (0, 0, 0), INKT, c="noline", seg=16, rings=10); q.parent = s.root; s.dot.append(q)
    def set(s, ex, bl=0, look=0): s.face.image = bpy.data.images.load(os.path.join(C.FACES, f"{ex}_{int(bl)}_{int(look) + 1}.png"), check_existing=True)
    def pose(s, f, x, y, yaw=0, ex="smile", z=0., aL=None, aR=None, legs=None, sq=1., tilt=0., nod=0., turn=0., bob=0., look=0, nb=False, k=1., leg=None, rx=0., ry=0., pol=None, wide=1., lag=0., flutter=1., hz=0., droop=0.):
        """lag = side swing of the leaves, droop 0..1 = hanging leaves"""
        s.root.location = (x, y, z); s.root.rotation_euler = (rx, ry, D2(yaw)); s.root.scale = (k,) * 3; lg = s.LEG if leg is None else leg
        s.set(ex, blink(f, s.seed, nb or ex in ("shock", "grin", "laugh", "pained", "happy", "ck_strain", "rm_dead", "dl_wink", "cc_shine", "hh_star", "bored", "smug", "skeptical")), look); zc = lg + bob + .004 * math.sin(f * .09 + s.seed); w = sq ** -.5; s.zc, s.wd = zc, w
        s.b.location = (0, 0, zc); s.b.rotation_euler = (nod, tilt, D2(turn)); s.b.scale = (w * wide, w * (1 + (wide - 1) * .8), sq)
        for e, a, i in s.fr: q = math.sin(f * .13 + i * 1.3 + s.seed); e.rotation_euler = (.05 * q * flutter + (.35 * droop if i > 4 else -.1 * droop), a + (.045 * q * flutter) + lag * (.6 + .15 * i % 3) + droop * (1.25 * (a if abs(a) > .1 else .5) + .2 * (1 if a >= 0 else -1)), 0)
        bpy.context.view_layer.update(); inv = s.root.matrix_world.inverted(); B = Matrix.Translation(s.b.location) @ s.b.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((w * wide, w * (1 + (wide - 1) * .8), sq, 1))
        L_ = legs or ((.088, 0, 0), (-.088, 0, 0))
        for i, (sx, a) in enumerate(((1, aL), (-1, aR))):
            sh = B @ V((sx * .178, -.02, .475)); hip = isinstance(a, str); h = B @ V((sx * (crad(s.HIP_) + .022), -.035, s.HIP_)) if hip else (inv @ a) if isinstance(a, V) else V(a) if a is not None else V((sx * (.285 * w), -.06, zc + .16)); pv = V(pol[i]) if pol and pol[i] else V((sx * 1., .12, -.05)) if hip else V((sx * .45, .20, -.25)); e, h = Char.ik(sh, h, s.AL * (.80 if hip else 1), s.AL * (.80 if hip else 1), sh + pv)
            T.stick(s.seg[i * 2], sh, e, .0150); T.stick(s.seg[i * 2 + 1], e, h, .0150); s.dot[i].location = h; s.dot[2 + i].location = e
        for i, sx in enumerate((1, -1)):
            hp = B @ V((sx * .040, 0, .105)); ft = V(L_[i]); fp = ft + V((0, 0, .022)); kn, fp = Char.ik(hp, fp, s.LL, s.LL, hp + V((sx * .15, -.6, -.1))); T.stick(s.seg[4 + i * 2], hp, kn, .0150); T.stick(s.seg[5 + i * 2], kn, fp, .0150); s.dot[4 + i].location = fp + V((0, -.024, -.010)); s.dot[4 + i].rotation_euler = (0, 0, -sx * .3); s.dot[6 + i].location = kn
        bpy.context.view_layer.update()
    def hand(s, side): return s.root.matrix_world @ s.dot[0 if side == "L" else 1].location
    def w(s, p): return s.b.matrix_world @ V(p)
    def walk(s, f, x, y, yaw, d, m=1., st=.15, k=1., **kw):
        ph = d / k / (2 * st); lg = [tuple(V(b).lerp(V((q[0] / .075 * .088, q[1], q[2])), m)) for q, b in zip(walk_feet(ph, st, .05), ((.088, 0, 0), (-.088, 0, 0)))]; a = .10 * math.sin(ph * TAU) * m; z = kw.pop("zz", .36)
        kw.setdefault("aL", (.30, -.05 - a, z)); kw.setdefault("aR", (-.30, -.05 + a, z)); s.pose(f, x, y, yaw, k=k, legs=lg, bob=.012 * abs(math.sin(ph * TAU)) * m, tilt=kw.pop("tilt", 0) + .06 * math.sin(ph * TAU) * m, **kw)
def prism_(name, pts, th, mat):
    """flat plate, outline pts (x, z), th thick, middle at y = 0"""
    bm = bmesh.new(); a = [bm.verts.new((x, -th / 2, z)) for x, z in pts]; b = [bm.verts.new((x, th / 2, z)) for x, z in pts]; n = len(pts); bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, "noline", smooth=False)
_CM = {}
def plant(name, col="o", par=None, k=1.):
    """plain carrot without a face, root at its crown (where the leaves start): body hangs down .62, leaves .34 up; shared meshes"""
    if col not in _CM:
        q = .75; b = lathe("_cb" + col, [(r * q * .62, (z - .81) * q) for r, z in CP], CCOL[col], "noline", 26, smooth=True); hb_ = _hull(b, .0115, taper=0); w = []
        for i, (z, a0, a1) in enumerate(((-.16, -.9, .1), (-.27, .2, 1.2), (-.38, -.8, .3), (-.10, .5, 1.4), (-.24, -2.2, -1.3), (-.33, 1.9, 2.9))): w.append(tubeobj(f"_cw{col}{i}", [V(((crad(z / q + .81) * q * .62) * math.sin(lerp(a0, a1, t / 5)), -(crad(z / q + .81) * q * .62) * math.cos(lerp(a0, a1, t / 5)), z)) for t in range(6)], .0052, WRK[col], 0, None, 5))
        _CM[col] = [b.data, hb_.data] + [o.data for o in w]; [bpy.data.objects.remove(o) for o in (b, hb_, *w)]
    if "lf" not in _CM:
        P_ = []
        for a, L, y, bd in ((-.62, .27, .010, -.06), (-.10, .33, .016, .0), (.55, .28, .004, .07), (.18, .22, -.026, .03), (-.34, .20, -.024, -.03)):
            for b in frond(L, bd, 4, .92, 8): b.transform(Matrix.Translation((.018 * a, y, -.01)) @ Matrix.Rotation(a, 4, "Y")); P_.append(b)
        l = merged("_cl", P_, LEAF, "noline"); hl = _hull(l, .0075, taper=0); _CM["lf"] = [l.data, hl.data]; [bpy.data.objects.remove(o) for o in (hl, l)]
    e = _em(name); e.parent = par; e.scale = (k,) * 3; l_ = _em(name + "_lv"); l_.parent = e
    for i, me in enumerate(_CM[col]): o = bpy.data.objects.new(f"{name}_{i}", me); T.link(o, "noline"); o.parent = e; o.visible_shadow = i == 0
    for i, me in enumerate(_CM["lf"]): o = bpy.data.objects.new(f"{name}_l{i}", me); T.link(o, "noline"); o.parent = l_; o.visible_shadow = i == 0
    return e
def leaves(e): return bpy.data.objects[e.name + "_lv"]
# ================================================================ soil
SOIL = mk("soil", "#8a5236", shade=(.62, .50, .70)); SOILD = mk("soild", "#6a3c30", shade=(.62, .50, .72))
def soilpaint(d, S, base="#8a5236", dark="#6f3f2e", lite="#a86a44"):
    w, h = S; d.rectangle((0, 0, w, h), fill=base); R = random.Random(4)
    for i in range(150):
        x, y, r, c = R.uniform(0, w), R.uniform(0, h), R.uniform(9, 26), R.choice((dark, lite, dark))
        for ox in (-w, 0, w):
            for oy in (-h, 0, h): d.ellipse((x + ox - r, y + oy - r * .55, x + ox + r, y + oy + r * .55), fill=c)
def soilmat(): return tn("cr_soil", "#ffffff", tex=tex("cr_soil", (768, 768), soilpaint))
def ridge(name, x0, x1, y, h=.16, w=.55, mat=None, seed=1, z=0., ol=.012):
    """long heap of earth along x, a planting row; its edges go into the ground"""
    n = int((x1 - x0) / .09); m = 12; bm = bmesh.new(); r = [random.Random(seed * 977 + i).uniform(-1, 1) for i in range(n + 9)]; sm = lambda i: (r[i] + r[i + 1] + r[i + 2]) / 3; G = []
    for i in range(n + 1):
        row = []; e = min(1, i / 4, (n - i) / 4) ** .5 if n > 8 else 1
        for j in range(m + 1): v = -1 + 2 * j / m; hh = h * (1 + .16 * sm(i)) * max(0, e); row.append(bm.verts.new((lerp(x0, x1, i / n), y + v * w / 2 * (1 + .06 * sm(i + 3)), z - .06 + (hh + .06) * (math.cos(v * math.pi / 2) ** .8))))
        G.append(row)
    [bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1])) for i in range(n) for j in range(m)]; o = T.mesh_obj(name, bm, mat or soilmat(), "noline"); T.uv_box(o, 1.); _hull(o, ol, taper=0); return o
class Clods:
    """crumbs of earth thrown out of a hole; call reset() first in every frame"""
    def __init__(s, name, n=12, r=.030, mat=None):
        s.o = []
        for i in range(n): R = random.Random(i * 3 + len(name)); o = T.ell(f"{name}{i}", tuple(r * R.uniform(.7, 1.25) for _ in range(3)), (0, 0, 0), mat or SOIL, c="noline", seg=9, rings=6); _hull(o, .007, taper=0); s.o.append(o)
    def reset(s): [show(o, 0) for o in s.o]
    def burst(s, f, t0, org, v=.030, vz=.075, g=.0085, life=40, floor=0., ids=None, seed=0):
        for i in ids or range(len(s.o)):
            t = f - t0
            if t <= 0 or t > life: continue
            r = random.Random(i * 7 + seed); a = math.pi * (i % 2) + r.uniform(-.75, .75); h = vz * r.uniform(.6, 1.2); q = v * r.uniform(.65, 1.15); T1 = (h + math.sqrt(max(0, h * h + 2 * g * (org[2] - floor)))) / g; tt = min(t, T1); z = org[2] + h * tt - g * tt * tt / 2; o = s.o[i]; o.location = (org[0] + q * math.cos(a) * tt, org[1] + q * .7 * math.sin(a) * tt - .012 * tt * 0, max(z, floor)); o.rotation_euler = (tt * .4 + i, tt * .3, i); show(o, min(1, t / 2) * (1 - ss((t - life + 8) / 8)))
def hole(name, x, y, z, r=.20):
    """ring of crumbled earth round a stem; returns its root (scale it in at the pop)"""
    e = _em(name); e.location = (x, y, z); R = random.Random(name)
    for i in range(11): a = TAU * i / 11; q = R.uniform(.75, 1.2); o = T.ell(f"{name}{i}", (.052 * q, .046 * q, .036 * q), (r * math.cos(a), r * .8 * math.sin(a), .0), SOIL if i % 3 else SOILD, c="noline", seg=12, rings=8); o.rotation_euler = (0, 0, a); A(e, o, .008)
    return e
# ================================================================ skies, hills
def sky_(name, stops, clouds, cols=("#cfe4fb", "#ffffff"), y=60, w=120, z0=-14, extra=None, size=(2400, 1700)):
    def fn(d, S): grad(d, S, stops); puffy(d, S, clouds, cols); extra(d, S) if extra else None
    return backdrop("cr_" + name, fn, y, w, z0, size)
def mound_(name, x, y, rx, ry, h, mat, z=-.4, ol=.03): o = T.mesh_obj(name, T.bm_sphere(1, 48, 24), mat, "noline"); o.data.transform(Matrix.Diagonal((rx, ry, h, 1))); o.location = (x, y, z); T.uv_box(o, 3.); _hull(o, ol, taper=0); return o
def grassmat(n="cr_grass", base="#6cc64e", cols=("#7bd25a", "#5fb845", "#86da62", "#56ad42")): return tn(n, "#ffffff", tex=tex(n, (1024, 1024), lambda d, S: grass(d, S, base, cols)))
# ================================================================ the rabbit
class Rabbit:
    """sits on its hind legs, .62 high plus ears, root on the ground, front to -y. pose(head yaw / tilt, ears = 0 lying back .. 1 straight up, eyes = size, paws = two local points)"""
    def __init__(s, name="rb", col="#c89a6e", inner="#ff9aa8"):
        n = name; F_ = mk("rbf", col, shade=(.62, .50, .70)); B_ = mk("rbb", "#fff0dc", shade=(.80, .72, .84)); I_ = mk("rbi", inner); s.root = _em(n); s.b = _em(n + "b"); s.b.parent = s.root; b = s.b
        A(b, T.ell(n + "bd", (.170, .160, .230), (0, .02, .225), F_, c="noline", seg=28, rings=18), .010); q = T.ell(n + "be", (.110, .05, .165), (0, -.108, .215), B_, c="noline", seg=22, rings=14); q.parent = b; q.visible_shadow = False
        for x in (-1, 1): A(b, T.ell(f"{n}th{x}", (.080, .120, .100), (x * .130, -.02, .100), F_, c="noline", seg=20, rings=12), .009); A(b, T.ell(f"{n}ft{x}", (.052, .115, .036), (x * .115, -.115, .036), B_, c="noline", seg=18, rings=10), .008)
        A(b, T.ell(n + "tl", (.075,) * 3, (0, .195, .12), B_, c="noline", seg=16, rings=10), .009); h = s.h = _em(n + "h"); h.parent = b; h.location = (0, -.015, .435); s.ear = []
        for x in (-1, 1): e = _em(f"{n}e{x}"); e.parent = h; e.location = (x * .062, .035, .225); A(e, T.ell(f"{n}eo{x}", (.046, .026, .170), (0, 0, .145), F_, c="noline", seg=18, rings=14), .010); q = T.ell(f"{n}ei{x}", (.025, .012, .125), (0, -.021, .145), I_, c="noline", seg=14, rings=10); q.parent = e; q.visible_shadow = False; s.ear.append((x, e))
        A(h, T.ell(n + "hd", (.165, .150, .150), (0, 0, .110), F_, c="noline", seg=30, rings=20), .0105); s.eye = []
        for x in (-1, 1): A(h, T.ell(f"{n}ck{x}", (.060, .046, .048), (x * .042, -.128, .062), B_, c="noline", seg=18, rings=12), .007); e = _em(f"{n}y{x}"); e.parent = h; e.location = (x * .078, -.112, .155); A(e, T.ell(f"{n}yw{x}", (.052, .036, .058), (0, 0, 0), WHTF, c="noline", seg=22, rings=14), .008); p = T.ell(f"{n}yp{x}", (.021, .010, .025), (0, -.033, 0), INKT, c="noline", seg=14, rings=10); p.parent = e; s.eye.append((x, e, p))
        A(h, box(n + "tt", .044, .016, .044, (0, -.155, .018), WHTF, .006), .0055); A(h, T.ell(n + "ns", (.024, .018, .017), (0, -.172, .092), mk("rbn", "#ff6a86"), c="noline", seg=14, rings=8), .005); s.pw = []
        for x in (-1, 1): q = T.ell(f"{n}pw{x}", (1, 1, 1), (0, 0, 0), F_, c="noline", seg=16, rings=12); _hull(q, .12, taper=0); q.parent = b; k = T.ell(f"{n}pk{x}", (.040, .036, .036), (0, 0, 0), B_, c="noline", seg=14, rings=10); A(b, k, .007); s.pw.append((x, q, k))
    def pose(s, f, x, y, yaw=0, z=0., k=1., hy=0., ht=0., hn=0., ears=.7, eyes=1., px=0., pz=0., paws=((.045, -.215, .30), (-.045, -.215, .30)), sq=1., chew=0.):
        s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, D2(yaw)); s.root.scale = (k,) * 3; s.b.scale = (sq ** -.5, sq ** -.5, sq); s.h.rotation_euler = (hn + .03 * chew * math.sin(f * 1.3), ht, hy); s.h.scale = (1, 1, 1 + .018 * chew * math.sin(f * 1.3))
        for q, e in s.ear: e.rotation_euler = (lerp(-1.15, .02, ears) * -1 * (1 if ears < 1 else 1) + .04 * math.sin(f * .21 + q), q * lerp(.42, .10, ears), 0)
        bl = 1 if (f + 11) % 70 in (0, 1, 2) and eyes < 1.15 else 0
        for q, e, p in s.eye: e.scale = (eyes, 1, eyes * (.12 if bl else 1)); p.location = (px * .024, -.033 + abs(px) * .003, pz * .024); p.scale = (1 / max(1, eyes) ** 1.4,) * 3
        for (q, o, k_), h in zip(s.pw, paws): a = V((q * .115, -.075, .335)); h = V(h); d = h - a; o.location = (a + h) / 2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.scale = (.036, .036, d.length / 2 + .030); k_.location = h
        bpy.context.view_layer.update()
    def w(s, p): return s.b.matrix_world @ V(p)
# ================================================================ the frog
class Frog:
    """head and front feet of a frog that looks over a rim; root at its chin"""
    def __init__(s, name="fg"):
        n = name; G = mk("fgg", "#58d02e", shade=(.46, .58, .66), gloss=.5); BL = mk("fgb", "#e8f89a", shade=(.76, .74, .70)); s.root = _em(n); r = s.root; A(r, T.ell(n + "hd", (.205, .165, .120), (0, 0, .09), G, c="noline", seg=32, rings=20), .011); A(r, T.ell(n + "th", (.165, .120, .075), (0, -.045, .025), BL, c="noline", seg=26, rings=14), .008); s.th = bpy.data.objects[n + "th"]; s.e = []
        for x in (-1, 1):
            e = _em(f"{n}e{x}"); e.parent = r; e.location = (x * .105, -.035, .195); A(e, T.ell(f"{n}w{x}", (.066, .060, .068), (0, 0, 0), WHTF, c="noline", seg=22, rings=14), .009); p = T.ell(f"{n}p{x}", (.030, .014, .022), (0, -.054, .0), INKT, c="noline", seg=16, rings=10); p.parent = e
            l = T.ell(f"{n}l{x}", (.074, .068, .076), (0, .002, 0), G, c="noline", seg=22, rings=14); bm = bmesh.new(); bm.from_mesh(l.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, -1), clear_outer=True); bm.to_mesh(l.data); bm.free(); lp = _em(f"{n}L{x}"); lp.parent = e; A(lp, l, .008); s.e.append((x, p, lp))
        s.mo = tubeobj(n + "mo", [V((.150 * math.sin(a), -.170 * math.cos(a) * .98 - .002, .060 + .030 * (abs(math.sin(a)) ** 2))) for a in [lerp(-1.15, 1.15, i / 16) for i in range(17)]], .0072, INKT, 0, r, 8); [setattr(q := T.ell(f"{n}n{x}", (.007, .005, .007), (x * .022, -.158, .122), INKT, c="noline", seg=8, rings=6), "parent", r) for x in (-1, 1)]
    def set(s, f, lid=.35, px=0., puff=0.):
        for x, p, l in s.e: p.location = (px * .026, -.054 + abs(px) * .006, 0); l.rotation_euler = (lerp(-1.0, .62, lid), 0, 0)
        s.th.scale = (1 + .25 * puff, 1 + .45 * puff, 1 + .55 * puff)
# ================================================================ small tools for the scenes
class Path3:
    """tossed thing: arc from a to b, h high, in n frames"""
    def __init__(s, a, b, h, f0, n): s.a, s.b, s.h, s.f0, s.n = V(a), V(b), h, f0, n
    def __call__(s, f): return arc(s.a, s.b, s.h, clamp((f - s.f0) / s.n))
def aimq(d, up="Y"): return V(d).to_track_quat("Z", up).to_euler()
def put(e, p, d=(0, 0, 1), k=1., spin=0.):
    """place a plant with its crown at p, leaves pointing along d"""
    e.location = p; e.rotation_euler = (V((0, 0, 1)).rotation_difference(V(d)) @ Quaternion((0, 0, 1), spin)).to_euler(); show(e, k)
def tunic(ch, col, L=.26): skirt(ch, col, L=L, r=.20)
def cap2(ch, col, band):
    """round embroidered felt cap"""
    e = _em(ch.name + "_cp"); e.parent = ch.head; e.location = (0, .012, RZ * .40); m = mk("cap" + col[1:], col); A(e, lathe(ch.name + "_c0", [(0, .180), (RX * .62, .172), (RX * .86, .135), (RX * 1.02, .045), (RX * 1.06, .0), (RX * 1.0, -.012), (0, -.012)], m, "noline", 44, smooth=True), .010); A(e, lathe(ch.name + "_c1", [(RX * 1.06, -.012), (RX * 1.12, -.006), (RX * 1.10, .040), (RX * 1.03, .044)], mk("cap" + band[1:], band), "noline", 44), .006); return e
def hatw(ch, col="#3a2f4a", band="#ffc23a", brim=1.52, h=.24):
    """wide Dutch farmer's hat of the 1600s"""
    e = _em(ch.name + "_dw"); e.parent = ch.head; e.location = (0, .012, RZ * .46); m = mk("dw" + col[1:], col, gloss=.15); A(e, lathe(ch.name + "_d0", [(0, h), (RX * .60, h - .005), (RX * .74, h - .04), (RX * .92, .035), (RX * brim * .8, .012), (RX * brim, .022), (RX * brim, .0), (RX * 1.0, -.012), (0, -.012)], m, "noline", 48, smooth=True), .010); A(e, lathe(ch.name + "_d1", [(RX * .90, .032), (RX * .955, .034), (RX * .90, .080), (RX * .84, .082)], mk("dw" + band[1:], band), "noline", 44), .005); return e
def collar(ch, col="#ffffff"):
    o = lathe(ch.name + "_co", [(.050, .205), (.110, .180), (.150, .140), (.142, .132), (.05, .180)], mk("coll" + col[1:], col, shade=(.80, .78, .92)), "noline", 36); o.scale = (1, .92, 1); o.parent = ch.torso; _hull(o, .006, taper=0); return o
class Clogs:
    """wooden shoes that sit on the feet; call follow() after pose()"""
    def __init__(s, a, col="#ffc23a"):
        s.a = a; s.o = []
        for q in "LR":
            bm = T.bm_sphere(1, 18, 12)
            for v in bm.verts: x, y, z = v.co; t = (1 - y) / 2; v.co = V((x * .050 * (1 - .25 * max(0, t - .6)), y * .105 - .030, max(-.5, z) * .046 + .024 + (.045 * max(0, t - .62) ** 1.3 * 2.0)))
            o = T.mesh_obj(f"{a.ch.name}_clg{q}", bm, mk("clog" + col[1:], col, shade=(.70, .52, .60), gloss=.3), "noline"); _hull(o, .008, taper=0); o.parent = a.ch.foot[q].parent; s.o.append((q, o))
    def follow(s):
        for q, o in s.o: o.location = s.a.ch.foot[q].location
# ================================================================ cast (same clothes in every scene)
def farmA(name="fa"): a = Act(Char(name, shirt="#e8503a", hair="#2b211e", hair_style="none", moustache=True), 4); cap2(a.ch, "#ffc23a", "#2f8fa8"); tunic(a.ch, "#e8503a"); sash(a.ch, "#ffd23f"); return a
def farmB(name="fb"): a = Act(Char(name, shirt="#1fa89a", hair="#2b211e", hair_style="none"), 9); sys.modules["bd_common"].kerchief(a.ch, "#ff7a9a"); skirt(a.ch, "#1fa89a", L=.32); return a
def farmC(name="fc"): a = Act(Char(name, shirt="#5a6fe0", hair="#2b211e", hair_style="none"), 13); cap2(a.ch, "#f4e6c4", "#e8503a"); tunic(a.ch, "#5a6fe0"); sash(a.ch, "#ff9a3a"); return a
def childA(name="ca"): a = Act(Char(name, shirt="#ffb52e", hair="#2b211e", scale=.80), 6); tunic(a.ch, "#ffb52e", .20); return a
def dutch(i, name):
    """Dutch farmers of the 1600s: invented people"""
    c = (("#2f6fd0", "#4a3a6a", "#ffb52e", "#c8702a"), ("#3fa564", "#8a4a2a", "#fff0c8", "#e0a848"), ("#c8407a", "#2f4a8f", "#ff8a3a", "#5a3526"))[i]; a = Act(Char(name, shirt=c[0], hair=c[3], hair_style="none", moustache=i == 1), 5 + 6 * i); hatw(a.ch, c[1], c[2]); collar(a.ch); a.cl = Clogs(a); return a
def detective(name="de"): a = Act(Char(name, shirt="#c89a5a", hair="#5a3526", hair_style="none", moustache=True), 7); coat(a.ch, "#c89a5a"); felt_hat(a.ch, "#8a6a4a", "#3a2f4a"); tie(a.ch, "#c8323a"); return a
def today_kid(name="tk"): return Act(Char(name, shirt="#ffc42e", stripes="#ff7a3d", hair="#7a3f22", scale=.86), 3)
def today_dad(name="td"): a = Act(Char(name, shirt="#2fa8a0", hair="#3a2a30"), 8); glasses(a.ch, "#3a2f8c"); return a
def seller_(name="se"): a = Act(Char(name, shirt="#ffffff", hair="#2b2430", moustache=True), 11); coat(a.ch, "#3a2f6a"); tie(a.ch, "#e2332f", bow=True); return a
def matmix(m, a, b, k):
    """colours of material m = blend between two twins a and b (same recipe)"""
    for n, p, q in zip(m.node_tree.nodes, a.node_tree.nodes, b.node_tree.nodes):
        for i, u, v in zip(n.inputs, p.inputs, q.inputs):
            if i.type == "RGBA" and not i.is_linked: i.default_value = [lerp(s, t, k) for s, t in zip(u.default_value, v.default_value)]
        if hasattr(n, "color_ramp"): [setattr(e, "color", [lerp(s, t, k) for s, t in zip(c.color, d.color)]) for e, c, d in zip(n.color_ramp.elements, p.color_ramp.elements, q.color_ramp.elements)]
        if n.bl_idname == "ShaderNodeRGB": n.outputs[0].default_value = [lerp(s, t, k) for s, t in zip(p.outputs[0].default_value, q.outputs[0].default_value)]
def basket(n, x, y, k=1.):
    e = _em(n); e.location = (x, y, 0); e.scale = (k,) * 3; m = mk("wick", "#d8a050", shade=(.62, .50, .62)); lth(n + "b", [(0, -.02), (.22, -.02), (.30, .24), (.32, .25), (.32, .28), (.27, .28), (.20, .06), (0, .06)], m, (0, 0, 0), .010, e, 36)
    for i in range(3): A(e, torus(f"{n}r{i}", .245 + .026 * i, .012, (0, 0, .05 + .075 * i), (0, 0, 0), mk("wickd", "#9a6038"), c="noline", seg=40, rs=6), .004)
    return e
def wpt(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(D2(a.yaw), 3, "Z") @ (V(p) * a.ch.scale)
def way(f, *K):
    """smooth 3D path through (frame, point) keys"""
    K = [(a, V(b)) for a, b in K]
    if f <= K[0][0]: return K[0][1].copy()
    if f >= K[-1][0]: return K[-1][1].copy()
    i = max(j for j in range(len(K) - 1) if K[j][0] <= f); a, b = K[i], K[i + 1]; u = (f - a[0]) / (b[0] - a[0]); tg = lambda j: V((0, 0, 0)) if j in (0, len(K) - 1) else (K[j + 1][1] - K[j - 1][1]) / (K[j + 1][0] - K[j - 1][0]); h = b[0] - a[0]
    return (2 * u ** 3 - 3 * u * u + 1) * a[1] + (u ** 3 - 2 * u * u + u) * h * tg(i) + (3 * u * u - 2 * u ** 3) * b[1] + (u ** 3 - u * u) * h * tg(i + 1)
def bitten(name, col, zc, k):
    """the same carrot with its tip bitten off"""
    e = plant(name, col, None, k); q = .75; [setattr(bpy.data.objects[f"{name}_{i}"], "hide_render", True) for i in range(8) if f"{name}_{i}" in bpy.data.objects]; zz = zc / q + .81; P_ = [(0, zz + .02), (crad(zz) * .45, zz + .012), (crad(zz), zz)] + [p for p in CP if p[1] > zz + .01]; b = lathe(name + "b", [(r * q * .62, (z - .81) * q) for r, z in P_], CCOL[col], "noline", 26); A(e, b, .0115); c = lathe(name + "c", [(0, .016), (crad(zz) * q * .50, .010), (crad(zz) * q * .50, .02)], mk("bitp", "#ffd9a0"), "noline", 20); c.location = (0, 0, zc - .010); c.parent = e; return e
def decal(name, w, h, loc, par=None, ex="smile"):
    """flat face on a board; returns set(expression, look)"""
    m = T.decal_mat(name + "_m", os.path.join(C.FACES, ex + "_0_1.png")); bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; fc = bm.faces.new([bm.verts.new((x * w / 2, 0, z * h / 2)) for x, z in q])
    for lp, (x, z) in zip(fc.loops, q): lp[uvl].uv = ((x + 1) / 2, (z + 1) / 2)
    o = T.mesh_obj(name, bm, m, "noline", smooth=False); o.location = loc; o.parent = par; o.visible_shadow = False; nd = m.node_tree.nodes["face"]; return lambda e, l=0: setattr(nd, "image", bpy.data.images.load(os.path.join(C.FACES, f"{e}_0_{l + 1}.png"), check_existing=True))
def lantern(n):
    """root = the handle ring, hangs down .30"""
    e = _em(n); BR = mk("lanb", "#c8892f", gloss=.6); A(e, torus(n + "r", .045, .008, (0, 0, -.02), X90, BR, c="noline", seg=26, rs=8), .005); A(e, lathe(n + "t", [(0, -.06), (.03, -.065), (.085, -.12), (.075, -.13), (0, -.13)], BR, "noline", 28), .007); A(e, lathe(n + "g", [(0, -.125), (.058, -.125), (.066, -.19), (.058, -.255), (0, -.255)], T.flat("lang", "#fff0a0", 1.4), "noline", 24, smooth=True), .006); A(e, lathe(n + "b", [(0, -.25), (.080, -.25), (.085, -.29), (0, -.29)], BR, "noline", 28), .007)
    for i in range(3): a = TAU * i / 3 + .5; tubeobj(f"{n}s{i}", [V((.075 * math.cos(a), .075 * math.sin(a), -.12)), V((.080 * math.cos(a), .080 * math.sin(a), -.26))], .007, BR, .004, e)
    g = glow(n + "gl", (0, -.10, -.19), .62, "#ffd86a", .55); g.parent = e; return e, g
def lift(o, z): o.location.z += z
