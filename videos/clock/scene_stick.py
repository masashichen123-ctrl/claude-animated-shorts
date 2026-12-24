# "Why do clocks turn clockwise?" - long ago: a stick in the ground, a cartoon sun, and a shadow that goes round like a clock hand.
# World: +y is SOUTH (the sun is in front of us), -x is east, +x is west. Stick at the origin. Camera on the -y side, looking south: the sun goes left to right, the shadow right -> towards us -> left = clockwise from above.
import os, sys; os.environ["BLIGHT"] = "ancient"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "barber3d"))
import look
look.PRESETS["ancient"] = dict(top="#1d64d8", mid="#55a0f0", hor="#cfeafc", gnd="#8fbf6a", sun=(.16, .52, -1.0), col="#fff0d2", tint=(1.04, 1.0, 0.93), k=1.0)
from common import *
from common import _em, _hull, _add, _cyl

# ================================================================ timing: the only numbers to change when the voice moves (TIMING.md)
F0, F1 = 133, 488                         # on screen 137-484
WEND = 180                                # he has walked in ("people" 176)
LOOKUP = 187                              # "time" 189: he looks at the sun
LIFT, PLANT = 212, 226                    # "stick" 211: it goes up / "ground" 227: it goes in
TADA = 235                                # proud
CUT2 = 244                                # "The sun" 245-247
RISE, SET_ = 245, 336                     # the sun starts to climb, is high at "sky" 272, sinks during "crept around the stick" 307-332
RUN, STOP = 272, 294                      # the late one runs in
POINT = 295                               # "shadow" 296: the shadow is pointed out to him
SHEEP = 318                               # he sees it and is ashamed
CUT3 = 346                                # "And in the northern half" 347
D1 = (350, 398); NIGHT = (396, 416)       # first day seen from above, a short night
D2_ = (418, 473)                          # second day with the arrow: "always" 428, "goes around the same way" 442-470
WAY = 466                                 # both point at the arrow and cheer ("way" 470)

