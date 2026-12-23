# "Why are traffic lights red, yellow and green?" - the railway: a signal lamp, a loose red glass, a bump, two new lamps.
# World: track along x at y = 0, our train drives towards -x. Near platform (signal post, signalman) y < -.62, far platform with the station house y > .62. Camera on the -y side.
import os; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _add, _cyl, _slot

# ================================================================ timing: the only numbers to change when the voice moves
F0, F1 = 109, 569
RED, GREEN, WHITE = 164, 199, 236         # the lamp shows the new colour ("red" 167, "green" 202, "white" 239)
CUT2 = 262                                # both look at us ("Bad idea" 266-271)
CUT3 = 289                                # lamp close, red glass ("red lens" 331-335)
WOB, FALL, HITG = 318, 344, 356           # glass wobbles / leaves the ring / first bounce ("fell" 347)
CUT4 = 430                                # driver sees white ("saw" 452, "go" 460)
WHIS = 456                                # pulls the whistle cord
CUT5 = 462                                # nose to nose
BOOM = 473                                # "boom" 475
CUT6 = 478                                # inside the smoke: sooty trio on the platform
CUT7 = 495                                # new lamps ("green" 497, "go" 514)
HANGG, THUMB, HANGY = 496, 507, 530       # green on its hook, thumbs up, yellow on its hook ("yellow" 532, "careful" 549)

