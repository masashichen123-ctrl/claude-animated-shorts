# Three kitchens side by side. 874-1134: "Good luck fitting that on the counter! That took another 20 years. Now it heats your lunch in two minutes, and the middle is still frozen. So who do we thank?"
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl
LAND, CRACK, FLIP, YEARS, DING, STILL, FROZE, WHO = 900, 908, 930, 960, 1000, 1064, 1077, 1105
YB = 1.6; XB, XC = 3.4, 6.8; D1, D2X = 1.7, 5.1; CZ = .62
ROOM = {}
class Part:
    """remembers which objects belong to a room so that rooms out of sight can be left out"""
    def __init__(s, k): s.k = k
    def __enter__(s): s.b = set(bpy.data.objects)
    def __exit__(s, *a): ROOM.setdefault(s.k, []).extend(o for o in bpy.data.objects if o not in s.b)
def grid(n, bg, seam, k=4, alt=None): return T.toon("kt_" + n, "#ffffff", tex=tex("mw_" + n, (512, 512), lambda d, S: (d.rectangle((0, 0, *S), fill=seam), [d.rounded_rectangle((i * S[0] / k + 3, j * S[1] / k + 3, (i + 1) * S[0] / k - 3, (j + 1) * S[1] / k - 3), 6, fill=(alt if alt and (i + j) % 2 else bg)) for i in range(k) for j in range(k)])), shadow=SH)
def wall(n, x0, x1, holes, mat, uv=1.5):
    """back wall with one window hole (x0, x1, z0, z1)"""
    a, b, c, d = holes; o = lattice(n, ((x0, a), (b, x1)), ((0, c), (d, 6.4)), YB, YB + .16, mat); T.uv_box(o, uv)
    lattice(n + "f", ((a - .09, a + .03), ((a + b) / 2 - .025, (a + b) / 2 + .025), (b - .03, b + .09)), ((c - .09, c + .03), ((c + d) / 2 - .025, (c + d) / 2 + .025), (d - .03, d + .09)), YB - .07, YB + .10, trim_mat("#fff3d8")); T.box(n + "s", (b - a + .34, .24, .06), ((a + b) / 2, YB - .09, c - .12), trim_mat("#fff3d8"))
def view(n, x, z, fn, w=3.6, h=2.8): picture(n, tex("mw_" + n, (900, 700), fn), w, h, (x, 3.4, z))
def sky(d, S, a, b, hills, sun=None):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(p, q, y / h)) for p, q in zip(a, b))) for y in range(h)]
    if sun: d.ellipse((w * sun[0] - 55, h * sun[1] - 55, w * sun[0] + 55, h * sun[1] + 55), fill=sun[2])
    [d.ellipse(((c - r) * w, h * t, (c + r) * w, h * (t + 1)), fill=col) for c, r, t, col in hills]
def counter(n, x0, x1, body, front, top, k, y0=.24, y1=.92, h=CZ):
    w = x1 - x0; cx = (x0 + x1) / 2; box(n + "b", w - .02, y1 - y0 - .06, h - .16, (cx, (y0 + y1) / 2 + .02, .08 + (h - .16) / 2), body, .012, c=W); box(n + "p", w - .10, y1 - y0 - .16, .09, (cx, (y0 + y1) / 2 + .03, .045), DARK, .005, c=W); T.box(n + "t", (w + .04, y1 - y0 + .05, .075), (cx, (y0 + y1) / 2, h - .037), top)
    q = w / k
    for i in range(k): X = x0 + q * (i + .5); box(f"{n}d{i}", q - .05, .04, h - .25, (X, y0 + .035, .32 - .02), front, .012, c=W); _hull(rod(f"{n}h{i}", V((X - .07, y0 - .02, h - .22)), V((X + .07, y0 - .02, h - .22)), .012, GLD, c="noline"), .005, taper=0)
def cupboard(n, x, z, w, h, body, front, k=2):
    box(n + "b", w, .30, h, (x, YB - .16, z), body, .012, c=W)
    for i in range(k): q = w / k; X = x - w / 2 + q * (i + .5); box(f"{n}d{i}", q - .05, .04, h - .06, (X, YB - .325, z), front, .012, c=W); _hull(T.ell(f"{n}k{i}", (.020,) * 3, (X + q * .30 * (1 if i % 2 == 0 else -1), YB - .365, z - h * .30), GLD, c="noline", seg=12, rings=8), .004, taper=0)
def lathed(n, prof, m, p, ol=.007, seg=32): o = lathe(n, prof, m, "noline", seg, smooth=True); o.location = p; _hull(o, ol, taper=0); return o
def jar(n, p, c, k=1.): return lathed(n, [(0, 0), (.052 * k, 0), (.060 * k, .02 * k), (.058 * k, .11 * k), (.040 * k, .135 * k), (.046 * k, .15 * k), (.046 * k, .175 * k), (0, .18 * k)], sf("jar" + c[1:], c, gloss=.4), p)
def pendant(n, x, y, z, c): e = _em(n); e.location = (x, y, z); A(e, rod(n + "r", V((0, 0, .12)), V((0, 0, 4)), .010, INKT, c="noline"), 0); A(e, lathe(n + "s", [(.04, .16), (.12, .14), (.20, .05), (.22, 0), (.21, 0), (.03, .13)], sf("pd" + c[1:], c, gloss=.3), "noline", 36), .009); q = T.ell(n + "g", (.075, .075, .055), (0, 0, .02), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=18, rings=10); q.parent = e
def plant(n, p, c="#ff7a5c"):
    e = _em(n); e.location = p; A(e, lathe(n + "p", [(0, 0), (.055, 0), (.075, .11), (.080, .11), (.080, .13), (0, .13)], sf("pot" + c[1:], c), "noline", 28), .006)
    for i in range(7): a = math.tau * i / 7; q = T.ell(f"{n}l{i}", (.030, .014, .095), (.050 * math.cos(a), .050 * math.sin(a), .20 + .015 * (i % 2)), COL_G, c="noline", seg=14, rings=10); q.rotation_euler = (-.55 * math.sin(a), .55 * math.cos(a), 0); A(e, q, .005)
