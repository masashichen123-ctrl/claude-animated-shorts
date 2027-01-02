# The loaded coffin by moonlight. 0-162 "This coffin is LOADED. And not for the guy inside. It's for whoever OPENS it." and 1408-1419 (after JUDGE: the lid jumps up again = frame 0).
# 162 ends in the black mouth of the gun (scene_hall begins on the dark blackboard).
import os; os.environ["BLIGHT"] = "grave"
from yard import *; from yard import _em, _hull, _cyl
HX = (.24, 1.16, -.34, .50, .80); ground("gr", (-16, 16), (-3.2, 12), [HX]); far(0, 1.35, 9.6, 2.7, -2.1); MI = mists(0)
fence("fe", -9, 9, 6.2, 0); bare("t1", -2.9, 4.3, 1.25, 1); bare("t2", 3.1, 5.0, 1.35, 2, -1); bare("t3", -6.4, 6.9, 1.2, 3)
for i, (x, y, w, h, k, yw, tl, m) in enumerate(((-1.55, 1.35, .30, .86, 0, 10, .05, 0), (-.62, 2.55, .26, .74, 2, -6, -.05, 1), (.30, 1.75, .30, .80, 1, 4, .04, 2), (1.75, 1.45, .27, .78, 0, -12, -.09, 3), (1.35, 3.2, .26, .74, 3, 5, .03, 1), (-2.3, 3.0, .26, .72, 1, 8, .07, 3), (2.7, 2.7, .28, .8, 2, -10, .08, 0), (-3.6, 2.2, .30, .84, 0, 14, -.06, 2), (.55, 4.4, .24, .7, 0, 0, -.04, 0), (-1.5, 4.6, .24, .7, 3, 0, .05, 2), (3.7, 4.2, .26, .74, 0, -8, .05, 1), (4.2, 1.8, .28, .8, 1, -14, .06, 2), (-4.6, 4.0, .26, .74, 2, 9, .04, 0))): stone(f"s{i}", x, y, w, h, k, yw, tl, m)
mound("hp", .62, .40, .36, EARTH, 2).location = (1.72, .42, 0); mound("hp2", .40, .30, .20, EARTH2, 4).location = (1.45, -.28, 0)
TG = cm("tuft", "#3f8f9a", shade=(.52, .52, .88)); R_ = random.Random(3); tuft("tf", [(R_.uniform(-3.4, 3.4), y, R_.uniform(.7, 1.2)) for y in (-.95, -.75, -.62, .95, 1.1, 1.3, 1.7, 2.1, 2.5, 2.9, 3.3) for _ in range(4)], TG, .17, 2); tuft("tf2", [(-.52, -1.02, 1.5), (-1.7, -.9, 1.4), (1.35, -.95, 1.5), (.62, -.98, 1.1)], TG, .20, 5)
for i, p in enumerate(((-2.3, 1.75, 0), (2.4, 2.0, 0), (-3.9, 3.1, 0), (1.0, 5.4, 0))): bushp(f"bu{i}", p, (.8, .75, 1., .9)[i], ("#2a7a88", "#33689a")[i % 2])
SH = shovel("sh", 1.); SH.location = (1.52, .30, .62); hold(SH, V((1.60, .36, .66)), V((.16, -.06, 1.)))
CF = Coffin("cf", False); CF.r.location = (-.60, .02, -.02); FT, FF = feet("ft"); GN = Gun("gn", 1.); LN = Lantern("ln", 1.); OW = Owl("ow"); NE = ned(); ST = stars(6, "st"); PF = puffs("pf", 4, "#e8e0ff"); BM = _em("bm")
finish_uv()
LOAD, FEETF, OPENS, DIVE, JMP = 30, 64, 126, 140, 1408
KC = [(-14, (.47, -2.38, .73), (.415, .0, .46), 45), (0, (.445, -2.32, .73), (.41, .0, .465), 45), (30, (.42, -2.18, .74), (.435, .0, .48), 45), (47, (.33, -2.36, .82), (.40, .0, .45), 45), (64, (-1.60, -2.05, .92), (-.70, .0, .36), 45), (80, (-2.62, -.98, .66), (-.98, .06, .36), 45), (99, (-2.66, -.80, .64), (-.96, .06, .37), 45), (112, (-1.30, -2.10, .80), (-.20, .0, .42), 45), (124, (.24, -2.00, .62), (.30, .0, .47), 45), (138, (.17, -1.66, .52), (.17, .0, .435), 45), (150, (.128, -.95, .425), (.128, .0, .425), 44), (159, (.128, -.462, .420), (.128, .1, .420), 44), (163, (.128, -.40, .420), (.128, .1, .420), 44)]
KICKS += [(LOAD, .5), (JMP, .8)]
PV = V((-.075, .02, .400))      # pivot of the gun, inside the head end
def anim(f):
    C.ARM_L = .25; g = f if f < 1000 else f - 1420; end = f > 1000; [show(q, 0) for q in ST]; nopuff(PF); drift(MI, g)
    # ---------------- lid and gun: always a little open, pokes out on LOADED, turns to us on OPENS
    j = ez(f, JMP + .5, JMP + 4) if end else 1.; pop = (.34 * ez(f, JMP - 1.5, JMP + 1) - .222 * ez(f, JMP + 3.5, JMP + 7.5) + .05 * damp(f - JMP - 7.5, 2.5, 1.2) * (f > JMP + 7.5)) if end else .118
    ld = ez(g, LOAD - 1, LOAD + 2); op = ez(g, OPENS - 3, OPENS + 7); wb = .010 * math.sin(g * .35)
    CF.lid(0, pop + .012 * bump(g, LOAD + 1, 5) + .045 * op + .10 * ez(g, OPENS + 2, OPENS + 14)); a = -math.pi / 2 * op - .12 * damp(g - OPENS - 7, 4, .9) * (g > OPENS + 7); slide = -.30 * (1 - j) + .035 * bump(g, LOAD + 1, 6) - .06 * op
    d = V((math.cos(a), math.sin(a), .055 * (1 - op) + .02 * math.sin(g * .11) * (1 - op))); off = V((.205 * op, -.02 * op, .02 * op)); GN.aim(PV + V((0, 0, -.215 * (1 - ez(f, JMP - 1, JMP + 2.5)) if end else 0)) + off + d.normalized() * (slide + .008 * math.sin(g * .5) * (LOAD < g < LOAD + 16)), d); GN.h.rotation_euler = (0, -.75 * ez(g, LOAD - 6, LOAD - 3) * (1 - ez(g, LOAD - 1, LOAD + 1)), 0); mth = GN.mouth()
    camk(g, KC, 9 if g < 140 else 14, V((.35, -.12, .5)) if g < 48 or 112 < g < 128 else V((-.9, -.1, .4)) if g < 112 else mth)
    # ---------------- feet
    FT.location = (-1.285, .02, .200); w = ez(g, 62, 68) * (1 - ez(g, 104, 110))
    for i, q in enumerate(FF): q.rotation_euler = (.30 * math.sin(g * .42 + i * math.pi) * w * (1 if i else -1) * .6 + (.10, -.10)[i], .16 * math.sin(g * .42 + i * 1.6) * w, 0)
    # ---------------- Ned in the hole, nose to nose
    gone = ez(g, OPENS - 2, OPENS + 6); push = bump(g, LOAD + 1.5, 6); bk = .035 * ez(g, LOAD, LOAD + 3) + .10 * gone; q = .004 * math.sin(g * 1.9) * (1 - gone) * (.4 + .6 * ez(g, LOAD, LOAD + 6)); hy = .10 - .25 * gone
    if end: jr = 1 - ez(f, JMP - 1, JMP + 4); bk = -.0; q = q
    NE.at(.545 + bk + q, .05 + .03 * gone, -40 + 32 * gone, -.690 + .012 * push)
    ex = pick(g, "nervous", (LOAD, "pt_scream"), (60, "pt_fear"), (100, "nervous"), (OPENS, "ck_awe"), (OPENS + 8, "happy"), (OPENS + 17, "shock")) if not end else pick(f, "bs_huh", (JMP + 1, "shock"), (JMP + 7, "nervous"))
    lnp = V((.755 + .10 * gone, -.33, .440)); sw = .05 * math.sin(g * .13) + .16 * damp(g - LOAD, 9, .55) * (g > LOAD); hL = V((.43, -.26, .055 + .02 * push)).lerp(V((.86, -.20, .60)), 0)
    look = -1 if g < OPENS - 2 or end else 0
    NE.pose(f, ex, armL=lnp, armR=V((.400, -.30, .045)), look=look, head_yaw=hy - .15 * ld * (1 - gone), head_nod=.06 - .10 * push, head_tilt=.05 * math.sin(g * .05) - .05 * push, nb=True, poles={"L": (.5, .1, -.1), "R": (-.35, -.3, -.3)})
    NE.hat.location = V(HATP) + V((0, 0, .11 * bump(g, LOAD + 4, 6))); NE.hat.rotation_euler = (-.10, -.16 * bump(g, LOAD + 4, 6), 0); bpy.context.view_layer.update(); LN.at(g, NE.ch.hand_world("L"), sw)
    burst(ST, g, LOAD - 1, mth + V((-.20, -.14, .04)), .10, .20, .036, 11)
    OW.pose(g, (-1.55, 1.34, .845), 6, .0 + .9 * ez(g, 118, 126) * 0, (.7 if g < 60 or end else -.2, -.35), 0)
run2(anim)
