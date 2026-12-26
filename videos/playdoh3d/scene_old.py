# Long ago, a house heated with coal. 118-487: "Back when houses were heated with coal - and the coal leaves soot EVERYWHERE! So people rolled a lump of soft dough over the wallpaper, and the black came right off! Then people switched to oil and gas. No more soot,"
# 118 begins close on the wallpaper (scene_home's 117 ends on wallpaper), 487 ends close on the tin in her hand (scene_factory begins on tins).
import os; os.environ["BLIGHT"] = "coal"
from dkit import *; from dkit import _em, _hull, _cyl
A0, A1 = 118, 487; COAL, TREM, BANG, EVERY = 168, 184, 207, 223; ROLL0, ROLL1, OFF = 270, 346, 369; SW0, SW1 = 391, 416; LIFT, SET, GAS, CLEAN = 411, 438, 444, 476
YW = 1.0; SX, SY = -1.55, .25; ZB = 1.02; PX, PY = -.80, -.42; ORG = V((SX, SY - .2, .9))
# ---------------- set
FL = lambda d, S: flowers(d, S, "#ffcf70", "#ffdc8c", "#f0485e", "#fff2b0", "#3f9a6a")
WM = wallmat("ow_wall", tex("ow_paper", (1024, 1024), FL), None, None, ORG); WL = Wall("oww", -5.6, 5.4, 4.0, YW, WM, uv=1.5, zf=1.72, z0=0., g=.032)
floor("owf", -5.6, 5.4, -5.4, YW + .1, T.toon("ow_floor", "#ffffff", tex=boards("owfl", "#b8703e", "#6e3a28"), shadow=SH))
WD = mk("owwd", "#8a4a2c", shade=(.62, .52, .70), gloss=.25); CRM = mk("owcr", "#fff0d0", shade=(.74, .66, .80)); ib("owsk", 11, .10, .20, (-.1, YW - .02, .09), WD, .015, .008); ib("owrl", 11, .07, .07, (-.1, YW - .015, 2.62), WD, .015, .007); ib("owcn", 11, .22, .2, (-.1, YW - .06, 3.82), CRM, .03, .009)
rugell("owr", -1.35, -.62, 1.55, .86, ((1., "#8a2f4a"), (.93, "#ffc85a"), (.87, "#b8405a"), (.55, "#d85a6a"), (.51, "#b8405a")))
rugell("owr2", 2.2, -.75, 1.9, .80, ((1., "#2f5a8a"), (.94, "#ffc85a"), (.89, "#3f74a8"), (.58, "#5a92c4"), (.54, "#3f74a8")))
def night(d, S):
    w, h = S; gradient(d, S, "#2a2f78", "#5a4aa0", "#b0709a"); d.ellipse((w * .58, h * .12, w * .80, h * .12 + w * .22), fill="#fff0b8"); d.polygon([(0, h), (0, h * .62), (w * .22, h * .46), (w * .44, h * .62), (w * .44, h)], fill="#2a2450"); d.polygon([(w * .5, h), (w * .5, h * .72), (w * .76, h * .54), (w, h * .70), (w, h)], fill="#322a5e"); [d.rectangle((w * x, h * y, w * x + 34, h * y + 44), fill="#ffc95a") for x, y in ((.14, .70), (.27, .70), (.68, .78), (.82, .78))]; d.rectangle((w * .30, h * .40, w * .37, h * .56), fill="#2a2450")
