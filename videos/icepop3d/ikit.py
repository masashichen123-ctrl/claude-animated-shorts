# "Who invented the ice pop?" in the Blender look of the popcorn Short: the ice pop, frost, time of day, tongue, cast. Import after setting BLIGHT.
# (called ikit.py because barber3d/kit.py is imported under the name "kit" by the shared chain)
import os, sys
_H = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_H, "..", "popcorn3d")); sys.path.insert(0, _H)
from PIL import Image as _PI
def _save(im, fp, *a, _o=_PI.Image.save, **k):      # several render processes paint the same texture files: write aside, then swap in
    if not (isinstance(fp, str) and fp.endswith(".png")): return _o(im, fp, *a, **k)
    q = f"{fp}.{os.getpid()}.png"; _o(im, q, *a, **k); os.replace(q, fp)
_PI.Image.save = _save
from pc2 import *; from pc2 import _em, _hull, _cyl, _add, _tor
import numpy as np
from cast3d import _bvh
PO.P["vig"] = .06; C.ARM_L = .24; HULLM = C._ink_hull_mat(); X90 = (math.pi / 2, 0, 0); CREAMT = T.toon("ip_cream", "#fff2dc", shadow=(.74, .68, .88))
# ================================================================ light, frost and time of day
def light(d, energy=None, col=None):
    """turn the key light: d = direction it shines to; energy 1 = normal"""
    sun.rotation_euler = V(d).normalized().to_track_quat("-Z", "Y").to_euler()
    if energy is not None: sun.data.energy = T.KEY * energy
    if col is not None: sun.data.color = T.hexrgb(col)[:3] if isinstance(col, str) else col
def _knob(name, kind):
    """one number or colour that many materials share, so it can be animated without building them again"""
    g = bpy.data.node_groups.new(name, "ShaderNodeTree"); g.interface.new_socket("v", in_out="OUTPUT", socket_type="NodeSocketColor" if kind == "RGB" else "NodeSocketFloat"); n = g.nodes.new("ShaderNodeRGB" if kind == "RGB" else "ShaderNodeValue"); o = g.nodes.new("NodeGroupOutput"); g.links.new(n.outputs[0], o.inputs[0]); n.outputs[0].default_value = (1, 1, 1, 1) if kind == "RGB" else 0.; return g, n.outputs[0]
AMBG, AMB = _knob("ip_amb", "RGB"); FROG, FRO = _knob("ip_frost", "V"); ICEG, ICEA = _knob("ip_ice", "RGB")
def _grp(N, g): n = N.new("ShaderNodeGroup"); n.node_tree = g; return n.outputs[0]
SELF = {"limb_ink", "char_outline"}                       # materials that keep their colour at night
FLOORS = {"po_floor"}
def tinted(frost=(), skip=()):
    """call once when everything is built: every painted material follows AMB; those named in frost also grow white frost with FRO (0..1), tops first, in creeping patches"""
    for m in bpy.data.materials:
        if m.name in SELF or m.name in skip or m.name.startswith(("ice_", "lit_", "sky_")) or not m.node_tree: continue
        N, L = m.node_tree.nodes, m.node_tree.links; em = next((n for n in N if n.bl_idname == "ShaderNodeEmission"), None)
        if em is None: continue
        i = em.inputs["Color"]; src = i.links[0].from_socket if i.is_linked else tuple(i.default_value)
        if any(m.name.startswith(q) for q in frost):
            ge = N.new("ShaderNodeNewGeometry"); no = N.new("ShaderNodeTexNoise"); fl = m.name in FLOORS; no.inputs["Scale"].default_value = 1.6 if fl else 5.; no.inputs["Detail"].default_value = 2. if fl else 4.; no.inputs["Roughness"].default_value = .5 if fl else .58; L.new(ge.outputs["Position"], no.inputs["Vector"])
            sp = N.new("ShaderNodeSeparateXYZ"); L.new(ge.outputs["Normal"], sp.inputs[0]); M_ = lambda op, a, b=None: T._math(N, L, op, a, b)
            top = M_("ADD", M_("MULTIPLY", M_("SUBTRACT", 1., sp.outputs["Z"]), .46), .02 if fl else 0.); th = M_("ADD", M_("ADD", M_("MULTIPLY", no.outputs[0], 1.1), top), -.12)
            mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"; L.new(M_("SUBTRACT", M_("MULTIPLY", _grp(N, FROG), 1.05), th), mr.inputs[0]); mr.inputs[1].default_value = -.02; mr.inputs[2].default_value = .34 if fl else .18; mr.inputs[4].default_value = .60 if fl else .88
            bw = N.new("ShaderNodeRGBToBW"); (L.new(src, bw.inputs[0]) if not isinstance(src, tuple) else None); wh = T._mix(N, L, T.hexrgb("#9fc4ee"), T.hexrgb("#f4fbff"), M_("MULTIPLY", bw.outputs[0], 2.6, ) if not isinstance(src, tuple) else 1.)
            src = T._mix(N, L, src, wh, mr.outputs[0])
        L.new(T._mix(N, L, src, _grp(N, AMBG), 1., "MULTIPLY"), i)
def selflit(name, col, s=1., alpha=None): return T.flat("lit_" + name, col, s, alpha)
# ================================================================ the ice pop
TAU = math.tau
def pop_r(u, a, n, fl):
    """outline of the pop: u = 0 foot .. 1 top, a = angle; grooved like the inside of a ribbed glass"""
    r = lerp(.80, .965, u); e = .10
    if u < e: r *= .80 + .20 * math.sqrt(max(0, 1 - (1 - u / e) ** 2))
    if u > .965: r *= 1 - .05 * ((u - .965) / .035) ** 2
    g = 1 - abs(math.cos(n * a / 2)) ** .75; return r * (1 - fl * g * min(1, u / .10) * min(1, max(0, (1 - u) / .05)))
