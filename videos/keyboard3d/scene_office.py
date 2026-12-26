# The telegraph office at night. 452-776 "But there's another story. Some of the first users were telegraph operators ... So the letters kept moving, until it worked for them."
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl
# ---------------- set
YB = 1.50; TZ = .50; WL = T.toon("of_wall", "#ffffff", tex=P.planks("of_wallp", "#4a55b8", "#343c8f", 6, knots=False, nails=False, grain=.15, size=512), shadow=(.60, .54, .86)); DD = sf("ofd", "#6a3d7c"); FLR = T.toon("of_floor", "#ffffff", tex=P.tiles("of_floorp", "#7a6ab8", "#4f4590", 6, bond=.5, size=512), shadow=SH)
f_ = T.box("floor", (12, 8, .1), (0, -1.4, -.05), FLR); T.uv_box(f_, 1.7); w_ = T.box("bwall", (12, .15, 7), (0, YB + .08, 3.4), WL); T.uv_box(w_, 1.5); T.box("dado", (12, .05, .90), (0, YB, .45), DD); T.box("dadog", (12, .09, .08), (0, YB - .03, .93), GOLDW); T.box("corn", (12, .2, .2), (0, YB - .06, 3.62), GOLDW)
T.box("rug", (2.9, 1.9, .02), (0, -.15, .012), sf("orug", "#2fa39a")); T.box("rug2", (2.7, 1.7, .02), (0, -.15, .018), sf("orug2", "#ffc23a")); T.box("rug3", (2.5, 1.5, .02), (0, -.15, .024), sf("orug", "#2fa39a"))
bench("bn", 1.32, 1.04, TZ, col="#c9803a", col2="#8f4a34")
def night(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((24, 38, 110), (96, 120, 214)))) for y in range(h)]; r = random.Random(4)
    for _ in range(46): x, y, q = r.uniform(0, w), r.uniform(0, h * .62), r.uniform(2, 5); d.ellipse((x - q, y - q, x + q, y + q), fill="#fff6c8")
    for q, c in ((.115, "#5a6cc8"), (.085, "#fff3b8")): d.ellipse((w * .76 - w * q, h * .20 - w * q, w * .76 + w * q, h * .20 + w * q), fill=c)
    for cx, q, c in ((.15, .40, "#2c3a86"), (.75, .50, "#26337a")): d.ellipse(((cx - q) * w, h * .80, (cx + q) * w, h * 1.6), fill=c)
    I = "#1b1e4f"; ps = [(.16, .30, .95, 20), (.50, .46, .92, 14), (.72, .55, .90, 10)]
    for x, y0, y1, t in ps:
        d.line((x * w, y0 * h, x * w, y1 * h), fill=I, width=t)
        for k in (.03, .09): d.line(((x - .0055 * t) * w, (y0 + k * t / 20) * h, (x + .0055 * t) * w, (y0 + k * t / 20) * h), fill=I, width=int(t * .7))
    for k in (.03, .09):
        P0 = [(-.10, .16 + k)] + [(x, y0 + k * t / 20 - .01) for x, y0, y1, t in ps] + [(.92, .60)]
        for a, b in zip(P0, P0[1:]): d.line([(lerp(a[0], b[0], i / 12) * w, (lerp(a[1], b[1], i / 12) + .04 * math.sin(math.pi * i / 12)) * h) for i in range(13)], fill=I, width=5)
