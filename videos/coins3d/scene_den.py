# The thief's cellar at night. 130-239 "Coins used to be real silver. So people shaved a little off the edge."   292-373 "Shave enough coins, and you've got a whole lump of it."
import os; os.environ["BLIGHT"] = "cellar"
from kit import *; from kit import _em, _hull, _cyl
LUMP = 347; DROP = 366; ZT = .66; NX_, NY_ = .30, .03; RC = .18
# ---------------- set
YB = 1.75; STN = T.toon("dn_stone", "#ffffff", tex=P.tiles("dn_stone", "#7f78b8", "#4a4480", n=6, size=1024, seed=21, bond=.5, jit=12), shadow=SH); w_ = T.box("bwall", (9, .15, 6), (0, YB + .08, 3), STN); T.uv_box(w_, 2.2)
f_ = T.box("floor", (9, 6, .1), (0, -1, -.05), T.toon("dn_floor", "#ffffff", tex=P.planks("dn_floorp", "#a8623c", "#5a3022", 6, joints=True, size=1024), shadow=SH)); T.uv_box(f_, 1.6)
WD = T.toon("dn_wood", "#ffffff", tex=P.planks("dn_woodp", "#b86a3c", "#6a3822", 5, size=512, vertical=False, grain=1.), shadow=SH); BEAM = T.toon("dn_beam", "#6a3a34", shadow=SH)
for x in (-1.52, 1.52): T.box(f"bm{x}", (.24, .22, 4), (x, YB - .10, 2), BEAM)
T.box("bmt", (9, .30, .26), (0, YB - .14, 2.72), BEAM); T.box("ceil", (9, 6, .1), (0, -1, 3.5), BEAM); [T.box(f"cb{i}", (.22, 4, .24), (-2.4 + 1.2 * i, -.3, 3.3), BEAM) for i in range(5)]
def moon(d, S):
    w, h = S
    for i in range(48): q = i / 47; d.rectangle((0, h * i / 48, w, h * (i + 1) / 48 + 1), fill=tuple(int(lerp(a, b, q)) for a, b in zip((24, 34, 98), (74, 104, 200))))
    d.ellipse((w * .50, h * .10, w * .90, h * .10 + w * .40), fill="#fff3c0"); d.ellipse((w * .62, h * .10 + w * .10, w * .70, h * .10 + w * .18), fill="#efdc9a"); d.ellipse((w * .74, h * .10 + w * .22, w * .80, h * .10 + w * .28), fill="#efdc9a")
    for x, y in ((.12, .12), (.30, .30), (.18, .55), (.42, .66), (.80, .72), (.60, .84), (.08, .86)): d.ellipse((w * x - 7, h * y - 7, w * x + 7, h * y + 7), fill="#ffffff")
    d.polygon([(0, h), (0, h * .84), (w * .2, h * .74), (w * .4, h * .84), (w * .4, h * .78), (w * .7, h * .66), (w, h * .80), (w, h)], fill="#1c2050")
