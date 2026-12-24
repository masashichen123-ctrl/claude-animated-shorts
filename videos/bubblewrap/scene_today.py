# "Why does bubble wrap exist?" - today's living room. Part A = the opening (pops, then the bubble wallpaper), part B = the kind that does not pop and the happy end that cuts back to frame 0.
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl
import char3d as C, random, faces as F
from char3d import FACES
from PIL import Image, ImageDraw

# ================================================================ timing (TIMING.md)
A0, A1 = 0, 108
A_POPS = [(3, "R", 0), (13, "L", 1), (20, "R", 2), (27, "L", 3), (33, "R", 4), (38, "L", 5), (43, "R", 6)]     # frame, hand, place: "Why ... exist?"
A_HEAR = 49                         # a creak: he looks round ("Because")
A_GO, A_STOP = 53, 68               # walks over, the camera swings with him ("really bad")
A_PEEL, A_FLOP = 70, 82             # the paper lets go / covers the cat ("wallpaper")
A_CLAW = 95                         # a claw from inside: pop
B0, B1 = 820, 1099
B_PRESS = 834                       # first finger on the new kind ("2015"): it only sinks in
B_P2, B_P3, B_P4 = 849, 857, 865    # left, right, left: the air runs to and fro
B_DIVE, B_PIN, B_ROLL = 870, 877, 881      # fetches a rolling pin ("company made")
B_CUT1 = 896                        # jumps on it ("kind")
B_LAND1, B_LAND2 = 909, 920         # feet ("not"), bottom ("pop")
B_CUT2, B_FURY = 931, 946           # three of them at the parcel ("people"), steam ("furious")
B_CUT3 = 971                        # the parcel ("so the worst")
B_OPEN = 978
B_GIFT, B_TOSS, B_SOFA = 988, 1008, 1027   # ring comes out, goes over the shoulder, lands on the sofa
B_GUSH, B_HUG = 1012, 1036          # the wrap pours out / is hugged ("best")
B_DOWN = 1055                       # and laid out again
B_POPS = [(1066, "kd", "R", 2), (1069, "md", "R", 0), (1072, "dd", "L", 0), (1076, "kd", "L", 3), (1079, "md", "R", 1), (1082, "dd", "L", 1)]
B_CALM = 1086                       # everybody aims at the next bubble, as in frame 0
DEG = math.radians

# ================================================================ faces and textures of this file
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
PINK, RED = (255, 150, 150, 255), (244, 84, 74, 255)
def _puff(im, d, b, lk):
    """cheeks blown up like balloons, big eyes on the bubble below, tiny pressed mouth"""
    m = .09 * lk + .02
    for s in (-1, 1):
        x, y = s * .25 + m, -.10; F.ell(d, x, y, .20, .215, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x - s * .035 + .05 * lk, y + .075, .095, .105); F.ell(d, x - s * .035 + .05 * lk - .03, y + .035, .030, .032, fill=F.WHITE); F.brow(d, x, -.47, s, -.02, .02, .06)
        cx = m + s * .40; F.ell(d, cx, .37, .215, .19, fill=PINK); F.stroke(d, F.arc(cx, .37, .235, .215, -70 if s > 0 else 75, 105 if s > 0 else 250), .050, taper=.35); F.ell(d, cx - .06, .30, .055, .035, fill=F.WHITE)
    F.ell(d, m, .40, .060, .050); F.stroke(d, [(m - .085, .355), (m - .055, .40), (m - .085, .445)], .028, taper=.5); F.stroke(d, [(m + .085, .355), (m + .055, .40), (m + .085, .445)], .028, taper=.5)
def _fury(im, d, b, lk):
    """red cheeks, V brows, shouting mouth full of teeth"""
    m = .09 * lk + .02
    for s in (-1, 1):
        x = s * .25 + m; F.ell(d, m + s * .47, .22, .21, .17, fill=RED); F.ell(d, x, -.02, .165, .155, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x - s * .03 + .04 * lk, .02, .060, .070); F.poly(d, [(x - s * .20, -.02), (x + s * .20, -.22), (x - s * .20, -.22)], (251, 248, 244, 255)); F.brow(d, x, -.19, s, .13, -.09, -.01, .46, .125)
    F.open_mouth(im, m, .24, .29, .30, teeth=.10)
def _bliss(im, d, b, lk):
    """eyes shut, pink cheeks, wide soft smile"""
    m = .09 * lk + .02
    for s in (-1, 1): F.ell(d, m + s * .44, .22, .15, .11, fill=PINK); F.eye_happy(d, m + s * .25, .02, .17, .11); F.brow(d, m + s * .25, -.30, s, -.05, -.02, .05)
    F.stroke(d, F.arc(m, .20, .24, .19, 15, 165), .065, taper=.35)
for n_, g_ in (("bw_puff", _puff), ("bw_fury2", _fury), ("bw_bliss", _bliss)): _face(n_, g_)
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
def _paper(im, d, k):
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#ffc987")
    for i in range(4):
        x = S * i / 4; d.rectangle((x, 0, x + S / 8, S), fill="#ffb469")
        for j in range(4): y = S * (j + .5 * (i % 2) + .25) / 4; cx = x + S * 3 / 16; r = S * .028; d.polygon([(cx, y - r * 1.4), (cx + r, y), (cx, y + r * 1.4), (cx - r, y)], fill="#ff7d5c")
def _sky(im, d, k):
    S, H = im.size
    for y in range(H): u = y / H; d.line((0, y, S, y), fill=tuple(int(lerp(a, b, u)) for a, b in zip((62, 150, 240), (190, 232, 255))))
    for x, y, r in ((.25, .22, .10), (.36, .18, .13), (.48, .23, .09), (.72, .40, .08), (.82, .37, .10)): d.ellipse((S * (x - r), H * (y - r * .6), S * (x + r), H * (y + r * .6)), fill="#ffffff")
    d.ellipse((-S * .4, H * .72, S * .8, H * 1.5), fill="#5cc04a"); d.ellipse((S * .3, H * .80, S * 1.5, H * 1.6), fill="#3fa644")
def _art(cols):
    def fn(im, d, k): S, H = im.size; d.rectangle((0, 0, S, H), fill=cols[0]); d.ellipse((S * .15, H * .12, S * .85, H * .62), fill=cols[1]); d.polygon([(0, H), (S * .4, H * .45), (S * .8, H)], fill=cols[2]); d.polygon([(S * .4, H), (S * .8, H * .58), (S * 1.2, H)], fill=cols[3])
    return fn
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
WALL = tx("bwt_paper2", (512, 512), _paper, shadow=(.84, .62, .66)); FLOOR = T.toon("bwt_floor", "#ffffff", tex=P.planks("bwt_floor", "#c98148", "#7a4426", 6, vertical=False, size=1024, joints=True))
WHT = T.toon("bwt_wht", "#fff6e8", shadow=(.66, .62, .82)); WOOD = T.toon("bwt_wood", "#ffffff", tex=P.planks("bwt_wood", "#e9b67c", "#a06a3c", 3, size=512, vertical=False, nails=False))
def sf(n, c, **k): return soft("bwt_" + n, c, shade=k.pop("shade", (.62, .54, .74)), lo=0., hi=1.2, **k)
CARD = sf("card", "#d99a5a", shade=(.62, .50, .60)); CARD2 = sf("card2", "#e8b074", shade=(.66, .54, .62)); CARDI = sf("cardi", "#a9683a", shade=(.55, .44, .56)); TAPE = sf("tape", "#f4e2b0", gloss=.3); STICKY = sf("sticky", "#ff4f8b", gloss=.35)
SOFA = sf("sofa", "#7a4fd0", shade=(.56, .50, .74)); SOFA2 = sf("sofa2", "#9468e6", shade=(.58, .54, .78)); sRED = sf("red", "#f0374a", gloss=.4); sWHT = sf("wht", "#fff6e6"); sGRN = sf("grn", "#37a34c", gloss=.3); sTEAL = sf("teal", "#12b0a4", gloss=.3); sORG = sf("org", "#ff6a2a", gloss=.3); sYEL = sf("yel", "#ffc42e", gloss=.4); sWOOD = sf("swood", "#e0a566", gloss=.2); INKM = T.flat("limb_ink", INK); GLOW = T.flat("bwt_glow", "#fff0b8", 1.0); DRK = T.flat("bwt_dark", "#5a3324", 1.0)
RIMC = T.flat("bwt_rim", "#2f6fae", 1.0); RIMN = T.flat("bwt_rimn", "#2f8f78", 1.0); HFILM = soft("bwt_film", "#8fd3f5", shade=(.50, .62, .92), lo=0., hi=1.25, gloss=.75, edge=.30); NFILM = soft("bwt_new", "#93e6c4", shade=(.52, .74, .78), lo=0., hi=1.25, gloss=.6, edge=.25); NFLAT = soft("bwt_newf", "#c9f3e2", shade=(.66, .80, .86), lo=0., hi=1.2)

# ================================================================ small tools
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, ks):
    if f <= ks[0][0]: return ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: u = ss((f - a) / (b - a)); return p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u)
    return ks[-1][1]
def kids(o, out):
    for c in o.children:
        if c.type == "MESH": out.append(c)
        kids(c, out)
    return out
def fuse(root):
    """melt all still parts under a root into one mesh (plus one for the outlines, which cast no shadow)"""
    bpy.context.view_layer.update(); inv = root.matrix_world.inverted(); L = kids(root, [])
    for tag in ("s", "o"):
        g = [o for o in L if (o.name.find("_ol") >= 0) == (tag == "o") and o.users_collection[0].name == "noline"]
        if not g: continue
        bm = bmesh.new(); mats = []
        for o in g:
            n0 = len(bm.faces); bm.from_mesh(o.data); mw = inv @ o.matrix_world; bm.faces.ensure_lookup_table(); fs = bm.faces[n0:]; mp = []
            for m in o.data.materials:
                if m not in mats: mats.append(m)
                mp.append(mats.index(m))
            for v in {v for q in fs for v in q.verts}: v.co = mw @ v.co
            for q in fs: q.material_index = mp[q.material_index] if mp else 0
        q = T.mesh_obj(root.name + "_fz" + tag, bm, mats, "noline", smooth=False); q.parent = root; q.visible_shadow = tag == "s"
        for o in g: L.remove(o)
        for o in g: bpy.data.objects.remove(o)
