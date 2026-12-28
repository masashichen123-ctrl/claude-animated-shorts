# The laboratory at night. 0-424 "This bell has been ringing since 1840 ... Left. Right. Left. Right."   1297-1530 "You can't even HEAR it! ... it's STILL going!" (runs back into frame 0)
import os; os.environ["BLIGHT"] = "lab"
from okit import *; from okit import _em, _hull
NOB, GRAB, BELL, BALL, HEAR, TWO, LAY, NOH, NOU, STILL = 128, 140, 273, 343, 1314, 1349, 1359, 1399, 1431, 1502; YB = 2.6; TZ = .36; ST = .10
# ---------------- set: a cool blue room, a tall window on the towers of the town, one warm lamp
def parq(d, S):
    w, h = S; n = 6; q = w / n; d.rectangle((0, 0, w, h), fill="#3a2f78")
    for i in range(n):
        for j in range(n):
            x, y = i * q, j * q; c = ("#5a4aa8", "#514299")
            for k in range(3): d.rectangle((x + k * q / 3 + 3, y + 3, x + (k + 1) * q / 3 - 3, y + q - 3) if (i + j) % 2 else (x + 3, y + k * q / 3 + 3, x + q - 3, y + (k + 1) * q / 3 - 3), fill=c[(k + i) % 2])