picture("moonw", tex("dn_moon", (560, 620), moon), .84, .94, (.62, YB - .02, 1.92), c=W, d=.03)
for s in (-1, 1): T.box(f"wfv{s}", (.11, .16, 1.16), (.62 + s * .47, YB - .06, 1.92), WD); T.box(f"wfh{s}", (1.16, .18, .11), (.62, YB - .07, 1.92 + s * .52), WD)
for i in range(4): rod(f"bar{i}", V((.62 - .30 + .20 * i, YB - .09, 1.44)), V((.62 - .30 + .20 * i, YB - .09, 2.40)), .018, IRON, c="noline")
# shelf with jars, candles, hanging tools
T.box("shelf", (1.20, .30, .06), (-.72, YB - .15, 1.82), WD); [T.box(f"shb{x}", (.06, .24, .18), (x, YB - .13, 1.72), BEAM) for x in (-1.15, -.30)]
for i, (x, c, h) in enumerate(((-1.16, "#e2466a", .22), (-.92, "#ffb52e", .30), (-.68, "#2fa39a", .20))): o = lathe(f"jar{i}", [(0, 0), (.085, 0), (.095, .03), (.095, h - .05), (.065, h - .02), (.065, h), (0, h)], sf("jar" + c[1:], c, gloss=.5), "noline", 24); o.location = (x, YB - .16, 1.85); _hull(o, .009, taper=0); q = _cyl(f"jl{i}", .073, .035, (x, YB - .16, 1.87 + h), WOODP); _hull(q, .007, taper=0)
FLM = []
def candle(n, p, h=.17):
    a = _cyl(n + "c", .036, h, (p[0], p[1], p[2] + h / 2), soft("dn_wax", "#fff3d8", shade=(.86, .78, .80), lo=0, hi=1.2)); _hull(a, .007, taper=0); b = _cyl(n + "d", .075, .022, (p[0], p[1], p[2] + .011), GLD); _hull(b, .006, taper=0)
    e = _em(n); e.location = (p[0], p[1], p[2] + h); q = lathe(n + "f", [(0, 0), (.022, .020), (.026, .040), (.013, .078), (0, .115)], T.flat("dn_flame", "#ffc02e", 1.3), "noline", 16, smooth=True); A(e, q, .007); q = lathe(n + "g", [(0, .008), (.012, .022), (.013, .036), (0, .062)], T.flat("dn_flame2", "#fff6c0", 1.5), "noline", 12, smooth=True); q.location = (0, -.03, 0); q.parent = e; FLM.append(e)
    glow(n + "gl", (p[0], p[1] + (.12 if n == "ca0" else .52), p[2] + h + .05), .62 if n == "ca0" else .50, "#ffc85a", .75)
candle("ca0", (-.40, YB - .16, 1.85)); 
for i, x in enumerate((-1.02, -.74, -.46)):
    rod(f"tg{i}", V((x, YB - .05, 1.52)), V((x, YB - .02, 1.55)), .014, IRON); rod(f"th{i}", V((x, YB - .06, 1.50)), V((x, YB - .06, 1.18)), .022, WOODP, c="noline")
    if i == 0: box("tt0", .20, .08, .09, (x, YB - .07, 1.16), IRONP, .01, c=W)
    elif i == 1: box("tt1", .055, .03, .26, (x, YB - .06, 1.06), IRONP, .004, c=W)
    else: torus("tt2", .07, .018, (x, YB - .07, 1.12), (math.pi / 2, 0, 0), IRONP, seg=24)
