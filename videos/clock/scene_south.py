# "Why do clocks turn clockwise?" - south of the equator: red outback, the sun crosses from right to left, the shadow runs counterclockwise; then a clock that runs the other way.
# We look NORTH (+y): east is right. Shadow angle a is clockwise from north seen from above and FALLS here: west (left), towards us, east (right).
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _cyl
from cast3d import puffs, star

# ================================================================ timing: word starts from TIMING.md; the rest hangs on them
F0, F1 = 702, 937
HERE, FUNNY, SOUTH, SHADOW, BACK = 708, 719, 743, 776, 803
SO, CLOCKS, AUS, YOURS, RUN, WAY = 817, 839, 867, 892, 902, 920
SUN0, SUN1 = SOUTH - 1, BACK + 9          # the sun crosses, the shadow sweeps
CRANE = SHADOW - 21                       # camera rises a little over the ring, the sky stays in the picture
ARR = SHADOW - 2                          # the arrow starts to follow the shadow
CUT2 = SO + 3                             # the big clock rolls in
STOP = AUS - 6                            # it bumps against the stone
CUT3 = YOURS - 12                         # he leans on it from behind
SLAP = RUN - 2                            # slap on the rim: the hands race off
CHECK = RUN + 4                           # the kangaroo looks at its watch
TILT = WAY + 1                            # both kangaroos tilt their heads

def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def k1(f, *ks): return key(f, ks)[0]
def kv(f, *ks): return V(key(f, [(k[0], *k[1]) for k in ks]))
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def hide(os_, on=True):
    for o in os_:
        o.hide_render = on
        for q in o.children_recursive: q.hide_render = on
def bell(f, a, b): u = (f - a) / (b - a); return math.sin(math.pi * u) if 0 < u < 1 else 0.0
def ring_(f, f0, k=1.0, w=.9, d=6): return k * math.exp(-(f - f0) / d) * math.sin((f - f0) * w) if f >= f0 else 0.0

# ================================================================ materials
RED_ = T.toon("so_sand", "#ffffff", tex=P.plaster("so_sand", "#ee7a48", seed=61, cracks=0, patches=0), shadow=(.66, .46, .66))
RKC = ["#d9583a", "#e87a4c", "#c94a3c", "#f09a62"]; RK = [T.toon(f"so_rk{i}", "#ffffff", tex=P.plaster(f"so_rk{i}", c, seed=70 + i, cracks=2, patches=0), shadow=(.62, .46, .74)) for i, c in enumerate(RKC)]
BARKM = T.toon("so_bark", "#ffffff", tex=P.plaster("so_bark", "#fbeedd", seed=77, cracks=3, patches=0), shadow=(.70, .66, .86)); BARKD = T.toon("so_barkd", "#d9a98a")
GUM = [T.toon(f"so_gum{i}", "#ffffff", tex=P.leaves(f"so_gum{i}", c, seed=80 + i), shadow=(.40, .55, .72)) for i, c in enumerate(("#6fb458", "#4f9c5e", "#93c860"))]
WALL = T.toon("so_wall", "#ffffff", tex=P.planks("so_wall", "#c98a52", "#6a3f26", 6, size=512, nails=True)); POST = T.toon("so_post", "#ffffff", tex=P.planks("so_post", "#a9714a", "#5a3626", 4, size=512, nails=False))
TIN = T.toon("so_tin", "#c6d6e4", shadow=(.52, .58, .82), gloss=.3); TINR = T.toon("so_tinr", "#d8694a", shadow=(.60, .46, .66)); STEEL_ = T.toon("so_steel", "#8fa0b8", gloss=.3); INKM = T.flat("limb_ink", INK)
FUR = soft("so_fur", "#dc9a5c", shade=(.66, .50, .56), lo=0., hi=1.25); FURD = soft("so_furd", "#a8663c", shade=(.60, .46, .56), lo=0., hi=1.25); BELLY = soft("so_bel", "#ffe9c8", shade=(.82, .74, .80), lo=0., hi=1.2); PINK = soft("so_pink", "#ff9a94", shade=(.80, .60, .70), lo=0., hi=1.2)
WHT = T.flat("so_wht", "#ffffff"); BLKG = soft("so_nose", "#2a1c2c", lo=0., hi=1.3, gloss=.9)

# ================================================================ the set
def rockb(name, x, y, rad, seed, c=W, z=0.0, m=None, flat=None):
    rr = random.Random(seed); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
    for v in bm.verts:
        q = rr.uniform(.88, 1.10); v.co = V((v.co.x * rad[0] * q, v.co.y * rad[1] * q, v.co.z * rad[2] * q))
        if flat is not None: v.co.z = min(v.co.z, flat)
        v.co.z = max(v.co.z, -z - .004)      # nothing under the ground: ink would draw it
    o = T.mesh_obj(name, bm, m or RK[seed % 4], c, smooth=False); o.location = (x, y, z); T.uv_box(o, 1.2); return o
def spinifex(name, x, y, s, k=0, c="noline"):
    """round clump of stiff desert grass"""
    rr = random.Random(int(x * 97 + y * 31) + k); bm = bmesh.new()
    for i in range(46):
        a = rr.uniform(0, math.tau); el = rr.uniform(.25, 1.45); d = V((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el))); w = V((-math.sin(a), math.cos(a), 0)) * s * .045; b = V((math.cos(a), math.sin(a), 0)) * s * .10 * rr.random()
        bm.faces.new([bm.verts.new(p) for p in (b - w, b + w, b + d * s * rr.uniform(.75, 1.1))]).material_index = i % 3
    o = T.mesh_obj(name, bm, [tc("#d9c04a"), tc("#a8b444"), tc("#efd870")], c, smooth=False); o.location = (x, y, 0)
    b = T.ell(name + "b", (s * .42, s * .42, s * .40), (x, y, .02), tc("#8c9a3c"), c="noline", seg=14, rings=8); return o
