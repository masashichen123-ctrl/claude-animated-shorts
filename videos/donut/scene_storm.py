# "Why do donuts have holes?" - the wilder story: night storm, donut jammed on the ship's wheel; then old Gregory by the fire with the pepper box lid.
import os, sys; os.environ["BLIGHT"] = "storm"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "barber3d"))
import look
look.PRESETS["storm"] = dict(top="#0f1454", mid="#1b277e", hor="#3260aa", gnd="#16306c", sun=(0.52, 0.72, -0.60), col="#e8f0ff", tint=(0.66, 0.76, 1.00), k=1.0)
from common import *; from common import _em, _hull, _add, _p
from mathutils import Quaternion as Q
import common

# ================================================================ timing: everything hangs on these frames
F0, F1 = 831, 1127
FLASH = 899               # the one lightning flash ("storm" 902)
CUT2 = 908                # closer: the donut goes on the spoke
JAM = 923                 # impact ("jammed" 925)
CUT3 = 983                # "so he could steer with both hands"
GRAB = 1016               # both hands on the wheel ("both" 1021)
SPIN = 1012               # the wild wheel has gone once round
CUT4 = 1040               # the cardboard storm is pulled apart, old Gregory by the fire ("But" 1051)
OPEN = 1043
LIFT = 1089               # the lid comes off the box, up by 1099 ("pepper box" 1101)

def key(f, ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
soft_ss = lambda t: (lambda q: q * q * (3 - 2 * q))(max(0.0, min(1.0, t)))
OFF_ = {1: 11, 4: 40, 6: 6}
common.blink = lambda f, seed, off=False: 0 if off else int((f + OFF_.get(seed, 0)) % 74 in (0, 1, 2))
def grip(act, f, s, w):
    d = (act.ch.hand_world(s) - w).length
    if d > 0.02: print(f"REACH {f} {act.ch.name}{s} {d:.3f}", flush=True)
def everything(): return set(bpy.data.objects)
BASE_ = everything()

# ================================================================ STORM SET (ship along y, stern at the back)
DW, SY = 1.95, 2.35                 # deck half width, stern rail y
DECK = T.toon("st_deck", "#ffffff", tex=P.planks("st_deck", "#a9705c", "#4c2a34", 7, size=1024, joints=True), gloss=0.35)
BUL = T.toon("st_bul", "#ffffff", tex=P.planks("st_bul", "#2f9a86", "#14504e", 4, size=512, vertical=False, nails=False))
RAIL = T.toon("st_rail", "#ffffff", tex=P.planks("st_rail", "#d8563a", "#7a2a22", 3, size=512, vertical=False, nails=False, knots=False))
MASTM = T.toon("st_mast", "#d08a4a")
GOLD = T.toon("st_gold", "#f0b83a", gloss=0.6); ROPE = T.toon("st_rope", "#e6c98c"); DKW = T.toon("st_dk", "#6a3a2c")
GLOW = T.flat("st_glow", "#ffd36a", 2.4)
def halo_mat(col, k):
    m = bpy.data.materials.get("st_halo" + col[1:]) or T.flat("st_halo" + col[1:], col, 1.0, k); N = m.node_tree.nodes; L = m.node_tree.links; mx = next(n for n in N if n.bl_idname == "ShaderNodeMixShader")
    tc_ = N.new("ShaderNodeTexCoord"); ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(tc_.outputs["Object"], ln.inputs[0]); mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHERSTEP"
    mr.inputs["From Min"].default_value = 1; mr.inputs["From Max"].default_value = 0; mr.inputs["To Max"].default_value = k; L.new(ln.outputs["Value"], mr.inputs["Value"]); L.new(mr.outputs[0], mx.inputs[0]); return m
HALO = halo_mat("#ffb03a", .60)
def halo(name, loc, r, mat=None):
    """soft round glow facing us"""
    root = _em(name); root.location = loc; bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=40, radius=1); o = T.mesh_obj(f"{name}0", bm, mat or HALO, "noline", smooth=False)
    o.scale = (r,) * 3; o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, .02, 0); o.parent = root; o.visible_shadow = False
    return root
def lantern(name, x, y, z, s=1.0):
    T.cyl(name + "b", 0.085 * s, 0.03 * s, (x, y, z), GOLD, seg=8); g = T.cyl(name + "g", 0.062 * s, 0.17 * s, (x, y, z + 0.10 * s), GLOW, c="noline", seg=8, r2=0.075 * s); g.visible_shadow = False
    for i in range(4): a = i * math.pi / 2 + .4; rod(f"{name}r{i}", (x + .073 * s * math.cos(a), y + .073 * s * math.sin(a), z), (x + .085 * s * math.cos(a), y + .085 * s * math.sin(a), z + .19 * s), .008 * s, GOLD)
    T.cyl(name + "t", 0.10 * s, 0.08 * s, (x, y, z + 0.23 * s), GOLD, seg=8, r2=0.03 * s); T.ell(name + "k", (.025 * s,) * 3, (x, y, z + .285 * s), GOLD, seg=12, rings=8)
    halo(name + "h", (x, y - .02, z + .1 * s), .55 * s)
def coil(name, x, y, z=0.0, r=0.16, n=4, rot=(0, 0, 0)):
    for i in range(n): o = torus(f"{name}{i}", r - 0.012 * (i % 2), 0.022, (x, y, z + 0.022 + 0.036 * i), rot, ROPE, seg=28, rs=8)
def ship():
    d = T.box("deck", (2 * DW, 8.2, 0.12), (0, -1.75, -0.06), DECK); d.data.transform(Matrix.Identity(4)); me = d.data      # planks run along the ship
    T.uv_box(d, 1.5); uv = me.uv_layers.active.data
    for l in uv: l.uv = (l.uv[1], l.uv[0]) if False else (l.uv[0], l.uv[1])
    b, r, s_ = MB(), MB(), MB()
    b.box((2 * DW, 0.10, 0.52), (0, SY, 0.26)); r.box((2 * DW + .2, 0.22, 0.07), (0, SY - .02, 0.55)); r.box((2 * DW, .05, .06), (0, SY - .07, .10))
    for s in (-1, 1):
        b.box((0.10, 6.4, 0.52), (s * DW, SY - 3.2, 0.26)); r.box((0.22, 6.4, 0.07), (s * (DW - .02), SY - 3.2, 0.55)); r.box((.05, 6.3, .06), (s * (DW - .07), SY - 3.2, .10))
        for i in range(8): s_.box((0.10, 0.09, 0.50), (s * (DW - .07), SY - .45 - .72 * i, 0.27))
    for i in range(6): s_.box((0.09, 0.10, 0.50), (-DW + .4 + .62 * i, SY - .08, 0.27))
    b.obj("bulw", BUL, W, 0.9); r.obj("rails", RAIL, W, 0.9); s_.obj("stan", T.toon("st_stan", "#f3dfb0"), W)
    # stern lantern posts
    for i, x in enumerate((-1.30, 1.42)): rod(f"lp{i}", (x, SY - .02, .55), (x, SY - .02, .98), .035, GOLD); lantern(f"ln{i}", x, SY - .02, .99, 1.5)
    # mast, yards, cleats
    rod("mast", (MX, MY, 0), (MX, MY, 6.2), .105, MASTM); T.cyl("mastb", .19, .16, (MX, MY, .08), DKW, seg=20)
    for i, z in enumerate((.55, .62, 1.62, 1.69)): T.cyl(f"mb{i}", .118, .045, (MX, MY, z), ROPE, seg=20)
    rod("yard", (MX - 1.35, MY - .16, SZ1 + .04), (MX + 1.35, MY - .16, SZ1 + .04), .055, MASTM); T.cyl("yardk", .15, .12, (MX, MY - .08, SZ1 + .04), DKW, seg=16)
    rod("yard2", (MX - 1.1, MY - .16, 5.4), (MX + 1.1, MY - .16, 5.4), .045, MASTM)
    # shrouds with ratlines, both sides
    for s in (-1, 1):
        top = V((MX + .06 * s, MY, 5.6)); bs = [V((s * (DW - .03), MY - .75 + .42 * i, .58)) for i in range(4)]
        for i, p in enumerate(bs): rod(f"shr{s}{i}", p, top, .014, ROPE); T.ell(f"dead{s}{i}", (.035, .045, .045), p + (top - p) * .035, DKW, seg=12, rings=8)
        for j in range(1, 17):
            u = j * .052
            for i in range(3): rod(f"rat{s}{j}{i}", bs[i].lerp(top, u), bs[i + 1].lerp(top, u), .008, ROPE, c="noline")
    # deck furniture
    barrel("sb0", -1.55, 1.25, s_=.95); barrel("sb1", -1.60, .62, s_=.80); coil("rc", -1.10, .42); coil("rc2", 1.55, 1.75, r=.18)
    bx = MB(); bx.box((.55, .45, .42), (1.40, 1.62, .21)); bx.box((.36, .34, .30), (1.42, 1.60, .57)); bx.obj("crates", OAK, W, .8)
    for i, x in enumerate((1.18, 1.62)): T.box(f"crs{i}", (.05, .47, .43), (x, 1.615, .215), DKW)
    g = MB(); g.box((.74, .06, .10), (-.35, -.94, .05)); g.box((.74, .06, .10), (-.35, -1.56, .05))          # hatch grating and rope in front
    for q in (-1, 1): g.box((.06, .60, .10), (-.35 + .34 * q, -1.25, .05))
    for i in range(5): g.box((.04, .58, .06), (-.59 + .12 * i, -1.25, .05)); g.box((.64, .04, .05), (-.35, -1.45 + .10 * i, .045))
    g.obj("hatch", RAIL, W, .8); T.box("hatchd", (.62, .56, .012), (-.35, -1.25, .008), T.flat("st_hold", "#1a1230"), c="noline"); coil("rc3", 1.18, -.55, r=.17)
    # binnacle: compass stand beside the wheel
    x, y = 1.28, .62; T.cyl("bi0", .17, .10, (x, y, .05), DKW, seg=8); T.cyl("bi1", .125, .55, (x, y, .36), T.toon("st_bin", "#3f6fd0", gloss=.3), seg=8); T.cyl("bi2", .165, .06, (x, y, .66), GOLD, seg=20); T.ell("bi3", (.14, .14, .13), (x, y, .69), GOLD, seg=24, rings=12); T.cyl("bi4", .075, .02, (x, y - .118, .745), T.flat("st_cg", "#fff2c0", 1.2), seg=20, rot=(D2(62), 0, 0))
    for s in (-1, 1): T.ell(f"bis{s}", (.05, .05, .05), (x + .19 * s, y, .66), T.toon("st_red", "#e2453b", gloss=.4), seg=16, rings=10)
