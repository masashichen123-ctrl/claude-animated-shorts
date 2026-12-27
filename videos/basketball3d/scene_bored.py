# frames 206-375 of basketball3d: the eighteen bored students indoors, their teacher walks up and down, the clock runs, "fast"
import os; os.environ["BLIGHT"] = "gym"
from bkit import *
from bkit import _em
H = Hall(far=False); JN = naismith(); CK, CH = wclock("ck", (0, 1.60, 4.08), .46)
SM = [student(i) for i in range(18)]; [droop(a, .20) for a in SM]; EXB = ("bored", "tn_down", "skeptical", "neutral")
PX_ = bm_("dumb", "#4a4a78", gloss=.5)
def dumb(n): e = _em(n); hrod(n + "a", V((0, 0, .05)), V((0, 0, .27)), .020, bm_("wood", "#ffb45a"), .007, e); [ell_(f"{n}{i}", (.075, .075, .070), (0, 0, z), PX_, .010, e) for i, z in enumerate((.06, .27))]; return e
DB = dumb("db"); bench("bn1", (0, -.62, 0), 3.7); MB = [oldball("mb0"), oldball("mb1")]
hb("mat", 3.2, 1.0, .07, (0, -3.45, .035), bm_("mat", "#5a86e0"), .02, .012)
def cards(n):
    e = _em(n); m = [bm_("cd0", "#fff6e2"), bm_("cd1", "#ff8a7a")]; k = 0
    for lv, xs in enumerate(((-.15, 0, .15), (-.075, .075), (0,))):
        for x in xs: [hb(f"{n}{(k := k + 1)}", .13, .011, .19, (x + s * .032, 0, .090 + lv * .19), m[(k + lv) % 2], .002, .005, e, (0, s * -.34, math.pi / 2) if False else (0, 0, 0)) and None for s in ()]
    return e
finish_uv()
# (student, place, yaw, height, what he does). 0 leans at the window, 1 sleeps upside down on the wall bars
G = {2: (.05, -2.45, 4, 0, "nose"), 3: (-1.0, -3.50, 14, .07, "sitchin"), 4: (-.36, -3.52, 3, .07, "sitdroop"), 5: (.42, -3.50, -4, .07, "thumbs"), 6: (1.04, -3.50, -14, .07, "sitchin"),
     7: (-1.42, -2.35, 16, 0, "lean"), 8: (-.74, -2.30, 8, 0, "ball"), 9: (.80, -2.30, -8, 0, "yawn"), 10: (1.48, -2.36, -16, 0, "slump"),
     11: (-1.35, -.66, 5, .455, "bench"), 12: (-.48, -.66, -3, .455, "bench2"), 13: (.46, -.66, 2, .455, "bench"), 14: (1.35, -.66, -5, .455, "bench2"),
     15: (-1.45, .36, 0, 2.33, "rail"), 16: (0.74, .36, -12, 2.33, "rail"), 17: (1.45, .36, 0, 2.33, "rail")}
STL = {"L": (.4, .25, -.2), "R": (-.4, .25, -.2)}
def pace(f):
    """teacher: (x, yaw, distance gone, how much walking)"""
    x = spl(f, (262, 2.3), (286, .55), (294, .42), (312, -.95), (318, -1.0), (338, .30), (346, .32)) if f < 346 else .32; d = abs(2.3 - x) if f < 316 else 3.3 + (x + 1.0)
    yaw = spl(f, (262, -90), (284, -90), (290, -20), (299, -20), (304, -90), (312, -90), (320, 90), (334, 90), (342, 8), (362, 8), (366, 24)); v = abs(x - (spl(f + 1, (262, 2.3), (286, .55), (294, .42), (312, -.95), (318, -1.0), (338, .30), (346, .32)) if f + 1 < 346 else .32)); return x, yaw, d, clamp(v / .035, 0, 1)
