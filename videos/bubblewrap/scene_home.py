# "People will put this on their walls. Nobody put it on their walls." - 1957 wallpaper showroom.
# The inventors pull a curtain off a whole wall of bubble wrap; one buyer leans on it, one leaves his toupee on it; all run; a strip peels off and buries the two.
import os; os.environ["BLIGHT"] = "day"
from common import *; from common import _em, _hull, _cyl, _add, _tor
import char3d as C
from PIL import Image, ImageDraw

# ================================================================ timing (TIMING.md)
F0, F1 = 387, 493                   # on screen 391-489
PULL = 405                          # al hauls on the cord ("this" 410)
OPEN = (407, 421)                   # curtain runs open ("on their" 416-422)
TADA = 425                          # both inventors throw their arms wide ("walls" 427)
TURN_A = 422                        # buyer A turns his back to the wall
LEAN = 431                          # ... and leans on it: pop pop pop
STUCK = 434                         # buyer B turns round, his hair stays on the wall
DASH = (441, 443, 447)              # one after another they run ("Nobody" 450)
MID, WIDE = 428, 446                # cut in to the two at the wall, and back out
STEP_IN = (451, 463)                # the inventors close ranks in front of the camera
CARD = 461                          # the price goes up ("put it" 455-464)
CURL = 454                          # the top of the strip comes loose
FALL = 466                          # it comes down
BURY = 475                          # "walls" 476

# ================================================================ small tools
def k1(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def hide(o, on=True):
    for q in [o, *o.children_recursive]: q.hide_render = on
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size * 2, size * 2)); fn(ImageDraw.Draw(im), size * 2); q = f"{p}.{os.getpid()}.png"; im.resize((size, size), Image.LANCZOS).save(q); os.replace(q, p)
    return p
def tiled(d, S, n, fn):
    """fn(x, y, r, i) drawn on a half-drop grid, wrapping round the edges"""
    for i in range(-1, n + 1):
        for j in range(-1, n + 1): fn((i + .5) * S / n, (j + .5 + .5 * (i % 2)) * S / n, S / n, i + j)
def _atomic(d, S):
    d.rectangle((0, 0, S, S), fill="#18a89c")
    def one(x, y, r, i):
        for k in range(8): a = math.tau * k / 8; q = r * (.42 if k % 2 == 0 else .28); X, Y = x + q * math.cos(a), y + q * math.sin(a); d.line((x, y, X, Y), fill="#fff3d6", width=int(r * .035)); e = r * .055; d.ellipse((X - e, Y - e, X + e, Y + e), fill=("#ff6a4d", "#ffd23f")[k % 2])
        e = r * .10; d.ellipse((x - e, y - e, x + e, y + e), fill="#fff3d6")
    tiled(d, S, 2, one)
def _flower(d, S):
    d.rectangle((0, 0, S, S), fill="#ff7fa8")
    def one(x, y, r, i):
        for k in range(6): a = math.tau * k / 6 + .3; X, Y, e = x + r * .22 * math.cos(a), y + r * .22 * math.sin(a), r * .15; d.ellipse((X - e, Y - e, X + e, Y + e), fill="#fff2c9")
        e = r * .13; d.ellipse((x - e, y - e, x + e, y + e), fill="#f0433f")
    tiled(d, S, 2, one)
def _boom(d, S):
    d.rectangle((0, 0, S, S), fill="#ffc531")
    def one(x, y, r, i):
        s = 1 if i % 2 else -1; d.polygon([(x - s * r * .34, y - r * .22), (x + s * r * .05, y - r * .10), (x + s * r * .30, y + r * .30), (x + s * r * .16, y + r * .30), (x - s * r * .06, y + r * .08), (x - s * r * .34, y - r * .06)], fill=("#e8453c", "#2f7fd6")[i % 2])
    tiled(d, S, 2, one)
def _stripe(d, S):
    for i, c in enumerate(("#6a4bc4", "#ff8a3c", "#6a4bc4", "#ffd9a8")): d.rectangle((i * S / 4, 0, (i + 1) * S / 4, S), fill=c)
    for i in range(4):
        for j in range(4): x, y, r = (i + .5) * S / 4, (j + .5) * S / 4, S * .035; d.ellipse((x - r, y - r, x + r, y + r), fill=("#ffd23f", "#fff3d6")[i % 2])
