# The writer at his desk on a rainy night. 1054-1131 "The writer George Orwell tells us what happened next." (our own bean-head: no portrait)
# 1054 begins in the black ink of the inkwell (the key hole of scene_morning ends in black), 1131 ends on the drawn dial at five o'clock (scene_morning goes on with the real clock at the same size).
import os; os.environ["BLIGHT"] = "ropedesk"
from rbkit import *; from rbkit import _em, _hull, _cyl
WRI, GEO, ORW, TELL, WHAT, NEXT = 1057, 1064, 1075, 1085, 1101, 1112; TT = .74; YB = 1.55
o = flatwall("bk", 5.2, 3.0, planktex("rw_bk", 5.2, 3.0, ("#2f7f86", "#2a747c", "#368a90"), 16, [(3.55, 1.45, 1.0)], 4, True)); o.location += V((-2.6, YB, 0)); fl = T.box("fl", (5.2, 5, .1), (0, -.4, -.05), T.toon("rw_fl", "#ffffff", tex=planktex("rw_flt", 3., 3., ("#8a5a5a", "#7e5052", "#966466"), 12), shadow=(.6, .54, .8), ao=False), c="noline"); T.uv_box(fl, 1.2)
# window with rain, curtains, book shelf
def night_pic():
    def dr(d, S):
        W_, H_ = S; gradient(d, S, "#16245e", "#2c4a8c", "#5a78b0"); R_ = random.Random(3)
        for i in range(7): x = i * W_ / 6 - 60; h = H_ * R_.uniform(.18, .34); d.rectangle((x, H_ - h, x + W_ / 6 + 8, H_), fill="#1a2458", outline="#10163c", width=6); d.rectangle((x + 40, H_ - h * .7, x + 78, H_ - h * .7 + 54), fill="#ffd25a")
    return tex("rw_night", (700, 900), dr)
