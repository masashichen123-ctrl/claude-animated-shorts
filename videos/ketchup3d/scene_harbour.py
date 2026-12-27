# In front of the curtain, then an old harbour kitchen of Southeast Asia. 906-1079 "And here's the weirdest part. The very first ketchup had no tomatoes, either. It was a sauce made from fish."
# 906 goes on from scene_stalls (bottle before the shut red curtain, same camera); 1079 ends close on the fish in its jar (scene_wall begins on that photo).
import os; os.environ["BLIGHT"] = "harbour"
from mkit import *; from mkit import _em, _hull, _cyl
STK, SHAME, OPENC, FISH, SMELL, FAINT = 988, 1000, 1021, 1052, 1057, 1064
# ---------------- stage, kitchen floor, dock, sea
FL = tn("ha_fl", "#ffffff", tex=P.planks("ha_fl", "#c88a58", "#6a4038", 7, vertical=True, knots=False, size=512)); floor("hf0", -4.5, 4.5, -6, 5.2, FL, 1.6); ib("hfe", 9, .14, .30, (0, 5.24, -.12), WOODD, .01, .012)
def sea(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#1f9fb0"); R = random.Random(3)
    for i in range(90): x, y, L = R.uniform(0, w), R.uniform(0, h), R.uniform(40, 130); [d.arc((x + ox - L, y - 12, x + ox + L, y + 12), 200, 340, fill=R.choice(("#5fd0d0", "#ffd08a", "#158a9e")), width=7) for ox in (-w, 0, w)]
floor("sea", -90, 90, 5.2, 130, T.toon("ha_sea", "#ffffff", tex=tex("ha_sea", (1024, 1024), sea), shadow=(.7, .7, .9)), 9.); bpy.data.objects["sea"].location.z -= .75
s_ = T.ell("sunb", (7.5, .5, 7.5), (9, 120, 9.5), T.flat("ha_sun", "#ffe08a", 1.05), c="noline", seg=48, rings=24); s_.visible_shadow = False; glow("sung", (9, 118, 9.5), 17, "#ffd07a", .45)
for i, (x, y, r, h, c) in enumerate(((-30, 110, 20, 9, "#3a8a90"), (34, 115, 22, 8, "#4a7f9a"), (-8, 125, 14, 5, "#5a9aa8"))): o = T.ell(f"isl{i}", (r, 4, h), (x, y, -1), mk(f"ha_isl{i}", c, shade=(.70, .70, .88)), c="noline", seg=48, rings=20); _hull(o, .07, taper=0)
CM = mk("ha_cl", "#ffd8b0", shade=(1., .74, .78))
for i, (x, y, z, k) in enumerate(((-20, 118, 30, 5.), (20, 120, 36, 5.6), (-2, 122, 45, 5.), (38, 118, 26, 4.6))): o = puffball(f"hcd{i}", [(0, 0, 0, 1), (1.0, 0, -.15, .72), (-1.05, 0, -.12, .75), (.45, 0, .45, .72), (-.45, 0, .38, .62), (1.7, 0, -.3, .45)], CM, .012, .6, 18); o.location = (x, y, z); o.scale = (k * 1.2, k * .5, k * .7); o.visible_shadow = False
def boat(n, x, y, k, c, sc):
    e = _em(n); e.location = (x, y, -.75); e.scale = (k,) * 3; prof = [(-1.5, .75), (-1.15, .05), (1.1, .05), (1.55, .85), (1.2, .55), (-1.1, .50)]; bm = bmesh.new(); a = [bm.verts.new((px, -.35, z)) for px, z in prof]; b = [bm.verts.new((px, .35, z)) for px, z in prof]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % 6], a[(i + 1) % 6])) for i in range(6)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(n + "h", bm, mk("bt" + c[1:], c), "noline", smooth=False), .02)
    ir(n + "m", (0, 0, .4), (.05, 0, 3.0), .045, WOODD, .012, e); P_ = [(-1.1, .95), (1.05, .85), (1.25, 1.6), (.95, 2.4), (.35, 2.95), (-.55, 2.55), (-1.0, 1.8)]; bm = bmesh.new(); a = [bm.verts.new((px, -.12, z)) for px, z in P_]; b = [bm.verts.new((px, -.08, z)) for px, z in P_]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % 7], a[(i + 1) % 7])) for i in range(7)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(n + "s", bm, mk("bs" + sc[1:], sc), "noline", smooth=False), .02); [ir(f"{n}b{i}", (-1.05 + .04 * i, -.16, 1.25 + .42 * i), (1.12 - .10 * i, -.16, 1.2 + .42 * i), .028, WOODD, .008, e) for i in range(4)]; return e
