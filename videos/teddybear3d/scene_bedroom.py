# The kid's bedroom in the evening. 0-120 "Why is it called a teddy bear? Because a president said no." and 1159-1200 "Now, ask your bear." (1200 runs into 0)
# 91-110 everything stands still at his "no"; then the leaves of the wardrobe cover the lens and scene_forest goes on.
import os, sys; os.environ["BLIGHT"] = "evening"
from tkit import *; from tkit import _em, _hull, _cyl, _solid
F0, F1 = 0, 120; SHRUG, RAT, BURST, STEP, NO, GO_ = 40, 48, 62, 66, 91, 110
YB = 1.25; BT = .50; WX, WW, WY = 1.62, .92, .42
WL = tex("bd_wall", (1024, 1024), lambda d, S: (wallpaint(d, S, "#5a5ac8", "#6464d2", None, 8), [d.polygon([(x + r * (1 if k % 2 == 0 else .45) * math.sin(math.pi * k / 5), y - r * (1 if k % 2 == 0 else .45) * math.cos(math.pi * k / 5)) for k in range(10)], fill="#ffe08a") for i in range(4) for j in range(4) for x, y, r in ((128 + 256 * i, 100 + 256 * j + 128 * (i % 2), 20),)]))
FL = tex("bd_floor", (1024, 1024), lambda d, S: [(d.rectangle((0, i * 128, 1024, i * 128 + 127), fill=("#c07a5a", "#b46e50", "#ba7455")[i % 3]), d.rectangle((0, i * 128, 1024, i * 128 + 7), fill="#74403c")) for i in range(8)])
CRM = mk("bdcr", "#fff0dc", shade=(.70, .62, .86)); WD = mk("bdwd", "#d8783c", shade=(.62, .46, .70)); WD2 = mk("bdwd2", "#ee9650", shade=(.66, .48, .70)); room("bd", -4, 5, YB, 4.2, WL, FL, CRM, mk("bdtr", "#ff9a5a", shade=(.66, .48, .68)), .78, 1.6, 1.7)
def night(d, S):
    gradient(d, S, "#2a2a78", "#5a4aa8", "#f08a8a"); w, h = S; d.ellipse((w * .52, h * .12, w * .52 + 130, h * .12 + 130), fill="#fff4c0"); d.ellipse((w * .52 + 34, h * .12 - 14, w * .52 + 152, h * .12 + 104), fill="#30307e"); [d.ellipse((w * x - 5, h * y - 5, w * x + 5, h * y + 5), fill="#ffffff") for x, y in ((.12, .10), (.28, .24), (.40, .08), (.16, .40), (.88, .44), (.62, .50))]; R = random.Random(2); x = 0
    while x < w: q = R.uniform(60, 100); t = h * R.uniform(.62, .80); d.rectangle((x, t, x + q, h), fill="#3a3078"); [d.rectangle((x + 12 + 26 * i, t + 14 + 32 * j, x + 26 + 26 * i, t + 30 + 32 * j), fill="#ffd87a") for i in range(int(q // 27)) for j in range(6) if R.random() < .6]; x += q
window("bw", -.10, 2.05, 1.02, 1.12, YB, tex("bd_night", (640, 700), night), CRM, 1.15, 1, 1)
for s in (-1, 1): cloth(f"bc{s}", -.10 + s * .80 - .20, -.10 + s * .80 + .20, YB - .20, 1.05, 2.82, 3, .035, mk("bdcu", "#ff6f91", shade=(.62, .46, .72)))
ir("bcr", (-1.25, YB - .20, 2.85), (1.02, YB - .20, 2.85), .022, GOLD)
# string of lights
LC = ("#ffd84a", "#ff7a8a", "#6fd8ff", "#8ae88a"); LT = Tube("wire", 80, .008, mk("wire", "#3a2f5a"), .003); wz = lambda x: 3.06 - .16 * abs(math.sin((x + 1.9) * 2.1)); LT.set([(lerp(-1.9, 2.6, i / 79), YB - .10, wz(lerp(-1.9, 2.6, i / 79))) for i in range(80)]); BLB = []
for i in range(15): x = -1.75 + .29 * i; c = LC[i % 4]; o = T.ell(f"lb{i}", (.036, .036, .048), (x, YB - .12, wz(x) - .055), flatm("lbm" + c[1:], c, 1.35), c="noline", seg=16, rings=10); _hull(o, .006, taper=0); o.visible_shadow = False; g = glow(f"lbg{i}", (x, YB - .14, wz(x) - .05), .17, c, .40); BLB.append((o, g))
# bed: frame, mattress, patchwork quilt, headboard, pillow
def quilt(d, S):
    n, m = 8, 4; w, h = S; q = w / n; C_ = ("#ff7a8a", "#ffc94a", "#5ac0f0", "#7ad08a", "#b88af0", "#ff9a5a")
    for i in range(n):
        for j in range(m): x, y = i * q, j * h / m; d.rectangle((x, y, x + q, y + h / m), fill=C_[(i * 2 + j * 3) % 6]); d.rectangle((x + 10, y + 10, x + q - 10, y + h / m - 10), outline="#fff3dc", width=5)
o = T.box("quilt", (2.10, 1.36, .20), (-.12, .02, BT - .10), T.toon("bd_quilt", "#ffffff", tex=tex("bd_quilt", (1600, 800), quilt), shadow=(.60, .52, .80)), c="noline"); uvplane(o); _hull(o, .010, taper=0); ib("mat", 2.14, 1.30, .12, (-.12, .03, .26), CRM, .03, .008); ib("bfr", 2.24, 1.40, .14, (-.12, .03, .15), WD, .02, .009)
for x in (-1.16, .92): ib(f"bpt{x}", .10, .10, .10, (x, -.60, .05), WD, .01, .007)
ib("hbd", .10, 1.44, 1.15, (-1.24, .03, .575), WD2, .03, .010); q = T.ell("pil", (.20, .46, .13), (-.96, .06, .60), CRM, c="noline", seg=40, rings=24); q.rotation_euler = (0, D2(24), 0); _hull(q, .010, taper=0)
# night table with lamp left front of the wall, toys, rug
ib("nt", .42, .40, .56, (-1.58, .80, .28), WD2, .02); LB = lathe("lbs", [(0, 0), (.09, 0), (.10, .03), (.05, .06), (.075, .16), (.02, .24), (.02, .34), (0, .34)], mk("bdl", "#5ac0f0", gloss=.5), "noline", 28, smooth=True); LB.location = (-1.58, .80, .56); _hull(LB, .007, taper=0); o = lathe("lss", [(.17, .28), (.18, .28), (.11, .50), (.10, .50)], flatm("bdls", "#ffe9a0", 1.25), "noline", 30, smooth=True); o.parent = LB; _hull(o, .008, taper=0); glow("lsg", (-1.50, .50, 1.0), 1.15, "#ffdc90", .55)
for i, (r, c) in enumerate(((1.25, "#ff9a5a"), (1.08, "#ffd86a"), (.90, "#ff7a8a"))): q = lathe(f"rug{i}", [(0, 0), (r, 0), (r, .010), (0, .010)], mk("bdr" + c[1:], c, shade=(.60, .48, .72)), "noline", 120); q.location = (.75, -1.0, .002 + .007 * i); q.scale = (1, .55, 1)
for i, (x, y, z, c) in enumerate(((-.95, -1.0, 0, "#5ac0f0"), (-.80, -.98, 0, "#ffc94a"), (-.88, -1.0, .14, "#ff7a8a"))): q = ib(f"blk{i}", .135, .135, .135, (x, y, z + .07), mk("bdb" + c[1:], c), .014, .007); q.rotation_euler = (0, 0, .2 * i)
def rocket(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#ffc94a"); d.polygon([(w * .5, h * .12), (w * .66, h * .38), (w * .66, h * .70), (w * .34, h * .70), (w * .34, h * .38)], fill="#ffffff", outline=INK, width=7); d.polygon([(w * .5, h * .12), (w * .63, h * .34), (w * .37, h * .34)], fill="#ff5f6a"); d.ellipse((w * .42, h * .40, w * .58, h * .53), fill="#5ac0f0", outline=INK, width=6); [d.polygon([(w * a, h * .56), (w * b, h * .76), (w * a, h * .70)], fill="#ff5f6a", outline=INK) for a, b in ((.34, .20), (.66, .80))]; d.polygon([(w * .40, h * .72), (w * .5, h * .92), (w * .60, h * .72)], fill="#ff8a3c")
ib("pof", .56, .04, .74, (-1.52, YB - .03, 1.98), mk("bdpf", "#ff7a8a"), .012); pic("poi", tex("bd_rocket", (420, 560), rocket), .46, .62, (-1.52, YB - .062, 1.98), d=.012)
# ---------------- wardrobe with an autumn wood inside
WH = 2.10; WF = mk("wfr", "#4ab0a8", shade=(.56, .56, .80)); WFD = mk("wfd", "#5cc6ba", shade=(.58, .58, .82)); WR = _em("ward"); WR.location = (WX, WY, 0)
def P_(o): o.parent = WR; return o
P_(lattice("wbody", [(-WW / 2 - .07, -WW / 2), (WW / 2, WW / 2 + .07)], [(0, .10), (WH, WH + .10)], 0, .72, WF, .010)); P_(ib("wcor", WW + .30, .86, .10, (0, .34, WH + .165), WD2, .025, .010)); P_(ib("wft", WW + .24, .80, .08, (0, .36, .035), WD2, .015, .008)); q = P_(T.box("wback", (WW + .02, .02, WH), (0, .70, WH / 2 + .05), INKM, c="noline"))
def wood_in(d, S):
    gradient(d, S, "#ffe9a0", "#ffc860", "#f08a3c"); w, h = S; R = random.Random(3)
    for k, c in enumerate(("#e8a050", "#c8703a", "#a85030")): [d.polygon([(x - q, h), (x - q * .7, 0), (x + q * .7, 0), (x + q, h)], fill=c) for x, q in [(R.uniform(0, w), R.uniform(8, 16) + 8 * k) for _ in range(6 - k)]]
    [d.ellipse((x - r, y - r, x + r, y + r), fill=R.choice(("#ffb52e", "#dc4a2c", "#f0862c", "#f7cf4a"))) for x, y, r in [(R.uniform(0, w), R.uniform(-20, h * .24), R.uniform(24, 60)) for _ in range(60)]]; [d.ellipse((x - 16, y - 7, x + 16, y + 7), fill=R.choice(("#ffb52e", "#dc4a2c", "#f7cf4a"))) for x, y in [(R.uniform(0, w), R.uniform(h * .84, h)) for _ in range(60)]]
WIN = P_(pic("win_", tex("bd_wood", (500, 1100), wood_in), WW - .0, WH - .02, (0, .66, WH / 2 + .10), em=1.15)); GLW_ = glow("wgl", (WX, WY - .10, 1.10), (1.0, 1.5), "#ffd070", .0001); GLW2 = glow("wgl2", (WX, WY + .62, 1.10), (1.0, 1.5), "#ffd070", .55)
DO = []
for s in (-1, 1):
    e = _em(f"door{s}"); e.parent = WR; e.location = (s * (WW / 2 + .03), -.035, 0); DO.append(e); w = WW / 2 + .02; ib(f"dr{s}", w, .05, WH - .02, (-s * w / 2, 0, WH / 2 + .105), WFD, .012, .009, e)
    for z, hh in ((.62, .74), (1.56, .86)):
        for y in (-.034, .034): ib(f"drp{s}{z}{y}", w - .16, .022, hh, (-s * w / 2, y, z), WF, .008, .004, e)
    for y in (-.06, .06): q = T.ell(f"drk{s}{y}", (.030,) * 3, (-s * (w - .055), y, 1.08), GOLD, c="noline", seg=16, rings=10); A(e, q, .005)
# ---------------- cast
KD = kid(); TR = roosevelt(); BU = .31; BE = Bear("be", "plush", BU); BX, BY = .30, .02; KX, KY = -.44, -.64
LV = Leaves("lv", 34, .06); LW = Leaves("lw", 26, .085); ST = [star(f"st{i}", "#ffe66a") for i in range(6)]; [_hull(o, .12, taper=0) for o in ST]
finish_uv()
KX0 = KX
def anim(f):
    TR.hide(); t = f if f < 600 else f - 1201; LV.reset(); LW.reset(); [show(o, 0) for o in ST]; fr = min(t, NO) if t < GO_ else NO + (t - GO_)   # fr = clock of everything that freezes
    for i, (o, g) in enumerate(BLB): k = .75 + .25 * math.sin(t * math.tau * 9 / 1201 * 7 + i * 1.7); show(o, .92 + .12 * k); s_ = .13 + .06 * k; g.scale = (s_, s_, 1)
    op = ss((t - BURST + 1) / 5) if t < 200 else 0; ov = op + (.10 * math.exp(-(t - BURST - 4) / 6) * math.sin((t - BURST - 4) * .8) if t > BURST + 4 else 0); rt = math.sin(t * 2.6) * ss((t - RAT) / 5) * (1 - ss((t - BURST + 1) / 3)) if t > RAT else 0
    WR.rotation_euler = (0, .012 * rt, 0); WR.location = (WX + .006 * rt, WY, .012 * abs(rt)); [setattr(e, "rotation_euler", (0, 0, s * (2.05 * ov + .05 * abs(rt)))) for s, e in zip((-1, 1), DO)]; GLW2.scale = (1.05 * op + .001, 1.6 * op + .001, 1); show(GLW_, 0)
    sc_ = ss((t - BURST) / 3) if t < 300 else 0; frz = sc_; no = ss((t - NO + 4) / 4) if t < 300 else 0
    # the kid sits on the edge of the bed
    ask = ss((t + 38) / 6) * (1 - ss((t + 16) / 7)) if t < 0 else 0; why = ss((t + 9) / 8) * (1 - ss((t - 44) / 7)); sw_ = math.sin(t * .22); tn = ss((t - RAT) / 5) if t < 300 else 0; jmp = .10 * bump(t, BURST + 3, 5)
    lg = lambda s: (s * .085 + .02, -.26 + .05 * math.sin(fr * .22 + s) , .16 + .05 * math.sin(fr * .22 + s * 1.5) + jmp)
    KS = .25 * ss((t - RAT) / 7) if t < 200 else 0; KX = KX0 + KS; KD.at(KX + .10 * ask, KY, lerp(lerp(24, 62, ask), 58, tn), .0 + jmp); ex = "gr_awe" if t < -30 else "tn_awe" if t < -14 else "rm_puzzle" if t < 26 else "confused" if t < RAT + 2 else "worried" if t < BURST else "pt_fear" if t < STEP + 6 else "gr_awe" if t < NO - 2 else "shock"
    pL = V((KX + .20, KY - .30, .90 + .03 * sw_)); pR = V((KX - .30, KY - .26, .92 - .03 * sw_)); rL, rR = V((KX + .22, KY - .16, BT + .04)), V((KX - .20, KY - .14, BT + .04)); eL = V((KX + .36, KY - .02, 1.16)); aL = rL.lerp(pL, why).lerp(eL, ask); aR = rR.lerp(pR, 0)
    if tn: hug = ss((t - BURST + 1) / 4); aL = aL.lerp(V((BX - BU * .92, BY - .30, .92)), hug); aR = aR.lerp(V((BX - BU * 1.00, BY - .34, .78)), hug)
    KD.pose(t if t < NO else NO, ex, nb=True, armL=aL, armR=aR, legs=(lg(1), lg(-1)), head_yaw=(.16 * math.sin(t * .09)) * (1 - tn) * (1 - ask), head_tilt=.14 * math.sin(t * .13) * (1 - tn) * (1 - ask) + .22 * ask + .06 * (1 - ask) * (1 - tn), lean=.0, bob=.0)
    # the bear listens, shrugs, stares
    shr = bump(t, SHRUG + 2, 13); wk = 1 if -20 <= t < -9 else 0; to = ss((t + 38) / 8) * (1 - ss((t + 26) / 6)) if t < 0 else 0; fk = ss((t + 25) / 6) if t < 0 else 1
    yw = lerp(0, -20, to) + lerp(0, -17, fk) * (1 - ss((t - SHRUG + 12) / 8)) * (1 if t > -26 else 0) + 24 * tn; yw = yw * (1 - .75 * (1 if False else 0))
    BE.at(BX, BY, BT, 0); BE.pose(yaw=yw, pitch=3 * math.sin(fr * .10), tilt=8 * math.sin(t * .13 + .5) * (1 - tn) * (1 - shr) + 13 * shr, lids=(0, 1) if wk else None, lid=1 if t in (-33, -32) else bblink(t + 400, 0, 53) if -9 < t < BURST else 0, wide=1.02 + .30 * sc_ - .0 * no, brow=None if not sc_ else "up", mouth="stitch" if -36 < t < SHRUG + 14 and not wk else "smile" if t < RAT + 4 else "o", open_=.6, look=(.5 * tn, 0),
            arms=((lerp(.92, 1.10, shr), -.62, lerp(.74, 1.75, shr)), (lerp(-.92, -1.10, shr), -.62, lerp(.74, 1.75, shr))), sq=1 + .012 * math.sin(fr * .11) + .05 * bump(t, SHRUG, 6) + .06 * bump(t, BURST + 2, 4), ear=.12 * math.sin(t * 1.1) * bump(t, 28, 8))
    # the president steps out of the wardrobe
    if BURST - 2 < t < 200:
        u = clamp((t - BURST) / 15); q = u * u * (3 - 2 * u); x = lerp(WX + .02, 1.22, q); y = lerp(WY + .34, -.62, q); d = q * 1.05; m = math.sin(math.pi * u) ** .5 if u < 1 else 0; z = .10 * (1 - ss((u - .35) / .25)); pr = ss((t - STEP - 8) / 6)
        if u < 1: walk(TR, t, x, y, lerp(6, -14, q), d, m, st=.34, expr="smug", nb=True, armL=V((x + .22, y - .20, .72 + z)), armR=V((x - .20, y - .22, .74 + z))); TR.ch.root.location.z += z if hasattr(TR.ch, "root") else 0
        else:
            w_ = (.02 * math.sin((t - NO) * 1.5) * math.exp(-(t - NO) / 5) if t > NO else 0); hd = V((x - .22, y - .20, .66)).lerp(V((x - .37, y - .34, 1.02)), ss((t - 77) / 6)).lerp(V((x - .38, y - .40, 1.08)), no); sp = ss((t - GO_) / 6); hd = hd.lerp(V((x - .30 + .16 * math.cos(t * .9), y - .30, 1.10 + .14 * math.sin(t * .9))), sp)
            TR.at(x, y, -14); TR.pose(min(t, 88) if t < GO_ else t, "smug" if t < NO - 4 else "angry" if t < GO_ + 1 else "smug", nb=True, armR=hd + V((0, 0, w_)), armL=(.25, -.12, .50), head_yaw=.30 * math.sin((t - NO) * .75) * ss((t - NO) / 2) * (1 - ss((t - 103) / 6)), head_tilt=-.05 * pr, head_nod=.08 * no, bob=.02 * bump(t, NO, 4), poles={"L": (.5, .3, .1)})
    # leaves blow out of the wardrobe, hang in the air at his "no", then sweep over the lens into the forest
    if BURST - 1 < t < 200:
        for i, o in enumerate(LV.o):
            r = random.Random(i * 7 + 2); a = fr - BURST - r.uniform(0, 16)
            if a <= 0: continue
            k = 1 - math.exp(-a / 11); tx = r.uniform(-.55, 2.1); tz = r.uniform(1.55, 2.75) if i % 3 else r.uniform(.15, .55); ty = r.uniform(-1.3, .2) if i % 3 else r.uniform(-1.3, -.85); tz = max(tz, 1.80) if i % 3 and (abs(tx - BX) < .55 or abs(tx - 1.22) < .5 or tx < .1) else tz; p = V((WX, WY + .1, 1.85 if i % 3 else .5)).lerp(V((tx, ty, tz)), k); p.z += .10 * math.sin(a * .3 + i) - .004 * a * (i % 3 > 0); o.location = p; o.rotation_euler = (a * .16 + i, a * .11, a * .13 + i * 2); show(o, min(1, a / 3) * (1 - ss((t - 114) / 6)))
    cams(f if f < 600 else f - 1201, SHOTS)
    if GO_ < t < 200:
        bpy.context.view_layer.update(); fq = cam_quad(1.0, FOV[0]); f2 = cam_quad(2.6, FOV[0])
        for i, o in enumerate(LW.o):
            r = random.Random(i * 5 + 1); a = (t - 121) / 17; u0 = r.uniform(-.1, 1.1); v0 = r.uniform(-.05, 1.05); k = ss((t - GO_ - 3 * r.random()) / 8.); e_ = fq(u0, v0 - .25 * a + .1 * math.sin(i + a * 4)); b_ = V((WX - .1, WY, 1.2)); o.location = b_.lerp(e_, k); o.rotation_euler = (a * 5 + i, a * 4, i); show(o, .25 + .75 * k)
FOV = [46]
Z_ = BT + BU * 2.02
SHOTS = [(-42, 0, -18, (BX - .01, BY - .95, Z_), (BX - .01, 0, Z_), 46, (-.04, -3.85, 1.16), (-.09, 0, 1.02), 46, 0, 9, lambda: V((BX, BY - .3, 1.1)), .0),
         (-26, 16, 56, (-.04, -3.85, 1.16), (-.09, 0, 1.02), 46, (-.07, -3.45, 1.18), (-.09, 0, 1.04), 46, 0, 9, lambda: V((0, -.3, 1.1)), .0),
         (50, 15, 104, (.62, -5.15, 1.26), (.56, 0, 1.12), 46, (.60, -4.75, 1.20), (.56, 0, 1.08), 46, 0, 8, lambda: V((1.1, -.4, 1.1)), .0),
         (100, 16, 124, (.60, -4.75, 1.20), (.56, 0, 1.08), 46, (1.00, -3.4, 1.16), (1.0, 0, 1.08), 46, 0, 8, lambda: V((1.1, -.4, 1.1)), .0)]
KICKS += [(BURST, .5), (NO, 1.)]
if __name__ == "__main__": run2(anim)
