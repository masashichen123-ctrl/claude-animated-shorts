# The hall of mirrors, 835-1194. The king poses, the camera glides past his red heels; a guest with painted heels is turned round; ladies glide by; the men sit down, rub their feet and QUIT. One long hall, the camera travels along it.
import os; os.environ["BLIGHT"] = "palace"
from hkit import *; from hkit import _em, _hull
KING, RED, NOT, NORED, SOON, MENS, SILLY, QUIT = 835, 918, 953, 986, 1030, 1121, 1148, 1175
XB, XC = 6.5, 17.5                    # the three places along the hall: king at 0, door at XB, benches at XC
YW, BAY = 3.1, 2.6
# ---------------- hall
def parq(d, S):
    w, h = S; n = 6; q = w / n; d.rectangle((0, 0, w, h), fill="#c8763a")
    for i in range(n):
        for j in range(n):
            x, y = i * q, j * q; d.polygon([(x + q / 2, y), (x + q, y + q / 2), (x + q / 2, y + q), (x, y + q / 2)], fill=("#e8a052", "#dc9046")[(i + j) % 2], outline="#9a5228"); d.polygon([(x + q / 2, y + q * .22), (x + q * .78, y + q / 2), (x + q / 2, y + q * .78), (x + q * .22, y + q / 2)], fill="#f2b468", outline="#9a5228"); d.rectangle((x, y, x + q, y + q), outline="#9a5228", width=9)
wb("floor", 44, 9, .1, (10, 0, -.05), ht_("pa_par", tex("hh_pa_par", (1400, 1400), parq)), 2.6, c="noline"); q = wb("rug", 44, 1.7, .04, (10, .25, .0), hm("redc", "#c8203a", shade=(.62, .42, .62)), None, c="noline")
for s in (-1, 1): hb(f"rugb{s}", 44, .10, .05, (10, .25 + s * .84, .004), GOLDM, .008, 0)
def mirror(d, S):
    w, h = S; grad(d, S, "#8a6ad0", "#b088dc", "#e8a8b8", "#f8c890"); r = random.Random(2)
    for x0, a in ((.10, .16), (.34, .06), (.62, .20)): d.polygon([(w * x0, h), (w * (x0 + a), h), (w * (x0 + a + .30), 0), (w * (x0 + .30), 0)], fill="#d8c0f4" if a > .1 else "#ece0ff")
    for i in range(1, 4): d.line((w * i / 4, 0, w * i / 4, h), fill="#f8d890", width=9)
    for j in range(1, 7): d.line((0, h * j / 7, w, h * j / 7), fill="#f8d890", width=9)
    for i in range(16): x, y, q = r.uniform(.1, .9) * w, r.uniform(.05, .5) * h, r.choice((9, 13)); d.ellipse((x - q, y - q, x + q, y + q), fill="#fff4c0")
MIR = T.toon("hh_mirr", "#ffffff", tex=tex("hh_mirr", (700, 1300), mirror), shadow=(.94, .90, .98), ao=False); WALL = hm("pwal", "#f8e4cc", shade=(.72, .62, .78)); PINK = hm("pil", "#f0a0a8", shade=(.70, .54, .74), gloss=.35); GRN = hm("pgr", "#3f9a86", gloss=.3)
wb("wall", 44, .3, 7, (10, YW + .15, 3.5), WALL, None, c="noline"); hb("skirt", 44, .14, .42, (10, YW - .05, .21), hm("marb", "#c86a78", gloss=.3), .02, .012); hb("corn", 44, .46, .24, (10, YW - .10, 4.55), GOLDM, .05, .014); hb("corn2", 44, .30, .14, (10, YW - .06, 4.28), WALL, .03, .012)
wb("vault", 44, 6, .2, (10, 0, 6.5), hm("vlt", "#6a5ac8"), None, c="noline")
def frieze(d, S):
    w, h = S; grad(d, S, "#7a6ad8", "#a08ae8", "#ffc0b0"); 
    for i in range(3): x = (i + .5) * w / 3; [d.ellipse((x + a - r, h * .62 + b - r, x + a + r, h * .62 + b + r), fill="#fff0e4") for a, b, r in ((-90, 20, 60), (0, -10, 84), (90, 20, 60), (40, 34, 60), (-40, 34, 60))]
