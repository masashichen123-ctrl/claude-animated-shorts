# "Why is there a tiny table in your pizza?" - Buenos Aires, 1974: a soggy box has sunk onto the pizza, a man looks at his own round table and has an idea; the little table holds up the roof (and a pizza baker, and a cat). He never got rich.
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl
import ast
import char3d as C
from char3d import FACES
from PIL import Image, ImageDraw, ImageFont

# ================================================================ timing (TIMING.md)
F0, F1 = 297, 484                   # on screen 301-480
A_POKE = (315, 324)                 # pokes the soggy lid ("1974")
A_TAB1 = 341                        # looks at his own round table ("in Argentina")
A_BOX2 = 351                        # back to the box ("had")
A_TAB2 = 357                        # and to the table again
A_BULB = 362                        # the lamp goes on: "idea"
B0 = 373                            # cut: the little table, big ("A little")
B_SHOW = 383                        # held out towards the camera ("little plastic")
B_SET = 397                         # stands in the pizza ("table")
B_LID0, B_SHUT = 402, 410           # closes the lid
C0 = 413                            # cut: the baker comes down from above
C_LAND = 418                        # sits on the lid: "hold up"
C_CAT = 430                         # the cat lands on his cap: "roof"
D0 = 444                            # cut: "He never got rich"
D_PULL = 452                        # pockets inside out ("never")
D_MOTH = 456                        # one moth
D_COIN = 464                        # one coin ("rich")
D_SHRUG = 468
D_DARK = 471                        # and the lamp goes out
DEG = math.radians

# ================================================================ faces, textures, colours
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
def _eyes(d, b, lk, py, r=.195, brow=(0, 0), by=-.41):
    for s in (-1, 1):
        x, y = s * .26 + .10 * lk + .02, -.05
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x, y, r, r * 1.05, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x + .075 * lk, y + py, .085, .095); F.ell(d, x + .075 * lk - .028, y + py - .032, .028, .030, fill=F.WHITE)
        F.brow(d, x, by, s, *brow, .03)
def _awe(im, d, b, lk): _eyes(d, b, lk, -.03); F.open_mouth(im, .13 * lk + .03, .30, .13, .12)
def _sad(im, d, b, lk): _eyes(d, b, lk, .07, .175, (-.10, .09), -.34); F.stroke(d, F.arc(.12 * lk + .02, .47, .13, .10, 205, 335), F.MW, taper=.4)
def _down(im, d, b, lk): _eyes(d, b, lk, .08, .185, (-.02, -.02), -.38); F.stroke(d, [(.12 * lk - .07, .36), (.12 * lk + .02, .345), (.12 * lk + .10, .365)], F.MW, taper=.5)
for n_, g_ in (("ar_awe", _awe), ("ar_sad", _sad), ("ar_down", _down)): _face(n_, g_)
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
FONT = os.path.join(HERE, "..", "barberpole", "assets", "Nunito-Black.ttf")
def _floor(im, d, k):
    S = im.size[0]; n = 4
    for i in range(n):
        for j in range(n): d.rectangle((i * S / n, j * S / n, (i + 1) * S / n, (j + 1) * S / n), fill="#f6dfb8" if (i + j) % 2 else "#cf6a4a", outline="#8a4a44", width=2 * k)
def _paper(im, d, k):
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#f2b648"); n = 3                          # big 1970s rings
    for i in range(n):
        for j in range(n):
            x, y = (i + .5) * S / n, (j + .5) * S / n
            for r, c in ((.155, "#e8843a"), (.112, "#f8d27c"), (.066, "#c9552f")): r *= S; d.ellipse((x - r, y - r, x + r, y + r), fill=c)
def _gingham(im, d, k):
    S = im.size[0]; n = 8; q = S / n; d.rectangle((0, 0, S, S), fill="#fff6e8")
    for i in range(n):
        for j in range(n):
            a = (i % 2) + (j % 2)
            if a: d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill="#e2463c" if a == 2 else "#f2978c")
def _cal(im, d, k):
    W_, H = im.size; d.rectangle((0, 0, W_, H), fill="#fff6e2"); d.rectangle((0, 0, W_, H * .50), fill="#2f7fc4"); f = ImageFont.truetype(FONT, int(W_ * .37)); d.text((W_ / 2, H * .245), "1974", font=f, fill="#fff6e2", anchor="mm")
    for j in range(4):
        for i in range(7): x, y, s = W_ * (.10 + .134 * i), H * (.58 + .115 * j), W_ * .038; d.rectangle((x - s, y - s, x + s, y + s), fill="#ffc83a" if (i, j) == (3, 2) else "#c9d8dc" if i else "#f2a08e")
def _glow(im, d, k):
    W_, H = im.size
    for y in range(H): t = y / H; a, b = ((90, 24, 30), (232, 84, 30)) if t < .6 else ((232, 84, 30), (255, 196, 70)); u = t / .6 if t < .6 else (t - .6) / .4; d.line((0, y, W_, y), fill=tuple(int(lerp(p, q, u)) for p, q in zip(a, b)))
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
FLOORM = tx("ar_floor", (1024, 1024), _floor); PAPER = tx("ar_paper", (768, 768), _paper); GING = tx("ar_ging", (512, 512), _gingham); CALM = tx("ar_cal", (640, 768), _cal); GLOW = emit_tex("ar_glow", tex("ar_glow", (256, 256), _glow), 1.05)
BRICKM = T.toon("ar_brick", "#ffffff", tex=P.brick("ar_brick", "#d9673f", "#f0c79a", 12, 5, 1024, 5)); WAINM = T.toon("ar_wain", "#ffffff", tex=P.planks("ar_wain", "#2f8f86", "#17504e", 6, size=512, nails=False))
def sf(n, c, **k): return soft("ar_" + n, c, shade=(.62, .54, .74), lo=0., hi=1.2, **k)
sRED, sTEA, sCRE, sBRS, sWOD, sWD2, sDRK, sGRY, sORG, sGRN, sYEL, sPNK, sBLU, sWHT, sSKY, sLIL, sLI2, sGLS = (sf(n, c, gloss=g) for n, c, g in (("red", "#e2463c", .3), ("tea", "#25a5a0", .4), ("cre", "#fff0d2", .2), ("brs", "#f2b53a", .7), ("wod", "#c9803f", .0), ("wd2", "#8f5230", .0), ("drk", "#3a3050", .2), ("gry", "#b9bfd2", .6), ("org", "#ff8a33", .5), ("grn", "#4aa65a", .3), ("yel", "#ffd040", .3), ("pnk", "#ff7fa6", .3), ("blu", "#3f86e6", .3), ("wht", "#fffaf2", .5), ("sky", "#79c3f0", .1), ("lil", "#a77be8", .0), ("li2", "#8a5cd6", .0), ("gls", "#6fd0e0", .9)))
CINK = T.flat("limb_ink", INK); BON, BOFF = T.flat("ar_bon", "#fff3a0", 1.1), T.flat("ar_boff", "#8d86a0", 1.0); RAYM = T.flat("ar_ray", "#ffe14a", 1.1)
X90 = (math.pi / 2, 0, 0); Y90 = (0, math.pi / 2, 0)

# ================================================================ small tools (from ../bubblewrap/scene_garage.py)
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, ks):
    if f <= ks[0][0]: return ks[0][1].copy() if isinstance(ks[0][1], V) else ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: u = ss((f - a) / (b - a)); return p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u)
    return ks[-1][1].copy() if isinstance(ks[-1][1], V) else ks[-1][1]
