# Spring Short in the Blender look: the walking spring (a real helix that goes end over end), the cast, the dog, small helpers. Import after setting BLIGHT (day | golden | interior | sea | xmas | shop).
import os, sys, importlib.util as _iu
_H0 = os.path.dirname(os.path.abspath(__file__)); _mine = sys.modules.get("kit"); sys.path.insert(0, os.path.join(_H0, "..", "barber3d"))
if len(sys.argv) > 2: os.environ['BSCALE'] = sys.argv[3] if len(sys.argv) > 3 else '1.0'      # the engine reads it while loading
import look as _LK2
_LK2.PRESETS["sea"] = dict(top="#1d64d8", mid="#4f97ec", hor="#bfe0fb", gnd="#6d7a94", sun=(.50, .72, -.60), col="#fff0d6", tint=(1.03, 1.0, .93), k=1.0)
_LK2.PRESETS["shop"] = dict(top="#4a7ad8", mid="#8fb8f0", hor="#ffe6d0", gnd="#b08a8a", sun=(-.45, .74, -.58), col="#fff4e0", tint=(1.04, .99, .95), k=1.0)
_LK2.PRESETS["xmas"] = dict(top="#16245e", mid="#2f3f9a", hor="#6a62c0", gnd="#2a2850", sun=(.46, .74, -.62), col="#ffe0b0", tint=(1.09, .97, .83), k=1.0)
_sp2 = _iu.spec_from_file_location("coinkit", os.path.join(_H0, "..", "coins3d", "kit.py")); CK = _iu.module_from_spec(_sp2); sys.modules["coinkit"] = CK; _sp2.loader.exec_module(CK)      # the coin Short's kit: engine, pc2 helpers, stars, burst, glow, run2
globals().update({k: v for k, v in vars(CK).items() if not k.startswith("__") and k not in ("_H", "_me", "_sp", "_iu")})
if _mine: sys.modules["kit"] = _mine
import numpy as np, char3d as C
from char3d import _ink_hull_mat
X90 = (math.pi / 2, 0, 0)
_tor = next(q for q in (getattr(m, '_tor', None) for m in list(sys.modules.values())) if callable(q)); _add = __import__('cast3d')._add
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def tn(n, c, sh=SH, **k): return T.toon("sl_" + n, c, shadow=sh, **k)
def mt(n, c, **k): return soft("sl_" + n, c, **{**dict(shade=(.64, .54, .76), lo=0., hi=1.2), **k})
def ttex(n, p, sh=SH, **k): return T.toon("sl_" + n, "#ffffff", tex=p, shadow=sh, **k)
def hb(name, sx, sy, sz, loc, mat, bev=.01, ol=.009, par=None, rot=None):
    """solid box with its own steady outline"""
    o = box(name, sx, sy, sz, loc, mat, bev); _hull(o, ol, taper=0) if ol else None; o.parent = par
    if rot: o.rotation_euler = rot
    return o
def wb(name, sx, sy, sz, loc, mat, uv=None, c=W):
    o = T.box(name, (sx, sy, sz), loc, mat, c=c); T.uv_box(o, uv) if uv else None; return o
def lth(name, prof, mat, loc=(0, 0, 0), ol=.008, par=None, seg=32, smooth=True, rot=None):
    o = lathe(name, prof, mat, "noline", seg, smooth=smooth); o.location = loc; o.parent = par; _hull(o, ol, taper=0) if ol else None
    if rot: o.rotation_euler = rot
    return o
def hrod(name, a, b, r, mat, ol=.006, par=None): o = tubeobj(name, [V(a), V(b)], r, mat, ol, par); return o
def tubeobj(name, pts, r, mat, ol=.006, par=None, m=10, closed=False):
    """round bar through points, ONE welded solid with its own outline"""
    def build(rad, flip):
        bm = bmesh.new(); R_ = []; n = len(pts); up = None
        for i, p in enumerate(pts):
            d = (pts[(i + 1) % n if closed else min(i + 1, n - 1)] - pts[(i - 1) % n if closed else max(i - 1, 0)]).normalized(); up = (up - d * up.dot(d)).normalized() if up and (up - d * up.dot(d)).length > 1e-3 else d.orthogonal().normalized(); q = d.cross(up)
            e = 0 if closed else (-1 if i == 0 else 1 if i == n - 1 else 0) * (rad - r); R_.append([bm.verts.new(p + d * e + (up * math.cos(math.tau * j / m) + q * math.sin(math.tau * j / m)) * rad) for j in range(m)])
        for i in range(n if closed else n - 1):
            for j in range(m): bm.faces.new((R_[i][j], R_[i][(j + 1) % m], R_[(i + 1) % n][(j + 1) % m], R_[(i + 1) % n][j]))
        if not closed: bm.faces.new(R_[0]); bm.faces.new(R_[-1])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]) if flip else None; return bm
    o = T.mesh_obj(name, build(r, False), mat, "noline"); o.data.set_sharp_from_angle(angle=.9); o.parent = par
    if ol: h = T.mesh_obj(name + "_ol", build(r + ol, True), _ink_hull_mat(), "noline"); h.parent = o; h.visible_shadow = False
    return o