WX, WZ = -.62, 1.55; sash("wf", WX, WZ, .86, 1.10, mk("rb_wfr", "#ffe2b0", shade=(.72, .60, .76)), None).location.y = YB - .02; pic("wv", night_pic(), .90, 1.14, (WX, YB - .012, WZ), None); RN = []
for i in range(26): q = T.ell(f"rn{i}", (.0045, .003, .035), O_, T.flat("rw_rn", "#cfe4ff"), c="noline", seg=8, rings=6); q.visible_shadow = False; RN.append((q, random.Random(i).random(), random.Random(i + 90).random()))
for t in (-1, 1): cloth(f"cu{t}", *sorted((WX + t * .66, WX + t * .40)), YB - .12, WZ - .72, WZ + .72, 2, .030, mk("rw_cur", "#e2703a", shade=(.62, .46, .66)), .008)
A(None, rod("cur", V((WX - .78, YB - .12, WZ + .73)), V((WX + .78, YB - .12, WZ + .73)), .020, WOODD, c="noline"), .006)
for j, z in enumerate((1.18, 1.68, 2.18)): ib(f"sh{j}", 1.15, .28, .05, (.92, YB - .15, z), WOODK, .01, .008); books(f"bk{j}", .40, 1.40, YB - .17, z + .025, ("#e2503a", "#ffc23a", "#3f8fd8", "#8a55c0", "#2fa86a", "#ff8a4a"), j + 2, .20, (.24, .36))
# desk
ib("dt", 2.30, .66, .07, (0, -.19, TT - .036), WOODL, .015, .011); ib("df", 2.16, .05, .50, (0, -.42, TT - .32), WOODK, .01, .009); [ib(f"dd{s}", .62, .03, .20, (s * .70, -.455, TT - .20), WOODL, .010, .008) for s in (-1, 1)]; [A(None, T.ell(f"dk{s}", (.030, .026, .030), (s * .70, -.485, TT - .20), GLD, c="noline", seg=16, rings=10), .006) for s in (-1, 1)]; [ib(f"dl{s}", .10, .56, TT - .08, (s * 1.05, -.19, (TT - .08) / 2), WOODK, .01, .009) for s in (-1, 1)]
ib("cs0", .50, .40, .075, (0, .375, .705), mk("rw_cush", "#d8503f", shade=(.60, .44, .66)), .025, .009); ib("cs1", .52, .42, .05, (0, .375, .640), WOODK, .01, .008); [ib(f"cs2{s}", .05, .05, 1.16, (s * .25, .60, .58), WOODK, .01, .008) for s in (-1, 1)]; [ib(f"cs3{i}", .56, .035, .09, (0, .60, z), WOODL, .01, .008) for i, z in enumerate((.92, 1.12))]
# lamp with a green shade
e = _em("lmp"); e.location = (.62, -.06, TT); A(e, lathe("lm0", [(0, 0), (.115, 0), (.115, .02), (.03, .045), (.022, .36), (0, .36)], GLD, "noline", 32), .007); A(e, lathe("lm1", [(.065, .54), (.090, .54), (.205, .38), (.195, .365), (.075, .515)], mk("rw_sh", "#2fae6a", shade=(.52, .54, .72), gloss=.4), "noline", 40, smooth=False), .008); A(e, T.ell("lm2", (.055, .055, .06), (0, 0, .40), T.flat("rb_lamp", "#ffe08a", 1.12), c="noline", seg=20, rings=12), 0); LG = glow("lg", (.62, .22, TT + .36), .70, "#ffdf8a", .46); LF = glow("lf", (.52, -.24, TT + .008), (.52, .32), "#ffe9a0", .42, flat=True)
for i, (c, w) in enumerate((("#e2503a", .30), ("#3f8fd8", .27), ("#ffc23a", .29))): ib(f"st{i}", w, .22, .055, (-.80 + .012 * i, -.04, TT + .029 + .060 * i), mk("bk" + c[1:], c), .010, .007); ib(f"su{i}", w - .02, .20, .034, (-.80 + .012 * i + .016, -.046, TT + .029 + .060 * i), CRE, .004, 0)
cu = _em("cup"); cu.location = (-.80, -.04, TT + .178); A(cu, lathe("cu0", [(0, 0), (.045, 0), (.062, .03), (.066, .10), (.058, .10), (.054, .035), (0, .03)], mk("rw_cup", "#fff4e0", shade=(.78, .74, .92), gloss=.4), "noline", 32, smooth=True), .006); A(cu, torus("cu1", .030, .008, (-.078, 0, .055), X90, mk("rw_cup", "#fff4e0"), c="noline", seg=20, rs=8), .004); ST = puffs("ste", 3, "#eaf4ff")
# inkwell, pen, pad
IX, IY = .29, -.17; iw = _em("ink"); iw.location = (IX, IY, TT); A(iw, lathe("iw0", [(0, 0), (.075, 0), (.080, .02), (.070, .075), (.036, .090), (.038, .108), (.029, .108), (.028, .080), (0, .080)], mk("rw_ink", "#5a6ad8", shade=(.56, .54, .80), gloss=.6), "noline", 40, smooth=True), .007); q = T.cyl("iw1", .0285, .004, (0, 0, .096), T.flat("rw_blk", "#08070f"), c="noline", seg=32); q.parent = iw
PE = _em("pen"); A(PE, lathe("pe0", [(0, .0), (.004, .012), (.010, .05), (.0135, .06), (.0135, .22), (.009, .24), (0, .242)], mk("rw_pen", "#d8303a", shade=(.62, .42, .64), gloss=.5), "noline", 20, smooth=True), .0045); A(PE, lathe("pe1", [(0, -.002), (.0035, .010), (.0095, .048), (0, .05)], GLD, "noline", 14, smooth=True), .003)
PW, PH = .36, .46; DR = .125
def page(d, S):
    W_, H_ = S; q = W_ / PW; d.rectangle((0, 0, W_, H_), fill="#fff6dc"); cx, cy = W_ / 2, H_ * .44; I_ = "#2a1a30"; r = DR * q
    d.ellipse((cx - r * 1.17, cy - r * 1.17, cx + r * 1.17, cy + r * 1.17), outline=I_, width=int(r * .055)); d.ellipse((cx - r * 1.02, cy - r * 1.02, cx + r * 1.02, cy + r * 1.02), outline=I_, width=int(r * .035))
    for i in range(12): a = TAU * i / 12; r0, r1 = (.72, .90) if i % 3 == 0 else (.80, .90); d.line((cx + r * r0 * math.sin(a), cy - r * r0 * math.cos(a), cx + r * r1 * math.sin(a), cy - r * r1 * math.cos(a)), fill=I_, width=int(r * (.060 if i % 3 == 0 else .036)))
    for h, L, w in ((5 / 12, .50, .116), (0., .78, .080)):
        a = TAU * h; u = np.array((math.sin(a), -math.cos(a))); v = np.array((math.cos(a), math.sin(a))) * r * w / 2; p0 = np.array((cx, cy)) - u * r * .12; p1 = np.array((cx, cy)) + u * r * L; d.polygon([tuple(p0 - v), tuple(p1 - v), tuple(p1 + v), tuple(p0 + v)], fill=I_)
    k = r * .075; d.ellipse((cx - k, cy - k, cx + k, cy + k), fill="#c8503a")
    for i in range(4): y = H_ * (.80 + .045 * i); P_ = [(W_ * .12 + j * W_ * .76 / 60 * (1 if i < 3 else .55), y + 9 * math.sin(j * 1.35 + i) * (1 if j % 9 else 0)) for j in range(61)]; d.line(P_, fill=I_, width=7, joint="curve")