MX, MY, SZ0, SZ1 = -.72, 1.55, 2.25, 3.85
ship()
# ------------------------------------------------ sail (bellies toward us), pennant
def grid_obj(name, nu, nv, mat, c, uvs=(1, 1)):
    bm = bmesh.new(); ul = bm.loops.layers.uv.new(); vv = [[bm.verts.new((i, 0, j)) for i in range(nu + 1)] for j in range(nv + 1)]
    for j in range(nv):
        for i in range(nu):
            fc = bm.faces.new((vv[j][i], vv[j][i + 1], vv[j + 1][i + 1], vv[j + 1][i]))
            for lp, (a, b) in zip(fc.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))): lp[ul].uv = (a / nu * uvs[0], b / nv * uvs[1])
    return T.mesh_obj(name, bm, mat, c)
def setco(o, a): o.data.vertices.foreach_set("co", np.asarray(a, np.float32).ravel()); o.data.update()
CANV = T.toon("st_canv", "#ffffff", tex=P.planks("st_canv", "#ffefc4", "#d09a62", 6, size=1024, nails=False, knots=False, grain=0.3), shadow=(0.66, 0.60, 0.80))
SAIL = grid_obj("sail", 30, 20, CANV, W, (1.3, 1)); SAIL2 = grid_obj("sail2", 24, 14, CANV, W, (1.0, .8)); PEN = grid_obj("pennant", 22, 4, T.toon("st_pen", "#ff5a3c"), W)
su, sv = np.meshgrid(np.linspace(-1, 1, 31), np.linspace(0, 1, 21)); tu, tv = np.meshgrid(np.linspace(-1, 1, 25), np.linspace(0, 1, 15)); pu, pv_ = np.meshgrid(np.linspace(0, 1, 23), np.linspace(-1, 1, 5))
def sails(f):
    g = .85 + .15 * math.sin(f * .16) + .05 * math.sin(f * .47)
    def one(u, v, w, z0, z1, d):
        be = (1 - u ** 2) * np.sin(np.pi * np.clip(v * .92 + .04, 0, 1)) ** .75; rip = .018 * np.sin(u * 7 + v * 5 - f * .75) * (1 - v)
        x = MX + u * w * (1 - .10 * np.sin(np.pi * v)); y = MY - .24 - d * g * be + rip; z = z0 + (z1 - z0) * v + .20 * (1 - u ** 2) * (1 - v) ** 2
        return np.stack([x, y, z], -1)
    setco(SAIL, one(su, sv, 1.26, SZ0, SZ1, .50)); setco(SAIL2, one(tu, tv, 1.0, SZ1 + .15, 5.36, .38))
    s = pu; x = MX + .95 * s; z = 5.0 + pv_ * .10 * (1 - s) - .05 * s + .07 * s * np.sin(s * 8 - f * .55); y = MY - .75 + .05 * s * np.sin(s * 9 - f * .5); setco(PEN, np.stack([x, y, z - 1e3], -1))   # kept out of view
for i, u in enumerate((-1, 1)): rod(f"sheet{i}", (MX + u * 1.24, MY - .24, SZ0), (u * (DW - .05) - (0 if u > 0 else 0), MY - 1.3, .58), .014, ROPE)
# ------------------------------------------------ sea, sky dressing: all hang on SEA, which rolls against the ship
SEA = _em("sea_root"); SEA.location = (0, 0, 0)
gx = np.linspace(-1, 1, 151); gx = np.sign(gx) * (np.abs(gx) ** 1.35) * 30; gy = -2.0 + 50 * np.linspace(0, 1, 121) ** 1.7; GX, GY = np.meshgrid(gx, gy)
def sea_mat():
    m = bpy.data.materials.new("sea"); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission"); at = N.new("ShaderNodeAttribute"); at.attribute_name = "h"
    tc_ = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.1, 2.6, 1.6); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 1.5
    L.new(tc_.outputs["Object"], mp.inputs[0]); L.new(mp.outputs[0], nz.inputs["Vector"])
    a = T._math(N, L, "SUBTRACT", nz.outputs[0], .5); a = T._math(N, L, "MULTIPLY", a, .42); h = T._math(N, L, "ADD", at.outputs["Fac"], a)
    r = N.new("ShaderNodeValToRGB"); c = r.color_ramp; c.interpolation = "LINEAR"; e = c.elements
    pts = [(0, "#101f5e"), (.26, "#13286f"), (.30, "#173a8a"), (.50, "#1a4a9a"), (.54, "#1d6fae"), (.70, "#2388b6"), (.735, "#3cb6c4"), (.90, "#4cc3cb"), (.93, "#d6f6f6"), (1, "#eefcff")]
    e[0].position = 0; e[0].color = T.hexrgb(pts[0][1]); e[1].position = 1; e[1].color = T.hexrgb(pts[-1][1])
    for p, col in pts[1:-1]: q = e.new(p); q.color = T.hexrgb(col)
    L.new(h, r.inputs[0]); L.new(r.outputs[0], em.inputs[0]); L.new(em.outputs[0], out.inputs[0]); return m
SEAO = grid_obj("sea", 150, 120, sea_mat(), FAR); SEAO.data.attributes.new("h", "FLOAT", "POINT"); SEAO.parent = SEA; SEAO.visible_shadow = False
def crest(p, k=2.2): return 2 * ((np.sin(p) + 1) / 2) ** k - .62
def sea(f):
    t = f - F0; x, y = GX, GY; far = np.clip((y - 2) / 16, 0, 1)
    A = .55 + .95 * far; wob = .55 * np.sin(x * .33 + 1.1) + .35 * np.sin(x * .71 - t * .02)
    h1 = crest(y * .95 + wob * 1.6 + x * .10 + t * .085); h2 = crest(x * .62 + y * .42 + 1.0 + t * .06, 1.6); h3 = np.sin(x * 1.7 - y * 1.1 + t * .16)
    h = A * h1 + .42 * A * h2 + .07 * h3
    for t0, cx, cy, amp, w in SURGE: h = h + amp * math.exp(-((f - t0) / 9.0) ** 2) * np.exp(-((x - cx) / w) ** 2 - ((y - cy) / 1.0) ** 2)      # waves that break at the rail
    n = np.clip((h / (A * 1.55) + .62) / 1.80, 0, 1.1); z = -1.05 + .25 * far + h
    inside = np.clip((DW + .55 - np.abs(x)) / .35, 0, 1) * np.clip((SY + .6 - y) / .35, 0, 1); z = z * (1 - inside) + np.minimum(z, -1.6) * inside
    setco(SEAO, np.stack([x, y, z], -1)); SEAO.data.attributes["h"].data.foreach_set("value", np.asarray(n, np.float32).ravel())
