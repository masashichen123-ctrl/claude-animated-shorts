# "Why are tennis balls yellow?" - the 1972 test hall: a ball machine, three viewers who miss every ball but the yellow one, the bosses' big stamp, yellow balls raining on a dance.
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl
from char3d import FACES
from PIL import Image, ImageDraw
import numpy as np

# ================================================================ timing (TIMING.md)
F0, F1 = 510, 720                   # on screen 514-716
T_DROP = 520                        # a yellow ball goes into the hopper ("in 1972")
T_LEVER, T_LEND = 533, 539          # lever pulled down
W_FIRE, W_END = 540, 557            # white: nobody sees it
W_X = 558
O_FIRE, O_END = 563, 579            # orange-red: they look the wrong way ("testing")
O_X = 580
B_FIRE, B_HIT, B_END = 583, 590, 603   # blue: bonks the middle one ("how well")
B_X = 594
Y_FIRE, Y_END = 604, 624            # yellow: heads and arms follow it ("see the ball")
Y_TICK = 622                        # green tick lights up
C0 = 633                            # cut to the bosses ("the bosses")
C_UP, C_TOP, C_DOWN, C_SLAM = 643, 653, 656, 660       # "allowed" = slam
C_LIFT, C_RAIN = 664, 670           # tick is there on "yellow", first balls fall
D0 = 683                            # cut to the dance ("Everybody loved it")
BEAT = 10                           # dance beat in frames, a landing at D_B + n * BEAT
D_B = 687
DEG = math.radians

# ================================================================ faces, textures, colours
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
def _dizzy(im, d, b, lk):
    for s in (-1, 1):
        x, y = s * .27 + .02, -.02; F.ell(d, x, y, .20, .21, fill=F.WHITE, outline=F.INK, width=.045)
        F.stroke(d, [(x + s * .0095 * t * math.cos(t * .62), y + .0095 * t * math.sin(t * .62)) for t in range(16)], .042, taper=.6); F.brow(d, x, -.36, s, .02, .0, .05)
    F.stroke(d, [(-.17, .40), (-.10, .35), (-.03, .41), (.05, .35), (.12, .41), (.19, .36)], F.MW, taper=.5)
def _awe(im, d, b, lk):
    """eyes wide open, big happy mouth"""
    sx = .10 * lk + .02
    for s in (-1, 1):
        x, y = s * .26 + sx, -.05; F.ell(d, x, y, .195, .205, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x + .075 * lk, y - .02, .085, .095); F.ell(d, x + .075 * lk - .028, y - .052, .028, .030, fill=F.WHITE); F.brow(d, x, -.41, s, 0, 0, .05)
    F.open_mouth(im, .13 * lk + .03, .28, .22, .20)
for n_, g_ in (("lb_dizzy", _dizzy), ("lb_awe", _awe)): _face(n_, g_)
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
YB = 1.35                            # back wall
WX0, WX1, WH = -5.0, 8.0, 4.8
BX = 4.6                             # the bosses' corner
MX, MY = -2.05, -.45                 # the ball machine
def _wall(im, d, k):
    Wd, H = im.size; S = Wd / (WX1 - WX0); X = lambda x: (x - WX0) * S; Z = lambda z: H - z * S; d.rectangle((0, 0, Wd, H), fill="#1f8f9c")
    for i in range(0, int((WX1 - WX0) / .40)): d.rectangle((X(WX0 + .40 * i), 0, X(WX0 + .40 * i + .20), H), fill="#2398a4")
    cols = ("#e8503a", "#ff8f3f", "#ffe3b8", "#7a3b4e"); w = .15
    for i, c in enumerate(cols): d.rectangle((0, Z(1.72 - i * w), Wd, Z(1.72 - (i + 1) * w)), fill=c, outline="#2a2338", width=2 * k)
    for cx, r in ((MX, 1.62), (BX, 1.62)):
        cz = 1.05; q = r + .10; d.pieslice((X(cx - q), Z(cz + q), X(cx + q), Z(cz - q)), 180, 360, fill="#1f8f9c", outline="#2a2338", width=2 * k); d.rectangle((X(cx - q), Z(cz), X(cx + q), Z(0)), fill="#1f8f9c")
        for i, c in enumerate((*cols, "#35b0b4")): q = r - i * .17; d.ellipse((X(cx - q), Z(cz + q), X(cx + q), Z(cz - q)), fill=c, outline="#2a2338", width=2 * k)
def _floor(im, d, k):
    S = im.size[0]; n = 8
    for i in range(n):
        for j in range(3):
            y0 = i * S / n; x0 = (j / 3 + (i % 3) * .11) * S; c = ("#d9925f", "#cf8656", "#e09c69")[(i * 2 + j) % 3]
            for o in (0, -S): d.rectangle((x0 + o, y0, x0 + o + S / 3, y0 + S / n), fill=c, outline="#a8623f", width=2 * k)
def _carpet(im, d, k):
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#7d4a9c")
    for i in range(4):
        for j in range(4):
            x, y = (i + .5) * S / 4, (j + .5) * S / 4
            for r, c in ((.105, "#b65fb4"), (.070, "#ff8f6a"), (.034, "#7d4a9c")): d.ellipse((x - r * S, y - r * S, x + r * S, y + r * S), fill=c)
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
WALLM = tx("lb_wall", (2600, 960), _wall); FLOORM = tx("lb_floor", (1024, 1024), _floor); CARP = tx("lb_carpet", (512, 512), _carpet)
WAIN = T.toon("lb_wain", "#ffffff", tex=P.planks("lb_wain", "#a4583a", "#5a2a24", 4, size=512, nails=False)); WHT = tc("#fff3e0"); DRK = tc("#3a3050"); RED = tc("#e8404c"); ORG = tc("#ff8a3c"); PUR = tc("#6a3f92"); TEAL = tc("#1fb0a4"); HON = T.toon("lb_honey", "#ffffff", tex=P.planks("lb_honey", "#c9824a", "#7a4228", 3, size=512, nails=False))
def sf(n, c, **k): return soft("lb_" + n, c, shade=(.62, .54, .74), lo=0., hi=1.2, **k)
sRED, sORG, sPUR, sGRN, sBLU, sPNK, sWHT, sTEA, sDRK = sf("r", "#e8404c", gloss=.4), sf("o", "#ff8233", gloss=.4), sf("p", "#7d55c9", gloss=.4), sf("g", "#2f9a55", gloss=.3), sf("b", "#3f86e6", gloss=.4), sf("k", "#ff7fa6", gloss=.4), sf("w", "#fff3e0"), sf("t", "#1fb0a4", gloss=.4), sf("d", "#3a3050", gloss=.3)
CINK = T.flat("limb_ink", INK); LAMPOFF = T.flat("lb_off", "#4a4468"); XRED = T.flat("lb_x", "#ff2f3f"); TGRN = T.flat("lb_tickg", "#35e04e"); TGRN2 = T.flat("lb_t2", "#1fbf45")
OBALL = soft("lb_oball", "#ff5a26", shade=(.66, .44, .50), lo=0., hi=1.2); UBALL = soft("lb_uball", "#2f6df0", shade=(.52, .52, .76), lo=0., hi=1.2)
BMAT = {"white": (WBALL, SEAM["white"]), "yellow": (YBALL, SEAM["yellow"]), "orange": (OBALL, T.flat("lb_seo", "#ffd9c4")), "blue": (UBALL, T.flat("lb_seb", "#cfe0ff"))}

# ================================================================ small tools
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, ks):
    if f <= ks[0][0]: return ks[0][1].copy() if isinstance(ks[0][1], V) else ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: u = ss((f - a) / (b - a)); return p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u)
    return ks[-1][1].copy() if isinstance(ks[-1][1], V) else ks[-1][1]
def kids(o, out, skip=()):
    for c in o.children:
        if c in skip: continue
        if c.type == "MESH": out.append(c)
        kids(c, out, skip)
    return out
def fuse(root, skip=()):
    """melt all still parts under a root into one mesh (plus one for the outlines, which cast no shadow)"""
    bpy.context.view_layer.update(); inv = root.matrix_world.inverted(); L = kids(root, [], skip)
    for tag in ("s", "o"):
        g = [o for o in L if (o.name.find("_ol") >= 0) == (tag == "o") and o.users_collection[0].name == "noline"]
        if not g: continue
        bm = bmesh.new(); mats = []
        for o in g:
            n0 = len(bm.faces); bm.from_mesh(o.data); mw = inv @ o.matrix_world; bm.faces.ensure_lookup_table(); fs = bm.faces[n0:]; mp = []
            for m in o.data.materials:
                if m not in mats: mats.append(m)
                mp.append(mats.index(m))
            for v in {v for q in fs for v in q.verts}: v.co = mw @ v.co
            for q in fs: q.material_index = mp[q.material_index] if mp else 0
        q = T.mesh_obj(root.name + "_fz" + tag, bm, mats, "noline", smooth=False); q.parent = root; q.visible_shadow = tag == "s"
        for o in g: L.remove(o)
        for o in g: bpy.data.objects.remove(o)
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def pbox(root, name, size, loc, mat, rot=(0, 0, 0)): o = T.box(name, size, loc, mat, rot=rot); uvplane(o); o.parent = root; return o
def add(root, o, ol=.006): o.parent = root; _hull(o, ol, taper=0.0) if ol else None; return o
def vis(o, on):
    for q in kids(o, []): q.hide_render = not on

