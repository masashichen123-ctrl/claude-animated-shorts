# "Did 28,000 bath toys escape into the ocean?" in the Blender look of the popcorn Short: our own toy duck, beaver, frog and turtle, the sea, foam, splashes, sky and the cast. Import after setting BLIGHT.
# (called rkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
# Every outline here is geometry (ink hulls and ink bars along the edges); finish() switches the Freestyle line pass off, so no line can blink.
import os, sys
_H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(1, os.path.join(_H, "..", "barber3d")); sys.path.append(os.path.join(_H, "..", "icepop3d"))
import look as _LK
_P = _LK.PRESETS
_P["sea"] = dict(top="#1668e0", mid="#48aaf6", hor="#d2f2ff", gnd="#1f9fd8", sun=(.52, .74, -.62), col="#fff2d8", tint=(1.05, 1., .93), k=1.)
_P["alaska"] = dict(top="#3a78d8", mid="#86c0f4", hor="#ffe9dc", gnd="#8a90a8", sun=(.60, .66, -.52), col="#ffe6c8", tint=(1.06, .99, .92), k=1.)
_P["study"] = dict(top="#3a2030", mid="#5a3038", hor="#7a4040", gnd="#3a2030", sun=(.50, .72, -.60), col="#ffe2b4", tint=(1.08, .98, .84), k=1.)
_P["arctic"] = dict(top="#1a2c78", mid="#3f6fc8", hor="#c8e6ff", gnd="#2a6fa8", sun=(.56, .70, -.50), col="#f2f0ff", tint=(.98, 1., 1.06), k=1.)
_P["bath"] = dict(top="#2f86c8", mid="#5fb4e0", hor="#a8e0f0", gnd="#3a7090", sun=(.50, .74, -.66), col="#fff0d2", tint=(1.05, 1., .92), k=1.)
from ikit import *; from cast3d import _bvh; from ikit import _em, _hull, _cyl, _add, _tor, _hx, _knob, _grp, _face, _big, _wide
from mathutils import Quaternion as Q
_H = os.path.dirname(os.path.abspath(__file__)); GROW = lambda u: eo(u, 3)
# ================================================================ ink made of geometry
def edges(o, r, deg=38, name=None):
    """thin dark bars along the sharp edges of a mesh: inner lines that can never blink"""
    bm = bmesh.new(); bm.from_mesh(o.data); bm.normal_update(); E = [(e.verts[0].co.copy(), e.verts[1].co.copy()) for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(deg)]; bm.free(); q = tubes((name or o.name) + "_ed", E, r, INKT, 5); q.parent = o; return q
def tubes(name, segs, r, mat, n=6):
    """many straight bars as one mesh"""
    co, fa = [], []
    for a, b in segs:
        a, b = V(a), V(b); d = (b - a)
        if d.length < 1e-6: continue
        d.normalize(); u = d.orthogonal().normalized(); w = d.cross(u); k = len(co)
        for p, s in ((a, -1), (b, 1)): co += [p + d * (s * r * .6) + (u * math.cos(TAU * i / n) + w * math.sin(TAU * i / n)) * r for i in range(n)]
        fa += [(k + i, k + (i + 1) % n, k + n + (i + 1) % n, k + n + i) for i in range(n)] + [tuple(k + i for i in range(n))[::-1], tuple(k + n + i for i in range(n))]
    me = bpy.data.meshes.new(name); me.from_pydata(co, [], fa); me.materials.append(mat); o = bpy.data.objects.new(name, me); T.link(o, "noline"); o.visible_shadow = False; return o
def I(o, ol=.010, par=None, e=True, deg=38):
    """ink one object: outer hull and, for things with corners, the inner edges"""
    if par is not None: o.parent = par
    if ol:
        _hull(o, ol * (1.5 if e else 1.), taper=0.)
        if e: edges(o, ol * .55, deg)
    return o
def ib(name, sx, sy, sz, loc, mat, ol=.010, par=None, rot=None, **k):
    """inked box"""
    o = box(name, sx, sy, sz, loc, mat, **k); 
    if rot: o.rotation_euler = rot
    return I(o, ol, par)
def balls(name, items, mat, seg=20, rings=12):
    """one mesh of many ellipsoids: items = (centre, radius or radii)"""
    bm = bmesh.new()
    for c, r in items:
        r = r if isinstance(r, (tuple, list)) else (r, r, r); b = T.bm_sphere(1, seg, rings); vm = {v: bm.verts.new((c[0] + v.co.x * r[0], c[1] + v.co.y * r[1], c[2] + v.co.z * r[2])) for v in b.verts}; [bm.faces.new([vm[v] for v in q.verts]) for q in b.faces]; b.free()
    return T.mesh_obj(name, bm, mat, "noline")
def shape(name, mat, fn, seg=36, rings=22):
    """a sphere pushed into shape: fn(x, y, z) on the unit sphere -> point"""
    bm = T.bm_sphere(1, seg, rings)
    for v in bm.verts: v.co = V(fn(*v.co))
    return T.mesh_obj(name, bm, mat, "noline")
def pline(name, pts, r, mat=None): return tubes(name, list(zip(pts, pts[1:])), r, mat or INKT, 7)
# ================================================================ sky
_RMP = next(n for n in sc.world.node_tree.nodes if n.bl_idname == "ShaderNodeValToRGB").color_ramp.elements
def mixc(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(_hx(a) if isinstance(a, str) else a, _hx(b) if isinstance(b, str) else b))
def sky(top, mid, hor, gnd):
    """colours of the sky (strings or rgba), may be called every frame"""
    for e, c in zip(_RMP, (gnd, hor, hor, mid, top, top)): e.color = _hx(c) if isinstance(c, str) else c
def sky2(a, b, u): sky(*(mixc(x, y, u) for x, y in zip(a, b)))
CLDM = soft("sky_cloud", "#ffffff", shade=(.74, .80, .98), lo=-.2, hi=1.0)
def cloud_(name, loc, s, seed=1, mat=None, ol=.05, n=6):
    """cartoon cloud with a flat foot"""
    r = random.Random(seed); it = [((0, 0, .05), (1.5, .6, .42))]
    for i in range(n): x = lerp(-1.25, 1.25, (i + .5) / n); q = r.uniform(.42, .62) * (1.15 - .45 * abs(x)); it.append(((x, r.uniform(-.15, .15), .22 * (1 - abs(x) / 1.6) + q * .35), (q, q * .8, q)))
    o = balls(name, it, mat or CLDM, 22, 14)
    for v in o.data.vertices: v.co.z = v.co.z if v.co.z > -.10 else -.10 + (v.co.z + .10) * .12
    I(o, ol / s, e=False); o.location = loc; o.scale = (s,) * 3; o.visible_shadow = False; return o
