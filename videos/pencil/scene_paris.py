# "Why are pencils yellow?" - the 1889 Paris world's fair: cloth off, gold end, diamond, yellow paint.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _add

# ================================================================ timing: the only numbers to change when the voice moves
F0, F1 = 208, 493
CLOTH = 284                     # the cloth starts to fly ("fancy" 285, "new pencil" 293)
CUT2 = 328                      # closer: the gold pot ("They" 331)
DIP = 333                       # the end touches the gold ("dipped" 334)
GOLDW = 368                     # gold end shown ("gold" 369)
CUT3 = 388                      # the diamond walks in ("named" 391)
DIA = 425                       # diamond up ("diamond" 427)
PAINT = 451                     # brush touches the wood ("painted" 452)
CUT4 = 446                      # closer: the brush stroke
YEL = 473                       # stroke done ("yellow" 473)

SH = 0.42                       # stage floor height
PL_, PR_ = 1.30, 0.062          # big pencil: length, radius
HL = PL_ / 2; GB = PR_ * 6      # half length, gold band
SLOPE = math.atan2(0.11, 0.56)  # it lies in its two forks a little uphill
PD = V((math.cos(SLOPE), 0, math.sin(SLOPE))); PC = V((0, 0, SH + 0.755))      # resting direction and centre
POT = V((-0.60, -0.34, SH)); GZ_ = SH + 0.43                                   # gold pot, height of the liquid
def col3(h, k=1.0): c = T.hexrgb(h); return tuple(x * k for x in c[:3]) + (1,)
def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))

# ================================================================ set
TC = ["#2f56b8", "#fbf6ee", "#e0343c"]
FLAGS = []
def flag(name, x, y, z0, h, w=0.9, hh=0.6, cols=TC, c=W, d=1, r=0.03):
    """pole from z0 up to z0 + h with a waving striped flag"""
    T.cyl(name + "_p", r, h, (x, y, z0 + h / 2), tc("#f3ecdf"), c=c, seg=10); T.ell(name + "_k", (r * 2.2,) * 3, (x, y, z0 + h + r), tc("#f2b632"), c=c, seg=12, rings=8)
    bm = bmesh.new(); n = 12; vv = [[bm.verts.new((d * w * i / n, 0, -hh * j / 4)) for j in range(5)] for i in range(n + 1)]
    for i in range(n):
        for j in range(4): fc = bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1])); fc.material_index = i * len(cols) // n
    o = T.mesh_obj(name, bm, [T.toon("fl" + q[1:], q, shadow=(0.72, 0.68, 0.86), ao=False) for q in cols], c); o.location = (x, y, z0 + h - 0.05)
    FLAGS.append((o, d, w, hh, len(FLAGS) * 1.3))
def wave_flags(f):
    for o, d, w, hh, s in FLAGS:
        co = []
        for i in range(13):
            u = i / 12
            for j in range(5):
                a = u * 6.0 - f * 0.20 + s + j * 0.18; co += [d * w * u * (0.93 + 0.03 * math.sin(a)), -0.16 * w * u ** 0.8 * math.sin(a), -hh * j / 4 - 0.10 * w * u * u + 0.03 * w * u * math.cos(a)]
        o.data.vertices.foreach_set("co", co); o.data.update()
def bunting(name, a, b, sag=0.35, n=12, s=0.16, c=W, cols=("#e0343c", "#fbf6ee", "#2f56b8", "#ffc62e")):
    a, b = V(a), V(b); bms = [bmesh.new() for _ in cols]; P_ = lambda u: a.lerp(b, u) - V((0, 0, sag * 4 * u * (1 - u))); t = (b - a).normalized()
    for i in range(n):
        p = P_((i + 0.5) / n); bm = bms[i % len(cols)]; q = [bm.verts.new(p + t * s * k + V((0, 0, z))) for k, z in ((-0.45, 0), (0.45, 0), (0, -s * 1.15))]; bm.faces.new(q)
    for i, bm in enumerate(bms): T.mesh_obj(f"{name}_{i}", bm, T.toon("bt" + cols[i][1:], cols[i], shadow=(0.75, 0.7, 0.88), ao=False), c, smooth=False)
    for i in range(8): rod(f"{name}_r{i}", P_(i / 8), P_((i + 1) / 8), 0.008, M["dark"], c="noline" if c == W else c)

def bar(bm, a, b, w):
    a, b = V(a), V(b); d = b - a; q = d.to_track_quat("Z", "Y"); m = (a + b) / 2; r_ = bmesh.ops.create_cube(bm, size=1.0)
    for v in r_["verts"]: v.co = m + q @ V((v.co.x * w, v.co.y * w, v.co.z * d.length))
def tower(x, y, H, yaw=0.0):
    """the Eiffel Tower: four curved lattice legs, arches, two decks, one long lattice spire, cabin and flag"""
    prof = [(0, .200, .082), (.05, .166, .073), (.10, .140, .064), (.183, .110, .050), (.25, .086, .041), (.31, .070, .035), (.37, .058, .030), (.45, .0445, 0), (.55, .0335, 0), (.70, .0225, 0), (.885, .0125, 0)]
    def at(z, k):
        for a, b in zip(prof, prof[1:]):
            if z <= b[0] + 1e-9: return lerp(a[k], b[k], (z - a[0]) / (b[0] - a[0]))
        return prof[-1][k]
    lat, core, deck = bmesh.new(), bmesh.new(), bmesh.new()
    def frame(zs, box_):
        """box_(z) -> four corner points; chords, rings, crosses, and a dark inset core"""
        R = [box_(z) for z in zs]
        for i, A in enumerate(R):
            for q in range(4): bar(lat, A[q], A[(q + 1) % 4], 0.0040 * H)
            if i + 1 == len(R): break
            B_ = R[i + 1]; ca = sum(A, V()) / 4; cb = sum(B_, V()) / 4; va = [core.verts.new(ca.lerp(p, 0.80)) for p in A]; vb = [core.verts.new(cb.lerp(p, 0.80)) for p in B_]
            for q in range(4):
                p = (q + 1) % 4; bar(lat, A[q], B_[q], 0.0075 * H); bar(lat, A[q], B_[p], 0.0032 * H); bar(lat, A[p], B_[q], 0.0032 * H); core.faces.new((va[q], va[p], vb[p], vb[q]))
    for sx in (-1, 1):
        for sy in (-1, 1):
            def bx(z):
                o, w = at(z, 1) * H, at(z, 2) * H; a, b = o, o - w; return [V((sx * p, sy * q, z * H)) for p, q in ((a, a), (b, a), (b, b), (a, b))]
            frame([.183 * i / 6 for i in range(7)], bx); frame([.195 + (.37 - .195) * i / 6 for i in range(7)], bx)
            bar(deck, (sx * .16 * H, sy * .16 * H, -0.004 * H), (sx * .16 * H, sy * .16 * H, .014 * H), .105 * H)
    frame([.38 + (.885 - .38) * (i / 17) ** 0.92 for i in range(18)], lambda z: [V((a * at(z, 1) * H, b * at(z, 1) * H, z * H)) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))])
    for z, w, h in ((.183, .245, .012), (.197, .232, .008), (.37, .135, .010), (.381, .124, .007), (.885, .040, .010), (.62, .062, .004)): bar(deck, (0, 0, z * H), (0, 0, (z + h) * H), w * H)
    for ax in range(4):                                                         # the great arches
        r = Matrix.Rotation(ax * math.pi / 2, 3, "Z"); pa = []
        for i in range(17): t = math.pi * i / 16; pa.append([r @ V((-math.cos(t) * k * H, -at(max(0, .172 * math.sin(t) * .98), 1) * H * 0.99, (.030 + m * math.sin(t)) * H)) for k, m in ((.118, .118), (.130, .142))])
        for a, b in zip(pa, pa[1:]): bar(lat, a[0], b[0], .0065 * H); bar(lat, a[1], b[1], .0065 * H); bar(lat, a[0], b[1], .003 * H); bar(lat, a[1], b[0], .003 * H)
        for i in range(-9, 10): p = r @ V((i * .0122 * H, -.121 * H, .205 * H)); bar(lat, p, p + V((0, 0, .014 * H)), .003 * H)
        bar(lat, r @ V((-.12 * H, -.121 * H, .219 * H)), r @ V((.12 * H, -.121 * H, .219 * H)), .004 * H)
    bar(deck, (0, 0, .895 * H), (0, 0, .925 * H), .026 * H); bar(deck, (0, 0, .925 * H), (0, 0, .932 * H), .034 * H); bar(deck, (0, 0, .95 * H), (0, 0, 1.0 * H), .005 * H)
    root = grp_root("eiffel", x, y, FAR, yaw)
    ps = [T.mesh_obj("eif_l", lat, tc("#c8683a", (0.62, 0.50, 0.62)), FAR, smooth=False), T.mesh_obj("eif_c", core, tc("#8a3f2c", (0.70, 0.60, 0.74)), FAR, smooth=False), T.mesh_obj("eif_d", deck, tc("#d9824a", (0.62, 0.50, 0.62)), FAR, smooth=False),
          T.ell("eif_t", (.013 * H, .013 * H, .022 * H), (0, 0, .932 * H), tc("#d9824a"), c=FAR, seg=16, rings=10)]
    for p in ps: p.parent = root

