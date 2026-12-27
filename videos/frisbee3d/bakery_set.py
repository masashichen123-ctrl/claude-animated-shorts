# The old brick bakery, used by scene_bakery.py (warm morning) and scene_dusk.py (its last evening). DUSK is set by the scene file before import.
from fkit import *; from fkit import _em, _hull, _cyl, _add
DUSK = os.environ["BLIGHT"] == "dusk"
YB, X0, X1, HC = 2.70, -4.4, 5.0, 3.5; WX0, WX1, WZ0, WZ1 = 2.00, 3.36, 1.02, 2.42                       # back wall, window opening
_n = "k" if DUSK else "b"; SHB = (.62, .46, .76)
BR = ttex("by_br", P.brick("fb_brick", "#d8744a", "#a4523c", 14, 5, seed=7), SHB); TL = ttex("by_tl", P.tiles("fb_floor", "#f0d2a0", "#b98a66", n=6, size=1024, seed=4), SHB); CRM = tn("by_crm", "#fff0d0"); GRN = mt("by_grn", "#2f8f86"); GRN2 = mt("by_grn2", "#46b0a2"); OAKP = mt("by_oak", "#c9763a"); OAKD = mt("by_oakd", "#9a5230"); OAKL = mt("by_oakl", "#f0a85a"); IRN = mt("by_irn", "#4a4a6e", gloss=.4)
wbx("floor", X1 - X0 + 2, 9, .1, ((X0 + X1) / 2, -1.6, -.05), TL, 1.9)
wall = TK.lattice("bwall", [(X0, WX0), (WX1, X1)], [(-.05, WZ0), (WZ1, HC + .1)], YB, YB + .22, BR, 0); T.uv_box(wall, 1.7)
for i, (a, b) in enumerate(((X0, WX0 - .30), (WX1 + .30, X1))): ib(f"dado{i}", b - a, .07, .86, ((a + b) / 2, YB - .012, .42), GRN, .01, .008); ib(f"dadt{i}", b - a, .13, .075, ((a + b) / 2, YB - .03, .89), CRM, .012, .008)
ib("daduw", WX1 - WX0 + .62, .07, .80, ((WX0 + WX1) / 2, YB - .012, .40), GRN, .01, .008)
for i, z in enumerate((3.02,)): ib(f"beam{i}", X1 - X0, .24, .22, ((X0 + X1) / 2, YB - .10, z), OAKD, .02, .010)
for i, x in enumerate((-3.2, -1.0, 1.2, 3.9)): ib(f"rf{i}", .20, 4.2, .20, (x, .7, 3.24), OAKD, .02, .010)
ceil = wbx("ceil", X1 - X0 + 2, 9, .1, ((X0 + X1) / 2, -1.6, 3.45), tn("by_ceil", "#f6d6a4"))
# window: outer frame and sill, two leaves that stand open into the room, curtains
TK.lattice("wfr", [(WX0 - .10, WX0 + .03), (WX1 - .03, WX1 + .10)], [(WZ0 - .06, WZ0 + .03), (WZ1 - .03, WZ1 + .10)], YB - .07, YB + .27, CRM, .014); ib("sill", WX1 - WX0 + .42, .58 if DUSK else .40, .065, ((WX0 + WX1) / 2, YB - (.15 if DUSK else .06), WZ0 - .045), CRM, .014, .009)
LEAFW = []
for s, x in ((-1, WX0 + .01), (1, WX1 - .01)):
    e = _em(f"wl{s}"); e.location = (x, YB - .09, 0); w = (WX1 - WX0) / 2 - .02; q = TK.lattice(f"wlf{s}", [(-s * w if s > 0 else 0, -s * w + .06 if s > 0 else .06), (-.06 if s > 0 else w - .06, 0 if s > 0 else w)], [(WZ0 + .04, WZ0 + .11), ((WZ0 + WZ1) / 2 - .02, (WZ0 + WZ1) / 2 + .025), (WZ1 - .11, WZ1 - .04)], -.022, .022, CRM, .013); q.parent = e
    g = box(f"wlg{s}", w - .08, .008, WZ1 - WZ0 - .16, (-s * w / 2, 0, (WZ0 + WZ1) / 2), T.flat("fb_pane", "#e6f8ff" if not DUSK else "#ffc9a0", 1., .22)); g.parent = e; g.visible_shadow = False; e.rotation_euler = (0, 0, s * 1.92); LEAFW.append(e)