def k1(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: return lerp(a[1], b[1], e((f - a[0]) / (b[0] - a[0])))
    return ks[-1][1]
def kv(f, *ks): return V([k1(f, *[(q[0], q[1][i]) for q in ks]) for i in range(3)])
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def grip(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > .015: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def hide(os_, on=True):
    for o in os_:
        for q in [o, *o.children_recursive]: q.hide_render = on
def jit(f, a=1.0): return a * (math.sin(f * 2.1) * .6 + math.sin(f * 3.7 + 1) * .4)

# ================================================================ materials
PLANK = T.toon("rw_plank", "#ffffff", tex=P.planks("rw_plank", "#d79a5c", "#6a3f26", 5, size=512, vertical=False, grain=1.1))
WALL = T.toon("rw_wall", "#ffffff", tex=P.planks("rw_wall", "#f0a860", "#a35c34", 7, size=512, vertical=False, nails=False), shadow=(.66, .54, .80))
TRIMW = T.toon("rw_trim", "#fff3dc"); ROOFB = T.toon("rw_roof", "#ffffff", tex=P.tiles("rw_roof", "#4c74b8", "#28406e", 6, bond=.5, seed=44))
GRASS = T.toon("rw_grass", "#ffffff", tex=P.plaster("rw_grass", "#8fcf52", seed=71, cracks=0, patches=0), shadow=(.45, .60, .72)); GRAVEL = T.toon("rw_grav", "#ffffff", tex=P.tiles("rw_grav", "#c2ab98", "#8c7468", 9, bond=.5, seed=23, jit=16))
IRON = T.toon("rw_iron", "#4a4f6a", gloss=.4); STEEL_ = T.toon("rw_steel", "#aab2c4", gloss=.5); BRS = T.toon("rw_brass", "#f7bd2f", shadow=(.70, .48, .46), gloss=.7); SLEEP = T.toon("rw_sleep", "#8a5a3c"); COAL = T.toon("rw_coal", "#3a3548", gloss=.3)
ZP = .34                                  # platform height

# ================================================================ set
def set_():
    g = T.box("ground", (60, 40, .1), (0, 10, -.05), GRASS, c="noline"); T.uv_box(g, 2.6); T.box("groundf", (400, 200, .1), (0, 120, -.09), tc("#86c44e"), c=FAR)
    b = T.box("ballast", (24, 1.24, .06), (2, 0, .0), GRAVEL); T.uv_box(b, 1.1); m, rl = MB(), MB()
    for i in range(60): m.box((.16, .98, .05), (-8 + i * .36, 0, .045))
    for s in (-1, 1): rl.box((22, .05, .06), (2, s * .30, .085)); rl.box((22, .08, .02), (2, s * .30, .112))
    m.obj("sleepers", SLEEP, W); rl.obj("rails", STEEL_, W)
    for nm, y0, y1 in (("pn", -4.6, -.62), ("pf", .62, 2.4)):                        # platforms
        o = T.box(nm, (20, y1 - y0, ZP - .05), (2, (y0 + y1) / 2, (ZP - .05) / 2), T.toon("rw_pside", "#b98a6a")); q = T.box(nm + "t", (20, y1 - y0, .05), (2, (y0 + y1) / 2, ZP - .025), PLANK); T.uv_box(q, 1.5)
        ye = y1 if nm == "pn" else y0; T.box(nm + "e", (20, .13, .062), (2, ye + (-.065 if nm == "pn" else .065), ZP - .029), TRIMW)
    # station house
    X0, X1, Y, H = .35, 5.6, 2.4, 2.75; o = T.box("house", (X1 - X0, 2.4, H), ((X0 + X1) / 2, Y + 1.2, H / 2 + .1), WALL); T.uv_box(o, 1.4); fr, gl, sh = MB(), MB(), MB()
    for x in (1.0, 2.9, 4.8): window3d(fr, gl, x, Y, 1.55, .62, .95, 1, sh=sh)
    for x in (1.95, 3.85): fr.box((.86, .10, 1.95), (x, Y - .03, ZP + .95)); d = T.box(f"door{x}", (.70, .06, 1.80), (x, Y - .07, ZP + .90), T.toon("rw_door", "#2f8f6a")); T.ell(f"knob{x}", (.03,) * 3, (x + .25, Y - .13, ZP + .85), BRS, seg=10, rings=6)
    for x in (X0 + .04, X1 - .04): fr.box((.14, .10, H), (x, Y - .02, H / 2 + .1))
    fr.box((X1 - X0 + .1, .10, .16), ((X0 + X1) / 2, Y - .03, H + .02)); fr.obj("hfr", TRIMW, W); gl.obj("hgl", glass_mat("blue", (2, 3), 1), W, "plane"); sh.obj("hsh", T.toon("rw_shut", "#3a7fc4"), W)
    a = math.atan2(1.15, 1.5)
    for s in (-1, 1): r = T.box(f"roof{s}", (X1 - X0 + .7, 1.95, .12), ((X0 + X1) / 2, Y + 1.2 + s * .78, H + .62), ROOFB, rot=(-s * a, 0, 0)); T.uv_box(r, 1.8)
    gb = MB()
    for x in (X0, X1): gb.box((.06, .06, .06), (x, Y + 1.2, H))
    gb.obj("gb", TRIMW, W); bm = bmesh.new(); vs = [[bm.verts.new((x, y, z)) for y, z in ((Y, H + .1), (Y + 2.4, H + .1), (Y + 1.2, H + 1.05))] for x in (X0 + .02, X1 - .02)]
    bm.faces.new(vs[0]); bm.faces.new(vs[1][::-1]); T.mesh_obj("gable", bm, WALL, W, smooth=False)
    T.box("chim", (.42, .42, 1.1), (1.5, Y + 1.5, H + 1.15), M["brick2"]); T.box("chimt", (.52, .52, .12), (1.5, Y + 1.5, H + 1.74), TRIMW)
    c = T.box("canopy", (X1 - X0 + .5, 1.25, .08), ((X0 + X1) / 2, Y - .55, 2.52), ROOFB, rot=(.16, 0, 0)); T.uv_box(c, 1.4); sc_ = MB(); n = 26        # platform roof with a scalloped edge
    for i in range(n): x = X0 - .25 + (X1 - X0 + .5) * (i + .5) / n; sc_.tri([(x - .11, 2.42), (x + .11, 2.42), (x, 2.24)], Y - 1.20, Y - 1.16)
    sc_.obj("scal", TRIMW, W)
    for x in (.45, 2.42, 4.4): T.cyl(f"cp{x}", .045, 2.1, (x, Y - 1.02, ZP + 1.05), T.toon("rw_post", "#d8504a")); T.cyl(f"cpb{x}", .08, .10, (x, Y - 1.02, ZP + .05), IRON)
    T.cyl("clk", .20, .07, (2.42, Y - 1.20, 2.06), IRON, rot=(math.pi / 2, 0, 0)); T.cyl("clkf", .165, .02, (2.42, Y - 1.245, 2.06), T.flat("rw_face", "#fff7e2"), c="noline", rot=(math.pi / 2, 0, 0))
    rod("ch1", (2.42, Y - 1.262, 2.06), (2.42, Y - 1.262, 2.18), .010, INKF, c="noline"); rod("ch2", (2.42, Y - 1.262, 2.06), (2.50, Y - 1.262, 2.04), .012, INKF, c="noline")
    bench("bn", 1.05, 2.05, W, 0); bpy.data.objects["bn"].location.z = ZP
    # water tower
    tx, ty = -2.9, 3.4; q = MB()
    for sx in (-1, 1):
        for sy in (-1, 1): q.box((.14, .14, 2.3), (tx + sx * .55, ty + sy * .55, 1.15))
        q.beam((tx - .55 * sx, .4), (tx + .55 * sx, 2.1), .09, .07, ty - .60)
    q.box((1.5, 1.5, .12), (tx, ty, 2.32)); q.obj("wtl", OAK, W); wt = T.cyl("wtk", .74, 1.35, (tx, ty, 3.05), T.toon("rw_tank", "#ffffff", tex=P.planks("rw_tank", "#4f9ad0", "#28577e", 8, size=512)), seg=32); T.uv_box(wt, .9)
    for z in (2.6, 3.4): T.cyl(f"wth{z}", .765, .07, (tx, ty, z), IRON, seg=32)
    T.cyl("wtr", .90, .55, (tx, ty, 4.0), T.toon("rw_trf", "#d8504a"), seg=32, r2=.05); rod("wts", (tx + .7, ty - .3, 2.55), (tx + 1.15, ty - .9, 2.15), .06, IRON)
    # country
    for i, (x, y, rx, rz, col) in enumerate(((-16, 34, 15, 6.0, "#7cc25a"), (10, 40, 20, 8.0, "#69b45c"), (34, 36, 16, 6.5, "#8acb58"), (-40, 48, 22, 9, "#6db36a"), (22, 60, 34, 13, "#7fb6a4"), (-12, 66, 36, 14, "#86b9b4"), (58, 54, 26, 10, "#76ba62"))): T.ell(f"hill{i}", (rx, 9, rz), (x, y, 0), tc(col), c=FAR, seg=40, rings=18)
    for i, (x, y, h, r) in enumerate(((-1.0, 5.6, 1.7, .95), (-4.6, 4.6, 1.5, .9), (-5.6, 8, 2.0, 1.2), (.0, 9.5, 2.1, 1.25), (7.2, 5.0, 2.0, 1.1), (9.4, 7.5, 2.2, 1.3), (6.6, 10, 2.3, 1.4), (-8.6, 11, 2.2, 1.4), (12.5, 12, 2.4, 1.5), (-2.2, 14, 2.2, 1.5))): tree(f"tr{i}", x, y, h, W if y < 6 else FAR, r, i, low=y > 6)
    for i, a in enumerate(((-24, 118, 34, 7), (20, 130, 44, 9), (-44, 140, 56, 11), (46, 120, 30, 7), (2, 150, 62, 10), (74, 130, 46, 9))): cloud(f"cl{i}", *a, 310 + i)
    fe = MB()
    for i in range(16): fe.box((.09, .06, .72), (-7.6 + i * .42, 2.62, .36))
    for z in (.28, .56): fe.box((6.6, .04, .08), (-4.45, 2.66, z))
    fe.obj("fence", TRIMW, W)
    for i, x in enumerate((-5.2, 7.6, 13)): T.cyl(f"tel{i}", .06, 4.6, (x, 3.6, 2.3), BARK, seg=10); T.box(f"tela{i}", (.9, .08, .08), (x, 3.6, 4.2), BARK)
    # things people travel with (far platform)
    case("s0", .15, 1.62, .46, .30, .30, "#c8493e"); case("s1", .18, 1.62, .38, .26, .20, "#f2b63a", ZP + .30); case("s2", -.42, 1.70, .34, .28, .42, "#7a4fae"); churn("mc0", -1.0, 1.6); churn("mc1", -1.36, 1.8); churn("mc2", -1.30, 1.42, .85)
    barrel("bb0", -2.0, 1.85, s_=.95).location.z += ZP; case("s3", 3.0, 1.75, .5, .32, .32, "#2f8f6a"); churn("mc3", 3.6, 1.8)
    # near platform, away from the walking line
    case("n0", -2.02, -1.02, .44, .30, .30, "#c8493e", yaw=.2); case("n1", -2.0, -1.02, .34, .24, .20, "#3f8fd0", ZP + .30, yaw=-.1); churn("nc0", -.20, -1.02, .9); churn("nc1", .16, -1.12, 1.0)
def case(n, x, y, w, d, h, col, z=ZP, yaw=0.0):
    r = grp_root(n, x, y, W, yaw); r.location.z = z; k = tc(col); ps = [T.box(n + "b", (w, d, h), (0, 0, h / 2), k, c=W)]; m = MB()
    for sx in (-.28, .28): m.box((.045, d + .016, h + .016), (sx * w, 0, h / 2))
    m.obj(n + "s", T.toon("rw_strap", "#6a3f2a"), W).parent = r; hd = torus(n + "h", .055, .012, (0, 0, h), (math.pi / 2, 0, 0), T.toon("rw_strap", "#6a3f2a"), seg=16, rs=6)
    for o in (ps[0], hd): o.parent = r
    return r
def churn(n, x, y, s=1.0, z=ZP):
    o = lathe(n, [(0, 0), (.14, 0), (.155, .03), (.155, .30), (.145, .36), (.085, .45), (.085, .50), (.115, .52), (.115, .56), (.06, .60), (0, .60)], STEEL_, W, 24, smooth=True); o.location = (x, y, z); o.scale = (s,) * 3
    for sx in (-1, 1): t = torus(f"{n}h{sx}", .045, .012, (sx * .125, 0, .42), (math.pi / 2, 0, 0), STEEL_, seg=14, rs=6); t.parent = o
    return o
set_()

# ================================================================ locomotive: chunky, front to -x, origin on the rail top under the middle
FLOOR = .62; RAIL = .12; WR = .30; CABX = .86
class Loco:
    def __init__(s, n, col, cab, stripe, tail=True, side=-1, coach="#e0574a"):
        s.n = n; r = s.root = _em(n); s.wh = []; c1 = T.toon("lc" + col[1:], col, gloss=.45); c2 = T.toon("lc" + cab[1:], cab, gloss=.2); c3 = T.toon("lc" + stripe[1:], stripe); Q = []; X = (0, math.pi / 2, 0); Yx = (math.pi / 2, 0, 0)
        def add(o): Q.append(o); return o
        add(T.cyl(n + "boil", .43, 1.18, (-.12, 0, 1.06), c1, seg=40, rot=X)); add(T.cyl(n + "smk", .455, .22, (-.78, 0, 1.06), IRON, seg=40, rot=X))
        for x in (-.52, -.14, .24): add(torus(f"{n}bd{x}", .432, .018, (x, 0, 1.06), X, BRS, seg=40, rs=8))
        dr = add(lathe(n + "door", [(0, .085), (.13, .078), (.28, .045), (.36, 0), (0, 0)], c1, W, 36, smooth=True)); dr.rotation_euler = (0, -math.pi / 2, 0); dr.location = (-.89, 0, 1.06)
        add(torus(n + "drr", .37, .022, (-.89, 0, 1.06), X, BRS, seg=40, rs=8)); k = add(lathe(n + "drk", [(0, .05), (.05, .035), (.06, 0), (0, 0)], BRS, W, 20, smooth=True)); k.rotation_euler = (0, -math.pi / 2, 0); k.location = (-.965, 0, 1.06)
        s.ch = _em(n + "chp"); s.ch.location = (-.74, 0, 1.44); s.ch.parent = r
        for o in (lathe(n + "chi", [(.0, 0), (.15, 0), (.12, .06), (.10, .14), (.115, .34), (.20, .56), (.20, .62), (.14, .66), (.10, .66), (.09, .5), (0, .5)], IRON, W, 28, smooth=True), torus(n + "chr", .198, .022, (0, 0, .59), (0, 0, 0), BRS, seg=30, rs=8)): o.parent = s.ch
        d = add(lathe(n + "dome", [(0, .30), (.07, .29), (.13, .24), (.155, .16), (.155, .04), (.19, 0), (0, 0)], BRS, W, 28, smooth=True)); d.location = (-.26, 0, 1.45)
        w = add(lathe(n + "whs", [(0, .22), (.025, .20), (.045, .17), (.045, .09), (.018, .08), (.018, 0), (0, 0)], BRS, W, 18, smooth=True)); w.location = (.08, 0, 1.46); s.whl = V((.08, 0, 1.72))
        f = MB(); f.box((2.35, .66, .14), (.18, 0, .50)); f.box((.14, 1.02, .24), (-1.00, 0, .46)); f.box((1.0, .10, .06), (-.35, .44, .66)); f.box((1.0, .10, .06), (-.35, -.44, .66)); add(f.obj(n + "fr", c3, W))
        for sy in (-1, 1):
            add(T.cyl(f"{n}bf{sy}", .06, .16, (-1.13, sy * .32, .46), STEEL_, seg=16, rot=X)); add(T.cyl(f"{n}bg{sy}", .13, .05, (-1.22, sy * .32, .46), IRON, seg=24, rot=X))
        # cab: low walls, posts, curved roof; big open windows so the driver is seen
        cb = MB(); x0, x1 = .47, 1.27; cb.box((x1 - x0, .94, .07), ((x0 + x1) / 2, 0, FLOOR - .035))
        for sy in (-1, 1): cb.box((x1 - x0, .05, .62), ((x0 + x1) / 2, sy * .47, FLOOR + .28))
        for sy in (-1, 1):                                                        # framed panel with a brass star on each side
            fp = MB(); [fp.box(a, b) for a, b in (((.62, .02, .025), ((x0 + x1) / 2, sy * .50, FLOOR + .06)), ((.62, .02, .025), ((x0 + x1) / 2, sy * .50, FLOOR + .49)), ((.025, .02, .455), (x0 + .09, sy * .50, FLOOR + .275)), ((.025, .02, .455), (x1 - .09, sy * .50, FLOOR + .275)))]; add(fp.obj(f"{n}pan{sy}", c1, W)); o = add(star(f"{n}pst{sy}", "#f7bd2f")); o.scale = (.13,) * 3; o.location = ((x0 + x1) / 2, sy * .502, FLOOR + .275)
        cb.box((.05, .94, .72), (x0 + .02, 0, FLOOR + .30)); add(cb.obj(n + "cab", c2, W)); q = MB()
        for sy in (-1, 1):
            q.box((x1 - x0 + .06, .09, .06), ((x0 + x1) / 2, sy * .47, FLOOR + .60))
            for x in (x0 + .03, x1 - .03): q.box((.05, .05, 1.16), (x, sy * .465, FLOOR + 1.10))
            q.box((x1 - x0, .06, .07), ((x0 + x1) / 2, sy * .465, FLOOR + 1.66))
        add(q.obj(n + "cabp", c3, W)); bm = bmesh.new(); R = []
        for i in range(13): y = -.60 + 1.2 * i / 12; z = FLOOR + 1.70 + .16 * (1 - (y / .60) ** 2); R.append([bm.verts.new(p) for p in ((x0 - .16, y, z), (x1 + .16, y, z), (x1 + .16, y, z + .07), (x0 - .16, y, z + .07))])
        for a, b in zip(R, R[1:]):
            for i in range(4): bm.faces.new((a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i]))
        bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); add(T.mesh_obj(n + "roof", bm, c1, W, smooth=False))
        for sy in (side,):                                                         # the far wheels are never seen
            for x, rr in ((-.10, WR), (.62, WR), (-.68, .19)): s.wheel(f"{n}w{x}{sy}", x, sy * .36, rr, c3)
        s.rod = [add(T.box(f"{n}cr{sy}", (.84, .035, .07), (0, 0, 0), STEEL_, c=W)) for sy in (-1, 1)]
        add(T.cyl(n + "cyl0", .12, .30, (-.62, -.44, .50), c1, seg=20, rot=X)); add(T.cyl(n + "cyl1", .12, .30, (-.62, .44, .50), c1, seg=20, rot=X))
        if tail:                                                                   # tender with coal, one coach
            t = MB(); t.box((.92, .92, .56), (1.88, 0, .84)); add(t.obj(n + "td", c1, W)); t = MB(); t.box((.98, .98, .06), (1.88, 0, 1.13)); t.box((.98, .60, .12), (1.88, 0, .48)); t.box((.2, .12, .08), (1.36, 0, .46)); t.box((.3, .12, .08), (2.45, 0, .46)); add(t.obj(n + "td2", c3, W)); rr = random.Random(3)
            for i in range(16): u = rr.uniform(.10, .15); add(T.mesh_obj(f"{n}co{i}", T.bm_sphere(u, 7, 5), COAL, W, smooth=False)).location = (1.88 + rr.uniform(-.33, .33), rr.uniform(-.33, .33), 1.14 + rr.uniform(0, .10))
            for x in (1.62, 2.14, 2.95, 4.35):
                for sy in (side,): s.wheel(f"{n}v{x}{sy}", x, sy * .36, .20, c3)
            ck = T.toon("lc" + coach[1:], coach, gloss=.2); o = add(T.box(n + "cc", (2.1, .98, .95), (3.65, 0, 1.08), ck, c=W)); t, g = MB(), MB()
            t.box((2.16, 1.02, .07), (3.65, 0, 1.06)); t.box((2.16, .70, .14), (3.65, 0, .52)); [window3d(t, g, 2.88 + i * .515, -.49, 1.32, .30, .30, 1, hood=False, sill=False, ft=.04) for i in range(4)]; add(t.obj(n + "cct", TRIMW, W)); add(g.obj(n + "ccg", glass_mat("blue", (1, 1), 2), W, "plane")); add(T.box(n + "ccr", (2.36, 1.14, .10), (3.65, 0, 1.60), T.toon("rw_cr", "#4c74b8"), c=W)); add(T.box(n + "ccs", (2.2, .7, .10), (3.65, 0, 1.70), T.toon("rw_cr", "#4c74b8"), c=W))
        for o in Q: o.parent = r
    def wheel(s, n, x, y, r, mat):
        e = _em(n); e.location = (x, y, r); e.parent = s.root; ps = [torus(n + "t", r - .035, .035, (0, 0, 0), (math.pi / 2, 0, 0), mat, seg=28, rs=8), T.cyl(n + "h", r * .22, .10, (0, 0, 0), BRS, seg=16, rot=(math.pi / 2, 0, 0))]
        for i in range(4): ps.append(T.box(f"{n}s{i}", ((r - .03) * 2, .035, .035), (0, 0, 0), mat, c=W, rot=(0, i * math.pi / 4, 0)))
        ps.append(T.cyl(n + "d", r * .86, .02, (0, 0, 0), IRON, seg=24, rot=(math.pi / 2, 0, 0)))
        for o in ps: o.parent = e
        s.wh.append((e, r))
    def at(s, x, flip=False, z=0.0, tilt=0.0, slip=0.0):
        s.x = x; s.flip = flip; s.root.location = (x, 0, RAIL + z); s.root.rotation_euler = (0, tilt, math.pi if flip else 0)
        for e, r in s.wh: e.rotation_euler.y = (x + slip) / r
        a = (x + slip) / WR; p = V((math.sin(a) * .17, 0, WR + math.cos(a) * .17))
        for o, sy in zip(s.rod, (-1, 1)): o.location = (.26 + p.x, sy * .44, p.z)
        bpy.context.view_layer.update()
    def w(s, p): return s.root.matrix_world @ V(p)
    def show(s, on): hide([s.root], not on)
