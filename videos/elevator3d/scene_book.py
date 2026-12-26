# The study: a legend out of a pop-up book.   86-204 "There is an old story: a tall building in New York had slow elevators"   553-624 "Great story. Nobody knows if it is true."
import os; os.environ["BLIGHT"] = "interior"
from ekit import *; from ekit import _em, _hull, _cyl
OPEN, RISE, NYC, PASS_ = 92, 121, 146, 174; CLAP, SHRUG, FOLD, SHUT = 553, 581, 594, 609
light((.42, .66, -.70), 1.05, "#ffd9a0")
YB = 2.15; ZT = 4.6; TZ = .62
# ---------------- set
GRW = T.toon("st_wall", "#ffffff", tex=P.planks("st_wallp", "#2f8f86", "#1c5f66", 5, knots=False, nails=False, grain=.12, size=512), shadow=SH); WD = T.toon("st_wd", "#b8623a", shadow=SH); WD2 = T.toon("st_wd2", "#8a4330", shadow=SH); BACK = T.toon("st_bk", "#6a2f3a", shadow=SH)
wbox("bw", 12, .10, ZT, (0, YB + .30, ZT / 2), GRW, 2.0); ce = wbox("ceil", 12, 9, .06, (0, -2, ZT + .03), T.toon("st_ce", "#f0c88a", shadow=(.8, .7, .8)))
wbox("floor", 12, 9.5, .08, (0, -2.4, -.04), T.toon("st_floor", "#ffffff", tex=P.planks("st_flp", "#d08a52", "#8a4f38", 6, vertical=False, joints=True, size=1024), shadow=SH), 2.4)
rg = _cyl("rug", 1.0, .016, (0, .1, .008), T.toon("st_rug", "#c23a5a", shadow=SH), c=W); rg.scale = (1.75, 1.30, 1); rg = _cyl("rug2", 1.0, .02, (0, .1, .010), T.toon("st_rug2", "#ffb347", shadow=SH), c=W); rg.scale = (1.58, 1.15, 1); rg = _cyl("rug3", 1.0, .024, (0, .1, .012), T.toon("st_rug", "#c23a5a"), c=W); rg.scale = (1.48, 1.06, 1)
# shelves left and right of the window
R_ = random.Random(12); BC = [T.toon(f"st_b{i}", c, shadow=SH) for i, c in enumerate(("#e2476a", "#ffb52e", "#2f7fe0", "#7a4fd0", "#36b06a", "#ff8a4a", "#f7e2b4", "#29a7b8"))]; n_ = 0
for s in (-1, 1):
    x0, x1 = (-3.6, -.98) if s < 0 else (.98, 3.6); wbox(f"shb{s}", x1 - x0, .04, 3.75, ((x0 + x1) / 2, YB + .22, 1.875), BACK); wbox(f"shc{s}", x1 - x0 + .12, .48, .12, ((x0 + x1) / 2, YB + .02, 3.80), WD)
    for x in (x0, (x0 + x1) / 2, x1): wbox(f"shp{s}{x:.1f}", .07, .42, 3.75, (x, YB + .04, 1.875), WD)
    for j in range(8): wbox(f"shs{s}{j}", x1 - x0, .40, .05, ((x0 + x1) / 2, YB + .05, .10 + .465 * j), WD)
    for j in range(8):
        for xa, xb in ((x0 + .05, (x0 + x1) / 2 - .05), ((x0 + x1) / 2 + .05, x1 - .05)):
            x = xa
            while x < xb - .10:
                w_ = R_.uniform(.055, .115)
                if x + w_ > xb: break
                if R_.random() < .09: x += .10; continue
                if s < 0 and j == 4 and x > -2.05 and xb < -.9 + .2 and xb > -1.2: x += w_; continue     # room for the cat
                h_ = R_.uniform(.27, .38); wbox(f"bk{n_}", w_ - .006, .24, h_, (x + w_ / 2, YB + .02, .125 + .465 * j + h_ / 2), BC[R_.randrange(8)]); wbox(f"bkb{n_}", w_ - .002, .01, .025, (x + w_ / 2, YB - .102, .125 + .465 * j + h_ * .78), GOLDW, None); n_ += 1; x += w_
