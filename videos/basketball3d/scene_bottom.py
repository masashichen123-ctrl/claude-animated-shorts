# frames 851-1168 of basketball3d: the ball sits in the basket like an egg in a nest; the janitor climbs the ladder again and again while his moustache grows; the hole; confetti
import os; os.environ["BLIGHT"] = "gym"
from bkit import *
from bkit import _em, _hull
H = Hall(); JN = naismith(); JA = janitor(); BK = Basket(); BK.r.location = HC; BO = Basket("bo", bottom=False); BO.r.location = HC; BR = bracket("bk"); BR.location = HC; OB = oldball(); SHB = shade_("shb"); LD = Ladder(); LD.put((.92, -1.02, 0), 0, .318); IDS = (0, 2, 3, 4, 5, 6, 8, 10, 14); SM = {i: student(i) for i in IDS}; GA = [student(15), student(16)]
bench("bn1", (-3.75, -2.7, 0), 2.0, 90)
RW = .175; RING = basketbottom("rng", Basket.RB - .012, RW); RING.location = HC + V((0, 0, -.44 + .012)); _hull(RING, .007, taper=0); DISC = _em("disc"); DISC.rotation_mode = "QUATERNION"; q = basketbottom("dsc", RW - .004); A(DISC, q, .007)
SW = saw_(); STO = lth("sto", [(0, .16), (.21, .16), (.225, .18), (.225, .21), (.21, .225), (0, .225)], bm_("sto", "#4f8fe0"), (0, -.52, 0), .010, None, 36); [hrod(f"stl{i}", V((.15 * math.cos(a), -.52 + .15 * math.sin(a), .17)), V((.19 * math.cos(a), -.52 + .19 * math.sin(a), .0)), .022, bm_("sto2", "#ffd23f"), .007) for i, a in enumerate((.8, 2.3, 3.9, 5.5))]
POLE = _em("pole"); hrod("pla", V((0, 0, -.55)), V((0, 0, .62)), .019, bm_("hnd", "#ffb03a"), .007, POLE); lth("plb", [(0, 0), (.05, 0), (.07, -.06), (.15, -.30), (0, -.30)], bm_("brs", "#ffd86a"), (0, 0, -.55), .010, POLE, 26)
rr = random.Random(8); CF = []; CC = ("#ff4f7a", "#ffc62e", "#3f8fe8", "#8ac83c", "#ffffff", "#ff8a3a")
base = [box(f"cf{k}", 1, .06, .62, ZERO, T.flat(f"bb_cf{k}", c), 0, c="noline") for k, c in enumerate(CC)]; [vis(o, False) for o in base]
for i in range(96): o = base[i % 6].copy(); sc.collection.objects.link(o); o.visible_shadow = False; CF.append((o, rr.uniform(-1.9, 1.9), rr.uniform(-2.9, .0), rr.uniform(0, 1.6), rr.uniform(.8, 1.25), rr.uniform(0, 6.3), rr.uniform(.085, .13)))
SD = [ell_(f"sd{i}", (.013, .013, .011), ZERO, T.flat("bb_sd", "#ffe0a0"), 0) for i in range(14)]
ST = stars(6)
finish_uv()
REST = V((HC.x, HC.y, HC.z - .44 + .03 + BR_)); CUT1, CUT2, CUT3 = 851, 968, 1079
# ---------------------------------------------------------------- the climbs: (start, end) of every round
CY = ((973, 1013), (1013, 1034), (1034, 1050), (1050, 1064)); S0P = (-.52, -1.34)
def cyc(f):
    for i, (a, b) in enumerate(CY):
        if a <= f < b: return i, (f - a) / (b - a)
    return (0, 0.) if f < CY[0][0] else (3, 1.)
