# California beach. 509-789 "Meanwhile, in California, a man named Fred was selling plastic flying discs. Everybody was crazy about flying saucers, so he called his the Pluto ... Platter."
import os; os.environ["BLIGHT"] = "beach"
from fkit import *; from fkit import _em, _hull, _cyl, _add
CATCH, GIVE, TH0, C1, TH1, C2, UPT, HOV0, HOV1, BACK, POP, PLAT = 572, 597, 614, 632, 650, 668, 652, 672, 718, 738, 758, 769
# ---------------- set
def suns(d, S):
    x, y = S[0] * .575, S[1] * .40
    for i in range(16): a = math.tau * i / 16; b = .085; R = 1500; d.polygon([(x, y), (x + R * math.cos(a - b), y + R * math.sin(a - b)), (x + R * math.cos(a + b), y + R * math.sin(a + b))], fill="#5cc2f6")
    d.ellipse((x - 92, y - 92, x + 92, y + 92), fill="#ffe9a0"); d.ellipse((x - 74, y - 74, x + 74, y + 74), fill="#fff8d8"); puffs(d, S, ((.40, .56, .8), (.50, .63, .6), (.68, .60, .9), (.31, .64, .6), (.60, .30, .4)))
skypic("bc_sky", ("#1c86e6", "#3fb0f2", "#9fe0fb", "#eafaff"), None, w=84, h=46, y=42, z=15, extra=suns)
def sandp(d, S):
    d.rectangle((0, 0, *S), fill="#ffdc96"); r = random.Random(4)
    for i in range(420): x, y, a = r.uniform(0, S[0]), r.uniform(0, S[1]), r.uniform(14, 46); d.arc((x, y, x + a, y + a * .4), 190, 350, fill=("#f2c476", "#ffeab8")[i % 2], width=3)
    for i in range(500): x, y, a = r.uniform(0, S[0]), r.uniform(0, S[1]), r.uniform(1.5, 3); d.ellipse((x, y, x + a, y + a), fill="#eab868")
SAND = ttex("bc_sand", tex("fb_sand", (900, 900), sandp), (.74, .58, .74)); wbx("sand", 40, 18, .2, (0, 1.6, -.1), SAND, 2.2)
def seap(d, S):
    d.rectangle((0, 0, *S), fill="#1fa8d8"); r = random.Random(7)
    for i in range(150): x, y, w = r.uniform(0, S[0]), r.uniform(0, S[1]), r.uniform(50, 150); d.arc((x, y, x + w, y + w * .28), 200, 340, fill=("#58ccea", "#1592c8", "#8fe2f2")[i % 3], width=6)
wbx("sea", 90, 34, .1, (0, 25.4, .02), ttex("bc_sea", tex("fb_sea", (900, 900), seap)), 5.0)
for i, (x, y, rx, h, c) in enumerate(((-15, 37, 10, 4.2, 1), (-8.5, 38, 6, 2.4, 3), (17, 38, 9, 3.4, 0))): hillsolid(f"hl{i}", x, y, rx, 3, h, LEAFG[c])
class Foam:
    """a strip of foam that runs up the sand and back"""
    def __init__(s, name, y, amp, per, w): s.a = (y, amp, per, w); s.n = 70; F_ = [(i, i + 1, i + 1 + s.n, i + s.n) for i in range(s.n - 1)] + [(i + 2 * s.n, i + s.n * 3, i + 1 + s.n * 3, i + 1 + 2 * s.n) for i in range(s.n - 1)] + [(i, i + 2 * s.n, i + 1 + 2 * s.n, i + 1) for i in range(s.n - 1)]; s.d = Dyn(name, 4 * s.n, F_, tn("bc_foam", "#ffffff"), smooth=False)
    def set(s, f):
        y, amp, per, w = s.a; k = amp * math.sin(f / per * math.tau); X = np.linspace(-14, 14, s.n); f0 = y + k + .16 * np.sin(X * 1.9 + y) + .07 * np.sin(X * 4.7 + 1); f1 = f0 + w * (1 + .45 * np.sin(X * 3.1 + 2) + .25 * np.sin(X * 7.3)); z = np.full(s.n, .115); s.d.set(np.concatenate([np.c_[X, f0, z], np.c_[X, f1, z], np.c_[X, f0, z - .10], np.c_[X, f1, z - .10]]))