def paper(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#2a56b8"); q = w / 5
    for i in range(-1, 6):
        for j in range(5): x, y = (i + .25 + .5 * (j % 2)) * q, (j + .5) * h / 5; c = "#3565cc"; d.ellipse((x - 24, y - 50, x + 24, y + 50), fill=c); d.ellipse((x - 52, y - 8, x - 12, y + 40), fill=c); d.ellipse((x + 12, y - 8, x + 52, y + 40), fill=c); d.ellipse((x - 8, y - 8, x + 8, y + 8), fill="#7fb0f0")
wb("floor", 14, 8, .1, (0, .6, -.05), ot("parq", tex("ob_parq", (1200, 1200), parq)), 2.4, c="noline"); WALL = ot("paper", tex("ob_paper", (1000, 1000), paper)); HOLE = (.98, .78, 1.30, 2.62); wallbits("wl", -6, 6, 0, 5.4, YB, WALL, 2.0, HOLE); IVO = om("ivory", "#e8e6ff", shade=(.66, .66, .92)); archframe("wf", HOLE, YB - .01, IVO)
hb("dado", 13, .07, .86, (0, YB - .02, .43), om("dado", "#2b2f86"), .01, .010); hb("dadt", 13, .12, .07, (0, YB - .03, .89), BRASD, .015, .008); hb("skrt", 13, .11, .16, (0, YB - .04, .08), om("skirt", "#1f2468"), .015, .009); [hb(f"dp{i}", .62, .03, .52, (-3.6 + .8 * i, YB - .058, .47), om("dadop", "#353a9c"), .012, .007) for i in range(10)]; hb("corn", 13, .30, .20, (0, YB - .10, 4.35), IVO, .04, .010)
def night(d, S):
    w, h = S; grad(d, S, "#142058", "#2f49a8", "#6f7fe0", "#c8a8f0"); R_ = random.Random(3)
    for i in range(60): x, y, r = R_.random() * w, R_.random() * h * .5, R_.uniform(1.5, 4.5); d.ellipse((x - r, y - r, x + r, y + r), fill="#fff6d8")
    x, y, r = w * .37, h * .22, 105; d.ellipse((x - r - 34, y - r - 34, x + r + 34, y + r + 34), fill="#3f59b8"); d.ellipse((x - r, y - r, x + r, y + r), fill="#fff3c4"); [d.ellipse((x + a - b, y + c - b, x + a + b, y + c + b), fill="#f0dc9a") for a, c, b in ((-38, -20, 24), (30, 34, 18), (22, -46, 12))]
    for cx, cy, r in ((.12, .36, 60), (.20, .345, 78), (.29, .365, 54), (.70, .30, 58), (.79, .285, 76), (.89, .305, 56)): d.ellipse((w * cx - r * 1.5, h * cy - r * .5, w * cx + r * 1.5, h * cy + r * .5), fill="#5a70cc")
    def tower(x, w0, top, base, c, k=0):
        X = lambda v: v * w; Y = lambda v: v * h; d.rectangle((X(x - w0), Y(top), X(x + w0), Y(base)), fill=c); sp = w0 * 2.6
        if k == 0: d.polygon([(X(x - w0), Y(top)), (X(x), Y(top - sp * 1.9)), (X(x + w0), Y(top))], fill=c); [d.polygon([(X(x + s * w0) - 7, Y(top)), (X(x + s * w0), Y(top - sp * .55)), (X(x + s * w0) + 7, Y(top))], fill=c) for s in (-1, 1)]
        elif k == 1: d.pieslice((X(x - w0 * .92), Y(top) - X(w0) * 1.05, X(x + w0 * .92), Y(top) + X(w0) * 1.05), 180, 360, fill=c); d.rectangle((X(x) - 13, Y(top) - X(w0) * 1.4, X(x) + 13, Y(top) - X(w0)), fill=c); d.polygon([(X(x) - 13, Y(top) - X(w0) * 1.4), (X(x), Y(top) - X(w0) * 1.75), (X(x) + 13, Y(top) - X(w0) * 1.4)], fill=c)
        else: [d.polygon([(X(x + s * w0) - 9, Y(top)), (X(x + s * w0), Y(top - .05)), (X(x + s * w0) + 9, Y(top))], fill=c) for s in (-1, -.33, .33, 1)]
        for a in range(3 if k != 1 else 5):
            for b in range(4): n_ = 3 if k != 1 else 5; xx = X(x - w0 + 2 * w0 * (a + .5) / n_); yy = Y(top + .025 + b * .045); d.rounded_rectangle((xx - 8, yy, xx + 8, yy + 30), 8, fill="#ffd86a" if R_.random() < .42 else "#24306e")
    for a in ((.06, .045, .50, 1, "#4a5cb8", 0), (.94, .05, .47, 1, "#4a5cb8", 0), (.60, .04, .46, 1, "#4a5cb8", 2)): tower(*a)
    for a in ((.40, .125, .60, 1, "#34429a", 1), (.17, .055, .53, 1, "#34429a", 0), (.72, .062, .55, 1, "#34429a", 0), (.88, .07, .62, 1, "#2f3a90", 2)): tower(*a)
picture("view", tex("ob_view", (1100, 1500), night), 3.5, 4.8, (.98, YB + 2.1, 2.45))
RF = om("roofn", "#3a2f80", shade=(.66, .60, .88)); RG = T.flat("ob_lit", "#ffd86a", 1.1)
for i, (x, z, w) in enumerate(((.10, 1.62, .95), (1.07, 1.50, 1.0), (1.96, 1.66, .85))): prism(f"rf{i}", [(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, z - .30), (x, z), (x - w / 2, z - .30)], YB + 1.3 + .12 * i, .3, RF, None, .012); hb(f"rc{i}", .10, .12, .34, (x + w * .27, YB + 1.12 + .12 * i, z - .02), RF, .01, .010); hb(f"rw{i}", .13, .03, .17, (x, YB + .995 + .12 * i, z - .27), RG, .01, .008)
# the pigeon on the sill outside
PG = _em("pg"); PG.location = (1.20, YB + .29, 1.36); PGM = om("pig", "#a9b4dc", shade=(.62, .60, .86)); blob("pgb", [((0, .02, .085), (.075, .105, .070), (.35, 0, 0)), ((0, .115, .060), (.045, .085, .022), (.15, 0, 0))], PGM, .008, PG); PH_ = _em("ph"); PH_.parent = PG; PH_.location = (0, -.055, .145); ell_("phb", (.050, .050, .052), (0, 0, .025), om("pig2", "#6f86c8", shade=(.60, .58, .86)), .008, PH_); lth("phk", [(0, -.045), (.012, 0), (0, .01)], om("beak", "#ffb03a"), (0, -.045, .018), .005, PH_, 10, rot=X90); PE = []
for q in (-1, 1): a = ell_(f"phe{q}", (.017, .010, .019), (q * .024, -.040, .037), T.flat("ob_ew", "#ffffff"), .004, PH_, None, 14, 10); b = ell_(f"php{q}", (.0085, .006, .010), (q * .022, -.049, .037), INKT, 0, PH_, None, 10, 8); PE.append(b); hrod(f"pgl{q}", V((q * .025, .02, .0)), V((q * .025, .02, .05)), .006, om("beak", "#ffb03a"), .004, PG)
UM = _em("um"); UM.parent = PG; UM.location = (.085, -.03, .10); UM.rotation_euler = (0, .10, 0); hrod("ums", V((0, 0, -.06)), V((0, 0, .235)), .005, BRASD, .004, UM); UC = _em("umc"); UC.parent = UM; UC.location = (0, 0, .235); UD = lathe("umd", [(.185, -.075), (.165, -.028), (.115, .010), (.055, .030), (0, .036), (0, .024), (.052, .018), (.110, -.002), (.158, -.040)], om("umr", "#ff3f4a", gloss=.3), "noline", 40, smooth=True); UD.parent = UC; UD.data.materials.append(om("umw", "#fff4e4")); _hull(UD, .007, taper=0)
for p in UD.data.polygons: p.material_index = int(math.floor((math.atan2(p.center.y, p.center.x) / math.tau + 1) * 8) % 2)
RAIN = []; RM = T.flat("ob_rain", "#cfe4ff", 1., .75); R_ = random.Random(5)
for i in range(46): o = hrod(f"rn{i}", V((0, 0, -.055)), V((-.012, 0, .055)), .0035, RM, 0); o.visible_shadow = False; RAIN.append((o, R_.uniform(.0, 1.96), R_.uniform(.55, 1.15), R_.random()))
# shelves, board, lamp, desk
shelf("s1", -1.32, YB, 1.42, 1.25, "bfgb", seed=2); shelf("s2", -1.32, YB, 1.98, 1.25, "jbfp", seed=5); shelf("s3", 2.68, YB, 1.55, 1.05, "fbj", seed=8); shelf("s4", -2.75, YB, 1.70, 1.2, "bgb", seed=11)
def board(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#1f6a5a"); c = "#e8fff0"; d.ellipse((90, 110, 210, 230), outline=c, width=9); d.line([(150, 230), (150, 420)], fill=c, width=9); d.rounded_rectangle((330, 90, 420, 400), 30, outline="#ffe27a", width=10); d.rounded_rectangle((500, 90, 590, 400), 30, outline="#ffe27a", width=10); [d.arc((x - 58, 400, x + 58, 520), 180, 360, fill=c, width=9) for x in (375, 545)]; f = ImageFont.truetype(FONT, 190); [d.text((x, 245), "?", font=f, fill="#ff9ab0", anchor="mm") for x in (375, 545)]; d.ellipse((446, 440, 476, 470), fill=c); d.line([(60, 560), (640, 560)], fill="#7fc8a8", width=5)
framed("bd", tex("ob_board", (700, 620), board), .98, .87, (2.68, YB, 2.35), "#a8602e")
LMP = _em("lmp"); LMP.location = (-.62, .95, 2.42); lth("lm0", [(.045, .20), (.075, .185), (.26, .02), (.27, 0), (.25, 0), (.06, .165)], om("lampg", "#ff8a2a", gloss=.5), (0, 0, 0), .010, LMP, 44); q = ell_("lm1", (.085,) * 3, (0, 0, .045), T.flat("ob_bulb", "#fff0a8", 1.5), 0, LMP); q.visible_shadow = False; hrod("lm2", V((0, 0, .18)), V((0, 0, 2.6)), .010, INKT, 0, LMP); [setattr(glow(f"lg{i}", (-.62, .95 + .32 * (i + 1), 2.40), r, "#ffc25a", a), "visible_shadow", False) for i, (r, a) in enumerate(((.62, .50), (1.35, .26)))]
rug("rg", 0, .15, 1.75); plinth("pl", 0, 0); hb("bench", 2.7, .44, .06, (0, 1.06, .43), WOODD, .012, .010); [hb(f"bl{i}", .09, .36, .41, (x, 1.06, .21), WOODD, .012, .010) for i, x in enumerate((-1.22, -.42, .42, 1.22))]; hb("step", .74, .36, ST - .01, (0, .56, (ST - .01) / 2 + .004), om("stp", "#e8683a"), .012, .009)
hb("dk", 1.1, .7, .06, (-2.45, 1.75, .72), WOODD, .012, .010); [hb(f"dkl{i}", .08, .6, .69, (x, 1.75, .35), WOODD, .012, .009) for i, x in enumerate((-2.92, -1.98))]; shelf("dks", -2.45, 1.86, .725, .9, "fj", seed=4)
o = hb("ch", .5, .46, .06, (2.35, 1.6, .45), om("chr", "#ff5f7a"), .015, .010); [hrod(f"chl{i}", V((2.35 + a * .2, 1.6 + b * .18, .44)), V((2.35 + a * .22, 1.6 + b * .2, .01)), .020, WOODD, .007) for i, (a, b) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1)))]; hb("chb", .5, .06, .55, (2.35, 1.81, .78), om("chr", "#ff5f7a"), .02, .010)
finish_uv()
# ---------------- cast and props
B = Bell("bl_"); B.put(0, 0, TZ); PI, PR, AD, GU = pip(), prof(), ada(), gus(); MG = Lens(); SD = driver_(); MK = [ring3("mk0"), ring3("mk1")]; STR = stars(7); WV = [waves(f"wv{i}", w=.055) for i in range(4)]
FLS = [torus(f"fls{i}", r, .0065, (0, 0, 0), (0, 0, 0), T.flat("ob_flash", "#fffbd0", 1.2), c="noline", seg=60, rs=8) for i, r in enumerate((.234, .265))]; [setattr(o, "visible_shadow", False) for o in FLS]
TP = _em("trp"); lth("trp0", [(.013, 0), (.016, .03), (.018, .16), (.032, .24), (.070, .31), (.098, .345), (.088, .345), (.062, .30), (.020, .22), (0, .20)], BRASS, (0, 0, 0), .007, TP, 32); torus("trp1", .018, .006, (0, 0, .02), (0, 0, 0), BRASD, c="noline", seg=20).parent = TP
TP.scale = (.8,) * 3; TL = .276
SWT = [ell_(f"sw{i}", (.014, .011, .020), (0, 0, 0), T.flat("ob_sweat", "#8fd8ff"), .005, None, None, 12, 10) for i in range(6)]
def grip(o, a, s, d, off=0.): bpy.context.view_layer.update(); p = a.ch.hand_world(s); point_(o, p - V(d).normalized() * off, d)
def lens_at(a, c, x, z, on=True, face=None): bpy.context.view_layer.update(); MG.hold(a.ch.hand_world("L"), c, face or cam.matrix_world.translation); MG.look(x, z, on)
def eyep(a, x=.112, z=.01, y=-.34): bpy.context.view_layer.update(); return a.ch.head.matrix_world @ V((x, y, z))
def lens_grip(c, hand=V((.27, .22, .98))): return c + (hand - c).normalized() * (MG.L + MG.R)
PATH0 = [(-60, (.10, -1.60, 1.10), (.03, 0, .96), 45), (0, (.02, -1.52, 1.06), (.03, 0, .965), 45), (28, (-.08, -1.66, 1.02), (.02, 0, .93), 45), (46, (-.12, -2.12, 1.00), (.0, 0, .755), 45), (58, (-.12, -2.20, 1.00), (.0, 0, .77), 45), (84, (-.05, -2.40, 1.06), (-.02, 0, .88), 45), (112, (.02, -3.45, 1.20), (-.02, .2, .98), 45), (140, (.06, -3.80, 1.24), (-.02, .3, 1.02), 45), (182, (.16, -3.35, 1.36), (.02, .4, 1.10), 45),
         (206, (.62, -2.20, 2.10), (.62, 1.6, 1.86), 45), (230, (1.02, -.62, 2.38), (1.02, 2.6, 2.34), 45), (250, (1.12, .20, 2.06), (1.10, 2.6, 1.86), 45), (263, (1.02, .10, 1.98), (1.02, 2.4, 1.80), 45), (284, (.22, -1.85, 1.16), (.06, 0, .74), 45), (304, (-.03, -1.30, .76), (.0, 0, .60), 45), (343, (.03, -.74, .60), (.0, 0, .545), 42), (360, (.02, -.90, .64), (.0, 0, .56), 43), (378, (-.10, -2.50, 1.08), (0, .2, 1.02), 45), (400, (.10, -2.90, 1.18), (0, .3, 1.06), 45), (428, (.02, -3.10, 1.22), (0, .3, 1.08), 45)]
