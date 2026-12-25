# The pen workshop. 474-544 "So many pen makers leave a hole in the top."
import os; os.environ["BLIGHT"] = "golden"
from kit import *; from kit import _em, _hull, _cyl
MANY, MAKERS, SLAM, TOP = 478, 493, 515, 532
BRICK = T.toon("ws_wall", "#ffffff", tex=tex("pk_wsbrick", (1024, 1024), lambda d, S: (d.rectangle((0, 0, *S), fill="#2a8f96"), [d.rounded_rectangle((i * 128 + 64 * (j % 2) - 64, j * 64 + 4, i * 128 + 64 * (j % 2) + 58, j * 64 + 60), 8, fill=("#38a9ad", "#33a0a6", "#41b5b6")[(i * 7 + j * 5) % 3]) for i in range(10) for j in range(16)]))); FLOOR = T.toon("ws_floor", "#ffffff", tex=P.planks("ws_floor", "#d98a4a", "#8a4a26", 6, joints=True, size=1024)); IRON = sf("ws_iron", "#5a5f8a", gloss=.4); BELT = sf("ws_belt", "#4a3f6a"); ORG = sf("ws_org", "#ff7a2e", gloss=.35); CRM = trim_mat("#fff0d6")
box("bw", 7, .1, 4, (0, 2.30, 2.0), BRICK, 0, c=W); box("fl", 7, 8, .1, (0, -1.4, -.05), FLOOR, 0, c=W); box("sk", 7, .06, .14, (0, 2.23, .07), CRM, 0, c=W); box("ce", 7, 8, .1, (0, -1.4, 4.0), sf("ws_ceil", "#ffe2b0"), 0, c=W); [box(f"bm{i}", 7, .16, .18, (0, .9 - i * 1.3, 3.86), WOODP, .01, c=W) for i in range(3)]; [box(f"sw{s}", .1, 8, 4, (s * 2.9, -1.4, 2.0), BRICK, 0, c=W) for s in (-1, 1)]
VW = emit_tex("ws_view", tex("pk_wsview", (512, 512), lambda d, S: ([d.line((0, y, 512, y), fill=tuple(int(lerp(a, b, y / 512)) for a, b in zip((120, 200, 245), (255, 226, 150)))) for y in range(512)], [d.ellipse((x - r, 512 - r * .8, x + r, 512 + r), fill=c) for x, r, c in ((60, 190, "#6fbf5a"), (330, 230, "#58ad5e"), (500, 150, "#83cc5c"))])), 1.05)
for i, x in enumerate((-.78, .78)):
    q = box(f"wv{i}", .86, .02, .86, (x, 2.235, 2.42), VW, 0, c="noline"); uvplane(q); q.visible_shadow = False
    for a, b, l, h in ((0, .46, 1.02, .09), (0, -.46, 1.02, .09), (-.46, 0, .09, 1.0), (.46, 0, .09, 1.0), (0, 0, .045, .9), (0, 0, .9, .045)): box(f"wf{i}{a}{b}{l}", l, .07, h, (x + a, 2.21, 2.42 + b), CRM, .008, c=W)
box("shf", 4.4, .30, .06, (0, 2.08, 1.56), WOODP, .01, c=W); rr = random.Random(7)
JARS = []
for i in range(9):             # jars full of pens on the shelf
    x = -1.5 + i * .375; j = _em(f"jr{i}"); j.location = (x, 2.05, 1.59); c = "rgpbok"[i % 6]; A(j, lathe(f"jrb{i}", [(0, 0), (.095, 0), (.10, .17), (.085, .17), (.08, .03), (0, .03)], (ORG, CAPL, GLD)[i % 3], "noline", 28), .008)
    for k in range(4): a = k * 1.6 + i; q = rod(f"jrp{i}{k}", V((.035 * math.cos(a), .035 * math.sin(a), .05)), V((.075 * math.cos(a), .05 * math.sin(a), .31)), .019, COL["rgpbok"[(i + k) % 6]], c="noline"); A(j, q, .18)
def gear(name, r, n, mat, loc):
    bm = bmesh.new(); P_ = []
    for i in range(n):
        for a, q in ((0, r), (.28, r), (.36, r * 1.16), (.64, r * 1.16), (.72, r)): t = math.tau * (i + a) / n; P_.append((q * math.cos(t), q * math.sin(t)))
    A_ = [bm.verts.new((x, -.05, z)) for x, z in P_]; B_ = [bm.verts.new((x, .05, z)) for x, z in P_]; bm.faces.new(A_); bm.faces.new(B_[::-1]); m = len(P_); [bm.faces.new((A_[i], B_[i], B_[(i + 1) % m], A_[(i + 1) % m])) for i in range(m)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); e = _em(name); e.location = loc; A(e, T.mesh_obj(name + "m", bm, mat, "noline", smooth=False), .012); A(e, _cyl(name + "h", r * .30, .14, (0, 0, 0), IRON, (math.pi / 2, 0, 0)), .008)
    [A(e, _cyl(f"{name}o{k}", r * .16, .012, (r * .62 * math.cos(k * math.tau / 5), -.052, r * .62 * math.sin(k * math.tau / 5)), IRON, (math.pi / 2, 0, 0)), 0) for k in range(5)]; return e