def kids(o, out):
    for c in o.children:
        if c.type == "MESH": out.append(c)
        kids(c, out)
    return out
def fuse(root):
    """melt all still parts under a root into one mesh (plus one for the outlines, which cast no shadow)"""
    bpy.context.view_layer.update(); inv = root.matrix_world.inverted(); L = kids(root, [])
    for tag in ("s", "o"):
        g = [o for o in L if (o.name.find("_ol") >= 0) == (tag == "o") and o.users_collection[0].name == "noline"]
        if not g: continue
        bm = bmesh.new(); mats = []; uv = bm.loops.layers.uv.new("UVMap")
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
def add(root, o, ol=.007): o.parent = root; _hull(o, ol, taper=0.0) if ol else None; return o
def at(o, loc=None, rot=None):
    if loc: o.location = loc
    if rot: o.rotation_euler = rot
    return o
def follow(a, p, ky=.95, kn=.75):
    d = Matrix.Rotation(-a.yaw, 3, "Z") @ (V(p) - W3(a, (0, 0, 1.155))); y = max(-.78, min(.78, math.atan2(d.x, max(.25, -d.y)) * ky)); n = max(-.42, min(.40, -math.atan2(d.z, math.hypot(d.x, d.y)) * kn)); return y, n
def lk_(y): return -1 if y < -.22 else 1 if y > .22 else 0
def everything(o, out): out.append(o); [everything(c, out) for c in o.children]; return out
_ALL = {}
def park(roots, off):
    for q in roots:
        for o in _ALL.setdefault(q.name, everything(q, [])): o.hide_render = off
def pbox(root, name, size, loc, mat, rot=(0, 0, 0), ol=.006): o = T.box(name, size, loc, mat, c="noline", rot=rot); uvplane(o); return add(root, o, ol)
# the cat of the tennis Short
SOFT = set(); INKM = CINK; _src = open(os.path.join(HERE, "..", "tennis", "scene_sofa.py")).read()
for _n in ast.parse(_src).body:
    if isinstance(_n, ast.FunctionDef) and _n.name in ("sm", "par", "melt", "tree_of", "show") or isinstance(_n, ast.ClassDef) and _n.name in ("Rope", "Cat"): exec(ast.get_source_segment(_src, _n), globals())

# ================================================================ the pizzeria
YB = 2.55; WX0, WX1, WZ0, WZ1 = -1.62, -.22, 1.02, 2.42          # back wall and its window
f_ = T.box("floor", (8, 9, .1), (0, YB - 4.5, -.05), FLOORM); T.uv_box(f_, 1.5); f_.visible_shadow = False
for n, x0, x1, z0, z1 in (("l", -3.2, WX0, .92, 4.2), ("r", WX1, 3.2, .92, 4.2), ("t", WX0, WX1, WZ1, 4.2), ("b", WX0, WX1, .92, WZ0)):
    w_ = T.box("wall_" + n, (x1 - x0, .14, z1 - z0), ((x0 + x1) / 2, YB + .07, (z0 + z1) / 2), PAPER); T.uv_box(w_, .95); w_.visible_shadow = False
w_ = T.box("wains", (6.4, .16, .92), (0, YB + .06, .46), WAINM); T.uv_box(w_, .8); w_.visible_shadow = False
BG = _em("bg"); add(BG, box("wrail", 6.4, .08, .07, (0, YB - .04, .93), sCRE, .012)); add(BG, box("wskirt", 6.4, .05, .14, (0, YB - .03, .07), sCRE, .01))
cx, cz, ww, wh = (WX0 + WX1) / 2, (WZ0 + WZ1) / 2, WX1 - WX0, WZ1 - WZ0
for n, sx, sz, x, z in (("t", ww + .16, .10, 0, wh / 2), ("b", ww + .26, .10, 0, -wh / 2), ("l", .10, wh, -ww / 2, 0), ("r", .10, wh, ww / 2, 0), ("m", .06, wh, 0, 0), ("h", ww, .05, 0, .28)): add(BG, box("wn_" + n, sx, .14 if n != "b" else .24, sz, (cx + x, YB - .02, cz + z), sWOD, .012))
for i, (x, m) in enumerate(((-1.40, sRED), (-1.12, sYEL), (-.52, sPNK))):          # flower pots on the sill
    add(BG, at(lathe(f"fp{i}", [(0, .14), (.075, .14), (.085, .14), (.085, .11), (.055, 0), (0, 0)], sORG, "noline", 20), (x, YB - .10, WZ0 + .05)), .006)
    for j in range(5): a = j * 2.4; add(BG, T.ell(f"fl{i}{j}", (.045,) * 3, (x + .05 * math.cos(a), YB - .10 + .04 * math.sin(a), WZ0 + .23 + .03 * (j % 3)), m if j % 2 else sGRN, c="noline", seg=12, rings=8), .005)
# --- the street outside: painted house fronts and a jacaranda
OUT = _em("street"); add(OUT, box("st_g", 9, 2.6, .1, (-1.5, YB + 2.0, .35), sGRY), 0)
for i, (x, w, h, m, m2) in enumerate(((-3.35, .95, 3.0, sTEA, sYEL), (-2.38, .98, 3.55, sYEL, sBLU), (-1.40, .98, 3.05, sRED, sGRN), (-.40, 1.0, 3.7, sBLU, sORG), (.65, 1.0, 3.2, sGRN, sRED))):
    y = YB + 2.6; add(OUT, box(f"hs{i}", w, .6, h, (x, y, h / 2 + .4), m), .012); add(OUT, box(f"hr{i}", w + .06, .7, .10, (x, y - .02, h + .42), m2), .008)
    for s in (-1, 1):
        for z in (1.75, 2.65): add(OUT, box(f"hw{i}{s}{z}", .22, .06, .42, (x + s * .23, y - .31, z), sCRE), .008); add(OUT, box(f"hg{i}{s}{z}", .15, .03, .34, (x + s * .23, y - .345, z), sDRK), 0); [add(OUT, box(f"hh{i}{s}{z}{q}", .07, .03, .42, (x + s * .23 + q * .145, y - .33, z), m2), .005) for q in (-1, 1)]
    add(OUT, box(f"hb{i}", w * .8, .20, .05, (x, y - .40, 2.36), sWD2), .006); [add(OUT, rod(f"hy{i}{j}", V((x + (j - 3) * w * .13, y - .48, 2.36)), V((x + (j - 3) * w * .13, y - .48, 2.60)), .010, sWHT, c="noline"), 0) for j in range(7)]
