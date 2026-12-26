# The president's study. 1057-1158 "And Roosevelt? He didn't even like being called Teddy. Too late."
# Starts on the bear's face (scene_shop ends there), ends on the hugged bear's face (scene_bedroom goes on from the big bear's face).
import os, sys; os.environ["BLIGHT"] = "office"
from tkit import *; from tkit import _em, _hull, _cyl, _solid
F0, F1 = 1057, 1158; PUT, GRUM, STEAM, PEEK, HUG, CAUGHT = 1080, 1084, 1112, 1125, 1138, 1149
YB = 2.0; GO = mk("ofgo", "#f0b840", shade=(.66, .48, .56), gloss=.4); WD = mk("ofwd", "#8a4a2e", shade=(.56, .46, .66)); WD2 = mk("ofwd2", "#a85e38", shade=(.58, .46, .64)); RD = mk("ofrd", "#c8283c", shade=(.58, .42, .64)); GR = mk("ofgr", "#1f6a54", shade=(.56, .58, .74))
def damask(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#2f8a6c")
    for i in range(4):
        for j in range(4):
            x, y = w * (i + .5) / 4, h * (j + .5 * (i % 2) + .25) / 4; r = w * .062
            for a in range(0, 360, 60): X, Y = x + r * math.cos(D2(a)), y + r * math.sin(D2(a)); d.ellipse((X - r * .55, Y - r * .55, X + r * .55, Y + r * .55), fill="#3f9e7e")
            d.ellipse((x - r * .5, y - r * .5, x + r * .5, y + r * .5), fill="#f0c860")
def parq(d, S):
    n = 4; q = S[0] / n
    for i in range(n):
        for j in range(n):
            for k in range(4):
                c = ("#b86e3c", "#c47a44", "#ad6436", "#bf7440")[(k + i + 2 * j) % 4]; b = (i * q, j * q + k * q / 4, (i + 1) * q, j * q + (k + 1) * q / 4) if (i + j) % 2 else (i * q + k * q / 4, j * q, i * q + (k + 1) * q / 4, (j + 1) * q); d.rectangle(b, fill=c, outline="#6e3c2a", width=3)
room("of", -5, 5, YB, 4.6, tex("of_wall", (1024, 1024), damask), tex("of_floor", (1024, 1024), parq), GR, WD2, .86, 1.5, 1.5)
for i in range(9): x = -3.9 + .98 * i; ib(f"dp{i}", .76, .03, .50, (x, YB - .052, .46), mk("ofgr2", "#2a7e64", shade=(.58, .58, .76)), .02, .006)
def garden(d, S):
    gradient(d, S, "#ff9a5a", "#ffd07a", "#fff0b0"); w, h = S; d.ellipse((w * .55, h * .30, w * .55 + 130, h * .30 + 130), fill="#fffbe0"); [d.ellipse((w * x - r, h * y - r * .8, w * x + r, h * y + r), fill=c) for x, y, r, c in ((.0, .82, 190, "#c87a4a"), (.45, .90, 210, "#b8683e"), (1., .80, 200, "#d08a50"), (.2, 1.0, 220, "#8a7a3a"), (.8, 1.02, 230, "#7a6a34"))]
CR = mk("ofcr", "#ffe9c0", shade=(.72, .60, .72)); window("ofwn", -.05, 2.08, 1.12, 1.66, YB, tex("of_gard", (640, 940), garden), CR, 1.25, 1, 2)
for s in (-1, 1): cloth(f"ofc{s}", -.05 + s * .98 - .24, -.05 + s * .98 + .24, YB - .22, .10, 3.12, 3, .045, RD, .010); ib(f"oftb{s}", .56, .13, .06, (-.05 + s * .98, YB - .22, 1.42), GO, .015)
ib("ofrod", 2.8, .16, .20, (-.05, YB - .22, 3.20), GO, .03, .010); glow("ofgl", (-.05, YB - .34, 2.0), (1.2, 1.5), "#ffe0a0", .28)
# bookcases left and right
BC = ("#c8283c", "#e8a83a", "#2f6fb0", "#3f9e6e", "#8a5bd8", "#d86a34"); R = random.Random(9)
for s, cx in ((-1, -1.98), (1, 1.95)):
    lattice(f"case{s}", [(cx - .60, cx - .53), (cx + .53, cx + .60)], [(.0, .16), (.80, .86), (1.40, 1.46), (2.00, 2.06), (2.62, 2.74)], YB - .42, YB - .03, WD, .010); o = T.box(f"caseb{s}", (1.12, .02, 2.6), (cx, YB - .06, 1.35), mk("ofdk", "#5a2c28", shade=(.6, .5, .7)), c="noline")
    for j, z in enumerate((.16, .86, 1.46, 2.06)):
        x = cx - .50; i = 0
        while x < cx + .44:
            t = R.uniform(.06, .095); h = R.uniform(.34, .46); q = ib(f"bk{s}{j}{i}", t, .24, h, (x + t / 2, YB - .28, z + h / 2 + .004), mk("ofb" + BC[(i * 5 + j) % 6][1:], BC[(i * 5 + j) % 6]), .008, .005); g = box(f"bg{s}{j}{i}", t * .98, .006, .022, (x + t / 2, YB - .405, z + h * .78), GO); g.visible_shadow = False; x += t + .014; i += 1
    q = T.ell(f"urn{s}", (.15, .15, .17), (cx, YB - .24, 2.93), GO, c="noline", seg=24, rings=16); _hull(q, .009, taper=0)
# desk with lamp, papers, inkstand; big chair behind it
DY = 1.02; ib("dk", 1.9, .74, .09, (.30, DY, .80), WD2, .025, .010)
for x in (-.42, 1.02): ib(f"dkp{x}", .46, .62, .75, (x, DY, .375), WD, .02, .009); [ib(f"dkd{x}{z}", .36, .03, .17, (x, DY - .325, z), WD2, .012, .005) for z in (.18, .38, .58)]; [T.ell(f"dkk{x}{z}", (.022,) * 3, (x, DY - .36, z), GO, c="noline", seg=12, rings=8) for z in (.18, .38, .58)]
ib("dkbk", 1.7, .03, .62, (.30, DY + .30, .40), WD, 0, .006); ib("dkm", .30, .03, .30, (.30, DY - .10, .585), WD, .0, .006); ib("dkt", 1.0, .46, .012, (.30, DY - .02, .853), GR, .004, .004)
for i in range(4): q = ib(f"pp{i}", .24, .17, .014, (.36, DY - .04, .868 + .022 * i), PAPER, .002, .004); q.rotation_euler = (0, 0, .12 * (-1) ** i)
LP = lathe("lmpb", [(0, 0), (.10, 0), (.10, .03), (.025, .05), (.025, .30), (0, .30)], GO, "noline", 26, smooth=True); LP.location = (1.02, DY, .845); _hull(LP, .006, taper=0); o = lathe("lmps", [(.09, .24), (.155, .24), (.10, .42), (.09, .42), (.14, .25)], mk("ofls", "#48c088", shade=(.6, .6, .74), gloss=.6), "noline", 30, smooth=True); o.parent = LP; _hull(o, .007, taper=0); glow("lmpg", (1.02, DY - .20, 1.05), .55, "#ffe6a0", .5)
GB = _em("globe"); GB.location = (-.42, DY, .845); A(GB, lathe("gbs", [(0, 0), (.10, 0), (.09, .025), (.02, .04), (.02, .09), (0, .09)], GO, "noline", 24, smooth=True), .006)
def earth(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#4aa8e8"); R = random.Random(5); [d.ellipse((x * w + R.uniform(-40, 40) - r, y * h + R.uniform(-30, 30) - r * .8, x * w + r, y * h + r), fill="#7ac65a") for x, y in ((.15, .35), (.2, .6), (.45, .3), (.5, .55), (.75, .35), (.85, .6)) for r in (26, 34, 44)]
GLO = T.ell("gbo", (.17, .17, .17), (0, 0, .27), T.toon("of_earth", "#ffffff", tex=tex("of_earth", (512, 256), earth), shadow=(.62, .56, .76)), c="noline", seg=32, rings=20); uv = GLO.data.uv_layers.new().data if not GLO.data.uv_layers else GLO.data.uv_layers.active.data
for p in GLO.data.polygons:
    for li in p.loop_indices: v = GLO.data.vertices[GLO.data.loops[li].vertex_index].co; a = (math.atan2(v.y, v.x) / math.tau) % 1; uv[li].uv = (a if abs(a - (math.atan2(p.center.y, p.center.x) / math.tau) % 1) < .5 else a - round(a - (math.atan2(p.center.y, p.center.x) / math.tau) % 1), .5 + v.z / .36)
A(GB, GLO, .008)
# rug, footstool, hat on a stand
for i, (r, c) in enumerate(((1.75, "#b8283c"), (1.60, "#f0b840"), (1.50, "#d83a4a"), (1.05, "#f0b840"), (.98, "#a8223a"))): q = lathe(f"rug{i}", [(0, 0), (r, 0), (r, .010), (0, .010)], mk("ofrg" + c[1:], c, shade=(.60, .46, .68)), "noline", 120); q.location = (.1, -.25, .002 + .007 * i); q.scale = (1, .52, 1)
SX, SY, SZ = -.06, -.36, .44; o = lathe("stool", [(0, SZ - .11), (.20, SZ - .11), (.225, SZ - .06), (.20, SZ - .01), (.10, SZ), (0, SZ)], RD, "noline", 80, smooth=True); o.location = (SX, SY, 0); _hull(o, .008, taper=0); o = torus("stoolr", .205, .018, (SX, SY, SZ - .115), (0, 0, 0), GO, c="noline", seg=80, rs=8); _hull(o, .005, taper=0)
for i in range(4): a = D2(45 + 90 * i); ir(f"stl{i}", (SX + .13 * math.cos(a), SY + .13 * math.sin(a), SZ - .10), (SX + .19 * math.cos(a), SY + .19 * math.sin(a), .035), .020, WD2, .006)
ir("hsp", (1.16, .28, .02), (1.16, .28, 1.52), .026, WD2, .007); ic("hsb", .17, .05, (1.16, .28, .055), WD2)
o = lathe("hsh", [(0, .17), (.07, .185), (.13, .16), (.155, .03), (.30, .012), (.34, .035), (.335, .015), (.29, -.012), (0, -.012)], mk("hsh", "#d9b070", shade=(.68, .54, .64)), "noline", 40, smooth=True); o.location = (1.16, .28, 1.53); _hull(o, .008, taper=0); q = _cyl("hshb", .160, .04, (0, 0, .045), mk("hshb", "#7a3a2a")); q.parent = o
# ---------------- cast
TR, GK = roosevelt(hat=False), girlkid(); BU = .170; TB = Bear("tb", "plush", BU, ol=.009); X = .48; C_ = C
PUF = [[puffball(f"puf{s}{i}", [(-.55, 0, -.1, .62), (.5, 0, -.15, .60), (0, -.05, .30, .74), (.1, 0, -.35, .55)], mk("puf", "#fffaf0", shade=(.80, .74, .84)), .11, .8, 16) for i in range(4)] for s in (-1, 1)]; HE = [heart(f"he{i}", ("#ff4f7a", "#ff8fb4")[i % 2]) for i in range(8)]
finish_uv()
pop_ = lambda u: 0 if u <= 0 else 1 - math.exp(-5 * u) * math.cos(8 * u) if u < 1.4 else 1.
def anim(f):
    C.ARM_L = lerp(.235, .375, ss((f - HUG + 1) / 4))
    [show(o, 0) for q in PUF for o in q]; [show(o, 0) for o in HE]; GLO.rotation_euler = (0, 0, f * .02)
    # the bear: held out, put on the stool, grabbed
    dn = ss((f - PUT + 6) / 8); gr = ss((f - HUG + 1) / 4); hld = V((SX, SY - .02, .60 + .015 * math.sin(f * .3))); sit = V((SX, SY, SZ)); hg = V((X - .015, -.40, .385)); cu = ss((f - CAUGHT) / 3); tw = .05 * math.sin((f - HUG) * .42) * gr * (1 - cu)
    hop = max(0, math.sin((f - 1101) * math.pi / 7)) if 1101 < f < 1108 or 1115 < f < 1122 else 0; wv = ss((f - 1099) / 4) * (1 - ss((f - 1121) / 5))
    p = hld.lerp(sit, dn).lerp(hg, gr) + V((0, 0, .14 * math.sin(math.pi * gr) + .07 * hop)); TB.at(p.x + tw, p.y, p.z, 0)
    TB.pose(yaw=14 * math.sin((f - 1062) * .08) * ss((f - 1062) / 8) * (1 - gr) + (28 * ss((f - 1090) / 6) * (1 - ss((f - PEEK) / 6)) * (1 - gr)), tilt=(6 * math.sin(f * .13)) * ss((f - 1062) / 8) * (1 - gr) - 9 * gr * (1 - cu), wide=1.1 + .18 * cu, lid=0 if cu or f < 1064 else bblink(f, 1, 39), mouth="smile", brow="up" if 1090 < f < PEEK + 6 else None, arms=((.92 + .10 * wv, -.62, .74 + .10 * math.sin(f * .3) + .75 * wv), (-.92, -.62, .74 - .10 * math.sin(f * .3))) if gr < .5 else ((.80, -.78, 1.60), (-.80, -.78, 1.60)), legs=(0, 0) if gr < .5 else (-16, -16), sq=1 + .05 * bump(f, PUT + 3, 3) - .06 * bump(f, HUG + 4, 3) + .07 * bump(f, 1109, 3) + .07 * bump(f, 1123, 3), k=1)
    # the girl: brings it, tiptoes away, peeks out from behind the red curtain
    if f < 1118:
        gx = -.56; go = f - 1090
        if go < 0: h1, h2 = TB.w((-.92, -.10, .95)), TB.w((-.55, -.80, .55)); rel = ss((f - PUT - 2) / 6); GK.at(gx, -.24, lerp(48, 30, rel)); GK.pose(f, "dl_joy" if f < PUT + 3 else "grin", nb=True, armL=V(h2).lerp(V((gx + .14, -.44, .62)), rel), armR=V(h1).lerp(V((gx - .12, -.40, .60)), rel), head_yaw=.22 * math.sin(f * .1), head_tilt=.08 * math.sin(f * .2), bob=.03 * abs(math.sin(f * .45)) * (1 - rel))
        else: d = .055 * go; walk(GK, f, gx - d, -.24, lerp(30, -72, ss(go / 6)), d, 1., st=.26, expr="laugh", nb=True, armL=V((gx - d + .06, -.46, .82)), armR=V((gx - d - .14, -.42, .84)))
    elif f >= 1141: k = pop_((f - 1142) / 7); GK.at(-.02, 1.56, 4, lerp(-.62, -.02, k)); GK.pose(f, "rm_adore" if f < CAUGHT + 1 else "laugh", nb=True, armL=V((.17, 1.36, .88 - .5 * (1 - k))), armR=V((-.21, 1.36, .88 - .5 * (1 - k))), head_tilt=.12 * math.sin(f * .4), bob=.02 * abs(math.sin(f * .7)))
    else: GK.hide()
    # Roosevelt
    lk = ss((f - 1060) / 6) * (1 - ss((f - GRUM + 3) / 6)); fo = ss((f - GRUM) / 6) * (1 - ss((f - PEEK + 1) / 6)); sh = math.sin((f - 1090) * .60) * ss((f - 1088) / 4) * (1 - ss((f - 1106) / 5)); st = clamp((f - 1093) / 8); lf_ = .15 * math.sin(math.pi * st) if 0 < st < 1 else 0; pk = ss((f - PEEK) / 5) * (1 - gr)
    c = crossed(TR, fo); look_ = (-1 if f < PEEK + 7 else 1) * pk; cr = cu
    aL, aR = c["armL"], c["armR"]
    if lk > .02: aL = V((X + .24, -.30, .74)); aR = V(TR.loc(V((X - .2, -.2, .55))) and (X - .18, -.34, .62)).lerp(V((X - .30, -.36, 1.00)), lk)
    if gr > 0: b1, b2 = TB.w((.36, -1.04, .66)), TB.w((-.30, -1.06, .92)); aL = V((X + .22, -.25, .6)).lerp(V(b1), gr); aR = V((X - .22, -.25, .6)).lerp(V(b2), gr)
    ex = "pt_ooh" if f < 1068 else "nervous" if f < GRUM else "angry" if f < STEAM - 2 else "tn_cross" if f < PEEK else "skeptical" if f < HUG - 1 else "rm_adore" if f < CAUGHT else "pt_ooh"
    puff = bump(f, STEAM, 6) + bump(f, STEAM + 10, 6); TR.at(X, -.12, lerp(-26, 0, ss((f - GRUM + 2) / 6))); TR.pose(f, ex, nb=f > HUG - 3, armL=aL, armR=aR, poles=c["poles"] if fo > .3 else {"L": (1., .12, -.12), "R": (-1., .12, -.12)} if gr > .1 else None, legs=((.085, 0, 0), (-.085, 0, lf_)), head_yaw=-.45 * lk + .30 * sh + .75 * look_ * (1 - gr), head_nod=.16 * lk + .05 * fo + .08 * gr * (1 - cu), head_tilt=.13 * math.sin((f - HUG) * .42) * gr * (1 - cu) + .10 * gr, bob=(.025 * abs(math.sin((f - HUG) * .42)) * gr * (1 - cu)) + .03 * puff, squash=1 - .04 * puff if "squash" else 1)
    for s, q in zip((-1, 1), PUF):               # a little steam from the ears
        for i, o in enumerate(q):
            t = f - STEAM + 1 - (i % 2) * 1.5 - 10 * (i // 2); u = t / 13
            if 0 < u < 1: o.location = (X + s * (.27 + .26 * eo(u, 2)), -.08, 1.20 + .10 * u + .03 * (i % 2)); show(o, (.055 + .05 * u) * math.sin(math.pi * u) ** .5)
    for i, o in enumerate(HE):
        u = (f - HUG - 2 - 1.6 * i) / 16; s = (-1, 1)[i % 2]
        if 0 < u < 1: o.location = (X + s * (.36 + .06 * (i % 3)), -.06, 1.34 + .06 * (i // 2) + .40 * u); o.rotation_euler = (0, .25 * math.sin(f * .3 + i), 0); show(o, 1.1 * math.sin(math.pi * u) ** .7)
    cams(f, SHOTS)
BZ = BU * 2.02
SHOTS = [(1057, 0, 1078, (SX, SY - .02 - .42, .60 + BZ), (SX, SY, .60 + BZ), 46, (.02, -3.95, 1.20), (.01, 0, 1.0), 46, 0, 8, lambda: V((0, -.3, .9)), .0),
         (1072, 14, 1122, (.02, -3.98, 1.20), (.01, 0, 1.0), 46, (.16, -3.45, 1.16), (.16, 0, 1.0), 46, 0, 8, lambda: V((.3, -.2, 1.0)), .0),
         (1116, 18, 1152, (.17, -3.42, 1.18), (.17, 0, 1.0), 46, (.22, -3.15, 1.18), (.22, 0, 1.0), 46, 0, 8, lambda: V((.4, -.2, 1.0)), .0),
         (1151, 9, 1162, (X - .01, -.40 - .40, .385 + BZ), (X - .01, 0, .385 + BZ), 46, (X - .01, -.40 - .40, .385 + BZ), (X - .01, 0, .385 + BZ), 46, 0, 12, lambda: V((X, -.4, .8)), .0)]
KICKS += [(1097, .5), (HUG + 3, .3)]
if __name__ == "__main__": run2(anim)
