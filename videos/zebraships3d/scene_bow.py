# The zebra ship. 0-142 the hook ("This warship is painted like a zebra. And that does NOT make it harder to see."), 1184-1304 the end ("But the stripes were never meant to hide the ship. They were meant to hide where it's GOING!"), which runs into frame 0.
import os, sys; os.environ["BLIGHT"] = "zday"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zkit import *; from zkit import _em, _hull, _cyl, _hx
WV = [(.20, 9.0, 62, .050, .6, 1.5), (.09, 4.1, 18, .040, 2.0, 1.4), (.16, 21., 100, .07, 0., 1.3)]
WM, _ = watermat("w", ("#0a78b8", "#12b4d0", "#6cf0e4"), ("#5a2f8c", "#b0509a", "#ffa06a"), z=(-.36, .40), hz=(40., 135.), haze=("#a8ecf4", "#ffb27a"), fade=(20., 60.), foam=("#ffffff", "#ffe6d0"))
S = FSea("sea", WV, WM, r0=80., R=190., n=190, s_=5.2, inkr=(16., 48.))
HM, HK = wipemat("zb_hero", ptex("zebra0", 8192), ptex("zebra", 8192), 0., 1., .05); SH = Ship("sh", HM, .026); BW = BowWave("bw", S); SM = Smoke("sm", 20, "#6a6488", life=70)
# ---------------- the plank with the painter, the gull and the second sailor
PZ = .84; PO_ = .46; pa, pb = side(6.75, PZ, -1, PO_)[0], side(9.35, PZ, -1, PO_ + .06)[0]; PD = (pb - pa).normalized(); plk = lambda u: pa.lerp(pb, (u - 6.75) / 2.6)
o = box("plank", (pb - pa).length + .1, .34, .055, (0, 0, 0), WOODP, .008); o.location = (pa + pb) / 2 - V((0, 0, .03)); o.rotation_euler = (0, 0, math.atan2(PD.y, PD.x)); I(o, .011, SH.root)
for i, (u, u2) in enumerate(((6.84, 6.90), (9.24, 9.05))):
    p = plk(u); n_ = V((-PD.y, PD.x, 0)) * .15; top = side(u2, 2.25, -1, .06)[0]; k = p + V((0, 0, .72)); t = tubes(f"rope{i}", [(p - n_ - V((0, 0, .05)), k), (p + n_ - V((0, 0, .05)), k), (k, top)], .017, sf("zrope", "#e0b878"), 7); I(t, .006, SH.root, False)
PT = ride(sailor1("pt", 3), SH.root); BR = brush("br", .36, .10); BR.parent = SH.root; PB = bucket_("pb"); PB.parent = SH.root; GL = Gull("gl", .011, True); GL.root.parent = SH.root
S2 = ride(sailor2("s2", 8), SH.root); CA = ride(captain("ca", 5), SH.root); ZIGU = lambda z: 8.25 - float(ZIG(z))
# ---------------- the fisherman in his boat
BT = _em("bt"); bm = bmesh.new(); R = []
for i in range(17):
    a = -1 + i / 8; w = .52 * (1 - max(0, a) ** 2.4 * .97 - .25 * max(0, -a) ** 3); zt = .42 + .22 * abs(a) ** 2.4; R.append([bm.verts.new((a * (1.30 if q else 1.15), y * w * (1 if q else .55), z)) for y, z, q in ((-1, zt, 1), (-1, -.16, 0), (1, -.16, 0), (1, zt, 1), (.90, zt, 1), (.50, -.04, 0), (-.50, -.04, 0), (-.90, zt, 1))])
