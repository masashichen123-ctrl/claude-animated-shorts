# Paris, a street of 1838. 428-636 "But he opened a fancy bakery anyway. And Paris went CRAZY. Warm bread. Shiny windows. Little moons."
# 428 begins in the white cloud of flour (scene_road ends in it), 636 ends close on a golden roll on a fork (scene_copy begins on the brass of a spyglass).
import os; os.environ["BLIGHT"] = "opening"
from crkit import *; from crkit import _em, _hull, _cyl
CUT, FANCY, CRAZY, SHINE, MOONS, BITE = 441, 452, 512, 581, 612, 619; YF = 2.0; W0, W1, Z0, Z1 = -1.75, .50, .66, 1.72; DX = 1.30
floor("cob", -14, 9, -8, 14, tn("cob", "#ffffff", tex=tex("cr_cob", (1024, 1024), cobble)), 2.4); ib("kerb", 23, 1.3, .07, (-2.5, YF - .62, .0), STONE2, .02, .010)
# the bakery: open ground floor with a real shop window, town house above
RED4 = mk("bkred", "#d8304a", shade=(.60, .42, .66), gloss=.35); holewall("sf", -2.15, .72, 1.88, YF, (W0, W1, Z0, Z1), RED4, th=.14); ib("sf1", .30, .14, 1.90, (.84, YF + .07, .94), RED4, .01, .010); ib("sf2", .36, .14, 1.90, (1.96, YF + .07, .94), RED4, .01, .010); ib("sf3", 1.2, .14, .24, (1.30, YF + .07, 1.78), RED4, .01, .010); frame3("sfw", W0, W1, Z0, Z1, YF - .02, GOLD, 0, 0, .06)
[ib(f"sfp{i}", .60, .04, .34, (-1.43 + .72 * i, YF - .015, .33), mk("bkred2", "#b81e40", shade=(.6, .42, .66)), .02, .008) for i in range(4)]
house_ = paris("bk", -.02, YF + .02, 0, 4.36, 3, 0, None, None, 2, lit=.5, up=True)
paris("n0", -4.0, YF + .10, 0, 3.4, 3, 1, 2, ("#3f7fe8", "#fff4dc"), 5); paris("n1", -7.4, YF, 0, 3.3, 2, 3, 1, None, 6); paris("n2", -10.8, YF + .1, 0, 3.4, 3, 4, 3, ("#ffb52e", "#fff4dc"), 7); paris("n3", 4.0, YF + .1, 0, 3.4, 3, 5, 4, None, 8); paris("n4", -13.4, -1.5, 90, 4.0, 3, 1, 1, None, 9)
# room behind the window
BACKM = T.flat("cr_shopbk", "#ffcf6a", 1.); q = box("rmb", 4.3, .05, 2.0, (-.02, YF + 1.35, .95), BACKM, 0); q.visible_shadow = False; FLR = mk("shfl", "#d8925a"); box("rmf", 4.2, 1.35, .05, (-.02, YF + .72, .02), FLR, 0); [box(f"rms{s}", .05, 1.35, 1.95, (-.02 + s * 2.1, YF + .72, .95), T.flat("cr_shopsd", "#e8a04a", 1.), 0) for s in (-1, 1)]
for j, z in enumerate((1.02, 1.42)):
    ib(f"rsh{j}", 2.6, .24, .045, (-.75, YF + 1.18, z), WOODK, .01, .007)
    for i in range(7): x = -1.85 + .37 * i; (loaf(f"rl{j}{i}", .30, .075, (x, YF + 1.17, z + .022), None, 78) if (i + j) % 3 else rbread(f"rb{j}{i}", .115, (x, YF + 1.17, z + .022)))