# ================================================================ the sea
def foamtex(d, S):
    """white foam curls (red channel) and paler patches (green channel), repeats without a seam"""
    w, h = S; r = random.Random(5); d.rectangle((0, 0, w, h), fill=(0, 0, 0))
    def each(fn):
        for ox in (-w, 0, w):
            for oy in (-h, 0, h): fn(ox, oy)
    def blob_(cx, cy, a, b, ph, col, th=None, a0=0, a1=TAU, wob=.18):
        P_ = []
        for i in range(193): t = lerp(a0, a1, i / 192); k = 1 + wob * math.sin(2 * t + ph) + wob * .6 * math.sin(3 * t + 2.1 * ph); P_.append((cx + a * k * math.cos(t), cy + b * k * math.sin(t)))
        def go(ox, oy):
            q = [(x + ox, y + oy) for x, y in P_]
            if th is None: d.polygon(q, fill=col)
            else:
                for i, (x, y) in enumerate(q): t_ = th * math.sin(math.pi * i / 192) ** .6 if a1 - a0 < 6 else th; d.ellipse((x - t_, y - t_, x + t_, y + t_), fill=col)
        each(go)
    for i in range(7): blob_(r.uniform(0, w), r.uniform(0, h), w * r.uniform(.08, .15), h * r.uniform(.035, .06), r.uniform(0, 6), (0, 255, 0))
    for i in range(13):
        a0 = r.uniform(0, 6); u, v = (i % 4 + .5 + r.uniform(-.25, .25)) / 4, (i // 4 + .5 + r.uniform(-.25, .25)) / 3.3
        blob_(u * w, v * h, w * r.uniform(.05, .11), h * r.uniform(.025, .05), r.uniform(0, 6), (255, 255, 0), w * r.uniform(.006, .011), a0, a0 + r.uniform(2.2, 4.4), .10)
    from PIL import ImageFilter; d._image.paste(d._image.filter(ImageFilter.GaussianBlur(w / 2048)))      # soft rim: no stairs near the camera
STG, STK = _knob("rk_storm", "V"); OFFG, OFFK = _knob("rk_off", "RGB")
def watermat(name, a, b, foam=("#ffffff", "#ffffff"), haze=("#bfe8fb", "#bfe8fb"), z=(-.5, .6), scale=5., cap=None, fade=(16., 48.), hz=(25., 120.), glint=.30, shade=(.60, .64, .90)):
    """a, b = (deep, middle, crest) for calm and storm, mixed by STK; z = heights of deep and crest; cap = height where white tops begin (moved by a node, cap value can be animated through .capk)"""
    m = bpy.data.materials.new("ice_" + name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; [N.remove(n) for n in list(N)]; M_ = lambda op, x, y=None, cl=False: T._math(N, L, op, x, y, cl)
    def mr(x, a_, b_, c=0., d=1.): q = N.new("ShaderNodeMapRange"); q.interpolation_type = "SMOOTHSTEP"; L.new(x, q.inputs[0]); q.inputs[1].default_value = a_; q.inputs[2].default_value = b_; q.inputs[3].default_value = c; q.inputs[4].default_value = d; return q.outputs[0]
    ge = N.new("ShaderNodeNewGeometry"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(ge.outputs["Position"], sp.inputs[0]); st = _grp(N, STG); cd = N.new("ShaderNodeCameraData"); dist = cd.outputs["View Distance"]
    cols = []
    for q in (a, b):
        lo = T._mix(N, L, _hx(q[0]), _hx(q[1]), mr(sp.outputs["Z"], z[0], lerp(*z, .5))); cols.append(T._mix(N, L, lo, _hx(q[2]), mr(sp.outputs["Z"], lerp(*z, .45), z[1])))
    c = T._mix(N, L, cols[0], cols[1], st)
    dif = N.new("ShaderNodeBsdfDiffuse"); s2 = N.new("ShaderNodeShaderToRGB"); L.new(dif.outputs[0], s2.inputs[0]); bw = N.new("ShaderNodeRGBToBW"); L.new(s2.outputs[0], bw.inputs[0]); lit = M_("DIVIDE", bw.outputs[0], T.KEY)
    sh = mr(lit, .10, .42); c = T._mix(N, L, T._mix(N, L, c, (*shade, 1), 1., "MULTIPLY"), c, sh); c = T._mix(N, L, c, (1, 1, 1, 1), M_("MULTIPLY", mr(lit, .50, .85), .16))
    of = N.new("ShaderNodeVectorMath"); of.operation = "ADD"; L.new(ge.outputs["Position"], of.inputs[0]); L.new(_grp(N, OFFG), of.inputs[1]); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / scale, 1 / scale, 0); L.new(of.outputs[0], mp.inputs[0])
    im = N.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(tex("rk_foam", (4096, 4096), foamtex), check_existing=True); im.image.colorspace_settings.name = "Non-Color"; L.new(mp.outputs[0], im.inputs[0]); sc_ = N.new("ShaderNodeSeparateColor"); L.new(im.outputs[0], sc_.inputs[0]); fd = mr(dist, fade[0], fade[1], 1., 0.)
    c = T._mix(N, L, c, _hx(a[2]), M_("MULTIPLY", M_("MULTIPLY", sc_.outputs[1], fd), glint)); fc = T._mix(N, L, _hx(foam[0]), _hx(foam[1]), st); fc = T._mix(N, L, T._mix(N, L, fc, (.70, .76, .96, 1), 1., "MULTIPLY"), fc, sh); c = T._mix(N, L, c, fc, M_("MULTIPLY", sc_.outputs[0], fd)); m_cap = None
    if cap is not None:
        no = N.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 1.1; no.inputs["Detail"].default_value = 1.; L.new(of.outputs[0], no.inputs["Vector"]); q = N.new("ShaderNodeValue"); q.outputs[0].default_value = cap; m_cap = q.outputs[0]
        h_ = M_("SUBTRACT", M_("ADD", sp.outputs["Z"], M_("MULTIPLY", M_("SUBTRACT", no.outputs[0], .5), .9)), m_cap); c = T._mix(N, L, c, fc, mr(h_, 0., .05))
    c = T._mix(N, L, c, T._mix(N, L, _hx(haze[0]), _hx(haze[1]), st), mr(dist, hz[0], hz[1], 0., 1.))
    em = N.new("ShaderNodeEmission"); L.new(c, em.inputs["Color"]); o = N.new("ShaderNodeOutputMaterial"); L.new(em.outputs[0], o.inputs[0]); return m, m_cap
class Sea:
    """height field: waves = (A, wavelength, direction in degrees, speed in m/frame, phase, sharpness 1..3). h(x, y, f) works for numbers and arrays; set(f) after the camera is placed"""
    def __init__(s, name, waves, mat, R=150., n=190, c=(0, 0), s_=5., r0=30., ol=.0032, flat=None, inkr=(14., 40.)):
        s.w, s.c, s.r0, s.ol, s.amp, s.flat, s.inkr = waves, c, r0, ol, 1., flat, inkr; u = np.linspace(-1, 1, n); g = R * np.sinh(s_ * u) / math.sinh(s_); X, Y = np.meshgrid(g + c[0], g + c[1]); s.X, s.Y = X.ravel(), Y.ravel()
        F_ = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]; s.a = Dyn(name, n * n, F_, mat); s.b = Dyn(name + "_ink", n * n, [q[::-1] for q in F_], HULLM); s.b.o.visible_shadow = False; s.a.o.visible_shadow = False; s.objs = [s.a.o, s.b.o]
    def h(s, x, y, f):
        z = 0
        for A_, L_, d, v, p, k in s.w:
            a = D2(d); q = (x * math.cos(a) + y * math.sin(a) - v * f) * TAU / L_ + p; t = (np.sin(q) + 1) / 2; z = z + A_ * (2 * t ** k - 1)
        z = z * s.amp / (1 + ((x - s.c[0]) ** 2 + (y - s.c[1]) ** 2) / s.r0 ** 2); return z if s.flat is None else s.flat(x, y, z, f)
    def n(s, x, y, f, e=.25): return V((float(s.h(x - e, y, f) - s.h(x + e, y, f)), float(s.h(x, y - e, f) - s.h(x, y + e, f)), 2 * e)).normalized()
    def set(s, f):
        e = .05; X, Y = s.X, s.Y; Z = s.h(X, Y, f); nx, ny = (s.h(X - e, Y, f) - s.h(X + e, Y, f)) / (2 * e), (s.h(X, Y - e, f) - s.h(X, Y + e, f)) / (2 * e); q = 1 / np.sqrt(nx * nx + ny * ny + 1); s.a.set(np.stack([X, Y, Z], 1)); c = cam.location; d = np.sqrt((X - c.x) ** 2 + (Y - c.y) ** 2 + (Z - c.z) ** 2); t = np.clip((d - s.inkr[0]) / (s.inkr[1] - s.inkr[0]), 0, 1); w = s.ol * d * (1 - t * t * (3 - 2 * t)) - .02 * t; s.b.set(np.stack([X + nx * q * w, Y + ny * q * w, Z + q * w], 1))
# ================================================================ the four toys (our own design)
def _bl(m):
    """the plastic can bleach: object colour 1 = fresh, 0 = white"""
    N, L = m.node_tree.nodes, m.node_tree.links; em = next(n for n in N if n.bl_idname == "ShaderNodeEmission"); i = em.inputs["Color"]; src = i.links[0].from_socket; oi = N.new("ShaderNodeObjectInfo"); s = N.new("ShaderNodeSeparateColor"); L.new(oi.outputs["Color"], s.inputs[0]); bw = N.new("ShaderNodeRGBToBW"); L.new(src, bw.inputs[0]); return N, L, i, src, s.outputs[0], bw.outputs[0]
def plastic(name, col, shade, lum=None, white="#fffdf4"):
    m = soft("toy_" + name, col, shade=shade, lo=0., hi=1.2, gloss=.5, gloss_lo=.12, gloss_hi=.42)
    if lum:
        N, L, i, src, k, bw = _bl(m); g = T._math(N, L, "MULTIPLY", bw, 1 / lum, True); w = T._mix(N, L, (.66, .70, .90, 1), _hx(white), T._math(N, L, "MULTIPLY", T._math(N, L, "SUBTRACT", g, .62), 2.6, True)); L.new(T._mix(N, L, w, src, k), i)
    return m
YEL = plastic("yel", "#ffd01c", (.90, .62, .50), .66); BILL = plastic("bill", "#ff8420", (.80, .50, .52), .40, "#ffe9d2"); BRED = plastic("bred", "#ee3b30", (.66, .42, .60), .24); BBEL = plastic("bbel", "#ff9a72", (.80, .58, .62), .46); FGRN = plastic("fgrn", "#3fc94a", (.48, .62, .60)); FBEL = plastic("fbel", "#d3f47c", (.66, .74, .62)); TBLU = plastic("tblu", "#3d9cff", (.52, .56, .86)); TSHL = plastic("tshl", "#2458d8", (.56, .52, .82)); TPAT = plastic("tpat", "#6fc2ff", (.58, .60, .88)); CHK = plastic("chk", "#ff9c50", (.9, .7, .7), .5); TEETH = soft("toy_teeth", "#ffffff", shade=(.80, .80, .95), lo=0., hi=1.1); EYEW = soft("toy_eyew", "#ffffff", shade=(.84, .86, .98), lo=-.2, hi=.9); LENS = soft("toy_lens", "#241a38", shade=(.7, .7, .9), lo=0., hi=1.4); GLN = selflit("toygl", "#ffffff", 1.05); TONG = soft("toy_tong", "#ff6f86", shade=(.74, .52, .66), lo=0., hi=1.2)
class Eye:
    def __init__(s, par, n, loc, r, lidm, ol, yaw=0., pup=.46):
        s.e = _em(n); s.e.parent = par; s.e.location = loc; s.e.scale = r; s.e.rotation_euler = (0, 0, yaw); k = ol / (sum(r) / 3); w = T.ell(n + "w", (1, 1, 1), (0, 0, 0), EYEW, c="noline", seg=26, rings=16); w.parent = s.e; _hull(w, k * .9, taper=0.); s.p = _em(n + "p"); s.p.parent = s.e; q = pup * r[0]
        p = T.ell(n + "pu", (q / r[0], .20, q * 1.12 / r[2]), (0, 0, 0), INKT, c="noline", seg=20, rings=12); p.parent = s.p
        for i, (x, z, g) in enumerate(((-.17, .20, .19), (.17, -.20, .09))): o = T.ell(f"{n}g{i}", (g, .06, g * r[0] / r[2]), (x, -.175, z), GLN, c="noline", seg=12, rings=8); o.parent = s.p; o.visible_shadow = False
        s.l = _em(n + "l"); s.l.parent = s.e; bm = T.bm_sphere(1.10, 26, 16); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, -1), clear_outer=True); o = T.mesh_obj(n + "ld", bm, lidm, "noline"); o.parent = s.l; _hull(o, k * .8, taper=0.); t = torus(n + "lr", 1.09, k * .62, (0, 0, 0), (0, 0, 0), INKT, c="noline", seg=30, rs=6); t.parent = s.l; t.visible_shadow = False
        s.cl = pline(n + 'cl', [V((.74 * math.sin(a), .10 - .42 * math.cos(a), math.sqrt(1.13 ** 2 - (.74 * math.sin(a)) ** 2 - (.10 - .42 * math.cos(a)) ** 2))) for a in (lerp(-1.35, 1.35, i / 10) for i in range(11))], k * .75); s.cl.parent = s.l
    def set(s, lid=0., look=(0, 0), tilt=0.):
        x, z = look; y = -math.sqrt(max(.1, 1 - (x * .5) ** 2 - (z * .5) ** 2)) * .86; s.p.location = (x * .5, y, z * .5); s.l.rotation_euler = Euler((lerp(-1.25, 1.50, lid), tilt, 0), "XYZ"); show(s.cl, ss((lid - .80) / .16)); s.l.scale = (1 + .13 * ss((lid - .54) / .10),) * 3  # a shutting lid clears the pupil and its lights
