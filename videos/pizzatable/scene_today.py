# "Why is there a tiny table in your pizza? Because without it, the box eats the cheese." - today's dining room in the evening. Shot 1 = the table in the pizza, dad plucks it out. Shot 2 = without it the box comes alive.
import os; os.environ["BLIGHT"] = "interior"
from common import *; from common import _em, _hull, _cyl
import ast, char3d as C, random, faces as F
from char3d import FACES
from PIL import Image, ImageDraw

# ================================================================ timing (TIMING.md)
F0, F1 = 0, 140                     # on screen 0-136
S_LEAN = 14                         # they all lean closer ("a tiny")
S_POKE = 29                         # girl pokes the table, it jiggles ("table" 30)
S_LOOK = 45                         # parents look at each other ("your" 47)
S_BACK = 54                         # and back at the table
S_REACH, S_GRAB = 56, 66            # dad's hand goes in
S_PULL, S_LIFT, S_TOP = 68, 73, 83  # the cheese holds on / lets go ("without" 76)
CUT = 88
B_RISE = 88                         # the lid comes up by itself
B_EYES = 96                         # eyes pop up ("the box" 100)
B_WIND = 101                        # opens wide
B_SLAM = 107                        # "eats"
B_CHEW = 110
B_LICK, B_LICKED = 112, 120
B_OPEN = 121                        # "cheese": opens, all gone
B_SCREAM = 125
DEG = math.radians

# ================================================================ faces and textures of this file
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
def _eyes(d, b, lk, dy, r=.225, pr=.10, brows=((-.44, .02), (-.44, .02)), dx=.075):
    m = .06 * lk + .02
    for i, s in enumerate((-1, 1)):
        x, y = s * .245 + m, -.05
        if b: F.eye_closed(d, x, y)
        else:
            F.ell(d, x, y, r, r * 1.05, fill=F.WHITE, outline=F.INK, width=.045); px, py = x + dx * lk, y + dy; F.ell(d, px, py, pr, pr * 1.1); F.ell(d, px - pr * .32, py - pr * .42, pr * .33, pr * .35, fill=F.WHITE)
        F.brow(d, x, brows[i][0], s, brows[i][1], 0, .05)
    return m
def _huh(im, d, b, lk): m = _eyes(d, b, lk, .075, brows=((-.38, -.05), (-.50, -.06))); F.stroke(d, [(m - .13, .39), (m - .05, .345), (m + .04, .39), (m + .13, .345)], F.MW, taper=.4)
def _ooh(im, d, b, lk): m = _eyes(d, b, lk, -.075, brows=((-.46, -.02), (-.46, -.02))); F.open_mouth(im, m + .03 * lk, .32, .10, .10)
def _fear(im, d, b, lk): m = _eyes(d, b, lk, .06, pr=.055, brows=((-.40, -.11), (-.40, -.11))); F.stroke(d, [(m - .20 + .05 * i, .40 + (.030 if i % 2 else -.030)) for i in range(9)], F.MW * .85, taper=.3)
def _scream(im, d, b, lk):
    m = _eyes(d, 0, lk, .02, r=.215, pr=.050, brows=((-.47, -.12), (-.47, -.12))); F.ell(d, m, .425, .245, .245, fill=F.INK); F.ell(d, m, .43, .205, .205, fill=F.MOUTH); F.poly(d, F.arc(m, .60, .15, .10, 180, 360), F.TONGUE); F.stroke(d, [(m - .12, .275), (m + .12, .275)], .075, taper=.2, col=F.WHITE)
for n_, g_ in (("pt_huh", _huh), ("pt_ooh", _ooh), ("pt_fear", _fear), ("pt_scream", _scream)): _face(n_, g_)
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
def _paper(im, d, k):
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#ff9a62")
    for i in range(4):
        x = S * i / 4; d.rectangle((x, 0, x + S / 8, S), fill="#ffa971")
        for j in range(4): y = S * (j + .5 * (i % 2) + .25) / 4; cx = x + S * 3 / 16; r = S * .026; d.polygon([(cx, y - r * 1.5), (cx + r, y), (cx, y + r * 1.5), (cx - r, y)], fill="#ffd08a")
def _check(im, d, k):
    S = im.size[0]; n = 4; w = S / n; d.rectangle((0, 0, S, S), fill="#fff4de")
    for i in range(n):
        for j in range(n):
            a, b = i % 2, j % 2
            if a or b: d.rectangle((i * w, j * w, (i + 1) * w, (j + 1) * w), fill="#1fa39b" if a and b else "#8fd6c8")
def _dusk(im, d, k):
    S, H = im.size
    for y in range(H): u = y / H; a, b, t = ((38, 34, 110), (150, 70, 150), u / .6) if u < .6 else ((150, 70, 150), (255, 150, 90), (u - .6) / .4); d.line((0, y, S, y), fill=tuple(int(lerp(p, q, t)) for p, q in zip(a, b)))
    d.ellipse((S * .60, H * .10, S * .84, H * .10 + S * .24), fill="#fff3c0"); d.ellipse((S * .54, H * .07, S * .76, H * .07 + S * .22), fill="#383073"); R = random.Random(3)
    for i in range(26): x, y, r = R.random() * S, R.random() * H * .5, S * R.choice((.006, .009, .013)); d.ellipse((x - r, y - r, x + r, y + r), fill="#fff6d0")
    for i, (x, w, h) in enumerate(((-.02, .26, .36), (.22, .20, .25), (.40, .24, .42), (.62, .20, .28), (.80, .26, .38))):
        c = ("#2c2358", "#3a2c68")[i % 2]; d.rectangle((x * S, H * (1 - h), (x + w) * S, H), fill=c); d.polygon([((x - .02) * S, H * (1 - h)), ((x + w / 2) * S, H * (1 - h - .10)), ((x + w + .02) * S, H * (1 - h))], fill=c)
        for a in (.25, .65):
            for b in (.18, .5): d.rectangle(((x + w * a - .025) * S, H * (1 - h * (1 - b)), (x + w * a + .025) * S, H * (1 - h * (1 - b) + .045)), fill="#ffd45a")
