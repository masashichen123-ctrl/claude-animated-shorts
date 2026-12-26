# The workshop hall. 605-873: "So his company built an oven. The first one was almost six feet tall. It weighed 750 pounds, and it cost about $5,000."
import os; os.environ["BLIGHT"] = "golden"
from kit import *; from kit import _em, _hull, _cyl
WIPE_, OPEN, OVEN, FIRST, TALL, LIFT, SLAM, BOSS, PRICE, DOLL = 596, 616, 640, 653, 709, 737, 765, 783, 826, 855
YB, HX, HZ, OY, ZD = 2.2, 1.32, 2.50, .55, .12
# ---------------- set
BR = T.toon("hl_br", "#ffffff", tex=P.brick("mw_brick", "#d9603f", "#8a3a3c", n_rows=12, n_cols=4, size=1024), shadow=SH); CRM = trim_mat("#ffe2a0"); BEAM = T.toon("hl_beam", "#3f55a8", shadow=SH)
def slab(d, S): q = S[0] / 2; [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill=("#7f88c8", "#8c95d6")[(i + j) % 2]) for i in range(2) for j in range(2)]; [d.rectangle((0, k * q - 4, S[0], k * q + 4), fill="#5f66a6") for k in range(3)]; [d.rectangle((k * q - 4, 0, k * q + 4, S[1]), fill="#5f66a6") for k in range(3)]
FLR = T.toon("hl_floor", "#ffffff", tex=tex("mw_hallf", (1024, 1024), slab), shadow=SH)
for i, (a, b, y0, y1) in enumerate(((-5, -1.6, -6.6, YB), (-1.6, 1.6, -6.6, YB), (1.6, 5, -6.6, YB), (-1.8, 1.8, YB, 6.2))): f_ = T.box(f"floor{i}", (b - a, y1 - y0, .1), ((a + b) / 2, (y0 + y1) / 2, -.05), FLR, c="noline"); T.uv_box(f_, 1.8)
w_ = lattice("bwall", ((-5, -HX), (HX, 5)), ((HZ, 7.0),), YB, YB + .18, BR); T.uv_box(w_, 1.7)
lattice("dfr", ((-HX - .16, -HX + .02), (HX - .02, HX + .16)), ((HZ - .02, HZ + .18),), YB - .08, YB + .24, CRM)
T.box("beam", (10, .26, .30), (0, YB - .12, 4.15), BEAM); [T.box(f"col{i}", (.30, .26, 7), (x, YB - .14, 3.5), BEAM) for i, x in enumerate((-2.45, 2.45))]; T.box("skl", (3.4, .06, .30), (-3.2, YB - .02, .15), T.toon("hl_sk", "#8a3352", shadow=SH)); T.box("skr", (3.4, .06, .30), (3.2, YB - .02, .15), T.toon("hl_sk2", "#8a3352", shadow=SH))
# the room behind the doors: warm light, pipes
def back(d, S):
    w, h = S
    for y in range(h): k = y / h; d.line((0, y, w, y), fill=tuple(int(lerp(a, b, k)) for a, b in zip((255, 176, 62), (255, 226, 128))))
    for i in range(14): a = math.tau * i / 14; d.polygon([(w / 2, h * .62), (w / 2 + w * math.cos(a), h * .62 + w * math.sin(a)), (w / 2 + w * math.cos(a + .2), h * .62 + w * math.sin(a + .2))], fill="#ffe9a0")