BO = [boat("bo0", -2.9, 13, 1.25, "#c8503a", "#ffb04a"), boat("bo1", 3.6, 19, 1.4, "#3a6aa8", "#ff7f5a"), boat("bo2", -7.5, 34, 1.7, "#7a4a9a", "#ffe08a"), boat("bo3", .9, 40, 1.6, "#2f8f7a", "#ff9a6a")]
def palm(n, x, y, h, lean):
    e = _em(n); e.location = (x, y, -.7); pts = [V((lean * (i / 8) ** 1.8, 0, h * i / 8)) for i in range(9)]; tubeobj(n + "t", pts, .10, mk("ha_pt", "#a86a44"), .014, e); top = pts[-1]
    for i in range(9):
        a = TAU * i / 9 + .2; L = 1.35; bm = bmesh.new(); m = 8; T_ = []
        for j in range(m + 1): u = j / m; w = .20 * math.sin(math.pi * min(1, .1 + .9 * u)) ** .7; r = L * u; z = .42 * math.sin(u * 2.2) - .85 * u * u; T_.append([bm.verts.new((r, sg * w, z - abs(sg) * .10)) for sg in (-1, 0, 1)])
        for p, q in zip(T_, T_[1:]): bm.faces.new((p[0], p[1], q[1], q[0])); bm.faces.new((p[1], p[2], q[2], q[1]))
        o = T.mesh_obj(f"{n}l{i}", bm, mk("ha_pl%d" % (i % 2), ("#2fa05a", "#46b84e")[i % 2], shade=(.50, .56, .74)), "noline"); _solid(o, .03); o.location = top; o.rotation_euler = (0, 0, a); o.parent = e; _hull(o, .012, taper=0)
from mkit import _solid
palm("pa0", -2.6, 7.2, 4.6, .9); palm("pa1", 2.9, 8.2, 5.2, -.8); palm("pa2", 4.0, 7.4, 3.9, .5)
# roof: beams, thatch lip, things hanging
THA = mk("ha_th", "#e0a84e", shade=(.62, .50, .62)); THB = mk("ha_th2", "#c88a3c", shade=(.60, .50, .64))
for s in (-1, 1): [ir(f"pst{s}{y}", (s * 1.75, y, -.05), (s * 1.75, y, 2.75), .065, WOODK, .012) for y in (1.7, 4.6)]
ir("bm0", (-3.4, 1.7, 2.70), (3.4, 1.7, 2.70), .065, WOODK, .012); ir("bm1", (-3.4, 4.6, 2.70), (3.4, 4.6, 2.70), .065, WOODK, .012); ib("thr", 7.4, 4.2, .10, (0, 3.1, 3.18), THB, .01, .014); bpy.data.objects["thr"].rotation_euler = (.10, 0, 0)
for r_, (y, z, m) in enumerate(((1.12, 3.00, THA), (1.22, 3.18, THB))):
    bm = bmesh.new(); n = 46; W0 = 7.2; rows = [[bm.verts.new((-W0 / 2 + W0 * i / n, y - .10 * v, z - v * (.34 + .07 * math.sin(i * 2.3 + r_) + .05 * (i % 2)))) for i in range(n + 1)] for v in (0, .5, 1)]; [bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])) for a, b in zip(rows, rows[1:]) for i in range(n)]; o = T.mesh_obj(f"thl{r_}", bm, m, "noline", smooth=False); _solid(o, .05); _hull(o, .012, taper=0)
