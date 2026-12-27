# Ohio, 1830s: the main street of a small town. 71-323 "So, in the 1830s, a doctor in Ohio told everyone that tomatoes could fix your stomach. Tummy ache? Tomatoes. Not hungry? Tomatoes."
# 71 begins inside the red of a tomato (scene_diner ends in ketchup red), 323 ends in the red of the tomatoes that roll into the lens (scene_shop begins on a red pill).
import os; os.environ["BLIGHT"] = "ohio"
from town import *; from mkit import _em, _hull, _cyl
town("ohio")
DOC, FIX, PIC, ACHE, T1, NOTH, T2, AVA, END = 106, 190, 202, 227, 243, 268, 290, 293, 323
DX, DY, DZ = -.12, 1.20, .40
# ---------------- crate, easel, basket
cr = _em("crt"); cr.location = (DX, DY, 0); ib("cr0", .66, .56, .40, (0, 0, .195), WOODL, .012, .010, cr); [ib(f"cr{i}", .70, .05, .085, (0, -.275, .07 + .125 * i), WOODK, .008, .007, cr) for i in range(3)]; [ib(f"crv{s}", .07, .07, .40, (s * .31, -.29, .195), WOODK, .008, .007, cr) for s in (-1, 1)]
def stom(happy):
    def dr(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#fff6de"); I = "#2a1630"; d.rounded_rectangle((26, 26, w - 26, h - 26), 30, outline="#ffb52e", width=14)
        P_ = [(.42, .16), (.52, .16), (.53, .30), (.66, .27), (.80, .36), (.82, .52), (.74, .70), (.56, .80), (.36, .78), (.26, .70), (.24, .84), (.15, .84), (.16, .62), (.28, .58), (.40, .62), (.48, .54), (.44, .40)]; Q = []
        for i in range(len(P_)):
            p0, p1, p2, p3 = (P_[(i + k) % len(P_)] for k in (-1, 0, 1, 2)); Q += [tuple(.5 * (2 * p1[a] + (p2[a] - p0[a]) * t + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * t * t + (3 * p1[a] - p0[a] - 3 * p2[a] + p3[a]) * t ** 3) * S[a] for a in (0, 1)) for t in (0, .2, .4, .6, .8)]
        d.polygon(Q, fill="#ff8fa0" if happy else "#b8c070"); d.line(Q + Q[:2], fill=I, width=17, joint="curve")
        for x in (.56, .69): d.ellipse((x * w - 27, h * .44 - 34, x * w + 27, h * .44 + 34), fill="#ffffff", outline=I, width=8); d.ellipse((x * w - 11, h * .45 - 13, x * w + 11, h * .45 + 13), fill=I)
        d.arc((w * .54, h * (.50 if happy else .60), w * .71, h * (.64 if happy else .74)), 15 if happy else 195, 165 if happy else 345, fill=I, width=13)
    return tex("kt_stom%d" % happy, (640, 780), dr)
EX, EY = .58, 1.62; ea = _em("eas"); ea.location = (EX, EY, 0); ib("ea0", .74, .05, .90, (0, 0, 1.28), WOODK, .02, .011, ea); PC = [picture(f"eap{i}", stom(i), .64, .78, (0, -.036, 1.29), ea) for i in (0, 1)]; ib("ea1", .84, .12, .05, (0, -.03, .80), WOODL, .01, .008, ea); [ir(f"eal{s}", (s * .30, .06, .86), (s * .40, .02, -.03), .026, WOODK, .008, ea) for s in (-1, 1)]; ir("eal0", (0, .06, 1.5), (0, .62, -.03), .026, WOODK, .008, ea)
bs = _em("bsk"); bs.location = (DX - .62, DY + .25, 0); lth("bk0", [(0, .02), (.20, .02), (.27, .30), (.29, .30), (.29, .34), (.24, .34), (.20, .22), (0, .22)], mk("bask", "#e0a04a", shade=(.64, .48, .60)), (0, 0, 0), .010, bs, 30, False); [setattr(tomato(f"bt{i}", .092), "parent", bs) for i in range(6)]
for i in range(6): a = i * TAU / 5; bpy.data.objects[f"bt{i}"].location = (.13 * math.cos(a), .13 * math.sin(a), .33) if i < 5 else (0, 0, .43); bpy.data.objects[f"bt{i}"].rotation_quaternion = Euler((.5 * math.sin(i * 2), .5 * math.cos(i), i)).to_quaternion()
finish_uv()
# ---------------- cast
D = doctor(); B = belly(); W_ = nothungry(); FO = [(folk(0, "f0"), -1.02, 2.15, 24), (folk(5, "f1"), 1.12, 1.25, -40), (folk(3, "f2"), 1.38, 2.35, -30), (folk(4, "f3"), -1.42, 1.35, 44), (folk(2, "f4"), -.52, 2.95, 10), (folk(7, "f5"), .72, 3.3, -14)]
BX, BY, NX, NY = -.74, .10, .74, .18
TH = tomato("th", .125); J = [tomato(f"tj{i}", .085) for i in range(3)]; TB, TN = tomato("tb", .125), tomato("tn", .125); R0 = random.Random(12); AV = []
for i in range(30): lane = (-1, 1)[i % 2] * R0.uniform(.36, .50); AV.append((tomato(f"av{i}", .1), lane, R0.uniform(.09, .16), AVA - 1 + i * .72 + R0.uniform(-1, 1), R0.uniform(-1.1, 1.1), R0.uniform(0, 6)))
GB = Go([(-1.62, -.42), (BX, BY)], 203, 224, .24, .3); GN = Go([(1.62, -.30), (NX, NY)], 242, 260, .24, .3)
BIG = [tomato(f"bg{i}", .2) for i in range(4)]; PF = puffs("pf", 6, "#f2cc98")
CAMP = [(70, (.05, .66, 1.735), (.05, .92, 1.735), 46), (77, (.05, .50, 1.72), (.05, .95, 1.72), 46), (92, (.02, -1.45, 1.52), (-.02, 1.0, 1.56), 46), (110, (-.10, -2.75, 1.42), (.04, 1.1, 1.38), 47), (140, (-.62, -3.05, 1.40), (.10, 1.2, 1.32), 47), (175, (-.20, -2.70, 1.40), (.10, 1.2, 1.38), 46), (204, (.22, -1.95, 1.44), (.20, 1.2, 1.42), 46), (220, (-.50, -2.10, 1.28), (-.62, .5, 1.14), 45), (236, (-.66, -2.12, 1.20), (-.66, .3, 1.10), 45), (253, (-.52, -2.16, 1.22), (-.54, .4, 1.12), 45), (272, (.56, -2.12, 1.24), (.62, .4, 1.12), 45), (290, (.52, -2.25, 1.24), (.56, .5, 1.12), 46), (307, (.08, -3.45, 1.36), (.02, 1.2, 1.14), 48), (324, (.02, -3.60, 1.32), (0, 1.2, 1.12), 48)]
KICKS += [(T1 + 1, .3), (T2 + 1, .3), (PIC, .3)]
TOSS = [(184, 196, 1), (191, 199, -1), (183, 193, -1)]
def rest(o): show(o, 0)
def anim(f):
    C.ARM_L = .27; [rest(o) for o in (TH, TB, TN, *J, *[a[0] for a in AV], *BIG)]; nopuff(PF); ava = ss((f - AVA) / 5)
    # ---------------- doctor
    nod = .06 * math.sin(f * .33) * (f < 216); yaw = key(f, (106, 4), (132, -10), (160, 12), (178, 0), (196, 16), (212, 10), (222, -24), (246, -20), (262, 24), (292, 14), (300, 0)); D.at(DX, DY, yaw, DZ)
    w = lambda x, y, z: V((DX + x, DY + y, DZ + z)); th = w(.17, -.30, 1.20); L = th.copy(); R = w(-.36, -.06, .62); ex = pick(f, "dl_joy", (106, "smug"), (134, "smile"), (166, "tn_glad"), (190, "smug"), (202, "dl_joy"), (224, "bs_huh"), (238, "dl_wink"), (258, "smile"), (274, "bs_huh"), (286, "dl_wink"), (AVA, "laugh"))
    tip = bump(f, 114, 9)                                                               # tips his hat side: hand to the brim
    if f < 160:
        L = th.lerp(w(.40, -.26, .98), ss((f - 100) / 12)); L.z += .05 * math.sin(f * .25) * (f > 112); R = R.lerp(w(-.33, -.06, 1.27), tip) if f < 130 else R.lerp(w(-.44, -.24, .92), ss((f - 132) / 8) * (1 - ss((f - 154) / 6))); show(TH, .125); TH.location = L + V((.0, -.02, .135)); TH.rotation_quaternion = spinq((0, 0, 1), f * .03, Euler((.35, .1, 0)).to_quaternion())
    elif f < 192:       # juggles
        u = clamp((f - 160) / 8); q = f - 160; m = 1 - ss((f - 186) / 5); L = w(.26, -.33, .50 + .03 * math.sin(q * .52)); R = w(-.26, -.33, .50 - .03 * math.sin(q * .52)); L = w(.40, -.26, .98).lerp(L, ss((f - 158) / 6))
        for i, o in enumerate(J):
            c = 24.; t = ((q + i * 8) % c) / c; a, b = w(.26, -.33, .61), w(-.26, -.33, .61); p = arc(a, b, .21, t / .62) if t < .62 else arc(b, a, .06, (t - .62) / .38); st = ss((q + (0, 3, 6)[i]) / 6); show(o, .085 * (st if i else 1) * (f < TOSS[i][0])); o.location = p; o.rotation_quaternion = spinq((1, .3, 0), f * .3)
        show(TH, .125 * (1 - ss((f - 160) / 3))); TH.location = L + V((0, -.02, .135))
    for i, (t0, t1, sd) in enumerate(TOSS):                                               # one after the other into the basket
        if t0 <= f < t1: u = (f - t0) / (t1 - t0); o = J[i]; show(o, .085 * (1 - .25 * ss((u - .85) / .15))); o.location = arc(w(sd * .26, -.33, .61), V((DX - .62 + (.05, -.06, .02)[i], DY + .25 + (.03, .02, -.05)[i], .27)), (.62, .34, .36)[i], u) + V((0, -.34 * math.sin(math.pi * u) * (i == 0), 0)); o.rotation_quaternion = spinq((1, .3, 0), f * .3)
    if f >= 190:
        e = V((EX - .37, EY - .10, 1.45)); q = ss((f - 193) / 8) * (1 - ss((f - 216) / 7)); L = w(.26, -.33, .50).lerp(e, q); R = w(-.26, -.33, .50).lerp(w(-.36, -.06, .62), ss((f - 190) / 8)); L = L.lerp(w(.36, -.08, .62), ss((f - 218) / 8))
        wt = ss((f - 226) / 6) * (1 - ss((f - T1) / 8)); wn = ss((f - 272) / 6) * (1 - ss((f - T2) / 7)); wa = ss((f - AVA) / 6); fl = lambda t0: w(-.30, -.10, 1.34) if t0 == 0 else w(-.40, -.40, .92)
        R = R.lerp(w(-.32, -.02, 1.30).lerp(w(-.36, -.42, .95), ss((f - 233) / 3.5)), wt); L = L.lerp(w(.32, -.02, 1.30).lerp(w(.36, -.42, .95), ss((f - 280) / 3.5)), wn); L = L.lerp(w(.42, -.12, 1.22 + .05 * math.sin(f * .8)), wa); R = R.lerp(w(-.42, -.12, 1.22 - .05 * math.sin(f * .8)), wa)
        for o, t0, tl, h_, tgt in ((TB, 234, T1, w(-.32, -.02, 1.30), "b"), (TN, 281, T2, w(.32, -.02, 1.30), "n")):
            if t0 - 10 <= f < t0: show(o, .125 * ss((f - t0 + 10) / 5)); o.location = (R if tgt == "b" else L) + V((0, 0, .14))
    D.pose(f, ex, armL=L, armR=R, look=(-1 if 222 < f < 256 else 1 if 262 < f < 292 else 0), head_nod=nod, head_tilt=.05 * math.sin(f * .12), bob=.03 * abs(math.sin(f * .45)) * (f >= AVA) + .012 * abs(math.sin(f * .30)) * (f < 216), lean=.04)
    on(PC[0], f < PIC); on(PC[1], f >= PIC); wb = math.exp(-(f - PIC) / 6) * math.sin((f - PIC) * 1.1) if f >= PIC else 0; ea.rotation_euler = (0, .05 * wb, 0)
    # ---------------- the one with the tummy ache
    hop = .16 * bump(f, AVA + 6, 5) + .10 * bump(f, AVA + 17, 5); b0 = False; pain = 1 - ss((f - T1 - 4) / 8); sh_ = .012 * math.sin(f * 1.3) * (ACHE - 6 < f < T1); bw = lambda x, y, z: V((lerp(BX, -.66, ss((f - AVA) / 6)), lerp(BY, .02, ss((f - AVA) / 6)), hop)) + Matrix.Rotation(D2(yb), 3, "Z") @ V((x, y, z)); yb = 10 if f < AVA - 4 else key(f, (AVA - 4, 10), (AVA + 3, 26))
    hop = .16 * bump(f, AVA + 6, 5) + .10 * bump(f, AVA + 17, 5); be = lambda q: bw(*q); hb_ = bw(-.20, -.38, .65); c1 = ss((f - 233) / 6)
    aL = be((.05, -.215, .66)); aR = be((-.06, -.215, .72)).lerp(hb_ + V((0, 0, -.045 * bump(f, T1 + 1.5, 4))), c1)
    if b0: aL, aR = None, None
    ex_, ey_ = lerp(BX, -.66, ss((f - AVA) / 6)), lerp(BY, .02, ss((f - AVA) / 6))
    if f < 226: aw_ = Matrix.Rotation(0, 3, 'Z'); GB.go(B, f, 100, 10, expr='pained', armL=(.05, -.215, .66), armR=(-.06, -.215, .72), lean=.16, bob=-.03, head_nod=.12)
    else: B.at(ex_, ey_, yb, hop); B.pose(f, pick(f, "neutral", (214, "pained"), (240, "worried"), (T1 - 1, "shock"), (T1 + 7, "bs_huh"), (T1 + 16, "tn_glad"), (AVA + 1, "shock"), (AVA + 12, "laugh")), armL=aL, armR=aR, lean=.16 * pain * (not b0), bob=-.03 * pain * (not b0) + sh_, head_nod=(.14 * pain - .02) * (not b0) + (0 if not b0 else .05 * math.sin(f * .2)), look=(1 if f > T1 else 0), nb=False)
    if f >= 234: u = (f - 234) / (T1 - 234); a = w(-.36, -.42, 1.08); p = B.ch.hand_world("R") + V((0, 0, .137)); show(TB, .125); TB.location = arc(a, p, .45, u) + V((-.50 * math.sin(math.pi * u), 0, 0)) if u < 1 else p; TB.rotation_quaternion = spinq((1, .4, 0), (min(f, T1) - 234) * .5)
    # ---------------- the one who is not hungry
    yn = -12 if f < AVA - 4 else key(f, (AVA - 4, -12), (AVA + 3, -26)); hop = .16 * bump(f, AVA + 8, 5) + .10 * bump(f, AVA + 19, 5); nxx, nyy = lerp(NX, .66, ss((f - AVA) / 6)), lerp(NY, .06, ss((f - AVA) / 6)); nw = lambda x, y, z: V((nxx, nyy, hop)) + Matrix.Rotation(D2(yn), 3, "Z") @ V((x, y, z)); no = ss((f - 262) / 5) * (1 - ss((f - 282) / 5)); hop = .16 * bump(f, AVA + 8, 5) + .10 * bump(f, AVA + 19, 5); wag = .10 * math.sin((f - 262) * .75) * no
    al = nw(.18, -.02, .53).lerp(nw(.27, -.30, .92) + Matrix.Rotation(D2(yn), 3, "Z") @ V((wag, 0, 0)), no); al = al.lerp(nw(.20, -.38, .65) + V((0, 0, -.045 * bump(f, T2 + 1.5, 4))), ss((f - 281) / 6)); ar = nw(-.18, -.02, .53).lerp(nw(-.27, -.12, .62), no)
    if f < 262: GN.go(W_, f, -100, -12, expr=pick(f, 'smile', (252, 'ip_pout')))
    else: W_.at(nxx, nyy, yn, hop); W_.pose(f, pick(f, "neutral", (206, "smile"), (232, "bs_huh"), (258, "ip_pout"), (T2 - 1, "shock"), (AVA + 4, "shock"), (AVA + 14, "laugh")), armL=al, armR=ar, head_yaw=.30 * math.sin((f - 260) * .55) * no, look=(-1 if 225 < f < 256 else 0))
    if f >= 281: u = (f - 281) / (T2 - 281); a = w(.36, -.42, 1.08); p = W_.ch.hand_world("L") + V((0, 0, .137)); show(TN, .125); TN.location = arc(a, p, .45, u) + V((.50 * math.sin(math.pi * u), 0, 0)) if u < 1 else p; TN.rotation_quaternion = spinq((1, -.4, 0), (min(f, T2) - 281) * .5)
    # ---------------- townsfolk listen from the sides
    for i, (a, x, y, yw) in enumerate(FO):
        ch = .05 * abs(math.sin(f * .42 + i * 1.3)) * (.35 if f < AVA else 1.) * (142 < f < 222 or f >= AVA); cl = ss((f - 143 - i) / 6) * (1 - ss((f - 160 - i) / 6)); s_ = a.ch.scale
        a.at(x, y, yw, ch); a.pose(f, pick(f + i * 2, ("bs_huh", "smile", "confused", "skeptical", "smile", "bs_gape")[i], (143, "ck_awe"), (172, ("dl_joy", "tn_glad", "tn_awe")[i % 3]), (230, ("bs_huh", "smile", "confused")[i % 3]), (AVA + 2, ("shock", "laugh", "ck_awe")[i % 3])), look=-1 if x > 0 and f < AVA else 1 if f < AVA else 0, armL=(.24, -.16 + .02 * math.sin(f * .3 + i), lerp(.53, .98, max(cl, ss((f - AVA - i % 3) / 6) * .9))), armR=(-.24, -.16, lerp(.53, .98, max(cl * (i % 2), ss((f - AVA - i % 3) / 6) * .9))), head_tilt=.06 * math.sin(f * .07 + i))
    # ---------------- the avalanche
    for o, lane, r, t0, dx, sp in AV:
        d = (f - t0) * .52
        if 0 < d < 13.2 and f >= AVA: y = 9.2 - d; bz = .16 * abs(math.sin(d * 1.1 + sp)) * (r < .13); x = lane + (.0 if y > -.4 else dx * .25 * ss((-.4 - y) / 2.4)) + .55 * dx * ss((y - 3.2) / 5); show(o, r * ss(d / .8)); o.location = (x, y, r * .90 + bz); o.rotation_quaternion = spinq((1, .12 * dx, 0), d / r)
    cp, ct = V((.02, -3.60, 1.32)), V((0, 1.2, 1.12)); dr_ = (ct - cp).normalized()
    for i, o in enumerate(BIG):
        t0 = AVA + 6 + i * 5.2; u = (f - t0) / (END - t0) if i == 3 else (f - t0) / 12.
        if 0 < u <= (1.01 if i == 3 else 1.0): a = V(((-.42, .42, -.38, .46)[i], 8.5 if i < 3 else 5.0, .3)); b = cp + dr_ * .33 if i == 3 else cp + V(((-.30, .32, -.26)[i], -.3, -.95)); p = arc(a, b, (.30, .28, .32, .75)[i], u); show(o, (.17, .18, .17, .28)[i] * ss(u * 8)); o.location = p; o.rotation_quaternion = spinq((1, .2 * (i < 3), 0), (f - END) * .28 - math.pi / 2)
    camk(f, CAMP, 9 if f > 80 else 16, V((DX, DY, 1.4)) if f < 214 else V((BX, BY, 1.1)) if f < 262 else V((NX, NY, 1.1)) if f < 296 else V((0, .6, 1.)))
run2(anim)
