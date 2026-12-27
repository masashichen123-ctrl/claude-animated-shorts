# Europe around 1600. 322-558 the square: visitors ride in, three gentlemen see the shoes ("THOSE!")   559-721 the street: they hop into heels, wobble along, mud
import os; os.environ["BLIGHT"] = "city"
from hkit import *; from hkit import _em, _hull
ARR, TOOK, THOSE, CUT, PUT, NO, MUD, TERR = 424, 457, 533, 559, 590, 650, 680, 702
FR = range(CUT, 722) if False else None
# ---------------- the square
wb("ground", 60, 34, .1, (8, 6, -.05), ht_("ci_cob", tex("hh_ci_cob", (1400, 1400), cobble)), 2.9, c="noline")
HS = [(-6.6, 9.4, 2.7, 2, "#ffd9a0", "#7a4632", "#d8583f", "#2f8f8a", 2, 1), (-3.8, 9.7, 2.6, 3, "#f2a0a0", None, "#6a5aa8", "#3f5fb0", 2, 2), (-1.0, 9.3, 2.7, 2, "#fff0d0", "#8a4a34", "#e0683f", "#c8323f", 2, 3), (1.9, 9.6, 2.8, 3, "#9ad0e0", None, "#c84a4a", "#7a3f8a", 2, 4), (4.8, 9.3, 2.6, 2, "#ffe08a", "#7a4632", "#5f6fc0", "#2f8f5a", 2, 5), (7.6, 9.6, 2.6, 3, "#f6b890", None, "#d8583f", "#2f6fb0", 2, 6)]
for i, (x, y, w, fl, c, t, r_, dc, nw, sd) in enumerate(HS): oldhouse(f"hs{i}", x, y, w, fl, c, t, r_, dc, nw, sd, "1600" if i == 2 else None, awn=("#e8483a", "#2fa89a", "#ffb52e")[i % 3] if i % 2 == 0 else None)
def tower(x, y):
    m = hm("tow", "#e8d2c0", shade=(.68, .60, .80)); hb("tw", 2.6, 2.6, 11, (x, y, 5.5), m, .05, .03); hb("twb", 2.9, 2.9, .3, (x, y, 11.1), hm("towb", "#c8a8a0"), .05, .025); o = lth("twr", [(2.0, 11.2), (.9, 13.6), (0, 16.8)], hm("spire", "#3fa08a", gloss=.2), (x, y, 0), .03, None, 4, False); o.rotation_euler = (0, 0, math.pi / 4)
    def clock(d, S):
        w, h = S; c = w / 2; d.ellipse((6, 6, w - 6, h - 6), fill="#fff6e0", outline="#4a2c38", width=26)
        for i in range(12): a = i * math.tau / 12; d.line((c + .74 * c * math.sin(a), c - .74 * c * math.cos(a), c + .60 * c * math.sin(a), c - .60 * c * math.cos(a)), fill="#4a2c38", width=20)
        d.line((c, c, c + .1 * c, c - .52 * c), fill="#4a2c38", width=20); d.line((c, c, c - .36 * c, c - .10 * c), fill="#c8323f", width=24)
    P_ = rtex("hh_clock", (700, 700), clock); lth("twcr", [(0, -.05), (1.0, -.05), (1.0, .05), (0, .05)], hm("gold", "#ffc62e"), (x, y - 1.36, 9.3), .02, None, 40, rot=(math.pi / 2, 0, 0)); q = T.mesh_obj("twc", (lambda b: (bmesh.ops.create_circle(b, cap_ends=True, segments=48, radius=.90), b)[1])(bmesh.new()), ht_("clock", P_), "noline", smooth=False); q.location = (x, y - 1.43, 9.3); q.rotation_euler = (math.pi / 2, 0, 0); u = q.data.uv_layers.new(name="UVMap")
    for lp in q.data.loops: c = q.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = (c.x / 1.8 + .5, c.y / 1.8 + .5)
