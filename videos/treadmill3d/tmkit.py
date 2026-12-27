# "The treadmill was a punishment" in the Blender look: treadmills, the giant prison wheel, the yard, the goat, the cast. Import after setting BLIGHT.
# (called tmkit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
# Everything is in "noline" with its own ink hull, so the line pass stays off and no line can blink.
import os, sys, ast
_M = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_M, "..", "velcro3d")); sys.path.insert(1, os.path.join(_M, "..", "barber3d"))
import look as _LK
_LK.PRESETS["gym"] = dict(top="#2f8ae8", mid="#86ccff", hor="#e6f8ff", gnd="#7a86a8", sun=(.50, .74, -.62), col="#fff2d8", tint=(1.05, 1., .92), k=1.)
_LK.PRESETS["yard"] = dict(top="#1f78e0", mid="#66bcff", hor="#fff0cc", gnd="#d8a878", sun=(.46, .66, -.72), col="#fff0cc", tint=(1.06, 1.0, .90), k=1.)
_LK.PRESETS["works"] = dict(top="#1f78e0", mid="#66bcff", hor="#e8f8ff", gnd="#8a7a90", sun=(.52, .70, -.64), col="#ffe8c0", tint=(1.07, 1.0, .88), k=1.)
_LK.PRESETS["late"] = dict(top="#4a58d0", mid="#ff9a72", hor="#ffe08a", gnd="#b87a68", sun=(-.40, .64, -.70), col="#ffdca0", tint=(1.09, .98, .84), k=1.)
_LK.PRESETS["patent"] = dict(top="#2a3a6a", mid="#4a5a90", hor="#7a80b0", gnd="#3a3050", sun=(.52, .72, -.62), col="#ffe4b0", tint=(1.09, .99, .84), k=1.)
_LK.PRESETS["sixties"] = dict(top="#3a90ea", mid="#8accff", hor="#dcf2ff", gnd="#9a90a8", sun=(.48, .74, -.62), col="#ffedc8", tint=(1.07, 1., .90), k=1.)
from vkit import *
from vkit import _em, _hull, _cyl, _add, _tor, _solid
import vkit as _VK
N = TOT = 1365; TAU = math.tau; INKF = INKT = T.flat("limb_ink", INK); X90 = (math.pi / 2, 0, 0); Y90 = (0, math.pi / 2, 0)
def grab(path, *names):
    """take functions / classes out of another Short without running it (into this module)"""
    src = open(os.path.join(_M, "..", path)).read()
    for n in ast.parse(src).body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names: exec(compile(ast.get_source_segment(src, n), path, "exec"), globals())
grab("microwave3d/kit.py", "campath", "pick"); grab("playdoh3d/dkit.py", "Go", "wk", "floor"); grab("ketchup3d/mkit.py", "puff", "nopuff"); grab("slinky3d/kit.py", "pot", "pendant", "framed", "hb", "lth", "hrod", "tubeobj", "mt", "tn"); grab("frisbee3d/fkit.py", "ponytail")
_pufs = puffs
def dust(name, n=6, col="#fff0d8"): return [puffball(f"{name}{i}", [(0, 0, 0, .6), (.45, .1, -.08, .42), (-.42, 0, -.06, .44), (.05, -.1, .35, .42)], mk("puff" + col[1:], col, shade=(.80, .72, .86)), .09, 1., 14) for i in range(n)]
def camk(f, K, fst=8, foc=None):
    """gliding camera through keys (frame, position, look at, field of view[, roll])"""
    p = campath(f, K); q = V(p[3:6]); cams(f, [(f, 0, f + 1, V(p[:3]), q, p[6], V(p[:3]), q, p[6], p[7], fst, foc or q, 0)])
def on(o, k): [setattr(q, "hide_render", not k) for q in [o, *o.children_recursive]]
def spr(u, d=5.5, w=9.5): return 0. if u <= 0 else 1 - math.exp(-d * u) * math.cos(w * u)
def pl(f, *ks): return key(f, *ks, e=lambda t: t)          # straight lines between keys
def between(f, a, b, w=5): return ss((f - a) / w) * (1 - ss((f - b) / w))
def m_(n, c, **k): return mk("tm" + n, c, **k)
def ttex(n, p, uv=None, sh=SH, **k): return T.toon("tm_" + n, "#ffffff", tex=p, shadow=sh, **k)
def slab(name, sx, sy, sz, loc, mat, uv=1.7, ol=0, rot=None):
    """painted box; the texture keeps its size"""
    o = T.box(name, (sx, sy, sz), loc, mat, c="noline"); T.uv_box(o, uv); _hull(o, ol, taper=0) if ol else None
    if rot: o.rotation_euler = rot
    return o
CREAM = m_("cream", "#fff4dc", shade=(.80, .72, .84)); WOODK = m_("wood", "#c07a3e", shade=(.62, .48, .64)); WOODL = m_("woodl", "#f0b25a", shade=(.70, .52, .62)); WOODD = m_("woodd", "#8a4f34", shade=(.60, .48, .68)); STEELB = m_("steel", "#b8c6dc", shade=(.58, .58, .80), gloss=.6); IRONB = m_("iron", "#5a5f8a", shade=(.56, .54, .78), gloss=.4); GOLDK = m_("gold", "#ffc22e", shade=(.74, .52, .52), gloss=.5); DARKK = m_("dark", "#3a3358", shade=(.60, .56, .80), gloss=.3); REDK = m_("red", "#f0453c", shade=(.64, .44, .64), gloss=.3); TEALK = m_("teal", "#22b0a0", shade=(.54, .56, .76), gloss=.25)
# ================================================================ the striped shirt: colours of a finished soft() material become a pattern
STR1, STR2 = "#fff6e4", "#3d4aa6"
def _mt(N, L, op, a, b=None, c=None):
    n = N.new("ShaderNodeMath"); n.operation = op
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L.new(v, n.inputs[i])
    return n.outputs[0]