def _lino(d, S):
    for i in range(4):
        for j in range(4): d.rectangle((i * S / 4, j * S / 4, (i + 1) * S / 4, (j + 1) * S / 4), fill=("#fff0d0", "#e9695a")[(i + j) % 2])
SH = (.62, .56, .78)
PAP = [T.toon("hm_" + n, "#ffffff", tex=tex("hm_" + n, 512, fn), shadow=SH) for n, fn in (("atomic", _atomic), ("flower", _flower), ("boom", _boom), ("stripe", _stripe))]
LINO = T.toon("hm_lino", "#ffffff", tex=tex("hm_lino", 512, _lino), shadow=SH); TRIM = T.toon("hm_trim", "#fff6e2", shadow=SH); WALN = T.toon("hm_wal", "#ffffff", tex=P.planks("hm_wal", "#b06a38", "#6a3520", 3, size=512, nails=False)); MINT = T.toon("hm_mint", "#8fe0c4", shadow=SH)
def sf(n, c, **k): return soft("hm_" + n, c, shade=(.64, .54, .74), lo=0., hi=1.2, **k)
VEL = sf("velvet", "#d9263f", gloss=.25); VEL2 = sf("velvet2", "#ffc531"); CARDM = sf("card", "#fffbe8"); INKT = T.flat("limb_ink", INK); PAPR = sf("paper", "#fff3da")

# ================================================================ showroom: the bubble wall is a bay in the back wall
YW = 1.0; HW, ZB, SHH = 1.13, .10, 2.52; SW, MX = .56, -.30       # wall face, half width of the bubble wall, its foot and height, half width and middle of the strip that comes off
fl = T.box("floor", (9, 8, .1), (0, -1.0, -.05), LINO); T.uv_box(fl, 1.7)
bw = T.box("bwall", (9, .15, 4.6), (0, YW + .10, 2.3), PAP[0]); T.uv_box(bw, 1.15)
T.box("bboard", (2 * HW + .06, .03, SHH + .06), (0, YW + .012, ZB + SHH / 2), PAP[1]); T.uv_box(bpy.data.objects["bboard"], .8)
POD = .50
for s in (-1, 1):                                       # little stage boxes for the two showmen
    T.box(f"pod{s}", (.44, .42, POD - .04), (s * .88, .36, (POD - .04) / 2), T.toon("hm_pod", "#ffd23f", shadow=SH)); T.box(f"podt{s}", (.50, .48, .04), (s * .88, .36, POD - .02), T.toon("hm_podt", "#e8453c", shadow=SH)); T.box(f"podb{s}", (.45, .43, .07), (s * .88, .36, .20), T.toon("hm_podb", "#fff6e2", shadow=SH))
for s in (-1, 1): T.box(f"fr{s}", (.10, .10, SHH + .26), (s * (HW + .07), YW + .01, (SHH + .26) / 2), TRIM)
T.box("frt", (2 * HW + .36, .16, .13), (0, YW - .02, ZB + SHH + .13), TRIM); T.box("skirt", (2 * HW + .05, .07, .10), (0, YW + .005, .05), TRIM)
for i in range(13): o = T.ell(f"bulb{i}", (.036,) * 3, (-1.14 + .19 * i, YW - .13, ZB + SHH + .13), T.flat("hm_bulb", "#fff2b0", 1.3), c="noline", seg=14, rings=8); _hull(o, .007, taper=0.0)
for s, m in ((-1, 1), (1, 2)):                          # sample boards beside the bay
    o = T.box(f"smp{s}", (.80, .05, 2.3), (s * 1.70, YW - .02, 1.55), PAP[m]); T.uv_box(o, .9)
    T.box(f"smpb{s}", (.84, .08, .07), (s * 1.70, YW - .03, 2.72), TRIM)
