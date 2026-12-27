# The winner. 934-1085 "And the orange ones WON. They spread all over the world, and everybody forgot the rest."
# One long truck to the right: podium, turning globe, bench under a rain cloud. 934 and 1086 are cuts.
import os; os.environ["BLIGHT"] = "podium"
from ckit import *; from ckit import _em, _hull, _cyl, _solid
WON, SPR, FORG, REST = 967, 992, 1051, 1076; GX, GY, GZ, GR_ = 3.85, 1.3, 2.02, 1.16; BX = 8.2
sky_("podium", ((0, "#fff0c0"), (.30, "#d4f0ff"), (.46, "#8accff"), (.70, "#3a98f2"), (1, "#2076e4")), ((.42, .44, 1.0), (.55, .50, .9), (.66, .40, 1.1), (.80, .48, 1.0), (.30, .52, 1.1), (.48, .62, .7)), w=150)
GR = grassmat("cr_pg", "#5cc068", ("#6ace74", "#50b05c", "#78da80", "#48a656")); o = T.box("gr", (90, 60, .1), (4, 22, -.05), GR, c="noline"); T.uv_box(o, 2.0)
H1 = tn("cr_h3", "#ffffff", tex=tex("cr_h3", (1024, 1024), lambda d, S: grass(d, S, "#7ed060", ("#8adc6c", "#70c054")))); H2 = tn("cr_h2", "#ffffff", tex=tex("cr_h2", (1024, 1024), lambda d, S: grass(d, S, "#4aa878", ("#56b684", "#419a6e"))))
mound_("hl0", -8, 30, 13, 6, 4.0, H1, ol=.05); mound_("hl1", 7, 33, 14, 6, 4.8, H2, ol=.05); mound_("hl2", 19, 29, 12, 6, 4.2, H1, ol=.05); PTH = mk("pth", "#ffe0a0", shade=(.72, .62, .72)); o = T.box("path", (60, 2.6, .1), (5, .2, -.036), tn("cr_path", "#ffffff", tex=tex("cr_path", (768, 768), lambda d, S: soilpaint(d, S, "#ffdc9a", "#f4c880", "#ffeab8"))), c="noline"); T.uv_box(o, 1.4)
TM = [T.toon("cr_ptr%d" % i, "#ffffff", tex=leafpaint("cr_ptr%d" % i, c), shadow=(.48, .52, .76)) for i, c in enumerate(("#4fb858", "#86cc48", "#38a070"))]
for i, (x, y, h) in enumerate(((-3.6, 8.5, 3.3), (-1.5, 9.6, 3.0), (1.6, 9.0, 3.4), (7.2, 8.2, 3.1), (10.8, 8.6, 3.5), (13.2, 8.0, 3.0), (8.9, 10., 3.6))): q = puffball(f"tr{i}", [(0, 0, h * .60, h * .22), (.30, 0, h * .50, h * .16), (-.32, 0, h * .50, h * .17), (.04, 0, h * .80, h * .15)], TM[i % 3], .024, .8, 18); q.location = (x, y, 0); ir(f"trt{i}", (x, y, -.05), (x, y, h * .45), .10, mk("trk", "#8a5a3a"), .014)
for i in range(16): x = -4.6 + 1.24 * i; q = puffball(f"hd{i}", [(0, 0, .26, .40), (.34, .02, .22, .34), (-.34, 0, .22, .34)], TM[(i * 2) % 3], .018, .8, 16); q.location = (x, 5.2, 0)
# strings of little flags between poles
WHP = mk("wpo", "#fffaf0", shade=(.74, .72, .90)); FLC = [mk("fl" + c[1:], c) for c in ("#ff8a1f", "#ffd23f", "#ff5f7a", "#4fc0f0", "#fff6e0")]
for j, (a, b) in enumerate(((-2.7, 0.), (0., 2.7))):
    P0_, P1_ = V((a, 2.5, 3.35)), V((b, 2.5, 3.35)); cv = [P0_.lerp(P1_, t / 16) - V((0, 0, .34 * 4 * t / 16 * (1 - t / 16))) for t in range(17)]; tubeobj(f"st{j}", cv, .012, INKT, 0)
    for t in range(1, 16, 2): c = cv[t]; q = prism_(f"fg{j}{t}", [(-.13, .0), (.13, .0), (0, -.28)], .02, FLC[(t // 2 + j) % 5]); q.location = c + V((0, -.02, .0)); _hull(q, .009, taper=0)
for i, x in enumerate((-2.7, 0., 2.7)): ir(f"po{i}", (x, 2.5, -.05), (x, 2.5, 3.5), .045, WHP, .012); q = T.ell(f"pk{i}", (.09,) * 3, (x, 2.5, 3.55), GOLD, c="noline", seg=18, rings=12); _hull(q, .010, taper=0)
# ---------------- podium
def num(k): return tex(f"cr_n{k}", (400, 300), lambda d, S: (d.rectangle((0, 0, *S), fill="#fff3d0"), word(d, S, str(k), "#ff7a1f", .95)))
PM = mk("pod", "#3f7ff0", shade=(.52, .52, .78), gloss=.2); PMT = mk("podt", "#fff3d0", shade=(.76, .72, .88))
for k, x, h, w in ((1, 0, .74, .72), (2, -.73, .50, .74), (3, .73, .36, .74)): block_ = ib(f"pd{k}", w - .02, .76, h, (x, 0, h / 2), PM, .02, .012); ib(f"pt{k}", w + .02 if k == 1 else w - .02, .82, .06, (x, 0, h), PMT, .015, .010); pic(f"pn{k}", num(k), .40 if k == 1 else .34, .30 if k == 1 else .25, (x, -.40, h * .52), toon_=True, d=.03)
# ---------------- the globe
CO = [[(-168, 66), (-140, 70), (-95, 72), (-80, 64), (-62, 58), (-56, 50), (-70, 43), (-80, 30), (-82, 26), (-97, 26), (-97, 18), (-86, 14), (-80, 8), (-92, 14), (-106, 21), (-118, 33), (-125, 46), (-135, 58), (-155, 58)], [(-80, 8), (-62, 10), (-50, 0), (-35, -7), (-40, -22), (-55, -34), (-65, -45), (-70, -54), (-74, -48), (-71, -20), (-81, -5)], [(-52, 60), (-24, 70), (-20, 80), (-55, 82), (-70, 77)], [(-17, 15), (-10, 32), (10, 37), (32, 31), (43, 12), (51, 11), (40, -10), (34, -25), (20, -35), (13, -18), (9, 3), (-8, 5)], [(-9, 38), (0, 44), (-2, 49), (8, 54), (12, 56), (6, 60), (15, 69), (30, 70), (60, 69), (100, 77), (140, 73), (178, 68), (162, 60), (142, 54), (135, 44), (122, 40), (121, 30), (108, 21), (108, 11), (103, 2), (98, 14), (90, 22), (80, 9), (72, 20), (58, 25), (56, 17), (44, 13), (35, 30), (36, 37), (27, 38), (18, 41), (12, 45), (4, 43), (-4, 37)], [(114, -22), (130, -12), (142, -11), (153, -26), (148, -38), (135, -34), (116, -34)], [(-6, 50), (1, 52), (-3, 58), (-6, 56)], [(131, 32), (141, 36), (144, 44), (139, 38)], [(96, 4), (105, -6), (115, -8), (118, 4), (108, 2)], [(44, -16), (50, -16), (46, -25)], [(-180, -90), (180, -90), (180, -72), (90, -66), (0, -70), (-60, -64), (-120, -74), (-180, -72)]]
def world(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#3aa0f0"); R = random.Random(5); [d.arc((x, y, x + 60, y + 26), 200, 340, fill="#6abef8", width=7) for x, y in [(R.uniform(0, w), R.uniform(h * .1, h * .85)) for _ in range(90)]]
    for i, p in enumerate(CO): q = [((a + 180) / 360 * w, (90 - b) / 180 * h) for a, b in p]; c = "#f4fbff" if i in (2, 10) else "#7ad658"; d.polygon(q, fill=c); d.line(q + q[:2], fill="#2a5a4a", width=11, joint="curve")
GB = _em("gb"); bm = T.bm_sphere(1, 64, 40); uvl = bm.loops.layers.uv.new()
for fc in bm.faces:
    c = fc.calc_center_median(); a0 = math.atan2(c.x, -c.y)
    for lp in fc.loops: p = lp.vert.co; a = math.atan2(p.x, -p.y) if abs(p.z) < .9999 else a0; a += TAU * round((a0 - a) / TAU); lp[uvl].uv = (a / TAU + .5, .5 + math.asin(max(-1, min(1, p.z))) / math.pi)
o = T.mesh_obj("gbs", bm, tn("cr_world", "#ffffff", tex=tex("cr_world", (2048, 1024), world)), "noline"); o.parent = GB; _hull(o, .016, taper=0); GS = _em("gs"); GS.location = (GX, GY, 0); BRS = mk("gbr", "#ffb52e", shade=(.72, .52, .56), gloss=.6)
A(GS, lathe("gs0", [(0, -.02), (.62, -.02), (.62, .06), (.50, .12), (.16, .22), (.10, .40), (.10, .62), (0, .62)], mk("gsw", "#9a5236", shade=(.58, .46, .68), gloss=.3), "noline", 48), .012); TILT = .30
def onarc(a, r): return V((r * math.sin(a), 0, GZ + r * math.cos(a)))
tubeobj("gs1", [onarc(TILT + math.pi * t / 24, GR_ + .15) for t in range(25)], .040, BRS, .011, GS, 12)
for a in (TILT, TILT + math.pi): q = T.ell(f"gs2{a:.1f}", (.075,) * 3, onarc(a, GR_ + .13), BRS, c="noline", seg=18, rings=12); A(GS, q, .010); hrod(f"gs3{a:.1f}", V((GX, GY, 0)) + onarc(a, GR_ - .02), V((GX, GY, 0)) + onarc(a, GR_ + .13), .022, BRS, .008)
R = random.Random(12); GP = []
for i in range(46):
    z = 1 - 2 * (i + .5) / 46; a = i * 2.39996
    if abs(z) > .86: continue
    q = V((math.sqrt(1 - z * z) * math.sin(a), -math.sqrt(1 - z * z) * math.cos(a), z)); e = plant(f"gp{i}", "o", GB, .5); GP.append((e, q, i))
# ---------------- the bench in the rain
WB = mk("bnw", "#8a6a9a", shade=(.56, .50, .74)); IRB = mk("bni", "#4a4a74", shade=(.6, .56, .8), gloss=.4)
for j, y in enumerate((-.24, -.08, .08)): ib(f"bs{j}", 1.86, .135, .045, (BX, y, .46), WB, .012, .009)
for j, z in enumerate((.66, .82)): ib(f"bb{j}", 1.86, .045, .12, (BX, .245, z), WB, .012, .009)
for s in (-1, 1): tubeobj(f"bl{s}", [V((BX + s * .78, -.22, -.03)), V((BX + s * .78, -.22, .42)), V((BX + s * .78, .18, .42)), V((BX + s * .78, .285, .90))], .026, IRB, .009); tubeobj(f"bm{s}", [V((BX + s * .78, .18, .42)), V((BX + s * .78, .24, -.03))], .026, IRB, .009)
RCX = [BX - .56, BX, BX + .56]; CLO = puffball("rcl", [(0, 0, 0, .40), (.46, .04, -.06, .33), (-.46, 0, -.05, .34), (.86, 0, -.12, .23), (-.86, 0, -.12, .24), (.22, -.06, .20, .30), (-.24, 0, .18, .28)], mk("rcl", "#8a8fb4", shade=(.66, .64, .84)), .020, 1., 22); CLO.location = (BX, .05, 2.36)
WAT = mk("pud", "#6ab4e8", shade=(.7, .7, .9), gloss=.7)
for i, (x, y, a, b) in enumerate(((BX - .5, -.62, .34, .12), (BX + .62, -.56, .28, .10), (BX + .1, -.86, .22, .08))): q = lathe(f"pu{i}", [(0, 0), (1, 0), (.96, .022), (0, .022)], WAT, "noline", 48); q.location = (x, y, .012); q.scale = (a, b, 1); q.visible_shadow = False
DM = T.flat("rdrop", "#3f8ae0"); DRO = []; R = random.Random(9)
for i in range(54):
    x = BX + R.uniform(-1.05, 1.05); y = R.choice((R.uniform(-.70, -.42), R.uniform(.42, .80), R.uniform(-.05, .15))); o = T.ell(f"rd{i}", (.0075, .0075, .055), (0, 0, -9), DM, c="noline", seg=8, rings=8); o.visible_shadow = False; top = .025
    if y < -.3 and min(abs(x - c) for c in RCX) < .21: x = BX + R.choice((-.84, -.28, .28, .84)) + R.uniform(-.06, .06)      # never in front of a face
    if -.1 < y < .3:
        near = min(abs(x - c) for c in RCX); top = 1.38 if near < .20 else 1.25 if near < .30 else None
    if top is None: y = .55; top = .025
    DRO.append((o, x, y, top, R.uniform(0, 1), R.uniform(12, 15)))
SPH = [torus(f"rs{i}", .05, .006, (0, 0, -9), (0, 0, 0), WHTF, c="noline", seg=20, rs=6) for i in range(len(DRO))]; [setattr(o, "visible_shadow", False) for o in SPH]
finish_uv()
GB.rotation_mode = "QUATERNION"      # set once: changing the mode later would overwrite the rotation
# ---------------- cast
HR = Car("hr", "o", 12); RB = Rabbit("rb"); FG = Frog("fg"); lth("bkt", [(0, 0), (.20, 0), (.25, .24), (.27, .25), (.27, .28), (.235, .28), (.20, .10), (0, .10)], mk("bkt", "#ff5f7a", gloss=.4), (.73, 0, .39), .010, None, 40); lth("bkw", [(0, 0), (.228, 0), (.228, .02), (0, .02)], WAT, (.73, 0, .60), 0, None, 40)
TR = [Car(n, c, s) for n, c, s in (("ty", "y", 21), ("tp", "p", 3), ("tw", "w", 40))]; S1, S2 = stars(9, "wa"), stars(6, "wb"); CF = confetti("cf", 80, 7)
CUP = _em("cup"); A(CUP, lathe("cu0", [(0, 0), (.085, 0), (.085, .03), (.03, .05), (.022, .11), (.06, .14), (.105, .20), (.120, .30), (.108, .30), (.09, .22), (0, .17)], GOLD, "noline", 36, smooth=True), .009); [tubeobj(f"cu{s}", [V((s * .105, 0, .27)), V((s * .175, 0, .27)), V((s * .165, 0, .19)), V((s * .080, 0, .165))], .011, GOLD, .006, CUP) for s in (-1, 1)]; q = star("cus", "#ff8a1f"); q.scale = (.045,) * 3; q.location = (0, -.122, .235); q.parent = CUP
KS = [(932, (-.55, -4.8, 1.30), (-.05, 0, 1.18), 43), (950, (-.20, -4.75, 1.46), (0, 0, 1.24), 43), (968, (-.04, -4.6, 1.54), (0, 0, 1.30), 43), (980, (.04, -4.6, 1.56), (.08, 0, 1.32), 43), (996, (3.35, -4.4, 1.95), (3.65, 1.0, 1.95), 43), (1029, (4.2, -4.5, 1.95), (4.05, 1.0, 1.92), 43), (1044, (BX - .15, -4.35, 1.62), (BX - .05, 0, 1.16), 43), (1062, (BX, -4.15, 1.52), (BX, 0, 1.12), 43), (1087, (BX + .03, -3.85, 1.42), (BX, 0, 1.06), 43)]
KICKS += [(WON + 1, 1.0)]
def anim(f):
    C.ARM_L = .27; [show(o, 0) for o in (*S1, *S2)]
    # ---- the winner climbs the last step and lifts the cup
    if f < 1012:
        u = fade(f, 936, 944); hp_ = hop(f, 936, .22, 8); w_ = fade(f, WON - 5, WON); x = lerp(-.73, 0, u); z = lerp(.53, .77, u) + hp_ + .03 * abs(math.sin(f * .42)) * (f > WON + 6) + hop(f, WON - 1, .14, 11); k_ = .72; lo = V((x, -.27, z + .10)); hi = V((x + .50, -.10, z + .80 + .03 * math.sin(f * .4))); c = way(w_, (0, lo), (.45, (x + .34, -.24, z + .34)), (1, hi)); CUP.location = c; CUP.rotation_euler = (0, .18 * w_ + .08 * math.sin(f * .4) * w_, 0); st = V((0, 0, .075))
        HR.pose(f, x, 0, 0, pick(f, "gr_awe", (944, "smug"), (956, "ip_sly"), (WON - 1, "laugh"), (WON + 12, "dl_joy")), z=z, k=k_, sq=1 - .12 * bump(f, 935, 3) - .12 * bump(f, 946, 3) + .08 * bump(f, WON + 2, 4) - .12 * bump(f, WON + 11, 3), aL=c + st + V((.028 * (1 - w_), -.02, 0)), aR=(c + st + V((-.028, -.02, 0))) if w_ < .02 else (c + st + V((-.028, -.02, 0))).lerp(V((x - .33, -.12, z + .30)), min(1, w_ * 2)).lerp(V((x - .33, -.05, z + .72 + .04 * math.sin(f * .5))), max(0, 2 * w_ - 1)), tilt=.05 * math.sin(f * .2), lag=.2 * bump(f, WON + 11, 5), look=0)
        CUP.location = c.lerp(HR.hand("L") + V((0, .02, 0)) - Matrix.Rotation(CUP.rotation_euler.y, 3, "Y") @ V((0, 0, .085)), min(1, w_ * 1.6))          # the fist keeps the stem
        ch = fade(f, WON - 1, WON + 3); jr = .10 * abs(math.sin((f - WON) * .33)) * ch; pw = .06 * math.sin(f * .7); stp = fade(f, 940, 947); RB.pose(f, lerp(-1.45, -.72, stp), .02, 30 * (1 - ch) + 8, .53 * (1 if stp > .5 else stp * 2) + jr + hop(f, 939, .16, 9), .74, hy=.30 * (1 - ch), ears=lerp(.85, 1., ch), eyes=lerp(1, 1.18, ch), px=.6 * (1 - ch), pz=.4 * (1 - ch), paws=((.10 + .06 * ch, -.17, .32 + (.22 + pw) * ch), (-.10 - .06 * ch, -.17, .32 + (.22 - pw) * ch)))
        FG.root.location = (.73, 0, .60 + .05 * abs(math.sin((f - WON) * .33 + 1)) * ch); FG.root.scale = (.92,) * 3; FG.set(f, .30 - .35 * ch + .5 * (f % 47 in (0, 1, 2)), -.9 * (1 - ch), .7 * bump(f, WON + 14, 6) + .6 * bump(f, 952, 6)); halo(S1, f, WON, (.10, .30, 1.55), .55, .95, .115, 20)
    for i, (o, a, b, c) in enumerate(CF):
        t = f - WON - 1 - 9 * c; z = 3.05 - .026 * max(0, t) - .06 * math.sin(max(0, t) * .1 + i); o.location = (-1.5 + 3.2 * a + .07 * math.sin(max(0, t) * .13 + i), .60 + .8 * b if i % 4 else -.75 - .5 * b, max(z, .02 + .002 * (i % 5))); mv = z > .04; o.rotation_euler = (t * .21 * mv + i, t * .16 * mv, i); show(o, 1.1 if t > 0 and f < 1010 else 0)
    # ---- the world turns, orange carrots pop out of it everywhere
    GB.location = (GX, GY, GZ); sp = 1.35 - (f - 990) * .048; GB.rotation_quaternion = Quaternion((0, 1, 0), TILT) @ Quaternion((0, 0, 1), sp); GB.scale = (GR_,) * 3
    for e, q, i in GP:
        t0 = SPR + 1 + (i * 7 % 46) * .74; t = f - t0; g = fade(f, t0, t0 + 5) + .22 * bump(f, t0 + 6, 3.5) - .10 * bump(f, t0 + 11, 4); put(e, q * lerp(.80, 1.34, min(1, max(0, g))), q, .62 * max(0, g)); leaves(e).rotation_euler = (0, .10 * math.sin(f * .3 + i), 0)
    # ---- the others sit in the rain
    CLO.location = (BX + .03 * math.sin(f * .05), .05, 2.36 + .025 * math.sin(f * .08)); CLO.scale = (1 + .015 * math.sin(f * .2), 1, 1 - .015 * math.sin(f * .2))
    for (o, x, y, top, ph, T_), r_ in zip(DRO, SPH):
        t = (f / T_ + ph) % 1; z = lerp(2.22, top, min(1, t * 1.18)); o.location = (x, y, z + .05); show(o, 1 if t * 1.18 < 1 else 0); u = clamp((t * 1.18 - 1) / .18); r_.location = (x, y, top + .012); s = (.4 + 1.1 * u) * (t * 1.18 >= 1) * (top < .1); r_.scale = (s, s * .6, s * (1 - u) + 1e-4)
    for i, (c, x) in enumerate(zip(TR, RCX)):
        d = fade(f, 1036, 1046); wv = fade(f, 1052, 1056) * (1 - fade(f, 1064, 1070)) * (i == 1); sg = bump(f, 1074 + 3 * i, 7); sw = .05 * math.sin(f * .16 + i * 2); ex = (pick(f, "worried", (1048, "bs_beg"), (1072, "tn_down")), pick(f, "tn_down", (1050, "tn_glad"), (1064, "worried"), (REST, "bs_beg")), pick(f, "bored", (1056, "ck_strain"), (1062, "worried"), (REST, "bored")))[i]; sn = bump(f, 1060, 3) * (i == 2)
        aL = (.30, -.07, .24); aR = (-.30, -.07, .24)
        if i == 1: aR = V(aR).lerp(V((-.34 - .07 * math.sin(f * .55), -.12, .90)), wv); aR = tuple(aR)
        if i == 0: aL, aR = (.075, -.30, .33), (-.075, -.30, .33)
        c.pose(f, x, -.06, (12, 0, -12)[i], ex, z=.488, k=.76, leg=.022, legs=((.085, -.21, -.06 + .035 * math.sin(f * .16 + i)), (-.085, -.21, -.06 - .035 * math.sin(f * .16 + i))), aL=aL, aR=aR, droop=.42 * (1 - .5 * wv), tilt=(.05, 0, -.05)[i] + .4 * sw * .5, nod=.03 + .06 * sg + .14 * sn, sq=1 - .05 * sg + .05 * bump(f, 1055, 4) * (i == 1) - .06 * sn, look=0, flutter=.6)
    camk(f, KS, 9, V((clamp((f - 981) / 14) * 3.8 + clamp((f - 1030) / 14) * 4.4, lerp(0, 1., bump(f, 1012, 20)), 1.2)))
run2(anim)
