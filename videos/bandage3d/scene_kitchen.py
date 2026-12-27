# The dangerous kitchen by day. 0-336 "Sticky bandages were invented for one very dangerous KITCHEN! It's 1920. Josephine is cooking dinner. Chop, chop... OUCH! Hot pan... OUCH! Every day, another finger!"
# 337-557 "Now, her husband Earle works for a company that makes bandages. But those are huge! And try wrapping your own hand... with ONE hand!"   1397-1492 "So next time you cut your finger, thank Josephine. Because..." (runs back into frame 0)
import os; os.environ["BLIGHT"] = "kitchen"
from kitchen_set import *; from bkit import _em, _hull, _cyl, _solid
N = 1493; KIT = 94; YEAR = 122; ENTER, STOP1 = 124, 178; CH1, CH2, OU1 = 202, 207, 217; HOT, TOUCH, OU2, GLASS = 237, 262, 265, 280; DAYS = (286, 293, 304, 312, 322)
DOOR, EW0, EW1, SP0, SP1, HUGE, UN0, UN1 = 345, 352, 420, 424, 451, 451, 463, 481; CATIN, CATG, CATE = 482, 499, 541; WIPE = 545
finish_uv(); sc.view_settings.exposure = .03
KD = ("tan", "pink", "blue", "green", "tan"); J = Jo("jo", kinds=KD); H2 = J.h; HK = .21; EA = earle(); CA = Carrot("ca", .80); PA = Pan("pn", .19); PA.e.location = (SX - .20, SY - .08, SZ + .022); PA.e.rotation_euler = (0, 0, D2(180 + 14)); PA.l.parent = PA.e
PE = _em("panroot"); KF = knife(); GLS = _em("gls"); GLS.location = (.64, .46, TZ + .001); lath("glw", [(0, .012), (.050, .012), (.058, .115), (0, .115)], T.flat("ks_water", "#6cc4f4", 1., .55), ZERO, 0, GLS, 30); g = lathe("glg", [(.054, 0), (.066, .165)], T.flat("ks_glass", "#e8faff", 1., .28), "noline", 30, smooth=True); g.parent = GLS; g.visible_shadow = False; [A(GLS, torus(f"glr{i}", r, .0045, (0, 0, z), ZERO, bm_("glr", "#bfe6f4"), c="noline", seg=36, rs=8), .004) for i, (r, z) in enumerate(((.066, .165), (.054, .004)))]
ST = starset(10, "st"); ST2 = starset(8, "su"); PF = puffs(7); PF2 = puffs(8); PF3 = puffs(6); KP = puffs(5)
RO = big_roll("ro", .25, .27); RS = big_roll("rs", .062, .055, .007); WN = Winding("wn", turns=4., prof=body_prof, zmap=([0, 2.96, 3.04, 3.46, 3.54, 4.], [.36, .925, .945, 1.315, 1.325, 1.36])); WB = Winding("wb", .05, 1.06, 3.6, .40, lambda z: (np.interp(z, [.0, .2, .5, .9, 1.1], [.22, .44, .56, .46, .20]), np.interp(z, [.0, .2, .5, .9, 1.1], [.20, .36, .42, .36, .16])), nw=150, nl=16, ph=0., uvl=.6)
WL = Winding("wl", .60, .30, 2.35, .085, lambda z: (np.interp(z, [.2, .5, .7], [.255, .262, .20]), np.interp(z, [.2, .5, .7], [.25, .255, .19])), nw=130, nl=24, ph=-math.pi / 2, uvl=.2); RB = Ribbon("rb", 24, .085, uvl=.2); CT = Pet("cat", "cat", .74); GW = ClothWipe("gw", gauze_cloth()); CW = CloudWipe()
HP0 = V((-.55, -1.9, 0))
def hero(t, f):
    """Josephine with the big hand right at the lens; t = 0 is the first frame of the film, t < 0 the last ones"""
    C.ARM_L = .235; b = lambda i, k: math.sin(t * .13 + i * 1.3) * k; wv = math.sin(t * math.tau / 46.); J.at(HP0.x, HP0.y, 0); nd = .05 * math.sin(t * .105); end = t < 0
    p = HP0 + V((.110 + .012 * math.sin(t * .07), -.415, .815 + .008 * math.sin(t * .11))); ex = pick(t, "smile", (4, "nervous"), (30, "smile"), (62, "nervous"), (KIT - 4, "pt_fear")) if t >= 0 else pick(t + N, "pained", (1406, "worried"), (1428, "tn_awe"), (1446, "rm_adore"), (1473, "tn_glad"), (1488, "smile"))
    J.a.pose(f, ex, armL=p, armR=V((HP0.x - .30, -1.98, .70)), head_tilt=.07 + nd, head_nod=-.04, nb=abs(t) < 6, look=0); fc = ["smile", "wave", "smile", "open", "smile"]
    if t >= 0: hopk = [bump(f, q, 7) for q in (39, 16, 56, 3, 68)]; fc = [pick(t, a, (KIT - 6, "open")) for a in fc]; sp = (1,) * 5; rd = (0,) * 5; ft = [1 + .16 * h for h in hopk]; wd = [1 + .10 * h + .15 * (t > KIT - 6) for h in hopk]; cu = [-6 * h for h in hopk]; gone = 0
    else:
        F_ = t + N; T5 = (1405, 1412, 1419, 1426, 1433); sp = [pop(F_, q) for q in T5]; k5 = [ss((F_ - q) / 10) for q in T5]; rd = [.95 * (1 - k) for k in k5]; ft = [1 + .30 * (1 - k) + .10 * damp(F_ - q, 5, .9) for k, q in zip(k5, T5)]; thx = bump(F_, 1452, 9); fc = [("sad" if F_ < q else "smile" if F_ < 1472 else a) for q, a in zip(T5, fc)]; fc = [("open" if 1444 <= F_ < 1466 and a == "smile" else a) for a in fc]; wd = [1 + .08 * thx] * 5; cu = [16 * thx * (.7 + .3 * math.sin(i)) for i in range(5)]
    J.hand(f, (.05 * wv + .02, -.03, 1), (0, -1, .05), strip=sp, red=rd, fat=ft, face=fc, wide=wd, curl=cu, bend=[3.2 * math.sin(t * .16 + i * 1.4) for i in range(5)], look=[(.5 * math.sin(t * .05 + i), .3 * math.sin(t * .07 + 2 * i)) for i in range(5)])