def _on(x, z, c, r, k=1.0): return V((c[0] + x, c[1] - r[1] * k * math.sqrt(max(0, 1 - (x / r[0]) ** 2 - (z / r[2]) ** 2)), c[2] + z))
class Toy:
    """kind = duck | beaver | frog | turtle, about 1.1 high, swims with its water line at z = 0, front to -y.
    put(p, yaw, k, up, pitch, roll) and act(...) every frame. s.root = everything; s.h = head (turns)"""
    WL = .14
    def __init__(s, kind, name, ol=.014, glasses=False, fine=1.):
        s.kind, s.n = kind, name; s.root = _em(name); s.root.rotation_mode = "QUATERNION"; b = s.b = _em(name + "b"); b.parent = s.root; b.location = (0, 0, -s.WL); h = s.h = _em(name + "h"); h.parent = b; s.w = []; s.eyes = []; s.jaw = None; g = dict(seg=int(36 * fine), rings=int(22 * fine)); n = name
        J = lambda o, par, k=1., e=False: I(o, ol * k, par, e)
        if kind == "duck":
            def bod(x, y, z):
                t = max(0, (y - .15) / .85); zz = z * .33 + .52 * t ** 2.2 * (1 - .15 * abs(x)) + .05 * max(0, -y); return x * .42 * (1 - .60 * t ** 1.6), y * .52 + .10 * t, (zz if zz > -.22 else -.22 + (zz + .22) * .25) + .28
            J(shape(n + "bd", YEL, bod, **g), b); s.hp = V((0, -.20, .80)); h.location = s.hp; R = (.315, .30, .30); J(shape(n + "hd", YEL, lambda x, y, z: (x * R[0], y * R[1], z * R[2]), **g), h)
            J(balls(n + "tf", [((0, .02, .30), (.035, .035, .085)), ((.055, .03, .285), (.030, .030, .065)), ((-.055, .03, .285), (.030, .030, .065))], YEL, 14, 10), h, .8)
            up = shape(n + "bu", BILL, lambda x, y, z: (x * (.185 - .02 * y), y * .19, z * .052 + .22 * max(0, -y * .19) ** 1.5 * 2. + .028 * (1 - x * x) * (z > 0)), 30, 16); up.location = (0, -.335, -.045); J(up, h, .9); s.jaw = _em(n + "j"); s.jaw.parent = h; s.jaw.location = (0, -.22, -.075); lo = shape(n + "bl", BILL, lambda x, y, z: (x * .150, y * .155, z * .045), 26, 14); lo.location = (0, -.10, -.012); J(lo, s.jaw, .85); to = T.ell(n + "to", (.10, .10, .02), (0, -.10, .022), TONG, c="noline", seg=18, rings=8); to.parent = s.jaw
            for q in (-1, 1): s.eyes.append(Eye(h, f"{n}e{q}", (q * .122, -.225, .085), (.112, .085, .140), YEL, ol, q * .22)); c = T.ell(f"{n}c{q}", (.050, .02, .034), _on(q * .225, -.055, (0, 0, 0), R, .97), CHK, c="noline", seg=16, rings=8); c.rotation_euler = (0, 0, q * .75); c.parent = h; c.visible_shadow = False
            for q in (-1, 1): e = _em(f"{n}w{q}"); e.parent = b; e.location = (q * .375, -.12, .40); w = shape(f"{n}wg{q}", YEL, lambda x, y, z: (x * .075, y * .28 + .20, z * .155 * (1 - .28 * y) + .13 * max(0, y) ** 2 - .04), 28, 16); J(w, e, .9); s.w.append((e, q))
        elif kind == "beaver":
            J(shape(n + "bd", BRED, lambda x, y, z: (x * .38 * (1 - .18 * z), y * .36 * (1 - .18 * z), max(z * .40, -.30) + .32), **g), b); be = shape(n + "bb", BBEL, lambda x, y, z: (x * .27, y * .10 - .275, z * .28 + .30), 28, 16); J(be, b, .5); s.hp = V((0, -.06, .86)); h.location = s.hp; R = (.34, .30, .29); J(shape(n + "hd", BRED, lambda x, y, z: (x * R[0], y * R[1], z * R[2]), **g), h)
            for q in (-1, 1): J(T.ell(f"{n}er{q}", (.085, .05, .085), (q * .27, .04, .235), BRED, c="noline", seg=20, rings=12), h, .9); T.ell(f"{n}ei{q}", (.048, .02, .048), (q * .27, -.008, .235), BBEL, c="noline", seg=14, rings=8).parent = h; s.eyes.append(Eye(h, f"{n}e{q}", (q * .128, -.225, .080), (.105, .080, .128), BRED, ol, q * .22))
            te = [ib(f"{n}t{q}", .066, .035, .105, (q * .036, -.320, -.158), TEETH, ol * .55, h) for q in (-1, 1)]; J(balls(n + "mz", [((-.085, -.265, -.085), (.115, .085, .080)), ((.085, -.265, -.085), (.115, .085, .080))], BBEL, 22, 14), h, .7); J(T.ell(n + "ns", (.062, .045, .042), (0, -.345, -.030), INKT, c="noline", seg=18, rings=10), h, 0); T.ell(n + "ng", (.016, .010, .010), (-.02, -.388, -.018), GLN, c="noline", seg=10, rings=6).parent = h
            ta = _em(n + "ta"); ta.parent = b; ta.location = (0, .26, .14); ta.rotation_euler = (.55, 0, 0); J(shape(n + "tl", soft("toy_btail", "#8f2436", shade=(.62, .5, .66), lo=0., hi=1.2, gloss=.4), lambda x, y, z: (x * .19 * (1 + .25 * y), y * .30 + .28, z * .05), 28, 14), ta); z_ = .052; J(tubes(n + "tx", [((a, .10, z_), (a + .20, .46, z_)) for a in (-.16, -.06, .04)][:2] + [((a, .10, z_), (a - .20, .46, z_)) for a in (.16, .06)], ol * .35, INKT), ta, 0)
            for q in (-1, 1): e = _em(f"{n}w{q}"); e.parent = b; e.location = (q * .33, -.10, .46); J(shape(f"{n}wg{q}", BRED, lambda x, y, z: (x * .070, y * .15 - .13, z * .070), 20, 12), e, .85); s.w.append((e, q))
        elif kind == "frog":
            J(shape(n + "bd", FGRN, lambda x, y, z: (x * .43, y * .44, max(z * .32, -.20) + .26 + .05 * max(0, -y)), **g), b); J(shape(n + "bb", FBEL, lambda x, y, z: (x * .29, y * .08 - .375, z * .19 + .26), 28, 16), b, .5); s.hp = V((0, -.16, .66)); h.location = s.hp; R = (.40, .33, .235); J(shape(n + "hd", FGRN, lambda x, y, z: (x * R[0], y * R[1], z * R[2]), **g), h); J(balls(n + "eb", [((q * .195, -.05, .205), (.135, .12, .135)) for q in (-1, 1)], FGRN, 24, 14), h)
            for q in (-1, 1): s.eyes.append(Eye(h, f"{n}e{q}", (q * .195, -.105, .215), (.112, .085, .118), FGRN, ol, q * .10)); c = T.ell(f"{n}c{q}", (.05, .02, .034), _on(q * .29, -.055, (0, 0, 0), R, .96), CHK, c="noline", seg=16, rings=8); c.rotation_euler = (0, 0, q * .8); c.parent = h
            pline(n + "mo", [_on(.25 * math.sin(a), -.035 - .075 * math.cos(a), (0, 0, 0), R, 1.0) for a in (lerp(-1.45, 1.45, i / 14) for i in range(15))], ol * .75).parent = h
            for q in (-1, 1): e = _em(f"{n}w{q}"); e.parent = b; e.location = (q * .33, -.22, .24); J(balls(f"{n}wg{q}", [((q * .04, -.08, -.02), (.070, .11, .075)), ((q * .06, -.19, -.06), (.085, .06, .04))], FGRN, 18, 12), e, .85); s.w.append((e, q)); J(T.ell(f"{n}th{q}", (.14, .24, .17), (q * .37, .17, .20), FGRN, c="noline", seg=24, rings=14), b, .9)
        else:
            J(shape(n + "bd", TBLU, lambda x, y, z: (x * .46, y * .52, max(z * .16, -.14) + .17), **g), b); J(shape(n + "sh", TSHL, lambda x, y, z: (x * .42, y * .46 + .03, max(z, -.12) * .46 + .24), **g), b); s.hp = V((0, -.50, .58)); h.location = s.hp; R = (.27, .26, .25); it = []
            for a, z in ((0, .97), *((k * TAU / 5 + .3, .60) for k in range(5)), *((k * TAU / 7, .22) for k in range(7))): q = math.sqrt(max(0, 1 - z * z)); c = V((.42 * q * math.sin(a), -.46 * q * math.cos(a) + .03, .46 * z + .24)); it.append((c * 1.0, (.105 if z > .3 else .075, .105 if z > .3 else .08, .045 if z > .9 else .075)))
            J(balls(n + "pt", it, TPAT, 16, 10), b, .55); nk = rod(n + "nk", V((0, -.30, .20)), V((0, -.47, .48)), .13, TBLU, c="noline"); I(nk, 0, b); J(shape(n + "hd", TBLU, lambda x, y, z: (x * R[0], y * R[1], z * R[2]), **g), h)
            for q in (-1, 1): s.eyes.append(Eye(h, f"{n}e{q}", (q * .108, -.190, .070), (.096, .075, .120), TBLU, ol, q * .22)); c = T.ell(f"{n}c{q}", (.042, .02, .03), _on(q * .20, -.06, (0, 0, 0), R, .96), CHK, c="noline", seg=16, rings=8); c.rotation_euler = (0, 0, q * .8); c.parent = h
            pline(n + "mo", [_on(.12 * math.sin(a), -.065 - .055 * math.cos(a), (0, 0, 0), R, 1.0) for a in (lerp(-1.4, 1.4, i / 12) for i in range(13))], ol * .7).parent = h
            for q in (-1, 1):
                for j, (x, y, l) in enumerate(((.38, -.24, .24), (.36, .30, .16))): e = _em(f"{n}w{q}{j}"); e.parent = b; e.location = (q * x, y, .15); w = shape(f"{n}wg{q}{j}", TBLU, lambda X, Y, Z, l=l: (q * (X * l + l * .8), Y * .11 - .10 * X * X, Z * .045), 22, 12); J(w, e, .85); s.w.append((e, q))
        s.gl = _em(n + "gl"); s.gl.parent = h; s.glz = None
        if glasses:
            ex, ey, ez = {"duck": (.128, -.335, .085), "beaver": (.130, -.325, .080), "frog": (.195, -.20, .21), "turtle": (.11, -.28, .07)}[kind]; s.gl.location = (0, ey, ez); s.glz = (0, ey, ez); L_ = []; RIM = soft("toy_rim", "#ff3f7a", shade=(.62, .46, .76), lo=0., hi=1.2, gloss=.5)
            for q in (-1, 1):
                def ln(x, y, z, q=q): a = math.copysign(abs(x) ** .55, x); c = math.copysign(abs(z) ** .55, z); return q * ex * 1.10 + a * .118, y * .024 + .10 * (abs(q * ex + a * .118)) ** 1.6 * 1.6, c * .088 - .03 * (a * q < 0) * 0 - .012 * c * 0
                o = shape(f"{n}ln{q}", LENS, ln, 32, 16); J(o, s.gl, 1.05); 
                for (x, z, w, l) in ((-.045, .028, .013, .05), (-.012, .036, .009, .03)): t = tubes(f"{n}lg{q}{x}", [((q * ex * 1.10 + x - l * .4, -.012, z - l * .5), (q * ex * 1.10 + x + l * .4, -.012, z + l * .5))], w, GLN); t.parent = s.gl
                A(s.gl, tubes(f"{n}la{q}", [((q * (ex * 1.1 + .10), .050, .035), (q * .318, .28, .015))], .015, RIM), ol * .8)
            A(s.gl, tubes(n + "lb", [((-.035, -.004, .05), (.035, -.004, .05))], .020, RIM), ol * .8)
        s.all = [s.root, *s.root.children_recursive]; s.up = V((0, 0, 1)); s.act()
    def put(s, p, yaw=0., k=1., up=None, pitch=0., roll=0., sq=1.):
        """yaw, pitch (nose down), roll in degrees; up = normal of the water"""
        s.root.location = p; q = Euler((D2(pitch), D2(roll), D2(yaw))).to_quaternion(); s.root.rotation_quaternion = (V((0, 0, 1)).rotation_difference(up) @ q) if up is not None else q; k = max(k, 1e-4); s.root.scale = (k * sq ** -.5, k * sq ** -.5, k * sq); return s
    def act(s, lid=.42, look=(0, 0), yaw=0., nod=0., tilt=0., beak=0., wing=0., bleach=0., slip=0., glass=1., lids=None, ltilt=0., stretch=0.):
        """head: yaw/nod/tilt in degrees; lid 0 wide open .. 1 shut (lids = one value per eye); beak 0..1; wing 0..1 lifted; slip = sunglasses pushed up on the forehead"""
        s.h.rotation_euler = (D2(nod), D2(tilt), D2(yaw)); s.h.location = s.hp + V((0, 0, stretch))
        for i, e in enumerate(s.eyes): e.set(lids[i] if lids else lid, look, (ltilt if i else -ltilt))
        if s.jaw: s.jaw.rotation_euler = (.62 * beak, 0, 0)
        for e, q in s.w: e.rotation_euler = (0, -q * wing * 1.25, q * wing * .55) if s.kind != "turtle" else (0, -q * (wing - .1), 0)
        if s.glz: s.gl.location = V(s.glz) + V((0, .215 * slip ** 1.6, .185 * slip)); s.gl.rotation_euler = (-.95 * slip, 0, 0); s.gl.scale = (max(glass, 1e-4),) * 3
        c = (1 - bleach, 1, 1, 1)
        if getattr(s, "_c", None) != c: s._c = c; [setattr(o, "color", c) for o in s.all]
        return s
    def hide(s, h=True): [setattr(o, "hide_render", h) for o in s.all]
