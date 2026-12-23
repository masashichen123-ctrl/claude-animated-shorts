# "Why are traffic lights red, yellow and green?" - Detroit, 1920: a busy corner with a two-lamp signal, two cars nose to nose,
# William Potts has an idea, climbs a short ladder, fits the yellow lamp; then a neat line of cars rolls to a gentle stop.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _cyl, _slot

# ================================================================ timing: the only numbers to change when the voice moves
F0, F1 = 880, 1092
FLIP1, STOP1 = 892, 905          # green to red, noses meet ("later" 908)
FLIP2, STOP2, FLIP3 = 916, 922, 925   # green again: both lurch, stop again, red again
CUT2 = 935                       # Potts ("policeman" 937)
IDEA = 951                       # finger up
GRAB = 958                       # takes the yellow lamp out of the crate ("William" 965)
CUT3 = 970                       # on the ladder ("Potts" 977)
STEPS = (977, 984, 990)          # shoes land on the steps
PLACED = 997                     # lamp sits in the gap ("the" 997)
LITF = 1000                      # it lights up ("yellow" 1002)
CUT4 = 1026                      # line of cars ("so drivers" 1028)
YEL4, RED4, STOP4 = 1056, 1066, 1073   # "warning" 1058, "first" 1066
TIP = 1077                       # hand at the cap
S2 = math.sqrt(.5)

def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def kv(f, ks, e=ss): return V(key(f, [(k, *p) for k, p in ks], e))
INKM = T.flat("limb_ink", INK)
def sm(n, c, **k): k = {**dict(shade=(.56, .50, .70), lo=0., hi=1.25), **k}; return soft(n + c[1:], c, **k)

