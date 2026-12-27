# "Where does the name of the flying disc come from?" in the Blender look: the pie, the tin, the discs, the cast, garden parts. Import after setting BLIGHT.
# (called fkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain). Every outline is a hull, the slow line pass stays off (tkit.run2).
import os, sys, ast
_F = os.path.dirname(os.path.abspath(__file__)); _V = os.path.join(_F, ".."); sys.path.append(os.path.join(_V, "teddybear3d")); sys.path.insert(1, os.path.join(_V, "barber3d"))
import look as _L0
_L0.PRESETS["dusk"] = dict(top="#2a2466", mid="#7a4a9a", hor="#ff9a6a", gnd="#4a3560", sun=(.40, .62, -.62), col="#ffd2b0", tint=(1.02, .93, .98), k=1.)
_L0.PRESETS["bakery"] = dict(top="#5aa8f0", mid="#a8dcff", hor="#ffe6c0", gnd="#a8786a", sun=(.42, .74, -.60), col="#ffe0b0", tint=(1.09, .98, .84), k=1.)
_L0.PRESETS["beach"] = dict(top="#1478e0", mid="#48b8f4", hor="#d8f6ff", gnd="#e8c890", sun=(.50, .72, -.52), col="#fff4da", tint=(1.05, 1.01, .92), k=1.)
_L0.PRESETS["toyoff"] = dict(top="#3a6ac8", mid="#7ab8f0", hor="#e0f0ff", gnd="#5a4a80", sun=(-.46, .74, -.60), col="#fff2dc", tint=(1.03, 1., .96), k=1.)
from tkit import *
from tkit import _em, _hull, _cyl, _add, _tor, _solid
import tkit as TK
from char3d import _ink_hull_mat
# ---------------------------------------------------------------- pieces of the spring Short's kit, taken over by name
_src = open(os.path.join(_V, "slinky3d", "kit.py")).read(); _want = {"mt", "tubeobj", "xprism", "blob", "Dog", "look_at", "wpt", "gpos", "toy", "pot", "framed", "grad", "hb", "lth", "hrod", "dress", "glide"}
_src = _src.replace('"#f0a04a"), mt("dg2", "#8a4a30")', '"#fff2dc"), mt("dg2", "#c8693a")').replace('mt("dg3", "#fff4de")', 'mt("dg3", "#ffd9a8")')
for _n in ast.parse(_src).body:
    if getattr(_n, "name", "") in _want: exec(ast.get_source_segment(_src, _n), globals())
def tn(n, c, sh=SH, **k): return T.toon("fb_" + n, c, shadow=sh, **k)
def ttex(n, p, sh=SH, **k): return T.toon("fb_" + n, "#ffffff", tex=p, shadow=sh, **k)
def wbx(name, sx, sy, sz, loc, mat, uv=None): o = T.box(name, (sx, sy, sz), loc, mat, c="noline"); T.uv_box(o, uv) if uv else None; return o
def H(o, ol=.009): _hull(o, ol, taper=0); return o
def pulse(f, a, b, w=5): return ss((f - a) / w) * (1 - ss((f - b) / w))
def mix(a, b, u): return V(a).lerp(V(b), u)
def pick(f, *ks):
    """last value whose frame has come: pick(f, (0, 'smile'), (40, 'shock'))"""
    r = ks[0][1]
    for k, v in ks:
        if f >= k: r = v
    return r
def path(f, K_):
    """smooth curve through (frame, (x, y, z)) knots, finite-difference tangents"""
    n = len(K_); X = [k[0] for k in K_]; Y = [k[1] for k in K_]
    if f <= X[0]: return V(Y[0])
    if f >= X[-1]: return V(Y[-1])
    i = next(j for j in range(n - 1) if f < X[j + 1]); out = []
    for c in range(3):
        tg = lambda j: (Y[1][c] - Y[0][c]) / (X[1] - X[0]) if j == 0 else (Y[-1][c] - Y[-2][c]) / (X[-1] - X[-2]) if j == n - 1 else (Y[j + 1][c] - Y[j - 1][c]) / (X[j + 1] - X[j - 1])
        h = X[i + 1] - X[i]; u = (f - X[i]) / h; out.append((2 * u ** 3 - 3 * u * u + 1) * Y[i][c] + (u ** 3 - 2 * u * u + u) * h * tg(i) + (3 * u * u - 2 * u ** 3) * Y[i + 1][c] + (u ** 3 - u * u) * h * tg(i + 1))
    return V(out)
