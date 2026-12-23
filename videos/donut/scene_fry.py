# "Why do donuts have holes?" - the frying pot, cut open like a glass tank: hot fat reaches the inside of the ring too.
# One continuous take: the ring drops in and rolls to face us, heat streams around it, then through the hole, and it turns golden all over.
import os; os.environ["BLIGHT"] = "interior"
from common import *; from common import _em, _hull

# ================================================================ timing: everything hangs on these frames
F0, F1 = 686, 839
HOLE = 706                # "hole": the rim of the hole lights up
HEAT = 724                # "hot fat": arrows around the outside
INSIDE = 749              # "inside": the first arrow comes out of the hole ("inside" 750)
SO = 779                  # "So the whole thing": the ring starts to turn golden
FAST = 809                # everything streams faster
EVEN = 831                # golden all over, high five

# ================================================================ sizes
RI, RO = 0.86, 0.925                                     # pot, inside and outside
ZB, ZR, ZL = 0.88, 1.95, 1.79                            # pot bottom, rim, level of the fat
ST = 0.75                                                # stove top
RC = V((-0.30, 0.38, 1.37)); RR, Rr = 0.262, 0.103       # ring donut
BC = V((0.455, 0.36, 1.35)); BR = 0.268                   # solid ball
TILT = 60                                                # how far the ring faces us (0 = flat)

def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def mixc(a, b, k): p, q = T.hexrgb(a), T.hexrgb(b); return tuple(lerp(x, y, k) for x, y in zip(p[:3], q[:3])) + (1,)
def zramp(name, stops):
    """glowing colour that only depends on the height: stops = (z, colour)"""
    m = T.flat(name, "#ffffff"); N, L = m.node_tree.nodes, m.node_tree.links; em = [n for n in N if n.type == "EMISSION"][0]
    g = N.new("ShaderNodeNewGeometry"); s = N.new("ShaderNodeSeparateXYZ"); L.new(g.outputs["Position"], s.inputs[0]); mr = N.new("ShaderNodeMapRange")
    z0, z1 = stops[0][0], stops[-1][0]; mr.inputs["From Min"].default_value = z0; mr.inputs["From Max"].default_value = z1; L.new(s.outputs["Z"], mr.inputs["Value"])
    r = N.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position = 0; e[0].color = T.hexrgb(stops[0][1]); e[1].position = 1; e[1].color = T.hexrgb(stops[-1][1])
    for z, c in stops[1:-1]: r.color_ramp.elements.new((z - z0) / (z1 - z0)).color = T.hexrgb(c)
    L.new(mr.outputs[0], r.inputs[0]); L.new(r.outputs[0], em.inputs["Color"]); return m

# ================================================================ the pot, cut open at y = 0
def prof(R, zb, r, zt, n=8):
    """half outline of the pot from the middle of the bottom to the rim"""
    return [(0.0, zb), ((R - r) * 0.5, zb)] + [(R - r + r * math.sin(math.pi / 2 * i / n), zb + r - r * math.cos(math.pi / 2 * i / n)) for i in range(n + 1)] + [(R, zt)]
