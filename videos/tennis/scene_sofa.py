# "Why are tennis balls yellow?" - the living room. Part A = the opening (yellow or white? then a ball flies out of the TV), part B = the ending (the couch gets the ball).
# The TV picture is real: the screen is an opening in the wall with a small tennis court behind it, so a ball can fly out of it in one clean arc.
import os; os.environ["BLIGHT"] = "interior"
from common import *; from common import _em, _hull, _cyl
import char3d as C
from char3d import FACES
from PIL import Image, ImageDraw

# ================================================================ timing (TIMING.md)
A0, A1 = 0, 115                     # part A (on screen 0-111)
A_HOP = 13                          # tosses the ball up and catches it ("tennis" 14, caught at 23, "balls" 22)
A_POKE = 31                         # granny pokes the ball ("yellow" 32)
A_GRABW, A_WHITE = 42, 52           # he picks the white ball up / holds it next to the yellow one ("white" 53)
A_TOSS = 75                         # white one goes over the shoulder ("Because" 75)
A_SW0, A_SW1 = 75, 90               # camera swings round the couch to the TV
A_CLICK = 86                        # remote, TV on ("your" 89)
A_HIT = 92                          # the TV player hits it at us
A_OUT = 95                          # out of the screen ("TV" 94)
A_BONK = 101                        # off his forehead; popcorn and cat go up
B0, B1 = 973, 1099                  # part B (on screen 977-1099)
B_H = (965, 980, 995, 1010)         # rally hits, alternately from +x (screen left) and -x
B_CLOSE = 1020                      # TV cuts to the close-up of the player
B_THUMB = 1026                      # thumb up ("players" 1027)
B_SERVE = 1047                      # he hits it out of the screen ("It" 1047)
B_CUT = 1052                        # cut to the couch ("changed" 1051)
B_LAND = 1068                       # ball lands on the couch ("couch" 1069)
B_GULP = 1078                       # the couch opens its mouth and has it
B_SMILE = 1085
DEG = math.radians; GRAV = .0105

# ================================================================ faces of this file
def _face(name, fn):
    for lk in (-1, 0, 1):
        for b in (0, 1):
            p = os.path.join(FACES, f"{name}_{b}_{lk + 1}.png")
            if not os.path.exists(p) or os.environ.get("REFACE"):
                im = Image.new("RGBA", (F.N, F.N), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), b, lk); q = f"{p}.{os.getpid()}.png"; im.resize((F.S, F.S), Image.LANCZOS).save(q); os.replace(q, p)
def _eyes(d, b, lk, dx, dy, r=.20, pr=.085, cross=0.0, by=-.40, tilt=0.0):
    for s in (-1, 1):
        x, y = s * .262 + .02 + .05 * lk, -.04
        if b: F.eye_closed(d, x, y)
        else:
            px, py = x + dx + .075 * lk - s * cross, y + dy; F.ell(d, x, y, r, r * 1.05, fill=F.WHITE, outline=F.INK, width=.045); F.ell(d, px, py, pr, pr * 1.12); F.ell(d, px - .028, py - .036, .028, .030, fill=F.WHITE)
        F.brow(d, x, by - (.05 if s > 0 else 0) * (tilt != 0), s, tilt * s, 0, .05)
def _cross(im, d, b, lk): _eyes(d, b, lk, 0, .085, cross=.095, by=-.41, tilt=.02); F.ell(d, .03 + .08 * lk, .36, .062, .055)
def _awe(im, d, b, lk): _eyes(d, b, lk, 0, -.055); F.open_mouth(im, .13 * lk + .03, .31, .11, .10)
def _down(im, d, b, lk): _eyes(d, b, lk, 0, .085); F.open_mouth(im, .13 * lk + .03, .32, .10, .08)
def _glad(im, d, b, lk): _eyes(d, b, lk, 0, .02, by=-.42); F.open_mouth(im, .11 * lk + .03, .27, .22, .19, teeth=.07)
def _dizzy(im, d, b, lk):
    for s in (-1, 1):
        x, y = s * .27 + .02, -.02; F.ell(d, x, y, .20, .21, fill=F.WHITE, outline=F.INK, width=.045)
        F.stroke(d, [(x + s * .0095 * t * math.cos(t * .62), y + .0095 * t * math.sin(t * .62)) for t in range(16)], .042, taper=.6); F.brow(d, x, -.36, s, .02, .0, .05)
    F.stroke(d, [(-.17, .40), (-.10, .35), (-.03, .41), (.05, .35), (.12, .41), (.19, .36)], F.MW, taper=.5)
for n_, g_ in (("tn_cross", _cross), ("tn_awe", _awe), ("tn_down", _down), ("tn_glad", _glad), ("tn_dizzy", _dizzy)): _face(n_, g_)

# ================================================================ painted textures
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png")
    if not os.path.exists(p) or os.environ.get("RETEX"):
        im = Image.new("RGB", (size[0] * 2, size[1] * 2)); fn(im, ImageDraw.Draw(im), 2); q = f"{p}.{os.getpid()}.png"; im.resize(size, Image.LANCZOS).save(q); os.replace(q, p)
    return p
def tx(n, size, fn, **k): return T.toon(n, "#ffffff", tex=tex(n, size, fn), **k)
def _paper(im, d, k):
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#ee7f6c")
    for i in range(4): d.rectangle((i * S / 4, 0, i * S / 4 + S / 8, S), fill="#f58f78")
    for i in range(4):
        for j in range(4):
            x, y, r = (i + .25) * S / 4, (j + .25 + .5 * (i % 2)) * S / 4, S * .017
            for a in range(4): t = math.tau * a / 4; d.ellipse((x + r * math.cos(t) - r * .8, y + r * math.sin(t) - r * .8, x + r * math.cos(t) + r * .8, y + r * math.sin(t) + r * .8), fill="#ffc3a8")
def _tvpaper(im, d, k):
    S = im.size[0]; d.rectangle((0, 0, S, S), fill="#4a56b0")
    for i in range(4):
        for j in range(4):
            x, y, r = (i + .5) * S / 4, (j + .5) * S / 4, S * .10; d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], outline="#5f6cc8", width=5 * k)
def _rug(im, d, k):
    W_, H_ = im.size
    for m, c in ((0, "#c8374a"), (.035, "#ffe9d0"), (.055, "#c8374a"), (.12, "#2f4f94"), (.15, "#e8505a")): q = m * W_; d.rectangle((q, q, W_ - q, H_ - q), fill=c)
    for i in range(6):
        for j in range(3):
            x, y, r = W_ * (.22 + .112 * i), H_ * (.27 + .23 * j), W_ * .040; d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=("#ffe9d0", "#2f4f94")[(i + j) % 2])
def _crowd(im, d, k):
    W_, H_ = im.size; r = random.Random(4); d.rectangle((0, 0, W_, H_), fill="#31477c"); n = 6
    for j in range(n):
        y = H_ * (j + .62) / n; d.rectangle((0, y - H_ * .06, W_, y - H_ * .045), fill="#4560a0")
        for i in range(34):
            x = W_ * (i + .5 + .5 * (j % 2)) / 34 + r.uniform(-3, 3) * k; q = H_ * .043; w = q * .68; y1 = y + r.uniform(-4, 4) * k; c = r.choice(("#ff6b5e", "#d86a98", "#2f8fa8", "#6a50b8", "#d8743a", "#3a6cc0", "#8a86b8")); d.ellipse((x - w * 1.0, y1 + q * .5, x + w * 1.0, y1 + q * 3.2), fill=c); d.ellipse((x - w, y1 - q, x + w, y1 + q), fill="#d8d0e2", outline="#2a2238", width=2 * k); d.pieslice((x - w, y1 - q * 1.15, x + w, y1 + q * .55), 180, 360, fill=r.choice(("#3a2a30", "#8a5426", "#b8803a", "#5a3a26")))
            for sx in (-1, 1): d.ellipse((x + sx * w * .38 - 2 * k, y1 + q * .05, x + sx * w * .38 + 2 * k, y1 + q * .05 + 5 * k), fill="#2a2238")
def _throw(im, d, k):
    S = im.size[0]; C_ = ("#fff0dc", "#ff8a6a", "#fff0dc", "#7a4fa8")
    for i in range(16): d.rectangle((i * S / 16, 0, (i + 1) * S / 16, S), fill=C_[i % 4])
    for i in range(8): d.rectangle((0, (i + .4) * S / 8, S, (i + .55) * S / 8), fill="#ffd0ba")
def _runner(im, d, k):
    W_, H_ = im.size; d.rectangle((0, 0, W_, H_), fill="#1f8f94")
    for m, c in ((.05, "#ffe9d0"), (.08, "#1f8f94"), (.14, "#27a3a4")): q = m * H_; d.rectangle((q, q, W_ - q, H_ - q), fill=c)
def _view(im, d, k):
    W_, H_ = im.size
    for y in range(H_): u = y / H_; d.line((0, y, W_, y), fill=tuple(int(lerp(a, b, u)) for a, b in zip((88, 178, 245), (214, 240, 255))))
    for x, y, r in ((.25, .25, .09), (.35, .22, .11), (.46, .27, .08), (.75, .40, .07), (.83, .38, .09)): d.ellipse(((x - r) * W_, (y - r * .6) * H_, (x + r) * W_, (y + r * .6) * H_), fill="#ffffff")
    for x, y, r, c in ((.1, 1.0, .30, "#5fae5a"), (.5, 1.08, .34, "#4a9a58"), (.92, 1.0, .28, "#6cbc5e")): d.ellipse(((x - r) * W_, (y - r) * H_, (x + r) * W_, (y + r) * H_), fill=c)
WALL = tx("sf_paper", (512, 512), _paper); TVW = tx("sf_tvpaper", (512, 512), _tvpaper); RUG = tx("sf_rug", (768, 512), _rug); THROW = tx("sf_throw", (256, 256), _throw)
CROWD = emit_tex("sf_crowdm", tex("sf_crowd3", (1024, 512), _crowd)); VIEW = emit_tex("sf_viewm", tex("sf_view", (512, 512), _view))
FLOOR = T.toon("sf_floor", "#ffffff", tex=P.planks("sf_floor", "#d9935a", "#8a4e34", 5, vertical=False, size=1024, joints=True)); WAL = T.toon("sf_wal", "#ffffff", tex=P.planks("sf_wal", "#b0653c", "#5e301e", 3, size=512, vertical=False, nails=False))
WHT, CRM, DRK = tc("#fff3e6"), tc("#ffe4c8"), tc("#33304c")
def sm(c, **k): k = {**dict(shade=(.60, .54, .76), lo=0., hi=1.2), **k}; return soft("sf_" + c[1:] + "".join(map(str, k.get("shade"))), c, **k)
BLUE, BLUE2, BLUE3 = sm("#2f8fc4", shade=(.52, .52, .78)), sm("#48a8dc", shade=(.55, .55, .80)), sm("#2577a8", shade=(.52, .52, .78)); INKM = T.flat("limb_ink", INK)