# --- light balls that share their meshes, so a hundred of them cost little
_BM = {}
def _bmesh_ball(col):
    if col not in _BM:
        m, sm = BMAT[col]; bm = T.bm_sphere(1, 22, 14); n0 = len(bm.faces); pts = []; n = 40
        for i in range(n):
            t = math.tau * i / n; a, k = .75, .25; pts.append(V((a * math.cos(t) + k * math.cos(3 * t), a * math.sin(t) - k * math.sin(3 * t), 2 * math.sqrt(a * k) * math.sin(2 * t))).normalized())
        R = []
        for i in range(n): s = pts[i].cross(pts[(i + 1) % n] - pts[i - 1]).normalized(); R.append([bm.verts.new((pts[i] + s * w).normalized() * h) for w, h in ((-.065, 1.004), (0, 1.028), (.065, 1.004))])
        for i in range(n):
            for j in (0, 1): q = bm.faces.new((R[i][j], R[i][j + 1], R[(i + 1) % n][j + 1], R[(i + 1) % n][j])); q.normal_update(); q.material_index = 1; (q.normal_flip() if q.normal.dot(pts[i]) < 0 else None)
        o = T.mesh_obj("bm_" + col, bm, [m, sm], "noline"); h = _hull(o, .085, taper=0.0); h = h or o.children[0]; _BM[col] = (o.data, h.data); [bpy.data.objects.remove(q) for q in (h, o)]
    return _BM[col]
def cball(name, col, r, root=None, loc=(0, 0, -9)):
    e = _em(name); a, b = _bmesh_ball(col)
    for nm, me in ((name + "_m", a), (name + "_ol", b)): o = bpy.data.objects.new(nm, me); T.link(o, "noline"); o.parent = e; o.visible_shadow = nm.endswith("_m")
    e.scale = (r,) * 3; e.location = loc; e["r"] = r; e.parent = root; return e
def flatshape(name, polys, mat, th=.02, ol=.012):
    """flat signs in the xz plane, front to -y"""
    bm = bmesh.new()
    for pl in polys: bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pl])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=th); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline", smooth=False)
    if ol:
        b = bmesh.new()
        for pl in polys:
            c = [V((x, 0, z)) for x, z in pl]; n = len(c); A = sum(c[i].x * c[(i + 1) % n].z - c[(i + 1) % n].x * c[i].z for i in range(n)); q = []
            for i in range(n):
                e0 = (c[i] - c[i - 1]).normalized(); e1 = (c[(i + 1) % n] - c[i]).normalized(); s = 1 if A > 0 else -1; n0 = V((e0.z, 0, -e0.x)) * s; n1 = V((e1.z, 0, -e1.x)) * s; m = (n0 + n1); q.append(c[i] + m / max(.35, 1 + n0.dot(n1)) * ol)
            b.faces.new([b.verts.new((p.x, 0, p.z)) for p in q])
        k = T.mesh_obj(name + "_ol", b, CINK, "noline", smooth=False); k.parent = o; k.location = (0, th * .6, 0); k.visible_shadow = False
    return o
def cross(name, s, mat): w = .26 * s; k = w / math.sqrt(2); t = s * .72; return flatshape(name, [[(k, 0), (t + k / 2, t - k / 2), (t - k / 2, t + k / 2), (0, k), (-t + k / 2, t + k / 2), (-t - k / 2, t - k / 2), (-k, 0), (-t - k / 2, -t + k / 2), (-t + k / 2, -t - k / 2), (0, -k), (t - k / 2, -t - k / 2), (t + k / 2, -t + k / 2)]], mat)
TICK = [(-.95, .02), (-.62, .36), (-.20, -.08), (.72, .86), (1.02, .55), (-.20, -.72)]
def tick(name, s, mat, **k): return flatshape(name, [[(x * s, z * s) for x, z in TICK]], mat, **k)

# ================================================================ the hall
f_ = T.box("floor", (WX1 - WX0, 9, .1), ((WX0 + WX1) / 2, YB - 4.5, -.05), FLOORM); T.uv_box(f_, 1.7); f_.visible_shadow = False
w_ = T.box("bwall", (WX1 - WX0, .15, WH), ((WX0 + WX1) / 2, YB + .075, WH / 2), WALLM); uvplane(w_)
for i in range(13): q = T.box(f"wain{i}", (.98, .05, .84), (WX0 + .5 + i, YB - .025, .42 + .06), WAIN); uvplane(q)
T.box("wrail", (WX1 - WX0, .09, .07), ((WX0 + WX1) / 2, YB - .045, .94), WHT); T.box("wskirt", (WX1 - WX0, .07, .13), ((WX0 + WX1) / 2, YB - .035, .065), DRK)
LW = T.flat("lb_line", "#fff6e6")
for i, (sx, sy, x, y) in enumerate(((13, .06, 1.5, -1.62), (.06, 3.0, -1.12, -.15), (.06, 3.0, 3.1, -.15))): q = T.box(f"cl{i}", (sx, sy, .004), (x, y, .003), LW, c="noline"); q.visible_shadow = False
# pendant lamps and pennants
def pendant(n, x, y, z, m):
    e = _em(n); e.location = (x, y, z); add(e, lathe(n + "_s", [(0, .19), (.05, .19), (.10, .15), (.21, .03), (.23, -.05), (.20, -.05), (.17, .02), (0, .10)], m, "noline", 32, smooth=True), .008); add(e, T.ell(n + "_b", (.075,) * 3, (0, 0, -.03), T.flat("lb_bulb", "#fff4cf"), c="noline", seg=18, rings=12), 0); add(e, rod(n + "_c", V((0, 0, .18)), V((0, 0, 2)), .010, CINK, c="noline"), 0); fuse(e)
for i, (x, y, z) in enumerate(((-2.85, .55, 2.72), (-1.25, .55, 2.72), (3.95, .7, 2.55), (5.25, .7, 2.55))): pendant(f"pd{i}", x, y, z, (sORG, sRED, sORG, sPNK)[i])
# shelf with cups, rackets on the wall, plants, baskets in the bosses' corner
SH = _em("shelf"); SH.location = (BX, YB - .14, 1.86); pbox(SH, "sh_b", (1.50, .26, .05), (0, 0, 0), HON)
for sx in (-1, 1): pbox(SH, f"sh_k{sx}", (.05, .20, .14), (sx * .60, .03, -.09), HON)
def cup(n, root, x, k, m):
    e = _em(n); e.parent = root; e.location = (x, -.01, .025); e.scale = (k,) * 3
    add(e, lathe(n + "_a", [(0, .10), (.03, .10), (.022, .15), (.07, .20), (.10, .30), (.105, .38), (.085, .38), (.07, .26), (0, .22)], m, "noline", 28, smooth=True)); add(e, box(n + "_b", .14, .12, .10, (0, 0, .05), sDRK, .01))
    for s in (-1, 1): add(e, torus(f"{n}_h{s}", .045, .011, (s * .115, 0, .30), (math.pi / 2, 0, 0), m, c="noline", seg=20, rs=8), .004)
    fuse(e)
SILV = sf("silver", "#d5dbe8", gloss=.7); BRZ = sf("bronze", "#d98a4e", gloss=.6)
for i, (x, k, m) in enumerate(((-.50, .85, SILV), (0, 1.15, SILV), (.50, .85, BRZ))): cup(f"cup{i}", SH, x, k, m)
for i, (x, z, a) in enumerate(((BX - 1.05, 1.42, .5), (BX + 1.05, 1.42, -.5), (1.52, 1.75, .30), (-1.62 + 3.55, 1.75, -.30))):
    r_ = racket(f"rk{i}", (WALNUT, None)[i % 2]); r_.location = (x, YB - .06, z); r_.rotation_euler = (0, a, 0); r_.scale = (1.35,) * 3; fuse(r_)
