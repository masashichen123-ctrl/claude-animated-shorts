# The lobby of the old story, golden evening.   205-246 "and everybody complained."   318-552 "Somebody else just hung up mirrors by the doors. The elevators were still slow, but people were busy looking at themselves. The complaints stopped."
import os; os.environ["BLIGHT"] = "golden"
from ekit import *; from ekit import _em, _hull, _cyl
B0, B1, B2 = 205, 318, 553; HIT1, HIT2, SHINE = 335, 343, 354; SLIP, DING, CLOSE = 419, 519, 540
YM = 0.0; YB = -9.6; ZT = 4.9; MX, MHW, MHH, MZ = 1.0, .35, .80, 1.35; DW, ZL = .42, 2.06
light((.46, .58, -.68), 1.0, "#ffe2b0")
_wb = wbox
def wbox(name, sx, sy, sz, loc, mat, uv=None):
    """pieces on the wall stop 6 mm before it: a back edge lying exactly in the wall made its ink line break up"""
    if abs(loc[1] + sy / 2 - YM) < 1e-4: sy -= .006; loc = (loc[0], loc[1] - .003, loc[2])
    return _wb(name, sx, sy, sz, loc, mat, uv)
# ---------------- set
UW = 7.2                          # the door wall is one painting, 7.2 m wide: peach stone with the long evening shadow of the windows behind us
def wallp(d, S):
    n = S[0]; m = n / UW; X = lambda x: (x + UW / 2) * m; Y = lambda z: n - z * m; r = random.Random(3); cs = ("#ffcf90", "#ffc680", "#ffd59c", "#fbc07a")
    H_ = [0, .235, .78, 1.33, 1.88, 2.43, 2.98, 3.53, 4.08, 4.63, 5.2]
    def stones(dr, cs, ln):
        r = random.Random(3)
        for j, (a, b) in enumerate(zip(H_, H_[1:])):
            x = -UW / 2 - (.45 if j % 2 else 0)
            while x < UW / 2: dr.rectangle((X(x), Y(b), X(x + .9), Y(a)), fill=r.choice(cs), outline=ln, width=5); x += .9
    stones(d, cs, "#c4783f"); dk = Image.new("RGB", (n, n)); stones(ImageDraw.Draw(dk), ("#c97f86", "#c1767f", "#d0878c", "#bb7079"), "#8a4668"); mk = Image.new("L", (n, n), 0); q = ImageDraw.Draw(mk)
    q.polygon([(X(-4), Y(2.55)), (X(4), Y(.75)), (X(4), Y(6)), (X(-4), Y(6))], fill=255)
    for x0 in (-3.3, -1.45, .40, 2.25):   # tall window lights, slanted by the low sun
        for i in range(2):
            for j in range(3): a = x0 + i * .52; z = 1.50 + j * .80 - (x0 + 1.5) * .22; q.polygon([(X(a + .30 * z - .5 + dx), Y(z + dz - .22 * dx)) for dx, dz in ((0, 0), (.44, 0), (.44 + .21, .70), (.21, .70))], fill=0)
    d._image.paste(dk, (0, 0), mk)
def walluv(o):
    u = o.data.uv_layers.active or o.data.uv_layers.new()
    for l in o.data.loops: p = o.matrix_basis @ o.data.vertices[l.vertex_index].co; u.data[l.index].uv = ((p.x + UW / 2) / UW, p.z / UW)
