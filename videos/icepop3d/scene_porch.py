# 121-290, 291-460, 461-639. ONE shot on the back porch: evening, he mixes a soda drink and forgets it; the camera stays on the glass while night comes and it freezes; morning, he pulls it out and licks it.
import os, sys; os.environ["BLIGHT"] = "day"
from porch import *; from ikit import _em, _hull, _cyl, _hx
# ---------------- barrel, pump, tin, stick, firefly
TZ, GB = .50, .03                              # barrel top; the drink starts this high in the glass
BW = soft("ip_barrel", "#ffffff", tex=P.planks("ip_barrelp", "#e0762c", "#a8481c", 12, joints=False, size=512, seed=8), shade=(.56, .46, .72), lo=0., hi=1.25) if "tex" in soft.__code__.co_varnames else soft("ip_barrel", "#e0762c", shade=(.56, .46, .72), lo=0., hi=1.25)
HP_ = soft("ip_hoop", "#5a63c0", shade=(.52, .50, .80), lo=0., hi=1.2, gloss=.5); BLID = soft("ip_barrell", "#ffb25a", shade=(.60, .48, .74), lo=0., hi=1.25)
BR = _em("barrel"); A(BR, lathe("brb", [(0, 0), (.235, 0), (.262, .08), (.285, .17), (.292, .25), (.285, .33), (.262, .42), (.240, .48), (0, .48)], BW, "noline", 48), .011); A(BR, _cyl("brt", .272, .036, (0, 0, .482), BLID), .010)
for i, (z, r) in enumerate(((.075, .262), (.165, .286), (.335, .286), (.420, .264))): o = lathe(f"brh{i}", [(r - .02, z - .017), (r + .007, z - .017), (r + .010, z), (r + .007, z + .017), (r - .02, z + .017)], HP_, "noline", 48); A(BR, o, .005)
PM = soft("ip_pump", "#2f62e8", shade=(.50, .50, .80), lo=0., hi=1.3, gloss=.5); PMR = soft("ip_pumpr", "#ff5a4a", shade=(.60, .46, .74), lo=0., hi=1.3, gloss=.5); PU = _em("pump"); PU.location = (.50, .20, 0)
A(PU, lathe("pub", [(0, 0), (.13, 0), (.13, .035), (.075, .06), (.058, .10), (.055, .80), (.078, .83), (.080, 1.13), (.092, 1.14), (.092, 1.175), (.05, 1.21), (.02, 1.235), (0, 1.24)], PM, "noline", 32), .010); A(PU, torus("pur", .058, .012, (0, 0, .30), (0, 0, 0), PMR, c="noline", seg=30), .006)
SPT = tube("spt", PM, 14, 14, .009); SPT.o.parent = PU; SPT.bend([V((-.05, -.02, 1.00)).lerp(V((-.50, -.20, 1.085)), u) + V((0, 0, .055 * math.sin(math.pi * min(1, u * 1.1)) - .10 * max(0, u - .80) / .2)) for u in (i / 14 for i in range(15))], [.034 - .008 * i / 14 for i in range(15)], V((.37, -.93, 0)))
SPZ = .985; HD = _em("handle"); HD.parent = PU; HD.location = (-.02, -.10, 1.235); PIV = V((.48, .10, 1.235)); HDIR = V((-.93, -.36, 0)).normalized(); HL = .74
HAR = rod("har", V((.10, 0, 0)), V((-HL, 0, 0)), .017, PMR, c="noline"); A(HD, HAR, .007); hk = T.ell("hak", (.030,) * 3, (-HL, 0, 0), PMR, c="noline"); A(HD, hk, .007); A(HD, _cyl("hap", .030, .07, (0, 0, 0), PM, X90), .006); A(PU, rod("hafk", V((-.02, -.075, 1.15)), V((-.02, -.10, 1.235)), .022, PM, c="noline"), .007)
def handle(a): HD.rotation_euler = (0, a, math.atan2(-HDIR.y, -HDIR.x)); return PIV + HDIR * HL * math.cos(a) * .93 + V((0, 0, HL * math.sin(a) * .93))
TIN = _em("tin"); A(TIN, _cyl("tin1", .046, .125, (0, 0, .0625), soft("ip_tin", "#ff8a1e", shade=(.62, .48, .74), lo=0., hi=1.2, gloss=.5)), .007); A(TIN, _cyl("tin2", .0475, .040, (0, 0, .062), soft("ip_tinb", "#fff2c8", shade=(.70, .60, .82), lo=0., hi=1.2)), 0); A(TIN, torus("tin3", .046, .006, (0, 0, .125), (0, 0, 0), IRONP, c="noline", seg=28), .003); A(TIN, T.ell("tin4", (.041, .041, .012), (0, 0, .119), soft("ip_pow", "#ff4f8a", shade=(.74, .50, .76), lo=0., hi=1.2), c="noline"), 0)
STK = flatstick("stk", .036, .013, 0, .375, WOODS, .0055)
def pose_stick(p, d, face=(0, -1, 0)):
    """p = its lower end, d = direction to its upper end"""
    z = V(d).normalized(); y = -(V(face) - z * V(face).dot(z)).normalized(); x = y.cross(z); STK.rotation_euler = Matrix((x, y, z)).transposed().to_euler(); STK.location = p; show(STK, 1); return V(p) + z * .335
