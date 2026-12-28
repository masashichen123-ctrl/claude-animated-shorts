# Frames 0-484: the old lady waits, the bus only passes by, sign / bench / timetable, the road ends in a flower bed, the home behind, the card table. One camera.
import os
from stopset import *; from gkit import _em, _hull
S = Set(); XC = S.XC; RO = lady(); OM = oldman(); CN = cane(); BG = handbag(); SN, ST_ = snail("sn", .62); BUS = Bus(); SP = Spider(k=1.15); TH = tubeobj("thr", [V((0, 0, 0)), V((0, 0, 1))], .004, T.flat("gb_web", "#fff6ea"), 0); TH.visible_shadow = False
GS = [Goose("g0", .95), Goose("g1", .52, "#ffe27a"), Goose("g2", .52, "#ffe27a"), Goose("g3", .52, "#ffe27a")]
KN = blob("dust", [((0, 0, 0), (.05, .03, .04), O_)], gm("dust", "#fff0d8"), .006, None); KN2 = [ell_(f"kd{i}", (.035,) * 3, O_, gm("dust", "#fff0d8"), .006) for i in range(5)]; KN.hide_render = True; [setattr(o, "hide_render", True) for o in KN.children_recursive]
# ---- the card table behind the window
TY = 9.62; TB = gm("tbl", "#b8623a", gloss=.3); lth("ctt", [(0, .60), (.66, .60), (.68, .625), (.66, .65), (0, .65)], TB, (XC, TY, 0), .010, None, 48); lth("ctf", [(0, .10), (.30, .10), (.30, .13), (.05, .20), (.05, .60), (0, .60)], TB, (XC, TY, 0), .009, None, 24); lth("ctc", [(0, .652), (.54, .652), (.54, .662), (0, .662)], gm("felt", "#2f9a7a"), (XC, TY, 0), .005, None, 48)
R3 = [resident(1, "ra"), resident(0, "rb"), resident(2, "rc")]; RP = [(XC - .60, TY + .30, 28), (XC + .0, TY + .74, 0), (XC + .60, TY + .28, -28)]
for i, (x, y, w) in enumerate(RP): e = _em(f"ch{i}"); e.location = (x, y, 0); e.rotation_euler = (0, 0, D2(w)); hb(f"ch{i}s", .46, .42, .07, (0, .02, .385), gm("chr", "#4a7fc8"), .02, .010, e); hb(f"ch{i}b", .46, .06, .62, (0, .25, .72), gm("chr", "#4a7fc8"), .02, .010, e); [hrod(f"ch{i}l{a}{b}", V((a * .18, .02 + b * .16, .37)), V((a * .20, .02 + b * .18, 0)), .018, TB, .006, e) for a in (-1, 1) for b in (-1, 1)]
def cardtex(k):
    def fn(d, S_):
        w, h = S_; d.rounded_rectangle((0, 0, w, h), 10, fill="#fffaf0"); c = ("#e0363c", "#3a2a4a")[k % 2]; x, y, r = w / 2, h / 2, w * .20
        if k % 2: d.polygon([(x, y - r * 1.5), (x + r * 1.1, y), (x, y + r * 1.5), (x - r * 1.1, y)], fill=c)
        else: d.ellipse((x - r * 1.05, y - r, x + .05 * r, y + r * .15), fill=c); d.ellipse((x - .05 * r, y - r, x + r * 1.05, y + r * .15), fill=c); d.polygon([(x - r * 1.0, y - r * .2), (x + r * 1.0, y - r * .2), (x, y + r * 1.25)], fill=c)
    return tex(f"gb_card{k}", (300, 420), fn)
def fan(n):
    """three playing cards held at the bottom, red backs to the front"""
    e = _em(n)
    for i, a in enumerate((-.38, 0, .38)): q = hb(f"{n}{i}", .105, .008, .155, (.052 * math.sin(a) * 1.4, -.014 * i, .075 * math.cos(a)), gm("cback", "#e8483a"), .004, .006, e, (0, a, 0)); w = hb(f"{n}w{i}", .070, .004, .115, (0, -.005, 0), gm("cbak2", "#ffd890"), .003, 0, q)
    return e
