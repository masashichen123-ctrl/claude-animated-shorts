# The church choir. Frames 564-804: "Then there was Art. Art sang in a church choir, and his paper bookmarks kept falling out of his song book. Every. Single. Week. Then it hit him!"
import os; os.environ["BLIGHT"] = "golden"
from kit import *; from kit import _em, _hull, _cyl
YW = 2.0; ZR = .34; WEEK = (715, 733, 752); POPUP = 584; OPEN = 652; HIT = 787
# ---------------- set
def st(d, S):
    d.rectangle((0, 0, *S), fill="#e8a868"); r = random.Random(4)
    for j in range(8):
        for i in range(-1, 5): x = i * 256 + (j % 2) * 128; d.rounded_rectangle((x + 5, j * 128 + 5, x + 251, j * 128 + 123), 14, fill=r.choice(("#ffd9a4", "#ffd299", "#ffe0b2")))
WL = ttex("chw", tex("sn_chw", (1024, 1024), st)); FL = ttex("chf", P.planks("sn_chfl", "#b8623a", "#7d3c2c", 5, size=1024)); WD_ = mt("stall", "#b5562f"); WD2 = mt("stall2", "#d9783f"); TR = mt("chtrim", "#8a3f2c")
wall("w", -4, 4, YW, 5.2, WL, 2.0); floor("fl", -4, 4, -6, YW + .1, FL, 1.7); strip("sk", -4, 4, YW, .08, .22, .14, TR); strip("bm", -4, 4, YW, 3.95, .20, .26, TR)
def glass(k):
    def fn(d, S):
        w, h = S; C_ = ("#ff5a5a", "#ffb52e", "#3fa0ff", "#39c27a", "#b35af0", "#ffe066", "#ff7fb8"); r = random.Random(k); d.rectangle((0, 0, w, h), fill="#3a2a5a"); n, m = 5, 9
        for j in range(m):
            for i in range(n): x, y = w * i / n, h * j / m; q = 7; c = C_[(i * 2 + j * 3 + k) % 7]; d.polygon([(x + w / n / 2, y + q), (x + w / n - q, y + h / m / 2), (x + w / n / 2, y + h / m - q), (x + q, y + h / m / 2)], fill=c); [d.polygon(P_, fill=C_[(i + j * 2 + k + z) % 7]) for z, P_ in enumerate(([(x + q, y + q), (x + w / n / 2 - q, y + q), (x + q, y + h / m / 2 - q)], [(x + w / n - q, y + q), (x + w / n / 2 + q, y + q), (x + w / n - q, y + h / m / 2 - q)], [(x + q, y + h / m - q), (x + w / n / 2 - q, y + h / m - q), (x + q, y + h / m / 2 + q)], [(x + w / n - q, y + h / m - q), (x + w / n / 2 + q, y + h / m - q), (x + w / n - q, y + h / m / 2 + q)]))]
        cx, cy = w / 2, h * .22; [d.ellipse((cx - q, cy - q, cx + q, cy + q), fill=c) for q, c in ((w * .30, "#3a2a5a"), (w * .28, "#ffe066"), (w * .20, "#3a2a5a"), (w * .185, "#ff7a3d"), (w * .09, "#fff6c0"))]
    return fn
def arch(x, z0, w, h, k):
    n = 24; r = w / 2; pts = [(-r, 0), (r, 0)] + [(r * math.cos(math.pi * i / n), h - r + r * 1.15 * math.sin(math.pi * i / n)) for i in range(n + 1)]; H_ = h + .15 * r
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); f_ = bm.faces.new([bm.verts.new((x + a, YW - .03, z0 + b)) for a, b in pts])
    for l in f_.loops: l[uv].uv = ((l.vert.co.x - x + r) / w, (l.vert.co.z - z0) / H_)
    if f_.normal.y > 0 or True: bm.normal_update()
    if f_.normal.y > 0: f_.normal_flip()
    o = T.mesh_obj(f"gl{k}", bm, emit_tex(f"gl{k}m", tex(f"sn_glass{k}", (500, 900), glass(k)), 1.12), "noline", smooth=False); o.visible_shadow = False; tubeobj(f"gf{k}", [V((x + a, YW - .035, z0 + b)) for a, b in pts], .050, TR, .010, None, 10, True); hb(f"gs{k}", w + .34, .26, .10, (x, YW - .09, z0 - .06), TR, .015, .009)