def tubep(name, pts, rad, mat, c=W, seg=14, sm=5):
    """smooth tapering tube through points"""
    P_ = [V(p) for p in pts]; n = (len(P_) - 1) * sm; Q = []
    for i in range(n + 1):
        t = i / sm; j = min(len(P_) - 2, int(t)); u = t - j; p0, p1, p2, p3 = P_[max(0, j - 1)], P_[j], P_[j + 1], P_[min(len(P_) - 1, j + 2)]; Q.append((.5 * (2 * p1 + (p2 - p0) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (3 * p1 - p0 - 3 * p2 + p3) * u ** 3), lerp(rad[j], rad[j + 1], u)))
    bm = bmesh.new(); R = []; nv = V((0, 1, 0))
    for i, (p, r) in enumerate(Q):
        t = (Q[min(n, i + 1)][0] - Q[max(0, i - 1)][0]).normalized(); a = (nv - t * nv.dot(t)).normalized(); b = t.cross(a); nv = a; R.append([bm.verts.new(p + (a * math.cos(q) + b * math.sin(q)) * r) for q in (math.tau * k / seg for k in range(seg))])
    for p, q in zip(R, R[1:]):
        for k in range(seg): bm.faces.new((p[k], p[(k + 1) % seg], q[(k + 1) % seg], q[k]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c)
def gumtree(name, x, y, k=1.0, seed=0, flip=1, c=W):
    """ghost gum: pale leaning trunk, forked, leaves in flat cushions"""
    q = lambda *p: V((x + flip * p[0] * k, y + p[1] * k, p[2] * k)); r = lambda *a: [z * k for z in a]
    o = [tubep(name + "t", [q(0, 0, -.1), q(.04, 0, .5), q(.02, 0, 1.2), q(.20, 0, 2.0), q(.16, 0, 2.7)], r(.27, .20, .17, .14, .11), BARKM, c), tubep(name + "a", [q(.10, 0, 1.5), q(-.34, .05, 2.0), q(-.60, .05, 2.6)], r(.11, .085, .055), BARKM, c), tubep(name + "b", [q(.18, 0, 2.05), q(.62, -.05, 2.4), q(1.0, 0, 2.9)], r(.10, .075, .05), BARKM, c)]
    for t in o: T.uv_box(t, 1.0)
    for i, (a, z, s) in enumerate(((.3, .55, .10), (-.2, 1.05, .08), (.1, 1.62, .07))): e = T.ell(f"{name}k{i}", (s * k, .03 * k, s * 1.4 * k), (x + flip * (.03 + a * .12) * k, y - (.195 - z * .028) * k, z * k), BARKD, c="noline", seg=14, rings=8)
    for i, (dx, dy, dz, a, b) in enumerate(((-.70, 0, 2.95, .62, .36), (-.25, .2, 3.25, .60, .38), (.25, 0, 3.05, .66, .38), (.75, .1, 3.35, .62, .36), (1.2, 0, 3.05, .60, .36), (.35, -.1, 3.65, .60, .36), (-1.10, .1, 2.70, .36, .22), (1.62, 0, 2.82, .34, .2))): blob(f"{name}l{i}", (a * k, a * .8 * k, b * k), q(dx, dy, dz), GUM[(i + seed) % 3], c, seed * 11 + i)
def shack(x, y):
    """timber shack with a tin roof and a veranda, front to -y"""
    w, h, d = 2.5, 1.75, 2.0; m = MB(); m.box((w, d, h), (x, y + d / 2, h / 2)); m.tri([(x - w / 2, h), (x + w / 2, h), (x, h + .62)], y, y + d); m.obj("shk", WALL, W, 1.0)
    b = MB(); [b.box((.10, .10, 1.45), (x + s, y - .82, .72)) for s in (-1.25, -.42, .42, 1.25)]; b.box((w + .3, .10, .10), (x, y - .82, 1.46)); b.box((w + .3, .95, .12), (x, y - .45, .06)); b.box((.58, .06, 1.28), (x + .02, y - .02, .76)); b.obj("shp", POST, W, .8)
    T.box("shd", (.46, .08, 1.18), (x + .02, y - .03, .71), T.toon("so_door", "#ffffff", tex=P.planks("so_door", "#3f9fa8", "#1d5560", 3, size=512))); T.ell("shk_", (.03,) * 3, (x + .18, y - .09, .70), GOLD, c="noline", seg=10, rings=6)
    for s in (-.80, .84): f = MB(); f.box((.62, .07, .62), (x + s, y - .02, .98)); f.obj(f"wf{s}", tc("#f6ead2"), W); T.box(f"wg{s}", (.50, .08, .50), (x + s, y - .025, .98), T.flat("so_glass", "#4d7fb0")); g = MB(); g.box((.04, .10, .5), (x + s, y - .03, .98)); g.box((.5, .10, .04), (x + s, y - .03, .98)); g.obj(f"wx{s}", tc("#f6ead2"), "noline")
    def sheet(nm, p0, p1, L, n, mat):                       # corrugated tin: waves run along x, sheet spans p0..p1 in (y, z)
        bm = bmesh.new(); A = []
        for i in range(n * 4 + 1): dz = (0, .022, 0, -.022)[i % 4]; A.append([bm.verts.new((x - L / 2 + L * i / (n * 4), q[0], q[1] + dz + t)) for q, t in ((p0, 0), (p1, 0), (p1, -.03), (p0, -.03))])
        for a, b_ in zip(A, A[1:]): [bm.faces.new((a[j], b_[j], b_[(j + 1) % 4], a[(j + 1) % 4])) for j in range(4)]
        bm.faces.new(A[0]); bm.faces.new(A[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(nm, bm, mat, "noline", smooth=False); _hull(o, .022, taper=0.0)
    sheet("roofv", (y - 1.02, 1.50), (y + .04, 1.82), w + .5, 15, TIN); sheet("roof", (y - .10, 1.80), (y + d / 2, 2.52), w + .45, 15, TINR)
    for i in range(3): barrel(f"shb{i}", x + (-1.02, -.72, 1.0)[i], y - .60, s_=(.62, .5, .62)[i])
def tank(x, y, r=.62, h=1.05, z=.95):
    p = [(0, z + h + .16)]; n = 7
    for i in range(n): zz = z + h * (1 - i / n); p += [(r * 1.03, zz), (r * .985, zz - h / n * .5)]
    o = lathe("tank", p + [(r * 1.03, z), (0, z)], TIN, "noline", 40, smooth=True); o.location = (x, y, 0); _hull(o, .020, taper=0.0); m = MB()
    for sx in (-1, 1): [m.box((.13, .13, z), (x + sx * .42, y + sy * .42, z / 2)) for sy in (-1, 1)]
    m.box((1.35, 1.35, .10), (x, y, z - .04)); m.beam((x - .42, .1), (x + .42, z - .1), .07, .06, y - .42); m.beam((x + .42, .1), (x - .42, z - .1), .07, .06, y - .42); m.obj("tkst", POST, "noline", .8)
    rod("tkp", (x + r * .9, y - .3, z + .12), (x + r * .9 + .22, y - .3, z + .12), .035, STEEL_, c="noline"); T.ell("tkd", (.02, .02, .03), (x + r * .9 + .22, y - .3, z + .03), T.flat("so_drip", "#8fd8ff"), c="noline", seg=8, rings=6)
def windmill(x, y, h=4.0):
    m = MB(); w0, w1 = .55, .12
    for s in (-1, 1): [m.beam((x + s * w0, 0), (x + s * w1, h), .07, .07, y + t) for t in (-.22, .22)]
    for i in range(5): z = h * i / 5; a = lerp(w0, w1, i / 5); b = lerp(w0, w1, (i + 1) / 5); m.box((2 * a, .05, .05), (x, y - .22, z + .02)); m.beam((x - a, z), (x + b, z + h / 5), .04, .04, y - .23); m.beam((x + a, z), (x - b, z + h / 5), .04, .04, y - .23)
    m.obj("wmt", STEEL_, "noline"); e = _em("wheel"); e.location = (x, y - .55, h + .1); bm = bmesh.new()
    for i in range(16):
        a = math.tau * i / 16; f = lambda r, u, yy: bm.verts.new((r * math.sin(a) + u * math.cos(a), yy, r * math.cos(a) - u * math.sin(a))); q = [f(.22, -.035, .03), f(.22, .035, -.03), f(.86, .115, -.06), f(.86, -.115, .06)]; bm.faces.new(q).material_index = i % 2
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.015); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("wmb", bm, [TIN, TINR], "noline", smooth=False); o.parent = e; _hull(o, .014, taper=0.0)
    for r in (.30, .70): t = torus(f"wmr{r}", r, .018, (0, .02, 0), (math.pi / 2, 0, 0), STEEL_, c="noline", seg=40, rs=6); t.parent = e
    c = _cyl("wmc", .10, .16, (0, 0, 0), TINR, (math.pi / 2, 0, 0)); c.parent = e; _hull(c, .012, taper=0.0); rod("wmx", (x, y - .5, h + .1), (x, y + .9, h + .1), .04, STEEL_); v = MB(); v.tri([(0, 0), (0, 0), (0, 0)], 0, 0); v.bm.free()
    t = T.box("wmv", (.03, .75, .5), (x, y + 1.0, h + .1), TINR); return e
def galah(name, x, y, z, yaw=0.0, k=1.0):
    """little pink and grey parrot"""
    r = _em(name); g = soft("so_gg", "#a9b2c8", shade=(.62, .60, .82), lo=0, hi=1.2); p = soft("so_gp", "#ff6f91", shade=(.74, .50, .70), lo=0, hi=1.2); hd = _em(name + "_hd"); hd.location = (0, -.02, .20); hd.parent = r
    for i, (rad, loc, m, par, rx) in enumerate((((.075, .075, .11), (0, 0, .10), p, r, -.25), ((.085, .07, .10), (0, .035, .10), g, r, -.25), ((.03, .10, .02), (0, .13, .0), g, r, -.7), ((.062, .062, .06), (0, 0, .02), p, hd, 0), ((.05, .055, .045), (0, .015, .065), soft("so_gc", "#ffd3dc"), hd, -.3), ((.02, .03, .024), (0, -.062, .01), soft("so_gb", "#fff0d0"), hd, .5))):
        o = T.ell(f"{name}{i}", rad, loc, m, c="noline", seg=18, rings=12); o.rotation_euler = (rx, 0, 0); o.parent = par; _hull(o, .008, taper=0.0)
    for s in (-1, 1): o = T.ell(f"{name}e{s}", (.008, .012, .013), (s * .040, -.046, .032), INKM, c="noline", seg=8, rings=6); o.parent = hd; rod(f"{name}l{s}", (0, 0, 0), (0, 0, 1), 1, INKM, c="noline").parent = r; T.stick(bpy.data.objects[f"{name}l{s}"], (s * .03, 0, 0), (s * .03, 0, -.03), .009)
    r.location = (x, y, z + .03); r.rotation_euler = (0, 0, yaw); r.scale = (k,) * 3; return hd
X3 = 5.2                                  # the second place: in front of the shack
g = T.box("gnd", (60, 44, .1), (2, 12, -.05), RED_, c="noline"); T.uv_box(g, 2.8); T.box("gndf", (400, 220, .1), (0, 140, -.09), tc("#e8764a"), c=FAR)
def mesa(name, x, y, w, h, seed, sy=.5):
    """the big red rock on the horizon: round shoulders, soft vertical furrows"""
    o = lathe(name, [(w * 1.16, -1), (w * 1.06, h * .16), (w, h * .5), (w * .93, h * .78), (w * .80, h * .93), (w * .5, h), (0, h * 1.02)], T.toon("so_mesa", "#e2573c", shadow=(.60, .44, .80), ao=False), FAR, 72, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .022 * math.sin(a * 17 + seed) + .05 * math.sin(a * 3 + seed); v.co.x *= k; v.co.y *= k * sy; v.co.z *= 1 + .06 * math.sin(a * 2 + seed)
    o.location = (x, y, 0)
mesa("mesa0", 4, 62, 13, 4.8, 1); mesa("mesa1", -30, 70, 9, 5, 4); mesa("mesa2", 36, 74, 12, 4.6, 2)
for i in range(12): T.ell(f"hill{i}", (13, 4, 2.2 + (i % 3) * .7), (-70 + 14 * i, 92, -.3), tc(("#a86ac0", "#b878c4")[i % 2]), c=FAR, seg=24, rings=10)
for i, a in enumerate(((-13, 100, 27, 5), (15, 110, 36, 6), (-26, 110, 44, 7), (34, 105, 25, 6), (2, 120, 52, 8), (52, 110, 40, 7))): cloud(f"cl{i}", *a, 310 + i)
CLM = soft("so_cl", "#ffffff", shade=(.80, .87, 1.0), lo=-.1, hi=.75)
for o in bpy.data.objects:
    if o.name.startswith("cl") and o.type == "MESH" and o.name[2].isdigit(): o.data.materials[0] = CLM
gumtree("gt0", -5.6, 34, .85, 1); gumtree("gt4", 5.6, 27, .85, 3, -1); gumtree("gt2", X3 - 2.75, 9.6, 1.25, 5); gumtree("gt1", 11.6, 11.5, 1.35, 2, -1); gumtree("gt3", -10.5, 38, 1.1, 6, 1, FAR); GT2 = [o for o in bpy.data.objects if o.name.startswith("gt2")]
for i in range(26): rb_ = random.Random(i + 40); q = rb_.uniform(.35, .8); blob(f"bush{i}", (q * 1.3, q, q * .8), (rb_.uniform(-9, 17), rb_.uniform(13, 34), q * .35), GUM[i % 3], FAR, i + 60, seg=14, rings=9)
shack(X3 + 1.15, 6.4); tank(X3 - 1.25, 6.6); WHEEL = windmill(X3 - .55, 10.5, 4.3)
fm = MB(); FX = [-3.0 + 1.35 * i for i in range(8)]
for i, x in enumerate(FX): fm.box((.11, .11, .95), (x, 3.35 + .05 * (i % 2), .44))
fm.obj("fence", POST, W, .8); [rod(f"fw{i}{z}", (a, 3.30, z), (b, 3.30, z), .010, STEEL_, c="noline") for i, (a, b) in enumerate(zip(FX, FX[1:])) for z in (.42, .76)]
GH = galah("gal", FX[2], 3.36, .915, .25, 1.35); GH2 = galah("gam", X3 - 1.10, 6.45, 2.13, -.3, 1.5)
for i, (x, y, h) in enumerate(((1.75, 5.6, 1.15), (-3.3, 7.5, 1.4), (9.5, 8.8, 1.0))): lathe(f"tm{i}", [(0, h), (.08, h * .97), (.16, h * .8), (.20, h * .6), (.28, h * .35), (.33, h * .15), (.42, 0), (0, 0)], RK[1], W, 11).location = (x, y, 0)
for i, (x, y, r) in enumerate(((1.35, 2.55, .30), (1.75, 2.75, .20), (-1.45, 2.3, .22), (-3.0, 5.6, .5), (3.6, 5.4, .45), (X3 - 1.75, 2.6, .30), (X3 - 1.35, 2.8, .18), (X3 + 1.9, 2.2, .28), (X3 + 2.5, 3.8, .5))): rockb(f"rb{i}", x, y, (r * 1.2, r, r * .85), i + 5, z=r * .35)
for i, (x, y, s) in enumerate(((1.25, 1.95, .36), (-1.35, 1.75, .30), (-.45, 3.0, .40), (.75, 4.4, .45), (-2.5, 3.1, .42), (2.4, 3.6, .42), (-1.15, -1.62, .30), (1.22, -1.75, .26), (X3 - 1.35, 1.4, .32), (X3 + 1.45, 1.5, .34), (X3 - .5, 4.4, .42), (X3 + .9, 4.2, .40), (X3 - 1.0, -1.45, .30), (X3 + 1.05, -1.25, .28), (X3 + 2.4, 5.0, .4), (X3 - .74, -2.45, .36), (X3 + .72, -2.30, .30), (X3 + .42, -2.75, .20), (X3 + 1.75, -1.55, .30), (X3 + 2.75, -1.30, .26), (X3 + 2.35, -2.45, .30), (-.78, -1.72, .32), (.80, -1.62, .26))): spinifex(f"sf{i}", x, y, s, i)
rr = random.Random(5)
for i in range(46):
    x, y, q = rr.uniform(-2.4, X3 + 2.4), rr.uniform(-2.2, 4.2), rr.uniform(.02, .06)
    if math.hypot(x, y) < 1.35 or (abs(y - .2) < .8 and X3 - 1.5 < x): continue
    rockb(f"pb{i}", x, y, (q * 1.2, q, q * .8), i, "noline", q * .3)
for i, (x, y) in enumerate(((-.95, -1.75), (.98, -1.35), (1.45, .9), (-1.5, .7), (X3 + .55, -1.55), (X3 - .55, -1.75), (X3 - 1.65, .5))):     # desert flowers
    for j in range(5): a = j * 2.4 + i; p = V((x + .09 * math.cos(a), y + .09 * math.sin(a), .10 + .03 * (j % 3))); rod(f"fs{i}{j}", (x, y, 0), p, .006, tc("#6f9a44"), c="noline"); o = T.ell(f"fl{i}{j}", (.036, .036, .026), p, soft("so_fl" + str(i % 2), ("#ff3f5e", "#ffd23f")[i % 2]), c="noline", seg=10, rings=6); _hull(o, .005, taper=0.0)

# ================================================================ kangaroo
def _bell(loc, rad, rx=0.0, seg=24, rings=14):
    b = T.bm_sphere(1, seg, rings); R = Matrix.Rotation(rx, 3, "X")
    for v in b.verts: v.co = R @ V((v.co.x * rad[0], v.co.y * rad[1], v.co.z * rad[2])) + V(loc)
    return b
def _tube(a, b, r0, r1, seg=16):
    a, b = V(a), V(b); q = T.bm_cyl(r0, (b - a).length, seg, r1); bmesh.ops.transform(q, matrix=Matrix.Translation((a + b) / 2) @ (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4(), verts=q.verts[:]); return q
def melt(name, bms, mat, vox=.014, it=10):
    """several bodies melted into one smooth skin"""
    b = bmesh.new()
    for q in bms: me = bpy.data.meshes.new("t"); q.to_mesh(me); q.free(); b.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj(name, b, mat, "noline"); m = o.modifiers.new("v", "REMESH"); m.mode = "VOXEL"; m.voxel_size = vox; m.use_smooth_shade = True; s = o.modifiers.new("s", "SMOOTH"); s.iterations = it; s.factor = .5
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    if not me.materials: me.materials.append(mat)
    return o
def bvh(o): b = bmesh.new(); b.from_mesh(o.data); t = BVHTree.FromBMesh(b); b.free(); return t
class Face:
    """kangaroo head, root at the top of the neck, looks to -y"""
    def __init__(s, n, k=1.0, vox=.012):
        s.root = _em(n); s.root.scale = (k, k, k); s.ears = []; s.eyes = []; s.pup = []; s.brow = []; s.lid = []
        h = melt(n + "_h", [_bell((0, 0, .15), (.150, .150, .145)), _bell((0, -.17, .085), (.092, .125, .078), .12), _bell((0, -.06, .09), (.125, .13, .10))], FUR, vox); h.parent = s.root; _hull(h, .011, taper=.3); bv = bvh(h); fy = lambda x, z: (bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0] or V((0, -.1, 0))).y
        b = T.ell(n + "_mz", (.078, .085, .050), (0, -.222, .058), BELLY, c="noline", seg=24, rings=14); b.parent = s.root
        o = T.ell(n + "_n", (.046, .032, .032), (0, -.292, .118), BLKG, c="noline", seg=20, rings=12); o.parent = s.root
        P_ = [V((x, fy(x, .062 - .018 * math.cos(x * 34)) - .003, .062 - .018 * math.cos(x * 34))) for x in [(-.062 + .0124 * i) for i in range(11)]]; b2 = bvh(b)
        P_ = [V((p.x, min(p.y, (b2.ray_cast(V((p.x, -.8, p.z - .058)), V((0, 1, 0)))[0] or V((0, 9, 0))).y - .222 - .002), p.z)) for p in P_]
        for i, (a, c) in enumerate(zip(P_, P_[1:])): rod(f"{n}_m{i}", a, c, .0055, INKM, c="noline").parent = s.root
        rod(n + "_mm", V((0, -.306, .092)), P_[5], .005, INKM, c="noline").parent = s.root
        for sx in (-1, 1):
            e = _em(f"{n}_e{sx}"); e.location = (sx * .068, fy(sx * .068, .185) + .012, .188); e.parent = s.root; w = T.ell(f"{n}_ew{sx}", (.050, .030, .062), (0, 0, 0), WHT, c="noline", seg=22, rings=14); w.parent = e; _hull(w, .009, taper=0.0); p = T.ell(f"{n}_ep{sx}", (.023, .014, .032), (0, -.024, 0), INKM, c="noline", seg=16, rings=10); p.parent = e; q = T.ell(f"{n}_eg{sx}", (.007, .005, .009), (-.007, -.013, .013), WHT, c="noline", seg=8, rings=6); q.parent = p; s.eyes.append(e); s.pup.append(p); l_ = T.ell(f"{n}_el{sx}", (.048, .012, .008), e.location + V((0, -.020, -.012)), INKM, c="noline", seg=14, rings=8); l_.parent = s.root; s.lid.append(l_)
            bw = _em(f"{n}_b{sx}"); bw.location = (sx * .070, fy(sx * .070, .262) - .008, .268); bw.parent = s.root; r_ = T.ell(f"{n}_br{sx}", (.040, .010, .010), (0, 0, 0), INKM, c="noline", seg=14, rings=8); r_.parent = bw; s.brow.append(bw)
            er = _em(f"{n}_er{sx}"); er.location = (sx * .036, .035, .255); er.parent = s.root; s.ears.append((er, sx)); a = T.ell(f"{n}_ea{sx}", (.056, .026, .135), (0, 0, .115), FUR, c="noline", seg=20, rings=14); a.parent = er; _hull(a, .010, taper=0.0); i_ = T.ell(f"{n}_ei{sx}", (.034, .012, .100), (0, -.018, .115), PINK, c="noline", seg=18, rings=12); i_.parent = er
    def set(s, look=0.0, up=0.0, blink=0, brow=0.0, ear=0.0, sad=0.0, yaw=0.0, nod=0.0, tilt=0.0):
        s.root.rotation_euler = (nod, tilt, yaw)
        for e, p, b, sx in zip(s.eyes, s.pup, s.brow, (-1, 1)): e.scale = (1, 1, 1) if not blink else (.01,) * 3; p.location = (look * .020, -.024 + .004 * abs(look), up * .022); b.location.z = .268 + brow * .03 + (.016 * brow if sx > 0 else 0); b.rotation_euler = (0, sx * (-.16 + .5 * sad), 0)
        for l_ in s.lid: l_.scale = (1, 1, 1) if blink else (0, 0, 0)
        for e, sx in s.ears: e.rotation_euler = (-.05, sx * (.30 + ear * (1 if sx > 0 else .5)), sx * .15)
def capsule(n, L, r0, r1, m=FUR):
    o = melt(n, [_bell((0, 0, 0), (r0,) * 3), _tube((0, 0, 0), (0, 0, L), r0, r1), _bell((0, 0, L), (r1,) * 3)], m, .010, 3); _hull(o, .010, taper=0.0); return o
class Roo:
    UL, FL = .20, .23
    def __init__(s, n="roo"):
        s.root = _em(n); s.body = _em(n + "_bd"); s.body.parent = s.root
        b = melt(n + "_b", [_bell((0, .06, .46), (.245, .225, .30)), _bell((0, .02, .74), (.165, .150, .20)), _tube((0, .03, .78), (0, -.01, 1.04), .13, .078), _bell((-.20, .05, .30), (.125, .20, .20), -.2), _bell((.20, .05, .30), (.125, .20, .20), -.2),
            _tube((0, .20, .34), (-.16, .46, .13), .13, .095), _tube((-.16, .46, .13), (-.42, .62, .065), .095, .060), _tube((-.42, .62, .065), (-.70, .60, .075), .060, .036), _bell((-.16, .46, .13), (.095,) * 3), _bell((-.42, .62, .065), (.060,) * 3), _bell((-.70, .60, .075), (.036,) * 3)], FUR, .016, 12); b.parent = s.body; _hull(b, .013, taper=.3)
        bv = bvh(b); fr = lambda x, z: (bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0] or V((0, 0, 0))).y; rows = []
        for i in range(19): z = lerp(.98, .27, i / 18); t = -1 + 2 * i / 18; w = (.055 + .085 * i / 18) * max(.02, 1 - abs(t) ** 3.2) ** .5; rows.append((-w, w, z))
        o = patch(n + "_bl", rows, fr, .005, BELLY, n=12); o.parent = s.body
        for sx in (-1, 1): f = melt(f"{n}_f{sx}", [_bell((0, .06, .055), (.060, .085, .055)), _tube((0, .05, .05), (0, -.24, .036), .052, .046), _bell((0, -.25, .036), (.056, .075, .036))], FUR, .011, 5); f.location = (sx * .195, .0, 0); f.rotation_euler = (0, 0, sx * .16); f.parent = s.root; _hull(f, .010, taper=0.0)
        s.j = _em(n + "_j"); s.j.parent = s.body; s.jf = Face(n + "y", .50, .013); s.jf.root.parent = s.j; s.jp = []
        for sx in (-1, 1): p = T.ell(f"{n}_jp{sx}", (.022, .020, .030), (sx * .095, -.335, .535), FURD, c="noline", seg=12, rings=8); p.parent = s.body; _hull(p, .007, taper=0.0); s.jp.append(p)
        pc = V((0, -.185, .515)); bm = bmesh.new(); R = []; N = 40; M = 12                          # pouch: half open bag on the belly
        for j in range(M + 1): a = math.pi / 2 * j / M; R.append([bm.verts.new((.158 * math.cos(a) * math.cos(math.tau * i / N), .135 * math.cos(a) * math.sin(math.tau * i / N), -.175 * math.sin(a) + .010 * math.cos(math.tau * i / N * 2) * math.cos(a))) for i in range(N)])
        for p, q in zip(R, R[1:]): [bm.faces.new((p[i], p[(i + 1) % N], q[(i + 1) % N], q[i])) for i in range(N)]
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); p = T.mesh_obj(n + "_pc", bm, FUR, "noline"); p.location = pc; p.parent = s.body; _hull(p, .010, taper=0.0)
        d = _cyl(n + "_pd", .148, .01, pc + V((0, 0, -.03)), T.flat("so_dark", "#5a2f34")); d.scale.y = .85; d.parent = s.body
        s.hd = Face(n + "h"); s.hd.root.location = (0, -.015, 1.00); s.hd.root.parent = s.body; s.arm = {}
        for k in "LR": u, l = capsule(f"{n}_u{k}", s.UL, .052, .040), capsule(f"{n}_l{k}", s.FL, .040, .028); h = T.ell(f"{n}_p{k}", (.034, .030, .046), (0, 0, s.FL + .025), FURD, c="noline", seg=16, rings=10); h.parent = l; _hull(h, .009, taper=0.0); u.parent = l.parent = s.body; s.arm[k] = (u, l)
        # wristwatch on the left arm: a tiny clock of the southern kind
        s.w = Dial(n + "_wt", .080, None, mirror=True, depth=.022, rim=GOLD); s.w.root.parent = s.arm["R"][1]; s.w.root.location = (0, -.050, s.FL * .72)
        t = torus(n + "_ws", .037, .013, (0, 0, s.FL * .72), (0, 0, 0), soft("so_strap", "#2f8fd0"), c="noline", seg=20, rs=8); t.parent = s.arm["R"][1]; _hull(t, .005, taper=0.0)
    def pose(s, x, y, yaw=0.0, z=0.0, lean=0.0, armL=None, armR=None, joey=0.0, sq=0.0, face=None, jface=None, roll=None):
        s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, D2(yaw)); s.body.rotation_euler = (lean, 0, 0); s.body.scale = (1 + sq * .5, 1 + sq * .5, 1 - sq)
        for k, sx, t in (("L", 1, armL), ("R", -1, armR)):
            sh = V((sx * .145, -.055, .84)); t = V(t or (sx * .125, -.27, .74)); e, t = Char.ik(sh, t, s.UL, s.FL, sh + V((sx * .5, .1, -.5))); u, l = s.arm[k]
            for o, a, b in ((u, sh, e), (l, e, t)):
                d = (b - a).normalized(); o.location = a; o.rotation_mode = "QUATERNION"; fw = V((0, -1, .35)); yv = -(fw - d * fw.dot(d)).normalized(); xv = yv.cross(d); o.rotation_quaternion = Matrix((xv, yv, d)).transposed().to_quaternion()
        s.j.location = (0, -.215, lerp(.30, .545, joey)); s.hd.set(**(face or {})); s.jf.set(**(jface or {})); hide([s.j], joey < .05)
        for p, sx in zip(s.jp, (-1, 1)): k = ss((joey - .75) / .25); p.scale = (k,) * 3; p.hide_render = k < .05
    def show(s, on): hide([s.root], not on)