def pop_mesh(name, r, h, mat, n=12, fl=.075, k=1., flip=False, dome=.03, seg=8, u0=0., u1=1.):
    bm = bmesh.new(); us = [0, .012, .03, .06, .10, .2, .35, .5, .65, .8, .92, .965, .985, 1.]; us = [u for u in us if u0 <= u <= u1]; R = []; m = n * seg
    for u in us: R.append([bm.verts.new((k * r * pop_r(u, TAU * i / m, n, fl) * math.cos(TAU * i / m), k * r * pop_r(u, TAU * i / m, n, fl) * math.sin(TAU * i / m), max(h * u, .012 * h * flip))) for i in range(m)])
    for p, q in zip(R, R[1:]):
        for i in range(m): bm.faces.new((p[i], p[(i + 1) % m], q[(i + 1) % m], q[i]))
    for ring, z, s in ((R[0], .012 * h * flip, 1), (R[-1], h * (1 + dome), -1)):
        in_ = [bm.verts.new((v.co.x * .55, v.co.y * .55, lerp(v.co.z, z, .75))) for v in ring]; c = bm.verts.new((0, 0, z))
        for i in range(m): bm.faces.new((ring[i], ring[(i + 1) % m], in_[(i + 1) % m], in_[i])); bm.faces.new((in_[i], in_[(i + 1) % m], c))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if flip: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    return T.mesh_obj(name, bm, mat, "noline")
def _hx(c): return T.hexrgb(c)
def ice_mats(key, deep, mid, lite, pale, h, r):
    """two layers: the opaque far wall of the ice seen from inside (glowing, broken into facets), and the clear front wall (rim light, cracks). h, r = size of the pop, so the pattern scales with it"""
    b, f = f"ice_{key}_b", f"ice_{key}_f"; mb = bpy.data.materials.get(b)
    if mb: return mb, bpy.data.materials[f]
    mb = bpy.data.materials.new(b); mf = bpy.data.materials.new(f)
    for m, front in ((mb, False), (mf, True)):
        m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; [N.remove(n) for n in list(N)]; M_ = lambda op, a, b=None, cl=False: T._math(N, L, op, a, b, cl); out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission")
        tc = N.new("ShaderNodeTexCoord"); vm = N.new("ShaderNodeVectorMath"); vm.operation = "SCALE"; L.new(tc.outputs["Object"], vm.inputs[0]); vm.inputs["Scale"].default_value = 1 / r; P_ = vm.outputs[0]; sp = N.new("ShaderNodeSeparateXYZ"); L.new(P_, sp.inputs[0]); z = M_("MULTIPLY", sp.outputs["Z"], r / h)
        lw = N.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = .5; fc = lw.outputs["Facing"]
        def vor(scale, feat, sq=1.):
            mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (scale, scale, scale * sq); L.new(P_, mp.inputs[0]); v = N.new("ShaderNodeTexVoronoi"); v.feature = feat; v.inputs["Scale"].default_value = 1.; L.new(mp.outputs[0], v.inputs["Vector"]); return v
        def ramp(x, *st):
            q = N.new("ShaderNodeValToRGB"); q.color_ramp.interpolation = "EASE"; E_ = q.color_ramp.elements
            while len(E_) < len(st): E_.new(.5)
            for e, (p, c) in zip(E_, st): e.position = p; e.color = _hx(c) if isinstance(c, str) else (c, c, c, 1)
            L.new(x, q.inputs[0]); return q.outputs[0]
        if not front:
            v = vor(1.35, "F1", .62); sc_ = N.new("ShaderNodeSeparateColor"); L.new(v.outputs["Color"], sc_.inputs[0]); fa = M_("MULTIPLY", M_("SUBTRACT", sc_.outputs[0], .5), .34); no = N.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 1.1; L.new(P_, no.inputs["Vector"])
            t = M_("ADD", M_("ADD", M_("MULTIPLY", z, .50), fa), M_("ADD", M_("MULTIPLY", no.outputs[0], .30), M_("MULTIPLY", M_("SUBTRACT", .5, fc), .30))); col = ramp(t, (0., deep), (.30, mid), (.62, lite), (.98, pale))
            m.use_backface_culling = True; al = None
        else:
            v = vor(1.15, "DISTANCE_TO_EDGE", .55); cr = ramp(v.outputs["Distance"], (0., 1.), (.022, .55), (.045, 0.)); no = N.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 1.6; L.new(P_, no.inputs["Vector"]); cr = M_("MULTIPLY", cr, M_("MULTIPLY", M_("SUBTRACT", no.outputs[0], .42), 4., True), True)
            fr = N.new("ShaderNodeTexNoise"); fr.inputs["Scale"].default_value = 5.; fr.inputs["Detail"].default_value = 4.; L.new(P_, fr.inputs["Vector"]); fz = N.new("ShaderNodeMapRange"); fz.interpolation_type = "SMOOTHSTEP"; L.new(M_("ADD", z, M_("MULTIPLY", M_("SUBTRACT", fr.outputs[0], .5), .30)), fz.inputs[0]); fz.inputs[1].default_value = .90; fz.inputs[2].default_value = 1.02; frost = fz.outputs[0]
            rim = ramp(fc, (0., .10), (.45, .16), (.68, .55), (.80, .30), (1., .72)); col = ramp(fc, (0., pale), (.45, lite), (.68, pale), (.82, mid), (1., deep)); white = M_("MAXIMUM", M_("MULTIPLY", cr, .75), M_("MULTIPLY", frost, .85)); col = T._mix(N, L, col, _hx("#ffffff"), white); al = M_("MAXIMUM", rim, white)
        L.new(T._mix(N, L, col, _grp(N, ICEG), 1., "MULTIPLY"), em.inputs["Color"])
        if al is None: L.new(em.outputs[0], out.inputs[0])
        else: tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); L.new(al, mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); m.surface_render_method = "BLENDED"; m.use_backface_culling = True
    return mb, mf
