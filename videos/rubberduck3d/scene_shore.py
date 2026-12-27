# 788-846: "[he asked] people everywhere: if you find a duck". One glide past three beaches: a girl under palms, a fisherman by the lighthouse, a granny between beach huts, each with a toy and a chunky phone. Rocks close to the camera hide the way between them.
import os, sys; os.environ["BLIGHT"] = "sea"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx
D = 7.5; SKY = [("#1a7ae6", "#4fb8f8", "#d8f8f4", "#2fb0d0"), ("#5a78c8", "#a4bcee", "#ffe2d8", "#6a86a8"), ("#e86a8a", "#ffa078", "#ffe6a8", "#d08a80")]
WV = [(.16, 6.0, 262, .05, .6, 1.5), (.08, 3.3, 225, .04, 2.0, 1.4)]
WM, _ = watermat("w", ("#0f78b8", "#22b2dc", "#8af0e6"), ("#0f78b8", "#22b2dc", "#8af0e6"), z=(-.45, .42), hz=(24., 70.), haze=("#c4ecf2", "#c4ecf2"), fade=(16., 40.))
gz = lambda y: -.20 * max(0., y - 1.6)
def tide(x, f): return -.13 + .06 * np.sin(f * .09 + .5 * np.sin(x * .7))
def flat(x, y, z, f): w = np.clip((y - 2.6) / 6, 0, 1); return z * w * w * (3 - 2 * w) + tide(x, f)
S = Sea("sea", WV, WM, c=(D, 6.), R=120., n=190, s_=4.6, inkr=(12., 34.), flat=flat)
def grit(base, dots, seed):
    def go(d, S_):
        w, h = S_; r = random.Random(seed); d.rectangle((0, 0, w, h), fill=base)
        for i in range(260): x, y, a = r.randint(0, w), r.randint(0, h), r.randint(5, 13); d.ellipse((x - a, y - a * .7, x + a, y + a * .7), fill=r.choice(dots))
        for i in range(26): x, y, l = r.randint(0, w - 200), r.randint(30, h - 30), r.randint(90, 190); d.arc((x, y - 16, x + l, y + 16), 200, 340, fill=dots[0], width=7)
    return go
GM = [T.toon(f"so_g{i}", "#ffffff", tex=tex(f"so_g{i}", (1024, 1024), grit(*q, i)), shadow=(.64, .56, .84), ao=False) for i, q in enumerate((("#ffdf94", ("#f2c46c", "#fff0c0", "#e8b45e")), ("#a8a4b4", ("#8c88a0", "#c4c0cc", "#7c7892")), ("#ffd0a0", ("#f0b080", "#ffe4c0", "#e8a070"))))]
ys = [-9, -3, 0, 1.6, 2.4, 3.4, 5, 8]
for k in range(3):
    x0, x1 = (k - .5) * D - (9 if k == 0 else 0), (k + .5) * D + (9 if k == 2 else 0); bm = bmesh.new(); G = [[bm.verts.new((x, y, gz(y))) for x in np.linspace(x0, x1, 9)] for y in ys]; [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for p, q in zip(G, G[1:]) for i in range(8)]; o = T.mesh_obj(f"gr{k}", bm, GM[k], "noline"); T.uv_box(o, 2.2)
EDG = Dyn("foamedge", 161 * 8, [(i * 8 + j, (i + 1) * 8 + j, (i + 1) * 8 + (j + 1) % 8, i * 8 + (j + 1) % 8) for i in range(160) for j in range(8)], FOAMM); EDG.o.visible_shadow = False
def edge(f):
    co = []
    for i in range(161):
        x = -7 + 29 * i / 160; y = 1.6 - float(tide(x, f)) / .20 + .10 * math.sin(x * 1.9) + .06 * math.sin(x * 4.3 + 1); w = .13 + .05 * math.sin(x * 3.1) + .035 * math.sin(x * 7.3)
        for j in range(8): b = TAU * j / 8; co.append((x, y - w * math.cos(b), gz(y) + .02 + .045 * math.sin(b)))
    EDG.set(co)
