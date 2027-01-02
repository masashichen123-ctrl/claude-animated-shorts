# Inside the submarine. 718-751: "Now look through the periscope." (out of a black iris, into the eyepiece) and 790-822: "Is it coming? Or GOING?" (the captain looks through it upside down). The round view between them is scene_scope.
import os, sys; os.environ["BLIGHT"] = "zsub"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zkit import *; from zkit import _em, _hull, _cyl, _hx
t_ = lambda n, c, s=(.50, .54, .80), **k: T.toon("su_" + n, c, shadow=s, ao=False, **k); RC, ZC = 1.85, 1.22
def plates(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#3f7f78"); d.rectangle((0, 0, w, h * .5), fill="#458880")
    for x in range(4):
        for y in range(4):
            X, Y = w * x / 4, h * y / 4; d.rectangle((X, Y, X + w / 4, Y + h / 4), outline="#2c5c5a", width=9); [d.ellipse((a - 8, b - 8, a + 8, b + 8), fill="#6fb0a4") for a, b in [(X + 30 + k * (w / 4 - 60) / 3, Y + q) for k in range(4) for q in (30, h / 4 - 30)]]
HULLP = T.toon("su_hull", "#ffffff", tex=ctex("subplate", (1024, 1024), plates), shadow=(.50, .54, .82), ao=False); RIB = t_("rib", "#5fa294"); PIP = [sf("suP" + c[1:], c, gloss=.4) for c in ("#e0803a", "#d8b04a", "#c84a4a", "#7a9ad8")]; DK_ = t_("dk", "#2f4a50")
bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); n = 48; row = [[bm.verts.new((RC * math.cos(TAU * i / n), y, ZC + RC * math.sin(TAU * i / n))) for i in range(n + 1)] for y in (-5., 3.2)]
for i in range(n):
    fc = bm.faces.new((row[0][i], row[1][i], row[1][i + 1], row[0][i + 1])); fc.smooth = True
    for l, (a, b) in zip(fc.loops, ((i, 0), (i, 1), (i + 1, 1), (i + 1, 0))): l[uvl].uv = (a * TAU * RC / n / 2.4, b * 8.2 / 2.4)
