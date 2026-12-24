# "Why does bubble wrap exist?" - 1957, the garage: two shower curtains go into a home-made sealing machine, a big pocket of air gets caught, splits into bubbles, and the inventors are delighted.
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl
from char3d import FACES
from PIL import Image, ImageDraw, ImageFont
import numpy as np

# ================================================================ timing (TIMING.md)
F0, F1 = 101, 394                   # on screen 105-390
S_NOD = 146                         # they look at each other ("two inventors")
S_UP = 166                          # curtains lifted high ("New Jersey")
M0 = 179                            # cut to the machine
M_CRANK = 183                       # crank turns ("sealed")
M_OUT = 212                         # first flat bit of the sheet comes out ("together")
N0 = 236                            # they look up at the curtains ("Air")
N_BELLY = 239                       # air pocket in the curtain
N_JUMP = 249                        # the roller jumps, the pocket squeezes through ("trapped")
N_SPLIT = 290                       # one big pocket becomes many bubbles ("whole")
N_POUR = 297                        # sheet pours towards the camera ("thing came out")
N_CUT = 296                         # cut to the table in front of the machine
N_LOOK = 332                        # they look at each other ("bubbles")
P0 = 351                            # cut
P_UP = 354                          # arms up ("Perfect")
P_NOD = 373                         # they nod at each other ("they said")
DEG = math.radians

# ================================================================ faces, textures, colours
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
def _awe(im, d, b, lk):
    sx = .10 * lk + .02
    for s in (-1, 1):
        x, y = s * .26 + sx, -.05
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x, y, .195, .205, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x + .075 * lk, y + .03, .085, .095); F.ell(d, x + .075 * lk - .028, y - .002, .028, .030, fill=F.WHITE)
        F.brow(d, x, -.41, s, 0, 0, .05)
    F.open_mouth(im, .13 * lk + .03, .30, .13, .12)
_face("gr_awe", _awe)
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
FONT = os.path.join(HERE, "..", "barberpole", "assets", "Nunito-Black.ttf")
def _ducks(im, d, k):
    W_, H = im.size; d.rectangle((0, 0, W_, H), fill="#9fdcf0"); R = random.Random(3)
    for j in range(7):
        for i in range(5):
            x, y = (i + .5 * (j % 2)) * W_ / 4.5 + 20, (j + .5) * H / 7; r = W_ * .062
            d.ellipse((x - r * 1.2, y - r * .3, x + r * 1.2, y + r), fill="#ffd02e", outline="#3a2a30", width=3 * k); d.ellipse((x + r * .1, y - r * 1.2, x + r * 1.3, y), fill="#ffd02e", outline="#3a2a30", width=3 * k)
            d.polygon([(x + r * 1.2, y - r * .8), (x + r * 1.8, y - r * .55), (x + r * 1.2, y - r * .35)], fill="#ff7a2e", outline="#3a2a30"); d.ellipse((x + r * .72, y - r * .85, x + r * .95, y - r * .6), fill="#3a2a30"); d.arc((x - r * .8, y, x + r * .3, y + r * .7), 0, 180, fill="#3a2a30", width=3 * k)
    for y0 in (0, H - H * .035): d.rectangle((0, y0, W_, y0 + H * .035), fill="#ff6f6a", outline="#3a2a30", width=2 * k)
def _strip(im, d, k):
    W_, H = im.size; d.rectangle((0, 0, W_, H), fill="#fff3e0")
    for i in range(6): d.rectangle((i * W_ / 6, 0, (i + .5) * W_ / 6, H), fill="#ff6f6a")
    for j in range(8):
        for i in range(6): x, y, r = (i + .75) * W_ / 6, (j + .5) * H / 8, W_ * .024; d.ellipse((x - r, y - r, x + r, y + r), fill="#2f86c9")
def _cal(im, d, k):
    W_, H = im.size; d.rectangle((0, 0, W_, H), fill="#fff6e2"); d.rectangle((0, 0, W_, H * .50), fill="#e2463c"); f = ImageFont.truetype(FONT, int(W_ * .36)); d.text((W_ / 2, H * .245), "1957", font=f, fill="#fff6e2", anchor="mm")
    for j in range(4):
        for i in range(7): x, y, s = W_ * (.10 + .134 * i), H * (.58 + .115 * j), W_ * .038; d.rectangle((x - s, y - s, x + s, y + s), fill="#ffc83a" if (i, j) == (4, 1) else "#c9d8dc" if i else "#f2a08e")
def _wall(im, d, k):
    W_, H = im.size; n = 22; R = random.Random(4)
    for i in range(n): d.rectangle((i * W_ / n, 0, (i + 1) * W_ / n, H), fill=("#c96f45", "#c0663e", "#d27a4d")[R.randrange(3)], outline="#7e3a30", width=3 * k)
    for i in range(n * 6): x, y, L = R.random() * W_, R.random() * H, R.uniform(.03, .10) * H; d.line((x, y, x, y + L), fill="#a9553a", width=2 * k)
def _floor(im, d, k):
    S = im.size[0]; R = random.Random(8); d.rectangle((0, 0, S, S), fill="#8f86a8")
    for i in range(3):
        for j in range(3): c = ("#8f86a8", "#968db0", "#887fa2")[(i + 2 * j) % 3]; d.rectangle((i * S / 3, j * S / 3, (i + 1) * S / 3, (j + 1) * S / 3), fill=c, outline="#5f5780", width=3 * k)
def _pane(im, d, k):
    W_, H = im.size; d.rectangle((0, 0, W_, H), fill="#8fd4ff"); d.ellipse((W_ * .55, H * .10, W_ * .80, H * .32), fill="#fff3b0"); d.ellipse((-W_ * .2, H * .55, W_ * .6, H * 1.3), fill="#5fb851"); d.ellipse((W_ * .35, H * .62, W_ * 1.2, H * 1.4), fill="#46a04a")
    for i in range(3): d.ellipse((W_ * (.10 + .10 * i), H * (.20 - .04 * (i == 1)), W_ * (.28 + .10 * i), H * .36), fill="#ffffff")
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
WALLM = tx("gr_wall", (2048, 1536), _wall); FLOORM = tx("gr_floor", (1024, 1024), _floor); DUCK = tx("gr_ducks", (768, 1280), _ducks, ao=False); STRP = tx("gr_strip", (768, 1280), _strip, ao=False); CALM = tx("gr_cal", (640, 768), _cal); PANE = tx("gr_pane", (512, 512), _pane, ao=False)
def sf(n, c, **k): return soft("gr_" + n, c, shade=(.62, .54, .74), lo=0., hi=1.2, **k)
sRED, sRD2, sTEA, sCRE, sBRS, sWOD, sWD2, sDRK, sGRY, sORG, sGRN, sYEL, sPNK, sBLU = (sf(n, c, gloss=g) for n, c, g in (("red", "#e2463c", .4), ("red2", "#a92f3a", .3), ("tea", "#25a5a0", .5), ("cre", "#fff0d2", .3), ("brs", "#f2b53a", .7), ("wod", "#d08a4c", .0), ("wd2", "#99583a", .0), ("drk", "#3a3050", .3), ("gry", "#b9bfd2", .6), ("org", "#ff8a33", .3), ("grn", "#4aa65a", .3), ("yel", "#ffd040", .3), ("pnk", "#ff7fa6", .3), ("blu", "#3f86e6", .3)))
CINK = T.flat("limb_ink", INK); BULB = T.flat("gr_bulb", "#fff2c0"); TUBC = soft("gr_ctub", "#c9824a", shade=(.6, .48, .6))
X90 = (math.pi / 2, 0, 0); Y90 = (0, math.pi / 2, 0)