SURGE = [(846, .65, 3.7, 1.7, 1.1), (891, -3.1, 1.6, 1.7, 1.2), (957, 3.0, 2.6, 1.5, 1.1), (1009, -3.0, 2.2, 1.6, 1.2)]
CLM = [T.toon(f"st_cl{i}", c, shadow=(.60, .62, .92), soft=.25, ao=False) for i, c in enumerate(("#4c50a4", "#3b4192", "#6a5cb0"))]
def scloud(name, x, y, z, s_, seed, m):
    rr = random.Random(seed)
    for k in range(7):
        dx = (-1.8 + .6 * k) * s_ + rr.uniform(-.2, .2) * s_; rad = rr.uniform(.55, .95) * s_ * (1.05 - .13 * abs(k - 3)); o = blob(f"{name}{k}", (rad * 1.25, rad * .8, rad * .8), (x + dx, y + rr.uniform(-.4, .4) * s_, z + rad * .25), CLM[m], FAR, seed * 7 + k, 18, 12); o.parent = SEA
CLOUDS = []
for i, a in enumerate(((-15, 46, 12.5, 4.0, 1, 1), (12, 48, 10.5, 3.6, 2, 0), (1, 52, 21, 5.2, 3, 1), (17, 50, 21, 4.6, 4, 2), (-17, 52, 22, 4.8, 5, 0), (-5, 50, 29, 5.0, 6, 2), (12, 52, 30, 5.5, 7, 1), (-2, 54, 9, 3.0, 8, 2))): scloud(f"scl{i}", *a)
MOON = _em("moonr"); MOON.parent = SEA; o = T.cyl("moon", 2.1, .2, (0, 0, 0), T.flat("st_moon", "#fff0a8", 1.6), c=FAR, seg=48, rot=(D2(90), 0, 0)); o.parent = MOON
halo("moonh", (0, .4, 0), 6.5, halo_mat("#ffe08a", .60)).parent = MOON
def bolt():
    bm = bmesh.new(); c = [(0, 0), (-1.2, -3.2), (.3, -3.5), (-1.5, -7.4), (.2, -7.7), (-1.1, -12)]; w = [.62, .55, .60, .45, .42, .02]
    L_ = [bm.verts.new((x - q, 0, z)) for (x, z), q in zip(c, w)]; R_ = [bm.verts.new((x + q, 0, z)) for (x, z), q in zip(c, w)]
    for i in range(5): bm.faces.new((L_[i], L_[i + 1], R_[i + 1], R_[i]))
    o = T.mesh_obj("bolt", bm, T.flat("st_bolt", "#fffbd0", 2.2), "noline", smooth=False); o.location = (-5.4, 43, 13.5); o.parent = SEA; return o
BOLT = bolt()
# ------------------------------------------------ rain, deck splashes, spray
rr = np.random.default_rng(5); NR = 260; RP = rr.random((NR, 3)) * np.array([6.4, 4.9, 5.4]) + np.array([-3.2, -.7, 0]); RL = rr.uniform(.20, .36, NR); RS = rr.uniform(.9, 1.15, NR)
bm = bmesh.new()
for i in range(NR): bm.faces.new([bm.verts.new((i, 0, q)) for q in range(4)])
RAIN = T.mesh_obj("rain", bm, T.flat("st_rain", "#d3f1ff", 1.0, .62), "noline", smooth=False); RAIN.visible_shadow = False
def rain(f):
    v = np.array([-.15, 0, -.40]); p = RP + (f - F0) * v * RS[:, None]; p[:, 0] = (p[:, 0] + 3.2) % 6.4 - 3.2; p[:, 2] = p[:, 2] % 5.4
    d = v / np.linalg.norm(v); s = np.array([d[2], 0, -d[0]]) * .0052; e = p - d * RL[:, None]; setco(RAIN, np.stack([p - s, p + s, e + s * .4, e - s * .4], 1))
SPL = []
for i in range(44):
    o = torus(f"spl{i}", .030, .006, (0, 0, -20), (0, 0, 0), T.flat("st_spl", "#e6f9ff"), c="noline", seg=14, rs=5); o.visible_shadow = False; SPL.append(o)
def splashes(f):
    for i, o in enumerate(SPL):
        n, q = divmod(f + i * 3, 9); r_ = random.Random(n * 97 + i); k = .3 + q / 5
        o.location = (r_.uniform(-1.8, 1.8), r_.uniform(-1.9, 2.1), .012); o.scale = (k, k, max(.05, 1 - q / 6)) if q < 6 else (0, 0, 0)
DRP = [drop(f"spy{i}", "#e9fbff", 1.0) for i in range(60)]
for o in DRP: o.visible_shadow = False
BURST = [(847, (.60, 2.25, .66), 1.25), (892, (-1.98, 1.25, .62), 1.0), (958, (1.98, 2.0, .62), .8), (1009, (-1.98, 1.7, .62), 1.0)]
FOAM = puffs(9)
STERN = 847; DRP2 = [drop(f"spz{i}", ("#e9fbff", "#7fe3e2")[i % 2], 1.0) for i in range(120)]
FANS = [grid_obj(f"fan{i}", 240, 5, T.flat(f"st_fan{i}", c_), "noline") for i, c_ in enumerate(("#2aa7bd", "#7fe0df", "#f2fdff"))]
for o in DRP2 + FANS: o.visible_shadow = False
fu, fv = np.meshgrid(np.linspace(-1, 1, 241), np.linspace(0, 1, 6))
def fan(n, cx):
    """foam fan that shoots up behind the stern rail, spreads and sinks back behind it: teal at the back, white in front"""
    for i, o in enumerate(FANS):
        o.hide_render = not 0 <= n < 19
        if o.hide_render: continue
        h = (.72, .60, .46)[i] * math.sin(math.pi * min(1, (n + 1.5) / 20.5) ** .62); w = .55 + .20 * eo(n / 12, 2) - .05 * i
        u_ = (fu + 1) * (4.5 + 1.2 * i) + i * .4; b = np.floor(u_).astype(int)     # round scallops of uneven height, like cartoon surf
        tips = .62 + .20 * np.array([random.Random(77 + i * 50 + q).random() for q in range(20)])[b] + .16 * np.sqrt(np.maximum(0, 1 - (2 * (u_ - b) - 1) ** 2)); z = .50 + (h * tips * (1 - np.abs(fu) ** 2.4) + .02) * fv
        setco(o, np.stack([cx + fu * w * (1 + .45 * fv), SY + .16 - .03 * i - .10 * fv, z], -1))
def spray(f):
    t0, c, k = min(BURST, key=lambda b: abs(f - b[0] - 10)); n = f - t0
    for i, o in enumerate(DRP):
        r_ = random.Random(t0 + i); sx = -1 if c[0] > 0 else 1; m = n - r_.randint(0, 3)
        v = V((sx * r_.uniform(-.01, .055), r_.uniform(-.05, .04), r_.uniform(.05, .135))) * k; p = V(c) + V((0, r_.uniform(-.6, .6), 0)) + v * m - V((0, 0, .0052)) * m * m
        q = r_.uniform(.9, 2.0); o.location = p; o.scale = (q,) * 3 if 0 <= m and p.z > .02 and n < 40 else (0,) * 3
    st = t0 == STERN; pose_puffs(FOAM, V(c) + V((0, 0, .10)), .60 * k, 0 if st else n / 22, .35)
    for i, o in enumerate(DRP + DRP2 if st else DRP2):                # the wave over the stern rail: a wide sheet of small drops
        r_ = random.Random(900 + i); m = n - r_.randint(0, 6); x0 = r_.uniform(-.75, .75); v = V((x0 * .035 + r_.uniform(-.010, .010), r_.uniform(-.050, .004), r_.uniform(.035, .125)))
        p = V((c[0] + x0, SY + .02, .60)) + v * m - V((0, 0, .0052)) * m * m; q = r_.uniform(.40, 1.05); o.location = p; o.scale = (q,) * 3 if st and 0 <= m and p.z > .02 and n < 45 else (0,) * 3
    fan(n if st else -1, c[0])
# ------------------------------------------------ the wheel
WZ, WR = .56, .25
WM = soft("wheel", "#a8432e", shade=(.55, .40, .55), lo=0, hi=1.2, gloss=.6); WM2 = soft("wheel2", "#c9603a", shade=(.6, .42, .55), lo=0, hi=1.2, gloss=.6); BR = soft("st_brass", "#ffc43a", shade=(.65, .48, .45), lo=0, hi=1.2, gloss=.8)
WH = _em("wheel"); WH.location = (0, 0, WZ)
def wadd(o, ol=.007): o.parent = WH; _hull(o, ol, taper=0); return o
wadd(torus("wrim", WR, .034, (0, 0, 0), (math.pi / 2, 0, 0), WM, c="noline", seg=56, rs=14)); wadd(torus("wrim2", WR, .012, (0, -.030, 0), (math.pi / 2, 0, 0), BR, c="noline", seg=56, rs=8), .003); wadd(T.cyl("whub", .075, .10, (0, -.01, 0), WM2, c="noline", rot=(math.pi / 2, 0, 0))); wadd(T.ell("whubk", (.045, .035, .045), (0, -.07, 0), BR, c="noline", seg=20, rings=12), .005)
SP0 = (15, 60, 105, 150, 195, 240, 285, 330)
for a in SP0:
    d = V((math.cos(D2(a)), 0, math.sin(D2(a)))); wadd(rod(f"wsp{a}", d * .05, d * WR, .017, WM2, c="noline"), .005)
    h = lathe(f"wh{a}", [(0, WR), (.026, WR + .01), (.022, WR + .045), (.044, WR + .10), (.047, WR + .13), (.036, WR + .18), (.022, WR + .212), (0, WR + .22)], WM2, "noline", 18, smooth=True); h.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); wadd(h, .006)