wb("frz", 44, .1, 1.9, (10, YW - .16, 5.6), T.toon("hh_frz", "#ffffff", tex=tex("hh_frz", (1500, 700), frieze), shadow=SH), 3.2, c="noline")
def archpts(w, h0, n=12): return [(-w, .46), (-w, h0)] + [(-w * math.cos(math.pi * i / n), h0 + w * math.sin(math.pi * i / n)) for i in range(1, n)] + [(w, h0), (w, .46)]
MB = [i for i in range(-5, 13)]
for i in MB:
    x = i * BAY; AP = archpts(.88, 2.75); bm = bmesh.new(); f_ = bm.faces.new([bm.verts.new((x + a, YW - .035, z)) for a, z in AP]); bm.normal_update()
    if f_.normal.y > 0: bmesh.ops.reverse_faces(bm, faces=[f_])
    o = T.mesh_obj(f"mi{i}", bm, MIR, "noline", smooth=False); u = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = ((c.x - x) / 1.76 + .5, (c.z - .46) / 3.17)
    tubeobj(f"mf{i}", [V((x + a, YW - .125, z)) for a, z in AP], .065, GOLDM, .018, None, 8, closed=True); lth(f"mk{i}", [(0, 0), (.13, .02), (.16, .14), (.08, .26), (0, .28)], GOLDM, (x, YW - .21, 3.62), .016, None, 16)
    xp = x + BAY / 2; hb(f"pl{i}", .44, .16, 3.5, (xp, YW - .11, 2.35), PINK if i % 2 else GRN, .02, .018); hb(f"pc{i}", .58, .26, .22, (xp, YW - .16, 4.16), GOLDM, .04, .018); hb(f"pb{i}", .56, .24, .26, (xp, YW - .15, .52), GOLDM, .04, .018)
FLA = T.flat("hh_flame", "#fff0a0", 1.5); FLO = T.flat("hh_flame2", "#ffb03a", 1.2); FL = []
def candle(n, p, par=None, k=1.): lth(n, [(0, 0), (.026 * k, 0), (.026 * k, .15 * k), (0, .15 * k)], hm("wax", "#fff8e8", shade=(.84, .78, .86)), p, .006, par, 12); e = _em(n + "f"); e.parent = par; e.location = V(p) + V((0, 0, .15 * k)); [(setattr(q, "visible_shadow", False), setattr(q, "parent", e)) for q in (lathe(n + "a", [(0, 0), (.030 * k, .03 * k), (.026 * k, .06 * k), (0, .13 * k)], FLO, "noline", 12), )]; q = T.ell(n + "b", (.015 * k, .015 * k, .030 * k), (0, -.022 * k, .045 * k), FLA, c="noline", seg=10, rings=8); q.parent = e; q.visible_shadow = False; FL.append(e)
CR = T.toon("hh_crys", "#e8f4ff", shadow=(.78, .80, 1.), ao=False)
def chandelier(n, x, y, z, k=1.):
    e = _em(n); e.location = (x, y, z); e.scale = (k,) * 3; lth(n + "a", [(0, -.32), (.05, -.28), (.10, -.18), (.04, -.06), (.12, .04), (.05, .16), (.03, .34), (.07, .44), (.02, .52), (.012, 2.2), (0, 2.2)], GOLDM, (0, 0, 0), .009, e, 20)
    for i in range(8):
        a = i * math.tau / 8 + .2; c, s = math.cos(a), math.sin(a); tubeobj(f"{n}r{i}", [V((c * r, s * r, h)) for r, h in ((.06, .0), (.20, -.12), (.38, -.12), (.50, .0), (.52, .10))], .015, GOLDM, .006, e, 8); lth(f"{n}c{i}", [(0, 0), (.055, .02), (.05, .035), (0, .03)], GOLDM, (c * .52, s * .52, .10), .005, e, 14); candle(f"{n}k{i}", (c * .52, s * .52, .125), e, .95); o = lth(f"{n}d{i}", [(0, -.09), (.026, -.03), (.012, .02), (0, .03)], CR, (c * .34, s * .34, -.16), .005, e, 8, False)
    return e
