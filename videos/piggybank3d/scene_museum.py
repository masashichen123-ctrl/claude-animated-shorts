# The museum at night: glued pigs, one whole pig, the patient owner, three experts, no answer. 747-1002 "So finding an old one in one piece is rare. It means somebody was very patient. But why a pig? Museum experts have looked into it. Their answer is: unclear."
import os, sys; os.environ["BLIGHT"] = "interior"
from kit import *
from kit import _em, _hull, _cyl
F0, F1 = 747, 1002; WHOLE = 784; UP0, UP1 = 814, 829; DN0, DN1 = 866, 880; POPF = 893; IN0, IN1 = 936, 962; UNR, WORD = 970, 982
sun.data.energy *= .92; sun.data.color = (.92, .88, 1.0); PZ = .74; IX = 40.
# ---------------- hall
fl = T.box("floor", (40, 14, .1), (-2, -1, -.05), T.toon("mu_fl", "#ffffff", tex=tex("mu_floor", (1024, 1024), lambda d, S: (d.rectangle((0, 0, *S), fill="#5a4a9a"), [d.rectangle((i * 256, j * 256, i * 256 + 255, j * 256 + 255), fill="#6e5cb4", outline="#463a80", width=5) for i in range(4) for j in range(4) if (i + j) % 2], [d.line((i * 256 + 40, j * 256 + 210, i * 256 + 200, j * 256 + 40), fill="#7f6cc6", width=4) for i in range(4) for j in range(4) if (i + j) % 2])), shadow=(.56, .48, .82))); T.uv_box(fl, 2.4)
YB = 3.6; WAL = tn("muwall", "#4d5fbe", (.58, .52, .84)); WAL2 = tn("muwall2", "#3f3f98", (.58, .52, .84)); TRM = mk("mutrim", "#c9b4f0", shade=(.64, .56, .84)); T.box("bw", (40, .2, 9), (-2, YB + .1, 4.5), WAL); T.box("dado", (40, .10, 1.0), (-2, YB - .04, .5), WAL2); T.box("dadot", (40, .16, .09), (-2, YB - .06, 1.02), TRM); T.box("corn", (40, .3, .16), (-2, YB - .1, 5.4), TRM)
def nightw(d, S):
    w, h = S
    for y in range(h): q = y / h; d.line((0, y, w, y), fill=(int(lerp(44, 128, q)), int(lerp(48, 96, q)), int(lerp(150, 222, q))))
    R = random.Random(6); [d.ellipse((x - r, y - r, x + r, y + r), fill="#fff6d0") for x, y, r in ((R.uniform(0, w), R.uniform(0, h * .7), R.uniform(3, 7)) for _ in range(34))]; d.ellipse((w * .52, h * .14, w * .84, h * .14 + w * .32), fill="#fff0b0"); d.ellipse((w * .20, h * .82, w * 1.2, h * 1.3), fill="#3a3a8a"); d.ellipse((-w * .4, h * .86, w * .6, h * 1.3), fill="#33307a")
NGT = emit_tex("mu_night", tex("mu_night", (500, 1000), nightw))
for i, x in enumerate((-12.6, -9.0, -5.4, -1.8, 1.8, 5.4, 9.0)):
    n = 20; pts = [(x - .75, 1.35), (x + .75, 1.35)] + [(x + .75 * math.cos(math.pi * j / n), 3.55 + .75 * math.sin(math.pi * j / n)) for j in range(n + 1)]; bm = bmesh.new(); uv = bm.loops.layers.uv.new(); f_ = bm.faces.new([bm.verts.new((a, YB - .02, b)) for a, b in pts])
    for l in f_.loops: l[uv].uv = ((l.vert.co.x - x + .75) / 1.5, (l.vert.co.z - 1.35) / 2.95)
    T.mesh_obj(f"nw{i}", bm, NGT, W, smooth=False)
    arc = [V((x - .80, YB - .06, 1.30))] + [V((x - .80 * math.cos(math.pi * j / n), YB - .06, 3.55 + .80 * math.sin(math.pi * j / n))) for j in range(n + 1)] + [V((x + .80, YB - .06, 1.30))]
    for j, (a, b) in enumerate(zip(arc, arc[1:])): rod(f"na{i}{j}", a, b, .07, TRM, c="noline")
    box(f"ns{i}", 1.9, .30, .10, (x, YB - .12, 1.28), TRM, .015, c=W); box(f"nv{i}", .05, .06, 2.9, (x, YB - .06, 2.75), TRM, .008, c=W); [box(f"nh{i}{z}", 1.5, .06, .05, (x, YB - .06, z), TRM, .008, c=W) for z in (2.05, 2.8, 3.55)]
    xx = x + 1.8; o = lathe(f"col{i}", [(0, 0), (.36, 0), (.36, .12), (.28, .18), (.22, .28), (.20, 4.9), (.28, 5.05), (.34, 5.2), (0, 5.2)], TRM, W, 28); o.location = (xx, YB - .42, 0)
