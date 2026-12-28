# Night in the graveyard. 322-528 "So at night, men with shovels go out and STEAL them. People are terrified. Some families guard the grave all night long."
# 322 begins on the full moon (scene_hall ends on it), 528 ends in the yellow glass of the lantern (scene_studio begins on yellow paint).
import os; os.environ["BLIGHT"] = "grave"
from yard import *; from yard import _em, _hull, _cyl
import crkit as _K; from char3d import _ink_hull_mat; _K._ink_hull_mat = _ink_hull_mat; _K.grab("slinky3d/kit.py", "blob", "Dog", "mt"); from crkit import blob, Dog
STEAL, TERR, FAM, PEEK = 385, 410, 458, 486
ground("gr", (-12, 26), (-3.6, 12)); MO = far(6, 0, 8.8, 2.7, -9.6); MI = mists(1, 5) + [(mist(f"mj{i}", 0, 0, 0, 2.8, .44, .30), 7 + 2.2 * i, 3.4 + .8 * (i % 2), .30, i + 7) for i in range(4)]
fence("fe", -5, 19, 6.2, 0); [bare(f"t{i}", x, y, k, i + 1, s) for i, (x, y, k, s) in enumerate(((-2.2, 3.8, 1.25, 1), (6.0, 4.6, 1.3, -1), (9.6, 3.3, 1.35, 1), (14.4, 3.6, 1.3, -1)))]
for i, (x, y, w, h, k, yw, tl, m) in enumerate(((.2, 2.3, .28, .8, 0, 6, .05, 0), (1.15, 2.9, .28, .8, 2, -6, -.05, 1), (1.95, 2.35, .30, .86, 1, 4, .05, 2), (-.6, .9, .28, .8, 3, 8, .06, 3), (5.75, 2.5, .28, .8, 0, -5, -.06, 1), (3.2, 2.9, .28, .8, 3, 5, .04, 0), (.4, 4.3, .26, .74, 0, 0, .03, 3), (3.6, 4.4, .26, .74, 1, 0, -.04, 0), (10.1, 2.3, .28, .8, 2, 5, .05, 1), (10.9, 3.1, .28, .8, 0, -5, -.05, 3), (13.4, 2.6, .30, .84, 1, -8, .06, 2), (14.2, 1.7, .28, .8, 3, -10, .05, 0), (12.6, 4.3, .26, .74, 0, 4, -.04, 1), (9.7, 1.4, .27, .76, 1, 8, -.06, 0))): stone(f"s{i}", x, y, w, h, k, yw, tl, m)
TG = cm("tuft", "#3f8f9a", shade=(.52, .52, .88)); R_ = random.Random(5); tuft("tf", [(R_.uniform(-1.5, 15), y, R_.uniform(.8, 1.3)) for y in (-1.3, -.9, -.55, .35, 2.1, 2.7) for _ in range(9)], TG, .18, 2)
BU = [(.55, 1.95, .80), (2.65, 2.7, .85), (1.55, 3.6, .9), (5.65, 1.95, .6), (14.9, 2.6, 1.), (10.5, 1.9, .6)]; [bushp(f"bu{i}", (x, y, 0), k, ("#2a7a88", "#33689a")[i % 2]) for i, (x, y, k) in enumerate(BU)]; EY = [Eyesx(f"ey{i}", .052) for i in range(4)]
# ---------------- the crypt they work behind
CR = _em("crypt"); CR.location = (4.25, .35, 0); CR.scale = (1, 1, .86); bx("cra", 2.0, 1.0, 1.75, (0, .5, .82), STON[1], .016, CR, .02); bx("crb", 2.3, 1.3, .16, (0, .5, .06), STON[0], .014, CR, .02); bx("crc", 2.24, 1.24, .14, (0, .5, 1.74), STON[0], .014, CR, .02); A(CR, prism("crd", [(-1.14, 1.80), (1.14, 1.80), (0, 2.42)], -.10, 1.10, STON[2]), .016)
[A(CR, (lambda o: (setattr(o, "location", (s * .72, -.06, 0)), o)[1])(lathe(f"crp{s}", [(0, .12), (.15, .12), (.15, .22), (.11, .26), (.10, 1.52), (.15, 1.58), (.15, 1.70), (0, 1.70)], STON[2], "noline", 28, smooth=False)), .012) for s in (-1, 1)]
q = plate("crdoor", [(-.36, 0), (.36, 0)] + [(.36 * math.cos(a), .95 + .36 * math.sin(a)) for a in np.linspace(0, math.pi, 15)], 0, .05, cm("cdoor", "#4a3a8a", shade=(.6, .54, .84))); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (0, .02, .13); A(CR, q, .014); [bx(f"crh{i}", .66, .03, .055, (0, -.045, z), IRONB, .006, CR) for i, z in enumerate((.42, .92))]; A(CR, torus("crr", .055, .012, (.20, -.075, .70), (math.pi / 2, 0, 0), BRAS, c="noline", seg=26, rs=8), .005)
HP = mound("hp", .42, .30, .34, EARTH, 2); HP.location = (4.4, 1.95, 0)
CLD = [clods(f"cl{i}", [(0, 0, 0, .055 + .015 * (i % 3)), (.04, 0, .01, .04)], EARTH, .008) for i in range(9)]
# ---------------- low wall with the villagers
WALL = cm("vwall", "#7f8ad0", shade=(.60, .58, .86)); bx("wa", 3.9, .34, .80, (7.55, 2.45, .36), WALL, .014, None, .03); bx("wb", 4.1, .46, .10, (7.55, 2.45, .80), STON[2], .012, None, .02); R_ = random.Random(8)
[bx(f"wk{i}", .34, .03, .15, (5.95 + .44 * i + .2 * (i % 2), 2.276, (.18, .38, .58)[i % 3]), STON[(i * 2) % 4], .008, None, .02) for i in range(8)]
# ---------------- the grave with the family
GX = 12.05; stone("big", GX, 1.45, .44, 1.02, 0, 0, 0, 2, .20); bx("crate", .42, .32, .24, (GX + .04, .02, .11), WOODD, .010, None, .012); [bx(f"crs{z}", .43, .335, .02, (GX + .04, .02, z), WOODC2, 0, None, .002) for z in (.08, .16)]
for i, (dx, dy, c) in enumerate(((-.34, 1.0, "#ff6f9a"), (.36, 1.0, "#ffd23f"), (.22, .92, "#ff8a4a"))): ir(f"fs{i}", (GX + dx, dy, -.02), (GX + dx + .02, dy, .24), .009, cm("stem", "#2f9a5a"), .005); balls(f"fp{i}", [((GX + dx + .02 + .045 * math.cos(a), dy - .01, .26 + .045 * math.sin(a)), .034) for a in np.linspace(0, TAU, 5, endpoint=False)], cm("fl" + c[1:], c), .006) if False else puffball(f"fp{i}", [(GX + dx + .02 + .045 * math.cos(a), dy - .01, .26 + .045 * math.sin(a), .034) for a in np.linspace(0, TAU, 5, endpoint=False)], cm("fl" + c[1:], c), .006)
def plaid(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#e8503f")
    for i in range(6): d.rectangle((w * i / 6, 0, w * (i + .4) / 6, h), fill="#c83a52")
    for i in range(4): d.rectangle((0, h * (i + .1) / 4, w, h * (i + .35) / 4), fill="#ffb03a")
def cloak(name, x, y, yaw, k, par=None):
    """a blanket round somebody who sits on the ground"""
    e = _em(name); e.location = (x, y, 0); e.rotation_euler = (0, 0, D2(yaw)); e.scale = (k,) * 3; o = lathe(name + "a", [(.36, -.03), (.375, .02), (.33, .16), (.26, .34), (.185, .50), (.135, .57), (.10, .575)], T.toon("cg_plaid", "#ffffff", tex=tex("cg_plaid", (720, 480), plaid), shadow=(.62, .48, .80), ao=False, grad=.2), "noline", 64, smooth=True)
    uv = (o.data.uv_layers.new() if not o.data.uv_layers else o.data.uv_layers[0]).data
    for p in o.data.polygons:
        for li in p.loop_indices: v = o.data.vertices[o.data.loops[li].vertex_index].co; a = (math.atan2(v.y, v.x) / TAU) % 1; a = a - 1 if a > .5 and p.center.y > 0 and p.center.x > 0 else a; uv[li].uv = (a * 2, v.z / .6)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 + .06 * math.sin(a * 7) * clamp((.45 - v.co.z) / .4); v.co.x *= q; v.co.y *= q
    A(e, o, .012); return e
N1, B1 = ned(), bert(); SH1, SH2 = shovel("sh1"), shovel("sh2"); LN = Lantern("ln", .95); LF = Lantern("lf", 1.15, .72, .46); FT, FF = feet("ft"); FT.rotation_mode = "QUATERNION"
SK = _em("sk"); SK.rotation_mode = "QUATERNION"; BUR = cm("burlap", "#dcae68", shade=(.64, .50, .74)); o = lathe("ska", [(0, 0), (.09, .012), (.145, .09), (.165, .28), (.150, .50), (.135, .66), (.165, .86), (.170, 1.05), (.140, 1.22), (.095, 1.32), (.115, 1.40), (.10, 1.41), (0, 1.34)], BUR, "noline", 40, smooth=True)
for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1 + .05 * math.sin(a * 5 + v.co.z * 7); v.co.x *= q; v.co.y *= q
A(SK, o, .012); A(SK, torus("skr", .100, .014, (0, 0, 1.32), O_, WOODD, c="noline", seg=26, rs=8), .005); PF = puffs("pf", 5, "#c9b8f0")
VI = [monsieur(0, "v0"), madame(1, "v1"), citizen(0, "v2"), madame(3, "v3"), monsieur(2, "v4")]; VX = [6.35, 6.92, 7.52, 8.10, 8.70]
GM = granny(); RP = pin("rp", 1.25); PA = Act(Char("pa", shirt="#3f8fe8", hair="#7a3f22", hair_style="none", moustache=True), 8); shell_hat(PA.ch, "ncap", "#fff0d2", .50, -.30, .02, 1.09); KD = Act(Char("kd", shirt="#3dbb6a", hair="#d8843c", scale=.80), 3); cloak("ck1", GX + .68, .66, -20, 1.0); cloak("ck2", GX - .08 + .34, .30, -8, .76); DG = Dog("dg", 1.05)
finish_uv()
MX = 1.0; MD = V((1.0, -4.1, 1.35)); MZ = 8.8; q = (V((MX, 34, MZ)) - MD); q = q / 9.
KC = [(318, tuple(MD), tuple(MD + q), 15.0), (322, tuple(MD), tuple(MD + q), 15.4), (328, (1.15, -4.1, 1.35), (1.2, 0, 2.05), 24), (340, (1.86, -3.8, 1.28), (1.92, .9, 1.04), 44), (346, (2.15, -3.75, 1.26), (2.22, 1.0, 1.02), 45), (360, (3.0, -3.8, 1.28), (3.04, .9, 1.06), 45), (371, (4.0, -3.9, 1.30), (3.98, .8, 1.10), 45), (380, (4.45, -4.2, 1.30), (4.45, .8, 1.10), 45), (392, (5.15, -4.5, 1.25), (5.15, .8, 1.02), 45), (400, (5.75, -4.4, 1.25), (5.75, .9, 1.0), 45), (409, (6.75, -4.0, 1.25), (6.8, 1.2, 1.02), 45), (420, (7.42, -3.5, 1.30), (7.46, 1.9, 1.08), 45), (440, (7.54, -3.0, 1.30), (7.54, 2.0, 1.08), 45), (450, (9.0, -3.5, 1.3), (9.2, 1.5, 1.02), 45), (462, (11.88, -4.2, 1.30), (11.92, .6, .96), 45), (484, (11.90, -4.0, 1.26), (11.90, .8, .98), 45), (508, (11.96, -3.7, 1.20), (11.94, .8, .94), 45), (519, (12.08, -1.75, .78), (12.08, .1, .62), 45), (526, (12.09, -.26, .462), (12.09, .1, .456), 45), (528, (12.09, -.112, .458), (12.09, .1, .457), 45), (530, (12.09, -.09, .458), (12.09, .1, .457), 45)]
NW = Go([(1.35, 1.72), (3.0, 1.64), (4.72, 1.60)], 322, 372, .30); BW_ = Go([(.60, 1.80), (2.2, 1.68), (3.84, 1.64)], 322, 373, .30); RUN = [(4.55, 1.62), (5.6, 1.50), (7.4, .95), (11.0, .60)]; NR = Go(RUN, STEAL - 3, STEAL + 48, .46, .06)
def run_at(d): return NR.pos(clamp(d, 0, NR.L))
def anim(f):
    C.ARM_L = .27; nopuff(PF); drift(MI, f); cp = campath(f, KC); lap = ez(f, 456, 524); MO.location = (lerp(MX, cp[0] - 2.2, ez(f, 326, 350)) if f < 446 else cp[0] + lerp(-4.6, 4.8, lap), 34, (8.8 + .8 * ez(f, 330, 350)) if f < 446 else 9.6 + 1.6 * math.sin(math.pi * lap)); cam.data.clip_start = .01 if f > 518 else .1; camk(f, KC, 9 if f < 516 else 18, V((cp[3], 1.0, 1.0)) if f < 508 else V((12.09, .02, .4)))
    for i, e in enumerate(EY):
        x, y, k = BU[i]; w = ez(f, 334 + 5 * i, 338 + 5 * i) * (1 - ez(f, 394, 398)); bl = 0 if (f + 17 * i) % 41 < 3 else 1; e.at((x + .02 * k, y - .31 * k, .34 * k), w * bl, (clamp((N1.x - x) * .8, -1, 1), 0))
    # ---------------- in: on tiptoe, lantern in front
    hush = ez(f, 352, 357) * (1 - ez(f, 363, 367))
    if f < 379:
        sn = .035 * abs(math.sin(f * .33)); NW.go(N1, f, 80, 90, expr=pick(f, "ip_sly", (351, "cc_whistle"), (365, "ip_sly")), armR=(-.23, -.27, .74), armL=(.24, -.13, .70), head_yaw=-.62 + .25 * hush, look=0, lean=.13, bob=-.02 + sn); BW_.go(B1, f, 80, 90, expr=pick(f, "nervous", (346, "bs_want"), (358, "nervous")), armR=(-.27, -.16, .72), armL=(.17, -.20 + .05 * math.sin(f * .4), .60), head_yaw=-.58, lean=.12, bob=-.02 + .035 * abs(math.sin(f * .33 + .8)))
        bpy.context.view_layer.update(); LN.at(f, N1.ch.hand_world("R"), .10 * math.sin(f * .33)); hold(SH1, N1.ch.hand_world("L"), V((.62, .06, -.78))); hold(SH2, B1.ch.hand_world("R"), V((.62, -.06, -.78)))
        if f >= 373: hold(SH1, V((4.45, 1.9, .72 + .10 * abs(math.sin(f * .8)))), V((.1, 0, 1)))
    else:                                                    # ---------------- out: at a run, the long sack between them
        d = NR.dist(f); p = NR.pos(d); q0 = run_at(d - 1.12) if d > 1.12 else V((4.55 - (1.12 - d), 1.62, 0)); m = ez(f, STEAL - 3, STEAL + 1); nx = V(p); bxp = V(q0); dv = (nx - bxp).normalized(); yw = math.degrees(math.atan2(dv.x, -dv.y)); sd = V((dv.y, -dv.x, 0)); ba = .025 * math.sin(f * .62)
        gr1 = nx + sd * .335 + dv * .10 + V((0, 0, .745 + ba)); gr2 = bxp + sd * .325 + dv * .10 + V((0, 0, .715 - ba)); hN = nx + dv * .28 - sd * .22 + V((0, 0, .80))
        wk(N1, f, p.x, p.y, yw, d, m, .46, expr=pick(f, "ck_strain", (STEAL + 9, "laugh"), (STEAL + 24, "nervous")), armR=gr1, armL=hN, head_yaw=-.62, lean=.17); wk(B1, f, q0.x, q0.y, yw, d + .23, m, .46 / .9, expr=pick(f, "pt_ooh", (STEAL + 7, "pt_fear")), armR=gr2, armL=(.24, -.06 + .12 * math.sin(f * .6), .66), head_yaw=-.60 - .2 * bump(f, STEAL + 12, 8), lean=.15)
        bpy.context.view_layer.update(); LN.at(f, N1.ch.hand_world("L"), .28 * math.sin(f * .6)); a = gr1 + dv * .20 + V((0, 0, -.165)); b = gr2 - dv * .26 + V((0, 0, -.155)); u = (b - a).normalized(); SK.location = a; SK.rotation_quaternion = u.to_track_quat("Z", "Y"); e = a + u * 1.30; track(FT, -u); FT.location = e + u * .30
        for i, k in enumerate(FF): k.rotation_euler = (.20 * math.sin(f * .62 + i * 2.6), .22 * math.sin(f * .62 + i * 1.7), 0)
        hold(SH1, V((4.05, 1.98, .56)), V((.12, .10, 1))); hold(SH2, V((4.62, 1.98, .56)), V((-.10, .12, 1)))
        for g in (STEAL + 2, STEAL + 13, STEAL + 24):
            if g <= f < g + 15: dd = NR.dist(g); puff(PF, f, g, tuple(run_at(dd - 1.1)), .26, .11, 14, .14)
    if f < 379: SK.location = (4.95, 1.80, .17); SK.rotation_quaternion = V((-1, .1, .02)).to_track_quat("Z", "Y"); FT.location = (4.2, 1.75, -4)
    if f > 436: [setattr(q, "location", (40, 0, 0)) for q in (SK, FT)]
    if f > 436: B1.hide(); N1.hide(); LN.at(f, (40, 0, 0))
    # earth flies up behind the crypt
    for i, c in enumerate(CLD):
        t = (f - 368 - (i * 5) % 9 * .9) / 15; on(c, 0 < t < 1)
        if 0 < t < 1: s = (-1, 1)[i % 2]; c.location = (4.25 + s * (.15 + .13 * i * t), 1.6, 1.3 + (7.2 + .5 * (i % 3)) * t - 7.4 * t * t); c.rotation_euler = (t * 5, i, 0)
    # ---------------- villagers behind their wall
    tx = N1.x if f > 379 else 5.
    for i, (a, x) in enumerate(zip(VI, VX)):
        up = ez(f, TERR - 5 + 1.5 * ((i * 2) % 5), TERR + 1 + 1.5 * ((i * 2) % 5)); sh = .007 * math.sin(f * 2.1 + i * 2) * up * (f > TERR + 4); hy = clamp((tx - x) * .5, -.75, .75) * (1 - ez(f, 426, 434)); dk = .10 * bump(f, 432 + i * 1.3, 6)
        a.at(x + sh, 2.86, 0, -.95 + .97 * up - dk).pose(f, pick(f, ("pt_scream", "shock", "pt_fear", "bs_gape", "ck_awe")[i], (424 + i, ("pt_fear", "pt_scream", "nervous", "shock", "pt_fear")[i]), (436 + i, ("nervous", "pt_fear", "pt_scream", "worried", "shock")[i])), armL=V((x + .15 + sh, 2.60, .90)) if i % 2 == 0 and up > .9 else (.13, -.19, .92), armR=V((x - .15 + sh, 2.60, .90)) if i % 2 == 0 and up > .9 else (-.13, -.19, .92), head_yaw=hy, head_tilt=.05 * math.sin(f * .2 + i), nb=True)
    # ---------------- the family on guard; the moon goes over them
    pk = ez(f, PEEK, PEEK + 7) * (1 - ez(f, PEEK + 17, PEEK + 21)); al = ez(f, PEEK + 8, PEEK + 12); dz = ez(f, 470, 482) * (1 - ez(f, PEEK + 7, PEEK + 9)); gx, gy = GX - .70, .62; W = lambda a, b, c: V((gx + a, gy + b, c)); sw = .5 + .5 * math.sin((f - PEEK) * .55)
    hR = W(-.23, -.20, .74).lerp(W(-.20, -.16, 1.16 + .05 * sw), al); GM.at(gx, gy, 16).pose(f, pick(f, "tn_cross", (470, "bored"), (478, "tm_yawn"), (PEEK + 7, "shock"), (PEEK + 12, "angry"), (PEEK + 24, "smug")), armR=hR, armL=W(.24, -.16, .66).lerp(W(.30, -.14, .62), al), head_yaw=.10 + .55 * al * (1 - ez(f, PEEK + 22, PEEK + 28)), head_nod=.16 * dz + .03 * math.sin(f * .1), head_tilt=.10 * dz, look=0, lean=.05 * al)
    bpy.context.view_layer.update(); hold(RP, GM.ch.hand_world("R") + V((-.02, -.02, .20)), V((-.25 + .35 * al * sw, -.12, 1.)))
    if f > 440: N1.at(GX + .02, 1.98, 0, -1.02 + 1.16 * pk).pose(f, pick(f, "ip_sly", (PEEK + 9, "shock"), (PEEK + 13, "pt_fear")), armL=V((GX + .22, 1.66, 1.04)) if pk > .98 else (.16, -.10, .8), armR=V((GX - .22, 1.66, 1.04)) if pk > .98 else (-.16, -.10, .8), head_yaw=-.35 * bump(f, PEEK + 12, 7), nb=True)
    PA.at(GX + .68, .66, -20, -.42).pose(f, pick(f, "worried", (466, "tm_yawn"), (478, "bored"), (PEEK + 10, "bs_huh"), (PEEK + 16, "pt_fear"), (PEEK + 26, "nervous")), armL=(.05, -.03, .78), armR=(-.05, -.03, .78), head_tilt=.10 * math.sin(f * .07) + .10 * dz, head_nod=.10 * dz, head_yaw=-.45 * bump(f, PEEK + 14, 10)); KD.at(GX + .26, .30, -8, -.32).pose(f, pick(f, "ck_awe", (474, "tm_yawn"), (PEEK + 10, "shock"), (PEEK + 20, "happy")), armL=(.05, -.03, .78), armR=(-.05, -.03, .78), head_tilt=.08 * math.sin(f * .08 + 2), look=pick(f, 0, (462, 1), (476, 0)))
    DG.pose(f, GX - .42, -.02, 0, 14, "sit", hy=.15 + .5 * al * (1 - ez(f, PEEK + 24, PEEK + 30)), nod=.10 * dz - .14 * al, tongue=f < 474 or f > PEEK + 26, look=(0, .4 * al)); LF.at(f, V((GX + .04, .02, .24 + .365 * 1.15)), 0)
    show(LF.h, .72 * (1 - .6 * ez(f, 512, 524)))
run2(anim)
