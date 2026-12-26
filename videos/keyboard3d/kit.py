# Keyboard Short in the Blender look of the popcorn Short: letters, the giant keyboard, the typewriter, the cast. Import after setting BLIGHT.
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "popcorn3d")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_me = sys.modules.pop(__name__, None)          # barber3d has a kit.py too: let the shared engine find its own
from pc2 import *; from pc2 import _em, _hull, _cyl, _add, _tor
if _me: sys.modules[__name__] = _me
from beats import *
PO.P["vig"] = .05                             # hardly any dark lens corners: they turned white faces grey near the top
C.ARM_L = .25                                   # a little longer arms, so that hands really reach the keys
FNT = bpy.data.fonts.load(FONT); _G = {}
def glyph_mesh(ch):
    """one letter, 1 high (cap height), centred, lying in the xy plane, front to +z: real font outlines, so it can never be mirrored or wrong"""
    if ch in _G: return _G[ch]
    c = bpy.data.curves.new("g", "FONT"); c.body = ch; c.font = FNT; c.size = 1.0; c.align_x = "CENTER"; o = bpy.data.objects.new("gt", c); sc.collection.objects.link(o); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o); bpy.data.objects.remove(o); vs = [v.co.copy() for v in me.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); H = .705
    for v in me.vertices: v.co = V(((v.co.x - (x0 + x1) / 2) / H, v.co.y / H - .5, 0))
    me.materials.clear(); _G[ch] = me; return me