def dome(name, x, y, z, r, col, rib="#f2b632", c=W, k=1.15):
    pr = [(r * math.cos(t) if i < 10 else 0.03 * r, z + r * k * math.sin(t)) for i, t in enumerate(math.pi / 2 * i / 10 for i in range(11))]
    o = lathe(name, pr, tc(col), c, 28, smooth=True); o.location = (x, y, 0)
    for i in range(12):
        a = math.tau * i / 12 + 0.13; pts = [V((x + math.cos(a) * (q + 0.01 * r), y + math.sin(a) * (q + 0.01 * r), h)) for q, h in pr[:10]]
        bm = bmesh.new()
        for p, q in zip(pts, pts[1:]): bar(bm, p, q, 0.045 * r)
        T.mesh_obj(f"{name}_r{i}", bm, tc(rib), "noline" if c == W else c, smooth=False)
    o = lathe(name + "_l", [(0, z + r * k), (r * .22, z + r * k * 0.98), (r * .22, z + r * k + r * .28), (r * .28, z + r * k + r * .30), (0, z + r * k + r * .55)], tc(rib), c, 14); o.location = (x, y, 0)
    T.cyl(name + "_dr", r * 1.06, r * .34, (x, y, z - r * .16), M["trim"], c=c, seg=28)
def arcade(name, x0, x1, y, h, wall, trim, c=W, n=6, depth=4, gk="blue"):
    """fair pavilion front: tall arched windows between pilasters, cornice with a balustrade"""
    w = x1 - x0; xm = (x0 + x1) / 2; b = T.box(name, (w, depth, h), (xm, y + depth / 2, h / 2), plas_(wall), c=c); T.uv_box(b, 2.4); tr, gl, dk = MB(), MB(), MB()
    tr.box((w + .3, .4, .22), (xm, y - .08, h)); tr.box((w + .1, .22, .12), (xm, y - .06, h - .32)); tr.box((w + .06, .2, .4), (xm, y - .05, .2)); s = w / n
    for i in range(n + 1): tr.box((.22, .22, h), (x0 + i * s, y - .06, h / 2)); tr.box((.13, .13, .42), (x0 + i * s, y, h + .30))
    tr.box((w + .1, .16, .08), (xm, y, h + .52))
    for i in range(n * 3): tr.box((.07, .07, .32), (x0 + (i + .5) * s / 3, y, h + .28))
    for i in range(n):
        cx = x0 + (i + .5) * s; ww = s * .62; zt = h * .62; gl.box((ww, .04, zt - .5), (cx, y - .02, .5 + (zt - .5) / 2))
        R_ = ww / 2; pts = [(cx + R_ * math.cos(math.pi * q / 8), zt + R_ * math.sin(math.pi * q / 8)) for q in range(9)]
        for a, b_ in zip(pts, pts[1:]): tr.beam((cx + (a[0] - cx) * 1.12, zt + (a[1] - zt) * 1.12), (cx + (b_[0] - cx) * 1.12, zt + (b_[1] - zt) * 1.12), .12, .16, y - .07); gl.tri([(cx, zt), a, b_], y - .04, y)
        for q in (-1, 1): tr.box((.10, .16, zt - .4), (cx + q * (R_ + .04), y - .07, .4 + (zt - .4) / 2))
        tr.box((.05, .08, zt + R_ - .5), (cx, y - .05, .5 + (zt + R_ - .5) / 2)); tr.box((ww, .08, .05), (cx, y - .05, zt))
    tr.obj(name + "_t", trim_mat(trim), c, 1.0); gl.obj(name + "_g", T.toon("pglass", "#5fb6dc", shadow=(.55, .6, .85), gloss=0.5), c, "plane")
PLS = {}
def plas_(c):
    if c not in PLS: PLS[c] = T.toon("pp_" + c[1:], "#ffffff", tex=P.plaster("pp_" + c[1:], c, seed=8, patches=1, cracks=1))
    return PLS[c]
def gaslamp(name, x, y, h=2.9, c=W):
    dg = tc("#256b57"); o = lathe(name, [(0, 0), (.17, 0), (.17, .10), (.11, .16), (.09, .42), (.055, .5), (.035, .62), (.030, h), (0, h)], dg, c, 14); o.location = (x, y, 0)
    T.box(name + "_a", (.62, .035, .035), (x, y, h - .12), dg, c=c)
    for s in (-1, 0, 1):
        z = h - .02 if s else h + .10; T.cyl(f"{name}_c{s}", .05, .06, (x + s * .30, y, z), dg, c=c, seg=12); T.ell(f"{name}_g{s}", (.11, .11, .12), (x + s * .30, y, z + .13), T.toon("lglobe", "#fff6d8", shadow=(.9, .86, .9), emit=0.0), c=c, seg=18, rings=12); T.cyl(f"{name}_t{s}", .05, .05, (x + s * .30, y, z + .26), dg, c=c, seg=10, r2=.01)
    o = torus(name + "_h", .10, .10 * .5, (x, y, 1.9), (0, 0, 0), M["green"], c=c, seg=16, rs=6)
def kiosk(x, y, yaw=0.0):
    r = grp_root("kiosk", x, y, W, yaw); ps = []; n = 8; R = 0.95
    ps.append(T.cyl("ks_b", R * 1.05, .16, (0, 0, .08), M["trim"], seg=n)); ps.append(T.cyl("ks_c", R * .92, .85, (0, 0, .58), tc("#2f8f86"), seg=n)); ps.append(T.cyl("ks_ct", R * 1.02, .07, (0, 0, 1.03), M["bench"], seg=n)); ps.append(T.cyl("ks_in", R * .5, 1.3, (0, 0, 1.6), tc("#7a4038"), seg=n))
    for i in range(n): a = math.tau * (i + .5) / n; ps.append(rod(f"ks_p{i}", (R * .9 * math.cos(a), R * .9 * math.sin(a), 1.0), (R * .9 * math.cos(a), R * .9 * math.sin(a), 2.15), .035, M["trim"]))
    bm = bmesh.new(); N = 16; prof = [(R * 1.35, 2.05), (R * 1.0, 2.35), (R * .55, 2.62), (R * .22, 2.98), (.03, 3.25)]          # striped tent roof
    rows = [[bm.verts.new((q * math.cos(math.tau * i / N), q * math.sin(math.tau * i / N), z)) for q, z in prof] for i in range(N)]; low = [bm.verts.new((R * 1.36 * math.cos(math.tau * (i + q) / N), R * 1.36 * math.sin(math.tau * (i + q) / N), 1.83 if q else 2.05)) for i in range(N) for q in (0, .5)]
    for i in range(N):
        for q in range(4): bm.faces.new((rows[i][q], rows[(i + 1) % N][q], rows[(i + 1) % N][q + 1], rows[i][q + 1])).material_index = i % 2
        bm.faces.new((low[2 * i], low[2 * i + 1], low[(2 * i + 2) % (2 * N)])).material_index = i % 2
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); ps.append(T.mesh_obj("ks_rf", bm, [tc("#e0343c"), tc("#fbf3e2")], W, smooth=False)); ps.append(T.ell("ks_k", (.07, .07, .09), (0, 0, 3.28), tc("#f2b632"), seg=14, rings=10))
    for i in range(7):                                                          # oranges and cakes on the counter
        a = -math.pi / 2 + (i - 3) * .28; ps.append(T.ell(f"ks_o{i}", (.07, .07, .07), (R * .93 * math.cos(a), R * .93 * math.sin(a), 1.13), tc(("#f28a2e", "#e0343c", "#ffd23a")[i % 3]), seg=12, rings=8))
    for p in ps: p.parent = r
def balloon(x, y, z, r):
    bm = T.bm_sphere(1, 32, 18)
    for v in bm.verts:
        k = 1 - 0.30 * max(0, -v.co.z) ** 2; v.co = V((v.co.x * r * k, v.co.y * r * k, v.co.z * r * (1.05 if v.co.z > 0 else 1.25)))
    for fc in bm.faces: a = math.atan2(fc.calc_center_median().y, fc.calc_center_median().x); fc.material_index = int((a / math.tau * 8) % 8) % 2
    ps = [T.mesh_obj("bl_e", bm, [tc("#ffc62e", (.7, .62, .8)), tc("#e2473c", (.62, .55, .8))], FAR), T.box("bl_b", (.5 * r, .5 * r, .34 * r), (0, 0, -2.1 * r), tc("#a8683a"), c=FAR)]
    b = torus("bl_h", r * .985, .03 * r, (0, 0, .02 * r), (0, 0, 0), tc("#fbf3e2"), c=FAR); ps.append(b)
    for s in (-1, 1):
        for q in (-1, 1): ps.append(rod(f"bl_r{s}{q}", (s * .6 * r, q * .6 * r, -.75 * r), (s * .23 * r, q * .23 * r, -1.95 * r), .018 * r, M["dark"], c=FAR))
    g = grp_root("balloon", x, y, FAR, 0.3); g.location.z = z
    for p in ps: p.parent = g
    return g