def _art(cols):
    def fn(im, d, k): S, H = im.size; d.rectangle((0, 0, S, H), fill=cols[0]); d.ellipse((S * .15, H * .12, S * .85, H * .62), fill=cols[1]); d.polygon([(0, H), (S * .4, H * .45), (S * .8, H)], fill=cols[2]); d.polygon([(S * .4, H), (S * .8, H * .58), (S * 1.2, H)], fill=cols[3])
    return fn
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
WALL = tx("pt_paper", (512, 512), _paper, shadow=(.70, .46, .62)); CLOTH = tx("pt_check", (512, 512), _check, shadow=(.58, .62, .82)); SKYM = emit_tex("pt_duskm", tex("pt_dusk", (512, 512), _dusk))
FLOOR = T.toon("pt_floor", "#ffffff", tex=P.planks("pt_floor", "#c97f48", "#7a4630", 5, vertical=False, size=1024, joints=True)); WOOD = T.toon("pt_wood", "#ffffff", tex=P.planks("pt_wood", "#a85c38", "#5e301e", 3, size=512, vertical=False, nails=False)); WHT = T.toon("pt_wht", "#fff3e0", shadow=(.62, .56, .78))
# small tools and the cat of the tennis Short (../tennis/scene_sofa.py)
SOFT = set(); _src = open(os.path.join(HERE, "..", "tennis", "scene_sofa.py")).read()
def sm(c, **k): k = {**dict(shade=(.62, .54, .74), lo=0., hi=1.2), **k}; return soft("pt_" + c[1:] + "".join(map(str, k["shade"])) + str(k.get("gloss", "")), c, **k)
INKM = T.flat("limb_ink", INK); GLOW = T.flat("pt_glow", "#fff6cc", 2.2)
for _n in ast.parse(_src).body:
    if getattr(_n, "name", "") in ("key", "bump", "W3", "tree_of", "show", "par", "melt", "Rope", "Cat"): exec(ast.get_source_segment(_src, _n), globals())
def put(root, *items):
    """(object, outline) pairs under a root"""
    for o, ol in items: o.parent = root; _hull(o, ol, taper=0.0) if ol else None
def pbox(name, size, loc, mat, rot=(0, 0, 0)): o = T.box(name, size, loc, mat, rot=rot); uvplane(o); return o

# ================================================================ the room
YB = 2.35
f_ = T.box("floor", (8, 8, .1), (0, YB - 4, -.05), FLOOR); T.uv_box(f_, 1.6); f_.visible_shadow = False
w_ = T.box("bwall", (8, .15, 5), (0, YB + .075, 2.5), WALL); T.uv_box(w_, 1.0)
T.box("wsc", (8, .04, .78), (0, YB - .02, .39), tc("#2f9d93")); T.box("wsr", (8, .08, .07), (0, YB - .04, .81), WHT); T.box("wsk", (8, .06, .15), (0, YB - .03, .075), WHT)
for i in range(13): T.box(f"wsp{i}", (.035, .05, .62), (-2.4 + .4 * i, YB - .025, .47), tc("#3fb5a8"))
# window with the evening outside
WX, WZ, WW, WH = -.74, 1.80, .92, 1.20
q_ = T.box("win", (WW, .02, WH), (WX, YB - .012, WZ), SKYM); uvplane(q_)
for n, s, l in (("t", (WW + .16, .09, .08), (0, WH / 2 + .04)), ("b", (WW + .24, .20, .07), (0, -WH / 2 - .035)), ("l", (.08, .09, WH), (-WW / 2 - .04, 0)), ("r", (.08, .09, WH), (WW / 2 + .04, 0)), ("m", (.045, .06, WH), (0, 0)), ("h", (WW, .06, .045), (0, .12))): T.box("wf" + n, s, (WX + l[0], YB - .045, WZ + l[1]), WHT)
def curtain(name, x0, x1, z0, z1, y, mat):
    bm = bmesh.new(); n = 40; R = []
    for i in range(n + 1): u = i / n; R.append([bm.verts.new((lerp(x0, x1, u) + (.10 * (1 if x0 < WX else -1)) * (0 if z > z0 + .5 else 0), y + .030 * math.sin(u * math.tau * 4), z)) for z in (z0, (z0 + z1) / 2, z1)])
    for a, b in zip(R, R[1:]): [bm.faces.new((a[j], b[j], b[j + 1], a[j + 1])) for j in range(2)]
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline"); _hull(o, .008, taper=0.0)
curtain("cuL", WX - .74, WX - .44, 1.02, 2.56, YB - .15, sm("#e23f5c")); curtain("cuR", WX + .44, WX + .72, 1.02, 2.56, YB - .15, sm("#e23f5c")); put(_em("cur"), (rod("cu_r", V((WX - .82, YB - .15, 2.58)), V((WX + .82, YB - .15, 2.58)), .020, GOLD, c="noline"), .006))
def herb(name, x, z, col, k=1.0):
    e = _em(name); e.location = (x, YB - .13, z); e.scale = (k,) * 3; put(e, (lathe(name + "_p", [(0, .13), (.065, .13), (.075, .14), (.075, .11), (.055, 0), (0, 0)], sm(col), "noline", 24), .006))
    for i in range(9): a = i * 2.4; t = _em(f"{name}_e{i}"); t.parent = e; t.location = (0, 0, .12); t.rotation_euler = (.25 + .09 * i, 0, a); put(t, (T.ell(f"{name}_l{i}", (.030, .012, .075), (0, 0, .085), sm("#46a84c"), c="noline", seg=14, rings=8), .005))