rn = T.box("runner", (40, 1.9, .012), (-2, -.9, .006), T.toon("mu_rug", "#ffffff", tex=tex("mu_rug", (512, 512), lambda d, S: (d.rectangle((0, 0, *S), fill="#a83a86"), d.rectangle((0, 20, 512, 44), fill="#ffc85a"), d.rectangle((0, 468, 512, 492), fill="#ffc85a"), [d.ellipse((x - 34, 222, x + 34, 290), outline="#ffc85a", width=8) for x in (64, 192, 320, 448)])), shadow=(.60, .46, .80))); T.uv_box(rn, 1.9)
# rope posts in front, they slide by close to the lens
for i in range(9):
    x = -8.4 + 1.5 * i
    if abs(x) < 1.3: continue
    o = lathe(f"rp{i}", [(0, 0), (.15, 0), (.15, .03), (.03, .06), (.03, .52), (.055, .55), (.055, .60), (0, .64)], GOLDW, "noline", 24); o.location = (x, -.95, 0); _hull(o, .008, taper=0)
    if i < 8 and abs(x + 1.5) > 1.3:
        p = [V((x + 1.5 * j / 10, -.95, .54 - .16 * math.sin(math.pi * j / 10))) for j in range(11)]
        for j, (a, b) in enumerate(zip(p, p[1:])): o = rod(f"rr{i}{j}", a, b, .026, mk("rope", "#e2466a", shade=(.60, .44, .74)), c="noline"); _hull(o, .006, taper=0)
# ---------------- plinths with glass covers
PL = mk("plinth", "#f0e4ff", shade=(.62, .56, .86)); PLB = mk("plinthb", "#8a6ad0", shade=(.60, .50, .82)); GLS = T.flat("mu_glass", "#cfeaff", 1.0, .10); GLN = T.flat("mu_glint", "#ffffff", 1.0, .32)
def plinth(n, x, w, d_, h): box(n + "a", w, d_, h - .10, (x, 0, (h - .10) / 2 + .04), PL, .012, c=W); box(n + "b", w + .14, d_ + .14, .10, (x, 0, .05), PLB, .012, c=W); box(n + "c", w + .10, d_ + .10, .06, (x, 0, h - .03), PLB, .012, c=W)
def cover(n, w, d_, h):
    e = _em(n)
    for sx in (-1, 1):
        for sy in (-1, 1): A(e, box(f"{n}v{sx}{sy}", .022, .022, h, (sx * w / 2, sy * d_ / 2, h / 2), GOLD, .003), .004)
    for z in (.011, h):
        for s in (-1, 1): A(e, box(f"{n}x{s}{z}", w, .022, .022, (0, s * d_ / 2, z), GOLD, .003), .004); A(e, box(f"{n}y{s}{z}", .022, d_, .022, (s * w / 2, 0, z), GOLD, .003), .004)
    q = box(n + "g", w - .01, d_ - .01, h - .01, (0, 0, h / 2), GLS); q.parent = e; q.visible_shadow = False
    for a, b in ((-.30, .05), (-.18, .025)): bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((a * w - b, -d_ / 2 - .004, h * .12), (a * w + b, -d_ / 2 - .004, h * .12), (a * w + b + .22 * w, -d_ / 2 - .004, h * .90), (a * w - b + .22 * w, -d_ / 2 - .004, h * .90))]); o = T.mesh_obj(f"{n}l{a}", bm, GLN, "noline", smooth=False); o.parent = e; o.visible_shadow = False
    return e
def cone(n, x, z0, z1, r0, r1, a, col="#ffe6a8"):
    o = lathe(n, [(r1, z1), (r0, z0)], T.flat("mu_cone" + n, col, 1.0, a), "noline", 40); o.location = (x, 0, 0); o.visible_shadow = False; return o
GX = (-4.55, -3.05, -1.55); GP = []; q0 = [dict(ear=(1, 0)), dict(ear=(0, 1)), dict(ear=(1, 1))]
for i, x in enumerate(GX):
    plinth(f"gp{i}", x, .78, .66, PZ); c = cover(f"gc{i}", .74, .60, .60); c.location = (x, 0, PZ); p = Pig(f"gl{i}", "java", .185, wob=.03, **q0[i]); GP.append(p); crack(f"cr{i}a", p, [(-.9, -.5), (-.2, -.25), (.15, .10), (.8, .05), (1.5, .35)]); crack(f"cr{i}b", p, [(.15, .10), (.05, .45), (.5, .75), (1.1, .9)]); crack(f"cr{i}c", p, [(.9, -.75), (1.3, -.3), (1.05, .1)]); picture(f"lb{i}", tex("mu_lab", (300, 130), lambda d, S: (d.rectangle((0, 0, *S), fill="#fff6dc"), [d.line((30, y, 270 - (y % 40) * 2, y), fill="#8a7ab0", width=9) for y in (32, 64, 96)])), .26, .11, (x, -.345, PZ - .18), c=W)