def paperroll(name, loc, L, r, mi, rot, parent=None):
    """roll of wallpaper with the paper curl drawn on its end"""
    e = _em(name); q = T.cyl(name + "_c", r, L, (0, 0, 0), PAP[mi], c="noline", seg=26); uv = q.data.uv_layers.new() if not q.data.uv_layers else q.data.uv_layers.active
    for p in q.data.polygons:
        for li in p.loop_indices: v = q.data.vertices[q.data.loops[li].vertex_index].co; uv.data[li].uv = (abs(math.atan2(v.y, v.x)) / math.pi * r * 7, v.z * 2.2)
    q.parent = e; _hull(q, .007, taper=0.0)
    for s in (-1, 1): c = _cyl(f"{name}_e{s}", r * .97, .006, (0, 0, s * L / 2), PAPR); c.parent = e; t = torus(f"{name}_t{s}", r * .55, .004, (0, 0, s * (L / 2 + .004)), (0, 0, 0), INKT, c="noline", seg=20, rs=5); t.parent = e; h = _cyl(f"{name}_h{s}", r * .26, .010, (0, 0, s * L / 2), INKT); h.parent = e
    e.location = loc; e.rotation_euler = rot; e.parent = parent; return e
def basket(name, x, y, n, seed):
    """umbrella-stand full of rolls"""
    e = _em(name); e.location = (x, y, 0); o = lathe(name + "_b", [(0, .02), (.20, .02), (.235, .40), (.25, .40), (.25, .44), (.225, .44), (.19, .05), (0, .05)], sf("bask" + name, ("#2f7fd6", "#6a4bc4")[seed % 2]), "noline", 36); o.parent = e; _hull(o, .008, taper=0.0); rr = random.Random(seed)
    for i in range(n): a = math.tau * i / n + .4; paperroll(f"{name}r{i}", (.11 * math.cos(a), .11 * math.sin(a), .44 + .05 * (i % 3)), .74, .070, (i + seed) % 4, (-.20 * math.sin(a), .20 * math.cos(a), a), e)
basket("bk0", -1.02, -.62, 5, 0); basket("bk1", 1.04, -.55, 5, 1)
for s in (-1, 1):                                       # racks along the side walls
    for x in (-.5, .5): T.box(f"rk{s}{x}", (.06, .30, 2.5), (s * 1.95 + x * .9, .55, 1.25), WALN)
    for j in range(5):
        T.box(f"rs{s}{j}", (.92, .30, .04), (s * 1.95, .55, .25 + .48 * j), WALN)
        for i in range(3): paperroll(f"rr{s}{j}{i}", (s * 1.95 - .27 + .27 * i, .52, .25 + .48 * j + .14), .30, .115, (i + j) % 4, (math.pi / 2, 0, .1 * i))
for i, (x, c) in enumerate(((-.75, "#ff6a4d"), (.75, "#ffd23f"))):     # 1950s cone lamps
    rod(f"lpw{i}", V((x, .1, 2.95)), V((x, .1, 4.4)), .008, INKT, c="noline"); o = lathe(f"lp{i}", [(.03, .26), (.05, .24), (.19, 0), (.175, 0), (.03, .22)], sf(f"lp{i}", c, gloss=.4), "noline", 32); o.location = (x, .1, 2.72); _hull(o, .008, taper=0.0); q = T.ell(f"lpb{i}", (.07,) * 3, (x, .1, 2.73), T.flat("hm_bulb", "#fff2b0", 1.3), c="noline", seg=16, rings=10)
    o.visible_shadow = q.visible_shadow = False
    for h_ in o.children: h_.visible_shadow = False

