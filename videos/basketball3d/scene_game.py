# frames 680-850 of basketball3d: the first game: the soccer ball goes up, from head to head, one long throw, in; the board turns to 1 : 0 and everybody cheers
import os; os.environ["BLIGHT"] = "gym"
from bkit import *
from bkit import _em, _hull
H = Hall(); JN = naismith(); JN.arm = .34; BK = Basket(); BK.r.location = HC; BR = bracket("bk"); BR.location = HC; OB = oldball(); SHB = shade_("shb"); IDS = (0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14); SM = {i: student(i) for i in IDS}; KP = student(15)
B2 = Basket("b2"); B2.r.location = (0, -9.7 + .05 + .33 + .1, 2.45)     # the other basket on the far wall
BR2 = bracket("bk2"); BR2.location = B2.r.location; BR2.rotation_euler = (0, 0, math.pi)
bench("bn1", (-3.75, -2.7, 0), 2.0, 90); bench("bn2", (3.75, -6.6, 0), 2.0, 90)
# score board on the balcony rail
SB = _em("sb"); SB.location = (1.50, -.135, 2.50); BW, BH = 1.24, .74
def bd(d, S): d.rectangle((0, 0, *S), fill="#2f5a4c"); d.rectangle((0, 0, S[0] - 1, S[1] - 1), outline="#ffc46a", width=44); k = S[1]; [d.ellipse((S[0] / 2 - 26, k * v - 26, S[0] / 2 + 26, k * v + 26), fill="#fff6dc") for v in (.42, .62)]
q = hb("sbb", BW, .05, BH, (0, 0, 0), T.toon("bb_sbd", "#ffffff", tex=pic("sbd", (1240, 740), bd), ao=False), .008, .013, SB); uvplane(q); [hrod(f"sbh{x}", V((x, .02, BH / 2 - .02)), V((x, .10, BH / 2 + .32)), .016, bm_("rope", "#ffd08a"), .006, SB) for x in (-.45, .45)]
def num(s): return lambda d, S: (d.rectangle((0, 0, *S), fill="#fff6dc"), word(d, S, s, "#e2433a" if s == "1" else "#2a1c3c", .82))
PW, PH = .38, .50; PL = []
for n, s, x in (("a0", "0", -.31), ("b0", "0", .31)): o = hb("pl" + n, PW, .022, PH, (x, -.045, 0), T.toon("bb_pl0", "#ffffff", tex=pic("pl0", (380, 500), num("0")), ao=False), .006, .010, SB); uvplane(o)
FLP = _em("flp"); FLP.parent = SB; FLP.location = (-.31, -.075, PH / 2 + .02); o = hb("pl1", PW + .02, .022, PH + .02, (0, 0, -PH / 2 - .02), T.toon("bb_pl1", "#ffffff", tex=pic("pl1", (380, 500), num("1")), ao=False), .006, .010, FLP); uvplane(o); hb("pl1b", PW + .02, .014, PH + .02, (0, .019, -PH / 2 - .02), bm_("plb", "#ffdf9a"), 0, 0, FLP)
CF = []; r_ = random.Random(4)
finish_uv()
POS = {0: (.25, -7.05), 2: (-.66, -6.40), 3: (.72, -6.35), 4: (-1.28, -6.05), 5: (1.34, -5.95), 6: (-.68, -5.12), 7: (.70, -5.05), 8: (-1.55, -5.15), 9: (1.66, -5.05), 10: (-.60, -7.15), 11: (.95, -7.10), 12: (-1.45, -7.0), 13: (-.60, -.86), 14: (.66, -.72)}
END = {0: (.10, -3.75), 2: (-.72, -3.20), 3: (.92, -3.30), 4: (-1.30, -2.55), 5: (1.62, -2.75), 6: (-.35, -2.25), 7: (.48, -2.55), 8: (-1.70, -1.75), 9: (1.80, -1.45), 10: (-.92, -1.40), 11: (1.15, -1.95), 12: (-.05, -1.50), 13: (-.60, -.86), 14: (.66, -.72)}
HD = ((733, 6), (740, 7), (747, 2), (754, 3)); top = lambda i: 1.373 * SM[i].ch.scale + .145
J0 = (0, -5.80)
def hopat(f, i): return max([hop(f, h - 5, .13, 10) for h, j in HD if j == i] or [0])
hit = lambda i: V((POS[i][0], POS[i][1], top(i) + .13)); C0 = V((.25, -6.86, 1.66)); REL = V((.25, -6.72, 1.80)); IN = V((HC.x, HC.y, HC.z + .10)); REST = V((HC.x, HC.y, HC.z - .44 + .03 + BR_))
def ballpath(f):
    if f < 723: return V((0, -5.98, lerp(1.0, 1.60, ss((f - 684) / 14)) - .08 * bump(f, 718, 5) + .02 * math.sin(f * .3)))
    P_ = [(723, V((0, -5.98, 1.60)), .75), (733, hit(6), .42), (740, hit(7), .45), (747, hit(2), .45), (754, hit(3), .38), (760, C0, 0), (765, C0 + V((0, .0, .02)), 0), (768, REL, .78), (791, IN, 0), (794, REST, .10), (799, REST, .04), (803, REST, 0)]
    return fly(f, P_)
