# Today's street, bright day. 781-951 "But pennies? Smooth. Nobody bothers to rob a penny. Today, the quarters in your pocket have no silver in them."
import os; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl
from kit import _bk
SLIP, FALL, CUT, PULL, OPEN = 796, 853, 858, 882, 916
# ---------------- set
PV = T.toon("sr_pave", "#ffffff", tex=P.tiles("sr_pave", "#f0dcc0", "#b89f98", n=6, size=1024, seed=5), shadow=SH); o = T.box("walk", (34, 4.4, .16), (0, -.6, -.08), PV); T.uv_box(o, 2.4); T.box("kerb", (34, .16, .20), (0, -2.84, -.10), T.toon("sr_kerb", "#d8cbbf", shadow=SH)); o = T.box("road", (34, 8, .1), (0, -6.9, -.20), T.toon("sr_road", "#ffffff", tex=P.asphalt("sr_road", "#6a6678"))); T.uv_box(o, 3)
x = -11.2
for w_, h, k in ((4.4, 6.6, 2), (4.6, 5.8, 5), (4.5, 6.4, 1), (4.4, 6.0, 6), (4.6, 6.8, 3)): building(x, x + w_, h, 1, k); x += w_
KX, KY = -3.3, -.35; PX, PY = .28, -.10
tree("tr1", -1.55, 1.0, 2.5, FAR, .8, 3); tree("tr2", 2.35, .95, 2.6, FAR, .85, 5); lamp("lm1", 1.35, 1.2, FAR); lamp("lm2", -4.95, 1.2, FAR); planter("pl1", -.72, 1.28, W, .24, .42); planter("pl2", KX + .74, .34, W, .27, .60, "#ff8a5a"); planter("pl3", KX - .85, 1.2, W, .24, .42, "#ffd23f")
for i, a in enumerate(((-8, 30, 15, 2.6), (4, 34, 18, 3.2))): cloud(f"cl{i}", *a, 60 + i)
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
        fk = lambda: V((-.2, -.3, .9)); cams(f, [(781, 0, 824, (-.66, -4.15, 1.18), (-.10, 0, .86), 44, (-.38, -3.90, 1.08), (-.14, 0, .82), 44, -1.4, 4.5, fk, .25), (812, 22, 860, (.10, -4.10, 1.20), (-.06, 0, .84), 45, (.34, -4.55, 1.28), (.10, 0, .74), 45, 1.2, 4.5, fk, .15)]); return
    # ---- the quarter from the pocket: ridges, but copper inside
    PN.put((PX, PY, -9)); pk = V((KX + .11, KY - .13, .56)); hc = V((KX + .02, KY - .33, .85)); out = ss((f - PULL + 5) / 7); op = ss((f - OPEN + 3) / 5) * (1 - ss((f - 935) / 6)); dv = ss((f - 934) / 9)
    c0 = pk.lerp(hc, out) + V((0, 0, .10 * math.sin(math.pi * out) + .010 * w * out)); yw = lerp(-20, 32, out) + 6 * w * (1 - dv) * (1 - op); yw = lerp(yw, 84, dv); th = .0105 + .0110
    ya, yb = lerp(yw, -26, op), lerp(yw, 20, op); F = fdir(yw); a_ = (c0 + F * th).lerp(hc + V((.205, .02, .03)), op); b_ = c0.lerp(hc + V((-.19, .0, .03)), op); jl = 14 * bump(f, OPEN + 1, 5)
    if f > PULL - 5: A1.put(a_, ya - jl, 0); A2.put(b_, yb + jl, 0); A3.put(b_ - fdir(yb + jl) * th, yb + jl, 0)
    if dv > 0.001 and op < .02: pass
    gr = lambda c, y, s: c + (Matrix.Rotation(D2(y), 3, "Z") @ V((s * QR * .93, .0, -.05)))
    hr = V((KX - .17, KY - .06, .55)).lerp(gr(b_, yb, -1), ss((f - 893) / 8)); hl = pk.lerp(gr(a_, ya, 1), ss((f - PULL + 6) / 5)) if f > PULL - 6 else pk + V((.0, 0, .030 * math.sin(f * 1.1))); lowr = V((0, 0, -.10)) * dv; hr, hl = hr + lowr, hl + lowr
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
