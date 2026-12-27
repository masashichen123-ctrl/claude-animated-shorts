# The cargo ship. 105-209 calm sea ("In nineteen ninety-two, a ship was crossing the Pacific. Then"), 210-297 the storm, a container goes overboard and POP, 298-434 the four kinds of toys ("Out came yellow ducks, red beavers, green frogs, and blue turtles").
import os, sys; os.environ["BLIGHT"] = "sea"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx
CALM = ("#1668e0", "#48aaf6", "#d2f2ff", "#1f9fd8"); DARK = ("#1c1450", "#46349c", "#a48ae0", "#4a3aa0")
WV = [(1.05, 17., 205, .11, 1.0, 1.35), (.42, 8.2, 250, .075, 2.2, 1.4), (.17, 4.1, 160, .05, 0.4, 1.4)]
WM, CAP = watermat("w", ("#0b5fc4", "#17a0ea", "#58dcf6"), ("#271a70", "#4d3db4", "#8f83ea"), foam=("#ffffff", "#efe6ff"), haze=("#a6e0fa", "#a48ae0"), z=(-.95, 1.05), hz=(34., 125.), fade=(18., 55.), cap=2.0)
S = Sea("sea", WV, WM, r0=45., c=(3., -5.), R=170., n=200, s_=5.2, inkr=(18., 60.))
# ---------------- the ship: bow to +x, deck at z = 2
SH = _em("ship"); HULLC = T.toon("sh_hull", "#1f9c94", shadow=(.52, .54, .82), ao=False); HRED = T.toon("sh_red", "#d8343c", shadow=(.60, .46, .74), ao=False); HWH = T.toon("sh_white", "#fff4e2", shadow=(.70, .68, .92), ao=False); DECKM = T.toon("sh_deck", "#ffffff", tex=P.planks("sh_deckp", "#d98f56", "#8a5236", 9, joints=True, size=1024, seed=7), shadow=(.60, .50, .80))
def hw(x, u): t = max(0, (x - 4.4) / 5.6); b = max(0, (-8.4 - x) / 1.4); return (2.0 - .22 * (1 - u)) * max(0, 1 - t ** 2.3) ** .75 * (1 - .22 * b * b) + .02
xs = [-9.8, -9.2, -8.4, -6, -3, 0, 2, 4, 5.2, 6.4, 7.4, 8.2, 8.9, 9.4, 9.75, 9.95]; zs = [-1.6, .28, .30, 1.72, 1.74, 2.02]; bm = bmesh.new(); G = []
for x in xs:
    row = []
    for s in (1, -1):
        for z in (zs if s > 0 else zs[::-1]): u = max(0, min(1, z / 2.)); row.append(bm.verts.new((x + (.55 * u ** 1.5 * ss((x - 7) / 3)), s * hw(x, u), z + .55 * ss((x - 4.5) / 5) * (z > 1.5))))
    G.append(row)
n = len(G[0])
for p, q in zip(G, G[1:]):
    for i in range(n - 1): fc = bm.faces.new((p[i], q[i], q[i + 1], p[i + 1])); k = i if i < 6 else 10 - i; fc.material_index = 1 if k <= 0 or i in (0, 10) else 2 if i in (3, 4, 6, 7) else 0
