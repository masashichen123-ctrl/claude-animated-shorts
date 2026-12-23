# "Why are manhole covers round?" - works yard, frames 492-685: the round lid is the same width every way, so it cannot fall in.
import os; os.environ["BLIGHT"] = "golden"
from common import *; from common import _em

# ================================================================ set (camera looks toward +y)
HR = 0.56; TOP = 0.542; HIN, HOUT = 0.255, 0.345; TB = 0.375       # ring top, wood top, ring radii, half width of the test frame
def lathe(name, prof, mat, c=W, seg=24, loc=(0, 0, 0), rot=(0, 0, 0), closed=False):
    """surface of revolution about z from (radius, z) points; closed = ring-shaped profile"""
    bm = bmesh.new(); m = len(prof)
    rows = [[bm.verts.new((r * math.cos(math.tau * i / seg), r * math.sin(math.tau * i / seg), z)) for r, z in prof] for i in range(seg)]
    for i in range(seg):
        a, b = rows[i], rows[(i + 1) % seg]
        for q in range(m if closed else m - 1): bm.faces.new((a[q], b[q], b[(q + 1) % m], a[(q + 1) % m]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = T.mesh_obj(name, bm, mat, c, smooth=False); o.location = loc; o.rotation_euler = rot; return o

def test_frame():
    """square wooden bench with a round hole through its top and an iron ring around the hole"""
    top = T.toon("tfw", "#ffffff", tex=P.planks("tfw", "#d9a05a", "#6b3f20", 5, vertical=False, size=512)); n = 64; bm = bmesh.new(); rows = []
    for i in range(n):
        a = math.tau * (i + 0.5) / n; c_, s_ = math.cos(a), math.sin(a); k = TB / max(abs(c_), abs(s_)); ri = HIN + 0.006
        rows.append([bm.verts.new(p) for p in ((ri * c_, ri * s_, TOP - 0.07), (ri * c_, ri * s_, TOP), (k * c_, k * s_, TOP), (k * c_, k * s_, TOP - 0.07))])
    for i in range(n):
        a, b = rows[i], rows[(i + 1) % n]
        for q in range(4): bm.faces.new((a[q], b[q], b[(q + 1) % 4], a[(q + 1) % 4]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("tf_top", bm, top, W, smooth=False); T.uv_box(o, 0.8)
    lathe("tf_ring", ((HIN, TOP - 0.05), (HIN, HR), (HOUT, HR), (HOUT, TOP + 0.001), (HIN + 0.004, TOP + 0.001)), T.toon("ringm", "#4a5064", shadow=(0.55, 0.55, 0.8), gloss=0.35), seg=64, closed=True)
    f_ = MB(); q = TB - 0.045
    for x in (-q, q):
        for y in (-q, q): f_.box((0.075, 0.075, TOP - 0.07), (x, y, (TOP - 0.07) / 2))
    for s in (-1, 1):
        f_.box((2 * q - 0.075, 0.035, 0.07), (0, s * q, 0.40)); f_.box((0.035, 2 * q - 0.075, 0.07), (s * q, 0, 0.40))
        f_.box((2 * q - 0.075, 0.035, 0.06), (0, s * q, 0.13)); f_.box((0.035, 2 * q - 0.075, 0.06), (s * q, 0, 0.13))
    f_.obj("tf_legs", OAK, W, 0.8)

def cone(name, x, y, c=W, k=1.0, lying=False):
    e = grp_root(name, x, y, c, 0.4); o1, o2 = tc("#f26a21"), tc("#fbf6ee")
    ps = [T.box(name + "b", (0.30 * k, 0.30 * k, 0.03 * k), (0, 0, 0.015 * k), o1, c=c)]
    for i, (z0, z1, m) in enumerate(((0.03, 0.15, o1), (0.15, 0.25, o2), (0.25, 0.33, o1), (0.33, 0.41, o2), (0.41, 0.50, o1))):
        r = lambda z: (0.115 - 0.17 * (z - 0.03)) * k
        ps.append(T.cyl(f"{name}{i}", r(z0), (z1 - z0) * k, (0, 0, (z0 + z1) / 2 * k), m, c=c, seg=20, r2=r(z1)))
    for p in ps: p.parent = e
    if lying: e.rotation_euler = (D2(103), 0, 0.9); e.location.z = 0.125 * k
def drum(name, x, y, col, c=W, h=0.85):
    r = 0.27; prof = [(0, 0), (r, 0)]
    for z in (0.30, 0.62): prof += [(r, z * h - 0.02), (r + 0.018, z * h), (r, z * h + 0.02)]
    lathe(name, prof + [(r, h), (r - 0.02, h), (r - 0.02, h - 0.03), (0, h - 0.03)], T.toon("dr" + col[1:], col, gloss=0.3), c, 24, (x, y, 0))
def pipes(name, x, y, rows, r=0.27, L=2.4, c=W, col="#b9b3a8"):
    """pyramid of concrete pipes, open ends toward the camera"""
    m = T.toon("pipe" + col[1:], "#ffffff", tex=P.plaster("pipe" + col[1:], col, seed=8, patches=0, cracks=3)); h = r * math.sqrt(3)
    for j in range(rows):
        for i in range(rows - j):
            o = lathe(f"{name}{j}{i}", ((r * 0.74, -L / 2), (r * 0.985, -L / 2), (r * 0.985, L / 2), (r * 0.74, L / 2)), m, c, 28, (x + (2 * i + j) * r, y + 0.05 * ((i * 7 + j * 3) % 3), r + j * h), (D2(90), 0, 0), closed=True); T.uv_box(o, 1.0)
    ch = MB()
    for s, xx in ((1, x - r * 1.05), (-1, x + (2 * rows - 1) * r + 0.02)): ch.tri([(xx - 0.09, 0), (xx + 0.09, 0), (xx + 0.09 * s, 0.17)], y - L / 2 + 0.1, y - L / 2 + 0.3); ch.tri([(xx - 0.09, 0), (xx + 0.09, 0), (xx + 0.09 * s, 0.17)], y + L / 2 - 0.4, y + L / 2 - 0.2)
    ch.obj(name + "_ch", OAK, c, 0.5)
def lid_rack(x, y, yaw):
    """A-frame of timber with spare round lids leaning on it, one stack lying beside it"""
    root = grp_root("rack", x, y, W, yaw); f_ = MB()
    f_.box((1.75, 0.09, 0.09), (0, 0.24, 0.62)); f_.box((1.75, 0.09, 0.07), (0, -0.22, 0.05))
    for sx in (-0.83, 0, 0.83): f_.box((0.08, 0.09, 0.66), (sx, 0.24, 0.33)); f_.box((0.08, 0.60, 0.07), (sx, 0.01, 0.035))
    o = f_.obj("rack_f", OAK, W, 0.6); o.parent = root
    for i, xx in enumerate((-0.45, 0.42)):
        l = lid(f"rl{i}", s=0.60, th=0.06); l.parent = root; l.rotation_euler = (D2(72), 0, 0.0); l.location = (xx, 0.055, 0.355); l.rotation_euler = (Matrix.Rotation(D2(72), 3, "X") @ Matrix.Rotation(0.4 + i, 3, "Z")).to_euler()

DARKW = T.flat("yd_dark", "#33253a", 1.0)
def depot():
    """brick depot with two big doors, a row of windows and a stepped gable"""
    y = 6.2; x0, x1, h = -5.2, 2.3, 3.7
    facade(x0, x1, h, M["brick"], y=y, c=W, depth=5.0, scale_uv=2.0)
    tr, fr, gl, dk = MB(), MB(), MB(), MB()
    tr.box((x1 - x0 + 0.3, 0.5, 0.2), ((x0 + x1) / 2, y - 0.1, h + 0.1)); tr.box((x1 - x0 + 0.02, 0.12, 0.35), ((x0 + x1) / 2, y - 0.05, 0.175))
    for xx in (x0 + 0.15, -2.35, x1 - 0.15): tr.box((0.30, 0.16, h), (xx, y - 0.08, h / 2))
    g = MB(); gx = -1.45                                                            # raised centre gable
    for w_, z in ((3.4, 0.45), (2.5, 0.95), (1.5, 1.45)): g.box((w_, 0.5, 0.5), (gx, y + 0.2, h + z - 0.03)); tr.box((w_ + 0.12, 0.6, 0.08), (gx, y + 0.2, h + z + 0.25))
    g.obj("dep_g", M["brick"], W, 2.0)
    T.cyl("dep_clk", 0.36, 0.08, (gx, y - 0.09, h + 0.72), M["trim"], seg=28, rot=(D2(90), 0, 0)); T.cyl("dep_clk2", 0.29, 0.10, (gx, y - 0.09, h + 0.72), M["dark"], seg=28, rot=(D2(90), 0, 0))
    # open door with a warm inside, closed green door
    dk.box((1.7, 0.04, 2.3), (1.05 - 0.15, y - 0.02, 1.15)); dk.obj("dep_dk", T.flat("yd_in", "#5a3440", 1.0), W)
    sh = MB(); it = MB()                                                            # shelves with stock seen inside the dark doorway
    for z in (0.55, 1.15, 1.75): sh.box((1.5, 0.02, 0.05), (0.9, y - 0.05, z))
    for i in range(12): it.box((0.20 + 0.04 * (i % 3), 0.02, 0.20 + 0.07 * (i * 5 % 4)), (0.36 + 0.36 * (i % 4), y - 0.05, 0.575 + 0.6 * (i // 4) + 0.10 + 0.035 * (i * 5 % 4)))
    sh.obj("dep_sh", T.flat("yd_sh", "#a8683a", 1.0), W); it.obj("dep_it", T.flat("yd_it", "#e0913f", 1.0), W)
    for cx in (0.90, -1.0):
        tr.box((2.0, 0.18, 0.18), (cx, y - 0.09, 2.42))
        for s in (-0.93, 0.93): tr.box((0.15, 0.18, 2.35), (cx + s, y - 0.09, 1.17))
    gm = T.toon("yd_door", "#ffffff", tex=P.planks("yd_door", "#3f8068", "#173a30", 6, size=512))
    d = T.box("dep_d", (1.72, 0.07, 2.32), (-1.0, y - 0.05, 1.16), gm); uvplane(d)
    for s in (-1, 1): z_ = MB(); z_.beam((-1.0 - 0.82 * s, 0.12), (-1.0 + 0.82 * s, 2.2), 0.10, 0.04, y - 0.10); z_.obj(f"dep_z{s}", M["trim"], W)
    for xx in (-4.35, -3.2): window3d(fr, gl, xx, y, 1.55, 0.8, 1.15, 1, hood=True)
    for xx in (-4.35, -3.2, -1.0, 0.9): window3d(fr, gl, xx, y, 3.03, 0.85, 0.5, 1, hood=False)
    tr.obj("dep_tr", trim_mat("#efe4cc"), W, 1.0); fr.obj("dep_fr", M["trim"], W, 1.0); gl.obj("dep_gl", glass_mat("warm", (3, 2), 2), W, "plane")
    for i, xx in enumerate((-2.1, 1.98)):
        rod(f"dl{i}", (xx, y - 0.1, 2.95), (xx, y - 0.5, 3.05), 0.022, M["dark"]); T.cyl(f"dls{i}", 0.17, 0.12, (xx, y - 0.5, 2.98), tc("#2f8f6a"), seg=18, r2=0.05); T.ell(f"dlg{i}", (0.07, 0.07, 0.07), (xx, y - 0.5, 2.91), M["lampg"], seg=14, rings=8)
    T.box("dep_ch", (0.6, 0.6, 2.2), (-4.2, y + 1.6, h + 1.1), M["brick2"])
def truck(x, y, yaw):
    r = grp_root("truck", x, y, W, yaw); red = T.toon("trk", "#e8b02e", gloss=0.35); cr = tc("#f3ecdf")
    ps = [T.box("tk_ch", (3.1, 0.8, 0.14), (0, 0, 0.46), M["dark"]), T.box("tk_cab", (0.95, 1.30, 0.62), (0.98, 0, 0.84), red), T.box("tk_cab2", (0.80, 1.20, 0.55), (0.92, 0, 1.42), red),
          T.box("tk_roof", (0.88, 1.28, 0.07), (0.92, 0, 1.72), cr), T.box("tk_hood", (0.42, 1.10, 0.48), (1.62, 0, 0.76), red), T.box("tk_ws", (0.03, 1.02, 0.38), (1.33, 0, 1.44), M["glass"]),
          T.box("tk_sw", (0.52, 1.23, 0.36), (0.92, 0, 1.45), M["glass"]), T.box("tk_bmp", (0.12, 1.32, 0.15), (1.88, 0, 0.44), M["metal"]),
          T.box("tk_grl", (0.03, 0.55, 0.30), (1.84, 0, 0.76), M["metal"]), T.box("tk_bed", (2.0, 1.34, 0.10), (-0.55, 0, 0.60), OAK),
          T.box("tk_hd", (0.08, 1.34, 0.55), (0.42, 0, 0.92), OAK), T.box("tk_tl", (0.07, 1.34, 0.34), (-1.54, 0, 0.82), OAK)]
    for s in (-1, 1):
        ps += [T.box(f"tk_sd{s}", (1.9, 0.06, 0.34), (-0.56, s * 0.65, 0.82), OAK), T.ell(f"tk_hl{s}", (0.05, 0.10, 0.10), (1.84, s * 0.42, 0.78), tc("#e58a2c"), seg=16, rings=10)]
        for wx in (1.25, -0.95): ps += [T.cyl(f"tk_w{s}{wx}", 0.33, 0.22, (wx, s * 0.60, 0.33), M["dark"], seg=28, rot=(D2(90), 0, 0)), T.cyl(f"tk_h{s}{wx}", 0.16, 0.25, (wx, s * 0.60, 0.33), cr, seg=20, rot=(D2(90), 0, 0))]
    for i in range(3): ps.append(lathe(f"tk_p{i}", ((0.09, -0.95), (0.125, -0.95), (0.125, 0.95), (0.09, 0.95)), tc("#3f8fb0"), W, 20, (-0.55, -0.32 + 0.30 * i, 0.78), (0, D2(90), 0), closed=True))
    for p in ps: p.parent = r
def barrow(x, y, yaw):
    r = grp_root("bw", x, y, W, yaw); bm = T.bm_box(0.72, 0.50, 0.24)
    for v in bm.verts:
        if v.co.z < 0: v.co.x *= 0.62; v.co.y *= 0.70
    bm.normal_update(); ps = [T.mesh_obj("bw_t", bm, tc("#3f8f5a"), W, smooth=False)]; ps[0].location = (0, 0, 0.44)
    sd = blob("bw_s", (0.30, 0.20, 0.13), (0, 0, 0.55), T.toon("sandm", "#ffffff", tex=P.plaster("sandt", "#e6bd72", seed=12, patches=0, cracks=0)), W, 3, seg=14, rings=8); ps.append(sd)
    ps += [T.cyl("bw_w", 0.17, 0.08, (0.48, 0, 0.17), M["dark"], seg=24, rot=(D2(90), 0, 0)), T.cyl("bw_h", 0.06, 0.10, (0.48, 0, 0.17), M["red"], seg=14, rot=(D2(90), 0, 0))]
    for s in (-1, 1): ps += [rod(f"bw_a{s}", (0.48, s * 0.07, 0.17), (-0.72, s * 0.24, 0.50), 0.02, M["bench"]), rod(f"bw_l{s}", (-0.22, s * 0.17, 0.33), (-0.26, s * 0.20, 0.0), 0.018, M["dark"])]
    for p in ps: p.parent = r
def yard():
    g = T.box("ground", (60, 40, 0.1), (0, 6, -0.05), T.toon("yd_g", "#ffffff", tex=P.tiles("yd_g", "#cda982", "#8d6a55", 5, bond=0.5, seed=23, cracks=0.22, stains=14)), c="noline"); T.uv_box(g, 3.2)
    T.box("grass", (160, 90, 0.1), (0, 70, -0.08), tc("#9db552"), c=FAR)
    test_frame(); depot(); truck(-3.45, 4.15, D2(-20)); pipes("pp", 1.75, 3.5, 3); lid_rack(-1.75, 1.75, D2(14))
    for i, (x, y, col) in enumerate(((2.95, 5.2, "#2f7fb5"), (3.55, 5.0, "#e2574a"), (3.25, 4.5, "#2f7fb5"), (-0.15, 5.4, "#e2574a"))): drum(f"dr{i}", x, y, col)
    cone("cn0", -0.98, 1.15); cone("cn1", 1.18, 1.35); cone("cn2", 1.62, 1.05, k=0.92); cone("cn3", -2.35, 0.55); cone("cn4", 0.55, 4.2)
    barrow(0.42, 3.05, D2(200))
    cr = MB()                                                                       # crates and a pallet with lids beside the barrow
    for x, y, z, s in ((-0.75, 4.55, 0.25, 0.5), (-1.32, 4.65, 0.25, 0.5), (-1.02, 4.6, 0.71, 0.42)): cr.box((s, s, s), (x, y, z))
    cr.obj("crates", T.toon("crate", "#ffffff", tex=P.planks("crate", "#c98a4a", "#5e3719", 4, vertical=False, size=256)), W, "plane")
    pl = MB()
    for q in (-0.3, 0, 0.3): pl.box((0.08, 0.72, 0.08), (1.42 + q, 2.02, 0.04))
    for q in range(5): pl.box((0.74, 0.11, 0.025), (1.42, 1.72 + 0.15 * q, 0.0925))
    pl.obj("pallet", OAK, W, 0.5)
    for i in range(3): l = lid(f"st{i}", s=0.56, th=0.06); l.location = (1.42 + 0.015 * (i % 2), 2.02 - 0.01 * i, 0.105 + 0.03 + i * 0.076); l.rotation_euler = (0, 0, i * 0.5)
    # plank fence, trees, roofs of the town, hills, clouds
    fm = T.toon("yd_f", "#ffffff", tex=P.planks("yd_f", "#b98a5e", "#5e3c26", 6, size=512)); fe = MB(); fr = MB()
    for i in range(40):
        x = 2.55 + 0.21 * i; h = 1.75 + 0.05 * ((i * 7) % 3); fe.box((0.19, 0.05, h), (x, 7.0, h / 2))
        if i % 9 == 0: fr.box((0.13, 0.13, 2.0), (x, 7.1, 1.0))
    fr.box((8.6, 0.06, 0.10), (6.7, 6.95, 0.5)); fr.box((8.6, 0.06, 0.10), (6.7, 6.95, 1.45)); fe.obj("fence", fm, W, 1.0); fr.obj("fencer", OAK, W, 1.0)
    fe = MB()
    for i in range(30): fe.box((0.19, 0.05, 1.8), (-5.4 - 0.21 * i, 7.0, 0.9))
    fe.obj("fence2", fm, FAR, 1.0)
    for i, (x, y, h, r) in enumerate(((3.6, 9.2, 2.6, 1.15), (6.2, 9.6, 3.0, 1.3), (9.6, 9.8, 2.6, 1.3), (-6.6, 9.2, 3.0, 1.4), (-9.5, 9.0, 2.8, 1.3))): tree(f"yt{i}", x, y, h, c=FAR, r=r, seed=i + 5, low=i > 2)
    x = -26
    for i in range(13):                                                             # town houses with pitched roofs
        w_ = 3.6 + (i * 5 % 4) * 0.5; h = 4.2 + (i * 3 % 5) * 0.8; y = 17 + (i % 3); b = MB(); b.box((w_, 5, h), (x + w_ / 2, y, h / 2)); b.obj(f"tw{i}", fac_mat(i), FAR, 2.4)
        rf = MB(); rf.tri([(x - 0.2, h), (x + w_ + 0.2, h), (x + w_ / 2, h + 1.8)], y - 2.7, y + 2.7); rf.obj(f"tr{i}", SHING[i % 3], FAR, 2.0)
        fr, gl = MB(), MB()
        for a in (0.28, 0.72):
            for z in (h - 1.1, h - 2.9): window3d(fr, gl, x + w_ * a, y - 2.5, z, 0.7, 1.0, 1, hood=False)
        fr.obj(f"twf{i}", M["trim"], FAR); gl.obj(f"twg{i}", glass_mat("warm", (2, 2), i), FAR, "plane"); x += w_ + 0.5
    T.cyl("wt_t", 1.3, 1.9, (7.5, 24, 9.6), tc("#c9765a"), c=FAR); T.cyl("wt_r", 1.45, 1.0, (7.5, 24, 11.0), tc("#7a4a44"), c=FAR, r2=0.05)     # water tower
    for a in range(4): rod(f"wt_l{a}", (7.5 + 1.0 * math.cos(a * 1.571 + 0.7), 24 + 1.0 * math.sin(a * 1.571 + 0.7), 8.8), (7.5 + 1.5 * math.cos(a * 1.571 + 0.7), 24 + 1.5 * math.sin(a * 1.571 + 0.7), 0), 0.09, M["dark"], c=FAR)
    for i, (hx, hy, rx, rz, col) in enumerate(((-40, 120, 60, 20, "#a9a06a"), (40, 140, 80, 26, "#b08fa0"), (5, 110, 40, 13, "#c0a45e"))): T.ell(f"hill{i}", (rx, rx * 0.7, rz), (hx, hy, -2), tc(col, (0.75, 0.75, 0.88)), c=FAR)
    for i, a in enumerate(((-16, 100, 36, 6), (18, 120, 52, 8), (-34, 130, 58, 9), (38, 100, 34, 5), (4, 140, 76, 9))): cloud(f"cl{i}", *a, 200 + i)
def foreground():
    tb = grp_root("tbx", 0.70, -0.95, W, 0.5); red = T.toon("tbxm", "#d83a34", gloss=0.35)
    for p in (T.box("tb_b", (0.42, 0.20, 0.17), (0, 0, 0.085), red), T.box("tb_l", (0.44, 0.22, 0.04), (0, 0, 0.19), red), T.box("tb_c", (0.05, 0.012, 0.06), (0, -0.108, 0.16), M["metal"]),
              rod("tb_h", (-0.10, 0, 0.27), (0.10, 0, 0.27), 0.014, M["dark"]), rod("tb_h1", (-0.10, 0, 0.21), (-0.10, 0, 0.27), 0.012, M["dark"]), rod("tb_h2", (0.10, 0, 0.21), (0.10, 0, 0.27), 0.012, M["dark"])): p.parent = tb
    for i in range(3): torus(f"rope{i}", 0.17 - 0.012 * i, 0.026, (-0.74, -0.92, 0.026 + 0.045 * i), (0, 0, 0), tc("#e0a94e"), seg=28, rs=8)
T.sky(top="#3f8fe6", mid="#8cc6f2", horizon="#ffdc94", ground="#a58a7c")            # warm evening sky, higher sun so that everything throws a crisp shadow
sun.rotation_euler = V((0.66, 0.50, -0.62)).to_track_quat("-Z", "Y").to_euler()
yard(); foreground(); finish_uv()

# ================================================================ cast and moving props
R = 0.31; TH = 0.075; hero = worker(); help_ = helper(); LID = lid("lid"); pf = puffs(9); stars = [star(f"ys{i}") for i in range(4)]
dot = T.cyl("lid_dot", 0.034, 0.012, (0.205, 0.0, TH / 2 + 0.017), tc("#e8342f"), seg=20); dot.parent = LID      # paint dab: shows how far it has turned
GZ = TH / 2 + 0.062                                                                 # gauge bar above the lid centre
def gauge():
    """stiff yellow measuring strip with two red end stops that just touch the lid's rim"""
    r = _em("gauge"); b = MB(); b.box((2 * R + 0.052, 0.085, 0.018), (0, 0, 0)); o = b.obj("gg_b", tc("#ffd23a"), W); o.parent = r
    t = MB()
    for i in range(-6, 7): t.box((0.010, 0.085 if i % 3 == 0 else 0.045, 0.004), (i * 0.0485, 0 if i % 3 == 0 else -0.020, 0.0105))
    o = t.obj("gg_t", M["dark"], "noline"); o.parent = r
    j = MB()
    for s in (-1, 1): j.box((0.026, 0.11, 0.112), (s * (R + 0.0135), 0, -0.038))
    o = j.obj("gg_j", tc("#e2332f"), W); o.parent = r; return r
GG = gauge()

def _samples():
    p = []
    for i in range(240):
        c_, s_ = math.cos(math.tau * i / 240), math.sin(math.tau * i / 240)
        for z in np.linspace(-TH / 2, 0.052, 6): p.append((R * c_, R * s_, z))
        for r in np.linspace(0.12, R, 16): p += [(r * c_, r * s_, -TH / 2), (r * c_, r * s_, 0.052)]
    return np.array(p)
SMP = _samples()
def rest_z(M3, x, y):
    """lowest centre height at which the turned lid touches ring or wood but goes into neither"""
    q = SMP @ np.array(M3).T; X, Y = q[:, 0] + x, q[:, 1] + y; rho = np.hypot(X, Y); a = (rho >= HIN - 0.003) & (rho <= HOUT + 0.002); b = (rho > HOUT) & (np.abs(X) < TB + 0.01) & (np.abs(Y) < TB + 0.01)
    return max(float((HR - q[a, 2]).max()) if a.any() else 0.0, float((TOP - q[b, 2]).max()) if b.any() else 0.0) + 0.0015
def lid_m(phi, psi, spin): return Matrix.Rotation(D2(psi), 3, "Z") @ Matrix.Rotation(D2(phi), 3, "X") @ Matrix.Rotation(spin, 3, "Z")
class Lid: pass
L_ = Lid()
def put_lid(phi, psi=0.0, spin=0.0, x=0.0, y=0.0, lift=0.0, jolt=0.0):
    A = lid_m(phi, psi, 0); L_.A = A; L_.c = V((x, y, rest_z(A, x, y) + max(0, lift))); L_.B = lid_m(phi, psi, spin); LID.location = L_.c; LID.rotation_mode = "XYZ"; LID.rotation_euler = L_.B.to_euler()
def rim(a, out=0.024, z=0.0): a = D2(a); return L_.c + L_.A @ V(((R + out) * math.cos(a), (R + out) * math.sin(a), z))
def key(f, ks, e=ss):
    """piecewise eased keys: ((frame, value...), ...)"""
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def grip(act, name, f, **t):
    """report hands that cannot reach what they should hold"""
    for s in "LR":
        w = t.get(s)
        if w is not None:
            d = (act.ch.hand_world(s) - w).length
            if d > 0.012: print(f"REACH {f} {name}{s} {d:.3f}", flush=True)
def rest(act, s): return V((act.x, act.y, act.z)) + Matrix.Rotation(act.yaw, 3, "Z") @ REST[s]
def pop(i, p, f, f0, k=0.06):
    u = (f - f0) / 11; s = stars[i]
    s.scale = (0,) * 3 if not 0 < u < 1 else (k * math.sin(math.pi * min(1, u * 1.15 + 0.12)),) * 3
    s.location = V(p) + V((0, -0.03, 0.05 * u)); s.rotation_euler = (D2(-20), 0.5 * u, 0)

# ================================================================ story
W0 = 0.066                                                                          # spin speed of the lid, rad per frame
def spin_at(f):
    if f < 536: return 0.0
    if f < 541: return W0 * (f - 536) ** 2 / 10
    if f < 597: return W0 * 2.5 + W0 * (f - 541)
    u = min(1, (f - 597) / 10); return W0 * 2.5 + W0 * 56 + W0 * 10 * (u - u * u / 2)
CLUNK = (608, 622, 636)
KICKS += [(531, 0.25), (608, 0.55), (622, 0.55), (636, 0.6), (645, 0.4), (660, 1.0), (675, 0.7)]
def studs_ink(on, o=None):
    """seen flat-on, the ink around the studs melts into black hatching: leave it out there"""
    o = o or bpy.data.objects["lid_studs"]; a, b = ("world", "noline") if on else ("noline", "world")
    if o.name not in T.coll(a).objects: T.coll(a).objects.link(o)
    if o.name in T.coll(b).objects: T.coll(b).objects.unlink(o)
for i in range(3): studs_ink(False, bpy.data.objects[f"st{i}_studs"])
def shot_measure(f):
    hero.at(0.535, -0.10, -62); help_.at(-0.55, -0.06, 62)
    # the lid stands on the frame facing us, then is laid down flat
    phi, y, lift = key(f, ((492, 90, -0.262, 0.07), (498, 90, -0.262, 0.0), (513, 90, -0.262, 0.0), (526, 0, 0.0, 0.0)))
    if 498 < f < 513: phi += 5 * math.sin((f - 498) / 15 * math.tau) * -1
    sp = spin_at(f); put_lid(phi, 0, sp, 0, y, lift)
    # hero's hands: first both on the rim, later stroke after stroke along the rim; during a push they move exactly with it
    P0, N_ = 536, 11; push = 6
    def stroke(a0):
        n = (f - P0) // N_; g = f - P0 - n * N_; b = P0 + n * N_; a = lambda t: a0 + math.degrees(spin_at(t) - spin_at(b))
        if g <= push: return rim(a(f))
        u = (g - push) / (N_ - push); return mix(rim(a(b + push), 0.024), rim(a0, 0.024), ss(u), 0.075)
    hL, hR = rim(-20), rim(8)
    if f >= 526:
        k = ss((f - 527) / 7); hL = rim(lerp(-20, -37, k), 0.024) + V((0, 0, 0.05 * math.sin(math.pi * k))); hR = rim(lerp(8, 14, k), 0.024) + V((0, 0, 0.05 * math.sin(math.pi * k)))
    if f >= P0: hL, hR = stroke(-37), stroke(14)
    strain = ss((f - 513) / 4) * (1 - ss((f - 527) / 4)) + (1 - ss((f - 492) / 6))
    hero.pose(f, "grin" if f < 513 else "smile" if f < 560 else "grin", armL=hL, armR=hR, look=-1 if f > 510 else 0, head_yaw=lerp(0.45, 0.32, ss((f - 508) / 9)) + (0.18 * ss((f - 578) / 8)), head_nod=0.02 * ss((f - 514) / 10) - 0.10 * ss((f - 578) / 8), lean=0.07 * strain + 0.13 * ss((f - 525) / 8), bob=-0.03 * ss((f - 522) / 8) + 0.006 * math.sin(f * 0.57) * ss((f - 536) / 6), head_tilt=0.03 * math.sin(f * 0.11))
    # the helper swings the measuring strip down across the lid like a gate and keeps it there
    pt = V((0, 0, HR + TH / 2 + 0.0015 + GZ)); pv = -0.285                          # pivot = right hand's grip on the bar
    k = ss((f - 517) / 14); ang = lerp(104, 0, k); gp = mix(V((-0.755, -0.26, 0.70)), pt + V((pv, 0, 0)), ss((f - 517) / 12)); gp.z = lerp(0.70, pt.z + 0.055, ss((f - 517) / 9)) if f < 528 else pt.z + 0.055 * (1 - ss((f - 527.5) / 3.5))
    gp.y = key(f, ((515, -0.26), (521, -0.39), (525, -0.39), (531, 0.0)))[0]                 # goes round in front of his face
    if f < 517: ang += 3 * math.sin(f * 0.25)
    rot = Matrix.Rotation(-D2(ang), 3, "Y"); GG.location = gp - rot @ V((pv, 0, 0)); GG.rotation_euler = rot.to_euler()
    gr = GG.location + rot @ V((pv, -0.05, 0.004)); gl = GG.location + rot @ V((-0.165, 0.045, 0.012))
    kl = ss((f - 527) / 6); aL = mix(V((-0.36, -0.20, 0.80)) if f < 517 else mix(V((-0.36, -0.20, 0.80)), V((-0.40, 0.02, 0.74)), ss((f - 517) / 8)), gl, kl)
    help_.pose(f, "smile" if f < 540 else "confused" if f < 562 else "happy" if f > 584 else "smile", armR=gr, armL=aL, look=1 if f > 505 else 0, head_yaw=lerp(-0.45, -0.32, ss((f - 506) / 12)) - 0.18 * ss((f - 584) / 8), head_nod=0.17 * ss((f - 519) / 10) - 0.10 * ss((f - 584) / 8), head_tilt=-0.03 * math.sin(f * 0.1))
    grip(hero, "hero", f, L=hL, R=hR); grip(help_, "help", f, R=gr, L=gl if f > 533 else None)
    for i, (s, f0) in enumerate(((-1, 535), (1, 535), (-1, 582), (1, 582))): pop(i, pt + V((s * (R + 0.03), -0.05, 0.05)), f, f0)
def shot_try(f):
    GG.location = (-1.35, 1.12, 0.096); GG.rotation_euler = (0, 0, 0.25)
    for s in stars: s.scale = (0,) * 3
    # three tries: upright, leaning toward us, leaning away; every time it jams on the ring. then it drops flat.
    ks = ((600, 90, 0, 0, 0, 0.13), (603, 90, 0, 0, 0, 0.13), (608, 90, 0, 0, 0, 0.0), (610, 90, 0, 0, 0, 0.0), (617, 62, 22, 0, 0.02, 0.13), (622, 62, 22, 0, 0.02, 0.0), (624, 62, 22, 0, 0.02, 0.0),
          (631, -58, -24, 0, 0, 0.13), (636, -58, -24, 0, 0, 0.0), (639, -58, -24, 0, 0, 0.0), (645, 0, 0, 0, 0, 0.0))
    phi, psi, x, y, lift = key(f, ks, lambda t: ss(t))
    for c in CLUNK:
        if 0 < f - c < 4: lift += 0.016 * abs(math.sin((f - c) * 1.6)); psi += 2.0 * math.sin((f - c) * 2.2)
    if f >= 645: phi = psi = 0
    put_lid(phi, psi, 0.6, x, y, lift)
    ps = max([1 - abs(f - c - 1) / 6 for c in CLUNK] + [0]); ps = ss(ps)             # how hard they push right now
    help_.at(-0.555, 0.0, lerp(74, 62, ss((f - 646) / 8))); off = ss((f - 640) / 5)
    hl = [rim(180 + 12), rim(180 - 12)]                                             # helper: hands near the left end of the axis
    # ---- helper
    amaze = f >= 660; hop = sum(0.05 * math.sin(math.pi * u) for u in [(f - c) / 6 for c in (661, 676)] if 0 < u < 1)
    if f < 645: aL, aR = V(hl[1]), V(hl[0])
    else:
        k = ss((f - 645) / 8); help_.pose(f); cheer = ss((f - 677) / 5)
        up = 0.03 * math.sin(f * 0.9) * ss((f - 661) / 4); rl, rr = rest(help_, "L"), rest(help_, "R"); q = Matrix.Rotation(help_.yaw, 3, "Z"); o_ = V((help_.x, help_.y, 0))
        bL, bR = o_ + q @ V((0.33, -0.10, 1.02 + up)), o_ + q @ V((-0.33, -0.10, 1.02 - up)); k2 = ss((f - 659) / 5)
        aL = mix(mix(rim(168), rl, k), bL, k2); aR = mix(mix(rim(192), rr, k), bR, k2)
    ex = "smile" if f < 608 else "confused" if f < 622 else "worried" if f < 640 else "neutral" if f < 648 else "nervous" if f < 660 else "shock" if f < 670 else "happy"
    help_.at(help_.x, help_.y, math.degrees(help_.yaw), hop).pose(f, ex, armL=aL, armR=aR, look=1, lean=0.10 * ps, head_nod=0.14 * (1 - off) - 0.16 * ss((f - 648) / 8), head_yaw=lerp(-0.50, -0.25, off), bob=-0.018 * ps, head_tilt=0.05 * math.sin(f * 0.23) * ps)
    # ---- hero: pushes, lets go, crouches, hops on top, stamps once more
    HX = 0.555; zt = HR + TH / 2 + 0.0015 + 0.053
    if f < 645: hR_, hL_ = rim(12), rim(-12); hero.at(HX, 0, -74)
    if f < 640:
        hero.pose(f, "grin" if f < 606 else "pained" if ps > 0.35 else "skeptical", armL=hL_, armR=hR_, look=-1, lean=0.05 + 0.08 * ps, head_nod=0.04, head_yaw=0.60, bob=-0.018 * ps, head_tilt=-0.05 * math.sin(f * 0.21) * ps)
    elif f < 645: hero.pose(f, "smile", armL=hL_, armR=hR_, look=-1, head_nod=0.08, head_yaw=0.60)
    else:
        J0, J1, J2, J3 = 651, 660, 667, 675
        cr = ss((f - 645) / 4) * (1 - ss((f - 649.5) / 2)); u = max(0, min(1, (f - J0) / (J1 - J0))); u2 = max(0, min(1, (f - J2) / (J3 - J2)))
        x_ = lerp(HX, 0, ss(u) * 0.35 + u * 0.65); z_ = zt * min(1, 1.55 * u) ** 0.8 + 0.42 * math.sin(math.pi * u) * (0.75) if 0 < u < 1 else (0 if u <= 0 else zt)
        if 0 < u2 < 1: z_ = zt + 0.20 * math.sin(math.pi * u2)
        air = math.sin(math.pi * u) if u < 1 else 0.6 * math.sin(math.pi * u2) if u2 < 1 else 0
        land = max([math.exp(-(f - c) / 2.2) * (1 if f >= c else 0) for c in (J1, J3)]); pre = max(0, 1 - abs(f - 666) / 2.5) * 0.6
        sq = 1 - 0.20 * cr - 0.17 * land - 0.10 * pre + 0.08 * air; dn = -0.095 * cr - 0.085 * land - 0.05 * pre
        hero.at(x_, 0.0, lerp(-74, -8, ss((f - J0) / 9)), z_)
        w_ = 0.085 + 0.02 * land; lg = ((w_, -0.05 * air, 0.13 * air), (-w_, 0.02 * air, 0.17 * air)); k = ss((f - 645) / 4); fl = ss((f - J0) / 5); en = ss((f - 677) / 6)
        q = Matrix.Rotation(hero.yaw, 3, "Z"); o_ = V((hero.x, hero.y, hero.z))
        def arm(s, sg):
            back = V((0.24 * sg, 0.20, 0.62)); up = V((0.34 * sg, -0.04, 1.00 + 0.03 * math.sin(f * 0.8 + sg))); out = V((0.36 * sg, -0.06, 0.80)); fin = V((0.20 * sg, -0.12, 0.645))
            loc = back.lerp(up, fl).lerp(out, land).lerp(fin if sg < 0 else up, en); w0 = rim(12 if sg < 0 else -12); return mix(w0, o_ + q @ loc, k)
        hero.pose(f, "smile" if f < J0 else "grin" if f < J1 else "laugh" if f < 678 else "grin", armL=arm("L", 1), armR=arm("R", -1), look=-1 if f < 655 else 0, bob=dn, squash=sq, legs=lg, head_yaw=0.60 * (1 - fl), head_nod=0.08 * (1 - fl) + 0.10 * land, head_tilt=0.05 * math.sin(f * 0.35) * ss((f - J1) / 5), lean=0.10 * cr)
    if f < 645: grip(help_, "help", f, L=aL, R=aR); grip(hero, "hero", f, L=hL_, R=hR_)
def ring_dust(r, u):
    """puffs squeezed out sideways between lid and ring; they stay above the bench"""
    for i, o in enumerate(pf):
        a = D2(-140 + 280 * (i + 0.5) / len(pf)); e = eo(u, 3); d = 0.36 + r * 0.45 * e; k = r * 0.24 * max(0.0, 1 - u / 0.8) ** 1.1 * min(1, u * 6 + 0.35) * (1 + 0.3 * math.sin(i * 2.3))
        o.location = (math.cos(a) * d, math.sin(a) * d, HR + 0.05 + k * 0.6 + 0.10 * e * (1 + 0.5 * math.sin(i * 1.9))); o.rotation_euler = (0, 0.25 * math.sin(i * 2.1) + u * 0.3, 0); o.scale = (k, k, k)
def anim(f):
    for p in pf: p.scale = (0,) * 3
    studs_ink(f < 634)                                                              # switched while the lid shows its underside
    if f < 600: shot_measure(f)
    else:
        shot_try(f)
        for c, r_ in ((660, 0.40), (675, 0.30)):
            if c <= f < c + 13: ring_dust(r_, (f - c + 0.6) / 13)
    cams(f, [(492, 0, 540, (-1.02, -3.75, 1.12), (0.0, 0.0, 0.82), 58, (-1.12, -3.02, 1.30), (0.0, 0.0, 0.78), 60, -1.0, 4.0, V((0, -0.15, 0.8)), 0.1),
             (518, 24, 600, (-1.22, -3.15, 1.28), (0.0, 0.0, 0.78), 60, (0.46, -2.28, 2.02), (0.02, -0.04, 0.74), 63.5, -1.0, 4.0, V((0, -0.15, 0.7)), 0.0),
             (600, 0, 652, (-0.62, -2.95, 0.98), (0.0, 0.0, 0.88), 60, (0.38, -2.65, 1.36), (0.0, 0.0, 0.86), 60, 1.5, 4.0, V((0, -0.1, 0.8)), 0.1),
             (645, 16, 690, (0.42, -3.05, 1.10), (-0.06, 0.0, 1.12), 62, (-0.28, -2.55, 0.78), (-0.04, 0.0, 1.20), 62, 1.5, 4.0, V((0, -0.1, 0.9)), 0.1)])
if __name__ == "__main__": run(anim)