ib("ral", 6.8, .07, .08, (0, 4.75, .86), WOODK, .012, .010); ib("ral2", 6.8, .05, .06, (0, 4.75, .48), WOODK, .010, .009); [ib(f"rap{i}", .08, .08, .92, (-3.0 + 1.0 * i, 4.75, .42), WOODK, .01, .009) for i in range(7)]
def clay(n, x, y, z, r, h, c="#c8643a", lid=True, par=None):
    e = _em(n); e.location = (x, y, z); e.parent = par; m = mk("cl" + c[1:], c, shade=(.60, .46, .66), gloss=.25); lth(n + "b", [(0, 0), (r * .62, 0), (r * .92, h * .26), (r, h * .52), (r * .90, h * .76), (r * .62, h * .92), (r * .64, h), (r * .54, h), (r * .50, h * .90), (0, h * .86)], m, (0, 0, 0), .010, e, 40); lth(n + "g", [(r * 1.00, h * .47), (r * 1.018, h * .50), (r * 1.018, h * .57), (r * .99, h * .60)], mk("clg", "#ffe0a0"), (0, 0, 0), .004, e, 40)
    if lid: lth(n + "l", [(0, h * 1.10), (r * .40, h * 1.09), (r * .70, h * 1.02), (r * .76, h * .92), (r * .66, h * .90), (0, h * .95)], mk("cll", "#f4e2b8"), (0, 0, 0), .008, e, 30); q = torus(n + "r", r * .66, .013, (0, 0, h * .955), (0, 0, 0), WOODD, c="noline", seg=36, rs=8); A(e, q, .005)
    return e
CC = ("#c8643a", "#a84e38", "#e08a4a", "#8a5a6a")
for i, (x, y, r, h) in enumerate(((-1.28, 1.75, .27, .66), (-1.55, 2.6, .30, .80), (-.98, 3.7, .28, .74), (-1.75, 3.6, .30, .86), (1.22, 1.85, .28, .72), (1.52, 2.75, .32, .86), (.92, 3.55, .27, .70), (1.50, 3.80, .30, .84), (.22, 4.05, .25, .62), (-.38, 4.2, .27, .70))): clay(f"cj{i}", x, y, 0, r, h, CC[i % 4])
ib("bnch", .84, .50, .10, (-.15, 1.70, .27), WOODL, .02, .010); [ib(f"bnl{s}", .09, .42, .25, (-.15 + s * .31, 1.70, .10), WOODK, .01, .008) for s in (-1, 1)]; JZ = .325; JX, JY = -.15, 1.70; JAR = clay("bigj", JX, JY, JZ, .27, .56, "#e07a40", False)
for i, (x, z, k) in enumerate(((-1.10, 2.64, 0), (-.78, 2.64, 1), (.98, 2.64, 0), (1.26, 2.64, 1), (.62, 2.64, 2))):          # drying fish, garlic, basket
    if k == 2: hrod(f"hgr{i}", V((x, 1.7, z)), V((x, 1.7, z - .16)), .010, INKT, 0); lth(f"hgb{i}", [(0, -.42), (.12, -.40), (.18, -.26), (.19, -.16), (.17, -.16), (0, -.22)], mk("bask2", "#e8b050"), (x, 1.7, z), .009)
    else:
        hrod(f"hgr{i}", V((x, 1.7, z)), V((x, 1.7, z - .12)), .008, INKT, 0); e = _em(f"hf{i}"); e.location = (x, 1.7, z - .30); c = ("#6ab8c8", "#f0a070")[k]; bm = T.bm_sphere(1, 22, 14)
        for v in bm.verts: t = (v.co.z + 1) / 2; w = .070 * math.sin(math.pi * min(1, .12 + .88 * t)) ** .8; v.co = V((v.co.x * w, v.co.y * .030, (t - .5) * .36))
        A(e, T.mesh_obj(f"hfb{i}", bm, mk("fb" + c[1:], c, gloss=.5), "noline"), .008); A(e, T.ell(f"hft{i}", (.065, .012, .045), (0, 0, -.20), mk("fb" + c[1:], c, gloss=.5), c="noline", seg=14, rings=8), .008); q = _cyl(f"hfe{i}", .013, .008, (-.018, -.030, .11), INKT, X90); q.parent = e
