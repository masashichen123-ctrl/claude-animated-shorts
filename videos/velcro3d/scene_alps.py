# The walk in the mountains. 121-258 "In the nineteen forties, a Swiss engineer named George went walking in the mountains with his dog."
import os; os.environ["BLIGHT"] = "alps"
from vkit import *; from vkit import _em, _hull, _cyl, _solid
F0, F1 = 121, 258; DIVE, FOLLOW, POP, WIPE = 200, 209, 225, 248
# ---------------- set
PK = pic("peaks", peaks_tex(), 48, 48 * 2000 / 3600, (0, 16, -3 + 24 * 2000 / 3600), d=.02)
g = T.box("ground", (60, 22, .1), (0, 5, -.05), T.toon("al_gr", "#ffffff", tex=tex("al_mead", (1024, 1024), meadow), shadow=(.50, .56, .78)), c="noline"); T.uv_box(g, 2.2)
def hill(name, x, y, rx, ry, rz, c):
    o = T.ell(name, (rx, ry, rz), (x, y, -.05), T.toon("al_h" + c[1:], "#ffffff", tex=tex("al_ht" + c[1:], (512, 512), lambda d, S: meadow(d, S, c, 7)), shadow=(.52, .58, .80)), c="noline", seg=64, rings=40); sph_uv(o, .35); _hull(o, .020, taper=0)
for i, (x, y, rx, ry, rz, c) in enumerate(((-9, 12.5, 7, 2.2, 2.7, "#58ac58"), (0, 13.2, 8, 2.2, 2.2, "#50a462"), (9.5, 12.5, 7.5, 2.2, 3.0, "#5cb050"), (-4.5, 10.0, 5, 2.0, 1.5, "#6cba48"), (6.0, 10.0, 5.6, 2.0, 1.7, "#68b84c"), (13, 9.5, 5, 2, 1.6, "#6cba48"))): hill(f"hi{i}", x, y, rx, ry, rz, c)
def pathp(d, S):
    R_ = random.Random(2); d.rectangle((0, 0, *S), fill="#e2bd84")
    for i in range(260):
        x, y, r = R_.uniform(0, S[0]), R_.uniform(0, S[1]), R_.uniform(3, 11); c = R_.choice(("#d6ac70", "#eccb98", "#c99c64")); [d.ellipse((x + o - r, y - r * .6, x + o + r, y + r * .6), fill=c) for o in (-S[0], 0, S[0])]
