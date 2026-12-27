# The candy workshop of 1897. 140-285 "In 1897, Dr. William Morrison teamed up with a candy maker. They built a machine that melts sugar" (starts in his head mirror, ends in the bowl);
# 394-546 "Out comes a cloud. They called it fairy floss. Floss - from a dentist!" (starts in pink floss). 286-393 is scene_macro.
import os, sys; F_ = int(sys.argv[2].replace(",", "-").split("-")[0]); os.environ["BLIGHT"] = "golden"
from ckit import *; from ckit import _em, _hull, _cyl
MEET, SHAKE, BUILD, SUGAR, DIP = 208, 237, 262, 284, 270; OUT, CLOUD, FAIRY, FLO, DEN = 394, 410, 455, 489, 511
YB = 2.3; MX, MY = 0., .15
# ---------------- workshop: warm wood, shelves of sweets on the right (candy maker), teeth on the left (dentist)
WD = mk("ws_wd", "#c9763a", shade=(.58, .44, .62)); WD2 = mk("ws_wd2", "#e59a4c", shade=(.62, .46, .60)); TEA = mk("ws_te", "#2f9f9a", shade=(.54, .54, .80)); CRM = mk("ws_cr", "#fff0d0", shade=(.76, .66, .82)); RDD = mk("ws_rd", "#e2433f", shade=(.64, .46, .66)); PLM = mk("ws_pl", "#7a4fa8", shade=(.58, .52, .80)); COP = mk("ws_co", "#f08a4a", shade=(.66, .44, .54), gloss=.7)
room("ws", -4.8, 4.8, YB, 4.6, P.planks("ws_wall", "#2f8f94", "#1d6a78", 7, knots=False, nails=False, grain=.25, size=1024), P.planks("ws_floor", "#d98a4a", "#8a4a34", 6, vertical=False, joints=True, nails=False, grain=.3, size=1024), None, uvw=1.8, uvf=2.2, yf=-7.)
ib("wsd", 9.6, .07, .86, (0, YB - .015, .43), PLM, 0, .006); ib("wst", 9.6, .13, .08, (0, YB - .03, .89), WD2, .012, .008); ib("wsb", 9.6, .12, .16, (0, YB - .03, .06), WD2, .012, .008); ib("wsc", 9.6, .26, .22, (0, YB - .10, 4.0), WD, .02, .010)
for i in range(-3, 4): ib(f"wsp{i}", .74, .03, .50, (i * 1.10 + .3, YB - .062, .46), mk("ws_pl2", "#9468c4", shade=(.60, .54, .82)), .02, .005)
for i, x in enumerate((-2.0, 0.05, 2.1)): ib(f"bm{i}", .16, 5.5, .20, (x, -.4, 3.72), WD, .02, .010)
def view(d, S):
    w, h = S; gradient(d, S, "#ff9e6a", "#ffd98a", "#fff0b8"); d.ellipse((w * .56, h * .30, w * .84, h * .30 + w * .28), fill="#fffbe0"); R = random.Random(4); x = -20
    for c, z0 in (("#c8688a", .52), ("#8a4a86", .66)):
        x = -30
        while x < w: b = R.uniform(70, 120); t = h * (z0 + R.uniform(-.06, .05)); d.polygon([(x, h), (x, t), (x + b / 2, t - 50), (x + b, t), (x + b, h)], fill=c); [d.rectangle((x + b * q, t + 26, x + b * q + 16, t + 50), fill="#ffe28a") for q in (.22, .60)]; x += b