for k, x in enumerate((-1.42, 0, 1.42)): arch(x, 1.72 if k != 1 else 1.86, .84 if k != 1 else .98, 1.72 if k != 1 else 1.84, k)
for s in (-1, 1): lth(f"pil{s}", [(0, -.05), (.20, -.05), (.20, .12), (.13, .18), (.13, 3.70), (.21, 3.84), (.21, 3.98), (0, 3.98)], mt("pilr", "#fff0d4"), (s * .73, YW - .22, 0), .011, None, 28)
hb("ris", 3.7, 1.05, ZR + .06, (0, 1.25, ZR / 2 - .03), WD_, .015, .010); hb("rist", 3.8, .10, .06, (0, .74, ZR - .02), WD2, .012, .008); RC = hb("rc", 1.7, 6.5, .03, (0, -2.6, -.004), mt("carp", "#d8283f"), .004, .008); hb("rc2", 1.42, 6.4, .02, (0, -2.6, .006), mt("carp2", "#ee4a5c"), .004, 0)
YP = -.40; hb("pnl", 3.3, .10, .60, (0, YP, .26), WD_, .015, .010); hb("pnt", 3.44, .24, .055, (0, YP, .575), WD2, .015, .009); hb("pnb", 3.42, .16, .12, (0, YP, .02), WD2, .012, .008); [hb(f"pn{i}", .44, .03, .32, (-1.38 + .552 * i, YP - .054, .31), WD2, .015, .007) for i in range(6)]
for s in (-1, 1):
    e = _em(f"cd{s}"); e.location = (s * 1.30, -.95, 0); lth(f"cda{s}", [(0, -.03), (.13, -.03), (.13, .02), (.05, .06), (.028, .10), (.028, .92), (.075, .97), (.075, 1.0), (0, 1.0)], GLD, par=e, ol=.008); lth(f"cdb{s}", [(0, .99), (.036, .99), (.036, 1.26), (0, 1.27)], mt("wax", "#fff6dc"), par=e, ol=.006); q = T.ell(f"cdf{s}", (.020, .020, .044), (0, 0, 1.325), T.flat("cflame", "#ffd84a", 1.5), c="noline", seg=16, rings=12); q.parent = e; q.visible_shadow = False; g = glow(f"cdg{s}", (0, .05, 1.33), .30, "#ffc860", .40); g.parent = e
for i, (x0, x1, a) in enumerate(((-1.42, -.35, .13), (0, .85, .10))):       # light falling in through the coloured panes
    bm = bmesh.new(); V_ = [bm.verts.new(p) for p in ((x0 - .36, YW - .12, 3.3), (x0 + .36, YW - .12, 3.3), (x1 + .75, 1.62, .4), (x1 - .35, 1.62, .4))]; bm.faces.new(V_); o = T.mesh_obj(f"bmn{i}", bm, T.flat(f"beam{i}", ("#ffe08a", "#ffd0e8")[i], 1., a), "noline", smooth=False); o.visible_shadow = False