def climbs(f):
    i, u = cyc(f); up = ss(u / .36) if u < .36 else 1 - ss((u - .62) / .34) if u > .62 else 1.; q = 5.0 * up
    if i == 3 and u > .62: q = 5.0
    S0 = SM[0]; S0.arm = .34; S0.at(*S0P, 140, hop(u, .74, .10, .18)); cat = V(S0.W((0, -.27, 1.18))); rel = V(S0.W((0, -.24, 1.62))); top_ = REST + V((.02, 0, .52)); drp = V((.10, -1.16, 2.46))
    K_ = [(0, REST, 0), (.44, REST, 0), (.50, top_, 0), (.56, drp, 0), (.68, cat, .02), (.74, rel, 0), (.92, HC + V((0, 0, .08)), 0), (.97, REST, 0), (1., REST, 0)]; K_[5] = (.74, rel, .72); K_[2] = (.50, top_, .10); b = fly(u, K_)
    if i == 3 and u > .56: b = drp if u < .56 else fly(u, [(.56, drp, .02), (.68, cat, 0)]) if u < .68 else cat
    kn = LD.at(-.215, 2.36, -.03); hb_ = b + V((.10, -.05, .125)); hb_.z = max(hb_.z, HC.z + .07); g = ss((u - .34) / .08) * (1 - ss((u - .56) / .07)); T_ = 1 - ss((u - .56) / .07)
    walk_ = 1 - bump(u, .5, .16); climbpose(JA, f, LD, q, 322, off=-.25, expr="ck_strain", hands=True)
    st = LD.L / LD.n; hz = LD.rz(0) + st * (q + 2.6); hl = LD.at(-.225, hz + st * .7 * math.sin(q * math.pi), -.035); hr = LD.at(.225, hz - st * .7 * math.sin(q * math.pi), -.035); L = look(JA, (0, -.5, 2.6) if u < .6 else (-.4, -1.7, 1.3), .7); arm = V(hl).lerp(hb_, g) if u < .66 else V(hl)
    JA.arm = .36; climbpose(JA, f, LD, q, 322, off=-.25, expr=ex(u, (0, ("skeptical", "tn_cross", "ck_strain", "ck_strain")[i]), (.5, "angry" if i > 1 else "skeptical"), (.66, "worried")) if f < 1062 else "ck_dizzy", armR=arm, armL=hr, poles=dict(R=(-.3, .1, .6), L=(.5, .2, -.2)), nb=True, head_tilt=.13 * math.sin((f - 1062) * .4) * ss((f - 1062) / 4), **L)
    c = ss((u - .58) / .08) * (1 - ss((u - .76) / .06)); hd = lambda s: b + Matrix.Rotation(S0.yaw, 3, "Z") @ V((s * .15, .02, 0)); idle = [V(S0.W((s * .22, -.18, 1.02))) for s in (1, -1)]; S0.pose(f, ex(u, (0, "happy"), (.5, "gr_awe"), (.74, "dl_joy")), armL=idle[0].lerp(hd(1), c), armR=idle[1].lerp(hd(-1), c), poles=dict(L=(.6, .1, -.2), R=(-.6, .1, -.2)), nb=True, **look(S0, b, .9)); return b, i, u
