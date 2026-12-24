# "Why does bubble wrap exist?" - about 1960: a big, expensive, fragile computer in the lab, then on a bumpy truck, then wrapped.
# "Then IBM built a big, expensive, very fragile computer, and it had to survive a very bumpy truck. Suddenly, the bubbles made sense."
# Shot 1 lab. Shot 2 cut-away truck, seen from the side: the truck stays at the origin, the world runs past. Shot 3 same truck, the inventors wrap the computer.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _add, _cyl, _tor
from PIL import Image, ImageDraw, ImageFont

# ================================================================ timing (TIMING.md)
F0, F1 = 592, 827               # on screen 596-823
T_PULL, T_OPEN = 630, 642       # "expensive" 635: the price tag unrolls
T_TOUCH = 668                   # "fragile" 671: one finger
T_SCREW = 675                   # a screw pops out
CUT1 = 702                      # "and it had to survive"
BIG = 747                       # "bumpy" 747: the big one
CUT2 = 781                      # "Suddenly" 783
W0, W1 = 782, 797               # Al runs round it with the roll
H0, H1 = 788, 799               # Marc flops the hood over it; "made" 800
BLISS = 800
D = math.radians
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, *ks):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = ss((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def A(root, o, ol=.007): o.parent = root; _hull(o, ol, taper=0.0) if ol else None; return o
def objs(): return set(bpy.data.objects)
def sf(n, c, sh=(.62, .56, .78), **k): return soft("tr_" + n, c, shade=sh, lo=0., hi=1.2, **k)
def tt(n, c, sh=(.62, .60, .84), **k): return T.toon("tr_" + n, c, shadow=sh, **k)
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"): im = Image.new("RGB", size); fn(im, ImageDraw.Draw(im)); q = f"{p}.{os.getpid()}.png"; im.save(q); os.replace(q, p)
    return p
def fuse(root):
    """melt all still parts under a root into a few meshes (by line collection, outline or not): far fewer objects to update per frame"""
    if not root.children: return
    bpy.context.view_layer.update(); inv = root.matrix_world.inverted(); G = {}
    for o in root.children_recursive:
        if o.type == "MESH": G.setdefault((o.users_collection[0].name, "_ol" in o.name, o.visible_shadow), []).append(o)
    kill = list(root.children_recursive)
    for n, ((c, ol, sh), L) in enumerate(G.items()):
        bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); mats = []; k0 = 0
        for o in L:
            me = o.data; k0 = len(bm.faces); mw = inv @ o.matrix_world; flip = mw.determinant() < 0; vs = [bm.verts.new(mw @ v.co) for v in me.vertices]; uv = me.uv_layers.active.data if me.uv_layers else None; mi = []
            for m in o.data.materials:
                if m not in mats: mats.append(m)
                mi.append(mats.index(m))
            for q in me.polygons:
                f = bm.faces.new([vs[i] for i in q.vertices]); f.smooth = q.use_smooth; f.material_index = mi[q.material_index] if mi else 0
                if uv:
                    for lp, li in zip(f.loops, q.loop_indices): lp[uvl].uv = uv[li].uv
                if flip: f.normal_flip()
        q = T.mesh_obj(f"{root.name}_fz{n}", bm, mats, c, smooth=False); q.parent = root; q.visible_shadow = sh
    for o in kill: bpy.data.objects.remove(o)
def roots(S): return [o for o in S if o.type == "EMPTY" and o.parent is None and o.children]
CP = Computer("cp")
S0 = objs()

# ================================================================ LAB
YB = 1.9
WALL = tt("wall", "#ffd98a", ao=False); WAINS = tt("wains", "#2fa7a0"); TRIM = tt("trim", "#fff6e4"); FRAME = tt("frame", "#fffaf0"); LEAFP = sf("leafp", "#2f9a55")
def _chk(im, d):
    S = im.size[0]; h = S // 2
    for i in range(2):
        for j in range(2): d.rectangle((i * h, j * h, i * h + h, j * h + h), fill="#f7efe0" if (i + j) % 2 else "#e2705c")
    for q in (0, h): d.line((q, 0, q, S), fill="#8a4a4a", width=5); d.line((0, q, S, q), fill="#8a4a4a", width=5)
FL_ = T.box("lb_floor", (9, 7, .1), (0, -.6, -.05), T.toon("tr_chk", "#ffffff", tex=tex("tr_chk", (512, 512), _chk)), c="noline"); T.uv_box(FL_, 1.1)
T.box("lb_wall", (9, .15, 5.6), (0, YB + .08, 2.8), WALL); T.box("lb_wains", (9, .07, 1.05), (0, YB - .03, .52), WAINS); T.box("lb_rail", (9, .10, .08), (0, YB - .05, 1.08), TRIM); T.box("lb_skirt", (9, .09, .14), (0, YB - .05, .07), TRIM)
for i in range(16): T.box(f"lb_gr{i}", (.03, .02, .86), (-3.0 + .4 * i, YB - .07, .60), tt("groove", "#1f7f7c"), c="noline")
SKYW = T.flat("tr_skyw", "#8fd4ff", 1.0); GRNW = T.flat("tr_grnw", "#7fcf5a", 1.0); WHW = T.flat("tr_whw", "#ffffff", 1.0)
for i, x in enumerate((-1.35, 1.35)):                         # two tall windows
    T.box(f"lb_wg{i}", (1.30, .02, 1.75), (x, YB - .01, 2.65), SKYW, c="noline"); T.box(f"lb_wh{i}", (1.30, .02, .42), (x, YB - .02, 1.98), GRNW, c="noline")
    for j, (dx, dz, r) in enumerate(((-.25, .35, .16), (-.05, .42, .21), (.18, .36, .17))): q = _cyl(f"lb_wc{i}{j}", r, .01, (x + dx, YB - .03, 2.65 + dz), WHW, (math.pi / 2, 0, 0)); q.scale.z = 1
    for dx in (-.65, 0, .65): T.box(f"lb_wv{i}{dx}", (.08, .10, 1.83), (x + dx, YB - .06, 2.65), FRAME)
    for dz in (-.88, .05, .88): T.box(f"lb_wz{i}{dz}", (1.38, .10, .08), (x, YB - .065, 2.65 + dz), FRAME)
    T.box(f"lb_ws{i}", (1.56, .22, .07), (x, YB - .12, 1.72), FRAME)
def plant(n, x, y, z, k, seed):
    e = _em(n); e.location = (x, y, z); e.scale = (k,) * 3; rr = random.Random(seed); A(e, lathe(n + "p", [(0, .24), (.12, .24), (.14, .27), (.14, .21), (.12, .20), (.09, 0), (0, 0)], sf("pot", "#e8503a"), "noline", 24))
    for i in range(11):
        a = i * 2.4; L = rr.uniform(.34, .58); o_ = rr.uniform(.14, .32); bm = bmesh.new(); R = []
        for j in range(8): u = j / 7; w = .055 * math.sin(math.pi * min(1, .12 + u * .88)) ** .8; c = V((o_ * u ** 1.5, 0, .22 + L * u - .14 * u * u)); R.append([bm.verts.new(c + V((abs(s) * .02, s * w, abs(s) * .018))) for s in (-1, 0, 1)])
        for p, q in zip(R, R[1:]): [bm.faces.new((p[t], q[t], q[t + 1], p[t + 1])) for t in (0, 1)]
        bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); q = T.mesh_obj(f"{n}l{i}", bm, LEAFP, "noline"); q.rotation_euler = (0, 0, a); A(e, q, .005)
