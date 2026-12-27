# The road to Paris about 1838. 247-427 "Then, around 1838, an Austrian named August Zang came to Paris. He was a soldier, not a baker."
# 247 begins close on the honey-coloured horse (scene_vienna ends on a golden roll), 427 ends inside a white cloud of flour (scene_bakery begins in it).
import os; os.environ["BLIGHT"] = "road"
from crkit import *; from crkit import _em, _hull, _cyl
STOP, SAB, SOLD, PINF, BOOM_, SNEEZE = 362, 379, 389, 402, 413, 424; X0, X1 = -13.2, 4.6
# way of the coach: steady trot, brakes over the last 30 frames
_v = np.array([1. if f < STOP - 30 else 1 - ss((f - STOP + 30) / 30) for f in range(240, 440)]); _s = np.concatenate([[0], np.cumsum(_v)]); _s = (_s - _s[7]) / (_s[-1] - _s[7]) * (X1 - X0) + X0
def cx(f): return float(np.interp(f, range(240, 441), _s))
# ---------------- country on the left, Paris on the right (from x = 1 on)
GRS = mk("meadow", "#86cf52", shade=(.56, .66, .78))
o = T.box("gr", (34, 26, .1), (-16.0, 6, -.07), GRS, c="noline"); ROAD = mk("road", "#f0cf94", shade=(.72, .58, .72)); o = T.box("rd", (32, 3.0, .06), (-15.0, 0, -.034), ROAD, c="noline")
[ib(f"rut{i}{s}", 1.3, .06, .008, (-19 + 2.1 * i + .4 * s, -.03 + s * .52, .002), mk("rut", "#d8b078", shade=(.7, .56, .7)), 0, 0) for i in range(10) for s in (-1, 1)]
floor("cob", .9, 20, -7, 12, tn("cob", "#ffffff", tex=tex("cr_cob", (1024, 1024), cobble)), 2.4)
hill3("h0", 4.2, .75, -32, 2, "#6cc04e", .6, 5.); hill3("h1", 9., 1.9, -36, 6, "#4fae58", 2.0, 6.); hill3("h2", 16, 3.6, -44, 14, "#5aa88a", 3.6, 8.); hill3("h3", 28, 6.2, -60, 30, "#7fb0d0", 1.2, 9., ol=.04)
def field(n, x, y, w, d, c1, c2, yaw):
    e = _em(n); e.location = (x, y, 0); e.rotation_euler = (0, 0, D2(yaw)); m = [mk("fd" + c[1:], c, shade=(.70, .60, .70)) for c in (c1, c2)]
    for i in range(6): ib(f"{n}{i}", w / 6 + .01, d, .16 + .10 * (i % 2), (-w / 2 + w * (i + .5) / 6, 0, .05), m[i % 2], .05, .010, e)
