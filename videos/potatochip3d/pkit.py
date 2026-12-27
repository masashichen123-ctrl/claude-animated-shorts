# "An angry chef did NOT invent potato chips" in the Blender look: chips (one curved golden solid, also as cracked halves), heaps, paper cones, steam from the ears, the story bubble, the cast. Import after setting BLIGHT.
# (called pkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
# Everything is in "noline" with its own ink hull, so the line pass stays off and no line can blink.
import os, sys, math, ast
_P = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_P, "..", "ketchup3d")); sys.path.insert(1, os.path.join(_P, "..", "barber3d"))
import look as _LK
_LK.PRESETS["stage"] = dict(top="#1c1850", mid="#3a2a80", hor="#5a3a90", gnd="#2a2050", sun=(.50, .74, -.62), col="#fff0d0", tint=(1.07, .99, .88), k=1.)
_LK.PRESETS["lake"] = dict(top="#3f6fd8", mid="#ffb27a", hor="#ffe2a0", gnd="#7a8a5a", sun=(.58, .70, -.52), col="#ffe0a8", tint=(1.10, .98, .82), k=1.)
_LK.PRESETS["england"] = dict(top="#5a7ac0", mid="#a8c4e8", hor="#e8ecf4", gnd="#8a7a78", sun=(.60, .66, -.60), col="#ffeccc", tint=(1.07, 1., .88), k=1.)
_LK.PRESETS["parlour"] = dict(top="#2a2050", mid="#4a3468", hor="#6a4a70", gnd="#3a2844", sun=(.46, .76, -.62), col="#ffdcae", tint=(1.09, .98, .85), k=1.)
_LK.PRESETS["porch"] = dict(top="#1f7fe8", mid="#7cc8ff", hor="#eaf8ff", gnd="#8ab060", sun=(.56, .70, -.60), col="#fff4d8", tint=(1.04, 1., .92), k=1.)
_LK.PRESETS["sofa"] = dict(top="#3a2a78", mid="#6a4ab0", hor="#a070c8", gnd="#3a2a58", sun=(.50, .74, -.62), col="#fff0d0", tint=(1.07, .99, .88), k=1.)
from mkit import *
from mkit import _em, _hull, _cyl, _add, _tor, _solid
import char3d as C, numpy as np
def grab(path, *names):
    """take functions / classes out of another Short without running it (into this module)"""
    src = open(os.path.join(_P, "..", path)).read()
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names: exec(compile(ast.get_source_segment(src, n), path, "exec"), globals())
grab("slinky3d/kit.py", "scarf2", "arm_", "pose_arm", "look_at")
HEAD_C = 1.155
TOT = N = 1363
eo3 = lambda u: 1 - (1 - clamp(u)) ** 3
ei = lambda u: clamp(u) ** 2
# ================================================================ chips
def chippic(full):
    """painted chip, disc in the middle of the picture; full = "" plain | "x" with the red cross"""
    def dr(d, S):
        w, h = S; R = random.Random(7); d.rectangle((0, 0, w, h), fill="#e08a1c")
        for i in range(26): k = 1 - i / 26 * .34; c = mixcol("#d87c14", "#ffc93c", ss(i / 25)); d.ellipse((w / 2 - w * .5 * k, h / 2 - h * .5 * k, w / 2 + w * .5 * k, h / 2 + h * .5 * k), fill=tuple(int(255 * max(0, min(1, q)) ** (1 / 2.2)) for q in c[:3]))
        P_ = []
        while len(P_) < 34:
            a, q, r = R.uniform(0, 6.3), R.uniform(0, .40) ** 1., R.uniform(.016, .046); x, y = w / 2 + w * q * math.cos(a), h / 2 + h * q * math.sin(a)
            if all(math.hypot(x - X, y - Y) > (r + rr) * w * 1.25 for X, Y, rr in P_): P_.append((x, y, r))
        for x, y, r in P_: r *= w; d.ellipse((x - r, y - r * .92, x + r, y + r * .92), fill="#f0a52a"); d.ellipse((x - r * .80, y - r * .84, x + r * .72, y + r * .56), fill="#ffd95c"); d.ellipse((x - r * .5, y - r * .56, x - r * .02, y - r * .16), fill="#fff0a8")
        for i in range(60): a, q = R.uniform(0, 6.3), .46 * R.random() ** .5; x, y, r = w / 2 + w * q * math.cos(a), h / 2 + h * q * math.sin(a), w * .0042; d.rectangle((x - r, y - r, x + r, y + r), fill="#fffbe8")
        if full == "x":
            for s in (-1, 1):
                for ww, c in ((.135, "#7a1020"), (.105, "#f0202c")):
                    n = V((s, 1, 0)).normalized(); q = V((-n.y, n.x, 0)); L = .27; e = (.135 - ww) / 2 * -1; pts = [V((.5, .5, 0)) + n * a * (L + (ww - .105) / 2) + q * b * ww / 2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; d.polygon([(p.x * w, p.y * h) for p in pts], fill=c)
            for s in (-1, 1): n = V((s, 1, 0)).normalized(); q = V((-n.y, n.x, 0)); pts = [V((.5, .5, 0)) + n * a * .27 + q * b * .0525 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; d.polygon([(p.x * w, p.y * h) for p in pts], fill="#f0202c")
            for i in range(90): x, y = .5 + R.uniform(-.27, .27), .5 + R.uniform(-.27, .27); r = R.uniform(.002, .006); d.ellipse(((x - r) * w, (y - r) * h, (x + r) * w, (y + r) * h), fill="#ffb93c")
    return tex("pch_chip" + full, (1024, 1024), dr)
def chipmat(full=""):
    m = T.toon("pch_m" + full, "#ffffff", tex=chippic(full), shadow=(.88, .70, .62), ao=False); return m
CHB = mk("chedge", "#e8941e", shade=(.80, .56, .52))
def _surf(x, y, sd=0, c=1.): return c * _surf0(x, y, sd)
def _surf0(x, y, sd=0): return .20 * x * x - .13 * y * y + .030 * math.sin(3.1 * x + sd) * math.cos(2.3 * y + sd * 2) + .018 * math.sin(5.3 * y + 2 * x + sd)
def zig(y):
    """the crack: zigzag from top to bottom"""
    t = (y / .82 + 1) * 4.; i = math.floor(t); u = t - i; a = [.02, .10, -.06, .09, -.09, .05, -.07, .08, .0, .0]; i = max(0, min(8, i)); return lerp(a[i], a[i + 1], u) if t < 8 else 0.
def _edge(y, s, sd=0): c = math.sqrt(max(0, 1 - (y / .82) ** 2)); return s * c * (1 + .030 * math.sin(6 * y + s + sd) + .018 * math.sin(11 * y + 2 * s + sd))
def _chip_bm(nx, ny, th, part=0, sd=0, cv=1.):
    """disc about 2 x 1.64, normal +z. part = 0 whole, -1 / 1 = the half left / right of the crack"""
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); G = [[], []]; Y = [.82 * math.sin(math.pi / 2 * (-1 + 2 * j / ny)) for j in range(ny + 1)]
    if part: Y = sorted(set([.82 * (-1 + 2 * j / 8) for j in range(9)] + [.82 * (-1 + 2 * j / ny) for j in range(ny + 1)] + [.815, -.815]))
    for y in Y:
        a, b = _edge(y, -1, sd), _edge(y, 1, sd)
        if part: a, b = (a, max(a, min(b, zig(y)))) if part < 0 else (min(b, max(a, zig(y))), b)
        for k in (0, 1):
            r = []
            for i in range(nx + 1):
                x = lerp(a, b, .5 - .5 * math.cos(math.pi * i / nx) if not part else i / nx); e = min(1, math.sqrt(max(0, 1 - min(1, math.hypot(x, y / .82)) ** 2)) * 3 + .30); r.append(bm.verts.new((x, y, _surf(x, y, sd, cv) + (th / 2 if k == 0 else -th / 2) * e)))
            G[k].append(r)
    F = []
    def q(*v, m=0):
        if len(set(v)) == 4: f = bm.faces.new(v); f.material_index = m; f.smooth = True; F.append(f)
    m = len(Y) - 1
    for j in range(m):
        for i in range(nx): q(G[0][j][i], G[0][j][i + 1], G[0][j + 1][i + 1], G[0][j + 1][i]); q(G[1][j][i], G[1][j + 1][i], G[1][j + 1][i + 1], G[1][j][i + 1])
        q(G[0][j][0], G[0][j + 1][0], G[1][j + 1][0], G[1][j][0], m=1); q(G[0][j][nx], G[1][j][nx], G[1][j + 1][nx], G[0][j + 1][nx], m=1)
    for i in range(nx): q(G[0][0][i], G[1][0][i], G[1][0][i + 1], G[0][0][i + 1], m=1); q(G[0][m][i], G[0][m][i + 1], G[1][m][i + 1], G[1][m][i], m=1)
    for f in bm.faces:
        for l in f.loops: l[uvl].uv = (.5 + l.vert.co.x * .48, .5 + l.vert.co.y * .585)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4); return bm
