# 799-976. The Epperson living room in the evening: his own kids say no to the word, call him Pop, dress the ice pop up as him, and outvote him.
import os, sys; os.environ["BLIGHT"] = "interior"
from ikit import *; from ikit import _em, _hull, _cyl, _hx
def n_(o, k=.010): _hull(o, k, taper=0); return o
SHD = (.58, .48, .72); YW = 1.62
# ---------------- room
FL = T.toon("ho_floor", "#ffffff", tex=P.planks("ho_floorp", "#b8683a", "#5c2f2a", 8, joints=True, size=1024, seed=21), shadow=(.60, .48, .72)); f_ = T.box("floor", (9, 7.4, .1), (0, -2.0, -.05), FL); T.uv_box(f_, 1.8)
def paper(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#1f7f8c")
    for i in range(8): x = w * (i + .5) / 8; d.rectangle((x - w / 32, 0, x + w / 32, h), fill="#2a93a0")
    for i in range(8):
        for j in range(8):
            x, y = w * (i + .5) / 8, h * (j + .5 * (i % 2) + .25) / 8; r = w * .020
            for a in range(5): q = TAU * a / 5; d.ellipse((x + r * math.cos(q) - r * .7, y + r * math.sin(q) - r * .7, x + r * math.cos(q) + r * .7, y + r * math.sin(q) + r * .7), fill="#ffb86a")
            d.ellipse((x - r * .6, y - r * .6, x + r * .6, y + r * .6), fill="#ff6a5a")
WP = T.toon("ho_wall", "#ffffff", tex=tex("ho_paper", (1024, 1024), paper), shadow=(.60, .54, .78)); CRM = T.toon("ho_cream", "#ffeccd", shadow=(.70, .60, .78)); WD = T.toon("ho_wood", "#a8542c", shadow=SHD); WD2 = T.toon("ho_wood2", "#d07a3c", shadow=SHD); GD = T.toon("ho_gold", "#ffc23a", shadow=(.68, .52, .68)); RDM = T.toon("ho_red", "#d8344a", shadow=(.60, .44, .70))
# back wall with a real hole for the window
WX0, WX1, WZ0, WZ1 = -1.52, -.66, .98, 1.98; bm = bmesh.new(); X = [-4.5, WX0, WX1, 4.5]; Z = [0, WZ0, WZ1, 3.9]; G = [[bm.verts.new((x, YW, z)) for x in X] for z in Z]; [bm.faces.new((G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i])) for j in range(3) for i in range(3) if (i, j) != (1, 1)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=-.12); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); wl = T.mesh_obj("wall", bm, WP, W, smooth=False); T.uv_box(wl, 1.9)
for s in (-1, 1): q = T.box(f"side{s}", (.12, 7, 3.9), (s * 2.9, -1.9, 1.95), WP); T.uv_box(q, 1.9)
box("wains", 9, .07, .70, (0, YW - .06, .35), CRM, .01, c=W); box("rail", 9, .12, .07, (0, YW - .08, .735), WD, .012, c=W); box("skirt", 9, .13, .16, (0, YW - .085, .08), WD, .012, c=W); box("crown", 9, .16, .14, (0, YW - .09, 3.55), CRM, .02, c=W)
for i in range(-7, 8): b = box(f"pan{i}", .40, .03, .42, (i * .56 + .1, YW - .105, .43), T.toon("ho_pan", "#ffe0b4", shadow=(.70, .58, .76)), .012, c="noline"); n_(b, .006)
for i, (x0, x1, z0, z1) in enumerate(((WX0 - .09, WX1 + .09, WZ1, WZ1 + .10), (WX0 - .13, WX1 + .13, WZ0 - .09, WZ0), (WX0 - .09, WX0, WZ0 - .02, WZ1 + .02), (WX1, WX1 + .09, WZ0 - .02, WZ1 + .02))): b = box(f"wf{i}", x1 - x0, .16 + .05 * (i == 1), z1 - z0, ((x0 + x1) / 2, YW - .04 - .03 * (i == 1), (z0 + z1) / 2), CRM, .012, c="noline"); n_(b)
wm = (WX0 + WX1) / 2; b = box("wm1", .045, .06, WZ1 - WZ0 + .02, (wm, YW + .01, (WZ0 + WZ1) / 2), CRM, 0, c="noline"); n_(b, .007); b = box("wm2", WX1 - WX0 + .02, .055, .045, (wm, YW + .012, (WZ0 + WZ1) / 2 + .12), CRM, 0, c="noline"); n_(b, .007)
def dusk(d, S):
    w, h = S; grad(d, S, ((0, "#ffb46a"), (.30, "#ff7a86"), (.60, "#8a56c8"), (1, "#3a3aa0"))); r = random.Random(4); [d.ellipse((x - 4, y - 4, x + 4, y + 4), fill="#fff2c8") for x, y in ((r.randint(0, w), r.randint(0, int(h * .45))) for _ in range(26))]
    d.ellipse((w * .20, h * .16, w * .36, h * .16 + w * .16), fill="#fff4cc"); d.pieslice((-w * .3, h * .70, w * .7, h * 1.4), 180, 360, fill="#3a4a9a"); d.pieslice((w * .3, h * .76, w * 1.3, h * 1.4), 180, 360, fill="#2c3a86"); [(d.rectangle((x, h * .72, x + w * .12, h), fill="#2a2a70"), d.polygon([(x - 14, h * .72), (x + w * .06, h * .64), (x + w * .12 + 14, h * .72)], fill="#2a2a70"), d.rectangle((x + w * .035, h * .77, x + w * .085, h * .82), fill="#ffd45a")) for x in (w * .12, w * .46, w * .74)]
