# The slow torpedo. 823-1094: "See, a torpedo needs time to get there. So you can't aim where the ship IS. You have to aim where it's going to BE. Guess wrong, and you hit nothing. (Except) fish." Opens out of foam, ends in splashes of blue.
import os, sys; os.environ["BLIGHT"] = "zday"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zkit import *; from zkit import _em, _hull, _cyl, _hx
WV = [(.12, 9.0, 62, .050, .6, 1.5), (.07, 4.1, 18, .040, 2.0, 1.4), (.09, 21., 100, .07, 0., 1.3)]
WM, _ = watermat("w", ("#0a78b8", "#12b4d0", "#6cf0e4"), ("#0a78b8", "#12b4d0", "#6cf0e4"), z=(-.24, .30), hz=(50., 150.), haze=("#a8ecf4", "#a8ecf4"), fade=(30., 80.)); S = FSea("sea", WV, WM, r0=60., R=190., n=220, s_=5.2, inkr=(14., 40.)); LY = 17.; SK = .32; SV = .115; SX = lambda f: -4.0 + SV * (f - 934)
HM = pmat("zebra", 4096); SH = Ship("sh", HM, .040); SH.root.scale = (SK,) * 3; BW = BowWave("bw", S); [setattr(o, "parent", SH.root) for o in BW.objs]; SM = Smoke("sm", 18, "#6a6488", life=60)
SB = Sub("sb"); SB.root.location = (0, -4.2, 0); SB.root.rotation_euler = (0, 0, math.pi / 2); [bpy.data.objects.remove(o) for o in list(SB.root.children) if o.name.startswith("sbwi")]; CP = subcap("uc", 6)
TP = [Torpedo("t0"), Torpedo("t1")]; TK = 1.35; V0 = .150; FI = [Fish("fi0", "#ff8a3a"), Fish("fi1", "#ff5f9a"), Fish("fi2", "#8a6cf0")]; RG = [ringm(f"rg{i}", .42, .06, i + 2, 1.1) for i in range(3)]
# ---------------- way of the two torpedoes: straight along the submarine, then to the line of the ship
T0, XT, SX0 = (850, 918), (-4.0, 1.2), (1.25, -1.25)
def way(i, y): u = max(0, (y - .8) / (LY - .8)); return SX0[i] + (XT[i] - SX0[i]) * u ** 1.25
def tyo(i, f):
    t = max(0, f - T0[i]); y = -2.4 + V0 * (t - 6 * (1 - math.exp(-t / 6.))); return y
Y1 = tyo(1, 1066); 
def tpos(i, f):
    y = tyo(i, f)
    if i and f > 1066: y = Y1 + eo((f - 1066) / 12, 1.9) * 1.15                         # slows down and touches the fish softly
    return y
