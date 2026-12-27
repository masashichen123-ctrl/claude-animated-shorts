# "Who invented cotton candy?" in the Blender look of the popcorn Short: floss clouds, the machines, teeth, dentists and the rest of the cast. Import after setting BLIGHT.
# Built on teddybear3d/tkit.py (rooms and props with their own ink hulls, so no line can flicker). Same person = same clothes in every scene.
import os, sys
_H = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_H, "..", "teddybear3d"))
from tkit import *; from tkit import _em, _hull, _cyl, _add, _tor, _solid
import faces as F
from mathutils import Quaternion
_LK_ = sys.modules["look"].PRESETS
# ================================================================ small helpers
def P3(*a): return V(a)
def pop(u): return 0 if u <= 0 else 1 - math.exp(-5 * u) * math.cos(9 * u) if u < 1.4 else 1.
def face_pt(a, x, z, k=1.0): bpy.context.view_layer.update(); return a.ch.head.matrix_world @ V((x * RX, -RY * k, z * RZ))
def at(o, p, k=1., r=None):
    o.location = p; o.scale = (max(k, 0),) * 3
    if r is not None: o.rotation_euler = r
def par(o, e, ol=0): o.parent = e; _hull(o, ol, taper=0) if ol else None; return o
def off(*os_):
    for o in os_: o.scale = (0, 0, 0)
def track(o, d, roll=0.): o.rotation_mode = "QUATERNION"; o.rotation_quaternion = V(d).normalized().to_track_quat("Z", "Y") @ Quaternion((0, 0, 1), roll)
def drop(f, land, h=1.6, n=9):
    """height above the resting place of something that falls and lands at frame `land` with a small bounce"""
    t = f - land
    if t < 0: return h * (1 - (1 - min(1, -t / n)) ** 2) if t > -n else h
    return .06 * abs(math.sin(t * .55)) * math.exp(-t / 4)
def bob(f, a=.02, w=.35, p=0.): return a * abs(math.sin(f * w + p))
# ================================================================ cotton candy
PINKS = dict(pink=("#ff9ccb", "#ffc3e2", "#f77fb9"), blue=("#8fd4ff", "#c4ebff", "#6bbcf2"), pale=("#ffc4de", "#ffe0ef", "#ffa6cf"))
def wisps(k):
    """painted strands: soft bent strokes, seamless"""
    b, l, dk = PINKS[k]
    def fn(d, S):
        R = random.Random(k); w, h = S; d.rectangle((0, 0, w, h), fill=b)
        for i in range(46):
            x, y, a, L, q = R.uniform(0, w), R.uniform(0, h), R.uniform(-.5, .5), R.uniform(90, 210), R.uniform(-.006, .006); c = (l, l, dk)[i % 3]; W_ = R.choice((7, 9, 12)); pts = []; px, py, aa = x, y, a
            for j in range(12): pts.append((px, py)); px += L / 12 * math.cos(aa); py += L / 12 * math.sin(aa); aa += q * L / 12 * 6
            for ox in (-w, 0, w):
                for oy in (-h, 0, h): d.line([(u + ox, v + oy) for u, v in pts], fill=c, width=W_, joint="curve")
    return tex("cc_wisp_" + k, (512, 512), fn)
FM_ = {k: T.toon("cc_fl_" + k, "#ffffff", tex=wisps(k), shadow=(.86, .62, .90), ao=.35, grad=.55) for k in PINKS}
def floss(name, r=.4, sx=1., sy=.85, sz=1., n=16, seed=1, kind="pink", ol=.013, k=.42, uvk=1.1, seg=22):
    """fluffy cloud of cotton candy round the origin, about r in every direction"""
    R = random.Random(seed); it = [(0, 0, 0, r * .74)]
    for i in range(n): z = 1 - 2 * (i + .5) / n; q = math.sqrt(1 - z * z); a = i * 2.39996 + seed; d = r * R.uniform(.58, .70); it.append((d * q * math.cos(a), d * q * math.sin(a), d * z, r * k * R.uniform(.82, 1.12)))
    o = puffball(name, [(x * sx, y * sy, z * sz, q) for x, y, z, q in it], FM_[kind], ol, uvk, seg); return o
