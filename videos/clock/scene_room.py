# "Why do clocks turn clockwise?" - the clock shop. Part A = the opening (the hand will not go backwards), part B = the ending (the clock is caught pretending to be a stick).
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl
import char3d as C
from char3d import FACES
from PIL import Image, ImageDraw
import common as CM
_font = bpy.data.fonts.load(os.path.join(HERE, "..", "barberpole", "assets", "Nunito-Black.ttf"))
def _glyph(name, txt, size, mat, depth=.012):
    """the numbers of common.glyph in a font whose 1 has a flag, so it cannot be taken for a minute mark"""
    cu = bpy.data.curves.new(name + "_c", "FONT"); cu.body = txt; cu.font = _font; cu.size = size * 1.24; cu.extrude = depth / 2; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.resolution_u = 4
    t = bpy.data.objects.new(name + "_t", cu); bpy.context.scene.collection.objects.link(t); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]; cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    for v in bm.verts: v.co = V((v.co.x - cx, -v.co.z, v.co.y - cy))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, "noline", smooth=False)
CM.glyph = _glyph

# ================================================================ timing (TIMING.md)
A0, A1 = 0, 140                     # part A (on screen 0-136)
A_PUSH = 14                         # little push on the hand ("clocks")
A_WHIRL, A_WEND = 45, 67            # "this way": every hand in the shop whirls clockwise
A_JUMP, A_GRAB = 62, 69             # "never": he hangs on the hand
A_HEAVE = (76, 83, 89)              # "other way": three heaves
A_FLICK, A_LET = 94, 99             # the hand has had enough
A_LAND = 108
A_DIM, A_SHAD = 110, 119            # light drops, the shadow stretches: "shadow"
A_TURN = 118                        # he turns to it
B0, B1 = 1118, 1259                 # part B (on screen 1122-1259)
B_TAP1, B_TAP2 = 1134, 1140         # raps on the dial with his stick: "clock"
B_IDEA = 1145                       # looks at the stick ("not just")
B_PLANT = 1162                      # stick into the bowl ("telling")
B_LIGHT = 1170                      # light swings, both shadows shoot out ("time")
B_SWEEP = 1182                      # hand and shadow go round together, "still pretending to be a stick"
B_SHRUG = 1212                      # shrug to camera ("to be a")
B_STIFF = 1230                      # stands to attention like a stick himself ("stick")
B_CAUGHT = 1246                     # the hands twitch, the cuckoo looks out
DEG = math.radians

# ================================================================ faces and textures of this file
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
    sx = .10 * lk + .02
    for s in (-1, 1):
        x, y = s * .26 + sx, -.05
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x, y, .195, .205, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x + .055 * lk, y - .055, .085, .095); F.ell(d, x + .055 * lk - .028, y - .088, .028, .030, fill=F.WHITE)
        F.brow(d, x, -.41, s, 0, 0, .05)
    F.open_mouth(im, .13 * lk + .03, .32, .10, .085)
def _strain(im, d, b, lk):
    for s in (-1, 1):
        x = s * .27 + .02; F.stroke(d, [(x + s * .13, -.12), (x - s * .10, -.01), (x + s * .13, .09)], .078, taper=.5); F.stroke(d, [(x - s * .13, -.20), (x + s * .15, -.31)], F.BW, taper=.5)
    x0, x1, y0, y1 = -.17, .23, .27, .45; a, c = F.P(x0, y0), F.P(x1, y1); d.rounded_rectangle((*a, *c), F.U(.07), fill=F.WHITE, outline=F.INK, width=int(F.U(.05)))
    d.line((*F.P(x0, .36), *F.P(x1, .36)), fill=F.INK, width=int(F.U(.028)))
    for i in range(1, 4): x = lerp(x0, x1, i / 4); d.line((*F.P(x, y0), *F.P(x, y1)), fill=F.INK, width=int(F.U(.028)))
def _stiff(im, d, b, lk):
    """not breathing, hoping nobody notices"""
    for s in (-1, 1):
        x, y = s * .265 + .02, -.03
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x, y, .20, .21, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x + .085 * lk, y, .075, .085); F.ell(d, x + .085 * lk - .024, y - .030, .026, .028, fill=F.WHITE)
        F.brow(d, x, -.40, s, 0, 0, .04)
    F.stroke(d, [(-.05, .37), (.02, .345), (.09, .37)], F.MW, taper=.5)
for n_, g_ in (("ck_stiff", _stiff), ("ck_dizzy", _dizzy), ("ck_awe", _awe), ("ck_strain", _strain)): _face(n_, g_)
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
def _paper(im, d, k):
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#2fa7a6")
    for i in range(4): d.rectangle((i * S / 4, 0, i * S / 4 + S / 8, S), fill="#38b5b0")
    for i in range(4):
        for j in range(4):
            x, y, r = (i + .25) * S / 4, (j + .25 + .5 * (i % 2)) * S / 4, S * .020; d.polygon([(x, y - r * 1.7), (x + r, y), (x, y + r * 1.7), (x - r, y)], fill="#8fe0cf")
def _rug(im, d, k):
    S = im.size[0]; c = S / 2
    for col, q in (("#c8374a", 1), ("#ffd05a", .90), ("#e8505a", .84), ("#ffe9bd", .60), ("#f0a63c", .54)): r = c * q; d.ellipse((c - r, c - r, c + r, c + r), fill=col, outline="#5a2438", width=3 * k)
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
WALL = tx("ck_paper", (512, 512), _paper); 
DEEP = (.33, .30, .60)               # deeper shade where the shadows have to tell the story
_tm = T.SHADE["term"]; T.SHADE["term"] = .025             # the floor stays lit under very low light, so long shadows show on it
FLOOR = T.toon("ck_floor", "#ffffff", shadow=DEEP, soft=.03, tex=P.planks("ck_floor", "#eaa75c", "#a05c34", 5, vertical=False, size=1024, joints=True))
RUG = tx("ck_rug", (512, 512), _rug, shadow=(.40, .34, .62), soft=.03); T.SHADE["term"] = _tm
WAL = T.toon("ck_walnut", "#ffffff", tex=P.planks("ck_walnut", "#a85a34", "#5a2a1c", 3, size=512, nails=False)); HON = T.toon("ck_honey", "#ffffff", tex=P.planks("ck_honey", "#e09a4a", "#8a4e28", 3, size=512, nails=False))
BUT = T.toon("ck_but", "#ffd59c", shadow=DEEP); WHT = T.toon("ck_wht", "#fff3e0", shadow=(.38, .36, .66)); RED = tc("#e8404c"); YEL = tc("#ffc42e"); PUR = tc("#7d55c9"); GRN = tc("#4fae58"); PNK = tc("#ff7fa6"); BLU = tc("#3f86e6"); DRK = tc("#3a3050"); MET = T.toon("ck_met", "#c6d0e2", gloss=.6); ORG = tc("#ff8a3c")
def sf(n, c, **k): return soft("ck_" + n, c, shade=(.62, .54, .74), lo=0., hi=1.2, **k)
sRED, sYEL, sPUR, sGRN, sBLU, sPNK, sWHT, sTEA = sf("r", "#e8404c", gloss=.4), sf("y", "#ffc42e", gloss=.4), sf("p", "#7d55c9", gloss=.4), sf("g", "#4fae58", gloss=.4), sf("b", "#3f86e6", gloss=.4), sf("k", "#ff7fa6", gloss=.4), sf("w", "#fff3e0"), sf("t", "#1fb0a4", gloss=.4)

