# 1121-1345 "Then somebody put them in a bag, and nobody ever ate just one again. So next time someone tells you that story, crunch really loud! And say: ..."
# A bag drops in front of a couch; one hand takes one chip, then ten hands dive in. The camera glides on to the party: somebody tells the legend (bubble with steam and crown), a kid crunches so loud that the picture shakes and the bubble bursts; the kid's last chip goes to the lens and is the giant chip of frame 1346 (scene_stage).
import os; os.environ["BLIGHT"] = "sofa"
from pkit import *; from pkit import _em, _hull, _cyl, _solid
WY = 1.95; HX = 3.25          # HX = where the kid stands
# ================================================================ room
def wp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#5a4ac8")
    for i in range(8):
        for j in range(8): x, y = (i + .5 * (j % 2) + .25) * w / 8, (j + .5) * h / 8; q = 17; d.polygon([(x, y - q), (x + q * .7, y), (x, y + q), (x - q * .7, y)], fill=("#ffc84a", "#8a7af0")[(i + j) % 2])
o = T.box("wall", (13, .15, 4.6), (1.7, WY + .075, 2.3), tn("co_w", "#ffffff", tex=tex("co_wp", (1024, 1024), wp)), c="noline"); T.uv_box(o, 1.5); floor("fl", -4.8, 8.2, -6, WY + .1, woodtex("cofl", "#e09a58", "#9a5a40", 8, False), 1.6)
TRM = mk("cotr", "#fff4e4", shade=(.76, .70, .90)); ib("sk", 13, .10, .15, (1.7, WY - .02, .065), TRM, .012, .008); ib("cn", 13, .16, .14, (1.7, WY - .05, 3.9), TRM, .02, .009)
rugell("r1", .0, -.10, 1.55, .95, ((1, "#ff8a4a"), (.93, "#ffe2a0"), (.86, "#ff6a5a"), (.56, "#ffb03a"))); rugell("r2", HX, -.05, 1.25, .85, ((1, "#2fb0a8"), (.93, "#c8f0d8"), (.86, "#38c0b0")))
def night(d, S):
    w, h = S; gradient(d, S, "#1a1a5a", "#4a3a9a", "#c86aa0"); R = random.Random(4); d.ellipse((w * .66, h * .10, w * .84, h * .10 + w * .18), fill="#fff2b8"); [d.ellipse((x - 3, y - 3, x + 3, y + 3), fill="#fff8d8") for x, y in [(R.uniform(0, w), R.uniform(0, h * .5)) for _ in range(26)]]
    x = 0
    while x < w: q = R.uniform(70, 130); t = h * R.uniform(.48, .74); d.rectangle((x, t, x + q, h), fill=R.choice(("#2a2468", "#342a78", "#241e5a"))); [d.rectangle((x + 14 + 26 * i, t + 18 + 34 * j, x + 28 + 26 * i, t + 36 + 34 * j), fill="#ffd86a") for i in range(int((q - 20) / 26)) for j in range(9) if R.random() < .5]; x += q