def cat_ang(f): u = clamp((f - CATG) / (CATE - CATG)); return u * u * (3 - 2 * u) * .35 + u * .65
CAMK = [(-3, (-.47, -2.83, 1.045), (-.50, -1.9, 1.065), 60), (0, (-.470, -2.830, 1.045), (-.500, -1.9, 1.065), 60), (40, (-.47, -2.86, 1.03), (-.49, -1.9, 1.07), 59), (78, (-.42, -2.88, 1.04), (-.47, -1.9, 1.07), 60), (90, (-.18, -2.70, 1.08), (-.22, -1.4, 1.06), 58), (100, (.62, -2.10, 1.18), (1.02, .5, .92), 52), (114, (.92, -1.55, 1.24), (1.16, .6, .88), 48), (130, (.05, -1.85, 1.36), (-.12, .9, 1.22), 46), (150, (-.34, -2.05, 1.46), (-.34, 1.2, 1.20), 45), (176, (-.02, -2.10, 1.52), (-.02, .8, .98), 42), (212, (.05, -1.85, 1.50), (.06, .8, .94), 40), (222, (.16, -1.60, 1.42), (.16, .8, .97), 40), (240, (.72, -2.0, 1.36), (.86, .8, .96), 43), (262, (.98, -1.72, 1.20), (1.00, .8, .96), 40), (272, (.82, -1.60, 1.22), (.76, .8, .98), 42), (280, (.70, -1.40, 1.22), (.58, .8, 1.00), 42), (288, (.68, -1.15, 1.20), (.56, .8, 1.03), 40), (330, (.62, -.95, 1.18), (.50, .8, 1.05), 41),
        (344, (2.10, -1.35, 1.22), (2.75, 1.6, 1.02), 46), (358, (2.75, -1.70, 1.20), (3.06, 1.4, .98), 45), (376, (2.52, -2.65, 1.18), (2.92, .6, .97), 46), (392, (1.98, -3.45, 1.16), (2.42, -.3, .93), 46), (406, (1.25, -3.78, 1.11), (1.50, -.6, .87), 45), (422, (.62, -3.85, 1.08), (.55, -.8, .84), 44), (446, (.42, -3.60, .98), (.42, -.8, .82), 44), (462, (.34, -3.30, .92), (.36, -.8, .82), 45), (484, (.20, -3.15, 1.02), (.18, -.8, .80), 43), (520, (.06, -3.00, 1.04), (.14, -.8, .80), 43), (572, (.10, -2.75, 1.06), (.14, -.8, .84), 42)]
