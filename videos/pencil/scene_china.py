# "Why yellow? In China, yellow was the emperor's color. And the best graphite was said to come from near China. So yellow meant one thing. The good stuff."
# Two sets at the origin, switched at the cuts: an imperial palace court (Ming dress) and a snowy mountain graphite mine.
import os; os.environ["BLIGHT"] = "day"
from common import *
from PIL import Image, ImageDraw
import kit; from cast3d import _em, _p, _hull, _add
# ------------------------------------------------ TIMING (frames of the whole video); one place to retime
F0 = 485          # first frame rendered (on screen from 489): maker shrugs, "Why yellow?" 493
F_EMP = 513       # cut to the throne, "In" 515
F_YEL = 533       # "yellow" 535: he raises his sleeve
F_BOW = 550       # "emperor's" 551: everyone bows
F_MINE = 578      # cut to the mine, "And" 580
F_HEAVE = 587     # the lump comes up, held out to camera on "graphite" 597
F_DROP = 636      # "near" 637: the lump lands on the cart
F_MK = 659        # cut to the maker, "So" 661
F_UP = 701        # "The good stuff" 701: pencil up, rays
F1 = 724          # last frame rendered (on screen to 719)

GR = {}
class group:
    """everything made inside the block belongs to one set"""
    def __init__(s, n): s.n = n
    def __enter__(s): s.old = set(bpy.data.objects)
    def __exit__(s, *a): GR.setdefault(s.n, []).extend(o for o in bpy.data.objects if o not in s.old)
def show(n, on):
    for o in GR[n]:
        if o.hide_render == on: o.hide_render = not on
