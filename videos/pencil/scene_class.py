# "Why are pencils yellow?" - classroom. Part A = the opening (cross-eyed at a yellow pencil), part B = the ending (it is only paint: deadpan).
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull
from char3d import FACES
from PIL import Image, ImageDraw

# ================================================================ timing: everything hangs on these numbers
A0, A1 = 0, 49                      # part A (on screen 0-44)
B0, B1 = 1118, 1250                 # part B (on screen 1122-1250)
A_YELLOW = 38                       # "yellow" in the question
B_BETTER = 1183                     # "better": the smile dies
B_ITS = 1199                        # "It's yellow": slow turn to camera
B_TAP = 1229                        # "think": first tap on the temple
B_SNAP = 1235                       # second tap, on "is": the point snaps off

# ================================================================ extra faces, same pen as the others
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
def _cross(im, d, b, lk):
    """big round eyes, both pupils pulled in and down to the nose; small worried o"""
    for s in (-1, 1):
        x, y = s * 0.27 + 0.02, -0.04
        if b: F.eye_closed(d, x, y); continue
        F.ell(d, x, y, 0.225, 0.235, fill=F.WHITE, outline=F.INK, width=0.05); F.ell(d, x - s * 0.105, y + 0.075, 0.075, 0.085); F.ell(d, x - s * 0.125, y + 0.045, 0.022, 0.025, fill=F.WHITE)
        F.brow(d, x, -0.40, s, -0.05 if s > 0 else 0.03, -0.03 if s > 0 else 0.0, 0.07 if s > 0 else 0.02)
    F.ell(d, 0.23, 0.43, 0.10, 0.085, fill=F.INK); F.ell(d, 0.23, 0.437, 0.062, 0.05, fill=F.MOUTH)
def _adore(im, d, b, lk):
    """shiny eyes, pink cheeks, open smile"""
    sx = 0.09 * lk + 0.02
    for s in (-1, 1):
        x, y = s * 0.26 + sx, 0.0
        F.ell(d, x + s * 0.13, 0.24, 0.10, 0.055, fill=(255, 158, 160, 255))
        if b: F.eye_happy(d, x, y)
        else: F.ell(d, x, y, 0.145, 0.185); F.ell(d, x - 0.05, y - 0.07, 0.058, 0.066, fill=F.WHITE); F.ell(d, x + 0.05, y + 0.075, 0.032, 0.036, fill=F.WHITE)
        F.brow(d, x, -0.36, s, -0.05, 0.0, 0.05)
    F.open_mouth(im, 0.11 * lk + 0.03, 0.30, 0.17, 0.17)
def _blank(im, d, b, lk):
    """the penny drops: round eyes, dot pupils straight at you, tiny flat mouth"""
    sx = 0.09 * lk + 0.02
    for s in (-1, 1):
        x, y = s * 0.26 + sx, -0.02
        if b: F.eye_closed(d, x, y); continue
        F.ell(d, x, y, 0.19, 0.20, fill=F.WHITE, outline=F.INK, width=0.05); F.ell(d, x + 0.05 * lk, y, 0.055, 0.06); F.brow(d, x, -0.36, s, 0, 0, 0.01)
    F.stroke(d, [(0.11 * lk - 0.05, 0.40), (0.11 * lk + 0.11, 0.40)], F.MW, taper=0.3)
def _dead(im, d, b, lk):
    """half-shut lids, face straight ahead, only the pupils slide (look)"""
    for s in (-1, 1):
        x, y = s * 0.26 + 0.02, 0.01
        if b: F.eye_closed(d, x, y); continue
        F.eye_lidded(im, x, y, s, 1.75 * lk, heavy=0.42); F.brow(d, x, -0.30, s, 0.0, 0.0, 0.0)
    F.stroke(d, [(-0.12, 0.40), (0.18, 0.40)], F.MW, taper=0.25)
for n_, g_ in (("cross", _cross), ("adore", _adore), ("blank", _blank), ("dead", _dead)): _face(n_, g_)

