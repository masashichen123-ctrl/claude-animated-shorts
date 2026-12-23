# "Why do donuts have holes?" - donut shop. Part A = the opening (an eye through the hole), part B = the ending (biting the hole).
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull
from char3d import FACES
from PIL import Image, ImageDraw

# ================================================================ timing
A0, A1 = 0, 47                      # part A (on screen 0-42)
B0, B1 = 1119, 1208                 # part B (on screen 1123-1208)
A_HOLES = 27                        # "holes": donut pushed at us, eye pops
B_POKE = 1142                       # finger comes through ("part")
B_REAL = 1163                       # "is": the penny drops
B_TURN = 1167                       # slow deadpan turn to camera
B_PICK = 1177                       # hand goes to the hole
B_LIFT = 1183                       # the hole leaves the donut
B_BITE = 1190                       # "isn't": chomp on thin air
B_HOLD = 1200                       # everything still

# ================================================================ extra faces, same pen as the others (sh_ prefix = this file only)
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
EU, EV = -0.34, -0.02               # the big eye, in face units
def _peep(r, pr):
    def fn(im, d, b, lk):
        """one huge eye for the hole, the other one screwed shut"""
        if b: F.stroke(d, F.arc(EU, EV - 0.02, 0.27, 0.12, 15, 165), 0.075, taper=0.4)
        else:
            F.ell(d, EU, EV, r * 1.12, r, fill=F.WHITE, outline=F.INK, width=0.045); x = EU + 0.13 * lk
            F.ell(d, x, EV, pr, pr * 1.08); F.ell(d, x - pr * 0.36, EV - pr * 0.42, pr * 0.34, pr * 0.36, fill=F.WHITE); F.ell(d, x + pr * 0.36, EV + pr * 0.40, pr * 0.16, pr * 0.17, fill=F.WHITE)
        F.eye_squeeze(d, 0.72, 0.02, 1, 0.12, 0.09); F.brow(d, 0.70, -0.22, 1, 0.06, 0.02, 0.0, 0.26)
        F.ell(d, 0.56, 0.46, 0.085, 0.10, fill=F.INK); F.ell(d, 0.56, 0.47, 0.05, 0.062, fill=F.MOUTH)
    return fn
def _adore(im, d, b, lk):
    sx = 0.09 * lk + 0.02
    for s in (-1, 1):
        x, y = s * 0.26 + sx, 0.0
        F.ell(d, x + s * 0.13, 0.24, 0.10, 0.055, fill=(255, 158, 160, 255))
        if b: F.eye_happy(d, x, y)
        else: F.ell(d, x, y, 0.145, 0.185); F.ell(d, x - 0.05, y - 0.07, 0.058, 0.066, fill=F.WHITE); F.ell(d, x + 0.05, y + 0.075, 0.032, 0.036, fill=F.WHITE)
        F.brow(d, x, -0.36, s, -0.05, 0.0, 0.05)
    F.open_mouth(im, 0.11 * lk + 0.03, 0.30, 0.17, 0.17)
def _blank(im, d, b, lk):
    sx = 0.09 * lk + 0.02
    for s in (-1, 1):
        x, y = s * 0.26 + sx, -0.02
        if b: F.eye_closed(d, x, y); continue
        F.ell(d, x, y, 0.19, 0.20, fill=F.WHITE, outline=F.INK, width=0.05); F.ell(d, x + 0.07 * lk, y + 0.05 * abs(lk), 0.055, 0.06); F.brow(d, x, -0.36, s, 0, 0, 0.01)
    F.stroke(d, [(0.11 * lk - 0.05, 0.40), (0.11 * lk + 0.11, 0.40)], F.MW, taper=0.3)
def _dead(mouth):
    def fn(im, d, b, lk):
        for s in (-1, 1):
            x, y = s * 0.26 + 0.02, 0.01
            if b: F.eye_closed(d, x, y); continue
            F.eye_lidded(im, x, y, s, 1.75 * lk, heavy=0.42); F.brow(d, x, -0.30, s, 0.0, 0.0, 0.0)
        if mouth == 0: F.stroke(d, [(-0.12, 0.40), (0.18, 0.40)], F.MW, taper=0.25)
        if mouth == 1: F.stroke(d, [(-0.10, 0.42), (-0.02, 0.37), (0.06, 0.42), (0.14, 0.37)], F.MW, taper=0.4)                       # chewing on nothing
        if mouth == 2: F.stroke(d, [(-0.10, 0.36), (-0.02, 0.41), (0.06, 0.36), (0.14, 0.41)], F.MW, taper=0.4)
    return fn
def _gape(im, d, b, lk):
    """mouth wide open for a bite, eyes down on the prize"""
    for s in (-1, 1):
        x, y = s * 0.25 + 0.02, -0.09
        F.ell(d, x, y, 0.17, 0.18, fill=F.WHITE, outline=F.INK, width=0.045); F.ell(d, x - s * 0.04, y + 0.085, 0.055, 0.06); F.brow(d, x, -0.355, s, -0.03, 0.0, 0.05)
    F.open_mouth(im, 0.02, 0.14, 0.27, 0.44, teeth=0.09)