add(OUT, rod("jc_t", V((-1.62, YB + 1.05, .4)), V((-1.50, YB + 1.05, 1.95)), .075, sWD2, c="noline")); add(OUT, rod("jc_u", V((-1.52, YB + 1.05, 1.6)), V((-1.12, YB + 1.05, 2.25)), .045, sWD2, c="noline"))
for i, (x, z, r) in enumerate(((-1.95, 2.35, .36), (-1.50, 2.55, .42), (-1.05, 2.42, .32), (-1.72, 2.05, .24), (-1.22, 2.80, .34), (-.78, 2.62, .24))): add(OUT, blob(f"jc{i}", (r, r * .8, r * .8), (x, YB + 1.05 - .05 * (i % 2), z), sLIL if i % 2 else sLI2, "noline", 40 + i, seg=18, rings=12), .012)
fuse(OUT); [setattr(o, "visible_shadow", False) for o in OUT.children]
# --- the wood oven, back right, with the year on a calendar above it
OX, OYF, OZ, OR = .84, 1.98, .86, .33
o = T.box("ov_b", (1.34, .60, 1.52), (OX, OYF + .30, .76), BRICKM); T.uv_box(o, 1.0)
OV = _em("oven"); OV.location = (OX, OYF, 0)
add(OV, box("ov_l", 1.44, .30, .08, (0, -.10, OZ - .04), sCRE, .012), .008); add(OV, box("ov_c", 1.44, .72, .09, (0, .28, 1.55), sCRE, .012), .008)
bm = bmesh.new(); q0 = [(-.60, -.02), (.60, -.02), (.60, .56), (-.60, .56)]; q1 = [(-.36, .20), (.36, .20), (.36, .56), (-.36, .56)]; A_ = [bm.verts.new((x, y, 1.60)) for x, y in q0]; B_ = [bm.verts.new((x, y, 1.86)) for x, y in q1]; bm.faces.new(A_[::-1]); bm.faces.new(B_); [bm.faces.new((A_[i], A_[(i + 1) % 4], B_[(i + 1) % 4], B_[i])) for i in range(4)]
add(OV, T.mesh_obj("ov_h", bm, sTEA, "noline", smooth=False), .009); o = T.box("ov_ch", (.70, .34, 2.4), (OX, OYF + .38, 3.05), BRICKM); T.uv_box(o, 1.0)
bm = bmesh.new(); uv = bm.loops.layers.uv.new(); pr = [(-OR, 0), (OR, 0)] + [(OR * math.cos(math.pi * i / 20), .16 + OR * math.sin(math.pi * i / 20)) for i in range(21)]; fc = bm.faces.new([bm.verts.new((x, -.012, z)) for x, z in pr])
for l in fc.loops: l[uv].uv = (l.vert.co.x + .5, 1 - (l.vert.co.z / .5))
o = T.mesh_obj("ov_g", bm, GLOW, "noline", smooth=False); o.parent = OV; o.location = (0, 0, OZ)
for l in o.data.uv_layers[0].data: l.uv = (l.uv[0], 1 - l.uv[1])
def wedge(nm, q, m):
    bm = bmesh.new(); f_ = [bm.verts.new((x, -.10, z)) for x, z in q]; g = [bm.verts.new((x, .05, z)) for x, z in q]; bm.faces.new(f_); bm.faces.new(g[::-1]); [bm.faces.new((f_[i], g[i], g[(i + 1) % 4], f_[(i + 1) % 4])) for i in range(4)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); add(OV, at(T.mesh_obj(nm, bm, m, "noline", smooth=False), (0, 0, OZ)), .006)
for s in (-1, 1): wedge(f"ov_j{s}", [(s * OR, 0), (s * (OR + .12), 0), (s * (OR + .12), .155), (s * OR, .155)], sYEL)
for i in range(9): a, b = math.pi * i / 9 + .012, math.pi * (i + 1) / 9 - .012; wedge(f"ov_w{i}", [(r * math.cos(t), .16 + r * math.sin(t)) for r, t in ((OR, a), (OR + .12, a), (OR + .12, b), (OR, b))], sORG if i % 2 else sYEL)
for i, (x, a) in enumerate(((-.12, .25), (.10, -.2), (0, .05))): add(OV, at(_cyl(f"ov_o{i}", .040, .36, (0, 0, 0), sWD2), (x * .6, -.05, OZ + .045 + .05 * (i == 2)), (0, math.pi / 2 + a, 0)), .005)
for i, (x, z) in enumerate(((-.30, .10), (-.10, .10), (.10, .10), (.30, .10), (-.20, .25), (0, .25), (.20, .25), (-.10, .40), (.10, .40))): add(OV, _cyl(f"ov_f{i}", .092, .06, (x, -.02, z), sWD2, X90), .006); add(OV, _cyl(f"ov_e{i}", .070, .066, (x, -.022, z), sYEL, X90), 0)
fuse(OV)
FLAME = []
for i, (x, s) in enumerate(((-.20, .85), (-.09, 1.25), (.04, 1.0), (.14, 1.35), (.23, .8))):
    r = _em(f"flm{i}"); r.location = (OX + x, OYF - .055 - .004 * (i % 2), OZ + .03); pr = [(0, 0), (.055, .015), (.085, .07), (.070, .14), (.035, .22), (0, .30)]
    for j, (k, c) in enumerate(((1, "#ff6a1e"), (.70, "#ffb52a"), (.42, "#fff0a0"))): o = lathe(f"flm{i}_{j}", [(a * k, b * k) for a, b in pr], T.flat("ar_fl" + c[1:], c, 1.15), "noline", 14, True); o.scale.y = .3; o.parent = r; o.location = (0, -.02 * j, .004 * j)
    FLAME.append((r, s, i))
CAL = _em("cal"); CAL.location = (OX - .10, OYF + .17, 2.20); pbox(CAL, "cal_p", (.62, .03, .72), (0, 0, 0), CALM, ol=.010); add(CAL, rod("cal_r", V((-.33, -.02, .36)), V((.33, -.02, .36)), .024, sBRS, c="noline")); fuse(CAL)
# --- light blue and white pennants under the ceiling
BN = _em("bunt"); N_ = 17; bz = lambda x: 2.92 - .16 * abs(math.sin((x + 2.0) * math.pi / 2))
for i in range(40): x = -2 + .1 * i; add(BN, rod(f"bn_r{i}", V((x, 1.75, bz(x))), V((x + .1, 1.75, bz(x + .1))), .006, CINK, c="noline"), 0)
for i in range(N_):
    x = -1.92 + 3.84 * i / (N_ - 1); bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((x - .09, 1.75, bz(x - .09)), (x + .09, 1.75, bz(x + .09)), (x, 1.74, bz(x) - .22))]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.008); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); add(BN, T.mesh_obj(f"bn{i}", bm, (sSKY, sWHT)[i % 2], "noline", smooth=False), .006)
fuse(BN)
# --- lamps: big orange 1970s domes; the one over the hero is his idea
class Lamp7:
    def __init__(s, n, m, k=1.0):
        s.r = _em(n); s.b = _em(n + "b"); s.b.parent = s.r; add(s.b, lathe(n + "_s", [(0, .30), (.05, .30), (.07, .24), (.17, .19), (.245, .08), (.255, 0), (.235, 0), (.22, .08), (.15, .16), (0, .20)], m, "noline", 36, True), .009); add(s.b, torus(n + "_t", .250, .014, (0, 0, .012), (0, 0, 0), sWHT, c="noline", seg=40, rs=8), .004); add(s.b, rod(n + "_c", V((0, 0, .28)), V((0, 0, 3)), .011, CINK, c="noline"), 0); fuse(s.b)
        s.g = T.ell(n + "_g", (.088, .088, .10), (0, 0, -.01), BON, c="noline", seg=24, rings=14); add(s.r, s.g, .006); s.ray = []; s.r.scale = (k,) * 3
        for i in range(7): a = DEG(-108 + 36 * i); e = _em(f"{n}_y{i}"); e.parent = s.r; e.location = (0, -.05, -.02); e.rotation_euler = (0, -a, 0); q = rod(f"{n}_yr{i}", V((0, 0, -.19)), V((0, 0, -.30)), .017, RAYM, c="noline"); add(e, q, .006); s.ray.append((e, q))
    def on(s, k, f=0):
        s.g.data.materials[0] = BON if k else BOFF
        for i, (e, q) in enumerate(s.ray): z = (k > .02) * k * (1 + .14 * math.sin(f * .7 + i * 2)); [setattr(o, "hide_render", z < .03) for o in (q, *q.children)]; e.scale = (max(z, .01),) * 3