# ================================================================ small tools
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, ks):
    if f <= ks[0][0]: return ks[0][1].copy() if isinstance(ks[0][1], V) else ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: u = ss((f - a) / (b - a)); return p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u)
    return ks[-1][1].copy() if isinstance(ks[-1][1], V) else ks[-1][1]
def kids(o, out, skip):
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

# ================================================================ the shop (kid's side faces -y, the camera looks toward +y)
YB = 1.15
f_ = T.box("floor", (7, 7, .1), (0, YB - 3.5, -.05), FLOOR); T.uv_box(f_, 1.6); f_.visible_shadow = False
w_ = T.box("bwall", (7, .15, 4.6), (0, YB + .075, 2.3), WALL); T.uv_box(w_, .95)
T.box("wsc", (7, .03, .92), (0, YB - .015, .46), BUT); T.box("wsr", (7, .08, .07), (0, YB - .04, .95), WHT); T.box("wsk", (7, .06, .15), (0, YB - .03, .075), WHT)
for i in range(9): T.box(f"wsp{i}", (.035, .045, .76), (-2.2 + .55 * i, YB - .022, .53), WHT)
r_ = T.cyl("rug", .92, .02, (.10, -.30, .010), RUG, seg=72); uvplane(r_)

CLOCKS = []                         # (dial, hours at rest, tick phase)
PEND = []                           # (empty, amplitude, period, phase)
def dial(name, r, loc, h, numbers=None, rim=BRS, face=CREAM, root=None, hand=CINK, yaw=0):
    d = Dial(name, r, numbers, rim=rim, face=face, hand=hand, depth=.05); fuse(d.root, (d.hh, d.mh)); d.root.location = loc
    if root: d.root.parent = root
    CLOCKS.append((d, h, len(CLOCKS) * 5 % 15)); return d
def pendulum(name, root, loc, L, r, amp, per, mat=BRS):
    e = _em(name); e.parent = root; e.location = loc; q = box(name + "_r", .014, .010, L, (0, 0, -L / 2), mat); b = _cyl(name + "_b", r, .022, (0, -.004, -L), mat, (math.pi / 2, 0, 0))
    for o in (q, b): o.parent = e; _hull(o, .005, taper=0.0)
    PEND.append((e, amp, per, len(PEND) * 1.7)); return e
def roof(root, name, w, h, d, z, mat, over=.05, th=.035):
    a = math.atan2(h, w / 2); L = math.hypot(w / 2, h) + over
    for s in (-1, 1): o = pbox(root, f"{name}{s}", (L, d, th), (s * (w / 4 + over * .3), 0, z + h / 2 - over * .15), mat, (0, s * a, 0))
def gable(root, name, w, h, d, z, mat):
    bm = bmesh.new(); P_ = [(-w / 2, z), (w / 2, z), (0, z + h)]; A = [bm.verts.new((x, -d / 2, q)) for x, q in P_]; B_ = [bm.verts.new((x, d / 2, q)) for x, q in P_]; bm.faces.new(A); bm.faces.new(B_[::-1])
    for i in range(3): bm.faces.new((A[i], B_[i], B_[(i + 1) % 3], A[(i + 1) % 3]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "world", smooth=False); T.uv_box(o, .5); o.parent = root; return o

# --- the huge clock
CZ, R0 = 2.42, .92
BIG = Dial("big", R0, "arabic", depth=.10); fuse(BIG.root, (BIG.hh, BIG.mh)); DY = YB - .105; BIG.root.location = (0, DY, CZ); BL = BIG.L["mh"]
_hull(BIG.hh, .008, taper=0.0); _hull(BIG.mh, .008, taper=0.0)
HY = DY - .050                      # depth of the minute hand
def on_hand(a, r, dy=0.0): return V((math.sin(a) * r, HY - .012 + dy, CZ + math.cos(a) * r))
HSH = bpy.data.objects.new("hsh", BIG.mh.data.copy()); T.link(HSH, "noline"); HSH.data.materials.clear(); HSH.data.materials.append(T.flat("ck_hsh", "#706bbd", 1.0)); HSH.parent = BIG.root; HSH.visible_shadow = False      # the hand's own long shadow on the face (part B)
def hand_shadow(a, k):
    HSH.hide_render = k <= .01; HSH.location = (.012, -.022, -.016); HSH.rotation_euler = (0, a, 0); HSH.scale = (1.7, .3, lerp(.6, 1.27, k))

# --- cuckoo clock, left
CK = _em("cuckoo"); CK.location = (-1.00, YB - .10, 1.60)
pbox(CK, "ck_bd", (.36, .18, .36), (0, 0, 0), WAL); gable(CK, "ck_gb", .36, .20, .17, .18, WAL); roof(CK, "ck_rf", .46, .24, .26, .165, GRN); pbox(CK, "ck_ld", (.44, .22, .035), (0, -.01, -.195), HON)
dial("ckd", .115, (0, -.115, -.02), 8.3, rim=sYEL, root=CK)
for s in (-1, 1):
    for q in range(3): o = T.ell(f"ck_lf{s}{q}", (.030, .014, .062), (s * (.165 + .012 * q), -.10, -.14 + .115 * q), sGRN, c="noline", seg=14, rings=10); o.rotation_euler = (0, s * .5, 0); o.parent = CK; _hull(o, .005, taper=0.0)
o = _cyl("ck_hole", .052, .012, (0, -.090, .215), DRK, (math.pi / 2, 0, 0)); o.parent = CK
BIRD = _em("bird"); BIRD.parent = CK
for o, ol in ((T.ell("bd_b", (.036, .050, .036), (0, 0, 0), sYEL, c="noline", seg=20, rings=12), .005), (T.ell("bd_h", (.030, .030, .030), (0, -.045, .028), sYEL, c="noline", seg=20, rings=12), .005), (T.cyl("bd_k", .014, .034, (0, -.090, .026), sRED, c="noline", seg=12, r2=.002, rot=(math.pi / 2, 0, 0)), .003),
              (T.ell("bd_e1", (.006,) * 3, (.017, -.068, .040), CINK, c="noline", seg=8, rings=6), 0), (T.ell("bd_e2", (.006,) * 3, (-.017, -.068, .040), CINK, c="noline", seg=8, rings=6), 0)): o.parent = BIRD; _hull(o, ol, taper=0.0) if ol else None
def cuckoo(k): BIRD.location = (0, -.050 - .135 * k, .215); [setattr(o, "hide_render", k < .03) for o in kids(BIRD, [], ())]
pendulum("ck_pe", CK, (0, .02, -.20), .24, .038, .28, 24)
for i, (x, L) in enumerate(((-.09, .34), (.10, .24))):
    q = rod(f"ck_ch{i}", V((x, -.02, -.2)), V((x, -.02, -.2 - L)), .005, BRS, c="noline"); q.parent = CK; o = T.ell(f"ck_co{i}", (.026, .026, .055), (x, -.02, -.24 - L), OAK, c="noline", seg=16, rings=10); o.parent = CK; _hull(o, .005, taper=0.0)
# --- grandfather clock, right
GF = _em("gf"); GF.location = (1.04, YB - .19, 0)
pbox(GF, "gf_b", (.44, .34, .30), (0, 0, .15), WAL); pbox(GF, "gf_t", (.34, .28, .82), (0, 0, .70), WAL); pbox(GF, "gf_h", (.42, .32, .44), (0, 0, 1.31), WAL); gable(GF, "gf_g", .42, .14, .30, 1.53, HON); roof(GF, "gf_r", .50, .17, .36, 1.52, RED)
pbox(GF, "gf_l1", (.48, .37, .04), (0, 0, .31), HON); pbox(GF, "gf_l2", (.46, .35, .04), (0, 0, 1.09), HON); pbox(GF, "gf_w", (.22, .02, .62), (0, -.142, .71), DRK)
for i, (sz, l) in enumerate((((.27, .03, .03), (0, -.15, 1.03)), ((.27, .03, .03), (0, -.15, .39)), ((.03, .03, .66), (-.12, -.15, .71)), ((.03, .03, .66), (.12, -.15, .71)))): pbox(GF, f"gf_f{i}", sz, l, HON)
dial("gfd", .165, (0, -.19, 1.31), 2.6, "roman", root=GF); pendulum("gf_p", GF, (0, -.165, 1.00), .46, .062, .13, 36)
# --- sunburst clock, top left; school clock, top right
SB = _em("sunb"); SB.location = (-.97, YB - .05, 3.34)
for i in range(16):
    a = math.tau * i / 16; L = .30 if i % 2 == 0 else .235; bm = bmesh.new(); bm.faces.new([bm.verts.new((x, 0, z)) for x, z in ((-.030, .10), (.030, .10), (0, L))]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.018); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"sb{i}", bm, sYEL if i % 2 == 0 else sRED, "noline", smooth=False); o.rotation_euler = (0, a, 0); o.parent = SB; _hull(o, .007, taper=0.0)
