# "Why are manhole covers round?" - the city street: 0-63 the hook, 678-811 rolling the lid away. Road top is z = 0, sidewalks are 0.12 higher.
import os; os.environ["BLIGHT"] = "day"; os.environ.setdefault("SAMPLES", "5")    # 5 looks the same as 8 here and keeps a frame under 90 s
from common import *
from cast3d import _em, _p, _hull, _add
from PIL import Image, ImageDraw

PO.P["vig"] = 0.05                         # no round light pool on the road; same as the cutaway scene
G_ = 0.12                                   # kerb height
CX, CY = 0.0, -5.9                          # the hole
S_ = 0.70; R = S_ / 2; TH = 0.075           # the lid
NY, SY = 1.6, -12.6                         # facade planes
MINE = "/tmp/street_tex"; os.makedirs(MINE, exist_ok=True)
def tex(name, im): p = os.path.join(MINE, f"st_{name}_{os.getpid()}.png"); im.save(p); return p
def K(f, keys):
    """smooth keyed value: ((frame, value), ...)"""
    if f <= keys[0][0]: return keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]):
        if f <= b: return x + (y - x) * ss((f - a) / (b - a))
    return keys[-1][1]

# ------------------------------------------------ road with a real hole
def road():
    ro = R + 0.075; h = 0.62; xs = [XN, CX - h, CX + h, XF]; ys = [-10.2, CY - h, CY + h, -2.7]
    bm = bmesh.new(); g = {(i, j): bm.verts.new((x, y, 0)) for i, x in enumerate(xs) for j, y in enumerate(ys)}
    for i in range(3):
        for j in range(3):
            if (i, j) != (1, 1): bm.faces.new((g[i, j], g[i + 1, j], g[i + 1, j + 1], g[i, j + 1]))
    n = 48; c = [bm.verts.new((CX + ro * math.cos(2 * math.pi * (k + .5) / n), CY + ro * math.sin(2 * math.pi * (k + .5) / n), 0)) for k in range(n)]
    cor = [g[2, 2], g[1, 2], g[1, 1], g[2, 1]]
    for k in range(n):
        q = int((k + 0.75) // (n / 4)) % 4; q2 = int((k + 1.75) // (n / 4)) % 4
        bm.faces.new((c[k], cor[q], c[(k + 1) % n])) if q == q2 else bm.faces.new((c[k], cor[q], cor[q2], c[(k + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
    if sum(f.normal.z for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    o = T.mesh_obj("road", bm, T.toon("st_road", "#ffffff", tex=P.asphalt("st_road", "#6d6a7c", seed=14)), "noline", smooth=False); T.uv_box(o, 3.0)
def lathe(name, prof, mat, n=48, c=W):
    bm = bmesh.new(); rg = [[bm.verts.new((r_ * math.cos(2 * math.pi * k / n), r_ * math.sin(2 * math.pi * k / n), z)) for k in range(n)] for r_, z in prof]
    for a, b in zip(rg, rg[1:]):
        for k in range(n): bm.faces.new((a[k], b[k], b[(k + 1) % n], a[(k + 1) % n]))
    o = T.mesh_obj(name, bm, mat, c, smooth=False); return o
road()
ro = R + 0.075
rg = lathe("ring", [(ro + .004, -0.05), (ro, 0.014), (R + 0.012, 0.014), (R + 0.012, -0.090), (R - 0.045, -0.090), (R - 0.045, -0.17), (R - 0.02, -0.17)], IRON2); rg.location = (CX, CY, 0)
for p in rg.data.polygons: p.flip()
sh = lathe("shaft", [(R - 0.02, -0.16), (R - 0.02, -2.6), (0.001, -2.6)], T.toon("st_shaft", "#7a4a40", ao=False), c="noline"); sh.location = (CX, CY, 0)
for p in sh.data.polygons: p.flip()
YEL = T.flat("st_yel", "#f5c52e", 0.95); WHT = T.flat("st_wht", "#eeeae0", 0.92)
def paint_quad(name, x, y, w, d, mat, c=FAR, yaw=0):
    o = T.box(name, (w, d, 0.004), (x, y, 0.004), mat, c=c); o.rotation_euler = (0, 0, yaw); return o
for k, yy in enumerate((-6.86, -7.02)): paint_quad(f"mid{k}", 25, yy, 130, 0.075, YEL, "noline")
paint_quad("edge", 25, -4.62, 130, 0.09, WHT, "noline")
for i in range(8): paint_quad(f"zeb{i}", 13.0, -3.3 - i * 0.92, 2.6, 0.5, WHT, "noline")

# ------------------------------------------------ everything on the sidewalks is built at z = 0 and lifted by the kerb height
BEFORE = set(bpy.data.objects)
PAVE = T.toon("st_pave", "#ffffff", tex=P.tiles("st_pave", "#cfc6ba", "#8d857c", 5, seed=23))
for y0, y1, c, nm in ((-2.72, NY, W, "swN"), (SY, -10.18, FAR, "swS")):
    o = T.box(nm, (XF - XN, y1 - y0, 0.14), ((XN + XF) / 2, (y0 + y1) / 2, -0.07), PAVE, c=c); T.uv_box(o, 2.4)
T.box("kbN", (XF - XN, 0.2, 0.15), ((XN + XF) / 2, -2.80, -0.065), M["curb"]); T.box("kbS", (XF - XN, 0.2, 0.15), ((XN + XF) / 2, -10.12, -0.065), M["curb"], c=FAR)
SHOPS = [  # sign, wall kind + colour, trim, shopfront colour, sign bg / fg, width, height
    ("BOOKS", "b", "#c65a3e", "#f6ead2", "#1f5f6b", "#1f5f6b", "#ffe9b8", 5.2, 7.7), ("FLOWERS", "p", "#f0c65a", "#fff6e2", "#2f8a5a", "#2f8a5a", "#fff3d6", 4.6, 7.7),
    ("PIZZA", "p", "#6fb7b0", "#fff6e2", "#c23a30", "#c23a30", "#fff0c8", 5.4, 7.7), ("TOYS", "b", "#5b6fa8", "#f3ead8", "#e0912e", "#e0912e", "#fff6e2", 4.8, 9.9),
    ("BAKERY", "p", "#f09a7a", "#fff2df", "#6a3f6f", "#6a3f6f", "#ffe3a8", 5.0, 7.7), ("MUSIC", "b", "#8a4a5a", "#f3e2c8", "#2c3f78", "#2c3f78", "#ffd75a", 5.4, 9.9),
    ("CAFE", "p", "#e8dcc0", "#5a4438", "#7a4a2c", "#7a4a2c", "#fbe9c6", 4.6, 9.9), ("SHOES", "b", "#c07a5c", "#fff6e2", "#b03a5a", "#b03a5a", "#fff0dc", 5.2, 9.9)]
SM = {}
def shop_mats(i):
    if i not in SM:
        s, kd, col, trm, fr, bg, fg, *_ = SHOPS[i]; n = f"st{i}"
        wall = T.toon(n + "w", "#ffffff", tex=P.brick(n + "w", col, "#5a3430", seed=70 + i, size=512) if kd == "b" else P.plaster(n + "w", col, seed=80 + i, cracks=2, patches=0, courses=8 if i % 2 else 0))
        SM[i] = dict(wall=wall, trim=T.toon(n + "t", trm), front=T.toon(n + "f", fr, gloss=0.2), sign=emit_tex(n + "s", P.sign(n + "s", s, bg=bg, fg=fg)), awn=T.toon(n + "a", "#ffffff", tex=P.awning(n + "a", (fr, "#fbf4e6"))))
    return SM[i]
def tank(x, y, z, c):
    T.cyl(f"tk{x:.0f}{y:.0f}", 0.85, 1.7, (x, y, z + 1.9), M["bench"], c=c, seg=18); T.cyl(f"tkr{x:.0f}{y:.0f}", 0.98, 0.7, (x, y, z + 3.1), M["dark"], c=c, seg=18, r2=0.05)
    for a in (-.55, .55):
        for b in (-.55, .55): T.box(f"tkl{x:.0f}{y:.0f}{a}{b}", (0.1, 0.1, 1.2), (x + a, y + b, z + 0.5), M["dark"], c=c)
def shop(x0, i, side, n):
    q = SHOPS[i % 8]; m = shop_mats(i % 8); w, h = q[7], q[8]; x1 = x0 + w; xm = x0 + w / 2; y = NY if side > 0 else SY; o = -side
    c = W if side > 0 and -4 < x0 < 5.5 else FAR; tag = f"_{n}"
    facade(x0, x1, h, m["wall"], y=y, c=c, depth=6.0, scale_uv=2.2)
    tr, fr, gl, gw, dk = MB(), MB(), MB(), MB(), MB()
    tr.box((w + 0.16, 0.5, 0.22), (xm, y + o * .2, h)); tr.box((w, 0.3, 0.16), (xm, y + o * .12, h - .22))
    for k in range(int(w / 0.55)): tr.box((0.16, 0.34, 0.18), (x0 + .3 + k * .55, y + o * .14, h - .38))
    tr.box((w, .22, .14), (xm, y + o * .1, 3.28))
    nw = 3; fl = 0
    for z in np.arange(4.35, h - .9, 2.2):
        for k in range(nw):
            xw = x0 + (k + .5) * w / nw; window3d(tr, gl, xw, y, z, 0.86, 1.32, side, hood=(i + fl) % 2 == 0)
        tr.box((w, .1, .08), (xm, y + o * .05, z + 1.1)); fl += 1
    # shop front: panels, big glass with bars, recessed door, fascia
    fr.box((w - .1, .16, .42), (xm, y + o * .08, .21)); fr.box((w - .1, .20, .62), (xm, y + o * .1, 2.92))
    dx = x0 + .85 if i % 2 else x1 - .85
    for xe in (x0 + .13, x1 - .13, dx - .58, dx + .58): fr.box((.2, .2, 2.6), (xe, y + o * .1, 1.3))
    ga, gb = (dx + .68, x1 - .23) if i % 2 else (x0 + .23, dx - .68); gw.box((gb - ga, .04, 2.1), ((ga + gb) / 2, y + o * .03, 1.5))
    for k in range(1, 3): fr.box((.07, .1, 2.1), (ga + (gb - ga) * k / 3, y + o * .06, 1.5))
    fr.box((gb - ga, .1, .07), ((ga + gb) / 2, y + o * .06, 2.05))
    dk.box((.96, .03, 2.5), (dx, y + o * .02, 1.25)); fr.box((.8, .07, .5), (dx, y + o * .05, .35)); fr.box((.12, .07, 2.0), (dx - .34, y + o * .05, 1.1)); fr.box((.12, .07, 2.0), (dx + .34, y + o * .05, 1.1)); fr.box((.8, .07, .14), (dx, y + o * .05, 2.12))
    gl.box((.56, .03, 1.5), (dx, y + o * .045, 1.3))
    if q[1] == "b":                                       # fire escape on the brick houses
        for z in np.arange(3.6, h - 1.4, 2.2):
            dk.box((2.6, .75, .05), (xm, y + o * .42, z)); dk.box((2.6, .04, .04), (xm, y + o * .78, z + .62)); dk.box((2.6, .04, .04), (xm, y + o * .78, z + .32))
            for k in range(9): dk.box((.03, .03, .62), (xm - 1.3 + k * .325, y + o * .78, z + .31))
            if z + 2.2 < h - 1.4: dk.beam((xm - .9, z), (xm + .7, z + 2.2), .06, .3, y + o * .45)
    tr.obj("tr" + tag, m["trim"], c); fr.obj("fr" + tag, m["front"], c); dk.obj("dk" + tag, M["dark"], c)
    gl.obj("gl" + tag, glass_mat(("blue", "teal")[i % 2], (2, 2), i), c, "plane"); gw.obj("gw" + tag, glass_mat("warm", (3, 1), i), c, "plane")
    b = T.box("sg" + tag, (w * .62, .08, .62 * 1.0), (xm, y + o * .24, 2.95), m["sign"], c=c); uvplane(b)
    if i % 3 != 2:
        a = T.box("aw" + tag, (w * .92, 1.25, .05), (xm, y + o * .72, 2.42), m["awn"], c=c, rot=(math.radians(-20 * side), 0, 0)); uvplane(a)
        v = T.box("av" + tag, (w * .92, .04, .2), (xm, y + o * 1.3, 2.12), m["awn"], c=c); uvplane(v)
    if n % 3 == 1: tank(xm, y - o * 2.4, h, c)
    else: T.box("ac" + tag, (1.1, .9, .8), (xm + .6, y - o * 1.8, h + .4), M["metal"], c=c)
    return x1
x = -8.6 - 9.8; n = 0
for i in (3, 6, 5, 1, 0, 2, 4, 7, 3, 6, 1, 5, 0, 2, 7, 4, 3): x = shop(x, i, 1, n); n += 1
x = 1.0
for i in (6, 4, 7, 2, 1, 3, 5, 0, 7, 6, 2, 4, 1): x = shop(x, i, -1, n); n += 1

def lamp2(name, x, y, s=1, c=FAR):
    m = tc("#3f5a63"); T.cyl(name + "b", .11, .5, (x, y, .25), m, c=c, seg=12); T.cyl(name + "p", .05, 4.6, (x, y, 2.3), m, c=c, seg=12, r2=.035)
    rod(name + "a", (x, y, 4.5), (x, y - 1.1 * s, 4.85), .03, m, c=c); T.box(name + "h", (.24, .5, .09), (x, y - 1.3 * s, 4.87), m, c=c); T.box(name + "g", (.18, .4, .03), (x, y - 1.3 * s, 4.81), M["lampg"], c=c)
def tlight(x, y, s=1, c=FAR):
    m = tc("#39434f"); T.cyl(f"tl{y}", .06, 3.6, (x, y, 1.8), m, c=c, seg=12); T.box(f"tlb{y}", (.24, .3, .82), (x - .12, y - .02, 3.15), tc("#f0b32e"), c=c)
    for k, col in enumerate(("#ff4a3d", "#5a4a20", "#1f4a30")): T.ell(f"tlg{y}{k}", (.05, .10, .10), (x - .25, y - .02, 3.40 - .25 * k), T.flat("tl" + col, col, 1.3 if k == 0 else 1), c=c, seg=14, rings=8)
def cafe(x, y, col, c=FAR):
    T.cyl(f"ct{x}", .38, .04, (x, y, .72), M["trim"], c=c, seg=20); T.cyl(f"cs{x}", .03, 2.2, (x, y, 1.1), M["dark"], c=c, seg=8); T.cyl(f"cu{x}", 1.0, .42, (x, y, 2.3), tc(col), c=c, seg=8, r2=.04)
    for s in (-.65, .65): T.cyl(f"st{x}{s}", .19, .05, (x + s, y, .45), tc("#d9a441"), c=c, seg=16); T.cyl(f"sl{x}{s}", .03, .44, (x + s, y, .22), M["dark"], c=c, seg=8)
def meter(x, y=-2.35, c=FAR): T.cyl(f"mt{x}", .03, 1.05, (x, y, .52), M["metal"], c=c, seg=10); T.box(f"mh{x}", (.13, .16, .26), (x, y, 1.15), tc("#2f5f7a"), c=c); T.ell(f"mc{x}", (.066, .08, .08), (x, y, 1.28), tc("#2f5f7a"), c=c, seg=12, rings=8)
for k, xx in enumerate((3.4, 9.6, 16.8, 23.6, 30.4, 38, 46)): tree(f"tN{k}", xx, -1.95, 2.7, c=FAR, r=1.05, seed=3 + k)
for k, xx in enumerate((8.0, 17.0, 24.0, 31.0, 39.0, 48.0)): tree(f"tS{k}", xx, -11.0, 2.7, c=FAR, r=1.05, seed=23 + k)
for k, xx in enumerate((-5.4, 6.6, 20.2, 34.0, 50)): lamp2(f"lN{k}", xx, -2.3)
for k, xx in enumerate((12.0, 27.5, 43.0)): lamp2(f"lS{k}", xx, -10.6, -1)
tlight(11.2, -2.35); tlight(11.2, -10.55)
cafe(6.0, -.5, "#e8584a"); cafe(8.0, -.3, "#f4b63a"); cafe(13.6, -.4, "#3f9a8a")
for xx in (1.9, 5.2, 7.8, 14.6): meter(xx)
hydrant("hy", 4.6, -2.25, c=FAR); bench("bn", 1.0, .75, c=FAR, yaw=math.pi)
planter("p0", -1.4, .95, flowers="#f2a0c0"); planter("p1", 2.4, 1.0, c=FAR, flowers="#f6d24a"); planter("p2", 5.0, 1.0, c=FAR, flowers="#e8584a")
for sx in (-.18, .18): T.box(f"mleg{sx}", (.06, .3, .24), (-.4 + sx, -2.2, .12), M["dark"])
mailbox = lambda: prism("mail", [(-.25, .22), (.25, .22)] + [(.25 * math.cos(math.pi * i / 14), 1.02 + .25 * math.sin(math.pi * i / 14)) for i in range(15)], .45, tc("#2f62b0"), W, 0)
T.box("mslot", (.3, .02, .05), (-.4, -2.435, 1.0), M["dark"], c="noline")
bpy.context.view_layer.update()
for o in set(bpy.data.objects) - BEFORE:
    if o.parent is None: o.location.z += G_

# ------------------------------------------------ end of the street: city towers, clouds
def gridtex(name, wall, glass, nx=6, ny=12):
    im = Image.new("RGB", (512, 1024), wall); d = ImageDraw.Draw(im); r_ = random.Random(name); cw, ch = 512 / nx, 1024 / ny
    for i in range(nx):
        for j in range(ny):
            g = tuple(int(int(glass[k:k + 2], 16) * r_.uniform(.8, 1.15)) for k in (1, 3, 5)); g = tuple(min(255, v) for v in g)
            d.rectangle((i * cw + cw * .2, j * ch + ch * .18, (i + 1) * cw - cw * .2, (j + 1) * ch - ch * .2), fill=g)
    return T.toon("gt" + name, "#ffffff", tex=tex(name, im), ao=False, shadow=(.66, .68, .90))
TW = [gridtex("a", "#a9c6e6", "#e6f2fb"), gridtex("b", "#e9cfb0", "#8fb0d0", 5, 14), gridtex("c", "#86a9cf", "#cfe4f6", 8, 16), gridtex("d", "#dba996", "#8aa6c6", 5, 12)]
for k, (tx, ty, w, h) in enumerate(((66, 7, 9, 26), (78, 0, 10, 38), (70, -8, 8, 20), (92, -12, 12, 46), (80, -20, 10, 30), (74, 16, 10, 33), (100, 6, 13, 54), (64, -17, 8, 16), (96, 24, 14, 42), (88, -32, 12, 36))):
    h *= .48; b = T.box(f"tow{k}", (w, w, h), (tx, ty, h / 2), TW[k % 4], c=FAR); uvplane(b); T.box(f"towt{k}", (w * .5, w * .5, 2.4), (tx, ty, h + 1.2), M["trim"], c=FAR)
T.box("plaza", (70, 90, .1), (XF + 5, -6, -.12), tc("#9a96a6"), c=FAR)
for k, a in enumerate(((175, 30, 52, 8), (240, 42, 80, 12), (150, 6, 60, 6), (270, -2, 88, 12), (205, 64, 62, 9), (150, 50, 40, 6), (190, 90, 60, 10), (160, 75, 84, 7))): cloud(f"cl{k}", *a, 300 + k)

# ------------------------------------------------ vehicles
def prism(name, pts, w, mat, c, bev=0.05):
    """side profile (x, z) extruded across y, soft edges"""
    bm = bmesh.new(); a = [bm.verts.new((x, -w / 2, z)) for x, z in pts]; b = [bm.verts.new((x, w / 2, z)) for x, z in pts]; n = len(pts)
    bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(n): j = (i + 1) % n; bm.faces.new((a[j], a[i], b[i], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bev:
        ed = [e for e in bm.edges if abs(e.verts[0].co.y - e.verts[1].co.y) < 1e-5]
        bmesh.ops.bevel(bm, geom=ed, offset=bev, segments=2, affect="EDGES", clamp_overlap=True)
    o = T.mesh_obj(name, bm, mat, c, smooth=False); T.uv_box(o, 1.0); return o
ml = mailbox(); ml.location = (-.4, -2.2, G_)
def arch(cx, r_, z0, n=9): return [(cx + r_ * math.cos(math.pi - math.pi * i / n), z0 + r_ * math.sin(math.pi * i / n)) for i in range(n + 1)]
def paintm(col): return T.toon("car" + col[1:], col, gloss=0.35)
def wheels(nm, root, xs, r_, hw, c):
    out = []
    for i, (wx, sy) in enumerate([(a, b) for a in xs for b in (-1, 1)]):
        e = _em(f"{nm}w{i}"); e.parent = root; e.location = (wx, sy * hw, r_); out.append(e)
        for q in (T.cyl(f"{nm}t{i}", r_, .22, (0, 0, 0), M["dark"], c=c, seg=26, rot=(math.radians(90), 0, 0)), T.cyl(f"{nm}h{i}", r_ * .58, .235, (0, 0, 0), M["metal"], c=c, seg=20, rot=(math.radians(90), 0, 0))): q.parent = e
        for k in range(5):
            a = k * 2 * math.pi / 5; q = T.cyl(f"{nm}s{i}{k}", r_ * .11, .245, (r_ * .34 * math.cos(a), 0, r_ * .34 * math.sin(a)), M["dark"], c=c, seg=8, rot=(math.radians(90), 0, 0)); q.parent = e
    return out
def auto(nm, col, c=FAR):
    """small city car, front = -x"""
    r = _em(nm); m = paintm(col); ps = []
    ps.append(prism(nm + "b", [(-1.72, .28)] + arch(-1.08, .37, .28) + arch(1.08, .37, .28) + [(1.72, .28), (1.78, .62), (1.66, .94), (-.75, .94), (-1.62, .80), (-1.80, .58)], 1.56, m, c))
    ps.append(prism(nm + "g", [(-.82, .92), (-.32, 1.42), (1.08, 1.42), (1.50, .92)], 1.32, M["glass"], c, .03))
    ps.append(prism(nm + "r", [(-.40, 1.38), (-.30, 1.48), (1.06, 1.48), (1.16, 1.38)], 1.38, m, c, .03))
    for sy in (-1, 1):
        for a, b in (((-.84, .92), (-.34, 1.42)), ((.42, .92), (.42, 1.42)), ((1.52, .92), (1.10, 1.42))): ps.append(rod(f"{nm}pl{sy}{a}", (a[0], sy * .655, a[1]), (b[0], sy * .655, b[1]), .045, m, c=c))
        ps.append(T.ell(f"{nm}hl{sy}", (.08, .17, .12), (-1.72, sy * .52, .68), M["lampg"], c=c, seg=16, rings=10)); ps.append(T.box(f"{nm}tl{sy}", (.06, .28, .13), (1.74, sy * .56, .74), M["red"], c=c))
        ps.append(T.box(f"{nm}hd{sy}", (.18, .03, .035), (.30, sy * .79, .82), M["metal"], c=c)); ps.append(T.box(f"{nm}mr{sy}", (.12, .16, .12), (-.62, sy * .80, 1.0), m, c=c))
    ps.append(T.box(nm + "bf", (.12, 1.5, .16), (-1.80, 0, .38), M["metal"], c=c)); ps.append(T.box(nm + "br", (.12, 1.5, .16), (1.78, 0, .38), M["metal"], c=c)); ps.append(T.box(nm + "gr", (.05, .62, .14), (-1.81, 0, .60), M["dark"], c=c))
    for o in ps: o.parent = r
    return r, wheels(nm, r, (-1.08, 1.08), .31, .72, c)
def chevron():
    im = Image.new("RGB", (512, 512), "#f7c61e"); d = ImageDraw.Draw(im)
    for k in range(-6, 12):
        x = k * 120; d.polygon([(256, x), (256, x + 60), (0, x + 316), (0, x + 256)], fill="#d8322c"); d.polygon([(256, x), (256, x + 60), (512, x + 316), (512, x + 256)], fill="#d8322c")
    return T.toon("chev", "#ffffff", tex=tex("chev", im))
def van(nm="van", c=W):
    """works van seen from behind: chevron doors, ladder, amber beacons. back = -x"""
    r = _em(nm); m = paintm("#f2efe6"); org = paintm("#ee7a22"); ps = []
    ps.append(prism(nm + "b", [(-2.1, .32)] + arch(-1.35, .43, .32) + arch(1.45, .43, .32) + [(2.25, .32), (2.30, .95), (1.75, 1.15), (1.25, 1.98), (-2.1, 2.05)], 1.72, m, c, .06))
    b = T.box(nm + "ch", (.03, 1.46, .74), (-2.125, 0, .86), chevron(), c=c); uvplane(b); ps.append(b)
    for sy in (-1, 1):
        ps.append(T.box(f"{nm}w{sy}", (.03, .56, .46), (-2.125, sy * .38, 1.56), M["glass"], c=c)); ps.append(T.box(f"{nm}st{sy}", (3.4, .03, .2), (-.35, sy * .868, 1.05), org, c=c))
        ps.append(T.box(f"{nm}tl{sy}", (.05, .11, .42), (-2.13, sy * .79, 1.02), M["red"], c=c)); ps.append(T.box(f"{nm}sw{sy}", (.72, .03, .5), (.98, sy * .868, 1.52), M["glass"], c=c))
        ps.append(T.cyl(f"{nm}bc{sy}", .09, .16, (-1.9, sy * .6, 2.13), T.flat("amber", "#ffa51e", 1.5), c=c, seg=16))
        ps.append(rod(f"{nm}ld{sy}", (-2.25, sy * .2, 2.24), (1.0, sy * .2, 2.24), .035, M["metal"], c=c))
    for k in range(9): ps.append(rod(f"{nm}rg{k}", (-2.1 + k * .36, -.2, 2.24), (-2.1 + k * .36, .2, 2.24), .022, M["metal"], c=c))
    for xx in (-1.5, .6): ps.append(T.box(f"{nm}rk{xx}", (.08, 1.3, .08), (xx, 0, 2.12), M["dark"], c="noline"))
    ps.append(T.box(nm + "gap", (.02, .025, 1.55), (-2.145, 0, 1.12), M["dark"], c="noline")); ps.append(T.box(nm + "hn", (.05, .05, .2), (-2.16, .1, 1.22), M["dark"], c=c))
    ps.append(T.box(nm + "bp", (.2, 1.7, .16), (-2.16, 0, .36), M["dark"], c=c))
    for o in ps: o.parent = r
    wheels(nm + "x", r, (-1.35, 1.45), .37, .78, c); return r
vn = van(); vn.location = (6.6, -3.78, 0)
for k, (xx, col) in enumerate(((-6.4, "#d8433a"), (12.4, "#3f9ad0"), (17.0, "#f0b93a"), (21.6, "#5aa86a"), (26.0, "#d8433a"), (30.5, "#e9e2d2"), (36, "#3f6fb8"))):
    a, _ = auto(f"pk{k}", col, W if k == 1 else FAR); a.location = (xx, -3.72, 0)
for k, (xx, col) in enumerate(((19, "#8a5ab0"), (24.0, "#f0b93a"), (33, "#d8433a"))): a, _ = auto(f"ps{k}", col); a.location = (xx, -9.4, 0); a.rotation_euler = (0, 0, math.pi)

MOV = [auto("mv0", "#ffc21e"), auto("mv1", "#e0563a")]
def drive(i, x, y):
    """oncoming traffic: wheels turn with the distance driven"""
    r, ws = MOV[i]; r.location = (x, y, 0)
    for w in ws: w.rotation_euler = (0, x / .31, 0)

# ------------------------------------------------ works zone
def cone(nm, x, y, c=W, yaw=0.3, s=1.0):
    r = _em(nm); r.location = (x, y, 0); r.rotation_euler = (0, 0, yaw); r.scale = (s,) * 3; om = soft("coneo", "#ff6a1f", shade=(.72, .45, .5), lo=0, hi=1.3); wm = soft("conew", "#fbf6ec", shade=(.75, .72, .88), lo=0, hi=1.3)
    rr = lambda z: .125 - .100 * (z - .04) / .50
    ps = [T.box(nm + "b", (.34, .34, .04), (0, 0, .02), M["dark"], c=c)]
    for a, b, m in ((.04, .17, om), (.17, .27, wm), (.27, .36, om), (.36, .44, wm), (.44, .54, om)): ps.append(T.cyl(f"{nm}{a}", rr(a), b - a, (0, 0, (a + b) / 2), m, c=c, seg=24, r2=rr(b)))
    for o in ps: o.parent = r
    return r
def barrier(nm, x, y, yaw, L=1.5, c=W):
    r = _em(nm); r.location = (x, y, 0); r.rotation_euler = (0, 0, yaw); im = Image.new("RGB", (1024, 128), "#fbf6ec"); d = ImageDraw.Draw(im)
    for k in range(-2, 9): d.polygon([(k * 150, 128), (k * 150 + 75, 128), (k * 150 + 175, 0), (k * 150 + 100, 0)], fill="#e2352c")
    m = T.toon("barr", "#ffffff", tex=tex("barr", im)); ps = []
    for z in (.82, .50): b = T.box(f"{nm}p{z}", (L, .045, .19), (0, 0, z), m, c=c); uvplane(b); ps.append(b)
    for sx in (-1, 1):
        for sy in (-1, 1): ps.append(rod(f"{nm}l{sx}{sy}", (sx * L * .40, sy * .035, .93), (sx * L * .40, sy * .26, .0), .022, M["metal"], c=c))
        ps.append(T.cyl(f"{nm}a{sx}", .06, .11, (sx * L * .40, 0, .975), T.flat("amber", "#ffa51e", 1.5), c=c, seg=16))
    for o in ps: o.parent = r
cone("cn0", 0.55, -6.85); cone("cn1", 1.75, -4.70, yaw=.8); cone("cn2", 1.9, -6.95, yaw=.1); cone("cn3", -2.9, -4.72, yaw=.5)
barrier("ba0", 1.62, -5.75, D2(84))
tb = _em("tools"); tb.location = (.85, -4.85, 0)                       # tool box and a coil of hose
for o in (T.box("tbx", (.46, .24, .22), (0, 0, .11), paintm("#d8322c")), T.box("tbl", (.48, .26, .05), (0, 0, .235), paintm("#d8322c")), T.box("tbh", (.22, .035, .035), (0, 0, .31), M["dark"]), T.box("tbh1", (.03, .035, .06), (-.10, 0, .28), M["dark"]), T.box("tbh2", (.03, .035, .06), (.10, 0, .28), M["dark"])): o.parent = tb
tb.location = (1.12, -4.92, 0); tb.rotation_euler = (0, 0, D2(70))

# worn road: a tarred patch, a few leaves blown off the trees
bm = bmesh.new(); bm.faces.new([bm.verts.new((x, y, .0025)) for x, y in ((-4.4, -6.62), (-2.75, -6.56), (-2.70, -5.55), (-4.46, -5.62))]); T.mesh_obj("patch", bm, T.toon("st_tar", "#ffffff", tex=P.asphalt("st_tar", "#5c5872", seed=31)), "noline", smooth=False)
T.uv_box(bpy.data.objects["patch"], 3.0); lr = random.Random(5)
for k in range(46):
    x, y = lr.uniform(-4.6, 2.2), lr.choice((lr.uniform(-7.6, -6.5), lr.uniform(-5.0, -2.95)))
    bm = bmesh.new(); a = lr.uniform(0, 6.3); q = lr.uniform(.030, .045); bm.faces.new([bm.verts.new((x + q * (u * math.cos(a) - v * math.sin(a)), y + q * (u * math.sin(a) + v * math.cos(a)), .007 + .004 * abs(v))) for u, v in ((-1.2, 0), (-.5, -.5), (.3, -.45), (1.1, 0), (.3, .45), (-.5, .5))])
    T.mesh_obj(f"leaf{k}", bm, T.toon(f"lf{k % 3}", ("#7fa83a", "#e0a02e", "#c8642c")[k % 3], ao=False), "noline", smooth=False)

# ------------------------------------------------ pigeons
def pigeon(nm, col="#8f97b0"):
    r = _em(nm); g = soft("pg" + col[1:], col, shade=(.62, .6, .78), lo=0, hi=1.3); nk = soft("pgn", "#4fa08a", shade=(.5, .5, .75), lo=0, hi=1.3); ink = T.flat("limb_ink", INK)
    b = _p(T.ell(nm + "b", (.062, .11, .062), (0, 0, .125), g, "noline", 24, 14), r); b.rotation_euler = (.25, 0, 0); t = _p(T.box(nm + "t", (.05, .12, .016), (0, .125, .10), g, c="noline"), r); t.rotation_euler = (-.12, 0, 0)
    n = _em(nm + "n"); n.parent = r; n.location = (0, -.07, .155)
    _p(T.ell(nm + "nk", (.032, .034, .055), (0, -.012, .03), nk, "noline", 18, 10), n, .006); _p(T.ell(nm + "h", (.036, .040, .036), (0, -.022, .085), g, "noline", 20, 12), n, .006)
    k = T.cyl(nm + "k", .011, .04, (0, -.074, .080), tc("#f0a030"), c="noline", seg=10, r2=.002, rot=(math.radians(90), 0, 0)); k.parent = n
    for s in (-1, 1):
        for z, m_, q in ((.034, T.flat("eyew", "#ffffff"), .0125), (.037, ink, .007)): e = T.ell(f"{nm}e{s}{q}", (q * .5, q, q), (s * z, -.036, .092), m_, "noline", 12, 8); e.parent = n
        l = rod(f"{nm}l{s}", (s * .026, 0, .075), (s * .028, -.005, .006), .006, tc("#e0605a"), c="noline"); l.parent = r; f_ = T.box(f"{nm}f{s}", (.022, .05, .008), (s * .028, -.018, .004), tc("#e0605a"), c="noline"); f_.parent = r
    return r, n
PG = [pigeon("pg0"), pigeon("pg1", "#c9b7a8"), pigeon("pg2")]
for q, k in zip(PG, (1.25, 1.15, 1.2)): q[0].scale = (k,) * 3

# ------------------------------------------------ cast
finish_uv()
hero = worker()
for o in [o for o in hero.ch.head.children if "_mo" in o.name]:      # the thick character ink blotted the small moustache: give it a thin hull instead
    for c in list(o.users_collection): c.objects.unlink(o)
    T.link(o, "noline"); _hull(o, .006, taper=.2)
LID = lid("cover", "round", S_, TH); LID.rotation_mode = "QUATERNION"; qm = qmark(); qm.data.materials[0] = T.flat("st_q", "#ffd21a", 1.0); _hull(qm, .021, taper=.15)
walkA = Act(Char("ped1", shirt="#9a4fb0", hair="#7a4426", coll_name=FAR), 3); walkB = Act(Char("ped2", shirt="#2f9a6a", hair="#2b211e", hat="cap", hat_col="#e0b040", coll_name=FAR), 9)
for a in (hero, walkA, walkB):                         # faces stay white in the shade
    for n in bpy.data.materials["skin_" + a.ch.name].node_tree.nodes:
        if n.bl_idname == "ShaderNodeMix" and not n.inputs["B"].is_linked: n.inputs["B"].default_value = (.90, .89, .95, 1)
wood = T.box("chock", (.09, .085, .07), (0, 0, .035), M["bench"], c=W)
SETLID = V((CX, CY, -.0385))
W1 = Walk([(9.4, -1.0), (2.6, -1.0)], -40, 130, .33); W2 = Walk([(-2.0, -.15), (8.0, -.15)], -30, 210, .33)
W3 = Walk([(6.0, -1.2), (-2.5, -1.2)], 640, 850, .33); W4 = Walk([(-4.5, -.3), (4.5, -.3)], 640, 870, .33)

# ---- second part: numbers of the tip and the roll. x is relative to XP, the edge the lid tips over
XP, YL = -1.72, -5.98; PH0 = math.degrees(math.asin(.07 / (S_ - .10)))
F_LIFT, F_UP, F_SW0, F_SW1, F_ROLL = 721, 746, 748, 760, 757
VR = .0335                                            # rolling speed, metres a frame
def dist(f):                                          # eases in over 14 frames, then steady
    n = f - F_ROLL; q = 14
    return 0 if n <= 0 else VR * (n * n / (2 * q) if n < q else n - q / 2)
def lid_mat(f):
    ph = PH0 + (90 - PH0) * (0 if f <= F_LIFT else (lambda u: .55 * u * u * (3 - 2 * u) + .45 * u ** 1.6)(min(1, (f - F_LIFT) / (F_UP - F_LIFT))))
    if f < F_UP: return Matrix.Translation((XP, YL, 0)) @ Matrix.Rotation(-D2(ph), 4, "Y") @ Matrix.Translation((R, 0, TH / 2))
    psi = ss((f - F_SW0) / (F_SW1 - F_SW0)); s = dist(f)
    return Matrix.Translation((XP - TH / 2 - s, YL, 0)) @ Matrix.Rotation(psi * math.pi / 2, 4, "Z") @ Matrix.Translation((0, 0, R)) @ Matrix.Rotation(-D2(90), 4, "Y") @ Matrix.Rotation(s / R, 4, "Z")
D_ = .44                                              # how far behind the lid's centre he walks
def root_x(f): return XP + (K(f, ((718, .93), (746, .37), (753, .37), (760, D_ - TH / 2))) if f < 760 else D_ - TH / 2) - dist(f)
# planted steps: hand placed for the lift, generated from the distance for the walk
STEPS = {"L": [(-999, -999, XP + .93)], "R": [(-999, -999, XP + .93)]}
for s, a, b, xx in (("R", 722, 729, .66), ("L", 729, 737, .47), ("R", 737, 745, .39), ("L", 752, 759, .45)): STEPS[s].append((a, b, XP + xx))
def _walk():
    st = .30; tgt = .02; n1 = .18                   # step boundaries by distance travelled
    fr = np.arange(F_ROLL, 830, .05); ds = [dist(f) for f in fr]; base = XP + D_ - TH / 2; k = 0
    while True:
        a, b = tgt, tgt + (n1 if k == 0 else st)
        if b > ds[-1]: break
        fa, fb = fr[np.searchsorted(ds, a)], fr[np.searchsorted(ds, b)]; STEPS["RL"[k % 2]].append((fa, fb, base - b - st / 2)); tgt = b; k += 1
_walk()
def foot_at(s, f):
    p = STEPS[s][0][2]; z = 0
    for a, b, x1 in STEPS[s][1:]:
        if f >= b: p = x1
        elif f > a: u = (f - a) / (b - a); z = .07 * math.sin(math.pi * u) * min(1, abs(x1 - p) / .15); p = lerp(p, x1, ss(u)); break
        else: break
    return p, z
def rim(M_, beta, side, out=0.0, lat=.018):
    """point on the rim of the standing lid, beta degrees back from the top, in the world"""
    c = M_.translation; b = D2(beta); rr_ = R + .012 + out
    return V((c.x + rr_ * math.sin(b), YL + side * (lat + out * .8), c.z + rr_ * math.cos(b)))
SW, B0 = 42.0, 14.0
def hands(f, M_):
    """grip points: under the raised edge, on the top while it swings round, then hand over hand on the turning rim"""
    if f <= F_SW0:
        g = D2(22); return {s: M_ @ V(((R + .012) * math.cos(g), k * (R + .012) * math.sin(g), 0)) for s, k in (("L", -1), ("R", 1))}
    A = math.degrees(dist(f) / R)
    def roll(s):
        side = -1 if s == "L" else 1; ph = (A / SW + (0 if s == "L" else 1)) % 2
        if ph < 1: return rim(M_, B0 + SW * (1 - ph), side)
        u = ph - 1; return rim(M_, B0 + SW * ss(u), side, .035 * math.sin(math.pi * u))
    w = ss((f - F_SW0) / (F_SW1 - F_SW0)); out = {}
    for s, k in (("L", -1), ("R", 1)):
        b = roll(s)
        if w >= 1: out[s] = b; continue
        psi = w * math.pi / 2; g = lerp(22, 0, w); be = lerp(22, B0 + SW if s == "L" else B0, w)      # angle from the top along the rim
        if s == "R": be = lerp(-22, B0, ss(w * 1.5))
        lat = .018 * k * w; al = R + .012; off = al * math.sin(D2(be)); c = M_.translation
        out[s] = V((c.x + off * math.sin(psi) + 0, YL - abs(off) * (1 if s == "L" else -1) * math.cos(psi) + lat, c.z + al * math.cos(D2(be)) + (.012 * math.sin(math.pi * w) if s == "R" else 0)))
        if f > F_ROLL: out[s] = out[s].lerp(b, ss((f - F_ROLL) / (F_SW1 - F_ROLL)))
    return out
MAXERR = [0]
def feet_yaw(a, yl, yr):
    for s, sx, y in (("L", 1, yl), ("R", -1, yr)): a.ch.foot[s].rotation_euler = (0, 0, -sx * .35 + y)

def hook(f):
    LID.location = SETLID; LID.rotation_quaternion = (1, 0, 0, 0); wood.location.z = -5
    # chin in hand, leans over the cover, then taps it with his toe
    hero.at(CX + .58, CY + .09, -86)
    ln = K(f, ((0, .10), (16, .20), (30, .12), (44, .06))); tap = 0; cyc = 0
    if 12 <= f < 34: tap = ss((f - 12) / 5) * (1 - ss((f - 28) / 6)); cyc = abs(math.sin((f - 17) / 11 * 2 * math.pi)) if 17 <= f < 28 else 0
    fl = V((.085, 0, 0)).lerp(V((.070, -.25, .016 + .055 * cyc)), tap) + V((0, 0, .05 * math.sin(math.pi * tap) if tap < 1 else 0))
    rub = .006 * math.sin(f * .55); hx = HEAD_C; nod = K(f, ((0, .13), (30, .11), (40, -.04), (63, .02))); tilt = K(f, ((0, .05), (14, .12), (32, .10), (42, -.13), (63, -.09)))
    kw = dict(armL=(.0, -.185 - ln * .06, .725), lean=ln, head_nod=nod, head_tilt=tilt, head_yaw=K(f, ((0, .12), (30, .10), (44, -.10))), look=0 if f < 38 else -1,
              legs=(tuple(fl), (-.10, .02, 0)), bob=-.008 - .022 * tap + .005 * math.sin(f * .15), poles={"L": (.55, -.1, -.35), "R": (-.45, -.05, -.45)})
    hero.pose(f, "confused", **kw); chin = hero.ch.head.matrix_world @ V((.03 + rub, -.222, -.178))      # fingers on the chin, whatever the head does
    hero.pose(f, "confused", armR=chin, **kw)
    qm.scale = (0, 0, 0)
    if f >= 35:
        u = f - 35; s_ = min(1, u / 5) * (1 + .45 * math.exp(-u / 3.5) * math.sin(u * .85)) * 1.32; qm.scale = (s_,) * 3      # springs up out of the helmet
        qm.location = head(hero) + V((.02, 0, lerp(.16, .395, eo(u / 6)) + .012 * math.sin(u * .22))); qm.rotation_euler = (0, .12 * math.sin(u * .16), D2(-78))
    drive(0, 33 - f * .22, -8.75); drive(1, 47 - f * .22, -8.75)
    for k, (q, x, y, yw) in enumerate(((PG[0], .74, CY + .46, -50), (PG[1], .60, -3.35, 60), (PG[2], 1.0, -7.6, -20))):
        r, n = q; r.location = (x, y, 0); r.rotation_euler = (0, 0, D2(yw)); pk = max(0, math.sin(f * .30 + k * 2)) ** 3 if k else 0
        n.rotation_euler = (1.0 * pk + (.25 if k == 0 else 0), (K(f, ((0, .0), (6, .0), (10, .45), (30, .45), (34, -.45), (63, -.45))) if k == 0 else 0), 0)
    W1.go(walkA, f, expr="smile"); W2.go(walkB, f, expr="neutral")
    for a in (walkA, walkB): a.ch.root.location.z = G_
    hd = lambda: head(hero)
    cams(f, [(0, 0, 63, (-1.24, -5.66, .46), (.60, -5.97, .57), 69, (-1.78, -6.55, 1.12), (.55, -5.80, .92), 62, -2.0, 5.0, hd)])

def rolling(f):
    for m, _ in MOV: m.location.z = -30
    qm.scale = (0, 0, 0); wood.location = (XP + S_ - .10, YL, .035)
    M_ = lid_mat(f); LID.location = M_.translation; LID.rotation_quaternion = M_.to_quaternion(); h = hands(f, M_)
    x = root_x(f); y = YL; hero.at(x, y, -90); down = ss((f - 692) / 18) if f < 720 else 1
    t = ss((f - 692) / 16)
    bob = K(f, ((690, 0), (712, -.375), (722, -.375), (746, -.035), (760, -.03))); lean = K(f, ((690, .03), (712, .72), (724, .72), (746, .40), (764, .34)))
    nod = K(f, ((678, 0), (690, .10), (712, -.42), (724, -.45), (744, -.12), (766, -.20)))
    if f > F_ROLL: bob += .012 * abs(math.sin((dist(f) - .20) / .30 * math.pi)) * ss((f - F_ROLL) / 8)
    strain = .010 * math.sin(f * 1.9) if 718 <= f < 738 else 0
    expr = "smile" if f < 716 else "pained" if f < 741 else "grin" if f < 752 else "smile" if f < 770 else "grin"
    lg = [];
    for s, sy in (("L", -1), ("R", 1)):
        fx, fz = foot_at(s, f); lg.append(hero.loc(V((fx, YL + sy * .105, fz))))
    rest = {"L": V((x, y - .18, .52)), "R": V((x, y + .18, .52))}
    if f < 712:                                         # rubs his hands, then bends down to the edge
        rub = .035 * math.sin(f * .75) * (1 - ss((f - 688) / 5)); mid = {"L": V((x - .20 + rub, y - .016, .72)), "R": V((x - .20 - rub, y + .016, .72))}
        h = {s: mid[s].lerp(h[s], t) for s in "LR"}
    hero.pose(f, expr, armL=h["L"], armR=h["R"], legs=lg, bob=bob + strain, lean=lean, head_nod=nod, head_yaw=K(f, ((678, .55), (690, .45), (702, .12), (738, .12), (748, .45), (811, .50))), head_tilt=.05 * math.sin(f * .11), look=0,
              poles={"L": (.5, .12, -.05), "R": (-.5, .12, -.05)})
    e = max((hero.ch.hand_world(s) - h[s]).length for s in "LR"); MAXERR[0] = max(MAXERR[0], e)
    if e > .012: print("  hand off by", round(e, 3), "at", f, flush=True)
    for k, (q, x, y, yw) in enumerate(((PG[0], 1.1, -6.55, 200), (PG[1], .60, -3.35, 60), (PG[2], .1, -7.6, -20))):
        r, n = q; r.location = (x, y, 0); r.rotation_euler = (0, 0, D2(yw)); pk = max(0, math.sin(f * .30 + k * 2)) ** 3; n.rotation_euler = (1.0 * pk, 0, 0)
    W3.go(walkA, f, expr="smile"); W4.go(walkB, f, expr="neutral")
    for a in (walkA, walkB): a.ch.root.location.z = G_
    hd = lambda: head(hero); X = XP
    cams(f, [(678, 0, 749, (X - 1.25, YL - 2.30, 1.38), (X + .62, YL + .08, .52), 51, (X - 1.85, YL - 1.62, .88), (X + .24, YL + .06, .60), 45, 2.0, 4.0, hd),
             (749, 0, 811, (X - 1.75, YL - 2.45, .55), (X + .16, YL + .05, .54), 47, (X - 3.72, YL - 1.78, .98), (X - 1.32, YL + .05, .59), 39, -2.0, 4.0, hd, 0.0)])
def anim(f): hook(f) if f < 300 else rolling(f)

def cut_long():
    """Freestyle drops faces that run past the camera: cut the long still pieces across x"""
    for o in list(bpy.data.objects):
        if o.type != "MESH" or o.parent or o in (LID, wood, qm) or not (o.name == "road" or any(c.name == "world" for c in o.users_collection)): continue
        mw = o.matrix_world; xs = [(mw @ V(b)).x for b in o.bound_box]
        if max(xs) - min(xs) < 1.6 or min(xs) > 5: continue
        bm = bmesh.new(); bm.from_mesh(o.data); inv = mw.inverted(); nrm = (mw.to_3x3().transposed() @ V((1, 0, 0))).normalized()
        for k in range(24):
            x = -9.03 + k * .61
            if min(xs) + .05 < x < max(xs) - .05: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=inv @ V((x, 0, 0)), plane_no=nrm, dist=1e-5)
        if o.name == "road":
            for k in range(9): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=V((0, -9.7 + k * .8, 0)), plane_no=V((0, 1, 0)), dist=1e-5)
        bm.to_mesh(o.data); bm.free()
def cull():
    """delete still things that no camera of either range ever sees (same result in every process)"""
    vis = set()
    for f in (0, 10, 20, 30, 40, 52, 63, 678, 690, 706, 724, 738, 748, 749, 757, 765, 780, 795, 811):
        anim(f); bpy.context.view_layer.update(); mi = cam.matrix_world.inverted(); ty = 12 / cam.data.lens * 1.08; tx = ty * 9 / 16
        for o in bpy.data.objects:                       # judged where it stands in this frame
            if o.type != "MESH" or o.name in vis: continue
            m = mi @ o.matrix_world; q = [m @ V(b) for b in o.bound_box]
            if not (all(v.z > -.05 for v in q) or all(v.x > -v.z * tx for v in q) or all(v.x < v.z * tx for v in q) or all(v.y > -v.z * ty for v in q) or all(v.y < v.z * ty for v in q)): vis.add(o.name)
    keep = {o.name for a in (hero, walkA, walkB) for o in [a.ch.root] + list(a.ch.root.children_recursive)} | {"qmark"}; n = 0
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name not in keep and o.name not in vis: bpy.data.objects.remove(o); n += 1
    print("culled", n, flush=True)
cull(); bpy.context.view_layer.update(); cut_long(); print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
run(anim, cut=False)