# ================================================================ cast and props
RR = .90; RG = ranger("rg"); ROO = Roo(); ST = Stick("sk", h=.80, r=.036); ST.ring(R=RR, n=12, k=.074); SUN_ = Sun("sun", .27)
DR = .66; DO = DR * 1.087; DL = Dial("big", DR, "arabic", mirror=True, rim=BRS); DX = X3 + .14; DUST = puffs(9)
rockb("step", DX + .02, .50, (.38, .30, .62), 3, z=0.0, m=RK[1], flat=.58); STEPZ = .58; rockb("chock", DX - .42, -.02, (.16, .15, .15), 6, z=.04, m=RK[2])
PING = [star(f"pg{i}", "#fff3b0") for i in range(5)]
for o in PING: _hull(o, .10, taper=0.0)
def flat_mesh(name, col):
    me = bpy.data.meshes.new(name); me.materials.append(T.flat("ar" + col[1:], col, 1.0 if col == INK else 1.25)); o = bpy.data.objects.new(name, me); T.link(o, "noline"); o.visible_shadow = False; return o
class ArcArrow:
    """thick curved arrow that grows; at(a, r) maps angle and radius to world. Outline and drop underlay are part of it"""
    def __init__(s, name, col="#ffd428"): s.a = flat_mesh(name + "o", INK); s.b = flat_mesh(name + "c", col); s.o = [s.a, s.b]
    def set(s, at, r, w, a0, a1, k=1.0, e=.022, lift=(.0, .004)):
        on = abs(a1 - a0) > .10 and k > .02
        for o in s.o: o.hide_render = not on
        if not on: return
        sg = 1 if a1 > a0 else -1; hl = min(3.0 * w / r, abs(a1 - a0) * .8); w = w * k
        for o, g, l in ((s.a, e, lift[0]), (s.b, 0, lift[1])):
            b = a1 - sg * hl; n = 40; vs = []; fs = []; s0 = a0 - sg * g / r
            for i in range(n + 1): a = lerp(s0, b, i / n); vs += [at(a, r - w / 2 - g, l), at(a, r + w / 2 + g, l)]
            fs = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]; m = len(vs); hw = w * 1.25; n2 = 10
            for i in range(n2 + 1): u = i / n2; a = lerp(b - sg * g / r, a1 + sg * 1.9 * g / r, u); q = (hw + g * 1.9) * (1 - u); vs += [at(a, r - q, l + .001), at(a, r + q, l + .001)]
            fs += [(m + 2 * i, m + 2 * i + 1, m + 2 * i + 3, m + 2 * i + 2) for i in range(n2)]; me = o.data; mt = me.materials[0]; me.clear_geometry(); me.from_pydata([tuple(v) for v in vs], [], fs); me.update()
            if not me.materials: me.materials.append(mt)