def _smooth(N, L, x, a, b):
    n = N.new("ShaderNodeMapRange"); n.interpolation_type = "SMOOTHSTEP"; n.inputs[1].default_value = a; n.inputs[2].default_value = b
    L.new(x, n.inputs[0]); return n.outputs[0]
def _colmix(N, L, F, a, b):
    n = N.new("ShaderNodeMix"); n.data_type = "RGBA"; L.new(F, n.inputs["Factor"])
    for k, v in (("A", a), ("B", b)):
        if isinstance(v, str): n.inputs[k].default_value = T.hexrgb(v)
        else: L.new(v, n.inputs[k])
    return n.outputs["Result"]
def pattern(m, shade, fn):
    """replace the two colours of a soft() material by fn(N, L, object x, y, z sockets) and its shaded version"""
    N_, L = m.node_tree.nodes, m.node_tree.links; mx = next(n for n in N_ if n.bl_idname == "ShaderNodeMix" and n.data_type == "RGBA" and not n.inputs["A"].is_linked and not n.inputs["B"].is_linked)
    tc = N_.new("ShaderNodeTexCoord"); s = N_.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], s.inputs[0]); c = fn(N_, L, *s.outputs[:3]); mu = N_.new("ShaderNodeMix"); mu.data_type = "RGBA"; mu.blend_type = "MULTIPLY"; mu.inputs["Factor"].default_value = 1.; L.new(c, mu.inputs["A"]); mu.inputs["B"].default_value = (*shade, 1); L.new(c, mx.inputs["A"]); L.new(mu.outputs["Result"], mx.inputs["B"]); return m
def stripes(ch, base=None):
    """prison stripes on the shirt. base = own colour first: then set(k) lets the stripes run down from the neck, k 0 .. 1"""
    n = "stripes_" + (ch.name if base else "all"); m = bpy.data.materials.get(n); sh = (.62, .60, .78)
    if not m:
        m = soft(n, "#ffffff", shade=sh, lo=0., hi=1.4)
        def fn(N_, L, x, y, z):
            s = _smooth(N_, L, _mt(N_, L, "SINE", _mt(N_, L, "MULTIPLY_ADD", z, TAU / .118, 1.2)), -.10, .10); c = _colmix(N_, L, s, STR2, STR1)
            if not base: return c
            k = N_.new("ShaderNodeValue"); k.name = "wipe"; k.outputs[0].default_value = 9.; return _colmix(N_, L, _smooth(N_, L, _mt(N_, L, "SUBTRACT", z, k.outputs[0]), -.004, .004), base, c)
        pattern(m, sh, fn)
    ch.torso.data.materials[0] = m; w = m.node_tree.nodes.get("wipe")
    return (lambda k: setattr(w.outputs[0], "default_value", lerp(.24, -.24, k))) if w else None
def pillbox(ch, col=STR1, band=STR2):
    """small round prisoner's cap"""
    z = RZ * .62; o = lathe(f"{ch.name}_pb", [(RX * .84, z - .03), (RX * .95, z - .03), (RX * .90, z + .11), (RX * .80, z + .135), (0, z + .14)], soft(f"pb_{col}", col, shade=(.72, .68, .84), lo=0., hi=1.3), "chars", 40, smooth=False); o.location = (0, .012, 0); _add(ch, o)
    b = lathe(f"{ch.name}_pbb", [(RX * .945, z + .004), (RX * .965, z + .004), (RX * .945, z + .058), (RX * .925, z + .058)], soft(f"pb_{band}", band, shade=(.62, .58, .80), lo=0., hi=1.3), "chars", 40); b.location = (0, .012, 0); _add(ch, b, 0)
def headband(ch, col="#c8ff2e"):
    """neon band round the head, just under the hair"""
    k = 1.115; z0, z1 = RZ * .34, RZ * .60; hr = lambda z: (1 - (z / RZ) ** 1.7) ** (1 / 1.7) * (1 + .125 * z / RZ); m = soft(f"hband{col}", col, shade=(.70, .80, .60), lo=-.3, hi=1.0); pr = [(RX * hr(z) * 1.0, z) for z in (z0, z1)]; bm = bmesh.new(); R_ = []
    for i in range(64):
        a = TAU * i / 64; R_.append([bm.verts.new((RX * hr(z) * q * math.cos(a) * (1.045 if math.cos(a) > 0 else 1), RY * hr(z) * q * math.sin(a), z)) for z, q in ((z0, .98), (z0, k), (lerp(z0, z1, .33), k + .012 + .030 * max(0, math.sin(a))), (lerp(z0, z1, .67), k + .022 + .045 * max(0, math.sin(a))), (z1, k + .012 + .055 * max(0, math.sin(a))), (z1, .98))])
    for i in range(64): [bm.faces.new((R_[i][j], R_[(i + 1) % 64][j], R_[(i + 1) % 64][(j + 1) % 6], R_[i][(j + 1) % 6])) for j in range(6)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{ch.name}_hb", bm, m, "chars"); _add(ch, o, .009)
    if os.environ.get("HBTUCK"):  # the fringe lies under the band, not over it (used for the closing shot)
        for h in [h for h in bpy.data.objects if h.type == "MESH" and h.name.startswith(ch.name) and "hair" in h.name]:
            print("HBTUCK", h.name, len(h.data.vertices), [m_.type for m_ in h.modifiers], min(v.co.z for v in h.data.vertices), z0, z1, flush=True)
            for v in h.data.vertices:
                z = v.co.z
                if z0 - .03 < z < z1 + .07 and z < RZ * .97:
                    q = math.hypot(v.co.x / RX, v.co.y / RY) / hr(z); w = min(1, (z - z0 + .03) / .03, (z1 + .07 - z) / .06); lim = 1.055
                    if q > lim: g = lerp(1, lim / q, w); v.co.x *= g; v.co.y *= g
        H_ = bpy.data.objects[f"{ch.name}_hair"]; bm = bmesh.new(); R_ = [[bm.verts.new((RX * hr(z) * q * math.cos(TAU * i / 64), RY * hr(z) * q * math.sin(TAU * i / 64), z)) for z, q in ((z0 + .01, 1.03), (z1, 1.04), (z1 + .03, 1.04), (z1 + .06, 1.02))] for i in range(64)]
        for i in range(64): [bm.faces.new((R_[i][j], R_[(i + 1) % 64][j], R_[(i + 1) % 64][j + 1], R_[i][j + 1])) for j in range(3)]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); f_ = T.mesh_obj(f"{ch.name}_hfill", bm, H_.data.materials[0], "chars"); _add(ch, f_, 0)
    return o