# ================================================================ small tools (from ../tennis/scene_lab.py)
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, ks):
    if f <= ks[0][0]: return ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: return lerp(p, q, ss((f - a) / (b - a)))
    return ks[-1][1]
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
def add(root, o, ol=.007): o.parent = root; _hull(o, ol, taper=0.0) if ol else None; return o
def put(root, o, ol=.007, loc=None, rot=None):
    add(root, o, ol)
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

# ================================================================ the garage
YB = 1.75
f_ = T.box("floor", (8, 9, .1), (0, YB - 4.5, -.05), FLOORM); T.uv_box(f_, 2.6); f_.visible_shadow = False
w_ = T.box("bwall", (7.2, .15, 5.4), (0, YB + .075, 2.7), WALLM); uvplane(w_)
BG = _em("bg")
for i, x in enumerate((-2.1, -.70, .70, 2.1)): add(BG, box(f"stud{i}", .11, .09, 5.0, (x, YB - .045, 2.5), sWD2, .01))
add(BG, box("beam0", 6.5, .12, .16, (0, YB - .08, 3.42), sWD2, .015)); add(BG, box("skirt", 6.5, .06, .16, (0, YB - .03, .08), sDRK, .01))
# window
WN = _em("win"); WN.parent = BG; WN.location = (-1.32, YB - .04, 2.36); q = pbox(WN, "wn_g", (.86, .02, .90), (0, -.02, 0), PANE, ol=0)
for n, sx, sz, x, z in (("t", .98, .09, 0, .47), ("b", 1.06, .11, 0, -.48), ("l", .09, 1.0, -.45, 0), ("r", .09, 1.0, .45, 0), ("m", .05, .92, 0, 0), ("h", .90, .05, 0, 0)): add(WN, box("wn_" + n, sx, .08, sz, (x, -.05, z), sCRE, .01))
# the calendar with the year, very big
CAL = _em("cal"); CAL.location = (0, YB - .10, 2.50); pbox(CAL, "cal_p", (1.02, .03, 1.22), (0, 0, 0), CALM, ol=.012); add(CAL, rod("cal_r", V((-.54, -.02, .62)), V((.54, -.02, .62)), .035, sBRS, c="noline")); add(CAL, torus("cal_h", .06, .013, (0, 0, .70), X90, sGRY, c="noline", seg=20, rs=8), .004); fuse(CAL)
# shelves with jars, tins, a radio
def shelf(n, x, z, w): add(BG, box(n, w, .34, .05, (x, YB - .20, z), sWOD, .008)); [add(BG, box(f"{n}k{s}", .05, .24, .16, (x + s * w * .38, YB - .15, z - .10), sWD2, .01)) for s in (-1, 1)]
def jar(n, x, z, k, m):
    e = _em(n); e.parent = BG; e.location = (x, YB - .22, z); e.scale = (k,) * 3; add(e, lathe(n + "_a", [(0, .22), (.075, .22), (.10, .18), (.105, .02), (.09, 0), (0, 0)], m, "noline", 24, smooth=True)); add(e, _cyl(n + "_l", .082, .05, (0, 0, .245), (sGRY, sBRS, sRED)[len(n) % 3 if n[-1] not in "02468" else 1])); add(e, box(n + "_t", .10, .02, .08, (0, -.10, .10), sCRE, .005), .003)
shelf("sh0", 1.42, 1.98, 1.25); shelf("sh1", 1.42, 2.62, 1.25); shelf("sh2", 0, 3.62, 3.4)
JC = (sORG, sGRN, sPNK, sYEL, sBLU, sTEA, sRED)
for i in range(5): jar(f"ja{i}", .94 + .245 * i, 2.005, (1.0, 1.2, .9, 1.15, 1.0)[i], JC[i])
for i in range(4): jar(f"jb{i}", .96 + .23 * i, 2.645, (1.2, .95, 1.1, 1.25)[i], JC[(i + 3) % 7])
for i, (x, k, m) in enumerate(((-1.5, 1.6, sYEL), (-1.1, 1.3, sTEA), (.9, 1.5, sPNK), (1.25, 1.2, sGRN), (.45, 1.3, sORG))): jar(f"jc{i}", x, 3.645, k, m)
RD = _em("radio"); RD.parent = BG; RD.location = (-.42, YB - .22, 3.645); add(RD, box("rd_b", .62, .24, .40, (0, 0, .20), sRED, .06)); add(RD, _cyl("rd_s", .13, .02, (-.13, -.125, .20), sCRE, X90)); [add(RD, _cyl(f"rd_k{i}", .035, .04, (.17, -.13, .12 + .14 * i), sBRS, X90), .004) for i in (0, 1)]
# pegboard with big tools
PG = _em("peg"); PG.parent = BG; PG.location = (0, YB - .06, 1.36); add(PG, box("pg_b", 1.24, .03, .92, (0, 0, 0), sTEA, .01))
for i in range(11): [add(PG, _cyl(f"pg_h{i}{j}", .010, .004, (-.55 + .11 * i, -.017, -.36 + .12 * j), CINK, X90), 0) for j in range(7)]
h_ = hammer("pgh", .44); h_.parent = PG; h_.location = (-.45, -.06, -.28); h_.rotation_euler = (math.pi / 2, 0, 0); h_.scale = (1.3,) * 3
s_ = saw()[0] if isinstance(saw(), tuple) else saw(); s_.parent = PG; s_.location = (-.10, -.05, -.34); s_.rotation_euler = (math.pi / 2, 0, 0); s_.scale = (1.35,) * 3
wr = _em("wrench"); wr.parent = PG; wr.location = (.22, -.05, 0); add(wr, rod("wr_h", V((0, 0, -.26)), V((0, 0, .18)), .028, sGRY, c="noline")); add(wr, torus("wr_a", .055, .024, (0, 0, .24), X90, sGRY, c="noline", seg=24, rs=8), .005); add(wr, torus("wr_b", .045, .020, (0, 0, -.30), X90, sGRY, c="noline", seg=24, rs=8), .005)
add(PG, rod("sd_h", V((.45, -.05, .02)), V((.45, -.05, .26)), .035, sYEL, c="noline")); add(PG, rod("sd_b", V((.45, -.05, -.26)), V((.45, -.05, .04)), .013, sGRY, c="noline"))
# lamps
def pendant(n, x, y, z, m):
    e = _em(n); e.location = (x, y, z); add(e, lathe(n + "_s", [(0, .22), (.06, .22), (.10, .16), (.25, .02), (.27, -.05), (.24, -.05), (.20, .02), (0, .12)], m, "noline", 32, smooth=True), .009); add(e, T.ell(n + "_b", (.095,) * 3, (0, 0, -.04), BULB, c="noline", seg=18, rings=12), 0); add(e, rod(n + "_c", V((0, 0, .2)), V((0, 0, 3)), .011, CINK, c="noline"), 0); fuse(e); return e
