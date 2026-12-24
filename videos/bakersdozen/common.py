# Shared pieces for the baker's dozen Short. Engine (Act, Walk, cams, KICKS, lathe, loft, patch, run ...): ../jeans/common.py; box() and hats: ../trafficlight/common.py. Read both headers and helpers.
# A scene file does:   import os; os.environ["BLIGHT"] = "day"   # day | golden | interior
#                      from common import *   ... set, cast, props ...   def anim(f): ...; cams(f, SHOTS)     run(anim, soft={objects reshaped every frame})
# Render: python scene_x.py <out_dir> <a-b | list> [scale]        PREVIEW=1 = fast, no ink; SKIP=1 = resume
import os, sys, ast, importlib.util as _iu
_h = os.path.dirname(os.path.abspath(__file__)); _s = _iu.spec_from_file_location("tl_common", os.path.join(_h, "..", "trafficlight", "common.py")); TL = _iu.module_from_spec(_s); sys.modules["tl_common"] = TL; _s.loader.exec_module(TL)
globals().update({k: v for k, v in vars(TL).items() if not k.startswith("__") and k not in ("_h", "_s", "_iu")}); HERE = _h
_src = open(os.path.join(_h, "..", "donut", "common.py")).read()          # the frosted donut of the donut Short: donut(name, R, r, icing, sprinkles)
for _n in ast.parse(_src).body:
    if isinstance(_n, ast.FunctionDef) and _n.name == "donut" or isinstance(_n, ast.Assign) and getattr(_n.targets[0], "id", "") in ("CRUST", "CRUMB", "RAW", "SPR"): exec(ast.get_source_segment(_src, _n), globals())

CRUST = soft("crust", "#e39a45", shade=(0.70, 0.46, 0.42), lo=0.0, hi=1.2, gloss=0.35); SLASH = soft("slash", "#fbe0a6", shade=(0.80, 0.62, 0.55), lo=0.0, hi=1.2)
OAK = soft("mdoak", "#a9673a", shade=(0.56, 0.42, 0.56), lo=0.0, hi=1.2); OAK2 = soft("mdoak2", "#c9854a", shade=(0.58, 0.44, 0.56), lo=0.0, hi=1.2); IRON = soft("mdiron", "#59607c", shade=(0.42, 0.42, 0.64), lo=0.0, hi=1.2, gloss=0.5)
LINEN = "#fbf4e4"

