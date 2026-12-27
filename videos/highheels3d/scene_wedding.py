# A wedding today, 1195-1280. "So next time your feet hurt at a wedding, blame a horse."  a guest with sore feet, and next to them the horse in a bow tie, caught
import os; os.environ["BLIGHT"] = "wedding"
from hkit import *; from hkit import _em, _hull
HURT, WED, BLAME, HRS = 1222, 1235, 1250, 1259
def lawn(d, S):
    w, h = S; n = 8
    for i in range(n): d.rectangle((i * w / n, 0, (i + 1) * w / n, h), fill=("#8cb84a", "#7cab42")[i % 2])
    r = random.Random(3)
    for i in range(70): x, y = r.uniform(.03, .97) * w, r.uniform(.03, .97) * h; d.line((x, y, x + 8, y - 22), fill="#5c9038", width=6); d.line((x + 12, y, x + 14, y - 26), fill="#5c9038", width=6)
def planks(d, S):
    w, h = S; n = 8; r = random.Random(1)
    for i in range(n): d.rectangle((0, i * h / n, w, (i + 1) * h / n), fill=r.choice(("#d8925a", "#cf8850", "#e09c64")), outline="#8a4e34", width=7); x = r.uniform(.15, .85) * w; d.line((x, i * h / n, x, (i + 1) * h / n), fill="#8a4e34", width=7); d.line((x * .4, (i + .5) * h / n, x * .4 + 120, (i + .5) * h / n), fill="#b8734a", width=6)
wb("lawn", 44, 30, .1, (0, 11, -.05), ht_("we_lawn", tex("hh_we_lawn", (1400, 1400), lawn)), 4.4, c="noline"); wb("deck", 8.4, 9.2, .12, (0, 2.4, .0), ht_("we_deck", tex("hh_we_deck", (1200, 1200), planks)), 2.2, c="noline"); hb("dedge", 8.6, 9.4, .10, (0, 2.4, -.03), hm("dedge", "#9a5a3c"), .02, .014)
# trees and hills at sunset
xs = [-22 + .8 * i for i in range(56)]
strip("wh1", 16, xs, lambda x: 2.2 + .7 * math.sin(x * .4 + 1) + .3 * math.sin(x * .9), hm("wh1", "#6a9a52", shade=(.60, .54, .76)), .03, 3.5); strip("wh2", 24, xs, lambda x: 4.6 + 1.2 * math.sin(x * .24 + 4), hm("wh2", "#b06a9a", shade=(.70, .60, .84)), .04, 5)
def tree(n, x, y, k, c): e = _em(n); e.location = (x, y, 0); e.scale = (k,) * 3; lth(n + "t", [(0, 0), (.16, 0), (.10, .5), (.10, 1.4), (0, 1.4)], hm("trk", "#8a5236"), (0, 0, 0), .012, e, 14); melt(n + "c", [((0, 0, 2.0), (.80, .75, .75), O_), ((-.55, 0, 1.75), (.55, .5, .5), O_), ((.55, .1, 1.7), (.55, .5, .5), O_), ((.1, -.2, 2.55), (.5, .5, .45), O_)], hm("tr" + c[1:], c, shade=(.56, .52, .76)), .07, 3, e, .02)
for i, (x, y, k, c) in enumerate(((-5.4, 9.5, 1.5, "#5a9a4a"), (-3.0, 11.5, 1.7, "#7aa84a"), (3.4, 11.5, 1.8, "#5a9a4a"), (5.8, 9.2, 1.5, "#7aa84a"), (.4, 13.0, 1.6, "#4f8f52"), (-8, 11, 1.8, "#7aa84a"), (8.4, 11, 1.7, "#4f8f52"))): tree(f"tr{i}", x, y, k, c)
for i, (x, y, z, k) in enumerate(((-6, 30, 12.5, 2.2), (4.5, 31, 14.5, 2.4), (13, 30, 12, 2.2))): cloud(f"cl{i}", (x, y, z), k)
q = T.ell("sun", (1.6, .1, 1.6), (-3.2, 33, 9.2), T.flat("hh_sun", "#fff0b0", 1.25), c="noline", seg=40, rings=20); q.visible_shadow = False
# flower arch
AR = [V((1.55 * math.cos(a), 5.9, 2.0 + 1.55 * math.sin(a))) for a in (math.pi * i / 24 for i in range(25))]; AR = [V((1.55, 5.9, .05))] + AR + [V((-1.55, 5.9, .05))]; tubeobj("arch", AR, .07, WHT if False else hm("archw", "#fff6ec", shade=(.78, .72, .90)), .012)
r_ = random.Random(6)
for i in range(30): a = math.pi * (i / 29); R0 = 1.55 + r_.uniform(-.08, .08); p = V((R0 * math.cos(a), 5.84 + r_.uniform(-.06, .06), 2.0 + R0 * math.sin(a))); ell_(f"af{i}", (r_.uniform(.13, .20),) * 3, p, hm("wf" + str(i % 4), ("#ff7fa8", "#fff0f0", "#ffb04a", "#6fb85a")[i % 4]), .011, seg=16, rings=12)
for s in (-1, 1): [ell_(f"ag{s}{i}", (.16, .14, .15), (s * (1.55 + .05 * (i % 2)), 5.82, .22 + .30 * i), hm("wf" + str(i % 4), ("#ff7fa8", "#fff0f0", "#ffb04a", "#6fb85a")[i % 4]), .011, seg=16, rings=12) for i in range(6)]
# strings of lights
BL = []
for s in (-1, 1): [lth(f"po{s}{y}", [(0, 0), (.06, 0), (.045, 3.9), (.08, 3.95), (0, 4.0)], hm("post", "#8a5236"), (s * 3.3, y, 0), .012, None, 14) for y in (1.2, 5.4)]
for j, (a, b, sg) in enumerate((((-3.3, 1.2, 3.85), (3.3, 5.4, 3.85), .55), ((3.3, 1.2, 3.85), (-3.3, 5.4, 3.85), .75), ((-3.3, 5.4, 3.85), (3.3, 5.4, 3.85), .35), ((-3.3, 1.2, 3.85), (3.3, 1.2, 3.85), .50))):
    L_ = sagline(a, b, sg, 22); q = tubeobj(f"sl{j}", L_, .009, INKT, 0); q.visible_shadow = False
    for i in range(1, 22, 2): BL.append(bulb(f"bu{j}{i}", tuple(L_[i] - V((0, 0, .07))), .062))
