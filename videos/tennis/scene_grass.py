# "Why are tennis balls yellow?" - the grand English grass court: a stern club official hugs his crate of white balls for 14 more years, then gives in; two spectators fight over green or yellow and the umpire settles it.
import os, sys; os.environ["BLIGHT"] = "day"
from common import *
from common import _em, _hull, _add, _cyl, _p
from PIL import Image, ImageDraw, ImageFont

# ================================================================ timing: the only numbers to change when the voice moves (TIMING.md)
F0, F1 = 713, 980
WALKIN = (709, 733)        # the player strolls in ("Everybody" 720)
TOSS = (715, 728)          # and tosses the yellow ball ("except" 727)
OFFER = 735                # holds it out ("Wimbledon" 742)
NOPE = (745, 767)          # the official shakes his head
PICK = 764                 # takes a white ball out of the crate ("They" 764, "white" 777)
BACK = 779                 # puts it back ("balls" 784)
SLAM = 788                 # the lid bangs shut
LAPSE = (793, 827)         # "for 14 more years" 793-820: two rounds of the seasons, the board counts 1972 - 1986
SNEAK = 829                # "And yes" 830-844: eyes left, eyes right
TAKE = 842                 # his hand closes on the yellow ball
PEEK = 849                 # he holds it up to his face
CUTB = 861                 # cut to the two spectators ("some people" 862)
GRASS = 874                # "swear" 874: up comes the tuft of grass
LEMON = 884                # "the ball" 884: up comes the lemon
GREEN = 901                # "green" 901: both shove their proof at the ball
BANG = 915                 # both bang the table, the ball jumps ("But" 919)
CATCH = 930                # the umpire has it ("official" 925, "name" 934)
RAISE = 943                # "is" 944: up it goes
SHINE = 950                # "optic yellow" 950-961
WIN = 962                  # the lemon man celebrates

# ================================================================ helpers
lin = lambda t: max(0.0, min(1.0, t))
def key(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def bump(f, a, b, r=5): return ss((f - a) / r) * (1 - ss((f - b + r) / r))
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def par(root, *os_, ol=0):
    for o in os_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    return root
def show(on, *os_):
    for r in os_:
        r = r.ch.root if isinstance(r, Act) else r
        for o in [r, *r.children_recursive]: o.hide_render = not on
def grip(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > .02: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def base(m): return m.node_tree.nodes[m["base"]].outputs[0]
def mixc(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))
AO, AYAW = V((-4.2, -1.0, 0)), -25            # shot A has its own corner of the court, seen at an angle
def aw(x, y, z=0.0): return AO + Matrix.Rotation(D2(AYAW), 3, "Z") @ V((x, y, z))

# ================================================================ materials that follow the seasons
H = T.hexrgb
G1 = T.toon("tg_g1", "#5cc43a", ao=False); G2 = T.toon("tg_g2", "#48ad33", ao=False); BLADE = T.toon("tg_bl", "#4fb535", ao=False)
SEAS = {G1: ("#5cc43a", "#dcb83e", "#eaf2ff", "#7edb4a"), G2: ("#48ad33", "#c9a334", "#d3e2fa", "#66c83c"), BLADE: ("#4fb535", "#c9a23a", "#cfe3e6", "#7fe04a")}
IVY = T.toon("tg_ivy", "#ffffff", tex=P.leaves("tg_ivy", "#3f8a3a", seed=71), shadow=(.40, .50, .74))
LTINT = ((1, 1, 1, 1), (5.2, .95, .5, 1), (8.0, 3.1, 15, 1), (2.2, 1.35, 1.2, 1))       # leaves: green, orange, snowed over, fresh
CREAM = T.toon("tg_cream", "#fff3d6"); WHT = T.toon("tg_white", "#ffffff"); LINE = T.toon("tg_line", "#ffffff", ao=False); DGRN = T.toon("tg_dgrn", "#1f6a4a"); WOODW = soft("tg_ww", "#ffffff", shade=(.74, .74, .90), lo=0., hi=1.2)
SNOW = soft("tg_snow", "#ffffff", shade=(.80, .86, 1.0), lo=0., hi=1.1)
def seasons(f):
    """0 summer, 1 autumn, 2 winter, 3 spring; runs round twice during the time-lapse"""
    u = lin((f - LAPSE[0]) / (LAPSE[1] - LAPSE[0])); t = 8 * (.35 * ss(u) + .65 * u); q = int(t) % 4; k = ss((t - int(t) - .30) / .70)
    return t, q, k
def paint_seasons(f):
    t, q, k = seasons(f); n = (q + 1) % 4
    for m, c in SEAS.items(): base(m).default_value = mixc(H(c[q]), H(c[n]), k)
    for m in (*LEAF, IVY): base(m).default_value = mixc(LTINT[q], LTINT[n], k)
    return t, (k if n == 2 else 1 - k if q == 2 else 0)

# ================================================================ the court
def court():
    bm = bmesh.new()                                                   # mown stripes, one flat sheet without ink
    for i in range(34):
        fc = bm.faces.new([bm.verts.new(p) for p in ((-16 + i, -10, 0), (-15 + i, -10, 0), (-15 + i, 16, 0), (-16 + i, 16, 0))]); fc.material_index = i % 2
    T.mesh_obj("gr0", bm, [G1, G2], "noline", smooth=False); T.box("grf", (90, 60, .1), (0, 45, -.07), G2, c="noline")
    m = MB(); Y0, Y1 = 2.3, 11.3; z = .004
    for y in (Y0, Y1, Y0 + 1.1, Y1 - 1.1): m.box((23.8, .075, .012), (0, y, z))
    for x in (-11.9, 11.9): m.box((.10, Y1 - Y0, .012), (x, (Y0 + Y1) / 2, z))
    for x in (-6.4, 6.4): m.box((.075, Y1 - Y0 - 2.2, .012), (x, (Y0 + Y1) / 2, z))
    m.box((12.8, .075, .012), (0, (Y0 + Y1) / 2, z)); m.obj("lines", LINE, "noline")
    n = net("cn", Y1 - Y0 + .9, .86); n.location = (0, (Y0 + Y1) / 2, 0); n.rotation_euler = (0, 0, math.pi / 2)
def lump(name, x0, x1, y, z0, z1, mat, c, d=.10, s=0, st=.34):
    """bulgy ivy skin on a wall"""
    r = random.Random(s); bm = bmesh.new(); nx, nz = int((x1 - x0) / st), max(2, int((z1 - z0) / st * 1.3)); G = [[bm.verts.new((lerp(x0, x1, i / nx), y - r.uniform(0, d) - d * .6 * math.sin(math.pi * j / nz), lerp(z0, z1, j / nz) + (r.uniform(-.06, .10) if j == nz else 0))) for i in range(nx + 1)] for j in range(nz + 1)]
    for p, q in zip(G, G[1:]): [bm.faces.new((p[i], p[i + 1], q[i + 1], q[i])) for i in range(nx)]
    o = T.mesh_obj(name, bm, mat, c); T.uv_box(o, 1.0); return o
CROWD = []
def stands():
    X0, X1, Y = -9.0, 17.0, 13.6; xm = (X0 + X1) / 2; L = X1 - X0
    T.box("swall", (L, .3, 1.15), (xm, Y, .575), DGRN); lump("sivy", X0, X1, Y - .16, 0, 1.12, IVY, W, .12, 3); T.box("scap", (L, .42, .09), (xm, Y, 1.20), CREAM)
    for i in range(4): T.box(f"stp{i}", (L, .75, .3), (xm, Y + .60 + .72 * i, 1.0 + .42 * i), T.toon("tg_step", "#d9c7a4"), c=FAR)
    T.box("sback", (L, .2, 1.4), (xm, Y + 3.3, 2.85), DGRN, c=FAR); T.box("sbackc", (L, .3, .12), (xm, Y + 3.3, 3.58), CREAM, c=FAR)
    lump("sivy2", X0, X1, Y + 3.15, 2.0, 3.5, IVY, FAR, .14, 5)
    r = random.Random(5); cols = ("#ff5a7a", "#ffd23f", "#3fa9f5", "#ffffff", "#ff9a3f", "#9a62e0", "#2fc0a0"); hc = ("#5a3a26", "#2b2430", "#d9a03a", "#a34a26", "#f2e2b0")
    for row in range(4):
        B = [bmesh.new() for _ in cols]; hd = bmesh.new(); hr = [bmesh.new() for _ in hc]; ey = bmesh.new()
        def ball_(bm, c, q, sg=12, rg=8): bmesh.ops.create_uvsphere(bm, u_segments=sg, v_segments=rg, radius=1, matrix=Matrix.Translation(V(c)) @ Matrix.Diagonal((*q, 1)))
        n = int(L / .74)
        for i in range(n):
            if r.random() < .06: continue
            x = X0 + .4 + .74 * i + .37 * (row % 2) + r.uniform(-.07, .07); y = Y + .55 + .72 * row; z = 1.15 + .42 * row
            ball_(B[r.randrange(len(cols))], (x, y, z + .22), (.17, .14, .27)); ball_(hd, (x, y - .02, z + .68), (.235, .22, .22), 16, 10); h = r.randrange(len(hc)); ball_(hr[h], (x, y + .04, z + .765), (.25, .225, .175), 14, 8)
            if h == 4: ball_(hr[h], (x, y + .01, z + .76), (.36, .33, .03), 16, 6)
            for s in (-1, 1): ball_(ey, (x + s * .075, y - .235, z + .67), (.020, .012, .032), 8, 6)
        for q, m, nm in [*[(b, tc(c), "b") for b, c in zip(B, cols)], (hd, soft("tg_face", "#fbf8f4", lo=0, hi=1.2), "h"), *[(b, tc(c), "r") for b, c in zip(hr, hc)], (ey, INKF, "e")]: o = T.mesh_obj(f"cr{row}{nm}", q, m, FAR); CROWD.append((o, row))
    # club house, ivy on it, trees
    cx, cy = 7.2, 21.0; T.box("ch0", (8.5, 4, 5.2), (cx, cy, 2.6), T.toon("tg_brk", "#ffffff", tex=P.brick("tg_brk", "#c9694a", "#8a4a40")), c=FAR); bm = bmesh.new(); a = [bm.verts.new((cx + x, cy - 2.4, z)) for x, z in ((-4.7, 5.2), (4.7, 5.2), (3.2, 6.9), (-3.2, 6.9))]; b = [bm.verts.new((v.co.x, cy + 2.4, v.co.z)) for v in a]; bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % 4], a[(i + 1) % 4])) for i in range(4)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); T.mesh_obj("chr", bm, tc("#5a6aa0"), FAR, smooth=False)
    m = MB(); w = MB()
    for i in range(5): x = cx - 3.4 + 1.7 * i; m.box((1.0, .12, 1.35), (x, cy - 2.03, 4.35)); w.box((.74, .14, 1.08), (x, cy - 2.06, 4.35))
    m.box((8.8, .3, .2), (cx, cy - 2.1, 5.2)); m.obj("chw", CREAM, FAR); w.obj("chg", tc("#4a74c4"), FAR); lump("chi", cx - 4.2, cx - 2.5, cy - 2.1, 2.5, 5.0, IVY, FAR, .3, 8); lump("chi2", cx + 2.6, cx + 4.2, cy - 2.1, 2.5, 4.6, IVY, FAR, .3, 9)
    for i, (x, y, h, r_) in enumerate(((-9.5, 19, 2.6, 2.1), (-5.6, 20.5, 2.9, 2.4), (-1.4, 19.5, 2.5, 2.0), (1.6, 22, 3.1, 2.3), (13.4, 20, 2.8, 2.4), (17.5, 21, 2.9, 2.5), (21.5, 20, 2.8, 2.4), (-13.5, 20, 2.8, 2.4))): tree(f"tr{i}", x, y, h * .75, c=FAR, r=r_ * .72, seed=i, low=True)