G1, G2 = gear("g1", .26, 12, ORG, (-1.02, .16, .42)), gear("g2", .18, 8, GLD, (1.02, .16, .36))
# belt with the caps, the press above it
BZ = .44; box("bt", 5, .50, .08, (0, 0, BZ - .04), BELT, .035, c=W); box("bs", 5, .56, .05, (0, 0, BZ - .115), ORG, .01, c=W); box("bp", 5, .08, .20, (0, .10, BZ - .24), IRON, 0, c=W); [_cyl(f"br{i}", .055, .60, (-1.6 + i * .32, 0, BZ - .20), STEEL2, (math.pi / 2, 0, 0)) for i in range(11)]; [box(f"bl{s}{y}", .08, .08, BZ - .12, (s * .82, y * .20, (BZ - .12) / 2), IRON, .01, c=W) for s in (-1, 1) for y in (-1, 1)]
XC = (-.60, 0, .60); R_, L_ = .170, .345; MT = (COL["r"], CAPB, COL["g"]); CA = [cap(f"ca{i}", R_, L_, False, MT[i], .007) for i in range(3)]; CH = [cap(f"ch{i}", R_, L_, True, MT[i], .007) for i in range(3)]
for o, x in zip(CA + CH, XC * 2): o.location = (x, 0, BZ); o.rotation_euler = (0, 0, (.12, 0, -.15)[XC.index(x)])
CB_ = [cap(f"cx{i}", R_ * .9, L_ * .9, i % 2 == 0, COL["rgpok"[i % 5]], .007) for i in range(4)]
TL = []
for i in range(3):         # punch and mallet of every maker
    q = _em(f"pu{i}"); A(q, _cyl(f"pua{i}", .045, .07, (0, 0, .035), STEEL2), .006); A(q, _cyl(f"pub{i}", .032, .14, (0, 0, .135), (GLD, ORG, GLD)[i]), .006); A(q, _cyl(f"puc{i}", .044, .02, (0, 0, .21), STEEL2), .005)
    m = _em(f"ml{i}"); A(m, rod(f"mla{i}", V((0, 0, -.05)), V((0, 0, .24)), .016, WOODP, c="noline"), .18); A(m, _cyl(f"mlb{i}", .068, .17, (0, 0, .24), (RED, BLU, COL["p"])[i], (math.pi / 2, 0, 0)), .008); [A(m, _cyl(f"mlc{i}{k}", .070, .022, (0, k * .070, .24), GLD, (math.pi / 2, 0, 0)), .004) for k in (-1, 1)]; TL.append((q, m))
