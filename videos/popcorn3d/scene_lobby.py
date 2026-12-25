# The lobby. 271-357 "Some even told people to leave their popcorn with their coats."   940-1126 "First they rented the seller a spot ... helped keep the lights on."
import os, sys; os.environ["BLIGHT"] = "interior"
from pc2 import *; from pc2 import _em, _hull, _cyl
C2, C3 = 1007, 1063; LAND = 1040; OUT = 1078; ON = 1107
# ---------------- set
YB = 1.95; WL = T.toon("lb_wall", "#ffffff", tex=P.planks("lb_wallp", "#ef8468", "#c25a4c", 5, knots=False, nails=False, grain=.2, size=512), shadow=SH); DADO = T.toon("lb_dado", "#8a2f4a", shadow=SH)
def chk(d, S): n = 4; q = S[0] / n; [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill=("#fff0cf", "#c9584a")[(i + j) % 2]) for i in range(n) for j in range(n)]
f_ = T.box("floor", (16, 7, .1), (0, -1.3, -.05), T.toon("lb_floor", "#ffffff", tex=tex("lb_chk", (1024, 1024), chk), shadow=SH)); T.uv_box(f_, 1.9)
w_ = T.box("bwall", (16, .15, 5), (0, YB + .08, 2.5), WL); T.uv_box(w_, 1.5); T.box("dado", (16, .05, .95), (0, YB, .475), DADO); T.box("dadog", (16, .09, .09), (0, YB - .03, .97), GOLDW); T.box("corn", (16, .24, .22), (0, YB - .08, 3.30), GOLDW)
def poster(d, S, bg, k):
    w, h = S; d.rectangle((0, 0, w, h), fill=bg); d.ellipse((w * .14, h * .12, w * .86, h * .64), fill="#fff0c0")
    if k: d.polygon([(w * (.5 + (.30 if i % 2 == 0 else .13) * math.sin(math.pi * i / 5)), h * .38 - w * (.30 if i % 2 == 0 else .13) * math.cos(math.pi * i / 5)) for i in range(10)], fill="#ffb52e", outline="#2a2240", width=8)
    else: d.rectangle((w * .36, h * .18, w * .64, h * .38), fill="#2a2240"); d.rectangle((w * .26, h * .37, w * .74, h * .41), fill="#2a2240"); d.ellipse((w * .35, h * .39, w * .65, h * .60), fill="#fffaf0", outline="#2a2240", width=8)
    for i in range(3): d.rounded_rectangle((w * (.16 + .05 * i), h * (.72 + .07 * i), w * (.84 - .05 * i), h * (.75 + .07 * i)), 10, fill="#fff3cf")
for i, (x, bg) in enumerate(((-1.05, "#2f6fb0"), (1.75, "#6a3f9a"), (-1.70, "#2f8f6a"))): T.box(f"pf{i}", (.62, .05, .86), (x, YB - .02, 1.80), GOLDW); picture(f"po{i}", tex(f"lb_po{i}", (400, 560), lambda d, S, bg=bg, i=i: poster(d, S, bg, i % 2)), .52, .76, (x, YB - .055, 1.80), c=W, d=.02)
for i, x in enumerate((.35,)): sconce(f"sc{i}", x, YB, 2.0)
drape("dl", -.62, -.10, YB - .12, .0, 3.2, 3); drape("dr", .86, 1.36, YB - .12, .0, 3.2, 3)
# garland of bulbs
GB = []; GP = [(-1.9, 2.95), (-.55, 2.62), (.65, 2.62), (2.1, 2.95)]
for s, (a, b) in enumerate(zip(GP, GP[1:])):
    pts = [V((lerp(a[0], b[0], i / 10), YB - .55, lerp(a[1], b[1], i / 10) - .20 * math.sin(math.pi * i / 10))) for i in range(11)]
    for i, (p, q) in enumerate(zip(pts, pts[1:])): rod(f"gw{s}{i}", p, q, .010, INKT, c="noline"); GB.append(bulb(f"gb{s}{i}", p - V((0, 0, .055)), .042))