# ---------------- 1947: mint and red
with Part("A"):
    T.uv_box(T.box("flA", (6.7, 8.2, .1), (-1.65, -2.4, -.05), grid("floorA", "#fff1d6", "#c8b8a0", 4, "#e2604a"), c="noline"), 1.6); wall("wA", -5, D1, (-.62, .62, 1.72, 2.72), T.toon("kt_wA", "#ffffff", tex=P.planks("mw_kwA", "#7fd0a8", "#4a9a86", 5, knots=False, nails=False, grain=.15, size=512), shadow=SH)); view("vA", 0, 2.2, lambda d, S: sky(d, S, (120, 200, 255), (225, 245, 255), ((.2, .5, .62, "#7cc85a"), (.8, .55, .68, "#5bb04a")), (.75, .28, "#fff0a0")))
    T.uv_box(T.box("tlA", (6.7, .04, .98), (-1.65, YB - .01, .49), grid("tileA", "#fff6e6", "#a8c8b8", 4)), .8); T.box("rlA", (6.7, .11, .08), (-1.65, YB - .02, 1.02), T.toon("kt_red", "#e2433a", shadow=SH)); T.box("cnA", (6.7, .26, .18), (-1.65, YB - .06, 3.6), trim_mat("#fff3d8"))
    for s in (-1, 1):          # checked curtains
        o = drape(f"cuA{s}", *sorted((s * .84, s * .50)), YB - .16, 1.66, 2.84, 2, .03, sf("curA", "#ff5a48"), False)
    T.box("cuR", (1.9, .05, .05), (0, YB - .16, 2.90), GOLDW)
    FR = _em("fridge"); FR.location = (-1.58, 1.15, 0); A(FR, box("fra", .74, .66, 1.62, (0, 0, .84), sf("fridge", "#fff3d2", gloss=.4), .12), .012); A(FR, box("frb", .62, .04, 1.00, (0, -.33, 1.00), sf("fridged", "#ffe6ae", gloss=.4), .06), .006); A(FR, box("frc", .62, .04, .30, (0, -.33, .28), sf("fridged", "#ffe6ae", gloss=.4), .05), .006); A(FR, rod("frh", V((.22, -.40, .86)), V((.22, -.40, 1.16)), .018, STEEL2, c="noline"), .005)
    cupboard("cbA", 1.22, 2.25, .76, .74, sf("cabA", "#ffd76a"), sf("cabAf", "#ffc23a")); cupboard("cbA2", -1.32, 2.55, .76, .60, sf("cabA", "#ffd76a"), sf("cabAf", "#ffc23a")); box("stA", .72, .60, .74, (1.34, 1.24, .39), sf("stove", "#ff8a5c"), .03, c=W); box("stAd", .50, .04, .36, (1.34, .93, .34), DARK, .02, c=W); [_hull(_cyl(f"stk{i}", .032, .03, (1.12 + .147 * i, .925, .66), GLD, (math.pi / 2, 0, 0)), .004, taper=0) for i in range(4)]; lathed("kettle", [(0, 0), (.13, 0), (.15, .05), (.12, .13), (.05, .17), (0, .175)], sf("ket", "#4f8fe0", gloss=.5), (1.30, 1.22, .765)); pendant("pdA", -.90, .1, 2.86, "#e2433a")
