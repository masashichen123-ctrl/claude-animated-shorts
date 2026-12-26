# The small elevator of an apartment house at night. 625-946 "But this part is real. Some elevators are too small to turn a wheelchair around. So you roll in forwards, and you leave backwards.
# The mirror shows you what is behind you. It is a rear-view mirror."
import os; os.environ["BLIGHT"] = "interior"
from ekit import *; from ekit import _em, _hull, _cyl
T.LIGHT_TINT = (.98, .95, 1.06)
B1, B2, B3 = 667, 759, 832                    # cuts: top view / hallway, then one long move into the mirror
HIT1, HIT2 = 716, 731; IN, OUT_ = 800, 806; MORPH = 911
YM = .75; YD = -.55; HX = .46; DW = .40; ZL = 2.12; YB = -3.75; ZT = 3.7
light((.42, .62, -.70), 1.0, "#e6dcff")
NIGHT = dict(shadow=(.50, .46, .78))
def stripe(n, a, b, k=5): return T.toon(n, "#ffffff", tex=P.planks(n + "p", a, b, k, knots=False, nails=False, grain=.12, size=512), **NIGHT)
WALLN = stripe("ni_wall", "#5b4fc4", "#4438a0", 6); DADON = T.toon("ni_dado", "#2b2a7a", **NIGHT); CARN = stripe("ni_car", "#e0563f", "#b23a3c", 7); CARD_ = T.toon("ni_card", "#8a2350", **NIGHT); BRN = T.toon("ni_brass", "#ffc23a", shadow=(.66, .46, .50))
def chk(d, S): n = 4; q = S[0] / n; [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill=("#7be0d2", "#2f8fa8")[(i + j) % 2]) for i in range(n) for j in range(n)]
def runner(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#c8326a"); d.rectangle((0, h * .06, w, h * .12), fill="#ffc23a"); d.rectangle((0, h * .88, w, h * .94), fill="#ffc23a")
    for i in range(8): x = w * (i + .5) / 8; d.polygon([(x, h * .25), (x + w * .045, h * .5), (x, h * .75), (x - w * .045, h * .5)], fill="#ff8a5a", outline="#8a2350")
# ---------------- set: the tight car
MI = Mirror("mi", (-HX - .02, HX + .02, -.05, 4.6), YM, CARN, GLD, .075, 1.4, uv0=(.3, 0))
wbox("cfloor", 2 * HX, YM - YD, .06, (0, (YM + YD) / 2, -.028), T.toon("ni_floor", "#ffffff", tex=tex("ni_chk", (1024, 1024), chk), **NIGHT), 1.5)
CEI = [wbox("ceil", 2 * HX, YM - YD - .14, .06, (0, (YM + YD) / 2 + .07, 2.50), T.toon("ni_ceil", "#ffdf9a", shadow=(.7, .6, .7))), wbox("clamp", .5, .5, .03, (0, .1, 2.46), T.flat("ni_lamp", "#fff3b8", 1.5))]
for s in (-1, 1):
    wbox(f"side{s}", .03, YM - YD - .02, ZT - .01, (s * (HX + .015), (YM + YD) / 2 + .01, ZT / 2), CARN, 1.4); wbox(f"sk{s}", .02, YM - YD - .04, .26, (s * (HX - .006), (YM + YD) / 2, .13), CARD_); o = rod(f"rail{s}", V((s * (HX - .035), YM - .06, .80)), V((s * (HX - .035), YD + .16, .80)), .016, GLD, c="noline"); _hull(o, .007, taper=0)
    b = wbox(f"blk{s}", 6, YM - YD, ZT, (s * (HX + .03 + 3), (YM + YD) / 2, ZT / 2), WALLN, 2.0); NOMIR.append(b)
    wbox(f"dad{s}", 5.95, .04, .90, (s * (HX + .10 + 3), YD - .02, .45), DADON); wbox(f"dadr{s}", 5.95, .07, .06, (s * (HX + .10 + 3), YD - .03, .92), BRN)
    wbox(f"jam{s}", .15, .16, ZL - .016, (s * (DW + .075), YD - .02, (ZL - .016) / 2), BRN); wbox(f"jami{s}", .05, .17, ZL + .02, (s * (DW + .068), YD - .024, ZL / 2), CARD_)
kb = wbox("kickb", 2 * HX, .02, .26, (0, YM - .011, .13), CARD_); NOMIR.append(kb)
LIN = [wbox("lin", 2 * HX + .062, .12, ZT - ZL, (0, YD + .0585, (ZT + ZL) / 2), WALLN, 2.0), wbox("lint", 2 * DW + .33, .19, .13, (0, YD - .035, ZL + .05), BRN)]
crn = wbox("crown", 13, .14, .16, (0, YD - .07, 3.06), BRN); LIN.append(crn)
# floor dial over the door
dl = lathe("dial", [(0, .02), (.24, .02), (.25, 0), (0, 0)], WHT, "noline", 40); dl.rotation_euler = (math.pi / 2, 0, 0); dl.location = (0, YD - .01, 2.52); _hull(dl, .012, taper=0); LIN.append(dl); dn = rod("dneed", V((0, YD - .045, 2.52)), V((.13, YD - .045, 2.63)), .013, RED, c="noline"); LIN.append(dn)
for i in range(7): a = D2(150 - 20 * i); LIN.append(_cyl(f"dt{i}", .014, .012, (.19 * math.cos(a), YD - .034, 2.50 + .19 * math.sin(a)), INKT, (math.pi / 2, 0, 0)))
# doors slide into the wall
DR = []
for s in (-1, 1): d = _em(f"dr{s}"); A(d, box(f"drb{s}", DW, .04, ZL, (0, 0, ZL / 2), sf("ndoor", "#33b0c8", gloss=.3), .006), .006); A(d, box(f"drp{s}", DW - .12, .05, ZL - .5, (0, 0, ZL / 2), sf("ndoor2", "#2486a8"), .012), .004); DR.append((d, s))
def doors(k):
    for d, s in DR: d.location = (s * (DW / 2 + (DW + .10) * k), YD + .035, .003)
# call button
cb = box("cbx", .13, .03, .26, (.74, YD - .015, 1.12), GLD, .012); _hull(cb, .008, taper=0); BT = [_cyl(f"cbt{i}", .035, .03, (.74, YD - .035, 1.07 + .10 * i), WHT, (math.pi / 2, 0, 0)) for i in range(2)]; [_hull(b, .005, taper=0) for b in BT]; LITB = T.flat("ni_lit", "#ff8a1f", 1.4)
# hallway
wbox("hfloor", 13, 5.6, .06, (0, YD - 2.8, -.03), T.toon("ni_hfl", "#ffffff", tex=P.planks("ni_hflp", "#8a5a9a", "#5a3570", 6, vertical=False, joints=True, size=1024), **NIGHT), 2.0)
r_ = wbox("runner", 13, 1.15, .012, (0, -1.62, .004), T.toon("ni_run", "#ffffff", tex=tex("ni_runner", (1600, 512), runner), **NIGHT)); me = r_.data; uvplane(r_); [setattr(l, "uv", (l.uv[0] * 5, l.uv[1])) for l in me.uv_layers.active.data]
SX = (-2.35, -1.05, 1.18, 2.45); SC, GL_ = [], []
ONM, OFFM = T.flat("pc_glow", "#fff2a8", 1.4), T.flat("ni_goff", "#5a4f86", 1.0); SHON, SHOFF = T.toon("pc_shade", "#fff0c0", shadow=(.95, .80, .6)), T.toon("ni_shoff", "#6f62a8", **NIGHT)
for i, x in enumerate(SX): sconce(f"sc{i}", x, YD, 1.92); g = glow(f"fg{i}", x, YD - .012, 2.18, .62, .72); SC.append((bpy.data.objects[f"sc{i}g"], bpy.data.objects[f"sc{i}s"], g))
def pic(d, S, k):
    w, h = S; d.rectangle((0, 0, w, h), fill=("#ffb35a", "#58c7b8", "#ff7f8a")[k]); d.ellipse((w * .55, h * .12, w * .85, h * .12 + w * .30), fill="#fff3c0"); d.polygon([(0, h), (w * .35, h * .42), (w * .7, h)], fill="#5a3f9a"); d.polygon([(w * .4, h), (w * .72, h * .55), (w * 1.1, h)], fill="#8a5fd0")
for i, x in enumerate((-1.68, 1.80)): wbox(f"pf{i}", .66, .05, .52, (x, YD - .02, 1.62), BRN); picture(f"pp{i}", tex(f"ni_pic{i}", (560, 420), lambda d, S, i=i: pic(d, S, i)), .56, .42, (x, YD - .055, 1.62), c=W, d=.02)
for i, x in enumerate((-3.25, 3.25)): wbox(f"adf{i}", 1.02, .10, 2.24, (x, YD - .04, 1.12), BRN); wbox(f"ad{i}", .86, .12, 2.12, (x, YD - .045, 1.06), T.toon("ni_adoor", "#2fa36a", **NIGHT)); k = _cyl(f"adk{i}", .04, .05, (x - .32, YD - .13, 1.02), GLD, (math.pi / 2, 0, 0)); _hull(k, .006, taper=0)
PTR = [pot("pr0", -.93, YD - .32, 1.1, "#ff8a3c"), pot("pr1", 2.45, YD - .32, 1.15, "#2f8fd0", 1)]
# the wall behind the camera, only in the mirror
def city(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((38, 28, 110), (150, 90, 200)))) for y in range(h)]; r = random.Random(7); d.ellipse((w * .16, h * .10, w * .16 + 130, h * .10 + 130), fill="#fff3c0")
    [d.ellipse((a, b, a + 7, b + 7), fill="#ffffff") for a, b in ((r.randint(0, w), r.randint(0, h // 2)) for _ in range(26))]; x = 0; c = ("#3a2f8a", "#2a2470", "#4a3a9c", "#33287c")
    for i in range(15):
        bw = r.randint(66, 120); bh = r.randint(int(h * .22), int(h * .62)); d.rectangle((x, h - bh, x + bw, h), fill=c[i % 4], outline="#1a1440", width=5); [d.rectangle((x + 14 + a * 26, h - bh + 18 + b * 38, x + 28 + a * 26, h - bh + 40 + b * 38), fill="#ffd86a" if r.random() < .6 else "#5a4fb0") for a in range((bw - 12) // 26) for b in range(int((bh - 20) // 38))]; x += bw
MO_ = [wbox("ow", 13, .10, ZT, (0, YB - .05, ZT / 2), WALLN, 2.0), wbox("owd", 13, .04, .90, (0, YB + .02, .45), DADON), wbox("owr", 13, .07, .06, (0, YB + .03, .92), BRN), wbox("wf0", 1.20, .08, 1.40, (0, YB + .03, 1.84), WHT)]
o = wbox("wg0", 1.06, .06, 1.26, (0, YB + .05, 1.84), emit_tex("ni_ci", tex("ni_city", (900, 1060), city), 1.05)); uvplane(o); MO_ += [o, wbox("wm0", .05, .05, 1.26, (0, YB + .09, 1.84), WHT), wbox("wm1", 1.06, .05, .05, (0, YB + .09, 1.84), WHT), wbox("hceil", 13, 4, .06, (0, -2.2, ZT + .03), DADON)]
for s in (-1, 1): sconce(f"os{s}", s * 1.05, YB - .0, 1.95); [setattr(bpy.data.objects[f"os{s}{q}"], "rotation_euler", (0, 0, 0)) for q in "psg"]; MO_ += [bpy.data.objects[f"os{s}{q}"] for q in "psg"]
for s in (-1, 1):
    for q, dy in (("p", .02), ("s", .13), ("g", .13)): bpy.data.objects[f"os{s}{q}"].location.y = YB + dy
[setattr(o, "visible_shadow", False) for o in MO_]; PKT = [pot("po0", -1.55, YB + .55, 1.25, "#ff8a3c"), pot("po1", .55, YB + .55, 1.25, "#ff8a3c", 1)]; MIRONLY.extend(MO_); bpy.context.view_layer.update(); plate("wf0", "wg0", "owr")
# rear-view mirror extras: the stem up to the ceiling and two soft dice
STM = _em("stm"); A(STM, rod("stmr", V((0, 0, 0)), V((0, 0, 1.2)), .022, sf("stem", "#3b3560", gloss=.4), c="noline"), .008); A(STM, T.ell("stmb", (.05, .04, .05), (0, 0, 0), sf("stem", "#3b3560"), c="noline"), .008); NOMIR.append(STM)
DC = _em("dc"); NOMIR.append(DC); DI = []
for i, (x, z) in enumerate(((-.045, -.30), (.055, -.40))):
    e = _em(f"die{i}"); e.parent = DC; DI.append(e); A(e, rod(f"dis{i}", V((0, 0, 0)), V((x, 0, z)), .005, INKT, c="noline"), 0); b = box(f"dib{i}", .115, .115, .115, (x, 0, z - .05), sf("dice", "#ff5a9a"), .022); b.rotation_euler = (.0, .2 - .5 * i, .5); A(e, b, .008)
    for px, pz in ((-.028, .028), (.028, -.028), (0, 0)): q = _cyl(f"dip{i}{px}", .012, .006, (px, -.059, pz), WHT, (math.pi / 2, 0, 0)); q.parent = b
finish_uv(); [setattr(bpy.data.objects[n], "visible_shadow", False) for n in ("ceil", "clamp", "lin", "lint", "crown", "side-1", "side1", "blk-1", "blk1")]
# "roof lifted off": the same car with all walls cut at one height and one thickness, seen from above (667-758)
ZC, TH = 2.30, .09; CAPM = T.flat("ni_cap", "#ffe6b0"); POCH = T.flat("ni_poch", "#2a2160"); CUT = []
for s in (-1, 1):
    CUT += [wbox(f"cu{s}", TH, YM - YD + TH, ZC, (s * (HX + TH / 2), (YM + YD) / 2 + TH / 2, ZC / 2), CARN, 1.4), wbox(f"cuc{s}", TH, YM - YD + 2 * TH, .03, (s * (HX + TH / 2), (YM + YD) / 2, ZC + .015), CAPM), wbox(f"cup{s}", 5, 6, .02, (s * (HX + TH + 2.5), YD + 3.0, ZC - .05), POCH), wbox(f"cuw{s}", 5, TH, ZC, (s * (HX + TH + 2.5), YD - TH / 2, ZC / 2), WALLN, 2.0), wbox(f"cuv{s}", 5, TH, .03, (s * (HX + TH + 2.5), YD - TH / 2, ZC + .015), CAPM)]
CUT += [wbox("cubc", 2 * HX, TH, .03, (0, YM + TH / 2, ZC + .015), CAPM), wbox("cubp", 2 * HX + 2 * TH, 5, .02, (0, YM + TH + 2.5, ZC - .05), POCH)]
NOMIR.extend(o for o in CUT if o.name[:3] in ("cup", "cub")); [setattr(o, "visible_shadow", False) for o in CUT]; UNC = [q for s in (-1, 1) for n in ("side", "blk", "jam", "jami") for q in (bpy.data.objects[f"{n}{s}"],)]
MZ, MH = 1.24, .88                             # the tall mirror: from knee height to over the door
LINA = [q for o in LIN + CEI for q in (o, *o.children_recursive)]
# ---------------- cast
D = Driver(); WCH = Chair(); H = HairMan(); CB = comb(); CT = Cat(); BN = banana(); PF = puffs(5); ST = [star(f"st{i}", "#ffe04a") for i in range(6)]; [_hull(o, .10, taper=0.) for o in ST]; NOMIR.extend(ST)
BL = [star(f"bl{i}", "#ffffff") for i in range(4)]; [_hull(o, .12, taper=0.) for o in BL]
def lamps(k): [(setattr(g.data.materials, "__doc__", None) if False else g.data.materials.__setitem__(0, ONM if k > i else OFFM), s.data.materials.__setitem__(0, SHON if k > i else SHOFF), setattr(q, "hide_render", not k > i)) for i, (g, s, q) in enumerate((SC[3], SC[2], SC[1], SC[0]))]
def swivel(x, y, yaw): a = D2(yaw); return x + Chair.AY * math.sin(a), y - Chair.AY * math.cos(a)      # root of the chair when the middle of its axle is at x, y
def stroke(f, P_, amp=1.0, back=False):
    """hands on the rims: push and recover"""
    k = (f % P_) / P_; q = lerp(-.45, .85, ss(k / .6)) if k < .6 else lerp(.85, -.45, ss((k - .6) / .4)); return lerp(.25, -q + .4 if back else q, amp)
dA = lambda f: key(f, (618, 0.), (656, 2.62), e=lambda u: 1 - (1 - max(0, min(1, u))) ** 1.7); RA = roller(618, 668, (2.55, -1.62), dA, lambda f: -90 - 90 * ss((f - 648) / 17))
dB = lambda f: key(f, (752, 0.), (IN, 2.36), (OUT_, 2.36), (842, 1.02), (904, -.50), (930, -.66), e=lambda u: u * u * (3 - 2 * u)); yB = lambda f: 180 + key(f, (826, 0.), (842, 32.), (854, 32.), (874, -35.), (882, -35.), (904, 0.), e=lambda u: u * u * (3 - 2 * u)); RB = roller(752, 946, (0, -2.40), dB, yB)
def anim(f):
    for o in ST + BL + PF: show(o, 0)
    show(BN, 0); [setattr(q, "hide_render", not (f >= MORPH)) for r_ in (STM, DC) for q in r_.children_recursive]; w = math.sin(f * .33); H.hide(); CB.location = (0, 0, -9); CT.root.location = (0, 0, -9); TOP = B1 <= f < B2; [setattr(o, "hide_render", TOP) for o in LINA + UNC]; [setattr(o, "hide_render", not TOP) for o in CUT]; MI.slab = (-HX - .02, HX + .02, -.05, ZC if TOP else 4.6)
    lamps(sum(f >= q for q in (627, 634, 641, 649))); BT[1].data.materials[0] = LITB if 652 <= f < 664 else WHT; MI.shape(0, MZ, .335, MH, .08); PB = f >= B3; [setattr(o, "hide_render", not PB) for q in PKT for o in q.children_recursive]
    if f < B1:                       # "But this part is real."
        doors(ss((f - 654) / 10)); x, y, yaw, d = RA(f); mv = 1 - ss((f - 646) / 10); tn = ss((f - 646) / 18)
        sit(D, WCH, f, x, y, yaw, d, "smile" if f < 634 else "dl_wink" if f < 646 else "smile", nb=True, push=stroke(f - 618, 17, mv), head_tilt=.05 * w, head_yaw=.75 * (1 - tn), lean=.10 * mv * max(0, math.sin((f - 618) / 17 * math.tau)))
        fk = lambda: V((x, y, .8)); cams(f, [(625, 0, 645, (.85, -4.75, .70), (1.52, -1.6, .92), 43, (.36, -4.85, .86), (.22, -1.5, .97), 43, 1.4, 6, fk, .0), (632, 16, 668, (.40, -4.80, .80), (.42, -1.5, .96), 43, (.10, -5.15, 1.30), (.06, -1.0, 1.10), 43, 1.4, 6, fk, .0)]); return
    if f < B2:                       # "Some elevators are too small to turn a wheelchair around."
        doors(1); yaw = 180 + key(f, (694, 0.), (HIT1, 41.), (HIT1 + 4, 34.), (HIT2, -41.), (HIT2 + 4, -34.), (746, 0.)); X, Y = swivel(0, -.10, yaw); up = ss((f - 738) / 9)
        sh = sum(math.exp(-(f - h) / 3) * math.sin((f - h) * 1.7) for h in (HIT1, HIT2) if f >= h); X += .006 * sh; s = 1 if f < HIT1 + 4 else -1; tr = bump(f, 706, 14) + bump(f, 726, 8) + .7 * bump(f, 740, 7)
        e = "smile" if f < 696 else "ck_strain" if f < HIT1 else "pt_huh" if f < HIT1 + 7 else "ck_strain" if f < HIT2 else "pt_huh" if f < HIT2 + 5 else "bored"
        WCH.put(X, Y, yaw); aL, aR = WCH.rim(1, .2 - .7 * s * tr), WCH.rim(-1, .2 + .7 * s * tr); ax = lambda sx: V((X + sx * .36, Y - .10, .86)); aL, aR = aL.lerp(ax(-1), up), aR.lerp(ax(1), up)
        sit(D, WCH, f, X, Y, yaw, 0, e, nb=e != "bored", armL=aL, armR=aR, head_yaw=(-.5 * s * tr if f < 738 else 0) + .60 * bump(f, 676, 8) - .60 * bump(f, 688, 8) + 2.55 * up, head_nod=-.72 * up, head_tilt=.10 * sh)
        for h, sx in ((HIT1, -1), (HIT2, 1)):
            for i, o in enumerate(BL):
                n = f - h
                if 0 <= n < 9: a = D2(-60 + 40 * i + (90 if sx < 0 else -30)); q = .10 + .20 * eo(n / 8, 2); o.location = V((sx * (.42 - q * .5 * abs(math.cos(a))), .36 + q * .55 * math.sin(a), .22 + .10 * i * (n / 9))); show(o, .055 * (1 - n / 9) + .01); o.rotation_euler = (-1.0, n * .1, 0)
        fk = lambda: V((0, 0, .8)); cams(f, [(B1, 0, B2, (.42, -2.75, 4.25), (.02, .14, .86), 43, (-.36, -2.45, 4.45), (0, .16, .90), 43, -2.0, 7, fk, .1)]); return
    # "So you roll in forwards, and you leave backwards. The mirror shows you what is behind you. It is a rear-view mirror."
    doors(1); x, y, yaw, d = RB(f); fw = 1 - ss((f - IN + 8) / 8); bk = ss((f - OUT_) / 6) * (1 - ss((f - 924) / 6)); av = True
    e = "smile" if f < 802 else "grin" if f < 812 else "smug" if f < 846 else "smile" if f < 905 else "smug" if f < 930 else "dl_wink"
    th = ss((f - 930) / 7); tup = None if th <= 0 else WCH.rim(-1, .25).lerp(V((x + .27, y + .24, .99)), th)
    sit(D, WCH, f, x, y, yaw, d, e, nb=f > 900, push=stroke(f - 752, 16, fw) if f < 803 else stroke(f - OUT_, 20, bk, True), armR=tup, head_tilt=.05 * w - .10 * bk * math.sin((f - 846) / 40 * math.pi) * (f > 846), head_yaw=-D2(yaw - 180) * .8, lean=.10 * fw * max(0, math.sin((f - 752) / 16 * math.tau)))
    if av:                            # the obstacles behind her: him, the banana and the cat
        hs, hu = ss((f - 806) / 18), ss((f - 832) / 26); hx, hy = lerp(lerp(-.60, -1.55, hs), -.56, hu), lerp(lerp(-2.05, -2.25, hs), -3.34, hu); hw = 24 - 100 * ss((f - 805) / 6) + (76 + 24 + 146) * ss((f - 846) / 14) if f < 900 else 170; ph = f * .42; walk(H, f, hx, hy, hw, .97 * hs + 1.47 * hu, max(bump(f, 815, 9), bump(f, 845, 14)), expr="rm_adore" if f < 886 else "happy", armR=(-.276, .057, 1.21 + .04 * math.cos(ph)), armL=(.16, -.18, .68), head_tilt=.08 * math.sin(ph), nb=True); H.quiff(0, .3 * math.sin(ph + .8) + .5 * bump(f, 884, 10), .3 * math.cos(ph)); CB.location = H.ch.hand_world("R") + V((.02, 0, .035)); CB.rotation_euler = (0, 1.05 + .25 * math.sin(ph), math.pi + D2(hw - 24))
        bt = f - 830; bz = max(0, 2.6 - .0135 * max(bt, 0) ** 2) if bt < 13.9 else .16 * abs(math.sin((bt - 13.9) * .55)) * math.exp(-(bt - 13.9) / 4); show(BN, .80 * (f >= 830)); BN.location = (-.43, -1.52, .012 + bz); BN.rotation_euler = (0, 0, .5)
        wd = max(0, min(1, (f - B3 + 2) / 46)); cx = lerp(1.35, .58, 1 - (1 - wd) ** 1.6); CT.pose(cx, -2.56, -90 + 60 * ss((f - 886) / 8), f, (1.35 - cx) if wd < 1 else None, .7 * math.sin(f * .09) * (wd >= 1), sc_=1.25)
    k = ss((f - MORPH + 3) / 8); bo = k * (1 + .14 * math.exp(-max(0, f - MORPH - 4) / 4) * math.cos((f - MORPH - 4) * .9)) if f > MORPH + 4 else k
    if k > 0:                         # the wall mirror becomes the rear-view mirror of a car
        MI.shape(0, lerp(MZ, 1.27, bo), lerp(.335, .385, bo), lerp(MH, .215, bo), lerp(.08, .15, bo), .03 * math.sin((f - MORPH) * .7) * math.exp(-max(0, f - MORPH) / 9)); STM.location = (0, YM - .035, lerp(MZ, 1.27, bo) + lerp(MH, .215, bo) + .075); DC.location = (0, YM - .10, lerp(MZ, 1.27, bo) - lerp(MH, .215, bo) - .035); show(DC, k); [setattr(q, "rotation_euler", (0, .45 * math.exp(-(f - MORPH) / 18) * math.sin((f - MORPH) * .42 + i * .6), 0)) for i, q in enumerate(DI)]
        for i, o in enumerate(ST): u = (f - MORPH - i % 2) / 13; a = math.tau * i / 6 + .5; r = .30 + .22 * u; o.location = V((min(.40, max(-.40, r * 1.1 * math.cos(a))), YM - .14, 1.27 + r * 1.0 * math.sin(a))); show(o, .055 * math.sin(math.pi * max(0, min(1, u))))
    if f < B3 - 14: fk = lambda: V((0, .2, 1))
    else: fk = lambda: V((0, 2.6, 1))
    A_, B_ = (-.70, -5.75, 1.42), (-.45, -5.30, 1.60)
    cams(f, [(B2, 0, 812, A_, (-.10, -.2, 1.06), 40, B_, (-.08, .2, 1.14), 40, 1.2, 8, fk, .0), (806, 26, 838, B_, (-.06, .3, 1.16), 40, (-.30, -3.40, 1.86), (0, .6, 1.22), 40, .6, 8, fk, .0), (828, 26, 906, (-.26, -1.75, 1.60), (0, .75, 1.24), 40, (.10, -1.10, 1.44), (0, .75, 1.20), 40, .2, 9, fk, .35), (900, 18, 946, (.08, -1.18, 1.42), (0, .75, 1.23), 40, (.10, -1.72, 1.36), (.0, .75, 1.24), 40, -.8, 9, fk, .3)])
KICKS += [(HIT1, .6), (HIT2, .6), (MORPH, .35)]
if __name__ == "__main__":
    reflect(YM); print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim, soft=(MI.wall.o, MI.fr.o, MI.ink.o))