class Giant:
    """the giant chip: root in its middle, normal to local +z, radius 1 x .82 (scale it). crack(u): 0 whole; > 0 two halves with the red cross, which part further"""
    def __init__(s, name="gc", ol=.020, th=.085):
        s.root = _em(name); mats = [chipmat(), CHB]; s.w = T.mesh_obj(name + "w", _chip_bm(44, 72, th), mats, "noline"); A(s.root, s.w, ol); s.h = []
        for q in (-1, 1): e = _em(f"{name}h{q}"); e.parent = s.root; o = T.mesh_obj(f"{name}p{q}", _chip_bm(24, 72, th, q), [chipmat("x"), CHB], "noline"); A(e, o, ol * .8); s.h.append(e)
        s.whole(True)
    def whole(s, on_): on(s.w, on_); [on(h, not on_) for h in s.h]
    def halves(s, L, R):
        """(x, y, z, turn) of each half, in chip space"""
        s.whole(False)
        for h, q in zip(s.h, (L, R)): h.location = q[:3]; h.rotation_euler = (0, 0, q[3])
_CM = {}
def _small(k):
    if k not in _CM: bm = _chip_bm(9, 9, .085, 0, k * 1.7, .85); o = T.mesh_obj(f"_cs{k}", bm, [chipmat(), CHB], "noline"); h = _hull(o, .070, taper=0); _CM[k] = (o.data, h.data); bpy.data.objects.remove(h); bpy.data.objects.remove(o)
    return _CM[k]