fuse(SB); dial("sbd", .145, (0, -.045, 0), 5.2, rim=sRED, root=SB)
SC = _em("school"); SC.location = (.98, YB - .07, 3.36); o = T.cyl("sc_o", .245, .10, (0, 0, 0), WAL, seg=8, rot=(math.pi / 2, 0, 0)); o.rotation_euler = (math.pi / 2, DEG(22.5), 0); o.parent = SC
for p in o.data.polygons: p.use_smooth = False
pbox(SC, "sc_b", (.24, .10, .26), (0, .0, -.31), WAL); pbox(SC, "sc_g", (.17, .012, .17), (0, -.052, -.32), DRK); dial("scd", .175, (0, -.09, 0), 11.4, "arabic", root=SC); pendulum("sc_p", SC, (0, -.066, -.20), .13, .034, .32, 20)
# --- little round ones everywhere
for i, (x, z, r, h, rim, face) in enumerate(((-.60, 1.215, .115, 9.7, sBLU, CREAM), (-.27, 1.165, .090, 4.1, sPNK, CREAM), (.05, 1.18, .105, 6.8, sYEL, CREAM), (.36, 1.165, .085, 1.4, sGRN, CREAM), (.66, 1.24, .115, 10.6, sPUR, CREAM), (-1.42, 2.55, .19, 3.3, sRED, CREAM), (1.42, 2.55, .19, 7.2, sBLU, CREAM), (-1.18, 2.78, .095, 7.9, sGRN, CREAM), (1.19, 2.80, .095, 0.7, sPNK, CREAM), (-1.13, 2.06, .10, 1.9, sPUR, CREAM), (1.17, 2.12, .11, 8.8, sYEL, CREAM), (0, 3.62, .13, 4.4, sTEA, CREAM), (-.45, 3.60, .10, 2.2, sPNK, CREAM), (.47, 3.60, .10, 9.1, sBLU, CREAM), (-1.5, 1.5, .16, 9.9, sTEA, CREAM), (1.55, 1.6, .16, 5.5, sRED, CREAM))):
    dial(f"rw{i}", r, (x, YB - .06, z), h, "arabic" if r > .11 else None, rim, face)
# --- alarm clocks: chest on the left, crate in front right
def alarm(name, x, y, z, r, mat, h, yaw=0.0):
    e = _em(name); e.location = (x, y, z + r * 1.18); e.rotation_euler = (0, 0, yaw); L = [_cyl(name + "_c", r * 1.0, r * .7, (0, r * .30, 0), mat, (math.pi / 2, 0, 0))]
    for s in (-1, 1): L.append(rod(f"{name}_f{s}", V((s * r * .55, .1 * r, -r * .75)), V((s * r * .85, .1 * r, -r * 1.15)), r * .09, mat, c="noline")); b = T.ell(f"{name}_b{s}", (r * .40, r * .40, r * .30), (s * r * .58, r * .25, r * 1.08), BRS, c="noline", seg=18, rings=12); b.rotation_euler = (0, s * .5, 0); L.append(b)
    L.append(torus(name + "_h", r * .32, r * .05, (0, r * .25, r * 1.36), (math.pi / 2, 0, 0), BRS, c="noline", seg=20, rs=8))
    for o in L: o.parent = e; _hull(o, .006, taper=0.0)
    fuse(e); dial(name + "_d", r * .92, (0, -r * .12, 0), h, "arabic" if r > .10 else None, mat, root=e); return e