def plant(n, x, y, k=1.0, seed=1):
    e = _em(n); e.location = (x, y, 0); rr = random.Random(seed); add(e, lathe(n + "_p", [(0, .30), (.15, .30), (.175, .33), (.175, .26), (.15, .25), (.11, 0), (0, 0)], sWHT, "noline", 28), .007)
    for i in range(13):
        a = math.tau * i / 13 * 2.4; L = rr.uniform(.55, .95); o_ = rr.uniform(.18, .42); bm = bmesh.new(); R = []
        for j in range(9): u = j / 8; w = .058 * math.sin(math.pi * min(1, .12 + u * .88)) ** .8; c = V((o_ * u ** 1.5, 0, .28 + L * u - .20 * u * u)); R.append([bm.verts.new(c + V((abs(s) * .02, s * w, abs(s) * .018))) for s in (-1, 0, 1)])
        for p, q in zip(R, R[1:]): [bm.faces.new((p[t], q[t], q[t + 1], p[t + 1])) for t in (0, 1)]
        bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); q = T.mesh_obj(f"{n}_l{i}", bm, sf("leaf1", "#2f9a55") if i % 2 else sf("leaf2", "#227a4a"), "noline"); q.rotation_euler = (0, 0, a); add(e, q, .005)
    e.scale = (k,) * 3; fuse(e)
for i, (x, y, k) in enumerate(((-3.25, .85, 1.25), (1.42, .95, 1.25), (BX - 1.10, .85, 1.1), (BX + 1.12, .85, 1.1), (-1.02, 1.12, .9))): plant(f"plt{i}", x, y, k, i + 3)
def basket(n, x, y, cols, seed=1, k=1.0):
    e = _em(n); e.location = (x, y, 0); e.scale = (k,) * 3; rr = random.Random(seed)
    for z, r in ((.03, .19), (.17, .215), (.33, .24)): add(e, torus(f"{n}_r{z}", r, .011, (0, 0, z), (0, 0, 0), CHROME, c="noline", seg=32, rs=8), .004)
    for i in range(16): a = math.tau * i / 16; q = rod(f"{n}_v{i}", V((.19 * math.cos(a), .19 * math.sin(a), .03)), V((.24 * math.cos(a), .24 * math.sin(a), .33)), .006, CHROME, c="noline"); q.parent = e
    fuse(e); j = 0
    for z, R_, m in ((.13, .10, 4), (.27, .125, 5), (.38, .07, 3)):
        for i in range(m): a = math.tau * i / m + z * 9; b = cball(f"{n}_b{j}", cols[j % len(cols)], .085, e, (R_ * math.cos(a), R_ * math.sin(a), z)); b.rotation_euler = [rr.uniform(0, 6) for _ in range(3)]; j += 1
basket("bk0", -3.02, -.95, ("white", "orange", "blue"), 1); basket("bk1", BX - 1.02, -.42, ("white", "orange", "blue"), 2)

# --- the stage with three chairs
PH = .42; PLX, PY0 = 1.04, .06
p_ = T.box("stage", (2 * PLX, YB - .06 - PY0, PH - .05), (0, (PY0 + YB - .06) / 2, (PH - .05) / 2), PUR); q = T.box("stage_t", (2 * PLX + .06, YB - .03 - PY0, .05), (0, (PY0 + YB - .06) / 2 - .015, PH - .025), CARP); T.uv_box(q, .9)
for i in range(7): add(_em(f"stl{i}"), _cyl(f"stl{i}_c", .036, .02, (-.90 + .30 * i, PY0 - .008, .19), T.flat("lb_bulb2", "#ffe9c0"), (math.pi / 2, 0, 0)), .008)
VX = (-.56, 0, .56); VY = .66; SEAT = .35
for i, x in enumerate(VX):
    e = _em(f"chr{i}"); e.location = (x, VY + .06, PH); m = (sTEA, sPNK, sTEA)[i]
    add(e, lathe(f"chr{i}_b", [(0, .035), (.05, .035), (.17, .012), (.18, 0), (0, 0)], sWHT, "noline", 28, smooth=True)); add(e, _cyl(f"chr{i}_s", .030, .30, (0, 0, .17), sWHT)); add(e, lathe(f"chr{i}_t", [(0, SEAT - .02), (.13, SEAT - .02), (.21, SEAT + .012), (.225, SEAT), (.19, SEAT - .05), (.08, SEAT - .075), (0, SEAT - .075)], m, "noline", 36, smooth=True))
    bm = bmesh.new(); R = []
    for j in range(17): a = DEG(lerp(15, 165, j / 16)); hh = .34 * math.sin(math.pi * j / 16) ** .5; R.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for r, z in ((.205, SEAT - .03), (.232, SEAT + hh * .5), (.250, SEAT + hh))])
    for p, r in zip(R, R[1:]): [bm.faces.new((p[t], r[t], r[t + 1], p[t + 1])) for t in (0, 1)]
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.022); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); add(e, T.mesh_obj(f"chr{i}_k", bm, m, "noline")); fuse(e)

# --- television on a wall shelf: it shows the same test, live
TVZ = 2.12; TVO = TV("tvs", w=1.06, h=.62, legs=.01, grass="#3fa04a"); TVO.root.location = (0, YB - .30, TVZ)
for o in [o for o in kids(TVO.root, []) if o.name.startswith(("tvs_a", "tvs_l"))]: bpy.data.objects.remove(o)
fuse(TVO.root); T.box("tvshelf", (1.30, .56, .05), (0, YB - .28, TVZ - .02), HON)
for sx in (-1, 1): T.box(f"tvbr{sx}", (.05, .42, .12), (sx * .50, YB - .22, TVZ - .10), HON)
SW_, SH_ = TVO.sw, TVO.sh; LN = T.flat("lb_tvl", "#f4fff0"); SCR = _em("scrset"); SCR.parent = TVO.screen
for i, (w, h, x, z) in enumerate(((SW_ * .84, .010, 0, -.15), (SW_ * .84, .010, 0, .10), (.010, .25, -SW_ * .42, -.025), (.010, .25, SW_ * .42, -.025), (.012, .32, 0, -.015))): q = box(f"scr{i}", w, .002, h, (x, -.004, z), LN); q.parent = SCR
q = box("scrsky", SW_, .002, .06, (0, -.002, SH_ / 2 - .03), T.flat("lb_tvs", "#2d6e4c")); q.parent = SCR; fuse(SCR)
TDOT = {}
for c, col in (("white", "#ffffff"), ("orange", "#ff5a26"), ("blue", "#2f6df0"), ("yellow", "#e6ff2a")): o = _cyl("td_" + c, .026, .004, (0, -.012, 0), T.flat("lb_td" + c, col), (math.pi / 2, 0, 0)); o.parent = TVO.screen; TDOT[c] = o

# --- the score board: four balls, a red cross or a green tick
SBZ = 3.10; SB = _em("sboard"); SB.location = (0, YB - .06, SBZ); pbox(SB, "sb_b", (1.84, .09, .50), (0, 0, 0), HON); pbox(SB, "sb_f", (1.74, .02, .40), (0, -.05, 0), DRK)
SIGN = {}
for i, c in enumerate(("white", "orange", "blue", "yellow")):
    x = -.645 + .43 * i; b = cball("sb_" + c, c, .135, SB, (x, -.10, 0)); b.rotation_euler = (.5, .3, .6 + i); o = cross("sx_" + c, .155, XRED) if i < 3 else tick("sx_" + c, .185, TGRN); o.parent = SB; o.location = (x + (.02 if i < 3 else .055), -.262, -.01); SIGN[c] = o

# ================================================================ the ball machine
MC = _em("mach"); MC.location = (MX, MY, 0); MR = _em("mach_r"); MR.parent = MC
add(MR, box("mc_b", .66, .48, .50, (0, 0, .39), sORG, .06), .009); add(MR, box("mc_p", .46, .03, .32, (0, -.240, .40), sWHT, .012), .005); add(MR, box("mc_bs", .60, .42, .07, (0, 0, .125), sDRK, .015), .007)
for x in (-1, 1):
    for y in (-1, 1): add(MR, _cyl(f"mc_w{x}{y}", .065, .06, (x * .23, y * .20, .067), sDRK, (math.pi / 2, 0, 0)), .006); add(MR, _cyl(f"mc_h{x}{y}", .028, .07, (x * .23, y * .20, .067), CHROME, (math.pi / 2, 0, 0)), 0)
