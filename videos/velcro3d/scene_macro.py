# Through the microscope. 503-690 "...hundreds of tiny hooks! Hooks that grab every little loop they touch. Fur, socks, pants."
import os; os.environ["BLIGHT"] = "macro"
from vkit import *; from vkit import _em, _hull, _cyl, _solid
F0, F1 = 503, 690; HOOK, GRAB, TOUCH, FACE, FURF, SOCK, PANT = 543, 584, 613, 622, 636, 655, 673
def dr(az, el): a, e = D2(az), D2(el); return V((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
# ---------------- the world in the glass: a ball painted from inside with soft round lights
def drops(d, S):
    w, h = S; gradient(d, S, "#1a7f8c", "#26a08e", "#5cc07a", "#1f8a86", "#145a78"); R_ = random.Random(3)
    for i in range(150):
        x, y, r = R_.uniform(0, w), R_.uniform(h * .06, h * .94), R_.uniform(18, 95); c = R_.choice(("#2fb79a", "#7fd884", "#3fc4b4", "#c8ec7a", "#1c8f98", "#ffe58a")); c = tuple(int(c[k:k + 2], 16) for k in (1, 3, 5)); q = 1 / max(.25, math.cos((y / h - .5) * math.pi))
        for ox in (-w, 0, w): d.ellipse((x + ox - r * q, y - r, x + ox + r * q, y + r), fill=c); d.ellipse((x + ox - r * .80 * q, y - r * .80, x + ox + r * .80 * q, y + r * .80), fill=tuple(int(lerp(v, u, .35)) for v, u in zip(c, (34, 150, 146))))
def world():
    p = tex("ma_drops0", (2400, 1200), drops); q = p.replace("drops0", "drops"); from PIL import ImageFilter; Image.open(p).filter(ImageFilter.GaussianBlur(5)).save(q); bm = T.bm_sphere(15, 64, 40); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); o = T.mesh_obj("world", bm, emit_tex("ma_world", q), "noline"); o.visible_shadow = False; me = o.data; uv = me.uv_layers.new().data
    for pl in me.polygons:
        ac = math.atan2(pl.center.y, pl.center.x)
        for li in pl.loop_indices: v = me.vertices[me.loops[li].vertex_index].co.normalized(); a = math.atan2(v.y, v.x) if v.xy.length > 1e-4 else ac; a += math.tau * round((ac - a) / math.tau); uv[li].uv = (a / math.tau + .5, math.asin(clamp(v.z, -1, 1)) / math.pi + .5)
world()
# ---------------- camera way first: no spine may stand on it
CAM = [(503, dr(-84, 38) * 1.80, dr(-34, 24) * 1.25, 50), (522, dr(-34, 46) * 1.98, dr(16, 26) * 1.35, 50), (540, dr(14, 36) * 2.85, dr(52, 14) * 1.45, 47), (556, V((1.15, -2.95, 1.25)), V((1.55, -.70, .50)), 44), (574, V((2.10, -3.55, 1.45)), V((2.12, -.40, .42)), 42), (604, V((2.22, -3.70, 1.40)), V((2.28, -.40, .42)), 42), (618, V((2.10, -3.75, 1.25)), V((2.15, -.40, .40)), 42), (637, V((.05, -9.7, .85)), V((-.06, 0, .06)), 42), (660, V((.0, -9.5, .55)), V((0, 0, .02)), 42), (691, V((-.03, -9.0, .30)), V((0, 0, -.10)), 42)]
WAY = [V(gpos(f, CAM)[:3]) for f in range(503, 600)]
# ---------------- the burr: a ball with a face and hooks all over
B = _em("B"); CORE = T.toon("ma_core", "#ffffff", tex=leafpaint("macore", "#b9803a"), shadow=(.60, .46, .62)); core = T.ell("core", (1., 1., 1.), ZERO, CORE, c="noline", seg=64, rings=44); sph_uv(core, .55); core.parent = B; _hull(core, .022, taper=.1)
SHM = mv("shaft", "#86b43c", shade=(.54, .56, .62), gloss=.25); TPM = mv("shtip", "#ffd23c", shade=(.84, .58, .44), gloss=.5); HB = V((.86, -.42, .20)); TIPS = []
def spine(d, L, r, side, n=11):
    """spine from the ball outward with a hook at its end, bent over toward side"""
    d = d.normalized(); s_ = (side - d * side.dot(d)).normalized(); a = [d * (.90 + (L - .90) * i / 5) for i in range(6)]; c = a[-1] + s_ * r; b = [a[-1] - d * .10] + [c - s_ * r * math.cos(D2(215 * i / n)) + d * r * math.sin(D2(215 * i / n)) for i in range(n + 1)]; TIPS.append((c + d * r, d)); return a, b
SA_, SB_ = [], []; n = 0
for i, d in enumerate(ball_dirs(96, .4)):
    if d.dot(V((0, -1, 0))) > .74 or d.dot(HB.normalized()) > .93: continue
    L = 1.62 + .12 * math.sin(i * 2.3); r = .125 + .02 * (i % 3); s_ = V((math.sin(i * 1.9), math.cos(i * 1.3), .9 * math.sin(i * 2.7) + .3)); a, b = spine(d, L, r, s_)
    if min((p - q).length for q in WAY for p in a[1:] + b) < .24: TIPS.pop(); continue
    b = spine(d, L, r, s_, 44)[1]; TIPS.pop()   # same hook, smoother curve
    SA_.append(a); SB_.append(b)
tubes("spA", SA_, .066, SHM, .015, B, 20, .050); tubes("spB", SB_, .053, TPM, .013, B, 20, .030)
LUMP = puffball("lumps", [(*(d * .94), .13 + .03 * (i % 3)) for i, d in enumerate(ball_dirs(60, 1.7)) if d.dot(V((0, -1, 0))) < .72], mv("lump", "#a0692e", shade=(.60, .48, .62)), .012, .6, 14); LUMP.parent = B
# the hero hook: straight out to the right, curls up and back
HX, HR_ = 1.86, .185; HE = _em("hero"); HE.parent = B; HE.location = HB; tubes("heA", [[V((-.10 + (HX - HB.x + .08) * i / 6, 0, 0)) for i in range(7)]], .085, SHM, .017, HE, 28, .070); arcz = [V((HX - HB.x - .10, 0, 0))] + [V((HX - HB.x + HR_ * math.sin(D2(t)), 0, HR_ - HR_ * math.cos(D2(t)))) for t in range(0, 197, 4)] + [V((HX - HB.x - .16, 0, 2 * HR_ - .045))]; tubes("heB", [arcz], .072, TPM, .016, HE, 28, .040)
HEY = Eyes("hey", .074, 1.0, HE); HEY.e.location = (HX - HB.x + .05, -.055, HR_ * 2 + .075); EYS = []
near = sorted((i for i in range(len(TIPS)) if TIPS[i][1].dot(dr(42, 22)) > .60 and min((TIPS[i][0] - q).length for q in WAY) > .90), key=lambda i: -TIPS[i][1].dot(dr(42, 22)))[:7]
for k, i in enumerate(near): e = Eyes(f"ey{k}", .052, 1.0, B); e.e.location = TIPS[i][0] + V((.02, -.075, -.01)); e.e.rotation_euler = (0, 0, .10); EYS.append(e)
# the face of the burr on its bald front
FC = _em("face"); FC.parent = B; FE = Eyes("fe", .20, 1.10, FC); FE.e.location = (0, -.96, .20); FM = _em("fmo"); FM.parent = FC; ys = lambda x, z: -math.sqrt(max(0, 1 - x * x - z * z)) - .012; ink_line("fms", [(x, ys(x, z), z) for x, z in arcp(0, -.12, .38, .26, 200, 340, 16)], .024, FM); FO = E_("fmo2", (.21, .09, .13), (0, ys(0, -.36) + .02, -.37), MTH, FC, .018); FT = E_("fmt", (.12, .06, .06), (0, ys(0, -.42) - .045, -.44), TNG, FC, 0)
[E_(f"fck{x}", (.10, .03, .065), (x * .52, ys(x * .52, -.10) + .015, -.10), flatm("fck", "#e88a5a"), FC, 0, (0, 0, x * .55)) for x in (-1, 1)]
# ---------------- a piece of knitted wool with loops
def knit(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ff7fae"); a, b = w / 8, h / 10
    for i in range(8):
        for j in range(-1, 11): x, y = i * a, j * b; d.polygon([(x + 4, y), (x + a * .5 - 3, y + b * .55), (x + a * .5 - 3, y + b * 1.35), (x + 4, y + b * .8)], fill="#ff9cc2"); d.polygon([(x + a - 4, y), (x + a * .5 + 3, y + b * .55), (x + a * .5 + 3, y + b * 1.35), (x + a - 4, y + b * .8)], fill="#f56a9e")
def catmull(P, k=8):
    """soft curve through all the points"""
    P = [V(p) for p in P]; Q = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]
    return [.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]) for t in (j / k for j in range(k))] + [P[-1]]
