# frames 0-100 and 1169-1360 of basketball3d: the dunk, the balcony, the hall that turns old; at the end the hall turns modern round the hoop, the missed shot, the whistling balcony, the jump back into frame 0
import os; os.environ["BLIGHT"] = "gym"
from bkit import *
from bkit import _em
H = Hall(modern=True); HP = Hoop(); BK = Basket(); BK.r.location = HC; HO = Basket("hb", bottom=False); HO.r.location = HC; BR = bracket("bk"); BR.location = HC; EY = Eyes(x=.775)
P0 = pro(); NB = newball(); OB = oldball(); JN = naismith(); JA = janitor(); S0 = student(0); S5 = student(6); S7 = student(2); TP = Tape(side=1); TP.r.location = (.50, -.27, 0); SH1 = shade_("sh1"); SH2 = shade_("sh2")
NT = [note(f"nt{i}", c) for i, c in enumerate(("#2a1838", "#2a1838", "#2a1838", "#2a1838"))]
bench("bn1", (-3.75, -2.7, 0), 2.0, 90); bench("bn2", (3.75, -6.6, 0), 2.0, 90)
finish_uv()
G0 = Quaternion((1, 0, 0), .5)
def handsball(p, a, up=0., w=.15):
    """two hands on the sides of a ball, seen from actor a"""
    r = Matrix.Rotation(a.yaw, 3, "Z"); return dict(armL=V(p) + r @ V((w, .02, up)), armR=V(p) + r @ V((-w, .02, up)), poles=dict(L=(.7, .1, -.1), R=(-.7, .1, -.1)))
def ball_shadow(o, sh, p): sh.location = (p.x, p.y, .006); k = clamp(1.15 - .2 * p.z, .35, 1.1); sh.scale = (.15 * k, .15 * k, 1); vis(sh, p.z < 4)
# ---------------------------------------------------------------- the leap (g = frame, below 0 at the end of the film)
def leap(f, g):
    A0 = P0; rt = spl(g, (-24, (-.35, -2.1, 0)), (-16, (-.30, -1.95, 0)), (-11, (-.18, -1.5, .0)), (-5, (-.06, -.85, .26)), (3, (0, -.56, .56)), (22, (0, -.86, .68)), (42, (0, -1.00, .90)), (53, (0, -1.04, 1.0)), (60, (0, -1.02, .92)))
    off = spl(g, (-24, (0, -.27, .86)), (-14, (0, -.27, .82)), (-6, (0, -.10, 1.62)), (-1, (0, .30, 1.70)), (12, (0, .40, 1.74)), (30, (0, .36, 1.80)), (42, (0, .06, 2.00)), (50, (0, -.44, 1.92)), (56, (0, -.60, 1.56)))
    A0.arm = spl(g, (-24, .33), (-10, .40), (-2, .54), (60, .56)); A0.at(rt.x, rt.y, 180, rt.z); ph = g * .16
    bp = A0.W(off); A = ss((g + 13) / 7); lg = (spl(g, (-24, (.085, 0, 0)), (-14, (.09, -.06, 0)), (-8, (.09, .12, -.0)), (0, (.10, .22, .10)), (60, (.10, .10, .02))) + V((0, .05 * math.sin(ph), .04 * math.sin(ph + 1))) * A, spl(g, (-24, (-.085, 0, 0)), (-16, (-.085, .10, .06)), (-9, (-.09, -.22, .24)), (4, (-.10, -.16, .20)), (30, (-.10, -.20, .16)), (60, (-.10, .04, .04))) + V((0, .06 * math.sin(ph + 2), .05 * math.sin(ph + 3))) * A)
    nod = spl(g, (-24, -.15), (-8, -.55), (0, -1.0), (22, -.95), (44, -.50), (60, -.45)); A0.pose(f, ex(g, (-99, "grin"), (-6, "gr_awe"), (22, "grin"), (40, "ck_strain"), (56, "laugh")), nb=g < 20, legs=[tuple(q) for q in lg], lean=spl(g, (-24, 0), (-8, .10), (0, .06), (40, .0), (54, .22), (60, .1)), head_nod=nod, squash=spl(g, (-24, 1), (-15, .88), (-9, 1.05), (4, 1.)), breathe=False, **handsball(bp, A0)); return bp