PD = _em("pad"); ib("pd0", PW + .03, .020, PH + .03, (0, .014, 0), mk("rw_pad", "#c8503a", shade=(.62, .44, .64)), .008, .008, PD); ib("pd1", PW, .010, PH, (0, -.001, 0), CRE, .003, .004, PD); pic("pd2", tex("rw_page", (1440, 1840), page), PW - .006, PH - .006, (0, -.0085, 0), PD, em=1.0); PD.rotation_mode = "QUATERNION"
WR = writer(); hands = None; finish_uv()
ZC_ = .06 * PH; DD = .51 * DR / .225 * math.tan(D2(17)) / math.tan(D2(17))
PEND = V((.0, -.42, .995))
KC = [(1054, (IX - .030, IY - .035, TT + .150), (IX - .011, IY - .009, TT + .096), 16), (1057, (IX - .04, IY - .16, TT + .28), (IX - .01, IY + .02, TT + .10), 30), (1063, (.10, -1.50, 1.38), (.05, .15, 1.14), 41), (1077, (.05, -1.95, 1.30), (.0, .25, 1.10), 41), (1096, (-.08, -1.90, 1.28), (-.02, .2, 1.06), 41), (1111, (-.03, -1.85, 1.32), (.0, .0, 1.13), 40), (1121, (.0, -1.20, 1.10), (.0, -.42, 1.03), 38), (1131, (.0, -.42 - DD, .995 + ZC_), (.0, -.42, .995 + ZC_), 34)]
def anim(f):
    C.ARM_L = .27
    dip = 1 - e2(f, 1056, 1063); wr = e2(f, 1078, 1084) * (1 - e2(f, 1099, 1103)); up = e2(f, 1102, 1112); flat = V((-.02, -.21, TT + .030)); pc_ = flat.lerp(PEND, up) + V((0, -.05, .10)) * math.sin(math.pi * up)
    a = D2(90) * (1 - ss(up * 1.05 if up < .95 else 1)); sp = Matrix.Rotation(-a, 3, "X") if up > 0 else Matrix.Rotation(-D2(90), 3, "X"); wob_ = .02 * math.sin(f * .5) * up * (1 - e2(f, 1112, 1118)); PD.rotation_quaternion = (Matrix.Rotation(wob_, 3, "Y") @ sp).to_quaternion(); PD.location = pc_
    ex = pick(f, "neutral", (WRI + 3, "bs_huh"), (GEO - 1, "ip_sly"), (ORW - 1, "happy"), (1082, "tn_down"), (WHAT - 2, "cr_peek"), (NEXT - 4, "ip_sly"))
    p_ink = V((IX, IY, TT + .090)); p_mid = V((.27, -.12, TT + .34 + .02 * math.sin(f * .3))); t = (f - 1078); p_wr = V((-.02 + .09 * math.sin(t * .75), -.18 - .012 * (t % 9) / 9 - .05 * lin(f, 1078, 1100), TT + .046 + .008 * abs(math.sin(t * 1.5)))); tip_ = p_ink.lerp(p_mid, 1 - dip).lerp(p_wr, wr); tip_ = tip_.lerp(V((.36, -.10, TT + .36)), up); axis = V((.30, .25, .92)).normalized(); PE.rotation_mode = "QUATERNION"; PE.rotation_quaternion = axis.to_track_quat("Z", "Y"); PE.location = tip_; hR_ = tip_ + axis * .105 + V((.0, .014, -.004))
    hold_ = PD.location + PD.rotation_quaternion @ V((-(PW / 2 + .012), .010, -.10 if up > .5 else -.02 - .08 * up)); rest = V((-.26, -.12, TT + .045)); hL = rest.lerp(hold_, e2(f, 1097, 1102))
    WR.at(0, .33, 0, .19).pose(f, ex, armL=hR_, armR=hL, lean=.10 + .10 * wr + .06 * up, head_nod=.10 * dip + .24 * wr - .05 * bump(f, ORW + 1, 5) + .10 * e2(f, 1104, 1112), head_yaw=-.10 * dip + .04 * math.sin(f * .2) - .05 * wr, head_tilt=.10 * e2(f, GEO - 2, GEO + 4) * (1 - e2(f, 1078, 1084)) - .10 * up, nb=ex in ("happy", "cr_peek"), legs=((.09, 0, -.1), (-.09, 0, -.1)), poles={"L": (.6, -.1, -.3), "R": (-.6, -.1, -.3)})
    for q, a_, b_ in RN: u = (b_ + f * .055 + a_ * 3) % 1; q.location = (WX - .42 + .84 * a_ + .03 * u, YB - .030, WZ + .52 - 1.04 * u); show(q, 1); q.scale = (1, 1, 1)
    nopuff(ST)
    for i, o in enumerate(ST): u = ((f + i * 14) % 42) / 42; o.location = (-.80 + .02 * math.sin(u * 6 + i), -.04, TT + .30 + .26 * u); show(o, .032 * math.sin(math.pi * u ** .7)); o.rotation_euler = (0, i, u)
    k = 1 + .02 * math.sin(f * .4); LG.scale = (.70 * k,) * 3; camk(f, KC, 7, p_ink if f < 1060 else WR.ch.head.matrix_world.translation if f < 1106 else PD.location)
run2(anim)
