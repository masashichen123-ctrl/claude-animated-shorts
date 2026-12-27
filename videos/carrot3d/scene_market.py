# The fancy market. 1086-1211 "But the purple ones never went away. They're waiting at your nearest FANCY market."
# 1086 and 1212 are cuts.
import os; os.environ["BLIGHT"] = "market"
from ckit import *; from ckit import _em, _hull, _cyl, _solid
UP, GLA, WINK, BACK, WAIT, FANCY, GASP = 1099, 1125, 1136, 1150, 1163, 1184, 1190; PZ = .93
WD, WDD, WDL = mk("mk_wd", "#a85f3a", shade=(.58, .48, .66)), mk("mk_wdd", "#6a3a38", shade=(.58, .48, .70)), mk("mk_wdl", "#d8965a", shade=(.62, .50, .64)); GD = mk("mk_gd", "#ffc23a", shade=(.74, .54, .56), gloss=.6); VL = mk("mk_vl", "#d8245a", shade=(.52, .40, .68), gloss=.15)
def tile(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#f0dcc0"); n = 4
    for i in range(n):
        for j in range(n):
            if (i + j) % 2: d.rectangle((w * i / n, h * j / n, w * (i + 1) / n, h * (j + 1) / n), fill="#3a7a86")
    [(d.line((w * i / n, 0, w * i / n, h), fill="#8a6a5a", width=5), d.line((0, h * i / n, w, h * i / n), fill="#8a6a5a", width=5)) for i in range(n + 1)]
floor("fl", -6, 6, -9, 3.4, tn("mk_fl", "#ffffff", tex=tex("cr_mtile", (768, 768), tile)), 1.5)
def wall(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#1f6a78"); d.rounded_rectangle((w * .10, h * .06, w * .90, h * .94), 40, outline="#ffc23a", width=9); d.rounded_rectangle((w * .16, h * .10, w * .84, h * .90), 30, fill="#26788a")
o = T.box("wl", (12, .2, 5.4), (0, 3.4, 2.7), tn("mk_wl", "#ffffff", tex=tex("cr_mwall", (512, 768), wall)), c="noline"); T.uv_box(o, 1.35)
# ---------------- steps full of fruit
FC = [("#e8323f", 1., 1.), ("#ffc92a", .92, .82), ("#7ac83a", .95, .95), ("#ff8a2a", 1., .96), ("#7a3fb8", .85, 1.25), ("#ff7a8a", 1., .95), ("#a8d84a", .9, 1.15)]
for t, (y, z) in enumerate(((1.75, .42), (2.25, .88), (2.75, 1.34))):
    ib(f"tr{t}", 7.4, .56, .10, (0, y, z), WD, .015, .011); ib(f"tl{t}", 7.4, .06, .20, (0, y - .29, z + .03), WDL, .012, .010); ib(f"tf{t}", 7.4, .05, .40, (0, y - .24, z - .22), WDD, 0, 0)
    for i in range(8):
        c, a, b = FC[(i * 3 + t * 2) % 7]; x0 = -3.15 + .90 * i; P_ = []; R = random.Random(i * 7 + t)
        for r in range(3):
            for q in range(5 - r):
                s = .098 * a; m = T.bm_sphere(1, 14, 10); m.transform(Matrix.Translation((x0 + (q - (4 - r) / 2) * .172 + R.uniform(-.008, .008), y + .10 - .16 + .10 * r, z + .13 + .125 * r)) @ Matrix.Rotation(R.uniform(-.3, .3), 4, "Y") @ Matrix.Diagonal((s, s, s * b, 1))); P_.append(m)
        _hull(merged(f"fr{t}{i}", P_, mk("frt" + c[1:], c, shade=(.62, .46, .64), gloss=.5), "noline"), .010, taper=0)
        if i < 7: ib(f"dv{t}{i}", .035, .50, .26, (x0 + .45, y, z + .13), WDL, .008, .008)
# awning, garland
AWR, AWW = mk("awr", "#e2334a", shade=(.60, .42, .64)), mk("aww", "#fff4dc", shade=(.76, .70, .86))
for i in range(13):
    x = -3.0 + .5 * i; bm = bmesh.new(); pr = [(3.05, 3.25), (2.45, 3.02), (1.95, 2.80), (1.90, 2.62)]; vs = [[bm.verts.new((x + s * .25, y, z)) for y, z in pr] for s in (-1, 1)]; [bm.faces.new((vs[0][j], vs[1][j], vs[1][j + 1], vs[0][j + 1])) for j in range(3)]; e_ = [bm.verts.new((x + .25 * math.cos(a), 1.90, 2.62 - .13 * math.sin(a))) for a in [math.pi * k / 10 for k in range(1, 10)]]; bm.faces.new([vs[0][3], vs[1][3]] + e_); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"aw{i}", bm, (AWR, AWW)[i % 2], "noline", smooth=False); _solid(o, .02); _hull(o, .011, taper=0)
for x in (-2.95, 2.95): ir(f"awp{x}", (x, 1.9, -.05), (x, 1.9, 2.8), .045, GD, .011)
BL = []; cv = [V((-2.9 + 5.8 * t / 32, 1.55, 2.64 - .26 * abs(math.sin(math.pi * t / 8)) ** 1.0)) for t in range(33)]; tubeobj("gar", cv, .010, INKT, 0)
for t in range(2, 32, 4): q = T.ell(f"bu{t}", (.052, .052, .066), cv[t] - V((0, 0, .07)), T.flat("mbulb", "#fff0a0", 1.5), c="noline", seg=18, rings=12); _hull(q, .009, taper=0); q.visible_shadow = False; BL.append((glow(f"bg{t}", cv[t] - V((0, .06, .07)), .30, "#ffd86a", .55), t))
# ---------------- the plinth
PX = -.06; lth("pl", [(0, 0), (.44, 0), (.44, .07), (.36, .12), (.33, .16), (.33, .70), (.37, .75), (.42, .78), (.42, .84), (0, .84)], mk("plm", "#fff0dc", shade=(.74, .68, .88), gloss=.35), (PX, 0, 0), .013, None, 64); [lth(f"plg{i}", [(r - .02, z), (r + .016, z), (r + .016, z + .035), (r - .02, z + .035)], GD, (PX, 0, 0), .006, None, 64) for i, (r, z) in enumerate(((.44, .02), (.42, .792)))]
bm = T.bm_sphere(1, 48, 20)
for v in bm.verts: x, y, z = v.co; sg = lambda a, p: math.copysign(abs(a) ** p, a); v.co = V((x * .39, y * .39, sg(z, .8) * (.058 if z > 0 else .110) - (.012 if z > 0 else 0) * (1 - math.hypot(x, y)) ** 2))
q = T.mesh_obj("velc", bm, VL, "noline"); q.location = (PX, 0, .885); _hull(q, .010, taper=0); [setattr(q := T.ell(f"tas{i}", (.030, .030, .045), (PX + .40 * math.sin(a), -.40 * math.cos(a), .87), GD, c="noline", seg=14, rings=10), "visible_shadow", False) or _hull(q, .006, taper=0) for i, a in enumerate((-1.25, 1.25, -2.3, 2.3))]
# posts with a rope left and right
for s in (-1, 1): lth(f"ps{s}", [(0, 0), (.13, 0), (.12, .03), (.025, .05), (.025, .62), (0, .62)], GD, (PX + s * .62, -.62, 0), .009, None, 32); q = T.ell(f"pb{s}", (.05,) * 3, (PX + s * .62, -.62, .66), GD, c="noline", seg=18, rings=12); _hull(q, .008, taper=0); tubeobj(f"rp{s}", [V((PX + s * (.62 + .10 * t), -.62 + .02 * t, .57 - .16 * math.sin(math.pi * t / 10))) for t in range(11)], .026, VL, .008)
# the silver bell on a cord over two pulleys
SV_ = mk("mk_sv", "#dfe6f6", shade=(.58, .60, .84), gloss=.9); BEL = _em("bel"); A(BEL, lathe("beb", [(.385, .0), (.405, .0), (.405, .03), (.375, .05), (.372, .55), (.34, .76), (.25, .92), (.12, .99), (0, 1.0), (0, .985), (.115, .975), (.24, .90), (.325, .75), (.355, .55), (.355, .05)], SV_, "noline", 64, smooth=True), .012); A(BEL, lathe("beg", [(.36, .10), (.386, .10), (.386, .135), (.36, .135)], GD, "noline", 64), .006); A(BEL, T.ell("bek", (.045, .045, .05), (0, 0, 1.035), GD, c="noline", seg=18, rings=12), .008); shn = tubeobj("bes", [V((.385 * math.sin(a), -.385 * math.cos(a), z)) for a, z in ((-.62, .22), (-.62, .40), (-.62, .56))], .020, WHTF, 0, BEL); shn.visible_shadow = False
TOPZ = 4.2; SX = -.86; SY = .56
for i, (x, y) in enumerate(((PX, 0), (SX + .30, SY - .22))): q = _cyl(f"pul{i}", .09, .05, (x + (.09 if i == 0 else -.09) * (-1 if i == 0 else -1), y, TOPZ), GD, X90); _hull(q, .008, taper=0)
CO1, CO2, CO3 = Tube("co1", 2, .013, VL, .006), Tube("co2", 2, .013, VL, .006), Tube("co3", 6, .013, VL, .006)
# ---------------- the price
def price(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff6dc"); d.rectangle((14, 0, w - 14, h), outline="#ffc23a", width=8); n = 11; ft = ImageFont.truetype(FONT, int(h / n * 1.02))
    for j in range(n): [d.text((w * (i + .62) / 3.24, h * (j + .5) / n), "0", font=ft, fill="#3a1f5a" if (j + i) >= 0 else 0, anchor="mm") for i in range(3)]
TW, TH = .40, 1.98; TAG = Sheet("tag", tex("cr_price", (360, 1782), price), TW, TH, 4, 90, back="#ffe6b0", ol=.007); ib("tagc", .46, .05, .07, (PX, -.465, .80), GD, .012, .008)
def tagpath(s):
    """down the front of the plinth, round the corner at the floor, on towards the lens"""
    y0, z0, r = -.485, .775, .12; L1 = z0 - r - .02
    if s < L1: return V((y0, 0, z0 - s))
    s -= L1; q = r * math.pi / 2
    if s < q: a = s / r; return V((y0 - r + r * math.cos(a), 0, .02 + r - r * math.sin(a)))
    return V((y0 - r - (s - q), 0, .02))
def tagshape(L):
    e0, e1 = tagpath(max(0, L - .01)), tagpath(L); dr = (e1 - e0).normalized(); nm = V((-dr.z, 0, dr.x)); nm = nm if nm.x < 0 or nm.z > .5 else -nm; rest = TH - L; R0_ = .018 + math.sqrt(max(0, rest) * .0030)
    def fn(u, v):
        s = v * TH
        if s <= L: p = tagpath(s)
        else: t = s - L; rr = R0_ - .0 ; a = t / rr; rr2 = rr - .0022 * a * .5; c = e1 + nm * rr; p = c - nm * (rr2 * math.cos(a)) + dr * (rr2 * math.sin(a))
        return V((PX + (u - .5) * TW, p.x, p.z))
    return fn
finish_uv()
# ---------------- cast
PC = Car("pc", "p", 3, shades=True); SE = seller_(); LA = lady("la", 6, "#ffb52e", "#8e5bd0"); GU = guest("gu", 8, "#e8604a", "#3a2a30"); S1, S2 = stars(9, "ma"), stars(3, "mb"); SPO = glow("spo", (PX, 1.42, 1.62), 1., "#fff0c0", .50); PN = plant("pn", "p", None, .5); show(PN, 0)
KS = [(1084, (.22, -4.5, 1.86), (-.14, .2, 1.34), 43), (1099, (.0, -4.2, 1.74), (-.14, .2, 1.38), 43), (1112, (-.06, -2.7, 1.52), (-.12, .1, 1.40), 43), (1136, (-.06, -2.05, 1.50), (-.06, 0, 1.42), 43), (1152, (-.05, -2.2, 1.52), (-.04, 0, 1.38), 43), (1170, (-.02, -4.5, 1.82), (-.02, .2, 1.20), 43), (1186, (-.03, -4.75, 1.92), (-.04, .2, 1.06), 43), (1213, (-.03, -4.55, 1.84), (-.04, .2, 1.02), 43)]
KICKS += [(UP + 1, .4), (FANCY + 12, .5)]
def anim(f):
    C.ARM_L = .27; [show(o, 0) for o in (*S1, *S2)]
    for g, t in BL: g.scale = (.30 * (1 + .10 * math.sin(f * .21 + t)),) * 3
    # ---- the seller pulls the cord, the bell goes up
    k = fade(f, UP - 6, UP + 6); k = k + .03 * bump(f, UP + 8, 4); BEL.location = (PX, 0, PZ - .012 + 2.08 * k); BEL.rotation_euler = (0, .03 * math.sin(f * .4) * k * math.exp(-max(0, f - UP) / 14), 0); show(BEL, 1); top = BEL.location.z + 1.075; CO1.set([(PX, 0, top), (PX, 0, TOPZ)]); CO2.set([(PX, 0, TOPZ + .09), (SX + .30, SY - .22, TOPZ + .09)])
    hz = lerp(1.42, .86, fade(f, UP - 6, UP + 5)); hz = lerp(hz, .98, fade(f, UP + 12, UP + 20)); cx, cy = SX + .30, SY - .22; HR_ = V((cx, cy, hz)); CO3.set([(cx, cy, TOPZ), (cx, cy, hz + .3), (cx, cy, hz), (cx + .01, cy, hz - .12), (cx + .03, cy - .01, hz - .26), (cx + .02, cy - .02, hz - .40)])
    pt = fade(f, UP + 14, UP + 20); hold = HR_ + V((0, -.012, 0)); al2 = V((SX + .24, SY - .16, .70)).lerp(V((SX + .42, SY - .26, 1.12)), pt * (1 - fade(f, 1150, 1158)))
    SE.at(SX, SY, 16); SE.pose(f, pick(f, "ip_sly", (UP - 2, "ck_strain"), (UP + 5, "dl_joy"), (1140, "smug"), (FANCY - 2, "cc_teeth"), (GASP + 4, "dl_wink")), armL=hold, armR=V((SX - .22, SY - .08, .60)).lerp(V((SX - .30, SY - .24, 1.10 + .03 * math.sin(f * .4))), fade(f, FANCY - 4, FANCY + 2)), lean=.10 * bump(f, UP, 8), bob=-.05 * bump(f, UP + 1, 7), head_yaw=.18 * (1 - fade(f, 1150, 1160)), head_tilt=.06 * math.sin(f * .12), squash=1 - .03 * bump(f, UP + 2, 5))
    # ---- the star of the market
    lw = fade(f, GLA + 1, GLA + 7) * (1 - fade(f, BACK - 5, BACK)); tch = fade(f, GLA - 7, GLA) * (1 - fade(f, BACK + 1, BACK + 7)); tap = fade(f, WAIT - 3, WAIT + 2) * (1 - fade(f, FANCY + 4, FANCY + 9)); PC.gl.location = (0, -.012 * lw, .605 - .105 * lw); PC.gl.rotation_euler = (.10 * lw, 0, 0); up = fade(f, FANCY + 6, FANCY + 12)
    ex = pick(f, "smug", (GLA, "ip_sly"), (WINK, "dl_wink"), (WINK + 11, "ip_sly"), (BACK, "smug"), (FANCY + 6, "cc_teeth")); PC.pose(f, PX, 0, 8 * math.sin(f * .06), ex, z=PZ + hop(f, FANCY + 6, .05, 8), k=.62, aL="hip" if tch < .01 else tuple(V((.21, -.12, .52)).lerp(V((.175, -.30, .215 + .625 - .105 * lw - .02)), tch)), aR="hip", tilt=.07 * math.sin(f * .10) + .06 * bump(f, WINK + 4, 9), lag=.12 * math.sin(f * .15), legs=((.10, -.02, 0), (-.088, -.03 * tap, .035 * tap * max(0, math.sin(f * .75)))), sq=1 + .03 * bump(f, UP + 6, 5) - .06 * bump(f, FANCY + 15, 3), flutter=1.2)
    show(SPO, .95 * fade(f, UP - 2, UP + 8)); halo(S1, f, UP + 5, (PX, .30, PZ + .66), .42, .74, .095, 24); halo(S2, f, WINK, (PX + .16, -.20, PZ + .62), .22, .34, .06, 14, 10, 80)
    # ---- the price rolls down, and on, and on
    L = .05 + 1.87 * clamp((f - FANCY) / 17) ** 1.25 if f >= FANCY else .05; TAG.shape(tagshape(L))
    # ---- two customers
    g_ = fade(f, GASP, GASP + 4); w = .03 * math.sin(f * .8); st = fade(f, 1150, 1160)
    for a, x, y, yw, fs, i in ((LA, .84, .50, -30, ("ck_awe", "rm_adore", "pt_scream", "bs_gape"), 0), (GU, .44, 1.12, -20, ("smile", "ck_awe", "shock", "pt_fear"), 1)):
        if i and f < 1168:      # the guest strolls in behind the others once the lens has pulled back
            Go([(1.75, y), (x, y)], 1144, 1166, .30).go(a, f, -80, yw, expr=pick(f, "smile", (1156, "ck_awe")), armL=(.20, -.10, .58), armR=(-.20, -.10, .58), look=0); continue
        a.at(x, y, yw); a.pose(f, pick(f, fs[0], (UP + 4 + i, fs[1]), (GASP + 2 * i, fs[2]), (1203 + i, fs[3])), armL=(lerp(.20, .33, g_), lerp(-.10, -.18, g_), lerp(.58, 1.02, g_) + w * g_), armR=(-lerp(.20, .33, g_), lerp(-.10, -.18, g_), lerp(.58, 1.02, g_) - w * g_), head_nod=-.10 - .12 * g_, lean=.08 * st * (1 - g_) - .10 * bump(f, GASP + 3, 6), bob=.05 * bump(f, GASP + 3, 5), squash=1 + .07 * bump(f, GASP + 3, 4), head_tilt=.05 * math.sin(f * .13 + i))
    camk(f, KS, 9, V((PX, .1, 1.2)))
run2(anim)
