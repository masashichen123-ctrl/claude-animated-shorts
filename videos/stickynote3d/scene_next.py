# Art's lab and the lab next door, seen like a doll's house. Frames 805-1048: "The BAD glue! It held the page, and it didn't rip it! And why yellow? The lab next door only had yellow scrap paper. That's it. That's the whole reason."
import os; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl, _wig
YW = 1.25; X0, X1 = 1.30, 1.47; DAB, STICK, FLIP, FLIPE, PULL, OFF, SHUT, GO, IN_ = 828, 843, 848, 863, 872, 882, 913, 918, 952; GIVE, THUD, ITS = 968, 981, 1008
light((-.40, .78, -.58)) if "light" in globals() else None
# ---------------- Art's lab (blue) and the lab next door (magenta)
def wa(d, S): d.rectangle((0, 0, *S), fill="#2f86d8"); [d.rounded_rectangle((i * 256 + 20 + (j % 2) * 128, j * 128 + 16, i * 256 + 236 + (j % 2) * 128, j * 128 + 112), 46, fill="#3a94e4") for i in range(-1, 4) for j in range(8)]
def wb_(d, S): d.rectangle((0, 0, *S), fill="#c23a8c"); [d.polygon([(i * 256 + 128 * (j % 2) + 128, j * 128 + 10), (i * 256 + 128 * (j % 2) + 172, j * 128 + 64), (i * 256 + 128 * (j % 2) + 128, j * 128 + 118), (i * 256 + 128 * (j % 2) + 84, j * 128 + 64)], fill="#d04e9d") for i in range(-1, 4) for j in range(8)]
WA, WB = ttex("naw", tex("sn_naw", (1024, 1024), wa)), ttex("nbw", tex("sn_nbw", (1024, 1024), wb_)); chk = lambda a, b: lambda d, S: [d.rectangle((i * 256, j * 256, i * 256 + 256, j * 256 + 256), fill=(a, b)[(i + j) % 2]) for i in range(4) for j in range(4)]
FA, FB = ttex("naf", tex("sn_naf", (1024, 1024), chk("#ffd9a0", "#f2a765"))), ttex("nbf", tex("sn_nbf", (1024, 1024), chk("#8fd0c8", "#63b3b8"))); TR = mt("ntrim", "#fff0cf")
WX = (-1.62, -.58, 1.52, 2.60); wall("wa", -3.6, 1.40, YW, 4.4, WA, 1.6, WX); wall("wb", 1.40, 6.2, YW, 4.4, WB, 1.6); floor("fa", -3.6, 1.385, -6, YW + .1, FA, 1.9); floor("fb", 1.385, 6.2, -6, YW + .1, FB, 1.9)
for n, a, b in (("a", -3.6, X0 + .05), ("b", X1 - .05, 6.2)): strip("sk" + n, a, b, YW, .06, .16, .13, TR); strip("co" + n, a, b, YW, 3.40, .16, .22, TR)
o = lattice("div", ((-.80, -.70), (.52, YW + .06)), ((-.04, -.02), (1.92, 3.9)), -X1, -X0, mt("divm", "#ffe2b0"), c="noline"); o.rotation_euler = (0, 0, math.pi / 2); _hull(o, .015, taper=0)
def sky(d, S):
    grad(d, S, "#3f9af0", "#a8dcff", "#eaf8ff"); w, h = S; [d.ellipse((w * (x - r), h * y - w * r * .6, w * (x + r), h * y + w * r * .6), fill="#ffffff") for x, y, r in ((.25, .25, .12), (.38, .20, .14), (.52, .27, .10), (.85, .35, .09))]; d.ellipse((-w * .3, h * .72, w * .8, h * 1.6), fill="#6fcf6a"); d.ellipse((w * .4, h * .78, w * 1.5, h * 1.7), fill="#4fb85a")
