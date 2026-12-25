# Popcorn Short in the Blender look: the cart, the big machine, the cast and small animation helpers. Import instead of pc after setting BLIGHT.
from pc import *
from pc import _em, _hull, _cyl, _add, _tor
from PIL import Image, ImageDraw, ImageFont
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../barberpole/assets/Nunito-Black.ttf")
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png"); im = Image.new("RGB", size); fn(ImageDraw.Draw(im), size); q = f"{p}.{os.getpid()}.png"; im.save(q); os.replace(q, p); return p
def word(d, S, s, col, k=.78, sp=.06, dy=0):
    """letters spread over a sign"""
    w, h = S; f = ImageFont.truetype(FONT, int(h * k)); ws = [d.textlength(c, font=f) for c in s]; g = h * sp; x = (w - sum(ws) - g * (len(s) - 1)) / 2
    for c, a in zip(s, ws): d.text((x + a / 2, h / 2 + dy * h), c, font=f, fill=col, anchor="mm"); x += a + g
def picture(name, path, w, h, loc, par=None, c="noline", d=.012):
    o = box(name, w, d, h, loc, emit_tex(name, path), 0, c=c); uvplane(o); o.parent = par; o.visible_shadow = False; return o
def A(e, o, ol=.007): o.parent = e; _hull(o, ol, taper=0.0) if ol else None; return o
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def key(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / max(1e-6, b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def heap(name, rx, ry, h, s, seed=1, ol=.006):
    R = random.Random(seed); it = []; n = int(2.6 * rx * ry / s / s)
    for i in range(n): a = i * 2.39996; q = math.sqrt((i + .5) / n); it.append((V((q * rx * .95 * math.cos(a), q * ry * .95 * math.sin(a), h * (1 - q ** 2.4) + R.uniform(-.3, .3) * s)), s * R.uniform(.85, 1.15), seed * 100 + i))
    return kernels(name, it, ol)
BON, BOFF = T.flat("pc_bon", "#fff2a0", 1.5), T.flat("pc_boff", "#8d83a6", 1.0)
def bulb(name, loc, r=.03, par=None): o = T.ell(name, (r,) * 3, loc, BON, c="noline", seg=12, rings=8); _hull(o, .006, taper=0); o.parent = par; o.visible_shadow = False; return o
def lit(o, on): o.data.materials[0] = BON if on else BOFF
WARM = sf("warm", "#ffe9b4"); STEEL2 = sf("steel", "#cfd6e4", gloss=.6); BLU = sf("blue", "#2f7fe0", gloss=.3); GLD = sf("gold", "#ffc23a", gloss=.5)
def stripe_roof(name, r, h, par, sy, n=16, z=0):
    o = lathe(name, [(r * .97, -.10), (r, -.10), (r, 0), (r * .30, h * .72), (r * .22, h * .92), (0, h)], RED, "noline", n * 4); o.data.materials.append(WHT)
    for p in o.data.polygons: p.material_index = int(math.floor((math.atan2(p.center.y, p.center.x) / math.tau + 1) * n + .001) % 2)
    o.scale = (1, sy, 1); o.location = (0, 0, z); return A(par, o, .009)
def showcase(name, par, w, d, z0, h, nb=9):
    """the lit glass box full of popcorn: returns the bulbs under its roof"""
    A(par, box(name + "_bk", w - .03, .012, h, (0, d / 2 - .01, z0 + h / 2), WARM), .005); A(par, box(name + "_fl", w + .04, d + .04, .045, (0, 0, z0 - .01), GLD, .01), .007); A(par, box(name + "_tp", w + .04, d + .04, .05, (0, 0, z0 + h), GLD, .01), .007)
    for x in (-1, 1):
        for y in (-1, 1): A(par, rod(f"{name}_p{x}{y}", V((x * w / 2, y * d / 2, z0)), V((x * w / 2, y * d / 2, z0 + h)), .015, GLD, c="noline"), .005)
    hp = heap(name + "_hp", w * .49, d * .45, h * .30, .042, 5); hp.parent = par; hp.location = (0, 0, z0 + .03)
    k = lathe(name + "_kt", [(0, 0), (.10, .0), (.125, .03), (.125, .12), (.135, .125), (.135, .14), (0, .15)], STEEL2, "noline", 28); k.location = (0, .0, z0 + h * .60); A(par, k, .007); A(par, rod(name + "_kr", V((0, 0, z0 + h * .60 + .14)), V((0, 0, z0 + h)), .012, IRONP, c="noline"), .004)
    return [bulb(f"{name}_b{i}", (lerp(-w / 2, w / 2, i / (nb - 1)), -d / 2 - .045, z0 + h + .005), .022, par) for i in range(nb)]
class Cart:
    """popcorn cart, front to -y, pushed from its left end (-x) by the handle at .hand; roll(x) moves it along x and turns the wheels"""
    def __init__(s, name="ct"):
        s.root = _em(name); s.b = _em(name + "_b"); s.b.parent = s.root; e = s.b; A(e, box(name + "_bd", .92, .50, .27, (0, 0, .56), RED, .03), .010)
        A(e, box(name + "_sk", .96, .54, .035, (0, 0, .425), GLD, .01), .006); picture(name + "_sg", tex("pc_cartsign", (900, 190), lambda d, S: (d.rectangle((0, 0, *S), fill="#fff3cf"), word(d, S, "POPCORN", "#c8242c", .80, .08))), .78, .165, (0, -.256, .565), e)
        A(e, box(name + "_se", .82, .012, .20, (0, -.250, .565), GLD, .006), .004); s.bulbs = showcase(name + "_c", e, .84, .44, .73, .52, 8); stripe_roof(name + "_rf", .56, .26, e, .62, z=1.36); k = T.ell(name + "_kn", (.035,) * 3, (0, 0, 1.64), GLD, c="noline", seg=16, rings=10); A(e, k, .006)
        s.wh = []
        for x in (-.27, .27):
            for y in (-1, 1):
                w = _em(f"{name}_w{x}{y}"); w.parent = s.root; w.location = (x, y * .285, .245); s.wh.append(w); A(w, torus(f"{name}_t{x}{y}", .220, .023, (0, 0, 0), (math.pi / 2, 0, 0), GLD, c="noline", seg=36, rs=8), .006); A(w, _cyl(f"{name}_h{x}{y}", .045, .07, (0, 0, 0), RED, (math.pi / 2, 0, 0)), .005)
                for i in range(8): a = math.tau * i / 8; A(w, rod(f"{name}_s{x}{y}{i}", V((.03 * math.cos(a), 0, .03 * math.sin(a))), V((.21 * math.cos(a), 0, .21 * math.sin(a))), .011, GLD, c="noline"), .004)
        for y in (-1, 1): A(e, rod(f"{name}_hd{y}", V((-.44, y * .17, .62)), V((-.70, y * .17, .82)), .017, GLD, c="noline"), .006)
        A(e, rod(name + "_hb", V((-.70, -.21, .82)), V((-.70, .21, .82)), .021, IRONP, c="noline"), .006); s.x0 = 0
    def roll(s, x, y, tilt=0, sq=1, z=0): s.root.location = (x, y, z); s.b.rotation_euler = (0, tilt, 0); s.b.scale = (sq ** -.5, sq ** -.5, sq); [setattr(w, "rotation_euler", (0, x / .245, 0)) for w in s.wh]
    def grip(s, side): return V((s.root.location.x - .71, s.root.location.y + side * .12, .835 + s.root.location.z))
    def mouth(s): return V((s.root.location.x, s.root.location.y, s.root.location.z + 1.05))
class Machine:
    """the cinema's own big popcorn machine on a blue counter; root on the floor"""
    def __init__(s, name="mc"):
        s.root = _em(name); e = s.root; A(e, box(name + "_ct", 1.16, .56, .74, (0, 0, .41), BLU, .03), .011); A(e, box(name + "_ft", 1.10, .50, .06, (0, 0, .03), IRONP, .01), .007); A(e, box(name + "_tp", 1.24, .64, .05, (0, 0, .80), GLD, .015), .008)
        A(e, box(name + "_se", .98, .012, .30, (0, -.282, .46), GLD, .008), .005); picture(name + "_sg", tex("pc_machsign", (900, 250), lambda d, S: (d.rectangle((0, 0, *S), fill="#fff3cf"), word(d, S, "POPCORN", "#c8242c", .60, .04))), .94, .26, (0, -.290, .46), e)
        s.bulbs = showcase(name + "_c", e, 1.02, .48, .86, .66, 11); stripe_roof(name + "_rf", .68, .30, e, .62, 20, z=1.65); st = star(name + "_st", "#ffd21f"); st.scale = (.13,) * 3; st.location = (0, -.02, 2.02); A(e, st, .10)
def popbag(name, k=1.0):
    """paper bag of popcorn, root at its bottom, .24 high; k = scale"""
    e = _em(name); b = bucket(name + "b", .055, .078, .16, 24, .006, 8); b.parent = e; m = mound(name + "m", .072, .045, .026, 9, .005); m.parent = e; m.location = (0, 0, .150); e.scale = (k,) * 3; return e
class Fly:
    """loose kernels: burst() throws them up from a point; call reset() first every frame"""
    def __init__(s, name, n=14, k=.036, ol=.006): s.o = [kernels(f"{name}{i}", [((0, 0, 0), k, 50 + i * 3 + len(name))], ol) for i in range(n)]
    def reset(s): [setattr(o, "scale", (0, 0, 0)) for o in s.o]
    def burst(s, f, t0, org, ids=None, v=.022, vz=.075, g=.006, floor=None, life=60, seed=0, bias=(0, 0)):
        for i in ids or range(len(s.o)):
            t = f - t0
            if t <= 0 or t > life: continue
            r = random.Random(i * 7 + seed); a = i * 2.4 + seed; h = vz * r.uniform(.65, 1.2); q = v * r.uniform(.4, 1.1); vx, vy = q * math.cos(a) + bias[0], q * .6 * math.sin(a) + bias[1]; z = org[2] + h * t - g * t * t / 2; tt = t
            if floor is not None and z < floor: tt = (h + math.sqrt(max(0, h * h + 2 * g * (org[2] - floor)))) / g; z = floor
            o = s.o[i]; o.location = V((org[0] + vx * tt, org[1] + vy * tt, z)); o.rotation_euler = (tt * .3 + i, tt * .22, i); o.scale = (min(1, t / 2) * (1 - ss((t - life + 6) / 6)),) * 3
# ---------------- cast (same clothes in every scene)
def owner(name="ow", seed=4): a = Act(Char(name, shirt="#3b3f7a", hair="#3a2a24", hair_style="none", moustache=True), seed); top_hat(a.ch, "#3b2f52", "#ffc23a"); tie(a.ch, "#e2332f", bow=True); return a
def seller(name="sl", seed=9): a = Act(Char(name, shirt="#2fa39a", hair="#8a4a2a", hair_style="none"), seed); peak_cap(a.ch, "#e2332f", "#fff3cf", "#8f1f2c", brass=False); apron(a.ch, "#fffaf0"); return a
def lady(name="ld", seed=6, shirt="#e2466a", hat="#8e5bd0"): a = Act(Char(name, shirt=shirt, hair="#d9843a", hair_style="none"), seed); felt_hat(a.ch, hat, "#ffd23f", feather="#ffd23f"); return a
def guest(name="gu", seed=8, shirt="#4fb05a", hair="#5a3a26"): return Act(Char(name, shirt=shirt, hair=hair), seed)
def walk(a, f, x, y, yaw, d, m=1.0, st=.33, **k):
    """one frame of a walk: d = way gone so far, m = 0 standing .. 1 walking; feet stay planted"""
    a.at(x, y, yaw); ph = d / (2 * st); lg = [tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(ph, st, .085), ((.085, 0, 0), (-.085, 0, 0)))]; s = .11 * math.sin(ph * math.tau) * m
    k.setdefault("armL", (.175, s, .53)); k.setdefault("armR", (-.175, -s, .53)); a.pose(f, legs=lg, bob=.016 * abs(math.sin(ph * math.tau)) * m, lean=k.pop("lean", .05 * m), **k)
def note(name, col):
    """music note standing upright"""
    e = _em(name); m = T.flat("nt" + col[1:], col); h = T.ell(name + "h", (.055, .022, .040), (0, 0, 0), m, c="noline", seg=20, rings=12); h.rotation_euler = (0, -.35, 0); A(e, h, .010); A(e, box(name + "s", .016, .02, .22, (.045, 0, .115), m), .008); b = box(name + "f", .085, .02, .035, (.082, 0, .205), m); b.rotation_euler = (0, .5, 0); A(e, b, .008); return e
def show(o, k=1.0): o.scale = (max(k, 0),) * 3