FLAV = dict(cherry=("#96063c", "#e3124f", "#ff3f62", "#ff9f94"), orange=("#c2410a", "#ff7a1a", "#ffa640", "#ffe3a0"), lime=("#1c8a3c", "#3fc84a", "#8ee85a", "#e6ffb0"), blue=("#1746b8", "#2f86f5", "#5cc0ff", "#d0f4ff"), grape=("#5a1fa8", "#9246e6", "#bf83ff", "#f0d6ff"), lemon=("#c98a00", "#ffc81f", "#ffe45c", "#fffbc8"))
GLINTM = selflit("glint", "#ffffff", 1.15); SHINE = selflit("shine", "#ffffff", 1.05, .80); WOODS = soft("ip_stick", "#f0c184", shade=(.72, .56, .60), lo=0., hi=1.2); WOODE = soft("ip_sticke", "#d79a5a", shade=(.70, .54, .60), lo=0., hi=1.2)
def flatstick(name, w, t, z0, z1, mat, ol):
    """the flat wooden stick with a round end on top"""
    bm = bmesh.new(); pts = [(w / 2 * c, z1 - w / 2 + w / 2 * s) for c, s in ((math.cos(math.pi * i / 14), math.sin(math.pi * i / 14)) for i in range(15))] + [(-w / 2, z0), (w / 2, z0)]; F_ = [[bm.verts.new((x, y, z)) for x, z in pts] for y in (-t / 2, t / 2)]; n = len(pts); bm.faces.new(F_[0]); bm.faces.new(F_[1][::-1])
    for i in range(n): bm.faces.new((F_[0][i], F_[1][i], F_[1][(i + 1) % n], F_[0][(i + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline", smooth=False); _hull(o, ol, taper=0) if ol else None; return o
def spark(name, m=None):
    """four-pointed glint in the xz plane, radius 1"""
    bm = bmesh.new(); bm.faces.new([bm.verts.new(((1. if i % 2 == 0 else .17) * math.sin(math.pi * i / 4), 0, (1. if i % 2 == 0 else .17) * math.cos(math.pi * i / 4))) for i in range(8)]); o = T.mesh_obj(name, bm, m or GLINTM, "noline", smooth=False); o.visible_shadow = False; return o
class Pop:
    """the ice pop. root = middle of its foot, ice from z = 0 to h, stick sticking out of the top (stick up) by sl. s.o = everything of the ice, s.st = the stick. twinkle(f) must be called every frame AFTER the camera is set (glints look at the camera)"""
    def __init__(s, name, r=.38, h=1.14, sl=.46, flav="cherry", n=12, ol=None, glints=9, stick=True, bub=16, mk=None):
        s.n, s.r, s.h, s.sl = name, r, h, sl; ol = ol or max(.0045, .013 * r / .38); s.root = _em(name); s.ice = _em(name + "_i"); s.ice.parent = s.root; c = FLAV[flav]; mb, mf = ice_mats(f"{flav}{mk or round(h * 100)}", *c, h, r)
        s.bk = pop_mesh(name + "bk", r, h, mb, n, k=.992, flip=True); s.fr = pop_mesh(name + "fr", r, h, mf, n); s.fr.visible_shadow = False; hu = pop_mesh(name + "hs", r, h, HULLM, n); bm = bmesh.new(); bm.from_mesh(hu.data); bm.normal_update()
        for v in bm.verts: v.co += v.normal * ol
        bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.to_mesh(hu.data); bm.free(); hu.visible_shadow = False; s.hu = hu
        for o in (s.bk, s.fr, hu): o.parent = s.ice
        w, t = r * .36, r * .12; s.st = _em(name + "_s"); s.st.parent = s.root
        if stick:
            a = flatstick(name + "s1", w, t, h * .90, h + sl, WOODS, ol * .85); a.parent = s.st; q = flatstick(name + "s2", w * 1.12, t, h * .18, h * .985, T.flat("ice_stick" + flav, tuple(lerp(x, y, .22) for x, y in zip(_hx("#f2a850"), _hx(c[2]))), 1.), 0); q.parent = s.st; q.visible_shadow = False; s.st2 = q; q2 = flatstick(name + "s3", w * 1.32, t * .9, h * .165, h * .985, T.flat("ice_sticke" + flav, tuple(x * .72 for x in _hx(c[1])), 1.), 0); q2.parent = s.st; q2.location.y = r * .10; q2.visible_shadow = False
        R_ = random.Random(len(name) * 7 + 3); s.bb = []
        for i in range(bub):                                   # little air bubbles frozen in
            a, q, z = R_.uniform(0, TAU), R_.uniform(.25, .66) * r, R_.uniform(.08, .86) * h; o = T.ell(f"{name}b{i}", (1, 1, 1), (q * math.cos(a), -abs(q * math.sin(a)) - .02 * r, z), T.flat("ice_bub" + flav, _hx(c[3]), 1.02), c="noline", seg=10, rings=6); k = r * R_.uniform(.022, .055); o.scale = (k, k, k * 1.25); o.parent = s.ice; o.visible_shadow = False; s.bb.append(o)
        s.sh = []                                              # painted long highlights on the ribs facing up left
        for a, z0, z1, w_ in ((-2.36, .52, .90, .050), (-2.36, .40, .47, .050), (-1.83, .62, .86, .032), (-.62, .10, .34, .030)):
            a = -math.pi / 2 + round((a + math.pi / 2) / (TAU / n)) * TAU / n; o = s._strip(f"{name}h{len(s.sh)}", a, z0, z1, w_); o.parent = s.ice; s.sh.append(o)
        s.g = []; G_ = [(-2.05, .93, 1.), (-.95, .70, .8), (-1.75, .44, .7), (-1.15, .22, .9), (-2.5, .20, .6), (-.55, .93, .7), (-1.4, .985, .8), (-2.2, .68, .5), (-.75, .47, .55), (-1.55, .10, .5), (-1.95, .30, .6), (-1.2, .84, .6)][:glints]
        for i, (a, u, k) in enumerate(G_): o = spark(f"{name}g{i}"); o.parent = s.ice; R1 = r * pop_r(u, a, n, .075) * 1.07; o.location = (R1 * math.cos(a), R1 * math.sin(a), h * u); o.rotation_mode = "QUATERNION"; s.g.append((o, k, i))
    def _strip(s, name, a, z0, z1, w):
        bm = bmesh.new(); R = []; m = 14
        for i in range(m + 1):
            q = i / m; u = lerp(z0, z1, q); k = math.sin(math.pi * min(1, max(0, q))) ** .35; R.append([bm.verts.new((s.r * 1.012 * pop_r(u, b, 12, .02) * math.cos(b), s.r * 1.012 * pop_r(u, b, 12, .02) * math.sin(b), s.h * u)) for b in (a - w * k, a, a + w * k)])
        for p, q in zip(R, R[1:]): [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for i in (0, 1)]
        o = T.mesh_obj(name, bm, SHINE, "noline"); o.visible_shadow = False; return o
    def put(s, p, rot=(0, 0, 0), k=1.): s.root.location = p; s.root.rotation_mode = "XYZ"; s.root.rotation_euler = rot; s.root.scale = (max(k, 0),) * 3
    def hold(s, grip, d, k=1., at=.55, face=(0, -1, 0)):
        """hang it by its stick: grip = the hand, d = direction from the hand to the ice; at = how far out on the stick the hand is"""
        z = -V(d).normalized(); y = -(V(face) - z * V(face).dot(z)).normalized(); x = y.cross(z); m = Matrix((x, y, z)).transposed().to_4x4(); c = V(grip) - z * (s.h + s.sl * at) * k; s.root.rotation_mode = "XYZ"; s.root.location = c; s.root.rotation_euler = m.to_euler(); s.root.scale = (max(k, 1e-4),) * 3
    def twinkle(s, f, amp=1., speed=.11):
        cq = cam.matrix_world.to_quaternion(); bpy.context.view_layer.update(); inv = s.ice.matrix_world.to_quaternion().inverted(); q = inv @ cq @ Euler((-math.pi / 2, 0, 0)).to_quaternion()
        for o, k, i in s.g:
            p = max(0, math.sin(f * speed * (1 + .13 * (i % 4)) + i * 2.1)) ** 3; o.rotation_quaternion = q @ Euler((0, .25 * math.sin(f * .05 + i), 0)).to_quaternion(); o.scale = (max(1e-4, amp * k * p * (.150 * (s.r / .38) ** .45 if s.r > .2 else s.r * .42)),) * 3
def snowman_glow(): pass
# ================================================================ glass, icicles, breath
GLA = selflit("glassA", "#dff6ff", 1., .09); GLB = selflit("glassB", "#ffffff", 1., .62)
def fluted(name, r0, r1, h, mat, n=12, fl=.06, k=1., inner=False):
    bm = bmesh.new(); m = n * 6; R = []
    for u in (0, .5, 1): R.append([bm.verts.new((q * math.cos(TAU * i / m), q * math.sin(TAU * i / m), h * u)) for i in range(m) for q in (lerp(r0, r1, u) * (1 - fl * (1 - abs(math.cos(n * math.pi * i / m)) ** .75) * (u < .9)) * k,)])
    for p, q in zip(R, R[1:]): [bm.faces.new((p[i], p[(i + 1) % m], q[(i + 1) % m], q[i])) for i in range(m)]
    bm.normal_update()
    if sum(f.normal.x * f.calc_center_median().x + f.normal.y * f.calc_center_median().y for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    return T.mesh_obj(name, bm, mat, "noline")
def tumbler(name, r=.105, h=.30, wall=.012):
    """ribbed drinking glass, root at its foot; the drink inside starts at z = .03"""
    e = _em(name); s0 = .80; g = fluted(name + "g", r * s0 + wall, r + wall, h, GLA); g.parent = e; g.visible_shadow = False; ho = fluted(name + "o", r * s0 + wall, r + wall, h, HULLM); bm = bmesh.new(); bm.from_mesh(ho.data); bm.normal_update()
    for v in bm.verts: v.co += v.normal * .0055
    bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.to_mesh(ho.data); bm.free(); ho.parent = e; ho.visible_shadow = False
    mi = bpy.data.materials.get("ip_glassin") or T.flat("ip_glassin", "#c4e8f8", 1.); mi.use_backface_culling = True; bi = fluted(name + "i", r * s0 + wall, r + wall, h, mi, k=.988); bm = bmesh.new(); bm.from_mesh(bi.data); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.to_mesh(bi.data); bm.free(); bi.parent = e; bi.visible_shadow = False
    b = _cyl(name + "b", r * s0 + wall, .022, (0, 0, .012), soft("ip_gbase", "#bfe6f7", shade=(.66, .74, .92), lo=0., hi=1.2, gloss=.6)); A(e, b, .006); A(e, torus(name + "r", r + wall - .002, .0085, (0, 0, h), (0, 0, 0), soft("ip_grim", "#e8f8ff", shade=(.74, .80, .95), lo=0., hi=1.2), c="noline", seg=48, rs=8), .0045)
    for i, (a, z0, z1, w) in enumerate(((-2.36, .35, .88, .075), (-1.95, .55, .84, .035), (-.70, .18, .45, .04))):
        bm = bmesh.new(); R = []
        for j in range(9): u = lerp(z0, z1, j / 8); k = math.sin(math.pi * j / 8) ** .4; q = lerp(r * s0, r, u) + wall + .003; R.append([bm.verts.new((q * math.cos(c), q * math.sin(c), h * u)) for c in (a - w * k, a, a + w * k)])
        for p, q in zip(R, R[1:]): [bm.faces.new((p[t], p[t + 1], q[t + 1], q[t])) for t in (0, 1)]
        o = T.mesh_obj(f"{name}h{i}", bm, GLB, "noline"); o.parent = e; o.visible_shadow = False
    return e
def icicle(name, r, l, ol=.006):
    """hangs down from its root"""
    e = _em(name); m = soft("ip_icicle", "#c8ecff", shade=(.56, .72, .98), lo=0., hi=1.1, gloss=.9); o = lathe(name + "i", [(0, 0), (r, 0), (r * .94, -l * .12), (r * .66, -l * .40), (r * .56, -l * .46), (r * .36, -l * .72), (r * .14, -l * .94), (0, -l)], m, "noline", 14, smooth=True); A(e, o, ol)
    q = rod(name + "s", V((-r * .42, -r * .78, -l * .10)), V((-r * .20, -r * .46, -l * .52)), r * .12, SHINE, c="noline"); q.parent = e; q.visible_shadow = False; return e
class Mist:
    """soft breath clouds: round balls that swell and fade"""
    def __init__(s, name, n=6, col="#e8f4ff"):
        s.o = []
        for i in range(n):
            m = T.flat(f"lit_mist{name}{i}", col, 1., .5); o = T.ell(f"{name}{i}", (1, 1, .82), (0, 0, 0), m, c="noline", seg=20, rings=12); o.visible_shadow = False; s.o.append((o, next(q for q in m.node_tree.nodes if q.bl_idname == "ShaderNodeMixShader").inputs[0]))
    def puff(s, i, p, r, a):
        o, k = s.o[i]; o.location = p; o.scale = (max(r, 1e-4), max(r, 1e-4), max(r, 1e-4) * .82); k.default_value = max(0, a)
    def off(s): [s.puff(i, (0, 0, -9), 0, 0) for i in range(len(s.o))]
class Tongue:
    """a real tongue that leaves the mouth; set(a, b, w, sag): from the mouth a to the tip b"""
    def __init__(s, name="tng"):
        s.n, s.m = 14, 12; n, m = s.n, s.m; F_ = [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n) for i in range(m)] + [tuple(range(m))[::-1], tuple(n * m + i for i in range(m))]; s.o = []
        for k, mt in ((0, soft("ip_tongue", "#ff6f86", shade=(.74, .52, .66), lo=0., hi=1.2, gloss=.5)), (1, HULLM)):
            me = bpy.data.meshes.new(f"{name}{k}"); me.from_pydata([(0, 0, 0)] * ((n + 1) * m), [], F_ if k else [f[::-1] for f in F_]); me.materials.append(mt); me.shade_smooth(); o = bpy.data.objects.new(f"{name}{k}", me); T.link(o, "noline"); o.visible_shadow = not k; s.o.append(o)
    def hide(s): [setattr(o, "hide_render", True) for o in s.o]
    def set(s, a, b, w=.045, sag=0., up=V((0, 0, 1)), th=.42):
        a, b = V(a), V(b); d = (b - a); L = max(d.length, 1e-4); d /= L; sd = d.cross(up).normalized(); nn = sd.cross(d).normalized()
        for k, o in enumerate(s.o):
            co = []; e = .0055 * k
            for j in range(s.n + 1):
                u = j / s.n; c = a.lerp(b, u) + V((0, 0, -sag * 4 * u * (1 - u))) + d * (e * (2 * u - 1)); q = w * (.80 + .25 * u) * math.sqrt(max(0, 1 - max(0, (u - .72) / .285) ** 2)) + e
                for i in range(s.m): t = TAU * i / s.m; co.append(c + sd * q * math.cos(t) + nn * (min(q, w * th) + e * .3) * math.sin(t))
            o.hide_render = False; o.data.vertices.foreach_set("co", [x for p in co for x in p]); o.data.update()
def mouth(a, x=.03, z=.40): return a.ch.head.matrix_world @ V((x * RX, -RY * .90, -z * RZ))
# ================================================================ faces of this Short (committed in barber3d/faces)
FDIR = os.path.join(_H, "..", "barber3d", "faces")
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FDIR, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"): im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); im.resize((F.S, F.S), Image.LANCZOS).save(p)
def _big(d, b, lk, dx=0, dy=0, by=-.40, inner=-.03, blush=True):
    for s in (-1, 1):
        x, y = s * .262 + .02 + .05 * lk, -.05
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x + dx, y + dy, .135, .180); F.ell(d, x + dx - .045, y + dy - .075, .056, .064, fill=F.WHITE); F.ell(d, x + dx + .048, y + dy + .078, .028, .032, fill=F.WHITE)
        F.brow(d, x, by, s, inner, 0, .05)
        if blush: F.ell(d, s * .50 + .03 + .03 * lk, .20, .10, .055, fill=(255, 158, 160, 255))
def _wide(d, b, lk, dx=0, dy=0, pr=.07, by=-.42, inner=0., cross=0.):
    for s in (-1, 1):
        x, y = s * .262 + .02 + .05 * lk, -.05
        if b: F.eye_closed(d, x, y)
        else: F.ell(d, x, y, .20, .21, fill=F.WHITE, outline=F.INK, width=.045); px, py = x + dx + .07 * lk - s * cross, y + dy; F.ell(d, px, py, pr, pr * 1.1); F.ell(d, px - .024, py - .03, .022, .025, fill=F.WHITE)
        F.brow(d, x, by, s, inner, 0, .05)
_face("ip_lick", lambda im, d, b, lk: (_big(d, b, lk, .02, .02), F.open_mouth(im, .03 + .05 * lk, .27, .155, .175, tongue=False)))            # tongue comes as a real thing
_face("ip_stuck", lambda im, d, b, lk: (_wide(d, b, lk, 0, .085, .058, -.45, -.10, .10), F.open_mouth(im, .03 + .05 * lk, .29, .12, .15, tongue=False)))
_face("ip_sly", lambda im, d, b, lk: (_wide(d, b, lk, .115 * lk, .0, .085, -.38, .05), F.stroke(d, [(-.10, .37), (.0, .41), (.14, .345)], F.MW, taper=.3)))
_face("ip_pout", lambda im, d, b, lk: (_wide(d, b, lk, 0, -.02, .085, -.36, .10), F.stroke(d, F.arc(.03, .47, .13, .10, 200, 340), F.MW, taper=.4)))
# ================================================================ cast (same clothes in every scene)
class Kid(Act):
    """Act for any size: world points for hands are turned into the small body's own measure"""
    def loc(s, p): q = to_local(s.x, s.y, s.yaw, p); q.z -= s.z; return tuple(q / s.ch.scale)
    def W(s, p): return V((s.x, s.y, s.z)) + Matrix.Rotation(s.yaw, 3, "Z") @ (V(p) * s.ch.scale)
def stride(a, f, x, y, yaw, d, m=1., st=.33, z=0, expr="smile", **k):
    """walk() for any size: d = way gone in metres; feet stay planted"""
    a.at(x, y, yaw, z); ph = d / (2 * st * a.ch.scale); lg = [tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(ph, st, .085), ((.085, 0, 0), (-.085, 0, 0)))]; s = .11 * math.sin(ph * TAU) * m
    k.setdefault("armL", (.175, s, .53)); k.setdefault("armR", (-.175, -s, .53)); a.pose(f, expr, legs=lg, bob=.016 * abs(math.sin(ph * TAU)) * m, lean=k.pop("lean", .05 * m), **k)
def newsboy(par, name, col="#12a594", dark="#0b7a78"):
    """round flat cap with a button and a short peak; root at the middle of a head; can be taken off (re-parent the returned empty)"""
    e = _em(name); e.parent = par; m = soft("nb" + col[1:], col, shade=(.52, .52, .78), lo=0., hi=1.35, gloss=.25); z0 = RZ * .50
    o = lathe(name + "t", [(0, .168), (RX * .42, .165), (RX * .80, .150), (RX * 1.12, .112), (RX * 1.20, .078), (RX * 1.14, .044), (RX * 1.02, .012), (RX * 1.00, -.024), (0, -.024)], m, "noline", 56, smooth=True)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 + .018 * math.cos(a * 8) * ss((v.co.z - .02) / .05) * ss((.166 - v.co.z) / .05); v.co.x *= q; v.co.y *= q; v.co.z -= .20 * max(0, -v.co.y - .02) * ss(v.co.z / .08)
    o.rotation_euler = (.05, 0, 0); o.location = (0, .012, z0); A(e, o, .012)
    bm = bmesh.new(); N = 24; R = []
    for i in range(N + 1): a = math.pi * (1.10 + .80 * i / N); w = math.sin(math.pi * i / N) ** .6; R.append([bm.verts.new(((RX * (.96 + u * .34 * w)) * math.cos(a), (RY * (.98 + u * .50 * w)) * math.sin(a), -.006 - .046 * u * w)) for u in (0, .5, 1)])
    for p, q in zip(R, R[1:]): [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for i in range(2)]
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.016); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); v = T.mesh_obj(name + "v", bm, soft("nb" + dark[1:], dark, shade=(.52, .52, .78), lo=0., hi=1.35, gloss=.3), "noline"); v.location = (0, .012, z0 - .004); A(e, v, .010)
    b = T.ell(name + "b", (.026, .026, .016), (0, .012, z0 + .172), m, c="noline", seg=16, rings=8); A(e, b, .007); return e