def chip(name, k=0, r=.06, par=None, shadow=True):
    """small chip (root in its middle, normal +z), r = half its length; all share four meshes"""
    e = _em(name); a, b = _small(k % 4)
    for i, me in enumerate((a, b)): o = bpy.data.objects.new(f"{name}_{i}", me); T.link(o, "noline"); o.parent = e; o.visible_shadow = shadow and i == 0
    e.scale = (r,) * 3; e.parent = par; e.rotation_mode = "QUATERNION"; return e
def chipheap(name, items, par=None, ol=.0045):
    """many chips in one object: items = (position, r, euler, variant)"""
    bm = bmesh.new()
    for p, r, e, k in items:
        me = _small(k % 4)[0].copy(); me.transform(Matrix.Translation(V(p)) @ Euler(e).to_matrix().to_4x4() @ Matrix.Diagonal((r, r, r, 1))); bm.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj(name, bm, [chipmat(), CHB], "noline"); _hull(o, ol, taper=0); o.parent = par; return o
def dome(rx, ry, h, r, seed=1, n=None, tilt=.55):
    """items for chipheap(): a heap on an oval, foot at z = 0"""
    R = random.Random(seed); n = n or int(2.0 * rx * ry / r / r) + 4; it = []
    for i in range(n): a = i * 2.39996 + seed; q = math.sqrt((i + .5) / n); it.append(((q * rx * .92 * math.cos(a), q * ry * .92 * math.sin(a), h * (1 - q ** 2) + r * .30), r * R.uniform(.88, 1.12), (R.uniform(-tilt, tilt), R.uniform(-tilt, tilt), R.uniform(0, 6.3)), i))
    return it
PLT = mk("plate", "#ffffff", shade=(.74, .74, .92), gloss=.45); PLTB = mk("plateb", "#3f7fe0", gloss=.4)
def plate(name, r=.17, ol=.007, col=None):
    """root on its foot; its well is .018 above"""
    e = _em(name); A(e, lathe(name + "p", [(0, 0), (r * .55, 0), (r * .80, .010), (r, .030), (r, .036), (r * .76, .022), (r * .70, .018), (0, .018)], PLT, "noline", 48), ol); q = lathe(name + "q", [(r * .86, .0300), (r * .94, .0345), (r * .94, .0365), (r * .86, .0320)], col or PLTB, "noline", 48); q.parent = e; q.visible_shadow = False; return e
CONEA = mk("conea", "#fff6e2", shade=(.78, .72, .86)); CONEB = mk("coneb", "#f0403c", shade=(.62, .42, .66))
def cone(name, k=1., col=None, n=7, seed=1):
    """paper cone full of chips; root = where the hand holds it (middle), opening up, .22 high"""
    e = _em(name); o = lathe(name + "c", [(0, -.115), (.010, -.112), (.078, .075), (.070, .075), (0, .055)], CONEA, "noline", 28); o.data.materials.append(col or CONEB)
    for p in o.data.polygons: p.material_index = int(math.floor((math.atan2(p.center.y, p.center.x) / TAU + 1) * 14 + .001) % 2) if p.center.z < .07 else 0; p.use_smooth = False
    A(e, o, .0065); R = random.Random(seed); it = []
    for i in range(n): a = i * 2.4 + seed; q = .050 * math.sqrt((i + .4) / n); it.append(((q * math.cos(a), q * math.sin(a), .078 + .030 * (1 - i / n)), .040, (1.2 + R.uniform(-.4, .4), R.uniform(-.5, .5), a), i + seed))
    chipheap(name + "h", it, e, .0045); e.scale = (k,) * 3; return e
FRYM = mk("friem", "#ffd04a", shade=(.80, .58, .54)); FRYT = mk("friet", "#fff0a8", shade=(.84, .70, .62))
def fry(name, w=.075, L=.30):
    """very thick fry like a brick, lies along x, root in its middle"""
    e = _em(name); A(e, box(name + "b", L, w, w, (0, 0, 0), FRYM, .012), .0085); q = box(name + "i", L + .004, w * .70, w * .70, (0, 0, 0), FRYT, .008); q.parent = e; return e
