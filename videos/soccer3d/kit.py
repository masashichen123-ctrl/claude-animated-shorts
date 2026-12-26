# Soccer Short in the Blender look: the true 32-panel ball and how it rolls, the old leather ball, the ball as a character, televisions, the family. Import after setting BLIGHT.
import os, sys, importlib.util as _iu2
_HS = os.path.dirname(os.path.abspath(__file__)); _my = sys.modules.pop("kit", None)
_sp2 = _iu2.spec_from_file_location("cnkit", os.path.join(_HS, "..", "coins3d", "kit.py")); CK = _iu2.module_from_spec(_sp2); sys.modules["cnkit"] = CK; _sp2.loader.exec_module(CK)
globals().update({k: v for k, v in vars(CK).items() if not k.startswith("__") and k not in ("kid", "baker", "guard", "thief", "Thief", "master", "newton", "towns", "Coin")})
if _my: sys.modules["kit"] = _my
from mathutils import Quaternion
from pc import _tor
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from char3d import FACES
from bmesh.ops import remove_doubles
PO.P["vig"] = .06; C.ARM_L = .25      # a little longer arms, so that hands really reach things
N_FILM = 1207; TVDIR = os.path.join(_HS, "tv"); X90 = (math.pi / 2, 0, 0)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def gain(r, g, b):
    """colour of the light over the whole picture"""
    for n in sc.compositing_node_group.nodes:
        if n.bl_idname == "CompositorNodeColorBalance": n.inputs["Color Gain"].default_value = (r, g, b, 1)
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def vis(o, on):
    for q in [o, *o.children_recursive]: q.hide_render = not on
def lattice(name, vs, hs, y0, y1, m, c=W):
    """bars that cross, as ONE welded solid; vs / hs = (from, to) of each upright / each crossbar"""
    X = sorted({q for b in vs for q in b}); Z = sorted({q for b in hs for q in b}); n, k = len(X) - 1, len(Z) - 1; bm = bmesh.new(); G = {}
    def v(i, j, y):
        if (i, j, y) not in G: G[i, j, y] = bm.verts.new((X[i], (y0, y1)[y], Z[j]))
        return G[i, j, y]
    on = lambda i, j: 0 <= i < n and 0 <= j < k and (any(a <= X[i] + 1e-6 and X[i + 1] <= b + 1e-6 for a, b in vs) or any(a <= Z[j] + 1e-6 and Z[j + 1] <= b + 1e-6 for a, b in hs))
    for i in range(n):
        for j in range(k):
            if not on(i, j): continue
            bm.faces.new((v(i, j, 0), v(i + 1, j, 0), v(i + 1, j + 1, 0), v(i, j + 1, 0))); bm.faces.new((v(i, j, 1), v(i, j + 1, 1), v(i + 1, j + 1, 1), v(i + 1, j, 1)))
            for a, b, o in (((i, j), (i + 1, j), (i, j - 1)), ((i + 1, j), (i + 1, j + 1), (i + 1, j)), ((i + 1, j + 1), (i, j + 1), (i, j + 1)), ((i, j + 1), (i, j), (i - 1, j))):
                if not on(*o): bm.faces.new((v(*a, 0), v(*a, 1), v(*b, 1), v(*b, 0)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return T.mesh_obj(name, bm, m, c, smooth=False)
def frame(name, w, h, b, loc, y0, y1, m, c=W): o = lattice(name, ((-w / 2 - b, -w / 2), (w / 2, w / 2 + b)), ((-h / 2 - b, -h / 2), (h / 2, h / 2 + b)), y0, y1, m, c); o.location = loc; return o
# ================================================================ the ball: truncated icosahedron, 12 black pentagons + 20 white hexagons
def _tico():
    p = (1 + 5 ** .5) / 2; I = [V(q).normalized() for a in (-1, 1) for b in (-p, p) for q in ((0, a, b), (a, b, 0), (b, 0, a))]; el = min((a - b).length for i, a in enumerate(I) for b in I[:i]); near = lambda i, j: i != j and (I[i] - I[j]).length < el * 1.01
    out = []
    def ringed(c, pts):
        c = c.normalized(); u = (pts[0] - c * pts[0].dot(c)).normalized(); w = c.cross(u); return sorted(pts, key=lambda q: math.atan2(q.dot(w), q.dot(u)))
    for i in range(12): out.append(("pent", I[i].copy(), ringed(I[i], [I[i].lerp(I[j], 1 / 3).normalized() for j in range(12) if near(i, j)])))
    for i in range(12):
        for j in range(i):
            for k in range(j):
                if near(i, j) and near(j, k) and near(i, k): c = (I[i] + I[j] + I[k]).normalized(); out.append(("hex", c, ringed(c, [I[a].lerp(I[b], 1 / 3).normalized() for a in (i, j, k) for b in (i, j, k) if a != b])))
    assert [q[0] for q in out].count("pent") == 12 and [q[0] for q in out].count("hex") == 20 and all(len(q[2]) == (5 if q[0] == "pent" else 6) for q in out)
    return out
PANELS = _tico()
def _orient(front, up):
    """matrix that turns the ball so that `front` looks to -y and `up` to +z"""
    f = V(front).normalized(); u = V(up); u = (u - f * u.dot(f)).normalized(); r = f.cross(u); A_ = Matrix((r, f, u)); B_ = Matrix(((V((0, -1, 0)).cross(V((0, 0, 1)))), V((0, -1, 0)), V((0, 0, 1)))); return B_.transposed() @ A_
_nb = lambda c, kind: min((q[1] for q in PANELS if q[0] == kind and (q[1] - c).length > .1), key=lambda q: (q - c).length)
_HX = PANELS[12][1]; FACE_ORI = _orient(_HX, _nb(_HX, "pent"))                # white hexagon in front, black pentagon above it: the face sits on the hexagon
_PT = PANELS[0][1]; PENT_ORI = _orient(_PT, PANELS[0][2][0])                  # black pentagon in front, point up
WP = soft("sb_white", "#fffdf6", shade=(.74, .74, .92), lo=0., hi=1.2); BP_ = soft("sb_black", "#2c2636", shade=(.62, .58, .80), lo=0., hi=1.1, gloss=.35); SMM = T.flat("sb_seam", "#3a3148"); HOLE = soft("sb_hole", "#f3b7c4", shade=(.80, .66, .82), lo=0., hi=1.2)
def _panel_faces(bm, vs, R, w=.045, m=7, mats=(0, 1), rings=(.86, .6, .3), puff=.010):
    """one panel on the sphere: thin seam rim, then the leather, slightly puffed up"""
    c = sum(vs, V((0, 0, 0))) / len(vs); E = [a.lerp(b, i / m) for a, b in zip(vs, vs[1:] + vs[:1]) for i in range(m)]; prof = [(1., .982), (1 - w, .990), (1 - w - .05, 1.0)] + [(s, 1 + puff * (1 - s * s)) for s in rings]; G = []
    for s, r in prof: G.append([bm.verts.new((c.lerp(e, s)).normalized() * R * r) for e in E])
    t = bm.verts.new(c.normalized() * R * (1 + puff)); n = len(E)
    for q, (a, b) in enumerate(zip(G, G[1:])):
        for i in range(n): f = bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])); f.material_index = mats[1] if q == 0 else mats[0]; f.smooth = True
    for i in range(n): f = bm.faces.new((G[-1][i], G[-1][(i + 1) % n], t)); f.material_index = mats[0]; f.smooth = True