herb("hb0", WX - .28, 1.20, "#ffc42e"); herb("hb1", WX + .02, 1.20, "#4f86e6"); herb("hb2", WX + .30, 1.20, "#ff7fa6")
# shelf with the cat, plates and pictures
SX, SZ = .78, 1.46
pbox("shf", (1.24, .30, .05), (SX, YB - .15, SZ - .025), WOOD)
for x in (-.45, .45): T.box(f"shb{x}", (.05, .20, .14), (SX + x, YB - .10, SZ - .12), tc("#7a4630"))
def picture(name, x, z, w, h, cols): pbox(name + "_f", (w + .09, .05, h + .09), (x, YB - .025, z), WOOD); o = T.box(name + "_p", (w, .02, h), (x, YB - .055, z), tx(name + "_t", (256, int(256 * h / w)), _art(cols))); uvplane(o)
picture("pcA", .50, 2.32, .44, .54, ("#fff0d0", "#ff6a55", "#2fa7a6", "#7d55c9")); picture("pcB", 1.12, 2.24, .40, .40, ("#7fd0e8", "#ffd23f", "#4fae58", "#2f7d56"))
for i, (x, c) in enumerate(((-.50, "#ffc42e"), (.50, "#7d55c9"))): v = lathe(f"vs{i}", [(0, .24), (.04, .24), (.035, .19), (.08, .10), (.07, .01), (0, 0)], sm(c, gloss=.4), "noline", 28, True); v.location = (SX + x, YB - .15, SZ); _hull(v, .007, taper=0.0)
for i in range(5): a = -.7 + .35 * i; p = V((SX + .50 + math.sin(a) * .15, YB - .16, SZ + .24 + math.cos(a) * .17)); s_ = _em(f"fl{i}"); put(s_, (rod(f"fl_s{i}", V((SX + .50, YB - .15, SZ + .22)), p, .006, sm("#46a84c"), c="noline"), .003), (T.ell(f"fl_f{i}", (.045, .025, .045), p, sm(("#ff5a6a", "#ffd23f", "#ff9ad0")[i % 3]), c="noline", seg=16, rings=10), .006), (T.ell(f"fl_c{i}", (.016, .016, .016), p - V((0, .022, 0)), sm("#fff0b8"), c="noline", seg=10, rings=6), 0))
# sideboard below, floor plant on the left, lamps
pbox("sbd", (1.5, .42, .74), (1.0, YB - .22, .40), WOOD); pbox("sbt", (1.58, .46, .05), (1.0, YB - .23, .79), WOOD)
for i in range(3): T.box(f"sbx{i}", (.42, .03, .50), (.52 + .48 * i, YB - .44, .42), tc(("#ffb347", "#e85a5a", "#ffb347")[i]))
for i, c in enumerate(("#e85a5a", "#fff0dc", "#4f86e6", "#ffc42e")): b_ = lathe(f"bw{i}", [(0, .012), (.07, .012), (.115, .075), (.125, .075), (.08, 0), (0, 0)], sm(c, gloss=.3), "noline", 28, True); b_.location = (.42, YB - .26, .815 + .032 * i); _hull(b_, .006, taper=0.0)
tl = _em("tl"); tl.location = (1.22, YB - .24, .815); put(tl, (lathe("tl_b", [(0, .20), (.02, .20), (.03, .16), (.09, .09), (.08, .02), (0, 0)], sm("#4f86e6", gloss=.4), "noline", 28, True), .007), (lathe("tl_s", [(.10, .46), (.19, .21), (.175, .21), (.09, .45)], sm("#ffd76a"), "noline", 36, True), .008), (T.ell("tl_g", (.08, .08, .09), (0, 0, .29), GLOW, c="noline", seg=18, rings=10), 0))
PL = _em("plant"); PL.location = (-1.42, 1.55, 0); put(PL, (lathe("pl_p", [(0, .42), (.20, .42), (.23, .45), (.23, .38), (.16, 0), (0, 0)], sm("#7d55c9"), "noline", 32), .009), (rod("pl_s", V((0, 0, .4)), V((.05, 0, 1.55)), .018, sm("#8a5230"), c="noline"), .004)); R_ = random.Random(2)
for i in range(16): z = .60 + i * .065; L = .36 - .010 * i; t = _em(f"pl_e{i}"); t.parent = PL; t.location = (.05 * z / 1.55, 0, z); t.rotation_euler = (0, R_.uniform(.75, 1.15), i * 2.4); put(t, (T.ell(f"pl_l{i}", (.095, .018, L / 2), (0, 0, L / 2), sm("#3f9d4c", gloss=.25), c="noline", seg=18, rings=12), .008))
def pendant(name, x, y, z, col, k=1.0):
    e = _em(name); e.location = (x, y, z); e.scale = (k,) * 3; n0 = set(bpy.data.objects)
    put(e, (lathe(name + "_s", [(.04, .24), (.12, .23), (.23, .13), (.28, -.02), (.26, -.02), (.21, .11), (.04, .20)], sm(col, gloss=.35), "noline", 40, True), .009), (T.ell(name + "_b", (.105, .105, .105), (0, 0, .0), GLOW, c="noline", seg=24, rings=14), 0), (rod(name + "_c", V((0, 0, .22)), V((0, 0, 2.6)), .008, INKM, c="noline"), 0))
    for o in set(bpy.data.objects) - n0: o.visible_shadow = False
    return e
LAMPS = [pendant("pdA", -.52, .95, 2.42, "#ffc42e", .95), pendant("pdB", .52, .95, 2.30, "#e8405a", .95)]
for j, (xa, xb, z0, sg) in enumerate(((-2.0, .12, 2.86, .20), (.12, 2.2, 2.86, .20))):      # fairy lights
    pt = lambda u: V((lerp(xa, xb, u), YB - .08, z0 - sg * 4 * u * (1 - u)))
    for i in range(16): rod(f"fy{j}{i}", pt(i / 16), pt((i + 1) / 16), .006, INKM, c="noline").visible_shadow = False
    for i in range(1, 11): b_ = T.ell(f"fb{j}{i}", (.030, .030, .042), pt(i / 11) - V((0, 0, .045)), T.flat(f"pt_fb{i % 4}", ("#ffe27a", "#ff8a8a", "#9be8ff", "#b6f28a")[i % 4], 1.0), c="noline", seg=14, rings=8); _hull(b_, .005, taper=0.0); b_.visible_shadow = False