# ================================================================ set (kid faces -y, camera looks toward +y; the room's back wall is behind the kid)
XL, XR, YB, HC = -2.45, 2.35, 3.7, 3.15
ROW = ((-1.70, 2.85), (-0.80, 2.85), (0.10, 2.85), (0.93, 2.85))   # classmates
DT = 0.50                           # desk top height
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
def _chalk(im, d, k):
    W_, H_ = im.size; r = random.Random(5); d.rectangle((0, 0, W_, H_), fill="#24664f")
    for _ in range(60):                                                             # wiped chalk clouds
        x, y = r.uniform(0, W_), r.uniform(0, H_); w = r.uniform(80, 420); a = r.randint(2, 7); d.line((x, y, x + w, y - w * 0.18), fill=(36 + a, 102 + a, 79 + a), width=int(r.uniform(20, 60)))
    def L(pts, col="#f6f3e6", w=9):
        pts = [(x * k, y * k) for x, y in pts]
        d.line(pts, fill=col, width=w * k, joint="curve")
        for x, y in (pts[0], pts[-1]): d.ellipse((x - w * k / 2, y - w * k / 2, x + w * k / 2, y + w * k / 2), fill=col)
        for a, b in zip(pts, pts[1:]):                                              # crumbly chalk
            for _ in range(int(math.dist(a, b) / 9)): t = r.random(); x = a[0] + (b[0] - a[0]) * t + r.uniform(-w, w) * k / 2; y = a[1] + (b[1] - a[1]) * t + r.uniform(-w, w) * k / 2; d.ellipse((x - 2, y - 2, x + 2, y + 2), fill="#24664f")
    C = lambda x, y, r_, a=0, b=360, ry=None: [(x + r_ * math.cos(D2(q)), y + (ry or r_) * math.sin(D2(q))) for q in np.linspace(a, b, 40)]
    pk, bl, wh, gr, orr = "#ff9ec0", "#8fd0ff", "#f6f3e6", "#a8e88a", "#ffb26b"
    L(C(170, 150, 62), orr)                                                         # sun
    for q in range(10): a = q * math.pi / 5; L([(170 + 84 * math.cos(a), 150 + 84 * math.sin(a)), (170 + 122 * math.cos(a), 150 + 122 * math.sin(a))], orr)
    L([(90, 640), (90, 440), (330, 440), (330, 640), (90, 640)]); L([(60, 450), (210, 310), (360, 450)], pk); L([(180, 640), (180, 540), (245, 540), (245, 640)], bl)   # house
    L([(120, 480), (165, 480), (165, 525), (120, 525), (120, 480)], bl); L([(270, 480), (310, 480), (310, 525), (270, 525), (270, 480)], bl)
    for i, c in enumerate((pk, orr, gr, bl)): L(C(690, 420, 250 - 27 * i, 180, 360), c, 11)                                                                       # rainbow
    for x in (440, 912): L(C(x - 20, 440, 36, 90, 270) + C(x + 5, 405, 36, 180, 350) + C(x + 45, 440, 36, 270, 450)); L([(x - 20, 476), (x + 45, 476)])
    L([(1180, 150), (1240, 60), (1300, 150), (1300, 330), (1180, 330), (1180, 150)]); L(C(1240, 190, 30), bl); L([(1180, 260), (1130, 350), (1180, 330)], pk); L([(1300, 260), (1350, 350), (1300, 330)], pk)   # rocket
    for q in (-28, 0, 28): L([(1240 + q, 355), (1240 + q * 1.3, 420 - abs(q))], orr)
    L(C(1200, 620, 90, 0, 360, 60)); L(C(1300, 555, 48)); L([(1262, 525), (1262, 480), (1290, 508)]); L([(1312, 508), (1342, 480), (1342, 530)]); L([(1112, 610), (1070, 560), (1085, 510)])           # cat
    for x in (1283, 1317): L(C(x, 550, 3), wh, 8)
    for x in (560, 700, 840): L([(x, 680), (x, 590)], gr); L(C(x, 560, 13), orr); [L(C(x + 30 * math.cos(q * 1.257), 560 + 30 * math.sin(q * 1.257), 15), pk, 7) for q in range(5)]
def _map(im, d, k):
    d.rectangle((0, 0, *im.size), fill="#7cc7ea"); r = random.Random(3)
    for i, (x, y, w, h, c) in enumerate(((120, 90, 110, 80, "#8fce6a"), (170, 230, 60, 90, "#e9a45c"), (330, 90, 80, 60, "#e77f73"), (340, 200, 75, 95, "#8fce6a"), (470, 110, 130, 80, "#c78fd6"), (540, 260, 60, 42, "#e9a45c"))):
        d.polygon([((x + w * math.cos(q / 14 * math.tau) * r.uniform(.72, 1.1)) * k, (y + h * math.sin(q / 14 * math.tau) * r.uniform(.72, 1.1)) * k) for q in range(14)], fill=c, outline="#3a3a5a", width=4 * k)
def _art(i):
    def fn(im, d, k):
        S = im.size[0]; bg = ("#fff6e4", "#dff1ff", "#ffe3e0", "#e6f7da")[i % 4]; d.rectangle((0, 0, *im.size), fill=bg); u = S / 100; r = random.Random(i)
        if i % 4 == 0: d.ellipse((28 * u, 40 * u, 72 * u, 84 * u), fill="#e8584a"); d.line((50 * u, 42 * u, 56 * u, 24 * u), fill="#5a3a26", width=int(4 * u)); d.ellipse((56 * u, 20 * u, 76 * u, 32 * u), fill="#5fae4a")
        elif i % 4 == 1: d.polygon([(20 * u, 78 * u), (80 * u, 78 * u), (68 * u, 94 * u), (32 * u, 94 * u)], fill="#b8623a"); d.polygon([(50 * u, 20 * u), (50 * u, 72 * u), (82 * u, 72 * u)], fill="#e8584a"); d.polygon([(46 * u, 30 * u), (46 * u, 72 * u), (24 * u, 72 * u)], fill="#4f8fd8")
        elif i % 4 == 2: d.ellipse((20 * u, 50 * u, 74 * u, 84 * u), fill="#7a5fc0"); d.polygon([(70 * u, 66 * u), (94 * u, 50 * u), (94 * u, 84 * u)], fill="#7a5fc0"); d.ellipse((30 * u, 60 * u, 37 * u, 67 * u), fill="white")
        else: d.rectangle((46 * u, 56 * u, 54 * u, 94 * u), fill="#7a4a2c"); d.ellipse((22 * u, 18 * u, 78 * u, 66 * u), fill="#4fa04a")
    return fn