# tables
def table(n, x, y, cake=False):
    c = hm("cloth", "#fff8f0", shade=(.78, .72, .90)); G = [[V((x + r * math.cos(a) * (1 + .035 * math.cos(9 * a) * (z < .7)), y + r * math.sin(a) * (1 + .035 * math.cos(9 * a) * (z < .7)), z)) for a in (math.tau * i / 54 for i in range(54))] for r, z in ((.05, .80), (.60, .80), (.63, .77), (.66, .45), (.70, .10))]; grid_obj(n + "a", G, c, True, .012)
    if cake: [lth(f"{n}c{i}", [(0, z), (r, z), (r, z + .22), (0, z + .22)], hm("cake", "#fff0f4", shade=(.80, .72, .88)), (x, y, 0), .010, None, 32) for i, (r, z) in enumerate(((.38, .81), (.27, 1.02), (.16, 1.23)))]; [ell_(f"{n}i{i}{k}", (.034,) * 3, (x + r * math.cos(a), y + r * math.sin(a), z), hm("ice", "#ff7fa8"), .006, seg=12, rings=8) for i, (r, z, m) in enumerate(((.38, .84, 14), (.27, 1.05, 10), (.16, 1.26, 7))) for k, a in enumerate(math.tau * q / m for q in range(m))]; ell_(n + "t", (.07, .05, .07), (x, y, 1.52), hm("ruby", "#f0202e", gloss=.6), .008)
    else: lth(n + "v", [(0, .80), (.07, .80), (.10, .90), (.05, 1.02), (.07, 1.06), (0, 1.05)], hm("vase", "#7ac8e0", gloss=.5), (x, y, 0), .009, None, 20); blob(n + "f", [((.09 * math.cos(a), .09 * math.sin(a), .05 * (i % 2)), (.085,) * 3, O_) for i, a in enumerate(math.tau * q / 6 for q in range(6))], hm("wf0", "#ff7fa8"), .009, None).location = (x, y, 1.14)
