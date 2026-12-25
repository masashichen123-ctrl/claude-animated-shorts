# London at night. 648-780 "In England, one man chasing these crooks was Isaac Newton. Yes, the gravity guy."
import os; os.environ["BLIGHT"] = "night"
from kit import *; from kit import _em, _hull, _cyl
HIT = 754; CATCH = 768; NY, TY = -.05, -.02
# ---------------- set: a street of brick houses with lit windows
o = T.box("ground", (40, 12, .1), (-2, -2, -.05), T.toon("ld_cob", "#ffffff", tex=P.tiles("ld_cob", "#8f8fd0", "#5a559c", n=8, size=1024, seed=17, bond=.5, jit=16), shadow=NIGHTSH)); T.uv_box(o, 2.0)
HB = 2.3; T.box("side", (40, .9, .12), (-2, HB - .35, .0), T.toon("ld_side", "#b0a6d8", shadow=NIGHTSH)); T.box("sidk", (40, .10, .14), (-2, HB - .82, .0), T.toon("ld_kerb", "#d8cdf0", shadow=NIGHTSH))
def win(d, S, k=0):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ffc83e"); d.rectangle((0, h * .55, w, h), fill="#ffb02e")
    if k: d.ellipse((w * .30, h * .34, w * .70, h * .66), fill="#c9741e"); d.pieslice((w * .14, h * .62, w * .86, h * 1.4), 180, 360, fill="#c9741e")
    for i in range(1, 3): d.rectangle((w * i / 3 - 6, 0, w * i / 3 + 6, h), fill="#4a2f5a")
    for i in range(1, 4): d.rectangle((0, h * i / 4 - 6, w, h * i / 4 + 6), fill="#4a2f5a")
WN = [tex(f"ld_win{k}", (300, 440), lambda d, S, k=k: win(d, S, k)) for k in (0, 1)]; WD_ = T.toon("ld_wfr", "#f3e6ff", shadow=NIGHTSH); DKW = tex("ld_wind", (300, 440), lambda d, S: (d.rectangle((0, 0, *S), fill="#3a4a9a"), d.polygon([(0, 300), (0, 200), (200, 0), (300, 0)], fill="#5068c0"), [d.rectangle((S[0] * i / 3 - 6, 0, S[0] * i / 3 + 6, S[1]), fill="#2a2a5a") for i in (1, 2)], [d.rectangle((0, S[1] * i / 4 - 6, S[0], S[1] * i / 4 + 6), fill="#2a2a5a") for i in (1, 2, 3)]))
ROOF = T.toon("ld_roof", "#ffffff", tex=P.tiles("ld_roof", "#6a5ab0", "#3a2f74", 7, bond=.5, seed=4), shadow=NIGHTSH)
x = -9.6
for k, (w_, h, c, c2) in enumerate(((2.5, 4.3, "#c0506a", "#7e2f56"), (2.2, 3.7, "#d8885a", "#8f4a4a"), (2.6, 4.6, "#8a5bb0", "#54357e"), (2.3, 3.9, "#c0506a", "#7e2f56"), (2.5, 4.4, "#4f7fb0", "#2f4a80"), (2.2, 3.8, "#d8885a", "#8f4a4a"), (2.6, 4.5, "#c0506a", "#7e2f56"), (2.4, 4.0, "#8a5bb0", "#54357e"))):
    xm = x + w_ / 2; o = T.box(f"hs{k}", (w_, 3, h), (xm, HB + 1.5, h / 2), T.toon(f"ld_b{c[1:]}", "#ffffff", tex=P.brick(f"ld_b{c[1:]}", c, c2), shadow=NIGHTSH)); T.uv_box(o, 1.7)
    for z in (1.52, h - .05): T.box(f"cn{k}{z}", (w_ + .02, .16, .12), (xm, HB - .06, z), WD_)
    bm = bmesh.new(); a = [bm.verts.new(p) for p in ((x - .06, HB - .2, h), (x + w_ + .06, HB - .2, h), (x + w_ - .1, HB + 1.3, h + 1.1), (x + .1, HB + 1.3, h + 1.1))]; bm.faces.new(a); o = T.mesh_obj(f"rf{k}", bm, ROOF, W, smooth=False); T.uv_box(o, 2); box(f"chm{k}", .36, .36, .9, (x + .45, HB + .9, h + 1.0), T.toon("ld_chm", "#a8506a", shadow=NIGHTSH), .01, c=W)
    n = 2
    for r_, z in enumerate((2.15, 3.25) if h > 4.1 else (2.25, 3.1)):
        for i in range(n):
            xx = x + w_ * (i + .5) / n; lit = (k * 3 + r_ * 2 + i) % 5 not in (1, 3); picture(f"wi{k}{r_}{i}", WN[(k + i) % 4 == 0] if lit else DKW, .56, .80 if r_ == 0 else .66, (xx, HB - .02, z + .02), c=W, d=.03)
            for s in (-1, 1): T.box(f"wa{k}{r_}{i}{s}", (.07, .10, (.80 if r_ == 0 else .66) + .12), (xx + s * .31, HB - .04, z + .02), WD_); T.box(f"wb{k}{r_}{i}{s}", (.76, .12, .07), (xx, HB - .05, z + .02 + s * ((.80 if r_ == 0 else .66) / 2 + .03)), WD_)
    dx = x + w_ * (.27 if k % 2 else .73); box(f"dr{k}", .62, .06, 1.24, (dx, HB - .02, .66), T.toon(f"ld_dr{k % 3}", ("#2fa39a", "#e2466a", "#3f6fd0")[k % 3], shadow=NIGHTSH), .01, c=W); _hull(_cyl(f"dkn{k}", .028, .04, (dx + .20, HB - .07, .66), GLD, (math.pi / 2, 0, 0)), .006, taper=0)
    for s in (-1, 1): T.box(f"df{k}{s}", (.09, .14, 1.36), (dx + s * .36, HB - .05, .68), WD_)
    T.box(f"dt{k}", (.86, .20, .12), (dx, HB - .08, 1.38), WD_); T.box(f"ds{k}", (.80, .30, .10), (dx, HB - .16, .10), T.toon("ld_kerb", "#d8cdf0", shadow=NIGHTSH)); wx = x + w_ * (.73 if k % 2 else .27); picture(f"wg{k}", WN[k % 3 == 1], .62, .72, (wx, HB - .02, .98), c=W, d=.03)
    for s in (-1, 1): T.box(f"wga{k}{s}", (.07, .10, .84), (wx + s * .34, HB - .04, .98), WD_); T.box(f"wgb{k}{s}", (.82, .12, .07), (wx, HB - .05, .98 + s * .39), WD_)
    x += w_