def hang(f):
    """after the dunk: he hangs from the rim on one hand and turns round"""
    A0 = P0; A0.arm = .56; u = ss((f - 60) / 15); yaw = lerp(180, 372, u) - 12 * ss((f - 75) / 8); k = math.exp(-(f - 60) / 22); sw = .07 * math.sin((f - 60) * .30) * k; grip = V((HC.x + .25 + .0, HC.y - .235, HC.z + .035)); g0 = V((.02, -1.02, .92)); g1 = V((.76 + sw, -1.00, .60 + .015 * math.sin(f * .3) * k)); mid = V((.52, -1.35, .72)); rt = g0.lerp(mid, u).lerp(mid.lerp(g1, u), u); A0.at(rt.x, rt.y, yaw, rt.z)
    w = .5 + .5 * k; lg = [(.09, .06 * math.sin(f * .33) * w, .0), (-.09, -.07 * math.sin(f * .33 + .6) * w, .01)]; sway = ss((f - 78) / 5) * (1 - ss((f - 90) / 5)); al = V((.30, -.02, .60)).lerp(V((.34, -.16, .80)), .5 + .5 * math.sin(f * .33)); lk = spl(f, (72, 0), (79, 1), (90, 1), (96, 0))
    s_ = grip if f > 59 else grip; al2 = V((.36, -.24, .98)); al = al.lerp(al2, ss((f - 84) / 5) * (1 - ss((f - 95) / 4)))
    al = V(A0.loc(V((-.17, -.60, 2.50)))).lerp(al, ss((f - 60) / 6))
    A0.pose(f, ex(f, (0, "laugh"), (70, "dl_joy"), (74, "shock"), (84, "pt_huh"), (93, "confused")), look=-1 if 76 <= f < 92 else 0, nb=True, armR=s_, armL=tuple(al), poles=dict(R=(-.6, .1, -.1)), legs=lg, head_yaw=-.55 * lk, head_nod=-.45 * lk + .12 * ss((f - 94) / 4), head_tilt=.22 * u, breathe=False)
def ball0(f):
    """the new ball falls through the net and rolls off to the left"""
    p = fly(f, [(56, (0, -.44, 2.56), 0), (57, (0, -.44, 2.38), 0), (67, (-.04, -.62, .165), .25), (79, (-.75, -1.6, .165), .62), (89, (-1.35, -2.3, .165), .30), (96, (-1.75, -2.75, .165), .12), (101, (-2.0, -3.0, .165), .03)]); return p
