# The evening class. 0-265 "Why do pen caps have a hole? ... The real problem is us. People chew pen caps. In class."   817-1025 "And the ink? Look at the side of the pen ... The other one is for you." (runs back into frame 0)
import os, sys, ast; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl
GUESS, INK_, BREATH, NICE, WRONG, HOLE2, REAL, US, CHEW, CLASS = 52, 80, 117, 134, 156, 163, 179, 197, 219, 249
INK2, LOOK_, SIDE, TINY, TOO, ONE, PEN2, OTHER, YOU = 823, 838, 849, 905, 929, 949, 972, 992, 1014; N_ = 1026
# ---------------- set: the classroom of the pencil Short with new drawings
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../pencil/scene_class.py")).read(); R_ = dict(globals()); want = ("tex", "_map", "desk", "chair", "books", "globe", "plant", "pic", "room")
CONS = ("XL", "DT", "ROW", "WALL", "PANEL", "FLOOR", "DESK", "STEEL_")
def _art(i):
    def fn(im, d, k):
        S = im.size[0]; u = S / 100; d.rectangle((0, 0, S, S), fill=("#fff6e4", "#dff1ff", "#ffe3e0", "#e6f7da", "#efe2ff")[i % 5])
        if i % 3 == 0: d.polygon([(30 * u, 88 * u), (20 * u, 60 * u), (64 * u, 14 * u), (82 * u, 32 * u), (38 * u, 78 * u)], fill="#ffc21f", outline="#2a2240", width=int(3 * u)); d.polygon([(30 * u, 88 * u), (20 * u, 60 * u), (38 * u, 78 * u)], fill="#2468e8", outline="#2a2240", width=int(3 * u))
        elif i % 3 == 1: d.ellipse((26 * u, 40 * u, 74 * u, 88 * u), fill="#3fa0ff", outline="#2a2240", width=int(3 * u)); d.polygon([(50 * u, 10 * u), (30 * u, 52 * u), (70 * u, 52 * u)], fill="#3fa0ff")
        else: d.ellipse((18 * u, 18 * u, 82 * u, 82 * u), fill="#ff8a1f", outline="#2a2240", width=int(3 * u)); d.ellipse((36 * u, 36 * u, 64 * u, 64 * u), fill="#fff6e4", outline="#2a2240", width=int(3 * u))
    return fn
def _chalk(im, d, k):
    """a pen, a cap, a drop and a question mark in coloured chalk"""
    W_, H_ = im.size; r = random.Random(5); d.rectangle((0, 0, W_, H_), fill="#24664f")
    for _ in range(60): x, y = r.uniform(0, W_), r.uniform(0, H_); w = r.uniform(80, 420); a = r.randint(2, 7); d.line((x, y, x + w, y - w * .18), fill=(36 + a, 102 + a, 79 + a), width=int(r.uniform(20, 60)))
    def L(pts, col="#f6f3e6", w=11):
        pts = [(x * k, y * k) for x, y in pts]; d.line(pts, fill=col, width=w * k, joint="curve")
        for x, y in (pts[0], pts[-1]): d.ellipse((x - w * k / 2, y - w * k / 2, x + w * k / 2, y + w * k / 2), fill=col)
    E = lambda x, y, a, b=None, s=0, e=360: [(x + a * math.cos(D2(q)), y + (b or a) * math.sin(D2(q))) for q in np.linspace(s, e, 40)]; bl, ye, pk, gr = "#8fd0ff", "#ffd85e", "#ff9ec0", "#a8e88a"
    L([(90, 200), (330, 200), (330, 330), (90, 330)], bl); L(E(90, 265, 24, 65), bl); L(E(90, 265, 9, 24), "#f6f3e6"); L([(330, 215), (760, 215), (760, 315), (330, 315)], ye); L([(760, 215), (830, 240), (830, 290), (760, 315)], ye); L([(120, 180), (290, 180)], bl); L(E(540, 265, 14), "#f6f3e6")
    L([(40, 265), (-10, 265)]); [L([(20 + 0 * i, 150 + 60 * i), (55, 185 + 40 * i)], pk, 8) for i in range(2)]
    L(E(200, 560, 70, 70, -20, 200) + [(200, 420), (266, 536)], bl); L(E(180, 560, 5), "#f6f3e6", 9); L(E(222, 560, 5), "#f6f3e6", 9); L(E(200, 580, 22, 16, 10, 170))
    L([(420, 640), (420, 500), (540, 500), (540, 640)], pk); L(E(480, 500, 60, 18), pk); L(E(480, 500, 20, 7)); [L([(480 + 34 * i, 460), (480 + 34 * i + 10, 430), (480 + 34 * i - 8, 405), (480 + 34 * i, 380)], gr, 8) for i in (-1, 0, 1)]
    L(E(1130, 200, 90, 90, 180, 400) + [(1130, 330), (1130, 400)], ye, 20); L(E(1130, 480, 8), ye, 22); L([(700, 640), (980, 640)], gr); L([(700, 640), (700, 440)], gr); L([(700, 600), (780, 560), (840, 580), (960, 460)], pk, 12)