LAMP = Lamp7("lmp", sORG); LAMB = [Lamp7("lmb0", sTEA, .9), Lamp7("lmb1", sRED, .9)]; LAMB[0].r.location = (-.92, 1.45, 2.12); LAMB[1].r.location = (1.75, 1.2, 2.3)
# --- tables
def bistro(n, x, y, r, h):
    """checkered cloth on a round table"""
    e = _em(n); e.location = (x, y, 0); bm = bmesh.new(); uv = bm.loops.layers.uv.new(); S = 60; R_ = []
    for q, z, w in ((0, h, 0), (.6, h, 0), (1.0, h, 0), (1.03, h - .02, .0), (1.06, h - .16, .05), (1.10, h - .26, .08)): R_.append([bm.verts.new((r * q * (1 + w * math.sin(9 * math.tau * i / S)) * math.cos(math.tau * i / S), r * q * (1 + w * math.sin(9 * math.tau * i / S)) * math.sin(math.tau * i / S), z)) for i in range(S)])
    for a, b in zip(R_, R_[1:]): [bm.faces.new((a[i], b[i], b[(i + 1) % S], a[(i + 1) % S])) for i in range(S)]
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    for fc in bm.faces:
        for l in fc.loops: c = l.vert.co; q = (h - c.z) * 1.0; d = max(1e-4, math.hypot(c.x, c.y)); l[uv].uv = ((c.x / d * (min(d, r) + q)) / .62, (c.y / d * (min(d, r) + q)) / .62)
    add(e, T.mesh_obj(n + "_c", bm, GING, "noline"), .008); q = _em(n + "_l"); q.parent = e; add(q, lathe(n + "_p", [(0, h - .03), (.045, h - .03), (.04, .10), (.20, .03), (.21, 0), (0, 0)], sWD2, "noline", 24, True)); return e
def siphon(root, n, x, y, z, k=1.0):
    e = _em(n); e.parent = root; e.location = (x, y, z); e.scale = (k,) * 3; add(e, lathe(n + "_a", [(0, .27), (.025, .27), (.03, .23), (.07, .18), (.075, .03), (.06, 0), (0, 0)], sGLS, "noline", 28, True)); add(e, _cyl(n + "_b", .032, .07, (0, 0, .30), sGRY)); add(e, rod(n + "_c", V((0, 0, .31)), V((-.08, 0, .27)), .013, sGRY, c="noline"), .005); add(e, rod(n + "_d", V((-.02, 0, .345)), V((.09, 0, .32)), .012, sRED, c="noline"), .005); add(e, torus(n + "_e", .076, .008, (0, 0, .10), (0, 0, 0), sGRY, c="noline", seg=28, rs=6), 0)
def penguin(root, n, x, y, z, k=1.0):
    """the wine jug shaped like a penguin"""
    e = _em(n); e.parent = root; e.location = (x, y, z); e.scale = (k,) * 3; add(e, lathe(n + "_a", [(0, .30), (.045, .30), (.055, .26), (.045, .21), (.085, .12), (.08, .02), (.06, 0), (0, 0)], sWHT, "noline", 28, True)); add(e, at(T.cyl(n + "_k", .024, .09, (0, 0, 0), sORG, c="noline", seg=14, r2=.006), (0, -.075, .265), (math.pi / 2, 0, 0)), .005)
    for s in (-1, 1): add(e, T.ell(f"{n}_e{s}", (.009,) * 3, (s * .025, -.045, .285), CINK, c="noline", seg=8, rings=6), 0); add(e, at(T.ell(f"{n}_w{s}", (.018, .035, .065), (0, 0, 0), sDRK, c="noline", seg=14, rings=10), (s * .085, 0, .125), (0, -s * .25, 0)), .005)
TAB1 = bistro("tb1", -.80, 1.22, .40, .60); siphon(TAB1, "sph", .20, -.12, .60); penguin(TAB1, "pgn", -.24, -.10, .60); q = pizza("pzb", .20, 5, 3, 0, 4); q.parent = TAB1; q.location = (0, -.10, .605)
TAB2 = bistro("tb2", 1.06, -.72, .36, .60); siphon(TAB2, "sp2", -.08, .02, .60, 1.25); penguin(TAB2, "pg2", -.02, -.22, .60, 1.1)
fuse(BG)
# --- his own table: round, white, three legs. The same shape as the little one, that is the idea
TZ, TR = .62, .66; HT = _em("htab"); q = tiny_table("htt", r=.5, h=.5, ol=.008); k = TR / .5; q.scale = (k, k, TZ / .504); q.parent = HT
STO = _em("stool"); STO.location = (0, .92, 0); add(STO, lathe("so_t", [(0, .46), (.17, .46), (.18, .45), (.18, .42), (0, .41)], sRED, "noline", 28)); [add(STO, rod(f"so_l{i}", V((.10 * math.cos(a), .10 * math.sin(a), .42)), V((.17 * math.cos(a), .17 * math.sin(a), 0)), .016, sWD2, c="noline"), .006) for i, a in enumerate((.8, 2.4, 3.9, 5.5))]; fuse(STO)

# ================================================================ the box, open on the camera side so that everybody sees what happens inside
BK = .85; BX = PizzaBox("bx", w=1.1, h=.25); BX.root.location = (0, 0, TZ); BX.root.rotation_euler = (0, 0, -math.pi / 2); BX.root.scale = (BK,) * 3
o = bpy.data.objects["bx_s3"]; [bpy.data.objects.remove(c) for c in list(o.children)]; bpy.data.objects.remove(o)
add(BX.root, box("bx_dn", .13, 1.05, .014, (.55 + .070, 0, .010), CARDIN), .008)                # that side is folded down flat on the table
PZ = pizza("pz", .48, 7, 7, 5, 3); PZ.parent = BX.root; PZ.location = (0, 0, .018)
PTOP = TZ + BK * (.018 + .055); TK = .172 * BK / .52; TT = tiny_table("tt", ol=.024); TT.scale = (TK,) * 3; TTR = .5 * TK; TIN = V((0, 0, PTOP))
LIDZ = TZ + BK * .264
def lid(deg, sag=0., wet=True, prop=None, front=0.):
    """BX.lid, and front = 0..1: the edge over the open side has nothing to rest on, so it hangs down onto the crust"""
    BX.lid(deg, sag, wet, prop)
    if front:
        me = BX.lid_o.data; n = len(me.vertices); co = np.empty(n * 3, "f4"); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3); U = np.array(BX.uv); u, v, q = U.T; e = np.clip((u - .35) / .55, 0, 1); e = e * e * (3 - 2 * e); z = -front * .140 * e * np.sin(math.pi * np.clip(v, 0, 1)) ** .75
        co[:, 2] = np.minimum(co[:, 2], z + .014 * (q == 0)); me.vertices.foreach_set("co", co.ravel()); me.update(); nn = np.empty(n * 3, "f4"); me.vertex_normals.foreach_get("vector", nn); BX.hl.data.vertices.foreach_set("co", (co + nn.reshape(-1, 3) * .008).ravel()); BX.hl.data.update()