def lattice(name, vs, hs, y0, y1, m, c=W):
    """window frame as ONE welded solid; vs / hs = (from, to) of each upright / cross bar"""
    X = sorted({q for b in vs for q in b}); Z = sorted({q for b in hs for q in b}); n, k = len(X) - 1, len(Z) - 1; bm = bmesh.new(); G = {}
    def v(i, j, y):
        if (i, j, y) not in G: G[(i, j, y)] = bm.verts.new((X[i], (y0, y1)[y], Z[j]))
        return G[(i, j, y)]
    on = lambda i, j: 0 <= i < n and 0 <= j < k and (any(a <= X[i] and X[i + 1] <= b for a, b in vs) or any(a <= Z[j] and Z[j + 1] <= b for a, b in hs))
    for i in range(n):
        for j in range(k):
            if not on(i, j): continue
            bm.faces.new((v(i, j, 0), v(i + 1, j, 0), v(i + 1, j + 1, 0), v(i, j + 1, 0))); bm.faces.new((v(i, j, 1), v(i, j + 1, 1), v(i + 1, j + 1, 1), v(i + 1, j, 1)))
            for a, b, o in (((i, j), (i + 1, j), (i, j - 1)), ((i + 1, j), (i + 1, j + 1), (i + 1, j)), ((i + 1, j + 1), (i, j + 1), (i, j + 1)), ((i, j + 1), (i, j), (i - 1, j))):
                if not on(*o): bm.faces.new((v(*a, 0), v(*a, 1), v(*b, 1), v(*b, 0)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return T.mesh_obj(name, bm, m, c, smooth=False)
def grad(d, S, *cs):
    """vertical colour run over a picture"""
    cs = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in cs]; w, h = S; n = len(cs) - 1
    for y in range(0, h, 2): u = y / h * n; i = min(n - 1, int(u)); d.rectangle((0, y, w, y + 2), fill=tuple(int(lerp(a, b, u - i)) for a, b in zip(cs[i], cs[i + 1])))
# ================================================================ THE SPRING
COIL = soft("sl_coil", "#e3ecfa", shade=(.56, .60, .86), lo=0., hi=1.15, gloss=.8); COILI = soft("sl_coili", "#7f97cf", shade=(.58, .56, .84), lo=0., hi=1.2)
RUSTY = soft("sl_coild", "#aab3c6", shade=(.56, .58, .80), lo=0., hi=1.25); RUSTI = soft("sl_coildi", "#6c7796", shade=(.58, .56, .80), lo=0., hi=1.2)
class Spring:
    """real helix of N turns, one mesh with its own outline, reshaped every frame; the turn count never changes.
    Everything goes through curve(P, T, B): centre line, disc normals, sideways vectors for each ring of the wire.
      walk(f, G, t0, per)   end over end over the ground points G
      stack(p) free(M) arc(a, b) pull(a, b)   standing, thrown, hanging between two hands, pulled long
    R radius, ra / rr half height / half width of the wire, p0 pitch when the coils lie on each other"""
    def __init__(s, name="sp", N=11, R=.165, ra=.0125, rr=.021, mat=None, ol=.0062, seg=36, m=10):
        s.X = None; s.N, s.R, s.ra, s.rr, s.ol = N, R, ra, rr, ol; s.p0 = 2 * ra + 1.15 * ol; s.h = s.p0 * N; s.S = seg; n = s.n = N * seg + 1; s.k = np.arange(n) / seg; s.M = m; s.o = []
        a = math.tau * (np.arange(m) + .5) / m; sg = lambda q: np.sign(q) * np.abs(q) ** .72; s.ca, s.sa = sg(np.cos(a)), sg(np.sin(a)); F = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)] + [tuple(range(m))[::-1], tuple((n - 1) * m + j for j in range(m))]
        e = np.minimum(s.k * seg, (n - 1) - s.k * seg); s.end = np.sqrt(np.clip(1 - (1 - np.clip(e / 3, 0, 1)) ** 2, .05, 1))
        mi = np.array([int(s.ca[j] + s.ca[(j + 1) % m] < -1.0) for i in range(n - 1) for j in range(m)] + [0, 0], "i4"); mats = mat or (COIL, COILI)
        for nm, ff, mm in ((name, F, mats), (name + "_ol", [q[::-1] for q in F], (_ink_hull_mat(),))):
            me = bpy.data.meshes.new(nm); me.from_pydata([(0, 0, 0)] * (n * m), [], ff); [me.materials.append(q) for q in mm]; me.shade_smooth(); o = bpy.data.objects.new(nm, me); T.link(o, "noline"); s.o.append(o)
        s.o[0].data.polygons.foreach_set("material_index", mi); s.o[1].visible_shadow = False; s.flip = None; s.stack((0, 0, -30)); vol = sum(p.normal.dot(p.center - V((0, 0, -30))) for p in s.o[0].data.polygons)
        if s._sign() < 0: [o.data.flip_normals() for o in s.o]
    def _sign(s):
        p = s.o[0].data.polygons[s.M * (s.S // 2)]; ring_ = s.o[0].data.vertices; i = s.S // 2; c = sum((ring_[i * s.M + j].co for j in range(s.M)), V()) / s.M; return p.normal.dot(p.center - c)
    def curve(s, P, Tn, B, th0=math.pi / 2, k=1.):
        """P, Tn, B arrays (n, 3) (or broadcastable); k = size"""
        P = np.asarray(P, float); Tn = np.broadcast_to(np.asarray(Tn, float), P.shape); B = np.broadcast_to(np.asarray(B, float), P.shape)
        if s.X is not None: m3 = np.array(s.X.to_3x3()); P, Tn, B = P @ m3.T + np.array(s.X.translation), Tn @ m3.T, B @ m3.T              # everything on a tilted board
        Tn = Tn / np.linalg.norm(Tn, axis=1, keepdims=True); N_ = np.cross(B, Tn); N_ /= np.maximum(np.linalg.norm(N_, axis=1, keepdims=True), 1e-9); B = np.cross(Tn, N_)
        th = th0 + math.tau * s.k; rad = np.cos(th)[:, None] * N_ + np.sin(th)[:, None] * B; c = P + s.R * k * rad; s.c = c; tw = -np.sin(th)[:, None] * N_ + np.cos(th)[:, None] * B; tw = np.gradient(c, axis=0); tw /= np.maximum(np.linalg.norm(tw, axis=1, keepdims=True), 1e-9)
        ax = np.cross(tw, rad); ax /= np.maximum(np.linalg.norm(ax, axis=1, keepdims=True), 1e-9); rd = np.cross(ax, tw)           # cross-section square to the wire itself, so a pulled-out spring keeps its thickness
        e = s.end[:, None, None]
        for o, g in zip(s.o, (0, s.ol)): co = c[:, None] + (rd[:, None] * s.ca[None, :, None] * (s.rr + g) + ax[:, None] * s.sa[None, :, None] * (s.ra + g)) * e * k; o.data.vertices.foreach_set("co", co.astype("f4").ravel()); o.data.update()
        s.P = P; s.k_ = k
    def hide(s): s.stack((0, 0, -30))
    def on(s, v): [setattr(o, "hide_render", not v) for o in s.o]
    def at(s, k): """centre line at turn k (0..N)"""; return V(s.P[int(clamp(k / s.N) * (s.n - 1))])
    def tip(s, end=1): return V(s.c[-1 if end else 0])
    # ---- the one general shape: b coils lying on G, m coils in an arch that ends at angle e, the rest lying on G2
    def bend(s, G, b, m, e, fwd, end, G2=None, yb=None, open_=1.):
        """G ground point under the lower stack, fwd = unit way in the ground, e = angle of the far end (0 up, pi turned over), end = its place (V)"""
        N, p, z0 = s.N, s.p0, s.ra + .002; up = np.array((0, 0, 1.)); fw = np.array(fwd, float); side = np.cross(up, fw); K = s.k; G = np.array(G, float); P = np.zeros((s.n, 3)); Tn = np.zeros((s.n, 3)); i0 = K <= b + 1e-9
        P[i0] = G + up * (z0 + p * K[i0])[:, None]; Tn[i0] = up; A = G + up * (z0 + p * b); E = np.array(end, float); i1 = (~i0) & (K <= b + m + 1e-9)
        if m > 1e-3:
            de = fw * math.sin(e) + up * math.cos(e); ch = np.linalg.norm(E - A); a = max(abs(e), 1e-3); L = ch * a / (2 * math.sin(min(a, math.pi) / 2)) if a > .02 else ch; h = 4 / 3 * math.tan(a / 4) * L / a if a > .02 else L / 3; dz = A[2] - E[2]; q = clamp((a - 1.2) / 1.9)
            Q = [A, A + up * (h + .30 * max(0, -dz) * q), E - de * (h + .30 * max(0, dz) * q), E]; t = np.linspace(0, 1, 121)[:, None]; bz = (1 - t) ** 3 * Q[0] + 3 * t * (1 - t) ** 2 * Q[1] + 3 * t * t * (1 - t) * Q[2] + t ** 3 * Q[3]; ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(bz, axis=0), axis=1))]; LL = ln[-1]
            u = (K[i1] - b) / m; s0 = min(1., p * m / max(LL, 1e-6)); g = lambda x: s0 * x + (1 - s0) * (x * x * (3 - 2 * x) * .75 + .25 * x); w = g(u) * LL; P[i1] = np.stack([np.interp(w, ln, bz[:, i]) for i in range(3)], 1)
            d = np.gradient(bz, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); Tn[i1] = np.stack([np.interp(w, ln, d[:, i]) for i in range(3)], 1)
        i2 = K > b + m + 1e-9
        if i2.any():
            if G2 is not None: P[i2] = np.array(G2, float) + up * (z0 + p * (N - K[i2]))[:, None]; Tn[i2] = -up
            else: P[i2] = E; Tn[i2] = -up
        s.curve(P, Tn, side[None])
    def stack(s, p, sq=1., yaw=0., top=V((0, 0, 0)), k=1.):
        """standing coil on ground point p; sq > 1 pulls it up, top = sideways lean of the upper end"""
        u = s.k / s.N; z = (s.ra + .002 + s.p0 * s.k * sq) * k; q = u * u; P = np.stack([p[0] + top[0] * q, p[1] + top[1] * q, p[2] + z], 1); Tn = np.stack([2 * u * top[0] / (s.h * sq * k), 2 * u * top[1] / (s.h * sq * k), np.ones(s.n)], 1); a = D2(yaw); s.curve(P, Tn, np.array([(-math.sin(a), math.cos(a), 0)]), k=k)
    def free(s, M, st=1., bend=0., k=1.):
        """thrown: M = place and turn of its middle, st = stretch, bend = curl of the whole tube (radians)"""
        L = s.h * st * k; u = s.k / s.N - .5; a = bend * u; x = L / bend * (1 - np.cos(a)) if abs(bend) > .02 else 0 * u; z = L / bend * np.sin(a) if abs(bend) > .02 else L * u; m3 = np.array(M.to_3x3()); P = np.stack([x - (L / bend * (1 - math.cos(bend / 2)) * .5 if abs(bend) > .02 else 0), 0 * u, z], 1) @ m3.T + np.array(M.translation); s.curve(P, np.stack([np.sin(a), 0 * u, np.cos(a)], 1) @ m3.T, (m3 @ np.array((0, 1., 0)))[None], k=k)
    def arc(s, a, b, da=(0, 0, 1), db=(0, 0, -1), h=.3, side=None, k=1., even=.0):
        """held at both ends: leaves a along da, arrives at b along db; h = size of the bow"""
        a, b, da, db = (np.array(q, float) for q in (a, b, V(da).normalized(), V(db).normalized())); Q = [a, a + da * h, b - db * h, b]; t = np.linspace(0, 1, 121)[:, None]; bz = (1 - t) ** 3 * Q[0] + 3 * t * (1 - t) ** 2 * Q[1] + 3 * t * t * (1 - t) * Q[2] + t ** 3 * Q[3]; ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(bz, axis=0), axis=1))]; u = s.k / s.N; w = (u * even + (1 - even) * (u * u * (3 - 2 * u) * .6 + .4 * u)) * ln[-1]
        d = np.gradient(bz, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); P = np.stack([np.interp(w, ln, bz[:, i]) for i in range(3)], 1); Tn = np.stack([np.interp(w, ln, d[:, i]) for i in range(3)], 1); sd = np.array(side, float) if side is not None else np.cross(b - a, (0, 0, 1.)); sd = sd if np.linalg.norm(sd) > 1e-3 else np.array((0, 1., 0)); s.curve(P, Tn, (sd / np.linalg.norm(sd))[None], k=k)
    def pull(s, a, b, sag=.0, k=1., wob=0., ph=0.):
        """pulled long from a to b with a little sag; wob = a wave running along"""
        a, b = V(a), V(b); d = b - a; L = d.length; u = np.arange(s.n) / (s.n - 1); P = np.array(a)[None] + np.array(d)[None] * u[:, None]; P[:, 2] += -sag * 4 * u * (1 - u) + wob * np.sin(math.pi * u) * np.sin(u * 9 - ph); Tn = np.gradient(P, axis=0); h = V((-d.y, d.x, 0)).normalized() if d.xy.length > 1e-4 else V((0, 1, 0)); s.curve(P, Tn, np.array(h)[None], k=k)
    # ---- the walk
    def walk(s, f, G, t0, per=15, m=7.5, sw=.5, start=0., stop=True, w0=None):
        """goes end over end: G = ground points, lies still on G[0] until t0; every step lasts per frames (number or list), its first part sw the free end swings over, then the coils pour across.
        start = turn-over angle of the very first lift (0). After the last point it stands up and settles. Returns (index of the step, part of it 0..1)"""
        G = [V(g) for g in G]; K = len(G) - 1; pr = per if isinstance(per, (list, tuple)) else [per] * K; T0 = [t0]
        for q in pr: T0.append(T0[-1] + q)
        z0 = s.ra + .002; N, p = s.N, s.p0
        if f <= t0: s.stack(G[0], yaw=s._yaw(G, 0)); return 0, 0.
        if f >= T0[K]:                                       # last tail comes over and lies down on top
            u = (f - T0[K]) / (pr[-1] * .62)
            if u >= 1: n = f - T0[K] - pr[-1] * .62; s.stack(G[K], 1 + .16 * math.exp(-n / 4.) * math.cos(n * 1.0) - .16 * math.exp(-n / 2.), yaw=s._yaw(G, K - 1)); return K, 1.
            e = -math.pi * (1 - ss(u) * .55 - .45 * u) ; mm = m * (1 - u ** 2.2); s._swing(G, K, e, mm, K); return K, u
        j = max(i for i in range(K) if f >= T0[i]); u = (f - T0[j]) / pr[j]
        if u < sw:
            v = u / sw
            if j == 0: q = ss(v * .5) * 2 if v < 1 else 1; e = math.pi * (.35 * v + .65 * v * v * (3 - 2 * v)); mm = m * min(1, .12 + 1.2 * v) if v > 0 else 0; s._swing(G, 0, e, mm, K); return j, u
            e = -math.pi + math.tau * (.62 * v + .38 * v * v * (3 - 2 * v)); s._swing(G, j, e, m, K); return j, u
        v = (u - sw) / (1 - sw); v = .7 * v + .3 * ss(v); a = (N - m) * (1 - v); g, h = G[j], G[j + 1]; fw = V((h.x - g.x, h.y - g.y, 0)).normalized(); s.bend(g, a, m, math.pi, fw, h + V((0, 0, z0 + p * (N - m - a))), h); return j, u
    def _yaw(s, G, j): j = min(max(j, 0), len(G) - 2); d = G[j + 1] - G[j]; return math.degrees(math.atan2(d.y, d.x))
    def _swing(s, G, j, e, m, K):
        """standing on G[j], free end on its way from G[j-1] over the top to G[j+1]"""
        z0 = s.ra + .002; b = s.N - m; g = G[j]; bk = G[j - 1] if j else g - (G[1] - g); fr = G[j + 1] if j < K else g + (g - G[j - 1]); w = ss((e / math.pi + 1) / 2); f0, f1 = V((g.x - bk.x, g.y - bk.y, 0)), V((fr.x - g.x, fr.y - g.y, 0)); fw = f0.normalized().lerp(f1.normalized(), w).normalized()
        D = f0.length if e < 0 else f1.length; a = max(abs(e), 1e-3); q = m / 7.5; L = max(D * math.pi / 2 * (1 - .22 * math.cos(e / 2) ** 2) * (min(1, q) if j == K or j == 0 else 1), s.p0 * m * 1.02); x = L * (1 - math.cos(a)) / a * (1 if e > 0 else -1); z = L * math.sin(a) / a; r = clamp((a / math.pi - .25) / .75); r = r * r * (3 - 2 * r)
        tz = (bk.z if e < 0 else fr.z) + z0 - (g.z + z0 + s.p0 * b); tx = D * (1 if e > 0 else -1); x = lerp(x, tx, r); z = z + tz * r; s.bend(g, b, m, e, fw, g + V((0, 0, z0 + s.p0 * b)) + fw * x + V((0, 0, z)))