table("ta", -2.35, 2.5, True); table("tb", 2.5, 3.5); table("tc", -2.7, 5.0)
def chair(n, x, y, yaw, h=.46, col="#fff6ec"):
    e = _em(n); e.location = (x, y, .06); e.rotation_euler = (0, 0, D2(yaw)); m = hm("chw", col, shade=(.76, .70, .90)); hb(n + "s", .50, .48, .06, (0, 0, h - .03), m, .02, .010, e); hb(n + "c", .46, .44, .06, (0, -.005, h + .025), hm("chc", "#48b8c0"), .028, .009, e)
    [hrod(f"{n}l{a}{b}", V((a * .21, b * .20, 0)), V((a * .21, b * .20, h - .04)), .024, m, .012, e) for a in (-1, 1) for b in (-1, 1)]; tubeobj(n + "b", [V((-.22, .23, h - .04)), V((-.23, .27, h + .30)), V((-.19, .29, h + .54)), V((0, .30, h + .62)), V((.19, .29, h + .54)), V((.23, .27, h + .30)), V((.22, .23, h - .04))], .024, m, .012, e); [hrod(f"{n}d{i}", V((a, .235, h - .02)), V((a, .295, h + .59)), .014, m, .010, e) for i, a in enumerate((-.10, 0, .10))]; return e
