# The kitchen at home. 259-502 "They came home covered in burrs! Those prickly little balls that stick to EVERYTHING. Normal people say, ugh. George got a microscope! And he saw..."
import os; os.environ["BLIGHT"] = "home"
from vkit import *; from vkit import _em, _hull, _cyl, _solid
F0, F1 = 259, 502; BANG, IN1, STUCK, SHAKE, HITH, HITC, HITS, HITN, UGH, SETD = 265, 293, 347, 361, 376, 382, 388, 392, 437, 471
# ---------------- set: long room, door on the left, table on the right
YB = 2.2; WL = T.toon("ho_wall", "#ffffff", tex=tex("ho_wallp", (768, 768), lambda d, S: wallpaint(d, S, "#f7b23c", "#fbc050", "#ffe08a", 6)), shadow=SH); DAD = mv("hdado", "#2f9c98", shade=(.60, .56, .80)); TRI = mv("htrim", "#fff2d4", shade=(.80, .74, .86))
def wallbox(nm, x0, x1, z0, z1): o = T.box(nm, (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, YB + .08, (z0 + z1) / 2), WL, c="noline"); T.uv_box(o, 1.5)
DX = .62; wallbox("wa", -6, -DX, 0, 4.6); wallbox("wb", DX, 10, 0, 4.6); wallbox("wc", -DX, DX, 2.02, 4.6)
o = T.box("floor", (16, 7.6, .1), (2, -1.6, -.05), T.toon("ho_floor", "#ffffff", tex=P.planks("ho_floorp", "#b56e3e", "#6a3828", 6, vertical=False, nails=False, size=1024), shadow=SH), c="noline"); T.uv_box(o, 1.7)
for i, (a, b) in enumerate(((-6, -DX - .10), (DX + .10, 10))): ib(f"dd{i}", b - a, .06, .80, ((a + b) / 2, YB - .01, .40), DAD, 0, .006); ib(f"dt{i}", b - a, .11, .07, ((a + b) / 2, YB - .02, .82), TRI, .01, .007); ib(f"db{i}", b - a, .10, .13, ((a + b) / 2, YB - .02, .055), TRI, .01, .007)
def arch(nm, x0, x1, h, t, y0, y1, m):
    """door frame, one solid"""
    bm = bmesh.new(); pr = [(x0 - t, -.05), (x0, -.05), (x0, h), (x1, h), (x1, -.05), (x1 + t, -.05), (x1 + t, h + t), (x0 - t, h + t)]; a = [bm.verts.new((x, y0, z)) for x, z in pr]; b = [bm.verts.new((x, y1, z)) for x, z in pr]
    for q, fl in ((a, 1), (b, -1)): [bm.faces.new([q[i] for i in L][::fl]) for L in ((0, 1, 2, 7), (2, 3, 6, 7), (3, 4, 5, 6))]
    [bm.faces.new((a[i], b[i], b[(i + 1) % 8], a[(i + 1) % 8])) for i in range(8)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(nm, bm, m, "noline", smooth=False); _hull(o, .009, taper=0); return o
arch("dframe", -DX + .02, DX - .02, 2.0, .13, YB - .11, YB + .20, TRI)
def outside(d, S):
    w, h = S; gradient(d, S, "#4aa0f0", "#a8dcfa", "#e2f5ff"); d.polygon([(0, h * .62), (w * .18, h * .30), (w * .36, h * .56), (w * .60, h * .20), (w, h * .60), (w, h), (0, h)], fill="#7f9cd8"); d.polygon([(w * .60, h * .20), (w * .50, h * .33), (w * .57, h * .31), (w * .63, h * .36), (w * .70, h * .30)], fill="#ffffff"); d.polygon([(w * .18, h * .30), (w * .11, h * .41), (w * .18, h * .38), (w * .25, h * .41)], fill="#ffffff")
    d.ellipse((-w * .3, h * .56, w * .8, h * 1.3), fill="#5cb84c"); d.ellipse((w * .3, h * .60, w * 1.4, h * 1.4), fill="#74c84c")
pic("out", tex("ho_out", (900, 900), outside), 5.4, 5.4, (0, 5.4, 1.5), d=.02); o = T.box("outg", (5, 3.0, .1), (0, 3.90, -.056), T.toon("ho_og", "#ffffff", tex=tex("al_mead", (1024, 1024), meadow), shadow=(.5, .56, .78)), c="noline"); T.uv_box(o, 2.)
LEAF = _em("leaf"); LEAF.location = (-DX + .045, YB - .06, 0); dm = T.toon("ho_door", "#ffffff", tex=P.planks("ho_doorp", "#3f9e5a", "#2a6a48", 5, nails=False, knots=False, size=512), shadow=SH); o = box("lfb", 1.12, .07, 1.93, (.575, 0, 1.0), dm, .012); T.uv_box(o, 1.1); A(LEAF, o, .009)
for z in (.38, 1.62): A(LEAF, box(f"lfs{z}", .98, .03, .12, (.575, -.045, z), mv("dstr", "#2f8a4c"), .008), .006)
E_("lfk", (.036, .036, .036), (1.02, -.085, 1.0), GLD, LEAF, .006)
o = T.ell("mat", (.62, .34, .022), (0, 1.35, .016), mv("rmat", "#d8485a"), c="noline", seg=40, rings=10); _hull(o, .007, taper=0)
rug = lathe("rug", [(0, .022), (.62, .022), (.82, .022), (1.0, .022), (1.02, .008), (0, .008)], mv("ru0", "#ff7f5a"), "noline", 64); rug.data.materials.append(mv("ru1", "#fff0cf")); rug.data.materials.append(mv("ru2", "#3f78d0")); rug.scale = (1.35, .62, 1); rug.location = (.1, -.10, 0); _hull(rug, .006, taper=0)
for p in rug.data.polygons: r_ = math.hypot(p.center.x, p.center.y); p.material_index = 0 if r_ < .6 else 1 if r_ < .82 else 2
# left of the door: dresser with plates
ib("ds", 1.3, .42, .86, (-1.75, 1.92, .43), mv("drw", "#c8703a"), .015); ib("dsT", 1.42, .50, .06, (-1.75, 1.90, .89), mv("drt", "#8a4630"), .012)
for x in (-2.05, -1.45): ib(f"dsd{x}", .50, .04, .56, (x, 1.705, .44), mv("drd", "#e08a4c"), .012); ic(f"dsk{x}", .026, .04, (x + (.17 if x < -1.8 else -.17), 1.67, .48), GLD, X90, .005)
ib("shl", 1.36, .24, .05, (-1.75, 2.06, 1.42), mv("drt", "#8a4630"), .01)
for i, c in enumerate(("#4fa0e8", "#ff7f8a", "#fff3dc")): o = lath(f"pl{i}", [(0, 0), (.10, .0), (.155, .028), (.15, .034), (.09, .010), (0, .010)], mv("pl" + c[1:], c, gloss=.4), (-2.17 + .42 * i, 2.09, 1.61), .007, None, 36); o.rotation_euler = (math.pi / 2 - .16, 0, 0)
JF = (0, 1.3, 2.5, 3.6, 5.0); lath("jug", [(0, 0), (.10, 0), (.14, .10), (.12, .22), (.07, .30), (.09, .34), (.075, .34), (0, .30)], mv("jug", "#4f78d8", gloss=.4), (-1.95, 1.88, .915), .008); tubes("jugf", [[V((-1.95, 1.88, 1.2)), V((-1.95 + .09 * math.cos(a), 1.86 + .03 * math.sin(a), 1.44 + .05 * math.sin(a * 2)))] for a in JF], .009, mv("stalk", "#3f9a3c"), .004)
for i, a in enumerate(JF): E_(f"jf{i}", (.050, .040, .050), (-1.95 + .09 * math.cos(a), 1.85 + .03 * math.sin(a), 1.45 + .05 * math.sin(a * 2)), mv("jfl" + str(i % 2), ("#ff5a7a", "#ffffff")[i % 2]), None, .007, seg=16, rings=10)
# hat pegs with a hat and a scarf
ib("peg", 1.0, .06, .10, (1.45, YB - .04, 1.62), mv("drw", "#c8703a"), .01)
for i in range(3): ir(f"pgr{i}", (1.12 + .33 * i, YB - .07, 1.61), (1.12 + .33 * i, YB - .20, 1.65), .018, GLD)
HAT = _em("hatE"); HAT.location = (1.12, YB - .28, 1.60); HAT.rotation_euler = (1.15, 0, 0); lath("hat", [(0, .16), (.09, .155), (.135, .10), (.140, .02), (.235, .0), (.230, -.014), (.10, -.014), (0, .02)], mv("hatb", "#7a4fc0"), ZERO, .009, HAT, 40); lath("hatr", [(.142, .055), (.148, .050), (.150, .022), (.143, .018)], mv("hatr", "#ffd23f"), ZERO, 0, HAT, 40)
sw = Strip("scarf", 1, .13, .025, mv("scar", "#e8453a"), 24); sw.set([V((1.78 + .025 * math.sin(u * 5), YB - .15 - .03 * u, 1.72 - .80 * u)) for u in (i / 24 for i in range(25))], V((1, 0, 0)))
# window with curtains
window("wi", 2.95, 1.75, 1.05, 1.15, YB, tex("ho_out", (900, 900), outside), TRI, 1.05, 1, 1); ir("crod", (2.06, YB - .29, 2.50), (3.84, YB - .29, 2.50), .022, GLD); [E_(f"crk{x}", (.042,) * 3, (x, YB - .29, 2.50), GLD, None, .007) for x in (2.04, 3.86)]
CUR = mv("curt", "#ef4b4b", shade=(.70, .50, .68)); cloth("cu0", 2.10, 2.52, YB - .29, 1.00, 2.47, 4, .035, CUR); cloth("cu1", 3.40, 3.82, YB - .29, 1.00, 2.47, 4, .035, CUR)
for i in range(3): lath(f"wp{i}", [(0, 0), (.055, 0), (.075, .10), (.082, .10), (.082, .125), (0, .12)], mv("wpot" + str(i % 2), ("#ff7a4a", "#3f9ad8")[i % 2]), (2.68 + .27 * i, YB - .12, 1.115), .007, None, 24); o = puffball(f"wpl{i}", [(0, 0, .19, .075), (.05, 0, .16, .05), (-.05, 0, .16, .05)], BUSHM2, .007, 1.5, 14); o.location = (2.68 + .27 * i, YB - .12, 1.10)
# stove of green tiles, washing line with socks
TIL = T.toon("ho_til", "#ffffff", tex=P.tiles("ho_tilp", "#3fae8a", "#2a7a68", 5, jit=5, seed=3), shadow=SH); o = box("sto", .80, .62, 1.28, (4.45, 1.88, .62), TIL, .02); T.uv_box(o, 1.0); _hull(o, .010, taper=0); ib("stoT", .92, .74, .08, (4.45, 1.86, 1.30), TRI, .02); ib("stoD", .36, .05, .30, (4.45, 1.555, .55), mv("sdoor", "#3a3454"), .02); box("stoF", .22, .02, .15, (4.45, 1.527, .55), flatm("fire", "#ffb03a", 1.3)); ic("pipe", .085, 3.0, (4.45, 1.98, 2.8), mv("pipe", "#4a4668", gloss=.4), None, .009)
LN = [V((lerp(3.98, 6.2, u), YB - .62 + .25 * u, 2.30 - .16 * math.sin(math.pi * u))) for u in (i / 20 for i in range(21))]
def sock(nm, x, c1, c2, k=1.):
    """sock hanging by its cuff, drawn from the side; root at the cuff"""
    e = _em(nm); e.scale = (k,) * 3; pts = [V((0, 0, 0)), V((0, 0, -.10)), V((0, 0, -.20)), V((.006, 0, -.27)), V((.035, 0, -.325)), V((.09, 0, -.35)), V((.15, 0, -.355))]; dense = [V(p) for p in resample(pts, 30)]; o = tubes(nm + "b", [dense], .056, mv("so" + c1[1:], c1), .008, e, 18); o.data.materials.append(mv("so" + c2[1:], c2))
    for p in o.data.polygons: z = p.center.z; p.material_index = int((z > -.045) or (-.145 < z < -.095 and p.center.x < .06) or (-.235 < z < -.19 and p.center.x < .06) or p.center.x > .125)
    A(e, box(nm + "p", .022, .05, .085, (.0, -.045, .035), WOODP, .004), .004); return e
SK = []; tubes("line", [LN], .008, WHT, .004)
for i, (u, c1, c2) in enumerate(((.15, "#ff6a8a", "#fff3dc"), (.30, "#4f9ae8", "#ffd23f"), (.80, "#5ab85a", "#fff3dc"))): e = sock(f"sk{i}", 0, c1, c2, 1.15); p = LN[round(u * 20)]; e.location = p + V((0, 0, -.045)); SK.append(e)
# shelf and pictures on the right, table, chair
ib("sh2", 1.5, .26, .05, (6.35, YB - .12, 1.62), mv("drt", "#8a4630"), .01)
for i, (c, h, r) in enumerate((("#e2466a", .22, .07), ("#4f9ae8", .28, .06), ("#ffd23f", .18, .075), ("#5ab85a", .25, .065), ("#b06af0", .20, .07))): lath(f"jr{i}", [(0, 0), (r, 0), (r, h * .75), (r * .7, h * .86), (r * .75, h), (0, h)], mv("jr" + c[1:], c, gloss=.5), (5.80 + .27 * i, YB - .12, 1.648), .007, None, 24)
I_ = "#33243a"
def pic_alp(d, S): gradient(d, S, "#8fd0ff", "#e0f4ff"); d.polygon([(0, 460), (170, 110), (330, 460)], fill="#7f9cd8"); d.polygon([(230, 460), (420, 170), (600, 460)], fill="#6f8cc8"); d.polygon([(170, 110), (120, 214), (170, 190), (215, 208)], fill="#ffffff"); d.rectangle((0, 380, 600, 460), fill="#6cc04a")
def pic_dog(d, S): gradient(d, S, "#ffe08a", "#ffb05a"); d.ellipse((190, 90, 410, 330), fill="#ffffff", outline=I_, width=9); d.ellipse((130, 110, 215, 290), fill="#7a3c22", outline=I_, width=8); d.ellipse((385, 110, 470, 290), fill="#7a3c22", outline=I_, width=8); [d.ellipse((x - 17, 170, x + 17, 215), fill=I_) for x in (255, 345)]; d.ellipse((272, 225, 328, 268), fill=I_); d.arc((250, 240, 350, 305), 20, 160, fill=I_, width=8); d.rectangle((210, 330, 390, 360), fill="#e2332f")
for i, (x, z, w, h, fn) in enumerate(((5.55, 2.32, .55, .42, pic_alp), (6.5, 2.30, .62, .50, pic_dog))): ib(f"pf{i}", w + .12, .05, h + .12, (x, YB - .035, z), GLD, .01); pic(f"pp{i}", tex(f"ho_pic{i}", (600, 460), fn), w, h, (x, YB - .080, z), d=.012)
TX, TY, TZ = 5.55, .52, .74
ib("tab", 1.75, .86, .07, (TX, TY, TZ - .035), mv("tabt", "#d8803e", shade=(.68, .52, .66)), .02); [ir(f"tl{x}{y}", (TX + x * .74, TY + y * .32, TZ - .06), (TX + x * .78, TY + y * .34, -.06), .036, mv("tabl", "#a8582e"), .008) for x in (-1, 1) for y in (-1, 1)]
CX_, CY_ = 5.84, 1.28; ib("chs", .56, .46, .06, (CX_, CY_, .50), mv("chairs", "#2f7fd8"), .015); [ir(f"cl{x}{y}", (CX_ + x * .22, CY_ + y * .17, .48), (CX_ + x * .24, CY_ + y * .19, -.06), .026, mv("chairl", "#1f5fb0"), .007) for x in (-1, 1) for y in (-1, 1)]; tubes("chb", [[V((CX_ + x * .23, CY_ + .19, .48)), V((CX_ + x * .25, CY_ + .27, 1.12))] for x in (-1, 1)] + [[V((CX_ - .25, CY_ + .25 + .02 * i, .84 + .24 * i)), V((CX_ + .25, CY_ + .25 + .02 * i, .84 + .24 * i))] for i in (0, 1)], .024, mv("chairl", "#1f5fb0"), .007)
lath("mug", [(0, 0), (.055, 0), (.060, .11), (.052, .11), (.048, .02), (0, .02)], mv("mugr", "#e2466a", gloss=.4), (6.18, .26, TZ + .004), .007, None, 28); tubes("mugh", [[V((6.18 + .055 + .035 * math.sin(math.pi * i / 8), .26, TZ + .025 + .065 * i / 8)) for i in range(9)]], .010, mv("mugr", "#e2466a"), .005)
for i, c in enumerate(("#8a5bd8", "#ffc23a", "#3fae8a")): ib(f"bk{i}", .30 - .02 * i, .22, .045, (6.10 + .01 * i, .60, TZ + .024 + .053 * i), mv("bk" + str(i), c), .006, .006)
lampshade("lamp", 5.45, .40, 2.42, .30, "#e2453a", 2.)
# ---------------- the microscope, seen from its side: eyepiece to the left; root on the table
MI = _em("mic"); BR = mv("brass", "#ffc02e", shade=(.78, .52, .46), gloss=.7); BLK = mv("micb", "#3f3a6e", gloss=.5)
A(MI, box("mib", .30, .22, .045, (.02, 0, .024), BLK, .014), .008); tubes("mia", [[V((.09, 0, .04)), V((.135, 0, .12)), V((.150, 0, .22)), V((.125, 0, .32)), V((.06, 0, .385)), V((-.005, 0, .39))]], .026, BLK, .008, MI, 16); A(MI, _cyl("mis", .092, .020, (0, 0, .150), BLK), .007); A(MI, box("mis2", .12, .06, .022, (.075, 0, .142), BLK, .004), .006)
MT = _em("mit"); MT.parent = MI; MT.location = (0, 0, .235); MT.rotation_euler = (0, -.46, 0)
for nm, r0, r1, z0, z1, m in (("a", .020, .030, 0, .05, BR), ("b", .044, .044, .045, .26, BR), ("c", .034, .034, .25, .33, BLK), ("d", .046, .052, .325, .365, BR)): lath("mt" + nm, [(0, z0), (r0, z0), (r1, z1), (0, z1)], m, ZERO, .007, MT, 28, False)
KN_ = _cyl("mikn", .036, .06, (.135, -.05, .20), BR, X90); A(MI, KN_, .006); MR = _cyl("mimr", .045, .012, (-.01, -.02, .085), flatm("mirr", "#dff6ff"), (.7, 0, 0)); A(MI, MR, .006)
# ---------------- cast
BM = burr_mesh(); finish_uv(); sc.view_settings.exposure = .05
G1 = george("gb", hat=True); D = Pet("dog"); GB = cover_char(G1.ch, BM, "gbu", True); DB = cover_pet(D, BM, "dbu"); CT = Pet("cat", "cat", .74); NB = neighbour(); G2 = george("ge"); D2_ = Pet("dogt"); LW_ = LeafWipe(BM); ST = starset(8); PF = puffs(5)
FL = [inst(f"fb{i}", BM, .055) for i in range(12)]; SB = inst("sb", BM, .060); NBB = inst("nbb", BM, .058)
FLASH = flatm("flash", "#ffe9a0", 1.15, .5); FQ = box("fq", 1, .001, 1, ZERO, FLASH); FQ.visible_shadow = False; FMX = next(n for n in FLASH.node_tree.nodes if n.bl_idname == "ShaderNodeMixShader")
# (frame of the landing, place): hat, curtain, neighbour, socks ... 7, 8 on the first sock, 6 on the second
NX, NY = 2.95, .15
TARG = [(HITH, V((1.17, 1.72, 1.71))), (HITH + 3, V((1.02, 1.74, 1.56))), (HITC, V((2.36, 1.81, 1.72))), (HITC + 2, V((2.24, 1.81, 1.40))), (HITC + 4, V((2.46, 1.81, 2.08))), (HITN, V((NX, NY - .15, .80))), (HITS, V((4.33, 1.55, 1.95))), (HITS + 2, V((4.42, 1.55, 1.79))), (HITS + 4, V((4.73, 1.58, 2.03))), (HITC + 1, V((1.80, 1.93, 1.35))), (HITS + 6, V((3.62, 1.81, 1.55))), (HITH + 5, V((2.95, 2.02, 2.36)))]
def anim(f):
    reset(ST); w = math.sin(f * .2); hide(FQ, True); early = f < 402; [tagv(o.root, early) for o in (D, CT)]; tagv(D2_.root, f > 432)
    op = eo((f - BANG) / 7, 2.5); LEAF.rotation_euler = (0, 0, -D2(118) * op + .10 * damp(f - BANG - 7, 5, .9)); pose_puffs(PF, (-.42, 1.75, .06), .30, (f - BANG) / 15)
    # ---- George and the dog waddle in like two hedgehogs
    if early:
        u = clamp((f - 270) / (IN1 - 270)); u = u * .7 + .3 * ss(u); y = lerp(2.75, .55, u); d = 2.75 - y; m = 1 - ss((f - IN1 + 3) / 4); shk = fade(f, SHAKE, SHAKE + 3) * (1 - fade(f, SHAKE + 14, SHAKE + 20)); q = math.sin((f - SHAKE) * 1.9) * shk; lk = 0
        ex = "worried" if f < 296 else "pt_fear" if f < 326 else "bs_huh" if f < 352 else "shock" if f < SHAKE else "ck_strain" if f < SHAKE + 17 else "gr_awe"; toc = fade(f, 328, 336) * (1 - fade(f, 360, 366))
        # he plucks one off his chest, looks at it closely - ouch
        pk1 = fade(f, 301, 308); up1 = fade(f, 309, 318); ou = damp(f - 328, 5, 1.1); dn1 = fade(f, 344, 354); aR = (-.36 + .03 * q, -.06 - .10 * q, .84 - .02 * w); hold1 = 301 < f < 354
        if hold1: aR = V((-.66, y - .06, .84)).lerp(V((-.36, y - .19, .88)), pk1).lerp(V((-.58, y - .30, 1.02)), up1).lerp(V((-.66, y - .06, .84)), dn1) + V((-.07 * abs(ou), 0, .07 * ou))
        if 309 <= f < 326: ex = "bs_huh"
        if 327 <= f < 337: ex = "pt_scream"
        walk(G1, f, -.30, y, 6 + 26 * q, d, m, .26, expr=ex, look=lk, armL=(.36 + .03 * q, -.06 + .10 * q, .84 + .02 * w), armR=aR, head_tilt=.07 * math.sin(d * 9) * m + .10 * q + .10 * bump(f, 329, 8), nb=ex != "worried", head_yaw=-.38 * up1 * (1 - fade(f, 334, 341)) + .30 * toc + .5 * fade(f, SHAKE + 19, SHAKE + 26), head_nod=.22 * toc)
        tug = fade(f, STUCK + 9, STUCK + 14) * (1 - fade(f, SHAKE + 6, SHAKE + 12)); D.pose(f, .42 + .03 * tug * math.sin(f * 1.3), y - .10, 0, 14 + 5 * tug * math.sin(f * 1.3), "walk" if m > .02 else "stand", d=d, st=.22, mouth="none" if f < 330 else "sad", wide=1.12, brow="up" if f < 330 else "sad", look=(.9 * fade(f, 328, 334), .1), hy=.45 * fade(f, 330, 338), nb=not 306 < f < 310, wag=.4)
        # the cat strolls in, rubs its side on the dog, stays stuck and hangs there
        if f < STUCK: u = clamp((f - 300) / (STUCK - 300)); x = lerp(2.35, .84, u); CT.pose(f, x, .26, 0, -90, "walk", d=2.35 - x, st=.17, mouth="smile", eye="happy" if f > 322 else "open", wag=.7, wagv=.2, hy=.55)
        else: n = f - STUCK; pull = tug * .05 * (1 + math.sin(f * 1.3)); CT.pose(f, .84 + pull, .26, .035 * abs(math.sin(f * 1.1)) * tug, -90, "walk", d=.10 * tug * math.sin(f * 1.1), st=.17, mouth="open" if n > 5 else "none", wide=1.25 if n > 4 else 1, brow="up" if n > 4 else None, hy=.75, tilt=.10 * tug * math.sin(f * 1.3), wag=1, look=(-.2, .5), nb=True)
        burst(ST, f, STUCK, (.66, .10, .42), .22, .42, .06, 14); burst(ST, f, 272, (0, 1.6, 1.3), .7, 1., .07, 13); GB.grow(1.); DB.grow(1.)
    else: G1.hide()
    # ---- burrs fly off George and stick to everything
    for i, (t1, p) in enumerate(TARG):
        t0 = SHAKE + 3 + (i % 4); o = FL[i]; a = V((-.10 + .05 * (i % 3), .30, 1.0 + .06 * (i % 4))); u = clamp((f - t0) / (t1 - t0)); q = p.copy(); hide(o, f < t0 or (i == 5 and f > HITN + 11))
        if i in (6, 7): q.x += .10 * damp(f - HITS, 10, .38)
        if i == 8: q.x += .10 * damp(f - HITS - 4, 10, .38)
        o.location = a.lerp(q, u) + V((0, -.35 * math.sin(math.pi * u), .45 * math.sin(math.pi * u))); o.rotation_euler = (i + 6 * u, 2 * i + 7 * u, 0); show(o, (.058 + .008 * (i % 3)) * (1 + .35 * damp(f - t1, 4, 1.0)))
    for i, e in enumerate(SK): n = f - HITS - 4 * (i == 1); e.rotation_euler = (0, .03 * math.sin(f * .09 + i) - (.42 * damp(n, 10, .38) if i < 2 else 0), 0)
    HAT.rotation_euler = (1.15, 0, .16 * damp(f - HITH, 8, .6))
    # ---- the neighbour: picks it off her apron, throws it away, it stays on the other hand
    if 366 < f < 470:
        NB.at(NX, NY, 8); n = f - HITN; pk = fade(f, HITN + 6, HITN + 12); aw = fade(f, HITN + 14, HITN + 24); th = fade(f, UGH - 7, UGH - 2); fl = fade(f, UGH - 2, UGH + 3); sh = fade(f, UGH + 5, UGH + 8) * math.sin(f * 1.6)
        hr = V((NX - .24, NY - .06, .56)).lerp(V((NX + .0, NY - .20, .80)), pk).lerp(V((NX - .30, NY - .34, 1.02 + .02 * w)), aw).lerp(V((NX - .02, NY - .30, .93)), th).lerp(V((NX - .40, NY - .26, 1.06)), fl) + V((.03 * sh, 0, .07 * sh)); hl = V((NX + .24, NY - .06, .56)).lerp(V((NX + .32, NY - .22, .98)), aw).lerp(V((NX + .06, NY - .33, .93)), th).lerp(V((NX + .40, NY - .26, 1.04)), fl) + V((.03 * sh, 0, -.07 * sh))
        ex = "smile" if n < 0 else "shock" if n < 12 else "tn_cross" if f < UGH - 9 else "angry" if f < UGH + 3 else "pt_scream"; NB.pose(f, ex, armL=hl, armR=hr, nb=n > 0, head_tilt=-.10 * aw * (1 - fl) + .06 * sh, lean=-.10 * aw * (1 - fl) - .08 * bump(f, HITN + 3, 5), head_nod=.18 * pk * (1 - aw) + .05 * aw, head_yaw=-.35 * aw * (1 - fl), look=-1 if n > 20 and f < UGH else 0)
        hide(NBB, n < 12); NBB.location = NB.ch.hand_world("R" if f < UGH - 1 else "L") + V((0, -.035, .02)); NBB.rotation_euler = (1, .5 + .4 * sh, 0); show(NBB, .060)
    else:
        NB.hide(); hide(NBB, not 308 <= f < 367)
        if 308 <= f < 367: NBB.location = G1.ch.hand_world("R") + V((-.01, -.035, .035)); NBB.rotation_euler = (1, .5, 0); show(NBB, .060)
    # ---- George at the table: puts the microscope down, looks into it
    if f > 436:
        GX = 4.52; lf = fade(f, 456, SETD - 3); dn = fade(f, SETD - 3, SETD); z = TZ + .003 + .16 * math.sin(math.pi * lf) * (1 - dn) + .10 * lf * (1 - dn); mx = lerp(4.96, 5.10, lf); my = TY - .10; MI.location = (mx, my, z); MI.rotation_euler = (0, .05 * w * lf * (1 - dn), 0); ln = fade(f, 476, 484)
        gr = fade(f, 448, 455) * (1 - fade(f, SETD + 1, SETD + 5)); G2.at(GX, TY - .06, lerp(34, 62, fade(f, 446, 456))); hl = V((GX + .24, TY - .26, .86)).lerp(MI.location + V((-.10, -.10, .06)), gr).lerp(V((5.24, TY - .22, .92)), ln); hr = V((GX + .05, TY - .34, .84)).lerp(MI.location + V((.02, -.13, .05)), gr).lerp(V((GX + .26, TY - .44, TZ + .035)), ln)
        G2.pose(f, "tn_glad" if f < 458 else "dl_joy" if f < 476 else "gr_awe", armL=hl, armR=hr, lean=.10 * gr + .36 * ln, head_nod=.10 * gr + .02 * ln, head_tilt=.04 * w * (1 - ln), nb=f > 455)
        D2_.pose(f, CX_, CY_ - .02, .535, -16, "sit", hy=-.35, nod=.12 + .10 * fade(f, 470, 478), look=(-.7, -.2), mouth="smile" if f < 468 else "open", pant=True, brow="up" if f > 466 else None, wide=1 + .10 * fade(f, 468, 474), hop=.05 * abs(math.sin((f - SETD) * .5)) * (0 < f - SETD < 13), ear=.35 * bump(f, SETD + 3, 7), wagv=1.0)
        burst(ST, f, SETD, (5.30, TY - .25, .92), .14, .30, .055, 14); KN_.rotation_euler = (math.pi / 2, f * .1 * ln, 0)
    else: G2.hide(); MI.location = (4.96, TY - .10, TZ + .003); MI.rotation_euler = ZERO
    B_ = MI.location + V((0, 0, .195)); SB.location = B_; show(SB, .046); SB.rotation_euler = (.3, .5, 0)
    glide(f, [(259, (.10, -2.85, 1.15), (.05, 1.2, 1.02), 42), (270, (.10, -3.10, 1.15), (.05, 1.2, .98), 43), (292, (.12, -3.30, 1.12), (.06, .4, .86), 42), (318, (.20, -3.55, 1.02), (.18, .4, .80), 43), (350, (.18, -3.45, .98), (.15, .3, .76), 43), (361, (.16, -3.60, 1.02), (.14, .4, .82), 43), (368, (.42, -3.50, 1.08), (.42, .4, .90), 43), (387, (2.72, -3.15, 1.28), (2.86, .6, 1.10), 44), (414, (3.00, -2.75, 1.22), (2.98, .2, .98), 41), (436, (3.10, -2.45, 1.18), (3.00, .1, .95), 41), (455, (4.95, -3.70, 1.36), (5.10, .5, 1.02), 43), (474, (5.12, -3.30, 1.24), (5.14, .5, 1.0), 42), (486, (5.10, -2.20, 1.12), (5.08, .42, .97), 40), (F1 + 1, (5.10, .13, .955), (5.10, .42, .937), 34)], 0, 6 if f < 480 else 4, V((0, .3, .9)) if f < 372 else (V((2.95, .2, .9)) if f < 446 else V((5.0, .4, 1.0)) if f < 484 else B_))
    LW_.set((f - 248) / 20); g = ss((f - 495) / 7)
    if g > 0: FMX.inputs[0].default_value = .85 * g; hide(FQ, False); D_ = .11; h_ = 2 * D_ * math.tan(cam.data.angle / 2) * 1.3; FQ.matrix_world = cam.matrix_world @ Matrix.Translation((0, 0, -D_)) @ Matrix.Rotation(math.pi / 2, 4, "X") @ Matrix.Diagonal((h_, 1, h_, 1))
KICKS += [(BANG + 5, .6), (STUCK, .25), (SETD, .4)]
if __name__ == "__main__": run2(anim)
