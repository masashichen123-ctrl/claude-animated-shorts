# frames 101-205 of basketball3d: Springfield, December 1891, a snowstorm outside the gym; a hat flies onto the snowman; in to the bored face at the window
import os; os.environ["BLIGHT"] = "snow"
from bkit import *
from bkit import _em, _hull
SN = bm_("snow", "#ffffff", shade=(.72, .78, .98)); WX0, WX1, WZ0, WZ1 = -1.62, -.18, .98, 2.62; W_, HW, GW = 7.0, 5.3, 1.7
def front(d, S):
    k = S[0] / W_; X = lambda x: (x + W_ / 2) * k; Y = lambda z: S[1] - z * k; I = "#4a2438"; r = random.Random(2); d.rectangle((0, 0, *S), fill="#c4503c")
    bh, bw = .115 * k, .33 * k
    for j in range(int(S[1] / bh) + 1):
        for i in range(-1, int(S[0] / bw) + 1): x = i * bw + (bw / 2 if j % 2 else 0); y = S[1] - (j + 1) * bh; d.rectangle((x + 3, y + 3, x + bw - 3, y + bh - 3), fill=shd(r.choice(("#cf5a42", "#c8543e", "#d9664a", "#c04c3a")), 1))
    d.rectangle((0, Y(.62), S[0], S[1]), fill="#9a8fb8"); [d.rectangle((i * .7 * k + 4, Y(.60), (i + 1) * .7 * k - 4, S[1]), fill=("#a89dc6", "#9f94be")[i % 2]) for i in range(11)]; d.rectangle((0, Y(.70), S[0], Y(.60)), fill="#c9c0e0", outline=I, width=6)
    def win(cx, z0, w, h, glow="#ffc84a"):
        a, b, y1, y0 = X(cx - w / 2), X(cx + w / 2), Y(z0), Y(z0 + h); q = .10 * k; d.pieslice((a - q, y0 - w / 2 * k - q, b + q, y0 + w / 2 * k + q), 180, 360, fill="#ffe6bc", outline=I, width=8); d.rectangle((a - q, y0, b + q, y1 + q), fill="#ffe6bc", outline=I, width=8); d.pieslice((a, y0 - w / 2 * k, b, y0 + w / 2 * k), 180, 360, fill=glow); d.rectangle((a, y0, b, y1), fill=glow); d.rectangle((a, y0, b, y0 + (y1 - y0) * .35), fill="#ffdb7a")
        for u in (.0, .5, 1.): x = lerp(a, b, u); d.rectangle((x - 10, y0 - (w / 2 * k if u == .5 else 0), x + 10, y1), fill="#fff4dc", outline=I, width=5)
        for v in (0, .5, 1.): y = lerp(y0, y1, v); d.rectangle((a, y - 10, b, y + 10), fill="#fff4dc", outline=I, width=5)
    for x in (-2.7, -.9, .9, 2.7): win(x, 3.25, .85, 1.0)
    win(-2.75, 1.15, .80, 1.2); win(3.05, 1.15, .62, 1.2)
    a, b = X(1.05), X(2.35); d.pieslice((a - 40, Y(2.45) - 260, b + 40, Y(2.45) + 260), 180, 360, fill="#ffe6bc", outline=I, width=9); d.pieslice((a + 20, Y(2.45) - 190, b - 20, Y(2.45) + 190), 180, 360, fill="#ffc84a", outline=I, width=9); d.rectangle((a - 40, Y(2.45), b + 40, Y(0)), fill="#ffe6bc", outline=I, width=9)
    for u in (0, 1): x0, x1 = lerp(a, b, u / 2) + 8, lerp(a, b, (u + 1) / 2) - 8; d.rectangle((x0, Y(2.36), x1, Y(0)), fill="#2f9a8a", outline=I, width=9); [d.rectangle((x0 + 26, Y(z1), x1 - 26, Y(z0)), fill="#3fb5a2", outline=I, width=6) for z0, z1 in ((.25, 1.0), (1.15, 2.2))]; d.ellipse((lerp(x0, x1, .85 - .7 * u) - 13, Y(1.1) - 13, lerp(x0, x1, .85 - .7 * u) + 13, Y(1.1) + 13), fill="#ffc62e", outline=I, width=5)
    d.rectangle((X(WX0) - 40, Y(WZ1) - 46, X(WX1) + 40, Y(WZ0) + 30), fill="#ffe6bc", outline=I, width=9)