window("sw", 0., 2.28, 1.12, 1.30, YB, tex("cc_wview", (620, 720), view), CRM, 1.05, 2, 1)
def shelf(n, x, z, w, m=WD): ib(n, w, .30, .055, (x, YB - .14, z), m, .012, .008); [ib(f"{n}k{s}", .05, .20, .16, (x + s * (w / 2 - .14), YB - .10, z - .10), m, .010, .006) for s in (-1, 1)]
SWEET = ("#ff5f8a", "#ffc93a", "#4ab8f0", "#7ad06a", "#b47af0", "#ff8a4a")
def jarx(name, x, y, z, col, r=.10, h=.26, i=0):
    o = lathe(name + "g", [(0, 0), (r * .92, 0), (r, .02), (r, h * .74), (r * .72, h * .88), (r * .72, h * .94), (0, h * .94)], mk("wjg", "#cfe9f6", shade=(.74, .74, .94), gloss=.8), "noline", 28, smooth=True); o.location = (x, y, z); _hull(o, .007, taper=0); k = lathe(name + "l", [(0, h * .90), (r * .84, h * .90), (r * .84, h * 1.04), (r * .3, h * 1.10), (0, h * 1.11)], RDD if i % 2 else WD2, "noline", 28, smooth=True); k.parent = o; _hull(k, .006, taper=0)
    P_ = []
    for a_ in range(3):
        for b_ in range(7): a = -math.pi / 2 + D2(-72 + 24 * b_ + 12 * (a_ % 2)); q = T.bm_sphere(1, 12, 8); q.transform(Matrix.Translation((r * .97 * math.cos(a), r * .97 * math.sin(a), .045 + .058 * a_)) @ Matrix.Diagonal((.025, .025, .025, 1))); P_.append(q)
    q = merged(name + "s", P_, mk("wcs" + col[1:], col, gloss=.5)); q.parent = o; q.visible_shadow = False
for j, z in enumerate((1.55, 2.20)): shelf(f"shr{j}", 1.52, z, 1.50); [jarx(f"jr{j}{i}", .98 + .36 * i, YB - .16, z + .035, SWEET[(i + 2 * j) % 6], .11 if (i + j) % 2 else .125, .27 + .05 * ((i + j) % 2), i + j) for i in range(4)]
for j, z in enumerate((1.55, 2.20)): shelf(f"shl{j}", -1.52, z, 1.50)
for i, (x, z, k) in enumerate(((-2.02, 1.72, .14), (-1.62, 1.695, .11), (-1.02, 1.73, .15), (-1.98, 2.35, .115), (-1.42, 2.40, .165))): q = tooth(f"mt{i}", k, .008); q.location = (x, YB - .17, z); q.rotation_euler = (0, 0, (.3, -.4, .2, -.2, .3)[i])
for i, c in enumerate(("#ffc93a", "#5fd07a", "#ff6f6f")): b = brush(f"wb{i}", .24, c, .005); b.location = (-1.34 + .055 * i, YB - .17, 1.70); b.rotation_euler = (0, (i - 1) * .22, .3 * (i - 1))
o = lathe("wcup", [(0, 0), (.080, 0), (.095, .17), (.082, .17), (0, .15)], COP, "noline", 26, smooth=True); o.location = (-1.29, YB - .17, 1.58); _hull(o, .007, taper=0); bottle("wbo1", -.98, YB - .17, 2.23, "#5fc8a0", .07, .24); bottle("wbo2", -.92 - .86, YB - .17, 2.23, "#e06a9a", .055, .20)
# counter on the right with copper kettle and lollies, tool chest on the left
ib("ct", 1.10, .62, .78, (2.02, .95, .39), WD, .02, .010); ib("ctt", 1.24, .76, .07, (2.02, .95, .81), CRM, .015, .009); [ib(f"ctd{i}", .44, .05, .28, (1.78 + .50 * i, .63, .54), WD2, .015, .006) for i in range(2)]
o = lathe("ket", [(0, 0), (.16, 0), (.25, .10), (.27, .24), (.29, .26), (.25, .26), (.23, .12), (0, .06)], COP, "noline", 40, smooth=True); o.location = (1.90, .95, .845); _hull(o, .009, taper=0); [A(o, torus(f"keh{s}", .055, .014, (s * .30, 0, .20), X90, GOLD, c="noline", seg=20, rs=8), .005) for s in (-1, 1)]
ib("ch", .90, .56, .52, (-2.05, .85, .26), TEA, .02, .010); ib("cht", .98, .64, .07, (-2.05, .85, .55), WD2, .015, .008); T.ell("chl", (.05, .03, .06), (-2.05, .55, .40), GOLD, c="noline", seg=18, rings=12); q = tooth("cht2", .20, .010); q.location = (-2.05, .85, .78); q.rotation_euler = (0, 0, .4)
for i, x in enumerate((-1.15, 1.15)): lampshade(f"wl{i}", x, .5, 2.95, .22, ("#ffc93a", "#ff6f5a")[i], .75)
# foreground: sacks of sugar and gears on the floor, rug under the machine
q = lathe("rug", [(0, .0), (.98, .0), (.98, .018), (0, .018)], RDD, "noline", 64); q.data.materials.append(CRM); q.location = (MX, MY, .0); _hull(q, .008, taper=0); q = lathe("rug2", [(0, .019), (.82, .019), (.82, .026), (0, .026)], mk("ws_rg", "#ffb84a", shade=(.70, .52, .62)), "noline", 64); q.location = (MX, MY, 0); q = lathe("rug3", [(0, .027), (.70, .027), (.70, .034), (0, .034)], mk("ws_rg2", "#c8406a", shade=(.62, .46, .68)), "noline", 64); q.location = (MX, MY, 0)
def sack(name, x, y, k=1.):
    o = T.mesh_obj(name, T.bm_sphere(1, 30, 20), mk("ws_sk", "#ffe9c0", shade=(.74, .60, .74)), "noline")
    for v in o.data.vertices: z = v.co.z; q = 1 - .45 * max(0, z) ** 3; v.co = V((v.co.x * .26 * q, v.co.y * .20 * q, max(-.92, z) * .30 + .27))
    o.location = (x, y, 0); o.scale = (k,) * 3; _hull(o, .010, taper=0); q = lathe(name + "t", [(0, .50), (.09, .52), (.06, .56), (.11, .66), (.08, .66), (0, .58)], mk("ws_sk", "#ffe9c0"), "noline", 18, smooth=True); q.parent = o; _hull(q, .008, taper=0); q = torus(name + "r", .068, .014, (0, 0, .555), (0, 0, 0), RDD, c="noline", seg=20, rs=8); q.parent = o