LP = [pendant("lp0", -.82, .75, 2.72, sGRN), pendant("lp1", .90, .75, 3.02, sYEL)]
# the tail of an old car, seen from the side, sticks in from the left
CR = _em("car"); CR.location = (-.98, 1.05, .16); prof = [(0, .30), (.04, .62), (.13, .98), (.05, 1.04), (-.28, .90), (-.80, .80), (-1.05, .82), (-1.40, 1.25), (-2.4, 1.25), (-2.4, .20), (-.10, .20)]
bm = bmesh.new(); bm.faces.new([bm.verts.new((x, -.30, z)) for x, z in prof]); r_ = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:]); bmesh.ops.translate(bm, verts=[v for v in r_["geom"] if isinstance(v, bmesh.types.BMVert)], vec=(0, .60, 0)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.03, segments=3, affect="EDGES", profile=.5); add(CR, T.mesh_obj("cr_b", bm, sPNK, "noline", smooth=False), .009)
bm = bmesh.new(); bm.faces.new([bm.verts.new((x, -.325, z)) for x, z in ((-.02, .46), (-.02, .56), (-1.6, .70), (-2.4, .70), (-2.4, .46))]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.02); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); add(CR, T.mesh_obj("cr_s", bm, sCRE, "noline", smooth=False), .005)
add(CR, box("cr_bp", .14, .74, .13, (.05, 0, .28), sGRY, .04)); add(CR, lathe("cr_l", [(0, .16), (.03, .12), (.065, .03), (.07, 0), (0, 0)], T.flat("gr_tail", "#ff3a30"), "noline", 24, smooth=True)).location = (.05, -.20, .78); bpy.data.objects["cr_l"].rotation_euler = Y90
add(CR, torus("cr_lr", .075, .016, (.05, -.20, .78), Y90, sGRY, c="noline", seg=24, rs=8), .004)
for r, y, m in ((.27, -.30, sDRK), (.17, -.38, sCRE), (.09, -.39, sGRY)): add(CR, _cyl(f"cr_w{r}", r, .14, (-.62, y, .11), m, X90))
fuse(CR)
# tyres, tins and boxes on the right
TY = _em("tyres"); TY.location = (1.22, .95, 0)
for i in range(3): add(TY, torus(f"ty{i}", .23, .095, (.02 * (-1) ** i, 0, .095 + .19 * i), (0, 0, 0), sDRK, c="noline", seg=36, rs=14), .008)
add(TY, lathe("bk", [(0, .30), (.17, .30), (.19, .32), (.19, .28), (.15, 0), (0, 0)], sRED, "noline", 28)).location = (0, 0, .57); add(TY, rod("bk_r", V((.02, 0, .70)), V((.17, .02, 1.12)), .018, sWOD, c="noline")); add(TY, lathe("bk_t", [(0, .13), (.045, .10), (.05, 0), (0, 0)], sCRE, "noline", 16)).location = (.17, .02, 1.10); fuse(TY)
CX = _em("ctn"); CX.location = (-1.2, .20, 0); add(CX, box("ct0", .46, .42, .36, (0, 0, .18), TUBC, .01)); add(CX, box("ct1", .36, .34, .28, (.02, 0, .50), sWOD, .01)); add(CX, box("ct2", .10, .425, .365, (0, 0, .18), sCRE, .008), 0); fuse(CX)
fuse(BG)

# ================================================================ the machine: a home-made heated mangle. Feed from above and behind, sheet comes out at the front
HW, RR_ = .42, .17; ZN = .80             # half width of the rollers, their radius, height of the gap
MC = _em("mach"); FR = _em("frame"); FR.parent = MC
for s in (-1, 1):
    add(FR, box(f"mc_s{s}", .13, .50, 1.18, (s * (HW + .075), .02, .59), sRED, .035), .009); add(FR, box(f"mc_f{s}", .22, .64, .09, (s * (HW + .075), .02, .045), sDRK, .02))
    for z in (.98, .62): add(FR, _cyl(f"mc_b{s}{z}", .062, .05, (s * (HW + .075), -.25, z), sBRS, X90), .005)
    for z in (.20, .36, 1.11): add(FR, _cyl(f"mc_r{s}{z}", .020, .03, (s * (HW + .075), -.24, z), sGRY, X90), .003)