CHA = [chandelier(f"ch{i}", x, .55, 3.35, 1.0) for i, x in enumerate((-2.2, 2.4, 7.4, 12.4, 17.4, 21.8, 26.2))]
def candelabrum(n, x, y, h=1.55):
    lth(n, [(0, 0), (.20, 0), (.20, .05), (.07, .12), (.04, .30), (.075, .45), (.035, .60), (.03, h - .2), (.07, h - .1), (.03, h), (0, h)], GOLDM, (x, y, 0), .010, None, 22)
    for i, (a, b) in enumerate(((-.24, .0), (0, .025), (.24, .0))): tubeobj(f"{n}b{i}", [V((x + a * u, y - .001, h - .06 + (b + .02) * u - .10 * math.sin(math.pi * u) * abs(a) * 4)) for u in (j / 6 for j in range(7))], .017, GOLDM, .006) if a else None; candle(f"{n}c{i}", (x + a, y, h - .04 + b), None, 1.25)
for i in range(12): candelabrum(f"cd{i}", -9.1 + 2 * BAY * i / 1.0 * .5 * 1.0 if False else (-4.5 + i) * BAY + 0 if i % 1 == 0 else 0, YW - .55)
# dais with throne for the king
lth("dk", [(0, 0), (1.55, 0), (1.55, .12), (1.25, .12), (1.25, .24), (0, .24)], hm("kstep", "#7a3fc0"), (0, .35, 0), .014, None, 64, False); [lth(f"dkr{i}", [(r - .035, z - .03), (r + .02, z - .03), (r + .02, z + .025), (r - .035, z + .025)], GOLDM, (0, .35, 0), .007, None, 64, False) for i, (r, z) in enumerate(((1.55, .12), (1.25, .24)))]
def throne(x, y, z):
    VL = hm("velv3", "#2f58d0"); hb("tha", .86, .72, .16, (x, y, z + .46), GOLDM, .03, .012); hb("thb", .74, .62, .12, (x, y - .02, z + .57), VL, .05, .010); hb("thc", .86, .14, 1.35, (x, y + .36, z + 1.10), GOLDM, .06, .014); hb("thd", .62, .06, 1.0, (x, y + .27, z + 1.12), VL, .025, .008); ell_("the", (.16, .06, .16), (x, y + .34, z + 1.86), GOLDM, .012); ell_("thf", (.07, .04, .07), (x, y + .27, z + 1.86), hm("ruby", "#f0202e", gloss=.6), .007)
    for s in (-1, 1): hb(f"thg{s}", .11, .66, .10, (x + s * .44, y, z + .82), GOLDM, .04, .010); ell_(f"thh{s}", (.085, .085, .085), (x + s * .44, y - .34, z + .84), GOLDM, .010); [lth(f"thl{s}{q}", [(0, 0), (.05, 0), (.035, .1), (.06, .4), (0, .4)], GOLDM, (x + s * .36, y + q, z), .010, None, 16) for q in (-.28, .28)]; ell_(f"thk{s}", (.07,) * 3, (x + s * .40, y + .36, z + 1.80), GOLDM, .010)