def hairdo(ch, col, front=.44, back=-.62, side=-.16, k=1.045, bumps=()): return shell_hat(ch, "hr", col, front, back, side, k, bumps)
def jumper(ch, col="#2458c8"):
    """broad stripes that follow the body"""
    m = soft("jmp" + col[1:], col, shade=(.58, .60, .72), lo=0., hi=1.5)
    for i, z in enumerate((-.125, -.045, .035, .115)):
        bm = C._bean_bm(C.TOR_RX * 1.022, C.TOR_RY * 1.022, C.TOR_RZ * 1.01, seg=48, rings=60)
        for co, no in ((z - .019, -1), (z + .019, 1)): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, co), plane_no=(0, 0, no), clear_outer=True)
        o = T.mesh_obj(f"{ch.name}_j{i}", bm, m, "noline"); o.parent = ch.torso; o.visible_shadow = False
def frank(name="fk", seed=2):
    """Frank Epperson, 11: teal cap, yellow jumper with blue stripes, brown hair"""
    a = Kid(Char(name, shirt="#ffc02e", hair="#6a3d22", hair_style="none", scale=.84), seed); hairdo(a.ch, "#6a3d22"); jumper(a.ch); a.cap = newsboy(a.ch.head, name + "_cap"); a.cap.location = (0, 0, .020); a.cap.rotation_euler = (-.12, 0, 0); return a      # pushed back a little: the eyes stay free
