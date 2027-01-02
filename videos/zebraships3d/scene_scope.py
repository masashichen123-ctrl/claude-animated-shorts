# Through the periscope. 752-789: "Which end is the front?" The round view glides along the zebra ship from one end to the other; both ends look the same. In and out through black.
import os, sys; os.environ["BLIGHT"] = "zday"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zkit import *; from zkit import _em, _hull, _cyl, _hx
WV = [(.24, 9.0, 62, .050, .6, 1.5), (.10, 4.1, 18, .040, 2.0, 1.4), (.18, 21., 100, .07, 0., 1.3)]
WM, _ = watermat("w", ("#0a78b8", "#12b4d0", "#6cf0e4"), ("#0a78b8", "#12b4d0", "#6cf0e4"), z=(-.42, .46), hz=(40., 135.), haze=("#a8ecf4", "#a8ecf4"), fade=(20., 60.)); S = FSea("sea", WV, WM, r0=80., R=190., n=190, s_=5.2, inkr=(16., 48.)); HM = pmat("zebra", 8192); SH = Ship("sh", HM, .026); SM = Smoke("sm", 20, "#6a6488", life=70)
CA = ride(captain("ca", 5), SH.root); C2 = ride(sailor2("s2", 8), SH.root); GLS = [_em(f"gls{i}") for i in range(2)]
CLM = soft('zcl', '#ffffff', shade=(.74, .80, .98), lo=-.2, hi=1.0); [cloud_(f"c{i}", p, s, i + 1, CLM) for i, (p, s) in enumerate((((-70, 90, 16), 8.), ((-30, 110, 24), 9.), ((14, 105, 17), 8.), ((52, 100, 25), 9.), ((85, 80, 15), 8.)))]; FG = [FlyGull(f"fg{i}", 1.) for i in range(3)]
# ---------------- cross hair and lens ring, fixed to the camera
XE = _em("xe"); XE.parent = cam; RD = selflit("zred", "#ff3f3f", 1.05); RX_ = .52
def bar_(n, w, h, x, y, z=0.): o = box(n, w, h, .0012, (x, y, z), RD if n[1] == "r" else LINE); o.parent = XE; o.visible_shadow = False; return o
LINE = selflit("zline", "#120c1c"); [bar_(f"xk{i}", w, h, x, y) for i, (w, h, x, y) in enumerate(((.34, .008, -.31, 0), (.34, .008, .31, 0), (.008, .34, 0, -.31), (.008, .34, 0, .31)))]; [bar_(f"xt{i}", .006, .040 if i % 2 else .024, -.42 + .07 * i, 0) for i in range(13) if abs(i - 6) > 1]; [bar_(f"xu{i}", .024, .006, 0, -.42 + .07 * i) for i in range(13) if abs(i - 6) > 1]
RI = T.mesh_obj("ri", (lambda b: ([b.faces.new(q) for q in [(b.verts.new((a_ * math.cos(TAU * i / 96), a_ * math.sin(TAU * i / 96), 0)), b.verts.new((b_ * math.cos(TAU * i / 96), b_ * math.sin(TAU * i / 96), 0)), b.verts.new((b_ * math.cos(TAU * (i + 1) / 96), b_ * math.sin(TAU * (i + 1) / 96), 0)), b.verts.new((a_ * math.cos(TAU * (i + 1) / 96), a_ * math.sin(TAU * (i + 1) / 96), 0))) for a_, b_ in ((.085, .098),) for i in range(96)]], b)[1])(bmesh.new()), RD, "noline", smooth=False); RI.parent = XE; RI.visible_shadow = False
def ring_(n, a_, b_, m, z=.001): bm = bmesh.new(); [bm.faces.new([bm.verts.new((r_ * math.cos(TAU * (i + j) / 128), r_ * math.sin(TAU * (i + j) / 128), z)) for r_, j in ((a_, 0), (b_, 0), (b_, 1), (a_, 1))]) for i in range(128)]; o = T.mesh_obj(n, bm, m, "noline", smooth=False); o.parent = XE; o.visible_shadow = False; return o
MB, MD, ML = selflit("zrimb", "#d8a23a"), selflit("zrimd", "#2f4a50"), selflit("zriml", "#20343c"); ring_("rm1", .520, .545, MB); ring_("rm2", .545, .560, LINE, .0012); ring_("rm3", .560, .690, MD); ring_("rm4", .690, .705, LINE, .0012); ring_("rm5", .705, .90, ML)
def dot_(n, x, y, r, m, z): o = _cyl(n, r, .0004, (x, y, z), m); o.parent = XE; o.visible_shadow = False; return o
for i in range(16): a = TAU * (i + .5) / 16; dot_(f"rva{i}", .625 * math.cos(a), .625 * math.sin(a), .024, LINE, .0014); dot_(f"rvb{i}", .625 * math.cos(a), .625 * math.sin(a), .017, MB, .0018)
LMP = [(dot_(f"lpa{i}", x, y, .062, LINE, .0014), dot_(f"lpb{i}", x, y, .050, selflit("lm" + c[1:], c, 1.05), .0018)) for i, (x, y, c) in enumerate(((-.24, .765, "#ff5a4a"), (0, .80, "#ffd24a"), (.24, .765, "#58f08a"), (-.24, -.765, "#58f08a"), (0, -.80, "#ff5a4a"), (.24, -.765, "#ffd24a")))]
IR = Iris(); finish_uv(); tinted((), skip=("char_outline",))
E_ = lambda f, *ks: next((k[1] for k in reversed(ks) if f >= k[0]), ks[0][1])
def anim(f):
    g = f - 640; sky("#1668e0", "#48aaf6", "#d8f4ff", "#1fb0c8"); AMB.default_value = (.90, 1.06, 1.0, 1); light((.42, .80, -.60), 1.); S.D = 0; M = SH.root; M.location = (0, 0, .08 * math.sin(g * .09) + .4 * float(S.h(0, 0, g))); M.rotation_euler = (.014 * math.sin(g * .07), -.014 * math.sin(g * .08 + .6), 0)
    # two people, one at each end, both looking the way the ship may go
    cs = .84; CA.at(cs * LB(1.), -.50, 24); CA.z = float(ZT(cs)); CA.pose(f, "smug", armL=(.20, -.05, .62), armR=(-.23, -.17, 1.24), head_nod=-.10, head_tilt=.05 * math.sin(g * .09)); C2.at(-cs * LB(1.), -.50, -24); C2.z = float(ZT(cs)); C2.pose(f, "happy", armL=(.23, -.17, 1.24), armR=(-.20, -.05, .62), head_nod=-.10, head_tilt=-.05 * math.sin(g * .09))
    for i, b in enumerate(FG): b.put(V((-2.5 + 2.6 * i + .07 * (f - 770), 6 + 2 * i, 7.2 + .8 * i + .3 * math.sin(f * .06 + i))), 6 * math.sin(f * .05 + i), f + i * 9, .9)
    bpy.context.view_layer.update(); SM.go(g, lambda b: SH.funnel(1 if int(b * 7) % 2 else -1), lambda b: V((0, .03, .055)), .62)
    # the view: one end (which), sweep, other end (front?), a jerky look back
    x = key(f, (752, 7.4), (757, 7.9), (767, -7.5), (773, -8.0), (781, .6), (789, .2)); z = key(f, (752, 2.5), (757, 2.35), (762, 3.0), (767, 2.4), (773, 2.4), (781, 2.9), (789, 2.9)); fv = key(f, (752, 26), (757, 24), (762, 27), (767, 24), (773, 24), (781, 50), (789, 51)); wob = V((.05 * math.sin(f * .5), 0, .06 * math.sin(f * .37))); p = V((x * .55, -19., 1.35 + .15 * math.sin(f * .11))); ro = 3 * math.sin(f * .16) 
    cams(f, [(752, 0, 789, p, V((x, 0, z)) + wob, fv, p, V((x, 0, z)) + wob, fv, ro, 400, V((x, 0, 2)), .0)])
    r_ = RX_ * (ss((f - 751) / 4)) * (1 - ss((f - 785) / 4)); q = 12 / cam.data.lens * .5; XE.location = (0, 0, -.498); XE.scale = (max(1e-4, q * r_ / RX_),) * 2 + (1,); IR.set(r_, 0, 0); k = 1 + .5 * bump(f, 757, 3) + .5 * bump(f, 770, 3); RI.scale = (k, k, 1); [(a.__setattr__('scale', (1 + .18 * bump((f + 5 * i) % 18, 9, 5),) * 2 + (1,)), b.__setattr__('scale', (1 + .18 * bump((f + 5 * i) % 18, 9, 5),) * 2 + (1,))) for i, (a, b) in enumerate(LMP)]
if __name__ == "__main__": air_noshadow(); finish(anim, set(S.objs))
