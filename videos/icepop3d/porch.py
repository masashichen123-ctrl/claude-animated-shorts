# The Eppersons' back porch, its garden and its sky. tod(t) sets the whole light: t runs 0 evening .. 1 sun gone .. 2 deep night .. 3 morning; everything in between is a smooth way there.
from ikit import *; from ikit import _em, _hull, _cyl, _knob, _grp
YR = .92                                        # the rail
FRB = T.toon("po_floor", "#ffffff", tex=P.planks("po_floorp", "#c98048", "#6e3a2c", 6, joints=True, size=1024, seed=5), shadow=(.56, .46, .74)); f_ = T.box("floor", (9, 7.2, .1), (0, -2.40, -.05), FRB); T.uv_box(f_, 1.5)
WH = T.toon("po_white", "#fff1d8", shadow=(.66, .60, .84)); TR = T.toon("po_trim", "#18a08e", shadow=(.52, .54, .78)); TOPM = T.toon("po_top", "#ffd98a", shadow=(.68, .54, .72))
def wb(n, sx, sy, sz, p, m, bev=.012): return box(n, sx, sy, sz, p, m, bev, c=W)
wb("edge", 9, .10, .16, (0, 1.22, -.07), TR); wb("rtop", 9, .26, .065, (0, YR, .735), TOPM, .014); wb("runder", 9, .10, .07, (0, YR, .685), WH); wb("rlow", 9, .09, .08, (0, YR, .17), WH)
PRF = [(0, 0), (.030, 0), (.030, .04), (.018, .06), (.040, .16), (.046, .21), (.020, .31), (.020, .33), (.034, .37), (.030, .42), (.030, .47), (0, .47)]
for i in range(-11, 12):
    if i % 6 != 3: o = lathe(f"bal{i}", PRF, WH, "noline", 14); o.location = (i * .23 + .02, YR, .20); _hull(o, .006, taper=0)
PX = (-1.36, 1.36, -4.1, 4.1)
for i, x in enumerate(PX):
    wb(f"post{i}", .17, .17, 2.9, (x, YR, 1.40), WH, .02); wb(f"pb{i}", .23, .23, .30, (x, YR, .13), TR, .015); wb(f"pc{i}", .24, .24, .10, (x, YR, 2.36), TR, .015); wb(f"pr{i}", .22, .27, .10, (x, YR, .735), TOPM, .012)
    for s in (-1, 1):                          # carved brackets under the beam
        pts = [(0, 0), (.44, 0), (.42, -.07), (.30, -.09), (.26, -.17), (.16, -.20), (.13, -.30), (.06, -.33), (.04, -.46), (0, -.46)]; bm = bmesh.new(); A_ = [[bm.verts.new((x + s * (.075 + a), YR + y, 2.56 + b)) for a, b in pts] for y in (-.03, .03)]; bm.faces.new(A_[0]); bm.faces.new(A_[1][::-1]); [bm.faces.new((A_[0][k], A_[1][k], A_[1][(k + 1) % 10], A_[0][(k + 1) % 10])) for k in range(10)]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj(f"brk{i}{s}", bm, TR, W, smooth=False)
wb("beam", 9, .22, .34, (0, YR, 2.70), WH); wb("beamt", 9, .30, .08, (0, YR - .02, 2.555), TR); wb("ceil", 9, 6.0, .10, (0, YR - 2.8, 2.96), T.toon("po_ceil", "#58b8c8", shadow=(.60, .60, .82)))
for o in bpy.data.objects:
    if o.name.startswith(("ceil", "beam", "brk", "post", "pc", "pr")): o.visible_shadow = False      # the roof must not take the sun from the actors
# ---------------- garden
def grass(d, S):
    r = random.Random(4); w, h = S; d.rectangle((0, 0, w, h), fill="#5fb43a")
    for i in range(420): x, y = r.randint(0, w), r.randint(0, h); c = r.choice(("#4c9c34", "#78c848", "#6cc040")); d.line((x, y, x + r.randint(-5, 5), y - r.randint(10, 22)), fill=c, width=5)
