# The World's Fair of 1904. 547-857 "At the 1904 World's Fair, one box cost 25 cents. That was half the price of getting into the whole fair. Too expensive? Nope! They sold more than 65,000 boxes."
# Starts behind a big pink floss, ends in one. No real fair signs: the only writing is "Fairy Floss 25c".
import os, sys; os.environ["BLIGHT"] = "day"
from ckit import *; from ckit import _em, _hull, _cyl, _solid
BOX, COIN, HALF, C1, C2, MAN, LOOK, TOO, NOPE, FLY, PINK = 609, 625, 672, 689, 700, 716, 735, 741, 767, 800, 845
CR = mk("fa_cr", "#fff4dc", shade=(.78, .68, .88)); CR2 = mk("fa_cr2", "#ffe6c0", shade=(.78, .64, .82)); GLD = mk("fa_gd", "#ffbf38", shade=(.80, .54, .50), gloss=.6); WND = mk("fa_wn", "#8f6fc0", shade=(.7, .6, .84)); DOM = mk("fa_dm", "#4fc3b6", shade=(.56, .58, .82), gloss=.3)
WD = mk("fa_wd", "#c9713a", shade=(.60, .44, .62)); TEAL = mk("fa_tl", "#2fb0a8", shade=(.54, .54, .80)); PUR = mk("fa_pu", "#8a5bd8", shade=(.60, .50, .80)); REDD = mk("fa_rd", "#ef4358", shade=(.64, .46, .70)); BLU = mk("fa_bl", "#3f8ff0", shade=(.56, .54, .84)); YEL = mk("fa_yl", "#ffcf3f", shade=(.82, .60, .56)); ORG = mk("fa_or", "#ff8a3f", shade=(.74, .50, .60)); PNK = mk("fa_pk", "#ff86b4", shade=(.76, .54, .80)); COLS = [REDD, YEL, BLU, PNK, TEAL, ORG, PUR]
# ---------------- sky, ground
skyboard("fasky", 46, 90, 46, 15, ("#1f7fe8", "#5cb4ff", "#c4ecff"), [(.16, .30, .9), (.52, .16, .7), (.80, .36, 1.0), (.36, .48, .6), (.64, .52, .55)])
def pv(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#efb98c"); n = 6
    for j in range(n):
        for i in range(n + 1): x = (i - (j % 2) * .5) * w / n; d.rounded_rectangle((x + 6, j * h / n + 6, x + w / n - 6, (j + 1) * h / n - 6), 16, fill=("#ffdcae", "#ffd3a2", "#ffe4bc", "#fbcba0")[(i % n * 2 + j * 3) % 4])
def gr(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#7fd05a"); R = random.Random(2); [d.ellipse((x, y, x + r, y + r * .6), fill=c) for x, y, r, c in [(R.uniform(0, w), R.uniform(0, h), R.uniform(30, 90), R.choice(("#8bdb62", "#74c552"))) for _ in range(60)]]
o = T.box("fagr", (90, 70, .1), (0, 20, -.07), T.toon("fa_gr", "#ffffff", tex=tex("cc_fagr", (512, 512), gr), shadow=SH), c="noline"); T.uv_box(o, 3.)
o = T.box("fapv", (13, 30, .1), (0, 1.0, -.05), T.toon("fa_pv", "#ffffff", tex=tex("cc_fapv", (768, 768), pv), shadow=SH), c="noline"); T.uv_box(o, 2.4)
for s in (-1, 1): ib(f"fk{s}", .24, 30, .16, (s * 6.55, 1.0, .02), CR, .03, .012)
# ---------------- the white palace
PY = 21
ib("p0", 20, 5, .5, (0, PY, .25), CR2, .03, .03); ib("p01", 7, 2, .28, (0, PY - 3.2, .14), CR2, .03, .025); ib("p1", 18, 4, 4.4, (0, PY + .3, 2.7), CR, .03, .035); ib("p2", 18.8, 4.6, .42, (0, PY + .3, 5.05), CR2, .05, .03); ib("p3", 7.2, 5.0, 6.2, (0, PY - .2, 3.5), CR, .03, .035); ib("p4", 7.9, 5.6, .45, (0, PY - .2, 6.7), CR2, .05, .03)
def pil(xs, y, z0, z1, r): return [b for x in xs for b in (_pc(x, y, z0, z1, r),)]
def _pc(x, y, z0, z1, r): b = bmesh.new(); bmesh.ops.create_cone(b, cap_ends=True, segments=18, radius1=r, radius2=r * .88, depth=z1 - z0); b.transform(Matrix.Translation((x, y, (z0 + z1) / 2))); return b
o = merged("pcol", pil([-8.4, -7.0, -5.6, -4.25, 4.25, 5.6, 7.0, 8.4], PY - 1.95, .4, 4.95, .27) + pil([-3.2, -1.75, 1.75, 3.2], PY - 2.95, .4, 6.55, .32), CR); _hull(o, .030, taper=0)
def arch(name, x, y, w, h, z=.5, m=WND):
    P = [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(math.pi * k / 14), h - w / 2 + w / 2 * math.sin(math.pi * k / 14)) for k in range(15)]; bm = bmesh.new(); bm.faces.new([bm.verts.new((px, 0, pz)) for px, pz in P]); o = T.mesh_obj(name, bm, m, "noline", smooth=False); _solid(o, .12); o.location = (x, y, z); _hull(o, .03, taper=0); return o
for i, x in enumerate((-7.7, -6.3, -4.93, 4.93, 6.3, 7.7)): arch(f"pa{i}", x, PY - 1.80, .78, 3.2)
arch("pam", 0, PY - 2.80, 2.4, 4.6, .5, WND); arch("pa7", -2.47, PY - 2.80, .62, 3.6); arch("pa8", 2.47, PY - 2.80, .62, 3.6)
bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((-4.0, PY - 2.9, 6.95), (4.0, PY - 2.9, 6.95), (0, PY - 2.9, 8.5))]); o = T.mesh_obj("pped", bm, CR, "noline", smooth=False); _solid(o, 1.2); _hull(o, .035, taper=0); q = star("pst", "#ffbf38"); dd = max(q.dimensions); q.scale = (.62 / dd,) * 3; q.location = (0, PY - 2.98 - .03, 7.55); [setattr(q, "location", (0, PY - 3.0, 7.55))]
def dome(name, x, y, z, r, k=1.):
    A(None, lathe(name + "a", [(0, 0), (r * 1.02, 0), (r * 1.02, r * .55), (r * 1.12, r * .58), (r * 1.12, r * .70), (0, r * .70)], CR, "noline", 48, smooth=False), .035).location = (x, y, z)
    P = [(r * math.cos(t * math.pi / 28), r * .68 + r * 1.12 * k * math.sin(t * math.pi / 28)) for t in range(14)]; A(None, lathe(name + "b", [(0, r * .68)] + P + [(0, P[-1][1])], DOM, "noline", 48, smooth=True), .035).location = (x, y, z); zt = z + P[-1][1]
    A(None, lathe(name + "c", [(0, -.1), (r * .20, -.1), (r * .20, r * .30), (r * .27, r * .33), (r * .10, r * .50), (r * .03, r * .95), (0, r * .97)], GLD, "noline", 28, smooth=False), .025).location = (x, y, zt)
