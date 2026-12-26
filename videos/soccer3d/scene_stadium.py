# The stadium in bright colour. 0-66 "Why are soccer balls black and white?" (the ball comes to the lens)   1063-1138 "Today, World Cup balls come in every color."
# TVPIC=720 python scene_stadium.py <tmp> 67-121 | 632-751 : the pictures for the television (clip a, clip c)
import os; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl, _tor
TV = bool(os.environ.get("TVPIC")); F0 = FRAMES_ARG()[0]; PAR = F0 >= 1000; CLIP = "a" if TV and F0 < 600 else "c" if TV else ""
# ---------------- set
def grass(d, S):
    w, h = S; r = random.Random(3); d.rectangle((0, 0, w, h), fill="#62c044")
    for i in range(2): d.rectangle((0, h * i / 2, w, h * i / 2 + h / 4), fill="#52b03a")
    for _ in range(2600):
        x, y = r.uniform(0, w), r.uniform(0, h); k = r.uniform(4, 11); c = ("#78d256", "#3f9a30", "#6cc84a")[r.randrange(3)]; d.line((x, y, x + r.uniform(-3, 3), y - k), fill=c, width=3)
GR = T.toon("st_grass", "#ffffff", tex=tex("st_grassp", (1024, 1024), grass), shadow=(.50, .56, .80)); g_ = T.box("floor", (60, 60, .1), (0, 12, -.05), GR, c="noline"); T.uv_box(g_, 4.)
LN = T.flat("st_line", "#f7fff0", 1.0)
def ln(n, x0, x1, y0, y1): o = T.box(n, (x1 - x0, y1 - y0, .004), ((x0 + x1) / 2, (y0 + y1) / 2, .006), LN, c="noline"); o.visible_shadow = False
ln("l0", -30, 30, 11.0, 11.12); ln("l1", -4.6, 4.6, 7.2, 7.30); ln("l2", -4.6, -4.5, 7.2, 11.0); ln("l3", 4.5, 4.6, 7.2, 11.0); ln("l4", -30, 30, .60 if not PAR else 3.2, .68 if not PAR else 3.28)
bm = bmesh.new(); n = 64; a_ = [[bm.verts.new((q * math.cos(math.tau * i / n), .64 + q * math.sin(math.tau * i / n), .007)) for i in range(n)] for q in (2.6, 2.68)]; [bm.faces.new((a_[0][i], a_[1][i], a_[1][(i + 1) % n], a_[0][(i + 1) % n])) for i in range(n)]; c_ = T.mesh_obj("ring", bm, LN, "noline", smooth=False); c_.visible_shadow = False; c_.location.y = 0 if not PAR else 2.6
GX = -.9 if not PAR else 1.2; gl = lattice("goal", ((-1.75, -1.65), (1.65, 1.75)), ((0, 0), (1.50, 1.60)), -.05, .05, tn_ := sf("post", "#ffffff")); gl.location = (GX, 11.0, 0)
def netp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#8fb8d8")
    for i in range(23): d.line((w * i / 22, 0, w * i / 22, h), fill="#eef8ff", width=5)
    for i in range(11): d.line((0, h * i / 10, w, h * i / 10), fill="#eef8ff", width=5)