WALL = T.toon("cl_wall", "#3fb2d2"); PANEL = T.toon("cl_pan", "#ffffff", tex=P.planks("cl_pan", "#f1ede2", "#b9b3a6", 8, knots=False, nails=False, grain=0.3, size=512))
FLOOR = T.toon("cl_fl", "#ffffff", tex=P.planks("cl_fl", "#c98457", "#6b3d26", 6, joints=True, size=1024)); DESK = T.toon("cl_dk", "#ffffff", tex=P.planks("cl_dk", "#d08a55", "#7a4526", 3, vertical=False, size=512, nails=False)); STEEL_ = T.toon("cl_st", "#5b6b86", gloss=0.4)
def desk(name, x, y, w=1.12, d=0.52, c=W):
    t = T.box(f"{name}_t", (w, d, 0.045), (x, y, DT - 0.0225), DESK, c=c); T.uv_box(t, 0.8)
    b = MB(); b.box((w - 0.10, d - 0.06, 0.10), (x, y + 0.01, DT - 0.095)); b.obj(f"{name}_b", tc("#3f8fc4"), c)
    for sx in (-1, 1):
        X = x + sx * (w / 2 - 0.07); T.box(f"{name}_f{sx}", (0.045, d + 0.02, 0.04), (X, y, 0.02), STEEL_, c=c)
        for sy in (-1, 1): rod(f"{name}_l{sx}{sy}", (X, y + sy * (d / 2 - 0.09), DT - 0.14), (X, y + sy * (d / 2 - 0.05), 0.03), 0.018, STEEL_, c=c)
def chair(name, x, y, col, c=W):
    T.box(f"{name}_s", (0.36, 0.34, 0.03), (x, y, 0.325), tc(col), c=c); T.box(f"{name}_b", (0.36, 0.03, 0.17), (x, y + 0.20, 0.60), tc(col), c=c)
    for s in (-1, 1): rod(f"{name}_p{s}", (x + s * 0.15, y + 0.17, 0.0), (x + s * 0.15, y + 0.21, 0.66), 0.014, STEEL_, c=c); rod(f"{name}_q{s}", (x + s * 0.15, y - 0.14, 0.0), (x + s * 0.15, y - 0.12, 0.32), 0.014, STEEL_, c=c)
def books(name, x, y, z, n, seed, c=W):
    r = random.Random(seed); cols = ("#e2574a", "#3f7fc4", "#4fa86a", "#8a5fb8", "#f08a3c", "#f4ead6", "#2f9f9a")
    by = {}
    for i in range(n):
        w = r.uniform(0.035, 0.06); h = r.uniform(0.17, 0.25); k = cols[r.randrange(7)]; m = by.setdefault(k, MB()); m.box((w - 0.004, 0.16, h), (x + w / 2, y, z + h / 2)); x += w
    for k, m in by.items(): m.obj(f"{name}{k[1:]}", tc(k), c)
def globe(x, y, z):
    im = tex("cl_globe", (700, 380), _map); T.cyl("gl_b", 0.10, 0.03, (x, y, z + 0.015), tc("#a8553a"), seg=20, r2=0.07); rod("gl_p", (x, y, z), (x, y, z + 0.09), 0.012, M["dark"])
    g = T.ell("gl_s", (0.15, 0.15, 0.15), (x, y, z + 0.24), T.toon("cl_gl", "#ffffff", tex=im, gloss=0.4), seg=28, rings=16); me = g.data; me.uv_layers.new(); u = me.uv_layers.active.data
    for p in me.polygons:
        us = [((math.atan2(me.vertices[me.loops[i].vertex_index].co.y, me.vertices[me.loops[i].vertex_index].co.x) / math.tau) % 1, me.vertices[me.loops[i].vertex_index].co.z / 0.3 + 0.5) for i in p.loop_indices]; w = max(a for a, _ in us) - min(a for a, _ in us) > .5
        for i, (a, b) in zip(p.loop_indices, us): u[i].uv = (a + 1 if w and a < .5 else a, b)
    g.rotation_euler = (0.35, 0, 2.2); a = torus("gl_a", 0.172, 0.009, (x, y, z + 0.24), (D2(90), 0, 0), tc("#d8a04a"))
def plant(name, x, y, z, k=1.0, c=W):
    T.cyl(f"{name}_p", 0.075 * k, 0.13 * k, (x, y, z + 0.065 * k), M["pot"], c=c, seg=18, r2=0.095 * k); blob(f"{name}_l", (0.15 * k, 0.15 * k, 0.17 * k), (x, y, z + 0.26 * k), tc("#4fa84a"), c, 7); blob(f"{name}_m", (0.10 * k, 0.10 * k, 0.12 * k), (x + 0.09 * k, y - 0.05 * k, z + 0.20 * k), tc("#6cc054"), c, 8)
def pic(name, w, h, loc, path, frame="#f4ead6", rot=0.0, axis="y"):
    s = (w, 0.02, h) if axis == "y" else (0.02, w, h); e = (0, rot, 0) if axis == "y" else (rot, 0, 0)
    o = T.box(name, s, loc, T.toon("m_" + name, "#ffffff", tex=path), rot=e); uvplane(o); return o
