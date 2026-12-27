# The kitchen in the mud-brick house. 259-388 "Purple tasted fine. But the color turned the soup into SWAMP WATER."
# 259 = behind the mud wall that scene_asia slid in front of the lens; 388 = the lens is over the brown soup (scene_holland begins on brown soil).
import os; os.environ["BLIGHT"] = "hearth"
from adobe import *; from adobe import _em, _hull, _cyl, _solid
BITE, J0, TURN, SWAMP, WATER = 275, 299, 311, 346, 367; YW = 2.5; PZ = .36; SZ = .80; PC = V((0, .42, SZ))
# ---------------- room
o = T.box("wl", (12, .2, 4.4), (0, YW + .1, 2.2), MUD3, c="noline"); T.uv_box(o, 1.8); floor("fl", -6, 6, -6, YW + .1, tn("sp_fl", "#ffffff", tex=tex("sp_fl", (1024, 1024), lambda d, S: soilpaint(d, S, "#b87850", "#a86a46", "#c88a60"))))
[ib(f"bm{i}", .17, 7., .20, (-3.2 + 1.05 * i, -.9, 3.30), BEAM, .02, .012) for i in range(7)]; ib("bmx", 12, .22, .22, (0, YW - .06, 3.10), BEAM, .02, .012)
ib("skb", 12, .10, .34, (0, YW - .02, .15), MUD, .03, .010)
def view(d, S): w, h = S; grad(d, S, ((0, "#1f7ee8"), (.5, "#b8e4ff"), (1, "#ffeccc"))); mountains(d, (w, int(h * 1.25))); d.rectangle((0, h * .80, w, h), fill="#8cc850"); [d.rectangle((0, h * (.84 + .06 * i), w, h * (.855 + .06 * i)), fill="#5fa03c") for i in range(3)]
arched("wn0", 1.0, 1.16, .16, MUD2, None, (-1.28, YW - .03, 1.02), .012); arched("wn1", .80, 1.00, .10, mk("wnd", "#7a4438"), None, (-1.28, YW - .085, 1.09), .008); ic = None
o = pic("wnv", tex("sp_view", (640, 800), view), .66, .80, (-1.28, YW - .15, 1.51)); lattice("wnl", [(-1.64, -1.59), (-1.30, -1.26), (-.97, -.92)], [(1.07, 1.12), (1.49, 1.53), (1.90, 1.95)], YW - .20, YW - .11, BEAM, .009)
def rug(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#c8323f"); d.rectangle((26, 26, w - 26, h - 26), outline="#ffd27a", width=14); d.rectangle((56, 56, w - 56, h - 56), fill="#24548f")
    for j in range(3):
        y = h * (j + .5) / 3; [d.polygon([(w / 2, y - r), (w / 2 + r * 1.25, y), (w / 2, y + r), (w / 2 - r * 1.25, y)], fill=c) for r, c in ((120, "#ffd27a"), (98, "#c8323f"), (62, "#fff0d0"), (34, "#2fa89a"))]
    for i in range(12): [d.polygon([(x, h * (i + .5) / 12 - 14), (x + 16, h * (i + .5) / 12), (x, h * (i + .5) / 12 + 14), (x - 16, h * (i + .5) / 12)], fill="#ffd27a") for x in (82, w - 82)]
pic("rug", tex("sp_rug", (640, 860), rug), .98, 1.32, (1.62, YW - .06, 1.70), toon_=True, d=.03); hrod("rgr", V((1.05, YW - .08, 2.40)), V((2.19, YW - .08, 2.40)), .026, BEAM, .009)
ib("shf", 1.15, .28, .06, (.02, YW - .14, 1.98), BEAM, .012, .009)
def jar_(n, x, y, z, r, h, c): lth(n, [(0, 0), (r * .60, 0), (r * .95, h * .35), (r, h * .55), (r * .80, h * .78), (r * .45, h * .90), (r * .52, h), (r * .40, h), (r * .34, h * .90), (0, h * .86)], mk("jr" + c[1:], c, shade=(.60, .48, .68), gloss=.25), (x, y, z), .009, None, 32)
for i, (x, r, h, c) in enumerate(((-.40, .10, .27, "#2f9ab0"), (-.14, .08, .20, "#d8583a"), (.12, .11, .30, "#f0a83a"), (.38, .09, .22, "#3f7fd0"))): jar_(f"js{i}", x, YW - .15, 2.012, r, h, c)
jar_("jf0", -1.95, 1.95, 0, .30, .78, "#d8683a"); jar_("jf1", 2.15, 1.75, 0, .30, .80, "#2f9ab0"); jar_("jf2", -2.5, 1.7, 0, .24, .60, "#f0a83a")
hrod("hgr", V((-.62, YW - .26, 2.86)), V((.74, YW - .26, 2.86)), .022, BEAM, .008)
for i in range(6): e = plant(f"hg{i}", "pypyyp"[i], None, .62); e.location = (-.50 + .22 * i, YW - .30, 2.62 - .03 * (i % 2)); e.rotation_euler = (0, .05 * (-1) ** i, i)
block("fw", -2.45, -1.25, 0, 1.5, .5, 4.2, MUD, None, .10, .02)
# ---------------- hearth, pot, ledge
block("st", 0, .42, 0, 1.24, 1.0, PZ + .02, MUD2, None, .07, .014); arched("sth", .62, .30, .06, DARKW, None, (0, -.09, .0), .010)
FL = [(T.ell(f"fl{i}", (.055, .02, .11), (-.20 + .10 * i, -.135 - .008 * (i % 2), .02), T.flat("flm" + "ab"[i % 2], ("#ff8a1f", "#ffd23f")[i % 2]), c="noline", seg=14, rings=12), i) for i in range(5)]; [setattr(o, "visible_shadow", False) for o, i in FL]; GLO = glow("hgl", (0, -.20, .16), .62, "#ff9a3a", .5)
COP = mk("cop", "#e0783a", shade=(.62, .44, .60), gloss=.7); lth("pt", [(0, 0), (.27, 0), (.40, .10), (.455, .26), (.450, .42), (.448, .47), (.485, .50), (.485, .53), (.43, .53), (.41, .48), (.41, .38), (0, .30)], COP, (0, .42, PZ), .013, None, 64)
for s in (-1, 1): tubeobj(f"pth{s}", [V((s * .44, .34, PZ + .40)), V((s * .55, .34, PZ + .43)), V((s * .56, .42, PZ + .44)), V((s * .55, .50, PZ + .43)), V((s * .44, .50, PZ + .40))], .020, BEAM, .008)
def fl_(n, c): return T.flat(n, c)
SOU, SOL, SOD = fl_("soup", "#ffb42e"), fl_("soupl", "#ffd670"), fl_("soupd", "#e8942a"); sd = lathe("sou", [(0, -.02), (.43, -.02), (.43, .0), (0, .0)], SOU, "noline", 56); sd.location = PC; sd.visible_shadow = False
def setc(m, c): next(n for n in m.node_tree.nodes if n.bl_idname == "ShaderNodeEmission").inputs["Color"].default_value = c
SW = _em("sw"); SW.location = PC + V((0, 0, .004))
for i, (r, a, l, m) in enumerate(((.33, 0, 1.9, SOL), (.24, 2.4, 1.7, SOD), (.15, .7, 2.2, SOL), (.34, 3.2, 1.3, SOD), (.24, 5.0, 1.0, SOL))): q = tubeobj(f"sw{i}", [V(((r + .02 * t / 12) * math.cos(a + l * t / 12), (r + .02 * t / 12) * math.sin(a + l * t / 12), 0)) for t in range(13)], .008, m, 0, SW, 6); q.scale = (1, 1, .5); q.visible_shadow = False
BUB = [T.ell(f"bu{i}", (1, 1, .85), (0, 0, 0), SOL, c="noline", seg=18, rings=12) for i in range(8)]; [_hull(o, .13, taper=0) for o in BUB]
LX, LY = 1.03, .42; block("lg", LX, LY, 0, .82, .50, .78, MUD, None, .06, .014); ib("lgb", .86, .54, .045, (LX, LY, .795), BEAM, .012, .009)
lth("stool", [(0, 0), (.24, 0), (.22, .30), (.25, .32), (.25, .36), (0, .36)], BEAM, (-.08, 1.52, 0), .010, None, 32)
finish_uv()
# ---------------- cast
FA, FB, CA = farmA(), farmB(), childA(); PCs = [Car(f"d{i}", "p", 5 + 9 * i) for i in range(3)]; FG = Frog("fg"); fr_ = merged("fgl", frond(.24, .14, 4, .9), LEAF, "noline"); fr_.parent = FG.root; fr_.location = (.05, .02, .19); fr_.rotation_euler = (0, 1.25, .5); _hull(fr_, .007, taper=0)
MC = plant("mc", "p", None, .74)
MB = bitten("mb", "p", -.36, .74)
def spn(n):
    e = spoon(n, .82); q = lathe(n + "sp", [(0, -.03), (.094, -.02), (.094, -.012), (0, -.012)], SOU, "noline", 28); q.location = (.40, 0, 0); q.scale = (1.12, 1, 1); q.parent = e; return e
SA, SB = spn("sa"), spn("sb"); DR = [T.ell(f"dr{i}", (.016, .016, .024), (0, 0, 0), SOU, c="noline", seg=12, rings=10) for i in range(4)]; [_hull(o, .005, taper=0) for o in DR]; SPL = [Clods(f"q{'abc'[i]}", 10, .026, SOU) for i in range(3)]
GB = Go([(1.95, 1.62), (1.1, 1.45), (.50, 1.16)], 306, 334, .30)
KS = [(258, (-2.45, -2.45, 1.45), (-2.45, .5, 1.25), 43), (265, (-1.55, -2.6, 1.5), (-1.25, .8, 1.10), 43), (277, (-.56, -2.55, 1.66), (-.40, .9, 1.02), 43), (296, (.26, -4.0, 2.10), (.27, .6, .92), 43), (318, (.24, -3.9, 2.15), (.22, .6, .92), 43), (336, (.04, -3.10, 2.08), (.02, .6, .95), 43), (350, (0, -2.72, 1.98), (0, .6, .97), 43), (372, (0, -2.50, 1.92), (0, .6, .97), 43), (380, (0, -1.35, 1.95), (0, .48, .88), 43), (389, (0, .02, 1.27), (0, .43, .80), 44)]
KICKS += [(J0 + 10, .3), (J0 + 17, .3), (J0 + 24, .4), (SWAMP + 1, .8), (WATER, .5)]
def aimx(d): return V(d).to_track_quat("X", "Z").to_euler()
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(D2(a.yaw), 3, "Z") @ (V(p) * a.ch.scale)
def anim(f):
    C.ARM_L = .27; [c.reset() for c in SPL]; k = fade(f, TURN, 344); col = lambda a, b: mixcol(a, b, k); setc(SOU, col("#ffb42e", "#66364e")); setc(SOL, col("#ffd670", "#8a5566")); setc(SOD, col("#e8942a", "#4a2640"))
    SW.rotation_euler = (0, 0, f * .045)
    for o, i in FL: o.scale = (1 + .12 * math.sin(f * .7 + i * 2), 1, 1.0 + .35 * math.sin(f * .55 + i * 1.7)); 
    GLO.scale = (.62 * (1 + .06 * math.sin(f * .6)),) * 3
    for i, o in enumerate(BUB):
        t = f / 23. + i * .37 + .11 * (i % 3); n = int(t); u = t - n; r = random.Random(n * 13 + i); a = r.uniform(0, TAU); q = r.uniform(.08, .34); R_ = r.uniform(.020, .034) + .022 * k; s = eo(u / .8, 2) if u < .86 else 1 - (u - .86) / .14; o.location = PC + V((q * math.cos(a), q * math.sin(a), .002)); s *= 1 - (fade(f, SWAMP - 20, SWAMP - 10) * (1 - fade(f, 380, 388)) if abs(o.location.x) < .27 and o.location.y < PC.y + .16 else 0.); show(o, R_ * max(0, s))
    # ---- the cook tastes a purple carrot and stirs; then his spoon comes up brown
    u = fade(f, 325, 338); FA.at(-.50, 1.14, 6); st = f * .20; hS = V((-.20 + .07 * math.cos(st), .66 + .05 * math.sin(st), 1.10)); dS = V((.05 + .08 * math.cos(st), -.30 + .06 * math.sin(st), -1)); hU = V((-.34, .82, 1.00 + .012 * math.sin(f * .2))); dU = V((.05, -1, .02)); h = hS.lerp(hU, u) + V((0, 0, .06 * math.sin(math.pi * u))); SA.location = h; SA.rotation_euler = aimx(dS.normalized().lerp(dU, u)); 
    ea = 1 - fade(f, 286, 294); ch = 1 if BITE + 4 < f < 296 else 0; bt = bump(f, BITE, 5); mo = V((-.545, .895 + .02 * bt, 1.085)); td = V((-.42, -.62, -.42)).normalized(); LN = .455 * .74; cr = mo + td * (LN + .11 * (1 - fade(f, 262, BITE - 1)) + .16 * fade(f, BITE + 2, BITE + 9)); dn = V((-.80, .82, .62)); cr = cr.lerp(dn, 1 - ea); cd = td.lerp(V((-.25, -.35, .9)), 1 - ea).normalized(); bit = f >= BITE + 1; put(MC, cr, cd, 0 if bit else .74); put(MB, cr, cd, .74 if bit else 0); hR = cr - cd * .10
    ex = pick(f, "bs_want", (BITE - 1, "cc_munch"), (BITE + 5, "bs_chewa" if (f // 4) % 2 else "bs_chewb"), (290, "tn_glad"), (302, "dl_joy"), (TURN + 6, "bs_huh"), (328, "pt_huh"), (SWAMP, "shock"), (WATER - 4, "rm_dead"))
    FA.pose(f, ex, armL=h + V((0, 0, .015)), armR=hR, lean=.10 * (1 - u) + .06 * bt, head_nod=-.05 - .09 * ch * abs(math.sin((f - BITE) * .30)) - .06 * u + .22 * bump(f, SWAMP + 3, 6), head_tilt=-.10 * fade(f, 262, 268) * ea + .05 * math.sin(f * .11), head_yaw=.0, squash=1 + .05 * bump(f, SWAMP + 2, 4))
    # ---- the child on a stool behind the pot
    CA.at(-.08, 1.52, 2, .36); ups = fade(f, J0 + 4, J0 + 10) * (1 - fade(f, 326, 334)); g = fade(f, SWAMP, SWAMP + 4); w = .05 * math.sin(f * .6); CA.pose(f, pick(f, "smile", (J0 - 6, "ck_awe"), (J0 + 9, "laugh"), (TURN + 12, "bs_huh"), (336, "pt_fear"), (SWAMP, "pt_scream"), (WATER - 2, "ip_pout")), armL=(lerp(lerp(.24, .42, ups), .40, g) + w * ups, -.12, lerp(lerp(.58, 1.12, ups), .98 - .3 * fade(f, WATER - 6, WATER), g)), armR=(-lerp(lerp(.24, .42, ups), .40, g) - w * ups, -.12, lerp(lerp(.58, 1.12, ups), .98 - .3 * fade(f, WATER - 6, WATER), g)), bob=.03 * abs(math.sin(f * .4)) * ups, head_nod=-.08, squash=1 + .06 * bump(f, SWAMP + 2, 4))
    # ---- the other cook walks in with a spoon and tries it too
    v = fade(f, 332, 342); a = FB; p0 = (-.19, -.30, .80); kw = dict(expr=pick(f, "smile", (326, "ck_awe"), (338, "bs_huh"), (SWAMP, "shock"), (WATER - 6, "skeptical")), head_nod=-.08 * v + .2 * bump(f, SWAMP + 3, 6)); 
    d_ = GB.dist(f); GB.go(FB, f, -80, -6, armR=p0, armL=(.19, -.06, .56), **kw); q0 = wp(FB, p0); q1 = V((.34, .82, .98)); dip = V((.33, .72, 1.02)); q = q0.lerp(dip, fade(f, 329, 335)).lerp(q1, fade(f, 337, 343)); fw = Matrix.Rotation(D2(FB.yaw), 3, "Z") @ V((0, -1, .25)); dd = fw.lerp(V((-.02, -.42, -.75)), fade(f, 329, 335)).lerp(V((-.05, -1, .02)), fade(f, 337, 343)); SB.location = q; SB.rotation_euler = aimx(dd.normalized())
    if f >= 330: FB.pose(f, kw["expr"], armR=q0.lerp(q + V((0, 0, .015)), fade(f, 329, 332)), armL=(.19, -.06, .56), head_nod=kw["head_nod"], lean=.06 * fade(f, 330, 336), legs=None if f > 334 else None)
    elif f < 330: pass
    for i, o in enumerate(DR):
        S_ = (SA, SB)[i % 2]; t = (f - 341 - 5 * i) % 21; b = S_.location + V((0, -.33, -.052)); z = b.z + .01 - .0062 * max(0, t - 5) ** 2; ok = f > 341 + 5 * i and z > SZ - .02; o.location = (b.x, b.y, z); show(o, min(1, t / 5) if ok else 0)
    # ---- three purple carrots hop into the pot, one after the other
    for i, c in enumerate(PCs):
        t0 = J0 + 7 * i; x0 = .74 + .24 * i; g0 = V((x0, LY - .02, .824)); ld = PC + V(((.20, .15, .21)[i], (-.12, -.04, -.10)[i], 0)); T_ = 10; u = clamp((f - t0) / T_); an = bump(f, t0 - 3, 4)
        SPL[i].burst(f, t0 + T_, ld + V((0, 0, .01)), .013, .038, .0085, 18, SZ - .03, seed=i * 5)
        for o in SPL[i].o:      # the drops fall back into the pot, never over the rim
            q = V((o.location.x - PC.x, o.location.y - PC.y)); m = max(1., q.length / .31); o.location.x = PC.x + q.x / m; o.location.y = PC.y + q.y / m
        if f > t0 + T_ + 7: c.root.location = (0, 0, -9); continue
        p = g0.lerp(ld, u); p.z = lerp(g0.z, ld.z, u) + 4 * .22 * u * (1 - u); p.z -= .070 * max(0, f - t0 - T_) + (.004 * max(0, f - t0 - T_) ** 2) if u >= 1 else 0
        up = fade(f, t0 - 1, t0 + 4); wv = .05 * math.sin(f * .7 + i); idle = abs(math.sin(f * .30 + i * 1.1)) * .02 * (1 - up); c.pose(f, p.x, p.y, -8 * (1 - up), pick(f, "smile", (290 + 2 * i, "dl_joy"), (t0 + 1, "laugh")), z=p.z + idle, k=.36, sq=1 - .16 * an + .10 * bump(f, t0 + 3, 4), aL="hip" if up < .1 else (.20 + .16 * up, -.08, lerp(.45, .92, up) + wv), aR="hip" if up < .1 else (-.20 - .16 * up, -.08, lerp(.45, .92, up) - wv), legs=((.088 + .03 * up * (u < 1), -.10 * up, .10 * up), (-.088 - .03 * up, -.10 * up, .10 * up)), lag=.3 * up * (1 - u), tilt=-.10 * math.sin(math.pi * u))
    # ---- the frog
    r = 0 if f < SWAMP - 3 else 1 + .28 * math.exp(-(f - SWAMP) / 5) * math.sin((f - SWAMP) * .75) if f >= SWAMP + 1 else ss((f - SWAMP + 3) / 4); r *= 1 - fade(f, 373, 380); cr_ = bump(f, WATER + 1, 5); FG.root.location = PC + V((0, -.06, lerp(-.40, -.012, r) + .006 * math.sin(f * .2))); FG.root.rotation_euler = (0, .04 * math.sin(f * .13), 0); FG.root.scale = (1.05 + .03 * cr_, 1.05, 1.05 - .04 * cr_); FG.set(f, .30 + .55 * (f % 40 in (0, 1, 2, 3)) + .35 * cr_, .9 * math.sin((f - SWAMP) * .22) * (1 - fade(f, 360, 364)) * fade(f, 352, 356), cr_)
    camk(f, KS, 9, V((lerp(-.5, 0, fade(f, 280, 300)), .7, 1.0)))
run2(anim)