def _fin(name, bm, mats, R, ol):
    remove_doubles(bm, verts=bm.verts[:], dist=R * 1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name + "_b", bm, mats, "noline"); _hull(o, ol, taper=.15); return o
def ball(name="bl", R=.14, ol=None, ori=None, mats=None, seam=.045, cols=None):
    """the black and white ball; root in its middle (quaternion), children turned to `ori`. cols(kind, index) -> material index for other colourings"""
    root = _em(name); root.rotation_mode = "QUATERNION"; bm = bmesh.new()
    for i, (k, c, vs) in enumerate(PANELS): _panel_faces(bm, vs, R, seam, mats=((cols(k, i) if cols else (0 if k == "hex" else 1)), 2 if not mats else len(mats) - 1))
    o = _fin(name, bm, mats or [WP, BP_, SMM], R, ol if ol is not None else R * .045); o.parent = root; o.matrix_local = (ori or PENT_ORI).to_4x4(); root["R"] = R; return root
LEA = soft("sb_leather", "#b8662c", shade=(.62, .48, .62), lo=0., hi=1.2, gloss=.25); LEA2 = soft("sb_leather2", "#a85a26", shade=(.62, .48, .62), lo=0., hi=1.2, gloss=.25); LSM = T.flat("sb_lseam", "#4a2416"); LACE = soft("sb_lace", "#ffe9bf", shade=(.8, .7, .7), lo=0., hi=1.2)
def old_ball(name="ob", R=.14, ol=None, mats=None, seam=.05):
    """brown leather ball of 18 strips with a lace; the lace sits on the front"""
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
    o = _fin(name, bm, mats or [LEA, LEA2, LSM], R, ol if ol is not None else R * .045); o.parent = root; o.rotation_euler = (0, 0, 0)
    y = -R * 1.02; q = rod(name + "_sl", V((-.40 * R, y, 0)), V((.40 * R, y, 0)), R * .022, LSM if not mats else mats[2], c="noline"); q.parent = root; q.visible_shadow = False
    for i in range(6):
        z = (-.34 + .136 * i) * R; yy = -math.sqrt(max(0, (R * 1.03) ** 2 - z * z)); q = rod(f"{name}_lc{i}", V((z, yy + .010 * R, -.13 * R)), V((z + (.03 if i % 2 else -.03) * R, yy + .010 * R, .13 * R)), R * .034, LACE if not mats else mats[3], c="noline"); q.parent = root; q.visible_shadow = False
    root["R"] = R; return root