add(FR, box("mc_bd", HW * 2, .40, .38, (0, .06, .24), sRD2, .02))
add(FR, box("mc_pn", .74, .03, .24, (0, -.15, .24), sCRE, .012), .005)
for i in range(4): add(FR, _cyl(f"mc_lm{i}", .040, .03, (-.27 + .13 * i, -.172, .29), (LAMPS["red"], LAMPS["amber"], LAMPS["green"], LAMPS["amber"])[i], X90), .005)
for i in range(3): add(FR, box(f"mc_vt{i}", .34, .01, .018, (-.14, -.168, .21 - .036 * i), sDRK), 0)
add(FR, torus("mc_vw", .065, .016, (.25, -.20, .24), X90, sRED, c="noline", seg=24, rs=8), .005); add(FR, _cyl("mc_vh", .022, .07, (.25, -.18, .24), sBRS, X90), .004)
for a in (0, 1): add(FR, rod(f"mc_vs{a}", V((.25 - .06 * a, -.20, .24 - .06 * (1 - a))), V((.25 + .06 * a, -.20, .24 + .06 * (1 - a))), .010, sRED, c="noline"), 0)
add(FR, box("mc_br", HW * 2 + .05, .05, .07, (0, .24, 1.10), sBRS, .015))
# boiler with its steaming funnel, behind on the right
add(FR, lathe("bo", [(0, 1.18), (.10, 1.16), (.20, 1.06), (.23, .95), (.23, .12), (.20, .04), (0, .04)], sBRS, "noline", 36, smooth=True), .009).location = (.92, .78, 0)
for z in (.30, .85): add(FR, torus(f"bo_r{z}", .232, .018, (.92, .78, z), (0, 0, 0), sRD2, c="noline", seg=40, rs=8), .004)
PTS = [V((.92, .78, 1.10)), V((.92, .78, 1.72)), V((.80, .70, 1.84)), V((.78, .70, 2.02))]
for i, (a, b) in enumerate(zip(PTS, PTS[1:])): add(FR, rod(f"bo_p{i}", a, b, .055, sGRY, c="noline")); add(FR, T.ell(f"bo_j{i}", (.068,) * 3, tuple(b), sGRY, c="noline", seg=18, rings=12))
add(FR, lathe("fun", [(0, .02), (.055, 0), (.06, .10), (.20, .32), (.215, .32), (.21, .36), (.19, .36), (.05, .14), (0, .12)], sRED, "noline", 36, smooth=True), .008).location = (.78, .70, 2.0); FUN = V((.78, .70, 2.38))
for i, (a, b) in enumerate(((V((.70, .72, .66)), V((.52, .40, .66))), (V((.52, .40, .66)), V((.50, .24, .80))))): add(FR, rod(f"bo_q{i}", a, b, .035, sTEA, c="noline"))
fuse(FR)
RO = []
for n, z in (("top", ZN + RR_ + .012), ("bot", ZN - RR_ - .012)):
    e = _em("ro_" + n); e.parent = MC; e.location = (0, 0, z); add(e, _cyl("ro_c" + n, RR_, HW * 2 - .01, (0, 0, 0), sCRE, Y90)); RO.append(e)
    for i in range(8): a = math.tau * i / 8; add(e, box(f"ro_s{n}{i}", HW * 2 - .02, .018, .034, (0, (RR_ + .001) * math.cos(a), (RR_ + .001) * math.sin(a)), sORG, .004), 0).rotation_euler = (a, 0, 0)
    for s in (-1, 1): add(e, _cyl(f"ro_e{n}{s}", RR_ + .012, .035, (s * (HW - .022), 0, 0), sBRS, Y90), .005)
    fuse(e)
CK = _em("crank"); CK.parent = MC; CK.location = (-HW - .16, .0, ZN + .18); CR_R = .14
add(CK, _cyl("ck_h", .05, .05, (0, 0, 0), sBRS, Y90)); add(CK, rod("ck_a", V((-.03, 0, 0)), V((-.03, 0, CR_R)), .022, sGRY, c="noline")); add(CK, rod("ck_k", V((-.03, 0, CR_R)), V((-.15, 0, CR_R)), .028, sYEL, c="noline")); fuse(CK)
GA = _em("gauge"); GA.parent = MC; GA.location = (HW + .095, -.27, 1.02); add(GA, _cyl("ga_b", .135, .06, (0, .01, 0), sBRS, X90), .008); add(GA, _cyl("ga_f", .112, .01, (0, -.022, 0), T.flat("gr_dial", "#fff8e6"), X90), 0)
for i in range(7): a = DEG(-120 + 40 * i); add(GA, rod(f"ga_t{i}", V((math.sin(a) * .075, -.030, math.cos(a) * .075)), V((math.sin(a) * .100, -.030, math.cos(a) * .100)), .007, T.flat("gr_hot", "#ff3b30") if i > 4 else CINK, c="noline"), 0)
fuse(GA); ND = _em("needle"); ND.parent = GA; ND.location = (0, -.036, 0); add(ND, rod("nd", V((0, 0, -.02)), V((0, 0, .085)), .010, T.flat("gr_hot", "#ff3b30"), c="noline"), 0); add(ND, _cyl("nd_c", .018, .01, (0, 0, 0), CINK, X90), 0); fuse(ND)
# table in front
TBZ, TY0, TY1 = .70, -.24, -1.78; TB = _em("table"); add(TB, box("tb_t", .98, TY0 - TY1, .055, (0, (TY0 + TY1) / 2, TBZ - .0275), sWOD, .012), .008)
for s in (-1, 1):
    add(TB, box(f"tb_r{s}", .04, TY0 - TY1, .035, (s * .475, (TY0 + TY1) / 2, TBZ + .015), sWD2, .008))
    for y in (TY0 - .12, TY1 + .10): add(TB, box(f"tb_l{s}{y}", .07, .07, TBZ - .05, (s * .42, y, (TBZ - .05) / 2), sWD2, .01))
fuse(TB)
CRT = []
for s in (-1, 1): e = _em(f"crate{s}"); e.location = (s * .86, .10, 0); [add(e, box(f"ci{s}{i}", .46, .44, .066, (0, 0, .036 + .072 * i), (sWOD, sWD2)[i % 2], .008), .006) for i in range(3)]; fuse(e); CRT.append(e)
CZ = .22
# things on the floor in front: open toolbox, oil can, a roll of tape
TOOL = _em("tool"); q = _em("tl_a"); q.parent = TOOL; q.location = (-.46, -1.72, 0); q.rotation_euler = (0, 0, .25)
add(q, box("tl_b", .46, .22, .15, (0, 0, .085), sRED, .02)); add(q, box("tl_i", .40, .17, .02, (0, 0, .160), sDRK, .005), 0); add(q, rod("tl_h", V((-.20, 0, .27)), V((.20, 0, .27)), .018, sGRY, c="noline"))
for i in (-1, 1): add(q, rod(f"tl_u{i}", V((i * .20, 0, .15)), V((i * .20, 0, .27)), .014, sGRY, c="noline"), .005)
for i, (x, m) in enumerate(((-.11, sYEL), (.02, sGRY), (.13, sBLU))): add(q, rod(f"tl_t{i}", V((x, .02, .12)), V((x + .05, -.02, .24)), .020, m, c="noline"), .005)
q = _em("tl_c"); q.parent = TOOL; q.location = (.50, -1.66, 0); add(q, lathe("oc_a", [(0, .16), (.03, .15), (.085, .06), (.09, 0), (0, 0)], sGRN, "noline", 28, smooth=True)); add(q, rod("oc_s", V((0, 0, .14)), V((-.10, 0, .27)), .012, sGRY, c="noline"))
q = _em("tl_d"); q.parent = TOOL; q.location = (.20, -1.80, 0); add(q, lathe("tp", [(.055, 0), (.055, .06), (.10, .06), (.10, 0), (.055, 0)], sGRY, "noline", 32)); fuse(TOOL)