# ---------------------------------------------------------------- the disc family: local +z = the OPEN side (up when it is a pie on a table, down when it flies)
STL = soft("fb_steel", "#dbe3f2", shade=(.56, .60, .86), lo=0., hi=1.15, gloss=.85); STLD = soft("fb_steel2", "#aab6d2", shade=(.58, .60, .86), lo=0., hi=1.2, gloss=.4)
REDD = soft("fb_redd", "#f0382f", shade=(.66, .44, .60), lo=0., hi=1.15, gloss=.7); REDL = soft("fb_redl", "#ff6a4a", shade=(.70, .46, .60), lo=0., hi=1.15, gloss=.5); YELD = soft("fb_yeld", "#ffd23f", shade=(.78, .60, .52), lo=0., hi=1.15, gloss=.4)
CRU = soft("fb_crust", "#efa94c", shade=(.72, .48, .44), lo=0., hi=1.2, gloss=.2); CRUD = soft("fb_crustd", "#d98534", shade=(.70, .48, .46), lo=0., hi=1.2); CHER = soft("fb_cherry", "#d8232f", shade=(.62, .40, .54), lo=0., hi=1.15, gloss=.7); CREAM = soft("fb_cream", "#fffaf0", shade=(.84, .78, .90), lo=0., hi=1.15, gloss=.15)
R0 = .24
TINP = [(0, -.055), (.150, -.055), (.166, -.050), (.214, .004), (.240, .008), (.244, .015), (.240, .021), (.210, .018), (.158, -.040), (.146, -.044), (0, -.044)]
REDP = [(0, -.066), (.060, -.066), (.064, -.070), (.076, -.070), (.080, -.065), (.120, -.063), (.124, -.067), (.136, -.066), (.140, -.060), (.180, -.052), (.216, -.032), (.236, -.004), (.243, .022), (.236, .030), (.226, .022), (.206, -.018), (.172, -.038), (0, -.046)]
PLUP = [(0, -.148), (.030, -.146), (.058, -.134), (.076, -.112), (.082, -.090), (.086, -.074), (.110, -.066), (.150, -.058), (.154, -.062), (.166, -.060), (.170, -.052), (.214, -.028), (.238, .000), (.244, .022), (.237, .030), (.226, .022), (.206, -.018), (.172, -.038), (0, -.046)]
RIMD = flatm("fb_rimd", "#8c1226")
class Disc:
    """kind tin | red | pluto. put(p, up, spin): place of the middle, direction of the open side, turn about its own axis (radians)"""
    def __init__(s, name, kind="tin", k=1., pie=None, ol=.0085):
        s.root = _em(name); s.root.rotation_mode = "QUATERNION"; s.k = k; s.kind = kind; s.pie = None; e = s.root
        o = lathe(name + "_b", dict(tin=TINP, red=REDP, pluto=PLUP)[kind], [dict(tin=STL, red=REDD, pluto=REDD)[kind], dict(tin=STLD, red=REDL, pluto=REDL)[kind]], "noline", 56, smooth=True); o.data.set_sharp_from_angle(angle=.7); s.b = A(e, o, ol)
        for p in o.data.polygons:
            r, z = p.center.xy.length, p.center.z
            if kind == "tin": p.material_index = int(r < .150 and z > -.05)
            else: p.material_index = int(.058 < r < .082 and z < -.06 and kind == "red" or .118 < r < .140 and z < -.055 and kind == "red" or .150 < r < .170 and z < -.05)
        if kind == "tin":
            for i, r in enumerate((.070, .115)): q = torus(f"{name}_r{i}", r, .0042, (0, 0, -.0555), (0, 0, 0), STLD, c="noline", seg=44, rs=8); q.parent = e; q.visible_shadow = False; q = torus(f"{name}_q{i}", r, .0036, (0, 0, -.0430), (0, 0, 0), STL, c="noline", seg=44, rs=8); q.parent = e; q.visible_shadow = False
            for i, (a, L, r) in enumerate(((2.2, .5, .184), (2.95, .20, .184))):           # painted gleam on the sloping side: shows that it spins
                P_ = [V((r * math.cos(a + L * j / 6), r * math.sin(a + L * j / 6), -.0345)) for j in range(7)]; q = tubeobj(f"{name}_g{i}", P_, .0075, flatm("glw", "#ffffff"), 0, e, 8); q.visible_shadow = False
        if kind == "red":
            st = prism2(name + "_st", [( (.047 if i % 2 == 0 else .021) * math.cos(math.pi / 2 + math.tau * i / 10), (.047 if i % 2 == 0 else .021) * math.sin(math.pi / 2 + math.tau * i / 10)) for i in range(10)], -.075, -.060, YELD, e, 0); pd = prism2(name + "_sd", [((.055 if i % 2 == 0 else .0265) * math.cos(math.pi / 2 + math.tau * i / 10), (.055 if i % 2 == 0 else .0265) * math.sin(math.pi / 2 + math.tau * i / 10)) for i in range(10)], -.0685, -.056, RIMD, e, 0); pd.visible_shadow = False      # painted dark rims instead of ink: they never come and go while it spins
            for i in range(3): a = math.tau * i / 3; q = tubeobj(f"{name}_w{i}", [V(((.100) * math.cos(a + .62 * j / 6), .100 * math.sin(a + .62 * j / 6), -.0635)) for j in range(7)], .0085, YELD, 0, e, 8); q.visible_shadow = False; q = tubeobj(f"{name}_x{i}", [V(((.100) * math.cos(a - .03 + .68 * j / 6), .100 * math.sin(a - .03 + .68 * j / 6), -.0555)) for j in range(7)], .0145, RIMD, 0, e, 12); q.visible_shadow = False
        if kind == "pluto":
            for i in range(8): a = math.tau * i / 8; q = T.ell(f"{name}_w{i}", (.011, .017, .017), (.0765 * math.cos(a), .0765 * math.sin(a), -.108), flatm("ufow", "#fff2a0", 1.15), c="noline", seg=16, rings=10); q.rotation_euler = (0, .25, a); A(e, q, .0045)
            for i in range(10): a = math.tau * (i + .5) / 10; q = tubeobj(f"{name}_v{i}", [V((r * math.cos(a), r * math.sin(a), z)) for r, z in ((.182, -.0505), (.212, -.0345))], .0065, YELD, .003, e, 8); q.visible_shadow = False
        if pie: s.pie = pie_in(name + "_p", e, pie)
        s.put((0, 0, -30))
    def put(s, p, up=(0, 0, 1), spin=0., k=1.): q = V(up).normalized().to_track_quat("Z", "Y"); s.root.location = p; s.root.rotation_quaternion = q @ Euler((0, 0, spin)).to_quaternion(); s.root.scale = (max(k, 0) * s.k,) * 3
    def at(s, a, r=.236, z=.010):
        """world point on the rim at angle a (degrees, turns with the disc)"""
        bpy.context.view_layer.update(); return s.root.matrix_world @ V((r * math.cos(D2(a)), r * math.sin(D2(a)), z))
    def show_pie(s, on): tagv(s.pie, on)
