# The street in front of the cinema. 358-552 the popcorn cart comes ("But outside ... right at the door"), 640-939 hard times ("And then came hard times ... So the owners gave up").
import os, sys; F_ = int(sys.argv[2].replace(",", "-").split("-")[0]); os.environ["BLIGHT"] = "day" if F_ < 600 else "golden"
from pc2 import *; from pc2 import _em, _hull, _cyl
LATE = F_ >= 600; YF = 1.6; DOORX = 0.0
STOP = 513; B1, B2 = 388, 449             # cart hero / following the crowd
C5, C6, C7, C8 = 712, 780, 822, 888       # cuts of the second half
OFF = 654                                 # the lights go out
# ---------------- set
PAVE = T.toon("st_pave", "#ffffff", tex=P.tiles("st_pave", "#e0cdb4" if not LATE else "#c9b4b8", "#a08c84", n=6, size=1024, seed=5)); f_ = T.box("walk", (22, 4.0, .16), (0, -.4, -.08), PAVE); T.uv_box(f_, 2.4); T.box("kerb", (22, .16, .20), (0, -2.44, -.10), T.toon("st_kerb", "#cfc2b8"))
r_ = T.box("road", (22, 8, .1), (0, -6.4, -.20), T.toon("st_road", "#ffffff", tex=P.asphalt("st_road", "#6a6678"))); T.uv_box(r_, 3)
STONE = T.toon("st_stone", "#ffffff", tex=P.tiles("st_stone", "#f0cf98", "#b98a62", n=8, size=1024, seed=9, bond=.5)); PIL = T.toon("st_pil", "#c93a45", shadow=SH); DARK = T.toon("st_dark", "#3a2748", shadow=SH)
bm = bmesh.new(); OL = [(-2.6, 0), (-.76, 0), (-.76, 2.3), (.76, 2.3), (.76, 0), (2.6, 0), (2.6, 5.8), (-2.6, 5.8)]; fr_, bk_ = [bm.verts.new((x, YF, z)) for x, z in OL], [bm.verts.new((x, YF + .3, z)) for x, z in OL]; bm.faces.new(fr_); bm.faces.new(bk_[::-1])
for i in range(8): bm.faces.new((fr_[i], bk_[i], bk_[(i + 1) % 8], fr_[(i + 1) % 8]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("wall", bm, STONE, W, smooth=False); T.uv_box(o, 2.0)
T.box("in", (1.6, .1, 2.4), (0, YF + .75, 1.2), DARK); T.box("inf", (1.6, .8, .04), (0, YF + .4, .0), T.toon("st_red", "#c0283a", shadow=SH))
for s in (-1, 1):
    T.box(f"ins{s}", (.05, .7, 2.3), (s * .78, YF + .4, 1.15), DARK); d = box(f"dr{s}", .62, .05, 2.02, (s * 1.02, YF + .02 - .06, 1.03), PIL, .012, c=W); g = box(f"dg{s}", .36, .02, 1.05, (s * 1.02, YF - .072, 1.28), T.toon("st_gls", "#8fd0ea", shadow=SH), .01, c=W); h_ = rod(f"dh{s}", V((s * .80, YF - .12, .85)), V((s * .80, YF - .12, 1.20)), .022, GLD, c="noline"); _hull(h_, .006, taper=0)
    T.box(f"pl{s}", (.34, .24, 3.4), (s * 1.62, YF - .10, 1.7), PIL); T.box(f"plb{s}", (.42, .32, .28), (s * 1.62, YF - .12, .14), GOLDW)
    T.box(f"pfr{s}", (.80, .06, 1.10), (s * 2.24, YF - .03, 1.42), GOLDW)
def poster(d, S, bg, k):
    w, h = S; d.rectangle((0, 0, w, h), fill=bg); d.ellipse((w * .14, h * .10, w * .86, h * .62), fill="#ffd86a")
    if k == 0: d.rectangle((w * .36, h * .18, w * .64, h * .36), fill="#2a2240"); d.rectangle((w * .26, h * .35, w * .74, h * .39), fill="#2a2240"); d.ellipse((w * .34, h * .37, w * .66, h * .62), fill="#fffaf0", outline="#2a2240", width=8); d.line((w * .40, h * .53, w * .60, h * .53), fill="#2a2240", width=16)
    else: d.polygon([(w * .5, h * .16), (w * .58, h * .32), (w * .75, h * .34), (w * .62, h * .45), (w * .66, h * .60), (w * .5, h * .51), (w * .34, h * .60), (w * .38, h * .45), (w * .25, h * .34), (w * .42, h * .32)], fill="#e2332f", outline="#2a2240")
    for i in range(3): d.rounded_rectangle((w * (.16 + .05 * i), h * (.70 + .08 * i), w * (.84 - .05 * i), h * (.735 + .08 * i)), 10, fill="#fff3cf")
for s, bg in ((-1, "#2f6fb0"), (1, "#6a3f9a")): picture(f"post{s}", tex(f"st_post{s}", (400, 560), lambda d, S, bg=bg, s=s: poster(d, S, bg, (s + 1) // 2)), .70, 1.0, (s * 2.24, YF - .07, 1.42), c=W, d=.03)
MQ = _em("mq"); box("mqb", 3.0, 1.0, .62, (0, YF - .50, 2.62), RED, .02, c=W); box("mqg", 3.08, 1.08, .07, (0, YF - .50, 2.30), GOLDW, .01, c=W); box("mqh", 3.08, 1.08, .07, (0, YF - .50, 2.95), GOLDW, .01, c=W); picture("mqs", tex("st_movies", (1400, 260), lambda d, S: (d.rectangle((0, 0, *S), fill="#fff6dc"), word(d, S, "MOVIES", "#33244a", .92, .30))), 2.62, .46, (0, YF - 1.015, 2.625), c=W, d=.03)
BL = [bulb(f"mb{z}{i}", (-1.45 + 2.9 * i / 14, YF - 1.06, z), .040) for z in (2.30, 2.95) for i in range(15)]; T.box("st_corn", (5.6, .4, .3), (0, YF - .05, 5.0), GOLDW)
VS = box("vsign", .50, .30, 1.7, (0, YF - .15, 4.0), PIL, .03, c=W)
for i in range(4): BL.append(bulb(f"vb{i}", (0, YF - .34, 3.40 + .4 * i), .075))
for x0, x1, h, k in ((-6.4, -2.62, 6.2, 5), (-10.4, -6.5, 7.0, 2), (2.62, 6.4, 6.4, 6)): building(x0, x1, h, 1, k)
T.box("rcar", (1.15, 2.2, .03), (0, .55, .015), T.toon("st_red", "#c0283a", shadow=SH)); [T.box(f"rce{s}", (.07, 2.2, .035), (s * .56, .55, .018), GOLDW) for s in (-1, 1)]
STEP = T.box("dstep", (1.50, .42, .26), (0, 1.42, .13), T.toon("st_kerb", "#cfc2b8")) if LATE else None
finish_uv()
# ---------------- cast and props
O = owner(); S = seller(); CT = Cart("ct"); L = lady(); G1 = guest("g1", 8, "#4f8fe0", "#3a2a30"); G2 = guest("g2", 12, "#ff9a2e", "#e2b84a"); G3 = Act(Char("g3", shirt="#6a4fb0", hair="#4a2f22", hair_style="none", moustache=True), 15); bowler(G3.ch, "#4a3a52", "#ffd23f")
FL = Fly("fl", 26); BG = popbag("bg", 1.25); BG2 = popbag("bg2", 1.0); BGS = [popbag(f"bq{i}", 1.0) for i in range(3)]; ST = [star(f"st{i}", "#ffe04a") for i in range(4)]; [_hull(o, .10, taper=0.) for o in ST]
def coin(n): e = _em(n); A(e, _cyl(n + "a", .052, .018, (0, 0, 0), GOLD, (math.pi / 2, 0, 0)), .006); q = star(n + "s", "#fff0a0"); q.scale = (.030,) * 3; q.location = (0, -.012, 0); q.parent = e; return e
CN = [coin(f"cn{i}") for i in range(12)]; HP = kernels("hp", [((0, 0, 0), .026, 4)], .005)
PU = _em("pu"); pb = T.mesh_obj("pub", T.bm_sphere(1, 24, 16), sf("purse", "#a8603a"), "noline"); [setattr(v, "co", V((v.co.x * .085, v.co.y * .045, min(.045, v.co.z * .080)))) for v in pb.data.vertices]; A(PU, pb, .007); A(PU, torus("pur", .062, .012, (0, 0, .048), (0, 0, 0), GLD, c="noline", seg=24), .005)
MO = _em("mo"); A(MO, T.ell("mob", (.014, .014, .038), (0, 0, 0), sf("moth", "#8a7a9a"), c="noline", seg=12, rings=8), .005); MW = [_em(f"mw{s}") for s in (-1, 1)]
for s, w in zip((-1, 1), MW): w.parent = MO; q = T.ell(f"mwg{s}", (.050, .008, .040), (s * .048, 0, .012), sf("mothw", "#d9cbe6"), c="noline", seg=16, rings=10); A(w, q, .005)
CLD = _em("cl"); cm = soft("st_cloud", "#8f8aa8", shade=(.74, .72, .90), lo=0., hi=1.2)
bm = bmesh.new()
for x, z, r in ((-.17, 0, .11), (0, .06, .15), (.17, .01, .12), (.03, -.05, .11)):
    b = T.bm_sphere(r, 22, 14); vm = {v: bm.verts.new(v.co + V((x, 0, z))) for v in b.verts}; [bm.faces.new([vm[v] for v in q.verts]) for q in b.faces]; b.free()
A(CLD, T.mesh_obj("clm", bm, cm, "noline"), .012); RN = []
for i in range(9): q = T.ell(f"rn{i}", (.010, .010, .030), (0, 0, 0), T.flat("st_rain", "#6fc4ff"), c="noline", seg=10, rings=8); _hull(q, .005, taper=0); RN.append(q)
FP = _em("fp"); A(FP, rod("fpr", V((0, 0, -.12)), V((0, 0, .95)), .016, WOODP, c="noline"), .006); NX, NZ = 14, 8; me = bpy.data.meshes.new("flag"); me.from_pydata([(0, 0, 0)] * ((NX + 1) * (NZ + 1)), [], [(j * (NX + 1) + i, j * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i) for j in range(NZ) for i in range(NX)]); me.materials.append(soft("flagw", "#ffffff", shade=(.80, .80, .94), lo=0., hi=1.2)); me.shade_smooth(); FG = bpy.data.objects.new("flag", me); T.link(FG, "noline"); FG.parent = FP
EDG = [T.mesh_obj(f"fe{i}", T.bm_cyl(1, 1, 8), INKT, "noline") for i in range(2 * NX + NZ)]
for o in EDG: o.parent = FP
def flag(f, k):
    pt = lambda i, j: V((.012 + .46 * k * i / NX, .050 * k * math.sin(i * .75 - f * .55) * (i / NX) ** .6, .63 + .30 * j / NZ - .05 * (i / NX) + .012 * math.sin(i * .6 - f * .55)))
    FG.data.vertices.foreach_set("co", [c for j in range(NZ + 1) for i in range(NX + 1) for c in pt(i, j)]); FG.data.update(); q = [(pt(i, 0), pt(i + 1, 0)) for i in range(NX)] + [(pt(i, NZ), pt(i + 1, NZ)) for i in range(NX)] + [(pt(NX, j), pt(NX, j + 1)) for j in range(NZ)]
    for o, (a, b) in zip(EDG, q): T.stick(o, a, b, .008)
EMP = [BG, BG2, *BGS, PU, MO, CLD, FP, *CN, HP, *RN, *ST]
def hold(o, a, s, off=(0, 0, 0), k=1.0): o.location = a.ch.hand_world(s) + V(off); show(o, k)
def pops(f, k0=0, org=None, every=7, n=3, vz=.060, v=.012):
    """a few kernels jump out of the cart all the time"""
    org = org or CT.mouth() + V((0, -.26, .05))
    for j in range(8): t0 = k0 + j * every; b = (j * n) % len(FL.o); FL.burst(f, t0 + every * len(FL.o) // n * ((f - t0) // max(1, every * len(FL.o) // n)), org, [(b + q) % len(FL.o) for q in range(n)], v=v, vz=vz, floor=.03, life=every * len(FL.o) // n - 2, seed=j)
def drive(f, a, b, x0, x1, e=.0):
    """cart position on the way, eased at the end"""
    u = max(0, min(1, (f - a) / (b - a))); return lerp(x0, x1, u if not e else 1 - (1 - u) ** (1 + e))
def push(f, x, y, d, m, ex="smile", **k): CT.roll(x, y, .010 * math.sin(d * 9) * m, z=.006 * abs(math.sin(d * 14)) * m); walk(S, f, x - 1.00, y, 90, d, m, expr=ex, armL=CT.grip(1), armR=CT.grip(-1), lean=.10 * m + .03, **k)
def anim(f):
    for o in EMP: show(o, 0)
    FL.reset(); [a.hide() for a in (O, S, L, G1, G2, G3)]; w = math.sin(f * .33)
    if not LATE:
        [lit(b, (i + f // 5) % 3 != 0) for i, b in enumerate(BL)]; [lit(b, (i + f // 5) % 3 != 0) for i, b in enumerate(CT.bulbs)]
        if f < B1:                      # "But outside,": the owner is pleased with his clean doorstep. One kernel lands at his feet.
            CT.roll(-9, .3); hit = 371; dn = ss((f - hit) / 5); O.at(0, .55, 0); O.pose(f, "smug" if f < hit + 1 else "pt_huh", armL=key(f, (350, V((.17, .42, .78))), (hit, V((.17, .42, .78))), (hit + 6, V((.30, .40, .80)))), armR=key(f, (350, V((-.17, .42, .78))), (hit, V((-.17, .42, .78))), (hit + 6, V((-.30, .40, .80)))), head_nod=.30 * dn - .06 * (1 - dn), head_tilt=.06 * w * (1 - dn), head_yaw=-.15 * dn, nb=f > hit)
            t = f - (hit - 11); p = V((-.95, -.1, 1.5)).lerp(V((-.20, .10, .035)), min(1, t / 11)); p.z = lerp(1.5, .035, min(1, max(0, t / 11)) ** 1.8) if t < 11 else .035 + .22 * abs(math.sin(min(math.pi * 2, (t - 11) * .42))) * math.exp(-(t - 11) / 6)
            if t > 0: HP.location = p; show(HP, 2.0); HP.rotation_euler = (min(t, 24) * .3, min(t, 24) * .4, 0)
            fk = lambda: head(O); cams(f, [(358, 0, B1, (.55, -4.5, 1.35), (0, .5, 1.12), 45, (.22, -3.7, 1.05), (-.02, .5, .95), 45, -1.2, 4, fk, .2)]); return
        if f < B2:                      # "popcorn sellers had machines on wheels."
            u = f - 421; rk = .16 * math.sin(max(0, min(1, u / 22)) * math.tau) if u > 0 else 0; x = -5.0 + rk; CT.roll(x, .1, .02 * math.sin(f * .5)); S.at(-5.0 - 1.00, .1, 32); arm = V((-5.0 - 1.18, -.12, 1.13 + .03 * w)); st = rk > .02
            S.pose(f, "dl_joy" if f > 392 else "grin", nb=True, armL=CT.grip(-1), armR=arm, head_tilt=.07 * w, bob=.012 * abs(math.sin(f * .3))); hold(BG, S, "R", (0, -.05, -.07)); pops(f, B1 - 40, n=3, every=5, vz=.075, v=.018); FL.burst(f, 410, CT.mouth() + V((0, -.25, .1)), range(12), v=.03, vz=.085, floor=.03, seed=30)
            fk = lambda: CT.mouth() + V((-.3, -.3, 0)); cams(f, [(B1, 0, 420, (-5.85, -5.0, 1.35), (-5.38, .1, .96), 46, (-5.70, -4.75, 1.15), (-5.36, .1, .92), 46, 1.6, 4, fk, .3), (416, 16, B2, (-5.05, -4.75, .60), (-5.36, .1, .86), 46, (-4.90, -4.6, .55), (-5.34, .1, .86), 46, -1.8, 4, fk, .2)]); return
        if f < 501:                     # "They could follow the crowd anywhere."
            d = (f - B2) * .052; x = -7.4 + d; push(f, x, .15, d, 1, "dl_joy" if f > 470 else "smile", nb=f > 470); pops(f, B2 - 40, n=3, every=6, v=.012)
            for i, (a, dx, y) in enumerate(((L, .82, .10), (G1, 1.24, .55))): wob = f > 470 + 5 * i; walk(a, f, x + dx, y, 90 - (22 if wob else 0) * ss((f - 470 - 5 * i) / 6), d + .2 * i, 1, expr=("bs_want", "pt_huh", "bs_drool")[i] if wob else ("smile", "neutral", "bored")[i], nb=wob, head_yaw=-.75 * ss((f - 470 - 5 * i) / 6))
            fk = lambda: V((x + .2, .1, 1)); cams(f, [(B2, 0, 501, (x + .45, -6.5, 1.45), (x + .04, .1, 1.02), 47, (x - .20, -6.2, 1.15), (x + .04, .1, 1.0), 47, 1.0, 4.5, fk, 0)]); return
        # "So they parked right at the door."
        d = drive(f, 501, STOP, 0, .95, .8); x = -1.57 + d; n = f - STOP; m = 1 - ss((f - STOP + 2) / 5); sk = math.exp(-max(0, n) / 4) * math.sin(max(0, n) * .8) * (n > 0); push(f, x, .10, d, m, "smile" if f < 522 else "happy"); CT.roll(x, .10, .07 * sk, 1 - .05 * sk)
        if f >= 520: S.at(x - 1.00, .10, lerp(90, 18, ss((f - 520) / 8))); q = ss((f - 520) / 8); S.pose(f, "grin", armL=V(CT.grip(1)).lerp(V((x - .72, .02, .82)), q), armR=V(CT.grip(-1)).lerp(V((x - 1.20, -.12, 1.14 + .03 * w)), q), head_tilt=.08 * w * q)
        pops(f, 470, n=3, every=6); FL.burst(f, STOP, CT.mouth() + V((0, -.2, .1)), range(8, 24), v=.03, vz=.085, floor=.03, seed=9, bias=(.012, 0)); sh = f >= 518; jp = .10 * math.sin(math.pi * min(1, max(0, (f - 518) / 9)))
        O.at(.30, 1.00, lerp(0, -30, ss((f - 514) / 5)), jp); up = ss((f - 517) / 5); O.pose(f, "smug" if f < 512 else "pt_huh" if not sh else "pt_scream", nb=True, armL=tuple(V((.20, -.05, .60)).lerp(V((.30, -.10, 1.10 + .02 * math.sin(f * 1.4))), up)), armR=tuple(V((-.20, -.05, .60)).lerp(V((-.30, -.10, 1.10 + .02 * math.sin(f * 1.4 + 1))), up)), legs=((.09, 0, .06 * (jp > .01)), (-.09, 0, .06 * (jp > .01))), head_tilt=.03 * math.sin(f * 1.1) * up)
        fk = lambda: V((-.4, .2, 1)); cams(f, [(501, 0, 553, (-.35, -6.1, 1.55), (-.70, .3, 1.24), 47, (-.85, -5.75, 1.30), (-.66, .3, 1.14), 47, -1.4, 4.5, fk, .35)]); return
    # ================================================================ hard times
    CX, CY = -.72, .10; CT.roll(CX, CY, .006 * w)
    for i, b in enumerate(BL): lit(b, f < OFF - 6 + (i * 5) % 9 or (f in (OFF + 7, OFF + 8, OFF + 12) and i % 2 == 0))
    [lit(b, (i + f // 5) % 3 != 0) for i, b in enumerate(CT.bulbs)]
    if f < C5:                          # "And then came hard times. Money was gone,"
        CT.roll(-9, .1); op = 683; sg = ss((f - OFF) / 10); t = f - op; O.at(.0, .30, 6); dr = ss((f - 668) / 8); tip = ss((f - op + 5) / 6)
        hl = key(f, (640, V((.20, .28, .55))), (668, V((.20, .28, .55))), (678, V((.104, -.075, .855)))); hr = key(f, (640, V((-.20, .28, .55))), (668, V((-.20, .28, .55))), (678, V((-.092, -.075, .855))))
        O.pose(f, "worried" if f < OFF + 2 else "pt_fear" if f < 672 else "bs_huh" if f < op + 4 else "bs_beg", nb=f > OFF, armL=hl, armR=hr, head_nod=-.32 * bump(f, 659, 12) + .12 * dr, head_tilt=.05 * w + .05 * dr, lean=.02 + .04 * dr, squash=1 - .03 * sg)
        if f >= 674: PU.location = (O.ch.hand_world("L") + O.ch.hand_world("R")) / 2 + V((0, .068, -.010)); show(PU, 1.35 * min(1, (f - 673) / 3)); PU.rotation_euler = (.25 + .1 * tip * math.sin(f * 1.2), 0, 0)
        if t > 0: u = min(1, t / 34); MO.location = PU.location + V((.04 * math.sin(t * .30) + .47 * ss((t - 1) / 9), -.12 - .06 * u, .05 + .62 * ss((t - 4) / 26))); show(MO, 1.5 * min(1, t / 3)); MO.rotation_euler = (.3, .4 * math.sin(t * .22), 0); [setattr(q, "rotation_euler", (0, 0, s * .9 * math.sin(f * 1.9))) for s, q in zip((-1, 1), MW)]
        fk = lambda: head(O); cams(f, [(640, 0, 668, (.42, -5.4, 1.35), (0, .5, 1.60), 47, (.30, -5.1, 1.30), (0, .5, 1.52), 47, 1.5, 5, fk, .1), (664, 18, C5, (.16, -3.9, 1.12), (0, .3, .98), 45, (.05, -3.5, 1.10), (0, .3, 1.0), 45, -1.0, 4, fk, .1)]); return
    if f < C6:                          # "but a bag of popcorn cost a few cents."
        SX, LX = CX - .98, CX - .33; YY = -.42; mid = V(((SX + LX) / 2 + .02, YY - .10, .92)); g1, g2 = 737, 760; S.at(SX, YY, 58); L.at(LX, YY - .04, -58)
        sr = key(f, (712, V((SX + .02, YY - .28, 1.02))), (727, V((SX + .06, YY - .28, 1.06))), (g1, mid), (g1 + 5, mid), (g2 - 8, V((SX + .20, YY - .22, .80))), (g2, mid + V((0, 0, -.06))), (g2 + 8, V((SX + .16, YY - .26, .98)))); sl = V((SX + .22, YY + .10, .62))
        ll = key(f, (712, V((LX - .10, YY - .22, .74))), (g1 - 8, V((LX - .10, YY - .22, .74))), (g1, mid), (g1 + 5, mid), (g1 + 13, V((LX + .02, YY - .30, .78)))); lr = key(f, (712, V((LX - .20, YY + .04, .66))), (g2 - 10, V((LX - .20, YY + .04, .66))), (g2, mid + V((0, 0, -.06))), (g2 + 5, V((LX - .12, YY - .20, .82))), (g2 + 11, V((LX - .06, YY - .30, .98))))
        S.pose(f, "smile" if f < g2 else "dl_joy", armL=sl, armR=sr, head_tilt=.05 * w, lean=.05, nb=f >= g2); L.pose(f, "bs_want" if f < g2 + 9 else "happy", armL=lr, armR=ll, head_tilt=-.05 * w, lean=.05, nb=True, head_nod=.06 * math.sin(f * .8) * (f > g2 + 9))
        if f < g1 + 3: hold(BG, S, "R", (0, -.05, -.10), .95)
        else: hold(BG, L, "R", (0, -.05, -.10), .95)
        c = CN[0]
        if f < g2 + 1: hold(c, L, "L", (0, -.03, .04), 1.25)
        else: hold(c, S, "R", (0, -.03, .05), 1.25)
        c.rotation_euler = (0, 0, .5 * math.sin(f * .3)); show(c, 1.25 if f >= 742 else 0); pops(f, 690, n=2, every=6)
        fk = lambda: V((SX + .3, YY, 1)); cams(f, [(C5, 0, C6, (CX - .35, -4.2, 1.30), (CX - .46, .0, .96), 45, (CX - .75, -3.7, 1.12), (CX - .56, .0, .95), 45, 1.6, 4, fk, .2)]); return
    if f < C7:                          # "The theaters were struggling,"
        CT.roll(-9, .1); sg = math.sin(f * .10); O.at(0, 1.05, 0, -.28); O.pose(f, "bs_beg" if f % 40 > 6 else "worried", nb=True, legs=((.13, -.30, .295), (-.13, -.30, .295)), armL=(.13, -.27, .82), armR=(-.13, -.27, .82), head_nod=.14 + .03 * sg, head_tilt=.05 * sg, lean=.16)
        c = head(O) + V((.02 * sg, -.05, .80)); CLD.location = c; show(CLD, 1.15 + .02 * w)
        for i, q in enumerate(RN): t = ((f * .055 + i * .37) % 1); q.location = c + V(((-1 if i % 2 else 1) * (.22 + .035 * (i % 4)), -.12 + .05 * (i % 3), -.06 - .62 * t)); show(q, 1 - .6 * ss((t - .8) / .2))
        fk = lambda: head(O); cams(f, [(C6, 0, C7, (-.45, -3.5, 1.45), (0, .95, 1.10), 45, (-.15, -3.1, 1.25), (0, .95, 1.08), 45, -1.5, 4, fk, .15)]); return
    if f < C8:                          # "while the seller outside was doing great."
        n = f - C7; SX = CX - .98; S.at(SX, -.05, 26, .05 * abs(math.sin(f * .33))); S.pose(f, "dl_joy", nb=True, armL=tuple((.26, -.16, 1.00 + .05 * w)), armR=tuple((-.27, -.10, 1.10 - .05 * w)), head_tilt=.09 * w)
        for i, (a, x, y) in enumerate(((L, CX + .48, -.42), (G2, CX + .98, -.30))):
            j = f + 9 * i; hp = .03 * abs(math.sin(j * .3)); a.at(x, y, -52 + 6 * i, hp); th = max(0, math.sin(j * .28)); a.pose(f, ("bs_want", "bs_drool", "grin")[i], nb=True, armR=tuple((-.24, -.20, .92 + .22 * th)), armL=tuple((.16, -.24, .74)), head_tilt=.06 * math.sin(j * .2)); hold(BGS[i], a, "L", (0, -.05, -.09), .85)
        for i, c in enumerate(CN):
            p = 30; t = (f - C7 + i * p / 12) % p / p; src = V((CX + .30 + .5 * (i % 3), -.60, 1.15)); dst = V((SX + .20, -.32, .98)); q = src.lerp(dst, t); q.z += .62 * math.sin(math.pi * t); c.location = q; show(c, 1.15 * min(1, t * 8, (1 - t) * 8)); c.rotation_euler = (0, t * 9 + i, .4)
        pops(f, C7 - 40, n=4, every=5, vz=.075, v=.018); fk = lambda: V((CX, 0, 1)); cams(f, [(C7, 0, C8, (CX + .45, -6.2, 1.65), (CX - .03, .0, 1.10), 47, (CX - .25, -5.9, 1.35), (CX - .03, .0, 1.06), 47, 1.8, 5, fk, .2)]); return
    # "So the owners gave up."
    up = ss((f - 897) / 9); sw = math.sin((f - 906) * .28) * ss((f - 904) / 6); OX = CX + .94; fw = ss((f - 903) / 6); O.at(OX, -.20, -14); hr = V((OX - .25 + .03 * sw, lerp(.05, -.40, fw), lerp(.62, 1.14, up)))
    O.pose(f, "bs_beg" if f < 908 else "ck_strain" if f < 922 else "bs_beg", nb=True, armR=hr, armL=(.20, -.02, .56), head_tilt=.10 * (1 if f > 900 else 0) * ss((f - 900) / 8) + .03 * sw, head_nod=.10, lean=.03, squash=.985)
    FP.location = O.ch.hand_world("R") + V((0, -.02, 0)); FP.rotation_euler = (0, -.30 + .15 * sw, .15); show(FP, 1.05); flag(f, .5 + .5 * up)
    gl = ss((f - 908) / 8); SX = CX - .98; S.at(SX, -.05, lerp(60, 34, gl), .05 * abs(math.sin(f * .33)) * gl); S.pose(f, "pt_huh" if f < 909 else "laugh", nb=True, armL=tuple(V((.20, -.10, .70)).lerp(V((.27, -.12, 1.10)), gl)), armR=tuple(V((-.20, -.10, .70)).lerp(V((-.27, -.12, 1.10)), gl)), head_tilt=.06 * w * gl); pops(f, C8 - 40, n=2, every=6); FL.burst(f, 914, CT.mouth() + V((0, -.2, .1)), range(6, 24), v=.03, vz=.085, floor=.03, seed=4)
    fk = lambda: V((CX + .4, 0, 1)); cams(f, [(C8, 0, 940, (CX + .50, -6.4, 1.45), (CX + .02, .0, 1.16), 47, (CX + .10, -6.1, 1.20), (CX + .03, .0, 1.16), 47, -1.6, 4.5, fk, .25)])
KICKS += [(STOP, .6)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim, soft=(FG,))