def half_bowl(name, pr, mat, c, seg=36):
    bm = bmesh.new(); rows = [[bm.verts.new((r * math.cos(math.pi * i / seg), r * math.sin(math.pi * i / seg), z)) for r, z in pr] for i in range(seg + 1)]
    for a, b in zip(rows, rows[1:]):
        for q in range(len(pr) - 1): bm.faces.new((a[q], b[q], b[q + 1], a[q + 1]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c)
IRON = T.toon("fr_iron", "#4b4a63", gloss=0.35); CUT = T.toon("fr_cut", "#aab4c8", shadow=(0.72, 0.72, 0.9), ao=False); BRASS = T.toon("fr_brass", "#e8ab3a", gloss=0.5)
PI_, PO_ = prof(RI, 0.95, 0.30, ZR), prof(RO, ZB, 0.35, ZR)
def pot():
    half_bowl("pot_in", PI_, IRON, "noline"); half_bowl("pot_out", PO_, IRON, W)
    bm = bmesh.new()                                                                                     # the cut wall: one bright steel U
    for s in (-1, 1):
        a = [bm.verts.new((s * r, -0.004, z)) for r, z in PI_]; b = [bm.verts.new((s * r, -0.004, z)) for r, z in PO_]
        for q in range(len(a) - 1): bm.faces.new((a[q], a[q + 1], b[q + 1], b[q]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj("pot_cut", bm, CUT, W, smooth=False)
    n = 40; pts = [V((0.915 * math.cos(math.pi * i / n), 0.915 * math.sin(math.pi * i / n), ZR)) for i in range(n + 1)]
    bm = bmesh.new(); rows = []                                                                          # rolled rim
    for i, p in enumerate(pts): d = p.xy.normalized().to_3d(); rows.append([bm.verts.new(p + d * 0.050 * math.cos(math.tau * j / 12) + V((0, 0, 0.036 * math.sin(math.tau * j / 12)))) for j in range(12)])
    for a, b in zip(rows, rows[1:]):
        for j in range(12): bm.faces.new((a[j], b[j], b[(j + 1) % 12], a[(j + 1) % 12]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj("pot_rim", bm, IRON, W)
    for s in (-1, 1): T.cyl(f"pot_ft{s}", 0.05, ZB - ST + 0.03, (s * 0.52, 0.10, (ZB + ST) / 2 + 0.015), IRON, r2=0.075, seg=14)
    T.cyl("pot_ft0", 0.05, ZB - ST + 0.03, (0, 0.75, (ZB + ST) / 2 + 0.015), IRON, r2=0.075, seg=14)
    fr = zramp("fr_fat", ((0.95, "#ee8a14"), (1.25, "#fba51f"), (1.60, "#ffbe36"), (ZL, "#ffd658")))
    half_bowl("fat", [(r * 0.992, max(z, 0.957)) for r, z in PI_[:-1]] + [(RI * 0.992, ZL)], fr, "noline")
    bm = bmesh.new(); vs = [bm.verts.new((RI * 0.99 * math.cos(math.pi * i / 40), RI * 0.99 * math.sin(math.pi * i / 40), ZL)) for i in range(41)]; bm.faces.new(vs)
    T.mesh_obj("fat_top", bm, T.flat("fr_top", "#ffe27a"), "noline", smooth=False).visible_shadow = False
pot()
NM = 48
def strip(name, mat, y):
    bm = bmesh.new(); a = [[bm.verts.new((i, 0, j)) for j in (0, 1)] for i in range(NM + 1)]
    for i in range(NM): bm.faces.new((a[i][0], a[i + 1][0], a[i + 1][1], a[i][1]))
    o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.location.y = y; o.visible_shadow = False; return o
MEN, MENL = strip("menis", T.flat("fr_men", "#fff3b0"), -0.012), strip("menisl", T.flat("fr_menl", "#b8580f"), -0.009)      # edge of the fat against the glass
def glass():
    bm = bmesh.new(); p = [(-r, z) for r, z in PI_[:-1]][::-1] + [(r, z) for r, z in PI_[1:-1]]; p = [(-RI, ZL)] + p + [(RI, ZL)]
    bm.faces.new([bm.verts.new((x, 0.0, z)) for x, z in p]); o = T.mesh_obj("glass", bm, T.flat("fr_glass", "#ffb52a", 1.0, alpha=0.10), "noline", smooth=False); o.visible_shadow = False
    bm = bmesh.new()
    for x, w, h in ((-0.815, 0.055, 0.40), (-0.735, 0.022, 0.30)): bm.faces.new([bm.verts.new(q) for q in ((x, 0.075, ZL - 0.09 - h), (x + w, 0.075, ZL - 0.09 - h), (x + w, 0.075, ZL - 0.07), (x, 0.075, ZL - 0.07))])
    o = T.mesh_obj("sheen", bm, T.flat("fr_sheen", "#ffffff", 1.0, alpha=0.22), "noline", smooth=False); o.visible_shadow = False
glass()

# ================================================================ what is frying
def own(root, tag):
    """give this prop its own crust colour, so that it can brown"""
    m = CRUST.copy(); m.name = "crust_" + tag
    for o in (root, *root.children_recursive):
        if o.type == "MESH":
            for i, q in enumerate(o.data.materials):
                if q == CRUST: o.data.materials[i] = m
    return m
def brown(m, c):
    mx = [n for n in m.node_tree.nodes if n.bl_idname == "ShaderNodeMix"]; sh = (0.70, 0.50, 0.48)
    mx[0].inputs["A"].default_value = c; mx[0].inputs["B"].default_value = tuple(c[i] * sh[i] for i in range(3)) + (1,)
    mx[-1].inputs["B"].default_value = tuple(min(1, q * 0.35 + 0.65) for q in c[:3]) + (1,)
RING = donut("rg", RR, Rr, icing=None, c="noline", ol=0.013); RM_ = own(RING, "ring")
BALL = dough_ball("bl", BR, half=True, c="noline", ol=0.013); BM_ = own(BALL, "ball")
CR_ = CRUMB.copy(); CR_.name = "crumb_ball"
for o in BALL.children_recursive:
    if o.type == "MESH" and o.data.materials[0] == CRUMB: o.data.materials[0] = CR_; o.scale = (0.83, 1, 0.83); o.location.y = -0.004
    if o.name.startswith("bl_raw"): o.hide_render = True                                                 # replaced by the soft one below
def disc(name, mat, y, n=56):
    bm = bmesh.new(); bm.faces.new([bm.verts.new((math.cos(math.tau * i / n), 0, math.sin(math.tau * i / n))) for i in range(n)]); o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.parent = BALL; o.location.y = y; o.visible_shadow = False; return o
CC_ = disc("bl_cc", BM_, -0.002); CC_.scale = (BR, 1, BR * 0.80)                                         # thick cut crust
GOOL, GOO, GOOH = disc("bl_gl", T.flat("fr_gool", "#c98a3c"), -0.008), disc("bl_go", T.flat("fr_goo", "#fff6dc"), -0.011), disc("bl_gh", T.flat("fr_gooh", "#ffffff", 1.25), -0.014)
def pose_goo(f):
    """the raw middle: wet, heavy, hangs a little and wobbles like a pudding"""
    w = math.sin(f * 0.33); w2 = math.sin(f * 0.33 + 1.1)
    for o, e in ((GOOL, 0.010), (GOO, 0.0)):
        co = []
        for i in range(56):
            a = math.tau * i / 56; x, z = math.cos(a), math.sin(a); d = max(0, -z); k = 1 + 0.045 * math.sin(3 * a + 0.6) + 0.030 * math.sin(5 * a + 2 + 0.5 * w)
            co += [BR * 0.60 * x * k * (1 + 0.10 * d + 0.035 * w) + 0.012 * w2 * d + e * x, 0, BR * 0.80 * (0.55 * z * k * (1 - 0.035 * w) - 0.10 * d * (1 + 0.35 * w) - 0.02) + e * z]
        o.data.vertices.foreach_set("co", co); o.data.update()
    GOOH.scale = (BR * 0.17, 1, BR * 0.055); GOOH.location = (-BR * 0.22 + 0.006 * w2, -0.014, BR * 0.26 + 0.004 * w); GOOH.rotation_euler.y = -0.35
PULSE = torus("pulse", RR - Rr + 0.004, 0.017, (0, 0, 0), (0, 0, 0), T.flat("fr_pulse", "#fffbe0", 1.6), c="noline", seg=48, rs=10); PULSE.parent = RING; PULSE.location.z = 0.030
def ring_at(f):
    z, t, ya = key(f, ((680, 0.44, 4, -14), (693, 0.10, 40, -8), (701, -0.035, TILT + 9, 3), (709, 0.0, TILT, 0)))
    b = min(1, max(0, (f - 700) / 20)); fast = 1 + 0.5 * ss((f - FAST) / 12)
    c = RC + V((0.008 * math.sin(f * 0.06) * b, 0, z + 0.012 * math.sin(f * 0.115) * b * fast)); return c, Matrix.Rotation(D2(ya + 2.5 * math.sin(f * 0.085) * b), 3, "Y") @ Matrix.Rotation(D2(t + 2.0 * math.sin(f * 0.07 + 1) * b), 3, "X")
def ball_at(f): return BC + V((0.007 * math.sin(f * 0.07 + 2), 0, 0.012 * math.sin(f * 0.10 + 1.2)))

# ================================================================ heat arrows: flat ribbons that swim along a path
VIEW = V((0, 1, -0.12)).normalized()
class Path:
    def __init__(s, pts):
        p = [V(q) for q in pts]; p = [p[0] * 2 - p[1]] + p + [p[-1] * 2 - p[-2]]; s.q = []
        for i in range(1, len(p) - 2):
            for k in range(16):
                t = k / 16; a, b, c, d = p[i - 1:i + 3]; s.q.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
        s.q.append(p[-2]); s.l = [0.0]
        for a, b in zip(s.q, s.q[1:]): s.l.append(s.l[-1] + (b - a).length)
        s.L = s.l[-1]
    def at(s, d):
        if d <= 0: return s.q[0] + (s.q[1] - s.q[0]).normalized() * d
        if d >= s.L: return s.q[-1] + (s.q[-1] - s.q[-2]).normalized() * (d - s.L)
        i = next(j for j in range(len(s.l) - 1) if s.l[j + 1] >= d); return s.q[i].lerp(s.q[i + 1], (d - s.l[i]) / (s.l[i + 1] - s.l[i]))
SHAPE = [(0.0, 0.16), (0.10, 0.24), (0.20, 0.30), (0.30, 0.34), (0.40, 0.38), (0.50, 0.40), (0.585, 0.42), (0.59, 1.0), (0.72, 0.68), (0.86, 0.34), (1.0, 0.0)]
A_IN, A_OUT = T.flat("fr_arr", "#ea1408", 1.0), T.flat("fr_arro", "#fff6c4", 1.35)
class Arrow:
    def __init__(s, n):
        s.o = []
        for k, m in enumerate((A_IN, A_OUT)):
            bm = bmesh.new(); v = [[bm.verts.new((i, j, 0)) for j in (0, 1)] for i in range(len(SHAPE))]
            for a, b in zip(v, v[1:]): bm.faces.new((a[0], a[1], b[1], b[0]))
            o = T.mesh_obj(f"arr{n}_{k}", bm, m, "noline", smooth=False); o.visible_shadow = False; s.o.append(o)
    def pose(s, path, h, L=0.27, w=0.068, k=1.0, lo=-9):
        """h = distance of the tip along the path, k = size (0 hides it)"""
        for i, o in enumerate(s.o):
            o.hide_render = k < 0.14
            if k < 0.14: continue
            e = 0.017 * i * k; LL = L * k; co = []
            hb = path.at(h - LL * 0.41); ht = (path.at(h) - hb).normalized()                                 # the head stays straight
            for u, q in SHAPE:
                d = h - LL * (1 - u) + (-e if u == 0 else e * 2.1 if u == 1 else -e if u == 0.59 else 0); d = max(d, lo - e); p, t = (path.at(d), (path.at(d + 0.012) - path.at(d - 0.012)).normalized()) if u < 0.59 else (hb + ht * (d - h + LL * 0.41), ht); n = t.cross(VIEW)
                n = n.normalized() if n.length > 0.05 else V((1, 0, 0)); ww = q * w * k + e * (1.0 if u < 0.59 else 1.5 if u < 1 else 0.05)
                for g in (-1, 1): r = p + n * g * ww + VIEW * (0.010 * i); co += [r.x, r.y, r.z]
            o.data.vertices.foreach_set("co", co); o.data.update()
# up from below, behind the lower half of the ring, out through the hole and over its upper half
def hole_path(x): return Path([RC + V(q) for q in ((x * 0.5, 0.12, -0.29), (x, 0.08, -0.22), (x, 0.00, -0.06), (x, -0.08, 0.09), (x, -0.13, 0.23), (x, -0.13, 0.385))])
OUTER = [Path([(-0.44, 0.06, 1.035), (-0.62, 0.05, 1.19), (-0.752, 0.04, 1.32), (-0.72, 0.04, 1.53), (-0.56, 0.04, 1.71)]),
         Path([(-0.14, 0.06, 1.035), (0.03, 0.05, 1.18), (0.145, 0.04, 1.31), (0.12, 0.04, 1.53), (-0.02, 0.04, 1.71)]),
         Path([(0.44, 0.06, 1.035), (0.65, 0.05, 1.18), (0.775, 0.04, 1.32), (0.73, 0.04, 1.53), (0.56, 0.04, 1.69)])]
INNER = [hole_path(0.0)]
ARR = [[Arrow(f"o{i}{j}") for j in range(2)] for i in range(3)]; ARI = [[Arrow(f"i{i}{j}") for j in range(2)] for i in range(1)]
def flow(f, f0, v=0.0215): return v * (f - f0) + v * 0.55 * max(0, f - FAST) * ss((f - FAST) / 10)
def pose_arrows(f):
    for i, (P_, A) in enumerate(zip(OUTER, ARR)):
        per = P_.L + 0.10; h0 = flow(f, HEAT - 12 + 3 * i)
        for j, a in enumerate(A):
            h = h0 - j * per / 2
            if h < 0: a.pose(P_, 0, k=0); continue
            h %= per; a.pose(P_, h, k=ss(h / 0.20) * (1 - ss((h - P_.L + 0.12) / 0.13)))
    for i, (P_, A) in enumerate(zip(INNER, ARI)):
        per = P_.L + 0.16; h0 = flow(f, INSIDE - 10)
        for j, a in enumerate(A):
            h = h0 - j * per / 2
            if h < 0: a.pose(P_, 0, k=0); continue
            h %= per; a.pose(P_, h, L=0.34, w=0.098, lo=0.0, k=ss(h / 0.12) * (1 - ss((h - P_.L + 0.13) / 0.14)))

# ================================================================ bubbles
def bubble_mesh():
    """flat discs facing the camera (outline, fill, glint): same look as shaded balls, almost free for the line drawing"""
    bm = bmesh.new()
    for r, x, y, z, mi, n in ((1.0, 0, 0, 0, 0, 20), (1.24, 0, 0.12, 0, 1, 20), (0.30, -0.34, -0.12, 0.36, 2, 10)):
        fc = bm.faces.new([bm.verts.new((x + r * math.cos(math.tau * k / n), y, z + r * math.sin(math.tau * k / n))) for k in range(n)]); fc.material_index = mi
    me = bpy.data.meshes.new("bubble"); bm.to_mesh(me); bm.free(); ol = T.flat("fr_bol", "#a8500e")
    for m in (T.flat("fr_bub", "#ffeea0"), ol, T.flat("fr_bhi", "#ffffff", 1.2)): me.materials.append(m)
    return me
BME = bubble_mesh()
def bubs(n, tag):
    r = []
    for i in range(n): o = bpy.data.objects.new(f"bb{tag}{i}", BME); T.link(o, "noline"); o.visible_shadow = False; r.append(o)
    return r
def put(o, p, s): o.hide_render = s < 0.002; o.location = p; o.scale = (s, s, s)
def around(x0, z, cx, cz, rho):
    """where a stream line that starts at x0 passes at height z, flowing around a round obstacle"""
    d = x0 - cx; g = 1 if d >= 0 else -1; d = max(abs(d), 0.02); h = z - cz; lo, hi = 0.0, 2.0
    for _ in range(22):
        m = (lo + hi) / 2; q = m * m + h * h
        if q > rho * rho and m * (1 - rho * rho / q) > d: hi = m
        elif q <= rho * rho: lo = m
        else: lo = m
    return cx + g * hi
rr = random.Random(12); RISE = []
for i in range(50):
    x = rr.uniform(-0.66, 0.66); RISE.append((x, rr.uniform(0.18, 0.62) * math.sqrt(0.70 ** 2 - x * x), rr.uniform(0.013, 0.027), rr.choice((0.012, 0.016, 0.022, 0.030)), rr.uniform(0, 1), rr.uniform(0, 6)))
B1, B2, B3, B4 = bubs(len(RISE), "r"), bubs(18, "h"), bubs(33, "f"), bubs(34, "t")
HJ = [(rr.choice((-1, 1)) * rr.uniform(0.095, 0.130), rr.uniform(-0.04, 0.04), rr.uniform(0, 1), rr.choice((0.012, 0.016, 0.021)), 0) for _ in B2]
TP = [(rr.uniform(0, math.pi), math.sqrt(rr.uniform(0.02, 0.95)), rr.uniform(0, 30), rr.uniform(0.016, 0.036)) for _ in B4]
def pose_bubbles(f):
    ex = f + 0.5 * max(0, f - FAST); c, R = ring_at(f); b = ball_at(f)
    for o, (x, y, v, s, ph, w) in zip(B1, RISE):
        z = 0.97 + ((ph * 0.8 + ex * v) % 0.80); u = (z - 0.97) / 0.80; hz = 0.012 * math.sin(ex * 0.25 + w)
        xx = around(x, z, c.x, c.z, 0.385) if x < 0.09 else around(x, z, b.x, b.z, 0.285); lim = math.sqrt(max(0.01, 0.80 ** 2 - y * y)) - (0.22 * max(0, 1 - (z - 0.95) / 0.22) ** 2)
        xx = max(-lim, min(lim, xx + hz)); put(o, (xx, y, z), s * min(1, u * 8) * min(1, (1 - u) * 14) * (0.75 + 0.5 * u))
    for o, (dx, dz, ph, s, i) in zip(B2, HJ):                                                             # through the hole
        P_ = INNER[i]; n = (ph + ex * 0.031); n0 = ph + (INSIDE - 14) * 0.031
        if math.floor(n) <= math.floor(n0): put(o, (0, 0, 0), 0); continue
        u = n % 1; p = P_.at(u * P_.L) + V((dx * (1 + 0.5 * max(0, u - 0.6)), 0.0, dz)); p.y = max(p.y, 0.05); put(o, p, s * min(1, u * 7) * min(1, (1 - u) * 9))
    for i, o in enumerate(B3):                                                                            # sizzle on the crust
        T_ = 11 + i % 5; q = f * (1.25 if f > FAST else 1) + i * 3.7; cyc = int(q // T_); u = (q % T_) / T_; r2 = random.Random(i * 971 + cyc); a = r2.uniform(0, math.tau); s = r2.uniform(0.012, 0.024) * min(1, u * 3) * min(1, (1 - u) * 5)
        if i < 28:
            inside = i % 4 == 0 and f > INSIDE - 2; kx, kz = (0.150, 0.116) if inside else (0.372, 0.338); p = c + V((kx * math.cos(a), -0.20, kz * math.sin(a)))
        else: p = b + V((BR * 0.98 * math.cos(a), -0.03, BR * 0.79 * math.sin(a)))
        put(o, p + V((0, -0.015, 0.05 * u * u)), s if p.z < ZL - 0.03 else 0)
    for o, (a, k, ph, s) in zip(B4, TP):                                                                  # foam on the surface
        u = ((ex + ph) % 30) / 30; q = RI * 0.95 * k; put(o, (q * math.cos(a) * 0.98, 0.02 + q * math.sin(a) * 0.96, ZL + 0.004), s * min(1, u * 4) * (1 if u < 0.92 else 0))
    co, cl = [], []
    for i in range(NM + 1):
        x = RI * 0.995 * (-1 + 2 * i / NM); w = 0.010 * math.sin(x * 11 + ex * 0.22) + 0.007 * math.sin(x * 19 - ex * 0.31) + 0.030 * math.exp(-((x + 0.3) / 0.22) ** 2) * math.sin((f - 686) * 0.55) * max(0, 1 - (f - 686) / 26)
        co += [x, 0, ZL - 0.024 + w, x, 0, ZL + 0.012 + w]; cl += [x, 0, ZL - 0.036 + w, x, 0, ZL + 0.021 + w]
    for o, q in ((MEN, co), (MENL, cl)): o.data.vertices.foreach_set("co", q); o.data.update()
SPL = bubs(10, "s")
def pose_splash(f):
    for i, o in enumerate(SPL):
        t = f - 684 - i % 3; a = math.pi * (0.08 + 0.84 * i / 9); v = 0.9 + 0.35 * math.sin(i * 2.3); z = ZL + 0.056 * v * t - 0.0045 * t * t
        put(o, (RC.x + 0.020 * math.cos(a) * t, 0.38 - 0.012 * math.sin(a) * t, z), 0.026 * (0.7 + 0.4 * (i % 2)) if t > 0 and z > ZL else 0)
STARS = [star(f"st{i}", "#fffbe0") for i in range(5)]
for o in STARS: o.visible_shadow = False
def pose_stars(f):
    for i, (o, (dx, dz, s)) in enumerate(zip(STARS, ((-0.27, 0.20, 0.085), (0.25, -0.12, 0.070), (0.10, 0.27, 0.055), (-0.20, -0.24, 0.055), (0, 0, 0.15)))):
        u = (f - EVEN + 2 - 2 * i) / 13 if i < 4 else (f - EVEN + 0.5) / 7; k = math.sin(math.pi * u) if 0 < u < 1 else 0; o.location = RC + V((dx, -0.33, dz)) if i < 4 else V((0, 0.98, 2.38)); o.scale = (s * k,) * 3; o.rotation_euler = (0, 0.5 * u, 0)

# ================================================================ stove with an open fire door
FL = []
def flame(n, x, y, z, h, w):
    for k, (c, q) in enumerate((("#ff5a1c", 1.0), ("#ffc63a", 0.58))):
        bm = bmesh.new(); m = 9; rows = [[bm.verts.new((g * math.sin(math.pi * min(1, (j / m) * 0.92 + 0.08)) ** 0.8 * (1 - 0.35 * j / m) * 0.5, 0, j / m)) for g in (-1, 1)] for j in range(m)]; tip = bm.verts.new((0, 0, 1))
        for a, b in zip(rows, rows[1:]): bm.faces.new((a[0], a[1], b[1], b[0]))
        bm.faces.new((rows[-1][0], rows[-1][1], tip)); o = T.mesh_obj(f"fl{n}_{k}", bm, T.flat("fr_fl" + c[1:], c, 1.25), "noline", smooth=False); o.location = (x, y - 0.012 * k, z); o.visible_shadow = False; FL.append((o, w * q, h * q, len(FL) // 2 * 1.9 + k))
def stove():
    b = MB(); b.box((2.50, 1.16, 0.62), (0, 0.30, 0.36)); b.obj("sv", IRON, W, 1); T.box("sv_top", (2.62, 1.30, 0.08), (0, 0.28, ST - 0.04), T.toon("fr_iron2", "#5e5f7d", gloss=0.35))
    q = MB(); q.box((2.52, 0.03, 0.035), (0, -0.375, ST - 0.04)); q.box((2.40, 0.03, 0.03), (0, -0.29, 0.115)); q.obj("sv_b", BRASS, W)
    y = -0.282; T.box("sv_h", (0.86, 0.02, 0.40), (0, y - 0.004, 0.40), T.flat("fr_glow", "#7a1e14"), c="noline")
    m = MB()
    for s in (-1, 1): m.box((0.06, 0.07, 0.52), (s * 0.46, y - 0.02, 0.40)); m.box((0.98, 0.07, 0.06), (0, y - 0.02, 0.40 + s * 0.23))
    for i in range(5): m.box((0.028, 0.03, 0.13), (-0.30 + 0.15 * i, y - 0.045, 0.255))
    m.obj("sv_f", T.toon("fr_iron2", "#5e5f7d"), W)
    for s in (-1, 1):
        T.box(f"sv_p{s}", (0.52, 0.05, 0.40), (s * 0.84, y - 0.01, 0.40), T.toon("fr_iron2", "#5e5f7d")); T.cyl(f"sv_n{s}", 0.095, 0.03, (s * 0.84, y - 0.045, 0.40), BRASS, rot=(D2(90), 0, 0), seg=24); T.box(f"sv_l{s}", (0.14, 0.14, 0.08), (s * 1.05, -0.12, 0.03), IRON)
    for i in range(6): flame(f"a{i}", -0.33 + 0.132 * i, y - 0.018 - 0.004 * (i % 2), 0.21, 0.31 - 0.05 * (i % 2), 0.17)
    for i in range(11): flame(f"b{i}", -0.60 + 0.12 * i, 0.02 + 0.02 * (i % 2), ST, 0.115 + 0.022 * (i % 3), 0.11)
stove()

# ================================================================ the galley behind them
WALLT = T.toon("fr_wall", "#ffffff", tex=P.planks("fr_wall", "#c07a42", "#5e301a", 7, size=512, vertical=False, nails=True)); COPPER = T.toon("fr_copper", "#e07a3c", gloss=0.5)
def sea_tex():
    from PIL import Image, ImageDraw
    fn = os.path.join(P.OUT, "fr_sea.png")
    if not os.path.exists(fn):
        im = Image.new("RGB", (512, 512)); d = ImageDraw.Draw(im)
        for y in range(512): u = min(1, y / 300); d.line((0, y, 512, y), fill=tuple(int(a + (b - a) * u) for a, b in zip((56, 150, 238), (190, 234, 252))))
        for x, y, r in ((130, 130, 34), (175, 112, 46), (226, 134, 32), (350, 210, 24), (384, 196, 32), (420, 212, 22)): d.ellipse((x - r, y - r * .8, x + r, y + r * .8), fill=(255, 253, 246))
        for k, (y0, c) in enumerate(((300, (36, 128, 190)), (350, (26, 106, 172)), (410, (20, 86, 150)))):
            d.polygon([(0, 512)] + [(x, y0 + 10 * math.sin(x * 0.045 + k * 2)) for x in range(0, 513, 8)] + [(512, 512)], fill=c)
            for x in range(20 + 50 * k, 512, 130): d.line((x, y0 + 22, x + 46, y0 + 18), fill=(214, 242, 250), width=6)
        im.save(fn + f".{os.getpid()}.png"); os.replace(fn + f".{os.getpid()}.png", fn)
    return fn
SWING = []; YW = 3.6
def pan(n, x, y, z, r, L, mat):
    e = _em(f"pan{n}"); e.location = (x, y, z); ps = [rod(f"pan{n}h", (0, 0, -0.02), (0, 0, -L), 0.022, M["dark"]), T.cyl(f"pan{n}b", r, 0.09, (0, 0, -L - r * 0.95), mat, rot=(D2(90), 0, 0), seg=28), T.cyl(f"pan{n}i", r * 0.82, 0.02, (0, -0.045, -L - r * 0.95), T.toon(mat.name + "_d", "#a8502a" if mat is COPPER else "#33324a"), rot=(D2(90), 0, 0), seg=28)]
    for p in ps: p.parent = e
    SWING.append((e, 0.05, n * 1.7))
def galley():
    g = T.box("gfl", (9, 9, 0.1), (0, 0, -0.05), OAK, c="noline"); T.uv_box(g, 1.6)
    w = T.box("gwall", (8, 0.2, 5), (0, YW + 0.1, 2.5), WALLT); T.uv_box(w, 2.2)
    b = MB()
    for x in (-2.35, -1.02, 1.02, 2.35): b.box((0.20, 0.18, 5), (x, YW - 0.08, 2.5))
    b.box((8, 0.16, 0.20), (0, YW - 0.08, 1.75)); o = b.obj("grib", TIMBER, "noline", 0.8)        # no ink behind the heads
    o = T.box("gbeam", (8, 0.26, 0.26), (0, 2.75, 3.86), TIMBER); o.visible_shadow = False
    T.cyl("ph_g", 0.42, 0.02, (0, YW - 0.03, 3.02), emit_tex("fr_sea", sea_tex(), 1.0), rot=(D2(90), 0, 0), seg=40, c="noline")
    v = bpy.data.objects["ph_g"].data; v.uv_layers.new() if not v.uv_layers else None; u = v.uv_layers.active.data
    for p in v.polygons:
        for li in p.loop_indices: q = v.vertices[v.loops[li].vertex_index].co; u[li].uv = (0.5 + q.x / 0.9, 0.5 + q.y / 0.9)
    _hull(torus("ph_r", 0.45, 0.075, (0, YW - 0.07, 3.02), (D2(90), 0, 0), BRASS, c="noline", seg=44, rs=12), 0.014, taper=0.0)
    for i in range(8): a = math.tau * (i + .5) / 8; T.ell(f"ph_b{i}", (0.028,) * 3, (0.45 * math.cos(a), YW - 0.15, 3.02 + 0.45 * math.sin(a)), M["dark"], seg=10, rings=6, c="noline")
    r2 = random.Random(5); C_ = ("#2f8f86", "#d8453a", "#f0dcae", "#3f6fb8", "#e8a83a"); sh = MB()
    for s in (-1, 1):
        for z in (2.16, 2.62):
            sh.box((1.02, 0.34, 0.06), (s * 1.66, YW - 0.20, z)); sh.box((1.02, 0.03, 0.05), (s * 1.66, YW - 0.36, z + 0.09))
            for i in range(4):
                x = s * 1.66 - 0.36 + 0.24 * i; h = r2.uniform(0.19, 0.29); rd = r2.uniform(0.075, 0.10); T.cyl(f"gj{s}{z}{i}", rd, h, (x, YW - 0.20, z + 0.03 + h / 2), tc(C_[(i + int(z * 10) + s) % 5]), seg=16); T.cyl(f"gk{s}{z}{i}", rd * 0.7, 0.05, (x, YW - 0.20, z + 0.055 + h), M["bench"], seg=12)
    sh.obj("gsh", OAK, W, 0.8)
    for i, (x, y, z, s) in enumerate(((-1.50, 2.45, 0, 1.7), (1.52, 2.45, 0, 1.7), (-1.42, 2.5, 1.19, 1.05), (1.46, 2.5, 1.19, 1.05))):
        n = set(bpy.data.objects); barrel(f"gb{i}", x, y, s_=s)
        for o in set(bpy.data.objects) - n: o.location.z += z
    for n, x, r, L, m in ((0, -1.28, 0.24, 0.16, COPPER), (1, -0.72, 0.17, 0.12, IRON), (2, 0.74, 0.19, 0.13, COPPER), (3, 1.30, 0.24, 0.17, IRON)): pan(n, x, 2.66, 3.62, r, L, m)
galley()

# ================================================================ cast: bigger than life, so that the faces read over the big pot
K = 1.27; CZ = 0.97
HG, CK = hanson(), sailor("ck", seed=4)
for a in (HG, CK):
    a.ch.root.scale = (K,) * 3; a.loc = (lambda a: lambda p: tuple(V(Act.loc(a, p)) / K))(a)
def lighten(a):
    """the shells of hair and cap are collapsed below their edge: weld that part, and leave out the legs nobody sees; both only slow the line drawing"""
    for o in a.ch.root.children_recursive:
        if o.type != "MESH": continue
        if any(k in o.name for k in ("thigh", "shin", "knee", "foot")): o.hide_render = True
        elif "_hair" in o.name or "_knit" in o.name:
            bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=2e-4); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges[:], dist=2e-4); bm.to_mesh(o.data); bm.free(); print("lighter", o.name, len(o.data.polygons))
for a in (HG, CK): lighten(a)
for o in HG.ch.head.children:
    if o.name.startswith(("hg_scb", "hg_sct")): o.rotation_euler.x = -0.24; o.location.z += 0.012                  # cap pushed back, so his brows show
LAD = _em("ladle")
def _ladle():
    m = TIN; o = rod("ld_h", (0, 0.02, 0), (0, -0.46, 0), 0.014, m, c="noline"); b = lathe("ld_b", [(0, -.075), (.05, -.062), (.085, -.02), (.095, .02), (.080, .02), (.07, -.01), (0, -.05)], m, "noline", 24)
    b.location = (0, 0.075, 0)
    for q in (o, b): q.parent = LAD; _hull(q, 0.009, taper=0.2)
_ladle()
_b, LID = pepper_box(); LID.scale = (1.75,) * 3
for o in [*_b.children_recursive, _b]: bpy.data.objects.remove(o)
RIM = lambda x: V((x, math.sqrt(max(0.0, 0.93 ** 2 - x * x)), ZR + 0.055))
def reach(a, s, w, f):
    d = (a.ch.hand_world(s) - w).length
    if d > 0.02: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def cast(f):
    j = lambda f0, h, n=10: h * math.sin(math.pi * max(0, min(1, (f - f0) / n)))                        # little hop
    FIVE = V((0.0, 1.05, 2.37))
    # Hanson, left
    hl = key(f, ((692, RIM(-0.22) + V((0, 0, 0.12))), (699, RIM(-0.22)), (EVEN - 20, RIM(-0.22)), (EVEN - 9, V((-0.24, 0.98, 2.24))), (EVEN, FIVE + V((-0.025, 0, 0))), (EVEN + 5, V((-0.09, 1.04, 2.36)))))[0]
    up = V((-0.97, 1.00, 2.36)); hr = key(f, ((694, V((-0.92, 0.95, 2.13))), (704, up), (730, up), (741, V((-0.93, 0.95, 2.16))), (784, V((-0.93, 0.95, 2.16))), (793, V((-0.97, 1.00, 2.42))), (820, V((-0.97, 1.00, 2.42))), (832, V((-0.95, 0.97, 2.30)))))[0]
    if 704 < f < 728: hr = hr + V((0.020 * math.sin((f - 704) * 0.55), 0, 0))
    if 790 < f < 826: hr = hr + V((0, 0, 0.055 * math.sin((f - 790) * 0.62)))
    lean = key(f, ((686, 0.10), (700, 0.26), (740, 0.24), (752, 0.32), (775, 0.26), (790, 0.06), (839, 0.08)))[0]
    nod = key(f, ((686, 0.06), (700, 0.10), (752, 0.14), (778, 0.10), (790, 0.02), (812, 0.10), (822, 0.02), (839, 0.0)))[0]
    ex = "smile" if f < 736 else "grin" if f < 784 else "laugh"
    HG.at(-0.50, 1.24, key(f, ((686, 6), (735, 10), (790, 4), (816, 8), (824, 30), (839, 34)))[0], CZ + j(786, 0.05) + j(798, 0.04) + j(EVEN - 5, 0.05))
    HG.pose(f, ex, armL=hl, armR=hr, lean=lean, head_nod=nod, head_tilt=0.05 * math.sin(f * 0.09), look=1 if f < 784 else 0); reach(HG, "L", hl, f); reach(HG, "R", hr, f)
    LID.location = HG.ch.hand_world("R") + V((0, -0.035, 0.030)); LID.rotation_euler = (D2(52), D2(8 * math.sin(f * 0.16)), 0)
    # the cook, right
    cr = key(f, ((EVEN - 20, RIM(0.24)), (EVEN - 9, V((0.24, 0.98, 2.24))), (EVEN, FIVE + V((0.025, 0, 0))), (EVEN + 5, V((0.09, 1.04, 2.36)))))[0]
    cl = key(f, ((752, V((0.92, 0.90, 2.12))), (762, V((0.95, 0.95, 2.34))), (776, V((0.92, 0.92, 2.14))), (788, V((0.92, 0.92, 2.14))), (797, V((0.96, 0.98, 2.40))), (839, V((0.95, 0.97, 2.32)))))[0]
    if 796 < f < 828: cl = cl + V((0, 0, 0.045 * math.sin((f - 796) * 0.62 + 1)))
    lean = key(f, ((686, 0.10), (712, 0.24), (748, 0.26), (756, 0.10), (772, 0.24), (792, 0.06), (839, 0.08)))[0]
    nod = key(f, ((686, 0.04), (712, 0.10), (748, 0.12), (756, 0.0), (774, 0.10), (792, 0.04), (839, 0.0)))[0]
    ex = "skeptical" if f < 724 else "neutral" if f < 750 else "shock" if f < 776 else "grin" if f < 794 else "laugh"
    CK.at(0.50, 1.24, key(f, ((686, -8), (735, -10), (790, -4), (816, -8), (824, -30), (839, -34)))[0], CZ + j(751, 0.05, 9) + j(792, 0.05) + j(EVEN - 5, 0.05))
    CK.pose(f, ex, armL=cl, armR=cr, lean=lean, head_nod=nod, head_tilt=0.05 * math.sin(f * 0.08 + 2), look=-1 if f < 776 else 0); reach(CK, "L", cl, f); reach(CK, "R", cr, f)
    h = CK.ch.hand_world("L"); hold(LAD, h, V((0.10 + 0.10 * math.sin(f * 0.1), -0.10, 1)), h + V((0, -1, 0.2)))

# ================================================================ camera and frame
FOC = lambda: V((0.0, 0.85, 1.6))
SHOTS = [(F0, 0, 762, (0.16, -6.0, 2.62), (0.0, 0.0, 1.50), 35.5, (-0.10, -5.7, 2.46), (-0.02, 0.0, 1.475), 34.0, 0.0, 0.55, FOC, 0.35),
         (762, 34, F1, (-0.10, -5.7, 2.46), (-0.02, 0.0, 1.475), 34.0, (0.12, -5.65, 2.40), (0.01, 0.0, 1.48), 34.0, 0.0, 0.55, FOC, 0.2)]
RAWC, GOLD, DEEP = "#f7e6b8", "#e0923a", "#b85f1c"
def anim(f):
    c, R = ring_at(f); RING.location = c; RING.rotation_euler = R.to_euler(); b = ball_at(f); BALL.location = b; BALL.rotation_euler = (D2(3 * math.sin(f * 0.08)), D2(4 * math.sin(f * 0.065)), D2(5))
    k = key(f, ((730, 0.0), (772, 0.26), (790, 0.62), (EVEN, 1.0)), lambda t: t)[0]
    brown(RM_, mixc(RAWC, GOLD, k / 0.6) if k < 0.6 else mixc(GOLD, DEEP, (k - 0.6) / 0.4)); kb = key(f, ((700, 0.0), (772, 0.45), (789, 0.85), (EVEN, 1.0)), lambda t: t)[0]; brown(BM_, mixc("#b06a28", "#421a0a", kb)); pose_goo(f); brown(CR_, mixc("#ffd98c", "#f2b04e", kb))
    u = (f - HOLE + 3) / 20; q = math.sin(math.pi * u) ** 0.7 * (0.8 + 0.2 * math.cos(u * 12)) if 0 < u < 1 else 0; PULSE.hide_render = q <= 0.02; PULSE.scale = (1 - 0.10 * (1 - q),) * 2 + (max(q, 0.02),)
    pose_arrows(f); pose_bubbles(f); pose_splash(f); pose_stars(f)
    for o, w, h, s in FL: o.scale = (w * (1 + 0.12 * math.sin(f * 0.5 + s * 2)), 1, h * (0.86 + 0.20 * math.sin(f * 0.62 + s) + 0.10 * math.sin(f * 1.1 + s * 3))); o.rotation_euler = (0, 0.10 * math.sin(f * 0.45 + s), 0)
    for e, a, s in SWING: e.rotation_euler = (0, a * math.sin(f * 0.055 + s), 0)
    cast(f); cams(f, SHOTS)
sc.eevee.shadow_ray_count = 1; sc.eevee.shadow_step_count = 4                            # cheaper frames, no visible difference with this narrow sun
if os.environ.get("POLY"): print("POLY", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"))
if __name__ == "__main__": run(anim)
