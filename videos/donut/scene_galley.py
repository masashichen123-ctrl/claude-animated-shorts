# "Why do donuts have holes?" - the ship's galley, 1847. Part A: solid balls, raw middles, a sailor who swallows a rock.
# Part B: Hanson Gregory, the tin pepper box, the first hole.
import os; os.environ["BLIGHT"] = "interior"
from common import *; from common import _em, _hull, _add, _p
import common

# ================================================================ timing: everything hangs on these frames
F0, F1 = 39, 694
PLOP = 85                 # "they didn't": the first ball thuds onto the sailor's plate
JUMP = 104                # the ladle smacks down: a ball hops out of the fat, plops back at JUMP + 11 and the sailor ducks
BALL = 139                # "solid ball" shown in the ladle
FRY = 166                 # "fried": it goes back into the fat
HOT = 179                 # "hot fat": boils over
CUT = 202                 # cut: "The outside got crispy"
CRISP = 224               # knife handle raps on the crust ("crispy" 226)
SLICE = 244               # knife goes through ("But" 245)
MID = 252                 # the half is turned to camera ("middle" 253)
RAWF = 268; GREASE = 283
ATE = 304                 # cut: the sailors
BITE = 317                # "ate"
GULP = 347                # "and it felt like swallowing ..."
ROCK = 386                # the lump lands ("rock" 388)
B0 = 400                  # cut: Hanson
SLAM = 500                # "enough" 502
GRAB0 = 516               # cut: "He grabbed the lid"
GRAB = 519
LID = 534                 # lid off ("lid" 535)
PUNCH = 591               # "punched" 592
OUT = 612                 # "right out" 613-620
PROUD = 634               # cut: "No middle"

# ================================================================ small helpers
def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def bump(f, a, b): return math.sin(math.pi * max(0.0, min(1.0, (f - a) / (b - a))))
def show(o, on):
    for q in (o, *o.children_recursive): q.hide_render = not on
def wp(a, p): c, s = math.cos(a.yaw), math.sin(a.yaw); return V((a.x + p[0] * c - p[1] * s, a.y + p[0] * s + p[1] * c, a.z + p[2]))
def grip(a, f, s, w, tol=0.02):
    d = V(w) - a.ch.hand_world(s)
    if d.length > tol and os.environ.get("CHECK"): print(f"REACH {f} {a.ch.name}{s} {d.length:.3f} short by", *(round(q, 2) for q in d), flush=True)
def rotm(o, m): o.rotation_euler = m.to_euler()
OFF_ = {1: 20, 2: 47, 4: 3, 5: 33}
common.blink = lambda f, seed, off=False: 0 if off else int((f + OFF_[seed]) % 74 in (0, 1, 2))

# ================================================================ materials
SX, BW, H = 2.45, 1.75, 2.62                                                          # side walls, back wall, ceiling
WALL = T.toon("ga_wall", "#ffffff", tex=P.planks("ga_wall", "#5fb3ab", "#1f4f55", 6, size=1024, vertical=False, knots=False, grain=0.7))
LOW = T.toon("ga_low", "#ffffff", tex=P.planks("ga_low", "#c9733a", "#61301a", 6, size=512, knots=False))
RIB = T.toon("ga_rib", "#ffffff", tex=P.planks("ga_rib", "#a85a30", "#4a2214", 4, size=512, nails=False))
FLOOR = T.toon("ga_floor", "#ffffff", tex=P.planks("ga_floor", "#e0a25a", "#7a4524", 7, size=1024, vertical=False, joints=True))
TBL = T.toon("ga_table", "#ffffff", tex=P.planks("ga_table", "#e39a4e", "#80441f", 5, size=512, vertical=False, nails=False))
STONE = T.toon("ga_brick", "#ffffff", tex=P.brick("ga_brick", "#c4603f", "#6d4238", seed=12))
IRON = T.toon("ga_iron", "#4b4a66", gloss=0.45); IRON2 = T.toon("ga_iron2", "#33314a", gloss=0.3)
COPPER = T.toon("ga_copper", "#e07a3e", gloss=0.6); BRASS = T.toon("ga_brass", "#f0b63a", gloss=0.6); PEW = T.toon("ga_pewter", "#aebccb", gloss=0.5)
FAT = soft("ga_fat", "#ffbe3a", shade=(0.86, 0.66, 0.42), lo=0.0, hi=1.0, gloss=0.6); FATB = soft("ga_fatb", "#ffe08a", shade=(0.94, 0.78, 0.52), lo=0.0, hi=1.0, gloss=0.8)
GLOW = T.flat("ga_glow", "#ff9a2e", 1.5); GLOW2 = T.flat("ga_glow2", "#ffe07a", 1.6); SACK = T.toon("ga_sack", "#ffffff", tex=P.plaster("ga_sack", "#ecd5a4", seed=71, patches=0, cracks=0)); ROPE = T.toon("ga_rope", "#d9b06a")

def seaview():
    from PIL import Image, ImageDraw
    fn = os.path.join(P.OUT, "ga_sea2.png")
    if not os.path.exists(fn):
        im = Image.new("RGB", (512, 512)); d = ImageDraw.Draw(im)
        for y in range(512): u = min(1, y / 270); d.line((0, y, 512, y), fill=tuple(int(a + (b - a) * u) for a, b in zip((62, 150, 240), (205, 238, 252))))
        for x, y, k in ((150, 150, 1.0), (380, 190, 0.8)):
            for a, b, q in ((-45, 6, 24), (-15, -10, 34), (22, -4, 30), (50, 8, 20)): d.ellipse((x + k * (a - q), y + k * (b - q * .7), x + k * (a + q), y + k * (b + q * .7)), fill=(255, 253, 246))
        for i, c in enumerate(((30, 120, 190), (24, 104, 178), (18, 88, 162), (14, 74, 146), (12, 62, 130))):
            y0 = 270 + 48 * i; d.polygon([(x, y0 + (6 + 2 * i) * math.sin(x / 512 * math.tau * (4 + i % 2) + i)) for x in range(0, 513, 8)] + [(512, 512), (0, 512)], fill=c)
            for q in range(5): x = (q * 107 + i * 61) % 470; d.rounded_rectangle((x, y0 + 20, x + 40, y0 + 25), 2, fill=(150, 215, 240))
        im.save(fn + f".{os.getpid()}.png"); os.replace(fn + f".{os.getpid()}.png", fn)
    return fn
SEA = emit_tex("ga_sea", seaview(), 1.0); _n = SEA.node_tree; _im = [n for n in _n.nodes if n.type == "TEX_IMAGE"][0]
_tc = _n.nodes.new("ShaderNodeTexCoord"); SEAMAP = _n.nodes.new("ShaderNodeMapping"); SEAMAP.inputs["Scale"].default_value = (0.62, 0.62, 1); _n.links.new(_tc.outputs["UV"], SEAMAP.inputs["Vector"]); _n.links.new(SEAMAP.outputs[0], _im.inputs["Vector"])

# ================================================================ set (camera looks toward +y)
SWING = []                                                                            # (root, amplitude, phase): everything hanging swings with the ship
def swing_root(name, x, y, z, amp, ph): r = _em(name); r.location = (x, y, z); SWING.append((r, amp, ph)); return r
def par(r, *os_):
    for o in os_: o.parent = r
def room():
    g = T.box("floor", (2 * SX, 7.0, 0.1), (0, -1.75, -0.05), FLOOR, c="noline"); T.uv_box(g, 1.9)
    w = T.box("bw", (2 * SX, 0.2, H), (0, BW + 0.1, H / 2), WALL); T.uv_box(w, 1.9)
    for s in (-1, 1): o = T.box(f"sw{s}", (0.2, 7, H), (s * (SX + 0.1), -1.75, H / 2), WALL); T.uv_box(o, 1.9); o.visible_shadow = False
    c = T.box("ceil", (2 * SX, 7, 0.1), (0, -1.75, H + 0.05), FLOOR); T.uv_box(c, 1.9); c.visible_shadow = False
    q = MB(); q.box((2 * SX, 0.05, 0.86), (0, BW - 0.025, 0.43)); q.obj("wain", LOW, W, 1.1); q = MB(); q.box((2 * SX, 0.10, 0.09), (0, BW - 0.05, 0.90)); q.box((2 * SX, 0.08, 0.12), (0, BW - 0.04, 0.06)); q.obj("rail", RIB, W, 1.0)
    q = MB()
    for x in (-2.36, -1.22, 0.02, 1.26, 2.36): q.box((0.17, 0.16, H), (x, BW - 0.08, H / 2)); q.tri([(x - 0.085, H - 0.45), (x + 0.085, H - 0.45), (x, H - 0.55)], BW - 0.34, BW)
    q.obj("ribs", RIB, W, 1.0)
    q = MB()
    for y in (1.25, 0.35, -0.6): q.box((2 * SX, 0.20, 0.20), (0, y, H - 0.10))
    o = q.obj("beams", RIB, W, 1.0); o.visible_shadow = False
    for s in (-1, 1):
        q = MB()
        for y in (0.9, -0.2, -1.3): q.box((0.14, 0.16, H), (s * (SX - 0.07), y, H / 2))
        q.box((0.05, 5, 0.86), (s * (SX - 0.025), -0.75, 0.43)); o = q.obj(f"sribs{s}", RIB, W, 1.0); o.visible_shadow = False
    for i, (x, z, r) in enumerate(((-0.60, 1.62, 0.27), (0.64, 1.62, 0.27))):           # portholes
        d = T.cyl(f"ph{i}", r, 0.02, (x, BW - 0.012, z), SEA, seg=40, rot=(D2(90), 0, 0)); me = d.data; me.uv_layers.new() if not me.uv_layers else None; u = me.uv_layers.active.data
        for p in me.polygons:
            for li in p.loop_indices: v = me.vertices[me.loops[li].vertex_index].co; u[li].uv = (0.5 + v.x / (2 * r) + 0.3 * i, 0.5 + (-v.y if False else v.y) / (2 * r))
        torus(f"phr{i}", r + 0.03, 0.05, (x, BW - 0.03, z), (D2(90), 0, 0), BRASS, seg=40, rs=10); torus(f"phq{i}", r - 0.02, 0.018, (x, BW - 0.04, z), (D2(90), 0, 0), IRON2, seg=40)
        for k in range(8): a = math.tau * k / 8 + 0.2; T.ell(f"phb{i}{k}", (0.017,) * 3, (x + (r + 0.03) * math.cos(a), BW - 0.085, z + (r + 0.03) * math.sin(a)), IRON2, c="noline", seg=10, rings=6)