# ================================================================ the dining table
TZ, TX, TY0, TY1 = .62, .80, -.70, .47
t_ = T.box("ttop", (2 * TX, TY1 - TY0, .05), (0, (TY0 + TY1) / 2, TZ - .025), CLOTH); T.uv_box(t_, .56)
def drape():
    """cloth hanging down the front and round both front corners, with folds that open downwards"""
    path = [V((-TX, lerp(TY1, TY0, i / 16), 0)) for i in range(16)] + [V((lerp(-TX, TX, i / 48), TY0, 0)) for i in range(49)] + [V((TX, lerp(TY0, TY1, (i + 1) / 16), 0)) for i in range(16)]; bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); G = []; s = 0; U = {}
    for i, p in enumerate(path):
        s += (p - path[i - 1]).length if i else 0; n = V((-1, 0, 0)) if i < 16 else V((1, 0, 0)) if i > 64 else V((0, -1, 0)); col = []
        for j in range(9): v = j / 8; q = p + n * (.006 + v * .045 + v * .030 * math.sin(s * 21)) - V((0, 0, .0 + v * (.52 + .012 * math.sin(s * 21 + 1)))) + V((0, 0, TZ)); w = bm.verts.new(q); U[w] = (s / .56, -v * .52 / .56); col.append(w)
        G.append(col)
    for a, b in zip(G, G[1:]):
        for j in range(8): f = bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    for f in bm.faces:
        for l in f.loops: l[uv].uv = U[l.vert]
    o = T.mesh_obj("drape", bm, CLOTH, "noline"); _hull(o, .008, taper=0.0); return o
drape()
def glass(name, x, y, col, straw, h=.24):
    e = _em(name); e.location = (x, y, TZ); d_ = V((.055, .02, h + .13)); put(e, (lathe(name + "_g", [(0, h), (.066, h), (.050, 0), (0, 0)], sm(col, gloss=.8), "noline", 32), .007), (lathe(name + "_r", [(.058, h), (.068, h), (.070, h + .025), (.060, h + .025)], sm("#e8f6ff", gloss=.6), "noline", 32), .005), (rod(name + "_s", V((-.01, 0, h - .02)), d_, .009, sm(straw), c="noline"), .004), (rod(name + "_s2", d_, d_ + V((.06, 0, .03)), .009, sm(straw), c="noline"), .004))
    for i in range(3): o = box(f"{name}_i{i}", .038, .038, .038, ((-.026, .024, .004)[i], (.01, .018, -.03)[i], h + .004), sm("#e4f6ff", gloss=.7), .006); o.rotation_euler = (.3, .4, i); put(e, (o, .003))
    return e
glass("gA", -.665, -.02, "#ff8a2b", "#ffffff"); glass("gB", .665, -.02, "#e8405a", "#ffe27a"); glass("gC", .68, -.36, "#59c25f", "#ffffff", .20)
for i, (x, y) in enumerate(((-.655, -.38),)):
    p_ = lathe(f"dp{i}", [(0, .012), (.08, .012), (.125, .030), (.135, .028), (.09, 0), (0, 0)], sm("#fff6e8", gloss=.4), "noline", 36, True); p_.location = (x, y, TZ); _hull(p_, .006, taper=0.0); n_ = box(f"np{i}", .12, .12, .018, (x, y, TZ + .024), sm("#e85a7a"), .004); n_.rotation_euler = (0, 0, .5); _hull(n_, .005, taper=0.0)
def chair(x, y, sh=.46, top=1.02):
    e = _em("chair"); e.location = (x, y, 0); m = sm("#b0653c"); put(e, (box("ch_s", .52, .46, .05, (0, 0, sh - .025), m, .015), .008), *((rod(f"ch_l{a}{b}", V((a * .21, b * .18, sh)), V((a * .23, b * .20, 0)), .022, m, c="noline"), .006) for a in (-1, 1) for b in (-1, 1)), *((rod(f"ch_b{a}", V((a * .22, .20, sh)), V((a * .24, .27, top)), .022, m, c="noline"), .006) for a in (-1, 1)), *((box(f"ch_h{i}", .46, .03, .09, (0, .23 + .017 * i, sh + .20 + .16 * i), m, .012), .006) for i in range(3))); return e
CHY, CHZ = 1.16, .46; CHR = chair(0, CHY, CHZ)
STO = _em("stools")
for i, (x, y, c) in enumerate(((-.50, -1.02, "#ffc42e"), (.46, -1.06, "#e8405a"))):
    put(STO, (lathe(f"so_t{i}", [(0, .40), (.17, .395), (.205, .37), (.205, .345), (.17, .33), (0, .33)], sm(c), "noline", 36, True), .009), *((rod(f"so_l{i}{a}", V((x + .12 * math.cos(a * 1.571 + .8), y + .12 * math.sin(a * 1.571 + .8), .34)), V((x + .18 * math.cos(a * 1.571 + .8), y + .18 * math.sin(a * 1.571 + .8), 0)), .019, sm("#b0653c"), c="noline"), .006) for a in range(4))); STO.children[-1]
    bpy.data.objects[f"so_t{i}"].location = (x, y, 0)

# ================================================================ box, pizza, table
K = .90; BY = -.10; PB = PizzaBox("pb"); PB.root.location = (0, BY, TZ); PB.root.scale = (K,) * 3; SOFT |= {PB.lid_o, PB.hl}
LIDS = [PB.lid_o, PB.hl, PB.flap, *PB.flap.children]; EY = [bpy.data.objects[f"pb_ey{x}"] for x in (-1, 1)]; EYH = [(e, x) for e, x in zip(EY, (-1, 1))]
PZ = pizza("pz", r=.53, pepperoni=11, basil=8, olives=8, seed=4); PZ.parent = PB.root; PZ.location = (0, 0, .020)
NK = pizza("nk", r=.53, pepperoni=0, basil=0, olives=0, seed=4); NK.parent = PB.root; NK.location = (0, 0, .020); _slot = lambda o, m: o.data.materials.__setitem__(0, m); _slot(bpy.data.objects["nk_ch"], sm("#f7dfa8")); bpy.data.objects["nk_ch"].scale.z = .72
R_ = random.Random(8)
for i in range(9):
    a = i * 2.4; r = .40 * math.sqrt((i + .4) / 9); o = T.ell(f"nk_s{i}", (R_.uniform(.05, .10), R_.uniform(.03, .06), .008), (r * math.cos(a), r * math.sin(a), .047), sm("#ef6a45"), c="noline", seg=18, rings=8); o.rotation_euler = (0, 0, R_.uniform(0, 3)); o.parent = NK
