# Piggy bank Short in the Blender look: the pig (pink bank, storybook clay, Java terracotta, real one), coins, paper cut-outs, books, cast. Import after setting BLIGHT.
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "popcorn3d"))
_me = sys.modules.pop(__name__, None) if __name__ == "kit" else None      # barber3d has a kit.py too: the old engine must find its own one
from pc2 import *
from pc2 import _em, _hull, _cyl, _add, _tor
import char3d as C
if _me: sys.modules["kit"] = _me
X90 = (math.pi / 2, 0, 0)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def mk(n, c, **k): return soft("pb_" + n, c, **{**dict(shade=(.66, .54, .74), lo=0., hi=1.2), **k})
def tn(n, c, sh=SH, **k): return T.toon("pb_" + n, c, shadow=sh, **k)
def tagv(o, on): [setattr(q, "hide_render", not on) for q in [o, *o.children_recursive]]
def grade(gain=(1, 1, 1), sat=1.0):
    """colour of the whole picture (night = violet-blue); ink stays black. May change every frame, call after run() has built the compositor or any time in anim()"""
    ng = sc.compositing_node_group
    if ng is None: return
    for n in ng.nodes:
        if n.bl_idname == "CompositorNodeColorBalance": n.inputs["Color Gain"].default_value = (*gain, 1.0)
_RQ = []
def reach(f, a, s, w, tol=.03):
    """checker (env REACH): prints when a hand cannot get where it should; looked at once the frame is posed, in cams()"""
    if os.environ.get("REACH"): _RQ.append((f, a, s, V(w), tol))
_cams0 = cams
def cams(f, S):
    if _RQ:
        bpy.context.view_layer.update()
        for f_, a, s, w, tol in _RQ:
            d = (a.ch.hand_world(s) - w).length
            if d > tol: print(f"REACH {f_} {a.ch.name}{s} {d:.3f}", flush=True)
        _RQ.clear()
    return _cams0(f, S)
# ---------------------------------------------------------------- the pig
KIND = dict(pink=dict(col="#ff7fae", sh=(.80, .46, .70), dark="#f0558f", gloss=.85, rim="#d8437c"), clay=dict(col="#f08a35", sh=(.74, .50, .58), dark="#cf6420", gloss=.12, rim="#b9531c"),
            java=dict(col="#c4552e", sh=(.60, .46, .62), dark="#93361f", gloss=.0, rim="#7e2c1b"), real=dict(col="#f6b9a8", sh=(.78, .60, .72), dark="#e88f86", gloss=.0, rim="#c9786e"))
