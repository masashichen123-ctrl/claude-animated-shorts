# "Who invented the hook and loop fastener?" in the Blender look: the dog (four legs / upright in the lab coat), George, burrs, hooks and loops, alpine parts, wipes. Import after setting BLIGHT.
# (called vkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
import os, sys
_HV = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_HV, "..", "teddybear3d")); sys.path.insert(1, os.path.join(_HV, "..", "barber3d"))
if len(sys.argv) > 2: os.environ["BSCALE"] = sys.argv[3] if len(sys.argv) > 3 else "1.0"
import look as _LK3
_LK3.PRESETS["alps"] = dict(top="#1f6fe0", mid="#5aaaf4", hor="#cdeafd", gnd="#8a9a7a", sun=(.55, .72, -.60), col="#fff2d2", tint=(1.05, 1.0, .92), k=1.)
_LK3.PRESETS["home"] = dict(top="#3a2430", mid="#5a3a38", hor="#7a5040", gnd="#4a3030", sun=(.50, .74, -.60), col="#ffe2b0", tint=(1.09, .98, .84), k=1.)
_LK3.PRESETS["macro"] = dict(top="#123a5a", mid="#1f6a7a", hor="#3aa08a", gnd="#16405a", sun=(.52, .62, -.62), col="#fff0c0", tint=(1.05, 1.0, .88), k=1.05)
_LK3.PRESETS["cafe"] = dict(top="#3f6fd0", mid="#ff9f8a", hor="#ffd2a0", gnd="#9a7a98", sun=(.60, .66, -.56), col="#ffe4b8", tint=(1.08, .98, .88), k=1.)
_LK3.PRESETS["moon"] = dict(top="#0a1030", mid="#141c48", hor="#1c2658", gnd="#3a4070", sun=(.62, .60, -.56), col="#f4f6ff", tint=(.98, 1.0, 1.06), k=1.05)
_LK3.PRESETS["dusk"] = dict(top="#2a2a78", mid="#7a4a9a", hor="#ff9a7a", gnd="#4a3a6a", sun=(.66, .60, -.50), col="#ffd0a0", tint=(1.07, .95, .92), k=.98)
_LK3.PRESETS["shop"] = dict(top="#20305a", mid="#2f4a78", hor="#4a6a90", gnd="#2a2a48", sun=(.54, .70, -.62), col="#fff0cc", tint=(1.06, 1.0, .90), k=1.03)
import tkit as TK
globals().update({k: v for k, v in vars(TK).items() if not k.startswith("__") and k not in ("_H", "_iu", "_sp")})
from tkit import _em, _hull, _cyl, _solid, _add, _tor
from char3d import _ink_hull_mat
import numpy as np
ZERO = (0, 0, 0)
def mv(n, c, **k): return mk("vc" + n, c, **k)
# ---------------------------------------------------------------- shapes
def _tube_bm(bm, pts, r, m=10, r1=None):
    """one round bar with closed ends through pts, added to bm"""
    R_ = []; n = len(pts); up = None
    for i, p in enumerate(pts):
        d = (V(pts[min(i + 1, n - 1)]) - V(pts[max(i - 1, 0)])).normalized(); up = (up - d * up.dot(d)).normalized() if up and (up - d * up.dot(d)).length > 1e-3 else d.orthogonal().normalized(); q = d.cross(up); rr = lerp(r, r1, i / (n - 1)) if r1 is not None else r
        R_.append([bm.verts.new(V(p) + (up * math.cos(math.tau * j / m) + q * math.sin(math.tau * j / m)) * rr) for j in range(m)])
    fs = [bm.faces.new((R_[i][j], R_[i][(j + 1) % m], R_[i + 1][(j + 1) % m], R_[i + 1][j])) for i in range(n - 1) for j in range(m)]
    a = bm.verts.new(V(pts[0]) - (V(pts[1]) - V(pts[0])).normalized() * r * .55); b = bm.verts.new(V(pts[-1]) + (V(pts[-1]) - V(pts[-2])).normalized() * (r1 if r1 is not None else r) * .55)
    for j in range(m): fs.append(bm.faces.new((a, R_[0][(j + 1) % m], R_[0][j]))); fs.append(bm.faces.new((b, R_[-1][j], R_[-1][(j + 1) % m])))
    for f_ in fs: f_.smooth = True
def tubes(name, paths, r, mat, ol=.006, par=None, m=10, r1=None):
    """many round bars in one mesh, with one ink mesh of the same bars a little thicker"""
    bm = bmesh.new(); [_tube_bm(bm, p, r, m, r1) for p in paths]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline"); o.parent = par
    if ol:
        bm = bmesh.new(); [_tube_bm(bm, p, r + ol, m, None if r1 is None else r1 + ol) for p in paths]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); h = T.mesh_obj(name + "_ol", bm, _ink_hull_mat(), "noline"); h.parent = o; h.visible_shadow = False
    return o