def swim(t, sea, x, y, f, yaw=0., k=1., amt=.8, dz=0., **m):
    """float on the sea: rides and leans with the wave"""
    up = V((0, 0, 1)).lerp(sea.n(x, y, f, .35 * k), amt).normalized(); return t.put(V((x, y, float(sea.h(x, y, f)) + dz)), yaw, k, up, **m)
def bake(t, name, ring=False):
    """freeze a toy in its present pose into one mesh (for flocks)"""
    bpy.context.view_layer.update(); inv = t.root.matrix_world.inverted(); bm = bmesh.new(); mats = []
    for o in t.root.children_recursive:
        if o.type != "MESH": continue
        me = o.data.copy(); me.transform(inv @ o.matrix_world); m = o.data.materials[0]
        if m not in mats: mats.append(m)
        k = mats.index(m); n0 = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table(); 
        for fc in bm.faces[n0:]: fc.material_index = k
        bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in mats]; me.shade_smooth(); return me
def inst(name, me): o = bpy.data.objects.new(name, me); T.link(o, "noline"); o.rotation_mode = "QUATERNION"; return o
def lod(me, k, name):
    """lighter copy of a baked mesh for far away"""
    o = bpy.data.objects.new("lodt", me); T.link(o, "noline"); m = o.modifiers.new("d", "DECIMATE"); m.ratio = k; bpy.context.view_layer.update(); q = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); q.name = name; bpy.data.objects.remove(o); q.shade_smooth(); return q