throne(0, 1.15, .24)
# benches and orange trees further on
def bench(n, x, y, w=2.6): hb(n + "a", w, .46, .10, (x, y, .40), GOLDM, .03, .011); hb(n + "b", w - .08, .42, .12, (x, y, .49), hm("velv", "#e8387a", shade=(.62, .42, .66)), .05, .010); [lth(f"{n}{a}{b}", [(0, 0), (.035, 0), (.05, .16), (.04, .36), (0, .36)], GOLDM, (x + a * (w / 2 - .16), y + b * .15, 0), .009, None, 14) for a in (-1, 0, 1) for b in (-1, 1)]
bench("be", XC, .85, 2.7)
def orange(n, x, y): hb(n + "p", .42, .42, .42, (x, y, .24), hm("opot", "#ffffff", shade=(.74, .72, .90)), .02, .012); hb(n + "q", .47, .47, .07, (x, y, .46), GOLDM, .02, .009); lth(n + "t", [(0, .4), (.035, .4), (.035, 1.05), (0, 1.05)], hm("trk", "#8a5236"), (x, y, 0), .008, None, 12); ell_(n + "b", (.36, .36, .36), (x, y, 1.28), hm("hedge2", "#58b84e", shade=(.52, .60, .74)), .014); [ell_(f"{n}o{i}", (.055,) * 3, (x + .34 * math.sin(a) * math.cos(b), y - .34 * math.cos(a) * math.cos(b), 1.28 + .34 * math.sin(b)), hm("oran", "#ff9a2a", gloss=.4), .007, seg=14, rings=10) for i, (a, b) in enumerate(((-.8, .3), (-.1, -.3), (.5, .5), (.9, -.2), (-.4, .8), (1.4, .4), (-1.4, -.1)))]
for i, x in enumerate((-2.6, 2.6, 10.4, 15.5, 20.3)): orange(f"or{i}", x, 2.15)
finish_uv()
# ---------------- cast
K = scaled(king(), 1.10); GD = guard(); GU = gent2(); LA = [lady(i, f"la{i}") for i in range(3)]; ME = [count(), gent2("m2", 9), gent3("m3")]; ST = stars(8); DR = drops(3); PF = puffs(5)
GU.ch_n = GU.ch
def paint_heels(a):                                        # the guest painted his heels himself: red, still dripping
    for k in "LR": sh = a.shoes[k]; sh.heel.data.materials[0] = REDS; [ell_(f"dp{k}{i}", (.010, .010, .022), (x * .27, (.36 + .05 * abs(x) * 6) * .27, z * .27), REDS, 0, sh.r, seg=10, rings=8) for i, (x, z) in enumerate(((.085, .30), (-.07, .26)))]
paint_heels(GU)
BR = _em("brush"); hrod("br1", V((0, 0, -.13)), V((0, 0, .10)), .012, hm("handle2", "#ffb52e"), .005, BR); hrod("br2", V((0, 0, .09)), V((0, 0, .13)), .020, GOLDM, .005, BR); lth("br3", [(0, .12), (.022, .12), (.026, .16), (.004, .22), (0, .22)], REDS, (0, 0, 0), .005, BR, 14)
SOF = {}
for i, a in enumerate(ME): SOF[i] = [sockfoot(a.ch, k, ("#fff0d8", "#d8f0ff", "#fff0a8")[i], ("#ff5f6f", "#3f7fe0", "#8a4fd0")[i]) for k in "LR"]
MSH = []                                                    # loose copies of the men's shoes: thrown on QUIT
for i, a in enumerate(ME): a.at(0, 0, 0); a.pose(0, "neutral"); a.feet(); MSH.append([dup(a.shoes[k].r, f"th{i}{k}") for k in "LR"])
RN = [dup(ME[i % 3].shoes["LR"[i % 2]].r, f"rn{i}") for i in range(15)]            # and everybody else's: the rain of shoes
def off(a): a.hide()
def shoes(a, on, L):
    a.lift = L if on else 0
    for k in "LR": vis(a.shoes[k].r, on)