def rod(name, a, b, r, mat, c="noline"): return tubes(name, [[V(a), V(b)]], r, mat, 0, None, 12)          # real size: the shared one is a scaled unit bar, so its outline shrinks away
def ir(name, a, b, r, mat, ol=.006, par=None): return tubes(name, [[V(a), V(b)]], r, mat, ol, par, 12)
def epatch(name, c, r, d, ang, mat, par, wob=.0, off=.003, seg=44, rings=9, ph=0.):
    """coat patch lying on an ellipsoid (centre c, radii r): round spot of angle ang about direction d (in unit-ball space)"""
    d = V(d).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); bm = bmesh.new(); r = V(r); c = V(c); G = []
    def pt(a, t): p = d * math.cos(a) + (u * math.cos(t) + w * math.sin(t)) * math.sin(a); q = V((p.x * r.x, p.y * r.y, p.z * r.z)); n = V((p.x / r.x, p.y / r.y, p.z / r.z)).normalized(); return bm.verts.new(c + q + n * off)
    for i in range(1, rings + 1): G.append([pt(ang * i / rings * (1 + wob * math.sin(3 * math.tau * j / seg + ph)), math.tau * j / seg) for j in range(seg)])
    bm.faces.new(G[0]); [bm.faces.new((p[j], q[j], q[(j + 1) % seg], p[(j + 1) % seg])) for p, q in zip(G, G[1:]) for j in range(seg)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if sum(f_.normal.dot(d) for f_ in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    o = T.mesh_obj(name, bm, mat, "noline"); o.parent = par; o.visible_shadow = False; return o
def E_(name, r, loc, mat, par, ol=.007, rot=None, seg=28, rings=18, tp=.15):
    o = T.ell(name, r, loc, mat, c="noline", seg=seg, rings=rings); o.parent = par; _hull(o, ol, taper=tp) if ol else setattr(o, "visible_shadow", False)
    if rot: o.rotation_euler = rot
    return o
def lath(name, prof, mat, loc=ZERO, ol=.007, par=None, seg=32, smooth=True, rot=None):
    o = lathe(name, prof, mat, "noline", seg, smooth=smooth); o.location = loc; o.parent = par; _hull(o, ol, taper=0) if ol else None
    if rot: o.rotation_euler = rot
    return o
def ink_line(name, pts, r, par):
    o = tubes(name, [[V(p) for p in pts]], r, INKM, 0, par, 8); o.visible_shadow = False; return o
def arcp(cx, cz, rx, rz, a0, a1, n=10): return [(cx + rx * math.cos(D2(lerp(a0, a1, i / n))), cz + rz * math.sin(D2(lerp(a0, a1, i / n)))) for i in range(n + 1)]
# ---------------------------------------------------------------- burrs
def burr_mesh(name="burr", col="#a8792e", tip="#8fbf3a", n=28, ol=.085, hooks=False):
    """one ball of radius 1 with spines; use inst(name, mesh, size)"""
    e = _em(name + "_src"); c = T.ell(name + "_c", (.70,) * 3, ZERO, mv("burr" + col[1:], col, shade=(.62, .50, .62)), c="noline", seg=18, rings=12); c.parent = e; _hull(c, ol * .7, taper=0); P_ = []
    for i in range(n):
        z = 1 - 2 * (i + .5) / n; a = i * 2.39996; d = V((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z)); P_.append([d * .55, d * 1.12])
    o = tubes(name + "_s", P_, .17, mv("burt" + tip[1:], tip, shade=(.60, .56, .62)), ol * .8, e, 6, .05); me = bake(type("B", (), dict(root=e)), name); [bpy.data.objects.remove(q, do_unlink=True) for q in [*e.children_recursive, e]]; return me
def ball_dirs(n, seed=0): return [V((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z)) for z, a in ((1 - 2 * (i + .5) / n, i * 2.39996 + seed) for i in range(n))]
class Burrs:
    """burrs sitting on somebody: items = (parent, point, size); grow(k) k = 0..1 lets them pop on one after the other"""
    def __init__(s, name, me, items):
        s.o = []; R_ = random.Random(name)
        for i, (par, p, u) in enumerate(items): o = inst(f"{name}{i}", me, u, p); o.parent = par; o.rotation_euler = (R_.uniform(0, 6), R_.uniform(0, 6), R_.uniform(0, 6)); s.o.append((o, u, R_.random()))
    def grow(s, k):
        for o, u, r in s.o: q = clamp((k * 1.25 - r) * 5); show(o, u * (q + .35 * math.sin(math.pi * q))); hide(o, q <= 0)
def cover_char(ch, me, name, hat=False):
    """head and body full of burrs, eyes stay free"""
    it = []
    for i, d in enumerate(ball_dirs(40, 1)):
        if d.y < -.15 and abs(d.x) < .80 and -.30 < d.z < .52: continue
        if hat and d.z > .40: continue
        it.append((ch.head, (d.x * RX * 1.04, d.y * RY * 1.04, d.z * RZ * 1.04), .058 + .012 * (i % 3)))
    for i, d in enumerate(ball_dirs(24, 2)):
        if d.z < .72: it.append((ch.torso, (d.x * .142, d.y * .122, d.z * .205), .052 + .010 * (i % 3)))
    if hat: it += [(ch.head, (RX * .98 * math.cos(a), RX * .98 * math.sin(a), RZ * (.66 + .10 * (i % 2))), .046) for i, a in enumerate((.2, 1.1, 2.0, 2.9, 3.9, 4.5, 5.1, 5.9))]
    return Burrs(name, me, it)
# ---------------------------------------------------------------- hooks and loops
def hook_path(p, h=.10, r=.032, a=0., lean=0., over=235, n0=4, n1=11):
    """walking-stick hook standing on p (z up), bent over toward angle a (deg)"""
    c, s_ = math.cos(D2(a)), math.sin(D2(a)); out = [V((0, 0, (h - r) * i / n0)) for i in range(n0)]
    out += [V((r - r * math.cos(D2(over * i / n1)), 0, h - r + r * math.sin(D2(over * i / n1)))) for i in range(n1 + 1)]
    return [V(p) + V((q.x * c, q.x * s_, q.z)) for q in out]
def loop_path(p, h=.09, w=.032, a=0., tilt=0., n=14):
    c, s_ = math.cos(D2(a)), math.sin(D2(a)); out = []
    for i in range(n + 1): t = math.pi * i / n; out.append((-w * math.cos(t) * (1 + .45 * math.sin(t)), h * math.sin(t) ** .8))
    return [V(p) + V((x * c - z * tilt * s_, x * s_ + z * tilt * c, z)) for x, z in out]
HOOKM = mv("hook", "#ffd23c", shade=(.86, .58, .46), gloss=.5); LOOPM = mv("loop", "#ff7fae", shade=(.78, .54, .74)); HBASE = mv("hbase", "#f0912c", shade=(.72, .50, .60)); LBASE = mv("lbase", "#d8437e", shade=(.66, .46, .70))
def panel(name, kind, w=.42, h=.42, nx=6, ny=6, th=.03, k=1., ol=.007, tl=42):
    """thick board, its hooks or loops stand out to -y; root in the middle of the board"""
    e = _em(name); hk = kind == "hook"; A(e, box(name + "b", w, th, h, (0, 0, 0), HBASE if hk else LBASE, .012), .009); P_ = []; q = min(w / nx, h / ny)
    for i in range(nx):
        for j in range(ny):
            x, z = (i + .5 + (.25 if j % 2 else -.25) * .8) * w / nx - w / 2, (j + .5) * h / ny - h / 2
            f = hook_path((0, 0, 0), q * 1.02 * k, q * .27 * k, 0 if (i + j) % 2 else 180) if hk else loop_path((0, 0, 0), q * .86 * k, q * .27 * k, 0); t = D2(tl)
            P_.append([V((x + v.x, -th / 2 + .006 - v.z * math.sin(t) + v.y, z - q * .42 + v.z * math.cos(t))) for v in f])
    tubes(name + "h", P_, q * (.105 if hk else .085), HOOKM if hk else LOOPM, ol * .75, e, 8); return e
class Strip:
    """soft band w wide that follows a path; side view in the xz plane (or any frame), reshaped every frame. teeth: its bristles as little bars"""
    def __init__(s, name, L, w, th, mat, n=30, ol=.008):
        s.n, s.w, s.th, s.L = n, w, th, L; F_ = [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(n) for j in range(4)] + [(3, 2, 1, 0), (n * 4, n * 4 + 1, n * 4 + 2, n * 4 + 3)]
        s.a = Dyn(name, (n + 1) * 4, [q[::-1] for q in F_], mat, False); s.b = Dyn(name + "_ol", (n + 1) * 4, F_, _ink_hull_mat(), False); s.b.o.visible_shadow = False; s.ol = ol
    def set(s, pts, side):
        """pts: n+1 centre points, side: unit vector across the band"""
        P_ = np.array([tuple(p) for p in pts], float); d = np.gradient(P_, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); sd = np.array(tuple(side), float)[None]; nm = np.cross(sd, d); nm /= np.maximum(np.linalg.norm(nm, axis=1, keepdims=True), 1e-9); s.P, s.N, s.D = P_, nm, d
        for q, g in ((s.a, 0), (s.b, s.ol)):
            w, t = s.w / 2 + g, s.th / 2 + g; Q = P_.copy(); Q[0] -= d[0] * g; Q[-1] += d[-1] * g; q.set(np.stack([Q - sd * w - nm * t, Q + sd * w - nm * t, Q + sd * w + nm * t, Q - sd * w + nm * t], 1))
# ---------------------------------------------------------------- the dog and the cat
FUR = mv("fur", "#a8582c", shade=(.66, .50, .62)); FURD = mv("furd", "#7a3c22", shade=(.64, .52, .66)); FWH = mv("fwh", "#fffaf0", shade=(.80, .74, .86)); COAT = mv("coat", "#fdfdff", shade=(.74, .76, .92)); CAT1 = mv("cat1", "#8f97b8", shade=(.62, .58, .80)); CAT2 = mv("cat2", "#6a7096", shade=(.62, .58, .80))
EWH = flatm("ewh", "#ffffff"); PINKN = mv("pinkn", "#ff8fa4"); COLR = mv("collar", "#e2332f", gloss=.3); PAD = mv("pad", "#ff9aa8")
class Pet:
    """dog (brown and white) or cat (grey), nose to -y at yaw 0, paws on z = 0.
    pose(): mode stand | walk (d = way gone) | sit | lie | up (upright on a seat at height z, in the lab coat, arms = world points of its paws)
    face: eye = open | closed | happy | sleep, wide, look = (x, z), brow = None | sad | angry | up | proud, mouth = smile | open | sad | none, ear = lift of the ears"""
    HR = (.178, .152, .158)
    def __init__(s, name="dog", kind="dog", k=1., up=False):
        s.k, s.name, s.kind = k, name, kind; dog = kind == "dog"; s.root = _em(name); s.root.scale = (k,) * 3; M1, M2 = (FUR, FURD) if dog else (CAT1, CAT2); n = name; s.dog = dog
        s.b = _em(n + "_b"); s.b.parent = s.root; br = s.br = (.122, .215, .128); s.bd = E_(n + "_bd", br, ZERO, FWH if dog else M1, s.b, .010, seg=44, rings=28); E_(n + "_ch", (.098, .100, .130), (0, -.150, .070), FWH if dog else M1, s.b, .010)
        if dog: epatch(n + "_sd", ZERO, br, (0, .35, 1), 1.12, M1, s.b, .10, .0035); epatch(n + "_bu", ZERO, br, (0, 1, .1), .72, M1, s.b, .05, .0030)
        else: [epatch(f"{n}_st{i}", ZERO, br, (0, -.25 + .55 * i, 1), .30, M2, s.b, .1, .0035) for i in range(3)]
        s.t = _em(n + "_t"); s.t.parent = s.b; s.t.location = (0, .200, .055); tp = [V((0, .03 * i + .10 * (i / 7) ** 2 * (0 if dog else 1), .026 * i + (.010 * i * i / 7 if dog else .02 * i))) for i in range(8)]; tubes(n + "_tl", [tp], .030 if dog else .024, M1, .009, s.t, 12, .020 if dog else .020)
        if dog: E_(n + "_tt", (.030, .036, .036), tuple(tp[-1] + V((0, .008, .010))), FWH, s.t, .008, seg=18, rings=12)
        # head
        s.h = _em(n + "_h"); s.h.parent = s.root; HC = V((0, -.030, .105)); s.HC = HC; a, b, c = s.HR; E_(n + "_hd", s.HR, HC, FWH if dog else M1, s.h, .011, seg=48, rings=32)
        if dog: [epatch(f"{n}_pp{x}", HC, s.HR, (x * .86, -.42, .40), .74, M1, s.h, .05, .0035, ph=1.2 * x) for x in (-1, 1)]; epatch(n + "_pb", HC, s.HR, (0, .8, .35), 1.05, M1, s.h, .04, .0030)
        else: [epatch(f"{n}_pt{i}", HC, s.HR, (.34 * (i - 1), -.42, 1), .16, M2, s.h, .0, .0035) for i in range(3)]
        s.hf = hf = lambda x, z: HC.y - b * math.sqrt(max(0, 1 - (x / a) ** 2 - ((z - HC.z) / c) ** 2))
        mr = (.092, .088, .066) if dog else (.060, .042, .044); mc = V((0, HC.y - (.125 if dog else .122), HC.z - (.058 if dog else .046))); E_(n + "_mz", mr, mc, FWH, s.h, .009, seg=36, rings=24); s.mf = mf = lambda x, z: mc.y - mr[1] * math.sqrt(max(0, 1 - (x / mr[0]) ** 2 - ((z - mc.z) / mr[2]) ** 2))
        nz = mc.z + mr[2] * .55; nr = (.037, .028, .027) if dog else (.017, .012, .012); E_(n + "_no", nr, (0, mf(0, nz) - .004, nz), NOSEM if dog else PINKN, s.h, .005, seg=22, rings=14)
        g = T.ell(n + "_ng", (.011, .005, .007), (-.011, mf(0, nz) - .004 - nr[1], nz + .010), GLW, c="noline", seg=10, rings=8); g.parent = s.h; g.visible_shadow = False; hide(g, not dog)
        s.ears = []
        for x in (-1, 1):
            e = _em(f"{n}_er{x}"); e.parent = s.h; s.ears.append((e, x))
            if dog: e.location = (x * .140, .010, HC.z + .092); E_(f"{n}_ea{x}", (.036, .066, .112), (x * .034, .0, -.088), M2, e, .009, (0, -x * .10, 0))
            else:
                e.location = (x * .098, 0, HC.z + .105); o = lath(f"{n}_ea{x}", [(0, -.05), (.066, -.05), (.052, .0), (.010, .088), (0, .092)], M1, (0, 0, 0), .009, e, 20); o.scale = (1, .55, 1); o = lath(f"{n}_ei{x}", [(0, 0), (.034, 0), (.004, .058), (0, .060)], PINKN, (0, -.026, -.008), 0, e, 16); o.scale = (1, .30, 1)
        s.eyes = []; s.brow = []; ex, ez, er = .066, HC.z + .040, (.043, .022, .053); s.ex, s.ez = ex, ez
        for x in (-1, 1):
            e = _em(f"{n}_ey{x}"); e.parent = s.h; e.location = (x * ex, hf(x * ex, ez) + .004, ez); e.rotation_euler = (-.10, 0, x * .30); op = _em(f"{n}_eo{x}"); op.parent = e; E_(f"{n}_ew{x}", er, ZERO, EWH, op, .0062, seg=30, rings=20); p = _em(f"{n}_ep{x}"); p.parent = op
            q = T.ell(f"{n}_eq{x}", (.0265, .010, .036), (0, -.0185, 0), EYEB, c="noline", seg=24, rings=14); q.parent = p; q.visible_shadow = False
            for i, (r_, gx, gz) in enumerate(((.0105, -.008, .014), (.0052, .010, -.014))): g = T.ell(f"{n}_eg{x}{i}", (r_, .004, r_), (gx, -.0285, gz), GLW, c="noline", seg=12, rings=8); g.parent = p; g.visible_shadow = False
            hp = _em(f"{n}_eh{x}"); hp.parent = e; ink_line(f"{n}_el{x}", [(u, -.022 + .10 * u * u * 3, v) for u, v in arcp(0, -.012, .036, .034, 10, 170)], .0078, hp); sl = _em(f"{n}_es{x}"); sl.parent = e; ink_line(f"{n}_em{x}", [(u, -.022 + .10 * u * u * 3, v) for u, v in arcp(0, .012, .036, .026, 190, 350)], .0078, sl)
            w = _em(f"{n}_bw{x}"); w.parent = s.h; ink_line(f"{n}_bl{x}", [(u, .3 * u * u, v) for u, v in arcp(0, -.020, .036, .026, 25, 155)], .0095, w); s.eyes.append((e, op, p, hp, sl)); s.brow.append(w)
        s.mo = {}; zm = mc.z; L_ = lambda nm, pts, r=.0062: ink_line(f"{n}_{nm}", [(p, mf(p, q) - .002, q) for p, q in pts], r, s.mo.setdefault(nm.split("_")[0], _em(f"{n}_mo{nm.split('_')[0]}"))); q = 1. if dog else .62
        L_("smile_a", [(-.052 * q, zm - .004), (-.040 * q, zm - .020 * q), (-.020 * q, zm - .026 * q), (0, zm - .012 * q), (.020 * q, zm - .026 * q), (.040 * q, zm - .020 * q), (.052 * q, zm - .004)]); L_("smile_v", [(0, zm + .02 * q), (0, zm - .012 * q)]); L_("open_a", [(-.052 * q, zm - .004), (-.040 * q, zm - .020 * q), (-.020 * q, zm - .026 * q), (0, zm - .012 * q), (.020 * q, zm - .026 * q), (.040 * q, zm - .020 * q), (.052 * q, zm - .004)]); L_("sad_a", arcp(0, zm - .046 * q, .036 * q, .026 * q, 20, 160))
        e = _em(n + "_mop"); e.parent = s.mo["open"]; e.location = (0, mc.y + (.012 if dog else .0), zm - .062 * q); s.op = e; E_(n + "_mom", (.050 * q, .052 * q, .046 * q), ZERO, MTH, e, .006, seg=26, rings=16); o = E_(n + "_mot", (.030 * q, .030 * q, .040 * q), (0, -.036 * q, -.018 * q), TNG, e, .004, (.35, 0, 0), 20, 14); s.tongue = o
        for e in s.mo.values(): e.parent = s.h
        if not dog: [ink_line(f"{n}_wk{x}{i}", [(x * .050, mf(.05, mc.z) + .012, mc.z + .004), (x * .13, mc.y + .02, mc.z + .004 + .018 * i)], .0032, s.h) for x in (-1, 1) for i in (-1, 1)]
        o = torus(n + "_cl", .098, .018, (0, 0, 0), (0, 0, 0), COLR if dog else mv("ccol", "#2fb0a0"), c="noline", seg=36, rs=10); s.col = _em(n + "_co"); s.col.parent = s.h; s.col.location = (0, .010, -.048); s.col.scale = (1, .92, 1); A(s.col, o, .007); A(s.col, _cyl(n + "_tg", .026, .010, (0, -.118, -.034), GLD, X90), .006)
        # legs
        s.L = []; LM = FWH if dog else M1
        for i, (x, y) in enumerate(((.070, -.150), (-.070, -.150), (.075, .150), (-.075, .150))):
            l = T.mesh_obj(f"{n}_l{i}", T.bm_cyl(1, 1, 16), LM, "noline"); bm = T.bm_cyl(1.24, 1, 16); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); l2 = T.mesh_obj(f"{n}_lo{i}", bm, _ink_hull_mat(), "noline"); l2.visible_shadow = False; l.parent = l2.parent = s.root; p = _em(f"{n}_pw{i}"); p.parent = s.root; E_(f"{n}_pp{i}", (.046, .060, .034), (0, -.018, .030), FWH, p, .008, seg=22, rings=14); [ink_line(f"{n}_tw{i}{j}", [(j * .015, -.074, .042), (j * .015, -.079, .024)], .0035, p) for j in (-1, 1)]; s.L.append((x, y, l, l2, p))
        th = []
        for x in (-1, 1): o = E_(f"{n}_th{x}", (.062, .095, .090), ZERO, M1, s.root, .009, seg=28, rings=18); th.append((o, x))
        s.th = th; s.up_ = None
        if up: s._coat()
        s.quad = [s.bd, s.b]; s.pose(0)
    def _coat(s):
        """upright body in the white coat"""
        n = s.name; u = s.up_ = _em(n + "_u"); u.parent = s.root; pr = [(.060, .400), (.088, .385), (.112, .330), (.132, .24), (.160, .11), (.184, .02), (.186, 0), (.165, -.004)]; YS = .86
        o = lath(n + "_ct", [(0, .40)] + pr + [(0, .03)], COAT, ZERO, .010, u, 48); o.scale = (1, YS, 1); rz = lambda z: np.interp(-z, [-p[1] for p in pr], [p[0] for p in pr]); fy = lambda x, z, d=.0: -YS * math.sqrt(max(1e-6, rz(z) ** 2 - x * x)) - d
        ink_line(n + "_cs", [(.004, fy(.004, z, .002), z) for z in np.linspace(.01, .27, 10)], .0045, u); zz = np.linspace(.385, .25, 7)
        for x in (-1, 1):            # collar flaps, one patch each, clearly above the cloth
            bm = bmesh.new(); G = [[bm.verts.new((x * lerp(lerp(.052, .006, i / 6), lerp(.082, .012, i / 6) if i > 3 else lerp(.074, .070, i / 3), v), fy(x * lerp(lerp(.052, .006, i / 6), lerp(.082, .012, i / 6) if i > 3 else lerp(.074, .070, i / 3), v), z, .012), z)) for v in (0, .5, 1)] for i, z in enumerate(zz)]
            [bm.faces.new((G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j])) for i in range(6) for j in range(2)]; o = T.mesh_obj(f"{n}_lp{x}", bm, mv("coat2", "#eef2ff", shade=(.74, .76, .92)), "noline"); o.parent = u; _solid(o, .010); _hull(o, .005, taper=0)
        for z in (.215, .145, .075): q = _cyl(f"{n}_bt{z}", .0115, .010, (.020, fy(.02, z, .006), z), mv("btn", "#5a78d8"), X90); q.parent = u; _hull(q, .0035, taper=0)
        pk = box(n + "_pk", .062, .012, .058, (-.074, fy(-.074, .20, .006), .20), mv("coat2", "#eef2ff"), .006); pk.rotation_euler = (-.20, 0, -.55); A(u, pk, .0045)
        for i, c in enumerate(("#e2332f", "#2f7fe0")): A(u, rod(f"{n}_pe{i}", V((-.088 + .026 * i, fy(-.074, .22, .010), .20)), V((-.092 + .026 * i, fy(-.074, .22, .004) , .262)), .0075, mv("pen" + c[1:], c), c="noline"), .0035)
        s.sl = []
        for i in (0, 1):
            a = T.mesh_obj(f"{n}_sl{i}", T.bm_cyl(1, 1, 18), COAT, "noline"); bm = T.bm_cyl(1.20, 1, 18); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); b = T.mesh_obj(f"{n}_so{i}", bm, _ink_hull_mat(), "noline"); b.visible_shadow = False
            a2 = T.mesh_obj(f"{n}_sf{i}", T.bm_cyl(1, 1, 18), COAT, "noline"); bm = T.bm_cyl(1.20, 1, 18); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); b2 = T.mesh_obj(f"{n}_sg{i}", bm, _ink_hull_mat(), "noline"); b2.visible_shadow = False; j = E_(f"{n}_se{i}", (.041,) * 3, ZERO, COAT, s.root, .008, seg=20, rings=12)
            for q in (a, b, a2, b2): q.parent = s.root
            p = _em(f"{n}_ph{i}"); p.parent = s.root; E_(f"{n}_pq{i}", (.044, .040, .046), ZERO, FWH, p, .008, seg=22, rings=14); s.sl.append((a, b, a2, b2, j, p))
        s.fl = []
        for x in (1, -1): e = _em(f"{n}_fl{x}"); e.parent = u; e.location = (x * .092, -.09, .035); E_(f"{n}_fa{x}", (.052, .105, .050), (0, -.06, 0), FWH, e, .009); E_(f"{n}_fb{x}", (.050, .040, .066), (0, -.158, .020), FWH, e, .009); E_(f"{n}_fc{x}", (.026, .012, .030), (0, -.193, .010), PAD, e, 0); s.fl.append(e)
        t = _em(n + "_ut"); t.parent = u; t.location = (0, .14, .05); tubes(n + "_utl", [[V((0, .03 * i, .030 * i + .012 * i * i / 7)) for i in range(8)]], .030, FUR, .009, t, 12, .020); s.ut = t
    def w2l(s, p): return s.root.matrix_basis.inverted() @ V(p)
    def pose(s, f=0, x=0., y=0., z=0., yaw=0., mode="stand", d=0., hy=0., nod=0., tilt=0., eye="open", wide=1., look=(0, 0), brow=None, mouth="smile", ear=0., wag=1., wagv=.75, hop=0., arms=None, paws={}, pant=False, sq=1., nb=False, roll=0., dh=0., st=.24, bodyyaw=0., legs=None):
        """hy, nod (> 0 looks down), tilt: head; dh moves the head up; paws = {leg index: world point}"""
        s.root.location = (x, y, z + hop); s.root.rotation_euler = (0, roll, D2(yaw)); s.root.scale = (s.k * sq ** -.5, s.k * sq ** -.5, s.k * sq); up = mode == "up"; hide(s.b, up); [hide(q, up) for q in s.b.children_recursive]; bob = 0
        for t_, _x in s.th: tagv(t_, not up)
        for L in s.L: [tagv(q, not up) for q in L[2:]]
        if s.up_: tagv(s.up_, up); [tagv(q, up) for L in s.sl for q in L]
        a = {"sit": .78, "lie": 0.}.get(mode, 0.); hb = {"sit": .235, "lie": .118}.get(mode, .335)
        if mode == "walk": bob = .012 * abs(math.sin(d / (2 * st) * math.tau))
        s.b.location = (0, 0, hb + bob); s.b.rotation_euler = (-a, 0, 0); Mb = Matrix.Translation(s.b.location) @ Euler((-a, 0, 0)).to_matrix().to_4x4()
        nk = V((0, .0, .418)) if up else Mb @ V((0, -.205, .150)) if mode != "lie" else V((0, -.235, .085 + .004 * math.sin(f * .09))); s.h.location = nk + V((0, -.02 if mode == "sit" else 0, dh)); s.h.rotation_euler = Euler((nod, tilt, hy), "XYZ")
        tw = wag * .60 * math.sin(f * wagv); s.t.rotation_euler = (.55 if mode == "sit" else 0, 0, tw)
        if s.up_: s.ut.rotation_euler = (0, 0, tw)
        # face
        n = (f + len(s.name) * 17) % 79; cl = eye != "open" or (n < 3 and not nb); kind = eye if eye != "open" else "sleep"
        for (e, op, p, hp, sl), sx in zip(s.eyes, (-1, 1)): tagv(op, not cl); tagv(hp, cl and kind == "happy"); tagv(sl, cl and kind != "happy"); op.scale = (wide, 1, wide); p.location = (.0135 * look[0], -.0 + .0035 * abs(look[0]), .015 * look[1])
        for w, sx in zip(s.brow, (-1, 1)):
            tagv(w, brow is not None); bz, ba = dict(sad=(.080, -.42), angry=(.066, .45), up=(.092, -.12), proud=(.084, .10)).get(brow, (.08, 0)); bz += .05 * (wide - 1); bx = sx * s.ex * 1.02; w.location = (bx, s.hf(bx, s.ez + bz) - .010, s.ez + bz); w.rotation_euler = (-.5, -sx * ba, sx * .34)
        for k_, e in s.mo.items(): tagv(e, k_ == mouth)
        if mouth == "open": q = 1 + .14 * math.sin(f * .9) * pant; s.op.scale = (1, 1, q)
        for e, sx in s.ears: e.rotation_euler = (0, -sx * (ear + (.05 * math.sin(f * .21) if s.dog else .0)), 0)
        if up:
            for i, sx in ((0, 1), (1, -1)):
                A0 = V((sx * .098, -.010, .325)); t = s.w2l(arms[i]) if arms and arms[i] is not None else V((sx * .19, -.12, .12)); dd = t - A0; L_ = min(dd.length, .335); t = A0 + dd.normalized() * L_; h = math.sqrt(max(0, .170 ** 2 - (L_ / 2) ** 2)); pv = V((sx * .8, .25, -.6)); pv = (pv - dd.normalized() * pv.dot(dd.normalized())).normalized(); el = A0 + dd.normalized() * L_ / 2 + pv * h; a1, b1, a2, b2, j, p = s.sl[i]
                T.stick(a1, A0, el, .040); T.stick(b1, A0, el, .040); q = el.lerp(t, .80); T.stick(a2, el, q, .040); T.stick(b2, el, q + (q - el).normalized() * .006, .040); j.location = el; p.location = t; s.sl[i][5].rotation_euler = (0, 0, 0)
            for i, e in enumerate(s.fl): e.rotation_euler = (.10 + .10 * math.sin(f * .11 + i * 1.5), 0, (1 if i == 0 else -1) * .22)
            return
        lie = mode == "lie"
        for i, (lx, ly, l, l2, p) in enumerate(s.L):
            fr = ly < 0; hp = Mb @ V((lx, ly, -.035)); ang = 0
            if mode == "sit": ft = V((lx * 1.05, -.165, 0)) if fr else V((lx * 1.75, -.035, 0)); hp = hp if fr else V((lx * 1.55, .06, .09))
            elif lie: ft = V((lx * 1.1, -.36, 0)) if fr else V((lx * 1.9, .05, 0)); hp = V((lx * 1.1, -.17, .055)) if fr else V((lx * 1.7, .12, .06))
            elif mode == "walk":
                c = (d / (2 * st) + (0 if i in (0, 3) else .5)) % 1; m = 1
                if c < .5: ft = V((lx, ly - st / 2 + st * (c / .5), 0))
                else: u = (c - .5) / .5; ft = V((lx, ly + st / 2 - st * ss(u) , .075 * math.sin(math.pi * u)))
            else: ft = V((lx, ly, 0))
            if i in paws: ft = s.w2l(paws[i])
            if legs and legs[i] is not None: ft = V(legs[i])
            top = ft + V((0, 0, .030)); T.stick(l, hp, top, .034); T.stick(l2, hp, top, .034); p.location = ft; p.rotation_euler = (0, 0, 0)
        for o, sx in s.th:
            if mode == "sit": o.location = (sx * .100, .055, .105); o.rotation_euler = (0, 0, sx * .15)
            elif lie: o.location = (sx * .105, .115, .088); o.rotation_euler = (0, 0, 0)
            else: o.location = Mb @ V((sx * .062, .145, -.020)); o.rotation_euler = (0, 0, 0)
    def W(s, p): """local point -> world"""; bpy.context.view_layer.update(); return s.root.matrix_world @ V(p)
    def HW(s, p): bpy.context.view_layer.update(); return s.h.matrix_world @ V(p)