CAME = [(1386, (1.10, -4.45, 1.36), (-.10, -1.6, .92), 50), (1398, (.66, -4.10, 1.28), (-.24, -1.75, .96), 50), (1414, (-.02, -3.30, 1.14), (-.40, -1.9, 1.03), 54), (1440, (-.38, -2.90, 1.05), (-.48, -1.9, 1.06), 59), (1470, (-.45, -2.86, 1.045), (-.495, -1.9, 1.065), 60), (N, (-.470, -2.830, 1.045), (-.500, -1.9, 1.065), 60)]
JX, JY = .12, -.85
def anim(f):
    t = f if f < 700 else f - N; reset(ST); reset(ST2); [show(o, 0) for o in (*PF, *PF2, *PF3, *KP)]; w = math.sin(f * .2); C.ARM_L = .235
    hide(RO, True); hide(RS, True); RB.show(False); on_cat = False
    # ---------------- things with a will of their own
    sn = lambda q: bump(f, q, 5); g = f if f < 700 else f - N + 1000; op = .30 + .22 * math.sin(f * .33)
    if f < 130 or f > 1390: op = max(op, 1.25 * (sn(98) + sn(107) + sn(1480) + sn(1489))) if f < 1390 else op
    if 236 < f < 290: op = lerp(op, .9, fade(f, 238, 246)) * (1 - .95 * bump(f, TOUCH + 1, 4))
    hot = fade(f, 240, 258) * (1 - fade(f, 290, 310)); PA.pose(op, "angry" if f < 262 or f > 275 else "up", (.3 * math.sin(f * .1), -.2 if f > 230 else 0), 1 + .12 * hot, 0, .85 * hot); PA.e.location = (SX - .20, SY - .08, SZ + .022 + .035 * abs(math.sin(f * .45)) * (1 if f < 130 else .3)); STE.pose(1 if f % 67 > 2 else .1, (.5 * math.sin(f * .06), .2), "angry"); KTE.pose(1 if f % 73 > 2 else .1, (.4 * math.sin(f * .08 + 1), 0), "angry"); KT.rotation_euler = (0, .05 * math.sin(f * .9), 0); KBE.pose(1 if f % 59 > 2 else .1, (.6 * math.sin(f * .07 + 2), .1), "angry"); [setattr(e, "rotation_euler", (0, .06 * math.sin(f * .13 + i), 0)) for i, e in enumerate(HP)]
    steam(KP, f, KT.matrix_world @ V((.20, 0, .18)) if f > 0 else (SX + .41, SY - .14, SZ + .19), (.55, 0, .85), .018, .055, 22)
    LAMP.rotation_euler = (0, .03 * math.sin(f * .06), 0); nt = 0.
    if 284 <= f < 336: nt = max(bump(f, q + 5, 5.5) for q in (284, 293, 304, 313, 323)); 
    SKYF.default_value = .92 * nt; grade(tuple(lerp(1, q, nt * .55) for q in (.72, .76, 1.05))); pages(f, (286, 297, 308, 319)); door(eo((f - DOOR) / 9, 2.5) * (1 - fade(f, 380, 400)) + .05 * damp(f - DOOR - 9, 5, .9) if f < 700 else 1 - fade(f, 1404, 1420))
    # ---------------- Josephine
    KF.location = (-.33, .30, TZ + .040); KF.rotation_euler = (math.pi / 2, 0, .12); hide(GLS, False); gaz = [0] * 5
    if f < 113 or f > 1390: hero(t, f)
    elif f < 337:
        # she comes in along the cupboards, takes the knife, chops at the cheeky carrot
        d1 = lambda q: 2.45 * (lambda u: .8 * u + .2 * ss(u))(clamp((q - ENTER) / (STOP1 - ENTER))); d2 = .74 * ss((f - 226) / 17); d3 = .46 * ss((f - 268) / 12); d4 = .05; x = -2.45 + d1(f) + d2 - d3; m = 1 - fade(f, STOP1 - 5, STOP1); m2 = max(bump(f, 234.5, 9), bump(f, 274, 7) * .8); y = 1.02
        kn = fade(f, 185, 191); up = fade(f, 191, 199); lay = fade(f, 211, 215); chop = max(bump(f, CH1 - 3, 5.) * 0, 0); hz = .20 * up; hz = hz * (1 - ss(1 - abs(f - CH1) / 3.2) if abs(f - CH1) < 3.2 else 1); hz = hz * (1 - ss(1 - abs(f - CH2) / 2.8) if abs(f - CH2) < 2.8 else 1) if f < 210 else .06 * (1 - lay); kx = -.245 + (.05 if f > CH1 + 1 else 0) * ss((f - CH1 - 1) / 3); kh = V((kx, .56, TZ + .095 + hz)); rest = V((-.36, .52, TZ + .045))
        hr = V((x - .20, y - .05, .60)).lerp(rest, kn) if f < 191 else rest.lerp(kh, up) if f < 211 else kh.lerp(rest, lay) if f < 217 else rest.lerp(V((x - .30, y - .20, 1.12)), fade(f, 217, 221))
        if f > 224: hr = V((-.30, y - .20, 1.12)).lerp(V((x - .21, y - .08, .62)), fade(f, 224, 233))
        if f >= 191 and f < 211: KF.location = hr + V((0, -.01, -.01)); KF.rotation_euler = (lerp(math.pi / 2, 0, up), -.22 * (hz / .30), lerp(.12, 0, up))
        elif 211 <= f: KF.location = kh.lerp(rest, min(1, lay)) + V((0, -.01, -.01)); KF.rotation_euler = (math.pi / 2 * lay, 0, .12 * lay)
        if f >= 217: KF.location = rest + V((0, -.01, -.01))
        o1 = fade(f, OU1, OU1 + 3); o1d = damp(f - OU1, 7, .8); hl0 = V((x + .19, y - .04, .60)); hl1 = V((.235, .66, TZ + .10)); hl2 = V((x + .36, .62, 1.02 + .02 * o1d)); hl3 = V((x + .10, .62, TZ + .20)); tc = V((.94, .60, SZ + .115)); hl4 = V((1.05, .68, 1.07)); gl = V((GLS.location.x, GLS.location.y + .015, TZ + .235)); hl5 = V((.63, .70, .935))
        hl = hl0.lerp(hl1, fade(f, 180, 194)).lerp(hl2, o1).lerp(hl3 + V((.05, 0, .1)), fade(f, 230, 243)).lerp(tc, fade(f, 247, TOUCH)).lerp(hl4, fade(f, OU2 - 1, OU2 + 3)).lerp(gl + V((0, 0, .14)), fade(f, 270, 275)).lerp(gl, fade(f, 275, GLASS)).lerp(hl5, fade(f, 283, 291))
        U0, U1, U2, UT, UG = V((.15, -.1, -1)), V((-.40, -.55, .75)), V((-.10, -.05, 1)), V((.10, -.30, -.42)), V((0, -.02, -1)); up_ = U0.lerp(U1, fade(f, 180, 194)).normalized().lerp(U2, o1).lerp(V((.5, -.5, .3)), fade(f, 232, 246)).lerp(V((.75, -.35, -.20)), fade(f, 247, TOUCH - 4)).lerp(U2, fade(f, OU2 - 1, OU2 + 3)); q_ = fade(f, 268, 275) * (1 - fade(f, 282, 290)); ang = math.pi * q_; pal = V((0, -1, .0)); up_ = (up_.normalized() if q_ < .001 else V((math.sin(ang) * .9 + .0, -.10, math.cos(ang)))); hl += V((.05 * math.sin(ang), 0, 0))
        fat = [1.] * 5; red = [0.] * 5; fc = ["smile"] * 5; cu = [0.] * 5; wd = [1.] * 5; n1 = f - OU1; n2 = f - OU2
        if n1 >= 0: k = (1 - math.exp(-n1 / 1.6)) * (1 + .25 * damp(n1, 6, 1.0)); fat[0] = 1 + 1.15 * k * (1 - .85 * fade(f, 228, 246)); red[0] = k * (1 - .55 * fade(f, 232, 250)); fc[0] = "open" if n1 < 14 else "sad"; fc[1:] = ["open" if n1 < 14 else "wave"] * 4; wd = [1 + .2 * (n1 < 14)] * 5
        if n2 >= 0: k = (1 - math.exp(-n2 / 1.6)) * (1 + .2 * damp(n2, 6, 1.0)); fat[1] = 1 + .55 * k * (1 - .85 * fade(f, 280, 288)); red[1] = k * (1 - .6 * fade(f, 280, 290)); fc[1] = "open" if n2 < 20 else "sad"
        if 243 < f < 290: q = fade(f, 243, 252) * (1 - fade(f, 284, 290)) * (1 if f < 262 or f > 268 else 1); cu = [0 if i == 1 else (70 if i else 10) * q for i in range(5)]
        for i, q in enumerate(DAYS): gaz[i] = pop(f, q, 6); fat[i] = lerp(fat[i], 1, min(1, gaz[i])); red[i] = lerp(max(red[i], .8 * fade(f, q - 5, q - 1)), .0, clamp(gaz[i])); fc[i] = ("open" if f < q + 6 else ("sad", "wave", "sad", "smile", "wave")[i]) if f > q - 5 else fc[i] if f < 284 else "wave"
        ex = "smile" if f < 196 else "tn_down" if f < CH1 + 3 else "angry" if f < OU1 - 2 else "pt_scream" if f < 231 else "worried" if f < 243 else "tn_down" if f < TOUCH else "pt_scream" if f < 274 else "pained" if f < 284 else pick(f, "bs_huh", (293, "pained"), (300, "worried"), (304, "pained"), (310, "nervous"), (313, "ck_strain"), (322, "ck_dizzy"))
        mm = max(m if f < STOP1 + 2 else 0, m2); dd = d1(f) + d2 - d3; yaw = 80 * (1 - fade(f, STOP1 - 12, STOP1 - 2)) if f < 200 else 40 * bump(f, 234, 10) + (18 * fade(f, 243, 252) * (1 - fade(f, 268, 276))); ph = dd
        J.at(x, y, yaw); hop = .10 * abs(math.sin(clamp(n1 / 10) * math.pi)) * (0 <= n1 < 10) + .09 * abs(math.sin(clamp(n2 / 9) * math.pi)) * (0 <= n2 < 9); J.a.z = hop
        lg = [tuple(V(b).lerp(V(q), mm)) for q, b in zip(walk_feet(ph / .60, .30, .075), ((.085, 0, 0), (-.085, 0, 0)))]
        J.a.pose(f, ex, armL=hl, armR=hr, legs=lg, bob=.015 * abs(math.sin(ph / .60 * math.tau)) * mm, lean=.05 * mm + .06 * kn * (f < 217), head_nod=.12 * fade(f, 188, 196) * (1 - fade(f, 214, 217)) + .10 * fade(f, 246, 256) * (1 - fade(f, 263, 266)) - .10 * bump(f, OU1 + 4, 8), head_yaw=.25 * fade(f, 246, 256) * (1 - fade(f, 263, 266)) + .22 * fade(f, 284, 290), head_tilt=.10 * o1d + .06 * math.sin(f * .3) * (f > 284), nb=OU1 - 3 < f < 232 or TOUCH < f < 276, look=1 if 300 < f < 320 else 0)
        J.hand(f, up_, pal, gauze=gaz, red=red, fat=fat, face=fc, curl=cu, wide=wd, bend=[2.5 * math.sin(f * .2 + i) for i in range(5)])
        hd = H2.e.matrix_world.translation; burst(ST, f, OU1, H2.tip(0, .6) + V((.13, -.05, 0)) if 216 < f < 236 else hd, .10, .22, .050, 15); burst(ST2, f, OU2, H2.tip(1, .6) + V((.11, -.05, 0)) if 262 < f < 284 else hd, .10, .20, .045, 13)
        if OU2 <= f < 278: tp = H2.tip(1, 1.0); u_ = (H2.f[1]["e"].matrix_world.to_3x3() @ V((0, 0, 1))).normalized(); [steam(P_, f, tp, (u_ + V((.38 + sx * .42, 0, .15))).normalized(), .030, .050, 9, min(1, (278 - f) / 4), 3, .2) for P_, sx in ((PF, -1), (PF2, 1))]
        if GLASS - 2 <= f < 296: steam(PF3, f, GLS.location + V((0, 0, .17)), (0, 0, 1), .022, .10, 16, min(1, (296 - f) / 6) * min(1, (f - GLASS + 3) / 2), 0, 1.6)
        for i, q in enumerate(DAYS):
            if q <= f < q + 12: burst(ST[2 * i % 10:2 * i % 10 + 2] if 0 else [ST[(2 * i) % 10], ST[(2 * i + 1) % 10]], f, q, H2.tip(i, .4) + V((0, -.04, .02)), .05, .13, .034, 11)
    else:
        # ---------------- wrapped up by Earle, then trying it alone
        ku = fade(f, SP0, SP1) if f < 456 else 1 - (lambda u: u * u * (3 - 2 * u))(clamp((f - UN0) / (UN1 - UN0))); k = clamp((f - SP0) / (SP1 - SP0)); k = k * .6 + ss(k) * .4; k = k if f < 456 else ku; spin = -math.tau * WN.turns * k; wind = f < UN1 + 7; hp = fade(f, 484, 492); fall = .10 * math.sin(f * .55) * math.exp(-(f - SP1) / 8) if f >= SP1 else 0; ca_ = cat_ang(f); wob = .035 * math.sin(f * .5) * fade(f, 512, 524); tied = fade(f, 505, 530)
        J.at(JX, JY, 0 if f > UN1 else 14 * (1 - fade(f, SP0 - 6, SP0)), .05 * abs(math.sin((f - 505) * .42)) * tied * (1 - fade(f, 538, 545)))
        J.a.yaw = (J.a.yaw if f < SP0 else 0) + spin; lz = V((.10, -.255, .885)); gh = V((JX + .105, JY - .285, .77)); a_ = -(f - 488) * .50; cr = V((math.cos(a_), .85 * math.sin(a_), 0)); wd_ = clamp((f - 490) / 36); rh = gh + V((.128 * cr.x, .118 * cr.y, .06 + .12 * wd_)); sm = fade(f, 526, 532)
        if f < UN1: aL, aR = tuple(V((.18, -.10, .56)).lerp(V((.06, -.165, .74)), fade(f, SP0 - 8, SP0 - 1))), tuple(V((-.19, -.10, .56)).lerp(V((-.08, -.165, .64)), fade(f, SP0 - 8, SP0 - 1)))
        else: q = fade(f, UN1, 490); BK, SD = V((JX - .07, JY + .25, .68)), V((JX - .36, JY - .06, .70)); q1, q2 = ss((f - UN1) / 4), ss((f - UN1 - 4) / 6); bz = lambda a, b, c, u: a * (1 - u) ** 2 + b * 2 * u * (1 - u) + c * u * u; aL = V(J.a.ch.root.matrix_world @ V((.06, -.165, .74)) if 0 else (JX + .06, JY - .165, .74)).lerp(gh, q); aR = (bz(V((JX - .08, JY - .165, .64)), SD, BK, q1) if f < UN1 + 4 else bz(BK, SD, rh, q2)).lerp(gh + V((-.135, -.03, .10)), sm)
        ex = pick(f, "worried", (372, "happy"), (412, "smile"), (SP0 + 2, "pt_ooh"), (434, "ck_dizzy"), (UN0, "ck_dizzy"), (487, "tn_down"), (508, "ck_strain"), (520, "tn_cross"), (530, "pt_fear"), (541, "tn_cross"), (547, "bored"))
        J.a.pose(f, ex, armL=aL, armR=aR, head_yaw=.45 * (1 - fade(f, SP0 - 5, SP0)) * (f < SP0 + 1), head_tilt=fall * 1.2 + wob * 1.5, head_nod=.10 * hp * (1 - fade(f, 528, 534)), lean=.0, nb=f > SP0, bob=.0, legs=None); GZ_ = (1, 1, 1, 1, 1); J.hand(f, V((.10, -.06, 1)) if f > UN1 + 2 else (J.ch.root.matrix_world.to_3x3() @ V((0, -.05, 1))).lerp(V((.10, -.06, 1)), fade(f, UN1 - 4, UN1 + 2)), J.ch.root.matrix_world.to_3x3() @ V((0, -1, 0)), gauze=GZ_, face=("sad", "wave", "sad", "smile", "wave") if f < 500 else ("open",) * 5, bend=[2 * math.sin(f * .2 + i) for i in range(5)])
        # Earle
        if f < 486:
            e1 = fade(f, UN0, 486); W0.go(EA, f, yaw_end=-90, yaw0=0, expr="smile", armL=(.2, 0, .6), armR=(-.2, 0, .6)); W0.go(EA, f, yaw_end=-90, yaw0=0, expr=pick(f, "tn_glad", (372, "smile"), (400, "dl_joy"), (430, "ck_strain"), (HUGE, "bs_huh"), (UN0 + 1, "shock")), armL=EAR(f, 1), armR=EAR(f, -1), head_nod=-.02, nb=f < 356)
            if f > EW1 + 3: b_ = 1.55 * e1 ** 1.4; dd = b_; walk(EA, f, .98 + b_, JY - .02, -90, dd, 0, .30, expr="smile", armL=(.2, 0, .6), armR=(-.2, 0, .6)); walk(EA, f, .98 + b_, JY - .02, -90, dd, fade(f, UN0, UN0 + 3), .30, expr=pick(f, "dl_joy", (430, "ck_strain"), (HUGE, "bs_huh"), (UN0 + 1, "shock")), armL=EAR(f, 1), armR=EAR(f, -1), lean=.05 - .16 * fade(f, UN0, UN0 + 4), nb=f > 446, head_tilt=.04 * math.sin(f * .8) * (SP0 < f < SP1))
            hide(RO, False); c_ = rcen(f); RO.location = c_; RO.rotation_mode = "XYZ"; rot = -k * 14.; RO.rotation_euler = (rot, 0, EA.yaw)
        else: EA.hide()
        WN.set(Matrix.Translation((.05 * max(0, f - UN1 + 2) ** 1.7 if f > 456 else 0, 0, J.a.z)) @ J.ch.root.matrix_world, (min(k, 1.) if f < 456 else max(min(k, 1.), .0045)) if wind else 0, V(RO.location) + V((-.25, -.02, .05)) if SP0 - 4 < f <= UN1 else V((JX + 1.9, JY, .85)) if f > UN1 else None, .04)
        if SP0 <= f < SP0 + 14 or UN0 <= f < UN0 + 16: q = SP0 if f < UN0 else UN0; pose_puffs(PF, (JX, JY, .05), .42, (f - q) / 16)
        burst(ST, f, HUGE, (JX - .10, JY - .2, 1.12), .36, .52, .075, 16)
        # the hand gets a gauze ball, the cat gets the end
        if UN1 + 4 <= f < 487: hide(RS, False); RS.location = J.ch.hand_world("R") + V((0, -.03, .035)).lerp(V((0, .02, .0)), 1 - q2); RS.rotation_euler = (0, math.pi / 2, f * .3)
        if f >= 487:
            hide(RS, False); HM = H2.e.matrix_world.copy(); rp = J.ch.hand_world("R") + V((0, -.03, .035)).lerp(V((0, .02, .0)), 1 - q2); RS.location = rp; RS.rotation_euler = (0, math.pi / 2, f * .3); WB.set(HM, clamp((f - 490) / 38), rp, .0)
            st = V((JX, JY - .255, .60 + J.a.z)); tl = clamp((f - 488) / 9); fl_ = V((JX - .34, JY - .42, .02)); s0 = gh + V((0, -.02, -.02 + J.a.z)); on_cat = True
            ang0 = -math.pi / 2; an = ang0 + math.tau * WL.turns * ca_ ; R_ = .56; cx, cy = JX + R_ * math.cos(an + .55), JY + R_ * math.sin(an + .55)
            if f < CATG: u = clamp((f - CATIN) / (CATG - CATIN)); cs = V((JX + R_ * math.cos(ang0 + .55), JY + R_ * math.sin(ang0 + .55), 0)); p = V((-1.75, -1.35, 0)).lerp(cs, u); CT.pose(f, p.x, p.y, 0, 90 - 8 * 0 + 0, "walk", d=2.1 * u, st=.17, mouth="open", wide=1.15, brow="up", hy=0)
            else: mv_ = 1 - fade(f, CATE - 2, CATE + 2); CT.pose(f, cx, cy, 0, math.degrees(an + .55) + 180, "walk" if mv_ > .05 else "sit", d=R_ * math.tau * WL.turns * ca_, st=.17, mouth="smile", eye="happy" if f % 40 > 12 else "open", hy=.0 if mv_ > .5 else -.6, wag=1.)
            mz = CT.HW((0, CT.mf(0, CT.HC.z - .05) - .012, CT.HC.z - .06)); rbz = np.linspace(0, 1, 24)[:, None]; u0 = fade(f, 488, 497)
            if f >= CATG: WL.set(Matrix.Translation((JX, JY, J.a.z)), max(ca_, .004), mz, .03); e_ = WL.pt(np.array([0.]))[0][0] + np.array([JX, JY, J.a.z])
            else: WL.set(Matrix.Identity(4), 0); e_ = np.array(tuple(s0.lerp(V((JX + .02, JY - .40, .03)), u0)))
            a0 = np.array(tuple(s0)); Q = a0 * (1 - rbz) + e_ * rbz; Q[:, 1] -= .05 * np.sin(math.pi * rbz[:, 0]); Q[:, 0] += .02 * np.sin(rbz[:, 0] * 6 + f * .3) * np.sin(math.pi * rbz[:, 0]); sd = np.repeat([[1., .15, 0]], 24, 0); sd = sd * (1 - rbz) + np.array([[0, 0, 1.]]) * rbz if f >= CATG else sd; sd /= np.linalg.norm(sd, axis=1, keepdims=True); RB.show(True); RB.set(Q, sd, np.repeat([[0, -1., 0]], 24, 0))
        else: WB.set(Matrix.Identity(4), 0); WL.set(Matrix.Identity(4), 0)
    if not 337 <= f < 700: EA.hide(); WN.set(Matrix.Identity(4), 0); WB.set(Matrix.Identity(4), 0); WL.set(Matrix.Identity(4), 0)
    if not on_cat: CT.pose(f, 0, 0, -30)
    # ---------------- the carrot
    if f < 337:
        if f < 186: P_ = [(0, (.60, .20)), (94, (.60, .20)), (116, (-.36, .16)), (126, (-.36, .16)), (150, (.22, .16)), (160, (.22, .16)), (183, (-.10, .40)), (400, (-.10, .40))]; i = max(j for j, q in enumerate(P_) if f >= q[0]); a, b = P_[i], P_[min(i + 1, len(P_) - 1)]; u = (f - a[0]) / max(1, b[0] - a[0]); p = V((*a[1], 0)).lerp(V((*b[1], 0)), u); mv_ = (V((*b[1], 0)) - V((*a[1], 0))); d = sum((V((*P_[j + 1][1], 0)) - V((*P_[j][1], 0))).length for j in range(i)) + mv_.length * u; m = float(mv_.length > .01); tb = math.degrees(math.atan2(mv_.x, -mv_.y)) if m else 0; sm_ = min(1, (f - a[0]) / 4, (b[0] - f) / 4) if m else 0; zt = TZ + .002 + (.036 * ss((p.y - .25) / .03) if p.x > -.36 and p.x < .16 else 0); CA.pose((p.x, p.y, zt), tb * sm_ * .8, d, sm_, f, "open" if f < 126 else "smile", "up" if f < 126 else "proud" if 0 else None, 1.15 if f < 126 else 1., (.4 * math.sin(f * .1), .3 * (f > 150)))
        else:
            zb = TZ + .038; j1, j2, j3 = (ss((f - CH1 + 7) / 6), ss((f - CH2 + 3.5) / 4), ss((f - 211) / 5)); x = -.10; x = lerp(x, .045, j1); x = lerp(x, .115, j2); hz = .12 * math.sin(math.pi * clamp((f - CH1 + 7) / 6)) + .11 * math.sin(math.pi * clamp((f - CH2 + 3.5) / 4)); th = H2.f[0]["e"].matrix_world @ V((0, 0, H2.f[0]["L"] * .75)) if f < 236 else V((0, 0, 0)); p = V((x, .40, zb + hz)); bt = V((th.x - .064, th.y - .030, th.z - .118)); fl2 = clamp((f - 223) / 11)
            if f < 211: CA.pose(p, 12 * math.sin(f * .5), 0, 0, f, "smile" if f < CH1 - 5 else "open", "up", 1.1, (-.5, .5))
            elif f < 223: sh_ = .30 * math.sin(f * 1.8) * (f > OU1 - 1); CA.pose(p.lerp(bt, j3) + V((0, 0, .08 * math.sin(math.pi * j3))), 60 * j3, 0, 0, f, "open", "angry", 1.1, (.5, .3), tilt=.25 * j3 + sh_ * .4)
            else: q = path_arc(bt, (.46, .14, TZ + .002), .12, fl2); dr = max(0, f - 236) * .022; CA.pose(q + V((min(dr, .33), 0, 0)), 60 + 30 * fl2, dr, float(0 < dr < .33), f, "smile", None, 1, (.3, 0), tilt=.25 * (1 - fl2) + math.tau * ss(fl2), on=True)
    else: CA.pose((.42, .16, TZ + .002), 0, 0, 0, f, "smile" if f % 97 > 14 else "open", None, 1, (.6 * math.sin(f * .08), .2))
    if f > 1390: CA.pose((lerp(-.62, .60, ss((f - 1455) / 30)), .20 if f > 1400 else .2, TZ + .002), 60 * bump(f, 1470, 12), max(0, f - 1455) * .04, bump(f, 1470, 14), f, "open", "up", 1.15, (0, 0))
    if f > 700:
        burst(ST, f, 1448, HP0 + V((.05, .34, 1.14)), .46, .72, .085, 20); 
        for i, q in enumerate((1405, 1412, 1419, 1426, 1433)):
            if q <= f < q + 10: burst([ST2[i], ST2[i + 3]], f, q, H2.tip(i, .35) + V((0, -.03, 0)), .03, .075, .018, 9)
    if f < 700: glide(f, CAMK, 0, 9 if f < 90 else 7, V((HP0.x + .09, HP0.y - .20, 1.05)) if f < 92 else V((.9, .5, .9)) if f < 118 else V((0, .8, 1.0)) if f < 230 else V((.9, .8, 1.)) if f < 282 else V((.5, .7, 1.1)) if f < 337 else V((3., 1.2, 1.)) if f < 372 else V((1.4, -.7, .9)) if f < 412 else V((.3, -.9, .9)))
    else: glide(f, CAME, 0, 9, V((HP0.x + .09, HP0.y - .20, 1.05)))
    GW.set((f - WIPE) / 26., 0); CW.set((f - 1388) / 18.)
W0 = Walk([(DXM, 2.95), (DXM, .55), (2.55, -.60), (.98, JY - .02)], EW0, EW1, .30)
def rcen(f):
    a = EA.yaw; fw = V((math.sin(a), -math.cos(a), 0)); return V((EA.x, EA.y, .775)) + fw * .40
def EAR(f, s):
    a = EA.yaw; r = V((math.cos(a), math.sin(a), 0)); return rcen(f) + r * s * .165 + V((0, 0, .02))
KICKS += [(OU1 + 1, .9), (OU2 + 1, .7), (HUGE + 1, .8), (KIT + 4, .4), (CH1, .3), (CH2, .3)] + [(q + 1, .22) for q in DAYS]
if __name__ == "__main__": run2(anim)