STR = 1.62                      # stage radius
def stage():
    fl = T.toon("stfl", "#ffffff", tex=P.planks("stfl", "#c98f58", "#6b4226", 7, vertical=False, size=1024)); o = T.cyl("st_top", STR, .06, (0, 0, SH - .03), fl, seg=48); T.uv_box(o, 1.6)
    bm = bmesh.new(); N = 48
    for i in range(N):
        a, b = math.tau * i / N, math.tau * (i + 1) / N; q = [bm.verts.new((r * math.cos(t), r * math.sin(t), z)) for r, t, z in ((STR - .05, a, 0), (STR - .05, b, 0), (STR - .05, b, SH - .06), (STR - .05, a, SH - .06))]; bm.faces.new(q).material_index = (i // 2) % 2
    T.mesh_obj("st_sk", bm, [tc("#2f6fc4"), tc("#fbf3e2")], W, smooth=False); torus("st_rim", STR, .035, (0, 0, SH - .03), (0, 0, 0), tc("#f2b632"), seg=64)
    bm = [bmesh.new(), bmesh.new()]
    for i in range(24):                                                         # gold swags on the skirt
        a = math.tau * (i + .5) / 24; p = [V((STR * math.cos(a + q * .115), STR * math.sin(a + q * .115), SH - .08 - .13 * (1 - q * q))) for q in np.linspace(-1, 1, 7)]
        for u, v in zip(p, p[1:]): bar(bm[0], u, v, .035)
    _hull(T.mesh_obj("st_sw", bm[0], tc("#e0343c"), "noline", smooth=False), .006, taper=0); bm[1].free()
def rug():
    """red carpet with a gold border and a row of little footlights along the front of the stage"""
    for q, (r_, c_) in enumerate(((1.24, "#f2b632"), (1.19, "#c22f3c"), (.98, "#f2b632"), (.955, "#d8434a"))): T.cyl(f"rug{q}", r_, .006, (.08, .0, SH + .001 + .002 * q), tc(c_), seg=56, c=W if q == 0 else "noline").scale = (1, .86, 1)
    for i in range(9):
        a = -math.pi / 2 + (i - 4) * .235; x, y = 1.50 * math.cos(a), 1.50 * math.sin(a); T.ell(f"ft_g{i}", (.045, .045, .05), (x, y, SH + .06), T.toon("lglobe2", "#fff0b8", shadow=(.9, .84, .8)), seg=14, rings=10); T.cyl(f"ft_b{i}", .055, .05, (x, y, SH + .025), tc("#f2b632"), seg=14)
        s = T.ell(f"ft_s{i}", (.085, .05, .085), (x + .05 * math.cos(a), y + .05 * math.sin(a), SH + .05), tc("#d99a2a"), seg=16, rings=10); s.rotation_euler = (0, 0, a + math.pi / 2)
FORKS = (-0.26, 0.28)
def stand():
    m = tc("#a83a34"); g = tc("#f2b632"); T.box("sd_b", (.86, .24, .04), (0, 0, SH + .031), m); T.box("sd_b2", (.72, .16, .04), (0, 0, SH + .07), m)
    for i, x in enumerate(FORKS):
        z = PC.z + x * math.tan(SLOPE) - PR_ / math.cos(SLOPE) - .012; o = lathe(f"sd_p{i}", [(0, SH + .09), (.055, SH + .09), (.055, SH + .13), (.026, SH + .18), (.026, z - .20), (.042, z - .17), (.026, z - .14), (.022, z - .035), (0, z - .035)], m, W, 16, smooth=False); o.location = (x, 0, 0)
        bm = bmesh.new(); pts = [V((x, (PR_ + .026) * math.sin(t), z + PR_ + .012 - (PR_ + .026) * math.cos(t))) for t in np.linspace(-1.45, 1.45, 11)]
        for a, b in zip(pts, pts[1:]): bar(bm, a, b, .034)
        _hull(T.mesh_obj(f"sd_f{i}", bm, g, "noline", smooth=False), .007, taper=0)
def goldpot():
    iron = T.toon("potiron", "#4a4458", gloss=0.5); h = GZ_ - SH + .035
    o = lathe("gp_h", [(0, .011), (.20, .011), (.20, .09), (.17, .10), (0, .10)], M["brick"], W, 20); o.location = POT                      # little brick hearth
    for i in range(9): a = i * 2.4; T.ell(f"gp_e{i}", (.035, .035, .025), (POT.x + .165 * math.cos(a), POT.y + .165 * math.sin(a), POT.z + .10), T.flat("ember" + "ab"[i % 2], ("#ff7a2a", "#ffb93a")[i % 2], 1.2), seg=10, rings=6)
    o = lathe("gp_p", [(0, .10), (.12, .10), (.165, .15), (.185, .24), (.175, h - .05), (.200, h - .03), (.200, h), (.178, h), (.165, h - .04), (.165, .2), (0, .2)], iron, W, 32); o.location = POT
    L_ = T.cyl("gp_l", .172, .01, (POT.x, POT.y, GZ_), T.flat("moltn", "#ffcf3a", 1.0), c="noline", seg=32); L_.visible_shadow = False
    ring = [torus(f"gp_r{i}", 1.0, .05, (POT.x, POT.y, GZ_ + .006), (0, 0, 0), T.flat("moltr", "#fff0a0", 1.0), c="noline", seg=32, rs=6) for i in range(2)]
    for s in (-1, 1): torus(f"gp_hd{s}", .045, .012, (POT.x + s * .205, POT.y, POT.z + h - .10), (D2(90), 0, 0), iron, seg=18)
    return ring
def grounds():
    g = T.box("ground", (90, 60, .1), (0, 24, -.05), T.toon("pr_g", "#ffffff", tex=P.tiles("pr_g", "#ecd2a2", "#c39a6a", 5, bond=0.5, seed=23, cracks=0.05, stains=5)), c="noline"); T.uv_box(g, 3.0)
    for s in (-1, 1):
        T.box(f"lawn{s}", (14, 26, .10), (s * 11.2, 20, .03), tc("#79b84a"), c=FAR); T.box(f"lawnc{s}", (.18, 26, .2), (s * 4.15, 20, .06), M["trim"], c=FAR)
        T.box(f"hedge{s}", (.6, 18, .7), (s * 5.0, 24, .35), M["green2"], c=FAR)
    T.box("grassf", (400, 200, .1), (0, 150, -.09), tc("#8cc05a"), c=FAR)
    tower(4.6, 74, 29.0, 0.0)
    # pavilions: domed hall on the left, blue-roofed gallery on the right, kiosk with the sign near the stage
    arcade("pvl", -11.2, -3.8, 21, 3.7, "#f0cf96", "#fbf0d8", FAR, 5); dome("dml", -6.6, 23.5, 6.0, 2.3, "#28a6a0", c=FAR); dome("dml2", -4.1, 22.2, 4.4, .75, "#28a6a0", c=FAR)
    arcade("pvr", 5.9, 14.0, 20, 3.4, "#e89a78", "#fbf0d8", FAR, 6); dome("dmr", 9.4, 23, 5.8, 2.1, "#2f6fc4", c=FAR); dome("dmr2", 6.8, 21.0, 4.1, .75, "#2f6fc4", c=FAR)
    kiosk(-1.80, 5.3)
    sg = T.box("kssign", (1.75, .06, .44), (-1.80, 3.9, 2.72), emit_tex("ksg", P.sign("parissg", "PARIS 1889", bg="#c8323a", fg="#ffe9a8", size=(1400, 352)), 1.0)); uvplane(sg)
    for s in (-.8, .8): rod(f"ksp{s}", (-1.80 + s, 3.97, 0), (-1.80 + s, 3.97, 3.0), .035, tc("#f3ecdf"))
    for i, (x, y) in enumerate(((-3.7, 9.5), (3.6, 7.6), (-3.8, 15), (3.8, 14), (-3.8, 22), (3.8, 22))): gaslamp(f"gl{i}", x, y, 3.0, W if y < 9 else FAR)
    for i, (x, y, h, r) in enumerate(((-6.6, 10.5, 1.9, 1.0), (5.0, 10.8, 1.7, .95), (-5.0, 16, 1.6, 1.0), (5.6, 16.5, 1.7, 1.05), (-10.5, 18, 2.2, 1.4), (6.4, 28, 3, 1.6), (-4.8, 36, 3.2, 1.7), (7.2, 40, 3.2, 1.9), (-9, 34, 3.2, 1.9), (-2.8, 44, 2.2, 1.7), (11, 44, 3, 2.0), (-14, 44, 3, 2.2))): tree(f"pt{i}", x, y, h, c=FAR, r=r, seed=i + 3, low=i > 1)
    flag("fa", -2.35, 1.95, 0, 3.5, .85, .55, d=-1); flag("fb", 2.35, 1.95, 0, 3.4, .85, .55, d=1)
    flag("fc", -6.6, 23.5, 9.3, 1.8, 1.6, 1.0, c=FAR, r=.05); flag("fd", 9.4, 23, 8.8, 1.8, 1.6, 1.0, c=FAR, r=.05); flag("fe", -9.2, 21, 4.2, 2.2, 1.2, .8, ("#ffc62e", "#e0343c"), FAR, r=.05); flag("ff", 5.9, 20, 3.9, 2.4, 1.3, .85, ("#2f56b8", "#ffc62e"), FAR, r=.05)
    flag("fg", -1.80, 5.3, 3.3, .8, .62, .4, ("#2f56b8", "#fbf6ee", "#e0343c"), r=.018); flag("fh", 2.9, 5.4, 0, 3.7, .85, .55, ("#ffc62e", "#e0343c")); flag("fi", 3.3, 12, 0, 4.6, 1.2, .8, c=FAR, r=.05); flag("fj", -3.2, 13, 0, 4.8, 1.2, .8, ("#ffc62e", "#2f56b8"), c=FAR, d=-1, r=.05)
    bunting("bnl", (-2.35, 1.95, 2.85), (-5.4, 3.0, 3.2)); bunting("bnr", (2.35, 1.95, 2.75), (5.4, 3.0, 3.2)); bunting("bnm", (-3.8, 15, 4.0), (3.8, 14, 4.0), .9, 22, .34, FAR)
    for i, a in enumerate(((-26, 150, 44, 9), (30, 160, 58, 10), (-46, 170, 66, 12), (52, 150, 40, 8), (4, 190, 84, 12), (-14, 140, 22, 5), (24, 150, 26, 6))): cloud(f"cl{i}", *a, 200 + i)
    cm = soft("cloudp", "#ffffff", shade=(.95, .97, 1.0), lo=-.1, hi=.9); [setattr(n.inputs["Strength"], "default_value", 1.3) for n in cm.node_tree.nodes if n.type == "EMISSION"]
    for o in bpy.data.objects:
        if o.name.startswith("cl") and o.type == "MESH" and o.data.materials and o.data.materials[0].name == "cloud": o.data.materials[0] = cm
    x = -46
    for i in range(16): w_ = 5.0 + (i * 5 % 4); b = MB(); h = 5.5 + (i * 3 % 5) * .7; b.box((w_, 5, h), (x + w_ / 2, 100, h / 2)); b.obj(f"tw{i}", fac_mat(i), FAR, 2.6); rf = MB(); rf.tri([(x, h), (x + w_, h), (x + w_ / 2, h + 1.6)], 97, 103); rf.obj(f"twr{i}", tc("#5f7fae"), FAR, 2.0); x += w_ + .1
    for i, x in enumerate((-2.55, 2.55)): planter(f"plt{i}", x, 1.05, r=.26, h=.42, flowers=("#ff5f6d", "#ffd23a")[i])
    for i in range(3): T.box(f"tr_{i}", (5.0, .5, .20 + .2 * i), (0, 3.05 + .5 * i, .10 + .1 * i), M["bench"], c="noline")           # low steps the back rows stand on
    return balloon(-10.5, 52, 23.5, 2.5)

# ================================================================ big pencil with paint that follows the pot and the brush
def paint_mat():
    """soft() shading whose base colour is wood, yellow left of 'yel' and gold left of 'gold' (metres along the pencil)"""
    m = soft("bigp", "#eab67c", shade=(0.72, 0.52, 0.55), lo=0.0, hi=1.2, gloss=0.65); N = m.node_tree.nodes; L = m.node_tree.links; mx = [n for n in N if n.type == "MIX" and n.data_type == "RGBA"]
    tcn = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tcn.outputs["Object"], sp.inputs[0])
    def math_(op, a, b, clamp=False):
        n = N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
        for i, q in enumerate((a, b)):
            if isinstance(q, (int, float)): n.inputs[i].default_value = q
            else: L.new(q, n.inputs[i])
        return n.outputs[0]
    ns = N.new("ShaderNodeTexNoise"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (42, 42, 5); L.new(tcn.outputs["Object"], mp.inputs[0]); L.new(mp.outputs[0], ns.inputs["Vector"]); ns.inputs["Scale"].default_value = 1.0
    grain = N.new("ShaderNodeTexNoise"); mg = N.new("ShaderNodeMapping"); mg.inputs["Scale"].default_value = (60, 60, 2.2); L.new(tcn.outputs["Object"], mg.inputs[0]); L.new(mg.outputs[0], grain.inputs["Vector"]); grain.inputs["Scale"].default_value = 1.0
    vals = {}
    def edge(name, amp):
        v = N.new("ShaderNodeValue"); v.outputs[0].default_value = -9; vals[name] = v.outputs[0]; e = math_("SUBTRACT", math_("ADD", v.outputs[0], math_("MULTIPLY", math_("SUBTRACT", ns.outputs[0], .5), amp)), sp.outputs["Z"])
        return e
    def mixc(fac, a, b):
        n = N.new("ShaderNodeMix"); n.data_type = "RGBA"; L.new(fac, n.inputs["Factor"])
        for s, q in (("A", a), ("B", b)):
            if isinstance(q, tuple): n.inputs[s].default_value = q
            else: L.new(q, n.inputs[s])
        return n.outputs["Result"]
    ey, eg = edge("yel", .10), edge("gold", .022); fy = math_("GREATER_THAN", ey, 0); fg = math_("GREATER_THAN", eg, 0)
    ln = math_("MULTIPLY", math_("GREATER_THAN", eg, -.006), math_("LESS_THAN", eg, 0))
    r2 = math_("ADD", math_("MULTIPLY", sp.outputs["X"], sp.outputs["X"]), math_("MULTIPLY", sp.outputs["Y"], sp.outputs["Y"])); core = math_("MULTIPLY", math_("LESS_THAN", r2, (PR_ * .34) ** 2), math_("LESS_THAN", sp.outputs["Z"], -HL + .004))
    gr = math_("GREATER_THAN", grain.outputs[0], .57); ang = math_("ARCTAN2", sp.outputs["X"], sp.outputs["Y"]); sh_ = math_("SINE", math_("ADD", math_("MULTIPLY", ang, 3), .9), 0)
    gold = mixc(math_("GREATER_THAN", sh_, .1), col3("#a85f06"), col3("#e39a14")); gold = mixc(math_("GREATER_THAN", sh_, .90), gold, col3("#fff2b0"))         # dark and light metal bands with a thin bright glint
    def ramp(k): c = mixc(gr, col3("#d6bfa6"), col3("#bb9b7c")); c = mixc(core, c, col3("#3a3a4a")); c = mixc(fy, c, col3("#ffd814")); c = mixc(ln, c, col3("#7a4a2a")); return mixc(fg, c, gold)
    base = ramp(1); sh = N.new("ShaderNodeMix"); sh.data_type = "RGBA"; sh.blend_type = "MULTIPLY"; sh.inputs["Factor"].default_value = 1; L.new(base, sh.inputs["A"]); sh.inputs["B"].default_value = (.74, .52, .48, 1)
    L.new(base, mx[0].inputs["A"]); L.new(sh.outputs["Result"], mx[0].inputs["B"])
    hl = mixc(fg, (1, .93, .78, 1), (1, .95, .55, 1)); L.new(hl, mx[1].inputs["B"]); return m, vals
def big_pencil():
    root = pencil("big", None, PL_, PR_, end=None, ol=.010); b = bpy.data.objects["big_body"]; bpy.data.objects.remove(b, do_unlink=True); 
    for o in list(bpy.data.objects):
        if o.name.startswith("big_body"): bpy.data.objects.remove(o, do_unlink=True)
    m, v = paint_mat(); t = PR_ * 5; o = lathe("big_body", [(0, -HL), (PR_ * .34, -HL), (PR_ * .78, -HL), (PR_, -HL + PR_ * .35), (PR_, -HL + GB), (PR_, 0), (PR_, HL - t)], m, "noline", 6); o.rotation_euler = (-math.pi / 2, 0, 0); o.parent = root; _hull(o, .010, taper=0.0); return root, v

# ================================================================ clothes
def lathe_hat(ch, nm, prof, col, band=None, bandz=None, tilt=0.0, z=.62):
    o = lathe(f"{ch.name}_{nm}", [(r * RX, z * RZ + h) for r, h in prof], soft(f"{nm}_{ch.name}", col, shade=(.58, .52, .72), lo=0., hi=1.4, gloss=.25), "chars", 36, smooth=False); o.location = (0, .012, 0); o.rotation_euler = (tilt, 0, 0); _add(ch, o)
    if band: b = lathe(f"{ch.name}_{nm}b", [(r * RX, z * RZ + h) for r, h in bandz], soft(f"{nm}b_{ch.name}", band), "chars", 36); b.location = (0, .012, 0); b.rotation_euler = (tilt, 0, 0); _add(ch, b, 0)
def bowler(ch, col="#4a3a34", band="#241a26"): lathe_hat(ch, "bow", [(0, 0), (1.16, .006), (1.30, .03), (1.28, .045), (.92, .03), (.90, .12), (.72, .21), (.40, .255), (0, .265)], col, band, [(.93, .035), (.92, .085)])
def boater(ch, band="#d8463c"): lathe_hat(ch, "boa", [(0, 0), (1.34, 0), (1.34, .028), (.88, .028), (.86, .155), (0, .16)], "#f6d98a", band, [(.895, .032), (.885, .095)])
def kepi(ch): lathe_hat(ch, "kep", [(0, -.01), (1.02, -.01), (1.0, .10), (.86, .21), (0, .215)], "#2f4a9a", "#d8323a", [(1.03, -.005), (1.02, .05)], z=.60)
def bonnet(ch, col, flower="#ff7f9a", feather="#fbf6ee"):
    lathe_hat(ch, "bon", [(0, 0), (1.2, -.02), (1.56, .03), (1.52, .05), (.86, .03), (.80, .13), (.50, .18), (0, .185)], col, flower, [(.875, .035), (.85, .075)], tilt=-.10, z=.66)
    for i in range(5):
        a = -.9 + i * .38; e = T.mesh_obj(f"{ch.name}_fl{i}", T.bm_sphere(.040, 12, 8), soft(f"flw_{ch.name}{i % 2}", (flower, "#ffd84a")[i % 2]), "chars"); e.location = (RX * 1.0 * math.sin(a), -RX * .95 * math.cos(a), RZ * .66 + .085); _add(ch, e, .008)
    bm = T.bm_sphere(1, 14, 10); fe = T.mesh_obj(f"{ch.name}_fea", bm, soft(f"fea_{ch.name}", feather), "chars")
    for v in fe.data.vertices: v.co = V((v.co.x * .035 * (1 - .5 * v.co.z) + .06 * v.co.z ** 2, v.co.y * .014, v.co.z * .15))
    fe.location = (RX * .75, .05, RZ * 1.25); fe.rotation_euler = (0, .35, 0); _add(ch, fe, .009)
def lady_hair(ch, col):
    shell_hat(ch, "hr", col, .56, -.60, -.25, 1.06, (((0, .7, .7), .22, 34, 1.2),), .2)
def skirt(ch, col, trim="#fbf0d8", s=1.0):
    pr = [(.128, .665), (.150, .60), (.205, .46), (.250, .28), (.285, .10), (.300, .012), (.27, .008)]; bm = bmesh.new(); N = 40; rows = []
    for i in range(N):
        a = math.tau * i / N; fold = 1 + .035 * math.cos(a * 10); b_ = .07 * max(0, math.sin(a)) ** 2
        rows.append([bm.verts.new((r * math.cos(a) * (1 + (fold - 1) * (1 - z / .66)), r * math.sin(a) * (1 + (fold - 1) * (1 - z / .66)) + b_ * (1 if .2 < z < .62 else .5 if z < .2 else 0), z)) for r, z in pr])
    for i in range(N):
        a, b = rows[i], rows[(i + 1) % N]
        for q in range(len(pr) - 1): bm.faces.new((a[q], a[q + 1], b[q + 1], b[q])).material_index = 1 if q == 4 else 0
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{ch.name}_skirt", bm, [soft(f"sk_{ch.name}", col, shade=(.60, .58, .74), lo=0, hi=1.4), soft(f"skt_{ch.name}", trim)], "chars"); o.parent = ch.root; _hull(o, OUTLINE * .85); return o
def bowtie(ch, col="#d8323a", buttons="#f2b632"):
    for s in (-1, 1):
        b = T.mesh_obj(f"{ch.name}_tie{s}", T.bm_cyl(.028, .055, 12, .008), soft(f"tie_{ch.name}", col), "noline"); b.parent = ch.torso; b.location = (s * .030, -TOR_RY_ - .004, .065); b.rotation_euler = (0, -s * math.pi / 2, 0); _hull(b, .006, taper=0)
    for i in range(2): b = T.mesh_obj(f"{ch.name}_btn{i}", T.bm_sphere(.014, 10, 8), soft(f"btn_{ch.name}", buttons), "noline"); b.parent = ch.torso; b.location = (0, -TOR_RY_ - .010, -.01 - .075 * i); _hull(b, .005, taper=0)
TOR_RY_ = .108
def man(n, shirt, seed, hat, tie="#d8323a", mo=False, hair="#4a3326", **k):
    ch = Char(n, shirt=shirt, hair=hair, hair_style="none", moustache=mo, **k); hat(ch); bowtie(ch, tie); return Act(ch, seed)
def lady(n, dress, seed, hat, hair="#6a3a22", flower="#ff7f9a", trim="#fbf0d8", **k):
    ch = Char(n, shirt=dress, hair=hair, hair_style="none", **k); lady_hair(ch, hair); 
    if hat: bonnet(ch, hat, flower)
    skirt(ch, dress, trim); return Act(ch, seed)
def boy(n, shirt, seed, cap="#3a5a8a", scale=.74): return Act(Char(n, shirt=shirt, hair="#7a4a26", hair_style="none", hat="cap", hat_col=cap, scale=scale), seed)
def hand_flag(n, cols=TC):
    r = _em(n); o = rod(n + "_s", (0, -.05, 0), (0, .34, 0), .008, tc("#f3ecdf"), c="noline"); o.parent = r; bm = bmesh.new()
    for i in range(3): v = [bm.verts.new((x, y, .012 * math.sin(x * 26))) for x, y in ((.07 * i, .18), (.07 * i + .07, .18), (.07 * i + .07, .33), (.07 * i, .33))]; bm.faces.new(v).material_index = i
    p = T.mesh_obj(n + "_f", bm, [T.flat("hf" + c[1:], c, .95) for c in cols], "noline", smooth=False); p.parent = r; return r
def parasol(n, c1, c2):
    r = _em(n); o = rod(n + "_s", (0, -.10, 0), (0, .80, 0), .010, M["bench"], c="noline"); o.parent = r; bm = bmesh.new(); N = 12; top = bm.verts.new((0, .80, 0)); mid = [bm.verts.new((.24 * math.cos(math.tau * i / N), .74, .24 * math.sin(math.tau * i / N))) for i in range(N)]; lo_ = [bm.verts.new((.40 * math.cos(math.tau * i / N), .60, .40 * math.sin(math.tau * i / N))) for i in range(N)]
    for i in range(N): j = (i + 1) % N; bm.faces.new((top, mid[i], mid[j])).material_index = i % 2; bm.faces.new((mid[i], lo_[i], lo_[j], mid[j])).material_index = i % 2
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.006); p = T.mesh_obj(n + "_c", bm, [soft("ps" + c[1:], c, shade=(.7, .64, .8)) for c in (c1, c2)], "noline", smooth=False); p.parent = r; _hull(p, .009, taper=0); return r