sack("sk1", -1.36, .55); sack("sk2", -1.06, .82, .86)
finish_uv()
# ---------------- people and things
MO, WH = morrison(), wharton(); MC = Machine("mc"); ST = Stars("st", 10); PU = Puffs("pu", 16, .075); GS = Stars("gs", 6, "#ffffff"); BLN = Candy("lens", r=.62, L=.6, n=24, seed=8, ol=.010); HE = [heart(f"he{i}", ("#ff4f7a", "#ff8fb4")[i % 2]) for i in range(4)]
TT = tooth("hero", .15, .010); BR = brush("hbr", .30, "#4fb0f0"); LO = _em("lol"); A(LO, rod("lol1", V((0, 0, -.12)), V((0, 0, .32)), .014, CRM, c="noline"), .006); A(LO, _cyl("lol2", .155, .045, (0, 0, .46), mk("ws_lo", "#ff5f8a", gloss=.6), X90), .010); q = Tube("lol3", 60, .014, CRM, .0001, 6); q.set([V(((.012 + .125 * i / 59) * math.cos(i * .30), -.026, .46 + (.012 + .125 * i / 59) * math.sin(i * .30))) for i in range(60)]); q.b.o.hide_render = True; q.a.o.parent = LO
WR = _em("wrench"); par(ib("wr1", .045, .030, .34, (0, 0, .10), STL, .010, 0), WR, .006); A(WR, torus("wr2", .050, .020, (0, 0, .315), X90, STL, c="noline", seg=24, rs=8), .005); HM = _em("hammer"); A(HM, rod("hm1", V((0, 0, -.08)), V((0, 0, .26)), .017, WOODP, c="noline"), .006); A(HM, _cyl("hm2", .042, .17, (0, 0, .27), IRONP, (0, math.pi / 2, 0)), .007)
SCO = _em("scoop"); q = lathe("sc1", [(0, 0), (.055, .01), (.075, .10), (.065, .10), (.045, .02), (0, .02)], COP, "noline", 24, smooth=True); A(SCO, q, .006); A(SCO, rod("sc2", V((.06, 0, .05)), V((.24, 0, .08)), .013, WOODP, c="noline"), .005); q = T.ell("sc3", (.062, .062, .045), (0, 0, .095), mk("ws_sug", "#ffffff"), c="noline", seg=18, rings=10); q.parent = SCO
SUG = [T.ell(f"su{i}", (.016,) * 3, (0, 0, 0), mk("ws_sug", "#ffffff"), c="noline", seg=10, rings=7) for i in range(22)]; [_hull(o, .004, taper=0) for o in SUG]
CL = floss("cloud", .55, 1.05, .72, .86, 24, 5, "pink", .015, .44); CLS = [floss(f"cls{i}", (.30, .26, .24, .22)[i], 1, .8, .9, 12, 8 + i, "pink", .013, .46, 1.4, 18) for i in range(4)]; COL = floss("colm", .30, 1., .9, 1.3, 14, 21, "pink", .013, .46, 1.3, 18)
TH = Tube("floss", 40, .0105, mk("ws_th", "#ff8cc6", shade=(.80, .56, .80)), .005)
def walkin(a, f, f0, f1, x0, x1, y, **k): u = clamp((f - f0) / (f1 - f0)); u = 1 - (1 - u) ** 1.4; x = lerp(x0, x1, u); m = 1 - ss((f - f1 + 5) / 6); return x, abs(x - x0), m
def machine(f, built=True):
    L = dict(base=BUILD - 8, motor=BUILD - 4, bowl=BUILD, head=BUILD + 5)
    for k, t in L.items(): h = 0 if built else drop(f, t, 2.6, 10); MC.set(k, h, 1 - .16 * math.exp(-max(0, f - t) / 3) * math.cos((f - t) * 1.1) if not built and f >= t else 1.); hide(MC.p[k], not built and f < t - 10)
    MC.root.location = (MX, MY, .035)
