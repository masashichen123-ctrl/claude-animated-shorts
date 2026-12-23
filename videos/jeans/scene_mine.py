# "Why do jeans have that tiny pocket?" - the gold mine: watches on chains, one swing, crunch; then the tiny pocket.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _add, _cyl

# ================================================================ timing: the only numbers to change when the voice moves
F0, F1 = 90, 487
CUT2 = 137                      # closer on the pair: bare wrists ("men" 138, "watch" 161, "wrist" 176)
CUT3 = 193                      # watches on chains ("carried" 197, "chain" 223)
CUT4 = 237                      # watch into the big pocket, first swing ("swing" 240, "pickaxe" 256)
HIT1 = 275
CUT5 = 285                      # low angle: "big pocket" 298-305
HIT2 = 325                      # crunch ("crunch" 326)
CUT6 = 350                      # close look at the tiny pocket ("jeans" 351, "little pocket" 374, "watch" 409, "snug" 426)
SLIDE = 407; SNUG = 425
CUT7 = 438                      # swings again, watch safe ("high" 445, "safe" 470)
HIT3, HIT4 = 451, 469

def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def k1(f, *ks): return key(f, ks)[0]
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def grip(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > 0.015: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def hide(os_, on=True):
    for o in os_:
        o.hide_render = on
        for q in o.children_recursive: q.hide_render = on

# ================================================================ set
PX, PY = -.92, 2.75             # mine mouth: centre, front
ROCKC = ["#ea9468", "#f4b07e", "#df825c", "#f8c493", "#ee9f70", "#d9785a"]
RK = [T.toon(f"mn_rk{i}", "#ffffff", tex=P.plaster(f"mn_rk{i}", c, seed=80 + i, cracks=2, patches=0), shadow=(.68, .52, .78)) for i, c in enumerate(ROCKC)]
FROCK = [T.toon(f"mn_fr{i}", c, shadow=(.70, .58, .80)) for i, c in enumerate(["#e88a5c", "#f2ae78", "#d87454", "#f6c48c"])]
WOODB = T.toon("mn_beam", "#ffffff", tex=P.planks("mn_beam", "#b9743a", "#5a2f1a", 4, size=512, nails=False, grain=1.2))
WOODC = T.toon("mn_crate", "#ffffff", tex=P.planks("mn_crate", "#dba050", "#6a3c1e", 4, size=512, vertical=False))
IRON = T.toon("mn_iron", "#5c6078", gloss=.4); STEEL_ = T.toon("mn_steel", "#aab2c4", gloss=.5); NUG = T.toon("mn_gold", "#ffc62e", gloss=.6)
LV = [0, .28, .62, .84, 1.30, 1.56, 2.05, 2.34, 2.85, 3.10, 3.6, 3.9, 4.5, 4.8, 5.5]
def butte(name, x, y, r, h, seed, c=W, k=1.0, mats=None, sy=1.0, n=11):
    """layered red-rock tower: irregular strata at shared heights, so the bands of neighbours line up"""
    rr = random.Random(seed); jit = [rr.uniform(.84, 1.16) for _ in range(n)]; bm = bmesh.new(); rows = []; mi = []; lv = [z * k for z in LV if z * k < h - .1 * k] + [h]
    for j, (a, b) in enumerate(zip(lv, lv[1:])):
        q = r * (1.10 - .22 * a / h) * (1.0 if j % 2 == 0 else .91) * rr.uniform(.97, 1.03)
        for z in (a, b): rows.append([bm.verts.new((q * jit[i] * rr.uniform(.97, 1.03) * math.cos(math.tau * i / n), sy * q * jit[i] * rr.uniform(.97, 1.03) * math.sin(math.tau * i / n), z)) for i in range(n)])
        mi += [j % 6, (j + 1) % 6]
    mats = mats or RK
    for A, B_, m in zip(rows, rows[1:], mi):
        for i in range(n): bm.faces.new((A[i], A[(i + 1) % n], B_[(i + 1) % n], B_[i])).material_index = m % len(mats)
    top = bm.verts.new((0, 0, h + .04 * r)); [setattr(bm.faces.new((rows[-1][i], rows[-1][(i + 1) % n], top)), "material_index", 3 % len(mats)) for i in range(n)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mats, c, smooth=False); o.location = (x, y, 0); T.uv_box(o, 2.0 * k); return o
def boulder(name, x, y, rad, seed, mat, c=W, z=0.0, flat=None):
    rr = random.Random(seed); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
    for v in bm.verts:
        q = rr.uniform(.88, 1.10); v.co = V((v.co.x * rad[0] * q, v.co.y * rad[1] * q, v.co.z * rad[2] * q))
        if flat is not None: v.co.z = min(v.co.z, flat + rr.uniform(-.008, .008))
    o = T.mesh_obj(name, bm, mat, c, smooth=False); o.location = (x, y, z); T.uv_box(o, 1.2); return o
def lantern(name, x, y, z, s=1.0, c=W):
    T.cyl(name + "a", .070 * s, .035 * s, (x, y, z + .018 * s), tc("#c8323a"), c=c, seg=16); T.cyl(name + "g", .052 * s, .13 * s, (x, y, z + .10 * s), T.flat("mn_lamp", "#ffe08a", 1.7), c="noline", seg=16)
    T.cyl(name + "t", .062 * s, .045 * s, (x, y, z + .185 * s), tc("#c8323a"), c=c, seg=16, r2=.028 * s); torus(name + "h", .055 * s, .007 * s, (x, y, z + .225 * s), (math.pi / 2, 0, 0), IRON, c="noline", seg=18, rs=6)
    for q in range(4): a = q * math.pi / 2 + .6; rod(f"{name}w{q}", (x + .058 * s * math.cos(a), y + .058 * s * math.sin(a), z + .03 * s), (x + .058 * s * math.cos(a), y + .058 * s * math.sin(a), z + .17 * s), .005 * s, IRON, c="noline")
def crate(name, x, y, s, yaw=0.0, z=0.0, c=W):
    r = grp_root(name, x, y, c, yaw); r.location.z = z; ps = [T.box(name + "b", (s * .94, s * .74, s * .64), (0, 0, s * .34), WOODC, c=c)]; m = MB()
    for sx in (-1, 1):
        for sy in (-1, 1): m.box((s * .10, s * .08, s * .70), (sx * s * .45, sy * s * .36, s * .35))
        for z_ in (.05, .65): m.box((s * .98, s * .06, s * .09), (0, sx * s * .37, s * z_)); m.box((s * .06, s * .78, s * .09), (sx * s * .47, 0, s * z_))
    ps.append(m.obj(name + "f", WOODB, c, .8))
    for p in ps: p.parent = r
    return r
def cactus(name, x, y, h, c=W, s=1.0, seed=0):
    m = T.toon("mn_cac", "#ffffff", tex=P.stripes("mn_cac", ("#3fae5a", "#2f9450"), 10, seams="#1f6e3e"), shadow=(.42, .55, .75)); r_ = .13 * s
    def tube(nm, a, b, r):
        o = T.cyl(nm, r, (V(b) - V(a)).length, (0, 0, 0), m, c=c, seg=14); o.location = (V(a) + V(b)) / 2; o.rotation_euler = (V(b) - V(a)).to_track_quat("Z", "Y").to_euler(); T.ell(nm + "k", (r, r, r), b, m, c=c, seg=14, rings=10)
    tube(name + "t", (x, y, 0), (x, y, h), r_)
    for i, (sx, z0, l, u) in enumerate(((-1, .42, .30, .42), (1, .55, .27, .30))):
        z = h * z0; e = (x + sx * l * s, y, z); tube(f"{name}a{i}", (x, y, z), e, r_ * .62); tube(f"{name}b{i}", e, (e[0], y, z + u * s), r_ * .62)
    T.ell(name + "f", (.06 * s,) * 3, (x, y, h + r_), tc("#ff5f8a"), c=c, seg=10, rings=6)
def tent(name, x, y, w, d, h, col, yaw=0.0, c=FAR):
    r = grp_root(name, x, y, c, yaw); m = T.toon("tent" + col[1:], col, shadow=(.66, .60, .84)); dk = T.flat("mn_tentin", "#5a3140", 1.0); b = MB(); b.tri([(-w / 2, 0), (w / 2, 0), (0, h)], -d / 2, d / 2); ps = [b.obj(name + "b", m, c, 1.5)]
    q = MB(); q.tri([(-w * .17, 0), (w * .17, 0), (0, h * .80)], -d / 2 - .012, -d / 2); ps.append(q.obj(name + "i", dk, "noline" if c == W else c))
    for sx in (-1, 1):
        f = MB(); f.tri([(sx * w * .16, 0), (sx * w * .34, 0), (sx * .01, h * .80)], -d / 2 - .05, -d / 2 - .015); ps.append(f.obj(f"{name}f{sx}", m, c, 1.5))
        ps.append(rod(f"{name}g{sx}", (sx * w * .42, -d / 2, h * .22), (sx * w * .75, -d / 2 - .3, 0), .012, WOODC, c=c))
    ps.append(rod(name + "p", (0, -d / 2 - .15, h - .01), (0, d / 2 + .15, h - .01), .03, WOODB, c=c)); ps.append(rod(name + "q", (0, -d / 2 - .06, 0), (0, -d / 2 - .06, h + .12), .028, WOODB, c=c))
    for p in ps: p.parent = r
def orecart(name, x, y, yaw=0.0, c=W, full=True):
    r = grp_root(name, x, y, c, yaw); bm = bmesh.new(); top = [bm.verts.new((sx * .36, sy * .52, .78)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; bot = [bm.verts.new((sx * .25, sy * .40, .26)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    bm.faces.new(bot); [bm.faces.new((bot[i], bot[(i + 1) % 4], top[(i + 1) % 4], top[i])) for i in range(4)]; bm.faces.new(top); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    ps = [T.mesh_obj(name + "b", bm, T.toon("mn_cart", "#2f86b8", gloss=.35), c, smooth=False)]; m = MB()
    for sy in (-1, 1): m.box((.80, .06, .07), (0, sy * .52, .77)); m.box((.05, .05, .5), (0, sy * .475, .52))
    for sx in (-1, 1): m.box((.06, 1.08, .07), (sx * .37, 0, .77))
    m.box((.42, .95, .08), (0, 0, .23)); ps.append(m.obj(name + "r", IRON, c))
    for sx in (-1, 1):
        for sy in (-.28, .28): ps.append(T.cyl(f"{name}w{sx}{sy}", .14, .06, (sx * .25, sy, .17), STEEL_, c=c, seg=20, rot=(0, math.pi / 2, 0))); ps.append(T.cyl(f"{name}h{sx}{sy}", .05, .08, (sx * .25, sy, .17), IRON, c=c, seg=12, rot=(0, math.pi / 2, 0)))
    rr = random.Random(4)
    for i in range(20 if full else 0): q = rr.uniform(.09, .15); o = boulder(f"{name}n{i}", rr.uniform(-.24, .24), rr.uniform(-.38, .38), (q, q, q * .9), i, NUG if i % 3 else RK[i % 6], c, .80 + rr.uniform(0, .10)); ps.append(o)
    for p in ps: p.parent = r
    return r
def tuft(name, x, y, s=.12, col="#8fb84a", c=W):
    bm = bmesh.new(); rr = random.Random(x * 31 + y)
    for i in range(8): a = rr.uniform(0, 6.3); d = V((math.cos(a), math.sin(a), 0)); w = V((-d.y, d.x, 0)) * s * .09; q = [bm.verts.new(p) for p in (d * s * .1 - w, d * s * .1 + w, d * s * rr.uniform(.35, .8) + V((0, 0, s * rr.uniform(.8, 1.3))))]; bm.faces.new(q)
    o = T.mesh_obj(name, bm, tc(col), "noline", smooth=False); o.location = (x, y, 0)
def mine_set():
    g = T.box("ground", (60, 40, .1), (0, 14, -.05), T.toon("mn_sand", "#ffffff", tex=P.plaster("mn_sand", "#f9cd8e", seed=91, cracks=0, patches=0), shadow=(.66, .50, .72)), c="noline"); T.uv_box(g, 2.6)
    T.box("groundf", (400, 200, .1), (0, 130, -.09), tc("#f0b06a"), c=FAR)
    # rails and sleepers from the tunnel towards us
    m, rl = MB(), MB()
    for i in range(24): m.box((.78, .13, .05), (PX, 4.4 - .36 * i, .015))
    for s in (-1, 1): rl.box((.045, 9.0, .06), (PX + s * .25, .2, .07)); rl.box((.07, 9.0, .018), (PX + s * .25, .2, .108))
    for y in np.arange(-4.0, 4.6, .24): bmesh.ops.bisect_plane(rl.bm, geom=rl.bm.verts[:] + rl.bm.edges[:] + rl.bm.faces[:], plane_co=(0, float(y), 0), plane_no=(0, 1, 0), dist=1e-5)      # short faces: long ones let hidden ink lines through
    m.obj("sleep", WOODB, W, .8); rl.obj("rails", STEEL_, W)
    # tunnel: dark box with timber sets and lamps going back
    dk = [T.flat("mn_tun0", "#6a3140", 1.0), T.flat("mn_tun1", "#2a1830", 1.0)]; D = 2.3
    for s in (-1, 1): T.box(f"tw{s}", (.06, D, 2.1), (PX + s * .80, PY + D / 2, 1.05), dk[0], c="noline")
    T.box("tc", (1.7, D, .06), (PX, PY + D / 2, 2.08), dk[0], c="noline"); T.box("tb", (1.7, .06, 2.1), (PX, PY + D, 1.05), dk[1], c="noline"); T.box("tf", (1.6, D, .02), (PX, PY + D / 2, .012), T.flat("mn_tunf", "#7a4038"), c="noline")
    b = MB()
    for i, y in enumerate((PY - .06, PY + .8, PY + 1.6)):
        w = .24 if i == 0 else .15; zt = 2.02 if i == 0 else 1.96
        for s in (-1, 1): b.box((w, w, zt), (PX + s * (.80 if i == 0 else .72), y, zt / 2))
        b.box((2.16 if i == 0 else 1.6, w * 1.1, w), (PX, y - .01, zt + w / 2))
        for s in (-1, 1): b.beam((PX + s * .72, zt - .42), (PX + s * .36, zt + .02), .11, .10, y)
    b.obj("tim", WOODB, W, .8)
    for i, (y, z) in enumerate(((PY + .8, 1.55), (PY + 1.6, 1.5))): T.ell(f"tl{i}", (.07, .07, .10), (PX + (.42, -.40)[i], y - .15, z), T.flat("mn_lamp", "#ffe08a", 1.7), c="noline", seg=12, rings=8)
    for s in (-1, 1): rod(f"lh{s}", (PX + s * .80, PY - .20, 1.80), (PX + s * .80, PY - .48, 1.84), .018, IRON); lantern(f"ln{s}", PX + s * .80, PY - .42, 1.52, 1.15)
    sg = T.box("sgn", (1.62, .07, .40), (PX, PY - .22, 2.44), emit_tex("mnsg", P.sign("minesg", "GOLD MINE", bg="#8a4a26", fg="#ffe08a", size=(1400, 346)), 1.0)); uvplane(sg)
    # red rock
    for i, (x, y, r, h) in enumerate(((-2.55, 3.55, .92, 3.3), (-3.9, 3.0, 1.0, 2.6), (.52, 3.60, .66, 2.75), (1.42, 3.85, .55, 1.7), (-2.1, 5.9, 1.0, 3.5), (-.7, 6.2, .9, 4.3), (.7, 5.8, .75, 3.1), (-3.9, 5.4, 1.3, 3.6), (2.05, 4.2, .42, .95), (-3.0, 1.5, .55, 1.0))): butte(f"bt{i}", x, y, r, h, i + 3)
    for i, (x, z, a, b_) in enumerate(((PX - .62, 2.50, .42, .30), (PX - .1, 2.66, .55, .42), (PX + .55, 2.52, .45, .34), (PX + .2, 3.0, .5, .32))): boulder(f"lt{i}", x, PY + .42, (a, .5, b_), 40 + i, RK[(i * 2 + 1) % 6], W, z)
    for i, (x, y, r, h) in enumerate(((6, 34, 4.2, 9.5), (13, 40, 5.2, 7.2), (-9, 38, 5, 8.5), (20, 46, 4, 12), (-19, 44, 6, 10), (29, 40, 6, 7), (1.5, 48, 3.6, 7), (-30, 40, 6, 11), (38, 44, 5, 10), (9.4, 30, 1.5, 6.4))): butte(f"ms{i}", x, y, r, h, i + 30, FAR, 2.2, FROCK)
    for i, a in enumerate(((-22, 120, 36, 7), (22, 130, 46, 9), (-40, 140, 60, 11), (44, 120, 34, 7), (4, 150, 66, 10), (70, 130, 50, 9), (-70, 130, 44, 9), (10, 120, 24, 4))): cloud(f"cl{i}", *a, 210 + i)
    # camp on the right
    tent("tn0", 3.3, 6.4, 2.1, 1.7, 1.55, "#fff0d2", -.35); tent("tn1", 5.6, 8.6, 2.2, 1.8, 1.6, "#f7d25a", -.2); tent("tn2", 1.9, 10.5, 2.2, 1.8, 1.6, "#8fd0c8", .1); tent("tn3", 8.6, 11, 2.4, 1.8, 1.7, "#fff0d2", -.3)
    hx, hy = 4.6, 13.0; b = MB()                                                  # winding tower
    for s in (-1, 1): b.beam((hx + s * .95, 0), (hx + s * .32, 4.4), .17, .17, hy - .5); b.beam((hx + s * .95, 0), (hx + s * .32, 4.4), .17, .17, hy + .5)
    for z in (1.1, 2.3, 3.4): w = 1.9 - z * .29; b.box((w, .12, .12), (hx, hy - .5, z))
    for z in (.1, 1.2, 2.35): w0, w1 = .95 - z * .143, .95 - (z + 1.1) * .143; b.beam((hx - w0, z), (hx + w1, z + 1.1), .10, .08, hy - .52); b.beam((hx + w0, z), (hx - w1, z + 1.1), .10, .08, hy - .52)
    b.box((1.2, 1.4, .14), (hx, hy, 4.42)); b.obj("hf", WOODB, FAR, 1.0); torus("hfw", .62, .07, (hx, hy - .1, 5.1), (math.pi / 2, 0, 0), tc("#c8323a"), c=FAR, seg=28)
    for q in range(4): T.box(f"hfs{q}", (1.2, .05, .06), (hx, hy - .1, 5.1), tc("#c8323a"), c=FAR, rot=(0, q * math.pi / 4, 0))
    for i, (x, y, h, s) in enumerate(((2.55, 3.3, 1.55, 1.05), (4.9, 5.0, 1.3, 1.0), (3.5, 9.6, 2.0, 1.3), (-4.0, 1.2, 1.5, 1.0), (7.2, 7.4, 1.9, 1.2), (0.6, 14, 2.4, 1.5), (9.5, 16, 2.6, 1.5))): cactus(f"cc{i}", x, y, h, W if y < 4 else FAR, s)
    # working gear round the mine mouth
    orecart("oc", PX, 1.45); crate("cr0", .42, 2.55, .56, .15); crate("cr1", .98, 2.72, .50, -.2); crate("cr2", .60, 2.62, .44, .42, .40); lantern("lnc", .60, 2.55, .72, 1.1)
    barrel("br0", -2.15, 2.25, s_=1.0); barrel("br1", 1.62, 2.75, s_=.95); barrel("br2", -2.62, 1.75, s_=.9)
    rod("shv", (-1.86, 2.02, .05), (-1.80, 2.62, 1.18), .022, WOODB); o = T.ell("shvb", (.11, .03, .15), (-1.865, 1.99, .08), STEEL_, seg=16, rings=10); o.rotation_euler = (-.48, 0, 0)
    lathe("pan", [(0, .01), (.14, .01), (.22, .075), (.235, .075), (.15, 0), (0, 0)], STEEL_, W, 28).location = (1.72, 1.75, 0)
    for i in range(6): boulder(f"pn{i}", 1.72 + .07 * math.cos(i * 1.9), 1.75 + .07 * math.sin(i * 1.9), (.032, .032, .026), i, NUG, "noline", .03)
    for i in range(4): torus(f"rp{i}", .17 - .012 * i, .028, (-.02, 2.35, .03 + .05 * i), (0, 0, 0), T.toon("mn_rope", "#f2d59a"), seg=28, rs=8)
    rr = random.Random(8)
    for i in range(34):
        x, y = rr.uniform(-2.6, 3.2), rr.uniform(-1.1, 4.4); q = rr.uniform(.025, .075)
        if abs(x - PX) < .5 or (abs(x - .3) < 1.35 and -.5 < y < 1.1): continue
        boulder(f"pb{i}", x, y, (q, q, q * .7), i, RK[i % 6], W, q * .3)
    for i, (x, y) in enumerate(((1.95, 1.1), (-1.9, .8), (2.4, 2.2), (-2.4, .2), (3.0, 3.6), (.1, 3.0), (1.3, 1.9), (3.6, 4.6), (-1.55, 1.9), (2.0, .2))): tuft(f"tf{i}", x, y, .20 + .05 * (i % 3), ("#9cc24e", "#7fae44", "#d8c04a")[i % 3])
    # the boulder the hero works on, with a seam of gold
    boulder("wrk", WX_, WY_, (.36, .32, .42), 5, RK[2], W, WZ_ - .30, .30); boulder("wrk2", WX_ + .42, WY_ + .16, (.34, .32, .46), 9, RK[0], W, .16); boulder("wrk3", WX_ + .12, WY_ + .44, (.34, .30, .40), 13, RK[4], W, .10)
    for i, (dx, dy, dz, q) in enumerate(((.16, -.27, .16, .07), (-.10, -.27, .12, .055), (.05, -.29, .06, .05), (.44, -.17, .30, .08), (.54, -.15, .18, .06), (.36, -.16, .16, .05), (-.24, -.14, .19, .05), (.14, .14, .33, .055), (.34, .18, .50, .06))): boulder(f"wg{i}", WX_ + dx, WY_ + dy, (q, q, q), 60 + i, NUG, W, dz)

# ================================================================ the swing (hero space: x right, -y forward, z up)
HERO = (.40, .32, 60.0)         # where he works
SW = dict(  # grip x y z, swing angle, sideways lean of the handle, body lean, bob
    side=(.08, -.22, .76, 0, .90, .10, 0), end=(.17, -.21, .78, -82, .12, .02, 0), sho=(.13, -.22, .78, 60, .34, .03, 0), low=(.02, -.22, .74, 38, -.05, .12, 0), up=(-.13, -.24, .95, 112, -.46, -.10, .02), hit=(.02, -.22, .67, -9, 0, .56, -.10), out=(.02, -.24, .74, 22, -.05, .20, -.02))
def swing_vec(phi, lat):
    a = D2(phi); d = V((lat, -math.cos(a), math.sin(a))).normalized(); z = V((0, math.sin(a), math.cos(a))); return d, (z - d * z.dot(d)).normalized()
def swing_at(p): d, z = swing_vec(p[3], p[4]); return V(p[:3]), d, z
def pose_seq(f, ks):
    """ks = (frame, pose name, ease): fast ease-in for the blow"""
    if f <= ks[0][0]: return SW[ks[0][1]]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = (f - a[0]) / (b[0] - a[0]); u = u ** 2.2 if b[1] == "hit" else ss(u); return tuple(lerp(p, q, u) for p, q in zip(SW[a[1]], SW[b[1]]))
    return SW[ks[-1][1]]
_g, _d, _z = swing_at(SW["hit"]); TIP = Matrix.Rotation(D2(HERO[2]), 3, "Z") @ (_g + _d * (.62 - .09) - _z * .26) + V((HERO[0], HERO[1], 0))
WX_, WY_, WZ_ = TIP.x + .06, TIP.y - .01, TIP.z + .03
mine_set()
SETOBJ = set(bpy.data.objects)

# ================================================================ pockets that open, bulge and close round the watch
INKM = T.flat("limb_ink", INK)
class Pocket:
    """cloth pocket on a curved front: rows = (x0, x1, z) from the mouth down; bulge(D, flap) pushes it out by D metres"""
    def __init__(s, name, front, rows, mat, off=.0065, ink=.0030, st=.0018, inset=.007, n=16, fit=None, pad=.004):
        bm = bmesh.new(); s.dat = []; m = 14; zs = [r[2] for r in rows]
        def at(u, t):
            q = t * (len(rows) - 1); i = min(len(rows) - 2, int(q)); a, b = rows[i], rows[i + 1]; x0, x1, z = (lerp(a[j], b[j], q - i) for j in range(3)); return lerp(x0, x1, (u + 1) / 2), z
        def bl(u, t): u, t = max(-1, min(1, u)), max(0, min(1, t)); return max(0, 1 - abs(u) ** 2.4) ** .8 * max(0, 1 - t ** 3.2) ** .8
        if fit:                                                                 # fit = (centre x, slope in x, centre z, radius, y of the watch glass at the centre, slope in z): cloth clears a flat round watch
            cx, sx, cz, fr_, gy, sl = fit; bl0 = bl
            def bl(u, t):
                x, z = at(max(-1, min(1, u)), max(0, min(1, t))); d = math.hypot(x - cx, max(0, cz - z)); edge = min(1.0, max(0.0, 1.46 - d / fr_) / .48); edge = edge * edge * (3 - 2 * edge) * min(1, max(0, 1 - t) / .10) * min(1, (1 - min(1, abs(u))) / .06)
                return max(0, front(x, z) - off - (gy + sx * (x - cx) - sl * (z - cz)) + pad) * edge
        def vert(x, z, dy, u, t): v = bm.verts.new((x, front(x, z) - off - dy, z)); s.dat.append(((v.co.x, v.co.y, v.co.z), bl(u, t))); return v
        G = [[vert(*at(-1 + 2 * i / n, j / m), 0, -1 + 2 * i / n, j / m) for i in range(n + 1)] for j in range(m + 1)]
        for p, q in zip(G, G[1:]):
            for i in range(n): bm.faces.new((p[i], q[i], q[i + 1], p[i + 1])).material_index = 0
        def tube(path, r, mi, dy):
            pts = [at(u, t) for u, t in path]; R = []
            for k, ((x, z), (u, t)) in enumerate(zip(pts, path)):
                a, b = pts[max(0, k - 1)], pts[min(len(pts) - 1, k + 1)]; tx, tz = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, tz) or 1; nx, nz = -tz / L, tx / L; y0 = front(x, z) - off - dy; c = bl(u, t); ring = []
                for q in range(6): w = math.tau * q / 6; v = bm.verts.new((x + nx * r * math.cos(w), y0 + r * math.sin(w), z + nz * r * math.cos(w))); s.dat.append((tuple(v.co), c)); ring.append(v)
                R.append(ring)
            for p, q in zip(R, R[1:]):
                for i in range(6): bm.faces.new((p[i], p[(i + 1) % 6], q[(i + 1) % 6], q[i])).material_index = mi
        N = 18; L_ = np.linspace(0, 1, N); U = [(-1, t) for t in L_] + [(u, 1) for u in np.linspace(-1, 1, N)[1:]] + [(1, 1 - t) for t in L_[1:]]
        tube(U, ink, 1, 0); tube([(u, 0) for u in np.linspace(-1, 1, 20)], ink, 1, 0)
        w = abs(rows[0][1] - rows[0][0]); h = abs(zs[0] - zs[-1]); iu, iv = 1 - 2 * inset / w, inset / h
        tube([(-iu, iv + t * (1 - 2 * iv)) for t in L_] + [(u * iu, 1 - iv) for u in np.linspace(-1, 1, N)[1:]] + [(iu, 1 - iv - t * (1 - 2 * iv)) for t in L_[1:]], st, 2, st * .8); tube([(u * iu, iv) for u in np.linspace(-1, 1, 20)], st, 2, st * .8)
        s.o = T.mesh_obj(name, bm, [mat, INKM, STITCH], "noline"); s.a = np.array([d[0] for d in s.dat]); s.b = np.array([d[1] for d in s.dat])
    def bulge(s, D, flap=0.0):
        q = s.a.copy(); q[:, 1] -= D * s.b; s.o.data.vertices.foreach_set("co", q.ravel().astype(np.float32)); s.o.data.update()

ZT = -.035
def torso_front(az):
    bm = C._bean_bm(C.TOR_RX * 1.045, C.TOR_RY * 1.045, C.TOR_RZ * 1.02); bmesh.ops.rotate(bm, verts=bm.verts[:], matrix=Matrix.Rotation(-D2(az), 3, "Z")); bv = BVHTree.FromBMesh(bm); bm.free()
    def fr(x, z): h = bv.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0]; return h.y if h else 0.0
    return fr
def ropes(o_or_list, on): hide(o_or_list, not on)
class Miner:
    """miner with the watch pocket gear: big pocket on his right hip, belt ring, watch and two bits of chain"""
    AZB, AZT = -36, -30
    def __init__(s, name, shirt, seed, mo, hat, hair):
        s.a = miner(name, shirt, hair, seed, mo, hat); s.t = s.a.ch.torso; n = name
        s.old = [bpy.data.objects[n + q] for q in ("_tpi", "_tp", "_tr0", "_tr1")]; hide(s.old)
        fb = torso_front(s.AZB); z = ZT - .044; W_ = .080; s.fb = fb
        s.big = Pocket(n + "_big", fb, [(-W_, W_, z), (-W_, W_, z - .03), (-W_ * .98, W_ * .98, z - .055), (-W_ * .90, W_ * .90, z - .078), (-W_ * .72, W_ * .72, z - .097), (-W_ * .45, W_ * .45, z - .108)], DENIM2, st=.0022, ink=.0036, n=28, fit=(0, 0, ZT - .044, .066, fb(0, ZT - .044) - .001 - .066 * .30, .10))
        s.big.o.parent = s.t; s.big.o.rotation_euler = (0, 0, D2(s.AZB)); s.big.bulge(0)
        s.ring = torus(n + "_br", .014, .0045, (.0, 0, 0), (math.pi / 2, 0, 0), GOLD, c="noline", seg=16, rs=8); s.ring.parent = s.t; f0 = torso_front(0); s.rl = V((-.012, f0(-.012, ZT - .034) - .016, ZT - .036)); s.ring.location = s.rl; _hull(s.ring, .003, taper=0)
        s.w = watch(n + "_w", .066); s.c1 = Chain(n + "_c1", 24, .0085); s.c2 = Chain(n + "_c2", 7, .0085)
    def belt(s): return s.t.matrix_world @ (s.rl + V((0, -.004, -.010)))
    def in_pocket(s, w, r, up=.0, tilt=0.0, x=0.0):
        """put watch w (radius r) in the big pocket, lifted by up"""
        zc = ZT - .044 + up; m = s.t.matrix_world @ Matrix.Rotation(D2(s.AZB), 4, "Z") @ Matrix.Translation((x, s.fb(x, max(zc, -.13)) - .001, zc)) @ Matrix.Rotation(tilt, 4, "Y") @ Matrix.Rotation(-.10, 4, "X"); w.matrix_world = m; return m @ V((0, 0, 1.58 * r))
def hang(c, a, b, L):
    """chain of length L between a and b"""
    a, b = V(a), V(b); d = (b - a).length; c.hang(a, b, min(.10, math.sqrt(max(0, (L - d) * max(d, .05) * .375))))
def face_to(o, pos, to, up=(0, 0, 1), s=1.0):
    """upright prop at pos with its front (-y) turned to the point `to`"""
    up = V(up).normalized(); n = V(to) - V(pos); n = (n - up * n.dot(up)).normalized(); y = -n; x = y.cross(up); o.rotation_mode = "XYZ"; o.matrix_world = Matrix.Translation(pos) @ Matrix((x, y, up)).transposed().to_4x4() @ Matrix.Scale(s, 4)
MA = Miner("ma", "#e2403a", 1, True, "#8a5a3a", "#5a3420"); MBB = Miner("mb", "#22a08c", 2, False, "#6a5a8a", "#c8803a")
A, B2 = MA.a, MBB.a
WX = watch("wx", .080, broken=True)
# after: the new jeans, a slightly larger drawing of the tiny pocket so it reads at this size
ft_ = torso_front(Miner.AZT); TW = .040; TZ = ZT - .046
TINY = Pocket("ma_tiny", ft_, [(-TW, TW, TZ), (-TW, TW, TZ - .035), (-TW * .96, TW * .96, TZ - .062), (-TW * .86, TW * .86, TZ - .076)], DENIM2, st=.0018, ink=.0030, inset=.006, n=24, fit=(0, 0, TZ - .014, .031, ft_(0, TZ - .014) - .002 - .031 * .30, .08), pad=.003); TINY.o.parent = A.ch.torso; TINY.o.rotation_euler = (0, 0, D2(Miner.AZT)); TINY.bulge(1)
TRV = []
for q_ in (-1, 1): o_ = _cyl(f"ma_trv{q_}", .0065, .009, (q_ * TW * .92, ft_(q_ * TW * .92, TZ - .005) - .011, TZ - .005), COPPER, (math.pi / 2, 0, 0)); e_ = _em(f"ma_trr{q_}"); e_.rotation_euler = (0, 0, D2(Miner.AZT)); e_.parent = A.ch.torso; o_.parent = e_; _hull(o_, .002, taper=0); TRV.append(e_)
WT = watch("wt_", .031)
def tiny_watch(up=0.0):
    zc = TZ - .014 + up; m = A.ch.torso.matrix_world @ Matrix.Rotation(D2(Miner.AZT), 4, "Z") @ Matrix.Translation((0, ft_(0, zc) - .002, zc)) @ Matrix.Rotation(-.08, 4, "X"); WT.matrix_world = m; return m @ V((0, 0, 1.55 * .031))
PICK = pickaxe("pick"); PICK2 = pickaxe("pick2")
PUFF = puffs(8); STARS = [star(f"sp{i}", ("#ffd84a", "#fff3b0")[i % 2]) for i in range(10)]
CHIPS = [boulder(f"chp{i}", 0, 0, (.026, .022, .020), i, (RK + [NUG, NUG])[i % 8], "noline") for i in range(12)]
def cog(name, r):
    bm = bmesh.new(); n = 9; o = []
    for i in range(n * 4): a = math.tau * i / (n * 4); q = r if i % 4 in (0, 1) else r * .72; o.append((q * math.cos(a), q * math.sin(a)))
    f_, b_ = [bm.verts.new((x, -.006, z)) for x, z in o], [bm.verts.new((x, .006, z)) for x, z in o]; c1, c2 = bm.verts.new((0, -.006, 0)), bm.verts.new((0, .006, 0)); N = len(o)
    for i in range(N): j = (i + 1) % N; bm.faces.new((f_[i], b_[i], b_[j], f_[j])); bm.faces.new((c1, f_[i], f_[j])); bm.faces.new((c2, b_[j], b_[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); g = T.mesh_obj(name, bm, GOLD, "noline", smooth=False); _hull(g, .005, taper=0); h = _cyl(name + "h", r * .28, .016, (0, 0, 0), INKM, (math.pi / 2, 0, 0)); h.parent = g; return g
COGS = [cog(f"cog{i}", (.044, .032, .038, .026, .030)[i]) for i in range(5)]
def coil(name, r=.022, L=.12, turns=5):
    root = _em(name); p = [V((r * math.cos(t), r * math.sin(t), L * t / (turns * math.tau))) for t in np.linspace(0, turns * math.tau, 46)]
    for i, (a, b) in enumerate(zip(p, p[1:])): o = rod(f"{name}{i}", a, b, .0052, IRONP, c="noline"); o.parent = root; _hull(o, .0024, taper=0)
    return root
SPR = coil("spr"); DSP = coil("dsp", .021, .13, 5); DCG = cog("dcg", .030); DCG.parent = DSP; [q.data.materials.__setitem__(0, COPPER) for q in DSP.children if q.type == "MESH" and q is not DCG]; DCG.location = (.0, 0, .155); DCG.rotation_euler = (0, 0, 0)     # DSP dangles out of the broken watch

# ================================================================ close-up: life-size jeans on the same red-shirted miner
JX, JY, JZ = .10, .10, 1.0
JN, JP = jeans("jn", 1.0, tiny=False); b3_ = bmesh.new(); b3_.from_mesh(bpy.data.objects["jn_body"].data); JB = BVHTree.FromBMesh(b3_); b3_.free()
def jf(x, z): h = JB.ray_cast(V((x, -1, min(z, -.012))), V((0, 1, 0)))[0]; return h.y if h else -.02
MACRO = [JN]
SHM = soft("mc_shirt", "#e2403a", shade=(.58, .60, .72), lo=0, hi=1.5)
def macro():
    q = lambda o, ol=.006: (setattr(o, "parent", JN), ol and _hull(o, ol, taper=0))
    q(loft("mc_sh", [(0, .0, .205, .098), (0, .05, .222, .108), (0, .12, .240, .118), (0, .30, .262, .128), (0, .55, .275, .132)], SHM)); q(loft("mc_blt", [(0, -.024, .2385, .1205), (0, .034, .2325, .1155)], soft("mc_belt", "#6a3a22", shade=(.5, .42, .6), lo=0, hi=1.2, gloss=.3)), .005)
    for z in (-.017, .027): q(loft(f"mc_bs{z}", [(0, z - .0012, .2392, .1212), (0, z + .0012, .2389, .1209)], STITCH, caps=False), 0)
    fy = -.121
    for a, b in (((.092, .012, .010), (0, fy - .005, .034)), ((.092, .012, .010), (0, fy - .005, -.024)), ((.012, .012, .066), (-.040, fy - .005, .005)), ((.012, .012, .066), (.040, fy - .005, .005)), ((.050, .010, .008), (.016, fy - .012, .005))): o = T.mesh_obj("mc_bk", T.bm_box(*a), GOLD, "noline", smooth=False); o.location = b; q(o, .003)
    for x in (-.115, .115, -.205, .205): y = -.1215 * math.sqrt(1 - (x / .2395) ** 2); o = T.mesh_obj(f"mc_lp{x}", T.bm_box(.020, .009, .078), DENIM2, "noline", smooth=False); o.location = (x, y - .003, .004); o.rotation_euler = (0, 0, math.atan2(x / .2395 ** 2, -y / .1215 ** 2)); q(o, .003)
    for z in (.10, .20, .30): o = T.mesh_obj("mc_bt", T.bm_cyl(.011, .008, 16), T.toon("mc_btn", "#fff0d2"), "noline"); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, -.118 - .012 * min(1, z / .3), z); q(o, .003)
    o = T.mesh_obj("mc_pl", T.bm_box(.0035, .004, .5), INKM, "noline"); o.location = (.030, -.119, .29); o.rotation_euler = (.035, 0, 0); q(o, 0)
def dense(p, n=5): return [tuple(V((*a, 0)).lerp(V((*b, 0)), q / n)[:2]) for a, b in zip(p, p[1:]) for q in range(n)] + [p[-1]]
def seams():
    """the seams of the shared jeans again, with finer steps so that they lie on the cloth even this close"""
    m_ = [(.098, -.030), (.101, -.048), (.106, -.066), (.116, -.081), (.130, -.093), (.148, -.102), (.170, -.108), (.205, -.111), (.236, -.111)]; P_ = []
    for s in (-1, 1):
        P_ += line(f"mc_pk{s}", dense([(s * x, z) for x, z in m_], 4), jf, .0022, .0030, INKM)
        for g in (.010, .018): P_ += line(f"mc_ps{s}{g}", dense([(s * (x - g * .8), z - g) for x, z in m_[:-1]], 4), jf, .0030, .0015, STITCH)
    P_ += line("mc_fl", dense([(0, -.03), (0, -.255)], 24), jf, .0022, .0024, INKM) + line("mc_fs", dense([(.036, -.03), (.036, -.15), (.026, -.19), (.004, -.215)], 8), jf, .0030, .0018, STITCH)
    for o in P_: o.parent = JN
macro(); seams()
TP = [(-.206, -.122, -.044), (-.205, -.123, -.066), (-.203, -.124, -.090), (-.200, -.126, -.112), (-.196, -.129, -.128)]
WZ = -.0655; MT = Pocket("mc_tiny", jf, TP, DENIM2, st=.0018, ink=.0026, n=30, fit=(-.164, -.316, WZ, .034, jf(-.164, WZ) - .0125 - .034 * .30, 0), pad=.004); MT.o.parent = JN
for q_, x_ in enumerate((-.202, -.126)): o_ = _cyl(f"mc_tr{q_}", .0075, .009, (x_, jf(x_, -.05) - .008, -.050), COPPER, (math.pi / 2, 0, .5)); o_.parent = JN; _hull(o_, .002, taper=0)
hk_ = torus("mc_hk", .012, .0035, (-.062, -.1255, -.020), (math.pi / 2, 0, 0), GOLD, c="noline", seg=18, rs=8); hk_.parent = JN; _hull(hk_, .002, taper=0)
WM = watch("wm", .034); CM = Chain("cm", 26, .0052)
MH = T.mesh_obj("mc_hand", T.bm_sphere(.028, 24, 16), INKM, "noline"); MA1 = T.mesh_obj("mc_a1", T.bm_cyl(1, 1, 14), INKM, "noline"); MA2 = T.mesh_obj("mc_a2", T.bm_cyl(1, 1, 14), INKM, "noline"); MEL = T.mesh_obj("mc_el", T.bm_sphere(.0145, 14, 10), INKM, "noline")
MACRO += [WM, MH, MA1, MA2, MEL, *CM.o]
MEN = [A.ch.root, B2.ch.root, MA.w, MBB.w, WX, WT, PICK, PICK2, SPR, DSP, *COGS, *MA.c1.o, *MA.c2.o, *MBB.c1.o, *MBB.c2.o]

# ================================================================ small effects
def burst(p, f, f0, r=.20, n=9, k=.060, seed=0, j0=0, cnt=6):
    u = (f - f0 + 1) / n
    if not 0 < u < 1: return
    for i in range(cnt):
        a = math.tau * i / cnt + seed + .3; s = STARS[(i + j0) % 10]; d = CAMR @ V((math.cos(a), math.sin(a), 0)); s.location = V(p) + d * r * (.35 + .75 * eo(u, 3)) + CAMR @ V((0, 0, .10)); q = k * (1 - u) ** .7 * (1.25 if i % 2 else .8); s.scale = (q,) * 3; s.rotation_euler = (CAMR @ Matrix.Rotation(-math.pi / 2, 3, "X") @ Matrix.Rotation(u + i, 3, "Y")).to_euler()
def twinkle(i, p, f, f0, k=.03, n=12):
    u = (f - f0) / n
    if 0 < u < 1: s = STARS[i]; q = k * math.sin(math.pi * u); s.scale = (q,) * 3; s.location = V(p); s.rotation_euler = (CAMR @ Matrix.Rotation(-math.pi / 2, 3, "X") @ Matrix.Rotation(.7 * u, 3, "Y")).to_euler()
def chips(f, f0):
    t = f - f0
    if not 0 <= t < 22: return
    for i, o in enumerate(CHIPS):
        r = random.Random(i + f0); a = r.uniform(0, math.tau); v = V((math.cos(a) * r.uniform(.008, .022), math.sin(a) * r.uniform(.006, .016) - .004, r.uniform(.030, .060))); p = TIP + V((0, 0, .02)) + v * t - V((0, 0, .0036)) * t * t
        if p.z > .02: o.location = p; o.rotation_euler = (t * .4 + i, t * .3, i)
        else: o.location = (p.x, p.y, .015)
        k = 1 - ss((t - 15) / 6); o.scale = (k,) * 3
CAMR = Matrix.Identity(3)
def off():
    for o in (*STARS, *PUFF): o.scale = (0,) * 3
    for o in CHIPS: o.scale = (0,) * 3
    for o in (*COGS, SPR, DSP, WX, WT, PICK, PICK2): o.location = (0, 0, -20)

# ================================================================ acting
def put_pick(o, a, p):
    """p = pose tuple in the space of a; returns world grip points (left low, right high)"""
    g, d, z = swing_at(p); R = Matrix.Rotation(a.yaw, 3, "Z"); w = wp(a, g); hold(o, w, R @ d, w + R @ z); return w, w + R @ d * .135
STANCE = ((.13, -.09, 0), (-.13, .08, 0))
def pocketed(m, f, up=0, D=1.0):
    m.big.bulge(D); r = m.in_pocket(m.w, .066, up); hang(m.c1, m.belt(), r, .26); [setattr(o, "location", (0, 0, -20)) for o in m.c2.o]
def dangle(m, f, hw, seed, u=1.0, L2=.075):
    """watch hanging from the hand hw on a short end of chain; the long end goes to the belt"""
    r = .066; a, b = .13 * math.sin(f * .17 + seed) * u, .05 * math.sin(f * .13 + seed * 2) * u; up = V((math.sin(a), math.sin(b), 1)).normalized(); top = hw - up * L2; c = top - up * 1.52 * r; face_to(m.w, c, cam.location, up); m.c2.hang(hw, top + up * .008, 0); hang(m.c1, m.belt(), hw, .50); return c
def lean_pick(o, x, y, z=.735): o.rotation_euler = Matrix(((1, 0, 0), (0, 0, 1), (0, -1, 0))).to_euler(); o.location = (x, y, z)   # head on the ground, handle up
AP, BP = (-.33, .02), (.33, .02)
BW = Walk([(1.05, 1.30), (.62, .42), BP], F0 - 22, 119)
def shot_wide(f):
    A.at(*AP, 14); MA.big.bulge(1); wv = ss((f - 91) / 7) * (1 - ss((f - 107) / 7)); hl = mix(V((.25, -.17, .735)), V((.30, -.07, 1.17 + .03 * math.sin(f * .55))), wv, .02)
    lean_pick(PICK, *wp(A, (-.27, -.15, 0))[:2]); hr = wp(A, (-.27, -.15, .80))
    A.pose(f, "smile" if f < 95 else "grin" if f < 130 else "smile", armR=hr, armL=hl if wv > 0 else (.20, -.05, .56), look=1, head_yaw=.18, head_tilt=.05 * math.sin(f * .1), bob=.012 * abs(math.sin(f * .28)) * wv); grip(A, f, R=hr); pocketed(MA, f)
    wb = ss((f - 90) / 7) * (1 - ss((f - 106) / 7)); k = dict(armR=tuple(mix((-.175, 0, .55), (-.33, -.10, 1.10 + .05 * math.sin(f * .6)), wb))) if wb > 0 else {}
    BW.go(B2, f, yaw_end=-14, expr="grin" if f < 126 else "smile", look=-1 if f > 112 else 0, **k); pocketed(MBB, f)
def wrist(f, t0, side):
    """looks for a watch on the left wrist, taps the bare arm, then shrugs: (armL, armR, amount looking down)"""
    u = ss((f - t0) / 9); s = ss((f - 174 - side) / 7); L0, R0 = V((.20, -.05, .56)), V((-.20, -.05, .56)); L1 = V((-.055, -.30, .90)); tap = .022 * max(0, math.sin((f - t0) * .62)) if t0 + 10 < f < 176 else 0; R1 = V((.055, -.325, .945 + tap))
    L, R = mix(L0, L1, u, .03), mix(R0, R1, ss((f - t0 - 4) / 9), .03); LS, RS = V((.34, -.15, .93)), V((-.30, -.20, .93)); return mix(L, LS, s), mix(R, RS, s), u * (1 - s), s
def shot_wrist(f):
    A.at(*AP, 12); B2.at(*BP, -12)
    L, R, d, s = wrist(f, 141, 0); hb = B2; B2.pose(f, "smile" if f < 146 else "confused" if f < 174 else "neutral", armL=tuple(L), armR=tuple(R), look=-1 if d > .5 else 0, head_nod=.24 * d, head_tilt=-.05 * d + .16 * s, head_yaw=-.06 * d, bob=.020 * s * (1 - .4 * ss((f - 184) / 8)), poles=dict(L=(.5, -.05, -.25), R=(-.5, .0, -.1)))
    L, R, d, s = wrist(f, 151, 4); L = mix(L, V((.20, -.05, .60)), s) if s else L; A.pose(f, "smile" if f < 150 else "skeptical" if f < 178 else "smug", armL=tuple(L), armR=tuple(R), look=1 if f < 150 else 0, head_nod=.24 * d, head_tilt=.04 * d - .14 * s, head_yaw=.16 * (1 - ss((f - 148) / 8)), bob=.018 * s * (1 - .4 * ss((f - 188) / 6)), poles=dict(L=(.5, -.05, -.25), R=(-.5, .0, -.1)))
    pocketed(MA, f); pocketed(MBB, f); lean_pick(PICK, -.86, .45)
def pull(m, f, t0, hx, hz, yaw, x, y, seed, ex, side="R", **kw):
    """hand to the pocket, lifts the watch out by its chain and lets it swing"""
    a = m.a; a.at(x, y, yaw); g = ss((f - t0) / 7); u = ss((f - t0 - 8) / 12); a.pose(f, ex, **kw); m.big.bulge(lerp(1, .15, ss((f - t0 - 9) / 6))); r0 = m.in_pocket(m.w, .066)
    arm = "arm" + side; h0 = mix(wp(a, ((.20 if side == "L" else -.20), -.05, .56)), r0 + V((0, 0, .012)), g, .03); h1 = wp(a, (hx, -.33, hz + .008 * math.sin(f * .2 + seed))); hw = mix(h0, h1, u, .02); a.pose(f, ex, **{arm: hw}, **kw); hw2 = a.ch.hand_world(side)
    if u <= 0: pocketed(m, f)
    else:
        L2 = lerp(.0, .075, u); c = dangle(m, f, hw2, seed, u, max(.012, L2))
    return hw2
def shot_chain(f):
    nod = .05 * math.sin(f * .2); pull(MA, f, 188, .15, .98, 14, -.40, .02, 0, "smile" if f < 206 else "grin", look=1, head_yaw=.10, head_tilt=.05 * math.sin(f * .12), armR=(-.20, -.05, .56), side="L", head_nod=.03 + nod)
    pull(MBB, f, 194, -.19, .965, -12, .38, .02, 2.2, "smile" if f < 212 else "happy", look=-1, head_yaw=-.16, head_tilt=-.05 * math.sin(f * .11), armL=(.20, -.05, .56), head_nod=.05)
    lean_pick(PICK, -.86, .45)
def show_new(on):
    hide([TINY.o, *TRV], not on); hide([MA.big.o], on)
def cart_mate(f, ex, L=None, R=None, bob=0, x=-.12, y=1.35, yaw=30, **k):
    B2.at(x, y, yaw); B2.pose(f, ex, armL=L or (.20, -.05, .56), armR=R or (-.20, -.05, .56), bob=bob, look=1, **k); pocketed(MBB, f)
def shot_put(f):
    A.at(*HERO); hx = V((-.17, -.31, .97)); lk = ss((f - 238) / 13); A.pose(f, "smile", legs=STANCE); MA.big.bulge(k1(f, (240, .15), (244, 1.2), (250, 1.2), (256, 1))); r0 = MA.in_pocket(MA.w, .066); g = ss((f - 253) / 7)
    if f < 257:                                                                 # lowers the watch into the big pocket, left hand keeps the pick
        up = 0 if f >= 251 else 1; pat = .018 * abs(math.sin((f - 251) * 1.0)) if f > 251 else 0; ps = dict(legs=STANCE, armL=(.24, -.20, .80), look=0, head_nod=.18, head_yaw=-.22, lean=.02); A.pose(f, "smug" if f > 249 else "smile", **ps); r = MA.in_pocket(MA.w, .066)
        if up:                                                                  # chest height, over the mouth, straight down
            RA = A.ch.root.matrix_world.to_3x3(); m2 = MA.w.matrix_world.copy(); m1 = Matrix.Translation(RA @ V((-.02, -.03, .125))) @ m2; hc = wp(A, (-.15, -.33, .86)); face_to(MA.w, hc, cam.location); bpy.context.view_layer.update(); m0 = MA.w.matrix_world.copy()
            mw_ = m0.lerp(m1, ss((f - 236) / 8)) if f < 244 else m1.lerp(m2, ss((f - 243.5) / 7)); MA.w.matrix_world = mw_; r = mw_ @ V((0, 0, 1.58 * .066))
        h = mix(r + V((0, 0, .016 + pat)), wp(A, (-.02, -.30, .80)), g); A.pose(f, "smug" if f > 249 else "smile", armR=h, **ps); hang(MA.c1, MA.belt(), r, max(.27, (r - MA.belt()).length * 1.10)); hide(MA.c2.o)
        lean_pick(PICK, *wp(A, (.24, -.20, 0))[:2], .74); grip(A, f, R=h, L=wp(A, (.24, -.20, .80)))
    else:
        p = pose_seq(f, ((259, "low", 0), (268, "up", 0), (270, "up", 0), (HIT1, "hit", 0), (HIT1 + 2, "hit", 0), (CUT5, "out", 0)))
        if f < 262:                                                             # picks it up: turns from head-down to ready
            u = ss((f - 256) / 6); q = SW["low"]; p = (lerp(.20, q[0], u), lerp(-.21, q[1], u), lerp(.76, q[2], u), lerp(-88, q[3], u), 1.3 * math.sin(math.pi * u), lerp(.02, q[5], u), 0)
        hl, hr = put_pick(PICK, A, p); hr = mix(wp(A, (-.02, -.30, .80)), hr, ss((f - 255) / 6)); A.pose(f, "smile" if f < 264 else "angry" if f < HIT1 + 1 else "grin", armL=hl, armR=hr, legs=STANCE, lean=p[5], bob=p[6], head_nod=.10, look=1); grip(A, f, L=hl, R=hr); pocketed(MA, f, .006 * abs(math.sin(f)) if HIT1 <= f < HIT1 + 6 else 0)
    chips(f, HIT1); burst(TIP + V((0, 0, .03)), f, HIT1, .20, 8, .055); pose_puffs(PUFF, TIP + V((0, -.05, .02)), .16, (f - HIT1) / 16 if f >= HIT1 else 0, .05)
    cart_mate(f, "smile" if f < HIT1 else "grin", x=1.42, y=1.75, yaw=-32)
def shot_crunch(f):
    A.at(*HERO); t = f - HIT2; C5 = CUT5
    if f < HIT2:
        g = ss((f - 303) / 7); p = pose_seq(f, ((C5, "sho", 0), (303, "sho", 0), (315, "up", 0), (319, "up", 0), (HIT2, "hit", 0))); hl, hr = put_pick(PICK, A, p)
        MA.big.bulge(1); A.pose(f, "smug", legs=STANCE, lean=p[5], bob=p[6]); r = MA.in_pocket(MA.w, .066); pat = .022 * abs(math.sin((f - 291) * .55)) if 290 < f < 303 else 0
        top = mix(hr, r + V((0, 0, .018 + pat)), ss((f - C5 + 3) / 8), .02); h = mix(top, hr, g, .03)
        ps = dict(armL=hl, armR=h, legs=STANCE, lean=p[5], bob=p[6]); A.pose(f, "smug" if f < 306 else "smile" if f < 314 else "angry", look=0, head_nod=.10 * (1 - g), head_tilt=.07 * math.sin((f - 287) * .28) * (1 - g), head_yaw=.10 * (1 - g), **ps); grip(A, f, L=hl, **({"R": hr} if f > 311 else {})); pocketed(MA, f)
        for i, dz in enumerate((.03, .09)): twinkle(i, A.ch.torso.matrix_world @ (Matrix.Rotation(D2(MA.AZB), 3, "Z") @ V(((-.055, .05)[i], -.20, ZT - .03 + dz))), f, 295 + 5 * i, .05, 11)
        hide(MA.w.children, False)
    else:                                                                       # the pick stays stuck in the rock; he folds over the pocket, then finds the wreck
        hl, _ = put_pick(PICK, A, SW["hit"]); st = ss((t - 5) / 7); sh = .012 * math.sin(t * 2.6) * max(0, 1 - t / 8); ln, bb = lerp(.62, .04, st), lerp(-.12, 0, st)
        ex = "pained" if t < 6 else "shock" if t < 18 else "worried"; q = dict(armL=hl, legs=STANCE, lean=ln, bob=bb + sh)
        MA.big.bulge(k1(f, (HIT2, 1.1), (HIT2 + 1, .5), (HIT2 + 3, 1), (334, 1), (341, .1))); A.pose(f, ex, **q); r0 = MA.in_pocket(WX, .080, -.022, .25); g = ss((t - 2) / 5); u = ss((t - 8) / 8)
        h0 = mix(wp(A, (-.03, -.34, .66)), r0 + V((0, 0, .02)), g); h1 = wp(A, (-.19, -.33, .955)); hw = mix(h0, h1, u, .02); A.pose(f, ex, armR=hw, look=0, head_nod=.12 * u, head_yaw=-.20 * u, head_tilt=.10 * ss((t - 16) / 6), **q); hw = A.ch.hand_world("R")
        if u > 0:
            wob = .20 * math.sin(t * .75) * math.exp(-max(0, t - 12) * .10); upv = (V((0, 0, 1)) + CAMR @ V((wob + .10, 0, 0))).normalized(); c0 = hw - upv * (1.50 * .080); m0 = WX.matrix_world.copy(); face_to(WX, c0, cam.location, upv)
            if u < .35: WX.matrix_world = m0.lerp(WX.matrix_world, u / .35); hw_ = WX.matrix_world @ V((0, 0, 1.5 * .080))
            hang(MA.c1, MA.belt(), WX.matrix_world @ V((0, 0, 1.58 * .080)), .46); bn = math.sin(t * .9) * math.exp(-max(0, t - 14) * .07); e_ = ss((t - 9) / 5); DSP.location = WX.matrix_world @ V((.030, -.018, -.040)); dv = CAMR @ V((.22 + .25 * bn, -1, .22)); DSP.rotation_euler = dv.to_track_quat("Z", "Y").to_euler(); DSP.scale = (max(.01, e_),) * 2 + (max(.01, e_) * (1 + .32 * bn),)
        else: hang(MA.c1, MA.belt(), r0, .26)
        hide(MA.c2.o); MA.w.location = (0, 0, -20); pk = PKT
        for i, o in enumerate(COGS):
            v = CAMR @ V((-.026 + .013 * i, .024 + .009 * (i * 2 % 3), .010)); p_ = pk + v * t * 1.3 - V((0, 0, .0030)) * t * t
            if p_.z > .03: o.location = p_; o.rotation_euler = ((CAMR @ Matrix.Rotation(-math.pi / 2, 3, "X")).to_euler().x, t * .35 + i, D2(30))
            else: o.location = (p_.x, p_.y, .02); o.rotation_euler = (math.pi / 2, 0, i)
        p_ = pk + (CAMR @ V((-.020, .040, .012))) * t * 1.2 - V((0, 0, .0030)) * t * t; SPR.location = p_ if p_.z > .03 else (p_.x, p_.y, .03); SPR.rotation_euler = (t * .3, t * .22, 0); SPR.scale = (1, 1, 1 + .5 * math.sin(t * 1.3) * math.exp(-t * .1))
        burst(pk, f, HIT2, .27, 11, .078, .55, 0, 10); chips(f, HIT2); pose_puffs(PUFF, TIP + V((0, -.05, .02)), .13, t / 14, .05)
    B2.at(0, 0, 0, -20); B2.pose(f); pocketed(MBB, f)
A.at(*HERO); A.pose(HIT2, "pained", legs=STANCE, lean=.60, bob=-.11); PKT = A.ch.torso.matrix_world @ (Matrix.Rotation(D2(MA.AZB), 3, "Z") @ V((0, -.17, ZT - .05)))
def shot_macro(f):
    JN.location = (JX, JY, JZ + .0015 * math.sin(f * .08)); b = JN.location.copy(); w = lambda p: b + V(p); xt = -.164
    fy = lambda z: jf(xt, z); zc = k1(f, (352, .20), (366, .075), (393, .068), (SLIDE, -.004), (SNUG - 4, -.054), (SNUG - 2, -.054), (SNUG, WZ)); sw = .10 * math.sin(f * .21) * (1 - ss((f - 392) / 10)); ins = ss((.02 - zc) / .05)
    n_ = V((-.30, -.95, 0)).normalized(); outp = lerp(.052, .0125, ss((.022 - zc) / .060)); y = -.118 if zc > -.012 else fy(zc); y = lerp(-.120, fy(min(zc, -.02)), ss((.012 - zc) / .05)); p = w((xt, 0, zc)); p.y = b.y + y - outp
    tilt = .30 * ss((.05 - zc) / .04) * (1 - ss((-.020 - zc) / .045)); up = V((math.sin(sw), -math.sin(tilt), math.cos(tilt))).normalized(); face_to(WM, p, p + n_, up)
    MT.bulge(k1(f, (SLIDE - 16, .0), (SLIDE - 2, 1.45), (SNUG - 2, 1.35), (SNUG, 1), (SNUG + 3, 1.12), (SNUG + 6, 1)))
    ring = p + up * 1.55 * .034; CM.hang(w((-.062, -.129, -.031)), ring, lerp(.055, .042, ins))
    hd = ring + up * .012 + V((0, -.006, 0)); away = ss((f - SNUG - 3) / 9); hd = hd + V((-.13, -.05, .16)) * away; MH.location = hd
    sh = w((-.36, -.02, .46 + .3 * (1 - ss((f - 350) / 14)))); el = (sh + hd) / 2 + V((-.12, -.05, .0)); T.stick(MA1, sh, el, .0145); T.stick(MA2, el, hd, .0145); MEL.location = el
    if f < 392:
        for i, x_ in enumerate((-.205, -.126, -.165)): twinkle(i, w((x_, jf(x_, -.05) - .03, (-.046, -.046, -.120)[i])), f, 371 + 5 * i, .022, 12)
    if f >= SNUG - 1: burst(p + V((0, -.03, .03)), f, SNUG, .085, 11, .017, .4, 0, 8)
def shot_safe(f):
    A.at(*HERO); show_new(True); p = pose_seq(f, ((CUT7, "up", 0), (446, "up", 0), (HIT3, "hit", 0), (HIT3 + 2, "hit", 0), (463, "up", 0), (465, "up", 0), (HIT4, "hit", 0), (HIT4 + 2, "hit", 0), (476, "side", 0), (483, "end", 0)))
    hl, hr = put_pick(PICK, A, p); g = ss((f - 473) / 7); hop = 0; ex = "happy" if f < HIT4 + 2 else "laugh" if f < 480 else "grin"; q = dict(legs=STANCE, lean=p[5], bob=p[6]); A.pose(f, ex, **q); r = tiny_watch(); pt = A.ch.torso.matrix_world @ (Matrix.Rotation(D2(Miner.AZT), 3, "Z") @ V((-.115 + .018 * math.sin((f - 480) * .7), ft_(0, TZ) - .045, TZ - .02))); h = mix(hr, pt, g, .03)
    A.pose(f, ex, armL=hl, armR=h, look=0 if f > 472 else 1, head_nod=.06, head_yaw=.0, **q); grip(A, f, L=hl, **({"R": hr} if f < 473 else {})); r = tiny_watch(); hang(MA.c1, MA.belt(), r, .19); hide(MA.c2.o); MA.w.location = (0, 0, -20)
    for h_ in (HIT3, HIT4): chips(f, h_) if h_ <= f < h_ + 14 else None; burst(TIP + V((0, 0, .03)), f, h_, .20, 8, .055); (pose_puffs(PUFF, TIP + V((0, -.05, .02)), .15, (f - h_) / 14, .05) if h_ <= f < h_ + 14 else None)
    for i in range(2): twinkle(i, r + V((.03 - .07 * i, -.06, .02 + .02 * i)), f, 474 + 5 * i, .045, 11)
    c = .06 * abs(math.sin(f * .5)); cart_mate(f, "happy" if f % 40 < 30 else "grin", L=(.03 + c, -.28, .86), R=(-.03 - c, -.28, .84), bob=.02 * abs(math.sin(f * .3)), x=.50, y=1.50, yaw=8)

# ================================================================ camera
HA = lambda: V((-.0, .0, 1.05)); HH = V((HERO[0], HERO[1], .95))
CAMS = [(F0, 0, CUT2, (.88, -3.50, 1.56), (.02, .3, .96), 47, (.50, -3.05, 1.45), (.0, .2, .93), 47, 0, 3.4, HA, .1),
        (CUT2, 0, CUT3, (.42, -2.80, 1.36), (.02, .0, .90), 47, (.16, -2.62, 1.30), (.02, .0, .90), 47, 0, 3.0, HA, .1),
        (CUT3, 0, CUT4, (-1.10, -2.50, 1.22), (-.03, .02, .90), 47, (-.80, -2.42, 1.16), (-.03, .02, .90), 47, 0, 3.0, HA, .1),
        (CUT4, 0, CUT5, (.48, -2.34, 1.36), (.68, .2, .86), 47, (.78, -2.12, 1.28), (.80, .2, .84), 47, 0, 3.2, HH, .1),
        (CUT5, 0, CUT6, (1.78, -1.72, .98), (.62, .22, .85), 47, (1.46, -1.70, 1.04), (.58, .22, .87), 45, 0, 3.0, HH, .1),
        (CUT6, 0, CUT7, (-.42, -1.32, 1.10), (JX - .13, JY, JZ - .02), 28, (-.30, -1.22, 1.06), (JX - .15, JY, JZ - .072), 20, 0, 2.2, V((JX - .16, JY - .1, JZ - .07)), .15),
        (CUT7, 0, F1, (1.32, -1.62, 1.00), (.55, .20, .88), 44, (1.56, -1.95, 1.18), (.64, .22, .86), 45, 0, 3.2, HH, .25)]
KICKS += [(HIT1, .7), (HIT2, 1.3), (HIT3, .5), (HIT4, .6), (SNUG, .15)]
def anim(f):
    global CAMR
    cams(f, CAMS); CAMR = cam.matrix_world.to_3x3().normalized(); off(); mac = CUT6 <= f < CUT7
    hide(MEN, mac); hide(MACRO, not mac)
    if not mac:
        show_new(f >= CUT7); hide(MA.old + MBB.old)
    if f < CUT2: shot_wide(f)
    elif f < CUT3: shot_wrist(f)
    elif f < CUT4: shot_chain(f)
    elif f < CUT5: shot_put(f)
    elif f < CUT6: shot_crunch(f)
    elif mac: shot_macro(f)
    else: shot_safe(f)
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects))
    run(anim, soft={MT.o, TINY.o, MA.big.o, MBB.big.o})