def nite(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((34, 34, 120), (110, 84, 200)))) for y in range(h)]; r = random.Random(5); d.ellipse((w * .62, h * .10, w * .62 + 170, h * .10 + 170), fill="#fff3c0"); [d.ellipse((a, b, a + 8, b + 8), fill="#ffffff") for a, b in ((r.randint(0, w), r.randint(0, int(h * .7))) for _ in range(40))]
    for cx, cy, q in ((.12, .98, 200), (.42, 1.04, 240), (.75, 1.0, 230), (1.0, .96, 190)): d.ellipse((w * cx - q, h * cy - q, w * cx + q, h * cy + q), fill="#2f2a78")
wbox("wf", 1.72, .12, 2.70, (0, YB + .22, 2.35), WD); o = wbox("wg", 1.46, .10, 2.44, (0, YB + .19, 2.35), emit_tex("st_ni", tex("st_nite", (900, 1500), nite), 1.0)); uvplane(o); wbox("wm0", .06, .06, 2.44, (0, YB + .13, 2.35), WD); [wbox(f"wm{i}", 1.46, .06, .06, (0, YB + .13, 1.94 + .8 * (i - 1)), WD) for i in (1, 2)]; wbox("wsill", 1.86, .34, .08, (0, YB + .08, .98), WD); wbox("wdado", 1.86, .06, .92, (0, YB + .20, .46), WD2)
drape("cl", -1.02, -.64, YB - .04, .06, 3.95, 3); drape("cr", .64, 1.02, YB - .04, .06, 3.95, 3); o = rod("crod", V((-1.2, YB - .06, 3.98)), V((1.2, YB - .06, 3.98)), .035, GLD, c="noline"); _hull(o, .008, taper=0)
# floor lamp
LX, LY = 1.42, 1.25; LE = _em("le"); LE.location = (LX, LY, 0); A(LE, _cyl("lm0", .19, .05, (0, 0, .025), GLD), .008); A(LE, rod("lm1", V((0, 0, .05)), V((0, 0, 1.95)), .022, GLD, c="noline"), .007); SHD = lathe("lm2", [(.32, 1.78), (.20, 2.18), (.19, 2.18), (.31, 1.78)], T.toon("st_shade", "#ffe7a0", shadow=(.97, .85, .65)), "noline", 36); A(LE, SHD, .010); lb = T.ell("lm3", (.10,) * 3, (0, 0, 1.86), T.flat("st_bulb", "#fffbe0", 1.4), c="noline", seg=16, rings=10); lb.parent = LE
for o in (*LE.children_recursive,): o.visible_shadow = False
glow("lgl", LX, YB - .20, 1.98, .9, .9, "#ffe3a0", .34)
# round table
TB = _em("tb"); o = _cyl("tbt", 1.0, .06, (0, 0, TZ - .03), sf("table", "#d9743e", gloss=.35)); o.scale = (1.02, .66, 1); A(TB, o, .010); o = _cyl("tbr", 1.0, .035, (0, 0, TZ - .075), sf("table2", "#9a4a32")); o.scale = (.97, .62, 1); A(TB, o, .008); A(TB, lathe("tbl", [(0, .10), (.30, .10), (.27, .125), (.10, .16), (.075, .32), (.12, .43), (.20, .54), (0, .54)], sf("table2", "#9a4a32"), "noline", 32, smooth=True), .010)
for i, (r1, z1, h1) in enumerate(((.47, .012, .045), (.37, .057, .045))): o = _cyl(f"tbf{i}", r1, h1, (0, 0, z1 + h1 / 2), sf("table" if i else "table2", "#d9743e" if i else "#9a4a32", gloss=.3)); A(TB, o, .011)       # stepped foot, flat on the rug
TB.location = (0, -.02, 0); o = _cyl("tbsh", 1.0, .004, (.10, .10, .0265), T.flat("st_fsh", "#7a1f52"), c="noline"); o.scale = (.62, .56, 1); o.visible_shadow = False
# ---------------- the book: hinge along y at x = 0; right half lies still, the cover and four sheets turn over
BK = _em("bk"); BK.location = (0, -.06, TZ); PW, PD = .56, .74; COV = sf("cover", "#6a3fc0", gloss=.3); PAP = sf("paper", "#fff4d8"); SHT = [_em(f"sh{i}") for i in range(5)]
A(BK, box("bkc", PW + .03, PD + .05, .022, (PW / 2 + .01, 0, .011), COV, .006), .008); A(BK, box("bkp", PW, PD, .042, (PW / 2, 0, .044), PAP, .004), .006); [A(BK, box(f"bkl{i}", PW + .002, PD + .002, .003, (PW / 2, 0, .033 + .009 * i), sf("paper2", "#d9b98a")), 0) for i in range(3)]
for i, e in enumerate(SHT):          # sheet 0 is the cover
    e.parent = BK; e.location = (0, 0, .072 if i == 0 else .068 - .0015 * i)
    if i == 0:
        A(e, box("cvb", PW + .03, PD + .05, .022, (PW / 2 + .01, 0, .011), COV, .006), .008); A(e, box("cvg", PW - .08, PD - .08, .006, (PW / 2 + .01, 0, .024), GLD, .002), 0); A(e, box("cvi", PW - .13, PD - .13, .008, (PW / 2 + .01, 0, .025), sf("cover2", "#8a5fe0")), 0)
        k = _cyl("cvd", .15, .012, (PW / 2 + .01, .02, .030), GLD); A(e, k, .004); st_ = star("cvs", "#fff3c0"); st_.scale = (.105,) * 3; st_.rotation_euler = (-math.pi / 2, 0, 0); st_.location = (PW / 2 + .01, .02, .040); st_.parent = e
    else: A(e, box(f"shp_{i}", PW - .006 * i, PD - .006 * i, .006, (PW / 2, 0, 0), PAP), .004)