def frankbig(name="fb", seed=2):
    """the same man years later: same cap and jumper, moustache, red bow tie"""
    a = Kid(Char(name, shirt="#ffc02e", hair="#6a3d22", hair_style="none", moustache=True), seed); hairdo(a.ch, "#6a3d22"); jumper(a.ch); tie(a.ch, "#e2332f", bow=True); a.cap = newsboy(a.ch.head, name + "_cap"); a.cap.location = (0, 0, .020); a.cap.rotation_euler = (-.12, 0, 0); return a      # pushed back a little: the eyes stay free
def bow(ch, col, x=0., z=.98, s=1.):
    m = soft("bow" + col[1:], col, shade=(.62, .48, .70), lo=0., hi=1.2, gloss=.2)
    for q in (-1, 1): o = lathe(f"{ch.name}_bo{q}", [(0, 0), (.020, .004), (.058, .085), (.045, .105), (0, .098)], m, "noline", 20, smooth=True); o.scale = (s, s * .5, s); o.rotation_euler = (0, q * 1.35, 0); o.location = (x * RX, -.03, RZ * z); _add(ch, o, .008)
    k = T.ell(f"{ch.name}_bk", (.026 * s, .022 * s, .026 * s), (x * RX, -.035, RZ * z), m, c="noline", seg=16, rings=10); _add(ch, k, .007)