# ================================================================ small tools
def key(f, ks, e=ss):
    if f <= ks[0][0]: return ks[0][1].copy() if isinstance(ks[0][1], V) else ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if f <= b: u = e((f - a) / (b - a)); return p.lerp(q, u) if isinstance(p, V) else lerp(p, q, u)
    return ks[-1][1].copy() if isinstance(ks[-1][1], V) else ks[-1][1]
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def tree_of(r): r = r.ch.root if isinstance(r, Act) else r; return [r, *r.children_recursive]
def show(on, *rs):
    for r in rs:
        for o in tree_of(r): o.hide_render = not on
def par(root, *os_, ol=0):
    for o in os_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    return root
def built(fn, *a):
    b4 = set(bpy.data.objects); fn(*a); return [o for o in bpy.data.objects if o not in b4]
def melt(name, balls, mat, vox=.02, it=6):
    """balls of clay melted into one skin"""
    bm = bmesh.new()
    for c, r, rot in balls:
        q = T.bm_sphere(1, 20, 12); q.transform(Matrix.Translation(V(c)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*r, 1))); me = bpy.data.meshes.new("_t"); q.to_mesh(me); q.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    o = T.mesh_obj(name, bm, mat, "noline"); a = o.modifiers.new("v", "REMESH"); a.mode = "VOXEL"; a.voxel_size = vox; a.use_smooth_shade = True; b = o.modifiers.new("s", "SMOOTH"); b.iterations = it; b.factor = .5; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    if not me.materials: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return o
def cush(name, sx, sy, sz, loc, mat, n=4.0, ol=.009, seg=40, rings=24):
    """stuffed cushion: rounded box, sizes are full widths"""
    bm = T.bm_sphere(1, seg, rings); g = lambda c: math.copysign(abs(c) ** (2 / n), c)
    for v in bm.verts:
        x, y, z = v.co; h = math.hypot(x, y); c, s = (x / h, y / h) if h > 1e-6 else (0, 0); H = h ** (2 / n); v.co = V((g(c) * H * sx / 2, g(s) * H * sy / 2, g(z) * sz / 2))
    o = T.mesh_obj(name, bm, mat, "noline"); o.location = loc
    if ol: _hull(o, ol, taper=0.0)
    return o
SOFT = set()
class Rope:
    """tube through any points, reshaped every frame: set(points, r) ; r may be a function of 0..1"""
    def __init__(s, name, mat, n=20, m=8, ol=.006):
        s.n, s.m, s.ol, s.o = n, m, ol, []
        for k in range(2 if ol else 1):
            bm = bmesh.new(); G = [[bm.verts.new((i, j, 0)) for j in range(m)] for i in range(n + 1)]
            for i in range(n):
                for j in range(m): q = (G[i][j], G[i][(j + 1) % m], G[i + 1][(j + 1) % m], G[i + 1][j]); bm.faces.new(q if k else q[::-1])
            for q, fl in ((G[0], 0), (G[-1], 1)): bm.faces.new(q[::-1] if fl == k else q)
            o = T.mesh_obj(f"{name}{k}", bm, C._ink_hull_mat() if k else mat, "noline"); o.visible_shadow = not k; s.o.append(o); SOFT.add(o)
    def set(s, pts, r):
        P_ = [V(p) for p in pts]; cl = [0]; R = r if callable(r) else lambda u: r
        for a, b in zip(P_, P_[1:]): cl.append(cl[-1] + (b - a).length)
        Q = []; j = 0
        for i in range(s.n + 1):
            d = cl[-1] * i / s.n
            while j < len(P_) - 2 and cl[j + 1] < d: j += 1
            Q.append(P_[j].lerp(P_[j + 1], max(0, min(1, (d - cl[j]) / max(1e-6, cl[j + 1] - cl[j])))))
        a = V((.31, .22, .92)); fr = []
        for i in range(s.n + 1):
            t = (Q[min(s.n, i + 1)] - Q[max(0, i - 1)]); t = t.normalized() if t.length > 1e-7 else V((0, 0, 1)); a = a - t * a.dot(t); a = a.normalized() if a.length > 1e-4 else t.orthogonal().normalized(); fr.append((a, a.cross(t)))
        for k, o in enumerate(s.o):
            co = []
            for i, (p, (a, b)) in enumerate(zip(Q, fr)):
                rr = R(i / s.n) + s.ol * k
                for j in range(s.m): g = math.tau * j / s.m; co += (p + (a * math.cos(g) + b * math.sin(g)) * rr)[:]
            o.data.vertices.foreach_set("co", co); o.data.update()
    def hide(s, h=True):
        for o in s.o: o.hide_render = h

# ================================================================ the room. The couch faces -y, the TV wall is at y = YT, the wall behind the couch at y = YB
YT, YB, XL = -2.35, 1.80, -2.45
SEAT, BACK = .47, .93               # height of the seat and of the backrest
def room():
    f_ = T.box("floor", (6.4, 10, .1), (0, .6, -.05), FLOOR); T.uv_box(f_, 1.7); f_.visible_shadow = False
    r = T.box("rug", (2.5, 1.75, .02), (0, -.85, .010), RUG); uvplane(r)
    w = T.box("lwall", (.15, 10, 4.4), (XL - .075, .6, 2.2), WALL); T.uv_box(w, 1.0); w.visible_shadow = False; T.box("lsk", (.05, 10, .16), (XL + .02, .6, .08), WHT)
    # bookcase on the left wall (seen while the camera swings)
    T.box("bkc", (.34, 1.7, 2.1), (XL + .18, -.1, 1.05), WAL); r_ = random.Random(3)
    for j in range(4):
        T.box(f"bkh{j}", (.03, 1.56, .40), (XL + .36, -.1, .30 + .49 * j), DRK, c="noline"); y = -.82
        while y < .60:
            h, t = r_.uniform(.24, .36), r_.uniform(.05, .10); T.box(f"bk{j}{y:.2f}", (.08, t * .92, h), (XL + .40, y + t / 2, .10 + .49 * j + h / 2), tc(r_.choice(("#e2465a", "#3f86e6", "#4fae58", "#ff9a4a", "#7d55c9", "#fff0dc", "#1fb0a4"))), c="noline"); y += t + (.12 if r_.random() < .12 else 0)
def pic(name, x, z, w, h, col, y, sd=-1, kind=0):
    T.box(name + "f", (w, .04, h), (x, y + sd * .02, z), WAL if kind % 2 else WHT); T.box(name + "m", (w - .07, .02, h - .07), (x, y + sd * .045, z), tc(col), c="noline"); q = min(w, h)
    if kind == 0:
        for i, (dx, dz, r, c) in enumerate(((-.12, .05, .15, "#ff7a5a"), (.10, -.05, .20, "#2f4f94"), (.12, .16, .09, "#fff0dc"))): T.cyl(f"{name}c{i}", r * q, .012, (x + dx * q, y + sd * (.058 + .006 * i), z + dz * q), tc(c), c="noline", rot=(math.pi / 2, 0, 0))
    elif kind == 1:
        for i in range(3): o = T.ell(f"{name}c{i}", (.07 * q, .01, .26 * q), (x + (i - 1) * .14 * q, y + sd * .06, z), tc("#3f9a5a"), c="noline"); o.rotation_euler = (0, (i - 1) * .5, 0)
    else:
        T.ell(name + "c0", (.20 * q, .01, .17 * q), (x, y + sd * .058, z - .04 * q), tc("#fff3e6"), c="noline")
        for s in (-1, 1): T.cyl(f"{name}c{s}", .075 * q, .012, (x + s * .13 * q, y + sd * .056, z + .11 * q), tc("#fff3e6"), c="noline", seg=3, rot=(math.pi / 2, 0, 0)); T.ell(f"{name}e{s}", (.02 * q, .01, .03 * q), (x + s * .07 * q, y + sd * .070, z - .02 * q), INKM, c="noline")
def leafplant(name, x, y, s=1.0, pot="#fff0dc", seed=1, n=11, z=0):
    r = random.Random(seed); g = [sm("#3fa05a", shade=(.48, .56, .74)), sm("#2f8a52", shade=(.48, .56, .74)), sm("#5cb862", shade=(.48, .56, .74))]
    o = lathe(name + "p", [(0, .34 * s), (.15 * s, .34 * s), (.17 * s, .36 * s), (.19 * s, .36 * s), (.18 * s, .30 * s), (.13 * s, 0), (0, 0)], sm(pot), "noline", 28); o.location = (x, y, z); _hull(o, .008, taper=0.0)
    for i in range(n):
        a = math.tau * i / n + r.uniform(-.2, .2); el = r.uniform(.55, 1.35); L = s * r.uniform(.45, .85); b = V((x, y, z + .33 * s)); tip = b + V((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el))) * L; rod(f"{name}s{i}", b, tip, .009 * s, g[1], c="noline")
        bm = T.bm_sphere(1, 16, 10); w = s * r.uniform(.10, .15)
        for v in bm.verts: u = v.co.z; k = 1 - .45 * max(0, u); v.co = V((v.co.x * w * k, v.co.y * .012 - .05 * s * u * u, u * w * 1.7 + w * 1.1))
        l = T.mesh_obj(f"{name}l{i}", bm, g[i % 3], "noline"); l.location = tip; l.rotation_euler = (V((math.cos(a), math.sin(a), .55))).to_track_quat("Z", "Y").to_euler(); _hull(l, .007, taper=0.0)
