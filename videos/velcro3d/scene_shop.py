# The workshop. 0-120 "Velcro was invented by a dog! Well, almost." 691-952 "So George tried to make it himself. One side hooks, one side loops. People laughed at him, and it took him years. But then... RIP. It worked!" 1292-1324 "say it" (into frame 0)
import os; os.environ["BLIGHT"] = "shop"
from vkit import *; from vkit import _em, _hull, _cyl, _solid
N = 1325; DOGW, PULL, TAKE, PUT, FLY = 46, 60, 93, 103, 109; HK, LP, PRESS, DROP, LAU, YRS, THEN, RIP, WORK = 740, 769, 790, 795, 799, 834, 869, 905, 927; C0, C1, C2, C3 = 691, 952, 1292, 1324
# ---------------- set: blue-green wall, open window with the mountains
YB = 2.2; WX, WZ, WW, WH = 1.25, 1.62, 1.30, 1.40; WL = T.toon("sh_wall", "#ffffff", tex=tex("sh_wallp", (768, 768), lambda d, S: wallpaint(d, S, "#3f9fc0", "#48aacb", "#7fd0e0", 6)), shadow=SH); DAD = mv("sdado", "#2a5f9a", shade=(.60, .58, .80)); TRI = mv("htrim", "#fff2d4", shade=(.80, .74, .86))
def wallbox(nm, x0, x1, z0, z1): o = T.box(nm, (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, YB + .08, (z0 + z1) / 2), WL, c="noline"); T.uv_box(o, 1.5)
wallbox("wa", -6, WX - WW / 2, 0, 5); wallbox("wb", WX + WW / 2, 8, 0, 5); wallbox("wc", WX - WW / 2, WX + WW / 2, 0, WZ - WH / 2); wallbox("wd", WX - WW / 2, WX + WW / 2, WZ + WH / 2, 5)
o = T.box("floor", (14, 9.4, .1), (1, -2.5, -.05), T.toon("sh_floor", "#ffffff", tex=P.planks("sh_floorp", "#c98a4e", "#7a4630", 6, vertical=False, nails=False, size=1024), shadow=SH), c="noline"); T.uv_box(o, 1.7)
ib("dd", 14, .06, .72, (1, YB - .01, .36), DAD, 0, .006); ib("dt", 14, .11, .07, (1, YB - .02, .74), TRI, .01, .007); ib("db", 14, .10, .13, (1, YB - .02, .055), TRI, .01, .007)
b_ = .085; lattice("wfr", [(WX - WW / 2 - b_, WX - WW / 2 + .012), (WX + WW / 2 - .012, WX + WW / 2 + b_)], [(WZ - WH / 2 - b_, WZ - WH / 2 + .012), (WZ + WH / 2 - .012, WZ + WH / 2 + b_)], YB - .07, YB + .20, TRI); ib("wsi", WW + .36, .22, .055, (WX, YB - .11, WZ - WH / 2 - b_ - .01), TRI, .012)
ir("crod", (WX - 1.06, YB - .20, 2.52), (WX + 1.06, YB - .20, 2.52), .022, GLD); [E_(f"crk{x}", (.042,) * 3, (WX + x * 1.08, YB - .20, 2.52), GLD, None, .007) for x in (-1, 1)]
CUR = mv("scurt", "#ffb52e", shade=(.76, .56, .62)); cloth("cu0", WX - 1.0, WX - .64, YB - .20, .98, 2.49, 3, .035, CUR); cloth("cu1", WX + .64, WX + 1.0, YB - .20, .98, 2.49, 3, .035, CUR)
# the same mountains as in the open, ten times smaller: the camera flies out into them
PC = V((WX, 4.8, 1.95)); pic("peaks", peaks_tex(), 4.8, 4.8 * 2000 / 3600, PC, d=.002)
def seasontex(k):
    """the same mountains with orange or with snowy hills"""
    q_ = tex("vc_pk0" + k, (1800, 1000), lambda d, S: peaks(d, S)); p = q_.replace('vc_pk0', 'vc_pk'); im = np.asarray(Image.open(q_).convert("RGB")).astype(float); r, g, b = im[..., 0], im[..., 1], im[..., 2]; m = ((g > r * 1.08) & (g > b * 1.02))[..., None]
    alt = np.stack([np.minimum(255, g * 1.30), g * .66, b * .42], -1) if k == "aut" else im * .22 + np.array([232, 240, 255]) * .78; sky = im * .80 + np.array([255, 214, 150]) * .20 if k == "aut" else im * .62 + np.array([214, 226, 246]) * .38; Image.fromarray(np.where(m, alt, sky).clip(0, 255).astype("uint8")).save(p); return p
SEAS = []
for i, k in enumerate(("aut", "win")):
    m = flatm("sea" + k, "#ffffff", 1., .5); N_ = m.node_tree.nodes; t_ = N_.new("ShaderNodeTexImage"); t_.image = bpy.data.images.load(seasontex(k), check_existing=True); m.node_tree.links.new(t_.outputs[0], next(n for n in N_ if n.bl_idname == "ShaderNodeEmission").inputs[0]); c = box("sea" + k, 4.8, .002, 4.8 * 2000 / 3600, (WX, 4.76 - .02 * i, 1.95), m, 0); uvplane(c); c.visible_shadow = False; SEAS.append((c, next(n for n in N_ if n.bl_idname == "ShaderNodeMixShader")))