# ================================================================ cast
AG = argentine(); PI = pizzaiolo(); G1 = local("g1", "#3fae6a", "#5a3420", 7); G2 = local("g2", "#ff7f50", "#2b2430", 4); CAT = Cat(); CAT.r.scale = (1.3,) * 3
SW = [star(f"spk{i}", c) for i, c in enumerate(("#ffffff", "#ffe14a", "#ffffff", "#ffe14a"))]; [(_hull(o, .16, taper=0.0), setattr(o, "visible_shadow", False)) for o in SW]
for o in SW: bpy.data.objects[o.name + "_ol"].location.y = .1
PF = puffs(9); [setattr(o, "visible_shadow", False) for o in PF]; POL = {"L": V((.45, .10, -.3)), "R": V((-.45, .10, -.3))}
PLT = _em("plates"); [add(PLT, at(lathe(f"plt{i}", [(0, 0), (.08, 0), (.15, .022), (.155, .030), (.08, .012), (0, .010)], (sWHT, sSKY)[i % 2], "noline", 32, True), (.010 * math.sin(i * 2.3), .008 * math.cos(i * 1.7), .028 * i)), .005) for i in range(7)]; fuse(PLT)
PEEL = _em("peel"); add(PEEL, rod("pe_h", V((0, 0, 0)), V((0, 0, 1.10)), .018, sWOD, c="noline")); add(PEEL, box("pe_b", .30, .022, .34, (0, 0, 1.26), sWOD, .01)); fuse(PEEL)
def slice_(n, k=1.0):
    """a slice of pizza, crust at the root, tip along -y"""
    e = _em(n); bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((-.10, 0, 0), (0, -.27, 0), (.10, 0, 0))]); r_ = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:]); bmesh.ops.translate(bm, verts=[v for v in r_["geom"] if isinstance(v, bmesh.types.BMVert)], vec=(0, 0, .022)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); add(e, T.mesh_obj(n + "_c", bm, CHEESE, "noline", smooth=False), .006)
    add(e, rod(n + "_r", V((-.105, .01, .015)), V((.105, .01, .015)), .028, CRUST, c="noline"), .006); [add(e, _cyl(f"{n}_p{i}", .032, .012, (x, y, .026), PEPP), .003) for i, (x, y) in enumerate(((-.035, -.06), (.03, -.10), (0, -.17)))]; e.scale = (k,) * 3; return e
SLC = slice_("slc", 1.1)
# pockets, moth, coin
class Pocket:
    """white lining of a trouser pocket: hang(a, b) from the hip to its tip"""
    def __init__(s, n):
        s.e = _em(n); add(s.e, lathe(n + "_a", [(0, 0), (.036, 0), (.050, .30), (.066, .75), (.052, .95), (0, 1.0)], sWHT, "noline", 24, True), .006); add(s.e, lathe(n + "_b", [(.0515, .33), (.0545, .36), (.0565, .39), (.0535, .39)], sSKY, "noline", 24, True), 0)
        for o in s.e.children_recursive:
            if o.type == "MESH":
                for v in o.data.vertices: v.co.x *= 1.0; v.co.y *= .55
    def hang(s, a, b): d = V(b) - V(a); s.e.location = a; s.e.rotation_mode = "QUATERNION"; s.e.rotation_quaternion = d.to_track_quat("Z", "Y"); s.e.scale = (1, 1, max(.02, d.length))
POK = [Pocket("pkL"), Pocket("pkR")]
MO = _em("moth"); MW_ = []; add(MO, T.ell("mo_b", (.020, .020, .050), (0, 0, 0), sWD2, c="noline", seg=14, rings=10), .005); add(MO, T.ell("mo_h", (.024,) * 3, (0, 0, .055), sWOD, c="noline", seg=14, rings=10), .005)
for s in (-1, 1):
    add(MO, T.ell(f"mo_e{s}", (.015,) * 3, (s * .014, -.018, .064), T.flat("ar_w", "#ffffff"), c="noline", seg=12, rings=8), .003); add(MO, T.ell(f"mo_p{s}", (.006,) * 3, (s * .014, -.032, .064), CINK, c="noline", seg=8, rings=6), 0); add(MO, rod(f"mo_a{s}", V((s * .008, 0, .07)), V((s * .035, -.01, .125)), .004, CINK, c="noline"), 0)
    e = _em(f"mo_w{s}"); e.parent = MO; MW_.append((e, s))
    for j, (pts, m) in enumerate(((((0, .03), (.05, .085), (.125, .095), (.115, .03), (.05, -.005)), sCRE), (((0, .0), (.055, .0), (.095, -.035), (.060, -.080), (.012, -.045)), sORG))):
        bm = bmesh.new(); bm.faces.new([bm.verts.new((s * x, .004 * j, z)) for x, z in pts]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.006); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); add(e, T.mesh_obj(f"mo_w{s}{j}", bm, m, "noline", smooth=False), .005)
    add(e, at(_cyl(f"mo_d{s}", .016, .012, (0, 0, 0), sWD2, X90), (s * .080, -.004, .062)), 0)
MO.scale = (1.35,) * 3
CO = _em("coin"); add(CO, _cyl("co_a", .055, .014, (0, 0, 0), GOLD), .006); add(CO, torus("co_b", .040, .004, (0, 0, .008), (0, 0, 0), sWD2, c="noline", seg=28, rs=6), 0)

# ================================================================ acting
def spark(c, r, u):
    for i, o in enumerate(SW):
        h = not 0 < u < 1; o.hide_render = h; [setattr(q, "hide_render", h) for q in o.children]
        if h: continue
        a = DEG((50, 130, 20, 160)[i]); e = eo(u * 1.6, 3); k = (.052, .040, .034, .046)[i] * math.sin(math.pi * u); o.location = V(c) + V((math.cos(a) * r * e, -.16, math.sin(a) * r * .75 * e)); o.scale = (k,) * 3; o.rotation_euler = (0, u * 2 + i, 0)
def guests(f, tgt, cheer=0.0, chew=True, x0=-1.03):
    """the two regulars at the table in the back"""
    for i, (a, x, y) in enumerate(((G1, x0, 1.78), (G2, -.50, 1.66))):
        if i and cheer: continue
        C.ARM_L = .24; a.at(x, y, 6 - 12 * i, -.06); ya, n = follow(a, tgt, .8); w = math.sin(f * .55 + i); rest = [W3(a, (s * .19, -.28, .72 + .02 * math.sin(f * .22 + s + i))) for s in (1, -1)]; up = [W3(a, (s * .29, -.05, 1.34 + .05 * w)) for s in (1, -1)]
        a.pose(f, "laugh" if cheer > .5 else ("neutral", "smile")[i] if chew else "worried", armL=rest[0].lerp(up[0], cheer), armR=rest[1].lerp(up[1], cheer), look=lk_(ya), head_yaw=ya, head_nod=n * .6, head_tilt=.05 * math.sin(f * .12 + 2 * i), bob=.012 * math.sin(f * .4 + i) + .03 * cheer * abs(w), legs=((.08, -.24, .08), (-.08, -.24, .08)), poles=POL)