def mbbox(mb, x0, x1, y0, y1, z0, z1): mb.box((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
def grid(name, x0, x1, y0, y1, z, mat, c, step=1.0, uv=2.0):
    nx, ny = max(1, round((x1 - x0) / step)), max(1, round((y1 - y0) / step)); bm = bmesh.new()
    vv = [[bm.verts.new((x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny, z)) for j in range(ny + 1)] for i in range(nx + 1)]
    for i in range(nx):
        for j in range(ny): bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
    bm.normal_update(); o = T.mesh_obj(name, bm, mat, c, smooth=False); T.uv_box(o, uv); return o

# ------------------------------------------------ painted textures (ornament only, no writing)
TX = lambda n: os.path.join(P.OUT, n + ".png")
def tex_beam():
    """painted architrave: blue and green panels with gold lozenges"""
    W_, H_ = 1024, 256; im = Image.new("RGB", (W_, H_), "#1f6fb5"); d = ImageDraw.Draw(im); g = "#ffd45a"; k = "#1c2a4a"
    for a, col in ((0, "#1f74bd"), (512, "#1f9a72")):
        d.rectangle([a, 0, a + 512, 256], fill=col); d.rectangle([a + 14, 26, a + 498, 230], outline=k, width=22); d.rectangle([a + 16, 28, a + 496, 228], outline=g, width=10)
        for i in range(3):
            cx = a + 116 + i * 140; oc = "#1f9a72" if a == 0 else "#1f74bd"
            d.polygon([(cx - 62, 128), (cx, 58), (cx + 62, 128), (cx, 198)], fill=k); d.polygon([(cx - 54, 128), (cx, 67), (cx + 54, 128), (cx, 189)], fill=g); d.polygon([(cx - 40, 128), (cx, 83), (cx + 40, 128), (cx, 173)], fill=oc)
            d.ellipse([cx - 15, 113, cx + 15, 143], fill="#fff2c0")
    d.rectangle([0, 0, W_, 9], fill=g); d.rectangle([0, 246, W_, 256], fill=g); im.save(TX("ch_beam")); return TX("ch_beam")
def tex_door():
    """red door leaf: gilt lattice above, plain panel with a round gilt boss below"""
    W_, H_ = 384, 1024; im = Image.new("RGB", (W_, H_), "#c22a24"); d = ImageDraw.Draw(im); g = "#f4bd3e"; k = "#5a1218"
    d.rectangle([4, 4, 379, 1019], outline=k, width=10); d.rectangle([40, 44, 344, 640], fill="#f7e6bd", outline=k, width=8)
    for i in range(-14, 16):
        for s in (1, -1):
            p = [(192 + i * 50, 44), (192 + i * 50 + s * 596, 640)]; d.line(p, fill=k, width=17); d.line(p, fill="#d8362c", width=10)
    d.rectangle([0, 0, 40, 1024], fill="#c22a24"); d.rectangle([344, 0, 384, 1024], fill="#c22a24"); d.rectangle([0, 0, 384, 44], fill="#c22a24"); d.rectangle([0, 640, 384, 1024], fill="#c22a24")
    d.rectangle([40, 44, 344, 640], outline=g, width=8); d.rectangle([4, 4, 379, 1019], outline=k, width=9)
    d.rectangle([46, 690, 338, 960], outline=k, width=16); d.rectangle([49, 693, 335, 957], outline=g, width=8); d.ellipse([122, 755, 262, 895], fill=k); d.ellipse([130, 763, 254, 887], fill=g); d.ellipse([154, 787, 230, 863], fill="#c22a24"); d.ellipse([174, 807, 210, 843], fill=g)
    im.save(TX("ch_door")); return TX("ch_door")
def tex_screen(i):
    """one leaf of the folding screen behind the throne: a painted blue-green mountain landscape"""
    W_, H_ = 512, 1024; im = Image.new("RGB", (W_, H_)); d = ImageDraw.Draw(im); r = random.Random(40 + i)
    for y in range(H_): t = y / H_; d.line([(0, y), (W_, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip((22, 92, 128), (92, 178, 176))))
    if i == 3: d.ellipse([170, 150, 300, 280], fill="#f6efe0")
    for k_, (base, col, hi) in enumerate(((560, "#2f8f96", "#5fc0b4"), (690, "#1f6f86", "#3fa09a"), (830, "#174f70", "#2f8088"))):
        pts = [(-40, H_)]; x = -40
        while x < W_ + 60: pts += [(x, base + r.randint(-10, 50)), (x + 60, base - r.randint(110, 230))]; x += r.randint(110, 170)
        pts += [(W_ + 60, H_)]; d.polygon(pts, fill=col); d.line(pts, fill="#123a54", width=7)
        for a in range(4): cx, cy = r.randint(0, W_), base + r.randint(10, 60); [d.ellipse([cx + q * 44 - 38, cy - 16, cx + q * 44 + 38, cy + 18], fill="#d8f0ea") for q in (-1, 0, 1)]
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline="#c98a28", width=20); im.save(TX(f"ch_scr{i}")); return TX(f"ch_scr{i}")

def face_uv(o):
    """picture mapped flat on a disc lying in x / y of its mesh"""
    me = o.data; me.uv_layers.new() if not me.uv_layers else None; R = max(abs(v.co.x) for v in me.vertices); Q = max(abs(v.co.y) for v in me.vertices)
    for l in me.loops: v = me.vertices[l.vertex_index].co; me.uv_layers.active.data[l.index].uv = (0.5 + 0.49 * v.x / R, 0.5 - 0.49 * v.y / Q)
def cloud_(d, x, y, s, col, k):
    """little curling cloud"""
    for g, c in ((s * 0.10, k), (0, col)):
        for dx, dy, r in ((-0.55, 0.12, .34), (0, -0.14, .44), (0.55, 0.12, .34), (0, 0.18, .36)): d.ellipse([x + (dx - r) * s - g, y + (dy - r) * s - g, x + (dx + r) * s + g, y + (dy + r) * s + g], fill=c)
    for dx in (-0.45, 0.45): d.arc([x + (dx - .18) * s, y - .06 * s, x + (dx + .18) * s, y + .30 * s], 150, 60, fill=k, width=max(2, int(s * .09)))
def flower_(d, x, y, s, a, b, k):
    for n, R, c in ((8, 1.0, a), (6, 0.66, b)):
        for g, cc in ((s * .06, k), (0, c)):
            for i in range(n): t = i * math.tau / n + R; cx, cy = x + .60 * R * s * math.cos(t), y + .60 * R * s * math.sin(t); q = .36 * R * s + g; d.ellipse([cx - q, cy - q, cx + q, cy + q], fill=cc)
    d.ellipse([x - .2 * s, y - .2 * s, x + .2 * s, y + .2 * s], fill="#ffd75a", outline=k, width=max(2, int(s * .05)))
def tex_round(nm, field, rim, c1, c2, k, fl):
    im = Image.new("RGB", (768, 768), rim); d = ImageDraw.Draw(im); d.ellipse([34, 34, 734, 734], fill=k); d.ellipse([50, 50, 718, 718], fill=field); d.ellipse([92, 92, 676, 676], outline=rim, width=12)
    for i in range(6): t = i * math.tau / 6 + 0.52; cloud_(d, 384 + 205 * math.cos(t), 384 + 205 * math.sin(t), 74, c1 if i % 2 else c2, k)
    flower_(d, 384, 384, 118, *fl, k); im = im.resize((384, 384), Image.LANCZOS); im.save(TX(nm)); return TX(nm)

# ------------------------------------------------ PALACE
TILE = T.toon("tile", "#ffb41c", shadow=(0.78, 0.50, 0.40), ao=False); TILE_D = T.toon("tiled", "#c97a12", shadow=(0.62, 0.46, 0.50), ao=False); RED = T.toon("palred", "#cf2f26", shadow=(0.52, 0.38, 0.60), gloss=0.3)
REDW = T.toon("redwall", "#ffffff", tex=P.plaster("redwall", "#b5352c", seed=61, cracks=1, patches=0), shadow=(0.55, 0.42, 0.62)); MARB = T.toon("marble", "#e8e1d6", shadow=(0.62, 0.64, 0.86))
MARBT = T.toon("marbt", "#ffffff", tex=P.tiles("marbt", "#d9d0c2", "#978d88", 4, bond=0.5, seed=62)); COURT = T.toon("court", "#ffffff", tex=P.tiles("court", "#b9b2ac", "#7f7680", 5, bond=0.5, seed=63))
GILT = tc("#f0b232"); GRN = tc("#1f9a6a"); BLU = tc("#1f6fc0"); BRZ = T.toon("bronze", "#7f7a4e", gloss=0.5); CARP = T.toon("carpet", "#c8242e", shadow=(0.58, 0.45, 0.62)); BLACK = T.flat("chblack", "#1b1524")
BEAM = T.toon("chbeam", "#ffffff", tex=tex_beam()); DOOR = T.toon("chdoor", "#ffffff", tex=tex_door())
ZT = 0.90; SY0, NS = 0.10, 6; TY = SY0 + 0.26 * NS; CY = 5.0; HX = 6.6; COLX = (-6.1, -3.9, -1.7, 1.7, 3.9, 6.1); CH = 2.95
def hip_roof(nm, yc, A, B, z0, rise, a1, b1, up=0.55, rib=0.25, ridge=True):
    """concave hipped roof of glazed tiles: half sizes A x B at the eave, a1 x b1 at the top, corners swept up"""
    def pt(side, s, v):
        a, b = lerp(A, a1, v), lerp(B, b1, v); k = abs(s) ** 7 * (1 - v) ** 2; z = z0 + rise * (0.55 * v + 0.45 * v * v) + up * k; g = 1 + 0.035 * k
        return V((s * a * g, yc - b * g, z)) if side == 0 else V((a * g, yc + s * b * g, z)) if side == 1 else V((-s * a * g, yc + b * g, z)) if side == 2 else V((-a * g, yc - s * b * g, z))
    bm = bmesh.new()
    for sd in range(4):
        N = 40; vv = [[bm.verts.new(pt(sd, -1 + 2 * i / N, j / 8)) for j in range(9)] for i in range(N + 1)]; und = [bm.verts.new(q[0].co + V((0, 0, -0.13))) for q in vv]
        for i in range(N):
            for j in range(8): bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
            bm.faces.new((und[i], und[i + 1], vv[i + 1][0], vv[i][0]))
    bm.normal_update(); T.mesh_obj(nm + "_s", bm, TILE_D, FAR)
    bm = bmesh.new(); dm = bmesh.new(); r = rib * 0.30
    for sd in range(4):
        H, h1 = (A, a1) if sd % 2 == 0 else (B, b1); n = int(H / rib)
        if sd: continue
        for i in range(-n, n + 1):
            x = i * rib; vmax = 1.0 if abs(x) <= h1 else (H - abs(x)) / (H - h1); m = max(2, round(9 * vmax)); rows = []; ax = V((1, 0, 0)) if sd == 0 else V((0, 1, 0))
            for j in range(m + 1):
                v = vmax * j / m; hw = lerp(H, h1, v); p = pt(sd, max(-1, min(1, x / hw)), v); rows.append([bm.verts.new(p + ax * (r * math.cos(t)) + V((0, 0, 0.8 * r + r * math.sin(t)))) for t in (-0.6, 0.35, 1.2, 1.94, 2.79, 3.74)])
            for a_, b_ in zip(rows, rows[1:]):
                for q in range(5): bm.faces.new((a_[q], a_[q + 1], b_[q + 1], b_[q]))
            e = pt(sd, x / H, 0); out = V((0, -1, 0)) if sd == 0 else V((1, 0, 0)) if sd == 1 else V((-1, 0, 0)); c0 = e + V((0, 0, 0.6 * r)) + out * 0.03
            f_ = [dm.verts.new(c0 + ax * (1.25 * r * math.cos(t * math.tau / 10)) + V((0, 0, 1.25 * r * math.sin(t * math.tau / 10)))) for t in range(10)]; dm.faces.new(f_)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj(nm + "_r", bm, TILE, FAR); T.mesh_obj(nm + "_d", dm, T.flat("tiledisc", "#ffd75a"), "noline", smooth=False)
    # hip ridges and the big ridge
    def tube(n2, pts, r_):
        b2 = bmesh.new(); rw = []
        for i, p in enumerate(pts):
            d_ = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); s_ = d_.cross(V((0, 0, 1))).normalized(); u_ = s_.cross(d_); rw.append([b2.verts.new(p + s_ * (r_ * math.cos(t * math.tau / 8)) + u_ * (r_ * 1.25 * math.sin(t * math.tau / 8))) for t in range(8)])
        for a_, b_ in zip(rw, rw[1:]):
            for q in range(8): b2.faces.new((a_[q], a_[(q + 1) % 8], b_[(q + 1) % 8], b_[q]))
        b2.faces.new(rw[0][::-1]); b2.faces.new(rw[-1]); bmesh.ops.recalc_face_normals(b2, faces=b2.faces[:]); T.mesh_obj(n2, b2, TILE, W)
    for sx, sd, s in ((-1, 0, -1), (1, 0, 1)): tube(f"{nm}_h{sx}", [pt(sd, s, j / 10) + V((0, 0, 0.07)) for j in range(11)], 0.085)
    if ridge:
        zr = z0 + rise + 0.12; T.box(nm + "_rg", (2 * a1 + 0.2, 0.24, 0.40), (0, yc, zr), TILE)
        for s in (-1, 1):      # upturned ridge ends
            tube(f"{nm}_f{s}", [V((s * (a1 + 0.05 + 0.10 * math.sin(t * 2.6)), yc, zr + 0.75 * t)) for t in (0, .2, .4, .6, .8, 1.0)] + [V((s * (a1 - 0.14), yc, zr + 0.86)), V((s * (a1 - 0.24), yc, zr + 0.74))], 0.13)
def palace():
    grid("court", -16, 16, -9, SY0 + 0.4, 0, COURT, "noline", 0.8, 2.2); grid("court2", -40, 40, SY0 + 0.4, 40, -0.01, COURT, FAR, 4, 2.2)
    # terrace: white marble base in three mouldings, stairs, carpet
    for s in (-1, 1):
        t = MB(); x0, x1 = sorted((s * 1.55, s * 9)); mbbox(t, x0, x1, TY - 0.06, TY + 0.3, 0, 0.16); mbbox(t, x0, x1, TY, TY + 0.3, 0.16, ZT - 0.16); mbbox(t, x0, x1, TY - 0.08, TY + 0.3, ZT - 0.16, ZT); t.obj(f"terr{s}", MARB, W)
        for i in range(9): T.box(f"tpan{s}{i}", (0.62, 0.02, 0.30), (s * (2.05 + 0.8 * i), TY - 0.008, 0.45), T.toon("marb2", "#dcd2c4"), c=W)
        for i in range(2 if s else 0):
            pass
        w = T.mesh_obj(f"cheek{s}", (lambda b: ([b.faces.new([b.verts.new((s * x, y, z)) for y, z in ((SY0 - 0.12, 0), (SY0 - 0.12, 0.14), (TY, ZT + 0.02), (TY, 0))]) for x in (1.32, 1.56)], [b.faces.new([b.verts.new((s * x, y, z)) for x, y, z in q]) for q in (((1.32, SY0 - 0.12, 0.14), (1.56, SY0 - 0.12, 0.14), (1.56, TY, ZT + 0.02), (1.32, TY, ZT + 0.02)), ((1.32, SY0 - 0.12, 0), (1.56, SY0 - 0.12, 0), (1.56, SY0 - 0.12, 0.14), (1.32, SY0 - 0.12, 0.14)))], bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=1e-4), bmesh.ops.recalc_face_normals(b, faces=b.faces[:]), b)[-1])(bmesh.new()), MARB, W, smooth=False)
        # balustrade
        rl, po = MB(), MB(); X = [1.66 + 0.82 * i for i in range(10)]
        for i, x in enumerate(X):
            po.box((0.13, 0.13, 0.62), (s * x, TY + 0.10, ZT + 0.31)); lathe(f"fin{s}{i}", [(0, .62), (.06, .62), (.045, .66), (.075, .72), (.07, .79), (.03, .84), (0, .85)], MARB, W, 12, True).location = (s * x, TY + 0.10, ZT)
            if i: rl.box((0.69, 0.07, 0.09), (s * (x - 0.41), TY + 0.10, ZT + 0.50)); rl.box((0.69, 0.06, 0.24), (s * (x - 0.41), TY + 0.10, ZT + 0.14)); rl.box((0.10, 0.05, 0.20), (s * (x - 0.41), TY + 0.10, ZT + 0.36))
        rl.obj(f"rail{s}", MARB, W); po.obj(f"post{s}", MARB, W)
    for i in range(NS): z = ZT / NS * (i + 1); b = T.box(f"st{i}", (2.66, 0.28, ZT / NS), (0, SY0 + 0.26 * i + 0.14, z - ZT / NS / 2), MARB)
    grid("tfloor", -9, 9, TY - 0.01, CY + 3, ZT, MARBT, "noline", 0.8, 2.0)
    cp, ce = MB(), MB()
    for i in range(NS): z = ZT / NS * (i + 1); y = SY0 + 0.26 * i; mbbox(cp, -0.62, 0.62, y - 0.012, y + 0.262, z - ZT / NS, z + 0.012); [mbbox(ce, s * 0.66 - 0.05, s * 0.66 + 0.05, y - 0.014, y + 0.262, z - ZT / NS, z + 0.014) for s in (-1, 1)]
    mbbox(cp, -0.62, 0.62, TY, 3.75, ZT, ZT + 0.012); mbbox(cp, -0.62, 0.62, -9, SY0 - 0.01, 0, 0.012)
    for s in (-1, 1): mbbox(ce, s * 0.66 - 0.05, s * 0.66 + 0.05, TY, 3.75, ZT, ZT + 0.014); mbbox(ce, s * 0.66 - 0.05, s * 0.66 + 0.05, -9, SY0 - 0.01, 0, 0.014)
    cp.obj("carpet", CARP, "noline"); ce.obj("carpete", GILT, "noline")
    for s in (-1, 1): mbbox(ln := MB(), s * 0.52 - 0.012, s * 0.52 + 0.012, TY, 3.6, ZT, ZT + 0.015); mbbox(ln, s * 0.52 - 0.012, s * 0.52 + 0.012, -9, SY0 - 0.01, 0, 0.015); [mbbox(ln, s * 0.52 - 0.012, s * 0.52 + 0.012, SY0 + 0.26 * i - 0.014, SY0 + 0.26 * i + 0.262, ZT / NS * i, ZT / NS * (i + 1) + 0.015) for i in range(NS)]; ln.obj(f"cline{s}", GILT, "noline")
    CM = T.toon("carm", "#ffffff", tex=tex_round("ch_car", "#a3182a", "#f0b232", "#f0b232", "#f6cf6a", "#6a1020", ("#f0b232", "#e2402c")), ao=False, shadow=(0.58, 0.45, 0.62))
    for i, (y, z) in enumerate(((2.55, ZT), (-0.75, 0), (-1.75, 0), (-2.75, 0), (-3.75, 0))): o = T.cyl(f"carm{i}", 0.36, 0.006, (0, y, z + 0.014), CM, c="noline", seg=40); face_uv(o)
    # hall: columns, painted beams, brackets, double eave
    ZC = ZT + CH
    for i, x in enumerate(COLX):
        T.cyl(f"col{i}", 0.21, CH, (x, CY, ZT + CH / 2), RED, seg=24); lathe(f"colb{i}", [(0, 0), (.36, 0), (.36, .07), (.30, .15), (.22, .17)], MARB, W, 24, True).location = (x, CY, ZT)
        o = T.cyl(f"colg{i}", 0.222, 0.10, (x, CY, ZT + CH - 0.62), GILT, seg=24, c="noline")
    for i in range(5):
        a, b = COLX[i] + 0.2, COLX[i + 1] - 0.2; n = max(1, round((b - a) / 1.7))
        for k in range(n):
            w = (b - a) / n; q = T.box(f"bm{i}{k}", (w, 0.22, 0.42), (a + w * (k + 0.5), CY, ZC - 0.21), BEAM); uvplane(q)
    T.box("bm_t", (2 * HX - 0.6, 0.36, 0.12), (0, CY, ZC + 0.06), GRN)
    b1, b2, g1 = MB(), MB(), MB()
    for i in range(23):
        x = -6.05 + 0.55 * i; mb = b1 if i % 2 else b2; ot = b2 if i % 2 else b1
        mb.box((0.18, 0.34, 0.12), (x, CY - 0.14, ZC + 0.18)); ot.box((0.34, 0.52, 0.11), (x, CY - 0.22, ZC + 0.31)); mb.box((0.46, 0.70, 0.11), (x, CY - 0.30, ZC + 0.43))
        for z, y, w in ((0.18, 0.315, 0.10), (0.31, 0.485, 0.22), (0.43, 0.655, 0.32)): g1.box((w, 0.02, 0.05), (x, CY - y, ZC + z))
    b1.obj("dg1", BLU, "noline"); b2.obj("dg2", GRN, "noline"); g1.obj("dg3", GILT, "noline")
    T.box("dgw", (2 * HX - 1, 0.1, 0.5), (0, CY + 0.1, ZC + 0.3), tc("#8f2430"), c="noline")
    raf, rfe = MB(), MB(); BY = CY + 1.6
    for i in range(48): x = -7.05 + 0.30 * i; raf.box((0.13, 1.1, 0.11), (x, CY - 0.72, ZC + 0.56)); rfe.box((0.075, 0.02, 0.06), (x, CY - 1.28, ZC + 0.56))
    raf.obj("raf", GRN, "noline"); rfe.obj("rafe", GILT, "noline"); T.box("soff", (2 * HX + 1.2, 1.35, 0.05), (0, CY - 0.6, ZC + 0.64), tc("#a8262a"), c="noline")
    hip_roof("rf1", BY, 7.5, 3.0, ZC + 0.72, 1.05, 5.9, 1.5, ridge=False)
    Z2 = ZC + 1.72; up = T.box("upw", (11.6, 2.9, 0.86), (0, BY, Z2 + 0.40), RED); q = MB()
    for i in range(7): x = -4.98 + 1.66 * i; o = T.box(f"ubm{i}", (1.62, 0.10, 0.34), (x, BY - 1.49, Z2 + 0.36), BEAM); uvplane(o)
    for i in range(20): q.box((0.34, 0.5, 0.20), (-5.6 + 0.59 * i, BY - 1.62, Z2 + 0.68))
    q.obj("udg", GRN, "noline"); hip_roof("rf2", BY, 6.7, 2.5, Z2 + 0.84, 2.0, 4.1, 0.05)
    # hall wall: lattice doors in the side bays, open centre bay with a painted screen
    for i in range(5):
        a, b = COLX[i], COLX[i + 1]
        if i == 2: continue
        for k in range(4): w = (b - a) / 4; o = T.box(f"dr{i}{k}", (w - 0.02, 0.08, CH - 0.42), (a + w * (k + 0.5), CY + 0.55, ZT + (CH - 0.42) / 2), DOOR); uvplane(o)
    T.box("inc", (3.6, 3.2, 0.1), (0, CY + 1.5, ZT + CH + 0.02), tc("#5a1c26"), c=FAR); T.box("inw", (3.6, 0.1, CH + 0.4), (0, CY + 2.9, ZT + CH / 2), T.toon("inwall", "#8a2a30"), c=FAR)
    for s in (-1, 1): T.box(f"ins{s}", (0.1, 2.5, CH), (s * 1.75, CY + 1.7, ZT + CH / 2), T.toon("inwall", "#8a2a30"), c=FAR)
    # throne group on a dais in front of the open bay
    DY = 4.35; T.box("dais0", (2.10, 1.5, 0.14), (0, DY, ZT + 0.07), tc("#a8262c")); T.box("dais0g", (2.12, 1.52, 0.035), (0, DY, ZT + 0.125), GILT, c="noline"); T.box("dais1", (1.62, 1.1, 0.14), (0, DY + 0.05, ZT + 0.21), tc("#a8262c")); T.box("dais1g", (1.64, 1.12, 0.035), (0, DY + 0.05, ZT + 0.265), GILT, c="noline")
    for i in range(5): o = T.box(f"scr{i}", (0.56, 0.06, 1.9 + 0.22 * (2 - abs(i - 2))), ((i - 2) * 0.56, DY + 0.86 - 0.10 * abs(i - 2) * 0.0, ZT + 1.05 + 0.11 * (2 - abs(i - 2))), T.toon(f"scr{i}", "#ffffff", tex=tex_screen(i))); uvplane(o)
    ROS = T.toon("rosew", "#7a2430", gloss=0.5, shadow=(0.5, 0.42, 0.62)); z = ZT + 0.28; TYC = DY + 0.12; t = MB()
    mbbox(t, -0.46, 0.46, TYC - 0.32, TYC + 0.32, z + 0.30, z + 0.40); mbbox(t, -0.44, 0.44, TYC - 0.28, TYC + 0.28, z + 0.0, z + 0.07)
    for sx in (-1, 1):
        for sy in (-1, 1): t.box((0.10, 0.10, 0.30), (sx * 0.39, TYC + sy * 0.25, z + 0.16))
        mbbox(t, sx * 0.43 - 0.045, sx * 0.43 + 0.045, TYC - 0.28, TYC + 0.28, z + 0.66, z + 0.73); t.box((0.08, 0.08, 0.30), (sx * 0.43, TYC - 0.24, z + 0.53)); mbbox(t, sx * 0.43 - 0.02, sx * 0.43 + 0.02, TYC - 0.2, TYC + 0.28, z + 0.40, z + 0.66)
        t.box((0.08, 0.10, 1.00), (sx * 0.44, TYC + 0.28, z + 0.90)); lathe(f"thf{sx}", [(0, 0), (.05, 0), (.065, .05), (.05, .11), (0, .14)], GILT, W, 14, True).location = (sx * 0.44, TYC + 0.28, z + 1.40); lathe(f"tha{sx}", [(0, 0), (.04, 0), (.055, .04), (.04, .08), (0, .10)], GILT, W, 14, True).location = (sx * 0.43, TYC - 0.24, z + 0.72)
    mbbox(t, -0.44, 0.44, TYC + 0.25, TYC + 0.31, z + 0.40, z + 1.36); t.box((0.60, 0.08, 0.14), (0, TYC + 0.28, z + 1.42)); t.box((0.30, 0.08, 0.10), (0, TYC + 0.28, z + 1.54)); t.obj("throne", ROS, W)
    g = MB(); mbbox(g, -0.46, 0.46, TYC - 0.335, TYC - 0.32, z + 0.33, z + 0.37); g.box((0.62, 0.02, 0.03), (0, TYC + 0.235, z + 1.40)); [g.box((0.025, 0.02, 0.9), (sx * 0.38, TYC + 0.245, z + 0.92)) for sx in (-1, 1)]; g.obj("throneg", GILT, "noline")
    T.box("thc", (0.80, 0.56, 0.07), (0, TYC, z + 0.435), tc("#d8322e"), c=W)
    # courtyard pieces: incense burners with smoke, bronze vats, lanterns, porcelain planters
    for s in (-1, 1):
        lathe(f"ding{s}", [(0, .30), (.20, .30), (.30, .42), (.32, .60), (.27, .70), (.31, .74), (.31, .78), (.25, .78), (.25, .72), (0, .70)], BRZ, W, 24, True).location = (s * 2.35, 2.5, ZT)
        for k in range(3): a = k * math.tau / 3 + 0.5; rod(f"dl{s}{k}", (s * 2.35 + 0.17 * math.cos(a), 2.5 + 0.17 * math.sin(a), ZT + 0.40), (s * 2.35 + 0.24 * math.cos(a), 2.5 + 0.24 * math.sin(a), ZT), 0.045, BRZ)
        for k in (-1, 1): torus(f"dh{s}{k}", 0.09, 0.022, (s * 2.35 + k * 0.30, 2.5, ZT + 0.86), (math.pi / 2, 0, 0), BRZ, seg=16, rs=6)
        for x in (s * 2.8,): lantern(f"lan{s}", x, CY - 0.05, ZC - 0.55)
        lantern(f"lanf{s}", s * 5.0, CY - 0.05, ZC - 0.55)
        for k, (x, y) in enumerate(((2.25, -0.5), (3.9, -0.4), (5.8, -0.5))):
            lathe(f"pp{s}{k}", [(0, 0), (.17, 0), (.27, .16), (.29, .32), (.25, .40), (.28, .43), (0, .42)], tc("#f3f6fb"), W, 24, True).location = (s * x, y, 0); lathe(f"ppb{s}{k}", [(.262, .13), (.292, .19), (.301, .29), (.291, .33)], tc("#2f66c4"), "noline", 24, True).location = (s * x, y, 0)
            blob(f"pb{s}{k}", (0.34, 0.34, 0.32), (s * x, y, 0.66), M["green2"], W, 700 + k); rr = random.Random(k + s)
            for q in range(13): a, e = q * 2.4, 0.15 + 0.8 * rr.random(); T.ell(f"pf{s}{k}{q}", (0.055,) * 3, (s * x + 0.36 * math.cos(a) * math.cos(e), y + 0.36 * math.sin(a) * math.cos(e), 0.66 + 0.36 * math.sin(e)), tc(("#ef4f78", "#ff8fb0")[q % 2]), c="noline", seg=10, rings=6)
    # red walls, side halls, trees, hills
    for s in (-1, 1):
        q = T.box(f"rwall{s}", (14, 0.6, 3.0), (s * 15.5, 9, 1.5), REDW, c=W); T.uv_box(q, 3); T.box(f"rwc{s}", (14, 0.9, 0.12), (s * 15.5, 9, 3.05), GRN, c=FAR)
        m = MB(); m.tri([(0, 0), (1, 0), (0.5, 0.5)], 0, 1); o = m.obj(f"rwt{s}", TILE, W); o.scale = (1.3, 14, 0.9); o.rotation_euler = (0, 0, math.pi / 2); o.location = (s * 15.5 + 7, 8.35, 3.1)
    for i, (x, y, h, r) in enumerate(((-9.5, 11, 3.6, 1.7), (9.6, 11, 3.8, 1.8), (-13.5, 12, 4.2, 2.0), (14, 12, 4, 2.0), (-7.6, 1.6, 2.2, 0.9), (7.7, 1.7, 2.2, 0.95))): tree(f"ptr{i}", x, y, h, c=FAR if i < 4 else W, r=r, seed=30 + i, low=i < 4)
    for i, (hx, hy, rx, rz, col) in enumerate(((-45, 120, 55, 30, "#6fa888"), (50, 130, 60, 34, "#7fb090"), (5, 170, 90, 44, "#8fb0d0"))): T.ell(f"hill{i}", (rx, rx * 0.6, rz), (hx, hy, -3), tc(col, (0.75, 0.75, 0.88)), c=FAR, seg=32, rings=16)
    for i, a in enumerate(((-30, 150, 66, 10), (34, 160, 78, 11), (70, 160, 56, 10), (-66, 170, 92, 13), (6, 180, 122, 11), (-10, 150, 48, 8))): cloud(f"cl{i}", *a, 210 + i)