AG, AD = ArcArrow("ag"), ArcArrow("ad")
ground = lambda a, r, l: V((math.sin(a) * r, math.cos(a) * r, .020 + l))
dialat = lambda a, r, l: V((DX, 0, DO)) + V((math.sin(a) * r, -.085 - l, math.cos(a) * r))

LZ = _em("lz"); LZH = _em("lzh"); LZH.parent = LZ; LZH.location = (-.20, 0, .055); _lm = soft("so_liz", "#4fb6a0", shade=(.52, .52, .74), lo=0, hi=1.2)
o = melt("lzb", [_bell((0, 0, .055), (.17, .075, .052)), _tube((.12, 0, .05), (.32, .06, .03), .055, .030), _tube((.32, .06, .03), (.46, .02, .02), .030, .012)] + [_tube((sx * .10, sy * .04, .05), (sx * .13 + .02, sy * .12, .012), .022, .016) for sx in (-1, 1) for sy in (-1, 1)], _lm, .009, 5); o.parent = LZ; _hull(o, .010, taper=0.0)
o = melt("lzhd", [_bell((-.03, 0, .015), (.075, .062, .046)), _bell((-.09, 0, .005), (.045, .045, .030))], _lm, .008, 4); o.parent = LZH; _hull(o, .010, taper=0.0)
for sy in (-1, 1): o = T.ell(f"lze{sy}", (.012, .010, .014), (-.052, sy * .052, .038), INKM, c="noline", seg=10, rings=6); o.parent = LZH
for i in range(5): o = T.ell(f"lzs{i}", (.017, .030, .012), (-.11 + .055 * i, 0, .100 - .006 * abs(i - 2)), soft("so_lizs", "#ffd23f"), c="noline", seg=10, rings=6); o.parent = LZ
rockb("lzr", X3 + .52, -1.05, (.42, .24, .13), 9, m=RK[3], z=.0, flat=.10); LZ.location = (X3 + .55, -1.10, .095); LZ.rotation_euler = (0, 0, .25)
rockb("fg2", X3 - .40, -2.55, (.17, .13, .09), 14, m=RK[1], z=.02); rockb("fg3", X3 + .50, -2.05, (.13, .11, .08), 15, m=RK[0], z=.02); rockb("fg5", X3 + 2.15, -1.25, (.24, .18, .13), 17, m=RK[0], z=.02); rockb("fg6", X3 + 1.55, -2.35, (.16, .12, .09), 18, m=RK[2], z=.02); rockb("fg4", .56, -1.62, (.10, .08, .06), 16, m=RK[2], z=.01); rockb("fg0", X3 - .78, -1.35, (.26, .20, .15), 12, m=RK[0], z=.03); rockb("fg1", X3 - .52, -1.48, (.13, .11, .09), 13, m=RK[2], z=.02)
# ================================================================ first place: sun, stick, shadow
def sun_az(f):
    """compass angle of the sun seen from the stick: east (right, +) over north (0) to west (left, -)"""
    if f < SUN0: return lerp(98, 88, ss((f - F0) / (SUN0 - F0)))
    u = max(0, min(1, (f - SUN0) / (SUN1 - SUN0))); return lerp(88, -92, .35 * ss(u) + .65 * u)