FM = T.toon("bb_front", "#ffffff", tex=pic("front", (int(W_ * 520), int(HW * 520)), front), shadow=(.62, .58, .86))
for i, (a, b, c, e) in enumerate(((-3.5, WX0, 0, HW), (WX1, 3.5, 0, HW), (WX0, WX1, 0, WZ0), (WX0, WX1, WZ1, HW))): uvw(quiet(box(f"wa{i}", b - a, .3, e - c, ((a + b) / 2, .15, (c + e) / 2), FM, 0, c="noline")), -3.5, 3.5, 0, HW)
GM = bm_("gab", "#c8543e", shade=(.62, .58, .86)); g = prism("gable", [(-3.5, HW - .02), (3.5, HW - .02), (0, HW + GW)], 0, .10, GM, None, 0); g.location.y = .14
hb("corn", 7.3, .42, .20, (0, .02, HW), bm_("corn", "#ffe6bc"), .02, .02); hb("cornsn", 7.36, .50, .10, (0, .0, HW + .145), SN, .045, .014)
L_ = math.hypot(3.7, GW * 3.7 / 3.5); an = math.atan2(GW, 3.5)
for s in (-1, 1): hb(f"roof{s}", L_ + .25, .9, .26, (s * 1.82, .22, HW + GW / 2 + .14), SN, .09, .022, None, (0, s * an, 0))
def dstone(d, S): d.rectangle((0, 0, *S), fill="#ffeccb"); d.rectangle((10, 10, S[0] - 11, S[1] - 11), outline="#4a2438", width=14); word(d, S, "1891", "#6a2f3c", .78)
q = hb("date", 1.75, .12, .74, (0, -.10, HW + .62), T.toon("bb_date", "#ffffff", tex=pic("date", (1750, 740), dstone), shadow=(.7, .66, .9)), .02, .018); uvplane(q)
FR = bm_("frame", "#fff4dc"); lattice("winfr", [(WX0 - .02, WX0 + .08), (WX1 - .08, WX1 + .02)], [(WZ0 - .02, WZ0 + .07), (WZ1 - .50, WZ1 - .43), (WZ1 - .08, WZ1 + .02)], .02, .12, FR)
hb("sill", 1.75, .34, .10, ((WX0 + WX1) / 2, -.08, WZ0 - .06), bm_("sill", "#ffe6bc"), .012, .014); [blob(f"silsn{i}", [((x, 0, 0), (r, .13, h), ZERO) for x, r, h in L], SN, .012, None) for i, L in enumerate(([(-.62, .22, .085), (-.34, .24, .07), (-.80, .12, .05)], [(.60, .20, .08), (.36, .22, .06), (.78, .12, .05)]))]
for i in (0, 1): bpy.data.objects[f"silsn{i}"].location = ((WX0 + WX1) / 2, -.13, WZ0 + .0)
def room(d, S): d.rectangle((0, 0, *S), fill="#46b09c"); [d.rectangle((i * 90, 0, i * 90 + 45, S[1]), fill="#52bda8") for i in range(18)]; d.rectangle((0, S[1] * .62, *S), fill="#c8743f"); d.rectangle((0, S[1] * .60, S[0], S[1] * .64), fill="#ffb45a"); [d.line((i * 70, S[1] * .64, i * 70, S[1]), fill="#a85a38", width=6) for i in range(24)]; [d.rectangle((220, 60 + 74 * i, 760, 84 + 74 * i), fill="#ffc46a", outline="#8a4630", width=5) for i in range(9)]; [d.rectangle((x, 20, x + 40, S[1]), fill="#d8743a", outline="#8a4630", width=5) for x in (190, 750)]
o = quiet(box("room", 4.6, .05, 3.6, (-.9, 1.75, 1.7), T.flat("bb_room", "#ffffff"), 0, c="noline")); o.data.materials[0] = T.toon("bb_roomt", "#ffffff", tex=pic("room", (1500, 1100), room), shadow=(.9, .86, .95), ao=False); uvplane(o)
# ground, street, houses, trees
gr = _em("grd"); hb("ground", 60, 60, .5, (0, 0, -.25), SN, .02, 0); [blob(f"dr{i}", [((0, 0, 0), (a, b, h), ZERO), ((a * .6, -.1, -.02), (a * .7, b * .8, h * .7), ZERO)], SN, .014, None) for i, (a, b, h) in enumerate(((1.1, .45, .34), (1.5, .5, .30), (.9, .5, .26), (1.6, .8, .26), (1.3, .7, .3)))]
for i, l in enumerate(((-2.75, -.25, 0), (3.6, -.4, 0), (.35, -.2, 0), (-4.6, -3.6, 0), (4.4, -4.4, 0))): bpy.data.objects[f"dr{i}"].location = l
[hb(f"stp{i}", 1.7 - .0 * i, .36 * (2 - i), .14, (1.7, -.18 * (2 - i), .07 + .14 * i), bm_("step", "#b4a8d0"), .02, .012) for i in range(2)]
oldhouse("h1", -5.6, 1.6, 2.7, 2, "#8fb8d8", None, "#eef2ff", "#3a5fa8", 2, 1)
def pine(n, x, y, h): e = _em(n); e.location = (x, y, 0); hrod(n + "t", V((0, 0, 0)), V((0, 0, h * .3)), .09, bm_("trk", "#7a4a3a"), .012, e); [lth(f"{n}{i}", [(0, h * (.42 + .22 * i)), (h * (.13 - .035 * i), h * (.27 + .20 * i)), (h * (.24 - .055 * i), h * (.14 + .20 * i)), (h * (.17 - .04 * i), h * (.13 + .20 * i)), (0, h * (.16 + .2 * i))], [bm_("pine", "#2f8f7a"), SN], (0, 0, 0), .014, e, 28) for i in range(3)]; [[setattr(p, "material_index", int(p.center.z > h * (.27 + .20 * i))) for p in bpy.data.objects[f"{n}{i}"].data.polygons] for i in range(3)]; return e
PN = [pine("pn0", -4.0, -1.2, 3.0)]
# snowman
SM = _em("sm"); SM.location = (1.75, -2.55, 0); blob("smb", [((0, 0, .34), (.42, .40, .38), ZERO), ((0, 0, .88), (.31, .30, .29), ZERO)], SN, .014, SM); SMH = _em("smh"); SMH.parent = SM; SMH.location = (0, 0, 1.28); ell_("smh0", (.235, .225, .22), ZERO, SN, .013, SMH, seg=36, rings=24); lth("smn", [(0, 0), (.036, 0), (.022, .11), (0, .20)], bm_("carrot", "#ff8a2a"), (0, -.205, -.01), .007, SMH, 16, rot=(math.pi / 2 - .1, 0, 0)); [ell_(f"sme{s}", (.030, .016, .036), (s * .085, -.205, .065), INKT, 0, SMH) for s in (-1, 1)]; [ell_(f"smm{i}", (.018, .012, .018), (.032 * i, -.200 + .004 * abs(i), -.105 + .010 * i * i), INKT, 0, SMH) for i in range(-2, 3)]; [ell_(f"smk{i}", (.030, .02, .030), (0, -.285 - .07 * (i == 0) * 0, .80 + .13 * i), INKT, 0, SM) for i in range(2)]
SA = []
for s in (-1, 1): e = _em(f"sma{s}"); e.parent = SM; e.location = (s * .26, 0, .98); tubeobj(f"smr{s}", [V((0, 0, 0)), V((s * .22, -.03, .10)), V((s * .42, -.04, .26))], .020, bm_("twig", "#7a4a3a"), .007, e); hrod(f"smq{s}", V((s * .30, -.034, .165)), V((s * .44, -.04, .13)), .013, bm_("twig", "#7a4a3a"), .006, e); SA.append(e)
# people
PA = Act(Char("pa", shirt="#e8a02e", hair="#6a3d22"), 4); trousers(PA.ch, "#5a4a8a"); moust(PA.ch, "#6a3d22", .9); scarf2(PA.ch, "#e2333a"); HAT = _em("hat")
o = lathe("hatb", [(0, .175), (RX * .45, .168), (RX * .76, .130), (RX * .90, .070), (RX * .92, .012), (RX * 1.22, .022), (RX * 1.27, .034), (RX * 1.24, .008), (RX * .92, -.012), (0, -.012)], bm_("hat", "#4a3a8a", gloss=.3), "noline", 48, smooth=True); o.location = (0, .012, RZ * .56); A(HAT, o, .010); o = lathe("hatc", [(RX * .90, .016), (RX * .965, .016), (RX * .945, .056), (RX * .88, .056)], bm_("hatc", "#ffc62e"), "noline", 48); o.location = (0, .012, RZ * .56); o.parent = HAT
S1 = student(0, "s1"); rnd = random.Random(9); FL = []
f0 = T.ell("fl0", (1, 1, 1), ZERO, T.flat("bb_flake", "#ffffff"), c="noline", seg=10, rings=7); f0.visible_shadow = False
for i in range(460): o = f0 if i == 0 else f0.copy(); (sc.collection.objects.link(o) if i else None); FL.append((o, rnd.uniform(-7, 7), rnd.uniform(-8.6, -.35), rnd.uniform(0, 7.5), rnd.uniform(.75, 1.3), rnd.uniform(.017, .042), rnd.uniform(0, 6)))
if f0.name in [c.name for c in T.bpy.data.objects]: pass
[o.users_collection[0].name for o, *_ in FL]
ST = [ell_(f"pf{i}", (.07, .07, .07), ZERO, SN, .008) for i in range(9)]
finish_uv()
CAM = [(101, (2.7, -11.0, 1.35), (.10, 0, 3.55), 50), (122, (2.2, -10.4, 1.42), (.25, 0, 3.0), 50), (136, (1.9, -9.9, 1.48), (.0, -.3, 2.45), 50), (153, (1.3, -8.7, 1.55), (.10, -.6, 2.05), 50), (176, (.05, -5.2, 1.70), (-.55, -.1, 1.75), 48), (206, (-.90, -2.15, 1.70), (-.90, .3, 1.64), 42)]
def anim(f):
    glide(f, CAM, .8 * math.sin(f * .07), 9)
    w = .5 + .5 * math.sin(f * .21); gust = bump(f, 141, 16)
    d = (f - 96) * .035; x = .80 - d; k = ss((f - 141) / 4) * (1 - ss((f - 164) / 6)); arm = V((-.27, -.10, 1.33)); hold = V((.17, -.22, .95))
    lt = ss((f - 131) / 8); la = V((.27, .02, 1.34)).lerp(V((.34, .22, 1.16)), ss((f - 140) / 5)).lerp(V((.16, -.20, .86)), ss((f - 152) / 8))
    stroll(PA, f, x, -3.3 + .0 * d, -72, d, 1., .30, expr=ex(f, (0, "ck_strain"), (139, "shock"), (150, "pt_fear"), (160, "worried")), armL=tuple(V((.17, -.20, .82)).lerp(la, lt)), armR=tuple(V((-.17, -.20, .84 + .02 * math.sin(f)))), lean=.24 + .07 * gust, head_yaw=spl(f, (138, 0), (144, 1.0), (154, 1.0), (162, 0)), nb=138 < f < 160)
    hm_ = PA.ch.head.matrix_world.copy(); T0 = Matrix.LocRotScale(SMH.matrix_world.translation, Euler((0, .16, .3)), None)
    if f <= 139: HAT.matrix_world = hm_ @ Matrix.Rotation(.10 * gust * math.sin(f * 2.2), 4, "Y")
    else:
        u = clamp((f - 139) / 13, 0, 1); xx = .80 - (139 - 96) * .035; a = V((xx, -3.3, 1.19)); p = arc(a, SMH.matrix_world.translation, 1.0, u) + V((0, -.12 * math.sin(math.pi * u), 0)); fl = Euler((.5 * math.sin(math.pi * u), math.tau * ss(u) + .16 * u, .3 * u)); HAT.matrix_world = Matrix.LocRotScale(p, fl, None)
    b = math.exp(-(f - 152) / 5) * math.cos((f - 152) * 1.1) if f >= 152 else 0; SMH.scale = (1 + .10 * b, 1 + .10 * b, 1 - .13 * b); SMH.rotation_euler = (0, .10 * ss((f - 152) / 5), 0); [setattr(e, "rotation_euler", (0, -s * (.10 * math.sin(f * .5) + .35 * ss((f - 152) / 4)), 0)) for e, s in zip(SA, (-1, 1))]
    if f > 152: HAT.matrix_world = Matrix.Translation(V((0, 0, -.03 * b))) @ T0
    for i, o in enumerate(ST): u = (f - 152) / 14; a = math.tau * i / 9; o.location = (1.75 + (.2 + .45 * u) * math.cos(a), -2.55 + (.2 + .45 * u) * math.sin(a), 1.45 + .35 * math.sin(math.pi * u) - .5 * u * u); show(o, math.sin(math.pi * u) if 0 < u < 1 else 0)
    S1.at(-.90, .40, 0, .40); s = .5 - .5 * math.cos((f - 170) * .13); S1.pose(f, ex(f, (0, "bored"), (196, "tn_down")), look=0 if f < 190 else -1, armL=V((-.90 + .13, .12, WZ0 + .40 - .02 * s)), armR=V((-.90 - .15, .10, WZ0 + .40 - .02 * s)), poles=dict(L=(.5, -.1, -.4), R=(-.5, -.1, -.4)), head_tilt=.14 + .05 * s, head_nod=.10 + .04 * s, squash=1 - .02 * s, lean=.10)
    for e in PN: e.rotation_euler = (0, .035 * math.sin(f * .19 + e.location.x) + .05 * gust, 0)
    FC = [(V((-.90, .30, 1.62)), .30), (SMH.matrix_world.translation.copy(), .26), (V((PA.x, PA.y - .1, 1.15)), .27)]
    for o, x, y, z, v, r, ph in FL:
        t = f - 101; zz = (z - .085 * v * t) % 7.5 - .1; xx = (x + .135 * v * t + .15 * math.sin(t * .13 + ph) + 7) % 14 - 7; p = V((xx, y, zz)); o.location = p; q = r * ss((7 - abs(xx)) / .8) * ss((zz + .1) / .3) * clear_of(p, FC) * ss(((p - cam.location).length - .5) / .6); o.scale = (max(q, 1e-4) * 1.5, max(q, 1e-4), max(q, 1e-4) * 1.15); o.rotation_euler = (0, .55, 0)
    glide(f, CAM, .8 * math.sin(f * .07), 9)
import sys; sys.modules["post"].P["vig"] = .06          # white snow must not go grey at the edges
if __name__ == "__main__": run2(anim)