# ================================================================ treadmill, belt runs to +y, front to -y, somebody on it looks to -y; root on the floor
BELTZ = .150
class Mill:
    def __init__(s, name, col="#ff7a2e", side="#fff4dc", old=False, slot=True, eyes=False, k=1.):
        s.n = name; e = s.root = _em(name); s.old = old; e.scale = (k,) * 3; M, SD = m_("ml" + col[1:], col, gloss=.35), m_("ms" + side[1:], side, gloss=.2); s.k = k
        A(e, box(name + "bs", .70, 1.78, .085, (0, .02, .070), DARKK, .02), .010)
        bm_ = soft("belt_" + name, "#ffffff", shade=(.66, .60, .82), lo=0., hi=1.2)
        def fn(N_, L, x, y, z):
            s.off = N_.new("ShaderNodeValue"); yy = _mt(N_, L, "ADD", _mt(N_, L, "MULTIPLY", _mt(N_, L, "SUBTRACT", y, s.off.outputs[0]), TAU / .30), _mt(N_, L, "MULTIPLY", _mt(N_, L, "ABSOLUTE", x), -7.)); return _colmix(N_, L, _smooth(N_, L, _mt(N_, L, "SINE", yy), .72, .84), "#54508a" if not old else "#7a4a3a", "#8f8ad0" if not old else "#c88a5a")
        pattern(bm_, (.66, .60, .82), fn); bl = box(name + "bl", .52, 1.70, .05, (0, .02, BELTZ - .025), bm_, .012); bl.parent = e
        for x in (-1, 1): A(e, box(f"{name}sr{x}", .085, 1.76, .085, (x * .315, .02, .135), SD, .02), .008)
        for y in (-.86, .90): A(e, _cyl(f"{name}ro{y}", .058, .52, (0, y, .092), STEELB, Y90), .007)
        # hood in front, two uprights, handles, console on its own pivot
        hd = box(name + "hd", .74, .24, .22, (0, -.98, .135), M, .055); A(e, hd, .011); q = box(name + "hs", .50, .02, .045, (0, -1.103, .165), SD, .008); A(e, q, .006)
        for x in (-1, 1):
            P_ = [V((x * .335, -.95, .16)), V((x * .335, -.90, .46)), V((x * .325, -.80, .74)), V((x * .315, -.70, .82)), V((x * .315, -.52, .835)), V((x * .315, -.34, .82))]; P_ = [V(p) for p in resample(P_, 16)]; tubes(f"{name}up{x}", [P_], .026, SD if not old else STEELB, .008, e, 14); tubes(f"{name}gr{x}", [P_[-5:]], .034, DARKK, .007, e, 14)
        c = s.con = _em(name + "co"); c.parent = e; c.location = (0, -.79, .735); A(e, tubes(name + "cb", [[V((-.32, -.79, .735)), V((.32, -.79, .735))]], .020, STEELB, 0, None, 12), .007)
        A(c, box(name + "c0", .46, .085, .20, (0, -.005, .0), M, .035), .010); q = box(name + "c1", .34, .02, .12, (0, .047, .0), flatm("scr", "#7af0ff", 1.05), .004); q.parent = c; q.rotation_euler = (0, 0, 0)
        if not eyes: A(c, box(name + "c2", .26, .02, .05, (0, -.055, .0), SD, .008), .005)
        s.eyes = Eyes(name + "ey", .058, 1.12, c) if eyes else None
        if eyes: s.eyes.e.location = (0, -.052, .015)
        s.slot = V((-.56, -.16, .46))
        if slot:           # money box beside the belt with a slot on top
            b = s.box = _em(name + "bx"); b.parent = e; b.location = (-.56, -.16, 0); A(b, box(name + "b0", .17, .19, .34, (0, 0, .29), GOLDK, .025), .009); A(b, box(name + "b1", .10, .10, .20, (0, 0, .07), DARKK, .01), .007); q = box(name + "b2", .025, .13, .012, (0, 0, .4595), INKT, 0); q.parent = b; A(b, _cyl(name + "b3", .046, .02, (0, -.10, .33), REDK, X90), .005)
    def at(s, x, y, yaw=0, z=0.): s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, D2(yaw)); return s
    def belt(s, d): s.off.outputs[0].default_value = d % .30          # d = way the belt has gone to +y (local metres)
    def w(s, p): bpy.context.view_layer.update(); return s.root.matrix_world @ V(p)
def run_feet(ph, st=.30, lift=.13, w=.075, duty=.5):
    """feet on a belt: on the belt they go back with it, so nothing slides; ph counts double steps, belt way per ph = st / duty"""
    out = []
    for i, sx in ((0, 1), (1, -1)):
        p = (ph + .5 * i) % 1.
        if p < duty: out.append((sx * w, lerp(-st / 2, st / 2, p / duty), 0.))
        else: u = (p - duty) / (1 - duty); out.append((sx * w, st / 2 - st * (u * u * (3 - 2 * u)), lift * math.sin(math.pi * u) ** .9))
    return out
def tread(a, f, mill, ph, st=.30, lift=.10, duty=.5, dy=.02, run=0., belt=None, **k):
    """somebody walks / runs on a mill; belt speed fits the feet. returns nothing"""
    mill.belt(ph * st / duty * a.ch.scale if belt is None else belt); p = mill.root.location; a.at(p.x, p.y + dy, math.degrees(mill.root.rotation_euler.z), p.z + BELTZ * mill.k)
    s = math.sin(ph * TAU); b = abs(math.sin(ph * TAU)); k.setdefault("armL", (.215 + .05 * run, -.05 - (.11 + .09 * run) * -s, .60 + .16 * run + .05 * run * s)); k.setdefault("armR", (-.215 - .05 * run, -.05 - (.11 + .09 * run) * s, .60 + .16 * run - .05 * run * s)); a.pose(f, k.pop("expr", "smile"), legs=run_feet(ph, st, lift, .075, duty), bob=.012 + (.014 + .03 * run) * b, lean=k.pop("lean", .06 + .08 * run), **k)
