# The newspaper artist's room. 586-744 "A newspaper artist drew the scene. And in later drawings, the bear got smaller and cuter."
# Starts on the closing picture of scene_forest as a drawing (assets/sk1.png), ends on the cub (assets/sk5.png) that scene_shop shows in the newspaper.
import os, sys; os.environ["BLIGHT"] = "studio"
from tkit import *; from tkit import _em, _hull, _cyl, _solid
F0, F1 = 586, 744; DREW, RUN, CUTE = 610, 638, 722
SW, SH_ = .68, .68 * 16 / 9; ZC = 1.12; X2 = 5.75; YB = 2.3; LZ = 1.60
# ---------------- room
WL = tex("pr_wall", (1024, 1024), lambda d, S: wallpaint(d, S, "#2f8fb0", "#3a9dbd", "#ffd36a", 8)); FL = tex("pr_floor", (1024, 1024), lambda d, S: [d.rectangle((0, 0, *S), fill="#c98a52")] + [(d.rectangle((0, i * 128, 1024, i * 128 + 127), fill=("#d0935a", "#c4834c", "#cb8c55")[i % 3]), d.rectangle((0, i * 128, 1024, i * 128 + 7), fill="#7e4a34"), d.rectangle(((i * 370) % 1024, i * 128, (i * 370) % 1024 + 7, i * 128 + 127), fill="#7e4a34"), [d.line([(x + 40 * j, i * 128 + 30 + 28 * q + 5 * math.sin(j + q * 2 + i)) for j in range(9)], fill="#b0713e", width=5) for q, x in ((0, 100 + i * 50), (1, 500), (2, 40 + i * 70))]) for i in range(8)])
TRIM = mk("prtrim", "#f0b060", shade=(.64, .50, .66)); room("pr", -4, 10, YB, 4.6, WL, FL, mk("prdado", "#1f6480", shade=(.60, .58, .80)), TRIM, .72)
def city(d, S):
    gradient(d, S, "#5a8cf0", "#9cc4ff", "#ffe2b0"); w, h = S; R = random.Random(4)
    for x, y, r in ((.25, .18, 40), (.36, .15, 55), (.48, .19, 42), (.78, .30, 36), (.88, .28, 46)): d.ellipse((w * x - r, h * y - r * .6, w * x + r, h * y + r * .6), fill="#ffffff")
    for k, c in enumerate(("#7d8fd8", "#5a63b0")):
        x = -20
        while x < w:
            q = R.uniform(60, 110); t = h * (R.uniform(.42, .62) + .14 * k); d.rectangle((x, t, x + q, h), fill=c); [d.rectangle((x + 12 + 24 * i, t + 16 + 34 * j, x + 24 + 24 * i, t + 34 + 34 * j), fill="#ffe08a") for i in range(int(q // 26)) for j in range(9) if R.random() < .5]; x += q + 4
CTY = tex("pr_city", (640, 900), city); FRM = mk("prfr", "#fff3dc", shade=(.74, .68, .88)); CUR = mk("prcur", "#ff8a4a", shade=(.68, .48, .70))
for i, x in enumerate((-1.75, 1.95, 4.35, 7.6)):
    window(f"wi{i}", x, 1.95, .92, 1.45, YB, CTY, FRM, 1.15, 1, 2); cloth(f"cl{i}", x - .80, x - .47, YB - .19, 1.0, 2.95, 2, .035, CUR); cloth(f"cr{i}", x + .47, x + .80, YB - .19, 1.0, 2.95, 2, .035, CUR); ir(f"cb{i}", (x - .95, YB - .19, 2.97), (x + .95, YB - .19, 2.97), .022, GOLD)
# pictures on the wall: small studies (no words)
def study(k):
    def fn(d, S):
        w, h = S; I = "#33243a"; d.rectangle((0, 0, w, h), fill=("#fff3d8", "#ffe6b8", "#eaf6ff")[k % 3]); d.rectangle((14, 14, w - 14, h - 14), outline=I, width=6); x, y = w / 2, h / 2
        if k == 0: d.ellipse((x - 90, y - 70, x + 90, y + 110), fill="#f0a04a", outline=I, width=8); [d.ellipse((x + s * 78 - 36, y - 110, x + s * 78 + 36, y - 38), fill="#f0a04a", outline=I, width=8) for s in (-1, 1)]; [d.ellipse((x + s * 38 - 10, y - 6, x + s * 38 + 10, y + 16), fill=I) for s in (-1, 1)]; d.ellipse((x - 34, y + 26, x + 34, y + 76), fill="#ffe6b4", outline=I, width=6); d.ellipse((x - 13, y + 32, x + 13, y + 50), fill=I)
        if k == 1: [d.polygon([(x + sx * 34, h - 60), (x, y - 120 + 60 * i), (x + 90 - 14 * i, h - 90 - 60 * i), (x - 90 + 14 * i, h - 90 - 60 * i)], fill="#6fae58", outline=I) for i, sx in ((0, 1),)]; d.polygon([(x, y - 130), (x + 110, y + 60), (x - 110, y + 60)], fill="#6fae58", outline=I, width=8); d.rectangle((x - 16, y + 60, x + 16, y + 120), fill="#a8643a", outline=I, width=6)
        if k == 2: d.pieslice((x - 110, y - 40, x + 110, y + 130), 180, 360, fill="#d9a05a", outline=I, width=8); d.ellipse((x - 150, y + 26, x + 150, y + 74), fill="#d9a05a", outline=I, width=8); d.rectangle((x - 104, y + 14, x + 104, y + 34), fill="#a8483a")
        if k == 3: [d.line([(40 + 30 * i, y + 80 * math.sin(i * .9 + j)) for i in range(10)], fill=("#e2466a", "#3f7fe0", "#ffb52e")[j], width=12, joint="curve") for j in range(3)]
        if k == 4: d.ellipse((x - 80, y - 80, x + 80, y + 80), fill="#ffd23f", outline=I, width=8); [d.line((x + 100 * math.cos(D2(a)), y + 100 * math.sin(D2(a)), x + 135 * math.cos(D2(a)), y + 135 * math.sin(D2(a))), fill=I, width=9) for a in range(0, 360, 30)]
    return tex(f"pr_st{k}", (420, 500), fn)
STU = [study(k) for k in range(5)]
def pinned(n, k, x, z, w, r=0.):
    o = pic(n, STU[k], w, w * 1.19, (x, YB - .035, z), d=.006, toon_=True); _hull(o, .006, taper=0); o.rotation_euler = (0, r, 0); q = T.ell(n + "p", (.018, .014, .018), (x, YB - .05, z + w * .54), RED, c="noline", seg=14, rings=8); q.visible_shadow = False
for i, (k, x, z, w, r) in enumerate(((0, -.62, 2.02, .40, .06), (2, -.10, 2.36, .36, -.05), (1, .42, 1.98, .38, .04), (3, -.12, 1.80, .34, .03), (4, .92, 2.38, .34, -.07), (2, 3.10, 2.30, .40, .05), (0, 3.12, 1.72, .36, -.04), (3, 5.40, 2.32, .38, .04), (1, 5.88, 2.02, .40, -.05), (4, 6.36, 2.36, .36, .05), (0, 5.42, 1.72, .32, -.06), (2, 6.42, 1.78, .34, .03))): pinned(f"sp{i}", k, x, z, w, r)
# long low cupboard with ink bottles, brushes, books, paper rolls
SHF = mk("prsh", "#a8603a", shade=(.60, .48, .66)); BCOL = ("#e2466a", "#ffc93a", "#3f7fe0", "#5ab85a", "#8a5bd8", "#ff8a4a"); R = random.Random(6)
for j, x0 in enumerate((-.75, 2.75, 5.15)):
    ib(f"cp{j}", 1.55, .42, .66, (x0 + .75, YB - .24, .33), SHF, .015); ib(f"ct{j}", 1.66, .48, .055, (x0 + .75, YB - .25, .69), TRIM, .012)
    for k in (0, 1): ib(f"cd{j}{k}", .68, .03, .50, (x0 + .38 + .75 * k, YB - .462, .33), mk("prdoor", "#c47a48", shade=(.62, .48, .66)), .01, .005); T.ell(f"ck{j}{k}", (.024,) * 3, (x0 + (.66 if k == 0 else .85), YB - .50, .36), GOLD, c="noline", seg=14, rings=10)
    for i in range(3): bottle(f"ib{j}{i}", x0 + .15 + .17 * i, YB - .28 - .03 * (i % 2), .7175, BCOL[(i * 2 + j) % 6], .055, .15)
    x = x0 + .72
    for i in range(6): t = R.uniform(.05, .08); h = R.uniform(.22, .32); ib(f"bk{j}{i}", t, .20, h, (x + t / 2, YB - .25, .7175 + h / 2), mk("prb" + BCOL[(i + j) % 6][1:], BCOL[(i + j) % 6]), .006, .005); x += t + .014
BK = lathe("bask", [(0, .02), (.17, .02), (.20, .42), (.18, .42), (.16, .06), (0, .06)], mk("bask", "#e0a050"), "noline", 32); BK.location = (1.42, 1.35, 0); _hull(BK, .009, taper=0)
for i in range(5): a = i * 1.3; q = ir(f"rolls{i}", (1.42 + .07 * math.cos(a), 1.35 + .07 * math.sin(a), .10), (1.42 + .16 * math.cos(a), 1.35 + .16 * math.sin(a), .72 + .06 * (i % 3)), .036, PAPER, .006)
for i, (x, y) in enumerate(((1.62, 1.02), (1.80, 1.22), (3.6, 1.3), (-1.0, .4), (2.4, 1.1), (4.6, 1.0))): q = T.ell(f"crum{i}", (.075, .07, .06), (x, y, .055), PAPER, c="noline", seg=9, rings=6); [setattr(p, "use_smooth", False) for p in q.data.polygons]; _hull(q, .007, taper=0); q.rotation_euler = (i, i * 2, i)
for i, x in enumerate((.35, 3.65, 7.0)): lampshade(f"lp{i}", x, .9, 2.62, .24)
rug = _cyl("rug", 1.05, .012, (.35, -.15, .007), mk("prrug", "#e2466a", shade=(.62, .46, .70))); rug.scale = (1, .62, 1); r2 = _cyl("rug2", .92, .012, (.35, -.15, .014), mk("prrug2", "#ffc93a", shade=(.70, .54, .66))); r2.scale = (1, .60, 1); r3 = _cyl("rug3", .82, .012, (.35, -.15, .021), mk("prrug", "#e2466a")); r3.scale = (1, .58, 1)
for i, x in enumerate((X2 + .15,)): q = _cyl(f"rgb{i}", 1.0, .012, (x, -.12, .007), mk("prrug4", "#8a5bd8", shade=(.62, .52, .78))); q.scale = (1, .6, 1); q = _cyl(f"rgc{i}", .86, .012, (x, -.12, .014), mk("prrug5", "#b48af0", shade=(.66, .56, .80))); q.scale = (1, .58, 1)
# ---------------- easels
SK = lambda k: os.path.join(ASSET, f"sk{k}.png")
def paper(name, k):
    p = os.path.join(P.OUT, f"pr_paper{k}.png"); im = Image.new("RGB", (1200, 2040), "#fff6de"); im.paste(Image.open(SK(k)).convert("RGB").resize((1080, 1920)), (60, 60)); im.save(p); return p
PP = {k: paper("p", k) for k in (1, 5, 6, 7)}; PWW, PHH = SW * 1200 / 1080, SH_ * 2040 / 1920
def easel(n, x, k):
    ib(n + "bd", PWW + .06, .035, PHH + .06, (x, .035, ZC), WOODP, .008); o = pic(n + "pp", PP[k], PWW, PHH, (x, .006, ZC), d=.006, toon_=False); ib(n + "lg", PWW + .16, .13, .045, (x, -.01, ZC - PHH / 2 - .055), TRIM, .008); ib(n + "tp", .12, .10, .07, (x, .02, ZC + PHH / 2 + .055), TRIM, .008)
    for s in (-1, 1): ir(f"{n}l{s}", (x + s * .10, .10, ZC + PHH / 2 + .16), (x + s * .46, .10, 0), .026, SHF, .007)
    ir(n + "lb", (x, .13, ZC + PHH / 2 + .10), (x, .75, 0), .024, SHF, .007); return o
E1, E2 = easel("ea", 0, 1), easel("eb", X2, 5); EM = {}
for k in (5, 6, 7): EM[k] = emit_tex(f"tbp_cub{k}", PP[k])
# ---------------- the line with drawings
SX = (1.95, 3.02, 4.09); LSH = [Sheet(f"ls{i}", SK(k), .80, 1.0, 12, 16) for i, k in enumerate((2, 3, 4))]
for i, s in enumerate(LSH):                      # crop of the tall picture: both of them, from hat to shoes
    me = s.f.o.data; uv = me.uv_layers[0].data; li = [l.vertex_index for l in me.loops]; u0, u1, v0, v1 = 0., 1., .31, .31 + 1.25 * 9 / 16; q = s.uv[li]; uv.foreach_set("uv", np.stack([u0 + (u1 - u0) * q[:, 0], 1 - (v0 + (v1 - v0) * q[:, 1])], 1).astype("f4").ravel())
ROP = Tube("cline", 90, .011, mk("cln", "#fff0cc"), .005); PEG = [[ib(f"peg{i}{s}", .030, .040, .085, (0, 0, 0), mk("peg", "#ff8a4a"), .006, .005) for s in (-1, 1)] for i in range(3)]
for x in (1.45, 4.72): ir(f"pole{x}", (x, 0, 0), (x, 0, LZ + .20), .030, SHF, .008); ic(f"polb{x}", .17, .05, (x, 0, .025), SHF); T.ell(f"polk{x}", (.045,) * 3, (x, 0, LZ + .22), GOLD, c="noline", seg=18, rings=12)
def rope_z(x): return LZ + .10 - .075 * math.sin(math.pi * (x - 1.45) / 3.27) - .008
# ---------------- artist
AT = artist(); PCL = _em("pencil"); A(PCL, rod("pcb", V((0, 0, .03)), V((0, 0, .24)), .013, mk("pcl", "#ffc93a"), c="noline"), .005); A(PCL, lathe("pct", [(0, 0), (.013, .032), (0, .032)], WOODP, "noline", 14), .004); q = lathe("pcn", [(0, -.002), (.0055, .012), (0, .012)], INKM, "noline", 10); q.parent = PCL; PCL.rotation_mode = "QUATERNION"
HE = [heart(f"he{i}", c) for i, c in enumerate(("#ff4f7a", "#ff8fb4", "#ff4f7a", "#ffb0c8", "#ff4f7a", "#ff8fb4"))]; ST = [star(f"st{i}", "#ffe66a") for i in range(6)]; [_hull(o, .12, taper=0) for o in ST]
finish_uv()
def way(f):                                     # artist's run behind the line
    f0, f1, x0, x1 = RUN, 702, .92, X2 + .80; T_ = f1 - f0; t = clamp(f - f0, 0, T_); r = 9; v = (x1 - x0) / (T_ - r); s = v * t * t / (2 * r) if t < r else v * (t - r / 2) if t < T_ - r else (x1 - x0) - v * (T_ - t) ** 2 / (2 * r); return x0 + s, s, clamp(min(t, T_ - t) / r)
def hold(a, tip=None, back=(.10, -.18, .05)):
    """pencil in the right hand; tip = point it touches"""
    bpy.context.view_layer.update(); h = a.ch.hand_world("R"); d = (V(tip) - h).normalized() if tip is not None else V((.25, -.35, -.9)).normalized(); PCL.location = h + d * .13 if tip is None else V(tip); PCL.rotation_quaternion = (h - V(tip) if tip is not None else -d).to_track_quat("Z", "Y"); show(PCL)
def anim(f):
    cams(f, SHOTS)                               # the camera first: things that follow it must not see the frame rendered before
    [show(o, 0) for o in HE + ST]; hop = 0
    if f < RUN:
        k = ss((f - DREW - 2) / 8); sc_ = f * .9; bw = f - 586
        if f < DREW - 5: p = V((.12 + .13 * math.sin(f * .55), -.004, .93 + .05 * math.sin(f * .8) + .0025 * bw))
        else: u = ss((f - DREW + 5) / 7); p = V((lerp(.10, .30, u), -.004, lerp(.95, .58, u) + .10 * math.sin(math.pi * u)))
        st = ss((f - DREW - 3) / 7); x = lerp(.72, .92, st); y = lerp(-.34, -.30, st); up = .06 * math.sin(math.pi * clamp((f - DREW - 3) / 8)); AT.at(x, y, lerp(-46, -14, st)); pr = 1 + .02 * math.sin(f * .5)
        hR = V(p + V((.075, -.10, .05))).lerp(V((x - .33, -.44, 1.12 + .02 * math.sin(f * .3))), st); hL = V((x + .17, -.42, .72)).lerp(V((x + .30, -.40, .86)), st); hop = up
        AT.pose(f, "ck_strain" if f < DREW - 8 else "smile" if f < DREW + 3 else "dl_joy", nb=True, armR=hR, armL=hL, legs=((.085, 0, up * .8), (-.085, 0, up)), bob=up, head_yaw=lerp(-.22, .10, st) , head_nod=lerp(.10, -.04, st), head_tilt=.09 * math.sin(f * .16) + .10 * st, lean=0)
        hold(AT, p if st < .02 else None)
        for i, o in enumerate(ST): u = (f - DREW - 1 - i % 2) / 13; a = D2(20 + 28 * i); o.location = (.02 + (.42 + .16 * u) * math.cos(a) * 1.0, -.12, ZC + .28 + (.40 + .18 * u) * math.sin(a)); show(o, .055 * math.sin(math.pi * clamp(u))) if 0 < u < 1 and i not in (0, 1) else None
    else:
        x, d, m = way(f); y = lerp(-.30, .62, ss((f - RUN) / 10)) if f < 690 else lerp(.62, -.10, ss((f - 688) / 12)); ar = ss((f - 699) / 7)
        if f < 702: walk(AT, f, x, y, lerp(-14, 78, ss((f - RUN + 1) / 6)) * (1 - .55 * ss((f - 696) / 6)), d, m, st=.36, expr="dl_joy" if f < 660 else "grin", nb=True, lean=.10 * m, armR=V((x + .16, y - .22, .98)), armL=V((x + .26, y + .10, .72)))
        else:
            hp = bump(f, CUTE, 6) * .07 + bump(f, 706, 5) * .05; b = ss((f - 714) / 8); AT.at(x, -.10, lerp(35, -16, ar)); AT.pose(f, "dl_joy" if f < 712 else "rm_adore", nb=True, bob=hp, legs=((.085, 0, hp * .8), (-.085, 0, hp * .8)), armR=V((x - .30, -.36, .98)).lerp(V((x - .10, -.40, .84)), b), armL=V((x + .28, -.32, .92)).lerp(V((x + .10, -.40, .84)), b), head_tilt=.14 * math.sin(f * .16) * b, head_yaw=-.35 * ar)
        hold(AT) if f < 716 else show(PCL, 0)
        for i, o in enumerate(HE): u = (f - CUTE + 3 - 2.2 * i) / 24; a = (-1, 1)[i % 2]; o.location = (X2 + a * .39 + .03 * math.sin(f * .3 + i), -.14, .95 + .16 * (i // 2) + .55 * u); o.rotation_euler = (0, .25 * math.sin(f * .2 + i), 0); show(o, (1.1 + .3 * (i % 3)) * math.sin(math.pi * clamp(u)) ** .6) if 0 < u < 1 else None
    # the cub in the last drawing comes to life
    k = 5 if f < 712 or f > 741 else 6 if f in (713, 714, 715) or f in (733, 734, 735) else 7 if 718 <= f < 741 and (f // 4) % 2 == 0 else 5; E2.data.materials[0] = EM[k]
    # sheets on the line flutter, more when he runs past
    ax = way(f)[0]; ROP.set([(lerp(1.45, 4.72, i / 89), 0, rope_z(lerp(1.45, 4.72, i / 89))) for i in range(90)])
    for i, s in enumerate(LSH):
        g = .018 + .10 * math.exp(-((ax - SX[i] - .25) / .75) ** 2) * (f > RUN); X = SX[i]
        def fn(u, v, X=X, g=g, i=i): return V((X + (u - .5) * .80, -.030 - .020 - g * v * (math.sin(f * .42 - v * 3.2 + i) + .5 * math.sin(f * .23 + u * 4 + i)) - .02 * v, rope_z(X + (u - .5) * .80) - .02 - v * 1.0 + .10 * g * v))
        s.shape(fn)
        for q, u in zip(PEG[i], (.09, .91)): xx = X + (u - .5) * .80; q.location = (xx, -.048, rope_z(xx) - .015)
    cams(f, SHOTS)
D0 = SH_ / 2 / math.tan(D2(23)); AC = lambda: V((AT.x, AT.y, 1.0))
SHOTS = [(586, 0, 612, (0, -D0 - .0015, ZC), (0, 0, ZC), 46, (.46, -3.75, 1.26), (.43, 0, 1.06), 46, 0, 7, lambda: V((.2, 0, 1.0)), .0),
         (606, 14, 642, (.46, -3.72, 1.26), (.43, 0, 1.06), 46, (.62, -3.45, 1.24), (.56, 0, 1.06), 46, 0, 7, lambda: V((.5, 0, 1.0)), .0),
         (633, 20, 706, (1.30, -3.35, 1.24), (1.42, 0, 1.06), 46, (X2 + .20, -3.70, 1.20), (X2 + .30, 0, 1.05), 46, 0, 6, lambda: V((cam.location.x, 0, 1.0)), .2),
         (700, 12, 742, (X2 + .24, -3.70, 1.18), (X2 + .31, 0, 1.05), 46, (X2 + .34, -3.40, 1.16), (X2 + .30, 0, 1.06), 46, 0, 7, lambda: V((X2 + .3, 0, 1.0)), .0),
         (727, 17, 745, (X2, -D0 - .0015, ZC), (X2, 0, ZC), 46, (X2, -D0 - .0015, ZC), (X2, 0, ZC), 46, 0, 7, lambda: V((X2, 0, 1.0)), .0)]
KICKS += [(DREW, .3), (CUTE, .3)]
if __name__ == "__main__": run2(anim)