def soften(P, n):
    """n rounds of light smoothing, ends stay"""
    P = P.copy()
    for _ in range(n): P[1:-1] = .25 * P[:-2] + .5 * P[1:-1] + .25 * P[2:]
    return P
W = _em("wool"); WM = T.toon("ma_knit", "#ffffff", tex=tex("ma_knitp", (512, 512), knit), shadow=(.72, .50, .72)); o = box("wob", .9, 3.0, 4.2, (.45, 0, 0), WM, .10); T.uv_box(o, 1.); A(W, o, .018); LPM = mv("mloop", "#ff6aa4", shade=(.76, .50, .72)); PP = []
for i in range(5):
    for j in range(3):
        if i == 2 and j == 0: continue
        y, z = -1.0 + 1.0 * j, -1.5 + .75 * i + .2 * (j % 2); PP.append([V((.06 - .52 * math.sin(math.pi * k / 56) ** .8, y + .02 * k / 56, z - .17 * math.cos(math.pi * k / 56) * (1 + .4 * math.sin(math.pi * k / 56)))) for k in range(57)])
tubes("wol", PP, .050, LPM, .014, W, 18); LO = Tube("big", 140, .056, LPM, .016, 20); LEY = Eyes("ley", .070, 1.0)
# ---------------- fur, sock, trousers
DG = Pet("dog", k=2.05); SKE = _em("sock"); c1, c2 = "#4f9ae8", "#ffd23f"; dense = [V(p) for p in resample([V((0, 0, .30)), V((0, 0, 0)), V((0, 0, -.20)), V((.03, 0, -.36)), V((.16, 0, -.47)), V((.34, 0, -.50)), V((.50, 0, -.49))], 34)]; o = tubes("sob", [dense], .150, mv("so" + c1[1:], c1), .017, SKE, 20); o.data.materials.append(mv("so" + c2[1:], c2))
for p in o.data.polygons: z, x = p.center.z, p.center.x; p.material_index = int(z > .20 or (x < .16 and (-.02 < z < .08 or -.24 < z < -.14)) or x > .42)
PN = _em("pants"); PM = mv("trou", "#3f63c8", shade=(.60, .56, .80)); o = puffball("pnb", [(0, 0, .30, .30)], PM, .001, 1., 26); o.parent = PN; o.scale = (1.15, .72, .85); hide(o, True); [hide(q, True) for q in o.children]
tubes("pnl", [[V((-.10, 0, .52)), V((-.13, 0, .25)), V((-.19, 0, -.10)), V((-.25, 0, -.45)), V((-.28, 0, -.72))], [V((.10, 0, .52)), V((.13, 0, .25)), V((.19, 0, -.10)), V((.25, 0, -.45)), V((.28, 0, -.72))]], .185, PM, .018, PN, 20, .165); A(PN, box("pnw", .62, .36, .13, (0, 0, .60), PM, .05), .016); A(PN, box("pbk", .13, .04, .11, (0, -.20, .60), GLD, .02), .010); [A(PN, _cyl(f"pnc{x}", .185, .09, (x * .283, 0, -.76), mv("trouc", "#8fb0ff"), (0, -x * .10, 0)), .014) for x in (-1, 1)]; [ink_line(f"pnk{x}", [(x * .30, -.13, .42), (x * .20, -.19, .36), (x * .12, -.20, .38)], .012, PN) for x in (-1, 1)]
POL = [T.ell(f"pol{i}", (.055 + .02 * (i % 3),) * 3, ZERO, mv("pol" + str(i % 3), ("#ffe27a", "#ffb84a", "#c8f07a")[i % 3]), c="noline", seg=16, rings=12) for i in range(22)]; [_hull(o, .009, taper=0) for o in POL]
finish_uv(); sc.view_settings.exposure = .02; FL = Flash(); W1 = ClothWipe("cwt", trousers_tex()); ST = starset(8)
def stick(e, f, t0, a, p, rot, k0=1., spin=2.):
    """flies from a, sticks at p in local space of the burr at t0, with a little recoil"""
    u = clamp((f - t0 + 13) / 13); hide_ = f < t0 - 13; tagv(e, not hide_); q = V(a).lerp(V(p), u ** 1.2) + V((0, -.5 * math.sin(math.pi * u), .5 * math.sin(math.pi * u))); e.location = q + V((0, 0, .06 * damp(f - t0, 7, .9))); e.rotation_euler = (rot[0], rot[1] + spin * (1 - u) + .10 * damp(f - t0, 9, .7), rot[2]); return not hide_