def wallbox(*a): o = wbox(*a, 1.0); bpy.context.view_layer.update(); walluv(o); return o
WALLP = T.toon("lo_wallp", "#ffffff", tex=tex("lo_wall2", (4096, 4096), wallp), shadow=SH); TEAL = T.toon("lo_teal", "#1d9a94", shadow=SH); TEAL2 = T.toon("lo_teal2", "#127074", shadow=SH)
MARB = T.toon("lo_marb2", "#ffffff", tex=P.tiles("lo_marb2", "#f2b277", "#b96a48", n=4, size=1024, seed=3), shadow=SH); GRN = T.toon("lo_grn", "#1f8f7a", shadow=SH); GRN2 = T.toon("lo_grn2", "#17695f", shadow=SH); BRS = GOLDW; CEIL = T.toon("lo_ceil", "#f6c98a", shadow=(.80, .70, .80)); RUBY = T.toon("lo_ruby", "#c2304f", shadow=SH)
def chk(d, S): n = 4; q = S[0] / n; [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill=("#ffe6b8", "#c9546a")[(i + j) % 2]) for i in range(n) for j in range(n)]; [d.rectangle((i * q - 7, j * q - 7, i * q + 7, j * q + 7), fill="#ffb52e") for i in range(n + 1) for j in range(n + 1)]
ML = Mirror("ml", (-7, -.60, 0, ZT), YM, WALLP, GLD, .085, UW, uv0=(-UW / 2, 0)); MR = Mirror("mr", (.60, 7, 0, ZT), YM, WALLP, GLD, .085, UW, uv0=(-UW / 2, 0)); ML.shape(-MX, MZ, MHW, MHH, .12)
wallbox("lint", 1.2, .06, ZT - ZL, (0, YM + .03, (ZT + ZL) / 2), WALLP)
for s in (-1, 1): wallbox(f"stp{s}", .18, .06, ZL, (s * .51, YM + .03, ZL / 2), WALLP); wbox(f"jm{s}", .13, .16, ZL + .02, (s * (DW + .055), YM - .05, (ZL + .02) / 2), BRS); wbox(f"jm2{s}", .05, .20, ZL + .02, (s * (DW + .05), YM - .06, (ZL + .02) / 2), RUBY)
for n in ("lint", "stp-1", "stp1"):  # they are part of one flat wall: no ink on the joints
    o = bpy.data.objects[n]; [c.objects.unlink(o) for c in list(o.users_collection)]; T.link(o, "noline")