_A = A
def A(p, o, ol=0): return _A(p, o, ol) or o
dome("dm", 0, PY + .4, 6.9, 2.7); dome("dl", -8.2, PY + .3, 5.2, 1.05); dome("dr", 8.2, PY + .3, 5.2, 1.05)
# ---------------- plain flags
FL = []
def flag(i, x, y, h, m, w=1.1):
    ir(f"fp{i}", (x, y, -.05), (x, y, h), .045 + .0014 * abs(y), CR, .012 + .0008 * abs(y)); T.ell(f"fb{i}", (.10,) * 3, (x, y, h), GLD, c="noline", seg=16, rings=10); F_ = Dyn(f"fg{i}", 28, [], m) if 0 else None
    nx = 10; o = Sheet(f"fs{i}", None, w, w * .6, nx, 3) if 0 else None; bm = bmesh.new(); G = [[bm.verts.new((0, 0, 0)) for _ in range(2)] for _ in range(nx + 1)]; [bm.faces.new((G[a][0], G[a + 1][0], G[a + 1][1], G[a][1])) for a in range(nx)]
    for a in range(nx + 1): [setattr(G[a][b], "co", V((w * a / nx, 0, -.35 * w + .35 * w * 2 * b * 1. * (1 - .72 * a / nx) + .35 * w * .72 * a / nx))) for b in (0, 1)]
    q = T.mesh_obj(f"fg{i}", bm, m, "noline", smooth=False); _solid(q, .03); _hull(q, .014 + .0009 * abs(y), taper=0); base = np.empty(len(q.data.vertices) * 3, "f4"); q.data.vertices.foreach_get("co", base); q.location = (x + .03, y, h - .46 * w); FL.append((q, base.reshape(-1, 3), w, i))
    for c_ in q.children: b_ = np.empty(len(c_.data.vertices) * 3, "f4"); c_.data.vertices.foreach_get("co", b_); FL.append((c_, b_.reshape(-1, 3), w, i))
def wave(f):
    for q, b, w, i in FL: c = b.copy(); u = b[:, 0] / w; c[:, 1] += .14 * w * u * np.sin(u * 5 - f * .30 + i); c[:, 2] += .05 * w * u * np.sin(u * 4 - f * .27 + i * 2); q.data.vertices.foreach_set("co", c.ravel()); q.data.update()
k = 0
for y in (6., 10., 14.):
    for s in (-1, 1): flag(k, s * 5.9 + (0 if s < 0 else -.2), y, 4.6 + .1 * y, COLS[k % 7], 1.5); k += 1