FA = [fan("fa0"), fan("fa2")]
CD = [picture(f"cd{i}", cardtex(i), .13, .18, (0, 0, 0), None, d=.008) for i in range(4)]; [(_hull(o, .006, taper=0), setattr(o, "rotation_euler", (-math.pi / 2 + .03, 0, .5 * i - .7)), setattr(o, "location", (XC - .13 + .11 * i, TY - .16 - .05 * (i % 2), .672 + .006 * i))) for i, o in enumerate(CD)]
# album and loose pictures
def pic(k):
    def fn(d, S_):
        w, h = S_; d.rectangle((0, 0, w, h), fill="#fffaf0"); b = 34; d.rectangle((b, b, w - b, h - 3 * b), fill=("#8fdcf6", "#ffd27a", "#ffb0c4", "#a8e0a0", "#c8b0f0", "#ffd27a")[k]); q = h - 3 * b
        if k == 0: d.ellipse((w * .58, b * 1.7, w * .80, b * 1.7 + w * .22), fill="#fff0a0"); d.rectangle((b, h * .50, w - b, q), fill="#3f9ad8"); d.polygon([(w * .34, h * .52), (w * .34, h * .24), (w * .56, h * .50)], fill="#ffffff"); d.polygon([(w * .22, h * .54), (w * .62, h * .54), (w * .54, h * .62), (w * .30, h * .62)], fill="#c8483a")
        elif k == 1: d.polygon([(w * .22, h * .40), (w * .50, h * .18), (w * .78, h * .40)], fill="#c8483a"); d.rectangle((w * .28, h * .40, w * .72, q), fill="#fff0d8"); d.rectangle((w * .44, h * .52, w * .56, q), fill="#2a7a8a")
        elif k == 2: x, y, r = w / 2, h * .38, w * .17; d.ellipse((x - 2 * r, y - r, x, y + r), fill="#e8305a"); d.ellipse((x, y - r, x + 2 * r, y + r), fill="#e8305a"); d.polygon([(x - 1.86 * r, y + .5 * r), (x + 1.86 * r, y + .5 * r), (x, y + 2.2 * r)], fill="#e8305a")
        elif k == 3: d.ellipse((w * .28, h * .28, w * .72, h * .62), fill="#e8a24a"); d.polygon([(w * .30, h * .40), (w * .30, h * .18), (w * .46, h * .30)], fill="#e8a24a"); d.polygon([(w * .70, h * .40), (w * .70, h * .18), (w * .54, h * .30)], fill="#e8a24a"); [d.ellipse((x * w - 14, h * .42, x * w + 14, h * .42 + 34), fill="#3a2030") for x in (.41, .59)]; d.polygon([(w * .46, h * .52), (w * .54, h * .52), (w * .50, h * .56)], fill="#ff6a7a")
        elif k == 4: d.rectangle((w * .24, h * .44, w * .76, q), fill="#fff4e0"); d.rectangle((w * .24, h * .44, w * .76, h * .50), fill="#ff7fa8"); [(d.rectangle((x * w - 9, h * .28, x * w + 9, h * .44), fill="#5fb8f0"), d.ellipse((x * w - 13, h * .20, x * w + 13, h * .28), fill="#ffb52e")) for x in (.36, .50, .64)]
        else: d.ellipse((w * .20, h * .40, w * .46, h * .40 + w * .26), outline="#3a2a5a", width=14); d.ellipse((w * .54, h * .40, w * .80, h * .40 + w * .26), outline="#3a2a5a", width=14); d.line([(w * .33, h * .49), (w * .45, h * .30), (w * .64, h * .30), (w * .67, h * .49), (w * .50, h * .50), (w * .45, h * .30)], fill="#e0483a", width=16)
    return tex(f"gb_pic{k}", (420, 500), fn)