STUCK = _em("stuck"); STUCK.parent = PB.hinge; STUCK.location = (0, -.60, -.004)       # all the cheese, on the inside of the lid
def _blob():
    bm = bmesh.new(); N = 60; c = bm.verts.new((0, 0, -.045)); R = [[bm.verts.new((q * rr * math.cos(t), q * rr * math.sin(t), z)) for t, rr in [(math.tau * i / N, .43 + .035 * math.sin(5 * math.tau * i / N) + .025 * math.sin(9 * math.tau * i / N + 1)) for i in range(N)]] for q, z in ((.7, -.045), (.94, -.034), (1, -.012), (.97, 0))]
    for i in range(N):
        bm.faces.new((c, R[0][i], R[0][(i + 1) % N])); [bm.faces.new((a[i], a[(i + 1) % N], b[(i + 1) % N], b[i])) for a, b in zip(R, R[1:])]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("stk", bm, CHEESE, "noline"); put(STUCK, (o, .008))
    for i, (x, y) in enumerate(((-.20, -.18), (.08, -.24), (.26, -.04), (-.03, .02), (-.28, .08), (.16, .20), (-.10, .26))): put(STUCK, (_cyl(f"stp{i}", .072, .018, (x, y, -.050), PEPP), .005))
    for i, (x, y) in enumerate(((.20, -.24), (-.10, -.10), (.12, .06), (-.24, -.02))): o = T.ell(f"stb{i}", (.045, .026, .008), (x, y, -.050), BASIL, c="noline", seg=14, rings=8); o.rotation_euler = (0, 0, i * 1.1); put(STUCK, (o, .004))
_blob()
STR = [Rope(f"cst{i}", CHEESE, 18, 8, .006) for i in range(9)]
STP = [(-.30, -.20), (-.12, -.30), (.09, -.28), (.29, -.18), (-.20, .02), (.02, -.06), (.22, .06), (-.05, .20), (.33, -.02)]
ELID = []                           # drowsy, contented upper eyelids while it chews
for x in (-1, 1):
    o = lathe(f"eli{x}", [(.136 * math.cos(t), .136 * math.sin(t)) for t in [math.pi / 2 * i / 10 for i in range(11)]] , CARD, "noline", 28, True); o.parent = PB.mon; o.location = (x * .17, -PB.w + .15, .11); o.rotation_euler = (.42, 0, 0); _hull(o, .010, taper=0.0); ELID.append(o)
TONG = _em("tong"); TONG.parent = PB.root; TG = Rope("tng", sm("#ff7f95", gloss=.5), 14, 12, .010)
S_ = .32; TT = tiny_table("tt", ol=.022); TT.scale = (S_,) * 3
PZT = TZ + K * (.020 + .062)        # top of the cheese
for i in range(3): a = math.tau * (i / 3 + .25); put(_em(f"mnd{i}"), (T.ell(f"mn{i}", (.026, .026, .010), (.33 * S_ * math.cos(a), BY + .33 * S_ * math.sin(a), PZT + .002), CHEESE, c="noline", seg=18, rings=8), 0))
MND = [bpy.data.objects[f"mn{i}"] for i in range(3)]
FING = [T.mesh_obj(f"fg{i}", T.bm_cyl(1, 1, 12), INKM, "noline") for i in range(2)]      # two fingers that pinch the rim
STEAMM = T.flat("pt_steam", "#fffaf0", 1.0, alpha=.50)
class Steam:
    """flat wavy ribbon that rises and thins out"""
    N = 22
    def __init__(s, name, x, y, h, w, ph):
        bm = bmesh.new(); G = [[bm.verts.new((i, 0, j)) for i in (0, 1)] for j in range(s.N + 1)]; [bm.faces.new((a[0], a[1], b[1], b[0])) for a, b in zip(G, G[1:])]; s.o = T.mesh_obj(name, bm, STEAMM, "noline"); s.o.visible_shadow = False; s.p = (x, y, h, w, ph); SOFT.add(s.o)
    def set(s, f, on=1.0):
        x, y, h, w, ph = s.p; y += BY; u0 = ((f + ph) % 46) / 46; co = []; k = math.sin(math.pi * u0) ** .6 * on; s.o.hide_render = k < .05
        for j in range(s.N + 1): v = j / s.N; ww = w * k * math.sin(math.pi * v) ** .8 + .0004; cx = x + .040 * math.sin(v * 7 - f * .16 + ph) * (.3 + v); z = PZT + .03 + h * (u0 * .55 + v * .60); co += [(cx - ww, y, z), (cx + ww, y, z)]
        s.o.data.vertices.foreach_set("co", np.array(co, "f4").ravel()); s.o.data.update()
ST = [Steam(f"st{i}", *p) for i, p in enumerate(((-.30, .02, .34, .030, 0), (.31, -.06, .36, .032, 17), (-.20, .26, .36, .028, 31), (.22, .24, .34, .030, 40), (.36, .16, .30, .024, 9), (-.38, -.14, .28, .024, 25)))]
PF = puffs(9); DROPS = [drop(f"cr{i}", "#ffcf4a", 1.3) for i in range(8)]
CAT = Cat(); CP = V((SX - .02, YB - .17, SZ + .004))

# ================================================================ the family
class Small(Act):
    k = .84
    def loc(s, p): return tuple(V(super().loc(p)) / s.k)
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ (V(p) * getattr(a, "k", 1))
DD, MM, GL = dad(), mum(), girl(); GL.__class__ = Small
def reach(f, a, *want):
    for s, w in want:
        e = (a.ch.hand_world(s) - w).length
        if e > .03: print(f"REACH {f} {a.ch.name} {s} {e:.3f}", flush=True)