picture("net", tex("st_net", (880, 400), netp), 3.3, 1.5, (GX, 11.7, .75))
YS = 13.2; WC = ["#2f5fd0", "#ffc23a", "#e8453f", "#17a39a", "#ff8a3c", "#7a4fd0"]
for i in range(16): T.box(f"bd{i}", (2.36, .14, .92), (-18 + 2.4 * i, YS - .5, .46), sf("bd" + WC[i % 6][1:], WC[i % 6])); q = _cyl(f"bdc{i}", .26, .02, (-18 + 2.4 * i, YS - .585, .48), sf("bdw", "#fff6e0"), X90) if i % 2 else star(f"bds{i}", "#fff6e0"); (setattr(q, "scale", (.33,) * 3), setattr(q, "location", (-18 + 2.4 * i, YS - .585, .48))) if i % 2 == 0 else None
SKIN = soft("st_skin", "#fbf8f4", shade=(.84, .82, .93), lo=0., hi=1.3); SHC = [soft("st_s" + c[1:], c, shade=(.6, .56, .78), lo=0., hi=1.2) for c in ("#ff5a4f", "#2f7fe0", "#ffc83a", "#2fb87a", "#b45ae0", "#ff8a3c", "#fff3df")]; HRC = [soft("st_h" + c[1:], c, shade=(.6, .56, .78), lo=0., hi=1.2) for c in ("#5a3420", "#2b2430", "#c8752e", "#e2332f", "#ffd23f")]
def crowd(name, y, z, x0, x1, seed, dx=.62):
    """one row of spectators: one mesh"""
    r = random.Random(seed); bm = bmesh.new(); mats = [SKIN, INKT] + SHC + HRC
    def el(c, s, m, sg=10, rg=7, zmin=None):
        b = T.bm_sphere(1, sg, rg); vm = {}
        for v in b.verts: q = V((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2] if zmin is None else max(v.co.z, zmin) * s[2])); vm[v] = bm.verts.new(V(c) + q)
        for f in b.faces: g = bm.faces.new([vm[v] for v in f.verts]); g.material_index = m; g.smooth = True
        b.free()
    x = x0 + (dx / 2 if seed % 2 else 0)
    while x < x1:
        X = x + r.uniform(-.05, .05); h = r.uniform(-.05, .05); el((X, 0, .20 + h), (.17, .13, .26), 2 + r.randrange(len(SHC))); el((X, -.02, .62 + h), (.235, .22, .225), 0, 14, 10)
        if r.random() < .85: el((X, .02, .68 + h), (.250, .235, .235), 2 + len(SHC) + r.randrange(len(HRC)), 14, 8, .10)
        for s in (-1, 1): el((X + s * .075, -.225, .61 + h), (.030, .012, .044), 1, 8, 5)
        el((X, -.215, .50 + h), (.055, .014, .026), 1, 8, 5); x += dx
    o = T.mesh_obj(name, bm, mats, "noline"); _hull(o, .022, taper=0); o.location = (0, y, z); o.visible_shadow = False; return o
WX_ = 9.5 if not TV else 17; ROWS = [crowd(f"cr{i}", YS + .75 * i, .75 + .56 * i, -WX_, WX_, 5 + i) for i in range(9)]
for i in range(10): T.box(f"step{i}", (44, .76, .60), (0, YS + .75 * i + .33, .40 + .56 * i), T.toon("st_step" + str(i % 2), ("#5a6fd8", "#4a5cc4")[i % 2], shadow=SH), c="noline")
T.box("back", (44, .3, 1.2), (0, YS + 7.3, 6.0), T.toon("st_back", "#ff7a4a", shadow=SH)); T.box("backt", (44, .4, .18), (0, YS + 7.28, 6.68), sf("rail", "#fff3df"))
FL = []
for i in range(12):
    x = -11 + 2 * i; rod(f"fp{i}", V((x, YS + 7.3, 6.5)), V((x, YS + 7.3, 8.6)), .05, sf("pole", "#fff3df")); c = WC[(i * 2 + 1) % 6]; bm = bmesh.new(); G = [[bm.verts.new((.18 * k, 0, z * (1 - .10 * k))) for z in (-.42, .42)] for k in range(8)]; [bm.faces.new((a[0], b[0], b[1], a[1])) for a, b in zip(G, G[1:])]
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.03); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"fl{i}", bm, sf("bd" + c[1:], c), "noline"); _hull(o, .03, taper=0); o.location = (x + .02, YS + 7.3, 8.1); o["r"] = [q for v in o.data.vertices for q in v.co]; FL.append(o)
for s in (-1, 1):
    x = s * 6.2; T.box(f"ma{s}", (.34, .34, 9), (x, YS + 9.5, 5), sf("mast", "#c6cce4")); T.box(f"mh{s}", (2.6, .3, 1.7), (x, YS + 9.3, 9.9), sf("masth", "#3a4070"))
    for i in range(4):
        for j in range(2): _hull(_cyl(f"mb{s}{i}{j}", .24, .14, (x - .93 + .62 * i, YS + 9.10, 9.52 + .76 * j), T.flat("pc_glow", "#fff2a8", 1.4), X90), .03, taper=0)