CL = []
def clouds():
    for i, (x, z, s) in enumerate(((-26, 14.5, 1.5), (-15, 11.0, 1.9), (-4, 16.5, 1.7), (5, 11.5, 1.6), (15, 15.0, 2.0), (25, 11.2, 1.8), (35, 16.5, 1.6), (44, 13.0, 1.9))):
        e = _em(f"cle{i}"); n0 = set(bpy.data.objects); cloud(f"cl{i}", 0, 0, 0, s, 40 + i); par(e, *[o for o in bpy.data.objects if o not in n0]); CL.append((e, x, z))
    for n_ in CLOUD.node_tree.nodes:
        if n_.bl_idname == "ShaderNodeEmission": n_.inputs["Strength"].default_value = 1.15
def drift(f):
    d = .02 * (f - F0) + 150 * (lambda u: u + .0)(ss(lin((f - LAPSE[0] + 2) / (LAPSE[1] - LAPSE[0] + 6))) * .5 + .5 * lin((f - LAPSE[0]) / (LAPSE[1] - LAPSE[0])))
    for e, x, z in CL: e.location = (-32 + (x + 32 + d) % 84, 46, z)

# ================================================================ score board with the year
class Board:
    def __init__(s):
        s.r = _em("bd"); w, h = 1.50, .66; par(s.r, box("bd0", w + .16, .10, h + .16, (0, .03, 0), CREAM, .02), box("bd1", w + .04, .10, h + .04, (0, -.005, 0), DGRN, .012), ol=.012)
        for q in (-1, 1): par(s.r, box(f"bdp{q}", .09, .09, 2.3, (q * .62, .10, -1.35), CREAM), ol=.010)
        par(s.r, box("bdr", w + .34, .26, .08, (0, .02, h / 2 + .13), DGRN, .02), ol=.010)
        ft = ImageFont.truetype(os.path.join(HERE, "../barberpole/assets/Nunito-Black.ttf"), 400); s.d = []; s.m = {}
        for c in "0123456789":
            im = Image.new("RGB", (320, 512), "#2b2f45"); d = ImageDraw.Draw(im); d.text((160, 256), c, font=ft, fill="#fff6dc", anchor="mm"); d.rectangle((0, 252, 320, 259), fill="#151728"); fn = os.path.join(P.OUT, f"tg_dig{c}.png"); im.save(fn); s.m[c] = emit_tex(f"tg_dig{c}", fn, 1.0)
        for i in range(4):
            bm = bmesh.new(); uv = bm.loops.layers.uv.new(); a, b = .155, .26; fc = bm.faces.new([bm.verts.new(p) for p in ((-a, 0, -b), (a, 0, -b), (a, 0, b), (-a, 0, b))])
            for l, q in zip(fc.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
            o = T.mesh_obj(f"bdd{i}", bm, s.m["0"], "noline", smooth=False); o.location = (-.54 + .36 * i, -.062, 0); o.parent = s.r; s.d.append(o)
        p = aw(.12, 3.1, 2.72); s.r.location = p; s.r.rotation_euler = (0, 0, D2(AYAW))
    def year(s, f):
        u = lin((f - LAPSE[0]) / (LAPSE[1] - 2 - LAPSE[0])) * 14; y = 1972 + int(u + 1e-6)
        for i, (o, c) in enumerate(zip(s.d, str(y))): o.data.materials[0] = s.m[c]
        s.d[3].scale.z = 1 - .55 * (abs((u % 1) - 0) < .3 and 0 < u < 14); s.r.rotation_euler = (0, .012 * math.sin(f * 2.1) * bump(f, *LAPSE, 3), D2(AYAW))

# ================================================================ crate of white balls on its little table
OX, OY = -.36, .02                              # the official (shot A frame)
CX, CY, CW, CD, RIM = OX, OY - .425, .56, .39, .81; BRA = .086
class Crate:
    def __init__(s):
        s.r = _em("crt"); s.r.location = aw(CX, CY); s.r.rotation_euler = (0, 0, D2(AYAW)); p = []; z0 = .565
        for i in range(3):
            z = z0 + .045 + .080 * i
            for y in (-1, 1): p.append(box(f"cr_y{i}{y}", CW, .024, .070, (0, y * CD / 2, z), OAK2, .006))
            for x in (-1, 1): p.append(box(f"cr_x{i}{x}", .024, CD - .02, .070, (x * CW / 2, 0, z), OAK2, .006))
        for x in (-1, 1):
            for y in (-1, 1): p.append(box(f"cr_c{x}{y}", .05, .05, RIM - z0, (x * (CW / 2 - .005), y * (CD / 2 - .002), (z0 + RIM) / 2), OAK, .006))
        p.append(box("cr_top", .74, .52, .045, (0, 0, z0 - .024), OAK, .012)); p.append(box("cr_apr", .62, .40, .07, (0, 0, z0 - .08), OAK2, .008))
        for x in (-1, 1):
            for y in (-1, 1): p.append(rod(f"cr_l{x}{y}", V((x * .29, y * .18, z0 - .05)), V((x * .33, y * .21, 0)), .024, OAK, c="noline"))
        par(s.r, *p, ol=.0065); par(s.r, box("cr_in", CW - .02, CD - .02, .10, (0, 0, .67), T.flat("tg_in", "#5a3550", 1.0)))
        s.b = []
        for i in range(6):
            b = ball(f"wb{i}", BRA, "white"); b.parent = s.r; b.location = (-.178 + .178 * (i % 3), -.092 + .184 * (i // 3), RIM - .052); b.rotation_euler = (i * 1.3, i * .7, i * 2.1); s.b.append(b)
        s.l = _em("lid"); s.l.parent = s.r; s.l.location = (-CW / 2, 0, RIM)
        par(s.l, box("lid0", CW + .03, CD + .03, .065, (CW / 2, 0, .034), OAK2, .012), *[box(f"lid{q}", .055, CD + .06, .080, (CW / 2 + q * .20, 0, .036), OAK, .01) for q in (-1, 1)], ol=.0065)
        s.sn = box("lidsn", CW + .05, CD + .07, .075, (0, 0, .025), SNOW, .030); s.sn.data.transform(Matrix.Translation((0, 0, .025))); s.sn.location = (CW / 2, 0, .068); s.sn.parent = s.l; _hull(s.sn, .005, taper=0.0)
    def lid(s, f):
        a = key(f, (SLAM - 7, 101.), (SLAM - 4, 107.), (SLAM, 0.), e=lambda t: lin(t) ** 1.7); t = f - SLAM
        if t > 0: a = 9 * math.exp(-t / 2.2) * abs(math.sin(t * 1.0))
        s.l.rotation_euler = (0, -D2(a), 0); return a
    def lidpt(s, u, y, h, a): return aw(CX, CY) + Matrix.Rotation(D2(AYAW), 3, "Z") @ (V((-CW / 2, 0, RIM)) + Matrix.Rotation(-D2(a), 3, "Y") @ V((u, y, h)))
def web(name, c, u, v, n=4, k=4):
    """cobweb in the corner c between the edges u and v; root in the corner so it can grow"""
    r = _em(name); r.location = c; m = T.flat("tg_web", "#f6f3ff", 1.0); u, v = V(u), V(v); D = [u.lerp(v, i / n) * (1 - .16 * math.sin(math.pi * i / n)) for i in range(n + 1)]
    for i, d in enumerate(D): q = rod(f"{name}r{i}", V((0, 0, 0)), d, .0034, m, c="noline"); q.parent = r; q.visible_shadow = False
    for j in range(1, k + 1):
        t = j / (k + .3)
        for i in range(n):
            a, b = D[i] * t, D[i + 1] * t; mid = (a + b) / 2 * .90
            for q, (g, h) in enumerate(((a, mid), (mid, b))): o = rod(f"{name}a{j}{i}{q}", g, h, .0027, m, c="noline"); o.parent = r; o.visible_shadow = False
    return r
def spider():
    r = _em("spd"); par(r, T.ell("spb", (.030, .026, .032), (0, 0, 0), T.toon("tg_sp", "#5a3a8a", gloss=.4), "noline", 16, 10), T.ell("sph", (.019, .018, .018), (0, -.012, -.036), T.toon("tg_sp", "#5a3a8a"), "noline", 14, 8), ol=.004)
    for s in (-1, 1):
        par(r, T.ell(f"spe{s}", (.008, .005, .009), (s * .009, -.030, -.038), T.flat("tg_ew", "#ffffff"), "noline", 8, 6), T.ell(f"spi{s}", (.0035, .003, .004), (s * .008, -.035, -.040), INKF, "noline", 8, 6))
        for i in range(4): a = -.7 + .5 * i; k = V((s * .055, -.004, .030 - a * .035)); par(r, rod(f"spl{s}{i}", V((s * .02, 0, 0)), k, .0032, INKF, c="noline"), rod(f"spm{s}{i}", k, V((s * .070, -.006, -.018 - a * .045)), .0032, INKF, c="noline"))
    t = _em("spt"); par(t, rod("sptr", V((0, 0, 0)), V((0, 0, -1)), .0026, T.flat("tg_web", "#f6f3ff", 1.0), c="noline")); return r, t
def tuft(name, x, y, h=.2, n=9, seed=0, w=.07, mat=None, c="noline"):
    r = random.Random(seed); bm = bmesh.new()
    for i in range(n):
        a = r.uniform(0, math.tau); q = r.uniform(.1, 1) * w; b = V((math.cos(a) * q, math.sin(a) * q, 0)); hh = h * r.uniform(.6, 1.1); tip = b * 2.0 + V((0, 0, hh)); mid = b * 1.25 + V((0, 0, hh * .55)); s = V((-math.sin(a), math.cos(a), 0)) * .011 if n > 5 else V((.011, 0, 0)); s = V((.011, .004 * math.sin(a), 0))
        vs = [bm.verts.new(p) for p in (b - s, b + s, mid + s * .8, tip, mid - s * .8)]; bm.faces.new(vs)
    o = T.mesh_obj(name, bm, mat or BLADE, c, smooth=False); o.location = (x, y, 0); return o
class Falling:
    """leaves, snow and blossom that race past in the time-lapse"""
    def __init__(s):
        r = random.Random(3); s.p = []
        for cyc in range(2):
            for kind, n, t0, cols in (("leaf", 16, .55, ("#ff9a2e", "#e8542e", "#ffc93a")), ("snow", 30, 1.45, ("#ffffff",)), ("blos", 12, 2.55, ("#ffb0d0", "#ffffff"))):
                for i in range(n):
                    nm = f"fa{cyc}{kind}{i}"; c = cols[i % len(cols)]
                    if kind == "snow": o = T.ell(nm, (.022,) * 3, (0, 0, 0), T.flat("tg_fl", "#ffffff"), "noline", 8, 6)
                    else:
                        bm = bmesh.new(); k = .058 if kind == "leaf" else .030; bm.faces.new([bm.verts.new((k * math.cos(a) * (1.0 if j % 2 == 0 else .62), 0, k * .62 * math.sin(a))) for j, a in enumerate(math.tau * q / 8 for q in range(8))]); o = T.mesh_obj(nm, bm, T.flat("tg_f" + c[1:], c), "noline")
                    o.visible_shadow = False; near = r.random() < .45; s.p.append((o, 4 * cyc + t0 + r.uniform(0, 1.0), r.uniform(-1.15, 1.15), r.uniform(-1.2, -.75) if near else r.uniform(.45, 1.9), r.uniform(1.6, 2.2), r.uniform(0, 9)))
    def pose(s, t):
        for o, t0, x, y, d, ph in s.p:
            u = (t - t0) / d; o.hide_render = not 0 < u < 1
            if 0 < u < 1: o.location = aw(x + .30 * u + .10 * math.sin(ph + u * 7), y, lerp(2.9, .01, u)); o.rotation_euler = (ph + u * 5, ph * 2 + u * 8, ph)

# ================================================================ shot B: the umpire's high chair and the table
CHY, SEAT = 1.02, 1.24
def chair():
    p = []
    for x in (-1, 1):
        for y in (-1, 1): p.append(rod(f"hc_l{x}{y}", V((x * .24, CHY + y * .20, SEAT - .02)), V((x * .37, CHY + y * .34, 0)), .026, WOODW, c="noline"))
        for y in (-.18, .20): p.append(rod(f"hc_a{x}{y}", V((x * .26, CHY + y, SEAT)), V((x * .28, CHY + y, SEAT + .25)), .018, WOODW, c="noline"))
        p.append(box(f"hc_ar{x}", .07, .50, .035, (x * .28, CHY, SEAT + .265), DGRN, .012))
    at = lambda z, y: (.24 + .13 * (1 - z / SEAT), CHY + y * (.20 + .14 * (1 - z / SEAT)))
    for z in (.28, .58): xx, yy = at(z, -1); p.append(rod(f"hc_r{z}", V((-xx, yy, z)), V((xx, yy, z)), .020, WOODW, c="noline"))
    for z in (.40, .80):
        for x in (-1, 1): xx, yy = at(z, -1); _, y2 = at(z, 1); p.append(rod(f"hc_s{z}{x}", V((x * xx, yy, z)), V((x * xx, y2, z)), .018, WOODW, c="noline"))
    p += [box("hc_seat", .60, .50, .05, (0, CHY, SEAT - .025), DGRN, .015), box("hc_foot", .62, .20, .04, (0, CHY - .33, SEAT - .36), DGRN, .012), rod("hc_f1", V((-.27, CHY - .33, SEAT - .39)), V((-.29, CHY - .20, SEAT - .39)), .016, WOODW, c="noline"), rod("hc_f2", V((.27, CHY - .33, SEAT - .39)), V((.29, CHY - .20, SEAT - .39)), .016, WOODW, c="noline")]
    p += [box("hc_b1", .60, .04, .16, (0, CHY + .25, SEAT + .44), DGRN, .015), box("hc_b2", .60, .04, .10, (0, CHY + .25, SEAT + .24), DGRN, .015)] + [rod(f"hc_bp{x}", V((x * .24, CHY + .24, SEAT - .02)), V((x * .24, CHY + .27, SEAT + .54)), .020, WOODW, c="noline") for x in (-1, 1)]
    for o in p: _hull(o, .0075, taper=0.0)
TT = .625; BRB = .135; GOB = .205
def berry(name, k=1.0):
    r = _em(name); b = lathe(name + "b", [(0, .034), (.020, .031), (.031, .016), (.028, -.006), (.014, -.030), (0, -.038)], soft("tg_str", "#f0283c", shade=(.66, .34, .50), lo=0, hi=1.2, gloss=.5), "noline", 18, smooth=True); par(r, b, ol=.004)
    l = lathe(name + "l", [(0, .044), (.010, .038), (.024, .036), (0, .032)], tc("#3fae3a"), "noline", 7); par(r, l); r.scale = (k,) * 3; return r
class Table:
    def __init__(s):
        cl = soft("tg_cloth", "#ffffff", shade=(.80, .80, .94), lo=0, hi=1.2); s.r = _em("tb")
        bm = bmesh.new(); N = 72; R = []                                   # round cloth with soft folds
        for q, (r, z) in enumerate(((0, TT), (.20, TT), (.305, TT), (.325, TT - .012), (.335, TT - .10), (.350, TT - .22))): R.append([bm.verts.new((r * (1 + (.035 if q == 5 else .015 if q == 4 else 0) * math.cos(9 * math.tau * i / N)) * math.cos(math.tau * i / N), r * (1 + (.035 if q == 5 else .015 if q == 4 else 0) * math.cos(9 * math.tau * i / N)) * math.sin(math.tau * i / N), z)) for i in range(N)])
        for a, b in zip(R, R[1:]): [bm.faces.new((a[i], a[(i + 1) % N], b[(i + 1) % N], b[i])) for i in range(N)]
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); par(s.r, T.mesh_obj("tbc", bm, cl, "noline"), ol=.007)
        par(s.r, rod("tbp", V((0, 0, TT - .02)), V((0, 0, .05)), .030, OAK, c="noline"), *[rod(f"tbf{i}", V((0, 0, .14)), V((.22 * math.cos(a), .22 * math.sin(a), .015)), .022, OAK, c="noline") for i, a in enumerate((.5, .5 + math.tau / 3, .5 + 2 * math.tau / 3))], ol=.0065)
        s.g = _em("gob"); par(s.g, lathe("gobm", [(0, GOB - .035), (.05, GOB - .030), (.078, GOB), (.086, GOB - .002), (.066, GOB - .045), (.018, GOB - .068), (.014, .030), (.055, .010), (.060, 0), (0, 0)], GOLD, "noline", 36, smooth=True), ol=.005); s.g.location = (0, .02, TT)
        s.bw = _em("bwl"); par(s.bw, lathe("bwm", [(.055, 0), (.095, .040), (.112, .070), (.104, .070), (.085, .042), (0, .030)], soft("tg_bowl", "#7fd0ff", shade=(.6, .66, .86), lo=0, hi=1.2, gloss=.5), "noline", 36, smooth=True), ol=.005); par(s.bw, lathe("bwc", [(0, .068), (.08, .066), (.100, .058), (0, .05)], soft("tg_crm", "#fffaf0", shade=(.88, .84, .94), lo=0, hi=1.2), "noline", 30, smooth=True)); s.bw.location = (0, -.195, TT); s.by = []
        for i, (x, y, z) in enumerate(((-.052, -.035, .082), (.010, -.052, .084), (.058, -.018, .082), (-.022, .030, .084), (.040, .040, .082), (.002, -.008, .118))): b = berry(f"by{i}", 1.05); b.parent = s.bw; b.location = (x, y, z); b.rotation_euler = (.5 * math.sin(i * 2), .5 * math.cos(i * 3), i); s.by.append((b, z))
def lemon():
    r = _em("lem"); b = lathe("lemb", [(0, .100), (.013, .094), (.022, .078), (.050, .050), (.063, .014), (.063, -.014), (.050, -.050), (.022, -.076), (.012, -.088), (0, -.092)], soft("tg_lem", "#ffd21f", shade=(.86, .60, .40), lo=0, hi=1.2, gloss=.35), "noline", 28, smooth=True); par(r, b, ol=.0055)
    bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((0, 0, .092), (.035, -.01, .120), (.085, -.012, .118), (.045, -.004, .094))]); par(r, T.mesh_obj("leml", bm, tc("#3fae3a"), "noline", smooth=False)); return r