def pinch(p, d):
    """hand dot at p, fingers along d closing on the rim from above and below"""
    for i, o in enumerate(FING):
        o.hide_render = p is None
        if p is not None: T.stick(o, p, p + d * .080 + V((0, 0, .020 - .040 * i)), .012)

# ================================================================ shot 1: the table in the pizza
REST0 = V((0, BY, PZT - .004)); HOLD = V((.0, .03, .955))
def table1(f):
    """place and tilt of the tiny table"""
    j = math.exp(-max(0, f - S_POKE) / 5) * math.sin((f - S_POKE) * 1.15) * (f >= S_POKE); tilt = V((0, .13 * j, 0)); p = REST0.copy()
    pl = ss((f - S_PULL) / 5); up = ss((f - S_LIFT) / (S_TOP - S_LIFT)); p.z += .035 * pl + .010 * pl * (1 - up) * math.sin(f * 2.2); p = p.lerp(HOLD, up); w = math.exp(-max(0, f - S_TOP + 3) / 6) * math.sin((f - S_TOP + 3) * .9) * (f > S_TOP - 3); tilt += V((.30 * up, .05 * up + .06 * w, .30 * up)); return p, tilt
def shot1(f):
    show(False, CHR, STO); [setattr(o, "hide_render", True) for o in LIDS]; PB.lid(0); PB.monster(False); show(False, STUCK, NK); show(True, PZ); TG.hide(); [setattr(o, "scale", (0, 0, 0)) for o in PF + DROPS]; PB.root.rotation_euler = (0, 0, 0); PB.root.scale = (K,) * 3
    p, r = table1(f); TT.location = p; TT.rotation_euler = r; bpy.context.view_layer.update(); M_ = TT.matrix_world; up = ss((f - S_LIFT) / (S_TOP - S_LIFT)); on = f >= S_PULL
    for i, s in enumerate(STR):                                   # cheese strings from the feet to the pizza
        if not on or i > 4: s.hide(); continue
        s.hide(False); a = math.tau * (i / 3 + .25); top = M_ @ V((.33 * math.cos(a), .33 * math.sin(a), .03)) if i < 3 else M_ @ V(((i - 3.5) * .22, -.10, .02)); b = V((.33 * S_ * 1.35 * math.cos(a), BY + .33 * S_ * 1.35 * math.sin(a), PZT)) if i < 3 else V(((i - 3.5) * .14, BY - .07, PZT)); L = (top - b).length; s.o[1].hide_render = L < .13; sw = .018 * math.sin(f * .5 + i) * up; m = top.lerp(b, .5) + V((sw, -.02 * up, -.04 * up)); r0 = lerp(.024, .0085, min(1, L / .35)); s.set([top, top.lerp(m, .5), m, m.lerp(b, .5), b], lambda u, r0=r0: r0 * (1 + 1.6 * abs(2 * u - 1) ** 3))
    [st.set(f) for st in ST]; [setattr(o, "hide_render", False) for o in MND]
    ln = ss((f - S_LEAN) / 12); hi = ss((f - S_LIFT) / 9); br = lambda s: .012 * math.sin(f * .11 + s)
    look2 = ss((f - S_LOOK) / 4) * (1 - ss((f - S_BACK) / 4))
    # girl: chin nearly on the box, one finger pokes the table
    pk = ss((f - S_POKE + 11) / 10) * (1 - ss((f - S_POKE - 5) / 9)); jab = bump(f, S_POKE, 4); C.ARM_L = .20 + .10 * pk
    GL.at(.03 * hi, .74, 0, .20 * eo(max(0, (f - S_LIFT + 1) / 9), 2) + .05 * math.sin(math.pi * max(0, min(1, (f - S_LIFT + 1) / 9)))); rim = V((.03, BY + S_ * .50 + .015, PZT + S_ * .50)); hr = V((.17, .475, TZ + K * .17 + .03)); tgt = hr.lerp(rim + V((0, .10 - .10 * jab, .05 - .05 * jab)), pk)
    GL.pose(f, "pt_ooh" if f > S_LIFT + 2 else "pt_huh", armL=tgt, armR=V((-.17, .475, TZ + K * .17 + .03)), look=0, lean=.20 + .10 * ln - .16 * hi, head_nod=-.10 - .10 * hi, head_tilt=.10 * math.sin(f * .055) + br(1), nb=f > S_LIFT)
    # dad, left: looks, looks at mum, takes it
    g = ss((f - S_REACH) / (S_GRAB - S_REACH)); C.ARM_L = .20 + .22 * g; DD.at(-.46, .78, 14); gp = M_ @ V((-.50 - .085 / S_, .10, .50)); el = V((-.30, .48, TZ + .035)); hl = el.lerp(gp, g) + V((0, 0, .16 * math.sin(math.pi * g)))
    y = lerp(.12, .40, look2); DD.pose(f, "pt_ooh" if f > S_LIFT + 2 else "confused" if look2 > .4 else "pt_huh", armL=hl, armR=V((-.68, .48, TZ + .03)), look=1, lean=.40 + .14 * ln + .10 * g - .16 * hi, head_yaw=y, head_nod=-.22 - .06 * ln + .06 * hi, head_tilt=-.09 - .05 * ln + br(2), poles={"L": V((.1, .2, .5 * g - .2)), "R": V((-.4, .25, -.2))}, nb=f > S_LIFT)
    if g > .97: reach(f, DD, ("L", gp)); pinch(gp, (M_ @ V((-.44, .10, .50)) - gp).normalized())
    else: pinch(hl, V((.75, -.45, -.5)).normalized() if g > .3 else V((.2, -.9, -.2)).normalized()) if g > .3 else pinch(None, None)
    # mum, right: scratches her head
    C.ARM_L = .20; MM.at(.425, .80, -14); sc_ = .02 * math.sin(f * .9) * (1 - hi); MM.pose(f, "pt_ooh" if f > S_LIFT + 2 else "confused" if look2 > .4 else "pt_huh", armR=V((.32, .48, TZ + .035)), armL=(.27, -.02 + sc_, 1.20 + sc_), look=-1, lean=.36 + .16 * ln - .26 * hi, head_yaw=-lerp(.12, .40, look2), head_nod=-.22 - .06 * ln + .06 * hi, head_tilt=.10 + .06 * ln + br(3), nb=f > S_LIFT or f < 8)
    CAT.pose(CP, 0, 0, 1, look=(-.25, .28), pupil=(-.4, -.8), tail=catail(f), breath=.02 * math.sin(f * .1))