CONEM = mk("cc_cone", "#fff3dc", shade=(.78, .70, .86)); CONES = mk("cc_cones", "#ff6f7d", shade=(.70, .52, .70))
def cone(name, L=.30, r=.055, ol=.007):
    """paper cone, tip at the origin, opening up; a red band"""
    e = _em(name); o = lathe(name + "a", [(0, 0), (.010, 0), (r, L), (r * .8, L), (0, L * .9)], CONEM, "noline", 28, smooth=True); A(e, o, ol); o = lathe(name + "b", [(r * .52 + .004, L * .50), (r * .72 + .004, L * .70), (r * .70, L * .70), (r * .50, L * .50)], CONES, "noline", 28, smooth=True); o.parent = e; return e
class Candy:
    """cotton candy on a paper cone. root = where the hand grips the cone, cone along local +z, cloud on top. c = middle of the cloud (local)"""
    def __init__(s, name, r=.2, L=.30, kind="pink", seed=1, n=16, sz=1.08, sy=.9, ol=.011, cr=.055, sx=1.):
        s.root = _em(name); s.r, s.L = r, L; q = cone(name + "_c", L, cr, ol * .7); q.parent = s.root; q.location = (0, 0, -L * .42); s.cl = floss(name + "_f", r, sx, sy, sz, n, seed, kind, ol); s.cl.parent = s.root; s.c = V((0, 0, L * .58 + r * sz * .80)); s.cl.location = s.c
    def at(s, p, tilt=(0, 0, 0), k=1.): s.root.location = p; s.root.rotation_euler = tilt; s.root.scale = (max(k, 0),) * 3
    def wc(s): bpy.context.view_layer.update(); return s.root.matrix_world @ s.c
class Puffs:
    """loose tufts that fly and shrink away"""
    def __init__(s, name, n=10, r=.05, kind="pink"): s.o = [floss(f"{name}{i}", r * (.8 + .4 * ((i * 7) % 5) / 4), n=6, seed=i + 3, kind=kind, ol=.007, k=.55, uvk=1.6, seg=12) for i in range(n)]
    def reset(s): off(*s.o)
    def burst(s, f, t0, org, v=.02, vz=.03, g=.0012, life=34, ids=None, seed=0, sy=.5, k=1.):
        for i in ids or range(len(s.o)):
            t = f - t0
            if t <= 0 or t > life: continue
            r = random.Random(i * 13 + seed); a = i * 2.4 + seed; q = v * r.uniform(.6, 1.2) * (1 - math.exp(-t / 9)) * 9; p = V(org) + V((q * math.cos(a), q * sy * math.sin(a), (vz * r.uniform(.5, 1.2) * math.sin(a * 1.7 + 1)) * t * .5 + q * .5 * math.sin(a) - g * t * t / 2)); at(s.o[i], p, k * min(1, t / 3) * (1 - ss((t - life + 14) / 14)), (t * .06 + i, t * .05, i))
class Stars:
    def __init__(s, name, n=8, col="#ffe66a"): s.o = [star(f"{name}{i}", col) for i in range(n)]; [_hull(o, .12, taper=0) for o in s.o]
    def reset(s): off(*s.o)
    def ring(s, f, t0, c, r0=.3, dr=.25, k=.05, life=14, a0=0, a1=360, sz=1., ids=None):
        ids = list(ids if ids is not None else range(len(s.o)))
        for j, i in enumerate(ids):
            u = (f - t0 - (j % 3) * .8) / life
            if 0 < u < 1: a = D2(lerp(a0, a1, (j + .5) / len(ids))); at(s.o[i], V(c) + V(((r0 + dr * u) * math.cos(a), 0, (r0 + dr * u) * sz * math.sin(a))), k * math.sin(math.pi * u), (0, u * 1.2 + j, 0))
def glint(s, i, f, t0, p, k=.05, life=12):
    """one star that flashes on a tooth or a mirror"""
    u = (f - t0) / life
    if 0 < u < 1: at(s.o[i], p, k * math.sin(math.pi * u), (0, u * 2.2, 0))