FBX = ib("fbx", 1.24, .16, .13, (WX, YB + .30, WZ - WH / 2 + .02), WOODP, .01); puffball("fbg", [(WX - .54 + 1.08 * i / 11, YB + .28, WZ - WH / 2 + .10 + .02 * (i % 2), .075) for i in range(12)], BUSHM2, .008, 1.5, 14); [E_(f"fbf{i}", (.042, .036, .042), (WX - .50 + 1.0 * i / 9, YB + .215, WZ - WH / 2 + .145 + .025 * (i % 3)), mv("fbf" + str(i % 3), ("#ff4f6a", "#ffd23f", "#ffffff")[i % 3]), None, .006, seg=14, rings=10) for i in range(10)]
# calendar with pages that fly away
def cpage(k):
    def fn(d, S):
        w, h = S; bg, c = (("#ffe0ec", "#ff5a8a"), ("#fff0a8", "#ff9a2a"), ("#ffe0b0", "#d8562a"), ("#dcecff", "#4f8ae0"))[k]; d.rectangle((0, 0, w, h), fill="#fffaf0"); d.rectangle((0, 0, w, h * .56), fill=bg); d.rectangle((0, 0, w, h * .09), fill=c); X, Y = w / 2, h * .33
        if k == 0: [d.ellipse((X + 50 * math.cos(a) - 34, Y + 50 * math.sin(a) - 34, X + 50 * math.cos(a) + 34, Y + 50 * math.sin(a) + 34), fill=c) for a in (math.tau * i / 5 for i in range(5))]; d.ellipse((X - 26, Y - 26, X + 26, Y + 26), fill="#ffd23f")
        if k == 1: [d.line((X, Y, X + 96 * math.cos(a), Y + 96 * math.sin(a)), fill=c, width=13) for a in (math.tau * i / 10 for i in range(10))]; d.ellipse((X - 58, Y - 58, X + 58, Y + 58), fill="#ffc23a", outline=c, width=9)
        if k == 2: d.polygon([(X, Y - 90), (X + 30, Y - 36), (X + 84, Y - 42), (X + 54, Y + 14), (X + 70, Y + 62), (X, Y + 44), (X - 70, Y + 62), (X - 54, Y + 14), (X - 84, Y - 42), (X - 30, Y - 36)], fill=c); d.line((X, Y - 30, X, Y + 92), fill="#8a3a22", width=10)
        if k == 3: [(d.line((X - 88 * math.cos(a), Y - 88 * math.sin(a), X + 88 * math.cos(a), Y + 88 * math.sin(a)), fill=c, width=12)) for a in (math.pi * i / 3 for i in range(3))]; [d.ellipse((X + 88 * math.cos(a) - 14, Y + 88 * math.sin(a) - 14, X + 88 * math.cos(a) + 14, Y + 88 * math.sin(a) + 14), fill=c) for a in (math.pi * i / 3 for i in range(6))]
        for i in range(7):
            for j in range(4): d.rectangle((w * (.09 + .12 * i), h * (.62 + .085 * j), w * (.09 + .12 * i) + 24, h * (.62 + .085 * j) + 20), fill=c if (i + j * 3) % 9 == 4 else "#c9bfd0")
    return tex(f"sh_cal{k}", (330, 420), fn)
