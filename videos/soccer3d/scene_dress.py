# The dressing room behind the stage. 447-631 "So for the 1970 World Cup, the ball got a new outfit: 20 white panels and 12 black ones."
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl, _tor
YB = 1.45
def hb(n, *a, ol=.009, **k): o = box(n, *a, **k); _hull(o, ol, taper=0); return o
def wall(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#8a4fb8")
    for i in range(6): x = i * w / 6; d.rectangle((x, 0, x + w / 12, h), fill="#7a43a8"); d.rectangle((x + w / 12 - 4, 0, x + w / 12 + 4, h), fill="#ffc85a")
    for i in range(6):
        for j in range(4): x, y = (i + .75) * w / 6, (j + .5 * (i % 2) + .25) * h / 4; q = 17; d.polygon([(x, y - q), (x + q * .6, y), (x, y + q), (x - q * .6, y)], fill="#c98af0")
WL = T.toon("dr_wall", "#ffffff", tex=tex("dr_wallp", (1200, 1200), wall), shadow=(.62, .56, .84)); w_ = T.box("bwall", (10, .15, 4), (0, YB + .08, 1.9), WL); T.uv_box(w_, 1.7)
FL = T.toon("dr_floor", "#ffffff", tex=P.tiles("dr_floorp", "#ffd9a0", "#e08a6a", n=6, size=1024, seed=4, bond=0), shadow=SH); f_ = T.box("floor", (12, 10, .1), (0, -2, -.05), FL); T.uv_box(f_, 1.5)
GR_ = sf("dr_gold", "#ffc23a", gloss=.5); T.box("skirt", (10, .09, .18), (0, YB - .03, .09), sf("dr_skirt", "#4f2a78")); T.box("corn", (10, .14, .16), (0, YB - .05, 3.05), GR_); T.box("ceil", (12, 10, .1), (0, -2, 3.24), T.toon("dr_ceil", "#5a3488", shadow=SH))
# a big mirror with light bulbs, behind the ball
MX, MZ = 0, 1.62
def mirp(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((150, 214, 246), (214, 240, 255)))) for y in range(h)]
    for x, q in ((20, 70), (130, 26)): d.polygon([(x, h), (x + q, h), (x + q + 220, 0), (x + 220, 0)], fill=(236, 250, 255))
picture("mirp", tex("dr_mirp", (560, 650), mirp), 1.12, 1.30, (MX, YB - .05, MZ), c=W, d=.02)
frame("mfr", 1.10, 1.28, .15, (MX, YB - .10, MZ), -.05, .06, sf("dr_mfr", "#ff6f9a", gloss=.3)); BU = []
for i in range(18):
    if i < 5: p = (MX - .625, MZ - .56 + .28 * i)
    elif i < 9: p = (MX - .375 + .25 * (i - 5), MZ + .715)
    elif i < 14: p = (MX + .625, MZ + .56 - .28 * (i - 9))
    else: p = (MX + .375 - .25 * (i - 14), MZ - .715)
    BU.append(bulb(f"mb{i}", (p[0], YB - .185, p[1]), .042))