# ================================================================ story props
def diamond(r=.205):
    """brilliant cut stone, point down: flat facets in ice blues"""
    root = _em("dia"); bm = bmesh.new(); N = 8; ring = lambda q, z, o: [bm.verts.new((q * r * math.cos(math.tau * (i + o) / N), q * r * math.sin(math.tau * (i + o) / N), z * r)) for i in range(N)]
    t, m, g, p, c = ring(.56, .42, 0), ring(.84, .26, .5), ring(1., 0, 0), ring(.52, -.52, .5), bm.verts.new((0, 0, -1.02 * r)); F_ = []
    F_.append(bm.faces.new(t))
    for i in range(N):
        j = (i + 1) % N; F_ += [bm.faces.new(q) for q in ((t[i], m[i], t[j]), (t[j], m[i], g[j]), (t[i], g[i], m[i]), (m[i], g[i], g[j]), (g[i], p[i], g[j]), (g[j], p[i], p[j]), (p[i], c, p[j]))]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); rr = random.Random(5)
    for k, fc in enumerate(F_): fc.material_index = 0 if k == 0 else (k * 5 + rr.randint(0, 2)) % 5
    eb = bmesh.new()
    for e in bm.edges: bar(eb, e.verts[0].co * 1.004, e.verts[1].co * 1.004, .0055)
    q = T.mesh_obj("dia_e", eb, T.flat("diae", "#174a86", 1.0), "noline", smooth=False); q.parent = root
    o = T.mesh_obj("dia_m", bm, [T.flat(f"dia{i}", c_, 1.0) for i, c_ in enumerate(("#ffffff", "#7fe9ff", "#27bdf0", "#c8f8ff", "#1590da"))], "noline", smooth=False); o.parent = root; _hull(o, .013, taper=0); return root