def put(root, *items):
    for o, ol in items: o.parent = root; _hull(o, ol, taper=0.0) if ol else None
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ (V(p) * getattr(a, "k", 1))
class Small(Act):
    """the kid is .86 of an adult: targets in the world are divided by it"""
    def __init__(s, ch, seed, k): super().__init__(ch, seed); s.k = k
    def loc(s, p): return tuple(V(super().loc(p)) / s.k)
def reach(f, a, *want):
    for s, w in want:
        e = (a.ch.hand_world(s) - w).length
        if e > .03: print(f"REACH {f} {a.ch.name} {s} {e:.3f}", flush=True)
def show(objs, on):
    for o in objs: o.hide_render = not on
def tree_(root): return kids(root, [])

# ================================================================ bubble sheets with drawn rims
def _norm(fn, u, v):
    e = 1e-3; P_ = lambda a, b: (lambda q: q if isinstance(q, np.ndarray) else np.stack([np.broadcast_to(x, a.shape) for x in q], 1))(fn(a, b)).astype(float); n = np.cross(P_(u + e, v) - P_(u - e, v), P_(u, v + e) - P_(u, v - e)); return P_(u, v), n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
def _setco(o, co): o.data.vertices.foreach_set("co", co.astype("f4").ravel()); o.data.update()
class Hero(Wrap):
    """Wrap with an ink-blue drawn rim round every bubble"""
    def __init__(s, name, w, h, pitch, r, mat=HFILM, seg=20, rings=5, off=0.0):
        super().__init__(name, w, h, pitch, r, mat, rings, seg); s.r = r; s.off = off; U, Vv, B, Fc = [], [], [], []; n = 24
        for k, (cu, cv) in enumerate(s.c):
            b = len(U)
            for q in (.97, 1.10):
                for m in range(n): t = math.tau * m / n; U.append(cu + r * q * math.cos(t) / w); Vv.append(cv + r * q * math.sin(t) / h); B.append(k)
            Fc += [(b + m, b + (m + 1) % n, b + n + (m + 1) % n, b + n + m) for m in range(n)]
        me = bpy.data.meshes.new(name + "_rm"); me.from_pydata([(0, 0, 0)] * len(U), [], Fc); me.materials.append(RIMC); s.rim = bpy.data.objects.new(name + "_rm", me); T.link(s.rim, "noline"); s.rim.parent = s.o; s.rim.visible_shadow = False; s.ru, s.rv = np.array(U), np.array(Vv); s.rb = np.array(B)
    def shape(s, fn, side=1):
        s.fn = fn; g = fn if not s.off else (lambda u, v: (lambda p, n: p + n * s.off * side)(*_norm(fn, u, v))); super().shape(g, side); p, n = _norm(g, s.ru, s.rv); _setco(s.rim, p + n * (.006 * side * np.where(s.k[s.rb] > .02, 1, -1))[:, None])
    def all(s): return [*s.objs, s.rim]
    def top(s, i, fn=None, k=None): c = s.c[i]; p, n = _norm(fn or s.fn, np.array([c[0]]), np.array([c[1]])); return V(p[0]) + V(n[0]) * s.r * .80 * (s.k[i] if k is None else k)
    def near(s, fn, x, y): U, Vv = np.array(s.c).T; p, _ = _norm(fn, U, Vv); return int(np.argmin((p[:, 0] - x) ** 2 + (p[:, 1] - y) ** 2 + 9 * (p[:, 2] < .5)))
class Air:
    """the new kind: flat cushions joined in columns by channels. k[i] = how full cushion i is (0 empty, 1 normal, 1.6 swollen)"""
    def __init__(s, name, w, h, pitch, r):
        nx, ny = int(w / pitch), int(h / pitch); s.nx, s.ny, s.w, s.h, s.r = nx, ny, w, h, r; mu, mv = (w - (nx - 1) * pitch) / 2, (h - (ny - 1) * pitch) / 2; s.c = [((mu + i * pitch) / w, (mv + j * pitch) / h) for j in range(ny) for i in range(nx)]; s.k = np.ones(nx * ny)
        gx, gy = nx * 14, ny * 14; U, Vv = np.meshgrid(np.linspace(0, 1, gx + 1), np.linspace(0, 1, gy + 1)); s.U, s.V = U.ravel(), Vv.ravel(); s.wt = []
        for cu, cv in s.c:
            a, b = (s.U - cu) * w, (s.V - cv) * h; q = (np.abs(a / r) ** 2.6 + np.abs(b / r) ** 2.6); s.wt.append(np.maximum(0, 1 - q) ** .55)
        s.wt = np.array(s.wt); s.ch = np.zeros_like(s.U)
        for i in range(nx): a = (s.U - s.c[i][0]) * w / (r * .30); s.ch = np.maximum(s.ch, np.where((s.V > s.c[0][1]) & (s.V < s.c[-1][1]), np.maximum(0, 1 - a * a) ** .5, 0))
        Fc = [(j * (gx + 1) + i, j * (gx + 1) + i + 1, (j + 1) * (gx + 1) + i + 1, (j + 1) * (gx + 1) + i) for j in range(gy) for i in range(gx)]; me = bpy.data.meshes.new(name); me.from_pydata([(0, 0, 0)] * len(s.U), [], Fc); me.materials.append(NFILM); me.materials.append(NFLAT); me.shade_smooth(); s.o = bpy.data.objects.new(name, me); T.link(s.o, "noline")
        tot = np.maximum(s.wt.max(0), s.ch)
        for p in me.polygons: p.material_index = 0 if max(tot[i] for i in p.vertices) > .02 else 1
        # drawn rim: the outline of cushion + channels, and a gleam on every cushion
        U, Vv, Fr, n = [], [], [], 32
        for k, (cu, cv) in enumerate(s.c):
            b = len(U); j = k // nx; se = lambda t: math.copysign(abs(t) ** .77, t)
            for q in (.99, 1.09):
                for m in range(n): t = math.tau * m / n; U.append(cu + r * q * se(math.cos(t)) / w); Vv.append(cv + r * q * se(math.sin(t)) / h)
            for m in range(n):
                a = math.tau * (m + .5) / n
                if abs(math.cos(a)) < .28 and ((math.sin(a) > 0 and j < ny - 1) or (math.sin(a) < 0 and j > 0)): continue
                Fr.append((b + m, b + (m + 1) % n, b + n + (m + 1) % n, b + n + m))
            if j < ny - 1:
                for q in (-1, 1): b = len(U); x0, x1 = cu + q * r * .30 / w, cu + q * r * .39 / w; y0, y1 = cv + r * .96 / h, cv + (pitch - r * .96) / h; U += [x0, x1, x1, x0]; Vv += [y0, y0, y1, y1]; Fr.append((b, b + 1, b + 2, b + 3))
        me = bpy.data.meshes.new(name + "_rm"); me.from_pydata([(0, 0, 0)] * len(U), [], Fr); me.materials.append(RIMN); s.rim = bpy.data.objects.new(name + "_rm", me); T.link(s.rim, "noline"); s.rim.visible_shadow = False; s.ru, s.rv = np.array(U), np.array(Vv); U, Vv, B, Fg = [], [], [], []
        for k, (cu, cv) in enumerate(s.c):
            b = len(U); Fg.append(tuple(range(b, b + 10)))
            for m in range(10): t = math.tau * m / 10; U.append(cu + r * (-.40 + .24 * math.cos(t)) / w); Vv.append(cv + r * (.46 + .11 * math.sin(t)) / h); B.append(k)
        me = bpy.data.meshes.new(name + "_gl"); me.from_pydata([(0, 0, 0)] * len(U), [], Fg); me.materials.append(GLINT); s.gl = bpy.data.objects.new(name + "_gl", me); T.link(s.gl, "noline"); s.gl.visible_shadow = False; s.gu, s.gv, s.gb = np.array(U), np.array(Vv), np.array(B)
    HT = .46
    def shape(s, fn):
        s.fn = fn; p, n = _norm(fn, s.U, s.V); km = s.k.mean(); d = np.maximum((s.wt * s.k[:, None]).max(0) * s.r * s.HT, s.ch * s.r * .16 * km); _setco(s.o, p + n * d[:, None]); p, n = _norm(fn, s.ru, s.rv); _setco(s.rim, p + n * .010); p, n = _norm(fn, s.gu, s.gv); _setco(s.gl, p + n * (s.r * s.HT * .78 * s.k[s.gb] + .005)[:, None])
    def all(s): return [s.o, s.rim, s.gl]
    def idx(s, i, j): return j * s.nx + i
    def top(s, i, fn=None): c = s.c[i]; p, n = _norm(fn or s.fn, np.array([c[0]]), np.array([c[1]])); return V(p[0]) + V(n[0]) * s.r * s.HT * s.k[i]