WX, WZ = -.62, 2.12; FW = sf("ofwin", "#c9803a"); picture("win", tex("of_win", (800, 900), night), 1.34, 1.50, (WX, YB - .02, WZ), c=W, d=.02)
for s in (-1, 1): box(f"wf{s}", .10, .11, 1.70, (WX + s * .70, YB - .05, WZ), FW, .012, c=W); box(f"wg{s}", 1.50, .11, .10, (WX, YB - .05, WZ + s * .79), FW, .012, c=W)
box("wh", .05, .06, 1.5, (WX, YB - .05, WZ), FW, .008, c=W); box("wi", 1.34, .06, .05, (WX, YB - .05, WZ + .18), FW, .008, c=W); box("wsl", 1.64, .24, .06, (WX, YB - .10, WZ - .87), FW, .012, c=W)
# pigeon holes full of messages, a clock, a lamp
PX0, PZ0 = .92, 1.62; box("pg", .92, .20, .98, (PX0, YB - .09, PZ0 + .44), sf("pgb", "#8f4a34"), .012, c=W)
for i in range(4):
    for j in range(4):
        x, z = PX0 - .33 + .22 * i, PZ0 + .10 + .225 * j; box(f"ph{i}{j}", .185, .03, .185, (x, YB - .19, z), sf("pgi", "#3b2350"), .004, c=W); r = random.Random(i * 5 + j)
        if (i * 3 + j * 5) % 4: k = 1 + (i + j) % 3; [setattr(box(f"pp{i}{j}{q}", .13, .05, .028, (x, YB - .20, z - .068 + .032 * q), (CREAM, sf("ppk", "#ffb0c8"), sf("ppb", "#a8e0ff"))[(i + j + q) % 3], .004, c=W), "rotation_euler", (0, r.uniform(-.06, .06), 0)) for q in range(k)]
