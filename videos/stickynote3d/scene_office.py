# The home office of today, a wall full of yellow notes. Frames 0-143 ("Why are sticky notes so bad at sticking? Because the glue was a FAILURE!") and 1049-1188 ("So if you fail at something ... just ask..."), 1188 leads into 0
import os; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl, _base
YW = 1.0; PX, PY = .41, .66; H = V((.01, YW - .012, 1.16)); LOOP = 1189
light((-.42, .74, -.60)) if "light" in globals() else None
# ---------------- set
WL = ttex("ofw", tex("sn_ofw", (1024, 1024), lambda d, S: (d.rectangle((0, 0, *S), fill="#4b57e0"), [d.rectangle((i * 128, 0, i * 128 + 64, 1024), fill="#5663ea") for i in range(8)])))
FL = ttex("off", P.planks("sn_offl", "#e39a58", "#a8623a", 5, size=1024)); TR = mt("oftrim", "#fff0cf")
WX = (.98, 1.78, 1.62, 2.62)
wall("w", -3.6, 3.6, YW, 4.4, WL, 1.6, WX); floor("fl", -3.6, 3.6, -6, YW + .1, FL, 1.8); strip("sk", -3.6, 3.6, YW, .06, .17, .10, TR); strip("co", -3.6, 3.6, YW, 3.30, .16, .22, TR)
def sky(d, S):
    grad(d, S, "#3f9af0", "#9fd8ff", "#e8f8ff"); w, h = S
    for x, y, r in ((.25, .30, .10), (.36, .26, .13), (.48, .31, .09), (.78, .18, .08), (.86, .20, .06)): d.ellipse((w * (x - r), h * y - w * r * .62, w * (x + r), h * y + w * r * .62), fill="#ffffff")
    for x, y, q, c in ((.0, .62, .22, "#ff8a5a"), (.22, .52, .20, "#ffc94a"), (.44, .66, .20, "#e2607a"), (.66, .56, .18, "#7fc8e8"), (.85, .64, .2, "#ff9f6a")):
        d.rectangle((w * x, h * y, w * (x + q), h), fill=c); [d.rectangle((w * (x + .035 + .07 * i), h * (y + .06 + .10 * j), w * (x + .070 + .07 * i), h * (y + .115 + .10 * j)), fill="#fff3c0") for i in range(2) for j in range(3)]