def lantern(nm, x, y, z, s=1.0):
    r = _em(nm); L_ = []
    L_.append(lathe(nm + "b", [(.07, -.17), (.15, -.12), (.19, 0), (.15, .12), (.07, .17)], T.toon("lanr", "#ee3a2c", shadow=(0.72, 0.5, 0.55), emit=0.15), W, 20, True))
    for q in (-1, 1): L_.append(lathe(nm + f"c{q}", [(0, q * .165), (.085, q * .165), (.085, q * .215), (0, q * .215)], GILT, W, 16))
    L_.append(rod(nm + "s", (0, 0, .2), (0, 0, .62), 0.010, BLACK, c="noline")); L_.append(lathe(nm + "t", [(0, -.20), (.022, -.24), (.040, -.44), (0, -.44)], GILT, "noline", 10))
    for o in L_: o.parent = r
    r.location = (x, y, z); r.scale = (s,) * 3; LAN.append((r, x * 1.7)); return r
LAN = []
with group("pal"):
    palace(); finish_uv()
    SMK = [blob(f"smk{i}", (1, 1, 1.1), (0, 0, -40), T.toon("csmoke", "#e4e6f2", shadow=(0.86, 0.88, 0.98), ao=False, grad=0.3), "noline", 320 + i, seg=14, rings=8) for i in range(24)]

