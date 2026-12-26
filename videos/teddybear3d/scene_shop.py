# The candy shop. 745-1056 "In Brooklyn, a couple with a candy shop saw the cartoon. They sewed a little bear, put it in the window, and called it Teddy's Bear. Everybody wanted one! Soon, they made toys instead of candy."
# Starts on the cub of scene_press (now in a newspaper), ends with the bear flying into the lens (scene_office goes on from its face).
import os, sys; os.environ["BLIGHT"] = "candy"
from tkit import *; from tkit import _em, _hull, _cyl, _solid
F0, F1 = 745, 1056; LOW, TOSS, SAW, IDEA = 764, 786, 803, 816; SWAP = 873; SIGN = 919; CROWD = 950; WAVE = 1010; EAT = 1036; JUMP = 1046
YB, CT, YF = 2.0, .78, -3.70; IT = float(os.environ.get("SHOPX", 0))
SWEET = ("#ff5f8a", "#ffc93a", "#4ab8f0", "#7ad06a", "#b47af0", "#ff8a4a"); PINK = mk("shp", "#ff8fb4", shade=(.72, .54, .72)); CRM = mk("shc", "#fff0d4", shade=(.76, .68, .84)); MINT = mk("shm", "#5cc8b0", shade=(.60, .60, .80)); CHO = mk("shch", "#a8603c", shade=(.60, .48, .66)); REDD = mk("shr", "#e8364a", shade=(.64, .46, .68))
# ---------------- inside
def floorp(d, S):
    n = 8; q = S[0] / n; d.rectangle((0, 0, *S), fill="#ffe9c8"); [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill="#f2a4a0") for i in range(n) for j in range(n) if (i + j) % 2]
WL = tex("sh_wall", (1024, 1024), lambda d, S: wallpaint(d, S, "#ffc2d0", "#ffcedb", "#fff2dc", 8)); FL = tex("sh_floor", (1024, 1024), floorp)
o = T.box("shw", (9, .15, 4.2), (0, YB + .60, 2.1), T.toon("sh_w", "#ffffff", tex=WL, shadow=SH), c="noline"); T.uv_box(o, 1.6); o = T.box("shf", (9, YB + .6 - YF, .1), (0, (YB + .6 + YF) / 2, -.05), T.toon("sh_f", "#ffffff", tex=FL, shadow=SH), c="noline"); T.uv_box(o, 1.9)
for s in (-1, 1): o = T.box(f"shs{s}", (.15, YB + .6 - YF, 4.2), (s * 2.55, (YB + .6 + YF) / 2 + .1, 2.1), T.toon("sh_w", "#ffffff", tex=WL, shadow=SH), c="noline"); T.uv_box(o, 1.6)
o = T.box("shce", (9, YB + .6 - YF, .1), (0, (YB + .6 + YF) / 2, 3.55), CRM, c="noline")
# wall of compartments: one welded grid, each with a panel that turns round (sweets in front, bears behind)
NX, NZ, CW, CH_, Z0 = 5, 3, .66, .60, .98; X0 = -NX * CW / 2; b = .028
lattice("grid", [(X0 + CW * i - b, X0 + CW * i + b) for i in range(NX + 1)], [(Z0 + CH_ * j - b, Z0 + CH_ * j + b) for j in range(NZ + 1)], YB - .06, YB + .54, CHO)
o = T.box("gback", (NX * CW, .02, NZ * CH_), (0, YB + .56, Z0 + NZ * CH_ / 2), mk("gback", "#8a3f5a", shade=(.6, .5, .7)), c="noline"); ib("gtop", NX * CW + .26, .72, .10, (0, YB + .22, Z0 + NZ * CH_ + .075), CHO, .02); ib("gbase", NX * CW + .14, .70, Z0 - .06, (0, YB + .22, (Z0 - .06) / 2), MINT, .015)
for i in range(NX): ib(f"gdr{i}", CW - .10, .04, .62, (X0 + CW * (i + .5), YB - .135, .46), mk("shm2", "#7adcc6", shade=(.62, .62, .82)), .012, .005); T.ell(f"gkn{i}", (.028,) * 3, (X0 + CW * (i + .5), YB - .175, .60), GOLD, c="noline", seg=16, rings=10)
def cjar(name, col, r=.10, h=.24, kind=0):
    """glass jar full of sweets with a cork lid (one root)"""
    e = _em(name); R = random.Random(name); o = lathe(name + "g", [(0, 0), (r * .92, 0), (r, .02), (r, h * .74), (r * .72, h * .88), (r * .72, h * .94), (0, h * .94)], mk("jg", "#dff2fa", shade=(.80, .80, .94), gloss=.8), "noline", 28, smooth=True); A(e, o, .007); o = lathe(name + "l", [(0, h * .90), (r * .82, h * .90), (r * .82, h * 1.04), (r * .3, h * 1.09), (0, h * 1.10)], mk("jl" + col[1:], col, gloss=.4), "noline", 28, smooth=True); A(e, o, .006); P_ = []
    for k in range(3):                       # rows of sweets that show through the glass
        for i in range(7): a = -math.pi / 2 + D2(-72 + 24 * i + 12 * (k % 2)); b_ = T.bm_sphere(1, 12, 8); b_.transform(Matrix.Translation((r * .97 * math.cos(a), r * .97 * math.sin(a), .045 + .058 * k)) @ Matrix.Diagonal((.024, .024, .024, 1))); P_.append(b_)
    n = len(P_) // 2; o = merged(name + "s1", P_[:n], mk("cs" + col[1:], col, gloss=.5)); o.parent = e; o.visible_shadow = False; c2 = SWEET[(SWEET.index(col) + 2) % 6]; o = merged(name + "s2", P_[n:], mk("cs" + c2[1:], c2, gloss=.5)); o.parent = e; o.visible_shadow = False; return e