def tread(j, D=.46, H=.22, y0=0., z0=0., x=0.): """middle of step j (0 = top)"""; return V((x, y0 - D * j, z0 - H * j))
# ================================================================ sets: helpers
def xprism(name, prof, x0, x1, mat, c=W, edge=0., emat=None, riser=None):
    """solid with the side view prof (y, z) from x0 to x1; edge > 0 = coloured band of that width at both sides"""
    xs = [x0, x0 + edge, x1 - edge, x1] if edge else [x0, x1]; bm = bmesh.new(); R_ = [[bm.verts.new((x, y, z)) for y, z in prof] for x in xs]; n = len(prof); m = len(xs)
    for i in range(m - 1):
        for j in range(n): bm.faces.new((R_[i][j], R_[i + 1][j], R_[i + 1][(j + 1) % n], R_[i][(j + 1) % n])).material_index = int(edge > 0 and i != 1)
    bm.faces.new(R_[0]).material_index = int(edge > 0); bm.faces.new(R_[-1]).material_index = int(edge > 0); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); ms = [mat, emat or mat]
    if riser:                                   # upright faces get their own darker paint
        ms += list(riser); bm.normal_update()
        for f_ in bm.faces: f_.material_index += 2 * int(abs(f_.normal.y) > .7)
    return T.mesh_obj(name, bm, ms, c, smooth=False)