CAM = [(206, (1.15, -4.95, 1.50), (3.72, -2.15, 1.36), 45), (218, (.80, -5.0, 1.52), (3.50, -1.75, 1.42), 46), (232, (.45, -5.7, 1.48), (.95, -2.1, 1.28), 50), (246, (.10, -6.2, 1.50), (.03, -2.3, 1.28), 50), (266, (.0, -7.5, 1.72), (.0, -2.0, 1.62), 54), (310, (-.28, -8.1, 1.95), (-.02, -1.6, 1.92), 54), (350, (.12, -7.8, 1.85), (.04, -1.8, 1.80), 54), (376, (.05, -7.0, 1.65), (.08, -2.2, 1.55), 52)]
KICKS.append((362, 1.1))
def anim(f):
    gain(1.03, .985, .90)
    glide(f, CAM, 0, 9)
    a = ss((f - 361) / 4); T_ = V((.32, -4.75, 1.15)); mad = lambda i: ("angry", "skeptical", "tn_cross", "angry")[i % 4]
    # 0: turns away from the window and sinks down against the wall
    s0 = SM[0]; u = ss((f - 207) / 9); u = 1.; y0 = -42; s0.at(3.72 - .02 * u, -2.72, y0, 0); sg = bump(f, 222, 8); s0.pose(f, ex(f, (0, "bored"), (216, "bs_huh"), (228, "bored")), armL=(.17, -.10, .56 + .05 * sg), armR=(-.17, -.10, .56 + .05 * sg), head_nod=lerp(.05, .22 - .3 * sg, u), head_tilt=.12, squash=1 - .05 * u + .06 * sg, lean=.05)
    # 1: hangs by his feet, asleep
    s1 = SM[1]; sw = .05 * math.sin(f * .11); K = s1.ch.scale; s1.at(3.94, -1.47, 90, 0); rz = .25 + .23 * 9; s1.pose(f, "bored", legs=[(.085, 0, .02), (-.085, 0, .02)], armL=(.24 + .02 * math.sin(f * .11), -.02, 1.50), armR=(-.24 + .02 * math.sin(f * .11), -.02, 1.50), poles=dict(L=(.5, -.1, .2), R=(-.5, -.1, .2)), head_tilt=.06 * math.sin(f * .11 + .6), squash=1 + .025 * math.sin(f * .15), breathe=False); s1.ch.set_face("bored", 1, 0)
    r = s1.ch.root; r.location = (3.90, -1.47, rz + .03); r.rotation_euler = Euler((math.pi + .0, 0, D2(90 + 180) + 0)).to_matrix().to_euler(); r.rotation_euler = (Matrix.Rotation(D2(-90), 3, "Z") @ Matrix.Rotation(math.pi, 3, "X") @ Matrix.Rotation(sw * .4, 3, "Y")).to_euler()
    for i, (x, y, w, z, k) in G.items():
        A0 = SM[i]; t = f + i * 23; A0.at(x, y, w, z); e = EXB[i % 4]; L = look(A0, T_, a); b = .5 + .5 * math.sin(t * .09); K0 = dict(head_nod=.16, head_yaw=0., head_tilt=0.); P_ = {}
        if k == "nose":
            wob = .10 * math.sin(f * .16) + .05 * math.sin(f * .37); fl = ss((f - 361) / 3); K0 = dict(head_nod=-.98, head_tilt=.10 * math.sin(f * .16 + .5)); P_ = dict(armL=(.34, -.04, .92 + .10 * wob * 5), armR=(-.34, -.04, .92 - .10 * wob * 5), lean=-.04); e = "ck_strain"
        elif k in ("sitchin", "sitdroop", "thumbs"):
            P_ = dict(legs=SIT); c = .02 * b
            if k == "sitchin": q = 1 if i == 3 else -1; P_.update(armL=(.10, -.23, .93 - c), armR=(-.10, -.23, .93 - c), poles=dict(L=(.3, -.35, -.5), R=(-.3, -.35, -.5))); K0 = dict(head_nod=.10 + .05 * b, head_tilt=.12 * q)
            elif k == "sitdroop": n_ = (f % 52) / 52; K0 = dict(head_nod=.42 * ss(min(1, n_ * 1.3)) * (1 - ss((n_ - .86) / .1)) + .02, head_tilt=.08); P_.update(armL=(.24, .02, .52), armR=(-.24, .02, .52)); e = "bored"
            else: P_.update(armL=(.045 + .03 * math.cos(t * .4), -.26, .70 + .035 * math.sin(t * .4)), armR=(-.045 - .03 * math.cos(t * .4), -.26, .70 - .035 * math.sin(t * .4))); K0 = dict(head_nod=.30)
            P_["bob"] = -.445 + .004 * math.sin(t * .1)
        elif k == "lean": K0 = dict(head_nod=.10, head_tilt=-.20 - .03 * b); P_ = dict(armL=(.13, -.24, .88), armR=(-.10, -.20, .74), poles=dict(L=(.4, -.1, -.4), R=(-.5, 0, 0)))
        elif k == "ball": q = math.sin(f * .12); bx = V((-.70 + .13 * q, -2.60, .155)); MB[0].location = bx; spin(MB[0], (0, 1, 0), .13 * q / .155); P_ = dict(legs=[(.085, 0, 0), tuple(A0.loc(bx + V((0, .02, .165))))], armL=(.20, -.03, .55), armR=(-.20, -.03, .55)); K0 = dict(head_nod=.28)
        elif k == "yawn": yw = bump((f - 206) % 84, 44, 22) * (1 - a); e = "ck_awe" if yw > .35 else "bored"; P_ = dict(armL=tuple(V((.19, -.02, .55)).lerp(V((.36, .02, 1.42)), yw)), armR=tuple(V((-.19, -.02, .55)).lerp(V((-.36, .02, 1.42)), yw)), squash=1 + .05 * yw); K0 = dict(head_nod=.12 - .4 * yw)
        elif k == "slump": P_ = dict(armL=(.17, -.10 + .03 * math.sin(t * .1), .46), armR=(-.17, -.10 - .03 * math.sin(t * .1), .46), lean=.16 + .02 * b); K0 = dict(head_nod=.22, head_tilt=.18)
        elif k in ("bench", "bench2"):
            P_ = dict(legs=((.085, -.30, -.42), (-.085, -.30 - .06 * math.sin(t * .2) * (k == "bench"), -.42 + .0)), bob=-.445 + .004 * math.sin(t * .1)); K0 = dict(head_nod=.12, head_tilt=.14 * (1 if i % 2 else -1))
            if k == "bench": P_.update(armL=(.10, -.23, .92), armR=(-.12, -.22, .60), poles=dict(L=(.3, -.35, -.5), R=(-.5, 0, 0)))
            else: P_.update(armL=(.22, -.04, .50), armR=(-.22, -.04, .50)); K0["head_nod"] = -.35 + .05 * b
        elif k == "rail": P_ = dict(armL=A0.W((.20, 0, 0)) * 1, armR=None); P_ = dict(armL=V((x + .22, -.03, 3.20)), armR=V((x - .22, -.03, 3.20)), poles=dict(L=(.5, 0, .1), R=(-.5, 0, .1)), lean=.18 + .02 * b); K0 = dict(head_nod=.10, head_tilt=.13 * (1, -1, 1)[i - 15])
        if k == "nose": d_ = dict(head_nod=lerp(K0["head_nod"], L["head_nod"], ss((f - 366) / 4)), head_tilt=K0["head_tilt"], head_yaw=0.) if f < 372 else L; K0 = dict(head_nod=K0["head_nod"], head_tilt=K0["head_tilt"])
        else: K0 = {q: lerp(K0.get(q, 0.), L.get(q, 0.), a) for q in ("head_yaw", "head_nod", "head_tilt")}
        if 'bob' in P_ and k != "sitdroop": P_.update({q: (P_[q][0], P_[q][1], P_[q][2] - (.445 if P_[q][2] > .53 else .10)) for q in ("armL", "armR")})
        elif 'bob' in P_: P_.update(armL=(.22, -.05, .11), armR=(-.22, -.05, .11))
        A0.pose(f, mad(i) if f >= 362 and k != "nose" else e, look=0, **P_, **K0)
        if k == "nose": m_ = A0.ch.head.matrix_world; n_ = m_ @ V((0, -RY * 1.10, .0)); DB.location = n_ + V((0, 0, .0)); DB.rotation_euler = (.0, wob * .9, 0)
        if k == "rail": MB[1].location = (3.2, -5.0, .155)
    x, yaw, d, m = pace(f); g = ss((f - 340) / 8); lk = ss((f - 363) / 3); ck = spl(f, (299, 0), (305, 1), (311, 1), (316, 0)) * 0
    back = dict(armL=(.06, .19, .62), armR=(-.06, .20, .66), poles=dict(L=(.6, .2, 0), R=(-.6, .2, 0))); th = V((.09, -.25, .92)); aL = V(back["armL"]).lerp(V((.20, -.05, .58)), g); aR = V(back["armR"]).lerp(V((-.09, -.25, .93)), g * (1 - ss((f - 361) / 3))).lerp(V((-.22, -.16, .96)), ss((f - 361) / 3)); aL = aL.lerp(V((.22, -.16, .96)), ss((f - 361) / 3))
    stroll(JN, f, x, -4.75, yaw, d, m, .30, expr=ex(f, (0, "worried"), (287, "nervous"), (300, "worried"), (341, "confused"), (361, "shock"), (368, "pt_fear")), nb=True, armL=tuple(aL), armR=tuple(aR), poles=back["poles"] if g < .5 else dict(L=(.5, .1, -.2), R=(-.5, .1, -.2)), head_nod=.12 * (1 - g) + .0, head_tilt=.10 * g, head_yaw=.5 * bump(f, 354, 9) + .95 * bump(f, 367, 7)) if True else None
    # the clock: one stroke every ten frames, faster and faster
    t = (f - 206) / 10; t = math.floor(t) + ss((t % 1) * 3); q = max(0, f - 311) / 50; mi = .5 + t * .105 + 7. * ss(q) * q; CH[1].rotation_euler = (0, mi, 0); CH[0].rotation_euler = (0, 5.2 + mi / 12, 0)
    glide(f, CAM, 0, 9)
if __name__ == "__main__": run2(anim)