wbox("lt0", 1.24, .22, .13, (0, YM - .07, ZL + .075), BRS); wbox("lt1", 1.12, .18, .05, (0, YM - .06, ZL + .165), RUBY)
SK = []
for s in (-1, 1): SK.append(wbox(f"skt{s}", 6.3, .05, .20, (s * (.62 + 3.15), YM - .025, .10), GRN2)); SK.append(wbox(f"skr{s}", 6.3, .06, .035, (s * (.62 + 3.15), YM - .03, .215), BRS))
for i, x in enumerate((-4.4, -3.0, -1.86, 1.86, 3.0, 4.4)): wbox(f"pil{i}", .30, .14, 3.55, (x, YM - .07, 1.775), GRN); wbox(f"pb{i}", .38, .20, .26, (x, YM - .10, .13), GRN2); wbox(f"pc{i}", .40, .22, .10, (x, YM - .11, 3.52), BRS); wbox(f"pc2{i}", .34, .18, .10, (x, YM - .09, 3.40), RUBY); wbox(f"pf{i}", .06, .03, 2.9, (x, YM - .155, 1.80), BRS)
wbox("cor0", 14, .20, .16, (0, YM - .10, 3.66), BRS); wbox("cor1", 14, .30, .10, (0, YM - .15, 3.79), GRN); wbox("cor2", 14, .10, .10, (0, YM - .05, 4.62), BRS)
# floor dial: a half round face, brass ring with nine marks; the needle and a snail
C0 = V((0, YM - .02, 2.52)); R0 = .47
def halfdisc(name, r, d, mat, y): bm = bmesh.new(); f_ = [bm.verts.new((r * math.cos(D2(a)), y, r * math.sin(D2(a)))) for a in range(0, 181, 6)]; g_ = [bm.verts.new((v.co.x, y - d, v.co.z)) for v in f_]; n = len(f_); bm.faces.new(f_); bm.faces.new(g_[::-1]); [bm.faces.new((f_[i], g_[i], g_[(i + 1) % n], f_[(i + 1) % n])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline", smooth=False); o.location = C0; return o
_hull(halfdisc("dface", R0, .05, T.toon("lo_face", "#fff3d2", shadow=SH), 0), .012, taper=0); q = tube("dring", GLD, 30, 10, .009); q.bend([C0 + V((R0 * math.cos(D2(180 - 6 * i)), -.05, R0 * math.sin(D2(180 - 6 * i)))) for i in range(31)], [.030] * 31, V((0, 1, 0))); o = box("dbase", 2 * R0 + .12, .12, .05, C0 + V((0, -.04, -.02)), GLD, .012); _hull(o, .009, taper=0)
MK = [_cyl(f"dm{i}", .021, .012, C0 + V((.36 * math.cos(D2(162 - 18 * i)), -.054, .36 * math.sin(D2(162 - 18 * i)))), RED if i in (0, 8) else INKT, (math.pi / 2, 0, 0)) for i in range(9)]
ND = _em("nd"); ND.location = C0 + V((0, -.075, .03)); A(ND, rod("ndr", V((0, 0, 0)), V((0, 0, .33)), .016, RED, c="noline"), .006); A(ND, _cyl("ndc", .045, .04, (0, 0, 0), RED, (math.pi / 2, 0, 0)), .007); tip = lathe("ndt", [(.036, 0), (0, .075), (0, 0)], RED, "noline", 14); tip.location = (0, 0, .31); A(ND, tip, .006); SN = snail("sn", .62)
for s in (-1, 1):                  # brass sun rays beside the dial
    for i, a in enumerate((24, 44, 64)): k = V((s * math.cos(D2(a)), 0, math.sin(D2(a)))); rod(f"ray{s}{i}", C0 + k * .60, C0 + k * (.86 - .05 * abs(i - 1)), .022, BRS)
for i, x in enumerate((-2.42, 2.42)): sconce(f"sc{i}", x, YM - .01, 2.10); glow(f"fg{i}", x, YM - .012, 2.36, .55, .75, "#fff0b0", .7)
glow("dgl", 0, YM - .008, 2.72, 1.25, 1.05, "#ffe9a0", .5)
# framed panels over the mirrors: a hanging fern on the left, the clock on the right; globe lamps on the pillars
PZ = 2.93
for s in (-1, 1):
    x = s * 1.29; wbox(f"up{s}", .74, .05, .92, (x, YM - .02, PZ), BRS); wbox(f"upi{s}", .64, .06, .82, (x, YM - .025, PZ), TEAL); wbox(f"upj{s}", .52, .07, .70, (x, YM - .025, PZ), TEAL2)
    for k in (0, 1): wbox(f"lpn{s}{k}", .80 if k else 1.02, .035, .24, (s * 2.43 if k else s * 1.15, YM - .012, .375), BRS); wbox(f"lpm{s}{k}", .72 if k else .94, .045, .17, (s * 2.43 if k else s * 1.15, YM - .014, .375), TEAL)
    wbox(f"sp{s}", .74, .05, 1.75, (s * 2.43, YM - .02, 1.60), BRS); wbox(f"spi{s}", .64, .06, 1.65, (s * 2.43, YM - .025, 1.60), TEAL)
    a_ = _em(f"gb{s}"); a_.location = (s * 1.86, YM - .16, 2.52); A(a_, rod(f"gba{s}", V((0, 0, 0)), V((0, -.13, .05)), .020, GLD, c="noline"), .007); A(a_, T.ell(f"gbb{s}", (.105,) * 3, (0, -.17, .15), T.flat("lo_glb", "#fff4c4", 1.3), c="noline", seg=22, rings=14), .010); A(a_, _cyl(f"gbc{s}", .060, .035, (0, -.17, .055), GLD), .007); glow(f"gbg{s}", s * 1.86, YM - .158, 2.68, .42, .46, "#fff0b0", .6)
CKX = 1.29; o = _cyl("ckr", .285, .06, (CKX, YM - .075, PZ), GLD, (math.pi / 2, 0, 0)); _hull(o, .010, taper=0); _cyl("ckf", .235, .07, (CKX, YM - .076, PZ), T.toon("lo_face", "#fff3d2", shadow=SH), (math.pi / 2, 0, 0))
for i in range(12): a = D2(30 * i); _cyl(f"ckm{i}", .016 if i % 3 == 0 else .009, .012, (CKX + .195 * math.sin(a), YM - .113, PZ + .195 * math.cos(a)), INKT, (math.pi / 2, 0, 0))
CKH = []
for i, (L, r_) in enumerate(((.115, .014), (.175, .010))): e = _em(f"ckh{i}"); e.location = (CKX, YM - .125 - .006 * i, PZ); k = rod(f"ckhr{i}", V((0, 0, -.02)), V((0, 0, L)), r_, INKT, c="noline"); k.parent = e; CKH.append(e)
_cyl("ckc", .022, .03, (CKX, YM - .125, PZ), RED, (math.pi / 2, 0, 0)); FN = _em("fern"); FN.location = (-1.29, YM - .15, PZ - .12)
A(FN, lathe("fnp", [(0, -.13), (.09, -.11), (.15, 0), (.17, 0), (.17, .04), (0, .04)], sf("potfern", "#ff7a4a", gloss=.25), "noline", 28), .009); [A(FN, rod(f"fnw{s}", V((s * .15, 0, .04)), V((0, 0, .44)), .006, INKT, c="noline"), 0) for s in (-1, 1)]
for i, (dx, dy, dz, r) in enumerate(((0, 0, .12, .15), (-.15, -.02, .07, .11), (.15, -.02, .06, .11), (-.21, -.03, -.09, .075), (.20, -.03, -.13, .070), (.21, -.02, -.02, .07))): A(FN, blob(f"fnl{i}", (r, r * .8, r), (dx, dy, dz), LEAF[i % 3], "noline", 17 * i + 3), .008)
NOMIR.extend([bpy.data.objects[n] for n in ("lint", "stp-1", "stp1")])       # they lie behind the mirror plane: a mirrored copy would stick out in front of the wall
# evening light on the floor: violet shade with the slanted lights of the tall windows
def floorshade():
    p = os.path.join(P.OUT, "lo_fshade.png"); n = 1536; im = Image.new("RGBA", (n, n), (96, 30, 120, 105)); q = ImageDraw.Draw(im); X = lambda x: (x + 5) / 10 * n; Y = lambda y: -y / 10 * n
    for x0 in (-6.6, -4.4, -2.2, 0, 2.2, 4.4):
        for i in range(2):
            for j in range(4): a, b = x0 + i * .72, -9.2 + j * 2.25; sk = lambda x, y: (X(x + .42 * (y + 9.2)), Y(y)); q.polygon([sk(a, b), sk(a + .62, b), sk(a + .62, b + 2.1), sk(a, b + 2.1)], fill=(96, 30, 120, 0))
    t_ = f"{p}.{os.getpid()}.png"; im.save(t_); os.replace(t_, p); return p
m_ = T.decal_mat("lo_fsh", floorshade()); m_.surface_render_method = "BLENDED"; me = bpy.data.meshes.new("fsh"); me.from_pydata([(-5, -10, 0), (5, -10, 0), (5, 0, 0), (-5, 0, 0)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], "uv", q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m_)
FSH = bpy.data.objects.new("fsh", me); T.link(FSH, "noline"); FSH.location.z = .0175; FSH.visible_shadow = False; NOINK.append(FSH)
# doors: two leaves on each side that slide behind each other; behind them the empty car
DR = []
for s in (-1, 1):
    for j in range(2): d = _em(f"dr{s}{j}"); A(d, box(f"drb{s}{j}", DW / 2 + .004, .03, ZL, (0, 0, ZL / 2), sf("ldoor", "#ffb93a", gloss=.5), .004), .005); A(d, box(f"drp{s}{j}", DW / 2 - .07, .04, ZL - .35, (0, 0, ZL / 2), sf("ldoor2", "#e2703a", gloss=.3), .012), .004); DR.append((d, s, j)); NOMIR.append(d)
def doors(k):
    for d, s, j in DR: d.location = (s * (DW / 4 + j * DW / 2 + DW / 2 * k * (2 - j) * .98), YM + .022 + .045 * j, .003)
CARW = T.toon("lo_car", "#ffffff", tex=P.planks("lo_carp", "#ff7a4a", "#c94a3a", 4, knots=False, nails=False, grain=.1, size=512), shadow=(.9, .7, .75)); KB = [wbox("kb", .96, .04, 2.3, (0, 1.25, 1.15), CARW, 1.2), wbox("kf", .96, 1.12, .04, (0, .70, -.018), T.toon("lo_kf", "#3a9a8a")), wbox("kc", .96, 1.12, .04, (0, .70, 2.28), T.flat("lo_lamp", "#fff6c8", 1.2)), wbox("kr", .94, .05, .06, (0, 1.20, .92), BRS)] + [wbox(f"kw{s}", .04, 1.12, 2.3, (s * .47, .70, 1.15), CARW, 1.2) for s in (-1, 1)]; NOMIR.extend(KB)
cbx = box("cbx", .10, .03, .24, (.545 + .035, YM - .16, 1.10), GLD, .012); cbx.location.x = .475; _hull(cbx, .007, taper=0); BT = [_cyl(f"cb{i}", .028, .03, (.475, YM - .18, 1.05 + .09 * i), WHT, (math.pi / 2, 0, 0)) for i in range(2)]; LITB = T.flat("lo_lit", "#ff5a2a", 1.3)
# plain panels where the mirrors will hang
PLG = []
for s in (-1, 1): PLG += [wallbox(f"plg{s}", 2 * MHW + .22, .05, 2 * MHH + .22, (s * MX, YM - .02, MZ), WALLP), *[wbox(f"plm{s}{i}", *z, BRS) for i, z in enumerate(((.03, .03, 1.62, (s * MX - .36, YM - .05, MZ)), (.03, .03, 1.62, (s * MX + .36, YM - .05, MZ)), (.75, .03, .03, (s * MX, YM - .05, MZ - .81)), (.75, .03, .03, (s * MX, YM - .05, MZ + .81))))]]
NOMIR.extend(PLG)
wbox("floor", 14, 10, .06, (0, -5, -.03), T.toon("lo_floor", "#ffffff", tex=tex("lo_chk", (1024, 1024), chk), shadow=SH), 2.2); wbox("sill", 2 * DW, .22, .012, (0, YM - .0, .004), BRS); wbox("rug", 1.10, 7.5, .014, (0, -3.95, .005), RUBY); [wbox(f"rugb{s}", .06, 7.5, .018, (s * .46, -3.95, .006), BRS) for s in (-1, 1)]
ce = wbox("ceil", 14, 10, .06, (0, -5, ZT + .03), CEIL)
# lamp hanging from the ceiling
LP = _em("lp"); LP.location = (0, -1.7, 0); A(LP, rod("lpr", V((0, 0, 4.1)), V((0, 0, ZT)), .02, BRS, c="noline"), .006); r_ = lathe("lpd", [(0, 3.80), (.10, 3.83), (.42, 4.02), (.45, 4.06), (.10, 4.12), (0, 4.12)], GLD, "noline", 32); A(LP, r_, .010)
for i in range(6): a = math.tau * i / 6; A(LP, T.ell(f"lpb{i}", (.085,) * 3, (.40 * math.cos(a), .40 * math.sin(a), 4.14), T.flat("lo_glb", "#fff4c4", 1.3), c="noline", seg=18, rings=12), .008)
PTS = [pot("pt0", -2.42, YM - .40, 1.35, "#2f8fd0"), pot("pt1", 2.42, YM - .40, 1.35, "#2f8fd0", 1)]
# the wall with the tall sunset windows behind the camera, only in the mirrors
def eve(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((255, 122, 92), (255, 224, 130)))) for y in range(h)]; d.ellipse((w * .32, h * .42, w * .68, h * .42 + w * .36), fill="#fff6c4"); r = random.Random(9); x = 0
    while x < w: bw = r.randint(60, 120); bh = r.randint(int(h * .20), int(h * .50)); d.rectangle((x, h - bh, x + bw, h), fill=r.choice(("#a8457a", "#8a3a7f", "#c25a6e")), outline="#4a2050", width=5); [d.rectangle((x + 14 + a * 26, h - bh + 18 + b * 40, x + 26 + a * 26, h - bh + 38 + b * 40), fill="#ffd86a") for a in range((bw - 12) // 26) for b in range((bh - 20) // 40)]; x += bw
MO = [wbox("ow", 14, .10, ZT, (0, YB - .05, ZT / 2), MARB, 2.4), wbox("ows", 14, .06, .55, (0, YB + .02, .275), GRN2), wbox("owr", 14, .09, .07, (0, YB + .04, .58), BRS)]
for i, x in enumerate((-5.1, -3.0, -.9, 1.2, 3.3, 5.4)):
    MO.append(wbox(f"wf{i}", 1.50, .08, 3.0, (x, YB + .03, 2.35), BRS)); o = wbox(f"wg{i}", 1.30, .06, 2.8, (x, YB + .05, 2.35), emit_tex(f"lo_ev{i % 2}", tex("lo_eve", (700, 1500), eve), 1.0)); uvplane(o); MO += [o, wbox(f"wm{i}", .06, .05, 2.8, (x, YB + .09, 2.35), BRS), wbox(f"wn{i}", 1.30, .05, .06, (x, YB + .09, 2.75), BRS)]
MIRONLY.extend(MO); bpy.context.view_layer.update(); plate(*(f"wf{i}" for i in range(6)), *(f"wg{i}" for i in range(6)), "owr"); [setattr(o, "visible_shadow", False) for o in [*MO, ce, *KB, *LP.children_recursive]]
finish_uv()
# ---------------- cast
C1, C2, C3, C4, C5 = CR = crowd(); CT = caretaker(); PF = [puffs(3) for _ in range(3)]; ST = [star(f"st{i}", "#ffffff") for i in range(4)]; [_hull(o, .12, taper=0.) for o in ST]; NOMIR.extend(ST)
HM = _em("hm"); A(HM, rod("hmr", V((0, 0, -.05)), V((0, 0, .22)), .016, WDP if "WDP" in globals() else sf("hwood", "#c98a4a"), c="noline"), .006); A(HM, box("hmh", .15, .065, .065, (0, 0, .235), STEEL2, .012), .007)
WT = _em("wt"); A(WT, _cyl("wtd", .062, .022, (0, 0, 0), GLD, (math.pi / 2, 0, 0)), .007); A(WT, _cyl("wtf", .048, .028, (0, 0, 0), WHT, (math.pi / 2, 0, 0)), 0); [A(WT, rod(f"wth{i}", V((0, -.018, 0)), V(p), .005, INKT, c="noline"), 0) for i, p in enumerate(((0, -.018, .034), (.024, -.018, .008)))]
def stomp(n, P_, h=.07): k = (n % P_) / P_; return h * max(0, math.sin(k * math.pi)) ** .7
def line(f):
    """the angry queue in front of the doors"""
    w = math.sin(f * .33); go = ss((f - 214) / 5); sh = go * math.sin(f * .95); FT = lambda z, y=-.03: ((.085, 0, 0), (-.085, y, z))
    C1.at(-1.02, -1.62, 18); t1 = 1 - ss((f - 213) / 5); C1.pose(f, "bored" if f < 214 else "angry", legs=FT(stomp(f, 7)), armL=V((-.72, -1.93, .98)).lerp(V((-.64, -1.77, 1.30 + .05 * sh)), 1 - t1), armR=(-.23, -.02, .60), head_nod=.18 * t1, head_tilt=.10 * sh, nb=True); WT.location = C1.ch.hand_world("L") + V((-.02, -.035, .065)); WT.rotation_euler = (-.5 * t1, 0, .3)
    C2.at(-.50, -1.15, 4); C2.pose(f, "skeptical" if f < 216 else "bs_gape", armL=(.215, .02, .70), armR=(-.215, .02, .70), head_yaw=.45 * math.sin(f * .26) * (1 - go) + .22 * sh, legs=FT(stomp(f + 3, 9)), nb=True)
    z = .10 * abs(math.sin(f * .33)); C3.at(.04, -1.80, 8, z); C3.pose(f, "angry", armL=(.30, -.05, 1.12 - .22 * w), armR=(-.30, -.05, 1.12 + .22 * w), squash=1 - .06 * bump((f * .33 / math.pi) % 1, 0, .2), head_tilt=.10 * w, legs=((.085, 0, .03 * (z > .02)), (-.085, 0, .03 * (z > .02))), nb=True)
    C4.at(.55, -1.18, -10); y4 = 1 - ss((f - 215) / 5); C4.pose(f, "bored" if f < 217 else "pt_scream", head_tilt=.22 * y4 + .10 * sh, armL=V((.69, -1.46, .72)).lerp(V((.86, -1.38, 1.22 + .05 * sh)), go), armR=V((.41, -1.46, .72)).lerp(V((.23, -1.38, 1.22 - .05 * sh)), go), nb=True)
    C5.at(1.05, -1.66, -20); C5.pose(f, "angry" if f < 217 else "bs_gape", armR=(-.29, -.12, 1.25 + .07 * math.sin(f * .9)), armL=(.215, .02, .70), head_yaw=.2 * w, legs=FT(stomp(f + 5, 8)), nb=True)
    for i, (p, a) in enumerate(zip(PF, (C2, C3, C5))): k = C.head_c(a.ch) if hasattr(C, "head_c") else head(a); pose_puffs(p, V(k) + V((0, 0, .36)), .20, (f - 219 - 2 * i) / 16, .35)
def run_to(a, f, f0, f1, p, q, yaw_end, **k):
    """run from p to q, then turn"""
    u = max(0, min(1, (f - f0) / (f1 - f0))); u = u * u * (3 - 2 * u); L = math.hypot(q[0] - p[0], q[1] - p[1]); yd = math.degrees(math.atan2(q[0] - p[0], -(q[1] - p[1]))); yd = yd + 360 if yd < 0 else yd; t = ss((f - f1 + 6) / 9); walk(a, f, lerp(p[0], q[0], u), lerp(p[1], q[1], u), lerp(yd, yaw_end, t), L * u, 1 - ss((f - f1 + 5) / 6), st=.42, **k)
def lo(a, b, u): return tuple(V(a).lerp(V(b), u))       # hand target in the character's own space
def preen(f):
    """backs to us, faces in the mirrors"""
    w, v = math.sin(f * .21), math.sin(f * .37); j = lambda t: ss((f - t) / 7)
    a = j(424); tw = bump(f % 40, 28, 9); run_to(C1, f, 368, 424, (1.95, -6.4), (1.10, -.90), 186, expr="smug" if f % 60 < 40 else "dl_wink", armR=lo((-.175, 0, .53), (-.30, -.04, 1.34), a), armL=lo((.175, 0, .53), (.13, -.27, 1.02 + .02 * v), a * tw) if f >= 424 else (.175, .1 * w, .53), head_tilt=.12 * w * a, head_yaw=.18 * v * a, nb=True)
    a = j(428); h = abs(math.sin((f - 428) * .21)); run_to(C3, f, 384, 426, (-3.6, -4.0), (-1.80, -.50), 128, expr="grin" if h > .5 else "tn_glad", armL=lo((.175, 0, .53), (.30, -.05, .78 + .30 * h), a), armR=lo((-.175, 0, .53), (-.30, -.05, .78 + .30 * h), a), nb=True); C3.ch.root.location.z = .20 * h * a; bpy.context.view_layer.update()
    a = j(424); run_to(C2, f, 378, 422, (-2.6, -5.6), (-1.09, -.90), 174, expr="rm_adore" if f % 56 < 36 else "ck_awe", armL=lo((.175, 0, .53), (.30, 0, 1.30 + .03 * w), a), armR=lo((-.175, 0, .53), (-.30, 0, 1.30 - .03 * w), a), head_yaw=.42 * w * a, head_tilt=-.08 * v * a, nb=True)
    a = j(430); fl = ss(.5 + .8 * math.sin(f * .19)); run_to(C5, f, 368, 428, (3.35, -6.6), (1.68, -.56), 236, expr="grin" if fl > .5 else "smug", armL=lo((.175, 0, .53), (.33, -.02, 1.02 + .20 * fl), a), armR=lo((-.175, 0, .53), (-.33, -.02, 1.22 - .20 * fl), a), head_yaw=.3 * (fl - .5) * a, nb=True)
    C4.hide()
def hang(f):
    """somebody else: two blows, one straight mirror"""
    n1, n2 = f - HIT1, f - HIT2; rot = .17 + .015 * math.sin(f * .5) if n1 < 0 else -.11 + .28 * math.exp(-n1 / 1.6) if n2 < 0 else -.11 * math.exp(-n2 / 5.0) * math.cos(n2 * .85); MR.shape(MX, MZ, MHW, MHH, .12, rot, key(f, (346, -1.6), (364, .0)))
    imp = [V((1.665, -.13, .93)), V((1.665, -.13, 1.20))]; up = V((1.90, -.26, 1.18)); rs = V((1.74, -.40, .82)); kf = [(318, up), (322, up + V((.02, 0, .03))), (326, imp[0] + V((.06, -.04, .04))), (331, up), (HIT1, imp[0]), (339, up), (HIT2, imp[1]), (346, imp[1] + V((.03, -.02, 0))), (358, rs)]; ang = [(318, 30), (322, 38), (326, -50), (331, 45), (HIT1, -72), (339, 45), (HIT2, -48), (346, -46), (358, 10)]
    e = lambda u: u * u; u = max(0, min(1, (f - 366) / 32)); d = 2.6 * u * u * (3 - 2 * u) if f > 365 else 0; m = ss((f - 366) / 5); x = 1.80 + d; yaw = lerp(-58, 90, ss((f - 361) / 9)); T_ = key(f, *kf, e=e) + V((d, 0, 0)); lk = ss((f - 352) / 5) * (1 - ss((f - 364) / 5))
    walk(CT, f, x, -.44, yaw, d, m, expr="ck_strain" if f < HIT1 + 2 else "skeptical" if f < HIT2 else "tn_glad" if f < 351 else "bored", armR=T_ if f < 362 else lo((-.175, 0, .53 + .0), (-.20, -.10, .70), 1 - ss((f - 362) / 6)), armL=(.20, -.02, .62), head_yaw=.55 * lk, head_nod=-.05, lean=.10 * bump(f, HIT1, 5) + .06 * bump(f, HIT2, 5), nb=lk > 0); HM.location = CT.ch.hand_world("R"); HM.rotation_euler = (0, D2(key(f, *ang, e=e)) if f < 362 else D2(lerp(10, 150, ss((f - 360) / 8))), 0 if f < 362 else D2(90) * ss((f - 362) / 8))
    for i, o in enumerate(ST):
        n = f - (HIT1 if i < 1 else HIT2 if i < 2 else SHINE); p = ((1.46, 1.02), (1.46, 1.36), (.80, 1.95), (1.24, .82))[i]
        show(o, (.075 if i > 1 else .055) * math.sin(math.pi * max(0, min(1, n / 11)))); o.location = (p[0], YM - .16, p[1]); o.rotation_euler = (0, n * .12, 0)
def anim(f):
    for o in ST: show(o, 0)
    CKH[0].rotation_euler = (0, D2(170 + f * .02), 0); CKH[1].rotation_euler = (0, D2(-60 + f * .9), 0); early = f < B1; mirror_on(not early); ML.vis(True); [setattr(o, "hide_render", not early) for o in PLG]; [setattr(o, "hide_render", early) for m in (ML, MR) for o in m.objs[1:]]
    [pose_puffs(p, V((0, 0, 0)), .1, -1) for p in PF]
    show(WT, early); show(HM, not early); [setattr(q, "hide_render", not f >= 500) for o in KB for q in (o, *o.children_recursive)]
    # the needle hardly moves; the snail on the ring is faster
    th = key(f, (205, 152.), (246, 148.), (394, 128.), (412, 121.), (SLIP, 122.), (SLIP + 4, 134.), (440, 129.), (506, 112.), (DING - 4, 18.)) + 1.6 * math.sin(f * 1.1) * bump(f, 408, 14); ND.rotation_euler = (0, D2(90 - th), 0)
    sa = key(f, (384, 172.), (404, 128.), (440, 34.), (470, 8.), e=lambda u: u); SN.location = C0 + V(((R0 + .028) * math.cos(D2(sa)), -.05, (R0 + .028) * math.sin(D2(sa)))); SN.rotation_euler = (0, D2(90 - sa), 0); show(SN, .62 if 380 < f < 480 else 0); SN.scale.x *= 1 + .10 * math.sin(f * .7)
    k = ss((f - DING) / 8) * (1 - ss((f - CLOSE) / 8)); doors(k); BT[1].data.materials[0] = LITB if f < DING else WHT
    if early:
        MR.shape(MX, MZ, MHW, MHH, .12); CT.hide(); line(f); fk = lambda: V((0, -1.5, 1.1)); cams(f, [(205, 0, 248, (-1.35, -8.9, 1.25), (0, -1.3, 1.46), 40, (.55, -8.6, 1.15), (.0, -1.3, 1.36), 40, 1.6, 7, fk, .0)]); return
    ML.shape(-MX, MZ, MHW, MHH, .12, 0, .10 * math.sin(f * .05)); hang(f)
    if f < 368:                      # they wait behind the camera and watch in the mirror
        w = math.sin(f * .33); q = ss((f - 352) / 6)
        for a, x, y, s in ((C1, 1.95, -6.4, 0), (C2, 2.75, -6.0, 1), (C5, 3.35, -6.6, 2)): a.at(x, y, 172); a.pose(f, "angry" if f < 340 + 2 * s else "pt_huh" if f < 354 + 2 * s else "ck_awe", head_tilt=.10 * math.sin(f * .2 + s), armL=(.215, .02, .70), armR=(-.215, .02, .70), lean=.10 * q, legs=((.085, 0, 0), (-.085, 0, stomp(f + 3 * s, 8) * (1 - q))))
        C3.hide(); C4.hide()
    else: preen(f)
    fk = lambda: V((0, -.3, 1.2)); z0 = lambda: V((0, .5, 1.2))
    cams(f, [(318, 0, 384, (.25, -4.75, 1.40), (1.28, -.2, 1.27), 40, (.62, -4.35, 1.30), (1.34, -.2, 1.25), 40, 1.5, 8, fk, .0), (378, 24, 428, (.35, -4.9, 1.55), (.06, -.1, 2.35), 40, (.10, -4.6, 1.75), (0, -.1, 2.42), 40, -1.0, 9, fk, .0),
             (418, 26, 474, (.45, -5.2, 1.42), (-1.24, -.1, 1.12), 40, (.22, -5.0, 1.38), (-1.26, -.1, 1.12), 40, .8, 9, z0, .0), (462, 28, 512, (-.10, -5.0, 1.38), (1.20, -.1, 1.12), 40, (-.42, -4.9, 1.34), (1.26, -.1, 1.12), 40, .4, 9, z0, .0), (500, 26, 554, (-.10, -9.1, 1.75), (0, 0, 1.55), 48, (0, -8.7, 1.60), (0, 0, 1.45), 48, .0, 9, fk, .1)])
KICKS += [(HIT1, .7), (HIT2, .45), (220, .3)]
if __name__ == "__main__":
    reflect(YM); print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim, soft=(ML.wall.o, ML.fr.o, ML.ink.o, MR.wall.o, MR.fr.o, MR.ink.o))
