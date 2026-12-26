# A child's room in the morning. 1139-1206 "But ask anyone to draw a soccer ball." The drawing turns into the first picture of the film (tv/start.jpg = frame 0), so the end leads into the beginning.
import os; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl, _tor
def hb(n, *a, ol=.009, **k): o = box(n, *a, **k); _hull(o, ol, taper=0); return o
YB = 1.6
def wall(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ffcf6a")
    for i in range(6):
        for j in range(6):
            x, y = (i + .5 * (j % 2) + .25) * w / 6, (j + .5) * h / 6; q = 26; c = ("#ff9a5a", "#fff0c0")[(i + j) % 2]; d.polygon([(x + (q if k % 2 == 0 else q * .45) * math.sin(k * math.pi / 5), y - (q if k % 2 == 0 else q * .45) * math.cos(k * math.pi / 5)) for k in range(10)], fill=c)
WL = T.toon("kd_wall", "#ffffff", tex=tex("kd_wallp", (1024, 1024), wall), shadow=(.80, .68, .84)); w_ = T.box("bwall", (10, .15, 4.2), (0, YB + .08, 2.0), WL); T.uv_box(w_, 1.9)
T.box("dado", (10, .06, .80), (0, YB - .01, .40), T.toon("kd_dado", "#4fb8c8", shadow=SH)); T.box("dador", (10, .10, .07), (0, YB - .03, .83), sf("kd_w", "#fff6e6")); T.box("skirt", (10, .09, .12), (0, YB - .03, .06), sf("kd_w", "#fff6e6"))
FL = T.toon("kd_floor", "#ffffff", tex=P.planks("kd_floorp", "#f0b070", "#c07a44", 6, joints=True, size=1024), shadow=SH); f_ = T.box("floor", (12, 10, .1), (0, -2, -.05), FL); T.uv_box(f_, 1.7)
o = T.cyl("rug", 1, .012, (.0, -.35, .008), sf("kd_rug", "#ff7a9a"), c="noline", seg=64); o.scale = (1.35, .85, 1); o = T.cyl("rug2", 1, .012, (.0, -.35, .016), sf("kd_rug2", "#fff0d8"), c="noline", seg=64); o.scale = (1.12, .70, 1); o = T.cyl("rug3", 1, .012, (.0, -.35, .024), sf("kd_rug3", "#5ac8e8"), c="noline", seg=64); o.scale = (.90, .55, 1)
def garden(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((70, 160, 250), (190, 232, 255)))) for y in range(h)]
    for x, y, q in ((.25, .22, .09), (.35, .18, .12), (.46, .23, .09), (.75, .40, .07), (.83, .37, .09)): d.ellipse(((x - q) * w, y * h - q * w, (x + q) * w, y * h + q * w), fill="#ffffff")
    d.ellipse((-.4 * w, .66 * h, .8 * w, 1.6 * h), fill="#5cc24a"); d.ellipse((.3 * w, .72 * h, 1.5 * w, 1.6 * h), fill="#7ad25a")
    d.rectangle((.70 * w, .52 * h, .74 * w, .78 * h), fill="#8a5a34"); d.ellipse((.55 * w, .30 * h, .89 * w, .62 * h), fill="#3fa84a")