def room():
    f = T.box("floor", (6, 10, 0.1), ((XL + XR) / 2, 0.2, -0.05), FLOOR); T.uv_box(f, 1.6); f.visible_shadow = False
    w = T.box("bwall", (XR - XL + 0.4, 0.15, HC), ((XL + XR) / 2, YB + 0.075, HC / 2), WALL); T.uv_box(w, 2.0)
    p = T.box("bpan", (XR - XL, 0.03, 0.78), ((XL + XR) / 2, YB - 0.015, 0.39), PANEL); T.uv_box(p, 1.2); T.box("brail", (XR - XL, 0.06, 0.07), ((XL + XR) / 2, YB - 0.03, 0.80), tc("#f08a3c"))
    # right wall: closed, with a door and coat hooks; left wall: big windows on the schoolyard. neither blocks the sun
    o = T.box("rwall", (0.15, 9, HC), (XR + 0.075, YB - 4.5, HC / 2), WALL); T.uv_box(o, 2.0); o.visible_shadow = False
    o = T.box("rpan", (0.03, 9, 0.78), (XR - 0.015, YB - 4.5, 0.39), PANEL); T.uv_box(o, 1.2); T.box("rrail", (0.06, 9, 0.07), (XR - 0.03, YB - 4.5, 0.80), tc("#f08a3c")).visible_shadow = False
    lw, fr = MB(), MB(); ws = ((2.95, 1.15), (1.35, 1.35), (-0.45, 1.35)); z0, z1 = 0.95, 2.55
    lw.box((0.15, 9, z0), (XL - 0.075, YB - 4.5, z0 / 2)); lw.box((0.15, 9, HC - z1), (XL - 0.075, YB - 4.5, (HC + z1) / 2)); edges = [YB]
    for yc, ww in ws:
        lw.box((0.15, edges[-1] - (yc + ww / 2), z1 - z0), (XL - 0.075, (edges[-1] + yc + ww / 2) / 2, (z0 + z1) / 2)); edges.append(yc - ww / 2)
        for yy in (yc - ww / 2, yc, yc + ww / 2): fr.box((0.10, 0.06, z1 - z0), (XL - 0.03, yy, (z0 + z1) / 2))
        for zz in (z0, (z0 + z1) / 2 + 0.25, z1): fr.box((0.10, ww + 0.06, 0.06), (XL - 0.03, yc, zz))
        fr.box((0.28, ww + 0.2, 0.05), (XL + 0.08, yc, z0 - 0.03))
    lw.box((0.15, 4, z1 - z0), (XL - 0.075, edges[-1] - 2, (z0 + z1) / 2)); o = lw.obj("lwall", WALL, W, 2.0); o.visible_shadow = False; fr.obj("lfr", M["trim"], W).visible_shadow = False
    o = T.box("lpan", (0.03, 9, 0.78), (XL + 0.015, YB - 4.5, 0.39), PANEL); T.uv_box(o, 1.2); o.visible_shadow = False
    o = T.box("ceil", (XR - XL + 0.4, 9, 0.1), ((XL + XR) / 2, YB - 4.5, HC + 0.05), tc("#fbf3e2")); o.visible_shadow = False
    for i, y in enumerate((3.0, 1.4, -0.2)): o = T.box(f"beam{i}", (XR - XL, 0.16, 0.14), ((XL + XR) / 2, y, HC - 0.07), tc("#f1dfbf")); o.visible_shadow = False
    for i, (x, y) in enumerate(((-1.15, 2.2), (0.95, 2.2), (-1.15, 0.6), (0.95, 0.6))):
        rod(f"lc{i}", (x, y, HC), (x, y, HC - 0.30), 0.012, M["dark"]); T.cyl(f"ls{i}", 0.24, 0.15, (x, y, HC - 0.36), tc("#e2574a"), seg=24, r2=0.07); T.ell(f"lg{i}", (0.10, 0.10, 0.08), (x, y, HC - 0.44), M["lampg"], seg=16, rings=10)
        for n_ in (f"ls{i}", f"lc{i}", f"lg{i}"): bpy.data.objects[n_].visible_shadow = False
    # chalkboard with drawings
    cx, cz, bw, bh = -0.72, 1.72, 2.55, 1.30; b = T.box("cboard", (bw, 0.03, bh), (cx, YB - 0.03, cz), T.toon("cl_cb", "#ffffff", tex=tex("cl_chalk", (1400, 720), _chalk), ao=False)); uvplane(b); fr = MB()
    for s in (-1, 1): fr.box((bw + 0.16, 0.07, 0.08), (cx, YB - 0.04, cz + s * (bh / 2 + 0.04))); fr.box((0.08, 0.07, bh), (cx + s * (bw / 2 + 0.04), YB - 0.04, cz))
    fr.box((bw, 0.16, 0.03), (cx, YB - 0.08, cz - bh / 2 - 0.05)); fr.obj("cb_fr", OAK, W, 0.8)
    for i, c in enumerate(("#ffffff", "#ff9ec0", "#8fd0ff", "#ffffff")): T.cyl(f"chk{i}", 0.014, 0.10, (cx - 0.5 + 0.22 * i, YB - 0.12, cz - bh / 2 - 0.02), tc(c), seg=10, rot=(0, D2(90), 0.2 * i))
    T.box("wiper", (0.20, 0.08, 0.06), (cx + 0.75, YB - 0.10, cz - bh / 2 - 0.005), tc("#8a5fb8"))
    for i in range(11):                                                             # bunting over the board
        u = i / 10; x = XL + 0.25 + 4.3 * u; z = HC - 0.27 - 0.16 * math.sin(math.pi * u * 2 % math.pi); m = MB(); m.tri([(x - 0.13, z), (x + 0.13, z), (x, z - 0.25)], YB - 0.05, YB - 0.03); m.obj(f"bun{i}", tc(("#e2574a", "#f4ead6", "#8a5fb8", "#f08a3c", "#4fa86a")[i % 5]), W)
    # low shelf with books, globe, plant; kids' pictures above it
    sx0, sx1 = 0.80, 2.28; sh = MB(); D_ = 0.34; ym = YB - 0.04 - D_ / 2
    for z in (0.05, 0.43, 0.80, 1.17): sh.box((sx1 - sx0, D_, 0.035), ((sx0 + sx1) / 2, ym, z))
    for x in (sx0, (sx0 + sx1) / 2, sx1): sh.box((0.04, D_, 1.17), (x, ym, 0.585))
    sh.obj("shelf", OAK, W, 0.8); T.box("sh_bk", (sx1 - sx0, 0.02, 1.14), ((sx0 + sx1) / 2, YB - 0.045, 0.60), tc("#8f5a3a"))
    for i, z in enumerate((0.07, 0.45, 0.82)): books(f"bkA{i}", sx0 + 0.05, ym - 0.05, z, 9 + i % 2, 20 + i); books(f"bkB{i}", (sx0 + sx1) / 2 + 0.05, ym - 0.05, z, 7 if i == 1 else 11, 30 + i)
    globe(1.12, ym, 1.19); plant("pl0", 1.60, ym, 1.19, 1.1); T.box("bx", (0.34, 0.24, 0.17), (2.02, ym, 1.275), tc("#8a5fb8")); T.box("bxl", (0.36, 0.26, 0.05), (2.02, ym, 1.385), tc("#f4ead6"))
    for i, (x, z) in enumerate(((0.98, 1.90), (1.42, 2.02), (1.88, 1.90), (1.20, 2.38), (1.68, 2.44))): pic(f"art{i}", 0.34, 0.34, (x, YB - 0.012, z), tex(f"cl_art{i}", (256, 256), _art(i)), rot=0.05 * (-1) ** i); T.ell(f"pin{i}", (0.02, 0.02, 0.02), (x, YB - 0.03, z + 0.14), M["red"], seg=10, rings=6)
    # right wall: map, hooks with bags
    pic("wmap", 1.35, 0.80, (XR - 0.012, 1.75, 1.75), tex("cl_map", (700, 380), _map), axis="x"); T.box("maprod", (0.04, 1.45, 0.04), (XR - 0.03, 1.75, 2.17), OAK); T.box("maprod2", (0.04, 1.45, 0.04), (XR - 0.03, 1.75, 1.33), OAK)
    T.box("hooks", (0.04, 1.3, 0.09), (XR - 0.02, 0.2, 1.25), OAK)
    for i, c in enumerate(("#e2574a", "#4fa86a", "#8a5fb8")): blob(f"bag{i}", (0.11, 0.16, 0.20), (XR - 0.13, 0.6 - 0.42 * i, 1.0), tc(c), W, 3); rod(f"bagh{i}", (XR - 0.04, 0.6 - 0.42 * i, 1.25), (XR - 0.10, 0.6 - 0.42 * i, 1.16), 0.014, M["dark"])
    for i, yc in enumerate((2.95, 1.35)): plant(f"plw{i}", XL + 0.12, yc + 0.25, z0, 0.9)
    # outside: lawn, trees, a climbing frame, hills, clouds
    T.box("lawn", (120, 160, 0.1), (-63, 40, -0.35), tc("#7cbf4e"), c=FAR)
    for i, (x, y, h, r) in enumerate(((-7.5, 7.5, 1.9, 1.2), (-10, 12, 2.4, 1.6), (-6.5, 12.5, 1.6, 1.1), (-9.5, 3.5, 2.0, 1.3), (-15, 18, 3.0, 2.0))): tree(f"tr{i}", x, y, h, c=FAR, r=r, seed=i, low=True)
    for i, a in enumerate(((-60, 70, 26, 5), (-90, 60, 30, 7), (-40, 90, 34, 6), (-70, 30, 24, 4))): cloud(f"cl{i}", *a, 300 + i)
    for i, (x, y, rx, rz, c) in enumerate(((-80, 90, 50, 12, "#8fc47a"), (-110, 50, 60, 15, "#8fb4c8"))): T.ell(f"hill{i}", (rx, rx, rz), (x, y, -3), tc(c, (0.75, 0.75, 0.88)), c=FAR)
    # classmates' desks
    for i, (x, y) in enumerate(ROW): desk(f"dk{i}", x, y - 0.46, 0.80, 0.44); chair(f"ch{i}", x, y + 0.06, ("#f08a3c", "#e2574a", "#4fa86a", "#8a5fb8")[i]); T.box(f"pp{i}", (0.24, 0.17, 0.006), (x - 0.03, y - 0.42, DT + 0.004), tc("#ffffff"), rot=(0, 0, 0.1))