R_.update(_art=_art, _chalk=_chalk, HC=3.15, YB=3.7)
for n in ast.parse(src).body:
    if isinstance(n, ast.FunctionDef) and n.name in want: exec(ast.get_source_segment(src, n), R_)
    elif isinstance(n, ast.Assign) and any(q.id in CONS for q in ast.walk(n.targets[0]) if isinstance(q, ast.Name)): exec(ast.get_source_segment(src, n).replace("cl_chalk", "pk_chalk"), R_)
_tx = R_["tex"]; R_["tex"] = lambda name, size, fn: _tx({"cl_chalk": "pk_chalk"}.get(name, "pk_" + name if name.startswith("cl_art") else name), size, fn)
sun.rotation_euler = V((.50, .74, -.62)).to_track_quat("-Z", "Y").to_euler(); R_["room"](); DT = R_["DT"]; ROW = list(R_["ROW"]) + [(-1.45, 1.55), (-.42, 1.62), (1.62, 1.72)]
for i, (x, y) in enumerate(ROW[4:]): R_["desk"](f"dq{i}", x, y - .46, .80, .44); R_["chair"](f"cq{i}", x, y + .06, ("#8a5fb8", "#f08a3c", "#e2574a")[i]); T.box(f"pq{i}", (.24, .17, .006), (x - .03, y - .42, DT + .004), tc("#ffffff"), rot=(0, 0, .1))
# ---------------- the star on its two trestles
D_ = V((-.42, -.80, .30)).normalized(); E0 = V((.17, -1.25, .98)); LP = 2.2; SH = 1.34; PN = pen("pn", L=LP, side=(0, SH)); aim(PN, E0, D_); bpy.context.view_layer.update()
SN = V((.885, -.465, 0)); PN["a"] = 0
WD = sf("trest", "#c9753a"); UPN = (V((0, 0, 1)) - D_ * D_.z).normalized()
for i, t in enumerate((.62, 1.86)):
    c = E0 - D_ * t; r = (.30 if t < .8 else .246); cr = V((SN.x, SN.y, 0)); top = c - UPN * (r + .03)
    for s in (-1, 1):
        q_ = r + .040; b = c - UPN * q_ * 1.414; a = c + cr * s * (q_ * .707 + .075) - UPN * (q_ * .707 - .075); q = rod(f"tr{i}{s}", V((a.x, a.y, a.z)), V(b), .032, WD, c="noline"); _hull(q, .16, taper=0)
        f_ = V((c.x + cr.x * s * .30, c.y + cr.y * s * .30, .02)); q = rod(f"trl{i}{s}", V(b), f_, .034, WD, c="noline"); _hull(q, .16, taper=0)