glow("mgl", (0, YB - .02, MZ), 1.35, "#ffd86a", .42)
# curtains at both sides, a rack of costumes on the left, a calendar on the right
CU = sf("dr_curt", "#e2335a"); [drape(f"dc{s}", s * 1.62 - .34, s * 1.62 + .34, YB - .22, .04, 2.95, 5, .06, CU) for s in (-1, 1)]; [valance(f"dv{i}", -2.4 + 1.6 * i, -.8 + 1.6 * i, YB - .30, 3.0, .32, 4) for i in range(3)] if False else None
RX_, RY_ = -1.28, .62; [_hull(rod(f"rk{s}", V((RX_ + s * .40, RY_, .03)), V((RX_ + s * .40, RY_, 1.62)), .020, GR_, c="noline"), .007, taper=0) for s in (-1, 1)]; _hull(rod("rkt", V((RX_ - .46, RY_, 1.60)), V((RX_ + .46, RY_, 1.60)), .020, GR_, c="noline"), .007, taper=0)
for i, (c, c2) in enumerate((("#2fa3e0", "#ffd23f"), ("#ffcf3a", "#e2335a"), ("#3fc070", "#fff0cf"), ("#ff8a3a", "#6a4ab8"))):
    x = RX_ - .30 + .20 * i; o = lathe(f"cs{i}", [(0, 1.50), (.05, 1.49), (.10, 1.42), (.09, 1.15), (.13, .92), (.17, .72), (0, .74)], sf("dr_c" + c[1:], c), "noline", 28, smooth=True); o.scale = (.62, 1.05, 1); o.location = (x, RY_, 0); _hull(o, .009, taper=0); [setattr(_hull(torus(f"ct{i}{j}", r, .012, (0, 0, z), (0, 0, 0), sf("dr_c" + c2[1:], c2), c="noline", seg=32), .004, taper=0), "visible_shadow", False) or setattr(bpy.data.objects[f"ct{i}{j}"], "location", (x, RY_, z)) or setattr(bpy.data.objects[f"ct{i}{j}"], "scale", (.62, 1.05, 1)) for j, (z, r) in enumerate(((1.15, .095), (.80, .160)))]
CX, CZ_ = .95, 2.10
def cal(yr):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#fff8e8"); d.rectangle((0, 0, w, h * .24), fill="#e2335a"); word(d, (w, h * 1.18), yr, "#2b2440", .30, .05)
        for x in (.25, .75): d.ellipse((w * x - 13, h * .10 - 13, w * x + 13, h * .10 + 13), fill="#ffc23a")
    return fn
hb("calb", .48, .04, .45, (CX, YB - .10, CZ_), sf("dr_calb", "#4f2a78"), .01); picture("cal0", tex("dr_cal70", (560, 520), cal("1970")), .43, .40, (CX, YB - .135, CZ_), d=.008); C69 = _em("c69"); C69.location = (CX, YB - .150, CZ_ + .20); q = picture("cal1", tex("dr_cal69", (560, 520), cal("1969")), .43, .40, (0, 0, -.20), C69, d=.008); _hull(q, .006, taper=0)
# table with two open boxes, the round pedestal, a rug
TX, TY, TZ = -.76, -.10, .56; hb("tb", .56, .44, .05, (TX, TY, TZ - .025), sf("dr_tab", "#2fa39a"), .012); [_hull(rod(f"tl{i}{j}", V((TX + i * .22, TY + j * .16, TZ - .04)), V((TX + i * .25, TY + j * .18, 0)), .020, sf("dr_tabl", "#1f7a78"), c="noline"), .007, taper=0) for i in (-1, 1) for j in (-1, 1)]
def carton(n, x, y, w, c):
    o = lattice(n, ((-w / 2, -w / 2 + .018), (w / 2 - .018, w / 2)), ((0, .018), (.17, .17)), -.10, .10, sf("dr_" + c[1:], c), c="noline"); o.location = (x, y, TZ + .004); _hull(o, .007, taper=0); [hb(f"{n}w{s}", w - .03, .018, .15, (x, y + s * .085, TZ + .095), sf("dr_" + c[1:], c), .003, ol=.007) for s in (-1, 1)]
