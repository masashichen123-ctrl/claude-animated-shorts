# The playroom. 1204-1246 "...everywhere!"
import os; os.environ["BLIGHT"] = "play"
from bkit import *; from bkit import _em, _hull, _cyl, _solid
from vkit import epatch
def disc(nm, r, h, loc, m): o = lathe(nm, [(0, -h / 2), (r, -h / 2), (r, h / 2), (0, h / 2)], m, "noline", 120, smooth=False); o.location = loc; return o
class String(Tube):
    """thread that hangs more or less upright: the frame of its cross-section never flips"""
    def set(s, pts):
        P_ = np.array(pts, float); d = np.gradient(P_, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); u = np.cross(d, np.array([[0., 1., 0.]])); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-9); w = np.cross(u, d); t = np.arange(s.seg) * math.tau / s.seg; off = u[:, None] * np.cos(t)[None, :, None] + w[:, None] * np.sin(t)[None, :, None]; s.a.set(P_[:, None] + off * s.r); s.b.set(P_[:, None] + off * (s.r + s.ol))
YB = 1.95; HIT = 1222; OPEN = 1212
def wallp(d, S):
    w, h = S; wallpaint(d, S, "#5cc0ee", "#6accf4", "#c8f0ff", 6)
def view(d, S): w, h = S; gradient(d, S, "#ffb8d0", "#ffe0b8", "#fff4d0"); [d.ellipse((w * x - r, h * y - r * .5, w * x + r, h * y + r * .5), fill="#ffffff") for x, y, r in ((.2, .2, 90), (.36, .24, 70), (.8, .34, 80))]; d.ellipse((-w * .3, h * .62, w * .8, h * 1.5), fill="#7ccf6a", outline=INK, width=7); d.ellipse((w * .4, h * .70, w * 1.5, h * 1.5), fill="#5cb860", outline=INK, width=7)
CRM, TRM = bm_("ecr", "#fff3d8", shade=(.80, .72, .86)), bm_("etr", "#ff9a4a", shade=(.70, .52, .66)); room("rm", -5, 5, YB, 4.6, tex("ev_wall", (900, 900), wallp), P.planks("ev_floor", "#f0b878", "#c8844c", 6, nails=False, knots=False, size=1024), CRM, TRM, .62, 1.7, 1.8)
window("win", -.52, 2.36, .86, .92, YB, tex("ev_view", (700, 760), view), CRM, 1.05, 2, 2)
RUG = disc("rug", 1.30, .03, (.02, .42, .012), bm_("rug", "#ff6f8a", shade=(.70, .52, .74))); A(_em("rge"), RUG, .012); q = disc("rug2", 1.02, .012, (.02, .42, .030), bm_("rug2", "#ffd0a8", shade=(.76, .62, .80))); q = disc("rug3", .62, .012, (.02, .42, .038), bm_("rug3", "#ff8fa4", shade=(.70, .54, .76)))
# --------------- pedestal with the bust
MB, MB2 = bm_("mrb", "#f4eefc", shade=(.74, .70, .90), gloss=.2), bm_("mrb2", "#d8cdf0", shade=(.70, .66, .90)); BX_, BY_ = -.63, 1.42; [ib(f"pd{i}", w, w * .9, h, (BX_, BY_, z), m, .02, .010) for i, (w, h, z, m) in enumerate(((.46, .12, .06, MB2), (.34, .72, .47, MB), (.44, .09, .87, MB2)))]
BU = _em("bust"); BU.location = (BX_, BY_, .918); A(BU, lathe("bus", [(0, 0), (.10, 0), (.11, .03), (.06, .07), (.07, .10), (.19, .20), (.17, .27), (.07, .31), (0, .32)], MB, "noline", 40, smooth=True), .009); HB = E_("buh", (.20, .19, .19), (0, 0, .46), MB, BU, .009, seg=48, rings=32)
puff_ = [(math.cos(a) * .165, .02 + math.sin(a) * .15, .585 + .02 * math.sin(3 * a), .062) for a in np.linspace(0, math.tau, 11)[:-1]] + [(0, .02, .625, .13)]; q = puffball("buc", puff_, MB2, .009); q.parent = BU; BEY = Eyes("bey", .046, 1.25, BU); BEY.e.location = (0, -.178, .475); BMO = ink_line("bmo", [(.05 * u, -.186 + .02 * u * u, .375 + .018 * u * u) for u in np.linspace(-1, 1, 9)], .007, BU)
# --------------- toy chest with the globe
CX_, CY_ = .64, 1.22; ib("ch", .62, .46, .44, (CX_, CY_, .22), bm_("chst", "#8a5ad8", shade=(.60, .50, .82)), .03, .010); ib("chl", .68, .52, .09, (CX_, CY_, .475), bm_("chsl", "#a87aec", shade=(.64, .54, .84)), .03, .010); E_("chk", (.045, .02, .045), (CX_, CY_ - .272, .44), GLD, None, .007)
GE = _em("ge"); GE.location = (CX_, CY_, .522); A(GE, lathe("gs", [(0, 0), (.13, 0), (.13, .025), (.03, .05), (.024, .12), (0, .12)], GLD, "noline", 30, smooth=True), .008); tubes("ga", [[(.255 * math.sin(a), .0, .385 - .255 * math.cos(a)) for a in np.linspace(-.25, 2.75, 20)]], .013, GLD, .007, GE); GS = _em("gsp"); GS.parent = GE; GS.location = (0, 0, .385); GR_ = .222; GB = E_("gb", (GR_,) * 3, ZERO, bm_("sea", "#3f9af0", shade=(.62, .56, .86), gloss=.25), GS, .009, seg=56, rings=36)
[epatch(f"gc{i}", ZERO, (GR_,) * 3, d, a, bm_("lnd", "#6ccf5a", shade=(.62, .60, .78)), GS, .16, .004, ph=i * 1.7) for i, (d, a) in enumerate((((-.62, -.70, .42), .46), ((-.30, -.85, -.42), .34), ((.72, -.62, .46), .42), ((.60, -.70, -.52), .26), ((-.95, .2, -.2), .4), ((.2, .9, .3), .6)))]
GEY = Eyes("gey", .038, 1.15, GE); GEY.e.location = (0, -.226, .40); GMO = ink_line("gmo", [(.042 * u, -.226, .312 + .016 * u * u) for u in np.linspace(-1, 1, 9)], .006, GE)
# --------------- the dino
DN = _em("dn"); DN.location = (-.60, .34, 0); GN, GNL = bm_("dng", "#58c85a", shade=(.56, .56, .78)), bm_("dnl", "#c8f08a", shade=(.70, .68, .78)); DB = puffball("dno", [(0, 0, .25, .17), (-.11, .02, .25, .145), (.09, 0, .30, .135), (.13, -.01, .40, .105), (.15, -.02, .50, .095), (.17, -.03, .62, .145), (.24, -.08, .585, .105), (-.21, .03, .22, .095), (-.29, .03, .21, .070), (-.36, .03, .225, .048), (.10, -.09, .11, .068), (.10, -.09, .06, .066), (-.12, -.09, .11, .068), (-.12, -.09, .06, .066), (.12, .10, .08, .07), (-.10, .10, .08, .07)], GN, .010, seg=30); DB.parent = DN
for i, (x, z, a) in enumerate(((-.27, .285, -.5), (-.17, .385, -.35), (-.04, .425, -.1), (.055, .52, -1.0), (.05, .66, -1.0), (.12, .765, -.4))): o = lathe(f"dsp{i}", [(0, -.03), (.040, -.03), (.022, .035), (0, .062)], TRM, "noline", 16, smooth=True); o.rotation_euler = (0, a, 0); o.location = (x, .01, z); A(DN, o, .007)
DEY = Eyes("dey", .045, 1.1, DN); DEY.e.location = (.155, -.172, .675); DMO = ink_line("dmo", [(.235 + .055 * u, -.190 + .02 * u * u, .560 + .024 * u * u) for u in np.linspace(-1, 1, 9)], .0065, DN)
# --------------- ball and blocks
BL = _em("bal"); E_("blb", (.13, .13, .13), ZERO, bm_("bb1", "#ff5a5a", shade=(.68, .48, .66), gloss=.3), BL, .009, seg=36, rings=24); epatch("blp", ZERO, (.13,) * 3, (-.3, -.8, .5), .62, bm_("bb2", "#ffe04a", shade=(.78, .62, .62)), BL, .0, .004); BL.location = (.70, .30, .165)
finish_uv(); sc.view_settings.exposure = .0
KD = child(); BA = Moony("ba", True); BA.e.scale = (.29,) * 3; KN = lathe("kn", [(0, .04), (.05, .02), (.13, -.12), (.10, -.14), (0, -.11)], bm_("mspot", "#ffcf52"), "noline", 20, smooth=True); KN.location = (0, 0, -1.0); A(BA.e, KN, .022); STR = String("str", 24, .0035, INKM, .0015, 8); TN = Tin("tn", .34, .25, .13, .008, 0); TN.e.location = (.17, -.02, .046); ST = starset(12, "st"); PW2 = PlasterWipe("pw2", "pink"); PM = plaster("pm", 1.06, .37, 1.0, .03, "tan", .024); PM.parent = BA.e; PM.matrix_local = BA.spot(*Moony.PL)
def hitm(o, par, x, z, rot, rng=3.):
    """matrix on the front of an object, in the space of its moving parent"""
    bpy.context.view_layer.update(); M = o.matrix_world; Mi = M.inverted(); p = Mi @ V((x, -rng, z)); d = (Mi.to_3x3() @ V((0, 1, 0))).normalized(); ok, c, n, _ = o.ray_cast(p, d); assert ok, (o.name, x, z)
    c = M @ c; n = (M.to_3x3().inverted().transposed() @ n).normalized(); W = Matrix.Translation(c + n * .004) @ (-n).to_track_quat("Y", "Z").to_matrix().to_4x4() @ Matrix.Rotation(rot, 4, "Y"); return par.matrix_world.inverted() @ W if par else W