# ================================================================ curtains, rails, rings
class Curtain:
    NX, NY = 44, 40
    def __init__(s, name, mat, rings=6):
        nx, ny = s.NX, s.NY; u, v = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, ny + 1)); s.u, s.v = u.ravel(), v.ravel(); me = bpy.data.meshes.new(name)
        me.from_pydata([(0, 0, 0)] * len(s.u), [], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]); uv = me.uv_layers.new(); me.materials.append(mat)
        idx = np.empty(len(me.loops), int); me.loops.foreach_get("vertex_index", idx); uv.data.foreach_set("uv", np.stack([s.u[idx], s.v[idx]], 1).astype("f4").ravel()); me.shade_smooth(); s.o = bpy.data.objects.new(name, me); T.link(s.o, "world")
        s.ring = [torus(f"{name}_g{i}", .036, .008, (0, 0, 0), (0, math.pi / 2, .35), sBRS, c="noline", seg=20, rs=8) for i in range(rings)]; [_hull(o, .003, taper=0.0) for o in s.ring]; s.ru = [(i + .35) / (rings - .3) for i in range(rings)]
    def shape(s, fn): p = fn(s.u, s.v); s.o.data.vertices.foreach_set("co", np.stack([np.broadcast_to(q, s.u.shape) for q in p], 1).astype("f4").ravel()); s.o.data.update()
    def rings_(s, fn, up=.026):
        u = np.array(s.ru); p = fn(u, np.ones(len(u)))
        for o, x, y, z in zip(s.ring, *[np.broadcast_to(q, u.shape) for q in p]): o.location = (x, y, z + up)
    def show(s, on): s.o.hide_render = not on; [setattr(q, "hide_render", not on) for o in s.ring for q in (o, *o.children)]
CA, CB_ = Curtain("curA", DUCK), Curtain("curB", STRP)
RAIL = []
for i in (0, 1):
    e = _em(f"rail{i}"); add(e, rod(f"rl_r{i}", V((-.58, 0, 0)), V((.58, 0, 0)), .020, sGRY, c="noline")); [add(e, T.ell(f"rl_k{i}{s}", (.042,) * 3, (s * .59, 0, 0), sBRS, c="noline", seg=16, rings=10)) for s in (-1, 1)]; [add(e, rod(f"rl_c{i}{s}", V((s * .47, 0, 0)), V((s * .47, 0, 4)), .011, sWOD, c="noline"), .004) for s in (-1, 1)]; fuse(e); RAIL.append(e)
LC = 1.45
def path(pts, s):
    """points of a (y, z) line at arc lengths s"""
    p = np.array(pts, float); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); return np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])
def hang(i, f):
    """curtain i on its rail, lower part already in the rollers"""
    y0, z0 = rail_at(i, f); yg = (.10, .20)[i]; b = belly(f)
    def fn(u, v):
        t = (1 - v) * LC; L = [(y0, z0 - .06), (lerp(y0, yg, .75), lerp(z0, 1.05, .8)), (yg, .98), (.05, .84), (0, ZN), (-.02, ZN)]; y, z = path(L, t); k = np.clip((z - .95) / .35, 0, 1); h = z0 - 1.0; w = np.clip((z - 1.0) / max(h, .1), 0, 1)
        fold = .030 * np.sin(u * math.tau * 5.5 + i * 1.3 + .10 * math.sin(f * .3)) * k + .012 * np.sin(u * 9 + f * .22 + i) * k; bl = (-1, .35)[i] * b * np.sin(math.pi * u) ** .7 * np.sin(math.pi * np.clip(w * .9 + .1, 0, 1)) ** .8
        return (u - .5) * (.76 + .03 * np.cos(z * 5)) * (1 - .05 * abs(b) * 3), y + fold + bl, z + .008 * np.cos(u * math.tau * 5.5) * (v > .9)
    return fn
def fed(f): return ss((f - M_CRANK - 2) / 60) * .30 + .10 * ss((f - 246) / 100)          # how far the rails have come down
def rail_at(i, f): j = .006 * math.sin(f * 1.3 + i) * (f > M_CRANK); return (.30, .52)[i], (1.80, 2.22)[i] - fed(f) + j
def belly(f): return key(f, ((N_BELLY, 0), (N_JUMP - 1, .34), (N_JUMP + 8, .06), (N_JUMP + 14, 0))) * (1 + .12 * math.sin(f * 1.5))

# ================================================================ bubble sheets with an ink edge
class Sheet(Wrap):
    def __init__(s, name, **k):
        super().__init__(name, **k); n, m = 60, 60; e = .013; a = np.linspace(0, 1, n + 1); A = [(x, 0) for x in a] + [(1, x) for x in a[1:]] + [(1 - x, 1) for x in a[1:]] + [(0, 1 - x) for x in a[1:-1]]; A = np.array(A); s.ei = A; s.eo = A + np.sign(A - .5) * (np.abs(A - .5) > .4999) * np.array((e / s.w, e / s.h)); N = len(A)
        me = bpy.data.meshes.new(name + "_ed"); me.from_pydata([(0, 0, 0)] * (2 * N), [], [(i, (i + 1) % N, (i + 1) % N + N, i + N) for i in range(N)]); me.materials.append(CINK); o = bpy.data.objects.new(name + "_ed", me); T.link(o, "noline"); o.visible_shadow = False; s.ed = o; s.side = 1
    def shape(s, fn, side=1):
        super().shape(fn, side); P_ = [fn(q[:, 0], q[:, 1]) for q in (s.ei, s.eo)]; P_ = [q if isinstance(q, np.ndarray) else np.stack([np.broadcast_to(x, (len(s.ei),)) for x in q], 1) for q in P_]
        s.ed.data.vertices.foreach_set("co", np.concatenate(P_).astype("f4").ravel()); s.ed.data.update()
    def show(s, on): [setattr(o, "hide_render", not on) for o in (*s.objs, s.ed)]