tower(.6, 15.5)
for i, (x, y, z, k) in enumerate(((-7, 26, 12, 2.2), (6, 27, 14, 2.4), (13, 26, 11.5, 2.0), (21, 24, 12, 2.4), (-15, 26, 14, 2))): cloud(f"cl{i}", (x, y, z), k)
fountain(2.7, 5.2)
for i, (x, y) in enumerate(((-5.2, 8.7), (-2.4, 8.8), (.45, 8.6), (3.3, 8.8), (6.2, 8.6))): pot(f"tp{i}", (x, y, 0), 1.9, "#c8644a", "#3fa85a", 9, i)
# ---------------- the street
X0 = 16.
for i, (x, w, fl, c, t, r_, dc, sd) in enumerate(((-4.2, 2.6, 2, "#ffd9a0", None, "#6a5aa8", "#2f8f8a", 1), (-1.4, 2.7, 2, "#a8d8b0", "#7a4632", "#d8583f", "#c8323f", 2), (1.45, 2.7, 2, "#ffc0a0", None, "#c84a4a", "#3f5fb0", 3), (4.3, 2.7, 2, "#fff0d0", "#8a4a34", "#5f6fc0", "#7a3f8a", 4), (7.1, 2.6, 2, "#9ad0e0", None, "#e0683f", "#2f8f5a", 5), (9.8, 2.6, 2, "#f2a0a0", None, "#6a5aa8", "#2f6fb0", 6))): oldhouse(f"st{i}", X0 + x, 2.5 + .12 * (i % 2), w, fl, c, t, r_, dc, 2, sd, awn=("#e8483a", "#ffb52e", "#2fa89a")[i % 3])
hb("curb", 18, .5, .10, (X0 + 2.5, 2.05, .05), hm("curb", "#d8c6cc", shade=(.70, .66, .84)), .02, .012)
for i, x in enumerate((-2.85, .0, 2.85, 5.6)): pot(f"sp{i}", (X0 + x, 2.0, .10), 1.35, ("#3f7fc8", "#e8683f")[i % 2], "#3fa85a", 9, i + 7)
def barrel(n, x, y): lth(n, [(0, 0), (.20, 0), (.27, .20), (.29, .34), (.27, .48), (.20, .68), (0, .66)], hm("barr", "#c07a42"), (x, y, 0), .012, None, 28); [lth(f"{n}h{i}", [(r - .01, z), (r + .014, z), (r + .014, z + .05), (r - .01, z + .05)], hm("iron", "#6a6488"), (x, y, 0), .006, None, 28) for i, (r, z) in enumerate(((.245, .12), (.250, .52)))]
barrel("ba1", X0 + 1.75, 1.45); barrel("ba2", X0 + 2.35, 1.55); barrel("ba3", X0 + 6.6, 1.45)
MX = X0 + 3.95; mud = blob("mud", [((0, 0, 0), (1.55, .95, .035), O_), ((1.4, .25, 0), (1.3, .80, .034), O_), ((2.9, -.1, 0), (1.4, .9, .035), O_), ((-.9, -.35, 0), (.8, .5, .030), O_), ((.6, .75, 0), (.9, .5, .031), O_), ((4.3, .1, 0), (1.4, .9, .034), O_)], hm("mud", "#8a5236", shade=(.56, .46, .66), gloss=.35), .012, None); mud.location = (MX, .05, 0)
for i, (x, y, a, b) in enumerate(((-.55, .35, .30, .10), (.95, -.42, .42, .13), (1.9, .45, .38, .12), (.2, .62, .24, .07), (3.1, -.35, .4, .12))): q = T.ell(f"pd{i}", (a, b, .012), (MX + x, .05 + y, .036), hm("pudl", "#a8788a", gloss=.6), c="noline", seg=30, rings=10)
for s in (-1, 1): G = [[V((MX - 1.0 + .25 * i, .05 + s * .40 + .04 * math.sin(i * .8) + dy, z)) for i in range(25)] for dy, z in ((-.07, .030), (-.035, .052), (0, .042), (.035, .052), (.07, .030))]; grid_obj(f"rut{s}", G, hm("mud2", "#6f3f30", shade=(.56, .46, .66)), ol=0)
def crate_(d, S):                              # the second gentleman stands on a crate to see better
    w, h = S; d.rectangle((0, 0, w, h), fill="#d8924e")
    for i in range(1, 5): d.line((0, i * h / 5, w, i * h / 5), fill="#8a5236", width=12)
    for q in (0, w - 90): d.rectangle((q, 0, q + 90, h), fill="#eab068", outline="#8a5236", width=10)
    [d.ellipse((q + 34, z, q + 56, z + 22), fill="#8a5236") for q in (0, w - 90) for z in (40, h - 62)]