# ---------------- the pop-up town; everything stands on the gutter, root scale z = 1 when open
TW = _em("tw"); TW.location = (0, -.02, TZ + .075); BODY = sf("tower", "#ff9a5a"); BOD2 = sf("tower2", "#ffc04a"); TRM = sf("trim", "#fff0cf")
def wins(d, S, n, m, bg, lit="#fff2a0"):
    w, h = S; d.rectangle((0, 0, w, h), fill=bg); r = random.Random(n * 7 + m)
    for i in range(n):
        for j in range(m): x, y = (i + .5) * w / n, (j + .5) * h / m; a, b = w / n * .30, h / m * .30; d.rectangle((x - a, y - b, x + a, y + b), fill=lit if r.random() < .55 else "#5a3f8a", outline="#3a2050", width=5)
def tier(nm, w, d, z, h, mat): return A(TW, box(nm, w, d, h, (0, 0, z + h / 2), mat, .006), .009)
tier("t1", .66, .34, 0, .92, BODY); tier("t2", .50, .28, .92, .30, BOD2); tier("t3", .34, .22, 1.22, .20, BODY); tier("t4", .18, .15, 1.42, .11, BOD2); [tier(f"tt{i}", w, d, z, .028, TRM) for i, (w, d, z) in enumerate(((.72, .38, .90), (.55, .32, 1.21), (.39, .26, 1.41)))]
[A(TW, rod(f"tkl{i}", V((sx * .055, sy * .045, 1.53)), V((sx * .055, sy * .045, 1.60)), .008, STEEL2, c="noline"), .003) for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)))]
o = lathe("tank", [(0, 1.60), (.080, 1.60), (.075, 1.74), (.092, 1.74), (0, 1.82)], sf("tank", "#b0673a"), "noline", 22); A(TW, o, .007); o = torus("tankr", .080, .006, (0, 0, 1.66), (0, 0, 0), STEEL2, c="noline", seg=24, rs=6); A(TW, o, 0)      # a roof tank, no landmark
for s in (-1, 1): o = picture(f"tw{s}", tex("st_win1", (220, 820), lambda d, S: wins(d, S, 2, 8, "#ff9a5a")), .175, .80, (s * .225, -.175, .47), TW)
picture("tw2", tex("st_win2", (420, 240), lambda d, S: wins(d, S, 4, 2, "#ffc04a")), .44, .22, (0, -.145, 1.07), TW); picture("tw3", tex("st_win3", (280, 160), lambda d, S: wins(d, S, 3, 1, "#ff9a5a")), .28, .13, (0, -.115, 1.32), TW)
# the shaft: a cut in the front of the tower, two rails, the car on its rope
SW = .24; A(TW, box("sf0", SW + .035, .02, .90, (0, -.176, .455), TRM, .004), .006); A(TW, box("sf1", SW, .022, .87, (0, -.178, .452), sf("shaft", "#3b2f6e"), 0), 0); [A(TW, box(f"sfr{s}", .014, .02, .87, (s * .095, -.186, .452), STEEL2), .002) for s in (-1, 1)]; [A(TW, box(f"sfl{i}", SW, .012, .008, (0, -.190, .16 + .145 * i), sf("shl", "#6a5fae")), 0) for i in range(5)]
CAR = _em("car"); CAR.parent = TW; A(CAR, box("ca0", .185, .05, .215, (0, 0, .107), GLD, .008), .007); A(CAR, box("ca1", .150, .052, .165, (0, -.002, .100), sf("carin", "#fff3c0"), 0), 0)
CH = []
for s, c in ((-1, "#e2476a"), (1, "#2f7fe0")):
    h = _em(f"ch{s}"); h.parent = CAR; h.location = (s * .036, -.030, .10); A(h, T.ell(f"chb{s}", (.020, .012, .034), (0, .002, -.045), sf("ch" + c[1:], c), c="noline", seg=14, rings=8), .003); A(h, T.ell(f"chh{s}", (.032, .018, .034), (0, 0, .008), WHT, c="noline", seg=18, rings=12), .004); CH.append(h)
    for q in (-1, 1): e_ = box(f"che{s}{q}", .014, .003, .0045, (q * .011, -.0185, .012), INKT); e_.parent = h; e_ = T.ell(f"chp{s}{q}", (.0036, .002, .0036), (q * .011, -.0185, .0085), INKT, c="noline", seg=8, rings=6); e_.parent = h
    m_ = box(f"chm{s}", .016, .003, .004, (0, -.0185, -.006), INKT); m_.parent = h; m_.rotation_euler = (0, .25 * s, 0)