picture("sky", tex("sn_ofsky", (900, 1000), sky), 2.6, 2.7, (1.5, YW + 1.5, 2.2)); frame("wf", *WX, YW, TR, 1, 1)
# desk with laptop, lamp, mug
DK = mt("desk", "#ff9a3d"); DKD = mt("deskd", "#d9662e"); hb("dt", 1.16, .50, .06, (-.86, .70, .60), DK, .012, .010); hb("dc", .40, .42, .50, (-1.16, .72, .30), mt("deskc", "#22b8a8"), .012, .009); [hb(f"dw{i}", .33, .04, .20, (-1.16, .505, .18 + .24 * i), mt("deskw", "#4fd8c4"), .010, .006) for i in range(2)]; [lth(f"dk{i}", [(0, 0), (.022, 0), (.022, .02), (0, .028)], TR, (-1.16, .485, .18 + .24 * i), .005, None, 18, rot=X90) for i in range(2)]; [hrod(f"dl{i}", V((x, y, .58)), V((x, y, -.02)), .024, DKD, .008) for i, (x, y) in enumerate(((-.34, .52), (-.34, .88)))]
LP = _em("lp"); LP.location = (-.74, .72, .632); LP.rotation_euler = (0, 0, .25); hb("lpb", .40, .27, .022, (0, 0, .012), STEEL2, .006, .006, LP); hb("lpk", .33, .13, .008, (0, .03, .025), mt("lkey", "#6b7390"), .003, 0, LP); q = _em("lps"); q.parent = LP; q.location = (0, .13, .02); q.rotation_euler = (-.28, 0, 0); hb("lpt", .40, .018, .27, (0, 0, .135), STEEL2, .006, .006, q); picture("lpp", tex("sn_lap", (520, 340), lambda d, S: (grad(d, S, "#7a5be8", "#ff8fb8"), d.rounded_rectangle((60, 60, 460, 280), 18, fill="#fff6e0"), [d.rounded_rectangle((90, 95 + 42 * i, 90 + (300, 220, 260, 150)[i], 115 + 42 * i), 10, fill=("#ff6f6f", "#b9c2d8", "#b9c2d8", "#b9c2d8")[i]) for i in range(4)])), .36, .23, (0, -.014, .137), q)
MG = _em("mug"); MG.location = (-.42, .62, .63); lth("mgb", [(0, 0), (.044, 0), (.050, .01), (.050, .11), (.042, .11), (.040, .02), (0, .02)], mt("mug", "#ff4f6d", gloss=.4), ol=.006, par=MG); lth("mgh", [(.026, -.008), (.038, -.008), (.038, .008), (.026, .008)], mt("mug", "#ff4f6d"), (-.058, 0, .058), .005, MG, 24, rot=X90); [hrod(f"mgp{i}", V((-.012 + .014 * i, .01, .03)), V((-.045 + .042 * i, .015, .185 + .012 * (i % 2))), .0075, mt("pn" + c[1:], c), .0045, MG) for i, c in enumerate(("#ffc21f", "#2f9fe8", "#35c46a"))]
LA = _em("lamp"); LA.location = (-1.22, .74, .63); lth("lab", [(0, 0), (.085, 0), (.085, .02), (0, .032)], mt("lmp", "#e8352f", gloss=.4), par=LA); tubeobj("lar", [V((0, 0, .02)), V((-.06, 0, .22)), V((.0, 0, .42))], .011, mt("lmp", "#e8352f"), .006, LA); q = lth("las", [(.02, .10), (.05, .09), (.11, 0), (.10, 0), (.03, .08)], mt("lmp", "#e8352f", gloss=.4), (.055, -.02, .38), .007, LA); q.rotation_euler = (0, -.6, 0)
# right side: plant, waste basket; above: shelf
pot("pl", (1.24, .66, 0), 1.7, "#ff7a4a", "#1fa85a", 11, 5); BK = lth("bk", [(0, 0), (.12, 0), (.16, .32), (.145, .32), (.11, .03), (0, .03)], mt("bkt", "#22b8a8"), (.93, .40, 0), .009); LG = mt("ledge", "#ffb347")
ledge("s1", -1.05, .62, YW, 2.66, LG, .26); bookrow("sb", -.92, YW - .11, 2.686, 7, 3); GB = _em("globe"); GB.location = (.02, YW - .12, 2.686); lth("gbb", [(0, 0), (.07, 0), (.06, .03), (.015, .05), (0, .05)], GLD, par=GB, ol=.006); A(GB, T.ell("gbs", (.105,) * 3, (0, 0, .155), mt("sea", "#2f9fe8", gloss=.4), c="noline", seg=30, rings=20), .008); [setattr(T.ell(f"gbl{i}", (.045, .02, .038), (.05 * math.sin(a) * 1.3, -.090 * math.cos(a) + .0, .155 + dz), mt("land", "#4fc05a"), c="noline", seg=16, rings=10), "parent", GB) for i, (a, dz) in enumerate(((-.5, .03), (.55, -.02)))]
pot("p2", (.40, YW - .13, 2.686), .62, "#8a5be0", "#35b56a", 8, 2); pendant("pd", (.62, -.35, 2.72), 2.4, "#ffc21f", 1.1)
RG = lth("rug", [(0, 0), (1.12, 0), (1.12, .018), (0, .018)], mt("rug", "#e2466a"), (.25, -.25, -.004), .010, None, 64); q = lth("rug2", [(0, 0), (.86, 0), (.86, .004), (0, .004)], mt("rug2", "#ffd9a0"), (.25, -.25, .015), 0, None, 64)
finish_uv()
# ---------------- the notes
R_ = random.Random(8); N_ = []
for i in range(-6, 3):
    for j in range(-1, 5):
        x = H.x + i * .300; z = H.z + j * .305
        if (i, j) == (0, 0) or z > 2.50 or (j == -1 and x < .1) or (x > .72): continue
        k = (i * 5 + j * 3 + 40) % 9; p = V((x + R_.uniform(-.018, .018), H.y, z + R_.uniform(-.014, .014))); near = abs(p.x - PX) < .43
        o = note(f"n{i}_{j}", k, (.30, .55, .80)[(i * 2 + j) % 3], (0, .5, -.4)[(i + j * 2) % 3]); N_.append(dict(o=o, p=p, r=R_.uniform(-.10, .10), sd=i * 11 + j * 7 + 90, near=near, t=116.5 + R_.uniform(0, 6) + (3 if near else 0), dy=-.03 if near else R_.uniform(-1.7, -.55), dx=(R_.uniform(.05, .3) if p.x > PX else R_.uniform(-.4, .02)) if not near else 0))