def shelf(i, x, y, z, w, seed):
    b = MB(); b.box((w, 0.24, 0.045), (x, y, z)); b.box((w, 0.02, 0.05), (x, y - 0.115, z + 0.075)); [b.box((0.04, 0.20, 0.14), (x + s * (w / 2 - 0.08), y + 0.02, z - 0.09)) for s in (-1, 1)]; b.obj(f"shf{i}", RIB, W, 0.8)
    rr = random.Random(seed); C_ = ("#e2574a", "#f2b632", "#3f7fc8", "#7a4fae", "#f0e2c4", "#4f9a5a"); q = x - w / 2 + 0.10; k = 0
    while q < x + w / 2 - 0.06:
        r = rr.uniform(0.045, 0.068); h = rr.uniform(0.13, 0.22); col = tc(C_[rr.randrange(6)])
        if k % 3 == 2: o = lathe(f"bt{i}{k}", [(0, 0), (r, 0), (r, h * .62), (r * .38, h * .85), (r * .36, h * 1.2), (0, h * 1.2)], col, W, 16, smooth=True); o.location = (q, y, z + 0.024); T.cyl(f"btc{i}{k}", r * .3, .04, (q, y, z + h * 1.2 + .035), M["bench"], seg=10)
        else: T.cyl(f"jr{i}{k}", r, h, (q, y, z + 0.024 + h / 2), col, seg=18); T.cyl(f"jrl{i}{k}", r * 1.08, 0.03, (q, y, z + 0.03 + h), M["bench"], seg=18)
        q += r * 2 + rr.uniform(0.045, 0.07); k += 1
def pan(i, x, y, r, mat, amp, ph):
    e = swing_root(f"pan{i}", x, y, H - 0.22, amp, ph); a = lathe(f"pan{i}b", [(0, 0), (r * .92, 0), (r, .055), (r * .95, .055), (r * .87, .012), (0, .012)], mat, W, 28); a.rotation_euler = (D2(90), 0, 0); a.location = (0, 0.03, -0.36 - r)
    par(e, a, rod(f"pan{i}h", (0, 0.0, -0.05), (0, 0.0, -0.37), 0.014, IRON2), T.cyl(f"pan{i}k", 0.03, 0.02, (0, 0, -0.03), IRON2, seg=12, rot=(D2(90), 0, 0)))
def sack(i, x, y, k, seed):
    b = blob(f"sack{i}", (0.21 * k, 0.17 * k, 0.25 * k), (x, y, 0.23 * k), SACK, W, seed, seg=22, rings=16); T.cyl(f"sackn{i}", 0.05 * k, 0.09 * k, (x, y, 0.49 * k), SACK, seg=14, r2=0.09 * k); torus(f"sackr{i}", 0.055 * k, 0.012, (x, y, 0.455 * k), (0, 0, 0), ROPE, seg=20)
def dressing():
    q = MB(); q.box((1.5, 0.05, 0.05), (-1.55, 1.10, H - 0.21)); q.box((1.7, 0.05, 0.05), (1.45, 1.10, H - 0.21)); q.obj("prail", IRON2, W)
    for i, (x, r, m) in enumerate(((-2.12, .13, COPPER), (-1.72, .16, IRON), (1.02, .15, COPPER), (1.42, .12, PEW), (1.80, .16, COPPER), (2.16, .11, IRON))): pan(i, x, 1.06, r, m, 0.055, i * 0.35)
    for i, (x, y) in enumerate(((-0.02, 0.32), (2.02, 0.32))):                          # strings of onions and sausages
        e = swing_root(f"on{i}", x, y, H - 0.2, 0.06, i + 0.4); ps = [rod(f"onr{i}", (0, 0, 0), (0, 0, -0.34), 0.008, ROPE)]
        for k in range(7): a = k * 2.4; ps.append(T.ell(f"onb{i}{k}", (0.050, 0.050, 0.046), (0.045 * math.cos(a), 0.045 * math.sin(a), -0.10 - 0.045 * k), tc("#d9803a" if i == 0 else "#f3ead8"), seg=14, rings=9))
        par(e, *ps)
    shelf(0, -1.72, BW - 0.14, 1.28, 0.80, 3); shelf(1, 1.80, BW - 0.14, 1.36, 0.86, 5); shelf(2, 1.80, BW - 0.14, 1.78, 0.86, 9); shelf(3, 0.02, BW - 0.24, 1.10, 0.0 + 0.62, 14)
    barrel("ba0", 2.12, 1.30); barrel("ba1", 1.62, 1.42, s_=0.9); barrel("ba2", -2.10, -0.85, s_=0.95); barrel("ba3", 0.0, 1.42, s_=0.86); T.ell("bacheese", (0.17, 0.17, 0.09), (1.62, 1.42, 0.71), tc("#f6c53a"), seg=24, rings=12)
    for i, (x, y, k, s) in enumerate(((2.16, 0.62, 1.05, 3), (2.08, 0.22, 0.9, 5), (-1.95, 1.35, 1.0, 8), (0.45, 1.45, 0.9, 11))): sack(i, x, y, k, s)
    for k in range(4): torus(f"coil{k}", 0.17 - 0.012 * k, 0.026, (-1.78, -1.35, 0.03 + 0.045 * k), (0, 0, k), ROPE, seg=28, rs=8)
    T.box("crate", (0.46, 0.42, 0.34), (-2.10, -0.20, 0.17), TBL); q = MB(); [q.box((0.48, 0.44, 0.045), (-2.10, -0.20, z)) for z in (0.05, 0.17, 0.29)]; q.obj("crateb", RIB, W, 0.6)
    for k, (x, y) in enumerate(((-2.20, -0.26), (-2.04, -0.14), (-2.02, -0.32), (-2.16, -0.10))): T.ell(f"apple{k}", (0.07, 0.07, 0.065), (x, y, 0.39), tc(("#e2453a", "#f0a53a")[k % 2]), seg=16, rings=10)
    rod("brm", (-2.28, 0.35, 0.05), (-2.33, 0.75, 1.45), 0.018, M["bench"]); T.cyl("brh", 0.10, 0.22, (-2.28, 0.36, 0.11), ROPE, seg=16, r2=0.05)
def table_front():
    """what stands on the floor in front of the table: rope, flour, a keg"""
    for k in range(4): torus(f"tcoil{k}", 0.150 - 0.010 * k, 0.027, (0.55 + 0.006 * (k % 2), -0.74, 0.03 + 0.045 * k), (0, 0, k), tc("#b06a35"), seg=30, rs=8)
    rod("tcoile", (0.60, -0.90, 0.027), (0.30, -0.93, 0.027), 0.026, tc("#b06a35")); sack(8, 1.02, -0.76, 0.74, 21); barrel("tkeg", 1.42, -0.74, s_=0.62)
room(); dressing(); table_front()
LAMP = swing_root("lamp", 0.10, -0.05, H - 0.02, 0.10, 0.0)                              # the big lantern
par(LAMP, rod("lmr", (0, 0, 0), (0, 0, -0.20), 0.010, IRON2), torus("lmt", 0.045, 0.010, (0, 0, -0.235), (D2(90), 0, 0), BRASS, seg=20), T.cyl("lm1", 0.095, 0.07, (0, 0, -0.30), BRASS, seg=18, r2=0.03), T.cyl("lm2", 0.080, 0.17, (0, 0, -0.42), GLOW2, seg=18), T.cyl("lm3", 0.10, 0.04, (0, 0, -0.52), BRASS, seg=18))
par(LAMP, *[rod(f"lmb{i}", (0.088 * math.cos(i * math.pi / 2 + .5), 0.088 * math.sin(i * math.pi / 2 + .5), -0.33), (0.088 * math.cos(i * math.pi / 2 + .5), 0.088 * math.sin(i * math.pi / 2 + .5), -0.51), 0.008, IRON2) for i in range(4)])
for o in bpy.data.objects:
    if o.name.startswith(("lm", "pan", "on", "prail")): o.visible_shadow = False

# --- stove and pot
PX, PY = -0.88, 0.02; ST = 0.40; PR = 0.31; RIM = ST + 0.31; FZ = RIM - 0.035
def stove():
    T.box("hearth", (1.16, 0.86, 0.08), (PX, PY + 0.02, 0.04), STONE); T.uv_box(bpy.data.objects["hearth"], 0.8)
    T.box("st_b", (0.92, 0.62, 0.25), (PX, PY, 0.235), IRON); T.box("st_t", (1.02, 0.70, 0.045), (PX, PY, ST - 0.022), IRON2)
    for a in (-0.4, 0.4):
        for b in (-0.25, 0.25): T.box(f"st_l{a}{b}", (0.06, 0.06, 0.08), (PX + a, PY + b, 0.10), IRON2)
    T.box("st_f", (0.40, 0.03, 0.17), (PX - 0.10, PY - 0.32, 0.235), IRON2); T.box("st_g", (0.32, 0.012, 0.115), (PX - 0.10, PY - 0.337, 0.235), GLOW, c="noline")
    for k in range(5): T.box(f"st_r{k}", (0.018, 0.02, 0.13), (PX - 0.22 + 0.06 * k, PY - 0.345, 0.235), IRON2)
    T.cyl("st_k", 0.035, 0.03, (PX + 0.28, PY - 0.33, 0.25), BRASS, seg=16, rot=(D2(90), 0, 0))
    rod("flue", (PX - 0.62, 0.95, 0.0), (PX - 0.62, 0.95, H), 0.095, IRON); [T.cyl(f"flr{k}", 0.115, 0.05, (PX - 0.62, 0.95, z), IRON2, seg=20) for k, z in enumerate((0.7, 1.5, 2.2))]
    o = lathe("pot", [(0, 0), (PR * 0.86, 0), (PR * 1.0, 0.07), (PR * 1.02, 0.24), (PR * 1.0, 0.285), (PR * 1.09, 0.295), (PR * 1.09, 0.31), (PR * 0.97, 0.31), (PR * 0.95, 0.20), (0, 0.18)], COPPER, W, 44); o.location = (PX, PY, ST)
    for s in (-1, 1): torus(f"poth{s}", 0.06, 0.016, (PX + s * (PR + 0.035), PY, ST + 0.20), (0, D2(90), D2(90)), IRON2, seg=20)
    T.cyl("fat", PR * 0.965, 0.012, (PX, PY, FZ - 0.006), FAT, c="noline", seg=44)