AL = []
CH_ = _em("chest"); CH_.location = (-1.10, YB - .27, 0); pbox(CH_, "cs_b", (.50, .40, .58), (0, 0, .31), HON); pbox(CH_, "cs_t", (.56, .45, .045), (0, 0, .62), WAL)
for i in range(3): pbox(CH_, f"cs_d{i}", (.42, .02, .155), (0, -.205, .13 + .18 * i), WAL); o = T.ell(f"cs_k{i}", (.020,) * 3, (0, -.228, .13 + .18 * i), BRS, c="noline", seg=12, rings=8); o.parent = CH_; _hull(o, .004, taper=0.0)
AL.append(alarm("al0", -.985, YB - .30, .643, .115, sRED, 3.9, .15)); AL.append(alarm("al1", -1.245, YB - .24, .643, .095, sTEA, 7.4, .3))
CR = _em("crate"); CR.location = (.98, .20, 0); CR.rotation_euler = (0, 0, -.20)
for i in range(3): pbox(CR, f"cr_s{i}", (.46, .36, .125), (0, 0, .075 + .145 * i), HON)
for sx in (-1, 1): pbox(CR, f"cr_e{sx}", (.05, .38, .44), (sx * .20, 0, .225), WAL)
AL.append(alarm("al2", .90, .14, .45, .125, sBLU, 10.2, -.12)); AL.append(alarm("al3", 1.13, .20, .45, .090, sYEL, 1.2, -.3))
ALZ = [e.location.z for e in AL]
# --- hourglass, gears, oil can
HG = _em("hg"); HG.location = (-1.02, .42, 0); G_ = sf("glass", "#bfe9f5", gloss=.9); SND = sf("sand", "#ffb648")
for o in (_cyl("hg_t", .11, .03, (0, 0, .385), OAK), _cyl("hg_u", .11, .03, (0, 0, .015), OAK), lathe("hg_g", [(0, .37), (.085, .36), (.085, .30), (.014, .20), (.085, .10), (.085, .04), (0, .03)], G_, "noline", 24, smooth=True), lathe("hg_s", [(0, .115), (.03, .105), (.0875, .062), (.0875, .035), (0, .032)], SND, "noline", 24)): o.parent = HG; _hull(o, .006, taper=0.0)
for i in range(3): a = math.tau * i / 3 + .3; q = rod(f"hg_r{i}", V((.095 * math.cos(a), .095 * math.sin(a), .02)), V((.095 * math.cos(a), .095 * math.sin(a), .38)), .009, OAK2, c="noline"); q.parent = HG
fuse(HG)
for i, (r, n, x, y, z, rot, m) in enumerate(((.155, 14, .70, YB - .10, .160, (-.16, 0, 0), BRS), (.085, 10, .64, .55, .02, (math.pi / 2, 0, .4), IRON), (.060, 9, -.72, .30, .02, (math.pi / 2, 0, 1.0), BRS), (.050, 8, .86, -.62, .02, (math.pi / 2, 0, .3), COPPER))): g = gear(f"gr{i}", r, n, .035, m); g.location = (x, y, z); g.rotation_euler = rot
# --- crate full of spare parts
BB = _em("bits"); BB.location = (.42, .86, 0); BB.rotation_euler = (0, 0, .12)
for i in range(2): pbox(BB, f"bb_f{i}", (.44, .03, .125), (0, -.15, .075 + .14 * i), HON); pbox(BB, f"bb_h{i}", (.44, .03, .125), (0, .15, .075 + .14 * i), HON)
for sx in (-1, 1): pbox(BB, f"bb_e{sx}", (.04, .30, .30), (sx * .20, 0, .15), WAL)
pbox(BB, "bb_in", (.36, .27, .20), (0, 0, .10), DRK)
for i, (r, n, x, y, z, rot, m) in enumerate(((.13, 12, -.09, .02, .29, (-.3, .3, .2), BRS), (.10, 11, .10, -.04, .28, (-.5, -.4, -.3), IRON), (.07, 9, .02, -.09, .30, (.9, 0, .3), COPPER))): g = gear(f"bg{i}", r, n, .03, m); g.location = (x, y, z); g.rotation_euler = rot; g.parent = BB
w = watch("bw", .075); w.parent = BB; w.location = (.10, -.185, .19); w.rotation_euler = (0, .25, 0)
# --- pocket watches on hooks under the rail
PW = []
for i, (x, L, r) in enumerate(((.19, .13, .062), (.36, .20, .070), (.54, .11, .058))):
    e = _em(f"pw{i}"); e.location = (x, YB - .095, .945); h = T.ell(f"pw_h{i}", (.013,) * 3, (0, 0, 0), BRS, c="noline", seg=12, rings=8); q = rod(f"pw_s{i}", V((0, 0, 0)), V((0, 0, -L)), .005, BRS, c="noline"); w = watch(f"pww{i}", r); w.location = (0, 0, -L - r * 1.5)
    for o in (h, q, w): o.parent = e
    fuse(e); PW.append(e); PEND.append((e, .05, 40 + 7 * i, i * 1.3))
# --- stool
SH = .62; ST = _em("stool")
for o in (lathe("so_t", [(0, SH), (.165, SH), (.180, SH - .012), (.180, SH - .040), (.165, SH - .052), (0, SH - .052)], sRED, "noline", 32), torus("so_r", .150, .012, (0, 0, .22), (0, 0, 0), OAK2, c="noline", seg=28)): o.parent = ST; _hull(o, .007, taper=0.0)
for i in range(4): a = math.tau * (i + .5) / 4; q = rod(f"so_l{i}", V((.105 * math.cos(a), .105 * math.sin(a), SH - .04)), V((.185 * math.cos(a), .185 * math.sin(a), 0)), .017, OAK, c="noline"); q.parent = ST
fuse(ST)
# --- flower pot on its stand (part B)
PZ, PR = 1.20, .39; PT = _em("pot"); SOIL = sf("soil", "#ffeab8"); TER = sf("terra", "#5a6be0", gloss=.35)
for o, ol in ((lathe("pt_b", [(0, PZ - .27), (.22, PZ - .27), (PR - .045, PZ - .07), (PR + .005, PZ - .07), (PR + .045, PZ - .065), (PR + .045, PZ + .022), (PR + .005, PZ + .022), (PR, PZ - .02), (0, PZ - .02)], TER, "noline", 160, smooth=False), .009), (_cyl("pt_s", PR + .002, .02, (0, 0, PZ - .010), SOIL), 0), (lathe("pt_t", [(0, PZ - .27), (.33, PZ - .27), (.345, PZ - .285), (.33, PZ - .31), (0, PZ - .31)], OAK, "noline", 40), .008), (lathe("pt_p", [(0, PZ - .31), (.05, PZ - .31), (.035, .60), (.07, .45), (.04, .12), (.20, .04), (.22, 0), (0, 0)], OAK, "noline", 28, smooth=True), .008)): o.parent = PT; _hull(o, ol, taper=0.0) if ol else None
for i in range(12):
    a = math.tau * i / 12; k = .026 if i % 3 == 0 else .017; b = blob(f"pt_n{i}", (k, k, k * .7), (math.sin(a) * (PR - .035), math.cos(a) * (PR - .035), PZ + k * .3), STONE, "noline", 900 + i, seg=12, rings=8); b.parent = PT; _hull(b, .004, taper=0.0)
