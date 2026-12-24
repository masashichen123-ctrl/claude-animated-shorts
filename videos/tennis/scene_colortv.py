# "Then tennis went on television, in color. And the little white ball vanished." - a late 1960s living room. Part 1 = the family round the set, part 2 = the same family on the couch, seen from the set.
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl
import char3d as C, random
from char3d import FACES
from PIL import Image, ImageDraw

# ================================================================ timing (TIMING.md)
F0, F1 = 261, 517
ON = 281                            # dad turns the first knob: snow becomes a grey match ("went on")
COLOR = 320                         # second knob: colour bursts over the picture ("in color")
CHEER_END = 346
HITS = [(252, "N", .10), (272, "F", -.30), (292, "N", .45), (312, "F", .35), (332, "N", -.35), (352, "F", -.10)]     # who hits the ball on the screen, and where
GONE = 368                          # the ball lands on the side line and is gone ("vanished")
BACK = 391                          # it pops out of the line ("flew")
BOUNCE = 406
GONE2 = 422                         # gone in the other side line ("white lines")
DUCK, POPUP = 404, 432              # mum looks behind the set
CUT = 449                           # part 2, the couch ("people on the couch")
TURN = (454, 463, 473)              # all heads snap round, never the same way
UP = 482                            # the search starts ("kept")
LIFT = 492                          # cushion over dad's head, kid dives behind the couch ("losing")
KERN = 502                          # mum finds one white thing: a popcorn ("it")
DEG = math.radians

# ================================================================ faces and textures of this file
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
import faces as F
def _awe(im, d, b, lk):
    sx = .10 * lk + .02
    for s in (-1, 1):
        x, y = s * .26 + sx, -.05
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x, y, .195, .205, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x + .055 * lk, y + .02, .095, .105); F.ell(d, x + .055 * lk - .030, y - .018, .030, .032, fill=F.WHITE)
        F.brow(d, x, -.41, s, 0, 0, .05)
    F.open_mouth(im, .13 * lk + .03, .30, .13, .10)
def _squint(im, d, b, lk):
    """eyes pressed to slits, brows down, small pushed-out mouth"""
    for s in (-1, 1):
        x, y = s * .26 + .09 * lk + .02, .0
        F.ell(d, x + .07 * lk, y, .085, .062)
        F.stroke(d, [(x - .18, y - .055), (x, y - .075), (x + .18, y - .055)], .075, taper=.45); F.stroke(d, [(x - .15, y + .075), (x, y + .095), (x + .15, y + .075)], .055, taper=.5)
        F.brow(d, x, -.21, s, .06, -.05, .0)
    m = .12 * lk + .03; F.ell(d, m, .38, .075, .060, fill=F.INK)
for n_, g_ in (("ct_awe", _awe), ("ct_squint", _squint)): _face(n_, g_)
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
def _paper(im, d, k):
    """big sixties drops in ochre and orange"""
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#ffb95e"); n = 2
    for i in range(-1, n + 1):
        for j in range(-1, n + 2):
            x, y = (i + .5) * S / n, (j + .5 * (i % 2)) * S / n; w = S / n
            for q, c in ((.47, "#ffa650"), (.36, "#fa8f48"), (.24, "#ffcd85"), (.12, "#f58446")): d.ellipse((x - w * q, y - w * q * .98, x + w * q, y + w * q * .98), fill=c)
def _art(cols):
    def fn(im, d, k):
        S, H = im.size; d.rectangle((0, 0, S, H), fill=cols[0]); d.ellipse((S * .10, H * .10, S * .72, H * .60), fill=cols[1]); d.ellipse((S * .24, H * .20, S * .58, H * .49), fill=cols[2]); d.rectangle((0, H * .70, S, H * .82), fill=cols[3]); d.rectangle((0, H * .82, S, H), fill=cols[1])
    return fn
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
WALL = tx("ct_paper3", (512, 512), _paper, shadow=(.66, .50, .62)); FLOOR = T.toon("ct_floor", "#ffffff", tex=P.planks("ct_floor", "#b9733f", "#6a3a22", 6, vertical=False, size=1024, joints=True))
TEAK = T.toon("ct_teak", "#ffffff", tex=P.planks("ct_teak", "#b4683a", "#7a4024", 3, size=512, vertical=False, nails=False)); WHT = T.toon("ct_wht", "#fff3e0", shadow=(.60, .56, .78)); DRK = tc("#4a2c30")
def sf(n, c, **k): return soft("ct_" + n, c, shade=k.pop("shade", (.62, .54, .74)), lo=0., hi=1.2, **k)
COUCH = sf("couch", "#12a49a", shade=(.50, .58, .74)); COUCH2 = sf("couch2", "#22c0b0", shade=(.52, .60, .74)); sORG = sf("org", "#ff5a26", gloss=.35); sYEL = sf("yel", "#ffc42e", gloss=.4); sRED = sf("red", "#e0344a", gloss=.4); sWHT = sf("wht", "#fff6e6"); sGRN = sf("grn", "#3f9d4c", gloss=.3); sPUR = sf("pur", "#7d55c9", gloss=.4); sTEAK = sf("steak", "#a45c32", gloss=.2); POPC = sf("pop", "#fffbe8", shade=(.84, .80, .82)); GLOW = T.flat("ct_glow", "#fff0b8", 1.0); INKM = T.flat("limb_ink", INK)

# ================================================================ small tools
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, ks):
    if f <= ks[0][0]: return ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: u = ss((f - a) / (b - a)); return p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u)
    return ks[-1][1]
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
        bm = bmesh.new(); mats = []; sm = []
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
def put(root, *items):
    """(object, outline) pairs under a root"""
    for o, ol in items: o.parent = root; _hull(o, ol, taper=0.0) if ol else None
def pbox(root, name, size, loc, mat, rot=(0, 0, 0)): o = T.box(name, size, loc, mat, rot=rot); uvplane(o); o.parent = root; return o
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ (V(p) * getattr(a, "k", 1))
class Small(Act):
    """a child: the same figure at a smaller scale"""
    def __init__(s, ch, seed, k): super().__init__(ch, seed); s.k = k; ch.root.scale = (k, k, k)
    def loc(s, p): return tuple(V(super().loc(p)) / s.k)
def gaze(a, p, top=68, turn=.95, dn=.45, up=-.40):
    """head angles that look at a world point, never turning the face away from the camera"""
    k = getattr(a, "k", 1); d = V(p) - V((a.x, a.y, a.z + 1.15 * k)); w = max(-DEG(top), min(DEG(top), math.atan2(d.x, -d.y))); y = max(-turn, min(turn, w - a.yaw)); n = max(up, min(dn, -math.atan2(d.z, max(.25, math.hypot(d.x, d.y))))); return y, n
def mark(): return set(bpy.data.objects)
def reach(f, a, *want):
    for s, w in want:
        e = (a.ch.hand_world(s) - w).length
        if e > .03: print(f"REACH {f} {a.ch.name} {s} {e:.3f}", flush=True)