flat = lambda x, y, z, r=0.: Matrix.Translation((x, y, z)) @ Matrix.Rotation(r, 4, "Y")
TG = [("db", DN, hitm(DB, DN, -.66, .27, .5), .22, .17, "pink"), ("dt", DN, hitm(DB, DN, -.43, .73, -.6), .13, .13, "tan"), ("g1", GS, hitm(GB, GS, CX_ - .10, 1.03, -.6), .17, GR_, "tan"), ("g2", GS, hitm(GB, GS, CX_ + .09, .775, .4), .15, GR_, "pink"), ("b1", BU, hitm(HB, BU, BX_ + .10, 1.475, .6), .15, .19, "tan"), ("p1", None, flat(BX_ + .02, BY_ - .157, .735, .5), .19, None, "blue"), ("c1", None, flat(CX_ - .13, CY_ - .234, .22, -.5), .24, None, "yellow"), ("w1", None, flat(.66, YB - .008, 2.46, .5), .24, None, "green"), ("w2", None, flat(.02, YB - .008, 1.72, -.4), .24, None, "tan"), ("w3", None, flat(.86, YB - .008, 1.62, .2), .24, None, "pink"), ("bl", BL, hitm(next(o for o in BL.children_recursive if o.name.startswith("blb")), BL, .74, .16, -.4), .14, .13, "blue"), ("kd", "KD", None, .15, .20, "tan")]
PL = [plaster("pl" + n, L, L * .40, R, .010, k, .006) for n, _, _, L, R, k in TG]; T1 = [HIT + d for d in (0, 2, 0, 3, 1, 2, 1, 4, 3, 5, 2, 0)]
BP = V((.0, .50, 1.62)); BUL = dict(kd=(-.40, .25), w2=(-.46, .5), g1=(-.17, .30), g2=(.12, .2), p1=(.10, .42), w1=(.30, .30), w3=(.38, .30), b1=(-.36, .42), dt=(.26, .62), db=(-.05, .30), bl=(.10, .30), c1=(.05, .25))
CAM_ = [(1196, (0, -1.44, 1.62), (0, .50, 1.62), 40), (1204, (0, -1.43, 1.62), (0, .50, 1.62), 40), (1218, (.02, -2.95, 1.40), (.02, .8, 1.08), 45), (1232, (.02, -3.02, 1.38), (.02, .8, 1.04), 45), (1248, (.04, -2.85, 1.40), (.04, .8, 1.06), 45)]
def anim(f):
    reset(ST); C.ARM_L = .235; w = math.sin(f * .2); u = fade(f, 1205, 1216); dm = lambda t, s=1.: s * damp(t, 7, .9) if t > 0 else 0
    BA.e.location = BP.lerp(V((.40 + .02 * math.sin(f * .13), .72, 1.86 + .02 * w)), u); BA.e.rotation_euler = (0, .05 * math.sin(f * .13) * u + dm(f - HIT, .05), 0); BA.ey.pose(1 if f % 41 > 2 else .1, (-.2 * u, -.2 - .5 * u), "up", 1 + .10 * bump(f, HIT + 3, 7))
    # the child lands in front of the tin and it springs open
    jp = .16 * math.sin(math.pi * clamp((f - 1203) / 9)) + .10 * abs(math.sin((f - HIT) * .32)) * fade(f, HIT, HIT + 2) * (1 - fade(f, 1240, 1246)); KD.at(-.06, .86, 0, .035 + jp); hd = V((.30, .66, 1.02 + .02 * w + jp * .6)); aR = V((-.40, .66, .92)).lerp(V((-.34, .56, 1.12 + jp)), fade(f, HIT - 3, HIT + 2)); KD.pose(f, pick(f, "gr_awe", (HIT - 1, "cc_shine"), (HIT + 3, "dl_joy")), armL=hd, armR=aR, head_tilt=.07 * math.sin(f * .3), nb=f > HIT)
    h = KD.ch.hand_world("L"); bpy.context.view_layer.update(); b = BA.e.location + V((0, 0, -.29 * 1.13)); STR.set(np.array([tuple(h.lerp(b, t) + V((.03 * math.sin(t * math.pi) * math.sin(f * .15 + 2), 0, -.03 * math.sin(t * math.pi)))) for t in np.linspace(0, 1, 24)]))
    TN.open(clamp((1 - math.exp(-(f - OPEN) / 1.6)) * (1 + .22 * damp(f - OPEN, 4, .9)), 0, 1.1) if f > OPEN else 0); TN.e.scale = (1 + dm(f - OPEN, .10), 1 + dm(f - OPEN, .10), 1 - dm(f - OPEN, .14)); TN.e.rotation_euler = (0, .03 * math.sin(f * 2.2) * bump(f, OPEN - 4, 5), .15)
    DN.rotation_euler = (0, dm(f - HIT, .08), .10); BU.rotation_euler = (0, dm(f - HIT - 1, .06), .15); GE.rotation_euler = (0, dm(f - HIT, .06), 0); GS.rotation_euler = (0, 0, dm(f - HIT, .20)); BL.location.x = .70 + dm(f - HIT - 2, .02)
    for e, k, t in ((DEY, (.6, .5), 0), (BEY, (.7, -.2), 1), (GEY, (-.7, .1), 0)): e.pose(1 if (f + int(k[0] * 30)) % 45 > 2 else .1, k, "up", 1 + .22 * bump(f, HIT + t + 2, 8))
    bpy.context.view_layer.update(); kh = KD.ch.head.matrix_world
    for i, (o, (n, par, M, L, R, k)) in enumerate(zip(PL, TG)):
        if par == "KD": zz = .085; E1 = kh @ Matrix.Translation((-.10, -math.sqrt(1 - (.10 / .235) ** 2 - (zz / .2185) ** 2) * .205 - .006, zz)) @ Matrix.Rotation(-.40, 4, "Z") @ Matrix.Rotation(-.38, 4, "X") @ Matrix.Rotation(.45, 4, "Y")
        else: E1 = par.matrix_world @ M if par else M
        t0 = OPEN + 1 + (i % 4) * .7; v = clamp((f - t0) / (T1[i] - t0)); q0 = Matrix.Translation((.17 - .05 + .10 * (i % 2), -.02 - .07 + .013 * i, .075 + .006 * i)) @ Matrix.Rotation(-math.pi / 2 + .2, 4, "X") @ Matrix.Rotation(.2 * (-1) ** i, 4, "Y"); k_ = .62 if L > .2 else .9
        if v >= 1: sq = 1 + .25 * damp(f - T1[i], 3, 1.2) if f - T1[i] < 12 else 1; o.matrix_world = E1 @ Matrix.Diagonal((sq, 1, sq, 1)); continue
        g = 1 - (1 - v) ** 1.4; a, b_ = q0.translation, E1.translation; p = a.lerp(b_, g) + V((BUL[n][0] * math.sin(math.pi * g), -.50 * math.sin(math.pi * g), BUL[n][1] * math.sin(math.pi * g))); o.matrix_world = Matrix.Translation(p) @ q0.to_quaternion().slerp(E1.to_quaternion(), ss(g)).to_matrix().to_4x4() @ Matrix.Rotation(math.tau * (1 if i % 2 else -1) * ss(g), 4, "Y") @ Matrix.Scale(lerp(k_, 1, ss(min(1, v * 2))), 4)
    for j, i in enumerate((0, 2, 4)): burst(ST[4 * j:4 * j + 4], f, T1[i], PL[i].matrix_world.translation + V((0, -.10, 0)), .13, .24, .038, 11)
    glide(f, CAM_, 0, 9, V((0, .8, 1.1))); PW2.set((f - 1236.5) / 20.)
KICKS += [(HIT, .5), (OPEN, .2)]
if __name__ == "__main__": run2(anim)