# ------------------------------------------------ MINE
ROCK = T.toon("rock", "#9a8a86", shadow=(0.50, 0.50, 0.78), ao=False); ROCK2 = T.toon("rock2", "#66749a", shadow=(0.58, 0.60, 0.88), ao=False); ROCKT = T.toon("rockt", "#ffffff", tex=P.plaster("rockt", "#a59590", seed=88, cracks=16, patches=0), shadow=(0.50, 0.50, 0.78), ao=False); SNOW = T.toon("snow", "#fbfdff", shadow=(0.62, 0.74, 0.98), ao=False, emit=0.15); SNOWG = T.toon("snowg", "#f4f8ff", shadow=(0.62, 0.72, 0.98))
DIRT = T.toon("mdirt", "#ffffff", tex=P.plaster("mdirt", "#a57f66", seed=66, cracks=0, patches=0)); TIM = T.toon("timber", "#ffffff", tex=P.planks("timber", "#a8713f", "#4a2a1c", 3, seed=67)); IRONM = T.toon("ironm", "#66708a", gloss=0.5)
G1, G2, G3 = T.toon("gr1", "#29292e", shadow=(0.62, 0.60, 0.70), ao=False, gloss=0.5), T.toon("gr2", "#505057", shadow=(0.62, 0.60, 0.70), ao=False, gloss=0.6), T.flat("gr3", "#e4e5ea")
def lump(nm, r, seed, c="noline", ol=0.0, squash=0.85):
    """faceted graphite: dark planes, some of them bright like metal"""
    rr = random.Random(seed); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2 if ol else 1, radius=1)
    for v in bm.verts: v.co *= rr.uniform(0.84, 1.10); v.co.z *= squash
    bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    bmesh.ops.scale(bm, vec=(r, r, r), verts=bm.verts[:]); bm.normal_update()
    for f_ in bm.faces: k = f_.normal.dot(V((-0.45, -0.60, 0.66))); f_.material_index = 2 if (k > 0.90 and rr.random() < 0.75) else 1 if k > 0.35 and rr.random() < 0.75 else 0
    o = T.mesh_obj(nm, bm, [G1, G2, G3], c, smooth=False)
    if ol: _hull(o, ol, taper=0.2)
    return o