# ================================================================ the room, shared by both parts
YB = 1.62
f_ = T.box("floor", (9, 8, .1), (0, YB - 4, -.05), FLOOR); T.uv_box(f_, 1.8); f_.visible_shadow = False
w_ = T.box("bwall", (9, .15, 5), (0, YB + .075, 2.5), WALL); T.uv_box(w_, 1.05)
T.box("wsk", (9, .06, .16), (0, YB - .03, .08), WHT)
def shag(name, rx, ry, cx, cy, cols, n=2600, seed=4):
    """shag rug: one mesh of short leaning tufts in rings of colour on a flat base"""
    rnd = random.Random(seed); bm = bmesh.new(); ms = [sf(name + str(i), c) for i, c in enumerate(cols)]; N = 72
    c0 = bm.verts.new((0, 0, .012)); R = [bm.verts.new((rx * math.cos(math.tau * i / N), ry * math.sin(math.tau * i / N), .012)) for i in range(N)]
    for i in range(N): bm.faces.new((c0, R[i], R[(i + 1) % N])).material_index = 0
    for i in range(n):
        r = math.sqrt((i + .5) / n); a = i * 2.39996 + rnd.uniform(-.1, .1); x, y = rx * r * math.cos(a), ry * r * math.sin(a); h = rnd.uniform(.035, .060); w = rnd.uniform(.016, .026); la = rnd.uniform(0, math.tau); L = V((math.cos(la), math.sin(la), 0)) * .035
        b = [bm.verts.new((x + w * math.cos(la + math.tau * j / 4), y + w * math.sin(la + math.tau * j / 4), .008)) for j in range(4)]; t = bm.verts.new(V((x, y, h)) + L); mi = 0 if r > .86 else 1 if r > .58 else 2 if r > .30 else 1
        for j in range(4): bm.faces.new((b[j], b[(j + 1) % 4], t)).material_index = mi
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, ms, "noline", smooth=True); o.location = (cx, cy, 0); return o
RUG = shag("rug", 1.55, 1.05, 0, -.62, ("#dd4a30", "#f6a94a", "#f2993f"))
def picture(name, x, z, w, h, cols):
    pbox(None, name + "_f", (w + .08, .04, h + .08), (x, YB - .02, z), TEAK); o = T.box(name + "_p", (w, .02, h), (x, YB - .045, z), tx(name + "_t", (256, int(256 * h / w)), _art(cols))); uvplane(o)
def sunburst(name, x, z, r):
    e = _em(name); e.location = (x, YB - .05, z)
    for i in range(16):
        a = math.tau * i / 16; L = r * (1.0 if i % 2 == 0 else .74); put(e, (rod(f"{name}_r{i}", V((math.sin(a) * r * .3, 0, math.cos(a) * r * .3)), V((math.sin(a) * L, 0, math.cos(a) * L)), .010, sTEAK if i % 2 else GOLD, c="noline"), .005))
    put(e, (_cyl(name + "_c", r * .40, .05, (0, -.02, 0), GOLD, (math.pi / 2, 0, 0)), .007), (_cyl(name + "_d", r * .32, .012, (0, -.050, 0), sWHT, (math.pi / 2, 0, 0)), 0), (rod(name + "_h1", V((0, -.062, 0)), V((r * .20, -.062, r * .10)), .007, INKM, c="noline"), 0), (rod(name + "_h2", V((0, -.062, 0)), V((-r * .06, -.062, r * .27)), .005, INKM, c="noline"), 0)); fuse(e)
def pendant(name, x, y, z, k=1.0, top=5.0):
    e = _em(name); e.location = (x, y, z)
    _n = mark(); put(e, (lathe(name + "_s", [(.05, .26), (.13, .25), (.24, .16), (.29, .02), (.27, -.10), (.235, -.10), (.25, .02), (.20, .13), (.05, .20)], sORG, "noline", 40, smooth=True), .009), (T.ell(name + "_b", (.12, .12, .12), (0, 0, -.03), GLOW, c="noline", seg=24, rings=14), 0), (rod(name + "_c", V((0, 0, .24)), V((0, 0, (top - z) / k)), .008, INKM, c="noline"), 0)); e.scale = (k, k, k); [setattr(o, "visible_shadow", False) for o in mark() - _n]; return e
def plant(name, x, y, k=1.0, seed=2):
    e = _em(name); e.location = (x, y, 0); e.scale = (k,) * 3; rnd = random.Random(seed); put(e, (lathe(name + "_p", [(0, .34), (.17, .34), (.19, .36), (.20, .30), (.15, 0), (0, 0)], sWHT, "noline", 32, smooth=False), .008), (_cyl(name + "_so", .165, .02, (0, 0, .345), DRK), 0), (rod(name + "_st", V((0, 0, .3)), V((.03, 0, 1.45)), .016, sTEAK, c="noline"), .004))
    for i in range(13):
        a = i * 2.4; z = .55 + i * .078; L = .30 - .008 * i; o = T.ell(f"{name}_l{i}", (.080, .018, L / 2), (0, 0, L / 2), sGRN, c="noline", seg=18, rings=12); t = _em(f"{name}_e{i}"); t.parent = e; t.location = (.03 * z / 1.45, 0, z); t.rotation_euler = (0, rnd.uniform(.75, 1.15), a); put(t, (o, .007))
    fuse(e); return e

# ================================================================ part 1: the set and what stands round it
_m0 = mark()
TVY, TW, TH, TL = .62, 1.40, 1.12, .30
tv = TV("tv", TW, TH, TL); tv.root.location = (0, TVY, 0); SCR = V(tv.screen.location) + V((0, TVY, 0)); SW2, SH2 = tv.sw / 2, tv.sh / 2; FRONT = TVY - .30
KNOB = []                           # pointer on each knob
for i, dz in enumerate((.26, .09)):
    e = _em(f"kn{i}"); e.parent = tv.root; e.location = (TW * .375, -.302, TL + TH / 2 + TH * dz / .92); put(e, (box(f"kn{i}_p", .018, .016, .075, (0, 0, .018), sRED), .003)); KNOB.append(e)
kn_w = lambda i: V((TW * .375, TVY - .305, KNOB[i].location.z))
SBH = .56                           # sideboard behind the set; kid and mum kneel up on it
SB_ = _em("sboard"); SB_.location = (0, 1.30, 0)
pbox(SB_, "sb_b", (3.3, .50, .40), (0, 0, .34), TEAK); pbox(SB_, "sb_t", (3.4, .54, .04), (0, 0, SBH - .02), TEAK)
for i in range(6): pbox(SB_, f"sb_d{i}", (.50, .02, .32), (-1.375 + .55 * i, -.255, .34), tc("#f0a040") if i % 2 else TEAK); put(SB_, (T.ell(f"sb_k{i}", (.018,) * 3, (-1.375 + .55 * i + .17, -.275, .36), GOLD, c="noline", seg=12, rings=8), .004))
for x in (-1.5, 1.5): put(SB_, (rod(f"sb_l{x}", V((x, -.15, .15)), V((x * 1.03, -.18, 0)), .022, sTEAK, c="noline"), .005))
VA = _em("vase"); VA.location = (-1.17, 1.32, SBH); put(VA, (lathe("va_b", [(0, .34), (.045, .34), (.040, .27), (.10, .15), (.11, .08), (.07, 0), (0, 0)], sTEAK, "noline", 32, smooth=True), .008))
for i in range(5):
    a = -.55 + .27 * i; p = V((math.sin(a) * .34, -.03 * (i % 2), .34 + math.cos(a) * (.26 + .06 * (i % 2)))); put(VA, (rod(f"va_s{i}", V((0, 0, .30)), p, .007, sGRN, c="noline"), 0), (T.ell(f"va_f{i}", (.070, .035, .070), p, (sRED, sWHT, sPUR)[i % 3], c="noline", seg=16, rings=10), .007), (T.ell(f"va_c{i}", (.026, .02, .026), p - V((0, .032, 0)), sYEL, c="noline", seg=12, rings=8), 0))
