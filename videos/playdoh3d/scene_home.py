# The living room of today. 0-117 "Play-Doh was never made for kids. It was made to clean WALLS!" and 890-1082 "The stuff that cleaned your walls became the stuff that gets stuck in your carpet! And your parents love that. Because remember..."
# 1082 leads straight into 0: same kid, same lump, same camera. 117 ends on clean wallpaper (scene_old begins on wallpaper), 890 begins inside the pink dough.
import os; os.environ["BLIGHT"] = "home"
from dkit import *; from dkit import _em, _hull, _cyl
N = TOT; KIDS, RUN, SLAP = 45, 63, 88; FALL, LAND, STEP, CARPET, LOVE, PULL = 932, 943, 966, 988, 1028, 1041
YW = 1.0; HX, HY = 0., -1.60; KX, KY = 1.17, .70; DX, DY = 1.45, -.34
# ---------------- set
MINT = lambda d, S: flowers(d, S, "#7fdcc6", "#93e6d2", "#ff8f7a", "#ffe27a", "#48b894")
def mess(d, S):
    """crayon, jam and grubby hands"""
    R = random.Random(8); w, h = S; C_ = ((92, 74, 110, 235), (120, 84, 70, 235), (70, 90, 170, 255), (214, 60, 60, 255))
    for i in range(26): x, y, r = R.gauss(.52, .20) * w, R.gauss(.52, .19) * h, R.uniform(40, 105); d.ellipse((x - r * 1.3, y - r, x + r * 1.3, y + r), fill=(128, 104, 116, 255) if i % 3 else (112, 88, 104, 255))
    for i in range(9):
        x, y, q = R.uniform(.16, .86) * w, R.uniform(.18, .84) * h, 30; c = C_[i % 2]; d.ellipse((x - q, y - q, x + q, y + q), fill=c)
        for k in range(5): a = -2.6 + .52 * k; d.line((x, y, x + 2.1 * q * math.cos(a), y + 2.1 * q * math.sin(a)), fill=c, width=19); X, Y = x + 2.1 * q * math.cos(a), y + 2.1 * q * math.sin(a); d.ellipse((X - 11, Y - 11, X + 11, Y + 11), fill=c)
    for j, (cx, cy, c) in enumerate(((.30, .40, C_[2]), (.68, .62, C_[3]))): d.line([(cx * w + (110 + 40 * math.sin(i * .7)) * math.cos(i * .55 + j), cy * h + 80 * math.sin(i * .83 + j)) for i in range(60)], fill=c, width=11, joint="curve")
def rgba(name, size, fn): p = os.path.join(P.OUT, name + ".png"); im = Image.new("RGBA", size, (128, 104, 116, 0)); fn(ImageDraw.Draw(im), size); im.save(p); return p
WM = wallmat("hm_wall", tex("hm_paper", (1024, 1024), MINT), rgba("hm_mess", (1300, 1000), mess), (1.02, 2.32, .42, 1.42)); WL = Wall("hmw", -3.6, 3.9, 3.9, YW, WM, uv=1.5, zf=1.7, g=.025)
floor("hmf", -3.6, 3.9, -5.2, YW + .1, T.toon("hm_floor", "#ffffff", tex=boards("hmfl", "#e0a066", "#9a5e3e"), shadow=SH))
TRIM = mk("hmtr", "#fff8ea", shade=(.76, .72, .86)); ib("hmsk", 7.5, .10, .15, (.15, YW - .02, .065), TRIM, .012, .007); ib("hmcn", 7.5, .22, .18, (.15, YW - .06, 3.72), TRIM, .03, .009)
rugell("hmr", 1.0, -.55, 2.45, 1.32, ((1., "#6a4fd0"), (.94, "#ffd24a"), (.885, "#7f63e6"), (.60, "#9a80f4"), (.565, "#7f63e6")))
R0 = random.Random(3)          # tufts make the rug a carpet
TF = merged("hmtf", [(lambda b, a, q: ([setattr(v, "co", V((v.co.x + 1.0 + 2.2 * q * math.cos(a), v.co.y - .55 + 1.16 * q * math.sin(a), max(0, v.co.z) + .034))) for v in b.verts], b)[1])(T.bm_sphere(.019, 7, 5), R0.uniform(0, 6.3), math.sqrt(R0.uniform(0, 1))) for i in range(420)], mk("hmtuft", "#a994ff", shade=(.66, .58, .84))); TF.visible_shadow = False
def outside(d, S):
    w, h = S; gradient(d, S, "#3f9af0", "#8fd0ff", "#e2f6ff"); [d.ellipse((x * w - r, y * h - r * .45, x * w + r, y * h + r * .45), fill="#ffffff") for x, y, r in ((.25, .22, 110), (.38, .26, 90), (.80, .36, 100))]; [d.ellipse((x * w - r, h * y, x * w + r, h * y + r * 1.4), fill=c) for x, y, r, c in ((.15, .66, 330, "#5fc05a"), (.85, .62, 360, "#79d066"), (.5, .80, 400, "#48a850"))]; d.rectangle((w * .60, h * .56, w * .80, h * .74), fill="#ff8a6a"); d.polygon([(w * .57, h * .57), (w * .70, h * .44), (w * .83, h * .57)], fill="#c8405a")
