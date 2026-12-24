# "Why is a baker's dozen thirteen?" - the punishment: tied to a sled, the tiny loaf round the neck, dragged through town by a bored fat donkey; again -> the pillory.
import os, sys; os.environ["BLIGHT"] = "drag"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "barber3d"))
import look
look.PRESETS["drag"] = dict(top="#1f6fdc", mid="#66aaf0", hor="#ffeccb", gnd="#b8a698", sun=(0.22, 0.66, -0.84), col="#fff0d2", tint=(1.04, 1.0, 0.93), k=1.0)
from common import *
from common import _em, _hull, _add, _cyl, _tor
from cast3d import puffs, star, blob, cloud
from sets import half_timber, barrel, cart, COBBLE, TIMBER
import sets as SETS
OAK_ = SETS.OAK

# ================================================================ timing: the only numbers to change when the voice moves
F0, F1 = 345, 625          # on screen 349-621
TIE = 357                  # the rope is yanked tight ("tie" 359)
HANG = 401; NECK = 444     # the string over his cap comes down ("hang" 402), the loaf drops on his chest ("neck" 446)
CUT2 = 465; DRAG = 472     # beside the sled ("and" 467); the donkey pulls ("drag" 474)
TOWN = 527                 # the camera draws back and shows everybody ("in front of the whole town" 514-546)
CUT3 = 559; AGAIN = 571    # another tiny loaf ("again" 572)
CUT4 = 584                 # the pillory, board still open ("and you went" 587)
SLAM = 596                 # the board comes down ("went" 597)
PIGEON = 604; SPLAT = 610  # the pigeon sits down on his cap ("in the" 602-607), raw egg on the board ("pillory" 611)
BUMPS = [487, 505, 522, 541]          # frames in which the sled runs over a raised stone