fuse(PT); PX, PY = .10, .02
STK = Stick("stk", h=.52, r=.022)
# --- curved arrow (part A)
class Arrow:
    N = 64
    def __init__(s):
        s.o = []
        for nm, m, g, y in (("ar_i", T.flat("ck_ari", INK), .018, -.128), ("ar_f", T.flat("ck_arf", "#ff3d5a", 1.0), 0, -.140)):
            bm = bmesh.new(); vs = [(bm.verts.new((0, 0, 0)), bm.verts.new((0, 0, 0))) for _ in range(s.N + 1)]; h = [bm.verts.new((0, 0, 0)) for _ in range(3)]
            for a, b in zip(vs, vs[1:]): bm.faces.new((a[0], a[1], b[1], b[0]))
            bm.faces.new(h); o = T.mesh_obj(nm, bm, m, "noline", smooth=False); o.visible_shadow = False; s.o.append((o, g, y))
    def set(s, a0, a1, w=.062, R=R0 * .985):
        """tail angle a0, tip angle a1, clockwise from 12"""
        hl = .30
        for o, g, y in s.o:
            v = o.data.vertices; k = (a1 - a0) / hl
            if k < .15: o.hide_render = True; continue
            o.hide_render = False; b1 = a1 - hl * .92 * min(1, k); c = V((0, DY + y, CZ)); p = lambda a, r: c + V((math.sin(a) * r, 0, math.cos(a) * r)); e = g / R
            for i in range(s.N + 1): a = lerp(a0 - e, b1, i / s.N); ww = (w + 0) * lerp(.45, 1, min(1, i / s.N * 1.6)) + g; v[2 * i].co = p(a, R - ww); v[2 * i + 1].co = p(a, R + ww)
            q = 1.95 * min(1, k); n = 2 * (s.N + 1); v[n].co = p(b1 - e * 1.1, R - w * q - g * 1.7); v[n + 1].co = p(b1 - e * 1.1, R + w * q + g * 1.7); v[n + 2].co = p(a1 + e * 1.9, R); o.data.update()
AR = Arrow()
SW = [star(f"dz{i}", c) for i, c in enumerate(("#ffd84a", "#ff7fa6", "#ffd84a", "#7fe0ff", "#ffd84a"))]
for o in SW: _hull(o, .16, taper=0.0); bpy.data.objects[o.name + "_ol"].location.y = .1; o.visible_shadow = False
DROPS = [drop(f"sw{i}", "#7fd0ff", 1.5) for i in range(5)]
PF = puffs(8)
KD = kid(); CHR = KD.ch

# ================================================================ time
def big_minute(f):
    """total angle of the big minute hand, only ever growing except where the kid pulls at it"""
    if f < 500:
        a = 204 + 14 * ss((f - A_PUSH) / 10); a += (285 + 360 - 218) * ss((f - A_WHIRL) / (A_WEND - A_WHIRL)) if f >= A_WHIRL else 0
        if f >= A_GRAB: a -= 3.0 * ss((f - A_GRAB) / 3) + sum(4.5 * bump(f, h, 4) for h in A_HEAVE)
        if f >= A_FLICK - 3 and f < A_FLICK: a += 1.4 * (1 if f % 2 else -1)
        if f >= A_FLICK: u = f - A_FLICK; a = lerp(642, 645 + 75 + 110, ss(u / 11)) if u < 11 else 830 + 5 * math.exp(-(u - 11) / 4) * math.sin((u - 11) * .9)
        return DEG(a)
    return shadow_angle(f) + math.tau
HOUR0 = DEG(4 * 30)
def shadow_angle(f):
    """part B: compass angle of every shadow in the shop = angle of the minute hand"""
    if f < B_SWEEP: return DEG(-58 - 6 * (1 - (f - B0) / (B_SWEEP - B0)))
    return DEG(lerp(-58, 66, .25 * ss((f - B_SWEEP) / (B_CAUGHT - 1 - B_SWEEP)) + .75 * min(1, max(0, (f - B_SWEEP) / (B_CAUGHT - 1 - B_SWEEP)))) + .35 * max(0, f - B_CAUGHT - 4))
def twitch(f): d = f - B_CAUGHT; return DEG(9.0 * math.exp(-d / 5) * math.sin(d * 1.3)) if 0 <= d < 24 else 0
def all_clocks(f):
    m = big_minute(f); tw = twitch(f)
    if f < 500: BIG.set(HOUR0 + m / 12, m)
    else: BIG.set(DEG(128) + (m + DEG(64)) / 12 - tw * .7, m + tw)
    wh = DEG(720) * ss((f - A_WHIRL) / (A_WEND + 2 - A_WHIRL)) if f < 500 else 0
    for i, (d, h, ph) in enumerate(CLOCKS):
        q = f + ph; n = q // 15; k = min(1, (q % 15) / 2.5); t = DEG(6) * (n + k + .35 * math.sin(k * math.pi)); b = h / 12 * math.tau; M_ = h * math.tau + t + wh * (1 + .5 * (i % 2)); d.set(b + (t + wh) / 12, M_)
    for e, a, per, ph in PEND: e.rotation_euler = (0, a * math.sin(math.tau * f / per + ph), 0)
def light(a, e, k=1.0):
    """a = compass angle of the shadows, e = steepness of the light"""
    sun.rotation_euler = V((math.sin(a), math.cos(a), -e)).normalized().to_track_quat("-Z", "Y").to_euler(); sun.data.energy = LK.KEY_ENERGY * 1.32 * k
def shake(f, f0, g=1.0):
    d = f - f0
    for i, (e, z) in enumerate(zip(AL, ALZ)):
        q = (.055 + .02 * (i % 2)) * g * abs(math.sin(d * .72 + i * .5)) * math.exp(-max(0, d) / 5) if d >= 0 else 0; e.location.z = z + q; e.rotation_euler.y = q * 1.6 * (1 if (f + i) % 2 else -1)
def orbit(c, f, k):
    for i, o in enumerate(SW):
        a = math.tau * i / 5 + f * .21; o.location = c + V((math.cos(a) * .27, math.sin(a) * .20, .03 * math.sin(a * 2 + 1))); s = .052 * k; o.scale = (s, s, s); o.rotation_euler = (0, f * .1 + i, 0); o.hide_render = k < .05; [setattr(q, "hide_render", k < .05) for q in o.children]