picture("glowbk", emit_name := tex("mw_hback", (900, 800), back), 3.7, 3.3, (0, 6.0, 1.6)); [T.box(f"sdw{i}", (.1, 4.0, 3.6), (s * 1.75, 4.2, 1.7), T.toon("hl_side", "#e0874a", shadow=SH)) for i, s in enumerate((-1, 1))]; T.box("sdc", (3.7, 4.0, .1), (0, 4.3, 3.3), T.toon("hl_sidec", "#b85c48", shadow=SH))
# doors
DR_ = []; DM = T.toon("hl_door", "#ffffff", tex=P.planks("mw_doorw", "#2fa08c", "#1a5f68", 4, knots=False, nails=False, size=512), shadow=SH)
for s in (-1, 1):
    e = _em(f"door{s}"); e.location = (s * HX, YB - .10, 0); w = HX - .012; q = box(f"dp{s}", w, .07, HZ - .05, (-s * w / 2, 0, HZ / 2), DM, .012); T.uv_box(q, 1.3); A(e, q, .012)
    for k, z in enumerate((.42, 1.98)): A(e, box(f"ds{s}{k}", w - .10, .03, .13, (-s * w / 2, -.045, z), GLD, .010), .007); [A(e, T.ell(f"dn{s}{k}{i}", (.022,) * 3, (-s * (.16 + .34 * i), -.064, z), STEEL2, c="noline", seg=12, rings=8), .004) for i in range(4)]
    A(e, _cyl(f"dw{s}", .24, .05, (-s * w / 2, -.040, 1.42), GLD, (math.pi / 2, 0, 0)), .008); q = _cyl(f"dg{s}", .195, .05, (-s * w / 2, -.050, 1.42), T.flat("hl_dg", "#ffd977"), (math.pi / 2, 0, 0)); q.parent = e
    A(e, rod(f"dh{s}", V((-s * (w - .10), -.09, .92)), V((-s * (w - .10), -.09, 1.24)), .022, RED, c="noline"), .006); DR_.append((s, e))
LB = glow("lbeam", (0, YB + .1, 1.3), 1.5, "#ffd36a", .55); FLG = T.cyl("flg", 1.0, .004, (0, 1.2, .010), T.flat("hl_flg", "#ffdc7a", 1., .35), c="noline", seg=40); FLG.visible_shadow = False
# high windows, lamps, pipes, gears
for i, x in enumerate((-.92, .92)):
    picture(f"hw{i}", tex("mw_hwin", (600, 400), lambda d, S: ([d.line((0, y, S[0], y), fill=tuple(int(lerp(a, b, y / S[1])) for a, b in zip((120, 190, 255), (255, 236, 170)))) for y in range(S[1])], [d.ellipse((x_, y_, x_ + 170, y_ + 60), fill="#fffaf0") for x_, y_ in ((60, 90), (330, 200), (400, 70))])), 1.26, .74, (x, YB - .03, 3.42), c="noline", d=.02); lattice(f"hwf{i}", ((x - .70, x - .60), (x - .23, x - .18), (x + .18, x + .23), (x + .60, x + .70)), ((2.98, 3.08), (3.40, 3.45), (3.77, 3.87)), YB - .13, YB - .008, CRM)
LMP = []
for i, (x, y) in enumerate(((-.95, .3), (.95, .3))): e = _em(f"lamp{i}"); e.location = (x, y, 3.05); A(e, rod(f"lmr{i}", V((0, 0, .15)), V((0, 0, 4)), .012, INKT, c="noline"), 0); A(e, lathe(f"lms{i}", [(.05, .19), (.28, 0), (.27, 0), (.04, .17)], sf("lampg", "#2fa08c"), "noline", 36), .010); q = T.ell(f"lmg{i}", (.10, .10, .075), (0, 0, .01), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=18, rings=10); q.parent = e; LMP.append(e)
def gear(n, r, k, loc, m):
    e = _em(n); e.location = loc; N = k * 4; pts = [(r * (1.0 if i % 4 in (0, 1) else .84) * math.cos(math.tau * (i + .5) / N), r * (1.0 if i % 4 in (0, 1) else .84) * math.sin(math.tau * (i + .5) / N)) for i in range(N)]; o = prism(n + "a", pts, 0, .06, m, e, .010) if 0 else None
    bm = bmesh.new(); a = [bm.verts.new((x, -.05, z)) for x, z in pts]; b = [bm.verts.new((x, .0, z)) for x, z in pts]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % N], a[(i + 1) % N])) for i in range(N)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(n + "m", bm, m, "noline", smooth=False), .010); A(e, _cyl(n + "h", r * .30, .08, (0, -.05, 0), DARK, (math.pi / 2, 0, 0)), .007); return e
