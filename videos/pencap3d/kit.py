# Pen cap Short: the star (a giant pen with cap and hole), chewable small pens, the ink drop, the puffs of air, the cast. Import after setting BLIGHT, like pc2.
import os, sys, importlib.util as _iu
if len(sys.argv) > 2: os.environ["BSCALE"] = sys.argv[3] if len(sys.argv) > 3 else "1.0"      # the engine reads it while loading
_h = os.path.dirname(os.path.abspath(__file__)); _me = sys.modules.get("kit"); sys.path.insert(1, os.path.join(_h, "..", "barber3d"))
_s = _iu.spec_from_file_location("kit", os.path.join(_h, "..", "barber3d", "kit.py")); _k = _iu.module_from_spec(_s); sys.modules["kit"] = _k; _s.loader.exec_module(_k)      # the old engine has a kit.py too: it gets the name while the engine loads
sys.path.append(os.path.join(_h, "..", "popcorn3d"))
from pc2 import *; from pc2 import _em, _hull, _cyl, _add, _tor
if _me: sys.modules["kit"] = _me
import char3d as C
HOLE = T.flat("hole_dark", "#1b1238"); CAPB = sf("capb", "#2468e8", gloss=.55); CAPL = sf("capl", "#5b9bff", gloss=.4); BARR = sf("barr", "#ffc21f", gloss=.55); BARD = sf("bard", "#f08c1c", gloss=.3); CAPIN = soft("capin", "#17408f", shade=(.6, .55, .8), lo=0., hi=1.2)
SKIN = "#fbf8f4"
def trim_mat(col, *a, **k):
    """plain painted wood for frames and skirtings"""
    c = [int(col[i:i + 2], 16) for i in (1, 3, 5)]; dk = "#%02x%02x%02x" % tuple(int(q * .86) for q in c); n = "pw_" + col[1:]; return T.toon(n, "#ffffff", tex=P.planks(n, col, dk, 3, size=512, knots=False, nails=False, grain=.25))
# ---------------- pen and cap: local +z runs out of the closed end of the cap
def sharp(o, a=40): o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(a)); return o
def ring(name, R, r, z, mat, par, seg=56): o = torus(name, R, r, (0, 0, z), (0, 0, 0), mat, c="noline", seg=seg, rs=8); o.parent = par; o.visible_shadow = False; return o
def cap(name, R=.30, L=.80, hole=True, mat=None, ol=.012, clip=True, seg=64, clip_a=90, depth=None):
    """cap; root at the open rim (z = 0), closed end at z = L with the round hole in its middle. hole=False: plain closed end. clip_a: side of the clip in degrees"""
    e = _em(name); mat = mat or CAPB; rh = R * .36; k = R / .30; t = .035 * k; z1 = L - .05 * k; RT = R * .93
    pr = [(R * .86, 0), (R * 1.0, 0), (R * 1.0, .10 * k), (RT, z1), (RT - .012 * k, z1 + .030 * k), (RT - .045 * k, L), (rh if hole else 0, L)]
    if hole: pr += [(rh, L - .07 * k), (R * .80, L - .09 * k), (R * .86, 0)]
    else: pr += [(0, L - .07 * k), (R * .80, L - .09 * k), (R * .86, 0)]
    b = sharp(lathe(name + "b", pr, mat, "noline", seg)); b.data.materials.append(CAPIN)
    for p in b.data.polygons:
        q = p.center; rr = math.hypot(q.x, q.y); p.material_index = int(q.z < L - .02 * k and rr < R * .88 and (rr < rh * 1.02 or p.normal.xy.dot(q.xy) < 0))
    b.parent = e; _hull(b, ol, taper=.15); ring(name + "r1", R * 1.004, .012 * k, .10 * k, CAPL, e)
    if hole: lip = ring(name + "lp", rh * 1.10, .020 * k, L + .002, CAPL, e); ring(name + "li", rh * .985, .007 * k, L + .002, INKT, e); ring(name + "lo", rh * 1.26, .0055 * k, L + .001, INKT, e)
    ring(name + "sh", RT - .040 * k, .0045 * k, L - .001, INKT, e)
    if clip:
        q = _em(name + "c"); q.parent = e; q.rotation_euler = (0, 0, D2(clip_a)); s = box(name + "cs", L * .70, .030 * k, .10 * k, (0, 0, 0), mat, .012 * k); s.rotation_euler = (0, math.pi / 2, 0); s.location = (R + .075 * k, 0, L - .06 * k - L * .35); s.rotation_euler = (math.pi / 2, math.pi / 2, 0); A(q, s, ol * .8)
        n = box(name + "cn", .13 * k, .10 * k, .07 * k, (R + .02 * k, 0, L - .10 * k), mat, .010 * k); A(q, n, ol * .8); m = T.ell(name + "cm", (.030 * k, .045 * k, .045 * k), (R + .055 * k, 0, L - .06 * k - L * .66), mat, c="noline", seg=18, rings=12); A(q, m, ol * .8)
    return e
