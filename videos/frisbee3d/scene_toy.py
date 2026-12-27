# The toy company. 790-992 "Then a toy company bought it, heard students yelling FRISBIE! Better name? MUCH better name. They just changed the spelling. A little."
import os; os.environ["BLIGHT"] = "toyoff"
from fkit import *; from fkit import _em, _hull, _cyl, _add
PAY, GRAB, YELL, PU0, PU1, FIVE, OUT, INN, NUDGE = 814, 822, 866, 885, 903, 913, 949, 966, 978
YB, X0, X1, HC = 2.45, -3.6, 4.4, 3.4; WX0, WX1, WZ0, WZ1 = .92, 2.42, 1.08, 2.34
# ---------------- room
wbx("floor", 12, 9, .1, (.4, -1.6, -.05), ttex("ty_fl", tex("fb_boards", (1024, 1024), lambda d, S: [(d.rectangle((((i * 37) % 3 - 1) * 340 + j * 1020 - 340, i * 128, ((i * 37) % 3 - 1) * 340 + j * 1020 + 680, i * 128 + 128), fill=("#d98a4e", "#cf7f45", "#e29858")[(i + j) % 3], outline="#a85f38", width=5)) for i in range(8) for j in range(-1, 2)])), 1.9)
def wp(d, S):
    d.rectangle((0, 0, *S), fill="#3fb8b0"); n = 6; w = S[0] / n
    for i in range(n): d.rectangle((i * w, 0, i * w + w * .5, S[1]), fill="#4cc6bc")
    for i in range(n):
        for j in range(n): x, y = (i + .25 + .5 * (j % 2)) * w, (j + .5) * w; pts = [(x + (.15 if k % 2 == 0 else .068) * w * math.cos(math.pi * k / 5 - math.pi / 2), y + (.15 if k % 2 == 0 else .068) * w * math.sin(math.pi * k / 5 - math.pi / 2)) for k in range(10)]; d.polygon(pts, fill=("#ffe08a", "#8ee4da")[(i + j) % 2])
wl = TK.lattice("twall", [(X0, WX0), (WX1, X1)], [(-.05, WZ0), (WZ1, HC + .1)], YB, YB + .2, ttex("ty_wp", tex("fb_wp", (900, 900), wp)), 0); T.uv_box(wl, 1.35); CRM = tn("ty_crm", "#fff4dc"); PRP = mt("ty_prp", "#6a4ac0")
ib("dado", X1 - X0, .07, .74, ((X0 + X1) / 2, YB - .012, .36), PRP, .01, .008); ib("dadt", X1 - X0, .13, .075, ((X0 + X1) / 2, YB - .03, .77), CRM, .012, .008); ib("skb", X1 - X0, .12, .14, ((X0 + X1) / 2, YB - .025, .06), CRM, .012, .008); ib("crn", X1 - X0, .16, .12, ((X0 + X1) / 2, YB - .06, 3.0), CRM, .02, .009); wbx("ceil", 12, 9, .1, (.4, -1.6, 3.18), tn("ty_cl", "#fbe6c0"))
TK.lattice("wfr", [(WX0 - .10, WX0 + .03), (WX1 - .03, WX1 + .10)], [(WZ0 - .06, WZ0 + .03), (WZ1 - .03, WZ1 + .10)], YB - .07, YB + .25, CRM, .009); ib("sill", WX1 - WX0 + .42, .34, .065, ((WX0 + WX1) / 2, YB - .05, WZ0 - .045), CRM, .014, .009)
for s, x in ((-1, WX0 + .01), (1, WX1 - .01)):
    e = _em(f"wl{s}"); e.location = (x, YB - .09, 0); w = (WX1 - WX0) / 2 - .02; q = TK.lattice(f"wlf{s}", [(0, .06), (w - .06, w)] if s < 0 else [(-w, -w + .06), (-.06, 0)], [(WZ0 + .04, WZ0 + .11), ((WZ0 + WZ1) / 2 - .02, (WZ0 + WZ1) / 2 + .025), (WZ1 - .11, WZ1 - .04)], -.022, .022, CRM, .007); q.parent = e; g = box(f"wlg{s}", w - .08, .008, WZ1 - WZ0 - .16, (-s * w / 2, 0, (WZ0 + WZ1) / 2), T.flat("fb_pane", "#e6f8ff", 1., .22)); g.parent = e; g.visible_shadow = False; e.rotation_euler = (0, 0, s * 1.92)
