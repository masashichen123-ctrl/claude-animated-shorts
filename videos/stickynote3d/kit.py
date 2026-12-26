# Sticky note Short in the Blender look: notes that bend, flutter and fall, the wipes, the toy car and the pink glue, the cast. Import after setting BLIGHT.
# Builds on slinky3d/kit.py (engine, hb / lth / hrod with their own steady outlines, glide camera) and lifts single helpers out of pencap3d, elevator3d and microwave3d.
# Nearly everything carries its own outline shell ("noline" collection), so there are hardly any Freestyle lines that could blink.
import os, sys, ast, importlib.util as _iu
if len(sys.argv) > 3: os.environ["BSCALE"] = sys.argv[3]      # the engine reads it while loading
_D = os.path.dirname(os.path.abspath(__file__)); _me = sys.modules.get("kit")
_s = _iu.spec_from_file_location("slk_kit", os.path.join(_D, "..", "slinky3d", "kit.py")); _k = _iu.module_from_spec(_s); sys.modules["slk_kit"] = _k; _s.loader.exec_module(_k)
globals().update({k: v for k, v in vars(_k).items() if not k.startswith("__") and k not in ("_D", "_me", "_s", "_k", "_iu")})
if _me: sys.modules["kit"] = _me
import numpy as np, char3d as C
def lift(path, *names):
    """take single functions / classes out of another Short without running that Short"""
    src = open(os.path.join(_D, "..", path)).read()
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names: exec(compile(ast.get_source_segment(src, n), path, "exec"), globals())
HULLM = C._ink_hull_mat()
mnote = note      # pc2's music note
lift("elevator3d/ekit.py", "Dyn", "tube"); lift("pencap3d/kit.py", "coat", "glasses"); lift("microwave3d/kit.py", "campath", "camk", "pick", "Drip")
PO.P["vig"] = .06; TOT = 1189
CHOC = GOO = mt("goo", "#ff6fae", shade=(.78, .50, .72), gloss=.8); GOO2 = mt("goo2", "#ff9ccb", gloss=.5)      # Drip draws with CHOC
YEL, YELB, YELD = "#ffe03a", "#fff08a", "#f5c81e"; I_ = "#2b2350"
# ---------------- drawings on the notes (scribbles only, one short word at most)
def _base(d, S, c=YEL, k=YELD):
    w, h = S; d.rectangle((0, 0, w, h), fill=c); d.rectangle((0, 0, w, h * .15), fill=k); d.rectangle((0, h * .15, w, h * .165), fill="#ffd21f")
def _wig(d, w, y, x0, x1, c=I_, n=9, a=.02, t=.026):
    P_ = [(w * lerp(x0, x1, i / 60), y + a * w * math.sin(i / 60 * n * math.tau * .5 + y)) for i in range(61)]; d.line(P_, fill=c, width=int(t * w), joint="curve"); [d.ellipse((p[0] - t * w / 2, p[1] - t * w / 2, p[0] + t * w / 2, p[1] + t * w / 2), fill=c) for p in (P_[0], P_[-1])]