SLOTM = T.flat("pb_slot", "#2a0f1e"); EYEM = T.flat("pb_eye", "#1d101f"); GLINT2 = T.flat("pb_glint", "#ffffff", 1.0)
class Pig:
    """root = floor under the middle, face to -y; r = body radius: about 2.6 r long, 2.05 r high, slot along the back.
    pose(squash, yaw/pitch/tilt of the head, blink 0..1, brow: None | "sad" | "smug" | "angry" | "up", look=(x, z) pupils drift, mouth "flat" | "smile" | "o")"""
    BODY = (1.0, 1.18, .94); BZ = 1.12; HP = V((0, -.80, 1.40)); HR = (.70, .62, .66)
    def __init__(s, name="pig", kind="pink", r=.22, slot=True, wob=0., ol=None, ear=(1, 1), ring=False, slant=22):
        k = KIND[kind]; s.name = name; s.r = r; s.kind = kind; s.root = _em(name); s.b = _em(name + "_b"); s.b.parent = s.root; ol = ol or .010 * (r / .22) ** .7; s.ol = ol
        s.m = m = mk("pig_" + kind, k["col"], shade=k["sh"], gloss=k["gloss"], hi=1.25); s.dk = d = mk("pigd_" + kind, k["dark"], shade=k["sh"], gloss=k["gloss"] * .5); inkm = T.flat("limb_ink", INK); s.brows = []
        R = random.Random(len(name) + int(r * 1000))
        def put(o, par, h=ol): o.parent = par; _hull(o, h, taper=.25) if h else None; return o
        bo = T.mesh_obj(name + "_bo", T.bm_sphere(1, 56, 36), m, "noline"); a, b, c = s.BODY
        ph = [R.uniform(0, 6) for _ in range(4)]
        for v in bo.data.vertices:
            n = v.co.normalized(); w = 1 + wob * (.5 * math.sin(n.z * 7 + ph[0]) + .5 * math.sin(n.x * 4 + n.y * 5 + ph[1])); v.co = V((n.x * a * w, n.y * b * w, n.z * c * w)) * r
        bo.location = (0, 0, s.BZ * r); put(bo, s.b); s.body = bo; s.top = lambda x, y: s.BZ * r + c * r * math.sqrt(max(0, 1 - (x / a / r) ** 2 - (y / b / r) ** 2))
        for i, (x, y) in enumerate(((.46, -.62), (-.46, -.62), (.46, .58), (-.46, .58))):
            l = lathe(f"{name}_l{i}", [(0, 0), (.20 * r, 0), (.23 * r, .04 * r), (.25 * r, .55 * r), (0, .55 * r)], m, "noline", 24, smooth=True); l.location = (x * r, y * r, 0); put(l, s.b, ol * .9); t_ = lathe(f"{name}_h{i}", [(0, -.002), (.235 * r, -.002), (.245 * r, .10 * r), (0, .10 * r)], d, "noline", 24); t_.location = (x * r, y * r, .001); t_.parent = s.b
        pts = [V((.13 * r * math.sin(t * .62) * min(1, t / 3), (1.10 + .045 * t) * r, (1.35 + .12 * math.cos(t * .62) - .10 + .012 * t) * r)) for t in range(16)]
        bm = bmesh.new(); prev = None
        for i, p in enumerate(pts):
            q = (pts[min(i + 1, 15)] - pts[max(i - 1, 0)]).normalized(); u = q.cross(V((0, 0, 1))).normalized(); w_ = q.cross(u); rr = r * .060 * (1 - .5 * i / 15); ring_ = [bm.verts.new(p + (u * math.cos(math.tau * j / 8) + w_ * math.sin(math.tau * j / 8)) * rr) for j in range(8)]
            if prev: [bm.faces.new((prev[j], prev[(j + 1) % 8], ring_[(j + 1) % 8], ring_[j])) for j in range(8)]
            prev = ring_
        bm.faces.new(prev); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); put(T.mesh_obj(name + "_ta", bm, m, "noline"), s.b, ol * .8)
        sl_ = D2(slant)
        def on(x, y, off=0): q = math.sqrt(max(0, 1 - (y / b / r) ** 2)); t = sl_ + x / r; return V(((a * q + off) * r * math.sin(t), y, s.BZ * r + (c * q + off) * r * math.cos(t)))
        if slot:                                                       # the coin slot: raised lip and a dark opening on the back
            for nm, L, wd, off, mt in (("sr", .56, .200, .030, mk("rim_" + kind, k["rim"])), ("sl", .48, .115, .055, SLOTM)):
                bm = bmesh.new(); n = 12; rows = []
                for i in range(n + 1):
                    u = -1 + 2 * i / n; y = (.20 + u * L) * r; w_ = wd * r * (1 - abs(u) ** 6) ** .5 + .002 * r; rows.append([bm.verts.new(on(x, y, off)) for x in (-w_, -w_ * .5, 0, w_ * .5, w_)])
                for p, q in zip(rows, rows[1:]): [bm.faces.new((p[j], p[j + 1], q[j + 1], q[j])) for j in range(4)]
                bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
                if sum(f_.normal.z for f_ in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
                o = T.mesh_obj(f"{name}_{nm}", bm, mt, "noline"); o.parent = s.b
                if nm == "sr": bmesh_solid(o, .06 * r); _hull(o, ol * .55, taper=0)
        s.slot = on(0, .20 * r)
        if ring:                                                       # pressed line pattern of the terracotta
            for j, yy in enumerate((-.10, .72)):
                pr = []
                for i in range(33): t = -1.9 + 3.8 * i / 32; q = math.sqrt(1 - (yy / b) ** 2) * 1.012; pr.append(V((a * q * math.sin(t) * r, yy * r, s.BZ * r + c * q * math.cos(t) * r)))
                for i, (p, q) in enumerate(zip(pr, pr[1:])):
                    if j or not 14 < i < 25: o = rod(f"{name}_rg{j}{i}", p, q, .020 * r, d, c="noline"); o.parent = s.b
        # head
        s.h = _em(name + "_h"); s.h.parent = s.b; s.h.location = s.HP * r; ha, hb, hc = s.HR; hd = T.ell(name + "_hd", (ha * r, hb * r, hc * r), (0, 0, 0), m, c="noline", seg=44, rings=28); put(hd, s.h); s.hd = hd
        fy = lambda x, z: -hb * r * math.sqrt(max(0, 1 - (x / ha / r) ** 2 - (z / hc / r) ** 2)); s.eyes = []; s.glint = []
        for sx in (-1, 1):
            if ear[(sx + 1) // 2]:
                e = T.mesh_obj(f"{name}_e{sx}", T.bm_sphere(1, 24, 16), m, "noline")
                for v in e.data.vertices: z = v.co.z; w_ = .5 * (1 - z); v.co = V((v.co.x * .27 * (w_ ** .6 if z > 0 else 1), v.co.y * .10 - .16 * max(0, z) ** 2, z * .34)) * r
                e.location = V((sx * .40, .02, .60)) * r; e.rotation_euler = (.30, sx * .42, 0); put(e, s.h, ol * .85)
                i_ = T.mesh_obj(f"{name}_ei{sx}", T.bm_sphere(1, 16, 12), d, "noline")
                for v in i_.data.vertices: z = v.co.z; w_ = .5 * (1 - z); v.co = V((v.co.x * .15 * (w_ ** .6 if z > 0 else 1), v.co.y * .05 - .16 * max(0, z) ** 2 - .085, z * .22)) * r
                i_.parent = e
            ee = _em(f"{name}_ey{sx}"); ee.parent = s.h; x, z = sx * .27 * r, .13 * r; ee.location = (x, fy(x, z) - .012 * r, z); o = T.ell(f"{name}_eb{sx}", (.105 * r, .050 * r, .140 * r), (0, 0, 0), EYEM, c="noline", seg=24, rings=14); o.parent = ee; s.eyes.append(ee)
            g = T.ell(f"{name}_eg{sx}", (.038 * r, .02 * r, .045 * r), (-.030 * r, -.045 * r, .050 * r), GLINT2, c="noline", seg=14, rings=8); g.parent = ee
            lid = rod(f"{name}_li{sx}", V((x - .12 * r, fy(x, z) - .03 * r, z)), V((x + .12 * r, fy(x, z) - .03 * r, z)), .022 * r, inkm, c="noline"); lid.parent = s.h; s.glint.append(lid)
            br = _em(f"{name}_br{sx}"); br.parent = s.h; br.location = (x, fy(x, .36 * r) - .02 * r, .36 * r); q = T.ell(f"{name}_bq{sx}", (.14 * r, .025 * r, .032 * r), (0, 0, 0), inkm, c="noline", seg=18, rings=8); q.parent = br; s.brows.append(br)
            if kind in ("pink", "clay", "real"):
                xx, zz = sx * .47 * r, -.10 * r; q = T.ell(f"{name}_ck{sx}", (.095 * r, .02 * r, .062 * r), (xx, fy(xx, zz) + .012 * r, zz), T.flat("pb_ck_" + kind, dict(pink="#ff5f8f", clay="#e8622a", real="#f58f8f")[kind]), c="noline", seg=18, rings=8); q.rotation_euler = (0, 0, sx * .75); q.parent = s.h
        sn = lathe(name + "_sn", [(0, .30 * r), (.20 * r, .30 * r), (.245 * r, .26 * r), (.265 * r, 0), (0, 0)], d, "noline", 32, smooth=True); sn.scale = (1.12, .86, 1); sn.rotation_euler = X90; sn.location = (0, -hb * r * .80, -.10 * r); put(sn, s.h, ol * .85)
        for sx in (-1, 1): q = T.ell(f"{name}_no{sx}", (.050 * r, .02 * r, .078 * r), (sx * .105 * r, -hb * r * .80 - .30 * r, -.10 * r), SLOTM, c="noline", seg=16, rings=10); q.parent = s.h
        s.mouths = {}
        for nm, pp in (("flat", [(-.10, -.43), (.10, -.43)]), ("smile", [(-.17 + .034 * i, -.40 - .075 * math.sin(math.pi * i / 10)) for i in range(11)]), ("sad", [(-.13 + .026 * i, -.47 + .06 * math.sin(math.pi * i / 10)) for i in range(11)])):
            e = _em(f"{name}_m{nm}"); e.parent = s.h; s.mouths[nm] = e
            for i, (p, q) in enumerate(zip(pp, pp[1:])): o = rod(f"{name}_m{nm}{i}", V((p[0] * r, fy(p[0] * r, p[1] * r) - .012 * r, p[1] * r)), V((q[0] * r, fy(q[0] * r, q[1] * r) - .012 * r, q[1] * r)), .024 * r, inkm, c="noline"); o.parent = e
        s.pose()
    def at(s, x, y, z=0, yaw=0): s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, D2(yaw)); return s
    def pose(s, sq=1., yaw=0, pitch=0, tilt=0, blink=0, brow=None, look=(0, 0), mouth="flat", wide=1., lean=0, k=1.):
        """pitch > 0 looks up"""
        s.root.scale = (max(k, 0),) * 3; s.b.scale = (sq ** -.5, sq ** -.5, sq); s.b.rotation_euler = (lean, 0, 0); s.h.rotation_euler = (-D2(pitch), D2(tilt), D2(yaw)); r = s.r
        for ee, lid, x in zip(s.eyes, s.glint, (-.27, .27)):
            z = .13; ha, hb, hc = s.HR; xx, zz = x + look[0] * .07, z + look[1] * .06; ee.location = V((xx, -hb * math.sqrt(1 - (xx / ha) ** 2 - (zz / hc) ** 2) - .012, zz)) * r
            ee.scale = (wide, 1, max(.02, wide * (1 - blink))); tagv(ee, blink < .9); lid.hide_render = blink < .45
        for sx, br in zip((-1, 1), s.brows):
            tagv(br, brow is not None); z, a = dict(sad=(.40, .38), smug=(.37 if sx < 0 else .44, -.12), angry=(.34, -.42), up=(.47, .10)).get(brow, (.38, 0)); x = sx * .27; ha, hb, hc = s.HR
            br.location = V((x, -hb * math.sqrt(1 - (x / ha) ** 2 - (z / hc) ** 2) - .02, z)) * r; br.rotation_euler = (0, sx * a, 0)
        for n, e in s.mouths.items(): tagv(e, n == mouth)
    def w(s, p): return s.root.matrix_world @ s.b.matrix_basis @ V(p)
    def slotw(s): bpy.context.view_layer.update(); return s.w(s.slot)
    def coin_rot(s): return s.root.rotation_euler.z + math.pi / 2
    def hide(s): s.root.location = (0, 0, -30)
def bmesh_solid(o, t):
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=t); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free()
def pblink(f, seed=0, per=83): n = (f + seed * 31) % per; return (0, .6, 1, 1, .5)[n] if n < 5 else 0
def shards(name, pig, n=22, seed=3):
    """the pig's own shell in pieces: [(object, home in pig space, outward)]"""
    R = random.Random(seed); r = pig.r; out = []; inn = mk("shin_" + pig.kind, "#e08a5c", shade=(.62, .46, .60))
    for part, cen, rad, m in (("b", V((0, 0, pig.BZ)), pig.BODY, n), ("h", pig.HP, pig.HR, n // 3)):
        seeds = [V((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() for _ in range(m)]; bm0 = T.bm_sphere(1, 40, 26); bm0.normal_update(); G = {}
        for f_ in bm0.faces: c = f_.calc_center_median().normalized(); G.setdefault(max(range(m), key=lambda i: seeds[i].dot(c)), []).append([v.co.copy() for v in f_.verts])
        for i, fs in G.items():
            sc_ = lambda q: V((q.x * rad[0], q.y * rad[1], q.z * rad[2])) * r; home = sum((sc_(q) for f_ in fs for q in f_), V()) / sum(len(f_) for f_ in fs); bm = bmesh.new()
            for f_ in fs: bm.faces.new([bm.verts.new(sc_(q) - home) for q in f_])
            bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); d = sum((q.normal for q in bm.faces), V())
            if d.dot(home) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
            k = len(bm.faces); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.09 * r); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            for q in bm.faces: q.material_index = int(q.calc_center_median().dot(home) < -.03 * r * home.length)
            o = T.mesh_obj(f"{name}{part}{i}", bm, [pig.m, inn], "noline", smooth=False); _hull(o, pig.ol * .55, taper=0); out.append((o, cen * r + home, home.normalized()))
    return out
def crack(name, pig, pts, col="#ffe9b8", w=.030):
    """glued seam on the body: pts = (angle round the long axis from the top, y in r)"""
    a, b, c = pig.BODY; r = pig.r; q = [V((a * math.sqrt(1 - (y / b) ** 2) * math.sin(t), y, pig.BZ + c * math.sqrt(1 - (y / b) ** 2) * math.cos(t))) * r * 1.0 for t, y in pts]
    for i, (p, k) in enumerate(zip(q, q[1:])): o = rod(f"{name}{i}", p, k, w * r, T.flat("pb_glue" + col[1:], col), c="noline"); o.parent = pig.b
# ---------------------------------------------------------------- coins
def coin(name, r=.06, th=.018, holed=False):
    """gold coin, faces to -y / +y"""
    e = _em(name); m = GOLD if not holed else mk("bronze", "#e0a03a", shade=(.66, .46, .48), gloss=.5)
    if holed:
        bm = bmesh.new(); n = 32; R_ = []
        for i in range(n):
            t = math.tau * i / n; k = .30 / max(abs(math.cos(t)), abs(math.sin(t))); R_.append([bm.verts.new((q * r * math.cos(t), y * th / 2, q * r * math.sin(t))) for q, y in ((1, -1), (1, 1), (k, 1), (k, -1))])
        for i in range(n):
            for j in range(4): bm.faces.new((R_[i][j], R_[(i + 1) % n][j], R_[(i + 1) % n][(j + 1) % 4], R_[i][(j + 1) % 4]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name + "a", bm, m, "noline", smooth=False)
    else: o = _cyl(name + "a", r, th, (0, 0, 0), m, X90)
    A(e, o, .10 * r)
    for s in (-1, 1): q = torus(f"{name}t{s}", r * .80, r * .05, (0, s * th * .5, 0), X90, T.flat("pb_coinr", "#fff0a0" if not holed else "#ffd37a"), c="noline", seg=26, rs=6); q.parent = e
    if not holed:
        for s in (-1, 1): q = star(f"{name}s{s}", "#fff0a0"); q.scale = (r * .52,) * 3; q.location = (0, s * (th / 2 + .002), 0); q.parent = e
    return e
def fly(o, t, a, v, g=.010, floor=None, rot=(.3, .2, .1), k=1., life=90, rest=None):
    """thrown thing at t frames after it left point a with velocity v per frame; lies still on the floor"""
    if t <= 0 or t > life: show(o, 0); return
    tt = t; z = a[2] + v[2] * t - g * t * t / 2
    if floor is not None and z < floor: tt = (v[2] + math.sqrt(max(0, v[2] ** 2 + 2 * g * max(0, a[2] - floor)))) / g; z = floor
    o.location = (a[0] + v[0] * tt, a[1] + v[1] * tt, z); done = tt < t
    o.rotation_euler = tuple(q * tt for q in rot) if not (done and rest) else rest; show(o, k * (1 - ss((t - life + 6) / 6)))
# ---------------------------------------------------------------- paper cut-outs
def card(name, pts, draw, par=None, th=.03, px=700, edge=.05, c="noline", ol=.010, em=False):
    """upright paper cut-out in the xz plane, front to -y, root at (0, 0, 0) of its own space: pts = outline (x, z) counter-clockwise; draw(d, P, k) paints it: P(x, z) -> pixel, k = pixels per metre. The rim stays white like cut paper."""
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); z0, z1 = min(p[1] for p in pts), max(p[1] for p in pts); k = px / max(x1 - x0, z1 - z0); S_ = (int((x1 - x0) * k) + 2, int((z1 - z0) * k) + 2); P_ = lambda x, z: ((x - x0) * k, (z1 - z) * k)
    def fn(d, S): d.rectangle((0, 0, *S), fill="#fffaf0"); draw(d, P_, k); q = [P_(*p) for p in pts]; d.line(q + q[:2], fill="#fffaf0", width=max(3, int(2 * edge * k)), joint="curve")
    p = tex("pb_" + name, S_, fn); bm = bmesh.new(); uv = bm.loops.layers.uv.new(); a = [bm.verts.new((x, -th / 2, z)) for x, z in pts]; b = [bm.verts.new((x, th / 2, z)) for x, z in pts]; F_ = [bm.faces.new(a), bm.faces.new(b[::-1])]; n = len(pts); [bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    for f_ in bm.faces:
        for l in f_.loops: l[uv].uv = ((l.vert.co.x - x0) / (x1 - x0), (l.vert.co.z - z0) / (z1 - z0)) if abs(f_.normal.y) > .5 else (.0, .0)
    o = T.mesh_obj(name, bm, emit_tex("pbm_" + name, p) if em else T.toon("pbm_" + name, "#ffffff", tex=p, shadow=(.74, .68, .88), ao=False, grad=.4), c, smooth=False)
    if ol: _hull(o, ol, taper=0)
    if par: o.parent = par
    return o
def outline(fn, n=60): return [fn(i / n) for i in range(n)]
def rounded(w, h, r=.05, n=6, z=0): return [(sx * (w / 2 - r) + r * math.cos(a), z + h / 2 + sz * (h / 2 - r) + r * math.sin(a)) for sx, sz, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)) for a in [D2(a0 + 90 * i / n) for i in range(n + 1)]]
def c_house(name, w, h, col, roof, door="#8a4a2a", par=None, ol=.010):
    pts = [(-w / 2, 0), (w / 2, 0), (w / 2, h), (w * .62, h), (0, h + w * .62), (-w * .62, h), (-w / 2, h)]
    def dr(d, P, k):
        I = "#4a2a3a"; L = max(4, int(.018 * k)); d.polygon([P(x, z) for x, z in pts], fill=col); d.polygon([P(-w * .62, h), P(w * .62, h), P(0, h + w * .62)], fill=roof); d.line([P(-w * .62, h), P(w * .62, h)], fill=I, width=L)
        for i in range(1, 5):
            z = h + w * .62 * i / 5; q = w * .62 * (1 - i / 5); d.line([P(-q, z), P(q, z)], fill=I, width=max(2, L // 2))
        for x in (-w * .40, 0, w * .40): d.line([P(x, h * .52), P(x, h)], fill="#7a4a34", width=2 * L)
        d.line([P(-w / 2, h * .52), P(w / 2, h * .52)], fill="#7a4a34", width=2 * L)
        a, b = P(-w * .13, h * .44), P(w * .13, 0); d.rounded_rectangle((*a, b[0], b[1] + 20), int(.05 * k), fill=door, outline=I, width=L)
        for s in (-1, 1): a, b = P(s * w * .27 - w * .10, h * .84), P(s * w * .27 + w * .10, h * .62); d.rectangle((*a, *b), fill="#ffe08a", outline=I, width=L); m = (a[0] + b[0]) / 2; d.line((m, a[1], m, b[1]), fill=I, width=L); m = (a[1] + b[1]) / 2; d.line((a[0], m, b[0], m), fill=I, width=L)
    return card(name, pts, dr, par, ol=ol)
def c_blob(name, rad, col, spots=None, par=None, ol=.010, sx=1.25, seed=1, stem=None, em=False):
    """round bush, tree crown or cloud with a scalloped outline"""
    def fn(u): a = math.tau * u; q = rad * (1 + .10 * abs(math.sin(a * 3.5 + seed))); return (q * sx * math.cos(a), q * math.sin(a))
    pts = outline(fn, 84)
    if stem: pts = [p for p in pts if not (abs(p[0]) < .06 and p[1] < 0)]; i = max(range(len(pts)), key=lambda j: math.hypot(pts[j][0] - pts[j - 1][0], pts[j][1] - pts[j - 1][1])); pts = pts[:i] + [(-.06, -rad - stem), (.06, -rad - stem)] + pts[i:]
    def dr(d, P, k):
        d.polygon([P(*p) for p in pts], fill=col); R = random.Random(seed)
        if stem: a, b = P(-.07, -rad * .9), P(.07, -rad - stem - .1); d.rectangle((*a, *b), fill="#8a5230")
        for i in range(9): x, z = R.uniform(-.7, .7) * rad * sx, R.uniform(-.6, .7) * rad; q = rad * .22; a, b = P(x - q, z + q), P(x + q, z - q); d.arc((*a, *b), 200, 340, fill=spots or "#ffffff", width=max(3, int(.02 * k)))
    return card(name, pts, dr, par, ol=ol, em=em)
# ---------------------------------------------------------------- jars, books
def jar(name, r=.20, col=None, ol=.009):
    """plain orange clay jar, base at z = 0, 2.1 r high, open mouth of radius .55 r"""
    m = col or mk("jar", "#f08a35", shade=(.74, .50, .58), gloss=.15); o = lathe(name, [(0, 0), (.55 * r, 0), (.92 * r, .45 * r), (1.0 * r, .95 * r), (.86 * r, 1.45 * r), (.58 * r, 1.75 * r), (.56 * r, 1.88 * r), (.70 * r, 2.0 * r), (.70 * r, 2.1 * r), (.58 * r, 2.1 * r), (.50 * r, 1.88 * r), (.50 * r, 1.6 * r), (0, 1.6 * r)], m, "noline", 40, smooth=True); _hull(o, ol, taper=.2)
    d = _cyl(name + "d", .50 * r, .01, (0, 0, 1.72 * r), SLOTM); d.parent = o
    for i, z in enumerate((.70, .84)): t = torus(f"{name}r{i}", (.965 if i == 0 else .99) * r, .022 * r, (0, 0, z * r), (0, 0, 0), mk("jard", "#cf6420"), c="noline", seg=36, rs=6); t.parent = o
    return o
PAPER = tn("paper", "#fff3d8", (.80, .70, .82)); PAGEE = tn("pagee", "#f1dcae", (.76, .64, .76)); COVR = mk("cover", "#c8283c", gloss=.25); COVD = mk("coverd", "#ffc23a", gloss=.4)
def closed_book(name, w, d, h, col="#2f6fb0", ol=.007):
    """book lying flat, spine at -x, base at z = 0"""
    e = _em(name); m = mk("bk" + col[1:], col, gloss=.2); t = h * .14; A(e, box(name + "a", w, d, t, (0, 0, t / 2), m, .004), ol); A(e, box(name + "b", w, d, t, (0, 0, h - t / 2), m, .004), ol); A(e, box(name + "s", t * 1.3, d, h, (-w / 2, 0, h / 2), m, .004), ol); b = box(name + "p", w * .93, d * .92, h - 2 * t, (-.01 * w, 0, h / 2), PAGEE); b.parent = e
    for y in (-.3, .3): q = box(f"{name}g{y}", t * 1.5, d * .06, h * 1.02, (-w / 2 - t * .1, y * d, h / 2), COVD); q.parent = e
    return e
# ---------------------------------------------------------------- cast (same clothes in every scene)
def pigtails(ch, col, tie_="#ffd23f"):
    m = soft(f"hair_{ch.name}", col)
    for s in (-1, 1):
        k = T.mesh_obj(f"{ch.name}_pt{s}", T.bm_sphere(1, 24, 16), m, "chars")
        for v in k.data.vertices: z = v.co.z; v.co = V((v.co.x * .070 * (1 - .35 * max(0, -z)), v.co.y * .062 * (1 - .35 * max(0, -z)), z * .115 - .05))
        k.location = (s * (RX * 1.10), .02, RZ * .16); k.rotation_euler = (0, -s * .55, 0); _add(ch, k, .011); b = T.ell(f"{ch.name}_pb{s}", (.034, .034, .034), (s * RX * 1.02, .02, RZ * .26), mk("bob" + tie_[1:], tie_, gloss=.4), c="noline", seg=16, rings=10); _add(ch, b, .007)
def glasses(ch, col=INK, R=.062):
    m = T.flat("gl" + col[1:], col)
    for s in (-1, 1): o = torus(f"{ch.name}_gl{s}", R, .0075, (.004 + s * .064, -RY * 1.02, -.002), X90, m, c="noline", seg=30, rs=8); o.rotation_euler = (math.pi / 2, 0, s * .18); o.parent = ch.head
def bun(ch, col):
    k = T.mesh_obj(f"{ch.name}_bun", T.bm_sphere(1, 24, 16), soft(f"hair_{ch.name}", col), "chars"); k.scale = (.095, .085, .080); k.location = (0, .07, RZ * 1.18); _add(ch, k, .13)
def headcloth(ch, col="#7a4a9a", band="#ffc23a"):
    """Javanese folded head cloth: a low wrapped cap with a small knot at the back"""
    m = soft("hc" + col[1:], col, shade=(.58, .50, .72), lo=0., hi=1.3); z0 = RZ * .40
    o = lathe(ch.name + "_hc", [(0, .165), (RX * .55, .158), (RX * .92, .120), (RX * 1.07, .060), (RX * 1.09, -.004), (RX * 1.0, -.016), (0, -.016)], m, "chars", 48, smooth=True); o.rotation_euler = (.12, 0, 0); o.location = (0, .012, z0); _add(ch, o)
    b = lathe(ch.name + "_hcb", [(RX * 1.06, -.010), (RX * 1.115, -.010), (RX * 1.10, .034), (RX * 1.05, .034)], soft("hcb" + band[1:], band), "chars", 48); b.rotation_euler = (.12, 0, 0); b.location = (0, .012, z0); _add(ch, b, 0)
    for s in (-1, 1): q = T.ell(f"{ch.name}_hk{s}", (.050, .022, .032), (s * .045, RY * 1.12, z0 - .02), m, c="noline", seg=16, rings=10); q.rotation_euler = (0, -s * .4, 0); _add(ch, q, .008)
def sash(ch, col="#ffc23a"):
    """cloth over one shoulder"""
    fr = _tor(ch); m = mk("sash" + col[1:], col); o = patch(ch.name + "_sa", [(-.085, -.030, .165), (-.055, .010, .11), (-.020, .050, .05), (.015, .088, -.01), (.050, .118, -.07)], fr, .010, m, n=8); o.parent = ch.torso; _hull(o, .004, taper=0)
def girl(name="gi", seed=3): a = Act(Char(name, shirt="#ffc42e", hair="#7a3f22"), seed); pigtails(a.ch, "#7a3f22", "#e2466a"); return a
def potter(name="po", seed=5): a = Act(Char(name, shirt="#2f9d8a", hair="#6a4026", hair_style="none", moustache=True), seed); felt_hat(a.ch, "#e8a93a", "#c8323a"); apron(a.ch, "#fbf0dc"); return a
def villager(i, name): return [lambda: townswoman(name, "#7a4fa0", "#ffd98a", 6), lambda: townsman(name, "#3f7fd0", "#c8453a", 4, True), lambda: townswoman(name, "#e2566a", "#8fd0c0", 11), lambda: townsman(name, "#6fa83a", "#5a4fb0", 14)][i]()
def expert(i, name):
    """word experts of the records hall"""
    if i == 0: a = Act(Char(name, shirt="#7a3f8f", hair="#d9d4e2", moustache=True), 7); glasses(a.ch); tie(a.ch, "#ffc23a", bow=True)
    else: a = Act(Char(name, shirt="#1f9f9a", hair="#c9573a"), 12); bun(a.ch, "#c9573a"); glasses(a.ch, "#e2332f")
    return a
def jwoman(name="jw", seed=6): a = Act(Char(name, shirt="#e8604a", hair="#2b211e"), seed); bun(a.ch, "#2b211e"); sash(a.ch, "#ffd23f"); return a
def jman(name="jm", seed=9, col="#2f7fb8"): a = Act(Char(name, shirt=col, hair="#2b211e", hair_style="none", moustache=True), seed); headcloth(a.ch); sash(a.ch, "#f0a03a"); return a
def curator(i, name):
    """museum experts"""
    a = Act(Char(name, shirt=("#3f6fd8", "#e2466a", "#2fae7a")[i], hair=("#2b2430", "#e8b04a", "#b9b4c6")[i], moustache=i == 2), 5 + 6 * i); tie(a.ch, ("#ffc23a", "#fff3cf", "#e2332f")[i], bow=i != 0)
    if i != 1: glasses(a.ch, INK if i == 0 else "#ffc23a")
    return a
def magnifier(name, r=.11):
    """root = grip, glass along +z"""
    e = _em(name); A(e, rod(name + "h", V((0, 0, -.05)), V((0, 0, .15)), .016, WOODP, c="noline"), .005); A(e, torus(name + "r", r, .014, (0, 0, .15 + r), X90, GOLD, c="noline", seg=36, rs=10), .005); g = _cyl(name + "g", r * .97, .006, (0, 0, .15 + r), T.flat("pb_lens", "#bfe9ff", 1.0, .35), X90); g.parent = e; g.visible_shadow = False; return e
def mallet(name="ml"):
    """root = grip, handle along +z, wooden head across x at z = .40"""
    e = _em(name); A(e, rod(name + "h", V((0, 0, -.07)), V((0, 0, .40)), .017, WOODP, c="noline"), .006); A(e, _cyl(name + "b", .085, .24, (0, 0, .40), mk("mallet", "#c98a4a", shade=(.62, .46, .60)), (0, math.pi / 2, 0)), .009)
    for s in (-1, 1): q = torus(f"{name}r{s}", .086, .009, (s * .09, 0, .40), (0, math.pi / 2, 0), IRONP, c="noline", seg=28, rs=6); q.parent = e
    return e
def moth(name="mo"):
    e = _em(name); A(e, T.ell(name + "b", (.014, .014, .038), (0, 0, 0), sf("moth", "#8a7a9a"), c="noline", seg=12, rings=8), .005); w = []
    for s in (-1, 1): q = _em(f"{name}w{s}"); q.parent = e; o = T.ell(f"{name}g{s}", (.050, .008, .040), (s * .048, 0, .012), sf("mothw", "#e4d8f0"), c="noline", seg=16, rings=10); A(q, o, .005); w.append(q)
    return e, w
def flap(w, f, sp=1.9, a=.9): [setattr(q, "rotation_euler", (0, 0, s * a * math.sin(f * sp))) for s, q in zip((-1, 1), w)]
def heart(name, col="#ff4f7a"):
    pts = [(.055 * (16 * math.sin(t) ** 3) / 16, .055 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in [math.tau * i / 40 for i in range(40)]][::-1]
    bm = bmesh.new(); a = [bm.verts.new((x, -.012, z)) for x, z in pts]; b = [bm.verts.new((x, .012, z)) for x, z in pts]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % 40], a[(i + 1) % 40])) for i in range(40)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, T.flat("pb_heart" + col[1:], col), "noline"); _hull(o, .008, taper=0); return o