# outside: a street with trees, students run past and shout
skypic("ty_sky", ("#2a80e6", "#7cc6fa", "#e4f6ff"), ((.52, .50, .8), (.44, .42, .7), (.60, .56, .7)), w=40, h=24, y=20, z=6, x=2); wbx("lawn", 30, 14, .1, (2, 9.8, -.05), ttex("ty_gr", tex("fb_grass", (768, 768), grass)), 1.7)
for i, (x, y, rx, h) in enumerate(((-1, 16, 6, 2.4), (6, 17, 7, 3.0))): hillsolid(f"oh{i}", x, y, rx, 3, h, LEAFG[(1, 3)[i]])
tree("ot0", 1.0, 8.2, 1.15, 3); tree("ot1", 3.8, 7.4, 1.2, 1); tree("ot2", 6.4, 9.6, 1.4, 5); bush("ob", 2.6, 6.3, 1., 2, "#ff7fa8")
# shelves full of toys
SX0, SX1 = -2.45, .42; SHZ = (.98, 1.52, 2.06)
for i, z in enumerate((*SHZ, 2.62)): ib(f"shb{i}", SX1 - SX0, .42, .055, ((SX0 + SX1) / 2, YB - .235, z), CRM, .010, .008)
for i, x in enumerate((SX0, -.74, SX1)): ib(f"shs{i}", .075, .45, 1.84, (x, YB - .25, 1.76), mt("ty_sh", "#ffb23a"), .012, .009)
ib("shbk", SX1 - SX0, .03, 1.66, ((SX0 + SX1) / 2, YB - .035, 1.80), mt("ty_bk", "#4a3a96"), 0, 0); ib("shcb", SX1 - SX0 + .04, .44, .92, ((SX0 + SX1) / 2, YB - .24, .47), mt("ty_cb", "#ff6a5a"), .012, .009)
TOYS = ("teddy", "ball", "drum"); COLS = (("#e2332f", "#ffc23a", "#2f9fd8"), ("#c8813f", "#ff7fa8", "#fff0d8"), ("#2f9d5a", "#ffc23a", "#e2332f"), ("#8a5bd8", "#ffd23f", "#ff7fa8"))
for j, z in enumerate(SHZ):
    for i in range(6):
        x = SX0 + .28 + .475 * i; k = (i * 2 + j) % 5; y = YB - .26; zz = z + .032
        if k < 3: toy(f"ty{j}{i}", TOYS[k], (x, y, zz), 1.0 if k else .95, 0, COLS[(i + j) % 4])
        elif k == 3:                       # a toy car
            e = _em(f"car{j}{i}"); e.location = (x, y, zz); m = mt("tyc" + COLS[(i + j) % 4][0][1:], COLS[(i + j) % 4][0], gloss=.4); hb(f"ca{j}{i}", .33, .17, .10, (0, 0, .095), m, .03, .007, e); hb(f"cb{j}{i}", .18, .15, .10, (.0, 0, .175), CRM, .03, .007, e)
            for s in (-1, 1): lth(f"cw{j}{i}{s}", [(0, -.02), (.05, -.02), (.05, .02), (0, .02)], INKT, (s * .10, -.085, .05), .004, e, 20, rot=X90)
        else:                              # a stack of rings
            [lth(f"rg{j}{i}{q}", [(0, 0), (r, .005), (r + .012, .032), (r, .06), (0, .065)], mt("tyr" + c[1:], c, gloss=.4), (x, y, zz + .062 * q), .006, None, 26) for q, (r, c) in enumerate(((.12, "#e2332f"), (.10, "#ffc23a"), (.08, "#2f9d5a"), (.06, "#2f9fd8")))]
