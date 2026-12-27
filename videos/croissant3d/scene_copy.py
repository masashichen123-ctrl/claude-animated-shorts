# The French bakers copy him. 637-842 "So the French bakers did what anyone would do. They COPIED him. They named it after the crescent moon. In French, croissant."
# 637 begins on the brass of a spyglass (scene_bakery ends on a golden roll), 842 ends in the pale yellow of the moon (scene_dough begins on yellow butter).
import os; os.environ["BLIGHT"] = "dusk"
from crkit import *; from crkit import _em, _hull, _cyl
COPY, SGN, MOON, POINT, CROI = 720, (740, 746, 752), 770, 787, 828; YF = 2.0; W0, W1, Z0, Z1 = -1.12, 1.12, .74, 1.80
floor("cob", -14, 14, -8, 16, tn("cob", "#ffffff", tex=tex("cr_cob", (1024, 1024), cobble)), 2.4); ib("kerb", 27, 1.3, .07, (0, YF - .62, .0), STONE2, .02, .010)
TEAL = mk("bkteal", "#2f8fa8", shade=(.56, .48, .74), gloss=.35); TEAL2 = mk("bkteal2", "#1f6f92", shade=(.56, .48, .74)); holewall("sf", -1.66, 1.66, 1.98, YF, (W0, W1, Z0, Z1), TEAL, th=.14); frame3("sfw", W0, W1, Z0, Z1, YF - .02, GOLD, 0, 0, .06); [ib(f"sfp{i}", .62, .04, .40, (-1.05 + .70 * i, YF - .015, .36), TEAL2, .02, .008) for i in range(4)]
paris("bk", 0, YF + .02, 0, 3.4, 3, 0, None, None, 2, lit=.6, up=True); paris("n0", -3.45, YF + .06, 0, 3.4, 3, 1, 0, None, 5, lit=.6); paris("n1", 3.45, YF + .06, 0, 3.4, 3, 3, 3, None, 6, lit=.6); paris("n2", -6.9, YF, 0, 3.4, 4, 4, 1, None, 7, lit=.5); paris("n3", 6.9, YF, 0, 3.4, 3, 5, 4, None, 8, lit=.5)
BACKM = T.flat("cr_rmbk", "#f0a452", 1.); q = box("rmb", 3.2, .05, 2.0, (0, YF + 1.5, .98), BACKM, 0); q.visible_shadow = False; [box(f"rms{s}", .05, 1.5, 2., (s * 1.58, YF + .78, .98), T.flat("cr_rmsd", "#d8843e", 1.), 0) for s in (-1, 1)]; box("rmc", 3.2, 1.5, .05, (0, YF + .78, 1.95), T.flat("cr_rmsd", "#d8843e", 1.), 0)
for j, z in enumerate((1.16, 1.56)):
    ib(f"rsh{j}", 2.9, .24, .045, (0, YF + 1.33, z), WOODK, .01, .007)
    for i in range(7): x = -1.26 + .42 * i; (loaf if (i + j) % 2 else rbread)(f"rl{j}{i}", .13 if not (i + j) % 2 else .32, *((.075,) if (i + j) % 2 else ()), (x, YF + 1.32, z + .022))