def bput(o, sea, x, y, f, yaw=0., k=1., amt=.7, roll=0.): o.location = (x, y, float(sea.h(x, y, f)) - .0); up = V((0, 0, 1)).lerp(sea.n(x, y, f, .4), amt).normalized(); o.rotation_quaternion = V((0, 0, 1)).rotation_difference(up) @ Euler((0, D2(roll), D2(yaw))).to_quaternion(); o.scale = (k,) * 3
def flockmesh(kinds=("duck",), ol=.020, fine=.55, glasses=False):
    M = {}
    for q in kinds: t = Toy(q, "bk" + q, ol, glasses, fine); t.act(lid=.25, look=(0, .1)); M[q] = bake(t, "me_" + q); [bpy.data.objects.remove(o) for o in t.all]
    return M
# ================================================================ foam, splashes, wipes
FOAMM = soft("ice_foam", "#ffffff", shade=(.74, .82, .98), lo=-.1, hi=1.)
def ringm(name, r=.50, w=.07, seed=1, sy=1.18, mat=None):
    """wobbly ring of foam round a swimmer"""
    q = random.Random(seed); ph = q.uniform(0, 6); bm = bmesh.new(); n, m = 96, 8; R = []
    for i in range(n): a = TAU * i / n; rr = r * (1 + .05 * math.sin(3 * a + ph) + .04 * math.sin(5 * a + 2 * ph)); ww = w * (1 + .45 * math.sin(4 * a + ph) + .2 * math.sin(7 * a)); R.append([bm.verts.new(((rr + ww * math.cos(b)) * math.cos(a), (rr + ww * math.cos(b)) * math.sin(a) * sy, .035 * math.sin(b))) for b in (TAU * j / m for j in range(m))])
    for i in range(n): [bm.faces.new((R[i][j], R[(i + 1) % n][j], R[(i + 1) % n][(j + 1) % m], R[i][(j + 1) % m])) for j in range(m)]
    o = T.mesh_obj(name, bm, mat or FOAMM, "noline"); o.rotation_mode = "QUATERNION"; o.visible_shadow = False; return o
