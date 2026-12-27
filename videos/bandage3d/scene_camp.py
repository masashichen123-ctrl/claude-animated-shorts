# The scout camp at night. 1114-1203 "They even put them in first aid kits for Boy Scouts. And now they're..."
import os; os.environ["BLIGHT"] = "camp"
from bkit import *; from bkit import _em, _hull, _cyl, _solid
OPN = (1125, 1132, 1140); TREE, DOG, THR, MOON = 1152, 1160, 1172, 1188; SX = (-.36, .16, .68); SY = .80; TBY = .30; TBZ = .44
def skyp(d, S): nightsky(d, S, ("#16124a", "#241a66", "#3f2a86", "#6a3f9e", "#8a4fa8"))
o = pic("sky", tex("ca_sky", (1600, 1600), skyp), 46, 46, (0, 34, 16), d=.02)
def grass(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#4a8a6a"); r = random.Random(3); [d.line((x, y, x + r.uniform(-8, 8), y - r.uniform(14, 34)), fill=r.choice(("#3a7460", "#5c9f78", "#6cb084")), width=5) for x, y in ((r.uniform(0, w), r.uniform(0, h)) for _ in range(420))]
o = T.box("grd", (40, 40, .1), (0, 13, -.05), T.toon("ca_grass", "#ffffff", tex=tex("ca_grassp", (900, 900), grass), shadow=(.56, .50, .86)), c="noline"); T.uv_box(o, 2.4)
PIN, PIN2, BRK, BRKL = bm_("pin", "#2f7a6a", shade=(.52, .48, .84)), bm_("pin2", "#2a5f78", shade=(.52, .48, .84)), bm_("brk", "#9a6448", shade=(.60, .48, .74)), bm_("brkl", "#c08a5c", shade=(.64, .52, .74))
def pine(nm, x, y, k, m): lath(nm + "t", [(0, -.1), (.10 * k, -.1), (.08 * k, .5 * k), (0, .5 * k)], BRK, (x, y, 0), .010, None, 16); lath(nm, [(0, .30 * k), (.62 * k, .30 * k), (.60 * k, .36 * k), (.30 * k, .95 * k), (.48 * k, .92 * k), (.46 * k, .98 * k), (.22 * k, 1.5 * k), (.36 * k, 1.47 * k), (.34 * k, 1.53 * k), (0, 2.25 * k)], m, (x, y, 0), .014, None, 22, smooth=False)
for i, (x, y, k) in enumerate(((-2.0, 4.2, 1.15), (-1.15, 6.6, 1.4), (.15, 7.6, 1.2), (1.35, 6.9, 1.5), (2.5, 5.0, 1.35), (3.6, 7.2, 1.6), (-3.4, 6.4, 1.6), (-2.6, 8.6, 1.7), (.9, 9.6, 1.5))): pine(f"pn{i}", x, y, k, PIN if i % 2 else PIN2)
for i, (x, y, r, c) in enumerate(((-7, 17, 6.5, "#3a4a8a"), (6, 19, 7.5, "#44489a"), (0, 24, 8, "#4c4aa4"))): o = T.ell(f"hl{i}", (r * 1.5, 3, r * .55), (x, y, 0), bm_("hl" + c[1:], c, shade=(.80, .74, .94)), c="noline", seg=48, rings=24); _hull(o, .03, taper=0)
def tent(nm, x, y, k, m, m2, rot):
    e = _em(nm); e.location = (x, y, 0); e.rotation_euler = (0, 0, rot); bm = bmesh.new(); a = [bm.verts.new(q) for q in ((-.75 * k, -.6 * k, -.05), (0, -.6 * k, 1.05 * k), (.75 * k, -.6 * k, -.05), (-.75 * k, .8 * k, -.05), (0, .8 * k, 1.05 * k), (.75 * k, .8 * k, -.05))]; [bm.faces.new([a[i] for i in L]) for L in ((0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 1), (3, 4, 5), (0, 3, 5, 2))]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(nm + "b", bm, m, "noline", smooth=False), .014)
    bm = bmesh.new(); f_ = [bm.verts.new((x_ * k, -.612 * k, z * k)) for x_, z in ((-.30, 0), (0, .80), (.30, 0))]; bm.faces.new(f_); q = T.mesh_obj(nm + "d", bm, m2, "noline", smooth=False); _solid(q, .02); A(e, q, .008)