barrel("brl", 1.30, 1.10); barrel("brl2", -1.42, 1.05, s_=1.1)
# work table, wider than the picture; its front hides his legs
box("tabt", 3.6, .52, .07, (.05, -.02, ZT - .035), WD, .012, c=W); T.box("tabf", (3.5, .04, .60), (.05, -.20, .30), WD)
for i in range(5): T.box(f"tabp{i}", (.62, .02, .40), (-1.35 + .70 * i, -.225, .31), T.toon("dn_panel", "#2b7f96", shadow=SH)); o = _cyl(f"tabk{i}", .030, .035, (-1.35 + .70 * i, -.25, .42), GLD, (math.pi / 2, 0, 0)); _hull(o, .006, taper=0)
candle("ca1", (.86, -.12, ZT), .20)
# the rail the coins roll along: down to the left, a red peg stops them under the file
SL = .085
def rz(x): return ZT + .085 + SL * (x - NX_)
for y, h in ((NY_ + .055, .05), (NY_ - .055, .035)): o = box(f"rl{y:.2f}", 1.72, .022, h, (.47, y, rz(.47) + .012), WOODP, .004); o.rotation_euler = (0, -math.atan(SL), 0); _hull(o, .007, taper=0)
o = box("rlb", 1.72, .10, .025, (.47, NY_, rz(.47) - .012), WD2 if "WD2" in globals() else WOODP, .003); o.rotation_euler = (0, -math.atan(SL), 0); _hull(o, .007, taper=0)
for x in (-.28, .30, 1.05): h = rz(x) - .02 - ZT; o = box(f"rs{x}", .06, .09, h, (x, NY_, ZT + h / 2), WOODP); _hull(o, .006, taper=0)
BKT = (-.60, NY_ - .02); o = lathe("bask", [(0, 0), (.17, 0), (.215, .15), (.225, .15), (.225, .17), (.20, .17), (.16, .015), (0, .015)], sf("bask", "#c98a4a"), "noline", 32); o.location = (*BKT, ZT - .10); _hull(o, .010, taper=0)
for z, r in ((.05, .186), (.10, .203)): t = torus(f"bkt{z}", r, .009, (*BKT, ZT - .10 + z), (0, 0, 0), sf("bask2", "#8f5530"), c="noline", seg=36)
# in front of the table: a rug, a chest full of coins, a sack, a stool with a jug
def hb(n, *a, ol=.009, **k): o = box(n, *a, **k); _hull(o, ol, taper=0); return o
hb("chs", .62, .36, .27, (-.42, -.62, .135), WOODP, .015); [hb(f"chb{x}", .06, .38, .285, (-.42 + x, -.62, .14), GLD, .008) for x in (-.21, .21)]; hb("chl", .10, .03, .10, (-.42, -.815, .20), GLD, .008); o = hb("chd", .62, .05, .30, (-.42, -.43, .40), WOODP, .015); o.rotation_euler = (.25, 0, 0)
R9 = random.Random(9)
for i in range(26): a, q = R9.uniform(0, 6.28), math.sqrt(R9.random()); o = _cyl(f"chc{i}", .062, .020, (-.42 + .24 * q * math.cos(a), -.63 + .11 * q * math.sin(a), .285 + .09 * (1 - q) + .004 * (i % 4)), SILVER if i % 3 else GLD, (R9.uniform(-.6, .6), R9.uniform(-.6, .6), 0)); _hull(o, .006, taper=0)
for i, (x, y, k) in enumerate(((.42, -.56, 1.0), (.70, -.50, .86))): s_ = sack(f"fs{i}", ("#c9a05a", "#b06a8a")[i], k); s_.location = (x, y, .36 * k)
for i, (x, y, r_) in enumerate(((.12, -.78, 0), (.22, -.70, .3), (.05, -.66, 0), (.58, -.82, .2))): o = _cyl(f"flc{i}", .062, .020, (x, y, .012 + .03 * r_), SILVER, (r_, 0, 0)); _hull(o, .006, taper=0)
finish_uv()
# ---------------- cast and props
TH = thief(); FT = filetool("ft"); FT.scale = (.86,) * 3; SV = Rig("sv", 22, .022); ST = stars(8); LM = lump("lm", .165)
CN = [Coin(f"co{i}", RC, .028, "king", n=48, ridge=0., ol=.0075) for i in range(6)]
TRX, TRY = .06, -.135; o = lathe("tray", [(0, 0), (.17, 0), (.20, .035), (.21, .035), (.205, .045), (.19, .045), (.165, .012), (0, .012)], sf("tray", "#e2433a", gloss=.4), "noline", 40); o.location = (TRX, TRY, ZT); o.scale.y = .72; _hull(o, .008, taper=0)
HP = curlheap("hp", .150, .115, .040, 3); HP.location = (TRX, TRY, ZT + .012); PEG = _cyl("peg", .016, .10, (0, 0, 0), RED, (math.pi / 2, 0, 0)); _hull(PEG, .006, taper=0)
def stroke_(f, a, per):
    """file strokes: returns (offset of the hand along x, lift, how far the coin has been turned)"""
    t = max(0, f - a); k, u = divmod(t, per); u /= per; fw = ss(u / .55) if u < .55 else 1; bk = ss((u - .55) / .45) if u >= .55 else 0; return -.075 + .15 * (fw - bk), .022 * math.sin(math.pi * bk) if u >= .55 else 0, (k + fw) * .15