carton("bxw", TX - .13, TY, .24, "#ff8ab0"); carton("bxb", TX + .13, TY, .24, "#ffcf5a")
PZ = .20; o = lathe("ped", [(0, 0), (.50, 0), (.50, .05), (.45, .06), (.45, PZ - .03), (.47, PZ - .02), (.47, PZ), (0, PZ)], sf("dr_ped", "#ff6f9a", gloss=.3), "noline", 56); _hull(o, .010, taper=0); [setattr(_hull(torus(f"pt{i}", r, .012, (0, 0, z), (0, 0, 0), GR_, c="noline", seg=56), .005, taper=0), "visible_shadow", False) for i, (r, z) in enumerate(((.455, .085), (.455, .150)))]
[_hull(T.ell(f"tk{i}", (.030,) * 3, (.30 * math.cos(a) * 3.0, -.75 + .10 * math.sin(a * 3), .030), sf("dr_t" + c[1:], c), c="noline", seg=14, rings=8), .006, taper=0) for i, (a, c) in enumerate(((.9, "#2fa3e0"), (1.15, "#ffcf3a"), (2.2, "#3fc070")))]
finish_uv()
# ---------------- cast
TL = tailor(); GY = Guy("gy", .30, ("old", "kit", "tv")); ST = stars(12); GSH = shade("gsh", .26, .19, (0, -.02, PZ + .008), .36); R = .30; OFF, W0, B0, FIN = 509, 562, 586, 616
STRIPS = []
for ax in range(3):
    for sg in (-1, 1):
        for k in range(3):
            u0, u1 = -1 + 2 * k / 3, -1 + 2 * (k + 1) / 3; a, b = (ax + 1) % 3, (ax + 2) % 3
            def at(u, v): q = [0, 0, 0]; q[ax] = sg; q[a] = u; q[b] = v; return V([math.tan(t * math.pi / 4) for t in q]).normalized()
            cn = at((u0 + u1) / 2, 0); bm = bmesh.new(); G = [[bm.verts.new((at(lerp(u0, u1, i / 4), -.96 + 1.92 * j / 10) - cn) * R * 1.01) for i in range(5)] for j in range(11)]; [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for p, q in zip(G, G[1:]) for i in range(4)]; bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.018); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            e = _em(f"sp{ax}{sg}{k}"); o = T.mesh_obj(f"spm{ax}{sg}{k}", bm, (LEA, LEA2)[(k + ax) % 2], "noline"); o.parent = e; _hull(o, .008, taper=0); STRIPS.append((e, cn))
def flat_(cn): q = V((cn.x, 0, cn.z)); return q.normalized() if q.length > .15 else V((math.copysign(1, cn.x or 1), 0, .25)).normalized()
# order in which the panels arrive: the front hexagon last (it pops up in place), the last pentagon is the one the tailor presses on
HX = sorted([i for i, p in enumerate(GY.pn) if p[0] == "hex"], key=lambda i: (-GY.pn[i][1].y < .95 and 0 or 1, GY.pn[i][1].z)); HX = [i for i in HX if GY.pn[i][1].y > -.95] + [i for i in HX if GY.pn[i][1].y <= -.95]; LASTP = max((i for i, p in enumerate(GY.pn) if p[0] == "pent"), key=lambda i: GY.pn[i][1].dot(V((.82, -.50, .28)))); PT = [i for i in sorted((i for i, p in enumerate(GY.pn) if p[0] == "pent"), key=lambda i: GY.pn[i][1].z) if i != LASTP] + [LASTP]
def panels(f, wm):
    """wm = inverse of the body's matrix; each panel flies out of its box, round the side, onto its own place"""
    for lst, t0, sp, src in ((HX, W0 - 4, 1.18, V((TX - .13, TY, TZ + .16))), (PT, B0 - 3, 1.95, V((TX + .13, TY, TZ + .16)))):
        for n, i in enumerate(lst):
            k, cn, q = GY.pn[i]; a = t0 + n * sp; L_ = 9; u = clamp((f - a) / L_); hd = GY.b.matrix_world
            if f < a: vis(q, False); continue
            vis(q, True); end = cn * R
            if cn.y < -.95: q.location = end; q.rotation_quaternion = Quaternion(); show(q, eo(clamp((f - a - 5) / 5), 2) * (1 + .15 * bump(f, a + 9, 4))) if f > a + 5 else vis(q, False); continue
            o_ = flat_(cn); way = end + (o_ * .42 if cn.y < .2 else o_ * .42 + V((0, .12, 0))); s_ = wm @ src; mid = V((s_.x * .8, max(s_.y, .0) + .10, max(way.z, s_.z) + .42)); v = u
            p = ((s_ * (1 - v) ** 3 + mid * 3 * v * (1 - v) ** 2 + way * 3 * v * v * (1 - v) + end * v ** 3)) if u < 1 else end; q.location = p; q.rotation_quaternion = Quaternion(V((.4, 1, .3)).normalized(), (1 - ss(u)) * (4 + i % 3)); show(q, (.55 + .45 * u) * (1 + .10 * bump(f, a + L_ + 1, 3)))
