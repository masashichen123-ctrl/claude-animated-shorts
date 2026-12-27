# The bakery, morning. 87-318 "(In Connecticut,) there was a bakery called the Frisbie Pie Company. You eat the pie. And what's left? A round metal tin. Somebody threw one. And it (FLEW!)"
import os; os.environ["BLIGHT"] = "bakery"
from bakery_set import *; from bakery_set import _em, _hull, _cyl, _add
VIDS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUT, EAT0, EAT1, UP, GLEAM, TAKE, THROW = 170, 180, 211, 226, 250, 264, 288
# pies on the front table: one big cream pie at the left end is the first thing seen
FT = [Disc("ft0", "tin", pie="cream")]; FT[0].put((-1.30, .10, TBZ + .057), (0, 0, 1), .3)
TR1 = ib("tray", .60, .56, .03, (-1.30, .10, TBZ - .008), STLD, .008, .007); FT[0].put((-1.30, .10, TBZ + .068), (0, 0, 1), .3)
pies("ft1", "cherry", -1.72, .36, TBZ + .003, .2, .92); pies("ft2", "apple", -.74, .37, TBZ + .003, .5, .92); lth("bowl", [(0, 0), (.07, 0), (.15, .11), (.16, .12), (.145, .12), (.07, .02), (0, .02)], mt("by_bowl", "#3f8fd8", gloss=.5), (.92, .40, TBZ - .004), .008)
[H(T.ell(f"ch{i}", (.033,) * 3, (.92 + .055 * math.cos(i * 1.3) * (i > 0), .40 + .055 * math.sin(i * 1.3) * (i > 0), TBZ + .085 + .035 * (i == 0)), CHER, c="noline", seg=16, rings=10), .005) for i in range(6)]
lth("pin", [(0, -.20), (.018, -.20), (.022, -.145), (.034, -.14), (.034, .14), (.022, .145), (.018, .20), (0, .20)], CRM, (.62, .02, TBZ + .030), .007, seg=20, rot=(0, math.pi / 2, .5))
STACK = [pies(f"ts{i}", "tin", STX + .01 * (i % 2), STY - .02 + .008 * (i % 3), STZ + .0245 * i + .002, i * .4) for i in range(7)]
finish_uv()
B, E_, W_ = baker(), eater(), worker(); CP = Disc("cp", "tin", pie="cherry"); ET = Disc("et", "tin"); WG = [wedge(f"wg{i}", ET.root, i) for i in range(8)]; TT = Disc("tt", "tin"); STM = [Steam("sa", 5), Steam("sb", 4)]; TRL = Trail("trl"); GS = [star(f"gs{i}", "#ffffff") for i in range(2)]; [H(o, .10) for o in GS]
CRB = [T.ell(f"cb{i}", (.016 + .006 * (i % 3), .014, .012), (0, 0, -9), (CRU, CHER, CRUD)[i % 3], c="noline", seg=10, rings=6) for i in range(22)]; [H(o, .004) for o in CRB]
FK = _em("fork"); tubeobj("fk0", [V((0, 0, -.10)), V((0, 0, .06))], .009, STL, .004, FK); [tubeobj(f"fk{i}", [V((0, 0, .06)), V(((i - 2) * .017, 0, .075)), V(((i - 2) * .017, 0, .135))], .0055, STL, .003, FK) for i in (1, 2, 3)]
# face of the eater mirrored in the tin (upside down, like in a spoon)
rf = pic("refl", os.path.join(VIDS, "barber3d", "faces", "pt_huh_0_0.png"), .1, .1, (0, 0, -9)); bpy.data.objects.remove(rf)
def reflpic(name, face):
    from PIL import Image
    p = os.path.join(P.OUT, name + ".png"); S = 600; im = Image.new("RGB", (S, S), "#b9c9ea"); d = ImageDraw.Draw(im); [d.ellipse((S / 2 - r, S / 2 - r, S / 2 + r, S / 2 + r), fill=c) for r, c in ((290, "#cfdcf6"), (215, "#b4c4e8"), (205, "#d6e2fa"))]
    h = Image.new("RGBA", (S, S), (0, 0, 0, 0)); q = ImageDraw.Draw(h); q.ellipse((165, 150, 435, 440), fill="#2f2636"); q.ellipse((172, 178, 428, 442), fill="#f4f6ff", outline="#241726", width=9); q.polygon([(175, 270), (190, 190), (300, 150), (412, 190), (425, 270), (380, 225), (340, 240), (300, 220), (255, 240), (215, 222)], fill="#2f2636"); f_ = Image.open(os.path.join(VIDS, "barber3d", "faces", face + "_0_0.png")).convert("RGBA").resize((330, 330)); h.alpha_composite(f_, (138, 160)); q.rectangle((262, 436, 338, 600), fill="#22a08f"); im.paste(h, (0, 0), h); im = im.rotate(180); im.save(p); return p