# ------------------------------------------------ props
def loaf(name="lf", r=0.13, c="noline", ol=0.007):
    """round crusty loaf with a cut cross, base at z=0; returns the root empty. The honest loaf is r=.13, the cheating one r=.055"""
    root = _em(name); h = r * .92
    b = lathe(name + "_b", [(0, h), (r * .30, h * .97), (r * .62, h * .82), (r * .88, h * .54), (r, h * .26), (r * .95, h * .07), (r * .80, 0), (0, 0)], CRUST, c, 40, smooth=True); b.parent = root; _hull(b, ol, taper=0.0)
    PR = [(0, h), (r * .30, h * .97), (r * .62, h * .82), (r * .88, h * .54)]
    top = lambda q: next((lerp(a[1], b_[1], (q - a[0]) / (b_[0] - a[0])) for a, b_ in zip(PR, PR[1:]) if q <= b_[0]), h * .54)
    for i in range(2):                                         # two crossing slashes lying on the crust
        bm = bmesh.new(); R = []; n = 14
        for j in range(n + 1):
            u = -1 + 2 * j / n; q = u * r * .66; w = r * .10 * (1 - u * u) ** .5 + .0006; R.append([bm.verts.new((q, s * w, top(math.hypot(q, s * w)) + r * (.075 if s == 0 else .045))) for s in (-1, 0, 1)])
        for p, k in zip(R, R[1:]):
            for m in range(2): bm.faces.new((p[m], k[m], k[m + 1], p[m + 1]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{name}_s{i}", bm, SLASH, c); o.rotation_euler = (0, 0, math.pi / 4 + i * math.pi / 2); o.parent = root
    return root
class Scales:
    """balance on a post, base at z=0, pans at x = +-.30*k; tilt(a) in radians, + = the right pan goes DOWN. Put things in the pans by parenting to .pan[0] (left) / .pan[1] (right); their floor is z=0"""
    def __init__(s, name="sc", k=1.0):
        s.root = _em(name); s.k = k; P_ = [(lathe(name + "_p", [(0, .62), (.018, .61), (.016, .05), (.05, .035), (.12, .025), (.13, 0), (0, 0)], GOLD, "noline", 32, smooth=True), .006), (_cyl(name + "_kn", .030, .05, (0, 0, .60), GOLD, (math.pi / 2, 0, 0)), .005)]
        for o, ol in P_: o.parent = s.root; _hull(o, ol, taper=0.0)
        s.beam = _em(name + "_bm"); s.beam.parent = s.root; s.beam.location = (0, -.03, .60); b = box(name + "_bar", .62, .022, .030, (0, 0, 0), GOLD, .008); b.parent = s.beam; _hull(b, .005, taper=0.0); s.pan = []
        for i, x in enumerate((-.30, .30)):
            e = _em(f"{name}_pan{i}"); e.parent = s.root; s.pan.append(e); d = lathe(f"{name}_d{i}", [(0, 0), (.09, .004), (.135, .030), (.142, .030), (.095, -.010), (0, -.014)], GOLD, "noline", 36, smooth=True); d.parent = e; _hull(d, .005, taper=0.0)
            for j in range(3): a = math.tau * (j / 3 + .25); q = rod(f"{name}_ch{i}{j}", V((.134 * math.cos(a), .134 * math.sin(a), .03)), V((0, 0, .33)), .0035, IRON, c="noline"); q.parent = e
        s.root.scale = (k, k, k); s.tilt(0)
    def tilt(s, a):
        s.beam.rotation_euler = (0, a, 0)
        for x, e in zip((-.30, .30), s.pan): e.location = (x * math.cos(a), -.03, .60 - x * math.sin(a) - .33)
def sled(name="sl", L=1.25, w=.62):
    """rough wooden sled (the 'hurdle'), long side along x, front at -x, top of the slats at z=.16; rope ends tie on at (-L/2, +-w*.36, .12)"""
    root = _em(name)
    for s in (-1, 1):
        r = box(f"{name}_r{s}", L, .06, .09, (0, s * w * .36, .055), OAK, .02); r.parent = root; _hull(r, .007, taper=0.0); q = box(f"{name}_n{s}", .20, .06, .075, (-L / 2 - .055, s * w * .36, .105), OAK, .02); q.rotation_euler = (0, .62, 0); q.parent = root; _hull(q, .007, taper=0.0)
    for i in range(7): b = box(f"{name}_b{i}", L / 7 * .80, w, .035, (-L / 2 + L / 7 * (i + .5), 0, .130 + .006 * (i % 2)), OAK2, .008); b.rotation_euler = (0, 0, .03 * (-1) ** i); b.parent = root; _hull(b, .006, taper=0.0)
    return root
class Pillory:
    """post with two boards; the person stands BEHIND it (+y) with head and hands through the holes. Hole centres at height z: head (0, z), hands (+-.40, z). lift(k) opens the upper board, k 0..1.
    z=1.0 is the neck of a standing character: act.at(0, .18, 0).pose(f, face, armL=V((.40,-.07,z)), armR=V((-.40,-.07,z)), lean=.25) puts face and fists in front of the board"""
    def __init__(s, name="pl", z=1.0, neck=.075, hand=.045):
        s.root = _em(name); s.z = z; X = [(-.40, hand), (0, neck), (.40, hand)]
        for i, sx in enumerate((-1, 1)): p = box(f"{name}_p{i}", .10, .10, z + .30, (sx * .62, .06, (z + .30) / 2), OAK, .015); p.parent = s.root; _hull(p, .008, taper=0.0)
        s.up = _em(name + "_up"); s.up.parent = s.root
        for part, sg in (("lo", -1), ("hi", 1)):
            xs = sorted({-.60, .60, *(x + r * math.cos(math.pi * t / 16) for x, r in X for t in range(17))}); cut = lambda q: max([0] + [math.sqrt(max(0, r * r - (q - x) ** 2)) for x, r in X])
            bm = bmesh.new(); R = [[bm.verts.new(p) for p in ((x, -.03, z + sg * cut(x)), (x, -.03, z + sg * .19), (x, .03, z + sg * .19), (x, .03, z + sg * cut(x)))] for x in xs]
            for p, q in zip(R, R[1:]): [bm.faces.new((p[i], q[i], q[(i + 1) % 4], p[(i + 1) % 4])) for i in range(4)]
            bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{name}_{part}", bm, OAK2, "noline", smooth=False); o.parent = s.up if sg > 0 else s.root; _hull(o, .007, taper=0.0)
    def lift(s, k): s.up.location.z = .20 * k

# ------------------------------------------------ recurring cast: use these, do not restyle them
def apron(ch, col=LINEN):
    """flour-dusted apron with a bib, over the shirt"""
    fr = _tor(ch); m = soft("apr" + col[1:], col, shade=(0.78, 0.74, 0.88), lo=0.0, hi=1.2); o = patch(ch.name + "_ap", [(-.070, .070, .115), (-.074, .074, .06), (-.080, .080, .0), (-.118, .118, -.03), (-.128, .128, -.08), (-.118, .118, -.13), (-.090, .090, -.165)], fr, .008, m, n=20); o.parent = ch.torso; _hull(o, .0045, taper=0.0)
    for sx in (-1, 1): k = rod(f"{ch.name}_aps{sx}", V((sx * .062, fr(sx * .062, .112) - .010, .112)), V((sx * .045, fr(sx * .045, .185) - .008, .185)), .006, m, c="noline"); k.parent = ch.torso
def bakers_cap(ch, col=LINEN):
    """soft puffy linen cap with a band"""
    m = soft("bkcap" + col[1:], col, shade=(0.78, 0.74, 0.88), lo=0.0, hi=1.2); z0 = RZ * .50
    o = lathe(ch.name + "_bc", [(0, .262), (RX * .30, .258), (RX * .62, .240), (RX * .92, .200), (RX * 1.10, .145), (RX * 1.10, .095), (RX * .99, .052), (RX * .94, .030), (RX * .94, .006), (0, .006)], m, "chars", 48, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .045 * math.sin(a * 8) * ss((v.co.z - .04) / .06) * ss((.262 - v.co.z) / .05); v.co.x *= k; v.co.y *= k; u = max(0, v.co.z - .06); v.co.x += 1.9 * u * u + .10 * u; v.co.z -= .9 * max(0, v.co.x) * u
    o.location = (0, .012, z0); _add(ch, o)
    b = lathe(ch.name + "_bcb", [(RX * .965, -.034), (RX * 1.035, -.034), (RX * 1.03, .040), (RX * .97, .040)], soft("bkband", "#efdcb6"), "noline", 48); b.location = (0, .012, z0); _add(ch, b, 0); _hull(b, .006, taper=0.0)
def hood(ch, col="#4f8a4a"):
    """medieval cloth hood round the face, with a floppy point at the back"""
    m = soft("hood" + col[1:], col, shade=(0.58, 0.52, 0.76), lo=0.0, hi=1.3); bm = bmesh.new(); N = 48; M = 14; R = []
    for j in range(M + 1):                                      # shell over the head, open towards -y
        t = math.pi * (.30 + .70 * j / M); R.append([bm.verts.new((RX * 1.10 * math.sin(t) * math.cos(math.tau * i / N), -RY * 1.12 * math.cos(t), RZ * 1.10 * math.sin(t) * math.sin(math.tau * i / N))) for i in range(N)])
    for p, q in zip(R, R[1:]):
        for i in range(N): bm.faces.new((p[i], p[(i + 1) % N], q[(i + 1) % N], q[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.014); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = T.mesh_obj(ch.name + "_hd", bm, m, "chars"); _add(ch, o)
    t = lathe(ch.name + "_hdt", [(.085, 0), (.070, .06), (.045, .13), (.022, .20), (0, .235), (0, 0)], m, "chars", 24, smooth=True)
    for v in t.data.vertices: z = v.co.z; v.co.y += 1.6 * z * z; v.co.z = z - 1.3 * z * z
    t.rotation_euler = (-1.0, 0, 0); t.location = (0, RY * .62, RZ * .72); _add(ch, t)
def beret(ch, col="#c23a4b", feather="#ffd23f"):
    """town official's soft cap with a feather"""
    m = soft("beret" + col[1:], col, shade=(0.60, 0.48, 0.70), lo=0.0, hi=1.3, gloss=0.15); z0 = RZ * .54
    o = lathe(ch.name + "_br", [(0, .105), (RX * .70, .100), (RX * 1.25, .070), (RX * 1.32, .046), (RX * 1.18, .022), (RX * .95, .012), (RX * .94, .006), (0, .006)], m, "chars", 48, smooth=True)
    for v in o.data.vertices: v.co.z += .22 * v.co.x * ss((v.co.z - .008) / .02)
    o.location = (0, .012, z0); _add(ch, o)
    b = lathe(ch.name + "_brb", [(RX * .955, -.014), (RX * 1.01, -.014), (RX * 1.01, .018), (RX * .96, .018)], GOLD, "noline", 48); b.location = (0, .012, z0); _add(ch, b, 0); _hull(b, .005, taper=0.0)
    bm = bmesh.new(); n = 12; R = []
    for i in range(n + 1): u = i / n; w = .034 * math.sin(math.pi * min(1, u * .93 + .07)) ** .7; c = V((-RX * .85 - .10 * u * u, -.02 + .10 * u, z0 + .05 + .23 * u - .06 * u * u)); R.append([bm.verts.new(c + V((s * w, 0, abs(s) * -.02))) for s in (-1, 0, 1)])
    for p, q in zip(R, R[1:]):
        for i in range(2): bm.faces.new((p[i], q[i], q[i + 1], p[i + 1]))
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.008); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); f = T.mesh_obj(ch.name + "_brf", bm, soft("fth" + feather[1:], feather), "noline"); _add(ch, f, .004)
def kerchief(ch, col="#f2e6cf"):
    """townswoman's linen headscarf, tied at the back"""
    m = soft("kerch" + col[1:], col, shade=(0.74, 0.68, 0.84), lo=0.0, hi=1.2); d = T.mesh_obj(ch.name + "_kc", T.bm_sphere(1, 44, 26), m, "chars")
    for v in d.data.vertices: x, y, z = v.co; lim = .46 - 1.05 * ss((y + .62) / .85); z = max(lim, z); v.co = V((x * RX * 1.07, y * RY * 1.09, z * RZ * 1.07))
    d.location = (0, .006, 0); _add(ch, d)
    k = T.mesh_obj(f"{ch.name}_kk", T.bm_sphere(1, 18, 12), m, "chars"); k.scale = (.030, .026, .030); k.location = (0, RY * 1.10, -RZ * .52); _add(ch, k)
    for i, sx in enumerate((-1, 1)): q = lathe(f"{ch.name}_kt{i}", [(0, 0), (.012, -.01), (.030, -.13), (.026, -.15), (0, -.155)], m, "chars", 16); q.scale.y = .35; q.rotation_euler = (.35, sx * -.30, 0); q.location = (0, RY * 1.12, -RZ * .54); _add(ch, q)
def baker(name="bk", seed=2):
    """our hero, the medieval baker: puffy linen cap, brick red tunic, apron, big round moustache"""
    a = Act(Char(name, shirt="#d2553a", hair="#8a5426", hair_style="none", moustache=True), seed); bakers_cap(a.ch); apron(a.ch); return a
def bailiff(name="bl", seed=7):
    """town official who weighs the bread: red cap with a yellow feather, blue coat with gold buttons and belt"""
    a = Act(Char(name, shirt="#3558a8", hair="#2b211e", hair_style="none"), seed); beret(a.ch); uniform(a.ch, "#7a4a2c"); return a
def townsman(name="tm", shirt="#b8763a", col="#4f8a4a", seed=4, moustache=False):
    """villager in a cloth hood; vary the colours"""
    a = Act(Char(name, shirt=shirt, hair="#5a3a26", hair_style="none", moustache=moustache), seed); hood(a.ch, col); return a
def townswoman(name="tw", shirt="#7a4fa0", col="#f2e6cf", seed=6):
    """villager with a headscarf; vary the colours"""
    a = Act(Char(name, shirt=shirt, hair="#8a4a26", hair_style="none"), seed); kerchief(a.ch, col); return a
def shopper(name="sh", seed=3):
    """today's customer in the donut shop: dark hair, turquoise sweater"""
    return Act(Char(name, shirt="#1fb3a8", hair="#2b2430"), seed)
def clerk(name="ck", seed=9):
    """today's donut seller: pink shirt, white apron, and the baker's own moustache and puffy cap - his descendant"""
    a = Act(Char(name, shirt="#ff7fb0", hair="#8a5426", hair_style="none", moustache=True), seed); bakers_cap(a.ch, "#ffffff"); apron(a.ch, "#ffffff"); return a