# ================================================================ the room
YB = 1.80
f_ = T.box("floor", (9, 8, .1), (0, YB - 4, -.05), FLOOR); T.uv_box(f_, 1.8); f_.visible_shadow = False
w_ = T.box("bwall", (9, .15, 5), (0, YB + .075, 2.5), WALL); T.uv_box(w_, 1.25); T.box("wsk", (9, .06, .18), (0, YB - .03, .09), WHT)
RUG = _em("rug"); [put(RUG, (_cyl(f"rug{i}", r, .012 + .004 * i, (0, 0, .006 + .002 * i), sf(f"rug{i}", c)), .006 if i == 0 else 0)) for i, (r, c) in enumerate(((1.62, "#e8344f"), (1.46, "#fff0d2"), (1.32, "#12a79c"), (.98, "#fff0d2"), (.86, "#ff7a3c")))]; RUG.location = (.15, -.45, 0); RUG.scale = (1.0, .82, 1); fuse(RUG)
def card(name, sx, sy, sz, loc, yaw=0, mat=None, tape=True, opened=False):
    """small parcel, root on the floor"""
    e = _em(name); e.location = loc; e.rotation_euler = (0, 0, DEG(yaw)); m = mat or CARD; put(e, (box(name + "_b", sx, sy, sz, (0, 0, sz / 2), m, .012), .008))
    if opened:
        put(e, (box(name + "_in", sx * .90, sy * .90, .01, (0, 0, sz), DRK), 0))
        for s in (-1, 1): q = box(f"{name}_f{s}", sx * .46, sy, .014, (0, 0, 0), CARD2); q.location = (s * (sx / 2 + sx * .23 * math.cos(.5)), 0, sz - sx * .23 * math.sin(.5) + .01); q.rotation_euler = (0, s * .5, 0); put(e, (q, .006))
    elif tape: put(e, (box(name + "_t", sx * 1.012, sy * .16, .006, (0, 0, sz + .001), TAPE), 0), (box(name + "_t2", sx * .0 + .006, sy * .16, sz * .34, (sx / 2 + .001, 0, sz * .83), TAPE), 0), (box(name + "_t3", .006, sy * .16, sz * .34, (-sx / 2 - .001, 0, sz * .83), TAPE), 0))
    put(e, (box(name + "_lb", sx * .34, .006, sz * .34, (sx * .20, -sy / 2 - .002, sz * .42), sWHT), .003), *[(box(f"{name}_ln{i}", sx * .24, .004, .010, (sx * .20, -sy / 2 - .006, sz * (.50 - .09 * i)), INKM), 0) for i in range(3)]); fuse(e); return e
card("pa", .46, .42, .40, (-1.02, .10, 0), 8); card("pb", .36, .34, .28, (-1.00, .10, .41), -14, sf("cardb", "#c98a4c")); card("pc", .30, .28, .20, (-1.02, .12, .70), 20, sf("cardc", "#ff8fb0"))
card("pd", .44, .40, .34, (1.10, -.22, 0), -10, None, True, True); card("pe", .34, .30, .24, (1.62, -.05, 0), 18, sf("carde", "#7cc6ff")); card("pf", .50, .42, .44, (2.55, .45, 0), -12); card("pg", .32, .30, .24, (2.52, .45, .45), 15, sf("cardg", "#ffd23f")); card("ph", .30, .26, .22, (-1.30, -.55, 0), 30, sf("carde", "#7cc6ff"))
# bits of packing foam on the floor
_r = random.Random(5)
for i in range(16): x, y = _r.uniform(-1.4, 2.0), _r.uniform(-1.4, .2); o = T.ell(f"pn{i}", (.035, .018, .018), (x, y, .036), sWHT, c="noline", seg=12, rings=8) if (abs(x) > .75 or y > .1) else None; (setattr(o, "rotation_euler", (0, 0, _r.uniform(0, 3))), _hull(o, .005, taper=0.0)) if o else None
NUT = []
for i in range(13): o = T.ell(f"pm{i}", (.038, .020, .020), (-.66 + .105 * i + _r.uniform(-.03, .03), _r.uniform(-.70, -.46), .038), (sWHT, sWHT, sYEL)[i % 3], c="noline", seg=12, rings=8); o.rotation_euler = (0, 0, _r.uniform(0, 3)); _hull(o, .005, taper=0.0); NUT += [o, *o.children]
# sofa along the back wall
SO = _em("sofa"); SO.location = (-.46, 1.36, 0); put(SO, (box("so_b", 2.0, .62, .22, (0, -.04, .22), SOFA, .05), .010), (box("so_bk", 2.0, .22, .86, (0, .26, .56), SOFA, .09), .010))
for s in (-1, 1): put(SO, (box(f"so_a{s}", .20, .74, .52, (s * 1.02, -.04, .42), SOFA, .08), .010))
for i, x in enumerate((-.46, .46)): put(SO, (box(f"so_c{i}", .90, .54, .15, (x, -.09, .40), SOFA2, .05), .008), (box(f"so_k{i}", .90, .16, .42, (x, .12, .68), SOFA2, .07), .008))
for i, (x, m, r) in enumerate(((-.76, sYEL, .3), (.74, sTEAL, -.3))): q = box(f"so_p{i}", .34, .12, .34, (x, -.06, .66), m, .055); q.rotation_euler = (-.25, r, 0); put(SO, (q, .008))
fuse(SO)
def picture(name, x, z, w, h, cols):
    q = T.box(name + "_f", (w + .08, .04, h + .08), (x, YB - .02, z), WHT); o = T.box(name + "_p", (w, .02, h), (x, YB - .045, z), tx("bwt_" + name, (256, int(256 * h / w)), _art(cols))); uvplane(o)
WX, WZ = -.98, 1.98                 # window
o = T.box("win", (.86, .02, 1.06), (WX, YB - .012, WZ), emit_tex("bwt_skym", tex("bwt_sky", (512, 640), _sky)), c="noline"); uvplane(o)
for n_, sz, lo in (("wt", (1.02, .08, .09), (0, .56)), ("wb", (1.12, .14, .08), (0, -.57)), ("wl", (.08, .08, 1.12), (-.46, 0)), ("wr", (.08, .08, 1.12), (.46, 0)), ("wm", (.045, .06, 1.06), (0, 0)), ("wh", (.86, .06, .045), (0, .10))): T.box("win_" + n_, sz, (WX + lo[0], YB - .05, WZ + lo[1]), WHT)
picture("pca", .22, 2.05, .46, .58, ("#8fe0ff", "#ffe066", "#ff6a5a", "#7a4fd0"))
PD = _em("pend"); PD.location = (.26, .75, 2.62); put(PD, (lathe("pd_s", [(.04, .24), (.12, .23), (.26, .10), (.31, -.06), (.27, -.06), (.23, .08), (.04, .19)], sTEAL, "noline", 40, smooth=True), .009), (T.ell("pd_b", (.11,) * 3, (0, 0, -.02), GLOW, c="noline", seg=24, rings=14), 0), (rod("pd_c", V((0, 0, .22)), V((0, 0, 2.4)), .008, INKM, c="noline"), 0)); [setattr(o, "visible_shadow", False) for o in tree_(PD)]
def plant(name, x, y, k=1.0, seed=2, pot=sRED, z=0):
    e = _em(name); e.location = (x, y, z); e.scale = (k,) * 3; rnd = random.Random(seed); put(e, (lathe(name + "_p", [(0, .30), (.16, .30), (.18, .32), (.19, .26), (.14, 0), (0, 0)], pot, "noline", 32), .008))
    for i in range(11): a = i * 2.4; L = .62 - .025 * i; t = _em(f"{name}_e{i}"); t.parent = e; t.location = (0, 0, .28); t.rotation_euler = (0, .25 + .07 * i, a); put(t, (T.ell(f"{name}_l{i}", (.075, .014, L / 2), (0, 0, L / 2), sGRN, c="noline", seg=16, rings=12), .007))
    fuse(e)
plant("pl1", -1.72, 1.35, 1.25); 
# the cat's sideboard below the bubble wallpaper
SBH, CX, CY = .62, 1.88, 1.44
SB = _em("sb"); SB.location = (1.90, 1.52, 0); put(SB, (box("sb_b", 1.46, .50, .42, (0, 0, .36), sTEAL, .015), .010), (box("sb_t", 1.54, .54, .05, (0, 0, SBH - .025), sWOOD, .012), .008))
for i in range(3): put(SB, (box(f"sb_d{i}", .43, .02, .32, (-.47 + .47 * i, -.258, .36), sf("sbd", "#19c9ba"), .01), .005), (T.ell(f"sb_k{i}", (.024,) * 3, (-.47 + .47 * i, -.285, .40), sYEL, c="noline", seg=14, rings=10), .004))
for x in (-.62, .62): put(SB, (rod(f"sb_l{x}", V((x, -.16, .16)), V((x * 1.06, -.19, 0)), .024, sWOOD, c="noline"), .005))
fuse(SB); plant("pl2", 1.36, 1.50, .62, 7, sORG, SBH)
VA = _em("va"); VA.location = (2.40, 1.48, SBH); put(VA, (lathe("va_b", [(0, .30), (.05, .30), (.04, .24), (.11, .14), (.10, .04), (.06, 0), (0, 0)], sf("pur", "#a05ae0", gloss=.4), "noline", 32, smooth=True), .008))
for i in range(4): a = -.5 + .33 * i; p = V((math.sin(a) * .28, -.03 * (i % 2), .32 + math.cos(a) * (.18 + .05 * (i % 2)))); put(VA, (rod(f"va_s{i}", V((0, 0, .26)), p, .007, sGRN, c="noline"), 0), (T.ell(f"va_f{i}", (.065, .035, .065), p, (sRED, sWHT)[i % 2], c="noline", seg=16, rings=10), .006), (T.ell(f"va_c{i}", (.024, .02, .024), p - V((0, .03, 0)), sYEL, c="noline", seg=12, rings=8), 0))
fuse(VA)

# ================================================================ the bubble wallpaper: three crooked strips
SW, SH = .84, 2.30                  # one strip
class Tape:
    """a piece of sticky tape that lies on a sheet: corners in the sheet's (u, v)"""
    def __init__(s, name, u, v, w, h, a):
        g = np.meshgrid(np.linspace(-.5, .5, 7), np.linspace(-.5, .5, 4)); x, z = g[0].ravel() * w, g[1].ravel() * h; ca, sa = math.cos(a), math.sin(a); s.u, s.v = u + (x * ca - z * sa) / SW, v + (x * sa + z * ca) / SH
        bm = bmesh.new(); vs = [bm.verts.new((i, 0, 0)) for i in range(28)]; [bm.faces.new((vs[j * 7 + i], vs[j * 7 + i + 1], vs[j * 7 + i + 8], vs[j * 7 + i + 7])) for j in range(3) for i in range(6)]; s.o = T.mesh_obj(name, bm, STICKY, "noline")
    def shape(s, fn, h=.060, side=1): p, n = _norm(fn, s.u, s.v); _setco(s.o, p + n * h * side)
