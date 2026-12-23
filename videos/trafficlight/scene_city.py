# Opening and ending on the same sunny crossing. Part A (0-116): the open car beside the huge traffic light, red / yellow / green one by one, a steam train behind.
# Part B (1085-1223): yellow, everybody brakes, red; the driver puts on a train driver's cap, a chimney pops out of the bonnet, green, the whole line chugs off.
# World: the camera looks along +y, the track runs along x behind the crossing. The road is diagonal: L(u, v) = u metres along the car's heading, v to its left.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _cyl, _add
from cast3d import puffs, pose_puffs, star
# ================================================================ timing: the only numbers to change when the voice moves
OFF, RED, YEL, GRN = 21, 30, 46, 65        # lamps: all dark, then one by one ("red" 32, "yellow" 48, "green" 67)
TOOT, TRAIN0 = 80, 71                      # whistle; loco reaches the left edge ("Blame" 83, "trains" 92)
PULL = 74                                  # camera starts to rise
B0 = 1085
WARN, STOPB, RED2 = 1097, 1117, 1136       # yellow, car stands ("stop" 1119), red ("red" 1139)
THINK, CUTB = 1148, 1162                   # looks, thinks ("you" 1161 = closer shot)
CAPUP, CAPON, CORD, POP, RING, GO = 1165, 1175, 1183, 1188, 1197, 1206   # cap from the seat, on the head, cord pulled, chimney, ring ("train" 1199), green
def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def k1(f, *ks): return key(f, ks)[0]
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def bell(t, amp=1.0, per=7.0, dec=5.0): return amp * math.exp(-t / dec) * math.sin(t * math.tau / per) if t >= 0 else 0.0
def sm(n, c, **k): k = {**dict(shade=(.56, .50, .74), lo=0., hi=1.25), **k}; return soft(n + c[1:], c, **k)
HD = D2(-60); HX, NX = V((math.cos(HD), math.sin(HD), 0)), V((-math.sin(HD), math.cos(HD), 0)); YAW = 30.0
def L(u, v, z=0.0): return HX * u + NX * v + V((0, 0, z))
def rbox(name, su, sv, sz, u, v, z, mat, c=W, uv=None):
    o = T.box(name, (su, sv, sz), L(u, v, z), mat, c=c, rot=(0, 0, HD))
    if uv: T.uv_box(o, uv)
    return o
CHROME = soft("chrome", "#dfe6f2", shade=(.50, .55, .76), lo=0., hi=1.2, gloss=.9); TYRE = sm("tyre", "#2c2838"); CREAM = sm("crm", "#ffe9c2"); DARK = sm("drk", "#3a3654")
def P_(o, root, ol=.007):
    o.parent = root
    if ol: _hull(o, ol, taper=0.0)
    return o
def loftx(name, rows, mat, n=3.4, seg=40, c="noline"):
    """body through rounded-square sections (x, top, bottom, half width)"""
    bm = bmesh.new(); R = []; q = lambda t: math.copysign(abs(t) ** (2 / n), t)
    for x, zt, zb, hw in rows: R.append([bm.verts.new((x, hw * q(math.cos(math.tau * i / seg)), (zt + zb) / 2 + (zt - zb) / 2 * q(math.sin(math.tau * i / seg)))) for i in range(seg)])
    for a, b in zip(R, R[1:]):
        for i in range(seg): bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c)