def mount(nm, x, y, w, h, seed, col=ROCK2, snow=0.74, d=0.5, n=46):
    """snowy peak: a ridged height field, flat shaded, snow above the line and in the gullies"""
    rr = random.Random(seed); ph = [rr.uniform(0, 6.3) for _ in range(8)]; bm = bmesh.new()
    def H(u, v):
        r = math.hypot(u, v); a = math.atan2(v, u); z = max(0.0, 1 - r) ** 1.4; rg = 0.17 * abs(math.sin(a * 2.5 + ph[0] + 1.6 * r)) + 0.09 * abs(math.sin(a * 5.5 + ph[1] - 2.5 * r)) + 0.05 * math.sin(u * 13 + ph[2]) * math.sin(v * 12 + ph[3]); return z + rg * min(1, r * 4) * min(1, z * 3.0)
    vv = [[bm.verts.new((x + w * u, y + w * d * v, h * H(u, v) - 0.3)) for v in [-1 + 2 * j / n for j in range(n // 2 + 4)]] for u in [-1 + 2 * i / n for i in range(n + 1)]]
    for i in range(n):
        for j in range(n // 2 + 3):
            q = (vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1])
            for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                f_ = bm.faces.new(t); f_.normal_update(); z = sum(k.co.z for k in t) / 3 / h; f_.material_index = 1 if z + 0.20 * (f_.normal.z - 0.5) + 0.07 * math.sin(i * 1.3 + ph[4]) > snow else 0
    return T.mesh_obj(nm, bm, [col, SNOW], FAR, smooth=False)
AX, AY = 0.66, 2.0; AW, AH = 0.62, 1.72         # adit
def cliffy(x, z): return 1.05 * math.sin(x * 0.55 + 1.0) * 0.45 + 0.20 * math.sin(x * 2.3 + z * 1.4) + 0.13 * math.sin(x * 4.1 - z * 3.1 + 2) + 0.35 * z * (0.8 + 0.2 * math.sin(x))
def mine():
    bm = bmesh.new(); nx, ny = 60, 30; rr = random.Random(5)
    def gz(x, y): d = abs(x - 0.2); return 0.0 if y < -7 else 0.05 * ss((d - 1.9) / 1.6) * (1 + 0.8 * math.sin(x * 1.3 + y))
    vv = [[bm.verts.new((-15 + 30 * i / nx, -7 + 12 * j / ny, 2.4 * gz(-15 + 30 * i / nx, -7 + 12 * j / ny))) for j in range(ny + 1)] for i in range(nx + 1)]
    for i in range(nx):
        for j in range(ny): bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
    bm.normal_update(); T.mesh_obj("msnow", bm, SNOWG, "noline")
    # trodden earth in front of the adit
    bm = bmesh.new(); c0 = bm.verts.new((0.2, 0, 0.012)); N = 72; ring_ = []
    for i in range(N): a = math.tau * i / N; r = 1 + 0.07 * math.sin(a * 5 + 1) + 0.05 * math.sin(a * 11); ring_.append(bm.verts.new((0.2 + 1.95 * r * math.cos(a), -0.7 + 3.4 * r * math.sin(a), 0.012)))
    for i in range(N): bm.faces.new((c0, ring_[i], ring_[(i + 1) % N]))
    bm.normal_update(); o = T.mesh_obj("mdirt", bm, DIRT, "noline", smooth=False); T.uv_box(o, 2.4)
    # rock face with the adit
    bm = bmesh.new(); X = sorted(set([round(-7.5 + 0.42 * i + 0.1 * math.sin(i * 7), 3) for i in range(37)] + [AX - AW, AX + AW])); X = [x for x in X if x in (AX - AW, AX + AW) or min(abs(x - AX + AW), abs(x - AX - AW)) > 0.15]; Z = [0, 0.45, 0.9, 1.3, AH, 2.15, 2.6, 3.05, 3.45]; vv = {}
    top = lambda x: 2.55 + 0.30 * math.sin(x * 0.9 + 0.6) + 0.25 * math.sin(x * 2.1)
    for i, x in enumerate(X):
        for j, z in enumerate(Z):
            zz = z if j <= 4 else lerp(AH, top(x), (j - 4) / (len(Z) - 5)); near = ss((max(abs(x - AX) - AW, zz - AH) - 0.02) / 0.8); vv[i, j] = bm.verts.new((x, AY + cliffy(x, zz) * near + rr.uniform(-0.07, 0.07) * near, zz))
        vv[i, len(Z)] = bm.verts.new((x, AY + cliffy(x, top(x)) + 1.4, top(x) + 0.35 + 0.15 * math.sin(x * 3)))
    for i in range(len(X) - 1):
        for j in range(len(Z)):
            if AX - AW - 0.01 < X[i] < AX + AW - 0.01 and j < 4: continue
            q = (vv[i, j], vv[i + 1, j], vv[i + 1, j + 1], vv[i, j + 1]); tr = ((0, 1, 2), (0, 2, 3)) if (i + j) % 2 else ((0, 1, 3), (1, 2, 3))
            for t in tr: f_ = bm.faces.new([q[k] for k in t]); f_.material_index = 1 if j >= len(Z) - 1 else 0
    bm.normal_update(); T.uv_box(T.mesh_obj("cliff", bm, [ROCKT, SNOW, G2], "noline", smooth=False), 2.2)
    # snow lip along the top, drooping over the edge
    for i, x in enumerate([-7 + 0.62 * k for k in range(24)]): T.ell(f"lip{i}", (0.50, 0.42, 0.17 + 0.05 * math.sin(i * 2.1)), (x, AY + cliffy(x, top(x)) + 0.12, top(x) + 0.05), SNOW, c=W, seg=18, rings=10)
    for i, (x, y, r) in enumerate(((-2.4, 1.0, .55), (-1.75, 1.25, .34), (2.5, 1.0, .5), (3.2, .6, .7), (-3.4, .5, .7), (1.95, 1.5, .33))):
        o = lump(f"bld{i}", r, 20 + i, W); o.data.materials.clear(); [o.data.materials.append(ROCK) for _ in range(3)]; o.location = (x, y, r * 0.45); T.ell(f"blds{i}", (r * 0.72, r * 0.66, r * 0.20), (x, y, r * 1.18), SNOW, c="noline", seg=18, rings=10)
    # tunnel: timber sets going into the dark, warm lamp
    T.box("tun", (2 * AW, 0.1, AH), (AX, AY + 2.6, AH / 2), BLACK, c="noline"); T.box("tunf", (2 * AW, 2.7, 0.02), (AX, AY + 1.3, 0.0), tc("#6a4a48"), c="noline")
    for s in (-1, 1): T.box(f"tunw{s}", (0.05, 2.7, AH), (AX + s * AW, AY + 1.32, AH / 2), tc("#5a4a62"), c="noline")
    T.box("tunc", (2 * AW, 2.7, 0.05), (AX, AY + 1.32, AH), tc("#4a3c52"), c="noline")
    for k, y in enumerate((AY - 0.10, AY + 0.75, AY + 1.6)):
        for s in (-1, 1): T.cyl(f"tp{k}{s}", 0.085, AH, (AX + s * (AW - 0.05), y, AH / 2), TIM, seg=12)
        T.cyl(f"tl{k}", 0.095, 2 * AW + (0.5 if k == 0 else 0), (AX, y, AH - 0.02), TIM, seg=12, rot=(0, math.pi / 2, 0))
    T.ell("adsn", (0.80, 0.16, 0.10), (AX, AY - 0.10, AH + 0.11), SNOW, c="noline", seg=20, rings=10)
    o = lathe("mlamp", [(0, -.13), (.05, -.13), (.05, -.10), (.045, .02), (.06, .03), (.02, .08), (0, .08)], T.flat("mlampg", "#ffd87a", 1.6), "noline", 12); o.location = (AX, AY - 0.15, AH - 0.30); rod("mlampr", (AX, AY - 0.15, AH - 0.22), (AX, AY - 0.15, AH - 0.08), 0.012, BLACK, c="noline")
    rr = random.Random(12)     # foreground: snow patches, pebbles
    for i, (x, y, a, b_) in enumerate(((-1.15, -1.55, .42, .20), (-0.30, -2.35, .30, .13), (0.05, -1.05, .22, .09), (-0.95, -1.05, .30, .13), (1.75, -1.0, .40, .24), (-1.6, -0.5, .34, .18), (-0.95, -2.75, .4, .16), (1.5, -2.3, .3, .16), (-0.05, 1.35, .34, .14))): T.ell(f"spt{i}", (a, b_, 0.035), (x, y, 0.012), SNOW, c="noline", seg=24, rings=8); T.ell(f"spu{i}", (a * .6, b_ * .7, 0.03), (x + a * .7, y + b_ * .4, 0.012), SNOW, c="noline", seg=20, rings=8)
    for i in range(26):
        x, y = rr.uniform(-1.5, 1.6), rr.uniform(-3.0, 0.9); q = rr.uniform(.018, .045)
        if abs(x - AX) < 0.45 or (abs(x + 0.42) < 0.5 and -0.7 < y < 0.35): continue
        T.ell(f"peb{i}", (q * 1.3, q, q * .7), (x, y, 0.015), ROCK if i % 3 else ROCK2, c="noline", seg=10, rings=6)
    # rails and sleepers
    for i in range(17): T.box(f"slp{i}", (0.74, 0.13, 0.05), (AX, -3.4 + 0.42 * i, 0.03), TIM, c=W)
    for s in (-1, 1):
        for i in range(8): T.box(f"rl{s}{i}", (0.045, 0.82, 0.055), (AX + s * 0.24, -3.2 + 0.82 * i, 0.082), IRONM, c=W)
    # props: shovel and pick on a boulder, sacks, crate, spoil of graphite, hut, larches
    T.box("crate", (0.52, 0.46, 0.36), (-1.45, 0.75, 0.19), TIM, rot=(0, 0, 0.2)); rr = random.Random(9)
    for i in range(9): o = lump(f"cl_{i}", rr.uniform(.09, .14), 60 + i, W); o.location = (-1.45 + rr.uniform(-.17, .17), 0.75 + rr.uniform(-.14, .14), 0.40 + (0.09 if i > 6 else 0)); o.rotation_euler = (0, 0, i)
    for i in range(16): a = rr.uniform(0, 6.28); r = rr.uniform(0.05, 0.42); o = lump(f"sp{i}", rr.uniform(.05, .11), 80 + i, W); o.location = (-0.98 + r * math.cos(a), 0.05 + r * math.sin(a), 0.05); 
    for i, (x, y, q_) in enumerate(((0.20, -0.72, .11), (0.24, -0.98, .07), (-0.98, -0.62, .13), (-0.10, -1.50, .13), (-0.55, -1.45, .15))): o = lump(f"fg{i}", q_, 180 + i, W); o.location = (x, y, q_ * .7)
    pk_ = _em("pick"); pk_.location = (-0.50, -0.98, 0.035); pk_.rotation_euler = (0, 0, -0.42); rod("pk", (-0.04, 0, 0), (0.78, 0, 0), 0.022, TIM).parent = pk_
    b = bmesh.new(); pr = [(-.30, -.07), (-.15, .01), (0, .035), (.15, .01), (.30, -.07), (.14, -.045), (0, -.03), (-.14, -.045)]; f_ = [b.verts.new((x, -.02, z)) for x, z in pr]; g_ = [b.verts.new((x, .02, z)) for x, z in pr]; b.faces.new(f_[:]); b.faces.new(g_[::-1]); [b.faces.new((f_[i], g_[i], g_[(i + 1) % 8], f_[(i + 1) % 8])) for i in range(8)]; bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); o = T.mesh_obj("pkh", b, IRONM, W, smooth=False); o.parent = pk_; o.rotation_euler = (math.pi / 2, 0, math.pi / 2)
    old = set(bpy.data.objects); hx, hy = -3.5, 3.0
    # log hut on the shelf at the left, snow roof
    for k in range(9): T.cyl(f"lg{k}", 0.13, 2.3, (-4.6, 0.6, 0.13 + 0.235 * k), TIM, seg=10, rot=(0, math.pi / 2, 0)); T.cyl(f"lh{k}", 0.13, 2.2, (-3.5, 1.65, 0.24 + 0.235 * k), TIM, seg=10, rot=(math.pi / 2, 0, 0))
    q = T.box("hutw", (0.6, 0.06, 0.55), (-4.3, 0.46, 1.25), glass_mat("warm", (2, 2), 1)); uvplane(q)
    m = MB(); m.tri([(-6.0, 2.15), (-3.15, 2.15), (-4.6, 3.35)], 0.15, 2.9); m.obj("hutr", SNOW, W)
    for i, (x, y, h, r) in enumerate(((-2.75, 2.9, 1.5, .62), (-4.0, 4.4, 2.6, .8), (2.9, 1.9, 1.7, .60), (3.8, 1.3, 2.3, .8), (4.9, 3.2, 3.0, 1.0), (-6.2, 3.8, 3.4, 1.0), (-1.7, 5.2, 2.2, .75), (2.2, 5.0, 2.2, .7))): pine(f"pn{i}", x, y, (0 if y < 2.6 else 2.75), h, r)
    for i, a in enumerate(((-9.5, 34, 13, 13.5, 1), (5, 46, 19, 21, 2), (19, 38, 15, 14, 3), (-28, 48, 22, 18, 4), (36, 54, 26, 20, 8), (-1.5, 28, 9, 7.6, 6))): mount(f"mt{i}", *a)
    for i, a in enumerate(((-34, 150, 80, 10), (36, 160, 96, 11), (80, 160, 66, 10), (-76, 170, 62, 12), (4, 180, 128, 11))): cloud(f"mcl{i}", *a, 230 + i)
def pine(nm, x, y, z, h, r):
    T.cyl(nm + "t", 0.08 * r + .02, h * 0.4, (x, y, z + h * 0.18), BARK, seg=8)
    for k in range(4):
        zz = z + h * (0.22 + 0.21 * k); rr_ = r * (1 - 0.21 * k); prof = [(0, 0), (rr_ * 0.86, -0.04 * h), (rr_, 0), (rr_ * 0.45, h * 0.17), (0.02, h * 0.36)]
        o = lathe(nm + f"c{k}", prof, T.toon("pinec", "#2f7a58", shadow=(0.42, 0.5, 0.78)), W, 14, True); o.location = (x, y, zz)
        o = lathe(nm + f"s{k}", [(rr_ * 0.80, h * 0.052), (rr_ * 0.72, h * 0.095), (rr_ * 0.46, h * 0.185), (0.0, h * 0.375)], SNOW, "noline", 14, True); o.location = (x, y, zz)
def cart():
    """ore cart, root on the rail tops"""
    r = _em("cart"); L_ = []; t = MB(); bm = bmesh.new()
    def shell(w0, l0, w1, l1, z0, z1, th=0.035):
        A = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; o0 = [bm.verts.new((sx * w0, sy * l0, z0)) for sx, sy in A]; o1 = [bm.verts.new((sx * w1, sy * l1, z1)) for sx, sy in A]; i1 = [bm.verts.new((sx * (w1 - th), sy * (l1 - th), z1)) for sx, sy in A]; i0 = [bm.verts.new((sx * (w0 - th), sy * (l0 - th), z0 + th)) for sx, sy in A]
        for k in range(4): j = (k + 1) % 4; bm.faces.new((o0[k], o0[j], o1[j], o1[k])); bm.faces.new((o1[k], o1[j], i1[j], i1[k])); bm.faces.new((i1[k], i1[j], i0[j], i0[k]))
        bm.faces.new(o0[::-1]); bm.faces.new(i0)
    shell(0.29, 0.38, 0.40, 0.48, 0.17, 0.56); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); L_.append(T.mesh_obj("cartb", bm, T.toon("cartm", "#c8553a", gloss=0.4), W, smooth=False))
    b = MB(); [b.box((0.86, 0.045, 0.055), (0, s * 0.475, 0.55)) for s in (-1, 1)]; [b.box((0.045, 0.98, 0.055), (s * 0.395, 0, 0.55)) for s in (-1, 1)]; b.box((0.50, 0.60, 0.07), (0, 0, 0.145)); L_.append(b.obj("cartt", IRONM, W))
    for sx in (-1, 1):
        for sy in (-1, 1): L_.append(T.cyl(f"cw{sx}{sy}", 0.105, 0.05, (sx * 0.25, sy * 0.22, 0.105), M["dark"], seg=20, rot=(0, math.pi / 2, 0))); L_.append(T.cyl(f"cwh{sx}{sy}", 0.05, 0.064, (sx * 0.25, sy * 0.22, 0.105), IRONM, seg=12, rot=(0, math.pi / 2, 0)))
    rr = random.Random(3); L_.append(T.ell("chf", (0.35, 0.43, 0.10), (0, 0, 0.53), G1, c="noline", seg=20, rings=10)); n = 0
    for (rad, cnt, z) in ((0.33, 13, 0.57), (0.21, 8, 0.65), (0.0, 1, 0.66)):
        for i in range(cnt): a = i * math.tau / cnt + n * 0.4; o = lump(f"cg{n}", rr.uniform(.10, .125), 100 + n, W); o.location = (rad * 0.84 * math.cos(a), rad * 1.18 * math.sin(a), z); o.rotation_euler = (0, 0, 0); n += 1; L_.append(o)
    for o in L_: o.parent = r
    r.location = (AX, 0.10, 0.11); return r
with group("mine"):
    mine(); CART = cart(); finish_uv()
    FLK = [T.mesh_obj(f"flk{i}", T.bm_sphere(0.016 + 0.006 * (i % 3), 8, 6), T.flat("flake", "#ffffff"), "noline") for i in range(34)]
for o in FLK: o.visible_shadow = False

# ------------------------------------------------ CAST
class Big(Act):
    def loc(s, p): return tuple(V(super().loc(p)) / s.ch.scale)
def robe_mat(n, c): return soft("rb_" + n, c, shade=(0.66, 0.56, 0.72), lo=0.0, hi=1.35, rim=0.2)
RDM = T.toon("rdm", "#ffffff", tex=tex_round("ch_rd", "#ffb21e", "#d9641a", "#3a86d8", "#2fa88a", "#7a2a18", ("#e2402c", "#ff8a4a")), ao=False, shadow=(0.7, 0.58, 0.66))
FANM = T.toon("fanm", "#ffffff", tex=tex_round("ch_fan", "#1d5f9e", "#f0b232", "#e9f4f6", "#7fd0d8", "#16264a", ("#e2402c", "#ff9a8a")), ao=False, shadow=(0.7, 0.62, 0.8))
def cap_brim(ch, front, back, side, k):
    """rolled black rim that follows the edge of a shell_hat"""
    from cast3d import _bvh
    bv = _bvh(); bm = bmesh.new(); rows = []; N = 48
    for i in range(N):
        th = math.tau * i / N; c = math.cos(th); z = (side + (front - side) * max(0, c) ** 0.8 + (back - side) * max(0, -c)) * RZ * k; d = V((math.sin(th), -c, 0)); h = bv.ray_cast(V((0, 0, z)), d)[0]; p_ = V((h.x, h.y, 0)); p_ += d * 0.008 + V((0, 0, z))
        rows.append([bm.verts.new(p_ + d * (0.012 * math.cos(t * math.tau / 6)) + V((0, 0, 0.016 * math.sin(t * math.tau / 6)))) for t in range(6)])
    for i in range(N): [bm.faces.new((rows[i][q], rows[(i + 1) % N][q], rows[(i + 1) % N][(q + 1) % 6], rows[i][(q + 1) % 6])) for q in range(6)]
    o = T.mesh_obj(f"{ch.name}_rim", bm, T.flat("limb_ink", INK), "noline"); o.parent = ch.head; o.visible_shadow = False
class Court:
    """a figure in a round-collared Ming robe with wide sleeves and a black gauze cap"""
    PIV, UP = 0.60, 0.168
    def __init__(s, name, col, seed, sc_=1.0, emperor=False, trim=None):
        s.a = Big(Char(name, shirt=col, hair="#241a22", hair_style="none", scale=sc_), seed); ch = s.ch = s.a.ch; s.n = name; s.emp = emperor; m = s.m = robe_mat(name, col); tm = robe_mat(name + "t", trim or T_mix(col)); s.sl = {}
        ch.torso.data.materials[0] = m
        for v in ch.torso.data.vertices: v.co.x *= 1.10; v.co.y *= 1.08
        for c in ch.torso.children:
            if c.type == "MESH":
                for v in c.data.vertices: v.co.x *= 1.10; v.co.y *= 1.08
        # belt with plaques, rank square or roundels on the chest
        bl = lathe(f"{name}_belt", [(.158, -.135), (.164, -.12), (.160, -.085), (.152, -.08)], T.flat("beltk", "#2a1c2c") if not emperor else soft("beltr", "#c8262c"), "noline", 32, True); bl.scale = (1, 0.86, 1); bl.parent = ch.torso
        for k in range(5): a = D2(-90 + (k - 2) * 26); o = T.box(f"{name}_pl{k}", (0.036, 0.010, 0.034), (0.163 * math.cos(a), 0.142 * math.sin(a), -0.108), soft("plaq", "#e9f2ee" if not emperor else "#e9f2ee"), c="noline"); o.rotation_euler = (0, 0, a + math.pi / 2); o.parent = ch.torso
        if emperor: s.roundel(ch.torso, (0, -0.128, 0.035), 0.066)
        else:
            q = T.box(f"{name}_sq", (0.125, 0.012, 0.115), (0, -0.127, 0.02), soft("sqn", "#24407a"), c="noline"); q.parent = ch.torso; q2 = T.box(f"{name}_sq2", (0.105, 0.012, 0.095), (0, -0.130, 0.02), soft("sqi", "#8fd0e8"), c="noline"); q2.parent = ch.torso
            for (x, z, w, h) in ((0, 0.012, 0.018, 0.016), (-0.016, 0.018, 0.022, 0.009), (0.016, 0.018, 0.022, 0.009)): e = T.ell(f"{name}_cr{x}", (w, 0.006, h), (x, -0.137, z + 0.006), soft("crane", "#ffffff"), c="noline", seg=12, rings=8); e.parent = ch.torso
        # sleeves
        for S in "LR":
            u = lathe(f"{name}_su{S}", [(0, -.02), (.040, -.02), (.046, .5), (.048, 1.0), (0, 1.0)], m, "noline", 16, True); f_ = lathe(f"{name}_sf{S}", [(0, -.06), (.044, -.05), (.054, .30), (.070, .62), (.078, .64), (.078, .72), (.071, .72), (.05, .58), (0, .56)], [m, tm], "noline", 20, True)
            for p in f_.data.polygons: p.material_index = 1 if min(f_.data.vertices[v].co.z for v in p.vertices) > 0.5 and max(math.hypot(*f_.data.vertices[v].co.xy) for v in p.vertices) < 0.0715 or min(f_.data.vertices[v].co.z for v in p.vertices) > 0.63 else 0
            j = T.mesh_obj(f"{name}_sj{S}", T.bm_sphere(0.047, 14, 10), m, "noline"); s.sl[S] = (u, f_, j)
            for o in s.sl[S]: o.parent = ch.root; _hull(o, 0.012, taper=0.0)
        if emperor: s.lap(tm)
        else:
            N = 48; prof = [(.128, .70), (.150, .60), (.165, .48), (.182, .30), (.202, .12), (.208, .10), (.216, .030), (.0, .030)]; bm = bmesh.new(); rows = []
            for i in range(N):
                a = math.tau * i / N; rows.append([bm.verts.new((r * (1 + 0.055 * math.cos(a * 9) * max(0, (0.62 - z)) / 0.6) * math.cos(a), r * 0.86 * (1 + 0.055 * math.cos(a * 9) * max(0, (0.62 - z)) / 0.6) * math.sin(a), z)) for r, z in prof])
            for i in range(N):
                for k in range(len(prof) - 1): f_ = bm.faces.new((rows[i][k], rows[(i + 1) % N][k], rows[(i + 1) % N][k + 1], rows[i][k + 1])) ; f_.material_index = 1 if k == 5 else 0
            bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{name}_skirt", bm, [m, tm], "chars"); o.parent = ch.root; _hull(o, 0.013, taper=0.2)
        # black gauze cap
        k = soft("gauze", "#2b2636", shade=(0.55, 0.5, 0.8), lo=0.0, hi=1.4, gloss=0.5); cap_brim(ch, 0.60, 0.0, 0.22, 1.055); shell_hat(ch, "cap", "#2b2636", 0.60, 0.0, 0.22, 1.055, gloss=0.4)
        d = T.mesh_obj(f"{name}_lobe", T.bm_sphere(1, 28, 16), k, "chars"); [setattr(v, "co", V((v.co.x * RX * 0.66, v.co.y * RY * 0.50, v.co.z * RZ * 0.62))) for v in d.data.vertices]; d.location = (0, 0.075, RZ * 0.92); _add(ch, d)
        for sx in (-1, 1):
            if emperor: break
            w = T.mesh_obj(f"{name}_wing{sx}", T.bm_sphere(1, 24, 12), k, "noline")
            for v in w.data.vertices: v.co = V((v.co.x * 0.118, v.co.y * 0.012, v.co.z * 0.034))
            w.location = (sx * (RX + 0.085), 0.10, RZ * 0.34); w.rotation_euler = (0, sx * 0.06, 0); _add(ch, w, 0.010)
        if emperor:
            g = soft("egold", "#f2a51e", shade=(0.7, 0.5, 0.45), gloss=0.9)
            for q, (x, z, r) in enumerate(((0, 0.80, .026), (-.055, .78, .015), (.055, .78, .015))): e = T.mesh_obj(f"{name}_jw{q}", T.bm_sphere(r, 16, 10), g if q else soft("ejade", "#e23a3a", gloss=0.8), "noline"); e.location = (x, -RY * 0.80, RZ * z); _add(ch, e, 0.007)
            d.scale = (1.08, 1.1, 1.22); d.location.z = RZ * 0.98
            for q in range(-2, 3): o = torus(f"{name}_rib{q}", 1, 0.045, (0, 0, 0), (0, math.pi / 2, 0), g, c="noline", seg=40, rs=6); c_ = math.sqrt(1 - (q * .36) ** 2); [setattr(v, "co", V((v.co.x * RZ * .63 * c_, v.co.y * RY * .51 * c_, v.co.z * 0.10))) for v in o.data.vertices]; o.location = (q * .36 * RX * .66, 0, 0); o.parent = d
    def roundel(s, par, loc, r, rot=(0, 0, 0)):
        """round gold and blue cloud medallion"""
        e = _em(s.n + f"_rd{len(bpy.data.objects)}"); e.parent = par; e.location = loc; e.rotation_euler = rot
        o = T.cyl(f"{s.n}_rdc{len(bpy.data.objects)}", r, 0.012, (0, 0, 0), RDM, c="noline", seg=32, rot=(math.pi / 2, 0, 0)); o.parent = e; face_uv(o)
    def lap(s, tm):
        """seated robe: from the waist over the knees down to the feet"""
        path = [(0.02, 0.70, .135, .115), (0.0, 0.63, .165, .125), (-0.10, 0.60, .19, .105), (-0.22, 0.575, .205, .098), (-0.305, 0.52, .215, .098), (-0.335, 0.42, .222, .092), (-0.350, 0.33, .235, .092), (-0.356, 0.295, .240, .094), (-0.362, 0.235, .248, .098)]
        N = 40; bm = bmesh.new(); rows = []
        for i, (y, z, hw, th) in enumerate(path):
            a, b = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]; d = V((0, b[0] - a[0], b[1] - a[1])).normalized(); n = d.cross(V((1, 0, 0))); k = max(0, i - 3) / 5
            rows.append([bm.verts.new(V((0, y, z)) + V((1, 0, 0)) * (hw * math.copysign(abs(math.cos(t)) ** 0.8, math.cos(t))) + n * (th * math.copysign(abs(math.sin(t)) ** 0.8, math.sin(t)) * (1 + 0.10 * k * math.cos(t * 9)))) for t in (math.tau * q / N for q in range(N))])
        for i in range(len(rows) - 1):
            for q in range(N): f_ = bm.faces.new((rows[i][q], rows[i][(q + 1) % N], rows[i + 1][(q + 1) % N], rows[i + 1][q])); f_.material_index = 1 if i == len(rows) - 2 else 0
        bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"{s.n}_lap", bm, [s.m, tm], "chars"); o.parent = s.ch.root; _hull(o, 0.014, taper=0.2)
        for x in (-0.115, 0.115): s.roundel(s.ch.root, (x, -0.441, 0.43), 0.062)
    def pose(s, f, expr="neutral", lean=0.0, armL=None, armR=None, **k):
        """bows from the hips"""
        ch = s.ch; ch.torso_base = V((0, -math.sin(lean) * s.UP, s.PIV + math.cos(lean) * s.UP)); k.setdefault("legs", ((0.075, -0.125, 0), (-0.075, -0.125, 0))); s.a.pose(f, expr, lean=lean, armL=armL, armR=armR, **k)
        Mt = ch.torso.matrix_basis
        for q in ("thighL", "shinL", "thighR", "shinR"): ch.seg[q].scale = (0, 0, 0)      # legs are inside the robe
        for q in ("kneeL", "kneeR"): ch.joint[q].scale = (0, 0, 0)
        for S, sx in (("L", 1), ("R", -1)):
            sh = Mt @ V((0.105 * sx, 0, 0.10)); e = ch.joint[f"elbow{S}"].location; h = ch.hand[S].location; u, f_, j = s.sl[S]; j.location = e
            for o, a, b in ((u, sh, e), (f_, e, h)): d = b - a; o.location = a; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.scale = (1, 1, d.length)