MN = _cyl("moon", 1.5, .1, (2.6, 20, 11.2), T.flat("ld_moon", "#fff3c0", 1.15), (math.pi / 2, 0, 0)); MN.visible_shadow = False
for i in range(26): R_ = random.Random(i); o = _cyl(f"sta{i}", .05 + .04 * (i % 3), .02, (R_.uniform(-16, 14), 22, R_.uniform(8.5, 19)), T.flat("ld_star", "#ffffff", 1.1), (math.pi / 2, 0, 0)); o.visible_shadow = False
for i, lx in enumerate((-6.3, -3.75, -1.55, 1.42, 4.0)):
    y = 1.25; rod(f"lp{i}", V((lx, y, 0)), V((lx, y, 1.95)), .035, IRONP); _hull(_cyl(f"lpb{i}", .08, .16, (lx, y, .08), IRONP), .008, taper=0); o = lathe(f"lg{i}", [(0, 0), (.075, 0), (.12, .26), (0, .26)], T.flat("ld_glass", "#ffe27a", 1.35), "noline", 6); o.location = (lx, y, 1.97); _hull(o, .012, taper=0); o = lathe(f"lt{i}", [(.15, 0), (.05, .12), (0, .15)], IRONP, "noline", 6); o.location = (lx, y, 2.23); _hull(o, .008, taper=0)
    for r, al in ((.52, .10), (.32, .16)): g = _cyl(f"lgl{i}{r}", r, .002, (lx, y + .20, 2.10), T.flat(f"ld_gl{r}", "#ffd86a", 1., al), (math.pi / 2, 0, 0)); g.visible_shadow = False
    g = _cyl(f"lgf{i}", .75, .003, (lx, y - .25, .008), T.flat("ld_pool", "#ffd86a", 1., .16)); g.visible_shadow = False