# ================================================================ the bubble wall: three strips; the middle one comes off
PIT, BR = .125, .052
SL, SR = Wrap("wl", HW + MX - SW, SHH, PIT, BR), Wrap("wr", HW - MX - SW, SHH, PIT, BR); XL, XR = (-HW + MX - SW) / 2, (HW + MX + SW) / 2
SM = Wrap("wm", 2 * SW, SHH, PIT, BR); SB_ = Wrap("wmb", 2 * SW, SHH, PIT, BR)      # front and back of the middle strip, so bubbles show on whichever side is up
def flatstrip(w, x): w.shape(lambda u, v: (x + (u - .5) * w.w, YW - .02 + 0 * u, ZB + v * w.h))
flatstrip(SR, XR)
HEADS = []                                              # (centre) of the heads under the sheet
def sheet_fn(f, off=0.0):
    t = f - BURY; curl = ss((f - CURL) / 12); fall = max(0, min(1, (f - FALL) / (BURY - FALL))) ** 1.7; jig = math.exp(-max(0, t) / 5) * math.sin(max(0, t) * .9)
    def fn(u, v):
        s = v * SHH; lead = (1 - fall) * .30 * curl * (u - .5)
        shiv = .012 * np.sin(u * 14 + f * 1.1) * (t > 3); sp = lerp(SHH - .62 * curl, 1.05, fall) - lead; Lc = lerp(.60, 1.02, fall) + .03 * jig; ph = lerp(.02 + 2.25 * curl + .12 * math.sin(f * .5) * curl, math.pi - .05 + .10 * jig, fall)
        q = np.clip((s - sp) / Lc, 0, 1); R = Lc / ph; rest = np.maximum(0, s - sp - Lc)
        y = YW - .02 - R * (1 - np.cos(ph * q)) - rest * math.sin(ph) - shiv * (q >= 1) * np.minimum(rest * 5, 1); z = ZB + np.minimum(s, sp) + R * np.sin(ph * q) + rest * math.cos(ph); x = (u - .5) * 2 * SW                                  # about MX, added at the end
        if fall > 0:                                      # cloth weight: sinks between and beside the heads, then rests on them
            w = ss_(q * 2.2) * fall; gap = np.minimum(np.abs(np.abs(x) - .28) / .26, 1); z = z - w * (.16 * gap ** 2) * np.clip(1 - rest * 2, 0, 1); y = y + .07 * w * gap ** 2 * (q > .5) * ss_((q - .5) * 2)
            x = x + .012 * np.sin(z * 9 + f * .1) * w + MX
            for c in HEADS:
                d = np.stack([(x - c.x) / .290, (y - c.y) / .285, (z - c.z - .02) / .285], 1); r = np.linalg.norm(d, axis=1); k = np.where((r < 1) & (q > .02), 1 / np.maximum(r, .25), 1); x = c.x + (x - c.x) * k; y = np.minimum(c.y + (y - c.y) * k, YW - .02); z = c.z + .02 + (z - c.z - .02) * k
            x = x - MX
        return np.stack([x + MX, y, z], 1)
    return fn
def ss_(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)

# ================================================================ curtain on a brass rail
YC = YW - .19; ZR = 2.80
rail = _cyl("rail", .022, 2.9, (0, YC, ZR), GOLD, (0, math.pi / 2, 0)); _hull(rail, .006, taper=0.0)
class Drape:
    def __init__(s, sg):
        s.sg = sg; s.nx, s.nz = 90, 8; bm = bmesh.new(); G = [[bm.verts.new((i * .01, 0, j)) for i in range(s.nx + 1)] for j in range(s.nz + 1)]
        for j in range(s.nz):
            for i in range(s.nx): fc = bm.faces.new((G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i])); fc.material_index = int(j == 0)
        s.o = T.mesh_obj(f"drape{sg}", bm, [VEL, VEL2], "world"); s.r = [torus(f"dr{sg}{i}", .036, .008, (0, YC, ZR), (0, math.pi / 2, 0), GOLD, c="noline", seg=18, rs=6) for i in range(8)]
    def set(s, k, f):
        """k = 0 closed .. 1 gathered at the side"""
        out = 1.30; inn = lerp(-.02, 1.08, k); W_ = out - inn; amp = lerp(.030, .062, k); co = []; ow = s.o.data; sway = .10 * math.sin((f - OPEN[0]) * .45) * math.exp(-max(0, f - OPEN[1]) / 6) * (f > OPEN[0])
        for j in range(s.nz + 1):
            v = [0, .045, .12, .3, .5, .68, .84, .95, 1][j]; z = .06 + v * (ZR - .10)
            for i in range(s.nx + 1): q = i / s.nx; ph = q * math.tau * 8; x = inn + W_ * q + sway * (1 - v) ** 1.5 * (1 - q); co.append((s.sg * x, YC - .02 + amp * math.sin(ph) * (1.15 - .35 * v), z))
        ow.vertices.foreach_set("co", np.array(co, "f4").ravel()); ow.update()
        for i, r in enumerate(s.r): r.location.x = s.sg * (inn + W_ * (i + .25) / 8)