stove()
BUB = [T.ell(f"bub{i}", (1, 1, 0.75), (0, 0, -9), FATB, c="noline", seg=14, rings=8) for i in range(26)]
for o in BUB: o.visible_shadow = False
SPL = [drop(f"spl{i}", "#ffbe3a", 0.9) for i in range(14)]
_r = random.Random(12); BP = [(math.sqrt(_r.random()) * PR * 0.86, _r.uniform(0, math.tau), _r.uniform(0, 30), _r.uniform(15, 26), _r.uniform(0.6, 1.25)) for _ in BUB]
STEAM = puffs(7)
def boil(f, heat):
    for i, (o, (r, a, p, T_, k)) in enumerate(zip(BUB, BP)):
        if i > 9 + 17 * heat: o.scale = (0,) * 3; continue
        per = T_ * (1 - 0.35 * (i % 2)); n = int((f + p) // per); u = ((f + p) % per) / per; a2 = a + n * 2.4; r2 = r if not heat else r
        s = 0.021 * k * (1 + 0.35 * heat) * (ss(u / 0.55) if u < 0.9 else (1 - u) / 0.1); o.location = (PX + r2 * math.cos(a2), PY + r2 * math.sin(a2), FZ - 0.004); o.scale = (s, s, s)
def splash(f, t0, x, y, k=1.0):
    for i, o in enumerate(SPL):
        n = f - t0 - (i % 3); T_ = 13 + i % 4
        if not 0 <= n < T_: o.location.z = -9; continue
        a = i * 2.4; v = (0.007 + 0.0035 * (i % 3)) * k; vz = 0.0042 * T_ * 0.95; z = FZ + vz * n - 0.0042 * n * n; o.location = (x + math.cos(a) * (0.06 + v * n), y + math.sin(a) * (0.04 + v * 0.7 * n), max(z, FZ - 0.05)); o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1)
        if z < FZ - 0.02: o.location.z = -9
def steam(f, k=1.0):
    for i, o in enumerate(STEAM):
        u = ((f + i * 11.3) % 78) / 78; x = PX - 0.10 + 0.05 * i - 0.05; s = 0.075 * k * math.sin(math.pi * u) ** 0.8 * (0.7 + 0.3 * math.sin(i * 2)); o.location = ((PX - .36 + .05 * math.sin(i * 2.7 + u * 3)) if i % 3 else PX + .36, (PY + .05) if i % 3 else .75, FZ + 0.10 + 0.75 * u); o.rotation_euler = (0, 0.2 * math.sin(i + f * 0.03), 0); o.scale = (max(s, 0.0001),) * 3

# --- ladle: origin at the middle of the bowl's rim plane, handle rises toward local +y
LAD = _em("ladle"); LH = V((0, 0.335, 0.155))
_p(lathe("lad_b", [(0, -.062), (.045, -.056), (.085, -.032), (.105, 0), (.112, 0), (.092, -.040), (.050, -.066), (0, -.073)], PEW, "noline", 28, smooth=True), LAD, 0.006); _p(rod("lad_h", (0, 0.10, 0.002), LH * 1.10, 0.015, PEW, c="noline"), LAD, 0.006)
def pose_ladle(b, az, tip=0.0):
    """b = bowl centre; az = direction (degrees, from +y toward +x) in which the handle leaves; returns the hand point"""
    m = Matrix.Rotation(D2(-az), 3, "Z"); ax = (m @ LH).normalized(); m = Matrix.Rotation(tip, 3, ax) @ m; h = V(b) + (Matrix.Rotation(D2(-az), 3, "Z") @ LH); LAD.location = h - m @ LH; rotm(LAD, m); return h
FB = [dough_ball(f"fb{i}", 0.098) for i in range(6)]                                      # golden balls of shot 1
# --- plate the sailor holds
def plate(name, r=0.15):
    e = _em(name); _p(lathe(name + "_m", [(0, 0), (r * .62, 0), (r * .70, .012), (r, .026), (r, .034), (r * .68, .020), (0, .010)], PEW, "noline", 32), e, 0.005); return e
PLT = plate("plt")
# --- table
TX, TY, TZ = 0.98, -0.16, 0.56
tb = MB(); tb.box((1.24, 0.52, 0.05), (TX, TY, TZ - 0.025)); tb.box((1.12, 0.03, 0.12), (TX, TY - 0.21, TZ - 0.11)); tb.box((1.12, 0.03, 0.12), (TX, TY + 0.21, TZ - 0.11))
for a in (-0.55, 0.55):
    for b in (-0.20, 0.20): tb.box((0.08, 0.08, TZ - 0.05), (TX + a, TY + b, (TZ - 0.05) / 2))