for i, (x, y, z, s) in enumerate(((-7, 34, 13.5, 1.5), (5.5, 36, 15.5, 1.8), (.5, 38, 11.4, 1.2), (-15, 36, 15, 1.7), (14, 34, 12.5, 1.5))): cloud(f"cl{i}", x, y, z, s, 3 + i)
finish_uv()
# ---------------- cast and props
def flags(f): 
    for i, o in enumerate(FL): o.rotation_euler = (0, 0, .25 * math.sin(f * .16 + i * 1.7)); o.scale = (1, 1, 1 + .06 * math.sin(f * .3 + i))
def cheer(f, k=1.):
    for i, o in enumerate(ROWS): o.location.z = .75 + .56 * i + k * .11 * abs(math.sin(f * .17 + i * 1.9)); o.location.x = .05 * math.sin(f * .09 + i)
def run_legs(ph, st=.44, lift=.15): return [tuple(q) for q in walk_feet(ph, st, lift)]
def runner(a, f, x, y, yaw, d, ex="grin", st=.42, **k):
    """running: d = way gone, feet planted while on the ground"""
    ph = d / (2 * st); s = .16 * math.sin(ph * math.tau); a.at(x, y, yaw); k.setdefault("armL", (.21, s - .05, .66)); k.setdefault("armR", (-.21, -s - .05, .66)); a.pose(f, ex, legs=[(q[0] / .075 * .085, q[1], q[2]) for q in run_legs(ph, st)], bob=.035 * abs(math.sin(ph * math.tau)), lean=k.pop("lean", .14), **k)
if not PAR:
    BL = ball("bl", .14 if CLIP != "c" else .17, seam=.042); R1, R2, B1, B2, KP = redp("ra", "#7a3f22", 3), redp("rb", "#2b2430", 8, moustache=True), bluep("ba", "#d98a3a", 5), bluep("bb", "#5a3420", 9), Act(Char("kp", shirt="#ffd23f", hair="#c8552a"), 12); SHB = shade("shb", .15, .11, (0, 0, .012)); CAST = [R1, R2, B1, B2, KP]