def bunches(ch, col):
    m = soft("hr_" + ch.name, col)
    for q in (-1, 1): o = lathe(f"{ch.name}_pg{q}", [(0, 0), (.022, .0), (.050, .06), (.046, .12), (.012, .19), (0, .195)], m, "noline", 20, smooth=True); o.rotation_euler = (0, q * 2.15, 0); o.location = (q * RX * 1.02, .02, RZ * .30); _add(ch, o, .009); r = torus(f"{ch.name}_pr{q}", .026, .011, (q * RX * 1.03, .02, RZ * .29), (0, q * 2.15, 0), soft("pgr", "#ffe04a"), c="noline", seg=18); _add(ch, r, .005)
# ================================================================ small props many scenes use
class Dyn:
    """grid mesh whose points are set by hand; outl = also an ink hull"""
    def __init__(s, name, nv, faces, mat, uv=False, smooth=True, c="noline"):
        me = bpy.data.meshes.new(name); me.from_pydata([(0, 0, 0)] * nv, [], faces); [me.materials.append(m) for m in (mat if isinstance(mat, (list, tuple)) else [mat])]
        if smooth: me.shade_smooth()
        s.o = bpy.data.objects.new(name, me); T.link(s.o, c); s.uv = me.uv_layers.new() if uv else None; s.li = [l.vertex_index for l in me.loops]
    def set(s, co, uv=None):
        s.o.data.vertices.foreach_set("co", np.asarray(co, "f4").ravel()); s.o.data.update()
        if s.uv is not None: s.o.data.uv_layers[0].data.foreach_set("uv", np.asarray(uv, "f4")[s.li].ravel())