def behind():
    """wall behind the couch: only there while the camera looks at it"""
    w = T.box("bwall", (6.4, .15, 4.4), (0, YB + .075, 2.2), WALL); T.uv_box(w, 1.0); w.visible_shadow = False; T.box("bsk", (6.4, .05, .16), (0, YB - .025, .08), WHT); T.box("brl", (6.4, .05, .06), (0, YB - .025, 3.05), WHT)
    v = T.box("vw", (.92, .02, 1.05), (-.52, YB - .01, 1.98), VIEW, c="noline"); uvplane(v)
    for i, (sz, l) in enumerate((((1.06, .07, .08), (0, 0, .55)), ((1.16, .14, .08), (0, -.04, -.56)), ((.08, .07, 1.05), (-.49, 0, 0)), ((.08, .07, 1.05), (.49, 0, 0)), ((.04, .05, 1.05), (0, 0, 0)), ((.92, .05, .04), (0, 0, .08)))): T.box(f"vf{i}", sz, (-.52 + l[0], YB - .035 + l[1], 1.98 + l[2]), WHT)
    for s in (-1, 1):
        for i in range(4): cush(f"cu{s}{i}", .10, .10, 1.52, (-.52 + s * (.46 + .075 * i), YB - .13 - .02 * (i % 2), 1.86), sm("#ffe0c2" if i % 2 else "#fff0dc"), n=3, seg=16, rings=14)
    rod("curod", (-1.35, YB - .13, 2.64), (.32, YB - .13, 2.64), .020, WAL)
    pic("p0", .62, 2.42, .46, .56, "#8fd0d8", YB, kind=0); pic("p1", 1.12, 2.22, .34, .42, "#ffe0c2", YB, kind=1); pic("p2", 1.10, 2.72, .32, .32, "#7d55c9", YB, kind=2)
    T.box("shf", (.98, .20, .04), (.86, YB - .10, 1.78), WAL); r = random.Random(8); x = .44
    for i in range(6): h = r.uniform(.16, .24); T.box(f"sb{i}", (.05, .13, h), (x, YB - .10, 1.80 + h / 2), tc(("#e2465a", "#3f86e6", "#fff0dc", "#1fb0a4", "#7d55c9", "#ff9a4a")[i]), c="world"); x += .056
    leafplant("sp", 1.02, YB - .13, .42, "#e2465a", 5, 8, 1.80); o = lathe("cup", [(0, .06), (.03, .06), (.012, .09), (.012, .11), (.07, .16), (.085, .25), (.075, .25), (0, .17)], GOLD, "noline", 24, smooth=True); o.location = (.86, YB - .11, 1.80); _hull(o, .006, taper=0.0); b = _cyl("cupb", .05, .06, (.86, YB - .11, 1.83), WAL)
    leafplant("bp", -1.18, 1.18, 1.35, "#fff0dc", 2, 13)
    # standing lamp
    _cyl("lmb", .15, .03, (1.13, 1.12, .015), DRK); q = rod("lmr", (1.13, 1.12, 0), (1.13, 1.12, 1.55), .016, DRK, c="noline"); s = lathe("lms", [(.13, 1.83), (.24, 1.48), (.235, 1.48), (.125, 1.83)], T.flat("sf_shade", "#ffe2a8", 1.0), "noline", 36, smooth=True); s.location = (1.13, 1.12, 0); _hull(s, .010, taper=0.0)
def tvwall():
    """TV wall: a frame of four boxes round the opening, bezel, sideboard and clutter"""
    for n, sz, l in (("a", (2.0, .12, 4.4), (-TW / 2 - 1.0, 0, 2.2)), ("b", (2.0, .12, 4.4), (TW / 2 + 1.0, 0, 2.2)), ("c", (TW, .12, 4.4 - TZ - TH / 2), (0, 0, (4.4 + TZ + TH / 2) / 2)), ("d", (TW, .12, TZ - TH / 2), (0, 0, (TZ - TH / 2) / 2))):
        w = T.box("tw" + n, sz, (l[0], YT - .06, l[2]), TVW, c="noline"); T.uv_box(w, .75); w.visible_shadow = False
    b = .05; BZ = sm("#2b2a40", gloss=.5)
    for i, (w, h, x, z) in enumerate(((TW + 2 * b, b, 0, TH / 2 + b / 2), (TW + 2 * b, b + .02, 0, -TH / 2 - b / 2 - .01), (b, TH, -TW / 2 - b / 2, 0), (b, TH, TW / 2 + b / 2, 0))): o = box(f"bz{i}", w, .14, h, (x, YT + .04, TZ + z), BZ); _hull(o, .010, taper=0.0)
    T.box("sb", (2.5, .42, .40), (0, YT + .23, .28), WAL); T.box("sbt", (2.6, .46, .04), (0, YT + .24, .50), WHT)
    for i in range(4): T.box(f"sbd{i}", (.56, .02, .30), (-.93 + .62 * i, YT + .45, .28), CRM); T.ell(f"sbk{i}", (.02,) * 3, (-.93 + .62 * i + .2, YT + .47, .28), GOLD, c="noline")
    leafplant("tp", 1.10, YT + .24, .62, "#ff8a6a", 6, 9, .52); T.box("spk", (.30, .20, .24), (-.98, YT + .22, .64), DRK); _cyl("spk1", .085, .02, (-.98, YT + .33, .64), sm("#8a8fb8"), (math.pi / 2, 0, 0))
    for i in range(3): T.box(f"tb{i}", (.34 - .04 * i, .24, .05), (.55, YT + .24, .545 + .05 * i), tc(("#e2465a", "#fff0dc", "#1fb0a4")[i]))
    for i, (x, z, w, h, c, k) in enumerate(((-.98, 2.98, .42, .42, "#ffe0c2", 2), (-.42, 3.02, .44, .52, "#ff9a7a", 0), (.20, 2.97, .50, .40, "#8fd0d8", 1), (.82, 3.02, .44, .52, "#ffe0c2", 0))): pic(f"tq{i}", x, z, w, h, c, YT, 1, k)
TW, TH, TZ = 2.10, 1.20, 1.86       # the screen

# ================================================================ the court behind the screen
CF = .74                            # its floor
def court():
    HARD = T.toon("sf_hard", "#3f7be0", ao=False); GRN_ = T.toon("sf_green", "#3fa86a", ao=False); LN = T.flat("sf_line", "#ffffff", 1.0)
    T.box("ct0", (14, 12, .04), (0, YT - 6.2, CF - .03), GRN_, c="noline"); T.box("ct1", (4.6, 4.4, .02), (0, -6.6, CF - .005), HARD, c="noline")
    for i, (sx, sy, x, y) in enumerate(((4.6, .06, 0, -4.45), (4.6, .06, 0, -8.75), (.06, 4.3, -2.27, -6.6), (.06, 4.3, 2.27, -6.6), (4.6, .05, 0, -5.1), (4.6, .05, 0, -8.1), (.05, 3.0, -1.35, -6.6), (.05, 3.0, 1.35, -6.6))): T.box(f"cl{i}", (sx, sy, .012), (x, y, CF + .008), LN, c="noline")
    n = net("nt", 4.3, .52); n.location = (0, -6.6, CF); n.rotation_euler = (0, 0, math.pi / 2)
    T.box("cw", (14, .1, .62), (0, -9.7, CF + .30), tc("#2f7d5a"), c="noline"); c = T.box("crowd", (9.0, .02, 3.0), (0, -9.9, CF + 1.95), CROWD, c="noline"); uvplane(c); T.box("csky", (30, .02, 12), (0, -12, 6), T.flat("sf_sky", "#8fd2ff", 1.0), c="noline")
GLASS = T.flat("sf_glass", "#ffffff", 1.0, alpha=.13)
def glare():
    for i, (x, w) in enumerate(((.62, .30), (.28, .10))):
        bm = bmesh.new(); vs = [bm.verts.new((x + a, 0, z)) for a, z in ((0, TH / 2), (w, TH / 2), (w - .55, -TH / 2), (-.55, -TH / 2))]; bm.faces.new(vs); o = T.mesh_obj(f"gla{i}", bm, GLASS, "noline", smooth=False); o.location = (0, YT - .01, TZ); o.visible_shadow = False
room(); G_BACK = built(behind); G_TV = built(tvwall) + built(court) + built(glare)
OFF = box("tvoff", TW, .01, TH, (0, YT - .005, TZ), T.flat("sf_off", "#1d1b30", 1.0)); FLASH = box("tvfl", TW, .01, TH, (0, YT, TZ), T.flat("sf_flash", "#eaf6ff", 1.0))

# ================================================================ the couch
CW = .48                            # one seat
def couch():
    cush("co_base", 3 * CW + .06, .74, .30, (0, .02, .20), BLUE3, 8); cush("co_back", 3 * CW + .34, .24, .74, (0, .34, BACK - .37), BLUE, 7, seg=56)
    for s in (-1, 1): cush(f"co_arm{s}", .20, .84, .56, (s * (1.5 * CW + .09), .02, .36), BLUE, 5)
    for s in (-1, 1):
        for y in (-.26, .34): _cyl(f"co_ft{s}{y}", .035, .08, (s * (1.5 * CW + .05), y, .03), WAL)
    for i in (-1, 1): cush(f"co_seat{i}", CW - .01, .58, .17, (i * CW, -.10, SEAT - .075), BLUE2, 5); cush(f"co_bk{i}", CW - .01, .17, .44, (i * CW, .165, .69), BLUE2, 5)
    # throw over the back, seen from behind
    bm = bmesh.new(); R = []; prof = [(.205, .66), (.205, .80), (.215, .91), (.26, .955), (.34, .962), (.42, .955), (.468, .91), (.478, .80), (.482, .62), (.485, .44)]
    for i in range(13): x = -.80 + .56 * i / 12; R.append([bm.verts.new((x + .008 * math.sin(j * 1.3), y + (.010 * math.sin(i * 1.9) if j > 6 else 0), z + (.012 * math.sin(i * 1.1) if j in (0, 9) else 0))) for j, (y, z) in enumerate(prof)])
    for a, b in zip(R, R[1:]):
        for j in range(len(prof) - 1): bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); uv = bm.loops.layers.uv.new()
    for fc in bm.faces:
        for lp in fc.loops: lp[uv].uv = ((lp.vert.co.x + .8) / .56, (lp.vert.co.z + (1.4 * lp.vert.co.y)) / .9)
    o = T.mesh_obj("throw", bm, THROW, "noline"); s = o.modifiers.new("t", "SOLIDIFY"); s.thickness = .016; s.offset = 1; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; _hull(o, .007, taper=0.0)
couch()
def couch_rear():
    """padding on the back of the couch: three stuffed panels, buttons, folds, piping"""
    FD, BT = sm("#1f6a98", shade=(.6, .6, .8)), sm("#1c4468", gloss=.7)
    for i in (-1, 0, 1):
        cush(f"cr_p{i}", .545, .085, .60, (i * .555, .440, .575), BLUE, 5, ol=.006)
        for x in (-.12, .12) if i >= 0 else ():          # the throw covers the third panel
            for z in (.44, .70):
                X = i * .555 + x; b = lathe(f"cr_b{i}{x}{z}", [(0, .016), (.014, .013), (.021, .005), (.022, 0), (0, 0)], BT, "noline", 18, smooth=True); b.location = (X, .478, z); b.rotation_euler = (-math.pi / 2, 0, 0); _hull(b, .003, taper=0.0)
                for a in (.5, 1.5, 2.6, 3.7, 4.7, 5.8): rod(f"cr_f{i}{x}{z}{a}", V((X + .032 * math.cos(a), .481, z + .032 * math.sin(a))), V((X + .085 * math.cos(a + .1), .479, z + .085 * math.sin(a + .1))), .0032, FD, c="noline")
    rod("cr_pipe", V((-.80, .458, .262)), V((.80, .458, .262)), .011, BLUE3, c="noline")