window("own", -3.15, 1.75, 1.05, 1.35, YW, tex("ow_out", (800, 1000), night), WD, 1.62, 1, 1)
for s in (-1, 1): cloth(f"owc{s}", -3.15 + s * .72 - .19, -3.15 + s * .72 + .19, YW - .19, .72, 2.62, 3, .036, mk("owcur", "#2f7a8a", shade=(.62, .60, .80)), .009)
hrod("owrd", V((-4.2, YW - .19, 2.66)), V((-2.1, YW - .19, 2.66)), .026, GLD2, .006)
framed("owp1", tex("ow_p1", (420, 520), lambda d, S: (gradient(d, S, "#7ab0d8", "#e8d8a0"), d.ellipse((60, 260, 520, 700), fill="#5a9a5a"), d.ellipse((-160, 330, 260, 760), fill="#3f8050"), d.rectangle((210, 200, 290, 300), fill="#f0e0c0"), d.polygon([(195, 205), (250, 150), (305, 205)], fill="#c8483a"))), .56, .68, (-.55, YW, 2.02), "#c98a2a", .06)
framed("owp2", tex("ow_p2", (520, 420), lambda d, S: (gradient(d, S, "#ffb870", "#ff7a6a"), d.rectangle((0, 270, 520, 420), fill="#3a5a9a"), d.polygon([(180, 270), (260, 90), (260, 270)], fill="#fff2d8"), d.polygon([(275, 270), (275, 130), (350, 270)], fill="#ffe0b0"), d.polygon([(150, 280), (380, 280), (340, 330), (190, 330)], fill="#7a3a2a"))), .74, .56, (.85, YW, 2.05), "#c98a2a", .06)
framed("owp3", tex("ow_p3", (420, 520), lambda d, S: (gradient(d, S, "#5a4a8a", "#8a6ab0"), d.ellipse((120, 110, 300, 310), fill="#fff4e4"), d.polygon([(70, 520), (120, 340), (300, 340), (350, 520)], fill="#2f8a6a"), d.rectangle((110, 90, 310, 135), fill="#2a2240"), d.rectangle((150, 20, 270, 100), fill="#2a2240"), d.ellipse((165, 185, 185, 215), fill="#2a2240"), d.ellipse((235, 185, 255, 215), fill="#2a2240"), d.line((160, 255, 260, 255), fill="#6a4a3a", width=18))), .56, .68, (2.15, YW, 2.06), "#c98a2a", .06)
framed("owp4", tex("ow_p4", (520, 420), lambda d, S: (gradient(d, S, "#bfe0c0", "#f4e8b8"), [d.ellipse((x - 46, y - 46, x + 46, y + 46), fill=c) for x, y, c in ((170, 150, "#ff6a5a"), (260, 110, "#ffc23a"), (350, 160, "#e85a9a"), (260, 200, "#ff8a4a"))], d.polygon([(190, 250), (330, 250), (300, 380), (220, 380)], fill="#3f6ab8"))), .74, .56, (3.45, YW, 2.05), "#c98a2a", .06)
pendant("owl", (-.55, -.05, 2.66), 1.4, "#3f9a7a", 1.05); pendant("owl2", (2.55, -.05, 2.70), 1.4, "#3f9a7a", 1.05)
# a cupboard at the far left and a plant stand at the far right close the picture
ib("owcb", .95, .42, 1.0, (-4.45, YW - .26, .50), WD, .02, .009); [ib(f"owcd{i}", .40, .03, .74, (-4.45 + s * .22, YW - .49, .50), mk("owcd", "#a85a34", shade=(.62, .52, .70)), .02, .006) for i, s in enumerate((-1, 1))]; pot("owpt", (4.35, YW - .42, 0), 1.7, "#c8503a", "#3f9a5a", 11, 8); pot("owpt2", (-4.45, YW - .28, 1.0), .9, "#3f7ab8", "#3f9a5a")
# coal scuttle
SC = _em("scut"); SC.location = (-1.02, -.62, .022); A(SC, lathe("scb", [(0, 0), (.10, 0), (.15, .20), (.165, .20), (.165, .215), (.135, .215), (.09, .03), (0, .03)], mk("scm", "#c8743a", shade=(.62, .52, .70), gloss=.5), "noline", 30), .009); CO = mk("coal", "#3a3654", shade=(.60, .56, .80), gloss=.4)
def lump(name, r, seed): R = random.Random(seed); bm = T.bm_sphere(1, 7, 5); [setattr(v, "co", v.co * r * R.uniform(.78, 1.12)) for v in bm.verts]; o = T.mesh_obj(name, bm, CO, "noline", smooth=False); _hull(o, .008, taper=0); return o
for i, (x, y, z) in enumerate(((0, 0, .21), (.07, .03, .20), (-.07, .02, .205), (.01, -.07, .20), (.02, .07, .22))): o = lump(f"cl{i}", .058, i); o.parent = SC; o.location = (x, y, z)
q = torus("schd", .15, .010, (0, 0, .21), (1.25, 0, 0), INKM, c="noline", seg=30, rs=6); q.parent = SC
SV = Stove(); CS = mk("stove", "#5a5f86"); PI = tubeobj("pipe", [V(q) for q in ((0, 0, 1.0), (0, 0, 1.6), (0, 0, 1.98), (0, .05, 2.10), (0, .17, 2.15), (0, .45, 2.15), (0, .72, 2.15))], .075, CS, .010, SV.root, 18); [setattr(torus(f"pir{z}", .080, .016, (0, 0, z), (0, 0, 0), GLD2, c="noline", seg=30, rs=8), "parent", SV.root) for z in (1.30, 1.72)]
q = lathe("picol", [(0, 0), (.145, 0), (.145, .035), (.10, .05), (0, .05)], CRM, "noline", 30); q.location = (SX, YW, 2.15); q.rotation_euler = X90; _hull(q, .008, taper=0)
CT = Cat("cat", "#fff0dc"); PA = oldpa(); finish_uv()
sooty([m for m in bpy.data.materials if m.name != "ow_wall"], ORG)
# ---------------- clean things
WI, M0, M1 = wiper(), mover(0, "m0"), mover(1, "m1"); DM = dmat("roll", PALE, .15); DR = Dough("roll", .17, mat=DM, ol=.009, n=18); HT = Heater(); TN = tin("tn", .085, .17); bl = tubeobj("bail", [V((.092 * math.cos(math.pi * i / 14), 0, .135 + .115 * math.sin(math.pi * i / 14))) for i in range(15)], .006, INKM, 0, TN); BAIL = .25; LW = lambda p: V((WI.x + p[0] * math.cos(WI.yaw) - p[1] * math.sin(WI.yaw), WI.y + p[0] * math.sin(WI.yaw) + p[1] * math.cos(WI.yaw), WI.z + p[2])); TW = stars(8, "os"); TW2 = stars(9, "o2"); SH_ = _em("shov"); A(SH_, rod("shr", V((-.02, 0, 0)), V((.42, 0, 0)), .014, WOODP, c="noline"), .006); A(SH_, box("shb", .17, .15, .022, (.49, 0, -.012), mk("shm", "#c8cde0", gloss=.6), .012), .007); LC = lump("lc", .062, 9)
PF = [puffball(f"pf{i}", [(0, 0, 0, .16), (.13, .02, -.03, .11), (-.12, .02, -.02, .115), (.02, -.04, .12, .10), (.05, -.07, -.07, .09)], mk("owpf", "#4a4460", shade=(.66, .60, .84)), .012, 1., 16) for i in range(9)]; SP = [lump(f"sp{i}", .022, 20 + i) for i in range(12)]
GI = Go([(2.75, -.10), (1.2, .06), (.50, .40)], 238, 264, .34); GR = Go([(.50, .40), (2.95, .40)], ROLL0, ROLL1, .27, .10); GB = Go([(2.95, .40), (2.4, -.02), (.4, -.14), (-.12, -.16)], 397, 459, .40, .08)
GP = Go([(.62, -.05), (-.2, -.02), (-1.02, -.02)], 404, 432, .38, .12); OUT = [(SX, SY), (-1.95, -.42), (-2.7, -.86), (-5.3, -1.0)]; GS = Go(OUT, LIFT, 440, .36, .10)
def roll(f):
    """roll position and the wiped path"""
    d = GR.dist(f); x = .50 + d + .46; hit = ss((f - 262) / 7); zz = lambda x: 1.02 + .10 * math.sin((x - .96) * 2.6) * ss((x - .96) / .5); return x, zz(x), hit, [([(lerp(.96, x, i / 24), zz(lerp(.96, x, i / 24))) for i in range(25)], .31)] if f >= 269 else []