# ================================================================ helpers
def key(f, ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def grip(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > .02: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def tree_of(r): r = r.ch.root if isinstance(r, Act) else r; return [r, *r.children_recursive]
def show(on, *os_):
    for r in os_:
        for o in tree_of(r): o.hide_render = not on
def sm(n, c, **k): k = {**dict(shade=(.56, .50, .74), lo=0., hi=1.25), **k}; return soft("dg_" + n + c[1:], c, **k)
def par(root, *os_, ol=0):
    for o in os_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    return root
def rhull(o, k): h = _hull(o, k, taper=0.0); z = max(abs(v.co.z) for v in h.data.vertices); h.scale.z = .5 / z
def melt(name, balls, mat, vox=.03, it=6):
    """balls of clay melted into one skin"""
    bm = bmesh.new()
    for c, r, rot in balls:
        q = T.bm_sphere(1, 20, 12); q.transform(Matrix.Translation(V(c)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*r, 1))); me = bpy.data.meshes.new("_t"); q.to_mesh(me); q.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj(name, bm, mat, "noline"); a = o.modifiers.new("v", "REMESH"); a.mode = "VOXEL"; a.voxel_size = vox; a.use_smooth_shade = True; b = o.modifiers.new("s", "SMOOTH"); b.iterations = it; b.factor = .5; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    if not me.materials: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return o
def prism(name, pts, y0, y1, mat, c=W):
    bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in pts]; b = [bm.verts.new((x, y1, z)) for x, z in pts]; bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((a[i], b[i], b[j], a[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c, smooth=False)
TOR_ = C.TOR_RZ
ROPEM = sm("rope", "#e8c07a", shade=(.66, .52, .48))
SOFT = set()
class Rope:
    """rope through any points, reshaped every frame: set(points, radius)"""
    def __init__(s, name, n=24, mat=ROPEM, m=8, ol=.005):
        s.n, s.m, s.ol, s.o = n, m, ol, []
        for k in range(2):
            bm = bmesh.new(); G = [[bm.verts.new((i, j, 0)) for j in range(m)] for i in range(n + 1)]
            for i in range(n):
                for j in range(m): q = (G[i][j], G[i][(j + 1) % m], G[i + 1][(j + 1) % m], G[i + 1][j]); bm.faces.new(q if k else q[::-1])
            o = T.mesh_obj(f"{name}{k}", bm, C._ink_hull_mat() if k else mat, "noline"); o.visible_shadow = not k; s.o.append(o); SOFT.add(o)
    def set(s, pts, r=.011):
        P_ = [V(p) for p in pts]; cl = [0]
        for a, b in zip(P_, P_[1:]): cl.append(cl[-1] + (b - a).length)
        Q = []; j = 0
        for i in range(s.n + 1):
            d = cl[-1] * i / s.n
            while j < len(P_) - 2 and cl[j + 1] < d: j += 1
            Q.append(P_[j].lerp(P_[j + 1], max(0, min(1, (d - cl[j]) / max(1e-6, cl[j + 1] - cl[j])))))
        a = None; fr = []
        for i in range(s.n + 1):
            t = (Q[min(s.n, i + 1)] - Q[max(0, i - 1)]); t = t.normalized() if t.length > 1e-7 else V((0, 0, 1))
            a = (a if a else V((.31, .22, .92))) ; a = a - t * a.dot(t); a = a.normalized() if a.length > 1e-4 else t.orthogonal().normalized(); fr.append((a, a.cross(t)))
        for k, o in enumerate(s.o):
            co = []
            for p, (a, b) in zip(Q, fr):
                for j in range(s.m): g = math.tau * j / s.m; co += (p + (a * math.cos(g) + b * math.sin(g)) * (r + s.ol * k))[:]
            o.data.vertices.foreach_set("co", co); o.data.update()
def sag(a, b, s, n=10): return [V(a).lerp(V(b), i / n) - V((0, 0, s * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]
def bake(before, M_):
    """move everything built since `before` by M_ into world space, return it"""
    bpy.context.view_layer.update(); new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.parent: continue
        if o.children or o.type != "MESH": o.matrix_world = M_ @ o.matrix_world
        else: o.data.transform(M_ @ o.matrix_world); o.matrix_world = Matrix.Identity(4)
    return new
def place(x, y, deg): return Matrix.Translation(V((x, y, 0))) @ Matrix.Rotation(D2(deg), 4, "Z")

# ================================================================ the town
SETS.PLASC[:] = ["#ffdf9a", "#f2a65a", "#a9d8c8", "#f7b8a0", "#9cc4e8", "#fff0cf", "#e88a6a", "#c9dd8a"]
SETS.SHING[:] = [T.toon(f"dgsh{i}", "#ffffff", tex=P.tiles(f"dgsh{i}", c, s_, 6, bond=.5, seed=140 + i)) for i, (c, s_) in enumerate((("#d0593c", "#6a2a22"), ("#b8473c", "#5a2220"), ("#c97a45", "#6e3a24")))]
CLOTHS = ["#e2453c", "#ffc23a", "#2f8fbf", "#fff0cf", "#3fa066", "#8a4fa8"]
GOLDP = tc("#ffc22e"); STONEW = T.toon("dg_stone", "#ffffff", tex=P.tiles("dg_stone", "#dcc7a4", "#94806c", 5, bond=.5, seed=31))
def hangsign(n, x, z, kind):
    """wooden board with a painted shape on an iron arm, sticking out of a front (local front = -y)"""
    rod(n + "a", (x, 0, z + .42), (x, -.95, z + .42), .022, M["dark"]); [rod(f"{n}b{q}", (x, -.36 - q * .44, z + .42), (x, -.36 - q * .44, z + .26), .010, M["dark"], c="noline") for q in (0, 1)]
    T.box(n + "c", (.06, .66, .56), (x, -.58, z), TIMBER); col = CLOTHS[kind % 6]; 
    for s_ in (-1, 1):
        T.cyl(f"{n}d{s_}", .23, .02, (x + s_ * .035, -.58, z), tc(col), seg=28, rot=(0, math.pi / 2, 0))
        if kind % 3 == 0: o = torus(f"{n}e{s_}", .10, .030, (x + s_ * .055, -.58, z), (0, math.pi / 2, 0), GOLDP, c="noline", seg=24)
        elif kind % 3 == 1: T.cyl(f"{n}e{s_}", .085, .02, (x + s_ * .055, -.58, z - .02), GOLDP, c="noline", seg=20, rot=(0, math.pi / 2, 0)); T.box(f"{n}f{s_}", (.02, .07, .16), (x + s_ * .055, -.58, z + .07), GOLDP, c="noline")
        else: T.ell(f"{n}e{s_}", (.012, .13, .065), (x + s_ * .055, -.56, z), GOLDP, c="noline", seg=20); T.cyl(f"{n}f{s_}", .075, .02, (x + s_ * .055, -.70, z), GOLDP, c="noline", seg=3, rot=(0, math.pi / 2, 0))
def flowers(n, x, z, w=.8, y=-.30, seed=1):
    T.box(n + "b", (w, .22, .18), (x, y, z), TIMBER); r = random.Random(seed)
    for i in range(int(w / .11)): T.ell(f"{n}l{i}", (.08, .09, .07), (x - w / 2 + .06 + .11 * i, y + r.uniform(-.03, .03), z + .12), LEAF[i % 3], c="noline", seg=10, rings=7); T.ell(f"{n}f{i}", (.05, .05, .05), (x - w / 2 + .06 + .11 * i, y - .05 + r.uniform(-.03, .03), z + .19 + r.uniform(0, .04)), tc(("#ff4a5a", "#ffd23f", "#ff8ac0", "#ffffff")[(i + seed) % 4]), c="noline", seg=10, rings=7)
def market(n, x, y, awn, goods, w=1.7):
    """market table under a striped awning, local front = -y"""
    T.box(n + "t", (w, .75, .08), (x, y, .78), TIMBER); T.box(n + "c", (w - .04, .70, .48), (x, y, .50), tc(CLOTHS[goods % 6]))
    for sx in (-1, 1): T.box(f"{n}p{sx}", (.08, .08, 2.15), (x + sx * w * .47, y + .32, 1.07), TIMBER); T.box(f"{n}q{sx}", (.08, .08, 1.80), (x + sx * w * .47, y - .32, .90), TIMBER)
    a = T.box(n + "a", (w + .3, 1.15, .05), (x, y - .05, 2.02), AWN[awn % 3], rot=(D2(17), 0, 0)); uvplane(a)
    r = random.Random(goods + 3)
    for i in range(3):
        bx = x - w * .32 + w * .32 * i; T.cyl(f"{n}k{i}", .20, .14, (bx, y - .10, .89), sm("bask", "#c98f4a"), seg=18, r2=.24); col = (("#e2333f", "#7fbf3a", "#ffb02e"), ("#ffd75a", "#ffe9a8", "#f0a040"), ("#8fd04a", "#c45ab0", "#ff8a2b"))[goods % 3][i]
        for q in range(8): t = q * 2.4; rr = .055 * math.sqrt(q); T.ell(f"{n}g{i}{q}", (.075,) * 3, (bx + rr * 1.1 * math.cos(t), y - .10 + rr * math.sin(t), 1.0 + .05 * (q < 3)), tc(col), c="noline", seg=12, rings=8)
def balcony(n, x, z):
    """little balcony, somebody can stand behind its rail; floor at z"""
    T.box(n + "f", (1.15, .62, .08), (x, -.36, z), TIMBER); [T.box(f"{n}r{q}", (1.15, .06, .07), (x, -.64, z + q), TIMBER) for q in (.50, .12)]; T.box(n + "p", (1.08, .03, .34), (x, -.64, z + .30), tc("#d0593c"))
    for sx in (-1, 1): T.box(f"{n}s{sx}", (.06, .60, .07), (x + sx * .55, -.36, z + .50), TIMBER); T.box(f"{n}t{sx}", (.07, .07, .50), (x + sx * .55, -.64, z + .26), TIMBER); rod(f"{n}u{sx}", (x + sx * .45, -.05, z - .45), (x + sx * .45, -.58, z - .03), .035, TIMBER)
    for i in range(3): T.ell(f"{n}e{i}", (.15, .10, .10), (x - .36 + .36 * i, -.72, z + .36), LEAF[i % 3], seg=12, rings=8); [T.ell(f"{n}w{i}{q}", (.042,) * 3, (x - .44 + .36 * i + .08 * q, -.80, z + .40 + .03 * (q % 2)), tc(("#ff4a5a", "#ffd23f", "#ffffff")[i]), c="noline", seg=10, rings=7) for q in range(3)]
def bunting(n, a, b, s, k=13):
    P_ = sag(a, b, s, k); d = (V(b) - V(a)); d.z = 0; d.normalize()
    for i, (p, q) in enumerate(zip(P_, P_[1:])):
        rod(f"{n}r{i}", p, q, .010, tc("#fff0cf"), c="noline"); m = p.lerp(q, .5); h = d * .115; bm = bmesh.new(); v = [bm.verts.new(m - h), bm.verts.new(m + h), bm.verts.new(m - V((0, 0, .30)))]; bm.faces.new(v); o = T.mesh_obj(f"{n}f{i}", bm, tc(CLOTHS[i % 4]), W, smooth=False); s_ = o.modifiers.new("t", "SOLIDIFY"); s_.thickness = .012
def tower(x, y, s_=1.0, col="#f0d7a4"):
    b = T.box("twa", (3.4 * s_, 3.4 * s_, 11 * s_), (x, y, 5.5 * s_), STONEW); T.uv_box(b, 2.4); T.box("twb", (3.8 * s_, 3.8 * s_, .35 * s_), (x, y, 11 * s_), tc("#c9a878")); T.box("twc", (3.7 * s_, 3.7 * s_, .25 * s_), (x, y, 7.2 * s_), tc("#c9a878")); T.cyl("twd", 2.75 * s_, 6.5 * s_, (x, y, 14.4 * s_), SETS.SHING[1], seg=4, r2=.05, rot=(0, 0, D2(45)))
    for q in (-1, 1): prism(f"twe{q}", [(x + (q * .8 + a) * s_, z * s_) for a, z in ((-.35, 7.9), (.35, 7.9), (.35, 9.6), (.0, 10.3), (-.35, 9.6))], y - 1.76 * s_, y - 1.70 * s_, T.flat("dg_dk", "#4a3a5a"))
    rod("twf", (x, y, 17.5 * s_), (x, y, 19 * s_), .06 * s_, GOLDP); T.ell("twg", (.16 * s_,) * 3, (x, y, 19 * s_), GOLDP, seg=12, rings=8)

def CX(y): return .055 * max(0, y - 3.0) ** 2                              # middle of the street: straight, then it winds off to the right
def TAN(y): return math.degrees(math.atan(.11 * max(0, y - 3.0)))
def street():
    g = T.box("dgroad", (46, 60, .1), (4, 14, -.05), COBBLE); T.uv_box(g, 1.35)
    hs = [(-1, .4, 3.4, 5.0, 1), (-1, 3.8, 3.2, 5.8, 3), (-1, 7.2, 3.4, 5.1, 6), (-1, 10.8, 3.4, 6.0, 0), (1, -.6, 3.2, 5.6, 4), (1, 2.6, 3.0, 4.9, 0), (1, 5.4, 2.8, 5.6, 2)]
    for i, (sd, y, w, h, k) in enumerate(hs):
        b4 = set(bpy.data.objects); half_timber(-w / 2, w / 2, h, k + 8 * (sd > 0), side=1, y=0); z = 2.7
        flowers(f"fb{i}", -w * .17, 1.02 if True else 0, w * .30, -.20, i); hangsign(f"hs{i}", w * .36, 2.95 if sd > 0 else 3.05, i)
        if (sd, i) in ((1, 5), (-1, 1), (1, 6)): balcony(f"bc{i}", -.1 if sd > 0 else .1, 2.92)
        t = TAN(y); bake(b4, place(CX(y) + sd * 2.75 / math.cos(D2(t)), y, -sd * 90 - t))
    for i, (x, y, w, h, k, r) in enumerate(((.9, 15.2, 3.6, 5.6, 5, -14), (4.6, 14.4, 3.6, 4.9, 2, -20), (-3.0, 15.8, 3.8, 6.2, 7, -8), (8.3, 12.8, 3.8, 5.4, 4, -28))):
        b4 = set(bpy.data.objects); half_timber(-w / 2, w / 2, h, k + 20, side=1, y=0); flowers(f"fc{i}", -w * .17, 1.02, w * .3, -.20, i + 9); bake(b4, place(x, y, r))
    tower(4.0, 25, 1.0)
    for i, (sd, y, a, g_) in enumerate(((1, 1.05, 0, 0), (-1, 6.0, 1, 1), (1, 7.6, 2, 2))):
        b4 = set(bpy.data.objects); market(f"mk{i}", 0, 0, a, g_); t = TAN(y); bake(b4, place(CX(y) + sd * 2.18, y, -sd * 90 - t))
    for i, (x, y, s_) in enumerate(((2.25, -.45, .9), (2.35, -.95, .75), (-2.25, 2.2, .9), (-2.3, 2.75, .7), (2.35, 4.2, .85), (3.3, 9.6, .9))): barrel(f"dgb{i}", x, y, s_=s_)
    for i, (x, y) in enumerate(((-2.2, 4.4), (2.3, 3.1))): o = T.box(f"hay{i}", (.55, .75, .48), (x, y, .24), T.toon("dghay", "#ffffff", tex=P.leaves("dghay", "#f0c04a", seed=77)))
    for i, (y, z) in enumerate(((3.0, 4.75), (6.4, 5.0), (9.6, 5.3))): bunting(f"bu{i}", (CX(y) - 2.5, y, z), (CX(y) + 2.5, y + .3, z - .1), .55)
    for i, a in enumerate(((-9, 90, 30, 5), (12, 100, 40, 6), (34, 95, 28, 6), (-2, 105, 52, 6))): cloud(f"dgc{i}", *a, 90 + i)
    for i in range(46):                                                       # loose stones and straw between the cobbles
        r = random.Random(i + 5); y = r.uniform(-3.2, 9); x = CX(y) + r.choice((-1, 1)) * r.uniform(.95, 2.2) if i % 3 else CX(y) + r.uniform(-.8, .8); s_ = r.uniform(.05, .10); T.ell(f"st{i}", (s_, s_ * .8, .018), (x, y, .0), tc(("#cdbda6", "#9c8d88", "#b8a690")[i % 3]), c="noline", seg=12, rings=6)
ZP = .60                   # height of the wooden stand behind the pillory, so that faces show above the boards
def platform():
    m = MB(); [m.box((.30, 1.5, .06), (-2.2 + .32 * i, 2.35, ZP - .03)) for i in range(15)]; m.obj("plf", OAK_, W, 1.0); m = MB(); [m.box((4.8, .08, .16), (.04, q, ZP - .14)) for q in (1.62, 3.08)]; [m.box((.12, .12, ZP - .06), (x, 1.66, (ZP - .06) / 2)) for x in (-1.9, -.65, .65, 1.9)]; m.obj("plg", TIMBER, W, .8)
def square():
    g = T.box("sqroad", (46, 40, .1), (0, 10, -.05), COBBLE); T.uv_box(g, 1.35)
    for i, (x, y, w, h, k, r) in enumerate(((-4.9, 6.4, 3.4, 5.4, 3, 22), (-1.75, 7.6, 3.0, 5.0, 0, 6), (1.35, 7.7, 3.2, 5.9, 4, -3), (4.6, 6.7, 3.4, 5.1, 6, -20))):
        b4 = set(bpy.data.objects); half_timber(-w / 2, w / 2, h, k + 30, side=1, y=0); flowers(f"fd{i}", -w * .17, 1.02, w * .3, -.20, i + 3); hangsign(f"ht{i}", w * .38, 3.0, i + 1); bake(b4, place(x, y, r))
    tower(-2.3, 17, 1.0)
    for i, (x, y, a, g_, r) in enumerate(((-2.35, 4.9, 1, 1, 14), (2.5, 4.8, 0, 2, -14))): b4 = set(bpy.data.objects); market(f"ms{i}", 0, 0, a, g_); bake(b4, place(x, y, r))
    for i, (x, y, s_) in enumerate(((-1.15, 5.5, .9), (1.35, 5.6, .85), (1.35, 5.0, .7))): barrel(f"sqb{i}", x, y, s_=s_)
    bunting("bs0", (-4.6, 4.6, 4.2), (.2, 5.6, 4.9), .55, 14); bunting("bs1", (.2, 5.6, 4.9), (4.6, 4.6, 4.2), .55, 14)
    for i, a in enumerate(((-26, 90, 32, 6), (6, 100, 44, 6), (30, 95, 30, 6))): cloud(f"sqc{i}", *a, 60 + i)

# ================================================================ animals: all head to +x, feet on z = 0
class Donkey:
    """fat, grey, bored"""
    def __init__(s, n="dk", col="#b9b2ae"):
        B_, D_, MZ, IN = sm("dk", col), sm("dkm", "#54464e"), sm("dkz", "#fff1dc"), sm("dki", "#f0b0a0"); s.r = _em(n); s.n = n; O = (0, 0, 0); s.k = .86; s.r.scale = (s.k,) * 3
        s.b = melt(n + "b", [((0, 0, .88), (.50, .35, .34), O), ((.32, 0, .92), (.27, .26, .29), O), ((-.36, 0, .92), (.30, .31, .31), O), ((.52, 0, 1.12), (.18, .15, .21), (0, .5, 0)), ((.64, 0, 1.28), (.15, .125, .19), (0, .5, 0))], B_, .034); par(s.r, s.b, ol=.013)
        be = melt(n + "be", [((0, 0, .70), (.40, .30, .185), O)], MZ, .034); par(s.b, be)
        s.h = _em(n + "h"); s.h.parent = s.b; s.h.location = (.68, 0, 1.42)
        h = melt(n + "hd", [((.02, 0, .08), (.18, .155, .175), O), ((.14, 0, -.01), (.16, .135, .135), O), ((.27, 0, -.08), (.13, .12, .11), O)], B_, .024); m = melt(n + "mz", [((.35, 0, -.105), (.135, .145, .118), O)], MZ, .024); par(s.h, h, m, ol=.012); s.lid = []
        for q in (-1, 1):
            e = T.ell(f"{n}e{q}", (.075, .030, .078), (.115, q * .132, .100), T.flat("dg_wh", "#ffffff"), c="noline", seg=20, rings=12); e.rotation_euler = (0, 0, q * -.30); par(s.h, e, ol=.009)
            p = T.ell(f"{n}p{q}", (.030, .014, .034), (.140, q * .158, .078), INKF, c="noline", seg=12, rings=8); par(s.h, p); par(s.h, T.ell(f"{n}n{q}", (.020, .014, .028), (.455, q * .070, -.075), INKF, c="noline", seg=10, rings=6))
            bm = T.bm_sphere(1, 20, 12); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, .02), plane_no=(0, 0, 1), clear_inner=True); [setattr(v, "co", V((v.co.x * .084, v.co.y * .040, v.co.z * .088))) for v in bm.verts]
            l = T.mesh_obj(f"{n}l{q}", bm, sm("dkl", "#968e92"), "noline"); l.location = (.115, q * .132, .100); l.rotation_euler = (0, 0, q * -.30); par(s.h, l, ol=.006); s.lid.append(l)      # heavy lid: half shut
            a = melt(f"{n}a{q}", [((0, 0, .06), (.055, .040, .10), O), ((0, 0, .20), (.068, .042, .14), O), ((0, 0, .34), (.045, .034, .10), O)], B_, .022); a.location = (-.06, q * .100, .20); par(s.h, a, ol=.010); i_ = T.ell(f"{n}ai{q}", (.040, .020, .145), (.012, q * .030, .20), IN, c="noline", seg=14, rings=8); i_.location = (.034, q * .008, .20); par(a, i_); setattr(s, f"ear{q}", a)
        par(s.h, melt(n + "mn", [((.05, 0, .24), (.07, .06, .07), O), ((-.10, 0, .20), (.08, .05, .08), O), ((-.17, 0, .05), (.07, .05, .10), O)], D_, .024), ol=.009); par(s.b, melt(n + "mk", [((.46 - .09 * i, 0, 1.36 - .075 * i), (.09, .045, .08), O) for i in range(4)], D_, .028), ol=.009)
        mo = [V((.455, -.095, -.150)), V((.480, 0, -.163)), V((.455, .095, -.150))]; par(s.h, *(rod(f"{n}mo{i}", a, b, .0065, INKF, c="noline") for i, (a, b) in enumerate(zip(mo, mo[1:]))))
        s.straw = _em(n + "sw"); s.straw.parent = s.h; s.straw.location = (.44, -.08, -.155); w = rod(n + "sws", (0, 0, 0), (.16, -.10, .03), .010, sm("straw", "#ffd23f"), c="noline"); f_ = T.ell(n + "swf", (.05, .05, .05), (.17, -.11, .035), tc("#ffffff"), c="noline", seg=12, rings=8); g = T.ell(n + "swg", (.028, .028, .055), (.175, -.115, .038), tc("#ffc22e"), c="noline", seg=10, rings=8); par(s.straw, w, f_, g); _hull(f_, .007)
        s.t = _em(n + "t"); s.t.parent = s.b; s.t.location = (-.64, 0, 1.02); par(s.t, melt(n + "tl", [((-.03, 0, 0), (.05, .035, .05), O), ((-.08, 0, -.14), (.035, .03, .15), O)], B_, .020), melt(n + "tt", [((-.10, 0, -.34), (.055, .05, .12), O)], D_, .024), ol=.009)
        LT = tc("#a83232"); c = torus(n + "cl", .265, .050, (.45, 0, 1.03), (0, D2(62), 0), LT, c="noline", seg=30, rs=8); c.scale = (1.10, .98, 1); par(s.b, c, ol=.008); s.ring = {q: V((.40, q * .27, .92)) for q in (-1, 1)}; par(s.b, *(torus(f"{n}rg{q}", .035, .011, V(s.ring[q]), (math.pi / 2, 0, 0), GOLD, c="noline", seg=16) for q in (-1, 1)))
        par(s.h, torus(n + "nb", .150, .013, (.20, 0, -.035), (0, D2(68), 0), LT, c="noline", seg=24, rs=6)); s.L = []
        for i, (lx, ly) in enumerate(((.33, -.15), (.33, .15), (-.37, -.16), (-.37, .16))):
            mk = lambda k: par(s.r, T.mesh_obj(f"{n}g{i}{k}", T.bm_cyl(1, 1, 12), B_, "noline")) and bpy.data.objects[f"{n}g{i}{k}"]
            u, d = mk("u"), mk("d"); kn = T.ell(f"{n}k{i}", (.070,) * 3, (0, 0, 0), B_, c="noline", seg=14, rings=10); hf = T.cyl(f"{n}f{i}", .092, .10, (0, 0, 0), sm("hf", "#3a2f45"), c="noline", seg=16, r2=.072); par(s.r, kn, hf, ol=.008); rhull(u, .14); rhull(d, .16); s.L.append((lx, ly, u, d, kn, hf))
    def pose(s, f, x, y, hd, dist, m=1.0, look=0.0, nod=0.0, pull=0.0, st=.50):
        """hd = heading (radians), dist = metres walked, m = 0 standing .. 1 walking, look = turn of the head, pull = leaning into the collar"""
        s.r.location = (x, y, 0); s.r.rotation_euler = (0, 0, hd); ph = dist / s.k / (2 * st); bob = .030 * abs(math.sin(ph * math.tau)) * m; s.b.location = (.05 * pull, 0, bob - .03 * pull); s.b.rotation_euler = (.035 * math.sin(ph * math.tau) * m, .05 * pull, 0)
        s.h.rotation_euler = (0, .07 * math.sin(ph * math.tau * 2) * m + nod + .12, look); s.t.rotation_euler = (.35 * math.sin(f * .19), .10 * math.sin(f * .11), 0); s.straw.rotation_euler = (.12 * math.sin(f * .45), .25 * math.sin(f * .45), .2 * math.sin(f * .225))
        for q in (-1, 1): a = getattr(s, f"ear{q}"); tw = max(0, math.sin(f * .13 + q)) ** 8; a.rotation_euler = (-q * (.45 + .30 * tw + .10 * math.sin(ph * math.tau * 2 - .6) * m), -.25, 0)
        for i, (lx, ly, u, d, kn, hf) in enumerate(s.L):
            p = (ph + (.5 if i in (1, 2) else 0)) % 1.0
            if p < .5: fx = -st / 2 + st * ss(p / .5); z = math.sin(p / .5 * math.pi) * .13
            else: fx = st / 2 - st * (p - .5) / .5; z = 0
            hip = V((lx + .05 * pull, ly, .74 + bob)); ft = V((lx + fx * m + .02, ly, z * m + .09)); k, t = C.Char.ik(hip, ft, .35, .35, hip + V((.9 if lx > 0 else -.7, 0, -.4))); T.stick(u, hip, k, .084); T.stick(d, k, t, .058); kn.location = k; hf.location = t - V((0, 0, .045)); hf.rotation_euler = (0, .8 * m * math.sin(p / .5 * math.pi) if p < .5 else 0, 0)
        bpy.context.view_layer.update()
    def lids(s, k):
        """k 0 = eyes wide .. 1 = shut"""
        for l in s.lid: l.rotation_euler.y = lerp(-.9, .0, k); l.scale.z = lerp(.8, 1, k)
class Bird:
    """chicken or pigeon: body on two legs, wings flap(a), head bob(x, z)"""
    def __init__(s, n, kind):
        ck = kind == "hen"; A, B_, BK = sm("hn", "#fff6e6", shade=(.80, .74, .86)) if ck else sm("pg", "#8fa0c4"), sm("hw", "#f0a24a") if ck else sm("pw", "#6a7aa6"), sm("bk", "#ffab2e"); s.r = _em(n); s.b = _em(n + "b"); s.b.parent = s.r; O = (0, 0, 0); s.b.location = (0, 0, .13)
        if ck: bd = melt(n + "bd", [((0, 0, .02), (.125, .100, .095), O), ((-.10, 0, .07), (.07, .06, .07), (0, .6, 0)), ((.08, 0, .07), (.07, .07, .09), (0, .3, 0))], A, .016); tl = melt(n + "tl", [((-.17, 0, .13), (.045, .035, .10), (0, -.7, 0)), ((-.20, 0, .08), (.045, .03, .08), (0, -1.1, 0)), ((-.14, 0, .16), (.04, .03, .08), (0, -.3, 0))], B_, .014)
        else: bd = melt(n + "bd", [((0, 0, .02), (.125, .080, .078), (0, .15, 0)), ((.08, 0, .05), (.07, .065, .075), O)], A, .015); tl = melt(n + "tl", [((-.16, 0, .015), (.10, .050, .020), (0, -.12, 0))], B_, .013)
        par(s.b, bd, tl, ol=.008); s.h = _em(n + "h"); s.h.parent = s.b; s.h.location = (.125, 0, .10)
        hd = melt(n + "hd", [((-.015, 0, -.03), (.055, .050, .075), O), ((.01, 0, .055), (.062, .055, .058), O)], A if ck else sm("pn", "#4fae8f"), .013); bk = lathe(n + "bk", [(0, 0), (.026, 0), (.018, .035), (0, .060)], BK, "noline", 14); bk.rotation_euler = (0, math.pi / 2 + .15, 0); bk.location = (.058, 0, .048); par(s.h, hd, bk, ol=.007)
        if ck: par(s.h, melt(n + "cb", [((-.02, 0, .115), (.026, .016, .030), O), ((.012, 0, .125), (.026, .016, .036), O), ((.042, 0, .108), (.020, .014, .026), O)], tc("#e8323a"), .010), T.ell(n + "wt", (.016, .014, .030), (.062, 0, .002), tc("#e8323a"), c="noline", seg=10, rings=8), ol=.006)
        for q in (-1, 1): e = T.ell(f"{n}e{q}", (.021, .010, .023), (.026, q * .048, .068), T.flat("dg_wh", "#ffffff"), c="noline", seg=12, rings=8); par(s.h, e, ol=.004); par(s.h, T.ell(f"{n}p{q}", (.010, .008, .012), (.030, q * .058, .068), INKF, c="noline", seg=8, rings=6))
        s.w = []
        for q in (-1, 1):
            bm = T.bm_sphere(1, 18, 10); [setattr(v, "co", V((v.co.x * .105 - .035, q * (.004 + .5 * (v.co.y + 1) * (.10 if ck else .17)) if q > 0 else q * (.004 + .5 * (1 - v.co.y) * (.10 if ck else .17)), v.co.z * .016))) for v in bm.verts]
            w = T.mesh_obj(f"{n}w{q}", bm, B_, "noline"); w.location = (.02, q * (.088 if ck else .070), .055); par(s.b, w, ol=.007); s.w.append((q, w))
        s.lg = [rod(f"{n}l{q}", (0, 0, 0), (0, 0, .1), .009, BK, c="noline") for q in (-1, 1)]; s.ft = [T.ell(f"{n}f{q}", (.034, .024, .009), (0, 0, 0), BK, c="noline", seg=10, rings=6) for q in (-1, 1)]; par(s.r, *s.lg, *s.ft)
    def pose(s, p, yaw, flap=None, up=0.0, bob=(0, 0), turn=0.0, pitch=0.0, tuck=0.0):
        """p = feet in the world, flap None = wings folded, else angle"""
        s.r.location = p; s.r.rotation_euler = (0, 0, yaw); s.b.location = (0, 0, .13 + up); s.b.rotation_euler = (0, pitch, 0); s.h.location = (.125 + bob[0], 0, .10 + bob[1]); s.h.rotation_euler = (0, 0, turn)
        for q, w in s.w: w.rotation_euler = (q * (-1.35 if flap is None else flap), 0 if flap is None else 0, 0)
        for q, l, t in zip((-1, 1), s.lg, s.ft): z = lerp(.004, .06, tuck); T.stick(l, (0, q * .035, .07 + up), (.01 - .06 * tuck, q * .035, z), .009); t.location = (.022 - .07 * tuck, q * .035, z)

# ================================================================ build
def build(fn):
    b4 = set(bpy.data.objects); fn(); return [o for o in bpy.data.objects if o not in b4]
STREET = build(street); SQUARE = build(square); PLAT = build(platform); finish_uv()
SL = sled(); DK = Donkey(); HEN = Bird("hen", "hen"); PG = Bird("pig", "pigeon")
TRACES = [Rope(f"trc{q}", 20) for q in (0, 1)]; COIL = [Rope(f"coil{i}", 40) for i in range(3)]; TAIL = Rope("tail", 24); STAYS = [Rope(f"stay{q}", 12) for q in (0, 1)]; NOOSE = Rope("neckl", 56, sm("twine", "#fff0cf", shade=(.72, .62, .66)), 7, .004)
LR = .070; LOAF = loaf("tiny", LR); LOAF2 = loaf("tiny2", LR * 1.5)
KNOT = T.ell("knot", (.034, .028, .034), (0, 0, 0), ROPEM, c="noline", seg=14, rings=10); _hull(KNOT, .006); BMP = []
bk = baker("bk"); bl = bailiff("bl"); TM = townsman("tm", "#b8763a", "#4f8a4a", 4)
CR = [townswoman("va", "#7a4fa0", "#f2e6cf", 6), townsman("vb", "#e0a030", "#a8383f", 9, True), townsman("vc", "#3f8fb8", "#e8b83a", 12), townswoman("vd", "#d8566a", "#ffe08a", 15), townsman("ve", "#5a9a4a", "#3f5fa8", 21), townswoman("vf", "#2f9a90", "#ffffff", 25), townsman("vg", "#c8563a", "#6a4a90", 31, True), townswoman("vh", "#e88a3a", "#cfe4f2", 33), townsman("vi", "#8a5ab0", "#4f8a4a", 40), townswoman("vj", "#d8463c", "#ffe9a8", 44), townsman("vk", "#2f8f8a", "#e07a30", 47, True), townswoman("vl", "#e8b030", "#f7c8d8", 51), townsman("vm", "#d8566a", "#3f5fa8", 55), townswoman("vn", "#3fa066", "#ffd36a", 58)]
KID = [townsman("ka", "#ffc23a", "#d8433a", 17), townswoman("kb", "#4fb0c8", "#ffd0c0", 23)]; [setattr(k.ch.root, "scale", (.74,) * 3) for k in KID]
PL = Pillory("plr", 1.0); PL.root.location = (0, 0, 0)
fr = _tor(bk.ch)
# raw egg and its splat
WHITE_ = dict(shade=(.80, .80, .92), lo=.1); YOLK = "#ffc400"
TOM = _em("egg"); t_ = T.ell("egg0", (.058, .058, .088), (0, 0, 0), sm("egg", "#fffaf0", gloss=.4, **WHITE_), c="noline", seg=20, rings=12); par(TOM, t_, ol=.008)
def splat(r):
    """raw egg white on the board: one wide uneven puddle, sagging to one side, with a few long fingers"""
    b = [((0, 0, 0), (r * .92, .015, r * .74), (0, .25, 0)), ((r * .45, 0, r * .18), (r * .62, .014, r * .50), (0, -.4, 0)), ((-r * .42, 0, -r * .28), (r * .66, .014, r * .55), (0, .3, 0))]
    return b + [((d * r * math.cos(a), 0, d * r * math.sin(a)), (r * l, .012, r * w), (0, -a, 0)) for a, d, l, w in ((.5, 1.15, .42, .15), (1.9, .85, .40, .17), (2.75, 1.15, .46, .14), (4.1, .95, .36, .17), (5.6, 1.0, .40, .15))]
SP = _em("splat"); s1 = melt("sp0", splat(.105), sm("eggw", "#ffffff", **WHITE_), .009, 3); par(SP, s1, ol=.006)
YK = T.ell("spy", (.056, .026, .052), (.004, -.014, .004), sm("yolk", YOLK, shade=(.92, .66, .50), gloss=.7), c="noline", seg=24, rings=14); par(SP, YK, ol=.005)
DRIP = [T.ell(f"spd{i}", (.024 if i == 0 else .019, .013, .06), (0, 0, 0), sm("yolk", YOLK, shade=(.92, .66, .50), gloss=.7) if i == 0 else sm("eggw", "#ffffff", **WHITE_), c="noline", seg=14, rings=10) for i in range(3)]; par(SP, *DRIP, ol=.005)
DROPS = [T.ell(f"dr{i}", (.018,) * 3, (0, 0, 0), sm("yolk", YOLK, shade=(.92, .66, .50), gloss=.7) if i % 3 == 0 else sm("eggw", "#ffffff", **WHITE_), c="noline", seg=10, rings=8) for i in range(9)]; [_hull(d, .005) for d in DROPS]
DUST = puffs(9); LINES = [star(f"pop{i}", "#ffe03a") for i in range(8)]

# ================================================================ the drive: metres along the street
GAP = 2.02                 # donkey's middle ahead of the sled's middle when the ropes are tight
VEL = .046
def dist(f):
    t = f - DRAG
    return 0 if t <= 0 else VEL * (t - 3 * (1 - math.exp(-t / 3))) + .16 * (1 - math.exp(-t / 2.0)) * 1.0
def path(s): return V((CX(s) + .10 * math.sin(s * 1.1), s, 0))
def head_at(s): d = path(s + .05) - path(s - .05); return math.atan2(d.y, d.x)
STONES = [dist(b) + .56 for b in BUMPS]                                       # the front runner meets the stone in that frame
for i, s_ in enumerate(STONES):
    for j, (dx, k) in enumerate(((-.24, 1.0), (.20, .9), (-.02, .75))): p = path(s_ + .05 * (j - 1)); BMP.append(T.ell(f"bmp{i}{j}", (.13 * k, .12 * k, .075), (p.x + dx, p.y, -.012), tc(("#b8a690", "#9c8d88", "#cdbda6")[j]), c="noline", seg=16, rings=8)); _hull(BMP[-1], .010, taper=0.0)
STREET += [q for b in BMP for q in (b, *b.children)]
def hgt(s):
    h = 0
    for q in STONES:
        u = abs(s - q) / .20
        if u < 1: h = max(h, .062 * math.cos(u * math.pi / 2) ** 1.2)
    return h
class Ride:
    """where the sled is in frame f"""
    def __init__(r, f):
        r.s = dist(f); p = path(r.s); r.hd = head_at(r.s); a, b = hgt(r.s + .56), hgt(r.s - .56); r.z = (a + b) / 2; r.pitch = math.atan2(a - b, 1.12)
        wob = .02 * math.sin(f * .7) * min(1, r.s * 3); r.m = Matrix.Translation(V((p.x, p.y, r.z))) @ Matrix.Rotation(r.hd + math.pi + wob, 4, "Z") @ Matrix.Rotation(r.pitch, 4, "Y"); r.p = p; r.f = f
        r.hop = 0.0; r.k = 0.0
        for b_ in BUMPS:                                                      # thrown up when the hump passes under him
            t = f - b_ - 5
            if 0 <= t < 11: r.hop = max(r.hop, 4 * .125 * (t / 11) * (1 - t / 11))
            if t >= 11: r.k += math.exp(-(t - 11) / 3) * math.sin((t - 11) * .9 + 1.2)
    def w(r, p): return r.m @ V(p)
def pose_sled(r): SL.matrix_world = r.m
def face_yaw(r): return math.degrees(r.hd) - 90                               # he looks backwards, towards the tail
SEAT = -.10
def sit(r, f, expr, armL=None, armR=None, lean=0.0, **k):
    p = r.w((SEAT, 0, 0)); bk.at(p.x, p.y, face_yaw(r), p.z + .16 - .555 + r.hop); L = V((.115, -.585, .585)), V((-.115, -.585, .585)); L = [(q.x, q.y, q.z + (.10 if i else .07) * min(1, r.hop / .08)) for i, q in enumerate(L)]
    hl, hr = r.w((SEAT + .06, .25, .175)), r.w((SEAT + .06, -.25, .175))
    # his left is the sled's +y side when he looks to its tail
    bk.pose(f, expr, armL=hl if armL is None else armL, armR=hr if armR is None else armR, legs=L, lean=lean, **k)
def body(p): return bk.ch.torso.matrix_world @ V(p)
def necklace(f, k=1.0, swing=0.0, lift=0.0, dz=0.0, wide=None):
    """string round the neck and the tiny loaf on the chest; swing = sideways, lift = away from the chest. wide = (centre z, rx, ry) in body space: still a big loop above him"""
    zl = -.012 + dz; n = 28; top = zl + LR * .92
    if wide is None:
        A = [(.066 * math.sin(a), -.022 - .066 * math.cos(a) * -1 if False else .03 + .06 * math.cos(a - math.pi) * -1, .185) for a in ()]
        pts = [V((x_, y_, z_)) for x_, y_, z_ in ((.0, .085, .195), (.050, .070, .196), (.082, .025, .192), (.086, -.030, .176), (.070, -.075, .145))]
        fl = V((swing * .9, 0, 0)); end = V((swing, fr(max(-.09, min(.09, swing)), top) - .012 - lift, top)); L_, R_ = [], []
        for s_ in (1, -1):
            q = [V((s_ * p.x, p.y, p.z)) for p in pts]; a = q[-1]
            for i in range(1, 9): p = a.lerp(end, i / 8); p.y = min(p.y, fr(p.x, p.z) - .010) if abs(p.x) < .12 else p.y; q.append(p)
            (L_ if s_ > 0 else R_).extend(q)
        P_ = R_[::-1] + L_[1:]; yl = fr(max(-.09, min(.09, swing)), zl) - .008 - lift; c = V((swing * 1.1, yl, zl)); tilt = lift * 2.2
    else:
        z, rx, ry, dr = wide; P_ = [V((rx * math.sin(a), .01 - ry * math.cos(a), z - dr * math.exp(-(min(a, math.tau - a) / .55) ** 2))) for a in [math.tau * i / 48 for i in range(49)]]; c = P_[0] - V((0, 0, LR * .92)); c = V((c.x + swing, c.y, c.z)); tilt = .10
    Mb = bk.ch.torso.matrix_world; NOOSE.set([Mb @ p for p in P_], .0080); LOAF.matrix_world = Mb @ Matrix.Translation(c) @ Matrix.Rotation(swing * 2.2, 4, "Y") @ Matrix.Rotation(math.pi / 2 - tilt, 4, "X")
def coil(tight, jig=0.0):
    """three turns of rope round the middle, 0 = loose .. 1 = tight; returns the knot in the world"""
    M_ = bk.ch.torso.matrix_world
    for i, c in enumerate(COIL):
        z = -.070 - .030 * i - (1 - tight) * .02 * i; k = lerp(1.42 + .10 * i, 1.0, tight); rx, ry = (.134 + .010) * k, (.114 + .012) * k; w = (1 - tight) * .025
        c.set([M_ @ V((rx * math.cos(a), ry * math.sin(a), z + w * math.sin(a * 2 + i) + .004 * math.sin(a + 2 * i))) for a in [math.tau * q / 40 for q in range(41)]], .0125)
    p = M_ @ V((-.108 * lerp(1.45, 1, tight), -.090 * lerp(1.45, 1, tight), -.100)); KNOT.location = p; return p
def stays(r):
    M_ = bk.ch.torso.matrix_world
    for q, s_ in zip((1, -1), STAYS): a = M_ @ V((q * .125, .03, -.10)); b = r.w((SEAT - .16, q * .27, .17)); s_.set(sag(a, b, .015, 6), .0115)
def traces(r, tight, dk):
    """from the rings on the collar along the flanks to the front corners of the sled"""
    M_ = DK.b.matrix_world
    for q, t in zip((-1, 1), TRACES):
        a = M_ @ V(DK.ring[q]); m = M_ @ V((-.10, q * .385, .84)); m2 = M_ @ V((-.60, q * .34, .74)); e = r.w((-.66, -q * .22, .135)); t.set([a, m, m2] + sag(m2, e, .20 * (1 - tight), 10)[1:], .0125)

# ================================================================ people
def crowd(a, f, kind, tgt, x, y, yaw, seed=0, z=0.0, big=1.0):
    """villager who watches `tgt` (world) and points / laughs / waves / claps"""
    a.at(x, y, yaw, z); d = V(tgt) - V((x, y, 0)); w = math.degrees(math.atan2(d.x, -d.y)); hy = max(-.85, min(.85, D2((w - yaw + 180) % 360 - 180))); s = math.sin(f * .42 + seed); hop = .022 * abs(s) * big; side = "L" if hy > 0 else "R"; o = "R" if side == "L" else "L"; sx = 1 if side == "L" else -1
    lo = lambda q, p: tuple((p[0] * q, p[1], p[2])); k = {}
    if kind == "point":
        dl = Matrix.Rotation(hy, 3, "Z") @ V((0, -1, 0)); k["arm" + side] = tuple(V((sx * .105, 0, .90)) + dl * .37 + V((0, 0, .05 + .02 * math.sin(f * .8 + seed)))); k["arm" + o] = lo(-sx, (.07, -.20, .66 + .01 * s)); e = "laugh"
    elif kind == "laugh": k["armL"], k["armR"] = (.07, -.19, .68 + .012 * s), (-.09, -.18, .64 + .012 * s); e = "laugh"; k["lean"] = .10 + .07 * s
    elif kind == "wave": k["arm" + side] = lo(sx, (.27 + .06 * math.sin(f * .55 + seed), -.12, 1.16)); k["arm" + o] = lo(-sx, (.20, -.06, .60)); e = "grin"
    elif kind == "clap": g = .035 + .06 * max(0, math.sin(f * .8 + seed)); k["armL"], k["armR"] = (g, -.26, .90), (-g, -.26, .90); e = "happy"
    elif kind == "both": k["armL"], k["armR"] = (.27 + .03 * s, -.10, 1.15 + .04 * s), (-.27 + .03 * s, -.10, 1.15 - .04 * s); e = "laugh"
    else: e = "smile"
    a.pose(f, e, head_yaw=hy * .9, head_tilt=.07 * math.sin(f * .21 + seed), bob=hop, **k)
def off(*ps):
    for o in ps: show(False, o)
def dust(f, t0, c, r, up=.1, n=9, life=14, ends=0):
    for i, o in enumerate(DUST):
        u = (f - t0) / life; on = 0 < u < 1 and i < n; show(on, o)
        if on: a = i * 2.399; e = eo(u, 3); o.location = V(c) + V((math.cos(a) * r * e, math.sin(a) * r * .6 * e, .04 + up * e * (.5 + .5 * abs(math.sin(i * 1.7))))) if not ends else V(c) + V((ends * (1 if i % 2 else -1) + math.cos(a) * r * .28 * e, -.05, math.sin(a) * r * .28 * e)); o.scale = (r * (.13 if ends else .30) * (1 - u) ** 1.2 * min(1, u * 6 + .4),) * 3; d = cam.matrix_world.translation - o.location; o.rotation_euler = (0, 0, math.atan2(d.y, d.x) + math.pi / 2)
def pops(f, t0, c, R, k=.05, life=9, n=8, r0=0):
    for i, o in enumerate(LINES):
        u = (f - t0) / life; on = 0 < u < 1 and i < n; show(on, o)
        if on: a = math.tau * (i + .5) / n; o.location = V(c) + V((math.cos(a) * lerp(r0, R, eo(u, 2.5)), -.02, math.sin(a) * lerp(r0, R, eo(u, 2.5)) * .72)); o.scale = (k * math.sin(math.pi * min(1, u * .8 + .2)),) * 3; o.rotation_euler = (0, u * 2 + i, 0)

# ================================================================ shots
def shot_tie(f):
    r = Ride(F0 - 50); pose_sled(r); t = f - TIE; tg = ss((t + 4) / 5); jolt = math.exp(-max(0, t) / 4) * math.cos(max(0, t) * 1.1) if t >= 0 else 0
    # the bailiff behind him: holds the necklace out to the side, swings it over the cap on "hang", lowers it, lets go
    a, b = HANG - 10, HANG; dn = .85 * ss((f - b - 3) / 13) + .15 * ss((f - b - 14) / 20); fall = max(0, min(1, (f - NECK + 7) / 7)) ** 2; hung = f >= NECK
    e = "nervous" if f < TIE - 4 else "pained" if f < TIE + 14 else "worried" if f < HANG else "nervous" if f < NECK - 6 else "shock" if f < NECK + 9 else "worried"
    pr = 1 - ss((f - HANG + 8) / 8); bn = math.exp(-max(0, f - NECK) / 4) * math.sin(max(0, f - NECK) * .9) if hung else 0
    sh = .02 * math.sin(f * .9) * pr * (f < TIE - 4)
    up = lambda q: (q * (.25 + sh), -.17, 1.02 + .02 * math.sin(f * .5 + q))
    lk = ss((f - NECK - 9) / 7) * (1 - ss((f - NECK - 26) / 7))
    sit(r, f, e, armL=tuple(mix(bk_l(r, 1), up(1), pr)), armR=tuple(mix(bk_l(r, -1), up(-1), pr)), lean=.03 * bn - .02 + .05 * lk, squash=1 - .07 * jolt * (t >= 0) - .04 * bn, head_nod=.20 * lk - .10 * dn * (not hung) + .03 * bn, head_yaw=key(f, [(F0, -.25), (TIE - 6, -.30), (TIE + 14, .10), (HANG - 6, .0)]), head_tilt=.05 * math.sin(f * .11) + .06 * jolt, look=0)
    kp = coil(tg if t < 0 else 1 + .02 * jolt); stays(r)
    # the man with the rope, foot against the runner
    lean = -.20 * tg + .03 * math.sin(f * .3) * tg; rl = ss((f - HANG + 14) / 10); TM.at(-.70 - .02 * tg, .06, 52); h1 = mix(wp(TM, (.05, -.30, .72)), wp(TM, (.07, -.27, .74)), tg); h2 = mix(wp(TM, (-.05, -.20, .68)), wp(TM, (-.03, -.21, .70)), tg)
    TM.pose(f, "smug" if f < TIE - 4 else "pained" if f < TIE + 9 else "grin", armL=mix(h1, wp(TM, (.10, -.25, .68)), rl), armR=mix(h2, wp(TM, (-.17, -.10, .60)), rl), lean=lean * (1 - .7 * rl), legs=((.11, -.16 * tg, .0), (-.10, .14, 0)), head_yaw=.10, head_tilt=.05 * math.sin(f * .14))
    a1, a2 = TM.ch.hand_world("L"), TM.ch.hand_world("R"); TAIL.set(sag(kp, a1, .16 * (1 - tg) + .02 + .06 * rl, 8) + ([a2] if rl < .5 else []) + [a1.lerp(a2, .5) + V((.01, -.05, -.18)), a1.lerp(a2, .5) + V((-.01, -.07, -.36))], .0120)
    bz = .165; by = r.p.y + .47; bl.at(.03, by, 0, bz); zt = bk.ch.torso.matrix_world.translation.z
    ov = ss((f - HANG + 2) / 9); kr = ss((f - HANG + 7) / 6); hz = lerp(1.15, .90, dn); hx = .275; hy = -.36; away = ss((f - NECK + 6) / 9)
    H = [V((q * hx, 0, 0)) + V((.03, by + hy, hz + bz)) for q in (1, -1)]; sd = wp(bl, (.415, -.16, 1.00 + .010 * math.sin(f * .16))); rs = wp(bl, (-.20, -.10, .60)); H = [mix(sd, H[0], ov, .15), mix(rs, H[1], ss((f - HANG + 7) / 9))]; cr = [wp(bl, (.09, -.20, .72)), wp(bl, (-.09, -.20, .74))]
    bl.pose(f, "smug" if f < HANG - 4 else "skeptical" if f < NECK else "smug" if f < NECK + 12 else "grin", armL=mix(H[0], cr[0], away), armR=mix(H[1], cr[1], away), head_nod=lerp(.08, .18, ov) * (1 - away) + .04 * math.sin(f * .2) * away, head_yaw=lerp(.24 * ss((f - TIE - 14) / 8), .10 * math.sin(f * .09), ov), look=0)
    Mi = bk.ch.torso.matrix_world.inverted()
    if f < NECK:
        hl, hr = Mi @ bl.ch.hand_world("L"), Mi @ bl.ch.hand_world("R"); sp = lerp(.020, abs(hl.x - hr.x) / 2, ov); q = (hl - V((sp, 0, 0))).lerp((hl + hr) / 2, ov)
        z = lerp(q.z, .20, fall); rx = lerp(sp + .004, .085, fall ** 1.5); ry = lerp(lerp(.035, .275, kr), .10, fall ** 1.5); yc = lerp(q.y, .0, fall)
        necklace(f, wide=(z, rx, ry, lerp(lerp(.13, .10, ov) - .10 * math.sin(math.pi * ov), .13, fall)), swing=(.02 * math.sin(f * .25) + .05 * math.sin(math.pi * ov)) * (1 - fall)); shift_loop(Mi, yc, f, lerp(q.x, 0, max(fall, ov)))
    else: necklace(f, swing=.030 * math.exp(-(f - NECK) / 10) * math.sin((f - NECK) * .55), lift=.05 * abs(bn))
    DK.pose(f, .92, 1.95, math.pi / 2 - .10, 0, 0, look=key(f, [(F0, 1.2), (TIE - 2, 1.2), (TIE + 6, 2.0), (NECK, 2.0), (NECK + 10, 1.7)]), nod=.05 * math.sin(f * .07)); DK.lids(.85 if f % 61 > 3 else 1); traces(r, .2, DK)
    for i, (k, x, y, w) in enumerate((("point", -1.12, 2.3, 34), ("laugh", -1.62, 2.9, 36), ("clap", .35, 4.4, -6))): crowd(CR[i], f, k if f > TIE - 2 else "look", bk.ch.head.matrix_world.translation, x, y, w, i * 1.7)
    crowd(CR[4], f, "wave", bk.ch.head.matrix_world.translation, *BALC[0]); crowd(CR[6], f, "laugh", (0, 0, 1), -.35, 4.0, 6, 3)
    hen_on(r, f); dust(f, TIE, (r.p.x, r.p.y, .05), .5, .05, 6)
def bk_l(r, q): p = bk.loc(r.w((SEAT + .06, q * .25, .175))) if bk.z else (q * .25, -.06, .57); return V((q * .25, -.06, .575))
def shift_loop(Mi, yc, f, xc=0.0):
    """the big loop hangs between the bailiff's hands: move it forward or back with them"""
    d = V((xc, yc - .01, 0)); M3 = Mi.inverted().to_3x3()
    for o in NOOSE.o:
        for v in o.data.vertices: v.co += M3 @ d
        o.data.update()
    LOAF.matrix_world = Matrix.Translation(M3 @ d) @ LOAF.matrix_world
def hen_on(r, f, scare=0.0):
    """rides on the donkey's back"""
    p = DK.b.matrix_world @ V((-.16, 0, 1.205)); fl = None if scare < .05 else .5 + .9 * math.sin(f * 1.9); HEN.pose(p, DK.r.rotation_euler.z + math.pi + .55, flap=fl, up=.0, bob=(.018 * max(0, math.sin(f * .45)) ** 3, .006 * math.sin(f * .45)), turn=.55 * round(math.sin(f * .055)))
BALC = []
def setup_balc():
    for (sd, y, z, dx) in ((1, 5.4, 2.96, 0), (1, 2.6, 2.96, 0), (-1, 3.8, 2.96, 0)):
        t = TAN(y); M_ = place(CX(y) + sd * 2.75 / math.cos(D2(t)), y, -sd * 90 - t); p = M_ @ V((-.1 if sd > 0 else .1, -.62 if False else -.34 - .02, 0)); BALC.append((p.x, p.y, -sd * 90 - t + (30 if sd > 0 else -30), 0, z))
setup_balc()
def shot_drag(f):
    r = Ride(f); pose_sled(r); t = f - DRAG; jk = math.exp(-max(0, t) / 5) * math.sin(min(1, max(0, t) / 3) * math.pi / 2) if t > 0 else 0; mv = min(1, max(0, t) / 5)
    hp = min(1, r.hop / .10); nxt = any(-3 <= f - b < 17 for b in BUMPS)
    e = "worried" if t < 0 else "shock" if t < 11 else "pained" if r.hop > 0 else "nervous" if f < TOWN + 4 else "worried"
    lean = .34 * jk - .05 * mv * (1 - jk) + .06 * r.k * mv + .03 * math.sin(f * .5) * mv
    sit(r, f, e, lean=lean, head_nod=-.30 * jk + .08 * r.k, head_yaw=.22 * math.sin(f * .10) * mv + (.0 if f < TOWN else .25 * math.sin((f - TOWN) * .16)), head_tilt=.10 * math.sin(f * .35) * mv, squash=1 + .05 * hp - .07 * max(0, r.k))
    coil(1); stays(r); vz = 0
    necklace(f, swing=.040 * math.sin(f * .42) * mv, lift=.10 * jk + .55 * r.hop + .008 * abs(math.sin(f * .42)) * mv, dz=.35 * max(0, r.hop - .05))
    # the donkey: takes up the slack, then plods
    s0 = GAP - .12 * (1 - ss((f - CUT2) / (DRAG - CUT2))); s = r.s + s0; p = path(s); lk = key(f, [(CUT2, .9), (DRAG + 6, 1.1), (DRAG + 22, .25), (TOWN - 8, .2), (TOWN + 6, .95), (F1, .95)])
    DK.pose(f, p.x, p.y, head_at(s), s, min(1, max(.0, (f - CUT2) / 5)), look=lk, nod=.06 * math.sin(f * .1), pull=.8 * jk + .35 * mv); DK.lids(.80 if (f + 9) % 57 > 3 else 1); traces(r, min(1, .3 + .7 * ss((f - CUT2) / (DRAG - CUT2))), DK); hen_on(r, f, jk)
    h = bk.ch.head.matrix_world.translation
    for i, (k, x, y, w) in enumerate((("point", 1.22, 1.75, -58), ("laugh", 1.72, 2.45, -52), ("point", 1.26, 4.75, -46), ("both", 1.60, 5.45, -42), ("clap", -.98, 6.6, 36), ("point", -.98, 5.75, 44), ("laugh", -.80, 7.6, 24), ("wave", 1.62, 6.7, -30), ("both", -.35, 8.6, 10), ("laugh", .35, 9.0, 0), ("point", -1.45, 7.4, 34), ("wave", 1.42, 4.15, -50))): crowd(CR[i if i < 11 else 12], f, k, h, x, y, w, i * 1.7)
    crowd(CR[13], f, "laugh", h, 1.62, 3.25, -54, 5); crowd(CR[11], f, "wave", h, *BALC[0]); crowd(bl, f, "look", h, 1.05, .25, -75, 3); bl.pose(f, "smug", armL=(.09, -.20, .74), armR=(-.09, -.20, .72), head_yaw=.2)
    for i, (k, x, y, w) in enumerate((("both", 1.12, 5.35, -44), ("point", -.92, 5.05, 40))): crowd(KID[i], f, k, h, x, y, w, 2 + i * 1.4, big=2.4)
    show(False, *LINES); b = [q for q in BUMPS if q <= f + 1] or [DRAG]; dust(f, b[-1] if b[-1] > DRAG else DRAG, V(path(dist(b[-1]) + .5)), .42, .08, 7)
def shot_again(f):
    """in the square: 'would you like another one?'"""
    bk.at(-.44, -.05, 30); bl.at(.46, .02, -26); k = ss((f - AGAIN + 9) / 8); q = ss((f - AGAIN - 6) / 7); hd = wp(bk, (.30, -.24, .96 + .015 * math.sin(f * .5))); hid = wp(bk, (.10, .20, .62)); pt = ss((f - AGAIN - 9) / 6)
    bk.pose(f, "grin" if f < AGAIN + 6 else "nervous", armL=mix(hid, hd, k, .0), armR=tuple(mix((-.20, -.08, .60), (-.24, -.16, .84), k)), head_yaw=lerp(.35, .10, ss((f - AGAIN) / 7)), head_tilt=-.08 - .03 * math.sin(f * .3), bob=.010 * abs(math.sin(f * .33)), lean=.03 * k); necklace(f, swing=.006 * math.sin(f * .3))
    h = bk.ch.hand_world("L"); LOAF2.location = h + V((0, 0, .022)); LOAF2.rotation_euler = (1.05, 0, D2(8)); show(k > .02, LOAF2); pops(f, AGAIN - 3, h + V((0, .05, .07)), .27, .045, 10, 8, .13)
    th = wp(bl, (-.20, -.02, .92)); gl = ss((f - AGAIN + 3) / 4) * (1 - ss((f - AGAIN - 7) / 4)); bl.pose(f, "skeptical" if f < AGAIN - 1 else "shock" if f < AGAIN + 7 else "angry", armL=wp(bl, (.23, -.05, .66)), armR=mix(wp(bl, (-.10, -.22, .70)), V((.32, .34, 1.02)) if False else wp(bl, (-.36, .02, 1.02)), 0), head_yaw=lerp(-.35, -.12, q), head_nod=lerp(.10, .0, q) + .16 * gl, head_tilt=.05 + .08 * gl, lean=.03 * (1 - q) + .10 * gl, look=0)
    for i, (c, k_, x, y, w) in enumerate(((3, "point", -1.05, 2.2, 28), (5, "laugh", 1.12, 2.1, -28), (6, "laugh", 1.62, 2.7, -34), (7, "point", -1.55, 2.8, 36))): crowd(CR[c], f, k_, (0, 0, 1), x, y, w, i * 1.9)
def shot_pillory(f):
    PL.root.location = (0, 0, 0); t = f - SLAM; dn = max(0, min(1, (t + 5) / 5)) ** 2; bc = .10 * math.exp(-t / 2.2) * abs(math.sin(t * 1.0)) if t > 0 else 0; lf = (1 - dn) + bc; PL.lift(lf); im = math.exp(-max(0, t) / 4) * math.cos(max(0, t) * 1.2) if t >= 0 else 0
    pg = f - PIGEON; land = math.exp(-max(0, pg) / 3) * math.sin(max(0, pg) * 1.1 + .4) if pg >= 0 else 0; sp = f - SPLAT; fl = math.exp(-max(0, sp) / 4) if sp >= -1 else 0
    e = "worried" if t < -1 else "shock" if t < 8 else "bored"
    bk.at(0, .17, 0); up = .02 * math.sin(f * .5) * (t < 0); fig = .012 * math.sin(f * .8)
    bk.pose(f, e, armL=V((.40, -.12, .995 + up + fig)), armR=V((-.40, -.12, .995 - up - fig)), lean=.25, bob=-.012 * im, head_nod=lerp(-.06, -.18, ss(t / 10)) + .07 * im + .05 * land, head_yaw=.18 * fl * (sp >= 0) + .02 * math.sin(f * .08), head_tilt=.03 * math.sin(f * .1) - .10 * fl * (sp >= 0), squash=1 - .05 * im - .03 * land, look=0, nb=pg in range(-4, 6))
    # neck and wrists really go through the holes: head forward, forearms from the holes to the hands
    ch = bk.ch; ch.neck.location = (0, -.215, TOR_ + .055); bpy.context.view_layer.update(); loc = lambda p: V(bk.loc(V(p)))
    for s_, sx, u in (("L", 1, up + fig), ("R", -1, -up - fig)):
        a, b, c = loc((sx * .11, .10, .90)), loc((sx * .40, .035, 1.0)), loc((sx * .425, -.135, .900 + u)); T.stick(ch.seg["uarm" + s_], a, b, C.LIMB_R); T.stick(ch.seg["farm" + s_], b, c, C.LIMB_R); ch.joint["elbow" + s_].location = b; ch.hand[s_].location = c
    bpy.context.view_layer.update(); hang_board(f, im)
    # bailiff pulls the board down and dusts his hands
    bl.at(.885, .03, -20); bz = 1.0 + .19 + .20 * lf + .03; dz = ss((t - 4) / 7); cl = .03 + .05 * abs(math.sin(f * .55)); gr = V((.598, -.050, 1.030 + .20 * lf)); hL = mix(wp(bl, (.20, -.10, .62)), wp(bl, (cl, -.27, .80)), dz); hR = mix(gr, wp(bl, (-cl, -.27, .80)), dz)
    bl.pose(f, "smug" if t < -4 else "angry" if t < 5 else "grin", armL=hL, armR=hR, head_yaw=-.35 + .25 * dz, head_nod=.10 * im + .05, bob=lerp(.045, -.03, dn) * (1 - dz) + .006 * math.sin(f * .3), lean=.06 * (1 - dz))
    if dz <= 0: grip(bl, f, R=gr)
    for i, (c, k_, x, y, w) in enumerate(((3, "point", -.72, 2.05, 20), (6, "laugh", -1.25, 2.45, 28), (5, "both", 1.72, 2.4, -30), (7, "clap", .60, 2.25, -12))): crowd(CR[c], f, k_, (0, 0, 1.1), x, y, w, i * 1.9, ZP)
    # raw egg: in from the front, soft landing on the board
    SPP = V((-.515, -.040, 1.085)); u = (sp + 8) / 8; show(0 <= u < 1, TOM); show(sp >= 0, SP); 
    if 0 <= u < 1: TOM.location = V((-1.25, -2.3, .55)).lerp(SPP, u) + V((0, 0, .55 * 4 * u * (1 - u) * .5)); TOM.rotation_euler = (.2, .5 + u * 4.5, 0)
    if sp >= 0:
        g = min(1, (sp + 1) / 2.5); w = 1 + .18 * math.exp(-sp / 3) * math.cos(sp * 1.3); SP.location = SPP; SP.scale = (g * w, 1, g / w)
        for i, d in enumerate(DRIP): k = min(1, max(0, sp - 1 - 2 * i) / 13) * (1.0, .7, .5)[i]; d.location = ((.004, -.055, .050)[i], (-.020, -.004, -.004)[i], (-.030, -.055, -.050)[i] - (.105, .075, .065)[i] * k); d.scale = (1, 1, .3 + k)
    for i, d in enumerate(DROPS): v = sp / 9; on = 0 < v < 1; show(on, d); a = i * .7 + .2; d.location = SPP + V((math.cos(a) * (.10 + .36 * v), -.06 - .25 * v, math.sin(a) * (.10 + .28 * v) - .55 * v * v)); d.scale = (max(.01, 1.2 - v),) * 3
    # pigeon: comes down from the left and stays
    tp = bk.ch.head.matrix_world @ V((.0, .0, RZ * .50 + .252)); show(f > PIGEON - 18, PG.r)
    if pg < 0: v = 1 - ss(max(0, (pg + 18) / 18)) ** .9; PG.pose(tp + V((-1.15 * v, -.12 * v, .95 * v ** 1.3 + .05 * math.sin(math.pi * v))), D2(-8), flap=.25 + 1.0 * math.sin(f * 1.7), pitch=-.45 * (1 - v) * min(1, -pg / 4), tuck=v > .12)
    else: PG.pose(tp, D2(-38) if pg > 5 else D2(lerp(-8, -38, ss(pg / 5))), flap=(.6 + .5 * math.sin(f * 1.7)) if pg < 3 else None, up=-.02 * max(0, land), bob=(.022 * max(0, math.sin(f * .5)) ** 2, .008 * math.sin(f * .5)), turn=-.5 * (math.sin(f * .09) > 0))
    dust(f, SLAM, (0, -.10, 1.05), .85, .10, 9, 11, ends=.52); pops(f, SLAM, (0, -.10, 1.02), .78, .055, r0=.42)
def hang_board(f, im):
    """string from the neck over the lower board, the loaf in front of the apron"""
    sw = .05 * math.sin((f - SLAM) * .45) * (math.exp(-max(0, f - SLAM) / 16) if f >= SLAM else .25); z = .705; c = V((sw, -.075, z)); top = c + V((0, -.012, LR * .92)); P_ = [V((-.066, -.01, .985)), V((-.066, -.055, .965)), V((-.050 + sw * .3, -.060, .88)), top, V((.050 + sw * .3, -.060, .88)), V((.066, -.055, .965)), V((.066, -.01, .985))]
    NOOSE.set(P_, .0080); LOAF.matrix_world = Matrix.Translation(c) @ Matrix.Rotation(-sw * 1.8, 4, "Y") @ Matrix.Rotation(math.pi / 2, 4, "X")

# ================================================================ cameras
def cam_drag(f):
    """travels with the sled: close behind his feet, then back and up until the whole street is in it"""
    r = dist(f); p = path(r); u = ss((f - TOWN + 6) / 30); t = (f - CUT2) / (CUT3 - CUT2); o = V((-1.20, -3.55, 1.22)).lerp(V((-1.05, -3.75, 1.28)), t).lerp(V((-.22, -4.85, 2.05)), u); a = V((.10, .6, 1.02)).lerp(V((.06, 1.0, 1.02)), u)
    s = V((p.x * .8, r, 0)); return (CUT2, 0, CUT3, s + o, s + a, 38, s + o, s + a, 38, .6, lerp(3.6, 5.0, u), lambda: bk.ch.head.matrix_world.translation, 0)
CAM1 = (F0, 0, CUT2, (-.30, -4.95, 1.18), (-.14, 0, 1.13), 38, (-.26, -4.62, 1.12), (-.17, 0, 1.05), 38, -.5, 4.0, V((0, -.1, .9)), .1)
CAM3 = (CUT3, 0, CUT4, (-.10, -4.80, 1.16), (0, 0, 1.12), 38, (-.06, -4.50, 1.14), (0, 0, 1.11), 38, .5, 3.6, V((0, -.15, 1.0)), .2)
CAM4 = (CUT4, 0, F1, (-.02, -5.45, 1.14), (.24, 0, 1.14), 38, (.10, -5.02, 1.18), (.23, 0, 1.14), 38, -.5, 3.8, V((0, -.15, 1.1)), .2)
KICKS.append((TIE, .35)); KICKS.append((DRAG + 1, .6)); KICKS.append((SLAM, 1.0)); [KICKS.append((b + 1, .30)) for b in BUMPS]
ALL = [SL, DK.r, HEN.r, PG.r, *(o for r in (*TRACES, *COIL, TAIL, *STAYS, NOOSE) for o in r.o), KNOT, LOAF, LOAF2, bk, bl, TM, *CR, *KID, PL.root, TOM, SP, *DROPS, *DUST, *LINES]
VIS = [lambda: [SL, DK.r, HEN.r, *(o for r in (*TRACES, *COIL, TAIL, *STAYS, NOOSE) for o in r.o), KNOT, LOAF, bk, bl, TM, CR[0], CR[1], CR[2], CR[4], CR[6]],
       lambda: [SL, DK.r, HEN.r, *(o for r in (*TRACES, *COIL, *STAYS, NOOSE) for o in r.o), KNOT, LOAF, bk, bl, *CR, *KID],
       lambda: [*NOOSE.o, LOAF, LOAF2, bk, bl, CR[3], CR[5], CR[6], CR[7]],
       lambda: [*NOOSE.o, LOAF, bk, bl, CR[3], CR[5], CR[6], CR[7], PL.root, PG.r]]
def anim(f):
    s = 0 if f < CUT2 else 1 if f < CUT3 else 2 if f < CUT4 else 3
    for o in STREET: o.hide_render = s > 1
    for o in SQUARE: o.hide_render = s < 2
    for o in PLAT: o.hide_render = s < 3
    show(False, *ALL); show(True, *VIS[s]()); bk.ch.neck.location = (0, 0, TOR_)
    CM = [CAM1, cam_drag(f) if s == 1 else CAM1, CAM3, CAM4][s]
    if s != 1: cams(f, [CM])
    (shot_tie, shot_drag, shot_again, shot_pillory)[s](f)
    cams(f, [CM])
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), len(bpy.data.objects))
    sc.eevee.shadow_pool_size = "128"
    run(anim, soft=SOFT)