PATH1 = [(1280, (-.50, -3.85, 1.30), (-.17, .1, 1.04), 45), (1298, (-.40, -3.78, 1.28), (-.16, .1, 1.04), 45), (1328, (-.18, -3.45, 1.18), (-.10, .1, 1.02), 45), (1350, (.26, -1.30, .80), (.10, 0, .64), 45), (1374, (.34, -1.28, .74), (.09, 0, .635), 45), (1398, (.18, -3.50, 1.14), (-.01, .3, 1.06), 47), (1424, (.02, -3.84, 1.26), (-.01, .3, 1.10), 47), (1454, (-.12, -3.74, 1.28), (-.01, .3, 1.11), 47), (1478, (-.10, -2.40, 1.20), (.02, .2, 1.05), 45), (1504, (.08, -1.72, 1.12), (.03, 0, .97), 45), (1531, (.02, -1.52, 1.06), (.03, 0, .965), 45), (1591, (-.09, -1.80, 1.0), (.02, 0, .90), 45)]
def view(f, P, fx, sw=0.):
    v = gpos(f, P); s_ = V((.10 * fx * sw, 0, 0)); a = (V(v[:3]) + s_, V(v[3:6]) + s_ * .35, v[6]); cams(f, [(f - 1, 0, f + 1, *a, *a, 0, 9, (0, .1, .8), 0)]); B.face()