_BS = []
class _B: pass
def bakee(e, name): q = _B(); q.root = e; me = bake(q, name); [bpy.data.objects.remove(o) for o in [*e.children_recursive, e]]; return me
JM = [bakee(cjar(f"jm{i}", c), f"jme{i}") for i, c in enumerate(SWEET)]; BM = []
for i, kd in enumerate(("plush", "honey", "rose", "brown")):
    q = Bear(f"bm{i}", kd, 1., ol=.05, shaggy=False, seams=False); q.pose(yaw=(0, 8, -8, 0)[i], tilt=(0, 8, -6, 4)[i], mouth="smile", wide=1.1, arms=((.92, -.62, .74), (-.92, -.62, .74)) if i % 2 == 0 else ((1.05, -.55, 1.7), (-.92, -.62, .74))); BM.append(bake(q, f"bme{i}")); [bpy.data.objects.remove(o) for o in [*q.root.children_recursive, q.root]]
CELL = []
for j in range(NZ):
    for i in range(NX):
        e = _em(f"cell{i}{j}"); e.location = (X0 + CW * (i + .5), YB + .24, Z0 + CH_ * j + b); q = ib(f"cp{i}{j}", CW - .10, .024, CH_ - .10, (0, 0, (CH_ - .06) / 2), CRM, 0, .005, e)
        q = ib(f"cf{i}{j}", CW - .13, .42, .022, (0, 0, .020), CRM, 0, .005, e)
        for k in (0, 1): o = inst(f"cj{i}{j}{k}", JM[(i * 2 + j + k * 3) % 6], 1.18, (-.135 + .27 * k, -.115, .034)); o.parent = e; o.visible_shadow = False
        o = inst(f"cb{i}{j}", BM[(i + 2 * j) % 4], .137, (0, .125, .034), 180); o.parent = e; o.visible_shadow = False; e["n"] = f"{i}{j}"; CELL.append((e, i, j))