add(MR, lathe("mc_fn", [(.10, .62), (.12, .70), (.20, .78), (.36, .98), (.385, .98), (.385, .955), (.22, .75), (.15, .67), (.14, .62)], sTEA, "noline", 44, smooth=True), .008); add(MR, _cyl("mc_fi", .34, .01, (0, 0, .945), sDRK), 0)
add(MR, _cyl("mc_g", .085, .02, (-.11, -.262, .44), sWHT, (math.pi / 2, 0, 0)), .008)
for i in range(7): a = DEG(-100 + 33.3 * i); q = rod(f"mc_t{i}", V((-.11 + math.sin(a) * .055, -.275, .44 + math.cos(a) * .055)), V((-.11 + math.sin(a) * .075, -.275, .44 + math.cos(a) * .075)), .0035, CINK, c="noline"); q.parent = MR
for i in range(4): add(MR, box(f"mc_v{i}", .15, .012, .014, (.11, -.258, .36 - .034 * i), sDRK), 0)
ND = _em("needle"); ND.parent = MR; ND.location = (-.11, -.280, .44); q = rod("nd_r", V((0, 0, -.012)), V((0, 0, .066)), .006, XRED, c="noline"); q.parent = ND
LMP = []
for i in range(3): o = add(MR, _cyl(f"mc_l{i}", .026, .02, (.04 + .068 * i, -.262, .49), LAMPOFF, (math.pi / 2, 0, 0)), .005); LMP.append(o)
BD_ = V((.90, 0, .436)).normalized(); BR = _em("barrel"); BR.parent = MR; BR.location = (.24, 0, .50); BR.rotation_euler = BD_.to_track_quat("Z", "Y").to_euler(); BLEN = .56
add(BR, lathe("br_a", [(0, 0), (.155, 0), (.155, .10), (.140, .12), (.140, .46), (.170, .48), (.170, BLEN), (.138, BLEN), (.138, .30), (0, .30)], CHROME, "noline", 40, smooth=False), .008); add(BR, _cyl("br_r", .162, .05, (0, 0, .20), sRED), .006); add(BR, _cyl("br_d", .137, .01, (0, 0, .33), CINK), 0)
MUZ = V((MX, MY, 0)) + V((.24, 0, .50)) + BD_ * BLEN
LV = _em("lever"); LV.parent = MR; LV.location = (-.35, -.10, .50); add(LV, rod("lv_r", V((0, 0, 0)), V((0, 0, .40)), .016, CHROME, c="noline"), .005); add(LV, T.ell("lv_k", (.046,) * 3, (0, 0, .41), sRED, c="noline", seg=20, rings=14)); add(MR, _cyl("lv_p", .055, .05, (-.345, -.10, .50), sDRK, (0, math.pi / 2, 0)))
fuse(MR, (ND, BR, LV, *[o for o in LMP])); fuse(BR); fuse(LV); fuse(ND)
HOP = []; rr = random.Random(4); R_ = .108; cl_ = ("white", "orange", "blue", "white", "blue", "orange", "white", "orange", "blue", "orange", "white")
for i in range(11):
    a, q, z = (math.tau * i / 7, .235, .985) if i < 7 else (math.tau * (i - 7) / 4 + .5, .120, 1.12); b = cball(f"hp{i}", cl_[i], R_, MR, (q * math.cos(a), q * math.sin(a), z)); b.rotation_euler = [rr.uniform(0, 6) for _ in range(3)]; HOP.append((b, V(b.location), i * 1.7))
HTOP = V((MX, MY, 1.26))
YB0 = cball("yb0", "yellow", .125)

# ================================================================ the bosses' desk
DK = _em("desk"); DK.location = (BX, 0, 0); SL = DEG(33); DZ = .60; TOPB = _em("dtop"); TOPB.parent = DK; TOPB.location = (0, 0, DZ); TOPB.rotation_euler = (SL, 0, 0)
DW, DH = .92, .80; add(TOPB, box("dk_b", DW, DH, .05, (0, 0, -.030), sf("dkw", "#b5653c"), .012), .008); add(TOPB, box("dk_l", DW, .04, .05, (0, -DH / 2 + .02, .018), sf("dkw2", "#8a4a30"), .008)); add(TOPB, box("dk_p", .82, .70, .008, (0, .01, .001), sWHT), .004)
for sx in (-1, 1):
    add(DK, rod(f"dk_l{sx}", V((sx * .36, -.27, 0)), V((sx * .36, .24, DZ + .08)), .024, sf("dkw2", "#8a4a30"), c="noline")); add(DK, rod(f"dk_m{sx}", V((sx * .36, .27, 0)), V((sx * .36, -.24, DZ - .22)), .024, sf("dkw2", "#8a4a30"), c="noline"))
add(DK, rod("dk_x", V((-.36, 0, .27)), V((.36, 0, .27)), .018, sf("dkw2", "#8a4a30"), c="noline"))
T.box("crate", (.50, .44, .30), (BX, .84, .15), HON)
PRT = _em("print"); PRT.parent = TOPB; PRT.location = (0, .01, .006); PRT.rotation_euler = (-math.pi / 2, 0, 0)      # local x right, z up the page, front to -y (= out of the page)
q = _cyl("pr_o", .262, .002, (0, 0, 0), CINK, (math.pi / 2, 0, 0)); q.parent = PRT; q.data.polygons.foreach_set("use_smooth", [False] * len(q.data.polygons)); q = _cyl("pr_y", .250, .002, (0, -.0015, 0), T.flat("lb_pry", "#dcf52a"), (math.pi / 2, 0, 0)); q.parent = PRT
for s in (-1, 1):
    pts = [V((s * (.33 - .20 * math.cos(t)), -.004, .20 * math.sin(t) * 1.08)) for t in [lerp(-1.02, 1.02, i / 16) for i in range(17)]]
    pts = [p for p in pts if math.hypot(p.x, p.z) < .247]
    for i, (a, b) in enumerate(zip(pts, pts[1:])): q = rod(f"pr_s{s}{i}", a, b, .009, SEAM["yellow"], c="noline"); q.parent = PRT; q.scale.y = q.scale.x
fuse(DK, (TOPB,)); fuse(TOPB, (PRT,)); fuse(PRT)
TK = tick("stick", .235, TGRN2, th=.004, ol=.014); TK.parent = PRT; TK.location = (.02, -.012, -.01); RG = torus("sring", .300, .014, (0, -.008, 0), (math.pi / 2, 0, 0), TGRN2, c="noline", seg=64, rs=8); RG.parent = PRT; TK.visible_shadow = RG.visible_shadow = False
ST = _em("stamp"); ST.rotation_mode = "QUATERNION"      # root = middle of the rubber face, handle along +z, cross bar along x
add(ST, _cyl("sp_r", .315, .035, (0, 0, .0185), sGRN), .006); add(ST, _cyl("sp_b", .335, .085, (0, 0, .078), sf("spw", "#d98a4a", gloss=.3)), .008); add(ST, _cyl("sp_c", .345, .018, (0, 0, .125), sRED), .005); add(ST, lathe("sp_h", [(0, .30), (.045, .30), (.035, .22), (.06, .15), (.09, .12), (0, .12)], sf("spw", "#d98a4a"), "noline", 28, smooth=True)); add(ST, rod("sp_x", V((-.20, 0, .30)), V((.20, 0, .30)), .027, sRED, c="noline"))
for s in (-1, 1): add(ST, T.ell(f"sp_k{s}", (.038,) * 3, (s * .20, 0, .30), sRED, c="noline", seg=16, rings=12))
for o in list(kids(ST, [])):
    if "sp_r" in o.name or "sp_b" in o.name or "sp_c" in o.name:
        pass
fuse(ST); GRIP = .145

# ================================================================ cast
VW = [local("va", "#e2466a", "#2b2430", 8), local("vb", "#3f86e6", "#b5562a", 5), local("vc", "#ff8a3c", "#5a3a26", 11)]
T1 = tester("ta", "#c9853a", 7); T2 = tester("tb", "#3a2a30", 4)
BO1 = gent("oa", 6, shirt="#2c5fae", hat="#8a5634", band="#ffd9a0"); BO2 = gent("ob", 3, shirt="#b8443f", hat="#f3e7cf", band="#2c4a8f")
CAST = [*VW, T1, T2, BO1, BO2]
CB = _em("clip"); add(CB, box("cb_b", .22, .014, .29, (0, 0, 0), HONS := sf("cbw", "#a8623a"), .006), .005); add(CB, box("cb_p", .19, .004, .24, (0, -.010, -.012), sWHT), 0); add(CB, box("cb_c", .09, .020, .035, (0, -.010, .135), CHROME, .006), .003)
for i in range(4): add(CB, box(f"cb_l{i}", .12, .003, .008, (.012, -.0135, .07 - .045 * i), CINK), 0); add(CB, _cyl(f"cb_d{i}", .010, .003, (-.072, -.0135, .07 - .045 * i), (WBALL, OBALL, UBALL, YBALL)[i], (math.pi / 2, 0, 0)), 0)
fuse(CB); PN = _em("pen"); add(PN, rod("pn_r", V((0, 0, -.05)), V((0, 0, .09)), .009, sRED, c="noline"), .004); fuse(PN)
PF = puffs(9); SW = [star(f"dz{i}", c) for i, c in enumerate(("#ffd84a", "#ff7fa6", "#ffd84a", "#7fe0ff", "#ffd84a"))]
for o in SW: _hull(o, .16, taper=0.0); bpy.data.objects[o.name + "_ol"].location.y = .1; o.visible_shadow = False
HB = cball("hb", "yellow", .17)