def tube(name, pts, r, mat, closed=False, ns=8, c="noline"):
    n = len(pts); bm = bmesh.new(); R = []; q0 = None
    for i, p in enumerate(pts):
        d = (pts[(i + 1) % n] - pts[i - 1]) if closed else pts[min(n - 1, i + 1)] - pts[max(0, i - 1)]; d.normalize()
        if q0 is None: q0 = d.to_track_quat("Z", "Y" if abs(d.y) < .9 else "X")
        else: q0 = (q0 @ V((0, 0, 1))).rotation_difference(d) @ q0                      # carried along without twisting
        m = q0.to_matrix()
        R.append([bm.verts.new(p + m @ V((r * math.cos(math.tau * j / ns), r * math.sin(math.tau * j / ns), 0))) for j in range(ns)])
    for i in range(n if closed else n - 1):
        for j in range(ns): bm.faces.new((R[i][j], R[i][(j + 1) % ns], R[(i + 1) % n][(j + 1) % ns], R[(i + 1) % n][j]))
    if not closed: bm.faces.new(R[0]); bm.faces.new(R[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c)

# ================================================================ painted glass fronts of the towers
def pic(name, fn, size=(512, 512)):
    from PIL import Image, ImageDraw
    p = os.path.join(P.OUT, name + ".png"); im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(ImageDraw.Draw(im), size[0] * 2, size[1] * 2); im.resize(size, Image.LANCZOS).save(p); return p
def tower_mat(n, wall, g1, g2, nx=4, nz=4):
    def fn(d, w, h):
        d.rectangle((0, 0, w, h), fill=wall); r = random.Random(n)
        for i in range(nx):
            for j in range(nz):
                x0, y0, x1, y1 = (i + .14) * w / nx, (j + .16) * h / nz, (i + .86) * w / nx, (j + .84) * h / nz; d.rectangle((x0, y0, x1, y1), fill=r.choice((g1, g1, g2)))
                d.polygon([(x0, y1), (x0 + (x1 - x0) * .55, y0), (x0 + (x1 - x0) * .85, y0), (x0 + (x1 - x0) * .3, y1)], fill=C._mix_hex(g2, "#ffffff", .30))
    return T.toon(f"tw{n}", "#ffffff", tex=pic(f"tw{n}", fn), shadow=(.62, .62, .86), ao=False)

# ================================================================ the crossing
TY = 8.05                                                                        # track centre
def city():
    g = T.box("asph", (70, 26, .1), (0, 3.0, -.05), M["road"]); T.uv_box(g, 3.0)
    wh = T.flat("mark", "#fbf6e6", .95); ye = T.flat("marky", "#ffc83a", .95)
    pv = T.box("pavb", (70, 8, .14), (0, 14.1, .0), M["pave"], c=FAR); T.uv_box(pv, 1.6)
    rbox("pavl", 6.6, 5.0, .14, -3.0, -3.65, .0, M["pave"], uv=1.6); rbox("crbl", 6.7, .14, .18, -3.0, -1.12, .0, M["curb"])
    rbox("pavr", 5.6, 1.2, .14, -2.5, 3.6, .0, M["pave"], uv=1.6); rbox("crbr", 5.7, .14, .18, -2.5, 2.98, .0, M["curb"]); GRS = tc("#7cc44e", (.52, .66, .72))
    rbox("grass", 5.6, 9, .16, -2.5, 8.7, .0, GRS)
    for i in range(6): rbox(f"dsh{i}", .75, .07, .012, -1.4 - 1.25 * i, .84, .004, ye, c="noline")       # lane line beside the queue
    rbox("stopl", .16, 1.75, .012, 1.22, -.12, .004, wh, c="noline")
    for i in range(8): rbox(f"zb{i}", 1.0, .30, .012, 2.0, -1.2 + .58 * i, .004, wh, c="noline")
    rbox("isl", 1.15, .46, .16, .22, .80, .03, tc("#f0b92f")); rbox("isl2", 1.02, .34, .18, .22, .80, .05, M["pave"], uv=1.2)           # island of the light
    # track, level with the road
    for y in (TY - .55, TY + .55): T.box(f"rail{y}", (70, .09, .10), (0, y, .05), M["metal"])
    T.box("tbed", (70, 2.1, .03), (0, TY, .005), tc("#b79a80"))
    b = MB(); [b.box((.22, 1.7, .05), (-20 + .62 * i, TY, .03)) for i in range(66)]; b.obj("ties", tc("#7a4a34"), W, .8)
    for s, y in ((0, TY - 1.35), (1, TY + 1.45)):                                    # white fence along the line, open where the road passes
        f_ = MB(); xr = -y * .577; [f_.box((.07, .07, .62), (x, y, .31)) for x in np.arange(-16, 18, .55) if not xr - 1.9 < x < xr + 4.4]
        for a, b_ in ((-16, xr - 1.9), (xr + 4.4, 18)): [f_.box((b_ - a, .05, .08), ((a + b_) / 2, y, z)) for z in (.26, .52)]
        f_.obj(f"fence{s}", tc("#fdf6e8"), W if s == 0 else FAR)
    for i, (x, y, sx) in enumerate(((-6.35, TY - 1.35, 1), (.55, TY + 1.40, -1))):                 # crossing signs: red and white X, no words
        T.cyl(f"xp{i}", .05, 2.3, (x, y, 1.15), tc("#fdf6e8"), seg=12)
        for q in (-1, 1): T.box(f"xb{i}{q}", (1.05, .05, .19), (x, y - .08 - .03 * q, 2.2), tc("#e2323c"), rot=(0, q * .75, 0)); T.box(f"xc{i}{q}", (.60, .052, .195), (x, y - .081 - .03 * q, 2.2), tc("#fffaf0"), rot=(0, q * .75, 0), c="noline")
    # houses with shops behind the line, towers behind them
    old = set(bpy.data.objects); x = -17.0
    for k, (w_, h) in zip((1, 5, 3, 0, 11, 9, 6), ((5.4, 5.1), (4.8, 5.4), (4.6, 5.0), (4.6, 5.35), (4.8, 5.05), (5.2, 5.4), (5.0, 5.1))): building(x, x + w_, h, 1, k); x += w_
    for o in set(bpy.data.objects) - old:
        o.location.y += 13.6
        for c in list(o.users_collection): c.objects.unlink(o)
        T.link(o, FAR)
    TW = [("#5f8fd0", "#a9dcff", "#7fc0f5"), ("#f0a24a", "#8fd3f0", "#5fb0e0"), ("#e8705a", "#ffe3a0", "#9fd8f0"), ("#58b8a8", "#c8f0ff", "#7fd0ee"), ("#8a76c8", "#ffe3a0", "#a9dcff")]; TM = [tower_mat(i, *t) for i, t in enumerate(TW)]
    for i, (x, y, w_, h, m) in enumerate(((-13, 34, 6, 17, 0), (-6.3, 38, 5.4, 22, 2), (-.4, 31, 4.6, 15.5, 3), (4.8, 40, 6, 25, 0), (11.5, 34, 5.5, 18, 1), (-20, 42, 7, 24, 4), (17.5, 40, 6, 23, 2), (-2.7, 52, 5, 27, 4), (9, 56, 7, 31, 3))):
        o = T.box(f"twr{i}", (w_, 5, h), (x, y, h / 2), TM[m], c=FAR); T.uv_box(o, 4.4); T.box(f"twt{i}", (w_ + .4, 5.3, .5), (x, y, h + .2), tc("#fbf0dc"), c=FAR); T.box(f"twb{i}", (w_ * .4, 2, 1.6), (x, y, h + 1.2), tc("#8d86a8"), c=FAR)
    for i, a in enumerate(((-16, 120, 42, 5), (6, 130, 56, 7), (26, 120, 40, 6), (-34, 125, 58, 7))): cloud(f"cl{i}", *a, 200 + i)
    for i, (x, y, h, r, c) in enumerate(((3.6, 4.7, 1.5, .85, W), (6.2, 5.5, 1.9, 1.05, W), (-8.2, 5.4, 1.7, .95, W), (8.8, 11.6, 2.2, 1.1, FAR), (-10.2, 11.6, 2.2, 1.1, FAR), (1.6, 11.7, 1.9, .9, FAR), (-3.6, 11.7, 1.9, .9, FAR))): tree(f"tr{i}", x, y, h, c=c, r=r, seed=i + 3, low=c == FAR)
    p = L(-2.6, 3.65); bench("bn0", p.x, p.y, yaw=HD + math.pi); p = L(-1.0, 3.75); planter("pl0", p.x, p.y, flowers="#ffd23f"); p = L(-4.3, 3.75); planter("pl1", p.x, p.y, flowers="#ff8ab0"); p = L(-.55, -1.75); hydrant("hy", p.x, p.y)
    for i, u in enumerate((-1.7, -5.0)): p = L(u, -1.75); planter(f"pm{i}", p.x, p.y, flowers=("#ff8ab0", "#ffd23f")[i])
    for i, (u, v) in enumerate(((-3.3, -1.5),)): p = L(u, v); lamp(f"lm{i}", p.x, p.y)
    for i, (x, y) in enumerate(((2.2, 5.6), (4.6, 6.0), (5.2, 3.7), (3.0, 3.4))): blob(f"bsh{i}", (.42, .36, .34), (x, y, .28), M["green" if i % 2 else "green2"], W, 40 + i)
def barrier(n, u, v, s):
    """striped level crossing arm: root = hinge, arm along +x of the root"""
    p = L(u, v); T.box(n + "b", (.24, .24, .75), (p.x, p.y, .375), DARK); r = _em(n); r.location = (p.x, p.y, .72); r.rotation_euler = (0, 0, HD + math.pi / 2 * s); a = _em(n + "a"); a.parent = r
    for i in range(7): P_(box(f"{n}s{i}", .34, .06, .11, (.12 + .34 * i, 0, 0), tc(("#e2323c", "#fffaf0")[i % 2])), a, .008)
    return a

# ================================================================ cars
WR = .235; HERO_X = -.13; UPH = .12; WHEEL = V((.225, 0, .845)); WHR = .135; WTILT = -.62
def carbody(n, col, roof=None, trim=CHROME, face=True, wz=0.0):
    """small round open car, heading +x, standing on z = 0. returns dict(root, body (rocks on the springs), wheels, steer)"""
    r = _em(n); b = _em(n + "_bd"); b.parent = r; m = soft("car" + col[1:], col, shade=(.52, .50, .76), lo=0., hi=1.3, gloss=.55)
    o = loftx(n + "_b", [(-1.02, .56, .36, .24), (-1.0, .62, .30, .34), (-.92, .69, .235, .415), (-.72, .74, .205, .46), (-.4, .765, .20, .485), (0, .775, .20, .495), (.34, .775, .20, .485), (.62, .735, .205, .455), (.84, .675, .23, .405), (.96, .60, .29, .335), (.99, .53, .35, .25)], m)
    k = T.mesh_obj(n + "_cut", T.bm_box(.80, .76, .9), sm("intr", "#8a4a3c"), "noline", smooth=False); bm = bmesh.new(); bm.from_mesh(k.data); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > .1], offset=.16, segments=6, affect="EDGES", profile=.5); bm.to_mesh(k.data); bm.free(); k.location = (-.07, 0, .80)
    q = o.modifiers.new("c", "BOOLEAN"); q.object = k; q.operation = "DIFFERENCE"; q.solver = "EXACT"; q.material_mode = "TRANSFER"; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; bpy.data.objects.remove(k); P_(o, b, .011)
    for s in (-1, 1):                                                               # wheel arches, door line, handle
        for i, x in enumerate((-.62, .60)):
            pts = [V((x + .285 * math.cos(a), s * .475, WR + .285 * math.sin(a))) for a in np.linspace(-.12, math.pi + .12, 15)]; P_(tube(f"{n}_ar{s}{i}", pts, .052, m), b, .008)
        y = s * .492; ln = [V((-.36, y, .70)), V((-.36, y, .36)), V((-.28, y, .29)), V((.18, y, .29)), V((.27, y, .38)), V((.27, y, .70))]; P_(tube(f"{n}_dl{s}", ln, .0045, INKF), b, 0); P_(box(f"{n}_hn{s}", .11, .03, .025, (-.25, s * .505, .62), trim, .008), b, .004)
    a, c_ = .40, .38; pts = []
    for i in range(44): t = math.tau * i / 44; e = 2 / 3.6; pts.append(V((-.07 + a * math.copysign(abs(math.cos(t)) ** e, math.cos(t)), c_ * math.copysign(abs(math.sin(t)) ** e, math.sin(t)), .772)))
    P_(tube(n + "_rim", pts, .026, CREAM, closed=True), b, .006)
    P_(box(n + "_st", .16, .62, .46, (-.39, 0, .64), CREAM, .06), b, .007).rotation_euler = (0, -.12, 0); [P_(tube(f"{n}_sq{i}", [V((-.305, y, .84)), V((-.285, y, .62))], .004, INKF), b, 0) for i, y in enumerate((-.15, 0, .15))]
    wf = [V((.375 - .05 * (z - .775) / .16, y, z)) for y, z in ((-.36, .775), (-.345, .885), (-.30, .925), (0, .935), (.30, .925), (.345, .885), (.36, .775))]; P_(tube(n + "_wf", wf, .013, trim), b, .005)
    bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in wf]); P_(T.mesh_obj(n + "_wg", bm, T.flat("wsg", "#c8f1ff", 1, .32), "noline", smooth=False), b, 0)
    st = _em(n + "_sw"); st.parent = b; st.location = WHEEL + V((0, 0, wz)); st.rotation_euler = (0, WTILT, 0)                            # wheel plane: local y / z, axis = local x
    P_(torus(n + "_swr", WHR, .017, (0, 0, 0), (0, math.pi / 2, 0), DARK, c="noline", seg=32, rs=8), st, .004); P_(_cyl(n + "_swh", .036, .03, (0, 0, 0), trim, (0, math.pi / 2, 0)), st, .003)
    for i, t in enumerate((math.pi / 2, math.pi * 7 / 6, -math.pi / 6)): P_(rod(f"{n}_sws{i}", (0, 0, 0), (0, WHR * math.cos(t), WHR * math.sin(t)), .011, trim, c="noline"), st, 0)
    P_(rod(n + "_col", WHEEL + V((0, 0, wz)), (.40, 0, .70), .016, DARK, c="noline"), b, 0)
    if face:                                                                        # nose: lamps, grille, bumpers, mirrors
        for s in (-1, 1):
            q = lathe(f"{n}_hl{s}", [(0, .055), (.05, .048), (.075, .030), (.088, 0), (.080, -.07), (.03, -.11), (0, -.11)], trim, "noline", 28, smooth=True); q.rotation_euler = (0, math.pi / 2, 0); q.location = (.93, s * .30, .60); P_(q, b, .007)
            q = lathe(f"{n}_hg{s}", [(0, .024), (.045, .018), (.066, 0), (0, 0)], T.flat("hlg", "#fff3c4"), "noline", 24, smooth=True); q.rotation_euler = (0, math.pi / 2, 0); q.location = (.968, s * .30, .60); P_(q, b, 0)
            P_(T.ell(f"{n}_tl{s}", (.03, .055, .045), (-1.0, s * .27, .52), tc("#e2323c"), c="noline", seg=14, rings=8), b, .005)
            P_(rod(f"{n}_mr{s}", (.33, s * .43, .78), (.32, s * .52, .84), .008, trim, c="noline"), b, 0); P_(T.ell(f"{n}_mi{s}", (.024, .055, .042), (.32, s * .55, .86), m, c="noline", seg=16, rings=10), b, .005)
        for i in range(5): P_(box(f"{n}_gr{i}", .03, .030, .15 - .012 * abs(i - 2) * 2, (.985, (i - 2) * .058, .475), trim, .008), b, .004)
        for s, x in ((1, 1.02), (-1, -1.04)): P_(tube(f"{n}_bp{s}", [V((x - s * .16, -.46, .315)), V((x - s * .04, -.40, .315)), V((x, -.24, .315)), V((x + s * .01, 0, .315)), V((x, .24, .315)), V((x - s * .04, .40, .315)), V((x - s * .16, .46, .315))], .034, trim), b, .007)
    if roof:
        mr = soft("carr" + roof[1:], roof, shade=(.52, .50, .76), lo=0., hi=1.3, gloss=.4); q = loftx(n + "_rf", [(-.62, 1.47, 1.43, .20), (-.58, 1.50, 1.42, .33), (-.40, 1.545, 1.43, .41), (0, 1.56, 1.44, .42), (.22, 1.53, 1.43, .40), (.32, 1.49, 1.42, .32), (.36, 1.46, 1.43, .20)], mr); P_(q, b, .009)
        for s in (-1, 1): P_(rod(f"{n}_pf{s}", (.36, s * .37, .78), (.25, s * .36, 1.45), .020, mr, c="noline"), b, .25); P_(rod(f"{n}_pr{s}", (-.60, s * .38, .74), (-.52, s * .34, 1.45), .034, mr, c="noline"), b, .15)
    W_ = []
    for i, (x, s) in enumerate(((-.62, -1), (-.62, 1), (.60, -1), (.60, 1))):
        w = _em(f"{n}_w{i}"); w.parent = r; w.location = (x, s * .455, WR); X = (math.pi / 2, 0, 0); P_(_cyl(f"{n}_wt{i}", WR, .15, (0, 0, 0), TYRE, X), w, .007); P_(_cyl(f"{n}_ww{i}", WR * .74, .156, (0, 0, 0), CREAM, X), w, 0); P_(_cyl(f"{n}_wc{i}", WR * .56, .165, (0, 0, 0), trim, X), w, .003); W_.append(w)
        for q in range(5): t = math.tau * q / 5; P_(_cyl(f"{n}_wd{i}{q}", .020, .172, (.075 * math.cos(t), 0, .075 * math.sin(t)), DARK, X), w, 0)
    return dict(root=r, body=b, wheels=W_, steer=st)