W1 = {0: (-.12, -1.52, 172), 2: (-.92, -1.30, 130), 3: (-.70, -2.12, 160), 4: (-1.50, -1.75, 125), 5: (.42, -2.35, 190), 6: (-.18, -2.75, 176), 8: (-1.28, -2.62, 150), 10: (1.42, -2.55, 215), 14: (-1.62, -.65, 95)}
W2 = {0: (*S0P, 154), 2: (-1.42, -.85, 60), 3: (-1.78, -1.75, 90), 4: (-.62, .42, 25), 5: (1.62, .10, -45), 6: (1.95, -1.35, -80), 8: (-1.95, -.10, 55), 10: (.35, .62, 10), 14: (-1.22, .30, 40)}
W3 = {0: (-.74, -.90, 48), 2: (-1.42, -.40, 48), 3: (-1.75, -1.20, 70), 4: (-1.02, 1.0, 25), 5: (1.52, -.30, -45), 6: (1.80, -1.15, -62), 8: (-2.05, -.10, 55), 10: (1.02, .95, -15), 14: (-1.70, .70, 40)}
CAM1 = [(851, (.34, -.16, 4.40), (.12, -.98, 1.95), 51), (880, (.16, -.20, 4.12), (.08, -.86, 1.95), 50), (902, (.62, -.34, 3.95), (.12, -.74, 1.95), 51), (914, (1.75, -.85, 2.95), (.02, -.44, 1.95), 56), (925, (1.72, -.10, 1.62), (.04, -.60, 1.80), 62), (938, (.95, .30, 1.10), (-.02, -.75, 1.70), 69), (968, (.42, .42, 1.02), (-.04, -.90, 1.64), 67)]
CAM2 = [(968, (-.45, -5.5, 1.55), (.24, -.6, 1.64), 51), (1010, (-.05, -5.3, 1.6), (.24, -.6, 1.68), 51), (1045, (.35, -5.1, 1.65), (.24, -.6, 1.74), 51), (1079, (.60, -4.9, 1.75), (.26, -.6, 1.84), 50)]
CAM3 = [(1079, (-.62, -3.75, 1.28), (.02, -.5, 1.60), 45), (1105, (.05, -3.55, 1.25), (.0, -.5, 1.60), 45), (1128, (.35, -3.85, 1.30), (-.02, -.55, 1.52), 47), (1145, (.25, -4.5, 1.42), (-.04, -.6, 1.55), 49), (1169, (-.25, -5.2, 1.50), (.0, -.6, 1.75), 51)]
KICKS.extend([(944, .5), (952, .9), (1118, .6), (1132, 1.0), (1149, .8)])
def crowd(f, W_, tgt, fn):
    for n, (i, (x, y, w)) in enumerate(W_.items()):
        if fn(i): continue
        A0 = SM[i]; t = f * .3 + i * 1.6; j, e, up = CR(f, i); A0.arm = .27; A0.at(x, y, w, j * .15 * abs(math.sin(t))); wv = .05 * math.sin(t); la, ra = V((.20, -.03, .55)).lerp(V((.31, -.04, 1.32 + wv)), up), V((-.20, -.03, .55)).lerp(V((-.31, -.04, 1.32 - wv)), up); A0.pose(f, e, armL=tuple(la), armR=tuple(ra), nb=j > .1, **look(A0, tgt, .95))
def CR(f, i):
    """(how much he jumps, face, how high the arms)"""
    if f < CUT2: k = 1 - ss((f - 853 - (i % 4) * 2) / 9); return k, ex(f, (0, "laugh"), (857 + i % 5, ("pt_huh", "shock", "bs_huh", "ck_awe")[i % 4]), (880 + i, ("neutral", "worried", "confused", "skeptical")[i % 4]), (918, ("pt_huh", "confused", "bs_huh", "neutral")[i % 4]), (944, "shock"), (956, ("tn_down", "confused", "worried", "tn_down")[i % 4])), k
    if f < CUT3: c, u = cyc(f); k = bump(u, .98, .2) if f >= 983 else 0; return 0., ("smile", "happy", "grin", "smug")[(i + c) % 4] if f >= 983 else ("confused", "neutral")[i % 2], .8 * k
    k = ss((f - 1146) / 4); return k, ex(f, (0, ("bs_huh", "gr_awe", "smile", "pt_ooh")[i % 4]), (1118, "gr_awe"), (1132, "shock"), (1140, "smile"), (1147, ("dl_joy", "laugh", "hh_star", "happy")[i % 4])), k
