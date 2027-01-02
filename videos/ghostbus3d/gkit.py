# Bus stop Short in the Blender look: robes that sit, the old lady and her coat, nurses, the bus man, the stop, the bus, painted portraits. Import after setting BLIGHT (autumn | home | ward).
import os, sys, importlib.util as _iu
_GH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_GH, "..", "barber3d"))
if len(sys.argv) > 2: os.environ['BSCALE'] = sys.argv[3] if len(sys.argv) > 3 else '1.0'
import look as _LK5
_LK5.PRESETS["autumn"] = dict(top="#4a86d8", mid="#9cc4ea", hor="#ffe2a8", gnd="#b88a58", sun=(.66, .62, -.50), col="#ffe0a8", tint=(1.09, .98, .82), k=1.)
_LK5.PRESETS["home"] = dict(top="#2a2a5a", mid="#3a3a7a", hor="#5a5090", gnd="#3a3050", sun=(.50, .74, -.62), col="#ffeccc", tint=(1.06, .99, .90), k=1.)
_LK5.PRESETS["ward"] = dict(top="#2a2a5a", mid="#3a3a7a", hor="#5a5090", gnd="#3a3050", sun=(-.46, .74, -.62), col="#fff0dc", tint=(1.05, 1., .93), k=1.)
_sp5 = _iu.spec_from_file_location("wdkit", os.path.join(_GH, "..", "weddingdress3d", "wkit.py")); WK = _iu.module_from_spec(_sp5); sys.modules["wdkit"] = WK; _sp5.loader.exec_module(WK)
globals().update({k: v for k, v in vars(WK).items() if not k.startswith("__") and k not in ("_WH", "_iu", "_sp4", "_sp5")})
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from cast3d import _em, _hull
CK = sys.modules['coinkit']; N = 1338; O_ = (0, 0, 0)
def gm(n, c, **k): return soft("gb_" + n, c, **{**dict(shade=(.62, .54, .78), lo=0., hi=1.2), **k})
def gt(n, p, sh=SH, **k): return T.toon("gb_" + n, "#ffffff", tex=p, shadow=sh, **k)
def itex(name, size, fn):
    """texture painted on an image (fn gets image and pen)"""
    p = os.path.join(P.OUT, name + ".png"); im = Image.new("RGB", size, "#ffffff"); fn(im, ImageDraw.Draw(im)); im.save(p); return p