finish_uv()
# ---------------- cast and props
TT = teacher(); G = [grown(k) for k in range(7)]; SP = [small(f"sp{k}", COL["bgrpokb"[k]]) for k in range(7)]; ORD = (5, 3, 6, 1, 0, 2, 4)      # who sits where
IK = Tiny("ik", "ink"); IK2 = None; X_ = cross("xx"); Q = qmark(); Q.data.materials[0] = soft("qm2", "#ffd021", shade=(.96, .66, .40), lo=0., hi=.9); _hull(Q, .020, taper=0.); Q.visible_shadow = False
PO_ = _em("ptr"); A(PO_, rod("ptrr", V((0, 0, 0)), V((0, 0, 1)), .013, WOODP, c="noline"), .30); A(PO_, T.ell("ptrt", (.022,) * 3, (0, 0, 1), RED, c="noline", seg=14, rings=10), .006); MYP = small("myp", COL["r"])
PF = puffs(9); PA = Tiny("pa", "air", legs=False); ST = [star(f"st{i}", "#ffe04a") for i in range(5)]; [_hull(o, .10, taper=0.) for o in ST]
WIPE = T.mesh_obj("wipe", T.bm_sphere(1, 48, 24), T.flat("wipeb", "#3fa0ff"), "noline"); WIPE.visible_shadow = False; _hull(WIPE, .05, taper=0)
def pointer(hand, tip): d = V(tip) - V(hand); PO_.location = V(hand) - d.normalized() * .06; PO_.rotation_mode = "QUATERNION"; PO_.rotation_quaternion = d.to_track_quat("Z", "Y"); L = d.length + .06; [setattr(c, "scale", (.013, .013, L)) for c in PO_.children if c.name == "ptrr"]; [setattr(c, "location", (0, 0, L / 2 if c.name == "ptrr" else L)) for c in PO_.children]
def onpen(t, up=.0): return E0 - D_ * t + UPN * ((.30 if t < .8 else .246) + up)
HOLEW = E0.copy(); SIDEW = E0 - D_ * SH + SN * .246
CLIPTOP = onpen(.10, .115)
def students(f):
    for i, (a, p) in enumerate(zip((G[k] for k in ORD), ROW)):
        x, y = ROW[i]; a.at(x, y, (12, 6, -2, -8, 14, 4, -22)[i], SZ); chew(a, f, SP[i], side="RL"[i % 2], t=i * 1.7, legs=SITL, other=W3(a, ((.17 if i % 2 == 0 else -.17), -.36, .5 - SZ + .03)), ex="tn_glad" if f > 1000 and False else None)
def ptext(f, tip, x=-.52, y=-.85, yaw=6, ex="smile", hand=None, other=None, **k):
    TT.at(x, y, yaw); h = hand or V((x + .30, y - .22, .86)); TT.pose(f, ex, armL=h, armR=other, **k); pointer(TT.ch.hand_world("L"), tip)
