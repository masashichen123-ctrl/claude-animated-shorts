# The kid's bedroom. 0-100 "Why do we keep money in a pig? The popular story blames clay." (day)   1003-1068 "Which leaves us with one small question." (night, the lamp brings the day colours back: seamless loop into frame 0)
import os, sys; os.environ["BLIGHT"] = "interior"
from kit import *
from kit import _em, _hull, _cyl
N = 1069; DROP, IN = 31, 37; POP = 79; CLAY = 87; LAMP = 1052
# ---------------- set
YB = 1.9; DT = .60; WLP = T.toon("rm_wall", "#ffffff", tex=tex("rm_wallp", (1024, 1024), lambda d, S: (d.rectangle((0, 0, *S), fill="#39b9b2"), [d.rectangle((i * 128, 0, i * 128 + 64, 1024), fill="#46c8bf") for i in range(8)], [d.ellipse((i * 128 + 24, j * 128 + (i % 2) * 64 + 20, i * 128 + 40, j * 128 + (i % 2) * 64 + 36), fill="#fff3c4") for i in range(8) for j in range(8)])), shadow=SH)
w_ = T.box("bwall", (12, .15, 5), (0, YB + .08, 2.5), WLP); T.uv_box(w_, 1.6); f_ = T.box("floor", (12, 8, .1), (0, -1.5, -.05), T.toon("rm_fl", "#ffffff", tex=P.planks("rm_floor", "#e09a5a", "#9a5a30", 6, vertical=False, size=512), shadow=SH)); T.uv_box(f_, 1.7)
T.box("dado", (12, .06, .80), (0, YB, .40), tn("rmdado", "#fff2dc", (.74, .68, .88))); T.box("dadot", (12, .09, .07), (0, YB - .02, .82), tn("rmdt", "#ff8a4a"))
WX, WZ = -.62, 1.62
def view(d, S, night):
    w, h = S; cs = ("#4aa6ff", "#bfe8ff") if not night else ("#3a3f9f", "#7d6fe0")
    for y in range(h): q = y / h; a, b = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in cs]; d.line((0, y, w, y), fill=tuple(int(lerp(u, v, q)) for u, v in zip(a, b)))
    if night: d.ellipse((w * .54, h * .10, w * .86, h * .10 + w * .32), fill="#fff4b8"); d.ellipse((w * .62, h * .16, w * .69, h * .16 + w * .07), fill="#f0dc92"); [d.ellipse((x * w - 6, y * h - 6, x * w + 6, y * h + 6), fill="#ffffff") for x, y in ((.12, .12), (.3, .3), (.42, .1), (.18, .5), (.9, .52), (.5, .5))]
    else: [d.ellipse((w * x - r, h * y - r * .6, w * x + r, h * y + r * .6), fill="#ffffff") for x, y, r in ((.2, .26, 60), (.32, .22, 75), (.45, .27, 60), (.75, .45, 50), (.86, .43, 60))]
    d.ellipse((-w * .4, h * .66, w * .8, h * 1.6), fill="#58b85a" if not night else "#2f4a8a"); d.ellipse((w * .3, h * .74, w * 1.5, h * 1.7), fill="#7fd05f" if not night else "#3a5a9a")