def glyph(name, ch, size, mat, par=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    me = glyph_mesh(ch).copy(); me.materials.append(mat); o = bpy.data.objects.new(name, me); T.link(o, "noline"); o.scale = (size,) * 3; o.location = loc; o.rotation_euler = rot; o.parent = par; o.visible_shadow = False; return o
UP = (math.pi / 2, 0, 0)                        # a letter standing upright, front to -y
INK2 = T.flat("kb_ink", "#2a2240", 1.0); REDT = T.flat("kb_red", "#e2332f", 1.0); WHTT = T.flat("kb_wht", "#fffaf0", 1.0)
CREAM = sf("cream", "#fff3da"); HIT = sf("hit", "#ffd021"); ACC = {"A": sf("ka", "#ff5a4a", gloss=.2), "B": sf("kb", "#4fd06a", gloss=.2), "C": sf("kc", "#4ab4ff", gloss=.2)}
def slab(name, prof, r, mat, n=6, c="noline", smooth=False):
    """rounded square block: prof = (half width x, half depth y, z) from bottom to top"""
    bm = bmesh.new(); R = []
    for hx, hy, z in prof:
        ring = []
        for q, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
            for i in range(n + 1): a = math.pi / 2 * (q + i / n); ring.append(bm.verts.new((sx * (hx - r) + r * math.cos(a), sy * (hy - r) + r * math.sin(a), z)))
        R.append(ring)
    m = len(R[0])
    for p, q in zip(R, R[1:]):
        for i in range(m): bm.faces.new((p[i], p[(i + 1) % m], q[(i + 1) % m], q[i]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c, smooth=smooth)
SIDE = sf("keyside", "#e9c9a0")
class Cap:
    """big square key cap: root at the middle of its foot, top at z = H, letter on top (up = +y)"""
    H = .12
    def __init__(s, name, ch, w=.092, wx=None):
        wx = wx or w; s.ch = ch; s.root = _em(name); s.mat = ACC.get(ch, CREAM); s.o = slab(name + "b", [(wx, w, 0), (wx, w, .035), (wx * .86, w * .86, s.H - .012), (wx * .80, w * .80, s.H)], .026, s.mat)
        A(s.root, s.o, .0075); s.g = glyph(name + "g", ch, .112, INK2, s.root, (0, 0, s.H + .0015)) if ch.strip() else None
    def lit(s, on): s.o.data.materials[0] = HIT if on else s.mat
def slots(lay, p): return {c: ((i - (len(r) - 1) / 2) * p + (0, -.02, -.06)[j] * p * 4 * (len(lay[0]) == 10), j) for j, r in enumerate(lay) for i, c in enumerate(r)}
class Keyboard:
    """the giant keyboard of the desk scene, tilted towards the camera. top(slot) = world point on a key's top; keys can fly: put(ch, p, up)"""
    P_, TH = .205, D2(33)
    def __init__(s, name="kb", y0=0., z0=.05):
        s.root = _em(name); s.root.location = (0, y0, z0); s.root.rotation_euler = (s.TH, 0, 0); s.k = {c: Cap(f"{name}{c}", c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}; s.sp = Cap(name + "sp", " ", .085, .62)
        for k in (*s.k.values(), s.sp): k.root.parent = s.root
        s.sp.root.location = (0, -.05, .10); s.y = (.60, .395, .19)
        A(s.root, slab(name + "t", [(1.10, .52, 0), (1.12, .54, .03), (1.12, .54, .075), (1.09, .51, .095)], .07, sf("tray", "#2f7fe0", gloss=.3)), .011).location = (0, .275, 0)
        A(s.root, slab(name + "i", [(1.055, .475, .05), (1.055, .475, .100)], .05, sf("trayi", "#1f4f9e")), .006).location = (0, .275, 0)
        A(s.root, box(name + "ft", 1.9, .10, .40, (0, .70, -.19), sf("trayd", "#1f4f9e")), .009); s.M = Matrix.Translation(V((0, y0, z0))) @ Matrix.Rotation(s.TH, 4, "X")
        for k in s.k.values(): k.root.parent = None
    def put(s, c, l, press=0., rz=0.): k = s.k[c]; k.root.location = s.M @ (l - V((0, 0, .055 * press))); k.root.rotation_euler = (s.TH, 0, rz)
    def loc(s, slot): return V((slot[0], s.y[slot[1]], .10))
    def top(s, l, press=0.): return s.M @ (l + V((0, 0, Cap.H - .055 * press)))
def disc_key(name, ch, r, par):
    e = _em(name); e.parent = par; k = lathe(name + "d", [(0, -.012), (r * .94, -.012), (r, -.004), (r, .006), (r * .92, .012), (0, .012)], GLD, "noline", 28); A(e, k, .0035)
    f = lathe(name + "f", [(0, .0135), (r * .80, .0135), (r * .84, .010)], ACC.get(ch, CREAM), "noline", 28); f.parent = e; f.visible_shadow = False; g = glyph(name + "g", ch, r * 1.02, INK2, e, (0, 0, .0150)); return e, f, g
class TW:
    """typewriter, root on the table, front to -y, about 1.14 wide and .85 high (+ paper). Slots are places on the key deck; every letter has its own metal arm with the same letter on its head.
    keys(layA, layB, u): layout, or on the way between two; press(c, k); arm(c, s) s = 0 rest .. 1 on the paper; typed(list of letters)"""
    KP, KR, R, TILT = .099, .043, .215, D2(48); C_ = V((0, .03, .735))
    def __init__(s, name="tw", col="#e2332f", dark="#a81f3a", lay=EARLY, paper=60):
        n = name; s.n = n; s.root = _em(n); s.b = _em(n + "_b"); s.b.parent = s.root; e = s.b; M1 = sf("tw" + col[1:], col, gloss=.4); M2 = sf("twd" + dark[1:], dark); BK = sf("twk", "#352a52"); cz = s.C_.z
        A(e, slab(n + "bs", [(.55, .42, 0), (.57, .44, .02), (.57, .44, .085), (.55, .42, .10)], .06, M1), .010).location = (0, -.045, 0)
        bm = bmesh.new(); pr = [(-.455, .095), (-.455, .115), (-.13, .30), (-.10, .30), (-.10, .095)]; Q = [[bm.verts.new((x, y, z)) for y, z in pr] for x in (-.53, .53)]
        for i in range(5): bm.faces.new((Q[0][i], Q[0][(i + 1) % 5], Q[1][(i + 1) % 5], Q[1][i]))
        bm.faces.new(Q[0]); bm.faces.new(Q[1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(n + "dk", bm, M2, "noline", smooth=False), .007)
        A(e, box(n + "bp", 1.02, .05, .70, (0, .17, .43), BK, .01), .006)
        for x in (-1, 1): A(e, slab(f"{n}ch{x}", [(.045, .185, 0), (.050, .19, .02), (.050, .19, .60), (.045, .15, .66)], .035, M1), .009).location = (x * .545, .10, .09); A(e, _cyl(f"{n}cb{x}", .030, .012, (x * .545, -.094, .60), GLD, UP), .004)
        A(e, box(n + "tb", 1.0, .07, .05, (0, .185, .775), M1, .012), .007)
        a0, a1 = D2(197), D2(343)                # the basket: a dark well, a gold comb and the arms
        def arc(nm, r, t, y, m, ol):
            pts = [V((r * math.cos(lerp(a0 - .06, a1 + .06, i / 40)), y, cz + r * math.sin(lerp(a0 - .06, a1 + .06, i / 40)))) for i in range(41)]; bm = bmesh.new(); R_ = []
            for i, p in enumerate(pts): d = (p - V((0, y, cz))).normalized(); R_.append([bm.verts.new(p + d * t * math.cos(math.tau * j / 8) + V((0, t * math.sin(math.tau * j / 8), 0))) for j in range(8)])
            for p, q in zip(R_, R_[1:]):
                for j in range(8): bm.faces.new((p[j], p[(j + 1) % 8], q[(j + 1) % 8], q[j]))
            bm.faces.new(R_[0]); bm.faces.new(R_[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(nm, bm, m, "noline"), ol)
        arc(n + "a1", s.R, .022, .055, GLD, .005); arc(n + "a2", s.R * 2 - .075, .012, .095, GLD, .004)
        s.a0, s.a1 = a0, a1; s.arms, s.ks, s.stem, s.f = {}, {}, {}, {}
        for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            q = _em(f"{n}ar{c}"); q.parent = e; j = _em(f"{n}aj{c}"); j.parent = q; A(j, rod(f"{n}ab{c}", V((0, 0, 0)), V((0, 0, s.R - .02)), .0065, STEEL2, c="noline"), .003); h = _em(f"{n}ah{c}"); h.parent = j; h.location = (0, 0, s.R)
            d = _cyl(f"{n}ad{c}", .0265, .016, (0, 0, 0), ACC.get(c, WHT), UP); A(h, d, .0035); glyph(f"{n}ag{c}", c, .031, INK2, h, (0, -.0095, 0), UP); s.arms[c] = (q, j, h)
            k, f, g = disc_key(f"{n}k{c}", c, s.KR, e); s.ks[c] = k; s.f[c] = f; st = rod(f"{n}ks{c}", V((0, 0, -.085)), V((0, 0, -.01)), .011, GLD, c="noline"); st.parent = k; s.stem[c] = st
        s.car = _em(n + "_c"); s.car.parent = e; pr_ = _cyl(n + "pl", .042, .98, (0, .115, cz + .075), BK, (0, math.pi / 2, 0)); A(s.car, pr_, .006)
        for x in (-1, 1): A(s.car, _cyl(f"{n}pk{x}", .058, .045, (x * .525, .115, cz + .075), GLD, (0, math.pi / 2, 0)), .005)
        s.PW, s.PH = .56, .52; s.pap = _em(n + "_p"); s.pap.parent = s.car; s.sheet = _em(n + "_sh"); s.sheet.parent = s.pap; A(s.sheet, box(n + "pp", s.PW, .010, s.PH, (0, 0, s.PH / 2), sf("paper", "#fff8e6")), .005)
        s.sl = {l: slots(l, s.KP) for l in (QWERTY, EARLY, MIX1, MIX2, NEW)}; s.lay(lay); s.tx = []; s.pool = {}; s.CW, s.LH, s.PC = .052, .062, 10; [s.arm(c, 0) for c in s.arms]; s.typed([], 0)
    def kpos(s, slot): return V((slot[0], (-.185, -.285, -.385)[slot[1]], (.315, .258, .201)[slot[1]]))
    def lay(s, a, b=None, u=0., hop=.0, ids=None):
        """keys and arms at layout a, or u (0..1, or a function of the letter) of the way to layout b"""
        for c, o in s.f.items(): o.data.materials[0] = ACC.get(c, CREAM)      # no key stays lit from an earlier frame: every frame looks the same, whichever was rendered before
        A_, B_ = s.sl[a], s.sl[b or a]; ang = lambda S: {c: i for i, c in enumerate(sorted(S, key=lambda c: (S[c][0], S[c][1])))}; ia, ib = ang(A_), ang(B_)
        for i, c in enumerate(sorted(A_)):
            w = u(c) if callable(u) else u; e = ss(w); m = (.5 + .5 * ((i * .618) % 1)) * math.sin(math.pi * w); mv = 1 if A_[c] != B_[c] else .45; k = s.ks[c]; g_ = i * 2.39996; r_ = math.sqrt((i + .5) / 26); k.location = s.kpos(A_[c]).lerp(s.kpos(B_[c]), e).lerp(V((.62 * r_ * math.cos(g_), -.42 - .10 * (i % 3), .40 + .36 * r_ * math.sin(g_) + hop * .35)), .92 * (hop > 0) * math.sin(math.pi * w) ** 1.3 * (1 if mv == 1 else .25)); k.rotation_euler = (s.TILT, 0, .5 * math.sin(math.tau * w) * (-1) ** i * (hop > 0)); s.stem[c].hide_render = False
            q, j, h = s.arms[c]; a_ = lerp(s.a0, s.a1, lerp(ia[c], ib[c], e) / 25); q.location = (s.R * math.cos(a_), .03, s.C_.z + s.R * math.sin(a_)); q.rotation_euler = (0, math.pi / 2 - a_, 0); h.rotation_euler = (0, a_ - math.pi / 2, 0); s.yk = {}
    def press(s, c, k): p = s.ks[c]; p.location = p.location + Matrix.Rotation(s.TILT, 3, "X") @ V((0, 0, -.034 * k)); s.f[c].data.materials[0] = HIT if k > .35 else ACC.get(c, CREAM)
    def arm(s, c, k, side=0.): s.arms[c][1].rotation_euler = (D2(9) + (math.pi - D2(9)) * k, side, 0)
    def ktop(s, c): return s.ks[c].matrix_world @ V((0, 0, .030))
    def typed(s, tx, f=0, feed=1.0):
        """tx = [(frame, letter)] already on the paper; the carriage moves on after every letter"""
        n = len(tx); c, r = (n % s.PC, n // s.PC); x = c; 
        if n and f - tx[-1][0] < 3 and c: x = c - 1 + ss((f - tx[-1][0]) / 3)
        s.car.location = (-(x - (s.PC - 1) / 2) * s.CW * .95, 0, 0); s.pap.location = (0, .052, s.C_.z - .045); s.pap.rotation_euler = (-.03, 0, 0); s.sheet.scale.z = (s.PH + s.LH * r) / s.PH
        for o in s.pool.values(): o.scale = (0, 0, 0)
        for i, (t, ch) in enumerate(tx):
            if (i, ch) not in s.pool: s.pool[i, ch] = glyph(f"{s.n}t{i}{ch}", ch, .042, INK2, s.pap, (0, 0, 0), UP)
            o = s.pool[i, ch]; o.scale = (.042,) * 3; o.location = ((i % s.PC - (s.PC - 1) / 2) * s.CW * .95, -.0065, .047 + (r - i // s.PC) * s.LH)
    def play(s, hits, f, dur=5):
        """keys and arms for a list of (frame, letter): the arm touches the paper on the frame"""
        for t, c in hits:
            d = f - t
            if -4 < d < dur: s.arm(c, ss((d + 4) / 4) if d <= 0 else 1 - ss(d / dur)); s.press(c, ss((d + 3) / 3) if d <= 0 else 1 - ss(d / 4))
def hits_done(hits, f): return [(t, c) for t, c in hits if t <= f]
def finger(tw, hits, f, rest, up=.07, side=None):
    """hand point: goes from key to key and touches each on its frame"""
    P_ = [(t, tw.ktop(c)) for t, c in hits]
    if not P_: return rest
    i = max([j for j, (t, p) in enumerate(P_) if t <= f], default=-1)
    if i < 0: t, p = P_[0]; u = max(0, min(1, (f - t + 9) / 9)); q = rest.lerp(p, ss(u)); q.z += up * math.sin(math.pi * u); return q
    t, p = P_[i]
    if i + 1 < len(P_): t2, p2 = P_[i + 1]; u = max(0, min(1, (f - t - 1) / max(1, t2 - t - 1))); q = p.lerp(p2, ss(u)); q.z += up * math.sin(math.pi * u) * min(1, (t2 - t) / 6); return q
    u = max(0, min(1, (f - t - 3) / 9)); q = p.lerp(rest, ss(u)); q.z += up * math.sin(math.pi * u); return q
def two(hits):
    """share the hits between two hands"""
    return hits[0::2], hits[1::2]
class Page:
    """a book page that sweeps across the picture from right to left: the scene behind it changes while it covers everything. u 0 off (right) .. .5 covers all .. 1 off (left)"""
    def __init__(s):
        s.nx, s.nz = 24, 4; bm = bmesh.new(); G_ = [[bm.verts.new((i, 0, j)) for i in range(s.nx + 1)] for j in range(s.nz + 1)]
        for j in range(s.nz):
            for i in range(s.nx): bm.faces.new((G_[j][i], G_[j][i + 1], G_[j + 1][i + 1], G_[j + 1][i]))
        s.o = T.mesh_obj("page", bm, T.flat("pg", "#fff4d8", 1.0), "noline"); s.o.data.materials.append(T.flat("pg2", "#e6cfa6", 1.0)); s.o.data.materials.append(T.flat("pg3", "#2a2240", 1.0))
        for p in s.o.data.polygons: i = p.index % s.nx; p.material_index = 2 if i in (0, s.nx - 1) else 1 if i in (1, s.nx - 2) else 0
        s.o.visible_shadow = False; s.ln = [T.mesh_obj(f"pl{i}", T.bm_box(1, 1, .001), T.flat("pgl", "#d9bd90", 1.0), "noline") for i in range(9)]; [setattr(o, "visible_shadow", False) for o in s.ln]
    def set(s, u):
        on = 0 < u < 1; s.o.hide_render = not on; [setattr(o, "hide_render", not on) for o in s.ln]
        if not on: return
        d = 1.0; k = 12 / cam.data.lens * d * 1.25 * 1920 / 1920; hh = k * 1.35; hw = hh * .5625 * 1.55; cx = lerp(2.1, -2.1, u) * hw * 1.0; M = cam.matrix_world; co = []
        X = [0, .012, .05] + [.05 + .90 * i / (s.nx - 4) for i in range(1, s.nx - 3)] + [.988, 1.0]; X = X[:s.nx + 1]
        for j in range(s.nz + 1):
            for x in X: z = (j / s.nz * 2 - 1) * hh; co += [*(cx + (x * 2 - 1) * hw + .10 * hw * (z / hh) * (1 - 2 * abs(u - .5)) * (1 if u < .5 else -1), z, -d + .02 * math.sin(math.pi * x))]
        s.o.matrix_world = M; s.o.data.vertices.foreach_set("co", co); s.o.data.update()
        for i, o in enumerate(s.ln): w = hw * (1.25 if i % 4 != 3 else .8); o.matrix_world = M @ Matrix.Translation((cx - hw * .62 + w / 2, hh * (.66 - .155 * i), -d + .028)) @ Matrix.Diagonal((w, .030 * hh, 1, 1))
def bench(name, w, d, h, x=0, y=0, col="#b0673a", col2="#8a4a2c"):
    """solid work table, world lines"""
    m, m2 = sf("bn" + col[1:], col), sf("bn" + col2[1:], col2); box(name + "t", w, d, .07, (x, y, h - .035), m, .015, c=W); box(name + "a", w - .10, d - .10, .11, (x, y, h - .125), m2, .008, c=W)
    for sx in (-1, 1):
        for sy in (-1, 1): box(f"{name}l{sx}{sy}", .085, .085, h - .10, (x + sx * (w / 2 - .09), y + sy * (d / 2 - .09), (h - .10) / 2), m2, .01, c=W)
    box(name + "s", w - .2, .05, .06, (x, y - d / 2 + .10, .14), m2, .008, c=W)
def books(name, x, y, z, n, seed=1, h=.24, c=W, d=.16, k=1.0):
    r = random.Random(seed); cs = ("#e2466a", "#2f7fe0", "#ffc23a", "#2fa39a", "#8e5bd0", "#ff8a2b", "#4fb05a")
    for i in range(n): w = r.uniform(.035, .06) * k; q = h * r.uniform(.78, 1.0); box(f"{name}{i}", w, d, q, (x + w / 2, y, z + q / 2), sf("bk" + cs[(i * 3 + seed) % 7][1:], cs[(i * 3 + seed) % 7]), .006, c=c); x += w + .004 * k
    return x
def shelf(name, x0, x1, y, z, c=W, d=.22): box(name, x1 - x0, d, .045, ((x0 + x1) / 2, y - d / 2, z), sf("shelf", "#a45f34"), .008, c=c); [box(f"{name}b{s}", .04, d * .7, .12, (s, y - d * .4, z - .08), sf("shelf2", "#7d4326"), .008, c=c) for s in (x0 + .12, x1 - .12)]
def gear(name, r, n, mat, par=None, t=.05):
    """flat cog standing upright, front to -y; turn it with rotation_euler.y"""
    e = _em(name); e.parent = par; bm = bmesh.new(); pts = []
    for i in range(n):
        for a, q in ((-.30, .84), (-.20, 1.), (.20, 1.), (.30, .84)): b = math.tau * (i + a) / n; pts.append((r * q * math.cos(b), r * q * math.sin(b)))
    A_ = [[bm.verts.new((x, y, z)) for x, z in pts] for y in (-t / 2, t / 2)]; m = len(pts)
    for i in range(m): bm.faces.new((A_[0][i], A_[0][(i + 1) % m], A_[1][(i + 1) % m], A_[1][i]))
    bm.faces.new(A_[0]); bm.faces.new(A_[1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(name + "m", bm, mat, "noline", smooth=False), .008); A(e, _cyl(name + "h", r * .28, t * 1.5, (0, 0, 0), IRONP, UP), .005); return e
def bake(name, root, skip=()):
    """everything under root as one mesh (cheap copy of a prop that no longer moves inside)"""
    bpy.context.view_layer.update(); inv = root.matrix_world.inverted(); bm = bmesh.new(); mats = []
    for o in root.children_recursive:
        if o.type != "MESH" or o.hide_render or o in skip or o.matrix_world.to_scale().length < 1e-6: continue
        n0 = len(bm.faces); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); M = inv @ o.matrix_world; vs = set()
        ix = []
        for m in o.data.materials: ix.append(mats.index(m) if m in mats else (mats.append(m) or len(mats) - 1))
        for fc in bm.faces[n0:]: fc.material_index = ix[min(fc.material_index, len(ix) - 1)]; vs.update(fc.verts)
        for v in vs: v.co = M @ v.co
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in mats]; o = bpy.data.objects.new(name, me); T.link(o, "noline"); return o
def drop_tree(root):
    for o in [*root.children_recursive, root]: bpy.data.objects.remove(o)
class Ray:
    """short yellow strokes that burst out of a point (a hit)"""
    def __init__(s, name, n=9, col="#ffe04a"): s.o = [rod(f"{name}{i}", V((0, 0, 0)), V((0, 0, 1)), 1, T.flat("ray" + col[1:], col, 1.0), c="noline") for i in range(n)]
    def set(s, f, t0, c, r=.3, life=9, a0=0., a1=360., th=.012):
        u = (f - t0) / life
        for i, o in enumerate(s.o):
            if not 0 < u < 1: o.scale = (0, 0, 0); continue
            a = D2(lerp(a0, a1, i / len(s.o))); d = V((math.cos(a), 0, math.sin(a))); p, q = c + d * r * (.45 + .6 * eo(u, 3)), c + d * r * (.45 + .6 * eo(min(1, u * 1.0 + .22), 3) + .22 * (1 - u)); T.stick(o, p, q, th * (1 - u) ** .5)
# ---------------- cast (same clothes in every scene)
def hero(name="hr", seed=3): return Act(Char(name, shirt="#ff7a2b", hair="#4a2a22"), seed)
def inventor(name="iv", seed=6): a = Act(Char(name, shirt="#2f9d72", hair="#8a5230", moustache=True), seed); tie(a.ch, "#ffc23a", bow=True); apron(a.ch, "#f3dfb6"); return a
def visor_cap(ch):
    """flat cap, pushed back so that the eyes stay free"""
    n0 = set(ch.head.children); peak_cap(ch, "#2b3a78", "#ffc23a", "#1f2a55", brass=False); e = _em(ch.name + "_ce"); e.parent = ch.head; e.location = (0, .035, .055); e.rotation_euler = (-.17, 0, 0)
    for o in set(ch.head.children) - n0 - {e}: o.parent = e
def oper1(name="o1", seed=4): a = Act(Char(name, shirt="#3f8fe0", hair="#c8552a", hair_style="none"), seed); visor_cap(a.ch); return a
def oper2(name="o2", seed=9): a = Act(Char(name, shirt="#e2466a", hair="#2b2430", hair_style="none", moustache=True), seed); visor_cap(a.ch); return a
def stars(n, col="#ffe04a"): S_ = [star(f"st{i}", col) for i in range(n)]; [_hull(o, .10, taper=0.) for o in S_]; return S_
def pill(name, dash, k=1.0):
    """a dot or a dash of the telegraph code"""
    e = _em(name); m = sf("morse", "#ffd021", gloss=.3); L = .055 if dash else .0; o = loft(name + "m", [(0, -L - .032 * math.cos(a), .032 * math.sin(a), .032 * math.sin(a)) for a in [math.pi / 2 * i / 5 for i in range(1, 6)]] + [(0, L + .032 * math.sin(a), .032 * math.cos(a), .032 * math.cos(a)) for a in [math.pi / 2 * i / 5 for i in range(0, 5)]], m, seg=16); o.rotation_euler = (0, math.pi / 2, 0); A(e, o, .009); e.scale = (k,) * 3; return e
def shade(name, r=1.0): o = T.cyl(name, 1, .006, (0, 0, 0), T.flat("kb_shd", "#2a1838", 1.0, .40), c="noline", seg=36); o.visible_shadow = False; return o
def shade_mat():
    """violet see-through shadow: letters stay readable under it"""
    m = bpy.data.materials.get("kshade")
    if m: return m
    m = bpy.data.materials.new("kshade"); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); o = n.new("ShaderNodeOutputMaterial"); e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (.045, .015, .13, 1); t = n.new("ShaderNodeBsdfTransparent"); x = n.new("ShaderNodeMixShader"); x.inputs[0].default_value = .60
    k = m.node_tree.links; k.new(t.outputs[0], x.inputs[1]); k.new(e.outputs[0], x.inputs[2]); k.new(x.outputs[0], o.inputs[0]); m.surface_render_method = "BLENDED"; return m
def shadow(name, rx, ry, loc=(0, 0, 0)):
    """flat ground shadow (one see-through ellipse, no outline, casts nothing itself)"""
    import bmesh
    b = bmesh.new(); b.faces.new([b.verts.new((rx * math.cos(math.tau * i / 40), ry * math.sin(math.tau * i / 40), 0)) for i in range(40)]); o = T.mesh_obj(name, b, shade_mat(), "noline"); o.location = loc; o.visible_shadow = False; return o