def sod():
    r = _em("sod"); b = tuft("sodb", 0, 0, .20, 30, 4, .042, T.toon("tg_sodb", "#43b52f", ao=False)); b.location = (0, 0, .018); par(r, b); par(r, T.ell("sode", (.050, .044, .034), (0, 0, 0), T.toon("tg_soil", "#8a5230"), "noline", 18, 10), ol=.005); return r
class Shine:
    def __init__(s, n=14):
        bm = bmesh.new()
        for i in range(n): a = math.tau * i / n; w = .085; L = .40 if i % 2 == 0 else .31; bm.faces.new([bm.verts.new((r * math.sin(a + q), 0, r * math.cos(a + q))) for r, q in ((.185, -w), (L, -w * .85), (L, w * .85), (.185, w))])
        s.o = T.mesh_obj("rays", bm, T.flat("tg_ray", "#fff27a", 1.15), "noline", smooth=False); s.o.visible_shadow = False; s.st = [star(f"gs{i}", "#ffffff") for i in range(4)]
        for o in s.st: o.visible_shadow = False
    def pose(s, c, f):
        k = eo((f - SHINE) / 8, 3); show(k > .02, s.o, *s.st); s.o.location = c + V((0, .16, 0)); s.o.rotation_euler = (0, (f - SHINE) * .035, 0); q = 1.12 * max(.02, k) * (1 + .06 * math.sin(f * .5)); s.o.scale = (q,) * 3
        for i, o in enumerate(s.st): a = i * 1.7 + .6; o.location = c + V((math.cos(a) * (.10 if i == 0 else .235), -.16, math.sin(a) * (.09 if i == 0 else .235))); z = max(.001, (.052 if i else .062) * max(0, math.sin((f - SHINE) * .24 + i * 1.6)) * k); o.scale = (z,) * 3