def _chomp(im, d, b, lk):
    """teeth shut, eyes squeezed"""
    for s in (-1, 1): F.eye_squeeze(d, s * 0.27 + 0.02, -0.02, s); F.brow(d, s * 0.26 + 0.02, -0.28, s, 0.03, -0.02, 0.0)
    F.teeth_box(d, 0.02, 0.40, 0.46, 0.20, cols=5, rows=2)
for n_, g_ in (("sh_peep", _peep(0.36, 0.165)), ("sh_pop", _peep(0.39, 0.115)), ("sh_adore", _adore), ("sh_blank", _blank), ("sh_dead", _dead(0)), ("sh_chewa", _dead(1)), ("sh_chewb", _dead(2)), ("sh_gape", _gape), ("sh_chomp", _chomp)): _face(n_, g_)

# ================================================================ set (kid faces -y, camera looks toward +y)
XL, XR, YB, HC = -2.3, 2.3, 2.95, 3.35
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
def _wall(im, d, k):                                                                # soft candy stripes
    S = im.size[0]; d.rectangle((0, 0, *im.size), fill="#35c3c0")
    for i in range(4): d.rectangle((i * S / 4, 0, i * S / 4 + S / 8, S), fill="#5bd6cf")
def _tiles(im, d, k):                                                               # teal wall tiles
    S = im.size[0]; n = 8; r = random.Random(2)
    for j in range(n):
        for i in range(n + 1):
            x = (i - 0.5 * (j % 2)) * S / n * 1.0; y = j * S / n; t = r.randint(-8, 8); d.rectangle((x, y, x + S / n, y + S / n), fill=(255, 128 + t, 170 + t), outline=(196, 74, 118), width=3 * k); d.line((x + 8 * k, y + 8 * k, x + S / n - 10 * k, y + 8 * k), fill=(255, 190, 212), width=3 * k)
def _check(im, d, k):
    S = im.size[0]
    for j in range(4):
        for i in range(4): x, y = i * S / 4, j * S / 4; d.rectangle((x, y, x + S / 4, y + S / 4), fill="#fff1e2" if (i + j) % 2 else "#ff8fb4", outline="#c86a90", width=2 * k)
def _gingham(im, d, k):
    S = im.size[0]
    for j in range(8):
        for i in range(8): d.rectangle((i * S / 8, j * S / 8, (i + 1) * S / 8, (j + 1) * S / 8), fill=("#fffaf0", "#ffd98a", "#ffb93a")[(i % 2) + (j % 2)])