finish_uv()
# ---------------- cast
AR = singer(0, "ar"); _k = AR.ch; tie(_k, "#ffc21f", bow=True); S_ = [singer(i, f"si{i}") for i in range(1, 5)]; POS = [(-.56, .10, 0, 14), (.56, .10, 0, -14), (.27, .98, ZR - .012, -4), (-.29, .98, ZR - .012, 6)]
BK = Book("bk", "#e8352f"); B1, B2 = Book("b1", "#2f8fe8", .13, .19), Book("b2", "#2f8fe8", .13, .19); HB_ = Book("hb", "#27a35a", .17, .25, .040); STK = [pstrip(f"sk{i}", i % 4, .12) for i in range(6)]
RG = [dict(t=t0 + dt, seed=20 * b + i, o=pstrip(f"ps{b}_{i}", (i + b) % 4, (.35, .7)[i % 2]), i=i, b=b) for b, t0, n, sp in ((0, 672, 11, 2.7), (1, 716, 11, .5), (2, 734, 11, .5), (3, 753, 15, .5)) for i, dt in ((i, i * sp) for i in range(n))]
GAG = pstrip("gag", 1, .6); GAG2 = Slab("gag2", .050, .19, bpy.data.materials["pst" + PASTEL[1][1:]], bpy.data.materials["pst" + PASTEL[1][1:]], 2, 8, .003, .0055); GAG2.o.rotation_mode = "QUATERNION"
MN = [mnote(f"mn{i}", ("#e2466a", "#2f6fe0", "#7a3fd0", "#22a35a")[i % 4]) for i in range(7)]; ST = stars(7); WP, WE = Wipe("wp", "song", (-1., .25), .15), Wipe("we", "song", (-.25, 1.), .3)
K_ = [(562, (-.25, -3.40, 2.35), (-.05, 1.2, 2.45), 48), (580, (-.14, -3.50, 1.85), (-.02, .8, 1.72), 48), (600, (.0, -3.60, 1.42), (0, .2, 1.18), 48), (634, (.07, -3.46, 1.38), (.0, .1, 1.14), 48), (662, (.05, -3.36, 1.32), (.0, 0, 1.02), 48), (700, (-.03, -3.34, 1.30), (.0, 0, .97), 48), (730, (-.05, -3.40, 1.34), (-.0, 0, .98), 48), (762, (.0, -3.46, 1.38), (.0, .1, 1.05), 48), (786, (.04, -3.36, 1.44), (.0, .1, 1.17), 48), (806, (.03, -3.22, 1.40), (.0, .1, 1.17), 48)]
def sing(f, i): p = (f * .105 + i * .25) % 1; return "bs_gape" if p < .45 else "ck_awe" if p < .72 else "tn_awe"
def rot(*e): return Euler(e).to_quaternion()
def anim(f):
    w = math.sin(f * .33); beat = math.sin(f * .165); [show(o, 0) for o in (*ST, *MN)]; on = 566 < f < 660; swa = .10 * beat * (1 - ss((f - 662) / 8)) + .03 * math.sin(f * .1)
    # ---------------- Art
    up = ss((f - POPUP) / 6); hop = .07 * math.sin(math.pi * max(0, min(1, (f - POPUP - 2) / 9))); z = -.95 * (1 - up) + hop; wk = sum(f >= t for t in WEEK); c = ("#ffc21f", "#e8352f", "#2f8fe8", "#27b36a")[wk]; AR.stole(c); [a.stole(c) for a in S_]
    jolt = sum(bump(f, t + 1, 4) for t in WEEK); hit = ss((f - HIT) / 2) * (1 - ss((f - HIT - 7) / 7)); idea = ss((f - 796) / 5)
    ex = sing(f, 0) if 603 < f < 644 else pick(f, "dl_joy", (597, "happy"), (644, "happy"), (OPEN, "tn_glad"), (671, "bs_huh"), (680, "pt_ooh"), (696, "worried"), (708, "tn_down"), (715, "angry"), (725, "skeptical"), (733, "angry"), (743, "bored"), (752, "bs_beg"), (770, "rm_dead"), (779, "bs_huh"), (HIT, "pained"), (791, "ck_dizzy"), (797, "tn_awe"))
    AR.at(0, 0, 0, z); dn = ss((f - 646) / 8); shut = [bump(f, t - 3, 5) for t in WEEK]; sh_ = max(shut); bo = ss((f - 640) / 12); shk = .012 * math.sin(f * 1.5) * ss((f - 678) / 4) * (1 - ss((f - 704) / 6))
    bz = lerp(.70, .84, bo) + .05 * jolt + shk - .05 * ss((f - 766) / 8); AB = AR.w((0, -.265, bz)); an = lerp(82, 22, bo); an = lerp(an, 80, sh_); BK.root.location = AB; tb = -.30 - .10 * bo; BK.root.rotation_quaternion = rot(0, 0, AR.yaw) @ rot(tb, 0, .0); BK.open(an); show(BK.root, 1 if up > .3 else 0)
    hx = BK.w * math.cos(D2(an)) * .74 + .012; M = Matrix.Translation(AB) @ BK.root.rotation_quaternion.to_matrix().to_4x4(); hl, hr = (M @ V((s * hx, -.026 + BK.w * math.sin(D2(an)) * .74, -.060)) for s in (1, -1))
    wv = ss((f - POPUP - 1) / 5) * (1 - ss((f - 599) / 6)); hl = hl.lerp(AR.w((.31, -.12, 1.10 + .05 * math.sin(f * .75))), wv); fg = idea; hr = hr.lerp(AR.w((-.31, -.16, 1.24)), fg); oh = ss((f - HIT - 1) / 3) * (1 - ss((f - 797) / 4)); hl = hl.lerp(AR.w((.28, -.05, 1.33)), oh)
    AR.pose(f, ex, armL=hl, armR=hr, head_nod=.22 * dn * (1 - ss((f - 764) / 6)) - .06 * wv + .22 * hit - .06 * idea + .10 * jolt, head_tilt=swa - .05 * w * jolt + .10 * math.sin(f * .6) * oh, head_yaw=.12 * math.sin(f * .07) * (1 - dn) + .10 * math.sin((f - 700) * .22) * ss((f - 696) / 4) * (1 - ss((f - 712) / 3)), bob=.012 * abs(beat) * on + .004 * math.sin(f * .2), squash=1 - .20 * hit + .06 * bump(f, POPUP + 7, 4) + .05 * jolt, lean=.02 + .05 * dn, nb=True)
    # ---------------- the others
    for i, (a, (x, y, zz, yw)) in enumerate(zip(S_, POS)):
        gaped = i == 0 and f >= 742; look = ss((f - 684) / 6) * (1 - ss((f - 764) / 8)); s_ = 1 if x < 0 else -1; a.at(x, y, yw, zz)
        if f < 646 + 5 * i: e_ = sing(f, i + 1)
        else: e_ = pick(f, ("happy", "rm_adore", "happy", "smile")[i], (686 + 3 * i, ("bs_huh", "skeptical", "tn_down", "gr_awe")[i]), (717 + i, ("happy", "bored", "tn_down", "smug")[i]), (735 + i, ("bs_gape", "neutral", "bs_huh", "grin")[i]), (754 + i, ("pt_fear", "rm_dead", "bored", "laugh")[i]), (772, ("pt_fear", "happy", "smile", "happy")[i]), (HIT + 1, ("pt_fear", "tn_cross", "nervous", "pt_ooh")[i]))
        if gaped: e_ = pick(f, "ck_strain", (750, "pt_fear"))
        if i == 0 and 733 <= f < 742: e_ = "bs_gape"
        if i in (0, 1):
            b = (B1, B2)[i]; q = a.w((0, -.25, .80 + .006 * beat)); b.root.location = q; b.root.rotation_quaternion = rot(0, 0, a.yaw) @ rot(-.42, 0, 0); b.open(22); m = Matrix.Translation(q) @ b.root.rotation_quaternion.to_matrix().to_4x4(); h1, h2 = (m @ V((s * (b.w * math.cos(D2(22)) * .74 + .010), .018, -.050)) for s in (1, -1))
        elif i == 2:                 # turns a page with too much swing; the heavy book slips out of the hands
            rs = ss((f - 762) / 9); q = a.w((0, -.29, .86)).lerp(V((.17, .60, 1.54)), rs) + V((0, 0, .02 * math.sin(f * .9) * rs)); t = f - 776; h1, h2 = q + V((.11, -.01, -.06)), q + V((-.11, -.01, -.06))
            if t > 0: h1 = h1.lerp(a.w((.27, -.22, 1.02 + .03 * w)), ss(t / 5)); h2 = h2.lerp(a.w((-.27, -.22, 1.02 - .03 * w)), ss(t / 5))
        else: h1, h2 = a.w((.05, -.20, .74)), a.w((-.05, -.20, .74))
        hy = s_ * .45 * look - s_ * .02; a.pose(f, e_, armL=h1, armR=h2, head_tilt=swa * (1 if i % 2 else .8), head_yaw=hy, head_nod=.10 * look + (.26 if i > 1 else 0) * ss((f - 778) / 5) - .10 * ss((f - 764) / 6) * (i == 2) * (1 - ss((f - 776) / 4)) - .12 * bump(f, 742, 5) * (i == 0), bob=.012 * abs(beat) * on, squash=1 + .05 * bump(f, 742, 4) * (i == 0), nb=True)
        if i == 2:
            if t <= 0: HB_.root.location = q; HB_.root.rotation_quaternion = rot(-.35, 0, 0); HB_.open(lerp(30, 14, rs))
            else:
                p0, p1 = V((.17, .60, 1.54)), V((.015, .03, 1.475)); u = t / (HIT - 776)
                if u <= 1: p = p0.lerp(p1, u); p.z += 4 * .17 * u * (1 - u) + 0; HB_.root.location = p; HB_.root.rotation_quaternion = rot(lerp(-.35, -1.60, u), 0, .3 * u); HB_.open(lerp(14, 82, ss(u * 1.4)))
                else: v = f - HIT; p = p1 + V((.052 * v, -.012 * v - .022 * min(v, 10), .055 * v - .0072 * v * v)); HB_.root.location = p; HB_.root.rotation_quaternion = rot(-1.60 - .12 * v, .16 * v, .3 + .1 * v); HB_.open(82)
    # ---------------- bookmarks: peeping out of the book, then raining
    N0 = sum(1 for r in RG if r["b"] == 0 and f >= r["t"]); vis = 0 if f < 640 else 1
    for i, o in enumerate(STK):
        wk0 = [t for t in WEEK if f < t + 1.5]; stay = 1 if f < 676 + 4 * i else ss((f - (wk0[0] - 7 if wk0 else 9999)) / 3) if wk0 else 0; x = (-.105, -.065, -.025, .03, .07, .11)[i]; q = M @ V((x, .014 + abs(x) * math.tan(D2(min(an, 70))) * .9 + .002 * i, .120 + (.050, .072, .058, .078, .052, .066)[i] - .06 * (1 - stay))); put(o, q, BK.root.rotation_quaternion @ rot(0, (-.12, .06, -.05, .08, -.06, .12)[i], 0), 1 if vis * stay > .02 and up > .3 and an < 60 else 0)
    for r in RG:
        t = f - r["t"]; i = r["i"]
        if t <= 0: show(r["o"], 0); continue
        g = random.Random(r["seed"]); sx = (1 if i % 2 else -1); x = sx * g.uniform(.02, .13); burst_ = r["b"] > 0; ap = V((sx * g.uniform(.16, .34), YP - g.uniform(.10, .22), g.uniform(.80, .90))) if burst_ else V((x * 1.3, YP - .13, .70)); st_ = V((x, -.30, .74)); T1 = 6 if burst_ else 5
        if t < T1: u = t / T1; p = st_.lerp(ap, u); p.z += .05 * math.sin(math.pi * u); q = rot(-.3 - .5 * u, sx * .9 * u * burst_, 0); put(r["o"], p, q, min(1, .35 + t / 4)); q1 = q
        else:
            q1 = rot(-.8, sx * .9 * burst_, 0); p, q, u = leaf(t - T1, ap, .028 + .002 * (i % 5) + .004 * r["b"], r["seed"], sx * g.uniform(.0, .45), -g.uniform(.12, 1.0), .09, .0060, .042, 0); put(r["o"], p, q1.slerp(q, ss((t - T1) / 5)) if t - T1 < 5 else q)
    # one strip straight into the open mouth of the neighbour
    mo = mouth(S_[0], .02, -.36, .012); show(GAG, 0); show(GAG2.o, 0)
    if 734 <= f < 742: u = (f - 734) / 8; p = V((-.08, -.32, .86)).lerp(mo, u); p.z += .16 * math.sin(math.pi * u) * .8; put(GAG, p, rot(-1.2 - .3 * u, .5 * (1 - u), .4))
    elif f >= 742: GAG2.bend(1.0 + .35 * math.sin(f * .7) * math.exp(-(f - 742) / 14) + .08 * w, .2); put(GAG2.o, mo + V((0, .012, .0)), S_[0].ch.head.matrix_world.to_quaternion() @ rot(-.95, 0, 0), min(1, .5 + (f - 742) / 6))
    # ---------------- music in the air
    if 600 < f < 664:
        for i, o in enumerate(MN): u = ((f - 602) / 46 + i / 7) % 1; b0 = f - u * 46; s = 1 if i % 2 else -1; on_ = 1 if 602 <= b0 < 642 else 0; o.location = (s * (.36 + .10 * (i % 3)) + .05 * math.sin(f * .12 + i) - (.62 if i % 3 == 0 else -.62 if i % 3 == 1 else 0) * .55, .55 + .06 * i, 1.62 + .85 * u); show(o, .95 * math.sin(math.pi * min(1, u * 1.02)) ** .5 * on_ if 0 < u < .98 else 0); o.rotation_euler = (0, .18 * math.sin(f * .2 + i), 0)
    if f >= HIT: burst(ST, f, HIT - 1, (0, -.02, 1.50), .22, .46, .075, 15)
    camk(f, K_, 6, V((0, 0, 1.1))); WP.set(f, 564); WE.set(f, 805, 7)
KICKS += [(715, .4), (733, .45), (752, .6), (HIT, .8)]
if __name__ == "__main__": run2(anim)