RF = lathe("rfl", [(0, -.0385), (.150, -.0385), (.150, -.0405), (0, -.0405)], T.toon("fb_rfl", "#ffffff", tex=reflpic("fb_refl", "gr_awe"), shadow=(.80, .82, .96), ao=False, grad=.2), "noline", 44, smooth=False); RF.parent = ET.root; RF.visible_shadow = False; ul = RF.data.uv_layers.new().data
for lp in RF.data.loops: v = RF.data.vertices[lp.vertex_index].co; ul[lp.index].uv = (.5 + v.x / .29, .5 + v.y / .29)
KN = [(87, (-1.30, -.62, 1.42), (-1.30, .16, .86), 40), (96, (-1.28, -1.02, 1.50), (-1.26, .4, .98), 42), (118, (-.88, -2.05, 1.40), (-.92, .9, 1.16), 45), (146, (-.34, -2.30, 1.34), (-.36, .9, 1.13), 46), (172, (-.12, -2.02, 1.30), (-.20, .9, 1.08), 46), (205, (-.08, -1.86, 1.27), (-.17, .7, 1.06), 46), (232, (.08, -1.46, 1.25), (.0, .6, 1.05), 44), (252, (.20, -1.36, 1.25), (.13, .6, 1.03), 42), (263, (1.00, -2.35, 1.34), (1.02, 1.2, 1.10), 46), (276, (1.72, -1.75, 1.36), (1.86, 1.6, 1.16), 46), (289, (2.00, -1.35, 1.40), (2.20, 2.0, 1.24), 47), (299, (2.40, -.55, 1.46), (2.62, 2.6, 1.46), 47), (310, (2.62, .85, 1.58), (2.72, 3.4, 1.72), 48), (319, (2.68, 2.55, 1.80), (2.90, 6.0, 2.10), 48)]
EX, EY, TX_ = .06, .84, .06; ETP = V((TX_, .30, TBZ + .058)); WX, WY = 1.98, 1.42
TF = [(THROW, (WX + .34, WY + .02, 1.02)), (296, (2.62, 2.05, 1.38)), (303, (2.74, 2.75, 1.68)), (311, (2.76, 3.7, 1.90)), (319, (2.86, 5.0, 2.12))]
def anim(f):
    w = math.sin(f * .33); glide(f, KN, .25 * math.sin(f * .05), 8, (0, .4, 1.)); [show(o, 0) for o in (*GS, *CRB)]; TRL.off(); [c.set(f, .08 + .05 * math.sin(f * .07)) for c in CUR]
    for i, (o, s) in enumerate(FIRE): o.scale = (s * (1 + .08 * math.sin(f * .8 + i * 2)), .10, s * (1 + .16 * math.sin(f * .63 + i * 1.7)))
    STM[0].up(f, (-1.30, .06, TBZ + .16), .6, .22, .09, 40, 1 - ss((f - 125) / 10))
    # ---- baker: smells his pie, walks along behind the table, serves
    t0, t1 = 112, 158; x0, x1 = -1.22, -.62; u = clamp((f - t0) / (t1 - t0)); u = .8 * u + .2 * ss(u); x = lerp(x0, x1, u); m = ss((f - t0) / 4) * (1 - ss((f - t1 + 4) / 5)); yw = lerp(4, 58, m); by = 1.02
    if f >= 262: yb = by
    carry = ss((f - 100) / 7); srv = ss((f - PUT + 9) / 9); B.at(x, by, yw + 26 * srv)
    p0 = V((-1.30 + .10, .62, TBZ + .30)); hold = V((x + .05 + .17 * m, by - .34 + .06 * m, 0.93 + .010 * math.sin(f * .5))); cp = mix(V((-.98, .46, TBZ + .068)), hold, carry); cp = mix(cp, ETP, srv) + V((0, -.02, .10 * math.sin(math.pi * srv)))
    side = V((math.cos(B.yaw), math.sin(B.yaw), 0)); hL, hR = cp + side * .235 + V((0, 0, .0)), cp - side * .235; fin = ss((f - PUT - 3) / 8); rl, rr = wpt(B, (.17, -.06, .58)), wpt(B, (-.17, -.06, .58)); joy = pulse(f, 182, 214, 7); a, b = look_at(B, (EX, EY, 1.1))
    hL = mix(mix(hL, rl, fin), wpt(B, (.20, -.18, .90 + .02 * w)), joy); hR = mix(mix(hR, rr, fin), wpt(B, (-.20, -.18, .90 - .02 * w)), joy)
    walk(B, f, x, by, B.yaw / D2(1), x - x0, m, st=.15, expr=pick(f, (0, "happy"), (104, "smile"), (124, "dl_joy"), (150, "smile"), (186, "tn_down"), (200, "gr_awe"), (222, "smile")), armL=hL, armR=hR, nb=f > 180, head_yaw=clamp(a, -.6, .6) * ss((f - 160) / 8), head_nod=.18 * (1 - ss((f - 100) / 8)) + .05, head_tilt=.03 * w); worn(B.hat, B)
    CP.put(cp, (0, 0, 1), .3 * u) if f < PUT + 1 else show(CP.root, 0); STM[1].up(f, cp + V((0, -.02, .08)), .6, .16, .07, 36, (1 - ss((f - 156) / 8)) * ss((f - 90) / 4))
    # ---- eater: fork up, eats in no time, looks for more, finds the tin
    n = (f - EAT0) / (EAT1 - EAT0) * 8; left = 8 - int(clamp(n, 0, 8)); eat = pulse(f, EAT0 - 2, EAT1, 3); up = ss((f - UP) / 10) * (1 - ss((f - 260) / 9)); E_.at(EX, EY, 0); wait = 1 - ss((f - EAT0 + 4) / 4)
    show(ET.root, 1); q = eat * math.sin(f * 2.4); lk = ss((f - EAT1 - 2) / 6)
    pt = ETP + V((0, 0, .008 * eat * math.sin(f * 2.9))); tilt = V((0, -.66, .75)); ep = mix(pt, V((EX + .03, EY - .46, .895 + .006 * w)), up); eu = V((0, 0, 1)).lerp(tilt, up); ET.put(ep, eu, 0.); hide(RF, f < EAT1 + 1)
    if f <= PUT: show(ET.root, 0)
    for i, o in enumerate(WG): hide(o, not (PUT < f and (3, 7, 0, 4, 1, 6, 5, 2).index(i) < left))
    fh = V((EX - .22, EY - .30, .90 + .03 * w)); fl = V((EX + .22, EY - .30, .90 - .03 * w)); shv = lambda s, ph: V((EX + s * (.10 + .05 * math.sin(f * 2.1 + ph)), EY - .36 + .07 * math.cos(f * 2.1 + ph), .93 + .13 * math.sin(f * 2.1 + ph)))
    rim = [mix(ep + V((s * .238, 0, .010)), V((EX + s * .25, EY - .30, TBZ + .03)), 1 - max(up, ss((f - 218) / 6)) if f < 250 else ss((f - 262) / 6)) for s in (1, -1)]
    aL = mix(mix(fl, shv(1, 0), eat), rim[0], ss((f - EAT1 - 1) / 6)); aR = mix(mix(fh, shv(-1, math.pi), eat), rim[1], ss((f - EAT1 - 1) / 6))
    a, b = look_at(E_, ep) if f > PUT else look_at(E_, cp); hy = clamp(a, -.6, .6) * (1 - ss((f - 262) / 8)) + .62 * ss((f - 272) / 8)
    ex = "bs_want" if f < EAT0 - 2 else ("bs_chewa" if (f // 3) % 2 else "bs_drool") if f < EAT1 else "bs_chewb" if f < EAT1 + 5 else "happy" if f < 219 else "pt_huh" if f < UP + 6 else "ck_awe" if f < 268 else "tn_awe" if f > THROW + 3 else "smile"
    E_.pose(f, ex, armL=aL, armR=aR, head_yaw=hy, head_nod=.12 * eat + .20 * lk * (1 - ss((f - 262) / 8)) + .05 * q, head_tilt=.04 * q + .05 * math.sin(f * .2) * wait, squash=1 + .05 * bump(f, 219, 5) - .03 * eat * abs(q), lean=.05 + .06 * eat, nb=True)
    FK.location = E_.ch.hand_world("R"); FK.rotation_euler = (.35 + .3 * q, .15, 0); show(FK, 1 if f < EAT1 + 1 else 1 - ss((f - EAT1 - 1) / 3))
    for i, o in enumerate(CRB):
        t0 = EAT0 + 1 + i * 1.35; t = f - t0
        if 0 < t < 17: r = random.Random(i); a_ = r.uniform(.2, 2.94); v = r.uniform(.012, .026); o.location = (EX + math.cos(a_) * (.10 + v * t), EY - .40 - .006 * t, .92 + (.030 + .012 * r.random()) * t - .0036 * t * t); show(o, 1 - ss((t - 12) / 5))
    if GLEAM - 3 < f < GLEAM + 16: o = GS[0]; k = (f - GLEAM + 3) / 19; o.location = ep + V((.175, -.09, .05)); o.rotation_euler = (0, k * 2.2, 0); show(o, .09 * math.sin(math.pi * k))
    # ---- worker at the window: takes a tin, looks left, looks right, flicks it
    tk = ss((f - TAKE + 6) / 6); wd = ss((f - 280) / 6) * (1 - ss((f - THROW + 2) / 3)); th = ss((f - THROW + 3) / 3); W_.at(WX, WY, lerp(-6, 34, ss((f - 280) / 6)) + 100 * th); top = V((STX + .02, STY - .02, STZ + .0245 * 6 + .06)); hd = mix(top, wpt(W_, (0, -.36, .84)), tk); hd = mix(hd, V((WX - .22, WY - .26, .92)), wd)
    lr = -.62 * pulse(f, 267, 271, 3) + .62 * pulse(f, 274, 279, 3); grip = hd + V((-.22, -.02, .01)); rlx = [wpt(W_, (s * .18, -.05, .58)) for s in (1, -1)]
    if f < 256: aR = mix(rlx[1], top + V((-.02, -.24, .02)), ss((f - 246) / 10)); aL = rlx[0]
    elif f < THROW - 3: aR = mix(top + V((-.02, -.24, .02)), hd + V((-.235, .0, .01)), tk); aL = mix(rlx[0], hd + V((.235, .0, .01)), tk * (1 - ss((f - 280) / 5))); aL = mix(aL, wpt(W_, (.24, -.12, .86)), ss((f - 281) / 5))
    else: k_ = clamp((f - THROW + 3) / 3); aR = mix(V((WX - .455, WY - .26, .93)), V((WX + .14, WY + .10, 1.02)), k_) if f <= THROW else mix(V((WX + .14, WY + .10, 1.02)), wpt(W_, (-.24, -.30, 1.16)), ss((f - THROW) / 5)); aL = wpt(W_, (.24, -.05, .74))
    W_.pose(f, "smile" if f < 266 else "smug" if f < 266 else "ip_sly" if f < THROW - 6 else "ck_strain" if f <= THROW else "ck_awe", armL=aL, armR=aR, head_yaw=lr + .5 * th * 0, head_nod=.04, lean=.04 + .10 * th - .05 * wd, squash=1 - .06 * wd + .05 * bump(f, THROW, 4), nb=f > 266)
    if f < TAKE - 6: show(TT.root, 0)
    elif f < THROW: s = ss((f - THROW + 3) / 3); TT.put(mix(hd, V((WX + .34, WY + .02, 1.02)), s), mix((0, 0, 1), (0, 0, -1) if f > 272 else (0, 0, 1), 0) if f < 269 else Matrix.Rotation(math.pi * ss((f - 269) / 8), 3, "X") @ V((0, 0, 1)), 3 * s)
    else: p = path(f, TF); TT.put(p, V((.10 * math.sin(f * .5), -.22, -1)), .70 * (f - THROW) + 3); TRL.draw(f, lambda t: path(t, TF), 6, .9, f0=THROW)
    STACK[6].hide_render = f >= TAKE - 6
KICKS += [(EAT0 + 1, .3), (THROW, .5)]
if __name__ == "__main__": run2(anim)