K = [(118, (.84, .40, 1.345), (.84, 1., 1.345), 42), (128, (.40, -.70, 1.20), (.25, 1., 1.14), 45), (148, (-1.16, -3.25, 1.12), (-1.27, .2, .92), 48), (180, (-1.22, -3.05, 1.06), (-1.32, .2, .90), 48), (206, (-1.24, -2.92, 1.04), (-1.33, .2, .90), 48), (226, (-1.20, -3.45, 1.14), (-1.29, .2, .98), 48), (243, (-.80, -3.30, 1.12), (-.85, .2, .97), 48), (264, (.72, -2.45, 1.05), (.74, .7, .92), 47), (285, (1.12, -2.05, 1.04), (1.20, .8, .94), 47), (318, (2.00, -2.00, 1.06), (2.08, .8, .94), 47), (344, (2.92, -2.10, 1.06), (2.92, .8, .95), 47), (364, (2.88, -2.85, 1.10), (2.86, .8, .98), 48), (383, (2.80, -3.10, 1.12), (2.76, .8, .99), 48), (397, (1.10, -3.35, 1.12), (.85, .5, .97), 48), (409, (-1.30, -3.45, 1.12), (-1.48, .2, .94), 48), (422, (-1.52, -3.45, 1.10), (-1.62, .2, .92), 48), (440, (-1.14, -3.20, 1.06), (-1.18, .1, .87), 48), (460, (-.80, -3.25, 1.05), (-.78, .1, .88), 48), (474, (-.66, -2.75, .98), (-.64, .0, .80), 47), (488, (-.405, -.88, .36), (-.405, -.30, .345), 40)]
def anim(f):
    C.ARM_L = .25; t = f; [show(q, 0) for q in (*TW, *TW2)]; [on(q, 0) for q in (*PF, *SP, LC, SH_, DR.root, TN, HT.root)]; X = lerp(5.6, -6.0, clamp((f - SW0) / (SW1 - SW0))) if f >= SW0 else 99.
    soot(-2. if f < BANG else 7.4 * eo((f - BANG) / 26, 2) - .2, X); x, z, hit, path = roll(f); WL.wipe(path)
    # ---------------- stove
    tr = ss((f - TREM) / 22) * (f < BANG); sw = bump(f, BANG, 6); d = GS.dist(f); sp = GS.pos(d); up = .16 * ss((f - LIFT + 5) / 6); sh = .012 * tr * math.sin(f * 2.3)
    SV.root.location = (sp.x + sh, sp.y, up + .012 * abs(math.sin(f * .75)) * (f > LIFT)); SV.root.rotation_euler = (0, .05 * tr * math.sin(f * 1.9), 0); SV.root.scale = (1 + .10 * tr * (.6 + .4 * math.sin(f * 1.1)) + .10 * sw, 1 + .10 * tr + .10 * sw, 1 - .05 * tr * math.sin(f * 1.1) - .10 * sw); on(SV.root, f < 441)
    fl = 1 if f < BANG else 0; show(SV.gl, (.34 + .04 * math.sin(f * .7) + .16 * bump(f, COAL + 3, 9) + .18 * tr) if fl else 0)
    # ---------------- old man: feeds the stove
    if f < 330:
        sc = ss((f - 150) / 8); thr = ss((f - COAL + 5) / 6); bk = ss((f - COAL - 8) / 10); tip = V((-1.06, -.60, .30)).lerp(V((-1.13, -.66, .52)), sc).lerp(V((-1.42, -.20, .50)), thr).lerp(V((-1.30, -.52, .10)), bk); h1 = V((PX - .04, PY - .18, .66)).lerp(V((PX - .13, PY - .10, .66)), thr * (1 - bk)).lerp(V((PX - .20, PY - .22, .60)), bk); d_ = (tip - h1).normalized(); on(SH_, 1); SH_.location = h1; SH_.rotation_euler = d_.to_track_quat("X", "Z").to_euler()
        if f < BANG: PA.at(PX, PY, -62 + 14 * bk); e = pick(f, "happy", (COAL - 4, "grin"), (TREM + 1, "pt_huh"), (TREM + 14, "worried")); hy = .28 + .25 * bk; hn = .10 * (1 - bk); ht = .05 * math.sin(f * .3)
        else: u = ss((f - BANG) / 4); PA.at(PX, PY, lerp(-48, -14, ss((f - BANG - 3) / 8))); e = pick(f, "shock", (BANG + 26, "pt_fear"), (BANG + 40, "nervous")); hy = lerp(.53, -.10, u); hn = 0; ht = .05 * math.sin(f * .3)
        jp = bump(f, BANG + 1, 9); q_ = -.12 * jp
        PA.pose(f, e, nb=f > TREM, armR=h1 + d_ * .23, armL=h1 + d_ * .03, head_yaw=hy, head_nod=hn, head_tilt=ht, lean=.10 * thr * (1 - bk) + q_, bob=.06 * jp)
        if f < COAL + 4: on(LC, 1); c0 = h1 + d_ * .49 + V((0, 0, .05)); LC.location = c0.lerp(V((SX, -.02, .47)), ss((f - COAL + 1) / 4)); LC.rotation_euler = (f * .2 * (f > COAL), 0, 0); show(LC, (1 - ss((f - COAL - 1) / 3)) if f > COAL else 1)
    else:
        PA_y = GP.pos(GP.dist(f)); dn = ss((f - 430) / 8); H = V((SX, SY - .02, 0)); hv = V((PA_y.x - .40, PA_y.y, .40)); hp = hv.lerp(H, dn); on(HT.root, 390 <= f); HT.root.location = hp; HT.root.rotation_euler = (0, 0, D2(lerp(-90, 0, ss((f - 422) / 14)))); g = ss((f - 441) / 4); rel = ss((f - 446) / 8); HT.lit(ss((f - GAS + 1) / 5)); on(HT.root, f >= 390)
        gx = HT.root.location; pr = V((SX + .24, SY - .17, .20)); aL = V((gx.x + .10, gx.y - .17, gx.z + .40)); aR = V((gx.x + .10, gx.y + .17, gx.z + .40)).lerp(V((gx.x + .30, gx.y - .05, gx.z + .46)), dn)
        kw = dict(expr=pick(f, "grin", (430, "ck_strain"), (GAS, "happy"), (GAS + 14, "dl_joy")), nb=True)
        if f < 431: GP.go(PA, f, -90, -90, armL=aL, armR=aR, head_yaw=.75, head_tilt=.05 * math.sin(f * .4), **kw)
        else: q = ss((f - 432) / 6) * (1 - rel); jo = abs(math.sin((f - 452) * .30)) * .05 * (452 < f < 474); PA.at(-1.02, -.02, lerp(-90, -28, ss((f - 446) / 9))); PA.pose(f, armL=aL.lerp(V((SX + .30, SY - .19, .50)), q).lerp(V((-.80, -.28, .98)), rel), armR=aR.lerp(V((-1.32, -.20, .92)), rel), head_yaw=lerp(.75, .10, rel), head_nod=.10 * q, lean=.42 * q, bob=jo, head_tilt=.06 * math.sin(f * .3), **kw) if f < 474 else PA.pose(f, "happy", nb=True, armL=(.20, .0, .56), armR=(-.20, 0, .56), head_yaw=.30, head_tilt=.05)
        if f >= 474: PA.pose(f, "happy", nb=True, armL=V((-.80, -.28, .98)).lerp(V((-.80, -.10, .56)), ss((f - 474) / 7)), armR=V((-1.32, -.20, .92)).lerp(V((-1.24, -.10, .56)), ss((f - 474) / 7)), head_yaw=.10, head_tilt=.06 * math.sin(f * .3))
    # ---------------- cat
    ju = bump(f, BANG + 1, 8); cx, cy = (-1.80, -.92) if f < 330 else (-1.42, -1.02); CT.pose(cx, cy, 28, f, look=.55 * (f < BANG) - .25 * (f > BANG), z=.022 + .16 * ju, sc_=1.15); on(CT.root, 1); on(SC, f < 330)
    # ---------------- the bang: puffs out of the door and past the pipe, bits of coal
    if BANG - 2 <= f < BANG + 34:
        for i, q in enumerate(PF): u = (f - BANG - (i % 3)) / 27; a = D2(200 - 20 * i); on(q, 0 < u < 1); r = eo(clamp(u), 3); q.location = V((SX - .10 + (.10 + .50 * r) * math.cos(a) * .85 - .12, SY - .30 - .30 * r, .62 + (.10 + .60 * r) * math.sin(a) + .30 * clamp(u) + .10)); show(q, 1.15 * min(1, 5 * u) * (1 - ss((u - .45) / .55)) if 0 < u < 1 else 0); q.rotation_euler = (0, i + .5 * u, 0)
        for i, q in enumerate(SP): u = (f - BANG) / 17; a = D2(205 - 21 * i); on(q, 0 < u < 1); q.location = V((SX - .15 + .95 * u * math.cos(a), SY - .34 - .7 * u, .5 + 1.5 * u * math.sin(a) * .8 - 1.0 * u * u))
    # ---------------- wiper
    C.ARM_L = .30
    if f < 236 : WI.at(9, 9, 0); WI.pose(f, "happy")
    else:
        dk = ss((f - ROLL0) / 80); setcol(DM, mixcol(PALE, "#4a4258", .92 * dk ** .7)); on(DR.root, 1); on(TN, 1); tilt = 0; sc = (.62, .62, 1.52); rz = 0
        LR, LT = V((.27, -.28, .74)), V((-.27, -.13, .50)); RX_ = .46          # where the roll and the tin hang, in her own axes
        if f < ROLL0:
            ar = ss((f - 261) / 8); W0 = V((.50 + RX_, YW - .125, 1.02)); kw = dict(expr=pick(f, "happy", (258, "ip_sly")), nb=True, head_yaw=lerp(.75, -.35, ss((f - 252) / 10)))
            GI.go(WI, f, -90, 60, 14, **kw); L = LW(LR).lerp(W0, ar); tl = LW(LT); GI.go(WI, f, -90, 60, 14, armL=L + V((-.03, -.105, .02)), armR=tl, **kw); tilt = .30 * (1 - ar)
        elif f < ROLL1 + 4:
            L = V((x, YW - .118, z)); rz = -(x - .96) / .105; pu = .5 + .5 * math.sin(f * .45); kw = dict(expr=pick(f, "ip_sly", (283, "happy"), (322, "dl_joy")), nb=True, head_yaw=-.62, head_tilt=.07 * math.sin(f * .28), lean=.07 + .05 * pu)
            GR.go(WI, f, 60, 90, 10, **kw); tl = LW(LT); GR.go(WI, f, 60, 90, 10, armL=L + V((-.03, -.105, .02)), armR=tl, **kw)
        else:
            off = ss((f - 352) / 9); W0 = V((2.95 + RX_, YW - .118, z))
            if f < 397: WI.at(2.95, .40, lerp(90, -12, ss((f - 352) / 9))); pz = dict(expr=pick(f, "dl_joy", (OFF - 1, "ck_awe"), (380, "dl_joy")), nb=True, head_yaw=lerp(-.62, .30, off), head_nof=0, head_tilt=.07 * math.sin(f * .28), bob=.03 * bump(f, OFF, 6)); pz.pop("head_nof"); up_ = V((.40, -.24, .80)) + V((0, 0, .08 * bump(f, OFF, 6)))
            else:
                a_ = ss((f - 462) / 9); pz = dict(expr=pick(f, "happy", (450, "smile"), (464, "pt_huh"), (CLEAN - 2, "worried")), nb=True, head_yaw=.75 * ss((f - 402) / 8) * (1 - a_) - .25 * a_, head_nod=.12 * a_); up_ = V((.40, -.24, .80)).lerp(LR, ss((f - 398) / 7)).lerp(V((.34, -.24, .78)), a_)
                if f < 459: GB.go(WI, f, -12, -75, 10, **pz)
                else: WI.at(-.12, -.16, lerp(-75, -6, a_))
            tl = LW(LT); L = W0.lerp(LW(up_), off); hL = (L + V((-.03, -.105, .02))).lerp(L + V((-.02, -.11, .0)), off); tilt = .30 * off + .08 * math.sin(f * .4) * off
            if 397 <= f < 459: GB.go(WI, f, -12, -75, 10, armL=hL, armR=tl, **pz)
            else: WI.pose(f, armL=hL, armR=tl, **pz)
        DR.at(L, (0, tilt, rz)); DR.shape(sc, 1.2, .07, [((1, .2, .3), .16, .16), ((-.6, .8, -.3), .16, .16), ((0, -1, -.5), .14, .14)]); TN.location = tl - V((0, 0, BAIL - .004)); TN.rotation_euler = (0, 0, .2)
    # clean path glitters, then the whole room
    if OFF - 8 <= f < 396: [(setattr(q, "location", (1.0 + .27 * i, YW - .14, 1.02 + .16 * math.sin(i * 2.2))), show(q, .062 * math.sin(math.pi * clamp((f - OFF + 6 - i * 1.5) / 13)))) for i, q in enumerate(TW)]
    if f >= SW1 - 6: [(setattr(q, "location", ((-2.45, -1.55, -.35, .2, -2.0, -.75, -1.15, -.1, -2.7)[i], YW - .14, (1.45, 1.75, 1.35, .75, .85, 1.62, 1.35, 1.72, 1.80)[i])), show(q, .070 * math.sin(math.pi * clamp((f - 420 - (i * 7) % 31) / 15) if f < 462 else math.pi * clamp((f - 463 - (i * 2) % 7) / 15)))) for i, q in enumerate(TW2)]
    # ---------------- movers carry the stove out
    C.ARM_L = .25
    for i, (m, s) in enumerate(((M0, -1), (M1, 1))):
        if f < 392 or f > 442: m.at(9 + i, 9, 0); m.pose(f, "neutral"); continue
        ox = -.62 if s < 0 else .62; pt = [(SX + ox * .93, SY + (.10 if s < 0 else -.40))] ; g = SV.root.matrix_world.translation; gp = V((sp.x + s * .335, sp.y, up + .66))
        if f < LIFT:
            En = Go([(-3.6 if s < 0 else -2.1, -1.2 if s < 0 else -1.9), (-2.5 if s < 0 else -1.35, -.3 if s < 0 else -.75), (SX + s * .60, SY - .05)], 386, LIFT - 1, .40); En.go(m, f, 60 if s < 0 else 20, 90 * -s, expr="grin", nb=True)
        else:
            q = V((sp.x + s * .60, sp.y - .05, 0)); m_ = GS; lean = -.10; wk(m, f, q.x, q.y, -90 * s, d, min(ss((f - LIFT) / 4), 1), .30, back=s < 0, expr="ck_strain", nb=True, armL=gp + V((0, -.04 if s < 0 else .05, -.02)), armR=gp + V((0, .05 if s < 0 else -.04, -.02)), head_yaw=(-.5 if s < 0 else .5), lean=lean)
    camk(f, K, 7)
KICKS += [(COAL + 3, .4), (BANG + 1, 1.6), (OFF, .5), (LIFT, .4), (GAS, .4), (CLEAN, .3)]
if __name__ == "__main__": run2(anim)