# ================================================================ ground plan: two streets meet at O; street A runs back left, street B back right
O_ = V((0, -2.58, 0)); HW = 1.25; SW = 1.80; KERB = .10
A_, B_ = V((-S2, S2, 0)), V((S2, S2, 0))                        # away from the crossing along street A / street B
def G(a, b, z=0.0): return O_ + A_ * a + B_ * b + V((0, 0, z))
def poly(name, pts, z0, z1, mat, c=W, uv=1.6, cut=False):
    bm = bmesh.new(); t = [bm.verts.new((p.x, p.y, z1)) for p in pts]; n = len(pts); bm.faces.new(t)
    if z0 is not None:
        d = [bm.verts.new((p.x, p.y, z0)) for p in pts]; [bm.faces.new((t[i], d[i], d[(i + 1) % n], t[(i + 1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bm.faces[0].normal.z < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    if cut:                                                                       # small faces, so that the ink sees the pavement as a cover
        for d in (A_, B_):
            for k in range(-14, 15): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=O_ + d * (k * .9 + .37), plane_no=d, dist=1e-5)
    bm.normal_update(); o = T.mesh_obj(name, bm, mat, c, smooth=False); T.uv_box(o, uv); return o
def corner(sa, sb, inset=0.0, r=1.6, far=40.0):
    """outline of one street corner block (sa, sb = +-1), rounded where the kerbs meet"""
    e = HW + inset; r = r - inset; q = [(e + r * (1 - math.sin(t)), e + r * (1 - math.cos(t))) for t in [math.pi / 2 * i / 10 for i in range(10, -1, -1)]]
    return [G(sa * a, sb * b) for a, b in [(e, far), *[(x, y) for x, y in q], (far, e), (far, far)]]
def ground():
    r = T.box("g_road", (120, 120, .1), (0, 30, -.055), T.toon("d_road", "#ffffff", tex=P.asphalt("d_road", "#7d7896", seed=8))); T.uv_box(r, 3.0)
    pv = T.toon("d_pave", "#ffffff", tex=P.tiles("d_pave", "#e8cfa4", "#a98b72", 4, bond=.5)); cb = T.toon("d_curb", "#f3e7d2")
    for i, (sa, sb) in enumerate(((1, 1), (1, -1), (-1, 1))): poly(f"g_c{i}", corner(sa, sb), 0, KERB, cb, cut=True); poly(f"g_p{i}", corner(sa, sb, .13), None, KERB + .004, pv, uv=1.5, cut=True)
    wt = T.toon("d_white", "#fff6e6", ao=False)
    for q, (d, s, e) in enumerate(((A_, B_, 1.62), (B_, A_, 1.62))): c = O_ + d * e; poly(f"g_z{q}", [c + d * u * .07 + s * v * 1.15 for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], None, .004, wt, "noline")      # stop lines
    st = T.toon("d_rail", "#c9cfe0", gloss=.5)
    for s in (-.92, -.38): a, b = G(-30, s), G(40, s); a, b = O_ + B_ * -20 + A_ * -s, O_ + B_ * 45 + A_ * -s; d = A_ * .025; poly(f"g_r{s}", [a - d, b - d, b + d, a + d], None, .006, st, "noline")
def place(fn, loc, ang):
    """build with the street kit, then turn the whole house into its place"""
    old = set(bpy.data.objects); fn(); r = _em("plc"); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - old - {r}:
        if o.parent is None: o.parent = r
    r.location = loc; r.rotation_euler = (0, 0, ang); return r
def row(ws, k0, sgn=1):
    """houses side by side, front at local y = 0"""
    x = 0
    for i, (w, h) in enumerate(ws):
        x0, x1 = (x, x + w) if sgn > 0 else (x - w, x); building(x0, x1, h, 1, k0 + i * 3); x += sgn * w
def houses():
    B0 = HW + SW; ch = .95; off = lambda p, ang: p - Matrix.Rotation(ang, 3, "Z") @ V((0, 1.6, 0))
    place(lambda: row(((4.2, 3.75), (4.4, 9.5), (4.6, 7.4), (4.6, 12.0), (5, 9.0), (5, 13)), 70, -1), off(G(B0 + ch, B0), -math.pi / 4), -math.pi / 4)      # corner block, along street A
    place(lambda: row(((4.2, 3.75), (4.4, 8.4), (4.6, 11.5), (4.6, 8.4), (5, 12.0), (5, 9)), 73, 1), off(G(B0, B0 + ch), math.pi / 4), math.pi / 4)        # corner block, along street B
    place(lambda: row(((4.6, 8.4), (4.4, 11.0), (4.6, 7.4), (4.6, 12.0), (5, 9.0)), 85, 1), off(G(B0, -B0), math.pi * .75), math.pi * .75)
    place(lambda: row(((4.6, 9.4), (4.4, 7.4), (4.6, 11.0), (4.6, 8.0), (5, 12.0)), 92, -1), off(G(-B0, B0), -math.pi * .75), -math.pi * .75)
    # cut-off corner: a big shop door under a striped awning
    w = ch * math.sqrt(2); c = G(B0 + ch / 2, B0 + ch / 2); r = _em("cor"); r.location = c; H = 3.75; br = fac_mat(1); tr = trim_mat("#f1e7d0"); P_ = []
    f_ = T.box("co_w", (w, .9, H), (0, .45, H / 2), br); T.uv_box(f_, 2.4); P_.append(f_); m = MB(); m.box((w + .16, .30, .28), (0, -.06, H)); m.box((w + .04, .16, .14), (0, -.05, H - .24)); m.box((w, .12, .16), (0, -.05, 2.95))
    for s in (-1, 1): m.box((.16, .13, H - .3), (s * (w / 2 - .06), -.05, H / 2 - .1)); m.box((.10, .12, 2.2), (s * .52, -.05, 1.15))
    m.box((1.14, .12, .10), (0, -.05, 2.28)); m.box((1.14, .13, .20), (0, -.05, .16)); P_.append(m.obj("co_t", tr, W, 1.0))
    d = T.box("co_d", (.94, .05, 2.05), (0, -.02, 1.2), T.toon("co_dm", "#ffffff", tex=P.planks("co_dm", "#1f8f7a", "#0e3f38", 4, size=256))); uvplane(d); P_.append(d); g = MB(); [g.box((.32, .03, 1.05), (s * .22, -.055, 1.52)) for s in (-1, 1)]; P_.append(g.obj("co_g", glass_mat("warm", (1, 2), 2), W, "plane"))
    for s in (-1, 1): P_.append(T.ell(f"co_k{s}", (.028,) * 3, (s * .05, -.075, .92), BRASS, c="noline", seg=12, rings=8))
    a = T.box("co_a", (w + .10, .95, .05), (0, -.45, 2.58), M["awn"], rot=(D2(-24), 0, 0)); uvplane(a); P_.append(a)
    v = T.box("co_v", (w + .10, .03, .17), (0, -.90, 2.33), M["awn"]); uvplane(v); P_.append(v)
    for o in P_: o.parent = r
    r.rotation_euler = (0, 0, 0)
def highrise(n, x, y, w, h, col, k):
    """distant tower with set-backs"""
    t = MB(); g = MB(); b = MB(); zz = 0
    for i, (q, hh) in enumerate(((1, .62), (.74, .24), (.48, .14))):
        ww, H_ = w * q, h * hh; b.box((ww, ww, H_), (x, y, zz + H_ / 2)); t.box((ww + .3, ww + .3, .3), (x, y, zz + H_)); nx = max(3, int(ww / .95))
        for j in range(int(H_ / 1.15)):
            for p in range(nx): g.box((.48, .05, .72), (x - ww / 2 + (p + .5) * ww / nx, y - ww / 2 - .02, zz + .8 + j * 1.15))
        zz += H_
    b.obj(n + "b", T.toon("hr" + col[1:], "#ffffff", tex=P.brick("hr" + col[1:], col, "#6a4a4a", seed=k, size=512)), FAR, 3.0); t.obj(n + "t", tc("#f6e3bd"), FAR); g.obj(n + "g", tc(("#4f6ea8", "#ffd98a", "#5f86b8")[k % 3]), FAR)
def dressing():
    for i, (x, y, w, h, c) in enumerate(((-1.5, 15, 4.4, 15, "#d8764e"), (3.2, 17, 5, 18, "#e8b872"), (-7, 20, 5, 20, "#c9584a"), (8.6, 22, 5, 19, "#d8764e"), (-46, 28, 8, 9, "#e8b872"), (-35, 33, 6, 14, "#c9584a"), (-48, 44, 8, 13, "#d8764e"), (21, 30, 7, 24, "#c9584a"), (28, 37, 8, 27, "#e8b872"), (-14, 34, 7, 26, "#d8764e"), (15, 35, 7, 27, "#d8764e"))): highrise(f"hr{i}", x, y, w, h, c, i)
    for i, a in enumerate(((-70, 70, 30, 6), (-95, 72, 26, 5), (-26, 80, 34, 7), (6, 90, 42, 9), (34, 80, 34, 7), (-52, 80, 44, 9), (60, 84, 44, 9))): cloud(f"cl{i}", *a, 300 + i)
    e = HW + .30                                                                                             # poles with streetcar wires over street B, street lamps
    wm = T.flat("d_wire", "#3a3148")
    for s in (-1, 1):
        for q in (0, 1):
            pts = [O_ + B_ * (-14 + 6 * i) + A_ * (s * .30 + .65) + V((0, 0, 3.55 + .10 * q * 0 - .05 * (i % 2))) for i in range(10)]
            if q == 0: [rod(f"wr{s}{i}", a, b, .010, wm, c="noline") for i, (a, b) in enumerate(zip(pts, pts[1:]))]
    for i, bb in enumerate((3.6, 9.6, 15.6)):
        for s in (-1, 1): p = O_ + B_ * bb + A_ * s * e; T.cyl(f"wp{i}{s}", .05, 3.9, (p.x, p.y, 1.95), T.toon("d_pole", "#2f7f6a"), seg=12); T.ell(f"wk{i}{s}", (.08,) * 3, (p.x, p.y, 3.92), BRASS, seg=12, rings=8)
        a, b = [O_ + B_ * bb + A_ * s * e + V((0, 0, 3.62)) for s in (-1, 1)]; rod(f"wx{i}", a, b, .012, wm, c="noline")
    for i, (a, b) in enumerate(((8.6, e), (10.8, e), (13, e), (5.6, -e), (10.5, -e), (16, -e), (e, 5.6), (e, 11.6), (-e, 6.6))):
        p = G(a, b); T.cyl(f"sl{i}b", .085, .30, (p.x, p.y, KERB + .15), M["dark"], seg=12); T.cyl(f"sl{i}p", .038, 2.3, (p.x, p.y, 1.2), M["dark"], seg=10)
        for q, (dx, dz) in enumerate(((-.17, 0), (.17, 0), (0, .16))): T.ell(f"sl{i}{q}", (.10, .10, .11), (p.x + dx, p.y, 2.42 + dz), M["lampg"], seg=14, rings=10)
        rod(f"sl{i}x", (p.x - .17, p.y, 2.30), (p.x + .17, p.y, 2.30), .022, M["dark"])
    hydrant("hyd", *G(HW + .40, 5.4).xy); hydrant("hyd2", *G(5.0, -HW - .35).xy)
    for i, (a, b, c) in enumerate(((HW + SW - .30, 3.55, "#f2a0c0"), (HW + SW - .30, 5.2, "#ffd84a"), (3.55, HW + SW - .30, "#ff8a5a"), (5.2, HW + SW - .30, "#f2a0c0"), (6.6, -HW - SW + .3, "#ffd84a"))): p = G(a, b); planter(f"pl{i}", p.x, p.y, flowers=c, r=.22, h=.42)
    CL = ["#e0343c", "#ffb52e", "#7ac943", "#ff8a2b"]                                                          # fruit stand by the corner shop
    for q, (a, b, ang) in enumerate(((4.4, HW + SW - .28, -math.pi / 4), (HW + SW - .28, 4.4, math.pi / 4))):
        r = grp_root(f"fs{q}", *G(a, b).xy, W, ang)
        for i in range(3):
            o = [T.box(f"fs{q}{i}", (.40, .34, .20), (-.44 + .44 * i, 0, .55), M["bench"], rot=(.35, 0, 0)), T.box(f"fsl{q}{i}", (.36, .30, .44), (-.44 + .44 * i, .05, .24), tc("#2f9a86"))]
            for k in range(6): o.append(T.ell(f"fsf{q}{i}{k}", (.062,) * 3, (-.56 + .44 * i + .12 * (k % 3), -.09 + .14 * (k // 3), .64 + .05 * (k // 3)), tc(CL[(i + q) % 4]), seg=12, rings=8))
            for x in o: x.parent = r
def streetcar():
    """yellow and red trolley on street B, front = -y"""
    r = _em("tram"); y_ = T.toon("d_try", "#ffc62e", gloss=.3); r_ = T.toon("d_trr", "#d8343c", gloss=.3); ps = [box("tr_b", 1.06, 3.4, .62, (0, 0, .62), r_, .05, W), box("tr_u", 1.04, 3.36, .74, (0, 0, 1.28), y_, .06, W), box("tr_r", 1.10, 3.5, .14, (0, 0, 1.72), tc("#f3e6c8"), .06, W), box("tr_r2", .62, 2.9, .16, (0, 0, 1.86), r_, .04, W), box("tr_s", 1.12, 3.46, .07, (0, 0, .93), tc("#f3e6c8"), 0, W), box("tr_k", .86, 2.6, .24, (0, 0, .20), M["dark"], 0, W)]
    for i in range(3): ps.append(box(f"tr_w{i}", .27, .03, .46, (-.33 + .33 * i, -1.69, 1.30), M["glass"], 0, W))
    for s in (-1, 1): ps += [box(f"tr_x{s}{i}", .03, .36, .44, (s * .525, -1.35 + .45 * i, 1.30), M["glass"], 0, W) for i in range(7)]
    ps += [T.cyl("tr_l", .12, .08, (0, -1.74, .72), M["lampg"], seg=20, rot=(math.pi / 2, 0, 0)), T.box("tr_c", (.8, .24, .10), (0, -1.78, .24), M["dark"]), rod("tr_p", (0, .2, 1.94), (0, 1.5, 3.5), .02, M["dark"])]
    for o in ps: o.parent = r
    r.rotation_euler = (0, 0, -math.pi / 4); return r

# ================================================================ cars: chunky open tourers of about 1920, front = -y
TYRE = sm("tyre", "#3a3448", gloss=.2); CREAM = sm("crm", "#ffe9b8"); CHR = sm("chr", "#dfe6f4", shade=(.55, .56, .76), gloss=.8); LEATH = sm("lea", "#a8522f")
def prof(name, pts, w, mat, x=0.0, bev=.03, c=W):
    """side outline (y, z) pulled out to width w"""
    bm = bmesh.new(); a = [bm.verts.new((x - w / 2, y, z)) for y, z in pts]; b = [bm.verts.new((x + w / 2, y, z)) for y, z in pts]; n = len(pts); caps = [bm.faces.new(a), bm.faces.new(b[::-1])]
    for i in range(n): j = (i + 1) % n; bm.faces.new((a[j], a[i], b[i], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bev: bmesh.ops.bevel(bm, geom=list({e for q in caps for e in q.edges}), offset=bev, segments=3, affect="EDGES", profile=.5, clamp_overlap=True)
    return T.mesh_obj(name, bm, mat, c, smooth=False)
def sbox(name, rows, mat, c=W, n=28, p=3.2):
    """bonnet: rounded-box rings (y, half width, z low, z high)"""
    bm = bmesh.new(); R = []
    for y, hw, z0, z1 in rows:
        zc, hh = (z0 + z1) / 2, (z1 - z0) / 2; q = []
        for i in range(n): a = math.tau * (i + .5) / n; cx, sx = math.cos(a), math.sin(a); q.append(bm.verts.new((math.copysign(abs(cx) ** (2 / p), cx) * hw, y, zc + math.copysign(abs(sx) ** (2 / p), sx) * hh)))
        R.append(q)
    for a, b in zip(R, R[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c)
class Car:
    WR = .205
    def __init__(s, n, col, wing="#2f2b45", trim="#ffe9b8"):
        m = sm("car", col, shade=(.60, .52, .74), gloss=.7); wm = sm("wing", wing, gloss=.6); tm = sm("ctr", trim); s.root = _em(n); s.body = _em(n + "_bd"); s.body.parent = s.root; s.body.location = (0, 0, .2); P_ = []
        P_.append(prof(n + "_tub", [(.66, .28), (.72, .46), (.68, .68), (.40, .70), (.18, .60), (-.02, .60), (-.12, .70), (-.18, .66), (-.18, .28)], .70, m, bev=.045))
        P_.append(sbox(n + "_hood", [(-.15, .33, .27, .685), (-.30, .27, .27, .665), (-.58, .225, .27, .64)], m))
        P_.append(sbox(n + "_rad", [(-.57, .245, .24, .665), (-.655, .245, .24, .665)], CHR)); P_.append(sbox(n + "_grl", [(-.652, .195, .29, .60), (-.664, .195, .29, .60)], T.flat("grl", "#3a3550"), "noline"))
        P_ += [T.box(f"{n}_gs{i}", (.012, .008, .29), (-.15 + .05 * i, -.667, .445), CHR, c="noline") for i in range(7)]
        k = T.ell(n + "_cap", (.035, .035, .045), (0, -.61, .70), BRASS, seg=14, rings=8); P_.append(k)
        for q in (0, 1, 2): P_ += [T.box(f"{n}_lv{sx}{q}", (.008, .022, .16), (sx * (.262 - .012 * q), -.30 - .075 * q, .47), INKM, c="noline") for sx in (-1, 1)]
        P_.append(T.box(n + "_pit", (.54, .50, .02), (0, .17, .615), T.flat("pit", "#33263c"), c="noline"))
        st = prof(n + "_seat", [(.37, .55), (.52, .55), (.56, .84), (.50, .90), (.42, .87)], .60, LEATH, bev=.04); P_.append(st)
        P_ += [rod(f"{n}_tp{i}", (-.33, .60 + .05 * i, .74 + .055 * (i % 2)), (.33, .60 + .05 * i, .74 + .055 * (i % 2)), .042, tm) for i in range(3)]                                       # folded top
        P_ += [rod(f"{n}_ws{q}", a, b, .013, BRASS) for q, (a, b) in enumerate((((-.29, -.13, .66), (-.29, -.09, .92)), ((.29, -.13, .66), (.29, -.09, .92)), ((-.29, -.09, .92), (.29, -.09, .92))))]
        for i, y in enumerate((-.44, .46)):
            for sx in (-1, 1):
                pts = [((.245 + .035 * q) * math.cos(t), .20 + (.245 + .035 * q) * math.sin(t)) for q, ts in ((1, range(0, 13)), (0, range(12, -1, -1))) for t in [math.pi * (-.03 + 1.03 * j / 12) for j in ts]]
                P_.append(prof(f"{n}_wg{i}{sx}", [(y + a, z) for a, z in pts], .20, wm, x=sx * .40, bev=.012))
        for sx in (-1, 1):
            P_.append(T.box(f"{n}_rb{sx}", (.17, .46, .035), (sx * .405, .01, .195), wm)); P_.append(T.box(f"{n}_ln{sx}", (.006, .74, .022), (sx * .352, .24, .555), tm, c="noline"))
            h = lathe(f"{n}_hl{sx}", [(0, -.11), (.05, -.10), (.085, -.03), (.098, .015), (.090, .022), (0, .012)], BRASS, W, 24, smooth=True); h.rotation_euler = (math.pi / 2, 0, 0); h.location = (sx * .285, -.66, .60); P_.append(h)
            g = lathe(f"{n}_hg{sx}", [(0, .035), (.05, .030), (.084, .018), (0, .010)], T.flat("hlg", "#fff3c0", 1.0), "noline", 24, smooth=True); g.rotation_euler = (math.pi / 2, 0, 0); g.location = (sx * .285, -.66, .60); P_.append(g)
            P_.append(rod(f"{n}_hs{sx}", (sx * .285, -.62, .53), (sx * .20, -.60, .42), .016, CHR))
        P_.append(rod(n + "_bp", (-.42, -.72, .30), (.42, -.72, .30), .026, CHR)); P_ += [rod(f"{n}_bq{sx}", (sx * .22, -.72, .30), (sx * .22, -.60, .30), .016, CHR) for sx in (-1, 1)]
        sp = torus(n + "_sp", .15, .045, (0, .77, .50), (math.pi / 2, 0, 0), TYRE, seg=28, rs=10); P_.append(sp)
        s.sw = _em(n + "_sw"); s.sw.parent = s.body; s.sw.location = V((0, -.055, .785 - .2)); s.sw.rotation_euler = (-1.0, 0, 0)
        t = torus(n + "_st", .115, .013, (0, 0, 0), (0, 0, 0), T.flat("stw", "#4a2a2a"), c="noline", seg=30, rs=8); t.parent = s.sw; q = rod(n + "_sc", (0, 0, 0), (0, 0, -.16), .014, INKM, c="noline"); q.parent = s.sw
        for a in range(3): q = rod(f"{n}_sk{a}", (0, 0, 0), (.115 * math.cos(a * 2.094 + .5), .115 * math.sin(a * 2.094 + .5), 0), .009, INKM, c="noline"); q.parent = s.sw
        for o in P_: o.parent = s.body; o.location.z -= .2
        s.wh = []
        for i, y in enumerate((-.44, .46)):
            for sx in (-1, 1):
                e = _em(f"{n}_w{i}{sx}"); e.parent = s.root; e.location = (sx * .40, y, s.WR); s.wh.append(e); R = (0, math.pi / 2, 0)
                ps = [torus(f"{n}_ty{i}{sx}", s.WR - .042, .042, (0, 0, 0), R, TYRE, seg=30, rs=10), _cyl(f"{n}_hb{i}{sx}", .038, .11, (0, 0, 0), BRASS, R, W), torus(f"{n}_ri{i}{sx}", s.WR - .082, .012, (0, 0, 0), R, CREAM, c="noline", seg=26, rs=6)]
                ps += [rod(f"{n}_sk{i}{sx}{q}", (0, 0, 0), (0, (s.WR - .075) * math.cos(q * math.tau / 8), (s.WR - .075) * math.sin(q * math.tau / 8)), .012, CREAM, c="noline") for q in range(8)]
                for o in ps: o.parent = e
    def at(s, p, yaw, d=0.0, pitch=0.0, dz=0.0):
        """p = place on the road, d = distance rolled (turns the wheels), pitch > 0 = nose dives"""
        s.p = V(p); s.yaw = yaw; s.root.location = p; s.root.rotation_euler = (0, 0, yaw); s.body.rotation_euler = (pitch, 0, 0); s.body.location = (0, 0, .2 + dz)
        for e in s.wh: e.rotation_euler = (d / s.WR, 0, 0)
        bpy.context.view_layer.update()
    def seat(s, act): q = s.body.matrix_world @ V((0, .26, -.225)); act.at(q.x, q.y, math.degrees(s.yaw), q.z); return act
    def wheelpt(s, a): return s.sw.matrix_world @ V((.115 * math.cos(a), .115 * math.sin(a), .012))
LEGS = ((.06, -.20, .36), (-.06, -.20, .36))

# ================================================================ the signal: a three-lamp housing whose middle is still an empty hole
PX, PY, LZ, LK = 0.0, .95, 1.66, 1.35
SIG = Light("tl", LK); SR = SIG.root; YL = _em("yl")
for nm in ("tl_ryellow", "tl_lyellow", "tl_gyellow", "tl_vyellow"): bpy.data.objects[nm].parent = YL
_c = _cyl("yl_can", .108, .075, (0, -.045, 0), CASE, (math.pi / 2, 0, 0)); _c.parent = YL; _hull(_c, .007, taper=0); YL.scale = (LK,) * 3
HOLE = [_cyl("hole", .116, .01, (0, -.0835, 0), T.flat("hole", "#0f0c18"), (math.pi / 2, 0, 0)), torus("holer", .118, .010, (0, -.087, 0), (math.pi / 2, 0, 0), IRONP, c="noline", seg=36, rs=8)]
for i in range(4): HOLE.append(_cyl(f"holeb{i}", .011, .012, (.105 * (1 if i % 2 else -1) * 1.22, -.087, .105 * (1 if i < 2 else -1)), IRONP, (math.pi / 2, 0, 0)))
for o in HOLE: o.parent = SR
HAL = {}
def halo_mat(col, k):
    m = T.flat("halo" + col[1:], col, 1.15, k); N = m.node_tree.nodes; L = m.node_tree.links; mx = next(n for n in N if n.bl_idname == "ShaderNodeMixShader")
    tc_ = N.new("ShaderNodeTexCoord"); ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(tc_.outputs["Object"], ln.inputs[0]); mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHERSTEP"
    mr.inputs["From Min"].default_value = 1; mr.inputs["From Max"].default_value = 0; mr.inputs["To Max"].default_value = k; L.new(ln.outputs["Value"], mr.inputs["Value"]); L.new(mr.outputs[0], mx.inputs[0]); return m
for c_, z_ in (("red", .285), ("yellow", 0), ("green", -.285)):
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=40, radius=1); o = T.mesh_obj("hal_" + c_, bm, halo_mat(ON[c_], .42), "noline", smooth=False); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, -.26, z_); o.parent = SR; o.visible_shadow = False; HAL[c_] = o
YDAY = T.flat("yday", "#e0a81c")
def lamps(f, on, since=99):
    """light one colour; the lamp and the housing give a small bounce when it changes"""
    SIG.set(on); t = f - since
    if f < LITF: _slot(SIG.lens["yellow"], YDAY)
    p = math.exp(-max(0, t) / 3.2) * math.cos(max(0, t) * 1.1) if t >= 0 else 0
    for c, o in HAL.items(): o.hide_render = c != on; o.scale = ((.27 + .10 * max(0, p)),) * 3
    for c, l in SIG.lens.items(): q = 1 + .10 * max(0, p) if c == on else 1; l.scale = (q, q, q)
    SR.scale = (LK * (1 + .035 * p), LK, LK * (1 + .035 * p)); return p
def post():
    g = T.toon("d_pole", "#2f7f6a"); zb = LZ - .51 * LK; h = zb - KERB
    for n, r, z, hh, m in (("a", .20, .05, .10, g), ("b", .14, .15, .12, g), ("c", .058, h / 2, h, g), ("d", .085, .26, .05, BRASS), ("e", .085, h - .05, .05, BRASS)): T.cyl("po_" + n, r, hh, (PX, PY + .02, KERB + z), m, seg=22)
    T.cyl("po_f", .035, .12, (PX, PY + .03, LZ + .51 * LK + .05), g, seg=14); T.ell("po_g", (.075,) * 3, (PX, PY + .03, LZ + .51 * LK + .16), BRASS, seg=18, rings=12)

# ================================================================ step ladder right of the signal, climbed towards the left; hand rail on the far side
ST = [(1.06, .20), (.86, .40), (.60, .60)]; LY = .84; LW = .17                      # step centres (x, height above the pavement)
def ladder():
    yl = sm("ldy", "#ff9a3a"); wd = WOODP; z0 = KERB; a0, a1 = V((1.20, 0, z0)), V((.72, 0, z0 + .57))
    for s in (-1, 1):
        y = LY + s * LW; a, b = a0 + V((0, y, 0)), a1 + V((0, y, 0)); o = T.box(f"ld_r{s}", (.045, .035, (b - a).length), (a + b) / 2, wd); o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
        rod(f"ld_b{s}", (.48, y, z0 + .57), (.36, y, z0), .020, wd); rod(f"ld_x{s}", (1.00, y, z0 + .22), (.41, y, z0 + .22), .010, IRONP)
    for i, (x, z) in enumerate(ST): T.box(f"ld_s{i}", (.36 if i == 2 else .19, 2 * LW + .09, .035), (x + (.0 if i < 2 else 0), LY, z0 + z - .0175), yl if i == 2 else wd)
    rod("ld_y", (.38, LY - LW, z0 + .10), (.38, LY + LW, z0 + .10), .014, wd)
    q = [RAIL0, RAIL1, RAIL2]; [rod(f"ld_h{i}", a, b, .017, BRASS) for i, (a, b) in enumerate(((V((RAIL0.x, RAIL0.y, z0 + .10)), RAIL0), (RAIL0, RAIL1), (RAIL1, V((RAIL1.x, RAIL1.y, z0 + .57)))))]
    for i, p in enumerate((RAIL0, RAIL1)): T.ell(f"ld_k{i}", (.026,) * 3, p, BRASS, seg=12, rings=8)
RAIL0, RAIL1 = V((1.16, LY + LW + .03, KERB + .72)), V((.74, LY + LW + .03, KERB + 1.20)); RAIL2 = RAIL1

# ================================================================ crate of parts for the idea
CX, CY = -1.08, .84                                                       # top of the barrel-stand
def crate():
    global CZ
    barrel("crb", CX, CY, s_=.62); q = [o for o in bpy.data.objects if o.name.startswith("crb") and o.parent is None]; bpy.context.view_layer.update()
    for o in q: o.location.z += KERB
    bpy.context.view_layer.update(); CZ = max((o.matrix_world @ V(b)).z for o in q for b in o.bound_box); print("crate on", CZ, flush=True)
    r = grp_root("crt", CX, CY, W, .12); r.location.z = CZ; w = MB()
    for s in (-1, 1): w.box((.40, .025, .16), (0, s * .15, .08)); w.box((.025, .30, .16), (s * .19, 0, .08))
    w.box((.38, .30, .02), (0, 0, .01)); o = w.obj("crt_b", M["bench"], W, .6); o.parent = r
    for i, (x, y, c) in enumerate(((.10, .06, "#c9cfe0"), (.11, -.07, "#e07a3c"))): q = T.ell(f"crt_g{i}", (.065,) * 3, (x, y, .12), tc(c), seg=16, rings=10); q.parent = r
    q = rod("crt_h", (.12, .02, .10), (.17, .08, .30), .016, WOODP); q.parent = r

# ================================================================ build
def _all(): return set(bpy.data.objects)
ground(); houses()
for o in bpy.data.objects:
    if o.type == "MESH" and o.parent and o.parent.name.startswith(("plc", "cor")): o.visible_shadow = o.name.startswith(("aw", "co_a", "co_v"))
dressing()
for o in bpy.data.objects:
    if o.name.startswith("hr"): o.visible_shadow = False
    if o.name.startswith("cl") and o.type == "MESH" and o.data.materials: _slot(o, T.flat("d_cloud", "#f6faff"))
post(); ladder(); TRAM = streetcar(); crate(); finish_uv()
CARS = [Car("cara", "#16b3b8"), Car("carb", "#ff7a2e", "#5a2a4a"), Car("carc", "#9a5bd0", "#2f3a6a", "#ffd84a")]
wp_ = potts(); dA = gent("dra", 4, "#e8486a", "#5a3a8a", "#ffc62e", True); dB = gent("drb", 9, "#2fa56a", "#7a4a2c", "#fff0d0", False); dC = gent("drc", 12, "#ffc62e", "#2f6fa0", "#e0343c", True); DR = [dA, dB, dC]
pA = gent("pda", 6, "#2f6fd0", "#4a3a52", "#e0343c", True); pB = gent("pdb", 15, "#e8609a", "#6a4a3a", "#ffc62e", False)
PF = puffs(12); stars = [star(f"ts{i}", c) for i, c in enumerate(("#ffffff", "#fff3a0", "#ffd84a") * 5)]
rays = [(rod(f"ray{i}", (0, 0, 0), (0, 0, 1), .02, T.flat("rayy", "#ffe03a", 1.1), c="noline"), rod(f"rayi{i}", (0, 0, 0), (0, 0, 1), .02, INKM, c="noline")) for i in range(10)]
SK = [T.mesh_obj(f"skid{i}", T.bm_box(.075, 1, .002), T.flat("skid", "#3f3a50"), "noline", smooth=False) for i in range(4)]
def show(on, *os_):
    for r in os_:
        r = r.ch.root if isinstance(r, Act) else r.root if isinstance(r, Car) else r
        for o in [r, *r.children_recursive]: o.hide_render = not on

# ================================================================ acting helpers
def grip(a, f, **t):
    for s in "LR":
        if t.get(s) is not None:
            d = (a.ch.hand_world(s) - t[s]).length
            if d > .012: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def cam_yaw(p): d = cam.matrix_world.translation - V(p); return math.atan2(d.x, -d.y)
def twinkle(i, p, f, f0, k=.07, n=11, drift=(0, 0, 0)):
    u = (f - f0) / n; s = stars[i]
    if 0 <= u < 1: q = k * math.sin(math.pi * min(1, u * .92 + .10)); s.scale = (q,) * 3; s.location = V(p) + V(drift) * eo(u, 2); s.rotation_euler = (0, .9 * u + i, cam_yaw(p))
def burst(c, f, f0, r0, L0, n, a0, a1, dur=16, w=.013, sides=False):
    """short comic rays round a point, facing the camera"""
    u = (f - f0) / dur; yw = cam_yaw(c); R = Matrix.Rotation(yw, 3, "Z")
    for i, o in enumerate(rays):
        if i >= n or not 0 < u < 1: continue
        a = lerp(a0, a1, i / (n - 1)) if not sides else (1 if i % 2 else -1) * (math.pi / 2 + (i // 2 - 1) * .52); k = eo(u * 1.6, 3) * (1 - ss((u - .55) / .45))
        if k < .2: continue
        d = R @ V((math.sin(a), 0, math.cos(a))); bk = R @ V((0, 1, 0)); r = r0 + .05 * eo(u, 2); L_ = L0 * (.72 if i % 2 and not sides else .5 if i % 2 else 1) * k
        for q_, e_ in zip(o, (0, .007)): T.stick(q_, V(c) + d * (r - e_) + bk * e_ * 3, V(c) + d * (r + L_ + e_) + bk * e_ * 3, w * min(1, k * 1.5) + e_); q_.hide_render = False
def lamp_in_housing(): YL.location = SR.location; YL.rotation_euler = SR.rotation_euler; YL.scale = SR.scale
def hole(on):
    for o in HOLE: o.hide_render = not on

# ================================================================ shot 1: nose to nose
YA, YB = math.pi / 4, -math.pi / 4; DA, DB = V((S2, -S2, 0)), V((-S2, -S2, 0)); MEET = V((-.24, -2.02, 0)); GO = (-.19, .50)      # the blue car stops across the nose of the orange one
def gap(f):
    """distance of each bumper from the meeting point"""
    v = .047; f1 = FLIP1 + 3
    if f < f1: g = v * (f1 - f) + v * (STOP1 - f1) / 2
    elif f < STOP1: u = STOP1 - f; g = v * u * u / (STOP1 - f1) / 2
    else: g = 0
    return .115 + g - .085 * ss((f - FLIP2 - 1) / (STOP2 - FLIP2 - 1))
def damp(t, a, w=.75, q=5.0): return a * math.exp(-t / q) * math.cos(t * w) if t >= 0 else 0
CRATE = [o for o in bpy.data.objects if o.name.startswith(("crb", "crt"))]
def shot_chaos(f):
    show(False, wp_, CARS[2], dC, TRAM, pA, pB, YL); show(True, dA, dB, CARS[0], CARS[1]); hole(True)
    on, since = ("green", F0 - 99) if f < FLIP1 else ("red", FLIP1) if f < FLIP2 else ("green", FLIP2) if f < FLIP3 else ("red", FLIP3); lamps(f, on, since)
    br = ss((f - FLIP1 - 3) / 3); pt = .085 * br if f < STOP1 else damp(f - STOP1, .10); lu = -.045 * math.sin(math.pi * max(0, min(1, (f - FLIP2) / 4))); pt2 = damp(f - STOP2, .075) if f >= STOP2 else 0; rage = f > STOP1 + 6
    for i, (c, a, d, yw, sd) in enumerate(((CARS[0], dA, DA, YA, 1), (CARS[1], dB, DB, YB, -1))):
        g = gap(f) + GO[i]; jig = .006 * math.sin(f * 1.3 + i * 2) if f < STOP1 else .008 * math.sin(f * .9 + i) * rage; p = MEET - d * (g + .746); c.at(p, yw, -g, pt + lu + pt2, jig); c.seat(a); c.sw.rotation_euler = (-1.0, 0, .10 * math.sin(f * .5 + i) if f < STOP1 else 0); bpy.context.view_layer.update()
        near, far = ("R", "L") if i == 0 else ("L", "R"); s = 1 if near == "L" else -1                         # hand on the camera side does the shaking
        wl, wr = c.wheelpt(.15), c.wheelpt(math.pi - .15); hold_ = {"L": wl, "R": wr}; k = ss((f - STOP1 - 5 - 2 * i) / 6) * (1 - ss((f - FLIP2) / 3) * (1 - ss((f - STOP2 - 1) / 4)))
        fist = wp(a, (s * (.430 + .012 * math.sin(f * .9)), -.05, .985 + .055 * math.sin(f * 1.05 + i * 1.7))); h = dict(hold_); h[near] = mix(hold_[near], fist, k, .02); thr = max(0, pt) * 2.2 + max(0, pt2) * 2.2
        e = ("happy" if i == 0 else "smile") if f < FLIP1 + 2 else "shock" if f < STOP1 + 6 or STOP2 - 3 <= f < STOP2 + 3 else "angry"
        a.pose(f, e, armL=h["L"], armR=h["R"], legs=LEGS, lean=min(.22, thr) - .05 * k, head_yaw=sd * (.10 + .10 * k) , head_nod=.10 * min(1, thr * 4) - .04 * k, head_tilt=sd * .05 * math.sin(f * .52 + i) * k, bob=.012 * abs(math.sin(f * .52)) * k, look=sd if rage else 0)
        grip(a, f, **{far: hold_[far]})
        for q, sx in enumerate((-1, 1)):                                                                          # rubber marks and smoke
            b0 = MEET - d * (gap(FLIP1 + 3) + GO[i] + .746) - d * .46; w = p - d * .46; o = SK[i * 2 + q]; sd_ = V((math.cos(yw), math.sin(yw), 0)) * sx * .40; L_ = (w - b0).length if f > FLIP1 + 3 else 0
            o.scale = (1, max(.001, L_), 1); o.location = (w + b0) / 2 + sd_ + V((0, 0, .006)); o.rotation_euler = (0, 0, yw); o.hide_render = L_ < .02
        for j in range(3):
            o = PF[i * 3 + j]; u = (f - FLIP1 - 5 - 3 * j) / 15
            if 0 < u < 1: k_ = .15 * min(1, u * 5) * (1 - u) ** .8; o.scale = (k_,) * 3; o.location = p + d * (.34 - .55 * eo(u, 2) - .10 * j) + V((-sd * S2, -S2, 0)) * (.56 + .05 * j) + V((0, 0, .09 + .20 * u)); o.rotation_euler = (0, .3 * math.sin(j * 2) + u * .4, 0)
    for i in range(6): a_ = -1.2 + .48 * i; twinkle(i, MEET - DB * .5 + V((-.04, -.15, .62)), f, STOP1 - 1, .07, 11, (.36 * math.sin(a_), -.05, .30 * math.cos(a_) + .06))

# ================================================================ shot 2: the idea
def held(c, yaw=0.0, tilt=0.0): YL.location = c; YL.rotation_euler = (tilt, 0, yaw); YL.scale = (LK,) * 3; bpy.context.view_layer.update(); return YL.matrix_world
P2 = (-.60, .62)
def shot_idea(f):
    show(False, *CARS, *DR, TRAM); show(True, wp_, YL); hole(True); lamps(f, "red" if f < 942 else "green" if f < 948 else "red", 942 if f < 948 else 948); peds(f)
    t = ss((f - IDEA) / 5); gr = ss((f - IDEA - 3) / (GRAB - IDEA - 3)); up = ss((f - GRAB - 1) / 8); a = wp_; hop = .045 * math.sin(math.pi * min(1, max(0, (f - IDEA) / 8)))
    a.at(*P2, lerp(24, -4, ss((f - IDEA + 2) / 9)), KERB); chin = wp(a, (-.262 + .010 * math.sin(f * .7), -.09, 1.02 + .012 * math.sin(f * .7)))
    c0 = V((CX + .02, CY - .10, CZ + .20)); c1 = V((-1.03, .40, 1.27 + .010 * math.sin(f * .3))); c = mix(c0, c1, up, .02); mw = held(c, lerp(.5, .16, up) , lerp(-.55, 0, up)); g_ = mw @ V((.135, -.055, -.03))
    hr = mix(chin, g_, gr, .06) if f < GRAB else g_; hip = wp(a, (.185, -.05, .74)); fg = wp(a, (.315, -.10, 1.10 + .02 * math.sin(f * .4))); hl = mix(hip, fg, t * (1 - ss((f - GRAB - 1) / 5))) if f < GRAB + 6 else mix(hip, wp(a, (.30, -.14, 1.00)), ss((f - GRAB - 5) / 6))
    e = "confused" if f < IDEA else "shock" if f < IDEA + 6 else "grin" if f < GRAB + 6 else "happy"
    a.pose(f, e, armR=hr, armL=hl, bob=hop + .004 * math.sin(f * .1), look=1 if f < IDEA - 2 else -1 if IDEA + 4 < f < GRAB + 4 else 0, head_yaw=lerp(.42, -.05, t) - .35 * gr * (1 - up) - .12 * up, head_nod=lerp(-.06, -.06, t) + .03 * gr * (1 - up), head_tilt=lerp(.09, -.02, t) + .03 * math.sin(f * .12), lean=.10 * gr * (1 - up))
    grip(a, f, R=hr if f > GRAB - 1 else None)
    burst(head(a) + V((0, .10, .02)), f, IDEA, .40, .19, 5, -1.05, .50, 16, .017)
    for i, (dx, dz) in enumerate(((-.17, .17), (.16, .19), (-.20, -.08), (.05, .24))): twinkle(i, c + V((dx, -.10, dz)), f, GRAB + 3 + 2 * i, .065)

# ================================================================ shot 3: up the ladder, lamp in, light on
def feet3(f):
    """world places of the left (near) and right (far) shoe, and of the hips"""
    z = KERB; a, b = LY - .085, LY + .085; gx, s1, s2, s3 = 1.26, ST[0], ST[1], ST[2]; n = 6.0
    def mv(p, q, f1, n=n):
        u = max(0, min(1, (f - f1 + n) / n)); k = ss(u); w = V(p).lerp(V(q), k); w.z = lerp(p[2], q[2], ss(min(1, u * 1.6))) + .05 * math.sin(math.pi * u); return w
    L = mv((gx, a, z), (s2[0] + .02, a, z + s2[1]), STEPS[0]) if f <= STEPS[1] + 1 else mv((s2[0] + .02, a, z + s2[1]), (s3[0] + .01, a, z + s3[1]), STEPS[2], 5)
    R = (V((s1[0] + .02, b, z + s1[1])) if f < STEPS[1] - n else mv((s1[0] + .02, b, z + s1[1]), (s3[0] + .06, b, z + s3[1]), STEPS[1]))
    h = kv(f, ((CUT3 - 1, (1.14, 0, z + .10)), (STEPS[0] - 1, (1.02, 0, z + .20)), (STEPS[1] - 1, (.82, 0, z + .40)), (STEPS[2] + 1, (.60, 0, z + s3[1])))); return L, R, h
def shot_ladder(f):
    show(False, *CARS, *DR); show(True, wp_, YL, TRAM); peds(f); a = wp_; p_ = O_ + B_ * (9.6 - .022 * (f - CUT3)) + A_ * .65; TRAM.location = p_
    L, R, h = feet3(f); pl = ss((f - STEPS[2] + 3) / (PLACED - STEPS[2] + 3)); done = f >= PLACED; bk = ss((f - LITF - 2) / 8); pr = ss((f - LITF - 9) / 8)
    a.at(h.x - .03 * pl * (1 - bk) + .06 * bk, LY - .04, lerp(lerp(-62, -66, pl), -20, bk), h.z); lg = tuple(a.loc(q) for q in (L, R))
    if not done: lamps(f, "red", CUT3 - 50); hole(True)
    else: lamps(f, "yellow" if f >= LITF else None, LITF); hole(False)
    if f == PLACED: SR.scale = (LK * 1.02,) * 3
    bpy.context.view_layer.update()
    c0 = wp(a, (.09, -.27, .72)) + V((0, 0, .015 * abs(math.sin(f * .45)))); tgt = SR.location.copy(); c = mix(c0, tgt + V((0, -.16, 0)), ss(pl * 1.25)); c = c.lerp(tgt, ss((pl - .62) / .38))
    mw = held(c, lerp(-.35, 0, pl)) if not done else None
    if done: lamp_in_housing(); bpy.context.view_layer.update(); mw = YL.matrix_world
    g_ = mw @ V((lerp(.128, .166, pl), lerp(-.02, -.10, pl), -.02)); hl = g_ if f < LITF + 1 else mix(g_, wp(a, (.31, -.13, 1.04 + .015 * math.sin(f * .45))), bk, .02)
    rk = max(0, min(1, (RAIL0.x - (h.x + .06)) / (RAIL0.x - RAIL1.x))); rail = RAIL0.lerp(RAIL1, rk) + V((0, -.01, .02)); hr = rail
    e = "smile" if f < STEPS[2] else "smug" if not done else "neutral" if f < LITF else "shock" if f < LITF + 6 else "grin" if f < LITF + 15 else "happy"
    a.pose(f, e, armL=hl, armR=hr, legs=lg, lean=.08 + .07 * pl * (1 - bk) - .06 * bk, head_yaw=lerp(.05, -.05, pl) + .06 * bk, head_nod=-.10 - .04 * bk, head_tilt=.04 * math.sin(f * .22) + .05 * bk, bob=.02 * math.sin(math.pi * min(1, max(0, (f - LITF - 3) / 9))) * 0, look=-1 if f < LITF + 8 else 0)
    if f < LITF + 1: grip(a, f, L=hl, R=hr)
    burst(SR.location + V((0, -.36, 0)), f, LITF - 1, .215, .13, 6, 0, 0, 17, .014, True)
    for i, (dx, dz) in enumerate(((-.24, .20), (.24, .26), (-.27, -.16), (.05, -.27))): twinkle(i, SR.location + V((dx, -.34, dz)), f, LITF + 2 + 3 * i, .075, 12)

# ================================================================ shot 4: the neat line
SPC = 1.66; NOSE = G(1.86, .72)
GRP4 = V((-.25, -.32, 0)); PW4 = [-.68, .22]; V4 = [.036]                       # last shot: signal and ladder stand a little closer to the kerb, for a tight group
MOVE4 = [(o, o.location.copy()) for o in bpy.data.objects if o.name.startswith(("po_", "ld_")) and o.parent is None]
CL1 = [o for o in bpy.data.objects if o.name.startswith("cl1_")]                              # only its grey underside would show at the top edge of the last shot
def shot_line(f):
    show(True, *CARS, *DR, wp_, YL); show(False, TRAM); peds(f); hole(False); v = V4[0]; on, since = ("green", 0) if f < YEL4 else ("yellow", YEL4) if f < RED4 else ("red", RED4)
    lamps(f, on, since); lamp_in_housing(); t0 = YEL4 + 2; n = STOP4 - t0
    for i, (c, a) in enumerate(zip(CARS, DR)):
        t1, m = t0 + 1.5 * i, n + 1.0 * i; vv = v * (1 + .0 * i); g = vv * (t1 - f) + vv * m / 2 if f < t1 else vv * (t1 + m - f) ** 2 / m / 2 if f < t1 + m else 0
        sl = max(0, min(1, (f - t1) / 5)) * (1 if f < t1 + m else 0); pt = .022 * sl + damp(f - t1 - m, .022, .5, 6) * (f >= t1 + m); p = NOSE + A_ * (g + .746 + SPC * i); c.at(p, YA, -g, pt, .005 * math.sin(f * 1.1 + i * 2)); c.seat(a)
        wl, wr = c.wheelpt(.15), c.wheelpt(math.pi - .15); see = f >= YEL4 + 1 + 2 * i; ok = f >= RED4 + 5 + 2 * i; wv = ss((f - STOP4 - 1 - 2 * i) / 6)
        hl = mix(wl, wp(a, (.31, -.15, 1.02 + .02 * math.sin(f * .6 + i))), wv, .02)
        a.pose(f, "smile" if not see else "neutral" if f < RED4 else "happy" if not ok else ("grin", "happy", "smile")[i], armL=hl if i != 1 else wl, armR=wr, legs=LEGS, lean=2.0 * pt, head_yaw=(.10 if see else -.12) + .12 * ss((f - YEL4) / 6) - .15 * wv, head_nod=-.05 * ss((f - YEL4) / 6) + .05 * math.sin(max(0, f - RED4) * .5) * (RED4 < f < RED4 + 13), head_tilt=.04 * math.sin(f * .15 + i * 2), look=1 if see and not ok else 0)
        grip(a, f, R=wr)
    a = wp_; a.at(*PW4, 44 - 8 * ss((f - RED4) / 10), KERB); sw = .5 + .5 * math.sin(f * .16)
    pt_ = V((.26 + .02 * sw, .06, 1.12 + .03 * sw)); hip = wp(a, (-.19, -.05, .74)); u = f - TIP; up = ss((u + 8) / 7); peak = wp(a, (-.258, -.115, 1.205)); lift = ss((u - 1) / 5) * (1 - ss((u - 9) / 6)); point = ss((f - YEL4 + 4) / 6) * (1 - ss((f - TIP + 11) / 5))
    nod = .16 * lift; hr = mix(mix(hip, wp(a, (-.27, -.18, 1.02)), point, .02), peak + V((0, -.01, -.035 * lift)), up, .02)
    a.pose(f, "smile" if f < YEL4 else "smug" if f < RED4 else "happy" if f < TIP + 1 else "grin", armR=hr, armL=wp(a, (.19, -.04, .74)), look=-1 if YEL4 < f < TIP - 6 else 0, head_yaw=-.22 * ss((f - CUT4 - 6) / 10) * (1 - up) + .04 * up, head_nod=nod - .10, head_tilt=.03 * math.sin(f * .13) - .05 * up, bob=.004 * math.sin(f * .1))
def peds(f):
    for a, q0, s, i in ((pA, 7.6, -.016, 0), (pB, 9.0, .016, 1)):
        show(True, a); st = .30; d = abs(s) * (f - F0); ph = d / (2 * st)
        for_ = O_ + (A_ if f >= CUT4 or f < CUT3 else B_) * (q0 + 3.2 * (f >= CUT4) + s * (f - (F0 if f < CUT3 else CUT3 if f < CUT4 else CUT4))) + (B_ * (-HW - .50 - .30 * i) if f >= CUT4 else (B_ if f < CUT3 else A_) * (HW + .42 + .28 * i)); aa = (f >= CUT4 or f < CUT3)
        yw = (45 if s < 0 else -135) if aa else (-45 if s < 0 else 135); a.at(for_.x, for_.y, yw, KERB); sg = .10 * math.sin(ph * math.tau)
        a.pose(f, "smile", legs=[tuple(q) for q in walk_feet(ph, st, .07)], armL=(.18, sg, .60), armR=(-.18, -sg, .60), bob=.014 * abs(math.sin(ph * math.tau)))

# ================================================================ cameras
CAMS = [(F0, 0, CUT2, (.45, -8.10, 1.92), (0, -1.2, 1.22), 39, (.10, -7.72, 1.84), (0, -1.2, 1.14), 39, -.6, 3.2, V((0, -1.5, 1.1)), .2),
        (CUT2, 0, CUT3, (-.20, -4.25, 1.50), (-.47, .7, 1.22), 38, (-.46, -3.75, 1.46), (-.51, .7, 1.22), 38, .6, 3.0, V((-.5, .62, 1.1)), .15),
        (CUT3, 0, CUT4, (-.95, -3.85, 1.50), (.52, .85, 1.32), 38, (-.72, -3.25, 1.50), (.40, .85, 1.46), 38, -.6, 3.0, V((.4, .75, 1.4)), .15),
        (CUT4, 0, F1, (4.50, -3.82, 1.80), (-.45, .01, 1.20), 33, (4.38, -3.66, 1.74), (-.42, .015, 1.20), 32.5, .5, 3.4, V((-.3, .1, 1.1)), .2)]
KICKS += [(STOP1, .35), (STOP2, .16), (IDEA + 1, .16), (PLACED, .20), (LITF, .16)]
def anim(f):
    cams(f, CAMS); SR.location = V((PX, PY - .02, LZ)) + (GRP4 if f >= CUT4 else V((0, 0, 0))); SR.rotation_euler = (0, 0, D2(42) if f >= CUT4 else D2(-6) if f >= CUT3 else 0)
    show(f < CUT4, *CRATE, *CL1)
    for o, l in MOVE4: o.location = l + (GRP4 if f >= CUT4 else V((0, 0, 0)))
    for s in stars + PF: s.scale = (0,) * 3
    for o in rays: o[0].hide_render = o[1].hide_render = True
    for o in SK: o.hide_render = True
    (shot_chaos if f < CUT2 else shot_idea if f < CUT3 else shot_ladder if f < CUT4 else shot_line)(f)
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects))
    run(anim)
