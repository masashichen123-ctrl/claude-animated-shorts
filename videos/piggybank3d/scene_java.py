# Java by night: over the rice terraces, through the brick gate, to the stall of the clay pigs. 492-746 "Meanwhile, on the island of Java, people had clay pigs with coin slots more than 500 years ago. To get the money out, you smashed the pig."
import os, sys; os.environ["BLIGHT"] = "day"
from kit import *
from kit import _em, _hull, _cyl
from mathutils import Euler
F0, F1 = 492, 746; LIT = 526; TURN = 574; COIN = 599; SNZ = 651; HIT = 713
T.sky(top="#1c1a5e", mid="#40349f", horizon="#9a58b4", ground="#2c2a5a"); sun.data.energy *= .90; sun.data.color = (.86, .84, 1.0)
G1 = tn("jgrass", "#3f9f78", (.50, .44, .86)); G2_ = tn("jgrass2", "#2f8570", (.50, .44, .86)); EARTH = tn("jearth", "#a86a58", (.58, .46, .78)); STONE = mk("jstone", "#b9a6c0", shade=(.58, .50, .80))
GLOW = T.flat("j_glow", "#ffc552", 1.25); GOFF = T.flat("j_goff", "#6a5a86", 1.0); FLAME = T.flat("j_flame", "#ffb52e", 2.4)
# ---------------- far things: stars, moon, volcanoes, terraces
R = random.Random(12); st = MB()
for i in range(230): a, h = R.uniform(-.95, .95), R.uniform(.10, 1.05); d = 95; r = R.choice((.10, .14, .2)); st.box((r, .05, r), (d * math.sin(a), d * math.cos(a), d * math.tan(h * .75)))
st.obj("stars", T.flat("j_star", "#fff6d8", 1.6), FAR); T.ell("moon", (5.2, .3, 5.2), (-12, 90, 36), T.flat("j_moon", "#fff0b8", 1.5), c=FAR); T.ell("halo", (7.6, .2, 7.6), (-12, 91, 36), T.flat("j_halo", "#b08ae8", 1.0, .35), c=FAR); [T.ell(f"cr{i}", (r, .1, r), (-12 + x, 89.6, 36 + z), T.flat("j_crat", "#f2d28a", 1.4), c=FAR) for i, (x, z, r) in enumerate(((-1.6, 1.4, 1.0), (1.4, -1.2, 1.3), (1.9, 2.0, .6), (-2.0, -2.0, .7)))]
def volc(n, x, y, r, h, col, sd):
    bm = bmesh.new(); seg = 40; pr = [(1, 0), (.72, .16), (.48, .38), (.29, .64), (.16, .90), (.13, 1.0), (.09, .97), (0, .94)]; q = random.Random(sd); k = [q.uniform(-.06, .06) for _ in range(seg)]; rows = [[bm.verts.new((r * a * (1 + k[i] + k[(i * 7 + j) % seg] * .5) * math.cos(math.tau * i / seg), r * a * (1 + k[i]) * math.sin(math.tau * i / seg), h * z)) for i in range(seg)] for j, (a, z) in enumerate(pr)]
    for a, b in zip(rows, rows[1:]): [bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i])) for i in range(seg)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, tn("jv" + n, col, (.50, .42, .86), ao=False), FAR); o.location = (x, y, 0); return o
volc("vo1", 13, 78, 27, 27, "#6a5ac0", 3); volc("vo2", -26, 84, 24, 15, "#5a4fb0", 5); volc("vo3", 38, 86, 22, 13, "#584cae", 8)
SMK = []
for i in range(5): o = T.ell(f"sm{i}", (1, 1, .8), (0, 0, 0), T.flat("j_smk", "#c9a0dc", 1.0, .75), c=FAR, seg=20, rings=12); SMK.append(o)
def ricet(d, S):
    w, h = S
    for y in range(h): q = y / h; d.line((0, y, w, y), fill=(int(lerp(96, 150, q)), int(lerp(112, 124, q)), int(lerp(214, 226, q))))
    q = random.Random(4); [d.line((x, y, x + q.randint(40, 120), y), fill="#c8b0f4", width=5) for x, y in ((q.randint(0, w), q.randint(0, h)) for _ in range(26))]
    for j in range(8):
        for i in range(16): x, y = (i + .5 * (j % 2)) * w / 16 + 10, (j + .5) * h / 8; [d.line((x, y, x + dx, y - 34), fill="#7fe08a" if (i + j) % 3 else "#4fc07a", width=8) for dx in (-16, 0, 16)]