def jar(name, x, y, green=False):
    """tin of pencils, points up"""
    z = DT; prof = [(0, 0.0), (0.075, 0.0), (0.082, 0.012), (0.082, 0.185), (0.088, 0.19), (0.088, 0.20), (0.074, 0.20), (0.074, 0.05), (0, 0.05)]
    j = lathe(f"{name}_c", prof, T.toon("cl_tin", "#2f6fd0", gloss=0.5), W, 28); j.location = (x, y, z)
    s = lathe(f"{name}_s", [(0.0825, 0.06), (0.0855, 0.065), (0.0855, 0.135), (0.0825, 0.14)], tc("#f4ead6"), W, 28); s.location = (x, y, z)
    n = 8; R_ = random.Random(4); out = []
    for i in range(n):
        a = i / n * math.tau + 0.35; q = 0.042 if i else 0.0; g = green and i == GREEN_I; L = 0.36 + 0.02 * R_.uniform(-1, 1); base = V((x + 0.030 * math.cos(a + 2.6), y + 0.030 * math.sin(a + 2.6), z + 0.058)); top = V((x + 0.054 * math.cos(a), y + 0.054 * math.sin(a), z + 0.20)); d = (top - base).normalized()
        p = pencil(f"{name}{i}", "#43a83c" if g else "#ffc928", L=L, r=0.0175, end="eraser", ol=0.0045); hold(p, base + d * L / 2, d, (x, -9, 1)); out.append(p)
        if g: p = pencil(f"{name}y", "#ffc928", L=L, r=0.0175, end="eraser", ol=0.0045); hold(p, base + d * L / 2, d, (x, -9, 1)); out.append(p)
    return out