[pendant_ for pendant_ in ()]; LMP = [lampshade(f"la{i}", x, .7, 2.52, .24, "#ffc93a", .8) for i, x in enumerate((-1.25, .75))]
pot("plt", (2.95, 2.0, 0), 1.8, "#ff6a5a"); framed("rk", tex("fb_rk", (400, 500), lambda d, S: (d.rectangle((0, 0, *S), fill="#2f5fc0"), [d.ellipse((x, y, x + 9, y + 9), fill="#ffffff") for x, y in ((60, 80), (320, 60), (90, 330), (340, 260), (300, 420), (50, 210))], d.polygon([(200, 60), (260, 190), (260, 340), (140, 340), (140, 190)], fill="#fff4dc"), d.polygon([(200, 60), (260, 190), (140, 190)], fill="#ff5a4a"), d.polygon([(140, 270), (90, 370), (140, 340)], fill="#ff5a4a"), d.polygon([(260, 270), (310, 370), (260, 340)], fill="#ff5a4a"), d.ellipse((168, 210, 232, 274), fill="#7cc6fa"), d.polygon([(160, 345), (240, 345), (200, 460)], fill="#ffc23a"))), .52, .65, (3.05, YB, 1.75), "#ff8a3a")
# rug and toys on the floor in front
o = lathe("rug", [(0, .022), (.78, .022), (.80, .0), (.80, -.02), (0, -.02)], [mt("ty_r0", "#ffd23f"), mt("ty_r1", "#ff7a5a"), mt("ty_r2", "#fff0d0")], "noline", 64); o.scale = (1.5, .62, 1); o.location = (.05, -.74, 0); H(o, .008); [lth(f"rug{i}", [(0, .02 + .008 * i), (r, .02 + .008 * i), (r + .006, .012), (0, .012)], mt("ty_r" + str(i), ("#ffd23f", "#ff7a5a", "#fff0d0")[i]), (.05, -.74, 0), 0, None, 56) for i, r in ((1, .62), (2, .40))]
for i in (1, 2): bpy.data.objects[f"rug{i}"].scale = (1.5, .62, 1)
toy("ft0", "teddy", (-.47, -.72, .03), 1.25, 22, COLS[1]); toy("ft1", "ball", (.62, -.86, .03), 1.2, 0, COLS[0]); TRN = _em("train"); TRR = []
for i, c in enumerate(("#e2332f", "#ffc23a", "#2f9fd8")):
    e = _em(f"trn{i}"); m = mt("tyt" + c[1:], c, gloss=.35); hb(f"tra{i}", .20, .12, .09, (0, 0, .085), m, .02, .006, e); (hb("trb", .08, .11, .10, (-.05, 0, .17), m, .015, .006, e), lth("trc", [(0, 0), (.018, 0), (.028, .07), (0, .07)], INKT, (.055, 0, .125), .004, e, 18)) if i == 0 else [H(T.ell(f"trd{i}{k}", (.034,) * 3, (-.045 + .045 * k, 0, .14), mt("tyb" + q[1:], q), c="noline", seg=14, rings=10, ), .004) for k, q in enumerate(())]
    for s in (-1, 1): lth(f"trw{i}{s}", [(0, -.014), (.036, -.014), (.036, .014), (0, .014)], INKT, (s * .06, -.065, .038), .004, e, 18, rot=X90)
    TRR.append(e)
# the long table
TX0, TX1, TY, TZ = -1.45, 3.3, .14, .72
ib("tbt", TX1 - TX0, .66, .07, ((TX0 + TX1) / 2, TY, TZ - .035), mt("ty_tt", "#ffa04a"), .02, .010); ib("tba", TX1 - TX0 - .24, .50, .14, ((TX0 + TX1) / 2, TY, TZ - .135), mt("ty_ta", "#c8602e"), .01, .008)
for x in (TX0 + .2, .95, TX1 - .2):
    for y in (-.20, .20): lth(f"tl{x:.1f}{y}", [(0, -.03), (.04, -.03), (.035, .58), (0, .60)], mt("ty_ta", "#c8602e"), (x, TY + y, 0), .009, seg=18)