def coin(n, r=.048): e = _em(n); A(e, _cyl(n + "a", r, .018, (0, 0, 0), GOLDK, X90), .006); q = torus(n + "b", r * .66, .0045, (0, -.0095, 0), X90, m_("goldd", "#d8871a"), c="noline", seg=24, rs=6); q.parent = e; return e
class Coins:
    """gold coins hopping from a pocket into a slot; they start inside the body and end inside the box, so none pops in or out"""
    def __init__(s, name, n=2, r=.048): s.o = [coin(f"{name}{i}", r) for i in range(n)]; [on(o, 0) for o in s.o]
    def reset(s): [on(o, 0) for o in s.o]
    def fly(s, i, u, a, b, h=.34, side=.10):
        o = s.o[i % len(s.o)]; ok = 0 < u < 1; on(o, ok)
        if ok: o.location = V(a).lerp(V(b), u) + V((side * math.sin(math.pi * u), -.02, h * 4 * u * (1 - u))); o.rotation_euler = (0, 0, lerp(.3, math.pi / 2, ss((u - .45) / .5)) + 0) ; o.rotation_euler = (u * 7.0 * (1 - ss((u - .5) / .3)), 0, lerp(0, math.pi / 2, ss((u - .5) / .4)))
# ================================================================ the giant wheel: axis along x, men on its back side (+y) look over it to the lens; q = steps gone
class Wheel:
    R, NS, ZC, L = 1.50, 26, 1.66, 5.0; DL = TAU / 26; T0 = D2(48)
    def __init__(s, name="wh"):
        s.root = _em(name); s.root.location = (0, 0, s.ZC); d, R_, L = s.DL, s.R, s.L; n0 = V((0, R_ * math.sin(s.T0), R_ * math.cos(s.T0))); n1 = V((0, R_ * math.sin(s.T0 - d), R_ * math.cos(s.T0 - d))); inn = V((0, n1.y + .012, n0.z)); s.n0, s.n1 = n0, n1
        rot = lambda p, j: Matrix.Rotation(d * j, 3, "X") @ p          # + about x: from the back up over the top to the front
        TR, RI = m_("tread", "#ffc565", shade=(.74, .54, .62)), m_("riser", "#c9763a", shade=(.64, .48, .64)); bm = bmesh.new(); A_, B_ = [], []
        for j in range(s.NS):
            for p in (rot(n0, j), rot(inn, j)): A_.append(bm.verts.new((-L / 2, p.y, p.z))); B_.append(bm.verts.new((L / 2, p.y, p.z)))
        m = len(A_)
        for i in range(m): f_ = bm.faces.new((A_[i], A_[(i + 1) % m], B_[(i + 1) % m], B_[i])); f_.material_index = i % 2
        EC = m_("tend", "#fff0c8", shade=(.76, .64, .74))
        for Q in (A_, B_): bm.faces.new(Q).material_index = 2
        o = T.mesh_obj(name + "st", bm, [TR, RI, EC], "noline", smooth=False); o.parent = s.root; me = o.data; b2 = bmesh.new(); b2.from_mesh(me); bmesh.ops.recalc_face_normals(b2, faces=b2.faces[:]); s0 = sum(f_.normal.dot(V((0, f_.calc_center_median().y, f_.calc_center_median().z))) for f_ in b2.faces if abs(f_.normal.x) < .5)
        if s0 < 0: bmesh.ops.reverse_faces(b2, faces=b2.faces[:])
        b2.to_mesh(me); b2.free(); s.o = o
        tubes(name + "ed", [[V((-L / 2, *rot(n0, j).yz)), V((L / 2, *rot(n0, j).yz))] for j in range(s.NS)], .013, INKT, 0, s.root, 6); tubes(name + "ei", [[V((-L / 2, *rot(inn, j).yz)), V((L / 2, *rot(inn, j).yz))] for j in range(s.NS)], .008, INKT, 0, s.root, 6)
        for x in (-L / 2, L / 2): pr = [V((x, *q.yz)) for j in range(s.NS) for q in (rot(n0, j), rot(inn, j))]; tubes(f"{name}ec{x}", [[a, b] for a, b in zip(pr, pr[1:] + pr[:1])], .014, INKT, 0, s.root, 6)
        CO = (("#22b0a0", "#ffe08a"), ("#22b0a0", "#ffe08a"))
        for sx, (c, sp) in zip((-1, 1), CO):
            e = _em(f"{name}d{sx}"); e.parent = s.root; e.location = (sx * (L / 2 + .02), 0, 0); D_ = m_("wd" + c[1:], c, shade=(.54, .54, .78)); SP = m_("wsp" + sp[1:], sp, shade=(.76, .58, .62)); q = _cyl(f"{name}q{sx}", R_ + .05, .10, (0, 0, 0), D_, Y90); bpy.data.objects.remove(q, do_unlink=True); q = T.cyl(f"{name}q{sx}", 1.24, .10, (0, 0, 0), D_, rot=Y90, c="noline", seg=72); q.parent = e; _hull(q, .016, taper=0)
            t = torus(f"{name}t{sx}", 1.20, .075, (sx * .05, 0, 0), Y90, SP, c="noline", seg=72, rs=10); A(e, t, .012)
            for i in range(8): a = TAU * i / 8; u = V((0, math.cos(a), math.sin(a))); A(e, tubes(f"{name}s{sx}{i}", [[u * .20 + V((sx * .055, 0, 0)), u * 1.18 + V((sx * .055, 0, 0))]], .052, SP, 0, None, 10), .012)
            A(e, T.cyl(f"{name}h{sx}", .26, .20, (sx * .05, 0, 0), REDK, rot=Y90, c="noline", seg=36), .013); A(e, T.cyl(f"{name}g{sx}", .10, .34, (sx * .12, 0, 0), IRONB, rot=Y90, c="noline", seg=24), .010)
    def turn(s, q): s.root.rotation_euler = (-(q % s.NS) * s.DL, 0, 0)
    def foot(s, o):
        """(y, z, tilt) of the middle of the tread that is o steps past the standing place"""
        y, z = (s.n0.y + s.n1.y) / 2 + .02, s.n0.z; r, a = math.hypot(y, z), math.atan2(y, z) + o * s.DL; return r * math.sin(a), s.ZC + r * math.cos(a), -o * s.DL