def reach(f, *want):
    for s, w in want:
        e = (CHR.hand_world(s) - w).length
        if e > .02: print(f"REACH {f} {s} {e:.3f}", flush=True)

# ================================================================ part A
KX, KY = -.53, .73                  # on the stool
LX, LY = .42, -.25                  # where he lands
def rig(f, mid, roll, yaw, hands, arm, expr, legs, look=0, **k):
    """rigid body hanging from / flying round a point: mid = world point, hands = world grips or None, local anchor given by arm = (y, z) of the hands above the feet"""
    M_ = Matrix.Rotation(roll, 4, "Y") @ Matrix.Rotation(yaw, 4, "Z"); loc = mid - (M_ @ V((0, arm[0], arm[1]))); M_ = Matrix.Translation(loc) @ M_; inv = M_.inverted()
    h = [tuple(inv @ g) for g in hands] if hands else k.pop("free"); KD.at(0, 0, 0); KD.pose(f, expr, armL=h[0], armR=h[1], look=look, nb=True, legs=legs, breathe=False, **k); CHR.root.location = M_.to_translation(); CHR.root.rotation_mode = "XYZ"; CHR.root.rotation_euler = M_.to_euler(); bpy.context.view_layer.update(); return M_
GR = (.33, .53)                     # grips on the hand (inner, outer)
def hang_state(f):
    a = big_minute(f); g = [on_hand(a, r) for r in GR]; mid = (g[0] + g[1]) / 2; return a, g, mid
def com(M_): return M_ @ V((0, 0, .80))
def hang_pose(f):
    a, g, mid = hang_state(f); fl = f - A_FLICK; hv = sum(bump(f, h, 4) for h in A_HEAVE); n = f - A_GRAB
    sag = 1.50 + .06 * ss(n / 4) + .035 * hv + .03 * math.exp(-max(0, n) / 4) * math.cos(n * .9)
    C.ARM_L = .355 + .018 * hv; roll = .07 * math.sin(f * .33) * ss(n / 6)
    if fl >= 0: roll = lerp(0, DEG(62), ss(fl / 5.5)); sag = 1.55
    k = math.sin(f * .85) * (1 - .8 * hv) * (fl < 0); up = .16 * hv
    legs = ((.075, -.10 * k - .10 * hv, .02 + .10 * max(0, k) + up), (-.075, .10 * k - .10 * hv, .02 + .10 * max(0, -k) + up))
    ex = "ck_strain" if fl < 0 else "shock"
    return rig(f, mid, roll, DEG(8), (g[0], g[1]), (.20, sag), ex, legs, head_yaw=.10 * math.sin(f * .33), head_tilt=.10 * math.sin(f * .42) + .06 * hv, head_nod=.10 * hv, poles={"L": V((.5, .1, 0)), "R": V((-.5, .1, 0))})
def stool_a(f):
    u = (f - A_GRAB - 2) / 13; ST.rotation_mode = "XYZ"
    if u <= 0: ST.location = (KX, KY, 0); ST.rotation_euler = (0, 0, .2); return
    u = min(1, u); e = eo(u, 2); ang = -DEG(90) * min(1, u * 1.25) ** 1.2; b = .05 * abs(math.sin(u * math.pi * 2)) * (1 - u); ST.location = (KX - .33 * e, KY - .36 * e, .185 * math.sin(min(1, u * 1.25) * math.pi / 2) + .10 * math.sin(math.pi * min(1, u * 1.25)) + b); ST.rotation_euler = (0, ang, 0)