hb("crate", .66, .50, .60, (-.38, 1.02, .30), ht_("ci_crate", tex("hh_ci_crate", (600, 400), crate_)), .02, .012)
finish_uv()
# ---------------- cast
G_ = [count(), gent2(), gent3()]; SQ = [(.02, .40), (-.40, 1.02), (-.80, .42)]; CRZ = .60
A1 = scaled(rider(ns=30), 1.15); H1 = Horse("h1"); R1 = Ride(A1, H1, "r1"); A2 = scaled(rider("ri2", 13, "#c8324a", "#ffe08a", "#2a9a8a", "#2466c0", "#ffd23f", TEALS), 1.12); H2 = Horse("h2_", col="#f0e6da", mane="#8a7a94", sock="#b8a8b8"); R2 = Ride(A2, H2, "r2"); SV = servant()
ST = stars(9); PF = puffs(6); DR = [ell_(f"md{i}", (.030, .026, .034), (0, 0, 0), hm("mud", "#8a5236"), .007, None, seg=12, rings=8) for i in range(12)]
C0, YS = G_[0], -.45; LX = [X0 + .74, X0 + .03, X0 - .68]; Lg = [q.lift for q in G_]
SCK = sockfoot(C0.ch, "R"); PAIR = []
for i, a in enumerate(G_):                       # where the empty shoes wait: exactly where the feet will land
    a.at(LX[i], YS, 0); a.pose(0, "neutral", breathe=False); a.feet(); bpy.context.view_layer.update(); P_ = []
    for k in "LR": q = dup(a.shoes[k].r, f"w{i}{k}"); q.matrix_world = a.shoes[k].r.matrix_world.copy(); P_.append(q)
    PAIR.append(P_)
STK = dup(C0.shoes["R"].r, "stk"); RIM = lth("rim", [(.040, .03), (.085, .052), (.125, .040), (.150, .015)], hm("mud", "#8a5236"), (0, 0, 0), .008, None, 26); RIM.scale = (1, 1.6, 1)
def heels(a, on, i):
    a.lift = Lg[i] if on else 0
    for k in "LR": vis(a.shoes[k].r, on); a.ch.foot[k].hide_render = on