window("wn", .0, 2.18, 1.50, 1.15, WY, tex("co_night", (1100, 840), night), TRM, 1.2, 1, 1)
for s in (-1, 1): cloth(f"cu{s}", s * .98 - .20, s * .98 + .20, WY - .20, .86, 3.05, 3, .036, mk("cocu", "#ff5f7e", shade=(.70, .48, .70)), .009)
hrod("cur", V((-1.32, WY - .20, 3.08)), V((1.32, WY - .20, 3.08)), .024, GOLD, .006)
# pictures on strings: they swing when the crunch comes
def frm(n, x, z, w, h, fn, c): e = _em(n); e.location = (x, WY - .035, z + h / 2 + .20); ib(n + "f", w + .10, .05, h + .10, (0, 0, -.20 - h / 2), mk("cof" + c[1:], c), .012, .008, e); picture(n + "p", tex("co_" + n, (int(w * 1000), int(h * 1000)), fn), w, h, (0, -.036, -.20 - h / 2), e, d=.008); [ir(n + f"s{s}", (0, 0, 0), (s * w * .36, 0, -.16), .006, INKT, 0, e) for s in (-1, 1)]; T.ell(n + "k", (.018,) * 3, (x, WY - .035, z + h / 2 + .20), GOLD, c="noline", seg=12, rings=8); return e
FM_ = [frm("f1", 1.78, 2.28, .52, .62, lambda d, S: (d.rectangle((0, 0, *S), fill="#ffd86a"), d.ellipse((S[0] * .18, S[1] * .20, S[0] * .82, S[1] * .72), fill="#ff6a5a"), d.ellipse((S[0] * .32, S[1] * .32, S[0] * .68, S[1] * .60), fill="#fff4d8")), "#2fb0a8"), frm("f2", 2.52, 2.62, .50, .40, lambda d, S: (gradient(d, S, "#8ae0ff", "#fff0c0"), d.polygon([(0, S[1]), (S[0] * .35, S[1] * .3), (S[0] * .7, S[1])], fill="#4ab878"), d.polygon([(S[0] * .4, S[1]), (S[0] * .75, S[1] * .42), (S[0], S[1] * .8), (S[0], S[1])], fill="#3a9a8a")), "#ffb52e"), frm("f3", 4.10, 2.40, .54, .54, lambda d, S: (d.rectangle((0, 0, *S), fill="#ff8ab0"), [d.ellipse((S[0] * x - 60, S[1] * y - 60, S[0] * x + 60, S[1] * y + 60), fill=c) for x, y, c in ((.3, .3, "#fff0d0"), (.7, .35, "#5a4ac8"), (.5, .72, "#ffd23f"))]), "#ff8a2a")]
# sofa, low table, lamp, shelf, plants
SO, SO2 = mk("coso", "#2fa8c8", shade=(.56, .54, .76)), mk("coso2", "#48c0dc", shade=(.58, .56, .78)); SY = 1.12; ib("sob", 2.30, .26, .92, (0, SY + .36, .47), SO, .08, .011); ib("sos", 2.20, .78, .22, (0, SY - .02, .17), SO, .05, .011); [ib(f"soc{i}", .70, .66, .15, (-.72 + .72 * i, SY - .06, .335), SO2, .05, .009) for i in range(3)]; [ib(f"soa{i}", .22, .80, .58, (s * 1.20, SY - .02, .31), SO, .07, .011) for i, s in enumerate((-1, 1))]
TZ = .42; TY = .46; PY = .93; ib("tt", 1.30, .52, .05, (0, TY, TZ - .025), WOODL, .016, .010); [ir(f"tl{a}{b}", (a * .54, TY + b * .18, TZ - .04), (a * .60, TY + b * .22, -.02), .026, WOODK, .008) for a in (-1, 1) for b in (-1, 1)]
pendant("pn", (0, .15, 2.72), 2.2, "#ffb52e", 1.1); PN2 = pendant("pn2", (HX, .35, 2.86), 2.0, "#ff6a5a", 1.0); pot("pt", (-1.62, 1.35, 0), 2.0, "#ffb52e", "#3ab868", 11, 5); pot("pt2", (HX + 1.30, 1.45, 0), 2.1, "#ff6a5a", "#3ab868", 11, 8)
ib("sh", 1.30, .34, .06, (HX + .1, WY - .20, .78), WOODL, .012, .009); [ib(f"shl{s}", .06, .30, .76, (HX + .1 + s * .58, WY - .20, .38), WOODK, .010, .008) for s in (-1, 1)]; books("bk", HX - .48, HX + .0, WY - .20, .81, ("#ff6a5a", "#ffd23f", "#48c0dc", "#fff0d8", "#8a5cf0"), 3, .20, (.20, .30)); q = lth("lmb", [(0, 0), (.09, 0), (.05, .05), (.02, .10), (.02, .24), (0, .24)], GOLD, (HX + .50, WY - .22, .812), .007); lth("lms", [(.09, .32), (.20, .14), (.19, .14), (.08, .315)], T.toon("pc_shade", "#fff0c0", shadow=(.95, .80, .6)), (HX + .50, WY - .22, .86), .008, None, 30); glow("lmg", (HX + .50, WY - .46, 1.10), .55, "#ffd070", .45)
fn = lambda u, a, b, s: V(a).lerp(V(b), u) - V((0, 0, 4 * s * u * (1 - u))); GA, GB = (1.55, WY - .28, 3.40), (5.2, WY - .28, 3.40); tubeobj("gar", [fn(i / 40, GA, GB, .30) for i in range(41)], .010, INKT, 0); PNN = []
for i in range(13): p = fn((i + .5) / 13, GA, GB, .30); c = ("#ff5f7e", "#ffd23f", "#48c0dc", "#6fd06a")[i % 4]; bm = bmesh.new(); vs = [bm.verts.new(q) for q in ((-.10, 0, 0), (.10, 0, 0), (0, 0, -.22))]; bm.faces.new((vs[0], vs[2], vs[1])); o = T.mesh_obj(f"pen{i}", bm, mk("cop" + c[1:], c), "noline", smooth=False); _solid(o, .012); _hull(o, .008, taper=0); o.location = p + V((0, -.012, -.004)); PNN.append(o)
BLN = []
for i, (x, y, z, c) in enumerate(((HX - 1.08, 1.15, 2.30, "#ff5f7e"), (HX + .92, 1.25, 2.42, "#ffd23f"), (HX + 1.18, 1.05, 2.12, "#48c0dc"))): e = _em(f"bl{i}"); e.location = (x, y, 0); o = T.ell(f"blb{i}", (.17, .17, .205), (0, 0, z), mk("cob" + c[1:], c, gloss=.6), c="noline", seg=28, rings=20); A(e, o, .009); A(e, lathe(f"blk{i}", [(0, 0), (.030, -.03), (0, -.03)], mk("cob" + c[1:], c), "noline", 12), .005); bpy.data.objects[f"blk{i}"].location = (0, 0, z - .200); q = tubeobj(f"bls{i}", [V((.02 * math.sin(k * .8), 0, z - .22 - (z - .20) * k / 12)) for k in range(13)], .006, INKT, 0); q.parent = e; BLN.append(e)
# ================================================================ the bag: shiny, a big painted chip, no words
def bagp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ff2f6a"); [d.polygon([(w * .5, h * .52), (w * .5 + 2000 * math.cos(a), h * .52 + 2000 * math.sin(a)), (w * .5 + 2000 * math.cos(a + .19), h * .52 + 2000 * math.sin(a + .19))], fill="#ff5a84") for a in [TAU * i / 16 for i in range(16)]]
    d.rectangle((0, 0, w, h * .10), fill="#ffd23f"); d.rectangle((0, h * .92, w, h), fill="#ffd23f"); X, Y = w * .5, h * .53; d.ellipse((X - 190, Y - 160, X + 190, Y + 160), fill="#5a1430"); d.ellipse((X - 178, Y - 148, X + 178, Y + 148), fill="#ffb02e"); d.ellipse((X - 150, Y - 122, X + 150, Y + 122), fill="#ffc84a"); [d.ellipse((X + a - 26, Y + b - 21, X + a + 26, Y + b + 21), fill="#ffe486") for a, b in ((-84, -44), (16, -78), (92, -22), (-30, 16), (54, 52), (-92, 50), (-10, 96))]