plinth("hp", 0, .98, .80, PZ); CV = cover("hc", .84, .68, .66); A(CV, rod("chain", V((0, 0, .66)), V((0, 0, 7))   , .012, GOLD, c="noline"), .004); box("stepb", 2.7, 1.1, .25, (0, 1.18, .125), PLB, .015, c=W)
CN = [cone("k1", 0, PZ + .02, 7.0, .62, .16, .13), cone("k2", 0, PZ + .02, 7.0, .46, .10, .10)]; SPT = T.point("spot", (0, -.7, 1.9), "#ffd08a", 0, .3)
# ---------------- thought cloud above the pig, with a day/night wheel at its back
CZ = 3.36; CLD = _em("cld"); CLM = T.toon("mu_cloud", "#ffffff", shadow=(.80, .76, .98), ao=False, emit=.25)
def wheel(d, S):
    w = S[0]; d.rectangle((0, 0, w, w), fill="#5cc0ff"); d.rectangle((0, w // 2, w, w), fill="#3b2f94"); d.ellipse((w * .40, w * .10, w * .60, w * .30), fill="#ffd84a"); [d.line((w * .5 + 118 * math.cos(a), w * .2 + 118 * math.sin(a), w * .5 + 150 * math.cos(a), w * .2 + 150 * math.sin(a)), fill="#ffd84a", width=14) for a in [math.tau * i / 12 for i in range(12)]]
    [d.ellipse((x * w - r, y * w - r * .6, x * w + r, y * w + r * .6), fill="#ffffff") for x, y, r in ((.18, .36, 60), (.25, .34, 50), (.80, .34, 66), (.72, .36, 44))]; d.ellipse((w * .41, w * .71, w * .59, w * .89), fill="#fff0b0"); d.ellipse((w * .46, w * .68, w * .62, w * .84), fill="#3b2f94"); R = random.Random(2); [d.ellipse((x - 7, y - 7, x + 7, y + 7), fill="#fff6d0") for x, y in ((R.uniform(.1, .9) * w, R.uniform(.55, .95) * w) for _ in range(30))]
WHM = emit_tex("mu_wheel", tex("mu_wheel", (1000, 1000), wheel)); bm = bmesh.new(); uv = bm.loops.layers.uv.new(); f_ = bm.faces.new([bm.verts.new((1.22 * math.cos(math.tau * i / 64), 0, 1.22 * math.sin(math.tau * i / 64))) for i in range(64)])
for l in f_.loops: l[uv].uv = (.5 + l.vert.co.x / 2.44, .5 + l.vert.co.z / 2.44)
WHE = T.mesh_obj("wheel", bm, WHM, "noline", smooth=False); WHE.parent = CLD; WHE.location = (0, .62, .10); PFR = []
for i in range(15): a = math.tau * i / 15; o = blob(f"cr{i}", (.36, .24, .33), (1.02 * math.cos(a), .48, .10 + 1.12 * math.sin(a)), CLM, "noline", i, 24, 16); _hull(o, .012, taper=0); o.parent = CLD; PFR.append(o)
for i, (x, y, z, r) in enumerate(((-.80, .20, -.98, .34), (-.38, .10, -1.04, .34), (.06, .08, -1.05, .36), (.48, .10, -1.04, .34), (.86, .20, -.96, .33))): o = blob(f"cf{i}", (r * 1.15, .42, r), (x, y, z), CLM, "noline", 20 + i, 26, 18); _hull(o, .012, taper=0); o.parent = CLD; PFR.append(o)
DT_ = [T.ell(f"dt{i}", (r, r * .8, r), (0, 0, 0), CLM, c="noline", seg=20, rings=14) for i, r in enumerate((.055, .085, .12))]; [_hull(o, .010, taper=0) for o in DT_]
# ---------------- inside the pig: thick clay wall with the slot, far away from the hall
def clayin(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#b0503a"); R = random.Random(3)
    for j in range(26): y = j * h / 26; d.line([(x, y + 9 * math.sin(x * .012 + j) + 5 * math.sin(x * .03 + j * 2)) for x in range(0, w + 20, 20)], fill=("#c4644a", "#9a4232")[j % 2], width=11)
    [d.ellipse((x, y, x + 9, y + 7), fill="#d88060") for x, y in ((R.uniform(0, w), R.uniform(0, h)) for _ in range(140))]
CIN = T.toon("mu_clayin", "#ffffff", tex=tex("mu_clayin", (1024, 1024), clayin), shadow=(.52, .38, .66), ao=False); SX_, SZ_ = .47, .185; bm = bmesh.new(); uv = bm.loops.layers.uv.new(); n = 72; yw = lambda u, v: 2.2 - .30 * (u * u + v * v) ** .5 * (u * u + v * v) ** .5; RG = []
for k in range(15):
    row = []
    for i in range(n):
        a = math.tau * i / n; ca, sa = math.cos(a), math.sin(a); q = (abs(ca) ** 4 + abs(sa) ** 4) ** -.25; u0, v0 = SX_ * ca * q, SZ_ * sa * q; t = max(0, k - 1) / 13; u, v = lerp(u0, 2.6 * ca, t ** 1.3), lerp(v0, 2.6 * sa, t ** 1.3); row.append(bm.verts.new((u, yw(u, v) + (.26 if k == 0 else 0), v)))
    RG.append(row)
for a, b in zip(RG, RG[1:]): [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]
for f_ in bm.faces:
    for l in f_.loops: l[uv].uv = (l.vert.co.x / 2.2 + .5, l.vert.co.z / 2.2 + .5)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
if sum(f_.normal.y for f_ in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
IW = T.mesh_obj("inwall", bm, CIN, "noline"); IW.location = (IX, 0, .12); lip = [V((IX + SX_ * 1.01 * math.cos(a) * (abs(math.cos(a)) ** 4 + abs(math.sin(a)) ** 4) ** -.25, 2.13, .12 + SZ_ * 1.03 * math.sin(a) * (abs(math.cos(a)) ** 4 + abs(math.sin(a)) ** 4) ** -.25)) for a in [math.tau * i / 40 for i in range(41)]]; [rod(f"lip{i}", a, b, .012, INKT, c="noline") for i, (a, b) in enumerate(zip(lip, lip[1:]))]
o = lathe("shaft", [(.16, 2.05), (.75, -.8)], T.flat("mu_shaft", "#ffe6a8", 1.0, .10), "noline", 40); o.visible_shadow = False; o.rotation_euler = (-math.pi / 2 + .25, 0, 0); o.location = (IX, -.05, -.30); o.scale = (1.5, .8, 1); INL = T.point("inl", (IX, 1.2, .3), "#ffc070", 60, .3)
SKN = T.flat("mu_skin", "#f4efff", 1.0); SKD = T.flat("mu_skind", "#cbbcec", 1.0); EYW = T.flat("mu_eyew", "#ffffff", 1.25)
def bigeye(n, iris, ring):
    e = _em(n); q = T.box(n + "s", (3.4, .02, 2.4), (0, .30, 0), SKN, "noline"); q.parent = e; m = _em(n + "m"); m.parent = e
    for nm, r, y, mt, sq in (("o", .222, .02, INKT, 1.0), ("w", .205, .0, EYW, 1.0)): o = _cyl(n + nm, r, .02, (0, y, 0), mt, X90, "noline"); o.parent = e
    for nm, r, y, mt in (("i", .118, -.02, T.flat("mu_ir" + iris[1:], iris)), ("p", .070, -.035, EYEM), ("g", .026, -.05, GLINT2)): o = _cyl(n + nm, r, .012, (0 if nm != "g" else -.045, y, 0 if nm != "g" else .05), mt, X90, "noline"); o.parent = m
    L = []
    for s in (-1, 1): h = _em(f"{n}h{s}"); h.parent = e; o = T.box(f"{n}l{s}", (.62, .015, .42), (0, -.07, s * .21), SKN, "noline"); o.parent = h; k = T.box(f"{n}k{s}", (.60, .018, .020), (0, -.075, 0), INKT, "noline"); k.parent = h; L.append(h)
    o = torus(n + "r", .335, .030, (0, -.16, 0), X90, mk("lr" + ring[1:], ring, gloss=.6), c="noline", seg=48, rs=12); o.parent = e; _hull(o, .008, taper=0); g = _cyl(n + "g", .33, .008, (0, -.15, 0), T.flat("mu_lens2", "#bfe9ff", 1.0, .16), X90, "noline"); g.parent = e; return e, m, L
EY = [bigeye("ea", "#5a8ae8", "#ffc23a"), bigeye("eb", "#4fae6a", "#e2466a")]
finish_uv()
# ---------------- actors
HP = Pig("hp_", "java", .235, wob=.02); JM = jman(); TP = Pig("tp", "java", .21, wob=.02); ML = mallet(); CU = [curator(i, f"cu{i}") for i in range(3)]; MG = [magnifier("mg0", .115), magnifier("mg1", .135)]; ST = [star(f"st{i}", "#ffe04a") for i in range(9)]; [_hull(o, .10, taper=0) for o in ST]; MO, MW = moth(); PF = puffs(8)
BRD = loft("beard", [(0, 0, .13, .055), (0, -.10, .165, .075), (.01, -.35, .150, .070), (-.01, -.62, .110, .055), (.02, -.86, .060, .035), (0, -1.0, .012, .010)], mk("beard", "#fbf6ff", shade=(.74, .70, .94)), "noline", 28); _hull(BRD, .008, taper=0); BRD.parent = JM.ch.head; BRD.location = (0, -RY * .86, -RZ * .52)
# magnified eye in the middle expert's lens
LE = _em("le"); LE.parent = MG[1]; LE.location = (0, -.012, .15 + .135)
for nm, r, y, mt in (("o", .108, 0, INKT), ("w", .098, -.004, EYW), ("i", .056, -.008, T.flat("mu_ir5a8ae8", "#5a8ae8")), ("p", .036, -.012, EYEM), ("g", .013, -.016, GLINT2)): o = _cyl("le" + nm, r, .004, (0 if nm != "g" else -.02, y, 0 if nm != "g" else .025), mt, X90, "noline"); o.parent = LE
# torch
TO = _em("torch"); A(TO, rod("toh", V((0, 0, -.08)), V((0, 0, .10)), .026, mk("torch", "#e2332f", gloss=.4), c="noline"), .006); A(TO, lathe("tok", [(0, .10), (.03, .10), (.055, .17), (0, .17)], GOLD, "noline", 24), .006); q = _cyl("tog", .05, .006, (0, 0, .172), T.flat("mu_tol", "#fff6c0", 2.0)); q.parent = TO; BM = lathe("tob", [(.045, .17), (.24, .80)], T.flat("mu_beam", "#fff2b0", 1.0, .22), "noline", 32); BM.parent = TO; BM.visible_shadow = False
# the scroll: rolls down the front of the plinth
SW_, SL = .96, .60; SCT = tex("mu_unclear", (1300, 812), lambda d, S: (d.rectangle((0, 0, *S), fill="#fff3d0"), d.rectangle((26, 26, S[0] - 26, S[1] - 26), outline="#d8a44a", width=10), d.text((S[0] / 2, S[1] * .52), "UNCLEAR", font=ImageFont.truetype(FONT, 268), fill="#c8283c", anchor="mm", stroke_width=8, stroke_fill="#33244a"))); bm = bmesh.new(); uv = bm.loops.layers.uv.new(); f_ = bm.faces.new([bm.verts.new(p) for p in ((-SW_ / 2, 0, -1), (SW_ / 2, 0, -1), (SW_ / 2, 0, 0), (-SW_ / 2, 0, 0))])
for l, q in zip(f_.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
SCR = T.mesh_obj("scr", bm, T.toon("mu_scr", "#ffffff", tex=SCT, shadow=(.80, .72, .90), ao=False, emit=.15), "noline", smooth=False); SCP = SCR.data.uv_layers[0]; SCB = T.box("scb", (SW_ + .024, .004, 1), (0, .004, -.5), INKT, "noline"); SCB.parent = SCR
ROL = _em("rol"); A(ROL, _cyl("rola", .042, SW_, (0, 0, 0), PAPER, (0, math.pi / 2, 0)), .007); [A(ROL, _cyl(f"rolk{s}", .026, .10, (s * (SW_ / 2 + .05), 0, 0), GOLD, (0, math.pi / 2, 0)), .006) for s in (-1, 1)]; TOPR = rod("topr", V((-SW_ / 2 - .04, 0, 0)), V((SW_ / 2 + .04, 0, 0)), .020, WOODP, c="noline"); _hull(TOPR, .006, taper=0)
SPX = ((-.62, .74, 24), (0, .92, 0), (.62, .74, -24))
def wz(a, z): a.z = z; a.ch.root.location.z = z; bpy.context.view_layer.update()
def anim(f):
    inside = IN0 <= f < IN1; grade((.96, .84, .98) if inside else (.84, .76, 1.05)); w = math.sin(f * .3); [show(o, 0) for o in [*ST, *PF]]; s_ = ss((f - WHOLE + 2) / 4)
    for o in CN: o.scale = (s_ + .001, s_ + .001, 1); o.hide_render = f < WHOLE - 2
    SPT.data.energy = 34 * s_ * (1 + .25 * bump(f, WHOLE + 2, 4)); INL.data.energy = 60 if inside else 0
    # the glued ones look after us as we pass, and at the whole one
    camx = lerp(GX[0], 0, ss((f - 745) / 40))
    for i, (p, x) in enumerate(zip(GP, GX)):
        lk = clamp((camx - x) * 40, -26, 44); p.at(x, .0, PZ, -30); fall = bump(f, 754 + 9 * i, 4); p.pose(1 - .03 * fall, yaw=lk * .8, tilt=(-8, 7, -5)[i] + 2 * w, blink=pblink(f, i, 31), brow=("sad", "up", "sad")[i], mouth=("flat", "smile", "flat")[i], look=(.5 * clamp((camx - x)), 0))
    # hero
    blow = bump(f, 951, 5); nod = 0; HP.at(0, -.02, PZ + .0, -30); pr = ss((f - WHOLE) / 6) * (1 - ss((f - 808) / 8)); lookup = ss((f - 812) / 6) * (1 - ss((f - 872) / 6)); self_ = bump(f, 884, 8); sh = ss((f - 893) / 5) * (1 - ss((f - 966) / 6)); un = ss((f - WORD - 2) / 5)
    HP.pose(1 + .05 * bump(f, WHOLE + 3, 5) - .05 * bump(f, POPF + 2, 5), yaw=-20 * (1 - s_) + 8 * pr + 34 * self_ + 24 * math.sin((f - 893) * .115) * sh + 6 * un, pitch=4 + 9 * pr + 20 * lookup - 10 * un, tilt=3 * w * (1 - sh) + 5 * bump(f, 990, 10), blink=1 if WHOLE - 8 < f < WHOLE or pr and 794 <= f < 798 else pblink(f, 7, 46), brow="smug" if WHOLE <= f < 876 else "up" if f < 966 else "sad" if f < WORD + 3 else "smug", mouth="smile" if WHOLE <= f < 876 or f > WORD + 6 else "flat", look=(.6 * math.sin((f - 893) * .115) * sh, .8 * lookup - .8 * un * (f < 992)), wide=.14 * sh)
    for i, o in enumerate(ST[:7]): u = ((f - WHOLE - 1 - i * 3) / 13); a = 2.4 * i; o.location = V((.42 * math.cos(a), -.42, PZ + .30 + .30 * math.sin(a))); show(o, (.05 + .02 * (i % 2)) * math.sin(math.pi * clamp(u)) if f < 830 else 0)
    # cover goes up on its chain
    cu = ss((f - POPF - 2) / 16) if f > POPF else 0; CV.location = (0, 0, PZ + 3.2 * cu ** 1.4 + .012 * math.sin(f * 2) * (0 < cu < 1)); CV.rotation_euler = (0, 0, .15 * cu)
    # thought cloud
    cs = key(f, (813, 0.), (826, 1.06), (830, 1.), (866, 1.), (878, 0.)); on = cs > .01 and not inside; CLD.location = (0, .15, CZ + .02 * w); CLD.scale = (max(cs, .001),) * 3; tagv(CLD, on)
    for i, o in enumerate(DT_): u = ss((f - 810 - 4 * i) / 5) * (1 - ss((f - 872 + 2 * i) / 5)); o.location = (.16 + .10 * i, -.06, 1.50 + .27 * i + .015 * math.sin(f * .2 + i)); show(o, u)
    spn = max(0, f - 829); turn = -math.tau * (3.0 * ss(spn / 42) ** 1.0); WHE.rotation_euler = (0, turn, 0)
    if on:
        k = cs; fz = CZ - .72 + .02 * w; bx = -.30 * k; JM.at(bx, .22, 24, fz); hz = key(f, (826, 0.), (833, 1.), (842, 1.), (852, 0.)); sg = ss((f - 846) / 8); grip = V((bx - .22, .02, fz + .70)).lerp(V((bx - .10, .12, fz + 1.26)), hz); shk = .012 * math.sin(f * 2.4) * (836 < f < 846); hL = V((bx + .24, .10, fz + .72)).lerp(V((bx + .04, -.10, fz + .76)), sg)
        JM.pose(f, "ck_strain" if f < 840 else "worried" if f < 849 else "bored" if f < 857 else "happy", nb=f < 849, armL=hL, armR=grip + V((shk, 0, 0)), head_nod=.10 + .10 * sg, head_tilt=.05 * w, squash=1 - .03 * sg); JM.ch.root.scale = (k,) * 3
        d_ = V((-.10, -.18, .96)).lerp(V((-.20, .45, .86)), hz).normalized(); ML.location = grip + V((shk, 0, 0)); ML.rotation_euler = d_.to_track_quat("Z", "Y").to_euler(); show(ML, k); tagv(ML, True)
        gb = key(f, (841, .001), (848, .30), (853, .52), (859, .93), (863, .90)); BRD.scale = (min(1, .5 + gb), min(1, .5 + gb), gb); BRD.rotation_euler = (-(.10 + .10 * sg), .05 * w, 0); tagv(BRD, gb > .01)
        TP.at(.36 * k, .06, fz + .0, -34); TP.pose(1, k=k, yaw=6 + 8 * w * .4, pitch=4 + 12 * hz, blink=pblink(f, 2, 33) if f < 848 else 1 if f < 858 else 0, brow="sad" if f < 846 else "smug", mouth="flat" if f < 846 else "smile", look=(-.6 * hz, .5 * hz))
    else: JM.at(-60, 0, 0); ML.location = (-60, 0, 0); TP.hide(); tagv(BRD, False)
    # the three experts
    g_ = ss((f - 966) / 6); wd = ss((f - WORD - 1) / 4); nodk = lambda i: .16 * max(0, math.sin((f - 987 - i * 2) * .42)) * (f > 986)
    for i, (a, (x, y, yw_)) in enumerate(zip(CU, SPX)):
        if f < 878 or inside: a.at(-50 - 2 * i, 0, 0); continue
        ex = "smile" if f < POPF + 8 else ("tn_glad", "gr_awe", "ck_awe")[i] if f < 912 else ("skeptical", "pt_ooh", "rm_puzzle")[i] if f < 966 else ("neutral", "worried", "skeptical")[i] if f < WORD + 2 else ("bored", "rm_puzzle", "neutral")[i]; hn = .24 * ss((f - 910) / 6) * (1 - g_) + nodk(i); up_ = -.22 * bump(f, 902, 9)
        if i != 1:
            s = -1 if i == 0 else 1; u = ss((f - 878) / 15); x0 = s * 2.7; xx = lerp(x0, x, u); d = abs(xx - x0); m = clamp((893 - f) / 4); wrk = ss((f - 908) / 7) * (1 - g_)
            hl, hr = V((xx + .21, y - .14, .97)), V((xx - .21, y - .14, .97)); osc = math.sin(f * .17 + i)
            tool = V((s * (.40 + .03 * osc), .42, 1.20 + .03 * math.cos(f * .13 + i)))
            if i == 0: hl = hl.lerp(tool, wrk)
            else: hr = hr.lerp(tool, wrk)
            sc_ = ss((f - 968) / 4) * (1 - ss((f - 1003) / 6)) 
            if i == 0: hr = hr.lerp(V((xx - .15, y - .23, 1.18)), wd)        # chin
            walk(a, f, xx, y, lerp(-s * 70, yw_, ss((f - 886) / 8)), d, m, expr=ex, nb=i == 0 and f > 896, armL=hl, armR=hr, head_nod=hn + up_, head_tilt=.05 * math.sin(f * .2 + i) - .08 * wd * s, lean=.08 * wrk); wz(a, .25 if u > .55 else .25 * ss((u - .40) / .15))
            if f > 900 and wrk > .9: reach(f, a, "L" if i == 0 else "R", tool + V((0, 0, .0)))
            if i == 0: MG[0].location = a.ch.hand_world("L"); d_ = V((.62, -.55, .16 + .2 * osc)).normalized(); MG[0].rotation_euler = (V((0, 0, 1)).lerp(d_, wrk)).normalized().to_track_quat("Z", "Y").to_euler(); tagv(MG[0], True)
            else: TO.location = a.ch.hand_world("R"); d_ = (V((0, -.05, PZ + .30)) - V(TO.location)).normalized(); TO.rotation_euler = (V((0, -.2, 1)).lerp(d_, wrk)).normalized().to_track_quat("Z", "Y").to_euler(); tagv(TO, True); BM.hide_render = not (912 < f < 968)
        else:
            up = 1 - (1 - clamp((f - 889) / 6)) ** 2 if f < 895 else 1 + .05 * bump(f, 896, 4); a.at(0, y, 0, .30 - 1.35 * (1 - up)); hm = ss((f - 913) / 6) * (1 - g_); lens = V((-.02 - .10 - .03 * w * .3, y - .26, 1.18)); hr = V((-.24, y - .18, 1.02)).lerp(lens, hm); hl = V((.24, y - .18, 1.02)); laid = ss((f - 965) / 5); fr = V((.0, .0, 0))
            hl = hl.lerp(V((.20, y - .30, 1.16)), laid * (1 - ss((f - 976) / 6))); hr = hr.lerp(V((-.20, y - .30, 1.16)), laid * (1 - ss((f - 976) / 6))); sp_ = ss((f - WORD) / 5); hl = hl.lerp(V((.36, y - .10, 1.24)), sp_); hr = hr.lerp(V((-.36, y - .10, 1.24)), sp_)
            a.pose(f, ex, nb=f > 896, armL=hl, armR=hr, head_nod=hn * .7 + up_ + .12 * hm, head_tilt=.05 * w + .10 * sp_, lean=.10 * hm); MG[1].location = a.ch.hand_world("R") + V((0, -.03, 0)); MG[1].rotation_euler = (.12, .50 * hm - .3 * (1 - hm), 0); tagv(MG[1], f < 972); [setattr(q, "hide_render", not (916 < f < 966)) for q in LE.children]; LE.location.x = .010 * math.sin(f * .3)
    if f < 878 or inside: [tagv(o, False) for o in (*MG, TO)]
    elif f >= 972: tagv(MG[1], False)
    # scroll
    L = SL * clamp((f - UNR) / (WORD - UNR)) ** 1.6; b = .03 * math.exp(-max(0, f - WORD) / 4) * math.cos((f - WORD) * .9) if f >= WORD else 0; L = max(.004, L - b); y_ = -.485; con = f >= 964 and not inside; dropin = 1 - ss((f - 964) / 5); zt = PZ + .035 + .8 * dropin; SCR.location = (0, y_, zt); SCR.scale = (1, 1, L); TOPR.location = (0, y_ - .0, zt + .012); ROL.location = (0, y_ - .035, zt - L); ROL.rotation_euler = (L / .042, 0, 0)
    for l, v in zip(SCP.data, (1 - L / SL, 1 - L / SL, 1, 1)): l.uv[1] = v
    for o in (SCR, SCB, TOPR): o.hide_render = not con
    [setattr(q, "hide_render", not con) for q in TOPR.children]; tagv(ROL, con); show(ROL, 1 - .35 * L / SL); ROL.scale.x = 1
    if WORD <= f < WORD + 14: pose_puffs(PF, (0, y_ - .05, zt - SL), .55, (f - WORD) / 14, .035)
    # inside
    for k_, (e, m, Ls) in enumerate(EY):
        t = f - (938 if k_ == 0 else 951); of = 950; a_ = ss(t / 5); x = lerp(1.35, 0, a_) if k_ == 0 else lerp(-1.4, 0, a_); 
        if k_ == 0: x -= -1.5 * ss((f - 948) / 6)
        e.location = (IX + x + .02 * math.sin(f * .3), 2.62 - .012 * k_, .12 + .015 * math.sin(f * .4)); tagv(e, inside); gz = math.sin(f * .42 + k_); m.location = (.055 * gz, 0, -.03 + .03 * math.cos(f * .3)); m.scale = (1 + .12 * math.sin(f * .5), 1, 1 + .12 * math.sin(f * .5)); bl = max(bump(f, 946, 3), bump(f, 957.5, 3.4)) * 1.; [setattr(h, "location", (0, 0, s * (.215 * (1 - bl) - .0 * s * bl))) for s, h in zip((-1, 1), Ls)]
    if inside: t = f - IN0; MO.location = (IX - .30 + .024 * t, 1.05 + .10 * math.sin(t * .3), -.42 + .16 * math.sin(t * .45) + .012 * t); flap(MW, f); show(MO, 1.9)
    else: show(MO, 0)
    fh = lambda: V((0, -.1, PZ + .3)); fc = lambda: V((0, 0, CZ)); fi = lambda: V((IX, 2.1, .1)); ho = (.10, -2.15, 1.50), (.0, .02, 1.02), 45
    if inside: cams(f, [(IN0, 0, IN1 + 1, (IX, -.32, -.02), (IX, 2.2, .06), 46, (IX, .22, .05), (IX, 2.2, .10), 46, 3, 5, fi, .2)])
    else:
        cams(f, [(747, 0, 798, (GX[0] + .10, -1.95, 1.50), (GX[0], .0, .98), 45, *ho, 0, 5, lambda: V((camx, -.1, 1)), .35), (784, 14, 822, *ho, (-.05, -1.90, 1.40), (.0, .02, 1.06), 45, 0, 5, fh, .1), (UP0, 15, 870, (0, -3.05, 3.05), (0, .3, 3.32), 46, (.05, -2.80, 3.10), (0, .3, 3.34), 46, 0, 5, fc, .1), (DN0, 14, 912, (.05, -2.55, 1.60), (0, .1, 1.10), 45, (-.05, -2.75, 1.72), (0, .2, 1.13), 45, 0, 5, fh, .1), (905, 14, 937, (-.05, -2.55, 1.75), (0, .15, 1.10), 45, (.05, -2.05, 1.72), (.02, .12, 1.12), 44, 0, 5, fh, .0) if f < IN0 else
                 (IN1, 0, 975, (0, -2.75, 1.70), (0, .15, 1.10), 45, (0, -2.60, 1.68), (0, .15, 1.08), 45, 0, 5, fh, .0), (973, 9, 1003, (.0, -2.65, 1.42), (0, .15, .82), 45, (.04, -2.42, 1.40), (0, .15, .80), 45, 0, 5, lambda: V((0, -.4, .6)), .3)])
KICKS += [(WHOLE, .3), (POPF, .3), (WORD, .7)]
if __name__ == "__main__": run(anim, cut=False)