def cover_pet(d, me, name):
    it = []
    for i, q in enumerate(ball_dirs(38, 3)):
        if q.y < -.10 and abs(q.x) < .72 and -.62 < q.z < .62: continue
        it.append((d.h, tuple(d.HC + V((q.x * d.HR[0], q.y * d.HR[1], q.z * d.HR[2])) * 1.03), .050 + .010 * (i % 3)))
    for i, q in enumerate(ball_dirs(34, 4)): it.append((d.b, (q.x * d.br[0] * 1.03, q.y * d.br[1] * 1.03, q.z * d.br[2] * 1.03), .050 + .010 * (i % 3)))
    return Burrs(name, me, it)
# ---------------------------------------------------------------- glasses that go from nose to nose
class Specs:
    """round glasses, root = bridge, look to -y; on_char / on_pet put them on, or give any matrix"""
    def __init__(s, name="gls", R=.061):
        e = s.e = _em(name); m = mv("specs", "#3a2f6a", gloss=.3)
        for x in (-1, 1):
            o = torus(f"{name}r{x}", R, .0092, (x * .066, .004, 0), X90, m, c="noline", seg=40, rs=10); o.rotation_euler = (math.pi / 2, 0, x * .20); o.parent = e; o.visible_shadow = False
            q = ink_line(f"{name}g{x}", [(x * .066 + px, -.006, pz) for px, pz in arcp(0, 0, R * .74, R * .74, 118, 158, 6)], .0052, e); q.data.materials[0] = GLW
            ink_line(f"{name}a{x}", [(x * .126, .018, .006), (x * .165, .070, .014), (x * .185, .140, .020)], .0080, e)
        ink_line(name + "b", [(-.010, -.002, .010), (0, -.006, .015), (.010, -.002, .010)], .0085, e)
    def put(s, M): s.e.matrix_world = M
    @staticmethod
    def m_char(a): bpy.context.view_layer.update(); return a.ch.head.matrix_world @ Matrix.Translation((.004, -RY * 1.075, .002))
    @staticmethod
    def m_pet(d): bpy.context.view_layer.update(); return d.h.matrix_world @ Matrix.Translation((0, d.hf(0, d.ez) - .040, d.ez - .002)) @ Matrix.Scale(1.06, 4)