def framed(name, path, w, h, loc, col="#ffc23a", d=.05, yaw=0.):
    """picture in a frame that clearly stands off the wall; loc = middle of its back"""
    e = _em(name); e.location = loc; e.rotation_euler = (0, 0, D2(yaw)); hb(name + "f", w + .12, d, h + .12, (0, -d / 2 - .012, 0), mt("fr" + col[1:], col, gloss=.3), .012, .008, e); picture(name + "p", path, w, h, (0, -d - .018, 0), e); return e
def pot(name, loc, k=1., col="#ff7a4a", leaf="#2fa35a", n=9, seed=3):
    e = _em(name); e.location = loc; lth(name + "p", [(0, 0), (.10 * k, 0), (.135 * k, .17 * k), (.155 * k, .17 * k), (.155 * k, .215 * k), (0, .20 * k)], mt("pot" + col[1:], col, gloss=.2), ol=.008, par=e); R_ = random.Random(seed); m = mt("leaf" + leaf[1:], leaf, shade=(.52, .62, .72))
    for i in range(n):
        a = i * 2.4; b = R_.uniform(.25, .75); L = k * R_.uniform(.26, .40); bm = T.bm_sphere(1, 14, 10)
        for v in bm.verts: z = (v.co.z + 1) / 2; v.co = V((v.co.x * .055 * k * math.sin(math.pi * min(1, z * .85 + .12)), v.co.y * .012 * k - .30 * L * z * z, z * L))
        o = T.mesh_obj(f"{name}l{i}", bm, m, "noline"); o.parent = e; o.location = (0, 0, .17 * k); o.rotation_euler = (b, 0, a); _hull(o, .006, taper=0)
    return e
def pendant(name, loc, L, col="#e2332f", k=1.):
    e = _em(name); e.location = loc; hrod(name + "r", V((0, 0, .13 * k)), V((0, 0, L)), .009, INKT, 0, e); lth(name + "s", [(.04 * k, .15 * k), (.06 * k, .13 * k), (.21 * k, 0), (.19 * k, 0), (.05 * k, .11 * k)], mt("pend" + col[1:], col, gloss=.4), ol=.009, par=e); q = T.ell(name + "g", (.075 * k,) * 3, (0, 0, .01), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=18, rings=10); q.parent = e; q.visible_shadow = False; return e