def rollq(fn, f, f0, R, q0=None, step=.5):
    """how a ball of radius R that rolls without slipping along fn(t) has turned from frame f0 to f"""
    q = q0.copy() if q0 else Quaternion(); t = f0; p = V(fn(f0))
    while t < f - 1e-6:
        t2 = min(f, t + step); p2 = V(fn(t2)); d = p2 - p; d.z = 0
        if d.length > 1e-7: q = Quaternion(V((0, 0, 1)).cross(d).normalized(), d.length / R) @ q
        t, p = t2, p2
    return q
def spinq(ax, a, q=None): r = Quaternion(V(ax).normalized(), a); return r @ q if q else r
def arc(a, b, h, u): p = V(a).lerp(V(b), u); p.z += 4 * h * u * (1 - u); return p
# ---------------------------------------------------------------- invented patterns for today's balls
def _pattern(kind, cols):
    """painted all round: fn of the direction, 1024 x 512"""
    n, m = 1024, 512; u = (np.arange(n) + .5) / n * math.tau; v = (.5 - (np.arange(m) + .5) / m) * math.pi; U, Vv = np.meshgrid(u, v); X, Y, Z = np.cos(Vv) * np.cos(U), np.cos(Vv) * np.sin(U), np.sin(Vv); C_ = [np.array(P._rgb(c), float) for c in cols]; out = np.zeros((m, n, 3)) + C_[0]
    D_ = np.stack([X, Y, Z], -1)
    if kind == "swirl": t = np.arctan2(Y, X) * 3 + 4.2 * Z; s = np.sin(t); out[s > .30] = C_[1]; out[(s > .02) & (s <= .30)] = C_[2]
    elif kind == "waves": t = np.sin(6 * Z + 1.1 * np.sin(3 * np.arctan2(Y, X))); out[t > .25] = C_[1]; out[t < -.62] = C_[2]
    elif kind == "dots":
        for i, (k, c, _) in enumerate(PANELS): d = D_ @ np.array(c); r = .955 if k == "pent" else .980; out[d > r] = C_[1 + (i % 2)]
    elif kind == "stars":
        for i, (k, c, vs) in enumerate(PANELS[:12]):
            c_ = np.array(c); d = D_ @ c_; a = np.array((vs[0] - c * vs[0].dot(c)).normalized()); b = np.cross(c_, a); th = np.arctan2(D_ @ b, D_ @ a); rr = np.arccos(np.clip(d, -1, 1)); q = np.abs(((th / math.tau * 5) % 1) - .5) * 2; out[rr < .22 + .26 * q ** 1.3] = C_[1 + i % 2]
    elif kind == "zigzag": t = Z * 3.2 + .55 * np.abs(((np.arctan2(Y, X) / math.tau * 7) % 1) - .5) * 2; q = np.floor(t * 1.35) % 3; out[q == 1] = C_[1]; out[q == 2] = C_[2]
    elif kind == "petals":
        for i, (k, c, vs) in enumerate(PANELS[12:]): d = D_ @ np.array(c); out[(d > .935)] = C_[1 + i % 2]; out[(d > .985)] = C_[0]
    im = Image.fromarray(out.astype("u1")); return im.filter(ImageFilter.GaussianBlur(.8))