FO = [Foam("fo0", 8.15, .28, 84, .30), Foam("fo1", 10.2, .4, 100, .16), Foam("fo2", 13.6, .4, 120, .16)]
TRNK = mt("bc_trk", "#b8794a")
def palm(n, x, y, h, bend, sd, k=1.):
    q = random.Random(sd); P0 = V((x, y, -.05)); pts = [P0 + V((bend * (i / 7) ** 2, 0, h * i / 7)) for i in range(8)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])): lth(f"{n}t{i}", [(0, 0), ((.13 - .010 * i) * k, 0), ((.155 - .010 * i) * k, (b - a).length + .02), (0, (b - a).length + .02)], TRNK, a, .012, seg=20, rot=(b - a).to_track_quat("Z", "Y").to_euler())
    top = pts[-1]
    for i in range(9):
        a = math.tau * i / 9 + q.uniform(-.18, .18); L = q.uniform(1.25, 1.6) * k; dr = V((math.cos(a), math.sin(a) * .8, 0)); sd_ = V((-dr.y, dr.x, 0)); prev = None; bm = bmesh.new()
        for j in range(9): u = j / 8; c = top + dr * L * u + V((0, 0, (.70 * u - 1.45 * u * u) * k)); w = (.25 * math.sin(math.pi * (.10 + .90 * u)) + .012) * k * (1 if j % 2 else .72); e = (bm.verts.new(c - sd_ * w - V((0, 0, w * .55))), bm.verts.new(c), bm.verts.new(c + sd_ * w - V((0, 0, w * .55)))); prev and [bm.faces.new((prev[m], prev[m + 1], e[m + 1], e[m])) for m in (0, 1)]; prev = e
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.05); H(T.mesh_obj(f"{n}l{i}", bm, (tn("bc_pa", "#2fae62"), tn("bc_pb", "#58c85a"))[i % 2], "noline", smooth=False), .013)
    [H(T.ell(f"{n}c{i}", (.11 * k,) * 3, (top.x + .15 * k * math.cos(i * 2.1), top.y - .06 + .13 * k * math.sin(i * 2.1), top.z - .12), mt("bc_coc", "#8a4f30"), c="noline", seg=20, rings=14), .010) for i in range(3)]