ML = [a.lift for a in ME]
PATH = [(822, (1.5, -4.5, 1.7), (.05, .3, 1.36), 45), (850, (1.05, -4.5, 1.45), (.02, .3, 1.40), 45), (880, (.75, -4.1, 1.25), (.0, .2, 1.30), 45), (902, (.50, -2.5, .60), (.02, .0, .60), 45), (920, (.30, -1.95, .46), (.02, -.1, .44), 45), (934, (.42, -2.02, .49), (.10, -.1, .47), 45), (954, (4.05, -3.9, 1.05), (4.0, .1, 1.08), 45), (967, (XB - .75, -4.4, 1.25), (XB - .65, .1, 1.14), 45), (982, (XB + .20, -4.2, 1.18), (XB + .18, .1, 1.14), 45), (1000, (XB + .25, -3.95, 1.05), (XB + .20, .1, 1.12), 45), (1016, (XB + .30, -4.2, 1.12), (XB + .10, .1, 1.14), 45), (1036, (XB + 2.9, -4.6, 1.20), (XB + 2.8, .1, 1.20), 45), (1056, (XB + 6.3, -4.5, 1.10), (XB + 6.1, .1, 1.18), 45), (1074, (XB + 8.7, -4.5, 1.12), (XB + 8.5, .1, 1.18), 45), (1094, (XC - .22, -4.75, 1.22), (XC - .10, .2, 1.20), 45), (1122, (XC + .10, -4.55, 1.14), (XC - .05, .2, 1.14), 45), (1150, (XC + .22, -4.3, 1.08), (XC - .01, .2, 1.10), 45), (1172, (XC + .10, -4.4, 1.15), (XC + .02, .2, 1.12), 45), (1200, (XC - .40, -4.9, 1.35), (XC - .02, .2, 1.30), 45)]
CN = _em("cane"); lth("cna", [(0, 0), (.016, 0), (.018, .66), (0, .66)], hm("cnw", "#7a3fc0", gloss=.4), (0, 0, 0), .006, CN, 12); ell_("cnb", (.036,) * 3, (0, 0, .69), GOLDM, .007, CN, seg=16, rings=10); lth("cnc", [(0, .58), (.024, .58), (.024, .62), (0, .62)], GOLDM, (0, 0, 0), .005, CN, 12)
def kingact(f):
    a = K; w = math.sin(f * .13); k_ = 1.10; hd = lambda s: (.225, -.13, .64)
    tp = ss((f - 846) / 6); po = ss((f - 866) / 8); sh = ss((f - 900) / 9) * (1 - ss((f - 944) / 6)); tw = .22 * math.sin((f - 905) * .28) * sh
    a.at(0, .05, 16 + 10 * po - 30 * sh * .6, .24); cb = V((-.36, -.20, .24)); CN.location = cb; CN.scale = (k_, k_, k_ * 1.0); vis(CN, True); rf = V((-.085, 0, 0)).lerp(V((-.10, -.30, .015)), sh); lf = V((.085, 0, 0)); ex = "smug" if f < 862 else "dl_wink" if f < 878 else "smug" if f < 906 else "dl_joy" if f < 945 else "smug"
    wav = V((.385, -.17, .96 + .03 * w)); cane = V((.30, -.16, .72)); aL = V(hd(1)).lerp(wav, tp * (1 - sh)).lerp(V((.36, -.20, .74 + .02 * w)), sh); a.pose(f, ex, armL=tuple(aL), armR=V(cb + V((0, 0, .70 * k_))), poles={"L": (1.2, -.1, .1)} if tp < .3 else None, head_yaw=-.10 * w, head_nod=-.08 * po + .30 * sh, head_tilt=.06 * w, lean=-.05 * po + .06 * sh, legs=(tuple(lf), tuple(rf)), squash=1 + .012 * math.sin(f * .3)); a.feet((0, 0), (-.42 * sh, tw * .6)); a.ch.foot["R"].rotation_euler.z += tw * 1.6
    if sh > .3: bpy.context.view_layer.update(); p = a.shoes["R"].r.matrix_world @ V((0, .11, .04)); burst(ST[:5], f, RED, p + V((0, -.05, 0)), .10, .22, .040, 16)