PC = [picture(f"pc{i}", pic(i), .15, .18, (0, 0, 0), None, d=.008) for i in range(6)]; [_hull(o, .006, taper=0) for o in PC]
AL = _em("album"); hb("alb", .44, .30, .022, (0, 0, 0), gm("alb", "#8a4aa0"), .006, .008, AL); [hb(f"alp{s}", .20, .27, .020, (s * .104, 0, .016), gm("alp", "#fff4e0"), .006, .004, AL) for s in (-1, 1)]; AL.location = (XC + .02, TY + .30, .664 + .012)
def hour(f): return .5 + .5 * math.sin(f * .05)
def anim(f):
    S.leaves(f); sunat(-46, 31)
    # ---- the lady
    w = path([(.12, -.45), (.80, -.42), (1.45, -.30)], 98, 160, f); m = w[4] if 98 < f < 160 else 0
    yaw = key(f, (0, -6), (20, -6), (30, 10), (56, 12), (66, 0), (96, 0), (106, w[2] if f < 106 else 82), (150, 82), (163, 46), (262, 40), (276, 12), (308, 6), (318, 26), (350, 60))
    if f < 98: x, y, d = .12, -.45, 0
    else: x, y, d = w[0], w[1], w[3]
    ex = "worried" if f < 18 else "pt_ooh" if f < 28 else "gr_awe" if f < 61 else "shock" if f < 67 else "worried" if f < 262 else "rm_puzzle" if f < 280 else "skeptical" if f < 293 else "confused" if f < 312 else "pt_ooh"
    wv = ss((f - 32) / 8) * (1 - ss((f - 58) / 9)); LH = V((.045, -.245, .60)); RH = V((-.045, -.245, .61)); RH = RH.lerp(V((-.235 + .035 * math.sin(f * .75), -.30, .90 + .02 * math.sin(f * 1.5))), wv)
    LH = LH.lerp(V((.27, -.06, .50)), max(ss((f - 26) / 9) * (1 - ss((f - 66) / 9)), ss((f - 98) / 8)))
    if f > 90: RH = RH.lerp(V((-.25, -.05, .52)), ss((f - 98) / 8)); RH = RH.lerp(V((-.245, -.19, .92)), ss((f - 264) / 9) * (1 - ss((f - 278) / 8))); g = ss((f - 280) / 7) * (1 - ss((f - 302) / 9)); RH = RH.lerp(V((-.36, -.16, .74)), g); LH = LH.lerp(V((.36, -.14, .70)), g)
    hy = key(f, (0, 0.), (16, 0), (27, .50), (56, .42), (64, 0), (98, 0), (160, 0), (262, .05), (277, -.1), (311, 0), (322, .80)); hn = key(f, (0, 0.), (56, -.06), (68, .16), (92, .16), (100, 0)); ht = .05 * math.sin(f * .11) + key(f, (262, 0.), (272, .16), (282, -.12), (300, .05), (312, 0)) + key(f, (28, 0.), (36, .08), (58, .08), (64, 0))
    sw = mv(RO, f, x, y, yaw, d, m, expr=ex, armL=tuple(LH), armR=tuple(RH), look=(0 if f < 14 else 1 if f < 58 else 0), head_yaw=hy, head_nod=hn, head_tilt=ht, squash=1 - .05 * bump(f, 64, 5) + .02 * math.sin(f * .16)); RO.dress(sway=(sw + .006 * math.sin(f * .13), .03 * m), lean=.05 * m); BG.location = hw(RO, "L"); BG.rotation_euler = (0, .10 * math.sin(f * .17), D2(yaw))
    # ---- the old man on the bench
    kn = max(0, math.sin((f - 132) / 6 * math.pi)) if 132 <= f <= 156 else 0; kg = ss((f - 122) / 9) * (1 - ss((f - 160) / 10)); ex = "bored" if f < 44 else "neutral" if f < 70 else "worried" if f < 90 else "skeptical" if f < 122 else "smile" if f < 160 else "bored"
    sitat(OM, f, -.43, YB + .02, 8, SEAT, expr=ex, armL=(.03, -.36, .80), armR=tuple(V((-.05, -.35, .80)).lerp(V((-.31, -.13, .60 + .13 * kn)), kg)), look=(1 if 44 <= f < 70 else 0), head_yaw=key(f, (0, .10), (44, .1), (52, .5), (70, 0.), (78, .22), (84, -.22), (90, .2), (96, 0), (122, 0), (130, -.25), (160, 0)), head_nod=key(f, (0, .16 + .04 * math.sin(f * .09)), (40, .16), (50, -.05), (120, 0), (130, .10), (160, .14)), head_tilt=.03 * math.sin(f * .08)); CN.location = hw(OM, "L"); CN.location.z = max(CN.location.z, .60)
    for i, o in enumerate(KN2):                                                               # a little dust from the knocks
        k0 = 135 if f < 147 else 147; u = (f - k0 - 3) / 11; a = math.pi * (i + .5) / 5; show(o, (.5, 1.0, .7, 1.1, .6)[i] * math.sin(math.pi * clamp(u))) ; o.location = (-.72 + .16 * eo(clamp(u), 2) * math.cos(a), .42, SEAT + .02 + .14 * eo(clamp(u), 2) * math.sin(a))
    # ---- bus on the far road, spider, snail, geese
    BUS.at(5.2 - .150 * (f - 12), 13.75, 1.835, f); vis(BUS.r, f < 130)
    z = 1.76 - .22 * ss((f - 96) / 14) * (1 - ss((f - 122) / 22)) + .03 * math.sin(f * .12); p = V((XS + .15, YS - .16, z)); SP.pose(f, p, (0, .6 * math.sin(f * .1)), wave=ss((f - 100) / 8)); q = Stop.ZS - .12; TH.location = p; TH.scale = (1, 1, q - z)
    SN.location = (XS - .12 + .0045 * max(0, f - 150) + .0004 * min(f, 150) - .03, YS - .05, Stop.ZT + .255); SN.scale = (.62 * (1 + .06 * math.sin(f * .35)), .62, .62); ST_.rotation_euler = (0, .16 * math.sin(f * .3), 0); vis(SN, True)
    for i, g in enumerate(GS): q = (0, .52, .86, 1.20)[i]; g.pose(f, 1.30 - .10 * (i % 2), -3.05 + .020 * (f - 196) - q, 180, 0, 1., .020 * (f - 196) / (.95, .52, .52, .52)[i] * .5, hop=-.115); vis(g.r, f < 256)
    # ---- card table
    for i, (a, (x, y, w_)) in enumerate(zip(R3, RP)):
        pl = bump(f, 424, 12) if i == 0 else 0; sad = ss((f - 452) / 14); aL, aR = (.13, -.30, .92), (-.13, -.30, .92)
        if i == 0: aL = tuple(V((.10, -.26, .93)).lerp(V((.16, -.36, .80)), pl)); aR = (-.12, -.27, .93); e_ = "happy" if f < 440 else "smug" if f < 456 else "worried"
        elif i == 2: aL = (.12, -.27, .93); aR = tuple(V((-.10, -.26, .93)).lerp(V((-.26, -.24, .86)), sad)); e_ = "skeptical" if f < 430 else "laugh" if f < 452 else "tn_glad"
        else: aL = tuple(V((.16, -.34, .73))); aR = (-.16, -.34 - .03 * math.sin(f * .2), .73); e_ = "smile" if f < 440 else "rm_puzzle" if f < 462 else "pt_huh"
        sitat(a, f, x, y, w_, .42, expr=e_, armL=aL, armR=aR, look=(1 if i == 0 else -1 if i == 2 else 0) if f > 436 else 0, head_yaw=(0 if i == 1 else (-.55, 0, .55)[i] * -ss((f - 438) / 12)) + .06 * math.sin(f * .07 + i), head_nod=(.12 if i != 1 else .20 - .34 * ss((f - 458) / 14)) + .03 * math.sin(f * .1 + 2 * i), head_tilt=.07 * math.sin(f * .085 + 2 * i) + (.14 * bump(f, 460, 14) if i == 1 else 0))
    for fa, a, s in ((FA[0], R3[0], "R"), (FA[1], R3[2], "L")): fa.location = hw(a, s); fa.rotation_euler = (-.12, 0, a.yaw)
    for i, o in enumerate(PC):                                                                # pictures lift off the album and drift away like leaves
        t0 = 440 + 5 * i; u = max(0, f - t0); k = ss(u / 16); h0 = V((XC + .02 + (-.10, .10, -.09, .11, -.10, .09)[i], TY + .30, .700 + .010 * (5 - i))); sx = (-.62, .60, -.42, .66, -.70, .40)[i]
        o.location = h0 + V((sx * ss(u / 34) + .07 * math.sin(u * .15 + i) * k, -.034 * u * ss(u / 26), .0035 * u * k + .05 * k * math.sin(u * .12 + 2 * i))); o.rotation_euler = V((-math.pi / 2, 0, (-.1, .12, .05, -.08, .1, 0)[i])).lerp(V((-.10 + .30 * math.sin(u * .11 + i), .35 * math.sin(u * .09 + i), .30 * math.sin(u * .08 + 2 * i))), k)
    glide(f, PATH, 0, 9, FOC(f))