HL = Loco("hl", "#17a3a0", "#ffe3a3", "#e0574a"); PL = Loco("pl", "#8a55c8", "#ffd9a8", "#f08a2c", tail=False, side=1)
LEV = _em("lev"); LEV.parent = HL.root; LEV.location = (.66, -.36, FLOOR)
for o in (rod("lev1", (0, 0, 0), (0, 0, .86), .018, STEEL_, c="noline"), T.ell("lev2", (.034,) * 3, (0, 0, .88), T.flat("rw_knob", "#e0574a"), c="noline", seg=16, rings=10)): o.parent = LEV; _hull(o, .005, taper=0)
CORD = [rod("cord", (0, 0, 0), (0, 0, 1), 1, T.toon("rw_rope", "#ffe9b8"), c="noline"), torus("cordr", .042, .013, (0, 0, 0), (math.pi / 2, 0, 0), T.toon("rw_rope", "#ffe9b8"), c="noline", seg=20, rs=8)]
for o, k in zip(CORD, (0, .005)): k and _hull(o, k, taper=0)
CTOP = V((1.12, -.42, FLOOR + 1.72))
def cord(p):
    a = HL.w(CTOP); p = V(p); T.stick(CORD[0], a, p + V((0, 0, .04)), .010); CORD[1].location = p