CAM0, CAM1 = V((.02, -4.35, 1.12)), V((-.10, -4.05, 1.02)); LK0, LK1 = V((0, 2.6, 1.42)), V((.02, 2.6, 1.50)); FOV = 46
def camu(f): u = clamp(f / 66); return CAM0.lerp(CAM1, u), LK0.lerp(LK1, u)
def front(f, d): c, l = camu(f); return c + (l - c).normalized() * d
KICK = 36
def put(b, p, q): b.location = p; b.rotation_quaternion = q; h = max(0, p.z - b["R"]); SHB.location = (p.x + .3 * h, p.y + .3 * h, .012); k = 1 / (1 + .5 * h); SHB.scale = (b["R"] * 1.05 * k, b["R"] * .85 * k, 1)
def stand(a, f, x, y, yaw, ex, **k): a.at(x, y, yaw); a.pose(f, ex, **k)
def keeper(f, w): stand(KP, f, GX + .5 * math.sin(f * .07), 10.6, 6 * w, "pt_huh", armL=(.36, -.05, .80 + .06 * w), armR=(-.36, -.05, .80 - .06 * w), bob=.03 * abs(math.sin(f * .3)))
def opening(f):
    """0-66: the ball hangs before the lens, drops to the striker, comes back, stops spinning and swallows the picture"""
    R = .14; w = math.sin(f * .33); G1, G2, G3 = V((-.10, -.55, R)), V((.0, .55, R)), V((.12, 1.22, R)); ST = V((.10, 1.52)); DN, B2_ = 17, 27
    if f <= DN: u = f / DN; p = front(f, .95).lerp(G1, u); a = front(0, .95); z = a.z + .010 * f - (a.z - R + .010 * DN) * u * u; p = V((lerp(a.x, G1.x, u), lerp(a.y, G1.y, u ** 1.2), z)); q = spinq((1, 0, 0), -.9 * (u * DN / 10) ** 1.5 * .55)
    else:
        qd = spinq((1, 0, 0), -.9 * (DN / 10) ** 1.5 * .55)
        if f <= B2_: u = (f - DN) / (B2_ - DN); p = arc(G1, G2, .20, u); q = spinq((1, 0, 0), -(f - DN) * .55, qd)
        elif f <= KICK: u = (f - B2_) / (KICK - B2_); qd = spinq((1, 0, 0), -(B2_ - DN) * .55, qd); fn = lambda t: G2.lerp(G3, eo((t - B2_) / (KICK - B2_), 1.6)); p = fn(f); q = rollq(fn, f, B2_, R, qd)
        else:
            u = (f - KICK) / 17; e = front(53, .95); u1 = min(1, u); z0 = G3.lerp(e, eo(u1, 1.5)); z0.z += .55 * 4 * u1 * (1 - u1) * .6; p = z0; left = 1 - eo(min(1, (f - KICK) / 20), 1.8); q = spinq((1, .15, 0), -left * 9.4)
            if f > 53: v = clamp((f - 53) / 13); d = lerp(.95, .193, ss(clamp((f - 56) / 10)) if f < 66 else 1); p = front(f, d); p.z += .012 * math.sin((f - 53) * .6) * (1 - v)
    if f == 0: q = Quaternion()
    put(BL, p, q); run_ = ss((KICK - f) / 6) if f < KICK else 0
    # the striker runs up, kicks, watches it go
    dr = lerp(2.3, 0, clamp(f / (KICK - 2))); ys = ST.y + .02 + dr; sw = bump(f, KICK - 5, 5) * -.9 + bump(f, KICK + 2, 6) * 1.0
    if f < KICK - 7: runner(R1, f, ST.x + .14, ys, 0, -dr, "grin")
    else:
        d0 = 2.3 * (1 - (KICK - 7) / (KICK - 2)); ys = ST.y + .02 + lerp(d0, 0, ss((f - KICK + 7) / 6)); ft = (-.09, -.46 * max(0, sw) + .34 * max(0, -sw), .26 * abs(sw)); ex = "ck_strain" if f < KICK + 4 else "pt_ooh" if f < 57 else "bs_gape"; up = ss((f - KICK - 4) / 8); stand(R1, f, ST.x + .14, ys, 0, ex, legs=((.085, 0, 0), ft), lean=.10 * bump(f, KICK, 9), armL=(lerp(.28, .40, up), -.10, lerp(.78, 1.27 + .03 * w, up)), armR=(-lerp(.28, .40, up), .02, lerp(.60, 1.27 - .03 * w, up)), bob=.10 * abs(math.sin((f - KICK - 8) * .33)) * (f > KICK + 8))
    x2 = -.95; d2 = min(2.6, f * .062); runner(B1, f, x2 + .10 * math.sin(f * .05), 4.3 - d2, 8, d2, "ck_strain" if f < KICK + 3 else "pt_scream") if d2 < 2.6 else stand(B1, f, x2 + .10 * math.sin(f * .05), 1.7, 8, "pt_scream", armL=(.40, -.05, 1.27), armR=(-.40, -.05, 1.27), head_tilt=.05 * w)
    d3 = min(1.9, f * .05); runner(R2, f, 1.35, 5.1 - d3, -14, d3, "laugh", armL=(.40, -.05, 1.27 + .04 * w), armR=(-.40, -.05, 1.27 - .04 * w)) if d3 < 1.9 else stand(R2, f, 1.35, 3.2, -14, "laugh", armL=(.40, -.05, 1.27 + .04 * w), armR=(-.40, -.05, 1.27 - .04 * w), bob=.08 * abs(w))
    stand(B2, f, -2.4, 6.4, 30, "pt_huh", armL=(.25, -.1, .7)); keeper(f, w); cheer(f); flags(f)
    c0, l0 = camu(0); c1, l1 = camu(66); fo = lambda: BL.location if 41 < f or f < 9 else V((0, lerp(BL.location.y, 1.5, .5), 1)); cams(f, [(0, 0, 66, c0, l0, FOV, c1, l1, FOV, 0, 7, fo, 0.)])