fuse(VA)
LP = _em("tlamp"); LP.location = (1.22, 1.32, SBH); put(LP, (lathe("tl_b", [(0, .30), (.02, .30), (.03, .24), (.11, .14), (.11, .07), (.05, 0), (0, 0)], sYEL, "noline", 32, smooth=True), .008), (lathe("tl_s", [(.13, .62), (.24, .30), (.22, .30), (.12, .61)], sORG, "noline", 40, smooth=True), .008), (T.ell("tl_g", (.10, .10, .12), (0, 0, .42), GLOW, c="noline", seg=20, rings=12), 0)); fuse(LP)
pbox(None, "bk1", (.42, .30, .25), (-.46, 1.20, SBH + .125), tc("#e0344a"))                                      # box the kid stands on
picture("pcA", -1.02, 2.10, .52, .66, ("#2fa7a6", "#ffe0a0", "#ff6a35", "#7a2f45")); picture("pcB", 1.02, 2.22, .52, .52, ("#7a2f45", "#ff9a3c", "#ffe9bd", "#2fa7a6")); sunburst("sbA", .02, 2.42, .34)
pendant("pdA", -.55, .75, 2.95, 1.05)
plant("plA", 1.62, .72, 1.05)
# --- the picture on the glass: flat pieces, grey until the colour sweeps over them
CM = []
def lum(h): r, g, b, _ = T.hexrgb(h); return .30 * r + .59 * g + .11 * b
def cmat(name, col):
    """flat colour that is grey outside a circle of growing radius round the middle of the screen, with a bright rim"""
    m = bpy.data.materials.new("cs_" + name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; [N.remove(n) for n in list(N)]
    g = lum(col) * .92; geo = N.new("ShaderNodeNewGeometry"); d = N.new("ShaderNodeVectorMath"); d.operation = "DISTANCE"; d.inputs[1].default_value = SCR; L.new(geo.outputs["Position"], d.inputs[0]); r = N.new("ShaderNodeValue"); r.name = "R"
    def lt(off): q = N.new("ShaderNodeMath"); q.operation = "ADD"; L.new(r.outputs[0], q.inputs[0]); q.inputs[1].default_value = off; w = N.new("ShaderNodeMath"); w.operation = "LESS_THAN"; L.new(d.outputs["Value"], w.inputs[0]); L.new(q.outputs[0], w.inputs[1]); return w.outputs[0]
    a = T._mix(N, L, (g * .96, g * .98, g * 1.06), (1, .80, .12), lt(0.0)); b = T._mix(N, L, a, T.hexrgb(col)[:3], lt(-.055)); e = N.new("ShaderNodeEmission"); L.new(b, e.inputs[0]); o = N.new("ShaderNodeOutputMaterial"); L.new(e.outputs[0], o.inputs[0]); CM.append(r); return m
cG, cG2, cH, cW, cN, cI, cSK = cmat("grass", "#35b83c"), cmat("grass2", "#2ba536"), cmat("hedge", "#12603a"), T.flat("cs_white", "#fffdf6", 1.0), cmat("net", "#1c4a44"), cmat("ink", "#241726"), cmat("skin", "#fdf8f2"); CR_ = [cmat(f"cr{i}", c) for i, c in enumerate(("#ff5a4a", "#ffd23f", "#5ab4ff", "#ff8fc0", "#fff2d8", "#b06be0"))]; cSH = cmat("shade", "#1d7f2c"); cRK = cmat("rk", "#c9702f")
def poly2(name, pts, y, mat, parent=None):
    bm = bmesh.new(); bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pts]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bm.faces[:][0].normal.y > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.parent = parent or tv.screen; o.location = (0, y, 0); o.visible_shadow = False; return o