def mblend(A_, B_, u): l, q, k = A_.decompose(); l2, q2, k2 = B_.decompose(); return Matrix.LocRotScale(l.lerp(l2, u), q.slerp(q2, u), k.lerp(k2, u))
# ---------------------------------------------------------------- the cast (same clothes in every scene)
def george(name="ge", seed=4, hat=False, glasses=True, cap=False):
    """our engineer: red jumper, braces, round glasses, brown hair; green hat with a feather outside"""
    a = Act(Char(name, shirt="#e8452f", hair="#7a4222", hair_style="none" if hat or cap else "mop"), seed); braces(a.ch, "#3a2f6a"); tie(a.ch, "#ffc23a", bow=True)
    if hat: felt_hat(a.ch, "#3f9a4a", "#ffd23f", feather="#ffd23f")
    if cap: beret(a.ch, "#3f4fb8", "#ffd23f")
    a.sp = Specs(name + "_sp") if glasses else None
    if a.sp: a.sp.e.parent = a.ch.head; a.sp.e.location = (.004, -RY * 1.075, .002)
    return a
def neighbour(name="nb", seed=7): a = Act(Char(name, shirt="#8a5bd8", hair="#d9843a"), seed); bun(a.ch, "#d9843a"); skirt(a.ch, "#8a5bd8"); apron(a.ch, "#fff3d8"); return a
def coll1(name="c1", seed=2): a = Act(Char(name, shirt="#2f8fd8", hair="#2b2430", hair_style="none", moustache=True), seed); bowler(a.ch, "#4a3a6a", "#ffc23a"); tie(a.ch, "#ffc23a"); return a
def coll2(name="c2", seed=9): a = Act(Char(name, shirt="#3fae5a", hair="#e0a040"), seed); tie(a.ch, "#8a3a8a", bow=True); return a
def boy(name="by", seed=3): return Act(Char(name, shirt="#ffb52e", stripes="#fff3d8", hair="#5a3526", scale=.86), seed)
class Beard:
    """beard that grows: k = 0..1"""
    def __init__(s, ch, col="#7a4222"):
        s.e = _em(ch.name + "_bd"); s.e.parent = ch.head; s.e.location = (.0, -RY * .60, -RZ * .52); bm = T.bm_sphere(1, 40, 28)
        for v in bm.verts:
            x, y, z = v.co; t = max(0, -z); w = 1 - .30 * t ** 3; wv = 1 + .07 * math.sin(x * 11) * t; v.co = V((x * .165 * w, y * .085 * (1 - .2 * t) - .015, (z * .060 if z > 0 else z * .27 * wv) - (.030 * (1 - x * x) if z > 0 else 0)))
        o = T.mesh_obj(ch.name + "_bdm", bm, mv("beard", col, shade=(.62, .50, .66)), "noline"); A(s.e, o, .010); s.l = [ink_line(f"{ch.name}_bl{i}", [(x, -.092 + .10 * abs(x), -.05), (x * .92, -.090 + .10 * abs(x), -.12), (x * .8, -.078 + .10 * abs(x), -.18 + .3 * abs(x))], .0045, s.e) for i, x in enumerate((-.055, -.018, .020, .056))]
    def grow(s, k): tagv(s.e, k > .02); s.e.scale = (lerp(.55, 1, min(1, k * 2.2)), lerp(.5, 1, min(1, k * 2)), max(.05, k))
