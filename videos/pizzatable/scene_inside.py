# "Hot pizza makes steam. Steam makes cardboard soggy. And a soggy lid sinks, right onto your dinner." - inside the closed box, a sauna for toppings.
# The cheese steams, the cardboard ceiling gets dark and damp, drips, sags in a big belly; they push against it, knees bend, SPLAT.
import os; os.environ["BLIGHT"] = "interior"
from common import *; from common import _em, _hull, _cyl, _WH, _BK, _MO
from PIL import Image, ImageDraw

# ================================================================ timing (TIMING.md)
F0, F1 = 133, 304                   # on screen 137-300
HOT = 139                           # tomato wipes his forehead, "phew"
STEAM1 = 160                        # the cheese bubbles burst, big puffs rise ("steam" 162)
STEAM2 = 181                        # second push of steam, up to the ceiling ("Steam" 183)
CUT1 = 187                          # low angle: toppings and ceiling
WET = 191                           # the cardboard starts to go dark ("cardboard" 195, "soggy" 209)
DRIP, PLOP = 209, 220               # one drop lets go and lands on the tomato
LOOKUP = 226                        # they look up, one after the other ("And")
CREAK = 234                         # first small sag ("soggy" 236, "lid" 247)
CUT2 = 249                          # wide and low again
SINK = 252                          # down it comes ("sinks" 253)
TOUCH = 261                         # hands meet the cardboard
LURCH = (265, 271, 278)             # it wins, step by step ("right onto")
GIVE = 285                          # arms give way ("your" 285)
SPLAT = 290                         # "dinner" 292
PEEP = 291                          # eyes come out of the cheese

