# The diner of today. 0-70 "Ketchup was once sold as MEDICINE." and 1181-1277 "So next time somebody says you use too much, just tell them..."
# 1277 leads straight into 0: same bottle, same table, same guests, same camera (g = f + 1278 for f < 71). 70 ends in ketchup red (scene_doctor begins on a tomato), 1181 begins close on the plate of fries (scene_wall ends on that photo).
import os; os.environ["BLIGHT"] = "diner"
from mkit import *; from mkit import _em, _hull, _cyl
KB = .80; TZ = .62; BX, BY = .04, .02; PX, PY = -.28, -.11           # bottle's size, table height, its place, the plate
SQ, LANDF, RED0 = 38, 51, 60; STARE, DOWN, SPIN, MIRR = 1229, 1244, 1247, 1262
# ---------------- set
YW = 2.7; PINK = tex("di_pink", (1024, 1024), lambda d, S: wallpaint(d, S, "#ff9fb4", "#ffb0c2", None, 8)); MINT = tn("di_tile", "#ffffff", tex=P.tiles("di_tile", "#5fd8c0", "#2f9c90", 8)); TRIM = mk("ditr", "#fffaf0", shade=(.76, .74, .88)); CHR = mk("dich", "#d8e4f0", shade=(.60, .62, .80), gloss=.8); REDL = mk("dired", "#f0403c", shade=(.62, .44, .66), gloss=.45)
def check(d, S):
    for i in range(8):
        for j in range(8): d.rectangle((i * S[0] / 8, j * S[1] / 8, (i + 1) * S[0] / 8, (j + 1) * S[1] / 8), fill=("#fff6e6", "#35bfb0")[(i + j) % 2])
floor("dif", -4.5, 4.5, -5.4, YW + .1, tn("di_floor", "#ffffff", tex=tex("di_check", (1024, 1024), check)), 3.2)
o = T.box("diw", (9, .15, 4.4), (0, YW + .075, 2.2), tn("di_wall", "#ffffff", tex=PINK), c="noline"); T.uv_box(o, 1.8); o = T.box("did", (9, .06, 1.06), (0, YW - .01, .53), MINT, c="noline"); T.uv_box(o, 1.0); ib("dit", 9, .12, .07, (0, YW - .03, 1.08), TRIM, .01, .008); ib("dib", 9, .10, .14, (0, YW - .03, .06), TRIM, .01, .008); ib("dic", 9, .22, .20, (0, YW - .06, 3.95), TRIM, .03, .010); ib("dic2", 9, .16, .05, (0, YW - .07, 3.70), REDL, .01, .007)
def outside(d, S):
    w, h = S; gradient(d, S, "#3aa0f4", "#8fd8ff", "#f2fbff"); [d.ellipse((x * w - r, y * h - r * .42, x * w + r, y * h + r * .42), fill="#ffffff") for x, y, r in ((.2, .2, 120), (.31, .24, 90), (.76, .15, 130))]
    for x, bw, bh, c in ((.02, .22, .52, "#ff9a5a"), (.25, .20, .40, "#ffd24a"), (.47, .24, .58, "#7a8af0"), (.73, .25, .46, "#ff7f8c")):
        d.rectangle((x * w, h * (1 - bh), (x + bw) * w, h), fill=c); [d.rectangle((x * w + bw * w * (.14 + .28 * i), h * (1 - bh) + 40 + 95 * j, x * w + bw * w * (.14 + .28 * i) + bw * w * .17, h * (1 - bh) + 95 + 95 * j), fill="#fff4c8") for i in range(3) for j in range(4)]
    [d.ellipse((x * w - 95, h * .74, x * w + 95, h * 1.1), fill="#4fc05a") for x in (.05, .24, .44, .70, .95)]