def prism2(name, pts, z0, z1, mat, par, ol=.006):
    """flat shape in x/y between two heights"""
    bm = bmesh.new(); a = [bm.verts.new((x, y, z0)) for x, y in pts]; b = [bm.verts.new((x, y, z1)) for x, y in pts]; n = len(pts); bm.faces.new(a); bm.faces.new(b); [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.parent = par; H(o, ol) if ol else None; return o
def crimp(name, par, r=.216, z=.016, mat=None):
    """wavy crust edge, one solid"""
    bm = bmesh.new(); n, m = 120, 10; G = []
    for i in range(n): a = math.tau * i / n; w = .5 + .5 * math.cos(a * 20); q = .020 + .006 * w; rr = r + .004 * w; G.append([bm.verts.new(((rr + q * math.cos(math.tau * j / m)) * math.cos(a), (rr + q * math.cos(math.tau * j / m)) * math.sin(a), z + .85 * q * math.sin(math.tau * j / m))) for j in range(m)])
    for i in range(n):
        for j in range(m): bm.faces.new((G[i][j], G[(i + 1) % n][j], G[(i + 1) % n][(j + 1) % m], G[i][(j + 1) % m]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return A(par, T.mesh_obj(name, bm, mat or CRU, "noline"), .007)
def swirl(name, par, x, y, z, k=1.):
    """dab of cream with a point"""
    o = lathe(name, [(0, .070 * k), (.010 * k, .058 * k), (.022 * k, .046 * k), (.026 * k, .036 * k), (.040 * k, .030 * k), (.042 * k, .018 * k), (.054 * k, .010 * k), (.052 * k, -.010 * k), (0, -.012 * k)], CREAM, "noline", 20, smooth=True); o.location = (x, y, z); return A(par, o, .006)
def pie_in(name, par, kind):
    e = _em(name); e.parent = par; crimp(name + "c", e)
    if kind == "cream":
        o = lathe(name + "f", [(0, .058), (.07, .055), (.13, .045), (.185, .024), (.205, .002), (0, 0)], CREAM, "noline", 44, smooth=True); A(e, o, .006); [swirl(f"{name}s{i}", e, .140 * math.cos(math.tau * i / 8), .140 * math.sin(math.tau * i / 8), .040, .95) for i in range(8)]; swirl(name + "sm", e, 0, 0, .055, 1.25)
        o = T.ell(name + "ch", (.030, .030, .028), (0, 0, .142), CHER, c="noline", seg=22, rings=14); A(e, o, .006); q = tubeobj(name + "ct", [V((0, 0, .165)), V((.010, 0, .190)), V((.028, 0, .207))], .0045, mt("stem", "#3f9a4a"), .004, e, 8)
    elif kind == "cherry":
        A(e, lathe(name + "f", [(0, .026), (.12, .022), (.20, .010), (.205, -.01), (0, -.01)], CHER, "noline", 44, smooth=True), 0)
        for d in (0, 1):
            for i in range(-2, 3):
                x = i * .072; L = math.sqrt(max(0, .205 ** 2 - x * x)); P_ = [V((x, L * (-1 + 2 * j / 10), .030 + .006 * d + .010 * (1 - (-1 + 2 * j / 10) ** 2))) for j in range(11)]; P_ = [V((p.y, p.x, p.z)) for p in P_] if d else P_; o = tubeobj(f"{name}l{d}{i}", P_, .0135, CRU, .0052, e, 10)
    else:                                         # closed golden crust with slits
        A(e, lathe(name + "f", [(0, .062), (.06, .060), (.12, .050), (.175, .030), (.205, .006), (0, 0)], CRU, "noline", 44, smooth=True), .006)
        for i in range(5): a = math.tau * i / 5 + .3; o = tubeobj(f"{name}l{i}", [V((r * math.cos(a), r * math.sin(a), z + .001)) for r, z in ((.050, .0605), (.085, .0565), (.120, .050))], .0065, soft("fb_slit", "#a8482a", shade=(.6, .44, .5), lo=0., hi=1.2), 0, e, 8); o.visible_shadow = False
    return e
def wedge(name, par, i, n=8, R=.214, h=.060):
    """one slice of the golden pie with cherry inside, for eating it bit by bit"""
    a0, a1 = math.tau * i / n, math.tau * (i + 1) / n; bm = bmesh.new(); m = 6; C0, C1 = (bm.verts.new((0, 0, z)) for z in (-.040, h)); rows = []
    for j in range(m + 1):
        a = lerp(a0, a1, j / m); w = .5 + .5 * math.cos(a * 20); rr = R + .010 * w; c, s_ = math.cos(a), math.sin(a); rows.append([bm.verts.new((r * c, r * s_, z)) for r, z in ((.155, -.040), (R - .012, .004), (rr + .012, .010), (rr + .014, .024), (rr, .036 + .005 * w), (.185, .034), (.10, .054))])
    for p, q in zip(rows, rows[1:]): [bm.faces.new((p[k], q[k], q[k + 1], p[k + 1])) for k in range(6)]; bm.faces.new((C0, q[0], p[0])); bm.faces.new((C1, p[6], q[6]))
    for r in (rows[0], rows[-1]): bm.faces.new((C0, *r, C1)).material_index = 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, [CRU, CHER], "noline", smooth=True); o.data.set_sharp_from_angle(angle=.6); return A(par, o, .006)
class Steam:
    """soft white curls rising over a warm pie: a few see-through puffs that grow and fade; pure function of the frame"""
    def __init__(s, name, n=5, col="#ffffff", a=.55): s.o = [glow(f"{name}{i}", (0, 0, -30), 1., col, a) for i in range(n)]
    def up(s, f, p, k=1., h=.42, r=.10, per=44, on=1.):
        n = len(s.o)
        for i, o in enumerate(s.o): u = ((f + i * per / n) % per) / per; o.location = V(p) + V((.05 * k * math.sin(u * 7 + i * 2.2), -.01 * i, h * k * u)); q = r * k * (.5 + .9 * u) * math.sin(math.pi * min(1, u * 1.02)) ** .6 * on; o.scale = (q * .8, q * 1.25, q) if q > .002 else (0, 0, 0)
class Trail:
    """thin white streaks behind a flying disc, drawn from where it has just been: fn(t) -> (place, up)"""
    def __init__(s, name, n=12, a=.62, r=.215, w=.012, col="#ffffff"):
        s.n, s.r, s.w = n, r, w; m = T.flat("fb_trail" + col[1:], col, 1., a); F_ = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)]; s.d = [Dyn(f"{name}{k}", 2 * n, F_, m) for k in range(2)]
        for q in s.d: q.o.visible_shadow = False
    def off(s): [hide(q.o) for q in s.d]
    def draw(s, f, fn, life=7., on=1., f0=-1e9):
        if on < .02: return s.off()
        cp = cam.matrix_world.translation; T_ = [max(f0, f - .6 - life * i / (s.n - 1)) for i in range(s.n)]; P_ = [V(fn(t)) for t in T_]
        for k, q in enumerate(s.d):
            hide(q.o, False); co = []
            for i, p in enumerate(P_):
                d = (P_[max(0, i - 1)] - P_[min(s.n - 1, i + 1)]); d = d.normalized() if d.length > 1e-5 else V((1, 0, 0)); sd = d.cross(p - cp); sd = sd.normalized() if sd.length > 1e-6 else V((0, 0, 1)); w = s.w * on * (1 - i / (s.n - 1)) ** .8; c = p + sd * s.r * (1 if k else -1) * (1 - .25 * i / s.n); co += [c + sd * w, c - sd * w]
            q.set([tuple(p) for p in co])