def steam_off(): pose_puffs(PF, (0, 0, -9), 1, 0)
def shot_a(f):
    """sad in front of his sunken box; poke, poke; box - table - box - table - lamp"""
    pk = [math.exp(-max(0, f - p) / 5) * math.cos((f - p) * .9) if f >= p else 0 for p in A_POKE]; w = sum(pk); sk = .5 * ss((f - A_POKE[0]) / 2) + .5 * ss((f - A_POKE[1]) / 2); lid(0, .86 + .10 * sk + .06 * w, True, None, .80 + .18 * sk + .10 * w); idea = ss((f - A_BULB) / 3); t1 = ss((f - A_TAB1) / 5) * (1 - ss((f - A_BOX2) / 4)) + ss((f - A_TAB2) / 3) * (1 - idea)
    C.ARM_L = .36; a = AG; hop = .05 * math.sin(math.pi * max(0, min(1, (f - A_BULB) / 7))); a.at(0, .82, 0, -.06 + hop); boxp = V((0, -.10, .80)); tabp = V((-.60, .0, .62)); lamp = V((0, .55, 1.8)); cam_ = V(cam.matrix_world.translation)
    yb, nb_ = follow(a, boxp); yt, nt = follow(a, tabp, 1.0); y, n = lerp(yb, yt, t1), lerp(nb_, nt, t1); y, n = lerp(y, .0, idea), lerp(n, -.10, idea)
    sigh = ss((f - A_POKE[1] - 7) / 5) * (1 - ss((f - A_TAB1 + 1) / 5)); chin = W3(a, (.23, -.17, .97))
    hover = V((.0, .30, .99)); touch = V((.0, .20, .780 - .02 * ss((f - A_POKE[0]) / 2))); seq = [(F0, W3(a, (-.23, -.22, .71)))]
    for p in A_POKE: seq += [(p - 6, hover), (p, touch), (p + 1, touch), (p + 5, hover)]
    rest = W3(a, (-.25, -.24, .72)); seq += [(A_POKE[1] + 12, rest), (A_TAB1, rest), (A_TAB1 + 4, V((-.605, .0, .70))), (A_TAB1 + 6, V((-.605, .0, .645))), (A_TAB1 + 8, V((-.605, .0, .70))), (A_TAB1 + 10, V((-.605, .0, .645))), (A_BOX2, V((-.605, .0, .645))), (A_TAB2 + 3, V((-.605, .0, .645))), (A_BULB + 4, W3(a, (-.33, -.10, 1.38)))]
    hr = key(f, seq); hl = chin.lerp(W3(a, (.29, -.20, .73)), ss((f - A_TAB1) / 6)).lerp(W3(a, (.31, -.16, 1.00)), idea)
    C.ARM_L = max(.36, .535 * (hr - W3(a, (-.105, -.03, .86))).length)
    ex = "ar_sad" if f < A_TAB1 + 1 else "ar_down" if f < A_BOX2 + 1 else "skeptical" if f < A_TAB2 + 1 else "ar_awe" if f < A_BULB + 5 else "grin"
    a.pose(f, ex, armL=hl, armR=hr, look=lk_(y) if t1 < .5 else -1, nb=f > A_TAB2, head_yaw=y, head_nod=n * .8 + .08 * sigh, head_tilt=.10 * (1 - ss((f - A_TAB1) / 6)) - .10 * t1, lean=.06 + .04 * sigh, bob=-.02 * sigh + .006 * math.sin(f * .1), legs=((.10, -.18, .06), (-.10, -.18, .06)), poles={"L": V((.5, .05, -.35)), "R": V((-.5, .1, -.1)).lerp(V((-.35, .0, .6)), ss((f - A_POKE[0] + 9) / 5) * (1 - ss((f - A_POKE[1] - 5) / 5)))}, breathe=False)
    LAMP.r.location = (0, .60, 1.84); LAMP.on(eo((f - A_BULB + 1) / 5, 3) if f >= A_BULB else 0, f); LAMP.r.rotation_euler = (0, .05 * math.sin((f - A_BULB) * .5) * idea * math.exp(-max(0, f - A_BULB) / 9) + .012 * math.sin(f * .07), 0)
    p = PI; C.ARM_L = .22; p.at(.72, 1.50, -20); y, n = follow(p, V((0, .5, 1.0)), .9); hp = W3(p, (.37, -.13, .84)); p.pose(f, "worried" if idea < .5 else "ar_awe", armL=hp, armR=W3(p, (-.20, -.10, .62)), look=-1, head_yaw=y * .8, head_nod=.05, head_tilt=.06 * math.sin(f * .09), poles=POL); PEEL.location = (hp.x + .012, hp.y - .01, .02); PEEL.rotation_euler = (0, .02, 0)
    guests(f, V((.0, .8, 1.0))); CAT.pose((.05, -.34, 0), awake=1, breath=.03 * math.sin(f * .13), look=(.1 + .2 * math.sin(f * .06), -.22), pupil=(.2, .7), tail=[V((.20 + .03 * i, .02, .12 + .055 * i + .0 * i)) + V((.03 * math.sin(f * .16 + i * .5), 0, 0)) for i in range(6)])
    TT.location = (0, 0, -9); steam_off(); spark((0, 0, 0), 1, 0)
def shot_b(f):
    """the little table comes up big, goes into the pizza, the lid comes down on it and stays flat"""
    a = AG; a.at(0, .80, 0); shut = max(0, min(1, (f - B_LID0) / (B_SHUT - B_LID0))); d = 98 * (1 - shut ** 1.7 if f < B_SHUT else 0) + (2.2 * math.exp(-(f - B_SHUT) / 2) * abs(math.sin((f - B_SHUT) * 1.3)) if f >= B_SHUT else 0); lid(d, 0, True)
    p = key(f, ((B0 - 1, V((0, .06, .90))), (B_SHOW - 3, V((0, -.62, .97))), (B_SHOW + 5, V((0, -.62, .98))), (B_SET - 5, V((0, 0, .90))), (B_SET, TIN))); held = f < B_SET + 2; pr = bump(f, B_SHOW + 1, 9)
    sq = math.exp(-max(0, f - B_SET) / 3) * math.cos((f - B_SET) * 1.1) * (f >= B_SET); TT.location = p; TT.scale = (TK * (1 + .04 * sq), TK * (1 + .04 * sq), TK * (1 - .07 * sq)); tw = .5 * math.sin((f - B0) * .16) * (1 - ss((f - B_SHOW - 6) / 8)); TT.rotation_euler = (.22 * pr, 0, tw + .3)
    top = Matrix.Rotation(.22 * pr, 3, "X") @ V((0, 0, .50 * TK)); g = [p + top + V((s * (TTR + .012), .015, -.006)) for s in (1, -1)]
    rel = ss((f - B_SET - 1) / 5); off = [W3(a, (.30, -.18, .98)), V((-.40, .45, TZ + .235))]; hd = DEG(d); edge = V((.4675 - .50 * math.cos(hd), .455, TZ + .2125 + .50 * math.sin(hd) + .02)); hl = g[0].lerp(off[0], rel); hr = g[1].lerp(off[1], rel)
    if f > B_LID0 - 4: hl = off[0].lerp(edge + V((.02, .0, .0)), ss((f - B_LID0 + 4) / 4))
    C.ARM_L = max(.20, .535 * max((h - W3(a, (q * .105, -.03, .86))).length for h, q in ((hl, 1), (hr, -1))))
    y, n = follow(a, p + V((0, 0, .08))); pride = bump(f, B_SHOW, 7); y2, n2 = follow(a, edge, .8); k = ss((f - B_LID0 + 3) / 4); y, n = lerp(y, y2, k), lerp(n, n2, k)
    ex = "grin" if f < B_SHOW + 7 else "ar_down" if f < B_SET + 1 else "happy" if f < B_LID0 + 2 else "grin"
    a.pose(f, ex, armL=hl, armR=hr, look=lk_(y), nb=f < B_SHOW + 7, head_yaw=y + .04 * math.sin(f * .2), head_nod=n * .8 - .12 * pride, head_tilt=.08 * math.sin((f - B0) * .14), lean=.10 + .14 * bump(f, B_SET, 10), breathe=False, poles={"L": V((.6, .1, -.1)), "R": V((-.6, .1, -.1))})
    LAMP.r.location = (0, .60, 1.84); LAMP.on(.55, f); LAMP.r.rotation_euler = (0, .012 * math.sin(f * .07), 0); q = PI; C.ARM_L = .22; q.at(.72, 1.50, -20); yy, nn = follow(q, p, .9); hp = W3(q, (.37, -.13, .84)); q.pose(f, "ar_awe", armL=hp, armR=W3(q, (-.20, -.10, .62)), look=-1, head_yaw=yy * .8, head_nod=.05, poles=POL); PEEL.location = (hp.x + .012, hp.y - .01, .02)
    guests(f, p, 0, False); CAT.r.location = (0, 0, -9); [setattr(o, "hide_render", True) for o in CAT.t.o]; steam_off(); spark(p + V((0, 0, .10)), .27, (f - B_SHOW) / 11)