H, HW, YB, YA = 1.80, 1.55, 1.70, -4.7      # ceiling height, half width, back wall, front end of the room
def st(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def kf(f, *ks):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: return lerp(a[1], b[1], ss((f - a[0]) / (b[0] - a[0])))
    return ks[-1][1]
def bump(f, a, n): return math.sin(math.pi * (f - a) / n) if a < f < a + n else 0.0

# ================================================================ materials
def sf(n, c, **k): k.setdefault("shade", (.68, .58, .70)); return soft("in_" + n, c, lo=0., hi=1.2, **k)
def corr_tex(name, base, line):
    """cardboard: faint long flutes, small fibres"""
    p = os.path.join(P.OUT, name + ".png"); S = 1024; r = random.Random(4); im = Image.new("RGB", (S, S), base); d = ImageDraw.Draw(im); b = P._rgb(base); l = P._rgb(line)
    for i in range(16): x = i * 64; d.rectangle([x, 0, x + 30, S], fill=P._mix(b, (255, 246, 220), .22)); d.line([(x + 47, 0), (x + 47, S)], fill=P._mix(b, l, .38), width=7)
    for _ in range(420): x, y, n = r.uniform(0, S), r.uniform(0, S), r.uniform(8, 30); d.line([(x, y), (x + r.uniform(-n, n), y + r.uniform(-4, 4))], fill=P._mix(b, l, r.uniform(.15, .5)), width=3)
    im.save(p); return p
def tinted(m):
    """the material multiplied by the vertex colour 'tint', which this file writes every frame"""
    nt = m.node_tree; N, L = nt.nodes, nt.links; em = next(n for n in N if n.bl_idname == "ShaderNodeEmission"); src = em.inputs["Color"].links[0].from_socket
    a = N.new("ShaderNodeAttribute"); a.attribute_name = "tint"; mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 1.0; L.new(src, mx.inputs["A"]); L.new(a.outputs["Color"], mx.inputs["B"]); L.new(mx.outputs["Result"], em.inputs["Color"]); return m
CEILM = tinted(T.toon("in_ceil", "#ffffff", tex=corr_tex("in_ceil", "#e8a86c", "#7a3f22"), shadow=(1., 1., 1.), ao=.25, grad=0))
WALLM = tinted(T.toon("in_wall", "#ffffff", tex=corr_tex("in_wall", "#dc9c5e", "#8a4c28"), shadow=(.74, .58, .62), ao=True)); CUTM = sf("cut", "#c98a48"); FLOORM = tinted(soft("in_floor", "#ffc63c", shade=(.92, .60, .40), lo=0., hi=1.15, gloss=.55)); CRUSTM = tinted(soft("in_crust", "#e8a24c", shade=(.70, .50, .54), lo=0., hi=1.2, gloss=.25))
CHZ = sf("chz", "#ffd658", shade=(.88, .64, .46), gloss=.7); PEPD = sf("pepd", "#b32a22"); GREASE = sf("grease", "#f0642c", gloss=.8); LEAFD = sf("leafd", "#2c7a34"); WATER = sf("water", "#8fdcff", shade=(.72, .80, .98), gloss=.9); TOWEL = sf("towel", "#ffffff", shade=(.80, .80, .96)); TSTR = sf("tstr", "#5fb7f0"); GLOW = T.flat("in_glow", "#fff4c4", 1.0); RAY = T.flat("in_ray", "#fff0b0", 1.0, alpha=.20); LIMB = soft("pzcharblk", "#241c30")

# ================================================================ meshes that move
class Grid:
    """height field over x, y with a vertex tint"""
    def __init__(s, name, x0, x1, y0, y1, nx, ny, mat, uv=1.0):
        X, Y = np.meshgrid(np.linspace(x0, x1, nx + 1), np.linspace(y0, y1, ny + 1)); s.x, s.y = X.ravel(), Y.ravel(); s.sh = X.shape; s.d = ((x1 - x0) / nx, (y1 - y0) / ny); bm = bmesh.new(); vs = [bm.verts.new((a, b, 0)) for a, b in zip(s.x, s.y)]; w = nx + 1
        for j in range(ny):
            for i in range(nx): bm.faces.new((vs[j * w + i], vs[j * w + i + 1], vs[(j + 1) * w + i + 1], vs[(j + 1) * w + i]))
        s.o = T.mesh_obj(name, bm, mat, "noline"); me = s.o.data; ul = me.uv_layers.new(); vi = np.empty(len(me.loops), "i4"); me.loops.foreach_get("vertex_index", vi); ul.data.foreach_set("uv", np.stack([s.x[vi] / uv, s.y[vi] / uv], 1).astype("f4").ravel()); s.at = me.color_attributes.new("tint", "FLOAT_COLOR", "POINT")
    def set(s, z, tint=None):
        s.o.data.vertices.foreach_set("co", np.stack([s.x, s.y, z], 1).astype("f4").ravel()); s.o.data.update()
        if tint is not None: s.at.data.foreach_set("color", np.concatenate([tint, np.ones((len(tint), 1))], 1).astype("f4").ravel())
    def normal(s, z): gy, gx = np.gradient(z.reshape(s.sh), s.d[1], s.d[0]); n = np.stack([-gx.ravel(), -gy.ravel(), np.ones(len(z))], 1); return n / np.linalg.norm(n, axis=1)[:, None]
class Tube:
    """a soft arm or leg: bezier tube with round ends, in the space of its parent"""
    def __init__(s, name, parent, r=.0145, n=12, m=9):
        s.r, s.n, s.m = r, n, m; bm = bmesh.new(); R = [[bm.verts.new((i, j, 0)) for j in range(m)] for i in range(n + 1)]
        for a, b in zip(R, R[1:]):
            for j in range(m): bm.faces.new((a[j], b[j], b[(j + 1) % m], a[(j + 1) % m]))
        bm.faces.new(R[0]); bm.faces.new(R[-1][::-1]); s.o = T.mesh_obj(name, bm, LIMB, "noline"); s.o.parent = parent
    def pose(s, a, c, b, fat=1.0):
        a, c, b = V(a), V(c), V(b); co = []; u = None
        for i in range(s.n + 1):
            t = i / s.n; p = a * (1 - t) ** 2 + c * 2 * t * (1 - t) + b * t * t; d = ((c - a) * (1 - t) + (b - c) * t).normalized(); u = (V((0, 1, .01)) if u is None else u); u = (u - d * u.dot(d)).normalized(); v = d.cross(u); r = s.r * fat * (1.0 + (.75 * math.exp(-((1 - t) / .10) ** 2)))
            if i == s.n: r *= .55
            for j in range(s.m): q = math.tau * j / s.m; co += [*(p + (u * math.cos(q) + v * math.sin(q)) * r)]
        s.o.data.vertices.foreach_set("co", co); s.o.data.update()

# ================================================================ the room
rr = random.Random(5)
def ground(x, y):
    """the cheese landscape at rest"""
    x, y = np.asarray(x, float), np.asarray(y, float); z = .035 * np.sin(x * 3.1 + .6) * np.sin(y * 2.7 + 1) + .022 * np.sin(x * 6.3 + y * 4.1) + .015 * np.sin(x * 2.2 - y * 7.3 + 2); m = .20 * st((y + .10) / .55); return z * (1 - .5 * st((y + .1) / .5)) + m + .16 * st((np.hypot(x / 1.45, (y - .05) / 1.5) - .72) / .3) * (y > -.6) * st((y + .6) / .6)
FL = Grid("floor", -1.9, 1.9, YA, YB, 100, 170, FLOORM); _g = ground(FL.x, FL.y); ft = np.ones((len(FL.x), 3)) * (1 - st((-1.0 - FL.y) / 2)[:, None] * np.array((-.04, .10, .10)))
for i in range(125):
    cx, cy, r = rr.uniform(-1.6, 1.6), rr.uniform(-4.4, 1.3), rr.uniform(.05, .16); q = np.hypot((FL.x - cx) * rr.uniform(.7, 1.3), FL.y - cy) + .015 * np.sin(FL.x * 25 + FL.y * 21); w = 1 - st((q - r) / .05); col = np.array(((.84, .52, .30), (.98, .74, .50), (1.0, 1.12, 1.9))[i % 3]); ft = ft * (1 - w[:, None]) + ft * col * w[:, None]
def tube_ring(name, mat, a0, a1, n=120, m=20):
    """baked crust along the back and the sides, puffed up unevenly, toasted on top"""
    bm = bmesh.new(); R = []; tn = []
    for i in range(n + 1):
        a = lerp(a0, a1, i / n); k = 1 + .13 * math.sin(a * 9) + .08 * math.sin(a * 17 + 1); c = V((1.40 * math.cos(a), .02 + 1.45 * math.sin(a), .17)); o = V((math.cos(a), math.sin(a), 0))
        for_ = [c + (o * math.cos(q) * .19 + V((0, 0, 1)) * math.sin(q) * .235) * k for q in (math.tau * j / m for j in range(m))]; R.append([bm.verts.new(p) for p in for_]); tn += [(1 - .42 * max(0, math.sin(math.tau * j / m)) ** 3 * (.5 + .5 * math.sin(a * 13 + math.sin(a * 5) * 2)),) * 3 for j in range(m)]
    for p, q in zip(R, R[1:]):
        for j in range(m): bm.faces.new((p[j], q[j], q[(j + 1) % m], p[(j + 1) % m]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline"); at = o.data.color_attributes.new("tint", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", [c for t in tn for c in (t[0], t[1] ** 1.5, t[2] ** 2, 1)]); _hull(o, .013, taper=0.0); return o
tube_ring("crust", CRUSTM, D2(-30), D2(210))
def wallgrid(name, w, h, nx, ny, loc, rot, stains):
    g = Grid(name, -w / 2, w / 2, 0, h, nx, ny, WALLM, 1.0); t = np.ones((len(g.x), 3)) * (.86 + .14 * st(g.y / h))[:, None]
    for cx, cy, r in stains: q = np.hypot(g.x - cx, (g.y - cy) * 1.1) + .03 * np.sin(g.x * 14 + cy) * np.cos(g.y * 12); k = (1 - st((q - r) / .03))[:, None]; t = t * (1 - k) + t * np.array((.80, .66, .50)) * k
    g.set(np.zeros(len(g.x)), t); g.o.location = loc; g.o.rotation_euler = rot; return g.o
wallgrid("wall_b", 2 * HW, H + .02, 80, 50, (0, YB, 0), (math.pi / 2, 0, 0), ((-.05, .86, .16), (1.18, 1.28, .12), (-1.25, .70, .13), (.28, 1.58, .07)))
for s in (-1, 1):
    wallgrid(f"wall_{s}", YB - YA, H + .02, 100, 40, (s * HW, (YA + YB) / 2, 0), (math.pi / 2, 0, -s * math.pi / 2), ((1.6, 1.0, .18), (.4, .8, .14)) if s > 0 else ((-1.7, 1.2, .17), (-.6, .8, .12)))
    # tucked corner flaps, fold lines, wall ends
    bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((s * (HW - .015), YB - .05, .30), (s * (HW - .52), YB - .05, .30), (s * (HW - .34), YB - .05, H - .20), (s * (HW - .015), YB - .05, H - .10))]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.03); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"flap{s}", bm, sf("flap", "#cf8d4c"), "noline", smooth=False); _hull(o, .009, taper=0.0)
    rod(f"cor{s}", V((s * HW, YB, 0)), V((s * HW, YB, H)), .011, T.flat("limb_ink", INK), c="noline")
VENT = ((-.62, 1.33, .185), (.62, 1.33, .185)); X90 = (math.pi / 2, 0, 0)
for i, (x, z, r) in enumerate(VENT):         # finger holes: card thickness, light outside
    o = _cyl(f"ve{i}", r, .03, (x, YB - .012, z), CUTM, X90); _hull(o, .012, taper=0.0); _cyl(f"vg{i}", r * .86, .03, (x + .02, YB - .018, z + .018), GLOW, X90)
    bm = bmesh.new(); s = -1 if x < 0 else 1; A = [(x - r * .8, YB - .06, z), (x + r * .8, YB - .06, z), (x * .62 + .42, .55, .12), (x * .62 - .42, .55, .12)]; bm.faces.new([bm.verts.new(p) for p in A]); o = T.mesh_obj(f"ray{i}", bm, RAY, "noline", smooth=False); o.visible_shadow = False