def dooract(f):
    a, g = GU, GD; w = math.sin(f * .2)
    # the guest struts in, shows his heels; the guard holds up a hand, turns him round; he slinks off
    u = clamp((f - 938) / 36); d = 2.68 * (u * .8 + .2 * ss(u)); m = 1 - ss((f - 970) / 5); tn_ = ss((f - 1001) / 9); o0 = 1012; v = max(0, f - o0) * .036; m2 = ss((f - o0) / 5)
    x = XB - 2.90 + d - v; yw = lerp(66, 26, ss((f - 970) / 8)); yw = lerp(yw, 26 + 254, tn_) if f >= 1001 else yw
    lift = ss((f - 973) / 6) * (1 - ss((f - 992) / 6)); shake = math.sin((f - NORED) * .75) * ss((f - NORED) / 3) * (1 - ss((f - 1000) / 5)); gx, gy = XB + .74, .18
    ex = "smug" if f < 984 else "shock" if f < 1001 else "bs_beg"
    if f < 973 or f > o0: step(a, f, x, .10, yw, d if f < 990 else v, m if f < 990 else m2, expr=ex if f < 1001 else "worried", nb=True, head_yaw=-.35 * m if f < 990 else .45, head_nod=0 if f < 990 else .20)
    else: a.at(x, .10, yw); a.pose(f, ex, nb=True, armL=(.205, -.07, .63) if f < 984 else (.24, -.12, .60), armR=tuple(V((-.205, -.07, .63)).lerp(V((-.33, -.16, .80)), lift)), poles={"R": (-1.2, .15, .1)} if lift < .3 else None, legs=((.085, 0, 0), tuple(V((-.085, 0, 0)).lerp(V((-.17, .10, .20 + .012 * math.sin(f * .7))), lift))), head_yaw=.35 * (1 - tn_), head_nod=.10 * lift, squash=1 - .05 * bump(f, NORED, 4)); a.feet((0, 0), (.95 * lift, .25 * lift))
    # guard: hand up on "Not", wagging finger on "No", then both hands on the shoulders and round he goes
    P_ = V((x, .10, 0)); sh1 = P_ + V((.13, -.02, .93)); sh2 = P_ + V((.10, .12, .93)); hold = ss((f - 996) / 5) * (1 - ss((f - 1013) / 5)); stop = ss((f - 964) / 6); fing = V((-.26, -.30, .95 + 0)) + V((.10 * shake, 0, .02 * abs(shake)))
    gxx = gx - .30 * ss((f - 993) / 6) + .30 * ss((f - 1016) / 9); g.at(gxx, gy, lerp(-22, -72, ss((f - 990) / 8)) + 58 * ss((f - 1016) / 8)); rest_ = V((.18, -.02, .56)); aR = V((-.18, -.02, .56)).lerp(V((-.28, -.26, .92)), stop).lerp(fing, ss((f - NORED + 5) / 4)); aL = rest_.lerp(V((.205, -.07, .63)), stop); po = V((.24, -.24, .93)); fin = ss((f - 1018) / 6)
    aR = aR.lerp(V(g.loc(sh1)), hold); aL = aL.lerp(V(g.loc(sh2)), hold); aR = aR.lerp(V((-.36, -.06, .84)), fin); aL = aL.lerp(V((.205, -.07, .63)), fin)
    g.pose(f, "smile" if f < 968 else "skeptical" if f < NORED - 2 else "tn_no" if False else "angry" if f < 1002 else "skeptical" if f < 1018 else "smug", armR=tuple(aR), armL=tuple(aL), poles={"L": (1.2, .15, .1)} if hold < .1 else None, head_yaw=(-.30 * stop + .10 * shake) * (1 - fin) * (1 - hold) + .55 * hold, head_nod=.18 * lift, legs=((.085, 0, 0), (-.085, 0, 0)), squash=1 + .02 * math.sin(f * .2)); g.feet() if hasattr(g, "shoes") else None
    if f < 1001: BR.location = a.ch.hand_world("L"); show(BR, 0)