SKE.parent = B; PN.parent = B; DG.root.parent = B
def anim(f):
    reset(ST); w = math.sin(f * .2); hit = sum(damp(f - t, 9, .8) * k for t, k in ((TOUCH, .055), (FURF, -.05), (SOCK, .06), (PANT, -.05))); tug = fade(f, TOUCH, TOUCH + 3) * (1 - fade(f, 632, 640)) * math.sin((f - TOUCH) * .9) * .03; B.rotation_euler = (.03 * math.sin(f * .05) + hit * .4, hit + tug, .03 * math.sin(f * .07) - .2 * hit); B.location = (.04 * damp(f - TOUCH, 9, .8), 0, .05 * math.sin(f * .10) * fade(f, 625, 640))
    for i, o in enumerate(POL): r = random.Random(i); a = f * .006 * r.uniform(.6, 1.4) + r.uniform(0, 6.3); R_ = r.uniform(2.8, 4.6); o.location = (R_ * math.sin(a), 1.2 + R_ * .5 * math.cos(a), r.uniform(-2.6, 3.2) + .2 * math.sin(f * .04 + i))
    # hooks wake up one by one, look at the lens
    for k, e in enumerate(EYS): t = f - HOOK - 1.6 * k; o_ = clamp(t / 4) * (1 - bump(f, 560 + 5 * k, 2.5)); e.pose(o_ * (1 - fade(f, 612, 618)), (-.5 + .9 * fade(f, 562, 570), .2), "up" if f < 562 else "angry", 1 + .25 * damp(t, 6, .8))
    HEY.pose(fade(f, HOOK + 4, HOOK + 9) * (1 - .45 * fade(f, 570, 576) * (1 - fade(f, 606, TOUCH))) * (1 - bump(f, 598, 2.5)), (.9 * fade(f, 566, 572), .25 * fade(f, 566, 572) * (1 - fade(f, 604, 612))), "angry" if f < TOUCH + 6 else None, 1 + .12 * fade(f, TOUCH, TOUCH + 3))
    # the wool drifts in from the right, its big loop slides over the hook and is caught
    a = fade(f, 562, 592); dx = lerp(2.4, 0, a) + .16 * fade(f, 598, 611) + .10 * fade(f, TOUCH, TOUCH + 4) + tug * 2.2 + .5 * fade(f, 628, 644); tagv(W, f > 556); W.location = (3.02 + dx, HB.y + 1.0, .30); W.rotation_euler = (0, .03 * w, 0)
    lift = .62 * (1 - fade(f, 588, 600)); hx = B.matrix_basis @ V((HX, HB.y, HB.z)); ex = lerp(1.62 + dx, HX + HR_ - .115 , fade(f, 600, TOUCH)) if f < TOUCH else hx.x + HR_ - .115; ez = HB.z + .175 + lift + .04 * w * (1 - fade(f, 590, 600)); rr = lerp(.21, .125, fade(f, TOUCH - 4, TOUCH)); sag = .16 * (1 - fade(f, 600, TOUCH)); Fx = 3.08 + dx; L_ = [V((Fx, HB.y - .24, .38))]
    for i in range(1, 7): u = i / 7; L_.append(V((lerp(Fx, ex + rr, u), lerp(HB.y - .24, HB.y - rr, ss(u)), lerp(.38, ez, u) - sag * math.sin(math.pi * u) * .6 + .02 * math.sin(f * .3 + i) * (f < TOUCH))))
    L_ += [V((ex + rr - rr * math.sin(t), HB.y - rr * math.cos(t), ez + (.05 * math.cos(t)))) for t in (math.pi * i / 10 for i in range(11))]
    for i in range(6, 0, -1): u = i / 7; L_.append(V((lerp(Fx, ex + rr, u), lerp(HB.y + .24, HB.y + rr, ss(u)), lerp(.46, ez, u) - sag * math.sin(math.pi * u) * .6 + .02 * math.sin(f * .3 + i) * (f < TOUCH))))
    L_.append(V((Fx, HB.y + .24, .46))); R_ = resample(catmull(L_), 140); g_ = fade(f, 598, TOUCH); LO.set(soften(R_, 30) * (1 - g_) + soften(R_, 5) * g_, f > 560); LEY.e.location = V((lerp(Fx, ex, .52), HB.y - .30, lerp(.42, ez, .5) + .10)); LEY.pose(1. if f > 560 else 0, (-.7, -.2 if f < 600 else 0), "up" if f < 598 else "sad", 1 + .30 * fade(f, TOUCH - 1, TOUCH + 2)); burst(ST, f, TOUCH, (HX + .35, HB.y - .4, HB.z + .22), .42, .72, .085, 14)
    # the burr's own face
    fa = f >= 612; tagv(FC, fa)
    if fa: hp = sum(bump(f, t + 3, 7) for t in (FURF, SOCK, PANT)); FE.pose(1 - bump(f, 648, 2.5) - bump(f, 667, 2.5), (-.6 * bump(f, 634, 10) + .7 * bump(f, 654, 9) - .1, .5 * bump(f, 634, 10) + .3 * bump(f, 654, 9) - .9 * bump(f, 673, 9)), "up" if hp > .15 else "angry", 1 + .10 * hp); tagv(FM, hp <= .12); [hide(q, hp <= .12) for q in (FO, FT, *FO.children)]; FO.scale = FT.scale = (1, 1, 1); FO.scale = (1, 1, .75 + .4 * clamp(hp))
    # things that stick
    p1 = dr(-37, 33) * 1.95; u = clamp((f - FURF + 13) / 13); on = f > FURF - 13; tagv(DG.root, on)
    if on:
        q = V((-4.6, -2.2, 2.6)).lerp(p1, u ** 1.2); lg = [(x, y + .10 * math.sin(f * .8 + i), .05 + .03 * math.cos(f * .8 + i)) for i, (x, y) in enumerate(((.09, -.30), (-.09, -.28), (.10, .32), (-.10, .30)))]; DG.pose(f, q.x, q.y, q.z - .65, 66, "stand", hy=-1.05, nod=-.05, tilt=.10 * w, mouth="open" if f < FURF + 10 else "sad", brow="up" if f < FURF + 10 else "sad", wide=1.2, look=(.3 if f < 660 else -.4, 0), roll=-.18 + .9 * (1 - u) + .10 * damp(f - FURF, 9, .7), ear=.5 * (1 - u) + .4 * damp(f - FURF, 8, .7), legs=lg, wag=.4, nb=f < FURF + 14)
    stick(SKE, f, SOCK, (4.4, -2.0, 2.0), dr(37, 30) * 1.98 + V((-.02, 0, .10)), (0, -.05, .25), spin=3); SKE.scale = (1.35,) * 3
    stick(PN, f, PANT, (1.5, -3.0, -4.6), V((.02, -1.62, -1.56)), (-.32, .06, 0), spin=-1.6); PN.scale = (1.15,) * 3
    for t0, c in ((FURF, p1), (SOCK, dr(44, 30) * 1.95), (PANT, V((0, -1.9, -1.75)))): 
        if t0 <= f < t0 + 18: burst(ST, f, t0, V(c) + V((0, -.5, 0)), .60, 1.00, .13, 14)
    v = gpos(f, CAM); foc = V(v[3:6]) if f < 556 else V((2.0, -.4, .4)) if f < 624 else V((0, -1.5, 0)); cams(f, [(f - 1, 0, f + 1, v[:3], v[3:6], v[6], v[:3], v[3:6], v[6], 0, 5 if f < 556 else 8, tuple(foc), 0)]); FL.set(1 - fade(f, 502, 512)); W1.set((f - 683.5) / 14, 90)
KICKS += [(HOOK, .3), (TOUCH, .5), (FURF, .3), (SOCK, .3), (PANT, .3)]
if __name__ == "__main__": run2(anim)