def catail(f, puff=0): w = .06 * math.sin(f * .16); return [V((.16, 0, .09)), V((.24, -.10, .05)), V((.25 + w * .3, -.17, -.06)), V((.23 + w, -.18, -.18))] if not puff else [V((.16, 0, .10)), V((.22, 0, .20)), V((.20 + w * .3, 0, .32)), V((.24 + w * .5, 0, .42))]

# ================================================================ shot 2: the box is alive
def lidang(f):
    if f < B_WIND: return key(f, ((CUT - 1, 100), (B_RISE + 5, 40), (B_EYES - 1, 26), (B_EYES + 2, 30), (B_WIND, 27)))
    if f < B_SLAM: return key(f, ((B_WIND, 27), (B_SLAM - 3, 40))) if f <= B_SLAM - 3 else 40 * (1 - ((f - B_SLAM + 3) / 3) ** 2)
    if f < B_CHEW: return (0, 5, 1)[f - B_SLAM]
    if f < B_OPEN - 1: return 5 + 9 * abs(math.sin((f - B_CHEW) * .70))
    return key(f, ((B_OPEN - 2, 5), (B_OPEN + 4, 32), (B_OPEN + 8, 26), (B_OPEN + 12, 29), (F1, 28)))
def shot2(f):
    show(True, CHR, STO); [setattr(o, "hide_render", False) for o in LIDS]; [setattr(o, "hide_render", True) for o in MND]; gone = f >= B_SLAM; show(not gone, PZ); show(gone, NK, STUCK)
    ch = (f - B_CHEW) * .70; chew = B_CHEW <= f < B_OPEN - 1; sq = 1 - .22 * bump(f, B_SLAM + 1, 3) + (.10 * math.sin(2 * ch) if chew else 0) + .10 * bump(f, B_WIND + 3, 3); hop = .05 * bump(f, B_SLAM + 3, 2.2)
    PB.root.scale = (K * (1 + (1 - sq) * .16), K * (1 + (1 - sq) * .10), K * sq); PB.root.location = (0, BY, TZ + hop); PB.root.rotation_euler = (0, .035 * math.sin(ch) if chew else 0, .05 * math.sin(ch) if chew else .02 * math.sin(f * .9) * (f < B_WIND))
    a = lidang(f); PB.lid(a, sag=.25 if B_SLAM <= f < B_OPEN else 0); PB.monster(True, look=_look(f)); show(B_SLAM - 1 <= f < B_OPEN + 1, *ELID)
    pop = max(.001, key(f, ((B_EYES - 3, .001), (B_EYES + 1, 1.22), (B_EYES + 4, 1.0)))); lidz = key(f, ((B_SLAM - 2, 1), (B_SLAM, .85), (B_OPEN - 2, .85), (B_OPEN + 2, 1.10), (B_OPEN + 5, 1)))
    for (e, x), (p, _) in zip(EYH, PB.pup): e.scale = (pop, pop, pop * lidz); q = V((x * .17, -PB.w + .15, .11)); d = V(p.location) - q; p.location = q + V((d.x * pop, d.y * pop, d.z * pop * lidz)); p.scale = (pop, pop, pop * lidz)
    tk = max(.001, ss((f - CUT - 1) / 5)); [setattr(t, "scale", (tk,) * 3) for t in PB.teeth]
    # tongue: comes out of the slit and goes all the way round the front
    tu = ss((f - B_LICK) / 2.5) * (1 - ss((f - B_LICKED + 2) / 2)); bpy.context.view_layer.update(); m = PB.root.matrix_world
    if tu > .03:
        x = lerp(-.36, .36, ss((f - B_LICK - 1) / (B_LICKED - B_LICK - 3))); lag = -.10 * math.cos(math.pi * (f - B_LICK) / (B_LICKED - B_LICK)); TG.hide(False); h = PB.h
        TG.set([m @ V(p) for p in ((x * .4, -.40, h - .03), (x * .8, -.55, h + .045), (x, -.60 - .08 * tu, h + .035), (x + lag * .3, -.60 - .11 * tu, h - .06 * tu), (x + lag, -.60 - .09 * tu, h - .16 * tu))], lambda u: .062 * (1 - .15 * u) * math.sqrt(max(.03, 1 - max(0, (u - .78) / .22) ** 2)))
    else: TG.hide()
    # cheese strings from the lid to the crust
    st = f >= B_OPEN; hm = PB.hinge.matrix_world; k = ss((f - B_OPEN) / 6)
    for i, s in enumerate(STR):
        if not st: s.hide(); continue
        s.hide(False); x, y = STP[i]; top = hm @ V((x, y - .60, -.045)); b = m @ V((x * 1.05, y * .95, .058)); L = (top - b).length; w = .020 * math.sin(f * .42 + i * 1.7) * k; q = [top.lerp(b, u) + V((w * math.sin(math.pi * u), .0, -.42 * L * u * (1 - u) * (.5 + .5 * (i % 3) / 2))) for u in (0, .15, .35, .5, .65, .85, 1)]; r0 = lerp(.030, .012, min(1, L / .6)); s.set(q, lambda u, r0=r0: r0 * (1 + 1.5 * abs(2 * u - 1) ** 3))
    [s_.set(f, 1 if f < B_WIND else 0) for s_ in ST]
    u = (f - B_SLAM) / 14; pose_puffs(PF, (0, -.45, TZ + .02), .56, u if f >= B_SLAM else 0, .0)
    for i, o in enumerate(PF): o.location.z = TZ + .05 + .06 * (i % 3); o.location.x += (.30 if math.cos(i * 2.399) > 0 else -.30) * (.8 + .5 * eo(max(0, min(1, u)), 3)); o.location.y = min(o.location.y, -.62)
    for i, o in enumerate(DROPS):                                 # crumbs of cheese fly while it chews
        t = f - (B_SLAM + 1 + (i % 4) * 3); ok = 0 < t < 11 and f < B_OPEN + 4; o.scale = ((1.25,) * 3 if ok else (0, 0, 0)); sx = (-1) ** i; o.location = V((sx * (.18 + .045 * i) + sx * .030 * t, BY - .56 - .022 * t, TZ + .17 + .060 * t - .0062 * t * t))
    pinch(None, None)
    # --- the family
    back = ss((f - CUT - 1) / 6); jp = bump(f, B_SLAM + 2, 4); sc = ss((f - B_SCREAM + 3) / 4); tr = math.sin(f * 2.1) * sc; late = f >= B_OPEN + 2
    e = "pt_scream" if late else "pt_fear" if f >= B_SLAM + 4 else "shock" if f >= B_EYES - 1 else "pt_huh"
    # dad: hugs the little table, then holds it up high with both hands
    C.ARM_L = .20 + .16 * sc; DD.at(-.715, .80 + .10 * back, 16 * (1 - sc), .05 * sc + .09 * abs(math.sin((f - B_SCREAM) * .42 + 1)) * sc); c0 = W3(DD, (.02, -.25, .69)); c1 = W3(DD, (0, -.06, 1.44)) + V((.008 * tr, 0, 0)); TT.location = c0.lerp(c1, sc) + V((0, -.10 * math.sin(math.pi * sc), .02 * jp)); TT.rotation_euler = (lerp(.10, .42, sc), .04 * tr, .3)
    bpy.context.view_layer.update(); tm = TT.location + V((0, 0, .50 * S_)); hd = lambda s: tm + Matrix.Rotation(DD.yaw, 3, "Z") @ V((s * (.50 * S_ + .022), 0, 0))
    DD.pose(f, e, armL=hd(1), armR=hd(-1), look=0 if late else 1, lean=-.10 * back - .05 * jp + .08 * sc, head_yaw=.18 * (1 - sc), head_nod=.06 - .05 * sc, head_tilt=-.05 * back + .05 * tr, bob=.05 * jp, nb=True, poles={"L": V((.5, .1, -.2)), "R": V((-.5, .1, -.2))}); reach(f, DD, ("L", hd(1)), ("R", hd(-1)))
    # mum: hands to her cheeks, then in the air
    C.ARM_L = .20 + .06 * sc; MM.at(.715, .80 + .10 * back, -16 * (1 - sc), .05 * sc + .09 * abs(math.sin((f - B_SCREAM) * .42 + 2)) * sc); up = lambda s: V((s * .22, -.20, .86)).lerp(V((s * (.36 + .02 * tr * s), -.05, 1.36 + .05 * math.sin(f * 1.5 + s))), sc)
    MM.pose(f, e, armL=tuple(up(1)), armR=tuple(up(-1)), look=0 if late else -1, lean=-.12 * back - .05 * jp + .08 * sc, head_yaw=-.18 * (1 - sc), head_nod=.06 - .05 * sc, head_tilt=.05 * back - .05 * tr, bob=.05 * jp, nb=True)
    # girl: up on her chair
    hopz = .14 * bump(f, B_SLAM + 3, 4) + .13 * abs(math.sin((f - B_SCREAM) * .42)) * sc; C.ARM_L = .20 + .04 * sc; GL.at(0, CHY - .04, 0, CHZ + hopz); gu = lambda s: V((s * .24, -.16, .95)).lerp(V((s * .34, -.05, 1.42 + .06 * math.sin(f * 1.5 + 2 * s))), sc)
    GL.pose(f, e, armL=W3(GL, gu(1)), armR=W3(GL, gu(-1)), look=0, lean=-.04 * back + .04 * sc, head_nod=.10 - .10 * sc, head_tilt=.05 * tr, nb=True)
    al = ss((f - B_SLAM) / 3); CAT.pose(CP, 0, .080 * al + .02 * jp, 1, look=(-.25, .20 * (1 - al)), pupil=(-.5, -.7), stretch=al, tail=catail(f, al > .5), tr=.024 + .022 * al); [setattr(l, "rotation_euler", (0, 0, 0)) for _, _, l in CAT.lg]