picture("sky", tex("sn_nsky", (900, 900), sky), 2.4, 2.4, (-1.0, YW + 1.2, 2.1)); frame("wf", *WX, YW, TR, 1, 1)
# blue side: bench at the back with glass, shelf, pin board, lamp
hb("bt", 2.1, .62, .06, (-1.20, .84, .59), mt("nbt", "#fff3e0"), .012, .010); hb("bb", 1.96, .52, .56, (-1.20, .86, .27), mt("nbb", "#ff8a4c"), .015, .010); [hb(f"bd{i}", .56, .04, .40, (-1.83 + .63 * i, .59, .31), mt("nbd", "#ffab74"), .014, .006) for i in range(3)]; [lth(f"bk{i}", [(0, 0), (.024, 0), (.024, .02), (0, .03)], GLD, (-1.63 + .63 * i, .572, .40), .005, None, 18, rot=X90) for i in range(3)]
bottles("bo", -1.92, -1.22, .88, .625, 4, 1); FK = flask("fk", .80); FK.location = (-.72, .84, .622); ledge("sh", .02, 1.12, YW, 2.02, mt("nsh", "#c9753a"), .28); bookrow("bo2", .14, YW - .13, 2.046, 5, 6); bottles("bo3", .66, 1.00, YW - .13, 2.055, 3, 2); STK_ = _em("st"); STK_.location = (.92, .72, 0); lth("sts", [(0, .48), (.16, .48), (.17, .51), (.16, .55), (0, .55)], mt("nst", "#35c46a"), par=STK_); [hrod(f"stl{i}", V((.10 * math.cos(a), .10 * math.sin(a), .49)), V((.16 * math.cos(a), .16 * math.sin(a), -.02)), .014, STEEL2, .006, STK_) for i, a in enumerate((.6, 2.2, 3.7, 5.3))]
framed("pic", tex("sn_npic", (600, 600), lambda d, S: (d.rectangle((0, 0, 600, 600), fill="#fff6dc"), d.ellipse((190, 90, 410, 310), fill="#ffd84a", outline=I_, width=12), d.rectangle((250, 300, 350, 390), fill="#b9c2d8", outline=I_, width=12), [d.line((300 + 150 * math.sin(a), 200 - 150 * math.cos(a), 300 + 195 * math.sin(a), 200 - 195 * math.cos(a)), fill="#e8352f", width=14) for a in (-1.7, -1.1, -.5, .5, 1.1, 1.7)], _wig(d, 600, 480, .2, .8))), .52, .52, (.52, YW, 1.42), "#ff6fae", .05); pendant("pa", (-.30, .30, 2.72), 2.4, "#ffc21f", 1.1); pot("pp", (-2.35, .80, 0), 1.7, "#ff6fae", "#23a85a", 10, 4)
# magenta side: nothing but yellow paper
def pap(d, S): d.rectangle((0, 0, *S), fill="#ffdc34"); [d.rectangle((0, y, S[0], y + 5), fill=("#e8b91e", "#fff08a")[k % 2]) for k, y in enumerate(range(8, S[1], 18))]
PAPS = [ttex(f"pap{k}", tex(f"sn_pap{k}", (256, h), pap), sh=(.80, .62, .60)) for k, h in enumerate((128, 256, 512))]; PTOP = mt("ptop", "#ffe03a", shade=(.86, .66, .62))
def stack(name, w, d, h, loc, rz=0., par=None, ol=.007):
    o = box(name, w, d, h, loc, PAPS[0 if h < .16 else 1 if h < .34 else 2], .004); uvplane(o); o.data.materials.append(PTOP); [setattr(p, "material_index", 1) for p in o.data.polygons if abs(p.normal.z) > .7]; _hull(o, ol, taper=0); o.rotation_euler = (0, 0, rz); o.parent = par; return o
R_ = random.Random(3); DKM = mt("ndk", "#7a4fd8"); hb("dkt", 1.5, .60, .06, (3.02, .80, .59), mt("ndt", "#a57bf0"), .012, .010); hb("dkb", 1.36, .50, .56, (3.02, .84, .27), DKM, .015, .010); [hb(f"dkd{i}", .60, .04, .40, (2.70 + .65 * i, .575, .31), mt("ndd", "#8f66e8"), .014, .006) for i in range(2)]
for k, (x, n, w) in enumerate(((2.44, 4, .30), (2.86, 3, .32), (3.30, 7, .34))):
    z = .62
    for i in range(n): h = R_.uniform(.15, .22); stack(f"tw{k}{i}", w * R_.uniform(.94, 1.04), .30, h + .012, (x + R_.uniform(-.018, .018), .80 + R_.uniform(-.02, .02), z + h / 2), R_.uniform(-.09, .09)); z += h