def anim(f):
    gain(1.03, .985, .90); s3 = f >= CUT3; s2 = CUT2 <= f < CUT3; CAM = CAM3 if s3 else CAM2 if s2 else CAM1; glide(f, CAM, 0, 9)
    vis(LD.r, not s3); vis(BK.r, not s3); [vis(o, s3) for o in (BO.r, RING, DISC, SW, STO)]; [vis(bpy.data.objects[f"stl{i}"], s3) for i in range(4)]; vis(POLE, not s3); BK.r.location = HC; mo_len(JA, spl(f, (983, 1.5), (1013, 1.9), (1034, 2.5), (1050, 3.1), (1066, 3.6)) if f < CUT3 else 3.6)
    [vis(o, False) for o in SD]; LD.put((.92 if f >= CUT2 else 2.62, -1.02, 0), 0, .318)
    if not s2 and not s3:
        # silence; then the boy knocks at the bottom with the broom
        kn = max(math.exp(-(f - h) / 4) * abs(math.sin((f - h + 1) * .5)) if f >= h else 0 for h in (944, 952)); b = REST + V((0, 0, .32 * max(hop(f, 944, .6, 9), hop(f, 952, 1., 13)))); S0 = SM[0]; S0.arm = .34; cl = ss((f - 917) / 10); S0.arm = .34 + .04 * cl; S0.at(W1[0][0] + .02 * cl, W1[0][1] + .24 * cl, W1[0][2], 0); u = ss((f - 924) / 14); tap = 1 - max(0, 1 - abs(f - 944) / 5) - max(0, 1 - abs(f - 952) / 4); tz = lerp(1.32, 1.995 - .14 * clamp(tap, 0, 1), u); tip = V((lerp(.32, .02, u), lerp(-1.35, -.50, u), tz)); ax = V((lerp(.0, .10, u), lerp(.0, .42, u), 1)).normalized(); c = tip - ax * .62; POLE.location = c; POLE.rotation_mode = "QUATERNION"; POLE.rotation_quaternion = V((0, 0, 1)).rotation_difference(ax)
        cheer, e, up = CR(f, 0); gp = (V((.7, .75, 0)) * .022) * cl; S0.pose(f, e if f < 924 else ex(f, (0, "skeptical"), (942, "ck_strain"), (953, "shock"), (962, "confused")), armL=c + ax * lerp(.10, -.02, cl) + gp, armR=c - ax * lerp(.22, .30, cl) + gp, poles=dict(L=(.5, .2, -.3), R=(-.5, .2, -.3)), nb=f > 940, **look(S0, HC + V((0, 0, -.1)), .95)); BK.r.location = HC + V((0, 0, .02 * kn))
        crowd(f, W1, HC, lambda i: i == 0); k, e, up = CR(f, 1); JN.arm = .27; JN.at(.52, -1.62, 196 - 360, .1 * k * abs(math.sin(f * .3))); JN.pose(f, ex(f, (0, "laugh"), (860, "pt_ooh"), (882, "confused"), (918, "nervous"), (946, "shock"), (957, "worried")), armL=tuple(V((.20, -.03, .55)).lerp(V((.31, -.04, 1.3)), k)), armR=tuple(V((-.20, -.03, .55)).lerp(V((-.31, -.04, 1.3)), k).lerp(V((-.10, -.25, .94)), ss((f - 884) / 6))), **look(JN, HC, .95))
        JA.arm = .30; JA.at(3.20, -1.35, 284, 0); JA.pose(f, ex(f, (0, "smile"), (870, "bs_huh"), (900, "worried"), (955, "tn_cross")), armL=LD.at(.23, .95), armR=LD.at(.23, .62), poles=dict(L=(.5, .2, -.3), R=(-.5, .2, -.3)), **{**look(JA, HC, .9)})
        for i, a in enumerate(GA): a.at((-1.35, 1.75)[i], .36, (20, -20)[i], 2.33); a.pose(f, CR(f, i)[1], armL=(.20, -.36, .87), armR=(-.20, -.36, .87), **look(a, HC, .9))
    elif s2:
        b, i, u = climbs(f); crowd(f, W2, b, lambda i: i == 0); JN.arm = .27; JN.at(.22, .26, 14); nod = .08 * math.sin(f * .5); p_ = .10 * bump(u, .1, .2); JN.pose(f, ex(f, (0, "nervous"), (1000, "smile"), (1030, "nervous"), (1055, "worried")), armR=(-.22, -.24, 1.02 + p_), armL=(.20, -.03, .55), **look(JN, JA.W((0, 0, 1.1)), .9)); POLE.location = (-2.25, .9, .87); POLE.rotation_mode = "XYZ"; POLE.rotation_euler = (-.3, -.1, 0)
        for i, a in enumerate(GA): a.at((-1.35, 1.75)[i], .36, (20, -20)[i], 2.33); a.pose(f, ("happy", "smile")[i], armL=(.20, -.36, .87), armR=(-.20, -.36, .87), **look(a, b, .9))
    else:
        cut = clamp((f - 1079) / 38, 0, 1); an = -math.pi / 2 + .5 + math.tau * cut; osc = .055 * math.sin(f * 1.9) * (1 - ss((f - 1116) / 2)); sp = V((HC.x + RW * math.cos(an), HC.y + RW * math.sin(an), 1.77 + osc)); done = ss((f - 1118) / 7)
        JA.arm = .34; bonk = math.exp(-(f - 1132) / 4) * math.sin((f - 1131.4) * .8) if f >= 1132 else 0; joy = ss((f - 1146) / 5); JA.at(0, -.52, 0, .225 + joy * .10 * abs(math.sin(f * .3))); dn = V(JA.W((-.36, -.12, .72))); sp2 = sp.lerp(dn, done) + V((-.20, -.16, 0)) * math.sin(math.pi * done); SW.location = sp2; SW.rotation_mode = "XYZ"; SW.rotation_euler = (0, lerp(-math.pi / 2, math.pi / 2, done), lerp(an, 1.5 * math.pi, ss((f - 1116) / 3)) if f > 1115 else an)
        # ball: rests on the disc, sinks into the hole, hangs there a moment, falls on his head, bounces to the boy
        S0 = SM[0]; S0.arm = .30; S0.at(*W3[0]); hold = V(S0.W((0, -.27, 1.00))); HT = V((0, -.56, .225 + 1.373 + BR_ + .012)); sink = REST + V((0, 0, -.050)); b = REST + V((0, 0, .012 * math.sin(f * 1.9) * (f < 1117))) if f < 1118 else REST.lerp(sink, ss((f - 1118) / 3)) + V((.008 * math.sin(f * 1.3), 0, 0)) if f < 1127 else fly(f, [(1127, sink, 0), (1132, HT, .40), (1146, hold, 0)]) if f < 1146 else hold + V((0, 0, .06 * joy * math.sin(f * .3)))
        if 1127 <= f < 1132: b = sink.lerp(HT, ((f - 1127) / 5) ** 2)
        p0 = V((HC.x, HC.y, HC.z - .44 + .012)); u = max(0, f - 1118); DISC.location = p0 if u == 0 else V((p0.x + .062 * u, p0.y - min(.62, .075 * u) - .012 * max(0, u - 9), max(.022, p0.z - .010 * u * u))); DISC.rotation_quaternion = Quaternion((1, .25, 0), min(1, u / 14.3) * math.tau)
        e = ex(f, (0, "ck_strain"), (1117, "smug"), (1121, "happy"), (1125, "pt_huh"), (1132, "ck_dizzy"), (1141, "confused"), (1147, "dl_joy")); nod = spl(f, (1079, -.42), (1116, -.42), (1121, -.05), (1124, -.05), (1128, -.38), (1131, -.12), (1136, .10), (1145, 0)); la = V((.27, -.08, 1.12)).lerp(V((.30, -.04, 1.28)), joy); swing = V((-.36, -.12, .72)); hR = sp2 + V((0, 0, 0))
        JA.pose(f, e, armR=hR, armL=tuple(V((.20, -.16, 1.06)).lerp(V((.24, -.06, .62)), ss((f - 1116) / 5)).lerp(la, joy)), poles=dict(R=(-.6, lerp(-.1, .2, done), lerp(-.1, -.5, done)), L=(.6, 0, -.2)), head_nod=nod, head_yaw=.18 * math.cos(an) * (1 - done), squash=1 - .16 * bonk, nb=True, head_tilt=.10 * math.sin((f - 1132) * .45) * ss((f - 1132) / 3) * (1 - ss((f - 1146) / 4)))
        crowd(f, W3, b if f < 1146 else V((0, -.5, 1.5)), lambda i: i == 0); c = ss((f - 1138) / 7); hd = [b + Matrix.Rotation(S0.yaw, 3, "Z") @ V((s * .15, .02, 0)) for s in (1, -1)]; id_ = [V(S0.W((s * .20, -.16, .80))) for s in (1, -1)]; S0.pose(f, CR(f, 0)[1], armL=id_[0].lerp(hd[0], c), armR=id_[1].lerp(hd[1], c), poles=dict(L=(.6, .1, -.2), R=(-.6, .1, -.2)), **look(S0, b if f < 1146 else (0, -.5, 1.5), .9))
        JN.arm = .27; JN.at(.94, -.55, -50, joy * .13 * abs(math.sin(f * .32 + 1))); JN.pose(f, ex(f, (0, "gr_awe"), (1118, "happy"), (1131, "shock"), (1141, "idea" if False else "gr_awe"), (1147, "dl_joy")), armL=tuple(V((.20, -.10, .70)).lerp(V((.31, -.04, 1.34)), joy)), armR=tuple(V((-.12, -.24, .92)).lerp(V((-.31, -.04, 1.34)), joy)), nb=f > 1130, **look(JN, (0, -.5, 1.9) if f < 1132 else (0, -.5, 1.45), .9))
        for i, a in enumerate(GA): a.at((-1.05, 1.15)[i], .36, (15, -15)[i], 2.33 + joy * .10 * abs(math.sin(f * .33 + i))); up = joy; a.pose(f, ("gr_awe", "smile")[i] if f < 1147 else ("dl_joy", "laugh")[i], armL=tuple(V((.20, -.36, .87)).lerp(V((.32, -.05, 1.34)), up)), armR=tuple(V((-.20, -.36, .87)).lerp(V((-.32, -.05, 1.34)), up)), **look(a, HC + V((0, -.2, 0)), .9))
        FC = [(q_.ch.head.matrix_world.translation.copy(), .27) for q_ in (JA, JN, *SM.values(), *GA)]; glide(f, CAM, 0, 9)
        for i, o in enumerate(SD): t = (f + i * 1.3) % 9; on = f < 1116 and t < 8; p = V((sp.x + .02 * math.sin(i * 5), sp.y - .01, 2.0 - .010 * t * t)); vis(o, on and clear_of(p, FC[:1], .03) > .5)
        for i, o in enumerate(ST): u = (f - 1132 - i % 2) / 16; a_ = math.tau * i / 6 + f * .16; h_ = JA.ch.head.matrix_world.translation; o.location = h_ + V((.36 * math.cos(a_), .30 * math.sin(a_), .30)); show(o, .07 * math.sin(math.pi * clamp(u, 0, 1)) * (1 if math.sin(a_) > -.2 else 1) if 0 < u < 1 else 0)
        for o, x, y, z, v, ph, s in CF:
            t = f - 1148 - 3 * z; g_ = GA[0 if x < 0 else 1]; h_ = V((g_.x, -.12, 3.62)); e_ = 1 - math.exp(-max(t, 0) / 6); zz = h_.z + (.25 + .75 * z) * e_ - (.13) * v * max(t, 0) * e_; p = V((lerp(h_.x, x * .9, e_) + .10 * e_ * math.sin(t * .16 + ph), lerp(h_.y, y - .2, e_) + .06 * e_ * math.cos(t * .13 + ph), zz)); o.location = p; k = s * clear_of(p, FC, .06) * ss(t / 3) if t > 0 else 0; vis(o, k > .002); o.scale = (max(k, 1e-3),) * 3; o.rotation_euler = (ph + t * .21, ph * 2, t * .17 + ph)
    if not s3: [vis(o, False) for o in ST]; [vis(o[0], False) for o in CF]
    OB.location = b; spin(OB, (1, .3, .1), .3 + (f * .16 if (s2 and (b - REST).length > .05) else 0) + (.18 * clamp(f - 1127, 0, 19) if s3 else 0)); vis(SHB, False)
    glide(f, CAM, 0, 9)
if __name__ == "__main__": run2(anim)
