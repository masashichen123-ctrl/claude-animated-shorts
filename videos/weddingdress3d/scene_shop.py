# The dressmaker's shop, 359-534. "But white? Are you crazy? White is expensive. One drop of soup, and it's OVER!"
# One set, one camera. The customer points at the white dress, the tailor faints on the cushions, the apprentice comes with his lunch.
import os; os.environ["BLIGHT"] = "shop"
from wkit import *; from wkit import _em, _hull
F0, F1 = 359, 534; WHITE, CRAZY, WHITE2, EXP, DROP, HIT = 362, 392, 422, 431, 467, 506; YB = 2.05
def boards(d, S):
    w, h = S; n = 8; r = random.Random(4)
    for i in range(n): d.rectangle((0, i * h / n, w, (i + 1) * h / n), fill=("#c8804a", "#d08a52", "#c07844")[i % 3], outline="#7e4a34", width=7); x = r.uniform(.1, .9) * w; d.line((x, i * h / n, x, (i + 1) * h / n), fill="#7e4a34", width=7)
def paper(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#7a5ac0"); q = w / 6
    for i in range(6): d.rectangle((i * q, 0, i * q + q * .5, h), fill="#8566cc")
    for i in range(6):
        for j in range(5): x, y = (i + .25 + .5 * (j % 2)) * q, (j + .5) * h / 5; d.polygon([(x, y - 26), (x + 17, y), (x, y + 26), (x - 17, y)], fill="#ffc86a")
wb("floor", 14, 9, .1, (.5, 0, -.05), wt("boards", tex("wd_boards", (1200, 1200), boards)), 2.6, c="noline"); wb("wall", 14, .3, 5.6, (.5, YB + .15, 2.8), wt("paper", tex("wd_paper", (1100, 1000), paper)), 2.2, c="noline"); TR_ = wm("strim", "#ffd9a0"); hb("skb", 14, .12, .26, (.5, YB - .02, .13), TR_, .02, .011); hb("cor", 14, .4, .22, (.5, YB - .08, 4.3), TR_, .05, .013)
SH_ = wm("shelf", "#a8603a", shade=(.60, .48, .66)); CC = ("#e8386a", "#ffc23a", "#2f9f8a", "#3f6fe0", "#ff8a3a", "#8a4ad0", "#5ab85a", "#d8303f", "#38b0d8", "#ff8fb8")
def rack(n, x0, w, sd):
    """shelves full of coloured rolls of cloth, ends to the front"""
    r = random.Random(sd); [hb(f"{n}p{s}", .09, .52, 3.05, (x0 + s * (w / 2 + .045), YB - .27, 1.525), SH_, .012, .011) for s in (-1, 1)]; hb(f"{n}bk", w, .04, 3.0, (x0, YB - .04, 1.5), wm("shback", "#6a3a30"), .005, 0); hb(f"{n}top", w + .30, .60, .10, (x0, YB - .29, 3.09), TR_, .02, .012)
    for j in range(5):
        z = .22 + .58 * j; hb(f"{n}s{j}", w - .02, .50, .055, (x0, YB - .27, z), SH_, .008, .009); k = int(w / .27); g = w / k
        for i in range(k):
            rr = .105 + .012 * r.random(); c = CC[(i * 3 + j * 4 + sd) % 10]; m = wm("rl" + c[1:], c); x = x0 - w / 2 + g * (i + .5); zc = z + .0275 + rr
            lth(f"{n}r{j}{i}", [(0, 0), (rr, 0), (rr, .40), (0, .40)], m, (x, YB - .55, zc), .009, None, 26, rot=(-math.pi / 2, 0, 0)); lth(f"{n}q{j}{i}", [(0, 0), (.034, 0), (.034, .05), (0, .05)], wm("core", "#fff0d8"), (x, YB - .572, zc), .006, None, 16, rot=(-math.pi / 2, 0, 0)); torus(f"{n}t{j}{i}", rr * .66, .007, (x, YB - .553, zc), X90, INKT, c="noline", seg=24, rs=6)
            if j < 4: lth(f"{n}u{j}{i}", [(0, 0), (rr * .9, 0), (rr * .9, .36), (0, .36)], wm("rl" + CC[(i + j * 3 + sd + 5) % 10][1:], CC[(i + j * 3 + sd + 5) % 10]), (x, YB - .50, zc + rr * 1.86), .008, None, 24, rot=(-math.pi / 2, 0, 0))
rack("ra", -1.62, 1.62, 1); rack("rb", 2.05, 1.89, 5)
# a round niche in the middle with a warm light behind the white dress
NI = lth("niche", [(0, 0), (.80, 0), (.80, .05), (0, .05)], T.flat("wd_niche", "#ffe6a0", 1.05), (.14, YB - .03, 1.72), 0, None, 56, rot=X90); torus("nich2", .82, .055, (.14, YB - .07, 1.72), X90, TR_, c="noline", seg=56).data; torus("nich3", .82, .070, (.14, YB - .03, 1.72), X90, INKT, c="noline", seg=56)
for i in range(16): a = math.tau * i / 16; o = bulb(f"nb{i}", (.14 + .82 * math.cos(a), YB - .14, 1.72 + .82 * math.sin(a)), .030)
FO = V((0, .14, .26)); lth("plin", [(0, 0), (.50, 0), (.50, .07), (.45, .07), (.45, .25), (0, .25)], wm("plin", "#3f9a9a", gloss=.3), (0, .14, 0), .012, None, 48, False); lth("plg", [(.40, .205), (.470, .205), (.470, .268), (.40, .268)], GOLDM, (0, .14, 0), .006, None, 48, False)
WD_ = Form("fw", FO, "#fffdf8", None, 1.06, True); GL = [glow(f"gl{i}", (0, .75 + .1 * i, .95), r, "#fff0b0", a) for i, (r, a) in enumerate(((.95, .45), (.6, .5)))]
q = lth("wroll", [(0, 0), (.13, 0), (.13, 1.05), (0, 1.05)], wm("gfffdf8", "#fffdf8"), (-.62, 1.05, .02), .010, None, 32); lth("wrollc", [(0, 1.0), (.045, 1.0), (.045, 1.16), (0, 1.16)], wm("core", "#fff0d8"), (-.62, 1.05, .02), .008, None, 18); torus("wrollt", .085, .007, (-.62, 1.05, 1.075), (0, 0, 0), INKT, c="noline", seg=24, rs=6)
# lamps, cushions, table with scissors
for i, x in enumerate((-1.1, 1.35)): hrod(f"lc{i}", V((x, .7, 5)), V((x, .7, 3.0)), .012, INKT, 0); lth(f"ls{i}", [(.05, .30), (.30, 0), (.28, -.01), (.03, .28)], wm("lsh", "#2f9f8a"), (x, .7, 2.72), .011, None, 32); o = ell_(f"lb{i}", (.09,) * 3, (x, .7, 2.73), T.flat("wd_lamp", "#fff0b0", 1.25), .007); o.visible_shadow = False
CX, CY = 1.02, .36
for i, (x, y, z, r, c, a) in enumerate(((.60, .05, .10, (.30, .30, .10), "#e8386a", 0), (1.12, .06, .10, (.33, .33, .10), "#ffc23a", .3), (.86, .10, .245, (.27, .27, .070), "#38b0d8", -.05), (1.42, .30, .10, (.26, .26, .10), "#8a4ad0", .2), (.95, .52, .12, (.30, .24, .12), "#5ab85a", 0))): blob(f"cu{i}", [((0, 0, 0), r, O_)] + [((sx * r[0] * .72, sy * r[1] * .72, 0), (r[0] * .30, r[1] * .30, r[2] * .75), O_) for sx in (-1, 1) for sy in (-1, 1)], wm("cu" + c[1:], c), .011, None).location = (CX + x, CY + y, z)
hb("tbt", .95, .55, .06, (-1.75, .85, .74), SH_, .02, .011); [hb(f"tbl{a}{b}", .07, .07, .72, (-1.75 + a * .40, .85 + b * .20, .36), SH_, .01, .009) for a in (-1, 1) for b in (-1, 1)]; hb("tbc", .42, .30, .07, (-1.62, .82, .805), wm("rle8386a", "#e8386a"), .025, .009); hb("tbd", .38, .28, .06, (-1.62, .83, .872), wm("rl38b0d8", "#38b0d8"), .025, .009)
finish_uv()
# ---------------- cast
CB = "#e8386a"; CU_ = woman("cs", CB, "#8a4a26", 5, "#ffd23f", "#fff0c8", "part", .96, nu=60); [ell_(f"cs_rb{s}", (.060, .026, .038), (s * .055, .19, .12), wm("g" + CB[1:], CB), .007, CU_.ch.head, (0, s * .3, 0)) for s in (-1, 1)]
TA = Act(Char("ta", shirt="#2f9f8a", hair="#4a2f2a", hair_style="mop"), 6); moust(TA.ch, "#4a2f2a", 1.05); braces(TA.ch, "#ffb52e"); tubeobj("tape", [V((s * x, y, z)) for s, x, y, z in ((-1, .070, -.150, -.02), (-1, .085, -.150, .07), (-1, .085, -.08, .165), (-1, .05, .09, .19), (1, .05, .09, .19), (1, .085, -.08, .165), (1, .085, -.150, .07), (1, .070, -.150, -.06))], .013, wm("tape", "#ffe04a"), .006, TA.ch.torso)
AP = Act(Char("ap", shirt="#ff8a3a", hair="#d9843a", hair_style="mop", scale=.86) if False else Char("ap", shirt="#ff8a3a", hair="#d9843a", hair_style="mop"), 12); scaled(AP, .90); buttons(AP.ch)
SOUP = wm("soup", "#ff8a1e", shade=(.82, .56, .52), gloss=.5); BO = _em("bowl"); lth("bo", [(0, 0), (.05, 0), (.055, .02), (.115, .07), (.130, .115), (.118, .115), (.10, .075), (0, .03)], wm("plate", "#ffffff", shade=(.76, .76, .94), gloss=.4), (0, 0, 0), .008, BO, 32); lth("bos", [(0, .085), (.113, .085), (.113, .098), (0, .100)], SOUP, (0, 0, 0), 0, BO, 32); SPN = _em("spn"); hrod("spnh", V((.29, 0, .03)), V((.05, 0, 0)), .010, GOLDM, .005, SPN); ell_("spnb", (.052, .036, .018), (0, 0, -.004), GOLDM, .006, SPN, None, 20, 12); q = ell_("spns", (.040, .027, .010), (0, 0, .012), SOUP, 0, SPN, None, 16, 10)
DR = lth("drop", [(0, -.036), (.022, -.030), (.034, -.010), (.032, .010), (.016, .040), (.004, .070), (0, .074)], SOUP, (0, 0, 0), .006, None, 24); ell_("drg", (.008, .005, .012), (-.013, -.028, .004), T.flat("wd_wht", "#ffffff", 1.1), 0, DR, None, 10, 8).visible_shadow = False
SP_ = [ell_(f"spd{i}", (.015, .015, .018), (0, 0, 0), SOUP, .005, None, None, 12, 8) for i in range(8)]; STN = Stain("stn", WD_, wm("soup2", "#f07a10", shade=(.86, .60, .52), gloss=.35), .25, .56); PS = _em("purse"); blob("pub", [((0, 0, 0), (.070, .052, .068), O_)], wm("purse", "#8a5236"), .008, PS); lth("pur", [(.030, .055), (.058, .088), (.050, .090), (.026, .058)], wm("purse", "#8a5236"), (0, 0, 0), .006, PS, 20); torus("put", .036, .010, (0, 0, .057), (0, 0, 0), GOLDM, c="noline", seg=20)
MO = _em("moth"); ell_("mob", (.010, .010, .026), (0, 0, 0), wm("mob", "#8a7a9a"), .005, MO, (.4, 0, 0), 12, 8); MW = []
for s in (-1, 1): e = _em(f"mow{s}"); e.parent = MO; o = ell_(f"mw{s}", (.032, .006, .030), (s * .032, 0, .010), wm("mow", "#e8dcc8"), .005, e, None, 16, 10); MW.append(e)
def crownsign(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ffe27a"); d.rectangle((16, 16, w - 16, h - 16), outline="#c8842a", width=12); k = "#c8323f"; y = h * .66; d.polygon([(w * .20, y), (w * .16, h * .34), (w * .34, h * .50), (w * .5, h * .26), (w * .66, h * .50), (w * .84, h * .34), (w * .80, y)], fill=k); d.rectangle((w * .20, y + 8, w * .80, y + 34), fill=k); [d.ellipse((w * x - 15, h * z - 15, w * x + 15, h * z + 15), fill=k) for x, z in ((.16, .32), (.5, .24), (.84, .32))]; d.ellipse((w * .5 - 16, h * .10 - 12, w * .5 + 16, h * .10 + 20), fill="#7a4a34")
TG = _em("tag"); TGC = _em("tagc"); TGC.parent = TG; o = picture("tagp", tex("wd_crown", (420, 560), crownsign), .15, .20, (0, -.012, -.17), TGC); hb("tagb", .17, .012, .22, (0, 0, -.17), wm("tagb", "#c8842a"), .004, .007, TGC); tubeobj("tags", [V((0, .0, .02)), V((.012, -.006, -.03)), V((0, -.004, -.085))], .005, INKT, 0, TGC)
SK_ = stars(6, "sk", "#fff6c0"); ST = stars(7); TGG = glow("tgg", (0, 0, 0), .20, "#ffe27a", .55)
P0, N0 = WD_.world(.25, .56); TIP = V((P0.x, P0.y - .006, 1.24))
PATH = [(340, (-.95, -5.1, 1.55), (-.05, .2, 1.02), 45), (366, (-.40, -4.75, 1.32), (.05, .2, .95), 45), (384, (.20, -4.55, 1.24), (.32, .2, .92), 45), (398, (1.10, -4.6, 1.18), (1.22, .2, .80), 45), (411, (1.25, -4.4, 1.12), (1.40, .2, .74), 45), (429, (-.10, -4.1, 1.18), (-.14, .1, .92), 45), (445, (.12, -4.4, 1.22), (.20, .1, .92), 45), (463, (.04, -3.85, 1.20), (.0, -.1, .94), 45), (485, (-.07, -4.1, 1.10), (-.08, -.2, .85), 45), (504, (-.08, -4.15, 1.04), (-.08, -.2, .78), 45), (520, (.02, -4.3, 1.20), (.02, 0, .83), 45), (548, (.25, -4.6, 1.38), (.12, 0, .92), 45)]
def customer(f):
    a = CU_; w = math.sin(f * .16); m = ss((f - 478) / 5) * (1 - ss((f - 494) / 6)); u = ss((f - 478) / 20); x, y = lerp(-.74, -.72, u), lerp(-.02, -.46, u); yaw = lerp(30, 62, ss((f - 474) / 8)) - 28 * ss((f - 512) / 8); ln = .42 * ss((f - 484) / 14) * (1 - ss((f - 511) / 8)); pt = 1 - ss((f - 386) / 6); pu = ss((f - 420) / 7) * (1 - ss((f - 452) / 8)); go = ss((f - 482) / 12) * (1 - ss((f - 512) / 8)); sad = ss((f - 511) / 6)
    ex = "hh_star" if f < 380 else "bs_huh" if f < 391 else "pt_ooh" if f < 412 else "ip_sly" if f < EXP - 3 else "shock" if f < 447 else "worried" if f < 468 else "pt_scream" if f < HIT + 12 else "pained"
    aL = V((.26, -.08, .62)).lerp(V((.12, -.39, .98 + .02 * math.sin(f * .7))), pt).lerp(V((.10, -.34, .80)), pu).lerp(V((.10, -.42, .72)), go).lerp(V((.13, -.20, .93)), sad); aR = V((-.22, -.18, .70)).lerp(V((-.04, -.36, .84 + .035 * bump(f, EXP, 4) - .03 * bump(f, EXP + 5, 4))), pu).lerp(V((-.10, -.42, .70)), go).lerp(V((-.13, -.20, .93)), sad)
    a.at(x, y, yaw); a.pose(f, ex, armL=tuple(aL), armR=tuple(aR), lean=ln, head_yaw=-.25 * pu - .72 * ss((f - 474) / 8) * (1 - ss((f - 512) / 8)), head_nod=.18 * pu, head_tilt=.07 * w * (1 - go), bob=.015 * bump(f, CRAZY, 5), nb=True); a.cloth(sway=(.02 * w * (1 - go), .06 * go), lean=ln)
    bpy.context.view_layer.update(); PS.location = a.ch.hand_world("R") + V((.01, -.02, -.055)); PS.rotation_euler = (0, .25 * pu, 0); t = f - EXP; q = PS.location + V((0, 0, .08)); show(MO, 0)
    if t >= 0: p = q + V((.05 * math.sin(t * .35) - .012 * t, -.05 - .004 * t, .012 * t + .0011 * t * t)); MO.location = p; MO.rotation_euler = (0, .3 * math.sin(t * .4), 0); show(MO, 1.15 * min(1, t / 3)) if p.z < 3.2 else None; [setattr(e, "rotation_euler", (0, 0, s * (.1 + 1.1 * abs(math.sin(t * 1.1))))) for e, s in zip(MW, (1, -1))]
def tailor(f):
    a = TA; w = math.sin(f * .17); x, y, z, th = CX, CY, 0., 0.; lg = None; T_ = f - CRAZY + 1; ex = "happy" if f < WHITE + 6 else "shock" if f < CRAZY - 1 else "ck_dizzy"; aL, aR = V((.24, -.12, .60)), V((-.24, -.12, .60)); u = ss((f - 366) / 8); aL, aR = aL.lerp(V((.16, -.18, 1.0)), u), aR.lerp(V((-.16, -.18, 1.0)), u)
    if T_ > 0: q = min(1, T_ / 11); th = 1.17 * q * q - .10 * abs(math.sin((T_ - 11) * .55)) * math.exp(-(T_ - 11) / 4) * (T_ > 11); k = ss(T_ / 6); aL, aR = aL.lerp(V((.38, -.10, 1.02)), k), aR.lerp(V((-.36, -.10, .72)), k); j = ss((T_ - 6) / 7); lg = ((.085 - .10 * j, -.06 * j, .17 * j), (-.085, 0, .05 * j))
    if f >= 416: ex = "tn_dizzy" if f < 428 else "worried" if f < 452 else "pt_huh" if f < 466 else "pt_scream"
    if f >= 434: b = ss((f - 434) / 15); th *= 1 - b; aL, aR = aL.lerp(V((.28, -.16, .62)), b), aR.lerp(V((-.28, -.16, .62)), b); lg = ((.085 - .10 * (1 - b), -.06 * (1 - b), .17 * (1 - b)), (-.085, 0, .05 * (1 - b)))
    pn = ss((f - 457) / 6); aR = aR.lerp(V((-.36, -.24, .98)), pn); aL = aL.lerp(V((.20, -.16, 1.05)), pn); yaw = -22 * ss((f - 450) / 8) * (1 - ss((f - 480) / 6)); u = clamp((f - 478) / 25)
    if u > 0:
        s = ss(u); x, y = lerp(CX, 1.20, s), lerp(CY, -.64, ss(u / .62)); r = ss((u - .30) / .62); th = -1.28 * r - .07 * ss((f - 503) / 7); z = .24 * math.sin(math.pi * clamp((u - .18) / .95)) * (u < 1) if u < 1 else 0.; k = ss((u - .25) / .5); aL, aR = aL.lerp(V((.09, .16, 1.235)), k), aR.lerp(V((-.09, .16, 1.235)), k); lg = ((.085, .10 * r, .05 * r), (-.085, -.05 * r, .02 * r)) if r > 0 else walk2(f); sl = ss((f - 503) / 10); ex = "pt_scream" if f < HIT + 3 else "shock" if f < HIT + 12 else "rm_dead"
        z += .16 * math.sin(math.pi * clamp((f - 502.0) / 9 * .5 + .5)) * (1 - ss((f - 502) / 7)) if f >= 502 else 0
    a.at(x, y, yaw, z); a.pose(f, ex, armL=tuple(aL), armR=tuple(aR), legs=lg, head_yaw=-.25 * (f < 380) + -.35 * pn * (u <= 0), head_tilt=.06 * w * (T_ < 0), squash=1 - .06 * bump(f, 366, 4), nb=True); a.ch.root.rotation_euler = (0, th, D2(yaw))
def walk2(f): p = (f - 478) * .42; return ((.085, 0, .06 * max(0, math.sin(p))), (-.085, 0, .06 * max(0, -math.sin(p))))
def apprentice(f):
    a = AP; u = clamp((f - 424) / 35); e = 1 - (1 - u) ** 1.5; x = lerp(3.55, .60, e); y = lerp(-.42, -.10, ss((u - .45) / .5)); d = 2.95 * e; m = 1 - ss((f - 455) / 4); a.at(x, y, lerp(-78, -26, ss((f - 451) / 8))); lg = [tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(d / .56 / .9, .28, .06), ((.085, 0, 0), (-.085, 0, 0)))]; s = ss((f - 452) / 8); g = ss((f - HIT - 2) / 5)
    bw = wpt(a, (.11, -.33, .80)); wn = wpt(a, (-.10, -.36, .86)); hs = TIP + V((.28, .0, .03)); H = wn.lerp(hs, s) + V((0, 0, .10 * math.sin(math.pi * s))); ex = "ip_lick" if f < 462 else "cc_munch" if f < 474 else "pt_huh" if f < 490 else "pt_ooh" if f < HIT + 2 else "nervous"
    a.pose(f, ex, armL=V(bw), armR=V(H), legs=lg, bob=.014 * abs(math.sin(d / .56 / .9 * math.tau)) * m, head_yaw=-.22 * s, head_nod=.12 * s, nb=True); bpy.context.view_layer.update(); BO.location = a.ch.hand_world("L") + V((0, -.02, .015)); h = a.ch.hand_world("R"); SPN.location = h + V((-.28, 0, -.03)).lerp(V((-.28, 0, -.03)), s); SPN.rotation_euler = (0, -.10 * bump(f, DROP, 6), 0); return h
def soup(f):
    tip = SPN.location + V((0, -.004, -.03)); show(DR, 0); [show(o, 0) for o in SP_]
    if 459 < f <= HIT: g = ss((f - 459) / 8); u = clamp((f - DROP) / (HIT - DROP)); e = .55 * u + .45 * u * u; z = lerp(TIP.z - .062, P0.z + .02, e); DR.location = V((TIP.x, TIP.y - .01, z)) if f >= DROP else V((TIP.x, TIP.y - .01, TIP.z - .062 + .03 * (1 - g))); show(DR, g * 1.15); k = 1 + .07 * math.sin(f * .6) * (f > DROP); DR.scale = (g * 1.15 / k ** .5, g * 1.15 / k ** .5, g * 1.15 * k)
    t = f - HIT
    if 0 <= t < 16:
        for i, o in enumerate(SP_): a = math.tau * (i + .5) / 8; p = P0 + N0 * .03 + V((.030 * t * math.cos(a), -.013 * t, .026 * t * math.sin(a) + .010 * t - .0042 * t * t)); o.location = p; show(o, (1 - ss((t - 8) / 7)) * min(1, (t + 1) / 2) * (p.z > .03))
    STN.pose(.135 * (1 - math.exp(-(t + .6) / 3.2)) if t >= 0 else 0)
def tag_(f):
    p, n = WD_.world(.335, .10, .030); sw = .10 * math.sin(f * .13) + .22 * bump(f, CRAZY + 9, 9) * math.sin(f * .8); t = f - 510; b = p + V((0, -.035, 0)); gl = 1 - ss((f - HIT) / 5)
    if t <= 0: TG.location = b; TGC.rotation_euler = (0, sw, 0)
    else: zf = .30; T_ = 13; u = min(1, t / T_); TG.location = V((lerp(b.x, b.x - .16, u), lerp(b.y, -.52, ss(u * 1.4)), max(.017, b.z - (b.z - .017) * u * u))); TGC.rotation_euler = (1.50 * ss(u), sw * (1 - u) + 1.1 * math.sin(math.pi * u), .5 * u)
    TGG.location = b + V((0, .02, -.17)); show(TGG, 0 if os.environ.get("FAST") else gl * (1 + .10 * math.sin(f * .25))); [show(o, 0 if os.environ.get("FAST") else max(.0, gl) * (1 + .04 * math.sin(f * .2 + i))) for i, o in enumerate(GL)]
def anim(f):
    [show(o, 0) for o in (*SK_, *ST)]; customer(f); tailor(f); apprentice(f); soup(f); tag_(f)
    for i, o in enumerate(SK_):                    # quiet sparkles round the dress
        r = random.Random(i); T_ = 34; q = ((f + r.randint(0, 33)) % T_) / T_; k = int((f + r.randint(0, 33)) // T_); r2 = random.Random(i * 50 + k); s = r2.choice((-1, 1)); o.location = (s * r2.uniform(.34, .56), .50, r2.uniform(.55, 1.35)); show(o, .055 * math.sin(math.pi * q) * (1 - ss((f - HIT) / 5)))
    burst(ST, f, CRAZY + 10, V((CX + 1.05, CY + .45, .55)), .35, .62, .075, 16) if f >= CRAZY + 10 else None
    glide(f, PATH, 0, 8, V((gpos(f, PATH)[3], -.1, .9)))
KICKS += [(CRAZY + 10, .4), (EXP, .25), (HIT, .45)]
if __name__ == "__main__": run2(anim)