def strip(cx, cz, roll, bul):
    c, s = math.cos(roll), math.sin(roll)
    def fn(u, v):
        a, b = (u - .5) * SW, (v - .5) * SH; d = .030 + .018 * np.sin(a * 7 + b * 3) ** 2
        for bx, bz, rx, rz, h, p in bul: d = d + h * np.exp(-(np.abs((a - bx) / rx) ** p + np.abs((b - bz) / rz) ** p))
        return cx + a * c - b * s, YB - .012 - d, cz + a * s + b * c
    return fn
FA = strip(1.06, 1.96, .035, ((.02, -.02, .22, .27, .12, 8), (-.1, -.75, .2, .25, .05, 2)))      # somebody papered over a picture frame
FC = strip(2.92, 1.92, -.075, ((-.12, .35, .24, .30, .10, 2), (.1, -.45, .3, .2, .06, 2)))
FBf = strip(1.98, 1.98, .055, ((.05, -.10, .28, .34, .045, 2),))
PHI, RC = .10, .125; NX, NZ = math.sin(PHI), math.cos(PHI); STOP = (1.98, 1.98)
def peel(f):
    """strip B: the part beyond a slanted fold line rolls off the wall and hangs down in front of it, over the cat"""
    c0, c1 = 1.10, -.29             # distance of the fold line from the middle of the strip, along its normal
    u = ss((f - A_PEEL + 9) / 8) * .10 + .90 * max(0, min(1, (f - A_PEEL) / (A_FLOP - A_PEEL))) ** 1.7; c = lerp(c0, c1, u); th = math.pi * (.42 * ss((f - A_PEEL + 9) / 8) + .56 * ss((f - A_PEEL - 1) / (A_FLOP - A_PEEL)))
    t = f - A_FLOP; th -= .22 * math.exp(-t / 5) * math.sin(t * .75) if t > 0 else 0; cov = ss((f - A_FLOP + 4) / 5); wig = (.03 * math.sin(f * .9) * cov if t > 2 else 0) + .05 * bump(f, A_CLAW, 4)
    def fn(u, v):
        x, y, z = FBf(u, v); x = np.asarray(x, float); z = np.asarray(z, float); s = (x - STOP[0]) * NX + (z - STOP[1]) * NZ - c; a = np.clip(s / RC, 0, th); rest = np.maximum(0, s - RC * th); m = np.where(s > 0, RC * np.sin(a) + rest * math.cos(th) - s, 0); out = np.where(s > 0, RC * (1 - np.cos(a)) + rest * math.sin(th), 0)
        X, Y, Z = x + NX * m, y - out, z + NZ * m; w = np.where(s > RC * 1.2, 1, 0) * cov
        g = np.exp(-(np.abs((X - CX - wig) / .25) ** 4 + np.abs((Z - 1.02 - wig * .5) / .30) ** 4)); g2 = np.exp(-(np.abs((X - CX) / .30) ** 4 + np.abs((Z - .74) / .30) ** 4)); Y = Y - w * np.maximum(g * .20, g2 * .24)
        return X, np.minimum(Y, YB - .02), Z
    def beyond(u, v): x, y, z = FBf(u, v); return ((x - STOP[0]) * NX + (z - STOP[1]) * NZ - c) / RC
    return fn, beyond, u
SA, SC = Hero("sa", SW, SH, .165, .070, seg=16, rings=4), Hero("sc", SW, SH, .165, .070, seg=16, rings=4); SA.shape(FA); SC.shape(FC); SBf = Hero("sbf", SW, SH, .165, .070, seg=16, rings=4); SBb = Hero("sbb", SW, SH, .165, .070, seg=16, rings=4, off=.005)
TPS = [Tape("tp0", .12, 1.0, .24, .085, .5), Tape("tp1", .90, .99, .24, .085, -.6), Tape("tp2", .10, .02, .22, .08, -.4), Tape("tp3", .1, .985, .24, .085, .7), Tape("tp4", .88, 1.0, .24, .085, -.4), Tape("tp5", .9, .03, .22, .08, .5)]
for t, fn in zip(TPS, (FA, FA, FA, FC, FC, FC)): t.shape(fn)
TB = [Tape("tb0", .12, .985, .24, .085, .5), Tape("tb1", .90, .985, .24, .085, -.5)]
def wall(f):
    ff = f if f < 200 else -50; fn, bey, _ = peel(ff); SBf.k[:] = 1; U, Vv = np.array(SBb.c).T; SBb.k = np.clip(np.nan_to_num(bey(U, Vv)) - 1.5, 0, 1); SBb.k[SBb.k < .03] = -.2
    if A_CLAW - 1 <= ff: i = int(np.argmin((_norm(fn, U, Vv)[0][:, 0] - CX - .02) ** 2 + (_norm(fn, U, Vv)[0][:, 2] - .98) ** 2 + 9 * (bey(U, Vv) < 2))); SBb.k[i] = 1 - .85 * ss((ff - A_CLAW + 1) / 2); wall.claw = V(_norm(fn, U, Vv)[0][i]) - V((0, .07, 0))
    SBf.shape(fn); SBb.shape(fn, -1); show(SBb.all(), ff > A_PEEL - 9); [t.shape(fn, .060) for t in TB]
wall.claw = V((CX, 1.1, 1))

# ================================================================ the big parcel
BW, BD, BH, BYC = 1.16, .56, .56, -.06; BF, BB = BYC - BD / 2, BYC + BD / 2
BX = _em("bigbox"); tw = .018
put(BX, (box("bx_f", BW, tw, BH, (0, BF, BH / 2), CARD), .008), (box("bx_b", BW, tw, BH, (0, BB, BH / 2), CARD), .008), (box("bx_l", tw, BD, BH, (-BW / 2, BYC, BH / 2), CARD), .008), (box("bx_r", tw, BD, BH, (BW / 2, BYC, BH / 2), CARD), .008), (box("bx_o", BW - .03, BD - .03, .02, (0, BYC, .05), DRK), 0), (box("bx_i", BW - .04, .004, BH - .02, (0, BB - .014, BH / 2), CARDI), 0), (box("bx_tp", .12, .006, .16, (0, BF - .012, BH - .08), TAPE), 0),
    (box("bx_lb", .30, .006, .20, (.32, BF - .012, .22), sWHT), .003), *[(box(f"bx_ln{i}", .20, .004, .014, (.32, BF - .017, .27 - .045 * i), INKM), 0) for i in range(3)])
for i in range(2): put(BX, (rod(f"bx_as{i}", V((-.42 + .13 * i, BF - .014, .16)), V((-.42 + .13 * i, BF - .014, .34)), .012, sRED, c="noline"), 0), *[(rod(f"bx_ah{i}{q}", V((-.42 + .13 * i, BF - .014, .35)), V((-.42 + .13 * i + q * .045, BF - .014, .29)), .012, sRED, c="noline"), 0) for q in (-1, 1)])
fuse(BX); FL = {}
for n_, p, sx, sy, off in (("l", (-BW / 2, BYC, BH), BW / 2 - .01, BD, 1), ("r", (BW / 2, BYC, BH), BW / 2 - .01, BD, -1), ("f", (0, BF, BH - .002), BW - .03, BD / 2, 0), ("b", (0, BB, BH - .002), BW - .03, BD / 2, 0)):
    e = _em("fl_" + n_); e.location = p; FL[n_] = e; put(e, (box(f"fl_{n_}b", sx, sy, .014, ((off * sx / 2) if off else 0, 0 if off else (BD / 4 if n_ == "f" else -BD / 4), 0), CARD2 if off else CARD), .007)); [put(e, (box("fl_lt", .06, .14, .004, (sx - .03, .0, .010), TAPE), 0)) if n_ == "l" else None]
def flaps(o, front=1.0):
    """o 0 closed .. 1 wide open; the front flap folds down along the ramp of the sheet"""
    FL["l"].rotation_euler = (0, -DEG(208) * o, 0); FL["r"].rotation_euler = (0, DEG(208) * o, 0); FL["f"].rotation_euler = (DEG(232) * o * front, 0, 0); FL["b"].rotation_euler = (-DEG(262) * o, 0, 0)
FL["l"].location.z += .010; FL["r"].location.z += .010

# ================================================================ how the sheet lies: a path (y, z) that it slides along, front end first
def path(pts, n=500, sm=22):
    P_ = np.array(pts, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P_, axis=0).T))]; t = np.linspace(0, d[-1], n); y, z = np.interp(t, d, P_[:, 0]), np.interp(t, d, P_[:, 1]); k = np.exp(-np.linspace(-2, 2, sm * 2 + 1) ** 2); k /= k.sum(); f_ = lambda a: np.convolve(np.r_[2 * a[0] - a[sm:0:-1], a, 2 * a[-1] - a[-2:-sm - 2:-1]], k, "valid"); y, z = f_(y), f_(z); s = np.r_[0, np.cumsum(np.hypot(np.diff(y), np.diff(z)))]; return y, z, s
HW, HH = 1.34, 1.98
RAMP = path([(-1.42, .035), (-1.05, .07), (-.78, .26), (-.40, .60), (-.20, .705), (.02, .70), (.13, .60), (.16, .36), (.0, .16), (-.2, .14)]); HUGP = path([(-1.42, .035), (-1.05, .07), (-.78, .26), (-.42, .60), (-.24, .67), (-.02, .66), (.17, .72), (.235, .90), (.24, 1.02), (.25, 1.12)])
def lay(pth, s0=0.0, sway=0.0, wmin=1.05):
    """sheet function: s0 = how far its front end is from the front end of the path"""
    y, z, S = pth
    def fn(u, v):
        s = np.asarray(v * HH + s0, float); a = np.asarray(u - .5, float); Y, Z = np.interp(s, S, y), np.interp(s, S, z); ex = np.maximum(0, s - S[-1]); fr = np.clip((-.30 - Y) / .35, 0, 1); hi = np.clip((Z - .74) / .2, 0, 1); w = wmin + (HW - wmin) * np.maximum(fr, hi)
        Z = Z - ex + (.020 * np.sin(a * 9 + Y * 4) - .05 * (2 * a) ** 2) * np.maximum(1 - fr, .35) * (1 - hi) + .012 * np.sin(a * 14 + s * 5) * fr; return a * w + sway * hi, Y - .06 * hi * (2 * a) ** 2 + .015 * np.sin(a * 12) * hi, np.maximum(Z, .03)
    return fn