BGH = .44
def wid(t): return .150 + .020 * math.sin(math.pi * t) , .045 + .062 * math.sin(math.pi * (t * .86 + .12)) ** .8
def bagmesh():
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); n = 56; TS = [0, .02, .08, .18, .32, .48, .64, .78, .90, .97, 1.0]; G = []
    for j, t in enumerate(TS):
        wx, wy = wid(t); r = []
        for i in range(n): a = TAU * i / n; cx, cy = math.cos(a), math.sin(a); z = t * BGH + (.016 * (1 if i % 4 < 2 else -1) if j == len(TS) - 1 else 0); q = 1 + .025 * math.sin(a * 5 + t * 9) * math.sin(math.pi * t); r.append(bm.verts.new((wx * q * math.copysign(abs(cx) ** .75, cx), wy * q * math.copysign(abs(cy) ** .8, cy), z)))
        G.append(r)
    for j in range(len(TS) - 1):
        for i in range(n): bm.faces.new((G[j][i], G[j][(i + 1) % n], G[j + 1][(i + 1) % n], G[j + 1][i])).smooth = True
    bm.faces.new(G[0][::-1])
    for f in bm.faces:
        for l in f.loops: x, y, z = l.vert.co; l[uvl].uv = ((.5 + x / .36) if f.normal.y < .3 or True else 0, clamp(z / BGH))
    return bm
