# "Two pennies to sleep on a rope" in the Blender look: the rope, the row of lodgers, the cast, the hall. Import after setting BLIGHT.
# (called rbkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
# Everything is in "noline" with its own ink hull, so the line pass stays off and no line can blink. No scipy anywhere.
import os, sys
_RB = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_RB, "..", "croissant3d")); sys.path.insert(1, os.path.join(_RB, "..", "barber3d"))
import look as _LK
_LK.PRESETS["ropenight"] = dict(top="#141c56", mid="#2a3c8c", hor="#6a6ac0", gnd="#352c60", sun=(-.40, .74, -.66), col="#ffe2b0", tint=(1.12, .99, .82), k=1.)
_LK.PRESETS["ropemorn"] = dict(top="#5a8ae0", mid="#9cc8f4", hor="#ffe0d0", gnd="#7a88b8", sun=(-.36, .74, -.68), col="#e4f0ff", tint=(.94, 1.0, 1.08), k=1.)
_LK.PRESETS["ropestreet"] = dict(top="#101a50", mid="#2c4298", hor="#7f86d8", gnd="#4a4a88", sun=(.40, .72, -.68), col="#dfe6ff", tint=(1.0, 1.0, 1.02), k=1.)
_LK.PRESETS["roperooms"] = dict(top="#1c2260", mid="#3a3f90", hor="#8a6ac0", gnd="#3a2f60", sun=(-.36, .76, -.66), col="#ffe8c0", tint=(1.09, .99, .86), k=1.)
_LK.PRESETS["ropedesk"] = dict(top="#10264a", mid="#1f5070", hor="#5a90a0", gnd="#2a3048", sun=(-.50, .70, -.62), col="#ffe0a8", tint=(1.12, .99, .82), k=1.)
from crkit import *
from crkit import _em, _hull, _cyl, _add, _tor, _solid
import crkit as _CK
from cast3d import _bvh; from char3d import _ink_hull_mat; _CK._ink_hull_mat = _ink_hull_mat
N = TOT = 1366
grab("bandage3d/bkit.py", "scissors", "bm_"); grab("velcro3d/vkit.py", "_tube_bm", "tubes"); scissors = _CK.scissors
WALK_OK = True
def hexm(a, b, t): A_, B_ = (tuple(int(q.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)) for q in (a, b)); return "#%02x%02x%02x" % tuple(int(lerp(x, y, t)) for x, y in zip(A_, B_))
def lin(f, a, b): return clamp((f - a) / (b - a))
def e2(f, a, b): return ss(lin(f, a, b))
def face_cam(o):
    """soft halos turn to the camera"""
    d = cam.matrix_world.translation - o.matrix_world.translation; o.rotation_euler = (math.pi / 2 - 0, 0, math.atan2(d.y, d.x) + math.pi / 2)
# ================================================================ the rope: two twisted strands, redrawn every frame. It always runs mostly along x
ROPM = mk("rb_rope", "#f0b850", shade=(.70, .50, .56)); ROPR = .027
class Cable:
    def __init__(s, name, n=150, m=14, r=ROPR, mat=None, ol=.009):
        s.n, s.m, s.r = n, m, r; F_ = [(i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n - 1) for j in range(m)]
        for k in range(1, m - 1): F_ += [(0, k, k + 1, k + 1), ((n - 1) * m, (n - 1) * m + k + 1, (n - 1) * m + k, (n - 1) * m + k)]
        F_ = [q if len(set(q)) == 4 else q[:3] for q in F_]; s.sk = Skin(name, n * m, F_, mat or ROPM, ol); s.o = s.sk.o
    def set(s, pts, s0=0., up=(0, 1, 0)):
        """pts = the middle line (many points); s0 = running length at the first point, so that the twist of two pieces fits together"""
        P_ = np.array([tuple(p) for p in pts], float); L_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]); q = np.linspace(0, L_[-1], s.n); Q = np.stack([np.interp(q, L_, P_[:, k]) for k in range(3)], 1)
        d = np.gradient(Q, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); u = np.cross(d, np.tile(up, (s.n, 1))); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-9); w = np.cross(u, d); t = np.arange(s.m) * TAU / s.m
        a = t[None, :] - (q[:, None] + s0) * TAU / .15; rr = s.r * (1 + .16 * np.cos(2 * a)); s.sk.set((Q[:, None] + u[:, None] * (np.cos(t)[None] * rr)[..., None] + w[:, None] * (np.sin(t)[None] * rr)[..., None]).reshape(-1, 3))
