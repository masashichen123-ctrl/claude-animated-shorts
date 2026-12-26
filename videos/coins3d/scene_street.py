# Today's street, bright day. 781-951 "But pennies? Smooth. Nobody bothers to rob a penny. Today, the quarters in your pocket have no silver in them."
import os; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl
from kit import _bk
SLIP, FALL, CUT, PULL, OPEN = 796, 853, 858, 882, 916
# ---------------- set
PV = T.toon("sr_pave", "#ffffff", tex=P.tiles("sr_pave", "#f0dcc0", "#b89f98", n=6, size=1024, seed=5), shadow=SH); o = T.box("walk", (34, 4.4, .16), (0, -.6, -.08), PV); T.uv_box(o, 2.4); T.box("kerb", (34, .16, .20), (0, -2.84, -.10), T.toon("sr_kerb", "#d8cbbf", shadow=SH)); o = T.box("road", (34, 8, .1), (0, -6.9, -.20), T.toon("sr_road", "#ffffff", tex=P.asphalt("sr_road", "#6a6678"))); T.uv_box(o, 3)
# houses in happy colours with a gap on each side of them, so that the eye runs on into the park behind
while len(FAC) < 40: FAC.append(FAC[0])
FAC.extend([("p", "#ff9a6a", "#fff1d8", "blue", "#2f8f98"), ("p", "#ffd25e", "#fff6e2", "teal", "#e2556a"), ("p", "#7fd0c8", "#fff1d8", "blue", None), ("b", "#e0605a", "#fff1d8", "teal", None), ("p", "#f79ab4", "#fff6e2", "blue", "#5a63c0")])
KX, KY = -3.3, -.35; PX, PY = .28, -.10
for x0, x1, h, k in ((-12.4, -8.0, 6.4, 43), (-7.9, -3.22, 6.0, 41), (-1.60, .62, 5.6, 40), (3.4, 7.8, 6.2, 44), (7.9, 12.0, 5.9, 42)): building(x0, x1, h, 1, k)
GRS = T.toon("sr_grass", "#7fce5a", shadow=(.50, .66, .80)); T.box("lawn", (90, 60, .1), (0, 38.4, -.07), GRS); T.box("lane", (2.7, 12, .04), (2.0, 7.4, .0), PV); T.box("lane2", (1.55, 12, .04), (-2.42, 7.4, .0), PV)
for i, (x, y, r, c) in enumerate(((-9, 38, 11, "#64b45c"), (6, 44, 14, "#57a868"), (20, 40, 11, "#74c060"), (-24, 42, 13, "#57a868"))): T.ell(f"hill{i}", (r * 1.6, r, r * .42), (x, y, -.4), T.toon("sr_h" + c[1:], c, shadow=(.55, .68, .84)), c=FAR, seg=40, rings=20)
for i, (x, y, h, c) in enumerate(((3.6, 17, 2.9, "#ff8a7a"), (6.6, 18, 3.4, "#ffd25e"), (-4.6, 17, 3.2, "#8fc0f0"), (-7.8, 18, 2.8, "#ff9a6a"), (9.6, 17, 3.0, "#f79ab4"))):
    T.box(f"fh{i}", (2.4, 2, h), (x, y, h / 2), T.toon("sr_f" + c[1:], c, shadow=SH), c=FAR); bm = bmesh.new(); q = [bm.verts.new(p) for p in ((x - 1.4, y - 1.05, h), (x + 1.4, y - 1.05, h), (x, y - 1.05, h + 1.2))]; r = [bm.verts.new((v.co.x, y + 1, v.co.z)) for v in q]; bm.faces.new(q); bm.faces.new((q[1], r[1], r[2], q[2])); bm.faces.new((r[0], q[0], q[2], r[2])); T.mesh_obj(f"fr{i}", bm, T.toon("sr_roof", "#c8504a", shadow=SH), FAR, smooth=False)
    for s in (-.6, .6): T.box(f"fw{i}{s}", (.55, .06, .8), (x + s, y - 1.02, h * .58), T.toon("sr_fw", "#5aa8e8", shadow=SH), c=FAR)