VW = [picture(f"win{i}", tex(f"rm_win{i}", (560, 620), lambda d, S, i=i: view(d, S, i)), .92, 1.02, (WX, YB - .01, WZ), c=W, d=.02) for i in (0, 1)]
VW[0].data.materials[0].node_tree.nodes["Emission"].inputs["Strength"].default_value = 1.25
VW[1].data.materials[0].node_tree.nodes["Emission"].inputs["Strength"].default_value = 1.9
FRM = mk("frame", "#fff6e6", shade=(.78, .72, .90)); CUR = mk("curt", "#ff6f91", shade=(.70, .50, .74))
for x, z, a, b in ((WX, WZ - .55, 1.12, .09), (WX, WZ + .55, 1.12, .09), (WX - .50, WZ, .09, 1.1), (WX + .50, WZ, .09, 1.1), (WX, WZ, .045, 1.02), (WX, WZ, .92, .045)): box(f"wf{x}{z}{a}", a, .08, b, (x, YB - .05, z), FRM, .01, c=W)
box("wsill", 1.25, .20, .06, (WX, YB - .09, WZ - .60), FRM, .01, c=W); drape("cl", WX - .86, WX - .50, YB - .16, .92, 2.36, 3, .045, CUR); drape("cr", WX + .50, WX + .84, YB - .16, .92, 2.36, 3, .045, CUR); rod("crod", V((WX - .95, YB - .16, 2.38)), V((WX + .95, YB - .16, 2.38)), .022, GLD)
def rocket(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#4a3fa8"); [d.ellipse((x * w - 7, y * h - 7, x * w + 7, y * h + 7), fill="#fff3b0") for x, y in ((.15, .2), (.8, .15), (.85, .6), (.2, .7), (.6, .85), (.3, .1))]; d.polygon([(w * .5, h * .14), (w * .64, h * .36), (w * .64, h * .66), (w * .36, h * .66), (w * .36, h * .36)], fill="#fffaf0", outline=INK); d.polygon([(w * .5, h * .14), (w * .62, h * .33), (w * .38, h * .33)], fill="#ff5f6a"); d.ellipse((w * .42, h * .38, w * .58, h * .50), fill="#5fd0f0", outline=INK, width=6); d.polygon([(w * .36, h * .52), (w * .22, h * .74), (w * .36, h * .68)], fill="#ff5f6a"); d.polygon([(w * .64, h * .52), (w * .78, h * .74), (w * .64, h * .68)], fill="#ff5f6a"); d.polygon([(w * .42, h * .68), (w * .58, h * .68), (w * .5, h * .90)], fill="#ffc62e")
box("pof", .62, .04, .82, (.56, YB - .01, 1.62), tn("rmpf", "#ffc62e"), .01, c=W); picture("po", tex("rm_rocket", (420, 560), rocket), .52, .72, (.56, YB - .04, 1.62), c=W, d=.02)
SHW = mk("shelf", "#e08a4a")
for z in (1.18, 1.66, 2.14): box(f"sh{z}", 1.35, .26, .05, (1.78, YB - .13, z), SHW, .01, c=W)
R = random.Random(5); BC = ("#ff5f6a", "#ffc62e", "#3f8fe8", "#6fc85a", "#b46ae0", "#ff8a4a")
for j, (z, x0, x1) in enumerate(((1.205, 1.15, 1.85), (1.685, 1.72, 2.42), (2.165, 1.15, 1.75))):
    x = x0; i = 0
    while x < x1: t = R.uniform(.045, .075); h = R.uniform(.24, .34); box(f"bk{j}{i}", t, .20, h, (x + t / 2, YB - .13, z + h / 2), mk("rb" + BC[(i + j) % 6][1:], BC[(i + j) % 6]), .006, c=W); x += t + .006; i += 1
T.ell("ball", (.13, .13, .13), (2.15, YB - .14, 1.34), mk("ball", "#ff5f6a", gloss=.6)); T.ell("ballb", (.133, .133, .035), (2.15, YB - .14, 1.34), WHT); gl = T.ell("globe", (.13, .13, .13), (1.36, YB - .14, 1.86), mk("globe", "#4aa6ff", gloss=.6)); T.cyl("glb", .08, .03, (1.36, YB - .14, 1.70), GOLD)
for i, (x, z) in enumerate(((1.95, 0), (2.10, 0), (2.02, .13))): box(f"blk{i}", .125, .125, .125, (x, YB - .13, 2.23 + z), mk("blk" + BC[i + 1][1:], BC[i + 1]), .012, c=W)
box("bedb", 1.5, 1.5, .34, (3.05, .95, .30), mk("bed", "#ffe9c4"), .06, c=W); box("bedq", 1.54, 1.2, .16, (3.05, .75, .50), mk("quilt", "#6a7ff0"), .06, c=W); box("bedh", 1.6, .10, 1.1, (3.05, 1.72, .55), SHW, .05, c=W); box("bedp", .9, .34, .20, (3.05, 1.42, .66), WHT, .08, c=W)
gar = [V((lerp(-2.6, 3.0, i / 28), YB - .10, 2.62 - .16 * abs(math.sin(math.pi * i / 7)))) for i in range(29)]
for i, (p, q) in enumerate(zip(gar, gar[1:])):
    rod(f"ga{i}", p, q, .008, INKT, c="noline"); m_ = (p + q) / 2; o = T.cyl(f"gb{i}", .075, .012, m_ - V((0, .01, .065)), mk("fl" + BC[i % 6][1:], BC[i % 6]), seg=3, rot=(math.pi / 2, 0, math.pi)); o.rotation_euler = (math.pi / 2, D2(180), 0)
ST_ = []
for i, (x, z, s) in enumerate(((-.05, 2.25, .07), (.16, 1.98, .05), (.12, 1.40, .045), (1.02, 2.38, .06), (-1.5, 2.2, .07), (-1.35, 1.7, .05), (1.0, 1.25, .05))): o = star(f"wst{i}", "#ffe95a"); o.scale = (s,) * 3; o.location = (x, YB - .02, z); ST_.append(o); o.visible_shadow = False
DKT = T.toon("rm_desk", "#ffffff", tex=P.planks("rm_deskt", "#ffb057", "#b8682e", 4, vertical=False, size=512), shadow=SH); o = box("desk", 2.5, .64, .07, (.44, -.02, DT - .035), DKT, .015, c=W); T.uv_box(o, 1.1); box("deskf", 2.36, .04, .16, (.44, -.28, DT - .14), SHW, .01, c=W)
for x in (-.70, 1.58):
    for y in (-.24, .22): box(f"dl{x}{y}", .08, .08, DT - .06, (x, y, (DT - .06) / 2), SHW, .01, c=W)
for x in (-.35, .44, 1.23): T.ell(f"dkn{x}", (.03, .03, .03), (x, -.32, DT - .14), GOLD, seg=14, rings=10)
box("bench", 2.4, .34, .20, (.5, .55, .10), SHW, .02, c=W)
# things on the desk: pencils, crate with the storybook on top
cp = lathe("cup", [(0, 0), (.05, 0), (.055, .12), (.045, .12), (.042, .02), (0, .02)], mk("cup", "#3f8fe8", gloss=.4), "noline", 24); cp.location = (-.60, -.02, DT); _hull(cp, .006, taper=0)
for i in range(4): o = rod(f"pen{i}", V((-.60, -.02, DT + .03)), V((-.60 + .045 * math.cos(i * 1.6), -.02 + .045 * math.sin(i * 1.6), DT + .22 + .02 * (i % 2))), .009, mk("pen" + BC[i][1:], BC[i]), c="noline"); _hull(o, .004, taper=0)
CX, CT_ = 1.02, .22                                            # painted toy chest: body, lid with a lip, feet, corner straps, clasp
def chestp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#4a86f0")
    for i in range(1, 4): d.line((0, h * i / 4, w, h * i / 4), fill="#3565c8", width=7); d.line((0, h * i / 4 + 7, w, h * i / 4 + 7), fill="#76a8ff", width=4)
    for i, x in enumerate((.17, .335, .665, .83)):
        a, b, r_ = x * w, h * .5, h * .27; c = ("#ffd23f", "#ff8fb0")[i % 2]
        if i % 2 == 0: d.polygon([(a + (r_ if j % 2 == 0 else r_ * .48) * math.sin(math.pi * j / 5), b - (r_ if j % 2 == 0 else r_ * .48) * math.cos(math.pi * j / 5)) for j in range(10)], fill=c, outline=INK, width=6)
        else: d.ellipse((a - r_ * .8, b - r_ * .8, a + r_ * .8, b + r_ * .8), fill=c, outline=INK, width=6); d.ellipse((a - r_ * .35, b - r_ * .35, a + r_ * .35, b + r_ * .35), fill="#fff6e0")
CHB, CHL, CHT = mk("chestb", "#4a86f0", shade=(.58, .54, .78)), mk("chestl", "#ff7a5a", shade=(.66, .50, .72)), mk("chestt", "#ffcf4a", shade=(.72, .58, .70), gloss=.3)
_hull(box("crate", .94, .37, .115, (CX, 0, DT + .0825), CHB, .01), .008, taper=0); _hull(box("crlid", .99, .41, .075, (CX, 0, DT + CT_ - .0375), CHL, .018), .008, taper=0); picture("crf", tex("rm_chest", (1100, 135), chestp), .90, .108, (CX, -.187, DT + .083), d=.004)
box("crtr", .994, .414, .014, (CX, 0, DT + CT_ - .066), CHT, .004)
for s_ in (-1, 1):
    _hull(box(f"crft{s_}", .11, .34, .03, (CX + s_ * .38, 0, DT + .015), CHT, .006), .006, taper=0); _hull(box(f"crst{s_}", .045, .418, .079, (CX + s_ * .445, 0, DT + CT_ - .0375), CHT, .008), .005, taper=0); _hull(box(f"crsb{s_}", .045, .380, .112, (CX + s_ * .445, 0, DT + .083), CHT, .006), .005, taper=0)
_hull(box("crcl", .085, .020, .095, (CX, -.208, DT + .130), GOLD, .008), .006, taper=0); _hull(T.ell("crck", (.018, .012, .018), (CX, -.220, DT + .115), T.flat("rm_key", "#3a2440"), c="noline", seg=16, rings=10), .003, taper=0)
finish_uv()
# ---------------- cast and props
G = girl(); PG = Pig("pig", "pink", .23); CO = coin("co", .070, .020); CO2 = CO
LP = _em("lamp"); LP.location = (.375, .02, DT); A(LP, lathe("lpb", [(0, 0), (.085, 0), (.085, .02), (.025, .04), (.022, .22), (0, .22)], mk("lpb", "#8e5bd0", gloss=.4), "noline", 28, smooth=True), .007); SHDM = [T.flat("rm_lon", "#ffe48a", 1.25), mk("rm_loff", "#c9b0e8")]
LS = lathe("lps", [(0, .40), (.05, .395), (.10, .34), (.125, .24), (.125, .20), (0, .20)], SHDM[0], "noline", 36, smooth=True); A(LP, LS, .008); LK = T.ell("lpk", (.018, .018, .014), (0, 0, .41), GOLD, c="noline", seg=14, rings=8); A(LP, LK, .005)
# the storybook: right block of pages, cover that swings open to the left with its own pages
SB = _em("sb"); SB.location = (CX, 0, DT + CT_); BW, BD, BH = .44, .36, .07; A(SB, box("sbb", BW, BD, .014, (BW / 2, 0, .007), COVR, .003), .007); o = box("sbp", BW - .02, BD - .03, BH - .02, (BW / 2 - .008, 0, .014 + (BH - .02) / 2), PAGEE); o.parent = SB; _hull(o, .003, taper=0)
CV = _em("cv"); CV.parent = SB; CV.location = (0, 0, BH); A(CV, box("cva", BW, BD, .014, (BW / 2, 0, .003), COVR, .003), .007)
for q in ((.03, 0, .02, BD * .98), (BW - .03, 0, .02, BD * .98), (BW / 2, -BD / 2 + .03, BW * .98, .02), (BW / 2, BD / 2 - .03, BW * .98, .02)): o = box(f"cvg{q[0]}{q[1]}", q[2], q[3], .006, (q[0], q[1], .011), COVD); o.parent = CV
o = star("cvs", "#ffd84a"); o.scale = (.10,) * 3; o.rotation_euler = (-math.pi / 2, 0, 0); o.location = (BW / 2, 0, .016); o.parent = CV
def pagep(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#fff3d8"); d.rectangle((w * .06, h * .07, w * .94, h * .93), fill="#8fd6f5", outline="#e2566a", width=10); d.ellipse((-w * .1, h * .50, w * .7, h * 1.3), fill="#8ed16a"); d.ellipse((w * .4, h * .58, w * 1.2, h * 1.4), fill="#6fbf5c"); d.rectangle((0, h * .93, w, h), fill="#fff3d8"); d.rectangle((0, 0, w * .06, h), fill="#fff3d8"); d.rectangle((w * .94, 0, w, h), fill="#fff3d8"); d.ellipse((w * .7, h * .14, w * .86, h * .14 + w * .16), fill="#ffd23f")
PGT = tex("rm_page", (600, 480), pagep)
def flat_pic(n, par, w, d, loc, rz=0):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new(); v = [bm.verts.new((x * w / 2, y * d / 2, 0)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; f = bm.faces.new(v)
    for l, q in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
    o = T.mesh_obj(n, bm, T.toon("rm_pg", "#ffffff", tex=PGT, shadow=(.76, .70, .88), ao=False), "noline"); o.parent = par; o.location = loc; o.rotation_euler = (rz, 0, 0); return o
flat_pic("pgr", SB, BW - .03, BD - .04, (BW / 2 - .006, 0, BH - .005)); o = box("cvp", BW - .02, BD - .03, .012, (BW / 2 - .008, 0, -.010), PAGEE); o.parent = CV; pl = flat_pic("pgl", CV, BW - .03, BD - .04, (BW / 2 - .006, 0, -.0165), math.pi)
# the lump of clay: paper cut-out on a hinge, with moving pupils
def lump(u): a = math.tau * u; q = 1 + .06 * math.sin(a * 3 + 1) + .05 * math.sin(a * 5); return (.165 * q * math.cos(a), .155 + .15 * q * math.sin(a) * (1 if math.sin(a) > 0 else .98))
def d_lump(d, P_, k):
    d.polygon([P_(*lump(i / 60)) for i in range(60)], fill="#f08a35")
    for x, z, r in ((-.09, .23, .03), (.10, .10, .035), (-.10, .08, .025)): a, b = P_(x - r, z + r), P_(x + r, z - r); d.arc((*a, *b), 30, 170, fill="#c9601c", width=6)
    for s in (-1, 1): a, b = P_(s * .055 - .038, .245), P_(s * .055 + .038, .160); d.ellipse((*a, *b), fill="#ffffff", outline=INK, width=7); d.line([P_(s * .055 - s * .035, .285), P_(s * .055 + s * .035, .262)], fill=INK, width=10)
    q = [P_(-.05 + .0125 * i, .105 + .010 * (-1) ** i) for i in range(9)]; d.line(q, fill=INK, width=8, joint="curve"); a, b = P_(.128, .245), P_(.150, .20); d.ellipse((*a, *b), fill="#8fdcff", outline=INK, width=4)
HG = _em("hg"); HG.parent = SB; HG.location = (0, .05, BH + .004); LM = card("lump", outline(lump), d_lump, HG, .008, edge=.012, ol=.008); PU = []
for s in (-1, 1): q = T.ell(f"lpu{s}", (.017, .004, .021), (s * .055, -.008, .203), EYEM, c="noline", seg=16, rings=8); q.parent = HG; PU.append(q)
RAY = [star(f"ry{i}", "#ffe04a") for i in range(6)]; [_hull(o, .10, taper=0) for o in RAY]
KEY0 = sun.data.energy; NLE = 95; NL = T.point("nightl", (-.62, -1.05, 1.62), "#ffd9a0", 0, .25)      # soft warm pool on pig and face at night
def anim(f):
    late = f > 500; t = f - N if late else f                       # one clock through the loop
    for o in RAY: show(o, 0)
    w = math.sin(t * .30); nk = 0. if not late or f >= LAMP + 4 else (1. if f < LAMP else (.45, .22, .09, .03)[f - LAMP]); on = nk < .9
    grade(tuple(lerp(1, g, nk) for g in (.82, .69, .90))); sun.data.energy = KEY0 * lerp(1, .10, nk); NL.data.energy = NLE * nk; LS.data.materials[0] = SHDM[0 if on else 1]; VW[0].hide_render = nk > .5; VW[1].hide_render = nk <= .5
    PX, PY = -.20, -.04; PG.at(PX, PY, DT, -34)
    # girl: x along the bench
    HX = .06; go = ss((f - 44) / 15) if not late else 0; gx = lerp(HX, CX + .29, go); d = gx - HX; m = bump(f, 51.5, 8) ** .5 if not late else 0
    # coin and hand
    sl = PG.slotw(); hold_ = sl + V((.015, .03, .155)); hand_off = V((.030, .015, .062))
    if not late and f < 50 or late:
        cp_ = hold_ + V((.012 * math.sin(t * .30), 0, .010 * math.sin(t * .42)))
        if late: rest = V((-.02, .22, .98)); up = ss((f - 1031) / 12); cp_ = rest.lerp(cp_, up)
        h = cp_ + hand_off
        if not late and f >= DROP: h = h.lerp(V((HX - .235, .20, .93)), ss((f - DROP) / 9))
        CO.rotation_euler = (0, 0, PG.coin_rot() + .10 * math.sin(t * .3)); show(CO, 1)
        if not late and f >= DROP: u = f - DROP; CO.location = cp_ - V((.015 * min(1, u / 4), .03 * min(1, u / 4), .0062 * u * u)); show(CO, 1 if CO.location.z > sl.z - .075 else 0)
        else: CO.location = cp_
    else: show(CO, 0); h = None
    n = f - IN; sq = 1 if late or n < 0 else 1 - .13 * math.exp(-n / 5) * math.cos(n * .75); eye = (.6, .9) if t < IN else (0, 0)
    if late and f < 1031: eye = (0, 0)
    if late: PG.pose(1, yaw=10 * ss((f - 1010) / 10) * (1 - ss((f - 1036) / 10)) + 14 * ss((f - 1040) / 10), pitch=16 * ss((f - 1038) / 10), blink=pblink(f, 0) if f > 1012 else 0, look=(eye[0] * ss((f - 1038) / 8), eye[1] * ss((f - 1038) / 8)), brow="up" if f > 1040 else None)
    elif f < 50: PG.pose(sq, yaw=14, pitch=16 * (1 - ss((f - IN) / 4)), look=eye, blink=(0, 1, 1, 1, .5)[min(4, max(0, n - 3))] if 3 <= n < 8 else 0, brow="up" if f < IN + 3 else None, mouth="flat" if n < 8 else "smile")
    else: tk = ss((f - 82) / 6); PG.pose(1 - .03 * bump(f, CLAY, 4), yaw=14 + 34 * tk, tilt=-4 * tk, blink=pblink(f, 0, 67), brow="angry" if f >= CLAY - 1 else None, look=(.7 * tk, 0), mouth="smile" if f < 80 else "flat")
    if late:
        sh = bump(f, 1021, 11); lp = ss((f - 1041) / 8) * (1 - ss((f - 1056) / 8)); G.at(HX, .40, lerp(10, 0, ss((f - 1034) / 10)), .20)
        aL = V((HX + .20, .24, .86)).lerp(V((HX + .30, .16, 1.10)), sh).lerp(V((.35, .05, 1.03)), lp); aR = h if f >= 1031 else V((HX - .20, .24, .86)).lerp(V((HX - .30, .16, 1.10)), sh)
        if f < 1031: CO.location = aR + V((0, -.02, .05)); show(CO, 0 if f < 1026 else (f - 1025) / 5)
        elif f < 1043: aR = V((HX - .20, .24, .86)).lerp(h, ss((f - 1031) / 12)); CO.location = aR - hand_off.lerp(V((0, .02, -.05)), 1 - ss((f - 1031) / 12))
        G.pose(t, "rm_puzzle" if f < 1016 else "worried" if f < 1031 else "smile" if f < 1044 else "pt_huh", nb=f >= 1044 or f < 1031, armL=aL, armR=aR, head_tilt=.10 * sh + .06 * math.sin(t * .30) * ss((f - 1036) / 10), head_yaw=-.22 * ss((f - 1034) / 10), head_nod=.20 * ss((f - 1034) / 10), lean=.12 * ss((f - 1034) / 10), squash=1 - .03 * sh)
    elif f < 44:
        ln = ss((f - IN - 1) / 6); G.at(HX, .40, 0, .20); G.pose(t, "pt_huh" if f < IN + 1 else "tn_down" if f < IN + 5 else "rm_puzzle", nb=True, armL=(.20, -.16, .66), armR=h, head_tilt=.06 * math.sin(t * .30) * (1 - ln) - .12 * ln, head_yaw=-.22, head_nod=.20 + .10 * ln, lean=.12 + .05 * ln)
    elif f < 60: walk(G, f, gx, .42, 58 * bump(f, 51.5, 8) ** .5, d, m, expr="rm_puzzle" if f < 50 else "smile", nb=True); G.z = .20; G.ch.root.location.z = .20; bpy.context.view_layer.update()
    # the book opens
    op = ss((f - 62) / 11) if not late else 0; an = math.pi * op; CV.rotation_euler = (0, -an, 0); hd = V((CX + (BW - .03) * math.cos(an), BD / 2 - .02, DT + CT_ + BH + (BW - .03) * math.sin(an) + .02))
    if not late and f >= 60:
        gx = CX + .29; G.at(gx, .42, 0, .20); reachin = ss((f - 57) / 5); rel = ss((f - 68) / 5); hr = V((gx - .17, .26, .86)).lerp(hd, reachin) if f < 68 else V((CX + .02, BD / 2, 1.33)).lerp(V((gx - .24, .16, 1.05)), rel); pt = ss((f - CLAY + 5) / 5)
        hr = hr.lerp(V((CX + .16, .14, 1.10)), pt); reach(f, G, "R", hr)
        G.pose(f, "smile" if f < 74 else "gr_awe" if f < CLAY - 2 else "tn_cross", nb=True, armL=V((gx + .20, .20, .90)), armR=hr, head_yaw=-.25 * ss((f - 66) / 8), head_nod=.16, head_tilt=-.05 * pt + .03 * w, lean=.10)
    up = 0 if late else 1.0 - math.exp(-max(0, f - POP) / 2.2) * math.cos(max(0, f - POP) * .75); HG.rotation_euler = (-math.pi / 2 * (1 - up) if f >= POP else -math.pi / 2, 0, 0); tagv(HG, not late and f >= 72); sd = ss((f - CLAY + 2) / 3)
    for s, q in zip((-1, 1), PU): q.location.x = s * .055 + .015 * (sd * (-1 if f % 16 < 9 else 1)); q.location.z = .203 - .006 * sd
    HG.location.x = .004 * math.sin(f * 1.9) * sd
    for i, o in enumerate(RAY):
        u = (f - POP - 2) / 13; a = D2(20 + 28 * i); o.location = SB.location + V((.27 * math.cos(a) * (1 + .5 * u), .02, BH + .15 + .24 * math.sin(a) * (1 + .5 * u))); show(o, .035 * math.sin(math.pi * clamp(u)) if not late else 0)
    fk = lambda: V((PX, PY - .1, .85)); C0 = (.20, -2.12, 1.56), (-.085, .1, 1.10), 44
    if late: cams(f, [(1003, 0, 1069, (-.20, -2.38, 1.64), (-.10, .15, 1.09), 45, *C0, 0, 5, fk, .25)])
    else: cams(f, [(0, 0, 46, *C0, (.02, -1.92, 1.52), (-.10, .1, 1.09), 44, 0, 5, fk, .0), (42, 18, 90, (1.09, -2.45, 1.80), (1.10, .1, 1.14), 44, (1.13, -2.12, 1.66), (1.15, .05, 1.12), 44, 0, 5, lambda: V((CX + .1, 0, 1)), .2), (90, 9, 101, (CX, -1.05, 1.22), (CX, .05, 1.06), 44, (CX - .01, -.12, 1.10), (CX - .01, .05, 1.08), 40, 0, 6, lambda: V((CX, .04, 1.05)), .0)])
KICKS += [(IN, .35), (CLAY, .5)]
if __name__ == "__main__": run(anim)