def tilt(a, t, p=0.): a.ch.root.rotation_euler = (p, t, a.yaw); bpy.context.view_layer.update()
YH = 22; dirv = V((math.sin(D2(YH)), -math.cos(D2(YH)), 0)); PE1, PE2 = V((.78, .12, 0)), V((-1.25, 2.9, 0))
CA = [(310, (-1.2, -5.7, 2.5), (-.12, 2.4, 1.75), 45), (350, (-.95, -5.3, 2.2), (-.06, 1.8, 1.66), 45), (392, (-.60, -4.95, 1.92), (.00, 1.0, 1.52), 45), (428, (-.36, -4.75, 1.72), (-.04, .3, 1.44), 45), (458, (-.28, -4.55, 1.62), (-.04, .3, 1.40), 45), (490, (-.12, -4.35, 1.50), (.02, .3, 1.38), 45), (510, (-.14, -4.35, 1.50), (.01, .3, 1.38), 45), (533, (-.18, -4.6, 1.52), (-.01, .3, 1.40), 45), (565, (-.12, -4.4, 1.52), (.0, .3, 1.40), 45)]
CB = [(550, (X0 - .15, -5.0, .95), (X0 + .04, -.4, .74), 45), (578, (X0 + .10, -4.85, 1.10), (X0 + .04, -.4, .82), 45), (604, (X0 + .16, -5.15, 1.28), (X0 + .06, -.4, .90), 45), (634, (X0 + 1.06, -5.45, 1.38), (X0 + .90, -.4, .92), 45), (662, (X0 + 2.18, -5.45, 1.28), (X0 + 1.98, -.4, .88), 45), (686, (X0 + 2.98, -4.65, 1.12), (X0 + 2.66, -.4, .82), 45), (703, (X0 + 2.92, -4.6, 1.10), (X0 + 2.58, -.4, .84), 45), (732, (X0 + 2.74, -4.25, 1.08), (X0 + 2.50, -.4, .87), 45)]
def square(f):
    u = clamp((f - 318) / (ARR - 318)); e = u * 1.18 - .18 * u ** 6 if u < 1 else 1; e = min(1, u + .22 * u * (1 - u)); m = ss((ARR - f) / 10); cy = 1.12
    for H, R, pe, off, tw in ((H1, R1, PE1, 0, 0), (H2, R2, PE2, .45, 1)):
        D = 7.4 - 2.2 * tw; gone = D * e; p = pe - dirv * (D - gone); H.at(p.x, p.y, YH); H.gallop(f, gone + off, m, cy) if m > .001 else H.stand(f, 0); H.head(-.55 * ss((f - 380) / 20) + (.25 * ss((f - 520) / 10) if tw == 0 else 0), .06 + .05 * math.sin(f * .15 + tw), .05 * math.sin(f * .08)); H.expr("smile" if f < 440 or tw else "ooh" if f < 470 else "smile", (-.8, -.2) if tw == 0 else (-.3, 0), .1, 0, f + 20 * tw)
    dn = ss((f - 432) / 10); hl = bump(f, 398, 20)
    R1.pose(f, 0, lean=.03, yaw=-.55, expr="happy" if f < 440 else "smile" if f < 505 else "pt_huh" if f < 530 else "shock" if f < 545 else "smile", head_yaw=-.35 - .25 * dn, head_nod=.30 * dn, armR=tuple(V((-.10, -.27, .72)).lerp(V((-.36, -.12, 1.06 + .04 * math.sin(f * .6))), hl)), head_tilt=.03 * math.sin(f * .1))
    R2.pose(f, 0, lean=.03, yaw=-.4, expr="happy", head_yaw=-.2)
    sh = H1.r.matrix_world @ V((-.35, -.08, .97)) if False else H1.b.matrix_world @ V((-.35, -.10, .0)); q = ss((f - THOSE + 4) / 4); lk = ss((f - 462) / 8)
    for i, a in enumerate(G_):
        x, y = SQ[i]; j = hop(f, THOSE - 3 + i, .13, 9) + hop(f, THOSE + 9 + 2 * i, .06, 8); w = math.sin(f * .16 + i * 2); see = ss((f - 372 - 5 * i) / 10); base = (28, 6, -32)[i] * (1 - see)
        to = math.degrees(math.atan2(sh.x - x, -(sh.y - y))); yaw = lerp(base, (12 if f < 440 else 12), see); yaw = lerp(yaw, lerp(to - (26, 28, 40)[i], 20, q), ss((f - 440 - 3 * i) / 10)); a.at(x + .05 * lk * (1 - q), y, yaw, j + (CRZ if i == 1 else 0))
        hy, hn = look_at(a, sh); hy2, hn2 = look_at(a, V((H1.r.location.x, H1.r.location.y, 1.9))); hy = lerp(hy, .17, q); hy, hn = hy * (.75 + .25 * q) * lk + (1 - lk) * see * hy2 * .8, (hn + .10) * lk + (1 - lk) * see * hn2 * .7
        if i == 1: hn *= .55
        hip = V((-.205, -.07, .63)); aR, aL = hip, V((.19, -.12, .62 + .015 * w))
        if f < 380: aL = V((.27, -.20, .84 + .05 * math.sin(f * .45 + i * 2.1)))
        cn = V((.035, -.17, .90)); aL = aL.lerp(cn, ss((f - 466 - 4 * i) / 7) * (1 - q)); ex = ("smile", "neutral", "happy")[i] if f < 378 + 5 * i else "gr_awe" if f < 440 else "ck_awe" if f < 474 else ("pt_ooh", "bs_want", "ck_awe")[i] if f < 512 else ("smug", "bs_want", "bs_want")[i] if f < THOSE - 1 else "hh_star"
        aL = tuple(aL)
        if q > 0: tg = V(a.loc(sh)); s0 = V((.105, 0, .87)); t = s0 + (tg - s0).normalized() * .40; aL = tuple(V(cn).lerp(t, q) + V((0, 0, .012 * math.sin(f * .9 + i) * q)))
        a.pose(f, ex, nb=f > 440, armL=aL, armR=tuple(aR), poles={"R": (-1.2, .15, .1)}, head_yaw=hy, head_nod=hn, head_tilt=.05 * w + (.09 * (-1) ** i) * lk * (1 - q), lean=.10 * lk * (1 - q) + .05 * q, squash=1 + .06 * bump(f, THOSE, 4) - .05 * bump(f, THOSE + 7, 4)); a.feet()
    p = -.42 + .10 * math.sin(f * .1); SV.at(1.35, 5.9, -12); SV.pose(f, "happy", armR=(-.32, -.10, 1.12 + .06 * math.sin(f * .5)), head_yaw=-.2)
    burst(ST, f, THOSE + 1, V((-.40, .85, 1.60)), .85, 1.05, .075, 18); glide(f, CA, 0, 8, V((-.2, .4, 1.1)))