def confetti(name, n=60, seed=2):
    R = random.Random(seed); out = []
    for i in range(n): c_ = ("#ff5f6a", "#ffd23f", "#4fb0f0", "#6fd06a", "#b46ae0", "#fff6e0")[i % 6]; o = box(f"{name}{i}", .055, .006, .038, (0, 0, 0), T.flat("pb_cf" + c_[1:], c_)); _hull(o, .004, taper=0); out.append((o, R.uniform(0, 1), R.uniform(0, 1), R.uniform(0, 1)))
    return out
# ---------------------------------------------------------------- the storybook's painted pages (village: life size, hall: small)
PW, PY0, PY1 = 3.75, -1.75, 2.35
def book_ground(d, S):
    w, h = S; X = lambda x: (x + PW) / (2 * PW) * w; Y = lambda y: (PY1 - y) / (PY1 - PY0) * h
    d.rectangle((0, 0, w, h), fill="#fff3d8"); d.rounded_rectangle((X(-PW + .22), Y(PY1 - .10), X(PW - .22), Y(PY0 + .22)), 60, fill="#8fd368", outline="#e2566a", width=14); d.rounded_rectangle((X(-PW + .30), Y(PY1 - .10), X(PW - .30), Y(PY0 + .30)), 46, outline="#ffc23a", width=8)
    q = [(X(-PW + .32 + i * .1), Y(.10 + .16 * math.sin(i * .16))) for i in range(int((2 * PW - .64) / .1) + 1)]; r = [(x, y + h * .30) for x, y in q][::-1]; d.polygon(q + r, fill="#ffe2a0"); d.line(q, fill="#e0a850", width=10); d.line(r, fill="#e0a850", width=10); R = random.Random(3)
    for i in range(150):
        x, y = R.uniform(-3.3, 3.3), R.uniform(PY0 + .4, PY1 - .1)
        if -.95 < y < .35: d.ellipse((X(x) - 9, Y(y) - 5, X(x) + 9, Y(y) + 5), fill="#ecc070"); continue
        if i % 3: a, b = X(x), Y(y); [d.line((a + 10 * j, b, a + 16 * j, b - 22), fill="#5fae48", width=6) for j in (-1, 0, 1)]
        else: a, b = X(x), Y(y); [d.ellipse((a + 13 * math.cos(t) - 8, b + 13 * math.sin(t) - 8, a + 13 * math.cos(t) + 8, b + 13 * math.sin(t) + 8), fill=("#ffffff", "#ff8fb0", "#ffd23f")[i % 9 // 3]) for t in (0, 1.26, 2.5, 3.8, 5)]; d.ellipse((a - 6, b - 6, a + 6, b + 6), fill="#ff9a2e")
if os.environ.get("PREVIEW"):          # coarser shadows: preview only
    sun.data.shadow_maximum_resolution = .03; sc.eevee.shadow_resolution_scale = .25; sc.eevee.shadow_step_count = 2; sc.eevee.shadow_ray_count = 1