def _menu(im, d, k):
    W_, H_ = im.size; d.rectangle((0, 0, W_, H_), fill="#2f4a63"); r = random.Random(4)
    for i, c in enumerate(("#ff7fb0", "#8a5236", "#fff3dc", "#7fdcc0", "#ffd23f", "#8fb8ff")):
        x, y = W_ * (0.27 if i % 2 == 0 else 0.73), H_ * (0.19 + 0.31 * (i // 2)); u = W_ * 0.15
        d.ellipse((x - u, y - u, x + u, y + u), fill="#d98a3a"); d.ellipse((x - u * .9, y - u * .9, x + u * .9, y + u * .9), fill=c); d.ellipse((x - u * .34, y - u * .34, x + u * .34, y + u * .34), fill="#2f4a63")
        for q in range(9): a = q * .7 + i; e = u * .62; cx, cy = x + e * math.cos(a), y + e * math.sin(a); d.line((cx - 6 * k, cy - 3 * k, cx + 6 * k, cy + 3 * k), fill=("#ffffff", "#ff4f6d", "#3fa7ff", "#ffd23f")[q % 4], width=5 * k)
        d.line((x - u * .7, y + u * 1.32, x + u * .7, y + u * 1.32), fill="#f6f3e6", width=6 * k)
WALL = T.toon("ds_wall", "#ffffff", tex=tex("ds_wall", (512, 512), _wall)); TILE = T.toon("ds_tile", "#ffffff", tex=tex("ds_tile", (512, 512), _tiles)); FLOOR = T.toon("ds_fl", "#ffffff", tex=tex("ds_fl", (512, 512), _check))
WHITE = tc("#fff6ea"); TEAL = tc("#23aeb0"); PINK = tc("#ff6fa3"); CREAM = tc("#ffe3bd"); GOLD = T.toon("ds_gold", "#f2b63c", gloss=0.6); STEEL_ = T.toon("ds_st", "#b9c8d6", gloss=0.6); WOODT = T.toon("ds_wd", "#ffffff", tex=P.planks("ds_wd", "#e0a060", "#8a5230", 3, vertical=False, size=512, nails=False))
CLOTH = T.toon("ds_cloth", "#ffffff", tex=tex("ds_cloth", (512, 512), _gingham))
ICE = ("#ff6fa8", "#6b3a26", "#fff3e2", "#5fd6b4", "#ffcf3a", "#7fa8ff", "#c07fe0", "#ff8a4a")
def _mini_mesh(k):
    """light ring donut, one mesh with crust / icing / sprinkle colours, lying flat; R+r = 1"""
    bm = bmesh.new(); R, r = 0.66, 0.34; rr = random.Random(k)
    def ring(rad, lo, hi, m, n, wav=0.0):
        rows = []
        for i in range(n):
            t = math.tau * i / n; a = lo - wav * math.sin(t * 5 + k); b = hi + wav * math.sin(t * 5 + k); rows.append([bm.verts.new(((R + rad * math.cos(lerp(a, b, j / 8))) * math.cos(t), (R + rad * math.cos(lerp(a, b, j / 8))) * math.sin(t), rad * math.sin(lerp(a, b, j / 8)))) for j in range(9)])
        for i in range(n):
            for j in range(8): f_ = bm.faces.new((rows[i][j], rows[(i + 1) % n][j], rows[(i + 1) % n][j + 1], rows[i][j + 1])); f_.material_index = m; f_.smooth = True
    ring(r, 0, math.tau, 0, 26); ring(r * 1.07, 0.05, math.pi - 0.05, 1, 26, 0.16)
    b0 = bm; bm = bmesh.new()                                                       # sprinkles: own mesh, no drawn lines (they would turn black)
    for q in range(12):
        t = q * math.tau / 12 + rr.uniform(-.2, .2); p = rr.uniform(0.8, 2.3); c = V(((R + r * 1.1 * math.cos(p)) * math.cos(t), (R + r * 1.1 * math.cos(p)) * math.sin(t), r * 1.1 * math.sin(p))); n0 = len(bm.faces)
        M_ = Matrix.Translation(c) @ Matrix.Rotation(rr.uniform(0, 3), 4, "Z") @ Matrix.Diagonal((0.17, 0.06, 0.05, 1)); bmesh.ops.create_cube(bm, size=1, matrix=M_); bm.faces.ensure_lookup_table()
        for f_ in bm.faces[n0:]: f_.material_index = 2 + q % 3
    cr = T.toon("ds_crust", "#dd9040"); out = []
    for nm, b_ in (("", b0), ("s", bm)): me = bpy.data.meshes.new(f"mini{k}{nm}"); b_.to_mesh(me); b_.free(); out.append(me)
    for me in out:
      for m in (cr, T.toon(f"ds_ic{k}", ICE[k], gloss=0.5), tc("#ffffff"), tc("#ffd23f" if k not in (4,) else "#ff4f6d"), tc("#3fa7ff" if k != 5 else "#ff4f6d")): me.materials.append(m)
    return out
MINI = [_mini_mesh(k) for k in range(8)]; _mn = [0]
def mini(k, loc, s=0.10, rot=(0, 0, 0), c=W):
    o = bpy.data.objects.new(f"mn{_mn[0]}", MINI[k % 8][0]); q = bpy.data.objects.new(f"mns{_mn[0]}", MINI[k % 8][1]); _mn[0] += 1; T.link(o, c); T.link(q, "noline")
    for e in (o, q): e.location = loc; e.scale = (s,) * 3; e.rotation_euler = rot
    return o
def big_donut(loc, s):
    """the sign over the counter: a giant pink donut standing on the wall, with a bite-free ring of bulbs"""
    o = mini(0, loc, s, (D2(90), 0.3, 0)); o.name = "bigsign"
    torus("bs_rim", s * 1.16, 0.035, (loc[0], YB - 0.05, loc[2]), (D2(90), 0, 0), TEAL, seg=48)
    for i in range(18): a = i * math.tau / 18; T.ell(f"bulb{i}", (0.034,) * 3, (loc[0] + s * 1.16 * math.cos(a), YB - 0.10, loc[2] + s * 1.16 * math.sin(a)), M["lampg"], seg=10, rings=6)
def room():
    f = T.box("floor", (6, 10, 0.1), (0, 0, -0.05), FLOOR); T.uv_box(f, 1.7); f.visible_shadow = False
    w = T.box("bwall", (XR - XL + 0.4, 0.15, HC), (0, YB + 0.075, HC / 2), WALL); T.uv_box(w, 1.6)
    p = T.box("btile", (XR - XL, 0.03, 1.25), (0, YB - 0.015, 0.625), TILE); T.uv_box(p, 1.0); T.box("btrim", (XR - XL, 0.06, 0.06), (0, YB - 0.03, 1.27), WHITE)
    for s, x in ((1, XR), (-1, XL)):
        o = T.box(f"swall{s}", (0.15, 9, HC), (x + s * 0.075, YB - 4.5, HC / 2), WALL); T.uv_box(o, 1.6); o.visible_shadow = False
        o = T.box(f"stile{s}", (0.03, 9, 1.25), (x - s * 0.015, YB - 4.5, 0.625), TILE); T.uv_box(o, 1.0); o.visible_shadow = False
        T.box(f"strim{s}", (0.06, 9, 0.06), (x - s * 0.03, YB - 4.5, 1.27), WHITE).visible_shadow = False
    o = T.box("ceil", (XR - XL + 0.4, 9, 0.1), (0, YB - 4.5, HC + 0.05), tc("#fff1dc")); o.visible_shadow = False
    # scalloped awning over the shelves, sign, giant donut, menu
    for i in range(12):
        x = XL + (i + 0.5) * (XR - XL) / 12; c = (PINK, WHITE)[i % 2]; w_ = (XR - XL) / 12
        T.box(f"aw{i}", (w_, 0.42, 0.05), (x, YB - 0.20, 3.10), c, rot=(0.32, 0, 0)); T.cyl(f"awc{i}", w_ / 2, 0.03, (x, YB - 0.41, 3.02), c, seg=20, rot=(D2(90), 0, 0))
    big_donut((0.70, YB - 0.16, 2.24), 0.42)
    b = T.box("menu", (0.92, 0.04, 1.10), (-0.92, YB - 0.03, 2.28), T.toon("ds_menu", "#ffffff", tex=tex("ds_menu", (460, 550), _menu), ao=False)); uvplane(b); fr = MB()
    for s in (-1, 1): fr.box((1.02, 0.07, 0.06), (-0.92, YB - 0.04, 2.28 + s * 0.57)); fr.box((0.06, 0.07, 1.10), (-0.92 + s * 0.48, YB - 0.04, 2.28))
    fr.obj("menufr", GOLD, W, 0.8)
    # wall shelf with standing donuts, jars, cups
    for z in (1.42,):
        T.box(f"wsh{z}", (3.9, 0.30, 0.05), (0, YB - 0.16, z), WOODT)
        for i, x in enumerate(np.arange(-1.75, 1.80, 0.27)): mini(i * 3 + 1, (x, YB - 0.16, z + 0.145), 0.12, (D2(78), 0, 0.2 * math.sin(i * 2)))
    # espresso machine and jars on the back counter
    T.box("bk", (3.9, 0.45, 0.88), (0, YB - 0.24, 0.44), TEAL); T.box("bkt", (4.0, 0.50, 0.05), (0, YB - 0.26, 0.90), WOODT)
    T.box("esp", (0.55, 0.32, 0.38), (-1.05, YB - 0.24, 1.115), STEEL_); T.box("esp2", (0.57, 0.10, 0.10), (-1.05, YB - 0.42, 1.25), PINK)
    for i, c in enumerate(("#ff8fb4", "#ffd23f", "#7fdcc0")): T.cyl(f"jar{i}", 0.07, 0.24, (0.95 + 0.22 * i, YB - 0.25, 1.045), tc(c), seg=18); T.cyl(f"jarl{i}", 0.075, 0.05, (0.95 + 0.22 * i, YB - 0.25, 1.19), WHITE, seg=18)
    # pendant lamps
    for i, (x, y) in enumerate(((-1.25, 1.35), (0.0, 1.35), (1.25, 1.35))):
        rod(f"lc{i}", (x, y, HC), (x, y, 2.86), 0.012, M["dark"]); T.cyl(f"ls{i}", 0.20, 0.15, (x, y, 2.80), (TEAL, GOLD, TEAL)[i], seg=24, r2=0.05); T.ell(f"lg{i}", (0.085,) * 3, (x, y, 2.73), M["lampg"], seg=16, rings=10)
        for n_ in (f"ls{i}", f"lc{i}", f"lg{i}"): bpy.data.objects[n_].visible_shadow = False
def case():
    """the glass counter: base, three stepped shelves of donuts, posts and a white top. No glass faces (they would hide the drawn lines): glints only"""
    y0, y1, X = 0.95, 1.50, 1.95; b = MB(); b.box((2 * X, y1 - y0, 0.34), (0, (y0 + y1) / 2, 0.17)); b.obj("cs_base", PINK, W, 1.0); T.box("cs_kick", (2 * X + 0.04, y1 - y0 + 0.04, 0.06), (0, (y0 + y1) / 2, 0.36), WHITE)
    for i in range(13): T.cyl(f"cs_dot{i}", 0.055, 0.02, (-X + 0.15 + i * 0.30, y0 - 0.008, 0.18), WHITE, seg=18, rot=(D2(90), 0, 0))
    T.box("cs_back", (2 * X, 0.03, 0.80), (0, y1 - 0.02, 0.78), tc("#2a9fc0")); T.box("cs_top", (2 * X + 0.06, y1 - y0 + 0.05, 0.05), (0, (y0 + y1) / 2, 1.20), WHITE)
    fr = MB()
    for x in np.linspace(-X, X, 5): fr.box((0.03, 0.03, 0.80), (x, y0 + 0.015, 0.78))
    fr.obj("cs_fr", GOLD, W, 0.8)
    for j, (z, yc) in enumerate(((0.40, 1.12), (0.66, 1.22), (0.92, 1.30))):
        if j: T.box(f"cs_s{j}", (2 * X - 0.06, 0.30, 0.02), (0, yc, z - 0.012), STEEL_)
        for i in range(16):
            x = -X + 0.14 + i * 0.245
            mini((i // 2 + j * 3) % 8, (x, yc - 0.02, z + 0.085), 0.108, (D2(48), 0, 0.12 * math.sin(i * 1.7 + j)))
    m = T.flat("glint", "#ffffff", 1.0, alpha=0.30)
    for i, x in enumerate((-1.42, -1.02, 0.62, 1.40)):
        for q, w_ in ((0, 0.07), (0.12, 0.025)):
            bm = bmesh.new(); a = x + q; bm.faces.new([bm.verts.new(p_) for p_ in ((a, y0 - .004, .46), (a + w_, y0 - .004, .46), (a + w_ + .22, y0 - .004, 1.12), (a + .22, y0 - .004, 1.12))]); T.mesh_obj(f"gl{i}{q}", bm, m, "noline", smooth=False).visible_shadow = False
    # on top: cake stand, till, napkins, tip jar
    T.cyl("st_f", 0.10, 0.02, (-1.12, 1.22, 1.235), WHITE, seg=24); rod("st_p", (-1.12, 1.22, 1.23), (-1.12, 1.22, 1.36), 0.022, WHITE); T.cyl("st_t", 0.23, 0.025, (-1.12, 1.22, 1.365), WHITE, seg=32)
    for i in range(5): a = i * math.tau / 5; mini(i + 3, (-1.12 + 0.125 * math.cos(a), 1.22 + 0.125 * math.sin(a), 1.41), 0.088, (0.1, 0, a))
    mini(0, (-1.12, 1.22, 1.475), 0.088)
def table():
    """little round table in front of the kid: checked cloth, open box of donuts, milk, a plate with crumbs"""
    ty, tz, R_ = -0.74, 0.44, 0.52
    t = T.cyl("tb_t", R_, 0.03, (0, ty, tz + 0.0075), CLOTH, seg=48); T.uv_box(t, 0.52); T.cyl("tb_e", R_ + 0.012, 0.05, (0, ty, tz - 0.030), PINK, seg=48); rod("tb_p", (0, ty, 0.03), (0, ty, tz - 0.04), 0.04, STEEL_); T.cyl("tb_f", 0.24, 0.03, (0, ty, 0.015), STEEL_, seg=30)
    z = tz + 0.0235; cx, cy, w, d, h = 0.215, ty - 0.03, 0.40, 0.29, 0.085; b = MB()
    b.box((w, d, 0.008), (cx, cy, z + 0.004)); b.box((w, 0.008, h), (cx, cy - d / 2, z + h / 2)); b.box((w, 0.008, h), (cx, cy + d / 2, z + h / 2)); b.box((0.008, d, h), (cx - w / 2, cy, z + h / 2)); b.box((0.008, d, h), (cx + w / 2, cy, z + h / 2)); b.obj("bx", tc("#ff9fc0"), W, 1.0)
    for i in range(3):
        for j in range(2): mini((1, 4, 3, 2, 5, 7)[i + 3 * j], (cx + (i - 1) * 0.128, cy + (j - 0.5) * 0.135, z + 0.052), 0.063, (0, 0, i + j))
    T.cyl("mk", 0.047, 0.13, (-0.32, ty + 0.10, z + 0.065), T.toon("ds_milk", "#ffffff", gloss=0.5), seg=24, r2=0.056); T.cyl("mkb", 0.0545, 0.035, (-0.32, ty + 0.10, z + 0.07), TEAL, seg=24); rod("straw", (-0.32, ty + 0.10, z + 0.02), (-0.285, ty + 0.10, z + 0.215), 0.0075, PINK)
    T.cyl("pl", 0.075, 0.014, (-0.17, ty - 0.17, z + 0.007), TEAL, seg=32, r2=0.125); T.cyl("pl2", 0.085, 0.003, (-0.17, ty - 0.17, z + 0.015), tc("#7fe0d8"), seg=32)
    mini(3, (-0.19, ty - 0.155, z + 0.042), 0.075, (0, 0, 0.6)); mini(6, (-0.135, ty - 0.19, z + 0.078), 0.075, (0.18, -0.42, 0.2)); rr = random.Random(9)
    for i in range(16):                                                             # spilt sprinkles
        a, q = rr.uniform(0, math.tau), rr.uniform(0.15, 0.26); T.box(f"spk{i}", (0.017, 0.006, 0.005), (-0.12 + q * math.cos(a) * 1.1, ty - 0.16 + q * math.sin(a) * 0.8, z + 0.0025), tc(SPR[i % 4]), c="noline", rot=(0, 0, a * 3)) if q * math.cos(a) * 1.1 < 0.11 else None
sun.rotation_euler = V((0.46, 0.80, -1.0)).to_track_quat("-Z", "Y").to_euler()
room(); case(); table()
for i, (x, y) in enumerate(((-1.72, 0.35), (1.72, 0.35))):                         # stools at the sides
    T.cyl(f"sl{i}", 0.17, 0.07, (x, y, 0.60), TEAL, seg=28); T.cyl(f"slb{i}", 0.175, 0.025, (x, y, 0.565), GOLD, seg=28); rod(f"slp{i}", (x, y, 0.03), (x, y, 0.56), 0.025, STEEL_); T.cyl(f"slf{i}", 0.15, 0.03, (x, y, 0.015), STEEL_, seg=24)
finish_uv()

# ================================================================ cast and moving props
DR, Dr = 0.150, 0.066; DN = donut("bigdn", DR, Dr, "#ff6fae", 46, ol=0.019)
k_ = kid(); keeper = Act(Char("kp", shirt="#23aeb0", hair="#2a2430", apron="#ffffff", moustache=True, hair_style="none"), 17); shell_hat(keeper.ch, "paper", "#ff8fb4", 0.42, -0.30, -0.05, 1.09); 
DNP = [o for o in DN.children_recursive if o.type == "MESH"]
def glow(mat, k, shade=None):
    """emission strength of a character material (he stands in the dim corner of the lens)"""
    n = bpy.data.materials[mat].node_tree.nodes
    next(e for e in n if e.bl_idname == "ShaderNodeEmission").inputs["Strength"].default_value = k
    if shade: next(m for m in n if m.bl_idname == "ShaderNodeMix").inputs["B"].default_value = shade
glow("skin_kp", 1.32, (0.93, 0.92, 0.96, 1)); PO.P["vig"] *= 0.45                 # lighter lens corners: the low half of part A sat in them
Q = qmark(); Q.data.materials[0] = soft("qm2", "#ffd021", shade=(0.96, 0.66, 0.40), lo=0.0, hi=0.9); _hull(Q, 0.020, taper=0.0)
stars = [star(f"st{i}", "#ffe04a") for i in range(5)]; tick = [star(f"tk{i}", "#ffffff") for i in range(5)]
for o in stars + tick + [Q]: o.visible_shadow = False
INKM = T.flat("limb_ink", INK); FR = 0.0150
class Finger:
    """a bent ink finger from the hand dot to a tip"""
    N_ = 7
    def __init__(s, n): s.g = [rod(f"{n}_{q}", (0, 0, 0), (0, 0, 1), FR, INKM, c="noline") for q in range(s.N_)]; s.j = [T.ell(f"{n}_j{q}", (FR,) * 3, (0, 0, 0), INKM, c="noline", seg=12, rings=8) for q in range(s.N_)]
    def put(s, p0, p1, p2):
        p0, p1, p2 = V(p0), V(p1), V(p2); s.tip = p2; pt = [p0 * (1 - u) ** 2 + p1 * 2 * u * (1 - u) + p2 * u * u for u in np.linspace(0, 1, s.N_ + 1).tolist()]
        for q in range(s.N_): T.stick(s.g[q], pt[q], pt[q + 1], FR); s.j[q].location = pt[q + 1]
    def hide(s): s.put((0, 0, -9), (0, 0, -9.01), (0, 0, -9.02))
FG = [Finger("fg0"), Finger("fg1")]
HOLE = _em("hole"); HR = 0.062
for i in range(9):                                                                  # "the hole": a dashed ring, picked up between two fingers
    a0 = i * math.tau / 9; bm = bmesh.new(); rows = []
    for q in range(6):
        a = a0 + q / 5 * math.tau / 9 * 0.60; rows.append([bm.verts.new(((HR + 0.0090 * math.cos(b)) * math.cos(a), (HR + 0.0090 * math.cos(b)) * math.sin(a), 0.0090 * math.sin(b))) for b in np.linspace(0, math.tau, 9)[:-1]])
    for r0, r1 in zip(rows, rows[1:]):
        for j in range(8): bm.faces.new((r0[j], r1[j], r1[(j + 1) % 8], r0[(j + 1) % 8]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"dash{i}", bm, T.flat("dashw", "#ffe04a", 1.0), "noline"); o.parent = HOLE; o.visible_shadow = False; _hull(o, 0.0075, taper=0.0)
def world(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def face_dir(o, c, n, spin=0.0):
    """donut centre at c, icing side along n"""
    n = V(n).normalized(); x = V((0, 0, 1)).cross(n).normalized(); y = n.cross(x); o.location = c; o.rotation_euler = (Matrix((x, y, n)).transposed() @ Matrix.Rotation(spin, 3, "Z")).to_euler()
    return x, y, n
def rim(c, fr, deg, k=1.0):
    """point on the outer edge of the donut, deg counter-clockwise on screen from the right"""
    x, y, n = fr; a = D2(deg); return c + (x * math.cos(a) + y * math.sin(a)) * (DR + Dr) * k
def reach(f, *want):
    for s, w in want:
        e = (k_.ch.hand_world(s) - w).length
        if e > 0.012: print(f"REACH {f} {s} {e:.3f}", flush=True)
def hp(p): return k_.ch.head.matrix_world @ V(p)
def off(*obs):
    for o in obs: o.location = (0, 0, -9)

# ================================================================ part A
def part_a(f):
    t = f - A0; h = f - A_HOLES; pop = ss((h + 3) / 5); w = 0.05 * math.exp(-max(0, h - 2) / 6) * math.cos(max(0, h - 2) * 0.7) * (h >= 2)
    ex = "sh_pop" if h >= -1 else "sh_peep"; lk = 0 if t < 8 else -1 if t < 15 else 1 if t < 22 else 0
    k_.at(0.06, 0, 4)
    kw = dict(expr=ex, look=lk, nb=t < 14 or h > -4, head_tilt=0.05 * math.sin(f * 0.10), head_nod=-0.02, head_yaw=-0.28, lean=0.02 + 0.05 * pop + w)
    k_.pose(f, **kw); eye = hp((EU * RX, -RY * 0.90, -EV * RZ)); d = (cam.matrix_world.translation - eye).normalized()
    c = eye + d * (0.105 + 0.028 * pop + 0.2 * w); fr = face_dir(DN, c, d + V((0.05 * math.sin(f * 0.13), 0, 0.05 * math.cos(f * 0.10))), 0.10 * math.sin(f * 0.09) + 0.35 * ss((h + 3) / 9))
    r_, l_ = rim(c, fr, 236), rim(c, fr, -52); r_ += d * 0.03; l_ += d * 0.03
    k_.pose(f, armR=r_, armL=l_, **kw); reach(f, ("R", r_), ("L", l_))
    e = 1 + 0.12 * math.exp(-t / 5) * math.cos(t * 0.75) + 0.12 * math.exp(-max(0, h) / 6) * math.cos(max(0, h) * 0.6) * (h >= 0)
    Q.location = (0.02, 0.0, 1.462 + 0.012 * math.sin(f * 0.17)); Q.scale = (1.05 * (2 - e) ** 0.5, 1.0, 1.05 * e); Q.rotation_euler = (0, 0.10 * math.sin(f * 0.16 + 0.6), D2(6))
    for g in FG: g.hide()
    off(HOLE); 
    for o in stars + tick: o.scale = (0,) * 3

# ================================================================ part B
SP = ((-0.56, 1.02), (-0.44, 1.17), (-0.57, 0.80), (-0.33, 1.20), (-0.60, 0.92))
def key(f, ks):
    """smooth path through (frame, point) keys"""
    if f <= ks[0][0]: return V(ks[0][1])
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: return V(p).lerp(V(q), ss((f - a) / (b - a)))
    return V(ks[-1][1])
def part_b(f):
    t = f - B0; off(Q); turn = ss((f - B_TURN + 2) / 13); love = 1 - ss((f - B_REAL + 2) / 6); sway = math.sin(t * 0.14) * love; bite = f - B_BITE; still = 1 - ss((f - B_HOLD + 6) / 6)
    k_.at(0.07, 0, lerp(-20, -18, turn))
    if f < B_REAL: ex, lk = "sh_adore", -1
    elif turn < 0.72: ex, lk = "sh_blank", (-1 if turn < 0.35 else 0)
    elif f < B_LIFT - 3: ex, lk = "sh_dead", 0
    elif f < B_LIFT + 1: ex, lk = "sh_dead", -1
    elif bite < 0: ex, lk = "sh_gape", 0
    elif bite < 3: ex, lk = "sh_chomp", 0
    elif f < B_HOLD: ex, lk = ("sh_chewa", "sh_chewb")[(bite // 2) % 2], 0
    else: ex, lk = "sh_dead", 0
    dip = ss((f - B_LIFT) / 6) * (1 - ss((f - B_BITE - 2) / 6)); ch = bump(f, B_BITE + 0.5, 3)
    kw = dict(expr=ex, look=lk, nb=f > B_REAL - 3, breathe=f < B_HOLD, head_yaw=lerp(-0.42, 0.24, turn), head_tilt=(0.10 + 0.05 * sway) * love + 0.05 * ch, head_nod=lerp(0.08, 0.0, turn) + 0.10 * dip + 0.06 * ch, lean=0.04 + 0.05 * love + 0.05 * dip)
    k_.pose(f, **kw)
    # the donut: held out to the side, comes in to the chest as the kid turns to us
    c = V((-0.275, -0.225, 0.86)).lerp(V((-0.170, -0.215, 0.775)), turn) + V((0.012 * sway, 0, 0.010 * math.sin(t * 0.14 + 1) * love)); pk = ss((f - B_PICK + 3) / 6) * (1 - ss((f - B_LIFT - 2) / 9)); c += V((0.0, -0.045, 0)) * pk; n = V((-0.30, -1, 0.12)).lerp(V((-0.10, -1, 0.10)), turn).lerp(V((0.72, -1, 0.10)), pk) + V((0.10 * sway, 0, 0))
    fr = face_dir(DN, c, n, 0.4 + 0.12 * sway); x, y, n = fr; r_ = rim(c, fr, lerp(316, 303, turn)) + n * 0.035
    # the left hand: rest -> behind the donut, finger through the hole -> round the side to the front, pinch -> mouth
    side = world(k_, (0.175, -0.10, 0.58)); beh = c - n * 0.105 + x * 0.030 - y * 0.012; tip0 = c + V((0, -0.375, 0)); pinch = c + n * 0.095 + x * 0.085 + y * 0.020; m = hp((0.02 * RX, -RY - 0.025, -0.36 * RZ)); atm = m + V((0.090, -0.045, -0.030))
    p_ = key(f, ((B_POKE - 12, world(k_, (0.17, -0.10, 0.60))), (B_POKE - 4, beh - n * 0.05 + x * 0.05), (B_POKE + 2, beh), (B_TURN - 2, beh), (B_TURN + 2, beh - n * 0.02 + x * 0.16), (B_TURN + 7, side), (B_PICK - 1, side), (B_PICK + 2, side.lerp(pinch, 0.5) + V((0.05, -0.10, 0.05))), (B_LIFT - 1, pinch), (B_LIFT, pinch), (B_BITE - 1, atm), (B_BITE + 4, atm), (B_HOLD, atm + V((0.050, -0.01, -0.050)))))
    k_.pose(f, armR=r_, armL=p_, poles={"R": (0.3, 0.2, -0.3), "L": V((0.4, 0.25, -0.2)).lerp(V((0.30, -0.40, -0.35)), ss((f - B_PICK) / 3) * (1 - ss((f - B_LIFT - 1) / 5)))}, **kw); reach(f, ("R", r_), ("L", p_)); hw = k_.ch.hand_world("L")
    out = ss((f - B_POKE + 2) / 5) * (1 - ss((f - B_TURN + 3) / 4)); wig = math.sin((f - B_POKE) * 0.75) * ss((f - B_POKE - 3) / 3) * love
    pin = ss((f - B_PICK - 2) / 3)
    if out > 0.02:                                                                  # one finger pointing through the hole, bending up over the icing
        mid = hw.lerp(c + n * 0.055 + x * 0.012, out); FG[0].put(hw, mid, mid + (n * 0.055 + y * 0.100 + x * (0.055 * wig - 0.012)) * out); FG[1].hide()
    elif pin > 0:                                                                   # thumb and finger
        a = (pinch - x * 0.0 - hw).length; g = -x if f < B_LIFT + 1 else (-x).lerp(V((-1, 0.10, 0.30)), ss((f - B_LIFT) / 5)); g.normalize(); u = (y - g * y.dot(g)).normalized(); op = 0.018 + 0.016 * (1 - ss((f - B_LIFT + 3) / 3))
        for q, s in ((0, 1), (1, -1)): FG[q].put(hw, hw + (g * 0.036 + u * s * 0.030) * pin, hw + (g * 0.070 + u * s * op * 0.6) * pin)
    else:
        for q in FG: q.hide()
    # the hole itself comes along, dashed, and is gone at the bite
    v = ss((f - B_LIFT + 2) / 3)
    if v > 0.05 and bite < 0:
        g = (FG[0].tip + FG[1].tip) / 2; k = lerp(1.0, 0.80, ss((f - B_LIFT) / 6)); cc = c + n * 0.045; go = ss((f - B_LIFT) / 3); q = cc.lerp(g + (g - hw).normalized() * HR * k * 0.98, go)
        face_dir(HOLE, q, n.lerp(V((0, -1, 0.05)), go), f * 0.03); HOLE.scale = (k * v,) * 3
    else: off(HOLE)
    for i, o in enumerate(tick):                                                    # snap marks of the bite
        u = (bite + 0.5) / 6; a = D2(150 + 60 * i) if i < 3 else D2(-30 - 60 * (i - 3)); o.scale = (0,) * 3 if not 0 < u < 1 else (0.034 * math.sin(math.pi * min(1, u + 0.15)),) * 3
        if 0 < u < 1: o.location = m + V((math.cos(a) * 1.15, -0.5, math.sin(a) * 0.8)) * (0.10 + 0.05 * eo(u, 3))
    for i, o in enumerate(stars):                                                   # adoration sparkles
        ph = ((t + 9 * i) % 30) / 20; s = 0 if ph >= 1 else 0.045 * love * math.sin(math.pi * ph); o.scale = (0,) * 3 if s < 0.008 else (s,) * 3
        o.location = V((SP[i][0], -0.32, SP[i][1] + 0.03 * ph)); o.rotation_euler = (0, ph, 0)

def anim(f):
    a = f <= (A1 + B0) / 2
    fk = lambda: V((0.0, -0.28, 1.1))
    cams(f, [(A0, 0, A1, (0.10, -1.95, 1.21), (0.0, 0, 1.17), 45, (0.03, -1.80, 1.18), (0.0, 0, 1.175), 45, -1.5, 3.0, fk, 0.1),
             (B0, 0, B0 + 60, (-0.17, -2.46, 1.10), (-0.07, 0, 0.82), 45, (-0.08, -2.32, 1.08), (-0.05, 0, 0.82), 45, 1.0, 3.0, fk, 0.1),
             (B_TURN + 2, 26, B1, (-0.08, -2.32, 1.08), (-0.05, 0, 0.82), 45, (0.0, -2.18, 1.06), (-0.02, 0, 0.82), 45, 0.0, 3.0, fk, 0.2)])
    glow("shirt_kid", 1.16 if a else 1.0)
    for o in DNP: o.visible_shadow = not a                                          # held right before the face: its shadow would grey the shirt
    (part_a if a else part_b)(f)
    keeper.at(-0.66, 2.05, 14 if a else 16, -9 if a else 0.46)
    keeper.pose(f, ("smile" if a or f < B_TURN + 6 else "neutral"), look=1, head_yaw=0.15, head_tilt=0.04 * math.sin(f * 0.07), armL=(0.17, -0.12, 0.62), armR=(-0.17, -0.12, 0.62))
if __name__ == "__main__": run(anim)