def smooth_line(ks, n=160):
    """soft curve through (x, y, z) points, evenly in x"""
    ks = [np.array(tuple(k), float) for k in ks]; out = []
    for i in range(len(ks) - 1):
        p0, p1, p2, p3 = ks[max(0, i - 1)], ks[i], ks[i + 1], ks[min(len(ks) - 1, i + 2)]; m = max(2, n // (len(ks) - 1))
        for t in np.linspace(0, 1, m, endpoint=False): out.append(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    return out + [ks[-1]]
# ================================================================ clothes
def coatfront(ch, col, dark, btn="#ffd23f", patches=True):
    """old coat: lapels, buttons, bright patches with stitches (on the bean body)"""
    fr = _tor(ch); m = mk("lap" + dark[1:], dark)
    for s in (-1, 1): o = patch(f"{ch.name}_lp{s}", [(s * .010, s * .062, .135), (s * .008, s * .070, .085), (s * .006, s * .046, .035), (s * .004, s * .012, -.01)], fr, .008, m, n=8); o.parent = ch.torso; _hull(o, .004, taper=0)
    for i in range(3): q = _cyl(f"{ch.name}_bt{i}", .014, .010, (.0, fr(0, -.045 - .048 * i) - .008, -.045 - .048 * i), mk("btn" + btn[1:], btn), X90); q.parent = ch.torso; _hull(q, .003, taper=0)
    if patches:
        for k, (x, z, w, h, c) in enumerate(((-.078, -.075, .036, .034, "#ffc23a"), (.076, .000, .030, .032, "#ff7a4a"), (.066, -.115, .028, .026, "#7fd0ff"))):
            o = patch(f"{ch.name}_pa{k}", [(x - w, x + w * .9, z + h), (x - w * 1.05, x + w, z), (x - w * .92, x + w * 1.05, z - h)], fr, .009, mk("pat" + c[1:], c), n=8); o.parent = ch.torso; _hull(o, .0035, taper=0)
            for j in range(3): xx = x + w * (j - 1) * .7; q = rod(f"{ch.name}_ps{k}{j}", V((xx, fr(xx, z + h) - .013, z + h + .011)), V((xx, fr(xx, z + h) - .013, z + h - .010)), .0028, INKT, c="noline"); q.parent = ch.torso; q.visible_shadow = False
def shawl(ch, col, tail=True):
    """thick knitted scarf round the neck with one hanging end"""
    m = mk("shw" + col[1:], col); m2 = mk("shw2" + col[1:], hexm(col, "#fff4dc", .75)); o = lathe(ch.name + "_sh", [(.085, .180), (.135, .186), (.160, .160), (.160, .125), (.140, .098), (.095, .100)], m, "noline", 40, smooth=True); o.scale.y = .95; A(ch.torso, o, .007)
    if tail:
        fr = _tor(ch); q = patch(ch.name + "_st", [(.022, .078, .110), (.026, .084, .05), (.030, .088, -.01), (.032, .090, -.045)], fr, .020, m, n=8); q.parent = ch.torso; _solid(q, .012); _hull(q, .005, taper=0); q = patch(ch.name + "_su", [(.031, .0895, -.018), (.032, .0905, -.036)], fr, .036, m2, n=8); q.parent = ch.torso
def beanie(ch, col, band, pom=None):
    shell_hat(ch, "bean", col, .52, .02, .30, 1.075); bv = _bvh(); m = mk("bnb" + band[1:], band); G = []
    for i in range(48):
        th = TAU * i / 48; c = math.cos(th); z = (.30 + (.52 - .30) * max(0, c) ** .8 + (.02 - .30) * max(0, -c)) * RZ; d = V((math.sin(th), -math.cos(th), 0)); h = bv.ray_cast(V((0, 0, z)), d)[0]; r = h.xy.length * 1.075 + .004; G.append([V((d.x * (r + .012 * math.cos(a) - .004), d.y * (r + .012 * math.cos(a) - .004), z * 1.075 + .020 + .034 * math.sin(a))) for a in (TAU * j / 8 for j in range(8))])
    G.append(G[0]); bm = bmesh.new(); R_ = [[bm.verts.new(p) for p in g] for g in G[:-1]]
    for i in range(48):
        for j in range(8): bm.faces.new((R_[i][j], R_[(i + 1) % 48][j], R_[(i + 1) % 48][(j + 1) % 8], R_[i][(j + 1) % 8]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(ch.name + "_bnb", bm, m, "noline"); A(ch.head, o, .006)
    if pom: q = T.ell(ch.name + "_pom", (.062,) * 3, (0, .0, RZ * 1.075 + .045), mk("pom" + pom[1:], pom), c="noline", seg=20, rings=14); A(ch.head, q, .009)
def rednose(ch, col="#ff4a3d", r=.0225):
    y = _bvh().ray_cast(V((.004, -1, .004)), V((0, 1, 0)))[0].y; q = T.ell(ch.name + "_no", (r * 1.12, r * .8, r), (.004, y - .010, .004), mk("nose" + col[1:], col, shade=(.80, .50, .60), gloss=.5), c="noline", seg=20, rings=14); q.visible_shadow = False; A(ch.head, q, .0045); return q
# ================================================================ cast (same clothes in every scene)
def hero(name="he"):
    a = Act(Char(name, shirt="#2f8f9a", hair="#7a4526", hair_style="none"), 4); coatfront(a.ch, "#2f8f9a", "#1f6470"); shawl(a.ch, "#f0402f"); beanie(a.ch, "#ffb52e", "#f0402f", "#fff4dc"); rednose(a.ch); return a
def lodger(i, name=None):
    """the row on the bench: 0 drools (on the hero's right), 2 snores (on his left); 1 is the hero himself"""
    n = name or f"ld{i}"
    if i == 1: return hero(n)
    c = {0: ("#4fae4a", "#5a3a26", 7), 2: ("#ff7a35", "#9a4a22", 9), 3: ("#4a7fe0", "#efe9f2", 12), 4: ("#b04fc0", "#c8642a", 3), 5: ("#e8b020", "#3a2a30", 15), 6: ("#e0405f", "#d8602c", 6), 7: ("#5a5ad0", "#3a2a30", 11)}[i]
    a = Act(Char(n, shirt=c[0], hair=c[1], hair_style="mop" if i in (3, 6) else "none", moustache=i in (5,), stripes="#fff4dc" if i == 6 else None), c[2])
    if i == 0: plump(a.ch, 1.22); beanie(a.ch, "#8a4fd0", "#ffd23f")
    if i == 2: walrus(a.ch, "#9a4a22"); a.wal = bpy.data.objects[n + "_wal"]; a.wz = a.wal.location.z; bowler(a.ch, "#5a3f8a", "#ffc23a"); braces(a.ch, "#fff0c8")
    if i == 3: walrus(a.ch, "#efe9f2"); coatfront(a.ch, c[0], "#2f55a8", "#fff4dc", False)
    if i == 4: sys.modules["bd_common"].kerchief(a.ch, "#ffd9e0"); shawl(a.ch, "#ffc23a", False)
    if i == 5: peak_cap(a.ch, "#2f9a7a", "#1f6a5a", "#2a2a4a", brass=False); shawl(a.ch, "#e84a3a")
    if i == 7: top_hat(a.ch, "#4a3f6a", "#e2564a"); tie(a.ch, "#ffd23f", bow=True)
    return a
def warden(name="wa"):
    a = Act(Char(name, shirt="#7a4a34", hair="#4a3030", hair_style="none"), 8); plump(a.ch, 1.28); moust(a.ch, "#4a3030", 1.); peak_cap(a.ch, "#3a4a9a", "#ffc23a", "#1f1b2b", brass=True); apron(a.ch, "#f4e2c0"); return a
def valet(name="va"):
    """very polite: black tail coat, white front, red bow tie, smooth parted hair, thin moustache"""
    a = Act(Char(name, shirt="#3a3560", hair="#2a2034", hair_style="none"), 5); ch = a.ch; fr = _tor(ch); m = mk("vafront", "#fffaf0", shade=(.80, .76, .90))
    o = patch(name + "_fr", [(-.050, .050, .150), (-.058, .058, .10), (-.052, .052, .03), (-.034, .034, -.05), (-.010, .010, -.10)], fr, .008, m, n=10); o.parent = ch.torso; _hull(o, .004, taper=0); [setattr(q, "parent", ch.torso) for q in [_cyl(f"{name}_b{i}", .009, .012, (0, fr(0, z) - .012, z), GLD, X90) for i, z in enumerate((.055, .005, -.045))]]
    tie(ch, "#f0303f", bow=True); shell_hat(ch, "slick", "#2a2034", .60, -.35, -.05, 1.06, gloss=.6); curlm(ch, "#2a2034"); return a
def curlm(ch, col): moust(ch, col, .72)
def writer(name="wr"):
    """the writer at his desk: our own bean-head, tweed jacket, thin moustache, tall hair"""
    a = Act(Char(name, shirt="#a8713f", hair="#4a2f2a"), 3); ch = a.ch; coatfront(ch, "#a8713f", "#7a4c2c", "#ffe0a0", False); tie(ch, "#2f8f6a"); fr = _bvh(); m = mk("wmo", "#4a2f2a")
    for s in (-1, 1):
        P_ = []
        for i in range(9): x = s * (.006 + .050 * i / 8); z = -RZ * .25 - .012 * (i / 8); h = fr.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0]; P_.append(V((x, h.y - .008, z)))
        o = tubeobj(f"{name}_mo{s}", P_, .0075, m, .003, ch.head); o.visible_shadow = False
    return a
# ================================================================ small props
COPM = mk("rb_cop", "#d9813a", shade=(.70, .46, .54), gloss=.7)
def penny(name, r=.045):
    """old copper penny, faces to -y; no writing, a crown-like star"""
    e = _em(name); A(e, _cyl(name + "a", r, r * .26, O_, COPM, X90), .006); q = torus(name + "b", r * .80, r * .06, (0, -r * .13, 0), X90, mk("rb_cop2", "#ffb060", shade=(.76, .52, .56)), c="noline", seg=28, rs=6); q.parent = e; q = star(name + "c", "#ffd08a"); q.scale = (r * .50,) * 3; q.location = (0, -r * .20, 0); q.parent = e; q.visible_shadow = False; return e
def broom(name="brm"):
    """root = where the hands hold it; handle along +z, bristles at the far end +z"""
    e = _em(name); A(e, rod(name + "h", V((0, 0, -.42)), V((0, 0, .72)), .017, WOODL, c="noline"), .006); A(e, box(name + "b", .30, .07, .07, (0, 0, .74), WOODD, .015), .007); m = mk("brist", "#ffcf5a", shade=(.72, .52, .56)); A(e, loft(name + "c", [(0, .775, .15, .040), (0, .84, .17, .055), (0, .92, .185, .060)], m) if False else box(name + "c", .30, .085, .15, (0, 0, .85), m, .02), .008); return e
def bundle(name, r=.21, col="#e8a04a", spot="#fff0c8", seed=1):
    """knotted cloth bundle, soft: the lodgers' belongings. set scale.z to squash it. root on the floor"""
    e = _em(name); R_ = random.Random(seed); ph = R_.uniform(0, 6); m = mk("bun" + col[1:], col); bm = T.bm_sphere(1, 32, 20)
    for v in bm.verts: a = math.atan2(v.co.y, v.co.x); k = 1 + .045 * math.sin(5 * a + ph) + .03 * math.sin(3 * a + ph * 2) * (1 - v.co.z); v.co = V((v.co.x * r * k, v.co.y * r * .82 * k, max(-.72, v.co.z) * r * .62 + r * .43))
    o = T.mesh_obj(name + "a", bm, m, "noline"); A(e, o, .010)
    for i, (x, y, q) in enumerate(((.02, .0, .055), (-.045, .01, .042), (.075, -.01, .04))): b = T.ell(f"{name}k{i}", (q, q * .7, q * .8), (x, y, r * 1.06 + .01 * i), m, c="noline", seg=16, rings=10); A(e, b, .007)
    for i in range(5): a = -math.pi / 2 + (i - 2) * .55; z = r * (.50 + .16 * (i % 2)); q = T.ell(f"{name}d{i}", (.026, .008, .026), O_, mk("bus" + spot[1:], spot), c="noline", seg=14, rings=8); q.location = (r * .97 * math.cos(a), r * .80 * math.sin(a), z); q.rotation_euler = (0, 0, a + math.pi / 2); q.parent = e; q.visible_shadow = False
    return e
def lantern3(name, loc, cord=.6, k=1.):
    """hanging storm lantern with a warm flame; root at the hook"""
    e = _em(name); e.location = loc; g = _em(name + "g"); g.parent = e; g.scale = (k,) * 3; M_ = mk("lani", "#4a4a78", shade=(.60, .58, .82), gloss=.4); A(g, rod(name + "c", V((0, 0, 0)), V((0, 0, -cord)), .009, INKT, c="noline"), 0); g2 = _em(name + "h"); g2.parent = g; g2.location = (0, 0, -cord)
    A(g2, lathe(name + "t", [(0, 0), (.03, 0), (.045, -.05), (.105, -.085), (.105, -.10), (0, -.10)], M_, "noline", 30), .007); A(g2, lathe(name + "l", [(0, -.10), (.070, -.10), (.092, -.17), (.092, -.23), (.070, -.30), (0, -.30)], T.flat("rb_lamp", "#ffe08a", 1.12), "noline", 30, smooth=True), .006); A(g2, lathe(name + "f", [(0, -.30), (.095, -.30), (.105, -.33), (.105, -.36), (0, -.36)], M_, "noline", 30), .007)
    q = T.ell(name + "x", (.020, .020, .042), (0, -.092, -.205), T.flat("rb_flame", "#ff9a2e", 1.2), c="noline", seg=14, rings=10); q.parent = g2; q.visible_shadow = False
    for s in (-1, 1): A(g2, rod(f"{name}w{s}", V((s * .10, 0, -.09)), V((s * .10, 0, -.33)), .007, M_, c="noline"), .003)
    return e
class ZZ:
    """floating Z of a sleeper"""
    def __init__(s, name, n=3): s.o = []; [s.o.append(_mkz(f"{name}{i}")) for i in range(n)]
    def at(s, f, src, per=54, on=1.):
        for i, o in enumerate(s.o): u = ((f + i * per / len(s.o)) % per) / per; o.location = V(src) + V((.10 * math.sin(u * 5 + i) + .16 * u, -.02, .42 * u)); o.scale = (on * .085 * (.45 + .8 * u) * min(1, u * 6) * min(1, (1 - u) * 5) + 1e-5,) * 3; d = cam.matrix_world.translation - o.location; o.rotation_euler = (0, .25 * math.sin(u * 4), math.atan2(d.y, d.x) + math.pi / 2)
def _mkz(n):
    bm = bmesh.new(); P_ = [(-.5, .6), (.5, .6), (.5, .34), (-.12, -.34), (.5, -.34), (.5, -.6), (-.5, -.6), (-.5, -.34), (.12, .34), (-.5, .34)]; a = [bm.verts.new((x, -.10, z)) for x, z in P_]; b = [bm.verts.new((x, .10, z)) for x, z in P_]; bm.faces.new(a); bm.faces.new(b[::-1]); k = len(P_); [bm.faces.new((a[i], b[i], b[(i + 1) % k], a[(i + 1) % k])) for i in range(k)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, mk("rb_z", "#fff0a8", shade=(.86, .74, .70)), "noline", smooth=False); o.visible_shadow = False; _hull(o, .09, taper=0); return o
class Lids:
    """two dark eyelids over the lens: set(u) 0 = open .. 1 = shut"""
    def __init__(s, col="#0f0c22"):
        s.n = 24; F_ = [(i, i + 1, s.n + 2 + i, s.n + 1 + i) for i in range(s.n)]; s.d = [Dyn(f"lid{q}", 2 * (s.n + 1), F_, T.flat("rb_lid", col)) for q in (0, 1)]; [setattr(d.o, "visible_shadow", False) for d in s.d]
    def set(s, u):
        on_ = u > .001; [setattr(d.o, "hide_render", not on_) for d in s.d]
        if not on_: return
        M_ = cam.matrix_world; d = .30; h = d * 12 / cam.data.lens; w = h * .75
        for q, dd in ((1, s.d[0]), (-1, s.d[1])):
            co = []
            for z_ in (0, 1):
                for i in range(s.n + 1): x = -1 + 2 * i / s.n; edge = lerp(1.35 + .0 * x * x, -.03, u) - .34 * (1 - x * x) * 0 + .42 * (1 - x * x) * (1 - u) * u * 1.6 - (0 if u < 1 else 0); co.append(M_ @ V((x * w, q * h * (edge if z_ == 0 else 1.8), -d)))
            dd.set(co)
def peg(name):
    """wooden clothes peg, root at its mouth, standing up, faces -y"""
    e = _em(name); m = mk("rb_peg", "#ffd08a", shade=(.74, .56, .62))
    for q in (-1, 1): o = box(f"{name}{q}", .026, .030, .150, (q * .017, 0, .035), m, .006); o.rotation_euler = (0, q * .07, 0); A(e, o, .006)
    A(e, _cyl(name + "s", .011, .040, (0, -.004, .045), mk("rb_spr", "#8a90b8", gloss=.6), X90), .004); return e
def sock(name, c0, c1):
    """striped sock hanging from its top edge"""
    e = _em(name); m0, m1 = mk("sk" + c0[1:], c0), mk("sk" + c1[1:], c1); A(e, tubeobj(name + "a", [V(p) for p in ((0, 0, .0), (0, 0, -.10), (0, 0, -.19), (.008, 0, -.235), (.035, 0, -.268), (.075, 0, -.280), (.115, 0, -.283))], .042, m0, 0, None, 16), .008)
    for i, z in enumerate((-.012, -.075, -.135)): A(e, _cyl(f"{name}s{i}", .0455, .026, (0, 0, z), m1), .003)
    q = T.ell(name + "t", (.046, .045, .045), (.125, 0, -.283), m1, c="noline", seg=18, rings=12); A(e, q, .006); return e
# ================================================================ the hall: long bench, rope between two posts, stove, window and door in the end wall
XS = [-1.96 + .56 * i for i in range(8)]; HX = XS[1]; PA, PB = -2.62, 2.55; RY_, RZ_ = -.150, .545; YB, XE = 1.5, 3.4; SEAT = .36; ZS = SEAT - .56; CUTX = -2.36
def planktex(name, w, h, cols, rows, warm=None, seed=1, vert=False, wc="#ffc070"):
    """painted boards for a whole wall; warm = [(x, y from the top, radius)] in metres: painted lamp light"""
    def dr(d, S):
        W_, H_ = S; q = W_ / w; R_ = random.Random(seed); im = d._image; I_ = tuple(int(c * .55) for c in P._rgb(cols[0])); L_ = (w if vert else h) / rows
        for j in range(rows):
            c = P._rgb(cols[R_.randrange(len(cols))]); a, b = j * L_ * q, (j + 1) * L_ * q; d.rectangle((a, 0, b, H_) if vert else (0, a, W_, b), fill=c)
            for _ in range(5): t = R_.uniform(a + 6, b - 6); u = R_.uniform(0, (H_ if vert else W_)); l = R_.uniform(.3, 1.2) * q; c2 = tuple(int(x * R_.choice((.92, 1.07))) for x in c); d.line((t, u, t, u + l) if vert else (u, t, u + l, t), fill=c2, width=3)
            d.line((a, 0, a, H_) if vert else (0, a, W_, a), fill=I_, width=7); d.line((a + 7, 0, a + 7, H_) if vert else (0, a + 7, W_, a + 7), fill=tuple(min(255, int(x * 1.12)) for x in c), width=4)
            for _ in range(2): u = R_.uniform(0, (H_ if vert else W_)); d.line((a, u, b, u) if vert else (u, a, u, b), fill=I_, width=6)
        if warm:
            X, Y = np.meshgrid(np.arange(W_) / q, np.arange(H_) / q); g = np.zeros_like(X)
            for x, y, r in warm: g = np.maximum(g, np.exp(-((X - x) ** 2 + (Y - y) ** 2) / r ** 2))
            A_ = np.asarray(im).astype(float); wv = np.array(P._rgb(wc), float); g = (g * .62)[..., None]; im.paste(Image.fromarray(np.clip(A_ * (1 - g) + g * (A_ * .45 + wv * .62), 0, 255).astype("uint8")))
    return tex(name, (int(w * 260), int(h * 260)), dr)
def flatwall(name, w, h, path, par=None, th=.14, sh=(.60, .56, .84)):
    """wall w x h with its own painted picture once over the front; root: bottom left corner, front to -y"""
    o = T.box(name, (w, th, h), (w / 2, th / 2, h / 2), T.toon("rbw_" + name, "#ffffff", tex=path, shadow=sh, ao=False, grad=.35), c="noline"); uvplane(o); o.parent = par; o.visible_shadow = False; return o
def sash(name, x, z, w, h, mat, par, n=(1, 1)):
    o = lattice(name, [(x - w / 2 - .08, x - w / 2 + .015)] + [(x - .02, x + .02)] * n[0] + [(x + w / 2 - .015, x + w / 2 + .08)], [(z - h / 2 - .08, z - h / 2 + .015)] + [(z - .02, z + .02)] * n[1] + [(z + h / 2 - .015, z + h / 2 + .08)], -.075, .06, mat, .010); o.parent = par; return o
def roofs_pic(name, night):
    """the roofs of old London in the snow"""
    def dr(d, S):
        W_, H_ = S; gradient(d, S, *(("#1a2a70", "#3a56b0", "#8a90d8") if night else ("#6fa4ea", "#a8ccf6", "#ffe0d0"))); R_ = random.Random(6); a, b, c = ("#2c3478", "#232a62", "#eaf0ff") if night else ("#7a8cc4", "#64749f", "#ffffff"); I_ = "#1c1a40" if night else "#4a4a80"
        d.ellipse((W_ * .66, H_ * .10, W_ * .66 + 130, H_ * .10 + 130), fill="#fff2b8" if night else "#fff8e0")
        for k, (y, hh) in enumerate(((.60, .16), (.76, .20))):
            for i in range(6):
                x = (i - .5 + .4 * k) * W_ / 5; y0 = H_ * (y + .03 * math.sin(i * 2.4 + k)); w = W_ / 5 + 14; d.polygon([(x, H_), (x, y0), (x + w / 2, y0 - H_ * hh * .6), (x + w, y0), (x + w, H_)], fill=a if k == 0 else b, outline=I_); d.line([(x - 6, y0), (x + w / 2, y0 - H_ * hh * .6), (x + w + 6, y0)], fill=c, width=26, joint="curve"); d.rectangle((x + w * .70, y0 - H_ * hh * .75, x + w * .82, y0 - H_ * .02), fill=b, outline=I_, width=4); d.rectangle((x + w * .67, y0 - H_ * hh * .80, x + w * .85, y0 - H_ * hh * .72), fill=c)
                if R_.random() < .75: d.rectangle((x + w * .30, y0 + 40, x + w * .48, y0 + 96), fill="#ffd25a" if night else "#5a6aa0", outline=I_, width=5)
    return tex(name, (900, 1000), dr)
def clock_face(name, size=900):
    """five o'clock, painted: also the drawing on the writer's page uses the same numbers-free dial"""
    def dr(d, S):
        w = S[0]; c = w / 2; d.rectangle((0, 0, w, w), fill="#fff6dc"); I_ = "#2a1a30"
        for i in range(12): a = TAU * i / 12; r0, r1 = (.36, .45) if i % 3 == 0 else (.40, .45); d.line((c + w * r0 * math.sin(a), c - w * r0 * math.cos(a), c + w * r1 * math.sin(a), c - w * r1 * math.cos(a)), fill=I_, width=int(w * (.030 if i % 3 == 0 else .018)))
    return tex(name, (size, size), dr)
class Clock:
    """round wall clock, faces -y; hand(h) sets the time in hours"""
    def __init__(s, name, r, par=None, loc=O_):
        s.e = e = _em(name); e.parent = par; e.location = loc; A(e, lathe(name + "r", [(0, 0), (r * 1.16, 0), (r * 1.20, .03), (r * 1.14, .075), (r * 1.0, .080), (r * .98, .045), (0, .045)], mk("rb_clk", "#b8482f", shade=(.62, .46, .62), gloss=.3), "noline", 56, smooth=False), .011); e.children[0].rotation_euler = X90
        o = T.cyl(name + "f", r * 1.0, .012, (0, -.050, 0), emit_tex(name + "_ft", clock_face("rb_clock")), c="noline", seg=56) if False else T.box(name + "f", (r * 2, .010, r * 2), (0, -.040, 0), emit_tex(name + "_ft", clock_face("rb_clock")), c="noline")
        bm = bmesh.new(); vs = [bm.verts.new((r * 1.0 * math.cos(TAU * i / 56), 0, r * 1.0 * math.sin(TAU * i / 56))) for i in range(56)]; f_ = bm.faces.new(vs); uvl = bm.loops.layers.uv.new()
        for lp in f_.loops: lp[uvl].uv = (.5 + lp.vert.co.x / (2 * r), .5 + lp.vert.co.z / (2 * r))
        f_.normal_update()
        if f_.normal.y > 0: f_.normal_flip()
        mt_ = o.data.materials[0]; bpy.data.objects.remove(o); o = T.mesh_obj(name + "f", bm, mt_, "noline", smooth=False); o.location = (0, -.062, 0); o.parent = e; o.visible_shadow = False; s.h = []
        for k, (L, w) in enumerate(((.50, .058), (.78, .040))): g = _em(f"{name}g{k}"); g.parent = e; g.location = (0, -.078 - .010 * k, 0); q = box(f"{name}h{k}", r * w * 2, .008, r * (L + .12), (0, 0, r * (L - .12) / 2), INKT, 0); q.parent = g; q.visible_shadow = False; s.h.append(g)
        q = _cyl(name + "p", r * .075, .020, (0, -.095, 0), mk("rb_clk", "#b8482f"), X90); q.parent = e; q.visible_shadow = False
    def hand(s, h): s.h[0].rotation_euler = (0, TAU * h / 12, 0); s.h[1].rotation_euler = (0, TAU * (h % 1), 0)
class Hall:
    def __init__(s, night=True):
        s.night = night; W1 = ("#4a62b0", "#4259a4", "#506ab8") if night else ("#86a2d8", "#7c98d0", "#90ace0"); FL_ = ("#8a6a9a", "#7e6090", "#9474a2") if night else ("#a894b8", "#9c88ae", "#b2a0c0"); TR = mk("rb_trim" + str(night), "#2f3f86" if night else "#5f7cba"); s.TR = TR; WF = mk("rb_wfr", "#ffe2b0", shade=(.72, .60, .76)); H_ = 3.0; X0 = -3.7
        k = lambda x: x - X0
        o = flatwall("bk", XE + .14 - X0, H_, planktex("rb_bk" + str(night), XE + .14 - X0, H_, W1, 12, [(k(-.35), 2.1, 1.15), (k(.35), .85, 1.0)] if night else [(k(-.35), 2.1, .7)], 3)); o.location += V((X0, YB, 0)); floor_ = T.box("fl", (XE + .3 - X0, YB + 5.1, .1), ((XE + X0) / 2, (YB - 5.) / 2, -.05), T.toon("rbw_fl" + str(night), "#ffffff", tex=planktex("rb_fl" + str(night), 3., 3., FL_, 12, None, 5), shadow=(.60, .54, .84), ao=False, grad=.35), c="noline"); T.uv_box(floor_, 3.)
        ce = T.box("ce", (XE + .3 - X0, YB + 5.1, .1), ((XE + X0) / 2, (YB - 5.) / 2, H_ + .05), T.flat("rb_ceil" + str(night), "#2a3474" if night else "#6880bc"), c="noline"); ce.visible_shadow = False
        for i, x in enumerate((-2.9, -1.5, -.1, 1.3, 2.7)): b = ib(f"bm{i}", .17, YB + 5., .20, (x, (YB - 5.) / 2 + .1, H_ - .06), mk("rb_beam", "#8a5a4a", shade=(.60, .48, .70)), .01, .010); [setattr(q, "visible_shadow", False) for q in [b, *b.children]]
        ib("skb", XE - X0 - .1, .10, .20, ((XE + X0) / 2, YB - .02, .08), TR, .01, .008); ib("rail", XE - X0 - .1, .07, .11, ((XE + X0) / 2, YB - .015, 1.62), TR, .01, .008)
        # things on the hooks of the back wall
        for i, (x, c, L) in enumerate(((-2.65, "#d8623f", .62), (-1.75, "#3f9a86", .70), (1.25, "#e8a83a", .66), (2.05, "#8a55c0", .58), (2.75, "#d8623f", .52))):
            q = _cyl(f"hk{i}", .022, .10, (x, YB - .09, 1.62), GLD, X90); _hull(q, .005, taper=0); e = _em(f"hc{i}"); e.location = (x, YB - .13, 1.60); m = mk("hcm" + c[1:], c); A(e, lathe(f"hb{i}", [(0, .015), (.045, .01), (.115, -.07), (.145, -.20), (.150, -.42), (.185, -L), (.165, -L - .02), (0, -L + .02)], m, "noline", 34, smooth=True), .009); e.scale = (1.35, .42, 1.1)
            for q_ in (-1, 1): A(e, tubeobj(f"hs{i}{q_}", [V((q_ * .10, 0, -.08)), V((q_ * .175, -.03, -.26)), V((q_ * .185, -.05, -.47))], .042, m, 0), .008)
        # stove with a warm mouth
        e = _em("stv"); e.location = (-.35, 1.04, 0); IR = mk("rb_iron", "#4a4a80", shade=(.58, .56, .82), gloss=.35); A(e, lathe("st0", [(0, -.05), (.30, -.05), (.30, .05), (.25, .10), (.29, .16), (.31, .42), (.29, .68), (.24, .74), (.29, .78), (.29, .82), (.10, .88), (0, .88)], IR, "noline", 44, smooth=False), .011); A(e, tubeobj("st1", [V((0, .02, .85)), V((0, .02, 1.6)), V((0, .02, 3.05))], .075, IR, 0), .009); q = box("st2", .27, .05, .22, (0, -.300, .42), IR, .02); A(e, q, .007); s.fire = T.box("st3", (.19, .02, .14), (0, -.334, .42), T.flat("rb_fire", "#ff9a35" if night else "#7a4a5a", 1.15 if night else 1.), c="noline"); s.fire.parent = e; s.fire.visible_shadow = False; A(e, lathe("st4", [(.076, 1.30), (.10, 1.30), (.10, 1.36), (.076, 1.36)], IR, "noline", 30), .006)
        if night: q = glow("stg", (-.35, 1.42, .46), .62, "#ffb04a", .50); s.g = [q]
        else: s.g = []
        # end wall (built facing -y, then turned: its x runs to world -y)
        E1 = s.E = _em("endw"); E1.location = (XE, 0, 0); E1.rotation_euler = (0, 0, -math.pi / 2); WX, WZ, WW, WH = -.52, 1.74, .98, 1.10; DX, DW, DH = 1.22, .86, 1.86; s.W = (WX, WZ, WW, WH); s.D = (DX, DW, DH); m = T.toon("rbw_en" + str(night), "#ffffff", tex=planktex("rb_en" + str(night), 5.0, H_, W1, 12, None, 9), shadow=(.60, .56, .84), ao=False, grad=.35)
        mid = .36
        def piece(n, x0, x1, hx0, hx1, z0, z1):
            bm = bmesh.new(); X = [x0, hx0, hx1, x1]; Z = [-.05, z0, z1, H_]; G = {}
            v = lambda i, j, y: G.setdefault((i, j, y), bm.verts.new((X[i], y * .14, Z[j]))) if (i, j, y) not in G else G[i, j, y]
            open_ = lambda i, j: i == 1 and Z[j] >= z0 - 1e-6 and Z[j + 1] <= z1 + 1e-6 and Z[j + 1] > Z[j]
            for i in range(3):
                for j in range(3):
                    if Z[j + 1] - Z[j] < 1e-6 or open_(i, j): continue
                    bm.faces.new((v(i, j, 0), v(i + 1, j, 0), v(i + 1, j + 1, 0), v(i, j + 1, 0)))
            a, b, c, d = (hx0, z0), (hx1, z0), (hx1, z1), (hx0, z1)
            for p, q in ((a, b), (b, c), (c, d), (d, a)): bm.faces.new([bm.verts.new(t) for t in ((p[0], 0, p[1]), (p[0], .14, p[1]), (q[0], .14, q[1]), (q[0], 0, q[1]))])
            o = T.mesh_obj(n, bm, m, "noline", smooth=False); uv = (o.data.uv_layers.active or o.data.uv_layers.new()).data
            for p in o.data.polygons:
                for li in p.loop_indices: co = o.data.vertices[o.data.loops[li].vertex_index].co; uv[li].uv = ((co.x + 1.6 + co.y) / 5., co.z / H_)
            o.parent = E1; o.visible_shadow = False
        piece("ew1", -1.6, mid, WX - WW / 2, WX + WW / 2, WZ - WH / 2, WZ + WH / 2); piece("ew2", mid, 4.8, DX - DW / 2, DX + DW / 2, -.05, DH)
        sash("wfr", WX, WZ, WW, WH, WF, E1); ib("wsl", WW + .34, .26, .06, (WX, -.06, WZ - WH / 2 - .10), WF, .012, .009, E1); pic("wvw", roofs_pic("rb_roofs" + str(night), night), 3.6, 4.0, (WX - .1, 1.5, WZ + .15), E1, em=1.0); snowcap("wsn", [(WX - WW / 2 + .02, WZ - WH / 2), (WX + WW / 2 - .02, WZ - WH / 2)], .06, .30, .11, E1)
        for t in (-1, 1): o = cloth(f"cu{t}", *(sorted((WX + t * (WW / 2 + .20), WX + t * (WW / 2 - .10)))), -.13, WZ - WH / 2 - .14, WZ + WH / 2 + .16, 2, .030, mk("rb_cur", "#d8503f", shade=(.60, .44, .66)), .008); o.parent = E1
        A(E1, rod("cur", V((WX - .80, -.13, WZ + WH / 2 + .17)), V((WX + .80, -.13, WZ + WH / 2 + .17)), .020, WOODD, c="noline"), .006); s.sn = Snow("hs", 46, (XE + .22, -WX - .9, .9), (XE + 1.25, -WX + .9, 2.9), .024, .016)
        ib("sk2a", mid + 1.45, .10, .20, ((mid - 1.45) / 2 + .22, -.0, .08), TR, .01, .008, E1); ib("sk2b", 2.6, .10, .20, (DX + DW / 2 + .15 + 1.3, 0, .08), TR, .01, .008, E1)
        # door: frame, leaf on hinges at its right side (seen from the room), passage behind it
        lt = lattice("dfr", [(DX - DW / 2 - .13, DX - DW / 2 + .02), (DX + DW / 2 - .02, DX + DW / 2 + .13)], [(DH - .02, DH + .14)], -.06, .10, TR, .010); lt.parent = E1
        s.door = _em("door"); s.door.parent = E1; s.door.location = (DX + DW / 2 - .035, .03, 0); g = s.door; w = DW - .07; dm = mk("rb_door", "#c8503a", shade=(.60, .44, .64)); dd = mk("rb_door2", "#a83c34", shade=(.60, .44, .64)); ib("dl", w, .06, DH - .05, (-w / 2, 0, DH / 2 - .005), dm, .008, .009, g)
        for i, (z, h) in enumerate(((.46, .62), (1.32, .76))): o = T.box(f"dp{i}", (w - .26, .030, h), (-w / 2, -.039, z), dd, c="noline"); o.parent = g; o = T.box(f"dq{i}", (w - .242, .024, h + .018), (-w / 2, -.030, z), INKT, c="noline"); o.parent = g
        q = T.ell("dk", (.035,) * 3, (-w + .075, -.075, .90), GLD, c="noline", seg=18, rings=12); A(g, q, .006); s.key = _cyl("dke", .013, .012, (-w + .075, -.036, .795), INKT, X90); s.key.parent = g; q = box("dkf", .012, .012, .035, (-w + .075, -.036, .775), INKT); q.parent = g; s.kw = (DX + DW / 2 - .035 - w + .075, .785)
        pa = T.box("pas", (1.6, .1, 2.4), (DX, 1.25, 1.1), T.flat("rb_pas" + str(night), "#ffd98a" if not night else "#ffc05a", 1.05), c="noline"); pa.parent = E1; pa.visible_shadow = False; o = T.box("paf", (1.6, 1.3, .1), (DX, .72, -.045), T.flat("rb_paf", "#e8a860"), c="noline"); o.parent = E1
        for t in (-1, 1): o = T.box(f"pw{t}", (.1, 1.25, 2.4), (DX + t * .62, .75, 1.1), T.flat("rb_pw", "#f0b45a"), c="noline"); o.parent = E1; o.visible_shadow = False
        s.clk = Clock("clk", .225, E1, (DX, -.03, DH + .50))
        # little table with an empty plate between window and door
        s.tb = _em("tbl"); s.tb.parent = E1; s.tb.location = (.33, -.36, 0); g = s.tb; ib("tb0", .56, .46, .05, (0, 0, .66), WOODL, .012, .009, g); [ib(f"tb{x}{y}", .05, .05, .66, (x * .22, y * .17, .305), WOODK, .008, .007, g) for x in (-1, 1) for y in (-1, 1)]; ib("tb1", .48, .38, .08, (0, 0, .60), WOODK, .008, .006, g)
        A(g, lathe("plt", [(0, .690), (.09, .690), (.150, .712), (.158, .716), (.150, .722), (.09, .702), (0, .702)], mk("rb_plate", "#fffaf0", shade=(.78, .76, .94), gloss=.4), "noline", 44, smooth=True), .007); A(g, torus("plr", .118, .004, (0, 0, .7125), O_, mk("rb_plb", "#4a8fe0"), c="noline", seg=40, rs=6), 0)
        # posts, bench
        PM = mk("rb_post", "#c07a42", shade=(.62, .48, .62)); s.ring = []
        for i, x in enumerate((PA, PB)): ib(f"po{i}", .13, .13, 1.02, (x, RY_ + .13, .50), PM, .015, .010); q = T.ell(f"pk{i}", (.085, .085, .075), (x, RY_ + .13, 1.05), PM, c="noline", seg=20, rings=14); _hull(q, .009, taper=0); q = torus(f"pr{i}", .058, .015, (x, RY_ + .045, RZ_), (0, math.pi / 2, 0), IRON, c="noline", seg=24, rs=8); _hull(q, .005, taper=0)
        ib("bn0", PB - PA - .5, .36, .06, ((PA + PB) / 2, .05, SEAT - .035), WOODL, .012, .010); ib("bn1", PB - PA - .6, .05, .13, ((PA + PB) / 2, .16, SEAT - .11), WOODK, .008, .007); [ib(f"bnl{i}", .08, .30, SEAT - .05, (x, .06, (SEAT - .05) / 2), WOODK, .01, .008) for i, x in enumerate((-2.30, -1.12, .0, 1.12, 2.24))]
        # lantern over the row
        if night: s.lan = lantern3("lan", (.35, .35, H_ - .12), .62, 1.15); s.lg = glow("lang", (.35, .30, 2.02), .95, "#ffd070", .55); s.g.append(s.lg)
        else: s.lan = lantern3("lan", (.35, .35, H_ - .12), .62, 1.15); [setattr(q, "data", q.data) for q in ()]
        # belongings on the floor in front of the row: the soft pile
        BC = (("#e8a04a", "#fff0c8"), ("#d8556f", "#ffe08a"), ("#4fa0d8", "#fff0c8"), ("#8a5fd0", "#ffd0e0"), ("#4fb07a", "#fff0c8")); s.bu = []
        for i in range(17): b = bundle(f"bu{i}", .20 + .02 * (i % 3), *BC[(i * 2) % 5], seed=i); b.location = (-2.26 + .285 * i, -.80 - (.17 if i % 2 else -.03), .0); b.rotation_euler = (0, 0, .3 * math.sin(i * 1.7)); s.bu.append(b)
        # near end of the room
        ib("nw", .14, 6.5, H_ + .1, (-3.72, -1.7, H_ / 2), T.toon("rb_nw" + str(night), W1[0], shadow=(.60, .56, .84), ao=False, grad=.35), 0, 0); bpy.data.objects["nw"].visible_shadow = False
    def at(s, f):
        s.sn.at(f)
        for i, g in enumerate(s.g): face_cam(g); k = 1 + .035 * math.sin(f * .31 + i) + .02 * math.sin(f * .73 + 2 * i); g.scale = ((.62, .95)[i] * k,) * 3
# ---------------------------------------------------------------- sitting, hanging, falling
def ropeline(f, sag=1., sw=0., vib=0., Y=RY_, Z=RZ_):
    """middle of the rope over x. It is held by the ring of each post; between them it lies at (Y, Z): tight at chest height, or slack on the floor. sw = swing in metres, vib = trembling"""
    def r(x):
        u = clamp((x - PA) / (PB - PA)); b = max(0., math.sin(math.pi * u)); y0 = RY_ + .045; q = min(1., b / .24); q = q * q * (3 - 2 * q); return V((x, y0 + (Y - y0) * q + sw * b ** .6, RZ_ + (Z - RZ_) * q - .030 * sag * b + vib * math.sin(u * 11 * math.pi) * math.sin(f * 2.2)))
    return r
def sit(a, f, x, ex, k, rp, up=0., head=(0, 0, 0), arms=None, dy=0., lf=0., dz=0., ln=None, **kw):
    """k = 0 sits upright with the hands on the knees .. 1 hangs over the rope; up lifts the arms first; rp = place of the rope at x"""
    p = rp(x); A_ = {}; sw = (p.y - RY_) * (k > 0)
    for s_, q in (("L", 1), ("R", -1)):
        rest = V((x + q * .115, -.235, .47)); high = V((x + q * .20, -.215, .84)); over = V((x + q * .150, p.y - .115, p.z - .205 + .012 * math.sin(f * .11 + a.seed + q))); h = rest.lerp(high, up) if k <= 0 else (rest.lerp(high, up)).lerp(over, k); A_[s_] = h
    lean = lerp(.02, .36, k if ln is None else ln) - sw * .9 * k + lf; a.at(x, dy + sw * .25 * k, 0, ZS + dz)
    if arms: A_.update(arms)
    kk = max(up, k); kw.setdefault("poles", {"L": (lerp(.24, .28, kk), lerp(.12, -.62, kk), lerp(-.30, .42, kk)), "R": (-lerp(.24, .28, kk), lerp(.1, -.62, kk), lerp(-.25, .42, kk))}); kw.setdefault("legs", ((.09, -.335 - dy, -ZS - dz), (-.09, -.335 - dy, -ZS - dz)))
    LL = C.LEG_L; C.LEG_L = .37                      # knees come over the edge of the bench, never through it
    a.pose(f, ex, armL=A_["L"], armR=A_["R"], lean=lean, head_yaw=head[0], head_tilt=head[1], head_nod=head[2], **kw); C.LEG_L = LL
# ================================================================ falling off the cut rope, onto the bundles
def fall(a, f, x, u, ex, rp, end=(0., -.44, .37), rz=0., head=0., arms=None, hang=(-.1, 0, .17), **kw):
    """u = 0 hangs over the rope .. 1 lies with the head on the bundles; feet stay where they were"""
    if u <= 0: sit(a, f, x, ex, 1., rp, head=hang, **kw); return
    e = u * u * (3 - 2 * u) * .35 + u * u * .65; hop = .10 * math.sin(math.pi * min(1, u * 1.25)); X = x + end[0] * e; Y = end[1] * e; Z = lerp(.572, end[2], e) + hop * (1 - e); lean = lerp(.36, 1.24, e)
    A_ = {}
    for s_, q in (("L", 1), ("R", -1)): p0 = V((x + q * .150, -.265, .34)); p1 = V((X + q * .25, Y - .20, Z + .36)); p2 = V((X + q * .235, Y - .40, .40)); t = clamp(u / .5); A_[s_] = p0.lerp(p1, ss(t)) if u < .5 else p1.lerp(p2, ss((u - .5) / .5))
    if arms: A_.update(arms)
    z = Z - C.TOR_C; a.at(X, Y, 0, z); c, s = math.cos(rz * e), math.sin(rz * e)
    lg = [(q * .09 + x - X, -.335 - Y, -z) for q in (1, -1)]; LL = C.LEG_L; C.LEG_L = lerp(.37, .30, e); a.pose(f, ex, armL=A_["L"], armR=A_["R"], lean=lean, head_yaw=lerp(hang[0], rz, e), head_tilt=0, head_nod=lerp(hang[2], head - .55, e), legs=lg, poles={"L": (.35, -.3, .5), "R": (-.35, -.3, .5)}, **kw); C.LEG_L = LL
# ================================================================ rooster on the sill, mouse on the plate, spider at the door
class Rooster:
    """fast asleep, with a little night cap; faces -y, root at its feet, about .5 high"""
    def __init__(s, name="ro", par=None):
        e = s.root = _em(name); e.parent = par; b = s.b = _em(name + "b"); b.parent = e; m = mk("ro_w", "#ff9a3a", shade=(.72, .50, .60)); m2 = mk("ro_t", "#2f8f7a", shade=(.54, .54, .78), gloss=.3); r = mk("ro_r", "#f0303f", shade=(.66, .42, .62), gloss=.2); y_ = mk("ro_y", "#ffcf2e", shade=(.76, .54, .56))
        o = lathe(name + "bd", [(0, .015), (.085, .03), (.130, .10), (.125, .17), (.085, .24), (.055, .30), (0, .31)], m, "noline", 36, smooth=True); o.scale.y = .95; A(b, o, .010)
        for i in range(4): a = (i - 1.5) * .42; q = tubeobj(f"{name}t{i}", [V((0, .08, .12)), V((.10 * math.sin(a), .20, .26)), V((.20 * math.sin(a), .23, .38)), V((.30 * math.sin(a), .19, .44))], .030, (m2, mk("ro_t2", "#3a5fc0"))[i % 2], 0); A(b, q, .008)
        h = s.h = _em(name + "h"); h.parent = b; h.location = (0, -.015, .30); A(h, T.ell(name + "hd", (.082, .078, .080), (0, 0, .055), m, c="noline", seg=26, rings=16), .009); bk = lathe(name + "bk", [(0, .070), (.008, .064), (.026, .010), (.028, 0), (0, -.004)], y_, "noline", 18, smooth=True); bk.rotation_euler = (math.pi / 2 + .15, 0, 0); bk.location = (0, -.068, .040); A(h, bk, .006)
        for q in (-1, 1): A(h, T.ell(f"{name}wt{q}", (.018, .014, .032), (q * .015, -.076, -.005), r, c="noline", seg=14, rings=10), .005); o = tubeobj(f"{name}ey{q}", [V((q * .034 + .022 * math.cos(t), -.074 + .008 * abs(math.cos(t)), .076 - .014 * math.sin(t))) for t in np.linspace(.1, math.pi - .1, 8)], .0055, INKT, 0); o.parent = h; o.visible_shadow = False
        for i in range(3): A(h, T.ell(f"{name}cb{i}", (.016, .032, .036), (0, -.030 + .036 * i, .140 + .012 * (i == 1)), r, c="noline", seg=16, rings=10), .006)
        for q in (-1, 1): w = T.ell(f"{name}wg{q}", (.030, .085, .070), (q * .118, .0, .140), mk("ro_wg", "#e8742a", shade=(.70, .48, .60)), c="noline", seg=20, rings=12); A(b, w, .008); A(e, tubeobj(f"{name}l{q}", [V((q * .045, .0, .045)), V((q * .045, -.0, .008)), V((q * .050, -.055, .006))], .010, y_, 0), .004)
    def pose(s, f, nod=0., k=1.): br = math.sin(f * .16); s.b.scale = (1 + .025 * br, 1 + .025 * br, 1 - .015 * br); s.h.rotation_euler = (.30 + .10 * br + nod, .16 + .04 * math.sin(f * .08), .1); s.root.scale = (k,) * 3
class Mouse:
    """hungry mouse, faces -y, root at its feet, about .2 high"""
    def __init__(s, name="mo", par=None):
        e = s.root = _em(name); e.parent = par; b = s.b = _em(name + "b"); b.parent = e; m = mk("mo_g", "#b8b4dc", shade=(.66, .62, .84)); p = mk("mo_p", "#ff9ab0", shade=(.80, .58, .70)); A(b, T.ell(name + "bd", (.050, .046, .062), (0, 0, .062), m, c="noline", seg=22, rings=14), .006); A(b, T.ell(name + "be", (.032, .012, .042), (0, -.040, .056), mk("mo_b", "#f4f0ff"), c="noline", seg=18, rings=12), 0)
        h = s.h = _em(name + "h"); h.parent = b; h.location = (0, -.004, .118); hd = T.ell(name + "hd", (.055, .058, .050), (0, -.006, .034), m, c="noline", seg=24, rings=16)
        for v in hd.data.vertices:
            if v.co.y < 0: v.co.x *= 1 - .35 * (v.co.y / -.058) ** 2; v.co.z *= 1 - .30 * (v.co.y / -.058) ** 2
        A(h, hd, .006); s.ear = []
        for q in (-1, 1): g = _em(f"{name}eg{q}"); g.parent = h; g.location = (q * .046, .010, .072); A(g, T.ell(f"{name}ea{q}", (.036, .012, .038), (q * .012, 0, .018), m, c="noline", seg=20, rings=12), .006); o = T.ell(f"{name}eb{q}", (.023, .008, .025), (q * .012, -.008, .018), p, c="noline", seg=16, rings=10); o.parent = g; s.ear.append((q, g)); A(h, T.ell(f"{name}ew{q}", (.0165, .010, .020), (q * .022, -.046, .046), WHTF, c="noline", seg=16, rings=10), .004)
        s.pu = [T.ell(f"{name}pp{q}", (.0080, .006, .010), O_, INKT, c="noline", seg=12, rings=8) for q in (-1, 1)]; [setattr(q, "parent", h) for q in s.pu]; q = T.ell(name + "n", (.011, .010, .009), (0, -.066, .032), p, c="noline", seg=14, rings=10); A(h, q, .003); s.arm = [Tube(f"{name}ar{q}", 8, .0075, INKT, .0001, 8) for q in (0, 1)]; s.tail = Tube(name + "tl", 22, .0085, p, .004, 8); [setattr(t.o if hasattr(t, "o") else t.a.o, "parent", e) or setattr(t.b.o, "parent", e) for t in (*s.arm, s.tail)]
        for q in (-1, 1): A(e, T.ell(f"{name}f{q}", (.018, .032, .010), (q * .026, -.022, .010), p, c="noline", seg=14, rings=8), .004)
    def pose(s, f, yaw=0., nod=0., tilt=0., look=(0, 0), up=0., bob=0.):
        """up 0 .. 1: shrugs with both arms"""
        s.b.location = (0, 0, bob + .006 * up); s.h.rotation_euler = (nod, tilt, yaw); [setattr(g, "rotation_euler", (0, q * (.10 * math.sin(f * .3) + .2 * up), 0)) for q, g in s.ear]
        for q, o in zip((-1, 1), s.pu): o.location = (q * .022 + .007 * look[0], -.0555, .046 + .008 * look[1])
        for q, t in zip((-1, 1), s.arm): a = V((q * .040, -.020, .090 + bob)); c = V((q * lerp(.026, .105, up), lerp(-.060, -.045, up), lerp(.066, .120, up) + bob)); m = (a + c) / 2 + V((q * .020, 0, -.022)); t.set([(1 - u) ** 2 * a + 2 * u * (1 - u) * m + u * u * c for u in np.linspace(0, 1, 8)])
        s.tail.set([V((.10 * math.sin(u * 2.4) + .02 * math.sin(f * .12 + u * 5) * u, .035 + .11 * u, .018 + .10 * u * u + .015 * math.sin(f * .12 + u * 4) * u)) for u in np.linspace(0, 1, 22)])
# ================================================================ old London in the snow, price boards, coffin beds
def ldnpic(n, w, h, wall, sd=1, lit=.4, nw=2, gz=0.):
    """painted brick front with sash windows and snow on the sills; gz = height without windows (ground floor)"""
    def dr(d, S):
        W_, H_ = S; q = W_ / w; R_ = random.Random(sd); c = P._rgb(wall); I_ = "#241c48"; d.rectangle((0, 0, W_, H_), fill=wall)
        for j in range(int(h / .16) + 1):
            for i in range(int(w / .36) + 2):
                if R_.random() < .30: x = (i * .36 - (.18 if j % 2 else 0)) * q; k = R_.choice((.86, .92, 1.12)); d.rounded_rectangle((x + 3, j * .16 * q + 3, x + .36 * q - 3, (j + 1) * .16 * q - 3), 5, fill=tuple(min(255, int(v * k)) for v in c))
        fl = max(1, int((h - gz) / 1.05))
        for k in range(fl):
            for i in range(nw):
                cx = (i + .5) * W_ / nw; b = H_ - (gz + .22 + 1.05 * k) * q; t = b - .66 * q; a = .22 * q; g = R_.random() < lit; d.rounded_rectangle((cx - a - 14, t - 18, cx + a + 14, b + 8), 8, fill="#f0dcc0", outline=I_, width=6); d.rectangle((cx - a, t, cx + a, b), fill="#ffcf5a" if g else "#3a4aa0"); d.polygon([(cx - a, b - 20), (cx - a, t), (cx + a * .6, t)], fill="#ffe08a" if g else "#5468c0"); d.line((cx, t, cx, b), fill="#f0dcc0", width=9); d.line((cx - a, (t + b) / 2, cx + a, (t + b) / 2), fill="#f0dcc0", width=12); d.rectangle((cx - a, t, cx + a, b), outline=I_, width=6); d.rounded_rectangle((cx - a - 26, b - 4, cx + a + 26, b + 24), 12, fill="#f4f7ff", outline=I_, width=5)
    return tex("rb_ld" + n, (int(w * 200), int(h * 200)), dr)
def ldn(n, x, y, w, h, wall, sd=1, lit=.4, nw=2, dep=1.6, gz=0., par=None, rh=.75):
    """brick house with a snowy gable roof and chimneys; front to -y"""
    e = _em(n); e.location = (x, y, 0); e.parent = par; ib(n + "b", w, dep, h, (0, dep / 2, h / 2), mk("ldw" + wall[1:], wall), 0, .016, e); q = pic(n + "p", ldnpic(n, w, h, wall, sd, lit, nw, gz), w - .03, h - .03, (0, -.012, h / 2), e, toon_=True); ib(n + "c", w + .14, .20, .10, (0, -.03, h - .02), mk("ldc", "#d8c0b8"), .01, .010, e)
    o = prism(n + "r", [(-w / 2 - .12, h + .02), (w / 2 + .12, h + .02), (w / 2 + .12, h + .10), (0, h + rh), (-w / 2 - .12, h + .10)], -.10, dep, mk("lds", "#f4f7ff", shade=(.70, .76, 1.))); o.parent = e; _hull(o, .016, taper=0)
    for s in (-1, 1): ib(f"{n}h{s}", .30, .30, .62, (s * w * .30, dep * .5, h + rh * .55 + .20), mk("ldw" + wall[1:], wall), .01, .012, e); ib(f"{n}g{s}", .36, .36, .09, (s * w * .30, dep * .5, h + rh * .55 + .54), mk("lds", "#f4f7ff"), .03, .010, e)
    return e
def coins_(d, x, y, n, r, dx):
    for i in range(n): cx = x + (i - (n - 1) / 2) * dx; d.ellipse((cx - r, y - r, cx + r, y + r), fill="#e08a3e", outline="#2a1a30", width=max(5, int(r * .16))); d.ellipse((cx - r * .62, y - r * .62, cx + r * .62, y + r * .62), outline="#ffc27a", width=max(4, int(r * .13)))
def ico(d, kind, x, y, k):
    """little drawings: bench, rope, coffin; about 2k wide"""
    I_ = "#2a1a30"; w = max(6, int(k * .11))
    if kind == "bench": d.rounded_rectangle((x - k, y, x + k, y + k * .22), 6, fill="#c8742e", outline=I_, width=w // 2 + 2); [d.rectangle((x + s * k * .72 - k * .09, y + k * .20, x + s * k * .72 + k * .09, y + k * .78), fill="#a85a24", outline=I_, width=w // 2 + 1) for s in (-1, 1)]
    if kind == "rope":
        [d.line((x + s * k, y - k * .55, x + s * k, y + k * .80), fill=I_, width=int(w * 1.7)) for s in (-1, 1)]; P_ = [(x + k * u, y - k * .15 + k * .22 * (1 - u * u)) for u in np.linspace(-1, 1, 24)]; d.line(P_, fill=I_, width=int(w * 2.4), joint="curve"); d.line(P_, fill="#f0b850", width=int(w * 1.4), joint="curve"); [d.line((p[0] - w * .4, p[1] - w * .7, p[0] + w * .4, p[1] + w * .7), fill="#a8702e", width=max(3, w // 3)) for p in P_[1:-1:2]]
    if kind == "coffin": Q = [(-.98, -.22), (-.35, -.46), (1.0, -.20), (1.0, .20), (-.35, .46), (-.98, .22)]; d.polygon([(x + k * a, y + k * b + k * .1) for a, b in Q], fill="#8a5a3c"); d.line([(x + k * a, y + k * b + k * .1) for a, b in Q + Q[:2]], fill=I_, width=w, joint="curve"); d.rounded_rectangle((x - k * .86, y - k * .10, x - k * .42, y + k * .30), 8, fill="#fff6e0", outline=I_, width=w // 2 + 1)
def board_pic():
    def dr(d, S):
        W_, H_ = S; d.rectangle((0, 0, W_, H_), fill="#fff0cc"); [d.rectangle((0, i * H_ / 3 - 5, W_, i * H_ / 3 + 5), fill="#2a1a30") for i in (1, 2)]
        for i, (k, n) in enumerate((("bench", 1), ("rope", 2), ("coffin", 4))): y = (i + .5) * H_ / 3; ico(d, k, W_ * .27, y - 10, 135); coins_(d, W_ * .74, y, n, 62 if n < 3 else 42, 140 if n < 3 else 84)
    return tex("rb_board", (1000, 1100), dr)
def sign_pic(kind, n):
    def dr(d, S): W_, H_ = S; d.rectangle((0, 0, W_, H_), fill="#fff0cc"); ico(d, kind, W_ * .28, H_ * .47, 150); coins_(d, W_ * .74, H_ * .5, n, 72 if n < 3 else 48, 165 if n < 3 else 98)
    return tex(f"rb_sg_{kind}{n}", (1000, 440), dr)
def hangsign(name, kind, n, loc, w=.92, L=.35):
    """price sign on two short chains; root at the beam"""
    e = _em(name); e.location = loc; h = w * .44; A(e, box(name + "b", w + .10, .06, h + .10, (0, 0, -L - h / 2), WOODD, .015), .009); pic(name + "p", sign_pic(kind, n), w, h, (0, -.036, -L - h / 2), e, toon_=True); [ir(f"{name}c{s}", (s * w * .38, 0, .02), (s * w * .38, 0, -L + .0), .012, IRON, .005, e) for s in (-1, 1)]; return e
COF = [(.17, 0), (.345, 1.00), (.27, 1.54)]
class Coffin:
    """narrow wooden bed with the outline of a coffin, foot at the root, lying back; M = its frame. A sleeper lies in it under a patched blanket"""
    def __init__(s, name, x, y, who, col="#4fa0d8", tilt=62, z=.16):
        e = s.e = _em(name); e.location = (x, y, z); e.rotation_euler = (-D2(tilt), 0, 0); s.t = D2(tilt); wd = mk("rb_cof", "#7a4a3a", shade=(.56, .46, .70), gloss=.2); pts = [(-COF[0][0], 0), (COF[0][0], 0), (COF[1][0], COF[1][1]), (COF[2][0], COF[2][1]), (-COF[2][0], COF[2][1]), (-COF[1][0], COF[1][1])]
        o = prism(name + "bk", pts, .0, .05, wd); A(e, o, .012); cx, cz = 0, .85; inn = [(px * .86, .045 + pz * (1.45 / 1.54)) for px, pz in pts]; bm = bmesh.new(); y0, y1 = -.27, .02; F = lambda P_, yy: [bm.verts.new((a, yy, b)) for a, b in P_]; a, b, c, d_ = F(pts, y0), F(inn, y0), F(pts, y1), F(inn, y1)
        for i in range(6): j = (i + 1) % 6; bm.faces.new((a[i], a[j], b[j], b[i])); bm.faces.new((a[i], c[i], c[j], a[j])); bm.faces.new((b[i], b[j], d_[j], d_[i])); bm.faces.new((c[i], d_[i], d_[j], c[j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name + "rm", bm, wd, "noline", smooth=False); A(e, o, .011)
        q = T.ell(name + "pl", (.225, .105, .16), (0, -.07, 1.29), mk("rb_pil", "#fff8ec", shade=(.78, .74, .92)), c="noline", seg=28, rings=16); A(e, q, .008); G = []
        for i in range(19):
            zz = lerp(.075, .93, i / 18); hw = np.interp(zz, [0, 1.0], [.17, .345]) * .855; G.append([V((hw * u, -.240 - .15 * (1 - u * u) ** .5 * (1 - .3 * abs(i / 9 - 1) ** 3) - .010 * math.sin(i * 1.1 + u * 4), zz)) for u in np.linspace(-1, 1, 17)])
        s.bl = grid_obj(name + "bl", G, mk("rb_blk" + col[1:], col), ol=.009, two=.02); s.bl.parent = e; gx = [V((u * .855 * float(np.interp(.93, [0, 1.], [.17, .345])), -.247 - .15 * (1 - u * u) ** .5, .925)) for u in np.linspace(-.97, .97, 15)]; A(e, tubeobj(name + "hm", gx, .028, mk("rb_hem", "#fff0c8"), 0), .007)
        for i, (px, pz, cc) in enumerate(((-.08, .70, "#ffd23f"), (.10, .50, "#ff7a5a"), (-.06, .30, "#7fd08a"), (.13, .78, "#c07af0"))): hw = float(np.interp(pz, [0, 1.0], [.17, .345])) * .855; u = px / hw; K = .15 * (1 - .3 * abs((pz - .075) / .855 * 2 - 1) ** 3); sq = math.sqrt(1 - u * u); q = T.ell(f"{name}pt{i}", (.058, .024, .058), (0, 0, 0), mk("pat" + cc[1:], cc), c="noline", seg=24, rings=12); g = _em(f"{name}pg{i}"); g.parent = s.bl; g.location = (px, -.240 - K * sq, pz); g.rotation_euler = (0, 0, math.atan2(K * u / hw, sq)); A(g, q, .005)     # patches breathe with the blanket
        ib(name + "sp", .40, .08, .62, (0, .09, 1.30), WOODK, .01, .009, e); s.a = who
    def lie(s, f, ex, armL=None, armR=None, look=0, sit=0., **k):
        """sleeper in the coffin; arms in the bed's own frame"""
        a = s.a; s.e.rotation_euler = (-s.t, 0, 0); a.at(0, 0, 0, 0).pose(f, ex, armL=armL or (.15, -.32, .93), armR=armR or (-.15, -.32, .93), legs=((.06, .06, -.01), (-.06, .06, -.01)), look=look, **k); M_ = Matrix.Translation(s.e.location) @ Matrix.Rotation(-s.t, 4, "X"); r = a.ch.root; r.location = M_ @ V((0, -.215, .075)); r.rotation_euler = (-s.t, 0, 0)
_run2 = run2
def run2(anim, soft=(), cut=False):
    """FAST=1 with PREVIEW=1: plain colours, for checking movement quickly"""
    if os.environ.get("PREVIEW") and os.environ.get("FAST"):
        for o in bpy.data.objects:
            if o.type == "MESH" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith("tb_glow"): o.location.z -= 0; o.data.clear_geometry()
        sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "TEXTURE"; sh.show_backface_culling = True; sc.display.render_aa = "OFF"
    _run2(anim, soft, cut)