SEATZ = LIDZ + .008 - .555
def dip(f): t = f - C_LAND; u = f - C_CAT; return (.030 * math.exp(-t / 3.0) * math.cos(t * .95) if t >= 0 else 0) + (.012 * math.exp(-u / 3) * math.cos(u) if u >= 0 else 0)
def pizzaman(f):
    t = f - C_LAND; dd = dip(f); z = SEATZ + (.62 * (1 - ((f - C0 + 3) / (C_LAND - C0 + 3)) ** 2) if t < 0 else -dd * .8); return z
def shot_c(f):
    """the baker drops onto the lid, plates and all; it holds; the cat lands on top; everybody cheers"""
    t = f - C_LAND; dd = dip(f); on = ss((t + 1) / 2); lid(0, .30 * on + 2.0 * max(0, dd), True, .25 - .25 * max(0, dd)); TT.location = TIN; TT.rotation_euler = (0, 0, .3); q = 1 - 1.1 * max(0, dd); TT.scale = (TK * (2 - q), TK * (2 - q), TK * q); LAMP.r.location = (0, .9, 2.75); LAMP.on(.55, f)
    joy = ss((f - C_LAND - 7) / 6); b = math.sin((f - C_LAND) * .55); p = PI; C.ARM_L = .27; z = pizzaman(f); p.at(0, .03, 0, z); fall = 1 - ss((t + 1) / 3); k = math.exp(-max(0, t) / 4) * math.cos(t * .9) * (t >= 0)
    feet = ((.41, -.14, .575 + .10 * fall), (-.41, -.14, .575 + .10 * fall)); C.LEG_L = .235; sway = .03 * b * joy; hl = W3(p, (.38, -.02, 1.02 - .10 * k + .02 * b * joy)); hr = W3(p, (-.36, -.06, lerp(1.10, 1.24 + .06 * b, joy) + .12 * fall))
    ex = "shock" if t < 3 else "nervous" if f < C_LAND + 8 else "laugh" if f < C_CAT + 1 else "grin"; cat = ss((f - C_CAT) / 2)
    p.pose(f, ex, armL=hl, armR=hr, look=0, nb=True, legs=feet, squash=1 - .10 * max(0, k), head_yaw=.0, head_nod=.10 * k - .04 * cat + .02, head_tilt=sway, bob=-.02 * max(0, k), breathe=False, poles={"L": V((.5, .1, -.25)), "R": V((-.5, .1, -.2))}); h = p.ch.hand_world("L"); C.LEG_L = .30; PLT.location = h + V((.03, 0, .028)); PLT.rotation_euler = (.03 * math.sin(f * .8), .10 * math.sin(f * .62) * (1 + k), 0)
    # the cat flies in from the shelf and lands on the cap
    bpy.context.view_layer.update(); capp = p.ch.head.matrix_world @ V((.02, .01, .352)); u = (f - C_CAT + 9) / 9; st = V((1.25, .10, 2.02))
    if u <= 0: CAT.r.location = (0, 0, -9); [setattr(o, "hide_render", True) for o in CAT.t.o]
    elif u < 1: c = st.lerp(capp, u) + V((0, 0, 4 * .20 * u * (1 - u))); CAT.pose(c, awake=1, stretch=1, roll=.35 - .55 * u, look=(.25, 0), tail=[V((.17 + .05 * i, 0, .10 + .02 * i)) for i in range(6)], pupil=(0, -.4)); [setattr(o, "hide_render", False) for o in CAT.t.o]
    else: v = f - C_CAT; s = math.exp(-v / 3) * math.cos(v * .9); CAT.pose(capp - V((0, 0, .018 + .02 * max(0, s))), awake=1, stretch=max(0, 1 - v / 2) * .9, look=(.35, .05), breath=-.18 * s, tail=[V((.17 + .02 * i, .01, .10 + .06 * i)) + V((.03 * math.sin(f * .35 + i * .6) * i / 5, 0, 0)) for i in range(6)], pupil=(0, 0)); [setattr(o, "hide_render", False) for o in CAT.t.o]
    # the inventor and a guest: hands to the head, then arms up
    for i, (a, x, y, yaw) in enumerate(((AG, -.62, .24, 12), (G2, .64, .32, -14))):
        C.ARM_L = .25; jy = ss((f - C_LAND - 7 - 2 * i) / 5); w = math.sin((f - C_LAND) * .55 + i * .8); hop = .07 * max(0, w) * jy; a.at(x, y, yaw, hop); ya, n = follow(a, W3(p, (0, 0, .95 if jy < .5 else 1.15)), .7); ner = [W3(a, (s * .275, -.08, 1.16)) for s in (1, -1)]; up = [W3(a, (s * .24, -.04, 1.44 + .05 * w)) for s in (1, -1)]
        a.pose(f, ("nervous", "shock")[i] if jy < .4 else ("laugh", "grin")[i], armL=ner[0].lerp(up[0], jy), armR=ner[1].lerp(up[1], jy), look=lk_(ya), nb=True, head_yaw=ya, head_nod=n * .5 - .05 * jy, head_tilt=.07 * w * jy, bob=-.03 * (1 - jy), breathe=False, poles=POL)
    guests(f, V((0, 0, 1.4)), max(.02, ss((f - C_LAND - 8) / 5)), True); PEEL.location = (0, 0, -9)
    pose_puffs(PF, V((0, .10, LIDZ + .06)), .36, (t + 1) / 12, .02); spark(V((0, -.35, TZ + .12)), .36, (f - C_LAND - 5) / 12)