# ================================================================ cast (same clothes in every scene)
def sleeves(ch, col, cuff=None):
    """short coloured sleeves on the upper arms, rolled up at the elbow"""
    m = mt("slv" + col[1:], col)
    for s in "LR":
        o = ch.seg["uarm" + s]
        for nm, r, z, mm in (("a", 2.05, .47, m), ("c", 2.75, .5, mt("cuf" + (cuff or col)[1:], cuff or col))):
            bm = T.bm_cyl(r, 1 if nm == "a" else .16, 14); [setattr(v.co, "z", v.co.z * .92 - .03 if nm == "a" else v.co.z + .36) for v in bm.verts]; q = T.mesh_obj(f"{ch.name}_sl{nm}{s}", bm, mm, "noline"); q.parent = o
            bm = T.bm_cyl(r + .42, 1 if nm == "a" else .20, 14); [setattr(v.co, "z", v.co.z * .92 - .03 if nm == "a" else v.co.z + .36) for v in bm.verts]; bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); q = T.mesh_obj(f"{ch.name}_so{nm}{s}", bm, _ink_hull_mat(), "noline"); q.parent = o; q.visible_shadow = False
def braces(ch, col="#c8283a"):
    fr = _tor(ch); m = mt("brc" + col[1:], col)
    for sx in (-1, 1):
        o = patch(f"{ch.name}_br{sx}", [(sx * (.066 - .004 * i) - .014, sx * (.066 - .004 * i) + .014, .165 - .042 * i) for i in range(8)], fr, .008, m, n=3); o.parent = ch.torso; _hull(o, .0035, taper=0)
        b = _cyl(f"{ch.name}_bk{sx}", .012, .010, (sx * .038, fr(sx * .038, -.12) - .012, -.125), GOLD, X90); b.parent = ch.torso; _hull(b, .003, taper=0)
def pencil_ear(ch):
    e = _em(ch.name + "_pc"); e.parent = ch.head; e.location = (RX * .93, -.03, RZ * .10); e.rotation_euler = (1.25, 0, .12); hrod(ch.name + "_pa", V((0, 0, -.12)), V((0, 0, .10)), .013, mt("pencil", "#ffc21f"), .005, e); hrod(ch.name + "_pb", V((0, 0, .10)), V((0, 0, .135)), .008, INKT, .004, e); hrod(ch.name + "_pd", V((0, 0, -.145)), V((0, 0, -.12)), .014, mt("rubber", "#ff7f9f"), .005, e)
def dress(ch, col, trim="#fff0c8", L=.27):
    """bell skirt; the legs step below it"""
    pr = [(.120, .70), (.142, .63), (.185, .50), (.222, .38), (.238, L + .045), (.243, L + .04), (.246, L), (.225, L - .002), (.10, L + .05)]; o = lathe(ch.name + "_sk", pr, [mt("dr" + col[1:], col), mt("drt" + trim[1:], trim)], "noline", 40, smooth=True); o.scale.y = .92; o.parent = ch.root
    for p in o.data.polygons: p.material_index = int(p.center.z < L + .043)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .045 * math.cos(a * 9) * ss((.62 - v.co.z) / .3); v.co.x *= k; v.co.y *= k
    _hull(o, .012, taper=.3); b = lathe(ch.name + "_bl", [(.118, .672), (.142, .672), (.147, .640), (.125, .640)], mt("drb", trim), "noline", 36); b.scale.y = .92; b.parent = ch.root; _hull(b, .005, taper=0); return o
def bun(ch, col, z=1.20, k=1.):
    m = soft("bun" + ch.name, C._mix_hex(col, "#8a6a58", .18), shade=(.50, .50, .68), lo=0., hi=1.3, gloss=.2); q = T.ell(ch.name + "_bun", (.105 * k, .098 * k, .092 * k), (0, .05, RZ * z), m, c="noline", seg=24, rings=16); _add(ch, q); r = torus(ch.name + "_bur", .070 * k, .014, (0, .05, RZ * z - .070 * k), (0, 0, 0), mt("bunr", "#ffd23f"), c="noline", seg=28); _add(ch, r, .005)
def richard(name="ri", seed=4): a = Act(Char(name, shirt="#3f9be6", hair="#7a4526"), seed); braces(a.ch); sleeves(a.ch, "#3f9be6", "#cfe6ff"); pencil_ear(a.ch); return a
def betty(name="be", seed=8): a = Act(Char(name, shirt="#22a35a", hair="#c2502a"), seed); bun(a.ch, "#c2502a"); dress(a.ch, "#22a35a"); return a
class SAct(Act):
    """Act for a smaller character: world targets land where they are meant"""
    def loc(s, p): return tuple(V(Act.loc(s, p)) / s.ch.scale)
def kid(name="kd", seed=3): return SAct(Char(name, shirt="#ff5a3d", hair="#3a2a30", scale=.86), seed)
def shopper(i, name=None):
    """seven customers in winter clothes"""
    sh, hr, hat, h1, h2, mo = (("#e2466a", "#8a4a26", "felt", "#8e5bd0", "#ffd23f", 0), ("#2f7fe0", "#3a2a24", "bowl", "#4a3a62", "#ffc23a", 1), ("#ffb52e", "#c2502a", "bun", 0, 0, 0), ("#8e5bd0", "#4a3226", "cap", "#22a08f", "#fff0c8", 1), ("#22a08f", "#d9843a", "felt", "#ff7a4a", "#fff0c8", 0), ("#ff7a4a", "#2b2430", "knit", "#2f7fe0", 0, 0), ("#5ab03a", "#8d8896", "bowl", "#8a3a4a", "#ffe08a", 1))[i % 7]
    a = Act(Char(name or f"sh{i}", shirt=sh, hair=hr, hair_style="mop" if hat == "bun" else "none", moustache=bool(mo)), 5 + i * 7)
    if hat == "felt": felt_hat(a.ch, h1, h2)
    elif hat == "bowl": bowler(a.ch, h1, h2)
    elif hat == "bun": bun(a.ch, hr)
    elif hat == "cap": peak_cap(a.ch, h1, h2, "#1f5a58", brass=False)
    elif hat == "knit": shell_hat(a.ch, "knit", h1, .50, -.35, .02, 1.09); q = T.ell(a.ch.name + "_pm", (.055,) * 3, (0, .01, RZ * 1.18), WHT, c="noline", seg=16, rings=12); _add(a.ch, q)
    if hat != "bun" and i != 6: scarf2(a.ch, ("#fff0c8", "#e2332f", 0, "#ffc23a", "#8e5bd0", "#ffe04a")[i])
    return a