def mix(a, b, k):
    if k <= 0: return a
    if k >= 1: return b
    def fn(u, v): p, q = (np.stack([np.broadcast_to(x, np.shape(u)) for x in g(u, v)], 1) for g in (a, b)); return p * (1 - k) + q * k
    return fn
DRAPE = lay(RAMP); HS = Hero("hs", HW, HH, .192, .084, seg=28, rings=6); HS.shape(DRAPE); NS = Air("ns", HW, HH, .222, .096); NS.shape(DRAPE)
FS = Air("fs", 1.56, 1.40, .222, .096); FCY = -1.02
def floor_(u, v): return (u - .5) * 1.56, FCY + (v - .5) * 1.40, .030 + 0 * u
FS.shape(floor_)
SPOT = [(-.19, -.34), (.19, -.34), (-.10, -.20), (.29, -.18), (.0, -.34), (.10, -.20), (-.29, -.18)]; HB = [HS.near(DRAPE, *p) for p in SPOT]      # bubbles the kid pops
ADB = {"md": [HS.near(DRAPE, -.47, -.12), HS.near(DRAPE, -.38, -.32)], "dd": [HS.near(DRAPE, .47, -.12), HS.near(DRAPE, .38, -.32)]}

# ================================================================ pop bursts, steam, gift, rolling pin, cat
BURST = []
for i in range(7):
    e = _em(f"bu{i}"); bm = bmesh.new(); bm.faces.new([bm.verts.new(((1 if q % 2 == 0 else .52) * math.sin(q * math.pi / 9), 0, (1 if q % 2 == 0 else .52) * math.cos(q * math.pi / 9))) for q in range(18)]); a = T.mesh_obj(f"bu{i}_a", bm, T.flat("bu_y", "#ffd52e", 1.0), "noline"); q = T.mesh_obj(f"bu{i}_b", a.data.copy(), T.flat("bu_w", "#ffffff", 1.0), "noline") if False else a.copy(); q.data = a.data.copy(); q.data.materials.clear(); q.data.materials.append(T.flat("bu_w", "#ffffff", 1.0)); T.link(q, "noline"); k = a.copy(); k.data = a.data.copy(); k.data.materials.clear(); k.data.materials.append(INKM); T.link(k, "noline")
    for o, s, y in ((k, 1.17, .012), (a, 1.0, 0), (q, .60, -.012)): o.parent = e; o.scale = (s,) * 3; o.location = (0, y, 0); o.visible_shadow = False
    for m in range(8): a = math.tau * (m + .5) / 8; q = rod(f"bu{i}_r{m}", V((math.sin(a) * 1.35, 0, math.cos(a) * 1.35)), V((math.sin(a) * 1.85, 0, math.cos(a) * 1.85)), .070, INKM, c="noline"); q.parent = e; q.visible_shadow = False
    BURST.append(e)
def bursts(L, f):
    """L = (frame, point, size)"""
    L = [q for q in L if 0 <= f - q[0] < 6]; R = cam.matrix_world.to_quaternion() @ Euler((-math.pi / 2, 0, 0)).to_quaternion(); toC = cam.matrix_world.translation
    for i, e in enumerate(BURST):
        on = i < len(L); show(tree_(e), on)
        if on: f0, p, s = L[i]; t = f - f0; k = s * (.55, 1.0, 1.15, 1.08, .80, .40)[t]; e.location = p + (toC - p).normalized() * .10; e.rotation_mode = "QUATERNION"; e.rotation_quaternion = R @ Euler((0, i * .7 + .05 * t, 0)).to_quaternion(); e.scale = (k,) * 3