# ================================================================ build
court(); stands(); clouds()
for i, (x, y, c) in enumerate(((-1.30, .95, "#ff4f7a"), (1.42, .80, "#ffd23f"))): q = aw(x, y); planter(f"pa{i}", q.x, q.y, r=.24, h=.34, flowers=c)
for i, (x, y, c) in enumerate(((-1.12, .75, "#ffd23f"), (1.12, .75, "#ff4f7a"))): planter(f"pb{i}", x, y, r=.24, h=.34, flowers=c)
finish_uv()
BD, CR = Board(), Crate(); FALL = Falling(); chair(); TB = Table(); LEM, SOD, SHN = lemon(), sod(), Shine()
of = official(); pl = player(); la = local("la", "#ff5a86", "#6a3f26", 8); lb = local("lb", "#2f9df0", "#2b2430", 5)
YA, YB = ball("ya", BRA, "yellow"), ball("yb", BRB, "yellow"); RK = racket("rk")
MOS = [bpy.data.objects[f"of_mo{s}"] for s in (-1, 1)]; MO0 = [m.location.copy() for m in MOS]
for m in MOS:                                                          # the ink passes would fill the grown moustache black: thin hull instead
    for c in list(m.users_collection): c.objects.unlink(m)
    T.link(m, "noline"); _hull(m, .005, taper=0.0)