for p, q in zip(R, R[1:]): [bm.faces.new((p[j], q[j], q[(j + 1) % 8], p[(j + 1) % 8])) for j in range(8)]
bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); I(T.mesh_obj("bth", bm, T.toon("zb_boat", "#e8503c", shadow=(.60, .46, .74), ao=False, grad=.5), "noline", smooth=False), .018, BT); ib("bts", .24, .70, .05, (-.55, 0, .22), WOODP, .008, BT);
FI = ride(fisher("fi", 9), BT); ROD_ = tubes("rod", [((.70, .12, .10), (1.75, .75, 1.75))], .016, WOODP, 7); I(ROD_, .006, BT, False); RL = tubes("rline", [((1.75, .75, 1.75), (1.85, .85, -.3))], .006, INKT, 5); RL.parent = BT
FG = [FlyGull(f"fg{i}", k) for i, k in enumerate((1.1, .9, 1.))]
CLM = soft('zcl', '#ffffff', shade=(.74, .80, .98), lo=-.2, hi=1.0); CL = [cloud_(f"c{i}", p, s, i + 1, CLM) for i, (p, s) in enumerate((((-70, 70, 17), 8.), ((-95, 30, 30), 10.), ((-110, -6, 19), 9.), ((-60, 110, 34), 10.), ((-100, 60, 48), 10.), ((60, 110, 20), 9.), ((95, 80, 32), 9.), ((100, 20, 22), 9.)))]
SUNB = T.ell("sunb", (9, 9, 9), (-150, 62, 13), selflit("zsun", "#fff0a8", 1.2), c="noline"); SUNB.visible_shadow = False; ST = stars(7, "st"); SP = Splash("sp", 20, .10, .012); WP = Wipe()
finish_uv(); tinted((), skip=("char_outline",))
DAY = ("#1668e0", "#48aaf6", "#d8f4ff", "#1fb0c8"); EVE = ("#4a3aa0", "#e0608a", "#ffc070", "#b0509a"); U0 = .085; KICKS += [(1285, 1.4)]
def trav(g):
    """way made by the ship, 0 at frame 0; slow before GOING"""
    if g >= -19: return U0 * g
    return -U0 * 19 + .022 * (g + 19)