# ---------------------------------------------------------------- outdoors
GREENS = ("#4fb04a", "#3f9d4e", "#6cc04a", "#2f8f5a", "#86c94a")
LEAFG = [T.toon(f"fb_gr{i}", "#ffffff", tex=leafpaint(f"g{i}", c), shadow=(.44, .52, .80)) for i, c in enumerate(GREENS)]
def grass(d, S, base="#6cc64e", cols=("#7bd25a", "#5fb845", "#86da62", "#56ad42")):
    R = random.Random(5); w, h = S; d.rectangle((0, 0, w, h), fill=base)
    for i in range(420):
        x, y, r = R.uniform(0, w), R.uniform(0, h), R.uniform(10, 22); c = R.choice(cols)
        for ox in (-w, 0, w):
            for oy in (-h, 0, h): X, Y = x + ox, y + oy; -40 < X < w + 40 and -40 < Y < h + 40 and d.polygon([(X - r * .35, Y), (X - r * .10, Y - r * .9), (X + r * .05, Y - r * .1), (X + r * .35, Y - r * .7), (X + r * .30, Y)], fill=c)
def tree(name, x, y, s=1., seed=1, h=1.7, n=8, ol=.016, g=None):
    """trunk and a round painted crown; root on the ground"""
    r = random.Random(seed * 13 + 5); trunk(name + "t", x, y, .13 * s, h * s + .5 * s, None, seed, .012, 4); P_ = [(0, 0, 0, .78 * s)] + [(.72 * s * math.cos(a) * r.uniform(.85, 1.1), .42 * s * math.sin(a), s * r.uniform(-.22, .42), s * r.uniform(.46, .62)) for a in [math.tau * i / (n - 1) for i in range(n - 1)]] + [(r.uniform(-.2, .2) * s, 0, .55 * s, .55 * s)]
    o = puffball(name + "c", P_, LEAFG[(g if g is not None else seed) % 5], ol, .7, 20); o.location = (x, y, (h + .62) * s); return o
