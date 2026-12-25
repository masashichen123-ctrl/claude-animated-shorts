# The machine room on the roof, last sun through dusty windows.   247-317 "The engineers wanted to fix the elevators."
import os; os.environ["BLIGHT"] = "golden"
from ekit import *; from ekit import _em, _hull, _cyl
F0, F1 = 247, 317; HV = (257, 268, 279); POP, BONK = 280, 294
light((.62, .50, -.62), 1.0, "#ffc890")
YB = 1.55; ZT = 4.7
# ---------------- set
WALL = T.toon("mr_wall", "#ffffff", tex=P.brick("mr_brick", "#3f7f9a", "#2a5a78", n_rows=14, n_cols=5, size=1024, seed=6), shadow=SH); STL = T.toon("mr_stl", "#4a4f8a", shadow=SH); STL2 = T.toon("mr_stl2", "#7a7fc4", shadow=SH); YEL = GOLDW; REDW = T.toon("mr_red", "#d8433f", shadow=SH); COP = T.toon("mr_cop", "#e8843c", shadow=SH); DRK = T.toon("mr_drk", "#2f2a55", shadow=SH)
wbox("bw", 12, .12, ZT, (0, YB + .06, ZT / 2), WALL, 2.2); wbox("bs", 12, .06, .30, (0, YB - .02, .15), DRK); cl = wbox("ceil", 12, 8, .06, (0, -2, ZT + .03), DRK)
fl = wbox("floor", 12, 8.4, .08, (0, -2.6, -.04), T.toon("mr_floor", "#ffffff", tex=P.planks("mr_flp", "#c98a5a", "#7a4a3a", 6, vertical=False, joints=True, size=1024), shadow=SH), 2.4)
for i, x in enumerate((-3.2, .05, 3.3)): wbox(f"bm{i}", .16, .22, ZT, (x, YB - .10, ZT / 2), STL)
bmz = wbox("bmx", 12, .30, .26, (0, YB - .16, 3.62), STL); [wbox(f"riv{i}", .05, .03, .05, (-3 + i * .5, YB - .325, 3.62), STL2) for i in range(13)]
def eve(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((240, 96, 110), (255, 214, 120)))) for y in range(h)]; d.ellipse((w * .30, h * .40, w * .74, h * .40 + w * .44), fill="#fff3b8"); r = random.Random(3); x = 0
    while x < w: bw = r.randint(70, 130); bh = r.randint(int(h * .14), int(h * .40)); d.rectangle((x, h - bh, x + bw, h), fill=r.choice(("#8a3a7f", "#6f3078", "#a8457a")), outline="#3a1c4a", width=6); [d.rectangle((x + 14 + a * 28, h - bh + 18 + b * 42, x + 28 + a * 28, h - bh + 42 + b * 42), fill="#ffd86a") for a in range((bw - 12) // 28) for b in range((bh - 20) // 42)]; x += bw
for i, (x, w_) in enumerate(((-1.62, 1.9), (2.25, 1.7))):
    wbox(f"wf{i}", w_ + .18, .10, 1.98, (x, YB - .03, 2.36), DRK); o = wbox(f"wg{i}", w_, .08, 1.80, (x, YB - .05, 2.36), emit_tex(f"mr_ev{i}", tex("mr_eve", (1000, 950), eve), 1.05)); uvplane(o)
    [wbox(f"wm{i}{j}", .05, .06, 1.80, (x - w_ / 2 + w_ * (j + 1) / 4, YB - .10, 2.36), DRK) for j in range(3)]; [wbox(f"wn{i}{j}", w_, .06, .05, (x, YB - .10, 1.46 + .60 * (j + 1)), DRK) for j in range(2)]
# sun shafts full of dust
bm = bmesh.new()
for k in range(3): x = -2.25 + .62 * k; v = [bm.verts.new(p) for p in ((x, 1.35, 3.2), (x + .42, 1.35, 3.2), (x + 2.45, .98, .02), (x + 1.75, .98, .02))]; bm.faces.new(v)
sf_ = T.mesh_obj("shaft", bm, T.flat("mr_shaft", "#ffe0a0", 1.0, .12), "noline"); sf_.visible_shadow = False; NOINK.append(sf_)
DU = [T.ell(f"du{i}", (.012,) * 3, (0, 0, 0), T.flat("mr_dust", "#fff0c0", 1.1), c="noline", seg=8, rings=6) for i in range(26)]; [setattr(o, "visible_shadow", False) for o in DU]
# pipes and gauges
for i, (z, r) in enumerate(((.62, .07), (.88, .05))): rod(f"pi{i}", V((-6, YB - .13, z)), V((-.25, YB - .13, z)), r, COP if i else STL2); [_cyl(f"pj{i}{j}", r + .025, .08, (-3.0 + 1.05 * j, YB - .13, z), YEL, (0, math.pi / 2, 0), c=W) for j in range(3)]
GA = []
for i, (x, z, r) in enumerate(((-2.62, 1.18, .15), (-.38, 1.62, .17), (-.38, 2.10, .13))):
    o = _cyl(f"ga{i}", r, .07, (x, YB - .16, z), YEL, (math.pi / 2, 0, 0)); _hull(o, .009, taper=0); _cyl(f"gf{i}", r - .03, .08, (x, YB - .165, z), WHT, (math.pi / 2, 0, 0)); g = _em(f"gn{i}"); g.location = (x, YB - .215, z); A(g, rod(f"gr{i}", V((0, 0, -.02)), V((0, 0, r - .05)), .010, RED, c="noline"), 0); GA.append(g)
    [_cyl(f"gt{i}{j}", .010, .01, (x + (r - .05) * math.cos(D2(210 - 48 * j)), YB - .207, z + (r - .05) * math.sin(D2(210 - 48 * j))), INKT, (math.pi / 2, 0, 0)) for j in range(6)]
def gear(name, r, nt, d, mat, hub):
    """toothed wheel, axis y, root in its middle"""
    e = _em(name); bm = bmesh.new(); P_ = []
    for i in range(nt):
        for a, q in ((0, r * .86), (.22, r * .86), (.32, r), (.68, r), (.78, r * .86)): t = math.tau * (i + a) / nt; P_.append((q * math.cos(t), q * math.sin(t)))
    f_ = [bm.verts.new((x, -d / 2, z)) for x, z in P_]; g_ = [bm.verts.new((x, d / 2, z)) for x, z in P_]; n = len(P_); bm.faces.new(f_); bm.faces.new(g_[::-1]); [bm.faces.new((f_[i], g_[i], g_[(i + 1) % n], f_[(i + 1) % n])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); A(e, T.mesh_obj(name + "b", bm, mat, "noline", smooth=False), .011)
    A(e, _cyl(name + "h", r * .30, d + .05, (0, 0, 0), hub, (math.pi / 2, 0, 0)), .008); [A(e, _cyl(f"{name}o{i}", r * .13, d + .012, (r * .56 * math.cos(math.tau * i / 5), 0, r * .56 * math.sin(math.tau * i / 5)), DRKS, (math.pi / 2, 0, 0)), 0) for i in range(5)]; return e
DRKS = sf("mdrk", "#3a3468"); G1 = gear("g1", .62, 16, .14, sf("g1m", "#ffb52e", gloss=.4), RED); G1.location = (.62, YB - .32, 3.35); G2 = gear("g2", .39, 10, .14, sf("g2m", "#2fb39a", gloss=.4), GLD); G2.location = (.62 - .945 * math.cos(D2(12)), YB - .32, 3.35 - .945 * math.sin(D2(12)))
# the great winch wheel: rim with rope groove, six spokes, hub with the nut
NX, NY, NZ, WR = .78, .42, 1.22, .80
WH = _em("wh"); WH.location = (NX, .72, NZ); A(WH, torus("whr", WR, .060, (0, 0, 0), (math.pi / 2, 0, 0), RED, c="noline", seg=64, rs=12), .012); A(WH, torus("whr2", WR - .10, .030, (0, -.03, 0), (math.pi / 2, 0, 0), GLD, c="noline", seg=56, rs=10), .008); A(WH, _cyl("whh", .19, .22, (0, -.02, 0), GLD, (math.pi / 2, 0, 0)), .010); A(WH, _cyl("whh2", .12, .28, (0, -.03, 0), STEEL2, (math.pi / 2, 0, 0)), .008)
for i in range(6): a = math.tau * i / 6; A(WH, rod(f"whs{i}", V((.17 * math.cos(a), 0, .17 * math.sin(a))), V((WR * .97 * math.cos(a), 0, WR * .97 * math.sin(a))), .042, RED, c="noline"), .009)
ROPE = sf("rope", "#e8c98a")
for s in (-1, 1):
    A(_em(f"rp{s}"), rod(f"rpr{s}", V((NX + s * WR, .72, NZ)), V((NX + s * WR, .72, -.2)), .034, ROPE, c="noline"), .008)
    for q, y in enumerate((1.02,)): o = rod(f"leg{s}{q}", V((NX + s * .12, y, NZ + .1)), V((NX + s * .55, y, 0)), .07, STL2, c="noline"); _hull(o, .010, taper=0)
o = box("axl", .26, .30, .26, (NX, 1.02, NZ), sf("axl", "#7a7fc4", gloss=.3), .03); _hull(o, .010, taper=0)
for s in (-1, 1): wbox(f"ht{s}", .30, .34, .012, (NX + s * WR, .72, .006), DRK); [wbox(f"hr{s}{i}", *z, YEL) for i, z in enumerate(((.40, .05, .05, (NX + s * WR, .53, .02)), (.40, .05, .05, (NX + s * WR, .91, .02)), (.05, .40, .05, (NX + s * WR - .18, .72, .02)), (.05, .40, .05, (NX + s * WR + .18, .72, .02))))]
RM_ = [A(_em(f"rk{i}"), _cyl(f"rkm{i}", .040, .030, (0, 0, 0), RED), .004) for i in range(6)]      # red marks on the rope show how slowly it moves
# motor, tool box, coil of rope
MT = _em("mt"); MT.location = (2.35, .85, 0); A(MT, box("mtb", 1.0, .62, .16, (0, 0, .08), DRKS, .02), .009); o = _cyl("mtc", .34, .86, (0, 0, .50), sf("motor", "#2fb39a", gloss=.35), (0, math.pi / 2, 0)); A(MT, o, .010); [A(MT, torus(f"mtr{i}", .345, .018, (-.28 + .14 * i, 0, .50), (0, math.pi / 2, 0), sf("motor2", "#1f7f70"), c="noline", seg=36, rs=6), 0) for i in range(5)]; A(MT, box("mtt", .28, .24, .14, (0, 0, .90), GLD, .02), .008)
TB = _em("tb"); TB.location = (-2.05, .55, 0); A(TB, box("tbb", .52, .26, .24, (0, 0, .12), RED, .02), .009); A(TB, rod("tbh", V((-.20, 0, .34)), V((.20, 0, .34)), .018, GLD, c="noline"), .006); [A(TB, rod(f"tbh{s}", V((s * .20, 0, .22)), V((s * .20, 0, .34)), .014, GLD, c="noline"), .005) for s in (-1, 1)]
for i in range(3): o = torus(f"cr{i}", .20 - .02 * (i % 2), .042, (-1.42, .92, .045 + .075 * i), (0, 0, 0), ROPE, c="noline", seg=30, rs=8); _hull(o, .007, taper=0)
[setattr(o, "visible_shadow", False) for o in (cl, bmz)]
finish_uv()
# ---------------- cast and props
BS = boss(); MA = mate(); SP = spanner(); NU = _em("nu"); A(NU, lathe("nun", [(.052, -.04), (.105, -.04), (.105, .04), (.052, .04)], STEEL2, "noline", 6), .009); NU2 = A(NU, _cyl("nui", .055, .05, (0, 0, 0), INKT), 0); STUD = _cyl("stud", .045, .18, (NX, NY + .02, NZ), STEEL2, (math.pi / 2, 0, 0)); _hull(STUD, .007, taper=0); PF = puffs(5); ST = [star(f"st{i}", "#ffe04a") for i in range(5)]; [_hull(o, .10, taper=0.) for o in ST]
def plan(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#2f6fd8"); [d.line((0, y, w, y), fill="#5a94ea", width=3) for y in range(0, h, 50)]; [d.line((x, 0, x, h), fill="#5a94ea", width=3) for x in range(0, w, 50)]; k = dict(outline="#ffffff", width=9); d.rectangle((14, 14, w - 14, h - 14), **k)
    for j in range(4): y = 60 + j * 330; d.ellipse((60, y, 260, y + 200), **k); d.ellipse((130, y + 70, 190, y + 130), **k); d.line((260, y + 100, 420, y + 100), fill="#ffffff", width=9); d.rectangle((330, y + 40, 440, y + 230), **k); d.line((60, y + 250, 300, y + 290), fill="#ffd23f", width=10)
PM = T.toon("mr_plan", "#ffffff", tex=tex("mr_plan", (500, 1400), plan), shadow=(.80, .72, .92)); PW, PN = .235, 40
PA = Dyn("pap", 2 * PN, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(PN - 1)], PM, uv=True); PI_ = Dyn("papi", 2 * PN, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(PN - 1)], INKT); PI_.o.visible_shadow = False
RO = _em("ro"); RB_ = _cyl("rol", 1.0, 2 * PW + .02, (0, 0, 0), sf("planr", "#5a94ea"), (0, math.pi / 2, 0)); A(RO, RB_, 0); RH = _cyl("rolh", 1.0, 2 * PW + .042, (0, 0, 0), HULLM, (0, math.pi / 2, 0)); [p.flip() for p in RH.data.polygons]; RH.parent = RO; RH.visible_shadow = False
BP, BY = (-.92, -.30), 14
def paper(top, L):
    """paper from the hands down to the floor and on towards us; its end is still rolled up"""
    a = D2(BY); fw = V((math.sin(a), -math.cos(a), 0)); sd = V((math.cos(a), math.sin(a), 0)); h = top.z; r = .16; s1 = h - r; s2 = s1 + r * math.pi / 2; co, ci, uv = [], [], []
    def at(s):
        if s < s1: return top - V((0, 0, s)) + fw * (.03 * math.sin(3 * s / s1)), fw
        if s < s2: q = (s - s1) / r; return top + V((0, 0, -s1 - r * math.sin(q) + .012 * q / 1.57)) + fw * (r * (1 - math.cos(q))) + fw * .004, fw * math.cos(q) + V((0, 0, math.sin(q)))
        return top + fw * (r + s - s2) + V((0, 0, -h + .012)), V((0, 0, 1))
    for i in range(PN):
        s = L * i / (PN - 1); p, n = at(s)
        for sg in (-1, 1): co.append(tuple(p + sd * (sg * PW))); ci.append(tuple(p + sd * (sg * (PW + .009)) - n * .006 + (V((0, 0, .009)) if i == 0 else V((0, 0, 0))))); uv.append((.5 + sg * .5, -s / 1.32))
    PA.set(co, uv); PI_.set(ci); p, n = at(L); R = .035 + .055 * (1 - L / 3.4); RO.location = p + V((0, 0, R)) + fw * .01; RO.rotation_euler = (L / .07, 0, a); RB_.scale = (R, R, 1); RH.scale = (R + .010, R + .010, 1)
def anim(f):
    w = math.sin(f * .33); hv = max(bump(f, q, 6) for q in HV); fell = ss((f - POP) / 9); post = f >= POP
    # wheel: slow jerks, then a clank and it stands still
    t = lambda g: g * .010 + .055 * sum(ss((g - q) / 5) for q in range(240, 281, 9)); a = t(min(f, POP)) + (.09 * math.exp(-(f - POP) / 9) * math.sin((f - POP) * .8) if post else 0); WH.rotation_euler = (0, a, 0)
    for i, o in enumerate(RM_): s = 1 if i < 3 else -1; z = .18 + ((i % 3) * .42 - s * a * WR) % 1.06; o.location = (NX + s * WR, .72, z)
    g = t(min(f, POP)) * 1.6 + (0 if not post else .05 * math.sin(f * 1.9) * math.exp(-(f - POP) / 12)); G1.rotation_euler = (0, g, 0); G2.rotation_euler = (0, -g * 1.6 + .10, 0)
    for i, n in enumerate(GA): n.rotation_euler = (0, -.9 + .5 * i + .22 * math.sin(f * .7 + i) + (2.0 * ss((f - POP) / 6) if post else .6 * hv), 0)
    for i, o in enumerate(DU): u = (i * .618) % 1; v_ = ((i * .377) + f * .0016) % 1; x = -2.0 + .62 * (i % 3) + .2 * u + 2.45 * v_; o.location = (x + .03 * math.sin(f * .05 + i), 1.35 - .45 * v_, 3.15 * (1 - v_) + .05 * math.sin(f * .07 + i * 2))
    MT.location.z = 0 if post and f > POP + 14 else .006 * abs(math.sin(f * 1.6))
    # the mate hangs on the giant spanner until the nut flies off
    ph = D2(8 + 13 * hv); d = V((math.cos(ph), 0, math.sin(ph))); grip = V((NX, NY - .02, NZ)) - d * .516; ang = math.pi / 2 - ph
    if post: q = V((-.17, .04, .50)); grip = grip.lerp(q, fell) + V((0, 0, .10 * math.sin(math.pi * fell))); ang = lerp(ang, .62, fell)
    SP.location = grip; SP.rotation_euler = (0, ang, 0); dr = V((math.sin(ang), 0, math.cos(ang))); hA, hB = grip + dr * .10 + V((0, -.022, 0)), grip - dr * .05 + V((0, -.022, 0))
    n = f - POP; x = lerp(-.12 - .06 * hv, -.44, fell); z = 0 if not post else lerp(0, -.405, fell) + .10 * math.sin(math.pi * fell) + (.035 * abs(math.sin((n - 9) * .5)) * math.exp(-(n - 9) / 4) if n > 9 else 0); MA.at(x, .36, lerp(72, 40, fell), z)
    lg = ((.10, -.10 - .05 * hv, 0), (-.10, .10, 0)); lf = ((.12, -.42, .405), (-.10, -.42, .405)); lg = tuple(tuple(V(p).lerp(V(q), fell)) for p, q in zip(lg, lf))
    MA.pose(f, ("ck_strain" if hv > .25 else "worried") if not post else "shock" if n < 12 else "confused" if n < 24 else "dl_wink", armL=hA, armR=hB, legs=lg, lean=-.16 * hv * (not post), head_yaw=-.55 * (1 - fell), head_tilt=.10 * hv + .06 * w * fell, squash=1 - .05 * hv - .10 * bump(f, POP + 9, 4), nb=True)
    # nut: on its stud, then an arc onto the hat of the man with the plan
    BS.at(*BP, BY); hit = f - BONK; sq = .10 * bump(f, BONK + 1, 4); top = V((BP[0] + .26 * math.sin(D2(BY)), BP[1] - .26 * math.cos(D2(BY)), .84 + .012 * w - .5 * sq)); sd = V((math.cos(D2(BY)), math.sin(D2(BY)), 0))
    BS.pose(f, ("smug" if f < 262 else "tn_glad" if f < POP else "skeptical") if hit < 0 else "pained" if hit < 9 else "bored", armL=top + sd * .22 + V((0, -.02, -.02)), armR=top - sd * .22 + V((0, -.02, -.02)), head_yaw=.35 * bump(f, 268, 10) + .5 * ss((f - POP) / 4) * (1 - ss((f - BONK + 2) / 4)), head_nod=.10 * bump(f, 254, 8) + .12 * bump(f, BONK + 1, 4), squash=1 - sq, head_tilt=.05 * w, nb=True)
    paper(top, 1.15 + .042 * (f - 247) ** 1.0 * (1 - .12 * (f - 247) / 70)); c = head(BS); hat = c + V((0, .02, .325)); s0 = V((NX, NY - .05, NZ))
    if not post: NU.location = s0; NU.rotation_euler = (math.pi / 2, 0, 0); NU.rotation_mode = "XYZ"; NU.rotation_euler = (math.pi / 2, ph, 0)
    elif hit < 0: u = (f - POP) / (BONK - POP); NU.location = s0.lerp(hat, u) + V((0, -.10 * math.sin(math.pi * u), 4 * .72 * u * (1 - u))); NU.rotation_euler = (math.pi / 2 + u * 5.5 * math.pi, u * 5, 0)
    else: b = .20 * abs(math.sin(min(hit, 14) / 14 * 2 * math.pi)) * (1 if hit < 7 else .35 if hit < 14 else 0); NU.location = hat + V((0, 0, b)); NU.rotation_euler = (.10 * math.sin(hit * .8) * math.exp(-hit / 9), .10 * math.cos(hit * .8) * math.exp(-hit / 9), hit * .25 * math.exp(-hit / 10))
    pose_puffs(PF, (-.44, .30, .10), .42, (f - POP - 8) / 16, .05)
    for i, o in enumerate(ST): u = hit / 13; a_ = math.pi * (i + .5) / 5; o.location = V(hat) + V((math.cos(a_) * (.16 + .26 * u), -.12, .02 + math.sin(a_) * (.14 + .22 * u))); show(o, .055 * math.sin(math.pi * max(0, min(1, u)))); o.rotation_euler = (0, hit * .2, 0)
    fk = lambda: V((-.2, .1, 1.1)); cams(f, [(247, 0, 280, (1.30, -5.45, 1.02), (.42, .3, 1.42), 40, (.95, -5.55, 1.08), (.32, .3, 1.38), 40, 1.8, 7, fk, .0), (259, 20, 318, (.35, -6.10, 1.10), (-.08, .2, 1.40), 40, (.02, -5.35, 1.18), (-.34, .1, 1.32), 40, -.8, 7, fk, .0)])
KICKS += [(POP, .5), (POP + 8, .7), (BONK, .5)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
    reflect(); run(anim, soft=(PA.o, PI_.o, RB_, RH))