CX, CZ = .02, 1.72; ib("calb", .40, .03, .50, (CX, YB - .03, CZ), mv("calb", "#8a4630"), .01); PG0 = [pic(f"cal{k}", cpage(k), .33, .42, (CX, YB - .062 - .001 * k, CZ - .01), d=.012) for k in range(4)]; ic("calp", .02, .05, (CX, YB - .07, CZ + .215), GLD, X90, .005)
PGS = []
for i in range(9): o = box(f"pg{i}", .33, .008, .42, ZERO, bpy.data.materials["tbp_cal" + str(i % 4)], 0); uvplane(o); _hull(o, .007, taper=0); PGS.append(o)
# shelves, tool board, lamp, crate
SHW = mv("sshelf", "#c8703a"); ib("s1", 1.5, .26, .05, (-1.35, YB - .12, 1.50), SHW, .01); ib("s2", 1.5, .26, .05, (-1.35, YB - .12, 2.05), SHW, .01)
for i, (c, r, h) in enumerate((("#ff7a4a", .09, .15), ("#ffd23f", .08, .20), ("#8a5bd8", .10, .13), ("#ff7fae", .085, .18), ("#5ab85a", .09, .15))): lath(f"sp{i}", [(0, 0), (r, 0), (r, .022), (r * .62, .03), (r * .62, h - .03), (r, h - .022), (r, h), (0, h)], mv("spo" + c[1:], c), (-1.94 + .29 * i, YB - .13, 1.529), .008, None, 28)
for i, c in enumerate(("#e2466a", "#4f9ae8", "#ffc23a", "#3fae8a", "#8a5bd8", "#ff8a3c")): ib(f"bk{i}", .075, .18, .27 + .03 * (i % 3), (-1.95 + .085 * i, YB - .12, 2.079 + .135 + .015 * (i % 3)), mv("bko" + str(i), c), .008, .007)
E_("glo", (.15,) * 3, (-1.02, YB - .13, 2.29), mv("globe", "#4fa0e8", gloss=.4), None, .009); epatch("glo1", (-1.02, YB - .13, 2.29), (.15,) * 3, (-.4, -1, .3), .50, mv("globl", "#6cc04a"), None, .25); epatch("glo2", (-1.02, YB - .13, 2.29), (.15,) * 3, (.6, -1, -.4), .36, mv("globl", "#6cc04a"), None, .3); ic("glof", .07, .05, (-1.02, YB - .13, 2.10), GLD, None, .007)
ib("tbd", 1.35, .04, .82, (3.15, YB - .03, 1.62), mv("tbd", "#e0b070"), .012)
for i, (x, l, c) in enumerate(((2.66, .44, "#e2332f"), (2.90, .52, "#ffc23a"), (3.14, .40, "#3fae5a"), (3.38, .50, "#8a5bd8"), (3.62, .44, "#ff7a4a"))): ir(f"tla{i}", (x, YB - .10, 1.86 - l), (x, YB - .10, 1.86 - l + .20), .028, mv("tlh" + c[1:], c), .007); ir(f"tlb{i}", (x, YB - .10, 1.86 - l + .18), (x, YB - .10, 1.88), .013, STEEL2, .006)
ib("tlhm", .20, .07, .08, (2.90, YB - .10, 1.90), STEEL2, .012); ib("tlsq", .10, .03, .10, (3.38, YB - .10, 1.92), STEEL2, .008)
lampshade("lamp", 2.25, 1.0, 2.62, .30, "#e2453a", 2.); ib("crt", .62, .46, .46, (-1.75, 1.55, .23), mv("crate", "#d8954e"), .015); [ib(f"crs{z}", .66, .03, .07, (-1.75, 1.31, z), mv("crateb", "#a8622e"), .006) for z in (.10, .36)]; ROL = [ic(f"rol{i}", .07, .52, (-1.92 + .17 * i, 1.55, .62), mv("rol" + str(i), ("#ff7fae", "#ffe08a", "#7fd0e0")[i]), None, .008) for i in range(3)]
o = T.ell("rug", (1.45, .78, .020), (.35, -.35, .012), mv("srug", "#ff9a4a"), c="noline", seg=72, rings=10); _hull(o, .007, taper=0); o = T.ell("rug2", (1.12, .56, .022), (.35, -.35, .018), mv("srug2", "#ffe0a0"), c="noline", seg=72, rings=10)
# bench on the right
BXC, BYC, BZT = 2.12, .66, .74; ib("ben", 1.24, .60, .08, (BXC, BYC, BZT - .04), mv("tabt", "#d8803e", shade=(.68, .52, .66)), .02); [ir(f"bl{x}{y}", (BXC + x * .52, BYC + y * .22, BZT - .06), (BXC + x * .54, BYC + y * .24, -.06), .042, mv("tabl", "#a8582e"), .008) for x in (-1, 1) for y in (-1, 1)]; ib("bsh", 1.06, .44, .04, (BXC, BYC, .26), mv("tabl", "#a8582e"), .01)
ib("bbx", .40, .30, .20, (2.0, BYC, .375), mv("bbx", "#3fae8a"), .012); lath("coil", [(.07, 0), (.115, 0), (.115, .10), (.07, .10), (.07, 0)], mv("wire", "#ffd23c", gloss=.5), (2.52, .74, BZT + .004), .007, None, 30); ic("vice", .06, .12, (2.24, .80, BZT + .06), mv("vice", "#4a6ad8", gloss=.3), None, .008); lath("can", [(0, 0), (.06, 0), (.066, .15), (0, .15)], mv("can", "#e2466a"), (2.64, .50, BZT + .004), .007, None, 24); [ir(f"cn{i}", (2.64 + .02 * (i - 1), .50, BZT + .10), (2.64 + .055 * (i - 1), .50 + .01 * i, BZT + .26), .011, mv("cnp" + str(i), ("#ffc23a", "#3fae5a", "#4f9ae8")[i]), .005) for i in range(3)]
# stool
SX, SY, SZ = .12, 0., .52; o = lath("stl", [(0, SZ - .07), (.20, SZ - .07), (.225, SZ - .04), (.21, SZ), (0, SZ)], RED, (SX, SY, 0), .009, None, 40); [ir(f"stg{i}", (SX + .13 * math.cos(a), SY + .13 * math.sin(a), SZ - .05), (SX + .19 * math.cos(a), SY + .19 * math.sin(a), -.06), .024, WOODP, .008) for i, a in enumerate(D2(45 + 90 * k) for k in range(4))]; o = torus("str", .165, .015, (SX, SY, .20), (0, 0, 0), WOODP, c="noline", seg=36, rs=8); _hull(o, .006, taper=0)
# drawing board: hook, loop, bone and paw
I_ = "#33243a"
def draw(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff8e6"); [d.line((0, y, w, y), fill="#d4e6f2", width=2) for y in range(0, h, 48)]; [d.line((x, 0, x, h), fill="#d4e6f2", width=2) for x in range(0, w, 48)]
    def stroke(p, c, k=40): d.line(p, fill=I_, width=k + 18, joint="curve"); [d.ellipse((x - k / 2 - 9, y - k / 2 - 9, x + k / 2 + 9, y + k / 2 + 9), fill=I_) for x, y in (p[0], p[-1])]; d.line(p, fill=c, width=k, joint="curve"); [d.ellipse((x - k / 2, y - k / 2, x + k / 2, y + k / 2), fill=c) for x, y in (p[0], p[-1])]
    stroke([(190, 560), (190, 300)] + [(190 + 95 - 95 * math.cos(D2(a)), 300 - 110 * math.sin(D2(a))) for a in range(0, 226, 9)], "#ffb52e", 46); stroke([(520 - 105 * math.cos(math.pi * i / 24) * (1 + .4 * math.sin(math.pi * i / 24)), 560 - 370 * math.sin(math.pi * i / 24) ** .8) for i in range(25)], "#ff6aa4", 34)
    d.line((70, 610, 660, 610), fill=I_, width=12); d.line([(330, 690), (400, 690)], fill="#e2332f", width=16); d.polygon([(400, 660), (452, 690), (400, 720)], fill="#e2332f"); cx, cy = 200, 745
    for dx, dy, r in ((0, 14, 40), (-52, -22, 19), (-19, -48, 20), (19, -48, 20), (52, -22, 19)): d.ellipse((cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r), fill="#a8582c")
    d.line((525, 745, 625, 745), fill=I_, width=48); [d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=I_) for x in (515, 635) for y in (722, 768)]; [d.ellipse((x - 21, y - 21, x + 21, y + 21), fill="#ffffff") for x in (515, 635) for y in (722, 768)]; d.line((525, 745, 625, 745), fill="#ffffff", width=30)