GX, GY, GYW, SEAT = -.52, .0, 14, .46; chair("ch", GX, GY + .02, GYW); chair("ch2", -1.75, 1.75, 150); chair("ch3", 1.75, 2.75, 210)
finish_uv()
# ---------------- cast
G0 = bride_guest(); PMP = [Shoe("p" + k, .27, .42, "pump", REDS, REDS, ol=.0055, ns=26, na=20, glint=False) for k in "LR"]; H = Horse("hw", tack=False, saddle=False); DR = drops(6); ST = stars(6, "sr", "#ff5a4a")
SK_ = [sockfoot(G0.ch, k, "#fbf8f4", "#ff8a8a") for k in "LR"]; [setattr(o, "hide_render", True) for o in G0.ch.foot.values()]
BT = _em("bt"); BT.parent = H.b; BT.location = (0, -.775, .155); BT.rotation_euler = (.45, 0, 0); RD = hm("tie", "#e8246a", gloss=.3); [ell_(f"bt{s}", (.125, .045, .085), (s * .125, 0, 0), RD, .010, BT, (0, s * .22, 0)) for s in (-1, 1)]; ell_("btk", (.045, .055, .05), (0, -.015, 0), RD, .009, BT); q = torus("btc", .185, .022, (0, .165, .07), (.45, 0, 0), RD, c="noline", seg=36); A(BT, q, .006)
BD = Act(Char("bride", shirt="#ffffff", hair="#8a4a26"), 5); bun(BD.ch, "#8a4a26"); dress(BD.ch, "#ffffff", "#ffd8e4", L=.10); GM = Act(Char("groom", shirt="#3f4a9a", hair="#2b2430"), 9); tie(GM.ch, "#ffffff"); buttons(GM.ch)
veil = grid_obj("veil", [[V((r * math.sin(a), .03 + r * .8 * -math.cos(a), z)) for a in (D2(75) + (math.tau - 2 * D2(75)) * i / 24 for i in range(25))] for r, z in ((.05, .30), (.20, .24), (.27, .05), (.29, -.25), (.32, -.55))], hm("veil", "#ffffff", shade=(.84, .82, .96)), ol=.008, par=BD.ch.head, two=.010)
PATH = [(1182, (-.95, -5.6, 1.75), (.03, .4, 1.42), 45), (1200, (-.75, -5.2, 1.55), (.04, .3, 1.36), 45), (1222, (-.45, -4.5, 1.30), (.06, .1, 1.24), 45), (1244, (-.05, -4.35, 1.30), (.09, .1, 1.24), 45), (1262, (.22, -4.0, 1.34), (.06, .05, 1.26), 45), (1290, (.42, -3.75, 1.36), (.09, .05, 1.28), 45)]
def anim(f):
    [show(o, 0) for o in (*DR, *ST)]; w = math.sin(f * .16)
    for i, b in enumerate(BL): lit(b, (i + f // 10) % 5 != 0)
    # ---- the guest: rubs one foot, winces on "hurt", then the slow look at the horse and the finger
    a = G0; k_ = a.ch.scale; tn_ = ss((f - BLAME + 3) / 9); pt = ss((f - HRS + 4) / 4); hz = .06 + SEAT + .055 + .035 - .602; rb = .035 * math.sin(f * .55) * (1 - tn_); hu = bump(f, HURT + 1, 9)
    a.at(GX, GY, GYW, hz); lz = .06 - hz
    lgL = V((.09, -.36, lz + .0)); lgR = V((.045, -.30, lz + .47 + .03 * hu))
    aL = V((.13, -.33 + rb, lz + .56)); aR = V((-.05, -.35 - rb, lz + .54)); aL = aL.lerp(V(a.loc(V((.42, -.10, 1.42)))), pt) if f > 1240 else aL; j = .012 * math.sin(f * 1.5) * pt * (f < HRS + 12)
    ex = "pained" if f < 1212 else "worried" if f < HURT - 2 else "pained" if f < WED + 6 else "worried" if f < BLAME else "skeptical" if f < HRS - 2 else "angry"
    a.pose(f, ex, legs=(tuple(lgL), tuple(lgR)), armL=tuple(aL + V((j, 0, j))), armR=tuple(aR), lean=.12 * (1 - tn_) + .06 * hu, head_nod=.26 * (1 - tn_) - .22 * hu, head_yaw=.10 * (1 - tn_) + .52 * tn_, head_tilt=.06 * w * (1 - tn_) + .05 * hu, squash=1 - .04 * hu); a.ch.foot["R"].rotation_euler = (-.75, 0, .35); a.ch.foot["L"].rotation_euler = (-.10 - .12 * math.sin(f * .3), 0, -.2)
    for i, q in enumerate(PMP): q.put((GX + (.40, .66)[i] - .08, GY - (.62, .54)[i], .063), (38, 62)[i]); 
    PMP[1].r.rotation_euler = (0, 1.35, D2(80)); PMP[1].r.location.z = .063 + .045
    bpy.context.view_layer.update(); ft = a.ch.root.matrix_world @ (V(lgR) + V((0, -.03, .03)))
    for i, o in enumerate(ST): t = (f - HURT - i % 3) / 13; an = -.5 + i * 1.05; o.location = ft + V((math.cos(an) * (.13 + .15 * t), -.12, math.sin(an) * (.13 + .15 * t))); o.rotation_euler = (0, t, 0); show(o, .048 * math.sin(math.pi * t) if 0 < t < 1 else 0)
    # ---- the horse: hums along with the music, freezes, sweats, looks away
    ca = ss((f - HRS + 1) / 3); aw = ss((f - HRS - 8) / 6); H.at(.96, .72, -27, .06); H.stand(f, 0); sw = math.sin(f * .30) * (1 - ca); tr = .010 * math.sin(f * 2.1) * ca * (1 - aw * .5)
    H.head(.10 + .10 * sw - .10 * ca + .48 * aw + tr, .06 + .05 * abs(sw) - .10 * bump(f, HRS + 2, 5) - .06 * aw, .09 * sw + .06 * aw, .0); H.expr("smile" if f < HRS - 3 else "sweat" if f < 1272 else "ooh", (.0 if f < BLAME else -.75 * (1 - aw) + .9 * aw, .0 + .5 * aw), .0 if f < HRS - 3 else .9, 0, f + 8 if f < HRS - 6 else None)
    bpy.context.view_layer.update(); Mh = H.hb.matrix_world
    for i, o in enumerate(DR):
        t0 = HRS - 1 + (i * 4) % 13; t = (f - t0) % 14 if f >= t0 else -1; u = t / 14; s = (-1, 1)[i % 2]; p = Mh @ V((s * (.185 + .10 * u + .02 * (i // 2)), -.06, .30 - .05 * (i // 2))); o.location = p + V((0, -.02, .10 * u - .34 * u * u)); o.rotation_euler = (0, s * .5 * (1 - u), 0); show(o, .95 * math.sin(math.pi * min(1, u * 1.1 + .08)) if t >= 0 else 0)
    # ---- the couple turns slowly under the arch
    th = f * .045; c = V((.10 + .10 * math.sin(f * .03), 4.35, .06)); d = V((math.cos(th), math.sin(th), 0)); p1, p2 = c + d * .235, c - d * .235; y1 = math.degrees(math.atan2(-d.x, d.y)); st = lambda s: tuple((sx * .085, 0, .035 * max(0, math.sin(f * .28 + (0 if sx * s > 0 else math.pi)))) for sx in (1, -1))
    BD.at(p1.x, p1.y, y1, .06); GM.at(p2.x, p2.y, y1 + 180, .06); BD.pose(f, "rm_adore", nb=True, armL=(.10, -.33, .92), armR=(-.12, -.33, .92), legs=st(1), head_tilt=.08, bob=.008 * math.sin(f * .28)); GM.pose(f, "happy", nb=True, armL=(.13, -.31, .74), armR=(-.13, -.31, .74), legs=st(-1), head_tilt=-.06)
    glide(f, PATH, 0, 7, V((0, .1, 1.3)))
KICKS += [(HRS + 1, .4)]
if __name__ == "__main__": run2(anim)
