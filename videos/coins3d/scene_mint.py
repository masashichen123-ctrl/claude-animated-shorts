# The mint, warm morning light. 460-559 "So the mint got clever. They pressed ridges all the way around."
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl
DOWN, T0, T1_ = 498, 500, 539; CX, CY = .30, -.02; RC = .30; RB, RT = .10, .12; ZB = .56; DX = .19; CZ = ZB + math.sqrt((RC + RB) ** 2 - DX ** 2); ZT = CZ + RC + RT
# ---------------- set: pink stone hall, two tall windows, shelves of coins
YB = 2.1; WL = T.toon("mn_wall", "#ffffff", tex=P.tiles("mn_wall", "#ffb98a", "#d97f62", n=6, size=1024, seed=31, bond=.5, jit=8), shadow=SH); w_ = T.box("wall", (12, .15, 5), (0, YB + .08, 2.5), WL); T.uv_box(w_, 2.4)
f_ = T.box("floor", (14, 9, .1), (0, -1, -.05), T.toon("mn_floor", "#ffffff", tex=P.planks("mn_floorp", "#e0a05c", "#a8683c", 6, joints=True, size=1024), shadow=SH)); T.uv_box(f_, 1.6)
T.box("skirt", (12, .10, .55), (0, YB - .04, .27), T.toon("mn_teal", "#2a8f98", shadow=SH)); T.box("skt", (12, .14, .06), (0, YB - .06, .57), GOLDW); T.box("beam", (12, .5, .32), (0, YB - .2, 3.15), T.toon("mn_beam", "#8f4a34", shadow=SH)); T.box("ceil", (12, 8, .1), (0, -1.5, 4.2), T.toon("mn_cl", "#f6cfa4", shadow=SH)); [T.box(f"cb{i}", (.24, 8, .26), (-4.8 + 1.6 * i, -1.5, 4.0), T.toon("mn_beam", "#8f4a34", shadow=SH)) for i in range(7)]
def sky(d, S):
    w, h = S
    for i in range(48): q = i / 47; d.rectangle((0, h * i / 48, w, h * (i + 1) / 48 + 1), fill=tuple(int(lerp(a, b, q)) for a, b in zip((92, 176, 246), (206, 238, 255))))
    for x, y, r in ((.30, .30, .13), (.46, .27, .17), (.62, .31, .12), (.75, .62, .12), (.90, .60, .15)): d.ellipse((w * (x - r), h * y - w * r * .6, w * (x + r), h * y + w * r * .6), fill="#ffffff")
    d.polygon([(0, h), (0, h * .86), (w * .25, h * .76), (w * .5, h * .86), (w * .8, h * .74), (w, h * .82), (w, h)], fill="#5fb56a")
SKY = tex("mn_sky", (420, 760), sky); FR = T.toon("mn_fr", "#fff1d8", shadow=SH)
for j, x in enumerate((-2.55, -.62, 1.50, 3.4)):
    picture(f"wn{j}", SKY, .82, 1.50, (x, YB - .02, 1.95), c=W, d=.03)
    for s in (-1, 1): T.box(f"wf{j}{s}", (.10, .16, 1.62), (x + s * .45, YB - .05, 1.95), FR); T.box(f"wh{j}{s}", (1.12, .20, .10), (x, YB - .06, 1.95 + s * .79), FR)
    T.box(f"wm{j}", (.05, .08, 1.5), (x, YB - .05, 1.95), FR); [T.box(f"wq{j}{k}", (.84, .08, .05), (x, YB - .05, 1.70 + .5 * k), FR) for k in range(2)]
