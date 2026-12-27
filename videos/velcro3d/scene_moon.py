# On the moon. 1124-1162 "...even on the moon." One tool floats away, the other one sticks to the suit
import os; os.environ["BLIGHT"] = "moon"
from vkit import *; from vkit import _em, _hull, _cyl, _solid
F0, F1 = 1124, 1162; STICK = 1146
pic("sky", tex("mo_sky", (1500, 2800), nightsky), SKYP["w"], SKYP["h"], SKYP["loc"], d=.02)
def dust(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#d9d6ea"); R_ = random.Random(8)
    for i in range(520):
        x, y, r = R_.uniform(0, w), R_.uniform(0, h), R_.uniform(5, 22); c = R_.choice(("#cfcbe4", "#e4e1f2", "#c6c2de", "#ece9f6"))
        for ox in (-w, 0, w): d.ellipse((x + ox - r, y - r * .55, x + ox + r, y + r * .55), fill=c)
GM = T.toon("mo_gr", "#ffffff", tex=tex("mo_dust", (1024, 1024), dust), shadow=(.48, .48, .78))
# ground with craters: one mesh
CRT = [(-1.35, .9, .62), (1.55, 1.5, .85), (-.5, 3.2, .9), (2.9, -.2, .5), (-2.7, 2.6, .8), (.95, -1.15, .36), (3.6, 3.6, 1.1), (-3.6, .1, .6), (-1.35, -1.35, .30), (.8, 5.2, 1.0), (-4.6, 4.9, 1.2)]
def gz(x, y):
    z = .05 * math.sin(x * .9 + 1) * math.cos(y * .8) + .16 * max(0, y - 2.5) * .5 + .05 * math.sin(x * 2.1 + y)
    for cx, cy, r in CRT:
        q = math.hypot(x - cx, y - cy) / r
        if q < 1.45: z += r * (.17 * math.exp(-((q - 1) / .17) ** 2) - .20 * max(0, 1 - q * q))
    return z * ss(math.hypot(x, y + .1) / 1.0) if math.hypot(x, y + .1) < 1 else z
bm = bmesh.new(); nx, ny = 150, 110; G = [[bm.verts.new((x, y, gz(x, y))) for x in (-9 + 18 * i / nx for i in range(nx + 1))] for y in (-5.4 + 13.4 * j / ny for j in range(ny + 1))]; [bm.faces.new((G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i])) for j in range(ny) for i in range(nx)]; o = T.mesh_obj("ground", bm, GM, "noline"); T.uv_box(o, 2.4); _hull(o, .018, taper=0)
for i, (x, y, r) in enumerate(((-.85, 1.0, .13), (1.05, .75, .17), (2.2, .4, .22), (-2.0, .5, .20), (-1.9, -.5, .10), (1.6, -.7, .09), (-3.0, 1.6, .3), (3.0, 1.9, .3))): o = T.ell(f"ro{i}", (r, r * .8, r * .7), (x, y, gz(x, y) + r * .25), mv("mrock", "#b7b3d2", shade=(.5, .5, .78)), c="noline", seg=18, rings=12); _hull(o, .010, taper=0)
[puffball(f"hl{i}", [(0, 0, 0, r), (r * .8, .1, -.1, r * .8), (-r * .85, .1, -.1, r * .75)], GM, .02, .4, 26).__setattr__("location", (x, y, -.2)) for i, (x, y, r) in enumerate(((-5.2, 8.6, 1.7), (5.4, 8.8, 2.0), (.4, 9.6, 1.5)))]
# the earth
EA = _em("earth"); EA.location = (-1.75, 12.2, 5.3); EA.scale = (.80,) * 3; EM_ = mv("esea", "#2f86e8", shade=(.34, .40, .78)); E_("eas", (1.55,) * 3, ZERO, EM_, EA, .035, seg=56, rings=38); [epatch(f"eal{i}", ZERO, (1.55,) * 3, d, a, mv("elnd", "#5cc45a", shade=(.34, .44, .66)), EA, .28, .012, ph=i * 1.7) for i, (d, a) in enumerate((((-.45, -1, .45), .46), ((-.2, -1, -.35), .34), ((.65, -1, .15), .42), ((.35, -1, .75), .24), ((.5, -1, -.6), .26)))]; [epatch(f"eac{i}", ZERO, (1.55,) * 3, d, a, mv("ecld", "#ffffff", shade=(.46, .50, .82)), EA, .20, .030, ph=i) for i, (d, a) in enumerate((((.1, -1, .28), .20), ((.32, -1, .22), .17), ((-.6, -1, -.05), .18), ((-.42, -1, -.08), .15), ((.1, -1, -.75), .20), ((-.2, -1, .86), .17)))]; glow("eag", (-1.75, 12.6, 5.3), 2.3, "#7fc4ff", .5)
# the ship: gold foil, four legs, round windows
SH_ = _em("ship"); SH_.location = (1.95, 3.6, gz(1.95, 3.6) + .06); FO = mv("foil", "#ffc02e", shade=(.72, .48, .56), gloss=.6); SI = mv("silv", "#dfe5f6", shade=(.50, .52, .80), gloss=.4); lath("shb", [(0, .62), (.72, .62), (.80, .72), (.80, 1.10), (.70, 1.20), (0, 1.20)], FO, ZERO, .014, SH_, 8, False); lath("sht", [(0, 1.18), (.52, 1.18), (.60, 1.36), (.56, 1.72), (.34, 1.98), (.14, 2.02), (0, 2.02)], SI, ZERO, .014, SH_, 40)
tubes("shl", [[V((a * .55, b * .55, .95)), V((a * 1.02, b * 1.02, .0))] for a in (-1, 1) for b in (-1, 1)] + [[V((a * .50, b * .50, .68)), V((a * .85, b * .85, .32))] for a in (-1, 1) for b in (-1, 1)], .035, SI, .010, SH_, 10); [A(SH_, _cyl(f"shf{a}{b}", .17, .05, (a * 1.03, b * 1.03, .0), FO), .009) for a in (-1, 1) for b in (-1, 1)]; [A(SH_, _cyl(f"shw{x}", .15, .05, (x, -.545, 1.52), INKM, X90), 0) or A(SH_, _cyl(f"shv{x}", .115, .06, (x, -.555, 1.52), flatm("shwin", "#9ae0ff", 1.2), X90), 0) for x in (-.19, .19)]; ir("sha", (0, 0, 2.0), (0, 0, 2.42), .018, SI, .007, SH_); E_("shr", (.07,) * 3, (0, 0, 2.45), RED, SH_, .009)
finish_uv(); sc.view_settings.exposure = .06
# ---------------- the astronaut
AS = Act(Char("as", shirt="#f4f6ff", hair="#5a3526"), 5); ch = AS.ch; WS = mv("suit", "#f4f6ff", shade=(.62, .64, .90)); OR_ = mv("suito", "#ff8a3c")
HM = _em("helm"); HM.parent = ch.head; HR = .305; SHL = T.mesh_obj("hms", T.bm_sphere(HR, 48, 32), WS, "noline"); bm = bmesh.new(); bm.from_mesh(SHL.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -.055], context="VERTS"); bm.to_mesh(SHL.data); bm.free(); _solid(SHL, .012); SHL.parent = HM; SHL.location = (0, .02, .0); _hull(SHL, .010, taper=0); rr = math.sqrt(HR ** 2 - .055 ** 2); A(HM, torus("hmr", rr, .024, (0, -.04, 0), X90, OR_, c="noline", seg=56, rs=12), .008)
GLS = T.ell("hmg", (rr * .99, .17, rr * .99), (0, -.045, 0), flatm("hgl", "#bfe6ff", 1., .05), c="noline", seg=48, rings=30); GLS.parent = HM; GLS.visible_shadow = False; g = ink_line("hgl1", [(x, -.045 - .17 * math.sqrt(max(0, 1 - (x / rr) ** 2 - (z / rr) ** 2)) - .008, z) for x, z in arcp(0, 0, rr * .78, rr * .78, 118, 158, 8)], .011, HM); g.data.materials[0] = GLW
A(ch.torso, box("bpk", .30, .13, .36, (0, .17, .03), WS, .04), .010); A(ch.torso, box("cpk", .15, .04, .075, (0, -.150, .07), mv("cpk", "#cfd6f0", shade=(.6, .6, .85)), .012), .007); [A(ch.torso, _cyl(f"cpb{i}", .013, .012, (-.045 + .045 * i, -.176, .075), (RED, GLD, mv("cbl", "#4fa0e8"))[i], X90), .003) for i in range(3)]; o = torus("blt", .142, .020, (0, 0, -.10), (0, 0, 0), OR_, c="noline", seg=40, rs=8); o.scale = (1, .86, 1); A(ch.torso, o, .006)
PAT = box("pat", .115, .022, .085, (.0, -.138, -.035), LOOPM, .008, c="noline"); A(ch.torso, PAT, .006); BOO = [A(_em(f"boo{i}"), T.ell(f"bo{i}", (.075, .115, .062), (0, -.030, .045), WS, c="noline", seg=26, rings=18), .009).parent for i in (0, 1)]; [A(e, T.ell(f"bs{i}", (.080, .120, .022), (0, -.030, .008), OR_, c="noline", seg=26, rings=10), .007) for i, e in enumerate(BOO)]; GLV = [E_(f"glv{i}", (.052,) * 3, ZERO, WS, None, .009, seg=20, rings=14) for i in (0, 1)]
def wrench(nm, c):
    e = _em(nm); m = mv("wr" + c[1:], c, gloss=.5); tubes(nm + "a", [[V((0, 0, -.11)), V((0, 0, .11))]], .020, m, .007, e, 12); tubes(nm + "b", [[V((.045 * math.sin(D2(t)), 0, .155 - .045 * math.cos(D2(t)))) for t in range(-140, 141, 20)]], .017, m, .007, e, 12); tubes(nm + "c", [[V((.030 * math.sin(D2(t)), 0, -.135 + .030 * math.cos(D2(t)))) for t in range(-180, 181, 24)]], .015, m, .007, e, 12); return e