# ---------------------------------------------------------------- the end
PX, PY = -.35, -2.1
def shooter(f):
    A0 = P0; A0.arm = .33 + .06 * bump(f, 1298, 9); yaw = spl(f, (1255, 60), (1282, 120), (1291, 169), (1307, 169), (1316, 52), (1329, 48), (1336, 84), (1340, 150), (1346, 180)); hop_ = hop(f, 1294, .16, 11); A0.at(PX, PY, yaw, hop_); r = lambda x, y, z: A0.W((x, y, z)); k = dict(legs=None)
    if hop_ > 0: k["legs"] = [(.085, .04, .0), (-.085, .06, .0)]
    fl = A0.W((-.30, -.24, 0)); hp = A0.W((-.29, -.25, .72))
    if f < 1291:         # bounces it with his right hand, then lifts it
        P_ = A0.W((-.30, -.24, 0)); n = 12; t = ((f - 1252) % n) / n; z = lerp(.155, .66, 1 - 4 * (t - .5) ** 2) if 1 else 0; up = ss((f - 1281) / 9)
        f_ = f; z = .155 + .52 * abs(math.cos(math.pi * (f_ - 1252) / n)) ** .8; bp = V((P_.x, P_.y, z)); hold = A0.W((0, -.26, .95)); over = A0.W((0, -.20, 1.56))
        if f >= 1276: bp = V((P_.x, P_.y, .675)).lerp(hold, ss((f - 1276) / 6)).lerp(over, ss((f - 1283) / 8))
        w = ss((f - 1277) / 5); hr = V((P_.x, P_.y, max(.80, min(.86, bp.z + .16)))) if f < 1276 else bp + V((0, 0, .165)); hs = handsball(bp, A0); s = hs["armR"]; q = hr.lerp(s, w); al = V(A0.W((.24, -.08, .62))).lerp(hs["armL"], w)
        A0.pose(f, ex(f, (0, "smug"), (1276, "happy"), (1284, "ck_strain")), nb=False, armL=al, armR=q, poles=dict(L=(.6, .1, -.2), R=(-.6, .1, -.2)), head_yaw=spl(f, (1262, .0), (1276, -.35), (1288, 0)), head_nod=spl(f, (1262, .1), (1282, 0), (1290, -.45)), lean=.05, squash=1 - .08 * bump(f, 1291, 5), **k)
        return bp
    over = A0.W((0, -.20, 1.56)); rel = V((PX + .05, PY + .30, 1.92))
    if f < 1298:
        u = ss((f - 1291) / 7); bp = over.lerp(rel, u); hs = handsball(bp, A0, -.03); A0.pose(f, "ck_strain", nb=True, armL=hs["armL"], armR=hs["armR"], poles=hs["poles"], head_nod=-.45, lean=.04, **k); return bp
    bp = fly(f, [(1298, rel, .85), (1311, (-1.35, 1.48, 4.20), 1.5), (1325, (-1.45, -1.05, .155), .75), (1334, (-.85, -1.30, .155), .42), (1340, (-.22, -1.86, .80), 0)])
    if f < 1307: u = ss((f - 1298) / 6); a1 = A0.W((.16, -.26, 1.50)); a2 = A0.W((-.16, -.26, 1.50)); d = V((0, 0, -.06 * u)); A0.pose(f, ex(f, (0, "pt_ooh"), (1303, "dl_joy")), nb=True, armL=(rel + V((-.15, 0, 0))).lerp(a1 + d, u), armR=(rel + V((.15, 0, 0))).lerp(a2 + d, u), poles=dict(L=(.6, .1, -.2), R=(-.6, .1, -.2)), head_nod=-.45, **k); return bp
    # looks at his arm
    u, v = ss((f - 1307) / 8), ss((f - 1330) / 7); a1 = V((.16, -.26, 1.44)).lerp(V((.25, -.06, .60)), u); fist = V((-.30, -.30, 1.02)) + V((.02 * math.sin(f * 1.1), 0, .03 * math.sin(f * .9))) * bump(f, 1322, 9); a2 = V((-.16, -.26, 1.44)).lerp(fist, u); poke = V((-.17, -.34, .98 + .02 * math.sin(f * 1.3))); a1 = a1.lerp(poke, ss((f - 1317) / 5) * (1 - v)); rest = V((-.24, -.10, .62)); a2 = a2.lerp(rest, v); a1 = a1.lerp(V((.24, -.10, .66)), v)
    c = ss((f - 1334) / 6); hs = handsball(bp, A0); aL, aR = V(A0.W(a1)).lerp(hs["armL"], c), V(A0.W(a2)).lerp(hs["armR"], c)
    A0.pose(f, ex(f, (0, "shock"), (1313, "nervous"), (1317, "skeptical"), (1324, "angry"), (1329, "tn_down"), (1333, "skeptical"), (1341, "grin")), nb=f < 1315, look=-1 if 1315 <= f < 1329 else 0, armL=aL, armR=aR, poles=dict(L=(.6, .1, -.3), R=(-.6, .1, -.3)), head_yaw=spl(f, (1307, 0), (1315, -.50), (1327, -.50), (1333, .55), (1339, .5), (1343, 0)), head_nod=spl(f, (1307, -.45), (1315, .10), (1328, .12), (1333, -.40), (1338, -.1), (1342, .05)), head_tilt=spl(f, (1307, 0), (1316, -.16), (1328, -.16), (1334, 0)), **k); return bp