def street(f):
    for H, a in ((H1, A1), (H2, A2)): H.at(0, 0, 0, -40); H.legs(None); a.hide()
    SV.hide(); land = [PUT - 4 + 4 * i for i in (0, 1, 2)]
    for i, a in enumerate(G_):
        L_ = land[i]; on = f >= L_; heels(a, on, i); [vis(q, not on) for q in PAIR[i]]; w = math.sin(f * .30 + i * 1.7)
        if not on:                               # looks down at the new shoes, jumps in
            u = clamp((f - L_ + 11) / 11); cr = bump(f, L_ - 12, 5); a.at(LX[i], lerp(YS + .52, YS, u), 0, .34 * 4 * u * (1 - u) + Lg[i] * u); up = ss(u * 3)
            a.pose(f, ("bs_want", "gr_awe", "happy")[i] if u == 0 else "dl_joy", armL=tuple(V((.20, -.14, .66)).lerp(V((.32, -.05, 1.20)), up)), armR=tuple(V((-.20, -.14, .66)).lerp(V((-.32, -.05, 1.20)), up)), head_nod=.30 * (1 - up), squash=1 - .13 * cr, legs=((.085, -.10 * bump(u, .5, .5), 0), (-.085, .08 * bump(u, .5, .5), 0)) if u > 0 else None, head_tilt=.05 * w); a.feet(); continue
        g0, g1 = 606 + 5 * i, (678, 668, 664)[i]; dd = (2.42, 1.98, 1.90)[i]; u = clamp((f - g0) / (g1 - g0)); u = u * .8 + .2 * ss(u); d = dd * u; m = ss((f - g0) / 5) * (1 - ss((f - g1 + 4) / 5)); x = LX[i] + d; yw = lerp(0, 58, ss((f - g0 + 6) / 9)) - (22 if i else 6) * ss((f - g1) / 8); wob = ss((f - g0) / 12); big = 1 + .9 * bump(f, NO + 3 * i, 12); t = (.085 * math.sin(f * .37 + i * 2.0) + .035 * math.sin(f * .61 + i)) * wob * big * (1 - .75 * ss((f - g1) / 10)); proud = ss((f - L_ - 2) / 5) * (1 - ss((f - g0 + 2) / 6))
        fl = lambda s: V((s * (.37 + .03 * math.sin(f * .5 + s + i)), -.04, .80 + .17 * math.sin(f * .37 + i * 2.0 + (0 if s > 0 else math.pi)))); aL = V((.19, -.02, .60)).lerp(V((.205, -.07, .63)), proud).lerp(fl(1), wob); aR = V((-.19, -.02, .60)).lerp(V((-.205, -.07, .63)), proud).lerp(fl(-1), wob); hy = -.42 * ss((f - g0 + 4) / 9)
        ex = "dl_joy" if f < L_ + 5 else "smug" if f < g0 + 8 else ("skeptical", "worried", "pt_huh")[i] if f < NO - 3 + i else "pt_scream" if f < NO + 11 else ("ck_strain", "pained", "worried")[i]; z = .0; sq = 1 - .10 * bump(f, L_ + 2, 4)
        if i == 0 and f >= 666:                  # the mud
            z = .038 * ss((f - 666) / 6); sk = ss((f - MUD + 3) / 4); pop = f >= TERR; a.at(x, YS, yw, z)
            if not pop:
                pl = ss((f - 684) / 4); tug = (abs(math.sin((f - 684) * .52)) if f > 684 else 0) * pl; st = step(a, f, x, YS, yw, d, m, z=z, expr="shock" if f < 688 else "ck_strain", nb=True, armL=tuple(V(aL).lerp(V((.16, -.28, .52 + .05 * tug)), pl)), armR=tuple(V(aR).lerp(V((-.06, -.28, .50 + .05 * tug)), pl)), head_yaw=hy, head_nod=.28 * pl, lean=.10 * pl - .16 * tug); F_ = V((-.15, -.04, -.088 * sk)); Lf = V((.085, .02, 0)); k_ = 1 - m
                a.pose(f, "shock" if f < 688 else "ck_strain", nb=True, legs=(tuple(Lf), tuple(F_)) if k_ > .9 else tuple(tuple(V(p_).lerp(q_, k_)) for p_, q_ in zip([tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(d / .60, .30, .075), ((.085, 0, 0), (-.085, 0, 0)))], (Lf, F_))), armL=tuple(V(aL).lerp(V((.13, -.26, .50 + .06 * tug)), pl)), armR=tuple(V(aR).lerp(V((-.08, -.27, .48 + .06 * tug)), pl)), head_yaw=hy, head_nod=.25 * pl, lean=.16 * pl - .22 * tug, bob=.03 * tug * pl); a.feet((0, 0), (0, 0)); vis(SCK, False); vis(STK, False)
            else:
                n = f - TERR; e = eo(clamp(n / 5), 2); wv = math.exp(-n / 26); a.at(x - .30 * ss(n / 7), YS + .10 * ss(n / 7), yw - 18 * e, z + hop(f, TERR, .10, 7)); s_ = math.sin(n * .62)
                a.pose(f, "pt_scream" if n < 13 else "pained", nb=True, legs=((.050, .02, 0), (-.13, -.24 - .02 * s_, .17 + .16 * e + .03 * s_)), armL=tuple(V((.36, -.06, .92 + .16 * s_ * wv))), armR=tuple(V((-.36, -.06, .92 - .16 * s_ * wv))), head_yaw=hy + .1, head_nod=-.12 * e + .22 * ss((n - 9) / 6), lean=-.13 * e); a.feet(); vis(a.shoes["R"].r, False); vis(SCK, True); vis(STK, True); STK.matrix_world = SM.copy(); tilt(a, .07 * s_ * wv)
            continue
        step(a, f, x, YS, yw, d, m, expr=ex, nb=True, armL=tuple(aL), armR=tuple(aR), head_yaw=hy, head_tilt=-t * .8, squash=sq, lean=.05 * m); tilt(a, t)
        if i and f >= TERR - 1: k = ss((f - TERR + 1) / 4); a.pose(f, "shock" if f < 712 else "worried", nb=True, armL=tuple(V(aL).lerp(V((.10, -.20, .93)), k)), armR=tuple(V(aR).lerp(V((-.10, -.20, .93)), k)), head_yaw=hy); a.feet()
    if f < 666 or f < TERR: vis(STK, False); vis(SCK, False)
    k = ss((f - MUD + 2) / 4); RIM.location = (SM.translation.x, SM.translation.y, .028); RIM.rotation_euler = (0, 0, D2(52)); vis(RIM, k > .01); RIM.scale = (k + .001, 1.55 * k + .001, k * (1 + .25 * bump(f, TERR, 6)) + .001)
    for i, a in enumerate(G_): burst(ST[3 * i:3 * i + 3], f, land[i], V((LX[i], YS - .1, .75)), .42, .62, .06, 14) if land[i] <= f < land[i] + 17 else None
    for t0, c, n0, v in ((MUD - 1, 0, 0, .030), (TERR, 0, 6, .045)):
        for i in range(6):
            t = f - t0; r = random.Random(i * 7 + n0); a = i * math.tau / 6 + .5; o = DR[n0 + i]; z = .06 + v * (1 + .7 * r.random()) * 1.35 * t - .0042 * t * t; q = SM.translation + V((math.cos(a) * .017 * t, math.sin(a) * .012 * t - .01, 0)); o.location = (q.x, q.y, max(z, .035)); show(o, (min(1, t / 2) * (1 - ss((t - 15) / 5)) * (.7 + .6 * r.random())) if 0 < t < 20 else 0)
    glide(f, CB, 0, 8, V((LX[0] + 1.2 * ss((f - 610) / 60), YS, .8)))
def anim(f):
    [show(o, 0) for o in (*ST, *PF, *DR)]
    if f < CUT:
        [vis(q, False) for P_ in PAIR for q in P_]; vis(STK, False); vis(SCK, False); vis(RIM, False); [heels(a, False, i) for i, a in enumerate(G_)]; square(f)
    else: street(f)
# where the stuck shoe stands in the mud
heels(C0, True, 0); _x = LX[0] + 2.42; C0.at(_x, YS, 52, .038); C0.pose(0, "neutral", breathe=False, legs=((.085, .02, 0), (-.15, -.04, -.088))); C0.feet(); bpy.context.view_layer.update(); SM = C0.shoes["R"].r.matrix_world.copy(); SM = Matrix.Translation(SM.translation) @ SM.to_3x3().to_4x4() @ Matrix.Rotation(.10, 4, "X")
KICKS += [(THOSE + 1, .6), (MUD, .3), (TERR + 1, .7)]
if __name__ == "__main__": run2(anim)