def place(c, d, pitch=0.0, dz=0.0, roll=0.0, steer=0.0, lane=0.0):
    """d = metres along the lane; wheels roll with it"""
    c["root"].location = L(d, lane); c["root"].rotation_euler = (0, 0, HD); c["body"].rotation_euler = (roll, pitch, 0); c["body"].location = (0, 0, dz); c["steer"].rotation_euler = Euler((steer, 0, 0)).to_matrix().to_4x4().to_euler() if False else (Matrix.Rotation(WTILT, 3, "Y") @ Matrix.Rotation(steer, 3, "X")).to_euler()
    for w in c["wheels"]: w.rotation_euler = (0, d / WR, 0)
    bpy.context.view_layer.update()
def sit(act, c, f, expr, hands=(1, 1), steer_a=(.62, 2.52), up=0.0, **k):
    """driver rides with the car body; hands (L, R): 1 = on the wheel, or a world point"""
    m = c["body"].matrix_world; p = m @ V((HERO_X, 0, up)); act.at(p.x, p.y, YAW, p.z); s = c["steer"].matrix_world; h = []
    for q, t in zip(hands, steer_a): h.append(s @ V((-.012, (WHR + .012) * math.cos(t), (WHR + .012) * math.sin(t))) if isinstance(q, int) else V(q))
    act.pose(f, expr, armL=h[0], armR=h[1], legs=((.075, -.20, .28), (-.075, -.20, .28)), poles={"L": (.35, .10, -.35), "R": (-.35, .10, -.35)}, breathe=False, **k)
    for side, t in zip("LR", h):
        e = (act.ch.hand_world(side) - t).length
        if e > .02: print(f"REACH {f} {act.ch.name}{side} {e:.3f}", flush=True)

