# The museum hall with the giant coin. 0-129 "Why do coins have tiny ridges? For grip? Nope. They're there to stop thieves."   952-1085 "But the ridges stayed. All 119 of them. Go on, count them. I'll wait."
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl
TOT = 1086; GRIP = 54; SLIP = 78; TOUCH = 109; YANK = 118
# ---------------- set
YB = 2.3; WL = T.toon("mu_wall", "#ffffff", tex=P.planks("mu_wallp", "#1fa07c", "#15755f", 4, knots=False, nails=False, grain=.15, size=512), shadow=SH); DADO = T.toon("mu_dado", "#7a2f52", shadow=SH); CREAM = T.toon("mu_cream", "#fff2d6", shadow=(.80, .74, .86))
def chk(d, S): n = 4; q = S[0] / n; [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill=("#fbf0d8", "#8fb4c8")[(i + j) % 2]) for i in range(n) for j in range(n)]
f_ = T.box("floor", (16, 8, .1), (0, -1.6, -.05), T.toon("mu_floor", "#ffffff", tex=tex("mu_chk", (1024, 1024), chk), shadow=SH)); T.uv_box(f_, 2.6)
w_ = T.box("bwall", (16, .15, 8), (0, YB + .08, 4), WL); T.uv_box(w_, 1.6); T.box("dado", (16, .06, .85), (0, YB, .425), DADO); T.box("dadog", (16, .10, .09), (0, YB - .03, .87), GOLDW); T.box("corn", (16, .30, .26), (0, YB - .10, 3.75), CREAM); T.box("corng", (16, .34, .07), (0, YB - .12, 3.60), GOLDW)
for i, x in enumerate((-2.75, -1.25, 1.25, 2.75)): T.cyl(f"col{i}", .19, 3.3, (x, YB - .22, 1.9), CREAM, seg=28); T.box(f"colb{i}", (.52, .52, .30), (x, YB - .22, .15), GOLDW); T.box(f"colt{i}", (.52, .52, .18), (x, YB - .22, 3.45), GOLDW)
# a tall window with sky and clouds behind the coin
def sky(d, S):
    w, h = S
    for i in range(64): q = i / 63; d.rectangle((0, h * i / 64, w, h * (i + 1) / 64 + 1), fill=tuple(int(lerp(a, b, q)) for a, b in zip((38, 104, 196), (112, 172, 222))))
    for cx, cy, r in ((.25, .30, .10), (.36, .27, .13), (.48, .31, .10), (.62, .62, .11), (.74, .58, .14), (.87, .63, .10)): d.ellipse((w * (cx - r), h * cy - w * r, w * (cx + r), h * cy + w * r * .6), fill="#c9dcf0")