GR = T.toon("ga_grass", "#ffffff", tex=tex("ga_grass", (1024, 1024), grass), shadow=(.44, .52, .74)); g_ = T.box("lawn", (60, 34, .1), (0, 18.2, -.55), GR); T.uv_box(g_, 2.6)
def ridge(n, y, z0, h, amp, col, seed, k=1.):
    """rolling hill: a soft slab with a wavy top"""
    r = random.Random(seed); ph = [r.uniform(0, 6) for _ in range(3)]; bm = bmesh.new(); m = 90; F_ = [[], []]; X = [-26 + 52 * i / m for i in range(m + 1)]
    top = lambda x: z0 + h + amp * (math.sin(x * .21 * k + ph[0]) + .5 * math.sin(x * .47 * k + ph[1]) + .22 * math.sin(x * .9 * k + ph[2]))
    A_ = [bm.verts.new((x, y, z0 - 2)) for x in X]; B_ = [bm.verts.new((x, y, top(x) - .7)) for x in X]; C_ = [bm.verts.new((x, y + 1.4, top(x))) for x in X]; D_ = [bm.verts.new((x, y + 4, top(x) - .3)) for x in X]
    for a, b in ((A_, B_), (B_, C_), (C_, D_)): [bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])) for i in range(m)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, T.toon("ga_" + n, col, shadow=(.50, .54, .80), ao=False), "noline"); _hull(o, .05, taper=0); return o
ridge("hill1", 27, -.6, 3.0, .55, "#4fae62", 3); ridge("hill2", 34, -.6, 5.2, 1.0, "#3f93a0", 8, .8); ridge("hill3", 42, -.6, 7.6, 1.5, "#5a7fc8", 5, .7)
# white picket fence: one solid strip with pointed boards, so no line can flip
def fence(n, x0, x1, y, h=.62, w=.115, gap=.075):
    bm = bmesh.new(); x = x0; i = 0
    while x < x1:
        P_ = [(x, -.5), (x + w, -.5), (x + w, h - .07), (x + w / 2, h), (x, h - .07)]; a = [bm.verts.new((p, y - .02, q)) for p, q in P_]; b = [bm.verts.new((p, y + .02, q)) for p, q in P_]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[k], b[k], b[(k + 1) % 5], a[(k + 1) % 5])) for k in range(5)]; x += w + gap; i += 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, WH, "noline", smooth=False); _hull(o, .011, taper=0)
    for z in (.02, .36): q = box(f"{n}r{z}", x1 - x0 + .1, .05, .07, ((x0 + x1) / 2, y + .055, z), WH, 0); _hull(q, .010, taper=0)
fence("fen", -7, 7, 7.2)
# neighbours' houses with windows that light up
WINON, WINK = selflit("win", "#ffd45a", 1.), []
def cottage(n, x, y, w, d, h, col, roof, wins, chim=True):
    c = T.toon("ga_h" + col[1:], "#ffffff", tex=P.planks("ga_" + n, col, "#" + "".join(f"{int(int(col[i:i+2], 16) * .72):02x}" for i in (1, 3, 5)), 9, vertical=False, knots=False, nails=False, grain=.1, size=512), shadow=(.56, .52, .80)); b = T.box(n, (w, d, h + .5), (x, y, h / 2 - .75 + .2), c, c="noline"); T.uv_box(b, 1.8); _hull(b, .03, taper=0); z = h - .32
    rm = T.toon("ga_r" + roof[1:], roof, shadow=(.56, .48, .76)); bm = bmesh.new(); o_ = .28; rh = w * .42; pr = [(-w / 2 - o_, z - .10), (0, z + rh), (w / 2 + o_, z - .10), (w / 2 + o_, z - .26), (0, z + rh - .18), (-w / 2 - o_, z - .26)]; A_ = [[bm.verts.new((x + a, y + q, b_)) for a, b_ in pr] for q in (-d / 2 - .25, d / 2 + .25)]; bm.faces.new((A_[0][0], A_[0][1], A_[0][4], A_[0][5])); bm.faces.new((A_[0][1], A_[0][2], A_[0][3], A_[0][4])); [bm.faces.new((A_[0][k], A_[1][k], A_[1][(k + 1) % 6], A_[0][(k + 1) % 6])) for k in range(6)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n + "r", bm, rm, "noline", smooth=False); _hull(o, .03, taper=0)
    bm = bmesh.new(); bm.faces.new([bm.verts.new((x + a, y - d / 2 - .012, b_)) for a, b_ in ((-w / 2, z - .22), (w / 2, z - .22), (0, z + rh - .20))]); o = T.mesh_obj(n + "g", bm, c, "noline", smooth=False); T.uv_box(o, 1.8)
    if chim: q = box(n + "c", .30, .30, .9, (x + w * .28, y, z + rh * .62), T.toon("ga_chim", "#c9553a", shadow=(.56, .48, .74)), .02); _hull(q, .025, taper=0)
    for i, (a, b_, ww, hh) in enumerate(wins):
        q = box(f"{n}w{i}", ww + .14, .10, hh + .14, (x + a, y - d / 2 - .02, b_), WH, .015); _hull(q, .018, taper=0); m = selflit(f"pane{n}{i}", "#7fc4e8"); q = box(f"{n}p{i}", ww, .10, hh, (x + a, y - d / 2 - .045, b_), m, 0); WINK.append((m.node_tree.nodes, len(WINK))); [box(f"{n}m{i}{k}", *(( .035, .10, hh) if k else (ww, .10, .035)), (x + a, y - d / 2 - .058, b_), WH, 0) for k in (0, 1)]