# the apple tree
TX, TY_ = -.62, .62; BRK = sf("ld_bark", "#8a5a4a"); LF1, LF2 = [soft(f"ld_leaf{i}", c, shade=(.50, .56, .84), lo=-.1, hi=1.) for i, c in enumerate(("#3fa86a", "#57c070"))]
o = lathe("trunk", [(0, 0), (.20, 0), (.13, .18), (.10, .7), (.10, 1.5), (.13, 1.9), (0, 1.95)], BRK, "noline", 20, smooth=True); o.location = (TX, TY_, 0); _hull(o, .011, taper=0); torus("trg", .34, .05, (TX, TY_, .05), (0, 0, 0), T.toon("ld_kerb", "#d8cdf0", shadow=NIGHTSH), seg=30); _cyl("trs", .32, .06, (TX, TY_, .03), sf("ld_soil", "#6a4060"))
rod("brn1", V((TX, TY_, 1.55)), V((-.02, .42, 2.62)), .045, BRK); rod("brn2", V((TX, TY_, 1.6)), V((TX - .5, TY_, 2.5)), .045, BRK)
def leafy(n, r, p, m, sd):
    bm = T.bm_sphere(1, 32, 20); nz = random.Random(sd); q = [nz.uniform(0, 6.28) for _ in range(4)]
    for v in bm.verts: c = v.co; k = 1 + .07 * math.sin(6 * math.atan2(c.z, c.x) + q[0]) * (1 - abs(c.y)) + .05 * math.sin(7 * c.y + q[1]) * math.cos(5 * c.x + q[2]); v.co = c * k * r; v.co.y *= .72
    o = T.mesh_obj(n, bm, m, "noline", smooth=True); o.location = p; _hull(o, .014, taper=0)
for i, (dx, dy, z, r) in enumerate(((0, .1, 2.75, .60), (-.62, .05, 2.50, .44), (.55, -.10, 2.72, .46), (.28, .05, 3.12, .42), (-.35, .1, 3.05, .44), (.98, -.30, 2.60, .30))): leafy(f"lf{i}", r, (TX + dx, TY_ + dy, z), (LF1, LF2)[i % 2], i)
def apple(n, k=1.):
    e = _em(n); o = lathe(n + "b", [(0, .055), (.03, .068), (.07, .058), (.088, .010), (.075, -.045), (.035, -.078), (0, -.070)], sf("apple", "#ff3b3b", gloss=.5), "noline", 28, smooth=True); A(e, o, .008); o = rod(n + "s", V((0, 0, .05)), V((.015, 0, .11)), .008, BRK, c="noline"); A(e, o, .004); o = T.ell(n + "l", (.040, .010, .020), (.050, 0, .10), LF2, c="noline", seg=14, rings=8); o.rotation_euler = (0, -.4, 0); A(e, o, .005); e.scale = (k,) * 3; return e
