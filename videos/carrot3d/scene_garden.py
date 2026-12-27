# The vegetable garden. 0-111 "Carrots used to be PURPLE! And yellow. And white."
# 0 = the picture the kid's drawing turns into (scene_fridge ends on it); 111 ends in the blue sky (scene_asia begins there).
import os; os.environ["BLIGHT"] = "garden"
from ckit import *; from ckit import _em, _hull, _cyl
PURP, YELL, WHIT, DROP, UP = 31, 62, 91, 95, 102
HZ = .15                                   # height of the row the hero stands on
sky_("garden", ((0, "#f4fcff"), (.30, "#c4ebff"), (.46, "#7cc8ff"), (.70, "#3a9cf6"), (1, "#1f80ea")), ((.36, .42, 1.0), (.63, .46, .9), (.52, .25, .8), (.80, .36, 1.1), (.20, .32, 1.0), (.50, .60, .6)))
GR = grassmat(); o = T.box("gr", (60, 50, .1), (0, 20, -.05), GR, c="noline"); T.uv_box(o, 1.9)
H1 = tn("cr_h1", "#ffffff", tex=tex("cr_h1", (1024, 1024), lambda d, S: grass(d, S, "#5cbc58", ("#6aca62", "#50ae50")))); H2 = tn("cr_h2", "#ffffff", tex=tex("cr_h2", (1024, 1024), lambda d, S: grass(d, S, "#4aa878", ("#56b684", "#419a6e"))))
mound_("hl0", -9, 30, 14, 6, 4.4, H1, ol=.05); mound_("hl1", 8, 34, 15, 6, 5.0, H2, ol=.05); mound_("hl2", 0, 40, 18, 6, 5.6, H2, ol=.05)
SM = soilmat(); o = T.box("bed", (9, 3.4, .1), (0, .55, -.038), SM, c="noline"); T.uv_box(o, 1.)
ridge("r0", -4.5, 4.5, .10, HZ + .02, 1.05, SM, 1); ridge("r1", -4.5, 4.5, 1.05, .16, .62, SM, 2); ridge("r2", -4.5, 4.5, 1.85, .16, .58, SM, 3)
def cabbage(n, x, y, k=1., c="#7fd05a", c2="#4fae58"):
    e = _em(n); e.location = (x, y, .16); e.scale = (k,) * 3; A(e, T.ell(n + "h", (.15, .15, .14), (0, 0, .10), mk("cab" + c[1:], c), c="noline", seg=20, rings=14), .010)
    for i in range(7):
        a = TAU * i / 7; b = T.bm_sphere(1, 14, 10)
        for v in b.verts: x_, y_, z_ = v.co; t = (z_ + 1) / 2; v.co = V((x_ * .125 * (.5 + .6 * t), y_ * .020 - .10 * t * t - .07, z_ * .13 + .10))
        o = T.mesh_obj(f"{n}l{i}", b, mk("cab" + c2[1:], c2), "noline"); o.rotation_euler = (.22, 0, a); A(e, o, .009)
for i, x in enumerate((-2.35, -1.62, -.9, .92, 1.64, 2.36)): cabbage(f"cb{i}", x, 1.05, (1.05, .95, 1.1)[i % 3])
def sunflower(n, x, y, h, yaw=0):
    e = _em(n); e.location = (x, y, 0); tubeobj(n + "s", [V((0, 0, -.02)), V((.02, 0, h * .5)), V((0, -.03, h))], .022, LEAF2, .008, e); hd = _em(n + "h"); hd.parent = e; hd.location = (0, -.05, h); hd.rotation_euler = (.18, 0, D2(yaw)); hd.scale = (1.25,) * 3
    P_ = []
    for i in range(14): a = TAU * i / 14; b = T.bm_sphere(1, 10, 8); b.transform(Matrix.Rotation(a, 4, "Y") @ Matrix.Translation((0, 0, .175)) @ Matrix.Diagonal((.040, .016, .075, 1))); P_.append(b)
    A(hd, merged(n + "p", P_, mk("sunp", "#ffc21f", shade=(.84, .56, .50)), "noline"), .009); A(hd, _cyl(n + "c", .115, .05, (0, -.02, 0), mk("sunc", "#7a4326"), X90), .008)
    for s, z in ((-1, .34), (1, .52)): b = T.ell(f"{n}l{s}", (.13, .018, .06), (s * .13, 0, h * z), LEAF, c="noline", seg=16, rings=10); b.rotation_euler = (0, -s * .45, 0); A(e, b, .008)
    return e