for i, (x, y, h) in enumerate(((1.1, 10, 1.8), (3.3, 9, 2.0), (-3.4, 9.5, 1.7), (-1.3, 11, 2.0), (2.9, 11, 2.1))): tree(f"tr{i}", x, y, h, FAR, .75, 3 + i, True)
for i, a_ in enumerate(((-7, 46, 15, 2.6), (5, 50, 19, 3.2), (12, 48, 12, 2.4), (-1, 50, 11, 2.2))): cloud(f"cl{i}", *a_, 60 + i)
# striped awnings, hanging signs and goods in front of the shops
def awning(n, xa, xb, z, c1, c2, k=8):
    m1, m2 = sf("aw" + c1[1:], c1), sf("aw" + c2[1:], c2); w_ = (xb - xa) / k
    for i in range(k): T.box(f"{n}{i}", (w_, 1.0, .035), (xa + w_ * (i + .5), 1.14, z + .02), m2 if i % 2 else m1, rot=(.36, 0, 0)); o = lathe(f"{n}s{i}", [(0, 0), (w_ * .5, 0), (w_ * .5, .025), (0, .025)], m2 if i % 2 else m1, W, 22); o.location = (xa + w_ * (i + .5), .675, z - .165); o.rotation_euler = (math.pi / 2, 0, 0)
    box(n + "b", xb - xa + .06, .035, .09, ((xa + xb) / 2, .655, z - .12), GLD, .01, c=W)
awning("awa", -1.58, .02, 2.40, "#ff4f5e", "#fff6e2"); awning("awb", -7.5, -4.72, 2.40, "#2f9fd8", "#fff6e2", 12)
def crate(n, x, y, z, c, fr, r=.062, w_=.50):
    o = box(n, w_, .30, .17, (x, y, z + .085), WOODP, .01, c=W); T.box(n + "l", (w_ - .06, .24, .01), (x, y, z + .172), sf("cr_in", "#7a4630")); R_ = random.Random(int(x * 100))
    for i in range(4):
        for j in range(2): o = T.ell(f"{n}{i}{j}", (r, r, r * .95), (x - w_ * .36 + w_ * .24 * i, y - .065 + .125 * j, z + .20 + R_.uniform(-.008, .012)), sf("fr" + c[1:], c, gloss=.4), c="noline", seg=16, rings=10); _hull(o, .007, taper=0)
for i, (x, c) in enumerate(((-1.30, "#ff4438"), (-.76, "#ffb52e"), (-5.55, "#ff8a2e"), (-5.0, "#8ed04a"))):
    T.box(f"tbx{i}", (.52, .34, .42), (x, 1.28, .21), sf("tbx", ("#2fa39a", "#e2556a")[i % 2])); crate(f"cr{i}", x, 1.22, .42, c, 0)
def sign(d, S, c, k):
    w, h = S; d.ellipse((4, 4, w - 4, h - 4), fill=c, outline="#33244a", width=16)
    if k == 0: d.ellipse((w * .27, h * .34, w * .73, h * .78), fill="#ff4438", outline="#33244a", width=10); d.line((w * .5, h * .36, w * .56, h * .20), fill="#33244a", width=14); d.ellipse((w * .55, h * .19, w * .74, h * .30), fill="#57b050")
    else: d.polygon([(w * .28, h * .44), (w * .72, h * .44), (w * .64, h * .80), (w * .36, h * .80)], fill="#ff9a5a", outline="#33244a"); [d.ellipse((w * x - 40, h * y - 40, w * x + 40, h * y + 40), fill="#ff6a9a", outline="#33244a", width=8) for x, y in ((.36, .36), (.5, .26), (.64, .36))]