BG = _em("bag"); o = T.mesh_obj("bagm", bagmesh(), T.toon("co_bag", "#ffffff", tex=tex("co_bagp", (720, 900), bagp), shadow=(.66, .48, .70)), "noline"); _solid(o, .006); A(BG, o, .010); q = lathe("bagi", [(0, 0), (1, 0), (1, .004), (0, .004)], mk("cobi", "#7a1a40"), "noline", 40); q.scale = (.145, .075, 1); q.location = (0, 0, BGH * .74); q.parent = BG; q.visible_shadow = False
HP_ = chipheap("baghp", [((p[0], p[1], p[2]), r, e, k) for p, r, e, k in dome(.120, .055, .055, .052, 4, 13, .8)], BG); HP_.location = (0, 0, BGH * .80)
JC = [chip(f"jc{i}", i, .048) for i in range(5)]; PC = chip("pc", 1, .052); TC = [chip(f"tc{i}", i, .050) for i in range(12)]
# ================================================================ people
def man(n, shirt, hair, seed, **k): return Act(Char(n, shirt=shirt, hair=hair, **k), seed)
P0 = man("p0", "#ff8a1f", "#5a2f22", 3); P1 = man("p1", "#ffd23f", "#2b2430", 8); bun(P1.ch, "#2b2430"); P2 = man("p2", "#6fd06a", "#b0502c", 5, moustache=True); TE = man("te", "#ff4f6a", "#3a2a30", 6); tie(TE.ch, "#ffd23f"); LI = man("li", "#8a5cf0", "#d89a3a", 11); bun(LI.ch, "#d89a3a"); skirt(LI.ch, "#8a5cf0"); KD = kid("kd"); TL = Tale()
ARMS = [arm_(f"ar{i}", c) for i, c in enumerate(("#8a5cf0", "#ff4f6a", "#48c0dc", "#ff8a2a", "#ffd23f", "#6fd06a"))]
BW = bowl("bw", .125, "#48c0dc"); chipheap("bwh", dome(.100, .100, .050, .046, 7, 16, .7), BW).location = (0, 0, .085); KC_ = [chip(f"kc{i}", i, .046) for i in range(2)]; GC = Giant("gc", .018); CR = [chip(f"cr{i}", i, .014) for i in range(14)]; PO = puffs("po", 8, "#ffffff"); STR = stars(8, "sr", "#ffe04a")
finish_uv()
# ================================================================ camera; the last frame equals the view of scene_stage on its chip
KC = [(1121, (.08, -2.42, 1.28), (.02, .8, 1.00), 46), (1140, (.05, -2.50, 1.30), (.0, .7, 1.00), 46), (1158, (.0, -2.52, 1.31), (.0, .5, .90), 46), (1190, (-.05, -2.36, 1.28), (-.02, .5, .92), 46), (1212, (-.04, -2.30, 1.27), (.0, .5, .96), 46), (1228, (.02, -2.48, 1.35), (.0, .4, .90), 46), (1244, (.05, -2.62, 1.34), (.03, .4, .94), 46), (1261, (HX - .30, -3.00, 1.34), (HX - .22, .3, 1.26), 46), (1277, (HX + .02, -3.10, 1.34), (HX, .3, 1.30), 46), (1300, (HX + .05, -2.85, 1.30), (HX + .01, .3, 1.26), 46), (1312, (HX + .03, -2.60, 1.24), (HX, .2, 1.20), 46), (1328, (HX + .01, -2.20, 1.16), (HX, .1, 1.13), 46), (1337, (HX, -1.42, 1.03), (HX, -.2, .97), 46), (1345, (HX, -.84, .93), (HX, -.30, .915), 46)]
KICKS += [(1156, .6), (1220, .25), (1312, 1.5), (1328, 2.3)]
def camM(p, q): d = (V(q) - V(p)).normalized(); return Matrix.Translation(V(p)) @ d.to_track_quat("-Z", "Y").to_matrix().to_4x4()
CS = camM((0, -2.04, .72), (0, -1.5, .705))
def lensM(f, k):
    """where the giant chip of scene_stage sits as seen from the camera, for this camera, k times as big and as near"""
    g = f - TOT; W_ = Matrix.Translation(V((.010 * math.sin(g * 2.1) + .006 * math.sin(g * 3.3), -1.67, .70 + .012 * math.sin(g * .5)))) @ Euler((math.pi / 2, .05 * math.sin(g * .23), 0)).to_matrix().to_4x4() @ Matrix.Scale(.40, 4); p = campath(f, KC); return camM(p[:3], p[3:6]) @ Matrix.Scale(k, 4) @ (CS.inverted() @ W_)