def jump(f, a, b, p, q, h):
    u = clamp((f - a) / (b - a)); r = V(p).lerp(V(q), ss(u) * .5 + u * .5); return r + V((0, 0, 4 * h * u * (1 - u)))
def anim(f):
    B.run(f); x, since, side = swing(f); fx = follow(f); lk = eye3(fx); w = math.sin(f * .16); [show(o, 0) for o in (*STR, *WV, *SWT, *MK)]; [vis(o, False) for o in FLS]; vis(TP, False); on = 200 < f < 292; vis(PG, 190 < f < 300); g = f - N_ALL if f > 600 else f
    if since < 7 and (g < 60 or 268 < f < 425): m = MK[0 if side < 0 else 1]; m.location = B.w((side * .150, -.02, .20)); m.rotation_euler = (0, 0 if side > 0 else math.pi, 0); show(m, .9 * math.sin(math.pi * (since + .8) / 8.5))
    # rain and the pigeon's umbrella
    op = ss((f - 249) / 5); k = 1 + .22 * math.exp(-max(0, f - 253) / 4) * math.sin(max(0, f - 253) * .9); UC.scale = (lerp(.12, 1, op) * k, lerp(.12, 1, op) * k, lerp(2.3, 1, op)); PH_.rotation_euler = (-.10 * op, 0, .55 * math.sin(f * .11) * (1 - op) + .25 * op); PG.scale = (1.25,) * 3
    for o, X, Y, r in RAIN: a = ss((f - 243) / 8); z = 3.5 - ((f * .085 + r * 2.5) % 2.5); o.location = (X + .11 * (z - 1), YB + Y, z); show(o, a if 243 < f < 300 else 0)
    if g >= 60 or f < 60: first(f, g, x, fx, lk, w) if f < 600 else last(f, g, x, fx, lk, w)
    else: last(f, g, x, fx, lk, w)