def patchx(n, w, mat):
    r = _em(n)
    for i, a in enumerate((.75, -.75)): o = box(f"{n}{i}", w, .012 + .004 * i, w * .30, (0, 0, 0), mat, .004); o.rotation_euler = (0, a, 0); o.parent = r; _hull(o, .004, taper=0)
    return r
PLS = T.toon("rw_plas", "#ffc79a", shadow=(.78, .62, .72)); NP = patchx("npl", .30, PLS); NP.parent = HL.root; NP.location = (-.99, -.12, 1.22); NP.rotation_euler = (0, 0, -math.pi / 2)

# ================================================================ signal post: base, spindle with a crank, lamp on top. Turning the crank turns the lamp
WLIT = T.flat("rw_wlit", "#fffef6", 2.4)
PX, PY = -.90, -1.20; LK_ = 1.62; LZ = 2.36; CRZ = ZP + .86; CR = .11
POST = []
def post():
    a = lathe("spb", [(0, 0), (.17, 0), (.17, .05), (.09, .09), (.065, .16), (.06, .62), (.085, .64), (.085, .70), (0, .70)], IRON, W, 28, smooth=True); a.location = (PX, PY, ZP); POST.append(a)
    t = torus("spt", .064, .02, (PX, PY, ZP + .36), (0, 0, 0), BRS, seg=24); POST.append(t)
post(); SPN = _em("spn"); SPN.location = (PX, PY, 0); POST.append(SPN); LA = Lamp("la", LK_); LA.root.parent = SPN; LA.root.location = (0, -.15 * LK_, LZ)
WB = T.toon("rw_whb", "#fff3dc"); RB = T.toon("rw_rdb", "#e0574a")
zz = ZP + .70
for i in range(5): h_ = (LZ - .20 * LK_ - zz) / 5; o = T.cyl(f"sps{i}", .034, h_, (0, 0, zz + h_ * (i + .5)), (WB, RB)[i % 2], seg=18); o.parent = SPN
for o in (rod("crk", (0, 0, CRZ - .06), (0, -CR, CRZ - .06), .020, STEEL_, c="noline"), rod("crh", (0, -CR, CRZ - .07), (0, -CR, CRZ + .10), .024, RB, c="noline")): o.parent = SPN; _hull(o, .005, taper=0)
o = T.cyl("spc", .11, .04, (0, 0, LZ - .20 * LK_ - .01), BRS, seg=24); o.parent = SPN
PB = {o: o.location.copy() for o in POST}; _slot(bpy.data.objects["la_w"], WLIT)
def movepost(dx=0, dy=0, dz=0):
    for o in POST: o.location = PB[o] + V((dx, dy, dz))
def crank(): return SPN.matrix_world @ V((0, -CR, CRZ + .03))
def halo(n, col, r):
    """soft light behind the lantern: three rings and slow rays"""
    root = _em(n)
    for i, (k, a) in enumerate(((1.0, .22), (.82, .30), (.66, .45))):
        bm = bmesh.new(); N = 48; bm.faces.new([bm.verts.new((k * r * math.sin(math.tau * j / N), 0, k * r * math.cos(math.tau * j / N))) for j in range(N)])
        o = T.mesh_obj(f"{n}{i}", bm, T.flat(f"halo{col[1:]}{i}", col, 1.3, alpha=a), "noline"); o.parent = root; o.location.y = -.006 * i; o.visible_shadow = False
    bm = bmesh.new()
    for j in range(12): a = math.tau * j / 12; L = r * (1.55 if j % 2 else 1.32); w = .13; bm.faces.new([bm.verts.new(p) for p in ((.4 * r * math.sin(a - w), 0, .4 * r * math.cos(a - w)), (L * math.sin(a), 0, L * math.cos(a)), (.4 * r * math.sin(a + w), 0, .4 * r * math.cos(a + w)))])
    o = T.mesh_obj(n + "ry", bm, T.flat(f"halo{col[1:]}r", col, 1.3, alpha=.38), "noline"); o.parent = root; o.location.y = .006; o.visible_shadow = False
    return root
HAL = {c: halo("hal" + c, ON[c], .56) for c in ("red", "green", "white", "yellow")}
GS = [gleamstar(f"gs{i}", "#fffbe8") for i in range(3)]
def glow(c, p, k=1.0, f=0):
    h = HAL[c]; q = (cam.location - V(p)).normalized(); h.location = V(p) - q * .44 * k; h.rotation_euler = q.to_track_quat("-Y", "Z").to_euler(); h.children[-1].rotation_euler.y = f * .02; k = k * (1 + .04 * math.sin(f * .35)); h.scale = (k,) * 3
# two new lamps on their own mast (last shot)
NM = [];  NX, NY = -.93, -1.10; NK = 1.12
def mast():
    a = lathe("nmb", [(0, 0), (.17, 0), (.17, .05), (.09, .09), (.055, .16), (.05, 2.34), (.09, 2.36), (.09, 2.40), (.05, 2.46), (0, 2.48)], IRON, W, 28, smooth=True); a.location = (NX, NY, ZP); NM.append(a)
    for i in range(3): o = T.cyl(f"nms{i}", .056, .16, (NX, NY, ZP + .35 + .28 * i), WB, seg=18); NM.append(o)
    for i, z in enumerate((NZ1, NZ2)): zt = z + .385 * NK + .045; NM.append(rod(f"nma{i}", (NX, NY, zt), (NX, NY - .36, zt), .022, BRS)); NM.append(rod(f"nmh{i}", (NX, NY - .35, zt), (NX, NY - .35, zt + .05), .022, BRS)); NM.append(rod(f"nmk{i}", (NX, NY, zt - .20), (NX, NY - .20, zt), .016, IRON))
NZ1, NZ2 = ZP + 1.86, ZP + 1.13
mast(); LG = Lamp("lg", NK, "#30355a"); LY = Lamp("ly", NK, "#30355a"); HOOK = [V((NX, NY - .26 - .15 * NK, z)) for z in (NZ1, NZ2)]
STEP = case("stp", 0, 0, .60, .44, .42, "#c8493e")

