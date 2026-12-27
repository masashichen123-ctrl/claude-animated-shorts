# The factory. 1075-1113 "Then they made them small!"
import os; os.environ["BLIGHT"] = "plant"
from bkit import *; from bkit import _em, _hull, _cyl, _solid
YB = 1.9; BZ = .66; BY = .42; X0, X1 = -.42, .66; TX = 1.10; TZ = .50; V_ = .032; P_ = 6; FL = 9
def wallp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#5a6ed8")
    for j in range(10):
        for i in range(-1, 6): x, y = w * (i + .5 * (j % 2)) / 5, h * j / 10; d.rounded_rectangle((x + 6, y + 6, x + w / 5 - 6, y + h / 10 - 6), 10, fill=("#6a80e8", "#6278e0", "#7488ee")[(i * 3 + j * 5) % 3])
WM = T.toon("fa_wall", "#ffffff", tex=tex("fa_wallp", (900, 900), wallp), shadow=SH); o = T.box("wall", (14, .16, 5), (0, YB + .08, 2.5), WM, c="noline"); T.uv_box(o, 1.7); o = T.box("floor", (14, 9, .1), (0, -2.4, -.05), T.toon("fa_floor", "#ffffff", tex=P.planks("fa_floorp", "#8a90c8", "#5a5f98", 5, nails=False, knots=False, size=1024), shadow=SH), c="noline"); T.uv_box(o, 2.2)
ORG, ORL, TQ, YEL, CRM, DRK = bm_("org", "#ff8a3c", shade=(.70, .50, .62)), bm_("orl", "#ffad5a", shade=(.72, .54, .62)), bm_("ftq", "#2fb4a8", shade=(.56, .54, .80)), bm_("yel", "#ffd23f", shade=(.78, .58, .60)), bm_("fcrm", "#fff3d8", shade=(.80, .72, .86)), bm_("drk", "#3c4274", shade=(.60, .56, .82))
ib("mb", .10 + 14, .10, .15, (0, YB - .02, .065), DRK, .01, .007)
def hall(d, S): w, h = S; gradient(d, S, "#ffb45a", "#ffd98a", "#fff0c0"); [d.rectangle((w * x, h * t, w * (x + .16), h), fill="#c87a6a") for x, t in ((.05, .62), (.30, .52), (.62, .66))]; [d.rectangle((w * x, h * t, w * (x + .05), h * .7), fill="#a85a5a") for x, t in ((.10, .36), (.40, .28))]
for i, x in enumerate((-.62, .92, 2.4, -2.2)): window(f"wn{i}", x, 2.22, .88, .96, YB, tex("fa_hall", (700, 760), hall), CRM, 1.05, 2, 2)
# the machine
MX = -.95; ib("m1", 1.02, .78, 1.06, (MX, .46, .53), ORG, .05, .011); ib("m2", .84, .66, .42, (MX, .46, 1.25), ORL, .05, .011); ib("m0", 1.12, .86, .12, (MX, .46, .06), DRK, .02, .009); lath("fun", [(0, 0), (.12, 0), (.13, .10), (.30, .36), (.32, .36), (.32, .40), (.27, .40), (.10, .12), (0, .12)], TQ, (MX, .46, 1.44), .010, None, 40); MEY = Eyes("mey", .085, 1.15, None); MEY.e.location = (MX + .05, .10, 1.24)
o = _em("mm"); o.location = (MX + .05, .058, .82); q = T.ell("mmo", (.22, .03, .10), ZERO, MTH, c="noline", seg=36, rings=16); A(o, q, .012); q = box("mmt", .30, .02, .045, (0, -.022, .058), WHT, .01); q.parent = o; MM = o
GW_ = []
for i, (x, z, r, n, m) in enumerate(((MX - .30, .36, .17, 10, TQ), (MX + .02, .30, .12, 8, YEL))):
    e = _em(f"gw{i}"); e.location = (x, .035, z); bm = bmesh.new(); pts = []
    for k in range(n): [pts.append((r * q_ * math.cos(math.tau * (k + a_) / n), r * q_ * math.sin(math.tau * (k + a_) / n))) for a_, q_ in ((-.28, .80), (-.18, 1.0), (.18, 1.0), (.28, .80))]
    a = [bm.verts.new((x_, -.03, z_)) for x_, z_ in pts]; b = [bm.verts.new((x_, .03, z_)) for x_, z_ in pts]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[k], b[k], b[(k + 1) % len(a)], a[(k + 1) % len(a)])) for k in range(len(a))]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(f"gwm{i}", bm, m, "noline", smooth=False), .008); q = _cyl(f"gwc{i}", r * .28, .04, (0, -.03, 0), CRM, X90); A(e, q, .006); GW_.append(e)