STEAM = [puffs(5) for _ in range(6)] if False else None
_pf = puffs(18)
def steam(f, heads):
    """little clouds shooting out of both ears; heads = (centre, half width)"""
    for i, o in enumerate(_pf):
        h, w = heads[i // 6 % len(heads)] if heads else (V((0, 0, 0)), 0); s = 1 if i % 2 else -1; T_ = 13; t = f - B_FURY - (i % 6) * 2.2; on = bool(heads) and t >= 0; o.hide_render = not on; [setattr(c, "hide_render", not on) for c in o.children]
        if on: u = (t % T_) / T_; o.location = h + V((s * (w + .02 + .17 * eo(u, 2)), -.02, .05 + .16 * u * u)); k = .115 * min(1, .35 + u * 3) * (1 - u) ** .6; o.scale = (k,) * 3; o.rotation_euler = (0, s * u, 0)
GIFT = _em("gift"); t = torus("gi_r", .085, .020, (0, 0, 0), (math.pi / 2, 0, 0), GOLD, c="noline", seg=40, rs=12); DIA = sf("dia", "#ff4fa3", shade=(.72, .50, .80), gloss=.8); put(GIFT, (t, .006), (lathe("gi_c", [(0, .055), (.050, .055), (.034, 0), (0, 0)], GOLD, "noline", 16), .004), (lathe("gi_d", [(0, .165), (.058, .165), (.098, .115), (0, 0)], DIA, "noline", 8), .006), (lathe("gi_t", [(0, .1665), (.045, .1665), (.0, .160)], sWHT, "noline", 8), 0)); GIFT.children[1].location.z = .080
for o in GIFT.children[2:]: o.location.z = .112
fuse(GIFT); GLT = [star(f"glt{i}", "#fffbe0") for i in range(3)]; [_hull(o, .12, taper=0.0) for o in GLT]
for o in GLT: o.visible_shadow = False
PIN = _em("pin"); q = _cyl("pin_b", .062, .42, (0, 0, 0), sWOOD, (0, math.pi / 2, 0)); put(PIN, (q, .008), *[(rod(f"pin_h{s}", V((s * .20, 0, 0)), V((s * .33, 0, 0)), .024, sRED, c="noline"), .006) for s in (-1, 1)], *[(T.ell(f"pin_k{s}", (.034,) * 3, (s * .34, 0, 0), sRED, c="noline", seg=14, rings=10), .006) for s in (-1, 1)], *[(box(f"pin_g{i}", .36, .004, .010, (0, .062 * math.cos(i * 2.1), .062 * math.sin(i * 2.1)), CARDI), 0) for i in range(3)]); fuse(PIN)
CAT = _em("cat"); mC = sf("cat", "#5a5470", shade=(.62, .58, .80)); put(CAT, (lathe("ca_b", [(0, .33), (.06, .32), (.10, .25), (.135, .13), (.14, .05), (.10, 0), (0, 0)], mC, "noline", 32, smooth=True), .008), (T.ell("ca_w", (.065, .03, .085), (0, -.105, .19), sWHT, c="noline", seg=20, rings=12), 0)); CATH = _em("cath"); CATH.parent = CAT; CATH.location = (0, -.03, .40)
put(CATH, (T.ell("ca_h", (.125, .105, .105), (0, 0, 0), mC, c="noline", seg=28, rings=18), .008), (T.ell("ca_n", (.016, .012, .011), (0, -.108, -.018), sRED, c="noline", seg=12, rings=8), 0), (T.ell("ca_mz", (.045, .03, .03), (0, -.085, -.038), sWHT, c="noline", seg=16, rings=10), 0)); PUP = []
for s in (-1, 1):
    put(CATH, (lathe(f"ca_e{s}", [(0, .10), (.045, 0), (0, 0)], mC, "noline", 14), .007), (T.ell(f"ca_y{s}", (.038, .014, .042), (s * .052, -.092, .022), sYEL, c="noline", seg=18, rings=12), .004), (T.ell(f"ca_p{s}", (.013, .008, .032), (s * .052, -.107, .022), INKM, c="noline", seg=12, rings=8), 0)); q = bpy.data.objects[f"ca_e{s}"]; q.location = (s * .070, 0, .070); q.rotation_euler = (0, s * .35, 0); PUP.append(bpy.data.objects[f"ca_p{s}"])
    put(CAT, (T.ell(f"ca_f{s}", (.035, .055, .028), (s * .055, -.135, .022), sWHT, c="noline", seg=14, rings=10), .006))
TAIL = _em("tail"); TAIL.parent = CAT; pts = [V((.10, .02, .03)), V((.19, -.02, .03)), V((.28, -.05, .05)), V((.345, -.05, .12)), V((.35, -.05, .21)), V((.31, -.05, .27))]
for i, (a, b) in enumerate(zip(pts, pts[1:])): put(TAIL, (rod(f"ca_t{i}", a, b, .024, mC, c="noline"), .006), (T.ell(f"ca_tj{i}", (.024,) * 3, b, mC, c="noline", seg=12, rings=8), .006))

# ================================================================ cast
KD = Small(kid().ch, 9, .86); MD = buyer("md", "#ee4488", "#9a4a24", 12); DD = buyer("dd", "#2f86e8", "#3a2a30", 4); tie_ = None
CHK = []
for s_ in (-1, 1): q = T.ell(f"chk{s_}", (.088, .070, .080), (0, 0, 0), soft("bwt_cheek", "#ffaaa4", shade=(.86, .66, .76), lo=0., hi=1.3, gloss=.35), c="noline", seg=28, rings=18); _hull(q, .011, taper=0.0); q.parent = KD.ch.head; q.location = (s_ * .150, -.150, -.085); CHK.append(q)
def cheeks(f):
    on = KD.ch.cur_face.startswith("bw_puff")
    for i, q in enumerate(CHK): show([q, *q.children], on); q.scale = (1 + .05 * math.sin(f * .8),) * 3
FING = {s: (T.mesh_obj("fing" + s, (lambda b: (bmesh.ops.create_cone(b, cap_ends=True, segments=12, radius1=1, radius2=1, depth=1), b)[1])(bmesh.new()), INKM, "noline"), T.ell("fingt" + s, (.0155,) * 3, (0, 0, 0), INKM, c="noline", seg=12, rings=8)) for s in "LR"}
def finger(s, a, tip=None):
    st, b = FING[s]; on = tip is not None; st.hide_render = b.hide_render = not on
    if on: T.stick(st, a.ch.hand_world(s), tip, .0155); b.location = tip
for o in [q for t_ in FING.values() for q in t_] + [KD.ch.seg[k] for k in ("uarmL", "farmL", "uarmR", "farmR")] + [*KD.ch.hand.values(), KD.ch.joint["elbowL"], KD.ch.joint["elbowR"]]: o.visible_shadow = False      # thin arm shadows only smear the bubbles
FL_ = .075                          # finger length
KY = .37; KZ = .05
def flat(a, f0, i, f): HS.popped(i, ss((f - f0 + 1.2) / 2)) if f > f0 - 1.2 else None

def aim(f, evs, side, home, get, up=.13):
    """fingertip of one hand: hovers over the next bubble, stabs it, comes up again. evs = [(frame, side, index)]"""
    E = [q for q in evs if q[1] == side]; ks = []
    if E and E[0][0] > 6: ks.append((E[0][0] - 9, home))
    for (f0, _, i) in E: b = get(i); ks += [(f0 - 4, b + V((0, 0, .065))), (f0 - 1.2, b + V((0, 0, .012))), (f0 + 1, b - V((0, 0, .050))), (f0 + 2.5, b - V((0, 0, .050))), (f0 + 6, b + V((0, 0, up)))]
    K = []
    for q in ks:
        if K and q[0] <= K[-1][0]: K = K[:-1]
        if not K or q[0] > K[-1][0]: K.append(q)
    return key(f, K) if K else home
def tip2hand(t, a, s): d = (W3(a, ((.22 if s == "L" else -.22), -.02, .80)) - t); d.z = max(d.z, .12); return t + d.normalized() * FL_

def table_kid(f, evs, get, ex, idle, yaw=0, nod=.24, look=0, hy=0.0, y=KY, hop=0.0, lean=.30, tilt=0.0, fing=True, end=None):
    C.ARM_L = .38; KD.at(0, y, yaw, KZ + hop); w = {}
    for s in "LR": w[s] = aim(f, evs, s, idle[s], get); w[s] = w[s].lerp(end[s], ss((f - B_CALM + 1) / 6)) if end else w[s]
    h = {s: tip2hand(w[s], KD, s) if fing else w[s] for s in "LR"}; KD.pose(f, ex, armL=h["L"], armR=h["R"], look=look, head_nod=nod, head_yaw=hy, lean=lean, head_tilt=tilt, poles={"L": V((.8, .2, .25)), "R": V((-.8, .2, .25))}); reach(f, KD, ("L", h["L"]), ("R", h["R"])); C.ARM_L = .20
    for s in "LR": finger(s, KD, w[s] if fing else None)
def away(*a): [q.hide() for q in a]

# ================================================================ part A
WK = Walk([(0, KY), (.50, .52), (1.14, .60)], A_GO, A_STOP, .30)
def part_a(f):
    show(HS.all(), True); show(NS.all() + FS.all(), False); show(tree_(GIFT) + tree_(PIN) + [c for o in GLT for c in (o, *o.children)], False); away(MD, DD); steam(f, None); flaps(1); BX.rotation_euler = (0, 0, 0); HS.k[:] = 1
    for f0, s, i in A_POPS: flat(None, f0, HB[i], f)
    HS.shape(DRAPE); fs = lambda i: HS.top(HB[i], DRAPE, 1)
    CAT.location = (CX, CY, SBH); up = ss((f - A_PEEL + 8) / 5); CATH.rotation_euler = (-.42 * up, 0, lerp(-.45, 0, up)); TAIL.rotation_euler = (0, .10 * math.sin(f * .3), .25 * math.sin(f * (.24 if f < A_FLOP else .7))); CAT.rotation_euler = (0, 0, 0); [setattr(p, "scale", (1 + 1.1 * up, 1, 1)) for p in PUP]
    if f < A_GO:
        idle = {"L": V((.42, -.10, .70 + .006 * math.sin(f * .9))), "R": V((-.2, -.02, .82))}; ev = [(a, b, c) for a, b, c in A_POPS]; n = max([0] + [a for a, _, _ in A_POPS if a <= f + 2]); hear = ss((f - A_HEAR + 2) / 4)
        ex = "bw_puff" if f < 3 else "laugh" if f < 8 else "bw_puff" if f < 12 else "grin" if f < 19 else "laugh" if f < A_HEAR - 1 else "shock"; j = sum(bump(f, a + 2, 4) for a, _, _ in A_POPS); sd = sum((1 if s == "L" else -1) * bump(f, a, 7) for a, s, _ in A_POPS)
        table_kid(f, ev, fs, ex, idle, nod=lerp(-.12 + .02 * math.sin(f * .3), -.05, hear), hop=.035 * j, look=1 if hear > .5 else 0, hy=.10 * sd * (1 - hear) + .75 * hear, tilt=.06 * sd * (1 - hear), lean=lerp(.32, .02, hear))
    else:
        finger("L", KD); finger("R", KD); k = KD.k; d = WK.dist(f); p = WK.pos(d); ph = d / (2 * WK.st); m = min(ss((f - A_GO) / 3), 1 - ss((f - A_STOP) / 4)); st = ((.085, 0, 0), (-.085, 0, 0)); lg = [tuple(V(b).lerp(V((a[0], a[1] / k, a[2])), m)) for a, b in zip(walk_feet(ph, WK.st, .085), st)]
        yaw = key(f, ((A_GO, 0.), (A_GO + 5, 72.), (A_STOP - 3, 72.), (A_STOP + 5, 100.))); KD.at(p.x, p.y, yaw, KZ * (1 - ss((f - A_GO) / 6)) + .016); sw = .11 * math.sin(ph * math.tau) * m; sh = ss((f - A_FLOP + 1) / 4); jerk = math.exp(-max(0, f - A_FLOP) / 5) * (f >= A_FLOP)
        a_ = lambda s: V(((s * .175), s * sw, .53)).lerp(V((s * .30, -.10, .92 + .04 * jerk)), ss((f - A_FLOP + 1) / 4) * (1 - ss((f - A_FLOP - 14) / 8))); C.ARM_L = .22
        KD.pose(f, "worried" if f < A_STOP - 2 else "ct_awe" if False else "confused" if f < A_PEEL + 3 else "shock" if f < A_CLAW + 2 else "nervous", armL=tuple(a_(1)), armR=tuple(a_(-1)), legs=lg, bob=.016 * abs(math.sin(ph * math.tau)) * m + .05 * jerk, look=0 if f < A_GO + 5 else -1 if f > A_STOP else 0, head_yaw=key(f, ((A_GO, .75), (A_GO + 5, -.30), (A_STOP, -.40), (A_STOP + 5, -.55), (A_FLOP, -.55), (A_FLOP + 5, -.85))), head_nod=key(f, ((A_STOP, .0), (A_STOP + 4, -.18), (A_PEEL + 4, -.18), (A_FLOP + 1, .06))) - .1 * jerk, lean=.05 * m - .10 * jerk + .05 * sh, head_tilt=.10 * ss((f - A_CLAW - 2) / 5)); C.ARM_L = .20
KICKS += [(A_FLOP, .8), (B_LAND1, .8), (B_LAND2, 1.1), (B_OPEN + 3, .5), (B_FURY, .5)]

# ================================================================ part B, the kind that does not pop
NI, NJ = 2, 5
def slide(cells, f):
    """cells = [(f0, f1, i, j)]: cushion pressed from f0 to f1, its air runs to the neighbours above and below"""
    k = np.ones(len(NS.c))
    for f0, f1, i, j in cells:
        a = ss((f - f0) / 4) * (1 - ss((f - f1) / 6)); k[NS.idx(i, j)] -= .86 * a
        for dj, g in ((-1, .95), (1, .55), (-2, .30)):
            if 0 <= j + dj < NS.ny: k[NS.idx(i, j + dj)] += g * ss((f - f0 - 1 - abs(dj)) / 4) * (1 - ss((f - f1) / 6))
    return k
NC = lambda i, j: NS.top(NS.idx(i, j), DRAPE)
def new_a(f):
    show(HS.all() + FS.all(), False); show(NS.all(), True); away(MD, DD); flaps(1); pinf = B_PIN - 3 <= f; show(tree_(PIN), pinf)
    JH = [min(range(NS.ny), key=lambda j: abs(NC(2, j).y - y)) for y in (-.12, -.33)]; a, b = (2, JH[1]), (3, JH[1])
    if f < B_DIVE + 3:
        cells = [(B_PRESS, B_P2 - 3, *a), (B_P2, B_P3 - 1, *b), (B_P3, B_P4 - 1, *a), (B_P4, B_DIVE + 1, *b)]; NS.k = np.minimum(2.0, slide(cells, f)); NS.shape(DRAPE); T_ = {}
        for s, c, ev in (("R", a, ((B_PRESS, B_P2 - 3), (B_P3, B_P4 - 1))), ("L", b, ((B_P2, B_P3 - 1), (B_P4, B_DIVE + 1)))):
            up = max(ss((f - x0 + 4) / 4) * (1 - ss((f - x1) / 4)) for x0, x1 in ev); t = NC(*c); T_[s] = (t + V((0, 0, .10 if not (s == "R" and f < B_PRESS) else .045))).lerp(t + V((0, 0, .004)), up if f >= B_PRESS - 1 or s == "L" else 0)
        ex = "bw_puff" if f < B_PRESS + 3 else "confused" if f < B_P2 else "ct_x" if False else "skeptical" if f < B_P3 else "pained" if f < B_P4 + 1 else "angry"; dv = ss((f - B_DIVE) / 4)
        C.ARM_L = .39; KD.at(0, KY + .02 * dv, 0, KZ - .42 * dv); h = {s: T_[s] + V((.02 if s == "L" else -.02, -.02, .20)) for s in "LR"}; h = {s: h[s].lerp(W3(KD, ((.2 if s == "L" else -.2), -.05, .9)), dv) for s in "LR"}; KD.pose(f, ex, armL=h["L"], armR=h["R"], head_nod=.04, lean=.30 * (1 - dv), head_tilt=.13 * ss((f - B_PRESS - 5) / 5) * (1 - ss((f - B_P2 + 2) / 4)), head_yaw=.10 * math.sin((f - B_P2) * .4) if f > B_P2 else 0, poles={"L": V((.8, .2, .25)), "R": V((-.8, .2, .25))}); [finger(s, KD, T_[s] if dv < .02 else None) for s in "LR"]
        if dv < .02: reach(f, KD, ("L", h["L"]), ("R", h["R"]))
        return
    [finger(s, KD) for s in "LR"]; up = eo((f - B_DIVE - 4) / 5, 2.5); r = max(0, f - B_ROLL); yy = -.12 + .14 * math.cos(r * .55) if f >= B_ROLL else .02; U, Vv = np.array(NS.c).T; p, _ = _norm(DRAPE, U, Vv); on = ss((f - B_ROLL + 2) / 2); dy = p[:, 1] - yy; q = np.where((p[:, 2] > .52) & (np.abs(p[:, 0]) < .36), 1, 0) * on
    NS.k = 1 - .85 * q * np.exp(-(dy / .09) ** 2) + .55 * q * np.exp(-((np.abs(dy) - .23) / .09) ** 2); NS.shape(DRAPE); i = int(np.argmin(np.abs(p[:, 1] - yy) + 9 * (p[:, 2] < .5))); zt = np.interp(yy, p[p[:, 2] > .5][:, 1][np.argsort(p[p[:, 2] > .5][:, 1])], p[p[:, 2] > .5][:, 2][np.argsort(p[p[:, 2] > .5][:, 1])])
    hi = V((0, .06, .83)); pp = V((0, .30, .60)).lerp(hi, up).lerp(V((0, yy, zt + .072)), on); PIN.location = pp; PIN.rotation_euler = (-(yy) / .062, 0, 0); C.ARM_L = .40; KD.at(0, KY, 0, KZ - .42 * (1 - up)); g = lambda s: pp + V((s * .265, -.012, .030)); KD.pose(f, "smug" if f < B_ROLL else "pained", armL=g(1), armR=g(-1), head_nod=.10 + .16 * on, lean=.06 + .22 * on - .10 * (yy + .1) * on, poles={"L": V((.9, .3, .2)), "R": V((-.9, .3, .2))}); reach(f, KD, ("L", g(1)), ("R", g(-1))); C.ARM_L = .20
def jump(f):
    show(HS.all() + NS.all(), False); show(FS.all(), True); show(tree_(PIN), False); away(MD, DD); [finger(s, KD) for s in "LR"]; flaps(1, .62); k = KD.k; y0 = -.98; G = .065
    U, Vv = np.array(FS.c).T; px, py = (U - .5) * 1.56, FCY + (Vv - .5) * 1.40; K = np.ones(len(U))
    def press(pts, a, w):
        nonlocal K
        d = np.min([np.hypot(px - x, py - y) for x, y in pts], axis=0); K = K - .90 * a * np.exp(-(d / w) ** 4) + .50 * a * np.exp(-((d - w * 1.9) / .12) ** 2)
    ft = [(.075, y0 - .02), (-.075, y0 - .02)]; t0 = B_CUT1 + 3; ap = lambda a, b: max(0, min(1, (f - a) / (b - a)))
    if f < t0 + 1 or B_LAND1 <= f < B_LAND1 + 4: press(ft, 1, .13)
    if f >= B_LAND2: press([(0, y0 + .02), (0, y0 - .10)], ss((f - B_LAND2 + 1) / 2), .20); press([(.12, y0 - .40), (-.12, y0 - .40), (.08, y0 - .24), (-.08, y0 - .24)], .8 * ss((f - B_LAND2) / 2), .08)
    for L in (B_LAND1, B_LAND2):
        t = f - L
        if t >= 0: d = np.hypot(px, py - y0); K = K + .35 * np.exp(-t / 9) * np.sin(d * 11 - t * .9) * np.exp(-((d - .06 * t) / .35) ** 2)
    FS.k = np.clip(K, .08, 1.65); FS.shape(floor_); st = ((.085, 0, 0), (-.085, 0, 0)); arm = lambda s, u: V((s * .20, -.02, .56)).lerp(V((s * .34, -.05, 1.12)), u)
    if f < B_LAND1 + 3:
        u = ap(t0, B_LAND1); z = 1.35 * u * (1 - u); cr = .13 * bump(f, t0 - 1, 4) + .12 * bump(f, B_LAND1 + 1, 3); tuck = .55 * math.sin(math.pi * u); KD.at(0, y0, 0, G + z); KD.pose(f, "grin" if f < t0 else "laugh" if f < B_LAND1 + 1 else "confused", armL=tuple(arm(1, math.sin(math.pi * u))), armR=tuple(arm(-1, math.sin(math.pi * u))), bob=-cr, squash=1 - .5 * cr, legs=[(x * 1.1, -.03 * tuck, .22 * tuck) for x, _, _ in st], head_nod=.05 + .1 * u); return
    u = ap(B_LAND1 + 3, B_LAND2); z0, z1 = G, G - .535 * k + .045; t = f - B_LAND2; b = .04 * math.exp(-t / 4) * math.sin(t * .9) if t > 0 else 0; z = lerp(z0, z1, u ** 1.6) + 1.15 * u * (1 - u) + b; KD.at(0, y0 + .06 * u, 0, z); fz = lambda s: (s * .14, -.50 * ss(u * 1.6), max(0, (G - z) / k) * ss(u * 1.3) + .12 * math.sin(math.pi * u) + .115 * ss(u * 1.3))
    dead = ss((f - B_LAND2 - 2) / 4); hp = lambda s: V((s * .24, -.12, .54)); KD.pose(f, "laugh" if f < B_LAND2 else "shock" if f < B_LAND2 + 2 else "bored", nb=True, armL=tuple(arm(1, 1 - .35 * u).lerp(hp(1), dead)), armR=tuple(arm(-1, 1 - .35 * u).lerp(hp(-1), dead)), legs=(fz(1), fz(-1)), head_nod=.12 * dead + .12 * bump(f, B_LAND2 + 1, 3), squash=1 - .14 * bump(f, B_LAND2 + 1, 3), head_tilt=.07 * dead)
AX, AY = .53, .50
def fury(f):
    show(HS.all() + FS.all() + tree_(PIN), False); show(NS.all(), True); NS.k[:] = 1; NS.shape(DRAPE); [finger(s, KD) for s in "LR"]; flaps(1); go = ss((f - B_FURY + 3) / 4); t = f - B_FURY
    for a, x, ph, base in ((MD, -AX, 0, -.03), (DD, AX, 2.1, -.03), (KD, 0, 4.0, KZ)):
        k = getattr(a, "k", 1); hop = .07 * abs(math.sin(t * .42 + ph)) * go; a.at(x, AY if a is not KD else KY, 12 * (x < 0) - 12 * (x > 0), base + hop); w = lambda s, q: V((s * (.27 - .02 * go - .03 * (a is KD) - .05 * (x * s > 0)), -.14, 1.02 + .42 * go + .09 * math.sin(f * .95 + ph + q))); lo = lambda s: V((s * .22, -.14, .70)); r = ss((f - B_CUT2 - (2 if a is KD else 5)) / 5); C.ARM_L = .24 + .09 * go
        a.pose(f, "angry" if f < B_FURY - 1 else "bw_fury2", armL=tuple(lo(1).lerp(w(1, 0), r)), armR=tuple(lo(-1).lerp(w(-1, math.pi), r)), head_nod=.16 - .06 * go + .05 * math.sin(f * .95 + ph), head_tilt=.05 * math.sin(f * .6 + ph) * go, lean=.10 + .05 * math.sin(f * .95 + ph), poles={"L": V((.6, .1, -.4)), "R": V((-.6, .1, -.4))})
    C.ARM_L = .20; steam(f, [(head(MD), .24), (head(DD), .24), (head(KD), .21)])
# ================================================================ part B, the best part of every package
SL0 = 1.36                          # the sheet still in the box: only its front end shows
LANDP = V((-.30, 1.20, .60))
def gift(f):
    """ring: lies on the wrap, is lifted out, flies over the shoulder and bounces on the sofa"""
    rest = V((-.10, -.10, .66)); hold_ = V((-.20, .04, 1.36)); on = f >= B_OPEN - 1; show(tree_(GIFT), on); a = B_GIFT; rot = 0
    if f < a: p = rest
    elif f < B_TOSS: p = key(f, ((a, rest), (a + 8, hold_), (B_TOSS - 4, hold_ + V((0, -.02, -.05))), (B_TOSS, hold_ + V((-.05, .16, .12)))))
    elif f < B_SOFA: u = (f - B_TOSS) / (B_SOFA - B_TOSS); p = (hold_ + V((-.05, .16, .12))).lerp(LANDP, u); p.z += 4 * .50 * u * (1 - u); rot = u * 9.2
    else: t = f - B_SOFA; p = LANDP + V((-.05 * min(1, t / 14), 0, .10 * abs(math.sin(min(t, 14) * math.pi / 7)) * math.exp(-t / 7))); rot = 9.2 + .25 * ss(t / 10)
    GIFT.location = p; GIFT.rotation_euler = (0, rot, .3); GIFT.scale = (1.15,) * 3
    for i, o in enumerate(GLT):
        k = .040 * max(0, math.sin(f * .33 + i * 2.1)) * (a <= f < B_SOFA); show([o, *o.children], k > .004); o.location = p + V(((-.16, .15, .05)[i], -.10, (.12, .16, .30)[i])); o.scale = (k,) * 3; o.rotation_euler = (0, i + f * .05, 0)
    return p
def parcel(f):
    show(NS.all() + FS.all() + tree_(PIN), False); steam(f, None); show(HS.all(), f >= B_OPEN - 1); o = eo((f - B_OPEN) / 8, 2.2); flaps(o); gp = gift(f); sh = .5 * math.sin(f * 1.9) * (f < B_OPEN) * .012; BX.location = (sh, 0, 0)
    out = ss((f - B_GUSH) / 15); hug = ss((f - B_HUG + 9) / 9) * (1 - ss((f - B_DOWN) / 10)); sway = .035 * math.sin((f - B_HUG) * .30) * hug; s0 = SL0 * (1 - out); fn = mix(lay(RAMP, s0), lay(HUGP, s0, sway), hug); HS.k[:] = 1
    ev = {n: [(a, s, i) for a, m, s, i in B_POPS if m == n] for n in ("kd", "md", "dd")}
    for a, s, i in ev["kd"]: flat(None, a, HB[i], f)
    for n in ("md", "dd"): [flat(None, a, ADB[n][i], f) for a, s, i in ev[n]]
    HS.shape(fn); calm = ss((f - B_CALM) / 5); down = ss((f - B_DOWN + 1) / 7); E = lambda u, v: V(_norm(fn, np.array([u]), np.array([v]))[0][0]); popping = f >= B_DOWN + 7
    edge = lambda x: (lambda q: q + V((0, -.085, -.06)))(E(.5 + x / HW, .955)); j = lambda n: sum(bump(f, a + 2, 4) for a, _, _ in ev[n]); grab = ss((f - B_GUSH + 6) / 5)
    # the grown-ups: tear the flaps open, haul the wrap out, hug it
    for a, x, n, ps in ((MD, -AX, "md", -1), (DD, AX, "dd", 1)):
        C.ARM_L = .27; sx = 1 if x > 0 else -1; b = .025 * j(n); a.at(x, AY, -10 * sx, -.03 + b); inn, outn = ("L", "R") if sx < 0 else ("R", "L"); sg = {"L": 1, "R": -1}
        flp = FL["l" if sx < 0 else "r"]; A_ = flp.rotation_euler.y; tip_ = V(flp.location) + Matrix.Rotation(A_, 3, "Y") @ V((-sx * .50, .16, .02)); done = ss((f - B_OPEN - 6) / 5); hf = W3(a, (sg[inn] * .20, -.30, .92)); pull = V((x * .62, -.26 + .30 * math.sin(max(0, f - B_GUSH) * .55) * (1 - out), .78 + .08 * out))
        hi = tip_.lerp(hf, done).lerp(pull, grab); ho = W3(a, (sg[outn] * .20, -.22, .74)).lerp(W3(a, (sg[outn] * .10, -.36, .80)), grab); hg_i, hg_o = edge(x * .55 + sway), edge(x * 1.02 + sway); hi = hi.lerp(hg_i, hug); ho = ho.lerp(hg_o, hug)
        fing = None
        if popping:
            tp = aim(f, ev[n], outn, V((x * .95, -.06, .86)), lambda i: HS.top(ADB[n][i], DRAPE, 1)); nb = HS.top(ADB[n][0], DRAPE, 1); tp = tp.lerp(nb.lerp(HS.top(ADB[n][1], DRAPE, 1), 0) + V((x * .06, .02, .055 + .008 * math.sin(f * .5 + x))), calm); w = ss((f - B_DOWN - 6) / 4); ho = ho.lerp(tp + V((0, 0, .02)), w); hi = hi.lerp(W3(a, (sg[inn] * .15, -.20, .64 + .04 * math.sin(f * .5 + x) * (1 - calm))), w)
        ex = "smile" if f < B_OPEN - 2 else "shock" if f < B_OPEN + 5 else "grin" if f < B_GUSH + 8 else "laugh" if f < B_HUG - 3 else "bw_bliss" if f < B_DOWN else "laugh" if f < B_CALM + 1 else "grin"
        a.pose(f, ex, armL=hi if inn == "L" else ho, armR=ho if inn == "L" else hi, look=-sx if hug < .3 else 0, head_yaw=-sx * lerp(.22, .10, hug), head_nod=.24 - .10 * hug, lean=.14 + .06 * grab * (1 - hug) - .06 * hug, head_tilt=-sx * .20 * hug + 1.6 * sway, bob=-.03 * hug + .015 * math.sin(f * .16 + x), poles={t_: V((sg[t_] * (.35 if popping and t_ == inn else .8), .2, -.6 if popping and t_ == inn else -.1)) for t_ in "LR"})
    # the kid: ring out, ring away, wrap!
    if f < B_TOSS + 4 or not popping:
        C.ARM_L = .38; KD.at(0, KY, 0, KZ + .03 * bump(f, B_OPEN + 4, 5)); lo = lambda s: V((s * .24, .06, .80)); cl = lambda s: V((s * .16, .02, .70))
        hR = key(f, ((B_OPEN + 1, lo(-1)), (B_GIFT, V((-.10, -.08, .69))))) if f < B_GIFT else gp + V((0, .02, -.02)) if f < B_TOSS else key(f, ((B_TOSS, gp if f <= B_TOSS else V((-.25, .18, 1.46))), (B_TOSS + 10, V((-.17, -.10, .78))))); hL = key(f, ((B_OPEN + 1, lo(1)), (B_OPEN + 8, V((.17, -.05, .80))), (B_TOSS, V((.15, -.10, .78))))); hR = hR.lerp(edge(-.14 + sway), hug); hL = hL.lerp(edge(.14 + sway), hug)
        ex = "smile" if f < B_OPEN - 1 else "shock" if f < B_OPEN + 6 else "ct" if False else "smile" if f < B_TOSS - 3 else "grin" if f < B_GUSH + 6 else "laugh" if f < B_HUG - 3 else "bw_bliss"
        KD.pose(f, ex, armL=hL, armR=hR, head_nod=.24 - .12 * hug - .05 * bump(f, B_TOSS, 5), head_yaw=.12 * ss((f - B_GIFT) / 6) * (1 - hug) , lean=.16 - .05 * hug, head_tilt=1.8 * sway, bob=.01 * math.sin(f * .2), poles={"L": V((.8, .2, .1)), "R": V((-.8, .2, .1))}); [finger(s, KD) for s in "LR"]; reach(f, KD, ("L", hL), ("R", hR))
    else:
        evk = ev["kd"]; get = lambda i: HS.top(HB[i], DRAPE, 1); idle = {"L": V((.20, -.02, .82)), "R": V((-.2, -.02, .82))}
        table_kid(f, evk, get, "laugh" if f < B_CALM else "bw_puff", idle, nod=-.12 + .02 * math.sin(f * .3), lean=.32, hop=.035 * j("kd"), hy=.03 * math.sin(f * .2), end={"R": get(HB[0] if False else 0) + V((0, 0, .065 + .008 * math.sin(f * .5))), "L": V((.42, -.10, .70 + .006 * math.sin(f * .9)))})
    C.ARM_L = .20
def part_b(f):
    show([c for o in GLT for c in (o, *o.children)] + tree_(GIFT), False); BX.location = (0, 0, 0); steam(f, None); CAT.location = (.20, 1.52, 1.0) if False else (CX, CY, SBH); CATH.rotation_euler = (.05, 0, -.45 + .2 * math.sin(f * .07)); TAIL.rotation_euler = (0, .10 * math.sin(f * .3), .25 * math.sin(f * .24)); [setattr(p, "scale", (1.4, 1, 1)) for p in PUP]
    (new_a if f < B_CUT1 else jump if f < B_CUT2 else fury if f < B_CUT3 else parcel)(f)

# ================================================================ cameras
SH0 = ((.10, -1.92, 1.52), (.0, .0, .75), 45)
def anim(f):
    show(NUT, B_CUT3 <= f); wall(f); (part_a if f < 500 else part_b)(f); cheeks(f); fb = lambda: V((0, .05, .85)); fw = lambda: V((1.2, 1.1, 1.3)); fj = lambda: V((0, -1, .8)); ft = lambda: V((0, .25, .95))
    if f < 500:
        cams(f, [(A0, 0, A_GO, *SH0, (.03, -1.84, 1.50), (.0, .0, .75), 45, -1.2, 4.0, fb, .1),
                 (A_GO, 15, A1, (1.30, -2.75, 1.62), (1.58, 1.3, 1.26), 45, (1.34, -2.55, 1.60), (1.58, 1.3, 1.24), 45, 1.0, 4.0, fw, .15)])
        ev = [(a, HS.top(HB[i], DRAPE, 1), .105) for a, _, i in A_POPS] + [(A_CLAW, wall.claw, .16)]
    else:
        cams(f, [(B0, 0, B_CUT1 - 1, (-.06, -2.06, 1.52), (.0, .0, .77), 45, (.05, -1.92, 1.50), (.0, .0, .77), 45, .8, 4.0, fb, .1),
                 (B_CUT1, 0, B_CUT2 - 1, (.22, -3.45, 1.34), (.0, -.6, .74), 45, (.12, -3.05, 1.24), (.0, -.6, .58), 45, -1.0, 3.6, fj, .1),
                 (B_CUT2, 0, B_CUT3 - 1, (-.10, -3.26, 1.52), (.0, .1, .90), 45, (.06, -3.12, 1.50), (.0, .1, .92), 45, .8, 4.0, ft, .1),
                 (B_CUT3, 0, B_DOWN - 4, (.12, -3.06, 1.70), (.0, .1, .92), 45, (.02, -2.96, 1.64), (.0, .1, .92), 45, -.8, 4.0, ft, .1),
                 (B_DOWN - 6, 26, B1, (.0, -3.16, 1.64), (.0, .1, .87), 45, (.04, -3.06, 1.61), (.0, .1, .85), 45, -.8, 4.0, ft, .1)])
        ev = [(a, HS.top((HB if n == "kd" else ADB[n])[i], DRAPE, 1), .13) for a, n, _, i in B_POPS]
    bursts(ev, f)
if __name__ == "__main__": run(anim, soft={*SA.all(), *SC.all(), *SBf.all(), *SBb.all(), *HS.all(), *NS.all(), *FS.all()})