RIM = 1.035
def anim(f):
    ST.reset(); PU.reset(); GS.reset(); off(*SUG, *HE, CL, COL, *CLS); TH.set([], False); [show(o, 0) for o in (TT, BR, LO, WR, HM, SCO)]; w = math.sin(f * .19); WH.ch.hat.location = (0, .012, WH.ch.hat["z0"]); WH.ch.hat.rotation_euler = (0, 0, 0)
    if f < 300:
        machine(f, False)
        # Dr Morrison brushes his plaster tooth, meets the candy maker, shakes hands, hammers
        x0 = -.42; tool = ss((f - 254) / 5) * (1 - ss((f - 272) / 5)); br = 1 - ss((f - 205) / 6); sh = ss((f - SHAKE + 6) / 7) * (1 - ss((f - 250) / 5)); py = .035 * math.sin(max(0, f - SHAKE) * .75) * sh
        MO.at(x0 - .16 * tool, -.30 + .10 * tool, lerp(lerp(0, 34, ss((f - 208) / 8)), 52, tool)); tp = V((x0 + .19, -.64, 1.02)); hm = abs(math.sin((f - 256) * .55)); mid = V((.0, -.44, .84 + py))
        hR = V((x0 - .08 + .05 * math.sin(f * .95) * br, -.62, .92 + .02 * math.sin(f * .95))); hL = V((x0 + .21, -.56, .66)); rR = hR.lerp(V((x0 - .22, -.44, .78)), ss((f - 206) / 6))
        rL = hL.lerp(mid + V((-.022, 0, 0)), sh); 
        rR = rR.lerp(V((x0 + .16, -.30, 1.06 + .22 * hm)), tool); rL = rL.lerp(V((x0 + .16, -.02, .92)), tool)
        ex = "cc_munch" if f < 158 else "smile" if f < 180 else "cc_teeth" if f < MEET else "bs_huh" if f < 226 else "cc_narrow" if f < 233 else "cc_shine" if f < 254 else "cc_teeth"
        MO.pose(f, ex, nb=f > 225, armR=rR, armL=rL, head_nod=-.03 + .06 * math.sin((f - 179) * .4) * bump(f, 194, 16) + .10 * tool * hm, head_tilt=.06 * w, head_yaw=.10 * (f < 205) + .1 * ss((f - 208) / 7), look=1 if MEET <= f < 254 else 0, lean=.05 * tool)
        MO.ch.pose  # (kept simple: one pose a frame)
        tk = 1 - ss((f - 228) / 6); at(TT, V((x0 + .21, -.60, .82)).lerp(MO.ch.hand_world("L") + V((0, 0, .15)), 1), tk, (0, .08 * w, .25)); 
        if br > .02: q = MO.ch.hand_world("R"); track(BR, V((.62, -.06, -.20)), math.pi * .5); BR.location = q; show(BR, br)
        if tool > .02: track(HM, V((.55, .25, .9 - 1.5 * (1 - hm)))); HM.location = MO.ch.hand_world("R"); show(HM, tool)
        glint(GS, 0, f, 176, face_pt(MO, .12, -.32, 1.05), .06, 14); pass
        # the candy maker walks in with a huge lollipop
        x, d, m = walkin(WH, f, MEET - 10, SHAKE - 6, 1.75, .44, -.30); yw = lerp(-78, -34, ss((f - SHAKE + 9) / 7)); yw = lerp(yw, -52, tool); lp = V((x + .10, -.56, .74)); tw = (f - 256) * .5
        if f > MEET - 12:
            wl = lp.lerp(V((x + .20, -.30, .80)), ss((f - 246) / 6)).lerp(V((x + .06, -.44, .80 + .03 * math.sin(tw))), tool); wr = V((x - .20, -.46, .82)).lerp(mid + V((.022, 0, 0)), sh).lerp(V((x - .13, -.16, .86)), tool); X_ = x + .10 * tool
            kw = dict(expr="grin" if f < SHAKE else "dl_joy" if f < 262 else "ck_strain" if f < 274 else "dl_joy", nb=f > 226, armL=wl, armR=wr, head_tilt=-.06 * w)
            if m > .02: walk(WH, f, X_, -.30, yw, d, m, st=.36, **kw)
            else: WH.at(X_, -.30 + .10 * tool, yw); WH.pose(f, **kw, bob=.02 * abs(math.sin(f * .37)) * sh)
            lk = 1 - ss((f - 249) / 5); LO.location = WH.ch.hand_world("L"); LO.rotation_euler = (0, .10 + .05 * w, -.1); show(LO, lk)
            if tool > .02: track(WR, V((-.85, .02, .12 + .30 * math.sin(tw)))); WR.location = WH.ch.hand_world("L"); show(WR, tool)
        else: WH.hide()
        ST.ring(f, SHAKE + 1, mid + V((0, -.1, 0)), .10, .22, .045, 13, ids=range(5)); ST.ring(f, BUILD + 1, (MX, -.45, .95), .45, .30, .06, 14, ids=range(5, 10)); 
        MC.spin(.0)
        # sugar at the very end
        if f >= 272:
            su = ss((f - 270) / 6)
            for i, o in enumerate(SUG): t = f - 276 - i * .45; at(o, V((MX + .02 * math.sin(i * 2.4), MY + .02 * math.cos(i * 2.4), 1.62 - .035 * t - .006 * t * t)), 1.) if t > 0 and 1.62 - .035 * t - .006 * t * t > .98 else None
            at(SCO, V((MX + .02, MY, 1.60 + .9 * (1 - su))), min(1, su * 5), (0, -1.1 * ss((f - 274) / 4), 0))
    else:                                              # ---- the cloud
        machine(f, True); MC.spin(f * .9); g = f - CLOUD; sh = .010 * math.sin(f * 2.1) * (1 - ss((f - 470) / 10)); MC.root.location.x += sh * .5
        gr = ss((f - 396) / 14) * .40 + .60 * pop(g / 12.) if f < 460 else 1.; br_ = 1 + .02 * math.sin(f * .16); cz = lerp(1.10, 1.92, ss((f - 399) / 24)); lift = ss((f - 420) / 12)
        CL.location = (MX, MY + .10, cz + .015 * math.sin(f * .13)); CL.scale = (1.18 * gr * br_, 1.0 * gr, 1.10 * gr / br_); CL.rotation_euler = (0, .04 * math.sin(f * .11), 0)
        at(COL, V((MX, MY + .06, lerp(1.14, 1.32, ss((f - 398) / 16)))), 1.)
        for i, o in enumerate(CLS): k = pop((f - CLOUD - 3 - 2 * i) / 9); sx = (-1, 1, -1, 1)[i]; at(o, V((MX + sx * (.56, .60, .34, .38)[i], MY - .02, cz + (-.12, -.06, .46, .42)[i] + .02 * math.sin(f * .15 + i))), k, (0, .05 * math.sin(f * .12 + i), 0))
        # faces over the rim, then up
        pk = 1 - ss((f - 404) / 8); ups = ss((f - 418) / 8); fl = ss((f - FLO + 7) / 7); ho = ss((f - 473) / 8)
        MO.at(-.60, -.16, lerp(38, 10, fl)); saw = math.sin((f - FLO) * .62); mo_ = lambda: face_pt(MO, .06, -.34, 1.02)
        def mp(R=None, L=None): MO.pose(f, "pt_ooh" if f < 412 else "gr_awe" if f < 438 else "rm_adore" if f < 474 else "cc_teeth" if f < 505 else "cc_shine", nb=True, armR=R or V((-.86, -.34, 1.02 + .06 * ups)), armL=L or V((-.36, -.34, .98 + .12 * ups)), head_nod=.14 * pk - .16 * ups * (1 - fl), head_tilt=.05 * w * (1 - fl) + .05 * saw * fl, squash=1 - .06 * pk, legs=((.10, 0, 0), (-.10, 0, 0)))
        if f < 472: mp()
        else:
            mp(); m0 = mo_(); src = V((MX - .30, MY - .25, 1.55)); gL = V((-.36, -.34, 1.10)).lerp(src, ss((f - 470) / 6)); a_ = ss((f - 478) / 9); eR = m0 + V((-.27 + .045 * saw, -.10, -.02 + .035 * saw)); eL = m0 + V((.27 + .045 * saw, -.10, -.02 - .035 * saw)); hR = V((-.86, -.34, 1.08)).lerp(src + V((-.05, -.02, -.02)), ss((f - 471) / 6)).lerp(eR, a_); hL = gL.lerp(eL, a_); mp(hR, hL); hr, hl = MO.ch.hand_world("R"), MO.ch.hand_world("L")
            if f >= 476:
                m1 = mo_() + V((.02 * saw, -.014, 0)); tail = [hl.lerp(src, i / 13) + V((.0, -.02 * math.sin(math.pi * i / 13), -.16 * math.sin(math.pi * i / 13) * a_)) for i in range(14)]; pts = [hr + V((-.03, 0, -.09)), hr, hr.lerp(m1, .5) + V((0, -.012, 0)), m1 + V((-.05, 0, 0)), m1 + V((.05, 0, 0)), hl.lerp(m1, .5) + V((0, -.012, 0)), hl] + tail[1:]
                if a_ < .98: pts = [hr] + [hr.lerp(m1, u) * a_ + hr.lerp(hl, u) * (1 - a_) for u in (.5, 1.)] + [hl] + tail[1:]
                TH.set(resample(pts, 40))
        # the candy maker: his hat rides up on the cloud
        gl = ss((f - DEN + 4) / 6); jp = .21 * max(0, math.sin(((f - 438) % 13) / 13 * math.pi)) * (438 <= f < 477); jr = ss((f - 434) / 5) * (1 - ss((f - 473) / 6)); WH.at(.54, -.16, lerp(-38, -6, gl), jp); WH.pose(f, "pt_ooh" if f < 412 else "gr_awe" if f < 424 else "pt_scream" if f < 436 else "ck_strain" if f < 474 else "pt_huh" if f < DEN - 1 else "bored" if f < 531 else "skeptical", nb=430 > f or DEN < f < 532, armL=V((.86, -.34, 1.02)).lerp(V((.80, -.30, .72)), gl) .lerp(V((.80, -.22, 1.24 + jp + .06 * math.sin(f * .9))), jr) + V((0, 0, .22 * bump(f, 428, 9))), armR=V((.36, -.34, .98 + .10 * ups)).lerp(V((.40, -.34, .74)), gl) + V((0, 0, .20 * bump(f, 428, 9))), head_nod=.14 * pk - .16 * ups * (1 - ss((f - 474) / 8)), head_tilt=-.05 * w * (1 - gl) + .07 * ss((f - 531) / 8), head_yaw=.30 * ss((f - 477) / 7) * (-1) * (1 - gl), look=-1 if 478 <= f < DEN else 0, squash=1 - .06 * pk, legs=((.10, 0, 0), (-.10, 0, 0)))
        hu = ss((f - 419) / 11); hb = lerp(hu, 0, ss((f - 536) / 7)) if f > 535 else hu; WH.ch.hat.location = (.02 * hb, -.02 * hb, WH.ch.hat["z0"] + .50 * hb - jp / WH.ch.scale + .015 * math.sin(f * .2) * hb); WH.ch.hat.rotation_euler = (0, .22 * hb * math.sin(f * .14), 0)
        PU.burst(f, 398, (MX, MY - .3, 1.12), v=.026, vz=.05, life=30, sy=.6, ids=range(7)); PU.burst(f, CLOUD, (MX, MY - .3, 1.6), v=.045, vz=.03, life=34, sy=.4, ids=range(7, 16)); ST.ring(f, CLOUD + 2, (MX, -.35, 1.75), .62, .28, .06, 15, ids=range(6))
        for j in range(3): ST.ring(f, FAIRY + 6 * j, (MX + (-.42, .40, .0)[j], -.45, (1.95, 1.8, 2.3)[j]), .08, .22, .05, 16, ids=[(j * 3 + q) % 10 for q in range(3)], a0=40 * j)
        glint(GS, 0, f, 506, face_pt(MO, .16, -.36, 1.06), .075, 14); glint(GS, 1, f, 522, face_pt(MO, .0, -.36, 1.06), .07, 14)
        MC.p["head"].hide_render = False
    mp_ = MO.ch.mir.matrix_world.translation if f < 175 else V((-.42, -.6, 1.4)); md = (MO.ch.mir.matrix_world.to_3x3() @ V((0, -1, 0))).normalized() if f < 175 else V((0, -1, .3)).normalized()
    fk = lambda: V((0, -.3, 1.1))
    if f < 300: S = [(140, 0, 172, mp_ + md * .145, mp_, 46, mp_ + md * .60, mp_ + V((.02, 0, -.06)), 46, 0, 12, mp_, .0), (148, 26, 214, (-.34, -2.35, 1.26), (-.30, 0, 1.18), 46, (-.22, -2.62, 1.24), (-.20, 0, 1.16), 46, 0, 7, fk, .0), (204, 20, 256, (.18, -4.0, 1.22), (.10, 0, 1.10), 46, (.10, -3.75, 1.20), (.09, 0, 1.08), 46, 0, 7, fk, .1), (250, 14, 272, (.06, -3.75, 1.42), (.02, 0, 1.14), 46, (.0, -3.45, 1.62), (.0, 0, 1.10), 46, 0, 7, fk, .0), (DIP, 15, 286, (.0, -1.9, 2.15), (MX, MY, 1.02), 46, (MX, MY - .34, 1.62), (MX, MY - .02, 1.0), 46, 0, 9, (MX, MY, 1.0), .0)]
    else: S = [(394, 0, 420, (.0, -.68, 1.20), (.0, 0, 1.17), 46, (.0, -3.7, 1.42), (.0, 0, 1.36), 46, 0, 7, fk, .2), (404, 20, 476, (.0, -3.95, 1.42), (.0, 0, 1.42), 46, (.10, -3.75, 1.36), (.0, 0, 1.46), 46, 0, 7, fk, .0), (470, 18, 512, (-.42, -2.35, 1.24), (-.36, 0, 1.20), 46, (-.34, -2.15, 1.24), (-.34, 0, 1.20), 46, 0, 7, lambda: V((-.5, -.3, 1.1)), .0), (507, 13, 547, (.34, -2.85, 1.28), (.24, 0, 1.22), 46, (.48, -2.45, 1.26), (.42, 0, 1.21), 46, 0, 7, lambda: V((.4, -.3, 1.1)), .1)]
    cams(f, S); off(BLN.root)
    if f >= 538: bpy.context.view_layer.update(); u = ss((f - 537) / 9); BLN.at(cam.matrix_world @ V((lerp(-1.15, .0, u), lerp(-.35, -.54, u), lerp(-1.5, -.70, u))), (0, -.4 * (1 - u), 0), 1.)   # the cloud swallows the picture: into the fair
KICKS += [(SHAKE, .3), (BUILD, .55), (BUILD + 5, .3), (CLOUD, .5)]
if __name__ == "__main__": run2(anim)