rod("topseam", V((-HW, YB - .01, H - .005)), V((HW, YB - .01, H - .005)), .012, T.flat("limb_ink", INK), c="noline")

# toppings lying about
def put(o, x, y, dz=0., rx=0., ry=0., rz=0.): o.location = (x, y, float(ground(x, y)) + dz); o.rotation_euler = (rx, ry, rz); return o
def slice_pep(n, r, seed):
    root = _em(n); o = lathe(n + "d", [(0, .012), (r * .66, .012), (r * .88, .024), (r * .97, .046), (r, .040), (r * 1.0, .0), (r * .9, -.03), (0, -.03)], PEPP, "noline", 48, True); o.parent = root; _hull(o, .010, taper=0.0); q = random.Random(seed); g = lathe(n + "g", [(0, .024), (r * .40, .022), (r * .50, .012)], GREASE, "noline", 32, True); g.parent = root; g.location = (r * .12, 0, .002); g.scale = (1, .75, 1)
    for i in range(9): a, d = q.uniform(0, 6.28), r * q.uniform(.45, .82); b = T.ell(f"{n}s{i}", (r * .07, r * .055, .008), (d * math.cos(a), d * math.sin(a), .016 + .022 * max(0, d / r - .66) * 2.2), PEPD, c="noline", seg=12, rings=6); b.parent = root
    return root
def leaf(n, L=.5, w=.17, curl=.10):
    """basil leaf, stem at the root, tip to +y, veins on it"""
    root = _em(n); bm = bmesh.new(); N, M_ = 16, 8; f_ = lambda u, v: V((v * w * math.sin(math.pi * min(1, u * .97 + .03)) ** .7 * (1 - .25 * u), u * L, curl * math.sin(math.pi * u * .9) + .22 * w * abs(v) ** 1.5 * 1.6 + .008 * math.sin(u * 22) * abs(v)))
    G = [[bm.verts.new(f_(i / N, j / M_ * 2 - 1)) for j in range(M_ + 1)] for i in range(N + 1)]
    for p, q in zip(G, G[1:]):
        for j in range(M_): bm.faces.new((p[j], p[j + 1], q[j + 1], q[j]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.014); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n + "b", bm, BASIL, "noline"); o.parent = root; _hull(o, .008, taper=0.0); up = V((0, 0, .008))
    for i in range(8): q = rod(f"{n}m{i}", f_(i / 8, 0) + up, f_((i + 1) / 8, 0) + up, .006, LEAFD, c="noline"); q.parent = root
    for i in range(1, 6):
        for s in (-1, 1): q = rod(f"{n}v{i}{s}", f_(i / 7, 0) + up, f_(i / 7 + .12, s * .7) + up, .004, LEAFD, c="noline"); q.parent = root
    q = rod(n + "st", V((0, -.10, -.01)), V((0, .02, .01)), .011, LEAFD, c="noline"); q.parent = root; _hull(q, .5 if False else .006, taper=0.0) if False else None
    return root
def ring_ol(n, r=.13): o = torus(n, r, r * .46, (0, 0, 0), (0, 0, 0), OLIVE, c="noline", seg=32, rs=14); _hull(o, .008, taper=0.0); return o
def slice_mush(n, k=1.0):
    """flat slice of a mushroom"""
    A = [(.055, -.20), (.050, -.02), (.10, -.035), (.185, -.02), (.21, .04), (.18, .13), (.10, .20), (0, .225)]; A = A + [(-x, y) for x, y in A[-2:0:-1]] + [(-.055, -.20)]; Q = [V((*a, 0)) for a in A]; m_ = len(Q); A = [tuple((.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))[:2]) for i in range(m_) for a, b, c, d in [(Q[i - 1], Q[i], Q[(i + 1) % m_], Q[(i + 2) % m_])] for t in (0, .25, .5, .75)]; root = _em(n); bm = bmesh.new(); bm.faces.new([bm.verts.new((x * k, y * k, 0)) for x, y in A]); q = bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.05 * k); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n + "a", bm, MUSH, "noline", smooth=False); o.parent = root; _hull(o, .008, taper=0.0); top = max(v.co.z for v in o.data.vertices)
    for i in range(9): a = math.pi * (i + .5) / 9; b = rod(f"{n}g{i}", V((.075 * k * math.cos(a), .015 * k + .04 * k * math.sin(a), top)), V((.145 * k * math.cos(a), .02 * k + .115 * k * math.sin(a), top)), .005 * k, sf("gill", "#a8795a"), c="noline"); b.parent = root
    return root
for i, (x, y, r, a, b) in enumerate(((.02, -1.02, .30, .05, .04), (-1.05, .42, .34, .5, .35), (1.08, .50, .34, .55, -.35), (-.62, -2.02, .36, .06, .05), (.82, -1.98, .34, .08, -.05), (.86, -2.95, .30, .04, .03))): put(slice_pep(f"sp{i}", r, i + 1), x, y, .045 if i not in (1, 2) else .11, a, b)
for i, (x, y, L, w, a, rx) in enumerate(((-.62, -1.28, .52, .20, .9, .05), (.36, -1.42, .50, .19, -.95, .05), (.10, 1.06, .60, .19, .25, .9), (-.10, -2.30, .46, .18, -.5, .06), (.98, -2.45, .46, .18, .4, .05), (-.92, -2.62, .44, .17, -.7, .05))): put(leaf(f"lf{i}", L, w, .05), x, y, .035, rx, 0, a)
for i, (x, y, k, a) in enumerate(((.30, -2.05, 1.0, -.7), (-1.0, -1.62, 1.05, 1.2), (-.42, -2.72, .9, 2.6))): put(slice_mush(f"ms{i}", k), x, y, .05, .06, .03, a)
for i, (x, y, r) in enumerate(((-1.22, -1.26, .085), (.70, -1.18, .10), (1.05, -.95, .10), (-1.08, -.95, .11), (.02, -2.78, .085))): put(ring_ol(f"or{i}", r), x, y, r * .34, rr.uniform(-.15, .15), rr.uniform(-.15, .15))