def scarf2(ch, col): o = lathe(ch.name + "_sf", [(.100, .185), (.128, .180), (.140, .150), (.132, .118), (.105, .112)], mt("scf" + col[1:], col), "noline", 32, smooth=True); o.scale.y = .92; o.parent = ch.torso; _hull(o, .006, taper=0); fr = _tor(ch); q = patch(ch.name + "_sg", [(.030, .080, .13), (.034, .084, .06), (.036, .084, -.01)], fr, .020, mt("scf" + col[1:], col), n=4); q.parent = ch.torso; _hull(q, .005, taper=0)
def blob(name, parts, mat, ol, par):
    """several balls melted into one outline: (centre, radii, turn)"""
    bm = bmesh.new()
    for c, r, rot in parts:
        b = T.bm_sphere(1, 28, 18); q = Euler(rot).to_matrix(); vm = {v: bm.verts.new(V(c) + q @ V((v.co.x * r[0], v.co.y * r[1], v.co.z * r[2]))) for v in b.verts}; [bm.faces.new([vm[v] for v in f_.verts]) for f_ in b.faces]; b.free()
    o = T.mesh_obj(name, bm, mat, "noline"); o.parent = par; _hull(o, ol, taper=.2); return o
class Dog:
    """small brown-and-white dog, nose to -y at yaw 0, paws on z = 0 of its root"""
    def __init__(s, n="dog", k=1.15):
        s.r = _em(n); s.r.scale = (k,) * 3; s.k = k; B_, E_, WH_ = mt("dg1", "#f0a04a"), mt("dg2", "#8a4a30"), mt("dg3", "#fff4de"); I = INKT; O = (0, 0, 0)
        s.b = _em(n + "b"); s.b.parent = s.r; blob(n + "bd", [((0, 0, 0), (.110, .20, .115), O), ((0, -.14, .03), (.115, .115, .135), O), ((0, .15, 0), (.112, .11, .115), O)], B_, .010, s.b); q = T.ell(n + "bf", (.075, .05, .10), (0, -.235, .035), WH_, c="noline", seg=18, rings=12); q.parent = s.b
        s.h = _em(n + "h"); s.h.parent = s.b; s.h.location = (0, -.22, .25); blob(n + "hd", [((0, 0, .03), (.140, .130, .130), O)], B_, .010, s.h); blob(n + "sn", [((0, -.125, -.025), (.075, .075, .058), O)], WH_, .008, s.h); q = T.ell(n + "no", (.036, .028, .026), (0, -.200, .002), I, c="noline", seg=16, rings=10); q.parent = s.h
        s.ey = []; s.ea = []
        for x in (-1, 1):
            e = _em(f"{n}e{x}"); e.parent = s.h; e.location = (x * .058, -.105, .072); a = T.ell(f"{n}ew{x}", (.036, .022, .046), (0, 0, 0), T.flat("sl_dw", "#ffffff"), c="noline", seg=18, rings=12); a.parent = e; _hull(a, .006, taper=0); p = T.ell(f"{n}ep{x}", (.018, .012, .025), (0, -.017, 0), I, c="noline", seg=14, rings=10); p.parent = e; s.ey.append((e, p))
            a = _em(f"{n}a{x}"); a.parent = s.h; a.location = (x * .115, .02, .125); blob(f"{n}er{x}", [((x * .018, 0, -.075), (.028, .058, .098), O)], E_, .008, a); s.ea.append((a, x))
        s.t = _em(n + "t"); s.t.parent = s.b; s.t.location = (0, .235, .06); blob(n + "tl", [((0, .015, .09), (.030, .030, .115), O)], E_, .008, s.t); s.L = []; s.tg = blob(n + "tn", [((0, 0, 0), (.028, .018, .045), O)], mt("tong", "#ff6f86"), .005, s.h); s.tg.location = (0, -.170, -.085)
        for i, (x, y) in enumerate(((.070, -.17), (-.070, -.17), (.070, .17), (-.070, .17))):
            l = T.mesh_obj(f"{n}l{i}", T.bm_cyl(1, 1, 14), B_, "noline"); bm = T.bm_cyl(1.26, 1, 14); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); l2 = T.mesh_obj(f"{n}L{i}", bm, _ink_hull_mat(), "noline"); l2.visible_shadow = False; l.parent = l2.parent = s.r; p = blob(f"{n}p{i}", [((0, -.014, .028), (.042, .054, .032), O)], WH_, .007, s.r); s.L.append((x, y, l, l2, p))
    def pose(s, f, x, y, z=0., yaw=0., mode="sit", ph=0., hy=0., nod=0., tilt=0., paw=None, tongue=True, wag=1., look=(0, 0), hop=0.):
        """hy / nod / tilt turn the head (nod > 0 looks down); paw = world point for its left front paw (x > 0)"""
        s.r.location = (x, y, z + hop); s.r.rotation_euler = (0, 0, D2(yaw)); sit = mode == "sit"; s.b.location = (0, .02, .255) if sit else (0, 0, .30 + (.03 * math.sin(ph * math.tau) if mode == "run" else 0)); a = .62 if sit else 0; s.b.rotation_euler = (-a, 0, 0); s.h.rotation_euler = (a + nod, tilt, hy); s.t.rotation_euler = (.4, wag * .55 * math.sin(f * .75), 0) if sit else (-.2, wag * .5 * math.sin(f * .75), 0)
        s.tg.scale = (1, 1, 1 + .15 * math.sin(f * .8)) if tongue else (0, 0, 0); bl = .1 if (f + 11) % 67 < 3 else 1
        for e, p in s.ey: e.scale = (1, 1, bl); p.location = (.012 * look[0], -.017, .016 * look[1])
        for e, q in s.ea: e.rotation_euler = (0, -q * (.12 + .05 * math.sin(f * .2)), 0)
        Mb = Matrix.Translation(s.b.location) @ Euler((-a, 0, 0)).to_matrix().to_4x4()
        for i, (lx, ly, l, l2, p) in enumerate(s.L):
            hp = Mb @ V((lx, ly, -.03)); fr = ly < 0
            if sit: ft = V((lx * 1.1, -.19, 0)) if fr else V((lx * 1.7, .02, 0)); hp = hp if fr else V((lx * 1.35, .12, .12))
            elif mode == "run": c = ph + (0 if fr else .45) + (.08 if lx > 0 else 0); ft = V((lx, ly - .15 * math.cos(c * math.tau), .10 * max(0, math.sin(c * math.tau))))
            else: ft = V((lx, ly, 0))
            if paw is not None and i == 0: ft = (Matrix.Rotation(-D2(yaw), 3, "Z") @ (V(paw) - V((x, y, z + hop)))) / s.k
            T.stick(l, hp, ft + V((0, 0, .03)), .032); T.stick(l2, hp, ft + V((0, 0, .03)), .032); p.location = ft