GREEN_I = 5
sun.rotation_euler = V((0.50, 0.74, -0.62)).to_track_quat("-Z", "Y").to_euler()
room()
KY = -0.47                                                                          # kid's desk centre
desk("kd", 0.0, KY - 0.04, 1.30, 0.60); chair("kc", 0.0, 0.05, "#3f8fc4")
JX, JY = 0.35, KY - 0.14; JP = jar("jr", JX, JY, True); JAR = grp_root("jar_root", 0, 0, W, 0)
for o in JP + [bpy.data.objects["jr_c"], bpy.data.objects["jr_s"]]: o.parent = JAR
nb = T.box("note", (0.30, 0.22, 0.012), (-0.10, KY - 0.10, DT + 0.007), tc("#ffffff"), rot=(0, 0, 0.12)); T.box("noteb", (0.32, 0.24, 0.010), (-0.10, KY - 0.10, DT + 0.002), tc("#e2574a"), rot=(0, 0, 0.12))
T.box("rub", (0.09, 0.045, 0.032), (0.13, KY - 0.27, DT + 0.017), tc("#ff8fa6"), rot=(0, 0, -0.5)); T.box("rubs", (0.05, 0.047, 0.034), (0.115, KY - 0.262, DT + 0.017), tc("#3f7fc4"), rot=(0, 0, -0.5))
T.ell("apl", (0.062, 0.062, 0.056), (-0.42, KY + 0.09, DT + 0.054), T.toon("cl_ap", "#e0342e", gloss=0.5), seg=24, rings=14); rod("apl_s", (-0.42, KY + 0.09, DT + 0.10), (-0.408, KY + 0.09, DT + 0.14), 0.006, M["dark"]); blob("apl_l", (0.032, 0.014, 0.010), (-0.385, KY + 0.09, DT + 0.128), LEAF[0], W, 2)
APL = grp_root("apl_root", 0, 0, W, 0)
for n_ in ("apl", "apl_s", "apl_l"): bpy.data.objects[n_].parent = APL
finish_uv()