put(slice_pep("sp6", .24, 9), .40, -2.52, .045, .03, .03)
LOOSE = [(o, o.location.copy()) for o in bpy.data.objects if o.parent is None and o.name[:2] in ("sp", "lf", "ms", "or") and o.location.y < -.9 and o.type in ("EMPTY", "MESH")]
FRONT = [put(slice_pep("fp0", .34, 11), -.52, -3.05, .045, .04, .04), put(slice_pep("fp1", .30, 12), .24, -3.62, .045, .03, -.04), put(leaf("fl1", .46, .18, .05), -.50, -3.72, .035, .05, 0, 1.1), put(slice_mush("fm0", 1.0), .72, -3.45, .05, .05, 0, .5), put(slice_mush("fm1", .95), -.16, -3.28, .05, .05, 0, -.4), put(ring_ol("fo0", .09), -.90, -3.42, .03), put(ring_ol("fo1", .085), -.12, -2.98, .03)]      # only in the last shot, the camera of the low shot stands here
SP0 = [q for q in bpy.data.objects["sp0"].children_recursive if q.type == "MESH"]          # ends up under the lid
FRONT = [q for o in FRONT for q in (o, *o.children_recursive) if q.type == "MESH"]

# ================================================================ the lid from below
CE = Grid("ceil", -HW, HW, YA, YB, 72, 150, CEILM, 1.15); CE.o.visible_shadow = False
def sag(f):
    s = .20 * ss((f - CREAK) / 9) + .02 * math.sin((f - CREAK) * .9) * math.exp(-max(0, f - CREAK - 6) / 6) * (f > CREAK) + .56 * (max(0, min(1, (f - SINK) / (TOUCH - SINK))) ** 1.6) - .035 * bump(f, TOUCH, 7)
    for i, a in enumerate(LURCH): s += (.13, .12, .10)[i] * eo((f - a) / 4, 2) - .02 * bump(f, a + 3, 4)
    s += .010 * math.sin(f * 2.4) * (TOUCH < f < GIVE)
    return s + max(0, (H - .02) - s) * max(0, min(1, (f - GIVE) / (SPLAT - GIVE))) ** 2.2
def ceil_z(x, y, f):
    x, y = np.asarray(x, float), np.asarray(y, float); s = sag(f); b = st((HW - np.abs(x)) / .72) * st((YB - y) / .95) * st((y + 2.0) / 1.12); r2 = (x / .95) ** 2 + ((y + .1) / .95) ** 2; b = b * (1 - .10 * np.minimum(1.4, r2) * min(1, s * 1.5)); z = H - s * b
    z = z + min(1, s * 1.6) * b * (.024 * np.sin(x * 6.5 + 1) * np.sin(y * 4 + .4) + .016 * np.sin(x * 9 - y * 5))             # soaked paper goes wavy
    if f > GIVE: z = np.maximum(z, ground(x, y) + .07 + .05 * np.sin(x * 5 + .7) * np.sin(y * 4 + 1))
    return z
BLOT = [(0, -.1, .0, 1.35), (-.75, .7, 4, .75), (.8, .5, 7, .8), (.5, -1.1, 9, .85), (-.6, -1.2, 12, .8), (.05, 1.1, 14, .7)]
def ceil_set(f):
    z = ceil_z(CE.x, CE.y, f); w = np.zeros(len(z)); ed = .05 * np.sin(CE.x * 7 + 1) * np.cos(CE.y * 6) + .03 * np.sin(CE.x * 15 + CE.y * 11)
    for cx, cy, d, R in BLOT:
        r = R * eo((f - WET - d) / 40, 1.7); q = np.hypot(CE.x - cx, CE.y - cy) + ed; w = np.maximum(w, 1 - st((q - r) / .10)) if r > .03 else w
    rim = np.clip(1 - np.abs(w - .5) * 3, 0, 1); n = CE.normal(z); l = np.clip(-n @ np.array((-.38, -.62, .68)) * -1 if False else -(n @ np.array((.36, -.50, .78))) * -1, 0, 1)        # form shading painted in: light from the front left
    down = -n; lam = np.clip(down @ (np.array((-.42, -.62, -.66)) / 1.0), 0, 1.2); k = .56 + .54 * lam; far = .90 + .10 * st((CE.y + 1.5) / 2); dry, wet = np.array((1.05, .92, .80)), np.array((.56, .42, .38)); t = dry * (1 - w[:, None]) + wet * w[:, None]; t = t * (1 - .14 * rim[:, None]) * (k * far)[:, None]
    CE.set(z, t)