BD = _em("board"); A(BD, box("bdb", .66, .035, .76, (0, 0, 1.18), WOODP, .012), .010); pic("bdp", tex("sh_draw", (720, 840), draw), .58, .68, (0, -.028, 1.18), BD, d=.012); A(BD, box("bdt", .60, .10, .03, (0, -.055, .79), WOODP, .006), .008)
tubes("bdl", [[V((x * .10, .035, 1.62)), V((x * .34, .02, -.06))] for x in (-1, 1)] + [[V((0, .05, 1.60)), V((0, .50, -.06))]], .020, WOODP, .008, BD); [A(BD, _cyl(f"bdk{x}", .018, .03, (x * .27, -.04, 1.50), RED, X90), .005) for x in (-1, 1)]
PTR = tubes("ptr", [[V((0, 0, 0)), V((0, 0, .25)), V((0, 0, .50))]], .011, mv("ptr", "#8a4630"), .006); q = E_("ptrt", (.019,) * 3, (0, 0, .505), RED, PTR, .005)
# panels, tool, bands
PH, PL = panel("ph", "hook", .27, .27, 4, 4, .03), panel("pl", "loop", .27, .27, 4, 4, .03)
AWL = _em("awl"); A(AWL, _cyl("awa", .020, .10, (0, 0, .13), RED), .006); A(AWL, _cyl("awb", .008, .10, (0, 0, .04), STEEL2), .004)
BL_, BT = .44, .024; SA, SB = Strip("bandA", BL_, .11, BT, HBASE, 40), Strip("bandB", BL_, .11, BT, LBASE, 40)
def teeth(nm, kind):
    P_ = []
    for j in range(3): y = -.036 + .036 * j; P_.append(hook_path((0, y, 0), .034, .0095, 0 if j % 2 else 180) if kind == "hook" else loop_path((0, y, 0), .030, .0085, 0))
    return tubes(nm, P_, .0034 if kind == "hook" else .0028, HOOKM if kind == "hook" else LOOPM, .0022, None, 7)
TA, TB = [teeth(f"ta{i}", "hook") for i in range(12)], [teeth(f"tb{i}", "loop") for i in range(12)]
for o in TA + TB: o.rotation_mode = "QUATERNION"
finish_uv(); sc.view_settings.exposure = .04
# ---------------- cast
GE = george("ge", glasses=False); BE = Beard(GE.ch); SP = Specs("spx"); DU = Pet("dogu", up=True); DS = Pet("dogt"); K1, K2 = coll1(), coll2(); ST = starset(8); LV = Leaves("lv", 12, .06); SNO = [T.ell(f"sno{i}", (.026,) * 3, ZERO, WHT, c="noline", seg=12, rings=8) for i in range(26)]
CONF = []
for i in range(34): o = box(f"cf{i}", .040, .006, .060, ZERO, mv("cf" + str(i % 6), ("#ff4f6a", "#ffd23f", "#4fa0e8", "#5ad87a", "#ff8a3c", "#b06af0")[i % 6]), 0); _hull(o, .0045, taper=0); CONF.append(o)
W1, W2, W3 = ClothWipe("cwt", trousers_tex()), ClothWipe("cwv", velvet_tex()), ClothWipe("cwc", coat_tex())
CAM = [(0, (.33, -2.85, 1.06), (.33, 0, .985), 38), (30, (.31, -2.66, 1.06), (.31, 0, .99), 38), (PULL, (.24, -2.50, 1.07), (.25, 0, 1.0), 38), (77, (-.24, -3.60, 1.16), (-.24, 0, .94), 42), (103, (-.08, -3.15, 1.20), (-.08, 0, .98), 42), (111, (.42, -2.45, 1.28), (.62, 1.6, 1.22), 42), (116, (1.18, .05, 1.38), (1.24, 3.2, 1.80), 41), (120, (WX, 3.0, 1.95 - .5133), (WX, 4.8, 1.95 - .5133 + .33), 40), (121, (WX, 3.7, 1.95 - .5133), (WX, 5.5, 1.95 - .5133 + .33), 40)]
CAM2 = [(691, (.70, -4.15, 1.25), (.72, .3, .95), 42), (720, (.78, -3.75, 1.22), (.78, .3, .95), 42), (742, (1.08, -2.35, 1.10), (1.10, .3, .97), 41), (772, (1.14, -2.20, 1.10), (1.13, .3, .97), 41), (790, (1.20, -2.45, 1.12), (1.22, .3, .95), 41), (803, (1.62, -3.95, 1.22), (1.64, .6, .98), 42), (830, (1.65, -3.75, 1.20), (1.66, .6, 1.0), 42), (846, (.74, -3.95, 1.25), (.74, .5, 1.02), 43), (866, (.74, -3.70, 1.22), (.74, .5, 1.02), 42), (888, (1.10, -1.70, 1.08), (1.12, .2, .96), 40), (902, (1.12, -1.18, 1.00), (1.12, .1, .93), 40), (912, (1.12, -2.35, 1.06), (1.12, .2, .98), 41), (929, (1.10, -4.45, 1.24), (1.10, .4, .98), 43), (953, (1.07, -4.75, 1.28), (1.08, .4, .98), 43)]
CAM3 = [(1291, (-.02, -3.0, 1.12), (-.04, 0, .97), 42), (1306, (.06, -2.80, 1.10), (.06, 0, .98), 41), (1325, (.33, -2.85, 1.06), (.33, 0, .985), 38)]
def aim(o, a, b): o.location = a; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (V(b) - V(a)).to_track_quat("Z", "Y")
def bandpath(h, sd, r=.05, n=40):
    """points from the hand: h straight to the middle, then a round bend down"""
    b = r * math.pi / 2; P_ = [V((0, 0, 0))]; q = BL_ / n
    for i in range(n): a = (i + .5) * q; t = (math.pi / 2) * clamp((a - h) / b); P_.append(P_[-1] + V((-sd * math.cos(t), 0, -math.sin(t))) * q)
    return P_