# counter
def ctr(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#fff0d4"); [d.rectangle((w * i / 12, 0, w * (i + .5) / 12, h), fill="#ff8fb4") for i in range(12)]; d.rectangle((0, 0, w, 16), fill="#e05a88"); d.rectangle((0, h - 60, w, h), fill="#e05a88")
o = T.box("ctr", (2.5, .52, CT - .05), (0, 0, (CT - .05) / 2), T.toon("sh_ctr", "#ffffff", tex=tex("sh_ctr", (1500, 440), ctr), shadow=SH), c="noline"); uvplane(o); _hull(o, .010, taper=0); ib("ctrt", 2.66, .64, .06, (0, 0, CT - .03), CHO, .02, .009)
CJ = [cjar(f"kj{i}", SWEET[i], .12, .30) for i in (0, 2, 4)]; CJ[2].location = (.12, .04, CT); CJ[0].location = (-1.05, .06, CT); CJ[1].location = (1.06, .06, CT)
# in front of the counter: a big wrapped sweet, two swags of ribbon and two gumball machines
q = T.ell("bsw", (.20, .055, .20), (0, -.30, .42), mk("bsw", "#ff5f8f", gloss=.6), c="noline", seg=40, rings=24); _hull(q, .010, taper=0)
for s in (-1, 1): q = merged(f"bsf{s}", [bmv for bmv in [T.bm_sphere(1, 16, 10) for _ in range(3)] if not bmv.transform(Matrix.Translation((s * .25, 0, 0)) @ Matrix.Rotation(D2(s * -34 * (len([0 for z in _BS if z == s]) - 1)), 4, "Y") @ Matrix.Translation((s * .07, 0, 0)) @ Matrix.Diagonal((.12, .035, .045, 1))) and not _BS.append(s)], mk("bsf", "#ffd84a")); q.location = (0, -.30, .42); _hull(q, .009, taper=0)
for i, (r, c) in enumerate(((.145, "#fff6e4"), (.085, "#48c0f0"))): q = T.ell(f"bsr{i}", (r, .03, r), (0, -.335 - .012 * i, .42), mk("bsr" + c[1:], c), c="noline", seg=36, rings=20)
for s in (-1, 1):
    q = Tube(f"swg{s}", 40, .022, mk("swg", "#48c0f0", shade=SH), .008); q.set([(s * lerp(.22, 1.20, u / 39), -.305, .70 - .15 * math.sin(math.pi * u / 39)) for u in range(40)])
    m = REDD if s < 0 else mk("gmt", "#2fae9a", shade=SH); q = lathe(f"gmb{s}", [(0, 0), (.13, 0), (.13, .03), (.075, .07), (.085, .24), (.13, .29), (0, .29)], m, "noline", 32, smooth=True); q.location = (s * .70, -.56, 0); _hull(q, .008, taper=0)
    q = T.ell(f"gmg{s}", (.165, .165, .155), (s * .70, -.56, .415), mk("jg", "#dff2fa"), c="noline", seg=32, rings=20); _hull(q, .008, taper=0); q = lathe(f"gmc{s}", [(0, .60), (.03, .59), (.06, .565), (.10, .545), (0, .545)], m, "noline", 28, smooth=True); q.location = (s * .70, -.56, 0); _hull(q, .007, taper=0)
    for k, c in enumerate(SWEET[:4]):
        P2_ = []
        for i in range(22):
            if i % 4 != k: continue
            a, e_ = D2(-165 + 30 * (i % 6) + 15 * (i // 6 % 2)), D2(-42 + 19 * (i // 6)); b_ = T.bm_sphere(1, 12, 8); b_.transform(Matrix.Translation((.150 * math.cos(a) * math.cos(e_), .150 * math.sin(a) * math.cos(e_), .142 * math.sin(e_))) @ Matrix.Diagonal((.029, .029, .029, 1))); P2_.append(b_)
        q = merged(f"gmk{s}{k}", P2_, mk("cs" + c[1:], c, gloss=.5)); q.location = (s * .70, -.56, .415); q.visible_shadow = False
EMB = [o for o in bpy.data.objects if o.name.startswith(("bsw", "bsf", "bsr"))]
def lolly(name, x, y, z, col, r=.065, h=.22, par=None):
    e = _em(name); e.parent = par; e.location = (x, y, z); A(e, rod(name + "s", V((0, 0, 0)), V((0, 0, h)), .008, WHT, c="noline"), .004); A(e, _cyl(name + "d", r, .024, (0, 0, h + r * .8), mk("lo" + col[1:], col, gloss=.6), X90), .006); t = [V(((r * .12 + r * .72 * i / 26) * math.cos(i * .62), -.0125, h + r * .8 + (r * .12 + r * .72 * i / 26) * math.sin(i * .62))) for i in range(27)]; q = Tube(name + "w", 27, .006, WHT, 0.0001, 6); q.set(t); q.b.o.hide_render = True; q.a.o.parent = e; q.a.o.visible_shadow = False; return e
LB = lathe("lbase", [(0, 0), (.13, 0), (.15, .07), (.11, .12), (0, .12)], REDD, "noline", 30, smooth=True); LB.location = (-.78, .10, CT); _hull(LB, .007, taper=0); LO = [lolly(f"lo{i}", -.78 + .075 * (i - 1), .10 + .03 * (i % 2), CT + .10, SWEET[(1, 4, 3)[i]]) for i in range(3)]
for i, x in enumerate((-1.5, 1.5)): lampshade(f"sl{i}", x, .4, 2.62, .24, "#ff6f91", 1.)
# ---------------- the shop front with its window
WX, WZ0, WZ1 = .98, .56, 2.12
def boards(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#58c4b4"); [(d.rectangle((0, h * i / 8, w, h * i / 8 + 8), fill="#3a9a92"), d.rectangle((0, h * i / 8 + 8, w, h * i / 8 + 16), fill="#7adccb")) for i in range(8)]
FM = T.toon("sh_front", "#ffffff", tex=tex("sh_boards", (512, 512), boards), shadow=SH); FRONT = [lattice("front", [(-5, -WX), (WX, 5)], [(-.05, WZ0), (WZ1, 6.2)], YF - .16, YF, FM, .012)]; T.uv_box(FRONT[0], 1.5)
FRONT.append(lattice("wframe", [(-WX - .10, -WX + .015), (WX - .015, WX + .10)], [(WZ0 - .11, WZ0 + .015), (WZ1 - .015, WZ1 + .10)], YF - .23, YF - .10, CRM, .009)); FRONT.append(ib("wsill", 2 * WX + .42, .24, .07, (0, YF - .20, WZ0 - .10), REDD, .015, .009)); FRONT.append(ib("wpan", 2 * WX + .10, .05, .30, (0, YF - .175, .22), PINK, .02, .008))
PLT = ib("plat", 2 * WX - .06, .74, .06, (0, YF + .42, WZ0 + .0), CRM, .015, .008); PLB = T.box("platb", (2 * WX - .10, .66, WZ0 - .04), (0, YF + .42, (WZ0 - .04) / 2), PINK, c="noline"); PZ = WZ0 + .03
def awn(name, x0, x1, y, z, d, dz, n):
    """striped cloth roof with round flaps, stripes as real faces"""
    bm = bmesh.new(); w = (x1 - x0) / n
    for i in range(n):
        a, c = x0 + w * i, x0 + w * (i + 1); q = bm.faces.new([bm.verts.new(p) for p in ((a, y, z), (a, y - d, z - dz), (c, y - d, z - dz), (c, y, z))]); q.material_index = i % 2; m = 10; low = [bm.verts.new((a + w * k / m, y - d, z - dz - .10 - .09 * math.sin(math.pi * k / m))) for k in range(m + 1)]; q = bm.faces.new([bm.verts.new((a, y - d, z - dz))] + low + [bm.verts.new((c, y - d, z - dz))]); q.material_index = i % 2
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, [REDD, CRM], "noline", smooth=False); _solid(o, .02); _hull(o, .011, taper=0); return o
FRONT.append(awn("awn", -1.42, 1.42, YF - .17, 3.02, .95, .52, 12))
def upwin(d, S): gradient(d, S, "#8fd0ff", "#cfeaff"); w, h = S; d.polygon([(0, h * .7), (w * .7, 0), (w, 0), (0, h)], fill="#eaf7ff"); d.pieslice((-w * .2, h * .55, w * .35, h * 1.3), 0, 360, fill="#ffb0c4"); d.pieslice((w * .65, h * .55, w * 1.2, h * 1.3), 0, 360, fill="#ffb0c4")
UPW = tex("sh_up", (420, 480), upwin)
for x in (-1.15, 1.15): b4 = set(bpy.data.objects); window(f"uw{x}", x, 4.05, .80, .92, YF - .16, UPW, CRM, 1.1, 1, 1); FRONT += [o for o in bpy.data.objects if o not in b4 and o.parent is None]; q = ib(f"fbx{x}", .98, .24, .18, (x, YF - .40, 3.42), CHO, .02, .008); FRONT.append(q); q = puffball(f"fbp{x}", [(x + .13 * k, YF - .42, 3.56 + .02 * (k % 2), .11) for k in range(-3, 4)], BUSHM[2], .009, .8, 14); FRONT.append(q); FRONT += [T.ell(f"fl{x}{k}", (.055, .055, .055), (x + .13 * k + .03, YF - .52, 3.60 + .05 * (k % 2)), mk("fl" + SWEET[k % 6][1:], SWEET[k % 6]), c="noline", seg=12, rings=8) for k in range(-3, 4)]
for s in (-1, 1): FRONT.append(ib(f"pil{s}", .20, .16, 2.55, (s * 1.62, YF - .24, 1.275), CRM, .02, .010)); FRONT.append(ib(f"pilt{s}", .30, .22, .12, (s * 1.62, YF - .25, 2.60), REDD, .02, .009)); FRONT.append(ib(f"pilb{s}", .30, .22, .24, (s * 1.62, YF - .25, .12), REDD, .02, .009))
def pave(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#c9b8d8"); [d.rounded_rectangle((w * i / 4 + 7 - (j % 2) * w / 8, h * j / 4 + 7, w * (i + 1) / 4 - 7 - (j % 2) * w / 8, h * (j + 1) / 4 - 7), 18, fill=("#d8cae4", "#d0c0de", "#dfd2e8")[(i % 4 + j * 2) % 3]) for i in range(5) for j in range(4)]
o = T.box("pav", (14, 6.5, .1), (0, YF - 3.25 - .02, -.055), T.toon("sh_pav", "#ffffff", tex=tex("sh_pave", (1024, 1024), pave), shadow=(.60, .56, .80)), c="noline"); T.uv_box(o, 2.2); FRONT.append(o); SKYB = pic("skyb", tex("sh_sky", (64, 512), lambda d, S: gradient(d, S, "#3f9cf0", "#bfe6ff")), 30, 12, (0, 6., 5.), em=1.); FRONT.append(SKYB)
for s in (-1, 1):
    e = lathe(f"pot{s}", [(0, 0), (.15, 0), (.20, .30), (.22, .30), (.22, .36), (0, .34)], REDD, "noline", 30, smooth=True); e.location = (s * 1.60, YF - .62, 0); _hull(e, .009, taper=0); FRONT.append(e); q = puffball(f"potb{s}", [(0, 0, .62, .26), (.1, -.02, .82, .20), (-.08, .02, .92, .18), (0, 0, 1.08, .13)], BUSHM[2], .012, .8, 18); q.location = (s * 1.60, YF - .62, 0); FRONT.append(q)
for o in FRONT:
    for q in [o, *o.children_recursive]:
        try: q.visible_shadow = False
        except Exception: pass
# sign on two strings
SGN = _em("sign"); _hull(box("sgb", 1.30, .05, .34, (0, 0, -.17), REDD, .03, c="noline"), .010, taper=0).parent.parent = SGN
def signp(d, S): d.rectangle((0, 0, *S), fill="#fff3d0"); word(d, S, "Teddy's Bear", "#c8283c", .66, .015, .02)
pic("sgp", tex("sh_sign", (1220, 270), signp), 1.20, .255, (0, -.034, -.17), SGN, d=.010); [ir(f"sgs{s}", (s * .5, 0, .0), (s * .5, 0, 1.0), .009, CRM, .004, SGN) for s in (-1, 1)]
# ---------------- people, bear, sewing things
SM, SW = shopman(), shopwoman(); CI = [citizen(i, f"ci{i}") for i in (0, 1, 3, 4)]; KD, GK = citizen(2, "ci2"), girlkid(); BU = .185; TB = Bear("tb", "plush", BU, ol=.009)
def page(k):
    p = os.path.join(P.OUT, f"sh_page{k}.png"); im = Image.new("RGB", (1200, 2040), "#fff6de"); im.paste(Image.open(os.path.join(ASSET, f"sk{k}.png")).convert("RGB").resize((1080, 1920)), (60, 60)); im.save(p); return p
PGW, PGH = .3645, .6197; NP = Sheet("npg", page(5), PGW, PGH, 8, 12)
NEED = _em("needle"); A(NEED, rod("ndl", V((0, 0, -.10)), V((0, 0, .08)), .0065, mk("ndl", "#dfe8f4", gloss=.9), c="noline"), .004); q = torus("nde", .013, .005, (0, 0, .092), X90, mk("ndl", "#dfe8f4"), c="noline", seg=18, rs=6); A(NEED, q, .003); NEED.rotation_mode = "QUATERNION"; THR = Tube("thr", 60, .006, mk("thr", "#e8364a"), .003)
SPO = lathe("spool", [(0, 0), (.055, 0), (.055, .018), (.036, .024), (.036, .096), (.055, .102), (.055, .12), (0, .12)], CHO, "noline", 26); SPO.location = (.52, -.06, CT); _hull(SPO, .006, taper=0); q = _cyl("spoolt", .044, .066, (0, 0, .06), mk("thr", "#e8364a")); q.parent = SPO
CAN = [T.ell(f"can{i}", (.034, .034, .034), (0, 0, 0), mk("cs" + SWEET[i % 6][1:], SWEET[i % 6], gloss=.5), c="noline", seg=16, rings=10) for i in range(12)]; [_hull(o, .006, taper=0) for o in CAN]; ST = [star(f"st{i}", "#ffe66a") for i in range(8)]; [_hull(o, .12, taper=0) for o in ST]; HE = [heart(f"he{i}", ("#ff4f7a", "#ff8fb4")[i % 2]) for i in range(8)]; LAST = lolly("last", 0, 0, 0, SWEET[4], .055, .13); CF = confetti("cf", 30)
finish_uv()
pop = lambda u: 0 if u <= 0 else 1 - math.exp(-5 * u) * math.cos(9 * u) if u < 1.4 else 1.
def path(f, pts):                               # pts = (frame, x, y): straight ways with soft turns; gives x, y, yaw, way, moving
    x, y, d, m, yw = pts[0][1], pts[0][2], 0, 0, None
    for (a, xa, ya), (b_, xb, yb) in zip(pts, pts[1:]):
        L = math.hypot(xb - xa, yb - ya); u = clamp((f - a) / (b_ - a)); 
        if f >= a and L > 0: x, y = lerp(xa, xb, u), lerp(ya, yb, u); d += L * u; m = 1. if u < 1 else 0; yw = math.degrees(math.atan2(xb - xa, -(yb - ya)))
    return x, y, yw, d, m
def anim(f):
    cams(f, SHOTS)                               # the camera first: things that follow it must not see the frame rendered before
    out = f >= SWAP; street = SWAP <= f < 1012
    for o in FRONT: hide(o, not street)
    for o in (PLT, PLB): hide(o, not street)
    [show(o, 0) for o in ST + HE + CAN]; [show(c[0], 0) for c in CF]; show(LAST, 0); show(NEED, 0); THR.set([], False); show(SPO, 1 if f < SWAP else 0); NP.shape(None, False); show(SGN, 0); TB.root.location.z = -20
    for a in CI + [KD, GK]: a.hide()
    for i, o in enumerate(LO): show(o, 1 if not (i == 1 and f >= EAT - 8) else 0)
    for e in (*TB.leg, TB.h, *TB.ears): e.scale = (1, 1, 1)
    for o in EMB: hide(o, SWAP <= f < 1003)
    # shelves: the panels turn in a wave
    for e, i, j in CELL: u = clamp((f - WAVE - 2.2 * i - 3.0 * (NZ - 1 - j)) / 13); k = u * u * (3 - 2 * u) + .10 * math.sin(math.pi * u) * u; e.rotation_euler = (0, 0, math.pi * k); [hide(bpy.data.objects[n + e["n"] + t], off) for n, t, off in (("cb", "", u <= 0), ("cj", "0", u >= 1), ("cj", "1", u >= 1))]
    mx, wx = -.52, .52; jx = ss((f - 822) / 7); CJ[2].location = (lerp(.05, .82, jx), .04 + .10 * jx, CT + .10 * math.sin(math.pi * jx)); 
    if f < SWAP:                                 # ---- newspaper, idea, sewing
        tl = ss((f - LOW) / 12); aw = ss((f - 822) / 7); pz = 1.12 + .010 * math.sin(f * .2) * tl; th = tl * 1.02; c = V((-.30, .10, pz)).lerp(V((-.30, .30, .93)), tl); c = c.lerp(V((-1.6, .5, .95)), aw)
        ux = V((1, 0, 0)); uz = V((0, math.sin(th), math.cos(th))); nn = ux.cross(uz) * -1
        if f < 829: NP.shape(lambda u, v: c + ux * ((u - .5) * PGW) + uz * ((.5 - v) * PGH) + V((0, -.02 * math.sin(math.pi * u) * tl, 0)))
        saw = f >= SAW; bn = bump(f, SAW + 3, 5) * .05 + bump(f, IDEA + 2, 5) * .06; sew = ss((f - 825) / 6)
        gL, gR = c + ux * (PGW / 2 + .005) + V((0, .02, 0)), c - ux * (PGW / 2 + .005) + V((0, .02, 0))
        ts = max(0, f - TOSS); tos = ss((f - TOSS + 7) / 6) * (1 - ss((f - TOSS - 12) / 6))
        # she sews
        a = (f - 829) * .62; pb = V((0, -.03, CT + .17)); ndp = pb + V((.27 + .04 * math.sin(a * .5), -.24 + .06 * math.cos(a), .10 * math.sin(a))) if f >= 829 else V((.3, -.2, 1.))
        wR = V((wx - .16, .28, .86)).lerp(V((wx - .20, .20, 1.02)), ss((f - 762) / 8)); wL = V((wx + .22, .26, .86)); wL = wL.lerp(V((wx + .27, .30, 1.10)), tos)
        if f >= 825: wR = wR.lerp(ndp + V((.02, .03, .03)), sew); wL = wL.lerp(V((.42, .16, CT + .16)), sew)
        jo = ss((f - 857) / 4); SW.at(wx, .58, lerp(-14, -26, sew) * (1 - jo)); SW.pose(f, "smile" if f < SAW - 1 else "tn_awe" if f < IDEA - 2 else "dl_joy" if f < 830 else "ck_strain" if f < 852 else "rm_adore", nb=saw, armR=wR.lerp(V((.30, .20, 1.14)), jo), armL=wL.lerp(V((.80, .24, 1.18)), jo), head_yaw=-.40 * (1 - ss((f - 818) / 5)) * ss((f - 756) / 8), head_nod=.10, head_tilt=-.08 + .05 * math.sin(f * .17), bob=bn + .02 * abs(math.sin(f * .5)) * jo)
        mL, mR = gL, gR
        if f >= 822: mL = gL.lerp(V((-.26, .05, CT + .22 + .04 * math.sin(f * .7))), ss((f - 824) / 6)); mR = gR.lerp(V((-.62, .20, CT + .18)), ss((f - 824) / 6))
        SM.at(mx + .20 * (1 - sew), .60, 10 * sew * (1 - jo)); SM.pose(f, "neutral" if f < LOW + 6 else "smile" if f < SAW - 1 else "pt_ooh" if f < IDEA - 2 else "dl_joy" if f < 830 else "smug" if f < 850 else "dl_joy", nb=saw, armL=mL.lerp(V((-.28, .20, 1.14)), jo), armR=mR.lerp(V((-.84, .24, 1.18)), jo), head_nod=.16 * tl * (1 - ss((f - SAW) / 4)), head_yaw=.10 * tl, head_tilt=.06 * math.sin(f * .15), bob=bn * .9 + .02 * abs(math.sin(f * .5 + 1)) * jo)
        # sweets hop out of her jar
        for i, o in enumerate(CAN): fly(o, f - TOSS - i * .7, (.05, .0, CT + .34), (.0024 * (i % 5 - 2.), -.008 - .004 * (i % 3), .040 + .005 * (i % 4)), .0046, .02, life=34)
        CJ[2].rotation_euler = (0, .16 * math.sin(f * 1.3) * bump(f, TOSS + 3, 9), 0)
        for i, o in enumerate(ST): u = (f - IDEA + 1 - (i % 3)) / 15; an = D2(12 + 156 * i / 7); o.location = (.0 + (.72 + .22 * u) * math.cos(an), .45, 1.36 + (.42 + .20 * u) * math.sin(an)); show(o, .055 * math.sin(math.pi * clamp(u))) if 0 < u < 1 else None
        if f >= 829:                             # the bear grows part by part
            k0 = pop((f - 829) / 7); TB.at(0, -.03, CT, 0); full = f >= 857; j_ = f - 857; hop = .10 * abs(math.sin(j_ * .30)) * (1 - ss((j_ - 8) / 6)) if full else 0; TB.root.location.z = CT + hop; wob = 5 * math.sin(f * .9) * (1 if f < 855 else 0)
            TB.pose(yaw=wob, tilt=wob * .6, wide=1.05, mouth="stitch" if not full else "smile", arms=((.92, -.62, .74), (-.92, -.62, .74)) if not full else ((1.05, -.62, 1.55 + .35 * math.sin(f * .6)), (-1.05, -.62, 1.55 - .35 * math.sin(f * .6))), sq=(1 + .10 * math.sin(f * 1.1) * (f < 855)) * lerp(.7, 1, min(1, (f - 829) / 4)), lid=0, k=k0)
            for e, t in ((TB.leg[0], 834), (TB.leg[1], 837), (TB.arm[0], 840), (TB.arm[1], 843), (TB.h, 847), (TB.eyes[0], 849), (TB.eyes[1], 851), (TB.ears[0], 853), (TB.ears[1], 855)):
                q = max(.001, pop((f - t) / 6)); e.scale = tuple(v * q for v in (e.scale if e in TB.arm or e in TB.eyes else (1, 1, 1)))
            for i, o in enumerate(ST): u = (f - 857 - (i % 2)) / 13; an = D2(5 + 170 * i / 7); o.location = ((.36 + .20 * u) * math.cos(an), -.05, CT + .34 + (.34 + .2 * u) * math.sin(an)); show(o, .05 * math.sin(math.pi * clamp(u))) if 0 < u < 1 else None
            if f < 858: NEED.location = ndp; NEED.rotation_quaternion = V((-1, .3, -.5 * math.cos(a))).to_track_quat("Z", "Y") if f < 856 else V((0, 0, 1)).to_track_quat("Z", "Y"); show(NEED); s0 = V((.52, -.09, CT + .08)); e0 = ndp + NEED.rotation_quaternion @ V((0, 0, .09)) * -1; NEED.rotation_quaternion = NEED.rotation_quaternion; e0 = ndp + (NEED.rotation_quaternion @ V((0, 0, .095))); THR.set([s0.lerp(e0, i / 59) + V((.05 * math.sin(i / 59 * math.pi * 2 + f * .5) * math.sin(math.pi * i / 59), -.03 * math.sin(math.pi * i / 59), -.05 * math.sin(math.pi * i / 59))) for i in range(60)])
    elif f < 1012:                               # ---- in the window; the street
        dn = ss((f - 876) / 6); g = f - 882; sqb = 1 - .10 * math.exp(-max(0, g) / 3) * math.cos(g * .9) if g > 0 else 1.; bz = PZ + .16 * (1 - dn); wv = ss((f - 926) / 6)
        ex = f >= CROWD + 8; TB.at(0, YF + .36, bz, 0); wa = math.sin(f * .5); TB.pose(yaw=10 * math.sin((f - 886) * .06) * ss((f - 886) / 8) if not ex else 16 * math.sin(f * .16), tilt=5 * math.sin((f - 886) * .09) * ss((f - 886) / 8), wide=1.05 + .22 * ss((f - CROWD) / 5), lid=bblink(f, 2, 46), mouth="smile" if not CROWD < f < CROWD + 16 else "o", open_=.6, arms=((1.05, -.62, 1.50 + .30 * wa) if wv > .5 else (.92, -.62, .74), (-.92, -.62, .74)), sq=sqb, brow="up" if ex else None)
        # shopkeepers behind it, later they hurry back to work
        px, py, yw, d, m = path(f, ((958, -.42, YF + 1.02), (968, -1.62, YF + 1.5), (982, -1.62, .60), (992, mx, .60))); hi = ss((f - 884) / 6) * (1 - ss((f - 900) / 8)); show_ = ss((f - SIGN + 4) / 5) * (1 - ss((f - 944) / 8)); sh_ = ss((f - CROWD - 2) / 4)
        if m: walk(SM, f, px, py, yw, d, m, st=.34, expr="nervous", nb=True, armL=V((px + .2, py - .25, .8)), armR=V((px - .2, py - .25, .8)))
        elif f < 958: hd = TB.w((-.80, .1, 1.0)); SM.at(px, py, 14); SM.pose(f, "smile" if f < 918 else "dl_joy" if f < CROWD else "gr_awe", nb=True, armL=V(hd).lerp(V((-.24, YF + .62, .80)), ss((f - 884) / 6)), armR=V((px - .22, py - .25, .82)).lerp(V((px - .30, py - .22, 1.28)), max(show_, sh_)), head_tilt=.10 * math.sin(f * .14), head_nod=.12 * (1 - ss((f - 890) / 8)), bob=.03 * abs(math.sin(f * .35)) * show_)
        qx, qy, yw, d, m = path(f, ((960, .42, YF + 1.02), (970, 1.62, YF + 1.5), (984, 1.62, .60), (994, wx, .60)))
        if m: walk(SW, f, qx, qy, yw, d, m, st=.34, expr="nervous", nb=True, armL=V((qx + .2, qy - .25, .8)), armR=V((qx - .2, qy - .25, .8)))
        elif f < 960: hd = TB.w((.80, .1, 1.0)); SW.at(qx, qy, -14); SW.pose(f, "rm_adore" if f < CROWD else "gr_awe", nb=True, armR=V(hd).lerp(V((.24, YF + .62, .80)), ss((f - 884) / 6)), armL=V((qx + .22, qy - .25, .82)).lerp(V((qx + .30, qy - .22, 1.28)), max(show_, sh_)), head_tilt=-.10 * math.sin(f * .14 + 1), bob=.03 * abs(math.sin(f * .35 + 1)) * show_)
        # the sign falls into place
        t = f - (SIGN - 9)
        if t > 0: z = lerp(1.05, 0, min(1, t / 9) ** 2) if t < 9 else .05 * math.exp(-(t - 9) / 5) * math.sin((t - 9) * .8); SGN.location = (0, YF - .30, 2.02 + z); SGN.rotation_euler = (.10 * math.exp(-max(0, t - 9) / 12) * math.sin(t * .45), .05 * math.exp(-max(0, t - 9) / 14) * math.sin(t * .4), 0); show(SGN)
        for i, o in enumerate(ST): u = (f - SIGN - (i % 2)) / 14; s = -1 if i < 4 else 1; o.location = (s * (.74 + .14 * u), YF - .40, 1.62 + .13 * (i % 4) + .06 * u); show(o, .06 * math.sin(math.pi * clamp(u))) if 0 < u < 1 else None
        # everybody runs in
        W_ = ((GK, -2.9, -.56, YF - 1.20, 0), (KD, 2.9, .58, YF - 1.22, 2), (CI[0], -3.2, -.92, YF - .72, 3), (CI[1], 3.2, .94, YF - .74, 5), (CI[2], -3.9, -1.18, YF - 1.00, 9), (CI[3], 3.9, 1.18, YF - 1.02, 11))
        if f >= CROWD - 6:
            for i, (a, xa, xb, y, dl) in enumerate(W_):
                f0, f1 = CROWD - 6 + dl, CROWD + 9 + dl; s = 1 if xb < 0 else -1; u = clamp((f - f0) / (f1 - f0)); x = lerp(xa, xb, 1 - (1 - u) ** 1.5); d = abs(x - xa); m = 1 - ss((u - .8) / .2); j = f - f1; hp = abs(math.sin(j * .36 + i)) * (.17 if i < 2 else .08) if j > 0 else 0; hp *= ss(j / 4); hh = a.ch.scale if hasattr(a.ch, "scale") else 1.
                if u < 1: walk(a, f, x, y, 74 * s, d, m, st=.36, expr="dl_joy", nb=True, lean=.10, armL=V((x + .25 * s, y - .16, .85)), armR=V((x + .05 * s, y - .24, .9)))
                else: fr = V((x + s * .32, y + .10, 1.20 * hh + hp + .04 * math.sin(f * .7 + i))); bk = V((x - s * .06, y - .26, 1.02 * hh + hp)); a.at(x, y, 62 * s); a.pose(f, ("dl_joy", "gr_awe", "rm_adore", "ck_awe", "dl_joy", "gr_awe")[i], nb=True, bob=hp, legs=((.085, 0, hp * .85), (-.085, 0, hp * .85)), armL=bk if s > 0 else fr, armR=fr if s > 0 else bk, head_yaw=-.25 * s, head_nod=-.06, head_tilt=.08 * math.sin(f * .3 + i))
            for i, o in enumerate(HE): u = ((f - CROWD - 14 - 4 * i) % 34) / 30; s = (-1, 1)[i % 2]; o.location = (s * (.05 + .05 * (i % 3)), YF - .32, 1.24 + .34 * u); o.rotation_euler = (0, .2 * math.sin(f * .2 + i), 0); show(o, .9 * math.sin(math.pi * clamp(u)) ** .7 * (1 - ss((f - 994) / 5))) if f > CROWD + 14 + 4 * i and 0 < u < 1 else None
    if f >= 990:                                 # ---- toys instead of candy
        ea = ss((f - EAT + 8) / 6); mou = ss((f - EAT + 1) / 3); shr = ss((f - EAT - 4) / 5) * (1 - ss((f - JUMP + 1) / 5)); wk = 1 - ea; lk = ss((f - JUMP + 2) / 5)
        b_ = .025 * abs(math.sin(f * .55)); SM.at(mx, .60, 0); hz = V((mx + .22, .16, .90 + .06 * math.sin(f * .8))); hm = V((mx - .10, .18, .98)).lerp(V((mx - .15, .26, 1.07)), mou)
        SM.pose(f, "smile" if f < EAT - 6 else "pt_ooh" if f < EAT + 1 else "smug" if f < JUMP else "gr_awe", nb=True, bob=b_ * wk, armL=hz.lerp(V((mx + .30, .22, .98)), shr), armR=V((mx - .20, .16, .90 + .06 * math.sin(f * .8 + 2))).lerp(hm, ea), head_yaw=.12 * math.sin(f * .3) * wk, head_tilt=.10 * shr)
        if f >= EAT - 8: bpy.context.view_layer.update(); LAST.location = SM.ch.hand_world("R") + V((0, -.012, -.03)); LAST.rotation_euler = (0, .15, 0); show(LAST)
        SW.at(wx, .60, 0); by = math.sin(f * .8); SW.pose(f, "dl_joy" if f < JUMP else "tn_awe", nb=True, bob=.025 * abs(math.sin(f * .55 + 1)), armR=V((wx - .20, .16, .92 + .06 * by)), armL=V((wx + .22, .16, .92 - .06 * by)).lerp(V((wx + .30, .22, 1.22)), max(lk, bump(f, 1018, 9))), head_yaw=-.12 * math.sin(f * .3))
    if f >= 1012:                                # finished bears hop along, the last one jumps at us
        k = pop((f - 1015) / 8); j = f - JUMP; TB.at(0, -.05, CT, 0); hop = .09 * abs(math.sin((f - 1012) * .30)) * (f > 1012) * (1 - ss((f - JUMP + 8) / 6)); cr = bump(f, JUMP - 1, 4)
        if j <= 0: TB.root.location.z = CT + hop; TB.pose(yaw=12 * math.sin(f * .2) * (1 - ss((f - JUMP + 8) / 6)), tilt=6 * math.sin(f * .3), wide=1.1, lid=bblink(f, 1, 31), mouth="smile", arms=((1.05, -.62, 1.5 + .3 * math.sin(f * .6)), (-1.05, -.62, 1.5 - .3 * math.sin(f * .6))), sq=1 - .22 * cr, k=k)
        else:
            u = clamp(j / 10.); e_ = V((0, -.05, CT)); cm = cam.matrix_world; tgt = cm @ V((0, 0, -.42 / .17 * BU)) - V((0, 0, BU * 2.02)); p = e_.lerp(tgt, u ** 1.25) + V((0, 0, .30 * math.sin(math.pi * u) * (1 - u * .4))); TB.at(p.x, p.y, p.z, 0); TB.pose(yaw=0, tilt=14 * math.sin(u * math.pi), pitch=0, wide=lerp(1.25, 1.1, ss((u - .5) / .4)), mouth="open" if u < .65 else "smile", open_=.8 * (1 - ss((u - .35) / .3)) + .1, arms=((1.15, -.75, 1.75), (-1.15, -.75, 1.75)), sq=1.06, legs=(-20, -20), k=1)
        for i, (o, a, b2, c2) in enumerate(CF): t = f - WAVE - 6 - 10 * a; o.location = (lerp(-1.5, 1.5, b2), .9 + .5 * c2, 3.1 - .055 * t); o.rotation_euler = (t * .3 + i, t * .2, i); show(o, 1 if 0 < t < 46 else 0)
    cams(f, SHOTS)
DP = .31 * 1920 / 2040 / .9412 * .9412 / math.tan(D2(23)); PY = .10
SHOTS = [(745, 0, 764, (-.30, PY - DP, 1.12), (-.30, PY, 1.12), 46, (-.02, -3.0, 1.30), (-.02, .4, 1.17), 46, 0, 7, lambda: V((-.1, .4, 1.0)), .0),
         (758, 14, 828, (-.03, -2.98, 1.30), (-.02, .4, 1.17), 46, (.02, -2.62, 1.28), (.0, .4, 1.16), 46, 0, 7, lambda: V((0, .4, 1.0)), .0),
         (820, 16, 862, (.10, -2.68, 1.30), (.0, .2, 1.11), 46, (-.06, -2.45, 1.26), (.0, .2, 1.08), 46, 0, 7, lambda: V((0, 0, 1.0)), .0),
         (859, 13, SWAP, (0, -.40, CT + BU * 2.02), (0, 0, CT + BU * 2.02), 46, (0, -.40, CT + BU * 2.02), (0, 0, CT + BU * 2.02), 46, 0, 12, lambda: V((0, -.2, 1.1)), .0),
         (SWAP, 0, 912, (0, YF + .36 + .03 - .40, PZ + .16 + BU * 2.02), (0, YF + .36, PZ + .16 + BU * 2.02), 46, (.10, YF - 3.15, 1.36), (.0, YF, 1.34), 46, 0, 8, lambda: V((0, YF + .3, 1.0)), .1),
         (904, 20, 948, (.10, YF - 3.15, 1.36), (.0, YF, 1.34), 46, (-.10, YF - 3.6, 1.42), (.0, YF, 1.44), 46, 0, 8, lambda: V((0, YF + .3, 1.0)), .0),
         (944, 14, 996, (.08, YF - 7.2, 1.45), (.0, YF, 1.66), 46, (-.08, YF - 6.5, 1.45), (.0, YF, 1.55), 46, 0, 8, lambda: V((0, YF - .4, 1.0)), .0),
         (992, 18, 1060, (.0, -3.10, 1.42), (.0, 1.0, 1.30), 46, (.0, -2.95, 1.40), (.0, 1.0, 1.26), 46, 0, 8, lambda: V((0, .8, 1.1)), .0)]
KICKS += [(SAW, .25), (IDEA, .3), (857, .3), (SIGN, .4), (CROWD + 9, .3)]
if __name__ == "__main__": run2(anim)