for x in (-6.2, -3.0, 3.0, 6.2): flag(k, x, PY - .6 if abs(x) > 4 else PY - 2.3, 7.4 if abs(x) > 4 else 8.8, COLS[k % 7], 1.5); k += 1
# ---------------- big wheel
WX, WY, WR = 7.0, 15.5, 3.7; WC = V((WX, WY, 5.0)); WH_ = _em("wheel"); WH_.location = WC; NC = 10; prt = []
def _rd(a, b, r, s=10): a, b = V(a), V(b); q = bmesh.new(); bmesh.ops.create_cone(q, cap_ends=True, segments=s, radius1=r, radius2=r, depth=(b - a).length); q.transform(Matrix.Translation((a + b) / 2) @ (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4()); return q
for yy in (-.45, .45):
    for i in range(40): a, b = math.tau * i / 40, math.tau * (i + 1) / 40; prt.append(_rd((WR * math.cos(a), yy, WR * math.sin(a)), (WR * math.cos(b), yy, WR * math.sin(b)), .10))
    for i in range(NC): a = math.tau * i / NC; prt.append(_rd((0, yy, 0), (WR * math.cos(a), yy, WR * math.sin(a)), .065, 8))
for i in range(NC): a = math.tau * i / NC; prt.append(_rd((WR * math.cos(a), -.5, WR * math.sin(a)), (WR * math.cos(a), .5, WR * math.sin(a)), .09, 8))
o = merged("whm", prt, PNK); o.parent = WH_; _hull(o, .030, taper=0); q = _cyl("whh", .42, 1.3, (0, 0, 0), GLD, X90); q.parent = WH_; _hull(q, .03, taper=0); CAB = []
for i in range(NC):
    e = _em(f"cab{i}"); m = COLS[i % 7]; ib(f"cba{i}", .86, .80, .46, (0, 0, -.72), m, .05, .025, e); ib(f"cbb{i}", .96, .90, .12, (0, 0, -.10), m, .03, .025, e); [ir(f"cbr{i}{s}", (s * .38, 0, -.60), (s * .38, 0, -.10), .035, CR, .014, e) for s in (-1, 1)]
    for s in (-1, 1): q = T.ell(f"cbh{i}{s}", (.15, .14, .14), (s * .17, -.05, -.34), T.toon("skinwh", "#ffffff", shadow=(.80, .78, .94)), c="noline", seg=16, rings=10); q.parent = e; _hull(q, .018, taper=0)
    CAB.append(e)
for s in (-1, 1): [ir(f"whl{s}{t}", (WX + t * 1.9, WY + s * .95, -.1), (WX, WY + s * .95, 5.0), .13, CR, .03) for t in (-1, 1)]
# ---------------- trees, lamps, tents along the way
LEAF = [T.toon(f"fa_lf{i}", "#ffffff", tex=leafpaint(f"cc_leaf{i}", c), shadow=(.56, .60, .78)) for i, c in enumerate(("#3fb45a", "#63c94a"))]
def tree(i, x, y, k): trunk(f"tk{i}", x, y, .16 * k, 1.7 * k, seed=i, ol=.016); R = random.Random(i); q = puffball(f"tf{i}", [(0, 0, 0, .95), (-.72, -.1, -.25, .62), (.74, .05, -.2, .66), (.1, -.35, .55, .66), (-.3, .1, .75, .55)], LEAF[i % 2], .020, .5); q.location = (x, y, 2.25 * k); q.scale = (k, k * .9, k); return q
TREES = [tree(i, x, y, k) for i, (x, y, k) in enumerate([(-7.6, 7.5, 1.15), (7.7, 7.2, 1.1), (-7.9, 11.5, 1.3), (-10.5, 14.5, 1.5), (-8.4, 3.6, 1.0), (8.4, 3.4, 1.05), (12.5, 13., 1.5), (-13, 9, 1.4), (12, 8, 1.3)])]
def tent(i, x, y, r, m):
    P = []; n = 12; bm = bmesh.new(); top = bm.verts.new((0, 0, 3.1)); lo = [bm.verts.new((r * 1.12 * math.cos(math.tau * a / n), r * 1.12 * math.sin(math.tau * a / n), 1.75)) for a in range(n)]; h_ = [bm.verts.new((r * 1.12 * math.cos(math.tau * a / n), r * 1.12 * math.sin(math.tau * a / n), 1.48)) for a in range(n)]
    for a in range(n): b = (a + 1) % n; q = bm.faces.new((lo[a], lo[b], top)); q.material_index = a % 2; q = bm.faces.new((h_[a], h_[b], lo[b], lo[a])); q.material_index = a % 2
    q = bm.faces.new(h_[::-1]); q.material_index = 1; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"tn{i}", bm, [m, CR], "noline", smooth=False); o.location = (x, y, 0); _hull(o, .022, taper=0); q = _cyl(f"tw{i}", r, 1.6, (x, y, .75), CR); _hull(q, .02, taper=0); arch(f"td{i}", x, y - r - .02, .7, 1.25, .0, m); T.ell(f"tb{i}", (.12,) * 3, (x, y, 3.12), GLD, c="noline", seg=16, rings=10)