GL = tumbler("gl"); LIQC = [V(_hx(c)[:3]) for c in ("#ffb4c0", "#f5285a")]
class Drink:
    def __init__(s):
        s.m = 40; s.mt = [T.flat("ice_liq", "#ff4a72", 1., .84), T.flat("ice_liqt", "#ff8aa0", 1.)]; m = s.m; s.b = Dyn("liq", 2 * m, [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)] + [tuple(range(m))[::-1]], s.mt[0]); s.t = Dyn("liqt", m + 1, [(i, (i + 1) % m, m) for i in range(m)], s.mt[1])
        for o in (s.b.o, s.t.o): o.parent = GL; o.visible_shadow = False
    def set(s, h, c=1., sw=0., ph=0.):
        show(s.b.o, h > .004); show(s.t.o, h > .004); r = lambda z: .925 * lerp(.105 * .8 + .012, .105 + .012, z / .30); m = s.m; z1 = GB + max(h, .005); T_ = [(r(z1) * math.cos(TAU * i / m), r(z1) * math.sin(TAU * i / m), z1 + sw * math.cos(TAU * i / m - ph)) for i in range(m)]; s.b.set([(r(GB) * math.cos(TAU * i / m), r(GB) * math.sin(TAU * i / m), GB) for i in range(m)] + T_); s.t.set(T_ + [(0, 0, z1 - abs(sw) * .7)])
        for mt, k in zip(s.mt, (0, .30)): em = next(n for n in mt.node_tree.nodes if n.bl_idname == "ShaderNodeEmission"); q = LIQC[0].lerp(LIQC[1], c).lerp(V((1, 1, 1)), k); a = V(ICEA.default_value[:3]); em.inputs[0].default_value = (q.x * a.x, q.y * a.y, q.z * a.z, 1)