ROCK = [soft(f"so_r{i}", c, shade=(.58, .54, .82), lo=0., hi=1.3) for i, c in enumerate(("#c89a78", "#8c8aa8"))]
for i, (x, y, sx, sy, sz) in enumerate(((D * .5, -1.75, .80, .50, 2.7), (D * 1.5, -1.75, .80, .50, 2.7))): I(blob(f"wr{i}", (sx, sy, sz), (x, y, .3), ROCK[i], "noline", i + 3, 40, 26), .02)
for i, (x, y, s, m) in enumerate(((D * .5 - .6, 1.5, .6, 0), (D * .5 + .5, 2.3, .9, 1), (D * 1.5 - .5, 2.0, .8, 1), (D * 1.5 + .7, 1.5, .5, 0), (D - 1.15, 1.35, .36, 1), (D + 1.25, 1.7, .55, 1), (D + .9, .75, .20, 1), (D - .85, .55, .15, 1))): I(blob(f"rk{i}", (s, s * .8, s * .7), (x, y, gz(y) + s * .15), ROCK[m], "noline", i, 26, 16), .018)
# ---------------- beach one: palms, a little island, a sand castle
BARK_ = T.toon("so_bark", "#b8794a", shadow=(.58, .48, .78), ao=False); LEAF_ = [T.toon(f"so_leaf{i}", c, shadow=(.46, .54, .76), ao=False) for i, c in enumerate(("#37b45a", "#2a9a52"))]; PALMS = []
def palm(n, x, y, h, lean, k=1.):
    e = _em(n); e.location = (x, y, gz(y) - .1); e.scale = (k,) * 3; P_ = [V((lean * (i / 9) ** 1.7, 0, h * i / 9)) for i in range(10)]; t = tube(n + "t", BARK_, 9, 14, .022); t.bend(P_, [.17 - .07 * i / 9 for i in range(10)]); t.o.parent = e; c = _em(n + "c"); c.parent = e; c.location = P_[-1]
    for i in range(8): a = TAU * i / 8 + .3; o = shape(f"{n}l{i}", LEAF_[i % 2], lambda u, v, w: ((u + 1) * .78, v * .20 * (1 - .35 * u) * (1 + .10 * math.cos(u * 22)), .28 * (u + 1) - .30 * (u + 1) ** 2 + w * .035 - .10 * abs(v)), 34, 12); o.rotation_euler = (0, 0, a); I(o, .020, c)
    I(balls(n + "n", [((.13 * math.cos(q), .13 * math.sin(q), -.10), .095) for q in (.5, 2.6, 4.6)], BARK_, 16, 10), .014, c); PALMS.append(c)
palm("pa0", -1.75, 3.4, 3.5, .75); palm("pa1", 1.95, 4.2, 4.0, -.8, 1.05); palm("pa2", -3.4, 5.0, 3.6, .9)
I(blob("isl", (2.4, 1.2, .55), (1.0, 17, -.15), T.toon("so_isl", "#ffe09a", shadow=(.66, .56, .84), ao=False), "noline", 2, 30, 16), .035); palm("pa3", .7, 16.8, 2.8, .5, .9); bpy.data.objects["pa3"].location.z = .2
SAND = T.toon("so_sand", "#f2bd62", shadow=(.64, .52, .78), ao=False)
for i, (x, y, r_, h) in enumerate(((.86, .70, .16, .30), (.66, .84, .11, .42), (1.04, .88, .11, .44))): I(lathe(f"cs{i}", [(0, 0), (r_ * 1.15, 0), (r_, h), (r_ * 1.15, h), (r_ * 1.15, h + .06), (0, h + .06)], SAND, "noline", 28), .012); bpy.data.objects[f"cs{i}"].location = (x, y, -.01)
# ---------------- beach two: lighthouse on a cliff
WHT_ = T.toon("so_wh", "#fff6ea", shadow=(.70, .68, .92), ao=False); RDW = T.toon("so_red", "#e8434c", shadow=(.60, .46, .76), ao=False); LH = _em("lh"); LH.location = (D + 1.25, 11.5, 1.35); rr = lambda z: .82 - .085 * z
for i in range(5): o = lathe(f"lh{i}", [(0, i * .8), (rr(i * .8), i * .8), (rr(i * .8 + .8), i * .8 + .8), (0, i * .8 + .8)], (RDW, WHT_)[i % 2], "noline", 40); I(o, .035, LH)
I(lathe("lhg", [(0, 4.0), (.66, 4.0), (.66, 4.14), (0, 4.14)], INKT, "noline", 32), 0, LH); I(lathe("lhl", [(0, 4.1), (.34, 4.1), (.34, 4.68), (0, 4.68)], selflit("lhl", "#ffe27a", 1.1), "noline", 28), .03, LH); I(lathe("lhr", [(0, 5.2), (.50, 4.66), (0, 4.66)], RDW, "noline", 28), .03, LH); I(blob("clf", (3.4, 1.9, 2.2), (D + 1.5, 12.0, -.7), ROCK[1], "noline", 5, 34, 20), .045); I(blob("clg", (2.9, 1.6, .55), (D + 1.4, 11.8, 1.10), T.toon("so_grass", "#6fbe62", shadow=(.52, .56, .82), ao=False), "noline", 6, 34, 16), .04)
BT = _em("boat"); I(shape("btb", T.toon("so_boat", "#2f8fe0", shadow=(.54, .52, .82), ao=False), lambda x, y, z: (x * 1.1 * (1 + .12 * z), y * .42, max(-1, min(.55, z)) * .42), 34, 18), .03, BT); ib("btm", .06, .06, 1.7, (0, 0, .95), BARK_, .02, BT); bm = bmesh.new(); bm.faces.new([bm.verts.new(q) for q in ((.08, 0, 1.75), (.95, 0, .42), (.08, 0, .42))]); I(T.mesh_obj("bts", bm, WHT_, "noline", smooth=False), 0, BT); bpy.data.objects["bts"].data.materials[0].use_backface_culling = False
# ---------------- beach three: huts and a striped umbrella
def prism(n, w, d, h, loc, mat, ol, par=None):
    bm = bmesh.new(); R = [[bm.verts.new((x, y, z)) for x, z in ((-w / 2, 0), (w / 2, 0), (w / 2, .10), (0, h), (-w / 2, .10))] for y in (-d / 2, d / 2)]; bm.faces.new(R[0]); bm.faces.new(R[1][::-1]); [bm.faces.new((R[0][k], R[1][k], R[1][(k + 1) % 5], R[0][(k + 1) % 5])) for k in range(5)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, mat, "noline", smooth=False); o.location = loc; I(o, ol, par); return o