def shot_d(f):
    """pockets: one moth, one coin. A shrug, and the lamp goes out"""
    lid(0, .30, True, .25); TT.location = TIN; TT.rotation_euler = (0, 0, .3); TT.scale = (TK,) * 3; PLT.location = (0, 0, -9); steam_off(); spark((0, 0, 0), 1, 0)
    fl = f >= D_DARK and not (D_DARK + 2 <= f < D_DARK + 4); LAMP.r.location = (.0, .60, 1.80); LAMP.on(0 if fl else .5 * (1 - ss((f - D0 - 20) / 6)) + .021, f)
    a = AG; C.ARM_L = .22; a.at(-.10, -1.10, 4); pull = eo((f - D_PULL + 3) / 5, 3) if f >= D_PULL - 3 else 0; shr = ss((f - D_SHRUG) / 5); b = math.sin(f * .5); hip = [W3(a, (s * .088, -.060, .655)) for s in (1, -1)]; out = [W3(a, (s * .285, -.16, .665)) for s in (1, -1)]; ins = [W3(a, (s * .125, -.095, .655 + .006 * math.sin(f * 1.4 + s))) for s in (1, -1)]
    hs = [ins[i].lerp(out[i], pull).lerp(W3(a, ((1, -1)[i] * .33, -.17, .93 + .015 * math.sin(f * .3))), shr) for i in (0, 1)]
    mp = key(f, ((D_MOTH, out[1]), (D_MOTH + 7, W3(a, (-.36, -.26, .92))), (D_MOTH + 14, W3(a, (-.37, -.28, 1.26))), (D_MOTH + 22, W3(a, (.02, -.25, 1.55))), (D_MOTH + 30, W3(a, (.42, -.20, 1.62))))) + V((.03 * math.sin(f * .9), 0, .025 * math.sin(f * 1.3)))
    ly, ln = follow(a, mp if D_MOTH <= f < D_COIN + 1 else V((a.x + .22, a.y - .5, .4)) if D_COIN + 1 <= f < D_SHRUG + 2 else V(cam.matrix_world.translation), .8); ex = "smile" if f < D_PULL - 1 else "ar_awe" if f < D_COIN + 1 else "ar_down" if f < D_SHRUG + 2 else "skeptical" if f < D_DARK + 1 else "ar_sad"
    a.pose(f, ex, armL=hs[0], armR=hs[1], look=lk_(ly), nb=D_PULL < f < D_SHRUG + 4, head_yaw=ly * .55, head_nod=ln * .7 - .10 * bump(f, D_PULL + 1, 5), head_tilt=.13 * shr, bob=.022 * shr + .02 * bump(f, D_PULL, 4), lean=.05 * (1 - pull), breathe=False, poles={"L": V((.5, .15, -.05)), "R": V((-.5, .15, -.05))})
    for i, s in enumerate((1, -1)):
        h = a.ch.hand_world("LR"[i]); dr = ss((f - D_SHRUG + 1) / 4); sw = math.exp(-max(0, f - D_SHRUG) / 5) * math.sin((f - D_SHRUG) * .8) * .04; tip = h.lerp(hip[i] + V((s * .105 + sw, -.045, -.165)), dr); POK[i].hang(hip[i], tip); [setattr(o, "hide_render", pull < .02) for o in POK[i].e.children_recursive]
    on = f >= D_MOTH; MO.location = mp if on else (0, 0, -9); MO.rotation_euler = (0, .25 * math.sin(f * .6), .15); [setattr(e, "rotation_euler", (0, 0, -s * (.15 + 1.0 * (.5 + .5 * math.sin(f * 2.1))))) for e, s in MW_]
    t = f - D_COIN; p0 = out[0] + V((.02, -.03, -.05)); g = .0105; T0 = math.sqrt(p0.z / g)      # one coin: falls, bounces twice, spins down
    if t < 0: CO.location = (0, 0, -9)
    else:
        if t < T0: z, r = p0.z - g * t * t, t * .6
        else:
            u = t - T0; v = .10; z = 0; r = T0 * .6 + u * .7
            for vz in (.085, .045, .02):
                T1 = vz / g
                if u < T1: z = vz * u - g * u * u; break
                u -= T1
        CO.location = (p0.x + .010 * min(t, 18), p0.y - .012 * min(t, 18), max(.012, z + .012 + .03 * (t < 22))); q = max(.0, 1 - t / 22); CO.rotation_euler = (1.35 * q + .35 * q * math.sin(r), .5 * q * math.sin(r * 1.3), r * .5)
    CAT.pose((.47, .02, LIDZ + .004 - .0), awake=f > D_COIN + 1, look=(.1 - .25 * (f > D_COIN), .15), breath=.03 * math.sin(f * .13), tail=[V((.17 - .02 * i, -.02 - .035 * i, .06 - .012 * i)) for i in range(6)], pupil=(-.6, -.4)); [setattr(o, "hide_render", False) for o in CAT.t.o]
    p = PI; C.ARM_L = .21; p.at(.74, .90, -14); hs_ = W3(p, (.10, -.33, .93 + .03 * math.sin(f * .5))); p.pose(f, "happy" if f < D_COIN else "smile", armL=W3(p, (.15, -.27, .84)), armR=W3(p, (-.10, -.27, .84)), look=-1 if f > D_COIN else 0, head_yaw=-.15, head_nod=.08 + .04 * math.sin(f * .6), bob=.006 * math.sin(f * .6), poles=POL); SLC.location = W3(p, (.03, -.285, .855)); SLC.rotation_euler = (-.55, 0, p.yaw + math.pi)
    G2.hide(); guests(f, V((0, 0, 1.0)), .01, True, -.36); PEEL.location = (0, 0, -9)
KICKS += [(C_LAND, .7), (C_CAT, .25), (B_SHUT, .2)]
SUN0 = sun.data.energy
def anim(f):
    s = 0 if f < B0 else 1 if f < C0 else 2 if f < D0 else 3
    cams(f, [(F0, 0, B0 - 1, (.30, -3.95, 1.92), (.03, .30, .98), 45, (.04, -3.25, 1.62), (.0, .40, 1.05), 45, .6, 3.2, lambda: V((0, .2, 1.0)), .25),
             (B0, 0, C0 - 1, (-.16, -2.72, 1.66), (.05, .20, .99), 45, (.06, -2.62, 1.56), (.06, .20, .97), 45, -.6, 2.8, lambda: V((0, .1, 1.0)), .2),
             (C0, 0, D0 - 1, (.14, -4.20, .82), (.02, .1, 1.05), 45, (-.02, -4.0, .80), (.0, .1, 1.07), 45, .7, 3.0, lambda: V((0, -.1, 1.0)), .2),
             (D0, 0, F1, (.02, -4.05, 1.18), (.02, -1.1, .83), 45, (.06, -3.88, 1.14), (.03, -1.1, .84), 45, -.6, 2.6, lambda: V((-.17, -1.15, 1.0)), .2)])
    STO.location.z = 0 if s == 0 else -9; SLC.location = (0, 0, -9); MO.location = (0, 0, -9); CO.location = (0, 0, -9); PLT.location = (0, 0, -9)
    if s < 3: [setattr(o, "hide_render", True) for q in POK for o in q.e.children_recursive]
    [setattr(o, "hide_render", False) for o in CAT.t.o]
    (shot_a, shot_b, shot_c, shot_d)[s](f); sun.data.energy = SUN0 * (.86 if s == 3 and f >= D_DARK and not (D_DARK + 2 <= f < D_DARK + 4) else 1)
    for r, k, i in FLAME: h = k * (1 + .22 * math.sin(f * .9 + i * 2.1) + .10 * math.sin(f * 1.7 + i)); r.scale = (k * .9, .8, h); r.rotation_euler = (0, .12 * math.sin(f * .7 + i * 1.4), 0)
    for i, l in enumerate(LAMB): l.on(.001, f); l.g.data.materials[0] = BON; l.r.rotation_euler = (0, .02 * math.sin(f * .06 + i * 2), 0)
    if os.environ.get("COUNT"): print("POLYS", f, sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH" and not o.hide_render), flush=True)
if __name__ == "__main__": run(anim, soft={BX.lid_o, BX.hl, *SOFT})