# ================================================================ the four test balls and their trails
BR_ = .125; FLY = {c: cball("fly_" + c, c, BR_ * (1.12 if c == "yellow" else 1)) for c in ("white", "orange", "blue", "yellow")}
class Trail:
    N = 14
    def __init__(s, name, col, a):
        bm = bmesh.new(); vs = [[bm.verts.new((0, 0, 0)) for _ in range(2)] for _ in range(s.N + 1)]
        for a_, b in zip(vs, vs[1:]): bm.faces.new((a_[0], a_[1], b[1], b[0]))
        s.o = T.mesh_obj(name, bm, T.flat("lb_tr" + name, col, 1.0, alpha=a), "noline", smooth=False); s.o.visible_shadow = False
    def set(s, pf, f, f0, n, w):
        """pf(f) = world path; ribbon over the last n frames, widest at the ball"""
        g = max(f0, f - n)
        if f <= f0 + .3 or w <= 0: s.o.hide_render = True; return
        s.o.hide_render = False; c = cam.matrix_world.translation; P_ = [pf(lerp(g, f, i / s.N)) for i in range(s.N + 1)]; v = s.o.data.vertices
        for i, p in enumerate(P_): t = P_[min(s.N, i + 1)] - P_[max(0, i - 1)]; sd = t.cross(c - p); sd = sd.normalized() if sd.length > 1e-6 else V((0, 0, 1)); q = p + (p - c).normalized() * .02; k = w * (i / s.N) ** .8; v[2 * i].co = q - sd * k; v[2 * i + 1].co = q + sd * k
        s.o.data.update()
TR = {c: Trail("tr" + c, h, a) for c, h, a in (("white", "#ffffff", .45), ("orange", "#ff7a4a", .50), ("blue", "#4f86ff", .50), ("yellow", "#e8ff3a", .55))}
def arc(p, q, H, u): r = p.lerp(q, u); r.z += 4 * H * u * (1 - u); return r
FLO = V((.88, -.17, BR_)); OUT = V((2.4, -.5, BR_))
HX = V((0.02, VY - .245, PH - .21 + 1.155 + .13 + .06))      # on the forehead of the middle viewer
def p_two(f, f0, f1, H, hop=.55, dur=15, q=FLO):
    if f <= f1: return arc(MUZ - BD_ * .15, q, H, (f - f0) / (f1 - f0))
    return arc(q, OUT, hop, (f - f1) / dur)
def p_blue(f):
    if f <= B_HIT: return arc(MUZ - BD_ * .15, HX + V((0, -BR_, 0)), .42, (f - B_FIRE) / (B_HIT - B_FIRE))
    return arc(HX + V((0, -BR_, 0)), V((1.75, -1.3, .9)), .95, (f - B_HIT) / (B_END - B_HIT))
PATH = {"white": (lambda f: p_two(f, W_FIRE, W_END, 1.22), W_FIRE, W_END + 9), "orange": (lambda f: p_two(f, O_FIRE, O_END, 1.30), O_FIRE, O_END + 9), "blue": (p_blue, B_FIRE, B_END), "yellow": (lambda f: p_two(f, Y_FIRE, Y_END, 1.34, 1.05, 21), Y_FIRE, Y_END + 13)}
HITS = {"white": W_END, "orange": O_END, "blue": B_HIT, "yellow": Y_END}
def fly(f):
    for c, b in FLY.items():
        pf, a, z = PATH[c]; on = a <= f <= z; r = b["r"]
        if not on: b.location = (0, 0, -9); TR[c].o.hide_render = True; TDOT[c].hide_render = True; continue
        p = pf(f); b.location = p; h = abs(f - HITS[c]); sq = max(0, 1 - h / 1.6); b.rotation_mode = "XYZ"
        if c == "blue": b.scale = (r * (1 + .18 * sq), r * (1 - .28 * sq), r * (1 + .18 * sq))
        else: b.scale = (r * (1 + .22 * sq), r * (1 + .22 * sq), r * (1 - .32 * sq)); b.location.z -= r * .32 * sq
        b.rotation_euler = (0, 0, 0) if sq > 0 else (.4 * (f - a), .55 * (f - a), .3)
        TR[c].set(pf, f, a if f < HITS[c] + 1 else HITS[c], 6 if c == "yellow" else 5, r * .86)
        x = max(-1, min(1, p.x / 1.2)); TDOT[c].hide_render = f > HITS[c] + 4; TDOT[c].location = (x * SW_ * .45, -.012, -.17 + (p.z - .1) * .16)
def yellow_eye(f): return PATH["yellow"][0](min(max(f, Y_FIRE), Y_END + 11))

# ================================================================ raining balls: a small simulation, so that they bounce off floor, stage, heads, hats and each other
RR = .092
def dance_pos(i, f):
    """(x, y, floor, hop, sway) of dancer i"""
    x, y, z, ph = ((-.70, .32, PH, 0), (0, .36, PH, .5), (.70, .32, PH, 0), (-.37, -.78, 0, .5), (.37, -.72, 0, 0))[i]; t = (f - D_B) / BEAT + ph; hop = abs(math.sin(math.pi * t)); return x + .035 * math.sin(math.pi * t), y, z, hop, math.sin(math.pi * t)
HOPH = (.13, .17, .13, .11, .12)
class Rain:
    def __init__(s, name, n, seed, f0, f1, spawn, area, zt, heads, floors, wall, damp=.62):
        r = np.random.default_rng(seed); s.f0 = f0; s.b = [cball(f"{name}{i}", "yellow", RR) for i in range(n)]; s.spin = r.uniform(-.5, .5, (n, 3)); s.rot0 = r.uniform(0, 6, (n, 3)); born = np.sort(r.uniform(f0, spawn, n)); p = np.stack([r.uniform(area[0], area[1], n), r.uniform(area[2], area[3], n), np.full(n, zt)], 1); near = p[:, 1] < -.60; p[near, 0] = np.where(p[near, 0] < 0, -1, 1) * r.uniform(.72, 1.15, near.sum()) + (area[0] + area[1]) / 2; v = np.stack([r.normal(0, .18, n), r.normal(0, .3, n), np.full(n, -2.2)], 1); s.pos = {}; s.on = {}; SUB = 6; dt = 1 / 30 / SUB; g = 8.5
        for f in range(f0, f1 + 1):
            for q in range(SUB):
                ft = f - 1 + (q + 1) / SUB; a = born <= ft; v[a, 2] -= g * dt; p[a] += v[a] * dt
                d = p[:, None] - p[None]; L = np.linalg.norm(d, axis=2) + np.eye(n) * 9; hit = (L < 2 * RR) & a[:, None] & a[None]
                for i, j in zip(*np.where(np.triu(hit))):
                    m = d[i, j] / max(L[i, j], 1e-5); o = 2 * RR - L[i, j]; p[i] += m * o / 2; p[j] -= m * o / 2; w = (v[i] - v[j]) @ m
                    if w < 0: v[i] -= .75 * w * m; v[j] += .75 * w * m
                for c, R, low in heads(ft):          # low: a body column under the sphere
                    c = np.array(c); e = p - c
                    if low: e[:, 2] = np.where(e[:, 2] < 0, 0, e[:, 2])
                    l = np.linalg.norm(e, axis=1); 
                    for i in np.where((l < R + RR) & a)[0]:
                        m = e[i] / l[i] if l[i] > 1e-4 else np.array((0, -1., 0)); p[i] += m * (R + RR - l[i]); w = v[i] @ m
                        if w < 0: v[i] -= (1 + .55) * w * m
                for k in floors:                     # (kind, data)
                    if k[0] == "floor": z = np.full(n, k[1] + RR); u = np.ones(n, bool); m = np.array((0, 0, 1.))
                    elif k[0] == "box":
                        _, x0, x1, y0, y1, h = k; u = (p[:, 0] > x0 - RR) & (p[:, 0] < x1 + RR) & (p[:, 1] > y0 - RR) & (p[:, 1] < y1 + RR) & (p[:, 2] < h + RR) & a
                        for i in np.where(u)[0]:
                            if p[i, 2] > h - .06: p[i, 2] = h + RR; v[i, 2] = abs(v[i, 2]) * damp; v[i, :2] *= .97
                            else:
                                o = (p[i, 0] - (x0 - RR), (x1 + RR) - p[i, 0], p[i, 1] - (y0 - RR)); j = int(np.argmin(o)); p[i, (0, 0, 1)[j]] += (-1, 1, -1)[j] * o[j]; v[i, (0, 0, 1)[j]] *= -.4
                        continue
                    else:                            # tilted plate: centre, normal, half sizes along x and up the slope
                        _, c, m, hx, hs = k; c = np.array(c); m = np.array(m); t_ = np.array((0, m[2], -m[1])); e = p - c; h = e @ m; u = (abs(e[:, 0]) < hx) & (abs(e @ t_) < hs) & (h < RR) & (h > -.10) & a
                        for i in np.where(u)[0]:
                            p[i] += m * (RR - h[i]); w = v[i] @ m
                            if w < 0: v[i] -= (1 + damp) * w * m
                        continue
                    u = (p[:, 2] < z) & a; p[u, 2] = z[u]; w = v[:, 2] < 0; v[u & w, 2] *= -damp; v[u, :2] *= .985
                u = (p[:, 1] > wall - RR) & a; p[u, 1] = wall - RR; v[u, 1] *= -.5
            s.pos[f] = p.copy(); s.on[f] = a.copy()
    def show(s, f):
        P_ = s.pos.get(f)
        for i, b in enumerate(s.b):
            if P_ is None or not s.on[f][i]: b.location = (0, 0, -9); continue
            b.location = P_[i]; b.rotation_euler = s.rot0[i] + s.spin[i] * (f - s.f0) * .6