def cushion():
    root = _em("cus"); bm = T.bm_sphere(1, 36, 18)
    for v in bm.verts:
        x, y, z = v.co; k = (abs(x) ** 4 + abs(y) ** 4) ** .25 or 1; h = math.hypot(x, y); q = h / k * .98 if h > 1e-5 else 1; dent = .032 * math.exp(-(h / .35) ** 2) if z > 0 else 0; v.co = V((x * .20 * q, y * .16 * q, z * .062 - dent))
    o = T.mesh_obj("cus_m", bm, soft("velv", "#c02a5a", shade=(.5, .4, .62), lo=0, hi=1.3, gloss=.25), "noline"); o.parent = root; _hull(o, .010, taper=.2)
    for sx in (-1, 1):
        for sy in (-1, 1):
            a = T.ell(f"cus_t{sx}{sy}", (.024, .024, .024), (sx * .175, sy * .138, -.004), GOLDP, c="noline", seg=12, rings=8); b = T.cyl(f"cus_u{sx}{sy}", .020, .07, (sx * .18, sy * .143, -.050), GOLDP, c="noline", seg=10, r2=.008)
            for p in (a, b): p.parent = root; _hull(p, .006, taper=0)
    return root
def brush():
    r = _em("brush"); a = rod("br_h", (0, -.07, 0), (0, .09, 0), .016, soft("handle", "#a8683a", shade=(.55, .45, .6)), c="noline"); b = T.box("br_f", (.13, .05, .046), (0, .115, 0), soft("pfer", "#b9c4cf", shade=(.5, .52, .7), gloss=.8), c="noline")
    bm = T.bm_box(1, 1, 1); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=3, use_grid_fill=True)
    for v in bm.verts: q = v.co.y + .5; v.co = V((v.co.x * lerp(.12, .15, q) * (1 - .25 * max(0, q - .7)), .14 + .10 * q + .012 * math.cos(v.co.x * 9) * q, v.co.z * lerp(.045, .062, q)))
    c = T.mesh_obj("br_b", bm, soft("wetyel", "#ffc928", shade=(.8, .56, .45), gloss=.7), "noline")
    for p in (a, b, c): p.parent = r; _hull(p, .007, taper=0)
    return r
BRL = .235                      # hand to bristle tip
def bucket():
    r = _em("bkt"); pr = [(0, -.30), (.070, -.30), (.092, -.12), (.100, -.12), (.100, -.108), (.084, -.115), (.080, -.14), (0, -.14)]; o = lathe("bk_b", pr, soft("bktm", "#4f9fd8", shade=(.5, .5, .72), gloss=.6), "noline", 24); o.parent = r; _hull(o, .008, taper=0)
    l = T.cyl("bk_l", .080, .006, (0, 0, -.137), T.flat("paintl", "#ffc928", 1.0), c="noline"); l.parent = r
    for i in range(5): a = math.pi / 5 * i; b_ = math.pi / 5 * (i + 1); q = rod(f"bk_h{i}", (.097 * math.cos(a), 0, -.115 + .115 * math.sin(a)), (.097 * math.cos(b_), 0, -.115 + .115 * math.sin(b_)), .006, T.flat("limb_ink", INK), c="noline"); q.parent = r
    for i, (a, h) in enumerate(((-1.9, .08), (-1.2, .05), (-.6, .10))): d = T.ell(f"bk_d{i}", (.013, .010, h / 2), (.088 * math.cos(a), .088 * math.sin(a), -.12 - h / 2), T.flat("paintl", "#ffc928", 1.0), c="noline", seg=10, rings=8); d.parent = r
    return r
NU, NV, CL = 44, 28, .73         # cloth: along, across, half length
def cloth_mesh():
    bm = bmesh.new(); vv = [[bm.verts.new((i * .01, j * .01, 0)) for j in range(NV + 1)] for i in range(NU + 1)]
    for i in range(NU):
        for j in range(NV): bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1])).material_index = 1 if j in (0, NV - 1) or i in (0, NU - 1) else 0
    return T.mesh_obj("cloth", bm, [T.toon("clthr", "#8a2fb0", shadow=(.52, .44, .74), ao=False), T.toon("clthg", "#f2b632", shadow=(.7, .58, .6), ao=False)], W)