# ---------------------------------------------------------------- painted mountains (the same picture behind the workshop window and in the open)
def peaks(d, S):
    w, h = S; gradient(d, S, "#2273e2", "#3f93f0", "#7cc2f9", "#d2efff", "#e8f7ff"); h0 = h; R_ = random.Random(6)
    for cx, cy, r in ((.10, .16, .040), (.33, .10, .030), (.62, .17, .046), (.88, .09, .034), (.47, .27, .026), (.77, .28, .028)):
        for j in range(6): a = j - 2.5; q = r * (1 - .13 * abs(a)); d.ellipse((w * (cx + a * r * .55 - q), h * cy - w * q * .75, w * (cx + a * r * .55 + q), h * cy + w * q * .55), fill="#ffffff")
    def range_(y0, amp, n, rock, dark, snow, seed, sn=.55):
        r = random.Random(seed)
        for i in range(n):
            x = w * (i + .5 + r.uniform(-.25, .25)) / n; H_ = h * amp * r.uniform(.65, 1.1); b = w / n * r.uniform(.85, 1.25); top = h * y0 - H_; B = h * (y0 + .12); rd = x + b * .18
            d.polygon([(x, top), (x - b, B), (x + b, B)], fill=rock); d.polygon([(x, top), (rd - b * .1, top + H_ * .45), (rd + b * .12, top + H_ * .8), (rd, B), (x + b, B)], fill=dark)
            t = sn; L_ = [(x, top)]; m = 7
            for j in range(m + 1): u = -1 + 2 * j / m; yy = top + H_ * t * (abs(u) * .9 + (.22 if j % 2 else .02) + .12); xx = x + u * b * (yy - top) / (B - top) if j in (0, m) else x + u * b * t * .72; L_.append((xx, yy))
            d.polygon(L_, fill=snow); d.polygon([(x, top)] + [(px, py) for px, py in L_[1:] if px > x + b * .02] , fill="#c9dcf6")
    range_(.66, .40, 7, "#8fa8d8", "#7a92c8", "#ffffff", 3, .62); range_(.74, .30, 9, "#6f8cc4", "#5b76b2", "#f6fbff", 8, .46)
    for y0, amp, c, sd in ((.745, .035, "#4f9a8a", 1), (.80, .030, "#4aa466", 2), (.87, .025, "#6cc04e", 5)):
        pts = [(0, h)] + [(w * i / 80, h * (y0 + amp * math.sin(i * .19 + sd) + amp * .5 * math.sin(i * .43 + sd * 2))) for i in range(81)] + [(w, h)]; d.polygon(pts, fill=c)
        if sd < 5:
            for i in range(150): x = R_.uniform(0, w); i_ = x / w * 80; y = h * (y0 + amp * math.sin(i_ * .19 + sd) + amp * .5 * math.sin(i_ * .43 + sd * 2)) + 6; q = R_.uniform(9, 17) * h / 1400; d.polygon([(x, y - q * 2.6), (x - q * .8, y), (x + q * .8, y)], fill="#2f7a5e" if sd == 1 else "#2f8a4e")