window("hmwn", -.92, 1.92, 1.30, 1.42, YW, tex("hm_out", (900, 980), outside), TRIM, 1.62, 1, 1)
for s in (-1, 1): cloth(f"hmc{s}", -.92 + s * .92 - .21, -.92 + s * .92 + .21, YW - .20, .88, 2.92, 3, .036, mk("hmcur", "#ffb52e", shade=(.76, .56, .62)), .009)
hrod("hmcr", V((-2.2, YW - .20, 2.95)), V((.36, YW - .20, 2.95)), .024, GLD2, .006)
# sofa under the window
SO, SO2 = mk("hmso", "#ff5f6e", shade=(.68, .48, .66)), mk("hmso2", "#ff8088", shade=(.70, .50, .68)); ib("sob", 1.70, .22, .78, (-1.02, YW - .24, .42), SO, .07, .010); ib("sos", 1.62, .62, .26, (-1.02, YW - .52, .20), SO, .05, .010); [ib(f"soc{i}", .72, .54, .15, (-1.02 + s * .37, YW - .56, .40), SO2, .05, .008) for i, s in enumerate((-1, 1))]; [ib(f"soa{i}", .20, .66, .54, (-1.02 + s * .84, YW - .50, .30), SO, .06, .010) for i, s in enumerate((-1, 1))]
q = ib("sop", .34, .12, .32, (-.70, YW - .50, .62), mk("hmpi", "#ffd24a"), .05, .008); q.rotation_euler = (-.25, .22, 0)
# right: drawing, shelf, door side, plant, lamp
def draw1(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#fff9e8"); d.ellipse((w * .62, h * .10, w * .88, h * .36), fill="#ffc92e"); d.line((0, h * .85, w, h * .85), fill="#48b850", width=26); [d.line((w * .3 + a, h * b, w * .3 + c, h * e), fill="#3a4fc0", width=13) for a, b, c, e in ((0, .5, 0, .68), (0, .68, -40, .84), (0, .68, 40, .84), (0, .55, -60, .48), (0, .55, 60, .48))]; d.ellipse((w * .3 - 55, h * .24, w * .3 + 55, h * .50), outline="#3a4fc0", width=13)
framed("hmd1", tex("hm_draw", (420, 380), draw1), .46, .42, (.36, YW, 1.70), "#5a7fe8"); framed("hmd2", tex("hm_dr2", (380, 420), lambda d, S: (gradient(d, S, "#ffb37a", "#ff6f91"), d.ellipse((90, 100, 290, 300), fill="#ffe9a8"), d.rectangle((0, 290, 380, 420), fill="#6a4fd0"))), .44, .50, (1.22, YW, 2.00), "#ffc23a"); framed("hmd3", tex("hm_dr3", (520, 400), lambda d, S: (d.rectangle((0, 0, *S), fill="#8fd8ff"), d.polygon([(0, 400), (170, 120), (330, 400)], fill="#6a7fd8"), d.polygon([(200, 400), (380, 190), (520, 400)], fill="#8a9cf0"))), .60, .46, (2.02, YW, 2.06), "#ff6f6a")
ib("cns", .84, .36, .07, (2.92, YW - .22, .70), WOODP, .015, .008); [ib(f"cnl{i}", .06, .30, .68, (2.92 + s * .36, YW - .22, .34), WOODP, .008, .007) for i, s in enumerate((-1, 1))]; pot("hmpl", (2.78, YW - .22, .735), .9, "#5a7fe8", "#38b45e"); ib("cnd", .72, .30, .05, (2.92, YW - .22, .24), WOODP, .01, .006); [ib(f"cnt{i}", .17, .20, .17, (2.72 + .21 * i, YW - .22, .35), mk("cb" + c[1:], c), .012, .006) for i, c in enumerate(("#ff6f6a", "#ffd24a", "#48b8f0"))]
pendant("hmp", (.95, -.05, 2.72), 1.6, "#ff6f6a", 1.1); pot("hmp2", (-2.35, YW - .42, 0), 1.7, "#ffb52e", "#38b45e", 11, 5)
# toys: blocks and a ball
for i, (x, y, c, r) in enumerate(((-.62, -.95, "#48b8f0", .3), (-.80, -.90, "#ffc92e", -.2), (-.70, -.92, "#ff6f6a", .5))): q = ib(f"blk{i}", .15, .15, .15, (x, y, .11 if i < 2 else .270), mk("cb" + c[1:], c), .015, .007); q.rotation_euler = (0, 0, r)
q = T.ell("bal", (.15, .15, .15), (2.45, -.95, .185), mk("hmbal", "#ff8a2a", gloss=.5), c="noline"); _hull(q, .009, taper=0); q = torus("balr", .151, .014, (2.45, -.95, .185), (.5, .3, 0), WHT, c="noline", seg=40, rs=6)
finish_uv()
# ---------------- cast and props
KD, MU, DA = kid(), mum(), dad(); PK = dmat("hero", MAGENTA, .30); D = Dough("lump", .168, mat=PK, ol=.0095, n=22); ST = [Dough(f"stn{i}", .10, mat=PK, ol=.007, n=8) for i in range(3)]; STR = [Snake(f"str{i}", n=18, m=10, ol=.006, eyes=False, mat=PK) for i in range(4)]; TW = stars(6, "hs")
BR = _em("brush"); A(BR, box("brb", .17, .075, .035, (0, 0, .062), WOODP, .012), .006); A(BR, box("brs", .155, .062, .05, (0, 0, .022), mk("brs", "#fff2d0"), .004), .005); FO = [puffball(f"fo{i}", [(0, 0, 0, .05), (.05, .01, -.005, .038), (-.048, 0, -.004, .036), (.01, -.02, .03, .034)], WHT, .007, 1., 12) for i in range(4)]
def sq(t): return .5 + .5 * math.cos(TAU * t / 27)
def strokes(f):
    """arcs of the wiping hand; returns (lump x, z, strokes so far)"""
    out = []; P_ = []; pos = (KX + .30, .92)
    for i, (f0, f1, cx, a0, a1, r) in enumerate(((SLAP, SLAP + 8, KX + .09, 32, -30, .43), (SLAP + 8, SLAP + 17, KX + .23, -28, 40, .44), (SLAP + 17, SLAP + 26, KX + .38, 40, -28, .44))):
        if f < f0: break
        u = ss((f - f0) / (f1 - f0)); n = max(1, int(14 * u)); P_ += [(cx + r * math.cos(D2(lerp(a0, a1, u * j / n))), .73 + r * math.sin(D2(lerp(a0, a1, u * j / n)))) for j in range(n + 1)]; pos = P_[-1]
    return (*pos, [(P_, .125)] if P_ else [])
def hold(f, w): C.ARM_L = w
K1 = [(0, (0, -3.28, .97), (0, -1.6, .80), 47), (30, (-.03, -3.20, .96), (.0, -1.6, .81), 47), (58, (-.02, -3.24, .98), (.04, -1.6, .82), 47), (74, (.66, -3.0, 1.03), (.80, -.3, .84), 47), (90, (1.42, -2.32, 1.02), (1.52, .6, .86), 47), (102, (1.62, -2.00, 1.0), (1.68, .7, .90), 46), (112, (1.80, -.35, .98), (1.74, 1.0, .97), 44), (118, (1.78, .42, .98), (1.75, 1.0, .98), 42)]
K2 = [(889, (1.76, .66, .95), (1.66, .92, .955), 44), (897, (1.84, .10, .94), (1.62, 1., .91), 45), (914, (1.72, -2.55, 1.04), (1.79, .4, .86), 47), (932, (1.66, -2.85, .98), (1.74, .2, .80), 47), (948, (1.50, -2.85, .80), (1.58, -.1, .66), 47), (970, (1.50, -3.10, .84), (1.54, -.25, .73), 47), (992, (1.50, -3.25, .90), (1.56, -.25, .71), 47), (1010, (1.60, -3.70, 1.0), (1.66, -.1, .73), 47), (1030, (1.60, -3.72, 1.02), (1.63, -.1, .74), 47), (1046, (1.0, -3.42, 1.0), (.94, -.8, .76), 47), (1064, (.10, -3.26, .97), (.08, -1.5, .79), 47), (1083, (0, -3.28, .97), (0, -1.6, .80), 47)]
GR1 = Go([(HX, HY), (.35, -.95), (KX - .05, KY)], RUN, SLAP - 1, .42, .10); GD = Go([(3.15, -.52), (DX + .32, DY + .05), (DX + .10, DY + .02)], 930, STEP, .33); GK1 = Go([(KX + .20, KY), (1.08, .56), (.98, .36)], 943, 960, .30); GK2 = Go([(.98, .36), (.92, -.1), (1.0, -.60)], 1000, 1028, .33); GK3 = Go([(1.0, -.60), (.34, -1.34), (HX, HY)], 1043, 1064, .33)
def anim(f):
    t = f if f < 500 else f - N; C.ARM_L = .27; [on(q.root, 0) for q in ST]; [s.set(((0, 0, 0), (0, 0, 1)), .01, vis=False) for s in STR]; on(BR, 0); [on(q, 0) for q in FO]; [show(q, 0) for q in TW]; on(D.root, 1); dents = [((1, 0, .1), .20, .11), ((-1, 0, .1), .20, .11)]
    # ---------------- hero: squeezing the lump at the lens
    if f <= RUN or f >= 1064:
        s = sq(t); w = ss((f - 14) / 6) * (1 - ss((f - 56) / 8)) if f < 100 else 0; s = s * (1 - .75 * w) + .75 * bump(f, KIDS + 1, 9) * (f < 100); tl = .12 * math.sin(TAU * t / 54) * (1 - w) - .20 * bump(f, 30, 14); L = V((HX + .015 * math.sin(TAU * t / 54), HY - .40 - .05 * s, .655 + .012 * s)); sx = .98 - .30 * s; hw = .168 * sx * .90
        ex = pick(f, "dl_joy", (12, "grin"), (19, "pt_huh"), (33, "rm_puzzle"), (KIDS, "shock"), (59, "ip_sly")) if f < 500 else "dl_joy"; bb = .012 * s
        D.at(L, (0, tl * .5, 0)); D.shape((sx, 1 + .16 * s, 1 + .13 * s), 1.2 + .5 * math.sin(TAU * t / 54), .07, dents + [((.25, -1, .35), .16, -.10 * s), ((-.2, -.3, 1), .14, -.12 * s)])
        KD.at(HX, HY, 0); KD.pose(f, ex, nb=True, armL=L + V((hw + .012, -.045, .03)), armR=L + V((-hw - .012, -.045, .03)), poles={"L": (.55, .10, -.35), "R": (-.55, .10, -.35)}, head_tilt=tl, head_nod=.10 * w - .05 * s, head_yaw=.10 * math.sin(TAU * t / 54), bob=bb, breathe=False)
    # ---------------- dash to the wall, slap, rub
    elif f < 500:
        x, z, sk = strokes(f); lw = V((x, YW - .085, z)); hit = ss((f - SLAP + 5) / 5); p = GR1.pos(GR1.dist(f)); back = ss((f - 104) / 8); step = .30 * ss((f - SLAP - 8) / 14) * (1 - back) - .10 * back
        cr = V((p.x + .20, p.y - .30, .72)); cr = lerpv(V((HX, HY - .40, .675)), cr, ss((f - RUN) / 6)); wind = cr + V((.05, .05, .30)) * ss((f - 76) / 6); L = wind.lerp(lw, hit); flat = ss((f - SLAP + 1) / 2); r_ = bump(f, SLAP + 1, 5)
        L = L.lerp(V((KX - .05 + step + .22, KY - .32, .66)), back); flat *= 1 - back; hit *= 1 - .5 * back
        D.at(L, (0, .5 * math.sin(f * .7) * flat, 0)); D.shape((lerp(.80, .92 + .10 * r_, flat), lerp(1., .52 - .06 * r_, flat), lerp(1., .90 + .10 * r_, flat)), 1.2 + f * .15 * flat, .07, dents if flat < .5 else [((-.3, -1, 0), .16, .20)])
        a1 = V(L + V((.13, -.03, .02))).lerp(L + V((.02, -.095, .0)), flat); a2 = L + V((-.13, -.03, .02)); a2 = V(a2).lerp(V((p.x + step - .20, p.y - .12, .60 + .03 * math.sin(f * .8))), hit * (1 - back))
        k = dict(expr=pick(f, "ip_sly", (72, "laugh"), (SLAP, "dl_joy")), nb=True, armL=a1, armR=a2, head_yaw=-.75 * hit, head_tilt=.10 * math.sin(f * .5) * hit)
        if f < SLAP: GR1.go(KD, f, 0, 128, turn=8, **k)
        else: wk(KD, f, KX - .05 + step, KY, 128, step, max(bump(f, SLAP + 15, 9), bump(f, 108, 5)), .2, **{**k, "lean": .04})
        WL.wipe(sk); burst(TW, f, SLAP + 1, (KX + .52, YW - .20, .98), .16, .34, .055, 12); burst(TW, f, SLAP + 15, (KX + .60, YW - .16, 1.0), .10, .30, .05, 12) if f > SLAP + 14 else None
    if f < 500: DA.at(0, 0, 0, -30); DA.pose(f, 'neutral')
    if f <= RUN: WL.wipe([])
    # ---------------- second part
    if f >= 889:
        x, z, sk = strokes(200); WL.wipe(sk); q = math.sin((f - 890) * .42); lx = KX + .42 + .16 * q; lz = .92 + .05 * math.cos((f - 890) * .42)
        if f < FALL: L = V((lx, YW - .085, lz)); D.at(L, (0, .5 * q, 0)); D.shape((.92, .52, .92), 1.2 + f * .1, .07, [((-.3, -1, 0), .16, .20)])
        elif f < LAND: u = (f - FALL) / (LAND - FALL); L = V((lerp(KX + .42 + .16 * math.sin((FALL - 890) * .42), DX, u) + .95 * u * (1 - u), lerp(YW - .10, DY, u), .92 + .24 * u * (1 - u) - .82 * u * u)); D.at(L, (u * 5, u, 0)); D.shape((.95, .9, .95), 2, .07)
        elif f < STEP: v = f - LAND; b = math.exp(-v / 4) * math.cos(v * .9); D.at((DX, DY, .108 - .035 * b), (0, 0, .4)); D.shape((1.05 + .22 * b, 1.0 + .2 * b, .66 - .22 * b), 2, .07, floor=-.108 + .035 * b + .036)
        elif f < PULL + 2:
            v = f - STEP; up = ss((f - PULL + 8) / 9); D.at((DX - .03, DY - .02, .085), (0, 0, .4)); D.shape((1.30 - .3 * up, 1.20 - .3 * up, .42 + .30 * up), 2, .13, [((0, .1, 1), .22, .30 * (1 - up))], floor=-.05)
        if f >= STEP + 2: [(q.at((DX + dx, DY + dy, .050), (0, 0, i * 1.3)), on(q.root, 1), q.shape((sx_ * ss((f - STEP - 1) / 4), sy_ * ss((f - STEP - 1) / 4), .22), 1 + i * 2, .22, floor=-.018)) for i, (q, (dx, dy, sx_, sy_)) in enumerate(zip(ST, ((.17, -.24, 1.0, .75), (.40, -.10, .80, .62), (.33, -.34, .55, .50))))]
        # kid at the wall, then round dad, pulls the lump off
        C.ARM_L = .27; lk = ss((f - FALL) / 6)
        if 943 <= f < 1000: GK1.go(KD, f, 30, 35, expr=pick(f, 'ck_awe', (LAND + 2, 'nervous'), (STEP + 1, 'pt_fear'), (978, 'laugh')), nb=True, head_yaw=.12, head_nod=.10, head_tilt=.08 * math.sin(f * .45) * (f > 978), bob=.015 * abs(math.sin(f * .5)) * (f > 978), **(dict(armL=V((1.00, .06, .70)), armR=V((.82, .16, .72))) if f > 970 else {}))
        elif f < 943: hb1 = V((lx + .02, YW - .18, lz)).lerp(V((KX + .28, KY - .30, .66)), lk); KD.at(KX + .20, KY, lerp(128, 30, ss((f - FALL) / 8))); KD.pose(f, pick(f, "dl_joy", (FALL, "pt_ooh"), (LAND + 2, "nervous"), (STEP + 1, "pt_fear"), (978, "laugh")), nb=True, armL=hb1, armR=V((KX - .02, KY - .14, .58)).lerp(V((KX + .10, KY - .24, .78)), ss((f - 976) / 5)), head_yaw=lerp(-.75, .12, lk), head_nod=.22 * lk, head_tilt=.08 * math.sin(f * .45) * (1 if f < FALL or f > 978 else 0), bob=.015 * abs(math.sin(f * .5)) * (f > 978))
        elif f < 1064:
            p2 = V((DX - .03, DY - .02, .11)); g = ss((f - 1026) / 6); pu = ss((f - PULL + 7) / 9); LP = p2.lerp(V((1.10, -.84, .62)), pu)
            if f < 1043: GK2.go(KD, f, 35, 40, expr=pick(f, "ip_sly", (1034, "ck_strain"), (PULL, "dl_joy")), nb=True, armL=None if g < .01 else V((1.02, -.75, .55)).lerp(LP + V((.02, -.06, .02)), g), armR=None if g < .01 else V((.70, -.80, .55)).lerp(LP + V((-.13, -.02, .03)), g), lean=.05 + .42 * g * (1 - pu), head_nod=.10 * g * (1 - pu), z=-.10 * g * (1 - pu), look=0) if g < .01 else (KD.at(1.0, -.60, 40, -.08 * g * (1 - pu)), KD.pose(f, pick(f, "ip_sly", (1034, "ck_strain"), (PULL, "dl_joy")), nb=True, legs=((.10, 0, .08 * g * (1 - pu) / .84), (-.10, 0, .08 * g * (1 - pu) / .84)), armL=V((1.16, -.75, .55)).lerp(LP + V((.05, -.09, .04)), g), armR=V((.80, -.80, .55)).lerp(LP + V((-.13, -.05, .04)), g), lean=.50 * g * (1 - pu)))
            else:
                p = GK3.pos(GK3.dist(f)); u = ss((f - 1043) / 19); LP = V((p.x, p.y, 0)) + V((.14, -.24, .62)).lerp(V((0, -.40, .675)), u); GK3.go(KD, f, 40, 0, expr="dl_joy", nb=True, armL=LP + V((.13, .02, .01)), armR=LP + V((-.13, .02, .01)), poles={"L": (.55, .10, -.35), "R": (-.55, .10, -.35)})
            if f >= PULL - 7: D.at(LP); st = 1 - ss((f - PULL) / 5); D.shape((.92, 1., 1.), 1.2, .07, dents); 
            if PULL - 6 <= f < PULL + 1: [s.set(wavy(LP + V((.05 * (i - 1.5), 0, -.10)), p2 + V((.08 * (i - 1.5), .03 * (i % 2), -.07)), .006, 1, i), .024 * (1 - .75 * pu), tail=.9) for i, s in enumerate(STR)]
        # dad: strolls in, steps into it, pulls, kneels, scrubs
        C.ARM_L = .25; X, Y = DX + .10, DY + .02
        if f < STEP: GD.go(DA, f, -90, -90, expr="happy" if f < STEP - 3 else "grin", nb=True, head_yaw=.62, head_tilt=.09 * math.sin(f * .35))
        elif f < 992:
            v = f - STEP; tug = ss((v - 4) / 5) * (.15 + .05 * math.sin(v * 1.1)) * (1 - ss((f - 986) / 5)); foot = V((DX - .02, DY - .02, .115 + tug)); DA.at(X, Y, -90 + 40 * ss(v / 8)); DA.pose(f, pick(f, "shock", (STEP + 6, "ck_strain"), (982, "pt_scream")), nb=True, legs=((.085, 0, 0), DA.loc(foot)), armL=V((X + .10, Y - .36, .92 + .06 * math.sin(v * .9))), armR=V((X - .16, Y + .34, .92 - .06 * math.sin(v * .9))), lean=-.14 * ss(v / 5), head_yaw=.45, head_nod=.20)
            if tug > .012: [s.set(wavy(foot + V((.035 * (i - 1.5), .012 * (i % 2), .012)), V((DX + .09 * (i - 1.5), DY - .02 + .05 * (i % 2), .10)), .006, 1, i + v), .026 - .055 * tug, tail=.9) for i, s in enumerate(STR)]
        else:
            k = ss((f - 992) / 7); s = math.sin((f - 992) * .85); gr = ss((f - LOVE + 1) / 4); s *= 1 - gr; X2, Y2 = lerp(X, DX + .33, k), lerp(Y, DY + .05, k); hd = V((DX + .27 + .10 * s, DY - .24, .125)); C.ARM_L = .25 + .05 * k; DA.at(X2, Y2, lerp(-50, -8, k), -.27 * k); DA.pose(f, pick(f, "pt_scream", (999, "ck_strain"), (LOVE - 1, "nervous")), nb=True, legs=((.10, .28 * k, .29 * k), (-.10, .28 * k, .29 * k)), lean=.52 * k - .30 * gr, armR=V((X2 - .2, Y2 - .2, .8)).lerp(hd + V((0, 0, .03)), k), armL=V((X2 + .2, Y2 - .2, .8)).lerp(V((X2 + .16, Y2 - .42, .06)), k), head_nod=-.30 * k + .22 * gr, head_tilt=.07 * s)
            on(BR, k > .3); BR.location = hd - V((0, 0, .07)); BR.scale = (min(1, k * 1.5),) * 3
            for i, o in enumerate(FO): u = ((f - 1000 + i * 5) % 20) / 20; on(o, f > 1000 and f < 1052); o.location = (DX + .25 + (.20 if i % 2 else -.20) + .05 * math.sin(i * 3), DY - .28 - .05 * (i // 2), .075); show(o, .8 * math.sin(math.pi * u) if f > 1000 else 0)
    # ---------------- mother
    C.ARM_L = .25; MX, MY = (2.34 if f < 500 else 2.30), .36; w = math.sin(f * .3)
    if f < 500: aw = ss((f - SLAP - 3) / 4); MU.at(MX, MY, -38); MU.pose(f, pick(f, "bored", (SLAP + 2, "shock"), (SLAP + 14, "ck_awe")), nb=True, armL=V((MX + .22, MY - .10, .60)).lerp(V((MX + .16, MY - .24, .96)), aw), armR=V((MX - .20, MY - .16, .62)).lerp(V((MX - .24, MY - .18, .96)), aw), head_yaw=-.25 + .15 * aw, bob=.03 * bump(f, SLAP + 5, 5))
    else:
        cl = 1 - ss((f - FALL) / 6); fo = ss((f - 976) / 8); c = crossed(MU, fo); ap = .05 + .045 * abs(math.sin(f * .5)); MU.at(MX, MY, lerp(-38, -22, fo)); lv = ss((f - LOVE + 1) / 4); tap = max(0, math.sin(f * .55)) * .05 * fo * (1 - lv)
        aL, aR = (V(c["armL"]), V(c["armR"])); kw = dict(poles=c["poles"]) if fo > .3 else {}
        if fo <= .01: aL, aR = V((MX - .06 + ap, MY - .34, .86)).lerp(V((MX + .16, MY - .24, .92)), 1 - cl), V((MX - .06 - ap, MY - .34, .86)).lerp(V((MX - .24, MY - .18, .92)), 1 - cl)
        else: aL, aR = tuple(aL), tuple(aR)
        MU.pose(f, pick(f, "happy", (FALL, "pt_ooh"), (LAND, "worried"), (STEP, "shock"), (978, "angry"), (LOVE - 1, "nervous")), nb=True, armL=aL, armR=aR, legs=((.085, 0, 0), (-.085, -.02, tap)), head_yaw=-.20 * (1 - lv), head_nod=.08 * fo * (1 - lv), head_tilt=.05 * w * lv, **kw)
    MU.ch.root.hide_render = False
    camk(f, K1 if f < 500 else K2, 7, (0, -1.8, .8) if f <= RUN or f >= 1060 else None)
KICKS += [(SLAP + 1, 1.), (LAND, .4), (STEP, .6), (CARPET, .4), (PULL + 1, .3)]
if __name__ == "__main__": run2(anim)