BW = Sheet("bwA", w=.80, h=3.25, pitch=.132, r=.056); RND = np.random.default_rng(3).uniform(0, 1, len(BW.c)); BCV = np.array([c[1] for c in BW.c]) * BW.h; BCU = np.array([c[0] for c in BW.c])
OUTP = [(.02, .84), (0, ZN), (-.16, ZN), (-.24, ZN - .022), (-.34, TBZ + .035), (-.50, TBZ + .020), (-1.74, TBZ + .020), (-1.82, TBZ + .005), (-1.88, TBZ - .05), (-1.91, TBZ - .14), (-1.93, .12), (-1.97, .05), (-2.05, .025), (-3.6, .025)]
OUT2 = [(.02, .84), (0, ZN), (-.10, ZN), (-.17, ZN - .03), (-.205, ZN - .10), (-.215, .20), (-.215, 0)]
def outlen(f): return key(f, ((M_OUT - 4, .02), (N0 - 1, .34), (N_JUMP, .36), (N_JUMP + 14, .74), (N_SPLIT, .84), (N_POUR, .90))) if f < N_CUT else 1.02 + 1.60 * eo((f - N_POUR) / 46, 1.5) + .004 * max(0, f - N_POUR)
def pocket(f): return key(f, ((N_JUMP - 1, 0), (N_JUMP + 9, .50), (N_JUMP + 14, .40), (N_SPLIT - 7, .50), (N_SPLIT - 1, .62), (N_SPLIT + 4, .0)))
def sheet(f):
    L = outlen(f); B = pocket(f); wob = math.sin(f * .75); g = f - N_SPLIT
    sb = L - BCV; grow = np.clip((sb - .05) / .10, 0, 1); age = g - RND * 4 - np.abs(BCU - .5) * 3; sp = np.where(age > 0, 1 + .55 * np.exp(-np.maximum(age, 0) / 3.2) * np.cos(np.maximum(age, 0) * .8), 0) * np.clip(age / 2, 0, 1)
    BW.k[:] = np.where(sp * grow > .02, grow * np.maximum(sp, .02), -1.6)
    def fn(u, v):
        s = L - v * BW.h; y, z = path(OUTP if f >= N_CUT else OUT2, np.clip(s, -.02, 9) + .045); q = np.clip(s / max(L, .05), 0, 1); uu = np.clip(u + .10 * math.sin(f * .52) * np.sin(math.pi * u) * (B > .02), 0, 1)
        rr = ((uu - .5) / .5) ** 2 + ((np.clip(q, 0, 1) - .53) / .47) ** 2; dome = np.sqrt(np.clip(1 - rr * (1 - .04 * wob), 0, 1)) * .85 + .15 * np.sin(math.pi * uu) * np.sin(math.pi * q); z = z + B * dome * (.10 + .16 * wob * (1 - q)); y = y - B * dome * (1 + .16 * wob * np.cos(uu * math.pi * 2 + q * 2)); fat = 1 + (.36 + .10 * wob) * B * np.sin(math.pi * np.clip(q, 0, 1))
        d = np.clip(v * BW.h, 0, 9); live = min(1, max(0, (f - N_POUR) / 8)); on = np.clip((s - .3) / .3, 0, 1) * np.clip((y + 1.78) / .25, 0, 1)
        z = z + live * on * .045 * (1 + np.sin(s * 7.5 - f * .42)) * (.6 + .4 * np.cos(u * 3 + f * .1)); z = z + (.10 * np.exp(-d / .10)) * np.clip(L / .5, 0, 1) * np.clip((z - .25) / .35, 0, 1) * (f >= N_CUT)
        x = (u - .5) * BW.w * fat + .03 * live * np.sin(s * 2.6 - f * .11) * np.clip(s - .3, 0, 1); return x, y, z
    BW.shape(fn); on = N_JUMP + 1 <= f < N_SPLIT + 1; BW.o.data.materials[1] = FILM if on else FLAT_; GLM.hide_render = not on
    if on: p, q, r = (np.array(fn(np.array([a]), np.array([b]))).ravel() for a, b in ((.27, (L * .70) / BW.h), (.29, (L * .70) / BW.h), (.27, (L * .72) / BW.h))); n = V(np.cross(q - p, r - p)); n = -n if n.y > 0 else n; GLM.location = V(p) + n.normalized() * .012; GLM.rotation_euler = n.to_track_quat('Z', 'Y').to_euler(); GLM.scale = (.095 * min(1, B * 2.5), .045 * min(1, B * 2.5), 1)
GLM = _cyl('gleam_big', 1, .002, (0, 0, -9), GLINT); GLM.visible_shadow = False
SA = Sheet("bwB", w=1.62, h=1.35, pitch=.140, r=.060); SB = Sheet("bwC", w=4.9, h=.255, pitch=.120, r=.050)

# ================================================================ cast
AL, MA = al(), marc(); PF = puffs(9); PF2 = puffs(7)
for o in (*PF, *PF2): o.visible_shadow = False
POL = {"L": V((.45, .10, -.3)), "R": V((-.45, .10, -.3))}
PY = -.80; PX = .435
def present(f):
    """each man shows his own curtain, stretched between his hands"""
    for i, a in enumerate((AL, MA)):
        sx = (-1, 1)[i]; C.ARM_L = .24; nod = ss((f - S_NOD) / 6) * (1 - ss((f - S_UP + 2) / 6)); up = ss((f - S_UP) / 7) * (1 - .25 * ss((f - S_UP - 7) / 6)); w = math.sin(f * .16 + i * 2.2); a.at(sx * PX, PY, -sx * 5); show = bump(f, 113 + 8 * i, 9)
        hz = .90 + .025 * w + .06 * show + .10 * up; hw = .335 + .012 * math.sin(f * .16 + i); H = {s: W3(a, (q * hw, -.17, hz + .018 * q * w)) for s, q in (("L", 1), ("R", -1))}
        y, n = follow(a, V((-sx * PX, PY, 1.15))); hy = sx * .06 + .04 * w; yaw = lerp(hy, y * .62, nod)
        ex = ("grin" if i == 0 else "smile") if f < S_NOD - 2 else ("smug", "smile")[i] if f < S_UP else "laugh"
        a.pose(f, ex, armL=H["L"], armR=H["R"], look=lk_(yaw), head_yaw=yaw, head_nod=.10 * nod * math.sin((f - S_NOD) * .7) - .05 * up, head_tilt=.05 * w, bob=.012 * abs(w) + .035 * up + .02 * show, poles=POL)
        c = (CA, CB_)[i]; L, R = a.ch.hand_world("L"), a.ch.hand_world("R"); wv = f * .20 + i
        def fn(u, v, L=L, R=R, wv=wv, a=a):
            x = R.x + (L.x - R.x) * (u * 1.10 - .05); y = R.y + (L.y - R.y) * u; z = R.z + (L.z - R.z) * u; t = 1 - v; sag = -.045 * np.sin(math.pi * u); fd = np.sin(u * math.tau * 4 + .5) * (.012 + .020 * t); sw = .05 * t * np.sin(wv - t * 2.2)
            return x + sw * .6, y - .035 + fd - .03 * t + sw * .5, z - .012 + sag * (1 - .5 * t) - t * .80 + .010 * np.sin(u * math.tau * 4 + wv) * t
        c.shape(fn); c.rings_(fn, .022); c.show(True)