def drape(x, v):
    """point of the cloth hanging over the resting pencil; v -1..1 across"""
    s = abs(v) * .60; sg = 1 if v > 0 else -1; R_ = PR_ + .052; a = s / R_; zc = PC.z + x * math.tan(SLOPE)
    if a < 1.45: return V((x, sg * R_ * math.sin(a), zc + R_ * math.cos(a)))
    d = s - 1.45 * R_; k = d / .5; y = R_ + .02 + .085 * k ** 1.2 + .030 * k * math.sin(x * 26 + sg) + .012 * k * math.sin(x * 51 + 2); return V((x + .02 * k * math.sin(x * 9), sg * y, zc + R_ * .12 - d))
def pose_cloth(o, f, hand):
    t = f - CLOTH; D_ = 0 if t <= 0 else 2 * CL * min(1.0, (t / 7.0)) ** 1.5; free = max(0, t - 7); co = []; end = V((-CL, 0, PC.z - CL * math.tan(SLOPE) + .02)); att = 1 - ss(free / 4)
    if free > 0: ph = D2(16) - D2(42) * math.sin(min(free / 11, 1) * math.pi) * (1 if free < 11 else 0) - D2(16) * ss(free / 6) + D2(12) * math.sin((free - 11) * .28) * math.exp(-(free - 11) / 16) * (free > 11); LN = lerp(.50, .74, ss(free / 8)); tail = hand + V((math.sin(ph) * LN, -.03, -math.cos(ph) * LN)); tail = end.lerp(tail, ss(free / 3.5))
    else: tail = end
    L_ = (tail - hand).length; mid = (hand + tail) / 2 + V((-.10, 0, .12)) * (att + .15) + V((-.10 * math.exp(-free / 6), 0, 0))
    for i in range(NU + 1):
        x0 = -CL + 2 * CL * i / NU
        if x0 - D_ > -CL or D_ == 0:
            for j in range(NV + 1): co += drape(x0 - D_, 2 * j / NV - 1)[:]
            continue
        q = min(1.0, (x0 + CL) / max(1e-4, D_ if t < 7 else 2 * CL)); c = hand * (1 - q) ** 2 + mid * 2 * q * (1 - q) + tail * q * q; tan = ((mid - hand) * (1 - q) + (tail - mid) * q); tan = tan.normalized() if tan.length > 1e-5 else V((0, 0, -1)); sd = V((tan.z, .25, -tan.x)).normalized(); w = .60 * lerp(.05, .46, min(1, q * 1.6) ** .8); hem = ss((q - .60) / .40) * att
        for j in range(NV + 1):
            v = 2 * j / NV - 1; p = c + sd * v * w + V((0, .045 * q ** .6 * math.sin(v * 11 + q * 5 - f * .30), .015 * math.sin(v * 7))) ; co += (p.lerp(drape(-CL + .0, v), hem) if hem > 0 else p)[:]
    o.data.vertices.foreach_set("co", co); o.data.update()

RINGS = None
ring_ = goldpot(); stage(); rug(); stand(); BAL = grounds(); finish_uv()
big, PV = big_pencil(); CLO = cloth_mesh(); CUS = cushion(); DIAM = diamond(); BR = brush(); BK = bucket()
stars = [star(f"ps{i}", c) for i, c in enumerate(("#ffffff", "#fff3a0", "#ffffff", "#fff3a0", "#ffffff", "#d8f6ff"))]
drops = [drop(f"gd{i}", "#ffc02e", 1.0) for i in range(8)]; pdrops = [drop(f"yd{i}", "#ffc928", .9) for i in range(7)]
mk = maker()
ast = lady("ast", "#1fa7a0", 5, "#fbe6b8", "#a8502a", "#ff6f7f")
import char3d; char3d._shell.__defaults__ = ((), 48, 28, None)                      # lighter hair for everybody in the crowd
# ---- crowd: (actor, x, y, yaw, z, kind of prop)
th = lambda col, band: (lambda ch: top_hat(ch, col, band)); bw_ = lambda col: (lambda ch: bowler(ch, col)); bo = lambda band: (lambda ch: boater(ch, band))
CR = [(man("ca", "#d2622a", 11, bo("#2f56b8"), "#2f56b8", True), -1.24, 2.30, 10, 0, None), (lady("cb", "#f07a9a", 12, "#fff0d0", "#3a2620", "#e0343c"), -.70, 2.38, 6, 0, None),
      (man("cc", "#3f8f4a", 13, th("#2f3a5a", "#f2b632"), "#ffc62e", True, "#8a4a26"), .34, 2.42, -2, 0, None), (lady("cd", "#8a5fd0", 14, "#ffd23a", "#c87a32", "#ffffff"), .92, 2.36, -6, 0, "par"),
      (man("ce", "#c23a4a", 15, bw_("#5a4438"), "#fbf6ee", False), 1.48, 2.30, -12, 0, "flag"), (man("cf", "#2f8fc4", 16, bw_("#3a3450"), "#ffc62e", True, "#241a20"), -2.30, 1.45, 42, 0, "flag"),
      (lady("cg", "#e8a02a", 17, "#c23a4a", "#2a1c1c", "#fbf6ee"), 2.40, 1.45, -44, 0, None), (man("ch", "#7a4fb0", 18, th("#4a2f3a", "#8fd0e8"), "#fbf6ee", True), -1.18, 3.05, 8, .20, None),
      (lady("ci", "#3fb08a", 19, "#fbf0e0", "#5a2f1e", "#ff9f3a"), -.52, 3.10, 3, .20, "par2"), (man("cj", "#3a5fb8", 20, kepi, "#fbf6ee", True), .05, 3.10, 0, .20, None),
      (man("ck", "#e0b03a", 21, bo("#d8323a"), "#d8323a", False), .64, 3.08, -4, .20, None), (lady("cl", "#d8463c", 22, "#8fd0e8", "#6a3a22", "#ffd23a"), 1.22, 3.05, -9, .20, None),
      (boy("cm", "#ffd23a", 23), -2.45, .55, 62, 0, "flag"), (boy("cn", "#e0506a", 24, "#3f8f4a"), 2.55, .60, -62, 0, None)]
FG = [(boy("fa5", "#ffb62e", 35, "#2f8f6a", .60), -.46, -2.02, 172, 0, None), (Act(Char("fa6", shirt="#8a5fd0", hair="#8a4a26", scale=.58), 36), .50, -2.02, 188, 0, None)]
PROP = {}
for a, x, y, yw, z, p in CR + FG:
    if p == "flag": PROP[a.ch.name] = hand_flag("hf" + a.ch.name)
    if p == "par": PROP[a.ch.name] = parasol("pa" + a.ch.name, "#fbf6ee", "#ff8fa8")
    if p == "par2": PROP[a.ch.name] = parasol("pa" + a.ch.name, "#fff0b8", "#3f9fd0")
for o in list(T.coll("chars").objects):                                        # the crowd keeps its outline shells but skips the slow second ink pass
    if o.name.split("_")[0] not in ("mk", "ast"): T.coll("noline").objects.link(o); T.coll("chars").objects.unlink(o)
def thin(o, k):
    """fewer polygons for small background things: the ink pass costs time for every face in the scene"""
    d = o.modifiers.new("dec", "DECIMATE"); d.ratio = k; dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.remove(d); o.data = me
for o in list(bpy.data.objects):
    if o.type != "MESH": continue
    p = o.name.split("_")[0]
    if p[:2] in ("cl", "pt") and len(o.data.polygons) > 60 and o.name[2].isdigit(): thin(o, .5)
def show(a, on):
    if getattr(a, "on", None) != on:
        a.on = on
        for o in [a.ch.root, *a.ch.root.children_recursive]: o.hide_render = not on
CONF = 150
def confetti():
    bm = bmesh.new()
    for i in range(CONF): v = [bm.verts.new((x, 0, z)) for x, z in ((0, 0), (.01, 0), (.01, .01), (0, .01))]; bm.faces.new(v).material_index = i % 4
    return T.mesh_obj("conf", bm, [T.flat("cf" + c[1:], c, 1.0) for c in ("#ffd23a", "#ff5f6d", "#ffffff", "#4fb0f0")], "noline", smooth=False)
CO = confetti()

# ================================================================ acting helpers
def grip(act, name, f, **t):
    for s in "LR":
        w = t.get(s)
        if w is not None:
            d = (act.ch.hand_world(s) - w).length
            if d > 0.012: print(f"REACH {f} {name}{s} {d:.3f}", flush=True)
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def rest(a, s): return wp(a, REST[s])
def twinkle(i, p, f, f0, k=.09, n=12):
    u = (f - f0) / n; s = stars[i]
    if 0 < u < 1: q = k * math.sin(math.pi * min(1, u * 1.1 + .05)); s.scale = (q,) * 3; s.location = V(p) + V((0, -.06, .02 * u)); s.rotation_euler = (0, .7 * u + i, 0)