finish_uv()
# ---------------- letter blocks: a cube with a cream field and a thick letter in front
BS, PIT = .205, .212; BX = lambda i: .0 + (i - 3) * PIT; BCOL = ("#e2332f", "#ffb81f", "#2f8fe0", "#35a852", "#ff7a2a", "#8a5bd8", "#e83e8c", "#1fa8a0")
def block(name, ch, col):
    e = _em(name); hb(name + "b", BS, BS, BS, (0, 0, BS / 2), mt("blk" + col[1:], col, gloss=.25), .020, .008, e); hb(name + "p", BS * .78, .012, BS * .78, (0, -BS / 2 - .003, BS / 2), CRM, .004, 0, e)
    cu = bpy.data.curves.new(name + "t", "FONT"); cu.body = ch; cu.font = bpy.data.fonts.load(os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../barberpole/assets/Nunito-Black.ttf")), check_existing=True); cu.size = BS * 1.02; cu.extrude = .009; cu.align_x = "CENTER"; o = bpy.data.objects.new(name + "t", cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    zs = [v.co.y for v in me.vertices]; xs = [v.co.x for v in me.vertices]; cx, cz = (min(xs) + max(xs)) / 2, (min(zs) + max(zs)) / 2; bm = bmesh.new(); bm.from_mesh(me); [setattr(v, "co", V((v.co.x - cx, -v.co.z, v.co.y - cz))) for v in bm.verts]; bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); t = T.mesh_obj(name + "l", bm, mt("blt" + col[1:], col), "noline", smooth=False); t.parent = e; t.location = (0, -BS / 2 - .014, BS / 2); t.visible_shadow = False; return e
BLK = [block(f"bk{i}", c, BCOL[i]) for i, c in enumerate("FRISBIE")]; BE = block("bke", "E", BCOL[7])
# ---------------- cast and hand props
FR, M1, M2 = fred(), boss1(), boss2(); ST = [student(i) for i in (0, 1, 3)]; DS = Disc("ds", "pluto"); TN = [Disc(f"tn{i}", "tin") for i in range(2)]; TR = [Trail(f"tr{i}") for i in range(2)]
BAG = _em("bag"); o = lathe("bgb", [(0, 0), (.10, .0), (.135, .05), (.14, .11), (.105, .19), (.045, .235), (.040, .25), (.085, .31), (.065, .315), (0, .27)], mt("ty_bag", "#d8a05a", shade=(.66, .54, .70)), "noline", 34, smooth=True); A(BAG, o, .008); q = torus("bgt", .046, .013, (0, 0, .243), (0, 0, 0), mt("ty_bgt", "#e2332f"), c="noline", seg=26); A(BAG, q, .005); CO = [lth(f"co{i}", [(0, -.007), (.036, -.007), (.040, 0), (.036, .007), (0, .007)], GOLD, (0, 0, -9), .004, seg=24) for i in range(7)]; lth("bgc", [(0, -.008), (.050, -.008), (.055, 0), (.050, .008), (0, .008)], GOLD, (0, -.142, .10), .004, BAG, 24, rot=(math.pi / 2 + .1, 0, 0))
SP = [star(f"sp{i}", c) for i, c in enumerate(("#ffe04a", "#ffffff", "#ffe04a", "#ffffff", "#ffe04a", "#ffffff"))]; [(H(o, .10), setattr(o, "visible_shadow", False)) for o in SP]
KN = [(790, (-.52, -2.75, 1.30), (-.50, .5, 1.02), 46), (803, (-.40, -3.15, 1.34), (-.38, .6, 1.05), 46), (824, (-.28, -3.30, 1.36), (-.27, .7, 1.08), 46), (842, (.30, -3.05, 1.40), (.36, 1.2, 1.18), 46), (858, (1.12, -2.35, 1.48), (1.26, 2.4, 1.40), 46), (873, (1.20, -1.95, 1.50), (1.36, 2.8, 1.44), 46), (888, (.46, -3.0, 1.42), (.50, 1.2, 1.18), 46), (902, (.06, -3.65, 1.36), (.07, .7, 1.20), 46), (918, (.02, -3.62, 1.34), (.02, .7, 1.22), 46), (944, (.06, -3.50, 1.32), (.06, .7, 1.20), 46), (966, (.06, -3.36, 1.28), (.06, .7, 1.18), 46), (980, (.05, -3.30, 1.26), (.05, .7, 1.17), 46), (993, (.02, -3.40, 1.26), (.02, .7, 1.17), 46)]; RY_ = TY + .15
def spin_path(u): return V((lerp(-1.02, -.40, u), lerp(.02, .06, u), TZ + .075))
def anim(f):
    glide(f, KN, .3 * math.sin(f * .05), 9, (0, .5, 1.)); w = math.sin(f * .3); [show(o, 0) for o in (*SP, *CO)]; [t.off() for t in TR]
    # ---- the disc comes over the table, the money goes back
    fx = lerp(-.98, -3.2, ss((f - 830) / 20)); s = ss((f - 790) / 13); DS.put(spin_path(s) + V((0, .13 * ss((f - 836) / 10), .015 * bump(f, 792, 8))), (.05 * math.sin(f * .8) * (1 - ss((f - 800) / 12)), -.10, -1), .75 * 24 * (1 - math.exp(-(f - 790) / 11)))
    if f > 872: show(DS.root, 0)
    bz = ss((f - PAY + 5) / 5); inh = mix(V((-.07, .64, lerp(.30, .84, ss((f - 797) / 7)))), V((-.14, .22, .82)), ss((f - 803) / 5)); lan = V((-.70, .06, TZ + .012)); bp = mix(inh, lan, bz ** 1.5) + V((0, 0, .05 * math.sin(math.pi * bz))); gr = ss((f - GRAB - 3) / 6); FR.at(fx, .62, lerp(28, 0, ss((f - 812) / 6)) - 72 * ss((f - 828) / 5)); hug = wpt(FR, (0, -.30, .70)); bp = mix(bp, hug, gr); BAG.location = bp; BAG.rotation_euler = (0, .10 * math.sin(f * .9) * (1 - bz) + .12 * bump(f, PAY, 8), 0); BAG.scale = (1 + .10 * bump(f, PAY, 6), 1 + .10 * bump(f, PAY, 6), 1 - .16 * bump(f, PAY, 6)); tagv(BAG, 797 < f < 854); tagv(FR.ch.root, f < 854)
    for i, o in enumerate(CO):
        t = f - PAY - 1; r = random.Random(i + 2)
        if 0 < t < 16: a = math.tau * i / 7; v = .013 + .010 * r.random(); z = TZ + .24 + .040 * t - .0060 * t * t; o.location = (-.70 + (abs(math.cos(a)) if i % 3 else -.4) * v * t, .02 + math.sin(a) * v * .5 * t, max(z, TZ + .02)); o.rotation_euler = (1.3 + .8 * t, .5 * i, 0); show(o, 1 - ss((t - 11) / 4))
    lo = [wpt(FR, (sx * .185, -.08, .57)) for sx in (1, -1)]; ps = ss((f - 790) / 8) * (1 - ss((f - 801) / 6)); q = spin_path(s); aL = mix(lo[0], q + V((-.17, -.06, .06)), max(ps, 1 - ss((f - 797) / 6))); hh = wpt(FR, (.24, -.22, .98 + .03 * math.sin(f * .7))); aL = mix(aL, hh, ss((f - PAY) / 5) * (1 - gr)); aR = mix(lo[1], wpt(FR, (-.24, -.22, .98 - .03 * math.sin(f * .7))), ss((f - PAY) / 5) * (1 - gr)); aL, aR = [mix(h, bp + V((0, 0, .11)) + Matrix.Rotation(FR.yaw, 3, "Z") @ V((sx * .125, -.04, 0)), gr) for h, sx in ((aL, 1), (aR, -1))]
    if f < 855:
        a, b = look_at(FR, V((-.35, .5, 1.1)) if f < PAY - 4 else bp); k = dict(expr=pick(f, (0, "grin"), (806, "bs_want"), (PAY, "dl_joy"), (832, "laugh")), armL=aL, armR=aR, head_yaw=clamp(a, -.5, .5) * (1 - gr), head_nod=clamp(b, -.2, .25) * (1 - gr) + .05)
        if f > 829: walk(FR, f, fx, .62, math.degrees(FR.yaw), -.98 - fx, ss((f - 829) / 3), st=.30, **k)
        else: FR.pose(f, head_tilt=.05 * w, squash=1 + .05 * bump(f, PAY + 1, 6), nb=True, **k)
    # ---- outside: students run by with their tins and shout
    for i, a in enumerate(ST):
        x = (1.30, 1.86, 2.36)[i]; y = (4.05, 4.45, 4.15)[i]; run = ss((f - 838 - 3 * i) / 16); x = lerp(4.9, x, run); m = pulse(f, 838 + 3 * i, 853 + 3 * i, 3); hop = .16 * abs(math.sin((f - 856) * .30 + i)) * ss((f - 856) / 4) if f > 856 else 0; tagv(a.ch.root, 836 < f < 892)
        if not 836 < f < 892: continue
        z0 = .32; a.at(x, y, -70 * m, z0 + hop); hy, hn = look_at(a, V((.9, -1, 1.5))); sh = f >= YELL and f < 884; ha = [wpt(a, (sx * .34, -.16, 1.18 + .05 * math.sin(f * .7 + sx + i))) for sx in (1, -1)]
        cu = ss((f - YELL + 6) / 5) * (1 - ss((f - 884) / 5)) if i == 1 else 0; ha = [mix(h, wpt(a, (sx * .165, -.385, 1.03)), cu) for h, sx in zip(ha, (1, -1))]; a.pose(f, "pt_scream" if sh else "laugh" if i % 2 else "dl_joy", armL=ha[0], armR=ha[1], head_yaw=clamp(hy, -.4, .4), head_nod=-.06 * sh, head_tilt=.07 * math.sin(f * .4 + i), squash=1 + .05 * bump(f, YELL, 6), nb=True)
    for i, (t0, L, a, b) in enumerate(((852, 24, (.4, 5.2, 2.0), (3.6, 5.4, 2.1)), (868, 20, (3.6, 3.75, 2.05), (.2, 3.7, 2.15)))):
        fn = lambda t: V(a).lerp(V(b), clamp((t - t0) / L)) + V((0, 0, .30 * math.sin(math.pi * clamp((t - t0) / L))))
        if t0 < f < t0 + L: TN[i].put(fn(f), (.1 * w, -.25, -1), .7 * f); TR[i].draw(f, fn, 6, .9, f0=t0)
        else: show(TN[i].root, 0)
    for i, e in enumerate(TRR): a = -(f - 880) * .030 + i * .33 + 2.2; e.location = (.05 + .98 * math.cos(a) * 1.0, -.74 + .40 * math.sin(a), .024); e.rotation_euler = (0, 0, math.atan2(-.40 * math.cos(a), .98 * math.sin(a)))
    # ---- blocks
    row = 2.9 * (1 - ss((f - 882) / (PU1 - 882))) if f < PU1 else 0; tr = .010 * math.sin(f * 1.7) * (PU0 + 2 < f < PU1 - 2); L2 = ss((f - OUT + 2) / 6); TS = clamp((f - 952) / 8)
    pop_ = lambda i: .055 * bump(f, FIVE + 1 + i * .8, 7)
    for i, e in enumerate(BLK): e.location = (BX(i) + row, RY_, TZ + .002 + pop_(i) * (f < 930)); e.rotation_euler = (0, tr * (1 if i % 2 else -1) + .5 * pop_(i) * (1 if i % 2 else -1), 0); tagv(e, f > 874 and not (i == 5 and TS >= 1))
    # 6th letter I out, E in
    src = V((BX(5), RY_, TZ + .002)); up_ = src + V((.0, -.03, .25)); p5 = src.lerp(up_, L2); drop = V((1.16, .66, .40)); p5 = mix(p5, drop, ss(TS * 1.0)) + V((0, -.16 * math.sin(math.pi * TS) ** .7, .0))
    if f > OUT - 3: BLK[5].location = p5; BLK[5].rotation_euler = (0, .16 * math.sin((f - OUT) * .5) * L2 * (1 - TS) + .0, -.35 * TS)
    eo = ss((f - 949) / 6); e0 = V((.20, .62, .42)); hvr = src + V((.02, -.03, .27)); ei = ss((f - INN + 7) / 7); q = mix(mix(e0, V((.17, .56, 1.0)), eo), hvr, ss((f - 956) / 5)); land = src + V((.028, -.030, 0)); q = mix(q, land, ei ** 1.6); nd = ss((f - NUDGE + 1) / 4); q = mix(q, src, nd) if f > INN else q; BE.location = q; BE.rotation_euler = (0, .10 * math.sin(f * .5) * (1 - ei) * eo, .16 * ei * (1 - nd) if f <= INN + 12 or True else 0); tagv(BE, f > 949); sq = bump(f, INN, 6); BE.scale = (1 + .10 * sq, 1 + .10 * sq, 1 - .16 * sq)
    # ---- the round boss with the moustache
    mx = lerp(-.38, -.15, ss((f - 902) / 8)); M1.at(mx, .70, 0); lo = [wpt(M1, (sx * .24, -.10, .60 + .02 * w)) for sx in (1, -1)]; tos = ss((f - 793) / 5) * (1 - ss((f - PAY - 2) / 6)); aL, aR = lo; aR = mix(lo[1], bp + V((-.05, .03, .25)), tos) if f < PAY + 1 else mix(V((-.60, .30, .90)), lo[1], ss((f - PAY - 1) / 7)); aL = mix(lo[0], bp + V((.13, .0, .10)), tos * (f < PAY - 3)) if f < 830 else lo[0]
    tk = ss((f - 824) / 6) * (1 - ss((f - 838) / 6)); dc = DS.root.location; aL = mix(aL, dc + V((.20, .10, .07)), tk); aR = mix(aR, dc + V((-.20, .10, .07)), tk); ear = ss((f - 840) / 5) * (1 - ss((f - 884) / 6)); aL = mix(aL, wpt(M1, (.30, -.10, 1.14)), ear)
    hf = ss((f - FIVE + 7) / 6) * (1 - ss((f - FIVE - 5) / 8)); H5 = V((.29, .44, 1.13 + .02 * bump(f, FIVE, 5))); aL = mix(aL, H5 + V((-.035, 0, 0)), hf); chn = ss((f - 926) / 8) * (1 - ss((f - 968) / 5)); aR = mix(aR, wpt(M1, (-.09, -.36, .93)), chn); fg = ss((f - 971) / 6) * (1 - ss((f - 983) / 6)); tip = V((BE.location.x - BS / 2 - .012 - .035 * (1 - ss((f - 975) / 3)), TY - .22, TZ + .16)); tip = V((BE.location.x + .015, TY - .10 - BS / 2 - .035 - .05 * (1 - ss((f - 974) / 3)), TZ + BS + .035)); tip = V((BE.location.x - .02, BE.location.y - .06, TZ + BS + .022 + .07 * (1 - ss((f - 973) / 4)))); aL = mix(aL, tip, fg); hE = ss((f - 948) / 5) * (1 - ss((f - INN - 1) / 4)); aL = mix(aL, BE.location + V((-BS / 2 - .015, .0, BS * .6)), hE)
    foc = q if False else (DS.root.location if f < 806 or 818 < f < 838 else FR.ch.head.matrix_world.translation if f < 818 else V((1.8, 3.2, 1.4)) if f < 884 else V((BX(3) + row, 0, .85)) if f < 906 else V((.42, .7, 1.2)) if f < 922 else BLK[5].location if f < 955 else BE.location); a, b = look_at(M1, foc); cl = ss((f - 986) / 5)
    clap = pulse(f, 890, 904, 4); aL, aR = mix(aL, wpt(M1, (.07 + .06 * abs(math.sin(f * .8)), -.38, .92)), clap), mix(aR, wpt(M1, (-.07 - .06 * abs(math.sin(f * .8)), -.38, .92)), clap)
    walk(M1, f, mx, .70, 0, mx + .38, pulse(f, 902, 910, 3), st=.10, expr=pick(f, (0, "gr_awe"), (806, "smug"), (820, "happy"), (840, "bs_huh"), (YELL - 2, "ck_awe"), (880, "smile"), (892, "dl_joy"), (910, "laugh"), (924, "smile"), (936, "skeptical"), (950, "pt_ooh"), (INN, "tn_glad"), (973, "ip_sly"), (NUDGE + 3, "dl_wink")), armL=aL, armR=aR, head_yaw=clamp(a, -.62, .62) * (1 - cl), head_nod=clamp(b, -.2, .30) * .8 * (1 - cl), head_tilt=.05 * w - .08 * ear, squash=1 + .04 * bump(f, FIVE, 6) + .03 * bump(f, INN, 6))
    # ---- the slim boss: listens at the window, fetches the blocks, swaps the letter
    pushx = BX(6) + row + BS / 2; x2 = .78
    if f < 882: x, y, yw, d, m = lerp(.40, .84, ss((f - 838) / 9)) + 1.75 * clamp((f - 873) / 9) ** 1.4, lerp(.76, 1.30, ss((f - 838) / 9)), lerp(lerp(0, 104, ss((f - 838) / 8)), 82, ss((f - 871) / 3)), .60 * ss((f - 838) / 9) + 1.75 * clamp((f - 873) / 9) ** 1.4, max(pulse(f, 838, 847, 2), ss((f - 872) / 2))
    elif f < PU1: x, y, yw, d, m = pushx + .24, .68, -52, 2.9 - row, 1 - ss((f - PU1 + 3) / 3)
    else: u = ss((f - PU1) / 7); x, y, yw, d, m = lerp(pushx + .24, x2, u), lerp(.68, .72, u), lerp(-52, 0, ss((f - PU1 - 2) / 6)), -.16 * u, pulse(f, PU1, PU1 + 7, 2)
    M2.at(x, y, yw); lo = [wpt(M2, (sx * .185, -.08, .57 + .02 * w)) for sx in (1, -1)]; aL, aR = lo; aR = mix(aR, wpt(M2, (-.26, -.10, 1.14)), ss((f - 848) / 5) * (1 - ss((f - 870) / 4))) if f < 882 else aR
    if 882 <= f < PU1 + 8: r = 1 - ss((f - PU1) / 5); ph = V((pushx + .02, RY_, TZ + .12)); aL, aR = mix(aL, ph + V((0, -.05, .05)), r), mix(aR, ph + V((0, .06, .0)), r)
    if f >= PU1: aR = mix(aR, H5 + V((.035, 0, 0)), hf)
    if f > 936:
        rL = ss((f - 941) / 6) * (1 - ss((f - 961) / 5)); aR = mix(aR, BLK[5].location + V((.02, .03, BS + .012)), rL * (1 - ss((f - 953) / 3))); aL = mix(aL, BLK[5].location + V((BS / 2 + .015, .0, BS * .55)), rL)
    foc = DS.root.location if f < 838 else V((1.8, 3.6, 1.3)) if f < 880 else V((-.3, .4, 1.1)) if f < 924 else BLK[5].location if f < 956 else BE.location; a, b = look_at(M2, foc); k = dict(expr=pick(f, (0, "tn_awe"), (816, "grin"), (840, "confused"), (YELL, "gr_awe"), (880, "grin"), (906, "laugh"), (926, "happy"), (940, "ip_lick"), (INN, "dl_joy"), (NUDGE + 4, "laugh")), armL=aL, armR=aR, head_yaw=clamp(a, -.65, .65) * (1 - cl), head_nod=clamp(b, -.2, .32) * .8 * (1 - cl), head_tilt=.05 * math.sin(f * .27))
    walk(M2, f, x, y, yw, d, m, st=.17, lean=.05 + .10 * m * (f > 880), squash=1 + .04 * bump(f, FIVE, 6), **k)
    # ---- sparks: high five and the last nudge
    for i, o in enumerate(SP):
        t0, c = (FIVE, V((.29, .34, 1.17))) if f < 940 else (NUDGE + 2, src + V((-.075, -.14, BS + .05))); u = (f - t0) / 13
        if 0 < u < 1: a = math.tau * (i + .5) / 6 if f < 940 else math.pi * (.50 + .46 * i / 5); r_ = (.10 + .16 * u ** .5) * (1 if f < 940 else .8); o.location = c + V((math.cos(a) * r_ * .75, -.02, math.sin(a) * r_)); o.rotation_euler = (0, u * 2 + i, 0); show(o, .045 * math.sin(math.pi * u) ** .6)
KICKS += [(PAY, .5), (FIVE, .5), (INN, .35), (YELL, .4)]
if __name__ == "__main__": run2(anim)