ROP = _em("rop"); ROP.parent = TW; o = box("ropr", .010, .010, 1.0, (0, -.195, -.5), INKT); o.parent = ROP
SN = snail("sn", .34)
# paper houses, trees and clouds that flip up around it
CDS = []
def card(nm, x, y, w, h, mat, a0, win=None):
    e = _em(nm); e.parent = BK; e.location = (x, y, .075); A(e, box(nm + "b", w, .018, h, (0, 0, h / 2), mat, .003), .006); CDS.append((e, a0))
    if win: picture(nm + "w", tex(f"st_{nm}", (200, int(200 * h / w)), lambda d, S: wins(d, S, win[0], win[1], win[2])), w - .035, h - .06, (0, -.011, h / 2 - .008), e, d=.004)
    return e
card("h0", -.42, .20, .15, .30, sf("h0", "#5fb8e8"), 0, (2, 3, "#5fb8e8")); card("h1", .42, .22, .16, .34, sf("h1", "#9a7ae8"), 3, (2, 3, "#9a7ae8")); card("h2", -.46, .02, .14, .20, sf("h2", "#ff7f9a"), 6, (2, 2, "#ff7f9a")); card("h3", .46, .04, .14, .23, sf("h3", "#4fc3a0"), 8, (2, 2, "#4fc3a0")); card("h4", -.43, -.17, .17, .14, sf("h4", "#ffd35a"), 11, (3, 1, "#ffd35a")); card("h5", .44, -.16, .15, .17, sf("h5", "#ff9a5a"), 13, (2, 1, "#ff9a5a"))
TX = card("tx", -.18, -.30, .17, .012, sf("taxi", "#ffd21f"), 16); q = box("txb", .17, .03, .05, (0, 0, .045), sf("taxi", "#ffd21f"), .012); A(TX, q, .005); q = box("txt", .09, .028, .045, (0, 0, .088), sf("taxi", "#ffd21f"), .012); A(TX, q, .005); q = box("txw", .07, .031, .028, (0, 0, .088), sf("txg", "#bfe8ff"), .004); A(TX, q, 0); [A(TX, _cyl(f"txo{s}", .021, .036, (s * .05, 0, .022), INKT, (math.pi / 2, 0, 0)), 0) for s in (-1, 1)]
CLD = []
for i, (x, z, k) in enumerate(((-.42, 1.10, .10), (.42, 1.22, .11), (-.30, 1.52, .075))):
    e = _em(f"cl{i}"); e.parent = BK; e.location = (x, .24 - .05 * i, .075); A(e, rod(f"clr{i}", V((0, 0, 0)), V((0, 0, z)), .006, STEEL2, c="noline"), .003); [A(e, _cyl(f"clc{i}{j}", k * r, .016 + .002 * j, (k * a, 0, z + k * b), WHT, (math.pi / 2, 0, 0)), .005) for j, (a, b, r) in enumerate(((-.7, 0, .55), (.7, 0, .55), (0, .25, .75), (0, -.1, .55)))]; CLD.append(e)