def scrib(k):
    def fn(d, S):
        w, h = S; _base(d, S); t = int(w * .03); R = "#e2332f"; B = "#2f6fe0"
        if k == 0: [_wig(d, w, h * y, .14, x, I_) for y, x in ((.34, .84), (.50, .74), (.66, .86), (.82, .52))]
        elif k == 1:
            for i, y in enumerate((.34, .56, .78)): d.rectangle((w * .13, h * y - w * .06, w * .25, h * y + w * .06), outline=I_, width=t); _wig(d, w, h * y, .34, (.86, .76, .82)[i])
            for y in (.34, .56): d.line((w * .14, h * y - w * .01, w * .20, h * y + w * .05, w * .32, h * y - w * .12), fill=R, width=int(t * 1.3), joint="curve")
        elif k == 2: P_ = [(w * (.5 + .30 * math.sin(a) ** 3), h * (.55 - .024 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * .85)) for a in [math.tau * i / 60 for i in range(60)]]; d.polygon(P_, fill="#ff5a6e", outline=I_); d.line(P_ + P_[:2], fill=I_, width=t, joint="curve")
        elif k == 3: d.ellipse((w * .24, h * .28, w * .76, h * .80), outline=I_, width=t); [d.ellipse((w * x - t, h * .47 - t * 1.4, w * x + t, h * .47 + t * 1.4), fill=I_) for x in (.41, .59)]; d.arc((w * .36, h * .46, w * .64, h * .70), 20, 160, fill=I_, width=t)
        elif k == 4: d.ellipse((w * .33, h * .24, w * .67, h * .24 + w * .34), outline=I_, width=t, fill="#fff6b0"); d.rectangle((w * .42, h * .57, w * .58, h * .72), outline=I_, width=t, fill="#b9c2d8"); [d.line((w * (.5 + .23 * math.sin(a)), h * (.41 - .23 * math.cos(a)), w * (.5 + .32 * math.sin(a)), h * (.41 - .32 * math.cos(a))), fill=R, width=t) for a in (-1.5, -.75, .75, 1.5)]; _wig(d, w, h * .87, .26, .74, I_, 7)
        elif k == 5: _wig(d, w, h * .36, .14, .70, B); d.line((w * .20, h * .74, w * .74, h * .60), fill=R, width=int(t * 1.6)); d.polygon([(w * .88, h * .565), (w * .68, h * .52), (w * .73, h * .70)], fill=R)
        elif k == 6:
            d.polygon([(w * .24, h * .50), (w * .76, h * .50), (w * .70, h * .82), (w * .30, h * .82)], fill="#ffffff", outline=I_); d.line((w * .24, h * .50, w * .76, h * .50, w * .70, h * .82, w * .30, h * .82, w * .24, h * .50), fill=I_, width=t); d.arc((w * .66, h * .54, w * .88, h * .74), -90, 100, fill=I_, width=t)
            for x in (.40, .52, .64): d.line([(w * (x + .02 * math.sin(i)), h * (.45 - .035 * i)) for i in range(6)], fill=B, width=t, joint="curve")
        elif k == 7: d.line([(w * (.14 + .72 * i / 6), h * (.76, .52, .66, .40, .54, .34, .74)[i]) for i in range(7)], fill=R, width=int(t * 1.5), joint="curve"); d.line((w * .12, h * .26, w * .12, h * .86, w * .88, h * .86), fill=I_, width=t)
        elif k == 8: [_wig(d, w, h * y, .16, .84, B, 11) for y in (.36, .50)]; d.line((w * .14, h * .30, w * .86, h * .56), fill=R, width=int(t * 1.4)); d.line((w * .86, h * .30, w * .14, h * .56), fill=R, width=int(t * 1.4)); _wig(d, w, h * .74, .20, .70)
        elif k == 9: word(d, (w, int(h * 1.12)), "OOPS", "#d8283a", .255, .035)
    return fn