def disc2(name, rx, rz, y, mat, parent=None, n=28): return poly2(name, [(rx * math.cos(math.tau * i / n), rz * math.sin(math.tau * i / n)) for i in range(n)], y, mat, parent)
KS = SW2 / .495                     # the court is laid out for a glass .99 wide
def hw(v): h0, h1 = .415 * KS, .250 * KS; return 1 / (1 / h0 + v * (1 / h1 - 1 / h0))
ZN, ZF = -.300 * KS, .160 * KS; _k = (ZF - ZN) / (hw(0) - hw(1))
def court(u, v, h=0.0): q = hw(v); return V((u * q, ZF + (hw(1) - q) * _k + h * q / .30))
LWD = lambda v: .128 * hw(v)        # half width of a line = the size of the ball, so it can hide there
sq = lambda y: y
poly2("sc_g", [(-SW2, -SH2), (SW2, -SH2), (SW2, SH2), (-SW2, SH2)], -.0010, cG)
for i in range(4): a, b = (2 * i) / 8 * 1.5 - .25, (2 * i + 1) / 8 * 1.5 - .25; za, zb = court(0, a).y, court(0, b).y; poly2(f"sc_s{i}", [(-SW2, max(-SH2, za)), (SW2, max(-SH2, za)), (SW2, max(-SH2, zb)), (-SW2, max(-SH2, zb))], -.0020, cG2)
HZ = .235 * KS; poly2("sc_h", [(-SW2, HZ), (SW2, HZ), (SW2, SH2), (-SW2, SH2)], -.0025, cH)
for j in range(4):
    for i in range(20): disc2(f"sc_c{j}_{i}", .017, .020, -.0032 - .0004 * (3 - j), CR_[(i * 5 + j * 3 + i // 3) % 6], n=12).location.__setitem__(slice(0, 3), (-SW2 + (i + .5 * (j % 2) + .3) * tv.sw / 20, -.0032 - .0004 * (3 - j), HZ + .040 + .042 * j))
poly2("sc_w", [(-SW2, HZ - .006), (SW2, HZ - .006), (SW2, HZ + .022), (-SW2, HZ + .022)], -.0050, CR_[4])
def cline(name, u0, v0, u1, v1):
    if u0 == u1: s = 1; a, b = court(u0, v0), court(u1, v1); w0, w1 = LWD(v0), LWD(v1); pts = [(a.x - w0, a.y), (a.x + w0, a.y), (b.x + w1, b.y), (b.x - w1, b.y)]
    else: a, b = court(u0, v0), court(u1, v0); w = LWD(v0) * .62; e = LWD(v0); pts = [(a.x - e, a.y - w), (b.x + e, b.y - w), (b.x + e, b.y + w), (a.x - e, a.y + w)]
    poly2("sc_l" + name, pts, -.0060, cW)
for n_, q in dict(b0=(-1, 0, 1, 0), b1=(-1, 1, 1, 1), s0=(-1, .24, 1, .24), s1=(-1, .76, 1, .76), l=(-1, 0, -1, 1), r=(1, 0, 1, 1), c=(0, .24, 0, .76)).items(): cline(n_, *q)
nz = court(0, .5).y; nx = hw(.5) * 1.13; NH = .070
poly2("sc_n", [(-nx, nz), (nx, nz), (nx, nz + NH), (-nx, nz + NH)], -.0100, cN); poly2("sc_nb", [(-nx, nz + NH - .004), (nx, nz + NH - .004), (nx, nz + NH + .013), (-nx, nz + NH + .013)], -.0105, cW)
for s in (-1, 1): poly2(f"sc_np{s}", [(s * nx - .007, nz - .010), (s * nx + .007, nz - .010), (s * nx + .007, nz + NH + .020), (s * nx - .007, nz + NH + .020)], -.0108, cI)
class Mini:
    """tennis player on the screen, .30 tall at scale 1, feet at the root"""
    def __init__(s, name, hair, y, back=False):
        s.r = _em(name); s.r.parent = tv.screen; s.y = y; s.a = _em(name + "_a"); s.a.parent = s.r; h = cmat(name + "h", hair); s.leg = []
        disc2(name + "_sh", .060, .014, .004, cSH, s.r)
        for q in (-1, 1): s.leg.append(poly2(f"{name}_l{q}", [(-.007, 0), (.007, 0), (.007, -.105), (-.007, -.105)], 0, cI, s.r)); s.leg[-1].location = (q * .020, 0, .108)
        disc2(name + "_bo", .043, .068, -.0008, cI, s.r).location.z = .145; disc2(name + "_b", .034, .059, -.0014, cSK, s.r).location.z = .145
        disc2(name + "_ho", .066, .062, -.0022, cI, s.r).location.z = .245; s.h = _em(name + "_h"); s.h.parent = s.r; s.h.location = (0, 0, .245); disc2(name + "_hd", .056, .052, -.0028, cSK, s.h)
        poly2(name + "_hr", [(.060 * math.cos(a), .058 * math.sin(a)) for a in [math.pi * ((-.18 if back else 0) + (1.36 if back else 1) * i / 14) for i in range(15)]], -.0034, h, s.h)
        if not back: [disc2(f"{name}_ey{q}", .008, .012, -.0040, cI, s.h).location.__setitem__(slice(0, 3), (q * .022, -.0040, -.020)) for q in (-1, 1)]
        poly2(name + "_bd", [(-.058, -.004), (.058, -.004), (.058, .012), (-.058, .012)], -.0040, CR_[0], s.h)
        s.a.location = (.030, -.0045, .175); poly2(name + "_ar", [(0, -.006), (.062, -.006), (.062, .006), (0, .006)], 0, cI, s.a); disc2(name + "_ro", .038, .046, -.0004, cI, s.a).location.x = .120; disc2(name + "_rf", .031, .039, -.0008, cRK, s.a).location.x = .120; disc2(name + "_ri", .022, .030, -.0012, cSK, s.a).location.x = .120
    def set(s, u, v, k, swing, run=0.0, flip=1):
        p = court(u, v); s.r.location = (p.x, s.y, p.y); s.r.scale = (k * flip, 1, k); s.a.rotation_euler = (0, -swing, 0)
        for i, l in enumerate(s.leg): l.rotation_euler = (0, (1 if i else -1) * (.16 + .55 * run), 0)
MF = Mini("mf", "#e8a23c", -.0075); MN = Mini("mn", "#5a2f22", -.0140, True)
# the ball: exactly the white of the lines
BR_ = lambda v: .125 * hw(v)
SB2 = disc2("bsh", 1, .45, -.0062, cSH); SB2.location.y = -.0058; TR = [disc2(f"btr{i}", 1, 1, -.0190 + .0002 * i, cmat(f"btr{i}", c)) for i, c in enumerate(("#d9f4cf", "#b4e6a8", "#8fd985", "#69cb62", "#4cc04e"))]; BL = disc2("bll", 1, 1, -.0195, cW)
def ground(f):
    """(u, v, height) of the ball on the court, or None when it cannot be seen"""
    P_ = {"N": .02, "F": .98}
    def arc(f, f0, f1, a, b, ha, hb, pk): t = (f - f0) / (f1 - f0); return lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(ha, hb, t) + pk * 4 * t * (1 - t)
    for (a, w, u), (b, w2, u2) in zip(HITS, HITS[1:]):
        if a <= f <= b:
            m = a + (b - a) * .68; A, B = (u, P_[w]), (u2, P_[w2]); M_ = (lerp(u, u2, .68), lerp(A[1], B[1], .76))
            return arc(f, a, m, A, M_, .16, 0, .15) if f <= m else arc(f, m, b, M_, B, 0, .16, .04)
    if f <= GONE: return arc(f, HITS[-1][0], GONE, (HITS[-1][2], .98), (-1, .36), .16, 0, .17)
    if f < BACK: return -1, .36, 0
    if f <= BOUNCE: return arc(f, BACK, BOUNCE, (-1, .36), (.52, .12), 0, 0, .30)
    if f <= GONE2: return arc(f, BOUNCE, GONE2, (.52, .12), (1, .36), 0, 0, .20)
    return 1, .36, 0
def ball_scr(f):
    u, v, h = ground(f); p = court(u, v, h); return p, v, court(u, v), h
def ball_w(f): p = ball_scr(f)[0]; return SCR + V((p.x, -.05, p.y))
SNOW = poly2("snow", [(-SW2, -SH2), (SW2, -SH2), (SW2, SH2), (-SW2, SH2)], -.0230, None)
def _snow():
    m = bpy.data.materials.new("cs_snow"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; [N.remove(n) for n in list(N)]; geo = N.new("ShaderNodeNewGeometry"); s = N.new("ShaderNodeVectorMath"); s.operation = "SNAP"; s.inputs[1].default_value = (.022, 9, .014); L.new(geo.outputs["Position"], s.inputs[0]); w = N.new("ShaderNodeTexWhiteNoise"); w.noise_dimensions = "4D"; L.new(s.outputs[0], w.inputs["Vector"]); e = N.new("ShaderNodeEmission")
    c = N.new("ShaderNodeValToRGB"); c.color_ramp.elements[0].color = (.06, .06, .10, 1); c.color_ramp.elements[1].color = (.62, .64, .74, 1); L.new(w.outputs["Value"], c.inputs[0]); L.new(c.outputs[0], e.inputs[0]); o = N.new("ShaderNodeOutputMaterial"); L.new(e.outputs[0], o.inputs[0]); return m, w.inputs["W"]
_sm, SNW = _snow(); SNOW.data.materials.append(_sm)
def tube_mask():
    """cream mask with the round corners of an old picture tube"""
    n = 96; bm = bmesh.new(); R = []; X, Z = SW2 + .035, SH2 + .035
    for i in range(n):
        a = math.tau * (i + .5) / n; c, s = math.cos(a), math.sin(a); se = lambda q, e: math.copysign(abs(q) ** e, q); ix, iz = (SW2 - .012) * se(c, .30), (SH2 - .012) * se(s, .30); m = max(abs(c), abs(s)); R.append([bm.verts.new(p) for p in ((ix, -.024, iz), (ix * 1.012, -.052, iz * 1.012), (X * c / m, -.052, Z * s / m), (X * c / m, .004, Z * s / m))])
    for p, q in zip(R, R[1:] + R[:1]):
        for j in range(3): bm.faces.new((p[j], q[j], q[j + 1], p[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("tmask", bm, soft("tnbezel", "#f4e6c4"), "noline", smooth=False); o.parent = tv.screen; o.visible_shadow = False; _hull(o, .005, taper=0.0)
tube_mask()
SPARK = [star(f"spk{i}", c) for i, c in enumerate(("#ffd84a", "#ff5a7a", "#4fd05a", "#5ab4ff", "#ff9a3c", "#ffd84a", "#c77dff", "#4fd05a", "#ff5a7a", "#ffd84a", "#5ab4ff", "#ff9a3c", "#ffd84a", "#4fd05a"))]
for o in SPARK: _hull(o, .14, taper=0.0); bpy.data.objects[o.name + "_ol"].location.y = .1; o.visible_shadow = False
SET1 = mark() - _m0

# ================================================================ part 2: the couch
_m1 = mark(); SEAT = .46; CX = (-.795, -.265, .265, .795); CY = .16
CO = _em("couch")
put(CO, (box("co_b", 2.46, .70, .17, (0, .48, .225), COUCH, .05), .010), (box("co_bk", 2.46, .24, .92, (0, .74, .57), COUCH, .09), .010))
for s in (-1, 1): put(CO, (box(f"co_a{s}", .22, .92, .62, (s * 1.24, .38, .45), COUCH, .09), .010)); [put(CO, (rod(f"co_l{s}{y}", V((s * 1.12, y, .18)), V((s * 1.18, y * 1.06, 0)), .026, sTEAK, c="noline"), .006)) for y in (.18, .72)]
for i, x in enumerate(CX): put(CO, (box(f"co_c{i}", .52, .20, .44, (x, .56, .67), COUCH2, .07), .008), (_cyl(f"co_n{i}", .022, .02, (x, .455, .69), sYEL, (math.pi / 2, 0, 0)), .004))
for i in range(3): put(CO, (box(f"co_s{i}", .52, .48, .15, (CX[i], .33, SEAT - .075), COUCH2, .05), .008))
fuse(CO); CUSH = _em("cush"); put(CUSH, (box("cu_b", .52, .48, .15, (0, 0, 0), COUCH2, .05), .008), (box("cu_p", .16, .16, .02, (.05, .0, -.078), sRED, 0), .005))
WELL = _em("well"); put(WELL, (box("we_b", .50, .44, .02, (CX[3], .34, .315), DRK), 0), (box("we_s", .13, .05, .03, (CX[3] - .1, .22, .34), sRED, .01), .004), (_cyl("we_c", .03, .01, (CX[3] + .1, .20, .33), GOLD), .003))
PIL = _em("pil"); PIL.location = (-1.10, .12, .62); PIL.rotation_euler = (-.25, .35, .3); q = T.mesh_obj("pi_b", T.bm_sphere(1, 28, 16), sORG, "noline")
for v in q.data.vertices: x, y, z = v.co; se = lambda t: math.copysign(abs(t) ** .55, t); v.co = V((se(x) * .15, y * .06, se(z) * .15))
put(PIL, (q, .008), (_cyl("pi_n", .02, .02, (0, -.058, 0), sYEL, (math.pi / 2, 0, 0)), .003))
CT = _em("ctab"); CT.location = (.88, -1.30, 0); put(CT, (lathe("ct_b", [(0, .30), (.20, .295), (.27, .25), (.29, .15), (.27, .05), (.22, 0), (0, 0)], sPUR, "noline", 40, smooth=True), .010), (box("ct_m", .24, .18, .018, (-.06, -.02, .306), sYEL), .005), (box("ct_m2", .13, .09, .004, (-.06, -.02, .317), sRED), 0))
GL_ = _em("glas"); GL_.parent = CT; GL_.location = (.12, .03, .29); put(GL_, (lathe("gl_g", [(0, .03), (.035, .03), (.050, .17), (.056, .17), (.040, 0), (0, 0)], sGRN, "noline", 24), .005), (rod("gl_w", V((0, 0, .03)), V((.045, 0, .27)), .006, sWHT, c="noline"), .003)); fuse(CT)
ST_ = _em("side"); ST_.location = (1.78, .75, 0)
put(ST_, (_cyl("si_t", .26, .04, (0, 0, .52), sTEAK), .008), (rod("si_p", V((0, 0, 0)), V((0, 0, .5)), .03, sTEAK, c="noline"), .006), (lathe("si_l", [(0, .98), (.03, .98), (.03, .88), (.12, .76), (.12, .64), (.06, .54), (0, .54)], sPUR, "noline", 32, smooth=True), .008), (lathe("si_s", [(.17, 1.42), (.32, .94), (.30, .94), (.16, 1.41)], sORG, "noline", 40, smooth=True), .009), (T.ell("si_g", (.14, .14, .16), (0, 0, 1.12), GLOW, c="noline", seg=20, rings=12), 0)); fuse(ST_)
plant("plB", -1.72, .95, 1.15, 5)
picture("pcC", -.92, 2.06, .62, .62, ("#7a2f45", "#ffe0a0", "#ff6a35", "#2fa7a6")); picture("pcD", .92, 2.10, .62, .74, ("#2fa7a6", "#ff9a3c", "#ffe9bd", "#7a2f45")); sunburst("sbB", 0, 2.34, .38); pendant("pdB", .45, .55, 3.05, 1.05)
_mc = mark()
# --- the cat, watching from the rug
CAT = _em("cat"); CAT.location = (-.78, -1.02, .03); CAT.rotation_euler = (0, 0, .30); mC = sf("cat", "#4a4358", shade=(.62, .58, .80)); q = lathe("ca_b", [(0, .33), (.06, .32), (.10, .25), (.135, .13), (.14, .05), (.10, 0), (0, 0)], mC, "noline", 32, smooth=True); put(CAT, (q, .008))
put(CAT, (T.ell("ca_w", (.065, .03, .085), (0, -.105, .19), sWHT, c="noline", seg=20, rings=12), 0)); CATH = _em("cath"); CATH.parent = CAT; CATH.location = (0, -.03, .40)
put(CATH, (T.ell("ca_h", (.125, .105, .105), (0, 0, 0), mC, c="noline", seg=28, rings=18), .008), (T.ell("ca_n", (.016, .012, .011), (0, -.108, -.018), sRED, c="noline", seg=12, rings=8), 0), (T.ell("ca_mz", (.045, .03, .03), (0, -.085, -.038), sWHT, c="noline", seg=16, rings=10), 0))
for s in (-1, 1):
    put(CATH, (lathe(f"ca_e{s}", [(0, .10), (.045, 0), (0, 0)], mC, "noline", 14), .007), (T.ell(f"ca_y{s}", (.036, .014, .040), (s * .052, -.092, .022), sYEL, c="noline", seg=18, rings=12), .004), (T.ell(f"ca_p{s}", (.013, .008, .032), (s * .052, -.107, .022), INKM, c="noline", seg=12, rings=8), 0)); bpy.data.objects[f"ca_e{s}"].location = (s * .070, 0, .070); bpy.data.objects[f"ca_e{s}"].rotation_euler = (0, s * .35, 0)
    put(CAT, (T.ell(f"ca_f{s}", (.035, .055, .028), (s * .055, -.135, .022), sWHT, c="noline", seg=14, rings=10), .006))
pts = [V((.12, .06, .04)), V((.20, .05, .05)), V((.27, .02, .08)), V((.30, .0, .15)), V((.28, .0, .21))]; TAIL = _em("tail"); TAIL.parent = CAT
for i, (a, b) in enumerate(zip(pts, pts[1:])): put(TAIL, (rod(f"ca_t{i}", a, b, .022, mC, c="noline"), .006), (T.ell(f"ca_tj{i}", (.022,) * 3, b, mC, c="noline", seg=12, rings=8), .006))
# --- popcorn bowl, one kernel, magnifying glass
BO = _em("bowl"); put(BO, (lathe("bo_b", [(.0, .02), (.09, .02), (.15, .11), (.165, .11), (.10, 0), (0, 0)], sRED, "noline", 36, smooth=True), .008)); rnd = random.Random(3)
def corn(name, r, parent, loc):
    bm = bmesh.new()
    for i in range(4):
        b = T.bm_sphere(r * .62, 10, 7); d = V((math.cos(i * 1.9), math.sin(i * 2.7), math.cos(i * 2.1 + 1))) * r * .5; m = {v: bm.verts.new(v.co + d) for v in b.verts}; [bm.faces.new([m[v] for v in q.verts]) for q in b.faces]; b.free()
    o = T.mesh_obj(name, bm, POPC, "noline"); o.location = loc; o.parent = parent; _hull(o, .005, taper=0.0); return o
for i in range(26): r = .125 * math.sqrt((i + .5) / 26); a = i * 2.4; corn(f"bo_p{i}", .030, BO, (r * math.cos(a), r * math.sin(a), .115 + .035 * (1 - (r / .125) ** 2)))
fuse(BO); SHARED = mark() - _mc; BK_ = _em("tvb"); BK_.location = (.42, -2.75, 0); put(BK_, (box("tb_b", 1.25, .40, .60, (0, 0, .36), sTEAK, .03), .010), (box("tb_p", .95, .03, .40, (0, -.21, .36), sf("tvbk", "#5a3a34")), .006), (_cyl("tb_a", .06, .05, (0, .05, .68), CHROME), .005), *[(rod(f"tb_r{q}", V((q * .03, .05, .68)), V((q * .22, .05, 1.0)), .010, CHROME, c="noline"), .004) for q in (-1, 1)], *[(box(f"tb_s{q}", .60, .02, .022, (0, -.23, .24 + .06 * q), DRK), 0) for q in range(5)]); fuse(BK_); KER = _em("ker"); corn("ke_c", .042, KER, (0, 0, 0))
MG = _em("mag"); MR = .150; put(MG, (torus("mg_r", MR, .016, (0, 0, 0), (math.pi / 2, 0, 0), GOLD, c="noline", seg=48, rs=10), .006), (rod("mg_h", V((0, 0, -MR - .01)), V((0, 0, -MR - .20)), .018, sTEAK, c="noline"), .006))
disc2("mg_g", MR, MR, .002, T.flat("ct_lens", "#e9fbff", 1.0, alpha=.45), MG, 48); EYE = _em("eye"); EYE.parent = MG
disc2("ey_i", .112, .112, -.001, INKM, EYE, 44); disc2("ey_w", .099, .099, -.002, T.flat("ct_ew", "#ffffff", 1.0), EYE, 44); IRIS = _em("iris"); IRIS.parent = EYE; disc2("ey_c", .054, .054, -.003, T.flat("ct_ir", "#3aa0e8", 1.0), IRIS, 32); disc2("ey_p", .032, .032, -.004, INKM, IRIS, 28); q = disc2("ey_g", .012, .012, -.005, T.flat("ct_ew", "#ffffff", 1.0), IRIS, 16); q.location.x, q.location.z = -.018, .020
poly2("mg_s", [(-.115, .035), (-.090, .075), (-.050, .110), (-.062, .118), (-.105, .085), (-.128, .042)], -.007, T.flat("ct_ew", "#ffffff", 1.0), MG)
SET2 = mark() - _m1 - SHARED
HID = {o: o.hide_render for o in SET1 | SET2}
def show(part):
    for o in SET1: o.hide_render = part != 1
    for o in SET2: o.hide_render = part != 2

# ================================================================ the family
DAD = local("dad", "#4a56c8", "#2b2430", 4); DAD.ch.name; GR = granny(); MUM = local("mum", "#ff6fa0", "#9a4a24", 6); _k0 = local("kid", "#f2433c", "#e8a840", 11); KD = Small(_k0.ch, 11, .80)

def play(f):
    """everything on the glass"""
    show(1); CAT.location = (.17, -1.60, .03); CAT.rotation_euler = (0, 0, math.pi + .25); TAIL.rotation_euler = (0, .12 * math.sin(f * .28), .25 * math.sin(f * .21)); BO.location = (-.30, -1.50, .03); BO.rotation_euler = (0, 0, 0); CATH.rotation_euler = (-.12, .10 * math.sin(f * .1), key(f, ((COLOR, -.35), (COLOR + 3, .5), (GONE + 2, .5), (GONE + 8, -.6), (BACK + 2, -.6), (GONE2, .3), (GONE2 + 8, .9), (GONE2 + 14, .9), (GONE2 + 20, -.9))))
    R = 0 if f < COLOR else 1.35 * eo((f - COLOR) / 9, 1.6) if f < COLOR + 9 else 9
    for r in CM: r.outputs[0].default_value = R if R else -1
    SNW.default_value = f * 1.7; k = 1 - ss((f - ON) / 4); SNOW.scale.z = max(.001, k); SNOW.hide_render = k < .02
    for i, t in ((1, ON), (0, COLOR)): KNOB[i].rotation_euler = (0, DEG(-50 + 100 * ss((f - t + 5) / 6)), 0)
    N_, F_ = [h for h in HITS if h[1] == "N"], [h for h in HITS if h[1] == "F"]
    for m, H, v, kk, end in ((MN, N_, -.10, 1.08 * KS, None), (MF, F_, 1.06, .74 * KS, None)):
        off = .30 if m is MN else .34; ks = []
        for h in H: ks += [(h[0] - 3, h[2] - off), (h[0] + 5, h[2] - off)]
        if m is MN: ks += [(GONE - 4, -.72), (BACK + 4, -.72), (BOUNCE + 2, -.10), (GONE2 - 4, .45)]
        else: ks += [(GONE, -.1), (BACK + 6, -.1), (GONE2, .4)]
        u = key(f, ks); du = key(f + 1, ks) - key(f - 1, ks); sw = -.5
        for h in H:
            d = f - h[0]
            if -7 <= d < 9: sw = lerp(-.5, -1.2, ss((d + 7) / 4)) if d < -3 else lerp(-1.2, 1.0, ss((d + 3) / 5)) if d < 3 else lerp(1.0, -.5, ss((d - 3) / 6))
        if m is MN and BOUNCE + 3 <= f < BOUNCE + 13: d = f - BOUNCE - 3; sw = lerp(-.5, 1.4, ss(d / 4)) if d < 4 else lerp(1.4, -.5, ss((d - 4) / 5))
        run = min(1, abs(du) * 9); m.set(u, v, kk, sw, run * math.sin(f * 1.1), 1)
        lost = (GONE + 3 < f < BACK) or f > GONE2 + 3; m.h.location.x = .016 * math.sin(f * .45 + (m is MN)) if lost else 0
    p, v, g, h = ball_scr(f); r = BR_(v) * (1 + 1.1 * h); hid = GONE <= f < BACK or f >= GONE2
    BL.location.x, BL.location.z = p.x, p.y; BL.scale = (r, 1, r)
    BL.hide_render = hid          # exactly as white as the line it lies on
    SB2.location.x, SB2.location.z = g.x, g.y - r * .5; SB2.scale = (r, 1, r); SB2.hide_render = hid or f < 262
    for i, o in enumerate(TR):
        q = f - .75 * (i + 1); o.hide_render = hid or (f >= BACK and q < BACK) or q < 262
        if not o.hide_render: pp, vv, _, hh = ball_scr(q); rr = BR_(vv) * (1 + 1.1 * hh) * (.92 - .13 * i); o.location.x, o.location.z = pp.x, pp.y; o.scale = (rr, 1, rr)
    u = (f - COLOR) / 17
    for i, o in enumerate(SPARK):
        h = not 0 < u < 1; o.hide_render = h; [setattr(c, "hide_render", h) for c in o.children]
        if h: continue
        a = DEG(62 + 236 * i / (len(SPARK) - 1)); e = eo(u, 2.6); k = .085 * min(1, u * 7) * (1 - ss((u - .45) / .55)); o.location = SCR + V((math.sin(a) * (.30 + 1.0 * e), -.08, math.cos(a) * (.25 + 1.05 * e) - .5 * u * u)); o.scale = (k,) * 3; o.rotation_euler = (0, u * 3 + i, 0)

# ================================================================ acting, part 1
def aside(f, g):
    """dad and granny: x distance from the middle, and the steps that go with it"""
    x = key(f, ((338, .95), (354, 1.36), (GONE2 - 2, 1.36), (GONE2 + 17, .83))); d = 1.36 - x; m = 1 if 338 < f < 354 or GONE2 - 2 < f < GONE2 + 17 else 0
    return x, ([tuple(q) for q in walk_feet(d / .30 + g, .15, .06)] if m else None)
def around(f):
    b = ball_w(f); mid = SCR + V((0, -.05, .02)); on = ss((f - ON - 1) / 5); tgt = mid.lerp(b, on * .9); ch = ss((f - COLOR - 2) / 4) * (1 - ss((f - CHEER_END + 5) / 7)); t = f - COLOR
    sh = max(0, math.exp(-max(0, f - GONE - 3) / 6)) * (f >= GONE + 3); near = ss((f - GONE - 11) / 9)
    lost = f >= GONE2 + 2; seek = lambda s: SCR + V((.55 * math.sin((f - GONE2) * .17 + s), -.05, .22 * math.cos((f - GONE2) * .13 + 2 * s)))
    def look(a, s=0): return gaze(a, seek(s) if lost else tgt)
    def ex(base, d=0):
        if t + 0 >= 1 and f < CHEER_END - 2: return "shock" if t < 4 + d else "laugh"
        if f < COLOR: return base
        if f < GONE + 2 + d: return "smile"
        if f < GONE + 14 + d: return "shock"
        if f < BACK + 3: return "ct_squint"
        if f < GONE2 + 2 + d: return "ct_awe"
        if f < GONE2 + 9 + d: return "shock"
        return "ct_squint"
    hop = lambda p, h: h * abs(math.sin((f - COLOR - 5 + p) * math.pi / 9)) if COLOR + 5 - p <= f < COLOR + 5 - p + 18 else 0
    # --- dad, at the knobs on the right
    C.ARM_L = .23; xd, lgd = aside(f, 0); xg, lgg = aside(f, .25); nr = ss((f - GONE2 - 2) / 16); yd = lerp(.12, .02, nr); DAD.at(xd, yd, lerp(-58, -48, ch), .03 + hop(0, .13)); kw, k0 = kn_w(1), kn_w(0); h = V((0, -.035, 0))
    rest = W3(DAD, (.17, -.16, .62)); up = W3(DAD, (-.30, -.10, 1.42 + .03 * math.sin(f * .9))); ul = W3(DAD, (.30, -.10, 1.42 + .03 * math.cos(f * .9))); pt = W3(DAD, (-.19, -.19, .86)); chin = W3(DAD, (.07, -.23, .88))
    hr = key(f, ((ON + 5, kw + h), (ON + 16, W3(DAD, (-.16, -.20, .80))), (COLOR - 13, W3(DAD, (-.16, -.20, .80))), (COLOR - 6, k0 + h), (COLOR + 2, k0 + h), (COLOR + 7, up), (CHEER_END - 5, up), (CHEER_END + 6, W3(DAD, (-.20, -.08, .60))), (GONE + 14, W3(DAD, (-.20, -.08, .60))), (GONE + 22, pt)))
    hl = key(f, ((COLOR + 2, rest), (COLOR + 7, ul), (CHEER_END - 5, ul), (CHEER_END + 6, rest), (GONE + 3, rest), (GONE + 7, W3(DAD, (.31, -.06, .98))), (GONE + 14, W3(DAD, (.31, -.06, .98))), (GONE + 22, chin)))
    y, n = look(DAD, .4); y = lerp(y, .25, ch * .9); n = lerp(n, -.12, ch); DAD.pose(f, ex("ct_squint" if f < ON + 2 or COLOR - 12 < f else "smug", 1), armL=hl, armR=hr, look=-1 if ch < .5 else 0, head_yaw=y, legs=lgd, head_nod=n - .10 * sh, lean=.05 + .16 * nr - .16 * sh, head_tilt=.06 * math.sin(f * .3) * ch, bob=-.03 * bump(f, COLOR + 4, 3) - .03 * nr)
    if ON - 8 < f <= ON + 5: reach(f, DAD, ("R", kw + h))
    if COLOR - 6 <= f <= COLOR + 2: reach(f, DAD, ("R", k0 + h))
    # --- granny, left
    C.ARM_L = .20; GR.at(-xg, lerp(.10, .02, nr), lerp(56, 40, ch), .03 + hop(4, .11)); on_h = lambda s: W3(GR, (s * .16, -.13, .60)); gu = lambda s: W3(GR, (s * .29, -.10, 1.34 + .04 * math.sin(f * .9 + s))); ck = lambda s: W3(GR, (s * .25, -.12, .97))
    g_ = lambda s: key(f, ((COLOR + 1, on_h(s)), (COLOR + 6, gu(s)), (CHEER_END - 6, gu(s)), (CHEER_END + 4, on_h(s)), (GONE + 3, on_h(s)), (GONE + 7, ck(s)), (GONE + 16, ck(s)), (GONE + 24, W3(GR, (s * .15, -.17, .66)))))
    y, n = look(GR, 2.2); y = lerp(y, -.2, ch * .9); n = lerp(n, -.12, ch); GR.pose(f, ex("bored" if f < ON + 8 else "neutral", 2), armL=g_(1), armR=g_(-1), look=1 if ch < .5 else 0, head_yaw=y, legs=lgg, head_nod=n - .08 * sh, lean=.04 + .20 * nr - .16 * sh, bob=-.04 * nr, head_tilt=-.07 * math.sin(f * .33) * ch)
    # --- kid, up on the sideboard behind the set
    TOP = TL + TH; kz = SBH + .16 + .11; KD.at(-.46, 1.20, 6, kz + hop(2, .10)); edge = lambda s: V((-.46 + s * .18, .62 + .02 * s, TOP + .03)); ku = lambda s: W3(KD, (s * .30, -.10, 1.40 + .05 * math.sin(f * 1.0 + s * 2)))
    g_ = lambda s: key(f, ((COLOR + 1, edge(s)), (COLOR + 5, ku(s)), (CHEER_END - 4, ku(s)), (CHEER_END + 5, edge(s))))
    y, n = look(KD, 4.0); n = lerp(max(n, .18 + .30 * near), -.12, ch); C.ARM_L = .27; KD.pose(f, ex("ct_awe", 0), armL=g_(1), armR=g_(-1), look=(1 if y > .25 else -1 if y < -.25 else 0), head_yaw=lerp(y * .8, 0, ch), head_nod=n - .2 * sh, lean=.24 * (1 - ch) + .16 * near - .12 * sh, head_tilt=.10 * math.sin(f * .4) * ch, bob=.10 * near)
    # --- mum, behind the set on the right; later she looks in at the back of it
    du = ss((f - DUCK) / 8) * (1 - ss((f - POPUP) / 6)); C.ARM_L = .24; MUM.at(.47 + .05 * du, 1.20, -6, SBH + hop(5, .09) - .72 * du); edge = lambda s: V((.47 + s * .17, .64 + .02 * s, TOP + .03)); mu = lambda s: W3(MUM, (s * (.10 + .10 * abs(math.sin(f * .75))), -.24, 1.02)); edg = lambda s: edge(s).lerp(W3(MUM, (s * .2, -.05, .75)), ss(du * 2.5))
    g_ = lambda s: key(f, ((COLOR + 1, edge(s)), (COLOR + 5, mu(s)), (CHEER_END - 4, mu(s)), (CHEER_END + 5, edge(s)))) if f < DUCK else edg(s)
    y, n = look(MUM, 5.5); n = lerp(max(n, .20 + .10 * near), -.05, ch); MUM.pose(f, "confused" if f > POPUP - 6 else ex("smile", 3), armL=g_(1), armR=g_(-1), look=(1 if y > .25 else -1 if y < -.25 else 0), head_yaw=lerp(y * .8, 0, ch), head_nod=n - .2 * sh, lean=.16 * (1 - ch) + .10 * near - .10 * sh, bob=.06 * near, head_tilt=.14 * ss((f - POPUP - 3) / 5))
    C.ARM_L = .20

# ================================================================ acting, part 2
SITP = lambda dy=0: ((.095, -.225, .135), (-.095, -.225, .135))
def flipk(f):
    """the kid climbs up, tips over the back of the couch and stays there head down"""
    kx = CX[1]; k = KD.k
    if f < UP + 7:
        u = ss((f - UP) / 5); KD.at(kx, lerp(CY, .38, u), lerp(0, 178, u), lerp(SEAT - .437, SEAT, u) + .10 * math.sin(math.pi * u)); return u, 0
    KD.at(kx, .38, 178, SEAT); return 1, max(0, min(1, (f - UP - 7) / 8)) ** 1.2
def couch(f):
    show(2); CAT.location = (-.62, -1.05, .03); CAT.rotation_euler = (0, 0, .30); C.ARM_L = .20
    # who looks where, step by step: never two neighbours the same way
    S = {"mum": (.55, -.75, .80, -.30), "kid": (-.60, .80, -.85, .75), "gr": (.70, -.80, .85, .0), "dad": (-.55, .75, -.85, .60)}
    def hd(n, lag=0): return key(f, [(CUT, S[n][0])] + [q for i, t in enumerate(TURN) for q in ((t + lag - 2, S[n][i]), (t + lag + 3, S[n][i + 1] if i < 2 or n == "gr" else S[n][i]))])
    lk = lambda y: 1 if y > .22 else -1 if y < -.22 else 0; jolt = sum(bump(f, t + 1, 4) for t in TURN); srch = ss((f - UP) / 6)
    # mum: popcorn on her lap
    y = hd("mum"); w = ss((f - UP) / 7); MUM.at(CX[0], CY, 0, SEAT - .556); bw = W3(MUM, (0, -.27, .66)); BO.location = bw; BO.rotation_euler = (.12 * w, 0, 0)
    kern = W3(MUM, (-.25, -.30, 1.06)); hr = key(f, ((UP, bw + V((-.17, 0, .08))), (UP + 6, bw + V((-.05, -.01, .19))), (KERN - 7, bw + V((-.03 + .04 * math.sin(f * 1.2), -.01, .18))), (KERN, kern))); up = ss((f - KERN + 6) / 6)
    MUM.pose(f, "smile" if f < TURN[0] else "confused" if f < UP + 4 else "ct_squint" if f < KERN - 2 else "ct_awe", armL=bw + V((.17, 0, .07)), armR=hr, legs=SITP(), look=lk(lerp(y, 0, w)) if w < 1 or up < .5 else -1, head_yaw=lerp(y, -.35 * up, w), head_nod=.04 + .36 * w * (1 - up), lean=.05 + .10 * w * (1 - up), head_tilt=.05 * jolt); KER.location = hr + V((0, -.02, .045)); KER.scale = (1,) * 3 if f >= KERN - 7 else (.001,) * 3
    # kid: hands on the cushion, then over the back
    y = hd("kid"); u, tip = flipk(f); kx = CX[1]
    if tip <= 0:
        lg = [tuple(V(a).lerp(V(b), u)) for a, b in zip(((.09, -.23, .13), (-.09, -.23, .13)), ((.085, 0, 0), (-.085, 0, 0)))]; g_ = lambda s: W3(KD, (s * .22, -.08, .50)).lerp(W3(KD, (s * .20, -.26, .80)), u)
        KD.pose(f, "smile" if f < TURN[0] else "shock" if f < TURN[1] else "ct_squint", armL=g_(1), armR=g_(-1), legs=lg, look=lk(y) if u < .3 else 0, head_yaw=y * (1 - u), head_nod=.05 + .15 * u, lean=.05 + .25 * u, head_tilt=-.05 * jolt); KD.ch.root.rotation_mode = "XYZ"
    else:
        a = -DEG(158) * tip; kick_ = math.sin(f * 1.15) * ss((tip - .5) * 2); KD.at(0, 0, 178, 0); KD.pose(f, "ct_squint", armL=(.22, -.25, .85), armR=(-.22, -.25, .85), legs=((.15, .16 * kick_, .02 + .06 * abs(kick_)), (-.15, -.16 * kick_, .02 + .06 * abs(kick_))), lean=.3 * (1 - tip), breathe=False)
        hip0 = V((kx, .38, SEAT + .50 * KD.k)); hip1 = V((kx + .02, .96, 1.12)); hip = hip0.lerp(hip1, tip) + V((0, 0, .30 * math.sin(math.pi * tip))); M_ = Matrix.Translation(hip) @ Matrix.Rotation(a, 4, "X") @ Matrix.Rotation(DEG(178), 4, "Z") @ Matrix.Translation(V((0, 0, -.50 * KD.k))); r = KD.ch.root; r.location = M_.to_translation(); r.rotation_euler = M_.to_euler(); bpy.context.view_layer.update()
    # granny: gets out her magnifying glass
    y = hd("gr"); m = ss((f - UP + 4) / 8); C.ARM_L = .20 + .03 * m; sw = .05 * math.sin((f - UP) * .22) * m; GR.at(CX[2], CY, 0, SEAT - .556); lap = W3(GR, (-.13, -.26, .60)); hc = W3(GR, (-.060 + sw, -.46 + .06, 1.17)); hold_ = lerp(0, 1, m); mc = (lap + V((.16, -.05, .17))).lerp(hc + V((0, -.02, 0)), m)
    vis = True; MG.location = mc; MG.rotation_euler = (0, lerp(1.0, .30, m), 0); grip = V(MG.location) + Matrix.Rotation(lerp(1.0, .30, m), 3, "Y") @ V((0, 0, -MR - .11)); EYE.hide_render = False; EYE.scale = (max(.001, ss((m - .45) / .4)),) * 3; IRIS.location = (.030 * math.sin((f - UP) * .35), 0, .008 * math.cos(f * .3))
    GR.pose(f, "smile" if f < TURN[0] else "confused" if f < TURN[2] else "ct_squint", armL=W3(GR, (.17, -.24, .62)), armR=grip if vis else lap, legs=SITP(), look=lk(y * (1 - m)), head_yaw=y * (1 - m) + .4 * sw, head_nod=.03 + .06 * m, lean=.05 + .16 * m, head_tilt=.05 * jolt - .06 * m)
    if m > .9: reach(f, GR, ("R", grip))
    # dad: gets up, pulls out his seat cushion and looks under it
    lf = ss((f - LIFT) / 8); t2 = ss((f - LIFT - 4) / 9); C.ARM_L = .23 + .05 * ss((f - UP) / 6) + .10 * ss(lf * 2.5); y = hd("dad"); u = ss((f - UP + 2) / 7); tn = ss((f - UP - 1) / 7); dx, dy = CX[3] + .02, lerp(CY, -.30, u); DAD.at(dx, dy, lerp(0, -122, tn) + 96 * t2, lerp(SEAT - .556, .035, ss(u * 1.3)) + .05 * math.sin(math.pi * u))
    c0 = V((CX[3], .33, SEAT - .075)); c1 = V((dx, dy + .02, 1.555 + .012 * math.sin(f * .5))); mid = V((CX[3], -.02, 1.05)); cp = c0.lerp(mid, lf).lerp(mid.lerp(c1, lf), lf); wob = .05 * math.sin((f - LIFT) * .5) * lf; CUSH.location = cp; CUSH.rotation_euler = (lerp(0, -.12, lf), wob, DEG(58 * lf + 96 * t2)); Mx = Euler(CUSH.rotation_euler).to_matrix(); gr = lambda s: cp + Mx @ V((-s * lerp(.19, .275, lf), lerp(-.24, 0, lf), -.02))
    kn = lambda s: W3(DAD, (s * .16, -.20, .62)); g_ = lambda s: kn(s) if f < UP + 2 else kn(s).lerp(gr(s), ss((f - UP - 2) / 7)); lg = [tuple(V(a).lerp(V((s * .10, 0, 0)), u)) for a, s in zip(SITP(), (1, -1))]; dip = ss((f - UP - 2) / 6) * (1 - lf)
    DAD.pose(f, "neutral" if f < TURN[0] else "confused" if f < UP else "ct_squint" if f < LIFT + 5 else "worried", armL=g_(1), armR=g_(-1), legs=lg, poles={"L": V((1, .25, -.2 + .2 * lf)), "R": V((-1, .25, -.2 + .2 * lf))}, look=lk(y) if tn < .3 else -1 if t2 < .5 else 0, head_yaw=lerp(lerp(y, 1.38, tn), .10 + .22 * math.sin((f - LIFT) * .28), t2), head_nod=.04 + .22 * dip + .10 * lf, lean=.05 + .36 * dip + .02 * lf, bob=-.17 * dip, head_tilt=.05 * jolt)
    if f >= LIFT: reach(f, DAD, ("L", gr(1)), ("R", gr(-1)))
    C.ARM_L = .20
    # cat
    y = key(f, ((CUT, .6), (TURN[0] - 2, .6), (TURN[0] + 3, -.7), (TURN[1], -.7), (TURN[1] + 5, .75), (TURN[2], .75), (TURN[2] + 5, -.3), (LIFT, -.3), (LIFT + 5, .5))); CATH.rotation_euler = (.0, .05 * math.sin(f * .2), y - .30); TAIL.rotation_euler = (0, .12 * math.sin(f * .28), .25 * math.sin(f * .21))

KICKS += [(COLOR + 1, .6), (LIFT + 1, .25)]
def anim(f):
    fs = lambda: SCR + V((0, -.10, .1)); fc = lambda: V((0, .1, 1.0))
    cams(f, [(F0, 0, 338, (.08, -5.60, 1.68), (.0, .4, .93), 45, (.0, -5.42, 1.66), (.0, .4, .93), 45, -.5, 2.8, fs, .1),
             (334, 24, GONE2 + 1, (-.02, -3.62, 1.36), (-.02, .4, .82), 45, (-.02, -3.44, 1.34), (-.02, .4, .82), 45, .4, 2.8, fs, .1),
             (GONE2, 20, CUT - 1, (.0, -4.80, 1.58), (.0, .4, .92), 45, (.0, -4.68, 1.56), (.0, .4, .92), 45, .4, 2.8, fs, .1),
             (CUT, 0, F1, (.14, -5.62, 1.86), (.05, .3, .92), 45, (.06, -5.42, 1.82), (.05, .3, .95), 45, -.5, 3.2, fc, .1)])
    if f < CUT: play(f); around(f)
    else: couch(f)
if __name__ == "__main__": run(anim, soft=set())
