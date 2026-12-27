# scene_home.py: frames 965-1044 of "treadmill": a living room of the sixties. The newspaper goes down, the mover rolls the treadmill in, the dog tries it first
import os; os.environ["BLIGHT"] = "sixties"
from tmkit import *
from tmkit import _em, _hull, _cyl, _solid
YB, XL, XR, H = 2.5, -3.5, 3.5, 3.7
def wall_(d, S):          # wild circles
    w, h = S; d.rectangle((0, 0, w, h), fill="#ff8a2e"); q = w // 2
    for i in range(3):
        for j in range(3):
            x, y = i * q, j * q
            for r, c in ((.46, "#ffd23a"), (.35, "#ff5a8a"), (.24, "#fff0c8"), (.12, "#ff8a2e")): d.ellipse((x - q * r, y - q * r, x + q * r, y + q * r), fill=c)
    for i in range(2):
        for j in range(2): x, y = (i + .5) * q, (j + .5) * q; r = q * .15; d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill="#c83a6a")
WAL = ttex("h60", tex("tm_h60", (1024, 1024), wall_), sh=(.66, .54, .72)); DO0, DO1, DOH = 1.35, 2.75, 2.45
slab("w0", DO0 - XL + .3, .3, H + .2, ((XL - .3 + DO0) / 2, YB + .15, H / 2), WAL, 1.5); slab("w1", XR + .3 - DO1, .3, H + .2, ((DO1 + XR + .3) / 2, YB + .15, H / 2), WAL, 1.5); slab("w2", DO1 - DO0, .3, H - DOH + .1, ((DO0 + DO1) / 2, YB + .15, (H + DOH) / 2 + .05), WAL, 1.5)
FL = ttex("hfl", P.planks("tm_hfl", "#d88a50", "#a85f34", 6, seed=9), sh=(.64, .52, .74)); slab("fl", 7.6, 9.6, .1, (0, -2.0, -.05), FL, 2.)
for s_ in (-1, 1): q = slab(f"sw{s_}", .3, 9.4, H + .2, (s_ * (XR + .15), YB - 4.6, H / 2), WAL, 1.5); q.visible_shadow = False
q = box("cei", 7.6, 9.6, .1, (0, YB - 4.7, H + .05), m_("hcei", "#fff0d8", shade=(.80, .72, .84)), 0); q.visible_shadow = False; ib("cr", 7.0, .14, .16, (0, YB - .07, H - .08), CREAM, .02, .012)
for i, (a, b) in enumerate(((XL, DO0 - .14), (DO1 + .14, XR))): ib(f"sk{i}", b - a, .06, .18, ((a + b) / 2, YB - .03, .09), CREAM, .01, .010)
lattice("dfr", [(DO0 - .14, DO0 + .02), (DO1 - .02, DO1 + .14)], [(DOH - .02, DOH + .14), (-.07, .011)], YB - .08, YB + .34, CREAM, .012)
# outside the door: porch, street garden, sun
def osky(d, S): gradient(d, S, "#3a9cf2", "#8ed4ff", "#f2fbff"); clouds_(d, S, ((.30, .42, .6), (.62, .34, .7), (.80, .5, .5)))
o = pic("sky", tex("tm_hsky", (1600, 1100), osky), 26, 16, (4, 20, 4), d=.02); slab("law", 26, 16, .1, (4, YB + .3 + 8, -.10), ttex("glawn", tex("tm_lawn", (1024, 1024), lambda d, S: meadow(d, S)), sh=(.52, .62, .74)), 2.4); slab("pth", 1.5, 12, .05, (2.05, YB + 6.3, -.05), m_("gpath", "#ffe6a8", shade=(.74, .60, .70)), 1, .012)
for i, (x, y, r) in enumerate(((.4, 8, 1.2), (4.2, 8.5, 1.4), (6.4, 9, 1.4), (-1.8, 9, 1.4))): puffball(f"bs{i}", [(x - r * .7, y, .5, r * .6), (x + r * .7, y, .5, r * .62), (x, y, .85, r * .8)], m_("bush" + str(i % 2), ("#4fc05a", "#38a860")[i % 2], shade=(.50, .60, .74)), .028, .8, 18)
D_ = _em("door"); D_.location = (DO0 + .01, YB + .40, 0); D_.rotation_euler = (0, 0, D2(100)); A(D_, box("d0", 1.34, .07, DOH - .08, (.67, 0, DOH / 2), TEALK, .012), .012)
# furniture: sunburst clock, telly, lava lamp, shag rug, orange sofa, bubble lamp, plant
SC = _em("sc"); SC.location = (-.55, YB - .09, 2.75)
for i in range(16): a = TAU * i / 16; r = .52 if i % 2 else .40; q = tubes(f"scr{i}", [[V((.18 * math.cos(a), 0, .18 * math.sin(a))), V((r * math.cos(a), 0, r * math.sin(a)))]], .020, GOLDK, 0, None, 8, .010); A(SC, q, .007)
A(SC, _cyl("sc0", .22, .07, (0, -.02, 0), m_("scf", "#fff6e0"), X90), .010); [setattr(q := box(f"sch{i}", .024, .012, L, (L * .42 * math.sin(a), -.068, L * .42 * math.cos(a)), INKT, 0), "rotation_euler", (0, a, 0)) or setattr(q, "parent", SC) for i, (L, a) in enumerate(((.12, 1.0), (.17, -1.1)))]
TVX = -.75; ib("tvs", 1.15, .46, .46, (TVX, YB - .36, .36), WOODK, .03, .012); [tubes(f"tvl{x}", [[V((TVX + x * .42, YB - .36, .16)), V((TVX + x * .50, YB - .38, -.05))]], .030, WOODD, .008, None, 10) for x in (-1, 1)]; ib("tv0", .92, .42, .68, (TVX, YB - .36, .95), m_("tvc", "#ff5a4a"), .06, .013); ib("tv1", .62, .05, .50, (TVX - .10, YB - .585, .97), DARKK, .06, .009)
def telly(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#aef0ff"); d.ellipse((w * .28, h * .16, w * .72, h * .92), fill="#ffd23a", outline="#3a2f6a", width=14); [d.ellipse((w * x - 20, h * .40, w * x + 20, h * .40 + 52), fill="#3a2f6a") for x in (.41, .59)]; d.arc((w * .38, h * .46, w * .62, h * .76), 10, 170, fill="#3a2f6a", width=14)
pic("tvp", tex("tm_tv", (520, 420), telly), .53, .41, (TVX - .10, YB - .622, .97), None, 1.12, .012); [E_(f"tvk{i}", (.036, .03, .036), (TVX + .34, YB - .59, 1.10 - .13 * i), GOLDK, None, .006) for i in range(3)]; tubes("ant", [[V((TVX, YB - .34, 1.28)), V((TVX - .26, YB - .34, 1.72))], [V((TVX, YB - .34, 1.28)), V((TVX + .26, YB - .34, 1.72))]], .012, STEELB, .006, None, 8)
LX = .55; ib("lt", .50, .44, .07, (LX, YB - .42, .66), CREAM, .03, .010); [tubes(f"ltl{x}", [[V((LX + x * .16, YB - .42, .64)), V((LX + x * .20, YB - .42, -.05))]], .024, WOODD, .007, None, 8) for x in (-1, 1)]; lath("lv0", [(0, .69), (.13, .69), (.075, .86), (.11, .90), (.06, 1.30), (0, 1.30)], m_("lava", "#ff7ad0", shade=(.80, .60, .80), gloss=.5), (LX, YB - .42, 0), .010, None, 28); lath("lv1", [(0, 1.30), (.066, 1.30), (.045, 1.40), (0, 1.40)], STEELB, (LX, YB - .42, 0), .008, None, 24); [E_(f"lvb{i}", (.034 + .01 * (i % 2), .02, .044), (LX + .02 * (-1) ** i, YB - .50 + .008 * i, .98 + .10 * i), m_("lvb", "#ffe45a"), None, 0) for i in range(3)]
bm = bmesh.new(); n = 72; R0 = 1.75
va = [bm.verts.new((R0 * (1 + .025 * (i % 2)) * math.cos(TAU * i / n), .80 * R0 * (1 + .025 * (i % 2)) * math.sin(TAU * i / n), .030)) for i in range(n)]; bm.faces.new(va); o = T.mesh_obj("rug", bm, m_("rug", "#8a4ae0", shade=(.60, .52, .78)), "noline", smooth=False); o.location = (.15, -.35, 0); _hull(o, .012, taper=0)
for i, (r, c) in enumerate(((1.35, "#ff7ab0"), (.95, "#ffd23a"))): q = _cyl(f"rg{i}", 1., .006, (.15, -.35, .034 + .008 * i), m_("rug" + str(i), c)); q.scale = (r, r * .8, 1)
SX = -2.35; ib("so0", 1.75, .82, .34, (SX, .70, .28), m_("sofa", "#ff4f8a"), .08, .014); ib("so1", 1.85, .28, .82, (SX, 1.14, .58), m_("sofa", "#ff4f8a"), .10, .014); [ib(f"so2{x}", .24, .86, .52, (SX + x * .92, .70, .42), m_("sofa2", "#e03a78"), .09, .013) for x in (-1, 1)]; [E_(f"so3{i}", (.19, .09, .19), (SX + x, .92, .68), m_("cus" + str(i), c), None, .009) for i, (x, c) in enumerate(((-.6, "#ffd23a"), (.62, "#22b0a0")))]
for i, (x, y, c) in enumerate(((-1.75, .4, "#ffd23a"), (.95, 1.0, "#22b0a0"))): e = pendant(f"pl{i}", (x, y, 2.85), .85, c, 1.5)
pot("pl", (3.12, 1.95, 0), 2.0, "#22b0a0"); pot("pl2", (1.02, 2.12, 0), 1.6, "#ffd23a"); framed("fr", tex("tm_fr60", (420, 520), lambda d, S: (d.rectangle((0, 0, *S), fill="#22b0a0"), d.ellipse((60, 60, 260, 260), fill="#ffd23a"), d.ellipse((170, 230, 390, 450), fill="#ff5a4a"))), .60, .74, (-2.35, YB, 2.35), "#fff0d0")
# ---------------- people, dog, treadmill of the time, newspaper
DAD, MUM, MV = dad60(), mum60(), mover_(); DG = Pet("dg", "dog", 1.12); ML = Mill("ml", "#22b0a0", "#fff4dc", old=True, slot=False)
def news(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff6e0"); d.rectangle((int(w * .06), int(h * .06), int(w * .94), int(h * .115)), fill="#4a4478"); d.rectangle((w * .06, h * .16, w * .62, h * .46), fill="#ffb84a"); d.ellipse((w * .20, h * .19, w * .48, h * .43), fill="#ff6a5a")
    for i in range(9): d.rectangle((w * .67, h * (.165 + .034 * i), w * (.93 if i % 4 != 3 else .84), h * (.176 + .034 * i)), fill="#a49cc0")
    for c in range(3):
        for i in range(12): x = w * (.06 + .305 * c); d.rectangle((x, h * (.51 + .035 * i), x + w * (.26 if i % 5 != 4 else .18), h * (.521 + .035 * i)), fill="#a49cc0")
    d.line((w / 2, 0, w / 2, h), fill="#e8d8b8", width=6)
NP = Sheet("np", tex("tm_news", (1100, 1000), news), .84, .70, 14, 10); finish_uv(); F0 = 965
DX_, DY_ = -.62, -1.35; ROLL0, ROLL1 = 986, 1009
def anim(f):
    # dad in front lowers his newspaper
    lo = ss((f - 966) / 12); wn = ss((f - 984) / 8); DAD.at(DX_, DY_, lerp(6, 34, ss((f - 976) / 9)), 0); fold = lo
    yw = D2(lerp(6, 34, ss((f - 976) / 9))); R_ = Matrix.Rotation(yw, 3, "Z"); c0 = V((0, -.40, lerp(1.17, .66, lo))); O = V((DX_, DY_, 0))
    tilt = lerp(.0, .55, lo)
    def npf(u, v): x = (u - .5) * .84 * (1 - .10 * fold); y = (v - .5) * .70; q = c0 + V((x, -.07 * (1 - abs(2 * u - 1) ** .8) * (.6 + fold) + .02 * math.sin(v * 3 + f * .3) - y * math.sin(tilt) * .9, -y * math.cos(tilt))); return tuple(O + R_ @ q)
    NP.shape(npf); hl, hr = V(npf(.985, .52)), V(npf(.015, .52))
    DAD.pose(f, "neutral" if f < 972 else "gr_awe" if f < 990 else "shock" if f < 1006 else "pt_huh" if f < 1021 else "laugh", armL=hl, armR=hr, head_yaw=lerp(0, 34, ss((f - 976) / 8)) + 6 * math.sin(f * .2) * lo, bob=.02 * abs(math.sin(f * .4)) * (f > 1021), head_nod=0)
    # mover pushes the treadmill in through the door
    u = eo(clamp((f - ROLL0) / (ROLL1 - ROLL0)), 1.8); A_, B_ = V((2.05, 5.0, 0)), V((1.05, -.10, 0)); mid = V((2.05, 1.9, 0)); P_ = (1 - u) ** 2 * A_ + 2 * u * (1 - u) * mid + u * u * B_; dP = 2 * (1 - u) * (mid - A_) + 2 * u * (B_ - mid); yaw = math.degrees(math.atan2(dP.x, -dP.y)); yaw = lerp(0, yaw, ss(u * 3)); yaw = lerp(yaw, -24, ss((u - .55) / .45)); jolt = .02 * abs(math.sin(u * 22)) * (1 - u) * (u > 0)
    DGP = None; ML.at(P_.x, P_.y, yaw, jolt); RM = Matrix.Rotation(D2(yaw), 3, "Z"); wd = lambda p: P_ + RM @ V(p) + V((0, 0, jolt))
    s = max(0, f - 1016); ph = 0 if s <= 0 else (s * s / 24 if s < 12 else 6 + (s - 12)) * .085; ML.belt(ph * .60)
    let = ss((f - ROLL1 - 1) / 7); back = V((0, 1.42, 0)); q_ = wd(back); q_.z = 0; tgt = wd((-1.08, 1.30, 0)); tgt.z = 0; st = q_.lerp(tgt, ss((f - 1012) / 12)); dist = u * 5.6 + ss((f - 1012) / 12) * 1.0; m = 1 - ss((f - ROLL1 - 13) / 4); hb_ = [wd((x, .93, .30)) for x in (.26, -.26)]
    k = {}
    if let < 1: k = dict(armL=wd((.20, 1.0, .62)).lerp(st + RM @ V((.2, -.06, .56)), let), armR=wd((-.20, 1.0, .62)).lerp(st + RM @ V((-.2, -.06, .56)), let))
    wk(MV, f, st.x, st.y, yaw, dist, m if f >= ROLL0 else 0, .34, expr="ck_strain" if f < ROLL1 - 2 else "grin" if f < 1020 else "laugh", lean=.26 * (1 - let) * (f >= ROLL0), **k)
    # bar at the back for pushing
    # mum claps beside the sofa
    cl = .5 + .5 * math.sin(f * .9); MUM.at(-.06, 1.30, 28); MUM.pose(f, "neutral" if f < 984 else "gr_awe" if f < 1004 else "dl_joy", armL=(.06 + .06 * cl, -.25, .80) if f > 1000 else (.17, -.05, .52), armR=(-.06 - .06 * cl, -.25, .80) if f > 1000 else (-.17, -.05, .52), bob=.03 * abs(math.sin(f * .35)) * (f > 1000), head_yaw=lerp(-40, 6, ss((f - 980) / 8)))
    # dog: sits by the telly, runs over, jumps on, runs on the belt with flying ears
    J0, J1 = 1007, 1016; S0 = V((.05, -.55, 0)); on_ = wd((0, .10, BELTZ)); near = wd((-.95, .15, 0)); near.z = .04; side = yaw
    if f < 996: DG.pose(f, S0.x, S0.y, .040, lerp(25, 60, ss((f - 984) / 6)), "sit", look=(.4, .1), mouth="smile", wag=1, brow=.4)
    elif f < J0: t = ss((f - 996) / (J0 - 996)); p = S0.lerp(near, t); aa = math.degrees(math.atan2(near.x - S0.x, -(near.y - S0.y))); DG.pose(f, p.x, p.y, lerp(.040, .04, t), lerp(60, aa, ss((f - 995) / 4)), "walk", d=t * (near - S0).length * 1.0, mouth="open", wag=1)
    elif f < J1:
        t = (f - J0) / (J1 - J0); w = ss(t); p = near.lerp(on_, w); aa = math.degrees(math.atan2(near.x - S0.x, -(near.y - S0.y))); DG.pose(f, p.x, p.y, lerp(.04, on_.z, w), lerp(aa, yaw, w), "stand", mouth="open", wag=1, hop=.42 * math.sin(math.pi * t))
    else: DG.pose(f, on_.x, on_.y, on_.z + .02 * abs(math.sin(ph * TAU)), yaw, "walk" if s > 0 else "stand", d=ph * .60, mouth="open", wag=1, tilt=.10 * math.sin(ph * TAU), brow=.3)
    K = [(964, (-.62, -2.42, 1.17), (-.62, -1.70, 1.17), 46), (968, (-.58, -2.60, 1.20), (-.60, -1.5, 1.17), 46), (980, (-.40, -4.0, 1.55), (.10, .0, 1.22), 48), (994, (.10, -4.7, 1.62), (.70, .6, 1.10), 48), (1008, (.42, -4.5, 1.50), (.70, .0, .98), 47), (1022, (.62, -4.0, 1.30), (.72, .0, .86), 46), (1034, (.90, -3.74, 1.17), (.81, .0, .79), 46), (1040, (1.58, -1.7, 1.78), (1.82, 1.8, 1.80), 46), (1045, (2.05, 2.45, 1.90), (2.25, 4.45, 2.33), 32)]          # up and out through the open door into the blue, the gym starts in the same blue
    camk(f, K, 7)
run2(anim)