cottage("hsA", -3.6, 13.5, 3.6, 3.2, 2.5, "#ffb84a", "#d8463c", ((-.85, .75, .62, .80), (.85, .75, .62, .80), (0, 2.65, .46, .56))); cottage("hsB", 3.5, 16.0, 3.8, 3.2, 2.7, "#ff8fa0", "#6a5ac8", ((-.95, .85, .66, .85), (.80, .85, .66, .85), (0, 2.90, .5, .6))); cottage("hsC", 9.5, 15, 3.4, 3, 2.4, "#8ad0c0", "#e27a3a", ((-.8, .8, .6, .8), (.8, .8, .6, .8))); cottage("hsD", -10.2, 15.5, 3.6, 3, 2.5, "#b8a0f0", "#3f8f7a", ((-.8, .8, .6, .8), (.8, .8, .6, .8)))
for i, (x, y, h, r_, s) in enumerate(((-6.6, 11.5, 1.6, 1.05, 1), (.15, 12.4, 1.2, .95, 4), (6.4, 11.8, 1.7, 1.1, 2), (-1.05, 19.5, 2.2, 1.3, 5), (12, 12, 2, 1.2, 3), (-12.5, 12, 2, 1.2, 7))): tree(f"tr{i}", x, y, h, c="noline", r=r_, seed=s, low=True)
for o in [q for q in bpy.data.objects if q.name.startswith("tr") and "_c" in q.name]: _hull(o, .035, taper=0)
for i in range(11):                             # flower bushes along the fence
    x = -4.6 + .92 * i; r = .30 + .06 * (i * 7 % 3); o = blob(f"bush{i}", (r, r * .8, r * .8), (x, 6.55, -.30), LEAF[i % 3], "noline", 40 + i); _hull(o, .018, taper=0)
    for k in range(5): a = k * 1.3 + i; q = T.ell(f"bf{i}{k}", (.052,) * 3, (x + r * .75 * math.cos(a), 6.55 - r * .72, -.24 + r * .5 * math.sin(a)), T.toon("ga_fl" + "abc"[i % 3], ("#ff5a8a", "#ffe04a", "#ffffff")[i % 3], shadow=(.7, .6, .85)), c="noline", seg=10, rings=6); _hull(q, .010, taper=0)