NTEX = [tex(f"sn_note{k}", (360, 360), scrib(k)) for k in range(10)]; BLNK = tex("sn_noteb", (64, 64), lambda d, S: _base(d, S))
def paper(name, path): m = T.toon(name, "#ffffff", tex=path, shadow=(.86, .66, .62), ao=False, grad=.35); return m
YM = [paper(f"sn_n{k}", p) for k, p in enumerate(NTEX)]; YB = T.toon("sn_back", YELB, shadow=(.86, .66, .62), ao=False, grad=.35); YBL = paper("sn_nb", BLNK)
class Slab:
    """bending sheet w x h with a real thickness and its own ink shell. set(S): S(u, v) -> n x 3 points, u from the left, v from the top; the front looks to -y when flat"""
    def __init__(s, name, w=.24, h=.24, front=None, back=None, nx=3, ny=8, t=.004, ol=.0065, par=None):
        s.w, s.h, s.t, s.ol, s.n = w, h, t, ol, (nx + 1) * (ny + 1); n = s.n; q = lambda i, j: j * (nx + 1) + i
        g = [(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]; s.u, s.v = (np.array(x) for x in zip(*g))
        F_ = [(q(i, j), q(i, j + 1), q(i + 1, j + 1), q(i + 1, j)) for j in range(ny) for i in range(nx)]; B_ = [tuple(n + x for x in f[::-1]) for f in F_]
        rim = [q(i, 0) for i in range(nx + 1)] + [q(nx, j) for j in range(1, ny + 1)] + [q(i, ny) for i in range(nx - 1, -1, -1)] + [q(0, j) for j in range(ny - 1, 0, -1)]; E_ = [(a, b, n + b, n + a) for a, b in zip(rim, rim[1:] + rim[:1])]
        m = [front or YM[0], back or YB]; s.a = Dyn(name, 2 * n, F_ + B_ + E_, m, uv=True); s.o = s.a.o; [setattr(p, "material_index", 0 if k < len(F_) else 1) for k, p in enumerate(s.o.data.polygons)]; s.o.data.set_sharp_from_angle(angle=.9)
        s.uv = np.concatenate([np.stack([s.u, 1 - s.v], 1)] * 2); s.a.set(np.zeros((2 * n, 3)), s.uv); s.a.uv = None; s.b = Dyn(name + "_i", 2 * n, [f[::-1] for f in F_ + B_ + E_], HULLM); s.b.o.visible_shadow = False; s.b.o.parent = s.o; s.o.parent = par; s.bend(0.)
    def set(s, S):
        e = 1e-3
        for d, k, t in ((s.a, 0., s.t / 2), (s.b, s.ol, s.t / 2 + s.ol)):
            u, v = s.u + (s.u - .5) * 2 * k / s.w, s.v + (s.v - .5) * 2 * k / s.h; p = S(u, v); nn = -np.cross(S(u + e, v) - S(u - e, v), S(u, v + e) - S(u, v - e)); nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-12); d.set(np.concatenate([p + nn * t, p - nn * t]))
    def bend(s, c=.5, tw=0., top=0., wv=0., ph=0.):
        """c = how far the lower edge curls towards the front (radians), tw = more on one side, top = the upper edge curls, wv = ripple"""
        def S(u, v):
            k = c * (1 + tw * (u - .5) * 2) + 1e-4; a = k * v; y = -s.h * (1 - np.cos(a)) / k; z = -s.h * np.sin(a) / k; q = np.clip(1 - v / .35, 0, 1) ** 2; return np.stack([(u - .5) * s.w, y - top * s.h * .5 * q + wv * s.h * np.sin(v * 5 + ph + u), z], 1)
        s.set(S)
_NM = {}
def note(name, k=0, c=.5, tw=0., size=.24, par=None):
    """a note that keeps its curl (many of them share one mesh); origin = middle of the glued upper edge, front to -y"""
    q = (k, round(c, 2), round(tw, 2), size)
    if q not in _NM: s = Slab(f"nm{len(_NM)}", size, size, YM[k], nx=2, ny=6); s.bend(c, tw); s.o.scale = (0, 0, 0); _NM[q] = (s.o.data, s.b.o.data)
    a, b = (bpy.data.objects.new(name + e, m) for e, m in zip(("", "_i"), _NM[q])); T.link(a, "noline"); T.link(b, "noline"); b.parent = a; b.visible_shadow = False; a.parent = par; a.rotation_mode = "QUATERNION"; return a