YM, ZM = 1.085, Wheel.ZC + .745; RAILY, RAILZ = .735, ZM + .775        # where the men stand; the rail
def climb(a, f, x, q, wh, sway=0., hands=True, k=None, dz=0., **kw):
    """man at x on the wheel after q steps: at a whole q he stands on two steps; first half of a step: the low foot swings up two steps; second half: he sinks with the wheel"""
    c = a.ch.scale; n = math.floor(q); u = q - n; g = clamp(u / .5); lo, hi = wh.foot(u + 1), wh.foot(u - 1); st = wh.foot(u); e = g * g * (3 - 2 * g); sw = (lerp(lo[0], hi[0], e) + .05 * math.sin(math.pi * g), lerp(lo[1], hi[1], e ** .8) + .11 * math.sin(math.pi * g), 0.) if g < 1 else hi; F_ = (sw, st) if n % 2 == 0 else (st, sw)
    lift = .125 * math.sin(math.pi * clamp(u * 1.1)); z0 = ZM + dz; a.at(x, YM, 0, z0); lg = [(sx * .078, (p[0] - YM) / c, (p[1] - z0) / c) for sx, p in zip((1, -1), F_)]
    if hands: kw.setdefault("armL", V((x + .185 * c, RAILY + .012, RAILZ + .040))); kw.setdefault("armR", V((x - .185 * c, RAILY + .012, RAILZ + .040)))
    a.pose(f, kw.pop("expr", "neutral"), legs=lg, bob=lift / c + kw.pop("bob", 0), lean=kw.pop("lean", .05), **kw)
    for s_, p in zip("LR", F_): a.ch.foot[s_].rotation_euler = (p[2] * .8, 0, (-.2 if s_ == "L" else .2))
def wheelframe(name="wf"):
    """wooden trestles at both ends and the rail the men hold"""
    X = Wheel.L / 2 + .52; e = _em(name); W_ = WOODK
    for sx in (-1, 1):
        x = sx * X
        for y in (-1.25, 1.25): A(e, tubes(f"{name}l{sx}{y}", [[V((x, y, -.06)), V((x, y * .06, Wheel.ZC + .10))]], .085, W_, 0, None, 12), .013)
        A(e, box(f"{name}c{sx}", .14, 1.72, .14, (x, 0, .52), W_, .02), .012); A(e, T.cyl(f"{name}b{sx}", .17, .20, (x, 0, Wheel.ZC), IRONB, rot=Y90, c="noline", seg=28), .012)
        xr = sx * (X + .14); A(e, tubes(f"{name}p{sx}", [[V((xr, 1.62, -.06)), V((xr, 1.50, 2.2)), V((xr, 1.24, 3.0)), V((xr, RAILY, RAILZ))]], .060, W_, 0, None, 12), .012)
    A(e, tubes(name + "r", [[V((-X - .30, RAILY, RAILZ)), V((X + .30, RAILY, RAILZ))]], .036, REDK, 0, None, 14), .010); [A(e, E_(f"{name}k{sx}", (.06,) * 3, (sx * (X + .32), RAILY, RAILZ), GOLDK, e, 0), .009) for sx in (-1, 1)]; return e
# ================================================================ the prison yard: round towers, peach stone, flower boxes, blue sky
YW = 4.6; WH_ = 3.3
def stonewall(name, base="#ffc9a0", seam="#d8926a", n=8): return ttex(name, P.tiles("tm_" + name, base, seam, n, bond=.5, seed=4, jit=7), sh=(.66, .54, .76))
def barwin(name, x, z, y, w=.62, h=.78, flowers=True, col="#fff4dc"):
    """barred window with a flower box"""
    A(None, box(name + "g", w, .06, h, (x, y - .01, z), m_("wing", "#4a4a90", shade=(.7, .66, .9)), 0), 0); lattice(name + "f", [(x - w / 2 - .09, x - w / 2 + .01), (x + w / 2 - .01, x + w / 2 + .09)], [(z - h / 2 - .09, z - h / 2 + .01), (z + h / 2 - .01, z + h / 2 + .09)], y - .10, y + .05, m_("wf" + col[1:], col), .011)
    tubes(name + "b", [[V((x + w * k, y - .075, z - h / 2 - .02)), V((x + w * k, y - .075, z + h / 2 + .02))] for k in (-.25, 0, .25)], .024, IRONB, .008)
    if flowers:
        ib(name + "x", w + .20, .20, .16, (x, y - .20, z - h / 2 - .12), m_("fbox", "#2f9ad8"), .02, .010); q = puffball(name + "l", [(x - w / 2 + w * i / 4, y - .22, z - h / 2 + .01, .10) for i in range(5)], m_("fleaf", "#4fb84a", shade=(.5, .6, .74)), .010, 1., 12)
        for i in range(4): E_(f"{name}o{i}", (.055, .05, .055), (x - w * .38 + w * .76 * i / 3, y - .32, z - h / 2 + .06 + .03 * (i % 2)), m_("fl" + str(i % 2), ("#ff5f8a", "#ffd23a")[i % 2]), None, .007, seg=14, rings=10)