# ---------------- porch things: hanging basket, lamp, boots, bucket
LAN = _em("lan"); LAN.location = (.98, YR - .32, 2.50); A(LAN, rod("lanr", V((0, 0, -.02)), V((0, 0, .5)), .010, IRONP, c="noline"), .006); LMG = selflit("lantern", "#fff0a0", 1.1); A(LAN, _cyl("lang", .075, .17, (0, 0, -.19), LMG), .007); lb = soft("ip_lan", "#2f4aa0", shade=(.52, .52, .80), lo=0., hi=1.25, gloss=.4)
A(LAN, lathe("lant", [(0, -.01), (.03, -.02), (.12, -.10), (.12, -.115), (0, -.115)], lb, "noline", 24), .007); A(LAN, lathe("lanb", [(0, -.27), (.095, -.27), (.105, -.29), (.09, -.32), (0, -.32)], lb, "noline", 24), .007)
BSK = _em("bsk"); BSK.location = (-.92, YR - .30, 2.10); A(BSK, lathe("bskp", [(0, -.16), (.10, -.15), (.19, -.03), (.21, .02), (0, .02)], sf("bask", "#c9853f"), "noline", 28), .009)
for s in (-1, 1): A(BSK, rod(f"bskr{s}", V((s * .18, 0, .01)), V((0, 0, .80)), .006, IRONP, c="noline"), .003)
for i in range(7): a = i * .9; o = blob(f"bskl{i}", (.10, .10, .085), (.13 * math.cos(a), .10 * math.sin(a), .05 + .05 * (i % 2)), LEAF[i % 3], "noline", 70 + i, 12, 8); A(BSK, o, .008)
for i in range(9): a = i * .73; o = T.ell(f"bskf{i}", (.032, .032, .032), (.20 * math.cos(a), -.10 - .08 * abs(math.sin(a)), .03 + .13 * (i % 3) / 2 - .06), T.toon("ga_flz" + "ab"[i % 2], ("#ff4f7a", "#ffd23f")[i % 2], shadow=(.7, .55, .8)), c="noline", seg=12, rings=8); A(BSK, o, .007)
# ---------------- sky: three painted skies, mixed by three numbers
SKY = {k: _knob("sky_" + k, "V") for k in ("ev", "ni")}
def sk_ev(d, S): grad(d, S, ((0, "#ffe08a"), (.22, "#ffc06a"), (.38, "#ff8a68"), (.55, "#d8609a"), (.75, "#7a52c0"), (1, "#4a3fa8"))); puffy(d, S, ((.30, .60, 1.1), (.66, .52, 1.3), (.47, .40, .8), (.84, .34, 1.), (.14, .36, .9)), ("#c85a9a", "#ffb08a"))
def sk_ni(d, S):
    grad(d, S, ((0, "#5a6ad8"), (.25, "#3f48b8"), (.5, "#2c2f94"), (1, "#1a1a62"))); r = random.Random(9); w, h = S
    for i in range(190):
        x, y, q = r.randint(0, w), r.randint(0, int(h * .80)), r.choice((2, 2, 3, 4)); d.ellipse((x - q, y - q, x + q, y + q), fill=r.choice(("#ffffff", "#dfe6ff", "#fff2c0")))