QF = Euler((-math.pi / 2, 0, 0)).to_quaternion()      # lying on the floor, writing up, upper edge to the back
def QZ(a): return Euler((0, 0, a)).to_quaternion()
def leaf(t, p0, floor=.012, seed=0, dx=0., dy=-.5, A_=.16, g=.0042, vt=.040, yaw=0., size=.24):
    """a note that lets go at t = 0 and swings down like a leaf: returns (place, quaternion, landed 0..1). Any t can be asked alone. p0 = upper edge, dx / dy = drift until it lies"""
    r = random.Random(seed * 7 + 3); t = max(0., t); z0 = p0[2] - floor; tv = vt / g; zf = lambda q: g * q * q / 2 if q < tv else vt * (q - tv) + g * tv * tv / 2; Tl = math.sqrt(2 * z0 / g) if zf(tv) > z0 else tv + (z0 - zf(tv)) / vt
    q = min(t, Tl); u = q / Tl; w = r.uniform(.20, .27); ph = r.choice((0, math.pi)); on = ss(q / 7); e = 1 - ss((u - .72) / .28); sw = math.sin(w * q + ph) - math.sin(ph); a = A_ * r.uniform(.8, 1.2)
    p = V((p0[0] + dx * u + a * sw * on * (.35 + .65 * e), p0[1] + dy * (1 - (1 - u) ** 1.7), p0[2] - zf(q))); ro = .62 * math.cos(w * q + ph) * on * e * (1 if ph == 0 else 1); pt = -.55 * on - .35 * math.sin(w * 1.3 * q + 1) * on * e
    Q = Euler((pt, ro, r.uniform(-.5, .5) * u + yaw)).to_quaternion().slerp(QZ(yaw + r.uniform(-1.1, 1.1)) @ QF, ss((u - .55) / .45)); return p, Q, u
def put(o, p, q, k=1.): o.location = p; o.rotation_quaternion = q; show(o, k)
def shake(f, a=1.): return a * math.sin(f * 1.9)
# ---------------- wipes: a sheet sweeps over the lens and covers it exactly while the place changes
class Wipe:
    """set(f, cut): covers the whole picture from cut - 2 to cut + 1; both scenes call it with the same cut, so the sheet moves on without a step. way = direction it travels in the picture"""
    def __init__(s, name="wp", kind="note", way=(-.35, 1.), spin=.5):
        s.go = 3.0 if abs(way[1]) > abs(way[0]) else 4.6
        p = tex("sn_wipe_" + kind, (900, 900), {"note": scrib(0), "oops": scrib(9), "song": lambda d, S: songpage(d, S), "plain": lambda d, S: _base(d, S), "door": lambda d, S: (d.rectangle((0, 0, *S), fill="#2a8f9e"), [d.rounded_rectangle((90, y, 810, y + 350), 20, fill="#37aabb", outline="#1f6f80", width=12) for y in (70, 480)])}[kind]); m = emit_tex(name + "_m", p); b = T.flat(name + "_b", {"song": "#fff6dc", "door": "#1f6f80"}.get(kind, YELB)); s.s = Slab(name, 1., 1., m, b, 6, 10, .004, .012); s.o = s.s.o; s.o.visible_shadow = False; s.way = V((way[0], way[1], 0)).normalized(); s.spin = spin
    def set(s, f, cut, lead=10, tail=13):
        t = f - (cut - .5); on = -lead < t < tail; show(s.o, 1 if on else 0)
        if not on: return
        u = t / (lead if t < 0 else tail); e = math.copysign(max(0., (abs(u) - .10) / .90) ** 1.5, u); M = cam.matrix_world; k = 12 / cam.data.lens; D = .62; p = s.way * e * s.go * k * D; s.s.bend(.25 + .9 * abs(u), .3, 0, .012, f * .5)
        s.o.matrix_world = M @ Matrix.Translation((p.x, p.y, -D)) @ Matrix.Rotation(s.spin * e, 4, "Z") @ Matrix.Rotation(-math.pi / 2, 4, "X") @ Matrix.Scale(k * D * 2.75, 4) @ Matrix.Translation((0, .10, .5)); cam.data.dof.aperture_fstop = lerp(cam.data.dof.aperture_fstop, 90, ss((1.15 - abs(u)) / .3))
def songpage(d, S, big=False):
    """a page of music: staves with notes, no words"""
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff6dc"); r = random.Random(5); n = 4
    for j in range(n):
        y0 = h * (.14 + .22 * j); g = h * .018
        for i in range(5): d.line((w * .10, y0 + i * g, w * .90, y0 + i * g), fill="#8a6f8f", width=max(2, int(w * .005)))
        for i in range(7): x = w * (.18 + .11 * i); y = y0 + g * r.uniform(-.2, 4.2); q = w * .020; d.ellipse((x - q * 1.25, y - q, x + q * 1.25, y + q), fill=I_); d.line((x + q * 1.1, y, x + q * 1.1, y - g * 3.4), fill=I_, width=max(2, int(w * .008)))