def bush(name, x, y, s=1., seed=1, flowers=None):
    r = random.Random(seed * 7 + 3); o = puffball(name, [(0, 0, .26 * s, .42 * s), (.46 * s, .04, .20 * s, .32 * s), (-.46 * s, .06, .20 * s, .32 * s), (.18 * s, -.14 * s, .14 * s, .28 * s), (-.24 * s, -.12 * s, .16 * s, .26 * s)], LEAFG[seed % 5], .012, .8, 18); o.location = (x, y, 0)
    if flowers:
        m = mt("fl" + flowers[1:], flowers)
        for i in range(8): a = r.uniform(-.65, .65); b = r.uniform(.12, .50); q = T.ell(f"{name}f{i}", (.034, .026, .034), (x + a * s, y - s * (.40 - .22 * abs(a)) + .03, b * s), m, c="noline", seg=12, rings=8); H(q, .005)
    return o
def tuftg(name, x, y, s=1., col="#4fae44"): r = random.Random(name); o = spikes(name, [((r.uniform(-.05, .05) * s, r.uniform(-.04, .04) * s, .01), (math.cos(a) * .6, math.sin(a) * .4 - .1, 1.), s * r.uniform(.20, .32), s * .036) for a in [math.tau * k / 7 for k in range(7)]], mt("tuft" + col[1:], col, shade=(.50, .56, .78))); o.location = (x, y, 0); return H(o, .006)
def flower(name, x, y, col, h=.20): hrod(name + "s", V((x, y, -.02)), V((x + .01, y, h)), .007, mt("stem", "#3f9a4a"), .004); [setattr(q := T.ell(f"{name}p{i}", (.030, .014, .030), (x + .01 + .034 * math.cos(a), y - .004, h + .034 * math.sin(a)), mt("fl" + col[1:], col), c="noline", seg=12, rings=8), "visible_shadow", False) or H(q, .005) for i, a in enumerate([math.tau * k / 5 for k in range(5)])]; q = T.ell(name + "c", (.021, .018, .021), (x + .01, y - .020, h), YELD, c="noline", seg=12, rings=8); H(q, .003)
def puffs(d, S, L, col="#ffffff", low="#d6ebff"):
    """painted clouds: (x, y, size) in parts of the picture"""
    w, h = S
    for x, y, k in L:
        for c, dy in ((low, .016 * k * w), (col, 0)):
            for dx, ddy, r in ((-.10, .010, .034), (-.055, -.014, .050), (.0, -.030, .062), (.058, -.012, .048), (.105, .012, .032), (-.02, .012, .050), (.04, .014, .044)): X, Y, q = w * x + dx * k * w, h * y + ddy * k * w + dy, r * k * w; d.ellipse((X - q, Y - q * .78, X + q, Y + q * .78), fill=c)