def peaks_tex(): return tex("vc_peaks", (3600, 2000), peaks)
def meadow(d, S, base="#6cc04a", seed=3):
    R_ = random.Random(seed); d.rectangle((0, 0, *S), fill=base)
    for i in range(900):
        x, y, r = R_.uniform(0, S[0]), R_.uniform(0, S[1]), R_.uniform(8, 17); c = R_.choice(("#7ccc52", "#60b444", "#86d45c", "#58a840"))
        for ox in (-S[0], 0, S[0]):
            for oy in (-S[1], 0, S[1]): d.polygon([(x + ox - r * .28, y + oy), (x + ox + r * .1, y + oy - r * 1.5), (x + ox + r * .38, y + oy)], fill=c)
def pine(name, x, y, h=2., seed=1, ol=.016):
    e = _em(name); e.location = (x, y, 0); A(e, _cyl(name + "t", .06 * h, .30 * h, (0, 0, .13 * h), BARKM), ol * .8); pr = [(0, h)]; q = 4
    for i in range(q): z1 = h * (1 - .80 * (i + 1) / q); r = h * (.12 + .26 * (i + 1) / q); pr += [(r, z1), (r * .93, z1 - .015 * h), (r * .52, z1 + .035 * h)]
    pr.append((0, .17 * h)); o = lathe(name + "c", pr, mv("pine", "#2f9a5a", shade=(.50, .54, .74)), "noline", 26, smooth=False)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .10 * math.sin(a * 7 + seed + v.co.z * 3); v.co.x *= k; v.co.y *= k
    A(e, o, ol); return e
