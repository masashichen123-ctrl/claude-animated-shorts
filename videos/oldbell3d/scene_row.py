# 1027-1296 "So for more than 180 years, scientists have done the hardest thing a scientist can do. NOTHING. They just wait for it to die by itself. And here's the best part!"   A long hall, ten chairs, a hundred and eighty years of waiting
import os; os.environ["BLIGHT"] = "row"
from okit import *; from okit import _em, _hull
NOTH, DIE, SELF, HERE_, BEST = 1173, 1229, 1242, 1262, 1274; YB = 1.35; DX = .62; NP = 10; BXX = 6.36; TP = .36; X9 = 9 * DX
def damask(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#8a2f52"); q = w / 4
    for i in range(-1, 5):
        for j in range(4): x, y = (i + .5 + .5 * (j % 2)) * q, (j + .5) * h / 4; d.polygon([(x, y - 80), (x + 42, y), (x, y + 80), (x - 42, y)], fill="#9a3a60"); d.ellipse((x - 58, y - 24, x - 20, y + 24), fill="#9a3a60"); d.ellipse((x + 20, y - 24, x + 58, y + 24), fill="#9a3a60"); d.ellipse((x - 12, y - 12, x + 12, y + 12), fill="#e8a84a")
def boards(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#7a4a3a"); q = h / 6
    for i in range(6): d.rectangle((0, i * q + 4, w, (i + 1) * q - 4), fill=("#94603f", "#885638")[i % 2]); x = w * ((i * .41 + .1) % 1); d.rectangle((x, i * q, x + 7, (i + 1) * q), fill="#6a3a2c")
wb("floor", 26, 7, .1, (3.2, .2, -.05), ot("rboards", tex("ob_rboards", (1000, 1000), boards)), 1.6, c="noline"); wb("wall", 26, .24, 8, (3.2, YB + .12, 4.0), ot("rdamask", tex("ob_rdamask", (1000, 1000), damask)), 1.5, c="noline")
PNL = om("panel", "#4a2a5a", shade=(.62, .52, .78)); GLD = om("trim", "#f0a83a", gloss=.3); hb("dado", 26, .07, .84, (3.2, YB - .02, .43), PNL, .01, .010); hb("dadt", 26, .13, .07, (3.2, YB - .05, .87), GLD, .015, .009); hb("skrt", 26, .12, .15, (3.2, YB - .05, .078), GLD, .015, .009); hb("corn", 26, .28, .20, (3.2, YB - .10, 3.10), GLD, .04, .011); [hb(f"dp{i}", .50, .03, .50, (i * DX, YB - .060, .46), om("panel2", "#5a3570", shade=(.62, .52, .78)), .012, .008) for i in range(-3, 15)]
hb("run0", 9.2, 1.36, .016, (3.0, -.02, .010), GLD, .004, .008); hb("run1", 9.1, 1.20, .024, (3.0, -.02, .013), om("runner", "#1f8f9a"), .004, 0)
YRS = [1840 + 20 * i for i in range(NP)]
for i, y in enumerate(YRS): hb(f"yp{i}", .46, .035, .20, (i * DX, YB - .012, 1.52), GLD, .02, .009); picture(f"yt{i}", tex(f"ob_yr{y}", (480, 190), lambda D, S, y=y: (D.rectangle((0, 0, *S), fill="#fff2cc"), word(D, S, str(y), "#5a2a4a", .74, .05, -.02))), .40, .145, (i * DX, YB - .034, 1.52), d=.008)
for i in range(5): pendant(f"pn{i}", (.31 + 1.24 * i + .62, .10, 2.02), 2.6, ("#ff8a2a", "#1fa89a")[i % 2], .95); setattr(glow(f"gl{i}", (.31 + 1.24 * i + .62, .45, 1.98), .80, "#ffd06a", .32), "visible_shadow", False)
[setattr(bpy.data.objects[f"pn{i}r"], "visible_shadow", False) for i in range(5)]
HOLE = (BXX + .62, .44, 1.20, 1.95); [framed(f"fr{i}", tex(f"ob_fr{i}", (420, 420), fn), .46, .46, (x, YB, 2.18), "#f0a83a") for i, (x, fn) in enumerate(((.31, lambda d, S: (d.rectangle((0, 0, *S), fill="#8fd0e8"), d.ellipse((60, 250, 500, 600), fill="#6cc04a"), d.ellipse((260, 50, 350, 140), fill="#ffe27a"))), (2.79, lambda d, S: (d.rectangle((0, 0, *S), fill="#ffe0a0"), d.ellipse((110, 90, 310, 300), fill="#e2466a"), d.rectangle((200, 290, 222, 420), fill="#3fae6a"))), (5.27, lambda d, S: (d.rectangle((0, 0, *S), fill="#cfe8ff"), d.polygon([(40, 360), (180, 110), (300, 360)], fill="#5a6ac8"), d.polygon([(200, 360), (310, 180), (410, 360)], fill="#7a8ae0")))))]
pot("pl", (7.35, .75, 0), 2.1, "#ff7a4a", "#3fae6a", 9, 5)
# chairs
CC_ = ("#6a5a6a", "#a8582e", "#3f8f5a", "#c8324a", "#3f6fd0", "#8a5a3a", "#ff8a3a", "#7a4ac8", "#e2466a", "#1fa89a")
for i in range(NP):
    x = i * DX; m = om("ch" + CC_[i][1:], CC_[i], gloss=.15); hb(f"cs{i}", .42, .40, .05, (x, .10, .325), m, .015, .009); hb(f"cb{i}", .42, .05, .30, (x, .33, .70), m, .02, .009); [hrod(f"cp{i}{q}", V((x + q * .17, .325, .33)), V((x + q * .17, .335, .60)), .018, m, .007) for q in (-1, 1)]; [hrod(f"cl{i}{q}{r}", V((x + q * .17, .10 + r * .16, .31)), V((x + q * .185, .10 + r * .18, .02)), .019, m, .007) for q in (-1, 1) for r in (-1, 1)]
B = Bell("bl_"); B.put(BXX, .02, TP); plinth("pl_", BXX, .02)
# ---------------- a hundred and eighty years of scientists
def hatb(ch): lth(ch.name + "_bt", [(0, .115), (.170, .115), (.178, .105), (.176, .012), (.300, .006), (.300, -.008), (.10, -.008), (0, .0)], om("straw", "#ffe08a"), (0, 0, RZ * .74), .010, ch.head, 44); lth(ch.name + "_bb", [(.10, .020), (.1815, .020), (.1815, .062), (.10, .062)], om("strawb", "#d8323a"), (0, 0, RZ * .74), .005, ch.head, 44)
def mk(i):
    n = f"g{i}"
    if i == 0: a = Act(Char(n, shirt="#8a8496", hair="#d8d4e0", hair_style="mop"), 4); top_hat(a.ch, "#6a6478", "#9a8f9a"); beard(a.ch, "#e6e2ee", 1.35); buttons(a.ch); return a
    if i == 1: a = Act(Char(n, shirt="#7a3f5a", hair="#c8602a"), 7); moust(a.ch, "#c8602a", 1.1); bowler(a.ch, "#3f4a7a", "#ffc93a"); tie(a.ch, "#ffc93a", bow=True); buttons(a.ch); return a
    if i == 2: a = Act(Char(n, shirt="#2f7f5a", hair="#4a2f22"), 10); beard(a.ch, "#4a2f22"); tie(a.ch, "#ff5f5f", bow=True); return a
    if i == 3: a = Act(Char(n, shirt="#c8325a", hair="#7a3a22"), 13); bun(a.ch, "#7a3a22"); q = torus(n + "_col", .070, .017, (0, -.005, .165), (0, 0, 0), om("lace", "#fff6ea"), c="noline", seg=26); q.parent = a.ch.torso; _hull(q, .005, taper=0); return a
    if i == 4: a = Act(Char(n, shirt="#ff8a3a", hair="#2b211e", hair_style="mop"), 16); hatb(a.ch); moust(a.ch, "#2b211e", .7); tie(a.ch, "#3f6fd0", bow=True); return a
    if i == 5: a = Act(Char(n, shirt="#5a6ac8", hair="#8a5a2a"), 19); specs(a.ch, "#2b211e", .060); tie(a.ch, "#c8323a"); labcoat(a.ch); return a
    if i == 6: a = Act(Char(n, shirt="#1fa8a0", hair="#e8b03a"), 22); blob(n + "_bh", [((0, .03, RZ * .98), (.185, .165, .10), O_), ((0, .04, RZ * 1.36), (.150, .135, .11), O_), ((0, .05, RZ * 1.74), (.10, .092, .075), O_)], om("bee6", "#e8b03a", shade=(.72, .54, .56)), .010, a.ch.head); labcoat(a.ch); return a
    return (prof, ada, pip)[i - 7]()
GN = [mk(i) for i in range(NP)]
# dust and cobwebs on the oldest one
DST = om("dust", "#d6d0dc", shade=(.78, .76, .88)); W0 = T.flat("ob_web", "#f4f0fa", 1.)
def web(n, o, us, k=3, r=.0036):
    """cobweb: straight threads from o to the points us, with k hanging bows between them"""
    o = V(o); us = [V(u) for u in us]; L = [hrod(f"{n}a{i}", o, u, r, W0, 0) for i, u in enumerate(us)]
    for j in range(1, k + 1):
        P_ = []
        for a, b in zip(us, us[1:]): p, q = o.lerp(a, j / (k + .4)), o.lerp(b, j / (k + .4)); P_ += [p, p.lerp(q, .5).lerp(o, .10)]
        P_.append(o.lerp(us[-1], j / (k + .4))); L.append(tubeobj(f"{n}b{j}", P_, r * .85, W0, 0, None, 6))
    for q in L: q.visible_shadow = False
    return L
web("wbA", (-.215, .30, .86), [(-.62, YB - .13, .92), (-.50, YB - .13, 1.12), (-.30, YB - .13, 1.24)]); web("wbB", (-.19, .30, .56), [(-.33, .02, .012), (-.27, -.0, .20), (-.19, -.04, .312)]); web("wbC", (.21, .32, .56), [(.21, .30, .345), (.33, .30, .40), (.41, .32, .56)])
[ell_(f"du{i}", r, c, DST, .004, GN[0].ch.head, None, 16, 10) for i, (c, r) in enumerate((((-.03, .0, RZ * .74 + .335), (.13, .11, .016)), ((.19, -.06, RZ * .74 + .012), (.075, .06, .012)), ((-.18, -.09, RZ * .74 + .012), (.06, .05, .012))))] if 0 else None
SPI = _em("spi"); ell_("sp0", (.026, .022, .024), (0, 0, 0), INKT, .003, SPI, None, 16, 12); [ell_(f"spe{q}", (.007, .005, .009), (q * .010, -.021, .004), T.flat("ob_ew", "#ffffff"), 0, SPI, None, 10, 8) for q in (-1, 1)]; [ell_(f"spp{q}", (.003, .003, .004), (q * .010, -.026, .003), INKT, 0, SPI, None, 8, 6) for q in (-1, 1)]; [tubeobj(f"spl{q}{i}", [V((q * .018, 0, .004 - .008 * i)), V((q * .044, -.004, .022 - .016 * i)), V((q * .056, -.004, -.012 - .018 * i))], .003, INKT, 0, SPI, 6) for q in (-1, 1) for i in range(3)]; THR = hrod("spt", V((0, 0, 0)), V((0, 0, 1.)), .0026, W0, 0); THR.visible_shadow = False
PF = puffs(6); STR = stars(5); ZT = None
finish_uv()
PATH = [(1010, (-.14, -1.66, 1.10), (-.02, .1, .96), 45), (1027, (-.10, -1.74, 1.10), (-.01, .1, .96), 45), (1046, (.10, -1.98, 1.12), (.12, .1, .96), 45), (1080, (1.85, -2.30, 1.16), (1.80, .1, .98), 45), (1115, (3.95, -2.36, 1.18), (3.85, .1, .98), 45), (1142, (5.60, -2.55, 1.28), (5.20, .1, .97), 47), (1170, (8.02, -2.62, 1.66), (4.70, .1, .84), 62), (1204, (8.26, -2.50, 1.70), (4.62, .1, .82), 62), (1238, (8.02, -2.42, 1.60), (4.75, .1, .84), 60), (1260, (6.55, -2.10, 1.22), (5.60, .05, .92), 48), (1278, (5.85, -1.66, 1.08), (5.60, .0, .96), 45), (1296, (5.62, -1.36, 1.03), (5.59, .0, .985), 45), (1310, (5.55, -1.25, 1.02), (5.59, .0, .985), 45)]
BORED = ("smile", "neutral", "bored", "neutral", "tn_down", "bored", "cr_peek", "bored", "neutral", "bored")
def anim(f):
    v = gpos(f, PATH); a_ = (V(v[:3]), V(v[3:6]), v[6]); cams(f, [(f - 1, 0, f + 1, *a_, *a_, 0, 9, (v[3], .1, .95), 0)]); B.run(f); B.face(); fx = follow(f); [show(o, 0) for o in STR]; pose_puffs(PF, (0, 0, -9), .1, 0)
    z = 1.36 + .10 * math.sin(f * .07); SPI.location = (-.33, -.02, z); SPI.rotation_euler = (0, 0, .5 * math.sin(f * .11)); THR.location = (-.33, -.02, z + .02); THR.scale = (1, 1, 3.0 - z)
    ln = ss((f - 1206) / 18) * (1 - ss((f - SELF - 1) / 6)); hope = ss((f - 1204) / 6); sig = ss((f - SELF - 1) / 6); wh = ss((f - 1257) / 8)
    for i, a in enumerate(GN):
        x = i * DX; ph = f * .10 + i * 1.7; t = math.sin(ph); br = .008 * math.sin(f * .16 + i); u = clamp(ln * 1.15 - .015 * (9 - i)); me = i == 9; k = 1 - (wh if me else 0)
        tw = f * .42 + i * 2.1; cx = x + .02 + .07 * u; c = V((cx, -.145, .515 - .012 * sig)); hl = c + V((.034 + .012 * math.cos(tw), -.012 * math.sin(tw), .014 * math.sin(tw))); hr = c + V((-.034 - .012 * math.cos(tw), .012 * math.sin(tw), -.014 * math.sin(tw)))
        ex = BORED[i]; near = 0
        if f < 1150 and i == 0: ex = "dl_joy" if f < 1040 else "happy"
        if NOTH + 12 < f < 1203 and i == 7: ex = "tm_yawn"
        if 1204 <= f < DIE - 2: ex = ("grin", "tn_awe", "tn_glad")[i % 3] if i else "happy"
        elif DIE - 2 <= f < SELF + 1: ex = ("gr_awe", "tn_awe")[i % 2] if i else "happy"
        elif f >= SELF + 1: ex = "bored" if i % 2 else "worried"; ex = "smile" if i == 0 else ex
        yw = 0.; lk = 0; nod = .06 + .02 * t + .10 * sig
        if f > 1150: yw = .42 * (1 - wh * me); lk = eye3(fx) if hope > .5 and sig < .5 else 0
        yw = .42 * ss((f - 1150) / 14) * (1 - (wh if me else 0)) + .16 * u; a.at(x + .075 * u, .10, 4 * u, -.20)
        if me and f >= 1258:
            ex = "ip_sly" if f < BEST else "dl_wink" if f < 1287 else "ip_sly"; bk = max(0, math.sin((f - 1264) * .42)) if 1262 < f < 1286 else 0; ear = V((x - .165, -.31, .80)); hr = hr.lerp(ear, wh); bec = V((x + .19, -.36, .70 + .05 * bk)); hl = hl.lerp(bec + V((0, .06 * bk, 0)), wh); nod = lerp(nod, .02, wh); lk = 0
        a.pose(f, ex, armL=hl, armR=hr, legs=((.09, -.26, .212), (-.09, -.26, .212)), look=lk, head_yaw=yw + .03 * t, head_nod=nod, head_tilt=-.10 * u + .03 * t * (1 - u) - (.08 * wh if me else 0), lean=.02 + .03 * u - .04 * sig * k + (.10 * wh if me else 0), squash=1 + br + .03 * bump(f, DIE, 6) - .05 * bump(f, SELF + 4, 6), nb=me and f > 1255)
    if BEST <= f < BEST + 16: burst(STR, f, BEST, (X9, .32, 1.02), .32, .44, .045, 14)
KICKS += [(NOTH, .5), (DIE, .3)]
if __name__ == "__main__": run2(anim)