E_ = lambda f, *ks: next((k[1] for k in reversed(ks) if f >= k[0]), ks[0][1])      # expression: (from frame, name)
def anim(f):
    end = f > 600; g = f - N if end else f; S.D = trav(g); OFFK.default_value = (S.D, 0, 0, 1); ev = 1 - ss((g + 24) / 24) if end else 0.; STK.default_value = ev; sky2(DAY, EVE, ev); AMB.default_value = mixc("#ffffff", "#ffd2c0", ev)[:3] + (1,); light((.42, .80, -.60), 1.); show(SUNB, ev * (1 if end else 0)); SUNB.hide_render = ev < .01
    M = SH.root; M.location = (0, 0, .05 * math.sin(g * .075) + .4 * float(S.h(0, 0, g))); M.rotation_euler = (.012 * math.sin(g * .06), -.010 * math.sin(g * .075 + .6), 0); sg = ss((g + 20) / 5) if end else 1.
    # ---- painter: up along the last stripe, then the big finishing swing that also paints the gull
    zt = key(g, (0, 1.42), (8, 1.62), (12, 1.56), (22, 1.86), (26, 1.80), (38, 2.16), (46, 2.20)) if g >= 0 else 1.42 + .10 * math.sin(max(-22, g) * .30) * ss(-g / 6); HK.default_value = lerp(1.42, 2.6, ss(g / 44)) if g > 0 else 1.42; HK.default_value = max(1.42, zt + .02) if 0 <= g < 44 else (2.45 if g >= 44 else 1.42); tip = side(ZIGU(zt), zt, -1, .03)[0]
    GP = plk(9.02); pu = 7.72; PP = plk(pu); yw = 40; PT.at(PP.x, PP.y, yw + 4 * math.sin(g * .07)); PT.z = PP.z; sh_ = anchor(PT, (.105, 0, .87)); w1, w2 = ss((g - 45) / 6), ss((g - 57) / 10); ou = V((-PD.y, PD.x, 0)) * -1
    a1 = GP + V((0, 0, .72)) + ou * .17 - PD * .12; a2 = GP + V((0, 0, .10)) + ou * .24 - PD * .30; t2 = tip.lerp(a1, w1) + ou * .10 * math.sin(math.pi * w1); t2 = t2.lerp(a2, ss((g - 50) / 7)); H, d = reach(sh_, t2, .36); up_ = anchor(PT, (.36, -.10, 1.36)); H = H.lerp(up_, w2); d = d.lerp(V((.25, -.10, 1)), w2).normalized()
    ex = E_(g, (-121, "happy"), (-19, "pt_scream"), (-7, "dl_joy"), (0, "dl_joy"), (20, "grin"), (45, "dl_joy"), (62, "cc_shine")); lk = 0
    PT.pose(f, ex, armL=H, armR=(-.215, -.06, .56), head_yaw=.05 * math.sin(g * .1), head_tilt=.06 * math.sin(g * .13) + .10 * w1, head_nod=-.05 * w1, lean=-.05 + .08 * bump(g, 53, 8), look=lk, nb=True, legs=((.12, 0, 0), (-.12, 0, 0))); h_ = hl(PT, "L"); aimy(BR, h_, d, ou); h2 = hl(PT, "R"); PB.location = h2; PB.rotation_euler = (.10 * math.sin(g * .16), .08 * math.sin(g * .13), PT.yaw)
    # ---- the gull stares at the stripes, gets some of its own, stares at us
    q = bump(g, 54, 7); GL.K.default_value = lerp(-9.6, .4, ss((g - 49) / 8)); sf_ = ss((g - 57) / 6); GL.put(GP + V((0, 0, .0)), 38, 1.0, 1 - .16 * q + .05 * math.sin(g * .11)); GL.act(lid=lerp(.22, .02, ss((g - 48) / 4)) if g < 66 else lerp(.02, .50, ss((g - 66) / 6)), look=(lerp(-.35, 0, sf_), lerp(.25, -.35 * (1 - ss((g - 66) / 6)), sf_)), yaw=lerp(-38, 0, sf_), nod=lerp(-6, 14 * (1 - ss((g - 66) / 6)), sf_), tilt=5 * math.sin(g * .09), wing=.05 + .9 * bump(g, 56, 7), stretch=.03 * q)
    # ---- second sailor above at the rail
    su = u2s(7.0); sx, sy = su * LB(1.) - .10, -(float(HW(su, 1.)) - .42); S2.at(sx, sy, 34); S2.z = float(ZT(su)); up = ss((g - 47) / 6); S2.pose(f, E_(g, (-121, "happy"), (-19, "shock"), (0, "bs_huh"), (18, "smile"), (47, "laugh")), armL=(.17, -.26, .66 + .0), armR=tuple(V((-.17, -.26, .66)).lerp(V((-.27, -.06, 1.40 + .05 * math.sin(g * .8))), up)), head_nod=.22 - .2 * up, head_yaw=.10, lean=.10, head_tilt=.05 * math.sin(g * .1))
    # ---- captain at the other end
    cs = -.905; cx, cz = cs * LB(1.), float(ZT(cs)); CA.at(cx, .02, -52 + 12 * ss((g + 90) / 30)); CA.z = cz; sal = ss((g + 112) / 7) * (1 - ss((g + 84) / 8)); CA.pose(f, E_(g, (-121, "smug"), (-100, "happy"), (-72, "smile")), armL=(.20, -.05, .62), armR=tuple(V((-.20, -.05, .62)).lerp(V((-.23, -.17, 1.24)), sal)), head_nod=-.10, head_tilt=.05 * math.sin(g * .09), lean=-.04)
    # ---- fisherman: the boat rests on the water, so the ship runs past it
    bx, by = 23.6 - U0 * g, -4.6; [setattr(o, "hide_render", end or g < 56) for o in (BT, *BT.children_recursive)]
    if not end and g >= 56:
        BT.location = (bx, by, float(S.h(bx, by, g)) + .12 + .10 * bump(g, 136, 12)); nn = S.n(bx, by, g, .7); BT.rotation_euler = (-.6 * nn.y + .05 * math.sin(g * .16) + .16 * bump(g, 137, 10), .6 * nn.x + .04 * math.sin(g * .13), D2(16)); tn = ss((g - 82) / 8); pt_ = ss((g - 90) / 6) * (1 - ss((g - 112) / 6)); ey_ = ss((g - 112) / 6); sk = math.sin((g - 92) * .75) * ss((g - 91) / 3) * (1 - ss((g - 106) / 5))
        FI.at(-.02, 0, lerp(150, 18, tn) - 16); FI.z = .02; FI.pose(f, E_(g, (56, "shock"), (86, "nervous"), (92, "pt_scream"), (110, "pt_huh"), (124, "tn_cross")), armL=tuple(V((.18, -.04, .55)).lerp(V((.25, -.14, 1.22)), max(ey_, 0))), armR=tuple(V((-.18, -.02, .55)).lerp(V((-.42, .22, 1.10 + .03 * math.sin(g * .5))), pt_)), head_yaw=.34 * sk + lerp(.0, .0, tn) - .55 * ss((g - 117) / 6), head_tilt=.06 * math.sin(g * .2), lean=-.05 * tn, legs=((.13, 0, 0), (-.13, 0, 0)), nb=True)
    # ---- gulls, smoke, foam
    for i, b in enumerate(FG):
        if end: t = g + 121; p = V((-16 + 3.0 * i + .10 * t * (1 if g < -20 else 1) , -5.5 - 1.8 * i + .02 * t, 5.8 + 1.1 * i + .3 * math.sin(g * .06 + i))); b.put(p, 0 + 6 * math.sin(g * .05 + i), g + i * 9, .9, 8 * math.sin(g * .05 + i))
        else: p = V((8 + 2.4 * i + .05 * g, 5.5 + 2.2 * i, 6.3 + 1.0 * i + .3 * math.sin(g * .06 + i))); b.put(p, -8 + 6 * math.sin(g * .05 + i), g + i * 9, .9, 8 * math.sin(g * .05 + i))
    bpy.context.view_layer.update(); src = lambda b: SH.funnel(1 if int(b * 7) % 2 else -1); vel = lambda b: (V((-.085, .012, .052)) if b >= -20 else V((.055, .0, .062))); SM.go(g, src, vel, .85); bk = lerp(.12, 1.0, sg); BW.set(g, 1., bk, U=U0); SP.off(); SP.go(g, -20, (10.6, -.5, .2), 1.5, 19, v=.12, vz=.20, g=.020, rk=.01) if end else None
    [show(o, 0) for o in ST]
    # ---- camera
    A0, B0 = V((11.75, -6.05, 2.10)), V((8.02, -1.50, 1.90))
    if end: cams(f, [(1184, 0, 1226, (-13.1, -3.7, 3.35), (-9.2, -.1, 3.28), 40, (-14.6, -5.6, 3.4), (-8.6, -.4, 3.05), 43, 1.5, 9, V((-9.2, 0, 3.4)), .1), (1212, 34, 1258, (-13., -10., 2.6), (-4.5, -1., 2.6), 48, (4., -11.5, 2.4), (1., -1., 2.7), 50, 0, 11, V((0, -1.5, 2.5)), .0), (1238, 30, 1284, (20., -9.4, 3.3), (5.0, -.3, 2.9), 47, (20.6, -8.6, 3.2), (5.0, -.3, 2.9), 46, -1.0, 11, V((6, -1, 2.5)), .0), (1284, 21, 1305, A0, B0, 35.5, A0, B0, 35.5, -2.0, 9, V((7.8, -1.5, 1.9)), .0)])
    else: bz = .5 * float(S.h(bx, by, g)); cams(f, [(0, 0, 60, A0, B0, 35.5, (11.45, -5.75, 2.02), (8.10, -1.50, 1.88), 35.5, -2.0 / 1.0, 9, V((7.8, -1.5, 1.9)), .0), (58, 34, 142, (bx + 3.55, by - 2.75, 1.42 + bz), (bx - 3.0, by + 1.55, 1.75 + bz), 47, (bx + 3.15, by - 2.65, 1.36 + bz), (bx - 3.0, by + 1.85, 1.75 + bz), 46, 1.0, 9, V((bx, by, 1.2)), .0)])
    S.set(g); WP.set(.5 * (f - 131) / 12 if 131 < f < 600 else 0)
if __name__ == "__main__": air_noshadow(); finish(anim, set(S.objs) | set(BW.objs))