def part_a(f):
    PT.location = (0, 0, -9); STK.root.location = (0, 0, -9); hand_shadow(0, 0); stool_a(f); C.ARM_L = .20
    dim = ss((f - A_DIM) / (A_SHAD - A_DIM)); light(DEG(lerp(-33, -31, dim)), lerp(.66, .25, dim), 1 - .24 * dim); shake(f, A_LAND)
    cuckoo(max(bump(f, A_WHIRL + 9, 7), ss((f - A_LAND - 1) / 3) * (1 - ss((f - 118) / 5))))
    if f < A_WHIRL: AR.set(0, 0)
    else: AR.set(DEG(-128 + 257.5 * ss((f - A_JUMP - 2) / 11)), DEG(-128 + 258 * ss((f - A_WHIRL + 1) / 13)))
    a, g, mid = hang_state(f); orb = 0; fly = None
    if f < A_JUMP - 4:
        # stares up, pushes the hand, lets go, follows the whirl with his whole head
        w = ss((f - A_WHIRL - 1) / 4) * (1 - ss((f - A_WEND + 4) / 5)); th = (f - A_WHIRL) * .42; KD.at(KX, KY, lerp(34, 14, w), SH)
        tip = on_hand(a, BL * .93); rel = ss((f - A_PUSH - 10) / 7)
        hl = tip.lerp(W3(KD, (.26, -.20, .90)), rel); scr = W3(KD, (-.285, -.05, 1.20 + .022 * math.sin(f * 1.1))); hr = key(f, ((0, W3(KD, (-.20, -.12, .56))), (A_PUSH + 9, W3(KD, (-.20, -.12, .56))), (A_PUSH + 16, scr), (A_WHIRL - 1, scr), (A_WHIRL + 5, W3(KD, (-.30, -.14, .86)))))
        C.ARM_L = .238 if rel < .5 else .20
        KD.pose(f, "ck_awe", armL=hl, armR=hr, look=(1 if w < .5 else round(math.sin(th))), nb=f < 12 or w > .3, head_yaw=lerp(.30, .34 * math.sin(th), w), head_nod=lerp(-.24, -.16 - .16 * math.cos(th), w), head_tilt=lerp(-.05, .13 * math.sin(th), w), lean=-.03, bob=.012 * w * math.sin(th * 2), poles={"L": V((.45, .1, -.1)), "R": V((-.4, .2, -.3))})
        if rel <= 0: reach(f, ("L", tip))
    elif f < A_GRAB:
        # crouch and leap
        cr = ss((f - A_JUMP + 4) / 4) * (1 - ss((f - A_JUMP) / 2.5)); u = max(0, (f - A_JUMP) / (A_GRAB - A_JUMP)); M1 = None
        if u <= 0: KD.at(KX, KY, 14, SH); KD.pose(f, "angry", armL=W3(KD, (.26, .02, lerp(.62, .55, cr))), armR=W3(KD, (-.26, .02, lerp(.62, .55, cr))), look=0, nb=True, bob=-.15 * cr, lean=.10 * cr, head_nod=-.18 - .08 * cr, head_yaw=.1, breathe=False)
        else:
            a2, g2, mid2 = hang_state(A_GRAB); e = eo(u, 1.7); p0 = V((KX, KY, SH)); p1 = mid2 - V((0, .20, 1.50)); C.ARM_L = lerp(.20, .355, u); q = p0.lerp(p1, u); q.z = lerp(p0.z, p1.z, e); KD.at(q.x, q.y, lerp(14, 8, u), q.z)
            hu = ss(u * 1.5); hl = W3(KD, (.26, .02, .55)).lerp(g[0].lerp(on_hand(a, GR[0]), 1) if u > .8 else W3(KD, (.12, .16, 1.48)), hu); hr = W3(KD, (-.26, .02, .55)).lerp(g[1] if u > .8 else W3(KD, (-.12, .16, 1.48)), hu)
            KD.pose(f, "angry", armL=hl, armR=hr, nb=True, legs=((.09, .05 * u, .10 * math.sin(u * 3.1)), (-.09, .02, .04 * u)), head_nod=-.2, breathe=False)
    elif f <= A_LET: hang_pose(f)
    elif f < A_LAND:
        # one somersault, clockwise of course
        c0 = com(hang_pose(A_LET)); C.ARM_L = .20; u = (f - A_LET) / (A_LAND - A_LET); c1 = V((LX, LY, .74)); q = c0.lerp(c1, u); hgt = .10; dz = c1.z - c0.z; sa, sb = math.sqrt(hgt), math.sqrt(hgt - dz); q.z = c0.z + hgt - (sa - u * (sa + sb)) ** 2
        roll = lerp(DEG(62), DEG(360), u); t = math.sin(math.pi * u); rig(f, q, roll, DEG(8), None, (0, .80), "shock", ((.10, -.16 * t, .02 + .18 * t), (-.10, -.10 * t, .02 + .12 * t)), free=((.36, -.05, .98), (-.36, -.05, .98)))
    else:
        # lands on his feet, dizzy; then the light goes and his own shadow is there
        d = f - A_LAND; sq = math.exp(-d / 3.0) * math.cos(d * .75); turn = ss((f - A_TURN) / 8); wb = (1 - ss((f - A_TURN + 1) / 6)); wob = wb * ss(d / 5) * math.sin(d * .55)
        KD.at(LX, LY, lerp(8, -30, turn)); C.ARM_L = .20; ap = W3(KD, (.30, -.10, lerp(.66, .90, math.exp(-d / 4))))
        hl = key(f, ((A_LAND, W3(KD, (.36, -.05, .94))), (A_LAND + 6, W3(KD, (.29, -.10, .66))), (A_TURN, W3(KD, (.28, -.12, .62 + .04 * wob))), (A_TURN + 9, W3(KD, (.27, -.16, .80))))); hr = key(f, ((A_LAND, W3(KD, (-.36, -.05, .94))), (A_LAND + 6, W3(KD, (-.29, -.10, .66))), (A_TURN, W3(KD, (-.28, -.12, .62 - .04 * wob))), (A_TURN + 9, W3(KD, (-.27, -.10, .84))), (A_TURN + 14, W3(KD, (-.32, -.12, 1.03 + .05 * math.sin((f - A_TURN) * .8))))))      # waves: the shadow waves back
        KD.pose(f, "ck_dizzy" if f < A_TURN + 1 else "shock" if f < A_TURN + 14 else "ck_awe", armL=hl, armR=hr, look=0 if f < A_TURN + 1 else -1, nb=True, bob=-.16 * max(0, sq) + .02 * min(0, sq) * -1, lean=.10 * max(0, sq) - .05 * turn, head_tilt=.20 * wob, head_yaw=.18 * wb * math.cos(d * .55) * ss(d / 5) - .30 * turn, head_nod=.10 * max(0, sq) + .06 * turn, breathe=False); orb = min(1, d / 3) * wb
    hc = head(KD); orbit(hc + V((0, 0, .27)), f, orb); pose_puffs(PF, (LX, LY - .05, .05), .42, (f - A_LAND + 1) / 14, .02)
    for i, o in enumerate(DROPS):         # sweat while he heaves
        u = ((f - A_GRAB - i * 3) % 13) / 13; on = A_GRAB + 4 + i < f < A_FLICK - 1; s = (-1, 1)[i % 2]
        if not on: o.location = (0, 0, -9); continue
        o.location = hc + V((s * (.24 + .20 * u), -.12, .10 + .05 * i % .13 + .22 * u - .42 * u * u)); o.rotation_euler = (0, s * (1.0 + u), 0); q = 1 - .5 * u; o.scale = (q, q, q)

# ================================================================ part B
BX, BY = -.53, .20
TAPP = V((.02, DY - .012, 1.96))      # where the stick raps the dial
def stick_pose(p, d, low=.22):
    """held stick: p = hand, low = distance from its lower end; d = direction it points"""
    d = V(d).normalized(); STK.root.rotation_mode = "QUATERNION"; STK.root.rotation_quaternion = V((0, 0, 1)).rotation_difference(d); STK.root.location = p - d * low; STK.sh.hide_render = True
def spark(c, u):
    for i, o in enumerate(SW):
        h = not 0 < u < 1; o.hide_render = h; [setattr(q, "hide_render", h) for q in o.children]
        if h: continue
        a = math.tau * i / 5 + .3; e = eo(u, 3); k = .062 * math.sin(math.pi * min(1, u * .8 + .2)); o.location = c + V((math.sin(a) * .20 * e, -.10, math.cos(a) * .20 * e)); o.scale = (k,) * 3; o.rotation_euler = (0, u * 2 + i, 0)