field("f0", -15.4, 3.3, 3.4, 1.7, "#ffd24a", "#f0b83a", 4); field("f1", -8.2, 3.5, 3.0, 1.6, "#ffb0c8", "#ff8fb0", -4); field("f2", -3.4, 3.3, 2.8, 1.5, "#ffd24a", "#f0b83a", 3)
for i, (x, y, k, c) in enumerate(((-17.3, 2.3, 1., "#4fb85a"), (-12.3, 2.5, 1.12, "#6cc45a"), (-10.4, 5.2, 1.3, "#4fb85a"), (-5.9, 2.4, 1.0, "#4fb85a"), (-1.6, 2.2, 1.1, "#6cc45a"), (-13.6, 5.6, 1.2, "#6cc45a"), (-6.6, 6.0, 1.3, "#4fb85a"), (-.4, 4.0, 1.25, "#4fb85a"), (-2.9, 6.6, 1.2, "#6cc45a"))): tree3(f"t{i}", x, y, k, c)
for i, x in enumerate((-19.2, -17.0, -14.2, -11.2, -9.2, -7.2, -4.6, -.6)): puffball(f"bu{i}", [(0, 0, .10, .19), (.18, .02, .07, .14), (-.17, 0, .07, .13)], T.toon("cr_tree4fb85a", "#4fb85a", shadow=(.50, .60, .80), ao=False, grad=.4), .012).location = (x, 1.85 + .1 * (i % 3), 0)
for i, x in enumerate((-15.5, -12.0, -8.8, -5.2, -2.2)): lth(f"ms{i}", [(0, -.05), (.12, -.05), (.12, .22), (.07, .31), (0, .33)], STONE2, (x, 1.62, 0), .009)
CL = [cloudc(f"c{i}", p, k) for i, (p, k) in enumerate((((-26, 60, 22), 4.6), ((-12, 62, 27), 4.0), ((3, 60, 19), 4.4), ((15, 62, 25), 4.2), ((-40, 60, 18), 4.)))]
# city gate and the houses of old Paris
for s in (-1, 1): ib(f"gt{s}", .85, .85, 3.3, (1.35, 2.15 if s > 0 else -5.6, 1.6), STONE, .02, .014); ib(f"gu{s}", 1.05, 1.05, .20, (1.35, 2.15 if s > 0 else -5.6, 3.32), STONE2, .02, .012); lth(f"gv{s}", [(0, 0), (.10, 0), (.12, .06), (.26, .20), (.30, .36), (.20, .54), (0, .60)], STONE, (1.35, 2.15 if s > 0 else -5.6, 3.42), .012)
for i, (w, fl, pal, sh, aw) in enumerate(((3.0, 2, 1, 1, None), (3.3, 3, 0, 3, ("#ffb52e", "#fff4dc")), (3.1, 2, 4, 2, ("#e8324a", "#fff4dc")), (3.3, 3, 3, 4, None), (3.0, 2, 5, 0, ("#3f7fe8", "#fff4dc")))): paris(f"P{i}", 3.45 + 3.2 * i, 2.7 + (.0, .25)[i % 2], 0, w, fl, pal, sh, aw, i + 20)
lamppost("lp", 6.35, 1.65, .92); lamppost("lp2", 11.6, 1.7, .92)
# ---------------- the coach: open, blue and gold
CO = _em("co"); CB = _em("cb"); CB.parent = CO; BLU3 = mk("cobl", "#2f66d8", shade=(.56, .50, .78), gloss=.55); RED3 = mk("cord", "#e8404a", shade=(.6, .44, .66))
prof = [(-1.02, .98), (-.92, .66), (-.62, .50), (.36, .50), (.52, .64), (.52, .92), (.40, 1.00), (-.30, .96), (-.80, 1.08)]; o = prism("cbd", prof, -.47, .47, BLU3); A(CB, o, .012); [A(CB, tubeobj(f"cbt{s}", [V((x, s * .475, z)) for x, z in (prof[4:] + prof[:1])], .020, GOLD, 0), .006) for s in (-1, 1)]
ib("sea", .62, .82, .10, (.80, 0, 1.10), RED3, .03, .010, CB); ib("seb", .50, .74, .30, (.80, 0, .90), BLU3, .02, .010, CB); ib("fot", .46, .80, .05, (1.12, 0, .63), BLU3, .01, .009, CB); ib("rack", .66, .84, .06, (-1.28, 0, .72), WOODD, .01, .009, CB)
ib("trk", .44, .60, .34, (-1.28, .06, .92), mk("trunk", "#b8622e", shade=(.6, .46, .64)), .03, .010, CB); [ib(f"trs{x}", .05, .62, .36, (-1.28 + x * .13, .06, .92), GOLD, .01, .005, CB) for x in (-1, 1)]
o = prism('cup', [(-.78, 1.055), (-.30, .935), (.36, .975), (.36, 1.012), (-.30, .985), (-.78, 1.105)], -.39, .39, RED3); A(CB, o, .008); SK = sack("sck", (-.47, -.20, 1.0), .62, CB); [ir(f"shf{s}", (1.05, s * .28, .66), (2.95, s * .27, .95), .026, WOODD, .007, CO) for s in (-1, 1)]; ib("axl", .07, 1.12, .07, (-.62, 0, .50), IRON, .01, .007, CO); ib("axf", .07, 1.12, .07, (.90, 0, .38), IRON, .01, .007, CO)
grab("trafficlight/scene_london.py", "sm", "par"); import crkit as _K; _K.grab("trafficlight/scene_london.py", "sm", "par")
WH = [(_K.wheel(f"w{i}{s}", r, CO, (x, s * .57, r), "#ffc22e", 12 if r > .4 else 10)) for i, (x, r) in enumerate(((-.62, .50), (.90, .38))) for s in (-1, 1)]
HO = Nag("ho", CO, "#f0a040", "#7a3f2a"); HO.r.location = (2.20, 0, 0)
RN = [Tube(f"rn{s}", 12, .008, INKT, .001, 6) for s in (-1, 1)]
finish_uv()
Z = zang(); SHK = shako(Z.ch);  DV = Act(Char("dv", shirt="#2fa88a", hair="#d87a2a", hair_style="none", moustache=True), 11); top_hat(DV.ch, "#5a3a2a", "#ffc23a"); kerch(DV.ch, "#ff6a4a"); SW = sword("sw"); RP = pin("rp", 1.35); FLZ = Floured([Z.ch.root, RP]); ST = stars(7, "st"); BG = Bang("bg", 13); PF = puffs("du", 8, "#ffeccb"); PC = puffs("pc", 4, "#fffaf2")
W1 = madame(0, "w1"); W2 = monsieur(1, "w2"); CHK = Act(Char("chk", shirt="#ffc62e", hair="#7a3f22", scale=.80), 7)
KC = [(246, (2.55, -1.20, 1.10), (2.42, 0, 1.0), 13), (249, (2.60, -1.45, 1.13), (2.42, 0, 1.0), 20), (264, (6.3, -4.1, 1.66), (1.55, 0, 1.24), 47), (290, (4.9, -4.9, 1.84), (.85, .1, 1.42), 47), (312, (1.75, -3.7, 1.86), (.02, .1, 1.72), 45), (336, (.0, -3.6, 1.84), (-.26, .1, 1.76), 45), (360, (-.42, -3.75, 1.78), (-.33, .1, 1.76), 45), (388, (-.24, -3.15, 1.84), (-.31, .1, 1.86), 45), (404, (-.26, -3.05, 1.82), (-.30, .1, 1.76), 45), (418, (-.30, -2.95, 1.78), (-.24, .1, 1.72), 45), (424, (-.12, -2.65, 1.76), (-.08, .05, 1.72), 44), (427, (-.10, -2.35, 1.76), (-.08, .05, 1.74), 42), (428, (-.10, -2.3, 1.76), (-.08, .05, 1.74), 42)]
KICKS += [(STOP - 3, .35), (SOLD, .3), (BOOM_, 1.)]
def anim(f):
    C.ARM_L = .27; x = cx(f); d = x - X0; m = clamp((cx(f + 1) - cx(f - 1)) / 2 / .150); [show(q, 0) for q in ST]; nopuff(PF, PC); bob = .016 * math.sin(d * 5.2) * m; br = bump(f, STOP - 6, 14) * .05 - .03 * bump(f, STOP + 6, 8)
    CO.location = (x, 0, 0); CB.location = (0, 0, bob); CB.rotation_euler = (0, .010 * math.sin(d * 3.1) * m + br, 0)
    for w, r in WH: w.rotation_euler = (0, d / r, 0)
    HO.pose(f, d, m * .92, .10 * bump(f, STOP - 2, 10), .10 * math.sin(f * .10) * (1 - m)); HO.look(-.6 if f < 290 or f > 372 else .1, .1 * math.sin(f * .07), pick(f, .30, (BOOM_, 0.), (BOOM_ + 9, .2)))
    for i, c in enumerate(CL): c.location.x = (-26, -12, 3, 15, -40)[i] + .01 * f
    # driver
    dz = V((x + .76, 0, .66 + bob)); DV.at(dz.x, 0, 62, dz.z).pose(f, pick(f, "happy", (300, "smile"), (STOP + 4, "bs_huh"), (BOOM_, "shock")), legs=SIT, armL=(.12, -.27, .80), armR=(-.12, -.27, .80), head_yaw=-.35 if f < STOP else -.2 - .9 * ss((f - BOOM_) / 5), bob=.010 * math.sin(d * 6) * m, lean=-.10 * bump(f, STOP - 4, 12))
    bpy.context.view_layer.update()
    for q, s in zip(RN, (-1, 1)): a = DV.ch.hand_world("R" if s < 0 else "L"); b = HO.h.matrix_world @ V((.17, s * .12, -.03)); q.set([a.lerp(b, u) - V((0, 0, .12 * 4 * u * (1 - u) * .5)) for u in np.linspace(0, 1, 12)])
    # Zang stands in the coach like a statue
    zx, zy, zz = x - .10, -.02, .56 + bob; W = lambda a, b, c: V((zx + a, zy + b, zz + c)); yaw = lerp(48, 6, ss((f - 296) / 22)); sal = ss((f - 318) / 6) * (1 - ss((f - 342) / 7)); up = ss((f - SAB) / 9); dn = ss((f - 396) / 6); ur = ss((f - SAB - 2.5) / 6); dr = ss((f - 393.5) / 5); pn = ss((f - PINF) / 7); hit = bump(f, BOOM_ - 1, 4)
    rail = W(.45, -.12, .62); chest = V((.15, -.22, .62)); hL = Vector(W(.24, -.24, .60)); hR = W(-.22, -.20, .56)
    aR = hR.lerp(W(-.205, -.235, 1.13), sal).lerp(W(-.36, -.16, 1.02 + .02 * math.sin(f * .5)), up * (1 - dn))
    aL = hL
    slam = ss((f - 409) / 4); pm = W(-.36, -.10 + .30 * (1 - pn), lerp(.10, 1.36, pn) - .26 * slam - .30 * ss((f - BOOM_) / 3)); aR = aR.lerp(pm + V((0, -.03, -.16)), pn) if f > PINF else aR; FLZ.set(1. if f >= BOOM_ + 2 else 0.); sn = ss((f - SNEEZE + 4) / 3.5); sz = f >= SNEEZE
    Z.at(zx, zy, yaw, zz).pose(f, pick(f, "smug", (314, "smile"), (324, "happy"), (344, "tn_awe"), (STOP + 6, "smug"), (SAB + 6, "tn_glad"), (394, "smug"), (BOOM_, "ck_strain"), (BOOM_ + 5, "rm_dead"), (SNEEZE - 2, "pained"), (SNEEZE, "laugh")), armL=aL, armR=aR, lean=.06 * bump(f, STOP - 5, 12) - .10 * sn * (not sz) + .16 * ss((f - SNEEZE) / 2), look=pick(f, 0, (344, 1), (STOP + 2, 0)), head_nod=-.10 * up * (1 - dn) + .05 * bump(f, 334, 8) - .20 * sn * (not sz), head_yaw=.25 * ss((f - 344) / 6) * (1 - ss((f - STOP - 2) / 6)))
    bpy.context.view_layer.update(); h = Z.ch.hand_world("R"); hl = Z.ch.hand_world("L")
    belt = W(-.215, -.175, .50); dd = V((-.10, .05, -1))
    if f <= SAB: hold(SW, belt, dd)
    elif f < 394: hold(SW, belt.lerp(h, ss((f - SAB) / 3)), V((-.45 * math.sin(math.pi * ur) - .10, .05 - .15 * ur - .75 * math.sin(math.pi * ur), lerp(-1, 1, ur))))
    else: hold(SW, h.lerp(belt, ss((f - 398.5) / 3.5)), V((-.45 * math.sin(math.pi * dr) - .10, -.10 + .15 * dr - .75 * math.sin(math.pi * dr), lerp(1, -1, dr))))
    burst(ST, f, SOLD - 1, h + V((-.06, -.04, .66)), .06, .26, .045, 13)
    hold(RP, pm, V((-.10 * (1 - slam), .02, 1.)))          # presents the pin like a rifle, then sets its end down hard, right on the sack
    # flour sack bursts
    show(SK, .62); q = ss((f - BOOM_) / 3); SK.scale = (  .62 * (1 + .22 * q),   .62 * (1 + .22 * q),   .62 * (1 - .62 * q) * (1 + .10 * bump(f, BOOM_ - 1, 3)))
    if f >= BOOM_: BG.set(f, BOOM_ - .5, (x - .34, -.42, zz + .86), .60, 6.5, .50)
    else: BG.set(-99, 0, O_)
    if f >= SNEEZE: BG.set(f, SNEEZE - .6, (x - .10, -.95, zz + 1.02), .55, 40, .34 + .24 * (f - SNEEZE))
    if STOP - 34 < f < STOP + 14 and f >= STOP - 20: puff(PF, f, STOP - 14, (cx(STOP - 14) - .3, -.70, .02), .55, .13, 26, .12)
    # passers-by in Paris
    s = max(0, f - 330); W1.at(3.0, 1.55, 30).pose(f, pick(f, "smile", (350, "ck_awe"), (BOOM_, "shock")), armR=(-.16, -.20, .62), look=1); W2.at(6.55, 1.15, -30).pose(f, pick(f, "bored", (352, "bs_huh"), (SOLD, "ck_awe"), (BOOM_, "shock")), look=-1); CHK.at(5.55, 1.45, -10).pose(f, pick(f, "happy", (SOLD, "dl_joy"), (BOOM_, "bs_gape"), (BOOM_ + 6, "laugh")), armL=(.27, -.1, .62 + .30 * ss((f - 350) / 6)), look=-1, bob=.03 * abs(math.sin(f * .3)) * (344 < f < 376))
    K = [(k_[0], tuple(V(k_[1]) + V((x, 0, 0))), tuple(V(k_[2]) + V((x, 0, 0))), k_[3]) for k_ in KC]; camk(f, K, 8 if f > 262 else 12, V((x + (2.2 if f < 258 else .2), -.3, 1.4)))
run2(anim)