def chalet(name, x, y, k=1., yaw=0., wall="#b0683a", roof="#8a3f34", seed=1, flower="#ff4f6a", lit_=False):
    """wooden house: stone foot, balcony with flowers, wide roof; front to -y; about 2.6 wide, 2.6 high at k = 1"""
    e = _em(name); e.location = (x, y, 0); e.rotation_euler = (0, 0, D2(yaw)); e.scale = (k,) * 3; w, d, h = 2.4, 2.0, 1.55
    ws = T.toon("vc_chw" + wall[1:], "#ffffff", tex=P.planks("vc_chp" + wall[1:], wall, "#6a3422", 7, vertical=False, knots=False, nails=False, grain=.4, size=512), shadow=SH); st_ = T.toon("vc_chs", "#ffffff", tex=P.tiles("vc_cht", "#e6dcd6", "#a89ea6", 6, bond=.5, seed=5), shadow=SH); WP = mv("chwh", "#fff3dc"); RF = T.toon("vc_chr" + roof[1:], "#ffffff", tex=P.tiles("vc_chrt" + roof[1:], roof, "#5a2a2c", 7, bond=.5, seed=9), shadow=SH)
    bm = bmesh.new(); pr = [(-w / 2, .50), (w / 2, .50), (w / 2, h), (0, h + .72), (-w / 2, h)]; a = [bm.verts.new((px, -d / 2, pz)) for px, pz in pr]; b = [bm.verts.new((px, d / 2, pz)) for px, pz in pr]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % 5], a[(i + 1) % 5])) for i in range(5)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name + "w", bm, ws, "noline", smooth=False); T.uv_box(o, 1.2); A(e, o, .014)
    o = box(name + "s", w + .10, d + .10, .62, (0, 0, .25), st_, .02); T.uv_box(o, 1.1); A(e, o, .014)
    for sx in (-1, 1): L_ = math.hypot(w / 2 + .42, .72 * (w / 2 + .42) / (w / 2)); o = box(f"{name}r{sx}", L_, d + .9, .10, (sx * (w / 2 + .42) / 2 - sx * .01, -.05, h + .72 - .72 * (w / 2 + .42) / (w / 2) / 2 + .055), RF, .015); T.uv_box(o, 1.1); o.rotation_euler = (0, sx * math.atan(.72 / (w / 2)), 0); A(e, o, .014)
    GL_ = flatm("chgl" + str(int(lit_)), "#ffe27a" if lit_ else "#bfe6fa", 1.25 if lit_ else 1.)
    def win(nm, wx, wz, ww=.36, wh=.40):
        A(e, box(nm + "f", ww + .10, .06, wh + .10, (wx, -d / 2 - .025, wz), WP, .01), .009); q = box(nm + "g", ww, .02, wh, (wx, -d / 2 - .062, wz), GL_); q.parent = e; q.visible_shadow = False; A(e, box(nm + "v", .035, .03, wh, (wx, -d / 2 - .075, wz), WP), 0)
        for sx in (-1, 1): A(e, box(f"{nm}s{sx}", .14, .05, wh + .06, (wx + sx * (ww / 2 + .135), -d / 2 - .030, wz), mv("shut", "#3fa06a"), .01), .008)
    win(name + "a", -.62, 1.10); win(name + "b", .62, 1.10); win(name + "c", 0, 1.72, .32, .34); A(e, box(name + "d", .40, .07, .78, (0, -d / 2 - .08, .39), mv("chdoor", "#7a3a2a"), .015), .010); A(e, E_(name + "dk", (.022,) * 3, (.13, -d / 2 - .13, .40), GLD, e, .005), 0)
    A(e, box(name + "bl", w * .92, .30, .06, (0, -d / 2 - .19, .80), WOODP, .01), .010); tubes(name + "br", [[V((-w * .44, -d / 2 - .31, 1.02)), V((w * .44, -d / 2 - .31, 1.02))]] + [[V((w * .44 * (-1 + 2 * i / 8), -d / 2 - .31, .80)), V((w * .44 * (-1 + 2 * i / 8), -d / 2 - .31, 1.02))] for i in range(9)], .020, WP, .007, e, 8)
    R_ = random.Random(seed); fl = puffball(name + "fl", [(-w * .42 + w * .84 * i / 13, -d / 2 - .36, .90 + .03 * (i % 2), .085) for i in range(14)], mv("chleaf", "#4aa84a"), .009, 1., 12); fl.parent = e; [E_(f"{name}fw{i}", (.040, .036, .040), (-w * .42 + w * .84 * (i + .5) / 13, -d / 2 - .44, .945 + .02 * (i % 3)), mv("fl" + flower[1:], flower), e, .005, seg=12, rings=8) for i in range(13)]
    ch_ = box(name + "ch", .26, .26, .62, (.62, .30, h + .72), st_, .01); A(e, ch_, .012); A(e, box(name + "cc", .36, .36, .08, (.62, .30, h + 1.05), mv("chc", "#b8aeb4"), .01), .010); return e
# ---------------------------------------------------------------- wipes: something big sweeps past the lens and hides a change of place
def cam_frame(f, u, D=1.0):
    """matrix of a card right in front of the lens"""
    return cam.matrix_world @ Matrix.Translation((0, 0, -D))
class LeafWipe:
    """a burdock bush rushes past the lens from right to left. set(u) after cams(): u 0 = still outside right, .5 = everything covered, 1 = gone left"""
    def __init__(s, me, name="lw", D=.62):
        s.D = D; e = s.e = _em(name); R_ = random.Random(5); parts = []; s.h = D * 2; col = [(-1, .30), (-.55, .42), (0, .46), (.55, .42), (1, .30)]
        for i in range(7):
            for j in range(9): x, y = (i - 3) * .135 + R_.uniform(-.02, .02), (j - 4) * .135 + R_.uniform(-.02, .02); parts.append((x, y, -.02 * ((i + j) % 3), .125 + .02 * ((i * j) % 3)))
        o = puffball(name + "p", parts, BUSHM2, .006, 2.2, 14); o.parent = e; o.visible_shadow = False
        for q in o.children: q.visible_shadow = False
        for i in range(16): b = inst(f"{name}b{i}", me, .030 + .008 * (i % 3), (R_.uniform(-.40, .40), R_.uniform(-.50, .50), .185)); b.parent = e; b.rotation_euler = (i, i * 2, 0); b.visible_shadow = False
    def set(s, u):
        on = 0 < u < 1; tagv(s.e, on)
        if on: h = s.D * 12 / cam.data.lens if False else 1.; bpy.context.view_layer.update(); fov = cam.data.angle; k = s.D * math.tan(fov / 2) / .52; s.e.matrix_world = cam.matrix_world @ Matrix.Translation((lerp(1.02, -1.02, u) * k, 0, -s.D)) @ Matrix.Rotation(lerp(.12, -.12, u), 4, "Z") @ Matrix.Scale(k, 4)
class Flash:
    """glow card right in front of the lens; set(g) after the camera: 0 = off, 1 = nearly covers everything"""
    def __init__(s, col="#ffe9a0", name="flash"): s.m = flatm(name, col, 1.15, .5); s.o = box(name, 1, .001, 1, ZERO, s.m); s.o.visible_shadow = False; s.mx = next(n for n in s.m.node_tree.nodes if n.bl_idname == "ShaderNodeMixShader"); hide(s.o, True)
    def set(s, g):
        hide(s.o, g <= .002)
        if g > .002: bpy.context.view_layer.update(); D_ = .11; h_ = 2 * D_ * math.tan(cam.data.angle / 2) * 1.3; s.mx.inputs[0].default_value = .85 * g; s.o.matrix_world = cam.matrix_world @ Matrix.Translation((0, 0, -D_)) @ Matrix.Rotation(math.pi / 2, 4, "X") @ Matrix.Diagonal((h_, 1, h_, 1))
class Eyes:
    """a pair of comic eyes for things: at(M) or parent; pose(open 0..1, look, brow None | sad | angry | up)"""
    def __init__(s, name, r=.06, gap=1.05, par=None):
        e = s.e = _em(name); e.parent = par; s.r = r; s.op = []; s.br = []
        for x in (-1, 1):
            o = _em(f"{name}o{x}"); o.parent = e; o.location = (x * r * gap, 0, 0); E_(f"{name}w{x}", (r, r * .55, r * 1.2), ZERO, EWH, o, r * .13, seg=26, rings=18); p = _em(f"{name}p{x}"); p.parent = o; q = T.ell(f"{name}q{x}", (r * .56, r * .22, r * .70), (0, -r * .46, 0), EYEB, c="noline", seg=20, rings=12); q.parent = p; q.visible_shadow = False; g = T.ell(f"{name}g{x}", (r * .20, r * .07, r * .20), (-r * .18, -r * .68, r * .26), GLW, c="noline", seg=10, rings=8); g.parent = p; g.visible_shadow = False
            w = _em(f"{name}b{x}"); w.parent = e; ink_line(f"{name}l{x}", [(u * r, 0, v * r) for u, v in arcp(0, -.5, .95, .60, 25, 155)], r * .17, w); s.op.append((o, p)); s.br.append((w, x))
    def pose(s, k=1., look=(0, 0), brow=None, wide=1.):
        tagv(s.e, k > .03)
        if k <= .03: return
        for o, p in s.op: o.scale = (wide, 1, max(.06, k) * wide); p.location = (s.r * .32 * look[0], 0, s.r * .36 * look[1])
        for w, x in s.br: tagv(w, brow is not None); bz, ba = dict(sad=(1.75, -.40), angry=(1.35, .42), up=(1.95, -.10)).get(brow, (1.6, 0)); w.location = (x * s.r * 1.05, -s.r * .45, s.r * (bz + (k - 1) * .8 + (wide - 1))); w.rotation_euler = (0, -x * ba, 0)
def clothpaint(name, base, dark, light_, extra=None):
    """cloth with long painted folds; extra(d, S) draws buttons, seams ..."""
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=base); R_ = random.Random(name)
        for i in range(11):
            x = w * (i + .5) / 11 + R_.uniform(-18, 18); a, k = R_.uniform(16, 34), R_.uniform(.7, 1.3); q = [(x + a * math.sin(j * .30 * k + i), h * j / 24) for j in range(25)]; wd = R_.uniform(16, 40); d.polygon([(px - wd * math.sin(math.pi * (j + 1) / 26), py) for j, (px, py) in enumerate(q)] + [(px, py) for px, py in q[::-1]], fill=dark if i % 2 else light_)
        if extra: extra(d, S)
    return tex("vc_cl_" + name, (700, 1100), fn)