DL, DR = Drape(-1), Drape(1)
CORD = _em("cord")
for o, ol in ((rod("cd", V((0, 0, 0)), V((0, 0, 2.2)), .010, GOLD, c="noline"), .004), (lathe("cdt", [(0, .02), (.022, .01), (.030, -.02), (.018, -.045), (.040, -.15), (0, -.15)], GOLD, "noline", 20), .005)): o.parent = CORD; _hull(o, ol, taper=0.0)

# ================================================================ cast
AL, MC = al(), marc(); BA = buyer("ba", "#7a4fd0", "#c9632a", 8); BC = buyer("bc", "#3fae5a", "#e8b23a", 5)
BB = Act(Char("bb", shirt="#ff8a2b", hair="#5a3324", hair_style="none"), 12)      # the one with the toupee
_o0 = set(bpy.data.objects); shell_hat(BB.ch, "tp", "#5a3324", .50, -.30, -.02, 1.09, bumps=[]); TOUP = [o for o in bpy.data.objects if o not in _o0 and o.parent == BB.ch.head]
TP = _em("toup"); TP2 = _em("toup2"); TP2.parent = TP
CARDR = _em("cardr"); T_ = _em("cardt"); T_.parent = CARDR
for o, ol in ((rod("cr_s", V((0, 0, -.10)), V((0, 0, .18)), .012, WOODP, c="noline"), .005), (box("cr_b", .40, .022, .30, (0, 0, .30), CARDM, .02), .009), (box("cr_l", .36, .006, .015, (0, -.013, .18), sf("r", "#e8453c")), 0)): o.parent = CARDR; _hull(o, ol, taper=0.0) if ol else None
_c = bpy.data.curves.new("pr", "FONT"); _c.body = "$2"; _c.font = bpy.data.fonts.load(os.path.join(HERE, "..", "barberpole", "assets", "Nunito-Black.ttf")); _c.size = .27; _c.extrude = .004; _c.align_x = "CENTER"; _c.align_y = "CENTER"; _t = bpy.data.objects.new("prt", _c); T.link(_t, "noline"); bpy.context.view_layer.update()
PRICE = bpy.data.objects.new("price", bpy.data.meshes.new_from_object(_t.evaluated_get(bpy.context.evaluated_depsgraph_get()))); bpy.data.objects.remove(_t); PRICE.data.materials.clear(); PRICE.data.materials.append(T.flat("hm_price", "#d9263f", 1.0)); T.link(PRICE, "noline"); PRICE.parent = CARDR; PRICE.location = (0, -.018, .315); PRICE.rotation_euler = (math.pi / 2, 0, 0)
PF = puffs(14); POPS = [star(f"pop{i}", "#fff6c8" if i % 2 else "#ffd23f") for i in range(9)]
for o in POPS: _hull(o, .10, taper=0.0)

# ================================================================ motion
def turnfeet(f, f0, f1):
    """little steps on the spot while somebody turns round"""
    u = (f - f0) / max(1, f1 - f0); on = 0 < u < 1; h = .06 * abs(math.sin(u * math.tau)) if on else 0; return ((.085, 0, h if u % .5 < .25 or not on else 0), (-.085, 0, h if u % .5 >= .25 else 0))
def run_(f, f0, f1, pts, a, expr, yaw0, **k): Walk(pts, f0, f1, stride=.55).go(a, f, yaw0=yaw0, turn=4, **k, expr=expr)
WALLHEAD = YW - .02 - .04 - RY                           # head centre when it touches the wall
def buyer_a(f):
    """turns his back to the wall, leans on it, slides along it popping a row"""
    x0, y0 = -.26, .30; d = f - LEAN
    if f < DASH[0]:
        yaw = k1(f, (F0, -38), (OPEN[0], -38), (OPEN[0] + 7, 172), (TURN_A, 172), (LEAN - 2, 352)); yaw = yaw if f < LEAN else 352
        ln = ss((f - LEAN + 5) / 5); sl = .20 * ss((d - 2) / 9); BA.at(x0 + sl, y0 + .20 * ss((f - TURN_A) / 7), yaw)
        ex = "smile" if f < OPEN[0] + 3 else "confused" if f < TURN_A + 3 else "smug" if d < 1 else "shock"; j = .010 * math.sin(f * 2.6) * (d > 0)
        lg = turnfeet(f, TURN_A, LEAN - 2) if f < LEAN - 2 else ((.09 - sl * .3, -.06, 0), (-.09 - sl * .3, -.06, 0)); arms = (V((x0 + sl + .27, .45, .62 + j)), V((x0 + sl - .27, .45, .62 - j))) if d > 0 else (None, None)
        if ln > .5 and d <= 0: arms = ((.10, -.15, .72), (-.10, -.15, .74))
        if OPEN[0] + 4 < f < TURN_A: arms = ((.16, -.16, .82), None)
        BA.pose(f, ex, lean=-.62 * ln, legs=lg, armL=arms[0], armR=arms[1], head_nod=.40 * ln, head_tilt=.10 * math.sin(d * .9) * (d > 0), look=(1 if f < OPEN[0] else 0), nb=d > 0, bob=j)
    else: run_(f, DASH[0], DASH[0] + 13, [(x0 + .20, y0 + .20), (-.08, -.30), (-.26, -1.1), (-.80, -2.2), (-1.7, -3.2)], BA, "shock", -8, armL=(.26, -.12, .92), armR=(-.26, -.12, .92))