for j, x in enumerate((-1.58, .44, 2.45)): T.box(f"pil{j}", (.30, .22, 2.9), (x, YB - .10, 1.45), T.toon("mn_pil", "#ffd9ae", shadow=SH)); T.box(f"pib{j}", (.40, .30, .16), (x, YB - .12, 2.92), GOLDW)
# chests and heaps of blank coins
def pile(n, x, y, z, r, m, k=9):
    R_ = random.Random(len(n) * 7 + int(x * 10))
    for i in range(k): a = R_.uniform(0, 6.28); q = r * math.sqrt(R_.random()); o = _cyl(f"{n}{i}", .062, .020, (x + q * math.cos(a), y + q * math.sin(a) * .5, z + .10 * (1 - q / r) + .012 * (i % 3)), m, (R_.uniform(-.6, .6), R_.uniform(-.6, .6), 0)); _hull(o, .006, taper=0)
for j, (x, y) in enumerate(((-1.55, 1.35), (1.62, 1.30))):
    box(f"ch{j}", .74, .46, .42, (x, y, .22), WOODP, .02, c=W); [box(f"chb{j}{s}", .07, .48, .44, (x + s * .24, y, .22), GLD, .01, c=W) for s in (-1, 1)]; pile(f"chp{j}", x, y, .44, .28, SILVER, 14)
box("tb", .80, .42, .06, (1.75, .55, .60), WOODP, .01, c=W); [T.box(f"tbl{sx}{sy}", (.07, .07, .58), (1.75 + sx * .34, .55 + sy * .15, .29), WOODP) for sx in (-1, 1) for sy in (-1, 1)]
for i, (x, n) in enumerate(((1.52, 7), (1.70, 4), (1.90, 9))): [_hull(_cyl(f"tc{i}{k}", .070, .024, (x + .006 * math.sin(k * 5), .52, .645 + .026 * k), SILVER if k % 2 else SILV2), .006, taper=0) for k in range(n)]
# ---------------- the machine
MRED = sf("mach", "#d8393f", gloss=.2); box("mb", 1.16, .56, .10, (CX, .14, .41), MRED, .02, c=W); box("mb2", .98, .46, .37, (CX, .16, .185), sf("mach2", "#a82a3e"), .015, c=W); box("mb3", 1.24, .62, .06, (CX, .14, .03), GOLDW, .01, c=W)
for i in range(5): _hull(_cyl(f"mbr{i}", .022, .02, (CX - .48 + .24 * i, -.145, .41), GLD, (math.pi / 2, 0, 0)), .005, taper=0)
picture("mpl", tex("mn_plate", (420, 200), lambda d, S: (d.rounded_rectangle((6, 6, S[0] - 6, S[1] - 6), 40, fill="#ffe08a", outline="#33244a", width=10), [d.ellipse((60 + i * 100, 60, 140 + i * 100, 140), fill="#dfe5f0", outline="#33244a", width=8) for i in range(3)])), .40, .19, (CX, -.085, .20), c=W, d=.012)
for s in (-1, 1): box(f"po{s}", .11, .13, 1.52, (CX + s * .50, .30, 1.20), MRED, .015, c=W); _hull(T.ell(f"pk{s}", (.075,) * 3, (CX + s * .50, .30, 2.06), GLD, c="noline", seg=20, rings=12), .008, taper=0)
box("bm", 1.18, .17, .15, (CX, .30, 1.90), MRED, .015, c=W); box("bk", .92, .05, .24, (CX, .33, .62), sf("mach2", "#a82a3e"), .01, c=W)
def gear(name, r, n, loc, mat, y=.02):
    P_ = [];
    for i in range(n): a = math.tau * i / n; q = math.tau / n; P_ += [((r if k in (1, 2) else r * .84) * math.cos(a + q * u), (r if k in (1, 2) else r * .84) * math.sin(a + q * u)) for k, u in enumerate((0, .10, .40, .50))]
    e = _em(name); prism(name + "g", P_, y, .05, mat, e, .008); prism(name + "h", oval(0, 0, r * .30, r * .30, 20), y - .05, .02, IRONP, e, .006)
    for k in range(4): a = math.tau * (k + .5) / 4; prism(f"{name}o{k}", oval(r * .56 * math.cos(a), r * .56 * math.sin(a), r * .13, r * .13, 16), y - .05, .003, sf("mach2", "#a82a3e"), e, 0)
    e.location = loc; return e