bm.normal_update(); T.mesh_obj("hull", bm, HULLP, "noline", smooth=True); FLR = T.toon("su_floor", "#ffffff", tex=ctex("subgrid", (512, 512), lambda d, S_: (d.rectangle((0, 0, *S_), fill="#4c6670"), [d.rectangle((x + 10, y + 10, x + 54, y + 54), fill="#33474f") for x in range(0, 512, 64) for y in range(0, 512, 64)])), shadow=(.50, .54, .80)); q = box("floor", 2.72, 8.2, .06, (0, -.9, -.03), FLR); T.uv_box(q, .9)
for i in range(7): y = -2.9 + i * .98; o = tubes(f"rib{i}", [((( RC - .06) * math.cos(a), y, ZC + (RC - .06) * math.sin(a)), ((RC - .06) * math.cos(b), y, ZC + (RC - .06) * math.sin(b))) for a, b in ((lerp(-.62, math.pi + .62, k / 32), lerp(-.62, math.pi + .62, (k + 1) / 32)) for k in range(32))], .055, RIB, 10); I(o, .012, None, False)
# ---------------- bulkhead with a round door
o = _cyl("bulk", RC - .02, .06, (0, 3.0, ZC), t_("bulk", "#4a8f86"), X90); I(o, 0); I(torus("dr", .72, .07, (0, 2.95, 1.05), X90, RIB, c="noline", seg=60, rs=12), .012, None, False); I(_cyl("drd", .69, .05, (0, 2.94, 1.05), t_("door", "#c8584a"), X90), .010); I(torus("drw", .24, .028, (0, 2.84, 1.05), X90, BRASSM, c="noline", seg=40, rs=10), .010, None, False); o = tubes("drs", [((-.24, 2.84, 1.05), (.24, 2.84, 1.05)), ((0, 2.84, .81), (0, 2.84, 1.29)), ((0, 2.96, 1.05), (0, 2.84, 1.05))], .022, BRASSM, 8); I(o, .009, None, False)
[I(T.ell(f"rv{i}", (.040, .03, .040), (.98 * math.cos(TAU * i / 14), 2.95, 1.05 + .98 * math.sin(TAU * i / 14)), RIB, c="noline", seg=14, rings=10), .008) for i in range(14)]
# ---------------- pipes along both walls and the roof
PZ_ = 2.36
for i, (a, r, k) in enumerate(((.62, .055, 0), (.44, .040, 1), (.80, .035, 2), (math.pi - .62, .055, 1), (math.pi - .44, .040, 3), (math.pi - .82, .045, 0), (1.25, .05, 3), (1.95, .06, 2))): R_ = RC - .20; o = rod(f"pi{i}", V((R_ * math.cos(a), -4.5, ZC + R_ * math.sin(a))), V((R_ * math.cos(a), 2.98, ZC + R_ * math.sin(a))), r, PIP[k], c="noline"); I(o, .010, None, False); [I(_cyl(f"pj{i}{j}", r * 1.45, .07, (R_ * math.cos(a), y, ZC + R_ * math.sin(a)), PIP[k], X90), .009) for j, y in enumerate((-1.3, .15, 1.6))]
BAR = I(rod("bar", V((-1.10, .62, PZ_)), V((.55, .62, PZ_)), .035, BRASSM, c="noline"), .010, None, False); [I(rod(f"bah{s}", V((x, .62, PZ_)), V((x, .62, 2.95)), .022, BRASSM, c="noline"), .008, None, False) for s, x in enumerate((-1.02, .47))]
LM = []
for i, (x, y) in enumerate(((.0, -.9), (.0, 1.9))): e = _em(f"lm{i}"); e.location = (x, y, 2.88); I(_cyl(f"lm{i}c", .13, .08, (0, 0, .06), DK_), .009, e); o = T.ell(f"lm{i}b", (.09, .09, .12), (0, 0, -.06), selflit("bulb", "#ffe9a0", 1.15), c="noline"); o.parent = e; o = tubes(f"lm{i}g", [((.115 * math.cos(a), .115 * math.sin(a), .03), (.115 * math.cos(a), .115 * math.sin(a), -.14)) for a in (0, 1.57, 3.14, 4.71)] + [((.115 * math.cos(a), .115 * math.sin(a), -.14), (0, 0, -.22)) for a in (0, 1.57, 3.14, 4.71)], .010, INKT, 6); o.parent = e
# ---------------- dials, red and green
DL = []; GLO = {c: selflit("dl" + c[1:], c, 1.08) for c in ("#ff5a4a", "#58f08a", "#ffd24a")}
def dial(n, par, x, z, r, c):
    I(_cyl(n + "c", r * 1.18, .06, (x, -.01, z), BRASSM, X90), .009, par); o = _cyl(n + "f", r, .012, (x, -.046, z), GLO[c], X90); o.parent = par; o = tubes(n + "t", [((x + r * .72 * math.sin(a), -.054, z + r * .72 * math.cos(a)), (x + r * .92 * math.sin(a), -.054, z + r * .92 * math.cos(a))) for a in (lerp(-2.2, 2.2, i / 8) for i in range(9))], r * .045, INKT, 5); o.parent = par; e = _em(n + "n"); e.parent = par; e.location = (x, -.062, z); o = tubes(n + "k", [((0, 0, -r * .2), (0, 0, r * .72))], r * .075, INKT, 6); o.parent = e; o = _cyl(n + "h", r * .14, .014, (0, 0, 0), INKT, X90); o.parent = e; DL.append(e)
for s, (x, y, a) in enumerate(((-1.18, 1.62, 24), (1.20, 1.52, -26))):
    e = _em(f"pn{s}"); e.location = (x, y, 0); e.rotation_euler = (0, 0, D2(a)); ib(f"pnb{s}", .82, .16, 1.12, (0, .08, 1.22), DK_, .014, e)
    for i, (dx, dz, r, c) in enumerate(((-.19, 1.55, .15, "#ff5a4a"), (.20, 1.57, .13, "#58f08a"), (-.22, 1.17, .12, "#58f08a"), (.17, 1.16, .17, "#ff5a4a"), (-.20, .85, .10, "#ffd24a"), (.12, .84, .10, "#58f08a"), (.31, .84, .07, "#ff5a4a"))): dial(f"d{s}{i}", e, dx * (1 if s else -1), dz, r, c)