def ladiesact(f):
    for i, a in enumerate(LA):
        n = max(0, f - 1018); d = .085 * (n - 6 * (1 - math.exp(-n / 6))) if f < 1070 else .085 * (52 - 6 + 9 * (1 - math.exp(-(f - 1070) / 9))); m = ss((f - 1018) / 5) * (1 - ss((f - 1082) / 14)); x = XB + 4.35 + d - i * 1.02; y = -.05 + .42 * (i % 2); ph = f * .10 + i * 2.1; fw = V((.30, -.18, .98 + .02 * math.sin(f * .5 + i))); wv = bump(f, 1046 + 10 * i, 12); tr = 0
        a.at(x, y, 64 + tr); lg = [tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(d / .56, .28, .05), ((.085, 0, 0), (-.085, 0, 0)))]; a.pose(f, ("rm_adore", "dl_joy", "happy")[i], armL=tuple(V((.27, -.05, .60 + .02 * math.sin(ph))).lerp(fw, wv)), armR=(-.27, -.05, .60 - .02 * math.sin(ph)), legs=lg, bob=.012 * abs(math.sin(d / .56 * math.tau)), head_yaw=(-.45 + .08 * math.sin(ph)) * (1 - math.sin(math.pi * clamp(tr / 360))), head_tilt=.05 * math.sin(ph), lean=.02); a.feet(*[(-.35 * min(1, q[2] / .05), 0) for q in lg])