DROPM = soft("ice_drop", "#c4efff", shade=(.62, .78, .98), lo=0., hi=1.1, gloss=.8)
class Splash:
    """big cartoon splash: drops thrown up plus a growing ring; call off() then go() every frame"""
    def __init__(s, name, n=16, r=.10, ol=.012): s.o = [I(T.ell(f"{name}{i}", (r * (.6 + .5 * ((i * 7) % 5) / 4),) * 3, (0, 0, 0), DROPM if i % 3 else FOAMM, c="noline", seg=16, rings=10), ol, e=False) for i in range(n)]; s.r = [ringm(f"{name}r{i}", 1., .10, i + 3, 1.) for i in range(2)]
    def off(s): [show(o, 0) for o in (*s.o, *s.r)]
    def go(s, f, t0, p, k=1., life=30, v=.10, vz=.17, g=.0105, z0=0., clear=False, rk=1.):
        t = f - t0
        if t <= 0: return
        for i, o in enumerate(s.o):
            r = random.Random(i * 11 + 5); a = i * 2.39996; h = vz * r.uniform(.55, 1.15) * k; q = v * r.uniform(.35, 1.) * k; z = h * t - g * k * t * t / 2
            if z < -.15 * k or (clear and (math.sin(a) < .5 and abs(math.cos(a)) < .85 or i % 3 == 1)): continue
            o.location = (p[0] + q * math.cos(a) * t, p[1] + q * math.sin(a) * t, p[2] + z); show(o, k * (1 - ss((t - life + 6) / 6)) * min(1, t / 2.) * (1 - .75 * min(1, t * g / (2 * h / k + 1e-6)))); o.scale.z *= 1 + .5 * max(0, 1 - t / 8)
        for i, o in enumerate(s.r):
            u = (t - i * 4) / (life - i * 4)
            if 0 < u < 1 and rk > .05: o.location = (p[0], p[1], p[2] + z0 - .16 * k * ss((u - .60) / .40)); q = k * rk * (.35 + 1.7 * eo(u, 2)); o.scale = (q, q, k * 1.4 * (1 - u) + .02)