def anim(f):
    w = math.sin(f * .33); [show(o, 0) for o in ST]; [show(b_, 1) for b_ in BU]; [lit(b_, (i + f // 6) % 3 != 0) for i, b_ in enumerate(BU)]; fl = clamp((f - 456) / 9); C69.rotation_euler = (-fl * 1.2, 0, 0) if fl < 1 else (0, 0, 0); C69.location = (CX + .10 * fl, YB - .150 - .35 * fl, CZ_ + .20 - 2.6 * max(0, fl - .3) ** 1.6); vis(C69, fl < 1)
    sad = 1 - ss((f - 499) / 6); nak = ss((f - OFF) / 4) * (1 - ss((f - W0 + 4) / 6)); dress = ss((f - W0) / 4) * (1 - ss((f - FIN) / 4)); ta = ss((f - FIN) / 5); sh = .012 * math.sin(f * 2.4) * nak
    body = "old" if f < OFF else "kit" if f < FIN + 1 else "tv"; ex = "tn_down" if f < 476 else "worried" if f < 500 else "pt_ooh" if f < OFF else "shock" if f < 524 else "nervous" if f < W0 - 4 else "pt_ooh" if f < 575 else "happy" if f < 605 else "ck_awe" if f < FIN else "grin"
    spn = 360 * ss((f - 500) / 10) if f < 512 else 360 * ss((f - FIN) / 10); br = .020 * bump(f, 460, 14); sq = 1 - .05 * sad * (.5 + .5 * math.sin(f * .11)) - .10 * bump(f, OFF - 9, 4) + .10 * bump(f, OFF, 3) - .12 * bump(f, FIN - 2, 4) + .07 * bump(f, FIN + 5, 4); hop = .10 * max(0, math.sin((f - FIN - 1) * .42)) * (f > FIN + 1) * (f < FIN + 9)
    J = lambda s: (s * .40, -.06, .40 + .02 * w)
    aL = V(J(1)).lerp(V((.16, -.36, .34)), nak).lerp(V((.45, -.06, .74 + .04 * w)), dress).lerp(V((.44, -.08, .94)), ta); aR = V(J(-1)).lerp(V((-.14, -.36, .30)), nak).lerp(V((-.45, -.06, .74 - .04 * w)), dress).lerp(V((-.44, -.08, .94)), ta)
    GY.pose(f, sh, 0, 8 * sad * math.sin(f * .05) + (spn if spn < 360 else 0), ex, z=PZ + hop, aL=tuple(aL), aR=tuple(aR), sq=sq, nod=.20 * sad * bump(f, 474, 20), tilt=.06 * math.sin(f * .16) * (1 - nak), body=body, bob=-.02 * nak, legs=((.11 - .05 * nak, 0, 0), (-.11 + .05 * nak, 0, 0))); GSH.scale = (.27, .19, 1)
    if body == "kit": bpy.context.view_layer.update(); panels(f, GY.b.matrix_world.inverted())
    c0 = V((0, 0, PZ + .27 + R))
    for i, (e, cn) in enumerate(STRIPS):                       # the old brown leather bursts off
        t = f - OFF; 
        if not 0 <= t < 26: show(e, 0); continue
        o_ = flat_(cn); v = (.034 + .012 * (i % 3)) * (3.2 if cn.y < -.6 else 1); p = c0 + cn * R + (o_ * v + V((0, .012 if cn.y > -.3 else -.004, 0))) * t * (1 - .012 * t) + V((0, 0, .030 * t - .0032 * t * t)); e.location = (p.x, p.y, max(p.z, .05)); e.rotation_euler = (t * .09 * (1 + i % 3), t * .06 * (i % 4), t * .07); show(e, 1 - ss((t - 19) / 7))
    burst(ST, f, OFF, c0, .40, .62, .07, 14) if f < 530 else burst(ST, f, FIN, c0, .44, .74, .085, 15)
    # the tailor: looks him over, has an idea, claps, sends the panels over, presses the last one on
    think = ss((f - 452) / 8) * (1 - ss((f - 492) / 6)); idea = ss((f - 492) / 5) * (1 - ss((f - 503) / 4)); clap = ss((f - 503) / 4) * (1 - ss((f - 514) / 5)); show_ = ss((f - 526) / 6) * (1 - ss((f - 603) / 6)); pr = ss((f - 604) / 6) * (1 - ss((f - FIN) / 4)); X, Y = .74, .06; lp = GY.b.matrix_world @ (GY.pn[LASTP][1] * R * 1.03); cl = .10 * abs(math.sin((f - 505) * .8)) * clap
    lL = V((X + .30, Y - .12, .62)).lerp(V((X + .10, Y - .33, 1.0)), think * 0).lerp(V((X + .30, Y - .20, 1.24)), idea).lerp(V((X - .05 + cl, Y - .38, .92)), clap).lerp(V((X + .30, Y - .16, .84 + .05 * w)), show_).lerp(V((X + .33, Y - .08, 1.24 + .03 * w)), ta)
    bt = .07 * math.sin(f * .55) * ss((f - W0 + 2) / 4); lR = V((X - .26, Y - .12, .62)).lerp(V((X - .10, Y - .30, .985 + .012 * w)), think).lerp(V((X - .28, Y - .10, .60)), idea).lerp(V((X - .13 - cl, Y - .38, .92)), clap).lerp(V((X - .40, Y - .22, 1.04 + bt)), show_).lerp(lp, pr).lerp(V((X - .35, Y - .08, 1.24 - .03 * w)), ta)
    TL.at(X, Y, -34 + 6 * w * think * 0 - 10 * pr); TL.pose(f, "skeptical" if f < 478 else "rm_puzzle" if f < 492 else "dl_joy" if f < 503 else "ck_strain" if f < 510 else "pt_fear" if f < 520 else "smug" if f < W0 - 4 else "happy" if f < 604 else "ck_strain" if f < FIN - 1 else "laugh", armL=lL, armR=lR, head_tilt=.10 * think + .05 * w * show_, lean=.05 + .10 * pr, bob=.03 * abs(w) * ta + .04 * idea, head_nod=.06 * think)
    cams(f, [(447, 0, 510, (-.26, -4.10, 1.42), (.13, .2, .98), 46, (.22, -3.95, 1.26), (.13, .2, .94), 46, .8, 7, lambda: V((.1, 0, .9)), .1), (500, 24, 562, (.30, -3.92, 1.26), (.13, .2, .94), 46, (-.12, -4.05, 1.32), (.12, .2, .94), 46, -.8, 7, lambda: V((0, 0, .9)), .1), (550, 26, 618, (-.22, -4.10, 1.36), (.12, .2, .95), 46, (.28, -3.80, 1.18), (.12, .2, .90), 46, .8, 7, lambda: V((0, 0, .9)), .1), (612, 10, 632, (.26, -3.7, 1.16), (.10, .2, .89), 46, (0, -1.75, .84), (0, 0, .82), 46, 0, 7, lambda: V((0, -.2, .8)), .0)])
KICKS += [(OFF, .7), (FIN - 2, .5)]
if __name__ == "__main__": run2(anim)