CURT = mt("by_cur", "#ffd23f" if not DUSK else "#f0b040", shade=(.72, .52, .62)); tubeobj("rod", [V((WX0 - .62, YB - .16, WZ1 + .24)), V((WX1 + .62, YB - .16, WZ1 + .24))], .018, IRN, .007)
class Curtain:
    """short curtain that the wind can lift; k = wind 0..1"""
    def __init__(s, name, x0, x1, z0, z1, ph=0.):
        s.a = (x0, x1, z0, z1, ph); s.nx, s.nz = 30, 12; n = (s.nx + 1) * (s.nz + 1); F_ = [(j * (s.nx + 1) + i, j * (s.nx + 1) + i + 1, (j + 1) * (s.nx + 1) + i + 1, (j + 1) * (s.nx + 1) + i) for j in range(s.nz) for i in range(s.nx)]; s.f = Dyn(name + "f", 2 * n, F_ + [tuple(v + n for v in q[::-1]) for q in F_], CURT); rim = [i for i in range(s.nx + 1)] + [j * (s.nx + 1) + s.nx for j in range(1, s.nz + 1)] + [s.nz * (s.nx + 1) + i for i in range(s.nx - 1, -1, -1)] + [j * (s.nx + 1) for j in range(s.nz - 1, 0, -1)]; s.rim = rim; s.t = Tube(name + "r", len(rim) + 1, .0075, INKM, .0001, 6); s.t.b.o.hide_render = True
    def set(s, f, k=0.):
        x0, x1, z0, z1, ph = s.a; co = []
        for j in range(s.nz + 1):
            v = j / s.nz
            for i in range(s.nx + 1): u = i / s.nx; b = k * v ** 1.6; co.append((lerp(x0, x1, u) + .05 * b * math.sin(f * .30 + v * 3), YB - .16 + .026 * math.sin(u * math.tau * 4) * (1 - .4 * v) - b * (.40 + .12 * math.sin(f * .55 - v * 4 + u * 3 + ph)), z1 + (z0 - z1) * (v - .16 * b * v)))
        c = np.array(co); s.f.set(np.concatenate([c - (0, .004, 0), c + (0, .004, 0)])); r = c[s.rim + s.rim[:1]]; s.t.set(r); s.t.b.o.hide_render = True
CUR = [Curtain("cua", WX0 - .55, WX0 - .06, 1.18, WZ1 + .23), Curtain("cub", WX1 + .06, WX1 + .55, 1.18, WZ1 + .23, 1.4)]
# outside of the window
if not DUSK: skypic("by_sky", ("#2f86ea", "#86ccfb", "#e6f8ff"), ((.42, .52, .8), (.56, .40, .9), (.66, .60, .6), (.34, .36, .6)), w=44, h=26, y=22, z=6, x=3)
else: skypic("by_skyd", ("#3a2a7a", "#8a4a9e", "#f0708a", "#ffb070", "#ffe0a0"), None, w=44, h=26, y=22, z=6, x=3, extra=lambda d, S: (d.ellipse((S[0] * .53, S[1] * .56, S[0] * .53 + 190, S[1] * .56 + 190), fill="#fff0b8"), puffs(d, S, ((.42, .52, .6), (.62, .44, .7), (.50, .34, .5)), "#ffb0a0", "#d87a9a")))
for i, (x, y, rx, h) in enumerate(((-1, 17, 7, 2.2), (6.5, 18, 8, 2.8), (13, 17, 6, 2.0))): hillsolid(f"oh{i}", x, y, rx, 3, h, LEAFG[(1, 3, 0)[i]] if not DUSK else tn(f"dh{i}", ("#5a3f86", "#6a4590", "#4f3a7c")[i]), -.3)
if DUSK:
    for i in range(len(LEAFG)): LEAFG[i] = T.toon(f"fb_dg{i}", "#ffffff", tex=leafpaint(f"dk{i}", ("#4a5a8a", "#54508c", "#5f5a94", "#474e86", "#6a5a98")[i]), shadow=(.60, .52, .84))
wbx("lawn", 34, 16, .1, (4, 11, -.42), ttex("by_gr", tex("fb_grass", (768, 768), grass)) if not DUSK else tn("dlw", "#5a5590"), 1.7); tree("ot1", 1.75, 7.6, 1.25, 3); tree("ot2", 5.0, 9.6, 1.4, 1); bush("ob1", 3.9, 6.2, 1.2, 2); bush("ob2", 2.4, 5.9, 1.0, 4)
# ---------------- the oven on the left: brick dome with an iron mouth
OX = -3.05; ov = lathe("oven", [(1.10, -.05), (1.10, 1.55), (1.02, 1.85), (.82, 2.12), (.50, 2.30), (0, 2.36)], BR, "noline", 48, smooth=True); ov.location = (OX, YB - .35, 0); me = ov.data; uv = me.uv_layers.new().data
for p in me.polygons:
    for li in p.loop_indices: v = me.vertices[me.loops[li].vertex_index].co; a = math.atan2(v.y, v.x); a = a + math.tau if a < -1.57 and p.center.y > 0 else a; uv[li].uv = (a / math.tau * 4, v.z * .59)