STAND = MB(); STAND.box((.34, .18, .07), (0, -.23, .035)); STAND.box((.13, .055, .50), (0, -.222, .28)); STAND.obj("wstand", DKW, W); T.cyl("wstax", .035, .20, (0, -.12, WZ), GOLD, rot=(math.pi / 2, 0, 0), seg=16); T.cyl("wstk", .085, .06, (0, -.222, WZ), DKW, rot=(math.pi / 2, 0, 0), seg=24)
def wdir(a): return V((math.cos(D2(a)), 0, math.sin(D2(a))))
def handle(a, r=.385, out=.052):
    """where a hand holds the handle that stands at angle a: on its front, a little on top"""
    d = wdir(a); return V((0, 0, WZ)) + d * r + V((0, -out, 0)) + V((0, 0, .012))
DON = donut("sdon", .118, .058, icing=None, ol=.008); DON.rotation_mode = "QUATERNION"; DR = WR + .105                  # where it sits on the spoke
_z = V((0, 0, 1))
def dq(n, roll=0.0): return _z.rotation_difference(n.normalized()) @ Q((0, 0, 1), roll)
CRB = [T.mesh_obj(f"crb{i}", T.bm_sphere(.013 + .005 * (i % 3), 8, 6), CRUST, "noline") for i in range(14)]
STARS = [star(f"sst{i}") for i in range(7)]
for o in STARS: _hull(o, .0) if False else None
SKID = puffs(6)
# bucket that slides across the deck with the roll
BKT = _em("bkt"); _p(lathe("bktb", [(0, 0), (.085, 0), (.115, .17), (.105, .17), (.078, .015), (0, .015)], T.toon("st_bkt", "#e8a23a"), "noline", 24), BKT, .006); 
for i, (r_, z) in enumerate(((.092, .035), (.111, .14))): o = torus(f"bkh{i}", r_, .008, (0, 0, z), (0, 0, 0), M["dark"], c="noline", seg=24, rs=6); o.parent = BKT
o = torus("bkhd", .108, .007, (0, 0, .17), (0, D2(68), 0), M["dark"], c="noline", seg=24, rs=6); o.parent = BKT
HG = hanson("hg", 1); MATE = sailor("mt", "#f0b429", seed=4)
STORM = everything() - BASE_ - {cam, sun}

# ================================================================ FIRESIDE SET
T.LIGHT_TINT = (1.08, .98, .86)
for q in ("rug_r",): pass
WALLP = T.toon("fs_wall", "#ffffff", tex=P.plaster("fs_wall", "#2f9c94", seed=71, patches=0, cracks=0)); STRP = T.toon("fs_strp", "#46b3a4"); WAIN = T.toon("fs_wain", "#ffffff", tex=P.planks("fs_wain", "#a85a32", "#53261a", 7, size=512, knots=False, nails=False))
FLR = T.toon("fs_floor", "#ffffff", tex=P.planks("fs_floor", "#c07a44", "#5e321c", 6, vertical=False, size=1024, joints=True)); BRK = T.toon("fs_brick", "#ffffff", tex=P.brick("fs_brick", "#cf6a4a", "#f0cfa6", seed=8)); WOOD2 = T.toon("fs_wood", "#ffffff", tex=P.planks("fs_wood", "#8a4526", "#431d12", 4, size=512, vertical=False, nails=False, knots=False)); CRM = T.toon("fs_crm", "#ffedc8"); BRS = T.toon("fs_brs", "#f2b53a", gloss=.6)
RED = T.toon("fs_red", "#d83a3c", grad=.8); RED2 = T.toon("fs_red2", "#ee5a4c", grad=.8)
def picture(name, kind, size=(420, 320)):
    from PIL import Image, ImageDraw
    fn = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(fn):
        w, h = size; S = 3; im = Image.new("RGB", (w * S, h * S)); d = ImageDraw.Draw(im); g = lambda *p: [(x * S, y * S) for x, y in p]
        a, b = ((120, 190, 236), (255, 226, 170)) if kind == "ship" else ((26, 40, 116), (74, 104, 190))
        for y in range(h * S): u = y / h / S; d.line((0, y, w * S, y), fill=tuple(int(p + (q - p) * u) for p, q in zip(a, b)))
        if kind == "ship":
            d.polygon(g((0, 250), (60, 236), (130, 252), (210, 236), (300, 252), (420, 238), (420, 320), (0, 320)), fill=(38, 130, 176))
            d.polygon(g((110, 214), (320, 206), (290, 262), (140, 262)), fill=(150, 66, 40), outline=(40, 20, 30), width=9); d.line(g((116, 226), (312, 220)), fill=(255, 214, 110), width=12)
            for x in (160, 215, 268):
                d.line(g((x, 210), (x, 50)), fill=(70, 38, 26), width=12)
                for y0, y1, q in ((62, 118, 24), (126, 196, 32)): d.polygon(g((x - q, y0), (x + q, y0), (x + q + 5, y1), (x, y1 - 9), (x - q - 5, y1)), fill=(255, 246, 222), outline=(60, 40, 50), width=6)
        else:
            r = random.Random(3)
            for i in range(46): x, y, q = r.uniform(0, w), r.uniform(0, h), r.uniform(1.5, 5); d.ellipse([(x - q) * S, (y - q) * S, (x + q) * S, (y + q) * S], fill=(236, 244, 255))
            d.ellipse([300 * S, 40 * S, 360 * S, 100 * S], fill=(255, 243, 196)); d.polygon(g((0, 270), (120, 232), (260, 262), (420, 226), (420, 320), (0, 320)), fill=(214, 228, 250))
        im = im.resize(size); im.save(fn + f".{os.getpid()}.png"); os.replace(fn + f".{os.getpid()}.png", fn)
    return emit_tex(name, fn, 1.0)
