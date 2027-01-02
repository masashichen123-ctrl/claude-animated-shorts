# "The coffin that shot back" in the Blender look: coffin, brass gun, lantern, shovel, bomb, gravestones, owl, the cast. Import after setting BLIGHT.
# Everything is in "noline" with its own ink hull, so the line pass stays off and no line can blink. No scipy anywhere.
import os, sys
_CG = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_CG, "..", "croissant3d")); sys.path.insert(1, os.path.join(_CG, "..", "barber3d"))
import look as _LK
_LK.PRESETS["grave"] = dict(top="#0d1250", mid="#26309a", hor="#7a62d8", gnd="#1c1a4a", sun=(.50, .66, -.62), col="#fff0d0", tint=(1.03, .99, .95), k=1.)
_LK.PRESETS["hall"] = dict(top="#2a5fb8", mid="#5a9ad8", hor="#ffe0b0", gnd="#7a5060", sun=(.46, .72, -.62), col="#fff0d0", tint=(1.07, 1., .88), k=1.)
_LK.PRESETS["atelier"] = dict(top="#1a2060", mid="#3a3f98", hor="#a070c0", gnd="#4a3050", sun=(-.46, .72, -.60), col="#ffe6b8", tint=(1.09, .99, .84), k=1.)
_LK.PRESETS["dusk2"] = dict(top="#2a2a80", mid="#7a4ab0", hor="#ff9a7a", gnd="#4a3a68", sun=(.44, .70, -.64), col="#ffe2b4", tint=(1.07, .99, .88), k=1.)
_LK.PRESETS["court"] = dict(top="#1a1430", mid="#2a2048", hor="#3a2a50", gnd="#1a1430", sun=(.40, .72, -.66), col="#fff0d0", tint=(1.06, 1., .90), k=1.)
from crkit import *
from crkit import _em, _hull, _cyl, _add, _tor, _solid, _px
from PIL import Image, ImageDraw, ImageFont
import crkit as _CR0
N = TOT = 1420
def cm(n, c, **k): return mk("cg_" + n, c, **k)
def ct(n, c, sh=(.60, .56, .86), **k): return T.toon("cg_" + n, c, shadow=sh, ao=False, **k)
def fl(n, c, s=1., a=None): return T.flat("cg_" + n, c, s, a)
WOODC = cm("coffin", "#c0702e", shade=(.62, .46, .70), gloss=.25); WOODC2 = cm("coffin2", "#8f4a26", shade=(.60, .46, .72)); DARK_ = fl("dark", "#170d22"); BRAS = cm("brass", "#ffc02e", shade=(.78, .50, .50), gloss=.75); BRAS2 = cm("brass2", "#e0902a", shade=(.72, .48, .58), gloss=.5)
EARTH = cm("earth", "#8a5a44", shade=(.62, .50, .78)); EARTH2 = cm("earth2", "#6f4238", shade=(.60, .50, .80)); STON = [cm(f"ston{i}", c, shade=(.60, .58, .86)) for i, c in enumerate(("#a9b0d8", "#8f98cc", "#bcb8e0", "#9ab4d0"))]; IRONB = cm("ironb", "#3a3a6a", shade=(.62, .58, .84), gloss=.2)
ZR = (0, 0, 0)
def bx(name, sx, sy, sz, loc, mat, ol=.010, par=None, bev=.012, rot=None): return hb(name, sx, sy, sz, loc, mat, min(bev, sx * .3, sy * .3, sz * .3), ol, par, rot)
def on_(o, k): on(o, k)
def track(o, d, up=(0, 0, 1)):
    """local x along d, local z as near to up as it goes"""
    x = V(d).normalized(); y = V(up).cross(x); y = y.normalized() if y.length > 1e-4 else V((0, 1, 0)); z = x.cross(y); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Matrix((x, y, z)).transposed().to_quaternion()
# ================================================================ coffin: long along x, head end at +x. root = middle of its underside
CL, CH, CT_ = 1.36, .34, .075
def chex(g=0.):
    """outline seen from above, counter-clockwise; g = grown by g"""
    a = [(-CL / 2 - g, -.17 - g * .8), (CL * .20, -.29 - g * 1.05), (CL / 2 + g, -.19 - g * .8)]; return a + [(x, -y) for x, y in a[::-1]]
def plate(name, pts, z0, z1, mat, inset=0., top=None, c="noline"):
    """solid with outline pts between z0 and z1; inset = bevel of the top"""
    bm = bmesh.new(); cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts); q = [(cx + (x - cx) * (1 - inset), cy + (y - cy) * (1 - inset * 2.0)) for x, y in pts]
    R_ = [[bm.verts.new((x, y, z0)) for x, y in pts], [bm.verts.new((x, y, z1 - (z1 - z0) * (.45 if inset else 0))) for x, y in pts]] + ([[bm.verts.new((x, y, z1)) for x, y in q]] if inset else []); n = len(pts)
    for a, b in zip(R_, R_[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(R_[0][::-1]); t = bm.faces.new(R_[-1]); t.material_index = int(top is not None); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, [mat] + ([top] if top else []), c, smooth=False)
class Coffin:
    """lid(up, tip): lifted by up, its head end raised by tip (rad) round the foot end; side(a): opened round the far long side by a. foot=False leaves the board at the foot end out"""
    def __init__(s, name="cf", foot=True, ol=.013):
        s.r = _em(name); o = chex(); i_ = [(x * (1 - .045 / abs(x) * .9), y * (1 - .040 / abs(y))) for x, y in o]; bm = bmesh.new(); n = 6; low = .15
        zt = [CH] * 6
        if not foot: zt[0] = zt[5] = CH
        A0 = [bm.verts.new((x, y, 0)) for x, y in o]; A1 = [bm.verts.new((x, y, z)) for (x, y), z in zip(o, zt)]; B1 = [bm.verts.new((x, y, z)) for (x, y), z in zip(i_, zt)]; B0 = [bm.verts.new((x, y, .05)) for x, y in i_]
        for k in range(n):
            j = (k + 1) % n
            if k == 5 and not foot:      # low sill at the foot end
                z = low; a1, a2, b1, b2 = (bm.verts.new((v.co.x, v.co.y, z)) for v in (A1[k], A1[j], B1[k], B1[j])); bm.faces.new((A0[k], A0[j], a2, a1)); bm.faces.new((a1, a2, b2, b1)); f = bm.faces.new((b1, b2, B0[j], B0[k])); f.material_index = 1
                bm.faces.new((a1, b1, B1[k], A1[k])); bm.faces.new((a2, A1[j], B1[j], b2)); continue
            bm.faces.new((A0[k], A0[j], A1[j], A1[k])); bm.faces.new((A1[k], A1[j], B1[j], B1[k])); f = bm.faces.new((B1[k], B1[j], B0[j], B0[k])); f.material_index = 1
        bm.faces.new(A0[::-1]); f = bm.faces.new(B0); f.material_index = 1; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); q = T.mesh_obj(name + "b", bm, [WOODC, cm("cfin", "#5a2f4a", shade=(.56, .48, .80))], "noline", smooth=False); A(s.r, q, ol)
        for z in (.10, .235):                       # boards: painted seams as shallow ink bars sunk in
            for sg in (-1, 1): p = [V((o[0][0] + .01, sg * (.17 + .006), z)), V((o[1][0], sg * (.29 + .006), z)), V((o[2][0] - .01, sg * (.19 + .006), z))]; t = tubeobj(f"{name}s{z}{sg}", p, .0065, WOODC2, 0, s.r, 6); t.visible_shadow = False
        for x, yy in ((-.42, .200), (.16, .287), (.46, .245)):
            for sg in (-1, 1): h = _em(f"{name}h{x}{sg}"); h.parent = s.r; h.location = (x, sg * (yy + .020), .17); A(h, tubeobj(f"{name}hb{x}{sg}", [V((-.065, 0, .015)), V((-.055, sg * .030, -.02)), V((.055, sg * .030, -.02)), V((.065, 0, .015))], .011, BRAS, 0), .006)
        s.p = _em(name + "p"); s.p.parent = s.r; s.l = _em(name + "l"); s.l.parent = s.p; g = plate(name + "t", chex(.030), 0, CT_, WOODC, .10, WOODC); A(s.l, g, ol)
        cr = [(-.045, .20), (.045, .20), (.045, .045), (.15, .045), (.15, -.045), (.045, -.045), (.045, -.30), (-.045, -.30), (-.045, -.045), (-.15, -.045), (-.15, .045), (-.045, .045)]; k = plate(name + "c", [(.12 + y, -x) for x, y in cr][::1], CT_ - .01, CT_ + .020, BRAS); A(s.l, k, .008)
        s.lid()
    def lid(s, up=0., tip=0.): s.p.location = (-CL / 2, 0, CH + .004); s.p.rotation_euler = (0, -tip, 0); s.l.location = (CL / 2, 0, up)
    def side(s, a): s.p.location = (0, .29, CH + .004); s.p.rotation_euler = (-a, 0, 0); s.l.location = (0, -.29, 0)