# ---------------- toy car (Spencer's dream load) and glue
CARR = mt("car", "#e8352f", gloss=.7); CARG = mt("carg", "#8fe0ff", gloss=.6); TYR = mt("tyre", "#2e2850", gloss=.2); HUB = mt("hub", "#ffc23a", gloss=.4)
class Car:
    """small red car, nose to -x, root under its wheels; about .30 long and .165 high (k = 1)"""
    H = .165
    def __init__(s, name="car", k=1.):
        s.root = e = _em(name); s.b = _em(name + "b"); s.b.parent = e; b = s.b
        blob(name + "bd", [((0, 0, .062), (.150, .066, .040), (0, 0, 0)), ((-.03, 0, .066), (.100, .070, .040), (0, 0, 0))], CARR, .0075, b); hb(name + "cb", .150, .104, .070, (.018, 0, .120), CARR, .022, .0075, b)
        hb(name + "w1", .118, .110, .040, (.018, 0, .122), CARG, .010, .004, b); hb(name + "w2", .158, .078, .038, (.018, 0, .122), CARG, .010, .004, b); hb(name + "bm", .034, .120, .022, (-.146, 0, .045), STEEL2, .006, .005, b); hb(name + "bn", .034, .120, .022, (.146, 0, .045), STEEL2, .006, .005, b)
        for y in (-1, 1): q = T.ell(f"{name}l{y}", (.012, .017, .017), (-.143, y * .038, .072), T.flat("carl", "#fff3a8"), c="noline", seg=14, rings=10); _hull(q, .004, taper=0); q.parent = b
        s.w = []
        for x in (-.082, .082):
            for y in (-1, 1): q = _em(f"{name}w{x}{y}"); q.parent = e; q.location = (x, y * .066, .034); lth(f"{name}t{x}{y}", [(0, -.015), (.034, -.015), (.034, .015), (0, .015)], TYR, (0, 0, 0), .006, q, 26, rot=X90); lth(f"{name}h{x}{y}", [(0, -.018), (.017, -.018), (.017, .018), (0, .018)], HUB, (0, 0, 0), .003, q, 16, rot=X90); s.w.append(q)
        e.scale = (k,) * 3; s.k = k; e.rotation_mode = "QUATERNION"
def goopad(name, r=.06, h=.030, par=None):
    """a dab of pink glue, middle at its root"""
    o = blob(name, [((0, 0, 0), (r, r * .8, h), (0, 0, 0)), ((r * .55, -.2 * r, -.1 * h), (r * .55, r * .5, h * .8), (0, 0, 0)), ((-r * .6, .1 * r, -.1 * h), (r * .5, r * .5, h * .75), (0, 0, 0))], GOO, .006, par); return o
def flask(name, k=1., col=None, par=None):
    """round glass flask with pink glue in it, root at its foot, .34 high"""
    e = _em(name); e.parent = par; g = T.flat("sn_glass", "#d8f4ff", 1., .22); pr = [(0, .0), (.07, .0), (.115, .035), (.130, .095), (.110, .155), (.055, .205), (.040, .235), (.040, .310), (.052, .322), (.052, .335), (.034, .335)]; o = lathe(name + "g", pr, g, "noline", 40, smooth=True); o.parent = e; o.visible_shadow = False; _hull(o, .008, taper=0)
    q = lathe(name + "l", [(0, .008), (.062, .008), (.106, .040), (.119, .095), (.106, .140), (0, .143)], GOO, "noline", 40, smooth=True); q.parent = e; q.data.materials[0] = GOO
    for i, (a, z0, z1) in enumerate(((.095, .06, .125),)): pass
    q = rod(name + "s", V((-.085, -.075, .070)), V((-.080, -.070, .125)), .008, T.flat("cn_shine", "#ffffff", 1., .75), c="noline"); q.parent = e; q.visible_shadow = False; e.scale = (k,) * 3; return e
