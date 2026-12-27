# Persia. 130-321 "Long ago in Persia, riders had to stand up in the saddle. The heel locked their shoe into the stirrup. No slipping!"  one ride, the camera travels beside the horse
import os; os.environ["BLIGHT"] = "persia"
from hkit import *; from hkit import _em, _hull
UP, LOCK, NOS = 191, 241, 294; V0 = .128
X_ = lambda f: V0 * (f - 130)
# ---------------- land
def sand(d, S):
    grad(d, S, "#f0be62", "#eab455", "#f0be62"); w, h = S; r = random.Random(2)
    for i in range(46): x, y, l = r.uniform(.06, .80) * w, r.uniform(.06, .92) * h, r.uniform(.05, .13) * w; c = r.choice(("#d99a3c", "#ffdc8e", "#dfa246")); d.line([(x + l * k / 8, y + 9 * math.sin(k / 8 * math.pi)) for k in range(9)], fill=c, width=r.choice((7, 9, 12)), joint="curve")
def hill(c0, c1, sp, ln, sd):
    def fn(d, S):
        grad(d, S, c1, c0, c0); w, h = S; r = random.Random(sd)
        for i in range(30): x, y, l = r.uniform(.04, .80) * w, r.uniform(.05, .95) * h, r.uniform(.05, .15) * w; d.line([(x + l * k / 8, y - 26 * math.sin(k / 8 * math.pi)) for k in range(9)], fill=ln, width=10, joint="curve")
        for i in range(34): x, y, q = r.uniform(.04, .96) * w, r.uniform(.05, .95) * h, r.uniform(10, 26); [d.ellipse((x + a * q - q, y - q * .8 - (b * q), x + a * q + q, y + q * .8 - b * q), fill=sp) for a, b in ((-1, 0), (0, .6), (1, 0))]
    return fn
g_ = wb("sand", 110, 60, .1, (10, 14, -.05), ht_("pe_sand", tex("hh_pe_sand", (1600, 1600), sand)), 5.2, c="noline")
def road(d, S):
    w, h = S; grad(d, S, "#f8d893", "#f3cd80", "#f8d893"); r = random.Random(9)
    for i in range(40): x, y, l = r.uniform(.03, .85) * w, r.uniform(.05, .95) * h, r.uniform(.03, .10) * w; d.line((x, y, x + l, y), fill=r.choice(("#e2b05e", "#fff0c4")), width=8)
q = wb("road", 110, 4.6, .1, (10, .55, -.038), ht_("pe_road", tex("hh_pe_road", (1600, 1600), road)), 4.6, c="noline")
xs = [-46 + .8 * i for i in range(130)]
strip("h1", 9.5, xs, lambda x: 1.1 + .75 * math.sin(x * .34 + .5) + .35 * math.sin(x * .81), ht_("pe_h1", tex("hh_pe_h1", (1600, 600), hill("#e8a83c", "#ffd268", "#7fae4a", "#c98428", 3))), .03, 3.5)
strip("h2", 15, xs, lambda x: 2.9 + 1.2 * math.sin(x * .23 + 2) + .4 * math.sin(x * .62), ht_("pe_h2", tex("hh_pe_h2", (1600, 600), hill("#d88a3a", "#f7bd58", "#9aa84a", "#b86a28", 5))), .035, 5, 12)
strip("h3", 24, xs, lambda x: 5.4 + 1.9 * math.sin(x * .16 + 4) + .8 * abs(math.sin(x * .41)), ht_("pe_h3", tex("hh_pe_h3", (1600, 600), hill("#b87ab8", "#e0a0c0", "#c890c8", "#9a62a8", 7))), .04, 6, 18)
for i, (x, y, z, k) in enumerate(((-17, 30, 12.5, 2.3), (-5, 31, 10.5, 1.8), (4, 30, 13.2, 2.4), (14, 31, 11.0, 2.0), (-28, 30, 11, 2.2), (24, 30, 12.6, 2.2))): cloud(f"cl{i}", (x, y, z), k)
for i, (x, y, h) in enumerate(((-19, 6.6, 3.4), (-17.9, 7.3, 2.7), (-11, 6.0, 3.2), (-1.0, 6.9, 3.3), (.2, 6.3, 2.5), (11.5, 6.6, 3.4), (12.7, 7.2, 2.6), (22, 6.3, 3.2))): cypress(f"cy{i}", (x, y, 0), h)
for i, (x, y, h) in enumerate(((-14.4, 5.2, 3.4), (-13.3, 6.2, 2.8), (-7.6, 5.5, 3.1), (3.6, 5.3, 3.3), (15.6, 5.4, 3.3), (18.0, 6.4, 2.9))): palm(f"pa{i}", (x, y, 0), h, i)
for i in range(26):
    r = random.Random(i); x, y = -26 + 2.05 * i + r.uniform(-.5, .5), r.choice((3.3, 3.9, 4.4, -2.4 if i % 3 == 0 else 3.6)); k = r.uniform(.22, .40)
    if r.random() < .6: blob(f"bs{i}", [((0, 0, .5 * k), (k, .8 * k, .62 * k), O_), ((k * .8, .05, .32 * k), (.6 * k, .55 * k, .42 * k), O_), ((-k * .8, 0, .3 * k), (.55 * k, .5 * k, .40 * k), O_)], hm("bush", "#7fae3a", shade=(.52, .60, .72)), .012, None).location = (x, y, -.02)
    else: blob(f"rk{i}", [((0, 0, .3 * k), (.8 * k, .6 * k, .45 * k), O_), ((k * .7, 0, .2 * k), (.45 * k, .45 * k, .3 * k), O_)], hm("rock", "#d8a878"), .012, None).location = (x, y, -.02)