DR = Drink(); P2 = Pop("p2", r=.100, h=.235, sl=.17, n=12, glints=8, bub=9); FIZ = [T.ell(f"fz{i}", (.0075,) * 3, (0, 0, 0), T.flat("ice_fiz", "#ffe0e4"), c="noline", seg=8, rings=6) for i in range(8)]
WAT = Dyn("wat", 9 * 14, [(i * 14 + j, i * 14 + (j + 1) % 14, (i + 1) * 14 + (j + 1) % 14, (i + 1) * 14 + j) for i in range(8) for j in range(14)], T.flat("ice_wat", "#8fdcff", 1., .85)); WAT.o.visible_shadow = False
POW = [T.ell(f"pw{i}", (.010,) * 3, (0, 0, 0), T.flat("ice_pow" + "ab"[i % 2], ("#ff4f8a", "#ff8ab0")[i % 2]), c="noline", seg=8, rings=6) for i in range(26)]; [_hull(o, .0035, taper=0) for o in POW[::2]]
PILE = T.ell("pile", (.066, .066, .018), (0, 0, GB), T.flat("ice_powa", "#ff4f8a"), c="noline"); PILE.parent = GL
FF = _em("ff"); A(FF, T.ell("ffb", (.024, .018, .018), (0, 0, 0), selflit("ff", "#ffee5a", 1.2), c="noline"), .005); A(FF, T.ell("ffh", (.013, .012, .012), (-.028, 0, .003), INKT, c="noline"), 0); FFW = [T.ell(f"ffw{s}", (.012, .004, .022), (.004, s * .012, .026), selflit("ffw", "#ffffff", 1., .75), c="noline") for s in (-1, 1)]; [setattr(o, "parent", FF) for o in FFW]
FG_ = []
for r, a in ((.060, .26), (.105, .15), (.16, .09)): o = T.ell(f"ffg{r}", (r, .002, r), (0, .03, 0), selflit(f"ffg{r}", "#ffe95a", 1.1, a), c="noline", seg=32, rings=8); o.visible_shadow = False; o.parent = FF; FG_.append(o)
K = frank(); TG = Tongue(); MI = Mist("mi", 8); ST = stars(8); CT = CatNap(); SP = [spark(f"sp{i}") for i in range(12)]
ICL = [(icicle(f"ic{i}", .015 + .005 * (i % 3), .07 + .05 * ((i * 5) % 4) / 3), p, i) for i, p in enumerate([(x, YR - .10, .706) for x in (-1.02, -.88, -.74, -.60, -.30, -.16, -.02, .12, .27, .66, .80, .94)] + [(.272 * math.cos(a), .272 * math.sin(a), .468) for a in (-2.75, -2.3, -1.95, -1.62, -1.2, -.85, -.4)])]
for e, p, i in ICL: e.location = p
SN = [T.ell(f"sn{i}", (.010,) * 3, (0, 0, 0), selflit("snow", "#ffffff"), c="noline", seg=8, rings=6) for i in range(22)]
finish_uv(); tinted(FROSTY)
KICKS += [(256, .5), (266, .5), (398, .9), (475, .6), (557, 1.), (634, .8)]
lin = lambda u: u
SG = V((.05, -.02, TZ + .012))                   # where the glass stands: under the spout
SG = V((0, 0, TZ))
def anim(f):
    tod(key(f, (121, 0.), (290, .20), (330, .40), (366, .95), (380, 1.3), (398, 1.8), (414, 2.0), (434, 2.2), (442, 2.5), (456, 2.82), (474, 3.), e=lin)); FRO.default_value = key(f, (376, 0.), (398, .40), (432, .80), (446, .78), (475, .62), e=lin)
    [hide(o) for o in (*ST, *POW, *SP, *FIZ, STK, FF, PILE)]; MI.off(); TG.hide(); WAT.o.scale = (0,) * 3; g = SG.copy(); roll = 0.; CT.set(f * (1 if f < 385 else 1.6), (-.36, YR - .02, .768), .90)
    # ---- the glass
    if f < 158: q = ss((f - 148) / 9)
    ha = 0.
    H = None
    HOME = (-.365, -.175, 58); HOM2 = (-.34, -.18, 58)      # in the morning he comes a little closer: the hand must reach the stick
    # ---- the drink, the ice
    h = key(f, (257, .0), (262, .12), (266, .125), (272, .235)); col = key(f, (257, .15), (280, .30), (294, 1.)); stir = ss((f - 280) / 3) * (1 - ss((f - 298) / 10)); ph = f * .62
    frozen = f >= 398
    DR.set(0 if frozen else h, col, .012 * stir + .008 * bump(f, 268, 7), ph); show(PILE, 1. if 238 < f < 262 else 0); PILE.scale = (V((1, 1, 1)) * (ss((f - 238) / 8) * (1 - ss((f - 256) / 6)) if 238 < f < 262 else 0))
    if stir > .05:
        for i, o in enumerate(FIZ): a = ph + i * .8; o.location = g + V((.070 * math.cos(a), .070 * math.sin(a), GB + h + .004 + .006 * (i % 3))); show(o, stir)
    # ---- the pump
    an = .30 * ss((f - 250) / 4) * (f < 400) if f < 252 else key(f, (252, .30), (257, -.17), (262, .30), (267, -.17), (276, .10), (300, .60))
    tip = handle(an if f >= 250 else .10 + .2 * ss((f - 246) / 5)); fl = min(1, bump(f, 259, 4) * 1.8) + min(1, bump(f, 269, 4) * 1.8)
    if fl > .02:
        z0, z1 = SPZ, TZ + GB + h; co = []
        for i in range(9): u = i / 8; r = (.017 + .006 * math.sin(u * 9 - f * 1.7)) * fl * (1 - .25 * u); co += [(r * math.cos(TAU * j / 14), .0 + r * math.sin(TAU * j / 14), lerp(z0, z1, u)) for j in range(14)]
        WAT.set(co); WAT.o.scale = (1, 1, 1)
        for i in range(6): a = i * 1.05 + f; u = ((f * .13 + i * .17) % 1); SP[i].location = g + V((.10 * u * math.cos(a), .10 * u * math.sin(a), GB + h + .10 * math.sin(math.pi * u))); show(SP[i], .014 * fl)
    # ---- the boy, act by act
    tinp, tinr = V((-.165, -.120, TZ)), 0.
    lie_p, lie_d = V((-.02, -.205, TZ + .010)), V((1, .10, 0)); st_p, st_d, sf_ = lie_p, lie_d, V((0, 0, 1))
    if f < 162:                                 # comes in with the glass and sets it down
        d = key(f, (117, 0.), (149, .74), e=lambda u: 1 - (1 - u) ** 1.6 if u < 1 else 1.); x, y, yw = HOME; dn = ss((f - 147) / 9); K.at(x - .74 + d, y, lerp(82, yw, ss((f - 140) / 12)))
        c = K.W((.0, -.265, .66 + .012 * math.sin(d * 17))); g = c.lerp(SG, dn) + V((0, 0, .07 * math.sin(math.pi * dn))); rl = ss((f - 156) / 5); a, b = g + V((-.10, .085, .16)), g + V((-.075, -.105, .16)); ra, rb = K.W((.16, -.05, .55)), K.W((-.16, -.05, .55))
        stride(K, f, x - .74 + d, y, lerp(82, yw, ss((f - 140) / 12)), d, 1 - ss((f - 143) / 6), expr="smile" if f < 156 else "happy", armL=a.lerp(ra, rl), armR=b.lerp(rb, rl), head_yaw=-.35 - .25 * ss((f - 150) / 8), head_nod=.10 * dn * (1 - rl), nb=None)
    elif f < 300:
        K.at(*HOME); rl, rr = K.W((.17, -.05, .55)), K.W((-.17, -.05, .55)); ex, hy, ht, hn, le, sq = "smile", -.55, 0., 0., .04, 1.
        AL, AR = rl, rr
        if f < 196:                             # "Frank Epperson": tips his cap; "himself": both thumbs at himself
            u = ss((f - 161) / 5) * (1 - ss((f - 173) / 5)); capt = K.W((-.17, -.17, 1.27)); AR = rr.lerp(capt, u); w = ss((f - 180) / 5) * (1 - ss((f - 192) / 5)); AL, AR = AL.lerp(K.W((.075, -.15, .74)), w), AR.lerp(K.W((-.075, -.15, .74)), w); ex = "dl_joy" if f < 178 else "smug" if f < 194 else "smile"; ht = .10 * u - .08 * w; hn = .12 * bump(f, 167, 5); sq = 1 + .05 * bump(f, 186, 5)
        elif f < 252:                           # takes the tin, shows it, points at the garden on "outside", shakes powder into the glass on "Powder"
            tk = ss((f - 197) / 6); gr = tinp + V((-.040, -.040, .065)); up = ss((f - 204) / 7) * (1 - ss((f - 226) / 8)); ov = ss((f - 228) / 8) * (1 - ss((f - 246) / 4)); show_ = K.W((-.10, -.30, .92)); tinp0 = V(tinp)
            pr = V((-.095, -.030, TZ + .45)); cen = (tinp0 + V((0, 0, .0625))).lerp(show_, up); cen = cen.lerp(pr, ov); shk = .016 * math.sin(f * 1.9) * ss((f - 236) / 2) * (1 - ss((f - 246) / 2)); cen.z += shk; tinr = 2.15 * ov * ss((f - 230) / 6) + .12 * math.sin(f * .5) * up
            tinp = cen - V((math.sin(tinr), 0, math.cos(tinr))) * .0625; hold_ = cen + V((-.050, -.030, 0)); AR = rr.lerp(tinp0 + V((-.05, -.03, .0625)), tk) if f < 204 else hold_; AR = AR.lerp(tip, ss((f - 249) / 4)) if f >= 249 else AR
            oo = ss((f - 212) / 5) * (1 - ss((f - 226) / 6)); AL = rl.lerp(K.W((.34, -.02, .98)), oo); ex = "smile" if f < 204 else "grin" if f < 232 else "ck_awe" if f < 244 else "smile"; hy = -.55 + .75 * oo * bump(f, 219, 8) + .30 * ov; hn = .14 * ov; ht = .07 * math.sin((f - 204) * .25) * up
            for i, o in enumerate(POW):          # powder falls
                t0 = 236 + (i * 11 / 26); u = (f - t0) / 7
                if 0 < u < 1: a = i * 2.4; m_ = V((-.022, -.02, TZ + .42)); o.location = m_ + V((.012 * math.cos(a) + .012 * u, .012 * math.sin(a) + .02 * u, -.40 * u * u - .02 * u)); show(o, 1)
        elif f < 271:                           # two strokes of the pump
            k = ss((f - 268) / 3); AR = tip.lerp(lie_p + lie_d.normalized() * .06 + V((0, -.01, .015)), k); AL = rl.lerp(tip + V((.045, .03, 0)), ss((f - 251) / 3) * (1 - ss((f - 268) / 4))); st_ = max(0, -an / .17) if an < 0 else 0; ex = "ck_strain" if st_ > .3 else "grin"; sq = 1 - .10 * st_ + .05 * max(0, an / .3); hy = -.35; hn = -.10 * max(0, an); le = .06 + .06 * st_
        else:                                   # "a stick", "to stir"
            up = ss((f - 271) / 4); inn = ss((f - 276) / 4); dirup = V((.12, 0, 1)); d0 = V(lie_d).lerp(dirup, up).normalized(); hnd = (lie_p + lie_d.normalized() * .06 + V((0, 0, .012))).lerp(V((-.17, -.22, 1.02)), up); base0 = hnd - d0 * lerp(.06, .335, up); til = .24; dd = V((til * math.cos(ph), til * math.sin(ph) * .8, 1)).lerp(V((-.10, -.05, 1)), 1 - stir * (f < 300)).normalized(); b1 = SG + V((-.030 * math.cos(ph) * stir, -.030 * math.sin(ph) * stir, GB + .012)); ab = SG + V((-.02, -.02, .46))
            if f < 276: st_p, st_d, sf_ = base0, d0, V((0, 0, 1)).lerp(V((0, -1, 0)), up)
            else: sf_ = V((0, -1, 0)); st_d = d0.lerp(dd, inn).normalized(); mid = V((0, 0, .10)) * math.sin(math.pi * inn); st_p = base0.lerp(b1, inn) + mid
            AR = V(st_p) + V(st_d).normalized() * .335 + V((-.008, -.012, 0)) if f >= 275 else hnd; ex = "happy" if f < 281 else "grin" if f < 292 else "smile"; hy = -.45 + .15 * inn; hn = .08 * inn; ht = .06 * math.sin(f * .3) * stir; AL = rl.lerp(SG + V((-.105, .075, .14)), ss((f - 277) / 5)); sq = 1 + .02 * math.sin(ph)
        K.pose(f, ex, armL=AL, armR=AR, head_yaw=hy, head_tilt=ht, head_nod=hn, lean=le, squash=sq, nb=None if ex not in ("ck_awe", "ck_strain", "dl_joy") else 0)
    elif f < 440:                               # a firefly lures him away
        x, y, yw = HOME; tr = ss((f - 318) / 10); d = max(0, f - 322) ** 1.25 * .0155; K.at(x, y, yw); rl, rr = K.W((.17, -.05, .55)), K.W((-.17, -.05, .55))
        if f < 366:
            yy = lerp(yw, -84, tr); lk = ss((f - 303) / 5)
            if f < 322: re = ss((f - 311) / 6); K.at(x, y, yy); K.pose(f, "smile" if f < 304 else "ck_awe" if f < 313 else "rm_adore", armR=(V((-.115, -.045, TZ + .36))).lerp(K.W((-.22, -.28, .95)), re), armL=(SG + V((-.105, .075, .14))).lerp(K.W((.20, -.26, .92)), re), head_yaw=lerp(-.50, -.95 if tr < .3 else -.2, lk) * (1 - tr), head_nod=-.22 * lk, squash=1 + .06 * bump(f, 305, 4), lean=.04)
            else: stride(K, f, x - d, y - .05 * tr, yy, d, min(1, (f - 322) / 5), expr="rm_adore" if f < 334 else "dl_joy", st=.36, armL=(.20, -.30 - .04 * math.sin(f * .6), 1.04), armR=(-.20, -.30 + .04 * math.sin(f * .6), 1.04), head_nod=-.15, head_yaw=.25 * tr)
        else: K.at(-3, 0, 0); K.pose(f, "smile")      # really away, whatever frame was rendered before
        # firefly path
        P_ = [(298, V((.62, -.25, 1.72))), (306, V((.10, -.42, 1.52))), (313, V((-.16, -.46, 1.36))), (320, V((-.50, -.50, 1.52))), (330, V((-.72, -.36, 1.40))), (342, V((-1.05, -.30, 1.50))), (366, V((-2.4, -.2, 1.55)))]
        if f < 366: p = key(f, *P_, e=lambda u: u * u * (3 - 2 * u) * .5 + u * .5); FF.location = p + V((.02 * math.sin(f * .7), 0, .025 * math.sin(f * .9))); show(FF, 1.5 * ss((f - 297) / 3) if f >= 298 else 0); FFW[0].scale.x = FFW[1].scale.x = .012 * (1 + .4 * math.sin(f * 2.6)); [setattr(o, "scale", V((r_, .002, r_)) * (1 + .15 * math.sin(f * .5))) for o, r_ in zip(FG_, (.060, .105, .16))]
        # the stick keeps circling a little, then leans on the rim; at the freeze it jumps upright and stays
        sw = math.exp(-max(0, f - 311) / 9) if f > 311 else 1; hs = .24 * (1 - ss((f - 300) / 11)); dd = V((lerp(-.10, .30, ss((f - 312) / 9)) + hs * math.cos(ph) * (f < 312) + .10 * sw * math.sin(f * .5) * (f >= 312), -.05, 1)).normalized(); st_d = dd; sf_ = V((0, -1, 0)); st_p = SG + V((-.030 * ss((f - 312) / 9), 0, GB + .012))
    else:                                       # morning
        rn = max(0, f - 444); d = .95 * (1 - (1 - min(1, rn / 15)) ** 1.8); x, y, yw = HOM2
        if f < 460:
            stride(K, f, x - .95 + d, y, lerp(86, yw, ss((f - 453) / 6)), d, 1 - ss((f - 455) / 4), expr="happy" if f < 456 else "ck_awe", st=.34, head_yaw=-.25)
        else:
            K.at(*HOM2); rl, rr = K.W((.17, -.05, .55)), K.W((-.17, -.05, .55)); AL, AR = rl, rr; ex, hy, ht, hn, le, sq = "ck_awe", -.40, 0., 0., .04, 1.; hold = None; TOP = V((-.012, -.012, TZ + .235 + GB + .15))
            boing = .17 * math.sin((f - 475) * 1.5) * math.exp(-max(0, f - 475) / 6) * (475 <= f < 500)
            if f < 488:                          # "solid": knocks on the stick
                hn = .16 * ss((f - 460) / 4) * (1 - ss((f - 477) / 4)); le = .04 + .07 * bump(f, 465, 7); u = ss((f - 467) / 4); back = .10 * bump(f, 471, 3); AR = rr.lerp(TOP + V((-.012 - back, -.03, -.08)), u).lerp(K.W((-.22, -.22, .86)), ss((f - 477) / 5)); ex = "ck_awe" if f < 470 else "pt_huh" if f < 476 else "shock"; sq = 1 + .06 * bump(f, 478, 4); hy = -.35 - .25 * ss((f - 477) / 4)
            elif f < 536:                        # turns the glass upside down: nothing falls out
                l = ss((f - 489) / 8) * (1 - ss((f - 524) / 7)); r_ = ss((f - 499) / 8) * (1 - ss((f - 516) / 8)); roll = math.pi * r_; cen = (SG + V((0, 0, .15))).lerp(V((-.02, -.30, TZ + .42)), l); cen += V((.0, 0, .022 * math.sin(f * 1.7))) * ss((f - 507) / 2) * (1 - ss((f - 516) / 2)); g = cen - V((math.sin(roll), 0, math.cos(roll))) * .15
                gb = ss((f - 487) / 4) * (1 - ss((f - 529) / 5)); AL = rl.lerp(cen + V((-.118, .045, 0)), gb); AR = K.W((-.22, -.22, .86)).lerp(cen + V((-.088, -.090, .0)), gb) if f < 520 else K.W((-.22, -.18, .80)).lerp(cen + V((-.088, -.090, 0)), gb); ex = "shock" if f < 498 else "pt_ooh" if f < 511 else "dl_joy" if f < 524 else "grin"; hy = -.35 - .2 * r_; ht = .32 * r_; hn = .05; le = .06
            elif f < 556:                        # "pulled it out": tug, tug ...
                u = ss((f - 535) / 6); tg = [bump(f, 545, 3), bump(f, 551, 3.5)]; pl = tg[0] + 1.3 * tg[1]; sh = .008 * math.sin(f * 2.3) * ss((f - 542) / 3); AR = K.W((-.22, -.18, .80)).lerp(TOP + V((.0, -.03, .012 * pl - .085)), u); AL = rl.lerp(SG + V((-.112, -.035, .14)), u); ex = "grin" if f < 542 else "ck_strain"; sq = 1 - .10 * pl; le = .02 - .035 * pl; ht = .10 * math.sin(f * 1.1) * ss((f - 542) / 3); hy = -.35; roll = sh * 2; g = SG + V((sh, 0, .012 * pl)); hn = .02
            else:                                # ... POP
                u = eo((f - 556) / 5, 3); flip = ss((f - 563) / 10); hi = V((-.15, -.27, 1.27)); mid = K.W((-.03, -.36, .80)); gr = TOP.lerp(hi, u).lerp(mid, ss((f - 562) / 10)); lk = ss((f - 606) / 9)
                hy = -.55; ex = "dl_joy" if f < 577 else "ip_sly"; le = .03
                if 577 <= f < 612: s_ = ss((f - 578) / 4) - 2 * ss((f - 589) / 5) + ss((f - 602) / 5); hy = -.62 + .62 * s_; ht = .06 * s_
                if f >= 603: ex = "grin"
                sway = .02 * math.sin((f - 566) * .3) * (1 - lk); gr = gr.lerp(K.W((-.03, -.375, .80)), lk); dn_ = V((0, 0, -1)); a_ = math.pi * flip; dirn = V((math.sin(a_) * .8 + .10 * flip, -.10 * flip, -math.cos(a_))).normalized(); stretch = ss((f - 622) / 9) * (f < 634)
                if f >= 612: ex = "ip_lick" if f < 624 else "ip_stuck" if f < 634 else "shock" if f < 636 else "dl_joy"; hy = -.50; ht = -.05
                rec = bump(f, 636, 4); le = le - .16 * stretch - .08 * (f >= 634) * (1 - ss((f - 634) / 5)); sq = 1 + .08 * bump(f, 558, 5) - .06 * rec; hop = .24 * math.sin(math.pi * min(1, max(0, (f - 555) / 12))); K.at(HOM2[0], HOM2[1], lerp(HOM2[2], 46, ss((f - 566) / 12)), hop); gr += V((.03 * stretch, 0, sway))
                AR = gr; AL = K.W((.17, -.05, .55)).lerp(K.W((.26, -.10, 1.12)), u * (1 - ss((f - 566) / 7))); jy = ss((f - 635) / 3); AL = AL.lerp(K.W((.24, -.14, 1.10)), jy); hold = (gr, dirn)
                burst(ST, f, 557, (0, -.05, TZ + .42), .16, .42, .070, 16, .3, math.pi - .5)
            le += .15 * (ss((f - 466) / 4) * (1 - ss((f - 480) / 6)) + ss((f - 535) / 6) * (1 - ss((f - 557) / 6)))      # leans in, so the hand really reaches
            K.pose(f, ex, armL=AL, armR=AR, head_yaw=hy, head_tilt=ht, head_nod=hn, lean=le, squash=sq, nb=0 if ex in ("ck_awe", "shock", "ck_strain", "dl_joy", "ip_lick", "ip_stuck", "pt_ooh") else None)
            if f >= 556:
                P2.hold(hold[0], hold[1], 1., .55, (0, -1, 0))
                if 611 <= f < 634:               # the tongue
                    m = mouth(K, .04, .36); ax = V(hold[1]); c = V(P2.root.matrix_basis @ V((0, 0, .150))); side = (m - c); side = (side - ax * side.dot(ax)).normalized(); tch = c + side * .088; o_ = ss((f - 611) / 6); tch += ax * lerp(-.03, .03, ss((f - 617) / 5)); TG.set(m - (tch - m).normalized() * .03, m.lerp(tch, max(.05, o_)), .030 - .008 * stretch, .015 * (1 - stretch) * o_)
    # ---- place glass, tin, stick, ice
    GL.location = g; GL.rotation_mode = "XYZ"; GL.rotation_euler = (0, roll, 0); show(TIN, 1); TIN.location = tinp; TIN.rotation_euler = (0, tinr, 0)
    if frozen:
        if f < 556: M_ = Matrix.Translation(g) @ Matrix.Rotation(roll, 4, "Y"); P2.put(M_ @ V((0, 0, GB)), (0, roll, 0)); bo = (.17 * math.sin((f - 475) * 1.5) * math.exp(-max(0, f - 475) / 6) if 475 <= f < 500 else .30 * math.cos((f - 398) * .9) * math.exp(-(f - 398) / 5)); P2.st.rotation_euler = (0, 0, 0); bend_stick(bo)
        else: bend_stick(0)
        P2.twinkle_ok = True
    else: P2.put((0, 0, -5)); pose_stick(st_p, st_d, sf_)
    # ---- night: frost sparkles, cat breath, icicles
    for e, p, i in ICL: q = ss((f - 388 - (i * 7 % 17)) / 22); show(e, 1); e.scale = (max(1e-4, .4 + .6 * q) * (q > 0), max(1e-4, .4 + .6 * q) * (q > 0), max(1e-4, q))
    if 384 < f < 640:
        for i in range(4):
            u = ((f - 384 - 14 * i) / 40)
            if u > 0: u %= 1.; amp = ss((f - 384) / 10) * (1 - ss((f - 470) / 12)); MI.puff(i, V((-.53 - .05 * u, YR - .16 - .10 * u, .885 + .18 * u)), .012 + .040 * eo(u, 2), .55 * amp * math.sin(math.pi * u) ** .8)
        for i in range(4): u = (f - 398 - i) / 26; a = i * 1.57 + .5; MI.puff(4 + i, SG + V((.13 * math.cos(a) * (1 + u), .05 * math.sin(a), .30 + .16 * u)), .02 + .036 * eo(max(0, u), 2), .40 * math.sin(math.pi * u) if 0 < u < 1 else 0)
        am = ss((f - 384) / 10)
        for i, o in enumerate(SN): q = (f * .0042 * (1 + .3 * (i % 3)) + i * .137) % 1; o.location = (-1.0 + 2.0 * ((i * .381) % 1) + .05 * math.sin(f * .05 + i), -.25 + .30 * (i % 3), 2.0 - 1.8 * q); show(o, .8 * am * math.sin(math.pi * q) * (.6 + .4 * math.sin(f * .3 + i * 2)))
        if 398 <= f < 418:                       # the freeze: white ice sparks shoot out
            for i, o in enumerate(SP): u = (f - 398 - i % 3) / 15; a = TAU * (i + .3) / 12; q = .13 + .20 * eo(max(0, u), 2); o.location = SG + V((q * math.cos(a), -.14, .20 + q * math.sin(a))); o.rotation_euler = (0, u * .8 + i, 0); show(o, (.030 + .016 * (i % 2)) * math.sin(math.pi * u) if 0 < u < 1 else 0)
    else: [hide(o) for o in SN]
    cams(f, [(121, 0, 181, (.42, -4.30, 1.55), (-.22, 0, .96), 42, (-.04, -3.34, 1.22), (-.20, 0, .86), 42, .5, 5, lambda: V((0, -.2, .8)), 0), (181, 26, 312, (-.04, -3.34, 1.22), (-.20, 0, .86), 42, (.20, -2.90, 1.24), (-.16, 0, .90), 43, 0, 5, lambda: V((0, -.2, .8)), 0),
             (312, 40, 398, (.18, -2.90, 1.22), (-.16, 0, .90), 43, (.12, -1.74, .88), (.0, 0, .765), 43, 0, 5, lambda: V((0, 0, .7)), 0), (398, 30, 440, (.12, -1.74, .88), (.0, 0, .765), 43, (-.10, -1.62, .85), (-.03, 0, .765), 43, -.4, 5, lambda: V((0, 0, .7)), 0),
             (440, 26, 560, (-.12, -2.70, 1.10), (-.18, 0, .82), 43, (.10, -2.95, 1.12), (-.20, 0, .92), 43, 0, 5, lambda: V((0, -.2, .8)), 0), (560, 34, 640, (.12, -2.60, 1.10), (-.24, 0, .93), 42, (.14, -1.95, 1.00), (-.30, -.1, .90), 42, .4, 5, lambda: V((-.3, -.2, .9)), 0)])
    if frozen: P2.twinkle(f + 6, .55 if f < 440 else .8)
def bend_stick(a): P2.st.children[0].rotation_euler = (0, a, 0) if False else (0, 0, 0); shear(a)
S1 = P2.st.children[0]; _co = {o: [v.co.copy() for v in o.data.vertices] for o in [S1, *S1.children]}
def shear(a):
    for o, L in _co.items():
        for v, c in zip(o.data.vertices, L): k = max(0, c.z - .235); v.co = c + V((a * k * (1 + 2 * k), 0, -abs(a) * a * 0))
        o.data.update()
if __name__ == "__main__": finish(anim)