def wheel(n, p, r, m, rot=(0, 0, 0)):
    e = _em(n); e.location = p; e.rotation_euler = rot; k = _em(n + "k"); k.parent = e; I(torus(n + "t", r, r * .13, (0, 0, 0), X90, m, c="noline", seg=40, rs=10), .009, k, False); o = tubes(n + "s", [((-r * math.cos(a), 0, -r * math.sin(a)), (r * math.cos(a), 0, r * math.sin(a))) for a in (0, 1.047, 2.094)], r * .09, m, 8); I(o, .007, k, False); I(rod(n + "x", V((0, 0, 0)), V((0, .28, 0)), r * .12, DK_, c="noline"), .007, e, False); return k
WH = wheel("wh", (.98, .30, .98), .19, PIP[2], (0, 0, D2(-40))); I(rod("whp", V((1.13, .48, 0)), V((1.13, .48, 1.30)), .050, PIP[1], c="noline"), .010, None, False)
ib("crt", .55, .42, .42, (-1.02, -.75, .21), t_("chest", "#b8783e"), .012); I(_cyl("mugs", .05, .11, (-1.0, -.78, .475), sf("mug", "#fff0dc", gloss=.4)), .007)
# ---------------- the periscope: column, head with eyepiece and two handles
CO = I(rod("col", V((0, 0, 0)), V((0, 0, 3.04)), .085, sf("sucol", "#c4d2d4", gloss=.6), c="noline"), .012, None, False); I(_cyl("colf", .20, .06, (0, 0, .03), DK_), .010); I(_cyl("colr", .16, .10, (0, 0, 2.98), DK_), .010); PE = _em("pe"); I(lathe("peb", [(0, -.24), (.13, -.24), (.165, -.20), (.165, .16), (.13, .22), (0, .22)], SUBM, "noline", 40), .012, PE); bpy.data.objects["peb"].location = (0, 0, 1.04)
def disc_(n, r_, y, m): o = lathe(n, [(0, -.004), (r_, -.004), (r_, .004), (0, .004)], m, "noline", 120); o.rotation_euler = X90; o.location = (0, y, 1.08); return o
o = lathe("pec", [(0, 0), (.085, 0), (.085, .10), (.125, .17), (.125, .20), (.100, .20), (.085, .13), (0, .13)], BLKM, "noline", 120); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, -.12, 1.08); I(o, .010, PE, False); o = disc_("pel", .088, -.262, selflit("sulens", "#9fe8ff", 1.05)); o.parent = PE; LNS = selflit("sublk", "#120c1c"); o = disc_("pel2", .052, -.272, LNS); o.parent = PE
for s in (-1, 1): I(rod(f"peh{s}", V((s * .14, 0, .90)), V((s * .40, -.02, .90)), .020, BRASSM, c="noline"), .008, PE, False); I(rod(f"peg{s}", V((s * .25, -.01, .90)), V((s * .42, -.02, .90)), .032, BLKM, c="noline"), .008, PE, False)
# ---------------- people, sweat
PV = _em("pv"); CP = ride(subcap("uc", 6), PV); K1 = crew("k1", "#4a6a9f", "#2f3f6a", 7, True); K2 = crew("k2", "#b8603a", "#8a3a2a", 12)
def drops(a, n, seed):
    r = random.Random(seed); return [(I(T.ell(f"{a.ch.name}dr{i}", (.014, .007, .020), (0, 0, 0), sf("sweat", "#8fe0ff", gloss=.7), c="noline", seg=14, rings=10), .004, a.ch.head), r.uniform(-.13, .13), r.uniform(0, 40), r.uniform(34, 48)) for i in range(n)]