def people(f, g, fx):
    """the closing and opening pose of the curious one: glass before the eye, screwdriver in the other hand"""
    e = 1 - .10 * bump(g, 0, 30) ; return e
def hook(f, g, fx, lk, k=1., ex="tn_down"):
    """frame 0 and round it; k = how far the glass is up"""
    PI.at(.0, .54, 0, ST); c0 = V((.120, .16, 1.255)); w = math.sin(f * .13); c = c0 + V((.004 * math.sin(f * .21), 0, .006 * w)); h = lens_grip(c, V((.30, .22, .96))); return c, h
def first(f, g, x, fx, lk, w):
    tn = f >= 262; view(f, PATH0, fx, ss((f - 366) / 8))
    if not tn:
        lift = ss((f - 86) / 22); gr = f - GRAB; hit = max(0, gr); jt = .012 * math.sin(f * 1.9) * ss((f - GRAB) / 2) * (1 - ss((f - 172) / 14)); c, h = hook(f, g, fx, lk); c = c + V((jt * .5, 0, .012 * bump(f, GRAB, 5)))
        r0 = V((-.36, .28, .78)); r1 = V((-.355, .16, 1.035)); r2 = V((-.385, .20, 1.03)); hr = r0.lerp(r1, lift).lerp(r2, ss(gr / 5) if gr > 0 else 0) + V((jt, 0, jt * .6)); ex = "tn_down" if f < 30 else "rm_adore" if f < 84 else "ip_sly" if f < NOB + 4 else "pt_scream" if f < 164 else "nervous"
        nod = .16 - .06 * ss((f - 84) / 10) - .16 * ss((f - NOB) / 5); PI.pose(f, ex, armL=lens_grip(c, V((.30, .22, .96))), armR=hr, look=lk if f < 84 else 0, nb=f < 20 or ex in ("ip_sly", "pt_scream"), head_nod=nod, head_tilt=.03 * w + .06 * lift * (f < NOB), squash=1 - .05 * bump(f, GRAB, 4), head_yaw=.10 * fx * (f < 84) - .22 * ss((f - 84) / 10) * (1 - ss((f - NOB) / 5)), lean=.04)
        lens_at(PI, c, fx * .9 if f < NOB else .1 * math.sin(f * 1.3), -.75 if f < NOB else -.1); MG.p.scale = (1, 1, 1) if f < NOB else (lerp(1, .62, ss((f - NOB) / 4)),) * 3; tipd = V((.55, -.10, .06)).lerp(V((.9, -.10, -.02)), lift); grip(SD, PI, "R", V((.10, -.35, 1.)).lerp(tipd, lift))
        # the three others
        inn = 1 - ss((f - 90) / 20); IL = V((-.40 * inn, 0, 0)); wk = math.sin(math.pi * clamp((f - 90) / 20)) ** .6 if 90 < f < 110 else 0
        a = PR; u = clamp((f - NOB) / 12); p = IL + jump(f, NOB, GRAB, (-.82, .72, 0), (-.64, .50, .15), .16); a.at(p.x, p.y, lerp(28, 66, ss(u)), p.z + jt); bpy.context.view_layer.update(); wr = PI.ch.hand_world("R"); el = PI.ch.root.matrix_world @ PI.ch.joint["elbowR"].location; fa = wr.lerp(el, .30); fb = wr.lerp(el, .62); q = ss((f - NOB - 3) / 9); d = IL + V((-1.00, .52, .66 + .02 * w)); e_ = IL + V((-.65, .50, .72)); sc_ = bump(f, 122, 8)
        a.pose(f, "smile" if f < 114 else "shock" if f < NOB + 2 else "ck_strain" if f < 176 else "worried", armL=e_.lerp(V((-.61, .42, 1.02)), sc_).lerp(fa, q), armR=d.lerp(V((-1.04, .5, 1.02)), sc_).lerp(fb, q), legs=legsof(-.40 * inn, .20, wk) if u <= 0 else ((.075, .10 * math.sin(f * .9) * ss(u) + .10, .0), (-.075, -.10 * math.sin(f * .9) * ss(u) + .10, .0)), lean=.10 * ss(u), nb=f > 112, head_nod=.10 * ss(u))
        a = AD; p = -IL + jump(f, NOB + 1, GRAB + 1, (.80, .74, 0), (.63, .56, .06), .14); u = clamp((f - NOB - 1) / 12); a.at(p.x, p.y, lerp(-28, -62, ss(u)), p.z + jt); wl = PI.ch.hand_world("L"); ell = PI.ch.root.matrix_world @ PI.ch.joint["elbowL"].location; q = ss((f - NOB - 4) / 9)
        a.pose(f, "smile" if f < 116 else "pt_scream" if f < 160 else "worried", armR=(V((.63, .54, .74)) - IL).lerp(V((.60, .44, 1.02)), sc_).lerp(wl.lerp(ell, .45), q), armL=(V((.98, .58, .68)) - IL).lerp(V((1.02, .54, 1.02)), sc_).lerp(ell.lerp(wl, .12), q), legs=legsof(-.40 * inn, .20, wk) if u <= 0 else ((.075, .06 * math.sin(f * .8 + 1) + .08, 0), (-.075, -.06 * math.sin(f * .8 + 1) + .08, 0)), lean=.08 * ss(u), nb=f > 114)
        a = GU; d = .54 * ss((f - NOB + 4) / 15) - .34 * inn; mv = max(wk, bump(f, NOB + 3, 8)); q = ss((f - NOB - 4) / 8); hd = PI.ch.head.matrix_world; tp = [hd @ V((s_ * .115, .03, .235)) for s_ in (1, -1)]; walk(a, f, .90 - d, 1.02, lerp(-14, -70, mv) * (1 - q) - 14 * q, d, mv, .20, expr="bored" if f < 118 else "shock" if f < NOB + 2 else "pc2_yell" if f < 170 else "angry", armL=V((1.08 - d, .92, 1.12)).lerp(tp[0], q), armR=V((.72 - d, .92, 1.12)).lerp(tp[1], q), lean=.05 + .13 * q, nb=True, head_nod=.10 * q); a.z = 0
        lift_all(a, f)
        for i, o in enumerate(SWT):
            t = (f - GRAB - 4 * i) / 16
            if 0 < t < 1: s_ = (-1, 1)[i % 2]; o.location = V((s_ * (.27 + .16 * t), .42, 1.46 + .20 * t - .34 * t * t)); show(o, math.sin(math.pi * t) ** .5)
    else:                                                       # four heads follow the ball like at tennis
        yw = fx * .42; bbx = V((fx * .10, 0, .52))
        for i, (a, X, Y, Z, exs) in enumerate(((PI, -.265, .50, 0, "tn_down"), (AD, .275, .52, 0, "tn_down"), (PR, -.50, 1.02, .46, "pt_huh"), (GU, .50, 1.02, .46, "bs_huh"))):
            t = math.sin(f * .13 + i); a.at(X, Y, -X * 26, Z); y = -a.yaw + yw * (1.05 - .1 * i) * (f > 355) + (0 if f > 355 else .1 * t); hl, hr = V((X + .19, Y - .10, Z + .62)), V((X - .19, Y - .10, Z + .62))
            if a is PI: hl, hr = V((X + .13, Y - .23, .74)), V((X - .22, Y - .12, .70))
            a.pose(f, exs if f < 416 else "ck_dizzy" if i in (0, 2) else exs, armL=hl, armR=hr, look=lk if f > 355 else 0, head_yaw=y, head_nod=.15 if i < 2 else .20, head_tilt=.05 * fx * (f > 355), nb=i % 2 == 0 and f > 355)
        lens_at(PI, PI.ch.hand_world("L") + V((.12, -.05, -.32)), 0, 0, False); grip(SD, PI, "R", (-.15, -.25, 1.))
        if BELL - 2 <= f < 312:
            for i, (t0, sx) in enumerate(((BELL, -1), (BELL + 8, 1))): u = (f - t0) / 16; o = STR[i]; o.location = B.w((sx * .160, -.09, .215)); show(o, .055 * math.sin(math.pi * u)) if 0 < u < 1 else None; o.rotation_euler = (0, u * 1.4, 0)
        u = (f - BALL + 3) / 13; o = STR[2]; o.location = B.ballw(f) + V((.012, -.05, .014)); show(o, .026 * math.sin(math.pi * u)) if 0 < u < 1 else None; o.rotation_euler = (0, u * 1.4, 0)
    if 42 <= f < 60: u = (f - 42) / 17; o = STR[3]; o.location = (.188, -.365, .240); show(o, .042 * math.sin(math.pi * u)); o.rotation_euler = (0, u * 2, 0)
    if 104 <= f < 122: [(setattr(STR[4 + i], "location", B.w((sx * .125, -.10, .44))), show(STR[4 + i], .055 * math.sin(math.pi * (f - 104 - 3 * i) / 14)) if 0 < f - 104 - 3 * i < 14 else None) for i, sx in enumerate((-1, 1))]