def mod_ball(name, R, kind, cols, ol=None):
    p = os.path.join(P.OUT, f"sb_{name}.png"); _pattern(kind, cols).save(p); root = _em(name); root.rotation_mode = "QUATERNION"; bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); n, m = 48, 24
    G = [[bm.verts.new(V((math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b))) * R) for a in (math.tau * i / n for i in range(n))] for b in (-math.pi / 2 + math.pi * j / m for j in range(1, m))]; s_, t_ = bm.verts.new((0, 0, -R)), bm.verts.new((0, 0, R))
    def f3(vs, uv): f = bm.faces.new(vs); f.smooth = True; [setattr(l[uvl], "uv", q) for l, q in zip(f.loops, uv)]
    for j in range(m - 2):
        for i in range(n): k = (i + 1) % n; f3((G[j][i], G[j][k], G[j + 1][k], G[j + 1][i]), ((i / n, (j + 1) / m), ((i + 1) / n, (j + 1) / m), ((i + 1) / n, (j + 2) / m), (i / n, (j + 2) / m)))
    for i in range(n): k = (i + 1) % n; f3((s_, G[0][k], G[0][i]), (((i + .5) / n, 0), ((i + 1) / n, 1 / m), (i / n, 1 / m))); f3((G[-1][i], G[-1][k], t_), ((i / n, 1 - 1 / m), ((i + 1) / n, 1 - 1 / m), ((i + .5) / n, 1)))
    o = T.mesh_obj(name + "_b", bm, T.toon("sbm_" + name, "#ffffff", tex=p, shadow=(.66, .62, .86)), "noline"); _hull(o, ol if ol is not None else R * .045, taper=.15); o.parent = root; root["R"] = R; return root
# ================================================================ the ball as a character
def ball_face(name, R, par, k=.96, dz=-.07, off=1.022):
    m = T.decal_mat(name + "_fm", os.path.join(FACES, "smile_0_1.png")); bm = bmesh.new(); n = 36; uvl = bm.loops.layers.uv.new(); G = {}; RO = R * off
    for i in range(n + 1):
        for j in range(n + 1):
            u, w = -1 + 2 * i / n, -1 + 2 * j / n; x, z = u * k * R, (w * k + dz) * R
            if u * u + w * w > .62 or x * x + z * z > .93 * R * R: continue
            G[i, j] = (bm.verts.new((x, -math.sqrt(RO * RO - x * x - z * z), z)), (u + 1) / 2, (w + 1) / 2)
    for i in range(n):
        for j in range(n):
            ks = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if all(q in G for q in ks):
                f = bm.faces.new([G[q][0] for q in ks])
                for lp, q in zip(f.loops, ks): lp[uvl].uv = (G[q][1], G[q][2])
    o = T.mesh_obj(name + "_face", bm, m, "noline"); o.parent = par; o.visible_shadow = False; o.visible_shadow = False; return m.node_tree.nodes["face"]
