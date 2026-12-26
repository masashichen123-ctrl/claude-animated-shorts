# The office corridor, year after year. Frames 413-563: "For years, he showed it to everybody at work. And everybody said, nice. But for WHAT?"
import os; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl
YW = 1.15; WHAT = 536; XE = 6.0; CO = [1.18, 3.08, 4.98]; WC = [.22, 2.13, 4.03, 5.93]; WW, Z0, Z1 = .98, 1.28, 2.42
light((-.30, .80, -.55)) if "light" in globals() else None
# ---------------- set
WL = ttex("cow", tex("sn_cow", (1024, 1024), lambda d, S: (d.rectangle((0, 0, *S), fill="#ff8a6a"), [d.rectangle((i * 128 + 54, 0, i * 128 + 74, 1024), fill="#ff9c7c") for i in range(8)])))
def fl(d, S):
    d.rectangle((0, 0, *S), fill="#7a68d8")
    for i in range(-1, 5):
        for j in range(-1, 5): x, y = i * 256, j * 256; d.polygon([(x + 128, y + 12), (x + 244, y + 128), (x + 128, y + 244), (x + 12, y + 128)], fill="#9484ee")
FL = ttex("cof", tex("sn_cof", (1024, 1024), fl)); TR = mt("cotr", "#fff0cf"); DAD = ttex("cod", tex("sn_cod", (1024, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#3a56c8"), [d.rounded_rectangle((i * 256 + 26, 50, i * 256 + 230, 462), 16, fill="#4767dd", outline="#2f479f", width=8) for i in range(4)])))
wall("w", -3.2, 10.0, YW, 4.4, WL, 1.6, tuple((x - WW / 2, x + WW / 2, Z0, Z1) for x in WC)); floor("fl", -3.2, 10.0, -6, YW + .1, FL, 1.5); o = T.box("da", (13.2, .07, .86), (3.4, YW, .42), DAD, c="noline"); T.uv_box(o, 1.6); strip("ra", -3.2, 10., YW, .88, .08, .13, TR); strip("sk", -3.2, 10., YW, .06, .16, .13, TR); strip("co", -3.2, 10., YW, 3.35, .16, .22, TR)
def tree(d, S, k):
    w, h = S; grad(d, S, *(("#7fc4ff", "#e6f6ff"), ("#2f8ff0", "#bfe6ff"), ("#ffb36a", "#ffe6b8"), ("#8fa8d8", "#e8eefc"))[k]); r = random.Random(k + 2); g = ("#8fdc6a", "#4fc05a", "#e0a04a", "#ffffff")[k]; d.ellipse((-w * .4, h * .74, w * 1.4, h * 1.8), fill=g)
    if k == 1: d.ellipse((w * .70, h * .06, w * .92, h * .06 + w * .22), fill="#fff09a")
    d.line((w * .5, h * .86, w * .5, h * .45), fill="#7a4a3a", width=int(w * .06)); [d.line((w * .5, h * y, w * x, h * (y - .16)), fill="#7a4a3a", width=int(w * .028)) for x, y in ((.30, .60), (.70, .56), (.40, .48), (.62, .46))]
    if k < 3:
        c = (("#ffb3d2", "#ff8fbe"), ("#2fa84f", "#48c266"), ("#ff8a2e", "#e8542e"))[k]
        for i in range(26): a = i * 2.4; q = math.sqrt(i / 26); x, y, z = w * (.5 + .30 * q * math.cos(a)), h * (.36 + .20 * q * math.sin(a)), w * r.uniform(.07, .11); d.ellipse((x - z, y - z, x + z, y + z), fill=c[i % 3 == 0])
    else: [d.line((w * .5, h * y - 9, w * x, h * (y - .16) - 9), fill="#ffffff", width=int(w * .018)) for x, y in ((.30, .60), (.70, .56), (.40, .48), (.62, .46))]; d.ellipse((w * .10, h * .70, w * .30, h * .70 + w * .20), fill="#ffffff"); d.ellipse((w * .135, h * .625, w * .265, h * .625 + w * .13), fill="#ffffff"); d.polygon([(w * .20, h * .665), (w * .20, h * .685), (w * .13, h * .68)], fill="#ff8a2e")
FLK = []
for k, x in enumerate(WC):
    picture(f"sky{k}", tex(f"sn_sea{k}", (640, 760), lambda d, S, k=k: tree(d, S, k)), 1.5, 1.72, (x, YW + .55, 1.86)); frame(f"wf{k}", x - WW / 2, x + WW / 2, Z0, Z1, YW, TR, 1, 0)
    for i in range(7 if k != 1 else 0): q = T.ell(f"fk{k}{i}", ((.024, .008, .016), 0, (.030, .008, .018), (.018, .018, .018))[k], (0, 0, 0), T.flat("fk" + "abcd"[k], ("#ff8fbe", 0, "#e8542e", "#ffffff")[k]), c="noline", seg=12, rings=8); q.visible_shadow = False; FLK.append((q, k, i))
DM = mt("cdoor", "#22a8a0"); DP_ = mt("cdoorp", "#3cc4ba")
for i, x in enumerate((*CO, 6.90)):
    hb(f"dr{i}", .74, .08, 2.06, (x, YW - .02, 1.0), DM, .012, .008); hb(f"drp{i}", .50, .03, .62, (x, YW - .062, .55), DP_, .012, .005); hb(f"drq{i}", .50, .03, .72, (x, YW - .062, 1.50), T.toon(f"dgl", "#ffeeb0", shadow=SH), .012, .005); o = lattice(f"drf{i}", ((x - .48, x - .37), (x + .37, x + .48)), ((-.04, .0), (2.03, 2.14)), YW - .10, YW + .04, TR, c="noline"); _hull(o, .008, taper=0); lth(f"drk{i}", [(0, 0), (.032, .01), (.032, .04), (0, .05)], GLD, (x + .29, YW - .055, .98), .006, None, 20, rot=X90)
for i, x in enumerate((.70, 3.55, 5.45)): pot(f"pl{i}", (x - .02, YW - .22, 0), 1.05, ("#ffc23a", "#ff6fae", "#ffc23a")[i], "#23a85a", 9, i + 2)
WCL = _em("wc"); WCL.location = (2.55, YW - .24, 0); hb("wca", .30, .28, .78, (0, 0, .37), mt("wcm", "#e8ecfa"), .02, .009, WCL); lth("wcb", [(0, .74), (.06, .74), (.07, .80), (.125, .86), (.125, 1.12), (.10, 1.15), (0, 1.15)], mt("wcw", "#6fc8ff", gloss=.7), ol=.008, par=WCL); hb("wct", .10, .05, .05, (0, -.15, .62), mt("wcr", "#e8352f"), .008, .005, WCL)
for i, x in enumerate((.70, 2.60, 4.50, 6.45)): pendant(f"pd{i}", (x, .10, 2.80), 2.2, "#3a56c8", 1.1)
RUG = hb("rug", 11.4, .86, .03, (3.6, -.10, -.006), mt("rug", "#e2466a"), .004, .008); hb("rug2", 11.2, .62, .02, (3.6, -.10, .004), mt("rugb", "#ffb36a"), .004, 0)
FZ = .014
finish_uv()
# ---------------- cast, the board with the car
SP = spencer(); CL = [colleague(i, f"co{i}") for i in range(4)]; CAR = Car("car", .92); BRD = _em("brd"); BRD.rotation_mode = "QUATERNION"; hb("brb", .40, .17, .030, (0, 0, 0), mt("pltw", "#ffb14a"), .006, .007, BRD); PAD_ = goopad("pg", .062, .016); PAD_.rotation_mode = "QUATERNION"; STRD = [Drip(f"sd{i}") for i in range(2)]; PF = puffs(6); WD, WP = Wipe("wd", "door", (-1., 0.), 0.), Wipe("wp", "song", (-1., .25), .15)
QS = [Q_ for Q_ in ()]
def sx(f): return key(f, (400, -1.05), (416, .10), (430, .86), (440, 1.36), (452, 2.62), (462, 3.22), (474, 4.50), (483, 5.10), (497, XE), e=lambda u: u)
def sm(fn, f, n=5): return sum(fn(f + i) for i in range(-n, n + 1)) / (2 * n + 1)
GOALS = [(1.18, .56, 5.31, .16, 443, 503), (3.08, .56, 5.60, .72, 465, 507), (4.98, .56, 6.42, .74, 486, 512), (6.95, .56, 6.69, .14, 488, 502)]
K_ = [(411, (-.25, -2.55, 1.36), (.10, .2, 1.18), 48), (424, (.95, -2.62, 1.36), (.95, .2, 1.16), 48), (440, (1.75, -2.62, 1.34), (1.62, .2, 1.15), 48), (456, (3.15, -2.68, 1.33), (3.05, .2, 1.15), 48), (474, (4.85, -2.95, 1.36), (4.75, .2, 1.17), 48), (496, (6.00, -4.05, 1.55), (5.98, .2, 1.18), 48), (518, (6.02, -3.98, 1.52), (6.00, .2, 1.14), 48), (532, (6.05, -3.86, 1.48), (6.00, .1, 1.10), 48), (548, (6.02, -3.58, 1.40), (6.00, .1, 1.04), 48), (565, (6.02, -3.50, 1.36), (6.00, .1, 1.00), 48)]
def anim(f):
    w = math.sin(f * .33); [show(o, 0) for o in PF]; [d.off() for d in STRD]
    for o, k, i in FLK: u = (f * (.011, 0, .013, .009)[k] + i / 7 + i * .13) % 1; o.location = (WC[k] + .42 * math.sin(i * 2.7) + .05 * math.sin(f * .1 + i), YW + .40, lerp(2.60, 1.10, u)); o.rotation_euler = (0, f * .15 + i, 0)
    # ---------------- Spencer on his endless way
    x = sm(sx, f); d = x + 1.05; sp = min(1, (sm(sx, f + 1) - x) / .035); near = max(max(0, 1 - abs(x - c + .02) / .62) for c in CO); near = ss(near * 1.5); stop = ss((f - 490) / 10); wh = ss((f - WHAT + 1) / 5); sag = ss((f - 543) / 10)
    yaw = lerp(lerp(60, 70, near), -2, stop); ex = pick(f, "smile", (424, "tn_glad"), (446, "smile"), (454, "dl_joy"), (468, "smile"), (477, "tn_glad"), (492, "nervous"), (503, "rm_adore"), (514, "dl_joy"), (531, "smile"), (WHAT + 1, "pt_ooh"), (543, "tn_down"), (551, "bs_beg"))
    SP.at(x, -.10, yaw); up = .05 * near + .06 * ss((f - 500) / 8) * (1 - ss((f - 540) / 8)); fw = -.27 - .04 * near; bz = .84 + up + .010 * math.sin(d * math.tau / .60 * 2) * (1 - stop) - .08 * sag; tl = .06 * math.sin(f * .19) * (1 - wh)
    bl, br = (SP.w((s * .165, fw, bz + s * .165 * tl)) for s in (1, -1)); kw = dict(expr=ex, armL=bl, armR=br, head_yaw=.22 * near * (1 - stop) - .30 * (1 - near) * (1 - stop) + .30 * math.sin((f - 503) * .30) * ss((f - 503) / 5) * (1 - ss((f - 528) / 5)), head_nod=-.04 * near + .22 * sag + .05 * wh, head_tilt=.05 * math.sin(f * .13), nb=True, squash=1 - .06 * wh * (1 - ss((f - WHAT - 5) / 8)) - .05 * sag)
    if sp > .02: walk(SP, f, x, -.10, yaw, d, ss(sp), .30, z_=0, **kw) if False else walk(SP, f, x, -.10, yaw, d, ss(sp), .30, **kw)
    else: SP.pose(f, lean=.10 * sag, **kw)
    SP.ch.root.location.z = FZ; bpy.context.view_layer.update(); L_, R__ = SP.ch.hand_world("L"), SP.ch.hand_world("R"); c = (L_ + R__) / 2; fwd = Matrix.Rotation(SP.yaw, 3, "Z") @ V((0, -1, 0)); c = c + fwd * .075; q = Euler((0, 0, SP.yaw)).to_quaternion() @ Euler((0, -tl, 0)).to_quaternion(); BRD.location = c; BRD.rotation_quaternion = q
    # ---------------- the car hangs under the board ... until WHAT
    F0 = 541; sw = .10 * math.sin(f * .40) * (1 - stop * .5); hang = c - V((0, 0, .015 + .010 + Car.H * .92))
    if f < F0: gv = ss((f - WHAT) / 5); p = hang - V((0, 0, .045 * gv)); cq = q @ Euler((0, sw * .6 + .22 * gv, 0)).to_quaternion(); ks = 1
    else: t = f - F0; z0 = hang.z - .045; u = min(1, t / 6.); bo = .05 * abs(math.sin((t - 6) * math.pi / 5)) * math.exp(-(t - 6) / 3) if t > 6 else 0; p = V((XE + .0, -.10 - .27 - .075 - .02 * u, lerp(z0, FZ + .006, u ** 1.9) + bo)); cq = Euler((0, .22 * (1 - u) + 4 * bo * (t % 5 - 2) * .1, SP.yaw)).to_quaternion(); ks = 1 - .16 * bump(f, F0 + 7, 3)
    CAR.root.location = p; CAR.root.rotation_quaternion = cq; CAR.root.scale = (.92 * ks ** -.5, .92 * ks ** -.5, .92 * ks); [setattr(o, "rotation_euler", (0, f * .12, 0)) for o in CAR.w]; M = Matrix.Translation(p) @ cq.to_matrix().to_4x4(); PAD_.location = M @ V((.017, 0, Car.H * .92 + .002)); PAD_.rotation_quaternion = cq
    if WHAT < f < F0 + 2:
        for i, s in enumerate(STRD): a_ = c + V((-.03 + .06 * i, -.01, -.014)); b_ = M @ V((-.02 + .06 * i, 0, Car.H * .92 + .006)); s.link(a_, b_, .013, .013, 0, max(.16, 1 - (a_ - b_).length * 9))
    elif F0 + 2 <= f < F0 + 11: [s.hang(c + V((-.03 + .06 * i, -.01, -.012)), .06 * (1 - ss((f - F0 - 2) / 8)) + .0041, .010) for i, s in enumerate(STRD)]
    if F0 + 7 <= f < F0 + 22: pose_puffs(PF, V((XE, -.30, .08)), .30, (f - F0 - 7) / 14, .02)
    # ---------------- the colleagues: they look, nod, come along, shrug
    for i, (a, (x0, y0, x1, y1, t0, t1)) in enumerate(zip(CL, GOALS)):
        u = max(0., min(1., (f - t0) / (t1 - t0))); W0, W1 = V((x0, y0, 0)), V((x1, y1, 0)); L = (W1 - W0).length; v = u + .06 * math.sin(math.tau * u) * -1; p_ = W0.lerp(W1, v); m = min(ss((f - t0) / 4), 1 - ss((f - t1 + 1) / 4)); dr = math.degrees(math.atan2(W1.x - W0.x, -(W1.y - W0.y)))
        rel = x - x0 if i < 3 else 9; see = ss(1.6 * (1 - abs(rel + .05) / .75)) if i < 3 and f < t0 + 4 else 0; there = ss((f - t1) / 5); face_ = (24, 14, -12, -24)[i]; rest = (-34, -34, -34, 18)[i]
        ya = lerp(lerp(rest, -8 if rel < .1 else 30, see), dr, ss((f - t0 + 3) / 6)); ya = lerp(ya, face_, ss((f - t1 + 5) / 7)); a.at(p_.x, p_.y, ya); nice = ss((f - 512 - i) / 4) * (1 - ss((f - 531) / 3)); wh_ = ss((f - WHAT + 1 - .5 * i) / 4)
        ex = (pick(f, "bored" if i != 1 else "neutral", (WHAT - 106 + 0 if i == 0 else (450, 473, 999)[i - 1] if i else 0, ("tn_awe", "bs_huh", "gr_awe", "neutral")[i]), (t0 - 3 if i < 3 else 486, "happy"), (t0 + 6, "smile"), (511, "grin"), (WHAT - 4, "smile"), (WHAT - 1 + i % 2, ("pt_huh", "rm_puzzle", "confused", "bs_huh")[i])))
        nodv = .16 * math.sin((f - 512 - i) * .75) * nice + .14 * see * abs(math.sin(f * .45 + i)) + .10 * wh_; hl, hr = a.w((.185, -.05, .55)), a.w((-.185, -.05, .55)); hl2 = a.w((.27, -.17, .98 + .03 * math.sin(f * .5 + i))); side = i % 2 == 0
        hr = hr.lerp(a.w((-.20, -.27, .98 + .02 * math.sin(f * .6 + i))), nice); shrug = wh_; hl = hl.lerp(a.w((.31, -.15, .93 + .02 * w)), shrug); hr = hr.lerp(a.w((-.31, -.15, .93 + .02 * w)), shrug); hk = dict(armL=hl, armR=hr) if m < .5 or nice + wh_ > 0 else {}
        hy = lerp((.25 if rel < 0 else -.25) * see, 0, ss((f - t0) / 5)) + (.30, .22, -.22, -.30)[i] * there; kw = dict(expr=ex, head_yaw=hy, head_nod=nodv, head_tilt=(.10, -.12, .12, -.10)[i] * wh_ + .03 * math.sin(f * .11 + i), squash=1 + .05 * bump(f, WHAT + 1 + i % 2, 4))
        if m > .01: walk(a, f, p_.x, p_.y, ya, L * v, m, .30, **{**kw, **hk})
        else: a.pose(f, lean=.10 * see + .16 * wh_, **kw, **(hk or dict(armL=hl, armR=hr)))
    camk(f, K_, 6, V((x, -.1, 1.1))); WD.set(f, 413); WP.set(f, 564)
KICKS += [(WHAT + 1, .7), (548, .35)]
if __name__ == "__main__": run2(anim)