def feet(name="ft", c1="#ff4a5a", c2="#fff4e0", L=.34):
    """two feet in striped socks, soles to -x, toes up; root between the ankles. returns (root, [foot, foot]) - a foot turns round its ankle"""
    e = _em(name); m = [cm("sock1", c1, shade=(.66, .44, .70)), cm("sock2", c2, shade=(.74, .68, .90))]; F_ = []
    for s in (-1, 1):
        f = _em(f"{name}{s}"); f.parent = e; f.location = (0, s * .080, 0); o = lathe(f"{name}l{s}", [(0, 0)] + [(.050 + .004 * (i % 2), L * i / 10) for i in range(11)] + [(0, L)], m[0], "noline", 24, smooth=True); o.data.materials.append(m[1])
        for p in o.data.polygons: p.material_index = int(p.center.z / L * 5) % 2
        o.rotation_euler = (0, math.pi / 2, 0); A(f, o, .009); b = T.bm_sphere(1, 26, 18)
        for v in b.verts: t = (v.co.z + 1) / 2; v.co = V((-.030 + v.co.x * lerp(.062, .050, t), v.co.y * lerp(.052, .060, t), -.045 + t * .235))
        q = T.mesh_obj(f"{name}f{s}", b, m, "noline")
        for p in q.data.polygons: p.material_index = 1 if -.0 < p.center.z < .075 else 0
        A(f, q, .009); F_.append(f)
    k = T.ell(name + "pt", (.012, .026, .026), (-.088, .002, .115), cm("patch", "#ffc62e"), c="noline", seg=14, rings=8); A(F_[0], k, .005); return e, F_
class Gun:
    """little brass gun with a wide trumpet mouth: root = its pivot, barrel along local +x. The bore is a real hollow"""
    def __init__(s, name="gn", k=1., stock=True, L=.26, R=.145):
        s.r = _em(name); s.g = _em(name + "g"); s.g.parent = s.r; s.g.scale = (k,) * 3; s.k = k; s.L = L
        prof = [(.0, -.05), (.048, -.045), (.058, -.02), (.052, .02), (.047, .08), (.050, L * .50), (.062, L * .66), (.090, L * .82), (R * .93, L * .95), (R, L), (R + .010, L + .006), (R + .010, L + .022), (R - .012, L + .024), (R * .76, L * .93), (R * .56, L * .80), (.044, L * .55), (.036, .03), (0, .03)]
        o = lathe(name + "b", prof, BRAS, "noline", 48, smooth=True); o.data.materials.append(DARK_); o.data.materials.append(BRAS2)
        for p in o.data.polygons:
            c = p.center; h = math.hypot(c.x, c.y); z = c.z
            if z > .02 and ((p.normal.x * c.x + p.normal.y * c.y) < 0 or (h < .04 and z < .06)): p.material_index = 1 if h < R * .72 else 2
        o.rotation_euler = (0, math.pi / 2, 0); A(s.g, o, .011); [A(s.g, (lambda q: (setattr(q, "rotation_euler", (0, math.pi / 2, 0)), q)[1])(lathe(f"{name}r{i}", [(.045, z), (.066, z + .004), (.066, z + .022), (.045, z + .026)], BRAS2, "noline", 32, smooth=True)), .006) for i, z in enumerate((.05, .115))]
        if stock:
            b = T.bm_sphere(1, 20, 14)
            for v in b.verts: t = (1 - v.co.x) / 2; v.co = V((-.02 - .22 * t, v.co.y * (.030 + .010 * t), v.co.z * (.036 + .030 * t * t) - .085 * t * t))
            A(s.g, T.mesh_obj(name + "s", b, cm("stock", "#a8502a", shade=(.6, .44, .68), gloss=.3), "noline"), .009)
        s.h = _em(name + "h"); s.h.parent = s.g; s.h.location = (-.035, 0, .045); A(s.h, tubeobj(name + "hm", [V((0, 0, 0)), V((-.012, 0, .035)), V((-.035, 0, .055))], .012, IRONB, 0), .006)
    def aim(s, p, d, up=(0, 0, 1)): s.r.location = p; track(s.r, d, up)
    def mouth(s): bpy.context.view_layer.update(); return s.r.matrix_world @ V((s.k * (s.L + .02), 0, 0))