ib("dsp", 2.35, .62, .05, (-.62, YF + .50, .70), WOODL, .01, .008); ib("dsp2", 2.35, .30, .22, (-.62, YF + .72, .80), WOODL, .01, .008); KS = []
for i in range(7): o = kip(f"da{i}", .255, "kip"); o.location = (-1.50 + .29 * i, YF + .37, .728); o.rotation_euler = (0, 0, .10 * math.sin(i * 2.1)); KS.append((o, i))
for i in range(6): o = kip(f"db{i}", .255, "kip"); o.location = (-1.36 + .29 * i, YF + .72, .914); o.rotation_euler = (0, 0, .10 * math.sin(i * 1.7 + 1)); KS.append((o, i + .5))
WS = [Wisp(f"ws{i}", "#ffffff", .55) for i in range(6)]
# glint that runs over the pane: two slanted bars, cut to the window
GLN = [Dyn(f"gl{i}", 4, [(0, 1, 2, 3)], T.flat("cr_glint", "#ffffff", 1., .34), False) for i in range(3)]; [setattr(q.o, "visible_shadow", False) for q in GLN]
# door that opens inwards, awning that rolls out, sign that drops
DR = _em("dr"); DR.location = (DX - .43, YF + .06, 0); ib("dra", .84, .05, 1.64, (.42, 0, .84), RED4, .01, .009, DR); ib("drg", .58, .062, .78, (.42, 0, 1.14), T.flat("cr_drg", "#ffe08a", 1.), .01, .007, DR); ib("drl", .035, .075, .78, (.42, 0, 1.14), GOLD, .005, .004, DR); A(DR, T.ell("drk", (.030,) * 3, (.75, -.05, .80), GOLD, c="noline", seg=14, rings=8), .005); q = box("drb", 1.0, .03, 1.75, (DX, YF + .95, .87), T.flat("cr_shopbk2", "#ffdf8a", 1.), 0); q.visible_shadow = False
AW = _em("aw"); AW.location = (-.62, YF - .06, 1.98); a = awn_mesh("awa", 2.80, .85, .30, ("#ffc62e", "#fff4dc"), n=10); a.parent = AW; ib("awr", 2.86, .13, .13, (-.62, YF - .06, 2.0), GOLD, .04, .008)
SG, SGG = moonsign("sg"); SG.location = (1.98, YF - .02, 2.42); LP = [lamppost(f"lp{i}", x, .30 + YF - 1.5, .95) for i, x in enumerate((2.75, -5.6, -9.2))]
POST = [lth(f"po{s}", [(0, 0), (.16, 0), (.15, .04), (.035, .06), (.030, .92), (.05, .94), (.055, .99), (0, 1.03)], GOLD, (.55 + s * 1.18, .72, 0), .008) for s in (-1, 1)]; RBM = mk("ribb", "#ff3b5a", shade=(.62, .42, .64), gloss=.3); RB = [Band(f"rb_{s}", 26, .085, RBM) for s in (-1, 1)]
BW = _em("bow"); [A(BW, T.ell(f"bwl{s}", (.115, .035, .075), (s * .105, 0, .02), RBM, c="noline", seg=22, rings=12), .008) for s in (-1, 1)]; A(BW, T.ell("bwk", (.040, .045, .045), O_, RBM, c="noline", seg=16, rings=10), .007)
SC = _em("sc"); SC.rotation_mode = "QUATERNION"; SCB = []
for s in (-1, 1): e = _em(f"sc{s}"); e.parent = SC; e.location = (0, 0, .15); grid_obj(f"scb{s}", [[V((s * .020 * (1 - u), s * -.006 - .003, .24 * u - .02)), V((-s * .012 * (1 - u), s * -.006 - .003, .24 * u - .02)), V((-s * .012 * (1 - u), s * -.006 + .003, .24 * u - .02)), V((s * .020 * (1 - u), s * -.006 + .003, .24 * u - .02))] for u in np.linspace(0, .97, 6)], SILV, True, .0045, e, smooth=False); ir(f"sch{s}", (0, 0, -.01), (-s * .035, 0, -.11), .010, GOLD, .004, e); A(e, torus(f"scr{s}", .036, .0095, (-s * .045, 0, -.150), X90, GOLD, c="noline", seg=22, rs=8), .004); SCB.append((s, e))
finish_uv()
Z = zang(); shako(Z.ch); BG = Bang("bg", 13, 5); ST = stars(9, "st"); CF = confetti("cf", 54, 4); SM = [Wisp(f"sm{i}", "#fff0b8", .85, 40) for i in range(3)]
Q = [madame(0, "q0"), madame(1, "q1"), monsieur(0, "q2"), folk(5, "q3"), madame(2, "q4"), monsieur(1, "q5"), folk(3, "q6"), monsieur(2, "q7"), madame(3, "q8"), folk(1, "q9"), monsieur(3, "q10"), folk(6, "q11")]
FK = [fork("fk0", 1.05), fork("fk1", 1.05)]; FM = [kip(f"fm{i}", .20, "kip", False) for i in range(2)]; FB = [bitten(f"fb{i}", .20) for i in range(2)]; CR = [crumb(f"cr{i}", i, .016) for i in range(16)]
SLOT = [(.55 - .60 * i - .03 * (i % 3), .55 + .05 * math.sin(i * 2.3)) for i in range(12)]; GO = [Go([(x - 5.2 - .12 * i, y - .15), (x, y)], 474 + .5 * i, 508 + 1.0 * i, .34, .10) for i, (x, y) in enumerate(SLOT)]; ZG = Go([(.55, 1.12), (.98, 1.42), (DX, 1.66)], 466, 490, .30, .2)
KC = [(427, (.42, -.9, 1.52), (.52, 1.1, 1.38), 40), (434, (.40, -1.6, 1.52), (.52, 1.1, 1.36), 42), (446, (.34, -2.7, 1.56), (.40, 1.5, 1.36), 46), (464, (.20, -3.5, 1.72), (.10, 1.8, 1.62), 48), (484, (1.3, -3.3, 1.85), (-.30, 1.5, 1.42), 47), (504, (3.3, -2.55, 1.98), (-1.35, 1.0, 1.10), 45), (528, (3.55, -2.0, 1.90), (-1.35, 1.0, 1.06), 44), (541, (2.55, -.10, 1.62), (-.75, 1.6, 1.04), 46), (549, (1.45, 1.00, 1.36), (-.70, 2.1, .96), 49), (557, (.45, 1.12, 1.20), (-.52, 2.4, .90), 52), (574, (-.62, 1.00, 1.16), (-.74, 2.45, .94), 53), (589, (-.40, .80, 1.20), (-.30, 2.3, 1.00), 51), (603, (1.02, -1.30, 1.34), (1.24, 1.6, 1.14), 45), (616, (1.30, -1.85, 1.30), (1.31, 1.5, 1.14), 45), (628, (1.34, -1.60, 1.26), (1.34, 1.4, 1.12), 43), (636, (1.534, .30, 1.000), (1.579, .96, .970), 3.2), (637, (1.534, .32, 1.000), (1.579, .96, .970), 3.0)]
KICKS += [(CUT, .35), (FANCY + 3, .3), (CRAZY + 1, .7), (BITE, .25)]
def anim(f):
    C.ARM_L = .27; [show(q, 0) for q in ST]
    # white cloud drifts apart
    BG.set(f + 7 if f < 446 else -99, 428, (.45, .35, 1.36), .85, 17, .66)
    # shop wakes up: light, awning, door, sign
    w = ss((f - FANCY) / 6); mixl = lambda a, b: mixcol(a, b, w); setem(BACKM, mixl("#8a5a86", "#ffcf6a")); setem(bpy.data.materials["cr_shopsd"], mixl("#6a4070", "#e8a04a")); setem(bpy.data.materials["cr_shopbk2"], mixl("#8a5a86", "#ffdf8a")); setem(bpy.data.materials["cr_drg"], mixl("#a87a98", "#ffe08a"))
    u = spring((f - FANCY + 1) / 18, 7, 4.5); AW.scale = (1, max(.08, u), max(.12, u)); DR.rotation_euler = (0, 0, 1.45 * ss((f - 462) / 14)); t = f - 456; dp = 1 - ss(t / 8); SG.location = (1.98, YF - .02, 2.42 + 2.6 * dp); SGG.rotation_euler = (0, .32 * math.exp(-max(0, t - 6) / 16) * math.sin((t - 6) * .30) * (t > 6) + .035 * math.sin(f * .07), 0)
    burst(ST, f, 464, (1.98, YF - .55, 2.0), .35, .75, .06, 14)
    # ribbon (its right post stays out of the picture once the camera has gone through to the window)
    [on(q, f < 560) for q in (POST[1], RB[1].a.o, RB[1].b.o)]
    c = V((.55, .72, .80)); s = max(0, f - CUT)
    for q, sd in zip(RB, (-1, 1)):
        a = V((.55 + sd * 1.18, .72, .86))
        if s == 0: pts = [a.lerp(c, i / 14) - V((0, 0, .06 * math.sin(math.pi * i / 14))) for i in range(15)]
        else:
            g = min(1.52, .0105 * s * s) + .06 * math.exp(-s / 9) * math.sin(s * .5) * (s > 11); L = 1.18; pts = []
            for i in range(15): r_ = L * i / 14; an = g * (1 - .25 * i / 14 * math.sin(min(1, s / 8) * math.pi)); z = .86 - r_ * math.sin(an) ; x = r_ * math.cos(an) + .035 * math.sin(i * .9 + s * .2) * min(1, s / 10) * (1 if z < .8 else .3); zz = max(.035 + .010 * (i % 3), z); pts.append(V((a.x - sd * x - sd * max(0, .035 - z) * .55, .72 - .05 * min(1, s / 12) - .10 * max(0, .035 - z), zz)))
        q.set(pts)
    if s == 0: BW.scale = (.82,) * 3; BW.location = c + V((0, -.03, .0)); BW.rotation_euler = O_
    else: t_ = min(s, 22); z = .80 + .055 * t_ - .0072 * t_ * t_; z2 = max(.095, z); BW.location = (.55 - .016 * t_, .69 - .020 * t_, z2); BW.rotation_euler = (.0, .16 * min(t_, 19.6) * 0 + .22 * math.sin(t_ * .4) * (z > .1), 0)
    # Zang cuts, bows, goes to his door
    cu = ss((f - 432) / 7); aw_ = ss((f - CUT - 3) / 7); hnd = V((.22, .80, .72)).lerp(V((.27, .78, .79)), cu)
    if f < 466:
        joy = ss((f - 449) / 6) * (1 - ss((f - 461) / 5)); aR = hnd.lerp(V((.30, 1.02, .58)), aw_); aL = V((.80, .98, .62)).lerp(V((.94, 1.02, 1.42)), joy)
        Z.at(.55, 1.12, 0).pose(f, pick(f, "smile", (436, "ip_sly"), (CUT, "tn_glad"), (450, "dl_joy")), armL=aL, armR=aR, lean=.12 * cu * (1 - aw_), look=0, bob=.03 * abs(math.sin((f - 450) * .4)) * joy)
    elif f < 546:
        hop = .07 * abs(math.sin((f - CRAZY) * .33)) * ss((f - CRAZY) / 4) * (1 - ss((f - 540) / 6)); j = ss((f - CRAZY + 3) / 6)
        kw = dict(expr=pick(f, "happy", (492, "tn_awe"), (CRAZY - 4, "hh_star")), look=-1 if f < CRAZY else 0, head_yaw=-.35 * ss((f - 490) / 7))
        if f > 491: kw.update(armL=(lerp(.18, .36, j), -.12, lerp(.53, 1.12, j)), armR=(lerp(-.18, -.36, j), -.12, lerp(.53, 1.12, j)))
        ZG.go(Z, f, 0, -10, z=.035 * ss((f - 474) / 8) + hop, **kw)
    else: Z.at(DX + .01, 1.70, 0, .035).pose(f, pick(f, "smug", (BITE + 2, "dl_joy")), armL=(.21, -.12, .62), armR=(-.21, -.12, .62), bob=.008 * math.sin(f * .2))
    bpy.context.view_layer.update(); h = Z.ch.hand_world("R"); hold(SC, h, V((.98 * (1 - aw_) + .1, -.22 * (1 - aw_) - .10, .12 - 1.0 * aw_)), (0, 0, 1) if aw_ < .5 else (0, 0, 1)); on(SC, f < 500)
    for sd, e in SCB: e.rotation_euler = (0, sd * lerp(.42, .03, ss((f - CUT + 4) / 4)) * (1 if f < CUT + 2 else 1), 0)
    for i, (o, a, b, c_) in enumerate(CF):
        t = f - CUT - 10 - 6 * a; an = TAU * i / 54 * 7; fly(o, t, (.55 + .9 * math.cos(an), 1.0 + .4 * math.sin(an), 1.9 + .5 * b), (.016 * math.cos(an), .006 * math.sin(an), .05 + .03 * c_), .0036, .04 + .003 * (i % 7), (.2 + .2 * a, .3 * b, .25), 1., 62, (0, 0, an)) if f < 520 else show(o, 0)
    # the queue
    for i, (a, g) in enumerate(zip(Q, GO)):
        if f < 470: a.hide(); continue
        if i < 2 and f >= 560: continue
        j = ss((f - CRAZY + 2 - .7 * i) / 5); n = f * .30 + i * 1.7; sn = ss((f - 526 - i) / 8); x, y = SLOT[i]; back = -2.2 if i >= 2 and f >= 560 else 0; ex = ("dl_joy", "bs_drool", "hh_star", "bs_want", "tn_glad", "laugh")[i % 6]
        hop = .06 * abs(math.sin(n)) * j * (1 - .6 * sn); kw = dict(expr=pick(f, "happy", (492 + i, "bs_want"), (CRAZY + i // 2, ex), (532 + i, "happy" if i % 2 else "bs_drool")), head_nod=-.16 * sn, lean=.10 * sn + .04 * math.sin(n) * j)
        if f > g.f1 + 1: up = j * (1 - .8 * sn) * (.6 + .4 * (i % 2)); kw.update(armL=(.20 + .12 * up, -.10, .56 + .55 * up + .05 * math.sin(n * 2) * up), armR=(-.20 - .12 * up, -.10, .56 + .55 * up - .05 * math.sin(n * 2) * up))
        g.go(a, f, 90, 62 - 6 * (i % 3), z=hop, **kw)
        if back: a.hide()
    # smell drifts out of the door over their heads
    sm = ss((f - 516) / 12) * (1 - ss((f - 548) / 8))
    for k, q in enumerate(SM):
        P_ = []
        for i in range(30): v = i / 29; x = lerp(.75, -4.6, v); P_.append(V((x, lerp(1.65, .55, min(1, v * 3)) + .05 * k, 1.60 + .13 * k + .11 * math.sin(v * 13 - f * .22 + k * 1.3) + .15 * math.sin(math.pi * v))))
        n = max(2, int(2 + 28 * ss((f - 514 - 2 * k) / 16))); q.set(P_[:n], .075 * sm, sm > .03)
    # window display: steam, glint
    for i, q in enumerate(WS): steam([q], f + 13 * i, (-1.42 + .32 * i, YF + (.36 if i % 2 else .66), .86 + (0 if i % 2 else .16)), .40, .030, .06, ss((f - 470) / 10))
    for o, i in KS: o.location.z = (.728 if o.name[1] == "a" else .914) + .05 * bump(f, 557 + 2 * i, 5)
    for i, q in enumerate(GLN):
        x0 = lerp(W0 - .9, W1 + .3, clamp((f - SHINE + 14) / 30)) + (0, .20, .30)[i]; w_ = (.13, .05, .035)[i]; sl = .40; lim = lambda x: clamp(x, W0 + .03, W1 - .03); q.set([(lim(x0), YF - .005 - .002 * i, Z0 + .03), (lim(x0 + w_), YF - .005 - .002 * i, Z0 + .03), (lim(x0 + w_ + sl), YF - .005 - .002 * i, Z1 - .03), (lim(x0 + sl), YF - .005 - .002 * i, Z1 - .03)]); on(q.o, SHINE - 14 < f < SHINE + 16)
    burst(ST, f, SHINE + 3, (-.05, YF - .10, 1.42), .10, .34, .05, 13) if f > 560 else None
    # two ladies with moons on forks
    for i in (0, 1):
        o, fm, fb = FK[i], FM[i], FB[i]; bt = BITE + 3 * i; vis = f >= 560; on(o, vis); on(fm, vis and f < bt); on(fb, vis and f >= bt)
        if not vis: continue
        sd = (-1, 1)[i]; x = DX + sd * .50; m = ss((f - bt + 9) / 7) * (1 - ss((f - bt - 2) / 6)); z = 1.035; hs = "R" if i == 1 else "L"; sg = 1 if hs == "L" else -1
        hw = V((x + sg * lerp(.255, .150, m), 1.28 - .29, lerp(.65, .80, m) + .010 * math.sin(f * .13 + i))); a = Q[i]; arms = {("armL" if hs == "L" else "armR"): hw, ("armR" if hs == "L" else "armL"): (-sg * .21, -.10, .56)}
        a.at(x, 1.28, sd * -4, .035).pose(f, pick(f, "bs_want", (bt - 9, "bs_gape"), (bt, "cc_munch"), (bt + 13, "dl_joy")), look=0 if i else 0, head_nod=.05 * m, head_tilt=.05 * math.sin(f * .1 + i * 2), **arms); bpy.context.view_layer.update(); h = a.ch.hand_world(hs); d = V((-sg * .10 * m - sg * .02, -.05, 1)).normalized(); hold(o, h, d); tip = h + d * .305
        st_ = ss((f - bt) / 6)      # the half that is left settles down onto the tines
        for q in (fm, fb): q.location = tip + V((-sg * .034 * st_, -.012, .012 - .030 * st_)); q.rotation_euler = (0, 0 if sg < 0 else 0, 0 if sg < 0 else math.pi)
        for k in range(8): t = f - bt; an = k * 2.1 + i; fly(CR[8 * i + k], t, tuple(tip + V((-sg * .05, -.03, 0))), (.010 * math.cos(an), -.006 - .004 * (k % 2), .020 + .006 * (k % 3)), .0035, .05, (.3, .5, .2), 1., 40)
    if f < 560: [show(q, 0) for q in CR]
    camk(f, KC, 9 if f < 484 else 7 if f < 630 else 14, V((.55, .8, 1.3)) if f < 474 else V((-.6, .6, 1.2)) if f < 546 else V((-.6, YF + .4, .9)) if f < 596 else V((1.1, 1.2, 1.2)))
run2(anim)