palm("pm0", -2.35, 4.4, 3.7, .75, 3); palm("pm1", 3.7, 5.0, 4.1, -.7, 5); palm("pm2", -4.6, 6.6, 4.2, .8, 8); palm("pm3", 5.9, 6.5, 3.8, -.9, 9); palm("pm4", 1.35, 7.0, 3.0, .5, 11, .85)
for i, (x, y, s) in enumerate(((-3.3, 3.6, 1.), (3.2, 4.3, 1.1), (-5.4, 4.8, 1.3), (5.0, 4.7, 1.2))): bush(f"bu{i}", x, y, s, i + 1, ("#ff7fa8", "#ffd23f")[i % 2])
# dune on the right, the hiding place of the visitors
DUNE = T.mesh_obj("dune", T.bm_sphere(1, 48, 28), SAND, "noline"); DUNE.data.transform(Matrix.Diagonal((1.35, .62, .80, 1))); DUNE.location = (2.62, 2.05, -.06); sph_uv(DUNE, .8); H(DUNE, .013)
for i, (x, y) in enumerate(((1.62, 1.55), (3.5, 1.45), (-1.9, 2.9), (2.2, .75), (-1.45, -.35))): tuftg(f"tf{i}", x, y, 1.1, "#8fc04e")
# Fred's stand: counter of planks, striped parasol, discs
SX, SY, SZ = 1.22, .80, .70; WDA, WDB = mt("bc_wa", "#ff8a4a"), mt("bc_wb", "#fff2d8")
hb("ctop", 1.06, .56, .06, (SX, SY, SZ - .03), WDB, .014, .009); hb("cin", .90, .40, .60, (SX, SY + .01, .33), mt("bc_cin", "#c85a3a"), .006, 0); [hb(f"cp{i}", .165, .05, .66, (SX - .415 + .166 * i, SY - .22, .33), (WDA, WDB)[i % 2], .008, .007) for i in range(6)]; [hb(f"cs{s}", .05, .40, .66, (SX + s * .475, SY + .01, .33), WDA, .008, .007) for s in (-1, 1)]
PMX, PMY = SX + .12, SY + .52; hrod("pmp", V((PMX, PMY, -.05)), V((PMX, PMY, 2.40)), .024, WDB, .008)
def parasol(name, x, y, z, R, h, c0, c1, n=10, tilt=0.):
    e = _em(name); e.location = (x, y, z); e.rotation_euler = (tilt, 0, 0); bm = bmesh.new(); m = 6; T0 = bm.verts.new((0, 0, h)); rows = []
    for j in range(1, m + 1): u = j / m; r = R * math.sin(u * 1.30) / math.sin(1.30); zz = h * (math.cos(u * 1.30) - math.cos(1.30)) / (1 - math.cos(1.30)); rows.append([bm.verts.new((r * (1 - .045 * u * (i % 4 == 2)) * math.cos(math.tau * i / (4 * n)), r * (1 - .045 * u * (i % 4 == 2)) * math.sin(math.tau * i / (4 * n)), zz)) for i in range(4 * n)])
    N = 4 * n
    for i in range(N): bm.faces.new((T0, rows[0][i], rows[0][(i + 1) % N])).material_index = (i // 4) % 2
    for a, b in zip(rows, rows[1:]):
        for i in range(N): bm.faces.new((a[i], b[i], b[(i + 1) % N], a[(i + 1) % N])).material_index = (i // 4) % 2
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.03); o = T.mesh_obj(name + "m", bm, [mt("ps" + c0[1:], c0), mt("ps" + c1[1:], c1)], "noline", smooth=False); A(e, o, .011); q = T.ell(name + "k", (.05,) * 3, (0, 0, h + .03), YELD, c="noline", seg=18, rings=12); A(e, q, .007); return e
PSL = parasol("ps", PMX, PMY, 2.02, .98, .46, "#ff4f5e", "#fff6e4")
hrod("pmq", V((-3.0, 5.6, -.05)), V((-3.0, 5.6, 1.9)), .024, WDB, .008); parasol("ps2", -3.0, 5.6, 1.6, .95, .42, "#ffc93a", "#ffffff"); hrod("pmr", V((2.9, 6.8, -.05)), V((2.9, 6.8, 1.9)), .024, WDB, .008); parasol("ps3", 2.9, 6.8, 1.6, .95, .42, "#3f8fe8", "#ffffff")
STK = [Disc(f"sk{i}", "red") for i in range(5)]; [d.put((SX - .22 + .006 * (i % 2), SY + .02, SZ + .070 + .052 * i), (0, 0, -1), i * .7) for i, d in enumerate(STK)]
[hrod(f"ea{s}", V((SX + .27 + s * .10, SY - .06, SZ - .01)), V((SX + .27 + s * .06, SY + .12, SZ + .44)), .012, WDB, .006) for s in (-1, 1)]; hb("eal", .30, .07, .025, (SX + .27, SY - .075, SZ + .035), WDB, .004, .006)
# towels, ball, sandcastle, surfboard
tw = hb("tow", .62, 1.25, .035, (-1.62, 1.9, .008), mt("bc_tw", "#3fc0b0"), .008, .008, rot=(0, 0, .35)); [hb(f"tw{i}", .60, .12, .012, (0, -.42 + .28 * i, .024), mt("bc_tw2", "#fff6e4"), 0, 0, par=tw) for i in range(4)]
BALL = _em("ball"); q = T.mesh_obj("bll", T.bm_sphere(.19, 40, 24), [mt("bb" + c[1:], c, gloss=.4) for c in ("#ff4f5e", "#ffffff", "#ffd23f", "#ffffff", "#3f8fe8", "#ffffff")], "noline"); A(BALL, q, .009)
for p in q.data.polygons: c = p.center; p.material_index = int((math.atan2(c.y, c.x) / math.tau * 6) % 6)
for i, (x, y, h, r) in enumerate(((0, 0, .36, .12), (-.22, .08, .24, .09), (.21, .06, .25, .09), (-.05, -.18, .17, .08))): X, Y = 2.05 + x, -.10 + y; lth(f"sc{i}", [(0, -.02), (r * 1.15, -.02), (r, h), (r * 1.25, h + .01), (r * 1.25, h + .06), (0, h + .06)], SAND, (X, Y, 0), .007, seg=20); lth(f"sd{i}", [(r * 1.05, 0), (0, r * 1.7)], SAND, (X, Y, h + .055), .006, seg=20) if i else None
tubeobj("scf", [V((2.05, -.10, .40)), V((2.05, -.10, .66))], .007, INKM, 0); o = prism2("scg", [(0, 0), (.15, .05), (0, .10)], -.006, .006, mt("bc_fl", "#ff4f5e"), None, .004); o.location = (2.05, -.10, .55); o.rotation_euler = (math.pi / 2, 0, 0)
o = prism2("srf", [(.24 * math.sin(math.pi * i / 24) ** .8 * (1 if s > 0 else -1), -1.0 + 2.0 * (i if s > 0 else 24 - i) / 24) for s in (1, -1) for i in range(24 + (s > 0) * 0)], -.03, .03, mt("bc_srf", "#ffd23f", gloss=.4), None, .011); o.location = (-2.42, 3.55, .92); o.rotation_euler = (math.pi / 2 - .10, .10, 0); o2 = prism2("srg", [(-.035, -.86), (.035, -.86), (.035, .86), (-.035, .86)], .028, .036, mt("bc_srs", "#ff4f5e"), o, 0)
finish_uv()
# ---------------- cast
FR = fred(); BG = [beachgoer(i) for i in range(4)]; AL = [alien(i) for i in range(2)]; RD_ = Disc("rd", "red"); PL = Disc("pl", "pluto"); PM = Disc("pm", "pluto"); T1, T2 = Trail("trl"), Trail("trm"); COIN = [lth(f"co{i}", [(0, -.008), (.036, -.008), (.040, 0), (.036, .008), (0, .008)], GOLD, (0, 0, -9), .004, seg=24) for i in range(3)]; GL = [star(f"gs{i}", "#ffffff") for i in range(2)]; [H(o, .10) for o in GL]
# what the visitors serve on their platter (the disc lies open side up): burger, sundae, cherries
FOOD = _em("food"); lth("bg0", [(0, 0), (.080, 0), (.086, .02), (.080, .035), (0, .035)], CRU, (-.085, -.01, .0), .006, FOOD, 28); lth("bg1", [(0, .034), (.092, .034), (.094, .055), (0, .055)], mt("bc_pat", "#7a3f2a"), (-.085, -.01, .0), .005, FOOD, 28); lth("bg2", [(0, .054), (.098, .054), (.104, .064), (.096, .072), (0, .072)], mt("bc_let", "#7fd04a"), (-.085, -.01, .0), .005, FOOD, 28); lth("bg3", [(.088, .071), (.090, .10), (.066, .135), (.03, .150), (0, .153)], CRU, (-.085, -.01, .0), .006, FOOD, 28)
lth("su0", [(0, 0), (.045, 0), (.045, .012), (.014, .025), (.014, .05), (.062, .10), (.070, .15), (0, .15)], mt("bc_gls", "#a8e4f8", gloss=.5), (.085, .0, 0), .006, FOOD, 28); lth("su1", [(.070, .148), (.072, .185), (.045, .225), (.018, .255), (0, .262)], mt("bc_ice", "#ffb8d0"), (.085, 0, 0), .006, FOOD, 28); q = T.ell("su2", (.026,) * 3, (.085, 0, .277), CHER, c="noline", seg=16, rings=12); A(FOOD, q, .005)
FX, FY = .34, .62; B0, B1, B2, B3 = (-.56, .30), (1.16, 3.2), (-1.08, 1.30), (-.10, 2.45)
KN = [(509, (.45, -5.0, 3.05), (.20, 3, 3.0), 48), (530, (.32, -4.9, 2.65), (.16, 3, 2.35), 48), (552, (.18, -4.3, 1.75), (.18, 2, 1.45), 47), (574, (.10, -3.5, 1.35), (.10, 1.4, 1.14), 46), (596, (-.02, -3.55, 1.34), (.0, 1.2, 1.10), 46), (622, (-.14, -3.7, 1.42), (-.12, 1.2, 1.16), 47), (648, (-.10, -4.1, 1.35), (-.08, 1.2, 1.24), 47), (676, (-.08, -4.0, 1.12), (-.02, 1.2, 1.52), 48), (712, (.06, -3.75, 1.12), (.08, 1.2, 1.50), 48), (738, (.30, -3.3, 1.28), (.36, 1.2, 1.22), 46), (756, (.74, -2.95, 1.34), (.80, 1.2, 1.18), 46), (772, (.84, -2.85, 1.36), (.88, 1.4, 1.20), 47), (790, (.86, -2.68, 1.37), (.90, 1.6, 1.21), 47)]
F0 = [(509, None), (520, (.62, -2.4, 3.05)), (534, (-.55, 1.4, 3.15)), (548, (-.30, 4.2, 2.75)), (560, (.15, 2.6, 2.05)), (CATCH, (FX + .36, FY - .34, 1.26))]
def lens(f, d): M = gpos(f, KN); a, b = V(M[:3]), V(M[3:6]); return a + (b - a).normalized() * d
F0[0] = (509, tuple(lens(509, .30)))
def arc(t, t0, t1, a, b, h): u = clamp((t - t0) / (t1 - t0)); return V(a).lerp(V(b), u) + V((0, 0, 4 * h * u * (1 - u)))
rel = lambda p, s=1: V((p[0] + s * .40, p[1] - .30, 1.0)); ch_ = lambda p: V((p[0], p[1] - .36, .80))
def red(t):
    if t < CATCH: return path(t, F0)
    if t < TH0: return None
    if t < C1: return arc(t, TH0, C1, rel(B0, 1), ch_(B1), .95)
    return arc(t, TH1, C2, rel(B1, -1), ch_(B3), .8)
HP = V((.52, 1.75, 2.72)); PH = V((FX + .30, FY - .30, 1.62))
def plu(t):
    if t < HOV0: u = clamp((t - UPT) / (HOV0 - UPT)); return PH.lerp(HP, ss(u)) + V((-.30 * math.sin(math.pi * u), 0, .25 * math.sin(math.pi * u)))
    k = ss((t - HOV0) / 6) * (1 - ss((t - HOV1 + 6) / 6)); h = HP + V((.34 * math.sin((t - HOV0) * .17), .15 * math.sin((t - HOV0) * .11), .09 * math.sin((t - HOV0) * .29))) * k
    return h if t < HOV1 else h.lerp(PH, ss((t - HOV1) / (BACK - HOV1)))
def anim(f):
    glide(f, KN, .3 * math.sin(f * .04), 9, (0, .8, 1.1)); [q.set(f) for q in FO]; T1.off(); T2.off(); [show(o, 0) for o in (*GL, *COIN)]; w = math.sin(f * .3); BALL.location = (-1.25, -.05, .185); BALL.rotation_euler = (.4, .5, .3)
    # ---- red disc
    cap = V((FX + .36, FY - .34, 1.26)); sell = V((-.03, .06, .92)); up = V((.12 * math.sin(f * .4), -.26, -1)); sp = .62 * f; rh = None
    if f < CATCH: p = red(f); lk = 1 - ss((f - 510) / 9); up = V((.25 * math.sin(f * .16), -.55 + .3 * ss((f - 545) / 20), -1)).lerp(V(cam.matrix_world.to_3x3() @ V((0, 0, -1))), lk); T1.draw(f, red, 7, .9 * ss((f - 514) / 8), f0=512)
    elif f < TH0:
        s = ss((f - 578) / 8); g = ss((f - GIVE + 7) / 7); own = ss((f - GIVE - 1) / 7); wd = pulse(f, TH0 - 8, TH0 - 3, 3); g2 = ss((f - TH0 + 4) / 4)
        p = mix(mix(cap, V((FX - .02, FY - .42, .80)), s), sell, g); p = mix(p, ch_(B0) + V((-.18 * wd, 0, 0)), own); p = mix(p, rel(B0, 1), g2); up = V((0, -.35 - .55 * s * (1 - g), -1)); sp = .62 * CATCH
    elif f < C1 or TH1 <= f < C2: p = red(f); T1.draw(f, red, 6, .9, f0=TH0 if f < C1 else TH1)
    elif f < TH1: wd = pulse(f, TH1 - 8, TH1 - 3, 3); p = mix(ch_(B1) + V((.18 * wd, 0, 0)), rel(B1, -1), ss((f - TH1 + 4) / 4)); sp = .62 * C1
    else: p = ch_(B3) + V((-1.5 * ss((f - 722) / 26), .02, -.03)); sp = .62 * C2; up = V((0, -.45, -1))
    RD_.put(p, up, sp) if f < 750 else show(RD_.root, 0)
    # ---- pluto disc: stands on the counter, flies as a saucer, comes home
    tk = ss((f - 634) / 7); dsp = V((SX + .27, SY - .09, SZ + .275)); gb = ss((f - UPT + 4) / 5); hold = V((FX + .04, FY - .42, .84)); dn = ss((f - BACK - 4) / 8); sway = .10 * math.sin((f - 740) * .20) * ss((f - 748) / 6)
    if f < UPT: q = mix(mix(dsp, hold, tk) + V((0, -.14 * math.sin(math.pi * tk), .05 * math.sin(math.pi * tk))), PH, gb); pu = V((0, .95, -.30)).lerp(V((0, .1, -1)), max(gb, .45 * tk)); PL.put(q, pu, 0)
    elif f < BACK: q = plu(f); PL.put(q, V((.20 * math.sin(f * .21), .16 + .1 * math.sin(f * .15), -1)), .34 * (f - UPT)); T2.draw(f, plu, 6, .9 * (1 - ss((f - HOV0 + 5) / 6) + ss((f - HOV1) / 5)) * (1 - ss((f - BACK + 4) / 4)), f0=UPT if f < 700 else HOV1)
    else: q = mix(PH, V((FX + .02 + sway, FY - .44, .80)), dn) + V((.20 * math.sin(math.pi * dn), -.05 * math.sin(math.pi * dn), 0)); PL.put(q, V((0, .85 * dn, -1 + .35 * dn)), .34 * (BACK - UPT))
    # ---- Fred
    FR.at(FX, FY, lerp(0, -26, ss((f - 584) / 8)) + 26 * ss((f - 606) / 10) + 30 * ss((f - 628) / 8) * (1 - ss((f - 642) / 8)) + 28 * ss((f - POP - 3) / 5)); lo = [wpt(FR, (sx * .185, -.08, .57 + .02 * w)) for sx in (1, -1)]; j = pulse(f, 550, 566, 6); aL, aR = lo
    wv = wpt(FR, (-.36, -.15, 1.32 + .06 * math.sin(f * .9)))
    if f < CATCH: aL = mix(lo[0], cap + V((-.13, .0, -.21)), ss((f - 556) / 10)); aR = mix(lo[1], wv, pulse(f, 540, 562, 5))
    elif f < GIVE + 2: s = ss((f - 578) / 8); g = ss((f - GIVE + 7) / 7); aL = mix(cap + V((-.13, 0, -.21)), p + V((.238, 0, .0)), s); aL = mix(aL, p + V((.23, .02, 0)), g); aR = mix(lo[1], p + V((-.238, 0, 0)), s * (1 - ss((f - GIVE + 9) / 4))); aR = mix(aR, wpt(FR, (-.10, -.40, .86)), ss((f - GIVE + 5) / 5))
    elif f < 626: aR = mix(wpt(FR, (-.10, -.40, .86)), lo[1], ss((f - 606) / 6)); aL = lo[0]
    elif f < UPT: r_ = ss((f - 628) / 6); aL = mix(lo[0], q + V((.236, -.01, .03)), r_); aR = mix(lo[1], q + V((-.236, -.01, .03)), ss((f - 637) / 6) * (1 - gb)); aL = mix(aL, PH + V((-.10, .05, -.09)), gb)
    elif f < BACK: b = ss((f - UPT) / 9); t_ = ss((f - HOV1 - 4) / 9); aL = mix(PH + V((-.10, .05, -.09)), wpt(FR, (.24, -.20, 1.02 + .02 * w)), b); aL = mix(aL, PH + V((-.10, .05, -.09)), t_); aR = mix(lo[1], wpt(FR, (-.24, -.20, 1.02 - .02 * w)), b); aR = mix(aR, lo[1], t_)
    else: aL = mix(PH + V((-.10, .05, -.09)), q + V((.236, -.01, .02)), dn); aR = mix(lo[1], q + V((-.236, -.01, .02)), dn)
    foc = red(f) if f < CATCH else V((B0[0], B0[1], 1.0)) if f < 626 else q if f < BACK + 6 else V((FX, -3, 1.2)) if f < POP + 2 else V((1.45, 1.1, 1.45)); hy, hn = look_at(FR, foc); se = ss((f - BACK - 6) / 6) if f < POP else ss((f - POP - 2) / 3)
    ex = pick(f, (0, "smile"), (556, "happy"), (574, "grin"), (590, "happy"), (604, "dl_wink"), (616, "happy"), (634, "ip_sly"), (655, "gr_awe"), (690, "dl_joy"), (722, "happy"), (742, "grin"), (POP + 3, "shock"), (PLAT + 4, "ck_awe"), (782, "nervous")); hop = .10 * bump(f, CATCH, 7) + .16 * abs(math.sin((f - 676) * .24)) * (674 < f < 713)
    FR.z = 0; FR.at(FX, FY, math.degrees(FR.yaw) + 0, hop) if hop else None
    if hop: aL, aR = [V(a) + V((0, 0, hop if (HOV0 < f < HOV1) else 0)) for a in (aL, aR)]
    FR.pose(f, ex, armL=aL, armR=aR, head_yaw=clamp(hy, -.7, .7) * (1 if f < BACK + 6 or f > POP else 1 - se), head_nod=clamp(hn, -.42, .25) * .9, head_tilt=.06 * w * (f > BACK) + .03 * w, lean=.03 - .08 * bump(f, POP + 3, 9), squash=1 + .05 * bump(f, POP + 3, 6), nb=580 < f < 760)
    # ---- customers
    crz = ss((f - 664) / 8) * (1 - ss((f - HOV1 - 2) / 10)); P4 = (B0, B1, B2, B3)
    for i, a in enumerate(BG):
        x, y = P4[i]; hp = (.17 * abs(math.sin((f - 668) * (.22 + .02 * i) + i))) * crz * (668 < f < 726); 
        jt = {1: ((620, 9),), 3: ((620, 10), (656, 10)), 2: ((612, 10), (632, 10)), 0: ((632, 9), (652, 9))}[i]; hp += sum(.16 * 4 * u * (1 - u) for t, L in jt if 0 < (u := (f - t) / L) < 1)
        yw = {0: 34 * (1 - ss((f - 603) / 6)) + 22 * pulse(f, 607, 618, 5), 1: -34 * pulse(f, TH1 - 6, TH1 + 3, 5), 2: 22, 3: -8}[i]; foc = V((FX, FY, 1.1)) if i in (0, 2) and f < 604 else red(f) if red(f) is not None and f < C2 else (RD_.root.location if f < 664 else q)
        if f > POP + 2: foc = V((1.45, 1.1, 1.4))
        (x := x + 1.9 * ss((f - 726) / 28), tagv(a.ch.root, f < 756)) if i == 1 else (x := x - 1.5 * ss((f - 722) / 26), tagv(a.ch.root, f < 750)) if i == 3 else 0; go = (i == 1 and 726 < f < 756) or (i == 3 and 722 < f < 750); yw = (62 if i == 1 else -40) if go else yw
        a.at(x, y, yw, hp); lo = [wpt(a, (sx * .185, -.08, .57 + .02 * math.sin(f * .3 + i))) for sx in (1, -1)]; hy, hn = look_at(a, foc); pt = wpt(a, (.30 if i != 1 else .26, -.24, 1.30 + .03 * math.sin(f * .6 + i))); hi = wpt(a, (-.33, -.16, 1.24 + .06 * math.sin(f * .8 + 2 * i))); ha = [mix(lo[0], pt, crz), mix(lo[1], hi, crz if i % 2 == 0 else crz * .0)]
        if i % 2: ha[1] = mix(lo[1], wpt(a, (-.17, -.22, 1.00)), crz)
        if i == 0:
            c_ = ss((f - 584) / 7) * (1 - ss((f - GIVE - 1) / 5)); ha[0] = mix(ha[0], V((-.03, .06, .92)) + V((-.12, -.20, -.02)), 0)
            if GIVE - 2 <= f < TH0 + 1: g = ss((f - GIVE + 2) / 4); wd = ss((f - TH0 + 4) / 4); ha = [mix(ha[0], RD_.root.location + V((mix_(.236, -.20, wd), 0, .0)), g), mix(ha[1], RD_.root.location + V((-.236, 0, .0)), g * (1 - wd))]
            ck = ss((f - 582) / 6) * (1 - ss((f - 592) / 5)); ha[0] = mix(ha[0], wpt(a, (.10, -.42, .92)), ck)
        if i == 1 and C1 - 8 < f < TH1 + 1: g = ss((f - C1 + 8) / 6); c0 = ch_(B1) if f < C1 else RD_.root.location; wd = ss((f - TH1 + 4) / 4); ha = [mix(ha[0], c0 + V((.240, 0, 0)), g * (1 - wd)), mix(ha[1], c0 + V((mix_(-.240, .20, wd), 0, 0)), g)]
        if i == 3 and f > C2 - 8: g = ss((f - C2 + 8) / 6); c0 = ch_(B3) if f < C2 else RD_.root.location; ha = [mix(ha[0], c0 + V((sx * .240, 0, .0)), g) if sx > 0 else mix(ha[1], c0 + V((-.240, 0, 0)), g) for sx in (1, -1)]; ha = [h + V((0, 0, hp)) * 0 for h in ha]
        if i == 3 and f >= C2 and not go: a.at(x, y, 0, 0); hp = 0
        ex = "bs_want" if i in (0, 2) and f < 598 else "ck_awe" if 664 < f < 684 else ("pt_scream", "rm_adore", "tn_awe", "gr_awe")[i] if 684 <= f < 722 else "shock" if f > POP + 3 else ("dl_joy", "happy", "laugh", "tn_glad")[(i + (f // 34)) % 4]
        if go: walk(a, f, x, y, D2(0) + a.yaw, abs(x - P4[i][0]), pulse(f, 726, 754, 4) if i == 1 else pulse(f, 722, 748, 4), st=.24, expr=ex, **(dict(armL=ha[0], armR=ha[1]) if i == 3 else {})); continue
        a.pose(f, ex, armL=ha[0], armR=ha[1], head_yaw=clamp(hy, -.65, .65), head_nod=clamp(hn, -.42, .06 if i == 0 else .3) * .85, head_tilt=.06 * math.sin(f * .27 + i * 2), nb=f > 600)
    for i, o in enumerate(COIN[:2]):
        u = (f - 588 - 3 * i) / 11
        if 0 < u < 1: o.location = V((-.24, -.10, .94)).lerp(V((FX - .16, FY - .42, .88)), u) + V((0, -.05, .34 * 4 * u * (1 - u))); o.rotation_euler = (1.2 + f * .9, f * .4, 0); show(o, 1)
    # ---- the visitors
    for i, a in enumerate(AL):
        t = f - POP - 5 * i; rise = ss(t / 7) + .10 * bump(f, POP + 5 + 5 * i, 6); ax, ay = (1.62, 1.26) if i == 0 else (.98, 1.24); z = lerp(-.42, .60 if i == 0 else .72, rise); tagv(a.ch.root, t > -1); a.at(ax, ay, -10 if i == 0 else -22, z)
        if t <= -1: continue
        se = ss((f - PLAT + 5) / 6); pp = V((ax - .02, ay - .33, z + .50)); a.at(ax, ay, -6 if i == 0 else -4, z)
        if i == 0: aL, aR = mix(wpt(a, (.22, -.12, .60)), pp + V((.20, .02, -.05)), se), mix(wpt(a, (-.22, -.12, .60)), pp + V((-.20, .02, -.05)), se)
        else: aL, aR = wpt(a, (.20, -.14, .66)), wpt(a, (-.36, -.18, 1.30 + .08 * math.sin(f * .8)))
        hy, hn = look_at(a, V((FX, FY, 1.1))); a.pose(f, ("tn_glad", "happy")[i] if f < PLAT + 2 else ("grin", "laugh")[i], armL=aL, armR=aR, head_yaw=clamp(hy, -.5, .2) * (1 if (f // 16) % 2 or f < PLAT else 1) * .5, head_nod=.05, head_tilt=.10 * math.sin(f * .3 + i * 2), nb=True); [setattr(e, "rotation_euler", (.10 * math.sin(f * .7 + s), .20 * math.sin(f * .5 + i + s), 0)) for e, s in a.fe]
    se = ss((f - PLAT + 5) / 6); z = AL[0].z; pp = V((1.60, .93, z + .50 - .42 * (1 - se))); PM.put(pp, (0, -.12, 1), .2, float(f > PLAT - 5) * min(1, .4 + se)); FOOD.location = pp + V((0, 0, -.036)); show(FOOD, float(f > PLAT - 5) * min(1, .4 + se) * 1.12)
    if PLAT < f < PLAT + 18: k = (f - PLAT) / 18; o = GL[0]; o.location = pp + V((.27, -.14, .02)); o.rotation_euler = (0, k * 2, 0); show(o, .12 * math.sin(math.pi * k))
def mix_(a, b, u): return a + (b - a) * u
KICKS += [(CATCH, .4), (POP, .5), (PLAT, .4)]
if __name__ == "__main__": run2(anim)