for n, t in ((next(q for q in N_ if abs(q["p"].x - (H.x - .30)) < .05 and abs(q["p"].z - H.z) < .05), 95), (next(q for q in N_ if abs(q["p"].x - (H.x + .60)) < .05 and abs(q["p"].z - (H.z + .305)) < .05), 104), (next(q for q in N_ if abs(q["p"].x - (H.x - .30)) < .05 and abs(q["p"].z - (H.z + .610)) < .05), 109)): n["t"] = t; n["dy"] = -1.0 if t == 104 else -.75
HN = Slab("hero", .25, .25, YM[9], YB, 6, 12, ol=.007); HN.o.rotation_mode = "QUATERNION"
def wr_(n):
    def fn(d, S):             # the first n letters of the word, exactly where note 9 has them
        _base(d, S); h = int(S[1] * 1.12); ft = ImageFont.truetype(FONT, int(h * .255)); ws = [d.textlength(c, font=ft) for c in "OOPS"]; g = h * .035; x = (S[0] - sum(ws) - 3 * g) / 2
        for c, a in list(zip("OOPS", ws))[:n]: d.text((x + a / 2, h / 2), c, font=ft, fill="#d8283a", anchor="mm"); x += a + g
    return fn
PAD = _em("pad"); hb("padb", .19, .19, .035, (0, 0, 0), mt("padm", YEL), .004, .006, PAD); PT = [box(f"padt{i}", .182, .006, .182, (0, -.0205, 0), m) for i, m in enumerate([YBL] + [paper(f"sn_wr{i}", tex(f"sn_wr{i}", (360, 360), wr_(i))) for i in (1, 2, 3, 4)])]; [(uvplane(q), setattr(q, "parent", PAD)) for q in PT]; bpy.data.objects["padb"].scale = (1, .19 / .19, 1); bpy.data.objects["padb"].rotation_euler = (math.pi / 2, 0, 0)
PEN = _em("pen"); hrod("pna", V((0, 0, .02)), V((0, 0, .17)), .0115, mt("pncl", "#2f9fe8"), .005, PEN); lth("pnb", [(0, -.012), (.0115, .022), (0, .022)], mt("pntip", "#ffe9c0"), ol=.004, par=PEN); lth("pnc", [(0, .17), (.0125, .17), (.0125, .195), (0, .195)], mt("rubber", "#ff7f9f"), ol=.004, par=PEN); PEN.rotation_mode = "QUATERNION"
WK = worker(); WP = Wipe("wp", "note", (-.35, 1.), .5)
FACE = V((PX, PY - .2, 1.17))
# ---------------- camera
CK = [(0, (-.02, -1.12, 1.22), (.245, .66, 1.13), 52), (26, (-.03, -1.22, 1.20), (.235, .66, 1.09), 52), (60, (-.02, -1.36, 1.18), (.20, .66, 1.08), 52), (92, (.10, -1.70, 1.20), (.20, .66, 1.06), 52), (118, (.20, -2.35, 1.30), (.16, .66, 1.15), 52), (134, (.12, -3.05, 1.42), (.12, .66, 1.25), 52), (146, (.10, -3.20, 1.44), (.12, .66, 1.26), 52)]
CE = [(1047, (.56, -2.30, 1.36), (.26, .66, 1.16), 52), (1075, (.30, -1.62, 1.20), (.30, .66, 1.03), 52), (1100, (.02, -1.36, 1.17), (.20, .66, 1.05), 52), (1128, (-.02, -1.52, 1.20), (.19, .66, 1.08), 52), (1156, (-.02, -1.38, 1.19), (.23, .66, 1.08), 52), (LOOP, *CK[0][1:]), (LOOP + 26, *CK[1][1:])]
# ---------------- the hero note: (frame, upper edge, tilt x / y / z)
F0 = [(5, H, (0, 0, 0), 0), (11, V((.0, .70, 1.17)), (-.5, .25, .1), 0), (18, V((-.13, .02, 1.33)), (-.75, -.45, -.1), 0), (24, V((-.10, -.10, 1.18)), (-.2, .40, .1), 0), (30, V((.02, .16, 1.10)), (.1, -.35, .0), 0), (36, V((.10, .34, 1.02)), (-.1, .0, .0), 0)]      # flutters out to the lens and round into the hand
F1 = [(1139, H, (0, 0, 0), 0), (1145, V((.0, .66, 1.18)), (-.5, .25, .1), 0), (1150, V((-.05, .26, 1.12)), (-.6, -.35, -.1), 0), (1155, V((.10, .34, 1.02)), (-.1, 0., 0.), 0)]
def path(f, K): q = campath(f, K); return V(q[:3]), Euler(q[3:6]).to_quaternion()
def slap(f, a, b, grabbed):
    """hand and note from the front of his body to the wall between the frames a and b; returns (note place, turn, hand)"""
    u = ss((f - a) / (b - a)); p0 = V((.10, .34, 1.02)); p = p0.lerp(H, u) + V((0, -.10 * math.sin(math.pi * u), .05 * math.sin(math.pi * u))); return p, Euler((-.1 * (1 - u), 0, 0)).to_quaternion(), p + V((.05, -.026, -.030))