def tower(name, x, y, r=1.0, h=4.6, roof="#e8483f", seed=0):
    q = T.cyl(name + "b", r, h + .3, (x, y, h / 2 - .15), stonewall("twr", "#ffb98a", "#cf8460", 7), c="noline", seg=48); me = q.data; uv = me.uv_layers.new().data if not me.uv_layers else me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices: v = me.vertices[me.loops[li].vertex_index].co; a = math.atan2(v.x, -v.y); a = a - TAU if (p.center.x < 0 and a > 2.9) else a + TAU if (p.center.x > 0 and a < -2.9) else a; uv[li].uv = (a * r / 1.6, v.z / 1.6)
    _hull(q, .018, taper=0); lath(name + "k", [(r * 1.0, h - .10), (r * 1.14, h - .06), (r * 1.14, h + .14), (r * .9, h + .16)], CREAM, (x, y, 0), .015, None, 48, False)
    o = lathe(name + "r", [(0, h + 1.75), (r * .62, h + .95), (r * 1.30, h + .10), (r * 1.18, h + .06), (0, h + .1)], m_("rf" + roof[1:], roof, shade=(.62, .46, .68)), "noline", 48, smooth=False); o.data.materials.append(m_("rfw", "#fff4dc"))
    for p in o.data.polygons: p.material_index = int(math.floor((math.atan2(p.center.y, p.center.x) / TAU + 1) * 8) % 2)
    o.location = (x, y, 0); _hull(o, .018, taper=0); E_(name + "n", (.10,) * 3, (x, y, h + 1.80), GOLDK, None, .012)
    zw = h * .62; e = _em(name + "w"); w_ = .46; A(e, box(name + "w0", w_ + .16, .14, .92, (0, 0, 0), CREAM, .02), .011); q = box(name + "w1", w_, .05, .74, (0, -.07, 0), m_("wing", "#4a4a90"), 0); q.parent = e; A(e, tubes(name + "w2", [[V((k, -.115, -.38)), V((k, -.115, .38))] for k in (-.13, 0, .13)], .022, IRONB, 0, None, 10), .007); a = clamp(-x * .16, -.7, .7); e.location = (x + r * math.sin(a), y - r * math.cos(a) + .02, zw); e.rotation_euler = (0, 0, a)
def yardset(gate=False, sky_=("#2f86ea", "#6cc0ff", "#bfe6ff", "#fff0c8"), clouds=((.18, .30, 1.), (.52, .16, .8), (.80, .34, 1.1), (.36, .52, .7), (.66, .58, .8)), towers=True):
    """returns the two sliding wall halves when gate=True"""
    def fn(d, S): gradient(d, S, *sky_); clouds_(d, S, clouds)
    o = pic("sky", tex("tm_sky" + sky_[0][1:], (2000, 1300), fn), 60, 34, (0, 30, 12), d=.02); o.visible_shadow = False
    for q in (-1, 1): a = D2(62); o = pic(f"sky{q}", tex("tm_sky" + sky_[0][1:], (2000, 1300), fn), 60, 34, (q * (29.9 + 30 * math.cos(a)), 30.02 - 30 * math.sin(a), 12), d=.02); o.rotation_euler = (0, 0, -q * a)
    slab("ground", 30, 26, .1, (0, -.6, -.05), ttex("yardg", P.tiles("tm_yardg", "#ffd9a4", "#dba876", 7, bond=.5, seed=6), sh=(.66, .56, .78)), 1.8)
    G = []; M = stonewall("wall"); CP = m_("coping", "#fff0d4")
    def piece(nm, x0, x1): e = _em(nm); a = slab(nm + "w", x1 - x0, .36, WH_ + .2, ((x0 + x1) / 2, YW + .18, WH_ / 2 - .1), M, 1.7, .016); a.parent = e; A(e, box(nm + "c", x1 - x0 + .02, .52, .18, ((x0 + x1) / 2, YW + .18, WH_ + .04), CP, .03), .014); return e
    if gate: G = [piece("gl", -3.0, 0.), piece("gr", 0., 3.0)]
    else: piece("gm", -3.0, 3.0)
    piece("wl", -12, -2.94).location.y = -.07; piece("wr", 2.94, 12).location.y = -.07
    for i, x in enumerate((-4.6, 4.6, -7.4, 7.4)): barwin(f"bw{i}", x, 1.95, YW - .07)
    if towers: tower("tl", -5.9, YW + 1.2, 1.15, 4.9, "#e8483f"); tower("tr", 5.9, YW + 1.2, 1.15, 4.9, "#2f8fe0")
    return G
def clouds_(d, S, L):
    w, h = S
    for x, y, k in L:
        for c, dy in (("#e2f1ff", .012 * k * w), ("#ffffff", 0)):
            for dx, ddy, r in ((-.075, .008, .026), (-.040, -.010, .038), (.0, -.022, .046), (.043, -.010, .036), (.078, .008, .024), (-.015, .010, .038), (.03, .010, .033)): X, Y, q = w * x + dx * k * w, h * y + ddy * k * w + dy, r * k * w; d.ellipse((X - q, Y - q * .82, X + q, Y + q * .82), fill=c)