def aurora():
    """three curtains of light and a field of stars, 100 m away; set(f) lets them glide down into the picture (954-985)"""
    e = _em("aurora"); AU = []
    for i, (c, y, z, h, ph) in enumerate((("#4affb0", 100, 40, 22, 0.), ("#ff7ad0", 104, 52, 18, 1.7), ("#58d8ff", 108, 30, 20, 3.1))):
        for k in range(4):
            bm = bmesh.new(); R = []; hh = h * (1 - .22 * k)
            for j in range(61): x = -75 + 150 * j / 60; w = 6 * math.sin(x * .055 + ph) + 3 * math.sin(x * .12 + ph * 2); R.append([bm.verts.new((x, y - k * .5, z + w)), bm.verts.new((x, y - k * .5, z + w + hh * (.75 + .25 * math.sin(x * .21 + ph))))])
            [bm.faces.new((p[0], q[0], q[1], p[1])) for p, q in zip(R, R[1:])]; o = T.mesh_obj(f"au{i}{k}", bm, selflit(f"au{i}", c, 1., .17), "noline", smooth=False); o.visible_shadow = False; o.parent = e; AU.append((o, ph + k * .15))
    r = random.Random(5); st = balls("arstars", [((r.uniform(-70, 70), 118, r.uniform(26, 165)), r.uniform(.16, .36)) for _ in range(110)], selflit("ar_star", "#fff6d0", 1.1), 8, 6); st.visible_shadow = False; st.parent = e
    def put(f):
        q = 150 * math.exp(-(f - 954) / 6) if f > 954 else 150 + 25 * (954 - f)
        for o, p in AU: o.location = (4 * math.sin(f * .035 + p), 0, q + 2.2 * math.sin(f * .05 + p * 2))
        st.location = (0, 0, q); [setattr(o, "hide_render", f < 953) for o in e.children_recursive]
    return e, put
AR0 = (964, 0, 986, (-.1, -4.9, 1.9), (-.1, 3.0, 8.2), 44, (-.15, -4.9, 1.8), (-.15, 3.0, 4.9), 44, .8, 8, V((-.6, 0, .6)), .0)      # first look of the Arctic; the circles end on the same piece of sky
class Wipe:
    """wall of white foam that runs over the picture from below to above; set(u), u = 0 below .. .5 covers all .. 1 gone above; after cams()"""
    def __init__(s, name="wipe", seed=4):
        r = random.Random(seed); it = []
        for j in range(15):
            for i in range(9): e = min(j, 14 - j); q = .115 if e > 1 else .15 + .03 * e; it.append((((i - 4) * .16 + r.uniform(-.04, .04) + .08 * (j % 2), r.uniform(-.0, .02), (j - 7) * .19 + r.uniform(-.05, .05)), q * r.uniform(.95, 1.35)))
        s.e = _em(name); s.e.parent = cam; b = balls(name + "b", it, selflit("wipe", "#ffffff"), 18, 12); b.parent = s.e; b.rotation_euler = (-math.pi / 2, 0, 0); b.visible_shadow = False; q = _hull(b, .018, taper=0); bk = box(name + 'bk', 1.5, .02, 2.1, (0, -.085, 0), selflit('wipe', '#ffffff')); bk.parent = b; bk.visible_shadow = False; T_ = [(c, .07 * r.uniform(.6, 1.1)) for c, _ in it[::3]]; k = balls(name + "c", [((c[0], -.20, c[2]), (g, .02, g * .75)) for c, g in T_], selflit("wipe2", "#dcf1ff"), 14, 8); k.parent = b; k.visible_shadow = False
        B = []      # bubbles in the foam, so that the full wall is a picture of its own
        for _ in range(4000):
            g = r.choice((.034, .046, .060, .080, .105)); c = (r.uniform(-.52, .52), r.uniform(-.92, .92))
            if all(math.hypot(c[0] - d[0], c[1] - d[1]) > g + h + .022 for *d, h in B): B.append((*c, g))
            if len(B) >= 64: break
        for n_, col, m_ in (("d", "#bfe9ff", 0), ("e", "#ffd3ec", 1), ("f", "#d9d2ff", 2)):
            o = balls(name + n_, [((x, -.24, z), (g, .012, g)) for j, (x, z, g) in enumerate(B) if j % 3 == m_], selflit("wipe" + n_, col), 28, 10); o.parent = b; o.visible_shadow = False; _hull(o, .0075, taper=0)
        o = balls(name + "g", [((x - .36 * g, -.268, z + .36 * g), (.30 * g, .008, .20 * g)) for x, z, g in B], selflit("wipe", "#ffffff"), 14, 8); o.parent = b; o.visible_shadow = False
    def set(s, u):
        on = 0 < u < 1; q = .50; z = 12 / cam.data.lens * q; s.e.location = (0, lerp(-2.75, 2.75, u) * z, -q); s.e.scale = (z if on else 1e-5,) * 3; [setattr(o, "hide_render", not on) for o in s.e.children_recursive]
# ================================================================ small things of the story
def fir(name, h=2.6, r=.8, snow=True, col="#1f7a5c", ol=.02, n=4):
    e = _em(name); I(rod(name + "t", V((0, 0, -.1)), V((0, 0, h * .30)), .09 * r, WOODP, c="noline"), ol, e, False); m = T.toon("fir" + col[1:], col, shadow=(.50, .52, .80), ao=False); sn = T.toon("firsnow", "#ffffff", shadow=(.70, .74, .98), ao=False)
    for i in range(n):
        z = h * (.18 + .20 * i); q = r * (1 - .20 * i); z1 = z + h * (.34 if i < n - 1 else .24); bm = bmesh.new(); k = 26; bot = [bm.verts.new((q * (1 + .10 * math.cos(9 * TAU * j / k)) * math.cos(TAU * j / k), q * (1 + .10 * math.cos(9 * TAU * j / k)) * math.sin(TAU * j / k), z - .05 * math.cos(9 * TAU * j / k))) for j in range(k)]; md = [bm.verts.new((q * .46 * math.cos(TAU * j / k), q * .46 * math.sin(TAU * j / k), lerp(z, z1, .56 + .07 * math.cos(6 * TAU * j / k)))) for j in range(k)]; tp = bm.verts.new((0, 0, z1)); c = bm.verts.new((0, 0, z + .10))
        for j in range(k): a, b = j, (j + 1) % k; bm.faces.new((bot[a], bot[b], md[b], md[a])); t_ = bm.faces.new((md[a], md[b], tp)); t_.material_index = int(snow); bm.faces.new((bot[b], bot[a], c))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); I(T.mesh_obj(f"{name}c{i}", bm, [m, sn], "noline"), ol, e, False)
    return e
