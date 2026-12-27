# The wall of fame. 1080-1180 "Fish sauce, fake pills, French fries. What a career!"
# 1080 is the last picture of scene_harbour hanging in a frame; 1180 fills the picture with the fries photo = first picture of scene_diner's end part.
# photos/*.png are frames 1079, 686 and 1181 of this film (make them again after changing those scenes).
import os; os.environ["BLIGHT"] = "gallery"
from mkit import *; from mkit import _em, _hull, _cyl
FAKE, FRY, WHAT, CAR = 1102, 1127, 1153, 1160; PH = HERE_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos"); W, H = .63, 1.12
room("ga", -4, 4, 0, 5.2, tex("ga_wall", (1024, 1024), lambda d, S: wallpaint(d, S, "#6a3fb8", "#7448c4", "#ffce4a", 6)), boards("ga_fl", "#c87a4a", "#6a3438"), mk("ga_da", "#3a9aa0"), CRE, .92); [ib(f"gap{i}", .62, .05, .52, (-2.94 + .84 * i, -.045, .50), mk("ga_dp", "#4fb4b4"), .012, .007) for i in range(8)]
ib("gac", 8, .26, .20, (0, -.10, 4.9), CRE, .03, .010); rugell("garug", (0, -1.35, 0), 1.75, 1.05, "#e8414a", "#ffcf4a") if False else None
def frame3(n, path, x, z, col):
    e = _em(n); e.location = (x, 0, z + H / 2 + .17); m = mk("fr" + col[1:], col, gloss=.35); zc = -H / 2 - .17
    for i, (w, h, cx, cz) in enumerate(((W + .20, .10, 0, H / 2 + .05), (W + .20, .10, 0, -H / 2 - .05), (.10, H, -W / 2 - .05, 0), (.10, H, W / 2 + .05, 0))): ib(f"{n}b{i}", w, .075, h, (cx, -.050, zc + cz), m, .012, .0, e)
    q = box(n + "ink", W + .222, .05, H + .222, (0, -.036, zc), INKT, .012, c="noline"); q.parent = e; picture(n + "p", path, W, H, (0, -.068, zc), e); T.ell(n + "nl", (.030, .030, .030), (x, -.03, z + H / 2 + .20), GOLD, c="noline", seg=18, rings=10); return e