def tube(name, mat, n=16, m=14, ol=.012):
    """bendable tube (quiff, tail): .bend(points, radii, flat)"""
    F_ = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)] + [tuple(range(m))[::-1], tuple(n * m + j for j in range(m))]
    a, b = Dyn(name, (n + 1) * m, F_, mat, c="noline"), Dyn(name + "_i", (n + 1) * m, [q[::-1] for q in F_], HULLM); b.o.visible_shadow = False; b.o.parent = a.o
    def bend(P_, rad, side=V((1, 0, 0)), fl=1.0, groove=0.0, ng=5, tw=0.0):
        for d, g in ((a, 0), (b, ol)):
            co = []
            for i, (p, r) in enumerate(zip(P_, rad)):
                t = (P_[min(n, i + 1)] - P_[max(0, i - 1)]).normalized(); u = (side - t * side.dot(t)).normalized(); w = t.cross(u); p = p + t * (g if i == n else -g if i == 0 else 0)
                for j in range(m): q = math.tau * j / m; k = r * (1 + groove * (abs(math.cos(ng * .5 * q + tw * i / n)) ** .8 - .6)) + g; co.append(p + u * (k * math.cos(q)) + w * (k * fl * math.sin(q)))
            d.set([tuple(q) for q in co])
    a.bend = bend; return a
class CatNap:
    """ginger cat curled up asleep, head to the left; set(f, p) breathes; k = frost puff"""
    def __init__(s, name="ip_cat"):
        e = s.root = _em(name); m = sf("ip_cat1", "#ff9a3c"); d = sf("ip_cat2", "#d2691e"); w = sf("ip_cat3", "#fff3dc"); s.b = _em(name + "b"); s.b.parent = e; A(s.b, T.ell(name + "bd", (.175, .115, .100), (.02, 0, .092), m, c="noline"), .009)
        for i in range(3): q = torus(f"{name}s{i}", .092 - .010 * abs(i - 1), .008, (.03 + .058 * (i - .6), 0, .096), (0, math.pi / 2, 0), d, c="noline", seg=26, rs=6); q.scale = (.99, 1.12, 1); q.parent = s.b
        h = s.h = _em(name + "h"); h.parent = e; h.location = (-.155, -.045, .100); A(h, T.ell(name + "hd", (.085, .075, .070), (0, 0, 0), m, c="noline"), .009); A(h, T.ell(name + "mz", (.036, .024, .022), (-.012, -.062, -.022), w, c="noline", seg=18, rings=10), 0); A(h, T.ell(name + "ns", (.010, .007, .007), (-.012, -.086, -.010), sf("nose", "#e2466a"), c="noline", seg=10, rings=8), 0)
        for x in (-1, 1):
            k = lathe(f"{name}er{x}", [(.032, 0), (.004, .062), (0, .062), (0, 0)], m, "noline", 12, smooth=True); k.scale.y = .55; k.location = (x * .048, 0, .046); k.rotation_euler = (0, x * .30, 0); A(h, k, .007); P_ = [V((x * .040 - .010 + .020 * c, -.070 - .004, .012 - .008 * (1 - c * c))) for c in (-1, -.33, .33, 1)]; [A(h, rod(f"{name}y{x}{i}", p, q, .0036, INKT, c="noline"), 0) for i, (p, q) in enumerate(zip(P_, P_[1:]))]
        t = tube(name + "tl", m, 12, 10, .007); t.o.parent = e; t.bend([V((.19 - .30 * u + .02 * math.sin(3 * u), -.085 - .030 * math.sin(math.pi * u), .030)) for u in (i / 12 for i in range(13))], [.024 * (1 - .3 * i / 12) for i in range(13)])
    def set(s, f, p, k=1.): s.root.location = p; s.root.scale = (k,) * 3; q = math.sin(f * .11); s.b.scale = (1, 1, 1 + .035 * q); s.h.location.z = .100 + .004 * q
def patch(name, rx, ry, seed=1, col="#c4eaff", th=.012):
    """puddle of ice on the floor with a shiny streak"""
    r = random.Random(seed); ph = [r.uniform(0, 6) for _ in range(3)]; bm = bmesh.new(); n = 60; q = lambda a: 1 + .10 * math.sin(2 * a + ph[0]) + .07 * math.sin(3 * a + ph[1]) + .04 * math.sin(5 * a + ph[2]); R = [[bm.verts.new((rx * q(TAU * i / n) * k * math.cos(TAU * i / n), ry * q(TAU * i / n) * k * math.sin(TAU * i / n), z)) for i in range(n)] for k, z in ((1, .001), (.985, th), (.94, th * 1.25))]; bm.faces.new(R[2])
    for a, b in zip(R, R[1:]): [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]
    e = _em(name); o = T.mesh_obj(name + "m", bm, soft("ip_patch", col, shade=(.66, .76, .98), lo=-.4, hi=.9, gloss=.5), "noline", smooth=False); o.visible_shadow = False; A(e, o, .008)
    for i, (x, y, w, l) in enumerate(((-.35, -.25, .020, .34), (-.24, -.36, .014, .20), (.42, .20, .018, .26))): b = T.ell(f"{name}g{i}", (rx * l, .010 + w * ry, .002), (x * rx, y * ry, th * 1.25 + .004), SHINE, c="noline", seg=20, rings=6); b.parent = e; b.visible_shadow = False
    return e
