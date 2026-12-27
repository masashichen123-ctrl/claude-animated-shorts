# Basketball Short in the Blender look: the hall that is old on one side and modern on the other (wall panels that turn round, a paint wave over floor, ceiling and balcony),
# peach basket / modern hoop, both balls, ladder, the cast. Import after setting BLIGHT (gym | snow | store).
import os, sys, importlib.util as _iu
_HB = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_HB, "..", "barber3d"))
if len(sys.argv) > 2: os.environ["BSCALE"] = sys.argv[3] if len(sys.argv) > 3 else "1.0"
import look as _LK4
_LK4.PRESETS["gym"] = dict(top="#2a2430", mid="#3a3038", hor="#4a3c3c", gnd="#3a3038", sun=(.46, .72, -.66), col="#ffeccb", tint=(1.06, .99, .88), k=1.)
_LK4.PRESETS["snow"] = dict(top="#1c2f7a", mid="#3f62b8", hor="#9ab4ea", gnd="#7a8ac8", sun=(.52, .66, -.62), col="#e6ecff", tint=(.94, .98, 1.08), k=1.)
_LK4.PRESETS["store"] = dict(top="#2a2030", mid="#3a2c38", hor="#4a3838", gnd="#3a2c34", sun=(-.44, .74, -.62), col="#ffdca0", tint=(1.10, .97, .80), k=1.02)
_sp4 = _iu.spec_from_file_location("hhkit", os.path.join(_HB, "..", "highheels3d", "hkit.py")); HK = _iu.module_from_spec(_sp4); sys.modules["hhkit"] = HK; _sp4.loader.exec_module(HK)
globals().update({k: v for k, v in vars(HK).items() if not k.startswith("__") and k not in ("_HH", "_iu", "_sp3", "Act")})
_em, _hull, _tor = HK._em, HK._hull, HK._tor
from char3d import _ink_hull_mat, _bean_bm
from cast3d import _bvh
from mathutils import Quaternion
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
N_FILM = 1361; ZERO = (0, 0, 0)
HC = V((0, -.44, 2.45)); HR = .33                 # middle of the hoop, its radius: the same in 1891 and today
def bm_(n, c, **k): return soft("bb_" + n, c, **{**dict(shade=(.64, .54, .76), lo=0., hi=1.2), **k})
def gain(r, g, b):
    for n in sc.compositing_node_group.nodes:
        if n.bl_idname == "CompositorNodeColorBalance": n.inputs["Color Gain"].default_value = (r, g, b, 1)
def quiet(o):
    for q in [o, *o.children_recursive]: q.visible_shadow = False
    return o
def gpos(f, K_):
    """smooth curve through knots (frame, place, look, fov), no overshoot"""
    n = len(K_); X = [k[0] for k in K_]; Y = [list(k[1]) + list(k[2]) + [k[3]] for k in K_]; f = clamp(f, X[0], X[-1]); i = max(0, min(n - 2, next((j for j in range(n - 1) if f < X[j + 1]), n - 2))); h = X[i + 1] - X[i]; u = (f - X[i]) / h
    def tg(j, c):
        if j == 0: return (Y[1][c] - Y[0][c]) / (X[1] - X[0])
        if j == n - 1: return (Y[-1][c] - Y[-2][c]) / (X[-1] - X[-2])
        a, b = (Y[j][c] - Y[j - 1][c]) / (X[j] - X[j - 1]), (Y[j + 1][c] - Y[j][c]) / (X[j + 1] - X[j]); t = (Y[j + 1][c] - Y[j - 1][c]) / (X[j + 1] - X[j - 1]); m = 2.5 * min(abs(a), abs(b)); return clamp(t, -m, m) if a * b > 0 else 0.
    return [(2 * u ** 3 - 3 * u * u + 1) * Y[i][c] + (u ** 3 - 2 * u * u + u) * h * tg(i, c) + (3 * u * u - 2 * u ** 3) * Y[i + 1][c] + (u ** 3 - u * u) * h * tg(i + 1, c) for c in range(7)]
def glide(f, K_, roll=0., fstop=9, focus=None):
    v = gpos(f, K_); cams(f, [(f - 1, 0, f + 1, v[:3], v[3:6], v[6], v[:3], v[3:6], v[6], roll, fstop, focus or v[3:6], 0)])
# ================================================================ the wave: every painted thing knows both times
WV = []; WAVE0 = tuple(HC)
def _wave(m, src, new):
    """mix a second colour source in behind a front that runs out from the hoop. new = texture path or colour"""
    N, L = m.node_tree.nodes, m.node_tree.links; to = [l.to_socket for l in src.links]
    if isinstance(new, str) and new.endswith(".png"): q = N.new("ShaderNodeTexImage"); q.image = bpy.data.images.load(new, check_existing=True)
    else: q = N.new("ShaderNodeRGB"); q.outputs[0].default_value = T.hexrgb(new)
    g = N.new("ShaderNodeNewGeometry"); d = N.new("ShaderNodeVectorMath"); d.operation = "DISTANCE"; L.new(g.outputs["Position"], d.inputs[0]); d.inputs[1].default_value = WAVE0
    def ma(op, a, b, c=None, cl=False):
        n = N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = cl
        for i, x in enumerate((a, b, c)):
            if x is None: continue
            if hasattr(x, "links"): L.new(x, n.inputs[i])
            else: n.inputs[i].default_value = x
        return n.outputs[0]
    R, I_ = N.new("ShaderNodeValue"), N.new("ShaderNodeValue"); k = ma("MULTIPLY", ma("SUBTRACT", R.outputs[0], d.outputs["Value"]), 30., cl=True); fac = ma("MULTIPLY_ADD", k, ma("MULTIPLY_ADD", I_.outputs[0], -2., 1.), I_.outputs[0])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(fac, mx.inputs[0]); L.new(src, mx.inputs[6]); L.new(q.outputs[0], mx.inputs[7]); [L.new(mx.outputs[2], t) for t in to]; WV.append((R, I_)); return m
def wmat(name, old, new, sh=SH, **k):
    """material that is `old` (path or colour) in 1891 and `new` today"""
    tx = old.endswith(".png"); m = T.toon("bb_w" + name, "#ffffff" if tx else old, tex=old if tx else None, shadow=sh, **k); N = m.node_tree.nodes; s = next(n for n in N if n.bl_idname == "ShaderNodeTexImage").outputs[0] if tx else N[m["base"]].outputs[0]; return _wave(m, s, new)
def setwave(R, to_old): 
    for a, b in WV: a.outputs[0].default_value = R; b.outputs[0].default_value = float(to_old)
