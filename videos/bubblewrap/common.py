# Shared pieces for the bubble wrap Short. Everything of ../tennis/common.py (which stacks bakersdozen, donut, trafficlight and jeans) plus bubble wrap itself, the old computer and the cast.
# A scene file does:   import os; os.environ["BLIGHT"] = "day"   # day | golden | interior
#                      from common import *   ... set, cast, props ...   def anim(f): ...; cams(f, SHOTS)     run(anim, soft={objects reshaped every frame})
# Render: python scene_x.py <out_dir> <a-b | list> [scale]        PREVIEW=1 = fast, no ink; SKIP=1 = resume
import os, sys, importlib.util as _iu
import numpy as np
_h = os.path.dirname(os.path.abspath(__file__)); _s = _iu.spec_from_file_location("tn_common", os.path.join(_h, "..", "tennis", "common.py")); TN = _iu.module_from_spec(_s); sys.modules["tn_common"] = TN; _s.loader.exec_module(TN)
globals().update({k: v for k, v in vars(TN).items() if not k.startswith("__") and k not in ("_h", "_s", "_iu")}); HERE = _h
FILM = soft("bwfilm", "#a9dcf2", shade=(.60, .70, .92), lo=0., hi=1.3, gloss=.6); FLAT_ = soft("bwflat", "#cfe9f3", shade=(.70, .74, .92), lo=0., hi=1.2, gloss=.4); GLINT = T.flat("bwglint", "#ffffff", 1.0)
STEEL = soft("bwsteel", "#dfe4ee", shade=(.66, .68, .88), lo=0., hi=1.25, gloss=.4); BLUEP = soft("bwpanel", "#3b78c9", shade=(.52, .54, .82), lo=0., hi=1.25, gloss=.3)
LAMPS = {k: T.flat("bwl_" + k, v) for k, v in (("red", "#ff4a3d"), ("amber", "#ffc62e"), ("green", "#3ee07a"), ("off", "#51597a"))}
class Wrap:
    """a sheet of bubble wrap, w (along u) x h (along v), that can be bent into any shape. One mesh, cheap to reshape every frame.
    shape(fn): fn(U, V) gets numpy arrays 0..1 and returns an (n,3) array or a tuple of three arrays (x, y, z) in world space (or local space if you parent .o). The bubbles stand out on the side of dP/du x dP/dv; side=-1 turns them round.
    popped(i, k): bubble i flattened by k 0..1 (call before shape); pitch/r = spacing and radius of the bubbles, oversized so they read on a phone (use .11/.044 for sheets seen whole, .16/.066 for hero close shots).
    Give .objs to run(soft=...) if you reshape it during the shot."""
    def __init__(s, name="bw", w=1.6, h=1.2, pitch=.11, r=.044, mat=None, rings=3, seg=12):
        s.w, s.h = w, h; nx, ny = max(1, int(w / pitch)), max(1, int(h / pitch)); mu = (w - (nx - 1) * pitch) / 2; mv = (h - (ny - 1) * pitch) / 2; U, Vv, D, F, B = [], [], [], [], []
        gx, gy = max(8, nx * 2), max(8, ny * 2)
        for j in range(gy + 1):
            for i in range(gx + 1): U.append(i / gx); Vv.append(j / gy); D.append(0.); B.append(-1)
        F += [(j * (gx + 1) + i, j * (gx + 1) + i + 1, (j + 1) * (gx + 1) + i + 1, (j + 1) * (gx + 1) + i) for j in range(gy) for i in range(gx)]; s.nf = len(F); s.c = []; G = [[], [], [], [], []]
        for j in range(ny):
            for i in range(nx - (j % 2)):
                cu = (mu + (i + .5 * (j % 2)) * pitch) / w; cv = (mv + j * pitch) / h; k = len(s.c); s.c.append((cu, cv)); b0 = len(U)
                for q in range(rings):
                    a = math.pi / 2 * q / rings
                    for m in range(seg): t = math.tau * m / seg; U.append(cu + r * math.cos(a) ** .7 * math.cos(t) / w); Vv.append(cv + r * math.cos(a) ** .7 * math.sin(t) / h); D.append(r * .80 * math.sin(a) + .001); B.append(k)
                U.append(cu); Vv.append(cv); D.append(r * .80 + .001); B.append(k); top = len(U) - 1
                for q in range(rings - 1): F += [(b0 + q * seg + m, b0 + q * seg + (m + 1) % seg, b0 + (q + 1) * seg + (m + 1) % seg, b0 + (q + 1) * seg + m) for m in range(seg)]
                F += [(b0 + (rings - 1) * seg + m, b0 + (rings - 1) * seg + (m + 1) % seg, top) for m in range(seg)]
                g0 = len(G[0])                                # small white gleam, up and to the left on every bubble
                for m in range(6): t = math.tau * m / 6; G[0].append(cu + r * (-.36 + .17 * math.cos(t)) / w); G[1].append(cv + r * (.38 + .13 * math.sin(t)) / h); G[2].append(r * .80 * .90 + .003); G[3].append(k)
                G[4].append(tuple(range(g0, g0 + 6)))
        s.U, s.V, s.D, s.B = np.array(U), np.array(Vv), np.array(D), np.array(B); s.G = [np.array(x) for x in G[:4]]; s.k = np.ones(len(s.c)); s.objs = []
        for nm, n, f, m in ((name, len(U), F, mat or FILM), (name + "_gl", len(G[0]), G[4], GLINT)):
            me = bpy.data.meshes.new(nm); me.from_pydata([(0, 0, 0)] * n, [], f); me.materials.append(m); me.shade_smooth(); o = bpy.data.objects.new(nm, me); T.link(o, "noline"); s.objs.append(o)
        s.o = s.objs[0]; s.objs[0].data.materials.append(FLAT_)
        for p in s.o.data.polygons[:s.nf]: p.material_index = 1
        s.objs[1].parent = s.o; s.objs[1].visible_shadow = False
    def popped(s, i, k): s.k[i] = 1 - .88 * k
    def shape(s, fn, side=1):
        P = lambda u, v: (lambda q: q if isinstance(q, np.ndarray) else np.stack([np.broadcast_to(x, u.shape) for x in q], 1))(fn(u, v)).astype(float); e = 1e-3
        for o, (u, v, d, b) in zip(s.objs, ((s.U, s.V, s.D, s.B), s.G)):
            n = np.cross(P(u + e, v) - P(u - e, v), P(u, v + e) - P(u, v - e)); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12); k = np.where(b >= 0, s.k[np.maximum(b, 0)], 1); co = P(u, v) + n * (d * k * side)[:, None]
            o.data.vertices.foreach_set("co", co.astype("f4").ravel()); o.data.update()
    def flat(s, x, y, z, side=1): s.shape(lambda u, v: (x + (u - .5) * s.w, y + 0 * u, z + (v - .5) * s.h), side)          # hanging upright, facing -y, middle at x,y,z