RIM = V((0, TY, TZ + BGH))
def anim(f):
    C.ARM_L = .235; [show(o, 0) for o in (*CR, *JC, *TC, *STR)]; nopuff(PO)
    # ---------------- the bag drops, lands, chips hop out and back in
    t = f - 1156; u = clamp((f - 1141) / 15); z = TZ + .003 + 2.6 * (1 - u * u) if f < 1156 else TZ + .003 + .05 * max(0, math.sin(math.pi * clamp((t - 2) / 7))) * (t > 2); sq = 1 - .22 * bump(f, 1157.5, 3) + .05 * bump(f, 1163, 4) + (0 if f < 1156 else .012 * math.sin(f * .2)); rm = ss((f - 1224) / 4) * (1 - ss((f - 1246) / 6)); emp = ss((f - 1228) / 20)
    BG.location = (.012 * math.sin(f * 1.7) * rm, TY, z); BG.scale = (1 + .5 * (1 - sq), 1 + .5 * (1 - sq), sq * (1 - .10 * emp)); BG.rotation_euler = (0, .16 * (1 - u) * math.sin(f * .3) if f < 1156 else .05 * math.sin(f * 1.3) * rm, 0); on(BG, f >= 1140); HP_.location = (0, 0, BGH * (.80 - .14 * emp)); upd()
    if 1156 <= f < 1176:
        for i, o in enumerate(JC): a = clamp((t - i * .6) / 14); x = (-.09 + .045 * i); put(o, BG.matrix_world @ V((x + .06 * math.sin(math.pi * a) * (i - 2), .0, BGH * .84)) + V((0, 0, 4 * (.20 + .06 * (i % 3)) * a * (1 - a))), (a * 6.28 * (1 + i % 2) * (1 if i % 2 else -1), a * 3.14 * 2, i)); show(o, .048)
    puff(PO, f, 1156, V((0, TY - .10, TZ + .02)), .42, .075, 14, .10)
    # ---------------- the couch: middle one bored, looks up, one single chip (1213), crunch, then everybody
    C.ARM_L = .285; SZ = .03; mids = dict(legs=((.095, -.325, .185 + .012 * math.sin(f * .23)), (-.095, -.325, .185 - .012 * math.sin(f * .23))))
    lap = lambda x, s: V((x + s * .16, PY - .30, .48)); upk = ss((f - 1138) / 5) * (1 - ss((f - 1152) / 4)); jump = .06 * bump(f, 1159, 4)
    ins = RIM + V((-.035, 0, -.05)); above = RIM + V((-.05, .0, .13)); show_ = V((-.205, PY - .36, 1.13)); m0 = V((.0, PY - RY - .06, 1.155 + SZ - RZ * .45 - .02))
    hR = lap(0, -1); hL = lap(0, 1)
    lean = .30 * ss((f - 1186) / 8) * (1 - ss((f - 1205) / 6)) + .26 * ss((f - 1222) / 5) * (1 - ss((f - 1246) / 8)); cp = 1204 <= f < 1222
    def dive(i, T0, per, ins_, mth, rest):
        """hand cycle: into the bag, out with a chip, eats; returns (position, chip visible, chip size)"""
        if f < T0 - 7: return rest, 0
        if f >= 1246: p, c = dive_(T0, per, ins_, mth, 1246); return p.lerp(rest, ss((f - 1246) / 9)), c * (f < 1250) * (1 - (f - 1246) / 4)
        if f < T0: return rest.lerp(ins_ + V((0, 0, .16)), ss((f - T0 + 7) / 5)) if f < T0 - 2 else (ins_ + V((0, 0, .16))).lerp(ins_, (f - T0 + 2) / 2), 0
        return dive_(T0, per, ins_, mth, f)
    def dive_(T0, per, ins_, mth, f): q = ((f - T0) % per) / per; w = q * 2 if q < .5 else 2 - q * 2; w = ss(w); p = ins_.lerp(mth, w); p.z += .16 * math.sin(math.pi * w) ** .7; return p, (1 if .06 < q < .46 else 1 - (q - .46) / .12 if .46 <= q < .58 else 0)
    ex0 = pick(f, "bored", (1138, "bs_huh"), (1150, "shock"), (1164, "tn_glad"), (1178, "bs_want"), (1205, "cc_shine"), (1217, "bs_gape"), (1220, "cc_munch"), (1223, "ip_sly"), (1229, "cc_munch"))
    pose0 = lambda hL_, hR_: P0.at(0, PY, 0, SZ).pose(f, ex0, armL=hL_, armR=hR_, lean=lean, head_nod=-.42 * upk + .16 * ss((f - 1152) / 5) * (1 - ss((f - 1176) / 8)) + .12 * bump(f, 1221, 3) - .05 * bump(f, 1213, 5), head_tilt=.08 * bump(f, 1213, 8) + .03 * math.sin(f * .1), look=0, bob=jump + .01 * abs(math.sin(f * .7)) * rm, **mids)
    mouth = lambda a: a.ch.head.matrix_world @ V((0, -RY - .035, -RZ * .42))         # where the mouth really is, whatever the body does
    pose0(hL, hR); upd(); m0 = mouth(P0)
    if f >= 1184: hR = key(f, (1184, lap(0, -1)), (1194, above), (1200, ins), (1204, ins), (1208, above), (1213, show_), (1216, show_), (1220, m0 + V((-.03, 0, -.01))), (1222, m0 + V((-.03, 0, -.01))), (1227, above), (1229, ins))
    c0 = 0; c0b = 0; hL2 = hL
    if f >= 1229: hR, c0 = dive(0, 1229, 13, ins, m0 + V((-.02, 0, -.01)), lap(0, -1)); hL2, c0b = dive(1, 1232, 13, RIM + V((.03, .02, -.05)), m0 + V((.02, 0, -.01)), lap(0, 1))
    elif f >= 1225: hL2, c0b = dive(1, 1232, 13, RIM + V((.03, .02, -.05)), m0 + V((.02, 0, -.01)), lap(0, 1))
    pose0(hL2, hR)
    side = []
    for a, s, T0, exs in ((P1, -1, 1227, ("ip_lick", "shock", "bs_want")), (P2, 1, 1228, ("neutral", "tn_awe", "bs_drool"))):
        x = s * .575; y0 = -s * 30 * ss((f - 1180) / 10); 
        ps_ = lambda k_: a.at(x, PY, y0, SZ).pose(f, pick(f, "bored" if s > 0 else "smile", (1140 + s, "bs_huh"), (1152, "shock"), (1166, exs[0]), (1206, exs[2]), (T0, "cc_munch")), lean=.30 * rm, head_nod=-.36 * upk + .10 * ss((f - 1156) / 6), head_yaw=-s * .25 * ss((f - 1156) / 8), bob=.055 * bump(f, 1160, 4) + .01 * abs(math.sin(f * .7 + s)) * rm, **mids, **k_)
        ps_({}); upd(); mt_ = mouth(a)
        h1, c1 = dive(2, T0, 14, RIM + V((s * .085, .035, -.03)), mt_ + V((-s * .015, 0, 0)), lap(x, -s)); h2, c2 = lap(x, s).lerp(V((x + s * .26, PY - .20, 1.02 + .05 * math.sin(f * .8 + s))), ss((f - 1222) / 6) * (1 - ss((f - 1244) / 6))), 0; k = {"armL": h1, "armR": h2} if s < 0 else {"armR": h1, "armL": h2}
        ps_(k); side += [(h1, c1), (h2, c2)]
    upd()
    for i, (h, c) in enumerate([(None, c0), (None, c0b)] + side):
        a, sd = ((P0, "R"), (P0, "L"), (P1, "L"), (P1, "R"), (P2, "R"), (P2, "L"))[i]; put(TC[i], hw(a, sd) + V((0, -.030, .035)), (1.2, .2, i)); show(TC[i], .050 * clamp(c))
    # his single chip: out of the bag, up into the light, into the mouth
    if cp: q = hw(P0, "R"); put(PC, q + V((.012, -.030, .045)), (1.35, .25 * math.sin(f * .2), .2)); show(PC, .055 * (1 - .9 * ss((f - 1219) / 3)))
    else: show(PC, 0)
    if 1206 <= f < 1222: burst(STR, f, 1207, show_ + V((0, -.02, .06)), .10, .20, .045, 14)
    # six more arms from outside the picture
    for i, (A_, sx, sz, sy, T0) in enumerate(zip(ARMS, (-1.75, 1.75, -1.70, 1.70, -1.72, 1.72), (1.22, 1.30, .56, .60, .88, .94), (.16, .20, .06, .08, -.02, .0), (1225, 1227, 1229, 1231, 1233, 1235))):
        s = -1 if sx < 0 else 1; pr = 16; off = V((sx * .80, sy, lerp(TZ + BGH + .1, sz, .8))); tg = RIM + V((s * (.045 + .028 * (i // 2)), -.035, -.03)); hov = tg + V((s * .10, -.05, .15)); q = (f - T0) / 7
        if f < T0 - 7 or f > 1247: [on(o, 0) for o in A_]; continue
        [on(o, 1) for o in A_]; c = 0
        if q < 0: w = ss(q + 1); p = off.lerp(hov, min(1, w / .7)) if w < .7 else hov.lerp(tg, (w - .7) / .3)
        else:
            q = min(f, 1240) - T0; r = (q % pr) / pr; w = ss(r * 2 if r < .5 else 2 - r * 2); p = tg.lerp(hov, min(1, w / .3)) if w < .3 else hov.lerp(off, (w - .3) / .7); c = 1 if .05 < r < .56 else 0
            if f > 1240: p = p.lerp(off + V((s * .4, 0, .1)), ss((f - 1240) / 6))
        pose_arm(A_, V((sx * 1.25, sy - .05, sz)), p); put(TC[6 + i], p + V((0, -.035, .040)), (1.2, .2 * s, i)); show(TC[6 + i], .050 if c and q >= 0 else 0)
    C.ARM_L = .235
    # ================ the party
    w0 = ss((f - 1312) / 2); hitA = f - 1312; hitB = f - 1328; sh = lambda t, k=.10: math.sin(t * .85) * math.exp(-t * k) if t >= 0 else 0; amp = .10 * sh(hitA) * (hitB < 0) + .20 * sh(hitB) + .0
    if hitB >= 0: amp = .20 * sh(hitB) + .10 * sh(hitA) * max(0, 1 - hitB / 4)
    for i, e in enumerate(FM_): e.rotation_euler = (0, amp * (1.3, -1.6, 1.8)[i], 0)
    PN2.rotation_euler = (0, .6 * amp, 0)
    for i, o in enumerate(PNN): o.rotation_euler = (.25 + .04 * math.sin(f * .1 + i) + abs(amp) * 1.4, 0, 0)
    for i, e in enumerate(BLN): e.rotation_euler = (.0, .025 * math.sin(f * .07 + i * 2) + .4 * amp * (-1) ** i, 0)
    sk = ss((f - 1312) / 2); sk2 = ss((f - 1328) / 2); tx, lx = HX - .52, HX + .54; y_ = .62; g1 = math.sin((f - 1255) * .34); g2 = math.sin((f - 1255) * .27 + 1)
    talk = ("happy", "gr_awe", "laugh", "grin", "dl_joy")[((f - 1250) // 7) % 5] if f >= 1258 else "smile"; ext = talk if f < 1311 else pick(f, "shock", (1328, "pt_scream"), (1338, "tn_dizzy"))
    aL = V((tx + .30, y_ - .30, .98 + .13 * g1)); aR = V((tx - .30, y_ - .24, 1.00 + .13 * g2)); crw = ss((f - 1280) / 6) * (1 - ss((f - 1300) / 8)); aL = aL.lerp(V((tx + .16, y_ - .20, 1.50)), crw); aR = aR.lerp(V((tx - .16, y_ - .20, 1.50)), crw); ear = ss((f - 1326) / 4); eL, eR = V((tx + RX + .035, y_ - .06, 1.13)), V((tx - RX - .035, y_ - .06, 1.13)); kn = ss((f - 1312) / 3); aL = aL.lerp(V((tx + .26, y_ - .18, .92)), kn).lerp(eL, ear); aR = aR.lerp(V((tx - .26, y_ - .18, .92)), kn).lerp(eR, ear)
    TE.at(tx, y_, 22 * (1 - ear)).pose(f, ext, armL=aL, armR=aR, head_tilt=.07 * math.sin(f * .23) * (1 - kn) - .10 * sk2 * sh(hitB, .06), head_nod=.06 * math.sin(f * .31) * (1 - kn), head_yaw=.12 * kn * (1 - ear), bob=.012 * abs(math.sin(f * .30)) * (1 - kn) + .05 * bump(f, 1314, 3) + .06 * bump(f, 1330, 3), nb=f > 1255)
    lL, lR = V((lx + .20, y_ - .10, .56)), V((lx - .20, y_ - .10, .56)); clp = ss((f - 1284) / 6) * (1 - ss((f - 1308) / 5)); lL = lL.lerp(V((lx + .05 + .03 * abs(math.sin(f * .6)), y_ - .30, .88)), clp); lR = lR.lerp(V((lx - .05 - .03 * abs(math.sin(f * .6)), y_ - .30, .88)), clp); lL = lL.lerp(V((lx + RX + .035, y_ - .06, 1.13)), ear); lR = lR.lerp(V((lx - RX - .035, y_ - .06, 1.13)), ear)
    LI.at(lx, y_, -24 * (1 - ear)).pose(f, pick(f, "smile", (1266, "tn_awe"), (1282, "dl_joy"), (1312, "shock"), (1328, "pt_scream"), (1338, "tn_dizzy")), armL=lL, armR=lR, head_nod=.06 * math.sin(f * .22), bob=.05 * bump(f, 1315, 3) + .06 * bump(f, 1330, 3), head_tilt=.10 * sk2 * sh(hitB, .06), nb=f > 1280); upd()
    # bubble: grows while the story is told, cracks at the first crunch, bursts at the second
    ks = ss((f - 1258) / 10) * (1 + .10 * bump(f, 1277, 4) + .12 * bump(f, 1288, 4)) * (1 - .08 * bump(f, 1314, 3)); bc = V((HX + .02, .74, 1.98)); bk_ = .385 * ks
    if f < 1328 and ks > 0: on(TL.root, True); TL.at(bc + V((.05 * amp, 0, 0)), bk_, 0 if f < 1276 else 1 if f < 1286 else 2, f, headw(TE, (.05, 0, .30)))
    else: on(TL.root, False); [show(o, 0) for o in TL.d]
    if f >= 1328:
        nopuff(PO); t = f - 1327
        for i, o in enumerate(PO): a = TAU * i / 8; r = .20 + .34 * eo(clamp(t / 14), 2); o.location = bc + V((r * math.cos(a), -.05, .8 * r * math.sin(a))); show(o, .17 * (1 - ss(t / 14))); o.rotation_euler = (0, a + t * .05, 0)
        burst(STR, f, 1327, bc + V((0, -.12, 0)), .12, .52, .09, 15)
    # ---------------- the kid with the bowl
    ky = -.10; ks_ = .86; KD.at(HX, ky, 0); bwp = V((HX + .055, ky - .235, .555)); BW.location = bwp + V((0, 0, .004 * math.sin(f * .2))); BW.rotation_euler = (0, 0, 0); upd()
    hz = 1.155 * ks_; km = V((HX, ky - (RY + .035) * ks_, hz - RZ * .45 * ks_)); hb_ = bwp + V((-.045, -.02, .165)); hd = bwp + V((-.045, -.01, .135)); rest = V((HX - .17, ky - .10, .50))
    c1 = 1312; c2 = 1328
    kh = key(f, (1288, rest), (1295, hb_ + V((0, 0, .08))), (1298, hd), (1300, hd), (1308, km + V((-.045, -.030, -.03))), (1312, km + V((-.030, -.015, -.02))), (1315, km + V((-.04, -.03, -.03))), (1319, hb_ + V((0, 0, .04))), (1321, hd), (1322, hd), (1326, km + V((-.045, -.035, -.03))), (1328, km + V((-.030, -.015, -.02))), (1330, km + V((-.04, -.03, -.03))), (1334, hd + V((0, 0, .02))))
    pt = V((bwp.x - .045, bwp.y - .01, bwp.z + .165)); fl_ = ss((f - 1334) / 11)
    # third chip = the giant one: rests in the bowl, then goes to the lens
    SG = .050; K_ = lerp(.125, .5, ss((f - 1334) / 11)); restM = Matrix.Translation(bwp + V((-.050, -.030, .160))) @ Euler((1.15, .1, .2)).to_matrix().to_4x4() @ Matrix.Scale(SG, 4); LM = lensM(f, .5)
    if f < 1334: M_ = restM
    else: l0, q0, s0 = restM.decompose(); l1, q1, s1 = LM.decompose(); mid = V((HX - .02, -.50, .86)); w = fl_; p = l0 * (1 - w) ** 2 + mid * 2 * w * (1 - w) + l1 * w * w; M_ = Matrix.Translation(p) @ q0.slerp(q1, ss(w * 1.25)).to_matrix().to_4x4() @ Matrix.Scale(lerp(SG, s1.x, w ** 1.6), 4)
    GC.whole(True); lo, rq, sc_ = M_.decompose(); GC.root.rotation_mode = "QUATERNION"; GC.root.location = lo; GC.root.rotation_quaternion = rq; GC.root.scale = sc_
    if f >= 1332: C.ARM_L = .235 + .08 * ss((f - 1334) / 5); gp = M_ @ V((-.60, -.66, .10)); kh = kh.lerp(gp, ss((f - 1331) / 3))
    ek = pick(f, "ip_sly", (1262, "bs_huh"), (1274, "skeptical"), (1290, "ip_sly"), (1304, "bs_gape"), (1312, "cc_teeth"), (1315, "cc_munch"), (1325, "bs_gape"), (1328, "cc_teeth"), (1332, "dl_wink"))
    KD.pose(f, ek, armL=bwp + V((.115, .02, .060)), armR=kh, head_yaw=-.42 * ss((f - 1258) / 8) * (1 - ss((f - 1290) / 8)), head_nod=-.16 * ss((f - 1258) / 8) * (1 - ss((f - 1290) / 8)) + .16 * bump(f, 1313, 3) + .18 * bump(f, 1329, 3), head_tilt=.05 * math.sin(f * .13), squash=1 - .06 * bump(f, 1312.5, 3) - .08 * bump(f, 1328.5, 3), lean=.10 * fl_, nb=f > 1300); upd()
    for i, (o, t0, tb) in enumerate(((KC_[0], 1300, 1312), (KC_[1], 1322, 1328))):
        r0 = bwp + V((-.030 + .055 * i, .005 + .02 * i, .158)); q = hw(KD, "R") + V((.030, -.012, .024)); 
        if f < t0: put(o, r0, (.35, .2, i)); show(o, .046)
        else: put(o, r0.lerp(q, ss((f - t0 + 1) / 3)), (lerp(.35, 1.3, ss((f - t0) / 4)), .2, i)); show(o, .046 * (1 if f < tb else .62 if f < tb + 2 else .62 * (1 - (f - tb - 1) / 3)))
    for t0 in (1312, 1328):
        t = f - t0
        if 0 <= t < 14:
            for i, o in enumerate(CR): a = TAU * (i + .5) / 14; r_ = .5 + .5 * ((i * 7) % 5) / 4; o.location = km + V((.034 * t * r_ * math.cos(a) + .06 * math.cos(a), -.05 - .012 * t, .030 * t * r_ * math.sin(a) + .02 * t - .0030 * t * t)); o.rotation_quaternion = Euler((t * .4 + i, t * .3, i)).to_quaternion(); show(o, .017 * (1 - ss((t - 9) / 5)))
    foc = V((0, .5, 1.0)) if f < 1240 else V((HX, .2, 1.1)).lerp(V((HX, -.2, 1.)), ss((f - 1300) / 12)); camk(f, KC, 12 if f < 1330 else 40, foc)
run2(anim)