class Guy:
    """ball with a face, arms and legs; root at its feet, about .30 legs + 2R high. bodies: 'old' (brown leather), 'tv' (black and white), 'kit' (32 loose panels on a plain core)"""
    AL, LL = .235, .165
    def __init__(s, name="gy", R=.30, bodies=("tv",)):
        s.R, s.n = R, name; s.root = _em(name); s.b = _em(name + "_c"); s.b.parent = s.root; s.b.rotation_mode = "QUATERNION"; s.body = {}; s.cur = None
        for k in bodies:
            if k == "tv": o = ball(name + "tv", R, .013, FACE_ORI, seam=.040)
            elif k == "old": o = old_ball(name + "old", R, .013); [setattr(q, "hide_render", True) for q in o.children if "_l" in q.name or "_sl" in q.name]; [bpy.data.objects.remove(q) for q in list(o.children) if "_lc" in q.name or "_sl" in q.name]
            else: o = s._kit()
            o.parent = s.b; s.body[k] = o
        s.face = ball_face(name, R, s.b); s.seg = []; s.dot = []
        for i in range(8): q = T.mesh_obj(f"{name}_s{i}", T.bm_cyl(1, 1, 12), INKT, "noline"); q.parent = s.root; s.seg.append(q)
        for i in range(8): q = T.ell(f"{name}_h{i}", ((.030,) * 3, (.014,) * 3, (.036, .058, .024), (.014,) * 3)[i // 2], (0, 0, 0), INKT, c="noline", seg=16, rings=10); q.parent = s.root; s.dot.append(q)
    def _kit(s):
        e = _em(s.n + "kit"); R = s.R; c = T.ell(s.n + "core", (R * .93,) * 3, (0, 0, 0), HOLE, c="noline", seg=48, rings=24); c.parent = e; _hull(c, .013, taper=.15); s.pn = []; O_ = FACE_ORI
        for i, (k, cn, vs) in enumerate(PANELS):
            q = _em(f"{s.n}p{i}"); q.parent = e; q.rotation_mode = "QUATERNION"; vs = [O_ @ v for v in vs]; cn = (O_ @ cn).normalized(); bm = bmesh.new(); m = 5; cc = sum(vs, V((0, 0, 0))) / len(vs); E = [a.lerp(b, j / m) for a, b in zip(vs, vs[1:] + vs[:1]) for j in range(m)]; G = []
            for sc_, r in ((.93, .935), (.965, .955), (.965, .985), (.93, 1.0), (.6, 1.006), (.3, 1.008)): G.append([bm.verts.new(cc.lerp(x, sc_).normalized() * R * r - cn * R) for x in E])
            t = bm.verts.new(cn * R * .008); t2 = bm.verts.new(-cn * R * .06); L = len(E)
            for a, b in zip(G, G[1:]): [bm.faces.new((a[j], a[(j + 1) % L], b[(j + 1) % L], b[j])) for j in range(L)]
            for j in range(L): bm.faces.new((G[-1][j], G[-1][(j + 1) % L], t)); bm.faces.new((G[0][(j + 1) % L], G[0][j], t2))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{s.n}pm{i}", bm, WP if k == "hex" else BP_, "noline"); o.parent = q; _hull(o, .0075, taper=0); s.pn.append((k, cn, q)); q.location = cn * R
        return e
    def wear(s, k):
        if k != s.cur: [vis(o, q == k) for q, o in s.body.items()]; s.cur = k
    def set(s, ex, bl=0, look=0): s.face.image = bpy.data.images.load(os.path.join(FACES, f"{ex}_{int(bl)}_{int(look) + 1}.png"), check_existing=True)
    def hide(s): s.root.location = (0, 0, -30)
    def pose(s, f, x, y, yaw=0, ex="smile", z=0., aL=None, aR=None, legs=None, sq=1., tilt=0., nod=0., turn=0., bob=0., leg=.27, look=0, seed=3, nb=False, k=1., body=None):
        """aL / aR: world points (Vector) or local tuples; legs: local foot points; turn: head-over-heels / side turns of the body alone are nod, tilt, turn (deg)"""
        if body: s.wear(body)
        s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, D2(yaw)); s.root.scale = (k,) * 3; R = s.R; s.set(ex, blink(f, seed, nb or ex in ("shock", "grin", "laugh", "pained", "happy", "ck_strain")), look); zc = leg + R * sq + bob; s.zc = zc
        s.b.location = (0, 0, zc); s.b.rotation_quaternion = Euler((nod, tilt, D2(turn))).to_quaternion(); s.b.scale = (sq ** -.5, sq ** -.5, sq); w = sq ** -.5; bpy.context.view_layer.update(); inv = s.root.matrix_world.inverted()
        L_ = legs or ((.11, 0, 0), (-.11, 0, 0))
        for i, (sx, a) in enumerate(((1, aL), (-1, aR))):
            sh = V((sx * R * .93 * w, -.03, zc - .10 * R)); h = (inv @ a) if isinstance(a, V) else V(a) if a is not None else V((sx * (R * w + .10), -.10, zc - .22)); e, h = Char.ik(sh, h, s.AL, s.AL, sh + V((sx * .4, .25, -.3)))
            T.stick(s.seg[i * 2], sh, e, .0145); T.stick(s.seg[i * 2 + 1], e, h, .0145); s.dot[i].location = h; s.dot[2 + i].location = e
        for i, sx in enumerate((1, -1)):
            hp = V((sx * R * .38, 0, zc - R * .86 * sq)); ft = V(L_[i]); fp = ft + V((0, 0, .022)); kn, fp = Char.ik(hp, fp, s.LL, s.LL, hp + V((sx * .15, -.6, -.1))); T.stick(s.seg[4 + i * 2], hp, kn, .0145); T.stick(s.seg[5 + i * 2], kn, fp, .0145); s.dot[4 + i].location = ft + V((0, -.022, .012)); s.dot[4 + i].rotation_euler = (0, 0, -sx * .3); s.dot[6 + i].location = kn
        bpy.context.view_layer.update()
    def hand(s, side): return s.root.matrix_world @ s.dot[0 if side == "L" else 1].location
    def walk(s, f, x, y, yaw, d, m=1., st=.20, **k):
        ph = d / (2 * st); lg = [tuple(V(b).lerp(V((q[0] / .075 * .11, q[1], q[2])), m)) for q, b in zip(walk_feet(ph, st, .06), ((.11, 0, 0), (-.11, 0, 0)))]; a = .09 * math.sin(ph * math.tau) * m
        k.setdefault("aL", (s.R + .10, -.05 - a, .27 + s.R - .20)); k.setdefault("aR", (-s.R - .10, -.05 + a, .27 + s.R - .20)); s.pose(f, x, y, yaw, legs=lg, bob=.014 * abs(math.sin(ph * math.tau)) * m, tilt=k.pop("tilt", .05 * math.sin(ph * math.tau) * m), **k)
# ================================================================ televisions
def rrect(w, h, r, n=8, b=0.): return [(sx * (w / 2 - r) + (r + b) * math.cos(D2(a0 + 90 * i / n)), sz * (h / 2 - r) + (r + b) * math.sin(D2(a0 + 90 * i / n))) for sx, sz, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for i in range(n + 1)]
def ringsolid(name, P0, P1, y0, y1, m, ol=.008, par=None):
    """flat ring between two outlines (inside P0, outside P1), y0 = front; the inner edge slopes back"""
    bm = bmesh.new(); n = len(P0); a = [bm.verts.new((x, y0, z)) for x, z in P1]; b = [bm.verts.new((x * 1.02, y0, z * 1.02)) for x, z in P0]; c = [bm.verts.new((x, y1, z)) for x, z in P0]; d = [bm.verts.new((x, y1, z)) for x, z in P1]
    for p, q in ((a, b), (b, c), (c, d), (d, a)):
        for i in range(n): bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, m, "noline", smooth=False); o.parent = par; _hull(o, ol, taper=0) if ol else None; return o