LMPS = [(_em(f"li{i}"), c) for i, c in enumerate(("#ff5a5a", "#ffe04a", "#5aff8a"))]; LB = []
for i, (e, c) in enumerate(LMPS): e.location = (MX - .22 + .16 * i, .115, 1.42); m = flatm("lb" + c[1:], c, 1.1); q = E_(f"lib{i}", (.040, .030, .040), ZERO, m, e, .008, seg=18, rings=12); LB.append(q)
CHU = ib("chute", .24, .44, .36, (X0 - .02, BY, BZ + .20), DRK, .03, .010); ib("chl", .02, .30, .16, (X0 + .108, BY, BZ + .11), MTH, .004, .006)
# belt
ib("belt", X1 - X0 + .30, .34, .09, ((X0 + X1) / 2 - .10, BY, BZ - .047), DRK, .04, .009); [ic(f"rol{i}", .058, .38, (lerp(X0 + .16, X1, i / 3), BY, BZ - .065), YEL, X90, .007) for i in range(4)]; [ir(f"bl{x}{y}", (x, BY + y * .12, BZ - .08), (x, BY + y * .14, -.06), .026, TQ, .007) for x in (X0 + .30, X1 - .06) for y in (-1, 1)]
SL = [box(f"sl{i}", .018, .30, .006, (0, BY, BZ + .001), bm_("slat", "#5c64a4"), .002) for i in range(10)]
# press head over the belt
PH = _em("press"); A(PH, box("prh", .24, .26, .10, (0, 0, .05), TQ, .02), .009); A(PH, _cyl("prs", .040, .50, (0, 0, .34), CRM), .007); PXX = -.02; ib("pra", .34, .30, .16, (PXX, BY + .02, 1.36), ORG, .03, .010); ib("prb", .10, .10, 1.42, (PXX, BY + .30, .70), ORG, .02, .009); ib("prc", .16, .40, .12, (PXX, BY + .14, 1.44), ORL, .02, .009)
# tin on a stand
ib("stnd", .56, .46, .06, (TX, BY, TZ - .031), YEL, .02, .009); ib("stnl", .40, .32, TZ - .06, (TX, BY, (TZ - .06) / 2), TQ, .02, .009); TN = Tin("tin", .40, .30, .15, .008, 0); TN.e.location = (TX, BY, TZ + .001)
finish_uv(); sc.view_settings.exposure = .02
PLS = [plaster(f"p{i}", .165, .062, None, .010, ("tan", "pink", "tan", "blue", "tan", "green")[i % 6], .0055) for i in range(16)]; EA = earle(); ST = starset(9, "st"); PF = puffs(6); PF2 = puffs(5); PW2 = PlasterWipe("pw2", "blue"); LW = LidWipe()
CAM_ = [(1064, (-.62, -2.95, 1.46), (-.56, .6, 1.02), 47), (1082, (-.42, -2.85, 1.44), (-.36, .6, 1.00), 47), (1099, (.52, -2.45, 1.36), (.58, .6, .90), 46), (1114, (.86, -1.55, 1.30), (.90, .5, .78), 45), (1126, (.98, -1.40, 1.28), (1.0, .5, .74), 45)]
def anim(f):
    reset(ST); [show(o, 0) for o in (*PF, *PF2)]; C.ARM_L = .235; ph = (f - 1031) / P_; beat = ph % 1; hit = max(0, 1 - abs(beat - .5) / .22) if True else 0; hit = ss(hit)
    MEY.pose(1 if f % 47 > 2 else .1, (.6, -.2 + .3 * hit), "up", 1.); MM.scale = (1, 1, .55 + .55 * hit); [setattr(e, "rotation_euler", (0, s * f * .16, 0)) for e, s in zip(GW_, (1, -1.42))]
    for i, q in enumerate(LB): k = .5 + .5 * math.sin(f * .35 + i * 2.1); q.parent.scale = (.85 + .3 * k,) * 3
    d = V_ * (f - 1000); sp = (X1 - X0 - .12) / 10
    for i, o in enumerate(SL): x = (i * sp + d) % (X1 - X0 - .12); o.location.x = X0 + .10 + x; k = min(1, x / .03, (X1 - X0 - .12 - x) / .03); o.scale = (1, max(.02, k), 1)
    PH.location = (PXX, BY, BZ + .030 + .20 * (1 - hit))
    for i, o in enumerate(PLS):
        t0 = 1031 + (i - 1) * P_ - 8; t = f - t0; x = X0 - .06 + V_ * t; tj = (X1 + .02 - (X0 - .06)) / V_; hide(o, x < X0 - .05)
        if x < X0 - .05: continue
        if t < tj: hp = .055 * abs(math.sin((x - X0) / .096 * math.pi / 1.)) * ss((x - PXX - .14) / .06) if x > PXX + .14 else 0; sq = 1; p = V((x, BY, BZ + .012 + hp)); r = (-math.pi / 2 + .25 * min(1, hp * 20), 0, .10 * math.sin(i * 2)); 
        else: u = clamp((t - tj) / FL); a = V((X1 + .02, BY, BZ + .012)); b = V((TX - .06 + .05 * (i % 3), BY - .04 + .03 * (i % 4), TZ + .030 + .010 * i)); p = a.lerp(b, u) + V((0, 0, .34 * 4 * u * (1 - u))); r = (-math.pi / 2 + .25 * (1 - u) + math.tau * ss(u), 0, .10 * math.sin(i * 2) + .3 * u)
        o.location = p; o.rotation_euler = r; n = t - tj - FL
        if 0 <= n < 8: [(setattr(ST[(3 * i + j) % 9], "location", (TX + (j - 1) * (.07 + .012 * n), BY - .10, TZ + .20 + .016 * n - .02 * abs(j - 1))), show(ST[(3 * i + j) % 9], .030 * math.sin(math.pi * (n + 1) / 9))) for j in range(3)]
    TN.open(1 - .0 * f); TN.e.scale = (1 + .03 * hit, 1 + .03 * hit, 1 - .05 * hit)
    steam(PF, f, (MX - .20, .5, 1.86), (0, 0, 1), .030, .10, 22, 1, 0, .8); w = math.sin(f * .3)
    j_ = abs(math.sin(f * .30)); EA.at(1.02, 1.02, -8, .05 * j_); EA.pose(f, pick(f, "tn_awe", (1086, "dl_joy"), (1099, "tn_glad")), armL=V((1.32, .86, 1.12 + .06 * w)), armR=V((.72, .86, 1.12 - .06 * w)), head_tilt=.07 * math.sin(f * .3), head_nod=.06)
    glide(f, CAM_, 0, 8, V((.3, .5, .9))); PW2.set((f - 1064.5) / 20.); LW.set((f - 1104) / 20.)
KICKS += [(1031 + P_ * i + 3, .10) for i in range(6, 14)]
if __name__ == "__main__": run2(anim)