_hull(_cyl("clk", .19, .06, (.92, YB - .06, 2.92), GLD, UP), .009, taper=0); _cyl("clkf", .155, .02, (.92, YB - .095, 2.92), sf("clkf", "#fff6dc"), UP); [rod(f"clkh{i}", V((.92, YB - .11, 2.92)), V((.92 + .12 * math.sin(a) * k, YB - .11, 2.92 + .12 * math.cos(a) * k)), .010, INK2, c="noline") for i, (a, k) in enumerate(((.0, 1), (-1.0, .7)))]
LC = V((.34, .45, 2.62)); rod("lcord", LC, LC + V((0, 0, 3)), .012, INK2, c="noline"); lathe("lsh", [(.04, .16), (.06, .15), (.27, -.02), (.26, -.03), (.03, .10)], sf("olsh", "#2fd08a", gloss=.4), W, 36).location = LC; T.ell("lbl", (.085,) * 3, LC + V((0, 0, -.02)), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=18, rings=12)
box("cabl", .58, .40, .86, (-1.62, 1.18, .43), sf("pgb", "#8f4a34"), .02, c=W); [box(f"cad{i}", .48, .03, .22, (-1.62, .97, .17 + .26 * i), FW, .015, c=W) for i in range(3)]; [T.ell(f"cak{i}", (.025,) * 3, (-1.62, .94, .17 + .26 * i), GOLD, c=W, seg=12, rings=8) for i in range(3)]; books("b1", -1.86, 1.14, .865, 7, 6, .24)
for i in range(6): q = box(f"st{i}", .36, .28, .035, (1.62, .92, .56 + .037 * i), (CREAM, sf("ppb", "#a8e0ff"), CREAM)[i % 3], .004, c=W); q.rotation_euler = (0, 0, .10 * math.sin(i * 2.1))
box("stt", .60, .48, .06, (1.62, .92, .51), FW, .01, c=W); [box(f"stl{a}{b}", .06, .06, .48, (1.62 + a * .24, .92 + b * .18, .24), sf("pgb", "#8f4a34"), .008, c=W) for a in (-1, 1) for b in (-1, 1)]
# the telegraph sounder on its bracket: a big brass clicker, wired to the poles outside
SX, SY, SZ_ = .12, YB - .30, 1.62; box("sb", .56, .46, .06, (SX, YB - .22, SZ_ - .03), FW, .012, c=W); [box(f"sbb{s}", .05, .30, .16, (SX + s * .20, YB - .16, SZ_ - .13), FW, .01, c=W) for s in (-1, 1)]
_hull(box("sbs", .44, .24, .05, (SX, SY, SZ_ + .025), sf("sbs", "#7a2f3c"), .01), .008, taper=0); [_hull(_cyl(f"coil{s}", .052, .15, (SX + .09 * s - .04, SY, SZ_ + .125), sf("coil", "#e2332f", gloss=.4)), .007, taper=0) for s in (-1, 1)]; [_hull(_cyl(f"coilt{s}", .060, .02, (SX + .09 * s - .04, SY, SZ_ + .20), GLD), .005, taper=0) for s in (-1, 1)]; _hull(box("sps", .04, .10, .22, (SX + .17, SY, SZ_ + .15), GLD, .006), .006, taper=0)
AR = _em("arm"); AR.location = (SX + .17, SY, SZ_ + .235); A(AR, box("armb", .42, .055, .035, (-.17, 0, 0), GLD, .008), .007); A(AR, _cyl("armk", .040, .05, (-.36, 0, .02), sf("coil", "#e2332f", gloss=.4)), .006)
WR = [V((WX + .66, YB - .13, 1.95)), V((WX + .72, YB - .16, 1.80)), V((WX + .70, YB - .24, 1.70)), V((SX - .20, SY, SZ_ + .05))]; [rod(f"wr{i}", a, b, .010, INK2, c="noline") for i, (a, b) in enumerate(zip(WR, WR[1:]))]
# in front of the carpet: a spool of telegraph wire, a paper basket, crumpled messages, a parcel of tape rolls
lathe("spo", [(0, 0), (.25, 0), (.25, .05), (.15, .05)] + [(.17 + .02 * (k % 2), .05 + .03 * k) for k in range(1, 9)] + [(.15, .32), (.25, .32), (.25, .37), (.05, .37), (.05, .34), (0, .34)], sf("spw", "#ff8a3a"), W, 32).location = (-.90, -1.50, 0)
lathe("bas", [(0, .02), (.17, .02), (.23, .40), (.25, .40), (.25, .44), (.20, .44), (.15, .08), (0, .08)], sf("basm", "#e2466a"), W, 28).location = (.93, -1.50, 0); [blob(f"cr{i}", (r_, r_ * .9, r_ * .85), p, (CREAM, sf("ppk", "#ffb0c8"), sf("ppb", "#a8e0ff"))[i % 3], W, 20 + i) for i, (r_, p) in enumerate([(.11, (.88, -1.50, .45)), (.10, (1.01, -1.46, .46)), (.10, (.93, -1.58, .47)), (.085, (.62, -1.62, .085)), (.075, (.36, -1.42, .075)), (.08, (-.40, -1.66, .08))])]
[shadow(f"sho{i}", rx, ry, (x, y, .03 + .0004 * i)) for i, (x, y, rx, ry) in enumerate([(-.90, -1.54, .36, .24), (.93, -1.52, .30, .22), (.62, -1.64, .12, .08), (.36, -1.44, .11, .07), (-.40, -1.68, .12, .08), (-.80, -.42, .26, .16), (.80, -.42, .26, .16), (0, 0, .86, .50)])]
finish_uv()
# ---------------- cast and code
O1, O2 = oper1(), oper2(); M_ = TW("tw", "#1fa89a", "#14766f", EARLY); M_.root.location = (0, .02, TZ); PG = Page(); ST = stars(8); RY = Ray("ry", 9); RS = Ray("rs", 5); MUG = _em("mug"); A(MUG, lathe("mugb", [(0, 0), (.045, 0), (.05, .01), (.05, .10), (.042, .10), (.04, .02), (0, .02)], sf("mugc", "#ffc23a"), "noline", 24), .006); A(MUG, torus("mugh", .028, .008, (.062, 0, .052), UP, sf("mugc", "#ffc23a"), c="noline", seg=16, rs=8), .004)
BP = [pill(f"bp{i}", d) for i, (t, d) in enumerate(BEEP)]; SRC = V((SX - .16, SY - .06, SZ_ + .28)); PILE = [i for i, (t, d) in enumerate(BEEP) if t >= STUCKB]
# where the unanswered code lands: "1"/"2" = on an operator's cap, else a place in the room
SPOT = ["1", (-.36, -.86, .055), "2", (.30, -.80, .055), (.02, -.90, .055), (-.62, -.98, .055), "1", (.56, -.96, .055), (.16, -.86, .135), (-.22, -.90, .135)]
OPEN = 749                                    # it works: the pile is typed away
def srt(h, s): return [(t, c) for t, c in h if (M_.sl[EARLY][c][0] < .02) == (s < 0)]
def srq(h, s): return [(t, c) for t, c in h if (M_.sl[QWERTY][c][0] < .02) == (s < 0)]
def anim(f):
    for o in (*ST, *BP): show(o, 0)
    w = math.sin(f * .33); s1, s2, s3 = O_SH; st = [(s1, EARLY, MIX1), (s2, MIX1, MIX2), (s3, MIX2, QWERTY)]; cur = None
    for t0, a, b in st:
        if f >= t0: cur = (t0, a, b)
    if cur: M_.lay(cur[1], cur[2], lambda c: max(0, min(1, (f - cur[0] - (ord(c) * 5 % 3)) / 9)), .20)
    else: M_.lay(EARLY)
    for c in M_.arms: M_.arm(c, 0)
    hits = O_T1 if f < 646 else O_SLOW if f < 700 else O_T2; M_.play(hits, f, 5); early_tx = [(0, c) for c in "HI"]
    M_.typed(early_tx + hits_done(O_T1, f) + hits_done(O_SLOW, f) if f < 745 else early_tx + O_T1 + O_SLOW + hits_done(O_T2, f), f); M_.b.scale = (1, 1, 1); bpy.context.view_layer.update()
    prt = M_.root.location + M_.C_ + V((0, -.02, .05))
    # telegraph arm and flying code
    ck = max([1 - (f - t) / (5 if d else 3) for t, d in BEEP if 0 <= f - t < (5 if d else 3)], default=0); AR.rotation_euler = (0, -.13 + .16 * min(1, ck * 2.2), 0); last = max([t for t, d in BEEP if t <= f], default=-99); RS.set(f, last, SRC + V((-.02, -.05, .04)), .15, 5, 60, 190, .008)
    # operators
    X1, X2 = -.80, .80; Y = -.40; y1, y2 = 38, -38; R1, R2 = V((-.36, -.34, TZ + .37)), V((-.55, -.42, TZ + .33)); mir = lambda p: V((-p.x, p.y, p.z)); k1 = dict(lean=.12, nb=True); k2 = dict(lean=.12, nb=True); e1 = e2 = "smile"
    h1, h2 = srt(O_T1, -1), srt(O_T1, 1); g = V((0, 0, .02 * w)); jmp = bump(f, 511, 6)
    if f < 566:                             # quiet night, then the first beeps
        up = ss((f - 507) / 5); sal = ss((f - 534) / 6) * (1 - ss((f - 557) / 8)); y1, y2 = lerp(16, 30, up) - 14 * sal, lerp(-26, -30, up) + 14 * sal; sp = (f % 34) / 34
        cup = V((-.68, -.66, .90)).lerp(V((-.70, -.70, 1.00)), bump(f, 478, 14)); a1, b1 = cup.lerp(V((-.52, -.52, 1.00)), up).lerp(R1, ss((f - 556) / 8)), V((-.98, -.52, .70)).lerp(V((-1.10, -.62, 1.36)), sal).lerp(R2, ss((f - 558) / 8))
        a2, b2 = V((.98, -.50, .66)).lerp(V((1.10, -.62, 1.36)), sal).lerp(mir(R2), ss((f - 558) / 8)), V((.62, -.56, .74)).lerp(V((.52, -.52, 1.00)), up).lerp(mir(R1), ss((f - 556) / 8))
        e1 = "bored" if f < 506 else "pt_ooh" if f < 526 else "grin"; e2 = "smile" if f < 480 else "bored" if f < 506 else "pt_ooh" if f < 528 else "happy"; k1.update(lean=.04, head_tilt=.06 * w, bob=.07 * jmp, squash=1 + .08 * jmp, head_nod=-.10 * jmp); k2.update(lean=.04, head_tilt=.10 * math.sin(f * .12) * (1 - up) - .05 * w * up, bob=.07 * jmp, squash=1 + .08 * jmp, head_nod=.06 * (1 - up) - .10 * jmp)
    elif f < 646:                           # typing along with the beeps
        a1, b1 = finger(M_, h1, f, R1 + g), R2 - g; a2, b2 = mir(R2) - g, finger(M_, h2, f, mir(R1) + g); e1 = "happy" if f % 40 < 26 else "grin"; e2 = "grin" if f % 44 < 24 else "happy"; b = .012 * abs(math.sin(f * math.pi / 7)); k1.update(bob=b, head_tilt=.07 * w, head_nod=.05 * math.sin(f * .9)); k2.update(bob=b, head_tilt=-.07 * w, head_nod=.05 * math.sin(f * .9 + 1))
        if f > 637: e1 = e2 = "pt_huh"
    elif f < 703:                           # where is that letter?
        def hunt(seq, hit, tw_=5.0):
            i = max(0, min(len(seq) - 1.001, (f - 646) / tw_)); a, b = seq[int(i)], seq[min(len(seq) - 1, int(i) + 1)]; u = ss((i % 1) * 1.7); p = M_.ktop(a).lerp(M_.ktop(b), u) + V((0, -.02, .055 + .05 * math.sin(math.pi * u))); q = bump(f, hit[0], 5); return p.lerp(M_.ktop(hit[1]), q)
        a1, b1 = hunt("BLTDSSCKNAJB", O_SLOW[0]), R2 + V((-.05, -.06, .32 + .03 * w)); a2, b2 = mir(R2) + V((.05, -.06, .32 - .03 * w)), hunt("GPRWHYYQXIOG", O_SLOW[1]); sw = .05 * math.sin(f * .7); e1 = "nervous" if f < 664 else "worried" if f < 682 else "tn_dizzy"; e2 = "confused" if f < 672 else "pt_fear" if f < 688 else "tn_dizzy"; k1.update(head_tilt=sw, head_nod=.05 + .03 * w); k2.update(head_tilt=-sw, head_nod=.05 - .03 * w)
    elif f < OPEN - 6:                      # the letters keep moving
        pu = max(bump(f, t + 3, 7) for t in O_SH); tr = 1 - pu; a1, b1 = V((-.42, -.50, TZ + .55)).lerp(V((-.50, -.52, 1.34)), pu), V((-.98, -.56, .92)).lerp(V((-1.12, -.56, 1.30)), pu); a2, b2 = mir(b1), mir(a1); no = .30 * math.sin(f * .95) * (bump(f, 720, 5) + bump(f, 734, 4)); e = "pt_ooh" if pu > .3 else ("skeptical" if f < 724 else "pt_huh"); e1 = e; e2 = "pt_ooh" if pu > .3 else ("pt_huh" if f < 724 else "skeptical"); k1.update(lean=.05, head_yaw=no, bob=.03 * pu, head_tilt=.05 * w); k2.update(lean=.05, head_yaw=-no, bob=.03 * pu, head_tilt=-.05 * w)
        if f < 710: q = ss((f - 703) / 6); a1 = V((-.40, -.42, TZ + .42)).lerp(a1, q); b1 = (R2 + V((-.05, -.06, .32))).lerp(b1, q); a2, b2 = mir(b1), mir(a1)
    else:                                   # it works for them
        q1, q2 = srq(O_T2, -1), srq(O_T2, 1); a1, b1 = finger(M_, q1, f, R1 + g, .05), R2 - g * 2; a2, b2 = mir(R2) + g * 2, finger(M_, q2, f, mir(R1) + g, .05); ch = ss((f - 774) / 3) * 0; e1 = "laugh" if f > 755 else "happy"; e2 = "happy" if f < 760 else "laugh"; b = .03 * abs(math.sin(f * .33)); k1.update(bob=b, head_tilt=.09 * w); k2.update(bob=b, head_tilt=-.09 * w)
    O1.at(X1, Y, y1); O1.pose(f, e1, armL=a1, armR=b1, **k1); O2.at(X2, Y, y2); O2.pose(f, e2, armL=a2, armR=b2, **k2)
    mk = 1 - ss((f - 508) / 1); fallm = 0
    if f < 530: MUG.location = O1.ch.hand_world("L") + V((.02, -.055, -.05)); show(MUG, 1.15 * (1 - ss((f - 552) / 4)))
    elif f < 566: u = ss((f - 544) / 12); MUG.location = (O1.ch.hand_world("L") + V((.02, -.055, -.05))) if f < 544 else V((-.50, -.55, .95)).lerp(V((-.56, -.44, TZ + .0)), u); show(MUG, 1.15)
    else: MUG.location = (-.56, -.44, TZ); show(MUG, 1.15)
    caps = {"1": head(O1) + V((0, 0, RZ * .50 + .225)), "2": head(O2) + V((0, 0, RZ * .50 + .225))}; nc = {"1": 0, "2": 0}
    for i, (o, (t, d)) in enumerate(zip(BP, BEEP)):
        n = f - t
        if n < 0: continue
        if t < STUCKB:                      # hop into the machine and out onto the paper
            L = 20; u = n / L
            if u < 1: m = V((-.42 + .30 * ((i * 5) % 4), -.50, 1.95)); p = SRC.lerp(m, u).lerp(m.lerp(prt, u), u); o.location = p; show(o, min(1, n / 3) * (1.25 - .75 * ss((u - .7) / .3)) * (u < .97)); o.rotation_euler = (0, .5 * math.sin(n * .35 + i), 0)
        else:
            k = PILE.index(i); sp = SPOT[k % len(SPOT)]
            if isinstance(sp, str): z_ = nc[sp] * .072; nc[sp] += 1; dst = caps[sp] + V((.03 * (-1) ** k, -.02, .022 + z_))
            else: dst = V(sp)
            u = min(1, n / 17); pk = V((dst.x * .75, -.55, 2.05)); p = SRC.lerp(pk, u).lerp(pk.lerp(dst, u), u); b = .06 * abs(math.sin((n - 17) * .55)) * math.exp(-(n - 17) / 5) if n > 17 else 0; o.location = p + V((0, 0, b)); show(o, min(1, n / 3) * 1.25); o.rotation_euler = (0, (1 - u) * 5 + .15 * math.sin(k * 2.), 0); tg = OPEN + 1 + 2.1 * k
            if f > tg: v = min(1, (f - tg) / 9); mid = V((prt.x + (dst.x - prt.x) * .6, -.75, 1.75)); o.location = dst.lerp(mid, v).lerp(mid.lerp(prt, v), v); show(o, 1.25 * (1 - .6 * v) * (v < 1)); o.rotation_euler = (0, v * 6, 0)
    for i, o in enumerate(ST): v = (f - 751 - i % 3) / 22; a = math.pi * (.0 + i / 7); o.location = V((1.0 * math.cos(a), .1, 1.45 + .42 * math.sin(a) + .10 * v)); show(o, .10 * math.sin(math.pi * max(0, min(1, v)))); o.rotation_euler = (0, v * 2 + i, 0)
    RY.set(f, OPEN, V((0, -.1, TZ + .95)), .75, 10, 10, 190)
    fk = lambda: V((0, -.25, 1.05)); cams(f, [(452, 0, 512, (.55, -5.12, 2.28), (-.08, .4, 1.80), 49, (-.45, -4.75, 1.90), (0, .1, 1.24), 48.6, -1.4, 5, fk, .1), (498, 16, 536, (.80, -3.55, 1.80), (-.42, 0, 1.48), 50, (.62, -3.30, 1.70), (-.44, 0, 1.45), 50, 1.2, 5, fk, .1),
        (524, 20, 600, (-.35, -4.9, 1.85), (-.03, 0, 1.18), 48.6, (.10, -4.72, 1.85), (-.03, 0, 1.15), 48.6, -1.0, 5, fk, .1), (586, 20, 640, (-.55, -3.55, 2.05), (.44, 0, 1.22), 50, (-.80, -3.30, 1.80), (.42, 0, 1.20), 50, 1.2, 5, fk, .1), (626, 20, 704, (-.45, -5.0, 1.98), (-.03, 0, 1.14), 48.6, (.10, -4.74, 1.88), (-.03, 0, 1.12), 48.6, -1.0, 5, fk, .1),
        (700, 13, 750, (.14, -2.75, 1.95), (0, -.15, .84), 38, (-.12, -2.45, 1.70), (0, -.15, .84), 38, 1.2, 7, fk, .1), (738, 16, 778, (-.35, -4.55, 2.02), (-.03, 0, 1.13), 48.6, (.10, -5.30, 1.88), (-.03, 0, 1.20), 48.6, -1.2, 5, fk, .1)])
    PG.set((f - 447) / 10)
KICKS += [(O_SH[0], .25), (O_SH[1], .25), (O_SH[2], .35)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim)