CAM = [(680, (.55, -2.75, 1.38), (.02, -5.8, 1.12), 47), (712, (.12, -2.75, 1.32), (.0, -5.8, 1.22), 46), (727, (-.30, -2.15, 1.45), (.0, -5.55, 1.50), 52), (742, (.28, -1.75, 1.60), (.02, -5.6, 1.42), 52), (758, (.55, -1.85, 1.65), (.12, -6.2, 1.42), 50), (770, (1.65, -1.95, 1.62), (.12, -4.9, 1.95), 58), (780, (2.70, -2.75, 1.65), (.0, -2.75, 2.15), 64), (791, (2.25, -3.45, 1.95), (.10, -.85, 2.32), 58), (801, (1.70, -4.0, 2.05), (.80, -.3, 2.22), 52), (813, (1.30, -4.4, 2.05), (1.36, -.2, 2.22), 47), (831, (1.20, -5.0, 1.98), (1.26, -.3, 2.12), 48), (851, (.25, -7.1, 1.75), (.40, -1.2, 1.72), 52)]
KICKS.extend([(723, .8), (791, .7), (827, .8), (840, .8)])
def turnlook(a, f, b):
    """ball, then the score board, then the camera: every turn of the head takes 6 frames"""
    L = look(a, b); u, v = ss((f - 797) / 6), ss((f - 834) / 7)
    for k, tg in ((u, (1.5, -.2, 2.5)), (v, (.25, -7.1, 1.6))):
        if k > 0: M_ = look(a, tg); L = {q: lerp(L[q], M_[q], k) for q in L}
    return L