def rollangle(f): return max(0, f - M_CRANK) * .16 + .30 * max(0, f - N_POUR)
def crank_ang(f): t = max(0, f - M_CRANK); return .9 + t * .23 if f < N_BELLY + 2 else .9 + (N_BELLY + 2 - M_CRANK) * .23 + .05 * math.sin(f * 1.1) * (f < N_SPLIT) + .30 * max(0, min(f, N_LOOK) - N_POUR + 3) * 1.0
def machine(f):
    a = crank_ang(f); CK.rotation_euler = (a, 0, 0); run_ = f >= M_CRANK
    lift = .075 * ss((f - N_JUMP + 2) / 5) * (1 - ss((f - N_SPLIT - 2) / 6)) * (1 + .3 * math.sin(f * 1.9)) + (.012 * abs(math.sin(f * 1.1)) if f > N_POUR and f < N_LOOK else 0)
    ra = crank_ang(f) * .8; RO[0].location.z = ZN + RR_ + .012 + lift; RO[0].rotation_euler = (ra, 0, 0); RO[1].rotation_euler = (-ra, 0, 0)
    pan = ss((f - N_BELLY) / 6) * (1 - ss((f - N_SPLIT - 6) / 8)); sh = (.006 if run_ else 0) + .010 * pan; MC.location = (sh * math.sin(f * 2.3), 0, 0); MC.rotation_euler = (0, sh * .6 * math.sin(f * 1.7), 0)
    ND.rotation_euler = (0, DEG(key(f, ((M_CRANK, -110), (N0, -20), (N_BELLY + 14, 112), (N_SPLIT, 122), (N_SPLIT + 12, 10))) + (5 + 7 * pan) * math.sin(f * 1.5) * run_), 0); k = 1 + .10 * pan * abs(math.sin(f * .5)); GA.scale = (k, k, k)
    for i in (0, 1):
        y, z = rail_at(i, f); RAIL[i].location = (0, y, z); fn = hang(i, f); c = (CA, CB_)[i]; c.shape(fn); y0 = y
        for o, u in zip(c.ring, c.ru): o.location = ((u - .5) * .76, y0, z - .022)
        c.show(True)