WOOD3 = T.toon("fs_wood3", "#8a4526")
BY = 1.95; FX, FW = -.92, 1.50           # back wall, fireplace centre and width
GX_, GY_ = .20, .42                      # old Gregory's chair
def parlour():
    f_ = T.box("pfl", (6, 7, .1), (0, -1.2, -.05), FLR); T.uv_box(f_, 1.8); H = 3.5
    w = T.box("pbw", (6, .2, H), (0, BY + .1, H / 2), WALLP); T.uv_box(w, 2.2); st = MB()
    for i in range(16): st.box((.12, .012, H - 1), (-2.4 + .34 * i, BY - .006, 1 + (H - 1) / 2))
    st.obj("pst", STRP, "noline")
    wn, tr = MB(), MB(); wn.box((6, .05, .92), (0, BY - .025, .46)); tr.box((6, .10, .08), (0, BY - .05, .95)); tr.box((6, .08, .14), (0, BY - .05, .07)); tr.box((6, .14, .14), (0, BY - .07, 3.0))
    for s in (-1, 1): o = T.box(f"psw{s}", (.2, 7, H), (s * 2.35, -1.2, H / 2), WALLP); T.uv_box(o, 2.2); o.visible_shadow = False; o = T.box(f"pswn{s}", (.05, 7, .92), (s * 2.22, -1.2, .46), WAIN); o.visible_shadow = False
    wn.obj("pwn", WAIN, W, 1.2); tr.obj("ptr", WOOD2, W); bm_ = MB()
    for y in (1.3, .3, -.7): bm_.box((5, .18, .18), (0, y, 3.25))
    o = bm_.obj("pbm", WOOD2, W, 1.); o.visible_shadow = False; c_ = T.box("pce", (6, 7, .1), (0, -1.2, 3.40), CRM); c_.visible_shadow = False
    # fireplace
    fy = BY - .42; b = MB(); b.box((.30, .42, 1.12), (FX - FW / 2 + .15, BY - .21, .56)); b.box((.30, .42, 1.12), (FX + FW / 2 - .15, BY - .21, .56)); b.box((FW - .6, .42, .30), (FX, BY - .21, .97)); b.box((FW * .74, .30, 2.2), (FX, BY - .15, 2.3)); b.obj("fpb", BRK, W, 1.0)
    T.box("fpi", (FW - .6, .03, .84), (FX, BY - .10, .42), T.flat("fs_soot", "#4a2030"), c="noline"); T.box("fph", (FW + .16, .62, .06), (FX, fy - .02, .03), T.toon("fs_slate", "#6a6590"))
    m = MB(); m.box((FW + .20, .56, .09), (FX, BY - .27, 1.165)); m.box((FW + .08, .48, .07), (FX, BY - .24, 1.09)); m.obj("fpm", WOOD2, W, .8)
    for i, (x, y, a) in enumerate(((-.17, 0, 14), (.15, -.03, -16), (0, -.05, 4))): rod(f"lg{i}", (FX + x - .26 * math.cos(D2(a)), BY - .25 + y, .13 + (i == 2) * .10 - .1 * math.sin(D2(a))), (FX + x + .26 * math.cos(D2(a)), BY - .25 + y, .13 + (i == 2) * .10 + .1 * math.sin(D2(a))), .055, tc("#7a4a30"))
    for s in (-1, 1): rod(f"and{s}", (FX + .33 * s, fy - .02, .05), (FX + .33 * s, fy - .02, .36), .018, BRS); T.ell(f"andk{s}", (.04,) * 3, (FX + .33 * s, fy - .02, .38), BRS, seg=14, rings=10)
    # on the mantel: candle, clock, ship model; painting above
    z = 1.21; y = BY - .30
    for i, x in enumerate((-.66, .64)): T.cyl(f"cs{i}", .05, .03, (FX + x, y, z + .015), BRS, seg=16); T.cyl(f"cn{i}", .026, .20, (FX + x, y, z + .13), CRM, seg=12); T.ell(f"cf{i}", (.020, .020, .048), (FX + x, y, z + .27), T.flat("fs_flm", "#ffd878", 2.6), c="noline", seg=12, rings=8)
    T.box("ck", (.26, .13, .24), (FX - .36, y, z + .12), WOOD2); T.cyl("ckt", .13, .13, (FX - .36, y, z + .24), WOOD3, rot=(math.pi / 2, 0, 0), seg=28); T.cyl("ckf", .09, .02, (FX - .36, y - .07, z + .19), T.flat("fs_cf", "#fff6dc"), rot=(math.pi / 2, 0, 0), seg=24)
    for i, (a, l) in enumerate(((-40, .045), (70, .068))): rod(f"ckh{i}", (FX - .36, y - .085, z + .19), (FX - .36 + l * math.sin(D2(a)), y - .085, z + .19 + l * math.cos(D2(a))), .006, M["dark"], c="noline")
    hx = FX + .22; hl = T.mesh_obj("smh", T.bm_sphere(1, 20, 12), T.toon("fs_hull", "#3f6fd0"), W)
    for v in hl.data.vertices: v.co = V((v.co.x * (.21 + .03 * max(0, v.co.z)), v.co.y * .055, min(.25, v.co.z) * .085))
    hl.location = (hx, y, z + .10); T.box("sms", (.16, .07, .03), (hx, y, z + .015), WOOD2)
    for i, x in enumerate((-.09, .05)):
        rod(f"smm{i}", (hx + x, y, z + .1), (hx + x, y, z + .46 - .05 * i), .007, WOOD3)
        for j in range(2): o = T.cyl(f"smsl{i}{j}", .062 - .008 * j, .125, (hx + x, y + .02, z + .22 + .135 * j - .02 * i), CRM, seg=20, r2=.05); o.scale = (1.0, .45, 1)
    fr = MB()
    for a, b_ in (((.86, .06, .06), (FX, BY - .34, 2.40)), ((.86, .06, .06), (FX, BY - .34, 1.84)), ((.06, .06, .60), (FX - .40, BY - .34, 2.12)), ((.06, .06, .60), (FX + .40, BY - .34, 2.12))): fr.box(a, b_)
    fr.obj("pcf", BRS, W); o = T.box("pcc", (.76, .02, .52), (FX, BY - .325, 2.12), picture("fs_ship", "ship")); uvplane(o)
    # window with snow, curtains
    wx = .98; o = T.box("wng", (.86, .02, 1.05), (wx, BY - .012, 1.85), picture("fs_snow", "snow")); uvplane(o); q = MB()
    for a, b_ in (((.98, .08, .08), (wx, BY - .04, 2.41)), ((1.06, .16, .07), (wx, BY - .08, 1.30)), ((.08, .08, 1.1), (wx - .45, BY - .04, 1.85)), ((.08, .08, 1.1), (wx + .45, BY - .04, 1.85)), ((.045, .05, 1.05), (wx, BY - .03, 1.85)), ((.86, .05, .045), (wx, BY - .03, 1.88))): q.box(a, b_)
    q.obj("wnf", CRM, W); rod("crr", (wx - .72, BY - .14, 2.52), (wx + .72, BY - .14, 2.52), .022, BRS)
    for s in (-1, 1):
        g = grid_obj(f"cur{s}", 24, 10, T.toon("fs_cur", "#f0a03a"), W); u, v = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 11)); wd = .34 - .10 * np.sin(np.pi * np.clip(v * 1.2, 0, 1))
        setco(g, np.stack([wx + s * (.68 - u * wd), BY - .14 + .03 * np.sin(u * 22), 1.18 + v * 1.33], -1)); g.data.materials[0].use_backface_culling = False
    # bookshelf right
    sh = MB()
    for z_ in (.0, .42, .82, 1.18): sh.box((.62, .30, .04), (1.95, BY - .2, z_ + .02))
    for s in (-1, 1): sh.box((.04, .30, 1.2), (1.95 + .30 * s, BY - .2, .6))
    sh.obj("bksh", WOOD2, W, .8); r = random.Random(5)
    for j, z_ in enumerate((.04, .46, .86)):
        x = 1.68
        while x < 2.18: w_ = r.uniform(.04, .07); hh = r.uniform(.22, .31); T.box(f"bk{j}{x:.2f}", (w_ - .005, .2, hh), (x + w_ / 2, BY - .2, z_ + hh / 2), T.toon("fsb" + str(r.randrange(5)), ("#e2574a", "#3f8fd0", "#ffd04a", "#7a4fae", "#f3e2c0")[r.randrange(5)]) if False else tc(("#e2574a", "#3f8fd0", "#ffd04a", "#7a4fae", "#f3e2c0")[r.randrange(5)])); x += w_
    # rug
    for i, (r_, c) in enumerate(((1.42, "#c93a48"), (1.28, "#ffd98a"), (1.20, "#3a5fb0"), (.72, "#ffd98a"), (.66, "#c93a48"))): T.cyl(f"prug{i}", r_, .004, (.0, -.25, .003 + .003 * i), T.toon(f"fs_rug{i}", c, grad=.5), seg=56, c="noline")
    # side table with lamp and a plate of ring donuts
    x, y = 1.02, .30; T.cyl("stt", .27, .04, (x, y, .54), WOOD3, seg=32); T.cyl("sts", .035, .5, (x, y, .27), WOOD3, seg=14); T.cyl("stf", .17, .04, (x, y, .02), WOOD3, seg=24, r2=.10)
    T.cyl("olb", .075, .10, (x + .12, y + .10, .61), T.toon("fs_ol", "#3f8fd0", gloss=.5), seg=20, r2=.05); T.cyl("olg", .035, .13, (x + .12, y + .10, .72), T.flat("fs_olg", "#ffe39a", 1.8), c="noline", seg=14); T.cyl("ols", .15, .14, (x + .12, y + .10, .83), T.flat("fs_ols", "#ffcf6e", 1.15), W, seg=28, r2=.075); halo("olh", (x + .12, y + .22, .82), .42)
    T.cyl("pl", .13, .015, (x - .10, y - .10, .568), CRM, seg=28, r2=.15)
    for i, (dx, dy, dz) in enumerate(((-.05, .02, 0), (.055, -.03, 0), (0, .0, .045))): dn = donut(f"pdn{i}", .045, .023, icing=None, ol=.004); dn.location = (x - .10 + dx, y - .10 + dy, .60 + dz); dn.rotation_euler = (.25 * (i == 2), 0, 0)
    # log basket
    lathe("lbk", [(0, 0), (.17, 0), (.21, .24), (.19, .24), (.155, .02), (0, .02)], T.toon("fs_bsk", "#d89a50"), W, 24).location = (-1.62, .95, 0)
    for i in range(4): rod(f"lbl{i}", (-1.70 + .06 * i, .92 + .03 * (i % 2), .08), (-1.74 + .09 * i, .95, .46 + .03 * (i % 2)), .042, tc("#8a5636"))
    halo("fhalo", (FX, fy - .12, .38), .80, halo_mat("#ff8a2a", .38))