class ClothWipe:
    """a big cloth is pulled across the lens and hides a change of place. set(u, ang) after the camera: u 0 = still outside, .4 .. .6 everything covered, 1 = gone; ang 0 = falls down, 90 = to the right, 180 = up"""
    def __init__(s, name, path, D=.5, nx=18, ny=24):
        s.D = D; s.g = [(-1 + 2 * i / nx, -1 + 2 * j / ny) for j in range(ny + 1) for i in range(nx + 1)]; F_ = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
        s.f = Dyn(name, len(s.g), F_, emit_tex(name + "_m", path)); me = s.f.o.data; uv = me.uv_layers.new().data
        for l in me.loops: a, b = s.g[l.vertex_index]; uv[l.index].uv = (a / 2 + .5, b / 2 + .5)
        s.f.o.visible_shadow = False; r = [i for i in range(nx + 1)] + [j * (nx + 1) + nx for j in range(1, ny + 1)] + [ny * (nx + 1) + i for i in range(nx - 1, -1, -1)] + [j * (nx + 1) for j in range(ny - 1, -1, -1)]; s.r = r; s.t = Tube(name + "_r", len(r), .0032, INKM, .0001, 6)
    def set(s, u, ang=0.):
        on = 0 < u < 1; hide(s.f.o, not on); s.t.set([(0, 0, 0)] * len(s.r), on); hide(s.t.b.o, True)
        if not on: return
        bpy.context.view_layer.update(); M = cam.matrix_world; h = s.D * math.tan(cam.data.angle / 2); off = lerp(2.75, -2.75, u); c, n = math.cos(D2(ang)), math.sin(D2(ang)); co = []
        for a, b in s.g: x = a * 1.5 + .05 * math.sin(b * 6 + u * 9); y = b * 1.5 + off + .09 * math.sin(a * 5 + u * 10) + .04 * math.sin(a * 11 - u * 6); co.append(tuple(M @ V(((x * c - y * n) * h, (x * n + y * c) * h, -s.D + .05 * h * math.sin(a * 7 + b * 2 + u * 8)))))
        s.f.set(co); s.t.set([co[i] for i in s.r]); hide(s.t.b.o, True)
def trousers_tex(): return clothpaint("trou", "#3f63c8", "#3350ac", "#5078dc", lambda d, S: ([d.line((x, 0, x, S[1]), fill="#ffc23a", width=5) for x in (330, 348)], d.rounded_rectangle((430, 420, 610, 640), 18, fill="#4a70d4", outline="#ffc23a", width=5)))
def velvet_tex(): return clothpaint("velv", "#c8286a", "#a01c58", "#e2488a")
def coat_tex(): return clothpaint("coat", "#f6f8ff", "#dde2f6", "#ffffff", lambda d, S: ([d.ellipse((330, y, 372, y + 42), fill="#5a78d8", outline="#33243a", width=6) for y in (180, 400, 620, 840)], d.line((300, 0, 300, S[1]), fill="#33243a", width=6), d.rounded_rectangle((450, 500, 640, 720), 20, fill="#eef2ff", outline="#33243a", width=6)))
BUSHM2 = T.toon("vc_bush", "#ffffff", tex=leafpaint("vcb", "#4aa03c"), shadow=(.48, .54, .76)); BUSHM3 = T.toon("vc_bush3", "#ffffff", tex=leafpaint("vcc", "#78b83c"), shadow=(.50, .54, .74))
def nightsky(d, S, cs=("#0c1238", "#121a4a", "#1a2460", "#1c2664", "#1c2664")):
    """the same stars over the moon and over the village"""
    w, h = S; gradient(d, S, *cs); R_ = random.Random(12)
    for i in range(330):
        x, y, r = R_.uniform(0, w), R_.uniform(0, h * .92), R_.choice((2.2, 3, 3, 4.2, 5.5)); r *= max(.35, 1 - y / h * .8); c = R_.choice(("#ffffff", "#fff2b8", "#cfe0ff")); d.ellipse((x - r, y - r, x + r, y + r), fill=c)
        if r > 4: d.polygon([(x - r * 3, y), (x, y - r * .5), (x + r * 3, y), (x, y + r * .5)], fill=c); d.polygon([(x, y - r * 3), (x + r * .5, y), (x, y + r * 3), (x - r * .5, y)], fill=c)
SKYP = dict(w=30, h=56, loc=(0, 14, 24)); UP0, UP1 = V((0, -4.6, 1.5)), V((0, 14, 23.7))          # picture plane and the look up into the stars where one place becomes the other
# ---------------------------------------------------------------- camera
def gpos(f, K_):
    """smooth curve through knots (frame, place, look, fov)"""
    n = len(K_); X = [k[0] for k in K_]; Y = [list(k[1]) + list(k[2]) + [k[3]] for k in K_]; f = clamp(f, X[0], X[-1]) if n > 1 else f; i = max(0, min(n - 2, next((j for j in range(n - 1) if f < X[j + 1]), n - 2))); tg = lambda j, c: ((Y[1][c] - Y[0][c]) / (X[1] - X[0]) if j == 0 else (Y[-1][c] - Y[-2][c]) / (X[-1] - X[-2]) if j == n - 1 else (Y[j + 1][c] - Y[j - 1][c]) / (X[j + 1] - X[j - 1])); h = X[i + 1] - X[i]; u = (f - X[i]) / h; tg0 = tg
    def tg(j, c):          # no overshoot after a fast move
        t = tg0(j, c)
        if 0 < j < n - 1: a, b = (Y[j][c] - Y[j - 1][c]) / (X[j] - X[j - 1]), (Y[j + 1][c] - Y[j][c]) / (X[j + 1] - X[j]); m = 2.5 * min(abs(a), abs(b)); t = clamp(t, -m, m) if a * b > 0 else 0.
        return t
    return [(2 * u ** 3 - 3 * u * u + 1) * Y[i][c] + (u ** 3 - 2 * u * u + u) * h * tg(i, c) + (3 * u * u - 2 * u ** 3) * Y[i + 1][c] + (u ** 3 - u * u) * h * tg(i + 1, c) for c in range(7)]
def glide(f, K_, roll=0., fstop=7, focus=(0, 0, 0)):
    """one camera that never stops"""
    v = gpos(f, K_); cams(f, [(f - 1, 0, f + 1, v[:3], v[3:6], v[6], v[:3], v[3:6], v[6], roll, fstop, focus, 0)])
def look_at(a, p):
    """(head_yaw, head_nod) that turn the face of Act a toward world point p"""
    h = V((a.x, a.y, a.z + 1.155 * a.ch.scale)); d = V(p) - h; w = math.atan2(d.x, -d.y) - a.yaw; w = (w + math.pi) % math.tau - math.pi; return clamp(w, -1.0, 1.0), clamp(-math.atan2(d.z, d.xy.length), -.5, .5)
KNEEL = ((.085, -.13, .30), (-.085, .27, .315))     # with z = -.30: one foot in front, one knee on the floor
def starset(n, name="st", col="#fff0a0"): L = [star(f"{name}{i}", col) for i in range(n)]; [_hull(o, .12, taper=0) for o in L]; [setattr(o, "visible_shadow", False) for o in L]; return L
def burst(ST, f, t0, c, r0=.3, r1=.6, s=.09, life=16, up=0, top=2.):
    """ring of stars popping out round c; call hide_all(ST) first"""
    for i, o in enumerate(ST):
        u = (f - t0 - i % 3) / life; a = math.tau * (i + .3) / len(ST); q = r0 + (r1 - r0) * eo(max(0, u), 2)
        if 0 < u < 1 and math.sin(a) < top: o.location = V(c) + V((q * math.cos(a), -.05, q * math.sin(a) + up * u)); show(o, s * math.sin(math.pi * u)); o.rotation_euler = (0, u * 1.2 + i, 0)
def reset(L): [show(o, 0) for o in L]
def fade(f, a, b): return ss((f - a) / (b - a))
def damp(n, k=5., w=.9): return math.exp(-n / k) * math.sin(n * w) if n >= 0 else 0.