# coat check, in the middle of x = -3.0
KX = -3.0; WD = sf("wood", "#b0673a"); WD2 = sf("wood2", "#d98f4e"); box("kc", 1.10, .42, .80, (KX + .55, .62, .40), WD, .02, c=W); box("kct", 1.20, .52, .06, (KX + .55, .62, .83), WD2, .015, c=W); box("kcp", .84, .03, .56, (KX + .55, .40, .40), WD2, .01, c=W)
def nopop(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff3cf"); r = w * .40; c = w / 2; d.polygon([(w * .36, h * .46), (w * .64, h * .46), (w * .59, h * .76), (w * .41, h * .76)], fill="#e2332f", outline="#2a2240", width=6)
    for i, x in enumerate((.40, .50, .60, .45, .55)): y = .42 if i < 3 else .33; d.ellipse((w * (x - .07), h * (y - .07), w * (x + .07), h * (y + .07)), fill="#fffaf0", outline="#2a2240", width=5)
    d.ellipse((c - r, c - r, c + r, c + r), outline="#d8232c", width=34); d.line((c - r * .68, c - r * .68, c + r * .68, c + r * .68), fill="#d8232c", width=34)
picture("nop", tex("lb_nopop", (500, 500), nopop), .46, .46, (KX + .55, .378, .41), c=W, d=.02)
RZ_ = 1.46; YR = 1.52
for i, x in enumerate((-4.35, -1.95)): o = rod(f"rp{i}", V((x, YR, 0)), V((x, YR, RZ_ + .06)), .028, GLD, c="noline"); _hull(o, .008, taper=0)
o = rod("rr", V((-4.35, YR, RZ_)), V((-1.95, YR, RZ_)), .022, GLD, c="noline"); _hull(o, .008, taper=0)
def hanger(n, par): A(par, torus(n + "h", .030, .007, (0, 0, -.022), (math.pi / 2, 0, 0), IRONP, c="noline", seg=18, rs=6), .004); [A(par, rod(f"{n}a{s}", V((0, 0, -.05)), V((s * .13, 0, -.12)), .010, WOODP, c="noline"), .004) for s in (-1, 1)]
def coat(n, x, col, L=.72):
    e = _em(n); e.location = (x, YR, RZ_); hanger(n, e); m = sf("ct" + col[1:], col); A(e, loft(n + "b", [(0, -.10, .05, .045), (0, -.13, .135, .062), (0, -.22, .15, .075), (0, -.45, .145, .080), (0, -L, .185, .095)], m), .009)
    for s in (-1, 1): q = loft(f"{n}s{s}", [(0, 0, .050, .045), (0, -.40, .048, .044)], m); q.location = (s * .155, -.01, -.16); q.rotation_euler = (0, -s * .10, 0); A(e, q, .007)
    for i in range(3): A(e, _cyl(f"{n}k{i}", .015, .012, (0, -.082 - .006 * i, -.28 - .12 * i), GOLD, (math.pi / 2, 0, 0)), .003)
    return e
CO = [coat(f"co{i}", x, c, l) for i, (x, c, l) in enumerate(((-4.05, "#4a6fb0", .80), (-3.66, "#c9803a", .72), (-2.62, "#3f8f6a", .76), (-2.28, "#a8405a", .80)))]
SLOT = V((-3.16, YR, RZ_))
# the spot for rent
SP = V((.62, .30, 0)); [setattr(o, "location", SP + V((0, 0, z))) for o, z in ((T.cyl("spg", .80, .03, (0, 0, 0), GOLDW, seg=56), .012), (T.cyl("spr", .73, .03, (0, 0, 0), T.toon("lb_red", "#d02a3a", shadow=SH), seg=56), .020))]
finish_uv()
# ---------------- cast and props
O = owner(); S = seller(); L = lady(); AT = Act(Char("at", shirt="#6a3d9c", hair="#2b211e", hair_style="none"), 8); peak_cap(AT.ch, "#6a3d9c", "#ffc23a", "#2a1a40"); G1 = guest("g1", 12, "#4f8fe0", "#3a2a30"); G2 = guest("g2", 20, "#ff9a2e", "#e2b84a")
CT = Cart("ct"); MC = Machine("mc"); FL = Fly("fl", 26); BG = popbag("bg", 1.35); BGS = [popbag(f"bq{i}", 1.1) for i in range(3)]; HG = _em("hg"); hanger("hg", HG); PF = puffs(9); ST = [star(f"st{i}", "#ffe04a") for i in range(6)]; [_hull(o, .10, taper=0.) for o in ST]
HK = _em("hk"); [A(HK, rod(f"hk{s}", V((s * .085, 0, -.105)), V((s * .092, 0, -.235)), .006, INKT, c="noline"), 0) for s in (-1, 1)]
def coin(n): e = _em(n); A(e, _cyl(n + "a", .052, .018, (0, 0, 0), GOLD, (math.pi / 2, 0, 0)), .006); q = star(n + "s", "#fff0a0"); q.scale = (.030,) * 3; q.location = (0, -.012, 0); q.parent = e; return e
CN = [coin(f"cn{i}") for i in range(3)]; SHD = T.cyl("shd", 1, .006, (0, 0, 0), T.flat("lb_shd", "#2a1838", 1.0, .45), c="noline", seg=40); SHD.visible_shadow = False
KEY0 = sun.data.energy; WN = [n for n in sc.world.node_tree.nodes if n.bl_idname == "ShaderNodeBackground"]; WS = [n.inputs["Strength"].default_value for n in WN]
def light(k): sc.view_settings.exposure = 1.9 * (min(k, 1) - 1); sun.data.energy = KEY0 * k; [setattr(n.inputs["Strength"], "default_value", w * (.45 + .55 * k)) for n, w in zip(WN, WS)]
def hold(o, a, s, off=(0, 0, 0), k=1.0): o.location = a.ch.hand_world(s) + V(off); show(o, k)
def anim(f):
    for o in [BG, *BGS, HG, HK, *PF, *ST, *CN, SHD]: show(o, 0)
    FL.reset(); light(1.0); [a.hide() for a in (O, S, L, AT, G1, G2)]; CT.roll(9, 0); MC.root.location = (12, 0, 0); w = math.sin(f * .33); [lit(b, (i + f // 6) % 3 != 0) for i, b in enumerate(CT.bulbs)]; [lit(b, f >= ON) for b in GB]
    if f < 400:                               # leave their popcorn with their coats
        g1, h0, h1 = 315, 327, 337; LX, LY = -3.52, .42; AX, AY = -2.86, 1.06; tr = ss((f - g1 - 4) / 8) * (1 - ss((f - h1 - 2) / 7)); go = ss((f - 296) / 8)
        mid = V((-3.13, .52, 1.00)); top = SLOT + V((.06, -.02, -.20)); pt = ss((f - 281) / 5) * (1 - ss((f - 300) / 5))
        lh = key(f, (296, V((-3.38, .12, .80))), (308, mid), (g1 + 2, mid), (g1 + 12, V((-3.60, .20, .92)))); bk = ss((f - g1 - 5) / 12); LX -= .26 * bk; L.at(LX, LY, lerp(30, 62, go)); sad = f > g1 + 2; st_ = V((LX + .35, LY, 0)); lf = .05 * math.sin(math.pi * bk)
        L.pose(f, "smile" if f < 284 else "pt_huh" if f < 298 else "bs_beg", nb=f >= 284, armL=lh, armR=V((-3.58, .10, .66)) if not sad else lh.lerp(V((-3.68, .10, .90)), .75), head_tilt=.05 * w + .08 * sad, lean=.05 * go, head_nod=.06 * sad, squash=1 - .02 * sad, legs=((.085, 0, lf * (bk < .5)), (-.085, 0, lf * (bk >= .5))))
        ah = key(f, (278, V((AX - .20, AY - .26, .74))), (284, V((AX - .16, AY - .34, 1.02))), (300, V((AX - .16, AY - .34, 1.00))), (308, mid + V((.05, .10, 0))), (g1 + 2, mid + V((.05, .10, 0))), (h0 - 4, V((AX - .32, AY + .02, 1.02))), (h1, top), (h1 + 3, top), (h1 + 11, V((AX - .22, AY - .20, .74))))
        AT.at(AX + .17 * ss((f - h1 - 2) / 8), AY + .06 * tr, lerp(-28, -118, tr)); AT.pose(f, "neutral" if f < 281 else "bored" if f < h1 + 4 else "smug", armR=ah, armL=V((AX + .20, AY - .22, .70)), head_tilt=.04 * w, head_yaw=.0)
        sw = 0
        if f < g1: BG.location = L.ch.hand_world("L") + V((.02, -.03, -.10))
        elif f < h1: BG.location = AT.ch.hand_world("R") + V((0, -.05, -.10)); BG.location = BG.location.lerp(SLOT + V((0, -.01, -.40)), ss((f - h1 + 5) / 5))
        else: n = f - h1; sw = .34 * math.exp(-n / 13) * math.sin(n * .45); BG.location = SLOT + V((-.40 * math.sin(sw), -.01, -.40 * math.cos(sw)))
        show(BG, 1.35); BG.rotation_euler = (0, sw, 0)
        for i, c in enumerate(CO): n = f - h1; c.rotation_euler = (0, .05 * math.sin(f * .07 + i) + (.10 * math.exp(-max(0, n) / 10) * math.sin(n * .5 + i) if n > 0 else 0), 0)
        if f >= h1: HG.location = SLOT; HK.location = SLOT; show(HG, 1); show(HK, 1); HG.rotation_euler = HK.rotation_euler = (0, sw, 0)
        for i, o in enumerate(ST[:4]): u = (f - 340 - i) / 13; a = 1.6 * i + .4; o.location = SLOT + V(((.18 + .16 * u) * math.cos(a), -.16, -.28 + (.18 + .16 * u) * math.sin(a))); show(o, .060 * math.sin(math.pi * max(0, min(1, u))))
        fk = lambda: V((-3.1, .8, 1)); cams(f, [(271, 0, 330, (-2.55, -4.4, 1.50), (-2.98, .8, 1.04), 45, (-2.95, -4.0, 1.35), (-3.05, .8, 1.04), 45, -1.5, 4.5, fk, .25), (322, 18, 358, (-3.05, -4.3, 1.34), (-3.14, .9, 1.06), 46, (-3.14, -4.0, 1.30), (-3.18, 1.0, 1.08), 46, 1.0, 4, lambda: V((-3.1, 1.2, 1)), .2)]); return
    if f < C2:                                # "First they rented the seller a spot in the lobby."
        u = max(0, min(1, (f - 932) / 37)); q = 1 - (1 - u) ** 1.7; x = lerp(-1.75, .74, q); d = x + 3; m = 1 - ss((f - 966) / 4); CT.roll(x, .30, .012 * math.sin(d * 9) * m, 1 - .04 * bump(f, 971, 4)); tn = ss((f - 973) / 8); SX = x - 1.0
        if f < 973: walk(S, f, SX, .30, 90, d, m, expr="grin", nb=True, armL=CT.grip(1), armR=CT.grip(-1), lean=.10 * m + .03)
        OX, OY = -.90, -.12; a_, b_ = 984, 991; mid = V((-.58, -.02, .92))
        if f >= 973:
            sh = key(f, (973, CT.grip(-1)), (980, V((-.42, .02, .86))), (a_, mid), (b_, mid), (b_ + 7, V((-.45, -.02, .66)))); S.at(SX, .30, lerp(90, -38, tn)); S.pose(f, "grin", nb=True, armR=sh, armL=V(CT.grip(1)).lerp(V((SX + .22, .16, .62)), tn), head_tilt=.06 * w)
        rc = ss((f - 976) / 6); oh = V((OX + .22, OY - .16, .66)).lerp(mid + V((-.03, -.02, -.05)), rc).lerp(V((OX + .20, OY - .26, 1.00)), ss((f - b_ - 1) / 7)); pt = bump(f, 958, 14)
        if f < 973: walk(O, f, x - 1.64, lerp(.10, OY, ss((f - 950) / 18)), 90 - 34 * ss((f - 964) / 9), d + .2, m, expr="smug", nb=False, armL=(.17, -.10, .62 + .03 * w), armR=(-.17, .02, .62 - .03 * w))
        else: O.at(OX, OY, lerp(56, 48, rc) - 22 * ss((f - b_ - 3) / 6)); O.pose(f, "smug" if f < b_ else "dl_joy", nb=f >= b_, armL=oh, armR=V((OX - .17, OY + .02, .60)), head_tilt=.05 * w)
        c = CN[0]
        if 978 <= f < b_ - 2: hold(c, S, "R", (0, -.04, .05), 1.35 * min(1, (f - 977) / 3))
        elif f >= b_ - 2: hold(c, O, "L", (0, -.04, .05), 1.35)
        c.rotation_euler = (0, 0, .5 * math.sin(f * .3))
        for i, o in enumerate(ST): u = (f - 970 - i % 2) / 14; a = math.tau * i / 6; o.location = V((SP.x + .1, -.20, 1.0)) + V(((.55 + .3 * u) * math.cos(a), 0, (.55 + .3 * u) * math.sin(a))); show(o, .08 * math.sin(math.pi * max(0, min(1, u))))
        FL.burst(f, 971, CT.mouth() + V((0, -.2, .1)), range(14), v=.028, vz=.08, floor=.04, seed=2); FL.burst(f, 994, CT.mouth() + V((0, -.2, .1)), range(14, 26), v=.022, vz=.07, floor=.04, seed=5)
        fk = lambda: V((-.2, .1, 1)); cams(f, [(940, 0, C2, (.35, -6.4, 1.60), (.02, .3, 1.08), 47, (-.25, -5.9, 1.30), (.04, .3, 1.04), 47, 1.4, 5, fk, .3)]); return
    # ================================================================ the machine
    MX, MY = .55, .55; t = f - LAND
    if f < C3:                                # "Then they bought their own machine."
        u = max(0, min(1, (f - LAND + 13) / 13)); z = 4.4 * (1 - u * u) if t < 0 else 0; z += 9 * (u <= 0); sq = 1 - .16 * math.exp(-t / 3.2) * math.cos(t * .9) if t >= 0 else 1.04; MC.root.location = (MX, MY, z); MC.root.scale = (sq ** -.5, sq ** -.5, sq); [lit(b, t > 6 and (i + f // 5) % 2 == 0) for i, b in enumerate(MC.bulbs)]
        SHD.location = (MX, MY - .05, .042); SHD.scale = (.72 * u, .42 * u, 1) if t < 0 else (0, 0, 0); pose_puffs(PF, (MX, MY - .15, .12), .95, t / 20, .12)
        FL.burst(f, LAND, (MX, MY - .35, 1.45), range(26), v=.045, vz=.10, floor=.04, seed=6); jp = .13 * math.sin(math.pi * max(0, min(1, t / 9))); lk = ss((f - 1016) / 6) * (t < 2); gl = ss((t - 8) / 6)
        O.at(-.62, -.05, lerp(22, 14, gl), jp); O.pose(f, "smug" if f < 1016 else "gr_awe" if t < 1 else "pt_scream" if t < 8 else "dl_joy", nb=True, armL=tuple(V((.18, -.06, .60)).lerp(V((.28, -.16, 1.04 + .03 * w)), max(gl, ss((t) / 3) * (t >= 0)))), armR=tuple(V((-.18, -.06, .60)).lerp(V((-.28, -.10, 1.08 - .03 * w)), max(gl, ss(t / 3) * (t >= 0)))), head_nod=-.26 * lk, legs=((.09, 0, .05 * (jp > .01)), (-.09, 0, .05 * (jp > .01))), head_tilt=.06 * w * gl)
        fk = lambda: V((0, .1, 1)); cams(f, [(C2, 0, 1036, (-.35, -5.4, 1.30), (-.10, .3, 1.22), 47, (-.20, -5.5, 1.15), (.0, .3, 1.30), 47, -1.6, 5, fk, .1), (1034, 10, C3, (.30, -5.7, 1.40), (.12, .3, 1.12), 47, (.12, -5.2, 1.28), (.12, .3, 1.10), 47, 1.2, 5, fk, .1)]); return
    # "And the snacks helped keep the lights on."
    MC.root.location = (MX - .30, MY + .10, 0); MC.root.scale = (1, 1, 1); MX -= .30; on = f >= ON; k = 1.0
    if f >= OUT and not on: fl = {0: .3, 1: .3, 2: 1., 3: .9, 4: .3, 5: .3, 6: .7}.get(f - OUT, .26); k = fl
    if on: k = min(1.12, .7 + .14 * (f - ON)) if f < ON + 8 else 1.05
    light(k); [lit(b, (on and ((i + f // 5) % 3 != 0 or f < ON + 8)) or (not on and k > .6)) for i, b in enumerate(MC.bulbs)]; [lit(b, on and f >= ON + i // 6) for i, b in enumerate(GB)]
    dark = not on and k < .6; cheer = ss((f - ON - 1) / 6); lookup = ss((f - OUT - 2) / 6) * (1 - ss((f - ON - 14) / 6)); hop = .05 * abs(math.sin((f - ON) * .33)) * cheer
    O.at(MX - .86, -.02, 20, hop); O.pose(f, "smile" if f < OUT else "pt_fear" if not on else "laugh", nb=True, armL=tuple(V((.18, -.08, .60)).lerp(V((.29, -.12, 1.10 + .02 * w)), cheer)), armR=tuple(V((-.18, -.08, .60)).lerp(V((-.29, -.12, 1.10 - .02 * w)), cheer)), head_nod=-.20 * lookup, head_tilt=.05 * w)
    for i, (a, x, y, yw) in enumerate(((L, MX + .44, -.40, -16), (G1, MX + .94, -.14, -26))):
        per = 24; u = ((f + 11 * i) % per) / per; dip, m_ = V((-.10, -.32, .92)), V((-.05, -.33, 1.02)); h = dip.lerp(m_, ss(u / .35)) if u < .5 else m_.lerp(dip, ss((u - .5) / .3)); a.at(x, y, yw, hop * .7); a.pose(f, "pt_huh" if dark and f < OUT + 12 else "grin" if on else ("bs_chewa", "bs_chewb")[f // 5 % 2] if u > .4 else "bs_want", nb=True, armL=(.06, -.27, .72), armR=tuple(h if not on else V((-.10, -.32, .92)).lerp(V((-.28, -.14, 1.06 + .03 * w)), cheer)), head_nod=.05 * math.sin(f * .8 + i) * (not on) - .12 * lookup, head_tilt=.05 * math.sin(f * .2 + i)); hold(BGS[i], a, "L", (0, -.05, -.09), 1.1)
    # snacks sell: coins hop from the customers to the owner
    for i, c in enumerate(CN):
        u = (f - 1076 - 9 * i) / 14
        if 0 < u < 1: p = V((MX + .18, -.55, .95)).lerp(V((MX - .66, -.22, .72)), u); p.z += .50 * math.sin(math.pi * u); c.location = p; show(c, 1.35 * min(1, u * 8, (1 - u) * 8)); c.rotation_euler = (0, u * 9, .3)
    FL.burst(f, ON, (MX, MY - .30, 1.50), range(26), v=.035, vz=.09, floor=.04, seed=8)
    for i, o in enumerate(ST): u = (f - ON - i % 3) / 16; o.location = V((MX - .9 + .36 * i, .1, 2.15 + .18 * (i % 2))); show(o, .10 * math.sin(math.pi * max(0, min(1, u)))); o.rotation_euler = (0, u, 0)
    fk = lambda: V((MX, 0, 1)); cams(f, [(C3, 0, 1100, (MX + .45, -5.9, 1.35), (MX, .2, 1.12), 47, (MX + .10, -5.6, 1.25), (MX, .2, 1.14), 47, -1.4, 5, fk, .1), (1096, 22, 1128, (MX - .1, -6.2, 1.20), (MX, .2, 1.34), 47, (MX - .25, -6.4, 1.15), (MX, .2, 1.40), 47, 1.0, 6, fk, .1)])
KICKS += [(971, .3), (LAND, 1.1), (ON, .4)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim)
