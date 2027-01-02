# The harbour. 598-717: "The Navy tries it. And soon two thousand ships look like THAT." Opens out of splashes of paint, a running sailor paints a whole ship, a crane lifts the admiral over the fleet; ends in a round black iris.
import os, sys; os.environ["BLIGHT"] = "zday"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zkit import *; from zkit import _em, _hull, _cyl, _hx
WV = [(.10, 9.0, 62, .050, .6, 1.5), (.05, 4.1, 18, .040, 2.0, 1.4), (.07, 21., 100, .06, 0., 1.3)]
WM, _ = watermat("w", ("#0a78b8", "#12b4d0", "#6cf0e4"), ("#0a78b8", "#12b4d0", "#6cf0e4"), z=(-.22, .26), hz=(60., 210.), haze=("#a8ecf4", "#a8ecf4"), fade=(24., 70.)); S = FSea("sea", WV, WM, r0=80., R=300., n=190, s_=5.2, inkr=(16., 48.))
PAT["zgrey2"] = (lambda u, z: (np.abs(z - 1.05) < .02).astype(int), ("#9aa3b4", "#7f889c")); HM, HK = wipemat("zb_new", ptex("zgrey2", 4096), ptex("zebra", 8192), 1., 0., .10); SH = Ship("sh", HM, .026)
# ---------------- the fleet: two meshes, many ships, six paints
KEYS = ("blue", "orange", "green", "wave", "zebra", "check"); PM = {k: pmat(k, 4096) for k in KEYS}; b0 = PM["zebra"]; N1 = bakeship(Ship("n1", b0, .035, False, 33), "n1m"); N2 = bakeship(Ship("n2", b0, .075, False, 17, False), "n2m"); FL = []; r = random.Random(4); j = 0
for row in range(15):
    y = 13. + 11.5 * row + .30 * row ** 2; w = 28 + y * .52; n = int(2 * w / 31) + 1
    for i in range(-(n // 2), n // 2 + 1):
        x = i * 31. + (15.5 if row % 2 else 0) + r.uniform(-1.6, 1.6); o = inst(f"fl{j}", N1 if row < 3 else N2); o.rotation_mode = "XYZ"; o.visible_shadow = row < 4; paintof(o, b0, PM[KEYS[(j * 5 + row * 2) % 6]]); FL.append((o, x + 4.6, y, r.uniform(0, 6), r.uniform(-.05, .05) + math.pi * (r.random() < .5))); j += 1
# ---------------- the quay
QZ = .55; STN = T.toon("hb_stone", "#ffffff", tex=ctex("quay", (1024, 1024), lambda d, S_: (d.rectangle((0, 0, *S_), fill="#d9c3a4"), [d.line((0, y, S_[0], y), fill="#a98f7c", width=9) for y in range(0, S_[1], 170)], [d.line((x + (85 if k % 2 else 0) * 1, k * 170, x + (85 if k % 2 else 0), k * 170 + 170), fill="#a98f7c", width=9) for k in range(7) for x in range(0, S_[0], 256)])), shadow=(.62, .56, .84)); q = box("quay", 60, 14, 2.4, (0, -9.35, QZ - 1.2), STN); T.uv_box(q, 2.6); ib("edge", 60, .42, .20, (0, -2.62, QZ + .02 - .06), T.toon("hb_edge", "#f2e2c4", shadow=(.66, .60, .86), ao=False), .016)
def bollard(n, x, y): o = lathe(n, [(0, 0), (.15, 0), (.12, .10), (.11, .26), (.19, .30), (.19, .37), (.12, .42), (0, .43)], BLKM, "noline", 28); o.location = (x, y, QZ); I(o, .012)
[bollard(f"bo{i}", x, -3.05 - .55) for i, x in enumerate((-8.4, -3.4, 1.4, 8.9))]
CRT = T.toon("hb_crate", "#ffffff", tex=P.planks("hb_crate", "#d89a54", "#8a5634", 4, joints=False, size=512, seed=3), shadow=(.60, .50, .80), ao=False)
for i, (x, y, z, s, a) in enumerate(((-6.6, -5.0, 0, .85, 8), (-5.7, -5.5, 0, .7, -14), (-6.5, -5.05, .85, .6, 25), (7.4, -4.6, 0, .8, 12), (8.2, -5.1, 0, .7, -9))): o = ib(f"cr{i}", s, s, s, (x, y, QZ + z + s / 2), CRT, .014, rot=(0, 0, D2(a))); T.uv_box(o, s)
for i, (x, y, c) in enumerate(((-4.6, -4.35, "#262033"), (-4.1, -4.75, "#fffaf0"), (-.1, -4.7, "#2f7fe8"), (.45, -5.0, "#ff8a2a"), (2.5, -4.5, "#fffaf0"), (6.5, -4.9, "#2fae7a"))): o = _cyl(f"bk{i}", .20, .40, (x, y, QZ + .20), sf("hbtin", "#cfd6e4", gloss=.4)); I(o, .012); o = _cyl(f"bkp{i}", .175, .02, (x, y, QZ + .405), sf(f"hbp{c[1:]}", c, gloss=.4)); I(o, 0)
# ---------------- the crane with its box, the admiral in it
CX, CY = 4.6, -4.5; TW = V((9.6, -7.2, 0)); YE = sf("hb_yel", "#ffb62e", gloss=.25); L_ = [(TW + V((a * .5, b * .5, QZ)), TW + V((a * .3, b * .3, 15.))) for a in (-1, 1) for b in (-1, 1)]; seg = list(L_)
for k in range(9): z0, z1 = k / 9, (k + 1) / 9; seg += [(L_[a][0].lerp(L_[a][1], z0), L_[b][0].lerp(L_[b][1], z1)) for a, b in ((0, 1), (1, 3), (3, 2), (2, 0))]
tp = V((TW.x, TW.y, 15.)); ed = V((CX, CY, 17.2)); dx = (ed - tp); up_ = V((0, 0, .8)); seg += [(tp, ed), (tp + up_ * 1.4, ed)] + [(tp.lerp(ed, k / 7) + up_ * 1.4 * (1 - k / 7), tp.lerp(ed, (k + .5) / 7)) for k in range(7)] + [(tp.lerp(ed, (k + .5) / 7), tp.lerp(ed, (k + 1) / 7) + up_ * 1.4 * (1 - (k + 1) / 7)) for k in range(6)]; o = tubes("crane", seg, .060, YE, 8); I(o, .018, None, False)
BX = _em("bx"); [ib(f"bxa{s}", 1.10, .05, .42, (0, s * .46, .23), CRT, .011, BX) for s in (-1, 1)]; [ib(f"bxb{s}", .05, .87, .42, (s * .525, 0, .23), CRT, .011, BX) for s in (-1, 1)]; ib("bxf", 1.04, .86, .05, (0, 0, .045), CRT, .010, BX); [T.uv_box(o_, .5) for o_ in bpy.data.objects if o_.name.startswith("bx") and o_.type == "MESH" and not o_.name.endswith("_i")]
ROPE = sf("zrope", "#e0b878"); t = tubes("bxr", [((a * .56, b * .50, .05), (a * .56, b * .50, 2.05)) for a in (-1, 1) for b in (-1, 1)] + [((a * .56, b * .50, 2.05), (0, 0, 2.75)) for a in (-1, 1) for b in (-1, 1)], .020, ROPE, 8); I(t, .008, BX, False); [ib(f"bxt{s}", 1.24, .06, .06, (0, s * .50, 2.05), CRT, .010, BX) for s in (-1, 1)]; [ib(f"bxu{s}", .06, .94, .06, (s * .56, 0, 2.05), CRT, .010, BX) for s in (-1, 1)]; I(torus("hook", .10, .030, (0, 0, 2.86), X90, BLKM, c="noline", seg=30, rs=10), .010, BX, False); WI = tubes("wire", [((0, 0, 2.95), (0, 0, 18))], .018, INKT, 6); WI.parent = BX
AD = ride(admiral("a1", "#aaa2d2", 1.25, 4, .75), BX)
# ---------------- the running painter, gulls, hills
S1 = sailor1("s1", 3); S2 = sailor2("s2", 8); LB_ = _em("lb"); I(rod("lbh", V((0, -.30, 0)), V((0, .80, 0)), .020, sf("zbh", "#e8a24a", gloss=.3), c="noline"), .008, LB_, False); I(box("lbf", .34, .06, .06, (0, .83, 0), BRASSM, .006), .008, LB_, False); I(box("lbb", .34, .13, .10, (0, .92, 0), sf("zbb" + BLK[1:], BLK), .014), .009, LB_, False)
FG = [FlyGull(f"fg{i}", k) for i, k in enumerate((1.0, .9, 1.))]; CLM = soft('zcl', '#ffffff', shade=(.74, .80, .98), lo=-.2, hi=1.0); [cloud_(f"c{i}", p, s, i + 1, CLM) for i, (p, s) in enumerate((((-70, 230, 34), 13.), ((-20, 250, 50), 15.), ((48, 240, 32), 13.), ((95, 220, 54), 14.), ((-120, 200, 60), 15.), ((25, 260, 74), 15.)))]
SM = Smoke("sm", 16, "#6a6488", life=70); C2_ = Cover("cpnt", "#fffaf0", BLK, seed=5); IR = Iris(); finish_uv(); tinted((), skip=("char_outline",)); KICKS += [(699, 1.2)]
E_ = lambda f, *ks: next((k[1] for k in reversed(ks) if f >= k[0]), ks[0][1]); XR = lambda f: key(f, (598, -6.6), (664, 8.6), e=lambda u: max(0, min(1, u)) if u < .85 else .85 + .15 * (1 - (1 - (max(0, min(1, u)) - .85) / .15) ** 2) * .999)
def anim(f):
    g = f - 598; sky("#1668e0", "#48aaf6", "#d8f4ff", "#1fb0c8"); AMB.default_value = (1, 1, 1, 1); light((.42, .80, -.60), 1.); S.D = .012 * g; OFFK.default_value = (S.D, 0, 0, 1)
    M = SH.root; M.location = (0, 0, .03 * math.sin(g * .075)); M.rotation_euler = (.008 * math.sin(g * .06), -.004 * math.sin(g * .075), 0)
    for o, x, y, p, a in FL: o.location = (x, y, .06 * math.sin(g * .07 + p)); o.rotation_euler = (.012 * math.sin(g * .06 + p), .008 * math.sin(g * .05 + p), a)
    # ---- painter runs along the quay, the paint follows his brush
    x = XR(f); y = -3.06; run = 1 - ss((f - 655) / 9); d = x + 6.6; walk(S1, f, x, y, 84 + 10 * (1 - run), d, run, .62, armL=(0, 0, 0), armR=(0, 0, 0)); S1.z = QZ; xb = x - .10; zb = 1.42 + .16 * math.sin(f * .55) * run; tp_ = side(s2u(xb / LB(zb / 2.0)), zb, -1, .045)[0]; sh_ = anchor(S1, (.105, 0, .84)); H, dd = reach(sh_, tp_, .97); s = .13 * math.sin(d / 1.24 * TAU) * run
    H = V((x + .10, y + .22, QZ + .74)); dd = (tp_ - H).normalized(); H2 = H - dd * .24 + V((0, -.02, 0)); H = tp_ - dd * .97; wv = ss((f - 668) / 6)
    S1.pose(f, E_(f, (598, "cc_teeth"), (612, "dl_joy"), (655, "tm_pant")), armL=H, armR=H2, legs=S1.__dict__.get("lg_") or [tuple(V(b).lerp(V(q), run)) for q, b in zip(walk_feet(d / 1.24, .62, .12), ((.085, 0, 0), (-.085, 0, 0)))], bob=.030 * abs(math.sin(d / 1.24 * TAU)) * run, lean=.16 * run, head_tilt=.05 * math.sin(f * .3), nb=True); aimy(LB_, H, dd, (0, 0, 1)); HK.default_value = s2u(max(-.999, min(.999, xb / LB(.7)))) if f < 664 else lerp(s2u(xb / LB(.7)), 12.6, ss((f - 664) / 6))
    su = -.40; S2.at(su * LB(1.), -1.05, 12); S2.z = float(ZT(su)) + M.location.z; S2.pose(f, E_(f, (598, "pt_ooh"), (615, "laugh")), armL=(.17, -.26, .66), armR=(-.26, -.08, 1.10 + .06 * math.sin(f * .7)), head_yaw=lerp(-.4, .6, ss((f - 604) / 40)), head_nod=.15)
    # ---- admiral goes up in his box
    u = ss((f - 640) / 56); bz = QZ + .03 + 8.6 * u + .05 * math.sin(f * .13) * u; BX.location = (CX, CY, bz); BX.rotation_euler = (.020 * math.sin(f * .10) * u, .035 * math.sin(f * .083) * u, 0); WI.scale = (1, 1, 1); dz = ss((f - 698) / 4)
    yw = key(f, (640, 20), (655, 30), (666, 40), (674, 38), (686, -40), (694, -34), (701, 2), (717, -2)); q = (f - 699) * .42
    AD.at(0, -.06, yw); AD.z = .075; aL = V((.27, -.20, .52)).lerp(V((.24, -.13, 1.02)), ss((f - 664) / 6) * (1 - ss((f - 692) / 5))); aR = V((-.27, -.20, .52)); 
    AD.pose(f, E_(f, (598, "skeptical"), (640, "nervous"), (656, "pt_ooh"), (672, "gr_awe"), (698, "tn_dizzy")), armL=tuple(aL.lerp(V((.30, -.20, .54)), dz)), armR=tuple(aR), head_yaw=.10 * math.sin(f * .16) * (1 - dz) + .16 * math.sin(q) * dz, head_tilt=.05 * math.sin(f * .12) + .20 * math.cos(q) * dz, head_nod=-.16 - .10 * ss((f - 690) / 8), lean=.03 + .05 * math.sin(q + 1) * dz, look=0)
    for i, b in enumerate(FG): t = f - 660; b.put(V((-3.5 + 3.2 * i + .09 * t, 4.5 + 2. * i, 10.6 + .9 * i + .3 * math.sin(f * .06 + i))), 4 + 6 * math.sin(f * .05 + i), f + i * 9, .9, 8 * math.sin(f * .05 + i))
    bpy.context.view_layer.update(); SM.go(g + 200, lambda b: SH.funnel(1 if int(b * 7) % 2 else -1), lambda b: V((-.030, .030, .055)), .62)
    # ---- camera: runs with the painter, then goes up with the admiral
    cz = bz; cams(f, [(598, 0, 646, (x + 2.9, -7.6, 1.75), (x + .55, -2.6, 1.62), 47, (x + 2.2, -8.0, 1.8), (x + 1.0, -2.6, 1.60), 47, 1.0, 9, V((x, y, 1.3)), .0), (630, 24, 690, (CX - .9, CY - 3.9, cz + 1.75), (CX - .25, CY, cz + 1.10), 48, (CX - .55, CY - 3.7, cz + 2.10), (CX - .10, CY, cz + 1.18), 50, -1.0, 9, V((CX, CY, cz + 1.2)), .1), (686, 14, 718, (CX - .40, CY - 3.3, cz + 2.05), (CX - .02, CY, cz + 1.20), 48, (CX - .10, CY - 2.75, cz + 1.90), (CX, CY, cz + 1.20), 46, 1.5, 9, V((CX, CY, cz + 1.2)), .1)])
    S.set(g); C2_.set(1 - (f - 598) / 9 if f < 607 else 0); IR.set(lerp(2.3, .0, ss((f - 706) / 10)) if f > 706 else 9, .06, .0)
if __name__ == "__main__": air_noshadow(); finish(anim, set(S.objs))