def grip(): bpy.context.view_layer.update(); return CK.matrix_world @ V((-.10, 0, CR_R))
def steam(f):
    per = 13; c0 = max(1.0, 1.35 * ss((f - N_BELLY) / 6) * (1 - ss((f - N_SPLIT - 10) / 10)))
    for i, o in enumerate((*PF2,)):
        t = f + i * per * 5 / 7; n = int(t // (per * 5)); u = (t % (per * 5)) / (per * 5); r = random.Random(i * 31 + n); k = .16 * c0 * min(1, u * 5) * (1 - u) ** .7
        o.location = FUN + V((.10 * math.sin(u * 5 + i) + .16 * u * r.uniform(-1, .6), -.05, 1.15 * u)); o.scale = (k,) * 3; o.rotation_euler = (0, .4 * math.sin(i + u * 2), 0)
def feeders(f):
    """al turns the crank, marc guides the rail; later both watch the sheet"""
    lens = V(cam.matrix_world.translation); j = ss((f - N_JUMP) / 4) * (1 - ss((f - N_JUMP - 14) / 10)); sp = bump(f, N_SPLIT + 5, 9); look = ss((f - N_LOOK) / 6); pok = ss((f - N_POUR - 14) / 8) * (1 - ss((f - N_LOOK - 4) / 8))
    pk = V((0, -.55, .72)) if f < N_CUT else V((0, -.6, .8)); sheetp = V((0, -.9, .75))
    # --- al
    a = AL; a.at(-.86, .10, 14, CZ); C.ARM_L = .235; g = grip(); w = math.sin(crank_ang(f)); tgt = V((-.2, .2, 1.6)) if f < M_CRANK + 6 else V((0, -.2, 1.0)) if f < N0 else V((0, .0, 1.35)) if f < N_JUMP else pk if f < N_POUR + 4 else sheetp
    y, n = follow(a, tgt, .8); y2, n2 = follow(a, V((.8, -.25, 1.42)), .8); y, n = lerp(y, y2, look), lerp(n, n2 + .04, look); vis_ = V((0, -.6, 0))
    back = W3(a, (.31, -.10, 1.24)); hl = g if f < N_SPLIT + 1 or f >= N_POUR - 1 else g; off = ss((f - N_SPLIT + 1) / 3) * (1 - ss((f - N_POUR + 5) / 4)); hl = g.lerp(W3(a, (.24, -.22, 1.02)), off)
    if f > N_LOOK + 1: hl = grip()
    hr = W3(a, (-.23, -.08, .62 + .02 * w)).lerp(W3(a, (-.29, -.10, 1.10 + .03 * math.sin(f * 1.2))), max(j, sp)); hr = hr.lerp(W3(a, (-.27, -.16, 1.18)), look)      # scratches his head
    if look > .5: hr = hr + V((0, 0, .02 * math.sin(f * 1.3)))
    ex = "smile" if f < M_CRANK else ("grin" if f < N0 else "skeptical" if f < N_BELLY + 3 else "worried" if f < N_JUMP else "nervous" if f < N_SPLIT else "shock" if f < N_POUR + 12 else "gr_awe" if f < N_LOOK else "confused")
    a.pose(f, ex, armL=hl, armR=hr, look=lk_(y), nb=ex == "gr_awe", head_yaw=y, head_nod=n, lean=.05 - .10 * j - .10 * sp, bob=.015 * w * (f < N0 or f > N_POUR) + .02 * sp + .006 * j * math.sin(f * 2), head_tilt=.10 * look + .03 * math.sin(f * .1), poles=POL)
    # --- marc
    a = MA; a.at(.86, .10, -14, CZ); C.ARM_L = .30; ry, rz = rail_at(0, f); rg = V((.545, ry, rz + .0)); y, n = follow(a, V((.2, .2, 1.6)) if f < M_CRANK + 4 else V((0, -.2, 1.0)) if f < N0 else V((0, .0, 1.35)) if f < N_JUMP else pk if f < N_POUR + 4 else sheetp, .8); y2, n2 = follow(a, V((-.8, -.25, 1.42)), .8); y, n = lerp(y, y2, look), lerp(n, n2 + .04, look)
    rel = ss((f - N_JUMP) / 4); hr = rg.lerp(W3(a, (-.30, -.10, 1.06 + .03 * math.sin(f * 1.3))), rel); rest = W3(a, (-.19, -.22, .84)); hr = hr.lerp(rest, ss((f - N_JUMP - 16) / 9) * (1 - sp)); hr = hr.lerp(W3(a, (-.24, -.27, .70)), pok)
    hl = W3(a, (.23, -.08, .62)).lerp(W3(a, (.30, -.10, 1.08)), max(j, sp)); hl = hl.lerp(W3(a, (.24, -.10, .98)), look); hr = hr.lerp(W3(a, (-.24, -.12, .98)), look)      # shrug
    ex = "neutral" if f < M_CRANK + 8 else ("smug" if f < N0 else "confused" if f < N_JUMP else "shock" if f < N_JUMP + 14 else "worried" if f < N_SPLIT else "shock" if f < N_POUR + 6 else "gr_awe" if f < N_LOOK else "skeptical")
    a.pose(f, ex, armL=hl, armR=hr, look=lk_(y), nb=ex == "gr_awe", head_yaw=y, head_nod=n, lean=.03 - .12 * j - .10 * sp, bob=.02 * sp + .02 * look * (1 - ss((f - N_LOOK - 9) / 5)), head_tilt=-.10 * look + .03 * math.sin(f * .1 + 2), poles=POL)
def triumph(f):
    """arms up, tangled in the thing"""
    u = eo((f - P_UP) / 7, 3) if f >= P_UP else 0; d = f - P_UP - 7; hop = .16 * math.sin(math.pi * max(0, min(1, (f - P_UP) / 9))); sq = bump(f, P_UP - 1, 3) + .8 * bump(f, P_UP + 11, 3); beat = (f - P_UP - 12) * .42; nod = ss((f - P_NOD) / 6); G = []
    for i, a in enumerate((AL, MA)):
        sx = (-1, 1)[i]; w = math.sin(beat + i * .5) * ss((f - P_UP - 12) / 6); a.at(sx * .415 + .012 * w, PY, 0, hop); C.ARM_L = .33
        out = V((sx * .74, PY + .07, 1.555 + .03 * w + hop)); inn = V((sx * .105, PY + .07, 1.555 + .03 * w + hop)); lo = V((sx * .70, PY + .10, .84)); li = V((sx * .16, PY + .10, .84)); go, gi = lo.lerp(out, u), li.lerp(inn, u); go.x += sx * .06 * math.sin(math.pi * u); G.append((go, gi)); hl, hr = (gi, go) if i == 0 else (go, gi)
        y, n = follow(a, V((-sx * .42, PY, 1.15 + hop))); yaw = lerp(-sx * .25 * (1 - u), y * .62, nod); ex = ("confused", "skeptical")[i] if f < P_UP else ("laugh", "grin")[i] if f < P_NOD else ("grin", "laugh")[i]
        a.pose(f, ex, armL=hl, armR=hr, look=lk_(yaw), nb=True, bob=-.05 * sq + .01 * w, squash=1 - .06 * sq, head_yaw=yaw, head_nod=-.08 * u * (1 - nod) + .10 * nod * math.sin((f - P_NOD) * .75 + i), head_tilt=.07 * w * (1 if i else -1), breathe=False, poles={"L": V((.5, .15, -.05)), "R": V((-.5, .15, -.05))})
    X_ = [G[0][0], G[0][1], G[1][1], G[1][0]]; ux = [.035, .43, .57, .965]
    def big(p, v):                    # held up by four hands, hangs behind them
        t = 1 - v; x = np.interp(p, [0, *ux, 1], [X_[0].x - .055, *[q.x for q in X_], X_[3].x + .055]); z = np.interp(p, [0, *ux, 1], [X_[0].z, *[q.z for q in X_], X_[3].z]); sag = -.05 * (np.sin(math.pi * np.clip((p - ux[0]) / (ux[1] - ux[0]), 0, 1)) + np.sin(math.pi * np.clip((p - ux[2]) / (ux[3] - ux[2]), 0, 1))); H_ = min(SA.h, X_[0].z - .10)
        lag = .06 * math.sin(f * .3) * t; drop = t * SA.h; zz = z + .03 + sag * (1 - t) - np.minimum(drop, np.maximum(z - .04, .1)); over = np.maximum(0, drop - np.maximum(z - .04, .1)); return x * (1 - .04 * t) + lag, PY + .12 + .20 * np.minimum(1, t * 3) + .02 * np.sin(p * 14 + f * .1) + over, zz
    SA.shape(big); SA.show(True); rise = .5 * hop
    A = np.linspace(-3.5, 9.6, 400); q_ = (A + 3.5) / 13.1; c = np.sin(A); s_ = -np.cos(A); X0 = (.62 + .06 * q_) * np.sign(c) * np.abs(c) ** .8; Y0 = PY - .01 + (.215 + .06 * q_) * np.sign(s_) * np.abs(s_) ** .6; Z0 = .47 + .38 * q_ + .045 * np.sin(A * 1.5 + 1) + hop * .9 - .03 * sq; D = np.concatenate([[0], np.cumsum(np.hypot(np.diff(X0), np.diff(Y0)))]); D /= D[-1]
    def tangle(p, v): return np.interp(p, D, X0), np.interp(p, D, Y0), np.interp(p, D, Z0) + (v - .5) * SB.h + .010 * np.sin(p * 60 + f * .3)
    SB.shape(tangle); SB.show(True)
SHARED = [MC, *CRT]
KICKS += [(N_JUMP, .5), (N_SPLIT, .5), (P_UP + 10, .5)]
def anim(f):
    fa = lambda: V((0, PY - .1, 1.1)); fb = lambda: V((0, -.1, 1.2)); fc = lambda: V((0, -.6, 1.0))
    cams(f, [(F0, 0, M0 - 1, (.16, -4.85, 1.62), (.02, PY, 1.24), 45, (-.02, -4.62, 1.56), (0, PY, 1.17), 45, .7, 2.8, fa, .1),
             (M0, 0, N_CUT - 1, (.24, -4.95, 1.78), (.02, 0, 1.26), 45, (.01, -4.74, 1.62), (.01, 0, 1.10), 45.8, -.7, 2.8, fb, .05),
             (N_CUT, 0, P0 - 1, (-.10, -4.80, 2.42), (0, 0, 1.08), 45.5, (.04, -4.66, 2.36), (0, -.10, 1.00), 46.5, .6, 4.0, fc, .1),
             (P0, 0, F1, (-.08, -4.80, 1.62), (0, PY, .99), 45, (.04, -4.56, 1.58), (0, PY, 1.0), 45, -.6, 2.8, fa, .3)])
    s1, s4 = f < M0, f >= P0; mid = not s1 and not s4; MC.location = (0, 0, 0); MC.rotation_euler = (0, 0, 0)
    park([TB], f < N_CUT or s4); park(CRT, not mid); park(RAIL, not mid); park([CX], mid)
    if s1: present(f)
    elif mid: machine(f); feeders(f)
    else: CA.show(False); CB_.show(False); triumph(f)
    GLM.hide_render = True; park([TOOL], f >= N_CUT and mid)
    BW.show(mid and f >= M_OUT - 4)
    if mid and f >= M_OUT - 4: sheet(f)
    if not s4: SA.show(False); SB.show(False)
    steam(f)
    if mid and N_JUMP - 2 < f < N_CUT: c0 = N_SPLIT + 1 if f >= N_SPLIT else N_JUMP; pose_puffs(PF, V((0, -.62, .62)) if f >= N_SPLIT else V((0, -.35, .80)), .55 if f >= N_SPLIT else .30, (f - c0 + 1) / 13, .06)
    else: pose_puffs(PF, (0, 0, -9), 1, 0)
    for o in PF: o.rotation_euler.z = 0
    for i, e in enumerate(LP): e.rotation_euler = (.02 * math.sin(f * .06 + i), .025 * math.sin(f * .05 + i * 2), 0)
    if os.environ.get("COUNT"): print("POLYS", f, sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH" and not o.hide_render), flush=True)
if __name__ == "__main__": run(anim, soft={CA.o, CB_.o, *BW.objs, *SA.objs, *SB.objs, BW.ed, SA.ed, SB.ed})