def buyer_b(f):
    """nose to the bubbles; the toupee stays behind"""
    x0, y0 = .60, .30; yaw = k1(f, (F0, 30), (OPEN[0] + 1, 30), (OPEN[0] + 8, 180), (STUCK, 180), (STUCK + 6, 352)); go = ss((f - 419) / 7); bk = ss((f - STUCK) / 5); x0 = .50
    if f < DASH[1]:
        BB.at(x0, y0 + .26 * go * (1 - .6 * bk), yaw); ex = "smile" if f < STUCK else "confused" if f < STUCK + 4 else "shock"
        up = ss((f - STUCK - 3) / 4); BB.pose(f, ex, lean=.36 * go * (1 - bk), head_nod=.10 * go * (1 - bk), legs=turnfeet(f, STUCK, STUCK + 6), armL=(lerp(.18, .20, up), -.06, lerp(.56, 1.42, up)), armR=(-lerp(.18, .20, up), -.06, lerp(.56, 1.42, up)), nb=f > STUCK, look=-1 if f < OPEN[0] else 0)
    else: run_(f, DASH[1], DASH[1] + 13, [(x0, y0 + .104), (.50, -.5), (.62, -1.4), (1.3, -2.5), (1.9, -3.2)], BB, "shock", -8, armL=(.20, -.06, 1.42), armR=(-.20, -.06, 1.42))
def buyer_c(f):
    """the third one stands in the middle and just looks at it, then at us"""
    x0, y0 = -.64, -.42; yaw = k1(f, (F0, 24), (OPEN[0] + 2, 24), (OPEN[0] + 9, 160), (436, 160), (441, 372))
    if f < DASH[2]:
        BC.at(x0, y0, yaw); BC.pose(f, "neutral" if f < OPEN[0] else "shock" if f < 436 else "skeptical", armL=(.10, -.17, .70) if f < 436 else (.17, .02, .55), armR=(-.10, -.17, .72) if f < 436 else (-.17, .02, .55), legs=turnfeet(f, OPEN[0] + 2, OPEN[0] + 9) if f < 430 else turnfeet(f, 436, 441), look=0)
    else: run_(f, DASH[2], DASH[2] + 11, [(x0, y0), (-.35, -1.2), (-.45, -2.0), (-1.7, -3.2)], BC, "worried", 12, armL=(.22, -.18, .70), armR=(-.22, -.18, .70))
WA, WM = Walk([(-.86, .30), (MX - .28, .50)], *STEP_IN), Walk([(.87, .30), (MX + .28, .50)], *STEP_IN)
def hop(f):
    u = max(0, min(1, (f - STEP_IN[0] - 1) / 7)); return POD * (1 - u * u) + .16 * math.sin(math.pi * u) * (1 - u * .4)