window("diwn", -.0, 2.30, 2.30, 1.55, YW, tex("di_out", (1380, 930), outside), TRIM, 1.2, 1, 0)
def booth(n, x):
    ib(n + "b", 1.25, .20, .92, (x, YW - .22, .56), REDL, .06, .011); ib(n + "s", 1.25, .52, .20, (x, YW - .50, .38), REDL, .05, .010); ib(n + "f", 1.18, .44, .26, (x, YW - .50, .12), TRIM, .01, .008); ib(n + "c", 1.29, .07, .05, (x, YW - .32, 1.03), CHR, .015, .007)
    [ib(f"{n}v{i}", .035, .03, .62, (x - .42 + .28 * i, YW - .325, .66), mk("dired2", "#ff7a6a"), .008, .005) for i in range(4)]
booth("bo1", -1.05); booth("bo2", 1.05); ib("tbk", .62, .56, .05, (0, YW - .52, .74), TRIM, .015, .008); ic("tbl", .045, .74, (0, YW - .52, .36), CHR)
for i, (x, c) in enumerate(((-.12, "#ff4a4a"), (.02, "#ffcf3a"))): lth(f"sq{i}", [(0, 0), (.042, 0), (.044, .13), (.020, .15), (.008, .20), (0, .20)], mk("sq" + c[1:], c, gloss=.4), (x, YW - .52, .768), .006)
pendant("dp1", (-1.12, 1.1, 2.55), 1.6, "#ff5a4a", 1.15); pendant("dp2", (1.12, 1.1, 2.55), 1.6, "#ffc93a", 1.15)
# left: jukebox without words; right: counter with stools, cake under a dome
J = _em("jb"); J.location = (-2.05, YW - .42, 0); J.rotation_euler = (0, 0, .30); JM = mk("jbx", "#ff8a2a", gloss=.4); bm = bmesh.new(); P_ = [(-.42, 0), (.42, 0), (.42, 1.05)] + [(.42 * math.cos(a), 1.05 + .42 * math.sin(a)) for a in [math.pi * i / 16 for i in range(1, 16)]] + [(-.42, 1.05)]; a_ = [bm.verts.new((x, -.24, z)) for x, z in P_]; b_ = [bm.verts.new((x, .24, z)) for x, z in P_]; bm.faces.new(a_); bm.faces.new(b_[::-1]); [bm.faces.new((a_[i], b_[i], b_[(i + 1) % len(P_)], a_[(i + 1) % len(P_)])) for i in range(len(P_))]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(J, T.mesh_obj("jbb", bm, JM, "noline", smooth=False), .012)
A(J, tubeobj("jbt", [V((x * .86, -.27, .10 + z * .93)) for x, z in P_[1:]], .035, T.flat("jbg", "#ffe98a", 1.2), 0), .008); A(J, tubeobj("jbt2", [V((x * .64, -.27, .30 + z * .76)) for x, z in P_[1:]], .025, T.flat("jbg2", "#5fe0ff", 1.1), 0), .007); ib("jbw", .46, .04, .34, (0, -.25, .98), NAVY, .04, .008, J); [A(J, _cyl(f"jbd{i}", .055, .03, (-.13 + .13 * i, -.28, .98), mk(("ketd", "jbdy", "jbdb")[i], ("#ff4a4a", "#ffd23f", "#4fb0ff")[i]), X90), .005) for i in range(3)]; ib("jbh", .46, .04, .30, (0, -.25, .48), CRE, .03, .008, J); [ib(f"jbl{i}", .025, .03, .24, (-.15 + .10 * i, -.275, .48), GOLD, .006, .005, J) for i in range(4)]
ib("co", 1.6, .62, .96, (2.75, 1.55, .48), MINT, .02, .011); ib("cot", 1.72, .74, .07, (2.75, 1.55, 1.0), CHR, .02, .009); lth("cs", [(0, 0), (.13, 0), (.03, .03), (.03, .12), (.17, .13), (.17, .145), (0, .145)], TRIM, (2.25, 1.50, 1.035), .007); lth("ck", [(0, 0), (.12, 0), (.12, .11), (0, .12)], mk("cake", "#ff9ab8"), (2.25, 1.50, 1.182), .007); T.ell("cky", (.028,) * 3, (2.25, 1.50, 1.32), KETM, c="noline", seg=14, rings=8)
for i, x in enumerate((1.75, 2.45)): lth(f"stl{i}", [(0, 0), (.15, 0), (.15, .03), (.035, .05), (.035, .54), (0, .54)], CHR, (x, .92, 0), .008); lth(f"stt{i}", [(0, .54), (.17, .54), (.185, .58), (.17, .64), (0, .65)], REDL, (x, .92, 0), .009)
framed("dfr1", tex("di_p1", (420, 420), lambda d, S: (gradient(d, S, "#ffe07a", "#ff9a5a"), d.ellipse((90, 90, 330, 330), fill="#fff6e0"), d.ellipse((150, 150, 270, 270), fill="#ffb52e"))), .46, .46, (-1.72, YW, 2.55), "#35bfb0"); framed("dfr2", tex("di_p2", (420, 520), lambda d, S: (d.rectangle((0, 0, *S), fill="#7a6af0"), d.polygon([(130, 200), (290, 200), (250, 460), (170, 460)], fill="#fff0f4"), d.ellipse((110, 110, 310, 260), fill="#ff9ab8"), d.ellipse((190, 80, 230, 120), fill="#ee2a1e"))), .44, .54, (1.70, YW, 2.50), "#ffc23a"); pot("dpt", (2.02, YW - .42, 0), 1.5, "#ffc23a", "#38b45e", 11, 5)
# table
ib("tt", 1.42, .64, .065, (0, 0, TZ - .034), mk("ditt", "#fff2d0", shade=(.80, .70, .82), gloss=.25), .025, .010); ib("te", 1.46, .68, .035, (0, 0, TZ - .040), CHR, .012, .008); ic("tl", .055, TZ - .06, (0, 0, (TZ - .06) / 2), CHR); lth("tf", [(0, 0), (.30, 0), (.28, .035), (.06, .06), (0, .06)], CHR, (0, 0, 0), .009)
FR = _em("fr"); FR.location = (PX, PY, TZ + .002); A(FR, lathe("frp", [(0, 0), (.09, 0), (.13, .012), (.165, .030), (.165, .036), (.125, .022), (0, .018)], mk("frpl", "#ffffff", shade=(.76, .76, .92), gloss=.4), "noline", 48), .007); FRM = mk("fry", "#ffc42e", shade=(.76, .54, .50)); R0 = random.Random(4)
for i in range(9): q = box(f"fry{i}", .021, .021, R0.uniform(.12, .19), (0, 0, 0), FRM, .004); a = i * 2.4; r = .025 + .075 * (i / 9) ** .5; q.location = (r * math.cos(a), r * math.sin(a), .068 + .012 * (i % 3)); q.rotation_euler = (R0.uniform(.4, .9) * math.sin(a) * -1, R0.uniform(.4, .9) * math.cos(a), a * .2); A(FR, q, .005)
MO = Dough("mo", .115, mat=KETM, ol=.008, n=16); ST1 = Tube("strm", 26, .021, KETM, .006, 12); SPL = [Dough(f"spl{i}", .03, mat=KETM, ol=.006, n=6) for i in range(5)]
finish_uv()
# ---------------- cast
K = Ketch("kb"); SP = spoon("sp", .80); BL = Dough("bl", .085, mat=KETM, ol=.008, n=14); DR = [Dough(f"dr{i}", .02, mat=KETM, ol=.005, n=6) for i in range(5)]
CU = Act(Char("cu", shirt="#ffc21f", stripes="#ff8a2a", hair="#5a2f22"), 3); GI = Act(Char("gi", shirt="#7a5cf0", hair="#d8632c"), 8); bun(GI.ch, "#d8632c"); WT = Act(Char("wt", shirt="#19b0a2", hair="#2b2430"), 13); pigtails(WT.ch, "#2b2430", "#ff5f7e"); S1 = stars(7, "ds")
CAM0 = ((-.02, -2.08, 1.25), (.03, 0, 1.10), 45)
KC = [(1180, (-.27, -.78, .98), (-.27, -.10, .70), 36), (1190, (-.27, -1.05, 1.02), (-.26, -.10, .76), 40), (1204, (-.16, -2.10, 1.24), (-.06, .2, 1.14), 47), (1222, (-.02, -2.36, 1.26), (-.02, .2, 1.17), 47), (1242, (.10, -2.36, 1.28), (.02, .1, 1.17), 47), (1262, (.04, -2.22, 1.27), (.03, 0, 1.13), 46), (1278, *CAM0), (1290, (.01, -1.98, 1.23), (.02, 0, 1.10), 45), (1312, (-.02, -2.02, 1.23), (.01, 0, 1.17), 46), (1330, (-.03, -2.10, 1.24), (0, 0, 1.18), 47), (1352, (-.05, -2.00, 1.24), (-.02, 0, 1.10), 46)]
KICKS += [(1278 + SQ + 1, .5), (1278 + LANDF, .3), (DOWN, .6)]
BACK = Go([(.24, .46), (.62, 1.55)], 1243, 1264, .24, .3)
def blobpos(u): return arc(K.w((0, 0, .95)), SP.matrix_world @ V((.40, 0, .06)), .34, u)
def anim(f):
    g = f + TOT if f < 71 else f; t = g - TOT; C.ARM_L = .27; [on(q.root, 0) for q in (BL, *DR, *SPL)]; [show(q, 0) for q in S1]; on(SP, 0)
    # guests
    st = g >= STARE; look = -1 if g < 1262 else 0
    GI.at(-.62, 1.55, 14).pose(f, pick(g, "happy", (1192, "bs_huh"), (1208, "skeptical"), (STARE, "shock"), (1262, "bs_gape"), (1284, "confused"), (1316, "shock"), (1330, "ck_awe")), armL=(.20, -.10, .53 + .20 * ss((g - STARE) / 5) * (1 - ss((g - 1262) / 8))), look=1 if g < 1262 else 0, head_tilt=.06 * math.sin(g * .06), head_yaw=.25 * (1 - ss((g - 1244) / 10)))
    WT.at(1.32, 1.75, -18).pose(f, pick(g, "smile", (1212, "bs_huh"), (STARE + 2, "shock"), (1260, "bs_huh"), (1284, "skeptical"), (1318, "shock"), (1332, "happy")), look=-1 if g < 1262 else 0, head_nod=.04 * math.sin(g * .08))
    # the pour
    k = KB; pour = g < 1238
    if g < DOWN:
        sh = math.sin((g - 1181) * TAU / 8); m = ss((g - 1183) / 5) * (1 - ss((g - 1226) / 5)); u = ss((g - 1234) / 9); z0 = TZ + .205 + .055 * sh * m; ang = math.pi * (1 - u) + .10 * sh * m; c0 = V((PX + .01, PY, z0)); c = c0.lerp(V((BX, BY, TZ)), u) + V((.0, 0, .22 * math.sin(math.pi * u)))
        # upside down: the feet are up; turns round its middle
        mid = V((0, 0, .60 * k)); off = Euler((0, ang, 0)).to_matrix() @ -mid + mid; p = c + off * (1) - (mid * 0); lg = [(.095 + .03 * math.sin(g * .9), -.02, .05 + .05 * math.sin(g * 1.1)), (-.095, .02, .05 + .05 * math.sin(g * 1.1 + 2))] if u < .8 else None
        K.steth, K.mirror = False, False; hp = lambda s_, z, y: K.w((s_ * (krad(z) + .01), y, z))
        K.pose(f, p.x, p.y, 0, pick(g, "ck_strain", (1207, "ck_dizzy"), (STARE - 2, "pained"), (1238, "ck_dizzy")), z=p.z, ry=ang, k=k, sq=1 - .10 * max(0, sh) * m, aL=(.40, -.10, .20 + .08 * sh), aR=(-.40, -.10, .20 - .08 * sh), legs=lg, nb=True)
        gr = lambda x, y, z: V((K.root.matrix_world @ V((0, 0, .60))).to_tuple()) + V((x, y, z)); s1 = 1 - ss((g - 1238) / 6)
        C.ARM_L = .36; CU.at(.24, .46, -22).pose(f, pick(g, "ck_strain", (1196, "grin"), (1212, "tn_glad"), (STARE + 1, "smile"), (1240, "nervous")), armL=gr(.175, -.08, -.20), armR=gr(.12, .13, -.13), bob=.012 * sh * m, look=-1, head_tilt=.05 * sh * m, lean=.10)
        tip = K.tip(); n = 26; fl = g < 1232
        mh = clamp((g - 1181) / 48); topz = TZ + .05 + .12 * mh
        if fl: w = .012 * m; ST1.set([V((lerp(tip.x, PX, i / 25) + w * math.sin(i * .5 - g * .9) * (i / 25), PY, lerp(tip.z + .02, topz - .02, i / 25))) for i in range(26)])
        else: ST1.set([], False) if False else (hide(ST1.a.o), hide(ST1.b.o))
    else:
        hide(ST1.a.o); hide(ST1.b.o); K.steth = K.mirror = True
    mh = clamp((g - 1181) / 50); sp_ = 1 + .05 * math.sin(g * .7) * (g < 1234); MO.shape((.45 + .62 * ss(mh * 1.3), .45 + .56 * ss(mh * 1.3), (.35 + .95 * mh) * sp_), seed=2. + .02 * min(g, 1240), amp=.10, floor=-.03); MO.at((PX, PY, TZ + .052 + .04 * mh), k=1.)
    if g >= DOWN:
        sq = 1 - .16 * bump(g, DOWN + 1, 5) + .04 * bump(g, DOWN + 6, 5); tu = 360 * ss((g - SPIN) / 12); al = (.36, -.08, .30); ar = (-.36, -.08, .30); ex = pick(g, "ck_dizzy", (SPIN + 3, "tn_cross"), (1257, "ip_sly"), (1268, "smug"), (TOT, "ip_sly"), (TOT + 33, "ck_strain"), (TOT + SQ, "shock"), (TOT + 44, "bs_huh"), (TOT + LANDF, "dl_joy"), (TOT + 63, "dl_wink")); K.steth = K.mirror = tu > 180; tilt = nod = 0.; mi = 0.
        if g < SPIN + 6: K.steth = K.mirror = False
        # puts the mirror on
        mu = ss((g - 1256) / (MIRR - 1256)); hold = 1 - mu
        s2 = ss((g - TOT - 12) / 11)                       # spoon comes up from behind
        ar = V((-.36, -.08, .30)).lerp(V((-.25, -.29, .40)), s2)
        if 0 < t: dip = -.05 * bump(t, LANDF + 1, 5); ar = ar + V((0, 0, dip)); sq = 1 - .20 * ss((t - 29) / 5) * (1 - ss((t - 34.5) / 3)) + .13 * bump(t, SQ + .5, 4.5) - .05 * bump(t, SQ + 7, 6); tilt = -.10 * ss((t - 40) / 8) + .06 * math.sin(t * .10) * (1 - s2) + .10 * ss((t - LANDF) / 6)
        else: tilt = .03 * math.sin(t * .10)
        if t >= 0 or g > MIRR + 2: nod = .05 * bump(g, TOT + 6, 7)
        zz = K.LEG; h0 = V((.225, -.03, zz + .57 + .24)); h1 = V((.225, -.03, zz + .57)); h2 = V((.082, -.315, zz + .60))
        if g < 1290: al = h0.lerp(h1, mu) if g <= MIRR else h1.lerp(h2, ss((g - MIRR) / 4)) if g < MIRR + 7 else h2.lerp(V((.36, -.08, .30)), ss((g - MIRR - 7) / 7))
        if g < SPIN + 6: al = V((.36, -.08, .30))
        
        if LANDF <= t: al = V((.36, -.08, .30)).lerp(V((.41, -.10, .62)), ss((t - LANDF) / 5) * 1.)
        K.pose(f, BX, BY, tu, ex, z=TZ, sq=sq, k=k, tilt=tilt, nod=nod, aL=tuple(al), aR=tuple(ar)); d_ = V((0, 0, .24)) * hold; on(K.mir, K.mirror); K.mir.location = d_ if K.mirror else (0, 0, 0); K.mir.rotation_euler = (0, -.12 * hold, 0)
        # guest steps back
        C.ARM_L = lerp(.36, .27, ss((g - DOWN) / 7)); q_ = ss((g - DOWN) / 7); W_ = lambda s_, w_: V((.24, .46, 0)) + Matrix.Rotation(D2(-22), 3, 'Z') @ V((s_ * .175, 0, .53)); c_ = V((BX, BY, TZ + .48)); hk = dict(armL=(c_ + V((.175, -.08, -.20))).lerp(W_(1, 0), q_), armR=(c_ + V((.12, .13, -.13))).lerp(W_(-1, 0), q_)) if g < DOWN + 7 else {}
        BACK.go(CU, g, -22, -14, face=-20, **hk, expr=pick(g, "nervous", (1254, "bs_huh"), (1284, "confused"), (1318, "shock"), (1332, "bs_gape")), look=-1 if g < 1270 else 0)
        burst(S1, g, SPIN + 7, (BX, BY - .1, TZ + .55), .42, .72, .075, 14)
        if t > 8:
            on(SP, 1); h = K.hand("R"); pr = ss((t - 55) / 6); rz = lerp(2.2, 4.25, ss((t - 10) / 12)); rz = lerp(rz, 4.45, pr); SP.location = h; SP.rotation_euler = (0, -.10 - .10 * bump(t, LANDF + 2, 6), rz); SP.scale = (.80 * s2 + .001,) * 3; bpy.context.view_layer.update(); inb = SP.matrix_world @ V((.40, 0, .015))
            if t >= SQ:
                u = (t - SQ) / (LANDF - SQ); on(BL.root, 1)
                if u < 1: p = arc(K.w((0, 0, .95)), inb + V((0, 0, .03)), .42, u); vz = 1 - 2 * u; BL.shape((1 - .25 * abs(vz), 1 - .25 * abs(vz), 1 + .45 * abs(vz)), seed=t * .3, amp=.12); BL.at(p, (0, -.6 * vz, 0), min(1, .45 + u * 2.5))
                else:
                    w = math.exp(-(t - LANDF) / 5) * math.cos((t - LANDF) * 1.1); BL.shape((1.05 + .28 * w, 1.05 + .28 * w, .82 - .30 * w), seed=3 + t * .05, amp=.07, floor=-.045); q = ss((t - RED0) / 9.0); cp = cam.matrix_world.translation if False else V((-.05, -2.00, 1.24)); aim_ = cp.lerp(V((-.02, 0, 1.10)), .62 / 2.0); BL.at((inb + V((0, 0, .035))).lerp(aim_, q ** 1.5), k=lerp(1, 4.6, q ** 2.2)); BL.root.rotation_euler = (0, 0, 0)
                for i, d in enumerate(DR):
                    v = t - LANDF - .2 * i
                    if 0 < v < 11 and t < RED0 + 2: on(d.root, 1); a = TAU * i / 5 + .4; d.shape(amp=.05); d.at(inb + V((.017 * v * math.cos(a), .012 * v * math.sin(a), .04 + .030 * v - .0035 * v * v)), k=1 - ss((v - 7) / 4))
    camk(g, KC, 9 if g > 1206 else 14, V((BX, BY - .15, 1.1)) if g > 1200 else V((PX, PY, .7)))
run2(anim)