def skypic(name, cs, clouds, w=70, h=34, y=34, z=11, x=0, extra=None, size=(2400, 1166)):
    """painted sky far behind everything"""
    def fn(d, S): gradient(d, S, *cs); puffs(d, S, clouds) if clouds else None; extra(d, S) if extra else None
    o = pic(name, tex("fb_" + name, size, fn), w, h, (x, y, z)); o.visible_shadow = False; return o
def hillsolid(name, x, y, rx, ry, h, mat, z=-.05): o = T.mesh_obj(name, T.bm_sphere(1, 40, 24), mat, "noline"); o.data.transform(Matrix.Diagonal((rx, ry, h, 1))); o.location = (x, y, z); sph_uv(o, .35); return H(o, .02)
def rprof(w, h, r=.05, n=6): return [(sx * (w / 2 - r) + r * math.cos(a), sz * (h / 2 - r) + r * math.sin(a)) for sx, sz, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)) for a in [D2(a0 + 90 * i / n) for i in range(n + 1)]]
# ---------------------------------------------------------------- the cast (same clothes in every scene)
def mkact(name, seed, **k): return Act(Char(name, **k), seed)
def parkkid(name="pk", seed=3): return mkact(name, seed, shirt="#ffc42e", stripes="#ff7a3d", hair="#b8482a", scale=.94)
def loose(ch, fn):
    """builds a hat with fn(ch) and hands it back as an own object: put it on a head with its world matrix, or hang it anywhere"""
    a = set(ch.head.children); fn(ch); e = _em(ch.name + "_lh")
    for o in set(ch.head.children) - a: o.parent = e
    e.rotation_mode = "QUATERNION"; return e
def worn(e, a, dz=0.): bpy.context.view_layer.update(); m = a.ch.head.matrix_world @ Matrix.Translation((0, 0, dz)); e.location, e.rotation_quaternion, e.scale = m.decompose()
def baker(name="bk", seed=2): a = mkact(name, seed, shirt="#3f8fd8", hair="#7a4526", moustache=True); apron(a.ch, "#fffaf0"); a.hat = loose(a.ch, lambda c: bakers_cap(c, "#ffffff")); return a
def eater(name="et", seed=5):
    a = mkact(name, seed, shirt="#22a08f", hair="#2f2636"); ch = a.ch; n = lathe(name + "_nap", [(0, .012), (.062, .010), (.078, -.012), (.070, -.075), (.030, -.120), (0, -.126)], mt("napk", "#fff6e8"), "noline", 24, smooth=True); n.scale.y = .55; n.location = (0, _tor(ch)(0, .12) + .018, .165); n.parent = ch.torso; _hull(n, .004, taper=0); return a