PATH = [(0, (-.17, -3.20, 1.36), (-.27, 0, 1.17), 48), (30, (-.12, -3.02, 1.40), (-.24, 0, 1.22), 48), (52, (-.10, -2.75, 1.38), (-.14, 0, 1.22), 47), (68, (-.12, -2.34, 1.30), (-.02, -.1, 1.14), 46), (84, (-.24, -2.20, 1.40), (-.16, 0, 1.25), 46), (106, (-.70, -1.62, 1.86), (-.86, .5, 1.90), 44), (118, (-.74, -1.60, 1.80), (-.86, .5, 1.84), 44), (138, (-.62, -2.05, 1.12), (-.50, .6, .80), 45), (150, (-.66, -1.92, 1.10), (-.56, .6, .86), 45), (168, (-.86, -1.22, 1.30), (-.91, .5, 1.28), 43), (182, (-.96, -1.42, 1.36), (-.70, .5, 1.24), 45), (203, (-1.05, -2.75, 1.62), (2.2, -2.45, .42), 48), (232, (-.35, -3.10, 1.50), (2.6, -2.45, .38), 48), (252, (.75, -3.25, 1.46), (2.5, -1.4, .72), 48), (272, (2.05, -2.45, 1.32), (1.36, -.3, 1.08), 46), (308, (2.15, -2.20, 1.36), (1.42, -.3, 1.12), 46), (330, (2.15, -2.30, 2.20), (2.3, 1.6, 1.85), 47), (350, (2.45, -1.75, 3.10), (4.0, 7.0, 2.70), 48), (374, (3.30, .50, 3.00), (4.4, 7.6, 2.40), 48), (396, (4.15, 4.00, 2.20), (4.5, 9, 1.55), 48), (414, (4.50, 6.10, 1.46), (4.5, 9.7, 1.12), 52), (436, (4.46, 6.75, 1.34), (4.5, 9.8, 1.08), 56), (462, (4.46, 6.98, 1.32), (4.5, 9.8, 1.10), 57), (485, (4.52, 7.10, 1.36), (4.5, 9.8, 1.16), 57)]
def FOC(f): c = V(gpos(f, PATH)[3:6]); return c
if __name__ == "__main__": go(anim)