# ---------------- the blue-tiled gate and small domed houses
def tiles(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#1f7fc8"); n = 10; q = w / n
    for i in range(n):
        for j in range(int(h / q) + 1):
            x, y = (i + .5) * q, (j + .5) * q; k = (i + j) % 2; d.rectangle((x - q / 2, y - q / 2, x + q / 2, y + q / 2), fill=("#1a6fc0", "#2596d8")[k], outline="#0f4f94", width=5); d.polygon([(x + q * (.36 if a % 2 == 0 else .17) * math.sin(a * math.pi / 8 * 2), y + q * (.36 if a % 2 == 0 else .17) * math.cos(a * math.pi / 8 * 2)) for a in range(8)], fill=("#ffd24a", "#f4fbff")[k]); d.ellipse((x - q * .10, y - q * .10, x + q * .10, y + q * .10), fill=("#e8483a", "#22b0a8")[k])
TL = ht_("pe_tile", tex("hh_pe_tile", (1200, 1200), tiles)); SANDW = hm("sandw", "#f8dca4", shade=(.70, .58, .72)); TURQ = hm("turq", "#25b8c0", shade=(.52, .58, .78), gloss=.45); BLU = hm("bluw", "#2466c0", gloss=.2)
def gate(n, X, Y, W_=2.5, H_=5.2, w=1.15, h0=2.2, h1=3.7):
    IN, OUT = [], []
    for i in range(7): z = h0 * i / 6; IN.append((-w, z)); OUT.append((-W_, H_ * i / 6 * .82))
    for i in range(1, 13): u = i / 12; IN.append((-w * (1 - u ** 1.9), h0 + (h1 - h0) * math.sin(u * math.pi / 2) ** .95)); OUT.append((-W_ + W_ * max(0, (u - .25) / .75), min(H_, H_ * (.82 + .18 * u / .25))))
    IN += [(-x, z) for x, z in IN[-2::-1]]; OUT += [(-x, z) for x, z in OUT[-2::-1]]; bm = bmesh.new(); y0, y1 = Y - .45, Y + .45; R_ = [[bm.verts.new((X + x, y, z)) for x, z in L_] for y, L_ in ((y0, OUT), (y0, IN), (y1, IN), (y1, OUT))]
    for k in range(4):
        for i in range(len(IN) - 1): q = bm.faces.new((R_[k][i], R_[k][i + 1], R_[(k + 1) % 4][i + 1], R_[(k + 1) % 4][i])); q.material_index = int(k in (1, 3))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, [TL, BLU], "noline", smooth=False); u = o.data.uv_layers.new(name="UVMap")
    for lp in o.data.loops: c = o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = ((c.x - X) / 3.2, c.z / 3.2)
    _hull(o, .022, taper=0); tubeobj(n + "r", [V((X + x, y0 - .02, z)) for x, z in IN], .055, GOLDM, .014); hb(n + "t", 2 * W_ + .5, 1.2, .30, (X, Y, H_ + .10), SANDW, .05, .018); hb(n + "b", 1.9 * w, .12, h1, (X, Y + .75, h1 / 2 - .1), hm("dusk", "#6a4a9a"), .02, .0)
    for i in range(7): hb(f"{n}c{i}", .42, .9, .34, (X - W_ + .1 + (2 * W_ - .2) * i / 6, Y, H_ + .36), SANDW, .05, .014)
    for s in (-1, 1):
        x = X + s * (W_ + .62); lth(f"{n}m{s}", [(0, 0), (.58, 0), (.52, .3), (.46, 4.9), (.46, 5.0), (0, 5.0)], SANDW, (x, Y, 0), .022, None, 32); [lth(f"{n}k{s}{i}", [(.44, z), (.52, z), (.52, z + .38), (.44, z + .38)], (TURQ, BLU)[i % 2], (x, Y, 0), .014, None, 32) for i, z in enumerate((1.2, 2.5, 3.8))]; lth(f"{n}g{s}", [(.4, 4.95), (.70, 5.05), (.70, 5.30), (.4, 5.32)], TURQ, (x, Y, 0), .018, None, 32); lth(f"{n}h{s}", [(0, 5.2), (.40, 5.2), (.40, 5.8), (0, 5.8)], SANDW, (x, Y, 0), .018, None, 24); lth(f"{n}d{s}", [(.38, 5.78), (.52, 6.0), (.44, 6.35), (.16, 6.72), (.03, 7.0), (0, 7.05)], TURQ, (x, Y, 0), .020, None, 32)