YF = Y1 + 1.15
# ---------------- signs on the water: dots, a cross, a ring
YEL, GRE, REDM = selflit("zdy", "#ffe04a", 1.05), selflit("zdg", "#5cff8a", 1.05), selflit("zdr", "#ff4a4a", 1.05)
def dots(n, P_, m): return [(I(T.ell(f"{n}{i}", (.21, .21, .05), (0, 0, 0), m, c="noline", seg=20, rings=8), .055, e=False), p) for i, p in enumerate(P_)]
D1 = dots("da", [(way(0, y), y) for y in np.arange(3.0, LY - 1.5, 1.05)], YEL); D2_ = dots("db", [(lerp(.0, 6.6, ((y - .8) / (LY - .8)) ** 1.1), y) for y in np.arange(1.6, LY - 2.2, 1.05)], GRE); D3 = dots("dc", [(way(1, y), y) for y in np.arange(13.5, 20.2, .9)], REDM)
XM = _em("xm"); [I(box(f"xm{s}", 3.0, .52, .08, (0, 0, 0 + .03 * (s > 0)), REDM, .02), .07, XM) for s in (-1, 1)]; [setattr(bpy.data.objects[f"xm{s}"], "rotation_euler", (0, 0, s * math.pi / 4)) for s in (-1, 1)]
AR = _em("ar"); I(torus("ar1", 1.95, .13, (0, 0, 0), (0, 0, 0), GRE, c="noline", seg=72, rs=10), .06, AR, False); I(torus("ar2", .55, .11, (0, 0, 0), (0, 0, 0), GRE, c="noline", seg=48, rs=10), .06, AR, False); [I(box(f"at{i}", .85, .20, .10, (1.95 * math.cos(i * math.pi / 2), 1.95 * math.sin(i * math.pi / 2), 0), GRE, .02), .06, AR) for i in range(4)]; [setattr(bpy.data.objects[f"at{i}"], "rotation_euler", (0, 0, i * math.pi / 2)) for i in range(4)]; noshadow(*[o for e in (XM, AR) for o in e.children_recursive], *[o for d in (D1, D2_, D3) for o, _p in d])
# ---------------- bubbles behind the torpedoes
r = random.Random(6); BU = [[(I(T.ell(f"bu{k}{i}", (1, 1, .8), (0, 0, 0), sf("zbub", "#ffffff", gloss=.6), c="noline", seg=16, rings=10), .13, e=False), r.uniform(-.16, .16), r.uniform(.6, 1.2)) for i in range(26)] for k in range(2)]
FG = [FlyGull(f"fg{i}", 1.1) for i in range(3)]; CLM = soft('zcl', '#ffffff', shade=(.74, .80, .98), lo=-.2, hi=1.0); [cloud_(f"c{i}", p, s, i + 1, CLM) for i, (p, s) in enumerate((((-60, 110, 18), 8.), ((-22, 120, 28), 10.), ((22, 115, 17), 8.), ((60, 100, 27), 10.), ((-40, -110, 20), 9.), ((5, -120, 30), 10.), ((45, -110, 18), 9.), ((110, -20, 20), 9.), ((-110, -30, 24), 10.)))]
ST = stars(8, "st", "#ffe04a"); WP = Wipe(); C3 = Cover("cblu", "#12b4d0", "#6cf0e4", seed=8); finish_uv(); tinted((), skip=("char_outline",)); KICKS += [(850, .7), (940, .8), (1003, 1.0), (1078, .7)]
E_ = lambda f, *ks: next((k[1] for k in reversed(ks) if f >= k[0]), ks[0][1]); pop = lambda f, a, n=6: 0 if f <= a else (1.25 * ss((f - a) / (n * .6)) - .25 * ss((f - a - n * .5) / (n * .6)))
def lay(o, x, y, f, k, dz=.09): o.location = (x, y, float(S.h(x, y, f)) + dz); show(o, max(1e-4, k))
def anim(f):
    g = f - 823; sky("#1668e0", "#48aaf6", "#d8f4ff", "#1fb0c8"); AMB.default_value = (1, 1, 1, 1); light((.42, .80, -.60) if not 906 <= f < 1018 else (.34, .86, -.40), 1.); S.D = 0; OFFK.default_value = (0, 0, 0, 1); [show(o, 0) for o in ST]
    sx = SX(f); M = SH.root; M.location = (sx, LY, float(S.h(sx, LY, g)) * .4 - .02); M.rotation_euler = (.014 * math.sin(g * .07), -.012 * math.sin(g * .08 + .6), 0); BW.set(g, 1., .85, U=SV / SK, zf=lambda x, y: 0 * x)
    SB.root.location = (0, -4.2, .05 * math.sin(g * .08) + .4 * float(S.h(0, -4, g))); SB.root.rotation_euler = (.03 * math.sin(g * .07), .012 * math.sin(g * .09), math.pi / 2)
    # ---- torpedoes
    for i, t in enumerate(TP):
        y = tpos(i, f); x = way(i, y); e = .05; dx = (way(i, y + e) - way(i, y)) / e; run = ss((f - T0[i]) / 8) * (1 - ss((f - 1068) / 10) * i); z = float(S.h(x, y, g)) + .10 + .03 * math.sin(g * .13 + i * 2); hd = math.degrees(math.atan2(dx, -1.)); boop = bump(f, 1080, 5) * i
        t.put((x, y - .05 * boop, z), hd + 4 * math.sin(g * .15 + i) * run, 3 * math.sin(g * .11 + i) + 5 * run, TK, spin=f * .75 if run > .5 else (T0[i] + 0) * .75 + 0, roll=5 * math.sin(g * .09 + i * 2))
        if i == 0: lid = key(f, (823, .98), (842, .98), (849, .18), (858, .26), (868, .33), (884, .34), (893, .28), (906, .32)) + .65 * bump(f, 878, 5)
        else: lid = key(f, (823, .97), (910, .97), (919, .3), (1000, .34), (1060, .34), (1070, .2), (1078, .02), (1088, .02), (1092, .35))
        t.act(min(1, lid), (.0, -.1 if i == 0 else .0), 4)
        for j, (o, dxx, kk) in enumerate(BU[i]):
            L_ = 52; c = math.floor((f - j * 2) / L_); b = c * L_ + j * 2; age = f - b; on = b > T0[i] + 3 and (i == 0 or b < 1070)
            if on: yb = tpos(i, b) - .95 * TK; xb = way(i, yb) + dxx * (1 + age * .02); o.location = (xb, yb, float(S.h(xb, yb, g)) + .02)
            show(o, .125 * kk * ss(age / 4) * (1 - ss((age - 26) / 26)) if on else 1e-4)
    # ---- the captain in the hatch
    hx = SB.root.matrix_basis @ SB.hatch; CP.at(hx.x, hx.y, 180 - 0 + (8 * math.sin(f * .07) if f < 1018 else 0)); CP.z = hx.z - .58; w1 = ss((f - 824) / 5) * (1 - ss((f - 838) / 5)); pt = ss((f - 846) / 4) * (1 - ss((f - 862) / 6)); wt = ss((f - 866) / 6); tap = .05 * abs(math.sin(f * .45))
    aL = V((.21, -.12, .62)).lerp(V((.17, -.26, 1.05 + .03 * math.sin(f * .7))), w1).lerp(V((.12, -.46, .92)), pt).lerp(V((.05, -.27, .80)), wt); aR = V((-.21, -.12, .62)).lerp(V((-.05, -.30, .74 + tap)), wt); ex = E_(f, (823, "smug"), (846, "pc2_yell"), (860, "smile"), (868, "bored"), (880, "tm_yawn"), (896, "bored"), (906, "neutral")); hy = .10 * math.sin(f * .1); hn = .12 * wt; ht = .05 * math.sin(f * .13)
    if f >= 1006:                                                                      # eyes shut, turns the finger round and points anywhere
        cv = ss((f - 1008) / 5) * (1 - ss((f - 1029) / 4)); a = lerp(0, 1, ss((f - 1014) / 12)); an = -.3 + 2.0 * math.sin((f - 1018) * .75) * (1 - ss((f - 1018) / 9)) + 1.35 * ss((f - 1021) / 5); aR = V((-.21, -.12, .62)).lerp(V((-.25, -.16, .84)), cv); aL = V((.21, -.12, .62)).lerp(V((.10 + .29 * math.sin(an), -.14 - .30 * math.cos(an), 1.02)), ss((f - 1006) / 6)); ex = E_(f, (1006, "smug"), (1014, "grin"), (1026, "dl_joy"), (1031, "pt_huh")); hy = .10 * math.sin(f * .3) + .35 * ss((f - 1029) / 4); hn = -.14
    CP.pose(f, ex, armL=tuple(aL), armR=tuple(aR), head_yaw=hy, head_nod=hn, head_tilt=ht, lean=.04, nb=True, look=0)
    # ---- signs
    for i, (o, (x, y)) in enumerate(D1): lay(o, x, y, g, pop(f, 912 + i * 1.7) * (1 - ss((tpos(0, f) + 1.7 - y) / .9)))
    lay(XM, XT[0], LY, g, pop(f, 934, 9) * (1 - ss((f - 1000) / 8)), .16); XM.rotation_euler = (0, 0, .10 * math.sin(f * .3) * (1 - ss((f - 950) / 12)))
    for i, (o, (x, y)) in enumerate(D2_): lay(o, x, y, g, pop(f, 964 + i * 1.0) * (1 - ss((f - 1009 - i * .3) / 6)))
    hit = bump(f, 1004, 6); lay(AR, 6.6, LY, g, pop(f, 974, 9) * (1 + .10 * math.sin(f * .45) * (f < 1000) + .22 * hit) * (1 - ss((f - 1010) / 8)), .10); AR.rotation_euler = (0, 0, f * .03)
    for i, (o, (x, y)) in enumerate(D3): lay(o, x, y, g, pop(f, 1036 + i * 1.2) * (1 - ss((tpos(1, f) + 1.6 - y) / .8)))
    # ---- three fish: come up, stare
    for i, (q, r_, (dx, dy, t0)) in enumerate(zip(FI, RG, ((.70, .86, 1060), (0, 1.52, 1056), (1.02, -.12, 1064)))):
        x = way(1, YF) + dx; y = YF + dy; up = eo((f - t0) / 9, 2.4) + .10 * bump(f, t0 + 10, 5); h = float(S.h(x, y, g)); on = f >= t0; tx, ty = way(1, YF), YF - .2; yw = math.degrees(math.atan2(tx - x, -(ty - y))) * 1.; bk = bump(f, 1081, 5) * (i == 1); q.put((x, y + .06 * bk, h - 1.15 * (1 - up) + .02 + .03 * math.sin(f * .15 + i * 2)), yw, 1.15 if on else 1e-4, 5 * math.sin(f * .1 + i), -4 * bk); q.act(lid=(.05 if i != 2 else .30) if f < 1086 or i != 1 else .5 * bump(f, 1089, 4), look=((0, -.35), (0, -.5), (0, -.35))[i], lips=1 + .5 * bump(f, 1081 + 3 * i, 6), flap=.4 + .3 * math.sin(f * .5 + i)); [setattr(o, "hide_render", not on) for o in q.all]; lay(r_, x, y, g, (min(1, max(0, (f - t0) / 5)) * (1 + .08 * math.sin(f * .3))) if on else 1e-4, .02); r_.hide_render = not on
    for i, b in enumerate(FG):
        if f < 906: b.put(V((-7 + 3 * i + .07 * g, -9 - i, 3.2 + .9 * i)), 5, f + i * 9, .9)
        elif f < 1018: b.put(V((-7.5 + 2.2 * i + .11 * (f - 906), 1.5 + 1.9 * i + .03 * (f - 906), 9 + i)), 14, f + i * 9, .9, 6 * math.sin(f * .05 + i))
        else: b.put(V((-4 + 3 * i + .08 * (f - 1036), 27 + 2 * i, 4.4 + i)), 5, f + i * 9, .9)
    bpy.context.view_layer.update(); SM.go(g, lambda b: V((SX(b + 823), LY, 0)) + V(((1 if int(b * 7) % 2 else -1) * .92, 0, 5.75)) * SK, lambda b: V((.03, .012, .035)), .50)
    # ---- camera
    t0, t1 = [V((way(i, tpos(i, f)), tpos(i, f), .15)) for i in (0, 1)]
    if f < 906: cams(f, [(823, 0, 868, (2.15, 2.15, 2.05), (.52, -2.9, .86), 45, (1.95, 2.75, 1.95), (.55, -2.7, .76), 44, 1.0, 8, V((.5, -3.6, 1.2)), .1), (862, 20, 906, t0 + V((1.1, 4.5, 1.65)), t0 + V((-.22, -.2, .42)), 42, t0 + V((.5, 4.0, 1.40)), t0 + V((-.16, -.1, .36)), 42, -1.0, 8, t0, .0)])
    elif f < 1018: cams(f, [(906, 0, 966, (-.9, -3.4, 33.), (-.9, 7.6, 0), 44, (-.5, -3.2, 31.5), (-.5, 7.8, 0), 44, 1.2, 22, V((0, 8, 0)), .1), (956, 24, 1018, (1.6, -3.0, 30.5), (1.6, 8.4, 0), 44, (2.4, -2.0, 28.), (2.4, 9.0, 0), 44, -1.0, 22, V((0, 8, 0)), .1)])
    elif f < 1036: cams(f, [(1018, 0, 1036, (.95, -2.05, 2.30), (.02, -4.3, 1.70), 40, (.75, -2.25, 2.22), (.0, -4.3, 1.72), 39, 1.2, 8, V((0, -4.2, 1.8)), .0)])
    else: cams(f, [(1036, 0, 1064, t1 + V((-4.4, -3.4, 2.5)), t1 + V((3.0, 1.0, .75)), 52, t1 + V((-4.4, -2.6, 2.1)), t1 + V((3.0, 1.3, .7)), 52, 1.0, 9, t1 + V((0, 1, 0)), .0), (1058, 14, 1095, (way(1, YF) - 2.70, YF - .25, 3.25), (way(1, YF) + .22, YF + .62, .30), 48, (way(1, YF) - 2.45, YF - .05, 3.0), (way(1, YF) + .22, YF + .62, .32), 47, -1.0, 8, V((way(1, YF), YF + .6, .5)), .0)])
    S.set(g); WP.set(.5 + .5 * (f - 822) / 8 if f < 830 else 0); C3.set(max(0, (f - 1088.5) / 5.5))
if __name__ == "__main__": air_noshadow(); finish(anim, set(S.objs) | set(BW.objs))