WX = -.98; picture("win", tex("kd_win", (700, 800), garden), 1.0, 1.16, (WX, YB - .02, 1.98), c=W, d=.02); FW = sf("kd_w", "#fff6e6"); frame("winf", .98, 1.14, .10, (WX, YB - .06, 1.98), -.05, .04, FW); lattice("winx", ((-.02, .02),), ((-.56, -.56), (-.02, .02), (.56, .56)), -.04, .02, FW, c="noline").location = (WX, YB - .05, 1.98); hb("wsill", 1.32, .20, .05, (WX, YB - .12, 1.30), FW, .01)
CU = sf("kd_curt", "#5a8af0"); [drape(f"dr{s}", WX + s * .66 - .15, WX + s * .66 + .15, YB - .22, 1.05, 2.78, 3, .045, CU) for s in (-1, 1)]; _hull(rod("crod", V((WX - .95, YB - .22, 2.80)), V((WX + .95, YB - .22, 2.80)), .022, GLD, c="noline"), .007, taper=0)
# shelf with toys and today's balls
SF = sf("kd_shelf", "#e2664a"); [hb(f"sh{i}", 1.05, .28, .05, (.98, YB - .16, z), SF, .008) for i, z in enumerate((1.42, 2.08))]
for i, (k, c, x, z, R_) in enumerate((("swirl", ("#ffffff", "#ff3f5f", "#2f6fe0"), .72, 1.445, .15), ("stars", ("#2f4fd0", "#ffd23f", "#ffffff"), 1.22, 1.445, .13), ("dots", ("#ff6fae", "#ffffff", "#ffd23f"), 1.10, 2.105, .15))): b = mod_ball(f"kb{i}", R_, k, c, .008); b.location = (x, YB - .17, z + R_ + .004); b.rotation_quaternion = spinq((1, .4, .2), .8 + i)
for i, (x, c, h) in enumerate(((.55, "#4fb8c8", .30), (.63, "#ffcf3a", .34), (.71, "#7a4fd0", .27), (.79, "#ff7a4a", .32))): hb(f"bk{i}", .070, .20, h, (x, YB - .16, 2.105 + h / 2 + .002), sf("kd_b" + c[1:], c), .005, ol=.007)
for i, (x, y, c, a) in enumerate(((-1.08, .75, "#e2466a", .2), (-.80, .85, "#4a8fe0", -.1), (-.94, .80, "#ffcf3a", .5))): q = hb(f"tb{i}", .24, .24, .24, (x, y, .124 + (.246 if i == 2 else 0)), sf("kd_t" + c[1:], c), .02); q.rotation_euler = (0, 0, a)
# easel with a tall sheet of paper; the sheet has the shape of the film picture
PW, PH, PX, PZ, PY = .56, .56 * 16 / 9, -.06, 1.06, .10; WD = sf("kd_easel", "#c9803f"); hb("ez_t", PW + .30, .05, .06, (PX, PY + .02, PZ - PH / 2 - .045), WD, .008); hb("ez_b", PW + .10, .03, PH + .06, (PX, PY + .035, PZ), sf("kd_board", "#e8a860"), .01); hb("ez_c", .10, .06, .10, (PX, PY + .03, PZ + PH / 2 + .05), WD, .01)
[_hull(rod(f"ezl{s}", V((PX + s * .17, PY + .085, PZ + PH / 2 + .16)), V((PX + s * .36, PY - .04 + .085, 0)), .024, WD, c="noline"), .008, taper=0) for s in (-1, 1)]; _hull(rod("ezl", V((PX, PY + .11, PZ + PH / 2 + .10)), V((PX, PY + .75, 0)), .022, WD, c="noline"), .008, taper=0)
W_, H_ = 1080, 1920; START = os.path.join(TVDIR, "start.jpg")
def blank(): p = os.path.join(P.OUT, f"kd_paper{os.getpid()}.png"); Image.new("RGB", (W_, H_), "#fffdf4").save(p); return p
PM = emit_tex("kd_pic", blank()); PIC = next(q for q in PM.node_tree.nodes if q.bl_idname == "ShaderNodeTexImage"); PIC.extension = "EXTEND"
bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); fc = bm.faces.new([bm.verts.new((x * PW / 2, 0, z * PH / 2)) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); [setattr(l[uvl], "uv", uv) for l, uv in zip(fc.loops, ((0, 0), (1, 0), (1, 1), (0, 1)))]; sheet = T.mesh_obj("sheet", bm, PM, "noline", smooth=False); sheet.location = (PX, PY, PZ); sheet.visible_shadow = False
finish_uv()
# ---------------- the drawing: true panels of the ball, seen exactly as in frame 0
R0, D0 = .14, .95; FPX = H_ / 2 / math.tan(D2(46) / 2); CXP, CYP = 540, 960
def pj(q): q = PENT_ORI @ V(q) * R0; return (CXP + FPX * q.x / (D0 + q.y), CYP - FPX * q.z / (D0 + q.y))
def seen(q): q = PENT_ORI @ V(q); return q.y < -R0 / D0 + .02
RP = FPX * R0 / math.sqrt(D0 * D0 - R0 * R0) + 6
def geo(a, b, n=8): return [V(a).lerp(V(b), i / n).normalized() for i in range(n + 1)]
rg = random.Random(8); jit = lambda P_, k=2.2: [(x + rg.uniform(-k, k), y + rg.uniform(-k, k)) for x, y in P_]
STK = [("l", jit([(CXP + RP * math.cos(a), CYP - RP * math.sin(a)) for a in (.6 + math.tau * i / 60 for i in range(63))], 1.5), 1.0)]
pents = sorted([p for p in PANELS if p[0] == "pent" and any(seen(v) for v in p[2])], key=lambda p: (PENT_ORI @ p[1]).y)
def outline(vs): return [q for a, b in zip(vs, vs[1:] + vs[:1]) for q in geo(a, b)]
def clipc(P_):                                    # stay inside the circle
    out = []
    for x, y in P_: r = math.hypot(x - CXP, y - CYP); k = min(1, (RP - 4) / max(r, 1)); out.append((CXP + (x - CXP) * k, CYP + (y - CYP) * k))
    return out
def limb(P3):
    out = []
    for q in P3:
        if seen(q): out.append(pj(q))
    return out
STK.append(("l", jit(limb(outline(pents[0][2]))), 1.0)); done = set()
for k, c, vs in PANELS:
    if k != "hex": continue
    for a, b in zip(vs, vs[1:] + vs[:1]):
        ky = tuple(sorted((tuple(round(t, 3) for t in a), tuple(round(t, 3) for t in b))))
        if ky in done or any(sum((v - a).length < 1e-3 or (v - b).length < 1e-3 for v in p[2]) == 2 for p in PANELS[:12]): continue
        done.add(ky); g = limb(geo(a, b))
        if len(g) > 1: STK.append(("l", jit(g), 1.0))
for p in pents[1:]:
    g = limb(outline(p[2])); 
    if len(g) > 3: STK.append(("l", jit(g), 1.0))
STK[2:] = sorted(STK[2:], key=lambda s: math.atan2(s[1][0][1] - CYP, s[1][0][0] - CXP))
from PIL import ImageChops
FILLS = []
for p in pents:
    g = clipc([pj(q) if seen(q) else pj(q) for q in outline(p[2])]) if seen(p[1]) else limb(outline(p[2]))
    if len(g) < 4: continue
    xs, ys = [q[0] for q in g], [q[1] for q in g]; m = Image.new("L", (W_, H_), 0); ImageDraw.Draw(m).polygon(g, fill=255); z = []; n = max(3, int((max(ys) - min(ys) + max(xs) - min(xs)) / 34)); s0, s1 = min(x + y for x, y in g), max(x + y for x, y in g)
    for i in range(n + 1): s = lerp(s0, s1, i / n); ln_ = [(x, s - x) for x in range(int(min(xs)) - 5, int(max(xs)) + 6, 6) if 0 <= int(s - x) < H_ and 0 <= x < W_ and m.getpixel((min(W_ - 1, max(0, x)), int(s - x)))]; z += (ln_[:1] + ln_[-1:])[::(1 if i % 2 else -1)] if ln_ else []
    if len(z) > 1: FILLS.append(("f", z, .42, m))
SEQ = STK + FILLS; LEN = [sum(math.dist(a, b) for a, b in zip(s[1], s[1][1:])) * s[2] + 40 for s in SEQ]; TOT = sum(LEN); LF = sum(LEN[:len(STK)])
grain = Image.effect_noise((W_ // 2, H_ // 2), 120).resize((W_, H_)).point(lambda v: 255 if v > 92 else 150)
def progress(f): return key(f, (1137, 0.), (1163, LF), (1181, TOT), e=lambda u: u)
def tip_px(f):
    a = max(0, min(TOT - 1, progress(f)))
    for s, l in zip(SEQ, LEN):
        if a <= l:
            r = max(0, a - 40) / s[2]
            for p, q in zip(s[1], s[1][1:]):
                g = math.dist(p, q)
                if r <= g: return (lerp(p[0], q[0], r / max(g, 1e-6)), lerp(p[1], q[1], r / max(g, 1e-6)))
                r -= g
            return s[1][-1]
        a -= l
    return SEQ[-1][1][-1]
def tipw(f): P_ = [tip_px(f + d) for d in (-.6, -.3, 0, .3, .6)]; x, y = sum(p[0] for p in P_) / 5, sum(p[1] for p in P_) / 5; return V((PX + (x / W_ - .5) * PW, PY - .008, PZ - (y / H_ - .5) * PH))
_drawn = {}
def drawing(a):
    ink = Image.new("L", (W_, H_), 0)
    for s, l in zip(SEQ, LEN):
        if a <= 0: break
        r = (a - 40) / s[2]; pts = [s[1][0]]
        for p, q in zip(s[1], s[1][1:]):
            g = math.dist(p, q)
            if r < g: pts.append((lerp(p[0], q[0], max(0, r) / max(g, 1e-6)), lerp(p[1], q[1], max(0, r) / max(g, 1e-6)))); break
            pts.append(q); r -= g
        if s[0] == "l": d = ImageDraw.Draw(ink); d.line(pts, fill=255, width=17, joint="curve"); [d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=255) for x, y in (pts[0], pts[-1])]
        else: t = Image.new("L", (W_, H_), 0); ImageDraw.Draw(t).line(pts, fill=255, width=40, joint="curve"); ink = ImageChops.lighter(ink, ImageChops.multiply(t, s[3]))
        a -= l
    ink = ImageChops.multiply(ink, grain).filter(ImageFilter.GaussianBlur(.8)); im = Image.new("RGB", (W_, H_), "#fffdf4"); im.paste("#2c2636", (0, 0), ink); return im
def paper_(f):
    im = drawing(progress(f)); u = clamp((f - 1182) / 17)
    if u > 0:                                     # colour runs out from the ball over the sheet, the crayon ball becomes the real one
        st = Image.open(START).convert("RGB").resize((W_, H_)); m = Image.new("L", (W_ // 4, H_ // 4), 0); d = ImageDraw.Draw(m); r = lerp(60, 330, ss(u)); n = 120; d.polygon([(CXP / 4 + (r + 9 * math.sin(i * math.tau * 9 / n + f * .3) + 6 * math.sin(i * math.tau * 5 / n)) * math.cos(i * math.tau / n), CYP / 4 + (r + 9 * math.sin(i * math.tau * 9 / n + f * .3) + 6 * math.sin(i * math.tau * 5 / n)) * math.sin(i * math.tau / n)) for i in range(n)], fill=255); m = m.resize((W_, H_), Image.BICUBIC); b = Image.new("L", (W_, H_), 0); ImageDraw.Draw(b).ellipse((CXP - RP - 6, CYP - RP - 6, CXP + RP + 6, CYP + RP + 6), fill=255); k = clamp((f - 1192) / 8); im2 = im.copy(); im2.paste(st, (0, 0), ImageChops.subtract(m, b)); im2 = Image.composite(Image.blend(im2, st, k), im2, b); im = im2 if u < 1 or k < 1 else st
    p = os.path.join(P.OUT, f"kd_paper{os.getpid()}_{f}.png"); im.save(p); PIC.image = bpy.data.images.load(p, check_existing=True); PIC.image.reload()
DBG = os.environ.get("DBG"); KD = kidnow("kd"); CR = _em("cray"); A(CR, rod("crb", V((0, 0, .030)), V((0, 0, .150)), .019, sf("kd_cr", "#3a3148"), c="noline"), .006); A(CR, rod("crw", V((0, 0, .055)), V((0, 0, .125)), .0215, sf("kd_crw", "#ff7a4a"), c="noline"), .004); q = lathe("crt", [(0, 0), (.007, .004), (.018, .034), (0, .036)], sf("kd_cr", "#3a3148"), "noline", 18); A(CR, q, .005); CR.rotation_mode = "QUATERNION"
KSH = shade("ksh", .20, .14, (0, 0, .034), .30); shade("esh", .46, .22, (PX, PY + .10, .033), .22)
def anim(f):
    w = math.sin(f * .33); paper_(f); a = ss((f - 1178) / 7); t = tipw(min(f, 1181)); X, Y = .468 + .68 * a, -.17 + .05 * a; off = t + V((.10, -.12, .02)); hold = t.lerp(V((X - .22, Y - .22, .74)), a); dr = (V((X - .14, Y - .06, .97)) - hold).normalized().lerp(V((.3, -.8, .5)), .35).normalized(); tip = hold; CR.location = tip; CR.rotation_quaternion = dr.to_track_quat("Z", "Y"); hd = tip + dr * .105
    yw = -48 + 26 * a; st = walk_feet(clamp((f - 1178) / 7) * 1.0, .30, .06) if 1178 < f < 1185 else ((.085, 0, 0), (-.085, 0, 0)); KD.at(X, Y, yw)
    KD.pose(f, "dl_joy" if f < 1163 else "ck_strain" if f < 1176 else "grin", armR=hd, armL=V((X + .24, Y - .10, .62)).lerp(V((X + .30, Y - .06, 1.20)), a), lean=(.15 + .09 * (1 - ss((f - 1141) / 8))) * (1 - a), head_tilt=.05 * w - .05, head_nod=.04 * math.sin(f * .5), legs=tuple(tuple(q) for q in st), bob=.010 * abs(w)); globals().get('DBG') and print('hand', f, (KD.ch.hand_world('R') - hd).length); KSH.location = (X, Y - .02, .034)
    dE = PH / 2 / math.tan(D2(46) / 2) * .995; e = lambda u: ss(u); u = clamp((f - 1174) / 31); u = .35 * u + .65 * ss(u); p = V((-.35 + .010 * (f - 1139), -3.45 + .010 * (f - 1139), 1.30)); l = V((.12, .2, 1.03)); fin = V((PX, PY - dE, PZ)); p = p.lerp(fin, u); l = l.lerp(V((PX, PY, PZ)), ss(u * 1.3)); cams(f, [(1139, 0, 9999, p, l, 46, p, l, 46, .8 * (1 - u), 9, lambda: V((PX, PY, PZ)), 0.)])
if __name__ == "__main__": run2(anim)