plant("lb_p0", -1.75, YB - .14, 1.755, .75, 1); plant("lb_p1", 1.75, YB - .14, 1.755, .75, 2); plant("lb_p2", -2.0, 1.15, 0, 1.7, 3); plant("lb_p3", 2.05, 1.15, 0, 1.7, 4)
CK = _em("lb_ck"); CK.location = (0, YB - .05, 2.95); X90 = (math.pi / 2, 0, 0)                       # wall clock between the windows
A(CK, _cyl("lb_ck1", .30, .08, (0, 0, 0), sf("ckr", "#e8503a"), X90), .010); A(CK, _cyl("lb_ck2", .25, .02, (0, -.045, 0), T.flat("tr_ckf", "#fffdf4"), X90), 0); INKM = T.flat("limb_ink", INK)
for i in range(12): a = math.tau * i / 12; A(CK, rod(f"lb_ckt{i}", V((math.sin(a) * .19, -.06, math.cos(a) * .19)), V((math.sin(a) * .225, -.06, math.cos(a) * .225)), .008, INKM, c="noline"), 0)
A(CK, rod("lb_ckh", V((0, -.065, 0)), V((-.10, -.065, .07)), .012, INKM, c="noline"), 0); A(CK, rod("lb_ckm", V((0, -.065, 0)), V((.05, -.065, .17)), .009, INKM, c="noline"), 0)
for i, x in enumerate((-1.35, 0, 1.35)):                      # hanging lamps
    e = _em(f"lb_lm{i}"); e.location = (x, .55, 3.42 + .18 * (i == 1)); A(e, lathe(f"lb_lms{i}", [(0, .22), (.05, .22), (.10, .16), (.27, .02), (.29, -.05), (.26, -.05), (.20, .03), (0, .12)], sf("lm" + str(i % 2), ("#ff8a3c", "#2fa7a0")[i % 2], gloss=.4), "noline", 32, smooth=True), .009); A(e, T.ell(f"lb_lmb{i}", (.09,) * 3, (0, 0, -.03), T.flat("tr_bulb", "#fff4cf"), c="noline", seg=16, rings=10), 0); A(e, rod(f"lb_lmc{i}", V((0, 0, .2)), V((0, 0, 2.5)), .010, INKM, c="noline"), 0)
for s, x in enumerate((-1.95, 1.95)):                         # cabinets with card drawers left and right, boxes and spools on top
    e = _em(f"lb_cb{s}"); e.location = (x, 1.45, 0); A(e, box(f"lb_cb{s}b", .95, .55, 1.25, (0, 0, .66), sf("cab", "#5a8fd6"), .02), .009)
    for j in range(4):
        for i in range(2): A(e, box(f"lb_cd{s}{j}{i}", .40, .03, .25, (-.22 + .44 * i, -.285, .22 + .29 * j), sf("drw", "#8fbdf0"), .01), .006); A(e, box(f"lb_ch{s}{j}{i}", .13, .03, .035, (-.22 + .44 * i, -.31, .24 + .29 * j), GOLD, .008), .004)
    for i in range(3): A(e, _cyl(f"lb_sp{s}{i}", .17, .07, (.20 - .4 * s, 0, 1.33 + .08 * i), sf(f"sp{i}", ("#ffd23f", "#e8503a", "#fff3e0")[i]), None), .007)
    A(e, box(f"lb_bx{s}", .34, .30, .26, (-.22 + .4 * s, 0, 1.42), sf("bxl", "#ff9f4a"), .015), .008)
CB = _em("lb_cable")                                          # fat cable from the computer to the wall socket
pts = [V((.55, .32, .06)), V((.95, .55, .035)), V((1.35, .50, .035)), V((1.45, 1.0, .035)), V((1.30, 1.6, .035)), V((1.28, 1.82, .20))]
cr = lambda i, t: .5 * ((2 * pts[i]) + (pts[i + 1] - pts[max(0, i - 1)]) * t + (2 * pts[max(0, i - 1)] - 5 * pts[i] + 4 * pts[i + 1] - pts[min(5, i + 2)]) * t * t + (-pts[max(0, i - 1)] + 3 * pts[i] - 3 * pts[i + 1] + pts[min(5, i + 2)]) * t ** 3)
Q = [cr(i, t / 6) for i in range(5) for t in range(6)]; [A(CB, rod(f"lb_cbl{i}", a, b, .026, sf("cbl", "#4a4468"), c="noline"), .005) for i, (a, b) in enumerate(zip(Q, Q[1:]))]

[fuse(e) for e in roots(objs() - S0)]
# --- the price tag: rolled up at the top, then long as a towel (dollar signs only, no sum)
TGX, TGZ, TGY, TGW, TGL = .57, 1.74, -.405, .40, 1.32
def _tag(im, d):
    w, h = im.size; d.rectangle((0, 0, w, h), fill="#fff3a8"); d.rectangle((14, 14, w - 14, h - 14), outline="#e8404c", width=10); ft = ImageFont.truetype("/home/user/claude-animated-shorts/videos/barberpole/assets/Nunito-Black.ttf", 205)
    for i, c in enumerate("$$$$$$"): d.text((w / 2, 125 + i * (h - 250) / 5), c, font=ft, fill="#d8323a" if i % 2 == 0 else "#2a2338", anchor="mm")
TAGM = emit_tex("tr_tagm", tex("tr_tag5", (400, 1320), _tag), 1.0); TG = _em("tag"); NT = 40
bm = bmesh.new(); vs = [[bm.verts.new((x * TGW / 2, 0, -TGL * j / NT)) for x in (-1, 1)] for j in range(NT + 1)]; uvl = bm.loops.layers.uv.new("UVMap")
for j in range(NT):
    fc = bm.faces.new((vs[j][0], vs[j + 1][0], vs[j + 1][1], vs[j][1])); fc.normal_update()
    for lp, (u, w) in zip(fc.loops, ((0, j), (0, j + 1), (1, j + 1), (1, j))): lp[uvl].uv = (u, 1 - w / NT)