parlour()
def armchair():
    """wing chair with broad flat arms; its root sits under the seat"""
    r = grp_root("chair", GX_, GY_, W, 0); P_ = []
    def cush(n, s, loc, mat, b=.05, rot=(0, 0, 0)):
        bm = T.bm_box(*s); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=4, profile=.5, affect="EDGES"); o = T.mesh_obj(n, bm, mat, W); o.location = loc; o.rotation_euler = rot; P_.append(o); return o
    cush("chb", (.74, .16, 1.10), (0, .30, .88), RED, .07, (-.08, 0, 0)); cush("chs", (.60, .44, .15), (0, .06, .265), RED2, .05); cush("chf", (.70, .42, .16), (0, .07, .14), RED, .03)
    for s in (-1, 1): cush(f"cha{s}", (.15, .56, .44), (s * .38, -.01, .26), RED, .04); cush(f"cht{s}", (.22, .58, .06), (s * .395, -.02, .495), T.toon("fs_wood_t", "#9a5230", gloss=.3), .015); cush(f"chw{s}", (.09, .28, .58), (s * .385, .20, 1.02), RED, .04, (0, 0, s * -.12))
    for i in range(3):
        for j in range(3): b = T.ell(f"chn{i}{j}", (.018, .012, .018), (-.2 + .2 * i, .215 + .006 * j - .02, .72 + .27 * j), BRS, seg=10, rings=6); P_.append(b)
    for sx in (-.29, .29):
        for sy in (-.23, .24): P_.append(T.cyl(f"chl{sx}{sy}", .03, .10, (sx, sy, .045), WOOD3, seg=12, r2=.036))
    for p in P_: p.parent = r
armchair()
FLM = []
for i, (dx, r_, h, col) in enumerate(((-.20, .10, .34, "#f0501c"), (.19, .10, .36, "#f0501c"), (0, .15, .52, "#ea3f18"), (-.10, .075, .27, "#ff9420"), (.10, .08, .29, "#ff9420"), (0, .095, .36, "#ffa626"), (0, .055, .20, "#ffe27a"))):
    o = lathe(f"flm{i}", [(0, 0), (r_ * .75, .02 * h), (r_, h * .22), (r_ * .78, h * .5), (r_ * .32, h * .8), (0, h)], T.flat(f"fs_f{col[1:]}", col, 1.0), "noline", 16, smooth=True); o.location = (FX + dx, BY - .30 - .012 * i - (.05 if i > 2 else 0), .16); o.scale.y = .5; o.visible_shadow = False; FLM.append(o)
def fire(f):
    for i, o in enumerate(FLM): o.scale = (1 + .10 * math.sin(f * .55 + i * 2), .5, 1 + .16 * math.sin(f * .42 + i * 1.7) + .07 * math.sin(f * .9 + i)); o.rotation_euler = (0, .10 * math.sin(f * .33 + i * 1.3), 0)
FIREL = T.point("firel", (FX, BY - .75, .55), "#ffa64a", 14, .2)
def cat():
    r = _em("cat"); m = soft("fs_cat", "#f2963a", shade=(.65, .5, .55), lo=0, hi=1.2)
    for n, s, l in (("b", (.20, .15, .115), (0, 0, .10)), ("h", (.092, .082, .078), (-.17, -.06, .10))): _p(T.ell("cat_" + n, s, l, m, c="noline", seg=24, rings=14), r, .008)
    for s in (-1, 1): e = T.cyl(f"cate{s}", .032, .06, (-.17 + .05 * s, -.055, .18), m, c="noline", seg=10, r2=.003); _p(e, r, .006); q = torus(f"caty{s}", .017, .0035, (-.17 + .034 * s, -.142, .108), (math.pi / 2, 0, 0), T.flat("limb_ink", INK), c="noline", seg=14, rs=5); q.scale = (1, .45, 1); q.parent = r
    pr = None
    for i in range(9): a = 1.2 - .28 * i; p = V((.02 + .23 * math.cos(a) * 1.0, -.02 - .19 * math.sin(a + .9) * .9, .035)); pr and _p(rod(f"catt{i}", pr, p, .026, m, c="noline"), r, .006); pr = p
    return r
CAT = cat(); CAT.location = (.04, -.34, .018); CAT.rotation_euler = (0, 0, .25)
# ------------------------------------------------ old Gregory: same cap, white beard, armchair
def beard(ch, col="#cdd2ea"):
    m = soft("fs_beard", col, shade=(.70, .70, .86), lo=.1, hi=1.5); bm = bmesh.new(); nt, nv = 48, 16; rows = []
    for i in range(nt + 1):
        th = D2(-104 + 208 * i / nt); a = abs(th) / D2(104); zt = RZ * (-.70 + .92 * max(0, (a - .22) / .78) ** 1.1); zb = -RZ * (2.0 - 1.40 * a ** 1.6) + .020 * abs(math.sin(i * math.pi / 6)); row = []
        for j in range(nv + 1):
            v = j / nv; z = zt + (zb - zt) * v; q = max(-.985, min(.985, z / RZ)); rr_ = (1 - abs(q) ** 2.26) ** (1 / 2.26) if z < 0 else (1 - abs(q) ** 1.7) ** (1 / 1.7); rr_ = max(rr_, .60 - .30 * v) * RX * .96
            k = rr_ * (1.0 + .02) + .062 * math.sin(math.pi * min(1, v * 1.05)) ** .6 + .008 * math.sin(i * math.pi / 3 + v * 3); k = lerp(k, rr_ * .75, max(0, (v - .82) / .18) ** 2)
            row.append(bm.verts.new((k * math.sin(th), -k * math.cos(th), z)))
        rows.append(row)
    for i in range(nt):
        for j in range(nv): bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); 
    if sum((fc.normal.dot(V((fc.calc_center_median().x, fc.calc_center_median().y, 0))) for fc in bm.faces)) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.030); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = T.mesh_obj(f"{ch.name}_beard", bm, m, "chars"); o.parent = ch.head; _hull(o, .013)
OG = Act(Char("og", shirt="#2f5fc4", hair="#c3c9e4", hair_style="none", moustache=True), 6); shell_hat(OG.ch, "oh", "#c9cee6", .52, -.62, -.18, 1.08); sailor_cap(OG.ch); beard(OG.ch)
PBX, LID = pepper_box("fpb_", .105, .19)
for o in (*PBX.children_recursive, *LID.children_recursive):
    if "_h" in o.name: o.scale = (3.1, 3.1, 1.2); PBP = V((GX_ + .40, GY_ - .13, .526))
SPK = [star(f"fsp{i}", "#fff0a0") for i in range(3)]
# ------------------------------------------------ the cardboard storm that is pulled apart
def flat_board(name, pts, y, mat, edge, th=.03):
    bm = bmesh.new(); a = [bm.verts.new((x, y, z)) for x, z in pts]; b = [bm.verts.new((x, y + th, z)) for x, z in pts]; n = len(pts); fa = bm.faces.new(a); fa.normal_update(); bm.faces.new(b[::-1])
    for i in range(n): j = (i + 1) % n; bm.faces.new((a[i], b[i], b[j], a[j]))
    bmesh.ops.triangulate(bm, faces=[q for q in bm.faces if len(q.verts) > 4]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, W, smooth=False); return o
def strip(name, top, bot, y, mat, th):
    """board between two edge lines, as clean quads"""
    bm = bmesh.new(); R_ = [[bm.verts.new((x, y + q, z)) for x, z in e] for e, q in ((top, 0), (bot, 0), (bot, th), (top, th))]; n = len(top)
    for i in range(n - 1):
        for a in range(4): A_, B_ = R_[a], R_[(a + 1) % 4]; bm.faces.new((A_[i], B_[i], B_[i + 1], A_[i + 1]))
    for i in (0, n - 1): bm.faces.new([q[i] for q in R_])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, W, smooth=False)
WCOL = (("#1f5fb8", "#8fe6e2"), ("#2492c6", "#bff4ee"), ("#35bccb", "#ffffff")); SLIDE = {-1: _em("slL"), 1: _em("slR")}
def wave_board(s, k):
    y = -.62 - .16 * k; h = .70 - .18 * k; x0, x1 = (-1.75, .06) if s < 0 else (-.02, 1.75); top = []; n = 72
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; p = x * 1.9 + .37 * k + .02; top.append((x, h - .02 + .15 * (1 - abs(math.sin(math.pi * p))) ** 1.3))
    o = strip(f"wb{s}{k}", top, [(x, .06) for x, z in top], y + .004 * s, T.toon(f"fs_w{k}", WCOL[k][0], grad=.4), .03); o.parent = SLIDE[s]
    c = strip(f"wc{s}{k}", [(x, z + .004) for x, z in top], [(x, z - .06) for x, z in top], y + .004 * s - .018, T.toon(f"fs_wc{k}", WCOL[k][1], grad=.4), .012); c.parent = SLIDE[s]
    for q in (.25, .75): x = lerp(x0, x1, q); b = T.box(f"wf{s}{k}{q}", (.24, .13, .06), (x, y + .02, .03), T.toon("fs_ply", "#e0b070")); b.parent = SLIDE[s]
for s_ in (-1, 1):
    for k_ in range(3): wave_board(s_, k_)