def inventors(f):
    haul = ss((f - PULL) / 5); rel = ss((f - 417) / 6); tada = ss((f - TADA + 6) / 6); ov = .04 * math.sin((f - TADA) * .8) * math.exp(-max(0, f - TADA) / 6) * (f > TADA); down = ss((f - STEP_IN[0]) / 5); w = .02 * math.sin(f * .35)
    CORD.location = (-1.07, .08, 1.62 - .42 * haul + .42 * ss((f - 418) / 12)); grip = V((-1.07, .06, 1.65 - .42 * haul))
    hit = f - BURY; sq = .10 * math.exp(-max(0, hit) / 4) * math.cos(hit * .8) if hit >= 0 else 0; under = ss((f - BURY + 2) / 3)
    if f < STEP_IN[0]:
        AL.at(-.86, .30, k1(f, (F0, 14), (PULL - 4, 14), (PULL + 2, -6), (TADA - 4, -6), (TADA, 12)), POD)
        out = V((-1.09, .10, 1.74 + w + ov)); inn = V((-.50, .12, 1.70 - w + ov)); al_l = k1(f, (PULL - 8, W3(AL, (.27, -.16, .84 + .07 * math.sin(f * .55)))), (PULL, W3(AL, (.16, -.14, .66))), (TADA - 5, W3(AL, (.17, -.10, .66))), (TADA, inn)); al_r = grip.lerp(out, ss((f - 416) / 7))
        AL.pose(f, "grin" if f < PULL or f > OPEN[0] + 2 else "smile", armL=al_l, armR=al_r, lean=.10 * haul * (1 - rel), bob=-.05 * haul * (1 - rel) + .02 * tada + ov * .3, head_tilt=.08 * math.sin(f * .16), head_yaw=.10)
        MC.at(.87, .30, -14, POD); hold = V((.93, .0, 1.02)); MC.pose(f, "smile" if f < OPEN[0] else "grin", armR=k1(f, (F0, W3(MC, (-.22, -.18, .82 + w))), (OPEN[0], W3(MC, (-.22, -.18, .82 + w))), (TADA - 4, W3(MC, (-.24, -.06, 1.10))), (TADA, V((.50, .12, 1.70 + w + ov)))), armL=hold, head_tilt=-.08 * math.sin(f * .16 + 1), head_yaw=-.08, bob=.02 * tada + ov * .3); hp, hd = MC.ch.hand_world("L"), V((-.22, -.12, 1))
    else:
        lk = "grin" if f < BURY - 2 else "shock"; up = ss((f - CARD + 5) / 6); k = dict(squash=1 - sq * .8, nb=True)
        WA.go(AL, f, yaw_end=8, yaw0=12, expr=lk, armL=(.13, -.17, .74), armR=(-.24 + .10 * under, -.12, lerp(.72, .98, up) + w - .42 * under), head_tilt=.09 * math.sin(f * .3) * (1 - under), **k)
        WM.go(MC, f, yaw_end=-8, yaw0=-16, expr=lk, armL=(.21, -.10, .60), armR=(-.24, -.27, .56), head_tilt=-.09 * math.sin(f * .3 + .5) * (1 - under), **k)
        for a in (AL, MC): a.ch.root.location.z = hop(f)
        bpy.context.view_layer.update(); hp, hd = MC.ch.hand_world("R"), V((-.02 + .05 * math.sin(f * .3) + .42 * ss((f - 479) / 7) + .10 * math.sin(max(0, f - 486) * .9) * math.exp(-max(0, f - 486) / 4), -.12, 1))
    return hp, hd