SF = [sunflower(f"sf{i}", x, y, h, yw) for i, (x, y, h, yw) in enumerate(((-1.55, 2.55, 1.75, 8), (-2.35, 2.75, 2.1, 12), (1.62, 2.6, 1.95, -8), (2.45, 2.8, 1.65, -14), (-3.2, 2.7, 1.8, 14), (3.25, 2.7, 2.0, -14)))]
CW = mk("fnc", "#fffaf0", shade=(.74, .72, .90)); [ib(f"fr{j}", 11, .05, .08, (0, 3.30, z), CW, .01, .010) for j, z in enumerate((.42, .84))]
for i in range(25):
    x = -4.56 + .38 * i; o = prism_(f"fp{i}", [(-.10, -.1), (.10, -.1), (.10, 1.02), (0, 1.16), (-.10, 1.02)], .05, CW); o.location = (x, 3.22, 0); _hull(o, .010, taper=0)
# watering can and a basket left and right
wc = _em("wc"); wc.location = (-.50, -1.10, .0); wc.rotation_euler = (0, 0, 3.5); wc.scale = (.85,) * 3; M_ = mk("can", "#35b0d8", gloss=.5); A(wc, lathe("wcb", [(0, 0), (.17, 0), (.18, .02), (.155, .30), (0, .31)], M_, "noline", 32), .010); tubeobj("wcs", [V((-.13, 0, .06)), V((-.26, 0, .16)), V((-.36, 0, .33))], .030, M_, .009, wc); q = lathe("wcr", [(0, .05), (.075, .045), (.03, -.04), (0, -.04)], M_, "noline", 20); q.location = (-.38, 0, .37); q.rotation_euler = (0, -.75, 0); A(wc, q, .008); tubeobj("wch", [V((.14, 0, .06)), V((.27, 0, .12)), V((.29, 0, .28)), V((.20, 0, .40)), V((.0, 0, .43)), V((-.10, 0, .31))], .018, M_, .008, wc)
for i, (x, y, k) in enumerate(((-.78, -1.40, .7), (.10, -1.55, .55), (.82, -1.45, .7), (-.25, -1.5, .6), (-1.3, -1.3, .8), (1.35, -1.3, .8))): tuftg(f"tg{i}", x, y, k)
for i, (x, y, c) in enumerate(((-.16, -1.36, "#ff7aa8"), (.16, -1.42, "#ffffff"), (-.92, -1.28, "#ffffff"), (.98, -1.30, "#ff7aa8"))): flower(f"fw{i}", x, y, c, .15)
finish_uv()
# ---------------- cast
P0 = Car("pc", "p", 3); Y0 = Car("yc", "y", 21); W0 = Car("wc_", "w", 40); RB = Rabbit("rb"); OC = plant("oc", "o", None, .62); CL = Clods("cl", 14); CL2 = Clods("cm", 14); HO = [hole("ho0", -.50, .26, HZ + .01, .15), hole("ho1", .50, .26, HZ + .01, .15), hole("ho2", 0, 0, HZ + .01, .14)]; S1 = stars(9, "ga"); S2 = stars(6, "gb"); S3 = stars(6, "gc")
KS = [(-1, (.0, -2.28, 1.00), (0, 0, .93), 41), (14, (.03, -2.20, .98), (0, 0, .93), 41), (30, (.05, -2.50, 1.02), (0, 0, .96), 41), (54, (-.10, -3.65, 1.12), (-.03, 0, .84), 42), (74, (-.10, -4.05, 1.16), (.0, 0, .80), 42), (90, (.10, -4.15, 1.12), (.02, 0, .79), 42), (100, (.08, -4.10, 1.12), (.02, 0, .86), 42), (112, (.02, -3.7, 1.3), (0, 3.0, 4.6), 44)]
KICKS += [(PURP + 1, .6), (YELL + 1, .5), (WHIT + 1, .5)]
def spring_up(f, t0, d0=-1.05):
    """height of a carrot that shoots out of the ground: (z, squash)"""
    if f < t0 - 3: return None, 1
    if f < t0 + 1: u = (f - t0 + 3) / 4; return lerp(d0, .10, u * u * (2 - u)), 1.10
    u = f - t0 - 1; z = .34 * 4 * (u + 2.2) / 12 * (1 - (u + 2.2) / 12) if u < 9.8 else 0; return max(0, z), 1 + .10 * bump(f, t0 + 3, 4) - .16 * bump(f, t0 + 12, 3.5) + .05 * bump(f, t0 + 17, 3.5)