def in_sky(x, y, v):
    """height above the point (x, y) that shows up at v of the picture height (0 = top edge), so the sun stays in the sky while the camera moves"""
    m = cam.matrix_world; R = m.to_3x3(); k = (1 - 2 * v) * 12 / cam.data.lens; o = m.translation; u, b = R.col[1], R.col[2]; h = V((x, y, 0)) - V((o.x, o.y, 0))
    return V((x, y, o.z + (-k * h.dot(b) - h.dot(u)) / (u.z + k * b.z)))          # solve (h + z).u = k * -(h + z).b
def shot_sun(f):
    az = D2(sun_az(f)); el = max(0, math.cos(az)); R_ = 1 / math.sqrt((math.sin(az) / lerp(1.9, .78, ss((f - SOUTH + 12) / 16))) ** 2 + (math.cos(az) / 1.6) ** 2); SUN_.root.location = in_sky(R_ * math.sin(az), R_ * math.cos(az), lerp(.17, .108, ss((f - CRANE) / 24)) - .012 * el); SUN_.spin(f); SUN_.root.rotation_euler = (cam.location - SUN_.root.location).to_track_quat("-Y", "Z").to_euler()
    a = az + math.pi; ST.set(a, lerp(.80, .52, el)); st = D2(88) + math.pi
    AG.set(ground, 1.045, .110, st, a - .02, ss((f - ARR) / 5) if f >= ARR else 0)
    side = math.sin(az)                                      # + sun right, - sun left
    t0 = ss((f - SOUTH + 5) / 8); t1 = ss((f - CRANE - 4) / 9); t2 = ss((f - BACK + 6) / 7)
    RG.at(.70, .98, -12); whisper = ss((f - HERE + 4) / 7) * (1 - t0)
    ex = "smile" if f < HERE - 2 else "grin" if f < SOUTH - 5 else "smile" if f < CRANE + 5 else "skeptical" if f < SHADOW + 10 else "shock" if f < BACK - 3 else "confused"
    rL = wp(RG, (.18, -.02, .53)); up = wp(RG, (.36, -.10, 1.10 + .015 * math.sin(f * .5))); aR = rL and wp(RG, (-.18, -.02, .53)).lerp(wp(RG, (-.265, -.24, 1.02)), whisper).lerp(wp(RG, (-.27, -.24, .70)) + V((-.07 * side, 0, 0)), t1)
    scr = V((.014 * math.sin(f * 1.5), 0, .028 * math.sin(f * 1.5))); aL = rL.lerp(up, t0 * (1 - t1)).lerp(wp(RG, (.31, -.20, 1.10)) + scr, t2)
    RG.pose(f, ex, armL=aL, armR=aR, lean=.16 * whisper + .06 * t1, head_yaw=.30 * side * t0 * (1 - t1) - .15 * t1, head_nod=.05 * whisper - .02 * t1 - .08 * t0 * (1 - t1), head_tilt=-.08 * whisper + .14 * t2 + .02 * t2 * math.sin(f * 1.5), look=(1 if side > .35 else -1 if side < -.35 else 0) if SOUTH - 3 < f < CRANE + 5 else -1 if t1 > .5 else 0)
    j = k1(f, (FUNNY - 3, 0), (FUNNY + 5, 1.08), (FUNNY + 8, 1)); hop = bell(f, FUNNY - 6, FUNNY + 4)
    ROO.pose(-.66, 1.24, 20, .07 * hop, sq=.05 * hop, joey=j, face=dict(look=side * t0 if t1 < .5 else side * .6 + .3, up=.6 * t0 * (1 - t1) - .8 * t1, blink=f % 71 in (4, 5, 6), brow=.5 * t0 + .5 * t2, ear=.2 * math.sin(f * .2), yaw=.35 * side * t0 * (1 - .5 * t1) - .2 * (1 - t0), nod=.12 * t1 - .08 * t0 * (1 - t1), tilt=-.20 * t2 + .06 * math.sin(f * .09)),
        jface=dict(look=side * t0, up=.6 * t0 - t1, yaw=.4 * side * t0, nod=.20 * t1, tilt=.26 * t2, blink=(f + 30) % 63 in (1, 2, 3)))