def jar(name, par=None):
    """squat jar of pink glue with a label (a drawn frown), root at its foot, .20 high, front to -y"""
    e = _em(name); e.parent = par; lth(name + "b", [(0, 0), (.078, 0), (.086, .012), (.086, .130), (.072, .150), (0, .150)], GOO, (0, 0, 0), .007, e, 40); lth(name + "c", [(0, .148), (.080, .148), (.080, .190), (0, .190)], mt("jcap", "#ffffff", gloss=.3), (0, 0, 0), .006, e, 40)
    def lab(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#fff6dc"); [d.ellipse((w * x - 16, h * .36 - 22, w * x + 16, h * .36 + 22), fill=I_) for x in (.34, .66)]; d.arc((w * .30, h * .56, w * .70, h * 1.0), 200, 340, fill=I_, width=15)
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); n = 14; R = [[bm.verts.new((.0905 * math.sin(a), -.0905 * math.cos(a), z)) for z in (.028, .118)] for a in [lerp(-.75, .75, i / n) for i in range(n + 1)]]
    for i in range(n):
        fc = bm.faces.new((R[i][0], R[i + 1][0], R[i + 1][1], R[i][1]))
        for l, q in zip(fc.loops, ((i / n, 0), ((i + 1) / n, 0), ((i + 1) / n, 1), (i / n, 1))): l[uv].uv = q
    q = T.mesh_obj(name + "l", bm, emit_tex(name + "_lt", tex("sn_jar", (380, 300), lab)), "noline"); q.parent = e; q.visible_shadow = False; return e
# ---------------- song book and paper strips
PASTEL = ("#ffffff", "#ffd3e2", "#cfe6ff", "#d8f5d0")
def pstrip(name, k=0, c=.35, w=.050, h=.19, par=None):
    """loose paper bookmark; origin = middle of its upper edge, front to -y"""
    q = ("s", k, round(c, 2), w, h)
    if q not in _NM: m = T.toon("pst" + PASTEL[k][1:], PASTEL[k], shadow=(.74, .70, .88), ao=False, grad=.35); s = Slab(f"sm{len(_NM)}", w, h, m, m, 2, 6, .003, .0055); s.bend(c, .3); s.o.scale = (0, 0, 0); _NM[q] = (s.o.data, s.b.o.data)
    a, b = (bpy.data.objects.new(name + e, m) for e, m in zip(("", "_i"), _NM[q])); T.link(a, "noline"); T.link(b, "noline"); b.parent = a; b.visible_shadow = False; a.parent = par; a.rotation_mode = "QUATERNION"; return a
class Book:
    """song book: root = middle of the spine; the pages look to +y (to the singer), the covers to -y. open(a): degrees each half stands back from flat (90 = shut)"""
    def __init__(s, name, col="#e8352f", w=.165, h=.24, tk=.022):
        s.root = _em(name); s.root.rotation_mode = "QUATERNION"; s.w, s.h = w, h; s.f = []; m = mt("bkc" + col[1:], col, gloss=.25); pg = mt("bkp", "#fff6dc")
        for x in (-1, 1):
            e = _em(f"{name}f{x}"); e.parent = s.root; hb(f"{name}c{x}", w, .012, h, (x * w / 2, 0, 0), m, .004, .006, e); hb(f"{name}p{x}", w - .014, tk, h - .022, (x * (w / 2 - .004), tk / 2 + .004, 0), pg, .004, .004, e); s.f.append((e, x))
        hb(name + "s", .022, .016, h, (0, -.002, 0), m, .004, .006, s.root)
        for i, (a, b) in enumerate((((-.030, .035), (-.030, -.035)), ((.030, .050), (.030, -.020)), ((-.030, .035), (.030, .050)))): q = hrod(f"{name}n{i}", V((w / 2 + a[0], -.011, a[1])), V((w / 2 + b[0], -.011, b[1])), .0055, GLD, 0, s.f[1][0]); q.visible_shadow = False
        for i, (x, z) in enumerate(((-.041, -.036), (.019, -.021))): q = T.ell(f"{name}m{i}", (.015, .006, .011), (w / 2 + x, -.011, z), GLD, c="noline", seg=14, rings=8); q.parent = s.f[1][0]; q.visible_shadow = False
    def open(s, a): [setattr(e, "rotation_euler", (0, 0, x * D2(a))) for e, x in s.f]