def snowcap(nm, rx, ry, rz, a=1.05): return lathe(nm, [(rx * math.sin(a * i / 12), rz * math.cos(a * i / 12)) for i in range(13)] + [(rx * math.sin(a) * .86, rz * math.cos(a) * .96), (0, rz * .3)], SNOW, "chars", 40, smooth=True)
HSN = snowcap("hsn", RX * .97, RX * .97, RZ * .92); HSN.location = (0, .015, RZ * .62); _add(of.ch, HSN, .006)
PSN = snowcap("psn", RX * 1.17, RX * 1.17, RZ * 1.24, .85); PSN.location = (0, .012, 0); _add(pl.ch, PSN, .006)
R_ = Matrix.Rotation(D2(AYAW), 3, "Z"); ow = lambda x, y, z: aw(OX + x, OY + y, z)
WEBS = [web("we0", ow(.118, -.10, .86), R_ @ V((.150, -.20, .02)), R_ @ V((.085, -.03, .25))), web("we1", ow(-.118, -.10, .86), R_ @ V((-.150, -.20, .02)), R_ @ V((-.085, -.03, .25))),
        web("we2", aw(CX + .30, CY - .225, .505), R_ @ V((-.30, 0, .0)), R_ @ V((.018, -.01, -.30))), web("we3", aw(CX - .30, CY - .225, .505), R_ @ V((.26, 0, .0)), R_ @ V((-.018, -.01, -.27)))]
SPD, SPT = spider()
TF = [tuft(f"tf{i}", *aw(x, y).xy, h, 11, i) for i, (x, y, h) in enumerate(((-.74, -.62, .30), (-.02, -.64, .34), (-.36, -.70, .22), (-.70, -.10, .24), (.02, -.18, .22), (.40, -.24, .30), (.66, -.22, .34), (.80, .06, .28), (.24, -.05, .26), (-.55, -.78, .18), (.52, -.40, .20)))]
r_ = random.Random(8)
for i in range(34): p = aw(r_.uniform(-1.3, 1.3), r_.uniform(-2.0, 1.6)); tuft(f"ga{i}", p.x, p.y, r_.uniform(.05, .09), 6, 50 + i, .04)
for i in range(34): tuft(f"gb{i}", r_.uniform(-1.3, 1.3), r_.uniform(-1.8, .9), r_.uniform(.05, .09), 6, 90 + i, .04)
def daisy(name, p, c):
    e = _em(name); e.location = p; par(e, rod(name + "s", V((0, 0, 0)), V((0, 0, .055)), .004, BLADE, c="noline"), *[T.ell(f"{name}p{q}", (.014, .010, .005), (.018 * math.cos(q * math.tau / 5), .018 * math.sin(q * math.tau / 5), .058), T.flat("tg_d" + c[1:], c), "noline", 8, 5) for q in range(5)], T.ell(name + "c", (.011, .011, .008), (0, 0, .061), T.flat("tg_dc", "#ffc52e"), "noline", 8, 5))
for i in range(12): daisy(f"da{i}", aw(r_.uniform(-1.0, 1.0), r_.uniform(-1.7, -.75)), ("#ffffff", "#ff9ac4")[i % 2])
for i in range(12): daisy(f"db{i}", V((r_.uniform(-1.0, 1.0), r_.uniform(-1.6, -.55), 0)), ("#ffffff", "#ff9ac4")[i % 2])

