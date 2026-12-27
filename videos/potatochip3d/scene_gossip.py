# 853-970 "And George himself never said he invented them. Other people did, after he was gone."
# George stands in a big gold frame and politely waves "no, not me"; the camera pulls back into a parlour, he stands still and turns into an old brown photograph with a flower below. Under it people whisper from ear to ear and the story bubble grows: chef, steam, crown.
import os; os.environ["BLIGHT"] = "parlour"
from pkit import *; from pkit import _em, _hull, _cyl, _solid
WY = 1.42; PX, PZ_, PW, PH_ = -.30, 2.36, .84, .98         # middle and size of the opening in the wall
WPM = tn("go_w", "#ffffff", tex=tex("go_wallp", (1024, 1024), lambda d, S: flowers(d, S, "#a8385e", "#b8446a", "#e88aa0", "#ffd86a", "#7a2850", 4)))
def wl(n, x0, x1, z0, z1): o = T.box(n, (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, WY + .08, (z0 + z1) / 2), WPM, c="noline"); T.uv_box(o, 1.5)
a, b, c, d = PX - PW / 2, PX + PW / 2, PZ_ - PH_ / 2, PZ_ + PH_ / 2
wl("w0", -5, a, -.05, 5); wl("w1", b, 5, -.05, 5); wl("w2", a - .02, b + .02, -.05, c); wl("w3", a - .02, b + .02, d, 5)
floor("fl", -5, 5, -6, WY + .1, woodtex("gofl", "#b8683a", "#6a3440", 8, False), 1.6); rugell("rg", 0, -.05, 1.9, .95, ((1, "#ffc64a"), (.94, "#2f6f9a"), (.72, "#e8506a"), (.66, "#ffe0a0"), (.60, "#2f6f9a")))
TR = mk("gotr", "#5a2f4a", shade=(.60, .52, .74)); ib("dd", 10, .05, .84, (0, WY - .015, .42), mk("godd", "#7a3f5a", shade=(.62, .52, .72)), 0, 0); ib("ddt", 10, .11, .07, (0, WY - .03, .86), TR, .01, .008); ib("ddb", 10, .10, .14, (0, WY - .03, .06), TR, .01, .008); [ib(f"ddp{i}", .56, .04, .50, (-3.15 + .70 * i, WY - .045, .47), mk("godp", "#8f4c68", shade=(.62, .52, .72)), .014, .007) for i in range(10)]
# frame: one welded moulding round the hole
bm = bmesh.new(); pr = [(-.03, .06), (-.03, -.05), (.02, -.05), (.05, -.09), (.10, -.12), (.15, -.08), (.17, -.10), (.20, -.03), (.20, .02)]; cs = [(a, c), (b, c), (b, d), (a, d)]; sg = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; R = [[bm.verts.new((x + sx * p, WY + q, z + sz * p)) for p, q in pr] for (x, z), (sx, sz) in zip(cs, sg)]; n = len(pr)
for i in range(4): A0, B0 = R[i], R[(i + 1) % 4]; [bm.faces.new((A0[k], A0[(k + 1) % n], B0[(k + 1) % n], B0[k])) for k in range(n)]
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); GF = mk("gofr", "#ffbe32", shade=(.70, .50, .58), gloss=.45); o = T.mesh_obj("frm", bm, GF, "noline", smooth=False); _hull(o, .012, taper=0)
[(lambda o: _hull(o, .008, taper=0))(T.ell(f"frk{i}", (.055, .035, .055), (x + sx * .10, WY - .11, z + sz * .10), GF, c="noline", seg=20, rings=12)) for i, ((x, z), (sx, sz)) in enumerate(zip(cs, sg))]
def back(d, S):
    w, h = S; gradient(d, S, "#3f7a8a", "#7ab8a0", "#d8d8a0"); d.ellipse((-w * .3, h * .60, w * .7, h * 1.4), fill="#4a8a6a"); d.ellipse((w * .4, h * .66, w * 1.4, h * 1.5), fill="#3a7a60"); d.rectangle((0, h * .84, w, h), fill="#3a78a8")