# ---- the television's own pictures
def clip_a(f):
    """67-121: the ball leaves the lens and the game goes on"""
    t = f - 67; w = math.sin(f * .33); R = .14; c = V((0, -3.2, .95)); l = V((0, 2.6, 1.02)); u_ = (l - c).normalized(); A_ = c + u_ * .20; B_ = c + u_ * .80; G1, G2 = V((.05, -.35, R)), V((.35, .75, R))
    if t <= 5: p = A_.lerp(B_, eo(t / 5, 1.6)); q = Quaternion()
    elif t <= 19: u = (t - 5) / 14; p = B_.lerp(G1, u); p.z = B_.z + (R - B_.z) * u * u + .10 * 4 * u * (1 - u); q = spinq((1, 0, 0), -(t - 5) * .16)
    elif t <= 28: u = (t - 19) / 9; p = arc(G1, G2, .16, u); q = spinq((1, .2, 0), -(t - 19) * .5, spinq((1, 0, 0), -14 * .16))
    else:                                        # two of them pass it to and fro
        q0 = spinq((1, .2, 0), -9 * .5, spinq((1, 0, 0), -14 * .16)); L_ = V((-.62, .55, R)); Rr = V((.55, .85, R)); PTS = [(28, G2), (32, Rr), (46, L_), (60, Rr)]
        def fn(tt): return key(tt, *PTS, e=lambda x: eo(clamp(x), 1.25))
        p = fn(t); q = rollq(fn, t, 28, R, q0)
    put(BL, p, q); k1, k2 = bump(t, 33, 5), bump(t, 47, 5)
    stand(B1, f, .86, 1.05, -42, "grin", legs=((.085, 0, 0), (-.10, -.34 * k1, .16 * k1)), armL=(.28, -.05, .80 + .2 * k1), armR=(-.28, .0, .66), lean=.08 * k1, bob=.02 * abs(w)); stand(R1, f, -.95, .85, 42, "pt_ooh" if t < 40 else "grin", legs=((.10, -.34 * k2, .16 * k2), (-.085, 0, 0)), armL=(.28, .0, .70), armR=(-.28, -.05, .80 + .2 * k2), lean=.08 * k2, bob=.02 * abs(w))
    d = t * .045; runner(R2, f, -2.0 + d * .5, 3.8 - d * .3, 70, d); runner(B2, f, 2.2 - d * .5, 3.4, -70, d + .3); keeper(f, w); cheer(f); flags(f); cams(f, [(67, 0, 121, c, l, 42, c + V((.1, -.1, .05)), l + V((0, 0, -.16)), 42, 0, 9, lambda: BL.location if t > 8 else BL.location - u_ * R, .1)])