def potato(name, r=.085):
    bm = T.bm_sphere(1, 26, 18)
    for v in bm.verts: x, y, z = v.co; q = 1 + .06 * math.sin(3 * x + 1) * math.cos(2.6 * z) + .04 * math.sin(4 * y + 2 * z); v.co = V((x * 1.38 * q, y * .95 * q, z * .92 * q))
    e = _em(name); m = mk("potat", "#d89a54", shade=(.68, .52, .62)); o = T.mesh_obj(name + "p", bm, m, "noline"); A(e, o, .085); D_ = mk("potad", "#9a6430")
    for i, (a, b) in enumerate(((.3, .5), (1.2, -.2), (2.2, .4), (-.9, .1), (-2.0, .5), (3.0, -.1))): q = T.ell(f"{name}e{i}", (.10, .10, .05), (1.40 * math.cos(b) * math.cos(a) * .97, .95 * math.cos(b) * math.sin(a), .92 * math.sin(b)), D_, c="noline", seg=10, rings=6); q.parent = e
    e.scale = (r,) * 3; return e
# ================================================================ steam
class Steam:
    """white puffs that shoot out of both ears: set(f, a, k): a = Act, k = strength 0..1; pure function of the frame"""
    def __init__(s, name, n=5, r=.060):
        m = mk("steam", "#ffffff", shade=(.80, .80, .95)); s.n = n; s.r = r; s.o = [[puffball(f"{name}{q}{i}", [(0, 0, 0, .62), (.46, .1, .05, .42), (-.44, 0, -.05, .42), (.05, -.1, .40, .40)], m, .10, 1., 22) for i in range(n)] for q in (0, 1)]; [setattr(o, "visible_shadow", False) for L in s.o for o in L]
    def off(s): [show(o, 0) for L in s.o for o in L]
    def set(s, f, a, k, life=16):
        M_ = a.ch.head.matrix_world; sc_ = a.ch.scale
        for q, L in enumerate(s.o):
            sx = 1 if q else -1
            for i, o in enumerate(L):
                u = ((f + i * life / s.n + q * 2.) % life) / life; p = M_ @ V((sx * (RX * 1.10 + .30 * eo(u, 2)), .03, .02 + .16 * u * u + .015 * math.sin(i * 2.1))); o.location = p; o.rotation_euler = (0, i + u * 1.5 * sx, 0); show(o, sc_ * s.r * k * (.45 + 1.15 * u) * min(1, u * 8) * (1 - ss((u - .62) / .38)))
def tint(a, u, hot="#ff5a4a"):
    """face colour: 0 = white .. 1 = red with rage"""
    setcol(bpy.data.materials["skin_" + a.ch.name], mixcol("#fbf8f4", hot, u), (.86, .84, .93))
# ================================================================ cast (same clothes in every scene)
def crv(P, n=6):
    """smooth curve through the points: n steps between two neighbours"""
    P = [V(tuple(p) + (0,) * (3 - len(p))) for p in P]; Q = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; r = []
    for i in range(1, len(Q) - 2):
        for j in range(n): t = j / n; a, b, c, d = Q[i - 1:i + 3]; r.append((b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) * .5)
    return r + [P[-1]]