picture("bk", tex("go_back", (900, 900), back), 2.4, 2.4, (PX, WY + 1.0, PZ_), d=.02); GSZ = PZ_ - 1.115
SEP = T.flat("go_sepia", "#b8783c", 1., .5); SN = next(n for n in SEP.node_tree.nodes if n.bl_idname == "ShaderNodeMixShader"); o = box("sep", PW + .05, .004, PH_ + .05, (PX, WY + .035, PZ_), SEP, 0); o.visible_shadow = False
# shelf under the picture with a vase and a flower, sconces, clock, side table, curtain
ib("shf", .74, .20, .045, (PX, WY - .10, 1.70), TR, .010, .008); [ib(f"shb{s}", .05, .13, .12, (PX + s * .24, WY - .07, 1.62), TR, .010, .007) for s in (-1, 1)]
VS = (PX + .20, WY - .11, 1.7255); lth("vs", [(0, 0), (.035, 0), (.055, .04), (.045, .09), (.022, .12), (.032, .145), (0, .14)], mk("govs", "#4fb0e0", gloss=.5), VS, .007)
FLO = _em("flo"); FLO.location = (VS[0], VS[1], VS[2] + .13); A(FLO, tubeobj("flst", [V((0, 0, -.06)), V((.004, 0, .06)), V((.0, -.01, .15))], .007, mk("gost", "#3f9a4a"), 0), .005)
for i in range(7): t = TAU * i / 7; q = T.ell(f"flp{i}", (.030, .012, .020), (.036 * math.cos(t), -.018, .15 + .036 * math.sin(t)), mk("gofw", "#ffffff", shade=(.84, .80, .96)), c="noline", seg=16, rings=10); q.rotation_euler = (0, -t, 0); A(FLO, q, .006)
A(FLO, T.ell("flm", (.022, .016, .022), (0, -.030, .15), mk("gofm", "#ffc62e"), c="noline", seg=16, rings=10), .005)
for i, dx in enumerate((-.24, -.06)): lth(f"cd{i}", [(0, 0), (.035, 0), (.012, .015), (.018, .03), (.018, .12 - .03 * i), (0, .12 - .03 * i)], CRE, (PX + dx, WY - .11, 1.7255), .006); T.ell(f"cf{i}", (.013, .013, .028), (PX + dx, WY - .11, 1.7255 + .15 - .03 * i), T.flat("gofl", "#ffd86a", 1.3), c="noline", seg=12, rings=8); glow(f"cg{i}", (PX + dx, WY - .16, 1.88 - .03 * i), .26, "#ffd86a", .35)
for s, x in enumerate((-1.20, 1.18)): ib(f"sc{s}", .09, .05, .20, (x, WY - .02, 2.02), GF, .014, .008); lth(f"sl{s}", [(.045, 0), (.12, .15), (.11, .15), (.035, .01)], T.toon("pc_shade", "#fff0c0", shadow=(.95, .80, .6)), (x, WY - .15, 2.08), .008, None, 28); ir(f"sr{s}", (x, WY - .03, 2.0), (x, WY - .15, 2.07), .014, GF, .006); glow(f"sg{s}", (x, WY - .24, 2.18), .50, "#ffd070", .40)
framed("p2", tex("go_p2", (500, 600), lambda d, S: (gradient(d, S, "#ffd89a", "#e88a6a", "#8a4a7a"), d.polygon([(0, 600), (160, 280), (320, 600)], fill="#5a3a78"), d.polygon([(200, 600), (370, 220), (500, 420), (500, 600)], fill="#7a4a8a"), d.ellipse((330, 70, 430, 170), fill="#fff0b0"))), .44, .54, (.72, WY, 2.75), "#7a4a2a"); framed("p3", tex("go_p3", (500, 500), lambda d, S: (d.rectangle((0, 0, *S), fill="#3a6a8a"), d.ellipse((130, 90, 370, 350), fill="#f0d8a8"), d.rectangle((170, 320, 330, 500), fill="#d8a860"), d.ellipse((190, 40, 310, 130), fill="#8a5a3a"))), .40, .40, (1.62, WY, 2.62), "#c88a3a")
framed("p4", tex("go_p4", (600, 420), lambda d, S: (gradient(d, S, "#8ad0e8", "#e8f0d0"), d.rectangle((0, 280, 600, 420), fill="#4a90c0"), d.polygon([(180, 290), (300, 90), (300, 290)], fill="#fffaf0"), d.polygon([(150, 290), (460, 290), (410, 340), (200, 340)], fill="#a85a3a"))), .56, .40, (-1.38, WY, 2.72), "#c88a3a")
for s in (-1, 1): cloth(f"cu{s}", s * 2.05 - .42, s * 2.05 + .42, WY - .18, .02, 3.5, 4, .045, mk("gocu", "#2f7a8a", shade=(.56, .56, .76)), .010)
pot("pl", (1.52, 1.02, 0), 2.0, "#4fb0e0", "#3aa85a", 10, 4); roundtable("tb", -1.50, .92, .30, .66, "#fff0d8", "#ffbe32"); lth("lp", [(0, 0), (.07, 0), (.03, .03), (.05, .10), (.02, .18), (0, .18)], GF, (-1.50, .92, .663), .007); lth("ls", [(.08, 0), (.19, -.14), (.18, -.14), (.07, -.005)], T.toon("pc_shade", "#fff0c0", shadow=(.95, .80, .6)), (-1.50, .92, .663 + .36), .008, None, 30); glow("lg", (-1.50, .70, .95), .5, "#ffd070", .45)
finish_uv()
# ================================================================ cast
GE = george("ge"); W1, W2, W3_ = lady(0, "w1"), gent(1, "w2"), lady(1, "w3"); TL = Tale(); PT = [T.ell(f"pt{i}", (.026, .010, .018), (0, 0, 0), mk("gofw", "#ffffff"), c="noline", seg=14, rings=10) for i in range(2)]; [_hull(o, .006, taper=0) for o in PT]
XS = (-.72, .0, .72); YS = (.36, .24, .36)
KC = [(853, (PX + .03, -.62, PZ_ + .02), (PX, WY, PZ_ - .01), 47), (878, (PX + .06, -.78, PZ_ + .0), (PX + .01, WY, PZ_ - .02), 47), (900, (PX + .10, -1.25, 2.28), (PX + .05, WY, 2.26), 47), (922, (-.02, -3.35, 1.82), (-.02, WY, 1.70), 47), (946, (.02, -3.50, 1.74), (.02, WY, 1.70), 47), (971, (.16, -3.15, 1.74), (.16, WY, 1.70), 47)]
def anim(f):
    C.ARM_L = .235
    # ---------------- George in the frame: waves "no", straightens his bow tie, then stands still for good
    nw = ss((f - 866) / 6) * (1 - ss((f - 902) / 9)); st = 1 - ss((f - 928) / 9); wv = .075 * math.sin((f - 866) * .62) * nw; GY = WY + .30
    hL, hR = V((.175, -.02, .53)), V((-.175, -.02, .53)); hL = hL.lerp(V((.27 + wv, -.33, .98)), nw); hR = hR.lerp(V((-.27 + wv, -.33, .98)), nw); bt = ss((f - 908) / 6) * (1 - ss((f - 922) / 7)); hL = hL.lerp(V((.055, -.20, .92)), bt); hR = hR.lerp(V((-.055, -.20, .92)), bt)
    ex = pick(f, "smile", (866, "neutral"), (870, "ck_awe") if False else (870, "happy"), (886, "smile"), (926, "smile")); GE.at(PX, GY, 0, GSZ).pose(f if f < 936 else 936, ex, armL=tuple(hL), armR=tuple(hR), head_yaw=.42 * math.sin((f - 866) * .42) * nw, head_tilt=.05 * math.sin((f - 853) * .10) * st, bob=.006 * math.sin((f - 853) * .15) * st, nb=f >= 928, breathe=False)
    SN.inputs[0].default_value = .46 * ss((f - 932) / 14)
    # petals
    for i, o in enumerate(PT):
        t = f - 944 - 11 * i; FLp = V((VS[0] - .02 + .05 * i, VS[1] - .03, VS[2] + .25)); u = clamp(t / 6); show(o, u if t > 0 else 0); o.location = FLp + V((.07 * math.sin(t * .22 + i), -.05 - .002 * t, -.013 * max(0, t - 5))); o.rotation_euler = (t * .1, t * .14, i)
    # ---------------- ear to ear
    def who(a, i, yaw, x, ex, hy=0., nod=0., tilt=0., aL=None, aR=None, bob=0.): a.at(x, YS[i], yaw).pose(f, ex, armL=aL, armR=aR, head_yaw=hy, head_nod=nod, head_tilt=tilt, bob=.008 * math.sin(f * .22 + i * 2) + bob)
    def cup(a, side, x, y, yw, k, rest):          # hand beside the mouth, on the side the camera sees
        q = Matrix.Rotation(D2(yw), 3, "Z") @ V((side * .20, -.23, 0)); return V(rest).lerp(V((x + q.x, y + q.y, 1.04)), k)
    # 1 -> 2 (914-930), 2 -> 3 (930-946), 3 -> us (946-970)
    k1 = ss((f - 908) / 7) * (1 - ss((f - 930) / 7)); k2 = ss((f - 928) / 7) * (1 - ss((f - 947) / 7)); k3 = ss((f - 946) / 7); T_ = lambda k, t0: .018 * math.sin((f - t0) * .9) * k
    y1 = 62 * k1 + 20 * (1 - k1); x1 = XS[0] + .10 * k1; r1 = (x1 - .20, YS[0] - .06, .55); who(W1, 0, y1, x1, pick(f, "smile", (912, "pt_ooh"), (920, "ip_sly"), (931, "cc_whistle"), (936, "laugh"), (956, "grin")), .35 * k1, .05 * k1 + T_(k1, 910), 0, None, cup(W1, -1, x1, YS[0], y1, k1, r1))
    y2 = -12 * (1 - k2) + 62 * k2; x2 = XS[1] + .10 * k2; r2 = (x2 - .19, YS[1] - .06, .55); who(W2, 1, y2, x2, pick(f, "neutral", (917, "bs_huh"), (924, "shock"), (931, "ip_sly"), (948, "laugh"), (960, "grin")), -.40 * k1 + .35 * k2, T_(k2, 930), .10 * k1, None, cup(W2, -1, x2, YS[1], y2, k2, r2), .02 * bump(f, 924, 5))
    y3 = -14 * (1 - k3); x3 = XS[2] - .04 * k3; r3 = (x3 - .19, YS[2] - .06, .55); r3b = (x3 + .19, YS[2] - .06, .55); who(W3_, 2, y3, x3, pick(f, "neutral", (934, "bs_huh"), (942, "tn_awe"), (948, "grin"), (956, "laugh")), -.40 * k2 - .10 * k3, T_(k3, 948), -.10 * k2 + .08 * k3 * math.sin(f * .3), V(r3b).lerp(V((x3 + .34, YS[2] - .18, 1.16 + .05 * math.sin(f * .5))), k3), cup(W3_, -1, x3, YS[2], y3, k3, r3), .02 * bump(f, 942, 5) + .02 * bump(f, 952, 4)); upd()
    # ---------------- the story grows from head to head
    ks = ss((f - 912) / 6); u1 = ss((f - 928) / 8); u2 = ss((f - 944) / 8); p = V((-.50, .10, 1.80)).lerp(V((.16, .02, 1.88)), u1).lerp(V((.56, .0, 2.04)), u2); pop = .10 * bump(f, 934, 4) + .10 * bump(f, 951, 4); k = ks * lerp(lerp(.20, .27, u1), .37, u2) * (1 + pop + .06 * bump(f, 918, 4)); a = (W1, W2, W3_)[0 if f < 932 else 1 if f < 948 else 2]
    on(TL.root, True); h1, h2, h3 = headw(W1, (.10, 0, .33)), headw(W2, (.05, 0, .30)), headw(W3_, (0, 0, .33)); TL.at(p, max(k, .0001), 0 if f < 932 else 1 if f < 949 else 2, f, h1.lerp(h2, u1).lerp(h3, u2))
    if ks <= 0: on(TL.root, False); [show(o, 0) for o in TL.d]
    camk(f, KC, 9 if f > 905 else 7, V((PX, WY, PZ_)) if f < 900 else V((0, .3, 1.5)))
run2(anim)