# ================================================================ lantern, shovel, bomb
class Lantern:
    """oil lantern hanging from its grip: root = the grip (the hand), body below. light: halo that fades to nothing"""
    def __init__(s, name="ln", k=1., halo=.60, a=.42):
        e = s.r = _em(name); s.b = _em(name + "b"); s.b.parent = e; s.b.scale = (k,) * 3; b = s.b; R_ = cm("lnred", "#e8402e", shade=(.64, .42, .66), gloss=.4); s.k = k
        A(b, tubeobj(name + "w", [V((.070 * math.sin(t), 0, -.075 + .075 * math.cos(t))) for t in np.linspace(-1.75, 1.75, 15)], .0085, IRONB, 0), .005)
        A(b, lathe(name + "t", [(0, -.085), (.030, -.088), (.040, -.110), (.080, -.140), (.084, -.156), (0, -.156)], R_, "noline", 32, smooth=False), .008); s.fm = fl("lnglass", "#ffe27a", 1.15); g = lathe(name + "g", [(0, -.150), (.050, -.150), (.074, -.195), (.074, -.245), (.056, -.290), (0, -.290)], s.fm, "noline", 32, smooth=True); g.visible_shadow = False; A(b, g, .008)
        s.f = lathe(name + "f", [(.026 * math.sin(t) * math.sin(t / 2) ** .8 if t < 3.1 else 0, .044 + .044 * math.cos(t)) for t in np.linspace(math.pi, 0, 15)], fl("lnfl", "#ffffff", 1.2), "noline", 18, smooth=True); s.f.parent = b; s.f.location = (0, -.076, -.285); s.f.scale.y = .25; s.f.visible_shadow = False
        A(b, lathe(name + "o", [(0, -.285), (.068, -.285), (.092, -.305), (.092, -.355), (.080, -.365), (0, -.365)], R_, "noline", 32, smooth=False), .008); [A(b, tubeobj(f"{name}p{i}", [V((.080 * math.cos(q), .080 * math.sin(q), -.150)), V((.086 * math.cos(q), .086 * math.sin(q), -.225)), V((.080 * math.cos(q), .080 * math.sin(q), -.300))], .0065, IRONB, 0), .004) for i, q in enumerate((.15, math.pi - .15, -math.pi / 2 + math.pi))]
        s.h = glow(name + "hl", ZR, halo, "#ffc45a", a); s.halo = halo
    def at(s, f, p, sw=0., k=1.):
        """hangs from the point p; the halo stands behind it, seen from the camera"""
        s.r.location = p; s.b.rotation_euler = (0, sw, 0); s.f.scale = (1 + .08 * math.sin(f * .9), .25, 1 + .16 * math.sin(f * .63 + 1)); c = V(p) + V((-.22 * s.k * math.sin(sw), 0, -.225 * s.k)); cp = cam.location; d = (c - cp); d = d.normalized() if d.length > 1e-6 else V((0, 1, 0)); s.h.location = c + d * .14; s.h.rotation_mode = "QUATERNION"; s.h.rotation_quaternion = d.to_track_quat("Z", "Y"); r = s.halo * k * (1 + .025 * math.sin(f * .23)); s.h.scale = (r, r, r)
def shovel(name="sh", k=1.):
    """root = the middle of the handle, blade at local -z, 1.0 long; the blade's flat side faces local -y"""
    e = _em(name); e.scale = (k,) * 3; e.rotation_mode = "QUATERNION"; A(e, tubeobj(name + "a", [V((0, 0, -.22)), V((0, 0, .1)), V((0, 0, .42))], .0165, WOODL, 0), .007); A(e, tubeobj(name + "g", [V((-.062, 0, .43)), V((0, 0, .435)), V((.062, 0, .43))], .017, cm("shg", "#e8453a"), 0), .007)
    G = []
    for i in range(12): t = i / 11; w = .100 * (1 - max(0, (t - .55) / .45) ** 2.2) ** .5 * min(1, .80 + t); G.append([V((x * max(w, .004), -.020 * (1 - x * x) - .016 * t * t * 2, -.20 - .27 * t)) for x in np.linspace(-1, 1, 11)])
    grid_obj(name + "b", G, cm("shb", "#a8bce0", shade=(.60, .56, .84), gloss=.6), ol=.008, par=e, two=.012); A(e, tubeobj(name + "n", [V((0, -.012, -.17)), V((0, -.018, -.28))], .022, IRONB, 0), .005); return e
class Bomb:
    """round cartoon bomb r = 1 (scale s.r); plunger on top: s.pl moves down with press(k). No fuse, no writing"""
    def __init__(s, name="bo", r=.30):
        s.r = _em(name); s.r.scale = (r,) * 3; s.r.rotation_mode = "QUATERNION"; s.s = _em(name + "s"); s.s.parent = s.r; A(s.s, T.ell(name + "b", (1, 1, 1), ZR, cm("bomb", "#33306a", shade=(.56, .50, .84), gloss=.7), c="noline", seg=48, rings=32), .042); g = T.ell(name + "gl", (.20, .05, .13), (-.46, -.74, .56), fl("bgl", "#cfd4ff"), c="noline", seg=18, rings=10); g.rotation_euler = (.6, .5, -.5); g.parent = s.s; g.visible_shadow = False
        A(s.s, lathe(name + "c", [(0, .90), (.36, .90), (.38, .96), (.38, 1.13), (.30, 1.18), (0, 1.18)], IRONB, "noline", 32, smooth=False), .030); s.pl = _em(name + "p"); s.pl.parent = s.s; A(s.pl, tubeobj(name + "pr", [V((0, 0, .9)), V((0, 0, 1.70))], .085, SILV, 0), .028); A(s.pl, lathe(name + "pk", [(0, 1.62), (.40, 1.62), (.46, 1.70), (.44, 1.82), (.26, 1.90), (0, 1.92)], cm("plung", "#ff3b3b", shade=(.66, .40, .64), gloss=.6), "noline", 36, smooth=True), .034)
    def press(s, k): s.pl.location = (0, 0, -.40 * k)
# ================================================================ graveyard things
def stonep(kind, w, h):
    if kind == 0: return [(-w, 0), (w, 0)] + [(w * math.cos(a), h - w + w * math.sin(a)) for a in np.linspace(0, math.pi, 17)]
    if kind == 1: return [(-w, 0), (w, 0), (w, h * .72)] + [(w * .70 * math.cos(a), h * .72 + (h * .28) * math.sin(a)) for a in np.linspace(0, math.pi, 13)] + [(-w, h * .72)]
    if kind == 2: b = w * .36; q = h * .66; r = h * .86; return [(-b, 0), (b, 0), (b, q), (w, q), (w, r), (b, r), (b, h * 1.12), (-b, h * 1.12), (-b, r), (-w, r), (-w, q), (-b, q)]
    return [(-w, 0), (w, 0), (w * .86, h * .86), (0, h), (-w * .86, h * .86)]