def T_mix(c): return kit.T and "#" + "".join(f"{int(int(c[i:i + 2], 16) * 0.55):02x}" for i in (1, 3, 5))

with group("mk"): mk = maker("mk", 1); PC = pencil("pc", "#ffc928", L=0.66, r=0.038, ol=0.011)
with group("court"):
    EMP = Court("emp", "#ffc814", 4, 1.28, True, trim="#e2701a"); OF = [Court("ofa", "#2f6fd8", 7, trim="#16357a"), Court("ofb", "#2fa866", 11, trim="#155a3a")]; FB = [Court("fba", "#b8344e", 14, trim="#5e1830"), Court("fbb", "#8a56c4", 19, trim="#43256e")]
    FAN = []
    for i in range(2):
        r = _em(f"fan{i}"); q = rod(f"fanp{i}", (0, 0, -0.62), (0, 0, 1.0), 0.016, tc("#8a2430"), c="noline"); q.parent = r; _hull(q, 0.4, taper=0.0)
        o = T.cyl(f"fand{i}", 0.34, 0.03, (0, 0, 1.22), FANM, c="noline", seg=48, rot=(math.pi / 2, 0, 0)); o.scale = (0.90, 1.12, 1); face_uv(o); o.parent = r; _hull(o, 0.014, taper=0.0)
        o = lathe(f"fanb{i}", [(0, .72), (.03, .72), (.05, .80), (.10, .86), (.07, .90), (0, .90)], GILT, "noline", 16, True); o.parent = r; _hull(o, 0.008, taper=0.0)
        FAN.append(r)