DSC = [A(_em(f"dse{i}"), _cyl(f"ds{i}", .058, .022, (0, 0, 0), MT[i]), .006).parent for i in range(3)]; ST = [star(f"st{i}", "#fff2a0") for i in range(12)]; [_hull(o, .10, taper=0.) for o in ST]; PF = puffs(12)
for s in (-1, 1): e = _em(f"lm{s}"); e.location = (s * .55, .9, 2.35); A(e, rod(f"lmr{s}", V((0, 0, .15)), V((0, 0, 1.2)), .010, INKT, c="noline"), 0); A(e, lathe(f"lms{s}", [(.05, .16), (.20, 0), (.19, 0), (.04, .145)], RED, "noline", 32), .009); q = T.ell(f"lmg{s}", (.075, .075, .06), (0, 0, .01), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=18, rings=10); q.parent = e
for s, x in ((0, -.50), (1, .48)):       # crates of finished pens in front of the belt
    e = _em(f"cr{s}"); e.location = (x, -.86, 0); e.rotation_euler = (0, 0, (-.12, .10)[s]); A(e, box(f"crb{s}", .62, .30, .24, (0, 0, .13), WOODP, .01), .010); A(e, box(f"crs{s}", .66, .34, .045, (0, 0, .25), sf("cratetop", "#e0a050"), .01), .008); rr = random.Random(s + 3)
    for k in range(15): px = -.27 + .54 * (k % 8) / 7 + rr.uniform(-.02, .02); py = (-.08, .07)[k // 8]; q = pen(f"crp{s}{k}", .030, .09, .28, True, .005, None, 20, 90, COL["rgpbok"[(k * 5 + s) % 6]]); q.parent = e; aim(q, (px + rr.uniform(-.03, .03), py, .43 + rr.uniform(-.03, .03)), V((rr.uniform(-.22, .22), rr.uniform(-.2, .1), 1)))
finish_uv()
M_ = [grown(3), grown(2), grown(1)]
for a, c in zip(M_, ("#e2433a", "#fff3dc", "#2f7fe0")): apron(a.ch, c)
def anim(f):
    w = math.sin(f * .33); CT = BZ + L_
    G1.rotation_euler = (0, f * .06 + .0, 0); G2.rotation_euler = (0, -f * .09, 0)
    done = f >= SLAM + 1
    for i in range(3):
        show(CA[i], 0 if done else 1); show(CH[i], 1 if done else 0); q = bump(f, SLAM + 1, 4); o = CH[i] if done else CA[i]; o.scale = (1 + .10 * q, 1 + .10 * q, 1 - .13 * q)
        u = (f - SLAM - 1) / 20; s_ = (-.42, .10, .42)[i]; DSC[i].location = V((XC[i], -.02, BZ + L_ + .03)) + V((s_ * u, -.75 * u, 1.35 * u - 2.1 * u * u)); DSC[i].rotation_euler = (u * 11, u * 6, i); show(DSC[i], 1 if 0 < u < 1 and (f - SLAM) > 0 else 0)
        for k in range(4): v = (f - SLAM - k % 2) / 13; a = k * math.pi / 2 + .6 + i; o = ST[i * 4 + k]; o.location = V((XC[i] + (.14 + .17 * v) * math.cos(a), -.18, BZ + L_ + .04 + (.10 + .16 * v) * math.sin(a))); show(o, .055 * math.sin(math.pi * max(0, min(1, v))))
    if SLAM <= f < SLAM + 14: [pose_puffs(PF[i * 4:i * 4 + 4], (XC[i], -.05, BZ + .06), .26, (f - SLAM) / 14, .02) for i in range(3)]
    else: [show(o, 0) for o in PF]
    for i, o in enumerate(CB_): x = -1.75 + i * .9 + (.010 * (f - 474) if 1 else 0); o.location = (x, 2.05, -5)
    for i, a in enumerate(M_):
        x = XC[i]; sg = (1, .4, -1)[i]; a.at(x, .40, -4 * sg); up_ = ss((f - 500 - i) / 7); hit = max(0, min(1, (f - 510) / (SLAM - 510))) ** 2; off = ss((f - 519) / 6); pre = 1 - ss((f - 484 - i) / 9); bc = .05 * math.exp(-(f - SLAM) / 2.5) * abs(math.sin((f - SLAM) * 1.1)) * (f > SLAM)
        hp = .05 * abs(math.sin((f - 520) * .30 + i)) * (f > 522); ex = ("smile", "happy", "smile")[i] if f < 484 + i * 4 else ("dl_joy", "dl_wink", "tn_glad")[i] if f < 501 else "ck_strain" if f < SLAM + 2 else ("dl_joy", "grin", "dl_joy")[i]
        q, m = TL[i]; ph = V((x, .0, CT)).lerp(V((x + .27, .22, .62)), max(off, pre)); q.location = ph - V((0, 0, .055 * ss((f - SLAM + 1) / 1.5) * (1 - off))); q.rotation_euler = (0, .5 * max(off, pre), 0); lh = q.location + V((.010, .035, .13))
        r0 = V((x - .20, .10, .66 + .02 * w)).lerp(V((x - .30, .26, .62)), pre); r1 = V((x - .25, .24, 1.13)); r2 = V((x - .235, .02, CT + .235 + bc)); r3 = V((x - .27, .16, 1.10 + hp)); rh = r0.lerp(r1, up_).lerp(r2, hit).lerp(r3, off); d0, d1, d2, d3 = V((.35, -.35, .85)).lerp(V((-.3, -.1, 1)), pre), V((-.25, .15, 1)), V((1, -.08, .0)), V((-.15 + .12 * math.sin(f * .4), -.1, 1)); d = d0.lerp(d1, up_).lerp(d2, hit).lerp(d3, off)
        a.pose(f, ex, armL=lh, armR=rh, squash=1 + .06 * up_ * (1 - hit) - .07 * hit * (1 - off), lean=.04 + .10 * hit * (1 - off), head_nod=.14 * hit * (1 - off) + .10 * bump(f, 486 + i * 4, 6), head_tilt=.06 * math.sin(f * .3 + i * 2) + .09 * sg * bump(f, 490, 12), head_yaw=.35 * sg * bump(f, 491, 11), bob=hp * .4, nb=f > 500); aim(m, a.ch.hand_world("R"), d, (0, 0, 1) if hit > .5 and off < .5 else (1, 0, .3))
    tp = V((0, 0, BZ + L_)); fc = lambda: V((0, 0, BZ + L_)); fc2 = lambda: V((0, .3, 1.05))
    cams(f, [(474, 0, 480, tp + V((0, -.10, .50)), tp, 45, tp + V((0, -.30, .62)), tp, 45, 0, 7., fc, 0), (475, 22, 526, (.16, -3.85, 1.76), (0, .25, .98), 45, (-.10, -3.40, 1.62), (0, .25, .93), 45, 1.0, 5., fc2, 0), (521, 24, 545, tp + V((0, -.30, .60)), tp, 45, tp + V((0, -.150, .444)), tp + V((0, -.007, 0)), 45, 0, 7., fc, 0)])
KICKS += [(SLAM, 1.1)]
if __name__ == "__main__": run(anim)