# ================================================================ cast and moving props
SZ = -0.20                                                                          # seated: hips on the chair
k_ = kid(); PL, PR = 0.53, 0.035; KP = pencil("kp", "#ffc928", L=PL, r=PR, end="eraser", ol=0.0085)
SN = {}; TIP = [bpy.data.objects["kp_tip"]]; TT = PR * 5.0                                    # the point: 30 % of the sharpened cone
ftip = _em("ftip"); o_ = lathe("ftip_m", [(0, -0.026), (PR * 0.30, -0.022), (PR * 0.03, 0.023)], LEAD, "noline", 12); o_.parent = ftip; _hull(o_, 0.007, taper=0.0)       # the same point, loose
stub = lathe("stub", [(PR * 0.30, 0), (PR * 0.13, 0.007), (0, 0.001)], soft("stubm", "#5a4a4a", shade=(0.5, 0.5, 0.7)), "noline", 7); stub.parent = KP; stub.rotation_euler = (-math.pi / 2, 0, 0); stub.location = (0, PL / 2 - TT * 0.30, 0)
Q = qmark(); Q.data.materials[0] = soft("qm2", "#ffd021", shade=(0.96, 0.66, 0.40), lo=0.0, hi=0.9); _hull(Q, 0.020, taper=0.0); stars = [star(f"st{i}", "#ffe04a") for i in range(6)]; tick = [star(f"tk{i}", "#ffffff") for i in range(3)]
for o in stars + tick + [Q]: o.visible_shadow = False
mates = [Act(Char("ma", shirt="#8a5fb8", hair="#d88a3c"), 11), Act(Char("mb", shirt="#f08a3c", hair="#6a3a2a"), 31), Act(Char("mc", shirt="#3fa06a", hair="#2a2430"), 23), Act(Char("md", shirt="#3f7fc4", hair="#b8562e"), 41)]
for m_, p_, w_ in zip(mates, ROW, (12, 6, -4, -10)): m_.at(*p_, w_, SZ)
MP = [pencil(f"mp{i}", "#ffc928", L=0.26, r=0.015, end="eraser", ol=0.005) for i in range(4)]
def sit(sw=0.0): return ((0.09, -0.26, 0.212), (-0.09, -0.26 - 0.03 * sw, 0.212))
def world(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def put(tip, d, g, spin=0.0, side=V((0, -1, 0))):
    """pencil with its point at `tip`, pointing along d; returns the place of a hand g metres down from the point"""
    d = V(d).normalized(); face = V(tip) + Matrix.Rotation(spin, 3, d) @ V((0, -1, 0.2)); hold(KP, V(tip) - d * PL / 2, d, face); s = side - d * side.dot(d); return V(tip) - d * g + s.normalized() * (PR + 0.010)
def show_tip(on):
    for o in TIP: o.scale = (1,) * 3 if on else (0,) * 3
    stub.scale = (0,) * 3 if on else (1,) * 3
def classmates(f):
    for i, m in enumerate(mates):
        w = f * 0.33 + i * 2; h = world(m, (-0.13 + 0.030 * math.sin(w * 0.35), -0.38 + 0.010 * math.sin(w * 1.9), DT - SZ + 0.055)); m.pose(f, ("smile", "happy", "smile", "neutral")[i], armR=h, armL=world(m, (0.17, -0.36, DT - SZ + 0.03)), legs=sit(), head_nod=0.20, head_tilt=0.05 * math.sin(f * 0.05 + i), look=0)
        d = V((0.35, 0.25, -0.9)).normalized(); hold(MP[i], h + d * (0.058 - 0.13) + V((0, 0.018, 0)), d, (m.x, -9, 2))
def solve(f, fn, **kw):
    """pose the kid first, then place the pencil relative to the posed head, then give the hands their targets"""
    k_.pose(f, **kw); a = fn(); k_.pose(f, **{**kw, **a}); 
    for s in "LR":
        w = a.get("arm" + s)
        if isinstance(w, V) and (k_.ch.hand_world(s) - w).length > 0.012: print(f"REACH {f} {s} {(k_.ch.hand_world(s) - w).length:.3f}", flush=True)
def hp(p): return k_.ch.head.matrix_world @ V(p)

# ================================================================ part A
def part_a(f):
    JAR.location = (0, 0, 0); APL.location = (0, 0, -9)
    JP[GREEN_I].scale = (0,) * 3; JP[GREEN_I + 1].scale = (1,) * 3
    show_tip(True); ftip.location = (0, 0, -9); t = f - A0; y = f - A_YELLOW
    back = ss((t - 10) / 8) * (1 - ss((y + 9) / 8))                                 # leans back to take a second look, then dives in again
    hit = bump(y, 0, 5); k_.at(0, 0, 13, SZ)
    ex = "cross" if back < 0.55 else "skeptical"
    kw = dict(expr=ex, legs=sit(), look=0, nb=ex == "cross", lean=0.05 - 0.13 * back + 0.02 * hit, head_tilt=-0.10 + 0.24 * back + 0.018 * math.sin(f * 0.25), head_nod=0.05 - 0.05 * back + 0.04 * hit, head_yaw=-0.04 + 0.10 * back)
    def fn():
        tip = hp((0.008 - 0.038 * back, -RY - 0.045 - 0.085 * back - 0.016 * math.sin(f * 0.30), -0.032 + 0.057 * back)); d = V((0.77 - 0.31 * back, 0.10, 0.61 + 0.09 * back))
        h = put(tip, d, 0.315, spin=0.5 * math.sin(t * 0.10) + 2.2 * back)
        s = 0.010 * math.sin(f * 0.55); return dict(armR=h, armL=hp((RX * 0.86, -0.135, -0.115 + s)))
    solve(f, fn, **kw)
    # the question mark: there from the first frame, still springing; jumps on "yellow"
    e = 1 + 0.13 * math.exp(-t / 5) * math.cos(t * 0.75) + 0.09 * math.exp(-max(0, y) / 5) * math.cos(max(0, y) * 0.6) * (y >= 0) + 0.05 * bump(y, 0, 4); c = head(k_)
    Q.location = (0.03 + 0.012 * math.sin(f * 0.11), -0.03, 1.315 + 0.012 * math.sin(f * 0.17)); Q.scale = (1.02 * (2 - e) ** 0.5 * 1.0, 1.0, 1.02 * e); Q.rotation_euler = (D2(-4), 0.10 * math.sin(f * 0.16 + 0.6), D2(9))
    for o in stars + tick: o.scale = (0,) * 3

# ================================================================ part B
def b_pose(f):
    t = f - B0; S0 = B_SNAP; k_.at(0, 0, -6, SZ)
    fade = ss((f - B_BETTER) / 9); turn = ss((f - B_ITS) / 18); up = ss((f - (B_TAP - 13)) / 11); jolt = math.exp(-(f - S0) / 3.0) * (f >= S0); love = 1 - fade
    if f < B_BETTER: ex, lk = "adore", -1
    elif f < B_ITS + 3: ex, lk = ("smile" if f < B_BETTER + 6 else "confused"), -1
    elif f < B_TAP - 2: ex, lk = "blank", (-1 if turn < 0.30 else 0)
    else: ex, lk = "dead", 0
    for a, b, q in GLANCE:
        if S0 + a <= f < S0 + b: lk = q
    kw = dict(expr=ex, look=lk, legs=sit(), nb=ex == "blank" or f >= B_TAP - 2, head_yaw=lerp(-0.52, 0.05, turn), head_tilt=(0.12 + 0.07 * math.sin(t * 0.13)) * love + 0.06 * jolt, head_nod=-0.06 * love + 0.05 * fade * (1 - turn), lean=-0.02 + 0.06 * fade * (1 - turn))
    def fn():
        sway = 0.02 * math.sin(t * 0.13)
        p1 = V((-0.305 + sway, -0.245, 1.155 + 0.4 * sway)); d1 = V((0.10 + sway, -0.05, 1)).normalized()
        n = hp((-RX * 1.0, -0.02, 0.05)); d2 = V((0.55, 0.02, 0.835)).normalized()          # tapping: the point comes at the temple from the side
        gap = 0.05 * (1 - ss((f - B_TAP + 5) / 5)) if f <= B_TAP else 0.055 * bump(f, S0 - 3, 3) if f < S0 else 0.035 * eo((f - S0) / 7, 3); p2 = n - d2 * (0.014 + gap);
        p, d, g = p1.lerp(p2, up), d1.slerp(d2, up), lerp(0.33, 0.26, up)
        h = put(p, d, g, spin=t * 0.05 * love)
        return dict(armR=h, armL=mix3(world(k_, (0.02, -0.150, 0.80)), world(k_, (0.17, -0.355, DT - SZ + 0.030)), fade))
    solve(f, fn, **kw)
SP = ((-0.415, 1.08), (-0.385, 1.225), (-0.44, 0.90), (-0.235, 1.225), (-0.425, 0.83), (-0.45, 1.17))    # sparkle spots, clear of the faces
GLANCE = ((7, 99, -1),)                                                              # after the snap only the eyes move: to the broken pencil, and stay there
def part_b(f):
    JAR.location = (-0.055, 0.03, 0); APL.location = (0, 0, -9)   # apple kept out: it crowds the broken point
    JP[GREEN_I].scale = (1,) * 3; JP[GREEN_I + 1].scale = (0,) * 3
    Q.location = (0, 0, -9); t = f - B0; S0 = B_SNAP; n = f - S0
    if n >= 0 and not SN: b_pose(S0); bpy.context.view_layer.update(); SN["p0"] = KP.matrix_world @ V((0, PL / 2 - 0.02, 0))
    b_pose(f); show_tip(n < 0); love = 1 - ss((f - B_BETTER) / 9)
    if n < 0: ftip.location = (0, 0, -9)                                            # the point breaks off, drops on the desk, bounces and rolls
    else: ftip.location, ftip.rotation_euler = fall(SN["p0"], n)
    for i, o in enumerate(tick):                                                    # tiny crack marks
        u = (n + 0.5) / 7; a = D2(100 + 38 * i); o.scale = (0,) * 3 if not 0 < u < 1 else (0.055 * math.sin(math.pi * min(1, u + 0.15)),) * 3
        if 0 < u < 1: o.location = SN["p0"] + V((math.cos(a), -0.6, math.sin(a))) * (0.06 + 0.07 * eo(u, 3))
    for i, o in enumerate(stars):                                                   # adoration sparkles around the pencil
        ph = ((t + 11 * i) % 33) / 22; o.scale = (0,) * 3 if ph >= 1 or love * math.sin(math.pi * min(1, ph)) < 0.2 else (0.045 * love * math.sin(math.pi * ph),) * 3
        o.location = V((SP[i][0], -0.30, SP[i][1] + 0.03 * ph)); o.rotation_euler = (0, ph, 0)
def mix3(a, b, k): return V(a).lerp(V(b), k) + V((0, -0.05 * math.sin(math.pi * k), 0))
def fall(p, n):
    g = 0.0125; vx, vy, vz = -0.006, -0.034, 0.012; z0 = DT + 0.012; x, y, z = p; tb = (vz + math.sqrt(vz * vz + 2 * g * (z - z0))) / g
    yl = lambda q: max(-0.66, y + vy * q)
    if n < tb: z = z + vz * n - g * n * n / 2; r = n * 0.55
    else:
        m = n - tb; r = tb * 0.55; v2 = 0.014; T2 = 2 * v2 / g; z = z0 + (v2 * m - g * m * m / 2 if m < T2 else 0)
    q = min(n, tb + 1.5); e = tb + 1.5 * eo((n - tb) / 3, 2) if n > tb else n
    roll = 1 - min(1, max(0, (n - tb) / 2.5)); return V((x + vx * e, yl(e), z)), (r * roll + (1 - roll) * math.pi / 2, 0.4 * roll, 0.9)

def check(f):
    lo = min((o.matrix_world @ V(b)).z for o in KP.children for b in o.bound_box if o.name.startswith("kp_"))
    if lo < DT + 0.004: print(f"REACH {f} pencil in desk {lo - DT:.3f}", flush=True)
def anim(f):
    classmates(f); (part_a if f <= (A1 + B0) / 2 else part_b)(f)
    check(f); fk = lambda: head(k_) + V((0, -0.2, 0))
    cams(f, [(A0, 0, A1, (0.62, -2.34, 1.10), (0.0, 0, 0.965), 45, (0.47, -2.24, 1.05), (0.0, 0, 0.975), 45, -1.0, 3.2, fk, 0.2),
             (B0, 0, B0 + 104, (-0.42, -2.72, 1.12), (-0.07, 0, 0.90), 45, (-0.10, -2.58, 1.06), (-0.05, 0, 0.905), 45, 1.0, 3.2, fk, 0.1),
             (B_ITS + 8, 26, B1, (-0.10, -2.58, 1.06), (-0.05, 0, 0.905), 45, (0.0, -2.48, 1.03), (-0.05, 0, 0.90), 45, 0.0, 3.2, fk, 0.2)])
if __name__ == "__main__": run(anim)