GR = [gear("g1", .36, 12, (-2.02, YB - .10, 2.10), sf("gr1", "#ffb52e")), gear("g2", .24, 8, (-1.86, YB - .10, 1.52), sf("gr2", "#ff6a4a")), gear("g3", .32, 11, (2.02, YB - .10, 2.30), sf("gr3", "#8a5be0"))]
picture("plan", tex("mw_plan", (520, 700), lambda d, S: (d.rectangle((0, 0, *S), fill="#2f6fd0"), [d.line((0, y, S[0], y), fill="#4a86de", width=3) for y in range(0, 700, 50)], [d.line((x, 0, x, S[1]), fill="#4a86de", width=3) for x in range(0, 520, 50)], [d.rounded_rectangle(b, 16, outline="#eaf4ff", width=9) for b in ((120, 90, 400, 610), (155, 200, 330, 380), (150, 430, 370, 480))], [d.ellipse((160 + 75 * i, 500, 210 + 75 * i, 550), outline="#eaf4ff", width=8) for i in range(3)], d.line((70, 90, 70, 610), fill="#ffe04a", width=8))), .62, .84, (1.98, YB - .05, 1.42), d=.02)
def crate(n, x, y, z, s, yw, c="#e0954a"): e = _em(n); e.location = (x, y, z); e.rotation_euler = (0, 0, D2(yw)); A(e, box(n + "a", s, s, s, (0, 0, s / 2), sf("crate" + c[1:], c), .012), .010); [A(e, box(f"{n}b{k}", s * .94, .03, s * .15, (0, -s / 2 - .008, s * zz), sf("crateb", "#ffc27a"), .008), .005) for k, zz in enumerate((.14, .86))]; q = box(n + "d", s * .92, .025, s * .13, (0, -s / 2 - .004, s * .5), sf("crateb", "#ffc27a"), .008); q.rotation_euler = (0, .62, 0); A(e, q, .005)
crate("c1", -2.05, 1.25, 0, .72, 8); crate("c2", -2.10, 1.28, .725, .50, -12, "#c9743a"); crate("c3", 2.10, 1.15, 0, .66, -10, "#c9743a"); crate("c4", -1.72, .35, 0, .42, 22); crate("c5", 2.05, 1.22, .665, .44, 14)
for i, (x, y, c) in enumerate(((1.78, .42, "#e2433a"), (2.22, .20, "#ffb52e"))): o = lathe(f"brl{i}", [(0, 0), (.19, 0), (.205, .02), (.205, .20), (.215, .22), (.205, .24), (.205, .42), (.215, .44), (.205, .46), (.205, .66), (.19, .68), (0, .68)], sf("brl" + c[1:], c, gloss=.3), "noline", 40, smooth=True); o.location = (x, y, 0); _hull(o, .010, taper=0)
def pipe(n, P_, r, m): [_hull(rod(f"{n}{i}", V(a), V(b), r, m, c="noline"), .008, taper=0) for i, (a, b) in enumerate(zip(P_, P_[1:]))]; [_hull(T.ell(f"{n}j{i}", (r * 1.5,) * 3, p, GLD, c="noline", seg=16, rings=10), .007, taper=0) for i, p in enumerate(P_)]
pipe("p1", [(-4.6, YB - .16, 2.72), (-1.62, YB - .16, 2.72), (-1.62, YB - .16, 4.0)], .050, sf("pip1", "#ff8a4c")); pipe("p2", [(4.6, YB - .16, 2.86), (1.64, YB - .16, 2.86), (1.64, YB - .16, 4.0)], .050, sf("pip2", "#35b56a"))
# foreground on the floor
hz_ = T.box("hazard", (9, .20, .020), (0, -1.02, .012), T.toon("hl_haz", "#ffffff", tex=tex("mw_haz", (512, 128), lambda d, S: (d.rectangle((0, 0, *S), fill="#ffc92e"), [d.polygon([(i * 128, 128), (i * 128 + 64, 128), (i * 128 + 128, 0), (i * 128 + 64, 0)], fill="#3a3270") for i in range(-1, 4)])), shadow=SH), c="noline"); T.uv_box(hz_, .8)
TB_ = _em("toolbox"); TB_.location = (-.66, -1.52, 0); TB_.rotation_euler = (0, 0, .35); A(TB_, box("tba", .46, .24, .20, (0, 0, .105), RED, .02), .010); A(TB_, box("tbb", .48, .26, .05, (0, 0, .215), sf("tbl", "#ff7a5a"), .015), .008); A(TB_, rod("tbh", V((-.12, 0, .31)), V((.12, 0, .31)), .016, GLD, c="noline"), .006); [A(TB_, rod(f"tbk{s}", V((s * .12, 0, .23)), V((s * .12, 0, .31)), .012, GLD, c="noline"), .005) for s in (-1, 1)]; A(TB_, box("tbc", .07, .03, .07, (0, -.13, .19), GLD, .01), .005)
SPN = _em("spanner"); SPN.location = (.02, -1.66, .022); SPN.rotation_euler = (0, 0, -.5); A(SPN, box("spa", .30, .040, .024, (0, 0, 0), STEEL2, .008), .007); [A(SPN, _cyl(f"spb{s}", .045, .026, (s * .16, 0, 0), STEEL2, (0, 0, 0)), .007) for s in (-1, 1)]
CO_ = _em("coil"); CO_.location = (.78, -1.48, 0); [A(CO_, torus(f"coi{i}", .17 - .012 * i, .028, (0, 0, .030 + .044 * i), (0, 0, 0), sf("rope", "#ffb36a"), c="noline", seg=36, rs=10), .007) for i in range(3)]
finish_uv()
# ---------------- cast and props
PC = Percy(); PC.stain(0); show(PC.pk, 0); TN_ = tiny(); BO = bigboss(); OV = Oven(); PW = PopWipe(); DU = Dust(); D2_ = Dust("dv", 8); ST = stars(6); PF = puffs(8)
DL = _em("dolly"); A(DL, box("dlb", .98, .82, .05, (0, 0, .092), sf("dolly", "#e2433a"), .012), .008); WH = []
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): e = _em(f"wh{i}"); A(e, _cyl(f"wha{i}", .045, .045, (0, 0, 0), INKT, (0, math.pi / 2, 0)), .005); A(e, _cyl(f"whb{i}", .022, .052, (0, 0, 0), GLD, (0, math.pi / 2, 0)), 0); WH.append((e, sx, sy))
FT = .305; BLH = 2.02; TX_, TY_ = -.575, .20
def rule(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ffd21f"); I = "#2a2040"; px = h / BLH
    for i in range(1, 7):
        y = h - i * FT * px; d.rectangle((0, y - 5, w * .62, y + 5), fill=I); [d.rectangle((0, y + k * FT * px / 4 - 3, w * .30, y + k * FT * px / 4 + 3), fill=I) for k in (1, 2, 3)]; im = Image.new("RGB", (w, int(FT * px * .62)), "#ffd21f"); word(ImageDraw.Draw(im), im.size, str(i), "#e2332f" if i == 6 else I, .62, 0); d._image.paste(im, (0, int(y + 14)))
from PIL import Image, ImageDraw
BL = _em("blade"); q = picture("blp", tex("mw_rule", (120, 2000), rule), .105, BLH, (0, 0, BLH / 2), BL, d=.012); A(BL, box("blh", .125, .05, .03, (0, 0, BLH + .012), RED, .008), .006); CS = _em("case"); CS.location = (TX_, TY_ + .010, 0); A(CS, box("csa", .19, .13, .15, (0, .0, .078), RED, .03), .008); A(CS, _cyl("csb", .045, .02, (0, -.068, .080), GLD, (math.pi / 2, 0, 0)), .005)
# cracks in the floor under the oven
def cracks():
    bm = bmesh.new(); r = random.Random(8)
    for i in range(9):
        a = math.pi * (1.04 + .92 * i / 8); p = V((.48 * math.cos(a), .42 * math.sin(a), 0)); L = r.uniform(.42, .85); w = .040; n = 5; prev = None
        for k in range(n + 1): d_ = V((math.cos(a), math.sin(a) * .9, 0)); t = V((-d_.y, d_.x, 0)); c = p + d_ * L * k / n + t * (.045 * (-1) ** k * (0 < k)); ww = w * (1 - k / n) + .002; A_ = bm.verts.new(c - t * ww / 2); B_ = bm.verts.new(c + t * ww / 2); prev and bm.faces.new((prev[0], A_, B_, prev[1])); prev = (A_, B_)
    [setattr(f_, "smooth", False) for f_ in bm.faces]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj("crk", bm, T.flat("hl_crk", "#2f2a5c"), "noline", smooth=False)
CK = cracks(); CK.location = (0, OY, .009); CK.visible_shadow = False
def bill(d, S):
    w, h = S; I = "#2a2040"; d.rectangle((0, 0, w, h), fill="#fff6da"); d.rectangle((26, 26, w - 26, h - 26), outline="#e2433a", width=10); cx = w / 2
    d.rounded_rectangle((cx - 95, 70, cx + 95, 330), 18, fill="#c3cee2", outline=I, width=9); d.rounded_rectangle((cx - 66, 105, cx + 40, 205), 12, fill="#ffb93a", outline=I, width=8); [d.ellipse((cx - 66 + 48 * i, 235, cx - 30 + 48 * i, 271), fill="#ffffff", outline=I, width=6) for i in range(3)]; [d.rectangle((cx - 50, 292 + 14 * i, cx + 50, 297 + 14 * i), fill=I) for i in range(2)]
    [d.rounded_rectangle((90, 372 + 30 * i, w - 90 - 60 * i, 384 + 30 * i), 6, fill="#b9b2c9") for i in range(2)]; im = Image.new("RGB", (w - 80, 190), "#fff6da"); word(ImageDraw.Draw(im), im.size, "$5,000", "#e2332f", .80, .02); d._image.paste(im, (40, h - 252))
BI = Sheet("bill", tex("mw_bill", (600, 700), bill), .54, .63)
KY = [(604, (.0, -4.0, 1.45), (0, 1.0, 1.25), 46), (622, (.0, -4.0, 1.40), (0, 1.0, 1.20), 48), (642, (.06, -4.05, 1.20), (.0, .5, 1.00), 51), (662, (-.14, -3.95, .55), (-.02, .3, .82), 52), (688, (-.24, -3.90, 1.15), (-.04, .3, 1.02), 52), (711, (-.18, -3.95, 1.75), (-.02, .3, 1.16), 52), (737, (.0, -4.05, 1.40), (0, .3, .98), 52), (764, (.04, -3.85, 1.05), (0, .3, .92), 52), (782, (.14, -4.05, 1.20), (.03, .2, .96), 52), (804, (.42, -3.7, 1.22), (.36, 0, .94), 48), (828, (.52, -3.10, 1.10), (.50, -.4, .88), 46), (853, (.56, -3.05, 1.08), (.53, -.4, .95), 46), (873, (.52, -3.25, 1.18), (.50, -.4, 1.00), 46)]
def oveny(f): return key(f, (620, V((0, 4.4, 0))), (640, V((0, OY, 0))), e=lambda u: 1 - (1 - u) ** 1.8).y
def anim(f):
    w = math.sin(f * .33); [show(o, 0) for o in (*ST, *PF)]; [a.hide() for a in (PC, TN_, BO)]; [setattr(e, "rotation_euler", (0, d * f * .045 + p, 0)) for e, d, p in zip(GR, (1, -1.5, 1.1), (0, .39, 0))]; q_ = max(0, f - SLAM); jolt = math.exp(-q_ / 6) * math.cos(q_ * 1.1) if f >= SLAM else 0
    for i, e in enumerate(LMP): e.rotation_euler = (.03 * math.sin(f * .07 + i), .04 * math.sin(f * .09 + i) + .16 * jolt * (f >= SLAM), 0)
    # doors
    op = ss((f - OPEN) / 13); rat = .012 * math.sin(f * 1.7) * (f < OPEN) * ss((f - 606) / 3); [setattr(e, "rotation_euler", (0, 0, s * (D2(152) * op + .05 * math.sin(math.pi * min(1, max(0, (f - OPEN - 12) / 8))) + abs(rat)))) for s, e in DR_]; show(LB, .25 + .75 * op * (1 - .55 * ss((f - 645) / 20))); show(FLG, 0)
    # the oven: rolled out, lifted, dropped
    y = oveny(f); lift = .10 * ss((f - 742) / 7) * (f < SLAM - 3) + (f >= SLAM - 3) * .10 * max(0, 1 - ((f - SLAM + 3) / 3) ** 2) * (f < SLAM); st = ss((f - 742) / 5) * (f < SLAM - 3); sh = V((.010 * math.sin(f * 2.1), 0, .006 * math.sin(f * 2.9))) * st; zb = ZD if f < SLAM else .055
    OV.root.location = V((0, y, zb + lift)) + sh; stop = max(0, f - 640); OV.b.rotation_euler = (.05 * math.exp(-stop / 5) * math.sin(stop * .7) * (f < 670) + .02 * math.sin(f * 1.3) * (620 < f < 640), .035 * math.sin(f * .45) * st + .05 * jolt * (q_ > 0), 0); sq = 1 - .10 * bump(f, SLAM + 1, 4) + .03 * bump(f, SLAM + 6, 4); OV.b.scale = (2 - sq, 2 - sq, sq); OV.glow(.55 + .45 * ss((f - 634) / 8) + .08 * math.sin(f * .5), f); bpy.context.view_layer.update()
    DL.location = (0, y, 0) if f < SLAM else (0, OY, -.040); DL.scale = (1, 1, 1) if f < SLAM else (1.05, 1.05, .72); roll = -(y - 4.4) / .045
    for i, (e, sx, sy) in enumerate(WH):
        if f < SLAM: e.location = (sx * .40, y + sy * .31, .046); e.rotation_euler = (roll, 0, 0)
        else: u = 1 - math.exp(-q_ / 11); a = V((sx * (1.0 + .25 * (i > 1)), -.9 if sy < 0 else .35, 0)); z = .046 + .26 * abs(math.sin(q_ * .22)) * math.exp(-q_ / 8); e.location = V((sx * .40, OY + sy * .31, 0)) + a * u * (1.0 if i != 1 else 1.12) + V((0, 0, z)); fl = ss((q_ - 26) / 8); e.rotation_euler = (q_ * .5 * (1 - fl), fl * math.pi / 2, .6 * sx * u); e.location.z = lerp(e.location.z, .034, fl)
    HL = lambda s, dy=0: OV.b.matrix_world @ V((s * .507, dy, .86))
    show(CK, ss((q_) / 4) if f >= SLAM else 0); DU.set(f, SLAM - 1, (0, OY - .1, .02), .52, 1.25, 24, .8)
    if 640 <= f < 670: D2_.set(f, 640, (0, OY - .1, .02), .45, .85, 16, .8)
    elif f < 640: D2_.set(f, OPEN + 2, (0, YB - .5, .02), .5, 1.6, 20, .4)
    else: D2_.set(f, 0, (0, 0, 0))
    if f >= SLAM - 1: burst(ST, f, SLAM - 1, (0, OY - .42, .25), .55, .95, .085, 14)
    # tape: shoots up beside the oven
    tp = ss((f - 662) / 5) * .30 + .70 * ss((f - 672) / 33); dn = ss((f - 722) / 8); top = lerp(-BLH - .04, -.060, tp) * (1 - dn) + dn * (-BLH - .04); ov_ = .05 * math.exp(-max(0, f - 706) / 4) * math.sin(max(0, f - 706) * .9); BL.location = (TX_, TY_, top + ov_); cs = ss((f - 652) / 6) * (1 - ss((f - 729) / 5)); show(CS, cs); show(BL, 1 if 657 < f < 731 else 0); btop = BL.location.z + BLH
    # ---------------- Percy at the left handle, the small colleague at the right one
    if f < 880:
        d = 4.4 - y; mv = (1 - ss((f - 636) / 5)) * (f >= 620); vis = f >= 622; w3 = lambda a, p: W3(a, p)
        for a, s in ((PC, -1), (TN_, 1)):
            if not vis and a is PC or not vis: continue
            X = s * (.88 if a is PC else .83); Y = y; k = a.ch.scale; ex = "dl_joy"; yw = 0; hop = 0; kw = {}; out = V((s * .30, -.12, .98)); a.at(X, Y, yw); hin = HL(s, -.10)
            hout = w3(a, (s * .32, -.12, (1.12 + .06 * math.sin(f * .6 + s)) * k))
            if f < 644: pass
            elif f < 732:                     # the measuring
                t = ss((f - 646) / 7)
                if a is PC:
                    yw = lerp(0, 24, t); up = max(.20, min(1.12, btop - .10)); ex = pick(f, "dl_joy", (655, "smile"), (672, "tn_glad"), (690, "tn_awe"), (709, "dl_joy"), (724, "smile")); a.at(X, Y - .10 * t, yw); g = ss((f - 656) / 5) * (1 - ss((f - 719) / 5)); hin = hin.lerp(V((TX_ - .035, TY_ - .028, up)), g) if f > 650 else hin; hout = hout.lerp(w3(a, (-.20, -.08, .58 + .02 * w)), t); kw = dict(head_nod=.10 - .32 * ss((btop - .7) / 1.0) * g, head_tilt=.05 * w, legs=((.085, 0, 0), (-.085, 0, 0)))
                    if g < .01 and f > 650 and f > 719: hin = HL(s, -.10).lerp(V((TX_ - .035, TY_ - .028, up)), 1 - ss((f - 719) / 5))
                else:
                    yw = lerp(0, -28, t); hp = [bump(f, c, 7) for c in (664, 680, 696, 710)]; hop = .15 * hp[0] + .22 * hp[1] + .28 * hp[2] + .34 * hp[3]; ex = pick(f, "dl_joy", (656, "tn_awe"), (672, "ck_strain"), (688, "tn_awe"), (694, "ck_strain"), (714, "ck_awe"), (724, "worried")); a.at(X, Y - .12 * t, yw, hop); r_ = ss((f - 654) / 6) * (1 - ss((f - 718) / 6)); hin = HL(s, -.10).lerp(w3(a, (.10, -.20, 1.52 * k + hop)), 0) if f < 648 else w3(a, (-.20, -.10, .60 * k)).lerp(w3(a, (-.24, -.16, 1.50 * k)), r_); hin.z += hop * 0; hout = w3(a, (.24, -.10, .62 * k)).lerp(w3(a, (.27, -.14, 1.42 * k)), r_); kw = dict(head_nod=-.30 * r_, head_tilt=.05 * w, squash=1 - .05 * sum(bump(f, c - 7, 3) for c in (664, 680, 696, 710)))
            elif f < SLAM - 2:                # the lifting: both hands on the handle
                t = ss((f - 731) / 6); yw = s * -62 * t + (24 if s < 0 else -28) * (1 - t); g = ss((f - 733) / 4); wb = .010 * math.sin(f * 2.3 + s) * st; ex = pick(f, "worried" if s > 0 else "smile", (737, "tn_cross"), (742, "ck_strain")); a.at(X - s * (.09 if s < 0 else .11) * t + s * .02 * st + wb, Y - .10 * (1 - t), yw); bend = .10 * ss((f - 736) / 4) - .07 * st; hin = w3(a, (.2 * -s, -.10, .60)).lerp(HL(s, -.12), g); hout = w3(a, (.2 * s, -.10, .60)).lerp(HL(s, .12), g); kw = dict(lean=-.10 * st + .06 * (1 - st), bob=-bend * .5, head_nod=-.10 * st, head_tilt=.07 * math.sin(f * .9) * st, squash=1 - .05 * st + .015 * math.sin(f * 1.9) * st, breathe=False)
            else:                             # slam: thrown back, dizzy
                t = ss((f - SLAM + 1) / 4); hop = .24 * max(0, 1 - ((q_ - 6) / 6) ** 2) * (f >= SLAM) + .07 * max(0, 1 - ((q_ - 16) / 4) ** 2); yw = lerp(s * -62, s * -20, ss(q_ / 8)); X2 = s * .92; fl = ss((f - 784) / 8); a.at(lerp(X - s * .08, X2, ss(q_ / 12)), Y + (.12 if s > 0 else 0) * ss(q_ / 12), yw, hop); ex = pick(f, "ck_strain", (SLAM, "pt_scream"), (SLAM + 12, "ck_dizzy"), (788, "nervous" if s < 0 else "tn_down"), (806, "worried"), (BOSS + 45, "nervous"), (DOLL, "pt_ooh" if s > 0 else "grin")); hin = HL(s, -.12).lerp(w3(a, (-s * .28, -.16, 1.10 * k + .06 * math.sin(f * .8))), t); hout = HL(s, .12).lerp(w3(a, (s * .30, -.12, 1.10 * k - .06 * math.sin(f * .8))), t); r_ = ss((f - SLAM - 14) / 8); hin = hin.lerp(w3(a, (-s * .19, -.10, .60 * k)), r_); hout = hout.lerp(w3(a, (s * .19, -.10, .60 * k)), r_); kw = dict(head_tilt=.16 * math.sin(q_ * .35) * math.exp(-q_ / 14) + .04 * w * fl, squash=1 - .07 * bump(f, SLAM + 13, 3), nb=f < 786)
            aL, aR = (hin, hout) if s < 0 else (hout, hin)
            if mv > .001: walk(a, f, a.x, a.y, yw, d, mv, .36 * k, expr=ex, armL=aL, armR=aR, head_tilt=.06 * w * s)
            else: a.pose(f, ex, armL=aL, armR=aR, **kw)
    # ---------------- the man who has to pay
    show(BI.root, 0)
    if f >= BOSS - 4:
        u = max(0, min(1, (f - BOSS + 4) / 25)); X0, X1 = 2.45, .58; e_ = 1 - (1 - u) ** 1.5; X = lerp(X0, X1, e_); m = 1 - ss((f - 800) / 5); yw = lerp(-76, 2, ss((f - 798) / 8)); sho = ss((f - DOLL) / 3); BO.at(X, -.55, yw, .10 * max(0, 1 - ((f - DOLL - 4) / 4) ** 2) * (f > DOLL)); rs = ss((f - 797) / 7); hz = lerp(.66, .82, rs) + .010 * w - .02 * sho; hs = V((.250, -.300, hz)); L = .06 + .38 * ss((f - 804) / 12) + .56 * ss((f - 816) / 15); bz = .02 * math.sin(f * 2.2) * sho * (1 - ss((f - 866) / 8))
        aL, aR = W3(BO, (hs.x, hs.y, hz + bz)), W3(BO, (-hs.x, hs.y, hz + bz)); kw = dict(armL=aL, armR=aR, head_nod=.20 * ss((f - 806) / 8) - .30 * sho * (1 - ss((f - 864) / 6)), head_tilt=.04 * w, nb=f > 820)
        ex = pick(f, "smug", (806, "skeptical"), (826, "worried"), (842, "bs_huh"), (DOLL - 1, "pt_scream"), (869, "ck_dizzy"))
        if m > .001: walk(BO, f, X, -.55, yw, X0 - X, m, .36, expr=ex, **kw)
        else: BO.pose(f, ex, squash=1 + .07 * bump(f, DOLL + 2, 4), **kw)
        BI.root.matrix_world = Matrix.Translation(W3(BO, (0, -.300, hz + bz + .012))) @ Matrix.Rotation(BO.yaw, 4, "Z"); BI.set(L, f, .010); BI.root.matrix_world = Matrix.Translation(W3(BO, (0, -.318, hz + bz + .012))) @ Matrix.Rotation(BO.yaw, 4, "Z")
        t = f - DOLL; up = .25 * max(0, 1 - ((t - 7) / 7) ** 2) if 0 < t < 14 else 0; BO.puton(up, .02 + (0 if t < 14 else .06), (t / 14 * math.tau if 0 < t < 14 else 0) - .24 * ss((t - 12) / 2)); 
    else: BO.hat.matrix_world = Matrix.Translation((0, 0, -9))
    camk(f, KY, 5); PW.set(f, WIPE_ - 1, WIPE_ + 19)
KICKS += [(OVEN, .25), (SLAM, 1.0), (DOLL, .35)]
if __name__ == "__main__": run2(anim)