XS = (-.90, 0., .90); ZS = (2.36, 2.62, 2.36); F3 = [frame3("fa", PH + "/fish.png", XS[0], ZS[0], "#ffb52e"), frame3("fb", PH + "/pill.png", XS[1], ZS[1], "#ff6a7a"), frame3("fc", PH + "/fries.png", XS[2], ZS[2], "#4fc8e8")]
CROSS = _em("cross"); CROSS.parent = F3[1]
for s in (-1, 1): q = ir(f"cr{s}", (-.21 * s, 0, -.21), (.21 * s, 0, .21), .036, mk("ga_red", "#ff2f3a", gloss=.3), .012, CROSS); q.location.y += -.012 * s
ROS = _em("ros"); ROS.parent = F3[2]; pts = [((.105 if i % 2 else .125) * math.cos(TAU * i / 28), (.105 if i % 2 else .125) * math.sin(TAU * i / 28)) for i in range(28)]; bm = bmesh.new(); a = [bm.verts.new((x, -.012, z)) for x, z in pts]; b = [bm.verts.new((x, .012, z)) for x, z in pts]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % 28], a[(i + 1) % 28])) for i in range(28)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(ROS, T.mesh_obj("rosa", bm, mk("ga_bl", "#3f7ff0"), "noline", smooth=False), .009); q = _cyl("rosb", .070, .035, (0, -.012, 0), GOLD, X90); A(ROS, q, .007)
for s in (-1, 1): q = box(f"rosr{s}", .058, .014, .19, (s * .045, .012, -.155), mk("ga_bl", "#3f7ff0"), .003, c="noline"); q.rotation_euler = (0, -s * .22, 0); A(ROS, q, .008)
for i, (x, z, w, h, k) in enumerate(((-1.85, 2.75, .5, .4, 0), (-1.72, 2.0, .42, .34, 1), (1.85, 2.75, .5, .4, 1), (1.72, 2.0, .42, .34, 0), (-.80, 3.75, .46, .36, 1), (.80, 3.75, .46, .36, 0), (0, 3.86, .50, .38, 1))): framed(f"gf{i}", tom_pic() if k else pill_pic(), w, h, (x, 0, z), ("#ffb52e", "#4fc8e8", "#ff6a7a")[i % 3])
# podium, rope, plants
lth("pod", [(0, 0), (.62, 0), (.62, .11), (.54, .12), (.52, .235), (0, .235)], CRE, (0, -1.05, 0), .012, None, 56); lth("podr", [(.55, .11), (.57, .14), (.57, .17), (.55, .19)], GOLD, (0, -1.05, 0), .004, None, 56); PZ = .235
for s in (-1, 1): [lth(f"rp{s}{i}", [(0, 0), (.13, 0), (.12, .03), (.028, .05), (.024, .74), (.05, .76), (.05, .80), (0, .84)], GOLD, (s * x, y, 0), .008, None, 24) for i, (x, y) in enumerate(((.86, -1.40), (1.25, -.55)))]; a, b = V((s * .86, -1.40, .76)), V((s * 1.25, -.55, .76)); tubeobj(f"rpo{s}", [a.lerp(b, i / 12) - V((0, 0, .24 * math.sin(math.pi * i / 12))) for i in range(13)], .030, VEL, .009)
pot("gpa", (-1.32, -.32, 0), 1.2, "#ff9a3a", "#3fae5a", 9, 2); pot("gpb", (1.38, -.26, 0), 1.2, "#ff9a3a", "#3fae5a", 9, 5)
GP = [glow(f"ggl{i}", (XS[i], -.012, ZS[i]), .95, "#ffe0a0", .55, False) for i in range(3)]; finish_uv()
K = Ketch("kb", mirror=False, steth=True, gown=True); CF = confetti("cf", 64, 5); S1 = stars(8, "ws"); S2 = stars(6, "wt")
D0 = H / 2 / math.tan(D2(43 / 2)); FY = -.074
KS = [(1079, (XS[0], FY - D0 * .985, ZS[0]), (XS[0], 0, ZS[0]), 43), (1086, (XS[0] + .01, FY - D0 * 1.10, ZS[0]), (XS[0] + .01, 0, ZS[0]), 43), (1097, (-.34, -2.10, 2.46), (-.36, 0, 2.47), 43), (1105, (-.03, -1.98, 2.60), (-.02, 0, 2.61), 43), (1116, (.14, -1.96, 2.60), (.10, 0, 2.60), 43), (1127, (.80, -1.98, 2.40), (.82, 0, 2.39), 43), (1137, (.80, -2.25, 2.36), (.80, 0, 2.35), 43), (1152, (.04, -5.0, 1.72), (.02, 0, 1.66), 44), (1165, (-.02, -4.90, 1.72), (0, 0, 1.68), 44), (1180, (XS[2], FY - D0 * .985, ZS[2]), (XS[2], 0, ZS[2]), 43)]
KICKS += [(FAKE + 2, .5), (FRY + 2, .3), (CAR, .4)]
def anim(f):
    C.ARM_L = .27; [show(o, 0) for o in (*S1, *S2)]
    for i, e in enumerate(F3): t0 = (1084, FAKE + 1, FRY + 1)[i]; d = f - t0; sw = (.07 if i else .03) * math.exp(-d / 11) * math.sin(d * .55) if d > 0 else 0; sw *= 1 - ss((f - 1168) / 6); e.rotation_euler = (0, sw, 0)
    u = (f - FAKE + 4) / 6; on(CROSS, f >= FAKE - 3); CROSS.location = (0, lerp(-.75, -.120, ss(u)), -H / 2 - .17 + .06); k = lerp(1.7, 1, ss(u)); CROSS.scale = (k,) * 3; burst(S1, f, FAKE + 1, (XS[1], -.16, ZS[1]), .40, .62, .05, 12)
    k = spring((f - FRY + 3) / 14., 9., 5.) if f > FRY - 3 else 0; on(ROS, k > .03); ROS.scale = (max(.03, k),) * 3; ROS.location = (-W / 2 - .145, -.125, -.19); burst(S2, f, FRY + 1, (XS[2] - W / 2 - .145, -.16, ZS[2] + H / 2 - .02), .20, .34, .045, 12)
    # the graduate
    j1 = bump(f, CAR + 4, 6); j0 = bump(f, 1148, 4); w = math.sin(f * .55); K.pose(f, 0, -1.05, k=1.28, yaw= 5 * math.sin(f * .12), ex=pick(f, "smug", (1147, "dl_wink"), (WHAT + 2, "dl_joy"), (1172, "laugh")), z=PZ + .20 * j1, aL=(.46, -.08, .72 + .05 * w), aR=(-.46, -.08, .72 - .05 * w) if f >= CAR - 4 else (-.335, -.10, .315), sq=1 + .07 * j1 - .08 * bump(f, CAR - 3, 4) - .06 * bump(f, CAR + 11, 3), tilt=.06 * math.sin(f * .24), look=0); K.grad.location = (0, 0, .05 * bump(f, CAR + 7, 5)); K.tas.rotation_euler = (.25 * math.sin(f * .6), .35 * math.sin(f * .45 + 1), 0)
    for i, (o, a, b, c) in enumerate(CF):
        t = f - WHAT - 1 - c * 5; on(o, t > 0)
        if t > 0: s_ = -1 if i % 2 else 1; x = s_ * (.12 + 1.35 * a * (1 - math.exp(-t / 5))); y = -1.55 - .5 * b if a > .72 else -.40 - .35 * b; x = s_ * (.10 + .85 * a) if a > .72 else x; z = 1.0 + (1.0 + .25 * b) * (1 - math.exp(-t / 5)) - .020 * t * (1 + c) - .0009 * t * t; o.scale = (1.5,) * 3; o.location = (x + .05 * math.sin(t * .3 + i), y, z); o.rotation_euler = (t * .3 + i, t * .23 + i * 2, t * .11)
    camk(f, KS, 14, V((0, -.07, 2.4)) if f < 1146 or f > 1172 else V((0, -.9, 1.3)))
run2(anim)