def pen(name, R=.30, Lc=.80, L=2.3, hole=True, ol=.012, side=None, seg=64, clip_a=90, mat=None):
    """whole pen; root at the closed end of the cap (z = 0), the barrel runs to z = -L. .cap is the cap's own empty. side = (angle in degrees, distance from the closed end) of the tiny hole in the barrel"""
    e = _em(name); c = cap(name + "cp", R, Lc, hole, mat, ol, True, seg, clip_a); c.parent = e; c.location = (0, 0, -Lc); k = R / .30; rb = R * .82
    if hole: d = _cyl(name + "dk", R * .60, .01 * k, (0, 0, -.12 * k), HOLE); d.parent = e
    b = sharp(lathe(name + "br", [(0, -L + .16 * k), (rb, -L + .16 * k), (rb, -Lc + .06 * k), (0, -Lc + .06 * k)], BARR, "noline", seg)); A(e, b, ol)
    g = sharp(lathe(name + "gr", [(0, -L), (rb * .70, -L), (rb * .84, -L + .03 * k), (rb * .90, -L + .16 * k), (0, -L + .16 * k)], mat or CAPB, "noline", seg)); A(e, g, ol)
    for i, z in enumerate((-L + .30 * k, -L + .37 * k)): ring(f"{name}rg{i}", rb * 1.004, .012 * k, z, BARD, e)
    if side:
        a, z = D2(side[0]), -side[1]; n = V((math.cos(a), math.sin(a), 0)); h = _em(name + "sh"); h.parent = e; h.location = n * (rb + .003) + V((0, 0, z)); h.rotation_mode = "QUATERNION"; h.rotation_quaternion = n.to_track_quat("Z", "Y"); r = .052 * k
        for o in (_cyl(name + "s0", r, .006, (0, 0, .004), HOLE), torus(name + "s1", r * 1.12, .015 * k, (0, 0, .002), (0, 0, 0), BARD, c="noline", seg=32, rs=8), torus(name + "s2", r * 1.42, .006 * k, (0, 0, .0), (0, 0, 0), INKT, c="noline", seg=32, rs=8), torus(name + "s3", r * .98, .006 * k, (0, 0, .008), (0, 0, 0), INKT, c="noline", seg=32, rs=8)): o.parent = h; o.visible_shadow = False
        e["sz"] = z
    return e
def aim(o, pos, d, up=(0, 0, 1), roll=0.):
    """put a pen/cap: its +z along d; the side with angle 90 (local +y) turned toward `up`"""
    z = V(d).normalized(); y = V(up) - z * V(up).dot(z); y = y.normalized() if y.length > 1e-4 else V((0, 1, 0)); x = y.cross(z); m = Matrix((x, y, z)).transposed(); o.rotation_mode = "QUATERNION"; o.location = pos; o.rotation_quaternion = m.to_quaternion() @ Euler((0, 0, roll)).to_quaternion()