def anim(f):
    for o in [*ST, LM, FT, HP]: show(o, 0)
    for c in CN: c.put((0, 0, -9))
    SV.reset(); w = math.sin(f * .33); X, Y = -.15, .37; Z0 = .17
    for i, e in enumerate(FLM): e.scale = (1 + .10 * math.sin(f * .9 + i), 1, 1 + .13 * math.sin(f * .7 + i * 2)); e.rotation_euler = (0, .10 * math.sin(f * .5 + i), 0)
    mv = max([bump(f, 284 + 13 * (j + 1) + 3, 5) for j in range(4)]) if f > 250 else 0; PEG.location = (NX_ - RC * .93 - .004, NY_ - .02 - .10 * mv, rz(NX_ - .17) + .055 - .05 * mv)
    rest = V((NX_, NY_, rz(NX_) + RC))
    if f < 250:                          # ---- one coin, real silver, and a file
        F1, PER = 190, 9; sx, li, tu = stroke_(f, F1, PER) if f < 235 else (.075, .05, 5 * .15); on = f >= F1; ra = 1 - .10 * ss((f - F1) / 44) * on; c = CN[0]; c.edge(0, ra); r = RC * ra; cp = V((NX_, NY_, rz(NX_) + r + .001)); c.put(cp, 0, (tu / RC) * on * .8)
        rise = ss((f - 141) / 12); z = Z0 - 1.12 + 1.12 * rise + .03 * bump(f, 154, 5); grin_ = f >= 236; pk = ss((f - 178) / 5); fl = V((.02, -.12, ZT + .030)); lifted = ss((f - 183) / 6); con = V((NX_ - .255 + sx * on, NY_ - .01, cp.z + r + .005 + li * on)); hl = V((X + .17, Y - .22, .74 - Z0 + z)).lerp(fl, pk).lerp(con, lifted)
        if grin_: hl = con.lerp(V((X + .24, Y - .22, .92)), ss((f - 235) / 5))
        rub = .025 * math.sin(f * .9) * (156 < f < 178); hr = V((X - .16, Y - .22, .72 - Z0 + z)); 
        if 154 < f < 178: q = ss((f - 156) / 5) * (1 - ss((f - 173) / 5)); hl = hl.lerp(V((X + .035, Y - .26, .84 + rub)), q); hr = hr.lerp(V((X - .025, Y - .26, .84 - rub)), q)
        wk = on and f < 236; TH.at(X, Y, 20, z); TH.pose(f, "gr_awe" if f < 156 else "dl_joy" if f < 180 else "smug" if f < 188 else ("grin" if (f - F1) % 18 < 9 else "smug") if wk else "laugh", armL=hl, armR=hr, lean=.08 + .03 * math.sin(f * .7) * wk, head_tilt=.05 * w - .06 * wk, head_nod=.10, head_yaw=.20)
        FT.location = fl if f < 183 else TH.ch.hand_world("L"); FT.rotation_euler = (0, 0, -.12 * (1 - lifted)); show(FT, .86)
        SV.spray(f, F1, 236, lambda t: (NX_ + .02, NY_ - .05, cp.z + r), ZT + .05, 2, (-.012, -.008), 24); g = ss((f - F1 - 8) / 40); HP.scale = (.55 * g, .42 * g, .45 * g) if g > .02 else (0, 0, 0)
        burst(ST, f, 157, (NX_, -.02, rest.z), .20, .36, .075, 18); fk = lambda: V((NX_ - .1, .1, .95)); fz = lambda: V((NX_, NY_ - .03, rest.z))
        cams(f, [(130, 0, 168, (NX_, NY_ - .270, rest.z), rest, 40, (-.35, -3.10, 1.18), (.08, .1, 1.0), 44, 0, 5, fk if f > 134 else fz, .55), (160, 24, 240, (-.10, -3.35, 1.32), (.08, .1, .97), 44, (.55, -2.45, 1.24), (.12, .1, .98), 44, 1.4, 4.5, fk, .15)]); return
    # ---- the coins roll past one after the other; the shavings pile up and are squeezed into a lump
    PER = 13; F1 = 284; q = 0; NC = 4
    for j in range(NC): q += ss((f - (F1 + PER * (j + 1))) / 6)
    cur = min(NC - 1, max(0, (f - F1) // PER)); t0 = F1 + PER * cur + (5 if cur else 0); work = f < F1 + PER * NC and t0 <= f < F1 + PER * (cur + 1); sx, li, tu = stroke_(f, t0, 4); top = 0
    for j in range(5):
        s_ = (j - q) * .46; fin = 1 - .10 * (max(0, min(1, (f - (F1 + PER * j + (5 if j else 0))) / 8)) if j < 4 else 0); c = CN[j]; c.edge(0, fin); r = RC * fin; x = NX_ + s_ if s_ >= 0 else NX_ + s_ * 1.5; sp = (x - NX_) / RC + (0 if j != cur or not work else 2 * tu * .5 / RC); 
        if s_ >= 0: c.put((x, NY_, rz(x) + r + .001), 0, sp)
        else:
            u = -s_ / .46; xe = -.38; 
            if x > xe: c.put((x, NY_, rz(x) + r + .001), 0, sp)
            else: h = min(1, (xe - x) / .20); c.put((lerp(xe, BKT[0], h), lerp(NY_, BKT[1], h), lerp(rz(xe) + r, ZT - .02 + .012 * j, h ** 1.6)), 0, sp, 84 * ss(h))
        if j == cur: top = rz(NX_) + 2 * r
    pinch = ss((f - 337) / 5); pack = ss((f - 341) / 6); up = ss((f - LUMP + 2) / 4); dn = max(0, min(1, (f - DROP + 4) / 4)) ** 2; n = f - DROP; bz = .012 * math.exp(-max(0, n) / 3) * math.cos(n * 1.1) * (n >= 0)
    con = V((NX_ - .255 + sx * work, NY_ - .01, max(top, rz(NX_) + RC * 1.8) + .012 + li + .05 * (not work))); hl = con; hr = V((X - .16, Y - .22, .74)); th_ = V((TRX, TRY + .02, ZT + .07))
    ctr = th_.lerp(V((TRX, TRY + .015, .86)), ss((f - 341) / 8)).lerp(V((TRX, TRY + .015, .955)), up); ctr.z = lerp(ctr.z, ZT + .045 + .125, dn) + bz; wd = lerp(.17, .172, pack); pat = .022 * math.sin(f * 1.5) * (340 < f < LUMP); a, b = ctr + V((wd * .97 + pat, -.07, -.02)), ctr + V((-wd * .97 - pat, -.07, -.02))
    hl = hl.lerp(a, pinch); hr = hr.lerp(b, pinch); shk = .008 * math.sin(f * 2.2) * (LUMP + 4 < f < DROP)
    TH.at(X + shk + .16 * pinch, Y, 20 * (1 - pinch), Z0); TH.pose(f, "dl_joy" if f < 338 else "grin" if f < LUMP else "gr_awe" if f < LUMP + 7 else "bs_huh" if f < DROP + 2 else "laugh", armL=hl, armR=hr, lean=.08 + .10 * pinch * (1 - up) + .10 * dn, head_tilt=.06 * w, head_nod=.12 - .12 * up + .06 * dn, head_yaw=.20 * (1 - pinch), squash=1 - .05 * dn)
    if f < 334: FT.location = TH.ch.hand_world("L"); FT.rotation_euler = (0, 0, 0); show(FT, .86)
    else: h = min(1, (f - 333) / 10); FT.location = con.lerp(V((.40, -.17, ZT + .025)), h) + V((0, -.42 * ss(h * 3.2) * (1 - ss((h - .55) / .45)), .30 * 4 * h * (1 - h))); FT.rotation_euler = (0, -math.tau * ss(h), .08 * h); show(FT, .86)
    g = lerp(.45, 1, max(0, min(1, (f - F1) / 50))); k = g * (1 - pack); HP.scale = (k, .74 * k, k) if k > .03 else (0, 0, 0)
    SV.spray(f, F1 - 20, 336, lambda t: (NX_ + .02, NY_ - .05, rz(NX_) + RC * 1.9), ZT + .06, 1, (-.014, -.008), 20)
    lk = pack * (1 + .14 * bump(f, LUMP + 2, 5)); LM.location = ctr; show(LM, lk); LM.rotation_euler = (0, .10 * math.sin(f * .2), .4); burst(ST, f, LUMP, ctr + V((0, 0, -.04)), .30, .42, .060, 14); burst(ST, f, DROP, ctr, .22, .36, .06, 11) if f >= DROP else None
    fk = lambda: V((.05, .1, .95)); cams(f, [(292, 0, 344, (1.05, -3.20, 1.62), (.16, .1, .94), 45, (-.75, -3.05, 1.12), (.06, .1, .93), 44, -1.2, 4.5, fk, .2), (338, 16, 374, (-.45, -2.80, 1.14), (.05, .1, .98), 44, (.35, -2.45, 1.12), (.05, .1, .98), 44, 1.0, 4.5, fk, .2)])
KICKS += [(LUMP, .4), (DROP, .7)]
if __name__ == "__main__": run2(anim)