def heads_d(f):
    out = []
    for i in range(5):
        x, y, z, h, _ = dance_pos(i, f); zz = z + HOPH[i] * h; out += [((x, y, zz + 1.16), .285, False), ((x, y, zz + .80), .17, True)]
        if i >= 3: out.append(((x, y, zz + 1.36), .27, False))
    out += [((x, VY + .06, PH + .45), .26, True) for x in VX]; out.append(((dance_pos(3, f)[0], -1.07, HOPH[3] * dance_pos(3, f)[3] + .76), .20, False)); return out
def in_c(f): return C0 <= f < D0
BOX_ = .635                          # the bosses stand this far to the side
def heads_c(f):
    return [((BX - BOX_, .12, 1.20), .29, False), ((BX + BOX_, .12, 1.20), .29, False), ((BX - BOX_, .12, 1.40), .27, False), ((BX + BOX_, .12, 1.40), .27, False), ((BX - BOX_, .12, .8), .17, True), ((BX + BOX_, .12, .8), .17, True), ((BX, .82, 1.50), .29, False), ((BX, .82, 1.1), .17, True), ((BX, -.02, stamp_at(f)[0].z + .06), .37, False)]
NRM = V((0, -math.sin(SL), math.cos(SL))); PAGE = V((BX, 0, DZ)) + Matrix.Rotation(SL, 3, "X") @ V((0, .01, .006))
def stamp_at(f):
    """(middle of the rubber face, tilt 0..1 from level to the slope of the page)"""
    hover = V((BX, -.03, .90 + .035 * math.sin((f - 633) * .55))); top = V((BX, .02, 1.14)); hit = PAGE + NRM * .006
    p = key(f, ((C_UP, hover), (C_TOP, top), (C_DOWN, top + V((0, .02, .03))), (C_SLAM, hit), (C_LIFT, hit), (C_LIFT + 6, V((BX, .10, 1.10))))); return p, key(f, ((C_UP, .85), (C_TOP, .25), (C_DOWN, .15), (C_SLAM, 1.), (C_LIFT, 1.), (C_LIFT + 6, .10)))
RAIN_D = Rain("rd", 150, 5, 652, F1, 715, (-1.25, 1.25, -2.3, .9), 4.3, heads_d, (("floor", 0), ("box", -PLX, PLX, PY0, YB, PH)), YB - .05)
RAIN_C = Rain("rc", 34, 8, C_RAIN - 14, D0 + 1, D0, (BX - 1.0, BX + 1.0, -1.1, .7), 4.0, heads_c, (("floor", 0), ("tilt", tuple(PAGE), tuple(NRM), DW / 2, DH / 2)), YB - .05)

# ================================================================ acting
def follow(a, p, ky=.95, kn=.75):
    """head angles that turn the face to a world point"""
    d = Matrix.Rotation(-a.yaw, 3, "Z") @ (V(p) - W3(a, (0, 0, 1.155))); y = max(-.78, min(.78, math.atan2(d.x, max(.25, -d.y)) * ky)); n = max(-.42, min(.40, -math.atan2(d.z, math.hypot(d.x, d.y)) * kn)); return y, n
def point_at(a, s, p, L=.385):
    sh = W3(a, (.105 if s == "L" else -.105, 0, .872)); d = V(p) - sh; d.y *= .45; cr = -d.x if s == "L" else d.x; d.z *= lerp(1, .12, ss((cr - .05) / .4)); d.x += .10 if s == "L" else -.10; return sh + d.normalized() * L
def lk_(y): return -1 if y < -.22 else 1 if y > .22 else 0
def sit(i): a = VW[i]; a.at(VX[i], VY, 0, PH - .21); return a
LEGS = tuple((x, y + .02, .21 + .0) for x, y, _ in SIT)
def viewers(f):
    C.ARM_L = .20
    for i in range(3):
        a = sit(i); LAP = {"L": W3(a, (.15, -.20, .60)), "R": W3(a, (-.15, -.20, .60))}; al, ar = LAP["L"], LAP["R"]; look = None; k = dict(); lean = .02
        # where each one looks while the ball flies: always somewhere else
        w = ss((f - W_FIRE - 3) / 4) * (1 - ss((f - W_X - 1) / 4)); o = ss((f - O_FIRE + 1) / 4) * (1 - ss((f - O_X - 1) / 4)); b = ss((f - B_FIRE) / 4) * (1 - ss((f - B_HIT - 2) / 3)); y = ss((f - Y_FIRE + 2) / 4)
        yw = (-.62, .15, -.55)[i] * w + (.10, -.72, .72)[i] * 0; nw = (.05, .30, -.30)[i] * w
        yo = (-.70, -.70, -.70)[i] * ss((f - O_FIRE - 5) / 5) * (1 - ss((f - O_X - 1) / 4)); no = (-.10, .10, -.20)[i] * o
        yb = (-.60, .0, .60)[i] * b; nb_ = (.28, .02, .28)[i] * b; late = ss((f - B_HIT - 2) / 4) * (1 - y); yb += (.62, 0, -.62)[i] * late
        yaw = yw + yo + yb; nod = nw + no + nb_; tilt = .03 * math.sin(f * .11 + i * 2); ex = ("smile", "neutral", "smile")[i]
        if f < W_FIRE + 4: ex = ("smile", "smile", "neutral")[i]
        elif f < W_X: ex = ("skeptical", "confused", "skeptical")[i]
        elif f < O_FIRE + 1: ex = "confused"; sh = bump(f, W_X + 3, 6); al = al.lerp(W3(a, (.32, -.12, .86)), sh); ar = ar.lerp(W3(a, (-.32, -.12, .86)), sh); tilt += (.12, -.14, .12)[i] * sh
        elif f < O_X:
            ex = ("skeptical", "shock", "skeptical")[i]; q = ss((f - O_FIRE - 1) / 5)
            if i == 1: al = al.lerp(point_at(a, "L", V((-3, -1, 1.2))), 0); ar = ar.lerp(point_at(a, "R", V((-2.5, -1.4, 1.5))), q)
            if i != 1: ar = ar.lerp(W3(a, (-.20, -.27, 1.24)), q)      # hand over the eyes
        elif f < B_HIT: ex = "confused" if f < O_X + 4 else ("skeptical", "bored", "skeptical")[i]; q = 1 - ss((f - O_X) / 5); ar = ar.lerp(point_at(a, "R", V((-2.5, -1.4, 1.5))) if i == 1 else W3(a, (-.20, -.27, 1.24)), q)
        else: ex = "shock" if i != 1 else ("pained" if f < B_HIT + 3 else "lb_dizzy")
        if i == 1 and f >= B_HIT:
            d = f - B_HIT; e = math.exp(-d / 4.5); nod = nod * 0 - .42 * e * math.cos(d * .45); lean = -.16 * e; tilt += .13 * math.sin(d * .55) * ss(d / 4) * (1 - y); up = e; al = al.lerp(W3(a, (.36, -.08, 1.0)), up); ar = ar.lerp(W3(a, (-.36, -.08, 1.0)), up)
        if y > 0:                        # the yellow one: every head and both arms glued to it
            p = yellow_eye(f - 1); fy, fn = follow(a, p); yaw = lerp(yaw, fy, y); nod = lerp(nod, fn, y); tilt *= 1 - y; lean = lerp(lean, .04, y); ex = "lb_awe" if f < Y_TICK + 3 else "grin"
            pa = p + V((0, 0, .05)); al = al.lerp(point_at(a, "L", pa), y); ar = ar.lerp(point_at(a, "R", pa), y)
        a.pose(f, ex, armL=al, armR=ar, legs=LEGS, look=lk_(yaw), nb=f >= B_HIT, head_yaw=yaw, head_nod=nod, head_tilt=tilt, lean=lean, bob=.010 * math.sin(f * .16 + i) + .02 * bump(f, Y_TICK + 5, 5), poles={"L": V((.45, .15, -.25)), "R": V((-.45, .15, -.25))})
    h = head(VW[1]) + V((0, 0, .30)); k = ss((f - B_HIT - 2) / 3) * (1 - ss((f - Y_FIRE - 1) / 4)); 
    for i, o in enumerate(SW):
        q = math.tau * i / 5 + f * .24; o.location = h + V((math.cos(q) * .27, math.sin(q) * .20, .03 * math.sin(q * 2 + 1))); o.scale = (.055 * k,) * 3; o.rotation_euler = (0, f * .1 + i, 0); o.hide_render = k < .05; [setattr(z, "hide_render", k < .05) for z in o.children]