# ================================================================ teeth
TOOTHM = soft("cc_tooth", "#ffffff", shade=(.74, .80, .96), lo=0., hi=1.15, gloss=.7)
def weld(o, vox, it=8, fac=.5):
    m_ = o.modifiers.new("v", "REMESH"); m_.mode = "VOXEL"; m_.voxel_size = vox; m_.use_smooth_shade = True; q_ = o.modifiers.new("s", "SMOOTH"); q_.iterations = it; q_.factor = fac; bpy.context.view_layer.update(); mat = o.data.materials[0]
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; me.materials.clear(); me.materials.append(mat); return o
def _ball(p, r): b = T.bm_sphere(1, 24, 16); b.transform(Matrix.Translation(p) @ Matrix.Diagonal((r[0], r[1], r[2], 1))); return b
def tooth(name, k=.2, ol=.010, mat=None):
    """molar, about 2k high, middle at the origin"""
    o = merged(name, [_ball((sx * .27, sy * .20, .42), (.36, .32, .36)) for sx in (-1, 1) for sy in (-1, 1)] + [_ball((0, 0, .12), (.58, .48, .48))] + [_ball((sx * .28, 0, -.48), (.22, .24, .52)) for sx in (-1, 1)], mat or TOOTHM); weld(o, .05, 10); o.data.transform(Matrix.Scale(k, 4)); _hull(o, ol, taper=.2); return o