def menact(f):
    t0 = 1100; SITZ = .555; [vis(q, False) for P_ in MSH for q in P_]
    for i, a in enumerate(ME):
        sx = XC + (.72, .0, -.72)[i]; w = math.sin(f * .16 + i * 2); th = QUIT - 2 + (0, 2, 1)[i]; on = f < 1124 + 3 * i; a.at(sx, 0, 0); shoes(a, on, ML[i]); [vis(q, not on) for q in SOF[i]]
        sit = ss((f - t0 - 2 * i) / 9); up = ss((f - th + 3) / 7) if f > 1165 else 0; k = sit * (1 - up); yw = (-14, 0, 14)[i] * sit; hipz = lerp(0, SITZ - .60, k); y = lerp(.30, .72, k)
        st = V((.085, 0, 0)); fl_ = -hipz - a.lift * 0
        legL, legR = V((.09, lerp(0, -.36, k), -hipz)), V((-.09, lerp(0, -.36, k), -hipz)); look = ss((f - 1082 - 2 * i) / 7) * (1 - sit * .5)
        aL, aR = V((.19, -.04, .60)), V((-.19, -.04, .60)); ex = "neutral" if f < 1088 else "pt_huh" if f < 1100 else "pained" if f < 1124 else ("worried", "pained", "ck_strain")[i]; hn = .34 * look; ln = 0.
        if f < t0 and i != 1: aL = aL.lerp(V((.12, -.20, .86)), look)
        hold = []
        if not on:                              # one sock foot up on the other knee, rubbing it; the other shoe is off too
            r_ = ss((f - 1124 - 3 * i) / 7) * (1 - up); legR = legR.lerp(V((.06, -.30, .52)), r_); rb = .035 * math.sin(f * .62 + i); aL = aL.lerp(V((.12, -.33 + rb, .60)), r_); aR = aR.lerp(V((-.04, -.34 - rb, .59)), r_); hn = lerp(hn, .30 - .22 * bump(f, SILLY + 2, 10), r_); ln = .16 * r_; ex = ("pained", "worried", "ck_strain")[i] if f < MENS + 14 else ("ip_huff" if False else "skeptical", "bored", "angry")[i] if f < QUIT - 9 else ("angry", "ck_strain", "angry")[i] if f < th else "dl_joy"
            # both shoes stand on the floor in front until they are grabbed; then over the shoulder they go
            gb = ss((f - QUIT + 13) / 6)
            for j, q in enumerate(MSH[i]):
                vis(q, True)
                sd = (1, -1)[j]; fx = V((sx + sd * .10, y - .62, .003)); hand = V((sd * .26, -.24, lerp(.60, .92, gb)))
                if f < QUIT - 10: q.matrix_world = Matrix.Translation(fx) @ Matrix.Rotation(D2(yw - sd * 16), 4, "Z")
                elif f < th: hold.append((j, q, sd))
                else: n = f - th; p0 = V((sx + sd * .47, .42, 1.12)); vx = (.007 * sd + (.004, 0, -.004)[i]); p = p0 + V((vx * n, .060 * n, .100 * n - .0052 * n * n)); q.matrix_world = Matrix.Translation(p) @ Euler((-.42 * n, .15 * sd * n, .1 * n)).to_matrix().to_4x4(); vis(q, p.z > -.2 and p.y < 2.75) if n > 0 else None
            if f >= QUIT - 13: g_ = ss((f - QUIT + 13) / 5); lft = ss((f - QUIT + 8) / 6); hi = V((.425, .02, 1.08)); lo = V((.14, -.42, .30)); m_ = lo.lerp(hi, lft); aL = aL.lerp(m_, g_); aR = aR.lerp(V((-m_.x, m_.y, m_.z)), g_); legR = V((-.09, lerp(0, -.36, k), -hipz)).lerp(legR, 1 - g_); ln = lerp(ln, .34 * (1 - lft), g_); hn = lerp(hn, .1 * (1 - lft), g_)
            if f >= th: n = f - th; jy = abs(math.sin((n - 4) * .30)) * ss((n - 4) / 4); aL = V((.34, -.04, 1.20 + .03 * math.sin(n * .8))); aR = V((-.34, -.04, 1.20 - .03 * math.sin(n * .8))); ln = 0; hn = -.10
        jh = .10 * abs(math.sin((f - th - 6) * .36)) * (f > th + 6) * up
        a.at(sx, y, yw, hipz + jh); a.pose(f, ex, nb=True, legs=(tuple(legL), tuple(legR)), armL=tuple(aL), armR=tuple(aR), lean=ln, head_nod=hn, head_tilt=.05 * w, head_yaw=((.35, 0, -.35)[i] * (1 - look) if f < 1100 else 0)); a.feet() if on else None
        if not on: a.ch.foot["R"].rotation_euler = (-.7 * (1 - up) * ss((f - 1124 - 3 * i) / 7), 0, .25); a.ch.foot["L"].rotation_euler = (0, 0, -.25)
        bpy.context.view_layer.update()
        for j, q, sd in hold: h = a.ch.hand_world("LR"[j]); g_ = ss((f - QUIT + 10) / 4); fx = V((sx + sd * .10, y - .62, .003)); q.matrix_world = Matrix.Translation(fx.lerp(h + V((0, -.02, -.07)), g_)) @ Euler((-.9 * g_, 0, D2(yw - sd * 16))).to_matrix().to_4x4()
    for i, q in enumerate(RN):                 # rain of shoes: they come over the men's heads and fall behind them, none across a face
        t0 = QUIT + 1 + ((i * 5) % 12) * .6; n = f - t0; r = random.Random(i); x = XC + (-1.25, 1.30, -.42, .42, -1.05, 1.1, -.75, .75, -1.35, 1.2, -.15, .3, -.6, .95, .05)[i]; p = V((x, 1.75 + r.uniform(-.1, .1), 3.9 - .10 * n - .0060 * n * n)); fl = .06
        if p.z < fl: p.z = fl
        vis(q, n > 0); a_ = min(n, 21); q.matrix_world = Matrix.Translation(p) @ Euler((.33 * a_ + i, .12 * a_, i)).to_matrix().to_4x4()
def anim(f):
    [show(o, 0) for o in (*ST, *DR, *PF, BR)]; [vis(q, False) for q in (*RN, *(p for P_ in MSH for p in P_))]
    for i, e in enumerate(FL): e.scale = (1, 1, 1 + .10 * math.sin(f * .55 + i * 1.9)); e.rotation_euler = (0, .07 * math.sin(f * .31 + i * 2.3), 0)
    kingact(f) if f < 975 else (off(K), vis(CN, False))
    dooract(f) if 936 < f < 1062 else (off(GU), off(GD)); ladiesact(f) if 1004 < f < 1112 else [off(a) for a in LA]; menact(f) if f > 1060 else [(off(a), [vis(q, False) for q in SOF[i]]) for i, a in enumerate(ME)]
    glide(f, PATH, 0, 8, V((gpos(f, PATH)[3], .1, 1.)))
KICKS += [(NORED + 1, .35), (QUIT + 1, .6)]
if __name__ == "__main__": run2(anim)