for i, (dx, dz) in enumerate(((-.70, 2.42), (-.35, 2.80), (.10, 2.52), (.42, 2.98), (.30, 2.62), (-.12, 3.15))): apple(f"ap{i}").location = (TX + dx, TY_ - .40 - .03 * (i % 2), dz)
finish_uv()
AP = apple("apx", 1.15); APX = V((.02, NY - .02, 2.30)); STK = rod("apst", V((APX.x, APX.y, 2.40)), V((TX + .75, TY_ - .3, 2.60)), .010, BRK)
# ---------------- cast and props
TH = thief(); NW = newton(); SK = sack("sk", k=.80); SV = Rig("sv", 26, .024); ST = stars(9); QM = stars(5, "sq", "#ffffff")
NT = _em("nt"); o = rod("ntp", V((0, 0, -.80)), V((0, 0, .50)), .018, WOODP, c="noline"); A(NT, o, .006); o = torus("ntr", .165, .016, (0, 0, .66), (math.pi / 2, 0, 0), GLD, c="noline", seg=36); A(NT, o, .006)
for i in range(-3, 4): a = .165 * math.sin(math.acos(i / 4)); [(setattr(q, "parent", NT)) for q in (rod(f"nm{i}", V((i * .041, .01, .66 - a)), V((i * .041, .01, .66 + a)), .005, WHT, c="noline"), rod(f"nn{i}", V((-a, .01, .66 + i * .041)), V((a, .01, .66 + i * .041)), .005, WHT, c="noline"))]
VV = .055
def nx(f): t = 708 - f; return -VV * (t - 5) if t > 10 else -VV * t * t / 20 if t > 0 else 0.
def txx(f): return -VV * (703 - f) + 1.12 + .0013 * max(0, f - 672) ** 2
def anim(f):
    for o in [*ST, *QM, SK]: show(o, 0)
    SV.reset(); TH.hide(); w = math.sin(f * .33); X = nx(f); go = 1 - ss((f - 700) / 9); tn = ss((f - 703) / 8); T_ = txx(f)
    if T_ < 2.2:
        d = T_ + 4; b = .02 * abs(math.sin(d / .66 * math.tau)); skp = V((T_ - .20, TY - .26, .86 + b)); walk(TH, f, T_, TY, 84, d, expr="pt_scream" if (f // 13) % 3 else "worried", armR=skp, armL=(.20, -.16 + .08 * w, .80), lean=.16, head_yaw=-.85 if f < 690 else -.3, head_tilt=.05 * w)
        grab(SK, TH, "R", k=.80); SK.rotation_euler = (0, .35 + .14 * math.sin(d / .33 * math.pi), 0); SV.spray(f, 640, 706, lambda t: (txx(t) - .34, TY - .28, .62), .015, 2, (-.004, -.003), 34)
    pt = ss((f - 713) / 6) * (1 - ss((f - 733) / 7)); sw = 40 + 22 * math.cos((f - 648) * .30); hero = ss((f - 706) / 7); n = f - HIT; hitk = bump(f, HIT + 1, 5); dz = HIT <= f < CATCH - 3
    gr = V((X + .16, NY - .26, .74 + .02 * abs(math.sin((X + 4) / .66 * math.tau)))).lerp(V((-.30, NY - .16, .82)), hero); NT_ang = D2(lerp(90 - sw, 0, hero)); 
    al = V((X + .30, NY - .20, .98)).lerp(V((X + .16, NY - .12, .62)), hero).lerp(V((.27, NY - .16, .80)), hero * (1 - pt)).lerp(V((.33, NY - .20, 1.10 + .02 * w)), pt)
    # the apple: hangs, wobbles, drops, bounces off his head into his hand
    top = V((.02, NY - .02, 1.475)); hand = V((.30, NY - .24, .98)); t0 = HIT - 11.5; G_ = (APX.z - top.z) * 2 / 11.5 ** 2
    if f < t0: ap = APX.copy(); rt = .22 * math.sin(f * 1.1) * ss((f - 728) / 8)
    elif f < HIT: ap = APX - V((0, 0, G_ * (f - t0) ** 2 / 2)); rt = 0
    elif f < CATCH: t = (f - HIT) / (CATCH - HIT); ap = top.lerp(hand + V((0, 0, .09)), t); ap.z += .34 * 4 * t * (1 - t); rt = t * 7
    else: hold = ss((f - CATCH) / 7); cd = V((0, 0, -.06 * math.exp(-(f - CATCH) / 3) * math.sin((f - CATCH) * .9))); hh = hand.lerp(V((.29, NY - .26, 1.06)), hold) + cd; ap = hh + V((0, -.01, .09)); rt = 7 * (1 - hold) + .06 * w * hold
    if HIT <= f < CATCH: al = al.lerp(hand, ss((f - HIT - 3) / 7))
    elif f >= CATCH: al = hh
    AP.location = ap; AP.rotation_euler = (0, rt, 0)
    ex = "angry" if f < 706 else "smug" if f < 716 else "smile" if f < 736 else "happy" if f < 747 else "smile" if f < HIT else "pained" if f < HIT + 5 else "ck_dizzy" if f < CATCH else "gr_awe" if f < 773 else "dl_wink"
    walk(NW, f, X, NY, lerp(84, 6, tn), X + 4, go, expr=ex, armR=gr, armL=al, lean=.14 * go, head_yaw=-.30 * go + .22 * ss((f - 727) / 6) * (1 - ss((f - 736) / 6)) + .25 * ss((f - CATCH) / 5), head_tilt=.05 * w * (1 - go) - .10 * hitk + .09 * math.sin(n * .7) * dz, head_nod=-.10 * pt + .22 * hitk + .10 * ss((f - CATCH) / 5), squash=1 - .14 * hitk)
    NT.location = NW.ch.hand_world("R"); NT.rotation_euler = (0, NT_ang, 0)
    if f >= HIT: burst(ST, f, HIT, top + V((0, -.1, .02)), .20, .44, .080, 14)
    if f > 712: burst(QM, f, 717, (0, NY - .2, 1.15), .42, .56, .06, 16)
    if f >= CATCH: burst(ST, f, 770, ap, .13, .24, .045, 12)
    c = lerp(nx(f) + .55, .02, ss((f - 676) / 38)); q = f - 648; fk = lambda: V((nx(f), NY, 1.))
    cams(f, [(648, 0, 716, (c - .55 + .004 * q, -4.10, 1.16), (c, 0, 1.02), 45, (c - .20 + .001 * q, -3.75, 1.12), (c, 0, 1.04), 45, 1.4, 4.5, fk, .2), (694, 26, 742, (.30, -3.60, 1.02), (.02, 0, 1.10), 44, (.10, -3.95, 1.10), (.00, 0, 1.32), 45, -1.2, 4.5, fk, .15), (736, 20, 782, (-.05, -4.15, 1.16), (.0, 0, 1.40), 45, (.26, -2.90, 1.14), (.05, 0, 1.12), 44, 1.0, 4.5, fk, .15)])
KICKS += [(HIT, .8)]
if __name__ == "__main__": run2(anim)