FLY = []
def fly_board(name, x, z, pts, mat, y=-.70):
    r = _em(name); r.location = (x, y, z); o = flat_board(name + "b", pts, 0, mat, None); o.parent = r
    for s in (-1, 1): xx = s * .18; q = rod(f"{name}s{s}", (xx, .015, .10), (xx, .015, 3.0), .007, T.toon("fs_str", "#fff2d0")); q.parent = r
    FLY.append((r, z)); return r
def cloud_pts(w):
    o = []
    for cx, cz, r_, a0, a1 in ((-.55, 0, .25, 250, 90), (-.18, .12, .30, 160, 40), (.25, .10, .27, 130, 20), (.58, -.02, .23, 90, -80)):
        o += [((cx + r_ * math.cos(D2(a))) * w, (cz + r_ * math.sin(D2(a))) * w) for a in np.linspace(a0, a1, 14)]
    return o
fly_board("fc0", -.55, 1.96, cloud_pts(.62), T.toon("fs_cl0", "#7a84d8", grad=.4)); fly_board("fc1", .62, 2.05, cloud_pts(.60), T.toon("fs_cl1", "#5a66c4", grad=.4), -.80)
fly_board("fb", .10, 1.93, [(-.03, .16), (.12, .16), (.05, .02), (.13, .02), (-.07, -.26), (-.01, -.06), (-.09, -.06)], T.toon("fs_bolt", "#ffd83a", grad=.3), -.86)
ALL_ = everything(); FIRE = ALL_ - STORM - BASE_ - {cam, sun}

# ================================================================ poses
def hide(s, on):
    for o in s: o.hide_render = on
def roll(f):
    """ship's roll in degrees: a slow swell, one big lurch in the skid, calmer once he holds the wheel"""
    a = 9.0 * math.sin((f - 827) * .125); a = lerp(a, key(f, ((870, 0), (886, 13), (903, -10), (912, -2))), soft_ss((f - 864) / 10) * (1 - soft_ss((f - 904) / 12)))
    b = lerp(5.0, 2.5, ss((f - GRAB) / 14)); return a if f < 916 else b * math.sin((f - 916) * .085 + .2)
def phi(f):
    if f < CUT2: return key(f, ((831, -8), (844, 9), (860, -10), (873, 3), (887, -62), (893, -58), (905, 5)))
    if f < CUT3: return key(f, ((908, 0), (918, 3), (JAM, 0), (JAM + 2, -7), (JAM + 6, 3), (JAM + 10, 0), (952, -9), (970, 6), (982, 0)))
    if f < 991: return 0.0
    if f <= SPIN: u = (f - 991) / (SPIN - 991); return -360 * (soft_ss(u * .5 + .0) * 2 * (1 - u) + u * soft_ss(u))
    if f <= GRAB + 4: return -360.0
    return -360 + 10 * soft_ss((f - GRAB - 4) / 5) + 6 * math.sin((f - GRAB - 4) * .42) * soft_ss((f - GRAB - 4) / 5)
def show_wheel(f): a = phi(f); WH.rotation_euler = (0, -D2(a), 0); return a
def side_foot(x, dx, z=0): return (x + dx, 0, z)
def donut_on(a, r=DR):
    d = wdir(a); DON.location = V((0, 0, WZ)) + d * r; DON.rotation_quaternion = dq(d)
def shot_steer(f):
    a = show_wheel(f); h = handle(150 + a); X = h.x + .335 - .012 * math.sin(f * .1); sk = soft_ss((f - 873) / 5) * (1 - soft_ss((f - 903) / 4)); v = phi(f + 1) - phi(f - 1); y = .22
    HG.at(X, y, 8 + 10 * sk); hold_ = V((X + .385, y - .15, .95 + .02 * math.sin(f * .15) + .05 * sk))
    ph = f * 1.15; fl = [(.085 + .05 * sk + .07 * sk * math.sin(ph), -.10 * sk * math.cos(ph) - .02 * sk, .055 * sk * max(0, math.sin(ph))), (-.085 - .05 * sk + .07 * sk * math.sin(ph + math.pi), .10 * sk * math.cos(ph), .055 * sk * max(0, math.sin(ph + math.pi)))]
    fl = [(p[0] - .010 * v * sk * .5, p[1], p[2]) for p in fl]
    ex = "smug" if f < 864 else "worried" if f < 876 else "shock" if f < 900 else "nervous"
    HG.pose(f, ex, armL=hold_, armR=h, legs=fl, bob=-.05 * sk + .006 * math.sin(f * .3), lean=.05 + .06 * sk, look=1 if 838 < f < 860 else 0, head_yaw=.22 * soft_ss((f - 838) / 8) * (1 - soft_ss((f - 860) / 8)), head_tilt=.010 * roll(f) + .16 * sk * math.sin(f * .5), head_nod=.03)
    grip(HG, f, "R", h); grip(HG, f, "L", hold_); p = HG.ch.hand_world("L"); n = V((.12, -1, .22 + .10 * sk * math.sin(f * .6))); u = (V((.10 + .05 * math.sin(f * .2), 0, 1)) - n * 0).normalized(); n = (n - u * n.dot(u)).normalized()
    DON.location = p + u * (.118 + .012) + n * .030; DON.rotation_quaternion = dq(n)
    pose_puffs(SKID, V((X + .1, .16, .06)), .20, ((f - 876) % 11) / 11 if 876 <= f < 902 else 0, .03)
def shot_jam(f):
    a = show_wheel(f); A = 15 + a; n = wdir(A); tan = V((-n.z, 0, n.x)); hR = handle(150 + a); base = V((0, 0, WZ))
    u1 = ss((f - 908) / 9); u2 = max(0.0, min(1.0, (f - 919) / (JAM - 919))) ** 1.6; X = key(f, ((908, .0), (917, .065), (919, .07), (JAM, .04), (JAM + 8, .01), (950, .0))); y = .22
    look_ = (X + .345, y - .11, 1.00)                                          # looks at the donut, then lines it up with the spoke
    c0 = V(look_) + V((0, -.03, .13)); q0 = dq(V((.12, -1, .22))); r = lerp(.555, DR, u2); c1 = base + n * r; q1 = dq(n)
    c = c0.lerp(c1, u1); DON.location = c; DON.rotation_quaternion = q0.slerp(q1, u1)
    g1 = c1 + tan * .172; hold_ = V(look_).lerp(g1, u1)
    if f > 934:                                                             # lets go, a proud pat on top, then points at it
        wv = soft_ss((f - 934) / 7); pat = .05 * abs(math.sin((f - 941) * .42)) if 941 <= f < 964 else .0; top = c1 + tan * (.180 + pat) + V((0, -.02, 0)); end = V((X + .33, y - .15, 1.06)); hold_ = g1.lerp(top, wv).lerp(end, ss((f - 965) / 9))
    ex = "smug" if f < 911 else "angry" if f < JAM else "shock" if f < JAM + 5 else "grin" if f < 966 else "laugh"
    dn_ = .10 * u2 * (1 - soft_ss((f - JAM - 6) / 10))
    HG.at(X, y, 22); HG.pose(f, ex, armL=hold_, armR=hR, bob=.02 * ss((f - 912) / 6) * (1 - u2) - .045 * u2 * (1 - soft_ss((f - JAM - 6) / 10)), lean=.06 + dn_, look=1 if f < 966 else 0, head_yaw=lerp(.30, .02, ss((f - 966) / 8)), head_nod=.10 * (1 - ss((f - 966) / 8)), head_tilt=.12 * u2 * (1 - ss((f - 950) / 14)), legs=((.11 - X * .6, -.02, 0), (-.11 - X * .6, .03, 0)))
    grip(HG, f, "R", hR); grip(HG, f, "L", hold_)
    n_ = f - JAM
    for i, o in enumerate(CRB):
        r_ = random.Random(i + 3); v = V((r_.uniform(-.004, .020), r_.uniform(-.022, -.004), r_.uniform(.008, .028))); p = base + wdir(15) * .42 + v * n_ * 1.6 - V((0, 0, .0022)) * n_ * n_; o.location = p if p.z > .012 else V((p.x, p.y, .012)); o.scale = (1,) * 3 if 0 < n_ < 45 else (0,) * 3
    for i, o in enumerate(STARS):
        q = i / 7 * math.tau + .3; u = n_ / 10; o.location = base + wdir(15) * DR + V((math.cos(q), -.25, math.sin(q))) * (.17 + .17 * eo(u, 3)); k = .055 * (1 - u) ** .7 * min(1, n_ / 2 + .5) if 0 <= n_ < 10 else 0; o.scale = (k, k, k); o.rotation_euler = (0, n_ * .15 + i, D2(12))