couch_rear()
MSEAT = cush("co_seat0", CW - .01, .58, .17, (0, -.10, SEAT - .075), BLUE2, 5); MBACK = cush("co_bk0", CW - .01, .17, .46, (0, .165, .70), BLUE2, 5, seg=56, rings=36)
_b = bmesh.new(); _b.from_mesh(MBACK.data); MBV = BVHTree.FromBMesh(_b); _b.free()
def mb_front(x, z): h = MBV.ray_cast(V((x, -1, z)), V((0, 1, 0)))[0]; return h.y if h else -.02      # front of the middle back cushion, local
EYES = []
for s_ in (-1, 0, 1):
    for q_ in (-1, 1):
        x_ = q_ * .092; e_ = _em(f"btn{s_}{q_}"); e_.parent = MBACK if s_ == 0 else bpy.data.objects[f"co_bk{s_}"]; e_.location = (x_, mb_front(x_, .07) - .004, .07); b_ = lathe(f"btm{s_}{q_}", [(0, .020), (.018, .017), (.026, .006), (.027, 0), (0, 0)], sm("#1c4468", gloss=.7), "noline", 22, smooth=True); b_.rotation_euler = (math.pi / 2, 0, 0); b_.parent = e_; _hull(b_, .004, taper=0.0)
        if s_ == 0: EYES.append(e_)
LIDS = [Rope(f"hap{i}", INKM, 14, 8, 0) for i in range(2)]
class Mouth:
    N = 28
    def __init__(s):
        bm = bmesh.new(); s.k = []
        for q, (g, m) in enumerate(((.012, INKM), (0, T.flat("sf_mouth", "#6a2336", 1.0)))):
            a = [(bm.verts.new((i, q, 0)), bm.verts.new((i, q, 1))) for i in range(s.N + 1)]
            for p, r in zip(a, a[1:]): fc = bm.faces.new((p[0], r[0], r[1], p[1])); fc.material_index = q
            s.k.append(g)
        s.o = T.mesh_obj("mouth", bm, [INKM, T.flat("sf_mouth", "#6a2336", 1.0)], "noline", smooth=False); s.o.parent = MBACK; s.o.visible_shadow = False; SOFT.add(s.o)
    def set(s, op, smile, w):
        """op = half height, smile = lift of the corners, w = half width"""
        co = []; z0 = -.095
        for q, g in enumerate(s.k):
            for i in range(s.N + 1):
                u = -1 + 2 * i / s.N; x = u * (w + g); c = z0 + smile * u * u - smile * .5; h = op * math.sqrt(max(0, 1 - u * u)); t = g + .0 if q == 0 else 0
                for sg in (-1, 1):
                    z = c + sg * (h * (1.0 if sg > 0 else 1.0) + t) if (q == 0 or op > .01) else c; co += (x, mb_front(max(-.225, min(.225, x)), max(-.2, min(.2, z))) - .004 - .003 * q, z)
        s.o.data.vertices.foreach_set("co", co); s.o.data.update()
MO = Mouth()

# ================================================================ table, snacks
TBY = -1.02
def table():
    o = lathe("tbt", [(0, .36), (.50, .36), (.52, .345), (.50, .32), (0, .32)], sm("#c47a48"), "noline", 56); o.scale.y = .62; o.location = (0, TBY, 0); _hull(o, .009, taper=0.0)
    for x in (-1, 1):
        for y in (-1, 1): rod(f"tbl{x}{y}", (x * .32, TBY + y * .17, .33), (x * .38, TBY + y * .22, 0), .022, sm("#8f5230"), c="noline")
    for i, (x, y, c) in enumerate(((.30, TBY - .02, "#ff6b7a"), (-.36, TBY + .04, "#46b8c8"))):
        g = lathe(f"gl{i}", [(0, .15), (.045, .15), (.050, .155), (.040, 0), (0, 0)], sm(c, gloss=.6), "noline", 22, smooth=True); g.location = (x, y, .36); _hull(g, .006, taper=0.0); q = rod(f"st{i}", (x, y, .40), (x + .05, y - .01, .60), .008, WHT, c="noline")
    p = lathe("plt", [(0, .012), (.10, .012), (.145, .030), (.15, .026), (.10, 0), (0, 0)], sm("#fff3e6"), "noline", 32, smooth=True); p.location = (0, TBY - .06, .36); _hull(p, .006, taper=0.0)
    for i, (x, y, z) in enumerate(((-.05, .02, .020), (.055, .03, .020), (.0, -.05, .020), (.005, .0, .048))):
        c = _cyl(f"ck{i}", .048, .024, (x, TBY - .06 + y, .372 + z), sm("#d08a4a")); _hull(c, .005, taper=0.0)
        for j in range(4): a = j * 1.7 + i; T.ell(f"cc{i}{j}", (.009, .009, .006), (x + .026 * math.cos(a), TBY - .06 + y + .026 * math.sin(a), .385 + z), sm("#5a3024"), c="noline", seg=8, rings=6)
table()
BWL = _em("bwl"); o = lathe("bwlm", [(0, .012), (.075, .012), (.125, .115), (.137, .115), (.085, 0), (0, 0)], sm("#e8405a", gloss=.4), "noline", 36, smooth=True); par(BWL, o, ol=.007)
PCM = sm("#fff4d8", shade=(.80, .70, .74)); CORN = []; _r = random.Random(12)
for i in range(34):
    bm = bmesh.new()
    for q in range(4):
        b = T.bm_sphere(.017, 10, 7); c = V((_r.uniform(-1, 1), _r.uniform(-1, 1), _r.uniform(-1, 1))).normalized() * .013; vm = {v: bm.verts.new(v.co + c) for v in b.verts}
        for fc in b.faces: bm.faces.new([vm[v] for v in fc.verts])
        b.free()
    o = T.mesh_obj(f"pc{i}", bm, PCM, "noline"); _hull(o, .0045, taper=0.0); t = i * 2.4; rr = .021 * math.sqrt(i); CORN.append((o, V((rr * math.cos(t), rr * math.sin(t), .125 + .045 * (1 - (rr / .125) ** 2))), V((_r.uniform(-.030, .030), _r.uniform(-.012, .040), _r.uniform(.085, .150))), _r.uniform(-.5, .5)))

# ================================================================ the cat
class Cat:
    """body along x, head at -x, face to -y; root = middle of the belly on the ground"""
    def __init__(s):
        A, B_ = sm("#77709c", shade=(.60, .56, .78)), sm("#fff3e6"); s.r = _em("cat"); O = (0, 0, 0)
        s.b = _em("catb"); s.b.parent = s.r; par(s.b, melt("cbd", [((0, 0, .085), (.17, .095, .085), O), ((.10, 0, .090), (.105, .100, .092), O), ((-.10, 0, .095), (.085, .080, .085), O)], A, .016), ol=.009)
        s.h = _em("cath"); s.h.parent = s.b; s.h.location = (-.155, -.035, .165)
        par(s.h, melt("chd", [((0, 0, 0), (.105, .085, .085), O), ((0, -.03, -.03), (.075, .065, .050), O), *((((q * .067, .01, .078), (.028, .016, .048), (0, q * .35, 0))) for q in (-1, 1))], A, .011, 4), ol=.009); par(s.h, T.ell("cmz", (.045, .030, .030), (0, -.073, -.036), B_, c="noline", seg=18, rings=12)); par(s.h, T.ell("cns", (.012, .009, .008), (0, -.103, -.022), tc("#ff7f8f"), c="noline", seg=10, rings=8))
        s.op, s.cl = _em("cop"), _em("ccl"); s.op.parent = s.cl.parent = s.h; s.pp = []
        for q in (-1, 1):
            e = T.ell(f"cew{q}", (.034, .016, .036), (q * .045, -.078, .018), T.flat("sf_cw", "#ffffff"), c="noline", seg=18, rings=12); par(s.op, e, ol=.005); p = T.ell(f"cep{q}", (.012, .008, .014), (q * .045, -.093, .018), INKM, c="noline", seg=10, rings=8); par(s.op, p); s.pp.append((q, p)); pts = [V((q * .045 + .030 * math.cos(t), -.092 + .012 * abs(math.cos(t)), .018 - .016 * math.sin(t))) for t in [math.pi * i / 6 for i in range(7)]]
            for i, (a, b) in enumerate(zip(pts, pts[1:])): par(s.cl, rod(f"cec{q}{i}", a, b, .0058, INKM, c="noline"))
            for i in range(2): par(s.h, rod(f"cwk{q}{i}", V((q * .045, -.092, -.034 - .012 * i)), V((q * .125, -.085, -.026 - .026 * i)), .0028, INKM, c="noline"))
        s.lg = []
        for i, (x, y) in enumerate(((-.12, -.05), (-.12, .05), (.13, -.05), (.13, .05))): l = melt(f"clg{i}", [((0, 0, -.05), (.026, .026, .075), O), ((0, -.012, -.115), (.032, .038, .024), O)], A, .010); l.location = (x, y, .06); par(s.b, l, ol=.007); s.lg.append((x, y, l))
        s.t = Rope("ctl", A, 18, 8, .007)
    def pose(s, p, yaw=0, up=0.0, awake=0, look=(0, 0), stretch=0.0, roll=0.0, tail=None, tr=.024, breath=0.0, pupil=(0, 0)):
        s.r.location = p; s.r.rotation_euler = (0, roll, yaw); s.b.location = (0, 0, up); s.b.scale = (1, 1, 1 + breath); s.h.rotation_euler = (look[1], 0, look[0])
        show(bool(awake), s.op); show(not awake, s.cl)
        for q, o in s.pp: o.location = (q * .045 + .014 * pupil[0], -.093, .018 + .014 * pupil[1])
        for i, (x, y, l) in enumerate(s.lg): k = max(.001, stretch); l.hide_render = stretch < .05; [setattr(c, "hide_render", stretch < .05) for c in l.children]; l.scale = (1, 1, k); l.rotation_euler = ((-.5 if y < 0 else .5) * stretch, (.9 if x < 0 else -.9) * stretch, 0)
        bpy.context.view_layer.update(); m = s.b.matrix_world; s.t.set([m @ V(q) for q in tail], lambda u: tr * (1 - .25 * u) * math.sqrt(max(.02, 1 - max(0, (u - .86) / .14) ** 2)))