def look_at(a, p, body=0.):
    """(head_yaw, head_nod) that turn the face of Act a toward world point p"""
    h = V((a.x, a.y, a.z + HEAD_C * a.ch.scale)); d = V(p) - h; w = math.atan2(d.x, -d.y) - a.yaw; w = (w + math.pi) % math.tau - math.pi; return clamp(w, -1.0, 1.0), clamp(-math.atan2(d.z, d.xy.length), -.5, .5)
def wpt(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ (V(p) * a.ch.scale)
_RQ = []
def reach(f, a, s, w, tol=.03): _RQ.append((f, a, s, V(w), tol)) if os.environ.get("REACH") else None
_cams1 = cams
def gpos(f, K_):
    """smooth curve through knots (frame, place, look, fov)"""
    n = len(K_); X = [k[0] for k in K_]; Y = [list(k[1]) + list(k[2]) + [k[3]] for k in K_]; i = max(0, min(n - 2, next((j for j in range(n - 1) if f < X[j + 1]), n - 2))); tg = lambda j, c: ((Y[1][c] - Y[0][c]) / (X[1] - X[0]) if j == 0 else (Y[-1][c] - Y[-2][c]) / (X[-1] - X[-2]) if j == n - 1 else (Y[j + 1][c] - Y[j - 1][c]) / (X[j + 1] - X[j - 1])); h = X[i + 1] - X[i]; u = (f - X[i]) / h
    return [(2 * u ** 3 - 3 * u * u + 1) * Y[i][c] + (u ** 3 - 2 * u * u + u) * h * tg(i, c) + (3 * u * u - 2 * u ** 3) * Y[i + 1][c] + (u ** 3 - u * u) * h * tg(i + 1, c) for c in range(7)]
def glide(f, K_, roll=0., fstop=9, focus=(0, 0, 0)):
    """one camera that never stops"""
    v = gpos(f, K_); cams(f, [(f - 1, 0, f + 1, v[:3], v[3:6], v[6], v[:3], v[3:6], v[6], roll, fstop, focus, 0)])
def climb(a, f, x, ys, q, yaw, D, H, w=.085, lift=.16, **k):
    """runs up (or down) stairs: ys + D * i / H * i = place of step i, q = how many steps gone (float); each foot stays on its own step until it swings over the next one"""
    i = math.floor(q); u = q - i; kk = a.ch.scale; a.at(x, ys + D * q, yaw, H * q - .02); L = []
    for s, sx in ((0, 1), (1, -1)):
        if (i + s) % 2 == 0: st = (i, 0) if u < .5 else (i + 2 * ss(u - .5), u - .5)           # the foot under the body until it is half a step behind
        else: st = (i - 1 + 2 * ss(u + .5), u + .5) if u < .5 else (i + 1, 0)
        y, t = st; z = H * (y if t == 0 else math.floor(y + .5) if t > .5 else y) + lift * math.sin(math.pi * t); L.append(tuple(V(a.loc(V((x + (sx if abs(yaw) < 90 else -sx) * w * kk, ys + D * y, max(z, H * y)))))))
    a.pose(f, legs=L, **k)
def ringpt(sp, p, k0=None):
    """point of the last (or k0-th) coil that lies nearest to p"""
    c = sp.c[-sp.S:] if k0 is None else sp.c[int(k0 * sp.S):int((k0 + 1) * sp.S)]; return V(c[int(np.argmin(((c - np.array(p)) ** 2).sum(1)))])
def cams(f, S_):
    if _RQ:
        bpy.context.view_layer.update()
        for f_, a, s, w, tol in _RQ:
            d = (a.ch.hand_world(s) - w).length; print(f"REACH {f_} {a.ch.name}{s} {d:.3f}", flush=True) if d > tol else None
        _RQ.clear()
    _cams1(f, S_)

# ================================================================ toys and shop things
def toy(n, kind, loc, k=1., yaw=0., c=("#e2332f", "#ffc23a", "#2f9fd8")):
    """small colourful toys, about .3 m high, standing on loc"""
    e = _em(n); e.location = loc; e.rotation_euler = (0, 0, D2(yaw)); e.scale = (k,) * 3; m = [mt("ty" + q[1:], q, gloss=.35) for q in c]; O = (0, 0, 0)
    def bl(i, s, r, mm, ol=.007): q = T.ell(f"{n}{i}", r, s, mm, c="noline", seg=26, rings=18); A(e, q, ol); return q
    if kind == "teddy":
        blob(n + "b", [((0, 0, .11), (.095, .080, .110), O), ((-.075, -.05, .035), (.045, .062, .042), O), ((.075, -.05, .035), (.045, .062, .042), O), ((-.10, -.03, .135), (.038, .036, .062), (0, .7, 0)), ((.10, -.03, .135), (.038, .036, .062), (0, -.7, 0)), ((0, -.01, .265), (.090, .080, .080), O), ((-.070, 0, .335), (.034, .024, .034), O), ((.070, 0, .335), (.034, .024, .034), O)], m[0], .008, e); bl("s", (0, -.080, .245), (.040, .028, .030), mt("tycr", "#fff0d8"), .005); bl("t", (0, -.066, .11), (.058, .028, .066), mt("tycr", "#fff0d8"), .005); bl("n", (0, -.108, .256), (.014, .010, .010), INKT, 0); [bl(f"y{s}", (s * .034, -.080, .288), (.010, .008, .013), INKT, 0) for s in (-1, 1)]
    elif kind == "ball":
        R0, o = .13, lathe(n + "b", [(.13 * math.sin(math.pi * i / 24), .13 - .13 * math.cos(math.pi * i / 24)) for i in range(25)], [m[0], mt("tywh", "#fff6e6"), m[2]], "noline", 48); o.parent = e
        for p in o.data.polygons: p.material_index = (0, 1, 2, 1)[int((math.atan2(p.center.y, p.center.x) + math.pi) / math.tau * 8 + .001) % 4]
        _hull(o, .008, taper=0); o.location.z = 0; o.rotation_euler = (0, 0, 0)
    elif kind == "drum": lth(n + "a", [(0, 0), (.13, 0), (.13, .17), (0, .17)], m[0], (0, 0, 0), .008, e, 36); [lth(f"{n}r{i}", [(.125, z), (.142, z), (.142, z + .028), (.125, z + .028)], m[1], (0, 0, 0), .006, e, 36) for i, z in enumerate((-.0, .150))]; lth(n + "s", [(0, .172), (.124, .172), (0, .174)], mt("tycr", "#fff0d8"), (0, 0, 0), 0, e, 36); [hrod(f"{n}k{s}", V((s * .02, -.05, .192)), V((s * .10, .07, .20)), .009, m[2], .005, e) for s in (-1, 1)]
    elif kind == "train":
        hb(n + "a", .36, .13, .05, (0, 0, .065), m[2], .010, .007, e); lth(n + "b", [(0, -.10), (.062, -.10), (.062, .10), (0, .10)], m[0], (-.06, 0, .150), .008, e, 26, rot=(0, math.pi / 2, 0)); hb(n + "c", .12, .13, .19, (.11, 0, .18), m[1], .012, .008, e); hb(n + "d", .16, .17, .03, (.11, 0, .288), m[0], .010, .007, e); lth(n + "e", [(0, 0), (.022, 0), (.022, .06), (.040, .09), (0, .09)], m[1], (-.12, 0, .205), .007, e, 20)
        for i, x in enumerate((-.12, 0, .12)): lth(f"{n}w{i}", [(0, -.012), (.046, -.012), (.046, .012), (0, .012)], mt("tydk", "#3a3060"), (x, -.080, .048), .006, e, 24, rot=X90); lth(f"{n}v{i}", [(0, -.012), (.020, -.012), (.020, .012), (0, .012)], m[1], (x, -.092, .048), .004, e, 16, rot=X90)
    elif kind == "robot":
        hb(n + "a", .17, .12, .16, (0, 0, .15), m[2], .012, .008, e); hb(n + "h", .13, .11, .10, (0, 0, .295), m[1], .012, .008, e); [bl(f"y{s}", (s * .032, -.060, .30), (.019, .010, .019), mt("tywh", "#fff6e6"), .004) for s in (-1, 1)]; [bl(f"p{s}", (s * .032, -.071, .30), (.008, .006, .009), INKT, 0) for s in (-1, 1)]; [hb(f"{n}l{s}", .055, .10, .07, (s * .045, -.01, .032), m[0], .008, .007, e) for s in (-1, 1)]; [hrod(f"{n}m{s}", V((s * .10, 0, .20)), V((s * .135, -.05, .10)), .020, m[0], .007, e) for s in (-1, 1)]; hrod(n + "q", V((0, 0, .34)), V((0, 0, .39)), .006, INKT, 0, e); bl("r", (0, 0, .40), (.017,) * 3, m[0], .005); bl("bt", (0, -.064, .16), (.022, .010, .022), m[0], .004)
    elif kind == "blocks": [hb(f"{n}{i}", .115, .115, .115, (x, y, z), m[i % 3], .010, .008, e, (0, 0, a)) for i, (x, y, z, a) in enumerate(((-.065, 0, .058, .08), (.066, .01, .058, -.1), (.004, 0, .178, .25)))]
    elif kind == "duck": blob(n + "b", [((0, 0, .075), (.115, .075, .072), O), ((-.065, 0, .175), (.060, .056, .058), O), ((.105, 0, .11), (.040, .034, .036), (0, -.6, 0))], mt("tydu", "#ffd21f", gloss=.4), .008, e); bl("k", (-.130, 0, .165), (.034, .028, .014), mt("tyor", "#ff7a2a"), .005); [bl(f"y{s}", (-.090, s * .046, .192), (.010, .008, .013), INKT, 0) for s in (-1, 1)]
    elif kind == "rings":
        lth(n + "b", [(0, 0), (.12, 0), (.12, .03), (0, .03)], m[2], (0, 0, 0), .007, e, 32); q = ("#e2332f", "#ff8a2a", "#ffd21f", "#3fb060", "#2f9fd8")
        for i in range(5): o = torus(f"{n}t{i}", .072 - .010 * i, .024, (0, 0, .055 + .046 * i), (0, 0, 0), mt("tq" + q[i][1:], q[i], gloss=.35), c="noline", seg=32); A(e, o, .007)
        bl("t", (0, 0, .295), (.030,) * 3, m[0], .006)
    elif kind == "rocket": lth(n + "b", [(0, .05), (.045, .05), (.075, .13), (.070, .24), (.035, .33), (0, .37)], m[1], (0, 0, 0), .008, e, 28); lth(n + "c", [(.040, .315), (.022, .35), (0, .375)], m[0], (0, 0, .004), .006, e, 24); bl("w", (0, -.066, .22), (.028, .016, .028), m[2], .006); [hb(f"{n}f{i}", .09, .016, .11, (.075 * math.cos(a), .075 * math.sin(a), .065), m[0], .006, .006, e, (0, 0, a)) for i, a in enumerate((.5, .5 + math.tau / 3, .5 + 2 * math.tau / 3))]
    elif kind == "gift": hb(n + "a", .22, .20, .17, (0, 0, .085), m[0], .008, .008, e); hb(n + "l", .245, .225, .045, (0, 0, .178), m[0], .008, .008, e); hb(n + "r", .045, .232, .206, (0, 0, .102), m[1], .004, .005, e); [bl(f"w{s}", (s * .045, 0, .225), (.048, .022, .028), m[1], .006) for s in (-1, 1)]
    return e
def arm_(n, col):
    """a stranger's arm that reaches in from the side: sleeve, limb, hand"""
    a = tubeobj(n + "l", [V((0, 0, 0)), V((0, 0, 1))], .013, INKT, 0); s = tubeobj(n + "s", [V((0, 0, 0)), V((0, 0, .76))], .055, mt("ar" + col[1:], col), .009); c = tubeobj(n + "c", [V((0, 0, .74)), V((0, 0, .79))], .066, mt("arc", "#fff2da"), .008); h = T.ell(n + "h", (.034,) * 3, (0, 0, 1), INKT, c="noline", seg=18, rings=12); return a, s, c, h
def pose_arm(a, p, q):
    d = V(q) - V(p); r = d.to_track_quat("Z", "Y").to_euler(); L = d.length
    for i, o in enumerate(a): o.rotation_euler = r; o.location = V(q) if i == 3 else V(p); o.scale = (1, 1, 1) if i == 3 else (1, 1, L)
def go(a, f, t0, t1, x0, x1, y, yaw_end, st=.30, face="smile", y1=None, **k):
    """walks from x0 to x1 between frames t0 and t1, then turns to yaw_end; feet planted"""
    u = clamp((f - t0) / (t1 - t0)); u = u * .75 + .25 * ss(u); x = lerp(x0, x1, u); m = ss((f - t0) / 3) * (1 - ss((f - t1 + 3) / 4)); s = 1 if x1 > x0 else -1; yw = lerp(72 * s, yaw_end, ss((f - t1 + 4) / 8)); yy = y if y1 is None else lerp(y, y1, ss((f - t0) / (t1 - t0))); a.at(x, yy, yw); return x, yy, yw, abs(x - x0), m