def anim(f):
    late = f > 500; g = f - N_ if late and f > 1000 else f; w = math.sin(f * .33)
    for o in (X_, Q, WIPE, MYP, PA.root, *PF, *ST): show(o, 0)
    show(PO_, 1); IK.hide(); students(f); PN.rotation_mode = "QUATERNION"; aim(PN, E0, D_)
    fk = lambda: V((.05, -1.0, 1.0))
    if not late or f >= 936:
        # ? over the pen: grows on "you", stays over the seam, leaves with "the usual guess"
        if g < 60 and (not late or f > 1000):
            k = ss((g + 11) / 8) * (1 - ss((g - 49) / 7)); e = 1 + .10 * math.exp(-max(g, 0) / 6) * math.cos(g * .7) + .10 * bump(g, 38, 6); Q.location = (.30 + .012 * math.sin(g * .11), -.95, 1.42 + .015 * math.sin(g * .17)); Q.scale = (1.0 * k * (2 - e) ** .5, k, 1.0 * k * e); Q.rotation_euler = (D2(-4), .10 * math.sin(g * .16 + .6), D2(6))
    if not late:
        # ---- the teacher
        in_ = HOLEW + V((-.02, -.03, .02)); hv = V((-.28, -1.12, .92)); youR = V((-.79, -1.10, .90)); rest = V((-.74, -.88, .58))
        if f < 190:
            other = key(f, (0, youR), (6, youR), (18, rest), (BREATH - 4, rest), (BREATH + 6, V((-.80, -1.0, .92))), (NICE + 16, V((-.80, -1.0, .92))), (WRONG, V((-.78, -1.10, 1.05))), (WRONG + 8, V((-.76, -1.0, .80))), (186, rest))
            tip = key(f, (0, in_), (3, in_), (10, V((-.02, -1.50, 1.24))), (24, V((-.04, -1.52, 1.22))), (31, in_ + V((-.10, -.14, .06))), (36, in_), (40, in_ + V((-.05, -.08, .03))), (44, in_), (56, in_), (70, V((-.02, -1.52, 1.22))), (WRONG - 6, V((-.05, -1.50, 1.30))), (WRONG, in_), (176, in_), (190, V((.02, -1.45, .60)))); tip = tip + V((0, 0, .02 * w)) * (70 < f < WRONG - 6)
            ex = "tn_glad" if f < 40 else "smile" if f < 76 else "gr_awe" if f < 100 else "happy" if f < WRONG - 6 else "skeptical" if f < 176 else "bored"
            ptext(f, tip, ex=ex, hand=hv + V((0, 0, .015 * w)), other=other, head_tilt=.05 * w + .06 * bump(f, 60, 16), head_yaw=lerp(.0, .42, ss((f - 40) / 10) * (1 - ss((f - 178) / 8))), head_nod=.10 * bump(f, 37, 6) + .10 * bump(f, NICE + 6, 9) * math.sin(f * .8), lean=.04 + .04 * bump(f, WRONG, 8), nb=f < 12)
        else:
            # "us": he points at himself, then sheepishly chews on his own pen
            un = ss((f - US + 6) / 6); ch_ = ss((f - 207) / 7); me_ = V((-.50, -1.01, .76)); chest = rest.lerp(me_, un) + V((0, 0, .02 * abs(math.sin(f * .5)) * un)); TT.at(-.52, -.85, 6); lh = V((-.30, -1.06, .70)).lerp(V((-.30, -.98, .56)), ss((f - 190) / 10))
            if ch_ <= 0: TT.pose(f, "bored" if f < US - 2 else "nervous", armL=lh, armR=chest, head_tilt=.05 * w, head_yaw=0, head_nod=.08 * un, nb=True); show(MYP, 0)
            else: show(MYP, 1); chew(TT, f, MYP, "R", ch_, 2., lh, rest=chest, head_tilt=.06 * w, ex="smile" if ch_ < .6 else None)
            hd = TT.ch.hand_world("L"); pointer(hd, V((.02, -1.45, .60)).lerp(V((-.12, -1.25, .12)), ss((f - 190) / 10)))
        # a small puff of air looks out of the hole and slips back before the pointer taps
        if 7 < f < 34:
            u = ss((f - 7) / 7) * (1 - ss((f - 26) / 7)); q0 = HOLEW + D_ * .04 - V((0, 0, .10)); q1 = HOLEW + D_ * .30 + V((-.06, -.05, -.02)); PA.pose(f, q0.lerp(q1, u) + V((0, 0, .02 * math.sin(f * .6))), "pt_ooh" if f < 17 else "smile", yaw=10 * math.sin(f * .35), k=.46 * (.12 + .88 * u), sq=1 + .12 * math.sin(f * .45), legs=0, aL=(.31, -.08, .30 + .16 * math.sin(f * .8)), aR=(-.31, -.08, .24), nb=True)
        # ---- the ink: "ink" pops out of the hole, breathes, gets the X, falls back in
        out = ss((f - 74) / 5); up = ss((f - 78) / 8); back = ss((f - HOLE2 - 3) / 8)
        if 74 < f < 176:
            p0 = HOLEW + D_ * .04 - V((0, 0, .18)); mid = HOLEW + D_ * .40 + V((-.02, 0, .30)); u = up * (1 - back); p = p0.lerp(mid, u * 2) if u < .5 else mid.lerp(CLIPTOP, u * 2 - 1); p = p0.lerp(mid, u).lerp(mid.lerp(CLIPTOP, u), u); br = ss((f - BREATH + 6) / 10) * (1 - ss((f - NICE + 4) / 6)); br2 = br * (.5 + .5 * math.sin((f - BREATH) * .38 - .6))
            kk = .72 * (.25 + .75 * ss(u * 1.6)) * out * (1 - .0 * back); sq = 1 + .16 * bump(f, 84, 7) - .16 * bump(f, 90, 5) + .20 * br2 - .10 * bump(f, WRONG + 2, 6); hop = .05 * abs(math.sin((f - 90) * .30)) * (90 < f < BREATH - 6 or NICE < f < WRONG - 4)
            IK.pose(f, p + V((0, 0, hop)), "dl_joy" if f < 98 else "smile" if f < BREATH - 5 else ("pt_ooh" if br2 > .45 else "happy") if f < NICE else "rm_adore" if f < WRONG else "pt_scream" if f < 176 else "smile", yaw=-8, k=kk, sq=sq * (1 + .18 * br2), legs=1. if u > .55 else 0.2, aL=(.30, -.10, .26 + .22 * up * (f < 100) + .12 * br2 + .2 * (f > WRONG)), aR=(-.30, -.10, .26 + .22 * up * (f < 100) + .12 * br2 + .2 * (f > WRONG)), tilt=.08 * w, nb=f < 100 or f > WRONG)
            if NICE - 8 < f < NICE + 8: pose_puffs(PF[:4], p + V((-.40, -.10, .36)), .14, (f - NICE + 8) / 16, .10)
        for i, o in enumerate(ST): u = (f - 78 - i % 2) / 14; a = 1.2 * i + .3; o.location = HOLEW + D_ * .25 + V(((.30 + .2 * u) * math.cos(a), -.05, .16 + (.26 + .2 * u) * math.sin(a))); show(o, .070 * math.sin(math.pi * max(0, min(1, u))))
        xk = ss((f - WRONG + 3) / 4) * (1 - ss((f - 163) / 5)); xs = 1 + .5 * math.exp(-max(0, f - WRONG) / 2.2) * math.cos((f - WRONG) * .9); X_.location = HOLEW + D_ * .24 + V((0, -.12, .02)); show(X_, 1.0 * xk * xs); X_.rotation_euler = (0, .05 * math.sin(f * .5), D2(10))
        pen_k = .012 * math.exp(-abs(f - WRONG - 9) / 3) * math.sin(f * 1.6); aim(PN, E0 + V((0, 0, pen_k)), D_)
        stu = lambda: head(G[ORD[5]]); fkc = lambda: V((-.52, -.95, 1.1))
        cams(f, [(0, 0, 66, (.12, -4.30, 1.42), (-.10, -.9, 1.09), 45, (-.03, -3.98, 1.30), (-.09, -.9, 1.07), 45, -1.0, 4.5, fk, 0),
                 (60, 22, 158, (.04, -4.10, 1.32), (-.03, -.9, 1.17), 45, (-.08, -3.80, 1.36), (-.02, -.95, 1.19), 45, 1.0, 4.5, fk, 0), (150, 14, 186, (-.06, -3.75, 1.34), (-.02, -.95, 1.13), 45, (-.12, -3.45, 1.34), (-.08, -.95, 1.12), 45, .8, 4.5, fk, 0),
                 (176, 22, 215, (-.40, -2.95, 1.30), (-.46, -.85, 1.10), 45, (-.38, -2.72, 1.34), (-.44, -.80, 1.09), 45, -.8, 3.6, fkc, 0),
                 (206, 30, 250, (.02, -1.70, 1.72), (-.30, 1.6, .90), 48, (-.18, -.62, 1.36), (-.42, 1.7, .90), 47, .8, 3.5, stu, 0), (240, 22, 266, (-.30, -.10, 1.16), (-.42, 1.62, .94), 45, (-.40, .10, 1.06), (-.42, 1.62, .955), 45, 0, 3.2, stu, 0)])
        return
    # ================================================================ "And the ink? Look at the side of the pen."
    # the ink rides out of the cap, runs along the pen to the tiny hole, breathes there, and at the end hops in
    go = ss((f - 838) / 26); T0, T1 = .10, SH - .02; tpos = lerp(T0, T1, go); top = onpen(tpos, lerp(.115, 0, ss((tpos - .14) / .10) if tpos < .75 else 1)); hop = .035 * abs(math.sin(f * .45)) * (838 < f < 866)
    dv = ss((f - 953) / 10); sit = onpen(T1) + SN * .02
    if f < 976:
        br = (.5 + .5 * math.sin((f - TINY - 6) * .30)) * (TINY < f < 946); see = ss((f - 866) / 8) * (1 - ss((f - 944) / 8)); p = top + V((0, 0, hop)); k = .66
        if dv > 0: arcp = sit + SN * .24 + V((0, 0, .16)); q = SIDEW + V((0, 0, -.03)) + SN * .02; p = sit.lerp(arcp, dv).lerp(arcp.lerp(q, dv), dv); k = .66 * (1 - .86 * dv ** 1.5) * (1 - ss((f - 966) / 8))
        ex = "pt_huh" if f < 838 else "smile" if f < 868 else "tn_down" if f < TINY - 4 else ("pt_ooh" if br > .5 else "happy") if f < 946 else "dl_joy"
        IK.pose(f, p, ex, yaw=lerp(-8, 46, ss((f - 838) / 14)), k=k, sq=1 + .16 * br - .08 * bump(f, 951, 4), step=(f - 838) * .11 if 838 < f < 864 else 0, nod=.22 * see + .10 * bump(f, 884, 9), aL=(.31, -.10, .26 + .16 * (f < 838) + .10 * br + .22 * (f > 945)), aR=(-.31, -.10, .26 + .16 * (f < 838) + .10 * br + .22 * (f > 945) - .16 * bump(f, 884, 9)), tilt=.06 * w, legs=1 - .7 * dv)
    # a puff of air slips into the tiny hole, "a tiny hole there too"
    under = SIDEW + SN * .34 + V((-.40, -.15, -.29)); side_ = SIDEW + SN * .34 + V((.55, .12, -.36)); hv_ = V((0, 0, .025 * math.sin(f * .4)))
    if 874 < f < TINY - 2: u = ss((f - 874) / 13); PA.pose(f, side_.lerp(under, u) + hv_, "smile" if f < 888 else "tn_awe", yaw=lerp(10, 34, u), k=.36 * min(1, (f - 874) / 6), sq=1 + .06 * math.sin(f * .45), legs=0, tilt=-.12 * ss((f - 886) / 6), aL=(.31, -.08, .30), aR=(-.31, -.08, .26 + .14 * ss((f - 888) / 5)))
    for i, (t0, d_) in enumerate(((TINY - 2, 14), (TOO - 5, 16))):
        u = (f - t0) / d_
        if 0 <= u < 1: a0 = under if i == 0 else side_; q = SIDEW + V((0, 0, -.05)) + SN * .03; e = ss(u); p = a0.lerp(a0 + V((0, 0, .34)), e).lerp((a0 + V((0, 0, .34))).lerp(q, e), e); PA.pose(f, p + hv_ * (1 - e), "pt_ooh" if u > .4 else "tn_awe", yaw=34, k=.36 * (min(1, u * 5) if i else 1) * (1 - .88 * ss((u - .45) / .55)), sq=1 + .5 * ss(u), nar=1 - .2 * ss(u), legs=0, nb=True, aL=(.27, -.08, .40), aR=(-.27, -.08, .40))
    for i, o in enumerate(ST): u = (f - (TINY + 2 if f < 960 else 961) - i % 2) / 15; a = 1.25 * i; o.location = SIDEW + SN * .10 + V((.0, 0, 0)) + V((SN.y, -SN.x, 0)) * (.17 + .12 * u) * math.cos(a) + V((0, 0, (.17 + .12 * u) * math.sin(a))); show(o, .055 * math.sin(math.pi * max(0, min(1, u))))
    # the teacher walks along behind the pen and back
    W1, W2 = (-.52, -.85), (.22, .30); L_ = math.dist(W1, W2)
    if f < 932:
        u = ss((f - 838) / 30) if f > 838 else 0; m = ss((f - 838) / 4) * (1 - ss((f - 864) / 4)); x, y = lerp(W1[0], W2[0], u), lerp(W1[1], W2[1], u); yw = lerp(8, 155, ss((f - 834) / 7)) if f < 860 else lerp(155, 42, ss((f - 860) / 8)); tip = key(f, (840, V((-.02, -1.35, .75))), (850, V((-.10, -.60, .15))), (862, V((.50, .06, .50))))
        h = (V((x + .28, y - .22, .84)) if f < 838 else W3(TT.at(x, y, yw), (.24, -.22, .84 + .10 * m))).lerp(V((.44, .10, .66)), ss((f - 846) / 10)); ex = "pt_huh" if f < LOOK_ - 4 else "smile" if f < 872 else "tn_down" if f < TINY else "gr_awe" if f < TOO else "dl_joy"
        if m > 0: walk(TT, f, x, y, yw, u * L_, m, expr=ex, armL=h)
        else: TT.at(x, y, yw); TT.pose(f, ex, armL=h, armR=V((x - .22, y - .10, .60)) if f < 838 else V((x - .16, y - .12, .62)), head_nod=.18 * ss((f - 868) / 8), head_yaw=.10, head_tilt=.05 * w)
        pointer(TT.ch.hand_world("L"), tip if f >= 840 else HOLEW + V((-.05, -.10, .02)))
    else:
        u = ss((f - 936) / 30); m = ss((f - 936) / 4) * (1 - ss((f - 962) / 4)); x, y = lerp(W2[0], W1[0], u), lerp(W2[1], W1[1], u); yw = lerp(42, -25, ss((f - 932) / 7)) if f < 958 else lerp(-25, 6, ss((f - 958) / 8)); in_ = HOLEW + V((-.02, -.03, .02)); tip = key(f, (938, V((.50, .06, .50))), (952, V((-.35, -.5, .2))), (966, V((-.05, -1.25, 1.30))), (973, V((.16, -.98, 1.44))), (980, V((.16, -.98, 1.44))), (OTHER - 1, in_ + V((-.05, -.10, .05))), (OTHER + 2, in_), (OTHER + 6, in_ + V((-.04, -.08, .03))), (OTHER + 10, in_))
        hv = V((-.28, -1.12, .92)); h = V((.44, .10, .66)).lerp(W3(TT.at(x, y, yw), (.25, -.22, .94)), ss((f - 932) / 8)); h = h.lerp(hv + V((0, 0, .015 * math.sin(g * .33))) * 1, ss((f - 958) / 8)); youR = V((-.79, -1.10, .90)); rest = V((-.74, -.88, .58))
        ex = "smile" if f < 968 else "happy" if f < OTHER - 4 else "tn_glad"
        if m > 0: walk(TT, f, x, y, yw, 3 + u * L_, m, expr=ex, armL=h)
        else: TT.at(x, y, yw); TT.pose(f, ex, armL=h, armR=key(f, (962, rest), (YOU - 9, rest), (YOU - 4, V((-.66, -.98, .86))), (YOU, youR)), head_tilt=.05 * math.sin(g * .33) + .06 * bump(f, 975, 9), head_yaw=.40 * bump(f, 978, 16) ** .5, lean=.04, nb=f > 1000, head_nod=.10 * bump(f, YOU, 6))
        pointer(TT.ch.hand_world("L"), tip)
    sd = lambda: SIDEW
    cams(f, [(817, 0, 846, (.55, -3.75, 1.50), (.02, -.95, 1.16), 45, (.78, -3.45, 1.44), (.10, -.90, 1.08), 45, 1.0, 4.5, fk, 0),
             (838, 28, 906, (1.62, -2.50, 1.30), (.70, -.30, .84), 45, (1.62, -2.10, 1.20), (.84, -.25, .80), 44, -1.0, 4.0, sd, 0), (900, 20, 964, (1.60, -2.10, 1.18), (.80, -.25, .78), 43, (1.52, -2.05, 1.18), (.84, -.25, .78), 43, -1.0, 4.0, sd, 0),
             (956, 34, N_, (.60, -3.95, 1.52), (-.02, -.88, 1.08), 45, (.12, -4.30, 1.42), (-.10, -.9, 1.09), 45, -.8, 4.5, fk, .25)])
    if f < 829:                                # the drop that wiped the picture lets go: it shrinks onto the cap
        u = (f - 817) / 11; d = 1.6; m4 = cam.matrix_world; c0 = m4 @ V((0, 0, -d)); WIPE.location = c0.lerp(m4 @ V((.10, -.9, -d)), ss(u) * 1.); show(WIPE, 1.25 * (1 - ss(u)) + .0); 
        if u >= 1: show(WIPE, 0)
KICKS += [(80, .35), (WRONG, .7)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim)