W1_, W2_ = wrench("wra", "#ffc23a"), wrench("wrb", "#ff6a5a"); ST = starset(8); FL = Flash("#fff6d0"); PF = puffs(5)
def anim(f):
    reset(ST); w = math.sin(f * .16); hopz = .13 * abs(math.sin((f - 1122) / 26 * math.pi)); sx = -.10 + .012 * (f - 1124) * 0; AS.at(sx, -.10, 6 + 6 * w * .3, hopz); u = f - 1124
    esc = V((.52, -.20, 1.05)) + V((.010 * u, .010 * u, .022 * u)); W2_.location = esc; W2_.rotation_euler = (.3, .5 + u * .09, u * .03)
    tip = fade(f, 1137, STICK); st = f >= STICK; bpy.context.view_layer.update(); PW = lambda: ch.torso.matrix_world @ V((0, -.178, -.035)); up = fade(f, STICK + 3, STICK + 9); AS.pose(f, "worried" if f < 1134 else "bs_huh" if f < STICK - 3 else "gr_awe" if f < STICK + 3 else "dl_joy", nb=True, armL=(.3, -.2, .8), armR=(-.3, -.2, .7), legs=((.10, .04 * w, 0), (-.10, -.06 * w, .02 * hopz * 4)), head_yaw=.45 * (1 - fade(f, 1132, 1137)), head_nod=-.18 * (1 - fade(f, 1130, 1136)) + .26 * fade(f, 1136, 1141) * (1 - fade(f, STICK, STICK + 5)), head_tilt=.06 * w); pw = PW()
    hR0 = V((sx - .36, -.26, .72 + hopz)); hR = hR0.lerp(pw + V((-.03, -.045, .055)), tip); hR = hR.lerp(V((sx - .32, -.22, 1.24 + hopz)), up) + V((-.05, -.08, 0)) * math.sin(math.pi * up); hL = V((sx + .33, -.24, 1.02 + hopz + .06 * bump(f, 1128, 6))).lerp(V((sx + .28, -.20, .66 + hopz)), fade(f, 1133, 1138)).lerp(V((sx + .32, -.22, 1.24 + hopz)), up)
    AS.pose(f, "worried" if f < 1134 else "bs_huh" if f < STICK - 3 else "gr_awe" if f < STICK + 3 else "dl_joy", nb=True, armL=hL, armR=hR, legs=((.10, .04 * w, 0), (-.10, -.06 * w, .08 * hopz)), head_yaw=.45 * (1 - fade(f, 1132, 1137)), head_nod=-.18 * (1 - fade(f, 1130, 1136)) + .26 * fade(f, 1136, 1141) * (1 - fade(f, STICK, STICK + 5)), head_tilt=.06 * w)
    bpy.context.view_layer.update(); R3 = Matrix.Rotation(D2(6 + 1.8 * w), 3, "Z")
    for i, (e, p) in enumerate(zip(BOO, ((.10, .04 * w, 0), (-.10, -.06 * w, .08 * hopz)))): e.location = V((sx, -.10, hopz)) + R3 @ V(p); e.rotation_euler = (.25 * hopz / .13 * .5, 0, D2(6))
    for i, s_ in enumerate("LR"): GLV[i].location = ch.hand_world(s_)
    q = V(ch.hand_world("R")); a = pw + V((0, -.030, .0)); W1_.location = (q + V((.02, -.055, .02))).lerp(a, 1 if st else fade(f, STICK - 3, STICK)) ; W1_.rotation_euler = (0, lerp(.5, 1.25, tip) + .20 * damp(f - STICK, 7, 1.), 0)
    burst(ST, f, STICK, tuple(pw + V((0, -.12, 0))), .22, .34, .05, 13, 0, .25); pose_puffs(PF, (sx, -.15, .03), .30, (f - 1149) / 16)
    EA.rotation_euler = (0, 0, (f - 1124) * .006); v = gpos(f, [(1124, (-.55, -3.9, 1.55), (-.05, .6, 1.22), 42), (1136, (.02, -3.2, 1.22), (.02, 0, 1.02), 41), (1149, (.16, -2.95, 1.05), (.0, 0, .98), 41), (1155, (.12, -3.1, 1.10), (.0, 0, 1.12), 41), (1163, UP0, UP1, 34)]); glide(f, [(f - 1, v[:3], v[3:6], v[6]), (f + 1, v[:3], v[3:6], v[6])], 0, 7, (0, 0, 1) if f < 1157 else (0, 13, 14)); FL.set(1.12 * (1 - fade(f, 1123, 1129)))
KICKS += [(STICK, .4)]
if __name__ == "__main__": run2(anim)