class Set:
    """a television: root on its feet in the middle of the front edge, screen to -y. pic(path) shows a picture (4:3), glow(on) = dark or lit"""
    def __init__(s, name, sw=.96, col="#9a5a30", bez="#f6e8c8", legs=.30, chin=.30, side=.085, top=.085, depth=.46, ant=True, knobs="#ffc23a", new=False):
        s.root = _em(name); e = s.root; s.sw, s.sh = sw, sw * .75; w, h = sw + 2 * side, s.sh + chin + top; s.w, s.h, s.legs = w, h, legs; zb = legs; s.zc = zb + chin + s.sh / 2; body = sf(name + "body", col, gloss=.3); bz = sf(name + "bez", bez)
        if not new:
            q = T.toon(name + "_wood", "#ffffff", tex=P.planks("sb_tvwood", "#b0683a", "#7a4226", 4, size=512, vertical=False, nails=False, knots=False), shadow=SH); o = box(name + "b", w, depth, h, (0, depth / 2, zb + h / 2), q, .035); T.uv_box(o, 1.1); A(e, o, .012)
        else: A(e, box(name + "b", w, depth, h, (0, depth / 2, zb + h / 2), body, .07), .012)
        r = .10; C0 = V((0, 0, s.zc)); g = ringsolid(name + "bz", rrect(s.sw - .03, s.sh - .03, r), rrect(s.sw + .07, s.sh + .07, r + .03), -.035, .03, bz, .008, e); g.location = C0
        bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); n = 24; G = [[None] * (n + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            for j in range(n + 1): u, v = -1 + 2 * i / n, -1 + 2 * j / n; G[i][j] = (bm.verts.new((u * s.sw / 2, -.026 + .008 * (u ** 4 + v ** 4), v * s.sh / 2)), (u + 1) / 2, (v + 1) / 2)
        for i in range(n):
            for j in range(n):
                k = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; f = bm.faces.new([q[0] for q in k])
                for l, q in zip(f.loops, k): l[uvl].uv = (q[1], q[2])
        s.m = emit_tex(name + "_pic", dark()); s.img = next(q for q in s.m.node_tree.nodes if q.bl_idname == "ShaderNodeTexImage"); s.img.extension = "EXTEND"; s.scr = T.mesh_obj(name + "_scr", bm, s.m, "noline", smooth=True); s.scr.parent = e; s.scr.location = C0; s.scr.visible_shadow = False
        for i, (x, l, wd) in enumerate(((-.37, .20, .030), (-.31, .11, .016))): q = rod(f"{name}sh{i}", V((x * sw, -.035, (.375 - .05 * i) * s.sh - l * .32)), V(((x + l * .75) * sw, -.035, (.375 - .05 * i) * s.sh + l * .20)), wd * .5, T.flat("sb_shine", "#ffffff", 1., .30), c="noline"); q.parent = e; q.location += C0; q.visible_shadow = False; q.visible_shadow = False
        kn = sf(name + "kn", knobs, gloss=.5); s.kn = []
        for i, x in enumerate((-.34, -.17)): q = _cyl(f"{name}k{i}", .048, .06, (x * sw, -.022, zb + chin * .46), kn, X90); A(e, q, .008); t = box(f"{name}kt{i}", .012, .02, .070, (x * sw, -.058, zb + chin * .46), INKT); t.parent = e; t.rotation_euler = (0, .5 - i, 0); s.kn.append(t)
        for i in range(4): q = box(f"{name}g{i}", sw * .42, .03, .016, (.24 * sw, -.004, zb + chin * (.26 + .14 * i)), sf(name + "gr", "#5a3226" if not new else "#ffffff"), 0); q.parent = e
        if legs > .1:
            for x in (-1, 1):
                for y in (.08, depth - .08): A(e, rod(f"{name}l{x}{y:.2f}", V((x * w * .38, y, zb + .02)), V((x * w * .46, y + (.03 if y > .2 else -.03), 0)), .022, sf(name + "leg", "#7a4226"), c="noline"), .007)
        s.ant = []
        if ant:
            A(e, _cyl(name + "ab", .075, .05, (0, depth * .5, zb + h + .015), sf(name + "ab", "#3b3450", gloss=.4)), .007)
            for x in (-1, 1): q = _em(f"{name}a{x}"); q.parent = e; q.location = (x * .03, depth * .5, zb + h + .03); A(q, rod(f"{name}ar{x}", V((0, 0, 0)), V((0, 0, .46)), .009, STEEL2, c="noline"), .005); A(q, T.ell(f"{name}at{x}", (.022,) * 3, (0, 0, .47), kn, c="noline", seg=14, rings=8), .005); q.rotation_euler = (0, x * .55, 0); s.ant.append(q)
    def pic(s, path): s.img.image = bpy.data.images.load(true_tone(path), check_existing=True)
    def at(s, u, v):
        """world point on the glass, u right / v up from the middle in units of half the picture"""
        return s.root.matrix_world @ V((u * s.sw / 2, -.03, s.zc + v * s.sh / 2))
# what the picture grade of the living room makes of a flat grey 0, 16, 32 .. 255 (red = green | blue): undone here, so that the old picture is really grey on the screen
TONE_RG = (0, 12, 31, 56, 82, 108, 134, 156, 175, 191, 205, 215, 222, 226, 230, 235, 240); TONE_B = (4, 28, 41, 62, 87, 112, 136, 158, 176, 192, 205, 216, 223, 227, 230, 235, 240)
def true_tone(path):
    q = os.path.join(P.OUT, "sb_tone_" + os.path.basename(os.path.dirname(path)) + os.path.basename(path)[:-4] + ".png")
    if not os.path.exists(q) or os.path.getmtime(q) < os.path.getmtime(path):
        x = np.array([min(255, 16 * i) for i in range(17)], float); t = np.arange(256) * .92 + 5; L = [np.interp(t, k, x).round().astype(int).tolist() for k in (TONE_RG, TONE_RG, TONE_B)]; Image.open(path).convert("RGB").point(L[0] + L[1] + L[2]).save(q)
    return q
def dark():
    p = os.path.join(P.OUT, "sb_dark.png"); im = Image.new("RGB", (64, 48), "#2e3340"); im.save(p); return p
LOOPN = 120
def tvf(clip, f, col=False):
    """file of the television picture for film frame f. clips: a = the stadium, c = the loop (black and white ball); b = the muddy field"""
    n = {"a": f, "b": f, "c": (f - 632 + 27) % LOOPN}[clip]; q = lambda n: os.path.join(TVDIR, clip + ("c" if col else "g"), f"{n:04d}.jpg")
    while os.environ.get("PREVIEW") and not os.path.exists(q(n)) and n > 0: n -= 1          # only while building: the nearest earlier draft
    return q(n)
def tv_render(anim, clip, soft=()):
    """TVPIC=<w>: render this scene as television pictures (4:3) into tv/, in grey, for clip c also in colour"""
    w = int(os.environ["TVPIC"]); sc.render.resolution_x, sc.render.resolution_y = w, w * 3 // 4; PO.P["vig"] = .16; os.environ["BSCALE"] = str(w / 1080 * .95); run(anim, soft=soft)
    for d in ("g", "c")[:2 if clip == "c" else 1]: os.makedirs(os.path.join(TVDIR, clip + d), exist_ok=True)
    for f in FRAMES_ARG():
        im = Image.open(os.path.join(sys.argv[1], f"f{f:05d}.png")).convert("RGB"); n = (f - 632) % LOOPN if clip == "c" else f; g = im.convert("L"); g.save(os.path.join(TVDIR, clip + "g", f"{n:04d}.jpg"), quality=74, optimize=True)
        if clip == "c": im.save(os.path.join(TVDIR, "cc", f"{n:04d}.jpg"), quality=74, optimize=True)
def FRAMES_ARG(): s = sys.argv[2]; return range(int(s.split("-")[0]), int(s.split("-")[1]) + 1) if "-" in s else [int(x) for x in s.split(",")]
# ================================================================ people (same clothes in every scene)
def pigtails(ch, col, tie_="#ffd23f"):
    m = soft(f"hair_{ch.name}", col)
    for s in (-1, 1):
        k = T.mesh_obj(f"{ch.name}_pt{s}", T.bm_sphere(1, 24, 16), m, "chars")
        for v in k.data.vertices: z = v.co.z; v.co = V((v.co.x * .070 * (1 - .35 * max(0, -z)), v.co.y * .062 * (1 - .35 * max(0, -z)), z * .115 - .05))
        k.location = (s * (RX * 1.10), .02, RZ * .16); k.rotation_euler = (0, -s * .55, 0); _add(ch, k, .011); b = T.ell(f"{ch.name}_pb{s}", (.034,) * 3, (s * RX * 1.02, .02, RZ * .26), sf("bob" + tie_[1:], tie_, gloss=.4), c="noline", seg=16, rings=10); _add(ch, b, .007)
def glasses(ch, col="#e2332f"):
    m = T.flat("gls" + col[1:], col); y = -RY * 1.02
    for s in (-1, 1): q = torus(f"{ch.name}_gl{s}", .072, .0085, (s * .070 + .004, y - .012, -.004), X90, m, c="noline", seg=32, rs=8); q.parent = ch.head; q.visible_shadow = False
    q = rod(ch.name + "_glb", V((-.006, y - .014, .008)), V((.014, y - .014, .008)), .0085, m, c="noline"); q.parent = ch.head
def bun(ch, col): q = T.ell(ch.name + "_bun", (.105, .10, .095), (0, .05, RZ * 1.20), soft("bun" + ch.name, col, shade=(.5, .5, .68), lo=0., hi=1.3, gloss=.2), c="chars", seg=24, rings=16); _add(ch, q)
def braces(ch, col="#d8323a"):
    fr = _tor(ch); m = sf("brc" + col[1:], col)
    for s in (-1, 1): o = patch(f"{ch.name}_br{s}", [(s * .075 - .014, s * .075 + .014, z) for z in (.15, .08, .0, -.08, -.14)], fr, .009, m, n=3); o.parent = ch.torso; _hull(o, .003, taper=0)
def flat_cap(ch, col="#7a5a3a"): return shell_hat(ch, "flat", col, .66, .20, .40, 1.10)
def grandma(name="gma", seed=9): a = Act(Char(name, shirt="#b04ac8", hair="#e6e0f0"), seed); bun(a.ch, "#e6e0f0"); glasses(a.ch, "#ff4f6a"); return a
def grandpa(name="gpa", seed=4): a = Act(Char(name, shirt="#ffc23a", hair="#d9d4e2", hair_style="none", moustache=True), seed); shell_hat(a.ch, "flat", "#2f8f6a", .60, -.05, .26, 1.08); braces(a.ch, "#e2332f"); return a
def boy(name="boy", seed=6): return Act(Char(name, shirt="#3f8fe0", stripes="#fff3d8", hair="#8a4a22", scale=.86), seed)
def girl(name="grl", seed=11): a = Act(Char(name, shirt="#ff6f3a", hair="#5a2f1e", scale=.86), seed); pigtails(a.ch, "#5a2f1e", "#2fd0b0"); return a
def redp(name, hair="#5a3420", seed=3, **k): return Act(Char(name, shirt="#e8352f", hair=hair, **k), seed)         # stadium: plain red shirts
def bluep(name, hair="#2b2430", seed=5, **k): return Act(Char(name, shirt="#2f6fe0", hair=hair, **k), seed)        # stadium: plain blue shirts
def tailor(name="tl", seed=7):
    a = Act(Char(name, shirt="#22a39a", hair="#3a2a40", moustache=True), seed); tie(a.ch, "#ffc23a", bow=True); fr = _tor(a.ch); m = sf("tape", "#ffd84a")
    for s in (-1, 1): o = patch(f"{name}_tp{s}", [(s * .062 - .016, s * .062 + .016, z) for z in (.165, .10, .03, -.05, -.11)], fr, .012, m, n=3); o.parent = a.ch.torso; _hull(o, .0035, taper=0)
    return a
def porter(name="pt", seed=8): a = Act(Char(name, shirt="#4a63d8", hair="#5a3a26", hair_style="none"), seed); peak_cap(a.ch, "#ffb52e", "#e2332f", "#2b2440", brass=False); return a
def kidnow(name="kd", seed=3): return Act(Char(name, shirt="#ff8a2e", hair="#3a2430"), seed)
def shade(name, rx, ry, loc, a=.34):
    """soft violet spot under a thing that stands or flies"""
    o = T.cyl(name, 1, .004, loc, T.flat(f"sb_shd{a}", "#2a1838", 1.0, a), c="noline", seg=36); o.scale = (rx, ry, 1); o.visible_shadow = False; return o
def bird(p, q): return V(p).lerp(V(q), .5)