def mountain(name, pts, y, col="#6f86c8", snow="#ffffff", ol=.12, depth=4., base=-1.):
    """painted-looking ridge: pts = (x, height); sharp facets, white tops with a zigzag edge"""
    e = _em(name); r = random.Random(len(name)); mt = T.toon("mt" + col[1:], col, shadow=(.60, .60, .86), ao=False, grad=.3); sn = T.toon("mtsnow", snow, shadow=(.70, .76, 1.), ao=False, grad=.2)
    for i, (x, h) in enumerate(pts):
        w = h * r.uniform(.62, .80); bm = bmesh.new(); k = 11; tp = bm.verts.new((x + .04 * h, y, h)); R1 = []; R2 = []
        for j in range(k): a = TAU * j / k; zz = 1 if j % 2 else -1; q = .36 + .10 * zz; R1.append(bm.verts.new((x + .04 * h + w * q * math.cos(a), y + depth * q * math.sin(a), h * (1 - q * 1.02) + base * q * 0))); R2.append(bm.verts.new((x + w * 1.05 * math.cos(a) * (1 + .06 * zz), y + depth * math.sin(a), base)))
        for j in range(k): b = (j + 1) % k; t_ = bm.faces.new((R1[j], R1[b], tp)); t_.material_index = 1; bm.faces.new((R2[j], R2[b], R1[b], R1[j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{name}{i}", bm, [mt, sn], "noline", smooth=False); I(o, ol, e, False)
    return e
def duckscarf(t, col="#e8323c", ol=.012):
    """tiny scarf for a duck, two ends hanging at its left"""
    m = soft("dscarf" + col[1:], col, shade=(.62, .46, .74), lo=0., hi=1.2); w = soft("dscarfw", "#fff6e6", shade=(.76, .72, .9), lo=0., hi=1.2); r = torus(t.n + "sc", .235, .062, (0, -.13, .565), (.18, 0, 0), m, c="noline", seg=36, rs=12); r.scale = (1.02, 1.0, 1.); I(r, ol, t.b, False)
    e = _em(t.n + "sce"); e.parent = t.b; e.location = (.17, -.31, .54)
    for i, (a, l) in enumerate(((.22, .26), (-.18, .20))): b = shape(f"{t.n}se{i}", m, lambda x, y, z, l=l: (x * .055, y * .028, z * l / 2 - l / 2), 18, 12); b.rotation_euler = (-.25, a, 0); I(b, ol, e, False); s = shape(f"{t.n}ss{i}", w, lambda x, y, z, l=l: (x * .058, y * .032, z * .022 - l * .72), 16, 8); s.rotation_euler = (-.25, a, 0); s.parent = e
    I(T.ell(t.n + "sk", (.055, .045, .05), (.17, -.33, .55), m, c="noline", seg=16, rings=10), ol * .9, t.b, False); t.all = [t.root, *t.root.children_recursive]; return e
def brick(name, col="#3a4a6a", ol=.007):
    """chunky hand telephone with an aerial, root in the middle, front to -y"""
    e = _em(name); m = sf("ph" + col[1:], col, gloss=.4); ib(name + "b", .085, .055, .20, (0, 0, 0), m, ol, e); ib(name + "s", .058, .012, .045, (0, -.030, .055), sf("phs", "#b8f08a"), ol * .5, e); I(rod(name + "a", V((.028, 0, .09)), V((.028, 0, .21)), .008, INKT, c="noline"), 0, e); b = balls(name + "k", [((x * .019, -.030, z * .021 - .045), (.007, .005, .007)) for x in (-1, 0, 1) for z in (-1, 0, 1)], sf("phk", "#fff3cf"), 8, 6); b.parent = e; return e
def coat(ch, col, k=1.22, trim=None):
    """thick coat over the body"""
    bm = C._bean_bm(C.TOR_RX * k, C.TOR_RY * k * 1.05, C.TOR_RZ * 1.03); m = soft("coat" + col[1:], col, shade=(.58, .52, .74), lo=0., hi=1.3); o = T.mesh_obj(ch.name + "_coat", bm, m, "noline"); o.parent = ch.torso; o.location = (0, 0, -.012); _hull(o, OUTLINE * .85)
    y = lambda z: -C.TOR_RY * k * 1.05 * math.sqrt(max(0, 1 - (z / (C.TOR_RZ * 1.03)) ** 2)) - .004; q = pline(ch.name + "_zip", [V((0, y(z) - .010, z)) for z in (lerp(-.16, .10, i / 8) for i in range(9))], .0045); q.parent = o
    if trim: t = torus(ch.name + "_fur", .118, .042, (0, 0, .150), (0, 0, 0), soft("fur" + trim[1:], trim, shade=(.74, .68, .82), lo=0., hi=1.2), c="noline", seg=30, rs=12); t.parent = ch.torso; _hull(t, .012, taper=0)
    return o
def beanie(ch, col, pom="#ffffff", band=None):
    shell_hat(ch, "bn", col, .44, -.50, -.05, 1.10); p = blob(ch.name + "_pom", (.062, .062, .058), (0, .01, RZ * 1.18), soft("pom" + pom[1:], pom, shade=(.76, .74, .90), lo=0., hi=1.2), "noline", 3); _add(ch, p, .011)
def specs(ch, col="#2a1a3c", r=.062):
    """round glasses"""
    m = T.flat("specs" + col[1:], col); bv = _bvh()
    for q in (-1, 1): x = q * .262 * RX + .005; p = bv.ray_cast(V((x, -1, .05 * RZ)), V((0, 1, 0)))[0]; t = torus(f"{ch.name}_sp{q}", r, .0070, (x, p.y - .020, .05 * RZ), (math.pi / 2, 0, q * .20), m, c="noline", seg=30, rs=6); t.parent = ch.head; t.visible_shadow = False
    b = pline(ch.name + "_spb", [V((-.004, -RY - .022, .05 * RZ)), V((.014, -RY - .022, .05 * RZ))], .0070, m); b.parent = ch.head
def wildhair(ch, col, n=11):
    """hair sticking out to both sides and up"""
    hairdo(ch, col, .60, -.70, .05, 1.05); m = bpy.data.materials["hr_" + ch.name]; it = []
    for q in (-1, 1): it += [((q * RX * 1.02, .03, .03), (.075, .075, .07)), ((q * RX * 1.10, .02, .12), (.085, .075, .075)), ((q * RX * .92, .03, .195), (.075, .075, .065))]
    it += [((-.06, .02, RZ * 1.05), (.07, .07, .05)), ((.06, .02, RZ * 1.07), (.075, .07, .055))]; _add(ch, balls(ch.name + "_wh", it, m, 18, 12), .012)
_face("rk_peek", lambda im, d, b, lk: (_wide(d, b, lk, .0, .075, .085, -.40, .02), F.stroke(d, F.arc(.03 + .05 * lk, .22, .13, .10, 25, 155), F.MW, taper=.3)))
# ================================================================ render without the line pass
def finish(anim, soft_=()):
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); st = {}
    def go(f):
        if not st:
            st[1] = 1; sc.render.use_freestyle = False; ng = sc.compositing_node_group; ao = [n for n in ng.nodes if n.bl_idname == "CompositorNodeAlphaOver"][0]; [ng.links.remove(l) for l in list(ao.inputs["Foreground"].links)]; ao.inputs["Foreground"].default_value = (0, 0, 0, 0)
            if os.environ.get("PREVIEW"): sc.eevee.taa_render_samples = 1; cam.data.dof.use_dof = False
        anim(f)
    run(go, soft=soft_, cut=False)