def toque(ch, k=1., tilt=0.):
    """tall chef's hat; returns its root (slides down the head with .location)"""
    e = _em(ch.name + "_tq"); e.parent = ch.head; e.location = (0, .012, RZ * .52); m = mk("toque", "#ffffff", shade=(.76, .74, .92)); B = RX * .97
    prof = [(max(0., p.x), p.y) for p in crv([(0, .400), (.10, .394), (.19, .368), (.246, .318), (.258, .262), (.236, .210), (B * .985, .165)], 7)] + [(B * .985, .13), (B * 1.0, .06), (B * 1.01, .0), (0, 0)]; o = lathe(ch.name + "tq", prof, m, "noline", 72, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 + .034 * math.sin(a * 9) * ss((v.co.z - .17) / .06) * ss((.40 - v.co.z) / .06); v.co.x *= q; v.co.y *= q; v.co.z *= k; u = max(0, v.co.z - .15); v.co.x += tilt * u * u
    A(e, o, .013); return e
def curly(ch, col="#3a2430"):
    """thin twirled moustache"""
    for s in (-1, 1):
        P_ = crv([(s * x, -y, z) for x, y, z in ((-.003, 0, -.003), (.045, .004, -.013), (.088, .0, -.012), (.120, -.010, .006), (.129, -.014, .030), (.116, -.010, .043), (.103, -.006, .033))], 6); q = tubeobj(f"{ch.name}cu{s}", P_, .0105, mk("cur" + col[1:], col, shade=(.6, .5, .7)), .0045, None, 10); q.parent = ch.head; q.location = (.006, -RY * 1.0, -RZ * .28)
def jacket(ch):
    """two rows of buttons and a red neckerchief"""
    fr = _tor(ch); m = mk("jbut", "#3a2f5a")
    for i in range(3):
        for s in (-1, 1): z = .085 - .062 * i; q = T.ell(f"{ch.name}jb{i}{s}", (.0125, .008, .0125), (s * .036, fr(s * .036, z) - .003, z), m, c="noline", seg=12, rings=8); q.parent = ch.torso
    scarf2(ch, "#f0302c")
def chef(name="ch"):
    """the furious chef of the LEGEND: huge hat, twirled moustache, red neckerchief"""
    a = Act(Char(name, shirt="#fff4e0", hair="#3a2430", hair_style="none"), 4); jacket(a.ch); curly(a.ch); a.hat = toque(a.ch); return a
def bakers_cap(ch, col="#fff8ea"):
    """soft low cook's cap with a band, round outline"""
    e = _em(ch.name + "_bc"); e.parent = ch.head; e.location = (0, .012, RZ * .53); m = mk("bkcap" + col[1:], col, shade=(.78, .74, .90)); R_ = RX
    prof = [(max(0., p.x), p.y) for p in crv([(0, .262), (R_ * .34, .257), (R_ * .68, .236), (R_ * .97, .194), (R_ * 1.10, .138), (R_ * 1.06, .082), (R_ * .97, .040)], 7)] + [(R_ * .94, .006), (0, .006)]
    o = lathe(ch.name + "_bcp", prof, m, "noline", 72, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .028 * math.sin(a * 8) * ss((v.co.z - .04) / .06) * ss((.262 - v.co.z) / .05); v.co.x *= k; v.co.y *= k; u = max(0, v.co.z - .06); v.co.x += 1.9 * u * u + .10 * u; v.co.z -= .9 * max(0, v.co.x) * u
    A(e, o, .012); b = lathe(ch.name + "_bcb", [(R_ * .965, -.034), (R_ * 1.035, -.034), (R_ * 1.03, .040), (R_ * .97, .040)], mk("bkband", "#efdcb6", shade=(.78, .72, .86)), "noline", 72); A(e, b, .010); return e
def george(name="ge"):
    """the real cook: calm, proud, low cook's cap, green waistcoat, gold bow tie, clean apron"""
    a = Act(Char(name, shirt="#1f9a6a", hair="#2b2028", hair_style="none", moustache=True), 7); apron(a.ch, "#fffaf0"); tie(a.ch, "#ffc23a", bow=True); bakers_cap(a.ch, "#fff8ea"); return a
def monocle(ch):
    e = _em(ch.name + "mn"); e.parent = ch.head; e.location = (.094, -RY * .97, .018); A(e, torus(ch.name + "mt", .058, .0085, (0, 0, 0), X90, GOLD, c="noline", seg=30, rs=8), .004); q = tubeobj(ch.name + "mc", [V((.058, 0, -.01)), V((.080, .030, -.07)), V((.074, .055, -.15))], .005, GOLD, .003, e); return e
def dandy(name="gu"):
    """the fancy customer of the legend, no name: top hat, monocle, violet coat"""
    a = Act(Char(name, shirt="#7a4ae0", hair="#c87a3a", hair_style="none"), 9); top_hat(a.ch, "#3b2f72", "#ffc23a"); tie(a.ch, "#ff5f8a", bow=True); monocle(a.ch); return a
def lady(i, name):
    c = (("#ff5f8a", "#c8642a", "#8a4fe0", "#ffd23f"), ("#2fa8d8", "#5a2f22", "#ff8a2a", "#fff0c8"), ("#ffb52e", "#2b2430", "#e2466a", "#fff0c8"), ("#8a5cf0", "#d89a3a", "#2fa85a", "#ffd23f"))[i % 4]; a = Act(Char(name, shirt=c[0], hair=c[1], hair_style="none"), 3 + 7 * i); felt_hat(a.ch, c[2], c[3], feather=c[3]); skirt(a.ch, c[0]); return a
def gent(i, name):
    c = (("#2f6fd8", "#4a2f6a", "#ffc23a", 1), ("#d8433a", "#3a3a5a", "#fff0c8", 0), ("#2f9a6a", "#7a4a2a", "#ffd23f", 1), ("#ff8a2a", "#2f3f7a", "#ff5f5f", 0))[i % 4]; a = Act(Char(name, shirt=c[0], hair="#4a2f26", hair_style="none", moustache=bool(c[3])), 5 + 9 * i); (bowler if i % 2 else top_hat)(a.ch, c[1], c[2]); tie(a.ch, c[2], bow=True); return a
def hw(a, s): return a.ch.hand_world(s)
def headw(a, p=(0, 0, 0)): return a.ch.head.matrix_world @ V(p)
def upd(): bpy.context.view_layer.update()
def mouthp(a, d=.03): return a.ch.head.matrix_world @ V((.012, -RY - d, -RZ * .45))
def put(o, p, e=(0, 0, 0), k=None):
    o.location = p
    if o.rotation_mode == "QUATERNION": o.rotation_quaternion = Euler(e).to_quaternion()
    else: o.rotation_euler = e
    if k is not None: o.scale = (max(k, 0),) * 3
def par_(a, b, h, u): p = V(a).lerp(V(b), u); p.z += 4 * h * u * (1 - u); return p
# ================================================================ painted places shared by scenes
def woodtex(n, a, b, k=7, v=False): return tex_(n, P.planks("pch_" + n, a, b, k, vertical=v, knots=False, nails=False, size=512))
def tex_(n, path): return T.toon("pch_t" + n, "#ffffff", tex=path, shadow=SH)
def velvet(name, w, h, y, z0=0., n=9): return Curtain(name, w, h, y, z0, n=n)
def preview_frames(): return frames
# ================================================================ the story bubble: white cloud with a small picture of the furious chef; steam and a crown join in as the tale grows
def talepic(k):
    """k = 0 chef, 1 with steam, 2 with steam and crown"""
    from PIL import Image as I_
    p = os.path.join(P.OUT, f"pch_tale{k}.png"); im = I_.new("RGB", (900, 760), "#ffffff"); d = ImageDraw.Draw(im); K_ = "#241726"
    if k: [(d.ellipse((x - r - 7, y - r - 7, x + r + 7, y + r + 7), fill=K_), d.ellipse((x - r, y - r, x + r, y + r), fill="#cfe4ff")) for x, y, r in ((190, 400, 34), (128, 366, 48), (52, 318, 58), (710, 400, 34), (772, 366, 48), (848, 318, 58))]
    d.ellipse((262, 262, 638, 632), fill=K_); d.ellipse((276, 276, 624, 618), fill="#ff6a58"); d.rounded_rectangle((292, 200, 608, 330), 20, fill=K_); [d.ellipse((x - r - 12, y - r - 12, x + r + 12, y + r + 12), fill=K_) for x, y, r in ((320, 150, 82), (450, 116, 98), (580, 150, 82))]; [d.ellipse((x - r, y - r, x + r, y + r), fill="#ffffff") for x, y, r in ((320, 150, 82), (450, 116, 98), (580, 150, 82))]; d.rounded_rectangle((304, 170, 596, 318), 14, fill="#ffffff"); d.line((304, 262, 596, 262), fill="#b8b0d0", width=8)
    fc = I_.open(os.path.join(C.FACES, "pc2_yell_0_1.png")).convert("RGBA").resize((430, 430)); im.paste(fc, (235, 262), fc); d.polygon([(330, 640), (570, 640), (640, 758), (260, 758)], fill=K_); d.polygon([(344, 652), (556, 652), (620, 758), (280, 758)], fill="#fff0d8"); d.polygon([(380, 640), (520, 640), (450, 710)], fill="#f0302c", outline=K_, width=9)
    if k > 1: q = [(300, 78), (276, -20 + 26), (370, 44), (450, -4), (530, 44), (624, 6), (600, 78)]; q = [(x, y + 4) for x, y in q]; d.polygon(q, fill="#ffc62e"); d.line(q + [q[0]], fill=K_, width=13)
    im.save(p); return p
class Tale:
    """the bubble: at(p, k, stage, f): p = middle, k = half width, stage 0..2 (floats switch at .5)"""
    def __init__(s, name="tale"):
        s.root = _em(name); m = mk("bubble", "#ffffff", shade=(.86, .86, .98)); q = puffball(name + "c", [(0, 0, 0, .74), (.52, .02, .08, .52), (-.52, .02, .08, .52), (.36, 0, .42, .46), (-.36, 0, .42, .46), (0, 0, .52, .46), (.40, 0, -.34, .44), (-.40, 0, -.34, .44), (0, 0, -.44, .46)], m, .042, .6, 26); q.parent = s.root; q.scale = (1, .30, 1); q.visible_shadow = False
        s.p = [picture(f"{name}p{i}", talepic(i), 1.52, 1.283, (0, -.262, .04), s.root) for i in range(3)]; s.d = [T.ell(f"{name}d{i}", (1, .4, 1), (0, 0, 0), m, c="noline", seg=20, rings=12) for i in range(3)]; [_hull(o, .16, taper=0) for o in s.d]; [setattr(o, "visible_shadow", False) for o in s.d]
    def at(s, p, k, stage, f, foot):
        """foot = the head the bubble belongs to; three small balls lead there"""
        w = .02 * math.sin(f * .35); s.root.location = p; s.root.scale = (k * (1 + w), k, k * (1 - w)); s.root.rotation_euler = (0, .03 * math.sin(f * .17), 0); [on(q, i == int(stage + .5) and k > .01) for i, q in enumerate(s.p)]
        for i, o in enumerate(s.d): u = (.10, .24, .42)[i]; q = V(foot).lerp(V(p) + V((0, 0, -k * .8)), u / .5); o.location = q; show(o, k * (.05, .08, .115)[i])

# ================================================================ slices that turn from raw to golden
def rawmat():
    """chip skin with a raw state; returns (material, setter): setter(1) = pale raw potato .. setter(0) = golden"""
    m = T.toon("pch_raw", "#ffffff", tex=chippic(""), shadow=(.88, .70, .62), ao=False); N_, L = m.node_tree.nodes, m.node_tree.links; im = next(n for n in N_ if n.bl_idname == "ShaderNodeTexImage"); outs = [l.to_socket for l in im.outputs[0].links]; mx = N_.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(im.outputs[0], mx.inputs["A"]); mx.inputs["B"].default_value = T.hexrgb("#fff3c4"); [L.new(mx.outputs["Result"], q) for q in outs]
    return m, lambda u: setattr(mx.inputs["Factor"], "default_value", clamp(u))
def slices(name, n, r=.055):
    m, st = rawmat(); out = []; ed = mk("rawedge", "#fff0bc", shade=(.80, .68, .62)); ME = []
    for k in range(4): o = T.mesh_obj(f"{name}m{k}", _chip_bm(9, 9, .085, 0, k * 1.7, .85), [m, ed], "noline"); h = _hull(o, .070, taper=0); ME.append((o.data, h.data)); bpy.data.objects.remove(h); bpy.data.objects.remove(o)
    for i in range(n):
        e = _em(f"{name}{i}")
        for j, me in enumerate(ME[i % 4]): o = bpy.data.objects.new(f"{name}{i}_{j}", me); T.link(o, "noline"); o.parent = e; o.visible_shadow = j == 0
        e.scale = (r,) * 3; e.rotation_mode = "QUATERNION"; out.append(e)
    def setraw(u): st(u); setcol(ed, mixcol("#e8941e", "#fff0bc", clamp(u)), (.80, .62, .57))
    return out, setraw
# ================================================================ small furniture and things used in several scenes
def roundtable(name, x, y, r=.34, h=.70, cloth="#fffaf0", band="#f0403c"):
    """cloth down to the floor, waved hem"""
    e = _em(name); e.location = (x, y, 0); m = mk("rt" + cloth[1:], cloth, shade=(.76, .70, .88)); o = lathe(name + "c", [(0, h), (r, h), (r * 1.02, h - .02), (r * 1.04, h - .25), (r * 1.16, .03), (0, .03)], m, "noline", 64, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 + .06 * math.sin(a * 10) * clamp((h - .02 - v.co.z) / .5); v.co.x *= q; v.co.y *= q
    A(e, o, .010); q = lathe(name + "b", [(r * 1.005, h + .001), (r * 1.028, h - .018), (r * 1.032, h - .055), (r * 1.01, h - .055)], mk("rt" + band[1:], band), "noline", 64, smooth=True); A(e, q, .004); return e
def glassup(name, col="#ffd86a"):
    """drinking glass, root at the hand (stem)"""
    e = _em(name); A(e, lathe(name + "g", [(0, -.05), (.026, -.05), (.026, -.044), (.006, -.038), (.006, .012), (.030, .035), (.036, .095), (0, .095)], mk("dr" + col[1:], col, shade=(.80, .66, .66), gloss=.6), "noline", 22, smooth=True), .0055); return e
def whisk(name):
    """root at the hand, wires to -z"""
    e = _em(name); A(e, tubeobj(name + "h", [V((0, 0, .07)), V((0, 0, -.06))], .012, WOODK, 0), .006)
    for i in range(4): a = math.pi * i / 4; q = tubeobj(f"{name}w{i}", [V((.034 * math.sin(math.pi * u) ** .7 * math.cos(a) * s_, .034 * math.sin(math.pi * u) ** .7 * math.sin(a) * s_, -.05 - .13 * (u if s_ > 0 else u))) for s_, u in [(1, k / 10) for k in range(11)] + [(-1, 1 - k / 10) for k in range(1, 11)]], .0042, SILV, .0030, e, 6)
    return e
def bowl(name, r=.12, col="#ffc23a", fill="#fff4d0"):
    """mixing bowl, root on its foot, .10 high"""
    e = _em(name); A(e, lathe(name + "b", [(0, 0), (r * .50, 0), (r * .52, .012), (r * .82, .045), (r, .100), (r * 1.05, .102), (r * 1.05, .112), (r * .94, .110), (r * .84, .085), (0, .085)], mk("bw" + col[1:], col, gloss=.45), "noline", 40, smooth=True), .008); q = lathe(name + "f", [(0, .096), (r * .5, .094), (r * .90, .088), (0, .080)], mk("bwf", fill, shade=(.86, .76, .72)), "noline", 36, smooth=True); q.parent = e; q.visible_shadow = False; return e
def leather(d, S):
    """red book cover: gold border, a pan with round slices, no words"""
    w, h = S; R = random.Random(3); d.rectangle((0, 0, w, h), fill="#b3202e")
    for i in range(1500): x, y, r = R.uniform(0, w), R.uniform(0, h), R.uniform(2, 6); d.ellipse((x - r, y - r, x + r, y + r), fill=R.choice(("#a81c2a", "#bd2a36", "#b0222f")))
    G_ = "#ffc64a"; K_ = "#5a1020"
    for m, t in ((.055, 14), (.085, 6)): d.rectangle((w * m, w * m, w - w * m, h - w * m), outline=G_, width=t)
    for sx in (0, 1):
        for sy in (0, 1): X, Y = w * (.085 if sx == 0 else .915), (w * .085 if sy == 0 else h - w * .085); d.pieslice((X - w * .10, Y - w * .10, X + w * .10, Y + w * .10), 90 * [[0, 3], [1, 2]][sx][sy], 90 * [[0, 3], [1, 2]][sx][sy] + 90, fill=G_)
    X, Y = w * .5, h * .50; r = w * .235; d.rounded_rectangle((X - r * .16, Y + r * .8, X + r * .16, Y + r * 2.05), 26, fill=G_); d.ellipse((X - r, Y - r, X + r, Y + r), fill=G_); d.ellipse((X - r * .84, Y - r * .84, X + r * .84, Y + r * .84), fill="#8a1624"); [d.ellipse((X + a * r - r * .30, Y + b * r - r * .27, X + a * r + r * .30, Y + b * r + r * .27), fill=G_, outline=K_, width=7) for a, b in ((-.34, -.30), (.32, -.34), (.02, .06), (-.40, .30), (.42, .32))]
def coverpic(): return tex("pch_cover", (1000, 1320), leather)
def bookstand(name, w=.50):
    """slanting wooden rest that holds a book upright: root = middle of the table edge under the book"""
    e = _em(name); ib(name + "a", w, .10, .035, (0, .02, .018), WOODK, .008, .008, e); q = ib(name + "b", w * .8, .025, .46, (0, .085, .25), WOODK, .008, .008, e); ir(name + "c", (0, .10, .36), (0, .26, .012), .014, WOODD, .006, e); return e

def pagepic(k):
    """old printed pages: 0 = left (a potato being sliced), 1 = right ("1817", a pan with thin round slices); wavy lines instead of words"""
    def dr(d, S):
        w, h = S; K_ = "#5a3a34"; d.rectangle((0, 0, w, h), fill="#f8e8c2"); R = random.Random(4 + k); [d.ellipse((x - r, y - r * .8, x + r, y + r * .8), fill="#f3dfb2") for x, y, r in [(R.uniform(0, w), R.uniform(0, h), R.uniform(20, 90)) for _ in range(12)]]
        d.rectangle((w * .06, w * .06, w * .94, h - w * .06), outline=K_, width=7); d.rectangle((w * .085, w * .085, w * .915, h - w * .085), outline=K_, width=3)
        ln = lambda y, a, b: d.line([(lerp(a, b, i / 60) * w, y * h + 7 * math.sin(i * 1.3) * (0 if i % 13 > 10 else 1)) for i in range(61)], fill=K_, width=6)
        if k == 0:
            [ln(.16 + .055 * i, .16, .84 if i % 4 < 3 else .6) for i in range(8)]
            X, Y = w * .43, h * .76; d.ellipse((X - 210, Y - 100, X + 130, Y + 100), fill="#e2b06a", outline=K_, width=10); [d.ellipse((X + 90 + 62 * i, Y - 92, X + 150 + 62 * i, Y + 92), fill="#fff2c8", outline=K_, width=9) for i in range(4)]
        else:
            word(d, (w, int(h * .42)), "1817", "#a8202c", .52, .04, .02); X, Y, r = w * .5, h * .575, w * .30; d.rounded_rectangle((X - 30, Y + r * .9, X + 30, Y + r * 1.85), 26, fill="#8a5a3a", outline=K_, width=10); d.ellipse((X - r, Y - r, X + r, Y + r), fill="#6a6a86", outline=K_, width=13); d.ellipse((X - r * .84, Y - r * .84, X + r * .84, Y + r * .84), fill="#ffdf8a", outline=K_, width=8)
            for a, b in ((-.42, -.36), (.0, -.50), (.42, -.34), (-.52, .10), (-.06, -.02), (.42, .14), (-.22, .46), (.24, .50)): q = r * .23; d.ellipse((X + a * r - q, Y + b * r - q * .9, X + a * r + q, Y + b * r + q * .9), fill="#ffb93a", outline=K_, width=9); d.arc((X + a * r - q * .6, Y + b * r - q * .55, X + a * r + q * .6, Y + b * r + q * .55), 190, 280, fill="#fff0b0", width=9)
            pass
    return tex(f"pch_page{k}", (1000, 1320), dr)
class OldBook:
    """red cookery book standing upright, front to -y, root = middle of its foot, .50 x .66; open(u): the cover swings to the left, u = 0 shut .. 1 open"""
    def __init__(s, name, pages=False):
        s.root = _em(name); ib(name + "b", .50, .055, .66, (0, .008, .335), CRE, .004, .009, s.root); s.cv = _em(name + "c"); s.cv.parent = s.root; s.cv.location = (-.262, -.036, 0); ib(name + "k", .52, .018, .69, (.262, 0, .335), mk("bkred", "#b3202e", shade=(.60, .42, .62)), .003, .009, s.cv); picture(name + "p", coverpic(), .505, .6666, (.262, -.0155, .335), s.cv, d=.006); ib(name + "s", .035, .085, .70, (-.268, .010, .335), mk("bkred", "#b3202e"), .012, .009, s.root)
        if pages: e = _em(name + "i"); e.parent = s.cv; e.location = (.262, .0155, .335); e.rotation_euler = (0, 0, math.pi); picture(name + "q", pagepic(0), .490, .647, (0, 0, 0), e, d=.006); picture(name + "r", pagepic(1), .490, .647, (0, -.0255, .335), s.root, d=.006)
    def open(s, u): s.cv.rotation_euler = (0, 0, -D2(171) * u)