picture("win", tex("mu_sky", (600, 900), sky), 1.30, 1.95, (0, YB - .03, 2.10), c=W, d=.03)
def lattice(name, vs, hs, y0, y1, m):
    """window frame as ONE welded solid (bars that share a surface made the ink lines flip from frame to frame); vs / hs = (from, to) of each bar"""
    X = sorted({q for b in vs for q in b}); Z = sorted({q for b in hs for q in b}); n, k = len(X) - 1, len(Z) - 1; bm = bmesh.new(); G = {}
    v = lambda i, j, y: G.setdefault((i, j, y), None) or G.__setitem__((i, j, y), bm.verts.new((X[i], (y0, y1)[y], Z[j]))) or G[(i, j, y)]
    on = lambda i, j: 0 <= i < n and 0 <= j < k and (any(a <= X[i] and X[i + 1] <= b for a, b in vs) or any(a <= Z[j] and Z[j + 1] <= b for a, b in hs))
    for i in range(n):
        for j in range(k):
            if not on(i, j): continue
            bm.faces.new((v(i, j, 0), v(i + 1, j, 0), v(i + 1, j + 1, 0), v(i, j + 1, 0))); bm.faces.new((v(i, j, 1), v(i, j + 1, 1), v(i + 1, j + 1, 1), v(i + 1, j, 1)))
            for a, b, o in (((i, j), (i + 1, j), (i, j - 1)), ((i + 1, j), (i + 1, j + 1), (i + 1, j)), ((i + 1, j + 1), (i, j + 1), (i, j + 1)), ((i, j + 1), (i, j), (i - 1, j))):
                if not on(*o): bm.faces.new((v(*a, 0), v(*a, 1), v(*b, 1), v(*b, 0)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return T.mesh_obj(name, bm, m, smooth=False)
lattice("wframe", ((-.745, -.655), (-.025, .025), (.655, .745)), ((1.035, 1.125), (1.725, 1.775), (2.395, 2.445), (3.075, 3.165)), YB - .18, YB - .01, CREAM)
T.box("wsill", (1.7, .22, .09), (0, YB - .10, 1.02), GOLDW)
def coinpic(d, S, bg, c, k):
    w, h = S; d.rectangle((0, 0, w, h), fill=bg); r = w * .33; x, y = w / 2, h / 2; d.ellipse((x - r, y - r, x + r, y + r), fill=c, outline="#2a2240", width=11); q = r * .72; d.ellipse((x - q, y - q, x + q, y + q), outline="#2a2240", width=5)
    if k == 0: d.polygon([(x + r * .5 * (1 if i % 2 == 0 else .45) * math.sin(math.pi * i / 5), y - r * .5 * (1 if i % 2 == 0 else .45) * math.cos(math.pi * i / 5)) for i in range(10)], fill="#fff6d8", outline="#2a2240")
    elif k == 1: d.ellipse((x - q * .5, y - q * .35, x + q * .3, y + q * .35), fill="#fff6d8", outline="#2a2240", width=5); d.polygon([(x + q * .25, y), (x + q * .65, y - q * .3), (x + q * .65, y + q * .3)], fill="#fff6d8", outline="#2a2240"); d.ellipse((x - q * .32, y - q * .12, x - q * .2, y), fill="#2a2240")
    else: d.polygon([(x - q * .6, y + q * .4), (x - q * .7, y - q * .35), (x - q * .3, y), (x, y - q * .55), (x + q * .3, y), (x + q * .7, y - q * .35), (x + q * .6, y + q * .4)], fill="#fff6d8", outline="#2a2240")
for i, (x, z, bg, c, k) in enumerate(((-2.0, 1.75, "#f2b04a", "#dfe5f0", 0), (2.0, 1.75, "#5a78d8", "#ea8a4c", 1), (-3.5, 1.75, "#d85a6a", "#ffc23a", 2), (3.5, 1.75, "#f2b04a", "#dfe5f0", 2))): T.box(f"pf{i}", (.86, .06, .98), (x, YB - .02, z), GOLDW); picture(f"po{i}", tex(f"mu_po{i}", (500, 580), lambda d, S, bg=bg, c=c, k=k: coinpic(d, S, bg, c, k)), .72, .84, (x, YB - .06, z), c=W, d=.02)
# glass cases with small treasures, and red velvet ropes
for i, x in enumerate((-1.75, 1.95)):
    box(f"cs{i}", .84, .50, .80, (x, 1.25, .40), DADO, .02, c=W); box(f"cst{i}", .92, .58, .06, (x, 1.25, .83), GOLDW, .01, c=W); box(f"csc{i}", .62, .36, .05, (x, 1.25, .88), T.toon("mu_cush", "#d8323a", shadow=SH), .02, c=W)
    g = box(f"csg{i}", .80, .46, .50, (x, 1.25, 1.11), T.flat("mu_glass", "#d8f4ff", 1.0, .16)); g.visible_shadow = False
    for s in (-1, 1):
        for q in (-1, 1): rod(f"csp{i}{s}{q}", V((x + s * .40, 1.25 + q * .23, .86)), V((x + s * .40, 1.25 + q * .23, 1.36)), .012, GOLDW)
    box(f"csl{i}", .86, .52, .03, (x, 1.25, 1.37), GOLDW, .005, c=W)
MINI = [Coin(f"mini{i}", .115, .022, ("mouse", "king")[i % 2], ("copper", "silver")[i % 2], n=40, ol=.007) for i in range(4)]
for i, c in enumerate(MINI): c.put((-1.75 + .15 * (1 if i % 2 else -1) + 3.7 * (i // 2), 1.18, 1.03), 0, 0, -8)
ST_ = [(-1.30, .62), (-.45, 1.05), (.95, 1.05), (1.75, .62)]
for i, (x, y) in enumerate(ST_): lathe(f"sn{i}", [(0, 0), (.13, 0), (.13, .03), (.03, .06), (.024, .78), (.055, .80), (.055, .84), (.03, .88), (0, .89)], GOLDW, W, 24).location = (x, y, 0)
VEL = T.toon("mu_velvet", "#e0303a", shadow=SH)
for i, (a, b) in enumerate(zip(ST_, ST_[1:])):
    P_ = [V((lerp(a[0], b[0], j / 12), lerp(a[1], b[1], j / 12), .80 - .26 * math.sin(math.pi * j / 12))) for j in range(13)]
    for j, (p, q) in enumerate(zip(P_, P_[1:])): rod(f"vr{i}{j}", p, q, .030, VEL, c="noline")
# plinth with a turntable
CX, CY = .30, 0.; PH = .30; R = .66
o = lathe("plinth", [(0, 0), (.66, 0), (.66, .06), (.60, .08), (.60, .20), (.64, .22), (.64, .25), (0, .25)], sf("mu_pl", "#f6e6c6"), "noline", 64); o.location = (CX, CY, 0); _hull(o, .010, taper=0); o = lathe("plinthg", [(.665, .015), (.672, .015), (.672, .050), (.665, .050)], GLD, "noline", 64); o.location = (CX, CY, 0)
finish_uv(); sc.view_settings.exposure = .06
# ---------------- cast and props
TT = _em("tt"); TT.location = (CX, CY, .25); A(TT, _cyl("ttd", .50, .045, (0, 0, .02), GLD), .008); [A(TT, _cyl(f"tts{i}", .028, .012, (.42 * math.cos(math.tau * i / 12), .42 * math.sin(math.tau * i / 12), .045), RED), .004) for i in range(12)]
for s in (-1, 1): w = prism(f"ttw{s}", [(s * .10, .035), (s * .30, .035), (s * .27, .125), (s * .20, .07)], .12, .24, GLD, TT, .008)
CO = Coin("coin", R, .125, "cat", stripe=True, ol=.013); CZ = PH - .005 + R
K = kid(); TH = thief(); FT = filetool("ft"); FT.scale = (.9,) * 3; SV = Rig("sv", 10); ST = stars(7)
Q = qmark(); Q.data.materials[0] = soft("qm2", "#ffd021", shade=(.96, .66, .40), lo=0., hi=.9); _hull(Q, .020, taper=0.); Q.visible_shadow = False
def plaque(d, S): d.rectangle((0, 0, *S), fill="#fff3cf"); word(d, S, "119", "#3a2a5a", .86, .10)
picture("plq", tex("mu_plq", (420, 190), plaque), .30, .115, (CX - .20, CY - .635, .14)); q = box("plqf", .33, .012, .145, (CX - .20, CY - .628, .14), GLD); _hull(q, .006, taper=0)
for n in ("plq", "plqf"): bpy.data.objects[n].rotation_euler = (0, 0, -.31)
# magnifier on a stand: the lens shows the ridges very large
MG = _em("mg"); LR = .185; LX, LY, LZ = -.13, -.98, .80; MG.location = (LX, LY, 0); A(MG, _cyl("mgb", .13, .035, (0, 0, .018), GLD), .008); A(MG, rod("mgp", V((0, 0, .02)), V((0, 0, LZ - LR)), .018, GLD, c="noline"), .007); A(MG, torus("mgr", LR, .024, (0, 0, LZ), (math.pi / 2, 0, 0), RED, c="noline", seg=48, rs=10), .009)
def lens(d, S):
    w, h = S; n = 4; q = w / n
    for i in range(n):
        x = i * q; d.rectangle((x, 0, x + q * .60, h), fill="#e6ebf5"); d.rectangle((x + q * .06, 0, x + q * .20, h), fill="#ffffff"); d.rectangle((x + q * .60, 0, x + q * .72, h), fill="#9aa5c2"); d.rectangle((x + q * .72, 0, x + q * .92, h), fill="#5f6886"); d.rectangle((x + q * .92, 0, x + q, h), fill="#b4bdd4")
        d.rectangle((x, h * .37, x + q * .60, h * .63), fill="#ee9152"); d.rectangle((x + q * .06, h * .37, x + q * .20, h * .63), fill="#ffc08a"); d.rectangle((x + q * .60, h * .37, x + q * .72, h * .63), fill="#b05f3c"); d.rectangle((x + q * .72, h * .37, x + q * .92, h * .63), fill="#7e3a30"); d.rectangle((x + q * .92, h * .37, x + q, h * .63), fill="#c87446")
        for e in (0, .60, .92): d.line((x + q * e, 0, x + q * e, h), fill="#241726", width=5)
bm = bmesh.new(); vs = [bm.verts.new((LR * math.cos(math.tau * i / 40), 0, LR * math.sin(math.tau * i / 40))) for i in range(40)]; uvl = bm.loops.layers.uv.new(); fc = bm.faces.new(vs); LN = T.mesh_obj("lens", bm, emit_tex("mu_lens", tex("mu_lens", (512, 512), lens)), "noline", smooth=False); LN.parent = MG; LN.location = (0, 0, LZ); LN.visible_shadow = False
for i, (a, b) in enumerate((((-.60, .15), (-.10, .68)), ((-.40, .02), (.10, .52)))): q = rod(f"lns{i}", V((a[0] * LR, -.012, LZ + a[1] * LR)), V((b[0] * LR, -.012, LZ + b[1] * LR)), .012 - .005 * i, T.flat("cn_shine", "#ffffff", 1., .75), c="noline"); q.parent = MG; q.visible_shadow = False
def lens_uv(u0):
    L = LN.data.uv_layers.active.data
    for lp, (l, v) in zip(L, enumerate(LN.data.vertices)): lp.uv = (.5 + .42 * v.co.x / LR + u0, .5 + .42 * v.co.z / LR)
ROPE = T.mesh_obj("rope", T.bm_cyl(1, 1, 12), sf("rope", "#d9a45a"), "noline"); ROPO = T.mesh_obj("ropeo", T.bm_cyl(1, 1, 12), INKT, "noline")
[p.flip() for p in ROPO.data.polygons]; ROPO.data.materials[0] = bpy.data.materials["char_outline"]; ROPO.visible_shadow = False
def hang(f, x, y, z, yaw, ex, hl, hr, sway=0, **k):
    """thief upside down on the rope: z = height of his feet; hands are world points"""
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(sway, 4, "Y") @ Matrix.Rotation(D2(yaw), 4, "Z") @ Matrix.Rotation(math.pi, 4, "Y"); I = M.inverted(); q = lambda p: tuple(I @ V(p))
    TH.at(x, y, 0, z); TH.pose(f, ex, armL=q(hl), armR=q(hr), legs=((.030, 0, .0), (-.030, 0, .0)), breathe=False, **k); TH.ch.root.rotation_euler = M.to_euler(); bpy.context.view_layer.update(); a = M @ V((0, 0, .10)); b = V((x, y, 6.5)); T.stick(ROPE, a, b, .020); T.stick(ROPO, a, b, .029)
def yaw(f):
    """turntable: one smooth course that also closes the loop (f runs from -134 to 129)"""
    return key(f, (-134, 84.), (-100, 80.), (-52, 62.), (-6, 54.), (30, 48.), (SLIP - 1, 40.), (SLIP + 22, -48.), (YANK - 2, -44.), (129, 0.), e=lambda u: max(0, min(1, u)) * .35 + .65 * ss(u))
def hop(f, a, b, h): u = (f - a) / (b - a); return h * math.sin(math.pi * u) if 0 < u < 1 else 0
def anim(f):
    g = f - TOT if f > 600 else f; [show(o, 0) for o in [*ST, FT, ROPE, ROPO]]; SV.reset(); TH.hide(); w = math.sin(g * .33); wob = 2.2 * math.sin((g - TOUCH) * 2.4) * (TOUCH <= g < YANK); y = yaw(g)
    CO.put((CX, CY, CZ), y + wob * .25, .0); TT.rotation_euler = (0, 0, D2(y + wob * .25)); lens_uv(-(y - 52) * .035)
    e = 1 + .12 * math.exp(-max(g, 0) / 5) * math.cos(g * .75) + .08 * bump(g, 35, 7); qk = (1 - ss((g - 46) / 6)) if g >= 0 else ss((g + 7) / 7); Q.location = (-.44 + .012 * math.sin(g * .11), -.42, 1.475 + .012 * math.sin(g * .17)); Q.scale = (.98 * (2 - e) ** .5 * qk, qk, .98 * e * qk); Q.rotation_euler = (0, .10 * math.sin(g * .16 + .6), 0)
    KX, KY = -.46, -.42; KX -= .80 * (1 - ss((f - 948) / 21)) if g < -100 else 0; TIP = lambda a: CO.rim(180 + a, .0, .012)
    if g < 0:                            # ---- "But the ridges stayed ... I'll wait."
        up = ss((g + 116) / 6) * (1 - ss((g + 98) / 8)); cnt = ss((g + 48) / 8) * (1 - ss((g + 16) / 9)); al = ss((g + 98) / 8) * (1 - ss((g + 50) / 8))
        fin = TIP(-18 + 9 * math.sin(max(0, g + 41) * .16)) + V((-.02, -.02, .012 * abs(math.sin(g * .8)))); rest = V((KX + .24, KY - .30, .78)); pat = TIP(-12) + V((-.03 + .05 * abs(math.sin((g + 116) * .42)), -.02, .0)); hl = rest.lerp(pat, up).lerp(V((KX + .30, KY - .20, 1.16 + .03 * w)), al).lerp(fin, cnt)
        hr = V((KX - .16, KY - .10, .62)).lerp(V((KX - .24, KY - .16, 1.14 - .03 * w)), al).lerp(V((KX - .02, KY - .28, .66)), cnt); ex = "happy" if g < -102 else "dl_joy" if g < -52 else ("bs_huh" if g < -34 else ("smile" if (g // 5) % 2 else "pt_ooh") if g < -18 else "pt_huh")
        if f < 969: walk(K, f, KX, KY, lerp(76, 58, ss((f - 960) / 9)), 5 + KX, 1 - ss((f - 961) / 8), expr=ex, armR=(-.17, .10 * w, .53), armL=(.17, -.10 * w, .53))
        else: K.at(KX, KY, 58, hop(g, -99, -89, .06) + hop(g, -84, -74, .05)); K.pose(g, ex, armL=hl, armR=hr, nb=g > -110, head_tilt=.05 * w + .06 * cnt, lean=.05 + .05 * cnt, head_nod=.05 * cnt * math.sin(g * .8))
        zt = key(g, (-108, 4.6), (-86, 2.42), (-36, 2.42), (-20, 4.9)); sw = .05 * math.sin(g * .10) * (1 - ss((g + 34) / 6))
        if zt < 4.5:
            X, Y = .92, .06; hx = X - math.sin(sw) * 1.2; p = CO.rim(24 + 10 * math.sin(g * .12), -.05, .014); dz = g > -44
            hang(f, X, Y, zt, 24, "gr_awe" if g < -56 else "bs_huh" if not dz else "ck_dizzy" if g < -34 else "pt_scream", V((hx + .20, Y - .18, zt - 1.30 + .02 * w)), p if -84 < g < -36 else V((hx - .22, Y - .20, zt - 1.24)), sw, head_tilt=.08 * math.sin(g * .22) * dz)
        burst(ST, g, -100, (CX, -.1, 1.0), .70, .95, .085, 18)
        fk = lambda: V((CX - .3, -.45, .95)); cams(f, [(952, 0, 986, (-.52, -2.05, 1.10), (.02, -.35, .98), 40, (-.10, -4.35, 1.40), (.14, 0, 1.06), 46, -1.0, 5, fk, .7), (978, 26, 1046, (.20, -4.75, 1.35), (.20, 0, 1.14), 46, (-.35, -4.55, 1.35), (.18, 0, 1.12), 46, 1.2, 5, fk, .1), (1034, 30, TOT, (-.36, -4.62, 1.33), (.12, 0, 1.08), 45, (-.10, -4.12, 1.30), (.0, 0, 1.10), 45, -1.0, 5, fk, .1)]); return
    # ---- "Why do coins have tiny ridges?"  "For grip?"  "Nope."  "They're there to stop thieves."
    if g < GRIP + 24:
        pt = ss((g - 14) / 8) * (1 - ss((g - 44) / 6)); gr = ss((g - 48) / 6); fin = TIP(-18 + 14 * math.sin(max(0, g - 22) * .20)) + V((-.02, -.02, .0)); pull = gr * ss((g - GRIP) / 5); jt = .010 * math.sin(g * 2.3) * pull
        hl = V((KX + .24, KY - .30, .78)).lerp(fin, pt).lerp(TIP(-24), gr); hr = V((KX - .16, KY - .10, .62)).lerp(TIP(16) + V((-.01, -.02, 0)), gr); bx = -.10 * pull + jt
        K.at(KX + bx, KY, 58); K.pose(g, "pt_huh" if g < 38 else "smile" if g < 50 else "ck_strain", armL=hl, armR=hr, nb=True, head_tilt=.05 * w * (1 - gr) + .04 * math.sin(g * 1.9) * pull, lean=.07 - .30 * pull, head_nod=.10 * (1 - gr) + .03 * math.sin(g * .5), legs=((.085, -.20 * pull, .0), (-.085, .05 * pull, .0)))
    else:
        n = g - SLIP; u = min(1, n / 9); gu = ss((g - 96) / 9); b = .05 * math.exp(-max(0, n - 9) / 3) * abs(math.sin((n - 9) * .7)) if n > 9 else 0; z = (-.43 * ss(u) + .16 * math.sin(math.pi * u) + b) * (1 - gu) + hop(g, 104, 113, .07); x = lerp(KX - .10, KX - .16, u); fl = math.sin(math.pi * u); lg = lerp(1, 0, gu) * ss(u * 1.6)
        pnt = ss((g - 101) / 6); laf = g >= YANK - 3; K.at(x, KY - .04, lerp(58, 40, u), z); p1 = V((x + .22, KY - .16, .52 + z + .30)).lerp(V((x + .36, KY - .14, 1.10 + z + .02 * w)), pnt); p2 = V((x - .22, KY - .10, .52 + z + .30)).lerp(V((x - .20, KY - .10, .66 + z)), pnt)
        K.pose(g, "pt_scream" if n < 10 else "bs_huh" if g < 101 else "pt_scream" if not laf else "laugh", nb=True, breathe=False, armL=p1.lerp(V((x + .32, KY - .1, 1.15 + z)), fl), armR=p2.lerp(V((x - .32, KY - .1, 1.12 + z)), fl), legs=tuple(tuple(V((c * .085, 0, 0)).lerp(V((c * .13, -.50, .455)), lg)) for c in (1, -1)), lean=-.10 * (1 - gu) - .25 * fl, squash=1 - .12 * math.exp(-max(0, n - 9) / 2.5) * (n >= 9), head_yaw=.35 * ss((g - 92) / 6) * (1 - pnt))
    if g > 84:
        zt = key(g, (85, 4.8), (102, 2.40), (YANK, 2.40), (YANK + 9, 4.8)); X, Y = .92, -.42; bz = TOUCH <= g < YANK; jx = .022 * math.sin(g * 2.7) * bz; tch = ss((g - 103) / 5); p = CO.rim(30, -.02, .045); tg = (CO.rim(31) - CO.rim(29)).normalized(); fh = p - tg * .27
        if zt < 4.7:
            up = ss((g - YANK) / 4); hr = V((X - .24, Y - .22, zt - 1.16)).lerp(fh, tch).lerp(V((X - .30, Y - .1, zt - 1.0)), up); hang(f, X + jx, Y, zt, -14, "smug" if g < TOUCH else "pt_scream", V((X + .22, Y - .16, zt - 1.24)).lerp(V((X + .30, Y - .1, zt - 1.0)), max(up, .8 * bz)), hr, .05 * math.sin(g * .25) * (g < 104) + jx, head_tilt=.10 * math.sin(g * 2.7) * bz)
            grab(FT, TH, "R", k=.9); FT.rotation_mode = "QUATERNION"; FT.rotation_quaternion = V((1, 0, 0)).rotation_difference(tg.lerp(V((.3, -.2, -1)), up))
        burst(ST, g, TOUCH, CO.rim(32, -.1, .05), .12, .30, .075, 12)
    fk = lambda: V((CX - .3, -.45, .95)); fz = lambda: V((CX, -.15, CZ))
    cams(f, [(0, 0, 72, (-.10, -4.12, 1.30), (.0, 0, 1.10), 45, (-.46, -3.90, 1.18), (-.06, 0, 1.03), 45, -1.0, 5, fk, .1), (66, 24, 124, (.25, -5.20, 1.25), (.18, 0, 1.18), 46, (.14, -5.00, 1.18), (.20, 0, 1.14), 46, 1.4, 5, fk, .1), (YANK + 1, 11, 130, (CX, -2.6, 1.0), (CX, 0, CZ), 44, (CX, -.95, CZ), (CX, 0, CZ), 40, 0, 5, fz, 0)])
KICKS += [(SLIP + 9, .5), (TOUCH, .35)]
if __name__ == "__main__": run2(anim)
