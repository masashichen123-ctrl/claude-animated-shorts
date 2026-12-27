# scene_stop.py: frames 683-870 of "treadmill": the judge bangs his hammer, the wheel stops, all tip over like dominoes and cheer; cobwebs grow, ten years of calendar leaves fly
import os; os.environ["BLIGHT"] = "yard"
from tmkit import *
from tmkit import _em, _hull, _cyl, _solid
WH, HANDS = wheelset(); XM = [-2.03 + .58 * i for i in range(8)]; M = [prisoner(i) for i in range(8)]; JU = judge(); GU = guard_(); GAV = 750
pot("p0", (-4.4, -2.0, 0), 2.1, "#ff7a4a"); pot("p1", (-4.9, 3.2, 0), 2.1, "#8a5cf0")
# judge's tall desk in front of the wheel
JX, JY = 1.15, -4.0; DZ = 1.62; e = _em("dk"); e.location = (JX, JY, 0); A(e, box("dk0", 1.50, .74, DZ - .02, (0, 0, (DZ - .1) / 2), WOODK, .03), .014); A(e, box("dk1", 1.70, .92, .11, (0, 0, DZ - .045), WOODL, .025), .013); A(e, box("dk2", 1.62, .84, .14, (0, 0, .05), WOODD, .02), .012); [A(e, box(f"dk3{x}", .54, .04, .96, (x, -.375, .86), WOODL, .015), .010) for x in (-.35, .35)]
def shield(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ffc22e"); d.ellipse((60, 60, w - 60, h - 60), fill="#fff4dc", outline="#c8862a", width=16); I = "#3a4aa0"; cx = w / 2; d.line((cx, h * .22, cx, h * .76), fill=I, width=20); d.line((w * .26, h * .34, w * .74, h * .34), fill=I, width=18); d.line((w * .38, h * .77, w * .62, h * .77), fill=I, width=20)
    for x in (.26, .74): d.line((w * x, h * .34, w * (x - .09), h * .58), fill=I, width=9); d.line((w * x, h * .34, w * (x + .09), h * .58), fill=I, width=9); d.pieslice((w * (x - .11), h * .49, w * (x + .11), h * .67), 0, 180, fill="#e8483f", outline=I, width=8)
q = pic("shd", tex("tm_scales", (600, 600), shield), .50, .50, (0, -.42, .95), e, 1., .02); ib("jst", 0.9, .8, .82, (JX, JY + .95, .37), WOODD, .03, .013)          # step the judge stands on
SB = A(e, _cyl("sbl", .16, .045, (-.46, -.10, DZ + .030), WOODD), .010); BK = [ib(f"bk{i}", .40, .28, .085, (.58, .02, DZ + .053 + .088 * i), m_(f"bkc{i}", ("#2f7fd8", "#ff5a5a", "#ffd23a")[i]), .015, .009, e) for i in range(3)]
HM = _em("hm"); A(HM, tubes("hm0", [[V((0, 0, -.04)), V((0, -.40, 0))]], .022, WOODL, 0, None, 12), .008); A(HM, _cyl("hm1", .085, .24, (0, -.40, 0), WOODD), .010); [A(HM, torus(f"hm2{z}", .086, .014, (0, -.40, z), (0, 0, 0), GOLDK, c="noline", seg=28, rs=8), .005) for z in (-.075, .075)]
ST = starset(8, "st", "#ffd83a"); DU = dust("du", 8)
# cobwebs between wheel and trestle: fans of threads that grow; one small spider
class Web:
    """web in a corner c with two edge directions a, b; grow(k)"""
    def __init__(s, n, c, a, b, r, rays=6, rings=5):
        s.c, s.a, s.b, s.r = V(c), V(a).normalized(), V(b).normalized(), r; s.L = []
        for i in range(rays): s.L.append(("r", i / (rays - 1)))
        for j in range(1, rings + 1): s.L.append(("a", j / rings * .94))
        s.nr = rays; s.n = 26; s.t = Dyn(n, len(s.L) * s.n * 5, [(q * s.n * 5 + i * 5 + j, q * s.n * 5 + i * 5 + (j + 1) % 5, q * s.n * 5 + (i + 1) * 5 + (j + 1) % 5, q * s.n * 5 + (i + 1) * 5 + j) for q in range(len(s.L)) for i in range(s.n - 1) for j in range(5)], T.flat("webm", "#ffffff", 1.02))
    def P(s, t, d):
        i = t * (s.nr - 1); fr = i % 1; sag = 1 - .16 * math.sin(math.pi * fr); v = (s.a * math.cos(t * math.pi / 2) + s.b * math.sin(t * math.pi / 2)).normalized(); return s.c + v * d * s.r * sag
    def grow(s, k):
        hide(s.t.o, k <= .01)
        if k <= .01: return
        G = []; nrm = s.a.cross(s.b).normalized()
        for kind, v in s.L:
            pts = [s.P(v, u * k) for u in np.linspace(0, 1, s.n)] if kind == "r" else [s.P(u * ss((k - v * .55) / .4), min(v, k)) for u in np.linspace(0, 1, s.n)]
            for i, p in enumerate(pts):
                d = (pts[min(i + 1, s.n - 1)] - pts[max(i - 1, 0)]); d = d.normalized() if d.length > 1e-6 else s.a; u_ = d.cross(nrm).normalized(); G += [tuple(p + (u_ * math.cos(TAU * j / 5) + nrm * math.sin(TAU * j / 5)) * .0085) for j in range(5)]
        s.t.set(G)
QEND = 30 + 50 / 13. + .42; TH = -(QEND % Wheel.NS) * Wheel.DL; A0 = TH % (TAU / 8); XW = -Wheel.L / 2 - .175; ry = lambda a: V((0, math.cos(a), math.sin(a)))
WB = [Web(f"w{i}", (XW, 0, Wheel.ZC), ry(A0 + TAU / 8 * k), ry(A0 + TAU / 8 * (k + 1)), r, 4, 6) for i, (k, r) in enumerate(((2, 1.10), (3, 1.12), (1, 1.06), (4, 1.0)))]
SP = _em("sp"); A(SP, E_("sp0", (.085, .07, .10), (0, 0, 0), m_("spid", "#8a5cf0"), SP, 0), .010); SE = Eyes("spe", .030, 1.05, SP); SE.e.location = (0, -.062, .02)
for i in range(4):
    for x in (-1, 1): tubes(f"spl{i}{x}", [[V((x * .06, 0, .04 - .03 * i)), V((x * (.15 + .01 * i), -.02, .10 - .055 * i)), V((x * (.17 + .012 * i), -.02, -.02 - .06 * i))]], .009, INKT, 0, SP, 6)
# calendar: a block on a stand in front, leaves with the years tear off and fly
def leaf(n):
    def fn(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#fffaf0"); d.rectangle((0, 0, w, h * .24), fill="#f0453c"); [d.ellipse((w * x - 22, h * .09, w * x + 22, h * .09 + 44), fill="#7a1f3a") for x in (.25, .75)]; word(d, S, str(n), "#3a2f6a", .30, dy=.10); d.rectangle((6, 6, w - 6, h - 6), outline="#e0c8a8", width=6)
    return tex(f"tm_y{n}", (640, 720), fn)
YR = list(range(1903, 1914)); CX, CY, CZ = -1.55, -5.1, 1.62; CW, CH = .74, .83; LF = [Sheet(f"lf{y}", leaf(y), CW, CH, 8, 8) for y in YR]; e = _em("cal"); e.location = (CX, CY, 0); A(e, box("cl0", CW + .10, .09, CH + .12, (0, .075, CZ), WOODK, .02), .012); [A(e, tubes(f"cl1{x}", [[V((x * .30, .07, CZ - .3)), V((x * .42, .10 - .0, -.05))]], .035, WOODK, 0, None, 10), .010) for x in (-1, 1)]; A(e, tubes("cl2", [[V((0, .10, CZ - .3)), V((0, .75, -.05))]], .032, WOODK, 0, None, 10), .010)
CAL = [e]; CV = Card("cv", leaf(1902)); finish_uv()
def anim(f):
    reset(ST); reset(DU); j = f - GAV
    # wheel: turns, brakes hard on the bang, rocks back a little
    q = 30 + (min(f, GAV) - 700) / 13. + (.42 * (1 - math.exp(-j / 2.2)) + .10 * damp(j, 6, .55) if j > 0 else 0); q0 = 30 + 50 / 13.; WH.turn(q); gone = f >= 804
    for i, (a, x) in enumerate(zip(M, XM)):
        if gone: a.hide(); continue
        if j <= 1: climb(a, f, x, q, WH, expr=("tm_pant", "ck_strain", "worried", "tm_pant", "rm_dead", "ck_dizzy", "tn_down", "tm_pant")[i], head_tilt=5 * math.sin(math.pi * q + i * .5), head_nod=6 if f < 735 else 0); continue
        # dominoes: from the left each one falls against the next; the wave comes back up
        d = j - 1 - 1.1 * i; dn = ss(d / 9) if d > 0 else 0; back = ss((f - 779 - 1.3 * (7 - i)) / 8); ang = D2(24) * dn * (1 - back); ch_ = ss((f - 783 - 1.3 * (7 - i)) / 8); hop = abs(math.sin((f - 784) * .24 + i * .9)) * ch_
        e = "shock" if d < 9 else "ck_dizzy" if back < .5 and i % 2 else "confused" if back < .5 else ("laugh", "dl_joy", "happy", "laugh", "dl_joy", "grin", "laugh", "happy")[i]
        k = {}
        if ch_ > 0 or ang > 0:
            r0 = V((x + .185, RAILY + .012, RAILZ + .04)); l0 = V((x - .185, RAILY + .012, RAILZ + .04)); up = V((0, .0, 0)); wv = .05 * math.sin(f * .5 + i)
            k = dict(armL=r0.lerp(V((x + .17, YM - .06, RAILZ + .62 + wv)), ch_), armR=l0.lerp(V((x - .17, YM - .06, RAILZ + .62 - wv)), ch_))
        climb(a, f, x, q, WH, expr=e, lean=.05 * (1 - ch_), bob=.05 * hop * 0, **k)
        if ang > 1e-4:          # tip the whole man sideways round his feet
            c = V((x, 1.0, WH.foot(q % 1)[1])); R_ = Matrix.Translation(c) @ Matrix.Rotation(ang, 4, "Y") @ Matrix.Translation(-c); bpy.context.view_layer.update(); a.ch.root.matrix_world = R_ @ a.ch.root.matrix_world
    # judge: listens, gets up, lifts the hammer, bang
    lift = ss((f - 724) / 14); sw = clamp((f - 744) / 6) ** 2; rec = ss((f - 762) / 12); z = .78; sc_ = JU.ch.scale; JU.at(JX, JY + .66, 0, z); SBP = V((JX - .46, JY - .10, DZ + .055))
    HP0 = V((JX - .46, JY + .31, DZ + .24)); HP1 = V((JX - .43, JY + .45, z + 1.40)); HP2 = V((JX - .46, JY + .30, DZ + .19)); h = HP0.lerp(HP1, lift).lerp(HP2, sw).lerp(HP0, rec * (f > 756)); an = lerp(lerp(.15, -1.15, lift), .0, sw) if f < 756 else lerp(0, .15, rec); an2 = damp(j, 4, 1.1) * -.10 if j > 0 else 0
    e = "skeptical" if f < 716 else "angry" if f < 742 else "pt_scream" if f < 763 else "tn_cross" if f < 780 else "worried" if f < 790 else "tn_glad"
    HM.location = h; HM.rotation_euler = (an + an2, 0, 0); no = math.sin((f - 767) * .42) * between(f, 767, 797, 5)
    JU.pose(f, e, armR=h, armL=V((JX + .24, JY + .32, DZ + .035)) if f < 768 or f > 806 else V((JX + .24, JY + .32, DZ + .035)).lerp(V((JX + .34, JY + .38, z + 1.02 + .02 * math.sin(f * .6))), between(f, 768, 800, 5)), lean=.04 + .10 * sw * (1 - rec), head_yaw=lerp(24, 0, ss((f - 712) / 8)) * (f < 740) + 16 * no, head_nod=6 * sw * (1 - rec), head_tilt=6 * between(f, 780, 800, 6))
    if j > 0: burst(ST, f, GAV, (JX - .46, JY - .28, DZ + .20), .14, .50, .075, 13, .1)
    if 0 < j < 20: puff(DU, f, GAV + 1, (0.2, -1.55, .06), 1.1, .17, 16)
    GU.at(-3.3, -2.6, -30 if f < 760 else lerp(-30, -120, ss((f - 760) / 10))); GU.pose(f, "bored" if f < GAV else "shock" if f < 768 else "smile", armL=(.14, -.19, .66), armR=(-.14, -.19, .64), bob=.02 * abs(math.sin(j * .4)) * math.exp(-j / 8) if j > 0 else 0)
    GU.hide() if f >= 804 else None
    HANDS[1].rotation_euler = (0, .3 + f * .01, 0); HANDS[0].rotation_euler = (0, 5.2, 0)
    for i, w in enumerate(WB): w.grow(ss((f - 803 - 4 * i) / 18) if f >= 804 else 0)
    sa = lerp(A0 + TAU * .16, A0 + TAU * .40, ss((f - 806) / 30)); sr = .70 + .10 * math.sin(f * .3); SP.location = V((XW - .11, 0, Wheel.ZC)) + ry(sa) * sr; SP.rotation_euler = (0, .16 * math.sin(f * .5), D2(-62)); SE.pose(1 if f % 50 > 3 else .1, (.3 * math.sin(f * .2), -.1), None); on(SP, f >= 804); [on(o, f >= 804) for o in CAL]
    # calendar leaves: each one lifts from the bottom, tears off and flies past the lens to the right
    T0, GAP = 832, 3.05
    for i, s in enumerate(LF):
        t = f - T0 - GAP * i; last = i == len(LF) - 1; top = CZ + CH / 2; y0 = CY + .012 - .013 * (len(LF) - 1 - i)
        if t <= 0 or last: s.shape(lambda u, v: (CX + (u - .5) * CW, y0, top - v * CH), f >= 804); continue
        if t > 26: s.shape(lambda u, v: (0, 0, -9), False); continue
        c = ss(t / 5); g = max(0, t - 3); sd = 1 if i % 2 else -1; P0 = V((CX, y0, CZ)); P_ = P0 + V((.018 * g ** 1.75 * (1 if sd > 0 else -.55), -.035 * g ** 1.25, .055 * g + .0045 * g * g)); rx, rz = -.10 * g, .055 * g * sd; R_ = Matrix.Rotation(rz, 3, "Z") @ Matrix.Rotation(rx, 3, "X"); bend = .30 * c
        s.shape(lambda u, v: tuple(P_ + R_ @ V(((u - .5) * CW, -bend * (v ** 2 if g < 1 else .5 * (v - .5) ** 2 + .5 * v * v * max(0, 1 - g / 8)) - .06 * math.sin(v * 5 + t * .6) * min(1, g / 5), (.5 - v) * CH))), True)
    K = [(683, (-1.5, -10.2, 5.6), (-3.2, -.4, 7.5), 34), (692, (-1.05, -9.95, 3.35), (.68, -.8, 2.30), 47), (700, (-.8, -9.7, 3.2), (.75, -1.2, 2.25), 47), (718, (-.1, -8.6, 2.8), (.95, -2.8, 2.05), 46), (738, (.55, -7.5, 2.55), (1.08, -3.4, 2.0), 45), (749, (.60, -7.35, 2.60), (1.05, -3.3, 2.05), 45), (756, (-.1, -5.6, 4.1), (-.1, .8, 3.28), 48), (766, (.15, -4.6, 4.15), (.2, 1.0, 3.36), 48), (775, (.35, -6.9, 3.0), (.9, -3.2, 2.15), 46), (786, (.62, -6.7, 2.62), (1.05, -3.2, 2.02), 45), (795, (.3, -6.4, 3.4), (.55, -1.0, 2.8), 47), (804, (.1, -4.9, 4.1), (.1, 1.0, 3.45), 48)]
    K2 = [(803, (-6.0, -3.0, 2.9), (-2.7, -.05, 2.05), 46), (818, (-5.5, -3.7, 2.7), (-2.6, -.1, 2.0), 46), (827, (-3.9, -6.2, 2.25), (-2.1, -2.5, 1.9), 47), (836, (-1.95, -7.45, 1.92), (-1.55, -5.0, 1.80), 47), (856, (-1.55, -7.35, 1.80), (-1.50, -5.0, 1.75), 46), (865, (-1.55, -6.5, 1.66), (-1.55, -5.1, 1.62), 45), (871, (-1.55, -5.90, 1.60), (-1.55, -5.1, 1.60), 45)]
    camk(f, K if f < 804 else K2, 9); cam.location.z += .020 * damp(j, 5, 1.2) if j > 0 else 0; 
    if 798 <= f <= 810:          # a leaf of the calendar sweeps past the lens: behind it the men have gone home
        bpy.context.view_layer.update(); Q = cam_quad(.30, math.degrees(cam.data.angle)); t = (f - 804) / 6; dx, dy = 1.9 * (abs(t) ** 1.35) * (1 if t > 0 else -1), -1.2 * (abs(t) ** 1.35) * (1 if t > 0 else -1); ro = .5 * t
        def fn(u, v): x, y = (u - .5) * 2.7, (v - .5) * 1.75; return Q(.5 + x + dx - ro * y * .8, .5 + y + dy + ro * x * .3)
        CV.put(fn)
    else: CV.put(None)
run2(anim)