def anim(f):
    k = ss((f - OPEN[0]) / (OPEN[1] - OPEN[0])); DL.set(k, f); DR.set(k, f); buyer_a(f); buyer_b(f); buyer_c(f); hp, hd = inventors(f); gone = f > DASH[2] + 11
    for a in (BA, BB, BC):
        if gone: a.hide()
    # toupee: on his head until he turns round, then on the wall (middle strip or right hand strip never matters: it hangs beside the seam)
    M = BB.ch.head.matrix_world
    if f < STUCK: TP.matrix_world = M.copy()
    else: TP.matrix_world = Matrix.Translation(V((.50, WALLHEAD + .13, 1.17 - .02 * ss((f - STUCK) / 40)))) @ Euler((.55, .10 * math.sin((f - STUCK) * .9) * math.exp(-(f - STUCK) / 7), math.pi)).to_matrix().to_4x4()
    for o in TOUP: o.parent = TP
    HEADS[:] = [head(AL), head(MC)] if f >= STEP_IN[1] else []
    # bubbles pop in a row where buyer A slides
    row = sorted((i for i, (u, v) in enumerate(SL.c) if abs(ZB + v * SHH - 1.16) < .30), key=lambda i: SL.c[i][0]); cx = -.26 + .20 * ss((f - LEAN - 2) / 9)
    for w, x0 in ((SL, XL), (SM, MX)):
        for i, (u, v) in enumerate(w.c):
            X, Z = x0 + (u - .5) * w.w, ZB + v * SHH; t = f - LEAN - (0 if X < -.24 else (X + .24) / .20 * 9); on = -.48 < X < .16 and abs(Z - 1.10) < .28 - .3 * abs(X + .15) * .5; w.popped(i, ss(t / 2) if on else 0)
    flatstrip(SL, XL)
    if f < CURL: flatstrip(SM, MX); hide(SB_.o)
    else:
        fn = sheet_fn(f); SM.shape(fn); hide(SB_.o, False); SB_.shape(fn, side=-1)
    for i, o in enumerate(POPS):
        u = (f - LEAN - i * 1.4) / 6; s = i % 3 - 1; o.hide_render = not 0 < u < 1; [setattr(q, "hide_render", not 0 < u < 1) for q in o.children]
        r = .055 * math.sin(math.pi * min(1, max(0, u) * .8 + .2)); o.location = (cx + (-1) ** i * (.28 + .07 * u), .50, 1.10 + .17 * s + .10 * u); o.scale = (r,) * 3; o.rotation_euler = (0, i + u, 0)
    if f < BURY - 2:
        for i, o in enumerate(PF):
            j = i % 3; u = (f - DASH[j] - 1) / 16; c = ((-.18, .30), (.58, .15), (-.55, -.5))[j]
            if not 0 < u < 1 or i > 11: o.scale = (0, 0, 0); continue
            a = i * 2.4; e = eo(u, 3); o.location = (c[0] + .22 * math.cos(a) * e, c[1] + .10 * math.sin(a), .10 + .22 * e * (i % 4) / 3 + .1 * u); q = .15 * (1 - u) ** 1.2 * min(1, u * 6 + .3); o.scale = (q,) * 3; o.rotation_euler = (0, a, math.radians(-68))
    else: pose_puffs(PF, (MX, .62, .10), .50, (f - BURY + 1) / 14, .05)
    CARDR.location = hp - hd.normalized() * .04; CARDR.rotation_mode = "QUATERNION"; CARDR.rotation_quaternion = V((0, 0, 1)).rotation_difference(hd.normalized())
    # for the closer shot the showmen and their boxes stand further out, just off screen
    ex = .55 if MID <= f < WIDE else 0
    for s in (-1, 1):
        for n in ("pod", "podt", "podb"): bpy.data.objects[f"{n}{s}"].location.x = s * (.88 + ex)
    for a, s in ((AL, -1), (MC, 1)): a.ch.root.location.x += s * ex
    CORD.location.x -= ex; CARDR.location.x += ex
    if ex: BC.hide()
    cams(f, CAMS)
CAMS = [(F0, 0, MID, (.08, -4.62, 1.80), (.0, .2, 1.36), 46, (0, -4.45, 1.74), (.0, .2, 1.34), 46, 0, 5.0, V((0, .3, 1.2)), .1),
        (MID, 0, WIDE, (.12, -2.36, 1.45), (.14, .6, 1.12), 46, (.18, -2.26, 1.42), (.18, .6, 1.12), 46, 0, 4.0, V((.1, .7, 1.1)), .1),
        (WIDE, 0, WIDE + 6, (.0, -4.45, 1.74), (.0, .2, 1.34), 46, (0, -4.40, 1.72), (.0, .2, 1.34), 46, 0, 5.0, V((0, .3, 1.2)), .1),
        (WIDE + 5, 15, F1, (-.07, -3.3, 1.62), (-.07, .5, 1.34), 46, (-.07, -3.0, 1.56), (-.07, .5, 1.32), 46, 0, 4.0, V((0, .4, 1.2)), .1)]
KICKS += [(BURY, .5), (LEAN + 1, .2)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects), flush=True)
    run(anim, soft={DL.o, DR.o, SL.o, SR.o, SM.o, SB_.o})