tent(0, -4.6, 4.6, .95, REDD); tent(1, 4.9, 4.9, .95, BLU); tent(2, -4.7, 9.0, 1.0, YEL); tent(3, 4.4, 9.4, 1.0, PUR)
# round fountain in the middle of the way
A(None, lathe("fo1", [(0, 0), (1.5, 0), (1.5, .42), (1.62, .45), (1.62, .56), (1.34, .56), (1.34, .30), (0, .30)], CR, "noline", 56, smooth=False), .022).location = (0, 11.0, 0); A(None, lathe("fo2", [(0, .2), (.22, .2), (.16, .5), (.16, 1.0), (.62, 1.22), (.62, 1.32), (.10, 1.24), (.10, 1.7), (0, 1.75)], CR2, "noline", 36, smooth=False), .02).location = (0, 11.0, 0); q = _cyl("fow", 1.36, .03, (0, 11.0, .40), mk("fa_wa", "#6fd0ff", gloss=.7)); WJ = [Tube(f"wj{i}", 14, .035, mk("fa_wj", "#d8f4ff"), .010) for i in range(8)]
# ---------------- the ticket booth (left) and the floss stand (right), side by side
CT = .80; BX, SX = -.72, .62
def strp(a, b, n=9, top="#fff4dc"):
    def fn(d, S): w, h = S; d.rectangle((0, 0, w, h), fill=a); [d.rectangle((w * i / n, 0, w * (i + .5) / n, h), fill=b) for i in range(n)]; d.rectangle((0, 0, w, 22), fill=top); d.rectangle((0, h - 34, w, h), fill=b)
    return fn
def counter(name, x, w, a, b, n):
    q = T.box(name, (w, .46, CT - .05), (x, 0, (CT - .05) / 2), T.toon("fa_" + name, "#ffffff", tex=tex("cc_" + name, (int(900 * w), 660), strp(a, b, n)), shadow=SH), c="noline"); uvplane(q); _hull(q, .010, taper=0); [ib(f"{name}e{s}", .05, .49, CT - .06, (x + s * w / 2, 0, (CT - .06) / 2), mk("fa_ce", "#fff4dc", shade=(.76, .66, .86)), .008, .008) for s in (-1, 1)]; ib(name + "t", w + .10, .58, .06, (x, 0, CT - .03), WD, .02, .009)
counter("ctb", BX, .92, "#fff4dc", "#3f8ff0", 6); counter("cts", SX, 1.30, "#fff4dc", "#ff5f8a", 8)
for nm, x, w, m in (("b", BX, .92, BLU), ("s", SX, 1.30, REDD)):
    for s in (-1, 1): ir(f"ps{nm}{s}", (x + s * (w / 2 - .02), .30, 0), (x + s * (w / 2 - .02), .30, 2.05), .032, CR, .009); ir(f"pr{nm}{s}", (x + s * (w / 2 - .02), 1.35, 0), (x + s * (w / 2 - .02), 1.35, 2.35), .032, CR, .009)