H(ov, .013); lth("chim", [(.36, 0), (.36, 1.4), (0, 1.4)], BR, (OX, YB - .35, 2.2), .012, seg=28)
ARCH = lambda r, n=20: [(r * math.cos(math.pi * i / n), r * .92 * math.sin(math.pi * i / n)) for i in range(n + 1)]
def archplate(name, r, z0, y, d, m, ol): bm = bmesh.new(); pts = [(r, -z0)] + ARCH(r) + [(-r, -z0)]; a = [bm.verts.new((x, -d, z)) for x, z in pts]; b = [bm.verts.new((x, 0, z)) for x, z in pts]; n = len(pts); bm.faces.new(a); bm.faces.new(b); [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, m, "noline", smooth=False); o.location = (OX, y, 1.12); return H(o, ol) if ol else o
OY = YB - .35 - 1.10; archplate("om1", .60, .16, OY + .14, .22, CRM, .011); archplate("om2", .49, .08, OY + .14, .245, flatm("ovin", "#5a1c28"), 0)
FIRE = []
if not DUSK:
    for i, (x, s, c) in enumerate(((-.24, .8, "#ff7a2a"), (.22, .9, "#ff7a2a"), (0, 1.15, "#ff9a30"), (-.12, .62, "#ffd84a"), (.14, .66, "#ffd84a"))): o = lathe(f"fi{i}", [(0, 0), (.13, .02), (.15, .10), (.09, .24), (.03, .36), (0, .42)], flatm("fi" + c[1:], c, 1.15), "noline", 18, smooth=True); o.scale = (s, .10, s); o.location = (OX + x, OY - .115 - .012 * i, 1.03); o.visible_shadow = False; FIRE.append((o, s))
    glow("ofg", (OX, OY - .20, 1.25), 1.15, "#ff9a3a", .5)
ib("shelfo", 1.45, .34, .075, (OX, OY - .02, .98), IRN, .015, .010); ib("ofd", .74, .06, .46, (OX, OY + .02, .50), IRN, .03, .010); tubeobj("ofh", [V((OX - .20, OY - .06, .62)), V((OX + .20, OY - .06, .62))], .018, STLD, .007)
# ---------------- pies: baked meshes, so a whole wall of them costs little
def bake2(kind):
    d = Disc("bk" + kind, "tin", pie=kind); d.put((0, 0, 0)); me = bake(d, "bk_" + kind)
    for o in [*d.root.children_recursive, d.root]: bpy.data.objects.remove(o)
    return me
MESH = {}
def pies(name, kind, x, y, z, a=0., k=1.):
    if kind not in MESH: MESH[kind] = bake2(kind) if kind != "tin" else _tin()
    o = bpy.data.objects.new(name, MESH[kind]); T.link(o, "noline"); o.location = (x, y, z + .057 * k); o.rotation_euler = (0, 0, a); o.scale = (k,) * 3; return o
def _tin():
    d = Disc("bktin", "tin"); d.put((0, 0, 0)); me = bake(d, "bk_tin")
    for o in [*d.root.children_recursive, d.root]: bpy.data.objects.remove(o)
    return me
# shelf wall between oven and window
SX0, SX1 = -1.62, 1.02; SHZ = (.98, 1.52, 2.06)
for s, x in ((0, SX0), (1, SX1)): ib(f"shs{s}", .08, .46, 2.72, (x, YB - .26, 1.36), OAKP, .014, .009)
for i, z in enumerate((*SHZ, 2.62)): ib(f"shb{i}", SX1 - SX0 + .02, .44, .055, ((SX0 + SX1) / 2, YB - .255, z), OAKL, .010, .008)
ib("shbk", SX1 - SX0, .03, 2.0, ((SX0 + SX1) / 2, YB - .045, 1.80), mt("by_shbk", "#8a4a3a"), 0, 0); ib("shcb", SX1 - SX0 - .06, .42, .92, ((SX0 + SX1) / 2, YB - .25, .46), GRN, .012, .009)
for i in range(3): x = lerp(SX0 + .46, SX1 - .46, i / 2); ib(f"shd{i}", .76, .03, .66, (x, YB - .47, .47), GRN2, .012, .008); q = T.ell(f"shk{i}", (.026,) * 3, (x + .27, YB - .505, .56), GOLD, c="noline", seg=16, rings=10); H(q, .006)
KIND = ("cherry", "apple", "cream", "apple", "cherry")
if not DUSK:
    for j, z in enumerate(SHZ):
        for i in range(5): o = pies(f"sp{j}{i}", KIND[(i + 2 * j) % 5], SX0 + .30 + .51 * i, YB - .30, z + .10, i * .7, .92); o.rotation_euler = (.42, 0, 0)
        for i in range(5): ib(f"sw{j}{i}", .30, .05, .10, (SX0 + .30 + .51 * i, YB - .14, z + .075), OAKD, 0, 0)