# ================================================================ the toppings
class Guy:
    """a Topping with soft arms and legs, eyelids, brows, more mouths; everything given in world space, unrotated root"""
    TOP = dict(pepperoni=.24, mushroom=.24, tomato=.225, olive=.30); LIDM = dict(pepperoni="#c23226", mushroom="#e2c9a6", tomato="#c23226", olive="#54486e")
    def __init__(s, name, kind, S, seed):
        s.t = t = Topping(name, kind); s.k = kind; s.S = S; s.seed = seed; t.root.scale = (S,) * 3; s.n = name; s.top = s.TOP[kind]
        for o in t.leg: o.hide_render = True
        for e, x in t.arm:
            for o in e.children: o.hide_render = True
        s.arm = [Tube(f"{name}_ta{i}", t.root) for i in (0, 1)]; s.leg = [Tube(f"{name}_tl{i}", t.root, .0155) for i in (0, 1)]; s.lid = []; lm = sf("lid_" + kind, s.LIDM[kind]); s.eye = [bpy.data.objects[f"{name}_e{x}"] for x in (-1, 1)]
        for x in (-1, 1):
            e = _em(f"{name}_le{x}"); e.parent = t.body; e.location = (x * .062, t.y - .012, t.zf + .03); e.scale = (1, .86, 1); o = lathe(f"{name}_li{x}", [(.0635 * math.cos(math.pi / 2 * i / 9), .0635 * math.sin(math.pi / 2 * i / 9)) for i in range(10)][::-1] + [(.058, 0)], lm, "noline", 26, True); o.parent = e; _hull(o, .0045, taper=0.0); s.lid.append(o)
        s.brow = []
        for x in (-1, 1): e = _em(f"{name}_be{x}"); e.parent = t.body; r = rod(f"{name}_br{x}", V((-.040, 0, 0)), V((.040, 0, 0)), .0085, _BK, c="noline"); r.parent = e; s.brow.append((e, x))
        m = _em(name + "_me"); m.parent = t.body; m.location = (0, t.y - .006, t.zf - .080); s.mo = m; o = _cyl(name + "_mo", .05, .02, (0, 0, 0), _MO, X90); o.parent = m; _hull(o, .007, taper=0.0); tg = _cyl(name + "_tg", .028, .022, (0, -.002, -.026), T.flat("in_tong", "#ff7f86", 1.0), X90); tg.parent = m; s.open = [o, *o.children, tg]
        g = _em(name + "_ge"); g.parent = t.body; g.location = (0, t.y - .010, t.zf - .080); o = box(name + "_gr", .105, .018, .046, (0, 0, 0), _WH, .008); o.parent = g; _hull(o, .007, taper=0.0); L = [rod(f"{name}_g{i}", V((-.024 + .024 * i, -.0095, -.022)), V((-.024 + .024 * i, -.0095, .022)), .0028, _BK, c="noline") for i in range(3)] + [rod(f"{name}_gh", V((-.05, -.0095, 0)), V((.05, -.0095, 0)), .0028, _BK, c="noline")]
        for q in L: q.parent = g
        s.grit = [o, *o.children, *L]; s.all = [q for q in t.root.children_recursive if q.type == "MESH"]; s.show = True; s.extra(); s.all = [q for q in t.root.children_recursive if q.type == "MESH"]; s.base = {o: o.hide_render for o in s.all}; s.keep = dict(s.base)
    def add(s, o, ol=.007): o.parent = s.t.body; _hull(o, ol, taper=0.0) if ol else None; return o
    def extra(s):
        k, y = s.k, s.t.y; q = random.Random(3)
        if k == "pepperoni":
            for i in range(11): a = i * 2.4 + .5; d = .055 + .15 * ((i * .618) % 1); x, z = d * math.cos(a) * 1.05, d * math.sin(a); (abs(x) < .14 and -.10 < z < .12) or s.add(_cyl(f"{s.n}_sp{i}", .013 + .006 * (i % 3), .006, (x, y, z), PEPD, X90), 0)
        if k == "tomato":
            for i in range(6): a = math.tau * i / 6 + .3; o = lathe(f"{s.n}_cx{i}", [(0, 0), (.036, .004), (.030, .012), (0, .016)], BASIL, "noline", 14, True); o.scale.x = 2.3; o.location = (.075 * math.cos(a), .075 * math.sin(a), .196); o.rotation_euler = (0, .34, a); s.add(o, .005)
            s.add(rod(f"{s.n}_cs", V((0, 0, .20)), V((.02, 0, .262)), .013, BASIL, c="noline"), .005)
        if k == "olive":          # towel wound round the head
            s.add(lathe(s.n + "_tw", [(0, .315), (.07, .305), (.135, .265), (.165, .20), (.178, .135), (.165, .110), (.10, .11)], TOWEL, "noline", 36, True), .009)
            for i, (z, r) in enumerate(((.145, .176), (.215, .158))): o = torus(f"{s.n}_tr{i}", r, .020, (0, 0, z), (.16 * (-1) ** i, .10, 0), TOWEL if i else TSTR, c="noline", seg=36); s.add(o, .006)
            o = lathe(s.n + "_tk", [(0, .05), (.035, .03), (.045, 0), (.02, -.03), (0, -.035)], TOWEL, "noline", 18, True); o.location = (.11, -.10, .245); s.add(o, .007)
    def faceset(s, mouth, lids, brow, look, ew=1.0):
        """mouth: happy | flat | grit | (w, h) = open; lids 0 = wide open .. 1 = shut; brow: + = worried, - = angry effort"""
        for o in s.all: o.hide_render = s.base[o]
        t = s.t; op = isinstance(mouth, tuple); t.face(mouth if mouth in ("happy", "flat") else "none"); t.look(*look)
        for o in s.open: o.hide_render = not op
        for o in s.grit: o.hide_render = mouth != "grit"
        if op: s.mo.scale = (mouth[0], 1, mouth[1])
        for o in s.lid: a = lerp(-1.75, 1.42, lids); o.rotation_euler = (a, 0, 0)
        for o in s.eye: o.scale = (ew, .5, ew)
        for o in s.lid: o.parent.scale = (ew * 1.01, .88, ew * 1.01)
        for e, x in s.brow: e.location = (x * .066, t.y - (.040 if s.k != "mushroom" else .118), t.zf + .112 * (1 + .25 * (ew - 1)) + .012 * abs(brow)) if s.k != "mushroom" else (x * .066, t.y - .118, t.zf + .110); e.rotation_euler = (0, x * brow * .55, 0)
        for o in s.all: s.keep[o] = o.hide_render
    def pose(s, foot, b, sq=1.0, rx=0., rz=0., ry=0., hands=(None, None), feet=None, bendA=(0, 0), knees=.0):
        """foot = world place on the ground under him; b = height of the body middle above it in his own units"""
        t = s.t; S = s.S; foot = V(foot); t.root.location = foot; t.root.rotation_euler = (0, 0, 0); w = 1 / math.sqrt(max(.18, sq)); R = Euler((rx, ry, rz)).to_matrix().to_4x4(); t.body.location = (0, 0, b); t.body.rotation_euler = (rx, ry, rz); t.body.scale = (w, w, sq); Mx = Matrix.Translation((0, 0, b)) @ R @ Matrix.Diagonal((w, w, sq, 1))
        for i, x in enumerate((-1, 1)):
            a = Mx @ V((x * (.115 if s.k == "mushroom" else .205 if s.k == "pepperoni" else .19), t.y * .3, t.zf - .03)); h = hands[i]; h = a + V((x * .07, -.03, -.17)) if h is None else (V(h) - foot) / S; d = h - a; sl = math.sqrt(max(0, .25 ** 2 - d.length ** 2)) if d.length < .25 else 0; c = (a + h) / 2 + V((x * (.05 + .75 * sl), -.02, -.35 * sl + bendA[i])); s.arm[i].pose(a, c, h, min(1, .9 + .1 * w))
            a = Mx @ V((x * .075, 0, -.19 if s.k != "pepperoni" else -.215)); q = V((x * .085, -.01, .014)) if feet is None else (V(feet[i]) - foot) / S + V((0, 0, .014)); d = (q - a).length; sl = math.sqrt(max(0, .23 ** 2 - d * d)) if d < .23 else 0; c = (a + q) / 2 + V((x * (.02 + .55 * sl + knees), -.55 * sl, .25 * sl)); s.leg[i].pose(a, c, q)
    def vis(s, on, limbs=True):
        L = {x.o for x in (*s.arm, *s.leg)}
        for o in s.all: o.hide_render = s.keep[o] if on and (limbs or o not in L) else True
        for o in L: o.hide_render = not (on and limbs)