def clip_c(f):
    """632-751, a loop of 120 frames: the black and white ball rolls to and fro"""
    t = (f - 632) % LOOPN; R = .17; w = math.sin(t * math.tau / 20); X = 1.12
    def fn(tt):
        tt %= LOOPN; h = LOOPN / 2; k, u = divmod(tt, h); u = clamp((u - 2) / (h - 4)); u = .88 * u + .12 * ss(u); return V((lerp(-X, X, u if k == 0 else 1 - u), .25, R))
    p = fn(t); q = rollq(fn, t, 0, R); put(BL, p, q); k1 = max(bump(t, 3, 6), bump(t - LOOPN, 3, 6)); k2 = bump(t, 63, 6)
    stand(R1, f, -X - .42, .45, 48, "grin", legs=((.10, -.36 * k1, .16 * k1), (-.085, 0, 0)), armL=(.28, .02, .70), armR=(-.28, -.05, .80 + .3 * k1), lean=.10 * k1, bob=.03 * abs(w), nb=True); stand(B1, f, X + .42, .45, -48, "laugh", legs=((.085, 0, 0), (-.10, -.36 * k2, .16 * k2)), armL=(.28, -.05, .80 + .3 * k2), armR=(-.28, .02, .70), lean=.10 * k2, bob=.03 * abs(w), nb=True)
    s_ = .55 * math.sin(t * math.tau / LOOPN); st = lambda a, x, y, ya, e: stand(a, f, x + s_ * .5, y, ya, e, armL=(.40, -.05, 1.24 + .08 * w), armR=(-.40, -.05, 1.24 - .08 * w), bob=.07 * abs(w), nb=True); st(R2, -.45, 2.5, 10, "laugh"); st(B2, .75, 3.0, -10, "pt_ooh"); KP.at(GX, 10.6, 0); KP.pose(f, "smile", nb=True, breathe=False)
    for i, o in enumerate(ROWS): o.location.z = .75 + .56 * i + .11 * abs(math.sin(t * math.tau / 40 + i * 1.9))
    for i, o in enumerate(FL): o.rotation_euler = (0, 0, .25 * math.sin(t * math.tau / 40 + i * 1.7))
    cx = .30 * p.x; cams(f, [(0, 0, 9999, (cx, -4.0, 1.0), (cx, 2.6, .90), 42, (cx, -4.0, 1.0), (cx, 2.6, .90), 42, 0, 9, lambda: V((cx, .25, .5)), 0.)])
# ---- today's balls
if PAR:
    COL = [("swirl", ("#ffffff", "#ff3f5f", "#2f6fe0")), ("waves", ("#ffd23f", "#12a8a0", "#ff6a3d")), ("dots", ("#ff6fae", "#ffffff", "#ffd23f")), ("stars", ("#2f4fd0", "#ffd23f", "#ffffff")), ("zigzag", ("#ffffff", "#22b36a", "#ff9a2e")), ("petals", ("#8a4fe0", "#ffd23f", "#5fe0ff")), ("swirl", ("#ff8a2e", "#ffffff", "#e2332f")), ("dots", ("#3fd0c0", "#2f4fd0", "#ffffff")), ("waves", ("#ff4f8a", "#ffe04a", "#8a4fe0")), ("stars", ("#22b36a", "#ffffff", "#ffe04a")), ("petals", ("#ffffff", "#ff4f5f", "#2fa0ff")), ("zigzag", ("#5fc8ff", "#ffffff", "#ff4f8a")), ("swirl", ("#ffe04a", "#22b36a", "#ffffff")), ("dots", ("#e2332f", "#ffe04a", "#ffffff"))]
    # (row y, radius, x at frame 1100, speed per frame)
    LAY = [(-.95, .20), (1.62, .27), (2.62, .28), (3.75, .30)]; MB = []; IDX = 0
    for r_, (y, R) in enumerate(LAY):
        n = (5, 7, 8, 9)[r_]; gap = (.74, .92, .98, 1.10)[r_]
        for i in range(n):
            if r_ == 1 and i == 3: continue
            k, c = COL[(IDX * 5 + r_) % len(COL)]; IDX += 1; b = mod_ball(f"mb{r_}{i}", R, k, c); MB.append((b, R, y, (i - (n - 1) / 2) * gap, (1, -1)[r_ % 2] * (.022, .026, .022, .020)[r_], r_ * 3 + i))
    BIG = mod_ball("big", .46, "swirl", ("#fff6e0", "#ff5a2e", "#22b3d0")); KD = kidnow(); CF = CK_conf = []
    for i in range(70): c = ("#ff4f5f", "#ffd23f", "#2fa0ff", "#3fd06a", "#c05ae8", "#ffffff")[i % 6]; o = box(f"cf{i}", .075, .010, .050, (0, 0, 0), T.flat("cf" + c[1:], c)); _hull(o, .006, taper=0); o.visible_shadow = False; CF.append(o)
    SHP = [shade(f"sp{i}", R * 1.0, R * .8, (0, 0, .012 + .0002 * i)) for i, (b, R, *_) in enumerate(MB)]