PF = puffs(9); ST = [star(f"st{i}", "#ffe04a") for i in range(9)]; [_hull(o, .10, taper=0.) for o in ST]
finish_uv(); [setattr(o, "visible_shadow", False) for o in (ce,)]
# ---------------- cast
D = Driver(); WCH = Chair(); H = HairMan(); CT = Cat("cat", "#ff9a3c")
DX, DY, HX, HY = -.86, .70, .84, .70
def anim(f):
    w = math.sin(f * .33); late = f > 300; [show(o, 0) for o in ST]
    if not late: op = lambda i: ss((f - OPEN - 2.6 * i) / 13); up = ss((f - RISE) / 15); up *= 1 + .16 * math.exp(-max(0, f - RISE - 11) / 5) * math.sin(max(0, f - RISE - 11) * .75); up += .10 * bump(f, 112, 4) + .17 * bump(f, 118, 5); hs = lambda a: ss((f - RISE - 10 - 1.5 * a) / 7) * (1 + .15 * math.exp(-max(0, f - RISE - 16 - 1.5 * a) / 4) * math.sin(max(0, f - RISE - 16 - 1.5 * a) * .9))
    else: op = lambda i: 1 - ss((f - SHUT + 12 - 1.5 * (4 - i)) / 7); up = 1 - ss((f - FOLD) / 7) if f >= FOLD else 1 + .03 * bump(f, FOLD - 3, 4); hs = lambda a: 1 - ss((f - FOLD - 2 + .3 * a) / 6)
    for i, e in enumerate(SHT):
        u = op(i); e.rotation_euler = (0, -math.pi * u, 0); e.location.z = lerp(.072 if i == 0 else .068 - .0015 * i, -.0 + .022 if i == 0 else .026 + .008 * i, u)
    TW.location = (0, -.04, TZ + .070); TW.scale = (lerp(.70, .86, min(1, up)), 1, max(.001, up)); [setattr(q, "hide_render", up < .012) for q in TW.children_recursive]
    for e, a in CDS: k = hs(a); e.rotation_euler = (-(1 - k) * 1.5, 0, 0); show(e, max(.0, min(1, k * 1.4)))
    for i, e in enumerate(CLD): k = hs(12 + 3 * i); e.scale = (max(k, 0), 1, max(k, 0)); e.rotation_euler = (0, .05 * math.sin(f * .16 + i * 2), 0)
    TX.location.x = -.36 + .72 * (((f - 130) * .009) % 1 if not late else ((f - 553) * .009 + .3) % 1)
    # the car creeps and shudders; the snail climbs past it
    cz = (.045 + .0022 * max(0, f - 150) + .004 * math.sin(f * 1.3) * (f > 150)) if not late else .30 + .0016 * (f - 553) + .003 * math.sin(f * 1.3); CAR.location = (0, -.215, cz); ROP.scale.z = max(.01, .885 - cz - .21); ROP.location = (0, 0, .885)
    for i, h in enumerate(CH): h.rotation_euler = (0, .10 * math.sin(f * .3 + i * 2), .0); h.location.z = .10 + .004 * abs(math.sin(f * .5 + i))
    sz = key(f, (148, .02), (PASS_, .27), (204, .74), e=lambda u: u) if not late else .80; sq = 1 + .10 * math.sin(f * .7); SN.rotation_mode = "XYZ"
    if f < 148: show(SN, 0)
    elif not late or f < FOLD: b = TW.matrix_world.translation; SN.location = (-.114, -.245, TZ + .070 + .06 + sz); SN.rotation_euler = (0, -math.pi / 2, 0); show(SN, .34 * ss((f - 148) / 5)); SN.scale.x *= sq
    else:                             # the book folds up under it: it drops and lands on the closed cover
        u = max(0, min(1, (f - FOLD) / (SHUT + 2 - FOLD))); SN.location = V((-.114, -.245, TZ + .13 + .80)).lerp(V((.22, -.20, TZ + .108)), u) + V((0, 0, .75 * u * (1 - u) + .04 * abs(math.sin((f - SHUT - 2) * .6)) * math.exp(-max(0, f - SHUT - 2) / 3) * (u >= 1))); SN.rotation_euler = (0, -math.pi / 2 + (math.pi / 2 + math.tau) * u, 0); show(SN, lerp(.34, .52, u)); SN.location.x += max(0, f - SHUT - 4) * .0022; SN.scale.x *= sq if u >= 1 else 1
    # her: she knows the book by heart; him: he believes every word
    if not late:
        e = "smile" if f < 104 else "smug" if f < 150 else "dl_joy" if f < 166 else "dl_wink" if f > 176 else "bored"; pnt = ss((f - 152) / 8) * (1 - ss((f - 192) / 8)); L = V((DX + .20, DY - .30, .72)); L = L.lerp(V((DX + .30, DY - .30, 1.00 + .02 * w)), pnt)
        sit(D, WCH, f, DX, DY, 16, 0, e, nb=f > 188, armL=L, armR=V((DX - .16, DY - .28, .70)), head_yaw=.45 - .35 * bump(f, 196, 12) - .30 * ss((f - 128) / 10) * (1 - ss((f - 150) / 8)), head_tilt=.05 * w, head_nod=.08)
        lift = ss((f - 87) / 6) * (1 - ss((f - 100) / 5)); a_ = math.pi * op(0); tab = V((HX + .17, HY - .28, .70)); cor = V((min(.60, .60 * math.cos(min(a_, .9)) + .06), .33, TZ + .10 + .52 * math.sin(min(a_, .9)))); aw = bump(f, RISE + 10, 12); T_ = tab.lerp(cor, lift); hR = V((HX - .20, HY - .30, .70)).lerp(cor, lift).lerp(V((HX - .32, HY - .16, 1.10)), aw)
        ex = "smile" if f < 100 else "neutral" if f < RISE else "ck_awe" if f < 150 else "rm_adore" if f < 172 else "pt_huh" if f < 184 else "bored"; H.at(HX, HY, -14, .05 * bump(f, RISE + 7, 5)); H.pose(f, ex, nb=True, armR=hR, armL=tab.lerp(V((HX + .32, HY - .12, 1.10)), aw), head_yaw=-.40, head_nod=.10 - .22 * ss((f - RISE) / 12) + .16 * ss((f - 150) / 8), head_tilt=.06 * w, lean=.10 * lift); H.quiff(0, .18 * math.sin(f * .4) + .5 * bump(f, RISE + 8, 8), .2 * w)
        for i, o in enumerate(ST): u = (f - NYC - (i % 3)) / 14; a = math.tau * i / 9; o.location = V((.42 * math.cos(a) * (.7 + .5 * u), -.36, TZ + 1.05 + .72 * math.sin(a) * (.7 + .4 * u))); show(o, .050 * math.sin(math.pi * max(0, min(1, u)))); o.rotation_euler = (0, u * 1.5, 0)
        pose_puffs(PF, (0, -.10, TZ + .12), .60, (f - RISE - 2) / 18, .04)
    else:
        sh = ss((f - SHRUG + 5) / 6) * (1 - ss((f - SHRUG - 12) / 6)); cl = 1 - ss((f - 573) / 5); c_ = .5 + .5 * math.cos((f - CLAP) * 1.05); ju = bump(f, SHUT, 5)
        sit(D, WCH, f, DX, DY, 16, 0, "smug" if f < 574 else "bored" if f < 600 else "dl_wink", nb=True, armL=V((DX + .20, DY - .30, .72)).lerp(V((DX + .33, DY - .10, 1.02)), sh), armR=V((DX - .16, DY - .28, .70)).lerp(V((DX - .33, DY - .08, 1.02)), sh), head_tilt=.05 * w + .20 * sh, head_yaw=.40 * (1 - sh) - .10)
        gap = .045 + .13 * c_; fx = V((HX - .09, HY - .34, .86)); H.at(HX, HY, -14, .04 * abs(math.sin((f - CLAP) * .52)) * cl + .05 * ju); lk = ss((f - 579) / 6)
        aL, aR = V((HX + .17, HY - .28, .70)).lerp(fx + V((gap, 0, 0)), cl).lerp(V((HX + .33, HY - .10, 1.00)), sh), V((HX - .20, HY - .30, .70)).lerp(fx - V((gap, 0, 0)), cl).lerp(V((HX - .33, HY - .14, 1.00)), sh)
        H.pose(f, "happy" if f < 574 else "pt_huh" if f < FOLD else "shock" if f < SHUT + 6 else "bs_beg", nb=True, armL=aL, armR=aR, head_yaw=-.35 - .25 * lk * (1 - ss((f - FOLD) / 5)), head_nod=.05, head_tilt=.10 * w * cl - .20 * sh); H.quiff(0, .35 * math.sin(f * .5) * cl + .6 * ju, .2 * w)
        pose_puffs(PF, (.25, -.10, TZ + .10), .46, (f - SHUT - 1) / 15, .0)
    for o in PF: o.location.z = max(o.location.z, TZ + .06 + o.scale.x * .5)      # dust stays above the table top
    CT.pose(-1.45, YB - .02, 20, f, None, .35 * math.sin(f * .06), z=.125 + .465 * 4, sc_=.84)
    nt = ss((f - 606) / 16) if late else 0; sun.data.energy = T.KEY * lerp(1.05, .82, nt); sun.data.color = tuple(lerp(a, b, nt) for a, b in zip(T.hexrgb("#ffd9a0")[:3], T.hexrgb("#c9b0ff")[:3]))
    fk = lambda: V((0, .1, 1.0))
    q = lambda ang, dist, z, py=.55: V((-dist * math.sin(D2(ang)), py - dist * math.cos(D2(ang)), z)); C_ = V((0, .55, 1.02))       # orbit round the table
    cams(f, [(86, 0, 130, q(-19, 5.45, 2.75), C_, 40, q(-5, 5.75, 2.15), (0, .55, 1.24), 40, 1.5, 7, fk, .0), (112, 30, 186, q(-7, 5.75, 2.0), (0, .55, 1.28), 40, q(9, 5.65, 1.45), (0, .55, 1.34), 40, -1.0, 7, fk, .0),
             (177, 27, 206, (-.55, -4.2, 1.42), (0, -.20, 1.24), 40, (.12, -1.78, 1.24), (0, -.22, 1.19), 40, .0, 7, lambda: V((0, -.2, 1.1)), .0)] if not late else
         [(553, 0, 600, q(10, 5.5, 1.45), (.02, .55, 1.32), 40, q(-8, 5.70, 1.85), (0, .55, 1.24), 40, 1.2, 7, fk, .0), (584, 26, 626, q(-4, 5.70, 1.9), (0, .55, 1.22), 40, q(-20, 5.35, 2.35), (0, .55, 1.06), 40, -.6, 7, fk, .1)])
KICKS += [(RISE + 8, .5), (NYC, .25), (SHUT, .7)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); reflect(); run(anim, soft=())