RICE = T.toon("j_rice", "#ffffff", tex=tex("j_rice", (1024, 1024), ricet), shadow=(.62, .56, .90), ao=False); BANK = tn("jbank", "#48b07a", (.46, .42, .84)); BANK2 = tn("jbank2", "#2f8f78", (.46, .42, .84))
def strip(n, side, k, y0, y1, x0, w, z0, dz, sd):
    m = 46; fx = lambda y, j: side * (x0 + j * w + .55 * math.sin(y * .33 + sd + j * .6) + .30 * math.sin(y * .81 + sd * 2 + j)); ys = [lerp(y0, y1, i / m) for i in range(m + 1)]; a = MB; bm = bmesh.new(); uv = bm.loops.layers.uv.new(); z = z0 + dz * k
    rows = [(fx(y, k), fx(y, k + 1.25), y) for y in ys]; A_ = [(bm.verts.new((p, y, z)), bm.verts.new((q, y, z)), bm.verts.new((p - side * .10, y, z + .10)), bm.verts.new((p - side * .34, y, z + .10)), bm.verts.new((p - side * .55, y, z - dz - .05))) for p, q, y in rows]
    for u, v in zip(A_, A_[1:]):
        for i, (s, t) in enumerate(((0, 1), (2, 0), (3, 2), (4, 3))): f_ = bm.faces.new((u[s], u[t], v[t], v[s])); f_.material_index = 0 if i == 0 else 1 if i == 3 else 2
    for f_ in bm.faces:
        for l in f_.loops: l[uv].uv = (l.vert.co.x / 3.2, l.vert.co.y / 3.2)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if sum(f_.normal.z for f_ in bm.faces if f_.material_index == 0) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    return T.mesh_obj(n, bm, [RICE, BANK, BANK2], W if y0 < 0 else FAR, smooth=False)
for s in (-1, 1):
    for k in range(7): strip(f"te{s}{k}", s, k, -44, -10.5, 2.2, 1.9, .30, .52 + .03 * k, 1.7 * s + 2)
    for k in range(8): strip(f"tb{s}{k}", s, k, 13, 52, 3.4 - (s > 0) * .6, 2.4, .35, .75, 2.9 * s + 1)