def pic(name, size, fn):
    """painted at the given size, twice as fine inside"""
    p = os.path.join(P.OUT, "bb_" + name + ".png"); im = Image.new("RGB", size); fn(ImageDraw.Draw(im), size); im = im.resize((size[0] // 2, size[1] // 2), Image.LANCZOS); im.save(p); return p
def hx(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def shd(c, k): a = hx(c) if isinstance(c, str) else c; return tuple(max(0, min(255, int(v * k))) for v in a)
SEAM = "#4a2438"
def boards(d, x0, y0, x1, y1, n, cols, seam=SEAM, lw=5, seed=1, vertical=True, grain=True):
    r = random.Random(seed); L_ = (x1 - x0) if vertical else (y1 - y0); w = L_ / n
    for i in range(n):
        c = shd(r.choice(cols), r.uniform(.95, 1.05)); a = (x0 + i * w, y0, x0 + (i + 1) * w, y1) if vertical else (x0, y0 + i * w, x1, y0 + (i + 1) * w); d.rectangle(a, fill=c); hi, lo = shd(c, 1.10), shd(c, .88)
        if vertical: d.rectangle((a[0] + lw, y0, a[0] + lw + w * .07, y1), fill=hi); d.rectangle((a[2] - w * .08, y0, a[2], y1), fill=lo)
        else: d.rectangle((x0, a[1] + lw, x1, a[1] + lw + w * .07), fill=hi); d.rectangle((x0, a[3] - w * .08, x1, a[3]), fill=lo)
        if grain:
            for _ in range(int(max(3, (y1 - y0 if vertical else x1 - x0) / 260))):
                g = r.uniform(.3, .75); l = r.uniform(80, 260)
                if vertical: x = a[0] + w * g; y = r.uniform(y0, max(y0 + 1, y1 - l)); d.line((x, y, x + r.uniform(-4, 4), min(y1, y + l)), fill=lo, width=4)
                else: y = a[1] + w * g; x = r.uniform(x0, max(x0 + 1, x1 - l)); d.line((x, y, min(x1, x + l), y + r.uniform(-4, 4)), fill=lo, width=4)
        d.line((a[0], y0, a[0], y1) if vertical else (x0, a[1], x1, a[1]), fill=seam, width=lw)
# ================================================================ the hall. x -4.2 .. 4.2, balcony wall at y = 1.7, far wall at y = -9.7, ceiling 5.7
HX, HY0, HY1, HZ = 4.2, -9.7, 1.7, 5.7; PPM = 220        # pixels per metre while painting
def _wall_old(kind, w, z0, z1):
    def fn(d, S):
        k = S[0] / w; Y = lambda z: S[1] - (z - z0) * k; X = lambda x: (x + w / 2) * k
        d.rectangle((0, 0, *S), fill="#3fa896")
        for i in range(6): x = S[0] * (i + .5) / 6; d.line((x, Y(4.75), x, Y(1.5)), fill="#4ab5a2", width=int(S[0] / 15))
        d.rectangle((0, min(0, Y(5.7)), S[0], Y(4.85)), fill="#f6dfae"); d.rectangle((0, Y(4.93), S[0], Y(4.75)), fill="#b5653a"); d.line((0, Y(4.93), S[0], Y(4.93)), fill=SEAM, width=7); d.line((0, Y(4.75), S[0], Y(4.75)), fill=SEAM, width=7)
        boards(d, 0, Y(1.36), S[0], Y(0), 7, ("#c06c3c", "#b8643a", "#ca7644"), seed=3); d.rectangle((0, Y(1.46), S[0], Y(1.34)), fill="#e89a54"); d.line((0, Y(1.46), S[0], Y(1.46)), fill=SEAM, width=7); d.line((0, Y(1.34), S[0], Y(1.34)), fill=SEAM, width=7); d.rectangle((0, Y(.20), S[0], Y(0)), fill="#8a4630"); d.line((0, Y(.20), S[0], Y(.20)), fill=SEAM, width=7)
        if kind == "win":
            a, b, c, e = X(-.44), Y(4.35), X(.44), Y(1.95); 
            d.rectangle((a - 34, b - 40, c + 34, e + 30), fill="#fff0cf", outline=SEAM, width=8); d.rectangle((a - 60, e + 14, c + 60, e + 52), fill="#ffe2ae", outline=SEAM, width=8)
            n = 40
            for i in range(n): u = i / n; d.rectangle((a, b + (e - b) * u, c, b + (e - b) * (u + 1 / n) + 1), fill=tuple(int(lerp(p, q, u)) for p, q in zip(hx("#6f9cf0"), hx("#dcecff"))))
            r = random.Random(5)
            for _ in range(46): x, y, q = r.uniform(a + 8, c - 8), r.uniform(b + 8, e - 8), r.uniform(5, 11); d.ellipse((x - q, y - q, x + q, y + q), fill="#ffffff")
            for j in range(2): y = b + (e - b) * (j + 1) / 3; d.pieslice((a - 30, y - 34, a + 90, y + 30), 180, 360, fill="#ffffff"); 
            for i in range(3): x = lerp(a, c, i / 2); d.rectangle((x - 13, b, x + 13, e), fill="#fff0cf", outline=SEAM, width=6)
            for j in range(4): y = lerp(b, e, j / 3); d.rectangle((a, y - 13, c, y + 13), fill="#fff0cf", outline=SEAM, width=6)
            d.rectangle((a - 34, b - 40, c + 34, e + 30), outline=SEAM, width=8)
    return fn
def _wall_new(kind, w, z0, z1, i=0):
    def fn(d, S):
        k = S[0] / w; Y = lambda z: S[1] - (z - z0) * k; X = lambda x: (x + w / 2) * k; I = "#2a2a5a"
        d.rectangle((0, 0, *S), fill="#f4f7ff"); d.rectangle((0, Y(4.2), S[0], Y(3.75)), fill="#ff4f7a"); d.rectangle((0, Y(3.75), S[0], Y(3.55)), fill="#ffc62e"); [d.line((0, Y(z), S[0], Y(z)), fill=I, width=6) for z in (4.2, 3.75, 3.55)]
        if kind == "win":
            a, b, c, e = X(-.50), Y(5.4), X(.50), Y(4.45); d.rectangle((a, b, c, e), fill="#7fd0ff", outline=I, width=9); d.polygon([(a + 30, e - 6), (a + 100, e - 6), (a + 190, b + 6), (a + 120, b + 6)], fill="#c4ecff"); d.line((X(0), b, X(0), e), fill=I, width=9)
        d.rectangle((0, Y(2.0), S[0], Y(.16)), fill=("#2f6ff0", "#2a62dc")[i % 2]); d.rectangle((14, Y(1.93), S[0] - 14, Y(1.80)), fill="#5a92ff"); d.rectangle((0, Y(.16), S[0], Y(0)), fill="#22347a"); [d.line((0, Y(z), S[0], Y(z)), fill=I, width=7) for z in (2.0, .16)]; d.line((3, Y(2.), 3, Y(0)), fill=I, width=8)
    return fn
def _floor_old(d, S): boards(d, 0, 0, *S, 26, ("#dc9850", "#d48e48", "#e4a45a", "#cf8844"), "#8a4c30", 5, 4); r = random.Random(7); [d.line((S[0] * i / 26, y, S[0] * (i + 1) / 26, y), fill="#8a4c30", width=5) for i in range(26) for y in (r.uniform(0, S[1]), r.uniform(0, S[1]))]
def _floor_new(d, S):
    boards(d, 0, 0, *S, 34, ("#f6c884", "#f2c07a", "#f9d090"), "#dfa460", 3, 5, grain=False); k = S[1] / (HY1 - HY0); X = lambda x: S[0] / 2 + x * k; Y = lambda y: (HY1 - y) * k; W_ = "#ffffff"; w = 26          # image top = balcony side
    d.rectangle((X(-1.35), Y(.62), X(1.35), Y(-3.3)), fill="#ff6a3a", outline=W_, width=w); d.pieslice((X(-1.0), Y(-2.3), X(1.0), Y(-4.3)), 0, 180, fill="#ffc24a", outline=W_, width=w); d.arc((X(-1.0), Y(-2.3), X(1.0), Y(-4.3)), 0, 360, fill=W_, width=w)
    d.arc((X(-3.7), Y(3.26), X(3.7), Y(-4.14 - .9)), 8, 172, fill=W_, width=w); d.rectangle((X(-3.95), Y(.62), X(3.95), Y(-9.4)), outline=W_, width=w); d.ellipse((X(-1.2), Y(-7.6), X(1.2), Y(-10.0)), fill="#2f6ff0", outline=W_, width=w)
def _ceil_old(d, S): boards(d, 0, 0, *S, 16, ("#e8c890", "#e0bc80", "#efd09a"), "#9a6a48", 6, 9, vertical=False)
def _ceil_new(d, S):
    d.rectangle((0, 0, *S), fill="#dfe8fa"); 
    for i in range(1, 8): d.line((S[0] * i / 8, 0, S[0] * i / 8, S[1]), fill="#b4c2e4", width=6)
    for j in range(1, 12): d.line((0, S[1] * j / 12, S[0], S[1] * j / 12), fill="#b4c2e4", width=6)
    for j in (1, 4, 7, 10):
        for i in (1, 5): d.rectangle((S[0] * i / 8 + 10, S[1] * j / 12 + 14, S[0] * (i + 2) / 8 - 10, S[1] * (j + 1) / 12 - 14), fill="#fffdf0", outline="#5a6a9a", width=10)
def _fas_old(d, S):
    d.rectangle((0, 0, *S), fill="#a8432f"); n = 14; w = S[0] / n; h = S[1]
    for i in range(n): a = i * w; d.rectangle((a + w * .10, h * .20, a + w * .90, h * .80), fill="#c25a3c", outline=SEAM, width=8); d.rectangle((a + w * .15, h * .25, a + w * .85, h * .32), fill="#dc7850")
    d.rectangle((0, 0, S[0], h * .09), fill="#ffc24a"); d.line((0, h * .09, S[0], h * .09), fill=SEAM, width=7)
def _fas_new(d, S): d.rectangle((0, 0, *S), fill="#2f6ff0"); h = S[1]; d.rectangle((0, h * .74, S[0], h), fill="#ffc62e"); d.line((0, h * .74, S[0], h * .74), fill="#2a2a5a", width=8); d.rectangle((0, 0, S[0], h * .12), fill="#ffffff"); d.line((0, h * .12, S[0], h * .12), fill="#2a2a5a", width=8)
class Hall:
    """modern=True builds both times; then set(R, to) = the front stands R metres from the hoop and turns things `to` old | new. far=False leaves the far wall out of old-only scenes"""
    def __init__(s, modern=False, bars=True, far=True):
        s.modern, s.P = modern, []; s.k = 1.
        def plane(n, sx, sy, sz, loc, m): o = box(n, sx, sy, sz, loc, m, 0, c="noline"); uvplane(o); return o
        fo, co, fa = pic("flo", (2 * 1848, 2 * 2508), _floor_old), pic("ceo", (1000, 1400), _ceil_old), pic("fao", (4000, 400), _fas_old)
        if modern: MF, MC_, MA = wmat("flo", fo, pic("fln", (2 * 1848, 2 * 2508), _floor_new)), wmat("cei", co, pic("cen", (1600, 2200), _ceil_new), ao=False), wmat("fas", fa, pic("fan", (4000, 400), _fas_new)); cw = lambda n, a, b, **k: wmat(n, a, b, **k)
        else: MF, MC_, MA = (T.toon("bb_o" + n, "#ffffff", tex=p, shadow=SH) for n, p in (("flo", fo), ("cei", co), ("fas", fa))); cw = lambda n, a, b, **k: T.toon("bb_o" + n, a, shadow=SH, **k)
        yc, yl = (HY0 + HY1) / 2, HY1 - HY0; s.floor = plane("floor", 8.4, yl, .1, (0, yc, -.05), MF); quiet(plane("ceil", 8.4, yl, .1, (0, yc, HZ + .05), MC_))
        for i in range(5): q = hb(f"beam{i}", 8.6, .22, .26, (0, HY0 + .9 + i * 2.35, HZ - .10), cw("beam", "#a85a38", "#ffffff"), .02, .012); quiet(q)
        quiet(plane("back0", 14, .1, 8, (0, HY1 + .9, 3), T.flat("bb_dark", "#ffc85a"))); quiet(plane("back1", 14, .1, 8, (0, HY0 - .9, 3), T.flat("bb_dark", "#ffc85a"))); [quiet(plane(f"back{x}", .1, 16, 8, (x * (HX + .9), -4, 3), T.flat("bb_dark", "#ffc85a"))) for x in (-1, 1)]
        # ---- wall panels: old side inwards; they turn about their own upright axis
        MT = {}
        def pm(kind, w, z0, z1, i, new):
            k = (kind, round(w, 2), z0, z1, i % 2 if new else 0, new)
            if k not in MT: MT[k] = T.toon("bb_p" + "_".join(str(q) for q in k), "#ffffff", tex=pic("p" + "_".join(str(q) for q in k), (int(w * PPM * 2) // 2 * 2, int((z1 - z0) * PPM * 2) // 2 * 2), (_wall_new(kind, w, z0, z1, i) if new else _wall_old(kind, w, z0, z1))), shadow=(.66, .60, .84), ao=False)
            return MT[k]
        def pan(n, x, y, yaw, w, z0, z1, kind, i):
            e = _em(n); e.location = (x, y, 0); e.rotation_euler = (0, 0, D2(yaw)); o = box(n + "b", w + .004, .05, z1 - z0, (0, 0, (z0 + z1) / 2), pm(kind, w, z0, z1, i, 0), 0, c="noline"); uvplane(o); o.parent = e; o.visible_shadow = False
            if modern:
                o.data.materials.append(pm("win" if kind == "win" else "plain", w, z0, z1, i, 1))
                for p in o.data.polygons: p.material_index = int(p.normal.y > .5)
            s.P.append((e, D2(yaw), (V((x, y, (z0 + z1) / 2)) - HC).length)); return e
        wa = 8.4 / 7
        for i in range(7): x = -4.2 + wa * (i + .5); pan(f"wa{i}", x, HY1, 0, wa, 0, 2.1, "plain", i); pan(f"wu{i}", x, HY1, 0, wa, 2.3, HZ, "win" if i % 2 == 0 else "plain", i); (pan(f"wf{i}", x, HY0, 180, wa, 0, HZ, "win" if i % 2 else "plain", i) if far else None)
        ws = yl / 9; s.bars = {}
        for sd in (-1, 1):
            for i in range(9):
                kind = "win" if i % 2 == 1 else "plain"; e = pan(f"ws{sd}{i}", sd * HX, HY1 - ws * (i + .5), -90 * sd, ws, 0, HZ, kind, i)
                if kind == "win": hb(f"sil{sd}{i}", 1.18, .16, .07, (0, -.10, 1.84), cw("sill", "#ffe2ae", "#ffe2ae"), .012, .009, e)
                elif bars and i in (2, 4, 6): s.bars[sd, i] = wallbars(f"wb{sd}{i}", e)
                else: gaslamp(f"gl{sd}{i}", e, (0, -.03, 3.15))
        # ---- the balcony
        hb("bslab", 8.36, 1.62, .18, (0, .84, 2.24), cw("slab", "#d8894a", "#ffffff"), .01, .012); o = box("fasc", 8.36, .09, .78, (0, .0, 2.36), MA, .008, c="noline"); uvplane(o); _hull(o, .013, taper=0); s.fascia = o
        hb("brail", 8.36, .15, .09, (0, .0, 3.12), cw("rail", "#ffb84a", "#ffc62e"), .025, .012); m = cw("balu", "#fff0cf", "#f4f7ff")
        for i in range(21): x = -4.0 + i * .4; lth(f"balu{i}", [(0, 2.74), (.045, 2.74), (.045, 2.79), (.022, 2.83), (.038, 2.92), (.022, 3.02), (.04, 3.06), (.04, 3.09), (0, 3.09)], m, (x, 0, 0), .009, None, 12)
        for x in (-3.0, 3.0): lth(f"post{x}", [(0, 0), (.15, 0), (.15, .16), (.085, .22), (.085, 1.92), (.13, 1.98), (.13, 2.16), (0, 2.16)], cw("post", "#ffe2ae", "#ffffff"), (x, .22, 0), .013, None, 24)
        for x in (-1.9, 1.9): prism(f"brk{x}", [(0, 0)], 0, 0, None, None) if False else None
    def set(s, R, to):
        """R: how far the front has run; to = "old" | "new" """
        if not s.modern: return
        setwave(R, to == "old"); 
        for e, a, d in s.P: u = ss((R - d + .7) / 1.7); u = u if to == "new" else 1 - u; e.rotation_euler = (0, 0, a + math.pi * u)
def wallbars(n, par, w=1.0):
    """climbing bars in front of a wall panel (local, bars towards -y)"""
    m, m2 = bm_("wbar", "#ffb45a"), bm_("wbar2", "#d8743a"); e = _em(n); e.parent = par
    for x in (-w / 2, w / 2): hb(f"{n}u{x}", .07, .16, 2.75, (x, -.13, 1.40), m2, .01, .009, e)
    tubes_(n + "r", [[V((-w / 2 - .01, -.17, .25 + .23 * i)), V((w / 2 + .01, -.17, .25 + .23 * i))] for i in range(11)], .024, m, .008, e); return e
def tubes_(name, paths, r, mat, ol, par, m=10):
    """many round bars, one mesh + one ink mesh"""
    A_ = [tubeobj(f"{name}{i}", p, r, mat, ol, par, m) for i, p in enumerate(paths)]
    return join(name, A_, par)
def join(name, objs, par=None):
    """weld objects (each with its shell child) into one object with one shell; all in the same parent space"""
    b0, b1 = bmesh.new(), bmesh.new(); mats = []
    for o in objs:
        M_ = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale); q = o.data.copy(); q.transform(M_); k0 = len(mats); [mats.append(x) for x in o.data.materials]; 
        for p in q.polygons: p.material_index += k0
        b0.from_mesh(q)
        for c in o.children: h = c.data.copy(); h.transform(M_ @ Matrix.LocRotScale(c.location, c.rotation_euler, c.scale)); b1.from_mesh(h)
    for o in objs: [bpy.data.objects.remove(c) for c in list(o.children)]; bpy.data.objects.remove(o)
    sm = T.mesh_obj(name, b0, mats, "noline", smooth=False); sm.data.set_sharp_from_angle(angle=.9); [setattr(p, "use_smooth", True) for p in sm.data.polygons]; sm.parent = par
    if len(b1.verts): h = T.mesh_obj(name + "_ol", b1, _ink_hull_mat(), "noline"); h.parent = sm; h.visible_shadow = False
    return sm
def gaslamp(n, par, loc):
    e = _em(n); e.parent = par; e.location = loc; g = bm_("brass", "#ffc23a", gloss=.5); hb(n + "p", .12, .05, .22, (0, -.02, 0), g, .02, .008, e); tubeobj(n + "a", [V((0, -.04, 0)), V((0, -.14, -.05)), V((0, -.22, 0)), V((0, -.22, .06))], .014, g, .006, e, 8); lth(n + "g", [(.045, 0), (.085, .06), (.075, .14), (.05, .20), (.042, .20), (.066, .13), (.074, .06), (.038, .005)], T.flat("bb_shade", "#fff0b8", 1.05), (0, -.22, .06), .008, e, 20); return e
# ================================================================ hoop, basket, balls
def _weave(d, S):
    w, h = S; n, m = 28, 9; a, b = w / n, h / m; d.rectangle((0, 0, w, h), fill="#7a4424")
    for j in range(m):
        for i in range(n):
            x, y = i * a, j * b
            if (i + j) % 2: d.rounded_rectangle((x - a * .30, y + b * .10, x + a * 1.30, y + b * .90), b * .3, fill="#f2b45a", outline="#7a4424", width=6); d.line((x, y + b * .30, x + a, y + b * .30), fill="#ffd488", width=9)
    for j in range(m):
        for i in range(n):
            x, y = i * a, j * b
            if not (i + j) % 2: d.rounded_rectangle((x + a * .18, y - b * .22, x + a * .82, y + b * 1.22), a * .18, fill="#d98c3c", outline="#7a4424", width=6); d.line((x + a * .36, y, x + a * .36, y + b), fill="#f0a850", width=8)
class Basket:
    """peach basket, root in the middle of its rim (rim at z = 0), bottom at -.44; bottom=False leaves the bottom out. grow(k) 0..1"""
    H = .44; RB = .235
    def __init__(s, n="pb", bottom=True, k=1.):
        s.r = e = _em(n); s.k0 = k; H, R0, R1 = s.H, s.RB, HR + .01; m = T.toon("bb_weave", "#ffffff", tex=pic("weave", (2240, 640), _weave), shadow=SH); seg = 56; bm = bmesh.new(); uv = bm.loops.layers.uv.new(); G = []
        prof = [(R0, -H, 0), (R1, 0, 1), (R1 - .022, 0, 1), (R0 - .022, -H, 0)]; 
        for i in range(seg + 1): a = math.tau * i / seg; G.append([(V((r * math.cos(a), r * math.sin(a), z)), i / seg, v) for r, z, v in prof])
        Vt = [[bm.verts.new(p[0]) for p in g] for g in G[:-1]]; Vt.append(Vt[0])
        for i in range(seg):
            for j in range(4):
                q = (j + 1) % 4; f = bm.faces.new((Vt[i][j], Vt[i + 1][j], Vt[i + 1][q], Vt[i][q])); vv = [G[i][j], G[i + 1][j], G[i + 1][q], G[i][q]]
                for l, x in zip(f.loops, vv): l[uv].uv = (x[1], x[2])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n + "w", bm, m, "noline"); o.data.set_sharp_from_angle(angle=.9); A(e, o, .010)
        w = bm_("wick", "#ffc26a"); w2 = bm_("wick2", "#c87832")
        for i, (z, r, t, mm) in enumerate(((0, R1 - .010, .030, w), (-.055, R1 - .012, .021, w2), (-H + .015, R0, .026, w2))): q = torus(f"{n}t{i}", r, t, (0, 0, z), ZERO, mm, c="noline", seg=56, rs=10); A(e, q, .008)
        s.bot = None
        if bottom: s.bot = _em(n + "bt"); s.bot.parent = e; s.bot.location = (0, 0, -H + .012); A(s.bot, basketbottom(n + "bb", R0 - .012), .007)
    def grow(s, k): vis(s.r, k > .015); s.r.scale = (s.k0 * lerp(.97, 1, k),) * 2 + (max(k, .015) * s.k0,)
def _bot(d, S):
    w = S[0]; d.rectangle((0, 0, *S), fill="#c87832")
    for i in range(7): a = i * w / 7; d.rectangle((a, 0, a + w / 7, w), fill=("#e8a04e", "#dc9240", "#f0ac5a")[i % 3], outline="#7a4424", width=9)
def basketbottom(n, r, hole=0.):
    """round board; hole > 0 = a ring round a hole"""
    m = T.toon("bb_bot", "#ffffff", tex=pic("bot", (512, 512), _bot), shadow=SH); o = lathe(n, [(hole, -.014), (r, -.014), (r, .014), (hole, .014), (hole, -.014)] if hole else [(0, -.014), (r, -.014), (r, .014), (0, .014)], m, "noline", 44); u = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = (c.x / .5 + .5, c.y / .5 + .5)
    return o
def bracket(n, col="#8a4630"):
    """wooden block that holds the rim to the rail; local to the hoop's middle"""
    e = _em(n); hb(n + "a", .96, .10, .12, (0, HR + .045, -.035), bm_("brk" + col[1:], col), .012, .009, e); s_ = [ell_(f"{n}n{x}", (.026, .014, .026), (x * .40, HR - .012, -.035), bm_("iron", "#7f8cb0", gloss=.5), .006, e) for x in (-1, 1)]; e["n"] = 1; return e
class Hoop:
    """today's hoop: orange ring, white net, board. now(k) 1 = there, 0 = folded away behind the basket"""
    def __init__(s, n="hp"):
        s.r = _em(n); s.r.location = HC; A(s.r, torus(n + "ri", HR, .026, ZERO, ZERO, bm_("ring", "#ff5a1f", gloss=.5), c="noline", seg=64, rs=12), .009); s.net = _em(n + "ne"); s.net.parent = s.r; W_ = bm_("net", "#ffffff", shade=(.78, .78, .94)); N_ = 12; P_ = []
        pr = lambda v: lerp(HR - .005, .245, v ** .8) + .010 * math.sin(v * 9)
        for dr in (-1, 1):
            for i in range(N_): P_.append([V((pr(v) * math.cos(a), pr(v) * math.sin(a), -.02 - .31 * v)) for v, a in ((j / 8, math.tau * (i + dr * j / 8 * 2) / N_) for j in range(9))])
        tubes_(n + "nt", P_, .0085, W_, .0045, s.net, 6); s.bd = _em(n + "bd"); s.bd.parent = s.r; s.bd.location = (0, HR - .008, 0)          # clear of the balcony rail
        def board(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#ffffff"); d.rectangle((14, 14, w - 14, h - 14), outline="#ff4f3a", width=44); d.rectangle((w * .34, h * .40, w * .66, h * .80), outline="#2a2a5a", width=30)
        o = hb(n + "b", 1.12, .045, .86, (0, 0, .30), T.toon("bb_board", "#ffffff", tex=pic("board", (1120, 860), board), shadow=(.74, .72, .92)), .006, .012, s.bd); uvplane(o); u = o.data.uv_layers.active.data
        for q in o.data.polygons:       # edges of the board: plain white, no smeared paint
            if abs(q.normal.y) < .7:
                for l in q.loop_indices: u[l].uv = (.005, .005)
        hb(n + "k", .22, .16, .07, (0, -.075, -.01), bm_("ring", "#ff5a1f", gloss=.5), .01, .008, s.bd)
    def now(s, k): vis(s.r, k > .02); s.net.scale = (1, 1, max(.03, k)); s.bd.scale = (max(.03, k), 1, 1)
    def swish(s, u, v=0.): s.net.rotation_euler = (.0, 0, .25 * math.sin(u) * v); s.net.scale.z *= 1 + .16 * v * math.sin(u * 1.3); s.net.scale.x = s.net.scale.y = 1 + .06 * v * math.sin(u)
LEA = bm_("lea", "#a8582a", shade=(.62, .48, .62), gloss=.25); LEA2 = bm_("lea2", "#96491f", shade=(.62, .48, .62), gloss=.25); LSM = T.flat("bb_lsm", "#3a1c14"); LACE = bm_("lace", "#ffe9bf")
BR_ = .155
def _fin(name, bm, mats, R, ol): bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=R * 1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name + "_b", bm, mats, "noline"); _hull(o, ol, taper=.15); return o
def oldball(name="ob", R=BR_, seam=.05):
    """plain brown stitched leather ball of 18 strips with a lace (from the soccer Short)"""
    root = _em(name); root.rotation_mode = "QUATERNION"; bm = bmesh.new(); tm = lambda q: V([math.tan(x * math.pi / 4) for x in q]).normalized()
    for ax in range(3):
        for sg in (-1, 1):
            for k in range(3):
                u0, u1 = -1 + 2 * k / 3, -1 + 2 * (k + 1) / 3; a, b = (ax + 1) % 3, (ax + 2) % 3
                def at(u, v): q = [0, 0, 0]; q[ax] = sg; q[a] = u; q[b] = v; return tm(q)
                def ring(d, r, na=5, nb=15):
                    P_ = [(lerp(u0 + d, u1 - d, i / na), -1 + d) for i in range(na)] + [(u1 - d, lerp(-1 + d, 1 - d, i / nb)) for i in range(nb)] + [(lerp(u1 - d, u0 + d, i / na), 1 - d) for i in range(na)] + [(u0 + d, lerp(1 - d, -1 + d, i / nb)) for i in range(nb)]
                    return [bm.verts.new(at(*p) * R * r) for p in P_]
                G = [ring(0, .978), ring(seam * .5, .988), ring(seam, 1.0), ring(seam * 2.2, 1.008), ring(.20, 1.012), ring(.30, 1.013)]; n = len(G[0]); M_ = (k + ax) % 2
                for q, (g, h) in enumerate(zip(G, G[1:])):
                    for i in range(n): f = bm.faces.new((g[i], g[(i + 1) % n], h[(i + 1) % n], h[i])); f.material_index = 2 if q == 0 else M_; f.smooth = True
                g = G[-1]; na, nb = 5, 15; L_ = [g[0]] + [g[-i] for i in range(1, nb + 1)]; R_ = g[na:na + nb + 1]
                for i in range(nb): f = bm.faces.new([L_[i], *(g[1:na] if i == 0 else []), R_[i], R_[i + 1], *(g[na + nb + 1:na + nb + na] if i == nb - 1 else []), L_[i + 1]]); f.material_index = M_; f.smooth = True
    o = _fin(name, bm, [LEA, LEA2, LSM], R, .010); o.parent = root; y = -R * 1.02; q = tubeobj(name + "_sl", [V((-.40 * R, y, 0)), V((.40 * R, y, 0))], R * .03, LSM, 0, root); q.visible_shadow = False
    for i in range(6): z = (-.34 + .136 * i) * R; yy = -math.sqrt(max(0, (R * 1.03) ** 2 - z * z)); q = tubeobj(f"{name}_lc{i}", [V((z, yy + .010 * R, -.13 * R)), V((z + (.03 if i % 2 else -.03) * R, yy + .010 * R, .13 * R))], R * .040, LACE, 0, root); q.visible_shadow = False
    return root
def newball(name="nb", R=BR_):
    """plain orange ball with black lines"""
    n, m = 1536, 768; u = (np.arange(n) + .5) / n * math.tau; v = (.5 - (np.arange(m) + .5) / m) * math.pi; U, Vv = np.meshgrid(u, v); X, Y, Z = np.cos(Vv) * np.cos(U), np.cos(Vv) * np.sin(U), np.sin(Vv); out = np.zeros((m, n, 3)) + np.array(hx("#ff7f22"), float); w = .030
    q = np.abs(np.sqrt((X / .60) ** 2 + (Z / .86) ** 2) - 1); ln = (np.abs(X) < w) | (np.abs(Z) < w) | (q < w * 1.35); out[(np.sin(U * 70) * np.sin(Vv * 40) > .80) & ~ln] = hx("#f07018"); out[ln] = hx("#2a1a2a"); p = os.path.join(P.OUT, "bb_newball.png"); Image.fromarray(out.astype("u1")).filter(ImageFilter.GaussianBlur(.8)).save(p)
    root = _em(name); root.rotation_mode = "QUATERNION"; bm = T.bm_sphere(R, 48, 24); uvl = bm.loops.layers.uv.new()
    for f in bm.faces:
        c = f.calc_center_median(); a0 = math.atan2(c.y, c.x) % math.tau
        for l in f.loops: p_ = l.vert.co; pole = p_.xy.length < 1e-6; a = a0 if pole else math.atan2(p_.y, p_.x); a = a0 + ((a - a0 + math.pi) % math.tau - math.pi); l[uvl].uv = (a / math.tau, .5 + math.asin(clamp(p_.z / R, -1, 1)) / math.pi)
    o = T.mesh_obj(name + "_b", bm, T.toon("bb_nball", "#ffffff", tex=p, shadow=(.66, .52, .74)), "noline"); _hull(o, .010, taper=.15); o.parent = root; return root
def spin(o, ax, a): o.rotation_quaternion = Quaternion(V(ax).normalized(), a)
def arc(a, b, h, u): p = V(a).lerp(V(b), u); p.z += 4 * h * u * (1 - u); return p
def shade_(name, r=.16, a=.34):
    """soft violet spot on the floor under something in the air"""
    o = T.cyl(name, 1, .004, (0, 0, .006), T.flat(f"bb_shd{a}", "#2a1838", 1.0, a), c="noline", seg=36); o.scale = (r, r, 1); o.visible_shadow = False; return o
# ================================================================ ladder, tools
class Ladder:
    """leaning ladder: put(foot, top) with world points; rung(i) = its middle in the world; at(u) = point on the centre line"""
    def __init__(s, n="ld", L=2.9, w=.46, rungs=10):
        s.r = _em(n); s.L, s.w, s.n = L, w, rungs; m, m2 = bm_("lad", "#ffb03a"), bm_("lad2", "#ffd27a"); a = [tubeobj(f"{n}s{x}", [V((x * w / 2, 0, 0)), V((x * w / 2, 0, L))], .028, m, .008, s.r, 10) for x in (-1, 1)]; join(n + "ss", a, s.r)
        tubes_(n + "r", [[V((-w / 2, 0, L * (i + .6) / rungs)), V((w / 2, 0, L * (i + .6) / rungs))] for i in range(rungs)], .019, m2, .007, s.r)
    def put(s, foot, yaw=0., lean=.2): s.r.location = foot; s.r.rotation_euler = Euler((-lean, 0, D2(yaw))).to_matrix().to_euler(); s.M = Matrix.Translation(V(foot)) @ Matrix.Rotation(D2(yaw), 4, "Z") @ Matrix.Rotation(-lean, 4, "X")
    def at(s, x, z, y=0.): return s.M @ V((x, y, z))
    def rz(s, i): return s.L * (i + .6) / s.n
def climbpose(a, f, ld, q, yaw, off=-.23, hands=True, dz=0., **k):
    """stands on the ladder with the feet on rung q (float: climbing); body on the near side (-y of the ladder)"""
    st = ld.L / ld.n; i = math.floor(q); u = q - i; z = ld.rz(0) + st * q; c = ld.at(0, z, off); a.at(c.x, c.y, yaw, c.z - .055 + dz)
    def rung(j): return ld.at(0, ld.rz(0) + st * j)
    F = []; H = []
    for sd, sx in ((0, 1), (1, -1)):
        b = i + ((i + sd) % 2); lo = b if (i + sd) % 2 == 0 else b - 0
        r0 = i if (i + sd) % 2 == 0 else i - 1; w = ss(u) if (i + sd) % 2 else 0.; r1 = r0 + 2 * w if (i + sd) % 2 else r0
        p = ld.at(sx * .085, ld.rz(0) + st * (r1 + 1), -.035 - .05 * math.sin(math.pi * w)); F.append(tuple(V(a.loc(p)) + V((0, 0, .02))))
        r0 = i if (i + sd) % 2 else i - 1; w = 0. if (i + sd) % 2 else ss(u); r1 = r0 + 2 * w; H.append(ld.at(sx * (ld.w / 2 - .0), ld.rz(0) + st * (r1 + 2.9), -.035))
    if hands: k.setdefault("armL", H[0]); k.setdefault("armR", H[1])
    k.setdefault("legs", F); k.setdefault("lean", .06); a.pose(f, **k)
def hammer_(n="hm"):
    """root = grip, handle along +z, striking face to +y"""
    e = _em(n); hrod(n + "h", (0, 0, -.06), (0, 0, .24), .015, bm_("hnd", "#ffb03a"), .006, e); o = lth(n + "b", [(0, -.08), (.020, -.08), (.026, -.02), (.034, .03), (.040, .04), (.040, .085), (0, .085)], bm_("iron", "#7f8cb0", gloss=.5), (0, 0, .24), .007, e, 20, rot=(-math.pi / 2, 0, 0)); return e
def saw_(n="sw"):
    """root = grip, blade along +x, teeth up (+z)"""
    e = _em(n); hb(n + "g", .10, .035, .13, (-.02, 0, 0), bm_("sawg", "#e2433a", gloss=.3), .015, .008, e); P_ = [(.02, -.045)] + [(.02 + .46 * i / 23, .050 + (.016 if i % 2 else 0) - .02 * i / 23) for i in range(24)] + [(.48, -.010)]
    q = prism(n + "b", P_, .006, .012, bm_("steel", "#d4def4", gloss=.6), e, .006); return e
def peach(n, r=.085, seed=0):
    e = _em(n); e.rotation_mode = "QUATERNION"; bm = T.bm_sphere(1, 26, 18)
    for v in bm.verts:
        x, y, z = v.co; q = 1 - .10 * math.exp(-(x / .16) ** 2) * (1 if y < .2 else 0); v.co = V((x * q, y * q, z * .94 - .10 * math.exp(-(x * x + y * y) / .05) * (z > 0))) * r
    o = T.mesh_obj(n + "b", bm, bm_("peach", "#ffa45a", shade=(.86, .46, .52), lo=-.1, hi=1.05), "noline"); A(e, o, .008); hrod(n + "s", (0, 0, r * .78), (.01, 0, r * 1.12), .009, bm_("stem", "#7a4a2a"), 0, e)
    bm = T.bm_sphere(1, 12, 8); 
    for v in bm.verts: t = (v.co.x + 1) / 2; v.co = V((t * r * 1.05, v.co.y * r * .34 * math.sin(math.pi * min(1, t * .9 + .05)), v.co.z * .006 + .03 * math.sin(t * 3)))
    q = T.mesh_obj(n + "l", bm, bm_("pleaf", "#5fc04a", shade=(.5, .6, .7)), "noline"); q.location = (0, 0, r * .88); A(e, q, .005); return e
# ================================================================ cast (same clothes in every scene)
class Act(HK.Act):
    """as in the shoe Short; .arm = length of upper and lower arm of this actor"""
    arm = .25
    def pose(s, f, *a, **k): C.ARM_L = s.arm; super().pose(f, *a, **k)
    def W(s, p): return V((s.x, s.y, s.z)) + Matrix.Rotation(s.yaw, 3, "Z") @ (V(p) * s.ch.scale)
def trousers(ch, col="#8088a0", dark=None):
    m = bm_("tr" + col[1:], col, shade=(.62, .60, .82)); bm = _bean_bm(C.TOR_RX * 1.05, C.TOR_RY * 1.05, C.TOR_RZ * 1.02); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, -.065), plane_no=(0, 0, 1), clear_outer=True); o = T.mesh_obj(ch.name + "_trb", bm, m, "chars"); o.parent = ch.torso; _hull(o, .012)
    for s in "LR":
        for k, r, z0, z1 in (("thigh", 2.75, -.5, .5), ("shin", 2.65, -.5, .40)):
            for ink in (0, 1):
                g = r + (.62 if ink else 0); bm = T.bm_cyl(g, 1, 14, g * (.98 if k == "thigh" else 1.12)); 
                for v in bm.verts: v.co.z = lerp(z0, z1 + (.012 if ink and k == "shin" else 0), v.co.z + .5)
                if k == "shin":      # cone made with r2 at the top = hem end
                    pass
                if ink: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
                q = T.mesh_obj(f"{ch.name}_{k}{s}{ink}", bm, _ink_hull_mat() if ink else m, "noline"); q.parent = ch.seg[k + s]; q.visible_shadow = not ink
        q = T.ell(f"{ch.name}_kn{s}", (.0375,) * 3, ZERO, m, c="noline", seg=16, rings=10); q.parent = ch.joint["knee" + s]; _hull(q, .0083, taper=0)
def glasses(ch, col="#ffc23a"):
    m = bm_("gls", col, gloss=.6); y = -RY * 1.02
    for s in (-1, 1): q = torus(f"{ch.name}_gl{s}", .073, .0085, (s * .068 + .004, y - .014, .0), X90, m, c="noline", seg=36, rs=8); q.parent = ch.head; q.visible_shadow = False; _hull(q, .004, taper=0)
    q = tubeobj(ch.name + "_glb", [V((-.006, y - .016, .012)), V((.014, y - .016, .012))], .0085, m, .004, ch.head); q.visible_shadow = False
def shirtfront(ch):
    fr = _tor(ch); o = patch(ch.name + "_sf", [(-.050, .050, .17), (-.044, .044, .10), (-.026, .026, .03), (-.004, .004, -.03)], fr, .008, bm_("linen", "#fffaf0", shade=(.78, .76, .92)), n=6); o.parent = ch.torso; _hull(o, .004, taper=0)
def naismith(name="jn", seed=5):
    a = Act(Char(name, shirt="#7350c0", hair="#6a3d22"), seed); trousers(a.ch, "#5a3fa0"); shirtfront(a.ch); tie(a.ch, "#ffc23a", bow=True); glasses(a.ch); moust(a.ch, "#5a3018", .92); return a
def janitor(name="ja", seed=8):
    a = Act(Char(name, shirt="#3fa85a", hair="#b8b2c4", hair_style="none"), seed); trousers(a.ch, "#35508f"); braces(a.ch, "#8a4a2c"); shell_hat(a.ch, "flat", "#9a5f3a", .60, -.05, .26, 1.09); moust(a.ch, "#8d88a0", 1.0); a.mo = [bpy.data.objects[f"{name}_mu{s}"] for s in (-1, 1)]; return a
def mo_len(a, k):
    """the janitor's moustache k times as long"""
    for o in a.mo: o.scale = (k, 1 + .05 * (k - 1), 1 + .16 * (k - 1)); o.location = (0, -.012 * (k - 1), .010 * (k - 1))
SW = ("#e8453c", "#ffc02e", "#3f8fe8", "#ff7fb0", "#fff2dc", "#ff8a3a", "#a06ae0", "#8ac83c", "#2f5fc8"); HR_ = ("#4a2a1e", "#c8702a", "#2b2230", "#e0a040", "#7a4526")
def student(i, name=None, k=None):
    """one of the eighteen: bright jersey, long grey trousers, some with a moustache. 0 = the one who will score"""
    a = Act(Char(name or f"st{i}", shirt=SW[i % 9], stripes=("#fff2dc" if i % 9 != 4 else "#e8453c") if i % 4 == 2 else None, hair=HR_[(i * 3 + i // 9) % 5]), 3 + i * 7); trousers(a.ch, ("#8a92aa", "#7a8098", "#9aa0b4")[i % 3])
    if i % 2 == 0 and i: moust(a.ch, HR_[(i * 3 + i // 9) % 5], .72 + .1 * (i % 3))
    if i % 4 == 2: pass
    else: collar(a.ch, "#fff8ea" if i % 9 != 4 else "#e8453c")
    a.i = i; return scaled(a, k or (1.0, .96, 1.04, .93)[i % 4])
def collar(ch, col): q = lathe(ch.name + "_co", [(.080, .200), (.110, .196), (.124, .172), (.112, .158), (.085, .160)], bm_("col" + col[1:], col), "noline", 28, smooth=True); q.scale.y = .90; q.parent = ch.torso; _hull(q, .005, taper=0)
def pro(name="pr", seed=3):
    """today's player: violet jersey with a yellow stripe, red headband"""
    a = Act(Char(name, shirt="#6a3ff0", hair="#3a2028"), seed); a.arm = .29; fr = _tor(a.ch); m = bm_("prs", "#ffd23f")
    for x in (-1, 1): o = patch(f"{name}_ps{x}", [(x * (.050 + .012) - .012, x * (.050 + .012) + .012, z) for z in (.15, .08, .0, -.08, -.14)], fr, .008, m, n=3); o.parent = a.ch.torso; _hull(o, .003, taper=0)
    bv = _bvh(); G = []; n = 72; z = RZ * .43
    def hb_pt(t, dz, o_):  # the front rises a little and stands off the head, so the wavy fringe stays under the band seen from above; HBUP=1 is for frames 1336-1360 only
        w = max(0, .35 + math.cos(t)) / 1.35 if os.environ.get('HBUP') else 0; zz = z + dz + (.034 if dz > 0 else 0) * w; d = V((math.sin(t), -math.cos(t), 0)); h = bv.ray_cast(V((0, 0, zz)), d)[0] or V((0, -.2, 0))
        return d * (h.xy.length * 1.05 + o_ + (.020 if dz > .035 else .014 if dz > 0 else .004) * w) + V((0, 0, zz))
    for dz, o_ in ((.040, .006), (.030, .026), (-.030, .026), (-.040, .006)): G.append([hb_pt(math.tau * i / n, dz, o_) for i in range(n)])
    o = grid_obj(name + "_hb", G, bm_("hband", "#ff3f5a"), True, .007, a.ch.head); a.short = shorts(a.ch, "#6a3ff0"); return a
def shorts(ch, col):
    m = bm_("sh" + col[1:], col); bm = _bean_bm(C.TOR_RX * 1.05, C.TOR_RY * 1.05, C.TOR_RZ * 1.02); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, -.075), plane_no=(0, 0, 1), clear_outer=True); o = T.mesh_obj(ch.name + "_trb", bm, m, "chars"); o.parent = ch.torso; _hull(o, .012)
    for s in "LR":
        for ink in (0, 1):
            bm = T.bm_cyl(3.3 + .62 * ink, 1, 16)
            for v in bm.verts: v.co.z = lerp(-.5, .22 + .03 * ink, v.co.z + .5)
            if ink: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
            q = T.mesh_obj(f"{ch.name}_so{s}{ink}", bm, _ink_hull_mat() if ink else m, "noline"); q.parent = ch.seg["thigh" + s]; q.visible_shadow = not ink
STAND = ((.085, 0, 0), (-.085, 0, 0))
def stroll(a, f, x, y, yaw, d, m=1., st=.30, z=0., **k):
    """walk with planted feet; d = way gone, m = how much walking"""
    a.at(x, y, yaw, z); ph = d / (2 * st) / a.ch.scale; lg = [tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(ph, st, .075), STAND)]; s = .11 * math.sin(ph * math.tau) * m
    k.setdefault("armL", (.185, s, .53)); k.setdefault("armR", (-.185, -s, .53)); a.pose(f, legs=k.pop("legs", lg), bob=k.pop("bob", .016 * abs(math.sin(ph * math.tau)) * m), lean=k.pop("lean", .04 * m), **k)
def look(a, p, m=1.): y, n = look_at(a, p); return dict(head_yaw=clamp(y, -.9, .9) * m, head_nod=clamp(n, -.55, .4) * m)
class Eyes:
    """the balcony comes alive: two eyes and brows on its front board. set(open 0..1, look x, look z, brow, squint)"""
    def __init__(s, n="be", par=None, x=.86, z=2.40):
        s.e = []; wh = T.flat("bb_eyew", "#ffffff")
        for sd in (-1, 1):
            e = _em(f"{n}{sd}"); e.parent = par; e.location = (sd * x, -.075, z); o = T.ell(f"{n}w{sd}", (.205, .035, .245), ZERO, wh, c="noline", seg=36, rings=20); A(e, o, .020); p = _em(f"{n}p{sd}"); p.parent = e; q = T.ell(f"{n}i{sd}", (.098, .02, .125), (0, -.032, 0), INKT, c="noline", seg=28, rings=14); q.parent = p; g = T.ell(f"{n}g{sd}", (.034, .01, .042), (-.032, -.052, .045), wh, c="noline", seg=16, rings=10); g.parent = p
            b = _em(f"{n}b{sd}"); b.parent = e; b.location = (0, -.04, .335); tubeobj(f"{n}bw{sd}", [V((x_, 0, .06 * (1 - (x_ / .22) ** 2))) for x_ in (-.22, -.12, 0, .12, .22)], .034, INKT, 0, b); s.e.append((e, p, b, sd)); quiet(e)
    def set(s, op=1., lx=0., lz=0., brow=0., lid=1.):
        for e, p, b, sd in s.e: vis(e, op > .02); e.scale = (max(op, .02), 1, max(op, .02) * lid); p.location = (lx * .085, -.004 * 0, lz * .095); b.location.z = .335 + .05 * brow; b.rotation_euler = (0, sd * .22 * brow, 0)
# ================================================================ small props used in several scenes
def fly(f, K_):
    """ball path: knots (frame, point, height of the arc that leads to the NEXT knot)"""
    if f <= K_[0][0]: return V(K_[0][1])
    for a, b in zip(K_, K_[1:]):
        if f <= b[0]: return arc(a[1], b[1], a[2], (f - a[0]) / (b[0] - a[0]))
    return V(K_[-1][1])
class Tape:
    """measuring tape: red case on the floor (or hung up), the yellow band runs out along +z; set(length, flag 0..1)"""
    def __init__(s, n="tp", down=False, side=1):
        s.r = _em(n); s.down = down; m = bm_("tcase", "#e2333a", gloss=.4); g = -1 if down else 1; s.g = g; lth(n + "c", [(0, -.055), (.11, -.055), (.125, -.04), (.125, .04), (.11, .055), (0, .055)], m, (.055 * side, 0, g * .125), .010, s.r, 32, rot=X90); lth(n + "d", [(0, -.066), (.045, -.066), (.045, .066), (0, .066)], bm_("tcase2", "#ffd23f"), (.055 * side, 0, g * .125), .006, s.r, 20, rot=X90)
        def band(d, S):
            w, h = S; d.rectangle((0, 0, w, h), fill="#ffd21f")
            for i in range(41): y = h * i / 40; d.rectangle((0, y - 4, w * (.62 if i % 4 == 0 else .34), y + 4), fill="#2a1c3c")
        o = box(n + "b", .085, .014, 2.45, (-.05 * side, 0, 1.225), T.toon("bb_band", "#ffffff", tex=pic("band", (100, 2800), band), ao=False), 0, c="noline"); uvplane(o); o.visible_shadow = False
        for v in o.data.vertices: v.co.z += 0
        s.b = _em(n + "e"); s.b.parent = s.r; s.b.location = (0, 0, g * .06); o.parent = s.b; _hull(o, .008, taper=0); s.h = _em(n + "h"); s.h.parent = s.r; hb(n + "k", .13, .05, .035, (-.05 * side, -.01, 0), bm_("iron", "#7f8cb0", gloss=.5), .008, .008, s.h)
        def tag(d, S): d.rectangle((0, 0, *S), fill="#fff6dc"); d.rectangle((0, 0, S[0] - 1, S[1] - 1), outline="#e2333a", width=26); word(d, S, "10 FT", "#2a1c3c", .60)
        s.t = _em(n + "t"); s.t.parent = s.r; q = hb(n + "g", .56, .035, .27, (-side * .41, -.035, 0), T.toon("bb_tag", "#ffffff", tex=pic("tag", (1120, 540), tag), ao=False), .008, .011, s.t); uvplane(q)
    def set(s, L, flag=0., fz=None): L = max(.05, L); s.b.scale = (1, 1, s.g * (L - .06) / 2.45 if L > .07 else .004); s.h.location = (0, 0, s.g * L); vis(s.t, flag > .03); s.t.scale = (max(flag, .03),) * 3; s.t.location = (0, 0, s.g * (L * .55 if fz is None else fz))
def note(n, col="#2a1838"):
    """music note, .3 high"""
    e = _em(n); m = T.flat("bb_note" + col[1:], col); a = [ell_(n + "a", (.075, .03, .055), (-.055, 0, 0), m, 0, e, rot=(0, -.35, 0)), ell_(n + "c", (.075, .03, .055), (.145, 0, .03), m, 0, e, rot=(0, -.35, 0)), hrod(n + "s", V((.01, 0, .01)), V((.01, 0, .26)), .014, m, 0, e), hrod(n + "r", V((.21, 0, .04)), V((.21, 0, .29)), .014, m, 0, e), hrod(n + "t", V((.0, 0, .255)), V((.22, 0, .285)), .026, m, 0, e)]; quiet(e); return e
def bench(n, loc, L=2.2, yaw=0., wave=None):
    e = _em(n); e.location = loc; e.rotation_euler = (0, 0, D2(yaw)); hb(n + "t", L, .34, .07, (0, 0, .42), wave or bm_("bench", "#e8944a"), .015, .011, e); [hb(f"{n}l{s}", .10, .26, .37, (s * (L / 2 - .25), 0, .20), bm_("bench2", "#a85a38"), .012, .010, e) for s in (-1, 1)]; return e
def spl(f, *K_):
    """smooth curve through (frame, number or tuple), no overshoot, never stops at a knot it only passes"""
    one = not hasattr(K_[0][1], "__len__"); v = [_h1(f, [(k[0], k[1] if one else k[1][c]) for k in K_]) for c in range(1 if one else len(K_[0][1]))]; return v[0] if one else V(v)
def _h1(f, K_):
    n = len(K_); f = clamp(f, K_[0][0], K_[-1][0]); i = max(0, min(n - 2, next((j for j in range(n - 1) if f < K_[j + 1][0]), n - 2)))
    def tg(j):
        if j in (0, n - 1): return 0.
        a = (K_[j][1] - K_[j - 1][1]) / (K_[j][0] - K_[j - 1][0]); b = (K_[j + 1][1] - K_[j][1]) / (K_[j + 1][0] - K_[j][0]); return 0. if a * b <= 0 else 2 * a * b / (a + b)
    h = K_[i + 1][0] - K_[i][0]; u = (f - K_[i][0]) / h; return (2 * u ** 3 - 3 * u * u + 1) * K_[i][1] + (u ** 3 - 2 * u * u + u) * h * tg(i) + (3 * u * u - 2 * u ** 3) * K_[i + 1][1] + (u ** 3 - u * u) * h * tg(i + 1)
def ex(f, *K_):
    """expression by frame: (from frame, name)"""
    r = K_[0][1]
    for a, b in K_: r = b if f >= a else r
    return r
def uvw(o, x0, x1, z0, z1):
    """picture coordinates by place in the world, for a wall made of several boxes"""
    u = (o.data.uv_layers.active or o.data.uv_layers.new(name="UVMap")).data; M_ = o.location
    for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u[lp.index].uv = ((c.x + M_.x - x0) / (x1 - x0), (c.z + M_.z - z0) / (z1 - z0))
    return o
def clear_of(p, faces, a0=.10):
    """0..1: 0 when a flying thing at p would stand before one of these faces (seen from the camera, which must be set already)"""
    c = cam.matrix_world.translation; d = V(p) - c; k = 1.
    for q, r in faces: e = V(q) - c; k = min(k, ss((d.angle(e) - r / e.length) / a0)) if d.length < e.length + .1 and d.length > .01 else k
    return k
def wclock(n, loc, r=.42):
    """wall clock facing -y; hands turn about y"""
    e = _em(n); e.location = loc; lth(n + "r", [(0, -.05), (r, -.05), (r + .03, 0), (r, .05), (r * .86, .05), (r * .84, .02), (0, .02)], bm_("clkr", "#8a4630"), (0, 0, 0), .013, e, 48, rot=(math.pi / 2, 0, 0))
    def dial(d, S):
        w = S[0]; d.rectangle((0, 0, w, w), fill="#fff8e6")
        for i in range(12): a = math.tau * i / 12; q = .036 if i % 3 else .055; x, y = w / 2 + .40 * w * math.sin(a), w / 2 - .40 * w * math.cos(a); d.ellipse((x - q * w, y - q * w, x + q * w, y + q * w), fill="#2a1c3c")
    o = T.cyl(n + "f", r * .85, .02, (0, -.03, 0), T.toon("bb_dial", "#ffffff", tex=pic("dial", (640, 640), dial), ao=False), rot=(math.pi / 2, 0, 0), c="noline", seg=48); u = o.data.uv_layers.active or o.data.uv_layers.new(name="UVMap"); o.parent = e
    for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = (.5 + c.x / (2 * r * .85), .5 + (c.y if abs(c.y) > 1e-9 else 0) / (2 * r * .85))
    H_ = []
    for i, (l, w) in enumerate(((.42, .034), (.68, .024))): h = _em(f"{n}h{i}"); h.parent = e; h.location = (0, -.055 - .012 * i, 0); hrod(f"{n}k{i}", V((0, 0, -.05)), V((0, 0, r * l)), w * r / .42, INKT, 0, h); H_.append(h)
    return e, H_
def droop(a, k):
    """moustache ends hang down (k > 0)"""
    for s in (-1, 1):
        o = bpy.data.objects.get(f"{a.ch.name}_mu{s}")
        if o: o.rotation_euler = (0, s * k, 0)
def drop_path(p0, t0, land, f, z=.075, g=.011, b=.42, roll=(0, 0), n=2):
    """a small round thing let go at p0 on frame t0: falls to land (x, y), bounces n times going on by roll (x, y per frame). returns (point, metres rolled)"""
    p0 = V(p0); t = f - t0
    if t <= 0: return p0, 0.
    T0 = math.sqrt(2 * max(.01, p0.z - z) / g); q = V((land[0], land[1], z))
    if t < T0: u = t / T0; return V((lerp(p0.x, q.x, u), lerp(p0.y, q.y, u), p0.z - .5 * g * t * t)), .0
    v = g * T0 * b; s = t - T0; D_ = V((roll[0], roll[1], 0)); d = 26 * (1 - math.exp(-s / 26)); p = q + D_ * d; h = 0; a = 0.
    for _ in range(n):
        T_ = 2 * v / g
        if a <= s < a + T_: h = v * (s - a) - .5 * g * (s - a) ** 2; break
        a += T_; v *= b
    p.z += h; return p, D_.length * d