# ================================================================ second place: the clock that runs the other way
GAP = DO + .24
WK = Walk([(DX + 2.05 + GAP, .05), (DX + GAP, .05)], CUT2 - 6, STOP, stride=.30)
def clock_hands(f): return 10.13 + (f - F0) * .0006 + (max(0, f - SLAP) * .036 * ss((f - SLAP) / 6) if f > SLAP else 0)
def dust(f, f0, c, r=.30, life=16):
    for i, o in enumerate(DUST):
        u = (f - f0 - (i % 3)) / life
        if not 0 < u < 1: o.scale = (0, 0, 0); continue
        a = math.pi * (i + .5) / 9; o.location = V(c) + V((math.cos(a) * r * 1.7 * eo(u, 3), -.12 - .02 * i, .05 + math.sin(a) * r * .55 * eo(u, 2))); k = .15 * min(1, u * 6 + .3) * (1 - u) ** .8; o.scale = (k,) * 3; o.rotation_euler = (0, i, 0)
def shot_roll(f):
    b = ring_(f, STOP, .045, .8, 5); x = WK.pos(WK.dist(f)).x - GAP; DL.root.location = (x, 0, DO); DL.root.rotation_euler = (0, (x - DX) / DO + b, 0); DL.time(clock_hands(f)); t = ss((f - STOP - 1) / 6)
    hz = lambda z: V((x + math.sqrt(max(0, DO ** 2 - (z - DO) ** 2)) + .015, .05, z)); wk = f < STOP + 2
    RG.at(DX + GAP, .05, -90); ha, hb = hz(.86) + V((0, -.03, 0)), hz(1.00) + V((0, .06, 0))
    kw = dict(expr="nervous" if f < STOP - 8 else "pained" if f < STOP + 3 else "grin", head_yaw=.55 + .15 * t)
    if f < STOP + 1: WK.go(RG, f, armL=ha, armR=hb, **kw)
    else: RG.at(DX + GAP, .05, -90 + 52 * t); kw["head_yaw"] = .55 * (1 - .5 * t); RG.pose(f, armL=ha.lerp(wp(RG, (.24, -.12, .62)), t), armR=hb.lerp(V((DX + .62, -.02, DO + .40)), t), **kw)
    h = bell(f, STOP - 1, STOP + 8); lk = max(-.2, min(1, (x - DX + .6) / 1.2))
    ROO.pose(X3 - .86, .05, 18, .16 * h, sq=.06 * math.sin(max(0, min(1, (f - STOP - 8) / 6)) * math.pi), joey=1 - .75 * bell(f, STOP - 2, STOP + 16), armL=None if h < .1 else (.26, -.20, .92), armR=None if h < .1 else (-.26, -.20, .92),
        face=dict(look=lk, yaw=.30 * lk + .1, brow=.9 * ss((f - CUT2 - 6) / 6), ear=.5 * h, tilt=.05 * math.sin(f * .15), blink=f % 71 in (4, 5, 6)), jface=dict(look=lk, yaw=.4 * lk, brow=.6, ear=.4 * h))
    dust(f, STOP, (DX - .30, -.05, .0))