def dogwear(f, g):
    """the dog in coat and glasses; g = frame counted so that 1324 runs into 0"""
    w = math.sin(g * .2); hd = V((SX - .16, -.10, SZ + .20)); tipB = BD.matrix_world @ V((-.12 + .22 * fade(g, 24, 32), -.05, 1.20 + .10 * math.sin(g * .35) * (g < 44)))
    up = fade(g, DOGW - 6, DOGW) * (1 - fade(g, 92, 99)); got = fade(g, -22, -12); grip = V((SX + .27, -.16, SZ + .33 + .008 * w)).lerp(V((SX + .22, -.12, SZ + .60)), up); rest = BD.matrix_world @ V((-.16, -.075, .825)); sad = fade(g, 96, 102)
    grip = grip.lerp(V((SX + .20, -.14, SZ + .14)), sad); pt = tipB.lerp(grip + V((.10, -.04, .5)), up).lerp(grip + V((.34, -.02, .30)), sad); a = V(rest).lerp(grip, got) if got > 0 else V(rest); tp = (V(rest) + V((.5, 0, .0))).lerp(pt, got); aim(PTR, a - (tp - a).normalized() * .05, tp)
    arm = grip if got > .98 else V((SX + .17, -.10, SZ + .20)).lerp(V(rest), bump(g, -17, 9)).lerp(a, fade(g, -17, -12)) ; hx = lerp(0, -.28, fade(g, -26, -20)) * (1 - fade(g, -12, -6)); t = .5 * bump(g, 16, 14) + .4 * bump(g, 30, 9)
    DU.pose(f, SX, SY, SZ, 0, "up", arms=(arm, hd.lerp(V((SX - .20, -.16, SZ + .60)), 0)), hy=.30 * t + hx - .35 * fade(g, 74, 84) * (1 - fade(g, 108, 116)), nod=-.16 * up * (1 - sad) + .20 * sad - .03 * w, tilt=.06 * w * (1 - up), brow="proud" if g < 84 else "up" if g < 98 else "sad", mouth="open" if DOGW - 2 < g < 70 else "smile" if g < 90 else "sad", eye="happy" if DOGW - 1 < g < 60 else "open", ear=.45 * damp(g - DOGW, 9, .55) + .25 * up * (1 - sad), wide=1.06 + .1 * fade(g, 88, 94), look=(.8 * t - .8 * fade(g, 76, 84) * (1 - fade(g, 100, 106)), .1), wag=1 - sad, wagv=.75, hop=.05 * bump(g, DOGW + 1, 5), nb=g < 8 or DOGW - 4 < g < 66)