def awn(name, x0, x1, y, z, d, dz, n, ma, mb):
    bm = bmesh.new(); w = (x1 - x0) / n
    for i in range(n):
        a, c = x0 + w * i, x0 + w * (i + 1); q = bm.faces.new([bm.verts.new(p) for p in ((a, y, z), (a, y - d, z - dz), (c, y - d, z - dz), (c, y, z))]); q.material_index = i % 2; m = 10; low = [bm.verts.new((a + w * k / m, y - d, z - dz - .07 - .06 * math.sin(math.pi * k / m))) for k in range(m + 1)]; q = bm.faces.new([bm.verts.new((a, y - d, z - dz))] + low + [bm.verts.new((c, y - d, z - dz))]); q.material_index = i % 2
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, [ma, mb], "noline", smooth=False); _solid(o, .02); _hull(o, .011, taper=0); return o
awn("awb", BX - .53, BX + .53, 1.45, 2.42, 1.75, .44, 7, BLU, CR); awn("aws", SX - .73, SX + .73, 1.45, 2.42, 1.75, .44, 10, REDD, CR)
def sgn(d, S): w, h = S; d.rounded_rectangle((0, 0, w - 1, h - 1), 60, fill="#ffbf38"); d.rounded_rectangle((20, 20, w - 21, h - 21), 48, fill="#fff6e0"); word(d, S, "Fairy Floss 25c", "#e0386a", .50, .008, .02)
q = ib("sgb", 1.08, .06, .27, (SX - .12, -.36, 2.24), GLD, .02, .011); q = pic("sgp", tex("cc_sign25", (1500, 350), sgn), 1.05, .245, (SX - .12, -.402, 2.24), em=1.0, d=.012); [ir(f"sgr{s}", (SX - .12 + s * .42, -.34, 1.90), (SX - .12 + s * .42, -.34, 2.13), .018, GLD, .006) for s in (-1, 1)]
q = star("bst", "#ffbf38"); dd = max(q.dimensions); q.scale = (.34 / dd,) * 3; q.location = (BX, -.36, 2.28); _hull(q, .06, taper=0); ir("bsr", (BX, -.33, 1.90), (BX, -.33, 2.25), .018, GLD, .006)
# goods on the stand
CBM = bakebox("fcb", c=.20); BB = [inst(f"bb{i}", CBM, k, p, yw) for i, (p, k, yw) in enumerate([((SX + .50, .03, CT + .01), 1., 10), ((SX + .51, .05, CT + .33), .95, 5)])]
MC = Machine("mcf"); MC.root.location = (SX + .34, .62, .02); CL = floss("fcl", .30, 1.2, 1., .9, 16, 5, "pink", .012, .46, 1.0, 22); CL.location = (SX + .34, .62, 1.16)
HB = inst("hb", CBM, 1.); QC = [quarter(f"q{i}", .115) for i in range(3)]; HC = [quarter(f"hc{i}", .052) for i in range(3)]
def tick(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#ffd23f"); d.rounded_rectangle((26, 26, w - 26, h - 26), 26, outline="#e2466a", width=14); d.polygon([(w / 2 + (110 if k % 2 == 0 else 46) * math.sin(k * math.pi / 5), h / 2 - (110 if k % 2 == 0 else 46) * math.cos(k * math.pi / 5)) for k in range(10)], fill="#e2466a")
TK = _em("tick"); q = ib("tkb", .30, .02, .17, (0, 0, 0), YEL, 0, .008, TK); q = pic("tkp", tex("cc_tick", (520, 300), tick), .28, .15, (0, -.017, 0), par=TK, em=1.0, d=.004)
# ---------------- people: baked friends for the queue, a few real walkers
def bakeman(i, k, expr, arms):
    a = citizen(i, f"bm{i}{k}"); a.at(0, 0, 0); a.pose(0, expr, nb=True, armL=arms[0], armR=arms[1]); me = bakee_actor(a, f"bm{i}{k}m"); return me
def bakee_actor(a, name):
    q = type("B", (), {})(); q.root = a.ch.root; bpy.context.view_layer.update(); me = bake(q, name)
    for j, m in enumerate(me.materials):
        if m and m.use_nodes and any(n.type == "TEX_IMAGE" for n in m.node_tree.nodes):
            m2 = m.copy(); me.materials[j] = m2
            for n in m2.node_tree.nodes:
                if n.type == "TEX_IMAGE" and n.image: n.image = n.image.copy() if n.image.source == "GENERATED" else n.image
    [bpy.data.objects.remove(o) for o in [*a.ch.root.children_recursive, a.ch.root]]; return me
DN = ((.18, -.03, .54), (-.18, -.03, .54)); UPP = ((.30, -.10, 1.30), (-.30, -.10, 1.30)); HLD = ((.09, -.30, .88), (-.09, -.30, .88))
PM = [bakeman(i, "a", e, p) for i, e, p in ((0, "happy", UPP), (1, "dl_joy", DN), (2, "ip_lick", UPP), (3, "bs_want", DN), (4, "gr_awe", DN), (5, "grin", UPP))]; PE = [bakeman(i, "b", "cc_munch", HLD) for i in range(6)]
# the queue's way: along the stand, back and forth towards the lens
WAY = [V(p) for p in ((.86, -.86, 0), (3.5, -.95, 0), (4.3, -1.5, 0), (3.7, -2.15, 0), (-3.3, -2.2, 0), (-4.1, -2.8, 0), (-3.4, -3.45, 0), (3.6, -3.5, 0), (6.5, -3.6, 0), (24, -3.6, 0))]; WL_ = [0]
for a, b in zip(WAY, WAY[1:]): WL_.append(WL_[-1] + (b - a).length)
def onway(s):
    s = clamp(s, 0, WL_[-1] - .01); i = max(j for j in range(len(WAY) - 1) if WL_[j] <= s); u = (s - WL_[i]) / (WL_[i + 1] - WL_[i]); return WAY[i].lerp(WAY[i + 1], u)
def smoothway(s): p = [onway(s + d) for d in (-.35, 0, .35)]; q = (p[0] + p[1] * 2 + p[2]) / 4; d = onway(s - .4) - onway(s + .4); return q, math.degrees(math.atan2(d.x, -d.y))
NQ = 42; QA = [inst(f"qa{i}", PM[(i * 5 + i // 6) % 6], 1.) for i in range(NQ)]; QB = [inst(f"qb{i}", PE[(i * 5 + i // 6) % 6], 1.) for i in range(NQ)]; CFM = candy_m = None
_c = Candy("qcm", r=.13, L=.22, n=10, seed=6); _c.at((0, 0, 0)); CFM = bakee_(_c.root, "qcme"); QF = [inst(f"qf{i}", CFM, 1.) for i in range(NQ)]
FBX = [inst(f"fbx{i}", CBM, 1.) for i in range(30)]
FAR = [(inst(f"far{i}", PM[(i * 7) % 6], 1., (x, y, 0), yw), x, y, i) for i, (x, y, yw) in enumerate([(-2.6, 6.2, 60), (-2.0, 6.5, -50), (2.7, 7.4, -30), (3.3, 7.6, -80), (-3.1, 11., 30), (2.6, 12., 200), (-1.3, 14., 170), (1.2, 14.6, 190), (-5.3, 6.9, 40), (3.6, 5.8, 20), (-3.4, 14, 150), (4.2, 13, 210)])]
W_ = [citizen(i, f"wk{i}") for i in (0, 1, 4)]; GK = girlkid("gkf"); GC = Candy("gkc", r=.30, L=.34, n=20, seed=4); BLN = Candy("lens", r=.62, L=.6, n=24, seed=8, ol=.010)
WHA, MO, SEL, MAN_ = wharton(), morrison(), Act(Char("sel", shirt="#8a5bd8", hair="#c9703a", moustache=True), 6), helper2("man"); finish_uv(); PU, ST = Puffs("pu", 12), Stars("st", 12)
WLK = [(W_[0], -2.6, 3.9, 80, .050, 547), (W_[1], 2.3, 2.9, -80, .046, 547), (W_[2], -1.2, 6.0, 25, .040, 547)]
def anim(f):
    PU.reset(); ST.reset(); off(*QC, *HC, *FBX, *QA, *QB, *QF, HB, TK, BLN.root); wave(f); w = math.sin(f * .19); rot = f * .010; WH_.rotation_euler = (0, rot, 0); late = f >= 760
    for i, e in enumerate(CAB): a = math.tau * i / NC - rot; e.location = WC + V((WR * math.cos(a), 0, WR * math.sin(a))); e.rotation_euler = (0, .09 * math.sin(f * .12 + i), 0)
    for i, t in enumerate(WJ): a = math.tau * i / 8; t.set([V((0, 11.0, 1.72)) + V((math.cos(a), math.sin(a), 0)) * (1.05 * u) + V((0, 0, 1.0 * u * (1.25 - u) * 2.1 - 1.55 * u * u + .03 * math.sin(f * .6 + i + u * 5))) for u in [k / 13 for k in range(14)]])
    for o, x, y, i in FAR: o.location = (x, y, .10 * abs(math.sin(f * .16 + i * 1.3))); o.rotation_euler.y = .05 * math.sin(f * .16 + i)
    for i, o in enumerate(TREES): o.rotation_euler = (0, .02 * math.sin(f * .07 + i), 0)
    for a, x, y, yw, v, f0 in WLK:
        d = v * (f - f0)
        if f < 700: r = D2(yw); walk(a, f, x + d * math.sin(r), y - d * math.cos(r), yw, d, st=.34, expr="happy" if a is not W_[1] else "gr_awe", nb=True)
        else: a.hide()
    # a girl with a huge floss walks in front of the lens at the start
    if f < 640: d = .040 * (f - 547); r = D2(62); gx, gy = -.60 + d * math.sin(r), -4.9 - d * math.cos(r) * -1; hp = V((gx + .10, gy - .20, .82)); walk(GK, f, gx, gy, 118, d, st=.28, expr="dl_joy", nb=True, armR=hp, armL=hp + V((.06, .02, .05))); GC.at(GK.ch.hand_world("R"), (0, .12 + .04 * w, 0))
    else: GK.hide(); GC.at((0, 0, -9), k=0)
    MC.spin(f * .8); CL.scale = (1 + .04 * w, 1, 1 - .04 * w); CL.rotation_euler = (0, 0, f * .03); hide(CL, False)
    # ---- behind the counters
    fl = f >= FLY - 3; bx = pop((f - BOX) / 9); WHA.at(SX - .36, .56, 0); t = f - BOX
    rest = V((SX + .01, -.08, CT + .012)); hbp = V((SX + .01, .10, .62)).lerp(rest + V((0, 0, .22)), ss((t + 7) / 6)).lerp(rest, ss((t - 1) / 4)); 
    if f < NOPE + 10: at(HB, hbp, 1.12 * (1 + .10 * bump(f, BOX + 5, 5))) if t > -8 else None
    sd = ss((t - 8) / 8); toss = [math.sin((f - FLY) * .46 + p) for p in (0, math.pi)]
    aL, aR = (hbp + V((.10, .10, .10))).lerp(V((SX - .12, .10, .84)), sd), (hbp + V((-.10, .10, .10))).lerp(V((SX - .60, .10, .84)), sd)
    if t < -8: aL, aR = V((SX - .12, .10, .84)), V((SX - .60, .10, .84 + .20 * max(0, math.sin(f * .4))))
    if fl: aL, aR = V((SX - .06, .12, 1.15 + .28 * toss[0])), V((SX - .54, .12, 1.15 + .28 * toss[1]))
    ck = bump(f, COIN + 3, 7) * .0; WHA.pose(f, "grin" if f < BOX - 6 else "dl_joy" if f < 655 else "smug" if f < TOO else "pt_ooh" if f < NOPE else "dl_joy" if f < FLY else "tn_glad", nb=True, armL=aL, armR=aR, head_tilt=.07 * w, head_yaw=-.25 * ss((f - 668) / 8) * (1 - ss((f - 760) / 8)), look=-1 if 672 < f < TOO else 0, bob=.03 * abs(math.sin(f * .35)) * (.4 + .6 * fl))
    MO.at(SX + .36, 1.22, -4); MO.pose(f, "smile" if f < BOX else "cc_teeth" if f < NOPE else "dl_joy", nb=True, armL=V((SX + .66, .92, 1.10 + .06 * w)) if not fl else V((SX + .72, .98, 1.18 + .25 * toss[1])), armR=V((SX + .02, .92, 1.10 - .06 * w)) if not fl else V((SX + .04, .98, 1.18 + .25 * toss[0])), head_tilt=-.06 * w)
    th = ss((f - HALF - 2) / 7); sl = ss((f - 706) / 7) * (1 - ss((f - 745) / 8)); SEL.at(BX - .20, .56, 6); tkp = V((BX + .20, .30, 1.20 + .10 * bump(f, HALF + 8, 12) + .02 * w)); SEL.pose(f, "neutral" if f < 652 else "smile" if f < C1 else "happy" if f < TOO else "worried" if f < NOPE else "pt_scream" if f < 812 else "shock", nb=f > 780, armL=V((BX + .06, .12, .84)).lerp(tkp, th), armR=V((BX - .42, .12, .84)).lerp(V((BX - .48, .20, 1.30)), sl), head_yaw=.5 * ss((f - NOPE - 6) / 8), head_tilt=.06 * math.sin(f * .16))
    if th > .02: TK.location = SEL.ch.hand_world("L") + V((.0, -.03, .07)); TK.rotation_euler = (0, .10 * w, 0); show(TK, th)
    # ---- the coins: one for a box, two for the whole fair
    for i, (t0, x) in enumerate(((COIN, SX + .27), (C1, BX + .06), (C2, BX + .31))):
        u = clamp((f - t0 + 11) / 11); p1 = V((x, -.17, CT + .118)); p0 = p1 + V((-.5 if i else .4, -.9, .1)); g = f - t0
        if u > 0 and f < NOPE + 24: p = p0.lerp(p1, u) + V((0, 0, .62 * math.sin(math.pi * u))) + (V((0, 0, .05 * abs(math.sin(g * .5)) * math.exp(-g / 5))) if g > 0 else V((0, 0, 0))); at(QC[i], p, 1., (0, 0, (1 - u) * 9 + .22 * math.sin(f * .16 + i)))
        ST.ring(f, t0 + 1, p1 + V((0, -.05, 0)), .13, .12, .034, 11, ids=range(i * 3, i * 3 + 3), a0=20, a1=160)
    # ---- the man who counts his coins
    if MAN - 2 < f < NOPE + 60:
        x0, x1 = -1.75, -.06; u = clamp((f - MAN) / (LOOK - MAN)); u = 1 - (1 - u) ** 1.3; x = lerp(x0, x1, u); m = 1 - ss((f - LOOK + 4) / 5); tn = ss((f - TOO + 7) / 6); yw = lerp(84, 6, ss((f - LOOK + 4) / 7)); no = ss((f - NOPE + 2) / 4); hop = .16 * abs(math.sin((f - NOPE) * .30)) * no * (f < NOPE + 60); y = -1.06; hh = V((x + .16, y - .34, .90)); fg = V((x + .02 + .05 * math.sin(f * .55), y - .36, 1.00 + .03 * math.cos(f * .55)))
        kw = dict(expr="bs_huh" if f < LOOK - 2 else "bs_want" if f < TOO - 1 else "nervous" if f < TOO + 10 else "pained" if f < NOPE - 1 else "dl_joy", nb=f > LOOK, armL=hh.lerp(V((x + .30, y - .12, 1.42)), no), armR=V((x - .20, y - .10, .56)).lerp(fg, ss((f - LOOK + 3) / 6)).lerp(V((x - .30, y - .12, 1.42)), no))
        if m > .02: walk(MAN_, f, x, y, yw, x - x0, m, st=.36, **{**kw, "armR": kw["armR"]})
        else: MAN_.at(x, y, yw, hop); MAN_.pose(f, **kw, head_nod=.20 * ss((f - LOOK) / 5) * (1 - ss((f - TOO + 1) / 5)), head_tilt=.10 * tn * math.sin(f * .30) * (1 - no))
        hw = MAN_.ch.hand_world("L"); off(*HC)
        for i, o in enumerate(HC): q = hw + V((-.055 + .055 * i, -.045, .052 + .02 * abs(math.sin(f * .3 + i)) + no * (.0))); fly_ = max(0, f - NOPE); q += V(((-.02 + .02 * i) * fly_, -.01 * fly_, .085 * fly_ - .0045 * fly_ ** 2)); at(o, q, clamp((15 - fly_) / 6), (0, 0, .3 * i + fly_ * .5))
    else: MAN_.hide()
    # ---- the queue round the block, boxes for everybody
    if f >= NOPE - 1:
        sh = 1 - ss((f - NOPE - 1) / 30)
        for i in range(NQ):
            p, yw = smoothway(i * .47); p = p + V(((2.2 if p.y > -1.25 else -5.2 if p.y > -2.55 else 5.2) * sh, 0, 0)); st_ = 1 - ss((f - 792) / 10); eat = ss((f - 812 - (i * 7) % NQ * .75) / 5); hp = abs(math.sin(f * (.30 + .02 * (i % 3)) + i * 1.7)) * (.05 + .06 * st_ + .05 * (i % 4 == 0)); tn = yw * (.35 + .65 * st_) if abs(yw) < 100 else yw * .4; k = .97 + .05 * ((i * 3) % 4) / 3
            o = QB[i] if eat > .5 else QA[i]; at(o, p + V((0, 0, hp)), k, (0, .06 * math.sin(f * .2 + i), D2(tn)))
            if eat > .5: r = D2(tn); s_ = (.92, 1, .86, 1, 1, .92)[(i * 5 + i // 6) % 6] * k; at(QF[i], p + V((.36 * s_ * math.sin(r), -.36 * s_ * math.cos(r), .86 * s_ + hp)), pop((eat - .5) * 2) * 1.05, (0, .06 * math.sin(f * .2 + i), 0))
    if f >= FLY - 2:
        for i, o in enumerate(FBX):
            per = 30; t = (f - FLY - i * 1.45); 
            if t < 0 or t > 60: continue
            t = t % per; R = random.Random(i * 7 + int((f - FLY - i * 1.45) // per)); a = R.uniform(-1.25, 1.25); v = R.uniform(.075, .16); side = SX - .30 + (.62 if i % 2 else 0); p = V((side, -.38, 1.55)) + V((math.sin(a) * v * t, -math.cos(a) * v * t * .85, .135 * t - .0052 * t * t)); 
            if p.z > .9: at(o, p, clamp(t / 3) * 1.05 * clamp((p.z - .9) * 4), (t * .16, t * .11, i))
    if f >= PINK - 6:
        u = clamp((f - PINK + 6) / 17); M = cam.matrix_world
    S = [(547, 0, 604, (.10, -6.9, 1.75), (.0, 6, 2.75), 48, (.0, -6.2, 2.9), (.0, 8, 3.8), 48, 0, 11, lambda: V((0, 9, 3)), .1), (586, 26, 668, (.40, -4.2, 1.45), (.46, 0, 1.42), 44, (.42, -3.95, 1.40), (.46, 0, 1.40), 44, 0, 7, lambda: V((0, 0, 1.1)), .0), (664, 18, 728, (.08, -5.0, 1.38), (.07, 0, 1.36), 44, (.06, -4.85, 1.36), (.06, 0, 1.33), 44, 0, 7, lambda: V((0, 0, 1.1)), .0), (720, 18, 768, (-.08, -3.45, 1.08), (-.06, 0, 1.02), 44, (-.05, -3.05, 1.04), (-.05, 0, .95), 44, 0, 7, lambda: V((-.05, -1.0, 1.1)), .0), (NOPE - 1, 19, 822, (.0, -7.6, 4.3), (.10, .5, 1.05), 50, (.10, -7.0, 3.6), (.15, .5, 1.25), 50, 0, 11, lambda: V((0, -1.5, 1)), .1), (812, 30, 858, (.12, -7.2, 3.15), (.16, .5, 1.45), 48, (.14, -6.8, 2.95), (.18, .5, 1.45), 48, 0, 11, lambda: V((0, -1.5, 1)), .0)]
    cams(f, S); bpy.context.view_layer.update(); M = cam.matrix_world
    if f < 566: u = ss((f - 546) / 15); BLN.at(M @ V((lerp(.05, .95, u), lerp(-.55, -1.05, u), lerp(-.62, -1.3, u))), (0, .1 + .3 * u, 0), 1.)
    if f >= PINK - 6: u = clamp((f - PINK + 6) / 18); BLN.at(M @ V((lerp(.30, .0, u), lerp(.55, -.54, u) + .30 * math.sin(math.pi * u), lerp(-5.2, -.70, u ** .8))), (0, 5.2 * (1 - u) ** 1.5, 0), lerp(.35, 1.0, u))
KICKS += [(COIN, .15), (NOPE, .3), (FLY, .25)]
if __name__ == "__main__": run2(anim)
