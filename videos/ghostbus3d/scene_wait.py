# Frames 961-1337: she has forgotten the day but knows a bus stop: sits, waits, the shadow wanders, a robin, the nurse sits down beside her, coffee; the last picture is the first one again.
import os
from stopset import *; from gkit import _em, _hull
S = Set(); RO = lady(); BG = handbag(); AN = nurse("na", 0); OM = oldman(); CN = cane(); SN, ST_ = snail("sn", .62); SP = Spider(k=1.15); TH = tubeobj("thr", [V((0, 0, 0)), V((0, 0, 1))], .004, T.flat("gb_web", "#fff6ea"), 0); TH.visible_shadow = False; RB = Birdie("rob", .95)
def page(n):
    def fn(d, S_): w, h = S_; d.rectangle((0, 0, w, h), fill="#fffaf0"); d.rectangle((0, 0, w, h * .24), fill="#e8403c"); [d.ellipse((w * x - 18, h * .08, w * x + 18, h * .08 + 36), fill="#fffaf0") for x in (.3, .7)]; d.text((w / 2, h * .62), str(n), font=ImageFont.truetype(FONT, int(h * .56)), fill="#4a3a6a", anchor="mm")
    return tex(f"gb_page{n}", (440, 500), fn)
CLD = [(o, o.location.x) for o in (bpy.data.objects[f"cl{i}"] for i in range(5))]; PG = []
for i, n in enumerate((3, 17, 8, 24, 11, 30, 5, 21, 14, 27)): o = hb(f"pg{i}", .27, .010, .31, O_, gm("alp", "#fff4e0"), .003, .007); picture(f"pgp{i}", page(n), .262, .302, (0, -.008, 0), o, d=.006); PG.append(o)
LX, NX, SY = -.10, .47, YB + .02
def sitbag(k, sw): """bag: 0 hanging from the hands, 1 lying on her lap"""
def anim(f):
    S.leaves(f); t = ss((f - 1122) / 46); sunat(lerp(74, -46, .8 * t + .2 * clamp((f - 1122) / 46)), lerp(24, 31, t) + 22 * math.sin(math.pi * t))
    for i, (o, x0) in enumerate(CLD): o.location.x = x0 - (9 + 2 * (i % 2)) * (1 - t)            # the clouds hurry across the sky with the hours
    # ---- calendar pages blow past behind her, in from the right, out at the left
    for i, o in enumerate(PG):
        u = (f - 953 - 4.2 * i) / 34; y = (1.05, 1.5, 1.10, 1.65, 1.25, 1.35, 1.55, 1.15, 1.45, 1.05)[i]; x = lerp(2.9, -2.7, u); z = (1.75, .75, 1.95, 1.45, 2.15, .95, 1.95, 1.65, .62, 1.80)[i] + .22 * math.sin(u * 7 + i); o.location = (x, y if x < 1.4 else y, z); o.rotation_euler = (.35 * math.sin(f * .13 + i), .5 * math.sin(f * .10 + 2 * i), .55 * math.sin(f * .09 + i)); vis(o, 0 < u < 1)
    # ---- the lady
    a1 = path([(1.45, -.50), (.80, -.46), (.18, -.40)], 953, 988, f); a2 = path([(.18, -.40), (.08, -.12), (LX, .16)], 1052, 1074, f); a3 = path([(LX, .16), (.02, -.12), (.12, -.45)], 1313, 1333, f); sit = ss((f - 1074) / 13) * (1 - ss((f - 1301) / 12))
    if f < 1050: x, y, yaw, d, m = a1; yaw = lerp(max(yaw, -56), 0, ss((f - 980) / 11)) - 34 * ss((f - 1012) / 9) * (1 - ss((f - 1034) / 10))
    elif f < 1200: x, y, yaw, d, m = a2; yaw = lerp(0, yaw, ss((f - 1048) / 7)); yaw = max(yaw if yaw < 180 else yaw - 360, -55); yaw = lerp(yaw, 0, ss((f - 1062) / 11))
    else: x, y, yaw, d, m = a3; yaw = lerp(0, yaw, m * .5) - 6 * ss((f - 1326) / 9)
    y = lerp(y, SY, ss((f - 1074) / 11) * (1 - ss((f - 1303) / 11)))
    ex = ("rm_puzzle" if f < 975 else "bs_huh" if f < 990 else "confused" if f < 1016 else "pt_ooh" if f < 1032 else "gr_awe" if f < 1050 else "smile" if f < 1086 else "bored" if f < 1108 else "worried" if f < 1143 else "pt_ooh" if f < 1156 else "smile" if f < 1168 else "happy" if f < 1192 else "pt_ooh" if f < 1206 else "smile" if f < 1236 else "bs_huh" if f < 1262 else "smile" if f < 1294 else "pt_ooh" if f < 1306 else "bs_want" if f < 1322 else "dl_joy")
    hy = key(f, (961, .30), (975, .30), (984, .05), (996, .30), (1006, -.10), (1016, -.35), (1036, -.15), (1050, .15), (1060, .40), (1072, 0), (1088, 0), (1098, .42), (1112, .42), (1122, -.05), (1138, -.05), (1146, -.50), (1176, -.45), (1186, .10), (1194, .50), (1212, .45), (1218, .55), (1234, .50), (1244, .60), (1264, .45), (1282, .50), (1296, .45), (1308, .35), (1318, .10), (1326, 0))
    hn = key(f, (961, .05), (1008, .05), (1018, -.24), (1040, -.16), (1052, .05), (1090, 0), (1112, .05), (1122, .20), (1138, .20), (1146, .16), (1176, .16), (1186, 0), (1266, 0), (1270, .14), (1275, 0), (1280, .12), (1285, 0), (1300, -.12), (1312, -.05), (1322, -.10), (1337, .0))
    lap = ss((f - 1077) / 9) * (1 - ss((f - 1296) / 7)); bg2 = ss((f - 1290) / 8); LH = V((.045, -.245, .60)).lerp(V((.060, -.36, .705)), lap); RH = V((-.045, -.245, .61)).lerp(V((-.060, -.36, .705)), lap); RH = RH.lerp(V((-.262, -.05, .56)), 1 - ss((f - 1064) / 9))          # until the bag is taken in both hands the free arm hangs beside the coat
    sc = ss((f - 992) / 7) * (1 - ss((f - 1010) / 6)); RH = RH.lerp(V((-.25, -.18, .93 + .012 * math.sin(f * .9))), sc); pt = ss((f - 1024) / 7) * (1 - ss((f - 1046) / 7)); RH = RH.lerp(V((-.42, -.16, 1.02)), pt)
    LH = LH.lerp(V((.255, -.04, .52)), 1 - ss((f - 1064) / 9))
    if f < 1200: b_ = V((0, -.07, .21)) * bump(f, 1080, 8); LH, RH = LH + b_, RH + b_                 # the bag is lifted before the coat folds over the knees
    # hand in hand with Anna: her left hand in Anna's right; the bag goes over to her right hand first
    tk = ss((f - 1299) / 6); sq = 1 + .02 * math.sin(f * .16) - .05 * bump(f, 1325, 4) + .05 * bump(f, 1329, 5)
    if f >= 1296: RH = V((-.060, -.36, .705)).lerp(V((-.40, -.22, .90)), ss((f - 1295) / 8)).lerp(V((-.27, -.04, .54)), ss((f - 1305) / 9))
    HAND = V((lerp(.235, .50, ss((f - 1312) / 20)), lerp(.20, -.33, ss((f - 1309) / 22)), lerp(.70, .66, ss((f - 1309) / 15)))); an = None
    seat = None
    if sit > 0:
        dz0 = (SEAT + .012 - .56 * .94) * sit; RO.at(x, y, yaw, dz0); Lh = LH if f < 1296 else V((.060, -.36, .705)).lerp(V(RO.loc(HAND)), tk); seat = sitat(RO, f, x, y, yaw, SEAT, sit, foot=.30, expr=ex, armL=tuple(Lh), armR=tuple(RH), head_yaw=hy, head_nod=hn, head_tilt=.04 * math.sin(f * .1), lean=.16 * math.sin(math.pi * sit), squash=sq, look=(1 if 1096 < f < 1114 else 1 if 1192 < f < 1206 else 0)); sw = 0
    else:
        RO.at(x, y, yaw); Lh = LH if f < 1296 else V(RO.loc(HAND)); sw = mv(RO, f, x, y, yaw, d, m, expr=ex, armL=tuple(Lh), armR=tuple(RH), head_yaw=hy, head_nod=hn, head_tilt=.05 * math.sin(f * .11) + .10 * bump(f, 1000, 12) - .08 * bump(f, 1330, 9), squash=sq, look=(1 if 968 < f < 980 else -1 if 980 <= f < 992 or 1014 < f < 1034 else 0))
    fold = clamp(sit * 1.15); RO.dress(sway=(sw + .006 * math.sin(f * .13), .03 * m), lean=.05 * m + .16 * math.sin(math.pi * sit), sit=ss(fold) if 0 < fold < 1 else fold, seat=seat, bench=benchof(RO) if y > -.1 else None); RO.dr.vis(not fold > .05)          # the dress would push through the folded coat
    grip = hw(RO, "L") if f < 1296 else hw(RO, "R"); mid = hw(RO, "L").lerp(hw(RO, "R"), .5); k = lap if f < 1296 else 1 - ss((f - 1295) / 8); kk = ss((f - 1066) / 9) if f < 1200 else 1 - ss((f - 1296) / 5); BG.location = grip.lerp(mid, kk) + V((0, 0, .012)) * k; BG.rotation_euler = (1.28 * k, .10 * math.sin(f * .2) * (1 - k), RO.yaw * (1 - k * 0))
    # ---- robin: lands on the bench beside her, looks up, flies off when Anna comes
    P1 = V((-.50, .52, SEAT + .003)); ln, fl = clamp((f - 1127) / 17), clamp((f - 1180) / 15); vis(RB.r, 1127 <= f < 1196)
    if f < 1144: a = V((-1.9, .9, 2.9)); p = a.lerp(P1, eo(ln, 1.8)) + V((0, 0, -.35 * math.sin(math.pi * ln) * (1 - ln))); RB.pose(f, p, 70 * (1 - ss((ln - .8) / .2)) + 30, flap=f * 2.1, nod=.1)
    elif f < 1180: h = sum(max(0, math.sin((f - t0) / 7 * math.pi)) * (t0 <= f < t0 + 7) for t0 in (1151, 1160, 1170)); q = ss((f - 1151) / 7) * .05 + ss((f - 1160) / 7) * .05; RB.pose(f, P1 + V((q, 0, 0)), 34, None, .5 * math.sin((f // 5) * 1.7) * .6, -.18 + .1 * math.sin(f * .3), .05 * h)
    else: RB.pose(f, (P1 + V((.10, 0, 0))).lerp(V((-2.1, .9, 3.1)), fl ** 1.4), -90 * ss(fl * 4) + 34, flap=f * 2.1, nod=-.1)
    # ---- Anna walks up from the gate, sits down beside her, talks; stands up, offers her hand
    b1 = path([(2.5, .10), (1.5, .0), (NX, .14)], 1170, 1198, f); b2 = path([(NX, .14), (.62, -.05), (1.02, -.26)], 1311, 1336, f); si = ss((f - 1198) / 11) * (1 - ss((f - 1283) / 10))
    if f < 1240: X, Y, W_, D_, M_ = b1; W_ = lerp(W_, 0, ss((f - 1190) / 8)); W_ = W_ if W_ < 180 else W_ - 360
    else: X, Y, W_, D_, M_ = b2; W_ = lerp(-42 * ss((f - 1288) / 8), 10, ss((f - 1306) / 10))
    Y = lerp(Y, SY, ss((f - 1198) / 10) * (1 - ss((f - 1284) / 9))); vis(AN.ch.root, f > 1168)
    e2 = "smile" if f < 1212 else "cc_whistle" if f < 1222 else "pt_huh" if f < 1236 else talk(f, "smile", "gr_awe", 1240, 1280, 4) if f < 1281 else "happy" if f < 1292 else talk(f, "bs_want", "happy", 1292, 1326, 4)
    lt = ss((f - 1252) / 6) * (1 - ss((f - 1280) / 6)); wv = ss((f - 1171) / 4) * (1 - ss((f - 1184) / 5)); L, R = V((.17, -.30, .66)), V((-.17, -.30, .66)); nL, nR = V((.24, -.03, .54)), V((-.24, -.03, .54)); L, R = nL.lerp(L, si), nR.lerp(R, si); R = R.lerp(V((-.34, -.14, 1.12 + .05 * math.sin(f * .8))), wv); R = R.lerp(V((-.16, -.33, .90 + .012 * math.sin(f * .7))), lt); L = L.lerp(V((.12, -.33, .97 + .012 * math.sin(f * .7))), lt)
    AN.at(X, Y, W_, (SEAT + .012 - .56) * si); of = ss((f - 1291) / 8); hh = HAND.lerp(V((.30, .05, .74)), 1 - ss((f - 1300) / 6)); R = R.lerp(V(AN.loc(hh)), of)
    kw = dict(expr=e2, armL=tuple(L), armR=tuple(R), look=(-1 if 1200 < f < 1212 or 1292 < f < 1312 else 1 if 1214 < f < 1230 else 0), head_yaw=key(f, (1168, -.5), (1200, -.45), (1211, -.42), (1217, .50), (1230, .50), (1238, -.42), (1262, -.35), (1268, .42), (1276, .42), (1284, -.40), (1296, -.1), (1312, -.4), (1337, -.35)), head_nod=.04 * math.sin(f * .12) + .08 * bump(f, 1296, 8), head_tilt=.05 * math.sin(f * .1) + .08 * lt, squash=1 + .02 * math.sin(f * .15 + 1))
    if si > 0: st = sitat(AN, f, X, Y, W_, SEAT, si, lean=.16 * math.sin(math.pi * si) , **kw); AN.dress(sit=si, seat=st, lean=.16 * math.sin(math.pi * si), bench=benchof(AN))
    else: s2 = mv(AN, f, X, Y, W_, D_, M_, **kw); AN.dress(sway=(s2, .03 * M_), lean=.05 * M_, bench=benchof(AN))
    # ---- the old man comes for the free place and sits as in the first picture
    c1 = path([(-2.75, -.02), (-1.6, .0), (-.55, .16)], 1290, 1321, f); so = ss((f - 1321) / 12); g = f - 1338; vis(OM.ch.root, f > 1288); vis(CN, f > 1288); wo = lerp(c1[2] if c1[2] < 180 else c1[2] - 360, 8, ss((f - 1312) / 9)); xo, yo = lerp(c1[0], -.43, so), lerp(c1[1], SY, ss((f - 1320) / 11)); hw_ = c1[4]
    aL, aR = V((.20, -.20, .60)).lerp(V((.03, -.36, .80)), so), V((-.24, -.05 + .10 * math.sin(c1[3] / .48 * math.tau) * hw_, .54)).lerp(V((-.05, -.35, .80)), so); exo = "smile" if f < 1328 else "bored"; hny = lerp(.0, .16 + .04 * math.sin(g * .09), so)
    if so > 0: sitat(OM, f, xo, yo, wo, SEAT, so, expr=exo, armL=tuple(aL), armR=tuple(aR), head_yaw=.10 * so, head_nod=hny, head_tilt=.03 * math.sin(g * .08), lean=.15 * math.sin(math.pi * so))
    else: walk(OM, f, xo, yo, wo, c1[3], hw_, .24, expr=exo, armL=tuple(aL), armR=tuple(aR), head_yaw=-.35 * (1 - ss((f - 1310) / 8)), head_nod=0)
    CN.location = hw(OM, "L"); CN.location.z = max(.60, CN.location.z)
    # ---- spider and snail: exactly where the first picture has them at the end
    z = 1.76 + .03 * math.sin(g * .12); p = V((XS + .15, YS - .16, z)); SP.pose(g, p, (0, .6 * math.sin(g * .1))); TH.location = p; TH.scale = (1, 1, Stop.ZS - .12 - z); SN.location = (XS - .15 + .0004 * max(g, -60), YS - .05, Stop.ZT + .255); SN.scale = (.62 * (1 + .06 * math.sin(g * .35)), .62, .62); ST_.rotation_euler = (0, .16 * math.sin(g * .3), 0)
    glide(f, PATH, 0, 9, V(gpos(f, PATH)[3:6]))
PATH = [(961, (1.12, -2.85, 1.32), (1.00, -.3, 1.12), 48), (980, (.52, -2.62, 1.28), (.40, -.3, 1.13), 47), (1002, (.22, -2.40, 1.26), (.14, -.3, 1.14), 47), (1022, (-.12, -3.10, 1.40), (-.20, 0, 1.26), 49), (1044, (-.20, -3.30, 1.42), (-.25, 0, 1.24), 49), (1066, (-.16, -3.00, 1.30), (-.20, .2, 1.08), 47), (1088, (-.06, -2.45, 1.12), (-.10, .5, .92), 46), (1110, (-.04, -2.10, 1.10), (-.10, .5, .90), 46), (1128, (-.42, -2.75, 1.50), (-.34, .4, .82), 47), (1146, (-.45, -2.55, 1.40), (-.34, .4, .84), 47), (1166, (-.26, -1.95, 1.12), (-.24, .5, .86), 46), (1184, (.02, -2.20, 1.12), (.04, .5, .90), 47), (1204, (.20, -2.25, 1.12), (.19, .5, .92), 47), (1226, (.20, -1.95, 1.10), (.19, .5, .92), 47), (1256, (.17, -1.85, 1.10), (.18, .5, .92), 47), (1280, (.16, -2.05, 1.18), (.17, .4, .98), 47), (1300, (.10, -2.60, 1.30), (.10, .2, 1.08), 48), (1318, (-.06, -2.98, 1.35), (-.12, .0, 1.15), 48), (1338, (-.17, -3.20, 1.36), (-.27, 0, 1.17), 48)]
if __name__ == "__main__": go(anim)