G1 = gear("g1", .17, 14, (CX - .50, .20, .84), GLD); G2 = gear("g2", .13, 11, (CX - .50 + .13, .20, 1.10), BUTR); G3 = gear("g3", .20, 16, (CX + .52, .20, 1.16), GLD); G4 = gear("g4", .12, 10, (CX + .52 - .02, .20, .855), BUTR)
KX, KY, KZ = CX - .50, -.16, .84; rod("kax", V((KX, .20, KZ)), V((KX, KY + .02, KZ)), .024, IRONP); KR = .105; CRK = _em("crk"); CRK.location = (KX, KY, KZ); o = rod("kar", V((0, 0, 0)), V((KR, 0, 0)), .020, IRONP, c="noline"); A(CRK, o, .007); o = rod("khd", V((KR, .02, 0)), V((KR, -.09, 0)), .025, WOODP, c="noline"); A(CRK, o, .007)
RL = [Coin(f"rl{s}", RB, .075, "cat", "iron", n=20, relief=False, ol=.007, depth=.11) for s in (-1, 1)]; RTP = Coin("rt", RT, .075, "cat", "iron", n=24, relief=False, ol=.007, depth=.11)
for c in (*RL, RTP): q = _cyl(c.root.name + "hb", c.R * .34, .17, (0, 0, 0), GLD, (math.pi / 2, 0, 0)); q.parent = c.root; _hull(q, .006, taper=0); [setattr(b_, "parent", c.root) or setattr(b_, "location", (c.R * .66 * math.cos(k * 2.094), -.076, c.R * .66 * math.sin(k * 2.094))) for k in range(3) for b_ in [_cyl(f"{c.root.name}s{k}", c.R * .13, .006, (0, 0, 0), INKT, (math.pi / 2, 0, 0))]]
for s in (-1, 1): rod(f"rax{s}", V((CX + s * DX, CY, ZB)), V((CX + s * DX, .33, ZB)), .024, IRONP)
YK = _em("yk"); o = rod("yax", V((0, CY, 0)), V((0, .30, 0)), .026, IRONP, c="noline"); A(YK, o, .007); o = box("ybk", .16, .10, .20, (0, .30, .02), GLD, .01); A(YK, o, .008); o = rod("ysc", V((0, .30, .1)), V((0, .30, .75)), .036, IRONP, c="noline"); A(YK, o, .007)
finish_uv()
CO = Coin("co", RC, .055, "cat", n=64, ol=.010, depth=.055); MS = master(); AP = towns("ap", 1, 14); ST = stars(10); SQ = stars(6, "sq", "#ffffff")
ANG = (np.arange(64) * 360 / 64 + 90 / 64) % 360
def anim(f):
    for o in [*ST, *SQ]: show(o, 0)
    w = math.sin(f * .33); dn = max(0, min(1, (f - DOWN + 5) / 5)) ** 2; up = ss((f - 541) / 6); wob = .012 * math.exp(-max(0, f - DOWN) / 3) * math.cos((f - DOWN) * 1.4) * (f >= DOWN)
    zt = ZT + .20 * (1 - dn) + .20 * up + wob; YK.location = (CX, 0, zt)
    u = max(0, min(1, (f - T0) / (T1_ - T0))); turn = 372 * (u * .75 + .25 * ss(u)); s_ = D2(turn); ex = max(0, f - T1_) * .02 * (f > 541); CO.put((CX, CY, CZ), 0, s_); CO.edge(np.clip((turn - ((ANG - 90) % 360) + 4) / 7, 0, 1) if turn > .1 else np.zeros(64), 1)
    for c, s in zip(RL, (-1, 1)): c.put((CX + s * DX, CY, ZB), 0, -s_ * RC / RB)
    RTP.put((CX, CY, zt), 0, -s_ * RC / RT + .12); g = -s_ * 1.6; G1.rotation_euler = (0, g, 0); G2.rotation_euler = (0, -g * 14 / 11 + .15, 0); G3.rotation_euler = (0, g * .8, 0); G4.rotation_euler = (0, -g * .8 * 1.6, 0)
    ca = g - .9; CRK.rotation_euler = (0, ca, 0); hnd = V((KX + KR * math.cos(ca), KY - .055, KZ - KR * math.sin(ca)))
    X, Y = -.62, -.10; idea = ss((f - 475) / 4); rch = ss((f - 487) / 7); ch = ss((f - 543) / 6); think = ss((f - 456) / 3) * (1 - idea)
    hl = V((X + .24, Y - .18, .74)).lerp(V((X + .10, Y - .20, .96 + .008 * w)), think).lerp(V((X + .22, Y - .22, .80)), idea).lerp(hnd, rch).lerp(V((X + .32, Y - .12, 1.16 + .03 * w)), ch)
    hr = V((X - .16, Y - .14, .62)).lerp(V((X - .22, Y - .20, 1.24 + .02 * w)), idea * (1 - rch)).lerp(V((X - .06, Y - .26, .74)), rch).lerp(V((X - .34, Y - .10, 1.12 - .03 * w)), ch)
    wk = rch * (1 - ch); MS.at(X, Y, lerp(46, 14, ch), hop(f, 477, 486, .09) + hop(f, 545, 555, .08)); MS.pose(f, "skeptical" if f < 476 else "gr_awe" if f < 488 else ("grin" if f < 540 else "laugh"), nb=f > 476, armL=hl, armR=hr, lean=.06 + .07 * wk - .05 * math.sin(ca) * wk * (f > T0), head_tilt=.08 * think + .04 * w, head_nod=.05 + .04 * math.sin(ca) * wk, head_yaw=.18 * think)
    AX, AY = 1.13, .02; j = ss((f - 500) / 5); AP.at(AX, AY, -40, hop(f, 547, 557, .08)); AP.pose(f, "bored" if f < 479 else "bs_huh" if f < 499 else "gr_awe" if f < 540 else "dl_joy", armR=V((AX - .16, AY - .18, .60)).lerp(V((AX - .16, AY - .24, .92 + .02 * w)), j).lerp(V((AX - .30, AY - .10, 1.18 + .03 * w)), ch), armL=V((AX + .15, AY - .10, .56)).lerp(V((AX + .10, AY - .24, .90 - .02 * w)), j).lerp(V((AX + .28, AY - .08, 1.18 - .03 * w)), ch), head_tilt=-.05 * w, head_nod=.05)
    burst(ST, f, 478, (X + .02, Y - .1, 1.34), .24, .40, .075, 14); 
    if DOWN <= f < DOWN + 14: burst(ST, f, DOWN, (CX, CY - .1, CZ + RC), .14, .32, .06, 12)
    if f > 541: burst(ST, f, 543, (CX, CY - .1, CZ), .36, .50, .07, 16)
    fk = lambda: V((-.1, -.1, .95)); cams(f, [(460, 0, 508, (-1.15, -5.15, 1.62), (.18, 0, 1.08), 45, (.70, -5.40, 1.20), (.23, 0, 1.08), 45, 1.2, 4.5, fk, .3), (499, 14, 546, (1.02, -2.25, 1.38), (.31, 0, 1.03), 40, (1.12, -2.05, 1.22), (.31, 0, .98), 40, -1.0, 4.5, lambda: V((CX, CY, CZ)), .2), (537, 13, 560, (.30, -5.05, 1.30), (.24, 0, 1.08), 45, (-.35, -5.25, 1.36), (.23, 0, 1.10), 45, -1.4, 4.5, fk, .1)])
def hop(f, a, b, h): u = (f - a) / (b - a); return h * math.sin(math.pi * u) if 0 < u < 1 else 0
KICKS += [(DOWN, .7)]
if __name__ == "__main__": run2(anim)