# ================================================================ the train of the opening
def train():
    r = _em("train"); BL = sm("tbl", "#2f62d8", gloss=.6); RD = sm("trd", "#e8433f", gloss=.4); GN = sm("tgn", "#25a06a"); YL = sm("tyl", "#ffbe2e"); BK = sm("tbk", "#3a3654", gloss=.4); X = (0, math.pi / 2, 0); Y = (math.pi / 2, 0, 0); wh = []
    A = lambda o, ol=.022: P_(o, r, ol)
    A(_cyl("t_bo", .72, 2.5, (.55, 0, 1.55), BL, X)); A(_cyl("t_sb", .77, .55, (1.95, 0, 1.55), BK, X)); q = lathe("t_fr", [(0, .16), (.35, .12), (.60, .03), (.66, 0), (0, 0)], BK, "noline", 32, smooth=True); q.rotation_euler = X; q.location = (2.22, 0, 1.55); A(q); A(torus("t_fk", .30, .035, (2.36, 0, 1.55), X, BRASS, c="noline", seg=30), .01)
    for i, x in enumerate((-.45, .30, 1.05, 1.64)): A(_cyl(f"t_bd{i}", .745, .085, (x, 0, 1.55), BRASS, X), .008)
    c = lathe("t_ch", [(0, 0), (.26, 0), (.20, .08), (.17, .16), (.17, .62), (.34, .95), (.36, 1.06), (.27, 1.12), (.22, 1.10), (0, 1.0)], BK, "noline", 32, smooth=True); c.location = (1.95, 0, 2.27); A(c); c = lathe("t_cb", [(.345, .94), (.375, .96), (.378, 1.04), (.35, 1.06)], RD, "noline", 32); c.location = (1.95, 0, 2.27); A(c, 0)
    c = lathe("t_dm", [(0, .56), (.14, .53), (.24, .42), (.27, .28), (.27, .02), (.33, 0), (0, 0)], BRASS, "noline", 32, smooth=True); c.location = (.68, 0, 2.22); A(c); c = lathe("t_wh", [(0, .32), (.05, .32), (.06, .10), (.03, .08), (.03, 0), (0, 0)], BRASS, "noline", 16, smooth=True); c.location = (-.10, 0, 2.24); A(c, .012)
    A(box("t_fm", 4.6, 1.05, .22, (.15, 0, .80), RD, .03)); A(box("t_bf", .16, 1.75, .30, (2.46, 0, .78), RD, .03)); [A(_cyl(f"t_bu{s}", .15, .22, (2.62, s * .58, .78), CHROME, X), .014) for s in (-1, 1)]
    bm = bmesh.new(); v = [bm.verts.new(p) for p in ((2.5, -.8, .62), (2.5, .8, .62), (3.0, 0, .16), (2.5, -.85, .16), (2.5, .85, .16))]; [bm.faces.new([v[i] for i in q]) for q in ((0, 1, 2), (0, 2, 3), (1, 4, 2), (0, 3, 4, 1), (3, 2, 4))]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(T.mesh_obj("t_cw", bm, YL, "noline", smooth=False))
    # cab: posts, half walls, roof; open window for the driver
    A(box("t_cl", 1.35, 1.62, .95, (-1.42, 0, 1.38), GN, .04)); A(box("t_cf", .12, 1.62, 1.05, (-.80, 0, 2.3), GN, .02)); A(box("t_cr", .12, 1.62, 1.05, (-2.04, 0, 2.3), GN, .02)); A(box("t_ci", 1.2, .10, 1.05, (-1.42, .74, 2.3), sm("tci", "#7a4a3c"), .0), 0)
    q = loftx("t_rf", [(-2.35, 2.94, 2.82, .80), (-2.30, 3.02, 2.80, .94), (-1.42, 3.10, 2.80, .97), (-.54, 3.02, 2.80, .94), (-.49, 2.94, 2.82, .80)], RD, 2.6); A(q); A(box("t_cs", 1.42, 1.70, .10, (-1.42, 0, 1.86), YL, .02), .012)
    for i, (x, R_) in enumerate(((1.75, .34), (.90, .56), (-.35, .56), (-1.60, .56))):
        w = _em(f"t_w{i}"); w.parent = r; w.location = (x, -.62, R_ + .10); wh.append((w, R_)); P_(torus(f"t_wr{i}", R_ - .06, .065, (0, 0, 0), Y, RD, c="noline", seg=32, rs=8), w, .014); P_(_cyl(f"t_wk{i}", .13, .16, (0, -.02, 0), YL, Y), w, .012); P_(_cyl(f"t_wb{i}", R_ - .06, .03, (0, .05, 0), BK, Y), w, 0)
        for q in range(4): t = math.pi * q / 4; P_(rod(f"t_ws{i}{q}", (-(R_ - .06) * math.cos(t), 0, -(R_ - .06) * math.sin(t)), ((R_ - .06) * math.cos(t), 0, (R_ - .06) * math.sin(t)), .035, RD, c="noline"), w, 0)
    rd = P_(box("t_rod", 2.75, .06, .13, (0, 0, 0), CHROME, .02), r, .014)
    # tender and two open wagons with bright loads
    for j, (x0, ln, col, ld) in enumerate(((-3.75, 2.2, BL, "coal"), (-6.75, 2.9, YL, "box"), (-10.15, 2.9, RD, "ball"), (-13.55, 2.9, GN, "box"))):
        A(box(f"t_v{j}", ln, 1.6, 1.05, (x0, 0, 1.38), col, .05)); A(box(f"t_vb{j}", ln + .08, 1.66, .12, (x0, 0, 1.92), CREAM, .02), .012); A(box(f"t_vf{j}", ln + .5, .5, .16, (x0, 0, .72), BK), .012); r_ = random.Random(j)
        for i, dx in enumerate((-ln * .3, ln * .3)):
            w = _em(f"t_vw{j}{i}"); w.parent = r; w.location = (x0 + dx, -.62, .46); wh.append((w, .36)); P_(_cyl(f"t_vk{j}{i}", .36, .14, (0, 0, 0), BK, Y), w, .014); P_(_cyl(f"t_vh{j}{i}", .23, .16, (0, 0, 0), RD, Y), w, 0); P_(box(f"t_vx{j}{i}", .42, .17, .07, (0, 0, 0), YL), w, 0)
        for i in range(7):
            x = x0 + (i - 3) * ln * .135
            if ld == "coal": A(blob(f"t_l{j}{i}", (.30, .45, .24), (x, 0, 2.0 + .10 * (i % 2)), BK, "noline", i), .015)
            elif ld == "ball": A(T.ell(f"t_l{j}{i}", (.30,) * 3, (x, -.25 + .3 * (i % 2), 2.08 + .12 * (i % 2)), tc(("#ff8a2b", "#19b5c9", "#ffd23f")[i % 3]), c="noline", seg=18, rings=12), .015)
            elif i % 2 == 0: A(box(f"t_l{j}{i}", .62, .9, .55 + .2 * (i % 4 == 0), (x, 0, 2.12), tc(("#c98d4e", "#e8609a", "#19b5c9", "#8a4fc0")[(i // 2 + j) % 4]), .02), .015)
    return dict(root=r, wheels=wh, rod=rd, chim=V((1.95, 0, 3.42)))
def pose_train(TR, x, f):
    TR["root"].location = (x, TY, .04 + .02 * abs(math.sin(x * 2.2)))
    for w, R_ in TR["wheels"]: w.rotation_euler = (0, x / R_, 0)
    a = x / .56; TR["rod"].location = (.27 + .26 * math.sin(a), -.80, .66 + .26 * math.cos(a)); bpy.context.view_layer.update()

# ================================================================ the light, its glow, smoke
LP = V((.735, .22, 0)); LK_, LZ = 1.60, 1.70; LYAW = D2(-16)
def light():
    l = Light("sig", LK_); l.piv = _em("sigp"); l.piv.location = LP + V((0, .06, .68)); l.root.parent = l.piv; l.root.location = (0, -.06, LZ - .68); l.piv.rotation_euler = (0, 0, LYAW); p = LP + V((0, .06, 0))
    P_(_cyl("sg_p", .058, .95, p + V((0, 0, .50)), PLATE), None, .009); P_(lathe("sg_f", [(0, .16), (.09, .16), (.11, .06), (.17, .02), (.17, -.02), (0, -.02)], CASE, "noline", 28), None, .008).location = p + V((0, 0, .12)); P_(_cyl("sg_c", .085, .08, p + V((0, 0, .78)), CASE), None, .007)
    l.halo = {}; l.rays = {}
    for c in ("red", "yellow", "green"):
        q = l.pos[c] / LK_; h = []
        for i, (r, a) in enumerate(((.145, .32), (.168, .18))): o = T.cyl(f"sg_h{c}{i}", r, .002, q + V((0, -.012 - .004 * i, 0)), T.flat(f"halo{c}{i}", ON[c], 1.1, a), c="noline", seg=72, rot=(math.pi / 2, 0, 0)); o.parent = l.root; o.visible_shadow = False; h.append(o)
        l.halo[c] = h; l.rays[c] = []
        for i in range(12): a = math.tau * (i + .5) / 12; o = box(f"sg_r{c}{i}", .020, .006, 1, (0, 0, 0), LIT[c]); o.parent = l.root; o.rotation_euler = (0, a, 0); l.rays[c].append((o, a, q))
    return l
def show_light(f, on, clicks, LYAW=LYAW):
    """on = lit colours; clicks = (frame, colour): the housing hops, short rays burst out of that lens"""
    LT.set(*on); b = sum(bell(f - t, .040, 8, 5) for t, c in clicks if f - t < 30); LT.piv.scale = (1 - b * .8, 1 - b * .8, 1 + b); LT.piv.rotation_euler = (0, sum(bell(f - t, .030, 9, 6) for t, c in clicks if f - t < 30), LYAW)
    for c in LT.lens:
        t = min([f - t for t, q in clicks if q == c and f >= t], default=99); pul = 1 + .35 * math.exp(-t / 4) if c in on else 0
        for o in LT.halo[c]: o.hide_render = c not in on; o.scale = (max(.01, pul),) * 2 + (1,)
        for o, a, q in LT.rays[c]:
            u = t / 11; o.hide_render = not 0 <= u < 1
            if 0 <= u < 1: r0 = .15 + .10 * eo(u, 2.5); ln = .085 * (1 - u) + .01; o.scale = (1.0 - .6 * u, 1, ln); o.location = V(q) + V((math.sin(a) * (r0 + ln / 2), -.13, math.cos(a) * (r0 + ln / 2)))
class Smoke:
    """string of puffs: each is born at the chimney, swells, drifts and shrinks away"""
    def __init__(s, n): s.o = puffs(n)
    def show(s, f, births, src, r=.3, life=26, rise=.05, drift=(0, 0, 0)):
        for i, o in enumerate(s.o):
            o.scale = (0, 0, 0)
            t = [b for b in births if b <= f < b + life and births.index(b) % len(s.o) == i]
            if t: n = f - t[0]; u = n / life; k = r * eo(u * 2.4, 2) * (1 - max(0, (u - .45) / .55) ** 1.6); o.scale = (max(1e-4, k),) * 3; o.location = V(src(t[0])) + V(drift) * n + V((.10 * r * math.sin(i * 2 + n * .1), -.02 * i, rise * n * (1 - .35 * u) + .05)); o.rotation_euler = (0, .4 * math.sin(i * 2.3) + n * .012, 0)

# ================================================================ cap, chimney in the bonnet, smoke ring
def loose_cap(ch):
    old = set(ch.head.children); peak_cap(ch, "#5b86d6", "#2b3a78", "#2b3a78", brass=False); r = _em("cap"); s = 1.115
    for o in set(ch.head.children) - old: o.parent = r; o.location.z -= RZ * .5
    r.scale = (s, s, s); return r
CHX_ = .66; HOOD = .735
def chimney(c):
    r = _em("chm"); r.parent = c["body"]; BK = sm("tbk", "#3a3654", gloss=.4); P_(lathe("ch_t", [(0, -.40), (.052, -.40), (.052, .13), (.105, .235), (.112, .275), (.086, .295), (.068, .288), (0, .25)], BK, "noline", 28, smooth=True), r, .007); P_(lathe("ch_b", [(.107, .232), (.119, .24), (.121, .268), (.110, .278)], BRASS, "noline", 28), r, 0); P_(lathe("ch_b2", [(.054, .02), (.062, .022), (.062, .05), (.054, .052)], BRASS, "noline", 24), r, 0)
    P_(_cyl("ch_h", .100, .010, (CHX_, 0, HOOD - .004), INKF), c["body"], 0); h = _em("ch_l"); h.parent = c["body"]; h.location = (CHX_ - .10, 0, HOOD + .004); P_(_cyl("ch_ld", .105, .014, (.10, 0, .004), bpy.data.materials["car19b5c9"]), h, .006); return r, h
def ring():
    bm = bmesh.new(); n = 11
    for i in range(n):
        a = math.tau * i / n; b = T.bm_sphere(.36, 16, 12); vm = {v: bm.verts.new(v.co + V((math.cos(a), math.sin(a), 0))) for v in b.verts}; [bm.faces.new([vm[v] for v in fc.verts]) for fc in b.faces]; b.free()
    o = T.mesh_obj("sring", bm, soft("puffm", "#ffffff", shade=(.86, .86, .96)), "noline"); _hull(o, .075, taper=.2); return o

# ================================================================ build
city(); BR = [barrier("ba", -7.55, -1.35, 1)]; finish_uv()
LT = light(); HC = carbody("hc", "#19b5c9", wz=.085); h = hero(); CAP = loose_cap(h.ch); CHM, LID = chimney(HC); RG = ring(); SM1 = Smoke(9); SM2 = Smoke(7); BRK = puffs(5)
HAIR = bpy.data.objects["hr_hair"]; hb = bmesh.new(); hb.from_mesh(HAIR.data)       # hair pressed flat under the cap
for v in hb.verts:
    if v.co.z > RZ * .56: v.co.x *= .86; v.co.y *= .86; v.co.z = min(v.co.z, RZ * .80)
HAIR2 = bpy.data.objects.new("hr_hairflat", HAIR.data.copy()); hb.to_mesh(HAIR2.data); hb.free(); T.link(HAIR2, "noline"); HAIR2.parent = h.ch.head; _hull(HAIR2, .012, taper=0)
TR = train(); EN = engineer("en")
Q = [carbody("q1", "#ffb52e"), carbody("q2", "#e8609a", roof="#fff0d0"), carbody("q3", "#7a5cd6", roof="#ffd23f")]
QD = [Act(Char("d1", shirt="#8a4fc0", hair="#2b2430"), 7), Act(Char("d2", shirt="#2f9d72", hair="#b5642e"), 12), Act(Char("d3", shirt="#e2323c", hair="#4a2f22"), 21)]
def show(on, *os_):
    for r in os_:
        for o in [r, *r.children_recursive]: o.hide_render = not on
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)

# ================================================================ part A
VT = .170                                                                         # train, metres a frame
def trx(f): return -6.2 + VT * (f - TRAIN0) if f >= TRAIN0 else -30.0
CHUFF = [TRAIN0 + 1 + 6 * i for i in range(8)]
def part_a(f):
    show(False, CAP, HAIR2, CHM, RG, *[q["root"] for q in Q], *[a.ch.root for a in QD]); LID.rotation_euler = (0, 0, 0); show(True, LID, HAIR, TR["root"], EN.ch.root); BR[0].rotation_euler = (0, -.02, 0)
    clicks = [(RED, "red"), (YEL, "yellow"), (GRN, "green")]; on = ("red", "yellow", "green") if f < OFF else tuple(c for t, c in clicks if f >= t); show_light(f, on, clicks + [(OFF, "")])
    hum = .0035 * math.sin(f * 1.35); place(HC, 0, dz=hum, roll=.003 * math.sin(f * 1.1))
    lt, gt, bk = ss((f - TOOT - 1) / 6), ss((f - TOOT - 10) / 9), ss((f - TOOT - 22) / 6)              # hears it on the left, follows it to the right, looks at us
    yaw = k1(f, (0, .02), (16, .10), (26, -.10), (RED - 2, -.10), (RED + 5, .20), (YEL, .08), (YEL + 5, .20), (GRN, .10), (GRN + 4, .22), (TOOT, .15)); yaw = lerp(lerp(lerp(yaw, -1.05, lt), .32, gt), -.40, bk)
    nod = k1(f, (0, -.05), (RED - 2, -.02), (RED + 4, -.13), (YEL - 1, -.10), (YEL + 4, -.03), (GRN - 1, -.03), (GRN + 4, .07), (TOOT, .05), (TOOT + 7, -.08), (TOOT + 22, -.06), (TOOT + 28, .04))
    tilt = k1(f, (0, .13), (20, .10), (RED, -.05), (YEL, .05), (GRN, .12), (TOOT, .10), (TOOT + 7, -.05), (TOOT + 22, 0), (TOOT + 28, -.13)) + .012 * math.sin(f * .13)
    hop = .022 * sum(math.sin(math.pi * min(1, max(0, (f - t) / 7))) for t in (RED, YEL, GRN, TOOT))
    e = "confused" if f < RED else "shock" if f < RED + 9 else "neutral" if f < YEL else "shock" if f < YEL + 8 else "confused" if f < GRN + 1 else "shock" if f < GRN + 7 else "confused" if f < TOOT + 1 else "shock" if f < TOOT + 21 else "smug"
    look = 1 if f < TOOT + 2 else -1 if f < TOOT + 11 else 1 if f < TOOT + 22 else 0
    sit(h, HC, f, e, up=UPH, look=look, head_yaw=yaw, head_nod=nod, head_tilt=tilt, bob=hop + hum)
    x = trx(f); pose_train(TR, x, f); EN.at(x - 1.36, TY - .64, 14, 1.12)
    wv = .5 + .5 * math.sin(f * .55); EN.pose(f, "grin" if f < 104 else "laugh", armR=(-.30 - .06 * wv, -.24, 1.10 + .06 * wv), armL=(.20, -.30, .84), head_yaw=.10, head_tilt=.08 * math.sin(f * .4), bob=.01 * math.sin(f * .5))
    SM1.show(f, CHUFF, lambda t: V((trx(t), TY, 0)) + TR["chim"], .62, 34, .050, (.05, 0, 0)); SM2.show(f, [TOOT, TOOT + 3, TOOT + 6, TOOT + 9], lambda t: V((trx(t) - .10, TY - .05, 2.62)), .26, 14, .075, (.12, 0, 0)); pose_puffs(BRK, (0, 0, -9), .1, 0)
    cams(f, SA)
SA = [(0, 0, 90, (.10, -4.35, 1.50), (.31, 0, 1.38), 34, (.20, -4.05, 1.48), (.31, 0, 1.39), 33.6, 0, 7.0, lambda: V((.1, -.1, 1.1)), .2),
      (PULL, 20, 122, (.18, -4.75, 2.45), (.20, 0, 1.52), 41, (.14, -4.95, 2.55), (.18, 0, 1.55), 41, 0, 12.0, lambda: V((.1, -.1, 1.1)), .3)]

# ================================================================ part B
D0 = 4.6
def drive(f, i=0):
    """distance to the stop line of car i (0 = hero): eases to a stop, later all leave as one train"""
    t1 = STOPB + (0, 5, 9, 13)[i]; n = t1 - f; v = .092; T_ = 26
    s = 0 if n <= 0 else -(v * n * n / (2 * T_) if n < T_ else v * T_ / 2 + v * (n - T_)); t = f - GO - 1
    return s - 2.28 * i + (.0021 * t * t if t > 0 else 0)
def part_b(f):
    show(False, TR["root"], EN.ch.root); show(True, *[q["root"] for q in Q], *[a.ch.root for a in QD]); BR[0].rotation_euler = (0, -1.35, 0)
    on = "green" if f < WARN else "yellow" if f < RED2 else "red" if f < GO else "green"; show_light(f, (on,), [(WARN, "yellow"), (RED2, "red"), (GO, "green")], D2(-2))
    def rock(i): t = f - STOPB - (0, 5, 9, 13)[i]; dip = .050 * ss((t + 20) / 14) if t < 0 else .050 * math.exp(-t / 3.5) * math.cos(t * .62); return dip
    run = ss((f - GO) / 6)
    # hero's car: nods with every puff once the chimney is out
    pl = max(0, f - POP); beat = lambda i: (.5 - .5 * math.cos((f - POP - 3 - 2.2 * i) * math.tau / 9)) * ss((f - POP - 3 - 2.2 * i) / 4)
    d = drive(f); hum = .003 * math.sin(f * 1.35); hop = .035 * math.sin(math.pi * min(1, max(0, (f - POP) / 6))); place(HC, d, rock(0) - .022 * beat(0) - .02 * run, hum + hop * .5)
    show(f >= CAPUP, CAP); show(True, CHM, LID); up = eo((f - POP) / 5, 2) + bell(f - POP - 4, .10, 8, 4) if f >= POP else 0
    CHM.location = (CHX_, 0, HOOD - .31 + .31 * up); CHM.scale = (1 + .10 * beat(0), 1 + .10 * beat(0), 1 - .08 * beat(0)); show(f >= POP, CHM); LID.rotation_euler = (0, -2.0 * min(1.06, max(0, (f - POP + 1) / 3)) if f >= POP else 0, 0)
    # acting
    think = ss((f - THINK) / 6) * (1 - ss((f - CUTB + 6) / 6)); m = HC["body"].matrix_world; b = lambda p: m @ V(p); hR = 1; hL = 1
    grip = lambda s, t: HC["steer"].matrix_world @ V((-.012, (WHR + .012) * math.cos(t), (WHR + .012) * math.sin(t))); gR, gL = grip(0, 2.52), grip(0, .62)
    root = m @ V((HERO_X, 0, UPH)); w = lambda p: root + Matrix.Rotation(D2(YAW), 3, "Z") @ V(p); chin = w((-.20, -.24, .915)); seat = w((-.27, -.06, .665)); capR = w((-.29, -.05, 1.205)); cordU, cordD = w((-.31, -.10, 1.18)), w((-.31, -.17, .955))
    if think > 0: hR = mix(gR, chin, think)
    if f >= CUTB: hR = mix(gR, seat, ss((f - CUTB) / 4), .03)
    if f >= CAPUP + 1: hR = mix(seat, capR + V((-.01, -.04, .03)), ss((f - CAPUP - 1) / 6), .0) if f < CAPON - 3 else mix(capR + V((-.01, -.04, .03)), capR, ss((f - CAPON + 3) / 3))
    if f > CAPON + 2: hR = mix(capR, cordU, ss((f - CAPON - 2) / 4))
    if f >= CORD: hR = mix(cordU, cordD, ss((f - CORD) / 4)); hR = mix(hR, cordU, ss((f - CORD - 6) / 4)); hR = mix(hR, cordD, ss((f - RING + 3) / 4)); hR = mix(hR, cordU, ss((f - RING - 3) / 4))
    if f >= GO - 1: hR = mix(cordU, gR, ss((f - GO + 1) / 7))
    e = "smile" if f < WARN + 2 else "shock" if f < STOPB - 8 else "nervous" if f < STOPB + 4 else "neutral" if f < RED2 else "shock" if f < RED2 + 8 else "confused" if f < CUTB - 8 else "smug" if f < CAPON else "grin" if f < CORD else "laugh"
    yaw = k1(f, (B0, .10), (WARN, .10), (WARN + 5, .30), (STOPB, .20), (RED2 - 4, .10), (RED2 + 3, .30), (THINK, .30), (THINK + 7, -.15), (CUTB - 4, -.20), (CUTB + 5, -.30), (CAPON, -.25), (CORD, -.38), (POP - 2, -.38), (POP + 4, .05), (RING + 3, -.05), (GO - 1, -.30), (GO + 3, .28), (GO + 9, -.32))
    nod = k1(f, (WARN, 0), (WARN + 5, -.05), (STOPB - 2, .10), (STOPB + 6, 0), (RED2, 0), (RED2 + 4, -.12), (THINK, -.10), (THINK + 6, .03), (CUTB, .02), (CAPUP, .10), (CAPON - 2, .02), (CAPON + 1, .09), (CAPON + 6, 0)) + .05 * beat(0)
    sit(h, HC, f, e, up=UPH, hands=(hL, hR), look=1 if WARN <= f < STOPB or RED2 <= f < THINK or THINK + 2 <= f < CUTB - 8 else 0, head_yaw=yaw, head_nod=nod, head_tilt=.10 * think + .03 * math.sin(f * .14) + .05 * math.sin((f - POP) * math.tau / 18) * ss((f - POP) / 6), lean=.10 * ss((f - WARN - 4) / 8) * (1 - ss((f - STOPB) / 5)) - .05 * run, bob=.012 * beat(0))
    # cap: hangs from his hand beside the seat, twirls outwards and over, lands on the head (hair pressed flat below it)
    hd = h.ch.head.matrix_world; seatT = hd @ Matrix.Translation((0, .018, RZ * .5 + .045)) @ Matrix.Rotation(-.20, 4, 'X'); onh = f >= CAPON; show(not onh, HAIR); show(onh, HAIR2); hl = bpy.data.objects["hr_hairline"]; hl.hide_render = False
    if onh: CAP.matrix_world = seatT @ Matrix.Diagonal((1.115, 1.115, 1.115 * (1 - .12 * math.exp(-(f - CAPON) / 2.5)), 1))
    elif f >= CAPUP:
        k = ss((f - CAPON + 4) / 4); tw = ss((f - CAPUP - 2) / 7.5); hw = h.ch.hand_world("R"); q0 = seatT.to_quaternion(); q1 = (seatT.to_3x3().normalized() @ Euler((0, lerp(1.45, math.tau - .40, tw), .1)).to_matrix()).to_quaternion(); off = V((.262, .02, -.01)); pos = hw + q1 @ off; pos = pos.lerp(seatT.translation, k ** 2); CAP.matrix_world = Matrix.LocRotScale(pos, q1.slerp(q0, k), V((1.115,) * 3))
    # smoke
    src = lambda t: L(drive(t), 0) + Matrix.Rotation(HD, 3, "Z") @ V((CHX_, 0, HOOD + .32)); u = (f - RING) / 24
    RG.hide_render = not 0 <= u; [setattr(q, "hide_render", u < 0) for q in RG.children]
    if u >= 0: k = lerp(.035, .20, ss(u * 1.5)); RG.scale = (k, k, k * lerp(1, .55, min(1, u * 2))); RG.location = src(RING) + V((.11 * math.sin(math.pi * min(1, u * 1.15)) - .02 * u, .06 * u - .12, .03 + .80 * eo(u, 2.2))); RG.rotation_euler = (lerp(.15, .85, ss(u * 1.6)), .12 * math.sin(f * .2), 0)
    SM2.show(f, [POP + 1, POP + 3, GO + 2, GO + 8, GO + 14], lambda t: src(f), .10, 13, .026, (.020, -.012, 0)); SM1.show(f, [], src)
    t = f - STOPB + 7; pose_puffs(BRK, L(d - .62, -.62, .05), .22, t / 13 if 0 < t < 10 else 0, .03)
    # the line behind
    for i, (c, a) in enumerate(zip(Q, QD), 1):
        place(c, drive(f, i), rock(i) - .040 * beat(i), .010 * beat(i) + .003 * math.sin(f * 1.3 + i)); ee = "smile" if f < WARN + 6 else "shock" if f < STOPB + 3 * i else "neutral" if f < POP - 4 else "shock" if f < POP + 4 + 2 * i else "happy"
        sit(a, c, f, ee, look=0, head_yaw=-.18 + .06 * math.sin(f * .07 + i * 2), head_nod=.16 * beat(i) - .02, head_tilt=.04 * math.sin(f * .11 + i), bob=.02 * beat(i))
    cams(f, SB)
def orb(az, dist, z, x): a = D2(az); return (x + dist * math.sin(a), -dist * math.cos(a), z)
SB = [(B0, 0, CUTB, orb(14, 5.9, 2.35, -.02), (.02, 0, 1.22), 38, orb(13, 5.3, 2.2, .02), (.07, 0, 1.27), 38, 0, 11.0, lambda: V((0, 0, 1.1)), .3),
      (CUTB, 0, 1223, orb(10, 4.6, 1.85, .08), (.12, 0, 1.24), 36, orb(12, 5.2, 2.05, .02), (.06, 0, 1.28), 38, 0, 11.0, lambda: V((0, 0, 1.1)), .2)]
def anim(f): (part_a if f < 600 else part_b)(f)
run(anim)