def wheelset():
    """yard + wheel + mill house + clock; returns (wheel, clock hands)"""
    yardset(); w = Wheel(); wheelframe(); x0, x1 = 3.78, 8.4; M = stonewall("mill", "#ffb0a0", "#cc7a78", 8); q = slab("mh", x1 - x0, 3.6, 5.3, ((x0 + x1) / 2, .1, 2.55), M, 1.7, .018); RF = m_("mroof", "#3f7fe0", shade=(.58, .52, .74)); bm = bmesh.new(); P_ = [(x0 - .3, -2.0, 5.1), (x1 + .3, -2.0, 5.1), (x1 + .3, 2.2, 5.1), (x0 - .3, 2.2, 5.1), (x0 - .1, .1, 6.6), (x1 + .1, .1, 6.6)]; v = [bm.verts.new(p) for p in P_]
    for f_ in ((0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (3, 2, 1, 0)): bm.faces.new([v[i] for i in f_])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("mhr", bm, RF, "noline", smooth=False); _hull(o, .018, taper=0); barwin("mw0", 6.7, 3.4, -1.7, .7, .8); ib("md", .95, .10, 1.9, (7.3, -1.72, .95), REDK, .03, .013)
    A(w.root, _cyl("axl", .085, 1.6, (3.35, 0, 0), IRONB, Y90), .010); lath("axr", [(.10, 0), (.24, 0), (.24, .07), (.10, .07)], IRONB, (x0 - .06, 0, w.ZC), .010, None, 32, False, Y90)
    # clock on its own little gable, on the wall
    cx, cz = 3.55, 4.18; ib("ck0", 1.10, .40, 1.45, (cx, YW + .12, cz - .15), stonewall("mill", "#ffb0a0", "#cc7a78", 8), .02, .014); bm = bmesh.new(); v = [bm.verts.new((cx + a, y, z)) for y in (YW - .16, YW + .42) for a, z in ((-.72, cz + .56), (.72, cz + .56), (0, cz + 1.16))]
    for f_ in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)): bm.faces.new([v[i] for i in f_])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("ckr", bm, m_("rfe8", "#e8483f"), "noline", smooth=False); _hull(o, .014, taper=0); y = YW - .12
    A(None, _cyl("ckf", .46, .08, (cx, y, cz), m_("ckface", "#fffaf0"), X90), .012); A(None, torus("ckt", .46, .045, (cx, y - .03, cz), X90, GOLDK, c="noline", seg=48, rs=10), .010)
    for i in range(12): a = TAU * i / 12; k = .05 if i % 3 else .09; q = box(f"ckn{i}", .022 if i % 3 else .034, .012, k, (cx + .36 * math.sin(a), y - .046, cz + .36 * math.cos(a)), INKT, 0); q.rotation_euler = (0, a, 0)
    H = []
    for i, (L, w_, c) in enumerate(((.21, .050, INKT), (.32, .034, REDK))): e = _em(f"ckh{i}"); e.location = (cx, y - .062 - .022 * i, cz); q = box(f"ckb{i}", w_, .014, L, (0, 0, L * .42), c, .004); q.parent = e; H.append(e)
    E_("ckc", (.04, .03, .04), (cx, y - .10, cz), GOLDK, None, .006); return w, H
# ================================================================ the goat
class Goat(Pet):
    """white mountain goat: the shared four-legged friend with horns, a beard and side ears"""
    def __init__(s, name="goat", k=1.):
        keep = {q: getattr(_VK, q) for q in ("CAT1", "CAT2", "PINKN")}; _VK.CAT1 = m_("goat", "#ffd9a0", shade=(.74, .60, .70)); _VK.CAT2 = m_("goat2", "#fff6e8", shade=(.74, .70, .84)); _VK.PINKN = m_("goatn", "#e88a9a")
        super().__init__(name, "cat", k); [setattr(_VK, q, v) for q, v in keep.items()]
        for o in s.h.children_recursive:
            if "_wk" in o.name: o.hide_render = True; o.scale = (0, 0, 0)
        HN = m_("horn", "#b8874a", shade=(.62, .50, .64)); zc = s.HC.z
        for x in (-1, 1): tubes(f"{name}hn{x}", [[V((x * (.055 + .012 * i), .02 + .030 * i + .004 * i * i, zc + .13 + .050 * i - .0062 * i * i)) for i in range(8)]], .030, HN, .008, s.h, 12, .010)
        for (e, x) in s.ears: e.location = (x * .165, .02, zc + .03); e.scale = (1, 1, .9)
        o = lath(name + "bd", [(0, -.15), (.012, -.13), (.034, -.06), (.040, 0), (0, .01)], m_("goat2", "#fff6e8"), (0, -.150, zc - .115), .007, s.h, 16); s.t.scale = (1, .8, .55)
    def pose(s, *a, **k):
        super().pose(*a, **k)
        for e, x in s.ears: e.rotation_euler = (0, x * (1.65 + .10 * math.sin((a[0] if a else 0) * .3)), 0)
_ACT0 = Act.pose
def _dpose(s, *a, **k):
    for q in ("head_yaw", "head_tilt", "head_nod"):
        if q in k: k[q] = D2(k[q])
    return _ACT0(s, *a, **k)
Act.pose = _dpose          # in this Short head angles are given in degrees
# ================================================================ paper with the drawing of the wheel
def wheelplan(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff0cc"); I = "#3a4aa0"; r = random.Random(2)
    for i in range(1, 9): d.line((w * i / 9, 0, w * i / 9, h), fill="#f4deb0", width=3)
    for i in range(1, 16): d.line((0, h * i / 16, w, h * i / 16), fill="#f4deb0", width=3)
    cx, cy, R_ = w * .5, h * .56, w * .335; d.line((cx, cy, cx - w * .30, h * .86), fill=I, width=26); d.line((cx, cy, cx + w * .30, h * .86), fill=I, width=26); d.line((w * .10, h * .86, w * .90, h * .86), fill=I, width=22); n = 20; pts = []
    for i in range(n): a = TAU * i / n; b = TAU * (i + 1) / n; pts += [(cx + R_ * math.cos(a), cy + R_ * math.sin(a)), (cx + (R_ - 62) * math.cos(b), cy + (R_ - 62) * math.sin(b))]
    d.polygon(pts, fill="#ffd98a"); d.line(pts + pts[:2], fill=I, width=17, joint="curve"); d.ellipse((cx - R_ * .72, cy - R_ * .72, cx + R_ * .72, cy + R_ * .72), outline=I, width=13)
    for i in range(8): a = TAU * i / 8 + .2; d.line((cx, cy, cx + R_ * .72 * math.cos(a), cy + R_ * .72 * math.sin(a)), fill=I, width=13)
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill="#ff8a6a", outline=I, width=15)
    for a_, s_ in ((-62, 1.), (-100, 1.)):
        a = D2(a_); x, y = cx + R_ * math.cos(a), cy + R_ * math.sin(a); q = 118 * s_; d.line((x, y, x + 6, y - q * .75), fill=I, width=15); d.line((x + 6, y - q * .75, x + 34, y - 6), fill=I, width=15); d.ellipse((x - 34, y - q * 1.62, x + 40, y - q * .72), fill="#ffffff", outline=I, width=14)
    d.arc((cx - R_ * 1.27, cy - R_ * 1.27, cx + R_ * 1.27, cy + R_ * 1.27), 150, 205, fill="#e8483f", width=20); ax, ay = cx + R_ * 1.27 * math.cos(D2(150)), cy + R_ * 1.27 * math.sin(D2(150)); d.polygon([(ax - 50, ay - 26), (ax + 44, ay - 40), (ax + 10, ay + 56)], fill="#e8483f"); d.rectangle((14, 14, w - 14, h - 14), outline="#e0b878", width=10)