bm.faces.new(G[0]); bm.faces.new(G[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
for fc in bm.faces:
    z = fc.calc_center_median().z - .55 * ss((fc.calc_center_median().x - 4.5) / 5) * (fc.calc_center_median().z > 1.6); fc.material_index = 3 if abs(fc.normal.z) > .8 else 1 if z < .28 else 2 if z > 1.73 else 0
hl = T.mesh_obj("hullb", bm, [HULLC, HRED, HWH, DECKM], "noline", smooth=False); T.uv_box(hl, 2.0); I(hl, .030, SH)
def rail(name, pts, h=.42, r=.030):
    a = tubes(name, [(p + V((0, 0, h)), q + V((0, 0, h))) for p, q in zip(pts, pts[1:])] + [(p + V((0, 0, h * .5)), q + V((0, 0, h * .5))) for p, q in zip(pts, pts[1:])] + [(p - V((0, 0, .06)), p + V((0, 0, h))) for p in pts], r, HWH, 8); a.visible_shadow = True; I(a, .012, SH, False)
for s in (1, -1): rail(f"rl{s}", [V((x + .55 * ss((x - 7) / 3), s * (hw(x, 1) - .10), 2.02 + .55 * ss((x - 4.5) / 5))) for x in (5.6, 6.6, 7.5, 8.3, 9.0, 9.45)])
rail("rlf", [V((9.45 + .55 * ss(2.45 / 3), y * (hw(9.45, 1) - .10), 2.02 + .55 * ss(4.95 / 5))) for y in (-1, 0, 1)])
def windows(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#fff6e6")
    for j, (y, k) in enumerate(((.10, 5), (.44, 4), (.72, 4))):
        for i in range(k): x = w * (i + .5) / k; a, b = w * .36 / k, h * (.11 if j else .14); d.rounded_rectangle((x - a, h * y, x + a, h * y + 2 * b * .82), 18, fill="#2f6fb0", outline="#241726", width=12); d.polygon([(x - a * .5, h * y + 14), (x - a * .05, h * y + 14), (x - a * .6, h * y + 1.5 * b), (x - a * .8, h * y + 1.5 * b)], fill="#8fd0f4")
WINM = T.toon("sh_win", "#ffffff", tex=tex("sh_windows", (900, 900), windows), shadow=(.66, .66, .90), ao=False); o = box("brg", 2.2, 3.1, 3.7, (-7.4, 0, 3.80), WINM); uvplane(o); I(o, .028, SH); ib("brr", 2.6, 3.9, .22, (-7.35, 0, 5.72), HRED, .024, SH); ib("brw", 1.0, 4.5, .16, (-6.55, 0, 4.72), HWH, .020, SH); I(_cyl("fun", .52, 1.7, (-8.2, 0, 6.55), HULLC), .026, SH); I(_cyl("fun2", .535, .42, (-8.2, 0, 6.95), YL_ := T.toon("sh_yel", "#ffd02e", shadow=(.70, .54, .72), ao=False)), .014, SH); I(_cyl("mast", .06, 2.2, (-6.8, 0, 6.8), HWH), .018, SH); I(T.ell("mastb", (.13,) * 3, (-6.8, 0, 7.95), HRED, c="noline"), .02, SH, False)
CC = ("#ff8a2a", "#2f8ff0", "#f0464e", "#45b85a", "#ffc72e", "#8a5cf0", "#ff6fa8")
def side(d, S_, c):
    w, h = S_; q = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); dk = tuple(int(x * .74) for x in q); lt = tuple(min(255, int(x + (255 - x) * .28)) for x in q); d.rectangle((0, 0, w, h), fill=q)
    for i in range(13): x = w * (.06 + .88 * i / 12); d.rounded_rectangle((x - 9, h * .13, x + 9, h * .87), 8, fill=dk); d.rounded_rectangle((x + 9, h * .13, x + 17, h * .87), 4, fill=lt)
    for y in (0, h * .93): d.rectangle((0, y, w, y + h * .07), fill=dk)
def door(d, S_, c):
    w, h = S_; q = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); dk = tuple(int(x * .70) for x in q); d.rectangle((0, 0, w, h), fill=q); d.rectangle((w * .07, h * .05, w * .93, h * .95), outline=dk, width=14)
    for x in (.36, .66): d.rounded_rectangle((w * x - 10, h * .02, w * x + 10, h * .98), 8, fill="#fff4e2", outline="#241726", width=5); d.rounded_rectangle((w * x - 34, h * .50, w * x + 34, h * .55), 8, fill="#fff4e2", outline="#241726", width=5)
CMAT = [T.toon(f"sh_c{i}", "#ffffff", tex=tex(f"sh_cont{i}", (1024, 512), lambda d, S_, c=c: side(d, S_, c)), shadow=(.60, .54, .82), ao=False) for i, c in enumerate(CC)]; DM = T.toon("sh_door", "#ffffff", tex=tex("sh_doort", (420, 860), lambda d, S_: door(d, S_, CC[4])), shadow=(.60, .54, .82), ao=False); INS = T.toon("sh_ins", "#7a3a5a", shadow=(.5, .45, .7), ao=False)
L_, B_ = 2.6, 1.3
def cont(name, k, par, loc): o = box(name, L_, B_, B_, loc, CMAT[k]); uvplane(o); I(o, .026, par); return o
for i, x in enumerate((-4.35, -1.65, 1.05, 3.75)):
    for j, y in enumerate((-.69, .69)):
        for t in range(3):
            if i == 3 and t == 2: continue
            cont(f"ct{i}{j}{t}", (i * 3 + j * 2 + t * 5 + (i == 2)) % 7 if (i * 3 + j * 2 + t * 5) % 7 != 4 else 5, SH, (x, y, 2.05 + B_ / 2 + t * (B_ + .035)))
# the container that goes overboard: open shell with two doors on its +x end
CF = _em("cf"); CF.rotation_mode = "QUATERNION"; bm = T.bm_box(L_, B_, B_); [bm.faces.remove(q) for q in list(bm.faces) if q.normal.x > .5 or q.calc_center_median().x > L_ / 2 - 1e-4]; o = T.mesh_obj("cfb", bm, CMAT[4], "noline", smooth=False); uvplane(o); I(o, .026, CF); q_ = T.bm_box(L_ - .10, B_ - .10, B_ - .10); [q_.faces.remove(q) for q in list(q_.faces) if q.calc_center_median().x > L_ / 2 - .06]; bmesh.ops.reverse_faces(q_, faces=q_.faces[:]); o = T.mesh_obj("cfi", q_, INS, "noline", smooth=False); o.parent = CF; o.location = (.045, 0, 0)
for k, (a, b) in enumerate((((0, B_ / 2 - .03), (B_, .06)), ((0, -B_ / 2 + .03), (B_, .06)), ((B_ / 2 - .03, 0), (.06, B_)), ((-B_ / 2 + .03, 0), (.06, B_)))): ib(f"cfr{k}", .07, b[0], b[1], (L_ / 2 - .02, a[0], a[1]), T.toon("sh_cfr", "#e09a10", shadow=(.60, .5, .74), ao=False), .008, CF)
DO = []
for s in (-1, 1): e = _em(f"do{s}"); e.parent = CF; e.location = (L_ / 2 + .035, s * B_ / 2, 0); o = box(f"dob{s}", .05, B_ / 2 - .015, B_ - .02, (0, -s * (B_ / 4 - .004), 0), DM); uvplane(o); I(o, .016, e); DO.append((e, s))
# ---------------- people, toys, weather
CP = Act(Char("cp", shirt="#24408f", hair="#e8e2f0", hair_style="none", moustache=True), 3); hairdo(CP.ch, "#e8e2f0", .30); peak_cap(CP.ch, "#ffffff", "#24408f", "#1f1b2b", brass=True); CP.ch.root.parent = SH
BN = _em("bino"); m_ = sf("bino", "#4a3f66", gloss=.4)
for s in (-1, 1): I(lathe(f"bn{s}", [(0, 0), (.040, 0), (.044, .05), (.058, .12), (.058, .16), (0, .16)], m_, "noline", 24), .008, BN, False); b = bpy.data.objects[f"bn{s}"]; b.rotation_euler = (math.pi / 2, 0, 0); b.location = (s * .062, 0, 0)
BN.parent = SH; ib("bnm", .06, .05, .03, (0, -.05, 0), m_, .006, BN)
KD = ("duck", "beaver", "frog", "turtle"); HT = {k: Toy(k, "h" + k[:2], .016, k == "duck") for k in KD}; M = flockmesh(KD, .024, .6); RM = ringm("rm", .47, .07, 5, 1.12); RM.hide_render = True; r = random.Random(4); FL = []
K_ = .56; SLX = {"duck": 2.75, "beaver": 3.95, "frog": 5.15, "turtle": 6.35}; SY = -10.4; T0 = {"duck": 318, "beaver": 347, "frog": 372, "turtle": 399}     # splash down on the word
for kd in KD:
    for i in range(9):
        x = SLX[kd] + (-.80, .15, .85, -.40, .55, -1.0, 1.05, -.1, .4)[i] * 1.0 + r.uniform(-.1, .1); y = SY + (1.05, 1.30, 1.0, 2.0, 2.1, 3.0, 3.1, 3.7, 4.6)[i] + r.uniform(-.12, .12)
        if abs(x - 4.35) < 1.05 and y > -8.4: x += 1.6 if x > 4.35 else -1.6
        FL.append((inst(f"fl{kd}{i}", M[kd]), inst(f"fr{kd}{i}", RM.data), x, y, r.uniform(-25, 25), T0[kd] - 9 + i * 1.9, r.uniform(0, 6)))
BU = [(inst(f"bu{i}", M[KD[(i * 3) % 4]]), i) for i in range(26)]                        # the first burst, thrown past the camera
HR = {k: ringm("hr" + k[:2], .47, .06, 3, 1.12) for k in KD}; SP = {k: Splash("sp" + k[:2], 11, .055, .008) for k in KD}; SB = Splash("sb", 30, .125, .014); BOW = [T.ell(f"bow{i}", (1, 1, 1), (0, 0, 0), FOAMM, c="noline", seg=18, rings=12) for i in range(9)]; [I(o, .05, e=False) for o in BOW]
PUF = [I(blob(f"puf{i}", (1, 1, 1), (0, 0, 0), FOAMM, "noline", i, 20, 14), .06, e=False) for i in range(12)]; ST = stars(8, "st", "#ffe04a"); WP = Wipe()
CLA = [cloud_(f"ca{i}", p, s, i, soft('cl_day', '#ffffff', shade=(.74, .80, .98), lo=-.2, hi=1.0), .05) for i, (p, s) in enumerate((((-46, 62, 17), 6.), ((-22, 90, 26), 7.), ((-70, 60, 34), 7.), ((8, 95, 20), 5.)))]; DKC = soft("sky_dark", "#7a68c0", shade=(.52, .48, .74), lo=-.2, hi=1.); CLB = [cloud_(f"cb{i}", (0, 0, 0), s, i + 7, DKC, .055, 7) for i, s in enumerate((9., 8., 10., 8.5, 9.5, 7.))]
BP_ = [(-52, 62, 38), (-30, 74, 45), (-9, 84, 40), (-70, 50, 30), (14, 88, 46), (-40, 90, 30)]
GU = []
for i in range(2):
    e = _em(f"gu{i}"); I(T.ell(f"gub{i}", (.30, .11, .11), (0, 0, 0), HWH, c="noline"), .018, e, False); I(T.ell(f"guk{i}", (.07, .035, .03), (.33, 0, 0), BILL, c="noline"), .012, e, False); L = []
    for s in (-1, 1): w = _em(f"guw{i}{s}"); w.parent = e; I(T.ell(f"guq{i}{s}", (.14, .34, .024), (0, s * .32, 0), HWH, c="noline"), .016, w, False); L.append((w, s))
    GU.append((e, L))
BOLT = T.mesh_obj("bolt", (lambda b: (b.faces.new([b.verts.new((x, 0, z)) for x, z in ((0, 0), (1.6, 0), (.7, -2.6), (2.1, -2.6), (-.9, -7.4), (.0, -3.6), (-1.3, -3.6))]), b)[1])(bmesh.new()), selflit("bolt", "#fff27a", 1.2), "noline"); BOLT.location = (-27, 60, 27); BOLT.visible_shadow = False
finish_uv(); tinted((), skip=("char_outline",)); KICKS += [(278, 1.), (290, 1.2)]
F0, F1 = 259, 277; CFP = V((4.35, -7.0, .0))
def storm(f): return ss((f - 205) / 22) * (1 - .80 * ss((f - 296) / 34))
def anim(f):
    k = storm(f); STK.default_value = k; S.amp = lerp(.26, 1.0, ss((f - 205) / 34)) if f < 285 else lerp(1., .30, ss((f - 285) / 30)); CAP.default_value = lerp(3.0, .95, k); fl = .55 * bump(f, 223, 7); a = mixc("#ffffff", "#a79ae6", k); AMB.default_value = tuple(x + fl for x in a[:3]) + (1,); sky2(CALM, DARK, k); light(V((.50, .74, -.62)), 1.); OFFK.default_value = (.045 * min(f, 262) - 5, 0, 0, 1); BOLT.hide_render = not 219 <= f < 227
    for i, o in enumerate(CLB): u = 1 - (1 - ss((f - 198 - i * 2) / 26)) ; p = V(BP_[i]); o.location = p + V((-60 * (1 - u) * (1 if i % 2 else -1) * .8 - 26 * ss((f - 300) / 60) * (1 if i % 2 else -1), 0, 30 * (1 - u))); o.hide_render = f < 196
    for i, (e, L) in enumerate(GU): u = (f - 105) / 105; e.location = (lerp(3.2, 9.4, u) + 2.0 * i * lerp(-1, 1, u), -3.0 - 1.4 * i, 6.6 - .9 * i + .25 * math.sin(f * .07 + i)); show(e, 1. if f < 212 else 0); [setattr(w, "rotation_euler", (s * (.25 + .5 * math.sin(f * .40 + i)), 0, 0)) for w, s in L]
    # ---- ship: heaves, pitches and rolls with the sea
    rl = .045 * math.sin(f * .055) * (1 - k) + key(f, (205, 0.), (222, -.10), (240, .30), (258, .40), (272, -.16), (290, .14), (312, -.08), (340, .05), (400, -.04), (440, .02)); pt = .020 * math.sin(f * .05 + 1) + key(f, (208, 0.), (226, .075), (246, -.095), (264, .070), (286, -.05), (320, .03), (360, -.02), (440, 0.)); hv = .55 * float(S.h(0, 0, f)); back = 13 * ss((f - 286) / 60); SH.location = (-back, 3.2 * ss((f - 280) / 40), hv - .15); SH.rotation_euler = (rl, pt, 0)
    # ---- captain on the bow deck
    lk = ss((f - 193) / 8); hd = ss((f - 214) / 8); cx, cy, cz = 7.95, -.20, 2.62; CP.at(cx, cy, 34 + 10 * lk - 60 * ss((f - 262) / 7)); CP.z = cz; tw = math.sin(f * .12)
    if f < 214: bl = V((.0, -.42, 1.26)); al, ar = (.135, -.41, 1.24), (-.135, -.41, 1.24); al, ar = (tuple(V(al).lerp(V((.20, -.16, .72)), lk)), tuple(V(ar).lerp(V((-.20, -.20, .78)), lk))); ex = "happy" if f < 193 else "confused" if f < 206 else "pt_fear"
    else: al, ar = tuple(V((.20, -.16, .72)).lerp(V((.24, -.10, 1.40 + .03 * math.sin(f * .9))), hd)), tuple(V((-.20, -.20, .78)).lerp(V((-.26, -.10, 1.38 + .03 * math.sin(f * .9 + 1))), hd)); ex = "pt_scream" if f > 238 else "pt_fear"
    CP.pose(f, ex, armL=al, armR=ar, nb=True, head_yaw=.10 * tw * (1 - lk), head_nod=-.28 * lk * (1 - ss((f - 236) / 6)), head_tilt=.05 * math.sin(f * .5) * hd, lean=.05 * (1 - lk), look=0); Rz = Matrix.Rotation(CP.yaw, 3, "Z"); BN.location = V((cx, cy, cz)) + Rz @ (V((0, -.30, 1.235)).lerp(V((.0, -.24, .72)), lk) if f < 214 else V((0, -.24, .72))); BN.rotation_euler = (0, 0, CP.yaw); show(BN, 1.15 * (1 - ss((f - 205) / 6)))
    # ---- the container slides, tips, falls, floats
    bpy.context.view_layer.update(); M_ = SH.matrix_world; L0 = V((3.75, -.69, 2.05 + B_ / 2 + 2 * (B_ + .035))); QS = M_.to_quaternion(); sl = max(0, min(1, (f - 238) / (F0 - 238))) ** 2.0; pl = lambda f: V((CFP.x, CFP.y, float(S.h(CFP.x, CFP.y, f)) + .18 * math.exp(-max(0, f - 284) / 14) * math.sin((f - 284) * .42)))
    QF = V((0, 0, 1)).rotation_difference(V((0, 0, 1)).lerp(S.n(CFP.x, CFP.y, f, .9), .5).normalized()) @ Euler((D2(5) * math.sin(f * .07), D2(4) + D2(3) * math.sin(f * .09), D2(-90 + 14 * math.sin(f * .02)))).to_quaternion()
    P0 = M_ @ (L0 + V((0, -1.75 * sl, 0))); wob = .035 * math.sin(f * 1.1) * ss((f - 226) / 6) * (f < 238)
    if f < F0: CF.location = P0; CF.rotation_quaternion = QS @ Euler((.42 * max(0, sl - .45) / .55, 0, wob)).to_quaternion()
    elif f < F1: u = (f - F0) / (F1 - F0); a = P0; b = pl(F1) + V((0, 0, -.5)); q = a.lerp(b, u); q.z = a.z + (b.z - a.z) * (.25 * u + .75 * u * u); CF.location = q; CF.rotation_quaternion = (QS @ Euler((.42, 0, 0)).to_quaternion()).slerp(QF, ss(u) * .8) @ Euler((TAU * 0 + 1.1 * math.sin(math.pi * u), .5 * math.sin(math.pi * u), 0)).to_quaternion()
    else: t = (f - F1); d = -.5 - .75 * math.sin(min(math.pi, t * math.pi / 9)) * (t < 9) if t < 9 else -.5 * (1 - ss((t - 9) / 6)) * 0 - .5 + .5 * ss((t - 9) / 6); CF.location = pl(f) + V((0, 0, d)); q8 = (QS @ Euler((.42, 0, 0)).to_quaternion()).slerp(QF, .8); CF.rotation_quaternion = q8.slerp(QF, ss(t / 9))
    sh = .05 * math.sin(f * 2.3) * ss((f - 282) / 4) * (f < 290); CF.scale = (1 + sh, 1 - sh, 1 - sh); op = eo((f - 289) / 6, 3); swg = .16 * math.sin((f - 295) * .30) * math.exp(-max(0, f - 295) / 18) * (f > 295); [setattr(e, "rotation_euler", (0, 0, s * (2.35 * op + swg))) for e, s in DO]
    SB.off(); SB.go(f, F1 - 1, (CFP.x, CFP.y - .9, float(S.h(CFP.x, CFP.y - .9, f))), 1.7, 17, v=.17, vz=.21, g=.020, rk=.01)
    # ---- POP
    bpy.context.view_layer.update(); mth = CF.matrix_world @ V((L_ / 2 - .2, 0, 0)); ax = V((0, -1, 0))
    for o, i in BU:
        q = random.Random(i * 5 + 1); t = f - 289.5 - (i % 5) * 1.6; o.hide_render = not (0 < t < 26)
        if 0 < t < 26: vx, vz = q.uniform(-.13, .13), q.uniform(.07, .19); vx += math.copysign(.055, vx); hi_ = i % 4 == 0; vz += .16 * hi_; o.location = mth + V((vx * t, -(.26 if hi_ else .12) * t, vz * t - (.003 if hi_ else .0095) * t * t)); o.rotation_quaternion = Euler((t * q.uniform(-.2, .2), t * q.uniform(-.2, .2), q.uniform(-.5, .5) + t * q.uniform(-.08, .08))).to_quaternion(); o.scale = (.46 * min(1, .2 + t / 4),) * 3; o.hide_render = o.location.z < -1.3 or f >= 312
    for i, o in enumerate(PUF): t = (f - 290 - (i % 3)) / 12; a = i * 2.4; show(o, .27 * math.sin(math.pi * min(1, t ** .6)) * (.7 + .3 * (i % 2)) if 0 < t < 1 else 0); o.location = mth + V((math.cos(a) * (.55 + 1.0 * max(0, t)), -.6 - .7 * max(0, t), math.sin(a) * (.5 + .8 * max(0, t))))
    [show(o, 0) for o in ST]; burst(ST, f, 290, mth + V((0, -.7, 0)), .8, 1.9, .24, 15)
    # ---- one kind after the other
    for kd in KD:
        t = HT[kd]; t0 = T0[kd]; x, w = SLX[kd], f - t0; z = lambda X, Y: float(S.h(X, Y, f)); fly = 17; on = w > -fly; t.hide(not on); HR[kd].hide_render = w < 0; SP[kd].off()
        if not on: continue
        g = max(0, w)
        if w < 0:
            u = 1 + w / fly; a = mth; b = V((x, SY, z(x, SY))); p = a.lerp(b, u); p.z += 4 * .80 * u * (1 - u); t.put(p, 25 * (1 - u), K_ * min(1, .3 + u * 3), None, pitch=-360 * (1 - ss(u)), roll=0); t.act(lid=0., wing=.9, beak=.8, look=(0, .3))
        else:
            dp = -.26 * math.exp(-g / 3.0) * math.cos(g * .5); jy = 0; kw = {}
            if kd == "duck": q = bump(f, 336, 8); t.act(lid=.46, beak=.8 * q, wing=.15 + .8 * bump(f, 333, 12) * (.6 + .4 * math.sin(f * .9)), nod=-8 * q - 3, tilt=5 * math.sin(f * .12), yaw=8 * math.sin(f * .06)); yw = 12
            elif kd == "beaver": q = bump(f, 364, 9); t.act(lid=lerp(.12, .5, ss((f - 372) / 6)), look=(.2 * math.sin(f * .1), .1), wing=.25 + 1.6 * q * (.6 + .4 * math.sin(f * .9)), nod=-6 * q, tilt=9 * q * math.sin(f * .55), yaw=-6 + 10 * math.sin(f * .07)); yw = -6
            elif kd == "frog": hp = max(0, math.sin((f - 385) * math.pi / 12)) if 385 <= f <= 397 else 0; jy = .62 * hp; t.act(lid=.0 if hp > .02 or f < 385 else .30, look=(0, .3 * (hp > 0)), wing=.2 + .9 * hp, nod=-10 * hp, tilt=5 * math.sin(f * .13), stretch=.05 * hp); yw = 6; kw = dict(sq=1 + .16 * bump(f, 386, 4) - .18 * bump(f, 382, 3) - .16 * bump(f, 399, 3))
            else: fp = ss((f - 407) / 13); jy = .10 * math.sin(math.pi * fp) * (0 < fp < 1); t.act(lid=lerp(.05, .42, fp), wing=.35 + .4 * math.sin(f * 1.3) * (1 - fp), look=(0, .2), yaw=-10 * fp, stretch=0); yw = -14 + 360 * fp
            swim(t, S, x, SY, f, yw, K_, .7, dp + jy, **kw)
            R_ = HR[kd]; R_.location = (x, SY, z(x, SY) + .006); R_.rotation_quaternion = V((0, 0, 1)).rotation_difference(S.n(x, SY, f, .3)) @ Euler((0, 0, D2(yw))).to_quaternion(); show(R_, K_ * ss(g / 5) * (1 + .25 * bump(f, 398, 6) * (kd == "frog"))); SP[kd].go(f, t0, (x, SY, z(x, SY)), .62, 20, v=.085, vz=.15, clear=True, rk=.5)
            if kd == "frog" and f >= 397: SP[kd].off(); SP[kd].go(f, 397, (x, SY, z(x, SY)), .5, 18, v=.085, vz=.15, clear=True, rk=.5)
    for o, rg, x, y, a, t0, p in FL:
        t = f - t0; o.hide_render = rg.hide_render = t <= 0
        if t > 0: u = min(1, t / 14); bput(o, S, x, y, f, a + 6 * math.sin(f * .07 + p), .54, .7, 4 * math.sin(f * .13 + p)); b = V(o.location); b.z += -.20 * math.exp(-(t - 14) / 4) * math.cos((t - 14) * .5) if t > 14 else 0; o.location = mth.lerp(b, u) + V((0, 0, 4 * (.75 + .25 * math.sin(p)) * u * (1 - u))); o.scale = (.54 * min(1, .25 + t / 5),) * 3; rg.location = (x, y, float(S.h(x, y, f)) + .01); rg.rotation_quaternion = o.rotation_quaternion; rg.scale = (max(1e-4, .54 * ss((t - 14) / 5)),) * 3
    # ---- spray at the bow
    bw = M_ @ V((9.6, 0, 0))
    for i, o in enumerate(BOW): u = ((f * (.030 + .02 * k) + i / 9) % 1); s = 1 if i % 2 else -1; o.location = (bw.x - 3.4 * u, bw.y + s * (.18 + 1.75 * u ** .7), float(S.h(bw.x - 3.4 * u, bw.y + s * 1.2, f)) + .10 * math.sin(math.pi * u)); show(o, (.20 + .16 * k) * math.sin(math.pi * u) ** .6 * (1 - ss((f - 262) / 18)))
    # ---- camera
    cz_ = .55 * float(S.h(4.5, SY, f)); c = V((0, 0, cz_)); g = lambda x, dy=0, z=.62, l=.42, dx=0.: ((x + dx, SY - 2.75 + dy, z + cz_), (x, SY, l + cz_))
    A1, B1 = g(SLX["duck"] + .1, .35, .74, .46, .35); A2, B2 = g(SLX["beaver"], .30, .70, .44, .1); A3, B3 = g(SLX["frog"], .20, .74, .50, -.1); A4, B4 = g(SLX["turtle"], .30, .80, .40, -.35)
    cams(f, [(105, 0, 214, (24.5, -14.6, 9.6), (3.0, -.2, 2.3), 45, (13.0, -6.9, 5.1), (8.1, -.2, 3.60), 44, -1.0, 9, V((7.9, -.2, 3.6)), .0), (194, 34, 266, (16.8, -14.2, 5.3), (5.4, -1.0, 3.7), 47, (14.2, -15.8, 4.6), (5.0, -2.6, 3.0), 48, 2.6, 9, V((4, -2, 3.5)), .0),
             (256, 19, 300, (6.4, -14.2, 2.4), (4.35, -6.6, .75), 44, (5.1, -12.6, 1.7), (4.35, -7.0, .62), 44, 1.2, 9, V((4.35, -8., .6)), .0), (296, 24, 344, A1, B1, 42, (A1[0] - .25, A1[1] + .25, A1[2]), B1, 41, -1.2, 7, V((SLX["duck"], SY, .4)), .1), (338, 16, 370, A2, B2, 42, (A2[0] + .2, A2[1] + .2, A2[2]), B2, 41, 1.0, 7, V((SLX["beaver"], SY, .4)), .1),
             (364, 15, 397, A3, B3, 42, (A3[0] + .2, A3[1] + .15, A3[2]), B3, 41, -.8, 7, V((SLX["frog"], SY, .4)), .1), (392, 14, 418, A4, B4, 42, (A4[0] - .1, A4[1] + .15, A4[2]), B4, 41, .8, 7, V((SLX["turtle"], SY, .4)), .1), (414, 18, 440, (4.9, SY - 8.8, 3.3 + cz_), (4.55, SY + .9, .55 + cz_), 46, (4.6, SY - 10.6, 4.1 + cz_), (4.55, SY + .9, .55 + cz_), 46, 0, 8, V((4.5, SY, .4)), .2)])
    S.set(f); WP.set(.5 * (f - 424) / 11 if f > 424 else 0)
if __name__ == "__main__": finish(anim)