def stars(n, name="st", col="#ffe04a"):
    L = [star(f"{name}{i}", col) for i in range(n)]
    for o in L: _hull(o, .12, taper=0.); o.visible_shadow = False
    return L
def burst(ST, f, t0, c, r0=.3, r1=.6, s=.09, life=16, a0=0., a1=TAU):
    """stars popping out round c, between the angles a0 and a1 (0 = right, up = pi/2)"""
    for i, o in enumerate(ST): u = (f - t0 - i % 3) / life; a = a0 + (a1 - a0) * (i + .5) / len(ST); q = r0 + (r1 - r0) * eo(max(0, u), 2); o.location = V(c) + V((q * math.cos(a), -.05, q * math.sin(a))); show(o, s * math.sin(math.pi * max(0, min(1, u)))) if 0 < u < 1 else None; o.rotation_euler = (0, u * 1.2 + i, 0)
def grad(d, S, st):
    w, h = S
    for y in range(h):
        u = 1 - y / h
        for (a, c), (b, e) in zip(st, st[1:]):
            if a <= u <= b: q = (u - a) / (b - a); d.line((0, y, w, y), fill=tuple(int(lerp(int(c[i:i + 2], 16), int(e[i:i + 2], 16), q)) for i in (1, 3, 5))); break
def puffy(d, S, L, cols):
    w, h = S
    for x, y, k in L:
        for c, dy in zip(cols, (.0, -.012)):
            for i in range(7): q = (i - 3) / 3; r = k * w * (.040 - .020 * q * q); d.ellipse((w * x + q * k * w * .085 - r, h * (y + dy) - r * 1.1, w * x + q * k * w * .085 + r, h * (y + dy) + r * .55), fill=c)
def sk_mo(d, S): grad(d, S, ((0, "#ffe6c8"), (.18, "#ffd6d0"), (.36, "#b8e2fa"), (.62, "#5cb2f2"), (1, "#2f7fe0"))); puffy(d, S, ((.30, .56, 1.1), (.68, .47, 1.3), (.50, .33, .9), (.86, .28, 1.1), (.13, .30, .9)), ("#a8cdf2", "#ffffff"))
def backdrop(name, fn, y=40, w=56, z0=-8, size=(2048, 1400)):
    """painted sky far away, lit by itself"""
    h = w * size[1] / size[0]; bm = bmesh.new(); bm.faces.new([bm.verts.new(q) for q in ((-w / 2, y, z0), (w / 2, y, z0), (w / 2, y, z0 + h), (-w / 2, y, z0 + h))]); o = T.mesh_obj(name, bm, T.emit_tex("sky_" + name, tex(name, size, fn)) if hasattr(T, "emit_tex") else emit_tex("sky_" + name, tex(name, size, fn)), "noline", smooth=False); uvplane(o); o.visible_shadow = False; return o
def portrait(d, S, bg="#ffd23f"):
    """Frank's own face with his cap, for the badge (no letters)"""
    w, h = S; X = lambda x: w * (.5 + x); Y = lambda y: h * (.5 + y); I = "#2a1a3c"; d.rectangle((0, 0, w, h), fill=bg); d.pieslice((X(-.30), Y(.26), X(.30), Y(.90)), 180, 360, fill="#2458c8", outline=I, width=int(w * .022))
    d.ellipse((X(-.29), Y(-.24), X(.29), Y(.36)), fill="#ffffff", outline=I, width=int(w * .022)); d.ellipse((X(-.38), Y(-.40), X(.38), Y(-.06)), fill="#12a594", outline=I, width=int(w * .022)); d.pieslice((X(-.30), Y(-.20), X(.30), Y(.06)), 180, 360, fill="#0b7a78", outline=I, width=int(w * .018))
    for s in (-1, 1): d.ellipse((X(s * .11 - .038), Y(-.03), X(s * .11 + .038), Y(.09)), fill=I); d.ellipse((X(s * .11 - .024), Y(-.015), X(s * .11 - .002), Y(.015)), fill="#ffffff"); d.pieslice((X(s * .075 - .085), Y(.09), X(s * .075 + .085), Y(.20)), 0, 180, fill="#6a3d22"); d.ellipse((X(s * .20 - .035), Y(.09), X(s * .20 + .035), Y(.13)), fill="#ff9ea0")
    d.arc((X(-.09), Y(.14), X(.09), Y(.27)), 20, 160, fill=I, width=int(w * .022))
def disc(name, r, th, path, rim, ol=.007):
    """round badge facing -y with a picture on it"""
    e = _em(name); A(e, _cyl(name + "b", r, th, (0, 0, 0), rim, X90), ol); bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=48, radius=r * .88); o = T.mesh_obj(name + "p", bm, emit_tex(name, path), "noline", smooth=False); o.rotation_euler = X90; uv = o.data.uv_layers.new()
    for l in o.data.loops: c = o.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (.5 + c.x / r / 1.76, .5 + c.y / r / 1.76)
    o.location = (0, -th / 2 - .004, 0); o.parent = e; o.visible_shadow = False; return e
def hide(o): show(o, 0)
def finish(anim, soft_=()):
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
    if os.environ.get("PREVIEW"):
        cam.data.dof.use_dof = False; a0 = anim; anim = lambda f: (setattr(sc.eevee, "taa_render_samples", 1), a0(f))
    run(anim, soft=soft_)