def parade(f):
    t = f - 1063; w = math.sin(f * .33); go = lambda x: x
    for (b, R, y, x, v, s), sh in zip(MB, SHP):
        fn = lambda tt: V((x + v * (tt - 1104), y, R)); hp = .16 * abs(math.sin((f + s * 7) * .115)) ** 1.5 if y < 0 and False else 0; p = fn(f); b.location = p + V((0, 0, hp)); b.rotation_quaternion = rollq(fn, f, 1063, R, Euler((s * 1.1, s * .7, s)).to_quaternion(), 1.0); sh.location.x, sh.location.y = p.x + .04, p.y + .03
    # a child runs on top of the biggest one: the ball rolls to the right under backward steps
    R = .46; fx = lambda tt: V((.010 * (tt - 1100), .40, R)); p = fx(f); BIG.location = p; BIG.rotation_quaternion = rollq(fx, f, 1063, R, Euler((.4, .3, .2)).to_quaternion(), 1.0); d = .010 * t; yaw = -38; ph = -d / (.18 * 2) * 1.6; st = []
    for i, sx in enumerate((1, -1)):
        q = walk_feet(ph, .18, .075)[i]; a = V((sx * .07, q[1], 0)); r_ = a.length; st.append((a.x, a.y, R * (math.cos(min(1.2, r_ / R)) - 1) + q[2]))
    KD.at(p.x, p.y, yaw, 2 * R + .004); KD.pose(f, "dl_joy" if f < 1108 else "laugh", legs=st, armL=(.36, -.04, .86 + .16 * w), armR=(-.36, -.04, .86 - .16 * w), head_tilt=.10 * w, lean=.05 + .04 * math.sin(f * .21), bob=.012 * abs(w), nb=True)
    for i, o in enumerate(CF):
        r = random.Random(i); x0, y0 = r.uniform(-2.0, 2.0), r.uniform(-1.6, 4.0); y0 = y0 if abs(x0 - .1) > .65 or y0 > 1.4 else y0 + 2.6; s = r.uniform(.022, .034); z = 3.6 - s * (f - 1090 - r.uniform(-8, 44)); o.location = (x0 + .12 * math.sin(f * .08 + i), y0, max(.03, z)); o.rotation_euler = (f * .13 + i, f * .09 + i * 2, i) if z > .03 else (.0, 0, i); show(o, 1 if z < 3.55 and f > 1092 else 0)
    cheer(f); flags(f); cams(f, [(1063, 0, 1139, (-.95, -3.35, .55), (.05, 1.1, .92), 47, (.45, -4.35, 2.05), (.08, 1.4, 1.02), 47, 1.0, 7, lambda: V((p.x, .1, 1)), .12)])
KICKS += [(KICK, .5)] if not TV and not PAR else []
anim = parade if PAR else clip_a if CLIP == "a" else clip_c if CLIP == "c" else opening
if __name__ == "__main__": tv_render(anim, CLIP) if TV else run2(anim)
