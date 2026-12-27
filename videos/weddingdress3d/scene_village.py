# The village long ago, 179-358. "For a long time, most brides just wore their best dress. And then they wore it again. To church! To parties!"
# One long set, one camera that travels from the wedding path to the geese, the church door and the dance; the same bride in the same dress is at every stop.
import os; os.environ["BLIGHT"] = "village"
from wkit import *; from wkit import _em, _hull
F0, F1 = 179, 358; LONG, BEST, DRESS, AGAIN, CHURCH, PARTY = 184, 243, 252, 292, 311, 335
XG, XC_, XP = 4.3, 8.7, 13.2
# ---------------- ground, hills, houses
def meadow(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#84c44e"); r = random.Random(3)
    for i in range(5): x = r.uniform(0, w); d.ellipse((x - 200, r.uniform(0, h) - 120, x + 200, r.uniform(0, h) + 120), fill="#7cbc48") if False else None
    for i in range(80): x, y = r.uniform(.03, .97) * w, r.uniform(.03, .97) * h; d.line((x, y, x + 7, y - 20), fill="#5a9a38", width=6); d.line((x + 12, y, x + 13, y - 24), fill="#5a9a38", width=6)
    for i in range(14): x, y = r.uniform(.04, .96) * w, r.uniform(.04, .96) * h; c = r.choice(("#ffffff", "#ffd23f", "#ff9ac0")); [d.ellipse((x + 9 * math.cos(a) - 7, y + 9 * math.sin(a) - 7, x + 9 * math.cos(a) + 7, y + 9 * math.sin(a) + 7), fill=c) for a in (0, 1.6, 3.1, 4.7)]; d.ellipse((x - 5, y - 5, x + 5, y + 5), fill="#ff9a2a")
def path(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#f0cf9c"); r = random.Random(5)
    for i in range(34): x, y, a = r.uniform(.06, .94) * w, r.uniform(.10, .90) * h, r.uniform(16, 40); d.ellipse((x - a, y - a * .6, x + a, y + a * .6), fill=r.choice(("#e2ba84", "#f8dfb4", "#dcb07c")))
wb("mead", 60, 40, .1, (7, 14, -.05), wt("mead", tex("wd_mead", (1400, 1400), meadow)), 4., c="noline")
G = [[V((-9 + .5 * i, y0 + (.10 * math.sin(i * .9) + .07 * math.sin(i * .37)) * s, .012)) for i in range(70)] for s, y0 in ((1, 1.05), (0, .0), (-1, -1.25))]; o = grid_obj("path", G, wt("path", tex("wd_path", (1400, 700), path)), ol=0); u = o.data.uv_layers.new(name="UVMap")
for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = (c.x / 4.6, (c.y + 1.4) / 2.6)
if o.data.polygons[0].normal.z < 0: o.data.flip_normals()
xs = [-26 + .9 * i for i in range(74)]; strip("vh1", 17, xs, lambda x: 2.4 + .8 * math.sin(x * .33 + 1) + .3 * math.sin(x * .8), wm("vh1", "#6fb85a", shade=(.56, .58, .78)), .03, 4); strip("vh2", 27, xs, lambda x: 5.4 + 1.4 * math.sin(x * .2 + 3), wm("vh2", "#6aa8c8", shade=(.66, .66, .90)), .04, 5)
for i, (x, y, z, k) in enumerate(((-6, 34, 13, 2.4), (3.5, 36, 15.5, 2.6), (13, 34, 13, 2.2), (22, 35, 15.5, 2.6), (30, 34, 12.5, 2.2))): cloud(f"cl{i}", (x, y, z), k)
for i, (x, y, w, fl, c, t, r_, dc, sd) in enumerate(((-4.3, 7.4, 2.7, 1, "#ffd9a0", "#8a4a34", "#d8583f", "#2f8f8a", 1), (-.9, 8.6, 2.8, 1, "#fff0d0", "#7a4632", "#c84a4a", "#3f6fc0", 2), (2.7, 7.8, 2.7, 1, "#f6b8a0", "#8a4a34", "#6a5aa8", "#2f8f5a", 3), (13.4, 7.4, 3.0, 1, "#ffe08a", "#7a4632", "#d8583f", "#c8323f", 4), (17.2, 8.0, 2.7, 1, "#a8d8d0", "#8a4a34", "#c84a4a", "#7a3f8a", 5))): oldhouse(f"vs{i}", x, y, w, fl, c, t, r_, dc, 2, sd)
BELL = church(XC_, 3.4, .84)
for i, (x, y, k, c) in enumerate(((-6.6, 9, 1.5, "#4f9f52"), (.95, 11, 1.7, "#6fae4a"), (5.3, 9.6, 1.6, "#4f9f52"), (6.3, 6.8, 1.15, "#6fae4a"), (11.0, 6.2, 1.2, "#4f9f52"), (10.6, 11, 1.7, "#6fae4a"), (15.4, 10.5, 1.8, "#4f9f52"), (19.8, 9, 1.6, "#6fae4a"))): tree(f"vt{i}", x, y, k, c)
def fence(n, x0, x1, y):
    m = wm("fence", "#fff2e0", shade=(.74, .70, .90)); k = int((x1 - x0) / .32); [CK.prism(f"{n}{i}", [(x0 + .32 * i - .055, .06), (x0 + .32 * i + .055, .06), (x0 + .32 * i + .055, .62), (x0 + .32 * i, .72), (x0 + .32 * i - .055, .62)], y, .035, m, None, .010) for i in range(k + 1)]; [hb(f"{n}r{z}", x1 - x0 + .2, .035, .06, ((x0 + x1) / 2, y + .028, z), m, .008, .009) for z in (.24, .48)]
fence("fa", -3.4, 1.75, 2.25); fence("fb", 5.6, 6.7, 2.25); fence("fc", 14.9, 18.5, 2.6)
for i, (x, y, c) in enumerate(((-2.6, 1.85, 0), (-1.7, 1.9, 1), (-.9, 1.8, 2), (.95, 1.9, 0), (1.6, 1.8, 1), (6.0, 1.9, 2), (7.35, 2.6, 0), (10.05, 2.6, 1), (15.4, 2.2, 2), (16.4, 2.1, 0))):
    blob(f"bs{i}", [((-.16, 0, .14), (.17, .14, .16), O_), ((.15, .02, .13), (.18, .14, .15), O_), ((0, 0, .24), (.17, .14, .17), O_)], wm("leaf4fae5a", "#4fae5a", shade=(.52, .58, .74)), .012, None).location = (x, y, 0); [ell_(f"bf{i}{k}", (.045,) * 3, (x + a, y - .13 + .02 * abs(k - 2), z), wm("fl" + q[1:], q), .007, None, None, 12, 8) for k, (a, z) in enumerate(((-.22, .20), (-.09, .30), (.04, .20), (.17, .27), (.03, .38))) for q in [("#ff7fa8", "#ffd23f", "#ffffff")[c]]]
# goose pond
q = blob("pondr", [((0, 0, 0), (1.35, .62, .030), O_), ((.7, .15, 0), (.9, .5, .029), O_)], wm("sand", "#e8c890"), .012, None); q.location = (XG + .35, 2.55, 0); q = blob("pond", [((0, 0, 0), (1.22, .52, .036), O_), ((.7, .15, 0), (.78, .40, .035), O_)], wm("water", "#4fb8ec", gloss=.5), 0, None); q.location = (XG + .35, 2.55, .008)
# dance floor with posts, lanterns, barrel
def planks(d, S):
    w, h = S; n = 7; r = random.Random(1)
    for i in range(n): d.rectangle((0, i * h / n, w, (i + 1) * h / n), fill=r.choice(("#e0a062", "#d89456", "#e8ae70")), outline="#9a5a34", width=7); x = r.uniform(.15, .85) * w; d.line((x, i * h / n, x, (i + 1) * h / n), fill="#9a5a34", width=7)
hb("deck", 4.6, 3.6, .10, (XP + .1, .75, .02), wm("deck", "#c8844a"), .02, .014); q = wb("deckt", 4.5, 3.5, .02, (XP + .1, .75, .072), wt("deck", tex("wd_deck", (1000, 800), planks)), 2.2, c="noline"); DZ = .082
for i, (x, y) in enumerate(((XP - 1.9, 2.25), (XP + 2.1, 2.25), (XP - 1.9, -.75), (XP + 2.1, -.75))): lth(f"po{i}", [(0, 0), (.06, 0), (.05, 2.75), (.09, 2.80), (0, 2.90)], wm("post", "#a8603a"), (x, y, .05), .012, None, 14) if y > 0 else None
LNC = ("#ffd23f", "#ff8a5a", "#ff7fa8", "#8fe0c8", "#ffe9a0"); LN = []
for j, (a, b, s_) in enumerate((((XP - 1.9, 2.25, 2.85), (XP + 2.1, 2.25, 2.85), .32), ((XP - 1.9, 2.25, 2.85), (XP + 4.6, .4, 3.3), .45), ((XP + 2.1, 2.25, 2.85), (XP - 3.2, .5, 3.3), .45))):
    L_ = sagline(a, b, s_, 24); tubeobj(f"ls{j}", L_, .010, INKT, 0).visible_shadow = False; LN += [lantern(f"la{j}{i}", tuple(L_[3 + 4 * i] - V((0, 0, .17))), LNC[(i + j) % 5]) for i in range(5)]
lth("cask", [(0, 0), (.24, 0), (.31, .22), (.33, .36), (.31, .50), (.24, .72), (0, .70)], wm("cask", "#c07a42"), (XP + 1.30, 1.45, .06), .012, None, 28); [lth(f"caskh{i}", [(r - .01, z), (r + .014, z), (r + .014, z + .05), (r - .01, z + .05)], wm("iron", "#6a6488"), (XP + 1.30, 1.45, .06), .006, None, 28) for i, (r, z) in enumerate(((.290, .13), (.290, .54)))]
finish_uv()
# ---------------- cast
CB, TB = "#e8386a", "#ffd23f"
def hero(n): a = woman(n, CB, "#8a4a26", 5, TB, "#fff0c8", "part", .96, collar=True, nu=60); wreath(a.ch, .60, 1.12, 9, "#ffffff", "#ffb52e") if n == "h0" else None; ribbon(a.ch); return a
def ribbon(ch): [ell_(f"{ch.name}_rb{s}", (.060, .026, .038), (s * .055, .19, .12), wm("g" + CB[1:], CB), .007, ch.head, (0, s * .3, 0)) for s in (-1, 1)]
H0, H1, H2, H3 = [hero(f"h{i}") for i in range(4)]
W1 = woman("w1", "#2f9f6a", "#d9843a", 8, "#fff0c8", "#ffb52e", "bun", .96, nu=60); W2 = woman("w2", "#3f6fe0", "#33262e", 12, "#ffc23a", "#ffe08a", "part", .96, nu=60); wreath(W1.ch, .60, 1.16, 9, "#ffd23f", "#ff8a3a"); wreath(W2.ch, .60, 1.12, 9, "#ffb0c8", "#ffd23f")
GM = groom("gm", 9, "#2f8a7a"); GD = woman("gd", "#8a5bd8", "#d8d0dc", 14, "#ffe08a", "#ffe08a", "part", .92, .94, nu=54); VI = Act(Char("vic", shirt="#3a3350", hair="#c8c0cc", hair_style="mop"), 10); FI = Act(Char("fid", shirt="#ff8a3a", hair="#6a3a24"), 17); buttons(FI.ch); peak_cap(FI.ch, "#2f6fc0", "#ffd23f", "#1f3f80", brass=False); FD, BW = fiddle()
cl = lathe("vicc", [(.10, .175), (.132, .165), (.136, .135), (.10, .130)], wm("ruf", "#fffaf0"), "noline", 30); cl.scale.y = .9; cl.parent = VI.ch.torso; _hull(cl, .005, taper=0)
GE = [Goose(f"go{i}", (1.0, .92, 1.05, .85)[i], "#ffffff" if i != 2 else "#c8b8b0") for i in range(4)]; CORN = [ell_(f"cn{i}", (.013, .012, .015), (0, 0, 0), wm("corn", "#ffc21f"), .004, None, None, 10, 6) for i in range(26)]
def book(n, col):
    e = _em(n)
    for s in (-1, 1): hb(f"{n}c{s}", .13, .018, .17, (s * .062, .012, 0), wm("bk" + col[1:], col), .004, .006, e, (0, 0, s * .28)); hb(f"{n}p{s}", .112, .020, .150, (s * .058, -.006, 0), wm("page", "#fff8e8"), .003, .003, e, (0, 0, s * .28))
    e.rotation_euler = (-.5, 0, 0); return e
BK = [book("hy1", "#c8323f"), book("hy2", "#3f5fb0")]; PT = petals(26, "vp"); NT = [note(f"n{i}", c) for i, c in enumerate(("#ffffff", "#ffe04a", "#ffffff", "#ffb0c8"))]; ST = stars(8)
BA = _em("bag"); blob("bagb", [((0, 0, 0), (.085, .065, .10), O_)], wm("bagm", "#e8b878"), .008, BA); lth("bagr", [(.05, .075), (.075, .11), (.065, .11), (.04, .075)], wm("bagm", "#e8b878"), (0, 0, 0), .006, BA, 20)
PATH = [(166, (-1.6, -4.7, 1.55), (-.45, .3, 1.22), 45), (190, (-1.05, -4.6, 1.42), (-.22, .2, 1.12), 45), (218, (-.35, -4.35, 1.25), (-.02, .1, 1.02), 45), (246, (.25, -3.95, 1.12), (.06, .1, .96), 45), (262, (.75, -4.0, 1.12), (.40, .1, .95), 45), (276, (3.15, -4.3, 1.20), (3.35, .3, .93), 45), (287, (4.35, -4.05, 1.12), (4.20, .3, .86), 45), (297, (5.1, -4.05, 1.12), (4.75, .3, .90), 45), (308, (8.35, -4.55, 1.05), (8.45, .3, 1.20), 45), (319, (8.95, -4.35, 1.02), (8.78, .3, 1.20), 45), (329, (11.8, -4.4, 1.15), (12.0, .3, 1.18), 45), (338, (13.05, -4.2, 1.18), (13.1, .3, 1.10), 45), (352, (13.75, -3.95, 1.12), (13.3, .3, 1.08), 45), (372, (14.6, -3.7, 1.15), (13.4, .3, 1.08), 45)]
def row(f):
    """three brides come down the path arm-swinging, stop and show their best dresses"""
    u = clamp((f - 176) / 54); e = u + .22 * u * (1 - u) * 0; D = 1.75; e = 1 - (1 - u) ** 1.6; d = D * e; m = 1 - ss((f - 222) / 8)
    for i, (a, x, y, t0, ex) in enumerate(((W1, -.76, .35, 240, "happy"), (W2, .82, .42, 246, "grin"), (H0, .03, -.05, 236, "rm_adore"))):
        w = math.sin(f * .15 + 2 * i); yy = y + D - d; yaw = spin(f, t0, t0 + 18, 1); s = spinv(f, t0, t0 + 18) / 30; sh = ss((f - t0 + 2) / 6); cu = bump(f, DRESS + 8 + 2 * i, 8); aL, aR = V((.27, -.04 + .05 * w, .60)), V((-.27, -.04 - .05 * w, .60)); aL = aL.lerp(V((.46, -.08, .62 + .05 * s)), sh); aR = aR.lerp(V((-.46, -.08, .62 + .05 * s)), sh)
        steps(a, f, x, yy, yaw + (4 * w) * (1 - sh), d, m, expr=ex if f < 232 else "dl_joy" if i == 2 else "tn_glad" if i == 1 else "laugh", armL=tuple(aL), armR=tuple(aR), head_tilt=.06 * w, head_yaw=(-.18, .18, 0)[i if i < 2 else 2] * (1 if i == 0 else -1) * 0 + (.20, -.20, .0)[i] * (1 - sh), twist=-.55 * s, flare=.05 * sh + .22 * s, squash=1 - .07 * cu, nb=True)
def geese(f):
    a = H1; w = math.sin(f * .16); th = ss((f - 282) / 5) - ss((f - 289) / 3); a.at(XG - .32, .30, 26); hand = V((.34, -.20, .84)).lerp(V((.12, -.28, .74)), clamp(th)) if f < 289 else V((.42, -.22, .92)).lerp(V((.36, -.20, .82)), ss((f - 292) / 8))
    a.pose(f, "smile" if f < 286 else "dl_joy", armL=tuple(hand), armR=(-.10, -.27, .74), head_yaw=.25, head_nod=.20, head_tilt=.06 * w, lean=.05); a.cloth(sway=(.03 * w, 0), lean=.05); bpy.context.view_layer.update(); BA.location = a.ch.hand_world("R") + V((.02, -.03, -.09)); show(BA)
    for i, g in enumerate(GE):
        x, y, yw = ((XG + .62, -.42, -62), (XG + 1.02, .12, -78), (XG + .20, -.72, -20), (XG + .98, .82, -70))[i]; n = ss((f - 291 - 1.5 * i) / 4); pk = n * (.80 + .20 * math.cos((f - 291) * .9 + i * 2)); r = 1 - ss((f - 262) / (20 + 2 * i)); g.pose(f, x + 1.0 * r, y + .12 * r, yw, pk, ss((288 - f) / 8) * (r > 0.001), 1.0 * r, hop=.05 * bump(f, 287 + i, 4))
    h = wpt(a, (.40, -.22, .92))
    for i, o in enumerate(CORN):
        r = random.Random(i); t = f - 287 - r.uniform(0, 3); e = V((XG + r.uniform(.22, .62), r.uniform(-.55, .25), .012)); T_ = 9; u = t / T_
        if t <= 0: show(o, 0); continue
        p = h.lerp(e, min(u, 1)) + V((0, 0, .8 * u * (1 - u) if u < 1 else 0)); o.location = p; show(o, 1)
def churchs(f):
    w = math.sin(f * .2); BELL.rotation_euler = (0, .55 * math.sin((f - 300) * .30), 0); op = lambda k: ("bs_want", "tn_awe", "ck_awe")[int((f + 3 * k) // 7) % 3] if f > 303 else "happy"
    for i, (a, x, y, yw, b) in enumerate(((H2, XC_ - .16, .05, 8, BK[0]), (GD, XC_ + .66, .32, -14, BK[1]))):
        a.at(x, y, yw); a.pose(f, op(i), nb=True, armL=(.085, -.30, .83), armR=(-.085, -.30, .83), head_tilt=.10 * math.sin(f * .22 + i), head_nod=-.10 * bump(f, CHURCH + 2, 9)); a.cloth(sway=(.02 * w, 0)); k = a.ch.scale; b.location = wpt(a, (0, -.335, .855)); b.rotation_euler = (-.55, 0, D2(yw)); b.scale = (k,) * 3
    VI.at(XC_ - .92, .60, 24); VI.pose(f, "laugh" if f > 306 else "smile", armL=(.24, -.24, .86 + .07 * math.sin(f * .42)), armR=(-.24, -.22, .88 - .07 * math.sin(f * .42)), head_tilt=.06 * w)
    for i, o in enumerate(NT): t = (f - 303 - 5 * i) / 26; o.location = (XC_ + (-.52, .28, 1.05, -.1)[i] + .06 * math.sin(f * .3 + i), .75, 1.45 + .75 * t); o.rotation_euler = (0, .2 * math.sin(f * .25 + i), 0); show(o, .95 * math.sin(math.pi * clamp(t)) ** .5 if 0 < t < 1 else 0)
def party(f):
    th = (f - 318) * .135; c = V((XP + .02, .15, DZ)); R = .32; d = V((math.cos(th), math.sin(th), 0)); p1, p2 = c + d * R, c - d * R; y1 = math.degrees(math.atan2(-d.x, d.y)); hp = abs(math.sin(f * .31)); st = lambda s: tuple((sx * .085, 0, .05 * max(0, math.sin(f * .31 + (0 if sx * s > 0 else math.pi)))) for sx in (1, -1))
    H3.at(p1.x, p1.y, y1, DZ); H3.pose(f, "dl_joy", nb=True, armL=(.16, -R + .005, .94), armR=(-.16, -R + .005, .94), legs=st(1), bob=.02 * hp, head_tilt=.10 * math.sin(f * .16)); H3.cloth(twist=-.25, flare=.05, sway=(-.09, .05)); GM.at(p2.x, p2.y, y1 + 180, DZ); GM.pose(f, "laugh", nb=True, armL=(.16, -R + .005, .94), armR=(-.16, -R + .005, .94), legs=st(-1), bob=.02 * hp, head_tilt=-.08 * math.sin(f * .16))
    a = FI; a.at(XP - 1.12, 1.15, 26, DZ); bw = .11 * math.sin(f * .75); a.pose(f, "happy", nb=True, armL=(.34, -.22, .92), armR=tuple(V((.02 - .10, -.34, .86)) + V((-.10 - bw * .7, 0, -bw * .45))), head_tilt=.16, bob=.012 * hp, head_yaw=.12); bpy.context.view_layer.update(); M = a.ch.root.matrix_world
    ax = V((.80, -.16, .10)).normalized(); FD.location = M @ V((.115, -.205, .905)); FD.rotation_euler = (M.to_3x3() @ Matrix((ax.cross(V((0, 1, 0))).normalized(), V((0, 1, 0)), ax)).transposed()).to_euler(); h = a.ch.hand_world("R"); v = (M.to_3x3() @ V((.62, 0, .62))).normalized(); BW.location = h + v * .20 + (M.to_3x3() @ V((0, -.01, 0))); BW.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    for i, o in enumerate(LN): o.scale = (1, 1, 1)
def anim(f):
    [show(o, 0) for o in ST]; A_ = f < 274; [vis(a.ch.root, A_) for a in (H0, W1, W2)]; row(f) if A_ else None; [a.pose(f, "smile") for a in ()]
    geese(f); churchs(f); party(f); rain(PT, f, -1.6, 1.9, .9, 2.4, 3.6, .02, 0, 3); burst(ST, f, DRESS, V((.05, .42, .95)), .60, .95, .085, 16) if f > 250 else None
    glide(f, PATH, 0, 8, V((gpos(f, PATH)[3], .1, 1.)))
KICKS += [(AGAIN, .25), (CHURCH + 1, .25), (PARTY, .3)]
if __name__ == "__main__": run2(anim)