def anim(f):
    reset(ST); LV.reset(); [show(o, 0) for o in CONF + SNO + PGS]; w = math.sin(f * .2); opening, build, end = f <= 120, C0 <= f <= C1, f >= C2; tagv(DU.root, opening or end); tagv(DS.root, build); hide(PTR, build); [hide(q, build) for q in PTR.children]
    [tagv(e, build) for e in (PH, PL, AWL)]; [hide(s_.o, True) for b in (SA, SB) for s_ in (b.a, b.b)]; [tagv(o, False) for o in TA + TB]
    BD.location, BD.rotation_euler = ((.70, .42, 0), (0, 0, -.18)) if not build else ((-1.0, .95, 0), (0, 0, .25)); bpy.context.view_layer.update(); BE.grow(0); [hide(c, True) for c, _ in SEAS]; [hide(o, k != 0) for k, o in enumerate(PG0)]
    if opening or end:
        g = f if opening else f - N; dogwear(f, g); burst(ST, f, DOGW, (SX, -.05, SZ + .55), .42, .62, .075, 16); K1.hide(); K2.hide(); MP = Specs.m_pet(DU)
        if opening:
            xw = clamp((f - 78) / 13); xw = .5 * xw + .5 * ss(xw); x = lerp(-.78, -.40, xw); d = x + .78; GE.at(x, .02, 40); h0 = MP.to_translation() + V((-.115, -.01, -.03)); r1, bk = fade(f, 87, TAKE), fade(f, TAKE + 1, PUT); tap = .05 * max(0, math.sin(f * .55)) * (f < 78)
            rest = V((x - .02, -.21, .74)); c0 = V((x + .10, -.20, .78)); u = fade(f, 80, 87)
            armR_ = V((x + .02, -.23, .79)).lerp(V((x - .16, -.12, .60)), u); m = 1 - ss(abs(f - 84.5) / 6.5 - .35) if 78 < f < 91 else 0
            GE.pose(f, "skeptical" if f < 88 else "bs_huh" if f < PUT - 2 else "smug", armL=c0.lerp(h0, r1), armR=armR_, legs=((.085, 0, tap), (-.085, 0, 0)) if f < 78 else ((.085, -.10 * bump(f, 82, 4), .06 * bump(f, 82, 4)), (-.085, -.08 * bump(f, 88, 4), .05 * bump(f, 88, 4))), head_yaw=.10 + .10 * r1 * (1 - bk), head_tilt=.05 * math.sin(f * .28) * (f < 88), lean=.12 * r1 * (1 - bk), nb=f > 86)
            if f <= TAKE: SP.put(MP)
            else:
                MC = Specs.m_char(GE); k = bk; M = mblend(MP, MC, k); M.translation += V((0, -.10 * math.sin(math.pi * k), .03 * math.sin(math.pi * k))); SP.put(M); q = M.to_translation() + (V((-.115, -.01, -.03)).lerp(V((.02, -.05, -.075)), k)); GE.pose(f, "bs_huh" if f < PUT - 3 else "smug", armL=q if f < PUT + 1 else q.lerp(V((GE.x + .16, -.16, .62)), fade(f, PUT + 1, PUT + 7)), armR=armR_, head_yaw=.10 + .10 * (1 - k), lean=.12 * (1 - k), nb=True)
                if f >= PUT: SP.put(Specs.m_char(GE))
        else:
            r1 = fade(f, 1298, 1304); of = fade(f, 1305, 1309); bk = fade(f, 1308, 1319); x = lerp(-.40, -.86, bk); GE.at(x, .02, 40 - 8 * bk); d = bk * .46; HO = Matrix.Translation(V((SX - .20, -.34, SZ + .50))) @ Matrix.Rotation(.35, 4, "Z"); M = mblend(HO, MP, r1); SP.put(M); t = M.to_translation(); a, b = t + V((-.13, -.01, -.02)), t + V((-.06, -.05, -.075))
            GE.pose(f, "rm_adore" if f < 1306 else "smile", armL=b.lerp(V((x + .20, -.16, .62)), of), armR=a.lerp(V((x - .16, -.12, .60)), of), lean=.12 * (1 - of), legs=((.085, .12 * bump(f, 1311, 3), .05 * bump(f, 1311, 3)), (-.085, .12 * bump(f, 1315, 3), .05 * bump(f, 1315, 3))), head_yaw=.10, nb=True)
        glide(f, CAM if opening else CAM3, 0, 6, (SX, -.2, 1.05) if f < 108 or end else (WX, 4.6, 1.9)); W1.set(0); W2.set(0); W3.set((f - 1284.5) / 14 if end else 0, 0); return
    # ================ the building years
    GX, GY = 1.12, .34; ra = f - RIP; tl = fade(f, YRS, YRS + 6) * (1 - fade(f, THEN - 6, THEN + 2)); front = fade(f, 728, 737) - fade(f, YRS - 2, YRS + 4) + fade(f, THEN - 4, THEN + 4); yaw = lerp(52, 0, front); BE.grow(ss((f - YRS - 1) / (THEN - YRS)) if f < THEN else 1)
    jump = .20 * abs(math.sin((f - WORK) / 9 * math.pi)) * (f >= WORK) * (.6 if f > WORK + 18 else 1); GE.at(GX, GY, yaw, jump); wk = 1 - front; hit = abs(math.sin(f * (.42 if f < 760 else .55)))
    P0 = V((1.62, .50, BZT + .020)); hl, hr = V((1.60, .34, BZT + .05)), V((1.47, .40, BZT + .10 + .15 * hit)); ang = Euler((-math.pi / 2, 0, .15)); zero = Euler((0, 0, 0))
    # ---- the two panels
    up1, up2 = fade(f, HK - 11, HK - 1), fade(f, LP - 11, LP - 1); pr = fade(f, PRESS - 6, PRESS); of = clamp((f - DROP) / 11); sh = .012 * math.sin(f * 1.7) * bump(f, 792, 3); HP, LP_ = V((GX - .25, GY - .32, .88)), V((GX + .25, GY - .32, .88)); PH.rotation_mode = PL.rotation_mode = "XYZ"
    p1 = P0.lerp(HP + V((0, -.02 * w, .015 * w)), up1); p1 = p1.lerp(V((GX - .047, GY - .34, .88)), pr); PH.location = p1 + V((sh, 0, 0)); PH.rotation_euler = (ang.x * (1 - up1), 0, .15 * (1 - up1) + (math.pi / 2 - .35) * pr + .10 * math.sin(f * .16) * up1 * (1 - pr))
    p2 = V((1.95, .52, BZT + .020)).lerp(LP_ + V((0, -.02 * w, -.015 * w)), up2); p2 = p2.lerp(V((GX + .047, GY - .34, .88)), pr); PL.rotation_euler = (ang.x * (1 - up2), 0, -(math.pi / 2 - .35) * pr - .10 * math.sin(f * .16) * up2 * (1 - pr)); PL.location = p2 + V((sh, 0, 0))
    n = f - DROP
    if n > 0:
        def drop(p, vx, r0, i): z = p.z - .0125 * n * n / 2 * .8; t = math.sqrt(max(0, (p.z - .03) * 2 / .010)); m = min(n, t); bz = .10 * abs(math.sin((n - t) / 7 * math.pi)) * math.exp(-(n - t) / 6) if n > t else 0; return V((p.x + vx * m, p.y - .012 * m, max(.034, p.z - .010 * m * m / 2) + bz)), lerp(0, -math.pi / 2, min(1, n / t))
        q, r_ = drop(p1, -.012, 0, 0); PH.location = q; PH.rotation_euler = (r_, 0, (math.pi / 2 - .35) * (1 - min(1, n / 12)) + .3); q, r_ = drop(p2, .012, 0, 1); PL.location = q; PL.rotation_euler = (r_, 0, -(math.pi / 2 - .35) * (1 - min(1, n / 12)) - .2)
    if f > 852: PH.location, PH.rotation_euler, PL.location, PL.rotation_euler = P0, (ang.x, 0, .15), V((1.98, .52, BZT + .020)), (ang.x, 0, -.1)
    if YRS + 4 < f <= 852: k = 0; tagv(PH, f > 846); tagv(PL, f > 846); PH.location, PH.rotation_euler, PL.location, PL.rotation_euler = P0, (ang.x, 0, .15), V((1.98, .52, BZT + .020)), (ang.x, 0, -.1)
    # ---- George's face and hands
    hang = (V((GX + .17, GY - .10, .56)), V((GX - .17, GY - .10, .56))); gl = PH.location + V((-.02, .03, -.10)) ; bandon = f >= THEN + 1
    if f < HK - 11: aL, aR, ex = hl, hr, "bs_huh" if f < 712 else "tn_glad"
    elif f < YRS:
        aR = hr.lerp(PH.location + V((-.045, .055, -.06)), up1) if n <= 0 else (p1 + V((-.045, .055, -.06))).lerp(hang[1], fade(n, 2, 12)); aL = hl.lerp(PL.location + V((.045, .055, -.06)), up2) if n <= 0 else (p2 + V((.045, .055, -.06))).lerp(hang[0], fade(n, 2, 12)); aL = hl.lerp(V((GX + .18, GY - .16, .66)), up1 * (1 - up2)).lerp(aL, up2) if n <= 0 else aL
        ex = "tn_glad" if f < LP else "dl_joy" if f < PRESS - 5 else "ck_strain" if n < 1 else "shock" if n < 12 else "worried" if f < 816 else "pained"
    else: aL, aR = hang[0].lerp(hl, fade(f, YRS, YRS + 5)), hang[1].lerp(hr, fade(f, YRS, YRS + 5)); ex = "tn_cross" if f < 848 else "bored" if f < 858 else "ck_strain"
    # ---- the two bands: pressed together, then torn apart from the top to the bottom
    if bandon:
        tk = fade(f, THEN - 1, THEN + 9); zH = lerp(.86, .98, tk) + .10 * fade(f, WORK - 5, WORK + 2) * 0; s = lerp(.09, .13, fade(f, 884, RIP - 1)) + (BL_ - .12) * clamp(ra / 7) ** .8 * (ra > 0) if ra > 0 else lerp(.09, .13, fade(f, 884, RIP - 1)); s += .010 * math.sin(f * 1.9) * fade(f, 886, 896) * (ra <= 0); bnd = .05 * math.pi / 2; h = max(.012, s - bnd); fre = ra > 7
        drp = fade(ra, 8, 17); h = lerp(BL_ - bnd * .9, .012, drp) if fre else h; wv = .10 * damp(ra - 10, 9, .7) if fre else 0
        for sd, B, T_, kind in ((1, SA, TA, 0), (-1, SB, TB, 1)):
            P_ = bandpath(h, sd); ex_ = P_[-1].x; hx = sd * (BT / 2 + .013) - ex_
            if fre: hx = sd * (BT / 2 + .013) - bandpath(BL_ - bnd * .9, sd)[-1].x; hx = lerp(hx, sd * .36, fade(ra, 7, 15)); 
            Z = zH + (.0 if not fre else .10 * fade(ra, 8, 18) + .28 * fade(f, WORK - 4, WORK + 4) + .03 * math.sin(f * .7) * (f > WORK)); pk = fade(f, THEN + 1, THEN + 10); H = V((GX + .30 * math.sin(math.pi * pk), .58 * (1 - pk), .09 * (1 - pk))) - V((GX, 0, 0)) + V((GX + hx, GY - .34 + .12 * fade(f, WORK - 4, WORK + 4) + (0 if tk == 1 else 0), Z + jump)); PT = [H + p + V((wv * sd * (i / 40) ** 2, 0, 0)) + V((.04 * math.sin(f * .7 + i * .12) * (i / 40) ** 2 * (f > WORK), 0, 0)) for i, p in enumerate(P_)]; [hide(s_.o, False) for s_ in (B.a, B.b)]; B.set(PT, V((0, 1, 0)))
            for i, o in enumerate(T_):
                j = 3 + i * 3; j = min(j, 39); nn = V(B.N[j]); dd = V(B.D[j]); inn = nn if nn.dot(V((-sd * 1.0, 0, -.6 if abs(dd.x) > .7 else 0))) > 0 else -nn; tagv(o, True); X_ = dd; Y_ = inn.cross(X_); o.location = V(B.P[j]) + inn * (BT / 2 - .003) + dd * (0.012 if kind else -.004); o.rotation_quaternion = Matrix((X_, Y_, inn)).transposed().to_quaternion()
            if sd > 0: aL = aL.lerp(H + V((.014, .0, .0)), fade(f, THEN - 3, THEN + 4)) if f < THEN + 4 else H + V((.014, 0, 0))
            else: aR = aR.lerp(H + V((-.014, .0, .0)), fade(f, THEN - 3, THEN + 4)) if f < THEN + 4 else H + V((-.014, 0, 0))
        ex = "nervous" if f < 886 else "ck_strain" if f < RIP + 3 else "shock" if f < WORK - 8 else "gr_awe" if f < WORK else "laugh" if f < 942 else "dl_joy"
        for i, o in enumerate(CONF[:12]):               # fluff that jumps out of the tear
            t = ra - i * .5; a = 1.2 + 4 * ((i * .618) % 1)
            if 0 < t < 14: o.location = (GX + .03 * math.cos(a) * t, GY - .40 - .012 * t, zH - .06 - .30 * clamp(i / 12) + .012 * t * math.sin(a) - .001 * t * t); o.rotation_euler = (t * .4, t * .3, i); show(o, .45 * math.sin(math.pi * t / 14))
    PZ = tl * .0; sadn = fade(f, 797, 806) * (1 - fade(f, YRS, YRS + 4)); hh = fade(f, 884, 894) * (1 - fade(f, RIP, RIP + 4)); GE.pose(f, ex, armL=aL, armR=aR, head_nod=.16 * wk + .20 * sadn + .22 * hh * 0 + .05 * hit * wk - .10 * (f > WORK), head_tilt=.03 * w + .05 * math.sin(f * 2.1) * hh, lean=.10 * wk + .04 * sadn, nb=f > 880, look=-1 if 803 < f < 812 else 1 if f < YRS and f > 799 else 0, legs=((.085 + .03 * jump, 0, jump * .4), (-.085, .0, jump * .2)) if f > WORK else ()) if f > WORK else GE.pose(f, ex, armL=aL, armR=aR, head_nod=.16 * wk + .16 * sadn + .05 * hit * wk, head_tilt=.03 * w + .04 * math.sin(f * 2.1) * hh, lean=.10 * wk + .04 * sadn, nb=f > 880, look=1 if 799 < f < YRS else 0)
    SP.put(Specs.m_char(GE)); hd = GE.ch.hand_world("R"); tagv(AWL, wk > .5); AWL.location = hd + V((.03, -.02, -.10)); AWL.rotation_euler = (.25, .35, 0)
    burst(ST, f, HK, (GX - .36, GY - .40, .74), .16, .23, .042, 13); burst(ST, f, LP, (GX + .36, GY - .40, .74), .16, .23, .042, 13); burst(ST, f, WORK, (GX, GY + .5, 1.80), .40, .75, .085, 18)
    # ---- the dog: watches, sleeps, wakes, sleeps, is startled, jumps for joy
    slp = max(fade(f, 840, 845) * (1 - fade(f, 850, 853)), fade(f, 858, 863) * (1 - fade(f, 880, 886))); joy = f >= WORK; DS.pose(f, SX, SY + .02, SZ, 28 if not joy else 16, "sit", eye="sleep" if slp > .55 else "happy" if joy and f % 18 > 8 and False else "open", hy=.35 * (1 - slp) + (0 if joy else .0), nod=.10 + .42 * slp + .05 * hit * wk * (1 - slp) - .10 * joy, tilt=.16 * bump(f, 758, 12) - .16 * bump(f, 783, 10) + .20 * slp, look=(.6, -.1), mouth="open" if joy or 745 < f < 790 else "sad" if 803 < f < YRS else "smile", brow="up" if 740 < f < 796 or 850 <= f < 858 or f > 886 else "sad" if 799 < f < YRS else None, wide=1.12 if f > 886 or 850 < f < 858 else 1, ear=.5 * damp(ra, 8, .6) + .3 * bump(f, 852, 4), hop=.14 * abs(math.sin((f - WORK - 4) / 8 * math.pi)) * (f > WORK + 4), dh=-.05 * slp, wag=1 - slp, pant=joy, wagv=1.)
    # ---- the colleagues behind the bench
    for a, x1, t0, ex1, k in ((K1, 1.92, 786, "laugh", 1), (K2, 2.42, 783, "dl_joy", -1)):
        if f < 780 or 852 < f < 914: a.hide(); continue
        if f < 880: go = fade(f, 838, 851); ar = clamp((f - t0) / 13); x = lerp(3.7 if k > 0 else 4.2, x1, 1 - (1 - ar) ** 1.6) + 2.0 * go; mv_ = 1 if ar < 1 or go > 0 else 0; ha = .5 + .5 * math.sin(f * .85 + k); L_ = ar >= 1 and go == 0; yw = lerp(-70, -18, fade(f, t0 + 9, t0 + 15)) if go == 0 else lerp(-18, 75, fade(f, 836, 841))
        else: ar = clamp((f - 916 - 3 * (k < 0)) / 12); x = lerp(3.7 if k > 0 else 4.2, x1 - (.12 if k > 0 else .20), 1 - (1 - ar) ** 1.6); go = 0; mv_ = 1 if ar < 1 else 0; ha = 0; yw = lerp(-70, -24, fade(f, 926, 932)); L_ = False
        dst = abs(x - 4); laughing = 797 < f < 880; bl, br = V((x + .05, 1.35 - .19, .70 + .02 * ha)), V((x - .05, 1.35 - .20, .76 + .02 * ha)); m = fade(f, 795, 800) if f < 880 else 0
        kw = dict(expr=ex1 if laughing else "gr_awe" if f < 880 and f < 797 else "pt_ooh", head_nod=(-.22 * ha) * m, lean=(.16 * ha - .04) * m, head_tilt=.07 * math.sin(f * .43 + k) * m, nb=True)
        if laughing and go == 0: kw.update(armL=bl.lerp(bl, 1), armR=br if k > 0 else br.lerp(V((x - .34, 1.05, .98 + .02 * ha)), bump(f, 815, 14)))
        if f > 880 and ar >= 1: kw.update(armL=V((x + .20, 1.12, 1.06)), armR=V((x - .20, 1.12, 1.06)))
        walk(a, f, x, 1.35, yw, dst, mv_, .33, **kw)
    # ---- the years: pages fly off, the seasons run past the window
    for i, o in enumerate(PGS):
        t = f - (YRS - 1 + i * 3.7)
        if 0 < t < 24: r = random.Random(i); u = t / 24; o.location = V((CX, YB - .10, CZ)).lerp(V((CX - .55 + r.uniform(-.5, .9), -1.6, .55 + r.uniform(-.2, .7))), u) + V((.16 * math.sin(t * .35 + i), 0, .35 * math.sin(math.pi * u))); o.rotation_euler = (1.2 * u + .5 * math.sin(t * .3), .4 * math.sin(t * .27 + i), .6 * u * (-1) ** i); show(o, min(1, (1 - u) * 5))
    kc = 0 if f < YRS else int((f - YRS + 1) / 3.7 + 1) % 4 if f < YRS + 34 else 2; [hide(o, k != kc) for k, o in enumerate(PG0)]
    if YRS < f < THEN + 14:
        q = (clamp((f - YRS) / 36) * 6) % 3; env = 1 - fade(f, THEN, THEN + 8); wa = (ss(q) if q < 1 else 1.) * (q < 2) + (1 - ss(q - 2)) * 0; ww = (ss(q - 1) if q < 2 else 1 - ss(q - 2)) * (q >= 1); wa = ss(q) if q < 1 else 1. if q < 2 else 0.; wa *= env; ww *= env
        for (c, mx), v in zip(SEAS, (wa, ww)): mx.inputs[0].default_value = v; hide(c, v < .004)
        sn, au = env * bump(q, 2, .9), env * bump(q, 1, .9); [setattr(o, "location", (WX - .7 + (i * .377) % 1.4 + .03 * math.sin(f * .2 + i), 2.75 + .1 * (i % 4), 2.45 - ((f * .035 + i * .173) % 1.5))) or show(o, sn) for i, o in enumerate(SNO)]
        [setattr(o, "location", (WX - .7 + (i * .477) % 1.4 + .06 * math.sin(f * .2 + i), 2.7 + .1 * (i % 4), 2.45 - ((f * .04 + i * .213) % 1.5))) or setattr(o, "rotation_euler", (1.2 + f * .1, i, f * .13 + i)) or show(o, au) for i, o in enumerate(LV.o)]
    for i, o in enumerate(CONF):
        t = f - WORK - (i % 5)
        if t > 0: r = random.Random(i * 3 + 1); x0 = GX + r.uniform(-1.0, 1.1); vz = r.uniform(.05, .10); z = 1.5 + vz * t - .0028 * t * t; o.location = (x0 + r.uniform(-.012, .012) * t, 1.62 + .07 * (i % 4), max(.02, z)); o.rotation_euler = (t * .3 + i, t * .23, i); show(o, min(1, t / 3))
    glide(f, CAM2, 0, 6, (GX, GY - .2, .95)); W1.set((f - 683.5) / 14, 90); W2.set((f - 945.5) / 14, 180); W3.set(0)
KICKS += [(DOGW, .35), (PRESS, .4), (RIP + 2, .8), (WORK, .6)]
if __name__ == "__main__": run2(anim)