def tooth_poly(cx, cy, r):
    """outline of a painted tooth (y down)"""
    p = [(-.62, -.25), (-.60, -.62), (-.32, -.80), (0, -.62), (.32, -.80), (.60, -.62), (.62, -.25), (.50, .10), (.46, .55), (.30, .92), (.16, .60), (0, .28), (-.16, .60), (-.30, .92), (-.46, .55), (-.50, .10)]; q = p
    for _ in range(3): q = [c for a, b in zip(q, q[1:] + q[:1]) for c in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return [(cx + x * r, cy + y * r) for x, y in q]
def paint_tooth(d, cx, cy, r, line=10, face_=False, out="#2a1c3a"):
    q = tooth_poly(cx, cy, r); d.polygon(q, fill="#ffffff"); d.line(q + q[:2], fill=out, width=line, joint="curve")
    if face_: [d.ellipse((cx + s * r * .24 - r * .07, cy - r * .30 - r * .10, cx + s * r * .24 + r * .07, cy - r * .30 + r * .10), fill=out) for s in (-1, 1)]; d.arc((cx - r * .22, cy - r * .28, cx + r * .22, cy + r * .06), 20, 160, fill=out, width=line)
def brush(name, L=.34, col="#ff6f6f", ol=.006):
    """toothbrush: root = grip, handle along +z, bristles towards -y"""
    e = _em(name); m = mk("cc_br" + col[1:], col, gloss=.5); bm = bmesh.new(); par(ib(name + "h", .034, .024, L * 1.25, (0, 0, L * .375), m, .011, 0), e, ol); par(ib(name + "k", .046, .026, L * .30, (0, 0, L * .90), m, .012, 0), e, ol)
    q = ib(name + "b", .036, .050, L * .24, (0, -.032, L * .90), mk("cc_bris", "#f4fbff", shade=(.72, .78, .96)), .006, 0); par(q, e, ol); q = ib(name + "s", .038, .030, L * .08, (0, -.043, L * .90), mk("cc_bris2", "#5cc8f0"), .003, 0); q.parent = e; return e
# ================================================================ faces of this Short (committed in barber3d/faces)
_FD = os.path.join(_H, "..", "barber3d", "faces"); _SQ = lambda lk: .02 + .05 * lk
def _mkface(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(_FD, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"): im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); im.resize((F.S, F.S), Image.LANCZOS).save(p)
def _teeth(im, lk, w=.36, top=.20, h=.27):
    """very white, very wide grin: two rows of teeth"""
    F.open_mouth(im, .03 + .05 * lk, top, w, h, teeth=h * .56, tongue=False); d = ImageDraw.Draw(im); cx = .03 + .05 * lk; m = Image.new("L", im.size, 0); md = ImageDraw.Draw(m); F.poly(md, [(cx - w, top), (cx + w, top)] + F.arc(cx, top, w, h, 0, 180), 255); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); y0 = F.P(0, top + h * .60)[1]
    ld.rectangle((0, y0, F.N, F.N), fill=F.WHITE); ld.line([(0, y0), (F.N, y0)], fill=F.INK, width=int(F.U(.03))); [ld.line([(F.P(cx + k * w * .36, 0)[0], y0), (F.P(cx + k * w * .36, 0)[0], F.N)], fill=F.INK, width=int(F.U(.028))) for k in (-1, 0, 1)]; im.paste(lay, (0, 0), Image.composite(lay.getchannel("A"), Image.new("L", im.size, 0), m))
def _ew(d, b, lk, px=0, py=0, pr=.085, by=-.42, inner=0., r=.20):
    for s in (-1, 1):
        x, y = s * .262 + _SQ(lk), -.06
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x, y, r, r * 1.05, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, x + px + .06 * lk, y + py, pr, pr * 1.1); F.ell(d, x + px + .06 * lk - .026, y + py - .032, .024, .027, fill=F.WHITE)
        F.brow(d, x, by, s, inner, 0, .05)
def _f_shine(im, d, b, lk): [(F.eye_happy(d, s * .262 + _SQ(lk), -.08), F.brow(d, s * .262 + _SQ(lk), -.38, s, -.05, -.02, .05)) for s in (-1, 1)]; _teeth(im, lk)
def _f_teeth(im, d, b, lk): _ew(d, b, lk, 0, 0); _teeth(im, lk)
def _f_narrow(im, d, b, lk):
    for s in (-1, 1):
        x = s * .262 + _SQ(lk)
        if b: F.eye_closed(d, x, 0)
        else: F.eye_lidded(im, x, -.02, s, lk, heavy=.56, tilt=-9, rx=.115, ry=.15)
        F.brow(ImageDraw.Draw(im), x, -.27, s, .10, -.05, 0, w=F.BW * 1.15)
        F.stroke(ImageDraw.Draw(im), F.arc(x, .06, .12, .05, 20, 160), .045, taper=.4)
    F.stroke(ImageDraw.Draw(im), [(-.12, .42), (.02, .375), (.17, .40)], F.MW, taper=.4)
def _f_whistle(im, d, b, lk): _ew(d, b, lk, .055 * (lk or 1), -.075, .075, -.44, -.04); F.ell(d, .05 + .05 * lk, .37, .075, .085, fill=F.INK); F.ell(d, .05 + .05 * lk, .375, .035, .045, fill=F.MOUTH)
def _f_munch(im, d, b, lk): [(F.eye_happy(d, s * .262 + _SQ(lk), -.08), F.brow(d, s * .262 + _SQ(lk), -.36, s, 0, 0, .05), F.ell(d, s * .47 + .03, .24, .13, .10, fill=(255, 158, 160, 255))) for s in (-1, 1)]; F.stroke(d, [(-.10, .33), (-.03, .37), (.03, .33), (.10, .37), (.17, .33)], F.MW, taper=.5)
for _n, _fn in (("cc_shine", _f_shine), ("cc_teeth", _f_teeth), ("cc_narrow", _f_narrow), ("cc_whistle", _f_whistle), ("cc_munch", _f_munch)): _mkface(_n, _fn)
# ================================================================ the cast
MIRM = soft("cc_mir", "#dff0fb", shade=(.62, .70, .92), lo=0., hi=1.1, gloss=.9); BANDM = mk("cc_band", "#5a4a8a")
def headmirror(ch, up=.62, tilt=.35, hair="#5a3a2a"):
    """dentist's round head mirror on a band; ch.mir = the mirror's empty (its -y is the shiny side)"""
    b = lathe(ch.name + "_hmb", [(RX * 1.075, -.018), (RX * 1.105, -.018), (RX * 1.095, .020), (RX * 1.065, .020)], BANDM, "noline", 48); b.scale.y = .97; b.rotation_euler = (.20, 0, 0); b.location = (0, .004, RZ * .60); _add(ch, b, .006)
    u_ = lathe(ch.name + "_hmu", [(RX * 1.050, -.004), (RX * 1.050, .022), (RX * .93, .078), (RX * .80, .078), (RX * .80, -.004)], mk("hmu" + hair[1:], hair), "noline", 48, smooth=True); u_.scale.y = .97; u_.rotation_euler = (.20, 0, 0); u_.location = b.location; u_.parent = ch.head      # hair under the band: no white gap
    e = _em(ch.name + "_mir"); e.parent = ch.head; e.location = (0, -RY * 1.02, RZ * up); e.rotation_euler = (-tilt, 0, 0); A(e, _cyl(ch.name + "_mi1", .098, .022, (0, 0, 0), GOLD, X90), .007); q = _cyl(ch.name + "_mi2", .082, .010, (0, -.012, 0), MIRM, X90); q.parent = e; q.visible_shadow = False
    q = _cyl(ch.name + "_mi3", .017, .012, (0, -.0135, 0), INKM, X90); q.parent = e; q.visible_shadow = False
    for i, (x, w) in enumerate(((-.036, .012), (-.014, .006))): g = box(f"{ch.name}_mig{i}", w, .004, .085 - .02 * i, (x, -.0185, .012), flatm("mig", "#ffffff"), .0015); g.rotation_euler = (0, .5, 0); g.parent = e; g.visible_shadow = False
    ch.mir = e; return e
def coat(ch, col, trim="#ffffff", badge_=True):
    """dentist's jacket: skirt, standing collar, buttons down one side, a little tooth on the chest"""
    fr = _tor(ch); o = skirt(ch, col, -.045, .185, .168); m = mk("ct" + trim[1:], trim)
    k = lathe(ch.name + "_col", [(.070, -.016), (.088, -.016), (.080, .020), (.064, .020)], m, "noline", 28, smooth=True); k.scale.y = .86; k.location = (0, 0, .172); k.parent = ch.torso; _hull(k, .004, taper=0)
    for i in range(4): z = .125 - .052 * i; q = _cyl(f"{ch.name}_cb{i}", .0125, .012, (.052, fr(.052, z) - .005, z), GOLD, X90); q.parent = ch.torso; _hull(q, .003, taper=0)
    if badge_: q = tooth(ch.name + "_tb", .030, .0045); q.location = (-.050, fr(-.050, .070) - .012, .068); q.rotation_euler = (0, 0, -.35); q.parent = ch.torso
def beard(ch, col="#8a4f2a"):
    """full round chin beard that leaves the mouth free, with side whiskers"""
    m = mk("cc_bd" + col[1:], col, shade=(.62, .50, .68)); P_ = []
    for i in range(17):
        t = i / 16 * 2 - 1; a = t * 1.36; ca = math.cos(a); x = RX * 1.0 * math.sin(a); z = -RZ * 1.00 * ca ** .75 - .004; y = -RY * (.50 * ca + .22); r = .030 + .022 * ca; P_.append(_ball((x, y, z), (r, r * .9, r * 1.10)))
    for i in range(5): t = (i - 2) / 2; P_.append(_ball((t * .075, -RY * .52, -RZ * 1.14 - .030 * (1 - t * t)), (.042, .040, .046)))
    o = merged(ch.name + "_bd", P_, m); weld(o, .011, 5); _add(ch, o, .010)
def paperhat(ch, col="#fff6e4", band="#ff5f7a"):
    """candy maker's folded paper hat (flat boat shape); ch.hat = its empty, so it can fly off"""
    e = _em(ch.name + "_phe"); e.parent = ch.head; e.location = (0, .012, RZ * .60); m = mk("cc_ph" + col[1:], col, shade=(.78, .72, .88)); bm = bmesh.new(); N = 40; R = []
    for r_, z, q in ((.0, -.01, 0), (.98, -.01, 0), (1.03, .06, 0), (1.05, .155, .06), (.86, .165, .06), (.70, .13, .03), (.0, .125, .02)): R.append([bm.verts.new((RX * r_ * math.cos(math.tau * i / N), RY * r_ * math.sin(math.tau * i / N) * .96, z + q * abs(math.cos(math.tau * i / N)) ** 3)) for i in range(N)])
    for p, q in zip(R, R[1:]): [bm.faces.new((p[i], p[(i + 1) % N], q[(i + 1) % N], q[i])) for i in range(N)]
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(ch.name + "_ph", bm, m, "noline"), .011)
    b = lathe(ch.name + "_phb", [(RX * .99, .000), (RX * 1.045, .000), (RX * 1.06, .050), (RX * 1.0, .050)], mk("cc_phb" + band[1:], band), "noline", 48); b.scale.y = .92; A(e, b, .005); ch.hat = e; e["z0"] = RZ * .60; return e