def small(name, mat=None, full=True): return pen(name, .026, .11, .30, True, .0042, None, 24, 90, mat) if full else cap(name, .030, .10, True, mat, .0045, True, 24)
COL = {n: sf("pcol" + n, c, gloss=.5) for n, c in (("r", "#e8413a"), ("g", "#22a35a"), ("p", "#8a4fd0"), ("b", "#2468e8"), ("o", "#ff8a1f"), ("k", "#ff6fa3"))}
def mouth(a, z=-.40, x=.012, out=0.): return a.ch.head.matrix_world @ V((x, -RY * .93 - out, RZ * z))
def chew(a, f, pn, side="R", on=1., t=0., other=None, ex=None, rest=None, yaw=0., **k):
    """chews the cap of the small pen pn: closed end between the lips, the hand holds the barrel. on = 0: pen down at `rest` (world hand position)"""
    j = math.sin(f * .55 + t); e_ = ex or (("bs_chewa", "bs_chewb")[int((f + t * 3) // 6) % 2] if on > .6 else "smile"); sx = -1 if side == "R" else 1; oth = "L" if side == "R" else "R"
    k.setdefault("head_nod", .03 * j * on); k.setdefault("head_tilt", .05 * math.sin(f * .11 + t * 2)); a.pose(f, e_, nb=True, **k, **({"arm" + oth: other} if other is not None else {})); Rm = a.ch.head.matrix_world.to_3x3(); w = Rm @ V((sx * (.40 + .10 * j * on), -.72, -.62 + .12 * j * on)); w.normalize()
    end = mouth(a) + w * -.012; g = end + w * .185; d = -w
    if on < 1 and rest is not None: g = V(rest).lerp(g, on); d = V((sx * -.3, -.2, 1)).normalized().lerp(d, on).normalized(); end = g + d * .185
    a.pose(f, e_, nb=True, **k, **{"arm" + side: g + V((0, .0, -.028)), **({"arm" + oth: other} if other is not None else {})}); aim(pn, end, d, (0, 0, 1)); return end
# ---------------- drops and puffs with faces
def _facedecal(name, src, par, z=0., k=1.):
    m = T.decal_mat(name + "_fm", os.path.join(C.FACES, "smile_0_1.png")); bm, _ = C._decal_bm(src); o = T.mesh_obj(name + "_face", bm, m, "noline"); o.parent = par; o.visible_shadow = False; return m.node_tree.nodes["face"]
class Tiny:
    """small creature about .5 high with a face, stick legs and arms: kind 'ink' (blue drop) or 'air' (little cloud). root at its feet"""
    def __init__(s, name, kind="air", col=None, legs=True):
        s.root = _em(name); s.b = _em(name + "_b"); s.b.parent = s.root; s.kind = kind; bm = bmesh.new()
        if kind == "ink":
            m = sf("inkd", "#3fa0ff", gloss=.6); b = T.bm_sphere(1, 40, 28)
            for v in b.verts:
                z = v.co.z; q = max(0, z); w = 1 - .72 * q ** 1.5; v.co = V((v.co.x * .27 * w, v.co.y * .25 * w, z * .235 + .22 * q ** 2.6))
            bm = b
        else:
            m = soft("aird" + (col or "")[1:], col or "#f4fbff", shade=(.66, .80, .98), lo=0., hi=1.25)
            for x, y, z, r in ((0, -.02, 0, .235), (-.20, .03, -.05, .155), (.20, .03, -.05, .155), (-.12, .05, .15, .155), (.10, .05, .17, .165)):
                b = T.bm_sphere(r, 28, 18); vm = {v: bm.verts.new(v.co + V((x, y, z))) for v in b.verts}; [bm.faces.new([vm[v] for v in q.verts]) for q in b.faces]; b.free()
        s.face = _facedecal(name, bm.copy(), s.b); o = T.mesh_obj(name + "_m", bm, m, "noline"); o.parent = s.b; _hull(o, .013, taper=.2); s.cur = None; s.legs = legs; s.seg = []; s.ft = []
        for i in range(8 if legs else 4): q = T.mesh_obj(f"{name}_s{i}", T.bm_cyl(1, 1, 10), INKT, "noline"); q.parent = s.root; s.seg.append(q)
        for i in range(4): q = T.ell(f"{name}_h{i}", (.026,) * 3 if i < 2 else (.028, .045, .020), (0, 0, 0), INKT, c="noline", seg=12, rings=8); q.parent = s.root; s.ft.append(q)
    def set(s, ex, bl=0, look=0):
        k = f"{ex}_{int(bl)}_{int(look) + 1}.png"
        if k != s.cur: s.face.image = bpy.data.images.load(os.path.join(C.FACES, k), check_existing=True); s.cur = k
    def hide(s): s.root.scale = (0, 0, 0)
    def pose(s, f, pos, ex="smile", yaw=0., k=1., sq=1., nar=1., aL=(.33, -.06, .26), aR=(-.33, -.06, .26), step=0., tilt=0., nod=0., legs=1., look=0, bob=0., seed=0, nb=False):
        """sq stretches it (volume kept), nar squeezes it thin; step = walk phase; arms are local hand points"""
        s.root.location = pos; s.root.rotation_mode = "XYZ"; s.root.rotation_euler = (0, 0, D2(yaw)); s.root.scale = (max(k, 0),) * 3; s.set(ex, int(not nb and (f + seed * 23) % 79 in (0, 1, 2)), look); hb = .145 * legs; zc = hb + .215 * sq + bob
        s.b.location = (0, 0, zc); s.b.scale = (sq ** -.5 * nar, sq ** -.5 * nar, sq); s.b.rotation_euler = (nod, tilt, 0); sh = [(x * .215 * sq ** -.5 * nar, -.02, zc - .02) for x in (1, -1)]
        for i, h in enumerate((aL, aR)):
            h = V(h) + V((0, 0, zc - .34)); a = V(sh[i]); md = (a + h) / 2 + V((0, .02, -.03)); T.stick(s.seg[i * 2], a, md, .0115); T.stick(s.seg[i * 2 + 1], md, h, .0115); s.ft[i].location = h
        for i, x in enumerate((1, -1)):
            ph = step + (0 if i == 0 else .5); y = .07 * math.sin(ph * math.tau) * (step != 0); z = .05 * max(0, math.cos(ph * math.tau)) * (step != 0); a = V((x * .085, 0, zc - .19 * sq)); b = V((x * .085, y, .020 + z))
            if s.legs: md = (a + b) / 2 + V((0, -.012, 0)); T.stick(s.seg[4 + i * 2], a, md, .0115); T.stick(s.seg[5 + i * 2], md, b, .0115); s.ft[2 + i].location = b + V((0, -.014, 0)); s.ft[2 + i].scale = (1,) * 3 if legs > .3 else (0,) * 3
            else: s.ft[2 + i].scale = (0,) * 3
def suitcase(name, col="#c9653a"): e = _em(name); m = sf("suit" + col[1:], col); A(e, box(name + "b", .17, .06, .12, (0, 0, -.085), m, .012), .008); A(e, torus(name + "h", .026, .007, (0, 0, -.020), (math.pi / 2, 0, 0), INKT, c="noline", seg=18, rs=6), 0); A(e, box(name + "s", .025, .066, .124, (.045, 0, -.085), GLD, .004), 0); A(e, box(name + "t", .025, .066, .124, (-.045, 0, -.085), GLD, .004), 0); return e
def sign(name, text, w, h, bg, fg, frame=None, k=.74, sp=.06, on=None, depth=.05):
    """short sign: painted front on a rounded board; root in its middle, front to -y"""
    e = _em(name); A(e, box(name + "b", w + .06, depth, h + .06, (0, 0, 0), frame or GLD, .02), .010); picture(name + "p", tex("pk_" + name, (int(700 * w / h * .5) + 40, 350), lambda d, S: (d.rectangle((0, 0, *S), fill=bg), word(d, S, text, fg, k, sp))), w, h, (0, -depth / 2 - .008, 0), e); return e
def glasses(ch, col=INK):
    m = T.flat("gls" + col[1:], col); bv = C.BVHTree.FromBMesh(C._head_bm()); y = -RY * 1.02
    for s in (-1, 1): q = torus(f"{ch.name}_gl{s}", .072, .0075, (s * .070 + .004, y - .012, -.004), (math.pi / 2, 0, 0), m, c="noline", seg=32, rs=8); q.parent = ch.head; q.visible_shadow = False
    q = rod(ch.name + "_glb", V((-.006, y - .014, .008)), V((.014, y - .014, .008)), .0075, m, c="noline"); q.parent = ch.head
def bun(ch, col): m = soft("bun" + ch.name, col, shade=(.5, .5, .68), lo=0., hi=1.3, gloss=.2); q = T.ell(ch.name + "_bun", (.10, .095, .095), (0, .05, RZ * 1.18), m, c="chars", seg=24, rings=16); _add(ch, q)
def head_mirror(ch): b = lathe(ch.name + "_hm", [(RX * .955, -.012), (RX * 1.03, -.012), (RX * 1.03, .022), (RX * .96, .022)], soft("hmb", "#3a3f5c"), "noline", 48); b.location = (0, .004, RZ * .56); _add(ch, b, .004); q = _cyl(ch.name + "_hmm", .062, .016, (0, -RY * 1.06, RZ * .66), STEEL2, (math.pi / 2 - .3, 0, 0)); _add(ch, q, .007); q = _cyl(ch.name + "_hmc", .018, .020, (0, -RY * 1.08, RZ * .665), INKT, (math.pi / 2 - .3, 0, 0)); q.parent = ch.head
def coat(ch, col="#fffdf6"):
    """open white coat: two front panels over the shirt"""
    fr = _tor(ch); m = soft("coatw", col, shade=(.78, .78, .92), lo=0., hi=1.2)
    for sx in (-1, 1):
        o = patch(f"{ch.name}_ct{sx}", [(sx * .040, sx * .072, .150), (sx * .026, sx * .088, .10), (sx * .022, sx * .098, .04), (sx * .022, sx * .104, -.03), (sx * .024, sx * .108, -.09), (sx * .028, sx * .102, -.14), (sx * .036, sx * .080, -.17)], fr, .008, m, n=10); o.parent = ch.torso; _hull(o, .0045, taper=0.)
def cross(name, col="#ff2e3a"):
    """big red X standing upright, .5 wide"""
    e = _em(name); m = sf("xred", col, gloss=.3); bm = bmesh.new(); w = .07; P_ = [(w, 0), (.27, .27 - w), (.27 - w, .27), (0, w), (-.27 + w, .27), (-.27, .27 - w), (-w, 0), (-.27, -.27 + w), (-.27 + w, -.27), (0, -w), (.27 - w, -.27), (.27, -.27 + w)]
    a = [bm.verts.new((x, -.035, z)) for x, z in P_]; b = [bm.verts.new((x, .035, z)) for x, z in P_]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % 12], a[(i + 1) % 12])) for i in range(12)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name + "m", bm, m, "noline", smooth=False); A(e, o, .018); return e
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
SITL = ((.09, -.26, .212), (-.09, -.26, .212)); SZ = -.20
# ---------------- cast (same clothes in every scene)
def teacher(name="tt"): a = Act(Char(name, shirt="#ff6a3d", hair="#5a2f22"), 3); tie(a.ch, "#2a3f9a"); return a
def boss(name="mr"): a = Act(Char(name, shirt="#7a45d8", hair="#2b2430", moustache=True), 6); tie(a.ch, "#ffc21f"); return a
def grown(i, name=None):
    """seven grown-ups for class and office"""
    sh, hr, mo = (("#22a35a", "#2b2430", True), ("#ff4f8a", "#d9843a", False), ("#2f7fe0", "#8d8896", True), ("#ffb51f", "#6a3a2a", False), ("#12a8a0", "#b8562e", False), ("#e8413a", "#3a2a30", True), ("#8a5fd8", "#e2c04a", False))[i]; a = Act(Char(name or f"gw{i}", shirt=sh, hair=hr, moustache=mo), 9 + i * 5)
    if i in (2, 4): glasses(a.ch)
    if i in (1, 6): bun(a.ch, hr)
    if i in (0, 5): tie(a.ch, ("#ffc21f", 0, 0, 0, 0, "#fff3cf")[i])
    return a
def doctor(name="dc"): a = Act(Char(name, shirt="#2fb8a8", hair="#8d8896", moustache=True), 12); coat(a.ch); head_mirror(a.ch); return a
def shot(f, shots): cams(f, shots)
def gain(r, g, b):
    """colour of the light over the whole picture (the toon colours ignore the lamp's own colour)"""
    for n in sc.compositing_node_group.nodes:
        if n.bl_idname == "CompositorNodeColorBalance": n.inputs["Color Gain"].default_value = (r, g, b, 1)
if os.environ.get("QUICK"):      # QUICK=1 with PREVIEW=1: rougher and faster motion checks (one sample, small shadow maps, no soft focus)
    def _quick(s, *a): e = s.eevee; e.taa_render_samples = 1; e.shadow_resolution_scale = .5; e.shadow_ray_count = 1; e.shadow_step_count = 1; e.use_raytracing = False; s.camera.data.dof.use_dof = False; s.render.use_simplify = False
    bpy.app.handlers.frame_change_pre.append(_quick)
