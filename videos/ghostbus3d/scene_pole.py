# Frames 872-960: the man from the bus company brings a stop, and only a stop: sets the pole down, looks for the road and the bus, shrugs.
import os
from stopset import *; from gkit import _em, _hull
S = Set(); [vis(o, False) for o in S.web]; BM = busman(); AN = nurse("na", 0); GS = [Goose("g0", .95), Goose("g1", .52, "#ffe27a"), Goose("g2", .52, "#ffe27a")]; DU = [ell_(f"du{i}", (.055,) * 3, O_, gm("dust", "#fff0d8"), .008) for i in range(9)]; KICKS += [(919, .5)]
def anim(f):
    S.leaves(f); sunat(-46, 34); p = path([(-3.05, .10), (-2.2, .16), (-1.24, .31)], 864, 906, f); yaw = lerp(p[2], 90, ss((f - 896) / 9)); X = p[0]; Y = p[1]; bk = ss((f - 921) / 9); X -= .17 * bk
    # the pole: carried upright before him, wobbling, set down with a thump at 919
    c = 1 - ss((f - 905) / 11); fw = V((math.sin(D2(yaw)), -math.cos(D2(yaw)), 0)); hop = .10 * bump(f, 911, 8); base = V((X, Y, .13 + .025 * math.sin(p[3] / .48 * math.tau * 2))) + fw * .315 + V((-fw.y, fw.x, 0)) * .21; tgt = V((XS, YS, 0)); dn = clamp((f - 911) / 8) ** 2; pos = base.lerp(V((XS, YS, .13)), 1 - c); pos.z = lerp(pos.z + hop, 0, dn) if f > 905 else pos.z
    if f >= 919: pos = tgt.copy()
    wob = (.050 * math.sin(f * .33) + .03) * c + .045 * math.exp(-max(0, f - 919) / 5) * math.sin((f - 919) * 1.5) * (f >= 919); S.stop.r.location = pos; S.stop.r.rotation_euler = (.02 * math.sin(f * .41) * c, wob, 0); pw = lambda h: pos + Matrix.Rotation(wob, 3, "Y") @ V((0, 0, h))
    # hands on it until it stands; dusts them off, shades his eyes, shrugs
    BM.at(X, Y, yaw); rel = ss((f - 922) / 6); gr = .13 * ss((f - 906) / 10); L, R = V(BM.loc(pw(.80 + gr) + V((-.025, .035, 0)))), V(BM.loc(pw(.62 + gr) + V((-.025, -.035, 0)))); nL, nR = V((.24, -.03, .54)), V((-.24, -.03, .54)); L, R = L.lerp(nL, rel), R.lerp(nR, rel); yw = lerp(yaw, 8, ss((f - 922) / 9))
    if f > 921: wL, wR = BM.loc, None
    sh = ss((f - 930) / 6) * (1 - ss((f - 942) / 4)); R = R.lerp(V((-.23, -.30, 1.30)), sh); g = ss((f - 944) / 4) * (1 - ss((f - 960) / 8)); L, R = L.lerp(V((.37, -.16, .80)), g), R.lerp(V((-.37, -.16, .80)), g)
    ex = "ck_strain" if f < 884 else "tm_pant" if f < 900 else "ck_strain" if f < 919 else "grin" if f < 929 else "pt_huh" if f < 944 else "confused" if f < 953 else "smile"
    walk(BM, f, X, Y, yw, p[3], p[4], .24, expr=ex, armL=tuple(L), armR=tuple(R), look=(0 if f < 929 else 1 if f < 937 else -1 if f < 943 else 0), head_yaw=(-.55 * (1 - ss((f - 919) / 6))) + key(f, (928, 0.), (932, .60), (937, .60), (941, -.55), (945, -.1), (950, .10)), head_nod=.06 * math.sin(f * .3) * c + .10 * bump(f, 920, 6), head_tilt=.05 * math.sin(f * .2) + .14 * g, squash=1 - .06 * bump(f, 920, 5) + .02 * math.sin(f * .17))
    # Anna shows the place, is delighted, looks for the bus too
    b = 1 - ss((f - 906) / 7); cl = ss((f - 918) / 4) * (1 - ss((f - 930) / 6)); q = .045 * math.sin(f * 1.1); L, R = V((.24, -.05, .55)), V((-.24, -.05, .55)); R = R.lerp(V((-.36, -.20, .80 + .10 * math.sin(f * .45))), b); L, R = L.lerp(V((.035 + abs(q), -.27, .84)), cl), R.lerp(V((-.035 - abs(q), -.27, .84)), cl); g2 = ss((f - 947) / 5) * (1 - ss((f - 962) / 8)); L, R = L.lerp(V((.35, -.16, .80)), g2), R.lerp(V((-.35, -.16, .80)), g2)
    AN.at(-.30, -.02, -14, 0); AN.pose(f, "bs_want" if f < 903 else "pt_ooh" if f < 919 else "dl_joy" if f < 932 else "pt_huh" if f < 947 else "dl_wink", armL=tuple(L), armR=tuple(R), look=-1 if f < 919 else (1 if 933 <= f < 943 else 0), head_yaw=key(f, (872, -.55), (918, -.45), (926, -.15), (933, .40), (942, .40), (948, -.12)), head_tilt=.06 * math.sin(f * .13) - .10 * g2, bob=.030 * abs(math.sin(f * .5)) * cl, squash=1 + .02 * math.sin(f * .15)); AN.dress(sway=(.010 * math.sin(f * .3), 0))
    for i, o in enumerate(DU): u = (f - 919) / 15; a = math.pi * (i + .5) / 9; show(o, (.55, 1.2, .8, 1.35, .7)[i % 5] * math.sin(math.pi * clamp(u) ** .6) if 0 < u < 1 else 0); o.location = (XS + (.17 + .32 * eo(clamp(u), 2)) * math.cos(a), YS - (.14 + .22 * eo(clamp(u), 2)) * math.sin(a), .05 + (.05 + .07 * (i % 3)) * u)
    for i, g_ in enumerate(GS): q = (0, .46, .78)[i]; g_.pose(f, X + .17 * bk - .74 - q, .0 - .05 * (i % 2) - .10 * ss((f - 880) / 30), 90 - 30 * ss((f - 922 - 4 * i) / 10), .10 * bump(f, 921, 5), p[4], p[3] / (.95, .52, .52)[i] * .5, hop=.05 * bump(f, 921 + i, 4))
    glide(f, PATH, 0, 9, V(gpos(f, PATH)[3:6]))
PATH = [(872, (-2.05, -3.55, 1.50), (-2.15, .2, 1.22), 49), (890, (-1.62, -3.55, 1.48), (-1.66, .2, 1.24), 50), (908, (-1.02, -3.60, 1.44), (-1.00, .3, 1.22), 50), (926, (-.78, -3.35, 1.38), (-.84, .3, 1.18), 50), (945, (-.74, -3.15, 1.36), (-.79, .3, 1.14), 50), (961, (-.68, -3.00, 1.36), (-.75, .3, 1.12), 50)]
if __name__ == "__main__": go(anim)