def lift_all(a, f):
    """the guard stands on the bench"""
    a.ch.root.location.z = .46
def path2(f, K):
    """x, y, way walked, how much walking: K = (frame, x, y) with an eased walk between them"""
    d = 0; p = V((K[0][1], K[0][2])); m = 0
    for a, b in zip(K, K[1:]):
        t0, t1 = a[0], b[0]; u = clamp((f - t0) / (t1 - t0)); q = V((b[1] - a[1], b[2] - a[2])); p = V((a[1], a[2])) + q * ss(u) if u > 0 else p; d += q.length * ss(u); m = max(m, math.sin(math.pi * u) ** .6 if q.length > .01 and 0 < u < 1 else 0)
    return p.x, p.y, d, m
def last(f, g, x, fx, lk, w):
    view(f, PATH1, fx); vis(TP, f < 1506); w = math.sin(g * .13); t = f - 1531; hear = f < 1376; SH_ = ss((f - 1393) / 7) * (1 - ss((f - 1424) / 6)); SC = ss((f - 1426) / 7) * (1 - ss((f - 1460) / 8)); wt = ss((f - 1462) / 12); rub = math.sin(f * .75)
    # the curious one never puts the glass down
    PI.at(0, .54, 0, ST); c = V((.120 + .004 * math.sin(g * .21), .16, 1.255 + .006 * w)) + V((.035, 0, -.02)) * SH_; r0 = V((-.36, .28, .78)); hr = r0.lerp(V((-.46, .22, .98 + .02 * w)), SH_).lerp(V((-.335, .36, 1.30 + .012 * rub)), SC)
    ex = "bs_huh" if f < 1316 else "pt_huh" if f < 1386 else "confused" if f < 1429 else "rm_puzzle" if f < 1466 else "tn_down"; PI.pose(g, ex, armL=lens_grip(c, V((.30, .22, .96))), armR=hr, look=lk if wt > .5 else 0, nb=f > 1500, head_nod=.16 - .12 * (1 - wt), head_tilt=.03 * w * wt + (.10 * SH_ - .09 * SC), head_yaw=.10 * fx * wt, lean=.04, squash=1 - .03 * bump(f, 1399, 5)); lens_at(PI, c, fx * .9 * wt + (1 - wt) * .5 * math.sin(f * .09), lerp(-.35, -.75, wt)); grip(SD, PI, "R", V((.10, -.35, 1.)).lerp(V((-.35, -.2, .9)), max(SH_, SC)))
    # the professor with his ear trumpet
    a = PR; X, Y, d, m = path2(f, ((1376, -.785, .04), (1394, -.66, .34), (1462, -.66, .34), (1494, -1.04, .72))); out = ss((f - 1378) / 12); yw = lerp(24, 8, out); walk(a, f, X, Y, yw, d, m, .20, expr="ck_strain" if f < HEAR - 1 else "bs_huh" if f < 1380 else "confused" if f < 1428 else "rm_puzzle" if f < 1466 else "tn_awe")
    ear = V((X + .262, Y - .10, 1.085)); td = (V((-.300, -.04, .975)) - ear); hl0 = ear + td * .52; hl1 = V((X + .30, Y - .20, .92 + .02 * w)); hl = hl0.lerp(hl1, out); hr = V((X - .20, Y - .06, .70)).lerp(V((X - .32, Y - .14, .95)), SH_).lerp(V((X - .17, Y - .02, 1.36 + .012 * rub)), SC)
    a.pose(g, "ck_strain" if f < HEAR - 1 else "bs_huh" if f < 1380 else "confused" if f < 1428 else "rm_puzzle" if f < 1466 else "tn_awe", armL=hl, armR=hr, legs=legsof(d, .20, m), look=0 if hear or f < 1466 else lk, head_tilt=-.10 * (1 - out) + .12 * SH_ - .10 * SC, head_yaw=-.10 * (1 - out), lean=.03, nb=f < 1380); bpy.context.view_layer.update(); hd = a.ch.hand_world("L"); dd = td.normalized().lerp(V((.45, -.30, .85)).normalized(), out).normalized(); point_(TP, hd - dd * .52 * TL + V((0, -.012, 0)), dd)
    # the lady presses her ear to the glass
    a = AD; X, Y, d, m = path2(f, ((1376, .515, .0), (1394, .66, .32), (1462, .66, .32), (1494, 1.02, .74))); hl = V((X + .17, Y - .10, .70)).lerp(V((X + .32, Y - .14, .95)), SH_).lerp(V((X + .19, Y - .02, 1.36 + .012 * rub)), SC); hr = V((.285, -.09, .80)).lerp(V((X - .16, Y - .14, .72)), out).lerp(V((X - .27, Y - .18, .92)), SH_)
    a.at(X, Y, lerp(-10, -8, out)); a.pose(g, "ck_strain" if f < HEAR + 1 else "neutral" if f < 1380 else "cr_peek" if f < 1398 else "confused" if f < 1430 else "rm_puzzle" if f < 1466 else "tn_awe", armL=hl, armR=hr, legs=legsof(d, .20, m), look=lk if f >= 1466 else 0, head_tilt=.12 * (1 - out) - .12 * SH_ + .08 * SC, lean=.02, nb=f < 1380)
    # the guard on the bench behind cups his ear
    a = GU; X, Y, d, m = path2(f, ((1376, .36, 1.02), (1380, .36, 1.02), (1470, .36, 1.02), (1498, .98, 1.02))); cup = 1 - ss((f - 1390) / 6); hl = V((X + .20, Y - .08, 1.10)).lerp(V((X + .27, Y - .10, 1.62)), cup).lerp(V((X + .32, Y - .14, 1.42)), SH_).lerp(V((X + .23, Y - .04, 1.74 + .010 * rub)), SC); hr = V((X - .20, Y - .08, 1.10)).lerp(V((X - .32, Y - .14, 1.42)), SH_)
    a.at(X, Y, 0, .46); a.pose(g, "skeptical" if f < HEAR + 2 else "bs_huh" if f < 1388 else "confused" if f < 1431 else "rm_puzzle" if f < 1468 else "tn_awe", armL=hl, armR=hr, legs=legsof(d, .20, m), look=lk if f >= 1468 else 0, head_tilt=.10 * cup - .10 * SH_ + .08 * SC, head_nod=.16, lean=.10 * cup)
    # the sound runs against the glass: first the inner one, then the outer one
    for i, (t0, t1, r1, zz) in enumerate(((1340, TWO, .100, 0), (1352, LAY, .128, 0))):
        for q in (-1, 1):
            o = WV[2 * i + (q > 0)]; u = clamp((f - t0) / (t1 - t0)); v = clamp((f - t1) / 7.)
            if f >= t0 and v < 1: r = lerp(.045, r1, u) * (1 - .16 * math.sin(math.pi * v)); show(o, 1); o.location = B.w((q * .125, -.03, .185)); o.scale = (r * (1 - .30 * math.sin(math.pi * min(1, v * 2))), 1, r * (1 + .25 * v)); o.scale = [k * (1 - v ** 3) if j != 1 else (1 - v ** 3) for j, k in enumerate(o.scale)]; o.rotation_euler = (0, 0 if q > 0 else math.pi, 0)
        k = f - t1; vis(FLS[i], 0 <= k < 9); FLS[i].location = B.w((0, 0, .185)); FLS[i].scale = (1, 1, 1 - .9 * clamp(k / 9))
KICKS += [(GRAB, .7), (253, .25), (TWO, .2), (LAY, .25)]
if __name__ == "__main__": run2(anim)