def dentist(name="dt", seed=4): a = Act(Char(name, shirt="#54d3c2", hair="#5a3a2a"), seed); coat(a.ch, "#54d3c2"); headmirror(a.ch, .80); return a               # today's dentist: mint jacket
def kid(name="kd", seed=7): return Act(Char(name, shirt="#ffc42e", stripes="#ff7a45", hair="#6a3a22", scale=.86), seed)                                          # today's kid: yellow with orange stripes
def morrison(name="mo", seed=2): a = Act(Char(name, shirt="#f4e6c8", hair="#8a4f2a"), seed); coat(a.ch, "#f4e6c8", "#c8483c"); beard(a.ch); headmirror(a.ch, .80, hair="#8a4f2a"); return a      # Dr William Morrison: cream jacket, beard
def wharton(name="wh", seed=9): a = Act(Char(name, shirt="#e8404f", stripes="#fff3dc", hair="#3a2430", hair_style="none", moustache=True), seed); apron(a.ch, "#fff6e4"); paperhat(a.ch); return a      # the candy maker: red stripes, apron, paper hat
def lascaux(name="la", seed=5): a = Act(Char(name, shirt="#5f9cf0", hair="#241c30", moustache=True), seed); coat(a.ch, "#5f9cf0", "#fff3dc"); headmirror(a.ch, .80, hair="#241c30"); return a      # the second inventor: blue jacket, black hair, small moustache
# ================================================================ the machine of 1897 and its boxes
STL = mk("cc_steel", "#cfd9ea", shade=(.56, .58, .84), gloss=.6); STLI = mk("cc_steeli", "#b3c0d8", shade=(.56, .58, .84), gloss=.4); BRS = mk("cc_brass", "#ffc13a", shade=(.74, .50, .46), gloss=.7); RDM = mk("cc_mred", "#e2433f", shade=(.64, .44, .66), gloss=.35); GRN = mk("cc_mgrn", "#2f9d8a", shade=(.54, .54, .78), gloss=.3)
HOLE = flatm("cc_hole", "#4a2338"); HGL = flatm("cc_hgl", "#ffb03a", 1.1)
class Machine:
    """round bowl on an iron stand; front to -y, root on the floor. Parts (empties): base, motor, bowl, head (spins), hat of the head. rim at z = 1.00, bowl radius .46"""
    Z = .80; R = .46
    def __init__(s, name="mc", legs=True):
        s.root = _em(name); s.p = {}
        for k, z in (("base", 0), ("motor", .36), ("bowl", s.Z), ("head", s.Z + .04)): e = _em(f"{name}_{k}"); e.parent = s.root; e.location = (0, 0, z); e["z"] = z; s.p[k] = e
        b = s.p["base"]; A(b, lathe(name + "b1", [(0, -.05), (.34, -.05), (.34, .03), (.28, .07), (.12, .12), (.075, .20), (.075, .40), (0, .40)], RDM, "noline", 40, smooth=False), .010)
        for i in range(3): a = D2(-90 + 120 * i); q = torus(f"{name}bt{i}", .10, .016, (.17 * math.cos(a), .17 * math.sin(a), .20), (math.pi / 2, 0, a), BRS, c="noline", seg=28, rs=8); A(b, q, .005)
        m = s.p["motor"]; A(m, lathe(name + "m1", [(0, -.01), (.15, -.01), (.20, .03), (.20, .25), (.15, .30), (.09, .33), (.09, .47), (0, .47)], GRN, "noline", 40, smooth=False), .010); A(m, lathe(name + "m2", [(.196, .055), (.216, .055), (.216, .095), (.196, .095)], BRS, "noline", 40), .005); A(m, lathe(name + "m3", [(.196, .185), (.216, .185), (.216, .225), (.196, .225)], BRS, "noline", 40), .005)
        s.wh = _em(name + "_wh"); s.wh.parent = m; s.wh.location = (.27, -.02, .14); A(s.wh, torus(name + "w1", .115, .018, (0, 0, 0), (0, math.pi / 2, 0), BRS, c="noline", seg=32, rs=8), .006); [A(s.wh, rod(f"{name}w2{i}", V((0, .105 * math.cos(D2(60 * i)), .105 * math.sin(D2(60 * i)))), V((0, -.105 * math.cos(D2(60 * i)), -.105 * math.sin(D2(60 * i)))), .010, BRS, c="noline"), .004) for i in range(3)]; A(m, rod(name + "w3", V((.18, -.02, .14)), V((.30, -.02, .14)), .020, IRONP, c="noline"), .005)
        o = s.p["bowl"]; q = lathe(name + "o1", [(0, -.03), (.25, -.03), (.40, .03), (s.R, .175), (s.R + .012, .20), (s.R - .016, .20), (s.R - .035, .17), (.375, .05), (.24, .0), (0, .0)], STL, "noline", 56, smooth=True); q.data.materials.append(STLI); A(o, q, .010); A(o, torus(name + "o2", s.R, .020, (0, 0, .195), (0, 0, 0), BRS, c="noline", seg=56, rs=10), .006)
        h = s.p["head"]; A(h, lathe(name + "h1", [(0, 0), (.095, 0), (.105, .02), (.105, .12), (.085, .14), (.055, .14), (.05, .10), (0, .10)], BRS, "noline", 32, smooth=False), .007)
        for i in range(12): a = math.tau * i / 12; q = _cyl(f"{name}hh{i}", .011, .008, (.106 * math.cos(a), .106 * math.sin(a), .072), HOLE, (0, math.pi / 2, a)); q.parent = h; q.visible_shadow = False
    def set(s, k, dz=0, sq=1., rot=0.): e = s.p[k]; e.location = (0, 0, e["z"] + dz); e.scale = (sq ** -.5, sq ** -.5, sq); e.rotation_euler = (0, 0, rot)
    def spin(s, a): s.p["head"].rotation_euler = (0, 0, a); s.wh.rotation_euler = (a * .4, 0, 0)