for i, (x, k) in enumerate(((.34, 0), (-3.46, 1))): rod(f"sgr{i}", V((x, 1.55, 2.62)), V((x, .80, 2.62)), .022, IRON); picture(f"sg{i}", tex(f"sr_sign{i}", (360, 360), lambda d, S, k=k: (d.rectangle((0, 0, *S), fill="#33244a"), sign(d, S, ("#fff1c8", "#c8f0e8")[k], k))), .46, .46, (x, .84, 2.34), c=W, d=.04)
lamp("lm1", 2.05, 1.9, FAR); planter("pl1", .28, 1.30, W, .22, .40, "#ff5a8a"); planter("pl2", KX + .74, .34, W, .27, .60, "#ff8a5a"); planter("pl3", KX - .95, 1.36, W, .20, .36, "#ffd23f")
finish_uv()
# ---------------- cast and props
TH = thief(); K = kid(); PB = Act(Char("pb", shirt="#2fa39a", hair="#7a3f22"), 21); FT = filetool("ft"); ST = stars(9); PN = Coin("pn", .60, .085, "mouse", "copper", n=119, ridge=0.); SQ = stars(6, "sq", "#ffffff")
QR = .17; A1 = Coin("qa", QR, .0105, "cat", n=60, ol=.006); A2 = Coin("qb", QR, .0110, "cat", "copper", n=60, ol=.006, relief=False); A3 = Coin("qc", QR, .0105, "cat", n=60, ol=.006)
def fdir(y): return V((math.sin(D2(y)), -math.cos(D2(y)), 0))
def anim(f):
    for o in [*ST, *SQ, FT]: show(o, 0)
    for c in (A1, A2, A3): c.put((0, 0, -9))
    PB.hide(); w = math.sin(f * .33)
    if f < CUT:                          # ---- the smooth penny
        K.hide(); n = f - SLIP; X0, Y0 = -.52, -.36
        wob = 0 if f < SLIP else 5 * math.exp(-(f - SLIP) / 9) * math.sin((f - SLIP) * .62); tl = 90 * max(0, min(1, (f - 839) / (FALL - 839))) ** 2.6 + wob * (f < 839) * .6; m = f - FALL; tl -= 7 * math.sin(min(1, max(0, m) / 5) * math.pi) * (m >= 0); yw = 34 + .0 * w; up = Matrix.Rotation(D2(yw), 3, "Z") @ V((0, -math.sin(D2(tl)), math.cos(D2(tl)))); fw = Matrix.Rotation(D2(yw), 3, "Z") @ V((0, -math.cos(D2(tl)), -math.sin(D2(tl))))
        PN.put(V((PX, PY, .0)) + up * .60 - fw * .085 * math.sin(D2(tl)), yw, 0, tl)
        gu = ss((f - 819) / 9); away = ss((f - 831) / 6)
        con = PN.rim(152, .0, .02); sk = .05 * math.sin((f - 781) * .9); tg = (PN.rim(146) - PN.rim(158)).normalized(); con = con + tg * sk
        if f < SLIP:
            TH.at(X0, Y0, 52); hd = con - tg * .22; TH.pose(f, "smug" if f < 789 else "bs_huh", armL=V((X0 + .22, Y0 - .28, .80)) if False else hd, armR=V((X0 - .12, Y0 - .20, .62)), lean=.12, head_tilt=.04 * w, head_nod=.04); show(FT, .9); FT.location = TH.ch.hand_world("L"); FT.rotation_mode = "QUATERNION"; FT.rotation_quaternion = V((1, 0, 0)).rotation_difference(tg)
        elif f < 830:
            u = min(1, n / 9); fl = math.sin(math.pi * u); b = .05 * math.exp(-max(0, n - 9) / 3) * abs(math.sin((n - 9) * .7)) if n > 9 else 0; z = (-.43 * ss(u) + .16 * fl + b) * (1 - gu); x = lerp(X0, X0 - .10, u); lg = (1 - gu) * ss(u * 1.6)
            p1 = V((x + .22, Y0 - .16, .82 + z)); p2 = V((x - .22, Y0 - .10, .82 + z)).lerp(V((x - .17, Y0 - .1, .56 + z)), gu)
            TH.at(x, Y0 - .03 * u, lerp(52, 26, u), z); TH.pose(f, "pt_scream" if n < 10 else "ck_dizzy" if f < 818 else "angry", nb=True, breathe=False, armL=p1.lerp(V((x + .30, Y0 - .1, 1.15 + z)), fl), armR=p2.lerp(V((x - .30, Y0 - .1, 1.12 + z)), fl), legs=tuple(tuple(V((c * .085, 0, 0)).lerp(V((c * .13, -.50, .455)), lg)) for c in (1, -1)), lean=-.25 * fl, squash=1 - .12 * math.exp(-max(0, n - 9) / 2.5) * (n >= 9), head_yaw=.15, head_tilt=.10 * math.sin(n * .5) * (10 < n < 22))
            q = min(1, n / 11); p0 = PN.rim(152, 0, .02); FT.location = p0.lerp(V((-.95, -.62, .03)), q) + V((0, 0, .45 * 4 * q * (1 - q))); FT.rotation_mode = "XYZ"; FT.rotation_euler = (0, (1 - q) * 9, .5 * q); show(FT, .9)
        else:
            s_ = ss((f - 829) / 4) * (1 - ss((f - 838) / 5)); d = max(0, f - 836) * .046; x = X0 - .10 - d * .55; y = Y0 - .03 + 0 * d; tn = ss((f - 833) / 6); wv = V((X0 + .20, Y0 - .22, 1.06 + .06 * math.sin(f * 1.0)))
            walk(TH, f, x, y, lerp(26, -62, tn), d, ss((f - 835) / 4), expr="bored" if f < FALL else "pt_huh", armL=V((x + .16, y - .1, .56)).lerp(wv, s_), armR=V((x - .17, y - .1, .56)), head_tilt=.05 * w, head_yaw=.5 * ss((f - FALL) / 2)); FT.location = (-.95, -.62, .03); FT.rotation_mode = "XYZ"; FT.rotation_euler = (0, 0, .5); show(FT, .9)
        d = max(0, f - 806) * .044; px = 1.75 - d
        if f > 806: walk(PB, f, px, .62, -84, d, expr="happy" if (f // 9) % 2 else "smile", head_tilt=.05 * w)
        burst(ST, f, SLIP, PN.rim(150, -.1, .03), .10, .28, .06, 12) if f < FALL else burst(ST, f, FALL, (PX + .3, PY - .5, .12), .40, .75, .075, 12)
        if f < 796: burst(SQ, f, 783, (PX + .12, PY - .35, .78), .30, .55, .07, 14)
        fk = lambda: V((-.2, -.3, .9)); cams(f, [(781, 0, 824, (-.66, -4.15, 1.18), (-.10, 0, .86), 44, (-.38, -3.90, 1.08), (-.14, 0, .82), 44, -1.4, 4.5, fk, .25), (812, 22, 860, (.10, -4.10, 1.20), (-.06, 0, .84), 45, (.42, -4.75, 1.30), (.30, 0, .76), 45, 1.2, 4.5, fk, .15)]); return
    # ---- the quarter from the pocket: ridges, but copper inside
    PN.put((PX, PY, -9)); pk = V((KX + .11, KY - .13, .56)); hc = V((KX + .02, KY - .33, .85)); out = ss((f - PULL + 5) / 7); op = ss((f - OPEN + 3) / 5) * (1 - ss((f - 935) / 6)); dv = ss((f - 934) / 11)
    hc = hc.lerp(V((KX - .36, KY - .20, .80)), dv); c0 = pk.lerp(hc, out) + V((0, 0, .10 * math.sin(math.pi * out) + .010 * w * out)); yw = lerp(-20, 32, out) + 6 * w * (1 - dv) * (1 - op); yw = lerp(yw, 84, dv); th = .0105 + .0110
    ya, yb = lerp(yw, -26, op), lerp(yw, 20, op); F = fdir(yw); a_ = (c0 + F * th).lerp(hc + V((.205, .02, .03)), op); b_ = c0.lerp(hc + V((-.19, .0, .03)), op); jl = 14 * bump(f, OPEN + 1, 5)
    if f > PULL - 5: A1.put(a_, ya - jl, 0); A2.put(b_, yb + jl, 0); A3.put(b_ - fdir(yb + jl) * th, yb + jl, 0)
    if dv > 0.001 and op < .02: pass
    gr = lambda c, y, s: c + (Matrix.Rotation(D2(y), 3, "Z") @ V((s * QR * .50, -.045, -QR * .84)))
    hr = V((KX - .17, KY - .06, .55)).lerp(gr(b_, yb, -1), ss((f - 893) / 8)); hl = pk.lerp(gr(a_, ya, 1), ss((f - PULL + 6) / 5)) if f > PULL - 6 else pk + V((.0, 0, .030 * math.sin(f * 1.1))); lowr = V((0, 0, 0)) * dv; hr = hr.lerp(c0 + V((.040, .02, -.07)), ss((f - 935) / 5)); hl = hl.lerp(V((KX + .17, KY - .06, .55)), ss((f - 934) / 6))
    if f < 873: kx = KX - .75 * (1 - ss((f - 846) / 27)); pk0 = V((kx + .13, KY - .11, .56)); walk(K, f, kx, KY, lerp(70, 6, ss((f - 861) / 11)), kx - KX + 4, 1 - ss((f - 862) / 10), expr="happy" if f < 868 else "bs_huh", armL=V((kx + .16, KY - .10 + .08 * w, .56)).lerp(pk, ss((f - 864) / 8)), armR=hr + V((kx - KX, 0, 0)), head_tilt=.05 * w)
    else: K.at(KX, KY, 6, hop(f, PULL, PULL + 9, .05)); K.pose(f, "bs_huh" if f < PULL - 2 else "dl_joy" if f < 902 else "smile" if f < OPEN - 1 else "gr_awe" if f < 930 else "smile", nb=PULL < f < 895, armL=hl, armR=hr, head_nod=.10 * (f < PULL) + .12 * out, head_tilt=(.07 if f < PULL else .04) * w, lean=.04 + .04 * op, legs=((.085, 0, 0), (-.085, 0, 0)))
    # the thief comes up behind the flowers, sees copper, and gives up
    d = 1.15 * ss((f - 880) / 21); X, Y = KX + .72 + 1.15 - d, .80; r = f > 880; sad = ss((f - OPEN - 2) / 7)
    TH.hide()
    if r:
        z = .04 * bump(f, 904, 4); go = 1 - ss((f - 896) / 5); fw_ = [tuple(q) for q in walk_feet(d / .66, .33, .085)]; TH.at(X, Y, lerp(-26, -80, go), z); TH.pose(f, legs=[tuple(V(b).lerp(V(q), go)) for q, b in zip(fw_, ((.085, 0, 0), (-.085, 0, 0)))], lean=.10 * go + .10 * sad, expr= "dl_joy" if f < OPEN + 1 else "pt_huh" if f < OPEN + 6 else "bs_beg", armL=V((X + .20, Y - .20, 1.02 + z)).lerp(V((X + .17, Y - .10, .60 + z)), sad), armR=V((X - .20, Y - .22, .98 + z + .03 * w)).lerp(V((X - .17, Y - .10, .60 + z)), sad), head_yaw=-.15, head_nod=.05 + .22 * sad, head_tilt=.06 * w * (1 - sad) - .08 * sad); FT.rotation_mode = "XYZ"; FT.location = TH.ch.hand_world("L"); FT.rotation_euler = (0, lerp(-1.1, 1.3, sad), 0); show(FT, .8)
    if f < 902: burst(ST, f, PULL + 1, c0 + V((0, -.05, 0)), .24, .38, .050, 12)
    k_ = QR / .66; e0 = c0 + V((0, 0, 0)); fk = lambda: V((KX, KY, 1.)); cams(f, [(858, 0, 914, (KX - .42, -3.85, 1.16), (KX + .10, 0, 1.0), 44, (KX - .05, -3.25, 1.10), (KX + .14, 0, .98), 44, -1.2, 4.5, fk, .25), (902, 18, 944, (KX + .12, -3.40, 1.12), (KX + .24, 0, .98), 44, (KX + .02, -3.15, 1.08), (KX + .22, 0, .97), 44, .8, 4.5, fk, .15), (935, 16, 954, e0 + V((-.72, -2.05, .28)) * k_ * 1.0, e0 + V((-.18, -.35, .16)) * k_, 40, e0 + V((-.72, -2.05, .28)) * k_, e0 + V((-.18, -.35, .16)) * k_, 40, 0, 5, lambda: e0, 0)])
def hop(f, a, b, h): u = (f - a) / (b - a); return h * math.sin(math.pi * u) if 0 < u < 1 else 0
KICKS += [(SLIP + 9, .5), (FALL, .7), (OPEN, .25)]
if __name__ == "__main__": run2(anim)