def shot_clock(f):
    s = f - SLAP; sh = ring_(f, SLAP, .035, 1.5, 4); DL.root.location = (DX, 0, DO); DL.root.rotation_euler = (0, sh, 0); DL.time(clock_hands(f)); hh = clock_hands(f)
    top = lambda dx, dy=.03: V((DX + dx, dy, DO + math.sqrt(DO ** 2 - dx * dx) + .025)); RG.at(DX + .0, .40, 0, STEPZ); pt = ss((f - YOURS + 5) / 5) * (1 - ss((f - SLAP) / 6))
    aR = kv(f, (SLAP - 9, top(-.27)), (SLAP - 4, top(-.30) + V((-.04, 0, .30))), (SLAP, top(-.27)), (SLAP + 60, top(-.27))) if f > SLAP - 9 else top(-.27)
    aL = top(.27).lerp(wp(RG, (.35, -.14, 1.10 + .02 * math.sin(f * .7))), pt); lg = bell(f, SLAP + 4, SLAP + 60)
    RG.pose(f, "smug" if f < YOURS + 3 else "grin" if f < SLAP + 5 else "laugh", armL=aL, armR=aR, lean=.16, head_tilt=.06 * math.sin(f * .16) - .08 * pt, head_yaw=-.10, bob=.012 * abs(math.sin(f * .42)) if f > SLAP + 5 else 0, breathe=f <= SLAP + 5)
    c = ss((f - CHECK) / 7); tl = ss((f - TILT) / 6); tap = .5 + .5 * math.sin((f - CHECK) * .8)
    ROO.w.time(3 + max(0, s) * .036); aRw = V((-.125, -.27, .74)).lerp(V((-.215, -.28, 1.00 + .012 * tap)), c * (1 - .25 * tl)); aLw = V((.125, -.27, .72))
    ROO.pose(X3 - .78, -.26, 12, 0, sq=.03 * bell(f, SLAP, SLAP + 7), joey=1, armR=aRw, armL=aLw, face=dict(look=lerp(1, -1, c) + 1.6 * tl, up=.4 - .9 * c + .9 * tl, yaw=lerp(.42, -.30, c) + .40 * tl, nod=.12 * c * (1 - .8 * tl), brow=.4 + .6 * c, tilt=-.32 * tl + .04 * math.sin(f * .12), ear=.35 * bell(f, SLAP, SLAP + 9), sad=.5 * c * (1 - tl), blink=f % 71 in (4, 5, 6) and f < TILT),
        jface=dict(look=.9, up=.6, yaw=.45, tilt=.36 * tl, brow=.7, ear=.3 * bell(f, SLAP + 2, SLAP + 11)))
    g = ss((f - RUN + 5) / 13); AD.set(dialat, DR * 1.24, .105, D2(138), D2(138) - D2(104) * g - .12 * math.sin(max(0, f - RUN - 8) * .22) * .5, min(1, (f - RUN + 5) / 4) if f >= RUN - 4 else 0, lift=(0, .006))
    for i, o in enumerate(PING):
        u = (f - SLAP) / 9; a = -1.25 + .19 * i; k = .075 * math.sin(math.pi * u) if 0 < u < 1 else 0; o.scale = (k,) * 3; o.location = V((DX, -.12, DO)) + V((math.sin(a), 0, math.cos(a))) * (DO + .10 + .20 * eo(max(0, u), 2)); o.rotation_euler = (0, i + f * .1, 0)