def part_b(f):
    for o in DROPS: o.location = (0, 0, -9)
    pose_puffs(PF, (0, 0, -9), 1, 0); AR.set(0, 0); shake(f, 1e6)
    ST.rotation_mode = "XYZ"; ST.location = (BX, BY, 0); ST.rotation_euler = (0, 0, .2); PT.location = (PX, PY, 0)
    a = shadow_angle(f); gr = ss((f - B_LIGHT) / 7); light(a, lerp(1.05, .62, gr), 1 - .06 * gr); hand_shadow(a + twitch(f), gr); cuckoo(ss((f - B_CAUGHT - 1) / 3))
    t = f - (B_TAP1 if f < B_TAP2 else B_TAP2); kn = .012 * math.exp(-t / 2.5) * math.cos(t * 1.6) if t >= 0 else 0; BIG.root.location = (0, DY, CZ + kn); BIG.root.rotation_euler = (0, kn * .8, 0); spark(TAPP, t / 8 if t >= 0 else 0)
    pl = V((PX, PY, PZ)); hold_p = pl + V((0, 0, .34)); stiff = ss((f - B_STIFF + 2) / 3)
    KD.at(BX, BY, key(f, ((B0, 6.0), (B_TAP1 - 8, 10.0), (B_TAP1 - 2, 40.0), (B_TAP2 + 1, 40.0), (B_IDEA + 5, 20.0), (B_SHRUG - 4, 24.0), (B_SHRUG + 3, 6.0))), SH)
    # the stick: over the shoulder, wind-up, rap-rap, a look at it, into the bowl
    dt = (TAPP - V((-.20, .56, 1.65))).normalized(); tp = TAPP - dt * .455; back = tp - dt * .13 + V((-.02, -.06, .05)); start = W3(KD, (.27, -.16, .84)); wind = W3(KD, (.34, -.20, .98)); see = W3(KD, (.27, -.24, .90)); over = hold_p + V((0, 0, .17)); rest = W3(KD, (.21, -.10, .60)); shr_l = W3(KD, (.33, -.16, .90)); twig = W3(KD, (.40, -.03, 1.10))
    hl = key(f, ((B0 + 4, start), (B_TAP1 - 5, wind), (B_TAP1, tp), (B_TAP1 + 3, back), (B_TAP2, tp), (B_TAP2 + 1, tp), (B_IDEA + 4, see), (B_PLANT - 11, see), (B_PLANT - 4, over), (B_PLANT, hold_p), (B_PLANT + 3, hold_p), (B_PLANT + 11, rest), (B_SHRUG - 2, rest), (B_SHRUG + 4, shr_l), (B_STIFF - 4, shr_l), (B_STIFF, twig)))
    hr = key(f, ((B0 + 4, W3(KD, (-.24, -.06, .62))), (B_TAP1, W3(KD, (-.27, -.04, .68))), (B_IDEA, W3(KD, (-.22, -.10, .60))), (B_SHRUG - 2, W3(KD, (-.21, -.12, .57))), (B_SHRUG + 4, W3(KD, (-.33, -.16, .90))), (B_STIFF - 4, W3(KD, (-.33, -.16, .90))), (B_STIFF, W3(KD, (-.165, .0, .50)))))
    C.ARM_L = .20 + .09 * ss((f - B_TAP1 + 6) / 5) * (1 - ss((f - B_IDEA) / 5)) + .10 * ss((f - B_PLANT + 10) / 6) * (1 - ss((f - B_PLANT - 3) / 7)); shr = ss((f - B_SHRUG) / 4) * (1 - ss((f - B_STIFF + 4) / 4))
    up = max(ss((f - B_TAP1 + 8) / 5) * (1 - ss((f - B_TAP2 - 1) / 5)), ss((f - B_LIGHT - 2) / 5) * (1 - ss((f - B_SWEEP - 6) / 5)), ss((f - B_SWEEP - 18) / 4) * (1 - ss((f - B_SHRUG + 3) / 4))); dn = max(ss((f - B_IDEA) / 5) * (1 - ss((f - B_LIGHT) / 4)), bump(f, B_SWEEP + 14, 7))
    if f < B_TAP1 - 7: ex, lk = "smile", 0
    elif f < B_IDEA: ex, lk = "grin", 1
    elif f < B_LIGHT: ex, lk = "smile", 1
    elif f < B_SHRUG: ex, lk = "ck_awe", 1
    elif f < B_STIFF - 1: ex, lk = "skeptical", 0
    elif f < B_CAUGHT + 2: ex, lk = "ck_stiff", 0
    else: ex, lk = "ck_stiff", (1 if f < B_CAUGHT + 8 else 0)
    pop = math.exp(-max(0, f - B_STIFF) / 3) * math.cos((f - B_STIFF) * 1.1) * (f >= B_STIFF)
    KD.pose(f, ex, armL=hl, armR=hr, look=lk, nb=B_STIFF - 3 < f < B_CAUGHT + 4, head_yaw=.30 * up + .06 * dn, head_nod=-.20 * up + .16 * dn - .03 * stiff, head_tilt=-.05 * up + .15 * shr + .02 * math.sin(f * .09) * (1 - stiff) + .012 * stiff * math.sin(f * .12), lean=.05 * dn, bob=.022 * shr + .016 * stiff + .005 * math.sin(f * .075), squash=1 + .05 * stiff + .06 * pop, poles={"L": V((.45, .1, -.25)), "R": V((-.45, .1, -.25))}); L = CHR.hand_world("L"); reach(f, ("L", hl), ("R", hr))
    if f < B_PLANT:
        dr = V((.30, .10, 1)).normalized(); dw = V((-.10, -.05, 1)).normalized(); ds = V((.25, -.15, 1)).normalized(); uz = V((0, 0, 1))
        d = key(f, ((B0 + 4, dr), (B_TAP1 - 5, dw), (B_TAP1 - 1, dt), (B_TAP2 + 1, dt), (B_IDEA + 4, ds), (B_PLANT - 11, ds), (B_PLANT - 4, uz))); low = key(f, ((B_IDEA - 3, .065), (B_IDEA + 5, .22), (B_PLANT - 10, .22), (B_PLANT - 5, .34), (B_PLANT - 4, .34), (B_PLANT, .42))); stick_pose(L, d, low)
    else: STK.root.location = pl - V((0, 0, .08)); STK.sh.location.z = .086; STK.root.rotation_mode = "XYZ"; STK.root.rotation_euler = (0, 0, 0); STK.sh.hide_render = gr <= .01; STK.set(a, gr * lerp(.345, .30, math.cos(a) ** 2)); STK.sh.scale.x = 1.55
KICKS += [(A_GRAB, .5), (A_FLICK, .7), (A_LAND, 1.2), (B_TAP1, .25), (B_TAP2, .25)]
def anim(f):
    fk = lambda: V((0, .6, 1.8)); fl_ = lambda: V((LX, LY, 1.1)); fb = lambda: V((-.1, .25, 1.6))
    cams(f, [(A0, 0, A_LET, (.10, -3.62, 1.72), (0, .6, 1.80), 45, (-.04, -3.50, 1.76), (0, .6, 1.83), 45, -.8, 2.8, fk, .15),
             (A_LET + 1, 11, A1, (.12, -3.95, 1.95), (.02, .4, 1.13), 45, (.02, -3.76, 1.92), (-.02, .4, 1.12), 45, .8, 2.6, fl_, .2),
             (B0, 0, B_IDEA + 10, (.02, -3.75, 2.55), (-.03, .5, 1.86), 45, (.0, -3.62, 2.60), (-.03, .5, 1.86), 45, -.7, 2.8, fb, .15),
             (B_IDEA - 1, 20, B1, (.05, -3.34, 3.36), (-.05, .5, 1.84), 45.5, (.0, -3.18, 3.42), (-.05, .5, 1.84), 45.5, .6, 3.0, fb, .15)])
    all_clocks(f); (part_a if f < 500 else part_b)(f)
if __name__ == "__main__": run(anim, soft={o for o, _, _ in AR.o})