def _skymat():
    m = bpy.data.materials.new("sky_all"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; [N.remove(n) for n in list(N)]; I = []
    for n, fn in (("ev", sk_ev), ("ni", sk_ni), ("mo", sk_mo)): i = N.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(tex("po_sky" + n, (2048, 1400), fn)); I.append(i.outputs[0])
    c = T._mix(N, L, I[2], I[0], _grp(N, SKY["ev"][0])); c = T._mix(N, L, c, I[1], _grp(N, SKY["ni"][0])); e = N.new("ShaderNodeEmission"); L.new(c, e.inputs[0]); o = N.new("ShaderNodeOutputMaterial"); L.new(e.outputs[0], o.inputs[0]); return m
bm = bmesh.new(); vs = [bm.verts.new((x, 60, z)) for x, z in ((-42, -12), (42, -12), (42, 45.4), (-42, 45.4))]; bm.faces.new(vs); SKYO = T.mesh_obj("skyo", bm, _skymat(), "noline", smooth=False); uvplane(SKYO); SKYO.visible_shadow = False
SUNO = T.ell("suno", (2.3, .1, 2.3), (0, 58, 0), selflit("sun", "#fff2b0", 1.15), c="noline", seg=40, rings=20); MOON = _em("moon"); mo_ = T.ell("moono", (1.9, .1, 1.9), (0, 0, 0), selflit("moon", "#fff8dc", 1.1), c="noline", seg=40, rings=20); mo_.parent = MOON
for x, z, r in ((-.6, .5, .42), (.7, -.3, .55), (-.2, -.9, .30), (.5, .95, .26)): q = T.ell(f"cr{x}", (r, .05, r), (x, -.12, z), selflit("crater", "#e8dcae"), c="noline", seg=20, rings=10); q.parent = MOON
[setattr(o, "visible_shadow", False) for o in [SUNO, *MOON.children]]
def sunray(name, n=12):
    e = _em(name)
    for i in range(n): a = TAU * i / n; bm = bmesh.new(); bm.faces.new([bm.verts.new((r * math.cos(a + d), 0, r * math.sin(a + d))) for r, d in ((2.8, -.08), (3.9 if i % 2 else 3.5, 0), (2.8, .08))]); o = T.mesh_obj(f"{name}{i}", bm, selflit("sun", "#fff2b0", 1.15), "noline", smooth=False); o.parent = e; o.visible_shadow = False
    return e
RAYS = sunray("rays")
# every key: sun direction (it shines to), energy, sun colour, AMB, ICE, weight evening sky, weight night sky
KEYS = [(0., (-.72, -.30, -.42), .98, "#ffd096", "#ffe0bc", "#fff2e2", 1., 0.), (.55, (-.86, -.25, -.24), .80, "#ffb070", "#f2ac98", "#ffe0d0", 1., .06), (1., (-.95, -.2, -.14), .12, "#ff9a70", "#a886d2", "#e6c8f0", .9, .55), (1.25, (.80, .1, -.35), .06, "#b8c8ff", "#7f84dc", "#c4c4fa", .6, .9), (2., (.62, .28, -.70), .80, "#cfdcff", "#7a8cf0", "#c8d2ff", 0., 1.),
        (2.35, (.45, .3, -.75), .55, "#cfdcff", "#8c9af4", "#d0d8ff", 0., .85), (2.6, (.70, -.25, -.22), .20, "#ffd0b8", "#c4c0fa", "#efe2ff", 0., .30), (3., (.62, .52, -.62), 1.0, "#fff0d8", "#f6fbff", "#ffffff", 0., 0.)]
def _lin(h): return V(T.hexrgb(h)[:3])
def tod(t):
    i = max(j for j, k in enumerate(KEYS) if t >= k[0] or j == 0); a = KEYS[i]; b = KEYS[min(i + 1, len(KEYS) - 1)]; u = 0 if a is b else max(0, min(1, (t - a[0]) / (b[0] - a[0]))); u = u * u * (3 - 2 * u)
    light(V(a[1]).normalized().lerp(V(b[1]).normalized(), u), lerp(a[2], b[2], u), tuple(_lin(a[3]).lerp(_lin(b[3]), u))); AMB.default_value = (*_lin(a[4]).lerp(_lin(b[4]), u), 1); ICEA.default_value = (*_lin(a[5]).lerp(_lin(b[5]), u), 1); SKY["ev"][1].default_value = lerp(a[6], b[6], u); SKY["ni"][1].default_value = lerp(a[7], b[7], u)
    e = max(0, min(1, t / 1.05)); SUNO.location = (lerp(5.0, 7.5, e), 58, lerp(14.5, 1.0, e ** 1.3)); RAYS.location = SUNO.location; show(RAYS, .9 if t < 1.6 else 0)
    if t > 2.3: q = ss((t - 2.42) / .58); SUNO.location = (-7.5, 58, lerp(2.0, 16.6, q)); RAYS.location = SUNO.location; show(RAYS, .9)
    q = max(0, min(1, (t - .95) / 1.0)); MOON.location = (lerp(5.5, -3.2, q), 57, lerp(2., 14.6, math.sin(q * math.pi / 2)) - 30 * ss((t - 2.12) / .30)); RAYS.rotation_euler = (0, t * .8, 0)
    ni = ss((t - .55) / .4) * (1 - ss((t - 2.42) / .25))
    for N, k in WINK:
        on = ni * (1 - ss((t - 1.45 - .11 * k) / .06)); em = next(n for n in N if n.bl_idname == "ShaderNodeEmission"); em.inputs[0].default_value = (*(_lin("#6fb4e0") * V(AMB.default_value[:3]).magnitude * .58).lerp(_lin("#ffd45a"), on), 1)
    em = next(n for n in LMG.node_tree.nodes if n.bl_idname == "ShaderNodeEmission"); lo = ss((t - .35) / .35) * (1 - ss((t - 2.5) / .3)); em.inputs[0].default_value = (*(_lin("#cfe4f0") * V(AMB.default_value[:3]).magnitude * .58).lerp(_lin("#fff0a0"), lo), 1)
FROSTY = ("po_", "ga_", "ip_cat", "ip_barrel", "ip_hoop", "ip_pump", "leaf", "pc_bask", "ip_lan", "ironp", "ip_grim", "ip_gbase", "bark")