# ---------------- rooms
def wall(name, x0, x1, y, z1, mat, uv=1.6, hole=None, z0=-.05):
    """back wall as one welded sheet with thickness; hole = (x0, x1, z0, z1) of one or several windows of the same height"""
    if not hole: o = lattice(name, ((x0, x1),), ((z0, z1),), y, y + .16, mat, c="noline")
    else:
        hs = hole if isinstance(hole[0], tuple) else (hole,); xs = [x0] + [q for h in hs for q in h[:2]] + [x1]; o = lattice(name, tuple(zip(xs[::2], xs[1::2])), ((z0, hs[0][2]), (hs[0][3], z1)), y, y + .16, mat, c="noline")
    T.uv_box(o, uv); return o
def floor(name, x0, x1, y0, y1, mat, uv=1.7): o = T.box(name, (x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, -.05), mat, c="noline"); T.uv_box(o, uv); return o
def strip(name, x0, x1, y, z, h, d, mat, ol=.011): return hb(name, x1 - x0, d, h, ((x0 + x1) / 2, y - d / 2 + .04, z), mat, .012, ol)      # skirting, rail, cornice: goes 4 cm into the wall
def frame(name, x0, x1, z0, z1, y, mat, nx=1, nz=1, b=.09, c=.045, sill=True):
    """window frame, one welded solid with its own outline"""
    vs = [(x0 - b, x0 + .03)] + [(lerp(x0, x1, (i + 1) / (nx + 1)) - c / 2, lerp(x0, x1, (i + 1) / (nx + 1)) + c / 2) for i in range(nx)] + [(x1 - .03, x1 + b)]; hs = [(z0 - b, z0 + .03)] + [(lerp(z0, z1, (i + 1) / (nz + 1)) - c / 2, lerp(z0, z1, (i + 1) / (nz + 1)) + c / 2) for i in range(nz)] + [(z1 - .03, z1 + b)]
    o = lattice(name, vs, hs, y - .07, y + .09, mat, c="noline"); _hull(o, .014, taper=0)
    if sill: hb(name + "s", x1 - x0 + 2 * b + .14, .26, .06, ((x0 + x1) / 2, y - .07, z0 - b - .012), mat, .012, .008)
    return o
def shade_blob(name, rx, ry, loc=(0, 0, 0)):
    o = T.cyl(name, 1, .004, (0, 0, 0), T.flat("sn_shd", "#2a1838", 1., .30), c="noline", seg=40); o.scale = (rx, ry, 1); o.location = loc; o.visible_shadow = False; return o
def bookrow(name, x, y, z, n, seed=1, h=.24, d=.16):
    r = random.Random(seed); cs = ("#e2466a", "#2f7fe0", "#ffc23a", "#2fa39a", "#8e5bd0", "#ff8a2b", "#4fb05a")
    for i in range(n): w = r.uniform(.042, .066); q = h * r.uniform(.78, 1.0); hb(f"{name}{i}", w, d, q + .02, (x + w / 2, y, z + q / 2 - .01), mt("bk" + cs[(i * 3 + seed) % 7][1:], cs[(i * 3 + seed) % 7]), .005, .005); x += w + .014
    return x
def ledge(name, x0, x1, y, z, mat, d=.24): hb(name, x1 - x0, d, .05, ((x0 + x1) / 2, y - d / 2 + .04, z), mat, .010, .008); [hb(f"{name}b{i}", .045, d * .62, .13, (s, y - d * .31 + .04, z - .075), mat, .010, .006) for i, s in enumerate((x0 + .16, x1 - .16))]
def bottles(name, x0, x1, y, z, n, seed=1):
    for k in range(n):
        x = lerp(x0, x1, k / max(1, n - 1)); c = ("#7fe0ff", "#ff8fb8", "#ffd84a", "#8a7bff", "#ff9a4a")[(k * 2 + seed) % 5]; h = (.20, .26, .17)[(k + seed) % 3]; m = mt("bt" + c[1:], c, gloss=.6)
        lth(f"{name}{k}", [(0, -.01), (.050, -.01), (.058, h * .30), (.050, h * .62), (.022, h * .80), (.022, h)] if (k + seed) % 2 else [(0, -.01), (.052, -.01), (.052, h * .60), (.024, h * .74), (.024, h * .90)] + [(0, h * .90)], m, (x, y, z), .006, None, 26); lth(f"{name}c{k}", [(0, 0), (.028, 0), (.028, .035), (0, .035)], TRC, (x, y, z + h * (1. if (k + seed) % 2 else .90) - .005), .005, None, 18)