def roll(name="rl", r=.30, w=1.0, pitch=.11, br=.040):
    """standing roll of bubble wrap: cylinder with bubbles outside, axis z, base z=0 of its root; lay it down by rotating the root"""
    root = _em(name); W_ = Wrap(name + "_w", math.tau * r, w, pitch, br); W_.shape(lambda u, v: (r * np.cos(math.tau * u), r * np.sin(math.tau * u), v * w)); W_.o.parent = root
    for z in (w - .002, .002): c = _cyl(f"{name}_e{z > .1}", r * .995, .004, (0, 0, z), FLAT_); c.parent = root
    for i in range(3): t = torus(f"{name}_t{i}", r * (.80 - .22 * i), .006, (0, 0, w + .004), (0, 0, 0), FILM, c="noline", seg=40, rs=6); t.parent = root
    k = _cyl(name + "_k", .055, .02, (0, 0, w), soft("bwcard", "#c08a52", shade=(.60, .48, .60))); k.parent = root; return root
class Computer:
    """our fragile room-sized 1960 computer, a made-up machine (no name on it): root on the floor in the middle, front to -y, about 1.7 wide x 1.75 high. reels(a) turns the two tape reels by angle a; blink(f) runs the lamps; face(kind) = "happy" | "scared" | "sick" | "calm" | None: drawn eyes and mouth on the lamp panel"""
    def __init__(s, name="cp"):
        s.root = _em(name); P_ = [(box(name + "_b", 1.70, .62, 1.55, (0, 0, .95), STEEL, .03), .010), (box(name + "_bl", 1.64, .02, .30, (0, -.316, .42), BLUEP, .01), .005), (box(name + "_pn", 1.02, .02, .66, (-.27, -.316, 1.33), soft("bwscr", "#26304f", shade=(.6, .6, .8), lo=0., hi=1.2, gloss=.5), .02), .006), (box(name + "_tp", .50, .02, 1.08, (.54, -.316, 1.14), BLUEP, .02), .006)]
        s.reel = []; s.lamp = []; s.f = {}
        for i, z in enumerate((1.42, .90)):
            e = _em(f"{name}_re{i}"); e.parent = s.root; e.location = (.54, -.345, z); s.reel.append(e)
            for o, ol in ((_cyl(f"{name}_r{i}", .195, .03, (0, 0, 0), soft("bwreel", "#f6efe0", shade=(.74, .70, .86), lo=0., hi=1.2), (math.pi / 2, 0, 0)), .006), (_cyl(f"{name}_rc{i}", .05, .05, (0, 0, 0), CHROME, (math.pi / 2, 0, 0)), .003)): o.parent = e; _hull(o, ol, taper=0.0)
            for j in range(3): a = math.tau * j / 3; q = _cyl(f"{name}_rh{i}{j}", .042, .034, (.115 * math.cos(a), -.001, .115 * math.sin(a)), soft("bwtape", "#6b4a3a", shade=(.6, .5, .66)), (math.pi / 2, 0, 0)); q.parent = e
        for j in range(2):
            for i in range(9): q = _cyl(f"{name}_l{j}{i}", .026, .02, (-.68 + i * .102, -.330, .36 + .13 * j), LAMPS["off"], (math.pi / 2, 0, 0)); s.lamp.append(q); P_.append((q, .003))
        for x in (-1, 1): P_.append((box(f"{name}_ft{x}", .30, .50, .18, (x * .62, 0, .09), IRON, .01), .006))
        P_ += [(box(name + "_tk", 1.76, .68, .06, (0, 0, 1.75), BLUEP, .015), .008)]
        for o, ol in P_: o.parent = s.root; _hull(o, ol, taper=0.0) if ol else None
        W = T.flat("bwface", "#8ff0ff", 1.0); y = -.336
        def ln(nm, pts, r=.017): e = _em(nm); e.parent = s.root; [setattr(rod(f"{nm}_{i}", V((a[0], y, a[1])), V((b[0], y, b[1])), r, W, c="noline"), "parent", e) for i, (a, b) in enumerate(zip(pts, pts[1:]))]; return e
        arc = lambda cx, cz, rx, rz, a0, a1, n=12: [(cx + rx * math.cos(D2(a0 + (a1 - a0) * i / n)), cz + rz * math.sin(D2(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        X, Z = -.27, 1.40; s.face_ = {}
        for k, eye, mouth in (("happy", lambda q: arc(X + q * .24, Z, .085, .09, 10, 170), arc(X, Z - .13, .16, .13, 200, 340)), ("scared", lambda q: arc(X + q * .24, Z + .02, .085, .11, 0, 360), [(X - .17 + .034 * i, Z - .23 + .022 * (-1) ** i) for i in range(11)]),
                              ("sick", lambda q: [(X + q * .24 - .06, Z + .06), (X + q * .24 + .06, Z - .04), (X + q * .24, Z + .01), (X + q * .24 - .06, Z - .04), (X + q * .24 + .06, Z + .06)], arc(X, Z - .30, .13, .09, 20, 160)), ("calm", lambda q: arc(X + q * .24, Z + .04, .085, .06, 190, 350), arc(X, Z - .15, .10, .06, 200, 340))):
            s.face_[k] = [ln(f"{name}_{k}{i}", p) for i, p in enumerate((eye(-1), eye(1), mouth))]
        s.face("happy")
    def reels(s, a): [setattr(e, "rotation_euler", (0, a * (1 if i else 1.3), 0)) for i, e in enumerate(s.reel)]
    def blink(s, f, step=4):
        for i, o in enumerate(s.lamp): o.data.materials[0] = LAMPS[("red", "amber", "green", "off", "amber", "off")[(i * 7 + int(f // step) * (3 + i % 4)) % 6]]
    def face(s, kind):
        for k, L in s.face_.items():
            for e in L:
                for c in e.children: c.hide_render = k != kind
def tie(ch, col="#c8323a", bow=False):
    fr = _tor(ch); m = soft("tie" + col[1:], col, shade=(.62, .48, .66), lo=0., hi=1.2)
    pts = [(-.052, -.050, .172), (-.052, -.050, .118)] if bow else [(-.014, .014, .185), (-.019, .019, .160), (-.012, .012, .145), (-.026, .026, -.02), (0, 0, -.055)]
    if bow:
        for sx in (-1, 1): o = lathe(f"{ch.name}_bw{sx}", [(0, 0), (.012, 0), (.034, .058), (.028, .066), (0, .062)], m, "noline", 16); o.scale.y = .45; o.rotation_euler = (0, sx * math.pi / 2, 0); o.location = (0, fr(0, .150) - .012, .150); o.parent = ch.torso; _hull(o, .004, taper=0.0)
    else: o = patch(ch.name + "_tie", pts, fr, .010, m, n=6); o.parent = ch.torso; _hull(o, .004, taper=0.0)

# ------------------------------------------------ recurring cast (use these, do not restyle them)
def al(name="al", seed=2): a = Act(Char(name, shirt="#2fa39a", hair="#6a3d22"), seed); tie(a.ch, "#d8463c"); return a                     # inventor 1: teal shirt, red tie, brown hair
def marc(name="mc", seed=6): a = Act(Char(name, shirt="#f0b429", hair="#2b2430", moustache=True), seed); tie(a.ch, "#3a4fa8", bow=True); return a      # inventor 2: yellow shirt, blue bow tie, black hair, moustache
def buyer(name="by", shirt="#e2466a", hair="#8a4a2a", seed=8): return Act(Char(name, shirt=shirt, hair=hair), seed)                    # 1950s customers and neighbours, vary the colours
def farmer(name="fm", seed=5): a = Act(Char(name, shirt="#5a8f3d", hair="#b8763a", hair_style="none", moustache=True), seed); felt_hat(a.ch, "#f0dca0", "#c8323a"); return a      # greenhouse owner in a straw hat
def driver(name="dr", seed=4): a = Act(Char(name, shirt="#4a6fd0", hair="#5a3a26", hair_style="none"), seed); felt_hat(a.ch, "#2f4a8f", "#ffd23f"); return a      # truck driver, blue cap-like hat
def kid(name="kd", seed=9): return Act(Char(name, shirt="#ff7a45", hair="#3a2a30", scale=.86), seed)                                    # today's bubble popper, orange shirt