def punnet(nm, p, yaw):
    e = _em(nm); e.location = p; e.rotation_euler = (0, 0, yaw); w, d, h = .34, .24, .11
    par(e, *[box(f"{nm}y{q}", w, .018, h, (0, q * d / 2, h / 2 + .005), OAK2, .006) for q in (-1, 1)], *[box(f"{nm}x{q}", .018, d, h, (q * w / 2, 0, h / 2 + .005), OAK2, .006) for q in (-1, 1)], ol=.006); par(e, box(nm + "i", w - .02, d - .02, .06, (0, 0, .045), tc("#c02038")))
    q = random.Random(2)
    for i in range(15): b = berry(f"{nm}b{i}", 1.15); b.parent = e; b.location = (-.125 + .0625 * (i % 5), -.075 + .075 * (i // 5), .105 + q.uniform(0, .022)); b.rotation_euler = (q.uniform(-.6, .6), q.uniform(-.6, .6), i)
punnet("pna", aw(-.45, -1.05), D2(AYAW + 12)); punnet("pnb", V((.42, -.80, 0)), -.25)
for i, (p, c) in enumerate(((aw(.46, -1.05, .083), "white"), (aw(.26, -.86, .083), "white"), (V((-.50, -.72, .083)), "white"), (V((-.30, -.84, .083)), "yellow"))): b = ball(f"lost{i}", .083, c); b.location = p; b.rotation_euler = (i, i * 2, .4)
# ================================================================ shot A
PX, PY, PYAW = .54, .0, -48
W1 = Walk([aw(1.32, -.16).xy, aw(PX, PY).xy], *WALKIN)
OFF = lambda f: aw(key(f, (NOPE[0] + 6, .135), (PICK + 4, .175)), -.20, key(f, (NOPE[0] + 6, 1.02), (PICK + 4, .945), (LAPSE[0] + 4, .945), (LAPSE[1] - 4, .91)) + .012 * math.sin(f * .23))      # where he holds the ball out
def shot_a(f):
    t, snow = paint_seasons(f); lp = bump(f, LAPSE[0], LAPSE[1] + 3, 4); age = ss((f - LAPSE[0] - 4) / (LAPSE[1] - LAPSE[0] - 6)); a = CR.lid(f); fast = lp * .010 * math.sin(f * 2.4)
    FALL.pose(t + .22 * max(0, f - LAPSE[1])); BD.year(f)
    for q in (HSN, PSN, CR.sn): show(snow > (.45 if q is not CR.sn else .04), q); q.scale = (lerp(.97, 1, snow),) * 3 if q is not CR.sn else (1, 1, max(.03, snow))
    # ---- the player
    b = ss((f - OFFER) / 7); jmp = bump(f, TAKE + 3, CUTB + 30, 4); gone = ss((f - TAKE - 1) / 6); hop = .07 * abs(math.sin((f - TAKE - 4) * .42)) if f > TAKE + 4 else 0
    e = "happy" if f < OFFER + 2 else "smile" if f < NOPE[0] + 6 else "worried" if f < SLAM - 1 else "shock" if f < LAPSE[0] + 1 else "confused" if f < LAPSE[0] + 8 else "bored" if f < SNEAK + 3 else "shock" if f < TAKE + 5 else "laugh"
    carry = lambda: wp(pl, (-.16, -.27, .80)); off = OFF(f); hd = V((0, 0, BRA + .02))                                                            # palm under the ball
    kw = dict(head_nod=key(f, (OFFER, .0), (LAPSE[0] + 6, .02), (LAPSE[1] - 4, .22), (SNEAK + 4, .20), (TAKE, .0)), head_tilt=fast * 2 + .05 * math.sin(f * .13), lean=.05 * b, nb=False)
    fl = -.12 * bump(f, SLAM - 1, SLAM + 8, 3)                                                                                                   # flinch at the slam
    d = W1.dist(f); p = W1.pos(d); pl.at(p.x, p.y, AYAW + PYAW); up_ = ss((f - TAKE - 4) / 5)
    ha = carry().lerp(off - hd, b); cheer = wp(pl, (-.27, -.18, 1.12 + .03 * math.sin(f * .9))); ha = ha.lerp(cheer, up_)
    hl = wp(pl, (.215, -.10, .62)).lerp(wp(pl, (.30, -.16, 1.02 + .03 * math.sin(f * .9 + 1))), 0)
    if f < WALKIN[1] + 1: W1.go(pl, f, yaw_end=AYAW + PYAW, expr=e, armR=wp(pl, (-.16, -.27, .80)), armL=(.215, -.10, .62), head_yaw=.0); ha = pl.ch.hand_world("R"); hl = pl.ch.hand_world("L")
    else: pl.pose(f, e, armR=ha, armL=hl, look=-1 if e in ("smile", "worried", "bored") else 0, head_yaw=-.10 + fast * 3, bob=hop + .006 * math.sin(f * .1), legs=((.085, 0, hop), (-.085, 0, hop)), **{**kw, "lean": kw["lean"] + fl})
    hl = pl.ch.hand_world("L"); RK.location = hl; RK.rotation_euler = (Euler((0, 0, D2(AYAW + 8))).to_matrix() @ Euler((0, math.pi - .06 + .03 * math.sin(f * .2), 0)).to_matrix()).to_euler()
    # ---- the yellow ball
    ph = pl.ch.hand_world("R") + hd; k = (f - TOSS[0]) / (TOSS[1] - TOSS[0]); BP = ph + (V((0, 0, .46 * 4 * k * (1 - k))) if 0 < k < 1 else V((0, 0, 0)))
    eye = ow(.31, -.32, 1.02); tk = ss((f - TAKE - 1) / (PEEK - TAKE)); BP = off.lerp(eye, tk) + V((0, 0, .05 * math.sin(math.pi * tk))) if f >= TAKE else BP
    YA.location = BP; YA.rotation_euler = (.5 + f * .02 + 5 * lin(k), .4 + .8 * tk, .3); par_ = R_ @ V((-.070, .035, -.062))
    # ---- the official
    of.at(*aw(OX, OY).xy, AYAW + 6); sh = bump(f, NOPE[0], NOPE[1], 5) * math.sin((f - NOPE[0]) * .62)
    hugR, hugL = aw(CX - .312, CY + .155, .72), aw(CX + .312, CY + .155, .72); on = ss((f - LAPSE[0]) / 6)
    w0 = CR.b[5]; wpos = aw(CX + .178, CY + .092, RIM - .052); g1 = ss((f - PICK + 7) / 7); g2 = ss((f - PICK) / 8) * (1 - ss((f - BACK) / 6)); g3 = ss((f - BACK - 6) / 5)          # reach, lift, let go
    pre = aw(OX + .37, OY - .25, 1.20); wc = wpos.lerp(pre, g2) + V((0, 0, .06 * math.sin(math.pi * g2))); th = lerp(-math.pi / 2, .95, g2); wd = R_ @ V((0, -math.cos(th), math.sin(th))) * (BRA + .012); hL = hugL.lerp(wc - wd, g1 * (1 - g3))
    w0.location = V((.178, .092, RIM - .052)) + R_.transposed() @ (wc - wpos); w0.rotation_euler = (5 * 1.3 + g2 * 1.2, 3.5, .5)
    l1 = ss((f - SLAM + 10) / 6); l2 = ss((f - LAPSE[0]) / 5); lp_ = CR.lidpt(.21, .13, .078 + .02, a); hR = hugR.lerp(lp_, l1 * (1 - l2))
    if l2 > 0: hR = hR + V((0, 0, .05 * math.sin(math.pi * l2)))
    if f > SNEAK + 4:                                                                                                                             # gives in
        s1 = ss((f - SNEAK - 5) / (TAKE - SNEAK - 5)); hL = hugL.lerp(off + par_, s1) + V((0, 0, .10 * math.sin(math.pi * s1))) if f < TAKE else BP + par_
    g = lambda *k_: key(f, *k_)
    hy = g((726, .05), (733, .58), (NOPE[0], .50)) if f < NOPE[0] else .42 + .38 * sh if f < PICK - 4 else g((PICK - 4, .42), (PICK + 4, .30), (BACK + 3, .30), (SLAM - 4, -.10), (LAPSE[0] + 2, .0), (SNEAK, .0), (SNEAK + 4, -.62), (SNEAK + 6, -.62), (SNEAK + 10, .55), (TAKE + 2, .50), (PEEK, .30))
    ex = "skeptical" if f < 742 else "angry" if f < PICK + 3 else "smug" if f < BACK + 2 else "angry" if f < LAPSE[0] + 5 else "bored" if f < SNEAK else "nervous" if f < PEEK - 2 else "shock" if f < PEEK + 3 else "happy"
    sq = 0.05 * bump(f, SLAM - 1, SLAM + 7, 3)
    of.pose(f, ex, armL=hL, armR=hR, look=(1 if hy > .3 else -1 if hy < -.3 else 0) if ex not in ("smug", "happy", "shock") else 0, head_yaw=hy, head_tilt=fast * 2 + .05 * sh, head_nod=g((SLAM - 5, 0.), (SLAM, .14), (SLAM + 5, .06), (LAPSE[1], .16), (SNEAK + 3, .02), (PEEK, .10)), lean=.10 + sq - .20 * l1 * (1 - ss((f - SLAM + 1) / 4)), bob=-.02 * bump(f, SLAM - 2, SLAM + 5, 2) + .004 * math.sin(f * .1), legs=((.11, .02, 0), (-.11, .02, 0)))
    if f > PICK and f < TAKE + 30: grip(of, f, L=hL, R=hR)
    if OFFER + 7 < f < TAKE: grip(pl, f, R=ha)
    for m, l0, s in zip(MOS, MO0, (-1, 1)): m.scale = (1 + .75 * age, 1 + .3 * age, 1 + .35 * age); m.location = l0 + V((s * .030 * age, -.004 * age, -.006 * age))
    # ---- webs, spider, long grass
    for i, w in enumerate(WEBS): k = ss((f - LAPSE[0] - 5 - 3 * i) / 13); br = ss((f - SNEAK - 1 - i) / 4) if i < 2 else 0; k *= 1 - br; show(k > .03, w); w.scale = (max(.02, k),) * 3
    bpy.context.view_layer.update(); top = of.ch.head.matrix_world @ V((-.245, -.07, RZ * .52)); L = .05 + .27 * ss((f - LAPSE[0] - 8) / 14) + .10 * ss((f - SNEAK - 2) / 5) + .018 * math.sin(f * .3); vis = f > LAPSE[0] + 8
    show(vis, SPD, SPT); SPT.location = top; SPT.scale = (1, 1, L); SPD.location = top - V((0, 0, L + .03)); SPD.rotation_euler = (0, 0, D2(AYAW) + .5 * math.sin(f * .15))
    for i, q in enumerate(TF): q.scale = (1, 1, .22 + .78 * ss((f - LAPSE[0] - i) / 24))
    # ---- days fly by: the shadows race round
    s_ = math.sin(math.tau * 2.0 * lin((f - LAPSE[0]) / (LAPSE[1] - LAPSE[0]))) * lp; sun.rotation_euler = V((.62 + .75 * s_, .70, -.55 - .25 * abs(s_))).normalized().to_track_quat("-Z", "Y").to_euler()

# ================================================================ shot B
GC = V((0, .02, TT + GOB + BRB - .028))
def flight(f):
    """the ball: on its cup, up in a real arc, caught, held up"""
    c1 = V((.27, CHY - .42, SEAT + .43)); up_ = V((.345, CHY - .20, 1.965)); u = (f - BANG) / (CATCH - BANG)
    if u <= 0: return GC + V((0, 0, 0))
    if u < 1: h = .62; return GC.lerp(c1, u) + V((.20 * 4 * u * (1 - u), 0, h * 4 * u * (1 - u)))
    k = ss((f - RAISE + 4) / 9); dip = -.035 * math.sin(math.pi * lin((f - CATCH) / 6)); return c1.lerp(up_, k) + V((.02 * math.sin(math.pi * k), -.045 * math.sin(math.pi * k), dip))
def shot_b(f):
    paint_seasons(F0); BP = flight(f); u = lin((f - BANG) / (CATCH - BANG)); fly = f > BANG; tl = f - CUTB
    jog = .010 * math.sin(f * .9) if f < BANG else 0; YB.location = BP; sq = .10 * math.exp(-((f - BANG - 1) / 1.2) ** 2) if f >= BANG else 0; YB.scale = (1 + sq * .6, 1 + sq * .6, 1 - sq); YB.rotation_euler = (.5 + 7 * u, .5, .4 + .6 * ss((f - RAISE) / 9))
    TB.g.rotation_euler = (0, .16 * math.sin((f - BANG) * 1.0) * math.exp(-(f - BANG) / 6), 0) if fly else (0, 0, 0)
    for i, (b, z) in enumerate(TB.by): v = (f - BANG) / (7 + i % 3 * 1.5); b.location.z = z + ((.07 + .025 * (i % 3)) * 4 * v * (1 - v) if 0 < v < 1 else 0)
    # both arguers: chin out, taking turns to bark
    talkA = max(0, math.sin((f - 863) * .42)) * (f < GREEN); talkB = max(0, -math.sin((f - 863) * .42)) * (f < GREEN); lk = ss((f - BANG - 1) / 5); w = ss((f - WIN + 1) / 6); lose = ss((f - WIN - 1) / 7); br = bump(f, BANG - 9, BANG + 1, 3)
    slam = lambda c, x: key(f, (BANG - 10, c), (BANG - 5, V((x * .33, -.24, 1.02))), (BANG, V((x * .225, -.185, TT + .045))), (BANG + 6, V((x * .235, -.19, TT + .055))), e=lambda t: lin(t) ** 1.5)
    # left: "it's green!" with a tuft of grass
    g = ss((f - GRASS + 4) / 6); sh = bump(f, GREEN - 2, BANG - 6, 4); wob = .018 * math.sin(f * 1.3) * sh; pr = V((-.245 + .035 * sh + wob, -.19, .80 + .03 * g)); low = V((-.52, -.33, .56))
    la.at(-.475, 0, 46); hr = low.lerp(pr, g)
    if f > BANG - 10: hr = slam(pr, -1)
    ease_ = ss((f - CATCH + 2) / 9) * (1 - ss((f - WIN) / 6)); breath = V((0, 0, .012 * math.sin(f * .28)))
    if f > BANG: hr = hr.lerp(V((-.29, -.26, .80)) + breath, ease_)
    if f > WIN: hr = V((-.29, -.26, .80)).lerp(V((-.36, -.33, .76)), lose)
    hl = key(f, (GRASS, V((-.60, .20, .60))), (GRASS + 6, V((-.42, .22, .98)))) + V((0, 0, .05 * talkA))
    ex = ("angry" if talkA < .5 else "shock") if f < GREEN else "angry" if f < BANG + 2 else "shock" if f < SHINE + 8 else "confused" if f < WIN + 4 else "worried"
    la.pose(f, ex, armR=hr, armL=hl, look=0, head_yaw=lerp(.20, .30, lk) - .30 * lose, head_nod=lerp(.03 + .10 * talkA - .16 * br, key(f, (BANG + 8, -.34), (CATCH + 2, -.22), (RAISE, -.22), (RAISE + 6, -.38)), lk) + .52 * lose, head_tilt=.05 * math.sin(f * .3) * (1 - lk), lean=lerp(.24 + .05 * talkA + .05 * sh, .06, lk) - .14 * br, bob=.012 * abs(math.sin(f * .5)) * (1 - lk) - .02 * ss((f - BANG + 3) / 3) * (1 - lk)); h = la.ch.hand_world("R"); SOD.location = h + V((.012, -.035, .030)); SOD.rotation_euler = (.12, .25 * g + wob * 4, .3); grip(la, f, R=hr)
    # right: "it's yellow!" with a lemon
    g = ss((f - LEMON + 4) / 6); wob = .018 * math.sin(f * 1.3 + 2) * sh; pr = V((.245 - .035 * sh + wob, -.19, .80 + .03 * g)); low = V((.52, -.33, .56)); lb.at(.475, 0, -46); hl = low.lerp(pr, g)
    if f > BANG - 10: hl = slam(pr, 1)
    if f > BANG: hl = hl.lerp(V((.29, -.26, .80)) - breath, ss((f - CATCH - 1) / 9))
    if f > WIN - 2: hl = hl.lerp(V((.215, -.27, .95 + .035 * math.sin(f * .8))), w)
    hr = key(f, (LEMON, V((.60, .20, .60))), (LEMON + 6, V((.42, .22, .98)))) + V((0, 0, .05 * talkB)); hop = .05 * abs(math.sin((f - WIN) * .40)) * (f > WIN)
    ex = ("angry" if talkB < .5 else "shock") if f < GREEN else "angry" if f < BANG + 2 else "shock" if f < SHINE + 9 else "laugh"
    lb.pose(f, ex, armL=hl + V((0, 0, hop)), armR=hr, look=0, head_yaw=lerp(-.20, -.30, lk) + .35 * w, head_nod=lerp(.03 + .10 * talkB - .16 * br, key(f, (BANG + 8, -.34), (CATCH + 2, -.22), (RAISE, -.22), (RAISE + 6, -.38)), lk) + .26 * w, head_tilt=-.05 * math.sin(f * .3 + 1) * (1 - lk), lean=lerp(.24 + .05 * talkB + .05 * sh, .06, lk) - .14 * br, legs=((.085, 0, hop), (-.085, 0, hop)), bob=hop + .012 * abs(math.sin(f * .5 + 1)) * (1 - lk) - .02 * ss((f - BANG + 3) / 3) * (1 - lk)); h = lb.ch.hand_world("L"); LEM.location = h + V((-.012, -.045, .055)); LEM.rotation_euler = (.1, -.45 + wob * 4, .2); grip(lb, f, L=hl + V((0, 0, hop)))
    # the umpire in the high chair
    of.at(0, CHY + .02, 0, SEAT - .565); lap = (V((.17, CHY - .22, SEAT + .19)), V((-.17, CHY - .22, SEAT + .19))); pm = V((.0, .055, -(BRB + .004))); kc = ss((f - CATCH + 9) / 8); hl = lap[0].lerp(flight(CATCH) + pm, kc) if f < CATCH else BP + pm
    hr = lap[1].lerp(V((-.10, CHY - .40, SEAT + .36)), kc * (1 - ss((f - RAISE + 6) / 6))); pt = ss((f - SHINE + 4) / 6); hr = hr.lerp(V((-.20, CHY - .30, SEAT + .30)), pt)
    hy = .42 * math.sin((f - CUTB) * .21) * (1 - ss((f - BANG + 4) / 5)) + key(f, (BANG, 0.), (BANG + 4, .10), (CATCH, .25), (CATCH + 4, .30), (RAISE, .42), (SHINE, .42), (SHINE + 7, .04)); nd = key(f, (BANG - 1, .20), (BANG + 5, -.12), (CATCH - 2, .10), (CATCH + 3, .24), (RAISE, .14), (RAISE + 5, -.12), (SHINE + 7, .02))
    ex = "bored" if f < BANG + 1 else "shock" if f < CATCH + 3 else "skeptical" if f < RAISE + 4 else "smile" if f < SHINE + 7 else "grin"
    of.pose(f, ex, armL=hl, armR=hr, look=(1 if hy > .15 else -1 if hy < -.15 else 0) if ex in ("bored", "skeptical") else 0, head_yaw=hy, head_nod=nd, head_tilt=.03 * math.sin(f * .2) - .13 * ss((f - RAISE) / 6), legs=((.10, -.31, SEAT - .34 - (SEAT - .565)), (-.10, -.31, SEAT - .34 - (SEAT - .565))), bob=.004 * math.sin(f * .1)); grip(of, f, L=hl)
    SHN.pose(BP, f); sun.rotation_euler = V((.62, .70, -.55)).normalized().to_track_quat("-Z", "Y").to_euler()

# ================================================================ cameras
_c = lambda x, y, z: tuple(aw(x, y, z))
CAMS = [(F0, 0, 742, _c(.42, -5.9, 1.75), _c(.12, 0, 1.12), 38, _c(.04, -4.80, 1.40), _c(-.02, 0, 1.03), 38, .3, 5.6, aw(0, -.2, 1.0), .25),
        (742, 14, SNEAK, _c(.04, -4.80, 1.40), _c(-.02, 0, 1.03), 38, _c(-.02, -4.62, 1.34), _c(-.02, 0, 1.03), 38, .3, 5.6, aw(0, -.2, 1.0), .1),
        (SNEAK, 16, CUTB, _c(-.02, -4.62, 1.34), _c(-.02, 0, 1.03), 38, _c(-.04, -4.42, 1.32), _c(-.01, 0, 1.03), 38, .2, 5.6, aw(0, -.2, 1.0), .2),
        (CUTB, 0, BANG, (.14, -4.36, 1.32), (0, 0, 1.06), 38, (.05, -4.22, 1.28), (0, 0, 1.07), 38, -.3, 5.6, V((0, 0, 1.0)), .1),
        (BANG, 18, F1, (.05, -4.22, 1.28), (0, 0, 1.07), 38, (-.03, -4.30, 1.50), (0, 0, 1.20), 38, -.2, 5.6, V((0, .35, 1.3)), .3)]
KICKS += [(SLAM, .7), (BANG, .6)]
ASET = [CR.r, YA, *WEBS, SPD, SPT, *TF, BD.r]; BSET = [YB, LEM, SOD, SHN.o, *SHN.st, TB.r, TB.g, TB.bw]
def stage(*on):
    fs = bpy.context.view_layer.freestyle_settings
    for a in (of, pl, la, lb):
        k = a in on; show(k, a)
        for p in ("ch_", "chsh_"):
            l = fs.linesets.get(p + a.ch.name)
            if l: l.show_render = k
def anim(f):
    A = f < CUTB; stage(*((of, pl) if A else (of, la, lb))); show(A, *ASET, RK); show(not A, *BSET); drift(f)
    for o, row in CROWD: o.location = (.10 * math.sin(f * 1.9 + row * 2) * bump(f, *LAPSE, 3), 0, .020 * abs(math.sin(f * .16 + row * 1.3)))
    if A: shot_a(f); la.hide(); lb.hide()
    else:
        pl.hide()
        for o, *_ in FALL.p: o.hide_render = True
        show(False, HSN, PSN); shot_b(f)
    cams(f, CAMS)
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), len(bpy.data.objects))
    run(anim, soft={LEM, SOD})