# ================================================================ cameras
HR, HK = lambda: head(RG), lambda: ROO.hd.root.matrix_world.translation
CAMS = [(F0, 0, CRANE + 14, (-.08, -4.35, 1.42), (.0, .3, 1.08), 47, (.06, -4.25, 1.50), (.0, .3, 1.08), 47, 0, 4.5, HR, .25),
        (CRANE, 26, CUT2, (.05, -5.16, 1.92), (.03, .22, .72), 47, (.05, -5.02, 1.98), (.03, .20, .78), 47, 0, 5.0, V((0, .2, .5)), .2),
        None,
        (CUT3, 0, F1, (X3 + .10, -5.35, 1.30), (X3 + .02, 0, .84), 47, (X3 - .08, -5.15, 1.36), (X3 - .03, 0, .84), 47, 0, 4.5, V((X3, 0, .9)), .2)]
def shots(f):
    """the roll-in is a tracking shot: ranger and clock stay in the picture, the kangaroo comes in on the left"""
    d = 1 - WK.dist(f) / WK.L; u = (f - CUT2) / (CUT3 - CUT2); x = X3 + .20 + 2.05 * d
    CAMS[2] = (CUT2, 0, CUT3, *[(x + .05, -6.35 + .20 * u, 1.35), (x, 0, .84), 46] * 2, 0, 4.0, V((x, 0, .8)), .1); return CAMS
KICKS += [(STOP, .5), (SLAP, .35)]
def anim(f):
    cams(f, shots(f)); one = f < CUT2
    hide(GT2, one); hide([ST.root, SUN_.root], not one); hide([DL.root], one); hide(AG.o + AD.o + PING, True); hide(DUST, one)
    for o in DUST: o.scale = (0, 0, 0)
    if f >= CUT3: hide(PING, False)
    WHEEL.rotation_euler = (0, -f * .055, 0); GH.rotation_euler = (0, .35 * ss((f - BACK) / 6), .5 * math.sin(f * .045)); LZH.rotation_euler = (0, 0, .5 * math.sin(f * .05) - .3 * ss((f - SLAP) / 5)); GH2.rotation_euler = (0, -.4 * ss((f - TILT) / 6), .4 * math.sin(f * .05))
    (shot_sun if one else shot_roll if f < CUT3 else shot_clock)(f); cams(f, shots(f))
    if one: SUN_.root.rotation_euler = (cam.location - SUN_.root.location).to_track_quat("-Y", "Z").to_euler()
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), flush=True)
    run(anim)