for i, x in enumerate((-.42, .30)): ln = _em(f"ln{i}"); ln.location = (x, 1.62, 2.34); hrod(f"lnr{i}", V((x, 1.62, 2.46)), V((x, 1.62, 2.66)), .009, INKT, 0); lth(f"lnb{i}", [(0, .13), (.06, .13), (.12, .06), (.125, -.02), (.08, -.11), (0, -.12)], T.flat("ha_lan%d" % i, ("#ffd86a", "#ff9a5a")[i], 1.1), (0, 0, 0), .009, ln, 30); glow(f"lng{i}", (x, 1.58, 2.34), .42, "#ffd86a", .4)
# the cook's clay stove with its pot
SX_, SY_ = -.88, 2.05; lth("stv", [(0, 0), (.27, 0), (.30, .10), (.26, .40), (.29, .44), (0, .44)], mk("ha_st", "#d86a44", shade=(.60, .46, .66)), (SX_, SY_, -.01), .011, None, 40); ib("stf", .20, .05, .15, (SX_, SY_ - .27, .17), T.flat("ha_fire", "#ffb03a", 1.1), .02, .008); lth("ptt", [(0, .44), (.20, .45), (.28, .56), (.27, .64), (.30, .66), (.25, .66), (.24, .60), (0, .59)], mk("ha_pot", "#4a4a78", gloss=.4), (SX_, SY_, 0), .010, None, 40); lth("pts", [(0, .635), (.25, .635)], mk("ha_soup", "#e89a3a", gloss=.4), (SX_, SY_, 0), 0, None, 40)
STE = [puffball(f"sm{i}", [(0, 0, 0, .6), (.4, 0, -.1, .4), (-.4, 0, -.05, .42), (0, 0, .4, .4)], T.toon("ha_sm", "#fff4e0", shadow=(.86, .82, .94)), .06, 1., 14) for i in range(4)]
finish_uv()
# ---------------- cook, fish, bottle, curtain
CK = Act(Char("ck", shirt="#ff8a3a", hair="#241a28"), 6); sash(CK.ch, "#ffd84a"); skirt(CK.ch, "#2a6fb0", L=.32); o = lathe("ckb", [(RX * 1.075, -.022), (RX * 1.125, -.018), (RX * 1.115, .026), (RX * 1.06, .030)], mk("ckband", "#ffd84a"), "noline", 56); o.location = (0, .004, RZ * .50); o.parent = CK.ch.head; _hull(o, .006, taper=0); LAD = _em("lad"); A(LAD, rod("lad0", V((0, 0, .06)), V((0, 0, -.50)), .013, WOODK, c="noline"), .006); A(LAD, T.ell("lad1", (.055, .055, .035), (0, 0, -.52), WOODK, c="noline", seg=18, rings=10), .007)
FI = _em("fi"); TE = mk("fi_t", "#2fb8c8", shade=(.54, .54, .80), gloss=.6); PA = mk("fi_p", "#ffe6b0", shade=(.80, .66, .76)); FN = mk("fi_f", "#ff9a3a", shade=(.68, .48, .62))
bm = T.bm_sphere(1, 32, 22)
for v in bm.verts: t = (v.co.z + 1) / 2; q = 1.0 - .22 * t; v.co = V((v.co.x * .150 * q, v.co.y * .115 * q, -.30 + .52 * t))
A(FI, T.mesh_obj("fib", bm, TE, "noline"), .011); o = T.ell("fip", (.100, .05, .20), (0, -.075, -.09), PA, c="noline", seg=26, rings=16); o.parent = FI; FE = []
for s in (-1, 1): e = _em(f"fe{s}"); e.parent = FI; e.location = (s * .074, -.085, .115); A(e, T.ell(f"few{s}", (.070, .050, .076), (0, 0, 0), WHTF, c="noline", seg=24, rings=14), .009); p = T.ell(f"fep{s}", (.032, .014, .038), (0, -.046, 0), INKT, c="noline", seg=18, rings=10); p.parent = e; h = T.ell(f"feh{s}", (.011, .006, .012), (.010, -.060, .014), WHTF, c="noline", seg=10, rings=6); h.parent = e; l = T.ell(f"fel{s}", (.078, .058, .084), (0, .002, 0), TE, c="noline", seg=24, rings=14); bm = bmesh.new(); bm.from_mesh(l.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, -1), clear_outer=True); bm.to_mesh(l.data); bm.free(); lp = _em(f"feL{s}"); lp.parent = e; A(lp, l, .007); FE.append((p, h, lp))
MOU = torus("fim", .030, .015, (0, -.128, .010), X90, mk("fi_l", "#ff8a8a"), c="noline", seg=26, rs=10); A(FI, MOU, .006); q = _cyl("fim2", .024, .01, (0, -.122, .010), T.flat("fi_m", "#5a1a34"), X90); q.parent = FI
FF = []
for s in (-1, 1): e = _em(f"ff{s}"); e.parent = FI; e.location = (s * .125, 0, -.03); A(e, T.ell(f"ffm{s}", (.075, .014, .050), (s * .06, 0, 0), FN, c="noline", seg=18, rings=10), .008); FF.append((s, e))
FL_ = _em("fli"); FL_.parent = FI; A(FL_, lathe("fil", [(0, .10), (.03, .10), (.035, .06), (.12, .045), (.185, .012), (.185, -.01), (0, -.01)], mk("cll", "#f4e2b8"), "noline", 40), .008); FL_.location = (.02, .0, .222); FL_.rotation_euler = (0, .16, 0)
K = Ketch("kb", mirror=False, steth=True); CUR = Curtain("cu", 5.2, 4.2, .95, -.03); GSM = [Tube(f"gs{i}", 34, .030, T.flat("ha_smell%d" % i, ("#a8e04a", "#7ac83a", "#c8f07a")[i], 1.0), .008, 10) for i in range(3)]; SPG = glow("spg", (0, .80, .72), 1.0, "#fff0b8", .55); SPF = glow("spf", (0, .15, .004), .85, "#fff0b8", .55, True); S1 = stars(5, "fs"); PF = puffs("pf", 5, "#ffe6c0")
GK = Go([(0, .20), (.39, .02)], 1016, 1030, .2, .25)
KS = [(906, (0, -1.98, .93), (0, .2, .80), 45), (924, (.06, -1.88, .95), (.05, .2, .82), 45), (944, (.07, -1.92, .94), (.05, .2, .80), 45), (966, (-.04, -1.80, .92), (0, .2, .78), 46), (992, (-.06, -1.90, .86), (0, .2, .66), 46), (1008, (-.02, -1.95, .92), (.04, .2, .74), 46), (1026, (.02, -2.75, 1.14), (.03, .8, .84), 47), (1044, (0, -3.05, 1.24), (.0, 1.2, .82), 47), (1062, (.0, -3.0, 1.22), (.0, 1.2, .82), 46), (1080, (.0, -2.45, 1.24), (-.02, 1.5, .84), 43)]
KICKS += [(STK + 9, .15), (FISH + 2, .5), (FAINT + 9, .7)]
def anim(f):
    C.ARM_L = .27; nopuff(PF); [show(q, 0) for q in S1]; k = ss((f - OPENC) / 15); CUR.set(k, f, .12); sp = 1 - ss((f - OPENC) / 8); show(SPG, 1.0 * sp); show(SPF, .85 * sp)
    # ---------------- bottle
    up = 0
    wh = ss((f - 912) / 7) * (1 - ss((f - 937) / 8)); me = ss((f - 957) / 7) * (1 - ss((f - 978) / 8)); sc_ = bump(f, STK + 1, 6); dn = ss((f - STK - 5) / 6) * (1 - ss((f - 1010) / 6)); cov = ss((f - SHAME) / 6) * (1 - ss((f - 1014) / 5)); trn = ss((f - 1028) / 7); zc = K.LEG
    aL = V((.335, -.07, zc + .10)).lerp(V((.27, -.40, zc + .50)), wh).lerp(V((.12, -.33, zc + .30)), me); aR = V((-.335, -.07, zc + .10)).lerp(V((-.42, -.08, zc + .22)), wh)
    aL = aL.lerp(V((.09, -.315, zc + .13)), cov); aR = aR.lerp(V((-.09, -.315, zc + .13)), cov)
    ex = pick(f, "smug", (912, "ip_sly"), (934, "dl_wink"), (946, "bs_huh"), (957, "dl_joy"), (980, "smile"), (STK + 1, "shock"), (SHAME, "nervous"), (1022, "bs_huh"), (1036, "skeptical"), (FISH, "shock"), (SMELL + 2, "ck_strain"), (FAINT, "ck_dizzy"), (FAINT + 8, "rm_dead"))
    if f < 1031: d = GK.dist(f); p = GK.pos(d); mv = min(ss((f - 1016) / 3), 1 - ss((f - 1027) / 3)); K.walk(f, p.x, p.y, 0, d, mv, st=.16, ex=ex, tilt=-.10 * wh + .04 * math.sin(f * .13), nod=.10 * wh + .16 * dn, aL=tuple(aL), aR=tuple(aR), sq=1 + .07 * bump(f, STK + 1, 5) - .03 * bump(f, 959, 5), turn=-16 * wh + 0, look=0)
    else:
        u = clamp((f - FAINT) / 9); e_ = u * u; an = -1.5 * e_ + (.13 * bump(f, FAINT + 12, 3.5)); wob = .10 * math.sin((f - SMELL) * .6) * ss((f - SMELL - 1) / 4) * (1 - u); w2 = ss((f - 1031) / 6) * (1 - ss((f - FISH + 1) / 4)); al = (.335, -.07, zc + .10); ar = (-.335, -.07, zc + .10)
        pin = ss((f - SMELL - 2) / 4) * (1 - u); al = tuple(V(al).lerp(V((.16, -.34, zc + .28)), pin)); al = tuple(V(al).lerp(V((.40, -.06, zc + .52)), u)); ar = tuple(V(ar).lerp(V((-.42, -.06, zc + .46)), max(u, bump(f, FISH + 3, 8))))
        K.pose(f, .39 + .16 * e_, .02, -28 * w2 * 0, ex, z=.245 * e_, ry=an, tilt=wob, turn=100 * w2, aL=al, aR=ar, legs=((.10, -.02 * u, .03 * u), (-.10, .02, .05 * u)), sq=1 + .08 * bump(f, FISH + 2, 5), nb=True)
        for i, o in enumerate(PF):
            v = (f - FAINT - 9 - i % 2) / 13
            if 0 < v < 1: o.location = (-.30 + .32 * (i - 1.2), -.20 - .12 * v, .05 + .12 * v); show(o, .12 * math.sin(math.pi * v ** .6))
    # sticker falls off
    base = V((0, -krad(.125) - .016, .125)); q = f - STK
    if q <= 0: K.st.location = base; K.st.rotation_euler = (.0, .5 * math.sin(f * 1.4) * bump(f, STK - 2, 7), 0)
    else: u = clamp(q / 13.); K.st.parent = None; K.st.location = (.11 * math.sin(u * 7) * u, .2 + base.y - .05 - .10 * u, lerp(K.LEG + .125, .016, u ** 1.3)); K.st.rotation_euler = (-math.pi / 2 * ss((u - .3) / .7), .7 * math.sin(u * 7) * (1 - u), .5 * u)
    if q <= 0: K.st.parent = K.b
    # ---------------- cook
    st_ = f * .16; nx, ny = SX_ + .02, SY_ + .55; lk = ss((f - FISH - 2) / 5); tip = V((SX_ + .12 * math.cos(st_), SY_ + .08 * math.sin(st_), .64)); top = V((SX_ + .10 + .05 * math.cos(st_), SY_ + .20 + .03 * math.sin(st_), .96)); CK.at(nx, ny, 10 + 14 * lk); LAD.location = top; LAD.rotation_euler = (top - tip).to_track_quat("Z", "Y").to_euler()
    CK.pose(f, pick(f, "smile", (FISH + 2, "shock"), (FISH + 14, "laugh")), armR=top + V((-.01, -.01, .02)), armL=V((nx + .27, ny - .10, .62)), head_nod=.12 * (1 - lk), head_yaw=.2 * lk, head_tilt=.05 * math.sin(f * .1), look=0)
    for i, o in enumerate(STE): v = ((f + i * 11) % 44) / 44; o.location = (SX_ - .05 + .10 * math.sin(v * 6 + i), SY_ - .05, 0.72 + .34 * v); show(o, .075 * math.sin(math.pi * v) ** .7)
    # ---------------- fish pops out of its jar
    pk = .30 * bump(f, 1042, 5) ; u = f - FISH; r_ = pk if u < -2 else spring((u + 2) / 13., 9., 4.5) * 1.0; z = JZ + .56 - .34 + .40 * r_ + .008 * math.sin(f * .3); FI.location = (JX, JY - .02, z); FI.rotation_euler = (0, .07 * math.sin(f * .23), .12 * math.sin(f * .15) * (u > 6)); FI.scale = (1, 1, 1 + .10 * bump(f, FISH + 1, 4)); JAR.rotation_euler = (0, .05 * math.sin(f * 1.6) * bump(f, FISH - 6, 9), 0)
    lx = key(f, (FISH + 4, -.018), (FISH + 8, .024), (FISH + 14, .024), (FISH + 19, 0)); bl = 1 if FISH + 9 <= f <= FISH + 11 else 0
    for p, h, lp in FE: p.location = (lx, -.046, -.004); h.location = (lx + .010, -.060, .012); lp.rotation_euler = (lerp(-.95, .55, max(bl, .30 * (u > 12))), 0, 0)
    for s, e in FF: e.rotation_euler = (0, s * (.35 + .35 * math.sin(f * .7)), 0)
    burst(S1, f, FISH + 1, (JX, JY - .30, JZ + .92), .26, .46, .06, 13)
    # ---------------- wave of smell
    for i, t in enumerate(GSM):
        h0 = clamp((f - SMELL - i * 2) / 9); t0 = clamp((f - FAINT - i * 1.5) / 9)
        if h0 <= .05 or t0 >= .95: t.set([(0, 0, 0)] * 34, False); continue
        a, b = V((JX + .24 + .15 * i, JY - .24, JZ + .56 + .05 * i)), V((.10 + .15 * i, -.16, 1.17 + .06 * i)); t.set([a.lerp(b, lerp(t0, h0, j / 33)) + V((.055 * math.sin(lerp(t0, h0, j / 33) * 15 - f * .45 + i * .5), 0, .30 * math.sin(math.pi * lerp(t0, h0, j / 33)))) for j in range(34)])
    camk(f, KS, 9 if f < 1024 else 13, V((0, .1, .8)) if f < 1026 else V((.1, 1.2, .9)) if f < 1066 else V((JX, JY, 1.1)))
run2(anim)