CAT = Cat(); CPOS = V((.03, .345, BACK + .008))
class Dog:
    """lies behind the couch on his cushion, back to us, and watches the match too"""
    def __init__(s, x, y):
        A, B_ = sm("#fff0dc", shade=(.70, .62, .76)), sm("#a85a34", shade=(.60, .52, .72)); O = (0, 0, 0); s.x, s.y = x, y
        bed = lathe("dgbed", [(0, .035), (.20, .035), (.235, .085), (.275, .095), (.305, .06), (.30, 0), (0, 0)], sm("#e2465a"), "noline", 40, smooth=True); bed.location = (x, y, .02); _hull(bed, .008, taper=0.0)
        s.r = _em("dog"); s.r.location = (x, y, .045)
        s.b = _em("dogb"); s.b.parent = s.r; par(s.b, melt("dgb", [((0, .06, .095), (.135, .155, .100), O), ((0, -.10, .115), (.105, .12, .115), O), ((.115, .09, .055), (.055, .10, .060), O), ((-.115, .09, .055), (.055, .10, .060), O), ((0, -.16, .20), (.070, .07, .10), O)], A, .014), ol=.009)
        par(s.b, T.ell("dgsp", (.080, .095, .045), (.045, .075, .160), B_, c="noline", seg=24, rings=14))
        s.h = _em("dogh"); s.h.parent = s.b; s.h.location = (0, -.17, .325)
        par(s.h, melt("dgh", [((0, 0, 0), (.110, .102, .100), O), ((0, -.115, -.030), (.058, .080, .046), O)], A, .011, 4), ol=.009); par(s.h, T.ell("dgn", (.026, .020, .021), (0, -.198, -.008), INKM, c="noline", seg=14, rings=10))
        s.e = []
        for q in (-1, 1):
            e = _em(f"dge{q}"); e.parent = s.h; e.location = (q * .088, .012, .062); par(e, melt(f"dgea{q}", [((q * .014, 0, -.03), (.024, .050, .055), (0, -q * .3, 0)), ((q * .030, 0, -.095), (.022, .046, .055), O)], B_, .009, 4), ol=.007); s.e.append((q, e))
            w = T.ell(f"dgw{q}", (.022, .030, .034), (q * .070, -.074, .026), T.flat("sf_cw", "#ffffff"), c="noline", seg=18, rings=12); par(s.h, w, ol=.005); par(s.h, T.ell(f"dgp{q}", (.010, .015, .018), (q * .087, -.088, .026), INKM, c="noline", seg=12, rings=8))
        s.t = Rope("dgt", A, 14, 8, .007)
    def pose(s, f, yaw, nod=0.0, perk=0.0, wag=.10):
        w = wag * math.sin(f * .75); s.b.rotation_euler = (0, 0, yaw * .16); s.b.scale = (1, 1, 1 + .02 * math.sin(f * .13) + .10 * perk); s.h.rotation_euler = (nod, .06 * math.sin(yaw), yaw * .90)
        for q, e in s.e: e.rotation_euler = (0, -q * (.10 + 1.2 * perk), 0)
        s.t.set([V((s.x, s.y + .20, .13)), V((s.x + .3 * w, s.y + .27, .17)), V((s.x + w, s.y + .30, .25)), V((s.x + 1.6 * w, s.y + .285, .33))], lambda u: .026 * (1 - .35 * u) * math.sqrt(max(.02, 1 - max(0, (u - .88) / .12) ** 2)))
def rear_props():
    """floor behind the couch: runner, basket of balls, slippers, bone"""
    r = T.box("runner", (2.5, .98, .016), (0, 1.02, .008), tx("sf_runner", (768, 320), _runner)); uvplane(r)
    b = lathe("bsk1", [(0, .02), (.115, .02), (.150, .19), (.165, .19), (.168, .165), (.13, 0), (0, 0)], sm("#c98a4c"), "noline", 36, smooth=True); b.location = (-.50, .80, .016); _hull(b, .008, taper=0.0)
    for i in range(4): o = lathe(f"bskr{i}", [(.128 + .0095 * i, .0), (.142 + .0095 * i, .008), (.130 + .0095 * i, .018)], sm("#8f5230"), "noline", 36, smooth=True); o.location = (-.50, .80, .045 + .038 * i)
    for i, (x, y, z) in enumerate(((-.075, -.03, .19), (.065, -.055, .195), (.02, .075, .195), (-.055, .06, .20), (.005, -.005, .265))): o = ball(f"bkb{i}", .068, "yellow"); o.location = (-.50 + x, .80 + y, z); o.rotation_euler = (i * 1.1, i * .7, i)
    o = ball("bkb9", .068, "yellow"); o.location = (-.30, 1.02, .084); o.rotation_euler = (.8, .3, .2)
    for i, (x, y, a) in enumerate(((-.075, .80, .15), (.045, .84, -.35))):
        e = _em(f"slp{i}"); e.location = (x, y, .016); e.rotation_euler = (0, 0, a); par(e, cush(f"sls{i}", .085, .22, .026, (0, 0, .013), sm("#fff0dc"), 3, ol=0), cush(f"slt{i}", .092, .125, .070, (0, -.045, .038), sm("#ff7fa6"), 2.6, ol=0), ol=.006)
DOG = None
def rear():
    global DOG
    rear_props(); DOG = Dog(.42, .86)
G_REAR = built(rear)

# ================================================================ balls, remote, rackets, effects
RB = .175                           # radius of the two balls in his hands
YB_ = ball("yb", RB, "yellow"); WB = ball("wb", RB, "white"); RM = .125; MB_ = ball("mb", RM, "yellow")
TRAIL = lathe("trl", [(0, 0), (.62, 0), (.95, .12), (.55, .55), (0, 1)], T.flat("sf_trail", "#f6ffb0", 1.0), "noline", 24, smooth=True); TRAIL.visible_shadow = False
def trail(a, b, r):
    """streak from the ball at a back to where it was, b"""
    d = V(b) - V(a); h = d.length < r * 1.2; TRAIL.hide_render = h
    if not h: TRAIL.location = a; TRAIL.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); TRAIL.scale = (r * .86, r * .86, d.length)
RMT = _em("rmt"); par(RMT, box("rmb", .058, .034, .19, (0, 0, .05), sm("#33304c"), .010), ol=.005)
for i in range(3): par(RMT, T.ell(f"rmk{i}", (.011, .005, .011), (0, -.018, .02 + .034 * i), tc(("#fff0dc", "#46b8c8", "#ff4a5a")[i]), c="noline", seg=10, rings=6))
RK = [racket("rka"), racket("rkb")]; RKS = 1.25
def place_racket(o, hand, d, face):
    d = V(d).normalized(); y = V(face); y = (y - d * y.dot(d)).normalized(); o.rotation_euler = Matrix((y.cross(d), y, d)).transposed().to_euler(); o.scale = (RKS,) * 3; o.location = hand
THB = _em("thb"); par(THB, melt("thf", [((0, 0, 0), (.058, .050, .050), (0, 0, 0)), ((.012, 0, .070), (.022, .024, .070), (0, 0, 0))], sm("#ffffff", shade=(.84, .84, .94)), .008, 3), ol=.008)
PIX = [box(f"px{i}", .07, .07, .07, (0, 0, -9), T.flat(f"sf_px{i % 4}", ("#4f8cf0", "#ffffff", "#46c07a", "#8fd2ff")[i % 4], 1.0)) for i in range(16)]
for o in PIX: _hull(o, .008, taper=0.0)
SW = [star(f"dz{i}", c) for i, c in enumerate(("#ffd84a", "#ff7fa6", "#ffffff", "#7fe0ff", "#ffd84a"))]
for o in SW: _hull(o, .16, taper=0.0); o.visible_shadow = False
FAN, GR = fan("fn"), granny("gr"); PL = [player("pla", "#7a4a2a", 5), player("plb", "#2b2430", 8)]
C.LEG_L = .335

# ================================================================ acting helpers
def act(a, f, ex, hl, hr, **k):
    """pose with arms as long as the reach needs"""
    C.ARM_L = .20; a.pose(f, ex, armL=hl, armR=hr, **k); e = max([(a.ch.hand_world(s) - t).length for s, t in (("L", hl), ("R", hr)) if t is not None] or [0])
    if e > .004: C.ARM_L = .20 + e / 2 + .006; a.pose(f, ex, armL=hl, armR=hr, **k)
    e = max([(a.ch.hand_world(s) - t).length for s, t in (("L", hl), ("R", hr)) if t is not None] or [0])
    if e > .03: print(f"REACH {f} {a.ch.name} {e:.3f}", flush=True)
SITL = ((.085, -.40, .09), (-.085, -.40, .09))
def aim_head(a, p, k=1.0, my=1.0, mn=.45):
    """head turn towards a world point"""
    h = W3(a, (0, 0, 1.15)); d = Matrix.Rotation(-a.yaw, 3, "Z") @ (V(p) - h); return dict(head_yaw=max(-my, min(my, k * math.atan2(d.x, -d.y))), head_nod=max(-mn, min(mn, -k * math.atan2(d.z, math.hypot(d.x, d.y)))))
def turn(a, tot, share=.35):
    """look tot radians away from straight ahead: the body takes a share, the neck the rest"""
    b = tot * share; a.yaw += b; return tot - b
def grip(c, d, r): return V(c) + V(d).normalized() * (r + .010)
def orbit(c, f, k):
    for i, o in enumerate(SW):
        a = math.tau * i / 5 + f * .24; o.location = c + V((math.cos(a) * .30, math.sin(a) * .20, .03 * math.sin(a * 2 + 1))); s = .058 * k; o.scale = (s, s, s); o.rotation_euler = (0, f * .1 + i, 0); h = k < .05; o.hide_render = h; [setattr(q, "hide_render", h) for q in o.children]
def light(a, e=.62):
    """a = compass direction the light travels to (0 = +y, 90 = +x)"""
    sun.rotation_euler = V((math.sin(a) * .9, math.cos(a) * .9, -e)).normalized().to_track_quat("-Z", "Y").to_euler()