def anim(f):
    CL.reset(); CL2.reset(); [show(o, 0) for o in (*S1, *S2, *S3)]
    # the hero: hands on the hips, hop on "purple", looks at the two others
    j = hop(f, PURP - 3, .11, 11); th = fade(f, PURP + 6, PURP + 11) * (1 - fade(f, 56, 62)); ex = pick(f, "smug", (10, "smile"), (22, "ip_sly"), (PURP - 1, "dl_joy"), (50, "dl_wink"), (YELL + 1, "gr_awe"), (76, "tn_glad"), (WHIT + 1, "ck_awe"), (103, "dl_joy"))
    look = 1 if 64 <= f < 82 else 0; turn = 16 * fade(f, YELL + 2, YELL + 7) * -1 * (1 - fade(f, 84, 90)) + 14 * fade(f, WHIT + 2, WHIT + 7) * (1 - fade(f, 102, 106)); sq = 1 - .08 * bump(f, PURP - 4, 3) + .08 * bump(f, PURP + 2, 4) - .09 * bump(f, PURP + 9, 3) - .02 * bump(f, 12, 5) + .02 * math.sin(f * .24)
    P0.pose(f, 0, 0, 0, ex, z=HZ + j, aL="hip", aR="hip", sq=sq, tilt=.045 * math.sin(f * TAU / 56) * (1 - fade(f, 100, 108)), turn=turn, look=(2 if turn < -5 else 1 if turn > 5 else 0) if False else 0, lag=.10 * math.sin(f * TAU / 28 - .8) * .5 + .18 * bump(f, PURP + 9, 5))
    halo(S1, f, PURP - 1, (0, .30, HZ + .74), .50, .84, .105, 20)
    # yellow and white shoot out of the row
    for car, t0, x, exs, cl, S_ in ((Y0, YELL, -.50, ("laugh", "dl_joy", "smile"), CL, S2), (W0, WHIT, .50, ("dl_joy", "cc_teeth", "smile"), CL2, S3)):
        z, s_ = spring_up(f, t0)
        if z is None: car.root.location = (x, .26, -9); continue
        up = 1 - .75 * fade(f, t0 + 10, t0 + 17); wv = math.sin(f * .55) * .05; zc = .215
        car.pose(f, x, .26, 0, pick(f, exs[0], (t0 + 9, exs[1]), (t0 + 26, exs[2])), z=HZ + z, k=.80, sq=s_, aL=(.34 + .06 * up, -.10, lerp(.40, .86, up) + wv), aR=(-.34 - .06 * up, -.10, lerp(.40, .86, up) - wv), tilt=.05 * math.sin(f * .22 + x), lag=.25 * bump(f, t0 + 12, 5), turn=(12 if x < 0 else -12) * fade(f, t0 + 14, t0 + 20)); cl.burst(f, t0 - 1, V((x, .20, HZ + .02)), .032, .080, .0085, 36, .02); halo(S_, f, t0 + 2, (x, .55, HZ + .72), .34, .56, .075, 14)
    for h, t0 in zip(HO, (YELL, WHIT, -20)): show(h, fade(f, t0 - 4, t0) if t0 > 0 else 1)
    # the rabbit nibbles, lets its carrot fall and stares
    rx, ry = .47, -1.22; st = fade(f, DROP - 5, DROP); lk = max(.55 * fade(f, 66, 72), st); RB.pose(f, rx, ry, -42 - 38 * fade(f, DROP - 6, DROP + 2), .012, .74, hy=-.22 * lk, ht=.05 * math.sin(f * .2) * (1 - st), hn=-.10 * st, ears=lerp(.42 + .06 * math.sin(f * .3), 1.0, st), eyes=lerp(1, 1.42, st), px=lerp(0, -.8, lk), pz=.5 * st, paws=((.052, -.240, .315 - .05 * st), (-.052, -.240, .315 - .05 * st)), sq=1 + .07 * bump(f, DROP + 1, 5), chew=1 - fade(f, 84, 90))
    Rz = Matrix.Rotation(RB.root.rotation_euler.z, 3, "Z"); d = (Rz @ V((-.10, -1., -.42))).normalized(); p = RB.w((0, -.205, .435 + .006 * math.sin(f * 1.3) * (f < 86))) + d * .31; t = f - (DROP - 5)          # it slips as the paws open; tip at the mouth, leaves point away from it
    if t <= 0: put(OC, p, d, .50)
    else:
        g = V((rx, ry, 0)) + V((-.50, -.10, .058)); T_ = 8.; u = clamp(t / T_); q = p.lerp(g, u); q.z = lerp(p.z, g.z, u ** 1.5) + .035 * abs(math.sin((t - T_) * .5)) * math.exp(-(t - T_) / 4) * (t > T_); put(OC, q, d.lerp(V((-.85, -.5, .06)), ss(u)), .50)
    for e, i in zip(SF, range(9)): e.rotation_euler = (0, .02 * math.sin(f * .07 + i), 0)
    camk(f, KS, 9, V((0, -.1, .9)))
run2(anim)