T.box("ground", (120, 130, .2), (0, 20, -.10), G2_, c=W); pth = T.box("path", (3.0, 60, .02), (0, -16, .012), T.toon("j_path", "#ffffff", tex=P.cobbles("j_pathp") if hasattr(P, "cobbles") else tex("j_pathp", (512, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#8a6a9a"), [d.rounded_rectangle((i * 128 + 8 + (j % 2) * 64 - 64, j * 85 + 7, i * 128 + 120 + (j % 2) * 64 - 64, j * 85 + 78), 24, fill=("#c89a94", "#b98a96", "#d4a898")[(i * 2 + j) % 3], outline="#5a4474", width=6) for i in range(5) for j in range(6)])), shadow=(.56, .48, .82))); T.uv_box(pth, 1.5)
# ---------------- split gate of red brick
def brick(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#8a3f48")
    for j in range(12):
        for i in range(-1, 7): x, y = i * w / 6 + (j % 2) * w / 12, j * h / 12; d.rectangle((x + 4, y + 4, x + w / 6 - 4, y + h / 12 - 4), fill=("#d8664a", "#c8583f", "#e2755a")[(i * 3 + j * 5) % 3])
BRK = T.toon("j_brick", "#ffffff", tex=tex("j_brick", (768, 768), brick), shadow=(.60, .44, .78)); GY = -7.6
for s in (-1, 1):
    z = 0
    for j, (w, h, d_) in enumerate(((2.3, .55, 1.5), (2.0, 1.2, 1.15), (2.15, .22, 1.3), (1.65, .75, 1.0), (1.8, .20, 1.12), (1.28, .62, .86), (1.4, .18, .96), (.90, .52, .70), (1.0, .16, .80), (.52, .46, .52), (.60, .14, .60), (.24, .42, .30))): x = s * (1.02 + w / 2); o = box(f"gt{s}{j}", w, d_, h, (x, GY, z + h / 2), BRK if j not in (2, 4, 6, 8, 10) else STONE, .02, c=W); T.uv_box(o, .9) if j not in (2, 4, 6, 8, 10) else 0; z += h
    o = box(f"gp{s}", .50, .50, .95, (s * 1.75, GY - 1.25, .475), STONE, .03, c=W)
    for q in (.0,): lathe(f"gpl{s}", [(0, 0), (.10, 0), (.20, .08), (.17, .15), (0, .15)], mk("jclay", "#c4552e", shade=(.60, .46, .62)), W, 24).location = (s * 1.75, GY - 1.25, .95)
# ---------------- lamps, palms, houses
LMP = []
def lamp(x, y, z, r=.05):
    o = T.ell(f"lm{len(LMP)}", (r, r, r * 1.6), (x, y, z), GOFF, c="noline", seg=14, rings=10); _hull(o, .006, taper=0); o.visible_shadow = False; p = T.point(f"lp{len(LMP)}", (x, y - .05, z + .05), "#ff9a3a", 0, .2) if len(LMP) % 2 == 0 and r < .12 else None; LMP.append((o, y, p, r)); return o
for s in (-1, 1): lamp(s * 1.75, GY - 1.25, 1.18, .075)
def palm(n, x, y, h, bend, sd):
    q = random.Random(sd); P0 = V((x, y, 0)); pts = [P0 + V((bend * (i / 7) ** 2, 0, h * i / 7)) for i in range(8)]; tr = mk("jtrunk", "#9a6a5a", shade=(.56, .46, .78))
    for i, (a, b) in enumerate(zip(pts, pts[1:])): o = rod(f"{n}t{i}", a, b, .15 - .010 * i, tr, c="noline"); _hull(o, .014, taper=0)
    top = pts[-1]; bm = bmesh.new()
    for i in range(10):
        a = math.tau * i / 10 + q.uniform(-.2, .2); L = q.uniform(1.4, 1.8); dr = V((math.cos(a), math.sin(a), 0)); sd_ = V((-dr.y, dr.x, 0)); prev = None
        for j in range(8): u = j / 7; c = top + dr * L * u + V((0, 0, .75 * u - 1.6 * u * u)); w = .24 * math.sin(math.pi * (.12 + .88 * u)) + .01; e = (bm.verts.new(c - sd_ * w - V((0, 0, w * .5))), bm.verts.new(c), bm.verts.new(c + sd_ * w - V((0, 0, w * .5)))); prev and [bm.faces.new((prev[k], prev[k + 1], e[k + 1], e[k])) for k in (0, 1)]; prev = e
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.03); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n + "l", bm, tn("jpalm", "#3fb87a", (.42, .40, .84)), W, smooth=False); [T.ell(f"{n}c{i}", (.12, .12, .14), (top.x + .14 * math.cos(i * 2.1), top.y + .14 * math.sin(i * 2.1), top.z - .12), tr) for i in range(3)]
for i, (x, y, h, b) in enumerate(((-3.0, -5.2, 5.0, .9), (3.3, -5.8, 5.6, -.8), (-3.6, 4.6, 5.2, .8), (3.7, 5.2, 5.8, -.9), (-6.4, 7.5, 6.4, 1.1), (7.2, 9.0, 6.6, -1.2), (1.6, 11.5, 6.0, .7), (-5.0, -14, 5.6, 1.0), (6.0, -19, 5.8, -1.2), (-7.5, -25, 6.0, 1.2))): palm(f"pm{i}", x, y, h, b, i + 3)
THA = T.toon("j_thatch", "#ffffff", tex=tex("j_thatch", (512, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#b06a6a"), [d.line((x, y, x + 5 * math.sin(x), y + 60), fill=("#d08a70", "#8f5068", "#e0a07a")[(x // 8 + y // 40) % 3], width=6) for y in range(-20, 520, 40) for x in range(0, 520, 8)])), shadow=(.56, .44, .80)); WAL = tn("jwall", "#9484c4", (.62, .48, .80)); POST = mk("jpost", "#a0584a", shade=(.58, .44, .76))
THA2 = T.toon("j_thatch2", "#ffffff", tex=tex("j_thatch2", (512, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#6a56a0"), [d.line((x, y, x + 5 * math.sin(x), y + 60), fill=("#7c66b4", "#57478c", "#8a72c0")[(x // 8 + y // 40) % 3], width=6) for y in range(-20, 520, 40) for x in range(0, 520, 8)])), shadow=(.52, .44, .82))
def roof(n, x, y, z, prof, m=None):
    """four-sided tiered roof from (half x, half y, z)"""
    bm = bmesh.new(); rows = [[bm.verts.new((x + sx * a, y + sy * b, z + c)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, b, c in prof]
    for p, q in zip(rows, rows[1:]): [bm.faces.new((p[i], p[(i + 1) % 4], q[(i + 1) % 4], q[i])) for i in range(4)]
    bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, m or THA, W, smooth=False); T.uv_box(o, 1.1); return o
for i, (x, y, w, d_) in enumerate(((-3.4, 7.6, 1.5, 1.2), (3.5, 8.4, 1.6, 1.2), (-6.8, 11.0, 1.6, 1.3), (6.9, 12.2, 1.7, 1.3), (.2, 14.5, 1.8, 1.3))):
    box(f"ho{i}", 2 * w - .5, 2 * d_ - .5, 1.7, (x, y, .95), WAL, .02, c=W); box(f"hb{i}", 2 * w, 2 * d_, .20, (x, y, .10), STONE, .02, c=W); roof(f"hr{i}", x, y, 1.55, ((w + .35, d_ + .35, 0), (w + .35, d_ + .35, .08), (w * .55, d_ * .5, .75), (w * .42, d_ * .36, 1.75), (w * .46, d_ * .10, 1.85)), THA2); box(f"hd{i}", .55, .06, 1.15, (x, y - d_ + .24, .78), T.flat("j_door", "#ffb54a", 1.3), .01, c=W)
    for s in (-1, 1): box(f"hp{i}{s}", .12, .12, 1.5, (x + s * (w - .05), y - d_ + .02, .95), POST, .01, c=W); lamp(x + s * (w - .05), y - d_ - .22, 1.35, .09)
# ---------------- the stall
TZ, TY0, TY1 = .62, -.36, .28; WO = T.toon("j_wood", "#ffffff", tex=P.planks("j_woodp", "#c07048", "#6a3440", 4, vertical=False, size=512), shadow=(.60, .46, .78)); o = box("stt", 3.9, TY1 - TY0, .07, (0, (TY0 + TY1) / 2, TZ - .035), WO, .012, c=W); T.uv_box(o, .9)
def cloth(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#7a2f5a"); d.rectangle((0, 0, w, 22), fill="#ffc85a"); d.rectangle((0, h - 40, w, h - 18), fill="#ffc85a")
    for i in range(6):
        for j in range(2): x, y = (i + .5 * (j % 2) + .25) * w / 6, 90 + j * 110; [d.ellipse((x + 26 * math.cos(a) - 17, y + 26 * math.sin(a) - 17, x + 26 * math.cos(a) + 17, y + 26 * math.sin(a) + 17), fill="#f08a5a") for a in (0, 1.57, 3.14, 4.71)]; d.ellipse((x - 12, y - 12, x + 12, y + 12), fill="#ffe2a0")
CLT = T.toon("j_cloth", "#ffffff", tex=tex("j_cloth", (1024, 300), cloth), shadow=(.62, .46, .82)); picture("stc", tex("j_cloth", (1024, 300), cloth), 3.8, .50, (0, TY0 - .012, TZ - .32), c=W, d=.02).data.materials[0] = CLT
o = box("step", 3.9, .46, .07, (0, -.66, .20), WO, .012, c=W); T.uv_box(o, .9); [box(f"stl{x}", .10, .40, .17, (x, -.66, .085), POST, .01, c=W) for x in (-1.7, 0, 1.7)]
for s in (-1, 1):
    for y in (-.30, 1.5): box(f"spo{s}{y}", .13, .13, 2.75, (s * 2.05, y, 1.375), POST, .012, c=W); box(f"spb{s}{y}", .24, .24, .16, (s * 2.05, y, .08), STONE, .02, c=W)
roof("sro", 0, .6, 2.62, ((2.55, 1.45, 0), (2.55, 1.45, .10), (1.35, .70, .62), (1.0, .42, 1.45), (1.1, .10, 1.55))); rod("srb", V((-2.05, -.30, 2.45)), V((2.05, -.30, 2.45)), .05, POST)
for i, x in enumerate((-1.62, -.98, -.34, .34, .98, 1.62)): z = 2.02 - .10 * (i % 2); rod(f"lc{i}", V((x, -.30, 2.45)), V((x, -.30, z + .1)), .007, INKT, c="noline"); o = lathe(f"lh{i}", [(0, .17), (.05, .16), (.12, .10), (.14, .08), (0, .08)], mk("jclay", "#c4552e"), "noline", 24); o.location = (x, -.30, z); _hull(o, .007, taper=0); lamp(x, -.30, z + .02, .062)
def POTP(r):
    """round pot: smooth curve through a few heights"""
    p = [(.50, 0), (.80, .22), (.96, .60), (.90, 1.05), (.66, 1.40), (.46, 1.62), (.48, 1.74), (.60, 1.85)]; out = [(0, 0)]; q = [p[0], *p, p[-1]]
    for i in range(1, len(q) - 2):
        for j in range(5): t = j / 5; out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) * r for a, b, c, d in zip(*q[i - 1:i + 3])))
    return out + [(.60 * r, 1.85 * r), (.48 * r, 1.85 * r), (.36 * r, 1.62 * r), (0, 1.6 * r)]
# back of the stall: shelf of pots and a painted cloth
box("bsh", 3.8, .30, .06, (0, 1.45, 1.10), WO, .01, c=W); box("bsh2", 3.8, .30, .06, (0, 1.45, 1.72), WO, .01, c=W)
for i in range(8):
    for j in range(2):
        x = -1.65 + .47 * i + .1 * j; r = .13 + .03 * ((i + j) % 3); o = lathe(f"pt{i}{j}", POTP(r), mk(f"jpot{(i + j) % 3}", ("#d86a3a", "#e89a4a", "#8a5ab0")[(i + j) % 3], shade=(.60, .46, .74)), W, 48, smooth=True); o.location = (x, 1.42, 1.13 + .62 * j)
finish_uv()
# ---------------- actors
HR_ = .245; HP = Pig("hp", "java", HR_, wob=.02); OP = []
for i, (x, y, z, r, yw) in enumerate(((-.76, -.10, TZ, .165, -14), (.80, -.10, TZ, .175, -46), (-1.24, -.02, TZ, .185, -8), (1.30, -.02, TZ, .165, -52), (-.98, -.68, .235, .15, -18), (-.42, -.70, .235, .13, -34), (.46, -.70, .235, .135, -30), (1.02, -.68, .235, .155, -48), (-1.68, -.10, TZ, .15, 4), (1.72, -.10, TZ, .15, -60))): OP.append((Pig(f"o{i}", "java", r, wob=.02), x, y, z, yw))
JW, JM = jwoman(), jman(); CO = coin("co", .070, .018, True); FC = [coin(f"fc{i}", .064, .017, True) for i in range(46)]; ML = mallet(); _bs = T.bm_sphere; T.bm_sphere = lambda r_, a, b: _bs(r_, 110, 70); SH_ = shards("sh", HP, 22); T.bm_sphere = _bs; JCO = mk("jcoin", "#ffd040", shade=(.80, .56, .46), gloss=.5); PF = puffs(9); ST = [star(f"st{i}", "#ffe04a") for i in range(8)]; [_hull(o, .10, taper=0) for o in ST]
for c_ in (CO, *FC):
    for o in c_.children_recursive:
        if o.data and o.data.materials and o.data.materials[0].name.endswith("bronze"): o.data.materials[0] = JCO
FF = []; q = random.Random(9)
for i in range(30): FF.append((T.ell(f"ff{i}", (.022, .022, .022), (0, 0, 0), T.flat("j_fire", "#d8ff4a", 1.15), c="noline", seg=10, rings=6), q.uniform(-2.6, 2.6), q.uniform(-1.0, 2.6), q.uniform(.5, 2.4), q.uniform(0, 6), q.uniform(.05, .10))); FF[-1][0].visible_shadow = False; FF[-1] = (FF[-1][0], FF[-1][1], max(FF[-1][2], 1.15) if abs(FF[-1][1]) < 1.15 else FF[-1][2], *FF[-1][3:])
SW = ST[:0]; ZT = V((0, -.08, TZ))
def dirv(a, b, u): return a.lerp(b, u).normalized()
D0, D1 = V((-.45, .10, .90)).normalized(), V((.62, -.70, -.12)).normalized(); NN = D0.cross(D1).normalized()
def mrot(d): x = NN.cross(d).normalized(); return Matrix((x, d.cross(x), d)).transposed().to_euler()
def land(p, v, g, fl): return (v[2] + math.sqrt(max(0, v[2] ** 2 + 2 * g * max(0, p[2] - fl)))) / g
def toss(o, t, p, v, g, fl, rot, rq, q0=None):
    """thrown piece: turns in the air, comes down flat (rq), one small hop, lies still"""
    T0 = land(p, v, g, fl); u = min(t, T0); o.location = (p[0] + v[0] * u, p[1] + v[1] * u, p[2] + v[2] * u - g * u * u / 2 if t < T0 else fl + .025 * math.sin(math.pi * clamp((t - T0) / 5))); q = Euler([w_ * u for w_ in rot]).to_quaternion()
    if q0: q = q @ q0
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = q.slerp(rq, ss((t - T0 + 8) / 8)); show(o, 1)
def anim(f):
    ng = ss((f - 520) / 34); grade((lerp(.86, 1.02, ng), lerp(.78, .94, ng), lerp(1.04, .90, ng))); sun.data.color = (lerp(.86, 1.0, ng), lerp(.84, .93, ng), lerp(1.0, .80, ng)); w = math.sin(f * .3); [show(o, 0) for o in [*PF, *ST]]
    for i, o in enumerate(SMK): u = ((f - F0) / 150 + i / 5) % 1; o.location = (13 + 5 * u * u + .6 * math.sin(i * 2 + f * .03), 78, 27.5 + 9 * u); show(o, (.9 + 2.6 * u) * math.sin(math.pi * min(1, u * 1.25)) ** .5 if u < .8 else 0)
    for i, (o, y, p, r) in enumerate(LMP):
        t0 = LIT + max(0, (y + 9)) * .9; on = f >= t0; o.data.materials[0] = GLOW if on else GOFF; o.scale = (1 + .5 * bump(f, t0 + 1, 4) + .04 * math.sin(f * .9 + i * 2),) * 3
        if p: p.data.energy = (9 if r < .07 else 26) * ss((f - t0) / 3) * (1 + .06 * math.sin(f * 1.1 + i))
    for i, (o, x, y, z, a, s) in enumerate(FF): o.location = (x + .35 * math.sin(f * s + a), y + .3 * math.cos(f * s * .8 + a * 2), z + .22 * math.sin(f * s * 1.3 + a)); show(o, .35 + .9 * max(0, math.sin(f * .16 + a * 3)))
    # firefly number 0 comes to the pig's snout
    sn = ZT + V((-.262 * math.sin(D2(30)) * 1.32, -.262 * math.cos(D2(30)) * 1.32, HR_ * 1.56)); u0 = ss((f - 612) / 18)
    if 606 < f < 676: o = FF[0][0]; fr = V((-.9, -1.1, 1.6)); sp = V((.12 * math.sin(f * .5), .06 * math.cos(f * .4), .10 * math.sin(f * .37))) * (1 - u0); aw = max(0, f - SNZ); o.location = fr.lerp(sn, u0) + sp + V((-.05 * aw, -.03 * aw, .035 * aw)); show(o, .85 * (1 + .25 * math.sin(f * .7)) * (1 - ss((f - 668) / 7)))
    # the hero
    nC = f - COIN; sq = 1 - .11 * math.exp(-nC / 4) * math.cos(nC * .8) if nC >= 0 else 1; ins = ss((f - 636) / 12) * (f < SNZ); nS = f - SNZ; sq *= (1 + .07 * ins) * (1 - .16 * math.exp(-nS / 4) * math.cos(nS * .85) if nS >= 0 else 1); tr = bump(f, 706, 7) * (f < HIT); scared = ss((f - 684) / 8)
    tn_ = ss((f - TURN + 2) / 5); HP.at(ZT.x + .005 * math.sin(f * 2.3) * scared, ZT.y, TZ, -30); cr = f if 628 < f < SNZ else 0
    if f >= HIT: HP.hide()
    HP.pose(sq * (1 - .05 * tr), yaw=lerp(-18, 6, tn_) + 26 * bump(f, 590, 10) - 40 * ss((f - 672) / 8) * (1 - ss((f - 700) / 5)), pitch=4 + 12 * bump(f, 594, 9) - 12 * ins + 14 * bump(f, 646, 5) + 16 * scared, blink=1 if SNZ - 3 <= f < SNZ + 4 else pblink(f, 3, 44), brow="up" if f < 604 or 625 < f < 660 else "smug" if f < 625 else "sad" if f > 676 else None, mouth="smile" if COIN + 3 < f < 628 else "flat", look=(.0, .9 * bump(f, 594, 9)) if f < 612 else (.45 * u0, .10) if f < SNZ else (-.7 * ss((f - 672) / 6) * (1 - scared), .9 * scared), wide=1 + .15 * scared) if f < HIT else None
    # the others turn one after the other, later shy away
    for i, (p, x, y, z, yw) in enumerate(OP):
        t1 = TURN - 1 + abs(x) * 5; tt = ss((f - t1) / 5); d_ = f - HIT - 1 - abs(x) * 3; jmp = .10 * bump(d_, 4, 5); s = 1 if x > 0 else -1; aw = ss(d_ / 9); fear = f >= HIT; hop = .035 * bump(f, t1 + 2, 4)
        p.at(x + s * .055 * aw, y, z + jmp + hop, yw); lk = -yw * .0; seen = ss((f - 690) / 8); toward = clamp((D(math.atan2(-(ZT.x - x), -(ZT.y - .2 - y) if y < -.4 else .55)) if 0 else (-38 if x > 0 else 34)), -40, 40)
        p.pose(1 + .05 * bump(f, t1 + 2, 4) - .05 * aw, yaw=lerp(-20, 6, tt) + toward * seen * .8, blink=pblink(f, i + 4, 53 + i), brow="up" if fear else "smug" if 604 < f < 640 and i % 3 == 0 else "sad" if seen > .5 else None, mouth="flat" if seen > .4 else "smile", wide=1 + .22 * aw, pitch=2 + 5 * math.sin(f * .11 + i) * (1 - aw))
    # woman with the coin
    sl = HP.slotw() if f < HIT else ZT + V((.09, .05, .50)); wx, wy, wz_ = .39, .46, .12; hold = sl + V((.10, .12, .08)); up = ss((f - 578) / 12); rel = ss((f - COIN + 4) / 8); rest = V((wx - .24, wy - .13, 1.02)); hR = rest.lerp(hold + V((.02, .02, .055)), up).lerp(V((wx - .25, wy - .08, .98)), rel); hL = V((wx + .22, wy - .10, .92 + .02 * w)); pat = ss((f - 690) / 6); gasp = ss((f - HIT) / 4); hR = hR.lerp(V((wx + .015, wy - .235, 1.14)), gasp); hL = hL.lerp(V((wx + .185, wy - .235, 1.14)), gasp)
    JW.at(wx + .10 * gasp, wy, lerp(-14, -26, ss((f - 666) / 8)) + 10 * bump(f, 562, 12), wz_); JW.pose(f, "smile" if f < 575 else "tn_down" if f < COIN else "happy" if f < 640 else "smile" if f < 684 else "worried" if f < HIT else "gr_awe" if f < 733 else "worried", nb=f >= HIT, armL=hL, armR=hR, head_nod=.20 * up * (1 - rel), head_tilt=.05 * w, head_yaw=-.15 * up, lean=.06 * up * (1 - rel))
    if 584 < f < COIN: reach(f, JW, "R", hold + V((.02, .02, .055)) if 591 < f < COIN - 4 else JW.ch.hand_world("R"))
    dr = COIN - 5; dz = hold.z - sl.z
    if f < dr: CO.location = hR - V((.02, .02, .055)); show(CO, 1)
    elif f < COIN + 2: u = f - dr; CO.location = hold - V((.10 * min(1, u / 5), .12 * min(1, u / 5), .0085 * u * u - .02 * u)); show(CO, 1 if CO.location.z > sl.z - .05 else 0)
    elif SNZ <= f < SNZ + 15: u = f - SNZ; CO.location = sl + V((0, 0, .058 * u - .0040 * u * u)); show(CO, 1 if CO.location.z > sl.z - .05 else 0)
    else: show(CO, 0)
    CO.rotation_euler = (0, 0 if f < SNZ else (f - SNZ) * .5, HP.coin_rot())
    # man with the mallet
    go = key(f, (658, 0.), (686, 1.), e=lambda u: u * (2 - u) if u < 1 else 1); mx = lerp(-2.7, -.50, go); my = .60; mv = clamp((686 - f) / 5) * (f > 657); d = mx + 2.7; pt = bump(f, 693, 9); rs = ss((f - 697) / 8); hd = ss((f - 709) / 4) ** 2.2; yaw = lerp(62, 34, ss((f - 676) / 10)); aft = ss((f - 721) / 17)
    grip_c = V((mx - .20, my - .24, .84)); grip_u = V((mx - .15, my - .09, 1.20)); grip_d = V((-.39, .33, 1.09)); gr = grip_c.lerp(grip_u, rs).lerp(grip_d, hd); reb = 0 if f < HIT else .16 * bump(f, HIT + 4, 4); gr = gr + V((-.01, 0, reb * .15)); gr = gr.lerp(V((mx - .24, my - .14, .74)), aft) + V((-.02, -.07, 0)) * math.sin(math.pi * aft); dc = V((-.10, -.25, .95)).normalized()
    dd = dirv(dc, D0, rs); 
    if hd: dd = Matrix.Rotation(D0.angle(D1) * hd - reb * 1.6, 3, NN) @ D0
    if aft: dd = dirv(dd, V((-.35, -.35, -.85)).normalized(), aft)
    ML.location = gr; ML.rotation_euler = mrot(dd); tagv(ML, f > 655)
    lip = V((mx + .03, my - .225, 1.03)); hL = V((mx + .24, my - .16, .80)).lerp(lip, ss((f - 684) / 5) * (1 - rs)).lerp(V((mx + .27, my - .10, 1.02)), rs); hL = hL.lerp(V((mx + .16, my - .24, 1.0)), aft)
    ex = "smile" if f < 684 else "pt_huh" if f < 697 else "worried" if f < 704 else "ck_strain" if f < HIT + 5 else "gr_awe" if f < 731 else "worried"
    walk(JM, f, mx, my, yaw, d, mv, expr=ex, nb=f >= 697, armL=hL, armR=gr, head_nod=.12 * ss((f - 682) / 5), head_yaw=.10 - .35 * aft, head_tilt=.10 * pt + .04 * w, lean=.05 * mv - .06 * rs * (1 - hd) + .10 * hd) if f > 655 else (JM.at(-30, 0, 0), JM.pose(f, "smile", armL=(.2, -.1, .6), armR=(-.2, -.1, .6)))
    if f > 655: ML.location = JM.ch.hand_world('R')
    if f > 684: reach(f, JM, "R", gr)
    # smash
    t = f - HIT; q = random.Random(4); RZ_ = Matrix.Rotation(D2(-30), 3, "Z")
    for i, (o, hm, ou) in enumerate(SH_):
        a, b, c, g = q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(.4, 1), q.uniform(.6, 1.3)
        if t < 0: show(o, 0); continue
        p = ZT + RZ_ @ hm; n_ = RZ_ @ ou; v = n_ * .030 * g + V((0, -.006, .028 + .042 * c)); rq = (n_.rotation_difference(V((0, 0, 1)))) @ RZ_.to_quaternion(); fl_ = TZ + .050 + .012 * (i % 3); T0 = land(p, v, .0088, fl_); y_ = p.y + v.y * T0
        if y_ < TY0 + .03: v.y = (-1.05 - .15 * c - p.y) / land(p, v, .0088, .05); fl_ = .05          # over the front edge, past the step with the small pigs
        else:
            if y_ > TY1 - .12: v.y = (TY1 - .12 - .10 * c - p.y) / T0
            x_ = p.x + v.x * T0
            if abs(x_) > .46: v.x = (math.copysign(.34 + .12 * abs(a), x_) - p.x) / T0          # stays clear of the neighbours
        toss(o, t + .6, p, v, .0088, fl_, (a * .5, b * .5, a * .3), rq, RZ_.to_quaternion())
    for i, o in enumerate(FC):
        a, b, c, g = q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(0, 1), q.uniform(0, 1)
        if t < 0: show(o, 0); continue
        rest = (math.pi / 2 + .25 * a, .2 * b, a)
        if i < 16:                                                   # the fan: out to both sides and over the front edge, down to the paving
            sd = 1 if i % 2 else -1; vx = sd * (.008 + .026 * (i / 16)); toss(o, t + 1, (0, -.10, TZ + .30), (vx, -.024 - .008 * c, .078 + .030 * g), .0066, .035, (.35 * a, .45, .3 * b), Euler(rest).to_quaternion()); continue
        hx, hy = .30 * a * (1 - .3 * c), -.06 + .22 * b * (1 - .4 * c); fz = TZ + .012 + .11 * max(0, 1 - math.hypot(hx / .24, (hy + .06) / .17)) * (.4 + .6 * g); T_ = 15 + 14 * c; vz = .0088 * T_ / 2 + (fz - TZ - .30) / T_; toss(o, t + 1, (0, -.06, TZ + .30), (hx / T_, (hy + .06) / T_, vz), .0088, fz, (.5 * a, .6, .3 * b), Euler(rest).to_quaternion())
    if 0 <= t < 24: pose_puffs(PF[:6], (0, .16, TZ + .02), .70, t / 22, .04); [show(o, o.scale[0] * .55) for o in PF[:6]]; [(setattr(o, "location", ZT + V(((.34 + .5 * t / 14) * math.cos(.785 * i + .3), -.34, .26 + (.34 + .5 * t / 14) * math.sin(.785 * i + .3)))), show(o, .07 * math.sin(math.pi * clamp(t / 14)))) for i, o in enumerate(ST)]
    fh = lambda: ZT + V((0, 0, .3)); fg = lambda: V((0, GY, 1.5))
    cams(f, [(492, 0, 536, (-1.2, -36, 10.5), (1.6, 10, 6.4), 48, (0, -9.6, 1.95), (0, 2, 1.75), 48, 0, 11, lambda: V((0, -4, 1)), .25), (522, 26, 582, (0, -8.4, 1.80), (0, .5, 1.50), 48, (.02, -3.0, 1.62), (.02, .1, 1.02), 46, 0, 6, fh, .1), (574, 22, 668, (.10, -2.55, 1.66), (.05, .05, .98), 45, (-.10, -2.0, 1.56), (.02, .05, .98), 44, 0, 5, fh, .1), (656, 24, 712, (-.02, -2.72, 1.62), (-.06, .1, 1.03), 46, (.04, -2.68, 1.70), (-.04, .1, 1.05), 46, 0, 5, fh, .1), (712, 5, 747, (0, -2.85, 1.62), (-.02, .1, 1.06), 46, (.02, -2.62, 1.66), (-.0, .1, .98), 45, 0, 5, fh, .15)])
KICKS += [(COIN, .3), (SNZ, .25), (HIT, 1.3)]
if __name__ == "__main__": run(anim, cut=False)