# ================================================================ the match in the TV
PX_ = 1.42; PY_ = -5.75
HITH = ((-.05, -.34, .98), (-.45, -.42, .62))              # player-local: racket hand and racket direction at the hit (right-hander, racket out to the front)
def swing(f, hits):
    """-1 = racket back .. 0 = hit .. 1 = followed through .. back to ready"""
    s = -.35
    for h in hits:
        if h - 9 <= f <= h + 11: s = key(f, ((h - 9, -.35), (h - 4, -1.0), (h, 0.0), (h + 4, 1.0), (h + 11, -.35)), lambda u: u if abs(f - h) < 4 else ss(u))
    return s
def tvplayer(i, f, hits, **k):
    """i 0 = +x side (screen left), 1 = -x side; returns the middle of his strings"""
    sx = 1 if i == 0 else -1; a = PL[i]; a.at(sx * PX_ + .0, PY_, -sx * 128, CF); s = swing(f, hits); b = .03 * abs(math.sin(f * .33 + i))
    q = lambda h0, h1, h2: V(h0).lerp(V(h1), s + 1) if s < 0 else V(h1).lerp(V(h2), s)
    side = 1 if i == 0 else -1        # the racket arm is the one next to the camera
    m = lambda p: (p[0] * side, p[1], p[2])
    hand = W3(a, q(m((.30, .10, .80)), m((.22, -.36, .88)), m((-.10, -.34, 1.08)))); d = Matrix.Rotation(a.yaw, 3, "Z") @ q(m((.55, .55, .55)), m((.45, -.30, .80)), m((-.65, -.25, .75))).normalized(); fr = W3(a, m((-.28, -.16, .74)))
    kw = dict(legs=((.13, -.05, .0), (-.13, .05, .0)), bob=-.03 + b, lean=.10 + .08 * s, **k); act(a, f, "smile" if s < .3 else "grin", hand if side > 0 else fr, fr if side > 0 else hand, **kw)
    h = a.ch.hand_world("L" if side > 0 else "R"); place_racket(RK[i], h, d, V((0, 1, .2)).cross(d)); return h + d.normalized() * .40 * RKS
def strings(i, h):
    """where the ball is hit at frame h (independent of the current pose)"""
    sx = 1 if i == 0 else -1; side = sx; a = PL[i]; o = (a.x, a.y, a.yaw, a.z); a.at(sx * PX_, PY_, -sx * 128, CF); p = W3(a, (.22 * side, -.36, .88)) + (Matrix.Rotation(a.yaw, 3, "Z") @ V((.45 * side, -.30, .80)).normalized()) * .40 * RKS; a.x, a.y, a.yaw, a.z = o; return p
RBIG = 1.5                          # the rally ball is drawn bigger, so it is easy to follow
def rally(f):
    """match ball between the hits: over the net, one bounce, up to the other racket"""
    for i, (a, b) in enumerate(zip(B_H, B_H[1:] + (B_H[-1] + 15,))):
        if a <= f <= b or (i == len(B_H) - 1 and f > a):
            p, q = strings(i % 2, a), strings((i + 1) % 2, b); u = min(1, (f - a) / (b - a)); zb = CF + RM * RBIG; ub = .74; x = p.lerp(q, u)
            if u < ub: t = u / ub; x.z = lerp(p.z, zb, t) + 4 * .42 * t * (1 - t)
            else: t = (u - ub) / (1 - ub); x.z = lerp(zb, q.z, t) + 4 * .06 * t * (1 - t)
            return x
    return strings(0, 0)

# ================================================================ part A
def fly_a(f):
    """match ball in part A: racket, out of the glass, forehead, over his head towards us"""
    p0 = strings(0, 0); p1 = V((-.05, YT, 1.90)); p2 = V((-.37, -.47, 1.20)); p3 = V((-.24, 3.46, 2.52))
    if f < A_HIT: q = strings(1, 0); u = max(0, (f - (A_HIT - 15)) / 15); x = q.lerp(p0, u); x.z += 4 * .36 * u * (1 - u); return x
    if f < A_OUT: return p0.lerp(p1, (f - A_HIT) / (A_OUT - A_HIT))
    if f <= A_BONK: u = (f - A_OUT) / (A_BONK - A_OUT); return p1.lerp(p2, u) + V((0, 0, 4 * .13 * u * (1 - u)))
    u = (f - A_BONK) / 14; return p2.lerp(p3, u) + V((0, 0, 4 * .30 * u * (1 - u)))
def part_a(f):
    FX, FY = -.33, -.17; FAN.at(FX, FY, 6, -.09); GR.at(.355, -.13, -8, -.09); sq = 1.0
    # --- the two balls
    cmp_ = ss((f - A_WHITE) / 3) * (1 - ss((f - A_TOSS + 5) / 4)); w = math.sin((f - A_WHITE) * .42) * cmp_; tw = .008 * math.sin(f * .13)
    yc = key(f, ((0, V((-.03, -1.40, .93))), (8, V((-.04, -1.34, .92))), (18, V((-.06, -1.12, .90))), (28, V((-.12, -.76, .91))), (38, V((-.11, -.76, .88))), (A_WHITE - 2, V((-.02, -.72, .80))), (A_TOSS - 2, V((-.02, -.72, .80))), (A_TOSS + 11, V((-.22, -.44, .66))))) + V((0, 0, tw + .045 * w))
    yh = yc.copy(); hp = (f - A_HOP) / 10; hp = max(0, min(1, hp)); yc.z += 4 * .11 * hp * (1 - hp)      # little toss and catch
    pk = math.exp(-max(0, f - A_POKE) / 4) * math.cos((f - A_POKE) * 1.1) * (f >= A_POKE); yc.x -= .030 * pk; YB_.location = yc; YB_.scale = (1 - .16 * pk, 1 + .07 * pk, 1 + .09 * pk); YB_.rotation_euler = (.35 + .10 * math.sin(f * .10), .25 + .25 * ss((f - A_POKE) / 14) + .10 * w, .5 + .012 * f + .5 * ss((f - 8) / 20)); YB_.rotation_euler.x -= math.tau * hp
    rest = V((-.60, -.24, SEAT + RB - .012)); up = V((-.44, -.72, .80)); wind = V((-.58, -.30, .98))
    if f <= A_TOSS: wc = key(f, ((A_GRABW, rest), (A_GRABW + 5, V((-.60, -.54, .78))), (A_WHITE, up), (A_TOSS - 5, up), (A_TOSS - 1, V((-.52, -.56, .74))), (A_TOSS, V((-.54, -.48, .82))))) - V((0, 0, .045 * w))
    else:
        t = f - A_TOSS; p, q = V((-.54, -.48, .82)), V((-.92, 1.20, RB)); n = 15
        if t <= n: u = t / n; wc = p.lerp(q, u); wc.z += 4 * .74 * u * (1 - u)
        else: u = min(1, (t - n) / 13); wc = q.lerp(V((-.80, 1.62, RB)), u); wc.z += 4 * .26 * u * (1 - u); u2 = max(0, min(1, (t - n - 13) / 9)); wc = wc.lerp(V((-.76, 1.72, RB)), u2) + V((0, 0, 4 * .05 * u2 * (1 - u2)))
    WB.location = wc; WB.rotation_euler = (.6 + .28 * max(0, f - A_TOSS) + .1 * w, -.4 + .3 * ss((f - A_GRABW) / 10), .2)
    # --- fan
    hl = grip(yh, (.80, .25, -.62), RB); two = grip(yh, (-.80, .25, -.62), RB); wh = grip(wc if f <= A_TOSS else V((-.54, -.48, .82)), (-.72, .30, -.62), RB); after = key(f, ((A_TOSS, grip(V((-.54, -.48, .82)), (-.72, .30, -.62), RB)), (A_TOSS + 4, V((-.72, -.02, 1.12))), (A_TOSS + 12, V((-.60, -.36, .60)))))
    hr = key(f, ((A_GRABW - 8, two), (A_GRABW, grip(rest, (-.72, .30, -.62), RB)))) if f < A_GRABW else wh if f <= A_TOSS else after
    bk = f - A_BONK; FAN.yaw += 1.35 * ss((bk - 1) / 6)          # after the bonk the whole fan spins round, not just the neck
    if bk >= 0: s = ss((bk + 1) / 4); hl = hl.lerp(W3(FAN, (.42, -.10, 1.02)), s); hr = hr.lerp(W3(FAN, (-.44, -.08, 1.02 + .05 * math.sin(f * .9))), s)
    ln = key(f, ((0, .20), (28, .17), (A_GRABW, .10), (A_WHITE, .12), (A_TOSS + 8, .02)))
    if f < A_GRABW - 6: hd = dict(head_yaw=.16 + .05 * math.sin(f * .11), head_nod=.13 - .05 * ss(f / 26) - .22 * math.sin(math.pi * hp), head_tilt=.05 * math.sin(f * .16)); ex, lk = "tn_cross", 0
    elif f < A_WHITE - 1: hd = dict(aim_head(FAN, wc, .55), head_tilt=-.08); ex, lk = "tn_down", -1
    elif f < A_TOSS - 3: hd = dict(head_yaw=.10 - .30 * w, head_nod=.12, head_tilt=.14 * w); ex, lk = "confused" if f < A_WHITE + 3 else "tn_down", -1 if w > .25 else 1 if w < -.25 else 0
    elif f < A_BONK: s = ss((f - A_TOSS) / 9); hd = dict(head_yaw=lerp(.1, .16, s), head_nod=lerp(.05, -.20, s), head_tilt=.10 * bump(f, A_TOSS + 3, 5)); ex, lk = ("smug" if f < A_SW1 else "tn_awe"), 0
    else: s = ss((bk - 1) / 6); hd = dict(head_yaw=lerp(.16, 1.30, s) + .16 * math.sin(bk * .6) * s, head_nod=-.20 - .45 * math.exp(-bk / 2.5) * min(1, bk) + .10 * s, head_tilt=.13 * math.sin(bk * .7) * s); ex, lk = "tn_dizzy", 0; ln = -.06 * s
    act(FAN, f, ex, hl, hr, legs=SITL if bk < 0 else tuple(V(p) + V((0, -.10, .22)) * ss(bk / 3) * (1 if i else .7) for i, p in enumerate(SITL)), look=lk, nb=f < 14 or bk >= 0, lean=ln, bob=.10 * ss((f - A_BONK) / 5), **hd)
    orbit(head(FAN) + V((0, .05, .30)), f, ss((bk - 1) / 3) if bk >= 0 else 0)
    # --- granny
    GR.yaw -= .85 * ss((f - A_BONK) / 5)
    pr = grip(yc, (.93, -.10, .38), RB); lapR = W3(GR, (-.17, -.24, .68)); fing = key(f, ((A_POKE - 13, lapR), (A_POKE - 4, pr + V((.10, .02, .04))), (A_POKE, pr), (A_POKE + 3, pr + V((.05, 0, .03))), (A_POKE + 11, lapR)))
    lapL = W3(GR, (.20, -.26, .70)); clk = W3(GR, (.30, -.44, 1.03)); rl = key(f, ((A_CLICK - 9, lapL), (A_CLICK - 2, clk), (A_CLICK, clk + V((0, -.07, -.03))), (A_CLICK + 3, clk), (A_BONK, clk), (A_BONK + 4, W3(GR, (.40, -.10, 1.10)))))
    if f < A_TOSS: tgt = yc if f < A_GRABW else yc.lerp(wc, .5 + .5 * math.sin((f - A_WHITE) * .42)); hd = dict(aim_head(GR, tgt, .62), head_tilt=.05 * math.sin(f * .12 + 2)); ex, lk = ("tn_awe" if A_POKE - 2 < f < A_POKE + 8 else "smile" if f < A_WHITE else "confused"), -1
    elif f < A_BONK + 1: hd = dict(head_yaw=-.10, head_nod=-.12); ex, lk = "smile", 0
    else: s = ss((f - A_BONK) / 5); hd = dict(head_yaw=lerp(-.1, -1.2, s), head_nod=-.05); ex, lk = "shock", -1
    act(GR, f, ex, rl, fing if f < A_BONK else lapR.lerp(W3(GR, (-.36, -.12, 1.10)), ss((f - A_BONK) / 4)), legs=SITL, look=lk, lean=.10 * (1 - ss((f - A_TOSS) / 8)), bob=.06 * ss((f - A_BONK - 1) / 5), nb=f < 14, **hd)
    h = GR.ch.hand_world("L"); RMT.location = h; RMT.rotation_euler = (lerp(.5, 1.45, ss((f - A_CLICK + 9) / 7)), 0, GR.yaw)
    # --- TV
    on = f >= A_CLICK; OFF.hide_render = on; FLASH.hide_render = not (on and f < A_CLICK + 2); FLASH.scale = (1, 1, 1 if f > A_CLICK else .08)
    tvplayer(0, f, (A_HIT,)); tvplayer(1, f, (A_HIT - 15,)); THB.location = (0, 0, -9)
    m = fly_a(f); MB_.location = m; v = m - fly_a(f - 1); k = min(.30, v.length * .5) if f > A_HIT else 0; bn = 1 - ss(abs(f - A_BONK) / 1.5); MB_.scale = (1 + .20 * bn, 1 + k * .5 - .38 * bn, 1 + .20 * bn); MB_.rotation_euler = (f * .55, f * .2, 0); trail(m, fly_a(max(A_HIT if f < A_BONK else A_BONK, f - 2.2)), RM) if f > A_HIT else trail(m, m, RM)
    for i, o in enumerate(PIX):
        u = (f - A_OUT) / 11
        if not 0 <= u < 1: o.location = (0, 0, -9); continue
        a = i * 2.4; e = eo(u, 2.2); o.location = V((-.05, YT + .05, 1.90)) + V((math.cos(a) * (.22 + .55 * e), .15 + 1.1 * e * (.5 + .5 * ((i * 7) % 5) / 5), math.sin(a) * (.18 + .42 * e) - .5 * u * u)); s = (1 - u) ** .7 * (.7 + .6 * ((i * 3) % 4) / 4); o.scale = (s,) * 3; o.rotation_euler = (u * 4 + i, u * 3, i)
    # --- popcorn, cat
    t = max(0, f - A_BONK - 1); bp = V((.035, -.16, SEAT)); BWL.location = bp + V((.004 * t, .0, .055 * t - .5 * .0085 * t * t if t else 0)); BWL.rotation_euler = (.12 * t, -.08 * t, 0)
    for o, p, v_, sp in CORN: o.location = bp + p + v_ * t - V((0, 0, .5 * GRAV * t * t)); o.rotation_euler = (sp * t, sp * 2 * t + p.x * 20, sp * 10)
    swish = .05 * math.sin(f * .10); hang = [V((.17, .02, .09)), V((.24, .07, .10)), V((.27, .145, .03)), V((.27 + swish * .4, .165, -.12)), V((.27 + swish, .165, -.25)), V((.27 + 1.8 * swish, .165, -.33))]
    if f < A_BONK + 1: pe = ss((f - A_POKE) / 3) * (1 - ss((f - A_POKE - 14) / 4)); CAT.pose(CPOS, awake=pe > .5, look=(.15, .10 - .05 * pe), breath=.04 * math.sin(f * .11), tail=hang, pupil=(-.5, -.6))
    else: t = f - A_BONK; u = t / 14; s = ss(t / 5); CAT.pose(CPOS + V((.06 * s, .10 * s, .135 * t - .5 * GRAV * t * t)), yaw=math.pi * s, awake=1, stretch=ss(t / 3), roll=.12 * math.sin(t * .9), look=(0, -.1), tail=[V((.17 + .02 * i, .01, .10 + .07 * i)) for i in range(6)], tr=.024 + .012 * ss(t / 3))
    couch_face(0, 0, 0, 0); g = fly_a(f + 1); dy = key(f, ((A_HIT, .55), (A_OUT, .10), (A_BONK, -.15), (A_BONK + 5, -.95)), ss) if f >= A_HIT else 1.0 * math.tanh(1.6 * g.x); DOG.pose(f, dy, -.12 - .30 * bump(f, A_BONK + 6, 7), bump(f, A_BONK + 4, 5))