tb.box((1.1, 0.05, 0.05), (TX, TY, 0.14)); TAB = tb.obj("gtable", TBL, W, 0.8)
BRD = T.box("board", (0.44, 0.34, 0.028), (TX, TY + 0.04, TZ + 0.014), LOW); T.uv_box(BRD, 0.5); BZ = TZ + 0.028
TPROP = []                                                                                # table props that hop at the slam
def runner(w=0.72, n=9):
    """striped cloth across the table, hanging over the front edge in soft folds"""
    bm = bmesh.new(); C_ = ("#e2453b", "#fbf0d6"); K = 4; yf = TY - 0.26; path = [(TY + 0.25, TZ + .003), (TY, TZ + .003), (yf - .004, TZ + .003), (yf - .012, TZ - .008)] + [(yf - .016, TZ - .03 - .25 * j / 5) for j in range(6)]; rows = []
    for i in range(n * K + 1):
        u = i / (n * K); row = []
        for j, (y, z) in enumerate(path): h = max(0, (j - 3) / 6); row.append(bm.verts.new((TX + (u - .5) * w * (1 + .03 * h), y - .016 * h * (1 + math.sin(u * 27)), z - (.014 * math.sin(u * 27 + 1) if j == len(path) - 1 else 0))))
        rows.append(row)
    for i in range(n * K):
        for j in range(len(path) - 1): fc = bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1])); fc.material_index = (i // K) % 2
    bm.normal_update(); return T.mesh_obj("runner", bm, [T.toon("rn" + c[1:], c, shadow=(.72, .66, .84), ao=False) for c in C_], W)
RUN = runner()
def tprop(name, x, y, *parts): e = _em(name); e.location = (x, y, TZ); par(e, *parts); TPROP.append(e); return e
tprop("mug", TX - 0.50, TY + 0.10, lathe("mugb", [(0, 0), (.055, 0), (.058, .12), (.050, .12), (.047, .02), (0, .02)], tc("#7a4fae"), W, 24), torus("mugh", .035, .009, (-.075, 0, .06), (D2(90), 0, 0), tc("#7a4fae"), seg=18))
_bw = [lathe("bwlb", [(0, 0), (.07, 0), (.14, .08), (.13, .085), (.06, .02), (0, .02)], tc("#3f7fc8"), W, 28)] + [T.ell(f"bwd{i}", (.052, .052, .045), (.05 * math.cos(i * 2.1), .05 * math.sin(i * 2.1), .085 + .03 * (i == 3)), tc("#f59a2c"), seg=16, rings=10) for i in (0, 1, 3)]; tprop("bwl", TX - 0.36, TY + 0.13, *_bw)
tprop("bun", TX - 0.47, TY - 0.12, *[T.ell(f"egg{i}", (.040, .040, .046), (.056 * math.cos(i * 2.1), .05 * math.sin(i * 2.1), .045), tc(("#7fb03f", "#e2453a", "#7fb03f")[i]), seg=16, rings=10) for i in range(3)])
# --- shot 3: the big ball, whole and in halves, and the knife
R3 = 0.155; BIG = dough_ball("big", R3); HB = dough_ball("hb", R3, half=True); HF = dough_ball("hf", R3, half=True)
def wet(root, r):
    """the raw middle, wet: a bulging gob and a few shiny spots on the cut face"""
    b = T.ell(root.name + "_gob", (r * .60, .014, r * .48), (0, -.004, 0), RAW, c="noline", seg=32, rings=16); b.parent = root
    for i, (x, z, a, c) in enumerate(((-.26, .22, .11, .055), (-.10, .31, .045, .035), (.26, -.12, .07, .03), (.02, -.22, .05, .022))): g = T.ell(f"{root.name}_gl{i}", (r * a, .004, r * c), (r * x, -.0175, r * z), T.flat("ga_white", "#ffffff"), c="noline", seg=14, rings=8); g.parent = root
    for i, (x, z, k) in enumerate(((.42, .20, .05), (-.40, -.18, .045), (.18, .37, .035), (-.22, .02, .05), (.12, .08, .04))): g = T.ell(f"{root.name}_h{i}", (r * k, .003, r * k), (r * x, -.0035 if abs(x) > .3 else -.0165, r * z), soft("ga_pore", "#e8cf9a"), c="noline", seg=12, rings=6); g.parent = root
wet(HB, R3); wet(HF, R3)
def goo(name, mat):
    bm = T.bm_sphere(1, 18, 14)
    for v in bm.verts: k = 0.45 + 0.55 * max(0, -v.co.z) ** 0.7 if v.co.z < 0 else 0.45 + 0.4 * v.co.z; v.co = V((v.co.x * k, v.co.y * k, v.co.z - 1))
    o = T.mesh_obj(name, bm, mat, "noline"); _hull(o, 0.12, taper=0); return o
GOO = [goo(f"goo{i}", RAW) for i in range(2)]; GRS = [drop(f"grs{i}", "#ffbe3a", 0.8) for i in range(5)]
CRU = [T.box(f"cru{i}", (0.020, 0.016, 0.014), (0, 0, -9), CRUST, c="noline") for i in range(12)]
KN = _em("knife"); _bm = bmesh.new(); _pt = [(0, .035), (.30, .035), (.36, .012), (.33, -.02), (.0, -.035)]
_a = [_bm.verts.new((x, -.004, z)) for x, z in _pt]; _b = [_bm.verts.new((x, .004, z)) for x, z in _pt]; _bm.faces.new(_a); _bm.faces.new(_b[::-1]); [_bm.faces.new((_a[i], _b[i], _b[(i + 1) % 5], _a[(i + 1) % 5])) for i in range(5)]; bmesh.ops.recalc_face_normals(_bm, faces=_bm.faces[:])
_p(T.mesh_obj("knb", _bm, STEEL(), "noline", smooth=False), KN, 0.006); _p(rod("knh", (-.14, 0, 0), (.0, 0, 0), .020, OAKM(), c="noline"), KN, 0.006)       # blade along +x from the hand end
STARS = [star(f"gst{i}") for i in range(8)]
def pop(i, p, f, t0, r=0.07, life=12):
    n = f - t0; o = STARS[i]
    if not 0 <= n < life: return
    s = r * math.sin(math.pi * (n + 1) / (life + 1)) ** 0.7; o.location = p; o.scale = (s,) * 3; o.rotation_euler = (0, n * 0.12 + i, 0)
# --- shot 4: balls that get bitten
def bitten(name, r, c, rb):
    """dough ball with a bite out of it: bite centre c and radius rb in units of r"""
    root = _em(name); bm = T.bm_sphere(1, 56, 36); C_ = V(c); ins = set()
    for v in bm.verts:
        d = v.co - C_
        if d.length < rb:                                                                 # push the skin back onto the bite's bowl, with tooth scallops
            u = v.co.copy(); dr = -C_.normalized(); a, b, cc = 1.0, 2 * u.dot(dr) - 2 * C_.dot(dr), (u - C_).length_squared - rb * rb; t = (-b + math.sqrt(max(0, b * b - 4 * cc))) / 2; v.co = u + dr * t; ins.add(v.index)
    for v in bm.verts: v.co = V((v.co.x * r, v.co.y * r, v.co.z * r * 0.84))
    for fc in bm.faces:
        n = sum(v.index in ins for v in fc.verts)
        if n >= 3: q = sum((v.co for v in fc.verts), V()) / len(fc.verts); fc.material_index = 2 if q.length < r * 0.52 else 1
    o = T.mesh_obj(name + "_b", bm, [CRUST, CRUMB, RAW], "noline"); _p(o, root, 0.007); return root
RB = 0.118; B1 = dough_ball("b1", RB); B1B = bitten("b1b", RB, (0.25, -0.70, 0.75), 0.72); B2 = dough_ball("b2", RB); B2B = bitten("b2b", RB, (-0.15, -0.75, 0.72), 0.70)
# --- part B: pepper box, Hanson's ball, the ball with its hole, the plug
PBR, PBH = 0.060, 0.165; BOX, BLID = pepper_box("pb", PBR, PBH)
RH = 0.158; HBALL = dough_ball("hball", RH); HR = PBR * 0.98
def holed(name, r, h, zk):
    root = _em(name); pr = []; mid = (r + h) / 2; w = (r - h) / 2; N = 16
    for i in range(N + 1):                                                                 # outside skin: crust
        t = math.pi / 2 - math.pi * i / N; pr.append((mid + w * math.copysign(abs(math.cos(t)) ** 0.9, math.cos(t)), zk * r * math.sin(t)))
    a = lathe(name + "_o", pr, CRUST, "noline", 44, smooth=True)
    q = [(mid - w * abs(math.cos(t)) ** 0.42, zk * r * math.sin(t)) for t in (math.pi / 2 - math.pi * i / 12 for i in range(13))]; b = lathe(name + "_i", q[:5], CRUMB, "noline", 44, smooth=True); d = lathe(name + "_j", q[4:], soft("ga_deep", "#c98a45", shade=(.7, .5, .5), lo=0, hi=1.2), "noline", 44, smooth=True); _p(a, root, 0.007); _p(b, root, 0); _p(d, root, 0); return root
HOL = holed("hol", RH, HR, 0.52)
PLUG = _em("plug"); _w = PBR * 0.93
for i, (z0, z1, m, k) in enumerate(((.02, -.035, CRUMB, 1.0), (-.035, -.085, RAW, .985), (-.085, -.105, CRUMB, 1.0), (-.105, -.122, CRUST, 1.0))): o = T.cyl(f"plg{i}", _w * k, z0 - z1, (0, 0, (z0 + z1) / 2), m, c="noline", seg=28); _p(o, PLUG, 0.006)
PLUG.parent = BLID
PUFF = puffs(6)
CAST = {}
SL = sailor("sl", "#d8463c", seed=4); S2 = sailor("s2", "#f0a02e", "#6a3a20", seed=5, moustache=False); HG = hanson(seed=1)
for v in bpy.data.objects["hg_hair"].data.vertices:              # tuck the hair under the cap band (it poked through from the side)
    d = math.hypot(v.co.x, v.co.y - .012); lim = .235 * (1.02 - .17 * ss((v.co.z - (.223 * .60 - .085)) / .035))
    if v.co.z > .223 * .60 - .085 and d > lim: v.co.x *= lim / d; v.co.y = .012 + (v.co.y - .012) * lim / d
CK = Act(Char("ck", shirt="#7a4fae", hair="#4a3326", hair_style="none", moustache=True, apron="#fbf6ea"), 2); shell_hat(CK.ch, "kerch", "#e2453b", 0.50, -0.30, 0.02, 1.07)
def lump(a, name):
    o = T.ell(name, (0.082, 0.070, 0.074), (0, 0, 0), a.ch.torso.data.materials[0], c="noline", seg=26, rings=18); o.parent = a.ch.torso; _hull(o, 0.012, taper=0.2)
    t = torus(name + "_r", 1.0, 0.075, (0, .012, 0), (D2(90), 0, 0), T.flat("limb_ink", INK), c="noline", seg=40, rs=8); t.scale = (.080, .070, .070); t.parent = o
    g = T.ell(name + "_g", (.022, .006, .013), (-.030, -.062, .034), T.flat("ga_shine", "#ff9a8a"), c="noline", seg=14, rings=8); g.parent = o; return o
LUM = lump(SL, "lum")
SETS = {1: [LAD, PLT, *FB, *STEAM], 3: [BIG, HB, HF, KN, *GOO, *GRS, *CRU], 4: [B1, B1B, B2, B2B, LUM], 5: [HBALL, HOL, PLUG, *GRS]}

# ================================================================ shots 1-2: the pot
CK1 = (PX + 0.03, 0.575); SA1 = (-0.03, 0.275)
LK = ((39, V((PX, PY - .02, .60)), 26, 0.), (47, V((PX, PY - .02, .60)), 26, 0.), (60, V((PX + .10, PY - .03, .86)), 24, 0.), (68, V((PX + .15, PY - .03, .87)), 18, 0.), (80, V((-.42, .06, .84)), -52, 0.), (PLOP - 4, V((-.42, .06, .84)), -52, 0.), (PLOP + 1, V((-.42, .06, .84)), -52, 1.35),
      (PLOP + 10, V((-.42, .06, .85)), -52, 1.25), (99, V((PX + .10, PY - .04, .85)), -10, 0.), (JUMP, V((PX, PY - .02, .60)), 26, 0.), (118, V((PX, PY - .02, .60)), 26, 0.), (126, V((PX + .14, PY - .04, .87)), 22, 0.), (133, V((PX + .28, PY - .05, .93)), 10, 0.), (BALL, V((PX + .295, PY - .05, .965)), 8, 0.), (153, V((PX + .295, PY - .05, .955)), 8, 0.), (159, V((PX + .20, PY - .06, .88)), 16, 0.), (FRY - 1, V((PX + .03, PY - .08, .80)), 10, 0.), (FRY + 4, V((PX, PY - .06, .60)), 26, 0.), (F1, V((PX, PY - .06, .60)), 26, 0.))
FLOAT = [(0, 0), (-.17, .05), (.16, .09), (-.03, .18), (.17, -.10), (-.15, -.14)]
def shot_pot(f):
    b, az, tip = key(f, LK); b = V(b); dip = b.z < 0.66
    if FRY + 4 < f: b += V((0.045 * math.sin((f - FRY) * 0.22), 0.03 * math.cos((f - FRY) * 0.22) - 0.03, 0)) * ss((f - FRY - 4) / 8)
    h = pose_ladle(b, az, tip); inlad = LAD.location + LAD.rotation_euler.to_matrix() @ V((0, 0, 0.030))
    heat = ss((f - FRY) / 5); boil(f, heat); steam(f, 0.8 + 0.5 * heat); splash(f, HOT if f >= HOT - 1 else FRY + 1 if f > 150 else JUMP + 11 if f >= JUMP + 11 else JUMP - 1, PX + (.17 if JUMP + 11 <= f < 150 else 0), PY - .05, 1.5 if f >= HOT - 1 or JUMP + 11 <= f < 150 else 1.0)
    pc = V((-.345, -.02, .715)); wob = -0.05 * bump(f, PLOP + 1, PLOP + 9) - 0.045 * ss((f - PLOP) / 4) + 0.045 * ss((f - 118) / 10); duck = ss((f - JUMP - 2) / 4) * (1 - ss((f - JUMP - 15) / 9)); pc.z += wob - .05 * duck
    for i, o in enumerate(FB):
        x, y = FLOAT[i]; j = 0.012 * math.sin(f * (0.16 + 0.12 * heat) + i * 1.7); r = 1 if i > 0 else 0
        o.location = (PX + x + 0.01 * math.sin(f * 0.07 + i), PY + y, FZ + 0.005 + j); o.rotation_euler = (0.15 * math.sin(f * 0.09 + i), 0.12 * math.cos(f * 0.08 + i * 2), i)
        if i == 0 and f >= 44:                                                             # first ball: ladle -> plate
            fl = FB[0].location.copy(); k = max(0, min(1, (f - PLOP + 3) / 4)); o.location = V((fl.x, fl.y, max(fl.z, inlad.z))) if f < 52 else inlad
            if f >= PLOP - 3: s = LAD.location if False else V((-.42, .06, .87)); e = pc + V((0, 0, .098)); o.location = V((lerp(s.x, e.x, k), lerp(s.y, e.y, k), lerp(s.z, e.z, k * k))) + V((0, 0, .02 * bump(f, PLOP + 1, PLOP + 6))); o.rotation_euler = (1.2 * k, 0, 0)
        if i == 4 and JUMP <= f <= JUMP + 11: u = (f - JUMP) / 11; o.location.z += .50 * 4 * u * (1 - u); o.location.x += .02 * math.sin(math.pi * u); o.rotation_euler = (u * 5, .4 * math.sin(u * 3), i)
        if i == 4 and f > JUMP + 11: o.location.z -= .05 * math.exp(-(f - JUMP - 11) / 5) * math.cos((f - JUMP - 11) * .7)
        if i == 1:                                                                        # second ball drifts to the middle and is lifted to be admired
            u = ss((f - 88) / 18); o.location.x = PX + lerp(x, 0, u); o.location.y = PY + lerp(y, -.02, u)
            if f >= 114:
                o.location = V((PX, PY - .02, max(o.location.z, inlad.z))) if f < 122 else inlad.copy()
                if f >= FRY - 2: o.location.z = max(inlad.z, FZ + 0.005 + j); o.location.x += 0
                o.rotation_euler = (0, 0.35 * math.sin((f - 125) * 0.10) if 122 < f < FRY else 0, 0)
    PLT.location = pc; PLT.rotation_euler = (0.10 * bump(f, PLOP + 1, PLOP + 12), 0, 0)
    # cook
    CK.at(CK1[0] + key(f, ((39, 0.), (47, 0.), (57, -.09), (97, -.09), (108, 0.), (117, 0.), (124, -.03), (134, .045), (153, .045), (164, 0.)))[0], CK1[1], key(f, ((39, 4), (62, 14), (PLOP, 26), (102, 6), (132, 12), (FRY, 4)))[0]); hR = V((PX - .28, .20, .90))
    ex = "smile" if f < 60 else "grin" if f < JUMP else "laugh" if f < JUMP + 18 else "smile" if f < 134 else "smug" if f < FRY - 6 else "smile" if f < HOT - 1 else "laugh"
    hipR = wp(CK, (-.19, -.03, .66)); hR = mix(hipR, wp(CK, (-.30, -.20, 1.02)), ss((f - 128) / 8) - ss((f - 158) / 8)); hR.z += 0.02 * math.sin(f * .5) * (128 < f < 165)
    CK.pose(f, ex, armL=h, armR=hR, look=1 if 64 < f < 98 else 0, head_yaw=key(f, ((39, .0), (62, .25), (98, .25), (108, 0), (F1, 0)))[0], head_nod=key(f, ((39, .16), (47, .16), (60, 0), (102, .0), (110, .16), (118, .14), (132, -.02), (FRY - 6, -.02), (FRY + 2, .12), (HOT, .02)))[0], head_tilt=0.07 * math.sin(f * .12), lean=0.05 + 0.10 * (1 if dip else 0) * 0 + key(f, ((62, 0), (80, .10), (96, .10), (104, 0), (124, 0), (134, .14), (154, .14), (164, 0)))[0])
    grip(CK, f, "L", h)
    # sailor with the plate
    SL.at(*SA1, -38); hl, hr = pc + V((.135, .08, .012)), pc + V((-.02, .145, .012)); hl, hr = pc + V((.13, -.04, .014)), pc + V((.03, .14, .014))
    sag = ss((f - PLOP) / 4) * (1 - ss((f - 118) / 10)); ex = "smile" if f < 60 else "laugh" if f < PLOP + 1 else "shock" if f < JUMP + 5 else "pained" if f < JUMP + 17 else "worried" if f < HOT else "nervous"
    SL.pose(f, ex, armL=hl, armR=hr, look=-1 if f < PLOP or f > 122 else 0, lean=0.05 + 0.10 * sag, bob=-0.055 * sag - .085 * duck, squash=1 - .06 * duck, head_nod=0.02 + .22 * duck + 0.16 * ss((f - PLOP) / 5) - 0.14 * ss((f - 112) / 8), head_yaw=key(f, ((39, -.10), (PLOP, -.10), (PLOP + 5, .10), (116, .10), (124, -.05)))[0], head_tilt=0.05 * math.sin(f * .3) * (f < PLOP))
    grip(SL, f, "L", hl); grip(SL, f, "R", hr)

# ================================================================ shot 3: crispy outside, raw inside
CK3 = (TX, 0.20)
def shot_cut(f):
    c = V((TX - .02, -.11, BZ + R3 * .8)); raps = (CRISP - 11, CRISP - 1, CRISP + 7); knock = sum(bump(f, r, r + 4) for r in raps)
    whole = f < SLICE + 1; show(BIG, whole); show(HB, not whole); show(HF, not whole); BIG.location = c + V((0, 0, 0)); BIG.scale = (1 + .02 * knock, 1 + .02 * knock, 1 - .03 * knock)
    # knife: raps with the back of the blade's handle end, then slices
    up = 0.0
    for r in raps: up = max(up, bump(f, r - 7, r + 1) if f < r else 0)
    top = c.z + R3 * .80
    if f < CRISP + 12: p = V((c.x + .215, c.y, top + .030 + .11 * up)); tilt = -0.10 + 0.30 * up; hand = p + Matrix.Rotation(tilt, 3, "Y") @ V((0, 0, 0)); KN.location = p; rot = Matrix.Rotation(tilt, 3, "Y") @ Matrix.Rotation(math.pi, 3, "Z")
    else:
        z = key(f, ((CRISP + 12, top + .03), (SLICE - 7, top + .17), (SLICE - 4, top + .17)))[0] if f < SLICE - 4 else lerp(top + .17, BZ + .036, min(1, (f - SLICE + 4) / 5) ** 1.4)
        KN.location = V((c.x + .215, c.y, z)); rot = Matrix.Rotation(math.pi, 3, "Z")
    if f > SLICE + 3:                                                                       # knife is put down on the right of the table
        u = ss((f - SLICE - 3) / 9); KN.location = mix(V((c.x + .215, c.y, BZ + .036)), V((TX + .29, -.08, BZ + .021)), u, .06); rot = Matrix.Rotation(math.pi + 1.1 * u, 3, "Z") @ Matrix.Rotation(math.pi / 2 * u, 3, "X")
    rotm(KN, rot); kh = KN.location + rot @ V((-.07, 0, 0.0))
    # crumbs jump at every rap and stay on the board
    for i, o in enumerate(CRU):
        t0 = raps[i % 3]; n = f - t0
        if n < 0: o.location.z = -9; continue
        a = i * 2.4; r = .20 + .022 * (i % 4); L_ = 9 + i % 4; u = min(1, n / L_); sx = .06 * math.cos(a) + .04; e = V((c.x + r * math.cos(a) * .98, c.y - .02 + (r - .035) * math.sin(a) * .62, BZ + .007)); s = V((c.x + sx, c.y + .02 * math.sin(a), top)); o.location = s.lerp(e, u) + V((0, 0, .13 * 4 * u * (1 - u))); o.rotation_euler = (n * .5 * (u < 1), n * .7 * (u < 1), a)
        if abs(e.x - TX) > .215: o.location.z -= .028 * u
    for i, r in enumerate(raps): pop(i, V((c.x + .10 * (1 - i), c.y - .06, top + .10)), f, r, .055, 10); pop(i + 3, V((c.x - .14 + .16 * i, c.y - .08, top + .02)), f, r + 1, .035, 8)
    # front half topples toward us, cut side up; back half is lifted and shown
    n = f - SLICE - 1; a = min(1.0, max(0, n) / 8) ** 1.8
    th = -math.pi / 2 * a + (0.10 * bump(f, SLICE + 9, SLICE + 15)); m = Matrix.Rotation(-th, 3, "X"); fc = c + V((-.0, -.002, 0)); slide = V((-.07 * a, -.03 * a, 0)); rotm(HF, m @ Matrix.Rotation(math.pi, 3, "Z")); HF.location = V((fc.x, fc.y, 0)) + slide + V((0, -.045 * a, lerp(c.z, BZ + R3 * 0.985, a) - R3 * 0.0)); HF.scale = (1, 1, 1)
    lift = ss((f - SLICE - 1) / 10); hp = V((TX + .05, -.175, .945)); sway = V((.012 * math.sin(f * .11), 0, .008 * math.sin(f * .17))) * lift; HB.location = mix(c + V((0, .002, 0)), hp, lift) + sway
    tl = key(f, ((SLICE + 1, 0., 0.), (MID + 3, -.10, .12), (RAWF, -.16, -.06), (GREASE, -.06, .05), (304, -.10, -.03)))
    hm = Matrix.Rotation(tl[1], 3, "Z") @ Matrix.Rotation(tl[0], 3, "X"); rotm(HB, hm)
    hb = lambda x, y, z: HB.location + hm @ V((x, y, z))
    # goo and grease
    for i, (x, t0, L_, w) in enumerate(((.018, RAWF - 4, .150, .026), (-.045, RAWF + 6, .100, .019))):
        g = ss((f - t0) / 26); o = GOO[i]; o.location = hb(x, -.014, -.035 - .010 * i); s = .001 + w * min(1, g * 3); o.scale = (s, s * .8, max(.001, (.02 + L_ * g) / 2)); o.rotation_euler = (0.0, .05 * math.sin(f * .2), 0)
    for i, o in enumerate(GRS):
        t0 = GREASE - 4 + i * 5; n = f - t0; s = hb((.075, -.03, .035, -.08, .09)[i], -.012, -.115 - .004 * (i % 2)); g = min(1, max(0, n) / 5)
        if n < 0: o.location.z = -9; continue
        z = s.z - .0045 * max(0, n - 5) ** 2; o.scale = (g, g, g); o.location = (s.x, s.y, z)
        if z < BZ + .01: o.location.z = BZ + .004; o.scale = (1.5, 1.5, .15)
    # cook
    CK.at(CK3[0], CK3[1], key(f, ((CUT, 0), (MID, 0)))[0])
    hold = c + V((-R3 - .012, .02, -.01)); side = lambda sx: hb(sx * (R3 + .012), .045, -.02); rel = f > SLICE + 1
    aR = hold if not rel else side(-1); q = ss((f - SLICE - 12) / 8); aL = kh if f < SLICE + 12 else mix(kh, side(1), q, .04)
    ex = "smile" if f < CRISP - 12 else "grin" if f < CRISP + 12 else "smug" if f < SLICE - 6 else "angry" if f < SLICE + 3 else "confused" if f < RAWF - 4 else "nervous" if f < GREASE - 6 else "pained"
    away = ss((f - GREASE + 6) / 7)
    CK.pose(f, ex, armL=aL, armR=aR, head_nod=key(f, ((CUT, .10), (CRISP + 10, .10), (SLICE - 7, -.02), (SLICE, .18), (MID + 2, .06), (RAWF, .12), (GREASE, -.12)))[0], head_yaw=key(f, ((CUT, 0), (MID, .0), (RAWF, .10), (GREASE - 4, .10), (GREASE + 4, -.22)))[0], look=1 if RAWF - 4 < f < GREASE - 6 else 0, lean=key(f, ((CUT, .06), (SLICE - 6, .02), (SLICE, .14), (MID + 4, .10), (GREASE - 4, .10), (GREASE + 4, -.02)))[0], head_tilt=.06 * math.sin(f * .13) + .10 * away, bob=.01 * math.sin(f * 1.6) * away)
    grip(CK, f, "L", aL); grip(CK, f, "R", aR)
    SL.at(TX - .52, 1.06, 18); SL.pose(f, "smile" if f < CRISP + 4 else "grin" if f < SLICE else "confused" if f < RAWF - 2 else "worried", head_tilt=.05 * math.sin(f * .1), lean=.05)
    S2.at(TX + .53, 1.06, -18); S2.pose(f, "smile" if f < MID + 2 else "shock" if f < GREASE + 6 else "worried", look=-1, lean=.05)

# ================================================================ shot 4: like swallowing a rock
M4 = (-.29, -1.02); N4 = (.32, -.86)
def eater(f, a, whole, bit, x, y, yaw, t, gulp, sx):
    """hold the ball at the chest, bite at frame t, chew until gulp; returns pose data"""
    a.at(x, y, yaw); chest, mouth = V((.0, -.265, .80)), V((.02, -.345, 1.035)); k = ss((f - t + 8) / 7) - ss((f - t - 5) / 9); c = wp(a, tuple(chest.lerp(mouth, k))); return c
def shot_eat(f):
    # --- the main eater
    c = eater(f, SL, B1, B1B, *M4, 16, BITE, GULP, 1); drop_ = ss((f - ROCK) / 6); chew = (BITE + 4 < f < GULP - 3); cw = math.sin((f - BITE) * .75) * chew; down = f >= BITE
    after = ss((f - GULP + 2) / 8)
    c = c.lerp(wp(SL, (-.20, -.215, .66)), after); c.z -= .13 * drop_; c += V((.035 * math.sin((f - ROCK) * .2) * drop_, 0, 0))
    show(B1, not down); show(B1B, down); o = B1B if down else B1; o.location = c; tq = ss((f - BITE - 3) / 10); o.rotation_euler = (-.55 * (1 - tq) if down else 0, 0, SL.yaw + (.2 * tq if down else 0))
    # lump: slides down the belly, lands
    u = max(0, min(1, (f - GULP - 4) / (ROCK - GULP - 4))); L_ = u if u < .75 else .75 + (u - .75) ** 1.0; lz = lerp(.135, -.075, u ** 1.25) + .006 * math.sin(f * .8) * (0 < u < 1); land = bump(f, ROCK, ROCK + 5); s = ss((f - GULP - 1) / 5)
    LUM.location = (0.0, -.088 - .020 * u, lz - .02 * land); LUM.scale = (s * (1 + .25 * land + .10 * u), s, s * (1 - .20 * land)); LUM.hide_render = s < .02
    for q in LUM.children: q.hide_render = s < .02
    g = bump(f, GULP - 2, GULP + 7); sag = eo((f - ROCK) / 5, 3) if f >= ROCK else 0; reb = .035 * bump(f, ROCK + 4, ROCK + 11)
    ex = "smile" if f < BITE - 5 else "laugh" if f < BITE else "grin" if f < BITE + 7 else "skeptical" if f < GULP - 8 else "worried" if f < GULP - 1 else "pained" if f < GULP + 7 else "shock" if f < ROCK + 5 else "pained"
    if f > ROCK + 5: ex = "pained"
    hold = 1 - after; hL = (c + V((.118, .02, -.02))).lerp(wp(SL, (.17, -.20, .80 + lz * .6 - .10 * u)), after); hL.z -= .15 * sag * after; hR = c + V((-.112, .035, -.02))
    st = ((.085 + .05 * sag, 0, 0), (-.085 - .05 * sag, 0, 0))
    SL.pose(f, ex, armL=hL, armR=hR, legs=st, look=0, lean=.05 + .16 * sag - .06 * after * (1 - sag), bob=-.135 * sag + reb + .02 * g, squash=1 + .05 * g - .10 * bump(f, ROCK, ROCK + 6), head_nod=key(f, ((ATE, .06), (BITE - 5, -.06), (BITE, .12), (BITE + 6, .0), (GULP - 4, .02), (GULP, -.18), (GULP + 8, .08), (ROCK - 2, .16), (ROCK + 3, .20), (ATE + 95, .26)))[0], head_yaw=.04 * cw, head_tilt=.05 * cw + .10 * sag * math.sin((f - ROCK) * .25), nb=f > GULP - 4)
    SL.ch.head.scale = (1 + .07 * chew * (.6 + .4 * cw), 1, 1 - .05 * chew * (.5 + .5 * cw) + .08 * g * .7)
    grip(SL, f, "R", hR); grip(SL, f, "L", hL, .05)
    for i in range(6): a = math.tau * i / 6 + .3; e = eo((f - ROCK) / 9, 2); pop(i, wp(SL, (math.cos(a) * (.16 + .13 * e), -.22, .60 + math.sin(a) * (.10 + .10 * e))), f, ROCK, .055, 11)
    # --- his mate: bites a little later, then stares
    t = BITE + 9; c = eater(f, S2, B2, B2B, *N4, -14, t, 999, -1); dn = f >= t; q = ss((f - ROCK - 3) / 7); c = c.lerp(wp(S2, (.06, -.34, .86)), q); show(B2, not dn); show(B2B, dn); o = B2B if dn else B2; o.location = c; tq = ss((f - t - 3) / 9); o.rotation_euler = (-.5 * (1 - tq) if dn else 0, 0, S2.yaw)
    chew = t + 4 < f < ROCK - 1; cw = math.sin((f - t) * .62) * chew; ex = "smile" if f < t - 5 else "laugh" if f < t else "grin" if f < t + 10 else "skeptical" if f < GULP + 12 else "worried" if f < ROCK + 1 else "shock"; hop = .05 * bump(f, ROCK + 1, ROCK + 8)
    S2.pose(f, ex, armL=c + V((.115, .03, -.02)), armR=c + V((-.115, .02, -.02)), look=-1 if f > GULP else 0, head_yaw=-.30 * ss((f - GULP - 2) / 8), head_nod=.04 + .02 * cw, head_tilt=.05 * cw, lean=.04 - .08 * q, bob=.0 + hop * .3)
    S2.ch.head.scale = (1 + .07 * chew * (.6 + .4 * cw), 1, 1 - .05 * chew * (.5 + .5 * cw)); grip(S2, f, "L", c + V((.115, .03, -.02))); grip(S2, f, "R", c + V((-.115, .02, -.02)))
    # cook in the back, hoping for praise
    CK.at(-.02, .30, 0); r = ss((f - ATE - 4) / 8) - ss((f - ROCK - 2) / 5); CK.pose(f, "smile" if f < BITE + 4 else "grin" if f < GULP + 8 else "confused" if f < ROCK + 1 else "worried", armL=mix(wp(CK, REST["L"]), wp(CK, (.07, -.27, .86)), r), armR=mix(wp(CK, REST["R"]), wp(CK, (-.03, -.28, .86)), r), head_tilt=.08 * math.sin(f * .12), bob=.01 * math.sin(f * .3))
    boil(f, 0)

# ================================================================ part B, shot 5: Hanson has had enough
HP = (TX, .20); BC = V((TX - .02, -.11, BZ + RH * .8)); BXP = V((TX + .295, -.035, TZ))
def hopz(f, k, s): return k * abs(math.sin((f - SLAM) * .42 + s * .0)) * math.exp(-(f - SLAM) / 5.0) if f >= SLAM else 0.0
def crowd(f, mood):
    """red sailor nurses his belly, the cook stands by"""
    SL.at(TX - .52, 1.06, 18); g = .5 + .5 * math.sin(f * .12)
    if mood == 0: SL.at(TX - .46, 1.10, 18)
    if mood == 0: SL.pose(f, "pained" if f < SLAM else "shock", armL=wp(SL, (.05, -.16, .70 + .01 * g)), armR=wp(SL, (-.05, -.16, .73 - .01 * g)), lean=.16 * (f < SLAM) + .02, bob=-.04 + .05 * bump(f, SLAM, SLAM + 8), head_nod=.12 * (f < SLAM), head_tilt=.07 * math.sin(f * .09), look=1 if f > SLAM else 0)
    CK.at(TX + .56, 1.10, -18)
    if mood == 0: h = wp(CK, (.17, -.10, .68)); CK.pose(f, "smile" if f < 440 else "confused" if f < SLAM else "shock", armL=h, armR=wp(CK, (-.17, -.10, .68)), look=-1, head_tilt=.05 * math.sin(f * .1), bob=.05 * bump(f, SLAM, SLAM + 8), lean=.03)
    if mood == 1:
        SL.at(TX - 1.01, .84, 42); CK.at(TX - .20, 1.34, 28)
        for a, s, t in ((SL, 1, PUNCH + 1), (CK, -1, PUNCH + 2)): a.pose(f, ("skeptical" if a is SL else "confused") if f < t else "shock" if f < OUT + 6 else "laugh" if a is SL else "smile", look=s, head_yaw=.10 * s, lean=.10, head_nod=.06, bob=.04 * bump(f, t, t + 7), head_tilt=.03 * math.sin(f * .1 + s))
    if mood == 2:
        SL.at(TX - .50, 1.46, 14); CK.at(TX + .51, 1.46, -14)
        for a, s, x in ((SL, 1, 0), (CK, -1, 1)): u = .5 + .5 * math.sin(f * .35 + x); a.pose(f, "grin" if a is SL else "laugh", look=s if a is CK else 0, armL=wp(a, (.27, -.12, 1.00 + .06 * u)), armR=wp(a, (-.27, -.12, 1.00 + .06 * u)), bob=.025 * u, head_tilt=.05 * math.sin(f * .17 + x))
def rest_box(f):
    BOX.location = BXP + V((0, 0, hopz(f, .075, 1))); BOX.rotation_euler = (0, .16 * math.sin((f - SLAM) * .9) * math.exp(-(f - SLAM) / 6) if f >= SLAM else 0, 0); BLID.rotation_euler = BOX.rotation_euler; BLID.location = BOX.location + BOX.rotation_euler.to_matrix() @ V((0, 0, PBH - .030))
def table_hop(f):
    for i, e in enumerate(TPROP): e.location.z = TZ + hopz(f, .05 + .012 * i, i)
def shot_enough(f):
    HG.at(*HP, 0); up = key(f, ((B0, 1.), (486, 1.), (493, 0.)))[0]; show(HBALL, True); show(HOL, False)
    p = V((TX - .225, -.10, .915)) + V((.012 * math.sin(f * .10), 0, .014 * math.sin(f * .13))); turn = key(f, ((B0, 0), (415, .0), (430, 1.0), (446, .5), (462, 1.5), (F1, 1.5)))[0]
    HBALL.location = mix(BC, p, up) + V((0, 0, hopz(f, .11, 0))); HBALL.rotation_euler = (0, .10 * up * math.sin(f * .1), turn * up)
    sqz = ss((f - 430) / 5) - ss((f - 468) / 5); HBALL.scale = (1 - .13 * sqz * (.85 + .15 * math.sin(f * .7)), 1, 1 + .07 * sqz)                                    # he squeezes it: grease runs out
    for i, o in enumerate(GRS):
        n = f - 436 - i * 7; g = min(1, max(0, n) / 5); q = HBALL.location + V(((-.05, .04, -.01, .06, -.07)[i], -.05, -RH * .80 - .012)); z = q.z - .0045 * max(0, n - 5) ** 2; o.rotation_euler = (0, 0, 0)
        if n < 0: o.location.z = -9; continue
        o.location = (q.x, q.y, z); o.scale = (1.1 * g,) * 3
        if z < TZ + .02: o.location = (p.x + (-.05, .04, -.01, .06, -.07)[i], -.15, (BZ if p.x + (-.05, .04, -.01, .06, -.07)[i] > TX - .22 else TZ) + .004); o.scale = (1.5, 1.5, .15)
    wind = ss((f - 490) / 6); sl = min(1, max(0, (f - 496) / 4)) ** 2; sr = lambda sx: V((TX + sx * .26, -.07, TZ + .028))
    raised = lambda sx: wp(HG, (sx * .30, -.10, 1.10)); hb = HBALL.location + V((-RH * .35, .02, -RH * .74 - .012)) * 1.0
    hipL = wp(HG, (.19, -.02, .66)); aR = HBALL.location + V((-RH - .012, .0, -.01)); aL0 = mix(hipL, HBALL.location + V(((RH + .012) * (1 - .10 * (430 < f < 472)), 0, -.01)), ss((f - 420) / 9) - ss((f - 470) / 9))
    if f > 486: aL0 = hipL
    fist = lambda s0, sx: mix(mix(s0, raised(sx), wind), sr(sx), sl); aR2 = fist(aR, -1); aL2 = fist(aL0, 1); re = ss((f - 508) / 8); aL2 = mix(aL2, BXP + V((-.09, .02, .10)), re, .03)
    ex = "skeptical" if f < 430 else "pained" if 434 <= f < 452 else "skeptical" if f < 474 else "bored" if f < 488 else "angry" if f < 503 else "smile"
    shake = .02 * math.sin(f * 2.2) * wind * (1 - sl)
    HG.pose(f, ex, armL=aL2, armR=aR2, look=(-1 if f < 474 else 0 if f < 503 else 1), head_yaw=key(f, ((B0, -.22), (440, -.28), (468, -.22), (476, .0), (503, .0), (508, .42)))[0], head_nod=key(f, ((B0, .02), (488, .02), (496, -.10), (SLAM, .20), (506, .10)))[0], head_tilt=key(f, ((B0, -.05), (430, .06), (440, .14), (452, .10), (462, .06), (476, -.03), (496, 0)))[0], lean=key(f, ((B0, .02), (490, .02), (496, -.06), (SLAM, .17), (508, .10)))[0], bob=.03 * wind * (1 - sl) - .03 * sl * math.exp(-max(0, f - SLAM) / 8) + shake * .3)
    if f < 488: grip(HG, f, "R", aR)
    if sl == 1: grip(HG, f, "R", aR2); grip(HG, f, "L", aL2, .05)
    table_hop(f); rest_box(f); show(PLUG, False); crowd(f, 0)
    for i in range(2): pop(5 + i, BXP + V((-.03 + .085 * i, -.08, PBH + .02 - .07 * i)), f, 506 + 3 * i, .055 - .01 * i, 11)               # glint on the tin
    for i in range(4): pop(i, V((TX + (-.36, .36, -.24, .22)[i], TY - .10, TZ + (.12, .12, .24, .26)[i])), f, SLAM, .06, 11)

# ================================================================ shot 6: the lid, the punch, the plug
def shot_punch(f):
    HG.at(*HP, 11); HBALL.scale = (1, 1, 1); hit = f >= PUNCH; show(HBALL, not hit); show(HOL, hit); show(PLUG, f >= PUNCH + 4); table_hop(9999); TOP = BC.z + RH * .8
    rest_b = BXP; up_b = V((TX + .16, -.10, .80)); bu = ss((f - GRAB) / 8) - ss((f - 566) / 11); tb_ = key(f, ((GRAB, 0.), (GRAB + 8, .16), (560, .10), (574, 0.)))[0]; BOX.location = mix(rest_b, up_b, bu); BOX.rotation_euler = (0, tb_, 0); bm_ = BOX.rotation_euler.to_matrix()
    on = BOX.location + bm_ @ V((0, 0, PBH - .030))
    # lid path
    off = V((TX - .15, -.10, .95)); high = V((BC.x, BC.y - .03, .925)); hov = V((BC.x, BC.y, TOP + .16)); ins = V((BC.x, BC.y, BZ + .070)); upz = V((TX - .16, -.10, .97))
    if f < LID: l = on; rl = V((0, tb_, 0))
    elif f < PUNCH - 5: k = key(f, ((LID, 0.), (LID + 9, 1.)), lambda u: eo(u, 3))[0]; l = mix(on, off, k) + V((0, 0, .006 * math.sin(f * .2))); l = mix(l, high, ss((f - 562) / 14)); l = mix(l, high + V((0, 0, .06)), ss((f - 581) / 4)); rl = V((-.5 * k * (1 - ss((f - 560) / 14)), lerp(tb_, -.25, k) * (1 - ss((f - 560) / 14)), 0))
    elif f < OUT:
        q = f - PUNCH; a = high + V((0, 0, .06)); s = V((BC.x, BC.y, BZ + .185))
        l = a.lerp(s, min(1, (f - PUNCH + 5) / 5) ** 1.8) if q <= 0 else s.lerp(ins, ss(q / 11)); rl = V((0, 0, .35 * math.sin(q * .55) * (q > 0)))
    else: k = ss((f - OUT) / 9); l = mix(ins, upz, k); wag = ss((f - OUT - 6) / 6); rl = V((.42 * wag + .05 * math.sin(f * .25) * wag, .16 * wag, 0))
    BLID.location = l; rotm(BLID, Matrix.Rotation(rl.y, 3, "Y") @ Matrix.Rotation(rl.x, 3, "X") @ Matrix.Rotation(rl.z, 3, "Z")); lm = BLID.rotation_euler.to_matrix(); hl = l + lm @ V((-.005, .012, .070 + .024))
    if f < PUNCH - 5: hl = l + lm @ V((-(PBR * 1.1 + .022), .0, .028)) if f < 562 else mix(l + lm @ V((-(PBR * 1.1 + .022), 0, .028)), l + V((-.005, .012, .094)), ss((f - 562) / 10))
    # ball: squashes flat, the ring stays behind
    sq = 1 - .10 * bump(f, PUNCH, PUNCH + 8) if hit else 1; HBALL.location = BC; HBALL.rotation_euler = (0, 0, 0); pk = ss((f - OUT) / 5) - ss((f - OUT - 5) / 5); hz = lerp(1.25, 1.0, min(1, max(0, (f - PUNCH) / 6))); HOL.scale = (1, 1, hz * sq + .05 * pk); HOL.location = V((BC.x, BC.y, BZ + RH * .52 * HOL.scale.z + .012 * pk))
    # arms
    hbx = BOX.location + bm_ @ V((PBR + .022, 0, .085)); reach0 = ss((f - GRAB0 + 6) / 8); aL = hbx; aR = V((TX - .26, -.07, TZ + .028))
    if f < LID + 1: aR = mix(aR, on + bm_ @ V((-(PBR * 1.1 + .022), 0, .028)), ss((f - GRAB - 1) / 10), .03)
    else: aR = hl
    if f < GRAB: aL = mix(BXP + V((PBR + .05, .02, .13)), hbx, ss((f - GRAB0) / 3))
    if f > 577:                                                                             # second hand comes on top for the push, then holds the ball's rim
        both = BLID.location + V((.045, .012, .100)); rim = V((BC.x + RH + .010, BC.y + .01, BZ + .085)); aL = mix(hbx, wp(HG, (.30, -.10, 1.06)), ss((f - 577) / 7)); aL = mix(aL, both, ss((f - PUNCH + 4) / 5)); aL = mix(aL, rim, ss((f - PUNCH - 11) / 6), .03)
    ex = "smile" if f < LID else "grin" if f < LID + 14 else "smug" if f < 574 else "angry" if f < PUNCH + 4 else "pained" if f < OUT + 2 else "shock" if f < OUT + 9 else "grin"
    w = ss((f - PUNCH + 5) / 5) * (1 - ss((f - OUT) / 8)); jig = .012 * math.sin((f - PUNCH) * 1.1) * (PUNCH + 2 < f < OUT)
    HG.pose(f, ex, armL=aL, armR=aR, look=1 if f < 530 else 0, head_yaw=key(f, ((GRAB0, .28), (524, .24), (538, .0), (560, .02), (OUT, 0.), (OUT + 8, -.10)))[0], head_nod=key(f, ((GRAB0, .10), (530, .10), (540, -.02), (562, .0), (580, .08), (PUNCH - 5, -.06), (PUNCH, .10), (OUT, .10), (OUT + 9, -.02)))[0], lean=.04 + .17 * w, bob=-.035 * w + jig + .03 * ss((f - 576) / 8) * (1 - ss((f - PUNCH + 5) / 5)), head_tilt=.04 * math.sin(f * .12))
    grip(HG, f, "L", aL, .03); grip(HG, f, "R", aR, .03); crowd(f, 1)
    for i in range(3): pop(i, on + V(((-.12, .13, .15)[i], -.05, (.05, .02, -.09)[i])), f, LID, .05, 10)
    for i in range(3, 7): pop(i, V((BC.x + (-.25, .27, -.17, .20)[i - 3], BC.y - .06, TOP + (.0, .05, .10, -.10)[i - 3])), f, PUNCH, .06, 11)
    for i, o in enumerate(CRU[:8]):
        n = f - PUNCH - i % 2; a = i * .8 + .3; r = .22 + .03 * (i % 3); e = V((BC.x + r * math.cos(a), BC.y + .7 * r * math.sin(a) * .8, (BZ if abs(r * math.cos(a) - .02) < .215 else TZ) + .007)); u = min(1, n / 10)
        if n < 0: o.location.z = -9
        else: o.location = V((BC.x + .05 * math.cos(a), BC.y + .05 * math.sin(a), TOP)).lerp(e, u) + V((0, 0, .5 * u * (1 - u))); o.rotation_euler = (n * .5 * (u < 1), 0, a)
    KN.location.z = -9

# ================================================================ shot 7: the first hole
def shot_proud(f):
    HG.at(*HP, 0); show(HBALL, False); show(HOL, True); show(PLUG, True); rest_box(0); BLID.rotation_euler = (0, 0, 0); table_hop(9999)
    ku = ss((f - PROUD + 7) / 9); low = ss((f - 668) / 9)
    ex = "smile" if f < 668 else "grin"; hn = key(f, ((PROUD, .04), (668, .0), (678, -.05)))[0]; ht = key(f, ((PROUD, .02), (650, -.05), (668, .05), (680, .0)))[0]
    # lid with the plug, held up beside the head
    lp = V((TX - .275, -.03, .96)) + V((0, 0, .015 * math.sin(f * .2))); BLID.location = lp; rotm(BLID, Matrix.Rotation(.12 + .10 * math.sin(f * .16), 3, "Y") @ Matrix.Rotation(.30, 3, "X")); hl = lp + BLID.rotation_euler.to_matrix() @ V((0, .012, .094))
    HG.pose(f, ex, armL=V((TX + .2, 0, .9)), armR=hl, head_nod=hn, head_tilt=ht, nb=True, lean=.03); bpy.context.view_layer.update()
    eye = HG.ch.head.matrix_world @ V((.068, -.215, .0)); cams(f, SHOTS); cp = cam.location.copy(); d = (cp - eye).normalized(); c0 = eye + d * .125; c1 = V((TX + .165, -.11, .885)); c = mix(mix(V((TX + .12, TY, .80)), c0, ku), c1, low); ax = d.lerp(V((-.12, -.9, .42)), low).normalized()
    HOL.scale = (1, 1, 1); HOL.location = c; HOL.rotation_euler = ax.to_track_quat("Z", "Y").to_euler(); hr = c + V((RH * .74, .035, -RH * .74 - .004)) if False else c + V((RH + .010, .03, -.03))
    HG.pose(f, ex, armL=hr, armR=hl, head_nod=hn, head_tilt=ht, nb=True, lean=.03); grip(HG, f, "L", hr); grip(HG, f, "R", hl); crowd(f, 2)
    BOX.location = BXP; BOX.rotation_euler = (0, 0, 0); KN.location.z = -9

# ================================================================ story
KICKS += [(PLOP + 1, .30), (HOT, .20), (SLICE, .30), (ROCK, .9), (SLAM, 1.0), (PUNCH, .9)]
SHOTS = [(F0, 0, 124, (.02, -3.62, 1.72), (-.47, 0, .86), 50, (-.36, -2.86, 1.56), (-.49, 0, .85), 50, -.6, 3.2, V((-.5, .1, 1.0)), .15),
         (102, 38, CUT, (-.82, -2.78, 2.02), (-.49, 0, .80), 50, (-.36, -2.36, 1.94), (-.48, 0, .80), 50, .5, 3.0, V((-.6, .1, 1.0)), .1),
         (CUT, 0, ATE, (TX + .16, -2.22, 1.52), (TX, 0, .83), 50, (TX - .04, -1.95, 1.38), (TX + .01, 0, .84), 50, .6, 2.8, V((TX, -.10, .95)), .25),
         (ATE, 0, B0, (.30, -3.70, 1.36), (.0, -.9, .80), 50, (-.16, -3.42, 1.22), (-.02, -.9, .76), 50, -.7, 3.0, V((0, -1.05, 1.0)), .25),
         (B0, 0, GRAB0, (TX - .42, -3.50, 1.62), (TX - .02, 0, .80), 50, (TX + .02, -1.86, 1.30), (TX, 0, .87), 50, .6, 3.0, V((TX, .15, 1.0)), .1),
         (GRAB0, 0, PROUD, (TX + 1.27, -1.36, 1.36), (TX + .06, .09, .84), 50, (TX + .95, -1.58, 1.30), (TX + .02, .07, .85), 50, -.6, 3.0, V((TX, .05, .95)), .25),
         (PROUD, 0, 664, (TX - .22, -2.00, 1.26), (TX, 0, .95), 50, (TX + .03, -1.57, 1.18), (TX + .01, 0, 1.00), 50, .5, 3.0, V((TX, .0, 1.10)), .15),
         (662, 16, F1, (TX + .06, -1.72, 1.20), (TX, 0, .94), 50, (TX + .02, -1.64, 1.18), (TX, 0, .95), 50, .3, 3.0, V((TX, .0, 1.05)), .1)]
SHAPES = [q for g in SETS.values() for q in g]
def anim(f):
    s = 1 if f < CUT else 3 if f < ATE else 4 if f < B0 else 5 if f < GRAB0 else 6 if f < PROUD else 7
    for o in SHAPES: show(o, False)
    for k, g in SETS.items():
        if k == min(s, 5): [show(o, True) for o in g]
    for o in GRS: o.location.z = -9
    if s >= 6: [show(o, True) for o in CRU]; [setattr(o.location, "z", -9) for o in CRU]
    for o in STARS + PUFF + STEAM: o.scale = (0,) * 3
    for o in SPL: o.location.z = -9
    for a, w in ((CK, (1, 3, 4, 5, 6, 7)), (SL, (1, 3, 4, 5, 6, 7)), (S2, (3, 4)), (HG, (5, 6, 7))):
        show(a.ch.root, s in w); a.ch.head.scale = (1, 1, 1)
    if s < 5: BOX.location = V((TX + .50, TY + .18, TZ)); BOX.rotation_euler = BLID.rotation_euler = (0, 0, 0); BLID.location = BOX.location + V((0, 0, PBH - .030)); table_hop(9999)
    show(BRD, True); roll = math.sin(f * .048)
    for r, amp, ph in SWING: j = (.05 * math.exp(-(f - SLAM) / 14) * math.sin((f - SLAM) * .5) if f >= SLAM else 0) + (.03 * math.exp(-(f - ROCK) / 14) * math.sin((f - ROCK) * .5) if f >= ROCK else 0); r.rotation_euler = (.35 * amp * math.sin(f * .061 + ph), 1.4 * amp * math.sin(f * .048 - .5 - ph * .4) + j, 0)
    SEAMAP.inputs["Location"].default_value = (.0006 * f, .20 + .045 * math.sin(f * .048 + .4), 0); SEAMAP.inputs["Rotation"].default_value = (0, 0, .05 * roll)
    if s != 1 and s != 4: boil(f, 0)
    {1: shot_pot, 3: shot_cut, 4: shot_eat, 5: shot_enough, 6: shot_punch, 7: shot_proud}[s](f)
    cams(f, [(*q[:9], q[9] + .55 * roll, *q[10:]) for q in SHOTS])
def drop_unseen():
    """static props that no camera position ever sees only cost line-drawing time"""
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); keep = set(); keepn = {q for g in (SHAPES + STARS + PUFF + SPL + BUB + TPROP + [BOX, BLID] + [r for r, _, _ in SWING] + [a.ch.root for a in (CK, SL, S2, HG)]) for q in (g, *g.children_recursive)}
    st = [o for o in bpy.data.objects if o.type == "MESH" and o not in keepn and any(c.name in ("world", "noline") for c in o.users_collection)]; pts = {o: [o.matrix_world @ V(b) for b in o.bound_box] for o in st}
    for f in range(F0, F1 + 1, 5):
        cams(f, SHOTS)
        for o in st:
            if o in keep: continue
            q = [wv(sc, cam, p) for p in pts[o]]
            if any(p.z <= 0 for p in q) or (max(p.x for p in q) > -.08 and min(p.x for p in q) < 1.08 and max(p.y for p in q) > -.08 and min(p.y for p in q) < 1.08): keep.add(o)
    gone = [o for o in st if o not in keep]; print("unseen props removed:", len(gone), sorted(o.name for o in gone)[:50], flush=True)
    for o in gone: bpy.data.objects.remove(o)
if not os.environ.get("CHECK"): drop_unseen()
if os.environ.get("POLY"): print("POLY", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), "objects", len(bpy.data.objects))
if __name__ == "__main__":
    if os.environ.get("CHECK"):
        for f in frames: anim(f)
    else: run(anim, soft={TAB, BRD})