# ---------------- 1967: orange, yellow, turquoise
with Part("B"):
    def flower(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#ff9a3c")
        for x, y, r, c, m in ((.25, .25, .19, "#ffd23f", "#ff5a4a"), (.75, .75, .19, "#ffd23f", "#ff5a4a"), (.75, .25, .11, "#ff6f4a", "#fff0b0"), (.25, .75, .11, "#ff6f4a", "#fff0b0")): [d.ellipse(((x + .62 * r * math.cos(a)) * w - r * w * .42, (y + .62 * r * math.sin(a)) * h - r * h * .42, (x + .62 * r * math.cos(a)) * w + r * w * .42, (y + .62 * r * math.sin(a)) * h + r * h * .42), fill=c) for a in [math.tau * i / 6 for i in range(6)]]; d.ellipse(((x - r * .32) * w, (y - r * .32) * h, (x + r * .32) * w, (y + r * .32) * h), fill=m)
    T.uv_box(T.box("flB", (D2X - D1, 8.2, .1), (XB, -2.4, -.05), grid("floorB", "#ffd98a", "#a86a3a", 4, "#b5653a"), c="noline"), 1.6); wall("wB", D1, D2X, (XB - .62, XB + .62, 1.78, 2.70), T.toon("kt_wB", "#ffffff", tex=tex("mw_flowerw", (512, 512), flower), shadow=SH), .95); view("vB", XB, 2.2, lambda d, S: sky(d, S, (255, 150, 90), (255, 225, 140), ((.25, .45, .66, "#c9566a"), (.85, .5, .72, "#8a4a86")), (.5, .42, "#fff2b0")))
    T.uv_box(T.box("tlB", (D2X - D1, .04, .98), (XB, YB - .01, .49), grid("tileB", "#35b9b0", "#1f7f86", 4)), .8); T.box("rlB", (D2X - D1, .11, .08), (XB, YB - .02, 1.02), trim_mat("#fff0c0")); T.box("cnB", (D2X - D1, .26, .18), (XB, YB - .06, 3.6), trim_mat("#fff0c0")); TQ = sf("cabB", "#1fa79f"); TQF = sf("cabBf", "#37cbbd")
    counter("ctB", 2.55, 4.25, TQ, TQF, T.toon("kt_topB", "#fff0cc", shadow=SH), 4); cupboard("cbB1", 2.30, 2.40, .70, .66, TQ, TQF); cupboard("cbB2", 4.52, 2.40, .70, .66, TQ, TQF); [jar(f"jB{i}", (2.66 + .15 * i, .72, CZ), c, .9 - .12 * i) for i, c in enumerate(("#ff5a4a", "#ffd23f"))]; pendant("pdB1", XB - .78, .1, 2.80, "#ff5f93"); pendant("pdB2", XB + .78, .1, 2.80, "#8a5be0"); plant("plB", (4.14, .74, CZ), "#8a5be0")
    lathed("stoolB", [(0, 0), (.16, 0), (.16, .02), (.035, .05), (.035, .44), (.17, .47), (.18, .52), (.15, .54), (0, .54)], sf("stoolB", "#ff5a4a", gloss=.3), (4.72, .55, 0), .009)
# ---------------- today: blue and lilac
with Part("C"):
    T.uv_box(T.box("flC", (6.0, 8.2, .1), (D2X + 3.0, -2.4, -.05), T.toon("kt_flC", "#ffffff", tex=P.planks("mw_kflC", "#d99a62", "#8a5638", 6, vertical=False, knots=False, nails=False, size=512), shadow=SH), c="noline"), 1.7); wall("wC", D2X, 11.0, (6.62, 7.86, 1.76, 2.72), T.toon("kt_wC", "#ffffff", tex=tex("mw_kwC", (512, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#5a7fe8"), [d.rectangle((i * 128, 0, i * 128 + 64, 512), fill="#6a8ff2") for i in range(4)])), shadow=SH)); view("vC", 7.3, 2.2, lambda d, S: (sky(d, S, (70, 120, 235), (170, 225, 255), (), None), [d.ellipse((x, y, x + 190, y + 66), fill="#ffffff") for x, y in ((120, 160), (480, 90), (560, 260))], [d.rectangle((x, h, x + 120, 700), fill=c) for x, h, c in ((40, 420, "#8a78d8"), (190, 340, "#6f62c4"), (330, 460, "#9a88e6"), (470, 380, "#7a6ad0"), (610, 440, "#8a78d8"), (750, 330, "#6f62c4"))]))
    T.uv_box(T.box("tlC", (6.0, .04, .98), (D2X + 3.0, YB - .01, .49), grid("tileC", "#d8c8ff", "#9a86d8", 3)), .9); T.box("rlC", (6.0, .11, .08), (D2X + 3.0, YB - .02, 1.02), trim_mat("#ffffff")); T.box("cnC", (6.0, .26, .18), (D2X + 3.0, YB - .06, 3.6), trim_mat("#ffffff")); CB_ = sf("cabC", "#f2efff", gloss=.2); CF = sf("cabCf", "#ffffff", gloss=.3)
    counter("ctC", 5.62, 8.70, sf("cabCb", "#ff7f7a"), sf("cabCd", "#ff9a90"), T.toon("kt_topC", "#fff4e2", shadow=SH), 6); cupboard("cbC1", 5.86, 2.42, .84, .70, CB_, CF); cupboard("cbC2", 8.42, 2.42, .80, .70, CB_, CF); pendant("pdC1", 6.35, .15, 2.70, "#ffc92e"); pendant("pdC2", 7.45, .15, 2.70, "#ffc92e"); plant("plC", (7.86, .72, CZ), "#5a48b8"); [jar(f"jC{i}", (5.72 + .0 * i, .72 - .17 * i, CZ), c, 1. - .15 * i) for i, c in enumerate(("#35c46a", "#ffc92e"))]
    BW = lathed("bowlC", [(0, 0), (.06, 0), (.13, .08), (.122, .08), (.055, .015), (0, .015)], sf("bowlC", "#4f6fe0", gloss=.4), (7.50, .72, CZ)); [_hull(T.ell(f"lem{i}", (.050, .042, .042), (7.50 + .055 * math.cos(i * 2.1), .72 + .05 * math.sin(i * 2.1), CZ + .085), sf("lemon", "#ffd92e", gloss=.3), c="noline", seg=16, rings=10), .005, taper=0) for i in range(3)]
# ---------------- walls between the rooms, with the calendar on the first one
with Part("D1"):
    T.box("dv1", (.16, 2.50, 6.4), (D1, .36, 3.2), T.toon("kt_dv", "#ffe0a0", shadow=SH)); T.box("dvp1", (.26, .14, 6.4), (D1, -.92, 3.2), T.toon("kt_dvp", "#7a4fc0", shadow=SH))
    CAL = _em("cal"); CAL.location = (D1, -1.03, 1.30); A(CAL, box("cala", .74, .05, .80, (0, .0, -.02), sf("calw", "#b8673a"), .02), .010); A(CAL, box("calb", .70, .07, .15, (0, -.005, .33), RED, .015), .006); [A(CAL, torus(f"calr{i}", .035, .010, (x, -.045, .30), (0, math.pi / 2, 0), STEEL2, c="noline", seg=20, rs=8), .004) for i, x in enumerate((-.2, .2))]
    YR = (1947, 1951, 1955, 1959, 1963, 1967); PG = []
    for i, yv in enumerate(YR):
        e = _em(f"pg{i}"); e.parent = CAL; e.location = (0, -.040, .255); q = picture(f"pgp{i}", tex(f"mw_y{yv}", (640, 540), lambda d, S, yv=yv: (d.rectangle((0, 0, *S), fill="#fffaf0"), word(d, S, str(yv), "#e2332f" if yv in (1947, 1967) else "#3a2f7c", .46, .02), [d.rounded_rectangle((60 + 92 * k, 452, 120 + 92 * k, 492), 8, fill="#e6dcf2") for k in range(6)])), .66, .56, (0, 0, -.285), e, d=.006); PG.append(e)
with Part("D2"):
    T.box("dv2", (.16, 2.50, 6.4), (D2X, .36, 3.2), T.toon("kt_dv2", "#ff8f6a", shadow=SH)); T.box("dvp2", (.26, .14, 6.4), (D2X, -.92, 3.2), T.toon("kt_dvp2", "#2f9f8f", shadow=SH)); CL = _em("clock"); CL.location = (D2X, -1.02, 1.45); A(CL, _cyl("cka", .27, .07, (0, 0, 0), RED, (math.pi / 2, 0, 0)), .010); q = _cyl("ckb", .225, .08, (0, -.004, 0), WHT, (math.pi / 2, 0, 0)); q.parent = CL
    for i in range(12): a = math.tau * i / 12; q = box(f"ckt{i}", .014, .008, .040, (.185 * math.sin(a), -.050, .185 * math.cos(a)), INKT); q.rotation_euler = (0, a, 0); q.parent = CL
    HD = []
    for i, (L, wd) in enumerate(((.11, .022), (.165, .016))): e = _em(f"ckh{i}"); e.parent = CL; e.location = (0, -.058 - .010 * i, 0); q = box(f"ckhb{i}", wd, .008, L, (0, 0, L / 2 - .01), INKT if i == 0 else RED); q.parent = e; HD.append(e)
finish_uv()
# ---------------- cast and props
with Part("A"):
    TPM = T.toon("kt_topA", "#ff6a55", shadow=SH); CBA = sf("cabAb", "#fff0c4"); CBF = sf("cabAd", "#ffd76a"); HALF = []; CL_ = .86; CY0, CY1 = .14, .96
    for s in (-1, 1):          # the counter: two halves that can fold inwards
        e = _em(f"half{s}"); e.location = (s * CL_, 0, 0); w = CL_ - .004; A(e, box(f"hfb{s}", w - .03, CY1 - CY0 - .08, CZ - .10, (-s * w / 2, (CY0 + CY1) / 2, (CZ - .10) / 2 + .02), CBA, .012), .009); A(e, box(f"hft{s}", w, CY1 - CY0 + .06, .08, (-s * w / 2, (CY0 + CY1) / 2, CZ - .04), sf("topA", "#ff6a55", gloss=.3), .006), .008)
        for i in range(2): X = -s * (.24 + .40 * i); A(e, box(f"hfd{s}{i}", .35, .04, .38, (X, CY0 + .035, .29), CBF, .012), .006); A(e, T.ell(f"hfk{s}{i}", (.020,) * 3, (X + .12 * s, CY0 + .005, .36), RED, c="noline", seg=12, rings=8), .004)
        HALF.append((s, e))
    OV = Oven(); HW = housewife(); PC = Percy(); PC.stain(0); show(PC.pk, 0); DU = Dust("da", 11); ST = stars(6, "sa"); ROPE = [T.mesh_obj(f"rp{i}", T.bm_cyl(1, 1, 10), sf("rope2", "#e0a050"), "noline") for i in range(5)]; [_hull(o, .5, taper=0) for o in ()]; HOOK = _em("hook"); A(HOOK, T.ell("hka", (.060,) * 3, (0, 0, 0), RED, c="noline", seg=18, rings=12), .008); A(HOOK, torus("hkb", .050, .016, (0, 0, -.085), (math.pi / 2, 0, 0), STEEL2, c="noline", seg=24, rs=8), .006)
    AP = [T.ell(f"ap{i}", (.052, .052, .048), (0, 0, 0), sf("apple", "#ff3f3a", gloss=.4), c="noline", seg=18, rings=12) for i in range(3)]; [_hull(o, .006, taper=0) for o in AP]; JR = [jar("jA0", (0, 0, 0), "#4f8fe0", 1.), jar("jA1", (0, 0, 0), "#35b56a", .85)]
    CH = []
    for i in range(7): r = random.Random(i); bm = bmesh.new(); q = [(r.uniform(.03, .06) * math.cos(a), r.uniform(.03, .06) * math.sin(a)) for a in (0, 1.4, 2.7, 4.2)]; a = [bm.verts.new((x, -.012, z)) for x, z in q]; b = [bm.verts.new((x, .012, z)) for x, z in q]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[k], b[k], b[(k + 1) % 4], a[(k + 1) % 4])) for k in range(4)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"ch{i}", bm, (sf("topA", "#ff6a55", gloss=.3), CBA)[i % 2], "noline", smooth=False); _hull(o, .005, taper=0); CH.append(o)
with Part("B"): MB = Micro("mb", sf("mborange", "#ff7a2e", gloss=.4), sf("mbf", "#fff0cc", gloss=.3), .62, .42, .37); MB.root.location = (XB, .56, CZ + .004); LA = lady60(); PO_ = Percy("po", "#c9c4d8", 9); PO_.stain(0); show(PO_.pk, 0); SB = stars(7, "sb")
with Part("C"):
    MX, MY = 6.36, .56; MC = Micro("mc", sf("mcw", "#ffffff", gloss=.4), sf("mcf", "#dfe6ff", gloss=.4), .74, .46, .45, knob="digits"); MC.root.location = (MX, MY, CZ + .004); ET = eater()
    # the lunch: a plate with a golden bake, peas, and an icy heart
    PLT = _em("plate"); A(PLT, lathe("pla", [(0, 0), (.10, 0), (.160, .022), (.156, .030), (.095, .012), (0, .010)], sf("plate2", "#6f8cff", gloss=.4), "noline", 40, smooth=True), .006); A(PLT, box("lsa", .150, .115, .045, (-.022, 0, .034), sf("lasg", "#ffa63a", gloss=.3), .012), .005); A(PLT, box("lsb", .154, .119, .014, (-.022, 0, .060), sf("lasgt", "#ffd84a", gloss=.4), .006), .004); [A(PLT, T.ell(f"pea{i}", (.013,) * 3, (.085 + .016 * math.cos(i * 2.2), .040 * math.sin(i * 1.3), .026 + .010 * (i % 2)), COL_G, c="noline", seg=12, rings=8), .003) for i in range(8)]
    ICM = soft("mw_ice", "#a8ecff", shade=(.70, .80, 1.0), lo=0., hi=1.2, gloss=.7); ICE = _em("ice"); A(ICE, box("ica", .085, .085, .085, (0, 0, 0), ICM, .014), .006); [setattr(q := box(f"icl{i}", .008, .004, .030, (x, -.0445, z), T.flat("mw_icl", "#ffffff")), "parent", ICE) for i, (x, z) in enumerate(((-.020, .014), (-.006, .020)))]
    FK = _em("fork"); A(FK, rod("fka", V((0, 0, -.02)), V((0, 0, .15)), .0075, STEEL2, c="noline"), .004); A(FK, box("fkb", .040, .012, .022, (0, 0, -.028), STEEL2, .004), .004); [A(FK, rod(f"fkt{i}", V((x, 0, -.030)), V((x, 0, -.075)), .0045, STEEL2, c="noline"), .003) for i, x in enumerate((-.015, 0, .015))]; BT = _em("bite"); A(BT, box("bta", .045, .040, .034, (0, 0, 0), sf("lasg", "#ffa63a", gloss=.3), .008), .004)
    SC = stars(6, "sc", "#c8f4ff"); STM_ = [T.ell(f"stm{i}", (.026, .022, .034), (0, 0, 0), T.flat("mw_steam", "#ffffff", 1., .75), c="noline", seg=14, rings=10) for i in range(6)]; [setattr(o, "visible_shadow", False) for o in STM_]
    FRO = _em("frost"); FRO.parent = ET.ch.head
    for i in range(9):          # icicles round the chin, snow on the hair
        a = -1.0 + 2.0 * i / 8; L = (.075, .11, .085)[i % 3] * (1 - .25 * abs(a)); x, y, z = RX * .80 * math.sin(a), -RY * .80 * math.cos(a) * .9, -RZ * (.66 - .30 * a * a); o = lathe(f"icy{i}", [(0, -L), (.006, -L * .8), (.016, -L * .25), (.019, 0), (.012, .012), (0, .014)], ICM, "noline", 14, smooth=True); o.location = (x, y, z); A(FRO, o, .005)
    [A(FRO, T.ell(f"sno{i}", (r, r * .9, r * .62), p, T.toon("kt_snow", "#f2fbff", shadow=SH), c="noline", seg=20, rings=12), .007) for i, (r, p) in enumerate(((.100, (0, -.03, RZ * 1.06)), (.080, (.105, -.02, RZ * .96)), (.080, (-.105, -.02, RZ * .96)), (.055, (.175, -.01, RZ * .78)), (.055, (-.175, -.01, RZ * .78))))]
    BAR = Choco("bar", w=.135, h=.285, arms=True); GLB = glow("glb", (0, 0, 0), .20, "#fff2b8", .5)
# ---------------- camera
MCX = MX + MC.cx; BZ = CZ + .062; BH = .285; BY = MY - .01
def fin():
    """last picture: the bar stands where it stands on the first frame of the film"""
    d = .86; H = 2 * d * math.tan(D2(23)); Wd = H * 9 / 16; x = MCX + .030 * Wd; z = BZ + BH * .5 + .095 * H; return (x, BY - d, z + .02), (x, BY, z)
FP, FL_ = fin()
KY = [(873, (-.04, -5.0, 1.40), (.0, .3, 1.24), 50), (900, (.02, -4.85, 1.32), (.0, .3, 1.14), 50), (920, (.10, -4.75, 1.28), (.06, .2, 1.08), 50), (943, (1.68, -4.10, 1.26), (1.70, 0, 1.18), 48), (958, (3.34, -4.05, 1.24), (3.40, 0, 1.06), 49), (974, (3.50, -3.95, 1.24), (3.56, 0, 1.04), 49), (994, (6.52, -3.25, 1.20), (6.66, 0, 1.00), 47), (1012, (6.72, -2.85, 1.18), (6.76, 0, .98), 46), (1034, (6.92, -2.35, 1.12), (6.96, 0, .97), 46), (1064, (6.98, -2.05, 1.06), (7.00, 0, .98), 46), (1088, (6.99, -2.15, 1.08), (7.00, 0, .98), 46), (1106, (6.62, -1.75, 1.05), (6.56, .3, .92), 46), (1121, (FP[0] + .02, FP[1] - .10, FP[2] + .02), (FL_[0], FL_[1], FL_[2]), 46), (1135, FP, FL_, 46)]
def thick(o, a, b, r): T.stick(o, V(a), V(b), r)
def anim(f):
    w = math.sin(f * .33); cx = campath(f, KY)[0]; vis = dict(A=cx < 3.4, B=.12 < cx < 6.62, C=cx > 2.9, D1=cx < 5.0, D2=cx > 1.4); [setattr(o, "hide_render", not v) for k, v in vis.items() for o in ROOM[k]]; [show(o, 0) for o in (*ST, *SB, *SC, *STM_, *CH, FRO, BT, FK, ICE)]
    # ---------------- 1947
    if vis["A"]:
        if f < CRACK: ang = 6 * ss((f - LAND) / 7) + .8 * math.sin(f * 1.9) * (f > LAND + 2); fall = 0
        else: q = f - CRACK; ang = 6 + 28 * ss((q + 1) / 5) + 3 * math.exp(-q / 5) * math.sin(q * .8); fall = 1
        for s, e in HALF: e.rotation_euler = (0, s * -D2(ang), 0); e.location.x = s * (CL_ + CZ * math.sin(D2(ang)) - CL_ * (1 - math.cos(D2(ang))) + .012)
        q = f - CRACK; hang = f < LAND; sw = .075 * math.sin((f - 874) * .21) * (1 - ss((f - 884) / 18)); z = CZ + .010 + .66 * (1 - ss((f - 868) / (LAND - 868))) if hang else .010 + CZ * math.cos(D2(ang)) - CL_ * math.sin(D2(ang)) + .46 * math.tan(D2(ang)); tilt = 0 if not fall else -.10 * ss(q / 5) + .05 * math.exp(-q / 6) * math.sin(q * .9)
        OV.root.location = (sw, .57, z); OV.b.rotation_euler = (0, tilt + sw * .35, 0); OV.glow(.55 + .1 * math.sin(f * .4) if not fall else .5 + .5 * abs(math.sin(f * .9)) * (q < 14), f); sq = 1 - .07 * bump(f, CRACK + 4, 4); OV.b.scale = (2 - sq, 2 - sq, sq); bpy.context.view_layer.update()
        M = OV.b.matrix_world; top = M @ V((0, 0, OV.H)); hk = V((top.x * .6, .57, max(top.z + .46, (CZ + OV.H + .44) if fall else 0))); HOOK.location = hk; sl = .10 * ss(q / 5) if fall else 0
        ends = [M @ V((sx * .44, sy, OV.H - .02)) for sx in (-1, 1) for sy in (-.22,)]; thick(ROPE[0], hk + V((0, 0, .03)), hk + V((0, 0, 4.5)), .020)
        for i, p in enumerate(ends): a = hk + V((0, 0, -.12)); mid = (a + p) / 2 + V(((-1, 1)[i] * sl, 0, -sl)); thick(ROPE[1 + 2 * i], a, mid, .017); thick(ROPE[2 + 2 * i], mid, p, .017)
        # things on the counter
        for i, (o, (hs, px, py)) in enumerate(zip([*AP, *JR], ((1, .13, .30), (1, .22, .42), (1, .11, .50), (-1, .12, .36), (-1, .23, .52)))):
            e = HALF[0 if hs < 0 else 1][1]; bpy.context.view_layer.update(); base = e.matrix_world @ V((-hs * px, py, CZ + (.047 if i < 3 else .002)))
            if f <= CRACK: o.location = base; o.rotation_euler = (0, e.rotation_euler.y, 0)
            else:
                b0 = V((hs * (CL_ - px), py, CZ + .05)); t = q; end = V(((.62, -.42, .048), (1.16, -.62, .048), (.36, -.55, .048), (-.50, -.50, .056), (-.18, -.62, .050))[i]); u = min(1, t / 17); p = b0.lerp(end, u); p.z += 4 * (.55 + .12 * (i % 2)) * u * (1 - u); v = (t - 17) / 8; p.z += .09 * 4 * v * (1 - v) if 0 < v < 1 else 0; roll = min(1, t / 25)
                if i >= 3 : ro = (u * (math.tau + math.pi / 2), 0, .5 * i); p.z += 0
                else: ro = (t * .3 * (1 - roll * .5), roll * 4, 0)
                o.location = p; o.rotation_euler = ro
        if fall:
            DU.set(f, CRACK, (0, .45, .03), .55, 1.25, 26, .75); burst(ST, f, CRACK - 1, (0, .02, .62), .42, .85, .085, 14)
            for i, o in enumerate(CH):
                t = q; a = math.pi * (.10 + .80 * i / 6); v = .045 + .012 * (i % 3); zz = .60 + (.080 + .012 * (i % 2)) * t - .0052 * t * t; o.location = (math.cos(a) * v * t, .02 - .012 * t, max(.02, zz)); o.rotation_euler = (t * .3, t * .4 + i, 0) if zz > .02 else (math.pi / 2, 0, i); show(o, 1 if 0 < t < 60 else 0)
        else: DU.set(f, 0, (0, 0, 0))
        hop = .16 * max(0, 1 - ((q - 4) / 4) ** 2) * fall; X = -.90; HW.at(X, -.30, lerp(34, 14, ss(q / 8)) if fall else 34, hop); sc_ = ss((q + 1) / 3); r_ = ss((q - 18) / 8); a1 = W3(HW, (.24, -.30, 1.02 + .03 * w)); a2 = W3(HW, (-.27, -.16, .96 - .03 * w))
        c1, c2 = W3(HW, (.235, -.17, 1.06)), W3(HW, (-.235, -.17, 1.06)); HW.pose(f, pick(f, "tn_awe", (888, "worried"), (LAND, "nervous"), (CRACK - 1, "pt_scream"), (927, "tn_down")), armL=a1.lerp(c1, sc_), armR=a2.lerp(c2, sc_), head_nod=lerp(-.22, .06, ss((f - 880) / 20)) + .10 * r_, head_tilt=.05 * w, squash=1 + .06 * bump(f, CRACK + 2, 4) - .06 * bump(f, CRACK + 9, 3))
        PC.at(.92, -.30, lerp(-34, -12, ss(q / 8)) if fall else -34, hop * .8); be = math.sin(f * .55); d1 = W3(PC, (.26, -.22, .98 + .10 * be)); d2 = W3(PC, (-.25, -.24, .98 + .10 * be)); u1, u2 = W3(PC, (.31, -.12, 1.16)), W3(PC, (-.31, -.12, 1.16)); n1, n2 = W3(PC, (.20, -.10, .60)), W3(PC, (-.16, -.12, 1.38))
        PC.pose(f, pick(f, "happy", (890, "dl_joy"), (LAND + 1, "bs_huh"), (CRACK - 1, "pt_scream"), (924, "nervous")), armL=d1.lerp(u1, sc_).lerp(n1, r_), armR=d2.lerp(u2, sc_).lerp(W3(PC, (-.20, -.10, .60)), r_), head_nod=lerp(-.20, .04, ss((f - 880) / 20)), head_tilt=.05 * w, squash=1 + .06 * bump(f, CRACK + 2, 4) - .06 * bump(f, CRACK + 9, 3))
    # calendar: a page falls every 3 frames
    if vis["D1"]:
        for i, e in enumerate(PG):
            t0 = FLIP + 3 * i; u = (f - t0) / 3 if i < len(PG) - 1 else -1; show(e, 1 if (i == 0 or f >= t0 - 3) and u < 1 else 0); e.location.y = -.040 - .008 * (len(PG) - 1 - i) * 0 - (.008 if 0 <= u < 1 else 0); e.rotation_euler = (-(math.pi * .93) * ss(u) if 0 < u < 1 else 0, 0, 0)
        CAL.scale = (.80,) * 3; CAL.rotation_euler = (0, .02 * math.sin(f * .5), 0)
    if vis["D2"]: HD[1].rotation_euler = (0, f * .35, 0); HD[0].rotation_euler = (0, f * .03, 0)
    # ---------------- 1967
    if vis["B"]:
        MB.door(0); MB.lamp(.6 + .4 * ss((f - 952) / 6)); hop = .05 * abs(math.sin((f - 950) * .27)); LA.at(2.84, -.18, 22, hop); PO_.at(4.00, -.18, -24, hop * .5); td = ss((f - 950) / 8); MB.root.scale = (1, 1, 1 + .06 * bump(f, 960, 5)); mt = V((XB + .22, .40, CZ + .385 + .0))
        LA.pose(f, pick(f, "tn_awe", (956, "dl_joy")), armL=W3(LA, (.20, -.12, .62)).lerp(W3(LA, (.30, -.16, 1.10 + .05 * w)), td), armR=W3(LA, (-.20, -.12, .62)).lerp(W3(LA, (-.30, -.16, 1.10 - .05 * w)), td), head_tilt=.07 * w)
        PO_.pose(f, pick(f, "smile", (954, "happy")), armR=mt + V((0, 0, .030 + .035 * abs(math.sin(f * .35)))), armL=W3(PO_, (.20, -.10, .60)).lerp(W3(PO_, (.30, -.14, 1.06 + .04 * w)), td), head_tilt=-.05 * w, head_nod=.05)
        burst(SB, f, 955, (XB, .32, CZ + .50), .30, .62, .075, 20)
    # ---------------- today
    if vis["C"]:
        op = ss((f - DING + 1) / 7) * (1 - ss((f - 1028) / 12)) + ss((f - 1097) / 9) + .05 * math.exp(-max(0, f - 1106) / 4) * math.sin(max(0, f - 1106) * .8); MC.door(108 * op); k = 1 if f < DING else 1 - ss((f - 1014) / 8) + ss((f - 1096) / 4) * (1 if f > 1099 or f % 2 else .4); MC.lamp(min(1, max(0, k))); tt = f * .11; MC.tt.rotation_euler = (0, 0, tt); bpy.context.view_layer.update(); home = MC.tt.matrix_world.translation + V((0, 0, .009))
        sb = ss((f - 1013) / 10); X = lerp(6.98, 7.10, sb); sh = ss((f - FROZE) / 3) * (1 - .35 * ss((f - 1100) / 12)); X += .012 * math.sin(f * 2.4) * sh; hot = f >= DING; ET.at(X, -.12, lerp(-38, -4, sb) - 22 * ss((f - 1098) / 8))
        st = math.sin(math.pi * sb) ** .7 if 0 < sb < 1 else 0; legs = ((.085, 0, .05 * st * (sb < .5)), (-.085, 0, .05 * st * (sb >= .5)))
        hold_ = W3(ET, (.035, -.335, .700)); out1 = V((home.x, MY - .52, home.z + .03)); u1, u2 = ss((f - 1007) / 7), ss((f - 1013) / 9); p = home.lerp(out1, u1).lerp(hold_, u2) + V((0, 0, .05 * math.sin(math.pi * u2))); PLT.location = p; PLT.rotation_euler = (0, 0, tt if f < DING - 1 else lerp((DING * .11) % math.tau, .10 + (math.tau if (DING * .11) % math.tau > math.pi else 0), ss((f - DING) / 14)))
        # hands: door, plate, fork
        dl, dr = W3(ET, (.20, -.08, .58)), W3(ET, (-.20, -.08, .58)); gr = V((MX + .74 / 2 - .055, MY - .270, CZ + .125)); g0 = ss((f - 990) / 6); hr = dr.lerp(gr, g0); hl = dl
        pr, pl = p + V((-.135, -.05, .008)), p + V((.140, -.05, .008)); hold1 = ss((f - 1002) / 6); hr = hr.lerp(V((home.x + .13, MY - .10, home.z + .02)).lerp(p + V((.135, -.055, .010)), u1), hold1); hl = hl.lerp(p + V((.150, -.02, .010)), ss((f - 1010) / 6)); fr = ss((f - 1020) / 6)
        fk_rest = W3(ET, (-.29, -.33, .80)); dip = p + V((-.045, -.02, .185)); mouth = W3(ET, (-.105, -.325, .955)); up_ = W3(ET, (-.31, -.35, .93)); dip2 = dip + V((.022, 0, .010))
        fh = key(f, (1020, fk_rest), (1025, dip), (1028, dip + V((0, 0, -.012))), (1036, mouth), (1039, mouth), (1046, fk_rest), (1053, dip2), (1059, dip2 + V((0, 0, .006 * math.sin(f * 2.2)))), (STILL, up_), (1069, up_), (1074, mouth), (1080, mouth), (1088, up_), (1140, up_)); hr = hr.lerp(fh, fr)
        fa = key(f, (1018, V((-2.9, 0, 0))), (1025, V((-.18, 0, 0))), (1028, V((-.18, 0, 0))), (1035, V((-2.45, 0, 0))), (1040, V((-2.45, 0, 0))), (1046, V((-2.9, 0, 0))), (1053, V((-.18, 0, 0))), (1059, V((-.18, 0, 0))), (STILL, V((-3.0, 0, 0))), (1069, V((-3.0, 0, 0))), (1074, V((-2.45, 0, 0))), (1080, V((-2.45, 0, 0))), (1088, V((-3.0, 0, 0)))).x
        FM = Matrix.Rotation(ET.yaw, 3, "Z") @ Matrix.Rotation(fa, 3, "Y"); FK.rotation_euler = FM.to_euler()
        if f >= 1020: FK.location = hr + V((0, -.004, 0)) - FM @ V((0, 0, .050)); show(FK, fr)
        ex = pick(f, "bs_drool", (DING, "tn_awe"), (1004, "dl_joy"), (1026, "bs_want"), (1036, "bs_gape"), (1039, "bs_chewa"), (1053, "bs_huh"), (STILL - 1, "pt_huh"), (1069, "skeptical"), (1073, "bs_gape"), (FROZE - 1, "ck_strain"), (1102, "ck_awe"))
        if 1039 <= f < 1051: ex = "bs_chewa" if f % 8 < 4 else "happy"
        ET.pose(f, ex, armL=hl, armR=hr, legs=legs, nb=f > 1050, head_nod=.10 * ss((f - 1016) / 8) * (1 - ss((f - 1034) / 4)) + .12 * ss((f - 1050) / 5) * (1 - ss((f - 1066) / 5)) - .06 * sh, head_tilt=.06 * w * (1 - sh), lean=.05 * (1 - sb), squash=1 - .03 * sh + .012 * math.sin(f * 2.4) * sh)
        tip = FK.location + FM @ V((0, 0, -.066))
        if 1027 < f < 1038: BT.location = tip; show(BT, ss((f - 1027) / 2) * (1 - ss((f - 1035) / 3)))
        if f >= 1056:                         # the icy middle comes up on the fork
            rs = ss((f - 1056) / 7); ICE.location = tip + FM @ V((0, 0, -.024)); ICE.rotation_euler = (FM @ Matrix.Rotation(.25, 3, 'Z')).to_euler(); show(ICE, rs * 1.0)
        if f >= 1062: burst(SC, f, 1062, tip + V((-.03, 0, 0)), .07, .13, .040, 9)
        if f >= FROZE - 2: show(FRO, eo(min(1, (f - FROZE + 3) / 4), 2)); f >= FROZE and burst(SC, f, FROZE - 1, head(ET) + V((0, -.1, .02)), .34, .55, .070, 16)
        if DING + 2 < f < 1062:
            for i, o in enumerate(STM_): u = ((f * .030) + i / 6) % 1; o.location = p + V((.06 * math.sin(i * 2.5 + f * .08) - .02, .06 * math.cos(i * 1.9), .09 + .20 * u)); show(o, (.5 + .8 * u) * math.sin(math.pi * u) * ss((f - DING - 2) / 6) * (1 - ss((f - 1050) / 10)))
        # who do we thank: the bar turns on the plate and waves
        rs = eo(max(0, min(1, (f - 1094) / 8)), 2); t = f - WHO; BAR.root.location = (home.x, BY, home.z - .006); show(BAR.root, rs); turn = .9 * math.sin((f - 1101) * .24) * math.exp(-max(0, f - 1104) / 9); BAR.root.rotation_euler = (0, 0, turn); BAR.shape(.05, .05 * math.sin(f * .24), .03, f * .1, "dl_joy" if WHO + 3 < f < 1124 else "smile", 0, 0, math.sin(f * .55) if f > 1103 else 0); GLB.location = (home.x, BY + .10, home.z + .15); show(GLB, 0)
    camk(f, KY, 5)
KICKS += [(CRACK, .9), (STILL, .15), (FROZE, .3)]
if __name__ == "__main__": run2(anim)