# ================================================================ cast
EN = engineer("en"); SM = signalman("sm"); E2 = engineer("e2", 9, shirt="#e8a02c", cap="#7a55b8", moustache=False); MEN = [EN, SM, E2]
def smudges(a, seed):
    """soot spots on a clean face: cheeks, chin and shirt, never over the eyes or the mouth"""
    m = T.flat("rw_soot", "#6f6872"); rr = random.Random(seed); hb = C._head_bm(); bv = BVHTree.FromBMesh(hb); tb = BVHTree.FromBMesh(C._bean_bm(C.TOR_RX, C.TOR_RY, C.TOR_RZ)); out = []
    for i, (x, z, w, h, par, t) in enumerate(((-.150, -.045, .046, .040, a.ch.head, bv), (.145, -.085, .050, .032, a.ch.head, bv), (.020, -.165, .044, .018, a.ch.head, bv), (.165, .035, .026, .022, a.ch.head, bv), (-.035, .02, .040, .034, a.ch.torso, tb), (.055, -.06, .034, .042, a.ch.torso, tb))):
        bm = bmesh.new(); f3 = lambda px, pz, o: (lambda q: q[0] + q[1] * o)(t.ray_cast(V((px, -1, pz)), V((0, 1, 0)))); c = bm.verts.new(f3(x, z, .006)); n = 22; ph = rr.uniform(0, 6); R = [[], []]
        for k in (0, 1):
            for j in range(n): q = math.tau * j / n; r = (.55 if k == 0 else 1) * (1 + .16 * math.sin(3 * q + ph) + .10 * math.sin(5 * q + 2 * ph)); R[k].append(bm.verts.new(f3(x + w * r * math.cos(q), z + h * r * math.sin(q), .006)))
        for j in range(n): bm.faces.new((c, R[0][j], R[0][(j + 1) % n])); bm.faces.new((R[0][j], R[1][j], R[1][(j + 1) % n], R[0][(j + 1) % n]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{a.ch.name}_soot{i}", bm, m, "noline"); o.parent = par; o.visible_shadow = False; out.append(o)
    return out
SOOT = {a: smudges(a, i) for i, a in enumerate(MEN)}
def sooty(a, on): hide(SOOT[a], not on)
HATS = {a: [o for o in a.ch.head.children if any(o.name.startswith(a.ch.name + q) for q in ("_cp", "_cpb", "_cpv", "_cpk"))] for a in MEN}; HB = {o: (o.location.copy(), o.rotation_euler.copy()) for v in HATS.values() for o in v}
def hat(a, up=0.0, dx=0.0, rock=0.0):
    M0 = Matrix.Translation((dx, 0, up)) @ Matrix.Translation((0, 0, RZ * .5)) @ Matrix.Rotation(rock, 4, "Y") @ Matrix.Translation((0, 0, -RZ * .5))
    for o in HATS[a]: l, r = HB[o]; o.matrix_basis = M0 @ Matrix.Translation(l) @ r.to_matrix().to_4x4()
def plaster(a, x=.140):
    bv = C._head_bm(); t = BVHTree.FromBMesh(bv); z = RZ * .16; h = t.ray_cast(V((x, -1, z)), V((0, 1, 0))); r = patchx(a.ch.name + "_pl", .115, PLS); r.parent = a.ch.head; r.location = h[0] + h[1] * .008; r.rotation_euler = (-h[1]).to_track_quat("Y", "Z").to_euler(); return r
PLA = {SM: plaster(SM), EN: plaster(EN, -.145)}
def fist(n):
    r = _em(n); a = T.ell(n + "a", (.040, .034, .036), (0, 0, 0), INKF, c="noline", seg=18, rings=12); b = rod(n + "b", (0, 0, 0), (0, 0, .085), .017, INKF, c="noline"); c = T.ell(n + "c", (.017,) * 3, (0, 0, .085), INKF, c="noline", seg=12, rings=8)
    for o in (a, b, c): o.parent = r
    return r
TH = [fist("th0"), fist("th1")]
def thumb(i, a, s, k=1.0): TH[i].location = a.ch.hand_world(s); TH[i].scale = (max(k, .001),) * 3
MUG = _em("mug")
for o, k in ((lathe("mugb", [(0, 0), (.045, 0), (.05, .10), (.042, .10), (.040, .02), (0, .02)], T.toon("rw_mug", "#ffffff"), "noline", 24, smooth=True), .005), (torus("mugh", .028, .008, (.062, 0, .05), (math.pi / 2, 0, 0), T.toon("rw_mug", "#ffffff"), c="noline", seg=18, rs=6), .003), (T.cyl("mugs", .0485, .018, (0, 0, .055), T.flat("rw_mb", "#3f8fd0"), c="noline"), 0)): o.parent = MUG; k and _hull(o, k, taper=0)

# ================================================================ smoke, steam, stars
SMK = puffs(12); STM = puffs(8)
for o in STM: o.name = "st" + o.name
def _cloud(n, c, sh): return soft("bm_" + n, c, shade=sh, lo=.1, hi=1.65)
CLD = [_cloud("w", "#ffffff", (.70, .66, .82)), _cloud("p", "#ffe2ae", (.80, .62, .62)), _cloud("l", "#d9d2e6", (.68, .64, .80)), _cloud("f", "#ffb52e", (1, .55, .30))]
BIG = puffs(26); FIRE = puffs(7)
for i, o in enumerate(BIG + FIRE): o.name = f"boom{i}"; o.data.materials[0] = CLD[3] if i >= 26 else CLD[(1, 0, 2)[i % 3]]
def _flash(name, n, col, r0=.62):
    bm = bmesh.new(); bm.faces.new([bm.verts.new((math.sin(math.pi * i / n) * (1 if i % 2 == 0 else r0) * (1 + .12 * math.sin(i * 2.4)), 0, math.cos(math.pi * i / n) * (1 if i % 2 == 0 else r0) * (1 + .12 * math.sin(i * 2.4)))) for i in range(2 * n)]); o = T.mesh_obj(name, bm, T.flat("bst" + col[1:], col, 1.0), "noline", smooth=False); o.visible_shadow = False; return o
FLASH = [_flash("fl0", 13, INK), _flash("fl1", 13, "#ff7a2b"), _flash("fl2", 13, "#ffe03a"), _flash("fl3", 13, "#fffbe0")]
STARS = [star(f"sp{i}", ("#ffd84a", "#fff3b0", "#ff9d3c")[i % 3]) for i in range(12)]; DZ = [star(f"dz{i}", "#ffd84a") for i in range(12)]
for o in DZ + STARS: _hull(o, .10, taper=0)
def zero(os_):
    for o in os_: o.scale = (0, 0, 0)
def face_cam(o): o.rotation_euler = (cam.location - o.location).to_track_quat("-Y", "Z").to_euler()
def chimney(f, xf, per=7, on=None, size=1.0, life=42, dr=.55):
    """steady puffs: number i leaves the chimney at frame i * per and stays in the air"""
    zero(SMK)
    for i in range(int((f - life) // per) + 1, int(f // per) + 1):
        a = f - i * per
        if a < 0 or (on and not on(i * per)): continue
        o = SMK[i % len(SMK)]; u = a / life; p = V((xf(i * per) - .74, 0, 2.24 + RAIL)); o.location = p + V((dr * u + .10 * math.sin(i * 2.4), .10 * math.sin(i), .16 + 1.35 * eo(u, 2))); k = size * (.13 + .20 * eo(u, 2)) * min(1, a / 3) * min(1, (1 - u) / .35); o.scale = (k,) * 3; o.rotation_euler = (0, .3 * math.sin(i * 2) + u * .4, D2(-10))
def steam(f, p, d, f0, f1, k=.10):
    """short jets of steam from p along d"""
    zero(STM)
    if f < f0: return
    for i, o in enumerate(STM):
        a = (f - f0 + i * 2) % 16; b = f - a
        if b < f0 or b > f1: continue
        u = a / 16; o.location = V(p) + V(d) * (.10 + .55 * eo(u, 2)) + V((.08 * math.sin(i * 2.2) * u, 0, .10 * math.cos(i * 1.7) * u)); s = k * (.45 + 1.1 * u) * min(1, a / 2) * min(1, (1 - u) / .4); o.scale = (s,) * 3; o.rotation_euler = (0, i, D2(-10))
def dizzy(f, i0, a, n=4, r=.27):
    h = head(a)
    for q in range(n): o = DZ[i0 + q]; w = f * .20 + q * math.tau / n; o.location = h + V((r * math.cos(w), r * .8 * math.sin(w), .47 + .03 * math.sin(w * 2))); o.scale = (.066,) * 3; face_cam(o); o.rotation_euler.rotate_axis("Y", f * .15 + q)

# ================================================================ where our train is
def step(f, a, b, n=3): u = max(0, min(1, (f - a) / (b - a))) * n; return (min(n, int(u)) + ss((u - int(u)) / .75)) / n if u < n else 1.0
XB = -2.72                                # where the buffers of our train meet the parked one
def hx(f):
    if f < CUT2:
        x = k1(f, (F0 - 1, 1.85), (172, .42), e=lambda t: 1 - (1 - t) ** 1.7)
        if f > 172: x += .05 * math.sin((f - 172) * .55) * math.exp(-(f - 172) / 7)
        x -= .42 * step(f, 206, 238, 3); u = max(0, f - 242); return x - .0028 * u ** 2 - .008 * u
    if f < CUT4: return -.46
    if f < CUT5: return lerp(.62, .02, ((f - CUT4) / (CUT5 - CUT4)) ** 1.25)
    if f < CUT6:
        c = XB + 1.245; n = f - BOOM; return c + (.082 * -n if n < 0 else .10 * math.sin(min(n, 6) / 6 * math.pi))
    if f < CUT7: return XB + 1.25
    return .20 - .62 * step(f, 505, 562, 6)
# ================================================================ shots
def driver(f, expr, yaw=-38, lx=0.0, ly=-.20, dz=0.0, **k):
    p = HL.w((CABX + lx, ly, FLOOR)); EN.at(p.x, p.y, yaw, p.z + dz); EN.pose(f, expr, **k)
def lever(a): LEV.rotation_euler = (0, a, 0); bpy.context.view_layer.update(); return LEV.matrix_world @ V((0, 0, .84))
def sill(x): return HL.w((CABX + x, -.47, FLOOR + .665))
RINGC = V((1.12, -.44, FLOOR + 1.02))
def lamp_yaw(f, base):
    """whole turn for every new colour; the glass changes while the back is to us"""
    y = base
    for c in (RED, GREEN, WHITE): y += -360 * ss((f - c + 8) / 11)
    return y
S1Y = -26
def shot_signal(f):
    x = hx(f); mv = f < 170 or 206 <= f < 238 or f > 242; HL.at(x, z=.008 * jit(f) if mv else 0, tilt=.022 * math.exp(-(f - 172) / 6) * math.cos((f - 172) * .6) if f >= 172 else 0, slip=-k1(f, (236, 0), (246, 1.6), e=lambda t: t) if f > 236 else 0)
    y = lamp_yaw(f, S1Y); SPN.rotation_euler = (0, 0, D2(y)); c = "white" if f < RED - 3 else "red" if f < GREEN - 3 else "green" if f < WHITE - 3 else "white"
    LA.glass(None if c == "white" else c); bpy.context.view_layer.update(); sp = max(math.sin(math.pi * ss((f - q + 8) / 11)) for q in (RED, GREEN, WHITE)); b = min(abs(f - q) if f >= q else 99 for q in (RED, GREEN, WHITE))
    LA.root.scale = (LK_ * (1 + .10 * math.exp(-b / 4) * math.cos(b * .9)),) * 3; glow(c, LA.root.matrix_world.translation, 1.0 * (1 - sp) + .25 * math.exp(-b / 5), f)
    ex = "smile" if f < 154 else "angry" if f < 192 else "neutral" if f < 199 else "worried" if f < 230 else "grin"
    SM.at(-1.17, -1.00, 2, ZP); SM.pose(f, ex, armL=crank(), armR=kv(f, (RED - 2, (-1.42, -.86, ZP + .52)), (RED + 5, (-1.36, -1.20, ZP + 1.0)), (GREEN - 8, (-1.36, -1.20, ZP + 1.0)), (GREEN, (-1.42, -1.10, ZP + .72)), (WHITE - 6, (-1.42, -1.10, ZP + .72)), (WHITE + 2, (-1.50, -.98, ZP + 1.24))) + V((0, 0, .03 * math.sin(f * .7) if f > WHITE else 0)), head_yaw=.18 * k1(f, (F0, 1), (150, -.6), (RED + 8, 1), (GREEN - 10, .2), (GREEN + 8, 1), (WHITE + 4, 1.6)), lean=.03 * sp, bob=.02 * abs(math.sin(f * .30)) if f > WHITE + 2 else 0); grip(SM, f, L=crank())
    br = k1(f, (RED - 1, -.10), (RED + 4, .42), (GREEN + 2, .42), (GREEN + 10, .10), (WHITE, .10), (WHITE + 6, -.20)); h = lever(br); ex = "smile" if f < RED else "shock" if f < 174 else "nervous" if f < 206 else "worried" if f < WHITE else "laugh" if f < 246 else "grin"
    jolt = .30 * math.exp(-(f - 171) / 5) if f >= 171 else .10 * ss((f - RED) / 6); sl = sill(.18) + V((0, 0, .0)); up = ss((f - WHITE - 1) / 6); r = sl.lerp(HL.w((1.02, -.52, FLOOR + 1.30 + .05 * math.sin(f * .8))), up)
    driver(f, ex, armR=h, armL=r, lean=.05 + jolt * .5 + (.05 if 206 < f < WHITE else 0), head_nod=jolt * .4, head_yaw=-.12, bob=.012 * jit(f) if mv else 0, look=-1 if ex in ("smile", "worried") else 0); grip(EN, f, R=h)
    chimney(f, hx, 9 if f < 236 else 5, on=lambda q: q < 168 or q > 206, size=1.0 if f < 236 else 1.15); steam(f, HL.w((-1.0, -.45, .42)), (-.5, -.8, .1), 168, 184, .15) if f < 200 else steam(f, HL.w(HL.whl), (.2, -.1, 1), WHITE, WHITE + 16, .11)
def shot_bad(f):
    HL.at(hx(f), z=.003 * jit(f * .4)); SPN.rotation_euler = (0, 0, D2(-8)); LA.glass(None); bpy.context.view_layer.update(); glow("white", LA.root.matrix_world.translation, 1.0, f); t = ss((f - 265) / 5); h = lever(.05)
    SM.at(-.62, -.98, lerp(28, 4, t), ZP); SM.pose(f, "grin" if f < 265 else "skeptical" if f < 279 else "bored", armL=wp(SM, (.17, -.16, .62)), armR=wp(SM, (-.16, -.12, .60)), head_yaw=lerp(.45, -.04, t), head_tilt=-.07 * ss((f - 275) / 6), look=0)
    driver(f, "grin" if f < 266 else "neutral" if f < 280 else "skeptical", yaw=lerp(-50, -4, t), armR=sill(-.20), armL=sill(.16), lean=.10, head_yaw=lerp(-.3, -.04, ss((f - 266) / 5)), head_tilt=.08 * ss((f - 277) / 6)); chimney(f, hx, 13, size=.8)
DK = LK_; G_ = 1.0
def glass_place(m): LA.disc.matrix_world = m @ Matrix.Scale(DK, 4)
def shot_lens(f):
    SPN.rotation_euler = (0, 0, D2(-10)); LA.glass("red"); LA.root.scale = (LK_,) * 3; bpy.context.view_layer.update(); R = LA.root.matrix_world; Rn = Matrix.Translation(R.translation) @ R.to_3x3().normalized().to_4x4(); r = .132 * DK
    zf = ZP + .012; c0 = Rn @ V((0, -.012 * DK, 0))
    if f < FALL:                                                                   # hinged at the lower edge: rattles, then tips forward
        w = ss((f - WOB) / 8) * (1 if f < 336 else 1.5); a = .19 * w * abs(math.sin((f - WOB) * .62)) + .55 * max(0, (f - FALL + 6) / 6) ** 2; ro = .22 * w * math.sin((f - WOB) * .85)
        glass_place(Rn @ Matrix.Translation((.012 * w * math.sin((f - WOB) * .85), -.012 * DK - .006 * w, 0)) @ Matrix.Translation((0, 0, -r)) @ Matrix.Rotation(a, 4, "X") @ Matrix.Translation((0, 0, r)) @ Matrix.Rotation(ro, 4, "Y"))
    else:
        n = f - FALL; h0 = c0.z - r * .2 - (zf + r); g = 2 * h0 / (HITG - FALL) ** 2; hp = [(HITG, 0)]; pk = [.62, .24, .08]; t = HITG; seg = None; z = h0 - .5 * g * n * n; tb = [HITG]
        for q in pk: tb.append(tb[-1] + 2 * math.sqrt(2 * q / g))
        if f >= HITG:
            z = 0.0
            for i, q in enumerate(pk):
                if tb[i] <= f < tb[i + 1]: s = f - tb[i]; z = math.sqrt(2 * q * g) * s - .5 * g * s * s
        u = min(1, (f - FALL) / (tb[-1] - FALL)); x = lerp(c0.x, -.62, u); y = lerp(c0.y - .16, -1.62, u); flat_ = ss((f - tb[2]) / 14); wob = .22 * math.exp(-(f - tb[-1]) / 8) * math.sin((f - tb[-1]) * .9) if f > tb[-1] else 0
        a = lerp(lerp(.55, .12, min(1, n / 8)), -math.pi / 2 + .02, flat_) + wob; zc = zf + z + r * abs(math.cos(a)) + .014; spin = -2.2 * math.pi * u * (2 - u)
        glass_place(Matrix.Translation((x, y, zc)) @ Matrix.Rotation(D2(-8), 4, "Z") @ Matrix.Rotation(a, 4, "X") @ Matrix.Rotation(spin, 4, "Y"))
        shot_lens.b = tb
    c = "red" if f < FALL else "white"; glow(c, R.translation, 1.0 + (.35 * ss((f - 402) / 6) if f > FALL else 0), f)
    if f >= 402:                                                                   # the lamp says: white
        for i, o in enumerate(GS): u = (f - 404 - i * 6) / 14; k = .11 * math.sin(math.pi * max(0, min(1, u))); o.location = Rn @ V(((-.15, .17, .05)[i] * 1.3, -.10, (.17, .10, -.18)[i] * 1.2)); o.scale = (k,) * 3; face_cam(o)
    # signalman: back half turned, tea and a tune
    sip = k1(f, (300, 0), (308, 1), (326, 1), (334, 0), (372, 0), (380, 1), (404, 1), (412, 0)); m = wp(SM.at(-1.30, -.90, 34, ZP), (.02, -.31, .74)).lerp(wp(SM, (.02, -.255, 1.035)), sip); hd = m + V((0, 0, .05)); sw = math.sin(f * .16)
    SM.pose(f, "happy" if f < 420 else "smile", armL=hd + (Matrix.Rotation(SM.yaw, 3, "Z") @ V((.065, 0, 0))), armR=wp(SM, (-.17, .03, .53)), head_nod=-.10 * sip + .04 * sw * (1 - sip), head_tilt=.07 * sw, bob=.008 * abs(sw)); MUG.location = m; MUG.rotation_euler = (-.55 * sip, 0, SM.yaw); MUG.rotation_euler = (Matrix.Rotation(SM.yaw, 3, "Z") @ Matrix.Rotation(.55 * sip * -1, 3, "X")).to_euler()
def shot_saw(f):
    HL.at(hx(f), z=.010 * jit(f)); movepost(-.35, 2.45, .30); SPN.rotation_euler = (0, 0, D2(34)); LA.glass(None); LA.root.scale = (LK_ * 1.15,) * 3; bpy.context.view_layer.update(); glow("white", LA.root.matrix_world.translation, 1.25, f); h = lever(-.05); pu = ss((f - WHIS + 6) / 5) - .0; dn = k1(f, (WHIS, 0), (WHIS + 3, .13), (WHIS + 6, .05), (WHIS + 9, .13)); c = HL.w(RINGC + V((0, 0, -dn))); cord(c)
    ex = "bored" if f < 440 else "confused" if f < 449 else "grin" if f < WHIS else "laugh"; sq = ss((f - 439) / 5) * (1 - ss((f - 449) / 4))
    driver(f, ex, yaw=-12, lx=-.10, ly=-.27, armR=h, armL=sill(.18).lerp(c + V((0, 0, .02)), pu), lean=.05 + .16 * sq, head_yaw=-.30 * ss((f - 436) / 5) * (1 - .7 * ss((f - 450) / 6)), bob=.012 * jit(f), look=-1 if f < 449 else 0); grip(EN, f, R=h, **({"L": c + V((0, 0, .02))} if f >= WHIS else {}))
    steam(f, HL.w(HL.whl), (.25, -.1, 1), WHIS + 1, 999, .20)
def shot_boom(f):
    n = f - BOOM; hit = n >= 0; HL.at(hx(f), z=.010 * jit(f) + (.12 * math.sin(min(1, n / 5) * math.pi) if hit else 0), tilt=.13 * math.sin(min(1, n / 5) * math.pi) if hit else 0); PL.at(XB - 1.245 - (.10 * math.sin(min(1, n / 5) * math.pi) if hit else 0), True, z=.10 * math.sin(min(1, n / 5) * math.pi) if hit else 0, tilt=.10 * math.sin(min(1, n / 5) * math.pi) if hit else 0)
    movepost(-.84, .05); SPN.rotation_euler = (0, 0, D2(4)); LA.glass(None); bpy.context.view_layer.update(); glow("white", LA.root.matrix_world.translation, 1.1, f); h = lever(-.05); dn = .13 if f % 8 < 5 else .06; c = HL.w(RINGC + V((0, 0, -dn))); cord(c)
    driver(f, "laugh" if f < 469 else "shock", yaw=-30, armR=h, armL=c + V((0, 0, .02)), lean=.06 + (.25 if hit else 0), bob=.012 * jit(f)); p = PL.w((CABX, .20, FLOOR)); E2.at(p.x, p.y, 28, p.z); E2.pose(f, "smile" if f < 466 else "shock", armL=wp(E2, (.24, -.20, .74)).lerp(wp(E2, (.32, -.16, 1.18)), ss((f - 466) / 3)), armR=wp(E2, (-.24, -.20, .74)).lerp(wp(E2, (-.32, -.16, 1.18)), ss((f - 466) / 3)))
    t = ss((f - 464) / 4); SM.at(-3.42, -1.15, 40, ZP); SM.pose(f, "happy" if f < 466 else "shock", armL=wp(SM, (.20, -.10, .60)).lerp(wp(SM, (.34, -.08, 1.12)), t), armR=wp(SM, (-.20, -.10, .60)).lerp(wp(SM, (-.34, -.08, 1.12)), t), head_yaw=.3 * t, bob=(.10 * math.sin(min(1, n / 5) * math.pi) if hit else 0))
    for a in MEN: hat(a, .30 * math.sin(min(1, n / 9) * math.pi) if hit else 0)
    chimney(f, hx, 4, size=1.1); steam(f, HL.w(HL.whl), (.2, -.1, 1), CUT5 - 16, 999, .12)
    if hit: burst(f, V((XB + .02, -.95, 1.30)), 1.62)
def burst(f, c, k, spread=1.0):
    """star flash, a ball of fire, then a round wall of cloud that thins out from the middle"""
    n = f - BOOM; c = V(c)
    for i, (o, r) in enumerate(zip(FLASH, (1.15, 1.06, .80, .50))): q = 1.25 * k * r * eo((n + 1) / 3, 2) * (1 - ss((n - 2) / 3)); o.scale = (max(q, 1e-4),) * 3; o.hide_render = q < .02; o.location = c + V((0, -.12 - .02 * i, 0)); o.rotation_euler = (0, .12 * n, 0)
    for i, o in enumerate(FIRE):
        a = i * 2.4; e = eo((n + 1) / 5, 2.4); q = .36 * k * min(1, (n + 1.5) / 3) * (1 - ss((n - 1.5) / 3.5)); o.location = c + V((math.cos(a) * .36, -.24 / k, math.sin(a) * .36)) * k * e; o.scale = (max(0, q),) * 3; o.rotation_euler = (0, i, 0)
    for i, o in enumerate(BIG):
        rr = ((i + .5) / 26) ** .5; a = i * 2.39996; e = eo((n + .6) / 5, 2.6); x, z = math.cos(a) * rr, math.sin(a) * rr; go = ss((f - CUT6 - .6 - 2.4 * rr - .5 * (i % 3)) / 7.5); r = .62 * e + .012 * max(0, n - 4) + .42 * go
        q = (.33 - .07 * rr) * min(1, (n + 1.2) / 4) * (1 - go) * (1 + .05 * math.sin(n * .5 + i)); o.location = c + V((x * r * 1.02, .10 * (1 - rr) - .02 * (i % 5), z * r * 1.45 + .012 * n + .30 * go * (z > -.2))) * k; o.scale = (max(0, q) * k,) * 3; o.rotation_euler = (0, .30 * math.sin(i) + .03 * n, 0)
    for i, o in enumerate(STARS):
        a = i * math.tau / 12 + .2; u = n / 12; k_ = .15 * k * math.sin(math.pi * min(1, u)); r = (.5 + 1.5 * eo(u, 2)) * k; o.location = V(c) + V((math.cos(a) * r * .75, -.95 * k, math.sin(a) * r)); o.scale = (k_,) * 3; face_cam(o); o.rotation_euler.rotate_axis("Y", u * 2 + i)
AX = XB + .02                             # middle of the sooty trio
def shot_soot(f):
    HL.at(hx(f), tilt=0); PL.at(XB - 1.25, True); s = f - CUT6; HL.ch.rotation_euler = (0, -.30, 0); PL.ch.rotation_euler = (0, -.26, 0)
    zs = ZP - .575 + .02
    for i, (a, x, yw, ex) in enumerate(((SM, -.53, 10, "shock"), (E2, .0, 0, "confused"), (EN, .53, -10, "shock"))):
        w = math.sin(f * .24 + i * 2.1); a.at(AX + x, -1.42, yw, zs); lg = ((.12, -.592, .575), (-.12, -.592, .575)); ex = ex if s < 11 else ("confused", "nervous", "worried")[i]
        a.pose(f, ex, armL=(.20, -.02, .60), armR=(-.20, -.02, .60), legs=lg, head_tilt=.13 * w, head_nod=.05 * math.cos(f * .24 + i), lean=-.04, nb=False); sooty(a, True); t = (s - 1 - i) / 8; hat(a, .42 * (1 - min(1, max(0, t)) ** 2) + (.05 * math.sin(math.pi * (t - 1) / .6) if 1 < t < 1.6 else 0), 0, .10 * (1, -1, 1)[i]); dizzy(f, i * 4, a)
    burst(f, V((AX, -2.35, 1.22)), 1.12); chimney(f, lambda q: hx(f), 11, size=.7)
def lampw(l, p, tilt=0.0, yaw=-6): l.root.location = p; l.root.rotation_euler = (0, tilt, D2(yaw))
def shot_new(f):
    ti = min(6, (f - 505) / 9.5); x = hx(f); HL.at(x, z=.028 * abs(math.sin(ti * math.pi)) if 505 < f else 0, tilt=.012 * math.sin(ti * math.pi) if f > 505 else 0); HL.ch.rotation_euler = (0, -.10, 0); h = lever(.10)
    STEP.location = (-.44, -1.40, ZP); SM.at(-.45, -1.40, -10, ZP + .42); K = NK; b = max(0, f - HANGG); by = max(0, f - HANGY)
    gp = HOOK[0] + V((0, -.05, .05)) * (1 - ss((f - CUT7 + 1) / 3)); lampw(LG, gp, .07 * math.exp(-b / 7) * math.sin(b * .7)); LG.glass("green"); hold_g = gp + V((.19, -.01, -.19)) * K
    rest = wp(SM, (.27, -.17, .60)); mid = wp(SM, (.02, -.34, .60)); lp = kv(f, (514, tuple(rest)), (521, tuple(mid)), (528, tuple(HOOK[1] + V((0, -.05, .05)))), (HANGY, tuple(HOOK[1]))); swl = .07 * math.exp(-by / 7) * math.sin(by * .7) if by else 0; lampw(LY, lp, swl, lerp(6, -6, ss((f - 514) / 12))); LY.glass("yellow"); _slot(LY.g, LIT["yellow"] if f >= HANGY - 1 else DIM["yellow"]); bpy.context.view_layer.update()
    gR = lp + V((.19, -.02, .02)) * K; gL = lp + V((.10, .10, -.22)) * K if f >= 514 else lp + V((-.0, .15, .43)) * K
    tR = wp(SM, (-.29, -.24, .96)); aR = kv(f, (499, tuple(hold_g)), (THUMB, tuple(tR)), (516, tuple(tR)), (521, tuple(gR)), (533, tuple(gR)), (541, tuple(wp(SM, (-.17, -.22, .60)))))
    topL = lp + V((0, .15, .43)) * K; lt = wp(SM, (.29, -.22, .96)); aL = topL.lerp(gL, ss((f - 515) / 5)) if f < 524 else kv(f, (524, tuple(gL)), (531, tuple(wp(SM, (.24, -.24, .70)))), (542, tuple(lt)))
    ex = "smug" if f < 499 else "grin" if f < 517 else "smug" if f < 533 else "smile" if f < 545 else "happy"; SM.pose(f, ex, armR=aR, armL=aL, legs=((.10, -.02, 0), (-.10, -.02, 0)), head_yaw=lerp(-.35, .02, ss((f - 498) / 6)) if f < 516 else lerp(.02, -.40, ss((f - 516) / 5)) + .40 * ss((f - 533) / 6), head_tilt=.06 * math.sin(f * .12), bob=.012 * math.exp(-b / 4) * math.sin(b)); thumb(0, SM, "R", ss((f - 502) / 4) * (1 - ss((f - 517) / 3))); thumb(1, SM, "L", ss((f - 537) / 4))
    glow("green", LG.root.matrix_world.translation, .62 * (1 + .3 * math.exp(-b / 5)), f)
    if f >= HANGY - 1: glow("yellow", LY.root.matrix_world.translation, .62 * (1 + .4 * math.exp(-by / 5)), f)
    nod = .16 * abs(math.sin((f - 508) * .33)) * (1 if 508 < f < 518 else 0) + .18 * abs(math.sin((f - 548) * .36)) * (1 if 548 < f < 566 else 0); ex = "smile" if f < 520 else "nervous" if f < 547 else "smile" if f < 556 else "happy"
    driver(f, ex, yaw=-30, ly=-.18, armR=h, armL=sill(.16), lean=.05, head_nod=nod, bob=.006 * math.sin(f * .3)); chimney(f, hx, 15, on=lambda q: q > 500, size=.62)

# ================================================================ cameras
HE, HS = lambda: head(EN), lambda: head(SM); LP = lambda: LA.root.matrix_world.translation; LL = V((PX, PY - .24, LZ))
CAMS = [(F0, 0, CUT2, (-3.05, -4.45, 1.66), (.01, -.35, 1.50), 47, (-2.90, -4.20, 1.62), (-.11, -.40, 1.52), 46.5, 0, 4.0, LP, .2),
        (CUT2, 0, CUT3, (-.85, -4.55, 1.72), (-.46, -.4, 1.58), 48, (-.72, -4.25, 1.70), (-.45, -.4, 1.60), 48, 0, 3.6, HS, .2),
        (CUT3, 0, 352, (-1.30, -4.35, 2.00), (-1.04, -1.2, 1.97), 42, (-1.16, -3.95, 2.04), (-1.02, -1.2, 2.02), 42, 0, 3.0, LP, .1),
        (342, 14, 398, (-1.14, -5.00, 1.66), (-1.00, -1.2, 1.44), 46, (-1.10, -4.90, 1.66), (-1.00, -1.2, 1.46), 46, 0, 4.0, LP, .2),
        (386, 20, CUT4, (-1.12, -4.15, 2.02), (-1.02, -1.2, 1.98), 42, (-1.08, -3.75, 2.06), (-1.00, -1.2, 2.04), 42, 0, 3.0, LP, .1),
        (CUT4, 0, CUT5, (2.62, -2.85, 1.86), (1.06, -.3, 1.86), 49, (1.95, -2.75, 1.86), (.50, -.3, 1.86), 49, 0, 3.6, HE, .1),
        (CUT5, 0, CUT6, (-2.65, -6.25, 1.80), (-2.52, -.3, 1.44), 47, (-2.60, -5.85, 1.72), (-2.56, -.3, 1.42), 47, 0, 5.0, V((XB, -.4, 1.2)), .1),
        (CUT6, 0, CUT7, (AX - .10, -5.50, 1.45), (AX, -1.2, 1.18), 45, (AX + .02, -5.25, 1.42), (AX, -1.2, 1.18), 45, 0, 4.4, HS, .1),
        (CUT7, 0, F1, (-1.30, -4.95, 1.95), (-.44, -.8, 1.68), 43, (-1.16, -4.70, 1.92), (-.40, -.8, 1.70), 42.5, 0, 4.0, HS, .2)]
KICKS += [(172, .35), (HITG, .3), (BOOM, 2.6), (BOOM + 3, 1.8), (HANGG, .2), (HANGY, .2)]
def off():
    for a in MEN: a.hide(); sooty(a, False); hat(a)
    HL.show(True); PL.show(CUT5 <= CF < CUT7); hide(POST, CF >= CUT6); hide(NM + [LG.root, LY.root, STEP], CF < CUT7); hide([NP, *PLA.values()], CF < CUT7); hide(CORD, not (CUT4 <= CF < CUT6)); hide([MUG], not (CUT3 <= CF < CUT4))
    if CUT3 <= CF < CUT4: HL.show(False)
    movepost(); zero(SMK + STM + BIG + FIRE + FLASH + STARS + DZ + GS + TH + list(HAL.values())); HL.ch.rotation_euler = PL.ch.rotation_euler = (0, 0, 0); LA.root.scale = (LK_,) * 3; LA.disc.matrix_basis = Matrix.Translation((0, -.012, 0))
def anim(f):
    global CF; CF = f; cams(f, CAMS); off()
    (shot_signal if f < CUT2 else shot_bad if f < CUT3 else shot_lens if f < CUT4 else shot_saw if f < CUT5 else shot_boom if f < CUT6 else shot_soot if f < CUT7 else shot_new)(f)
    cams(f, CAMS)                                                                  # again: focus follows the posed heads
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), flush=True)
    run(anim)