def react(a, i, f, stand_=True):
    """what one spectator does at frame f: (expression, armL, armR, lean, bob, tilt)"""
    d = (i * 7 % 5); s = a.seed; cl = .045 * abs(math.sin(f * .55 + s)); w = math.sin(f * .45 + s)
    clap = (V((.02 + cl, -.27, .76)), V((-.02 - cl, -.27, .74))); cheek = (V((.245, -.14, 1.00)), V((-.245, -.14, 1.00))); up = (V((.27, -.07, 1.17 + .04 * w)), V((-.27, -.07, 1.17 - .04 * w))); r = (V(REST["L"]), V(REST["R"])); one = (V((.27, -.09, 1.14 + .03 * w)), V(REST["R"]))
    K = [(-99, "smile", r, 0, 0), (CLOTH - 26 + d, ("smile", "confused", "neutral")[i % 3], r, .03, 0), (CLOTH + 4 + d, ("shock", "happy", "grin")[i % 3], (cheek, clap, up)[i % 3], .02, 1), (CLOTH + 18 + d, ("grin", "happy")[i % 2], clap, 0, .5),
         (CUT2, "smile", r if i % 2 else clap, .03, 0), (DIP + 1 + d // 2, ("shock", "worried", "confused")[i % 3], r if i % 3 else cheek, .07, 0), (GOLDW - 2 + d // 2, ("shock", "grin", "shock")[i % 3], (cheek, up, clap)[i % 3], .02, 1),
         (CUT3, "smile", clap if i % 2 else r, 0, 0), (DIA - 2 + d // 2, ("shock", "shock", "happy", "grin")[i % 4], (cheek, one, clap, cheek)[i % 4], .05, .6), (PAINT - 4 + d // 2, ("confused", "smile", "neutral")[i % 3], r, .06, 0), (YEL - 5 + d // 2, ("laugh", "grin", "happy")[i % 3], up, 0, 1.6)]
    j = max(q for q, e in enumerate(K) if f >= e[0]); A, B_ = K[max(0, j - 1)], K[j]; k = ss((f - B_[0]) / 7) if B_[0] not in (CUT2, CUT3) else 1
    hop = lerp(A[4], B_[4], k); return B_[1], mix(A[2][0], B_[2][0], k), mix(A[2][1], B_[2][1], k), lerp(A[3], B_[3], k), hop * .022 * abs(math.sin(f * .30 + s)), .05 * math.sin(f * .09 + s)
def crowd(f):
    for i, (a, x, y, yw, z, p) in enumerate(CR + FG):
        front = i >= len(CR)
        show(a, not (front and f >= CUT2))
        if not a.on: continue
        e, L, R, ln, bob, tl = react(a, i, f); a.at(x, y, yw, z); h = a.ch.scale
        if p in ("par", "par2"): R = V((-.20, -.20, .84)); 
        if p == "flag": R = V((-.26, -.10, 1.10 + .03 * math.sin(f * .3 + i)))
        if h != 1: pass
        a.pose(f, e, armL=tuple(L), armR=tuple(R), look=0 if abs(x) < .3 else (1 if x < 0 else -1), lean=ln, bob=bob, head_tilt=tl, head_yaw=.10 * math.sin(f * .05 + i))
        if a.ch.name in PROP:
            o = PROP[a.ch.name]; w = a.ch.hand_world("R"); sw = .35 * math.sin(f * .28 + i) if p == "flag" else .05 * math.sin(f * .06 + i)
            hold(o, w, V((sw - (.30 if p != "flag" else 0), .12 if p != "flag" else 0, 1)), w + V((0, -1, .0)))
def confetti_pose(f):
    t0 = YEL - 2; co = []; rr = random.Random(3)
    for i in range(CONF):
        a = CR[i % len(CR)]; s0 = rr.uniform(0, 7); vx, vy, vz = rr.uniform(-.018, .018), rr.uniform(-.030, .0), rr.uniform(.085, .135); ph = rr.uniform(0, 6); sz = rr.uniform(.026, .044); t = f - t0 - s0; dx = rr.uniform(-.2, .2)
        if t <= 0: co += [0, 0, -9] * 4; continue
        z = a[4] + 1.35 + (vz / .075) * (1 - math.exp(-.075 * t)) * 1.0 - .011 * t; dr = (1 - math.exp(-.06 * t)) / .06; c = V((a[1] + dx + vx * dr + .03 * math.sin(t * .2 + ph), a[2] - .1 + vy * dr, max(.01, z))); a1 = t * .33 + ph; u = V((math.cos(a1 * .4), math.sin(a1 * .4), 0)) * sz; w = V((0, math.sin(a1), math.cos(a1))) * sz
        for p in (c - u - w, c + u - w, c + u + w, c - u + w): co += p[:]
    CO.data.vertices.foreach_set("co", co); CO.data.update()
def set_pencil(c, d): hold(big, c, d, V(c) + V((0, -1, .35)))
def on_stand(): set_pencil(PC, PD)
def along(c, d, s, off=(0, 0, 0)): return V(c) + V(d).normalized() * s + V(off)
def hide(*os):
    for o in os: o.location = (0, 0, -20)
def steps(f, ks, w=.085):
    """side steps: ks = ((f0, f1, x0, x1), ...); returns body x and local-free world foot xs with lifts, feet stay planted between steps"""
    x = ks[0][2]; fl, fr = x + w, x - w; zl = zr = 0
    for a, b, x0, x1 in ks:
        u = (f - a) / (b - a)
        if u <= 0: break
        x = lerp(x0, x1, ss(u)); lead = x1 > x0; u1, u2 = max(0, min(1, u / .52)), max(0, min(1, (u - .48) / .52)); A, B_ = (u1, u2) if lead else (u2, u1)
        fl = lerp(x0 + w, x1 + w, ss(A)); fr = lerp(x0 - w, x1 - w, ss(B_)); zl = .05 * math.sin(math.pi * A); zr = .05 * math.sin(math.pi * B_)
    return x, (fl, zl), (fr, zr)
def legs(a, l, r): 
    q = Matrix.Rotation(-a.yaw, 3, "Z"); return tuple(tuple(q @ V((p[0] - a.x, 0, p[1]))) for p in (l, r))

# ================================================================ shot 1: the cloth
def shot_cloth(f):
    hide(CUS, DIAM, BR, BK); show(ast, False); on_stand(); t = f - CLOTH
    x, fl, fr = steps(f, ((CLOTH - 1, CLOTH + 8, -.42, -.60),)); y = .34; mk.at(x, y, lerp(-4, 8, ss(t / 8)), SH)
    g0 = drape(-CL + .02, 0) + V((0, .02, .018)); h1 = V((-.90, .20, SH + 1.12)); u = ss(t / 9) if t > 0 else 0
    hand = mix(g0, V((-.86, .05, SH + .96)), min(1, max(0, t / 6)) ** 1.3) if t < 6 else mix(V((-.86, .05, SH + .96)), h1, ss((t - 6) / 8)); hand.z += .02 * math.sin(f * .15) * ss((t - 14) / 6)
    reach = ss((f - (CLOTH - 26)) / 11); hr = mix(V((-.36 - .24, .10, SH + 1.02 + .03 * math.sin(f * .3))), g0, reach, .05) if t < 0 else hand
    ant = ss((f - (CLOTH - 9)) / 6) * (1 - ss((t + 1) / 4))
    hl_open = V((-.02, .08, SH + 1.05)); wave = V((x + .32, .20, SH + 1.10 + .035 * math.sin(f * .35))); hl = mix(wave, V((x + .24, .10, SH + .93)), ss((f - CLOTH + 24) / 10)) if t < 0 else mix(V((x + .24, .10, SH + .93)), V((x + .36, .12, SH + 1.02 + .012 * math.sin(f * .4))), ss(t / 9), .10)
    e = "grin" if f < CLOTH - 26 else "smug" if t < 0 else "laugh" if t < 26 else "grin"
    mk.pose(f, e, armL=hl, armR=hr, legs=legs(mk, fl, fr), look=0, lean=.05 * reach * (1 - ss(t / 5)) + .05 * ant - .05 * ss(t / 6), head_yaw=lerp(.0, -.12, reach) * (1 - ss(t / 8)) + .06 * math.sin(f * .07), head_nod=.05 * reach * (1 - ss(t / 5)) - .06 * ss(t / 8), head_tilt=.05 * math.sin(f * .11), bob=-.035 * ant + .012 * abs(math.sin(f * .22)) * ss((t - 10) / 6))
    grip(mk, "mk", f, R=hr if t > -14 else None); pose_cloth(CLO, f, hand if t >= 0 else g0)
    if t >= 0:
        for i, (s, o) in enumerate(((-.5, 8), (.1, 11), (.56, 14), (-.2, 24), (.4, 28))): twinkle(i, along(PC, PD, s, (0, -.05, .06)), f, CLOTH + o, .085)
# ================================================================ shot 2: the gold
GY = 24
def shot_gold(f):
    hide(CUS, DIAM, BR, BK, CLO); show(ast, False); UP, DN = SH + .53, GZ_ - .30
    a0 = D2(60); t = f - DIP; EZ = ((CUT2, UP), (DIP - 4, UP + .015), (DIP + 6, DN), (DIP + 15, DN), (GOLDW - 7, UP))
    ez = key(f, EZ)[0]; k = ss((f - GOLDW + 11) / 11); k2 = ss((f - GOLDW + 5) / 9)                                       # out of the pot, turn it below the chin, then lift it
    ex = POT.x - .09 + .012 * math.sin(max(0, min(1, (t - 5) / 10)) * math.tau); E = V((lerp(ex, -1.20, k), POT.y + .02 * k, lerp(ez, SH + .84 + .012 * math.sin(f * .2), k2))); A = lerp(a0, D2(-7), k); d = V((math.cos(A), 0, math.sin(A))); c = E + d * HL; set_pencil(c, d)
    G_.v = max(0, min(GB, max((GZ_ - key(q, EZ)[0]) / math.sin(a0) for q in range(CUT2, min(f, DIP + 16) + 1))))              # everything that has been under the surface stays gold
    PV["gold"].default_value = -HL + G_.v if G_.v > 0 else -9
    mk.at(lerp(-.70, -.67, k), -.08, lerp(GY, 4, k), SH); s1, s2 = lerp(.47, .36, k), lerp(.60, .74, k)
    hr, hl = along(E, d, s1, (-.03 * (1 - k), .05, 0)), along(E, d, s2, (0, .06, 0))
    mk.pose(f, "smile" if f < DIP - 2 else "nervous" if f < DIP + 5 else "smug" if f < GOLDW - 6 else "grin" if f < GOLDW + 2 else "laugh", armR=hr, armL=hl, look=1 if f < GOLDW - 4 else 0, lean=lerp(.12, 0, k) + .05 * ss((DIP + 8 - abs(t - 6)) / 8) * (1 - k), head_yaw=lerp(.10, -.10, k), head_nod=lerp(.12, -.06, k), head_tilt=.04 * math.sin(f * .13) - .13 * (1 - k), bob=-.10 * (1 - ss((ez - DN) / (UP - DN))) * (1 - k))
    grip(mk, "mk", f, R=hr, L=hl)
    for i, r in enumerate(ring_):
        u = (f - DIP - 3 * i) / 14; r.location = (POT.x + .02, POT.y, GZ_ + .006); r.scale = (lerp(.06, .15, u),) * 2 + (.10,) if 0 < u < 1 else (0,) * 3
    for i, o in enumerate(drops):
        o.location = (0, 0, -20)
        if i < 5:                                                             # little splash
            u = (f - DIP) / 9
            if 0 < u < 1: a = i * 1.3 + 2.6; o.location = V((POT.x + (.06 + .07 * u) * math.cos(a), POT.y + (.06 + .05 * u) * math.sin(a), GZ_ + .13 * 4 * u * (1 - u))); o.rotation_euler = (0, 0, 0)
        else:                                                                 # drips fall back into the pot
            b0 = GOLDW - 14 + (i - 5) * 2; u = f - b0; z = key(b0, EZ)[0] - .02 - .010 * u * u
            if u >= 0 and z > GZ_: o.location = (lerp(ex, -1.20, ss((b0 - GOLDW + 11) / 11)), POT.y, z)
    for i, (s, o) in enumerate(((-.04, 1), (.24, 5), (.06, 9), (.34, 12))): twinkle(i, along(E, d, s, (0, -.06, .085)), f, GOLDW + o - 3, .065, 11)
class G_: v = 0
# ================================================================ shot 3: diamond, then yellow
AX0, AX1, AY = 1.52, .88, -.02
CUS.scale = (1.2,) * 3
wk = Walk([(AX0, AY), (AX1, AY)], CUT3 - 6, DIA - 10)
S0, S1_ = -HL + GB - .02, HL - PR_ * 5 + .01                                    # the stroke along the pencil
def front_at(f): return lerp(S0, S1_, (lambda u: u * u * (3 - 2 * u) * .5 + u * .5)(max(0, min(1, (f - PAINT) / (YEL - PAINT)))))
def shot_show(f):
    show(ast, True); hide(CLO); on_stand(); PV["gold"].default_value = -HL + GB; ring_[0].scale = ring_[1].scale = (0,) * 3
    PV["yel"].default_value = front_at(f) if f > PAINT else -9
    # ---- assistant with the cushion
    up = ss((f - DIA + 7) / 9); hs = .012 * math.sin(f * .16); yw = -60
    d_ = wk.dist(f); p = wk.pos(d_); u = ss((f - DIA + 14) / 9); ast.at(p.x, p.y, lerp(-52, yw, u), SH); mv = 1 - ss((f - DIA + 11) / 5); bobw = .014 * abs(math.sin(d_ * 9)) * mv
    cq = Matrix.Rotation(lerp(D2(-52), D2(yw), u), 3, "Z"); cc = V((p.x, p.y, SH)) + cq @ V((0, lerp(-.335, -.345, up), lerp(.64, .985, up) + hs + bobw)); CUS.location = cc; CUS.rotation_euler = (0, 0, cq.to_euler().z); DIAM.location = cc + V((0, 0, .222)); DIAM.rotation_euler = (0, 0, .35 * math.sin((f - DIA) * .06) + .2)
    hl, hr = cc + cq @ V((.13, .10, -.074)), cc + cq @ V((-.13, .10, -.074)); show(ast, f < CUT4)
    if f >= CUT4: hide(CUS, DIAM)
    ast.pose(f, "smile" if f < DIA - 3 else "happy", armL=hl, armR=hr, look=0, lean=.05 * mv - .03 * up, bob=bobw, head_tilt=.05 * math.sin(f * .1), head_yaw=lerp(.25, .72, u))
    grip(ast, "ast", f, L=hl, R=hr)
    if f < CUT4:
        for i, (o, dx, dz, sz) in enumerate(((-3, -.17, .13, .15), (2, .15, .10, .11), (6, -.04, .17, .12), (10, -.19, .00, .10), (14, .17, .12, .13), (18, -.12, .15, .12))): twinkle(i, DIAM.location + V((dx, -.20, dz)), f, DIA + o, sz, 10)
    # ---- maker: brush in the bucket, admires the stone, then one long stroke
    x, fl, fr = steps(f, ((PAINT - 14, PAINT - 3, -.66, -.60), (PAINT, PAINT + 10, -.60, -.27), (PAINT + 10, PAINT + 21, -.27, .06))); y = .37; x, fl, fr = (-.50, (-.415, 0), (-.585, 0)) if f < CUT4 else (x, fl, fr); fin = ss((f - YEL - 1) / 8)
    mk.at(x, y, lerp(16, 22, ss((f - PAINT + 10) / 8)) * (1 - fin), SH); dip_ = .5 + .5 * math.sin(f * .28)
    bk0 = wp(mk, (-.13, -.25, .80)); bk1 = wp(mk, (-.30, -.12, .72)); kb = ss((f - PAINT + 12) / 8); bk = mix(bk0, bk1, kb); bk = mix(bk, wp(mk, (-.30, -.08, 1.10)), fin)
    BK.location = bk; BK.rotation_euler = (.0, .10 * math.sin(f * .2) + .12 * fin * math.sin(f * .33), .2)
    s = front_at(f); P_ = along(PC, PD, s, (.0, -.012, PR_ * .97)); bd = V((.06, -.60, -.80)).normalized(); hb = P_ - bd * (BRL - .012)                 # bristles rest on the top edge, slightly bent
    stir = bk0 + V((.022 * math.cos(f * .3), .012 * math.sin(f * .3), -.137 + .235 + .010 * dip_ - .02)); kd = ss((f - PAINT + 11) / 10.5)
    h_ = mix(stir, hb, kd, .05) + V((0, -.06 * math.sin(math.pi * kd), 0)); dr = V((-.05, -.05, -1)).lerp(bd, ss((f - PAINT + 9) / 8)).normalized(); fu = wp(mk, (.30, -.10, 1.13 + .03 * math.sin(f * .33))); h_ = mix(h_, fu, fin, .05); dr = dr.lerp(V((.25, -.15, 1)), ss((f - YEL - 1) / 7)).normalized()
    hold(BR, h_, dr, h_ + V((0, -1, .25)))
    str_ = ss((f - PAINT) / 5) * (1 - fin)
    mk.pose(f, "smile" if f < DIA - 2 else "smug" if f < PAINT - 10 else "grin" if f < YEL else "laugh", armL=h_, armR=bk, legs=legs(mk, fl, fr), look=1 if f < YEL else 0, lean=.02 + .07 * str_, head_yaw=lerp(.22, .10, ss((f - PAINT + 10) / 8)) * (1 - fin), head_nod=.10 * str_ - .07 * fin, head_tilt=.04 * math.sin(f * .12), bob=.012 * abs(math.sin(f * .30)) * fin)
    grip(mk, "mk", f, L=h_, R=bk)
    for i, o in enumerate(pdrops):                                             # paint flicked off the bristles
        t0 = PAINT + 4 + i * 3; u = f - t0; o.location = (0, 0, -20)
        if 0 <= u < 16:
            q = along(PC, PD, front_at(t0), (.03, -.05, PR_)); vx = .010 + .006 * (i % 3); z = q.z + (.035 + .008 * (i % 2)) * u - .0052 * u * u; o.location = (q.x + vx * u, q.y - .008 * u, z) if z > SH + .02 else (0, 0, -20)
    if f > YEL:
        for i, s_ in enumerate((-.1, .15, .30, .0)): 
            if f > YEL + 4: twinkle(i, along(PC, PD, s_, (0, -.06, .06)), f, YEL + 4 + 3 * i, .08)
CAMS = [(F0, 0, CUT2, (-.75, -6.1, 2.25), (-.02, 0, 1.62), 52, (.04, -4.55, 2.05), (-.04, 0, 1.50), 52, -.6, 4.0, V((0, 0, 1.2)), .12),
        (CUT2, 0, CUT3, (-.10, -3.35, 1.78), (-.50, 0, 1.33), 51, (-.42, -3.05, 1.68), (-.55, 0, 1.38), 51, .8, 4.0, V((-.6, -.2, 1.2)), .2),
        (CUT3, 0, DIA + 6, (.75, -4.45, 1.82), (.22, 0, 1.42), 52, (.46, -3.78, 1.72), (.23, 0, 1.46), 52, -.6, 4.0, V((.3, 0, 1.3)), .1),
        (DIA - 14, 22, CUT4 + 6, (.46, -3.78, 1.72), (.23, 0, 1.46), 52, (.42, -3.58, 1.70), (.24, 0, 1.48), 52, -.6, 4.0, V((.4, -.1, 1.4)), .1),
        (CUT4, 0, F1, (-.42, -3.15, 1.72), (-.17, 0, 1.24), 52, (.10, -2.90, 1.60), (.03, 0, 1.28), 52, .6, 4.0, V((0, 0, 1.2)), .2)]
KICKS += [(CLOTH + 7, .35), (DIA, .25), (YEL, .35)]
def anim(f):
    for s in stars: s.scale = (0,) * 3
    for o in drops + pdrops: o.location = (0, 0, -20)
    if f < CUT2: PV["gold"].default_value = PV["yel"].default_value = -9; [setattr(r, "scale", (0,) * 3) for r in ring_]; shot_cloth(f)
    elif f < CUT3: PV["yel"].default_value = -9; shot_gold(f)
    else: shot_show(f)
    crowd(f); wave_flags(f); confetti_pose(f); BAL.location.z = 23.5 + .012 * (f - F0); BAL.location.x = -10.5 + .006 * (f - F0); cams(f, CAMS)
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects))
    run(anim, soft={CLO, CO, *[q[0] for q in FLAGS]})