def plan_tex(): return tex("tm_plan", (1080, 1920), wheelplan)
class Card:
    """flat picture held in front of the lens. put(corner function) with fn(u, v) -> world point"""
    def __init__(s, name, path, em=1.):
        n, m = 10, 16; F_ = [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(m) for i in range(n)]; s.uv = [(i / n, j / m) for j in range(m + 1) for i in range(n + 1)]; s.d = Dyn(name, len(s.uv), F_, emit_tex(name + "_m", path, em)); me = s.d.o.data; uv = me.uv_layers.new().data
        for l in me.loops: u, v = s.uv[l.vertex_index]; uv[l.index].uv = (u, 1 - v)
        s.d.o.visible_shadow = False
    def put(s, fn): hide(s.d.o, fn is None); s.d.set([tuple(fn(u, v)) for u, v in s.uv]) if fn else None
# ================================================================ cast (same clothes in every scene)
def hero(name="hero", seed=3):
    """today's runner: orange shirt that can turn into stripes, neon headband"""
    a = Act(Char(name, shirt="#ff7a2e", hair="#4a2a26"), seed); a.stripe = stripes(a.ch, "#ff7a2e"); headband(a.ch); return a
GYM_ = (("#e8437a", "#2b2430", "p"), ("#8a5cf0", "#d9843a", None), ("#22a86a", "#3a2a30", "m"), ("#ffc22e", "#7a3f22", "b"), ("#2f9ae8", "#2b2430", "h"), ("#ff8fb0", "#8a4a2a", "p"))
def gymmer(i, name):
    sh, hr, k = GYM_[i % 6]; a = Act(Char(name, shirt=sh, hair=hr, moustache=k == "m"), 5 + 7 * i)
    if k == "p": ponytail(a.ch, hr)
    if k == "b": bun(a.ch, hr)
    if k == "h": headband(a.ch, "#ff5f9a")
    if k == "m": plump(a.ch, 1.28)
    return a
PR_ = (("none", "cap", 0, 1.), ("mop", "", 0, .96), ("none", "cap", 1, 1.04), ("mop", "", 1, .98), ("none", "cap", 2, 1.), ("mop", "", 0, 1.03), ("none", "cap", 0, .94), ("mop", "", 2, 1.))
def prisoner(i, name=None):
    """eight men in comic stripes, each with his own hair, cap or moustache"""
    st, cap, mo, sc_ = PR_[i % 8]; hr = ("#3a2a30", "#c8642a", "#6a3d22", "#2b2430", "#8a4a2a", "#e0b040", "#3a2a30", "#a8a4b8")[i % 8]; a = Act(Char(name or f"pr{i}", shirt=STR1, hair=hr, hair_style=st, moustache=mo == 1, scale=sc_), 3 + 7 * i); stripes(a.ch)
    if cap: pillbox(a.ch, *((STR1, STR2), (STR2, STR1))[i // 2 % 2])
    if mo == 2: walrus(a.ch, hr)
    if i == 5: plump(a.ch, 1.25)
    return a
def engineer_(name="en", seed=5):
    """the engineer of 1818: tall violet hat, green coat, side whiskers"""
    a = Act(Char(name, shirt="#1f9a78", hair="#9a5a2a", hair_style="none"), seed); top_hat(a.ch, "#5a3aa0", "#ffc23a"); walrus(a.ch, "#9a5a2a"); tie(a.ch, "#ff5a4a", bow=True); return a
def guard_(name="gu", seed=8): a = Act(Char(name, shirt="#2f55b8", hair="#5a3526", hair_style="none", moustache=True), seed); peak_cap(a.ch, "#2f55b8", "#ffc23a", "#241a3a", brass=False); return a
def judge(name="ju", seed=6): a = Act(Char(name, shirt="#e0342f", hair="#efe9de", hair_style="none", scale=1.12), seed); wig(a.ch, "#fff8ec"); return a
def inventor(name="iv", seed=4): a = Act(Char(name, shirt="#ff9a2e", hair="#6a3522", hair_style="none", moustache=True), seed); bowler(a.ch, "#6a4032", "#ffc23a"); tie(a.ch, "#2f7fd8", bow=True); return a
def clerk_(name="cl", seed=9): a = Act(Char(name, shirt="#5a6fe0", hair="#d8d2e4"), seed); specs(a.ch, .061, "#5a2f3a"); tie(a.ch, "#ff5a6a"); return a
def dad60(name="dad", seed=4): a = Act(Char(name, shirt="#2fa39a", hair="#6a3a22", moustache=True), seed); return a
def mum60(name="mum", seed=7):
    a = Act(Char(name, shirt="#ff5f9a", hair="#e0862e"), seed); q = T.ell(name + "bh", (RX * .86, RY * .86, RZ * .80), (0, .03, RZ * .95), soft("hair_" + name, "#e0862e"), c="chars", seg=36, rings=22); _add(a.ch, q); b = torus(name + "bb", RX * .80, .022, (0, .02, RZ * .78), (.06, 0, 0), m_("mumb", "#ffe45a"), c="noline", seg=48, rs=8); _add(a.ch, b, .006); skirt(a.ch, "#ff5f9a"); return a
def mover_(name="mv", seed=11): a = Act(Char(name, shirt="#3f7fe0", hair="#2b2430", hair_style="none"), seed); peak_cap(a.ch, "#ffc22e", "#e8483f", "#3a2f5a", brass=False); braces(a.ch, "#ffc22e"); return a
def warm_hand(p): return V(p)