TRC = mt("cork", "#b8733a")
def ground_uv(o, k): T.uv_box(o, k)
# ---------------- cast (same clothes in every scene)
class Me(Act):
    """small helpers on top of Act: w(p) = own metres -> world, hands given as world points"""
    def w(s, p): return wpt(s, p)
def worker(name="wk"): return Me(Char(name, shirt="#ff4f6d", hair="#4a2c22"), 4)                     # the person of today
def spencer(name="sp"): a = Me(Char(name, shirt="#ffa53a", hair="#3b3558"), 7); coat(a.ch); tie(a.ch, "#2f6fe0"); glasses(a.ch, "#3a2440"); return a
def _bow(ch, col): tie(ch, col, bow=True)
def art(name="ar"): a = Me(Char(name, shirt="#22a35a", hair="#d8662a", moustache=True), 11); _bow(a.ch, "#ffc21f"); return a
def colleague(i, name):
    a = Me(Char(name, shirt=("#e2466a", "#2f9fd8", "#8a5bd8", "#22a35a")[i], hair=("#e2a83a", "#2b2430", "#d9d4e2", "#a8482a")[i], moustache=i == 1), 13 + 5 * i); coat(a.ch)
    if i in (0, 3): bun(a.ch, ("#e2a83a", "", "", "#a8482a")[i])
    if i == 2: glasses(a.ch, "#c8283a")
    if i == 1: tie(a.ch, "#ffc21f")
    return a
def clerk(name="ck"): a = Me(Char(name, shirt="#2fb8d8", hair="#6a3a8a"), 19); coat(a.ch); bun(a.ch, "#6a3a8a"); return a      # the lab next door
STOLE = {c: mt("stl" + c[1:], c) for c in ("#ffc21f", "#e8352f", "#2f8fe8", "#27b36a")}
def singer(i, name):
    """choir robe over everything: 0 = Art"""
    a = Me(Char(name, shirt="#7a3fd0", hair=("#d8662a", "#e2b84a", "#2b2430", "#d9d4e2", "#8a4a2a")[i], moustache=i in (0, 3)), 11 if i == 0 else 23 + 3 * i); ch = a.ch
    m = mt("robe", "#7a3fd0"); o = lathe(name + "_rb", [(0, -.04), (.126, -.04), (.150, -.12), (.185, -.30), (.215, -.52), (.200, -.52), (0, -.40)], m, "noline", 44, smooth=True); o.scale.y = .88; o.parent = ch.torso; _hull(o, .010, taper=.2)
    fr = _tor(ch); a.st = []
    for sx in (-1, 1): q = patch(f"{name}_st{sx}", [(sx * .012, sx * .062, .155), (sx * .020, sx * .070, .08), (sx * .024, sx * .078, -.02), (sx * .026, sx * .080, -.13)], fr, .012, STOLE["#ffc21f"], n=5); q.parent = ch.torso; _hull(q, .0045, taper=0); a.st.append(q)
    a.stole = lambda c: [q.data.materials.__setitem__(0, STOLE[c]) for q in a.st]
    if i == 1: bun(ch, "#e2b84a")
    if i == 2: glasses(ch, "#c8283a")
    return a
def mouth(a, x=.012, z=-.40, out=0.): return a.ch.head.matrix_world @ V((x, -RY * .93 - out, RZ * z))
def steps(a, f, x, y, yaw, d, m=1., st=.30, **k): walk(a, f, x, y, yaw, d, m, st, **k)
def held(a, s, w): return V(w)