else:
    for i, (x, z, a) in enumerate(((SX0 + .5, SHZ[1], .2),)): pass
# lamps
LMPS = [lampshade(f"la{i}", x, .95, 2.42, .23, c, 1.0) for i, (x, c) in enumerate(((-1.55, "#e2553d"), (1.05, "#e2553d")))]
# long table in front
TBX0, TBX1, TBY, TBZ = -2.05, 1.08, .22, .74
ib("tbt", TBX1 - TBX0, .78, .07, ((TBX0 + TBX1) / 2, TBY, TBZ - .035), OAKL, .018, .010); ib("tba", TBX1 - TBX0 - .22, .62, .16, ((TBX0 + TBX1) / 2, TBY, TBZ - .145), OAKP, .010, .009)
for x in (TBX0 + .18, TBX1 - .18):
    for y in (-.24, .24): lth(f"tl{x:.1f}{y}", [(0, -.03), (.035, -.03), (.045, .06), (.035, .12), (.052, .30), (.040, .42), (.052, .50), (.052, .62), (0, .62)], OAKP, (x, TBY + y, 0), .009, seg=20)
# sacks and a barrel near the right end, worker's washing stand under the window
def flour(name, x, y, k=1., col="#f2dcb4"): o = lathe(name, [(0, -.03), (.22, -.03), (.265, .08), (.265, .34), (.20, .50), (.115, .575), (.10, .60), (.16, .68), (.13, .69), (0, .62)], mt("by_sack", col, shade=(.70, .58, .70)), "noline", 30, smooth=True); o.location = (x, y, 0); o.scale = (k, k * .85, k); H(o, .010); q = torus(name + "t", .112 * k, .018, (x, y, .588 * k), (0, 0, 0), mt("by_tie", "#e2553d"), c="noline", seg=26); H(q, .006); return o
flour("fs1", 4.25, 2.15, 1.05); flour("fs2", 4.62, 1.78, .95, "#e8c898"); flour("fs3", -1.95 - .15, 2.02, .9)
STX, STY, STZ = (2.45 if DUSK else 1.55), 1.78, .66
ib("stt", .62, .52, .06, (STX, STY, STZ - .03), OAKL, .014, .009); [ib(f"stl{x}{y}", .06, .06, STZ, (STX + x * .24, STY + y * .19, STZ / 2 - .04), OAKP, .008, .008) for x in (-1, 1) for y in (-1, 1)]; ib("stb", .50, .40, .04, (STX, STY, .20), OAKP, .008, .008)
# broom and peel leaning on the wall, a clock, a picture sign of a pie (no words)
tubeobj("peel", [V((-1.80, YB - .42, .0)), V((-1.76, YB - .10, 2.05))], .022, OAKL, .008); o = prism2("peelb", rprof(.34, .44, .10), -.012, .012, OAKL, None, .008); o.location = (-1.754, YB - .07, 2.22); o.rotation_euler = (math.pi / 2 - .12, 0, 0)
sg = _em("sgn"); sg.location = (4.18, YB - .05, 1.78); o = prism2("sgb", [(.44 * math.cos(math.tau * i / 40), .44 * math.sin(math.tau * i / 40)) for i in range(40)], -.03, .03, mt("by_sgn", "#ffc93a"), sg, .010); o.rotation_euler = (math.pi / 2, 0, 0); SGP = pies("sgp", "cherry", 4.18, YB - .13, 1.78, 0, 1.45); SGP.rotation_euler = (math.pi / 2, 0, 0); SGP.location = (4.18, YB - .10, 1.78)
clk = lth("clk", [(0, .05), (.17, .05), (.20, .03), (.20, -.02), (0, -.02)], mt("by_clk", "#e2553d", gloss=.4), (1.52, YB - .02, 2.36), .009, seg=36, rot=X90); q = _cyl("clkf", .165, .012, (1.52, YB - .078, 2.36), flatm("clkf", "#fff8e4"), X90)
for i, (a, L) in enumerate(((.5, .085), (2.4, .12)) if not DUSK else ((3.14, .085), (0, .12))): tubeobj(f"clh{i}", [V((1.52, YB - .092, 2.36)), V((1.52 + L * math.sin(a), YB - .092, 2.36 + L * math.cos(a)))], .008, INKM, 0)