def anim(f):
    end = f > 900; g = f - LOOP if f >= 1168 else f; w = math.sin(f * .33); on = -30 <= g < 144
    # ---------------- all the others
    for n in N_:
        t = g - n["t"] if not end else -1
        if t <= 0:
            tr = .06 * math.sin(f * 1.7 + n["sd"]) * ss((t + 9) / 8) if t > -9 and not end else 0; put(n["o"], n["p"], Euler((-abs(tr), n["r"] + tr * .6, 0)).to_quaternion())
        else: p, q, u = leaf(t, n["p"], .024, n["sd"], n["dx"], n["dy"], .05 if n["near"] else .16, .0110, .085, 0); q = Euler((-.10 * ss(t / 6), .22 * math.sin(t * .24 + n["sd"]) * ss(t / 6), 0)).to_quaternion().slerp(q, ss((u - .70) / .30)) if n["near"] else q; put(n["o"], p, Euler((0, n["r"] * (1 - u), 0)).to_quaternion() @ q)
    # ---------------- the worker and the hero note
    ph, pen, pad = None, 0, 0; W_ = WK.w; WK.at(PX, PY, -10); rl, rr = W_((.19, -.05, .56)), W_((-.19, -.05, .56)); q0 = Euler((0, 0, 0)).to_quaternion(); c, top, tw, wv = .42, 0, .3, 0; hp, hq = H, q0
    if on:
        yaw = key(g, (-24, -14), (0, -14), (30, -6), (40, -14), (50, -58), (57, -58), (64, -8), (78, -8), (86, -20), (94, -30), (102, 16), (112, -4)); ex = pick(g, "skeptical", (-7, "bs_huh"), (14, "tn_cross"), (30, "angry"), (47, "ck_strain"), (54, "smile"), (66, "smile"), (71, "tn_down"), (80, "bored"), (94, "bs_huh"), (103, "worried"), (110, "nervous"), (118, "pt_scream"))
        hy = key(g, (-20, -.10), (0, -.35), (12, -.20), (26, -.15), (38, -.1), (50, .45), (58, .35), (66, 0), (74, -.35), (86, .05), (94, -.35), (103, .25), (112, .0)); nod = key(g, (-20, .02), (0, .0), (20, -.02), (34, .14), (48, .02), (68, .0), (76, .24), (90, .08), (103, -.06), (116, -.06)); WK.at(PX, PY, yaw)
        gr = ss((g - 27) / 9); back = ss((g - 42) / 9); hold = 34 <= g < 53; go = ss((g - 55) / 8)
        # hands: hips -> grab -> wall -> hips -> cheeks -> up in the air
        hipL, hipR = W_((.20, -.10, .66)), W_((-.20, -.10, .66)); sh = ss((g + 22) / 7) * (1 - ss((g + 5) / 9)); hl = hipL.lerp(W_((.33, -.16, .92 + .02 * w)), sh); hr = hipR.lerp(W_((-.31, -.16, .90 - .02 * w)), sh)
        if g < 5: top = 1.1 * ss((g + 9) / 13); c = .42 + .5 * ss((g + 9) / 13); hp = H + V((0, -.004 * top, 0)); hq = Euler((-.10 * ss(g / 5), 0, 0)).to_quaternion(); wv = 0
        elif g < 36: hp, hq = path(g, F0); u = (g - 5) / 31; c = .92 - .35 * u + .22 * math.sin(g * .55); top = 1.1 * (1 - ss(u * 2)); wv = .03
        elif g < 53: hp, hq, h_ = slap(g, 42, 51, 1); c = .5; hr = h_
        elif g < 74: d_ = ss((g - 63) / 10); c = .42 + .7 * d_; top = 1.2 * d_
        else: hp, hq, _ = leaf(g - 74, H, .026, 5, -.10, -.62, .10, .0062, .055); c = 1.1 - .5 * ss((g - 76) / 25)
        if g >= 24 and g < 36: hr = hr.lerp(V((.12, .31, .98)), gr)
        if g >= 53: hr = slap(51, 42, 51, 1)[2].lerp(hipR, go)
        pr = ss((g - 84) / 8) * (1 - ss((g - 97) / 7)); hr = hr.lerp(W_((-.27, -.20, 1.02)), pr); fr = ss((g - 116) / 4); hl = hl.lerp(W_((.31, -.17, 1.12 + .05 * math.sin(g * .9))), fr); hr = hr.lerp(W_((-.31, -.17, 1.12 - .05 * math.sin(g * .9))), fr); nv = ss((g - 104) / 5) * (1 - fr); hl = hl.lerp(W_((.10, -.24, .74)), nv); hr = hr.lerp(W_((-.10, -.24, .74 + .01 * shake(g))), nv)
        WK.pose(f, ex, armL=hl, armR=hr, head_yaw=hy, head_nod=nod, head_tilt=.05 * math.sin(f * math.tau / 82) + .10 * sh, lean=.03 + .05 * back * (1 - go), squash=1 + .05 * bump(g, 51, 4) + .07 * bump(g, 119, 5), nb=g > 100 or -12 < g < 14)
    else:                                # writes OOPS, sticks it up proudly, it falls
        wr = 1 - ss((f - 1094) / 6); yaw = key(f, (1049, 12), (1090, 6), (1099, 0), (1108, -58), (1114, -58), (1122, -4), (1168, -14)); ex = pick(f, "ip_sly", (1066, "smile"), (1093, "tn_glad"), (1106, "smile"), (1118, "dl_joy"), (1134, "smile"), (1140, "pt_ooh"), (1147, "tn_cross"), (1155, "bored"), (1165, "skeptical")); wt = f < 1093
        hy = key(f, (1049, -.05), (1096, 0), (1108, .45), (1115, .40), (1124, 0), (1134, 0), (1140, -.40), (1150, -.15), (1158, .35), (1166, .0), (1169, -.10)); nod = key(f, (1049, .20), (1088, .20), (1095, .0), (1112, .0), (1124, -.05), (1140, .0), (1152, .14), (1160, .02)); WK.at(PX, PY, yaw)
        if f >= 1146: yaw = key(f, (1146, -4), (1154, -14), (1161, -52), (1164, -52), (1168, -24)); WK.at(PX, PY, yaw)
        hipL, hipR = W_((.20, -.10, .66)), W_((-.20, -.10, .66)); pc = W_((.075, -.255, .775)); a = f * .95; R3 = Matrix.Rotation(WK.yaw, 3, "Z"); tip = pc + R3 @ V((-.035 + .045 * math.sin(a) * 1., -.025, .018 + .030 * math.cos(a * .53)))
        hl = (pc + Matrix.Rotation(WK.yaw, 3, "Z") @ V((.100, .0, -.02))).lerp(hipL, ss((f - 1112) / 9)); pad = pen = 1 if f < 1122 else 0; hl = pc + R3 @ V((.100, .0, -.02)); hl = hl.lerp(W_((.30, .02, .74)), ss((f - 1111) / 6)).lerp(W_((.10, .19, .72)), ss((f - 1115) / 6)).lerp(hipL, ss((f - 1122) / 6)); hr = hr_ = tip + V((-.045, -.030, .060))
        if f < 1093: hp = V((0, 0, -9)); PEN.location = tip; PEN.rotation_quaternion = (hr - tip).to_track_quat("Z", "Y")
        elif f < 1139:                   # tears it off, shows it, up on the wall
            u = ss((f - 1093) / 6); s1 = pc + Matrix.Rotation(WK.yaw, 3, "Z") @ V((0, -.035, .095)); sw = V((.10, .34, 1.02)); hp = s1.lerp(sw, u); hq = Euler((-.05, 0, WK.yaw * (1 - u))).to_quaternion(); c = .25 + .25 * u; k_ = lerp(.78, 1, u)
            hr = (hp + V((-.03, -.028, -.045))) if f > 1096 else hr.lerp(hp + V((-.03, -.028, -.045)), ss((f - 1092) / 4))
            if f >= 1101: hp, hq, hr = slap(f, 1101, 1109, 1); c = .45
            if f >= 1113: hr = slap(1109, 1101, 1109, 1)[2].lerp(hipR, ss((f - 1113) / 8)); d_ = ss((f - 1127) / 12); c = .42 + .6 * d_; top = 1.15 * d_
        elif f < 1155: hp, hq = path(f, F1); c = .8 + .2 * math.sin(f * .6); top = .8 * (1 - ss((f - 1139) / 8)); hr = hipR.lerp(V((.12, .31, .98)), ss((f - 1146) / 8))
        else: hp, hq, h_ = slap(f, 1155, 1162, 1); c = .5 - .08 * ss((f - 1162) / 5); hr = h_ if f < 1163 else h_.lerp(W_((-.20, -.10, .66)), ss((f - 1163) / 5))
        if f >= 1163: hl = hl.lerp(W_((.33, -.16, .92)), ss((f - 1167 + 1) / 12))
        WK.pose(f, ex, armL=hl, armR=hr, head_yaw=hy, head_nod=nod, head_tilt=.05 * math.sin((f - LOOP) * math.tau / 82) + .07 * math.sin(f * .16) * wr, lean=.03, squash=1 + .05 * bump(f, 1110, 4) + .04 * bump(f, 1163, 3), bob=.02 * abs(math.sin((f - 1118) * .3)) * ss((f - 1118) / 4) * (1 - ss((f - 1130) / 5)), nb=True)
    if f >= 1093 or not end: HN.bend(c, tw, top, wv, f * .6); k_ = .74 + .26 * ss((f - 1093) / 6) if end and f < 1100 else 1.; put(HN.o, hp, hq, k_)
    else: show(HN.o, 0)
    show(PAD, pad); show(PEN, pen)
    if pad: 
        PAD.location = pc if f < 1111 else hl + R3 @ V((-.10, 0, .02)); PAD.rotation_euler = (-.35 * (1 - ss((f - 1111) / 8)), 0, WK.yaw); nl = 0 if f >= 1093 else sum(f >= t for t in (1064, 1073, 1081, 1089)); [show(q, 1 if i == nl else 0) for i, q in enumerate(PT)]
        if f >= 1093: lay = ss((f - 1092) / 5); m_ = Matrix.Translation(PAD.location) @ PAD.rotation_euler.to_matrix().to_4x4(); PEN.location = tip.lerp(m_ @ V((.066, -.040, -.066)), lay); PEN.rotation_quaternion = (hr_ - tip).to_track_quat("Z", "Y").slerp(m_.to_quaternion() @ Euler((0, -.785, 0)).to_quaternion(), lay)
    if end: camk(f, CE, 6, V((.2, .55, 1.1)))
    else: camk(f, CK, 6, V((.2, .55, 1.1)))
    if end: WP.set(f, 1049)
    else: WP.set(f, 144)
KICKS += [(51, .35), (119, .8), (1109, .35), (1162, .3)]
if __name__ == "__main__": run2(anim)
