# The palace, 535-826. "Then came 1840. Queen Victoria is getting married! Everyone expects silver, and a big royal robe. And she walks in, in WHITE! Some people actually complained."
# One long hall, one camera: down from the banner, past the silver gown and the robe, to the doors, to the statue.
import os; os.environ["BLIGHT"] = "court"
from wkit import *; from wkit import _em, _hull
F0, F1 = 535, 826; CAME, VIC, SILV, ROBE, OPEN, WHITE, COMP = 547, 590, 656, 703, 716, 755, 803
YB, XW = 4.3, 3.3; BZ = 2.95
# ---------------- hall
def marble(d, S):
    w, h = S; n = 4; q = w / n
    for i in range(n):
        for j in range(n): d.rectangle((i * q, j * q, i * q + q, j * q + q), fill=("#fff0dc", "#7ab8d8")[(i + j) % 2], outline="#c8a884", width=6)
def silk(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#c8384a"); q = w / 5
    for i in range(5):
        for j in range(5): x, y = (i + .25 + .5 * (j % 2)) * q, (j + .5) * h / 5; d.polygon([(x, y - 60), (x + 34, y), (x, y + 60), (x - 34, y)], fill="#d84c5a"); d.ellipse((x - 10, y - 10, x + 10, y + 10), fill="#ffc86a")
wb("floor", 9, 14, .1, (0, 0, -.05), wt("marb", tex("wd_marb", (1000, 1000), marble)), 2.2, c="noline"); SILK = wt("silk", tex("wd_silk", (1000, 1000), silk)); IV = wm("ivory", "#fff2dc", shade=(.76, .70, .88)); RD = wm("carp", "#d8283a", shade=(.62, .44, .66))
wb("carpet", 1.16, 12, .04, (0, -.4, 0), RD, None, c="noline"); [hb(f"carb{s}", .07, 12, .05, (s * .58, -.4, .004), GOLDM, .008, 0) for s in (-1, 1)]
DW, DH = .66, 2.36
for s in (-1, 1): wb(f"bw{s}", XW - DW + .2, .3, 7, (s * (DW + (XW - DW + .2) / 2), YB + .15, 3.5), SILK, 2.0, c="noline"); wb(f"sw{s}", .3, 15, 7, (s * (XW + .15), -2, 3.5), SILK, 2.0, c="noline"); hb(f"bd{s}", XW - DW, .12, .62, (s * (DW + (XW - DW) / 2 + .12), YB - .03, .31), IV, .02, .012); hb(f"sd{s}", .12, 14, .62, (s * (XW - .03), -2, .31), IV, .02, .012); hb(f"sc{s}", .4, 14, .26, (s * (XW - .1), -2, 5.3), IV, .05, .013)
wb("bwt", 2 * DW + .2, .3, 7 - DH, (0, YB + .15, DH + (7 - DH) / 2), SILK, 2.0, c="noline"); hb("bc", 2 * XW, .4, .26, (0, YB - .1, 5.3), IV, .05, .013); wb("ceil", 8, 15, .2, (0, -2, 6.0), wm("cceil", "#4a56a8"), None, c="noline")
LIT = T.flat("wd_light", "#ffdc84", 1.15); wb("light", 3.2, .1, 4, (0, YB + 1.9, 1.6), LIT, None, c="noline"); [wb(f"lj{s}", .1, 1.8, 4, (s * 1.25, YB + 1.2, 1.6), T.flat("wd_light2", "#ffcf70", 1.08), None, c="noline") for s in (-1, 1)]; wb("ltop", 3, 1.8, .1, (0, YB + 1.2, 2.9), T.flat("wd_light2", "#ffcf70", 1.08), None, c="noline")
tubeobj("dfr", [V((x, YB - .05, z)) for x, z in ((-DW - .05, 0), (-DW - .05, DH + .05), (DW + .05, DH + .05), (DW + .05, 0))], .075, GOLDM, .014, None, 10); DR_ = []
for s in (-1, 1):
    e = _em(f"door{s}"); e.location = (s * DW, YB + .02, 0); hb(f"dr{s}", DW - .004, .07, DH + .02, (-s * DW / 2, 0, DH / 2 + .01), IV, .004, 0, e); wb(f"dl{s}", .010, .08, DH + .01, (-s * (DW - .007), 0, DH / 2 + .005), INKT, None, c="noline").parent = e; s < 0 and setattr(wb("dgap", .036, .03, DH + .01, (DW, 0, DH / 2 + .005), INKT, None, c="noline"), "parent", e); [hb(f"dp{s}{i}", DW - .20, .03, h, (-s * DW / 2, -.045, z), wm("dpan", "#8fc8e8"), .012, .008, e) for i, (z, h) in enumerate(((.50, .66), (1.55, 1.16)))]; ell_(f"dk{s}", (.045,) * 3, (-s * (DW - .09), -.075, 1.0), GOLDM, .008, e); DR_.append(e)
# balcony with the banner
hb("bal", 3.5, .95, .16, (0, YB - .45, BZ - .08), IV, .03, .013); hb("balr", 3.5, .10, .09, (0, YB - .88, BZ + .58), GOLDM, .02, .010); [lth(f"bs{i}", [(0, 0), (.035, 0), (.055, .16), (.028, .34), (.04, .54), (0, .54)], IV, (-1.65 + .30 * i, YB - .88, BZ), .008, None, 14) for i in range(12) if abs(-1.65 + .30 * i) > .52]; [lth(f"bco{s}", [(0, 0), (.10, 0), (.07, .20), (.15, .48), (0, .48)], GOLDM, (s * 1.45, YB - .20, BZ - .64), .010, None, 20) for s in (-1, 1)]
def bann(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#2f5fd0"); d.rectangle((30, 30, w - 30, h - 30), outline="#ffd23f", width=18); word(d, (w, h), "1840", "#fff6dc", .34, .03, -.035)
BNT = wt("bann", tex("wd_bann", (1000, 900), bann)); BN = Skin("bann", 28, 14, BNT, closed=False, ol=.011, uv=True, t=.012); BNH = [ell_(f"bnk{s}", (.06,) * 3, (s * .60, YB - 1.02, BZ + .66), GOLDM, .009) for s in (-1, 1)]; hrod("bnr", V((-.60, YB - 1.02, BZ + .66)), V((.60, YB - 1.02, BZ + .66)), .022, GOLDM, .008)
# pillars, chandeliers, swags
for s in (-1, 1):
    for i, y in enumerate((3.75, 1.2, -1.4, -4.0)): lth(f"pi{s}{i}", [(0, 0), (.25, 0), (.25, .22), (.18, .30), (.165, 4.7), (.25, 4.85), (.27, 5.15), (0, 5.15)], wm("pilr", "#5fb0a0", gloss=.3), (s * (XW - .32), y, 0), .014, None, 28); [torus(f"pr{s}{i}{k}", .19, .035, (s * (XW - .32), y, z), (0, 0, 0), GOLDM, c="noline", seg=28) for k, z in enumerate((.32, 4.68))]
for i, (x, y) in enumerate(((-1.7, 2.0), (1.7, 2.0), (-1.7, -1.6), (1.7, -1.6))):
    e = _em(f"ch{i}"); e.location = (x, y, 3.75); lth(f"cha{i}", [(0, -.30), (.05, -.26), (.10, -.16), (.04, -.04), (.12, .06), (.04, .20), (.012, .30), (.012, 2.2), (0, 2.2)], GOLDM, (0, 0, 0), .009, e, 18); torus(f"chr{i}", .42, .024, (0, 0, .0), (0, 0, 0), GOLDM, c="noline", seg=36).parent = e
    for k in range(8): a = k * math.tau / 8; lth(f"cw{i}{k}", [(0, 0), (.028, 0), (.028, .15), (0, .15)], wm("wax", "#fff8e8"), (.42 * math.cos(a), .42 * math.sin(a), .02), .006, e, 10); q = ell_(f"cf{i}{k}", (.026, .026, .050), (.42 * math.cos(a), .42 * math.sin(a), .215), T.flat("wd_flame", "#ffdf70", 1.35), .005, e, None, 12, 8); q.visible_shadow = False
for i in range(3): garland(f"gg{i}", (-1.75 + 1.17 * i, YB - .95, BZ - .10), (-.58 + 1.17 * i, YB - .95, BZ - .10), .20, 1.05, ("#ffffff", "#ffd23f", "#ff8fb0")) if i != 1 else None
for i, x in enumerate((-2.35, 2.35)): framed(f"pc{i}", tex(f"wd_pc{i}", (500, 640), (lambda i: lambda d, S: [grad(d, S, "#6fb8e8", "#cfeaf8", "#f8e8b8"), d.ellipse((-100, 380, 420, 800), fill="#5aa85a"), d.ellipse((200, 430, 700, 900), fill="#7ac06a"), d.rectangle((300, 300, 380, 470), fill="#e8c890"), d.polygon([(285, 300), (340, 220), (395, 300)], fill="#c8503f"), d.ellipse((90, 90, 190, 140), fill="#ffffff")])(i)), .8, 1.05, (x, YB, 1.85))
# silver gown and the robe on their stands
SV = Form("sil", (-.80, -.55, .10), "#c4cede", "#8fa0c0", 1.18, True, True, 1.02); lth("silp", [(0, 0), (.44, 0), (.44, .10), (0, .10)], wm("plin", "#3f9a9a", gloss=.3), (-.80, -.55, 0), .012, None, 44, False); SVS = [ell_(f"svd{i}", (.016, .010, .016), SV.world(.25 + .17 * math.sin(i * 2.4), .15 + .055 * i, .006)[0], wm("svdi", "#ffffff", gloss=.7), .004, None, None, 10, 6) for i in range(14)]
RB = _em("robe"); RB.location = (.84, -.55, .10); lth("robp", [(0, 0), (.52, 0), (.52, .10), (0, .10)], wm("plin", "#3f9a9a", gloss=.3), (.84, -.55, 0), .012, None, 44, False); lth("robb", [(0, 0), (.14, 0), (.10, .60), (.15, .86), (.06, .98), (.05, 1.06), (0, 1.06)], wm("robin", "#ffc23a"), (0, 0, 0), .009, RB, 24)
G = []; NA = 60
for z, r in ((1.04, .12), (.98, .20), (.84, .27), (.60, .33), (.35, .40), (.12, .46), (.03, .48)): G.append([V((r * math.sin(a) * (1 + .05 * math.cos(a * 13) * (z < .7)), -r * .88 * math.cos(a) * (1 + .05 * math.cos(a * 13) * (z < .7)), z)) for a in (D2(16) + (math.tau - 2 * D2(16)) * i / NA for i in range(NA + 1))])
grid_obj("robe_", G, wm("robev", "#8a2fb0", shade=(.58, .44, .72)), ol=.011, par=RB, two=.016); ERM = wm("erm", "#fffaf0", shade=(.78, .76, .92)); [tubeobj(f"robe{k}", [g[i] + V((0, -.014, 0)) for g in G], .046, ERM, .008, RB, 12) for k, i in enumerate((0, NA))]; tubeobj("robeh", G[-1], .045, ERM, .008, RB, 12)
q = lth("robc", [(.10, 1.08), (.20, 1.03), (.31, .93), (.335, .84), (.30, .82), (.20, .95), (.10, 1.02)], ERM, (0, 0, 0), .010, RB, 44); q.scale.y = .9
def onc(a, z, r): return (r * math.sin(a), -r * .9 * math.cos(a) - .004, z)
[ell_(f"rs{i}{j}", (.010, .008, .020), onc(D2(-84 + 28 * i + 14 * j), (.985, .895)[j], (.262, .338)[j]), INKT, 0, RB, None, 10, 6) for i in range(7) for j in (0, 1)]
for k, i in enumerate((0, NA)): [ell_(f"rt{k}{j}", (.009, .008, .018), lerpv + V((0, -.060, 0)), INKT, 0, RB, None, 10, 6) for j, lerpv in enumerate((G[2][i], G[3][i], G[4][i], G[5][i]))]
CRN = _em("crn"); CRN.parent = RB; CRN.location = (0, 0, 1.07); ell_("crnp", (.13, .13, .05), (0, 0, .02), wm("velv", "#d8283a"), .008, CRN); lth("crnb", [(.105, .05), (.115, .05), (.115, .11), (.105, .11)], GOLDM, (0, 0, 0), .007, CRN, 36); [ell_(f"crg{i}", (.018, .010, .018), (.117 * math.sin(a), -.117 * math.cos(a), .08), wm("gem" + c[1:], c, gloss=.6), .004, CRN, (0, 0, a), 12, 8) for i, (a, c) in enumerate((D2(-120 + 40 * j), ("#f0202e", "#2fb8c8")[j % 2]) for j in range(7))]; [tubeobj(f"cra{i}", [V((.108 * math.cos(b) * c_, .108 * math.sin(b) * c_, .11 + .11 * math.sin(math.pi * t))) for t, c_ in ((j / 10, 1 - 2 * j / 10) for j in range(11))], .012, GOLDM, .005, CRN) for i, b in enumerate((0, math.pi / 2))]; ell_("crt", (.028,) * 3, (0, 0, .245), GOLDM, .006, CRN)
finish_uv()
for o in bpy.data.objects:                          # the daylight comes in over the walls: they throw no shadow into the hall
    if o.name.split("_")[0].rstrip("0123456789-") in ("ceil", "sw", "sc", "sd") or o.name.startswith(("ceil", "sw1", "sw-1", "sc1", "sc-1")): o.visible_shadow = False
# ---------------- cast
VI = victoria(); GU = [lord(0), woman("la", "#2f9f8a", "#8a4a26", 14, "#ffe08a", "#ffe08a", "up", .94), lord(1), lord(3), woman("lb", "#ff8a3a", "#33262e", 20, "#fff0c8", "#fff0c8", "bun", .94), lord(2)]; GP = [(-.70, 2.2), (-1.45, 1.0), (-1.05, 3.05), (1.45, 1.35), (1.0, 2.05), (1.05, 3.05)]; MON = monocle(GU[0].ch)
SE = [servant("s0", 0)]; HE = [Act(Char(f"he{i}", shirt="#3f56c8", hair="#5a3526", hair_style="none"), 5 + 9 * i) for i in (0, 1)]; [bighat(a.ch, "#24388a", "#ffc62e", "#ffffff") for a in HE]; [buttons(a.ch) for a in HE]
LC = lord(1, "lc", 9); ST_ = woman("stt", "#b8c0d4", "#a8b0c8", 3, None, "#a8b0c8", "bun", 1.0, 1.0, collar=False, skin="#c8d0e0"); wreath(ST_.ch, .60, 1.14, 11, "#b8c0d4", "#a8b0c8", "#98a2bc"); PDZ = .42; hb("ped", .82, .74, .34, (2.42, .55, .17), IV, .02, .012); hb("ped2", .90, .82, .08, (2.42, .55, .38), GOLDM, .02, .011)
def trumpet(n):
    e = _em(n); hrod(n + "a", V((0, .0, 0)), V((0, -.50, 0)), .013, GOLDM, .006, e); lth(n + "b", [(.013, 0), (.022, .05), (.045, .10), (.095, .145), (.090, .150), (.03, .10), (0, .09)], GOLDM, (0, -.48, 0), .007, e, 26, rot=(math.pi / 2, 0, 0)); ell_(n + "m", (.022, .012, .022), (0, 0, 0), GOLDM, .005, e, None, 14, 8); return e
TP = [trumpet(f"tp{i}") for i in (0, 1)]; NT = [note(f"nt{i}", c) for i, c in enumerate(("#ffe04a", "#ffffff", "#ffe04a", "#ffb0c8"))]; ST = stars(9); SK_ = stars(6, "sk", "#ffffff"); PT = petals(26, "pp", ("#ffffff", "#ffe08a", "#ffc0d0")); GLW = glow("dgl", (0, YB - .30, 1.3), 1.5, "#fff2b8", .75)
PATH = [(520, (.16, -2.75, 3.55), (.02, 4, 3.62), 45), (548, (.0, -2.45, 3.50), (0, 4, 3.52), 45), (562, (-.02, -2.75, 3.05), (0, 3.6, 2.98), 45), (580, (-.05, -4.0, 1.95), (0, 1.8, 1.55), 45), (592, (-.08, -4.6, 1.60), (0, 1.2, 1.26), 45), (614, (-.12, -4.9, 1.45), (-.04, .8, 1.12), 45), (640, (-.55, -4.5, 1.28), (-.52, .0, .98), 45), (662, (-.60, -4.2, 1.20), (-.62, -.3, .92), 45), (690, (.62, -4.3, 1.20), (.66, -.3, .93), 45), (704, (.56, -4.4, 1.22), (.58, 0, .98), 45), (720, (.05, -4.3, 1.32), (.03, 2.2, 1.15), 45), (738, (.0, -3.0, 1.22), (.0, 2.8, 1.05), 45), (756, (.0, -1.75, 1.10), (.0, 2.2, .90), 45), (767, (.04, -1.35, 1.14), (-.40, 1.9, .96), 45), (780, (.85, -3.0, 1.40), (.90, .9, 1.08), 45), (792, (1.80, -3.45, 1.30), (1.98, .5, 1.10), 45), (812, (2.02, -3.05, 1.25), (2.03, .5, 1.12), 45), (840, (2.12, -2.7, 1.25), (2.08, .5, 1.16), 45)]
def vic_y(f): u = clamp((f - 717) / 57); return lerp(5.15, 1.80, 1 - (1 - u) ** 1.35)
def vict(f):
    y = vic_y(f); d = 5.15 - y; m = ss((f - 716) / 3) * (1 - ss((f - 768) / 6)); w = math.sin(f * .15); wv = ss((f - WHITE - 2) / 6) * (1 - ss((f - 776) / 6)); aL = V((.13, -.27, .74)).lerp(V((.38, -.20, 1.02 + .03 * math.sin(f * .7))), wv); steps(VI, f, 0, y, 0, d, m, expr="smile" if f < WHITE - 1 else "dl_joy" if f < 780 else "rm_adore", armL=tuple(aL), armR=(-.13, -.27, .74), head_tilt=.06 * w, head_yaw=.18 * math.sin((f - 720) * .10) * (f < 752), vs=.02 * w, nb=False)
    FLW.location = wpt(VI, (0, -.32, .76)); FLW.rotation_euler = (.3, .06 * w, 0)
FLW = _em("bq"); blob("bqb", [((.05 * math.cos(a), .045 * math.sin(a), .02), (.05, .05, .045), O_) for a in (math.tau * k / 6 for k in range(6))], wm("leaf4fae5a", "#4fae5a"), .008, FLW); [ell_(f"bqf{i}", (.034, .032, .032), (.055 * math.cos(a) * k, -.030 + .040 * math.sin(a) * k * .5, .055 + .040 * math.sin(a) * k), wm("blowhite", "#ffffff", shade=(.82, .78, .94)), .0055, FLW, None, 14, 10) for i, (a, k) in enumerate([(0, 0)] + [(math.tau * j / 6, 1) for j in range(6)])]
def guests(f):
    v = V((0, vic_y(f), 1.0)); jw = f - WHITE
    for i, (a, (x, y)) in enumerate(zip(GU, GP)):
        s = 1 if x < 0 else -1; w = math.sin(f * .13 + 1.7 * i); dl = 1.2 * (i % 3); dr = ss((f - 640) / 8) * (1 - ss((f - 706) / 8)); o = ss((f - 708 - dl) / 9); j = ss((jw - dl) / 5); a.at(x, y, s * (36 + 40 * o * (1 - j) - 14 * j))
        k = facep(a, v) if o > .5 else dict(head_yaw=s * -.05, head_nod=0.); tg = V((-.80, -.55, .9)) if f < 678 else V((.84, -.55, 1.)); q = facep(a, tg); hy = lerp(lerp(.08 * w, clamp(q["head_yaw"], -.6, .6), dr), clamp(k["head_yaw"], -.75, .75), o * (1 - .72 * j) if o > .5 else 0)
        ex = ("smile", "happy", "smug", "happy", "tn_glad", "neutral")[i] if f < 584 + 4 * i else ("tn_glad", "hh_star", "happy", "smile", "happy", "smug")[i] if f < 710 + i else "ck_awe" if jw < dl else ("shock", "pt_huh", "bs_gape", "bs_gape", "shock", "pt_ooh")[i]
        cl = bump(f, VIC + 6 * i, 9) + (bump(f, 624 + 5 * i, 8)); aL = V((.21, -.10, .60 + .01 * w)).lerp(V((.10, -.28, .86 + .02 * math.sin(f * .9))), clamp(cl)).lerp(V((.33, -.16, .80)), j); aR = V((-.21, -.10, .60 - .01 * w)).lerp(V((-.08, -.28, .86 - .02 * math.sin(f * .9))), clamp(cl)).lerp(V((-.33, -.16, .80)), j)
        a.pose(f, ex, armL=tuple(aL), armR=tuple(aR), head_yaw=hy, head_nod=.06 * w * (1 - j), head_tilt=.05 * w, squash=1 + .05 * bump(f, WHITE + dl + 1, 4), lean=-.05 * j, bob=.012 * abs(math.sin(f * .3)) * clamp(cl)); a.cloth(sway=(.015 * w, 0)) if isinstance(a, WAct) else None
    bpy.context.view_layer.update(); M = GU[0].ch.head.matrix_world; t = f - WHITE - 5; r = M @ V((.092, -RY * 1.03, .035))
    if t <= 0: MON.location = r; MON.rotation_euler = M.to_euler()
    else: R0 = GU[0]; b = V((-.46, 1.72, .014)); u = min(1, t / 9); q = max(0, t - 9); MON.location = r.lerp(b, u) + V((0, 0, .35 * u * (1 - u) + .13 * abs(math.sin(q * .45)) * math.exp(-q / 5.))); MON.location.z = max(.014, lerp(r.z, .014, u * u) + .25 * u * (1 - u) + .16 * abs(math.sin(q * .45)) * math.exp(-q / 5.)); MON.rotation_euler = (M.to_euler().x + (math.pi / 2 - M.to_euler().x) * ss(u) + .25 * math.exp(-q / 6.) * math.sin(q) * (q > 0), 0, M.to_euler().z)
def people(f):
    w = math.sin(f * .16)
    for i, a in enumerate(SE):
        s = (-1, 1)[i]; t0 = (SILV, ROBE - 2)[i]; on = ss((f - t0 + 7) / 7); a.at((-1.55, 1.62)[i], (-.42, -.42)[i], -s * 22); h = V((-s * -.30, -.18, .95 + .03 * math.sin(f * .4))); pr = V((s * -.34, -.16, 1.0 + .02 * w)); rest = V((s * -.22, -.16, .66 + .03 * w)); hand = rest.lerp(pr, on); oth = V((s * .20, -.10, .58)); L = hand if s < 0 else oth; R = oth if s < 0 else hand; L, R = (hand, oth) if hand.x > 0 else (oth, hand)
        a.pose(f, "smile" if f < t0 - 2 else "laugh" if f < 722 else "ck_awe" if f < WHITE else "bs_gape", armL=tuple(L), armR=tuple(R), head_yaw=-s * -.25 if f < 712 else -s * -.7, head_tilt=.06 * w, bob=.03 * bump(f, t0, 6))
    for i, (a, tp) in enumerate(zip(HE, TP)):
        s = (-1, 1)[i]; bl = ss((f - 538) / 5) * (1 - ss((f - 566) / 8)); a.at(s * .92, YB - .42, s * 24, BZ); a.pose(f, "cc_whistle" if bl > .5 else "smile", armL=tuple(V((.24, -.14, .66)).lerp(V((.05, -.36, 1.02)), bl)), armR=tuple(V((-.20, -.16, .62)).lerp(V((-.05, -.30, 1.02)), bl)), head_nod=-.10 * bl, head_tilt=.04 * w, squash=1 + .03 * bump(f, CAME, 5), nb=True); bpy.context.view_layer.update(); M = a.ch.root.matrix_world; h = a.ch.hand_world("R"); q0 = Matrix.Rotation(1.15 * (1 - bl) - .10 * bl, 3, 'X'); tp.location = h + (M.to_3x3() @ (q0 @ V((0, .075, .012)))); tp.rotation_euler = (M.to_3x3() @ q0).to_euler()
    for i, o in enumerate(NT): t = (f - 541 - 5 * i) / 24; o.location = ((-1) ** i * (.58 + .20 * (i // 2)), YB - 1.12, BZ + 1.30 + .55 * t + .1 * (i // 2)); o.rotation_euler = (0, .2 * math.sin(f * .3 + i), 0); show(o, .9 * math.sin(math.pi * clamp(t)) ** .5 if 0 < t < 1 else 0)
def grumble(f):
    a = LC; w = math.sin(f * .55); t = f - 779; a.at(1.62, .42, 30); on = ss(t / 8); wag = V((.10, -.37, .98 + .05 * math.sin(f * .95))); ex = "tn_cross" if f < 762 else "angry" if f < 790 else ("angry", "bs_beg")[int((f - 790) // 9) % 2] if f < 812 else "pt_huh"; a.pose(f, ex, armL=tuple(V((.22, -.12, .62)).lerp(V((.30, -.22, .92 - .04 * w)), on)), armR=tuple(V((-.22, -.12, .62)).lerp(wag, on)), lean=.05 * on, head_nod=.05 * w * on, head_yaw=.34, bob=.012 * abs(w) * on, nb=True)
    s = ST_; tr = ss((f - 797) / 7); er = ss((f - COMP - 5) / 6); s.at(2.42, .55, -34, PDZ); s.pose(f, "neutral" if f < 788 else "skeptical" if f < 798 else "bored" if f < 811 else "pained", armL=tuple(V((.12, -.27, .70)).lerp(V((.275, -.03, 1.10)), er)), armR=tuple(V((-.12, -.27, .70)).lerp(V((-.275, -.03, 1.10)), er)), head_yaw=.95 * tr - .08 * ss((f - 786) / 6) * (1 - tr), head_nod=-.05 * tr, breathe=False, nb=True); s.cloth()
def anim(f):
    [show(o, 0) for o in (*ST, *SK_)]; vict(f); guests(f); people(f); grumble(f)
    op = ss((f - OPEN + 6) / 13); [setattr(e, "rotation_euler", (0, 0, s * 1.72 * -op)) for e, s in zip(DR_, (-1, 1))]; show(GLW, 0 if os.environ.get("FAST") else 1.5 * ss((f - OPEN + 5) / 10) * (1 - .45 * ss((f - 760) / 14)))
    u = np.linspace(0, 1, 28)[None]; v = np.linspace(0, 1, 14)[:, None]; dr = 1 - (1 - clamp((f - 537) / 9)) ** 2; dr = 1; BN.set(np.stack([lerp(-.52, .52, u) + 0 * v, YB - 1.045 - .018 * np.sin(u * 9 + f * .16) * v - .02 * v, BZ + .645 - .94 * v + 0 * u], 2))
    if f < 600: burst(ST, f, CAME, V((0, YB - 1.2, BZ + .20)), .72, .98, .085, 17) if f >= CAME else None
    elif f < 740: pass                              # the sparkles on the silver do it: stars round it would cross faces
    else: burst(ST, f, WHITE, V((0, vic_y(f) + .45, .80)), .55, .85, .08, 18)
    for i, o in enumerate(SK_): T_ = 26; q = ((f + 7 * i) % T_) / T_; k = int((f + 7 * i) // T_); r = random.Random(i * 77 + k); p, n = SV.world(.25 + r.uniform(-.16, .16), r.uniform(.1, .85), .05); o.location = p; show(o, .05 * math.sin(math.pi * q)) if 612 < f < 712 else None
    rain(PT, f, -.55, .55, .9, 3.3, 3.6, .026, 0, 2, lambda p: f > 726 and not (abs(p.x) < .42 and p.y < vic_y(f) + .1)) if False else [show(o, 0) for o in PT]
    glide(f, PATH, 0, 8, V((gpos(f, PATH)[3], (3.2 if f < 575 else lerp(3.2, 0, ss((f - 575) / 30))) if f < 712 else lerp(0, min(vic_y(f), 2.6), ss((f - 712) / 12)) if f < 772 else lerp(1.8, .4, ss((f - 772) / 14)), 1.)))
KICKS += [(CAME, .3), (ROBE, .2), (OPEN + 3, .3), (WHITE, .45)]
if __name__ == "__main__": run2(anim)