def talk(f, a, b, t0, t1, step=4): return a if not t0 <= f <= t1 else (b if int((f - t0) // step) % 2 == 0 else a)
def mixp(a, b, k): return tuple(V(a).lerp(V(b), k))
# ================================================================ robes: a coat, a tunic; standing or sitting
def sitbend(G, k, z0=.60, seat=None):
    """folds everything below the hips forward, k 0 stands .. 1 sits; seat = height (own space) of the bench"""
    if k <= 0: return G
    y, z = G[..., 1], G[..., 2]; s = np.maximum(z0 - z, 0); th1 = 1.42 * k; L = .11; th = th1 * np.minimum(s / L, 1); a = th1 / L; inn = np.minimum(s, L); cy = -(1 - np.cos(a * inn)) / a - np.maximum(s - L, 0) * math.sin(th1); cz = -np.sin(a * inn) / a - np.maximum(s - L, 0) * math.cos(th1)
    q = y * (1 - .52 * k * np.minimum(s / L, 1)); on = s > 0; Y = np.where(on, cy + q * np.cos(th), y); Z = np.where(on, z0 + cz - q * np.sin(th), z)
    if seat is not None: Z = np.maximum(Z, lerp(-1, seat, k))
    return np.stack([G[..., 0], Y, Z], -1)
class Robe:
    """cloth round the body. open_ = a coat with a front edge. hem / R = length and width"""
    def __init__(s, ch, name, mats, hem=.40, R=.55, top=.868, open_=False, nu=60, nv=20, rows=None, amp=.018, pleat=7, grow=0., ol=.010):
        s.ch, s.hem, s.R, s.top, s.op, s.amp, s.pl, s.gr = ch, hem, R, top, open_, amp, pleat, grow; s.g = Skin(name, nu, nv, mats, closed=not open_, par=ch.root, ol=ol, t=.012)
        if rows: mi = np.zeros((nv - 1, nu - 1 if open_ else nu), int); [mi.__setitem__(slice(a, b), m) for a, b, m in rows]; s.g.paint(mi)
        s.col = np.zeros(nv)
        s.pose()
    def pts(s, gap=0., lean=0., sway=(0., 0.), twist=0., flare=0., mis=0., sit=0., seat=None, hem=None, bench=None):
        """gap 0 closed (edges overlap) .. 1 hangs open at the back; mis = one button wrong: one edge higher than the other"""
        nu, nv = s.g.nu, s.g.nv; ang = None
        if s.op: a0 = lerp(-.13, 1.15, gap); ang = D2(-90) - a0 - (math.tau - 2 * a0) * np.linspace(0, 1, nu)          # clockwise from the front, so the outside is outside
        G = gown_pts(nu, nv, top=s.top, hem=hem or s.hem, R=s.R, grow=s.gr, ang=ang, pleat=s.pl, amp=s.amp, twist=twist, flare=flare, sway=sway, lean=0.)
        v = np.linspace(0, 1, nv)
        if s.op:
            u = np.linspace(-1, 1, nu)[None]; G[..., 2] += mis * u * np.minimum(1, .35 + v[:, None]); lift = .016 * np.clip((u - .80) / .2, 0, 1) * (1 - gap); r = np.hypot(G[..., 0], G[..., 1]); G[..., 0] *= 1 + lift / r; G[..., 1] *= 1 + lift / r
        r = np.hypot(G[..., 0], G[..., 1]); k = 1 + s.col[:, None] / r; G[..., 0] *= k; G[..., 1] *= k
        G = sitbend(G, sit, .60, seat)
        if bench: q = np.clip((G[..., 1] - bench[0] + .07) / .07, 0, 1); q = q * q * (3 - 2 * q); low = lerp(-1., bench[1], q) if False else bench[1] - (1 - q) * .5; G[..., 2] = np.maximum(G[..., 2], np.where(q > 0, low, -9))        # nothing hangs through the bench
        up = np.maximum(G[..., 2] - .60, 0); G[..., 1] -= up * math.tan(lean); return G
    def pose(s, **k): s.g.set(s.pts(**k))
    def set(s, G): s.g.set(G)
    def vis(s, on): s.g.vis(on)
# ================================================================ things in hands
def handbag(n="hbag", col="#1f9a9a"):
    """handbag, root = the grip of its handle"""
    e = _em(n); m = gm("bag" + col[1:], col, gloss=.4); g = GOLDM; blob(n + "b", [((0, 0, -.215), (.115, .055, .070), O_), ((0, 0, -.185), (.095, .048, .060), O_)], m, .009, e)
    tubeobj(n + "h", [V((.070 * math.cos(math.pi * i / 12), 0, -.145 + .140 * math.sin(math.pi * i / 12) ** .8)) for i in range(13)], .011, m, .006, e, 10); hb(n + "c", .185, .120 - .010, .016, (0, 0, -.160), g, .005, .005, e); ell_(n + "k", (.017, .017, .017), (0, -.062, -.150), g, .005, e, None, 14, 10); return e
def cane(n="cane", L=.60):
    """walking stick, root = grip on top, foot L below"""
    e = _em(n); m = gm("cane", "#8a4a2a", gloss=.4); tubeobj(n + "a", [V((0, 0, -L)), V((0, 0, -.05)), V((0, -.006, -.018)), V((0, -.028, .002)), V((0, -.060, .004)), V((0, -.085, -.014))], .014, m, .007, e, 10); hrod(n + "f", V((0, 0, -L)), V((0, 0, -L + .05)), .018, INKT, .004, e); return e
def mug(n, col="#e8483a"):
    e = _em(n); m = gm("mug" + col[1:], col, gloss=.4); lth(n + "b", [(0, 0), (.042, 0), (.050, .015), (.050, .090), (.042, .090), (.038, .070), (0, .070)], m, (0, 0, 0), .006, e, 28); tubeobj(n + "h", [V((.046 + .030 * math.sin(math.pi * i / 8), 0, .070 - .050 * i / 8)) for i in range(9)], .008, m, .005, e, 8); lth(n + "l", [(0, .071), (.040, .071), (.040, .075), (0, .075)], gm("coff", "#6a3a20"), (0, 0, 0), 0, e, 24); return e
def cap_n(ch):
    """small white nurse's cap with a heart"""
    m = gm("ncap", "#ffffff", shade=(.80, .80, .95)); z = RZ * .74; o = grid_obj(ch.name + "_nc", [[V((RX * r * math.sin(a), -RY * r * math.cos(a) * .98 + .01, z + h + .05 * math.cos(a * 1.1))) for a in np.linspace(-1.05, 1.05, 21)] for r, h in ((.74, .02), (.84, .115))], m, ol=.007, par=ch.head, two=.014); e = heart(ch.name + "_nh", "#ff4f6a"); e.parent = ch.head; e.scale = (.62,) * 3; e.location = (0, -RY * .80, z + .115); e.rotation_euler = (.12, 0, 0); return o
# ================================================================ cast (same clothes in every scene)
class Lady(Act):
    """Rosa: berry coat (one button wrong), mustard hat, white curls, teal handbag"""
    co = None; dr = None
    def dress(s, lean=0., sway=(0., 0.), sit=0., seat=None, mis=.030, gap=0., coat=True, flare=0., bench=None):
        s.dr.pose(lean=lean, sway=sway, sit=sit, seat=None if seat is None else seat + .014, bench=bench and (bench[0], bench[1] + .014))
        if coat: s.co.pose(lean=lean, sway=sway, sit=sit, seat=seat, mis=mis, gap=gap, flare=flare, bench=bench)
        s.buttons_(gap, mis)
    def buttons_(s, gap=0., mis=.03):
        for i, b in enumerate(s.bt): p, n = s.co.g.at(.965, (.24, .42, .60)[i], .010); b.location = p; b.rotation_euler = n.to_track_quat("-Y", "Z").to_euler()
def lady(name="ro", seed=5, coat=True):
    a = Lady(Char(name, shirt="#8f7fd8", hair="#efeaf4", hair_style="none"), seed); c = a.ch; h = "#f1edf6"; shell_hat(c, "hr", h, .60, -.80, -.25, 1.07, (), .15); m = gm("whair", h, shade=(.76, .74, .92), gloss=.2)
    for s in (-1, 1): blob(f"{name}_hc{s}", [((s * RX * 1.00, .00, .035), (.050, .060, .050), O_), ((s * RX * 1.05, .015, -.040), (.055, .062, .052), O_), ((s * RX * .97, .02, -.105), (.046, .055, .042), O_)], m, .010, c.head)
    ell_(name + "_kn", (.105, .080, .090), (0, .19, -.02), m, .010, c.head); felt_hat(c, "#ffb82e", "#b8285a", brim=1.36, feather="#2fa89a")
    b = ell_(name + "_hfl", (.036, .024, .036), (-RX * .70, -RY * .72, RZ * .62), gm("hfl", "#e8386a"), .007, c.head, None, 16, 12)
    a.dr = Robe(c, name + "_dr", [gm("dress", "#8f7fd8"), gm("dressh", "#fff0d8")], hem=.33, R=.40, top=.858, rows=[(17, 19, 1)], grow=-.004)
    a.co = Robe(c, name + "_co", [gm("coat", "#e0315f", shade=(.60, .42, .68)), gm("coatc", "#fff0dc", shade=(.78, .72, .90))], hem=.285, R=.62, top=.885, open_=True, rows=[(0, 3, 1)], grow=.022, nv=24, ol=.0105); a.co.col[:4] = (-.010, .030, .040, .012)
    a.bt = [ell_(f"{name}_bt{i}", (.022, .012, .022), O_, GOLDM, .005, c.root, None, 16, 10) for i in range(3)]; a.pose(0); a.dress(); scaled(a, .94)
    if not coat: a.co.vis(False); [vis(q, False) for q in a.bt]
    return a
class Staff(Act):
    ro = None
    def dress(s, **k): s.ro.pose(**k)
def nurse(name="na", k=0, seed=7):
    """0 = Anna with the auburn bun (she has the idea), 1 = dark-haired Ben, 2 = blonde Lena"""
    hair, st = (("#b8502a", "bun"), ("#33262e", "mop"), ("#f0b84a", "part"))[k]; a = Staff(Char(name, shirt="#2fb8b0", hair=hair, hair_style="mop" if st != "part" else "none"), seed + 4 * k)
    if st == "bun": bun(a.ch, hair)
    if st == "part": parted(a.ch, hair)
    if k != 1: cap_n(a.ch)
    a.ro = Robe(a.ch, name + "_ro", [gm("tun", "#2fb8b0", shade=(.52, .56, .78)), gm("tunh", "#ffffff", shade=(.80, .80, .95))], hem=.36 if k != 1 else .45, R=.42 if k != 1 else .22, top=.862, rows=[(0, 2, 1), (18, 19, 1)], grow=.004, amp=.010)
    fr = _tor(a.ch); hb(name + "_bdg", .050, .012, .034, (.060, fr(.060, .05) - .022, .05), gm("bdg", "#ffffff"), .004, .005, a.ch.torso); q = heart(name + "_hrt", "#ff4f6a"); q.parent = a.ch.torso; q.scale = (.34,) * 3; q.location = (.060, fr(.060, .05) - .030, .05); a.pose(0); a.dress(); return a
def oldman(name="om", seed=12):
    """the other one who waits: moss-green jacket, brown hat, grey moustache, stick"""
    a = Act(Char(name, shirt="#4f8a4a", hair="#cfc9d6", hair_style="none"), seed); shell_hat(a.ch, "hr", "#dcd7e4", .50, -.60, -.05, 1.05, (), .1); felt_hat(a.ch, "#9a5a34", "#ffd23f"); moust(a.ch, "#dcd7e4", 1.05); tie(a.ch, "#ffb52e", bow=True); buttons(a.ch); return a
def busman(name="bm", seed=9):
    a = Act(Char(name, shirt="#2f5fc8", hair="#5a3526", hair_style="none"), seed); shell_hat(a.ch, "hr", "#5a3526", .45, -.45, -.02, 1.045, (), .1); peak_cap(a.ch, "#2f5fc8", "#ffd23f", "#1f2f6a", brass=False); moust(a.ch, "#5a3526", .95); tie(a.ch, "#ffd23f"); buttons(a.ch) if False else None; return a
def resident(i, name, seed=4):
    c, h, k = (("#ff8a3a", "#f1edf6", "beard"), ("#3f8fe0", "#d9d4e2", "updo"), ("#e8b02e", "#e6e0ec", "bun"))[i]; a = Act(Char(name, shirt=c, hair=h, hair_style="none"), seed + 5 * i)
    if k == "beard": shell_hat(a.ch, "hr", h, .56, -.62, -.12, 1.04, (), .1); beard(a.ch, h); braces_(a.ch)
    else: parted(a.ch, h, bunz=None); ell_(name + "_kn", (.10, .09, .085), (0, .05, RZ * 1.16), gm("hrk" + h[1:], h), .011, a.ch.head)
    if k == "updo": _gls(a.ch)
    return a
def braces_(ch):
    fr = _tor(ch)
    for s in (-1, 1): q = patch(f"{ch.name}_br{s}", [(s * .062 - .012, s * .062 + .012, z) for z in (.165, .10, .03, -.05, -.10)], fr, .008, gm("brc", "#8a3a4a"), n=3); q.parent = ch.torso; _hull(q, .004, taper=0)
def _gls(ch, col="#7a3f8f"):
    m = T.flat("gls" + col[1:], col); bv = _bvh(); y = -RY * 1.02
    for s in (-1, 1): q = torus(f"{ch.name}_gl{s}", .070, .0085, (s * .072 + .004, y - .014, -.002), X90, m, c="noline", seg=32, rs=8); q.parent = ch.head; q.visible_shadow = False
def sitat(a, f, x, y, yaw, seat, k=1., foot=.30, z=0., **p):
    """sits (k=1) on something whose top is at world height seat, or on the way down to it; feet stay on the ground z. Returns the height of the seat in the sitter's own space (for the robe)"""
    q = a.ch.scale; dz = (seat + .012 - z - .56 * q) * k; a.at(x, y, yaw, z + dz); ft = -dz / q; p.setdefault("legs", ((.085, -foot * k, ft), (-.085, -foot * k, ft))); a.pose(f, **p); return (seat - z - dz) / q
# ================================================================ painted portraits
FD = os.path.join(_GH, "../barber3d/faces")
def portrait(im, cx, cy, W_, face, hair, shirt, style="mop", look=1):
    """one bean-head person painted flat: head width W_, middle of the head at cx, cy"""
    d = ImageDraw.Draw(im); I = "#241726"; o = W_ * .035; H_ = W_ * .93; b = W_ * .29
    d.line((cx, cy, cx, cy + W_ * 1.2), fill=I, width=int(o * 2)); d.rounded_rectangle((cx - b - o, cy + H_ * .40, cx + b + o, cy + W_ * 1.7), W_ * .28, fill=I); d.rounded_rectangle((cx - b, cy + H_ * .40, cx + b, cy + W_ * 1.7), W_ * .26, fill=shirt)
    if style in ("tails", "long"):
        for s in (-1, 1): x = cx + s * W_ * (.60 if style == "tails" else .48); r = W_ * .17; d.ellipse((x - r - o, cy - r * .6 - o, x + r + o, cy + r * 1.9 + o), fill=I); d.ellipse((x - r, cy - r * .6, x + r, cy + r * 1.9), fill=hair)
    if style == "bun": r = W_ * .19; d.ellipse((cx - r - o, cy - H_ * .74 - o, cx + r + o, cy - H_ * .74 + 2 * r + o), fill=I); d.ellipse((cx - r, cy - H_ * .74, cx + r, cy - H_ * .74 + 2 * r), fill=hair)
    d.ellipse((cx - W_ / 2 - o, cy - H_ / 2 - o, cx + W_ / 2 + o, cy + H_ / 2 + o), fill=I); d.ellipse((cx - W_ / 2, cy - H_ / 2, cx + W_ / 2, cy + H_ / 2), fill="#fbf8f4")
    fc = Image.open(f"{FD}/{face}_0_{look}.png").convert("RGBA").resize((int(W_), int(H_)), Image.LANCZOS); im.paste(fc, (int(cx - W_ / 2), int(cy - H_ / 2)), fc)
    def cap(k, e, c):
        A_ = [(cx + (W_ / 2 * k + e) * math.cos(D2(a)), cy - (H_ / 2 * k + e) * math.sin(D2(a))) for a in range(-4, 185, 4)]; n = 6; Z = []
        for i in range(n * 2 + 1): x = cx - W_ / 2 * k * (1 - i / n); Z.append((x, cy - H_ * (.14 + .20 * math.sin(math.pi * i / (2 * n))) + (H_ * .06 if i % 2 else 0) + e))
        d.polygon(A_ + Z, fill=c)
    cap(1.05, o, I); cap(1.05, 0, hair)
GREY = "#c9c4d4"
def famtex(kind):
    """the family pictures: 'kids' two small children, 'teens', 'wed', 'grey' the same two with grey hair, 'mum' a young mother with two babies"""
    def fn(im, d):
        w, h = im.size; bg = {"kids": ("#8fdcf6", "#7ac85a"), "teens": ("#ffd98a", "#ff9a5a"), "mum": ("#ffc8d8", "#e88aa8"), "mid": ("#ffc2d0", "#8ac86a"), "grey": ("#a8d8f0", "#e0a24a")}[kind]; d.rectangle((0, 0, w, h), fill=bg[0]); d.ellipse((-w * .3, h * .66, w * 1.3, h * 1.8), fill=bg[1])
        if kind in ("kids", "grey"): d.ellipse((w * .70, h * .05, w * .92, h * .05 + w * .22), fill="#fff0a0")
        if kind == "kids": portrait(im, w * .28, h * .54, w * .40, "bs_want", "#c8642a", "#ff5a4a", "tails"); portrait(im, w * .73, h * .60, w * .40, "grin", "#6a3a24", "#3f8fe0")
        elif kind == "teens": portrait(im, w * .28, h * .50, w * .40, "smile", "#c8642a", "#ff5a4a", "long"); portrait(im, w * .73, h * .47, w * .40, "smug", "#6a3a24", "#3f8fe0")
        elif kind == "mid": portrait(im, w * .28, h * .50, w * .40, "dl_wink", "#c8642a", "#ff5a4a", "bun"); portrait(im, w * .73, h * .47, w * .40, "happy", "#6a3a24", "#3f8fe0"); gd = ImageDraw.Draw(im); [gd.ellipse((w * .73 + q * w * .056 - w * .056, h * .47 - w * .044, w * .73 + q * w * .056 + w * .056, h * .47 + w * .046), outline="#5a3a7a", width=max(3, int(w * .010))) for q in (-1, 1)]
        elif kind == "grey": portrait(im, w * .28, h * .50, w * .40, "happy", GREY, "#ff5a4a", "bun"); portrait(im, w * .73, h * .47, w * .40, "smile", GREY, "#3f8fe0"); fd = ImageDraw.Draw(im); [fd.ellipse((w * .73 + s * w * .056 - w * .056, h * .47 - w * .044, w * .73 + s * w * .056 + w * .056, h * .47 + w * .046), outline="#5a3a7a", width=max(3, int(w * .010))) for s in (-1, 1)]
        else: portrait(im, w * .50, h * .40, w * .38, "rm_adore", "#c8642a", "#8f7fd8", "bun"); portrait(im, w * .24, h * .72, w * .24, "smile", "#c8642a", "#ff5a4a", "tails"); portrait(im, w * .76, h * .73, w * .24, "happy", "#6a3a24", "#3f8fe0")
    return itex("gb_fam_" + kind, (840, 1000), fn)
def framed(n, path, w, h, loc, col="#ffc62e", par=None, rot=None, ol=.010, em=1.0):
    """picture in a welded frame, facing -y, its back at loc"""
    e = _em(n); e.location = loc; e.parent = par; b = .055; m = gm("frm" + col[1:], col, gloss=.3)
    if rot: e.rotation_euler = rot
    o = lattice(n + "f", [(-w / 2 - b, -w / 2 + .012), (w / 2 - .012, w / 2 + b)], [(-h / 2 - b, -h / 2 + .012), (h / 2 - .012, h / 2 + b)], -.055, -.004, m, "noline"); o.parent = e; _hull(o, ol, taper=0); q = box(n + "p", w, .014, h, (0, -.022, 0), emit_tex(n + "_m", path, em), 0, c="noline"); uvplane(q); q.parent = e; q.visible_shadow = False; return e
# ================================================================ the bus stop
YEL, GRN = "#ffd21f", "#12905a"
def signtex(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill=YEL); d.ellipse((w * .03, h * .03, w * .97, h * .97), fill=GRN); d.ellipse((w * .10, h * .10, w * .90, h * .90), fill=YEL)
    x0, x1, y0, y1 = w * .23, w * .77, h * .27, h * .70; d.rounded_rectangle((x0, y0, x1, y1), w * .07, fill=GRN); d.rounded_rectangle((x0 + w * .05, y0 + h * .12, x1 - w * .05, y0 + h * .27), w * .02, fill=YEL); d.rounded_rectangle((w * .39, y0 + h * .035, w * .61, y0 + h * .075), 8, fill=YEL)
    for x in (.33, .67): d.ellipse((w * x - w * .042, h * .605 - w * .042, w * x + w * .042, h * .605 + w * .042), fill=YEL); d.rounded_rectangle((w * x - w * .05, h * .68, w * x + w * .05, h * .765), 10, fill=GRN)
def tabletex(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fffbe8"); d.rectangle((0, 0, w, h * .17), fill=GRN); d.rounded_rectangle((w * .07, h * .035, w * .27, h * .135), 12, fill=YEL); d.rounded_rectangle((w * .33, h * .065, w * .90, h * .105), 8, fill="#fffbe8"); r = random.Random(4); f_ = ImageFont.truetype(FONT, int(h * .052))
    for i in range(9):
        y = h * (.205 + .086 * i); d.rectangle((w * .05, y, w * .95, y + h * .070), fill="#fff0b8" if i % 2 else "#fffbe8"); d.text((w * .13, y + h * .034), str(7 + i), font=f_, fill=GRN, anchor="mm")
        for j in range(4): d.text((w * (.33 + .175 * j), y + h * .034), f"{r.randint(0, 5)}{r.choice('02579')}", font=f_, fill="#4a3a5a", anchor="mm")
class Stop:
    """pole with the round sign and the timetable; root = foot of the pole. ZS sign height, front to -y"""
    ZS, ZT, R = 2.02, 1.17, .255
    def __init__(s, n="stp"):
        s.r = e = _em(n); m = gm("pole", "#7f8bb4", shade=(.54, .54, .80), gloss=.5); lth(n + "b", [(0, 0), (.17, 0), (.17, .045), (.06, .075), (0, .075)], gm("pbase", "#5a5f88"), (0, 0, 0), .010, e, 30); hrod(n + "p", V((0, 0, .04)), V((0, 0, 2.30)), .030, m, .009, e); ell_(n + "k", (.044,) * 3, (0, 0, 2.32), gm("pk", GRN), .008, e, None, 18, 12)
        lth(n + "d", [(0, -.022), (s.R, -.022), (s.R + .012, 0), (s.R, .022), (0, .022)], gm("dr", GRN), (0, -.055, s.ZS), .011, e, 56, rot=X90); q = box(n + "s", 2 * s.R - .03, .006, 2 * s.R - .03, (0, -.082, s.ZS), gt("sign", tex("gb_sign", (900, 900), signtex)), 0, c="noline"); uvplane(q); q.parent = e
        bm = bmesh.new(); bm.from_mesh(q.data); bm.free(); q.hide_render = True                                 # the square is swapped for a round disc below
        bm = bmesh.new(); u = bm.loops.layers.uv.new("UVMap"); P_ = [((s.R - .012) * math.cos(math.tau * i / 56), (s.R - .012) * math.sin(math.tau * i / 56)) for i in range(56)]; fc = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in P_]); [setattr(l[u], "uv", (x / (2 * s.R - .024) + .5, z / (2 * s.R - .024) + .5)) for l, (x, z) in zip(fc.loops, P_)]; bm.normal_update()
        if fc.normal.y > 0: bmesh.ops.reverse_faces(bm, faces=[fc])
        o = T.mesh_obj(n + "sd", bm, emit_tex("gb_signm", tex("gb_sign", (900, 900), signtex)), "noline", smooth=False); o.parent = e; o.location = (0, -.0835, s.ZS); o.visible_shadow = False
        hb(n + "t", .36, .070, .50, (0, -.050, s.ZT), gm("tbx", GRN), .014, .010, e); q = box(n + "tt", .315, .008, .455, (0, -.090, s.ZT), emit_tex("gb_tabm", tex("gb_table", (700, 1010), tabletex)), 0, c="noline"); uvplane(q); q.parent = e; q.visible_shadow = False
SEAT = .385
def benchset(n, x, y, w=1.62):
    """bench: wooden slats on green iron, seat top at SEAT, sitter's back toward +y; one welded solid a part"""
    e = _em(n); e.location = (x, y, 0); WD = gm("slat", "#d8803c", shade=(.60, .46, .66)); IR = gm("iron", "#1f7a6a", shade=(.50, .54, .76))
    for i, yy in enumerate((-.165, -.045, .075, .195)): hb(f"{n}s{i}", w, .100, .045, (0, yy, SEAT - .0225), WD, .012, .009, e)
    for i, z in enumerate((.56, .70)): hb(f"{n}r{i}", w, .040, .105, (0, .285 + .020 * i, z), WD, .012, .009, e, (.14, 0, 0))
    for i, q in enumerate((-w / 2 + .16, w / 2 - .16)): tubeobj(f"{n}l{i}", [V((q, -.20, .0)), V((q, -.17, .30)), V((q, .20, .315)), V((q, .32, .50)), V((q, .365, .80))], .024, IR, .009, e, 10); tubeobj(f"{n}m{i}", [V((q, .15, .31)), V((q, .26, 0))], .024, IR, .009, e, 10)
    return e
def web(n, C_, pts, rings=4, r=.0045):
    """cobweb: threads from C_ to every point of pts, rings between them sagging inward"""
    m = T.flat("gb_web", "#fff6ea", 1.0); C_ = V(C_); pts = [V(p) for p in pts]; o = [tubeobj(f"{n}t{i}", [C_, p], r, m, 0) for i, p in enumerate(pts)]
    for k in range(rings):
        u = (k + 1) / (rings + .6)
        for i, (a, b) in enumerate(zip(pts, pts[1:])): A_, B_ = C_.lerp(a, u), C_.lerp(b, u); M_ = A_.lerp(B_, .5).lerp(C_, .10); o.append(tubeobj(f"{n}r{k}{i}", [A_, A_.lerp(M_, .55), M_.lerp(A_, .15).lerp(M_, .6), M_.lerp(B_, .45), B_], r * .85, m, 0, None, 6))
    [setattr(q, "visible_shadow", False) for q in o]; return o
class Spider:
    def __init__(s, n="spd", k=1.):
        s.r = _em(n); s.r.scale = (k,) * 3; m = gm("spd", "#5a3a7a", gloss=.4); ell_(n + "b", (.050, .042, .050), (0, 0, 0), m, .007, s.r); s.e = [ell_(f"{n}e{q}", (.019, .012, .022), (q * .021, -.038, .010), T.flat("gb_ew", "#ffffff"), .004, s.r, None, 14, 10) for q in (-1, 1)]; s.p = [ell_(f"{n}p{q}", (.009, .006, .011), (q * .021, -.051, .008), INKT, 0, s.r, None, 12, 8) for q in (-1, 1)]; s.l = []
        for q in (-1, 1):
            for i in range(3): e = _em(f"{n}l{q}{i}"); e.parent = s.r; tubeobj(f"{n}g{q}{i}", [V((q * .040, 0, .010 - .02 * i)), V((q * .080, -.004, .045 - .035 * i)), V((q * .100, -.004, -.005 - .045 * i))], .0065, INKT, 0, e, 6); s.l.append((q, i, e))
    def pose(s, f, p, look=(0, 0), wave=0.):
        s.r.location = p; s.r.rotation_euler = (0, .10 * math.sin(f * .16), 0); [setattr(o, "location", (q * .021 + .007 * look[0], -.051, .008 + .008 * look[1])) for o, q in zip(s.p, (-1, 1))]
        for q, i, e in s.l: e.rotation_euler = (0, (-q) * (.06 * math.sin(f * .5 + i) + (wave * (.7 + .4 * math.sin(f * .9)) if q > 0 and i == 0 else 0)), 0)
def snail(name="sn", k=1.0):
    """snail crawling to +x, side view to -y, foot at z = 0 (from the elevator Short)"""
    e = _em(name); m = gm("snail", "#ffd98a"); s_ = gm("shell", "#e2466a", gloss=.4); ell_(name + "b", (.17, .055, .040), (0, 0, .035), m, .009, e); ell_(name + "n", (.042, .040, .075), (.135, 0, .085), m, .009, e, (0, .35, 0)); lth(name + "s", [(0, -.0425), (.105, -.0425), (.105, .0425), (0, .0425)], s_, (-.025, 0, .125), .011, e, 30, rot=X90)
    tubeobj(name + "sp", [V((-.025 + r * math.cos(a), -.046, .125 + r * math.sin(a))) for r, a in ((.012 + .0042 * i, i * .42) for i in range(20))], .008, INKT, 0, e, 6); st = _em(name + "st"); st.parent = e; st.location = (.150, 0, .13)
    for y in (-.018, .022): hrod(f"{name}e{y}", V((.010, y, 0)), V((.050, y, .085)), .008, m, .005, st); ell_(f"{name}y{y}", (.021,) * 3, (.052, y, .095), WHT, .005, st, None, 14, 8); ell_(f"{name}p{y}", (.010,) * 3, (.060, y - .017, .097), INKT, 0, st, None, 10, 6)
    e.scale = (k,) * 3; return e, st
class Bus:
    """city bus, nose to -x, wheels on z = 0 of its root; 5.2 long, 2.4 high"""
    def __init__(s, n="bus"):
        def side(d, S):
            w, h = S; d.rectangle((0, 0, w, h), fill="#f0453c"); d.rectangle((0, h * .56, w, h * .66), fill="#fff0c8")
            for i in range(6): x = w * (.045 + .157 * i); d.rounded_rectangle((x, h * .14, x + w * .132, h * .50), 22, fill="#bfe8ff" if i not in (1, 4) else "#ffe9a8", outline="#4a2038", width=12); d.polygon([(x + w * .02, h * .46), (x + w * .06, h * .18), (x + w * .085, h * .18), (x + w * .045, h * .46)], fill="#e6f8ff")
            d.rounded_rectangle((w * .36, h * .14, w * .49, h * .92), 16, fill="#8fd0f0", outline="#4a2038", width=12); d.line((w * .425, h * .15, w * .425, h * .91), fill="#4a2038", width=12)
        s.r = e = _em(n); BD = gm("busr", "#f0453c"); s.b = _em(n + "b"); s.b.parent = e; hb(n + "bd", 5.2, 1.7, 1.95, (0, 0, 1.33), BD, .16, .032, s.b); q = box(n + "sd", 4.96, .02, 1.66, (0, -.862, 1.33), gt("busside", tex("gb_busside", (1700, 640), side)), 0, c="noline"); uvplane(q); q.parent = s.b
        hb(n + "ws", .06, 1.46, .82, (-2.60, 0, 1.72), gm("busw", "#bfe8ff", gloss=.5), .05, .024, s.b); hb(n + "rf", 4.7, 1.3, .16, (.1, 0, 2.36), gm("busc", "#fff0c8"), .05, .024, s.b); hb(n + "bp", .22, 1.72, .22, (-2.58, 0, .55), gm("buscb", "#5a4a7a"), .05, .024, s.b); [ell_(f"{n}hl{y}", (.05, .13, .13), (-2.62, y * .60, .85), T.flat("gb_hl", "#fff6b0", 1.2), .022, s.b) for y in (-1, 1)]; s.w = []
        for x in (-1.65, 1.55): w = _em(f"{n}w{x}"); w.parent = e; w.location = (x, -.80, .42); lth(f"{n}t{x}", [(0, -.12), (.42, -.12), (.42, .12), (0, .12)], gm("tyre", "#3a3050"), (0, 0, 0), .028, w, 30, rot=X90); lth(f"{n}h{x}", [(0, .0), (.20, .0), (.20, .17), (0, .17)], gm("hub", "#ffd23f"), (0, 0, 0), .018, w, 20, rot=X90); [hrod(f"{n}s{x}{i}", V((-.15 * math.cos(a), -.18, -.15 * math.sin(a))), V((.15 * math.cos(a), -.18, .15 * math.sin(a))), .022, INKT, 0, w) for i, a in enumerate((0, 1.05, 2.1))]; s.w.append(w)
    def at(s, x, y, z=0., f=0): s.r.location = (x, y, z); s.b.location.z = .02 * math.sin(f * .9); [setattr(w, "rotation_euler", (0, x / .42, 0)) for w in s.w]
class Birdie:
    """round robin, beak to -y at yaw 0, feet on z = 0"""
    def __init__(s, n="rob", k=1.):
        s.r = _em(n); s.k = k; s.b = _em(n + "b"); s.b.parent = s.r; B_, O2 = gm("robb", "#8a6a5a"), gm("robr", "#ff7a2e"); s.b.location = (0, 0, .105); blob(n + "bd", [((0, .01, 0), (.078, .088, .078), O_), ((0, .10, .012), (.030, .070, .020), (.35, 0, 0))], B_, .008, s.b); ell_(n + "br", (.060, .040, .060), (0, -.056, -.006), O2, 0, s.b); s.h = _em(n + "h"); s.h.parent = s.b; s.h.location = (0, -.012, .075); ell_(n + "hd", (.058, .056, .052), (0, 0, .025), B_, .008, s.h); ell_(n + "fc", (.042, .026, .036), (0, -.040, .014), O2, 0, s.h); lth(n + "bk", [(0, 0), (.015, 0), (0, .042)], gm("robk", "#ffc23a"), (0, -.058, .020), .005, s.h, 12, rot=X90)
        for q in (-1, 1): ell_(f"{n}e{q}", (.012, .008, .014), (q * .030, -.045, .038), INKT, 0, s.h, None, 12, 8); ell_(f"{n}g{q}", (.004, .003, .004), (q * .030 - .003, -.053, .043), T.flat("gb_ew", "#ffffff"), 0, s.h, None, 8, 6); hrod(f"{n}l{q}", V((q * .026, 0, 0)), V((q * .026, 0, .050)), .006, INKT, 0, s.r); hrod(f"{n}t{q}", V((q * .026, -.030, .005)), V((q * .026, .010, .005)), .006, INKT, 0, s.r)
        s.w = []
        for q in (-1, 1): e = _em(f"{n}w{q}"); e.parent = s.b; e.location = (q * .070, 0, .030); ell_(f"{n}wg{q}", (.016, .070, .046), (q * .008, .022, -.022), gm("robw", "#6a4a44"), .007, e); s.w.append((q, e))
        s.r.scale = (k,) * 3
    def pose(s, f, p, yaw=0., flap=None, turn=0., nod=0., hop=0.):
        s.r.location = V(p) + V((0, 0, hop)); s.r.rotation_euler = (0, 0, D2(yaw)); s.h.rotation_euler = (nod, 0, turn); s.b.rotation_euler = (.25 if flap is not None else 0, 0, 0)
        for q, e in s.w: e.rotation_euler = (0, -q * (1.25 + .75 * math.sin(flap)) if flap is not None else 0, 0)
# ================================================================ leaves
LEAFC = ("#ff8a2a", "#f2b62a", "#e0482e", "#ffc84a", "#c8642a")
_LM = {}
def leafo(n, c, k=1.):
    if c not in _LM:
        P_ = [(0, -.075), (.012, -.040), (.050, -.030), (.036, .005), (.052, .040), (.018, .038), (0, .080), (-.018, .038), (-.052, .040), (-.036, .005), (-.050, -.030), (-.012, -.040)]; o = CK.prism(n + "m", P_, .005, .010, gm("lf" + c[1:], c, shade=(.70, .56, .70)), None, .006); _LM[c] = o; return _wrap(n, o, k)
    a = _LM[c]; o = bpy.data.objects.new(n + "m", a.data); T.link(o, "noline"); h = bpy.data.objects.new(n + "i", a.children[0].data); T.link(h, "noline"); h.parent = o; h.visible_shadow = o.visible_shadow = False; return _wrap(n, o, k)
def _wrap(n, o, k): o.scale = (k,) * 3; return o
def drift(L, f, x0, x1, y0, y1, top, v=.016, seed=0, wind=.010, floor=.02):
    """leaves that always come down, each on its own loop that begins above the picture; near the ground they lie for a while and shrink into the next loop only high up"""
    for i, o in enumerate(L):
        r = random.Random(seed * 50 + i); T_ = (top - floor) / v; P2 = T_ * 1.6; t = (f + r.random() * P2) % P2; q = min(t, T_); x, y = r.uniform(x0, x1), r.uniform(y0, y1); w = r.uniform(.06, .10); s_ = r.uniform(.8, 1.15); e = 1 - ss((q / T_ - .92) / .08)
        o.location = (x + wind * q + .13 * math.sin(q * w + i), y, top - v * q); o.rotation_euler = (lerp(math.pi / 2, q * .09 + i, e), q * .06 * e, i + .02 * q); k = min(1, t / 12) * (1 - ss((t - P2 + 14) / 14)); o.scale = (s_ * k,) * 3
def go(anim): run2(anim)
def hw(a, s): """hand in the world, never one frame late"""; return wpt(a, a.ch.hand[s].location)
def mv(a, f, x, y, yaw, d, m, st=.24, **k): """walk of a figure in a robe: planted steps, the hem swings along"""; walk(a, f, x, y, yaw, d / a.ch.scale, m, st, **k); return .035 * math.sin(d / a.ch.scale / (2 * st) * math.tau) * m
def path(P_, f0, f1, f, e=ss):
    """place on a line of points between two frames: x, y, heading (degrees, 0 = to the camera), way gone, how much walking"""
    P_ = [V((*p, 0)) for p in P_]; L = [0.]; [L.append(L[-1] + (b - a).length) for a, b in zip(P_, P_[1:])]; u = clamp((f - f0) / (f1 - f0)); q = .55 * e(u) + .45 * u; d = q * L[-1]; pt = lambda d: next((P_[i].lerp(P_[i + 1], (d - L[i]) / (L[i + 1] - L[i])) for i in range(len(P_) - 1) if d <= L[i + 1] + 1e-9), P_[-1]); p = pt(clamp(d, 0, L[-1])); h = pt(min(d + .22, L[-1])) - pt(max(d - .22, 0)); return p.x, p.y, math.degrees(math.atan2(h.x, -h.y)), d, ss((f - f0) / 7) * ss((f1 - f) / 7)

def benchof(a, y=.425, seat=SEAT): """front edge and top of the bench in the own space of a figure facing the camera"""; return ((y - a.y) / a.ch.scale, (seat + .010 - a.z) / a.ch.scale)