AWS = []
for i, (x, c, w) in enumerate(((-3.45, "#e8324a", 2.7), (0, "#ffb52e", 2.7), (3.45, "#3f7fe8", 2.7))): a = awn_mesh(f"aw{i}", w, .62, .26, (c, "#fff4dc"), n=10); e = _em(f"awe{i}"); e.location = (x, YF - .06, 2.14); a.parent = e; ib(f"awr{i}", w + .06, .13, .13, (x, YF - .06, 2.16), GOLD, .04, .008); AWS.append(e)
SGS = [moonsign(f"sg{i}", "kip", c, .46) for i, c in enumerate(("#c83a4a", "#3a4fb8", "#2f8f5a"))]; SGP = [(-1.98, YF, 2.95), (0, YF - .02, 3.30), (1.98, YF, 2.95)]
[lamppost(f"lp{i}", x, .7, .95) for i, x in enumerate((-2.1, 4.9))]; CL = [cloudc(f"c{i}", p, k) for i, (p, k) in enumerate((((-14, 60, 24), 4.2), ((6, 62, 27), 3.8), ((18, 60, 21), 4.2)))]
SGL = _em("sgl"); SGL.rotation_mode = "QUATERNION"
for i, (r, a, b) in enumerate(((.030, -.02, .17), (.038, .15, .33), (.047, .31, .50))): A(SGL, lathe(f"sp{i}", [(0, a), (r, a), (r, b - .03), (r + .008, b - .028), (r + .008, b), (r - .004, b), (0, b)] if i < 2 else [(0, a), (r, a), (r, b - .05), (r + .010, b - .045), (r + .010, b), (r - .004, b), (r - .006, b - .018), (0, b - .018)], GOLD, "noline", 32, smooth=False), .006)
q = _cyl("spg", .038, .006, (0, 0, .487), T.flat("cr_lens", "#8fd8ff", 1.)); q.parent = SGL; q.visible_shadow = False
def draw_(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fffaf0")
    for j in range(5): d.line((40, 90 + j * 150, w - 40, 86 + j * 150), fill="#d8e4f0", width=5)
    cx, cy = w / 2, h * .60; pt = []
    for a in np.linspace(-1.92, 1.92, 60): r = .5 * w * .72; th = w * .185 * max(.0, 1 - abs(a / 1.92) ** 2.2) ** .62; pt.append((cx + r * .86 * math.sin(a), cy - r * .66 * math.cos(a), math.sin(a), -math.cos(a), th))
    out = [(x + nx * t, y + ny * t) for x, y, nx, ny, t in pt] + [(x - nx * t, y - ny * t) for x, y, nx, ny, t in pt[::-1]]; d.polygon(out, fill="#ffc266"); d.line(out + out[:2], fill="#2a1a34", width=17, joint="curve")
    for k in (9, 19, 29, 39, 49): x, y, nx, ny, t = pt[k]; q = pt[k + 3]; d.line([(x + nx * t, y + ny * t), (q[0] + nx * 8, q[1] + ny * 8), (x - nx * t * .96, y - ny * t * .96)], fill="#2a1a34", width=13, joint="curve")
    for a in (.10, .78): d.line((w * a, h * .14, w * (a + .12), h * (.24 if a < .5 else .05)), fill="#e8453a", width=12)
BL = _em("bl"); ib("blb", .40, .024, .34, (0, .014, .21), mk("bdb", "#8a5a34", shade=(.6, .48, .64)), .006, .006, BL); q = T.mesh_obj("blp", T.bm_box(.37, .008, .30), tn("cr_drw", "#ffffff", tex=tex("cr_drawing", (1024, 830), draw_)), "noline"); q.parent = BL; q.location = (0, -.010, .205)
u_ = q.data.uv_layers.new(name="UVMap") if not q.data.uv_layers else q.data.uv_layers[0]
for l in q.data.loops: v = q.data.vertices[l.vertex_index].co; u_.data[l.index].uv = (v.x / .37 + .5, v.z / .30 + .5)
ib("blc", .16, .034, .035, (0, .004, .378), IRON, .008, .005, BL); PE = _em("pe"); PE.rotation_mode = "QUATERNION"; A(PE, _cyl("pea", .012, .15, (0, 0, .055), mk("pen", "#ff5a4a")), .005); A(PE, lathe("peb", [(0, -.055), (.012, -.018), (.012, -.012), (0, -.012)], WOODL, "noline", 14), .004)
finish_uv()
B = [frbaker(0, "b0"), frbaker(1, "b1"), frbaker(2, "b2")]; M = Cres("moon", "moon", 5, False, T.toon("cr_moonb", "#ffe98a", shadow=(.86, .76, .80), ao=False, grad=.18)); ST = stars(9, "st"); KP = kip("kp", .27, "kip", False); BLU = [T.ell(f"blu{i}", (.050, .010, .034), O_, T.flat("cr_blush", "#ff7a8a", 1.), c="noline", seg=22, rings=10) for i in range(2)]; [setattr(q, "visible_shadow", False) for q in BLU]; [setattr(q, "parent", M.b) for q in BLU]
FO = [folk(i + 2, f"fo{i}") for i in range(6)]
KC = [(636, (-.08, 1.12, 1.26), (-.245, 1.70, 1.236), 2.4), (639, (-.06, 1.05, 1.27), (-.225, 1.70, 1.24), 7.5), (653, (.34, -.78, 1.42), (.02, 2.1, 1.25), 46), (676, (-.42, -.95, 1.46), (-.02, 2.1, 1.26), 46), (702, (.10, -.72, 1.42), (.02, 2.1, 1.22), 45), (716, (.22, -.66, 1.36), (.03, 2.1, 1.18), 45), (729, (.10, -.60, 1.34), (.03, 2.1, 1.18), 44), (745, (.35, -6.7, 2.2), (.0, 2.1, 2.45), 50), (760, (.25, -7.3, 2.3), (.0, 2.1, 2.75), 50), (773, (.20, -4.9, 1.9), (.05, 2.1, 2.05), 49), (788, (.12, -2.20, 1.56), (.10, 2.0, 1.62), 48), (808, (.24, -2.0, 1.54), (.12, 2.0, 1.58), 47), (828, (.16, -1.75, 1.54), (.14, 1.8, 1.56), 46), (835, (.22, -1.35, 1.66), (.24, 1.6, 1.68), 41), (842, (.35, .20, 2.10), (.355, .85, 2.10), 6), (843, (.35, .22, 2.10), (.355, .85, 2.10), 5.5)]
KICKS += [(COPY, .6)] + [(s, .25) for s in SGN]; HX = (-.50, .0, .49); BY = YF + .30
def anim(f):
    C.ARM_L = .27; [show(q, 0) for q in ST]
    for i, c in enumerate(CL): c.location.x = (-14, 6, 18)[i] + .012 * f
    # signs drop on their hooks, awnings roll out, one shop after the other
    for i, (t0, (e, g), p) in enumerate(zip(SGN, SGS, SGP)):
        t = f - t0; dp = 1 - ss((t + 7) / 7); e.location = (p[0], p[1], p[2] + 3.4 * dp); g.rotation_euler = (0, .30 * math.exp(-max(0, t) / 15) * math.sin(t * .32) * (t > 0) + .03 * math.sin(f * .08 + i), 0); u = spring((t + 3) / 16, 7, 4.5) if t > -3 else 0; AWS[i].scale = (1, max(.08, u), max(.12, u)); on(e, True)
        if abs(t) < 24 and f < 780: burst(ST, f, t0, (p[0], YF - .55, 2.3), .3, .62, .07, 13) if t >= 0 and (i == 2 or f < SGN[i + 1]) else None
    if f < 736: burst(ST, f, COPY, (.17, 1.55, .95), .30, .46, .045, 13)
    # moon comes down to look, blushes, and is held against a roll
    dn = eo(clamp((f - 757) / 30), 2.4); mx, my, mz = lerp(2.2, .68, dn), .98, lerp(7.6, 1.92, dn) + .025 * math.sin(f * .10); bl = ss((f - 793) / 8); nr = ss((f - 822) / 7); mk_ = lerp(2.0, .92, dn)
    M.pose(f, mx, my, mz, lerp(-20, -8, dn), pick(f, "smile", (774, "ip_sly"), (POINT, "tn_awe"), (796, "rm_adore"), (814, "smile"), (CROI, "tn_glad")), sq=1 + .05 * bump(f, 795, 5) - .05 * bump(f, CROI, 5), tilt=.10 * math.sin(f * .07) - .12 * nr, k=mk_, look=pick(f, 0, (774, -1), (796, 0), (820, -1), (834, 0)), nb=f > 836)
    setcol(M.R.o.data.materials[0], mixcol("#ffe98a", "#ffb09a", .75 * bl * (1 - ss((f - 816) / 14))))
    for q, s in zip(BLU, (-1, 1)): x_ = M.c[0] + s * .135; z_ = M.c[1] - .045; q.location = (x_, M.fy(x_, z_) - .004, z_); setattr(q, "scale", (1e-5 + eo(bl, 2) * (1 - .4 * ss((f - 816) / 14)),) * 3)
    # bakers behind the window
    cw = ss((f - 716) / 5); L_ = lambda a, b: V((a, b, 0))
    a0, a1, a2 = B; wd = bump(f, 684, 10)
    gone = ss((f - 733) / 8); tp = V((-.42, YF - .14, 1.215)); swing = .34 * math.sin((f - 640) * .075) * ss((f - 652) / 8) * (1 - ss((f - 690) / 10))
    d = V((.62 + .3 * swing, -.80, .06 + .10 * swing)).normalized(); eye = V((-.385, YF + .06, 1.212)); gl = eye.lerp(V((-.54, YF + .20, .95)), gone); d2 = d.lerp(V((.2, .1, -1)), gone).normalized(); hold(SGL, gl, d2); on(SGL, f < 744)
    pt = ss((f - POINT + 6) / 6) * (1 - ss((f - 810) / 7)); rl = ss((f - 812) / 9); LH = eye + d * .30; roll = V((.24, YF + .10, .64)).lerp(V((.25, YF + .10, 1.20)), rl).lerp(V((.25, YF + .10, 1.20)).lerp(V((.265, YF - .24, 1.44)), rl), rl)
    aL = (LH + V((0, 0, -.045))).lerp(V((-.34, YF - .12, .82)), gone); aL = aL.lerp(V((-.25, YF + .05, 1.31)), pt); aR = (eye + d * .10 + V((0, 0, -.04))).lerp(V((-.78, YF - .02, .82)), gone)
    lnx = .16 * rl; a0.at(HX[0], BY, lerp(14, 30, pt), 0).pose(f, pick(f, "ip_sly", (672, "tn_awe"), (684, "smug"), (COPY - 1, "dl_joy"), (740, "happy"), (778, "ck_awe"), (POINT, "hh_star"), (806, "smile"), (CROI - 2, "dl_joy")), armL=aL, armR=aR.lerp(V((-.80, YF - .06, 1.22 + .04 * math.sin(f * .5))), ss((f - CROI) / 5)), look=pick(f, 1, (684, 1), (694, 1), (COPY, 0)), head_yaw=.18 * wd + .22 * pt, lean=.04 * math.sin(f * .2) * (f < 700), head_tilt=.05 * math.sin(f * .1))
    sk = ss((f - 690) / 5) * (1 - cw); y = f * .9; up = ss((f - 730) / 8); bx, bz = .07, lerp(.76, .80, cw)
    down = ss((f - 737) / 7); bk = ss((f - 731) / 5); BL.location = (lerp(.10, .17, cw), lerp(lerp(YF - .13, YF - .36, cw), YF + .13, bk), lerp(.66, .70, cw) + .05 * bump(f, COPY + 2, 5) + .12 * bk - .85 * down); BL.rotation_euler = (lerp(-.25, 0.05, cw), .05 * math.sin(f * .3) * cw * (1 - down), lerp(math.pi, math.tau, cw)); on(BL, f < 745)
    pen = BL.location + V((-.02 + .10 * math.sin(y * 1.3), .06, .22 + .06 * math.sin(y * .83))); hR = V((-.16, YF - .05, .86)).lerp(pen + V((-.01, .075, .02)), sk * 1.); hR = hR.lerp(V((-.20, YF - .10, 1.18 + .03 * math.sin(f * .5))), cw * (1 - down)); hL = BL.location + V((0, .02, .03)); hL = hL.lerp(V((.17, YF - .08, .82)), down).lerp(roll, ss((f - 806) / 4)) + V((0, 0, .12 * math.sin(math.pi * ss((f - 806) / 4))))
    a1.at(HX[1], BY, 0).pose(f, pick(f, "bs_huh", (668, "confused"), (686, "ip_sly"), (COPY - 2, "laugh"), (742, "happy"), (778, "ck_awe"), (796, "rm_adore"), (814, "happy"), (CROI, "dl_joy")), armL=hL, armR=hR, look=pick(f, 1, (668, -1), (686, 0), (778, 1)), head_nod=-.16 * sk + .04 * math.sin(y) * sk, head_yaw=-.30 * bump(f, 678, 9) + .2 * ss((f - 776) / 8))
    bpy.context.view_layer.update(); h = a1.ch.hand_world("R"); hold(PE, h, V((.15, .55, .75)) if f < 716 else V((-.3, .1, 1))); on(PE, f < 744)
    lk = ss((f - 640) / 6); a2.at(HX[2], BY, -8).pose(f, pick(f, "bs_want", (676, "ip_sly"), (COPY, "dl_joy"), (742, "happy"), (778, "ck_awe"), (798, "ip_lick"), (814, "happy"), (CROI, "dl_joy")), armL=V((.73, YF - .11, .82)).lerp(V((.81, YF - .06, 1.18 + .04 * math.sin(f * .5))), bump(f, 726, 9)), armR=V((.37, YF - .11, .82)).lerp(V((.50, YF - .10, 1.12)), .0), look=pick(f, -1, (684, -1), (COPY, 0), (742, 1)), head_yaw=.25 * bump(f, 682, 9), bob=.02 * abs(math.sin(f * .28)) * (f > COPY and f < 742), head_nod=.03 * math.sin(f * .3))
    # roll beside the moon
    bpy.context.view_layer.update(); h = a1.ch.hand_world("L"); KP.location = h + V((.03, -.05, .085)); KP.rotation_euler = (0, -math.pi / 2 * 1.0, 0); on(KP, f >= 811)
    burst(ST, f, CROI, (.27, 1.70, 1.84), .07, .20, .032, 12) if f > 800 else None
    # people see the new shops and run in from the sides
    for i, a in enumerate(FO):
        sd = -1 if i % 2 == 0 else 1; k = i // 2; xe = sd * (1.42 + .55 * k); g = Go([(sd * (4.6 + k), .8 + .1 * k), (xe, .95 + .10 * k)], 738 + 3 * k, 762 + 4 * k, .34, .3)
        if 736 < f < 792: g.go(a, f, -sd * 90, 180 - sd * 25, z=.05 * abs(math.sin(f * .3 + i)) * ss((f - 764) / 6), expr=("happy", "bs_want", "dl_joy")[k])
        else: a.hide()
    camk(f, KC, 9 if f < 730 else 7 if f < 834 else 14, V((0, YF, 1.2)) if f < 736 else V((.3, 1.7, 1.6)))
run2(anim)