def candybox(name, k=1., open_=True, kind="pink", c=.21):
    """small box of floss, striped, no lettering; root = middle of its bottom"""
    e = _em(name)
    def fn(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#fff6e4"); [d.rectangle((w * i / 5, 0, w * (i + .5) / 5, h), fill="#ff6f8d") for i in range(5)]; d.ellipse((w * .24, h * .22, w * .76, h * .78), fill="#fff6e4", outline="#e0486a", width=10); d.ellipse((w * .36, h * .36, w * .64, h * .60), fill="#ff9ccb")
    m = T.toon("cc_box", "#ffffff", tex=tex("cc_boxp", (400, 400), fn), shadow=(.74, .62, .84), ao=False, grad=.4); q = box(name + "b", c, c * .8, c, (0, 0, c / 2), m, 0); uvplane(q); A(e, q, .007)
    if open_: q = floss(name + "f", c * .62, 1., .8, .72, 9, len(name) + 2, kind, .007, .46, 1.6, 14); q.parent = e; q.location = (0, 0, c * 1.12)
    e.scale = (k,) * 3; return e
def bakebox(name="cbx", **k): e = candybox(name, **k); me = bakee_(e, name + "m"); return me
class _B_: pass
def bakee_(e, name): q = _B_(); q.root = e; bpy.context.view_layer.update(); me = bake(q, name); [bpy.data.objects.remove(o) for o in [*e.children_recursive, e]]; return me
def quarter(name, r=.12):
    """silver coin with a star, face to -y (no real coin's picture)"""
    e = _em(name); A(e, _cyl(name + "a", r, r * .20, (0, 0, 0), STL, X90), .008); q = torus(name + "r", r * .86, r * .050, (0, -r * .10, 0), X90, STLI, c="noline", seg=40, rs=8); q.parent = e; o = star(name + "s", "#8fa2c8"); d = max(o.dimensions) or 1; o.scale = (r * 1.15 / d,) * 3; o.location = (0, -r * .115, 0); o.parent = e; return e
def skyboard(name, y, w, h, z, cs, clouds=()):
    def fn(d, S):
        gradient(d, S, *cs)
        for cx, cy, r in clouds:
            for dx, dy, q in ((-1.1, .15, .62), (-.45, -.2, .85), (.35, -.28, .92), (1.05, .12, .66), (0, .2, .8)): x, y_, R_ = (cx + dx * r * .08) * S[0], (cy + dy * r * .08 * S[0] / S[1]) * S[1], q * r * .08 * S[0]; d.ellipse((x - R_, y_ - R_ * .8, x + R_, y_ + R_ * .8), fill="#ffffff")
    return pic(name, tex("cc_" + name + "3", (3072, int(3072 * h / w)), fn), w, h, (0, y, z), em=1., d=.05)