bd = backdrop("ho_dusk", dusk, YW + 1.3, 3.6, -.2, (1000, 1000)); bd.location.x = wm
CUR = soft("ho_cur", "#ff9a3c", shade=(.62, .46, .70), lo=0., hi=1.25)
for s in (-1, 1): o = drape(f"cur{s}", min(wm + s * .36, wm + s * .66), max(wm + s * .36, wm + s * .66), YW - .20, 2.16, .80, 4, .030, CUR)
b = rod("curod", V((wm - .74, YW - .20, 2.18)), V((wm + .74, YW - .20, 2.18)), .022, GD, c="noline"); n_(b, .007)
# fireplace on the right, with a small fire
FX_ = 1.12; box("fpb", 1.16, .34, 1.06, (FX_, YW - .20, .53), T.toon("ho_brick", "#ffffff", tex=P.tiles("ho_brick", "#c85a44", "#8a4038", n=8, size=1024, seed=9, bond=.5), shadow=SHD), .01, c=W); T.uv_box(bpy.data.objects["fpb"], 1.1); box("fpm", 1.34, .46, .085, (FX_, YW - .24, 1.10), WD2, .016, c=W); box("fph", .66, .10, .62, (FX_, YW - .355, .40), T.toon("ho_dark", "#4a2440", shadow=(.6, .5, .7)), .01, c=W); box("hearth", 1.30, .42, .06, (FX_, YW - .56, .03), T.toon("ho_hearth", "#b9a4b8", shadow=SHD), .012, c=W)
for i, (a, b_) in enumerate(((-.20, .16), (.18, -.14))): n_(rod(f"log{i}", V((FX_ + a, YW - .47, .12 + .05 * i)), V((FX_ + b_, YW - .45, .13 + .04 * i)), .038, WD, c="noline"), .007)
FIRE = []
for i, (x, h, r, c) in enumerate(((-.13, .24, .075, "#ff7a1e"), (.0, .36, .10, "#ff7a1e"), (.13, .26, .08, "#ff7a1e"), (-.05, .20, .055, "#ffd84a"), (.06, .17, .05, "#ffd84a"))): o = lathe(f"fi{i}", [(0, -.02), (r * .8, .02), (r, h * .24), (r * .70, h * .52), (r * .26, h * .82), (0, h)], selflit("fire" + c[1:], c, 1.15), "noline", 18, smooth=True); o.location = (FX_ + x, YW - .50 - .045 * (i > 2), .15); o.visible_shadow = False; n_(o, .006) if i < 3 else None; FIRE.append(o)
# things on the mantel and on the wall
def pw(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#8fdcf4"); d.rectangle((0, h * .72, w, h), fill="#2a9ad0"); c = (w * .5, h * .46); R = w * .30; d.ellipse((c[0] - R, c[1] - R, c[0] + R, c[1] + R), outline="#ff4f5e", width=16)
    for i in range(8): a = TAU * i / 8; p = (c[0] + R * math.cos(a), c[1] + R * math.sin(a)); d.line((*c, *p), fill="#fff4e2", width=8); d.ellipse((p[0] - 22, p[1] - 22, p[0] + 22, p[1] + 22), fill=("#ffd23f", "#3fc8a8", "#a86af0", "#ff7ab0")[i % 4], outline="#2a1a3c", width=5)
    d.line((*c, w * .28, h * .84), fill="#2f8fe0", width=16); d.line((*c, w * .72, h * .84), fill="#2f8fe0", width=16)
box("fr1", .66, .05, .66, (.92, YW - .05, 1.88), GD, .014, c=W); picture("fr1p", tex("ho_wheel", (512, 512), pw), .54, .54, (.92, YW - .085, 1.88)); box("fr2", .42, .05, .50, (-.24, YW - .05, 1.72), WD, .014, c=W); picture("fr2p", tex("ho_face", (512, 620), lambda d, S: portrait(d, S, "#ff9ab8")), .33, .41, (-.24, YW - .085, 1.72))
CLK = _em("clk"); CLK.location = (.78, YW - .30, 1.145); A(CLK, box("clk1", .24, .12, .26, (0, 0, .13), WD, .03), .008); A(CLK, _cyl("clk2", .085, .02, (0, -.065, .14), CREAMT, X90), .005); [A(CLK, rod(f"clk3{i}", V((0, -.082, .14)), V((.055 * math.cos(a), -.082, .14 + .055 * math.sin(a))), .006, INKT, c="noline"), 0) for i, a in enumerate((1.2, 2.6))]
v = lathe("vase", [(0, 0), (.05, 0), (.085, .08), (.05, .19), (.062, .22), (0, .22)], T.toon("ho_vase", "#7a5af0", shadow=SHD), "noline", 28); v.location = (1.52, YW - .28, 1.145); n_(v, .008)
for i in range(5): a = i * 1.25; p = V((1.52 + .10 * math.cos(a), YW - .30 + .05 * math.sin(a), 1.46 + .04 * (i % 2))); n_(rod(f"stm{i}", V((1.52, YW - .28, 1.34)), p, .008, LEAF[0], c="noline"), .003); o = T.ell(f"flw{i}", (.050, .040, .050), p, T.toon("ho_fl" + "ab"[i % 2], ("#ff6a8a", "#ffe04a")[i % 2], shadow=(.7, .55, .75)), c="noline"); n_(o, .007)
# standing lamp, armchair, rug
LP = _em("lamp"); LP.location = (-1.02, .98, 0); A(LP, lathe("lpb", [(0, 0), (.15, 0), (.14, .04), (.03, .07), (.022, .12), (.020, 1.48), (0, 1.48)], GD, "noline", 28), .008); sh = lathe("lps", [(.25, 0), (.13, .26), (.12, .26), (.24, 0)], selflit("shade", "#ffe08a", 1.1), "noline", 40); sh.location = (0, 0, 1.42); sh.visible_shadow = False; A(LP, sh, .009); A(LP, torus("lpt", .248, .012, (0, 0, 1.42), (0, 0, 0), RDM, c="noline", seg=40), .005)
AC = _em("ac"); AC.location = (-1.30, .62, 0); AC.rotation_euler = (0, 0, D2(38)); AM = soft("ho_chair", "#7a45d8", shade=(.58, .48, .76), lo=0., hi=1.25); A(AC, box("ac1", .70, .60, .30, (0, 0, .27), AM, .06), .011); A(AC, box("ac2", .70, .20, .66, (0, .28, .66), AM, .09), .011); [A(AC, box(f"ac3{s}", .17, .64, .30, (s * .35, -.01, .47), AM, .07), .011) for s in (-1, 1)]; A(AC, box("ac4", .50, .46, .12, (0, -.05, .47), soft("ho_cush", "#ff9ab8", shade=(.62, .48, .74), lo=0., hi=1.25), .05), .009)
def rugp(d, S):
    w, h = S
    for i, c in enumerate(("#d8344a", "#ffc85a", "#2458b8", "#ffe9c0", "#d8344a", "#ffc85a", "#2458b8")): r = .5 - .068 * i; d.ellipse((w * (.5 - r), h * (.5 - r), w * (.5 + r), h * (.5 + r)), fill=c)
bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=72, radius=1); rg = T.mesh_obj("rug", bm, T.toon("ho_rug", "#ffffff", tex=tex("ho_rug", (1024, 1024), rugp), shadow=(.60, .48, .72)), "noline", smooth=False); rg.scale = (1.42, .98, 1); rg.location = (.04, -.12, .016); uv = rg.data.uv_layers.new()
for l in rg.data.loops: c = rg.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (.5 + c.x / 2, .5 + c.y / 2)
n_(torus("rugr", 1.0, .016, (0, 0, 0), (0, 0, 0), RDM, c="noline", seg=90), .006); bpy.data.objects["rugr"].scale = (1.42, .98, .7); bpy.data.objects["rugr"].location = (.04, -.12, .012)
# ---------------- the table with the ice pop on a stand
PX_, PY_ = -.06, .30; TB = _em("tb"); TB.location = (PX_, PY_, 0); A(TB, lathe("tb1", [(0, 0), (.15, 0), (.13, .04), (.035, .07), (.03, .42), (.10, .455), (0, .455)], WD2, "noline", 32), .009); A(TB, _cyl("tb2", .235, .038, (0, 0, .474), WD), .010); A(TB, lathe("tb3", [(0, .49), (.10, .49), (.10, .53), (.06, .56), (.05, .60), (0, .60)], GD, "noline", 32), .008)
BP = Pop("bp", r=.170, h=.46, sl=.14, glints=8, bub=12); STZ = .575 + .14
MUS = _em("mus")
for s in (-1, 1): o = lathe(f"mu{s}", [(0, 0), (.020, .006), (.026, .03), (.017, .065), (0, .098)], soft("ho_mus", "#6a3d22", shade=(.6, .5, .7), lo=0., hi=1.2), "noline", 20, smooth=True); o.scale = (1, .55, 1); o.rotation_euler = (0, s * 1.95, 0); A(MUS, o, .007)
FB = frankbig("fb"); CAP = FB.cap
H1 = Kid(Char("h1", shirt="#ff5a4a", hair="#6a3d22", hair_style="none", scale=.80), 21); hairdo(H1.ch, "#6a3d22"); bunches(H1.ch, "#6a3d22"); bow(H1.ch, "#ffe04a")
H2 = Kid(Char("h2", shirt="#4fc05a", hair="#6a3d22", scale=.73), 22); H3 = Kid(Char("h3", shirt="#ffd23f", hair="#6a3d22", hair_style="none", scale=.58), 23); hairdo(H3.ch, "#6a3d22", k=1.03); bow(H3.ch, "#ff6a9a", 0, 1.02, .8)
KP = [Pop(f"kp{i}", r=.055, h=.145, sl=.10, flav=c, glints=5, bub=5) for i, c in enumerate(("orange", "blue", "lime"))]; ST = stars(8); TRAY = _em("tray"); A(TRAY, _cyl("tr1", .19, .016, (0, 0, 0), sf("silv", "#dfe6f4", gloss=.6)), .007)
finish_uv(); tinted(())
KICKS += [(827, .4), (897, .7), (936, .5)]
def anim(f):
    AMB.default_value = (1.0, .95, .90, 1); ICEA.default_value = (1, .97, .95, 1); light((.55, .52, -.66), 1., "#ffe6c0"); [hide(o) for o in ST]; hl = lambda c, p, d, k=1.: c.hold(p, d, k, .55, (0, -1, 0))
    for i, o in enumerate(FIRE): q = math.sin(f * .55 + i * 1.9) + .5 * math.sin(f * .93 + i); o.scale = (1 - .05 * q, 1, 1 + .13 * q); o.rotation_euler = (0, .10 * math.sin(f * .33 + i * 2), 0)
    wob = .05 * math.sin((f - 897) * 1.0) * math.exp(-max(0, f - 897) / 5) * (f >= 897); BP.put((PX_, PY_, STZ + .46), (0, math.pi + wob, 0))
    # ---- hands up: six against one
    U = [ss((f - t) / 4) for t in (925, 929, 933)]; low = ss((f - 955) / 5); got = [ss((f - t) / 4) for t in (959, 962, 965)]
    # ---- Frank
    K = FB; bx, by = .40, .22; K.at(bx, by, -14); rl, rr = K.W((.17, -.05, .56)), K.W((-.17, -.05, .56)); AL, AR = rl, rr; ex, hy, ht, hn, le, sq = "dl_joy", 0., 0., 0., .02, 1.; TP = V((.37, -.16, .64))
    trp = key(f, (950, V((bx + .02, by + .16, .62))), (954, V((bx + .27, by + .02, .64))), (959, TP)); trk = key(f, (950, .30), (957, 1.))      # the tray swings round from behind his back
    if f < 846: t = 1 - ss((f - 824) / 6); AR = rr.lerp(V((PX_ + .235, PY_ - .06, .98 + .02 * math.sin(f * .3))), t); AL = rl.lerp(K.W((.26, -.16, 1.16 + .02 * math.sin(f * .35))), t * ss((f - 797) / 4)); ex = "dl_joy" if f < 815 else "grin" if f < 828 else "shock" if f < 834 else "ip_pout"; hy = .10 * math.sin(f * .16); sq = 1 - .06 * bump(f, 829, 4); hn = .10 * ss((f - 832) / 5); ht = -.08 * ss((f - 832) / 5)
    elif f < 872: t = ss((f - 852) / 4) * (1 - ss((f - 866) / 5)); AR = rr.lerp(K.W((-.04, -.17, .80)), t); ex = "ip_pout" if f < 850 else "pt_ooh" if f < 857 else "rm_adore"; sq = 1 + .05 * bump(f, 857, 4); ht = .10 * bump(f, 862, 7); hn = -.06 * t
    elif f < 922:                               # cap gone; then he sees his double
        t = ss((f - 877) / 4) * (1 - ss((f - 890) / 5)); AL, AR = rl.lerp(K.W((.17, -.05, 1.38)), t), rr.lerp(K.W((-.17, -.05, 1.38)), t); ex = "shock" if f < 892 else "pt_huh" if f < 901 else "rm_puzzle" if f < 909 else "laugh"; hy = -.55 * ss((f - 893) / 5); sq = 1 - .10 * bump(f, 876, 4) + .02 * math.sin(f * .9) * (f > 909); m_ = ss((f - 902) / 4) * (1 - ss((f - 914) / 5)); AR = AR.lerp(K.W((-.10, -.24, 1.00)), m_)
    elif f < 950: t = ss((f - 927) / 5) * (1 - ss((f - 946) / 7)); AL = rl.lerp(K.W((.20, -.06, 1.42)), t); ex = "smug" if f < 935 else "shock" if f < 945 else "nervous"; hy = -.10 - .45 * ss((f - 936) / 4) + .30 * ss((f - 942) / 4); hn = -.05 + .16 * ss((f - 946) / 6); sq = 1 - .06 * bump(f, 937, 4) - .05 * ss((f - 946) / 6); ht = .10 * ss((f - 946) / 6)
    else: t = ss((f - 950) / 4); AL, AR = rl.lerp(trp + V((.15 * trk, .02, .012)), t), rr.lerp(trp + V((-.15, .02, .012)), ss((f - 956) / 4)); ex = "nervous" if f < 957 else "happy" if f < 966 else "dl_joy"; hy = -.15; hn = .10 * (1 - low); ht = .10 * (1 - low); sq = .95 + .05 * low
    K.pose(f, ex, armL=AL, armR=AR, head_yaw=hy, head_tilt=ht, head_nod=hn, lean=le, squash=sq, nb=0 if ex in ("shock", "pt_ooh", "pt_huh", "laugh") else None); bpy.context.view_layer.update(); TRAY.location = trp; TRAY.scale = (trk,) * 3; show(TRAY, f > 950)
    # ---- head shakes, pointing, hands
    shk = lambda t0, t1, p=0: .50 * math.sin((f - t0) * .62 + p) * ss((f - t0) / 3) * (1 - ss((f - t1) / 5)); pt = ss((f - 847) / 4) * (1 - ss((f - 863) / 5)); bob = lambda s, a: abs(math.sin((f + s) * .42)) * a; fin = ss((f - 966) / 4)
    face = lambda s: "ck_awe" if f < 808 + s else "ip_pout" if f < 846 else "dl_joy" if f < 864 else "ip_sly" if f < 893 else "laugh" if f < 921 else "grin" if f < 937 else "dl_joy"
    # girl, left
    go = ss((f - 884) / 9) * (1 - ss((f - 903) / 9)); p = V((-.64, -.02, 0)).lerp(V((-.42, .10, 0)), go); d = .32 * (ss((f - 884) / 9) + ss((f - 903) / 9)); wk = bump(f, 888.5, 6) + bump(f, 907.5, 6); H1.at(p.x, p.y, 48); z = .03 * bob(0, 1) * (f > 937) * (1 - .4 * fin); H1.at(p.x, p.y, 48, z); l0, r0 = H1.W((.17, -.05, .56)), H1.W((-.17, -.05, .56)); mt = V((PX_ - .02, PY_ - .178, .985)); sl_ = ss((f - 892) / 4) * (1 - ss((f - 900) / 4)); cr = ss((f - 816) / 5) * (1 - ss((f - 842) / 5))
    l1 = l0.lerp(H1.W((-.09, -.16, .74)), cr).lerp(H1.W((.19, -.03, 1.36)), U[0]).lerp(l0, got[0]); r1 = r0.lerp(H1.W((.09, -.19, .70)), cr).lerp(V((bx, by, .95)) * .30 + (H1.W((-.05, -.10, .82))) * .70, pt).lerp(mt + V((-.03, -.03, 0)), sl_).lerp(H1.W((-.19, -.03, 1.36)), U[0]).lerp(V((TP.x - .10, TP.y, TP.z)) * .0 + H1.W((-.10, -.30, .76)), got[0])
    stride(H1, f, p.x, p.y, 48, d, min(1, wk), z=z, expr=face(0), st=.28, armL=l1, armR=r1, head_yaw=-.30 + shk(812, 838) + .20 * pt, head_nod=.0, squash=1 + .05 * bump(f, 926, 4), nb=0 if f < 846 and f > 810 else None)
    if 884 < f < 897: mu = H1.ch.hand_world("R") + V((.02, -.02, 0)); mk = ss((f - 884) / 4) * .9
    else: mu, mk = mt, 1.55 if f >= 897 else 0
    MUS.location = mu; MUS.rotation_euler = (0, wob, 0); MUS.scale = (max(1e-4, mk * (1 + .25 * bump(f, 898, 3))),) * 3
    # boy: snatches the cap, puts it on the ice pop
    P_ = [(863, V((-.36, -.34, 0))), (872, V((.03, -.10, 0))), (879, V((.03, -.10, 0))), (882, V((.03, -.10, 0))), (889, V((.19, -.06, 0))), (901, V((.19, -.06, 0))), (913, V((-.32, -.40, 0)))]; p = key(f, *P_); d = key(f, (863, 0.), (872, .46), (882, .46), (889, .63), (901, .63), (913, 1.24)); wk = max(bump(f, 867.5, 6), bump(f, 885.5, 4), bump(f, 907, 7)); yw = key(f, (862, 42), (866, 72), (871, 118), (882, 118), (888, 205), (901, 205), (906, 282), (912, 402)); 
    hopz = .40 * math.sin(math.pi * max(0, min(1, (f - 871) / 9))) + .24 * math.sin(math.pi * max(0, min(1, (f - 891) / 10))); z = hopz + .035 * bob(3, 1) * (f > 937) * (1 - .4 * fin); H2.at(p.x, p.y, yw, z); l0, r0 = H2.W((.17, -.05, .56)), H2.W((-.17, -.05, .56)); cr = ss((f - 822) / 4) * (1 - ss((f - 842) / 5))
    hc = FB.ch.head.matrix_world @ V((0, 0, RZ * .50)); hk = V((0, 0, 0)); onp = V((PX_, PY_, STZ + .46 - .035)); fr = ss((f - 875) / 6); car = H2.W((0, -.10, 1.24)); cp = hc.lerp(car, fr).lerp(onp, ss((f - 893) / 4)); ck = lerp(1., .80, ss((f - 893) / 4)); grab = ss((f - 870) / 4) * (1 - ss((f - 898) / 3)); a_ = Matrix.Rotation(H2.yaw, 3, "Z") @ V((1, 0, 0)); a_ = a_ * .22
    gL = (cp + V((-.17, .12, .02))).lerp(cp + a_ + V((0, 0, .02)), fr); gR = (cp + V((-.17, -.15, .02))).lerp(cp - a_ + V((0, 0, .02)), fr)
    l1 = l0.lerp(H2.W((-.09, -.16, .74)), cr).lerp(gL, grab).lerp(H2.W((.19, -.03, 1.36)), U[1]).lerp(l0, got[1]); r1 = r0.lerp(H2.W((.09, -.19, .70)), cr).lerp(H2.W((-.03, -.34, .84)), pt).lerp(gR, grab).lerp(H2.W((-.19, -.03, 1.36)), U[1]).lerp(H2.W((-.10, -.30, .76)), got[1])
    stride(H2, f, p.x, p.y, yw, d, min(1, wk), z=z, expr=face(6), st=.30, armL=l1, armR=r1, head_yaw=(-.30 + .15 * pt) * (f < 866) + (-.30) * (f > 912) + shk(818, 840, 1.), squash=1 + .05 * bump(f, 930, 4) - .10 * bump(f, 870, 3) + .06 * bump(f, 875, 4), nb=None)
    if f < 875: CAP.parent = FB.ch.head; CAP.location = (0, 0, .020); CAP.rotation_euler = (-.12, 0, 0); CAP.scale = (1, 1, 1)
    else: CAP.parent = None; CAP.scale = (ck,) * 3; CAP.location = cp - V((0, 0, RZ * .50 * ck)); CAP.rotation_euler = (0, wob + .10 * math.sin(f * .5) * fr * (f < 893), D2(-14) * (1 - fr) if f < 893 else 0)
    # the smallest, right
    H3.at(.77, -.26, -44); z = .04 * bob(6, 1) * (f > 937) * (1 - .4 * fin); H3.at(.77, -.26, -44, z); l0, r0 = H3.W((.17, -.05, .56)), H3.W((-.17, -.05, .56)); l1 = l0.lerp(H3.W((.05, -.34, .86)), pt).lerp(H3.W((.19, -.03, 1.36)), U[2]).lerp(H3.W((.10, -.30, .76)), got[2]); r1 = r0.lerp(H3.W((-.19, -.03, 1.36)), U[2]).lerp(r0, got[2])
    H3.pose(f, face(3) if f < 893 or f > 921 else "ck_awe" if f < 899 else "laugh", armL=l1, armR=r1, head_yaw=.22 + shk(822, 841, 2.), head_nod=-.12, squash=1 + .07 * bump(f, 934, 4) + .03 * math.sin(f * .8) * (899 < f < 921), nb=None)
    # ---- one ice pop for each
    for i, (q, a, s) in enumerate(((KP[0], H1, -1), (KP[1], H2, -1), (KP[2], H3, 1))):
        if f < 951: q.put((0, 0, -9)); continue
        s0 = TRAY.location + V((-.09 + .09 * i, -.02 + .03 * (i == 1), .085)) * trk; hd = a.W((s * .10, -.30, .76)); u = got[i]; g = s0.lerp(hd, u) + V((s * .03, -.16, .0)) * math.sin(math.pi * u); hl(q, g, V((.12 - .12 * i, -.08, 1)), .95 * trk)
    burst(ST, f, 898, V((PX_ - .04, .02, 1.22)), .22, .38, .06, 14, 1.15, math.pi + .35) if f < 925 else burst(ST, f, 966, V((.0, .3, 1.55)), .20, .50, .07, 14, .1, math.pi - .1)
    cams(f, [(799, 0, 862, (-.62, -4.25, 1.50), (.03, .1, .88), 41, (.06, -4.10, 1.32), (.05, .1, .86), 41, .4, 5, lambda: V((0, .1, .9)), 0), (850, 30, 922, (.10, -3.85, 1.28), (.06, .1, .90), 41, (-.10, -3.35, 1.24), (.05, .1, .92), 41, 0, 5, lambda: V((0, .1, .9)), 0), (914, 22, 977, (-.02, -4.45, 1.34), (.05, .1, .92), 41, (.16, -4.15, 1.26), (.05, .1, .90), 41, -.3, 5, lambda: V((0, .1, .9)), 0)])
    for q in (BP, *KP): q.twinkle(f, .8)
if __name__ == "__main__": finish(anim)