# ================================================================ the couch comes alive
def couch_face(op, smile, w, happy, sink=0.0, puff=0.0):
    MO.o.hide_render = w <= .01
    if w > .01: MO.set(op, smile, w)
    for i, (e, l) in enumerate(zip(EYES, LIDS)):
        e.scale = (1 + .9 * op * 6, 1, max(.12, (1 + .9 * op * 6) * (1 - happy * 1.0))); h = happy > .8; [setattr(q, "hide_render", h) for q in e.children_recursive]; l.hide(not h)
        if h: M_ = MBACK.matrix_world; c = (i * 2 - 1) * .092; l.set([M_ @ V((c + .045 * math.cos(t), mb_front(c + .045 * math.cos(t), .06) - .008, .052 + .038 * math.sin(t))) for t in [math.pi * j / 10 for j in range(11)]], .0095)
    MSEAT.location.z = SEAT - .075 - sink; MSEAT.scale = (1 + .10 * sink * 8, 1, 1 - sink * 2.0); MBACK.scale = (1 + .10 * puff, 1 + .55 * puff, 1 + .03 * puff)

# ================================================================ part B
def fly_b(f):
    sv = V((.31, -2.47, 2.06)); far = V((-.02, -2.6, 1.98))
    if f < B_SERVE: return sv
    if f < B_CUT: return sv.lerp(V((0, 2.1, 2.36)), (f - B_SERVE) / (B_CUT - B_SERVE))
    p, q = V((.10, -2.75, 1.70)), V((0, -.17, SEAT + RM - .03))
    if f <= B_LAND: u = (f - B_CUT) / (B_LAND - B_CUT); u = max(0, u); x = p.lerp(q, u); x.z += 4 * .38 * u * (1 - u); return x
    r = V((0, -.055, .612)); n = B_GULP - 1
    if f <= n: u = (f - B_LAND) / (n - B_LAND); x = q.lerp(r, u); x.z += 4 * .17 * u * (1 - u); return x
    return r.lerp(V((0, .24, .60)), ss((f - n) / 5))