with group("miner"):
    MN = Act(Char("mn", shirt="#d9622b", hair="#6a4326", hair_style="none", moustache=True), 5); shell_hat(MN.ch, "fur", "#8a5a34", 0.66, -0.35, -0.05, 1.08); o = T.mesh_obj("mn_dome", T.bm_sphere(1, 32, 18), soft("furd", "#8a5a34", shade=(0.62, 0.60, 0.76), lo=0.0, hi=1.4, gloss=0.15), "chars"); [setattr(v, "co", V((v.co.x * RX * 0.98, v.co.y * RY * 0.98, max(-0.1, v.co.z) * RZ * 0.80))) for v in o.data.vertices]; o.location = (0, 0.005, RZ * 0.62); _add(MN.ch, o)
    fr = soft("furm", "#e6cda4", shade=(0.72, 0.62, 0.74)); bm = bmesh.new(); N = 72; rows = []
    o = torus("mn_furb", RX * 0.97, 0.040, (0, 0.012, RZ * 0.60), (-0.10, 0, 0), fr, c="chars", seg=40, rs=12)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); v.co.z *= 1.25; v.co *= 1 + 0.018 * math.sin(a * 17)
    _add(MN.ch, o)
    for s in (-1, 1): e = T.mesh_obj(f"mn_flap{s}", T.bm_sphere(1, 18, 12), fr, "chars"); [setattr(v, "co", V((v.co.x * 0.034, v.co.y * 0.075, v.co.z * 0.115))) for v in e.data.vertices]; e.location = (s * RX * 1.02, 0.035, RZ * 0.02); _add(MN.ch, e)
    sc_ = torus("mn_scarf", 0.118, 0.036, (0, -0.005, 0.135), (0.10, 0, 0), soft("scarf", "#2f9a94"), c="noline", seg=32, rs=10); sc_.parent = MN.ch.torso; _hull(sc_, 0.011, taper=0.0)
    bt = lathe("mn_blt", [(.134, -.11), (.142, -.10), (.140, -.065), (.130, -.06)], T.flat("beltk", "#2a1c2c"), "noline", 28, True); bt.scale = (1, 0.86, 1); bt.parent = MN.ch.torso
    BIG = lump("bigl", 0.27, 77, "noline", ol=0.013); PIT = [lump(f"pit{i}", 0.06 + 0.02 * (i % 3), 140 + i, W) for i in range(11)]
    for i, o in enumerate(PIT): a = i * math.tau / 11; o.location = (-0.42 + 0.36 * math.cos(a), -0.38 + 0.24 * math.sin(a), 0.035)
for o in GR["court"]:      # the court is seen from afar: its own dark hulls are outline enough (Freestyle needs two line sets per character)
    if o.name in T.coll("chars").objects: T.coll("chars").objects.unlink(o); T.link(o, "noline")
STAR = [star(f"tw{i}", "#ffffff") for i in range(4)]; SW = [drop(f"sw{i}", "#8fd0ff", 1.9) for i in range(4)]; PF = puffs(8)
for o in PF: o.visible_shadow = False
def ray_mat():
    """gold light that fades with the distance from the centre"""
    m = bpy.data.materials.new("raym"); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; [N.remove(n) for n in list(N)]
    out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = T.hexrgb("#fff3d2"); em.inputs["Strength"].default_value = 1.0; tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); tc_ = N.new("ShaderNodeTexCoord"); ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; mr = N.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 0.1; mr.inputs["From Max"].default_value = 1.85; mr.inputs["To Min"].default_value = 0.62; mr.inputs["To Max"].default_value = 0.0; L.new(tc_.outputs["Object"], ln.inputs[0]); L.new(ln.outputs["Value"], mr.inputs["Value"]); ge = N.new("ShaderNodeNewGeometry"); sx = N.new("ShaderNodeSeparateXYZ"); fl = N.new("ShaderNodeMapRange"); fl.inputs["From Min"].default_value = 0.08; fl.inputs["From Max"].default_value = 0.85; mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"      # and dies out above the floor
    L.new(ge.outputs["Position"], sx.inputs[0]); L.new(sx.outputs["Z"], fl.inputs["Value"]); L.new(mr.outputs[0], mu.inputs[0]); L.new(fl.outputs[0], mu.inputs[1]); L.new(mu.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); m.surface_render_method = "BLENDED"; return m
cv = bpy.data.hair_curves.new("rays")      # curves, not a mesh: Freestyle does not see them, so the ink of the palace is not cut up by the rays
cv.add_curves([2] * 14); _pt, _rd = [], []
for i in range(14): a = (i + 0.5) * math.tau / 14; _pt += [0.20 * math.sin(a), 0, 0.20 * math.cos(a), 5 * math.sin(a), 0, 5 * math.cos(a)]; _rd += [0.20 * 0.105, 5 * 0.105]
cv.position_data.foreach_set("vector", _pt); cv.attributes.new("radius", "FLOAT", "POINT") if "radius" not in cv.attributes else None; cv.attributes["radius"].data.foreach_set("value", _rd); cv.materials.append(ray_mat())
sc.render.hair_type = "STRIP"; RAY = bpy.data.objects.new("rays", cv); T.link(RAY, "noline")
try: RAY.visible_shadow = False
except Exception: pass

# ------------------------------------------------ ACTING
def tw(i, p, s, rot=0.0): o = STAR[i]; o.location = p; o.scale = (s, s, s); o.rotation_euler = (0, rot, cam.rotation_euler.z)
def pulse(f, f0, n): u = (f - f0) / n; return math.sin(math.pi * u) if 0 < u < 1 else 0.0
SEAT = ZT + 0.28 + 0.47
def anim_court(f, idle=False):
    y0 = 4.36; g = (lambda a, b: 0.0) if idle else (lambda a, n: ss((f - a) / n)); br = 0.004 * math.sin(f * 0.09)
    EMP.a.at(0, y0, 0, SEAT - 0.56 * 1.28); lift = g(F_YEL - 5, 11) * (1 - g(F_BOW + 24, 12)); nod = g(F_BOW + 8, 8) * (1 - g(F_BOW + 24, 10))
    ex = "smile" if f < F_YEL or idle else "smug" if f < F_BOW + 6 else "happy" if f < F_BOW + 30 else "smile"
    kn = V((0.20, -0.25, 0.70)); up = V((0.34, -0.11, 1.03 + 0.012 * math.sin(f * 0.2)))
    EMP.pose(f, ex, armL=tuple(kn.lerp(up, lift)), armR=(-0.20, -0.25, 0.70), legs=((0.085, -0.36, 0.205), (-0.085, -0.36, 0.205)), head_nod=0.02 + 0.15 * nod, head_tilt=0.05 * lift, look=0)
    for i, (o, s) in enumerate(zip(OF, (-1, 1))):
        t0 = F_BOW - 6 + 4 * i; b = eo((f - t0) / 15, 3) * (0 if idle else 1); b *= 1 - 0.0 * ss((f - F_BOW - 40) / 12); x = s * 0.94; o.a.at(x, 3.05, -72 * s, ZT); ho = V((0.030, -0.26, 0.80)); hb = V((0.030, -0.40, 0.66)); h = ho.lerp(hb, b)
        o.pose(f, ("smile" if f < t0 else "happy") if not idle else "smile", lean=0.06 + 0.60 * b + 0.02 * math.sin(f * 0.13 + i) * b, armL=(0.030, h.y, h.z), armR=(-0.030, h.y, h.z), head_nod=0.22 * b, look=0)
    for i, (o, s) in enumerate(zip(FB, (-1, 1))):
        b = eo((f - F_BOW + 1 - 3 * i) / 14, 3) * (0 if idle else 1); x = s * 1.16; o.a.at(x, 4.10, -12 * s, ZT); p = V((x - s * 0.15, 3.86, ZT + 0.62)); sw = 0.02 * math.sin(f * 0.07 + i)
        FAN[i].location = p; FAN[i].rotation_euler = (0, sw - s * 0.07, 0); q = FAN[i].rotation_euler.to_matrix()
        o.pose(f, "smile", lean=0.05 + 0.16 * b, head_nod=0.26 * b, armL=p + q @ V((0, 0, 0.16 if s < 0 else 0.02)) + V((0, 0.02, 0)), armR=p + q @ V((0, 0, 0.02 if s < 0 else 0.16)) + V((0, 0.02, 0)))
def anim_maker_a(f):
    k = eo((f - F0 - 5) / 7, 3); b = pulse(f, F0 + 3, 12); wob = 0.014 * math.sin((f - F0) * 0.33) * k; mk.at(0.10, -2.3, 4)
    hR = V((-0.19, -0.05, 0.58)).lerp(V((-0.40, -0.17, 0.86 + wob)), k); hL = V((0.18, 0.0, 0.55)).lerp(V((0.40, -0.17, 0.84 + wob)), k)
    mk.pose(f, "confused", nb=True, armL=tuple(hL), armR=tuple(hR), head_tilt=0.13 * k * math.cos((f - F0) * 0.09), bob=0.022 * k - 0.03 * b * 0, look=0)
    w = mk.ch.hand_world("R"); hold(PC, w + V((-0.045, -0.02, 0.12)), V((-0.32, 0.0, 1.0)), rib_face())