def worker(name="wk", seed=8): a = mkact(name, seed, shirt="#fff0d0", stripes="#e2553d", hair="#8a4a26", hair_style="none"); shell_hat(a.ch, "flat", "#c8453a", .62, -.05, .34, 1.10); TK.braces(a.ch, "#3a4f9a"); return a
def ponytail(ch, col, band="#ffd23f"): m = soft("pony" + ch.name, C._mix_hex(col, "#8a6a58", .18), shade=(.5, .5, .68), lo=0., hi=1.3, gloss=.2); o = lathe(ch.name + "_pt", [(0, .02), (.034, .01), (.062, -.06), (.060, -.14), (.030, -.215), (0, -.235)], m, "noline", 22, smooth=True); o.rotation_euler = (.55, 0, 0); o.location = (0, RY * 1.02, RZ * .52); _add(ch, o); r = torus(ch.name + "_pb", .036, .014, (0, RY * 1.0, RZ * .52), (.55, 0, 0), mt("bunr" + band[1:], band), c="noline", seg=24); _add(ch, r, .005)
def student(i, name=None):
    """1950s college sweaters, no crest and no letters"""
    sh, st, hr, kind = (("#d8323a", "#fff0d0", "#5a3526", "m"), ("#2f6fd8", "#ffd23f", "#e0a040", "g"), ("#2f9d5a", "#fff0d0", "#2b2430", "m"), ("#ffb52e", "#c8453a", "#8a4a26", "m"), ("#8a5bd8", "#ffd9ec", "#c2502a", "g"), ("#22a0a8", "#fff0d0", "#d9843a", "m"))[i % 6]
    a = mkact(name or f"st{i}", 3 + 5 * i, shirt=sh, stripes=st, hair=hr)
    if kind == "g": ponytail(a.ch, hr); dress(a.ch, sh, st)
    return a
def professor(name="pr", seed=7):
    a = mkact(name, seed, shirt="#4a3a78", hair="#d9d4e2", hair_style="none", moustache=True); ch = a.ch; specs(ch, .062, "#3a2434"); tie(ch, "#ffc23a", bow=True); m = soft("fb_grey", "#e6e2ee", shade=(.62, .62, .82), lo=0., hi=1.3)
    for s in (-1, 1): o = merged(f"{name}_sd{s}", [_tuftb((s * RX * .98, .02 + .03 * k, RZ * (.10 - .16 * k)), .052 - .006 * k) for k in range(3)], m, "noline"); _add(ch, o, .008)
    o = spikes(name + "_q", [((x, .01, RZ * .97), (x * 3, 0, 1), .11, .016) for x in (-.035, 0, .04)], m); _add(ch, o, .005)
    def cap(c):
        k = soft("fb_mort", "#33305e", shade=(.60, .56, .82), lo=0., hi=1.3, gloss=.2); o = lathe(name + "_mb", [(0, .115), (RX * .84, .110), (RX * .97, .02), (RX * .98, -.02), (0, -.02)], k, "noline", 44, smooth=True); o.location = (0, .012, RZ * .50); _add(c, o); o = box(name + "_mt", .50, .50, .022, (0, .01, RZ * .50 + .125), k, .006); o.rotation_euler = (.04, 0, .62); _add(c, o, .010)
        o = tubeobj(name + "_ms", [V((0, .01, RZ * .5 + .145)), V((-.12, -.10, RZ * .5 + .148)), V((-.205, -.165, RZ * .5 + .135)), V((-.215, -.175, RZ * .5 + .03))], .007, GOLD, .004, None, 8); _add(c, o, 0); o = T.ell(name + "_mq", (.020, .020, .040), (-.215, -.175, RZ * .5 + .0), GOLD, c="noline", seg=14, rings=10); _add(c, o, .005)
    a.hat = loose(ch, cap); return a
def _tuftb(p, r):
    b = T.bm_sphere(r, 16, 10)
    for v in b.verts: v.co = V((v.co.x * .75, v.co.y, v.co.z * 1.1)) + V(p)
    return b