GS = 1.28
PE, TO, MU, OL = Guy("pe", "pepperoni", GS, 1), Guy("to", "tomato", GS, 2), Guy("mu", "mushroom", GS * 1.02, 3), Guy("ol", "olive", GS, 4)
def gz(x, y): return float(ground(x, y))
HOME = {PE: (-.62, -.46), TO: (.62, -.46), MU: (-.25, .40), OL: (.30, .42)}; FOOT = {g: V((x, y, gz(x, y) + .004)) for g, (x, y) in HOME.items()}
FAN = leaf("fan", .30, .12, .03); HOP = {TO: 249, OL: 250, PE: 251, MU: 252}; UPL = {TO: LOOKUP - 1, PE: LOOKUP + 4, OL: LOOKUP + 6, MU: LOOKUP + 8}
PEEPS = {PE: (-.62, -1.34, .315, -.20), MU: (-.20, -1.40, .40, .10), OL: (.23, -1.36, .305, -.12), TO: (.62, -1.38, .325, .22)}
def blinker(f, g): return (f + g.seed * 23) % 61 in (0, 1, 2)
def act(g, f):
    foot = FOOT[g]; S = g.S; i = g.seed; x0 = 1 if foot.x > 0 else -1; br = math.sin(f * .11 + i * 1.7)
    if f >= PEEP - 1:                       # out of the cheese, half swallowed
        x, y, z, tilt = PEEPS[g]; u = (f - PEEP - (i % 3) * .7) / 3.5; k = eo(u, 2.2) if u > 0 else 0; wob = .035 * math.sin((f - PEEP) * 1.1 + i) * math.exp(-max(0, f - PEEP - 3) / 5) * (u > 0); base = 0.
        g.pose(V((x, y, 0)), (base + z + wob - .52 * (1 - k)) / S, .92 + .5 * wob, rx=-.16, ry=tilt, rz=-.12 * x, hands=(None, None)); lk = (0, 0) if f < SPLAT + 7 else (kf(f, (SPLAT + 7, 0), (SPLAT + 10, (-1 if foot.x > 0 else 1) * .9)), .1); g.faceset("flat", 1.0 if f in (SPLAT + 7, SPLAT + 8) and g is OL else .52 if g is MU and f > SPLAT + 7 else .10, .8, lk, 1.12); g.vis(u > 0, False); return
    if f < HOP[g]: sit(g, f, foot, S, i, x0, br)
    else: push(g, f, foot, S, i, x0)
def sit(g, f, foot, S, i, x0, br):
    """sauna: sitting in the warm cheese, eyes half shut"""
    aah = ss((f - STEAM1 - 1 - i) / 6) * (1 - ss((f - STEAM1 - 20 - i) / 7)); up = ss((f - UPL[g]) / 5); jolt = bump(f, PLOP, 8) if g is TO else 0; creak = ss((f - CREAK - 1) / 5); lean = .15 + .06 * br + .10 * aah - .22 * up * .5; bz = .235 + .008 * br + .05 * jolt + .03 * bump(f, CREAK + 1, 7)
    seat = V((foot.x, foot.y + .10 * (1 - 0), foot.z)); seat.z = gz(seat.x, seat.y) - .015; c = seat + V((0, 0, bz * S)); fy = foot.y - .30; feet = [V((foot.x + s * .13 + .012 * math.sin(f * .16 + s + i), fy, gz(foot.x + s * .13, fy) + .03 + .02 * max(0, math.sin(f * .16 + s * 1.5 + i)) * (1 - up))) for s in (-1, 1)]
    rest = [V((c.x + s * .30 * S / 1.3, c.y - .10, c.z - .20)) for s in (-1, 1)]; H_ = list(rest); knee = [V((c.x + s * .16, c.y - .30, c.z - .12)) for s in (-1, 1)]; fear = [V((c.x + s * .10, c.y - .36, c.z - .13)) for s in (-1, 1)]
    if g is PE: H_ = [V((c.x + s * .27, c.y + .02, c.z + .27)) for s in (-1, 1)]                       # hands behind the head
    elif g is TO:                          # wipes his forehead
        w = ss((f - HOT + 5) / 5) * (1 - ss((f - HOT - 15) / 6)); H_ = knee; H_[0] = H_[0].lerp(V((c.x + kf(f, (HOT, -.15), (HOT + 6, .13), (HOT + 7, .13), (HOT + 14, -.12)), c.y - .355, c.z + .195)), w)
    elif g is MU: a = math.sin(f * .55); H_ = [V((c.x - .36, c.y - .10, c.z - .04 + .035 * a)), knee[1]]
    else: H_ = knee
    fr = creak * (.0 if g is MU else 1); H_ = [h.lerp(k, max(fr, up * .0)) for h, k in zip(H_, fear)] if g is not MU else [H_[0], H_[1].lerp(fear[1], creak)]
    g.pose(seat, bz, 1 + .03 * br - .10 * bump(f, PLOP, 5) * (g is TO), rx=-lean + .10 * jolt - .10 * up, ry=.05 * math.sin(f * .07 + i) * (1 - up), rz=-.16 * x0 * (1 - up), hands=H_, feet=feet)
    if f < UPL[g] and not (g is TO and f >= PLOP): m, l, b, lk, e = ((.55 + .3 * aah, .35 + .55 * aah) if aah > .25 else "happy"), (lerp(.50, .98, aah) if not blinker(f, g) else .98), .25 * aah, (.25 * math.sin(f * .05 + i), 0), 1.0
    elif g is TO and f < UPL[g]: m, l, b, lk, e = (.5, .5), .98 if f < PLOP + 3 else .1, .4, (0, .4), 1.05
    else: m, l, b, lk, e = ("flat" if f < CREAK + 2 + i else (.55, .60 + .06 * math.sin(f + i))), lerp(.45, .02, up) if not (blinker(f, g) and f < CREAK) else .98, .5 * up + .5 * creak, (-.25 * x0 * up, .95 * up), 1 + .12 * creak
    g.faceset(m, l, b, lk, e); g.vis(True)