bm = bmesh.new(); n = 120; X = [-14 + 28 * i / n for i in range(n + 1)]; A0 = [bm.verts.new((x, -1.02 + .07 * math.sin(x * 1.7) + .04 * math.sin(x * 4.1), .012)) for x in X]; B0 = [bm.verts.new((x, .36 + .07 * math.sin(x * 1.3 + 2) + .04 * math.sin(x * 3.7), .012)) for x in X]; [bm.faces.new((A0[i], A0[i + 1], B0[i + 1], B0[i])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); pa = T.mesh_obj("path", bm, T.toon("al_pa", "#ffffff", tex=tex("al_pathp", (512, 512), pathp), shadow=(.58, .52, .80)), "noline", smooth=False); T.uv_box(pa, 1.2)
chalet("ch0", -2.7, 5.2, 1.0, 10, "#b0683a", "#9a4438", 1); chalet("ch1", 3.9, 6.4, .95, -12, "#c07a42", "#7a4a5a", 2, "#ffd23f"); chalet("ch2", -8.0, 7.0, 1.05, 14, "#a85f3a", "#8a3f34", 3, "#ff8fd0"); chalet("ch3", 9.5, 6.6, 1.0, -14, "#b0683a", "#9a4438", 4)
R = random.Random(4)
for i, (x, y, h) in enumerate(((-5.2, 6.4, 2.6), (-4.6, 8.0, 2.9), (-.4, 7.6, 2.7), (.7, 8.4, 3.0), (1.5, 6.9, 2.2), (6.3, 7.6, 2.8), (7.2, 5.6, 2.3), (-6.2, 4.3, 2.4), (11.6, 6.0, 2.9), (6.0, 9, 3.0), (-10.6, 5.6, 2.7), (12.8, 7.6, 3.), (-1.0, 9.2, 2.8), (2.6, 9.0, 2.9))): pine(f"pi{i}", x, y, h, i)
WP = mv("fence", "#fff1d6", shade=(.76, .70, .86)); FP = []
for i in range(22): x = -10.5 + 1.0 * i; FP.append([V((x, 1.62, -.1)), V((x, 1.62, .62))])
for z in (.24, .48): FP.append([V((-10.8 + .5 * i, 1.62, z + .012 * math.sin(i * 1.9))) for i in range(45)])
tubes("fence", FP, .034, WP, .009)
FC = ["#ff4f6a", "#ffd23f", "#ffffff", "#b06af0", "#ff8a3c"]
def flowers(name, pts):
    """bunches of flowers: all stalks one mesh, heads one mesh per colour"""
    tubes(name + "s", [[V((x, y, -.02)), V((x + .01, y, z * .5)), V((x + .02, y, z))] for x, y, z, k, c in pts], .0075, mv("stalk", "#3f9a3c"), .004, None, 6)
    for ci in range(5):
        L = []
        for x, y, z, k, c in pts:
            if c != ci: continue
            for j in range(5): a = math.tau * j / 5 + x * 7; b = T.bm_sphere(1, 10, 8); [setattr(v, "co", V((x + .02 + (.034 * math.cos(a) + v.co.x * .028) * k, y + v.co.y * .018 * k, z + (.034 * math.sin(a) + v.co.z * .028) * k))) for v in b.verts]; L.append(b)
        if L: o = merged(f"{name}h{ci}", L, mv("fl" + FC[ci][1:], FC[ci])); _hull(o, .006, taper=0)
    L = []
    for x, y, z, k, c in pts: b = T.bm_sphere(1, 10, 8); [setattr(v, "co", V((x + .02 + v.co.x * .020 * k, y - .016 * k + v.co.y * .016 * k, z + v.co.z * .020 * k))) for v in b.verts]; L.append(b)
    o = merged(name + "m", L, mv("flm", "#ffb52e")); _hull(o, .004, taper=0)
P_ = []
for i in range(120):
    x = R.uniform(-6, 9); y = R.choice((R.uniform(.55, 1.45), R.uniform(1.9, 3.6), R.uniform(-1.9, -1.2))); P_.append((x, y, R.uniform(.10, .24), R.uniform(.9, 1.5), i % 5))
flowers("fl", P_)
def tuft(name, x, y, s, m): r = random.Random(name); o = spikes(name, [((r.uniform(-.05, .05) * s, r.uniform(-.05, .05) * s, -.02), (math.cos(a) * .7, math.sin(a) * .5 - .1, 1.0), s * r.uniform(.26, .42), s * .045) for a in [math.tau * k / 8 for k in range(8)]], m); o.location = (x, y, 0); _hull(o, .006, taper=0)
GR = [mv("tu1", "#4fae3c", shade=(.50, .56, .76)), mv("tu2", "#86c93e", shade=(.54, .56, .74))]
for i in range(44): x = -7 + .37 * i + R.uniform(-.1, .1); y = (.62, -1.35, 1.35, 2.6, -1.75, 3.6)[i % 6] + R.uniform(-.1, .1); tuft(f"tf{i}", x, y, .8 + .25 * (i % 3), GR[i % 2])
for i, (x, y, s) in enumerate(((-5.5, 2.6, .7), (.2, 4.4, .8), (6.4, 3.4, .8), (1.9, 3.3, .5), (8.6, 2.9, .8), (-.9, 3.0, .45))): puffball(f"bu{i}", [(0, 0, .30 * s, .46 * s), (.5 * s, .05, .22 * s, .36 * s), (-.5 * s, .08, .20 * s, .34 * s)], BUSHM2 if i % 2 else BUSHM3, .012).location = (x, y, 0)
for i, (x, y, r) in enumerate(((-1.9, .74, .16), (1.35, .82, .20), (-3.6, -1.25, .15), (1.0, -1.42, .13), (5.2, .8, .2))): o = T.ell(f"ro{i}", (r, r * .7, r * .6), (x, y, r * .2), mv("rock", "#b9bdd0"), c="noline", seg=18, rings=12); _hull(o, .009, taper=0)
# the cow at the fence
CW = _em("cow"); CW.location = (1.05, 2.55, 0); CWH, CBR = mv("cowb", "#c47a48"), mv("cowm", "#ffeede"); E_("cwb", (.50, .24, .27), (0, 0, .72), CWH, CW, .012); epatch("cwp", (0, 0, .72), (.50, .24, .27), (.2, -1, .3), .55, CBR, CW, .15, .004); epatch("cwq", (0, 0, .72), (.50, .24, .27), (-.9, -.7, .5), .40, CBR, CW, .15, .004)
for x, y in ((-.32, -.12), (.32, -.12), (-.30, .13), (.34, .13)): A(CW, _cyl(f"cwl{x}{y}", .052, .58, (x, y, .27), CWH), .010)
CH = _em("cowh"); CH.parent = CW; CH.location = (-.52, -.10, .98); CH.rotation_euler = (0, 0, -.45); E_("cwh", (.15, .19, .16), (0, 0, 0), CWH, CH, .011); E_("cwz", (.125, .10, .095), (0, -.155, -.070), CBR, CH, .009); CJ = E_("cwj", (.085, .060, .035), (0, -.170, -.150), CBR, CH, .007)
for x in (-1, 1): E_(f"cwe{x}", (.026, .012, .034), (x * .062, -.168, .052), EYEB, CH, .004); E_(f"cwg{x}", (.008, .004, .010), (x * .062 - .008, -.181, .064), GLW, CH, 0); E_(f"cwn{x}", (.014, .008, .018), (x * .042, -.252, -.060), INKM, CH, 0); E_(f"cwr{x}", (.095, .030, .045), (x * .195, .02, .055), CWH, CH, .008, (0, x * .35, 0)); tubes(f"cwo{x}", [[V((x * .085, .0, .12)), V((x * .13, -.01, .17)), V((x * .135, -.02, .235))]], .024, mv("horn", "#fff0d0"), .007, CH, 10, .010)
o = torus("cwc", .150, .022, (.07, .03, -.13), (.6, 0, 0), RED, c="noline", seg=30, rs=8); A(CH, o, .006); BL = _em("bell"); BL.parent = CH; BL.location = (.02, -.09, -.215); lath("cwbl", [(0, .0), (.04, -.01), (.055, -.09), (.075, -.12), (0, -.115)], GLD, ZERO, .007, BL, 24)
# butterflies
BF = []
for i, c in enumerate(("#ffd23f", "#ff7fc0", "#ffffff")):
    e = _em(f"bf{i}"); w = []
    for x in (-1, 1):
        h_ = _em(f"bfw{i}{x}"); h_.parent = e; bm = bmesh.new(); pts = [(0, -.012), (.055, -.05), (.075, -.015), (.05, .005), (.085, .045), (.06, .075), (.012, .035)]; bm.faces.new([bm.verts.new((x * px, 0, pz)) for px, pz in pts][::x]); o = T.mesh_obj(f"bfm{i}{x}", bm, mv("bf" + c[1:], c), "noline", smooth=False); _solid(o, .005); o.parent = h_; _hull(o, .005, taper=0); w.append(h_)
    A(e, rod(f"bfb{i}", V((0, 0, -.035)), V((0, 0, .045)), .007, INKM, c="noline"), 0); BF.append((e, w))
# the burdock thicket: big leaves, purple heads, burrs
BM = burr_mesh(); BX, BY = 3.42, -.28
def burdock(name, x, y, s, m, seed, nb=9):
    e = _em(name); e.location = (x, y, 0); r = random.Random(seed); o = puffball(name + "p", [(0, 0, .34 * s, .40 * s), (.36 * s, .02, .24 * s, .32 * s), (-.36 * s, .04, .24 * s, .32 * s), (.12 * s, -.10 * s, .62 * s, .27 * s), (-.18 * s, .02, .60 * s, .24 * s)], m, .013, .9); o.parent = e
    for i in range(nb): a = math.tau * i / nb; z = r.uniform(.35, .98); b = inst(f"{name}b{i}", BM, .052 * s + .010 * (i % 3), (s * r.uniform(-.55, .55) * (1.2 - z), -.30 * s * (1.25 - z) - .05, z * s)); b.parent = e; b.rotation_euler = (i, 2 * i, 0)
    return e
TH = [burdock("bd0", BX - .52, BY + .42, 1.05, BUSHM2, 1), burdock("bd1", BX + .30, BY + .50, 1.2, BUSHM3, 2), burdock("bd2", BX - .22, BY - .34, .80, BUSHM3, 3, 11), burdock("bd3", BX + .62, BY - .26, .86, BUSHM2, 4, 11)]
burdock("bd4", 5.6, .1, 1.1, BUSHM2, 5); burdock("bd5", 6.5, -.6, 1.0, BUSHM3, 6); burdock("bd6", -5.2, .9, .8, BUSHM2, 7)
finish_uv(); sc.view_settings.exposure = .04
# ---------------- cast
GE = george("ge", hat=True); DG = Pet("dog"); GB = cover_char(GE.ch, BM, "gb", True); DB = cover_pet(DG, BM, "db"); ST = starset(8, "st"); LV = Leaves("lv", 14, .055); LW_ = LeafWipe(BM); STICK = tubes("stick", [[V((0, 0, 0)), V((.01, 0, .4)), V((-.006, 0, .7)), V((0, 0, .97))]], .017, WOODP, .006)
for o in LV.o: o.data.materials[0] = mv("lfg", "#63b83c")
X0, V_ = -1.35, .0375
def gx(f): return X0 + V_ * (min(f, FOLLOW) - 121)
def dx(f): return gx(f) + .92 + .10 * math.sin((f - 121) * .05)
def fly(f, t0, i, org):
    """green leaves and bits thrown out of the thicket"""
    r = random.Random(i * 5 + t0); t = f - t0; o = LV.o[i]; a = r.uniform(0, 6.3); v = r.uniform(.012, .030); vz = r.uniform(.045, .085); z = org[2] + vz * t - .0030 * t * t
    if 0 < t < 20 and z > .02: o.location = V((org[0] + v * math.cos(a) * t, org[1] - .10 - .4 * abs(v * math.sin(a)) * t, z)); o.rotation_euler = (t * .23 + i, t * .17, t * .1); show(o, min(1, t / 3) * (1 - ss((t - 12) / 8)))
def anim(f):
    reset(ST); LV.reset(); w = math.sin(f * .2)
    for i, (e, ws) in enumerate(BF): t = f * .045 + i * 2.1; e.location = ((.2, 1.7, 3.6)[i] + .45 * math.sin(t) + .012 * (f - 121) * (i != 2), (.75, 1.05, .95)[i], (1.35, 1.45, 1.55)[i] + .16 * math.sin(t * 2.3)); e.rotation_euler = (.3, 0, .5 * math.sin(t)); [setattr(h_, "rotation_euler", (0, 0, (-1) ** j * (.15 + 1.1 * abs(math.sin(f * .75 + i))))) for j, h_ in enumerate(ws)]
    CH.rotation_euler = (.05 * math.sin(f * .07), .05 * math.sin(f * .10), -.45 + .75 * ss((f - 150) / 45)); CJ.location = (.018 * math.sin(f * .33), -.170, -.150 + .010 * math.sin(f * .66)); BL.rotation_euler = (0, .35 * math.sin(f * .30), 0)
    # the dog: trots ahead, sniffs, dives, comes up full of burrs
    sh = damp(f - DIVE - 6, 26, 1.7) + damp(f - FOLLOW - 10, 20, 1.9)
    for i, e in enumerate(TH): e.rotation_euler = (.03 * sh * (-1) ** i, .075 * sh * (1 if i % 2 else -1), 0); e.scale = (1 + .03 * sh, 1, 1 - .03 * sh)
    if f < DIVE: d = dx(f) - dx(121); DG.pose(f, dx(f), -.44, 0, 90 - 14 * bump(f, 170, 22), "walk", d=d, mouth="open", pant=True, hy=-.55 * bump(f, 178, 20) - .20, nod=.02 * w, look=(-.5 * bump(f, 178, 24) + .4, .1), ear=.18 * abs(math.sin(d / .24 * math.pi)), wagv=.9, brow="up" if f > 188 else None, wide=1 + .12 * fade(f, 188, 194))
    elif f < DIVE + 11:
        u = (f - DIVE) / 11; x0 = dx(DIVE - 1) + .03; DG.pose(f, lerp(x0, BX + .02, u), lerp(-.44, BY + .06, u), .42 * math.sin(math.pi * u) - .30 * ss((u - .6) / .4), 90, "walk", d=.12, mouth="open", hy=-.2, nod=lerp(-.25, .45, u), ear=.7, brow="up", wide=1.12, roll=0, legs=((.07, -.33, .06), (-.07, -.33, .06), (.075, .33, .08), (-.075, .33, .08)))
    else:
        k = ss((f - POP) / 7); wob = damp(f - POP - 4, 6, 1.1); DG.pose(f, BX - .36, BY + .02, lerp(-.42, .16, k) + .03 * wob, lerp(60, 14, k), "stand", mouth="none", eye="open", brow="sad" if f > POP + 9 else "up", look=(.7 if (f // 9) % 2 else -.4, .4), wide=1.15, hy=.12 * w, nb=True, ear=.2, wag=0)
    DB.grow(1. if f > DIVE + 13 else 0.)
    # George
    d = gx(f) - X0; hit = ss((f - FOLLOW) / 9)
    if f < FOLLOW:
        c = d / .66 + .30; n = math.floor(c); u = c - n; tip = V((X0 + .66 * (n + (ss((u - .62) / .38)) - .30) + .46, -.86, .012 + .13 * math.sin(math.pi * clamp((u - .62) / .38)))); hd = V((gx(f) + .27 + .05 * math.sin(d / .33 * math.pi), -.72, .86 + .02 * w))
        hy_ = -.55 * bump(f, 160, 26) ; ex = "dl_joy" if f < 150 else "happy" if f < 178 else "gr_awe" if f < 196 else "smile" if f < DIVE else "pt_scream"; walk(GE, f, gx(f), -.44, 64, d, 1., .33, expr=ex, armR=hd, head_tilt=.05 * w, head_yaw=hy_ * .8 - .25)
        STICK.location = tip; STICK.rotation_mode = "QUATERNION"; STICK.rotation_quaternion = (hd - tip).to_track_quat("Z", "Y")
    else:
        n = f - FOLLOW; u = min(1, n / 9); x = lerp(gx(FOLLOW), BX + .34, u); k = ss((f - POP - 2) / 7); z = .30 * math.sin(math.pi * u) - .92 * ss((u - .45) / .55); z = lerp(z, -.36, k) + .03 * damp(f - POP - 6, 6, 1.1)
        if n < 10: GE.at(x, lerp(-.44, BY + .10, u), 76, z); GE.pose(f, "pt_scream", nb=True, breathe=False, lean=.55 * u, armL=(.30, -.42, .95), armR=(-.30, -.42, .95), legs=((.10, .20 * u, .10 * u), (-.10, .45 * u, .22 * u)))
        else: GE.at(BX + .34, BY + .12, lerp(40, 4, k), z); GE.pose(f, "shock" if f < POP + 12 else "worried", nb=True, armL=(.34, -.10, .80 + .015 * w), armR=(-.34, -.10, .80 - .015 * w), look=1 if (f // 10) % 2 else -1, head_tilt=.05 * w)
        s0 = V((gx(FOLLOW) + .27, -.72, .86)); t = n; STICK.location = V((s0.x - .02 * t, -.86 - .012 * t, .012 + max(0, .05 * t - .0040 * t * t))); STICK.rotation_mode = "QUATERNION"; STICK.rotation_quaternion = Euler((1.45 * ss(n / 13), 0, 1.2 * ss(n / 13))).to_quaternion()
    GB.grow(1. if f > FOLLOW + 10 else 0.)
    for i in range(7): fly(f, DIVE + 8, i, (BX, BY, .75)); fly(f, FOLLOW + 8, 7 + i, (BX + .3, BY, .75))
    burst(ST, f, POP + 3, (BX, BY - .55, 1.12), .55, .85, .075, 15)
    glide(f, [(121, (0, -2.0, 5.2), (0, 16, 8.5), 40), (133, (-.35, -3.2, 3.9), (-.1, 7, 4.2), 41), (148, (.15, -4.6, 1.85), (.22, 0, 1.12), 44), (175, (1.05, -4.75, 1.25), (1.10, 0, .84), 44), (200, (2.08, -4.65, 1.10), (2.14, 0, .84), 44), (222, (3.25, -3.85, 1.10), (3.38, 0, .86), 42), (F1, (3.50, -2.95, 1.12), (3.45, 0, .90), 41)], 0, 8, (gx(f) + .3, -.4, .8) if f > 140 else (0, 8, 3))
    LW_.set((f - WIPE) / 20)
KICKS += [(DIVE + 9, .35), (FOLLOW + 9, .6)]
if __name__ == "__main__": run2(anim)