def part_b(f):
    front = f >= B_CUT; FAN.at(-.42, -.13, 5, -.09); GR.at(.42, -.12, -5, -.09); YB_.location = WB.location = (0, 0, -9)
    OFF.hide_render = FLASH.hide_render = True; orbit(V((0, 0, -9)), f, 0)
    for o in PIX: o.location = (0, 0, -9)
    if B_SERVE + 1 <= f < B_CUT:
        for i, o in enumerate(PIX): u = (f - B_SERVE) / 8; a = i * 2.4; e = eo(u, 2.2); o.location = V((0, YT + .05, 1.95)) + V((math.cos(a) * (.35 + .60 * e), .15 + 1.1 * e * (.5 + .5 * ((i * 7) % 5) / 5), math.sin(a) * (.18 + .42 * e))); s = (1 - u) ** .7; o.scale = (s,) * 3; o.rotation_euler = (u * 4 + i, u * 3, i)
    BWL.location = (-.22, TBY + .10, .362); BWL.rotation_euler = (0, 0, 0)
    for o, p, v_, sp in CORN: o.location = BWL.location + p; o.rotation_euler = (sp * 3, p.x * 20, sp * 10)
    # --- TV
    if f < B_CLOSE:
        tvplayer(0, f, B_H[::2]); tvplayer(1, f, B_H[1::2]); m = rally(f); mr = rally(max(f - 2, max([h for h in B_H if h <= f] or [0]))); THB.location = (0, 0, -9)
    else:
        a = PL[1]; a.at(0.0, -2.95, 180, .60); show(False, PL[0], RK[0]); s = key(f, ((B_THUMB - 5, 0.), (B_THUMB, 1.))); b = math.exp(-max(0, f - B_THUMB) / 4) * math.cos((f - B_THUMB) * .9) * (f >= B_THUMB); sv = swing(f, (B_SERVE,)) if f > B_SERVE - 10 else -.35; dn = ss((f - B_SERVE + 11) / 3); up_ = ss((f - B_SERVE + 8) / 3)
        th = W3(a, (.22, -.22, .60)).lerp(W3(a, (.31, -.30, .98 + .05 * b)), s).lerp(W3(a, (.24, -.16, .12)), dn).lerp(W3(a, (.10, -.36, .86)), up_); q = lambda h0, h1, h2: V(h0).lerp(V(h1), sv + 1) if sv < 0 else V(h1).lerp(V(h2), sv)
        d = Matrix.Rotation(a.yaw, 3, "Z") @ q((-.55, .30, .8), (-.02, -.10, 1.0), (.8, -.10, .45)).normalized(); hr = W3(a, q((-.36, .02, .84), (-.30, -.36, .97), (-.02, -.36, .80)))
        act(a, f, "smile" if f < B_THUMB - 2 else "grin", th, hr, bob=.02 * b, head_tilt=.09 * s * (1 - dn), head_nod=.02, nb=True); place_racket(RK[1], a.ch.hand_world("R"), d, V((0, 1, .1))); THB.location = a.ch.hand_world("L"); THB.scale = (1.35 * max(.01, s * (1 - dn)),) * 3; THB.rotation_euler = (0, -.12 + .15 * b, 0)
        m = fly_b(f); mr = fly_b(max(f - 2.2, B_SERVE if f < B_CUT else B_CUT))
        if f < B_SERVE: m = a.ch.hand_world("L") + V((0, .02, .15)) if dn > .95 else V((0, 0, -9)); u = (f - B_SERVE + 5) / 5; m = m.lerp(fly_b(B_SERVE), ss(u)) + V((0, 0, .10 * math.sin(math.pi * max(0, min(1, u))))) if dn > .95 else m; mr = m
    MB_.location = m; ld = f - B_LAND; q = 1 - ss(abs(ld) / 2.2); MB_.scale = (1 + .16 * q,) * 2 + (1 - .26 * q,); MB_.rotation_euler = (-(f - B0) * (.35 if f < B_LAND else .22), .3, .2); big = RBIG if f < B_CLOSE else 1; MB_.scale = MB_.scale * big; trail(m, mr, RM * big) if f < B_CUT and f != B_CLOSE else trail(m, m, RM); MB_.hide_render = False
    show(f < B_GULP + 5, MB_)
    # --- couch
    sink = .030 * math.exp(-max(0, ld) / 3.0) * abs(math.cos(ld * .8)) if ld >= 0 else 0; o_ = key(f, ((B_GULP - 6, 0.), (B_GULP - 1, 1.), (B_GULP + 4, 1.), (B_GULP + 7, 0.))); sm_ = ss((f - B_SMILE) / 5); gl = math.exp(-max(0, f - B_SMILE) / 4) * math.cos((f - B_SMILE) * .8) * (f >= B_SMILE - 1); ch_ = .035 * math.sin((f - B_SMILE) * .55) * sm_ * math.exp(-max(0, f - B_SMILE) / 14)
    couch_face(.140 * o_, lerp(0, .055, sm_), .150 * ss((f - B_GULP + 6) / 4), ss((f - B_SMILE + 2) / 3), sink, .55 * max(0, gl) + ch_)
    # --- fan and granny: heads follow the ball
    if not front:
        g = V((0, YT, TZ)) if f >= B_CLOSE else rally(f + 1.5); g = V((g.x * 1.35, YT, 1.75)); s = ss((f - B_CLOSE + 1) / 5) if f >= B_CLOSE - 1 else 0; g = g.lerp(V((0, YT, 1.8)), s); hop = .05 * bump(f, B_THUMB + 8, 5); ex = "tn_glad"; lk = -1 if g.x < -.4 else 1 if g.x > .4 else 0
        wv = ss((f - B_THUMB - 3) / 5) * (1 - ss((f - B_SERVE + 5) / 5))
        tot = 1.85 * math.tanh(2.4 * rally(min(f, B_CLOSE) + 1.0).x) * (1 - s); hd = []
        for A_ in (FAN, GR): A_.yaw *= 1 - s; tw = turn(A_, tot - A_.yaw * abs(tot) / 1.85, .42); hd.append(tw)
        lapF, lapG = [[W3(A_, (q * .20, -.26, .66)) for q in (1, -1)] for A_ in (FAN, GR)]; hlF, hrG = lapF[0], lapG[1]; hrF = lapF[1].lerp(W3(FAN, (-.36, -.10, 1.24 + .04 * math.sin(f * .7))), wv); hlG = lapG[0].lerp(W3(GR, (.36, -.10, 1.24 + .04 * math.sin(f * .7 + 1))), wv)
        for A_, hl, hr, yw in ((FAN, hlF, hrF, hd[0]), (GR, hlG, hrG, hd[1])): act(A_, f, ex, hl, hr, legs=SITL, look=1 if tot > .5 else -1 if tot < -.5 else 0, head_yaw=yw, head_nod=-.10 - .14 * abs(tot) / 1.85, head_tilt=.06 * (-1 if g.x < 0 else 1) * min(1, abs(g.x)), bob=hop)
    else:
        g = fly_b(min(f + 1, B_GULP + 2)); done = ss((f - B_SMILE - 1) / 5); g = g.lerp(V((0, -.45, .74)), ss((f - B_GULP) / 5)); rc = ss((f - B_CUT - 1) / 5) * (1 - ss((f - B_LAND + 1) / 6)); j = .022 * abs(math.sin((f - B_SMILE) * .30)) * done * math.exp(-max(0, f - B_SMILE) / 22); up = f < B_LAND - 6
        for A_, s, ph in ((FAN, 1, 0), (GR, -1, 1.2)):
            h = aim_head(A_, g, .80 if up else .72, .85, .50); hi = f < B_LAND - 1; e1 = "tn_awe" if up else "tn_down" if f < B_SMILE + 3 else ("grin" if A_ is FAN else "happy"); inn = W3(A_, (s * .24, -.40, .92 + .05 * math.sin(f * .5 + ph))); lap = W3(A_, (s * .19, -.26, .66)); out = W3(A_, (-s * .30, -.36, .96)); lapo = W3(A_, (-s * .20, -.24, .66)); shock = bump(f, B_GULP + 1, 6)
            a_in = lap.lerp(inn, rc).lerp(W3(A_, (s * .16, -.34, .82)), done); a_out = lapo.lerp(out, rc).lerp(W3(A_, (-s * .34, -.22, .88)), shock).lerp(W3(A_, (-s * .10, -.36, .82)), done); hl, hr = (a_in, a_out) if s > 0 else (a_out, a_in); h["head_yaw"] *= lerp(1, .55, done); h["head_nod"] = min(.17, h["head_nod"]); h["head_nod"] = lerp(h["head_nod"], .06, done); act(A_, f, e1, hl, hr, legs=SITL, nb=B_LAND - 8 < f < B_SMILE + 6, look=0 if up and f < B_CUT + 5 else s, lean=lerp(0, .06, rc) - .06 * shock, head_tilt=s * .10 * done + .03 * done * math.sin(f * .16 + ph), bob=j + .012 * shock, **h)
    h = GR.ch.hand_world("L"); RMT.location = (.24, TBY + .16, .385); RMT.rotation_euler = (math.pi / 2, 0, .5)
    # --- cat
    sw = .07 * math.sin(f * .14); tl = [V((.17, .02, .09)), V((.24, .07, .10)), V((.27, .145, .03)), V((.27 + sw * .4, .165, -.12)), V((.27 + sw, .165, -.25)), V((.27 + 1.8 * sw, .165, -.33))]
    g = rally(f + 1.5) if f < B_CLOSE else V((0, YT, 1.8)) if not front else fly_b(min(f, B_GULP)); cp = CPOS + V((.10, 0, 0)) ; hw = cp + V((-.155, -.035, .165)); d = g - hw; dn = ss((f - B_LAND + 5) / 5) if front else 0
    CAT.pose(cp, awake=not (B_SMILE + 5 < f), look=(max(-.9, min(.9, 1.4 * math.atan2(d.x, max(.3, -d.y)))) * (1 - .8 * dn), lerp(-.10, .50, dn) - .30 * ss((f - B_SMILE - 2) / 4)), breath=.03 * math.sin(f * .11), tail=tl, pupil=(0, -.7 * dn))
    if not front: DOG.pose(f, 1.05 * math.tanh(2.0 * rally(min(f, B_CLOSE) + 2.0).x) * (1 - ss((f - B_CLOSE + 1) / 6)), -.14, .6 * bump(f, B_THUMB + 6, 6) + bump(f, B_SERVE + 4, 5), .10 + .06 * ss((f - B_THUMB) / 6))

# ================================================================ camera
def cam_a(f):
    """azimuth 0 = in front of the couch, 180 = behind it"""
    s = ss((f - A_SW0) / (A_SW1 - A_SW0)); az = DEG(lerp(lerp(1.5, -2.5, min(1, f / 70)), 180, s)); R = key(f, ((0, 2.96), (A_POKE, 2.94), (A_WHITE - 7, 3.34), (A_SW0, 3.28))) if f <= A_SW0 else lerp(3.28, 3.98, s) - .70 * math.sin(math.pi * s) ** 1.0; R -= .008 * max(0, f - A_SW1)
    x0 = key(f, ((0, .025), (A_POKE, .015), (A_WHITE - 6, -.06), (A_SW0, -.05))) * (1 - s); z = lerp(key(f, ((0, 1.46), (A_WHITE, 1.52))), 2.62, s); look = V((x0, -.25, key(f, ((0, .84), (A_POKE, .86), (A_WHITE, .90))))).lerp(V((0, -.80, .80)), s); p = V((x0 + math.sin(az) * R, -math.cos(az) * R - .0, z)); return p, look, 45, -.8 * (1 - s) + .6 * s, head(FAN) if s < .5 else V((0, -.9, 1.3)), lerp(3.4, 9, s)
def cam_b(f):
    if f < B_CUT: u = (f - B0) / (B_CUT - B0); return V((lerp(.05, -.05, u), lerp(3.88, 3.72, u), 2.62)), V((0, -.80, .80)), 45, lerp(.6, -.4, u), V((0, -1.2, 1.3)), 9
    u = eo((f - B_CUT) / (B1 + 18 - B_CUT), 1.8); return V((lerp(.10, -.03, u), lerp(-3.42, -3.16, u), lerp(1.62, 1.52, u))), V((0, 0, lerp(.92, .79, u))), 45, lerp(-.7, .5, u), V((0, -.1, .9)), 4.0
KICKS += [(A_POKE, .25), (A_OUT, .5), (A_BONK, 1.2), (B_SERVE + 2, .4), (B_LAND, .35), (B_SMILE, .3)]
def anim(f):
    show(True, *PL, *RK, THB); (part_a if f < 500 else part_b)(f)
    p, t, fov, roll, foc, fs = (cam_a if f < 500 else cam_b)(f); a = sum(kick(f, *q) for q in KICKS); t = t + V((.012, 0, .018)) * a * (t - p).length * .35; T.aim(cam, p, t, roll=D2(roll + a * .4), lens=LENS(fov), focus=(V(foc) - p).length, fstop=fs)
    tv = p.y > YT + .15 and (f >= A_SW0 if f < 500 else f < B_CUT); hb = p.y > 1.2
    for o in G_TV + G_REAR: o.hide_render = not tv
    for o in G_BACK: o.hide_render = hb
    if not tv: show(False, *PL, *RK, THB); OFF.hide_render = FLASH.hide_render = True
    s = ss((f - A_SW0) / (A_SW1 - A_SW0)) if f < 500 else (1 if f < B_CUT else 0); light(DEG(lerp(36, 150, s))); bpy.context.view_layer.update()
if __name__ == "__main__": run(anim, soft=SOFT)