FIRES = (W_FIRE, O_FIRE, B_FIRE, Y_FIRE)
def machine(f):
    w = sum(math.exp(-(f - q) / 3.0) * math.cos((f - q) * 1.2) for q in FIRES if f >= q); hum = ss((f - T_DROP) / 8); pre = bump(f, W_FIRE - 1, 4)
    MR.scale = (1 + .05 * pre - .02 * w, 1, 1 - .07 * pre + .05 * w); MR.location = (-.05 * max(0, w), 0, 0); MR.rotation_euler = (0, .010 * hum * math.sin(f * 2.1) - .05 * max(0, w), 0)
    BR.scale = (1 + .10 * max(0, w), 1 + .10 * max(0, w), 1 - .18 * max(0, w)); ND.rotation_euler = (0, DEG(lerp(-95, 80, ss((f - T_DROP) / 18))) + .08 * hum * math.sin(f * 1.7), 0)
    LV.rotation_euler = (DEG(lever(f)) * .35, -DEG(lever(f)), 0)
    for i, o in enumerate(LMP): o.data.materials[0] = (XRED, T.flat("lb_lo", "#ffb02e"), TGRN)[i] if (f // 4 + i) % 3 == 0 and f > T_DROP else LAMPOFF
    j = .010 * hum + .03 * math.exp(-max(0, f - T_DROP) / 4) * (f >= T_DROP)
    for b, p, ph in HOP: b.location = p + V((0, 0, j * abs(math.sin(f * .8 + ph))))
def lever(f): return lerp(8, 72, ss((f - T_LEVER) / (T_LEND - T_LEVER))) - 64 * ss((f - W_FIRE - 6) / 6)
def knob(f): bpy.context.view_layer.update(); return LV.matrix_world @ V((0, 0, .41))
def testers(f):
    a = T1; a.at(MX - .62, MY + .12, 28); C.ARM_L = .33; hi = HTOP + V((-.10, -.06, .17)); low = HTOP.copy(); bp = key(f, ((F0 + 2, hi), (T_DROP - 5, hi + V((.05, 0, .04))), (T_DROP, low))); k = knob(f)
    if f <= T_DROP: bp.z += .015 * math.sin(f * .5) * (f < T_DROP - 5)
    hy = bp + V((-.112, -.05, -.062)); rest = W3(a, (.24, -.12, .60)); hl = hy if f <= T_DROP + 1 else key(f, ((T_DROP + 1, hy), (T_DROP + 8, k + V((-.02, -.02, .055))))) if f < T_DROP + 8 else k + V((-.02, -.02, .055))
    if f > W_FIRE + 1: hl = key(f, ((W_FIRE + 1, k + V((-.02, -.02, .055))), (W_FIRE + 9, W3(a, (.32, -.10, 1.28)))))
    pull = ss((f - T_LEVER) / 5) * (1 - ss((f - W_FIRE) / 5)); q = hy if f < T_DROP + 2 else k if f < W_FIRE else MUZ + V((1, 0, .8)); y, n = follow(a, q)
    a.pose(f, "smile" if f < T_DROP + 6 else "grin" if f > W_FIRE else "smug", armL=hl, armR=W3(a, (-.24, -.08, .60 + .05 * pull)), look=1, head_yaw=y, head_nod=n * .7, lean=.10 * pull, bob=-.05 * pull, head_tilt=.03 * math.sin(f * .1), poles={"L": V((.4, .1, -.35)), "R": V((-.45, .15, -.2))})
    a = T2; a.at(MX + .68, MY + .72, -24); C.ARM_L = .20; w = .5 + .5 * math.sin(f * .9); wr = ss((f - F0) / 3) * (1 - ss((f - T_LEVER + 4) / 4)); c = W3(a, (-.09, -.27, .90)); hr = W3(a, (-.19, -.25, .82)); hl = W3(a, (.03 + .03 * w, -.31, .86 + .02 * w)).lerp(W3(a, (.26, -.16, .92)), 1 - wr); up = bump(f, W_FIRE + 3, 8)
    y, n = follow(a, c if f < T_LEVER - 4 else V(MUZ) if f < W_FIRE else PATH["white"][0](f)); y0, n0 = follow(a, c); g = ss((f - T_LEVER + 6) / 6); y, n = lerp(y0, y, g), lerp(n0, n, g)
    a.pose(f, "neutral" if f < T_LEVER - 4 else "lb_awe", armL=hl, armR=hr, look=lk_(y), head_yaw=y, head_nod=n * .8, bob=.03 * up, head_tilt=.03 * math.sin(f * .1 + 1), poles={"L": V((.45, .1, -.3)), "R": V((-.45, .1, -.3))}); L, R = a.ch.hand_world("L"), a.ch.hand_world("R")
    CB.location = R + Matrix.Rotation(a.yaw, 3, "Z") @ V((.10, -.012, .06)); CB.rotation_euler = (-.55, .12, a.yaw + math.pi * 0 + .45); PN.location = L; PN.rotation_euler = (.5, .4 + .15 * w, a.yaw)
    if f <= T_DROP: YB0.parent = None; YB0.location = bp; YB0.rotation_euler = (.3, .5, 0); YB0.scale = (.125,) * 3
    else: d = f - T_DROP; s = .16 * math.exp(-d / 2.5) * math.cos(d * 1.3); YB0.location = low + V((0, 0, .02 * abs(math.sin(f * .8)) - .06 * max(0, s))); YB0.scale = (.125 * (1 + s * .6), .125 * (1 + s * .6), .125 * (1 - s))
def bosses(f):
    p, t = stamp_at(f); ST.location = p; ax = V((0, 0, 1)).lerp(NRM, t).normalized(); ST.rotation_quaternion = V((0, 0, 1)).rotation_difference(ax); done = f >= C_SLAM
    TK.hide_render = RG.hide_render = not done; [setattr(o, "hide_render", not done) for o in TK.children]
    d = f - C_SLAM; j = math.exp(-d / 3) * math.cos(d * 1.4) if d >= 0 else 0; DK.scale = (1 + .02 * j, 1, 1 - .06 * max(0, j)); up = bump(f, C_TOP + 2, 9); win = ss((f - C_LIFT - 1) / 6); agree = bump(f, 639, 6); dn = ss((f - C_DOWN) / 3) * (1 - ss((f - C_LIFT - 1) / 4))
    for a, s, hn, i in ((BO1, -1, "L", 0), (BO2, 1, "R", 1)):
        C.ARM_L = .37; a.at(BX + s * BOX_, .12, -s * 24); g = p + ax * .30 + V((s * .20, 0, 0)) + ax * .040; hip = W3(a, (s * .23, -.02, .62)); fist = W3(a, (s * .30, -.10, 1.02 + .06 * math.sin(f * .9 + i))); fr = hip.lerp(fist, win); eye = PAGE if f < 636 or f >= C_DOWN else V((BX - s * .5, .1, 1.18)) if f < C_UP + 1 else p
        y0, n0 = follow(a, PAGE); y1, n1 = follow(a, V((BX - s * .5, .0, 1.15))); y2, n2 = follow(a, p + V((0, 0, .1))); y3, n3 = follow(a, V((BX - s * .1, -3.0, 1.5))); wa = ss((f - 634) / 4) * (1 - ss((f - C_UP) / 4)); wb = ss((f - C_UP) / 4) * (1 - ss((f - C_DOWN) / 3)); wc = ss((f - C_LIFT - 5) / 5); y = lerp(lerp(lerp(y0, y1, wa), y2, wb), y3, wc); n = lerp(lerp(lerp(n0, n1, wa), n2 * .6, wb), n3, wc) ; y = max(-.24, min(.24, y)); n = max(-.30, min(.18, n)) + .26 * agree * math.sin((f - 633) * 1.0)
        ex = ("neutral", "skeptical")[i] if f < C_UP else "angry" if f < C_SLAM else "shock" if f < C_LIFT else "grin"
        arms = {("armL" if hn == "L" else "armR"): g, ("armR" if hn == "L" else "armL"): fr}
        a.pose(f, ex, look=lk_(y), nb=f > C_UP, head_yaw=y, head_nod=n, lean=.08 * up * -1 + .16 * dn, bob=.03 * up - .05 * dn + .012 * win * math.sin(f * .6 + i), head_tilt=.05 * win * math.sin(f * .4 + i) + .10 * s * agree, poles={"L": V((.45, .1, -.3)), "R": V((-.45, .1, -.3))}, **arms)
        e = (a.ch.hand_world(hn) - g).length
        if e > .02: print(f"REACH {f} boss{i} {e:.3f}", flush=True)
    a = T1; C.ARM_L = .20; hp = ss((f - C_SLAM) / 3); hop = abs(math.sin((f - C_SLAM) * .32)) * hp; a.at(BX, .82, 0, .30 + .10 * hop); hl, hr = W3(a, (.17, -.20, .84)), W3(a, (-.17, -.20, .84)); a.pose(f, "worried" if f < C_SLAM else "lb_awe" if f < C_LIFT + 4 else "laugh", armL=hl.lerp(W3(a, (.36, -.04, 1.12)), hp), armR=hr.lerp(W3(a, (-.36, -.04, 1.12)), hp), look=0, head_nod=.10 * (1 - hp), head_tilt=.06 * math.sin(f * .3), bob=0)
def dancers(f):
    for i, a in enumerate((*VW, BO1, BO2)):
        x, y, z, h, s = dance_pos(i, f); H = HOPH[i]; a.at(x, y, 10 * s, z + H * h); C.ARM_L = .20; sq = (1 - h) ** 3; k = .10 * h; w = math.sin(math.pi * 2 * (f - D_B) / BEAT + i)
        legs = ((.095 + .07 * h, -.02 - .10 * h * (s > 0), .03 * h + k * (s > 0)), (-.095 - .07 * h, -.02 - .10 * h * (s <= 0), .03 * h + k * (s <= 0)))
        if i == 3:                       # this boss hugs a yellow ball
            c = W3(a, (0, -.29, .76 - .05 * sq)); HB.location = c; HB.rotation_euler = (.4, .3 + .1 * s, .5 + 10 * DEG(s)); al, ar = c + V((.180, -.02, -.02)), c + V((-.180, -.02, -.02))
        else: al = W3(a, (.33, -.06, 1.10 + .10 * w)); ar = W3(a, (-.33, -.06, 1.10 - .10 * w))
        a.pose(f, ("laugh", "grin", "laugh", "grin", "laugh")[i], armL=al, armR=ar, legs=legs, look=0, nb=True, bob=-.05 * sq, squash=1 - .06 * sq, head_tilt=.13 * s, head_nod=-.08, breathe=False, poles={"L": V((.5, .1, -.1)), "R": V((-.5, .1, -.1))})
def face_puffs():
    for o in PF: o.rotation_euler.z = 0
def everything(o, out):
    out.append(o); [everything(c, out) for c in o.children]; return out
_ALL = {}
def park(roots, off):
    """leave things that are out of the picture out of the render: the ink pass needs a lot of memory for every mesh"""
    for q in roots:
        for o in _ALL.setdefault(q.name, everything(q, [])): o.hide_render = off
def area(o): return (o.matrix_world @ V(o.bound_box[0]) + o.matrix_world @ V(o.bound_box[6])).x / 2 if o.type == "MESH" else o.matrix_world.translation.x
SETS = {}
def cull(f):
    if not SETS:
        bpy.context.view_layer.update(); mv = {q.name for a in CAST for q in everything(a.ch.root, [])}
        for o in bpy.data.objects:
            if o.parent is None and o.type in ("MESH", "EMPTY") and o.name not in mv and (o.type == "EMPTY" or max(o.dimensions) < 3) and o not in PF and o not in SW and o not in (CB, PN, YB0, HB, ST) and o.location.z > -5 and not o.name.startswith(("tr", "rd", "rc", "fly_")): x = area(o); SETS.setdefault("desk" if x > 2.6 else "mach" if x < -1.15 else "mid", []).append(o)
    park(SETS["desk"], not in_c(f)); park(SETS["mid"], in_c(f)); park(SETS["mach"], f >= C0 or f > W_FIRE + 16)
def signs(f):
    for c, t in (("white", W_X), ("orange", O_X), ("blue", B_X), ("yellow", Y_TICK)):
        u = f - t; o = SIGN[c]; on = u >= 0; k = 1 + .9 * math.exp(-u / 1.6) if on else 1; o.hide_render = not on; [setattr(q, "hide_render", not on) for q in o.children]; o.scale = (k,) * 3
        if c == "yellow" and on: k = 1 + .06 * math.sin(u * .5); o.scale = tuple(q * k for q in o.scale)

KICKS += [(B_HIT, .35), (C_SLAM, 1.1)]
def anim(f):
    fa = lambda: V((MX, MY, 1.1)); fb = lambda: V((0, .1, 1.4)); fc = lambda: V((BX, -.05, 1.0)); fd = lambda: V((0, -.3, 1.3))
    cams(f, [(F0, 0, W_FIRE - 1, (MX + .06, -4.80, 1.80), (MX - .03, .1, 1.22), 45, (MX - .02, -4.60, 1.74), (MX - .01, .1, 1.22), 45, -.8, 2.8, fa, .15),
             (W_FIRE - 1, 15, C0 - 1, (.20, -4.24, 1.80), (.13, .3, 1.53), 46, (.13, -4.04, 1.76), (.13, .3, 1.53), 46, .5, 2.8, fb, .15),
             (C0, 0, D0 - 1, (BX + .05, -4.25, 2.22), (BX, .1, 1.08), 45, (BX - .03, -4.02, 2.18), (BX, .1, 1.10), 45, -.7, 2.8, fc, .15),
             (D0, 0, F1, (.05, -4.55, 2.25), (0, -.1, 1.30), 45, (-.03, -4.95, 2.38), (0, -.1, 1.34), 45, .6, 2.8, fd, .2)])
    for a in CAST: a.hide()
    for o in (CB, PN, YB0, HB): o.location = (0, 0, -9)
    cull(f); C.ARM_L = .20; machine(f); signs(f); fly(f); RAIN_D.show(f if f >= D0 else -1); RAIN_C.show(f if in_c(f) else -1); ST.location = (0, 0, -9); u = 0
    if f < C0: testers(f); viewers(f)
    elif f < D0: bosses(f)
    else: dancers(f)
    if f >= C0:
        for o in SW: o.hide_render = True; [setattr(z, "hide_render", True) for z in o.children]
    fire = max([q for q in FIRES if q <= f], default=None)
    if in_c(f): pose_puffs(PF, PAGE + V((0, -.05, .06)), .50, (f - C_SLAM + 1) / 13, .05)
    elif f < C0 and fire: pose_puffs(PF, MUZ + BD_ * .12, .26, (f - fire + 1) / 11, .05)
    else: pose_puffs(PF, (0, 0, -9), 1, 0)
    face_puffs()
    bpy.context.view_layer.update(); park([a.ch.root for a in CAST if a.ch.root.location.z > -5], False); park([a.ch.root for a in CAST if a.ch.root.location.z < -5] + [b for b in (CB, PN, YB0, HB, ST, *FLY.values(), *RAIN_C.b, *RAIN_D.b) if b.location.z < -5], True); park([b for b in (CB, PN, YB0, HB, ST, *FLY.values(), *RAIN_C.b, *RAIN_D.b) if b.location.z > -5], False)
    if os.environ.get("COUNT"): print("POLYS", f, sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH" and not o.hide_render), sum(1 for o in bpy.data.objects if o.type == "MESH" and not o.hide_render), flush=True)
if __name__ == "__main__": run(anim, soft={t.o for t in TR.values()})