def fred(name="fr", seed=4):
    """disc seller in a flowered shirt"""
    a = mkact(name, seed, shirt="#18b0b8", hair="#d08a35"); ch = a.ch; fr = _tor(ch)
    for i, (x, z, c) in enumerate(((-.060, .110, "#ffd23f"), (.066, .065, "#ff7fa8"), (-.030, .020, "#ff7fa8"), (.045, -.045, "#ffd23f"), (-.085, -.065, "#ffd23f"), (.0, -.115, "#ff7fa8"))):
        for j in range(5): b = math.tau * j / 5 + i; X, Z = x + .019 * math.cos(b), z + .019 * math.sin(b); q = T.ell(f"{name}_f{i}{j}", (.0135, .006, .0135), (X, fr(X, Z) - .003, Z), flatm("frf" + c[1:], c), c="noline", seg=12, rings=6); q.parent = ch.torso; q.visible_shadow = False
        q = T.ell(f"{name}_g{i}", (.009, .006, .009), (x, fr(x, z) - .007, z), flatm("frw", "#ffffff"), c="noline", seg=10, rings=6); q.parent = ch.torso; q.visible_shadow = False
    return a
def sunhat(ch, col="#ffd98a", band="#ff5a6a"): m = soft("sunh" + col[1:], col, shade=(.70, .58, .66), lo=0., hi=1.3); o = lathe(ch.name + "_su", [(0, .185), (RX * .55, .175), (RX * .88, .110), (RX * .94, .02), (RX * 1.45, -.012), (RX * 1.62, -.035), (RX * 1.60, -.050), (RX * 1.3, -.030), (RX * .9, -.010), (0, -.01)], m, "noline", 48, smooth=True); o.location = (0, .012, RZ * .58); _add(ch, o); b = lathe(ch.name + "_sb", [(RX * .945, .022), (RX * .985, .022), (RX * .955, .068), (RX * .90, .068)], mt("subd" + band[1:], band), "noline", 44); b.location = (0, .012, RZ * .58); _add(ch, b, .004)
def beachgoer(i, name=None):
    sh, hr, h = (("#ff5f8a", "#3a2a30", "sun"), ("#ffa62e", "#6a3f26", None), ("#7a5be0", "#e0a040", "pony"), ("#3fae5a", "#2b2430", "cap"))[i % 4]; a = mkact(name or f"bg{i}", 6 + 7 * i, shirt=sh, hair=hr, hair_style="none" if h in ("sun", "cap") else "mop", stripes="#fff3d8" if i in (1, 3) else None, scale=(1, .96, .90, 1)[i % 4])
    if h == "sun": sunhat(a.ch)
    if h == "pony": ponytail(a.ch, hr, "#3fd0ff")
    if h == "cap": shell_hat(a.ch, "flat", "#ff6a3d", .60, -.05, .30, 1.10)
    return a
def alien(i, name=None):
    """friendly little green visitor: same bean build, green skin, two feelers"""
    a = mkact(name or f"al{i}", 9 + 8 * i, shirt=("#8a4fd8", "#ff8a3d")[i % 2], skin=("#8fe85a", "#6fe0a0")[i % 2], hair="#2b2430", hair_style="none", scale=(.74, .66)[i % 2]); ch = a.ch; m = mt(("algr", "algt")[i % 2], ("#7ad848", "#58d090")[i % 2]); a.fe = []
    for s in (-1, 1): e = _em(f"{ch.name}_an{s}"); e.parent = ch.head; e.location = (s * .085, .0, RZ * .90); tubeobj(f"{ch.name}_at{s}", [V((0, 0, -.02)), V((s * .02, 0, .08)), V((s * .055, 0, .15))], .010, m, .006, e, 10); q = T.ell(f"{ch.name}_ab{s}", (.034,) * 3, (s * .060, 0, .175), YELD, c="noline", seg=18, rings=12); A(e, q, .007); a.fe.append((e, s))
    return a
def boss1(name="b1", seed=4):
    a = mkact(name, seed, shirt="#c8364a", hair="#4a2f22", moustache=True); fr = plump(a.ch, 1.34); m = mt("b1v", "#ffc23a")
    for z in (.045, -.01, -.065): q = _cyl(f"{name}_bt{z}", .012, .012, (0, fr(0, z) - .004, z), GOLD, X90); q.parent = a.ch.torso; _hull(q, .003, taper=0)
    tie(a.ch, "#2f6fd8", bow=True); return a
def boss2(name="b2", seed=9): a = mkact(name, seed, shirt="#2f7fd0", hair="#d9843a"); specs(a.ch, .060, "#7a2f4a"); tie(a.ch, "#ffc23a"); return a
def shadeblob(name, rx, ry, loc, a=.34): o = glow(name, loc, (rx, ry), "#4a2f78", a, True); return o