def anim(f):
    gain(1.03, .985, .90); glide(f, CAM, 0, 9); b = ballpath(f); OB.location = b; tb = f if f < 791 else 791; spin(OB, (1, .35, .1), -.14 * tb if tb < 768 else -.14 * 768 - .20 * (tb - 768)); SHB.location = (b.x, b.y, .006); k = clamp(1.15 - .2 * b.z, .35, 1.1); SHB.scale = (.15 * k, .15 * k, 1); vis(SHB, f < 791)
    BK.r.location = HC + V((0, 0, -.05 * math.exp(-(f - 793) / 4) * math.cos((f - 793) * 1.2) if f >= 793 else 0))
    run_ = 0; run_ = clamp((f - 767) / 34, 0, 1); run_ = run_ * run_ * (3 - 2 * run_); slow = ss((f - 761) / 4) * (1 - ss((f - 790) / 4)); ch_ = ss((f - 791) / 5); cheer = ss((f - 838) / 4)
    for n, i in enumerate(IDS):
        A0 = SM[i]; p, q = V((*POS[i], 0)), V((*END[i], 0)); D_ = (q - p).length; p_ = p.lerp(q, run_); w = math.degrees(math.atan2(-(p.x - b.x), (p.y - b.y))); bw = math.atan2(b.x - p.x, -(b.y - p.y)); yaw = math.degrees(bw)
        y0 = math.degrees(math.atan2(0 - p.x, -(-4.6 - p.y))) ; y0 = y0 if y0 >= 0 else y0 + 360                        # look about toward the middle, open to the camera
        rw = math.degrees(math.atan2(q.x - p.x, -(q.y - p.y))) % 360; yy = lerp(y0, rw, ss((f - 770) / 9)); e_ = 360 if rw > 180 else 0; e_ += (-14 if q.x > 0 else 14) * min(1, abs(q.x)); yy = lerp(yy, e_, ss((f - 796) / 8))
        t = f * .34 + i * 1.7; mv = math.sin(math.pi * clamp((f - 767) / 34, 0, 1)); mv = ss(mv * 3); A0.at(p_.x, p_.y, yy, 0); L = turnlook(A0, f, b)
        jz = max(hopat(f, i), hop(f, 779 + 2 * (i - 13), .34, 14) if i > 12 else 0); wild = ss((f - 722) / 4) * (1 - ss((f - 758) / 4)); jz = max(jz, .10 * wild * max(0, math.sin(t)) * (0 if any(j == i and h - 9 < f < h + 9 for h, j in HD) else 1)); cj = max(ch_ * (1 - mv), 0); amp = .10 + .12 * cheer; jz += cj * amp * abs(math.sin(f * .27 + i * 1.3)) * (1 if f > 801 else 0)
        A0.at(p_.x, p_.y, yy, 0); up = max(wild, ss((f - 688) / 8) * .75 * (1 - slow * .6)); wave = .07 * math.sin(t); la, ra = V((.20, -.06, .55)), V((-.20, -.06, .55))
        r1, r2 = V((.27, -.14, 1.24 + wave)), V((-.27, -.14, 1.24 - wave)); la, ra = la.lerp(r1, up), ra.lerp(r2, up); cu = ch_ * (1 - .6 * mv); la, ra = la.lerp(V((.32, -.03, 1.36 + wave)), cu), ra.lerp(V((-.32, -.03, 1.36 - wave)), cu)
        ks = dict(armL=tuple(la), armR=tuple(ra)); E_ = ("gr_awe", "dl_joy", "ck_strain", "hh_star")[i % 4] if f < 723 else ("shock", "ck_strain", "gr_awe", "laugh")[i % 4] if f < 760 else ("pt_ooh", "ck_awe", "gr_awe", "tn_awe")[i % 4] if f < 791 else ("dl_joy", "laugh", "hh_star", "happy")[(i + (f - 791) // 34) % 4]
        if i == 0 and 745 < f < 792:
            A0.arm = .36; A0.at(p_.x, p_.y, 180, hop(f, 764, .16, 11)); c = ss((f - 752) / 7) * (1 - ss((f - 768) / 5)); r = lambda s: b + V((-s * .15, -.02, 0)); fu = 1 - c; aw = [V(A0.W((s * .20, -.22, 1.42))) for s in (1, -1)]; ks = dict(armL=r(1).lerp(aw[0], fu), armR=r(-1).lerp(aw[1], fu), poles=dict(L=(.6, .1, -.2), R=(-.6, .1, -.2))); E_ = "ck_strain" if f < 772 else "pt_ooh"; L = look(A0, b)
        else: A0.arm = .27
        if mv > .02: stroll(A0, f, p_.x, p_.y, yy, run_ * D_, mv, .40, z=jz, expr=E_, nb=True, **ks, **L)
        else: A0.at(p_.x, p_.y, A0.yaw * 180 / math.pi, max(jz, A0.z)); ks["legs"] = [(.085, .03 * (jz > .02), 0), (-.085, .05 * (jz > .02), 0)]; A0.pose(f, E_, nb=f > 722, **ks, **L)
    # the teacher
    d = ss((f - 727) / 6); JN.at(*J0, 180 if f < 800 else 0, 0)
    if f < 800:
        c = 1 - ss((f - 723) / 5); r = Matrix.Rotation(JN.yaw, 3, "Z"); hs = [b + r @ V((s * .15, .02, 0)) for s in (1, -1)]; dn = [V(JN.W((s * .30, -.05, 1.30 - .5 * d))) for s in (1, -1)]; L = look(JN, b if f > 722 else (.2, -2.8, 1.35)); JN.pose(f, ex(f, (0, "happy"), (712, "gr_awe"), (723, "laugh"), (735, "shock"), (760, "pt_ooh")), armL=hs[0].lerp(dn[0], 1 - c), armR=hs[1].lerp(dn[1], 1 - c), poles=dict(L=(.6, .1, -.2), R=(-.6, .1, -.2)), squash=1 - .12 * bump(f, 731, 7) + .04 * bump(f, 722, 4), nb=True, **L)
    else:
        j = .16 * abs(math.sin(f * .27)); JN.at(-.78, -4.25, 10, j * ss((f - 838) / 4)); JN.pose(f, "dl_joy", armL=(.30, -.05, 1.25), armR=(-.30, -.05, 1.25), nb=True)
    # the boy at the board turns the plate over at "one"
    u = ss((f - 818) / 9); a = lerp(math.pi - .22, 0, u) + (-.10 * math.exp(-(f - 827) / 3) * math.cos(f - 827) if f >= 827 else 0) * -1; FLP.rotation_euler = (-a, 0, 0)
    bpy.context.view_layer.update(); edge = FLP.matrix_world @ V((.10, -.03, -PH - .02)); KP.arm = .40; KP.at(1.66, .36, 0, 2.35 + .10 * cheer * abs(math.sin(f * .3))); g = ss((f - 810) / 6) * (1 - ss((f - 829) / 5)); L = look(KP, b if f < 806 else (1.2, -.3, 2.5) if f < 830 else (.3, -6, 1.8)); rs = V((1.66 - .24, -.02, 3.24)); re = V((1.66 + .24, -.02, 3.24)); up = ss((f - 829) / 5); KP.pose(f, ex(f, (0, "gr_awe"), (791, "dl_joy"), (812, "happy"), (828, "laugh")), armR=rs.lerp(edge, g).lerp(V(KP.W((-.32, -.02, 1.34))), up), armL=re.lerp(V(KP.W((.32, -.02, 1.34))), up), lean=.16 * (1 - up), nb=True, poles=dict(L=(.6, -.3, .2), R=(-.6, -.1, .1)), **L)
    glide(f, CAM, 0, 9)
if __name__ == "__main__": run2(anim)