gate("gate", 7.4, 6.3)
def house(n, x, y, w, h, col, dome=True):
    hb(n, w, 1.6, h, (x, y, h / 2 - .05), hm("hs" + col[1:], col, shade=(.70, .58, .72)), .06, .018); hb(n + "r", w + .16, 1.76, .16, (x, y, h - .02), SANDW, .03, .014); lth(n + "d", [(w * .36, h), (w * .40, h + .22), (w * .30, h + .52), (w * .10, h + .74), (0, h + .92)], TURQ, (x, y, 0), .018, None, 32) if dome else None
    P_ = [V((x + .28 * s * (1 - 0), y - .80, 0)) for s in (-1, 1)]; o = grid_obj(n + "o", [[V((x - w * .22 * 1, y - .815, z * h * .62)), V((x + w * .22, y - .815, z * h * .62))] for z in (0, .35, .7)] + [[V((x - w * .22 * math.cos(a), y - .815, h * .434 + w * .30 * math.sin(a))), V((x + w * .22 * math.cos(a), y - .815, h * .434 + w * .30 * math.sin(a)))] for a in (.3, .6, .9, 1.2, 1.5)], hm("dusk", "#6a4a9a"), ol=.014)
for i, a in enumerate(((-21.5, 6.8, 2.2, 1.9, "#ffe2b0", 1), (-8.8, 7.2, 2.3, 1.7, "#ffcf98", 1), (-5.4, 7.6, 1.9, 2.2, "#fff0d0", 1), (1.9, 7.6, 1.6, 1.6, "#ffcf98", 0), (13.9, 7.4, 2.3, 1.9, "#ffe2b0", 1), (17, 7.8, 1.9, 2.4, "#ffcf98", 1))): house(f"ho{i}", *a)
finish_uv()
# ---------------- riders
A1 = scaled(rider(ns=34), 1.15); H1 = Horse("h1"); R1 = Ride(A1, H1, "r1"); A2 = scaled(rider("ri2", 13, "#c8324a", "#ffe08a", "#2a9a8a", "#2466c0", "#ffd23f", TEALS), 1.12); H2 = Horse("h2_", col="#f0e6da", mane="#8a7a94", sock="#b8a8b8"); R2 = Ride(A2, H2, "r2")
PF = puffs(7); ST = stars(8); LK, LKS = padlock()
CP = [(118, (3.5, -4.2, 1.0), (.30, 0, 1.34), 45), (148, (2.9, -4.7, 1.35), (.24, 0, 1.45), 45), (176, (2.6, -4.7, 1.75), (.20, 0, 1.58), 45), (200, (2.8, -4.5, 1.55), (.14, 0, 1.78), 45), (218, (2.3, -4.0, 1.60), (.10, 0, 1.66), 45), (232, (.86, -1.68, 1.12), (.03, -.34, 1.04), 45), (262, (.62, -1.50, 1.08), (.02, -.34, 1.05), 45), (277, (.76, -1.68, 1.12), (.03, -.32, 1.06), 45), (292, (2.4, -4.15, 1.55), (.06, -.15, 1.68), 45), (326, (2.9, -4.4, 1.60), (.10, -.15, 1.74), 45)]
def anim(f):
    [show(o, 0) for o in (*ST, *PF)]; x = X_(f); d = x; m = 1.; close = ss((f - 218) / 14) * (1 - ss((f - 280) / 14)); m = 1 - .55 * close
    H1.at(x, 0, 90); H1.gallop(f, d, m); n = math.sin(d / 1.75 * math.tau + .9); H1.head(-.42 * (1 - .4 * bump(f, 160, 30)) - .25 * ss((f - 296) / 8), .05 + .10 * n, .04 * n); H1.expr("grin" if f < 200 or f > 292 else "smile", (-.5, .1), -.2, 0, f)
    x2 = x - 2.75 + .45 * math.sin((f - 130) * .02); H2.at(x2, 2.35, 90); H2.gallop(f, x2 + .7); H2.head(-.30, .05 + .1 * math.sin((x2 + .7) / 1.75 * math.tau), 0); H2.expr("smile", (-.4, 0), 0, 0, f + 30)
    up = ss((f - UP + 6) / 12); up2 = ss((f - UP - 8) / 12); w = math.sin(f * .45)
    # ---- the rider: reins, a wave, up in the saddle with arms wide; the click; leaning right out
    ti = .42 * ss((f - NOS + 3) / 9) * (.86 + .14 * math.cos((f - NOS) * .22)); rl = V((.10, -.27, .72)); rr = V((-.10, -.27, .72)); wide = lambda s: V((s * .40, -.06, 1.02 + .035 * w * s)); a = ss((f - UP + 2) / 9) * (1 - ss((f - 224) / 8)); b = ss((f - NOS + 6) / 8)
    aR = rr.lerp(wide(-1), a); aL = rl.lerp(wide(1), a); wv = bump(f, 160, 12); aR = aR.lerp(V((-.34, -.14, 1.06 + .05 * math.sin(f * .8))), wv); aR = aR.lerp(V((-.36, -.12, .98 + .03 * w)), b); aL = aL.lerp(V((.30, -.06, 1.12)), b)
    ex = "happy" if f < UP - 4 else "dl_joy" if f < 226 else "smile" if f < NOS - 4 else "grin" if f < 308 else "laugh"
    sl = .075 * ss((f - 219) / 8) * (1 - ss((f - LOCK + 5) / 5) ** 2); jl = math.exp(-max(0, f - LOCK) / 4) * math.sin(max(0, f - LOCK) * 1.3)
    R1.pose(f, up=max(up, 0) * 1. + .04 * w * up - .06 * abs(jl), lean=.10 * (1 - up) + .03 * n - .06 * a, tilt=ti, yaw=-.42 + .06 * a - .30 * b, slide=sl, sw=0, armL=tuple(aL), armR=tuple(aR), expr=ex, nb=True, head_yaw=-.28 - .1 * b, head_tilt=.05 * w * a - .10 * b, head_nod=-.06 * a)
    R2.pose(f, up=up2, lean=.08, yaw=-.40, expr="smile" if f < UP else "happy", head_yaw=-.2, armR=tuple(rr.lerp(V((-.38, -.06, 1.0)), up2 * .9)))
    # ---- click!
    bpy.context.view_layer.update(); tr = H1.b.matrix_world @ V((-.35, -.03, -.04)); burst(ST, f, LOCK, tr + V((0, -.06, .06)), .12, .27, .034, 15)
    k = eo(clamp((f - LOCK + 4) / 5), 2) * (1 - ss((f - 262) / 6)); LK.location = tr + V((.150, -.05, .285 + .006 * w)); LK.rotation_euler = (0, .10 * jl, .3); LK.scale = (.44 * k * (1 + .12 * bump(f, LOCK + 1, 4)),) * 3; vis(LK, k > .01); LKS.location = (0, 0, .055 * (1 - ss((f - LOCK + 2) / 2)))
    for i, o in enumerate(PF):                    # dust from the hooves, each cloud stays where it was kicked up
        c = 14; j = (f - i * 2) // c; t0 = j * c + i * 2; u = (f - t0) / c; r = random.Random(j * 7 + i); q = .16 * math.sin(math.pi * min(1, u * 1.15 + .06)) * (.7 + .5 * r.random()); o.location = (X_(t0) - .55 + r.uniform(-.2, .2), r.choice((-.16, .16, 2.35)) + 0, .10 + .26 * u); o.rotation_euler = (0, u * .5, D2(-35)); show(o, q if 0 < u < 1 else 0)
    bz = H1.b.location.z - .985; K_ = [(q, (p[0] + x, p[1], p[2] + bz * close), (l[0] + x, l[1], l[2] + bz * close), v) for q, p, l, v in CP]; glide(f, K_, .4 * math.sin(f * .06), 7 if close < .5 else 5, tr if close > .5 else V((x + .1, 0, 1.6)))
KICKS += [(LOCK + 1, .7), (NOS + 1, .4)]
if __name__ == "__main__": run2(anim)