def push(g, f, foot, S, i, x0):
    """jumps up, hands against the lid, slowly squeezed down"""
    k = ss((f - HOP[g]) / 6); hop = .12 * bump(f, HOP[g] + 1, 6); u0 = lambda dx: (float(ceil_z(foot.x + dx, foot.y, f)) - foot.z) / S; u = min(u0(0), u0(-.12), u0(.12)); q = max(0, min(1, (u - .46) / .30)); over = min(1, u / .46); arms = ss((f - HOP[g] - 2) / (TOUCH - HOP[g] - 3))
    sh = .010 * math.sin(f * 2.6 + i * 2) * (TOUCH < f < GIVE); gap = lerp(.03, .17, q); sq = lerp(.80, 1.0, q); b = lerp(.215, .36, q)
    if over < 1: sq = max(.14, sq * over); b = max(.05, b * over); gap *= over
    b = min(b, u - gap - g.top * sq); b = max(b, .20 * sq); b = lerp(.235, b, k) + hop * .7 * (u > .75); seat = V((foot.x, foot.y + .10, foot.z)).lerp(foot, k); give = ss((f - GIVE + 1) / 3)
    fy = [V((foot.x + s * (.13 + .06 * (1 - q) * k), foot.y - lerp(.30, .02 if s > 0 else -.02, k), 0)) for s in (-1, 1)]; feet = [V((p.x, p.y, gz(p.x, p.y) + .004 + hop * .5 * (u > .75))) for p in fy]; c = seat + V((0, 0, b * S)); hands = []
    for s in (-1, 1):
        hx = foot.x + s * ((.25 + .10 * (1 - q)) if s * x0 < 0 or abs(foot.x) < .5 else .21 + .06 * (1 - q)) + s * .10 * give; hy = foot.y - .10; hz = min(float(ceil_z(hx, hy, f)) - .022, c.z + .66); hands.append(V((c.x + s * .22, c.y - .28, c.z - .08)).lerp(V((hx, hy, hz)), arms))
    g.pose(seat, b, sq, rx=-.10 * k * q + sh, ry=sh * 2 + .05 * x0 * (1 - q), hands=hands, feet=feet, knees=.05 * (1 - q)); lz = .9 if f < TOUCH + 4 or f > GIVE - 1 else .35
    if f < TOUCH: m, l, br_, e = (.75, 1.0 + .08 * math.sin(f * 1.3 + i)), .0, 1.0, 1.14
    elif f < GIVE - 1: m, l, br_, e = "grit", (.30 if (f // 9 + i) % 3 else .55), -.8, 1.0
    else: m, l, br_, e = (.85, 1.35), .0, 1.0, 1.16
    g.faceset(m, l, br_, (-.3 * x0, lz), e); g.vis(f < SPLAT)

# ================================================================ steam, bubbles, drops, splashes
PF = puffs(30); VSRC = [(-1.08, .10), (1.08, .06), (.03, .98), (-.66, .95), (.72, .97), (-.36, -.86), (-1.10, -.70), (1.12, -.74)]
EM = []                                    # (birth, source, size, life)
for t in range(100, 158, 7): EM.append((t, VSRC[(t // 7) % 5], .085, 44))
for q, (j, dt) in enumerate(((2, 0), (0, 1), (1, 3), (4, 2), (3, 4), (4, 5), (6, 5), (7, 6), (2, 7), (0, 9), (1, 11), (3, 10))): EM.append((STEAM1 + dt, VSRC[j], .205, 34 + q % 5))
for q, j in enumerate((2, 0, 1, 3, 4, 2, 0, 1, 3, 4, 2, 0, 1, 4)): EM.append((STEAM2 + q * 3, VSRC[j], .170, 38 + q % 4))
for q in range(16): EM.append((224 + q * 5, VSRC[(3, 4, 0, 1)[q % 4]], .070, 34))
def steam(f):
    n = 0
    for q, (t, (x, y), k, life) in enumerate(EM):
        u = (f - t) / life
        if not 0 < u < 1 or n >= len(PF) or f >= GIVE: continue
        o = PF[n]; n += 1; z0 = gz(x, y); h = 1 - (1 - u) ** 1.5; top = float(ceil_z(x, y, f)) - .16; z = z0 + .05 + (max(.1, top - z0)) * min(1, h * 1.18); sp = .42 * max(0, h - .55) / .45; a = q * 2.399; o.location = (x + .05 * math.sin(u * 7 + q) + sp * math.cos(a), y + .4 * sp * math.sin(a) - .03, z); s = k * min(1, u * 5 + .2) * (1 + .5 * u) * (1 - max(0, u - .62) / .38) ** .7; o.scale = (s, s, s * (1 - .25 * max(0, h - .7) / .3)); o.rotation_euler = (0, .35 * math.sin(q + u * 3), 0)
    for o in PF[n:]: o.scale = (0, 0, 0)
BUB = [lathe(f"bub{i}", [(math.sin(math.pi / 2 * j / 9), math.cos(math.pi / 2 * j / 9)) for j in range(10)], CHZ, "noline", 26, True) for i in range(12)]; [_hull(o, .05, taper=0.0) for o in BUB]; BPOS = VSRC + [(-.33, -.56), (.95, -1.3), (-.95, -1.25), (.16, -.62)]
def bubbles(f):
    for i, o in enumerate(BUB):
        x, y = BPOS[i]; per = 30 + 5 * (i % 4); t = (f + i * 13) % per; pop = STEAM1 + (1 + i % 3 if i < 8 else 5); big = STEAM1 - 13 < f < STEAM1 + 8
        if big: u = (f - (STEAM1 - 13)) / (pop - STEAM1 + 13); r = .15 * eo(u, 2) if u < 1 else 0
        else: u = t / (per - 8); r = .075 * eo(u, 2) * (1 + .05 * math.sin(f * .9)) if u < 1 else 0
        if f > SINK: r *= 1 - ss((f - SINK) / 8)
        o.location = (x, y, gz(x, y) - .005); o.scale = (max(r, 1e-4), max(r, 1e-4), max(r * .85, 1e-4)); o.hide_render = r < .004; [setattr(c, "hide_render", r < .004) for c in o.children]
def dropm(n): o = lathe(n, [(0, 1.5), (.16, 1.05), (.42, .55), (.62, .10), (.60, -.25), (.40, -.55), (0, -.70)], WATER, "noline", 20, True); _hull(o, .10, taper=0.0); return o
DR = [dropm(f"dr{i}") for i in range(22)]; TX = (.62, -.40); DP = [(TX[0], TX[1], DRIP - 11, DRIP)]; q_ = random.Random(12)
while len(DP) < 22:
    x, y = q_.uniform(-1.05, 1.05), q_.uniform(-1.0, 1.0)
    if all(math.hypot(x - a[0], y - a[1]) > .24 for a in DP): t = q_.uniform(202, 236); DP.append((x, y, t, t + q_.uniform(14, 22) if len(DP) % 3 == 0 and abs(abs(x) - .33) > .2 else 999))
MINI = [dropm(f"mn{i}") for i in range(12)]
def drops(f):
    for o, (x, y, a, b) in zip(DR, DP):
        g = eo((f - a) / 12, 2) if f > a else 0; t = f - b; r = .040 * g; o.rotation_euler = (0, 0, 0); zc = float(ceil_z(x, y, f)); low = (gz(x, y) if b != DRIP else FOOT[TO].z + .445 * GS)
        if t <= 0: s = 1 + .5 * ss((t + 6) / 6) * (b < 900); o.location = (x, y, zc - 1.3 * r * s); o.scale = (r, r, r * s)
        else: z = zc - .06 - .0095 * t * t; r = .040 if z > low else 0; o.location = (x, y, z); o.scale = (r, r, r * 1.35)
        if f >= GIVE: o.scale = (0, 0, 0)
    for i, o in enumerate(MINI):
        if f < 235: t = f - PLOP; c = V((TX[0], TX[1] - .05, FOOT[TO].z + .445 * GS)); on = 0 < t < 11 and i < 7; a = math.pi * (i + .5) / 7; v = V((math.cos(a) * .026, -.008, .020 + .018 * math.sin(a))); p = c + v * t - V((0, 0, .0030)) * t * t; r = .024
        else:                              # sweat flying off the four strong ones
            g = (PE, MU, OL, TO)[i % 4]; w = (f - TOUCH - 2 - i * 1.9); t = w % 11; on = 0 < w and 0 < t < 9 and f < GIVE; s = 1 if (i // 4 + i) % 2 else -1; h = g.t.root.location + V((0, 0, (g.t.body.location.z + .10) * g.S)); p = h + V((s * (.27 + .022 * t), -.16, .05 + .022 * t - .0030 * t * t)); v = V((s, 0, 1 - .25 * t)); r = .022
        o.location = p; o.scale = (r,) * 3 if on else (0, 0, 0); o.rotation_euler = (0, math.atan2(-v.x, -v.z) if f >= 235 else 0, 0)
def goo(x, y, f):
    """height of the cheese; the slap of the lid squeezes a fat wave out in front"""
    x, y = np.asarray(x, float), np.asarray(y, float); z = ground(x, y); t = f - SPLAT
    if t < -1: return z
    a = eo((t + 1) / 3, 2); y0 = -1.58 - .14 * a - .04 * np.sin(x * 4); q = (y - y0) / np.where(y < y0, .34, .30); crown = (.215 + .22 * math.exp(-max(0, t - 1) / 2.5)) * a; return z + crown * np.exp(-q * q) * (1 + .20 * np.sin(x * 7 + 1) + .10 * np.sin(x * 15)) * st((1.65 - np.abs(x)) / .3) + .02 * math.exp(-max(0, t) / 5) * np.sin(y * 16 + t * 1.4) * (y < y0)
GB = [lathe(f"gb{i}", [(0, 1.7), (.14, 1.2), (.40, .65), (.68, .15), (.70, -.25), (.45, -.62), (0, -.78)], CHZ, "noline", 20, True) for i in range(20)]; [_hull(o, .09, taper=0.0) for o in GB]
CAPS_ = []
for g in (PE, TO, MU, OL):                 # a dollop of cheese on every head
    zt = {"pe": .20, "to": .185, "mu": .195, "ol": .285}[g.n]; o = lathe(g.n + "_dol", [(0, .055), (.06, .048), (.105, .022), (.125, -.012), (.10, -.03), (0, -.03)], CHZ, "noline", 26, True); o.scale.y = .75 if g is not PE else .62; o.location = (.03, -.015, zt); o.parent = g.t.body; _hull(o, .007, taper=0.0); d = T.ell(g.n + "_dd", (.026, .024, .065), (.09, g.t.y * .55 - .02, zt - .055), CHZ, c="noline", seg=14, rings=10); d.parent = g.t.body; _hull(d, .006, taper=0.0); CAPS_ += [o, *o.children, d, *d.children]
def splash(f):
    t = f - SPLAT
    for i, o in enumerate(GB):
        r = random.Random(i * 7 + 1); a = lerp(-1.15, 1.15, (i + .5) / len(GB)) + r.uniform(-.05, .05); v = V((a * .030 + r.uniform(-.01, .01), r.uniform(-.055, -.012), r.uniform(.060, .105))); p = V((a, -1.55, .12)) + v * max(0, t + 1) - V((0, 0, .0100)) * max(0, t + 1) ** 2; k = r.uniform(.030, .070) * min(1, max(0, 11 - t) / 4); on = t >= 0 and p.z > float(goo(p.x, p.y, f)) - .02; o.location = p; o.scale = (k * .85, k * .85, k * (1 + .06 * min(8, abs(v.z - .017 * t) * 90) / 2)) if on else (0, 0, 0); vz = v.z - .020 * t; o.rotation_euler = (0, math.atan2(-v.x, -vz), 0)
    for o in CAPS_: o.hide_render = f < PEEP

def fanpose(f):
    """the mushroom's basil fan: in his hand until the fright, then it drops"""
    a = math.sin(f * .55); h = MU.t.root.matrix_world.translation.copy(); t = f - HOP[MU]; c = V((FOOT[MU].x, FOOT[MU].y + .10, gz(FOOT[MU].x, FOOT[MU].y + .10) - .015)); g = CAR["h"]
    if t < 0: FAN.location = g + V((0, -.02, .0)); FAN.rotation_euler = (1.25 + .25 * a, 0, .55 + .12 * a)
    else: p = V((-.86, .02, 0)); u = min(1, t / 9); FAN.location = V(CAR.get("g", g)).lerp(V((p.x, p.y, gz(p.x, p.y) + .03)), u) + V((0, 0, .10 * math.sin(math.pi * u))); FAN.rotation_euler = (lerp(1.25, .05, u), 0, lerp(.55, 1.3, u))
    for o in FAN.children_recursive: o.hide_render = f >= SPLAT - 1
CAR = {}
def fanhand(f):
    br = math.sin(f * .11 + 3 * 1.7); s = V((FOOT[MU].x, FOOT[MU].y + .10, 0)); s.z = gz(s.x, s.y) - .015; bz = .235 + .008 * br + .03 * bump(f, CREAK + 1, 7); c = s + V((0, 0, bz * MU.S)); return V((c.x - .36, c.y - .10, c.z - .04 + .035 * math.sin(f * .55)))
CAR["g"] = fanhand(HOP[MU] - 1)

def anim(f):
    CAR["h"] = fanhand(f); [setattr(o, "hide_render", f < CUT2) for o in FRONT]; [setattr(o, "hide_render", f >= SPLAT) for o in SP0]; ceil_set(f); FL.set(goo(FL.x, FL.y, f) if f >= SPLAT - 1 else _g, ft)
    for g in (PE, TO, MU, OL): act(g, f)
    [setattr(o, "location", p + V((0, 0, max(0, float(goo(p.x, p.y, f)) - gz(p.x, p.y)) * 1.1))) for o, p in LOOSE]; steam(f); bubbles(f); drops(f); splash(f); fanpose(f); cams(f, CAMS)
CAMS = [(F0, 0, CUT1 - 1, (-.10, -4.75, 1.10), (0, .1, .56), 45, (.06, -4.35, 1.0), (0, .1, .70), 45, 0, 6., V((0, -.1, .5)), .2),
        (CUT1, 0, CUT2 - 1, (.50, -3.90, .42), (.02, 0, .88), 55, (.32, -3.75, .40), (.02, 0, .86), 55, -1.5, 6., V((0, -.1, .7)), .2),
        (CUT2, 0, GIVE - 2, (-.05, -4.95, .80), (0, 0, .66), 45, (0, -4.75, .50), (0, 0, .40), 45, 0, 6., V((0, -.2, .5)), .1),
        (GIVE - 2, 8, F1, (0, -5.60, 1.04), (0, -1.0, .12), 44, (0, -5.45, 1.04), (0, -1.0, .10), 44, 0, 6., V((0, -1.3, .2)), .3)]
KICKS += [(LURCH[0], .25), (LURCH[1], .25), (LURCH[2], .3), (SPLAT, 1.1)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), flush=True)
    run(anim, soft={CE.o, FL.o, *(x.o for g in (PE, TO, MU, OL) for x in (*g.arm, *g.leg))}, cut=False)