def old_people(f):
    on = f < 1228 and f > 200
    for a in (JN, JA, S0, S5, S7): a.hide(not on)
    vis(OB, on)
    if not on: vis(SH2, False); return
    q = ss((f - 1176) / 6); JN.arm = .27; JN.at(-.86, -1.35, 25); s = .03 * math.sin(f * .5); JN.pose(f, ex(f, (0, "happy"), (1180, "smile")), armR=(-.26, -.10, .60), armL=tuple(V((.24, -.1, .6)).lerp(V((.34, -.04, 1.36 + s)), q)), head_nod=-.25 * q, head_yaw=.5 * q, head_tilt=.05)
    JA.at(.98, -1.28, -20); JA.pose(f, ex(f, (0, "smile"), (1192, "dl_wink"), (1206, "smile")), armR=(-.15, -.18, .72), armL=(.15, -.18, .72), head_nod=-.2, head_yaw=-.35); mo_len(JA, 3.4)
    rl = V((.10, -1.25, 1.62)); p = fly(f, [(1174, rl, .85), (1189, (0, -.44, 2.55), 0), (1190, (0, -.44, 2.40), 0), (1200, (0, -.52, .155), .9), (1216, (.05, -1.02, .95), 0)]); S0.arm = .30; S0.at(.05, -1.32, 178, hop(f, 1170, .08, 9)); 
    if f < 1174: p = V((.05, -1.12, .95)).lerp(rl, ss((f - 1166) / 8))
    c = 1 - ss((f - 1174) / 6) + ss((f - 1206) / 8); hs = handsball(p, S0); u1, u2 = S0.W((.24, -.12, .95)), S0.W((-.24, -.12, .95)); S0.pose(f, "happy", armL=V(u1).lerp(hs["armL"], c), armR=V(u2).lerp(hs["armR"], c), poles=hs["poles"], head_nod=-.40)
    OB.location = p; spin(OB, (1, .2, 0), f * .25); ball_shadow(OB, SH2, p)
    for a, x, y, w, i in ((S5, -1.75, -.75, 45, 0), (S7, 1.85, -.8, -45, 1)): h = abs(math.sin((f - 1180) * .30 + i)) * .07 * ss((f - 1188) / 4) * (1 - ss((f - 1210) / 6)); a.at(x, y, w, h); up = ss((f - 1187) / 4); a.pose(f, "happy" if i else "dl_joy", armL=tuple(V((.2, -.05, .55)).lerp(V((.32, -.05, 1.28)), up)), armR=tuple(V((-.2, -.05, .55)).lerp(V((-.32, -.05, 1.28)), up)), **look(a, HC, .8))