tent("t1", -1.45, 3.0, 1.05, bm_("tn1", "#ff8a4a", shade=(.64, .46, .74)), flatm("tnin", "#ffd98a", 1.05), .35); tent("t2", 1.75, 3.5, 1.1, bm_("tn2", "#4a9ae8", shade=(.58, .52, .84)), flatm("tnin", "#ffd98a", 1.05), -.30)
# log table: a split log on two stumps
ib("lgt", 1.62, .40, .10, (.16, TBY, TBZ - .055), BRKL, .04, .010); [ic(f"stm{x}", .15, .42, (x, TBY, .16), BRK, None, .010) for x in (-.42, .74)]
# the tree with a face
TRX, TRY = 1.24, .92; lath("trk", [(0, -.1), (.30, -.1), (.20, .16), (.165, .6), (.155, 1.3), (.17, 2.2), (.26, 3.2), (0, 3.2)], BRK, (TRX, TRY, 0), .012, None, 30); TE = Eyes("te", .052, 1.1, None); TE.e.location = (TRX - .03, TRY - .150, 1.16); TE.e.rotation_euler = (0, 0, -.12)
TMO = {}; TMO["sad"] = ink_line("tms", [(TRX - .03 + .050 * u, TRY - .172, 1.015 - .028 * u * u) for u in np.linspace(-1, 1, 9)], .0075, None); TMO["smile"] = ink_line("tmh", [(TRX - .03 + .060 * u, TRY - .172, .985 + .036 * u * u) for u in np.linspace(-1, 1, 9)], .0075, None)
BR = tubes("brn", [[V((TRX, TRY, 1.75)), V((TRX - .30, TRY - .05, 1.98)), V((TRX - .62, TRY - .05, 2.02))]], .06, BRK, .010, None, 12, .03); puffball("lvs", [(TRX - .55, TRY + .1, 2.32, .34), (TRX - .10, TRY + .1, 2.55, .42), (TRX + .35, TRY, 2.45, .42), (TRX - .30, TRY + .1, 2.72, .36)], BUSHM2, .012)
# camp fire at the left, behind them the kettle
FX, FY = -1.12, 1.15; [ir(f"fl{i}", (FX + .20 * math.cos(a), FY + .20 * math.sin(a), .03), (FX - .10 * math.cos(a), FY - .10 * math.sin(a), .16), .035, BRKL, .008) for i, a in enumerate((.2, 1.4, 2.7, 3.9, 5.2))]; FLA = []
for i, (c, r, h) in enumerate((("#ff7a2a", .15, .46), ("#ffb52e", .10, .33), ("#fff0a0", .055, .20))): o = lathe(f"fla{i}", [(0, 0), (r * .7, .0), (r, h * .22), (r * .72, h * .55), (r * .25, h * .85), (0, h)], flatm("fl" + c[1:], c, 1.2), "noline", 24, smooth=True); o.location = (FX, FY - .03 * i, .08); o.visible_shadow = False; _hull(o, .010, taper=0) if i == 0 else None; FLA.append(o)
g_ = glow("fgl", (FX, FY - .12, .36), 1.05, "#ffb55a", .55)
finish_uv(); sc.view_settings.exposure = .06
SCT = [scout(i, f"sc{i}") for i in range(3)]; DG = Pet("dog", "dog", .92); TN = [Tin(f"tin{i}", .30, .22, .10, .007, 3) for i in range(3)]; ST = starset(12, "st"); LW = LidWipe(); MO = Moony("moon"); MO.e.location = (1.0, 24, 13.5); MO.e.scale = (2.3,) * 3
[setattr(t.e, "location", (x, TBY, TBZ + .001)) for t, x in zip(TN, SX)]; PT = plaster("pt", .20, .072, .17, .010, "pink", .006); PG = plaster("pg", .17, .062, .10, .010, "blue", .006); PM = plaster("pm", 1.06, .37, 1.0, .03, "tan", .024); mgl = glow("mgl", (1.0, 24.6, 13.5), 5.2, "#ffe9a0", .5)
bpy.context.view_layer.update(); ML = MO.e.matrix_world @ MO.spot(*Moony.PL)
CAM_ = [(1104, (.12, -2.90, 1.30), (.12, .8, .82), 45), (1124, (.12, -2.80, 1.28), (.12, .8, .82), 45), (1140, (.30, -2.85, 1.26), (.30, .8, .84), 45), (1152, (.52, -3.00, 1.24), (.52, .8, .86), 46), (1163, (.00, -3.00, 1.22), (.00, .8, .88), 46), (1174, (.14, -2.80, 1.22), (.18, 1.4, 1.14), 46), (1190, (.40, -2.55, 1.60), (.80, 12, 7.0), 40), (1204, (.55, -2.50, 1.90), (1.0, 24, 13.5), 21)]
def anim(f):
    reset(ST); C.ARM_L = .235; w = math.sin(f * .2); [setattr(o, "scale", (1 + .08 * math.sin(f * .7 + i * 2), 1, 1 + .16 * math.sin(f * .9 + i * 1.7))) for i, o in enumerate(FLA)]; [setattr(o, "rotation_euler", (0, .07 * math.sin(f * .5 + i), 0)) for i, o in enumerate(FLA)]
    for i, (t, q) in enumerate(zip(TN, OPN)): t.open(clamp((1 - math.exp(-(f - q) / 2.2)) * (1 + .22 * damp(f - q, 4, .9)), 0, 1.1) if f > q else 0); burst(ST[4 * i:4 * i + 4], f, q, (SX[i], TBY + .06, TBZ + .26), .10, .20, .036, 12) if f < 1147 else None
    # ---------------- moon
    n = f - MOON; MO.ey.pose(.62 if n < -2 else 1 if f % 41 > 2 else .1, (-.3, -.7) if n < 0 else (.0, -.2), "up" if n >= -2 else None, 1 + .12 * bump(f, MOON + 3, 7)); MO.e.rotation_euler = (0, .05 * damp(n, 8, .6) if n > 0 else 0, 0)
    # ---------------- scouts: 0 = left (dog), 1 = middle (moon), 2 = right (tree)
    for i, a in enumerate(SCT):
        s = a.ch.scale; q = OPN[i]; x = SX[i]; jy = .07 * abs(math.sin((f - q) * .42)) * fade(f, q, q + 2) * (1 - fade(f, q + 10, q + 14)); rL, rR = V((x + .17, .60, .52)), V((x - .17, .60, .52)); tn = V((x + .19 * (1 if i else -1), TBY + .03, TBZ + .13)); yaw = 0; lean = 0.; hy = 0; hn = .10; ld = lambda s_: V((x + .185 * s_, TBY + .10, TBZ + .13))
        aL, aR = rL.lerp(ld(1), fade(f, q - 7, q - 1)), rR.lerp(ld(-1), fade(f, q - 7, q - 1)); up = fade(f, q, q + 3) * (1 - fade(f, q + 9, q + 14)); aL = aL.lerp(V((x + .24, .62, 1.02 * s + .05)), up); aR = aR.lerp(V((x - .24, .62, 1.02 * s + .05)), up); ex = pick(f, "smile", (q - 1, "gr_awe"), (q + 12, "dl_joy"))
        if i == 2:          # tree
            k0, k1 = fade(f, 1143, 1146), fade(f, 1146, TREE); tp = V((TRX - .140, TRY - .115, .765)); aL = aL.lerp(tn, k0).lerp(tp + V((-.02, -.05, 0)), k1).lerp(V((x + .33, .66, .90)), fade(f, TREE + 3, TREE + 9)); yaw = 38 * k1 * (1 - fade(f, TREE + 4, TREE + 10)); hy = .35 * k1 * (1 - fade(f, TREE + 5, TREE + 11)); ex = pick(f, ex, (1144, "tn_down"), (TREE - 1, "ck_strain"), (TREE + 3, "dl_joy"), (THR, "tn_awe"))
        if i == 0:          # dog
            k0, k1 = fade(f, 1150, 1154), fade(f, 1154, DOG); aR = aR.lerp(tn, k0)
            hr = aR; yaw = -34 * k1 * (1 - fade(f, DOG + 4, DOG + 10)); hy = -.30 * k1 * (1 - fade(f, DOG + 5, DOG + 11)); ex = pick(f, ex, (1151, "tn_down"), (DOG + 2, "dl_joy"), (THR, "tn_awe"))
        if i == 1: k0 = fade(f, 1155, 1159); k1 = fade(f, 1159, 1168); k2 = ss((f - 1168) / 4.); aL = aL.lerp(tn, k0).lerp(V((x + .24, .53, .70)), k1).lerp(V((x + .26, .50, 1.03)), k2).lerp(V((x + .36, .66, .98)), fade(f, 1176, 1182)); aR = aR.lerp(V((x - .24, .58, 1.02)), k1 * (1 - fade(f, 1174, 1180))); lean = -.12 * k1 * (1 - k2) + .16 * k2 * (1 - fade(f, 1175, 1181)); hn = .10 * (1 - k1) - .22 * k1; ex = pick(f, ex, (1156, "tn_down"), (1161, "ck_strain"), (THR, "cc_teeth"), (1178, "tn_awe")); jy += .10 * math.sin(math.pi * clamp((f - 1169) / 8))
        look = fade(f, THR + 2, THR + 8); hn = hn * (1 - look) - .28 * look if i != 1 else hn
        if i == 0: DGK = (k1, tn)
        a.at(x, SY, yaw, jy); a.pose(f, ex, armL=aL, armR=aR, lean=lean, head_nod=hn, head_yaw=hy + .10 * math.sin(f * .11 + i * 2) * (1 - look), head_tilt=.05 * math.sin(f * .17 + i), nb=q - 2 < f < q + 8)
        if i == 0:
            hd = math.sin((f - 1118) * .5); DG.pose(f, -.80, .56, 0, 18, "sit", look=(.5, .3), hy=.35 - .35 * fade(f, 1150, 1156), mouth="open" if f < 1154 or f > DOG + 3 else "smile", pant=True, brow="up", wide=1 + .15 * bump(f, DOG + 2, 7), wag=1., hop=.04 * abs(math.sin((f - DOG) * .5)) * (f > DOG + 3) * (1 - fade(f, 1176, 1184)), tilt=.12 * bump(f, DOG + 1, 6))
            bpy.context.view_layer.update(); hp = V(DG.HW((.045, DG.hf(.045, DG.HC.z + .085) - .004, DG.HC.z + .085))); hq = V(DG.HW((.045 + .02, DG.hf(.045, DG.HC.z + .085) - .10, DG.HC.z + .085 + .075))); nd = (hq - hp).normalized(); aR = aR.lerp(hp + nd * .035, k1).lerp(V((x - .33, .66, .90)), fade(f, DOG + 3, DOG + 9)); a.pose(f, ex, armL=aL, armR=aR, lean=lean + .10 * k1 * (1 - fade(f, DOG + 4, DOG + 9)), head_nod=hn, head_yaw=hy + .10 * math.sin(f * .11) * (1 - look), head_tilt=.05 * math.sin(f * .17), nb=q - 2 < f < q + 8)
    # ---------------- the three plasters
    MT = Matrix.Translation(tp + V((.012, .006, 0))) @ Matrix.Rotation(-.90, 4, "Z") @ Matrix.Rotation(.35, 4, "Y"); h2 = SCT[2].ch.hand_world("L"); inh = lambda h, k: Matrix.Translation(V(h) + V((0, -.03, .02))) @ Matrix.Rotation(k, 4, "Y")
    Ti = lambda i, dx: Matrix.Translation((SX[i] + dx, TBY - .06, TBZ + .085)) @ Matrix.Rotation(-math.pi / 2 + .3, 4, "X") @ Matrix.Rotation(.12, 4, "Y")
    def mixm(A_, B_, u): return Matrix.Translation(A_.translation.lerp(B_.translation, u)) @ A_.to_quaternion().slerp(B_.to_quaternion(), u).to_matrix().to_4x4()
    def go(o, h, M1, u, i, dx, g0): M0 = mixm(Ti(i, dx), inh(h, .2), fade(f, g0, g0 + 4)); o.matrix_world = M1 if u >= 1 else Matrix.Translation(M0.translation.lerp(M1.translation, ss(u))) @ M0.to_quaternion().slerp(M1.to_quaternion(), ss(u)).to_matrix().to_4x4()
    go(PT, h2, MT, clamp((f - TREE + 4) / 4), 2, .04, 1145); MG = Matrix.Translation(hp) @ (-nd).to_track_quat("Y", "Z").to_matrix().to_4x4() @ Matrix.Rotation(-.3, 4, "Y"); go(PG, SCT[0].ch.hand_world("R"), MG, clamp((f - DOG + 4) / 4), 0, -.04, 1152)
    h1 = SCT[1].ch.hand_world("L"); u = clamp((f - THR) / (MOON - THR)); M0 = mixm(Ti(1, .04), inh(h1, .3), fade(f, 1157, 1161)); k0, k1 = .19, 2.3
    if u <= 0: PM.matrix_world = M0 @ Matrix.Scale(k0, 4)
    elif u >= 1: PM.matrix_world = MO.e.matrix_world @ MO.spot(*Moony.PL) if False else Matrix.LocRotScale(MO.e.location, Euler(MO.e.rotation_euler), MO.e.scale) @ MO.spot(*Moony.PL)
    else: g = u ** 1.6; p = V((.42, .47, 1.05)).lerp(ML.translation, g) + V((2.0 * u * (1 - u), 0, 5.5 * u * (1 - u))); kk = lerp(k0, k1, g ** .9); PM.matrix_world = Matrix.Translation(p) @ (M0.to_quaternion().slerp(ML.to_quaternion(), u).to_matrix().to_4x4()) @ Matrix.Rotation(math.tau * 2 * (1 - u), 4, "Y") @ Matrix.Scale(kk, 4)
    TE.pose(1 if f % 37 > 2 else .1, (-.6, -.5) if f < THR else (-.4, .8), "sad" if f < TREE else "up", 1 + .2 * bump(f, TREE + 2, 6)); [hide(o, (k == "smile") != (f >= TREE)) for k, o in TMO.items()]
    if f >= 1147: burst(ST[:4], f, TREE, MT.translation + V((-.02, -.08, .02)), .10, .18, .034, 10); burst(ST[4:8], f, DOG, hp + V((0, -.06, .06)), .12, .20, .034, 10)
    if f >= MOON: burst(ST[8:], f, MOON, ML.translation + V((1.0, -.8, 1.1)), .5, 1.3, .34, 12)
    glide(f, CAM_, 0, 9, V((.2, .7, .9)) if f < 1175 else V((1.0, 24, 13.5))); LW.set((f - 1104) / 20.)
KICKS += [(q, .2) for q in OPN] + [(TREE, .3), (DOG, .3)]
if __name__ == "__main__": run2(anim)