for i, c in enumerate(("#4ab8e8", "#ff7a9a", "#ffd04a", "#5cc88a")):
    x = 2 * D + (i - 1.5) * 1.35 + .1; m = T.toon(f"so_h{i}", "#ffffff", tex=P.planks(f"so_hp{i}", c, "#6a4a5a", 6, joints=False, size=512, seed=i, grain=.3), shadow=(.62, .52, .82), ao=False); o = ib(f"hut{i}", 1.05, 1.0, 1.35, (x, 5.0, .75), m, .024); T.uv_box(o, 1.); prism(f"hur{i}", 1.32, 1.24, .62, (x, 5.0, 1.42), WHT_, .024); ib(f"hud{i}", .46, .05, .92, (x, 4.49, .55), WHT_, .018); ib(f"hub{i}", 1.2, 1.2, .14, (x, 5.0, .0), BARK_, .02); I(T.ell(f"huk{i}", (.035,) * 3, (x + .15, 4.45, .55), GLD, c="noline"), .01)
ib("hplat", 9.5, 2.6, .5, (2 * D, 5.2, -.30), SAND, .024)
UM = _em("um"); UM.location = (2 * D + .92, .95, 0); UM.rotation_euler = (.05, -.16, 0); o = lathe("umr", [(0, 2.30), (.30, 2.24), (.66, 2.06), (.98, 1.78), (.98, 1.74), (.60, 1.98), (0, 2.12)], RDW, "noline", 48); o.data.materials.append(WHT_)
for p in o.data.polygons: p.material_index = int(math.floor((math.atan2(p.center.y, p.center.x) / TAU + 1) * 12 + .001) % 2)
I(o, .014, UM); I(rod("ump", V((0, 0, -.1)), V((0, 0, 2.2)), .025, WHT_, c="noline"), .010, UM); ib("tow", .62, 1.3, .03, (2 * D + .75, .55, .005), T.toon("so_tow", "#3aa0e8", shadow=(.56, .54, .82), ao=False), .012)
CL = [cloud_(f"c{i}", (x, 62, z), s, i) for i, (x, z, s) in enumerate(((-8, 17, 4.), (7, 25, 5.), (16, 15, 3.6), (27, 24, 5.), (38, 17, 4.2)))]
# ---------------- the three
G1 = Kid(Char("g1", shirt="#ff5a8a", hair="#6a3a26", hair_style="none", scale=.86), 11); hairdo(G1.ch, "#6a3a26"); bunches(G1.ch, "#6a3a26"); FI = Kid(Char("fi", shirt="#ffc82e", hair="#e8e2f0", hair_style="none", moustache=True), 17); hairdo(FI.ch, "#e8e2f0", .30); coat(FI.ch, "#ffc82e", 1.20); felt_hat(FI.ch, "#ffd23a", "#e8a020", 1.5); GR = Kid(Char("gr", shirt="#8a5cf0", hair="#d8d4ea", hair_style="none", scale=.94), 21); shell_hat(GR.ch, "swimcap", "#ff6fa8", .52, -.55, -.12, 1.07); specs(GR.ch, "#2f8f86")
for i in range(5): a = TAU * i / 5; _add(GR.ch, T.ell(f"grf{i}", (.040, .018, .040), (.10 + .045 * math.cos(a), -RY * .80, RZ * .80 + .045 * math.sin(a)), WHT_, c="noline"), .007)
_add(GR.ch, T.ell("grfc", (.026, .022, .026), (.10, -RY * .87, RZ * .80), YEL, c="noline"), .006)
WHO = [(G1, Toy("frog", "tf", .015), brick("p0", "#3aa0e8"), 0., "bs_want", "bs_gape"), (FI, Toy("turtle", "tt", .015), brick("p1", "#e8505a"), D, "tn_glad", "laugh"), (GR, Toy("duck", "td", .015, True), brick("p2", "#3fb87a"), 2 * D, "gr_awe", "dl_joy")]
finish_uv(); tinted(())
def anim(f):
    AMB.default_value = (1, 1, 1, 1); light((.50, .74, -.62), 1.); edge(f); cx = key(f, (788, -.10), (801, .10), (808, D - .10), (821, D + .10), (828, 2 * D - .10), (850, 2 * D + .06)); s = cx / D; i = int(s); i = max(0, min(1, i)); sky2(SKY[i], SKY[i + 1], ss(s - i))
    for j, c in enumerate(PALMS): c.rotation_euler = (.04 * math.sin(f * .10 + j), .05 * math.sin(f * .08 + j * 2), 0)
    BT.location = (D - 2.75 + .01 * (f - 815), 9.5, float(S.h(D - 2.75, 9.5, f)) + .05); BT.rotation_euler = (.0, .07 * math.sin(f * .10), 0)
    for j, (a, t, p, x, e0, e1) in enumerate(WHO):
        g = f - (788, 806, 826)[j]; k = a.ch.scale; ju = abs(math.sin(g * .26)) if j == 0 else .35 * abs(math.sin(g * .22)); a.at(x - .02, .28, -4 + 3 * math.sin(f * .12), .07 * ju); W = a.W; up = .5 + .5 * math.sin(g * .52) if j < 2 else lerp(.15, 1., ss((f - 830) / 4)) + .06 * math.sin(f * .6)
        hT = V(W((.36 if j != 1 else .44, -.20 if j != 1 else -.10, .86 + .16 * up))); ear = V(W((-.335, -.05, .90))); a.pose(f, e1 if (f // 9 + j) % 2 else e0, armL=hT, armR=ear + V((-.01, 0, -.02)), nb=True, look=1, head_yaw=.12, head_tilt=-.08 + .06 * math.sin(f * .33), head_nod=.04 * math.sin(f * .5), squash=1 + .03 * math.sin(g * .52), legs=((.09, -.02, .05 * ju), (-.09, .02, .05 * ju)))
        p.location = ear; p.rotation_euler = (.0, .10, D2(90) + a.yaw); p.scale = (1.15,) * 3
        q = bump(f, 834, 5) if j == 2 else bump(g % 12, 6, 4); t.put(hT + V((.02, -.05, .055)), -12 + 8 * math.sin(f * .3), .27 if j != 1 else .30, None, roll=8 * math.sin(g * .4), sq=1 - .12 * q); t.act(lid=.42 if j == 2 else .22, wing=.2 + .6 * q, beak=.8 * q, tilt=6 * math.sin(f * .3))
    cams(f, [(780, 0, 846, (cx, -3.05, 1.12), (cx, .4, .92), 43, (cx, -2.80, 1.08), (cx, .4, .90), 42, .8, 7, V((cx, .25, .9)), .0)]); S.set(f)
if __name__ == "__main__": finish(anim)