def _look(f):
    ks = ((B_EYES + 2, V((0, .15, 0))), (B_WIND + 1, V((0, -.80, 0))), (B_OPEN, V((0, -.4, 0))), (B_OPEN + 3, V((0, .15, 0))), (B_OPEN + 7, V((-.80, .15, 0))), (B_OPEN + 11, V((-.80, .15, 0))), (B_OPEN + 14, V((.80, .15, 0))), (F1, V((.80, .15, 0)))); v = key(f, ks); return v.x, v.y

KICKS += [(B_SLAM, .8)]
def anim(f):
    fa = lambda: V(TT.location) + V((0, -.05, .1)); fb = lambda: V((0, .1, 1.0))
    if f < CUT: shot1(f)
    else: shot2(f)
    cams(f, [(F0, 0, S_REACH + 6, (.04, -1.70, 1.83), (.01, .08, 1.04), 60, (-.03, -1.65, 1.79), (-.01, .08, 1.04), 60, .6, 4.0, fa, .1),
             (S_REACH, 28, CUT - 1, (-.03, -1.71, 1.78), (-.01, .14, 1.10), 60, (-.03, -1.66, 1.74), (-.01, .14, 1.10), 60, .2, 4.0, fa, .1),
             (CUT, 0, F1, (.10, -2.74, 1.84), (.0, .30, 1.22), 55, (-.04, -2.60, 1.80), (.0, .30, 1.24), 55, -.5, 4.0, fb, .1)])
if __name__ == "__main__": run(anim, soft=SOFT)