SW = drops(K1, 4, 3) + drops(K2, 4, 5) + drops(CP, 3, 9); noshadow(*[q[0] for q in SW]); from cast3d import _bvh; BV = _bvh()
IR = Iris(); WP = Wipe(); finish_uv(); tinted((), skip=("char_outline",)); KICKS += [(736, .5), (814, 1.3)]
E_ = lambda f, *ks: next((k[1] for k in reversed(ks) if f >= k[0]), ks[0][1])
def anim(f):
    AMB.default_value = (1, 1, 1, 1); light((.36, .72, -.62), 1.); B_ = f >= 780; sway = .02 * math.sin(f * .07)
    for i, e in enumerate(LM): e.rotation_euler = (.10 * math.sin(f * .07 + i), .14 * math.sin(f * .06 + i), 0)
    for i, e in enumerate(DL): e.rotation_euler = (0, 1.5 * math.sin(f * (.09 + .013 * (i % 5)) + i * 1.7) + .10 * math.sin(f * .9 + i), 0)
    # ---- periscope: first turned to him, at "periscope" to us; later to him again
    a0 = -114; pa = key(f, (734, a0), (743, 0.)) + (6 * bump(f, 746, 5) if f < 747 else 0) if not B_ else a0 + 3 * math.sin(f * .2); PE.rotation_euler = (0, 0, D2(pa)); dn = V((math.sin(D2(pa)), -math.cos(D2(pa)), 0)); hx = V((math.cos(D2(pa)), math.sin(D2(pa)), 0)); GR = {s: hx * s * .34 + V((0, 0, .905)) for s in (-1, 1)}; bpy.context.view_layer.update()
    # ---- the captain
    if not B_:
        px, py = -.56, .10; PV.location = (0, 0, 0); PV.rotation_mode = "XYZ"; PV.rotation_euler = (0, 0, 0); CP.at(px, py, key(f, (718, 8), (734, 14), (744, 34)) + 3 * math.sin(f * .09)); CP.z = 0; pt = ss((f - 720) / 6) * (1 - ss((f - 731) / 5)); end = GR[1] if 0 else hx * -.34 + V((0, 0, .905)); grb = min((GR[1], GR[-1]), key=lambda q: (q - V((px + .3, py, .9))).length) if f < 734 else None
        g0 = V((math.cos(D2(a0)), math.sin(D2(a0)), 0)) * .34 + V((0, 0, .905)); Lh = GR[1] if (GR[1] - g0).length < 9 else g0; 
        # his left hand turns the near handle round to us
        s_ = -1; Lh = GR[s_]; Rr = V((px - .22, py - .10, .62)).lerp(V((px + .10, py - .42, 1.02 + .02 * math.sin(f * .8))), pt); Rr = Rr.lerp(V((px - .24, py - .16, .98 + .03 * math.sin(f * .6))), ss((f - 738) / 6))
        CP.pose(f, E_(f, (718, "smile"), (722, "ip_sly"), (736, "grin"), (742, "dl_wink")), armL=Lh, armR=Rr, head_yaw=lerp(-.10, .25, pt), head_tilt=.06 * math.sin(f * .15) + .08 * pt, lean=.05, nb=True, look=0)
    else:
        w = ss((f - 802) / 8); w += .05 * math.sin(max(0, f - 810) * .5) * math.exp(-max(0, f - 810) * .16) * (f > 810); ax = dn; p0 = dn * .47 + V((0, 0, 1.07)); PV.location = p0; PV.rotation_mode = "QUATERNION"; from mathutils import Quaternion; PV.rotation_quaternion = Quaternion(ax, -math.pi * w); pk = ss((f - 794) / 4) * (1 - ss((f - 800) / 3)) + ss((f - 810) / 3); rel = dn * (.15 * max(pk, ss((f - 801) / 3)) - .02); yaw = a0 + 180 + (-14 if f < 803 else 24) * pk; CP.at(rel.x, rel.y, yaw); hop = .10 * bump(f, 802, 3); CP.z = -1.07 + (.035 * abs(math.sin(f * .45)) if f < 797 else 0) * 1.; Qi = PV.rotation_quaternion.inverted(); loc = lambda q: Qi @ (V(q) - p0); bpy.context.view_layer.update()
        kn = ss((f - 802) / 8)
        CP.pose(f, E_(f, (790, "skeptical"), (795, "pt_huh"), (802, "ck_strain"), (811, "bs_huh"), (815, "pt_ooh")), armL=loc(GR[-1]), armR=loc(GR[1]), legs=((.085 + .05 * kn, -.02, .10 * bump(f, 806, 5)), (-.085 - .05 * kn, .02, .14 * bump(f, 805, 5))), head_yaw=(-.55 if f < 803 else .75) * pk, head_tilt=.08 * math.sin(f * .2) * pk, lean=.10 * (1 - pk), nb=True, look=0)
    # ---- crew: one at the wheel, one at the dials; later both turn their heads after him
    tw = ss((f - 804) / 8) if B_ else 0; th = f * .16; WH.rotation_euler = (0, .55 * math.sin(th), 0); bpy.context.view_layer.update(); K1.at(.70, .74, 30 - 24 * tw); h1 = WH.matrix_world @ V((-.17, -.02, -.08)); h2 = WH.matrix_world @ V((.17, -.02, .08)); K1.pose(f, E_(f, (718, "ck_strain"), (736, "nervous"), (790, "ck_strain"), (806, "bs_huh"), (815, "pt_ooh")), armL=h2, armR=h1, head_yaw=-.40 * (1 - tw) * ss((f - 734) / 5) if not B_ else -.45 * tw, head_tilt=1.05 * tw + .04 * math.sin(f * .2), lean=.06 + .04 * math.sin(th * 2), nb=True)
    K2.at(.44, 1.95, -8 + 12 * math.sin(f * .05)); K2.pose(f, E_(f, (718, "nervous"), (736, "pt_fear"), (790, "nervous"), (807, "bs_huh"), (815, "pt_ooh")), armL=(.20, -.14, .84 + .03 * math.sin(f * .9)), armR=(-.20, -.14, .84 + .03 * math.sin(f * .9 + 2)), head_tilt=-1.05 * tw + .05 * math.sin(f * .17), head_yaw=.2 * math.sin(f * .11), nb=True)
    for o, x, p, L_ in SW:
        u = ((f + p) % L_) / L_; z = lerp(.055, -.12, u); q = BV.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0]; o.location = (x, (q.y if q else -.15) - .006, z); show(o, ss(u / .15) * (1 - ss((u - .85) / .15)))
    # ---- camera
    LE = PE.matrix_world @ V((0, -.28, 1.08))
    if not B_: cams(f, [(718, 0, 745, (.10, -2.85, 1.34), (-.05, .3, 1.10), 50, (-.02, -2.45, 1.28), (-.10, .3, 1.08), 49, .8, 7, V((-.4, 0, 1.1)), .0), (740, 11, 752, (.02, -1.30, 1.12), (0, 0, 1.08), 44, (0, -.315, 1.08), (0, 0, 1.08), 40, 0, 7, V((0, -.3, 1.08)), .0)]); IR.set(lerp(0, 2.3, ss((f - 717) / 9)) if f < 727 else 9 if f < 749 else lerp(2.3, 0, (f - 748) / 4))
    else: cams(f, [(790, 0, 806, (.06, -1.95, 1.30), (-.24, .1, 1.10), 45, (.04, -2.05, 1.30), (-.24, .1, 1.10), 45, .8, 7, V((-.4, 0, 1.1)), .0), (799, 11, 823, (.10, -2.75, 1.40), (-.10, .2, 1.32), 50, (.06, -2.50, 1.36), (-.12, .2, 1.28), 49, -1.0, 7, V((-.4, 0, 1.1)), .0)]); IR.set(lerp(0, 2.3, (f - 789) / 5) if f < 795 else 9)
    WP.set(min(.5, .5 * (f - 816) / 6) if 816 < f else 0)
if __name__ == "__main__": big_noshadow(); finish(anim)