def shot_both(f):
    a = show_wheel(f); hR, hL = handle(150 + a), handle(60 + a); donut_on(15 + a)
    back = ss((f - 988) / 7) * (1 - ss((f - 1009) / 7)); y = .22 + .22 * back; X = .0; up = ss((f - 985) / 6); dw = ss((f - (GRAB - 6)) / 6); sw = math.sin((f - GRAB - 4) * .42) if f > GRAB + 4 else 0; st_ = ss((f - GRAB - 3) / 6); X = -.03 + .045 * st_ - .035 * sw * st_; y -= .045 * st_
    wig = .03 * math.sin(f * .9) * (f > 997); aL, aR = V((X + .37, y - .10, 1.10 + wig)), V((X - .37, y - .10, 1.10 - wig)); s0 = V((.33, .07, 1.06)); fin = f >= GRAB
    HL = s0.lerp(aL, up); HR = handle(150).lerp(aR, up)
    if f >= GRAB - 6: HL, HR = aL.lerp(handle(60 + a if fin else 60 + phi(GRAB)), dw), aR.lerp(handle(150 + a if fin else 150 + phi(GRAB)), dw)
    ex = "laugh" if f < 996 else "shock" if f < 1011 else "angry" if f < 1021 else "laugh"
    hop = lambda t0: .045 * math.sin(math.pi * max(0, min(1, (f - t0) / 7))); z = hop(988) + hop(1009)
    HG.at(X, y, 14 * st_, z); HG.pose(f, ex, armL=HL, armR=HR, bob=-.05 * soft_ss((f - GRAB + 3) / 5) * (1 - st_), lean=-.05 * back + .10 * dw * (1 - .6 * st_), look=0, head_tilt=-.10 * sw, head_nod=.02 - .05 * st_, legs=((.10 + .06 * dw - (X + .03), -.03 * dw, 0), (-.10 - .06 * dw - (X + .03), .03 * dw, 0)))
    if fin: grip(HG, f, "L", HL); grip(HG, f, "R", HR)
def storm(f):
    r = roll(f); SEA.rotation_euler = (D2(1.2 * math.sin((f - F0) * .05)), D2(r * .8), 0); SEA.location.z = .22 * math.sin((f - F0) * .06 + 1)
    sea(f); sails(f); rain(f); splashes(f); spray(f)
    for o in STARS + CRB: o.scale = (0,) * 3
    for o in SKID: o.scale = (0,) * 3
    if f < CUT2: shot_steer(f)
    elif f < CUT3: shot_jam(f)
    else: shot_both(f)
    MOON.location = (-1.6, 44, 9.4) if f < CUT2 else (6, 44, 8.6)
    n = f - FLASH; BOLT.scale = (1,) * 3 if 0 <= n < 8 else (0,) * 3; fl = 0 if n < 0 else soft_ss((n + 1) / 3) * (1 - soft_ss((n - 3) / 16)); sc.view_settings.exposure = .38 * fl
    bx = key(f, ((831, .55), (850, .72), (872, .60), (889, 1.45), (905, .62), (930, .85), (955, .66), (985, .90), (1015, .66), (1040, .78))); BKT.location = (bx, -.62 - .15 * bx, 0); BKT.rotation_euler = (0, 0, bx * 3)
    MATE.at(MX - .315, MY - .10, 62); w = .02 * math.sin(f * .45); MATE.pose(f, "shock" if 872 < f < 912 or JAM <= f < 940 or 996 < f < 1012 else "worried", armL=V((MX - .02, MY - .13, .98 + w)), armR=V((MX - .03, MY - .135, .78 - w)), head_yaw=-.55, head_tilt=.008 * r, lean=.10, look=0)
    for o in (*[bpy.data.objects[n_] for n_ in HALOS],): k = 1 + .05 * math.sin(f * .7 + o.location.x); o.scale = (k,) * 3
HALOS = ["ln0h", "ln1h"]
def gregory(f):
    fire(f); e = lambda t: eo(t, 2.2)
    u = max(0, min(1, (f - OPEN) / 12)) ** 1.7; k = f - OPEN
    for s in (-1, 1): SLIDE[s].location = (s * 2.6 * u + .02 * math.sin(f * .9) * (k > 0), 0, 0)
    for i, (r, z) in enumerate(FLY): r.location.z = z + 2.2 * max(0, min(1, (f - OPEN - i) / 12)) ** 1.7; r.rotation_euler = (0, .05 * math.sin(f * .35 + i * 2), 0)
    z = -.205; hr = V((GX_ - .385, GY_ - .15, .555)); rest = V((GX_ + .375, GY_ + .10, .555)); bt = PBP
    sh = soft_ss((f - 1052) / 5) * (1 - soft_ss((f - 1084) / 5)); hy = .42 * math.sin((f - 1052) * .40) * sh; hy = lerp(hy, .34, ss((f - 1084) / 5) * (1 - ss((f - 1096) / 7)))
    lidc = bt + V((0, 0, .19)); g0 = lidc + V((-.063, -.112, .045)); hi_ = V((GX_ + .40, GY_ - .235, .84)); hi_ += V((0, 0, .008 * math.sin(f * .3)))
    if f < LIFT: hl = rest.lerp(g0, ss((f - 1081) / (LIFT - 1081))) + V((0, -.03, .10)) * math.sin(math.pi * max(0, min(1, (f - 1081) / (LIFT - 1081))))
    else: hl = g0.lerp(hi_, ss((f - LIFT) / 10)) + V((0, -.05, 0)) * math.sin(math.pi * min(1, (f - LIFT) / 10))
    ex = "bored" if f < 1052 else "skeptical" if f < 1064 else "bored" if f < 1084 else "smile" if f < 1098 else "grin"
    OG.at(GX_, GY_ - .08, -4, z); OG.pose(f, ex, armL=hl, armR=hr, legs=((.12, -.36, -z), (-.11, -.33, -z)), head_yaw=hy, head_nod=.05 + .10 * sh * abs(math.cos((f - 1052) * .40)) * .4 + .07 * math.sin((f - 1100) * .35) * (f > 1100), head_tilt=.10 * ss((f - 1098) / 8), lean=0, look=(1 if 1082 < f < 1097 else round(max(-1, min(1, hy * 3)))))
    grip(OG, f, "L", hl); grip(OG, f, "R", hr); PBX.location = bt
    LID.rotation_mode = "QUATERNION"
    LID.scale = (1,) * 3
    if f < LIFT: LID.location = lidc; LID.rotation_quaternion = Q()
    else:
        t = ss((f - LIFT - 1) / 9); nrm = V((0, 0, 1)).lerp(V((-.10 + .05 * math.sin(f * .22), -1, .42)), t).normalized(); LID.rotation_quaternion = dq(nrm); off = V((.063, .112, -.045)).lerp(V((.055, -.005, .150)), t); LID.scale = (1 + .35 * t,) * 3; LID.location = OG.ch.hand_world("L") + off
    for i, o in enumerate(SPK):
        n = f - 1099 - 3 * i; k_ = .055 * math.sin(math.pi * n / 11) if 0 < n < 11 else 0; o.scale = (k_,) * 3; o.location = LID.location + V(((-.12, .14, .10)[i], -.09, (.13, .10, -.11)[i])); o.rotation_euler = (0, n * .06, 0)
    CAT.scale = (1, 1, 1 + .025 * math.sin(f * .12)); FIREL.data.energy = 13 + 2.0 * math.sin(f * .5) + 1.2 * math.sin(f * .83)
# ================================================================ camera
HP = lambda: head(HG); GP = lambda: head(OG)
CAMS = [(F0, 0, CUT2, (1.25, -3.35, 1.78), (.08, .3, .98), 48, (1.00, -2.98, 1.66), (.27, .3, .97), 48, 0, 4.0, HP, .1),
        (CUT2, 0, CUT3, (1.62, -2.35, 1.80), (.12, .1, .85), 47, (1.42, -2.18, 1.72), (.12, .1, .86), 47, 0, 4.0, HP, .3),
        (CUT3, 0, CUT4, (-.35, -2.85, 1.42), (.02, .2, .92), 50, (.30, -2.55, 1.36), (.02, .2, .92), 50, 0, 4.0, HP, .2),
        (CUT4, 0, F1, (.02, -3.45, 1.45), (.06, .3, .94), 50, (.34, -2.45, 1.28), (.33, .3, .87), 50, 0, 4.0, GP, .35)]
KICKS += [(848, .5), (892, .5), (JAM, .9), (GRAB, .35)]
STATE = [None]
def anim(f):
    s = f < CUT4
    if STATE[0] != s: hide(STORM, not s); hide(FIRE, s); STATE[0] = s
    if s: storm(f)
    else: sc.view_settings.exposure = 0; gregory(f)
    cams(f, [(*q[:9], (roll(f) * .45 if s else 0), *q[10:]) for q in CAMS])
if __name__ == "__main__":
    if os.environ.get("COUNT"): print("polys", sum(len(o.data.polygons) for o in STORM if o.type == "MESH"), sum(len(o.data.polygons) for o in FIRE if o.type == "MESH"))
    run(anim, soft={SAIL, SAIL2, PEN, SEAO, RAIN})