CAM_A = [(-24, (1.85, -4.55, 1.75), (-.10, -1.35, 1.85), 60), (-13, (1.55, -3.5, 2.75), (-.12, -1.15, 1.70), 60), (-10, (1.75, -2.35, 3.10), (-.10, -1.0, 1.70), 60), (-7, (1.45, -1.15, 3.55), (-.05, -.80, 1.70), 60), (-4, (.93, -.41, 3.78), (-.02, -.66, 1.72), 59), (-2, (.49, -.17, 3.84), (-.01, -.58, 1.76), 58), (0, (0, -.20, 3.86), (0, -.52, 1.8), 57), (10, (.42, -.22, 3.92), (0, -.66, 1.95), 60), (22, (1.95, -1.25, 3.70), (0, -.72, 2.05), 58), (38, (2.75, -3.1, 2.55), (.05, -.70, 1.95), 56), (56, (1.75, -4.9, 1.85), (.05, -.60, 2.05), 54), (74, (.55, -5.7, 1.75), (.12, -.5, 2.12), 54), (100, (-.15, -5.9, 1.70), (.10, -.3, 2.20), 50)]
CAM_B = [(1169, (-1.1, -5.9, 1.45), (0, -.9, 1.62), 48), (1190, (-.45, -5.4, 1.65), (0, -.6, 2.05), 46), (1212, (-.05, -5.3, 2.02), (0, -.44, 3.20), 43), (1236, (.12, -4.75, 2.12), (0, -.44, 3.16), 43), (1258, (.25, -4.7, 2.2), (0, -.44, 2.95), 43), (1274, (2.5, -4.35, 1.9), (-.10, -1.55, 1.85), 58), (1290, (3.40, -3.2, 1.65), (-.05, -1.45, 1.85), 66), (1303, (3.40, -3.15, 1.7), (.0, -1.25, 2.30), 68), (1316, (2.7, -4.35, 1.7), (-.2, -1.75, 1.75), 60), (1330, (1.95, -4.85, 1.7), (-.12, -1.35, 1.88), 60)] + [(1361 + k[0], *k[1:]) for k in CAM_A[:8]]
CAM_A[0:0] = [(-31, (1.95, -4.85, 1.7), (-.12, -1.35, 1.88), 60)]
KICKS.extend([(57, 1.0), (72, .5), (1311, .7)])
def anim(f):
    end = f > 600; g = f - 1361 if end else f; R = 13.8 * max(0, (f - 67) / 24) ** 1.35 - .8 if not end else 13.8 * max(0, (f - 1236) / 22) ** 1.35 - .8
    H.set(R, "new" if end else "old"); m = ss((f - 1240) / 16) if end else 1 - ss((f - 70) / 16); gain(lerp(1.03, 1.0, m), lerp(.985, 1.01, m), lerp(.90, 1.04, m))
    # hoop <-> basket
    if not end: k = ss((f - 67) / 9); BK.grow(k); HO.grow(0); HP.now(1 - k); w = math.exp(-(f - 58) / 9) if f > 57 else 0
    else: k = 1 - ss((f - 1236) / 10); BK.grow(0); HO.grow(k); HP.now(1 - k); w = 0
    vis(BR, k > .03); BR.scale = (1, max(k, .03), 1); HP.swish(f * .9, w)
    # the measuring tape
    if not end: L = spl(f, (20, .10), (31, 2.45), (47, 2.45), (57, .10)); fl = eo((f - 30) / 5, 3) * (1 - ss((f - 45) / 5)) if f > 30 else 0
    else: L = spl(f, (1200, .10), (1212, 2.45), (1262, 2.45), (1272, .10)); fl = eo((f - 1212) / 6, 3) * (1 - ss((f - 1259) / 5)) if f > 1212 else 0
    TP.set(L, fl, 1.72)
    old_people(f); P0.hide(end and f < 1232)
    if not end:
        if f < 57: bp = leap(f, g)
        else: hang(f) if f >= 60 else leap(f, 57 + .0); bp = ball0(f)
        op = eo((f - 71) / 6, 3) if f > 71 else 0; EY.set(op, spl(f, (74, 0), (80, .7), (90, .7), (96, -.2)), spl(f, (74, .3), (80, -.5), (96, -.3)), spl(f, (72, 0), (78, 1.2), (100, .8)), 1 - .9 * bump(f, 87, 2)); [vis(n, False) for n in NT]
    else:
        bp = (shooter(f) if f >= 1232 else HC) if f < 1342 else leap(f, g)
        op = eo((f - 1181) / 7, 3) * (1 - ss((f - 1354) / 4)) if f > 1181 else 0; EY.set(op, spl(f, (1181, 0), (1196, -.5), (1212, 0), (1219, .85), (1229, .85), (1235, 0), (1240, 0), (1246, .9), (1254, -.9), (1262, -.2), (1298, -.2), (1306, .7), (1318, .3), (1328, -.3), (1333, .9), (1343, .9), (1348, -.8)), spl(f, (1181, 0), (1200, -.3), (1212, .2), (1219, -.7), (1229, -.2), (1235, .2), (1306, .9), (1318, -.6), (1328, -.6), (1333, .9), (1349, .8)), spl(f, (1181, .5), (1212, .5), (1240, 1.4), (1258, .5), (1306, 1.3), (1320, .3), (1333, 1.2)), 1 - .9 * max(bump(f, 1207, 2), bump(f, 1330, 2), bump(f, 1281, 2), bump(f, 1232, 2)))
        for i, n in enumerate(NT):
            t = (f - 1330 - i * 5) / 20; vis(n, 0 < t < 1 and f < 1352)
            if 0 < t < 1: q = eo(min(1, t * 4), 2) * (1 - ss((t - .8) / .2)); n.scale = (max(.02, 1.0 * q),) * 3; sd = -1 if i % 2 else 1; n.location = (sd * (.30 + 1.0 * t) + .06 * math.sin(f * .4 + i), -.30, 3.36 + .75 * t); n.rotation_euler = (0, .25 * math.sin(f * .35 + i), 0)
    vis(NB, not end or f >= 1232); NB.location = bp; spin(NB, (1, .25, .1), (f * .11 if not end else (f - 1361) * .11) if not (56 < f < 101 or 1298 < f < 1340) else f * .32); ball_shadow(NB, SH1, bp)
    if end and f < 1232: vis(SH1, False)
    glide(f, CAM_B if end else CAM_A, 0, 9, None)
if __name__ == "__main__": run2(anim)