def k1(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: return lerp(a[1], b[1], e((f - a[0]) / (b[0] - a[0])))
    return ks[-1][1]
def kv(f, *ks): return V([k1(f, *[(q[0], q[1][i]) for q in ks]) for i in range(3)])
KM = 1.15                                 # the men are 15 % bigger than the stock figure: body measures scale along, feet still do not slide
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ (V(p) * KM)
_wf = J.walk_feet; J.walk_feet = lambda ph, st, lift: _wf(ph, st / KM, lift)
class Man(Act):
    def __init__(s, a): s.__dict__.update(a.__dict__); s.ch.root.scale = (KM,) * 3
    def loc(s, p): return tuple(V(super().loc(p)) / KM)
def grip(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > .015: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def hide(os_, on=True):
    for o in os_:
        for q in [o, *o.children_recursive]: q.hide_render = on
def lin(t): return max(0.0, min(1.0, t))
def soft_lin(t, k=.12):
    """even speed with a short soft start and stop"""
    t = lin(t); n = 1 / (1 - k)
    return n * t * t / (2 * k) if t < k else 1 - n * (1 - t) ** 2 / (2 * k) if t > 1 - k else n * (t - k / 2)
def melt(name, balls, mat, vox=.03, it=6):
    """balls of clay melted into one skin"""
    bm = bmesh.new()
    for c, r in balls:
        q = T.bm_sphere(1, 20, 12); q.transform(Matrix.Translation(V(c)) @ Matrix.Diagonal((*r, 1))); me = bpy.data.meshes.new("_t"); q.to_mesh(me); q.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj(name, bm, mat, "noline"); a = o.modifiers.new("v", "REMESH"); a.mode = "VOXEL"; a.voxel_size = vox; a.use_smooth_shade = True; b = o.modifiers.new("s", "SMOOTH"); b.iterations = it; b.factor = .5; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    if not me.materials: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return o

# ================================================================ the hillside
R = 1.02                                  # stone ring
GRASS = T.toon("cs_grass", "#ffffff", tex=P.plaster("cs_grass", "#86cf4c", seed=71, cracks=0, patches=0), shadow=(.45, .60, .72)); SOIL = T.toon("cs_soil", "#ffffff", tex=P.plaster("cs_soil", "#f3d596", seed=33, cracks=0, patches=0), shadow=(.70, .60, .74))
SOIL2 = T.toon("cs_soil2", "#c99a58"); WALLS = T.toon("cs_wall", "#ffffff", tex=P.tiles("cs_wall", "#d3c6b8", "#8a7a78", 6, bond=.5, seed=14, jit=22)); THATCH = T.toon("cs_thatch", "#ffffff", tex=P.planks("cs_thatch", "#eab95a", "#a8743a", 22, size=512, vertical=True, nails=False, grain=1.4)); REED = T.toon("cs_reed", "#ffffff", tex=P.planks("cs_reed", "#c9b46a", "#8a7440", 16, size=512, vertical=True, nails=False, grain=1.2))
DARKIN = T.flat("cs_dark", "#4a3040"); WOODD = T.toon("cs_wood", "#9a6238"); CLAY = T.toon("cs_clay", "#d9753f"); CLAY2 = T.toon("cs_clay2", "#b9543a"); ROCK = T.toon("cs_rock", "#ffffff", tex=P.plaster("cs_rock", "#b4aebc", seed=12, cracks=3, patches=0), shadow=(.62, .58, .78))
def disc(name, r, z, mat, c="noline", wob=.03, n=72, seed=0):
    bm = bmesh.new(); bm.faces.new([bm.verts.new(((r + wob * math.sin(5 * a + seed) + wob * .6 * math.sin(9 * a + 2 * seed)) * math.cos(a), (r + wob * math.sin(5 * a + seed) + wob * .6 * math.sin(9 * a + 2 * seed)) * math.sin(a), z)) for a in [math.tau * i / n for i in range(n)]]); o = T.mesh_obj(name, bm, mat, c, smooth=False); T.uv_box(o, 1.6); return o
def hut(n, x, y, r, h, yaw, wall, c=W, s=1.0):
    """round hut with a tall thatched cone roof in three steps, dark doorway with a wooden frame"""
    g = grp_root(n, x, y, c, yaw); g.scale = (s,) * 3; ps = []
    w = lathe(n + "w", [(0, 0), (r * 1.03, 0), (r, h), (0, h)], wall, c, 40); T.uv_box(w, 1.1); ps.append(w); pr = []
    for i in range(3): a = 1.34 - .42 * i; pr += [(r * a, h - .10 + .52 * r * i * 1.05), (r * (a - .36), h + .52 * r * (i + 1) * 1.05)]
    pr = [(0, h - .05), *pr[:-1], (0.04, h + .52 * r * 3.15), (0, h + .52 * r * 3.15)]; t = lathe(n + "t", pr, THATCH, c, 40); T.uv_box(t, .9); ps.append(t)
    ps.append(T.ell(n + "k", (.11 * r, .11 * r, .16 * r), (0, 0, h + 1.68 * r), WOODD, c=c, seg=14, rings=8))
    dw, dh = .30 * r + .12, h * .80; bm = bmesh.new(); N = 14; P_ = [(-dw, 0), (dw, 0)] + [(dw * math.cos(math.pi * i / N), dh - dw + dw * math.sin(math.pi * i / N)) for i in range(N + 1)]; bm.faces.new([bm.verts.new((px, -math.sqrt(max(0, (r * 1.045) ** 2 - px * px)) - .012, pz)) for px, pz in P_]); ps.append(T.mesh_obj(n + "d", bm, DARKIN, "noline", smooth=False))
    for i, (a, b) in enumerate(zip(P_[2:] + P_[:1], P_[1:2] + P_[2:])): f3 = lambda q: V((q[0], -math.sqrt(max(0, (r * 1.045) ** 2 - q[0] ** 2)) - .02, q[1])); ps.append(rod(f"{n}f{i}", f3(a), f3(b), .035, WOODD, c=c)) if i else None
    ps.append(rod(f"{n}f_", V((-dw, -math.sqrt((r * 1.045) ** 2 - dw * dw) - .02, 0)), V((-dw, -math.sqrt((r * 1.045) ** 2 - dw * dw) - .02, dh - dw)), .035, WOODD, c=c)); ps.append(rod(f"{n}fr", V((dw, -math.sqrt((r * 1.045) ** 2 - dw * dw) - .02, 0)), V((dw, -math.sqrt((r * 1.045) ** 2 - dw * dw) - .02, dh - dw)), .035, WOODD, c=c))
    for o in ps: o.parent = g
    return g
def pot(n, x, y, s, m, c=W):
    o = lathe(n, [(0, 0), (.10, 0), (.17, .10), (.18, .20), (.13, .31), (.075, .36), (.075, .40), (.11, .43), (.09, .43), (.05, .38), (0, .38)], m, c, 26, smooth=True); o.location = (x, y, 0); o.scale = (s,) * 3; b = lathe(n + "b", [(.181, .17), (.186, .18), (.186, .215), (.176, .225)], CREAM, "noline", 26); b.parent = o; return o
def scatter(rr, n, x0, x1, y0, y1, keep):
    out = []
    while len(out) < n:
        x, y = rr.uniform(x0, x1), rr.uniform(y0, y1)
        if keep(x, y): out.append((x, y))
    return out
def tufts(name, pts, mat, rr, h=.13):
    """little fans of grass blades, all in one mesh"""
    bm = bmesh.new()
    for x, y in pts:
        s = rr.uniform(.7, 1.25)
        for k in range(5):
            a = (k - 2) * .34 + rr.uniform(-.08, .08); H = h * s * (1 - .10 * abs(k - 2)); w = .015 * s; c = V((x + (k - 2) * .016, y + rr.uniform(-.012, .012), 0)); t = c + V((math.sin(a) * H, -.02, math.cos(a) * H))
            bm.faces.new([bm.verts.new(q) for q in (c + V((-w, 0, 0)), c + V((w, 0, 0)), t)])
    o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.visible_shadow = False; return o
def flowers(name, pts, col, rr):
    p, c, s = bmesh.new(), bmesh.new(), bmesh.new()
    for x, y in pts:
        h = rr.uniform(.07, .16); r = rr.uniform(.030, .044); a0 = rr.uniform(0, 2); n = V((0, -.62, .78)); u = V((1, 0, 0)); v = n.cross(u); q = V((x, y, h))
        for k in range(5): a = a0 + math.tau * k / 5; m = q + (u * math.cos(a) + v * math.sin(a)) * r * .8; p.faces.new([p.verts.new(m + (u * math.cos(b) + v * math.sin(b)) * r * .62) for b in [math.tau * i / 8 for i in range(8)]])
        c.faces.new([c.verts.new(q + n * .006 + (u * math.cos(b) + v * math.sin(b)) * r * .52) for b in [math.tau * i / 10 for i in range(10)]]); s.faces.new([s.verts.new(z) for z in (V((x - .006, y + .004, 0)), V((x + .006, y + .004, 0)), q + V((.004, .004, 0)), q + V((-.004, .004, 0)))])
    for bm, m, t in ((p, T.toon("cs_fl" + col[1:], col, ao=False), "p"), (c, T.toon("cs_flc", "#ffd23f" if col != "#ffd23f" else "#ff8a2b", ao=False), "c"), (s, T.toon("cs_stem", "#4f9a3a", ao=False), "s")): o = T.mesh_obj(name + t, bm, m, "noline", smooth=False); o.visible_shadow = False
def set_():
    g = T.box("ground", (60, 44, .1), (0, 12, -.05), GRASS, c="noline"); T.uv_box(g, 3.2); T.box("groundf", (400, 200, .1), (0, 120, -.09), tc("#7cc648"), c=FAR)
    disc("soilb", R + .245, .0015, SOIL2, wob=.022, seed=1); disc("soil", R + .22, .003, SOIL, wob=.022, seed=1)
    bm = bmesh.new(); A = [(.35, 1.1), (.75, 2.2), (.35, 3.6), (-.9, 4.7), (-1.7, 5.2)]; Q = []               # trodden path to the huts
    for i in range(41):
        t = i / 40 * (len(A) - 1); j = min(len(A) - 2, int(t)); u = t - j; p = [V((*A[max(0, min(len(A) - 1, j + k))], 0)) for k in (-1, 0, 1, 2)]; q = .5 * ((2 * p[1]) + (p[2] - p[0]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u * u + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * u ** 3); w = .24 + .03 * math.sin(i * 1.7); Q.append((bm.verts.new((q.x - w, q.y, .0008)), bm.verts.new((q.x + w, q.y, .0008))))
    for a, b in zip(Q, Q[1:]): bm.faces.new((a[0], a[1], b[1], b[0]))
    T.uv_box(T.mesh_obj("path", bm, SOIL, "noline", smooth=False), 1.6)
    hut("h0", -2.15, 5.6, .95, 1.05, .30, WALLS); hut("h1", 2.45, 7.2, 1.0, 1.05, -.25, REED); hut("h2", .55, 10.5, 1.05, 1.1, 0, WALLS); hut("h3", -4.6, 9.5, 1.0, 1.05, .3, REED, FAR); hut("h4", 5.4, 11.5, 1.1, 1.1, -.3, WALLS, FAR)
    for i, (x, y, rx, rz, col) in enumerate(((-15, 34, 15, 5.0, "#79c553"), (11, 40, 20, 6.2, "#64b558"), (34, 36, 16, 5.5, "#8acb58"), (-40, 48, 22, 7, "#6db36a"), (22, 62, 34, 9.5, "#7fb6a4"), (-12, 68, 36, 10, "#86b9c4"), (58, 54, 26, 9, "#76ba62"))): T.ell(f"hill{i}", (rx, 9, rz), (x, y, 0), tc(col), c=FAR, seg=40, rings=18)
    for i, (x, y, h, r) in enumerate(((-4.1, 6.4, 1.6, .95), (4.3, 5.6, 1.7, 1.0), (-1.0, 14, 1.9, 1.2), (3.2, 14.5, 2.0, 1.3), (-6.6, 13, 2.1, 1.4), (8.4, 15, 2.2, 1.4), (-3.4, 20, 2.0, 1.4), (6.4, 22, 2.2, 1.6), (1.4, 24, 2.1, 1.5), (-9, 24, 2.3, 1.6))): tree(f"tr{i}", x, y, h, W if y < 6.5 else FAR, r, i, low=y > 7)
    m = MB(); rr = random.Random(4)                                                                             # wattle fence
    for x0, y0, x1, y1, n in ((-4.4, 3.5, -1.75, 3.75, 9), (1.85, 4.2, 4.6, 3.9, 9)):
        for i in range(n): u = i / (n - 1); m.box((.06, .06, .62 + .06 * rr.random()), (lerp(x0, x1, u), lerp(y0, y1, u), .30))
        for q in range(4):
            for i in range(n - 1): a, b = i / (n - 1), (i + 1) / (n - 1); rod(f"wt{x0}{q}{i}", (lerp(x0, x1, a), lerp(y0, y1, a) + (.035 if (i + q) % 2 else -.035), .14 + .115 * q), (lerp(x0, x1, b), lerp(y0, y1, b) + (-.035 if (i + q) % 2 else .035), .14 + .115 * q), .030, WOODD)
    m.obj("fenceposts", WOODD, W)
    for i, (x, y, a, b, h) in enumerate(((-3.0, 2.6, .30, .24, .24), (-2.75, 2.35, .16, .14, .12), (2.9, 2.9, .34, .26, .26), (3.2, 2.5, .17, .15, .13), (-1.95, .1, .20, .16, .13), (-2.1, -.15, .11, .10, .07), (2.05, -.55, .18, .15, .12), (1.95, 8.8, .5, .4, .5))): blob(f"rk{i}", (a, b, h), (x, y, h * .45), ROCK, W, 40 + i, seg=16, rings=10)
    for i, (x, y, h, l) in enumerate(((-3.1, 11.5, 1.9, .06), (-2.2, 11.8, 2.1, -.04))): o = T.box(f"men{i}", (.55, .42, h), (x, y, h / 2), ROCK, c=FAR, rot=(0, l, .2)); 
    o = T.box("mentop", (1.75, .5, .34), (-2.65, 11.65, 2.12), ROCK, c=FAR, rot=(0, -.06, .2))
    pot("p0", -1.15, 4.35, 1.05, CLAY); pot("p1", -.80, 4.55, .75, CLAY2); pot("p2", 1.62, 5.7, 1.1, CLAY2)
    rr = random.Random(9); keep = lambda x, y: math.hypot(x, y) > R + .52 and not (.0 < x < 1.1 and 1.0 < y < 3.2)
    tufts("tf0", scatter(rr, 150, -3.4, 3.4, -2.3, 5, keep), T.toon("cs_tf0", "#5fb23c", ao=False), rr); tufts("tf1", scatter(rr, 120, -3.4, 3.4, -2.3, 5, keep), T.toon("cs_tf1", "#a9e060", ao=False), rr, .10); tufts("tf2", scatter(rr, 90, -6, 7, 5, 12, keep), T.toon("cs_tf0", "#5fb23c", ao=False), rr, .18)
    for i, (col, n) in enumerate((("#ff5f7e", 26), ("#ffffff", 34), ("#ffd23f", 26), ("#b06be0", 22))): flowers(f"fl{i}", scatter(rr, n, -3.0, 3.0, -2.2, 4.4, keep), col, rr)
set_()
CLR = _em("cloudroot"); _b = set(bpy.data.objects)
for i, a in enumerate(((-46, 150, 34, 7), (-14, 158, 52, 9), (24, 150, 40, 7), (52, 160, 60, 10), (-74, 156, 58, 9), (80, 150, 36, 8))): cloud(f"cl{i}", *a, 310 + i)
for o in set(bpy.data.objects) - _b: o.parent = CLR

# ================================================================ stick, ring, sun, arrow
H = 1.0
SK = Stick("sk", H, .036); STN = SK.ring(R, 12, .085); [setattr(o, 'parent', None) for o in STN]; STB = [(o.location.copy(), o.scale.copy()) for o in STN]
SK.sh.parent = None; SHA = T.flat("cs_shade", "#3a3352", 1.0, alpha=1.0); SK.sh.data.materials[0] = SHA; SHMIX = [n for n in SHA.node_tree.nodes if n.type == "MIX_SHADER"][0]
SUN = Sun("sun", 1.0); [setattr(n.inputs["Strength"], "default_value", 1.22) for m_ in ("sunrim", "sunface") for n in bpy.data.materials[m_].node_tree.nodes if n.type == "EMISSION"]      # the lens vignette dulls the upper corners
SX, SY, SZ0, SZ1 = 1.30, .72, 1.95, 3.32      # the sun seen from the stick: a small arc right behind it; drawn far away on the same line of sight, so sun, stick top and shadow end always lie on one line
def sun_at(u):
    """u = 0 morning .. 1 evening. Returns the near sun point, shadow angle (clockwise from above), shadow length"""
    return sun_from(V((-SX * math.cos(math.pi * u), SY, SZ0 + (SZ1 - SZ0) * max(0, math.sin(math.pi * u)) ** .8)))
def sun_from(p):
    a = math.atan2(-p.x, -p.y) % math.tau; d = math.hypot(p.x, p.y); return p, a, 1.45 * H * d / (p.z - H)
def show_sun(p, f, k=13.0, r=.36):
    c = cam.location; q = c + (V(p) - c) * k; SUN.root.location = q; SUN.root.scale = (r * k,) * 3; SUN.root.rotation_euler = (c - q).to_track_quat("-Y", "Z").to_euler(); SUN.spin(f * 2.2)
def shadow(a, L, z0=0.0, wide=1.0, alpha=1.0):
    """z0 = height of the stick's lower end above the ground: the shadow of a lifted stick lies further out and meets the foot when it lands"""
    SK.set(a, L); q = L / H * z0; SK.sh.location = (SK.root.location.x + math.sin(a) * q, SK.root.location.y + math.cos(a) * q, .006); SK.sh.scale.x = wide; SHMIX.inputs[0].default_value = alpha; SK.sh.hide_render = alpha < .02
def _arrow(name, mat, grow, z):
    bm = bmesh.new(); bm.verts.new((0, 0, -9)); o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.visible_shadow = False; o["g"] = grow; o["z"] = z; return o
AR = [_arrow("ar0", INKF, .020, .020), _arrow("ar1", T.flat("cs_arrow", "#ff5a2e", 1.0), 0, .026), _arrow("ar2", T.flat("cs_arrow2", "#ffa03c", 1.0), -.034, .031)]
RA = R + .285
def arrow(a0, a1, w=.062):
    """curved arrow on the ground from angle a0 to a1 (clockwise from above), head at a1"""
    for o in AR:
        me = o.data; g = o["g"]; me.clear_geometry(); on = a1 - a0 > .05; o.hide_render = not on
        if not on: continue
        hl = min(.24, (a1 - a0) * .6); n = 48; vs, fs = [], []; b1 = a1 - hl; q0 = a0 - g / RA; p = lambda a, r: (math.sin(a) * r, math.cos(a) * r, o["z"])
        for i in range(n + 1): a = lerp(q0, b1 + .01, i / n); vs += [p(a, RA - w - g), p(a, RA + w + g)]
        fs = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]; k = len(vs); hw = w * 2.15; m = 8; gg = g * 1.25
        for i in range(m + 1): u = i / m; a = lerp(b1 - gg / RA, a1 + 1.7 * gg / RA, u); c = (hw + 1.6 * gg) * (1 - u); vs += [p(a, RA - c), p(a, RA + c)]
        fs += [(k + 2 * i, k + 2 * i + 1, k + 2 * i + 3, k + 2 * i + 2) for i in range(m)]; me.from_pydata(vs, [], fs); me.update()

# ================================================================ sheep and its bush
WOOL = soft("cswool", "#fffaf0", shade=(.78, .76, .92), lo=0., hi=1.2); SKINB = soft("csface", "#4a3d54", shade=(.60, .55, .78), lo=0., hi=1.25); PINK = soft("cspink", "#f59aa8"); WHT = T.flat("cs_eye", "#ffffff")
class Sheep:
    """woolly sheep, faces -x, root on the ground under the middle. pose(nod 0 = head up .. 1 = mouth on the ground, turn, chew, fat, hop)"""
    def __init__(s, n="shp", k=1.0, lod=1.0):
        s.root = _em(n); s.root.scale = (k,) * 3; s.b = _em(n + "_b"); s.b.parent = s.root; rr = random.Random(5); balls = [((0, 0, 0), (.27, .19, .19))]
        for i in range(26):
            z = 1 - 2 * (i + .5) / 26; q = math.sqrt(1 - z * z); a = i * 2.39996; balls.append(((.265 * q * math.cos(a), .185 * q * math.sin(a), .175 * z), (.088,) * 3))
        o = melt(n + "_w", balls, WOOL, .020, 3); o.parent = s.b; _hull(o, .012, taper=.2); s.b.location = (0, 0, .42)
        t = T.ell(n + "_t", (.060, .055, .065), (.31, 0, .06), WOOL, c="noline", seg=16, rings=10); t.parent = s.b; _hull(t, .009, taper=.2); s.legs = []
        for i, (x, y) in enumerate(((-.15, -.09), (-.15, .09), (.15, -.09), (.15, .09))): e = _em(f"{n}_l{i}"); e.parent = s.root; e.location = (x, y, .32); l = rod(f"{n}_lg{i}", (0, 0, .02), (0, 0, -.30), .024, SKINB, c="noline"); l.parent = e; h = _cyl(f"{n}_hf{i}", .031, .045, (0, 0, -.297), INKF); h.parent = e; s.legs.append(e)
        s.hd = _em(n + "_h"); s.hd.parent = s.root; s.hd.rotation_mode = "ZYX"; h = T.ell(n + "_hh", (.150, .088, .092), (-.135, 0, 0), SKINB, c="noline", seg=26, rings=16)
        for v in h.data.vertices: q = max(0, -v.co.x / .150); v.co.y *= 1 - .22 * q; v.co.z *= 1 - .16 * q
        P_ = [(h, .011), (T.ell(n + "_top", (.085, .085, .062), (-.055, 0, .075), WOOL, c="noline", seg=18, rings=10), .009)]
        for sy in (-1, 1):
            e = T.ell(f"{n}_e{sy}", (.070, .020, .034), (-.045, sy * .125, .035), SKINB, c="noline", seg=16, rings=8); e.rotation_euler = (sy * -.45, 0, sy * 1.05); P_.append((e, .007))
            P_.append((T.ell(f"{n}_y{sy}", (.036, .020, .040), (-.150, sy * .072, .032), WHT, c="noline", seg=16, rings=10), .005)); P_.append((T.ell(f"{n}_p{sy}", (.017, .012, .020), (-.166, sy * .088, .030), INKF, c="noline", seg=12, rings=8), 0)); P_.append((T.ell(f"{n}_n{sy}", (.007, .009, .011), (-.283, sy * .024, .014), INKF, c="noline", seg=8, rings=6), 0))
        for o, ol in P_: o.parent = s.hd; _hull(o, ol, taper=.1) if ol else None
        s.jaw = T.ell(n + "_j", (.085, .058, .036), (-.175, 0, -.070), SKINB, c="noline", seg=18, rings=10); s.jaw.parent = s.hd; _hull(s.jaw, .009, taper=.1); s.leaf = blob(n + "_lf", (.040, .022, .030), (-.275, -.01, -.045), LEAF[2], "noline", 3, 10, 7); s.leaf.parent = s.hd; _hull(s.leaf, .006, taper=0)
    def pose(s, x, y, yaw, f, nod=0.0, turn=0.0, chew=0.0, fat=1.0, hop=0.0, leaf=0.0, up=0.0):
        s.root.location = (x, y, hop); s.root.rotation_euler = (0, 0, D2(yaw)); b = .008 * math.sin(f * .16); s.b.scale = (1 + .4 * (fat - 1), fat + b, fat + b); s.b.location.z = .42 + .10 * (fat - 1)
        s.hd.location = (-.27, 0, lerp(.56, .36, nod)); s.hd.rotation_euler = (0, lerp(.10, -.95, nod) + up, turn); c = chew * (.5 + .5 * math.sin(f * .95)); s.jaw.location = (-.175, chew * .010 * math.cos(f * .95), -.070 - .024 * c); s.leaf.scale = (max(1e-3, leaf),) * 3; s.leaf.hide_render = leaf < .02
        for i, l in enumerate(s.legs): l.rotation_euler = (0, (.35 if i < 2 else -.35) * min(1, hop * 8), 0)
LOW = [_em("low")]                        # things on the grass in front, only for the view from above
def low():
    g = LOW[0]; p = pot("p3", 0, 0, .95, CLAY); p.parent = g; p.location = (.98, -2.05, 0); q = lathe("bskt", [(0, 0), (.15, 0), (.21, .16), (.19, .16), (.14, .03), (0, .03)], T.toon("cs_bsk", "#ffffff", tex=P.tiles("cs_bsk", "#d79a4c", "#8a5a2c", 7, bond=.5, seed=3)), W, 28); T.uv_box(q, .35); q.parent = g; q.location = (.58, -2.12, 0); rr = random.Random(1)
    for i in range(7): a = i * 2.4; k = .095 * (i > 0); o = T.ell(f"apl{i}", (.058, .058, .054), (.58 + k * math.cos(a), -2.12 + k * math.sin(a), .15 + .03 * (i == 0)), T.toon(("cs_ap0", "cs_ap1")[i % 2], ("#e8354a", "#b9d83c")[i % 2], gloss=.4), c="noline", seg=16, rings=10); o.parent = g; _hull(o, .007, taper=0)
    for i, (x, y, k) in enumerate(((.15, -2.35, .11), (-1.12, -1.55, .13), (.30, -2.28, .07))): o = blob(f"lrk{i}", (k * 1.3, k, k * .7), (x, y, k * .3), ROCK, W, 80 + i, 14, 9); o.parent = g
    k_ = lambda x, y: math.hypot(x, y) > R + .5 and all(math.hypot(x - a, y - b) > c for a, b, c in ((.98, -2.05, .34), (.58, -2.12, .36), (.15, -2.35, .28), (-1.12, -1.55, .30), (.30, -2.28, .2), (-.72, -1.98, .3))); f_ = random.Random(21)
    for o in (tufts("ltf", scatter(f_, 26, -1.5, 1.5, -2.7, -1.2, k_), T.toon("cs_tf0", "#5fb23c", ao=False), f_, .15), tufts("ltg", scatter(f_, 22, -1.5, 1.5, -2.7, -1.2, k_), T.toon("cs_tf1", "#a9e060", ao=False), f_, .12)): o.parent = g
    n0 = set(bpy.data.objects)
    for i, (col, n) in enumerate((("#ff5f7e", 9), ("#ffffff", 9), ("#b06be0", 7))): flowers(f"lf{i}", scatter(f_, n, -1.5, 1.5, -2.7, -1.2, k_), col, f_)
    for o in set(bpy.data.objects) - n0: o.parent = g
low()
SH = Sheep(); S2 = Sheep("sh2", .9); S3 = Sheep("sh3", .9)
S2.pose(-3.1, 6.3, 200, 0, nod=.95); S3.pose(3.5, 9.6, 20, 0, nod=.1)
BU = _em("bush"); BLB = []; rr = random.Random(2)
for i in range(6): a = i * 1.05; q = rod(f"tw{i}", (.03 * math.cos(a), .03 * math.sin(a), 0), (.15 * math.cos(a), .12 * math.sin(a), .27 + .05 * (i % 2)), .011, WOODD, c="noline"); q.parent = BU; _hull(q, .004, taper=0) if 0 else None
for i, (x, y, z, r) in enumerate(((.19, -.03, .15, .125), (.15, .02, .34, .125), (.05, -.10, .22, .14), (.02, .06, .44, .125), (-.10, -.05, .34, .13), (-.18, .0, .16, .135), (-.02, .10, .17, .14))):          # eaten in this order, from the sheep's side
    o = blob(f"bl{i}", (r, r, r * .95), (x, y, z), LEAF[i % 3], "noline", 90 + i, 16, 10); o.parent = BU; _hull(o, .010, taper=.2); BLB.append(o)
    for j in range(3): a = j * 2.2 + i; b = T.ell(f"by{i}{j}", (.017,) * 3, (r * .92 * math.cos(a) * .8, -r * .80, r * .55 * math.sin(a)), T.toon("cs_berry", "#e8354a"), c="noline", seg=10, rings=6); b.parent = o
BX, BY = -.22, 2.35                       # where the bush stands; the sheep is on its right, facing it
BITES = [257, 271, 285, 299, 314, 330]    # leaves go one ball at a time
def sheep_eat(f, only=None):
    n = 0; nod, up = .25, 0.0; leaf = 0.0; ch = 1.0
    for i, b in enumerate(BITES):
        u = lin((f - b) / 3); o = BLB[i]; o.scale = (max(1e-3, 1 - u),) * 3; hide([o], u >= 1); n += u
        w = 1 - abs(f - b - 1) / 5
        if w > 0: nod = lerp(.25, (.80, .42, .72, .30, .50, .85)[i], ss(w))
        if 2 < f - b < 11: leaf = 1 - lin((f - b - 5) / 6)
    st = .30 * ss((f - BITES[2]) / 10) * .55 + .12 * ss((f - BITES[4] + 6) / 8); SH.pose(BX + .74 - st, BY, 6, f, nod=nod, chew=ch, fat=1 + .055 * n, leaf=leaf); return n

# ================================================================ cast, dust, sweat
A = Man(ancient("an")); B_ = Man(ancient("ab", shirt="#7fa05a", hair="#d8923a", seed=9, moustache=True)); MEN = [A, B_]
def fur(ch, col, m2):
    """rope belt"""
    b = lathe(ch.name + "_rb", [(C.TOR_RX * .985, -.105), (C.TOR_RX * 1.05, -.105), (C.TOR_RX * 1.05, -.080), (C.TOR_RX * .985, -.080)], soft("csrope", col), "noline", 40); b.scale.y = C.TOR_RY / C.TOR_RX; b.parent = ch.torso; _hull(b, .004, taper=0)
    k = T.ell(ch.name + "_rk", (.020,) * 3, (.045, -C.TOR_RY * 1.02, -.095), soft("csrope", col), c="noline", seg=12, rings=8); k.parent = ch.torso; _hull(k, .004, taper=0)
    for i, x in enumerate((.036, .058)): q = rod(f"{ch.name}_re{i}", (x, -C.TOR_RY * 1.05, -.10), (x + (i - .5) * .02, -C.TOR_RY * 1.07, -.17), .007, soft("csrope", col), c="noline"); q.parent = ch.torso
fur(A.ch, "#fff0c8", 0); fur(B_.ch, "#fff0c8", 0)
DUST = puffs(9); RUNP = puffs(6)
for i, o in enumerate(DUST + RUNP):
    o.name = f"dst{i}"; o.data.materials[0] = soft("csdust", "#fbe6bd", shade=(.80, .70, .74), lo=.1, hi=1.4); o.visible_shadow = False
SW = [drop(f"sw{i}", "#7fd0ff", 1.5) for i in range(3)]
for o in SW: _hull(o, .005, taper=0); o.visible_shadow = False
def zero(os_):
    for o in os_: o.scale = (0, 0, 0)

# ================================================================ shot 1: the stick goes into the ground
SPOT_A = V((.34, .12, 0)); WALK1 = Walk([(-.60, .38), (.34, .12)], F0 - 6, WEND - 4, stride=.38)
YA = -16                                  # he is turned towards the stick, which stands left of him in the picture
U1 = .15                                  # sun low on the left, shadow to the right
def shot_plant(f):
    t_ = lin((f - F0) / 100); p, a, L = sun_from(V((-.74 + .05 * t_, .75, 2.58 + .04 * t_))); up = 0.0; g = lambda z: SK.root.matrix_world @ V((.0, 0, z))
    if f < WEND:                           # walking staff: tip lifts and lands with the steps
        WALK1.go(A, f, yaw_end=YA, expr="smile"); st = abs(math.sin(WALK1.dist(f) / (2 * WALK1.st) * math.pi)); z0 = .035 * st * (1 if f < WEND - 4 else 0) + .02
        base = wp(A, (-.235, -.13, 0)); SK.root.location = (base.x, base.y, z0); SK.root.rotation_euler = (0, 0, 0)
    else:
        base1 = wp(A.at(*SPOT_A[:2], YA), (-.235, -.13, 0)); m = ss((f - LIFT + 20) / 14); up = k1(f, (LIFT - 6, 0), (LIFT + 5, 1), (PLANT - 3, 1.0)); dn = ss((f - PLANT + 3) / 3.0) if f < PLANT else 1
        z0 = .02 + .38 * up; z0 = z0 * (1 - dn); x = lerp(base1.x, 0, m); y = lerp(base1.y, 0, m); SK.root.location = (x, y, z0); wb = .10 * math.exp(-(f - PLANT) / 5) * math.sin((f - PLANT) * 1.5) if f >= PLANT else 0; SK.root.rotation_euler = (0, wb, 0)
    bpy.context.view_layer.update(); hop = k1(f, (LIFT, 0), (PLANT - 4, .13), (PLANT, 0), e=lambda t: math.sin(t * math.pi / 2) if f < PLANT - 4 else t * t) if LIFT < f < PLANT else 0; sq = 1 - .20 * math.exp(-max(0, f - PLANT) / 4) if f >= PLANT else 1
    if f >= WEND:
        look = ss((f - LOOKUP + 4) / 6) * (1 - ss((f - LIFT + 7) / 6)); two = ss((f - LIFT + 12) / 7); td = ss((f - TADA) / 7)
        r = g(.68 if 0 else lerp(.70, .60, two)); l = wp(A, (.19, -.05, .55)); shade = wp(A, (.175, -.19, 1.20)); l = l.lerp(shade, look) if f < LIFT - 12 else shade.lerp(g(.72), two)
        if f >= TADA: r = g(.66); l = g(.72).lerp(wp(A, (.235, -.03, .73)), td); 
        ex = "smile" if f < LOOKUP else "skeptical" if f < LIFT - 10 else "angry" if f < PLANT else "pained" if f < PLANT + 5 else "grin" if f < TADA + 4 else "happy"
        A.at(*SPOT_A[:2], YA, hop); A.pose(f, ex, armL=l, armR=r, head_nod=-.20 * look + .22 * (ss((f - PLANT + 3) / 3) * (1 - ss((f - PLANT - 7) / 6))), head_yaw=-.30 * look + .16 * td, lean=.06 * two * (1 - td) + .10 * (1 if PLANT <= f < PLANT + 6 else 0), squash=sq, head_tilt=.07 * td * math.sin((f - TADA) * .22), bob=-.05 * (1 - sq) * 4); grip(A, f, R=r)
    else: r = g(.70); WALK1.go(A, f, yaw_end=YA, expr="smile", armR=r); grip(A, f, R=r)
    shadow(a, L, SK.root.location.z)
    for i, o in enumerate(DUST):          # dust jumps out low to both sides
        q = (f - PLANT - .3 * (i % 3)) / 17; e = eo(q, 2.6); ang = math.pi * (1.0 + 1.0 * i / 8) + .2; k = (.085 + .03 * (i % 2)) * min(1, q * 6) * max(0, 1 - q) ** .8 if 0 < q < 1 else 0
        o.location = V((math.cos(ang) * (.10 + .44 * e), math.sin(ang) * (.06 + .26 * e), .05 + .11 * e * (1 + .4 * (i % 3)))); o.scale = (k,) * 3; o.rotation_euler = (0, .4 * math.sin(i * 2) + q * .5, 0)
    show_sun(p, f, r=.235)
    j = lin((f - PLANT) / 9); SH.pose(1.02, 2.45, 12, f, nod=.10 if f >= PLANT - 1 else .55 + .25 * math.sin(f * .16), chew=1 if f < PLANT else 0, hop=.16 * math.sin(math.pi * j) if 0 < j < 1 else 0, turn=.55 * ss((f - PLANT) / 5)); BU.location = (.34, 2.45, 0)
    S3.pose(-.80, 3.1, 168, f, nod=.10 if f >= PLANT - 1 else .85, chew=1 if f < PLANT else 0, hop=.20 * math.sin(math.pi * lin((f - PLANT - 2) / 10)), turn=-.5 * ss((f - PLANT) / 5))
    for i, o in enumerate(STN):           # the ring jumps with the blow
        b, s = STB[i]; q = f - PLANT - 1 - (i % 3); o.location = b + V((0, 0, .05 * math.sin(math.pi * q / 6) if 0 < q < 6 else 0)); o.scale = s

# ================================================================ shot 2: one day in one breath
WALK2 = Walk([(-2.45, .95), (-1.55, .80), (-.98, .74)], RUN, STOP, stride=.42)
_v = [k1(q, (RISE, 0), (RISE + 5, 1), (272, 1), (282, .22), (298, .22), (306, .85), (SET_ - 5, .85), (SET_ + 3, .05)) for q in range(RISE, F1 + 1)]; _c = [sum(_v[:i]) for i in range(len(_v))]
def dayu(f): return _c[max(0, min(len(_c) - 1, f - RISE))] / _c[SET_ - RISE]       # quick, a breath at noon, quick again
def day(f): return U1 + (.85 - U1) * dayu(f)
def shot_day(f):
    p, a, L = sun_at(day(f)); SK.root.location = (0, 0, 0); SK.root.rotation_euler = (0, 0, 0); shadow(a, L); show_sun(p, f); BU.location = (BX, BY, 0); sheep_eat(f); S3.pose(-.80, 3.1, 168, f, nod=.85 + .08 * math.sin(f * .11), chew=1); CLR.location.x = 26 * dayu(f); tip = SK.tip()
    A.at(.98, .74, -14); pt = ss((f - POINT + 5) / 6); d = (tip + V((0, 0, .05)) - wp(A, (-.105, 0, .87))).normalized(); tap = .035 * abs(math.sin((f - POINT + 28) * .42)) if POINT - 32 < f < POINT - 4 else 0
    hip_l, hip_r = wp(A, (.21, -.03, .70)), wp(A, (-.21, -.03, .70)); ex = "smile" if f < POINT - 34 else "bored" if f < POINT - 16 else "skeptical" if f < POINT - 2 else "angry" if f < POINT + 22 else "smug"
    pl = wp(A, (-.105, 0, .87)) + d * KM * (.385 + .012 * math.sin(f * .7)); hr = hip_r.lerp(pl, pt)
    A.pose(f, ex, armL=hip_l, armR=hr, legs=((.085, 0, tap), (-.085, 0, 0)), head_yaw=k1(f, (CUT2, -.62), (POINT - 28, -.20), (POINT - 16, -.95), (POINT, -.85), (POINT + 10, -.60)), head_nod=k1(f, (CUT2, -.16), (POINT - 28, -.12), (POINT - 16, 0), (POINT - 4, 0), (POINT + 2, .16), (POINT + 10, .02)), head_tilt=.05 * math.sin(f * .13), lean=.10 * pt)
    if f < RUN: B_.hide(); zero(RUNP); zero(SW)
    else:
        if f < STOP + 4: WALK2.go(B_, f, yaw_end=20, expr="worried" if f < STOP else "nervous", armL=(.22, -.12 + .16 * math.sin(f * .9), .70), armR=(-.22, -.12 - .16 * math.sin(f * .9), .70)) if f < STOP - 3 else WALK2.go(B_, f, yaw_end=20, expr="nervous")
        else:
            lk = ss((f - SHEEP + 10) / 6); sh = ss((f - SHEEP) / 7); pf = .02 * abs(math.sin(f * .45)) * (1 - sh); B_.at(-.98, .74, 20); hx = wp(B_, (.20, -.13, 1.36)); B_.pose(f, "nervous" if f < STOP + 8 else "shock" if f < SHEEP else "worried" if f < SHEEP + 10 else "nervous", armR=wp(B_, (-.19, -.02, .60)).lerp(wp(B_, (-.25, -.10, .88)), (1 - ss((f - SHEEP) / 6)) * ss((f - STOP - 7) / 4)), armL=wp(B_, (.19, -.02, .60)).lerp(hx + V((.015 * math.sin(f * .8), 0, 0)), sh), head_yaw=.30 * lk * (1 - .5 * sh), head_nod=.26 * lk * (1 - .4 * sh), head_tilt=.09 * sh, bob=pf, lean=.06 * lk)
        u = (f - RUN) / 1.0
        for i, o in enumerate(RUNP):
            t0 = RUN + 3 + i * 3.2; q = (f - t0) / 14
            if 0 < q < 1: c = WALK2.pos(WALK2.dist(t0)); k = .085 * min(1, q * 5) * (1 - q) ** .7; o.location = (c.x - .15 - .15 * q, c.y + .02, .07 + .16 * q); o.scale = (k,) * 3; o.rotation_euler = (0, q + i, 0)
            else: o.scale = (0, 0, 0)
        h = head(B_)
        for i, o in enumerate(SW):
            q = ((f - RUN) + i * 6) % 18 / 18; on = f < SHEEP + 16; s = .95 * math.sin(math.pi * q) if on else 0; sd = (-1, 1, 1)[i]; o.location = h + V((sd * (.27 + .20 * q), -.05, .16 + .20 * q - .42 * q * q + (.08 if i == 2 else 0))); o.scale = (max(1e-4, s),) * 3; o.rotation_euler = (0, sd * .7, 0)

# ================================================================ shot 3: from above, like a clock
def dusk(d):
    """the short night: the whole picture goes dark and blue and back, smoothly"""
    v = sc.view_settings; v.exposure = -1.8 * d; v.use_white_balance = d > 0; v.white_balance_temperature = lerp(6500, 4300, d)
def sweep(f):
    """shadow angle and length on the two days: 62 degrees in the morning, 180 at noon, 298 in the evening"""
    g = lambda q, k: math.radians(lerp(62, 298, soft_lin((f - q[0]) / (q[1] - q[0]), k)))
    a = g(D1, .08) if f < (NIGHT[0] + NIGHT[1]) / 2 else g(D2_, .10); L = lerp(.62, 1.0, abs(math.sin((a - math.pi) * .74)) ** 1.3) * (R - .02) * 1.02; return a, L
def shot_top(f):
    a, L = sweep(f); n = (f - NIGHT[0]) / (NIGHT[1] - NIGHT[0]); dark = math.sin(math.pi * lin(n)) ** 1.2 if 0 < n < 1 else 0.0; al = 1 - lin(dark * 1.6)
    if f >= CUT3: dusk(dark)
    SK.root.location = (0, 0, 0); SK.root.rotation_euler = (0, 0, 0); shadow(a, L, alpha=al, wide=1.35)
    arrow(math.radians(62), a + .02 if f >= D2_[0] + 4 else 0)
    for i, o in enumerate(STN):           # a stone hops a little when the shadow points at it
        b, s = STB[i]; ai = math.tau * i / 12; d = (a - ai); q = math.exp(-(d / .16) ** 2) * al; o.location = b + V((0, 0, .035 * q)); o.scale = s * (1 + .16 * q)
    tip = SK.tip(); az = a - math.pi       # -: morning side (right of the picture) .. +: evening side
    ha = V((math.sin(a + .1) * RA, math.cos(a + .1) * RA, .03)); wv = ss((f - WAY + 7) / 7); jp = abs(math.sin((f - WAY) * .33)) * wv      # head of the arrow
    for m, x, yw, pn, s_, ph in ((A, .82, -24, -1, 1, 0), (B_, -.90, 24, 1, -1, .6)):        # pn: the arm that follows the shadow (+1 = left hand)
        m.at(x, 1.30, yw, .055 * abs(math.sin((f - WAY) * .33 + ph)) * wv); aim = lambda t, sx: wp(m, (.105 * sx, 0, .87)) + (t - wp(m, (.105 * sx, 0, .87))).normalized() * .385 * KM
        up = lambda sx: wp(m, (.42 * sx, -.05, 1.09 + .035 * math.sin(f * .66 + ph))); hip = lambda sx: wp(m, (.21 * sx, -.03, .70)); hy = math.atan2(tip.x - m.x, -(tip.y - m.y)) - m.yaw
        L_, R_ = (hip(1).lerp(up(1), wv), aim(tip, -1).lerp(aim(ha, -1), wv)) if m is A else (aim(tip, 1).lerp(up(1), wv), hip(-1).lerp(aim(ha, -1), wv))      # one hand on the arrow, one up in the air
        ex = ("smile" if f < 414 else "grin" if f < WAY else "laugh") if m is A else ("neutral" if f < 366 else "shock" if f < 396 else "smile" if f < 434 else "grin" if f < WAY else "laugh")
        m.pose(f, ex, armL=L_, armR=R_, head_yaw=max(-.8, min(.8, hy * .75)) * (1 - .5 * wv), head_nod=lerp(-.05, -.34, wv), head_tilt=.05 * math.sin(f * .16 + x))
    BU.location = (-.40, 2.20, 0); hide(BLB[:6]); hide(LOW, False); S3.pose(3.5, 9.6, 20, f); S2.root.scale = (.62,) * 3; S2.pose(-.72, -1.98, 200, f, nod=.93, turn=.2 * math.sin(f * .05), chew=1); S2.root.scale = (.62,) * 3
    SH.pose(BX + .50, 2.25, 20, f, nod=.15, chew=1, fat=1.34, turn=.35 + .5 * az * .5, leaf=0)

# ================================================================ cameras
HA = lambda: head(A); MID = V((0, .3, .7))
CAMS = [(F0, 0, CUT2, (.24, -4.15, 1.50), (-.02, .10, 1.16), 46, (.06, -3.85, 1.48), (.0, .10, 1.18), 46, 0, 4.0, HA, .2),
        (CUT2, 0, CUT3, (.10, -5.55, 2.25), (.0, .40, 1.42), 46, (-.05, -5.10, 2.22), (.0, .40, 1.40), 46, 0, 5.0, MID, .15),
        (CUT3, 0, F1, (.10, -3.85, 5.45), (.0, -.20, .0), 46.5, (.0, -3.45, 5.45), (.0, -.20, .0), 46, 0, 8.0, V((0, 0, .1)), .15)]
KICKS += [(PLANT, .55)]
def anim(f):
    cams(f, CAMS); zero(DUST + RUNP + SW); dusk(0); CLR.location.x = 0; arrow(0, 0); hide([SUN.root], f >= CUT3); hide(LOW)
    S2.root.scale = (.9,) * 3; S2.pose(-3.1, 6.3, 200, f, nod=.95, chew=1); hide(BLB, False)
    for o in BLB: o.scale = (1, 1, 1)
    if f < CUT2: B_.hide(); shot_plant(f)
    elif f < CUT3: shot_day(f)
    else: shot_top(f)
    cams(f, CAMS)
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), flush=True)
    run(anim, soft={*AR, SK.sh, *STN})