TAG = T.mesh_obj("tag_s", bm, TAGM, "noline", smooth=False); TAG.parent = TG
bm = bmesh.new(); vs = [[bm.verts.new((x * (TGW / 2 + .009), .006, -TGL * j / NT)) for x in (-1, 1)] for j in range(NT + 1)]; [bm.faces.new((vs[j][0], vs[j + 1][0], vs[j + 1][1], vs[j][1])) for j in range(NT)]
TAGB = T.mesh_obj("tag_b", bm, INKM, "noline", smooth=False); TAGB.parent = TG
TROL = A(TG, _cyl("tag_r", 1, TGW + .02, (0, 0, 0), sf("tagr", "#fff3a8"), (0, math.pi / 2, 0)), .09); TBAR = A(TG, _cyl("tag_bar", .024, TGW + .08, (0, 0, .01), GOLD, (0, math.pi / 2, 0)), .006)
TCORD = rod("tag_c", V((0, 0, 0)), V((0, 0, 1)), .007, sf("cord", "#e8404c"), c="noline"); TCORD.parent = TG; TRING = A(TG, torus("tag_k", .035, .009, (0, 0, 0), X90, GOLD, c="noline", seg=20, rs=8), .004)
TG.parent = CP.root; TG.location = (TGX, TGY, TGZ)
def pose_tag(f):
    """returns the world point of the pull ring"""
    u = (f - T_PULL) / (T_OPEN - T_PULL); l = .10 + (TGL - .10) * (0 if u < 0 else min(1, u) ** 1.7); d = f - T_OPEN; b = .055 * math.exp(-d / 6) * abs(math.sin(d * .55)) if d > 0 else 0; l -= b; sw = .05 * math.exp(-max(0, d) / 14) * math.sin(d * .35) if d > 0 else 0
    for o, y in ((TAG, 0), (TAGB, .006)):
        for v in o.data.vertices: z = min(TGL * (v.index // 2) / NT, l); v.co.z = -z; v.co.y = y - abs(sw) * (z / TGL) ** 2
        o.data.update()
    r = .020 + .052 * (1 - l / TGL) ** .5; TROL.scale = (r, r, 1); TROL.location = (0, -abs(sw) * (l / TGL) ** 2 - r * .3, -l - r * .6)
    e = V((0, TROL.location.y - .01, TROL.location.z - r)); tug = .05 * bump(f, T_PULL - 1, 6); hd_ = 1 - ss((f - T_PULL - 4) / 6); c = .17 + .30 * hd_; p = e + V((.13 * hd_, -.02 - .05 * hd_, -c)); T.stick(TCORD, e, p, .007); TRING.location = p - V((0, 0, .035)); return V((TGX, TGY, TGZ)) + p - V((0, .01, .04))

# --- technicians in white coats
def tech(name, hair, tcol, seed, m=False):
    a = Act(Char(name, shirt="#f4f8ff", hair=hair, moustache=m), seed); tie(a.ch, tcol); fr = _tor(a.ch); w = soft("tr_coat", "#f4f8ff", shade=(.74, .78, .94), lo=0., hi=1.2)
    bm = bmesh.new(); n = 40; R = [[bm.verts.new((r * math.cos(D(-78 + 336 * i / n)), r * .90 * math.sin(D(-78 + 336 * i / n)), z)) for i in range(n + 1)] for z, r in ((-.06, .134), (-.17, .150), (-.30, .176), (-.42, .200))]
    for p, q in zip(R, R[1:]): [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for i in range(n)]
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.010); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(a.ch.torso, T.mesh_obj(name + "_coat", bm, w, "noline"), .007)
    A(a.ch.torso, patch(name + "_pk", [(.045, .092, .06), (.046, .091, .012)], fr, .008, soft("tr_pk", "#cfdcf2")), .003)
    for i, c in enumerate(("#e8404c", "#3f7fd8")): A(a.ch.torso, rod(f"{name}_pn{i}", V((.058 + .018 * i, fr(.06, .06) - .008, .05)), V((.058 + .018 * i, fr(.06, .06) - .010, .088)), .005, T.flat("tr_pen" + c[1:], c), c="noline"), .002)
    return a
TL, TR_ = tech("ta", "#c9853a", "#3f7fd8", 3), tech("tb", "#3a2a30", "#e8404c", 7, True)
def rag(n, col):
    e = _em(n); bm = T.bm_sphere(1, 24, 14); o = T.mesh_obj(n + "_o", bm, sf("rag" + col[1:], col), "noline")
    for v in o.data.vertices: a = math.atan2(v.co.z, v.co.x); k = 1 + .07 * math.sin(7 * a); v.co = V((v.co.x * .085 * k, v.co.y * .026, v.co.z * .075 * k))
    A(e, o, .006); return e
RG = [rag("rga", "#ffd23f"), rag("rgb", "#ff7fa6")]
def screw(n):
    e = _em(n); A(e, _cyl(n + "h", .042, .028, (0, 0, .01), GOLD), .006); A(e, _cyl(n + "s", .017, .09, (0, 0, -.045), IRONP), .005); A(e, box(n + "l", .066, .012, .008, (0, 0, .025), INKM), 0); return e
TB = _em("lb_tb"); TB.location = (-.72, -2.35, 0); TB.rotation_euler = (0, 0, .35)         # open tool box and a crate of spare reels in front
A(TB, box("tb_b", .72, .36, .26, (0, 0, .14), sf("tbx", "#e8404c", gloss=.3), .025), .009); A(TB, box("tb_i", .64, .28, .02, (0, 0, .272), sf("tdkk", "#4a4468"), 0), 0); A(TB, rod("tb_h", V((-.30, 0, .52)), V((.30, 0, .52)), .024, GOLD, c="noline"), .006)
for x in (-.30, .30): A(TB, rod(f"tb_s{x}", V((x, 0, .24)), V((x, 0, .52)), .018, IRONP, c="noline"), .006)
for i, (x, c, h) in enumerate(((-.20, "#ffd23f", .22), (-.06, "#3f7fd8", .28), (.10, "#ff8a3c", .20), (.22, "#2f9a55", .25))): A(TB, _cyl(f"tb_t{i}", .038, h, (x, .02 * (-1) ** i, .24 + h / 2), sf("tl" + c[1:], c, gloss=.3), (.10 * (-1) ** i, .12 * (i - 1.5), 0)), .006)
RB_ = _em("lb_rb"); RB_.location = (.70, -2.30, 0); RB_.rotation_euler = (0, 0, -.30); A(RB_, box("rb_b", .66, .46, .30, (0, 0, .16), PLK2_ := sf("rbx", "#d9975a", (.62, .48, .62)), .015), .009)
for i in range(4): A(RB_, _cyl(f"rb_r{i}", .20, .045, (-.21 + .14 * i, 0, .36), sf(f"rr{i % 3}", ("#fff3e0", "#ffd23f", "#8fbdf0")[i % 3]), (0, math.pi / 2 + .12, 0)), .008); A(RB_, _cyl(f"rb_k{i}", .06, .055, (-.21 + .14 * i, 0, .36), IRONP, (0, math.pi / 2 + .12, 0)), .004)
[fuse(e) for e in (TB, RB_)]
LABO = objs() - S0
SCR = [screw(f"scw{i}") for i in range(4)]
S1 = objs()

# ================================================================ ROAD: truck at the origin facing +x, the world runs towards -x
SPD, LL = .30, 36.0
GR1, GR2, ROADM = tt("g1", "#7fd04a", (.45, .60, .74), ao=False), tt("g2", "#66bb3e", (.45, .60, .74), ao=False), tt("road", "#e6bd84", (.66, .56, .74), ao=False)
T.box("rd_g", (300, 160, .1), (0, 60, -.09), GR1, c="noline")
def strip(n, y0, y1, z, m): return T.box(n, (60, y1 - y0, .02), (0, (y0 + y1) / 2, z - .01), m, c="noline")
strip("rd_r", -2.0, 1.75, .006, ROADM); RUT = tt("rut", "#cf9f68", (.66, .56, .74), ao=False)
for y in (-1.15, .85): strip(f"rd_u{y}", y - .20, y + .20, .012, RUT)
for i, (y, w) in enumerate(((3.6, .8), (5.6, 1.1), (8.6, 1.6), (13, 2.2), (-3.2, .5))): strip(f"rd_s{i}", y, y + w, -.02, GR2)
strip("rd_wheat", 16, 24, .25, tt("wheat", "#ffd65a", (.72, .58, .60), ao=False))
MV = []                                                       # (empty, x at frame 0)
def mover(n, x, y, z=0): e = _em(n); e.location = (x, y, z); MV.append((e, x)); return e
def adopt(e, before):
    for o in objs() - before:
        if o.parent is None and o != e and o.type == "MESH": o.parent = e
rr = random.Random(5)
FARC = "far"
def mtree(i, x, y, h, r, c):
    b = objs(); e = mover(f"rd_t{i}", x, y); tree(f"rd_tr{i}", 0, 0, h, c, r, i, low=y > 9); adopt(e, b)
for i, (x, y, h, r) in enumerate(((-15, 5.4, 1.5, 1.0), (-9.5, 7.0, 1.9, 1.3), (-3.5, 5.2, 1.4, .95), (2.0, 8.0, 2.2, 1.5), (8.5, 5.8, 1.6, 1.1), (14, 7.4, 2.0, 1.35), (-12, 12, 2.4, 1.8), (-1, 13, 2.3, 1.8), (6, 12, 2.4, 1.7), (17, 13, 2.4, 1.8))): mtree(i, x, y, h, r, W if y < 9 else FARC)
FENCE = tt("fence", "#fffaf0", (.72, .72, .92))
for z in (.36, .66): T.box(f"rd_fr{z}", (60, .05, .10), (0, 3.0, z), FENCE, c="noline"); T.box(f"rd_fk{z}", (60, .045, .13), (0, 3.02, z), INKM, c="noline")
PST = []
for i in range(16): e = _em(f"rd_fp{i}"); A(e, box(f"rd_fpb{i}", .13, .10, .92, (0, 2.95, .46), FENCE, .02), .010); PST.append(e)
def flower(n, e, x, y, c, h, k):
    A(e, rod(n + "s", V((x, y, 0)), V((x, y, h)), .012 * k, tt("stem", "#3f8f34"), c="noline"), 0); n_ = V((0, -.6, .5))
    for i in range(6): a = math.tau * i / 6; q = T.ell(f"{n}p{i}", (.055 * k, .018 * k, .055 * k), (x + math.cos(a) * .075 * k, y - .01, h + math.sin(a) * .075 * k), tt("fl" + c[1:], c, ao=False), c="noline", seg=10, rings=6); A(e, q, .007)
    A(e, T.ell(n + "c", (.05 * k, .035 * k, .05 * k), (x, y - .02, h), tt("flc" + ("a" if c != "#ffd23f" else "b"), "#ffd23f" if c != "#ffd23f" else "#8a4a2a", ao=False), c="noline", seg=12, rings=8), 0)
for i in range(16):                                           # clumps of flowers and grass along both edges
    back = i % 2; e = mover(f"rd_fl{i}", -18 + 2.25 * i, 2.35 if back else -2.75); C_ = ("#ff5f7e", "#ffffff", "#ffd23f", "#b06be0")[(i // 2) % 4]
    for j in range(3): flower(f"rd_f{i}{j}", e, -.28 + .28 * j, rr.uniform(-.08, .08), C_, rr.uniform(.22, .40), 1.25)
    bm = bmesh.new()
    for j in range(9): x = -.55 + .14 * j; h = rr.uniform(.16, .30); t = rr.uniform(-.08, .08); bm.faces.new([bm.verts.new(q) for q in ((x - .03, -.12, 0), (x + .03, -.12, 0), (x + t, -.14, h))])
    A(e, T.mesh_obj(f"rd_tf{i}", bm, tt("tuft", "#3f9a34", ao=False), "noline", smooth=False), 0)
for i in range(14):                                           # bigger flowers close to us
    e = mover(f"rd_ff{i}", -18 + 2.57 * i, -3.75); C_ = ("#ffd23f", "#ff5f7e", "#ffffff", "#ff8a3c")[i % 4]
    for j in range(3): flower(f"rd_g{i}{j}", e, -.34 + .34 * j, rr.uniform(-.1, .1), C_, rr.uniform(.20, .42), 1.5)
for i in range(22): e = mover(f"rd_st{i}", -18 + 1.63 * i, rr.choice((-1.75, -.25, .1, 1.4, -1.6))); A(e, blob(f"rd_sb{i}", (rr.uniform(.05, .10), .06, .05), (0, 0, .02), tt("stone", "#b9b0c4"), "noline", i, 10, 6), .008)
for i in range(6): e = mover(f"rd_hb{i}", -16 + 6.0 * i, 10.3 + (i % 2)); A(e, _cyl(f"rd_hbc{i}", .62, .95, (0, 0, .62), tt("hay", "#ffcf4a", (.70, .56, .58)), (math.pi / 2, 0, .5)), .022)
for i in range(4):                                            # telegraph poles
    e = mover(f"rd_tp{i}", -18 + 9 * i, 4.4); A(e, _cyl(f"rd_tpp{i}", .075, 4.6, (0, 0, 2.3), WOODP), .012); A(e, box(f"rd_tpa{i}", .09, 1.1, .10, (0, 0, 4.25), WOODP, .01), .010)
for y in (-.45, .45): T.cyl(f"rd_wire{y}", .012, 60, (0, 4.4 + y, 4.36), INKM, c="noline", rot=(0, math.pi / 2, 0))
def barn(n, x, y, col, k):
    b = objs(); e = mover(n, x, y); g, t, r = MB(), MB(), MB(); g.box((4.2, 3, 2.3), (0, 1.5, 1.15)); g.tri([(-2.1, 2.3), (2.1, 2.3), (0, 3.9)], 0, 3); t.beam((-2.35, 2.12), (0, 3.98), .22, 3.4, 1.5); t.beam((2.35, 2.12), (0, 3.98), .22, 3.4, 1.5)
    r.box((1.5, .08, 1.7), (0, -.03, .85)); r.box((.8, .08, .7), (0, -.03, 2.75)); f = MB(); [f.box((w, .10, h), (cx, -.09, z)) for w, h, cx, z in ((.12, 1.8, -.8, .9), (.12, 1.8, .8, .9), (1.72, .12, 0, 1.76), (.95, .10, 0, 3.13), (.95, .10, 0, 2.37), (.10, .8, -.45, 2.75), (.10, .8, .45, 2.75))]; f.beam((-.75, .05), (.75, 1.7), .12, .08, -.10); f.beam((.75, .05), (-.75, 1.7), .12, .08, -.10)
    g.obj(n + "g", T.toon("tr_barn" + col[1:], "#ffffff", tex=P.planks("tr_barn" + col[1:], col, "#5a2028", 6, size=512, nails=False)), W, 1.6); t.obj(n + "t", tt("broof", "#5f6fa8"), W); r.obj(n + "r", tt("bdoor" + col[1:], "#a8323a" if col != "#d8463c" else "#b03038"), W); f.obj(n + "f", FENCE, W); adopt(e, b); e.scale = (k,) * 3
barn("rd_b0", 4.5, 14.5, "#d8463c", 1.25); barn("rd_b1", -13, 15.5, "#e08a3a", 1.1)
def cow(n, x, y, flip):
    e = mover(n, x, y); w = sf("cow", "#fffaf2", (.76, .76, .92)); k = sf("cowb", "#4a3f58"); pk = sf("cowp", "#ffa8b4")
    A(e, T.ell(n + "b", (.62, .30, .36), (0, 0, .78), w, c="noline"), .016); A(e, T.ell(n + "h", (.24, .19, .20), (.72, -.08, 1.05), w, c="noline"), .014); A(e, T.ell(n + "m", (.13, .15, .12), (.90, -.10, .98), pk, c="noline"), .010)
    for i, (dx, dz, r) in enumerate(((-.25, .92, .17), (.18, .82, .14))): A(e, T.ell(f"{n}s{i}", (r, .08, r), (dx, -.24, dz), k, c="noline"), 0)
    for i, (dx, dy) in enumerate(((-.40, -.14), (.38, -.14), (-.34, .14), (.44, .14))): A(e, _cyl(f"{n}l{i}", .055, .48, (dx, dy, .24), w), .010)
    A(e, T.ell(n + "e", (.025, .02, .035), (.72, -.26, 1.10), INKM, c="noline", seg=10, rings=8), 0); A(e, T.ell(n + "r", (.09, .03, .05), (.55, -.16, 1.18), k, c="noline"), .008); e.scale = (-1 if flip else 1, 1, 1)
cow("rd_c0", -5.5, 4.0, False); cow("rd_c1", 11.5, 4.1, False); cow("rd_c2", -14.5, 4.0, False)
for i, (x, y, rx, rz, c) in enumerate(((-13, 48, 17, 6.5, "#6db85a"), (12, 54, 21, 8.5, "#5aa870"), (2, 76, 34, 12, "#7fb8b0"))): T.ell(f"rd_h{i}", (rx, 8, rz), (x, y, 0), tt("hill" + c[1:], c, ao=False), c=FARC, seg=40, rings=18)
CM = tt("cloud", "#ffffff", (.80, .86, 1.0), ao=False, emit=.25); CL_ = []
for i, a in enumerate(((-20, 90, 27, 5.5), (13, 95, 35, 6.5), (-2, 100, 47, 6))):
    b = objs(); e = _em(f"rd_cl{i}"); cloud(f"rd_cld{i}", 0, 0, 0, a[3], 310 + i); adopt(e, b); CL_.append((e, V(a[:3])))
    for o in e.children: o.data.materials[0] = CM

# --- the truck: root TRK on the road between the axles; load bed on top at z = BZ, near side cut away
BZ, FX, RX_ = .84, 2.30, -.88; HX0, HX1, CX0, CX1, HW = -1.55, 1.78, 1.86, 2.98, 1.08; CPX, CPX3 = .22, .06
TRK = _em("trk"); RED = sf("tred", "#ef5a3c", (.62, .46, .62), gloss=.35); CREAM = sf("tcream", "#fff0cf", (.76, .68, .82), gloss=.2); DKF = sf("tdk", "#4a4468"); PLK = T.toon("tr_plk", "#ffffff", tex=P.planks("tr_plk", "#d9975a", "#7a4228", 4, size=512, vertical=False, nails=False)); PLK2 = sf("plk2", "#c97f48", (.62, .48, .62))
b_ = box("tk_bed", HX1 - HX0, HW * 2, .12, ((HX0 + HX1) / 2, 0, BZ - .06), PLK2, .015); A(TRK, b_, .010)
for i in range(9): A(TRK, box(f"tk_pl{i}", HX1 - HX0 - .02, HW * 2 / 9 - .02, .012, ((HX0 + HX1) / 2, -HW + (i + .5) * HW * 2 / 9, BZ + .001), sf("plk3", "#e0a264", (.66, .52, .64)), 0), 0)
A(TRK, box("tk_edge", HX1 - HX0 + .02, .04, .15, ((HX0 + HX1) / 2, -HW - .02, BZ - .07), RED, .012), .009); A(TRK, box("tk_fr", 4.3, 1.2, .16, (.72, 0, .60), DKF, .02), .008)
for j in range(4): A(TRK, box(f"tk_bk{j}", HX1 - HX0, .06, .20, ((HX0 + HX1) / 2, HW - .03, BZ + .16 + .27 * j), PLK2, .015), .009)                                             # far side: slatted wall
for i in range(4): A(TRK, box(f"tk_ps{i}", .09, .09, 1.22, (HX0 + .10 + (HX1 - HX0 - .2) * i / 3, HW - .10, BZ + .60), RED, .012), .008)
for j in range(4): A(TRK, box(f"tk_hd{j}", .06, HW * 2 - .1, .20, (HX1 - .03, 0, BZ + .16 + .27 * j), PLK2, .015), .009)
A(TRK, box("tk_tail", .07, HW * 2, .42, (HX0 + .03, 0, BZ + .20), PLK2, .015), .009)
YC = 1.02; SZ, RZ_ = 1.66, 2.62                                # cab: door sill and roof heights
for s in (-1, 1): A(TRK, box(f"tk_dr{s}", CX1 - CX0, .07, SZ - .55, ((CX0 + CX1) / 2, s * YC, (SZ + .55) / 2), RED, .03), .011); A(TRK, box(f"tk_pb{s}", .10, .08, RZ_ - SZ, (CX0 + .05, s * YC, (SZ + RZ_) / 2), RED, .015), .009); A(TRK, box(f"tk_pf{s}", .08, .08, RZ_ - SZ, (CX1 - .04, s * YC, (SZ + RZ_) / 2), RED, .015), .009)
A(TRK, box("tk_cbk", .06, YC * 2, RZ_ - .55, (CX0 + .03, 0, (RZ_ + .55) / 2), sf("tin", "#c9634a", (.66, .52, .66)), .01), .009); A(TRK, box("tk_far", CX1 - CX0, .03, RZ_ - SZ, ((CX0 + CX1) / 2, YC + .02, (SZ + RZ_) / 2), SKYW, 0), 0)
A(TRK, box("tk_nose", .12, YC * 2 + .04, SZ - .50, (CX1 + .04, 0, (SZ + .50) / 2), RED, .045), .011); A(TRK, box("tk_roof", CX1 - CX0 + .22, YC * 2 + .20, .16, ((CX0 + CX1) / 2 + .02, 0, RZ_ + .06), CREAM, .07), .011)
A(TRK, box("tk_str", CX1 - CX0 + .01, .03, .17, ((CX0 + CX1) / 2, -YC - .035, 1.50), CREAM, .008), .006); A(TRK, box("tk_hnd", .17, .04, .04, (CX0 + .20, -YC - .06, 1.32), CHROME, .012), .006); A(TRK, box("tk_bmp", .16, YC * 2 + .1, .16, (CX1 + .13, 0, .50), CHROME, .03), .010)
A(TRK, _cyl("tk_hl", .14, .12, (CX1 + .12, -.78, 1.02), CHROME, (0, math.pi / 2, 0)), .009); A(TRK, _cyl("tk_hg", .115, .13, (CX1 + .125, -.78, 1.02), T.flat("tr_hl", "#fff3b8"), (0, math.pi / 2, 0)), 0)
A(TRK, box("tk_seat", .46, 1.7, .18, (CX0 + .33, 0, 1.30), sf("seat", "#7a4a3a"), .04), .008)
SW = torus("tk_sw", .19, .020, (CX1 - .32, -.42, 1.80), (0, D(-62), 0), DKF, c="noline", seg=32, rs=10); A(TRK, SW, .006); A(TRK, rod("tk_sc", V((CX1 - .32, -.42, 1.80)), V((CX1 - .02, -.42, 1.50)), .022, DKF, c="noline"), .005)
A(TRK, rod("tk_mr", V((CX1 - .02, -YC, 2.05)), V((CX1 + .06, -YC - .16, 2.12)), .012, DKF, c="noline"), .005); A(TRK, box("tk_mg", .035, .16, .24, (CX1 + .06, -YC - .17, 2.16), CHROME, .012), .007)
WH = []; WR = .44
for i, (x, y) in enumerate(((FX, -1.24), (RX_, -1.24), (FX, 1.24), (RX_, 1.24))):
    e = _em(f"wh{i}"); WH.append((e, x, y)); A(e, lathe(f"wh{i}t", [(.20, .13), (WR - .05, .13), (WR, .08), (WR, -.08), (WR - .05, -.13), (.20, -.13)], sf("tyre", "#4a4460"), "noline", 40), .011); A(e, _cyl(f"wh{i}h", .235, .22, (0, 0, 0), CREAM), .008); A(e, _cyl(f"wh{i}c", .09, .30, (0, 0, 0), CHROME), .007)
    for j in range(5): a = math.tau * j / 5; A(e, _cyl(f"wh{i}n{j}", .026, .245, (.155 * math.cos(a), .155 * math.sin(a), 0), DKF), 0)
    for o in e.children: o.rotation_euler = (math.pi / 2, 0, 0)
    for o in e.children:
        if "n" in o.name[2:]: x_, y_, _ = o.location; o.location = (x_, 0, y_)
for i, x in enumerate((FX, RX_)):                              # mudguards
    bm = bmesh.new(); R = []
    for j in range(17): a = math.pi * j / 16; R.append([bm.verts.new((r * math.cos(a), y, r * math.sin(a))) for r, y in ((.56, -.20), (.60, -.20), (.60, .16), (.56, .16))])
    for p, q in zip(R, R[1:]): [bm.faces.new((p[t], p[(t + 1) % 4], q[(t + 1) % 4], q[t])) for t in range(4)]
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"tk_mud{i}", bm, CREAM if i else CREAM, "noline"); o.location = (x, -1.24, .50); A(TRK, o, .009) if i == 0 else A(TRK, o, .009)
DUST = [blob(f"dust{i}", (1, 1, .9), (0, 0, 0), tt("dust", "#f3d6a4", (.86, .80, .86), ao=False, emit=.15), "noline", i, 14, 9) for i in range(12)]
# a road hump per hit: the frame the FRONT wheel is on it; the rear wheel follows 10.6 frames later
HITS = [(690, 1), (704, 1), (716, 1.1), (727, 1), (BIG - 10.6, 2.0), (753, 1), (765, 1.1), (776, 1), (788, 1), (800, 1.1), (811, 1), (822, 1)]
HMP = []
def ridge(n, w, h):
    """a hump right across the road, ragged at the edges"""
    bm = bmesh.new(); R = []; N, M_ = 26, 12
    for j in range(N + 1):
        y = lerp(-1.95, 1.70, j / N); e = min(1, .25 + 2.2 * math.sin(math.pi * j / N)); k = 1 + .07 * math.sin(j * 1.9 + w * 40); dx = .05 * math.sin(j * .8)
        R.append([bm.verts.new((dx - w * k * e * math.cos(math.pi * i / M_), y, -.01 + (h * min(1, e) + .01) * math.sin(math.pi * i / M_))) for i in range(M_ + 1)])
    for p, q in zip(R, R[1:]): [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for i in range(M_)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(n, bm, tt("hump", "#c98f55", (.66, .56, .74)), "noline")
for i, (h, a) in enumerate(HITS): e = _em(f"hump{i}"); o = ridge(f"humpo{i}", .40 + .08 * a, .12 * a); A(e, o, .016); HMP.append((e, h))
LAG = (FX - RX_) / SPD
def hump_z(f, x): return max([0] + [.12 * a * math.sqrt(max(0, 1 - ((FX - (f - h) * SPD - x) / (.40 + .08 * a)) ** 2)) for h, a in HITS])
def spring(f, lag): return sum(.085 * a * math.exp(-(f - h - lag) / 5.5) * math.sin((f - h - lag) * .80 + .15) for h, a in HITS if 0 <= f - h - lag < 40)
def truck(f):
    zf, zr = spring(f, 0), spring(f, LAG); p = math.atan2(zf - zr, FX - RX_); return zr + (zf - zr) * (-RX_) / (FX - RX_), -p
[fuse(e) for e in roots(objs() - S1)]
DR = driver("dr"); RDCH = [DR]

# ================================================================ the inventors, the bubble wrap
AL, MC_ = al("al"), marc("mc"); S2 = objs()
for a in (DR, AL, MC_): a.ch.root.parent = TRK
CPR = _em("cprig"); CPR.parent = TRK                           # what the computer stands on in the truck
def rr_path(ax, ay, r, sa):
    """closed rounded rectangle, clockwise from above, start on the right side; returns fn(s 0..1) -> x, y and the length"""
    P_ = [(ax, sa)]; [P_.append((cx + r * math.cos(D(a)), cy + r * math.sin(D(a)))) for cx, cy, a0 in ((ax - r, -ay + r, 0), (-ax + r, -ay + r, -90), (-ax + r, ay - r, -180), (ax - r, ay - r, -270)) for a in np.linspace(a0, a0 - 90, 9)]; P_.append((ax, sa))
    p = np.array(P_); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); return (lambda q: (np.interp(np.mod(q, 1) * s[-1], s, p[:, 0]), np.interp(np.mod(q, 1) * s[-1], s, p[:, 1]))), s[-1]
AX, AY = .935, .43; PATH, PL = rr_path(AX, AY, .13, -.12)
PIT, BR = .150, .061
WR1 = Wrap("bw1", PL * .995, .98, PIT, BR); CUPATH, CUL = rr_path(.90, .44, .10, 0); CUSH = Wrap("bwc", CUL, .30, PIT, BR)
ARCL = 2 * (.94 + .86); HOOD = Wrap("bw2", ARCL, .95, PIT, BR); HOODI = None
for w in (WR1, HOOD, CUSH): w.o.parent = CPR
RL = roll("rl", .17, .98, .125, .048); RL.parent = TRK
PADT = box("padt", 1.80, .86, .03, (0, 0, 0), FLAT_, .01); PADT.parent = CPR
WRO = {*WR1.objs, *HOOD.objs, *CUSH.objs}
MCRATE = A(TRK, box("mcrate", .62, .40, 1.42, (CPX3, .84, BZ + .71), PLK2, .02), .008)
SHOT3 = {o for a in (AL, MC_) for o in [a.ch.root, *a.ch.root.children_recursive]} | WRO | {RL, *RL.children_recursive, PADT, *PADT.children, MCRATE, *MCRATE.children}
ROADO = objs() - S1 - SHOT3
for a in (DR,):                                                # half hidden in the cab: modelled outline is enough
    for o in a.ch.root.children_recursive:
        if o.name in T.coll("chars").objects: T.coll("chars").objects.unlink(o); T.coll("noline").objects.link(o)

# ================================================================ shots
SP0 = V((.905, -.36, 1.63))
def lab(f):
    CP.root.parent = None; sh = 0
    if f >= T_TOUCH: d = f - T_TOUCH; sh = (1 if d < 14 else max(.35, 1 - (d - 14) / 18)) * ss(d / 2)
    CP.root.location = (.014 * sh * math.sin(f * 2.4), 0, .004 * sh * abs(math.sin(f * 1.9))); CP.root.rotation_euler = (0, .012 * sh * math.sin(f * 2.1 + 1), .010 * sh * math.sin(f * 2.7)); CP.root.scale = (1, 1, 1)
    CP.face("happy" if f < T_TOUCH else "scared"); CP.reels(f * .10 if f < T_TOUCH else T_TOUCH * .10 + .25 * math.sin(f * 1.7) * sh); CP.blink(f, 4 if f < T_TOUCH else 2)
    ring = pose_tag(f); bpy.context.view_layer.update()
    # left: polishes, then one careful finger
    c = V((-.80, -.40, .98)) + V((.075 * math.sin(f * .42), 0, .075 * math.cos(f * .42))); away = V((-.93, -.55, .74)); tip = V((-.735, -.345, 1.05)); back = V((-1.02, -.52, 1.0))
    if f < 652: h = c
    else: h = key(f, (652, c), (659, away), (664, V((-.90, -.52, 1.02))), (T_TOUCH, tip), (T_TOUCH + 3, tip), (T_TOUCH + 8, back))
    TL.at(-1.16, -.40, 34); ex = "smile" if f < 652 else "smug" if f < T_TOUCH + 1 else "shock" if f < 690 else "nervous"
    j = .035 * bump(f, T_TOUCH + 5, 5); lb = V((-1.36, -.52, 1.08)) if f > T_TOUCH + 4 else V((-1.34, -.46, .66)); lb = V((-1.34, -.46, .66)).lerp(lb, ss((f - T_TOUCH - 3) / 5))
    TL.pose(f, ex, armL=h, armR=lb, look=1, lean=.05 + .06 * bump(f, T_TOUCH, 8) - .06 * ss((f - T_TOUCH - 2) / 5), head_tilt=.03 * math.sin(f * .2), bob=j)
    # the cloth goes from the polishing hand to the other one at 652-658
    r0 = TL.ch.hand_world("L") + V((.02, -.012, 0)); r1 = TL.ch.hand_world("R") + V((-.01, -.02, -.04)); RG[0].location = r0 if f < 659 else r0.lerp(r1, ss((f - 659) / 4)); RG[0].rotation_euler = (0, .4 * math.sin(f * .42), 0)
    # right: polishes, pulls the tag, is proud, then frightened
    c = V((.945, -.40, .92)) + V((0.045 * math.sin(f * .40 + 2), 0, .085 * math.cos(f * .40 + 2))); grab = ring; TR_.at(1.09, -.56, -32); low = V((.93, -.74, .70))
    hR = key(f, (612, c), (622, grab)) if f < 622 else grab if f < T_PULL + 4 else key(f, (T_PULL + 4, grab), (T_PULL + 12, low), (T_PULL + 18, V((.84, -.72, .95))), (T_TOUCH, V((.84, -.72, .95))), (T_TOUCH + 6, V((.95, -.74, 1.0))))
    hL = key(f, (640, V((1.27, -.62, .66))), (T_TOUCH + 1, V((1.27, -.62, .66))), (T_TOUCH + 6, V((1.29, -.66, 1.04))))
    TR_.pose(f, "smile" if f < 624 else "smug" if f < T_PULL + 4 else "grin" if f < T_TOUCH + 2 else "shock" if f < 692 else "worried", armR=hR, armL=hL, look=-1, lean=.03 - .05 * ss((f - T_TOUCH - 2) / 5), head_tilt=-.03 * math.sin(f * .19), bob=.03 * bump(f, T_TOUCH + 6, 5))
    if 622 <= f < T_PULL + 4 and (TR_.ch.hand_world("R") - ring).length > .03: print("REACH", f, (TR_.ch.hand_world("R") - ring).length)
    r0 = TR_.ch.hand_world("R") + V((-.02, -.02, 0)); r1 = TR_.ch.hand_world("L") + V((.01, -.03, -.04)); RG[1].location = r0 if f < 611 else r0.lerp(r1, ss((f - 611) / 5)); RG[1].rotation_euler = (0, .4 * math.sin(f * .4), 0)
    # the screw: sits in the panel, turns, pops out, bounces twice, rolls
    s = SCR[0]; hide1(SCR[1:], True); hide1([s], False); d = f - T_SCREW; SX = V((-.735, -.345, 1.63))
    if d < 0: q = CP.root.matrix_world @ SX; s.location = q; s.rotation_euler = (math.pi / 2, 0, (f - T_TOUCH) * .7 if f > T_TOUCH else 0)
    else:
        G = .012; x, y, z = SX.x + .008 * d, SX.y - .024 * min(d, 24), None; t, z0, v = d, SX.z, .055
        for _ in range(4):
            tl = (v + math.sqrt(v * v + 2 * G * max(0, z0 - .045))) / G
            if t <= tl or v < .02: z = max(.045, z0 + v * t - G * t * t / 2) if t <= tl else .045; break
            t -= tl; z0 = .045; v = (G * tl - v) * .45
        s.location = (x, y, z if z is not None else .045); s.rotation_euler = (math.pi / 2 + .5 * min(d, 24), 0, .35 * min(d, 24)) if d < 24 else (math.pi / 2, 0, .35 * 24)
    s.scale = (1.35,) * 3
def hide1(L, on):
    for e in L:
        for o in [e, *e.children_recursive]: o.hide_render = on
def ride(f):
    """truck, wheels and scenery"""
    z, p = truck(f); TRK.location = (0, 0, z); TRK.rotation_euler = (.018 * math.sin(f * .9) * 1, p, 0)
    for e, x, y in WH: e.location = (x, y, WR + .012 + hump_z(f, x)); e.rotation_euler = (0, f * SPD / WR, 0)
    for e, x0 in MV: e.location.x = (x0 - SPD * (f - CUT1) + LL / 2) % LL - LL / 2
    for i, e in enumerate(PST): e.location.x = 1.6 * (i - 8) - (SPD * f) % 1.6
    for e, h in HMP: e.location.x = FX - (f - h) * SPD
    for i, (e, q) in enumerate(CL_): e.location = q - V((.02 * (f - 700), 0, 0))
    for i, o in enumerate(DUST): a = (f * .5 + i) % 12; k = a / 12; o.location = ((RX_, FX)[i % 2] - .40 - .75 * k - .05 * (i % 3), (-1.3, .9, -1.0)[i % 3], .05 + .24 * k ** 1.5); q = .015 + .115 * math.sin(math.pi * min(1, k * 1.02)) ** .8 * (1 - .3 * k) * (1 - k ** 4); o.scale = (q,) * 3
    DR.at(2.30, -.42, 34, 1.36 - .56 + .06 * math.sin(f * .6) * .3); w = V((CX1 - .36, -.56, 1.92)); th = f % 24
    DR.pose(f, "laugh" if f % 40 < 24 else "grin", legs=((.09, -.30, .22), (-.09, -.30, .22)), armR=V((2.40, -.60, 1.80)), armL=V((2.60, -.50, 1.93)), bob=.018 * math.sin(f * .75), head_tilt=.10 * math.sin(f * .26), look=0)
JMP = []                                                       # the computer is thrown up when the rear wheels hit
for h, a in HITS:
    t = h + LAG; JMP.append((t - 1, 13 if a > 1.5 else 8.5, .42 if a > 1.5 else .15))
def hop(f):
    for i, (t, n, h) in enumerate(JMP):
        if t <= f < t + n: u = (f - t) / n; return h * 4 * u * (1 - u), (1 if i % 2 else -1) * D(11 if h > .3 else 5.5) * math.sin(math.pi * u), 0, i
        if t + n <= f < t + n + 3: return 0, 0, 1 - (f - t - n) / 3, i
    return 0, 0, 0, 0
def rough(f):
    ride(f); CP.root.parent = CPR; CPR.location = (CPX, 0, BZ); CPR.rotation_euler = (0, 0, 0)
    h, a, sq, i = hop(f); CP.root.location = (.03 * math.sin(f * .5), 0, h + .85 * abs(math.sin(a)) * .9); CP.root.rotation_euler = (0, a, .03 * math.sin(f * .9)); CP.root.scale = (1 + .03 * sq, 1, 1 - .07 * sq)
    CP.face("scared" if BIG - 3 <= f < BIG + 14 or f < CUT1 + 8 else "sick"); CP.reels(.5 * math.sin(f * .8)); CP.blink(f, 2); TG.scale = (0, 0, 0)
    for i, s in enumerate(SCR):                                # small parts fly off on the big one
        t0 = BIG + 1 + i; d = f - t0; hide1([s], not 0 <= d < 26)
        s.location = (CPX - .1 + .27 * i - (.10 + .025 * i) * d, -.42 - .02 * d, BZ + 2.0 + .13 * d - .0085 * d * d); s.rotation_euler = (d * .7, d * .5, i); s.scale = (1.9,) * 3
def soft_ride(f):
    CPX = CPX3                                                # a little further back, so that Al can run round it
    ride(f); z, p = truck(f); hide1(SCR, True); TG.scale = (0, 0, 0)
    calm = ss((f - W0 - 6) / 14); fl = .05 * math.sin((f - 797) * .16) ; zc = z - CPX * math.sin(p)
    gap = .255 + fl * calm - zc * lerp(.55, .92, calm); gap = max(.10, min(.42, gap)); CPR.location = (CPX, 0, BZ); CPR.rotation_euler = (0, -p * lerp(.4, .9, calm) + .018 * calm * math.sin((f - 797) * .13), 0)
    CP.root.parent = CPR; CP.root.location = (0, 0, gap); CP.root.rotation_euler = (0, 0, 0); CP.root.scale = (1, 1, 1); PADT.location = (0, 0, gap - .012)
    CP.face("scared" if f < W0 + 8 else "happy" if f < BLISS else "calm"); CP.reels(f * .05); CP.blink(f, 6)
    def cu(u, v): x, y = CUPATH(-u); b = 1 + (.10 + .35 * max(0, .26 - gap)) * np.sin(np.pi * v) * .5; return x * b, y * b * 1.02, .012 + v * (gap - .03)
    CUSH.shape(cu, 1)
    k = ss((f - W0) / (W1 - W0)) if f < W1 else 1; k = max(.03, lerp((f - W0) / (W1 - W0), k, .5) if f < W1 else 1)
    q = PATH(np.array([k * .999])); q2 = PATH(np.array([k * .999 - .012])); P0 = V((q[0][0], q[1][0], 0)); tn = (P0 - V((q2[0][0], q2[1][0], 0))).normalized(); ou = V((tn.y, -tn.x, 0)) * -1
    if ou.dot(P0) < 0: ou = -ou
    def wr(u, v):
        s = np.minimum(u, k) * .999; x, y = PATH(s); over = u > k; r = .10 * over; x = np.where(over, P0.x + ou.x * .17 + .06 * np.cos(u * 60), x); y = np.where(over, P0.y + ou.y * .17 + .06 * np.sin(u * 60), y); return x, y, gap + .03 + v * .98
    WR1.shape(wr, -1)
    rc = V((CPX, 0, 0)) + P0 + ou * .19; RL.location = (rc.x, rc.y, BZ + .02 + .10 * (1 - ss((f - W1) / 4))); RL.rotation_euler = (0, 0, -k * PL / .17 * .5); st = 1 - .25 * k; RL.scale = (st, st, 1)
    # Al runs round with the roll, ends on the right
    ap = rc + ou * .33 - tn * .10; run_ = f < W1; yw = math.degrees(math.atan2(tn.x, -tn.y)); toroll = math.degrees(math.atan2(-ou.x, ou.y))
    if run_:
        yy = yw * 1.0; d = k * (PL + 2); ph = d / .56; lg = walk_feet(ph, .30, .10); AL.at(ap.x, ap.y, yy, BZ)
        AL.pose(f, "grin", armL=V((rc.x, rc.y, BZ + .62)) + ou * .17 + tn * .05, armR=V((rc.x, rc.y, BZ + .80)) + ou * .17 - tn * .05, legs=lg, bob=.02 * abs(math.sin(ph * math.tau)), lean=.10)
    else:
        u = ss((f - W1) / 7); e = V((1.33, -.62, 0)); p_ = ap.lerp(e, u); AL.at(p_.x, p_.y, lerp(yw % 360 - 360 if yw % 360 > 180 else yw, -20, u), BZ); top = V((rc.x - .02, rc.y - .06, BZ + 1.02))
        ph = u * .5; lg = walk_feet(ph, .28 * math.sin(math.pi * u), .06) if u < 1 else None; wv = math.sin((f - W1) * .32)
        AL.pose(f, "laugh" if f < 812 else "smile", armR=V((CPX + .99, -.46, BZ + .92 + fl)), armL=(.28 + .03 * wv, -.10, lerp(.6, 1.04, u) + .04 * wv), legs=lg, head_tilt=.05 * wv, look=0)
    # Marc behind it on a crate: throws the hood over the top, then hugs it
    hk = ss((f - H0) / (H1 - H0 - 2)); lift = .32 * (1 - ss((f - H0) / (H1 - H0))) + .04 * bump(f, H0 - 1, 6); ovs = .10 * math.exp(-max(0, f - H1) / 3) * math.sin((f - H1) * 1.1) if f > H1 - 1 else 0; ztop = gap + 1.80
    ang = lerp(D(38), D(90), hk) - ovs; hw, L = .86 + .10, ARCL
    def hd(u, v):
        s = (u - .5) * L; a = np.abs(s); r = .13; fl0 = hw - r; arc_ = r * ang; t = np.clip(a - fl0, 0, arc_) / r; rest = np.maximum(0, a - fl0 - arc_)
        x = np.minimum(a, fl0) + r * np.sin(t) + rest * np.cos(ang); zz = -r * (1 - np.cos(t)) - rest * np.sin(ang); sag = .05 * (1 - hk) * np.cos(a * 2.2)
        return np.sign(s) * x, -.475 + v * .95 + 0 * s, ztop + lift + zz + sag + .012 * np.sin(v * 9 + 2 * s) * (1 - hk)
    HOOD.shape(hd, 1)
    MC_.at(CPX - .10, .80, 0, BZ + 1.42); M_ = Matrix.Translation(V((CPX, 0, BZ))); hz = BZ + ztop + lift
    hold_ = [V((CPX - .10 + s * .36, lerp(.44, .30, hk), hz + .05)) for s in (1, -1)]; pt = .05 * max(0, math.sin((f - H1) * .45)) * (f > H1 + 2)
    MC_.pose(f, "shock" if f < W0 + 2 else "grin" if f < 806 else "happy", armL=hold_[0] + V((0, 0, pt)), armR=hold_[1], head_tilt=.07 * math.sin((f - H1) * .16) * hk, lean=.10 * hk, look=0)

CAMS = [(F0, 0, CUT1, (.20, -7.35, 1.85), (.03, 0, 1.22), 46, (-.12, -6.75, 1.72), (.03, 0, 1.18), 46, 0, 5.0, V((0, -.35, 1.2)), .25),
        (CUT1, 0, CUT2, (.55, -9.7, 2.85), (.97, 0, 1.62), 46, (1.00, -9.2, 2.75), (.93, 0, 1.62), 46, 0, 5.0, V((CPX, -.4, 1.9)), .2),
        (CUT2, 0, F1, (.02, -7.9, 3.35), (.08, 0, 1.92), 46, (.48, -6.95, 3.2), (.31, 0, 1.90), 46, 0, 5.0, V((CPX, -.5, 1.9)), .3)]
KICKS += [(T_TOUCH + 1, .10), (BIG, .55), (CUT2 + 2, .12)]
_on = [None]
def anim(f):
    s = 0 if f < CUT1 else 1 if f < CUT2 else 2
    for o in LABO: o.hide_render = s != 0
    for o in ROADO: o.hide_render = s == 0
    for o in SHOT3: o.hide_render = s != 2
    cams(f, CAMS); (lab, rough, soft_ride)[s](f); cams(f, CAMS)
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), "bubbles", [len(w.c) for w in (WR1, HOOD, CUSH)], flush=True)
    run(anim, soft={TAG, TAGB, *WRO})