def anim_maker_d(f):
    mk.at(0.0, -2.3, 0); a = ss((f - F_MK + 6) / 12); k = eo((f - F_UP + 3) / 7, 3) if f > F_UP - 3 else 0.0; ant = pulse(f, F_UP - 12, 11); tap = 0.018 * abs(math.sin((f - F_MK) * 0.24)) * (1 - k)
    pr = V((-0.255, -0.27, 0.70 + tap - 0.05 * ant)); up = V((-0.40, -0.12, 1.10 + 0.008 * math.sin(f * 0.3))); h = pr.lerp(up, k); hL = V((0.20, -0.22, 0.60)).lerp(V((0.20, -0.02, 0.62)), k)
    pt = V((-0.05, -0.31, 0.80 + 0.03 * math.sin((f - F_MK) * 0.24))); m = ss((f - F_MK - 2) / 9) * (1 - ss((f - F_UP + 12) / 8)); hL = hL.lerp(pt, m)
    mk.pose(f, "smile" if f < F_UP - 12 else "grin" if f < F_UP - 2 else "smug", nb=f > F_UP - 4, armR=tuple(h), armL=tuple(hL), look=-1 if f < F_UP - 6 else 0, head_yaw=-0.10 * (1 - k), head_nod=0.08 * (1 - k) - 0.03 * k, head_tilt=0.05 * math.sin(f * 0.11) + 0.07 * k, bob=0.014 * k - 0.03 * ant)
    w = mk.ch.hand_world("R"); d = V((-0.30, -0.05, 1)).lerp(V((-0.06, -0.05, 1.0)), k); d.normalize(); hold(PC, w + d * 0.15 + V((0, -0.022, 0)), d, rib_face())
    if k > 0:
        c = w + d * 0.15; RAY.scale = (k,) * 3; RAY.location = V((c.x, -1.35, c.z + 0.10)); RAY.rotation_euler = (0, (f - F_UP) * 0.012, 0)
        for i, (dx, dz, t) in enumerate(((-0.12, 0.30, 0), (0.10, 0.20, 7), (-0.12, 0.0, 13))): s = 0.075 * abs(math.sin((f - F_UP - t) * 0.16)) * k if f > F_UP + t else 0; tw(i, c + V((dx, -0.06, dz)), s, f * 0.03)
def anim_mine(f):
    X0, Y0 = -0.42, -0.02; g = ss((f - F_HEAVE + 4) / 13); tr = 0.006 * math.sin(f * 2.2) * (1 - ss((f - F_HEAVE - 22) / 6)) * (f > F_MINE + 5); sw = ss((f - F_DROP + 18) / 14); dn = min(1.0, max(0.0, (f - F_DROP + 4) / 4)) ** 2; rel = eo((f - F_DROP) / 9, 3)
    lo = V((X0, Y0 - 0.36, 0.20)); hi = V((X0, Y0 - 0.37, 0.66 + 0.03 * pulse(f, F_HEAVE + 14, 10))); q = lo.lerp(hi, g) + V((tr, 0, 0)); ov = V((AX - 0.13, -0.10, 1.12)); rest = V((AX - 0.10, -0.05, 0.99))
    if f >= F_DROP - 18: q = V((lerp(q.x, ov.x, sw), lerp(q.y, ov.y - 0.10 * math.sin(math.pi * sw), sw), lerp(q.z, ov.z, sw ** 1.25)))
    if f >= F_DROP - 4: q = ov.lerp(rest, dn)
    sq = 0.02 * math.exp(-max(0, f - F_DROP) / 4) * math.sin((f - F_DROP) * 1.3) if f >= F_DROP else 0; BIG.location = q + V((0, 0, sq)); BIG.rotation_euler = (0.15 * (1 - g), 0.10 * tr * 30 + 0.35 * sw, 0.5 * sw)
    CART.location = (AX, 0.10, 0.11 + sq * 0.35); cr = 1 - ss((f - F_HEAVE + 3) / 13); stp = ss((f - F_DROP + 18) / 12); x = X0 + 0.40 * stp; yaw = 36 * stp * (1 - 0.65 * rel)
    # two steps toward the cart
    fa = ss((f - F_DROP + 18) / 7); fb_ = ss((f - F_DROP + 11) / 7); MN.at(x, Y0, yaw); wl = lambda wx, wy, l: tuple(V(MN.loc(V((wx, wy, 0)))) + V((0, 0, l)))
    fl = wl(lerp(X0 + 0.14, X0 + 0.40 + 0.11, fa), Y0 + lerp(0, 0.05, fa), 0.05 * math.sin(math.pi * fa)); frr = wl(lerp(X0 - 0.14, X0 + 0.40 - 0.10, fb_), Y0 - 0.02 * fb_, 0.05 * math.sin(math.pi * fb_))
    c = BIG.location; ax = V((math.cos(D2(yaw)), math.sin(D2(yaw)), 0)); hl, hr = c + ax * 0.262 + V((0, 0.08, 0.05)), c - ax * 0.262 + V((0, 0.08, 0.05)); cel = 0.03 * math.sin(f * 0.45); up = rel if f >= F_DROP else 0
    wv = lambda p, l: V(MN.loc(p)).lerp(V((0.36 * l, -0.06, 0.98 + l * cel)), up)
    ex = "nervous" if f < F_HEAVE + 8 else "smile" if f < F_DROP - 18 else "nervous" if f < F_DROP else "laugh" if f < F_DROP + 11 else "smile"
    hop = 0.05 * abs(math.sin((f - F_DROP) * 0.30)) * up * (1 - ss((f - F_DROP - 22) / 8))
    MN.pose(f, ex, nb=True, armL=tuple(V(MN.loc(hl)).lerp(V(MN.loc(c + V((-0.20, -0.05, 0.17 + 0.03 * abs(math.sin(f * 0.35)))))), up)), armR=tuple(wv(hr, -1)), legs=(fl, frr), bob=-0.27 * cr + hop * 0.5, lean=0.52 * cr - 0.14 * g * (1 - sw) + 0.10 * sw * (1 - up), head_nod=-0.42 * cr, head_tilt=0.03 * math.sin(f * 0.9) * (1 - g), breathe=False, poles={"L": (0.4, 0.15, -0.3), "R": (-0.4, 0.15, -0.3)})
    for i, o in enumerate(SW):
        o.scale = (0, 0, 0)
        if F_HEAVE - 6 <= f < F_HEAVE + 26:
            u = ((f - F_HEAVE + 6 - i * 4) % 16) / 16; sd = 1 if i % 2 else -1
            if f >= F_HEAVE - 6 + i * 4: o.scale = (1.1 * (1 - 0.5 * u),) * 3; o.location = MN.ch.head.matrix_world @ V((sd * (0.30 + 0.13 * u), -0.05, 0.02 + 0.16 * math.sin(math.pi * min(1, u * 0.9)) - 0.22 * u * u)); o.rotation_euler = (0, -sd * 0.7 * (1 - u), 0)
    pose_puffs(PF, V((AX - 0.1, -0.35, 0.80)), 0.30, (f - F_DROP) / 13)
    for i, (dx, dz, t) in enumerate(((-0.10, 0.12, 0), (0.10, 0.03, 8), (-0.02, 0.17, 17))):
        s = 0.095 * max(0, math.sin((f - F_HEAVE - 14 - t) * 0.15)) if f > F_HEAVE + 14 + t else 0; tw(i, BIG.location + V((dx * 1.4, -0.30, dz * 1.3)), s * 1.25, f * 0.02)
    for i, o in enumerate(FLK): u = ((f * (0.0045 + 0.0012 * (i % 3)) + i * 0.137) % 1); o.location = (-2.4 + 4.8 * ((i * 0.618) % 1) + 0.18 * math.sin(f * 0.05 + i), -2.2 + 4.0 * ((i * 0.381) % 1), 3.4 - 3.4 * u); o.scale = (min(1, 8 * u, 8 * (1 - u)),) * 3
def anim(f):
    sh = 0 if f < F_EMP else 1 if f < F_MINE else 2 if f < F_MK else 3
    pal = sh != 2; show("pal", pal); show("court", pal); show("mk", sh in (0, 3)); show("mine", sh == 2); show("miner", sh == 2)
    for o in (*STAR, *SW, *PF, RAY): o.scale = (0, 0, 0)
    if pal:
        anim_court(f, sh != 1)
        for o in SMK[1::2]: o.hide_render = sh == 3      # clear space behind the raised pencil
        for r, p in LAN: r.rotation_euler = (0.03 * math.sin(f * 0.06 + p), 0.05 * math.sin(f * 0.05 + p), 0)
        for i, o in enumerate(SMK): u = (f * 0.007 + (i // 2) / 12) % 1; s = -1 if i % 2 else 1; o.location = (s * 2.35 + 0.12 * math.sin(u * 7 + i) + 0.25 * u, 2.5, ZT + 0.85 + 1.5 * u); k = (0.055 + 0.13 * u) * min(1, (1 - u) * 2.2); o.scale = (k, k, k)
    if sh == 0: anim_maker_a(f)
    elif sh == 2: anim_mine(f)
    elif sh == 3: anim_maker_d(f)
    cams(f, [(F0 - 8, 0, F_EMP, (-0.62, -5.75, 0.85), (-0.14, -2.0, 1.44), 62, (-0.42, -5.25, 0.92), (-0.08, -2.0, 1.48), 61, -1.0, 4.0, V((0, -2.3, 1.1)), 0.2),
             (F_EMP, 0, F_MINE, (0.50, -3.2, 1.98), (0.0, 4.0, 1.98), 50, (-0.22, -2.55, 2.10), (0.0, 4.1, 1.98), 50, 0.6, 5.0, V((0, 3.7, 2.1)), 0.2),
             (F_YEL - 4, 26, F_MINE, (0.08, -2.15, 2.02), (0.0, 4.1, 1.93), 47.5, (0.0, -1.85, 2.06), (0.0, 4.1, 1.93), 47.5, 0.6, 5.0, V((0, 4.0, 2.1)), 0.2),
             (F_MINE, 0, F_MK, (-0.45, -4.05, 1.25), (0.08, 0, 1.02), 53, (0.14, -3.50, 1.36), (0.17, 0, 1.03), 53, -1.0, 5.0, V((0, -0.1, 0.8)), 0.2),
             (F_MK, 0, F1, (0.55, -5.25, 0.84), (-0.05, -2.2, 1.30), 56, (-0.05, -4.70, 0.76), (-0.12, -2.2, 1.36), 54, 1.0, 4.5, V((0, -2.3, 1.1)), 0.2)])
KICKS.append((F_DROP, 0.25))
if __name__ == "__main__": run(anim)