def stone(name, x, y, w=.24, h=.66, kind=0, yaw=0., tilt=0., mat=0, d=.13, face=None, moss=True, ol=.013):
    e = _em(name); e.location = (x, y, 0); e.rotation_euler = (tilt * .4, tilt, D2(yaw)); p = [(a, b - .10 * (b <= 0)) for a, b in stonep(kind, w, h)]; bm = bmesh.new(); f_ = [bm.verts.new((a, -d / 2, b)) for a, b in p]; b_ = [bm.verts.new((a, d / 2, b)) for a, b in p]; n = len(p); bm.faces.new(f_); bm.faces.new(b_[::-1]); [bm.faces.new((f_[i], b_[i], b_[(i + 1) % n], f_[(i + 1) % n])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name + "a", bm, STON[mat % 4], "noline", smooth=False); A(e, o, ol)
    if kind != 2: dk = cm(f"stl{mat % 4}", ("#7d84b8", "#6a72ac", "#908cc4", "#6f8cb4")[mat % 4], shade=(.60, .58, .86)); [setattr(bx(f"{name}l{i}", w * q, .016, .024, (0, -d / 2 - .001, h * z), dk, 0, e, .004), "visible_shadow", False) for i, (q, z) in enumerate(((1.0, .62), (1.25, .50), (.8, .38)))]
    if moss: o = puffball(name + "m", [(-w * .8, -.05, .02, .07), (-w * .45, -.07, .0, .055), (w * .7, -.06, .0, .06)], cm("moss", "#4aa07a", shade=(.52, .52, .84)), .008); o.parent = e
    return e
def tuft(name, pts, mat, h=.16, seed=1, par=None, ol=.006):
    """tufts of grass in one object"""
    R = random.Random(seed); bm = []; 
    for x, y, k in pts:
        for i in range(5): a = (i - 2) * .30 + R.uniform(-.08, .08); L = h * k * R.uniform(.75, 1.1) * (1 - .10 * abs(i - 2)); b = T.bm_sphere(1, 8, 6); 
        for i in range(5):
            a = (i - 2) * .32 + R.uniform(-.08, .08); L = h * k * R.uniform(.8, 1.15) * (1 - .08 * abs(i - 2)); b = T.bm_sphere(1, 8, 6)
            for v in b.verts: t = (v.co.z + 1) / 2; w = .020 * k * (1 - t) ** .8; r_ = math.hypot(v.co.x, v.co.y) or 1e-6; v.co = V((x + (i - 2) * .014 * k + v.co.x / r_ * w * min(1, 4 * r_) + math.sin(a) * L * t * t, y + v.co.y / r_ * w * .7 * min(1, 4 * r_), -.02 + math.cos(a) * L * t))
            bm.append(b)
    o = merged(name, bm, mat); _hull(o, ol, taper=0); o.parent = par; return o
def mound(name, rx, ry, h, mat=None, seed=1, ol=.013, nu=40, nv=9, lump=.10):
    """heap of earth on the ground, root in its middle"""
    G = []; R = random.Random(seed); ph = [R.uniform(0, 6) for _ in range(5)]
    for j in range(nv):
        u = j / (nv - 1); q = 1 - u; r = q ** .75; z = h * (1 - q ** 2.4) - .06 * (j == 0); G.append([V((rx * r * (1 + lump * math.sin(3 * a + ph[0]) + lump * .7 * math.sin(7 * a + ph[1] + u * 3)) * math.cos(a), ry * r * (1 + lump * math.sin(4 * a + ph[2]) + lump * .7 * math.sin(6 * a + ph[3])) * math.sin(a), z * (1 + .10 * math.sin(5 * a + ph[4] + u * 4)))) for a in np.linspace(0, TAU, nu, endpoint=False)])
    return grid_obj(name, G, mat or EARTH, True, ol)
def clods(name, pts, mat=None, ol=.008, seed=1):
    o = puffball(name, pts, mat or EARTH, ol, 1., 14); return o
def earthp(d, S):
    w, h = S; R = random.Random(4); d.rectangle((0, 0, w, h), fill="#7a4a3e")
    for i in range(90): x, y, r = R.uniform(0, w), R.uniform(0, h), R.uniform(8, 30); d.ellipse((x - r, y - r * .6, x + r, y + r * .6), fill=R.choice(("#6a3d38", "#8a5846", "#734440")))
    for i in range(16): x, y, r = R.uniform(0, w), R.uniform(0, h), R.uniform(12, 24); d.ellipse((x - r - 4, y - r * .7 - 4, x + r + 4, y + r * .7 + 4), fill="#4a2838"); d.ellipse((x - r, y - r * .7, x + r, y + r * .7), fill=R.choice(("#a9a0c8", "#8f88b8")))
def grassp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#35708a"); R = random.Random(7)
    for i in range(46): x, y, r = R.uniform(0, w), R.uniform(0, h), R.uniform(40, 120); d.ellipse((x - r, y - r * .5, x + r, y + r * .5), fill=R.choice(("#316a88", "#3a7890", "#357a86")))
    for i in range(150): x, y = R.uniform(0, w), R.uniform(0, h); L = R.uniform(12, 26); c = R.choice(("#4a94a0", "#2a5a7c")); d.line((x, y, x - 7, y - L), fill=c, width=5); d.line((x, y, x + 6, y - L * .9), fill=c, width=5)
GRASM = lambda: T.toon("cg_grass", "#ffffff", tex=tex("cg_grassp", (1024, 1024), grassp), shadow=(.54, .50, .88), ao=False, grad=.5)
PITM = lambda: T.toon("cg_pit", "#ffffff", tex=tex("cg_earthp", (700, 700), earthp), shadow=(.58, .50, .84), ao=False, grad=.5)
def ground(name, X, Y, holes=()):
    """grass with rectangular graves: holes = (x0, x1, y0, y1, depth)"""
    xs = sorted({*X, *[q for h in holes for q in h[:2]]}); ys = sorted({*Y, *[q for h in holes for q in h[2:4]]}); bm = bmesh.new(); vs = {}
    v = lambda x, y, z=0.: vs.setdefault((x, y, z), None) or vs.__setitem__((x, y, z), bm.verts.new((x, y, z))) or vs[(x, y, z)]
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            if any(h[0] <= x0 and x1 <= h[1] and h[2] <= y0 and y1 <= h[3] for h in holes): continue
            bm.faces.new((v(x0, y0), v(x1, y0), v(x1, y1), v(x0, y1)))
    o = T.mesh_obj(name, bm, GRASM(), "noline", smooth=False); T.uv_box(o, 1.9)
    for i, (x0, x1, y0, y1, dp) in enumerate(holes):
        bm = bmesh.new(); a = [bm.verts.new((x, y, .004)) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; b = [bm.verts.new((x, y, -dp)) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; bm.faces.new(b); [bm.faces.new((a[k], b[k], b[(k + 1) % 4], a[(k + 1) % 4])) for k in range(4)]; q = T.mesh_obj(f"{name}p{i}", bm, PITM(), "noline", smooth=False); T.uv_box(q, .9)
        tubeobj(f"{name}e{i}", [V((x, y, .004)) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], .013, INKT, 0, None, 8, True); R = random.Random(i + 3); L = []
        for k, (p, q) in enumerate((((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x0, y1), (x1, y1)), ((x0, y0), (x0, y1)))):
            n = int(math.dist(p, q) / .16)
            for j in range(n): u = (j + .5) / n; o_ = {0: (0, -.05), 1: (.05, 0), 2: (0, .05), 3: (-.05, 0)}[k]; L.append((lerp(p[0], q[0], u) + o_[0], lerp(p[1], q[1], u) + o_[1], .005, R.uniform(.045, .075)))
        clods(f"{name}c{i}", L, EARTH, .008, 5)
    return o
def bare(name, x, y, k=1., seed=1, flip=1, col="#4a3a72"):
    """spooky bare tree with crooked branches; one welded bar per branch"""
    e = _em(name); e.location = (x, y, 0); e.scale = (k * flip, k, k); m = ct("bark" + col[1:], col, (.60, .56, .84)); R = random.Random(seed)
    G = []; P_ = [(0, 0, -.1, .22), (.02, 0, .15, .15), (.05, 0, .7, .115), (-.04, 0, 1.3, .10), (.06, 0, 1.9, .085), (.20, 0, 2.4, .06), (.42, 0, 2.8, .035), (.72, 0, 2.95, .012)]
    def limb(nm, P_):
        G = []
        for i, (a, b, c, r) in enumerate(P_): G.append([V((a + r * math.cos(t), b + r * math.sin(t), c)) if False else V((a, b, c)) + (Q[i] @ V((r * math.cos(t), r * math.sin(t), 0))) for t in np.linspace(0, TAU, 12, endpoint=False)])
        return G
    def frames_(P_): V_ = [V(p[:3]) for p in P_]; return [V((0, 0, 1)).rotation_difference((V_[min(len(V_) - 1, i + 1)] - V_[max(0, i - 1)]).normalized()).to_matrix() for i in range(len(V_))]
    for n, P2 in enumerate((P_, [(.03, 0, .95, .085), (-.25, 0, 1.25, .062), (-.52, -.02, 1.42, .050), (-.70, 0, 1.75, .036), (-1.02, 0, 1.90, .012)], [(-.45, 0, 1.38, .044), (-.78, 0, 1.36, .030), (-1.05, 0, 1.52, .010)], [(-.02, 0, 1.55, .070), (.30, 0, 1.72, .052), (.60, 0, 1.70, .040), (.86, 0, 1.98, .026), (1.18, 0, 2.02, .010)], [(.10, 0, 2.05, .060), (-.14, 0, 2.42, .044), (-.10, 0, 2.75, .028), (-.36, 0, 3.02, .010)], [(.55, 0, 1.70, .034), (.78, 0, 1.52, .022), (1.00, 0, 1.55, .009)])): Q = frames_(P2); grid_obj(f"{name}{n}", limb(f"{name}{n}", P2), m, True, .012 / k, e)
    return e
def fence(name, x0, x1, y, z=0., h=.92, gap=.26, seed=1, col="#3d3a78"):
    """iron fence, thick bars, one welded object"""
    m = ct("iron" + col[1:], col); P_ = []; n = int((x1 - x0) / gap)
    for i in range(n + 1):
        x = x0 + gap * i; big = i % 6 == 0; b = T.bm_box(.07 if big else .038, .045, h * (1.12 if big else 1.) + .1); b.transform(Matrix.Translation((x, 0, h * (1.12 if big else 1.) / 2 - .05))); P_.append(b)
        c = bmesh.new(); bmesh.ops.create_cone(c, cap_ends=True, segments=4, radius1=.060 if big else .046, radius2=.004, depth=.13); c.transform(Matrix.Translation((x, 0, h * (1.12 if big else 1.) + .055))); P_.append(c)
    for q in (.22, .74): b = T.bm_box(x1 - x0 + .1, .060, .046); b.transform(Matrix.Translation(((x0 + x1) / 2, 0, h * q))); P_.append(b)
    o = merged(name, P_, m); o.data.shade_flat(); o.location = (0, y, z); _hull(o, .011, taper=0); return o
def church(name, x, y, k=1., win="#ffd35a"):
    """dark church far away, one warm window"""
    e = _em(name); e.location = (x, y, 0); e.scale = (k,) * 3; m, m2 = ct("chu", "#4a4aa8", (.72, .70, .92)), ct("chr", "#34327e", (.72, .70, .92)); bx(name + "n", 2.0, 1.4, 1.4, (.9, 0, .6), m, .04, e); bx(name + "t", .82, .9, 2.6, (-.5, -.15, 1.2), m, .04, e)
    A(e, prism(name + "r", [(-.15, 1.28), (2.05, 1.28), (1.95, 2.0), (-.05, 2.0)], -.8, .8, m2), .04); A(e, lathe(name + "s", [(0, 2.45), (.66, 2.45), (0, 4.0)], m2, "noline", 4, smooth=False), .04); bpy.data.objects[name + "s"].location = (-.5, -.15, 0); bx(name + "c", .07, .07, .5, (-.5, -.15, 4.15), m2, .03, e); bx(name + "d", .28, .07, .07, (-.5, -.15, 4.22), m2, .03, e)
    q = plate(name + "w", [(-.13, -.30), (.13, -.30)] + [(.13 * math.cos(a), .06 + .16 * math.sin(a)) for a in np.linspace(0, math.pi, 9)], 0, .06, fl("cwin", win, 1.15)); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (-.5, -.585, 1.62); A(e, q, .035); q.visible_shadow = False
    for i in range(3): r = plate(f"{name}v{i}", [(-.10, -.24), (.10, -.24)] + [(.10 * math.cos(a), .06 + .12 * math.sin(a)) for a in np.linspace(0, math.pi, 9)], 0, .06, m2); r.rotation_euler = (math.pi / 2, 0, 0); r.location = (.35 + .55 * i, -.685, .72); r.parent = e
    g = glow(name + "g", (x - .5 * k, y - .9 * k, 1.62 * k), 1.0 * k, "#ffc45a", .40); return e
def moon(name, loc, r, halo=2.3):
    """big full moon with soft spots; stands far behind"""
    e = _em(name); e.location = loc; o = T.ell(name + "a", (r, r * .3, r), ZR, T.toon("cg_moon", "#fff2b8", shadow=(.96, .88, .80), ao=False, grad=.12, emit=.10), c="noline", seg=72, rings=40); A(e, o, .0); o.visible_shadow = False; m = fl("moonsp", "#f2dc94")
    for i, (x, z, q) in enumerate(((-.40, .35, .20), (.38, .10, .15), (-.15, -.42, .23), (.45, -.45, .11), (.12, .60, .10), (-.62, -.12, .09))): d = T.ell(f"{name}s{i}", (q * r, .02 * r, q * r * .92), (x * r, -.30 * r * math.sqrt(max(.02, 1 - x * x - z * z)) - .004 * r, z * r), m, c="noline", seg=26, rings=12); d.parent = e; d.visible_shadow = False
    g = glow(name + "g", (0, r * .6, 0), r * halo, "#c8b8ff", .55); g.parent = e; return e
def starsky(name, n, x0, x1, z0, z1, y, r=.05, seed=2):
    R = random.Random(seed); P_ = []
    for i in range(n): b = T.bm_sphere(r * R.uniform(.6, 1.6), 8, 6); b.transform(Matrix.Translation((R.uniform(x0, x1), y, R.uniform(z0, z1)))); P_.append(b)
    o = merged(name, P_, fl("star", "#e8e4ff", 1.1)); o.visible_shadow = False; return o
def mist(name, x, y, z, w, h, a=.34, col="#b0a8ff"): return glow(name, (x, y, z), (w, h), col, a)
class Owl:
    """round owl, front to -y, .40 high, root at its feet"""
    def __init__(s, name="ow", col="#9a6ad0"):
        e = s.r = _em(name); m = cm("owl" + col[1:], col, shade=(.58, .52, .82)); m2 = cm("owl2", "#e0c0f0", shade=(.70, .62, .88)); s.b = _em(name + "b"); s.b.parent = e; b = T.ell(name + "a", (.135, .115, .165), (0, 0, .165), m, c="noline", seg=30, rings=20)
        A(s.b, b, .010); A(s.b, T.ell(name + "t", (.085, .04, .10), (0, -.085, .125), m2, c="noline", seg=22, rings=14), .0); s.h = _em(name + "h"); s.h.parent = s.b; s.h.location = (0, 0, .295); A(s.h, T.ell(name + "hd", (.140, .115, .105), ZR, m, c="noline", seg=30, rings=18), .010)
        for q in (-1, 1):
            c = lathe(f"{name}e{q}", [(0, 0), (.040, 0), (0, .10)], m, "noline", 12, smooth=True); c.location = (q * .085, 0, .070); c.rotation_euler = (0, q * .35, 0); A(s.h, c, .008); w = T.ell(f"{name}w{q}", (.028, .075, .105), (q * .130, .01, .165), m, c="noline", seg=18, rings=12); A(s.b, w, .008)
        s.ey = []
        for q in (-1, 1): A(s.h, T.ell(f"{name}ew{q}", (.058, .022, .058), (q * .058, -.102, .010), fl("owy", "#ffe27a"), c="noline", seg=24, rings=14), .008); p = T.ell(f"{name}ep{q}", (.026, .012, .030), ZR, INKT, c="noline", seg=16, rings=10); p.parent = s.h; l = T.ell(f"{name}el{q}", (.063, .026, .063), (q * .058, -.103, .010), m, c="noline", seg=24, rings=14); l.parent = s.h; s.ey.append((q, p, l))
        k = lathe(name + "k", [(0, .0), (.022, .0), (0, .055)], cm("owk", "#ff9a2a"), "noline", 12, smooth=True); k.rotation_euler = (math.pi * .88, 0, 0); k.location = (0, -.122, .0); A(s.h, k, .005)
    def pose(s, f, p, yaw=0, turn=0., look=(0, 0), lid=0., sq=1.):
        """turn: head (rad); lid 0 open .. 1 shut"""
        s.r.location = p; s.r.rotation_euler = (0, 0, D2(yaw)); s.b.scale = (sq ** -.5, sq ** -.5, sq * (1 + .012 * math.sin(f * .1))); s.h.rotation_euler = (0, 0, turn); lid = 1. if f % 83 in (4, 5, 6) else lid
        for q, a, l in s.ey: a.location = (q * .058 + .018 * look[0], -.122, .010 + .018 * look[1]); l.rotation_euler = (0, 0, 0); l.scale = (1, 1, 1) if lid > .95 else (0, 0, 0)
def bushp(name, loc, k=1., col="#2a7a88"): o = puffball(name, [(0, 0, .22, .32), (.34, .05, .14, .24), (-.34, .04, .14, .25), (.10, .05, .42, .22), (-.16, .02, .40, .20)], ct("bush" + col[1:], col, (.54, .50, .88), grad=.4), .013); o.location = loc; o.scale = (k,) * 3; return o
class Eyesx:
    """pair of glowing eyes in the dark; open(k)"""
    def __init__(s, name, r=.05, col="#ffe45a"):
        s.r = _em(name); s.p = []
        for q in (-1, 1): e = _em(f"{name}{q}"); e.parent = s.r; e.location = (q * r * 1.25, 0, 0); w = T.ell(f"{name}w{q}", (r, r * .4, r * 1.15), ZR, fl("exy" + col[1:], col, 1.1), c="noline", seg=22, rings=14); w.visible_shadow = False; A(e, w, .008); p = T.ell(f"{name}p{q}", (r * .40, r * .2, r * .52), (0, -r * .36, 0), INKT, c="noline", seg=14, rings=10); p.parent = e; p.visible_shadow = False; s.p.append((e, p, r))
    def at(s, loc, k=1., look=(0, 0), yaw=0.):
        s.r.location = loc; s.r.rotation_euler = (0, 0, D2(yaw))
        for e, p, r in s.p: e.scale = (max(k, 0) ** .4 if k > .03 else 0, 1 if k > .03 else 0, max(k, 0) if k > .03 else 0); p.location = (look[0] * r * .42, -r * .36, look[1] * r * .4)
class Ring:
    """smoke ring with outline: set(p, axis, R, r)"""
    def __init__(s, name="rg", col="#f4eeff"): s.o = _em(name); s.o.rotation_mode = "QUATERNION"; s.n, s.m = 56, 14; F_ = [(i * s.m + j, ((i + 1) % s.n) * s.m + j, ((i + 1) % s.n) * s.m + (j + 1) % s.m, i * s.m + (j + 1) % s.m) for i in range(s.n) for j in range(s.m)]; s.sk = Skin(name + "s", s.n * s.m, F_, cm("smoke", col, shade=(.76, .70, .94)), .016, s.o)
    def set(s, p=None, ax=(0, 0, 1), R=.3, r=.08, ph=0.):
        on(s.o, p is not None and r > .004)
        if p is None: return
        s.o.location = p; s.o.rotation_quaternion = V(ax).to_track_quat("Z", "Y"); a = np.arange(s.n) / s.n * TAU; b = np.arange(s.m) / s.m * TAU; q = r * (1 + .16 * np.sin(a * 7 + ph) + .10 * np.sin(a * 4 - ph))[:, None]; h = R + q * np.cos(b)[None]; s.sk.set(np.stack([h * np.cos(a)[:, None], h * np.sin(a)[:, None], q * np.sin(b)[None] * np.ones((s.n, 1))], 2).reshape(-1, 3))
class Dim:
    """own copies of all materials below some objects, mixed towards one dark colour: set(k) 0 = as painted .. 1 = silhouette"""
    def __init__(s, roots, col="#1c1640", keep=()):
        s.v = []; done = {}; s.k = None
        for r in roots:
            for o in [r, *r.children_recursive]:
                if o.type != "MESH" or o in keep: continue
                if o.data.users > 1: o.data = o.data.copy()
                for i, m in enumerate(o.data.materials):
                    if m is None or not m.use_nodes: continue
                    if m.name in done: o.data.materials[i] = done[m.name]; continue
                    if not any(n.bl_idname == "ShaderNodeEmission" for n in m.node_tree.nodes): continue
                    c = m.copy(); done[m.name] = done[c.name] = c; Nn, L = c.node_tree.nodes, c.node_tree.links
                    for em in [n for n in Nn if n.bl_idname == "ShaderNodeEmission"]:
                        x = Nn.new("ShaderNodeMix"); x.data_type = "RGBA"; x.inputs["B"].default_value = rgba(col); src = em.inputs["Color"]
                        if src.is_linked: L.new(src.links[0].from_socket, x.inputs["A"])
                        else: x.inputs["A"].default_value = tuple(src.default_value)
                        L.new([q for q in x.outputs if q.type == "RGBA"][0], src); s.v.append(x.inputs[0])
                    o.data.materials[i] = c
        s.done = done
    def set(s, k):
        if k == s.k: return
        s.k = k; [setattr(q, "default_value", k) for q in s.v]
# ================================================================ hats and faces
def hatobj(name, kind="bowler", col="#7a4a2e", band="#ffc23a", hole=False):
    """loose hat, root = inside its rim (sits on a head at (0, .012, RZ * .60)). hole: a round shot hole in front with a dark inside"""
    e = _em(name); m = cm("hat" + col[1:], col, shade=(.56, .50, .74), gloss=.25)
    if kind == "bowler": P_, B_ = [(RX * .95 * math.sin(t), .055 + .175 * math.cos(t) ** .8) for t in np.linspace(0, math.pi / 2 - .02, 13)] + [(RX * .97, .034), (RX * 1.08, .027), (RX * 1.20, .030), (RX * 1.30, .043), (RX * 1.36, .058), (RX * 1.375, .050), (RX * 1.36, .038), (RX * 1.28, .016), (RX * 1.18, .003), (RX * 1.0, -.002), (RX * .5, -.002), (0, -.002)], [(RX * .955, .036), (RX * 1.01, .040), (RX * .985, .084), (RX * .93, .086)]
    else: P_, B_ = [(0, .36), (RX * .92, .36), (RX * .95, .345), (RX * .86, .18), (RX * .88, .035), (RX * 1.26, .030), (RX * 1.30, .046), (RX * 1.30, .028), (RX * 1.24, .0), (0, .0)], [(RX * .872, .034), (RX * .925, .036), (RX * .905, .105), (RX * .855, .105)]
    A(e, lathe(name + "a", P_, m, "noline", 48, smooth=kind == "bowler"), .0125); A(e, lathe(name + "b", B_, cm("hb" + band[1:], band), "noline", 48, smooth=True), .005)
    if hole:
        z = .125 if kind == "bowler" else .22; r0 = RX * (.88 if kind == "bowler" else .87)
        for i, (sg) in enumerate((-1, 1)): q = T.ell(f"{name}h{i}", (.040, .020, .040), (.02, sg * r0, z), DARK_, c="noline", seg=20, rings=12); q.parent = e; q.visible_shadow = False; s_ = star(f"{name}hs{i}", "#4a2a26"); s_.scale = (.062, .062, .062); s_.location = (.02, sg * (r0 + .012), z); s_.parent = e; s_.visible_shadow = False; q.location.y = sg * (r0 + .010); q.scale = (1, 1, 1)
    return e
HATP = (0, .035, RZ * .74)
def puton(e, ch, tilt=(-.10, 0, 0)): e.parent = ch.head; e.location = HATP; e.rotation_euler = tilt
def whisk(ch, col="#f4f0ff"):
    """big white side whiskers joined under the nose: how one knows the second inventor again"""
    m = cm("whi", col, shade=(.74, .70, .90))
    for s in (-1, 1):
        L_ = [(s * RX * .93, -.045, -.015, .044), (s * RX * .95, -.055, -.070, .054), (s * RX * .86, -.075, -.125, .058), (s * RX * .68, -.105, -.165, .050)]; o = puffball(f"{ch.name}wh{s}", L_, m, .0085); o.parent = ch.head
    walrus(ch, col)
# ================================================================ cast (same clothes in every scene)
def ned(name="ned", hat=True):
    """robber 1: tall, brown bowler hat, green coat, yellow scarf"""
    a = Act(Char(name, shirt="#2f9a5a", hair="#5a3020", hair_style="none", scale=1.0), 4); kerch(a.ch, "#ffc62e"); fr = _tor(a.ch)
    for i, z in enumerate((.06, -.02, -.10)): q = T.ell(f"{name}bt{i}", (.014, .008, .014), (0, fr(0, z) - .004, z), BRAS, c="noline", seg=14, rings=8); A(a.ch.torso, q, .004)
    shell_hat(a.ch, "nhair", "#5a3020", .60, -.45, -.10, 1.06)
    if hat: a.hat = hatobj(name + "_ht"); puton(a.hat, a.ch)
    return a
def bert(name="bert"):
    """robber 2: small and round, violet woollen cap with a bobble, orange striped jersey"""
    a = Act(Char(name, shirt="#ff8a2a", hair="#3a2430", hair_style="none", scale=.90, stripes="#fff0d0"), 9); shell_hat(a.ch, "knit", "#8a4fe0", .50, -.30, .02, 1.09); q = puffball(name + "bob", [(0, 0, 0, .062)], cm("bob", "#ffd23f"), .009); q.location = (0, .01, RZ * 1.18); q.parent = a.ch.head; return a
def howell(name="hw", hat=True, robe=False):
    """the second inventor: white whiskers, golden glasses' chain left out; dark red coat and top hat outdoors, black robe later"""
    a = Act(Char(name, shirt="#2a2440" if robe else "#a82f52", hair="#f4f0ff", hair_style="mop" if not hat else "none"), 6); whisk(a.ch)
    if hat: a.hat = hatobj(name + "_ht", "top", "#3a2f62", "#ff6a5a"); puton(a.hat, a.ch); shell_hat(a.ch, "whair", "#f4f0ff", .60, -.45, -.10, 1.06)
    fr = _tor(a.ch)
    if robe:
        m = cm("robe", "#2e2748", shade=(.58, .52, .84)); o = lathe(name + "rb", [(0, .168), (.100, .166), (.150, .130), (.172, .06), (.180, -.05), (.215, -.22), (.262, -.42), (.250, -.43), (0, -.40)], m, "noline", 48, smooth=True)
        for v in o.data.vertices: q = 1 + .05 * math.sin(math.atan2(v.co.y, v.co.x) * 10) * clamp((.0 - v.co.z) / .3); v.co.x *= q; v.co.y *= q * .92
        A(a.ch.torso, o, .013)
        for s in (-1, 1): b = bx(f"{name}jb{s}", .052, .020, .115, (s * .030, -.158, .085), cm("jab", "#fffaf0", shade=(.78, .74, .92)), .0055, a.ch.torso); b.rotation_euler = (-.24, s * .20, 0)
    else: coat_tail(a.ch, "#a82f52", "#7a2040"); tie(a.ch, "#ffc62e", bow=True)
    return a
def clover(name="clv"):
    """Philip Clover, painter: big brown hair, curled moustache, blue smock, yellow bow, paint on his fingers"""
    a = Act(Char(name, shirt="#3f7fe8", hair="#8a4422", hair_style="mop"), 7); apron(a.ch, "#fff4dc"); tie(a.ch, "#ffc62e", bow=True); moust(a.ch, "#8a4422", .95)
    for i, (c, x, z) in enumerate((("#ff4a5a", -.05, -.02), ("#ffc62e", .04, .03), ("#3dbb6a", .02, -.08), ("#8a4fe0", -.03, .06))): q = T.ell(f"{name}sp{i}", (.018, .005, .015), (x, -.128 + .10 * z * z, z), fl("sp" + c[1:], c), c="noline", seg=14, rings=8); q.parent = a.ch.torso; q.visible_shadow = False
    for s, cs in (("L", ("#ff4a5a", "#ffc62e")), ("R", ("#3dbb6a", "#ff4a5a", "#ffc62e"))):
        for i, c in enumerate(cs): t = i * 2.2 + (.6 if s == "L" else 0); q = T.ell(f"{name}pf{s}{i}", (.013, .013, .013), (.019 * math.cos(t), -.017, .019 * math.sin(t)), fl("sp" + c[1:], c), c="noline", seg=12, rings=8); q.parent = a.ch.hand[s]; q.visible_shadow = False
    return a
def granny(name="gm"):
    """grandmother on guard"""
    a = Act(Char(name, shirt="#8a4fe0", hair="#d8d4ec", hair_style="mop", scale=.95), 5); bun(a.ch, "#d8d4ec"); skirt(a.ch, "#8a4fe0", L=.34, r=.24); kerch(a.ch, "#ff7a9a"); return a
def fol3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ (V(p) * a.ch.scale)
def ez(f, a, b): return ss((f - a) / (b - a))
def lin(f, a, b): return clamp((f - a) / (b - a))
def damp(n, t, w): return math.exp(-n / t) * math.cos(n * w) if n >= 0 else 0.
# ================================================================ the advertisement
def pagep(d, S):
    """newspaper page: sleeping angel on the moon, SLEEP WELL, SWEET ANGEL, and the bomb below. S = (900, 1400) times anything"""
    w, h = S; k = w / 900; I_ = "#2a1f3a"; f = lambda s: ImageFont.truetype(FONT, int(s * k))
    d.rectangle((0, 0, w, h), fill="#fff3d6"); d.rectangle((34 * k, 34 * k, w - 34 * k, h - 34 * k), outline=I_, width=int(9 * k)); d.rectangle((54 * k, 54 * k, w - 54 * k, h - 54 * k), outline=I_, width=int(3 * k))
    d.rectangle((90 * k, 90 * k, w - 90 * k, 690 * k), fill="#3a43a8"); R = random.Random(9)
    for i in range(34): x, y, r = R.uniform(110, 790), R.uniform(110, 670), R.uniform(3, 8); d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill="#ffe9a8")
    E = lambda x, y, a, b, c: d.ellipse(((x - a) * k, (y - b) * k, (x + a) * k, (y + b) * k), fill=c)
    E(450, 420, 262, 262, I_); E(450, 420, 250, 250, "#ffe27a"); E(450, 290, 236, 200, I_); E(450, 280, 236, 200, "#3a43a8")
    for s in (-1, 1):
        for a, b, r in ((150, 440, 60), (205, 400, 52), (235, 345, 40)): E(450 + s * a, b, r + 9, r * .7 + 9, I_)
        for a, b, r in ((150, 440, 60), (205, 400, 52), (235, 345, 40)): E(450 + s * a, b, r, r * .7, "#ffffff")
    E(450, 520, 104, 122, I_); E(450, 520, 94, 112, "#ff8fb0"); E(450, 330, 150, 140, I_); E(450, 330, 138, 128, "#ffffff"); d.ellipse((350 * k, 128 * k, 550 * k, 190 * k), outline=I_, width=int(30 * k)); d.ellipse((359 * k, 137 * k, 541 * k, 181 * k), outline="#ffc62e", width=int(13 * k))
    for s in (-1, 1): d.arc(((450 + s * 56 - 34) * k, 296 * k, (450 + s * 56 + 34) * k, 346 * k), 10, 170, fill=I_, width=int(11 * k)); E(450 + s * 92, 366, 20, 13, "#ffb0c4")
    d.arc((420 * k, 352 * k, 480 * k, 396 * k), 15, 165, fill=I_, width=int(10 * k))
    d.text((450 * k, 790 * k), "SLEEP WELL,", font=f(98), fill=I_, anchor="mm"); d.text((450 * k, 925 * k), "SWEET ANGEL", font=f(92), fill="#e0352f", anchor="mm")
    E(450, 1210, 122, 122, I_); E(410, 1160, 26, 34, "#8a84c8"); d.rectangle((405 * k, 1070 * k, 495 * k, 1105 * k), fill=I_); d.rectangle((438 * k, 1030 * k, 462 * k, 1080 * k), fill=I_); d.rounded_rectangle((392 * k, 1008 * k, 508 * k, 1046 * k), 18 * k, fill="#ff3b3b", outline=I_, width=int(8 * k))
    for s in (-1, 1): [d.line(((450 + s * (170 + 14 * j)) * k, (1130 + 62 * j) * k, (450 + s * 340) * k, (1130 + 62 * j) * k), fill="#a89cb0", width=int(15 * k)) for j in range(4)]
def pagetex(): return tex("cg_page", (900, 1400), pagep)