for j, z in enumerate((1.98, 2.44)):
    ledge(f"ls{j}", 1.66, 3.90, YW, z, mt("nsh2", "#ffb347"), .32); x = 1.90
    while x < 3.72: w = R_.uniform(.24, .32); h = R_.uniform(.14, .27); stack(f"ss{j}{int(x * 100)}", w, .22, h + .02, (x, YW - .14, z + .025 + h / 2 - .008), R_.uniform(-.06, .06)); x += w + .065
for k, (x, y, n) in enumerate(((3.46, -.25, 4), (3.90, .10, 6), (1.86, .92, 4))):
    z = 0
    for i in range(n): h = R_.uniform(.14, .20); stack(f"fl{k}{i}", .34, .30, h + .012, (x + R_.uniform(-.02, .02), y + R_.uniform(-.02, .02), z + h / 2 - .006), R_.uniform(-.10, .10)); z += h
SBX, SBY = 3.08, -.12; BX = _em("bx"); BX.location = (SBX, SBY, 0); hb("bxa", .30, .30, .46, (0, 0, .22), mt("crate", "#c9753a"), .010, .009, BX); hb("bxb", .34, .34, .05, (0, 0, .465), mt("crate2", "#e29a58"), .010, .007, BX); pendant("pb", (2.55, .20, 2.72), 2.4, "#2fb8d8", 1.1)
finish_uv()
# ---------------- cast and the things in their hands
AR = art(); SP = spencer(); CK = clerk(); JR = jar("jr"); BK = Book("bk", "#e8352f", .175, .25); WT = bpy.data.materials.get("sn_white") or T.toon("sn_white", "#ffffff", shadow=(.74, .70, .88), ao=False, grad=.35); GS = Slab("gs", .062, .20, WT, WT, 2, 10, .003, .006); GS.o.rotation_mode = "QUATERNION"; DB = goopad("db", .020, .006); DB.rotation_mode = "QUATERNION"
SK = _em("sk"); SK.rotation_mode = "QUATERNION"; stack("sks", .27, .20, .20, (0, 0, .10), 0, SK); ST = stars(6); PF = puffs(6); STR = Drip("sd"); W_ = Walk([(-.25, -.10), (.14, -.46), (.92, -.40), (1.24, -.24), (1.66, -.18), (2.02, -.12)], GO, IN_, .30); WP, WN = Wipe("wp", "song", (-.25, 1.), .3), Wipe("wn", "note", (-.35, 1.), .5)
K_ = [(803, (.10, -2.80, 1.14), (.12, 0, 1.03), 48), (822, (.12, -2.86, 1.15), (.13, 0, 1.04), 48), (846, (.02, -2.80, 1.14), (.075, 0, 1.03), 48), (880, (.10, -2.74, 1.13), (.095, 0, 1.03), 48), (906, (.10, -2.84, 1.16), (.12, 0, 1.05), 48), (918, (.14, -2.98, 1.18), (.14, 0, 1.06), 48), (934, (.84, -3.10, 1.22), (.82, 0, 1.08), 48), (954, (2.20, -3.15, 1.24), (2.28, 0, 1.11), 48), (972, (2.50, -3.00, 1.22), (2.42, 0, 1.11), 48), (1006, (2.44, -2.98, 1.20), (2.39, 0, 1.08), 48), (1050, (2.33, -2.86, 1.18), (2.365, 0, 1.08), 48)]
def rot(*e): return Euler(e).to_quaternion()
TRAY = Matrix(((0, 0, 1), (0, -1, 0), (1, 0, 0))).to_quaternion()
def anim(f):
    w = math.sin(f * .33); [show(o, 0) for o in (*ST, *PF)]; STR.off(); nx = f >= IN_
    # ---------------- Art
    wl = GO <= f < IN_ + 1; ex = pick(f, "tn_awe", (817, "dl_joy"), (828, "ip_sly"), (839, "ck_strain"), (844, "tn_glad"), (FLIP, "ip_sly"), (856, "tn_glad"), (864, "dl_joy"), (871, "ck_strain"), (OFF, "gr_awe"), (887, "dl_joy"), (897, "bs_huh"), (906, "rm_puzzle"), (915, "tn_awe"), (923, "smile"), (948, "tn_glad"), (957, "gr_awe"), (THUD, "pt_scream"), (988, "ck_strain"), (996, "bs_huh"), (ITS - 3, "bored"), (1034, "skeptical"))
    if wl: W_.go(AR, f, yaw_end=34, yaw0=-2, turn=9, expr=ex, armL=(.05, -.24, .76), armR=(-.05, -.24, .76), head_nod=.0, head_yaw=-.40 * ss((f - GO - 4) / 6) * (1 - ss((f - IN_ + 8) / 8)), nb=True); ay = math.degrees(AR.yaw)
    elif not nx: ay = -2; AR.at(-.25, -.10, ay)
    else: ay = key(f, (IN_, 34), (1003, 34), (1011, 4)); AR.at(2.02, -.12, ay)
    Y = rot(0, 0, AR.yaw); bz = .84 + .006 * math.sin(f * .12); ctr = AR.w((0, -.285, bz)); flat = rot(0, 0, math.pi); an = 14 + 66 * ss((f - SHUT) / 5); fu = max(0., min(1., (f - FLIP) / (FLIPE - FLIP))); fa = 2 * math.tau * (fu - math.sin(math.tau * fu) / math.tau * .8); shk = .10 * math.sin(f * 1.35) * ss((f - FLIPE) / 2) * (1 - ss((f - 869) / 3)); ap = ss((f - 806) / 6)
    tray = ss((f - 953) / 9); dip = .10 * ss((f - THUD) / 3) * (1 - .55 * ss((f - THUD - 5) / 9)) + .012 * math.sin(f * 1.3) * ss((f - THUD) / 3) * (1 - ss((f - 1002) / 5)); carry = ss((f - SHUT) / 5)
    if wl or nx: ctr = AR.w((0, lerp(-.20, -.17, tray), lerp(.76, .74, tray))) + V((0, 0, .014 * math.sin(f * .7) * (1 if wl and f < IN_ - 5 else 0) - dip))
    else: ctr = ctr.lerp(AR.w((0, -.20, .76)), carry) + V((0, -.05 * math.sin(math.pi * fu), .03 * math.sin(math.pi * fu)))
    bq = Y @ flat @ rot(-.20 * (1 - carry) + fa + shk, 0, 0); bq = bq.slerp(Y @ TRAY, tray) if tray > 0 else bq; BK.root.location = ctr; BK.root.rotation_quaternion = bq; BK.open(an); M = Matrix.Translation(ctr) @ bq.to_matrix().to_4x4()
    hx, hy = BK.w * math.cos(D2(an)) + .020, BK.w * math.sin(D2(an)) * .9 + .008; e1, e2 = M @ V((-hx, hy, 0)), M @ V((hx, hy, 0))
    if carry > 0: e1, e2 = e1.lerp(M @ V((-.056, .085, .02)), carry), e2.lerp(M @ V((.056, .085, .02)), carry)
    if tray > 0: t1, t2 = (ctr + Y @ V((s * .125, -.09, -.045)) for s in (1, -1)); e1, e2 = e1.lerp(t1, tray), e2.lerp(t2, tray)
    # his left hand: dips the strip into the jar, sticks it on the page, later pulls it off again
    jt = V((.085, -.40, 1.045)); page = M @ V((-.075, .062 + .015, .115)); peel = AR.w((.22, -.33, 1.00)); hl = e1
    if f < DAB + 2: hl = AR.w((.17, -.24, .90 + .05 * math.sin(f * .45))).lerp(jt, ss((f - 818) / 9))
    elif f < FLIP: hl = jt.lerp(page + V((0, -.012, -.035)), ss((f - DAB - 4) / (STICK - DAB - 4))).lerp(e1, ss((f - STICK - 1) / 4))
    elif f < SHUT + 3:
        hl = e1.lerp(page + V((0, -.012, -.030)), ss((f - 866) / 6)); pk = ss((f - PULL) / (OFF - PULL)); pull = page + V((.055 * pk, -.10 * pk, .035 * pk)); hl = hl.lerp(pull, ss((f - 871) / 2)); hl = hl.lerp(peel + V((0, 0, .015 * math.sin(f * .35))), ss((f - OFF) / 6)); hl = hl.lerp(M @ V((-.02, .12, .13)), ss((f - 906) / 7))
        if f >= SHUT: hl = hl.lerp(e1, ss((f - SHUT) / 3))
    # the strip itself
    sq = Y @ rot(0, 0, 0); pin = M @ Matrix.Translation((-.075, .060, .155)) @ Matrix.Rotation(math.pi - D2(an), 4, "Z"); pp, pq = pin.to_translation(), pin.to_quaternion(); c = .10; hold = hl + V((0, .012, .030))
    if f < STICK: sp_, sq_ = hold, Y @ rot(-.10, .05 * w, 0); c = .35 + .06 * w; u = ss((f - STICK + 6) / 6); sp_, sq_ = sp_.lerp(pp, u), sq_.slerp(pq, u); c = lerp(c, .10, u)
    elif f < PULL: sp_, sq_ = pp, pq; c = .08 + .10 * abs(math.sin(fa)) + .12 * abs(shk) * 8
    elif f < OFF: pk = ss((f - PULL) / (OFF - PULL)); sp_, sq_ = pp + V((.055 * pk, -.10 * pk, .035 * pk)), pq @ rot(.9 * pk, 0, 0); c = .1 - 1.5 * pk
    elif f < SHUT: u = ss((f - OFF) / 5); sp_, sq_ = (pp + V((.055, -.10, .035))).lerp(hold, u), (pq @ rot(.9, 0, 0)).slerp(Y @ rot(-.12, .10 * math.sin(f * .3), 0), u); c = lerp(-1.4, .40 + .35 * math.exp(-(f - OFF) / 8) * math.sin(f * .9), u); v = ss((f - 907) / 6); sp_ = sp_.lerp(M @ V((-.022, .075, .165)), v); sq_ = sq_.slerp(M.to_quaternion() @ rot(0, 0, math.pi / 2), v); c = lerp(c, .05, v)
    else: q = M @ Matrix.Translation((0., .075, .165)) @ Matrix.Rotation(math.pi / 2, 4, "Z"); sp_, sq_ = q.to_translation(), q.to_quaternion(); c = .05
    GS.bend(c, .15); put(GS.o, sp_, sq_, 1); mg = Matrix.Translation(sp_) @ sq_.to_matrix().to_4x4(); gl = 1 if DAB <= f < STICK + 1 else 0; DB.location = mg @ V((0, -.004, -.150)); DB.rotation_quaternion = sq_ @ rot(math.pi / 2, 0, 0); show(DB, ss((f - DAB) / 2) * gl)
    if DAB < f < DAB + 7: STR.link(mg @ V((0, -.004, -.17)), V((.09, -.40, .985)), .008, .010, 0, max(.2, 1 - (f - DAB) * .13))
    if not wl:
        sag = ss((f - THUD) / 3) * (1 - .75 * ss((f - 993) / 9)); hy_ = key(f, (805, .55), (838, .45), (845, .05), (869, .05), (884, .20), (893, .30), (900, .30), (913, .25), (917, 0)) if not nx else key(f, (IN_, .10), (THUD, .05), (985, 0), (1002, .1), (1010, -.02), (1050, .0)); nod = key(f, (805, .10), (826, .16), (836, .10), (845, .16), (FLIP + 2, .02), (866, .16), (884, .0), (895, .06), (916, .0)) if not nx else key(f, (IN_, 0), (966, .06), (THUD, .06), (985, .22), (1002, .10), (1010, .04), (1034, .0))
        AR.pose(f, ex, armL=hl, armR=e2, head_yaw=hy_, head_nod=nod, head_tilt=.04 * math.sin(f * .13) + .10 * bump(f, 906, 8) + .07 * ss((f - 1030) / 6), lean=.03 + .13 * sag, squash=1 + .04 * bump(f, STICK, 3) + .05 * bump(f, OFF + 1, 4) - .13 * bump(f, THUD + 2, 5) - .05 * sag, bob=.018 * abs(math.sin(f * .32)) * ss((f - 886) / 3) * (1 - ss((f - 895) / 4)), nb=True)
    # ---------------- Spencer with his jar
    bk_ = ss((f - 908) / 9); SP.at(.44, .04 + .10 * bk_, lerp(-26, -4, bk_)); jb = V((.09, -.40, .80)).lerp(SP.w((.0, -.255, .72)), ss((f - DAB - 6) / 9)) + V((0, 0, .008 * math.sin(f * .16))); JR.location = jb; JR.rotation_euler = (0, 0, .25 * (1 - ss((f - DAB - 6) / 9)) * 0); far = ss((f - DAB - 6) / 9)
    r1 = jb + V((.080, -.030, .035)); r2 = jb + V((-.097, .0, .05)); wv = ss((f - 896) / 5) * (1 - ss((f - 912) / 6)); wa_ = ss((f - 922) / 5); l_ = SP.w((.20, -.10, .62)).lerp(jb + V((.097, .0, .05)), far); l_ = l_.lerp(SP.w((.31, -.15, .95 + .02 * w)), wv); l_ = l_.lerp(SP.w((.31, -.10, 1.10 + .05 * math.sin(f * .7))), wa_); rr = V((.175, -.395, .84)).lerp(r2, far)
    SP.pose(f, pick(f, "rm_adore", (822, "smile"), (840, "bs_huh"), (850, "pt_huh"), (858, "tn_awe"), (867, "tn_glad"), (874, "pt_fear"), (OFF + 1, "gr_awe"), (888, "grin"), (897, "confused"), (916, "tn_awe"), (924, "happy")), armL=l_, armR=rr, head_yaw=key(f, (805, -.15), (842, -.35), (900, -.35), (916, -.1), (922, .2), (940, .5)), head_nod=.08 + .10 * math.sin(fa * .5) * (0 < fu < 1) + .05 * bump(f, OFF, 6), head_tilt=.05 * math.sin(f * .12 + 1) + .10 * wv, squash=1 + .05 * bump(f, OFF + 2, 4), nb=True)
    # the page is whole: a little sparkle beside the book
    if OFF <= f < OFF + 22: burst(ST, f, OFF, M @ V((-.075, .075, -.02)) + V((0, -.02, 0)), .05, .19, .042, 16)
    # ---------------- the neighbour: shrugs, and gives what there is
    ask = ss((f - 955) / 5); CKy = key(f, (930, -30), (957, -30), (964, 36), (968, 36), (975, -30), (1001, -28), (1010, -5)); CK.at(2.76, -.02, CKy); lf = ss((f - 960) / 5); mv = ss((f - GIVE) / (THUD - GIVE)); s0, s1 = V((SBX, SBY - .02, .492)), V(BK.root.location) + V((0, 0, .064)) if nx else V((0, 0, 0)); s1 = s1 + Y @ V((0, -.085, 0)) if nx else s1
    if f < GIVE: p = s0
    elif f < THUD: p = s0.lerp(s1, mv); p.z += .23 * math.sin(math.pi * mv) ** .9; p.y -= .20 * math.sin(math.pi * mv)
    else: p = s1
    SK.location = p; SK.rotation_quaternion = rot(0, 0, 0).slerp(Y, mv) if nx else rot(0, 0, 0); hs = 1 - ss((f - THUD - 1) / 5); a_, b_ = p + V((.150, -.03, .08)), p + V((-.150, -.03, .08)); gr = lf * hs; sh1 = ss((f - 1026) / 6) * (1 - ss((f - 1046) / 8)); sh0 = ss((f - 951) / 4) * (1 - ss((f - 959) / 4)); rl, rr2 = CK.w((.20, -.10, .62)), CK.w((-.20, -.10, .62)); sh_ = max(sh0, sh1)
    hl2 = rl.lerp(CK.w((.31, -.16, .96 + .01 * w)), sh_).lerp(a_, gr); hr2 = rr2.lerp(CK.w((-.31, -.16, .96 - .01 * w)), sh_).lerp(b_, gr); pt = ss((f - 986) / 5) * (1 - ss((f - 1002) / 6)); hl2 = hl2.lerp(CK.w((.28, -.02, 1.02 + .02 * math.sin(f * .6))), pt)
    CK.pose(f, pick(f, "bored", (946, "bs_huh"), (953, "skeptical"), (961, "smile"), (977, "grin"), (988, "happy"), (ITS - 2, "neutral"), (1028, "bored")), armL=hl2, armR=hr2, head_yaw=key(f, (930, 0), (950, -.15), (962, .2), (975, -.15), (1000, -.12), (1010, 0)), head_nod=.12 * lf * (1 - ss((f - 972) / 5)) + .03, head_tilt=.10 * sh_ + .04 * math.sin(f * .11), lean=.08 * gr, squash=1 + .03 * sh0, nb=990 < f)
    if THUD <= f < THUD + 15: pose_puffs(PF, p + V((0, .10, .02)), .22, (f - THUD) / 14, .0)
    camk(f, K_, 6, V((cam.location.x, 0, 1.0))); WP.set(f, 805); WN.set(f, 1049)
KICKS += [(STICK, .3), (OFF, .35), (THUD, .7)]
if __name__ == "__main__": run2(anim)
