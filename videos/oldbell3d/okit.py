# Old bell Short in the Blender look: the bell under its two glass domes, the big magnifier, the cast. Import after setting BLIGHT (lab | dinner | eras | archive | row).
import os, sys, importlib.util as _iu
_OH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_OH, "..", "barber3d"))
if len(sys.argv) > 2: os.environ['BSCALE'] = sys.argv[3] if len(sys.argv) > 3 else '1.0'
import look as _LK5
_LK5.PRESETS["lab"] = dict(top="#101c50", mid="#22337f", hor="#4a55a8", gnd="#1c2048", sun=(.50, .74, -.66), col="#fff0d8", tint=(1.03, 1., .95), k=1.)
_LK5.PRESETS["dinner"] = dict(top="#2a1a4e", mid="#4a2a6a", hor="#7a3f78", gnd="#2a1c40", sun=(-.50, .74, -.62), col="#ffe6bf", tint=(1.09, .98, .84), k=1.)
_LK5.PRESETS["eras"] = dict(top="#2a2450", mid="#3a3470", hor="#5a5090", gnd="#2a2448", sun=(.30, .52, -.80), col="#fff0d4", tint=(1.05, 1., .92), k=1.)
_LK5.PRESETS["archive"] = dict(top="#182a4a", mid="#24406a", hor="#3a5a80", gnd="#1c2a40", sun=(-.46, .76, -.62), col="#fff0d8", tint=(1.04, 1., .93), k=1.)
_LK5.PRESETS["row"] = dict(top="#2a1a3e", mid="#4a2a5a", hor="#6a3f70", gnd="#2a1c34", sun=(.46, .74, -.64), col="#ffeccc", tint=(1.06, 1., .90), k=1.)
_sp5 = _iu.spec_from_file_location("wdkit", os.path.join(_OH, "..", "weddingdress3d", "wkit.py")); WK = _iu.module_from_spec(_sp5); sys.modules["wdkit"] = WK; _sp5.loader.exec_module(WK)
globals().update({k: v for k, v in vars(WK).items() if not k.startswith("__") and k not in ("_WH", "_iu", "_sp4", "_sp5")})
import numpy as np
N_ALL = 1531; HB = N_ALL / 112.; HIT0 = 15.65          # half a swing of the ball (13.67 frames) and the frame of one hit on the left: words left / right / left / right = 371, 385, 395, 411; 112 half swings make the film a loop
def om(n, c, **k): return soft("ob_" + n, c, **{**dict(shade=(.64, .54, .76), lo=0., hi=1.2), **k})
def ot(n, p, sh=SH, **k): return T.toon("ob_" + n, "#ffffff", tex=p, shadow=sh, **k)
def oc(n, c, sh=SH, **k): return T.toon("ob_" + n, c, shadow=sh, **k)
BRASS = om("brass", "#f2b02c", shade=(.70, .48, .48), gloss=.75); BRASD = om("brassd", "#c07a24", shade=(.66, .48, .56), gloss=.3); WOODD = om("woodd", "#8a4a2e", shade=(.60, .48, .66), gloss=.2); SULF = om("sulf", "#ffd84a", shade=(.80, .58, .50), hi=1.25); SULD = om("suld", "#d99a2a", shade=(.74, .54, .56)); STLB = om("ball", "#eef3ff", shade=(.50, .54, .82), hi=1.05, gloss=.95); SOOT = om("soot", "#6a5a54")
FLO, FLA = T.flat("ob_fl", "#ffb02a", 1.3), T.flat("ob_fl2", "#fff6c4", 1.45)
def swing(f):
    """(place of the ball -1 .. 1, frames since the last hit, side of the last hit -1 left / 1 right)"""
    q = (f - HIT0) / HB; k = math.floor(q); u = q - k; s = -1 if k % 2 == 0 else 1; e = .55 * u + .45 * (u * u * (3 - 2 * u)); return s * (1 - 2 * e), u * HB, s
def follow(f, lag=2.): return swing(f - lag)[0]
def eye3(x, d=.35): return -1 if x < -d else 1 if x > d else 0
class Bell:
    """the instrument: root on the middle of the table top, front to -y. BX = place of the bells, BZ = height of the ball"""
    BX, BZ, PV, TR, TOP = .125, .165, .545, .0445, .775
    def __init__(s, n="bl", glass=True):
        s.root = _em(n); e = s.root; s.sh = []; s.n = n
        lth(n + "b0", [(0, 0), (.285, 0), (.290, .012), (.290, .034), (.275, .046), (0, .046)], WOODD, (0, 0, 0), .009, e, 56); lth(n + "b1", [(0, .040), (.225, .040), (.225, .062), (.212, .072), (0, .072)], om("woodl", "#b5683a", gloss=.2), (0, 0, 0), .006, e, 48)
        arch = [V((-.198, .03, .055)), V((-.198, .03, .30)), V((-.198, .03, .52))] + [V((-.198 * math.cos(a), .03, .52 + .125 * math.sin(a))) for a in (math.pi * i / 14 for i in range(1, 14))] + [V((.198, .03, .52)), V((.198, .03, .30)), V((.198, .03, .055))]
        tubeobj(n + "ar", arch, .0105, BRASS, .0055, e); [lth(f"{n}af{q}", [(0, .066), (.026, .066), (.026, .080), (.014, .094), (0, .094)], BRASS, (q * .198, .03, 0), .005, e, 20) for q in (-1, 1)]; hrod(n + "cb", V((-.175, .03, .555)), V((.175, .03, .555)), .0085, BRASS, .005, e); ell_(n + "cn", (.019,) * 3, (0, .03, .555), BRASS, .005, e, None, 16, 12)
        for i, x in enumerate((-s.BX, s.BX)):           # the two dusty yellow piles, tied with string, wax running down
            prof = [(0, .275), (.043, .275), (.049, .283), (.047, .32), (.049, .37), (.046, .42), (.048, .47), (.046, .512), (.040, .524), (0, .526)]; lth(f"{n}p{i}", prof, SULF, (x, .012, 0), .0085, e, 36)
            for z in (.300, .392, .488): t = torus(f"{n}ps{i}{z}", .0485, .0052, (x, .012, z), (.03 * (1 if z < .4 else -1), .03, 0), SULD, c="noline", seg=36, rs=8); t.parent = e
            for k, (a, z0, L) in enumerate(((-2.2, .508, .085), (-1.35, .512, .050), (-.75, .508, .10), (.6, .505, .07))): ell_(f"{n}pd{i}{k}", (.0095, .0070, L / 2), (x + .0485 * math.cos(a), .012 + .0485 * math.sin(a), z0 - L / 2), SULF, 0 if k == 1 else .0042, e, None, 12, 10)
            lth(f"{n}pc{i}", [(0, .518), (.030, .518), (.034, .528), (.020, .546), (0, .546)], BRASS, (x, .012, 0), .005, e, 24); hrod(f"{n}pr{i}", V((x, .014, .536)), V((x, .030, .556)), .008, BRASS, .004, e)
            b = _em(f"{n}bl{i}"); b.parent = e; b.location = (x, .012, .268); s.sh.append(b); lth(f"{n}bb{i}", [(0, .004), (.014, .004), (.017, -.008), (.036, -.020), (.047, -.042), (.053, -.072), (.0665, -.098), (.0665, -.106), (.058, -.106), (.044, -.074), (.030, -.034), (0, -.026)], BRASS, (0, 0, 0), .0065, b, 44)
            t = torus(f"{n}br{i}", .0535, .0038, (0, 0, -.071), (0, 0, 0), BRASD, c="noline", seg=36, rs=6); t.parent = b
        s.pv = _em(n + "pv"); s.pv.parent = e; s.pv.location = (0, .012, s.PV); L = s.PV - s.BZ; q = hrod(n + "th", V((0, 0, 0)), V((0, 0, -L + .01)), .0026, T.flat("ob_thread", "#fff4dc"), .0022, s.pv); s.ball = ell_(n + "ba", (.0158,) * 3, (0, 0, -L), STLB, .0045, s.pv, None, 28, 20); g = ell_(n + "bg", (.0042, .002, .0042), (-.0055, -.0150, -L + .0065), T.flat("cn_gl", "#ffffff"), 0, s.pv, None, 10, 8); g.visible_shadow = False
        s.bb = _em(n + "bb_"); s.bb.parent = e; s.gl = []
        if glass:
            for i, (r, top, a) in enumerate(((.232, .715, .022), (.262, .775, .030))):
                P_ = [(r, .045), (r, top - r * .92)] + [(r * math.cos(t), top - r * .92 + r * .92 * math.sin(t)) for t in (math.pi / 2 * k / 12 for k in range(1, 12))] + [(0, top)]
                o = lathe(f"{n}g{i}", P_, T.flat(f"ob_glass{i}", ("#bfe6ff", "#d8f2ff")[i], 1., a), "noline", 48, smooth=True); o.parent = e; o.visible_shadow = False; s.gl.append(o)
                A_ = [V((-x, 0, z)) for x, z in P_[:-1]] + [V((0, 0, top))] + [V((x, 0, z)) for x, z in P_[:-1][::-1]]; q = tubeobj(f"{n}go{i}", A_, (.0032, .0052)[i], (T.flat("ob_gline", "#9fd4f4"), INKT)[i], 0, s.bb, 8); q.visible_shadow = False
            t = torus(n + "gr", .262, .012, (0, 0, .052), (0, 0, 0), BRASS, c="noline", seg=56, rs=10); A(e, t, .0045)
            for i, (a, z0, z1, w) in enumerate(((-47, .17, .44, .0060), (-39, .24, .36, .0036), (44, .33, .48, .0036))):
                P_ = [V((.264 * math.sin(D2(a)), -.264 * math.cos(D2(a)), lerp(z0, z1, k / 8))) for k in range(9)]; q = tubeobj(f"{n}gs{i}", P_, w, T.flat("ob_shine2", "#ffffff", 1., .40), 0, s.bb, 8); q.visible_shadow = False; q.scale.y = 1.
    def put(s, x, y, z): s.root.location = (x, y, z)
    def tick(s, x, since=99., side=0, k=1.):
        """ball at x (-1 .. 1); the bell hit last trembles a little"""
        s.pv.rotation_euler = (0, -math.asin(max(-1, min(1, x)) * s.TR / (s.PV - s.BZ)), 0)
        for b, q in zip(s.sh, (-1, 1)): a = .045 * k * math.exp(-since / 2.6) * math.cos(since * 1.9) if q == side else 0.; b.rotation_euler = (0, -q * a, 0)
    def run(s, f): s.tick(*swing(f))
    def face(s):
        """turn the drawn edge of the glass to the camera; call after cams()"""
        p = cam.matrix_world.translation - s.root.matrix_world.translation; s.bb.rotation_euler = (0, 0, math.atan2(p.x, -p.y) - s.root.rotation_euler.z)
    def w(s, p): return s.root.matrix_world @ V(p) if False else V(s.root.location) + V(p)
    def ballw(s, f): return s.w((swing(f)[0] * s.TR, .012, s.BZ))
def ring3(n, col="#fff0a0"):
    """little sound mark: three short dashes that fan out"""
    e = _em(n); m = T.flat("ob_mk" + col[1:], col, 1.1)
    for i, a in enumerate((-38, 0, 38)): q = hrod(f"{n}{i}", V((.030 * math.cos(D2(a)), 0, .030 * math.sin(D2(a)))), V((.056 * math.cos(D2(a)), 0, .056 * math.sin(D2(a)))), .0042, m, .0028, e); q.visible_shadow = False
    return e
def waves(n, col="#ffe27a", rs=(1.,), w=.006, span=50):
    """one sound arc of radius 1, opening to +x; scale it to grow"""
    out = _em(n); P_ = [V((math.cos(D2(a)), 0, math.sin(D2(a)))) for a in range(-span, span + 1, 5)]; q = tubeobj(n + "a", P_, w, T.flat("ob_mk" + col[1:], col, 1.1), w * .55, out, 8); q.visible_shadow = False; return out
class Lens:
    """big magnifier; root = grip. The glass can show one huge eye: look(x, z, k) x, z -1..1; k = how much of it (1 all .. 0 clear glass)"""
    def __init__(s, n="mg", R=.135, L=.20, iris="#2f9fd0", skin="#fbf8f4"):
        s.R, s.L = R, L; e = s.root = _em(n); A(e, hrod(n + "h", V((0, 0, -.075)), V((0, 0, L - .035)), .0185, om("mgh", "#7a2f5a", gloss=.4), .006), 0); A(e, hrod(n + "h2", V((0, 0, L - .06)), V((0, 0, L)), .013, BRASS, .005), 0); s.c = _em(n + "c"); s.c.parent = e; s.c.location = (0, 0, L + R)
        A(s.c, torus(n + "r", R, .0165, (0, 0, 0), X90, BRASS, c="noline", seg=60, rs=12), .007); s.g = lth(n + "g", [(0, -.002), (R * .985, -.002), (R * .985, .002), (0, .002)], T.flat("ob_lens", "#c8f0ff", 1., .20), (0, 0, 0), 0, s.c, 48, rot=X90); s.g.visible_shadow = False
        s.e = _em(n + "e"); s.e.parent = s.c; D = lambda nm, r, y, m, sx=1., sz=1., par=None, x=0., z=0.: (lambda o: (setattr(o, "parent", par or s.e), setattr(o, "scale", (sx, 1, sz)), setattr(o, "location", (x, y, z)), setattr(o, "visible_shadow", False), o)[-1])(prism(n + nm, oval(0, 0, r, r, 44), 0, .0012, m, None, 0))
        D("sk", R * .985, -.004, om("lskin", skin, shade=(.88, .86, .94))); D("ei", R * .80, -.006, INKT, 1., .90); D("ew", R * .735, -.008, T.flat("ob_ew", "#ffffff"), 1., .90); s.p = _em(n + "p"); s.p.parent = s.e
        D("p0", R * .46, -.010, INKT, par=s.p); D("p1", R * .415, -.012, T.flat("ob_iris", iris), par=s.p); D("p2", R * .31, -.0135, T.flat("ob_iris2", "#1f6fa8"), par=s.p); D("p3", R * .22, -.015, INKT, par=s.p); D("p4", R * .115, -.017, T.flat("ob_ew", "#ffffff"), par=s.p, x=-R * .15, z=R * .17); D("p5", R * .055, -.017, T.flat("ob_ew", "#ffffff"), par=s.p, x=R * .15, z=-R * .13)
        for i, a in enumerate((128, 104, 76, 52)): q = hrod(f"{n}l{i}", V((R * .77 * math.cos(D2(a)), -.007, R * .70 * math.sin(D2(a)))), V((R * .93 * math.cos(D2(a)), -.007, R * .90 * math.sin(D2(a)))), .0050, INKT, 0, s.e); q.visible_shadow = False
        for i, (a, b) in enumerate((((-.66, .10), (-.14, .66)), ((-.52, -.10), (-.30, .16)))): q = hrod(f"{n}s{i}", V((a[0] * R, -.021, a[1] * R)), V((b[0] * R, -.021, b[1] * R)), .006 - .002 * i, T.flat("ob_shine", "#ffffff", 1., .62), 0, s.c); q.visible_shadow = False
    def look(s, x, z, on=True): s.p.location = (x * s.R * .24, 0, z * s.R * .20); vis(s.e, on)
    def hold(s, p, c, face):
        """grip at p, the middle of the glass towards c, glass turned to the point face"""
        p, c = V(p), V(c); z = (c - p).normalized(); y = -(V(face) - c); y = (y - z * y.dot(z)).normalized(); x = y.cross(z); s.root.location = p; s.root.rotation_mode = "QUATERNION"; s.root.rotation_quaternion = Matrix((x, y, z)).transposed().to_quaternion()
def driver_(n="sd"):
    """screwdriver: root = grip, tip along +z"""
    e = _em(n); A(e, lathe(n + "h", [(0, -.070), (.020, -.066), (.024, -.045), (.020, -.010), (.024, .020), (.020, .046), (.011, .058), (0, .058)], om("sdh", "#ff4a3a", gloss=.5), "noline", 20, smooth=True), .006); hrod(n + "s", V((0, 0, .05)), V((0, 0, .215)), .0075, om("steel", "#cfd6e4", shade=(.58, .60, .84), gloss=.6), .005, e); hb(n + "t", .026, .008, .034, (0, 0, .225), om("steel", "#cfd6e4"), .003, .0045, e); return e
def point_(o, p, d, roll=0.):
    """stand a prop at p with its +z along d"""
    o.location = p; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = V(d).normalized().to_track_quat("Z", "Y") @ Euler((0, 0, roll)).to_quaternion()
def candle(n, p, par=None, k=1.):
    """candle with a flame; returns the flame (scale / turn it a little every frame)"""
    lth(n + "d", [(0, 0), (.055 * k, 0), (.062 * k, .012 * k), (.030 * k, .014 * k), (.030 * k, .035 * k), (0, .035 * k)], BRASS, p, .006, par, 24); lth(n, [(0, .02 * k), (.022 * k, .02 * k), (.022 * k, .17 * k), (0, .17 * k)], om("wax", "#fff8e8", shade=(.84, .78, .86)), p, .006, par, 14); e = _em(n + "f"); e.parent = par; e.location = V(p) + V((0, 0, .175 * k))
    a = lth(n + "a", [(0, 0), (.024 * k, .026 * k), (.022 * k, .052 * k), (0, .115 * k)], FLO, (0, 0, 0), .006, e, 14); b = ell_(n + "b", (.012 * k, .012 * k, .026 * k), (0, -.018 * k, .042 * k), FLA, 0, e, None, 10, 8); a.visible_shadow = b.visible_shadow = False; return e
def flick(e, f, i=0): e.scale = (1 + .06 * math.sin(f * .9 + i), 1, 1 + .09 * math.sin(f * .71 + 2 * i)); e.rotation_euler = (0, .07 * math.sin(f * .43 + i), 0)
# ================================================================ clothes and hair
def labcoat(ch, col="#ffffff"):
    """open white coat: two front panels with lapels and a pocket"""
    fr = _tor(ch); m = om("coat" + col[1:], col, shade=(.76, .77, .92))
    for sx in (-1, 1): o = patch(f"{ch.name}_ct{sx}", [(sx * .036, sx * .074, .150), (sx * .026, sx * .090, .10), (sx * .024, sx * .102, .04), (sx * .024, sx * .110, -.03), (sx * .026, sx * .113, -.09), (sx * .030, sx * .106, -.14), (sx * .038, sx * .084, -.172)], fr, .008, m, n=10); o.parent = ch.torso; _hull(o, .0045, taper=0.)
    q = patch(ch.name + "_ctp", [(.052, .094, -.045), (.054, .093, -.095)], fr, .013, m, n=4); q.parent = ch.torso; _hull(q, .0035, taper=0)
def specs(ch, col="#d8303f", r=.064):
    m = T.flat("ob_specs" + col[1:], col); bv = _bvh(); [(lambda t: (setattr(t, "parent", ch.head), setattr(t, "visible_shadow", False)))(torus(f"{ch.name}_sp{q}", r, .0066, (q * .262 * RX + .005, bv.ray_cast(V((q * .262 * RX + .005, -1, .0)), V((0, 1, 0)))[0].y - .022, .0), (math.pi / 2, 0, q * .20), m, c="noline", seg=32, rs=6)) for q in (-1, 1)]
def tufts(ch, col="#eef0fa", top=False):
    """bald crown with clouds of hair over the ears"""
    m = om("tu" + col[1:], col, shade=(.72, .72, .92)); [blob(f"{ch.name}_tf{q}", [((q * RX * 1.02, .03, -.02), (.055, .080, .060), O_), ((q * RX * 1.10, .04, .045), (.058, .075, .052), O_), ((q * RX * .97, .05, .095), (.045, .060, .042), O_), ((q * RX * .98, .07, -.075), (.040, .065, .040), O_)], m, .010, ch.head) for q in (-1, 1)]
    blob(ch.name + "_tb", [((0, RY * .98, -.04), (.15, .055, .085), O_)], m, .010, ch.head)
    if top: tubeobj(ch.name + "_tt", [V((.0, -.02, RZ * .99)), V((.02, -.03, RZ * 1.16)), V((.055, -.03, RZ * 1.21)), V((.08, -.03, RZ * 1.13))], .0055, INKT, 0, ch.head, 6)
def shaggy(ch, col):
    """wild tufts standing up from the mop"""
    m = om("hr" + col[1:], col, shade=(.62, .46, .62)); [ (lambda o: _add(ch, o, .010))(lathe(f"{ch.name}_sg{i}", [(.040, -.03), (.034, .02), (.018, .07), (0, .095)], m, "noline", 14, smooth=True)) for i in range(5)]
    for i, (x, y, a, b) in enumerate(((-.10, .0, -.75, 0), (-.045, -.02, -.28, .1), (.02, .0, .12, -.1), (.085, -.01, .60, .1), (.0, .08, 0, -.6))): o = bpy.data.objects[f"{ch.name}_sg{i}"]; o.location = (x, y, RZ * (1.05 - 2.2 * x * x / RX)); o.rotation_euler = (b, a, 0)
# ================================================================ cast (same clothes in every scene)
def pip(name="pi", seed=4): a = Act(Char(name, shirt="#19b0a0", hair="#f0702a"), seed); shaggy(a.ch, "#e86a28"); tie(a.ch, "#ffcf3a"); labcoat(a.ch); return a      # our curious one: orange hair, teal shirt, yellow tie, white coat
def prof(name="pf", seed=9): a = Act(Char(name, shirt="#7a48c8", hair="#eef0fa", hair_style="none"), seed); tufts(a.ch, top=True); moust(a.ch, "#dfe2f2", .92); tie(a.ch, "#ff5f8a", bow=True); labcoat(a.ch); return a
def ada(name="ad", seed=6): a = Act(Char(name, shirt="#f0386a", hair="#3a2350"), seed); bun(a.ch, "#3a2350"); specs(a.ch, "#c81f4a"); labcoat(a.ch); return a
def gus(name="gu", seed=12): a = Act(Char(name, shirt="#2f55c8", hair="#2b211e", hair_style="none"), seed); peak_cap(a.ch, "#2f55c8", "#ffc62e", "#1c1a34", brass=False); moust(a.ch, "#3a2418", .8); buttons(a.ch); return a       # the night guard
def plinth(n, x, y, z=.36, w=.76, d=.66, plate="SINCE 1840"):
    """low show stand; its top at height z"""
    e = _em(n); e.location = (x, y, 0); WP = om("plw", "#3f2f7a", shade=(.60, .52, .80)); hb(n + "a", w - .08, d - .08, z - .06, (0, 0, (z - .06) / 2 + .01), WP, .015, .010, e); hb(n + "f", w, d, .07, (0, 0, .034), WOODD, .012, .010, e); hb(n + "t", w + .02, d + .02, .055, (0, 0, z - .0275), WOODD, .014, .010, e); hb(n + "g", w - .04, d - .04, .022, (0, 0, z - .070), BRASS, .005, .006, e)
    if plate: hb(n + "pb", .40, .03, .125, (0, -d / 2 + .030, .190), BRASS, .008, .008, e); picture(n + "pp", tex("ob_plate", (960, 270), lambda D, S: (D.rectangle((0, 0, *S), fill="#fff0c4"), D.rectangle((12, 12, S[0] - 12, S[1] - 12), outline="#b06a1e", width=9), word(D, S, plate, "#5a2a4a", .50, .04, -.02))), .365, .100, (0, -d / 2 + .012, .190), e, d=.008)
    return e
def lean_to(a, p):
    """0..1 head turn so that Act a looks at p"""
    y, n = look_at(a, p); return dict(head_yaw=clamp(y, -.75, .75), head_nod=clamp(n, -.30, .32))

# ================================================================ set pieces shared by several scenes
def shelf(n, x, y, z, w, items, col="#a8602e", d=.26, par=None, seed=1):
    """wall shelf with things standing on it: items = string, b books, f flask, g globe, j jar, c candle-less clock, p plant, . gap"""
    hb(n + "s", w, d, .045, (x, y - d / 2 + .02, z), om("sh" + col[1:], col, gloss=.2), .008, .009, par); [hb(f"{n}k{q}", .035, d * .7, .14, (x + q * w * .40, y - d * .35 + .02, z - .085), om("shk" + col[1:], C._mix_hex(col, "#20104a", .3)), .006, .008, par) for q in (-1, 1)]
    R_ = random.Random(seed); px = x - w / 2 + .05; zt = z + .024; yy = y - d / 2 + .02; BC = ("#e2466a", "#2fa89a", "#ffb52e", "#4a7ae0", "#8e5bd0", "#ff7a4a", "#5ab04a")
    for i, k in enumerate(items):
        if k == "b":
            for j in range(R_.randint(3, 4)): bw = R_.uniform(.035, .055); bh = R_.uniform(.19, .27); c = BC[R_.randrange(7)]; o = hb(f"{n}b{i}{j}", bw, .16, bh, (px + bw / 2, yy, zt + bh / 2), om("bk" + c[1:], c), .005, .007, par); hb(f"{n}bt{i}{j}", bw + .004, .164, .018, (px + bw / 2, yy, zt + bh * .78), om("bkt", "#ffe6a8"), .001, 0, par); px += bw + .012
            px += .02
        elif k == "f": c = BC[R_.randrange(7)]; lth(f"{n}f{i}", [(0, 0), (.075, 0), (.080, .015), (.026, .125), (.022, .18), (.030, .185), (0, .185)], om("fl" + c[1:], c, gloss=.7), (px + .08, yy, zt), .008, par, 24); hrod(f"{n}fc{i}", V((px + .08, yy, zt + .18)), V((px + .08, yy, zt + .215)), .018, om("cork", "#c98d4e"), .005, par); px += .19
        elif k == "j": c = BC[R_.randrange(7)]; lth(f"{n}j{i}", [(0, 0), (.055, 0), (.060, .01), (.060, .13), (.045, .15), (0, .15)], om("jr" + c[1:], c, gloss=.6), (px + .065, yy, zt), .008, par, 22); lth(f"{n}jl{i}", [(0, .148), (.050, .148), (.050, .178), (0, .178)], BRASS, (px + .065, yy, zt), .006, par, 20); px += .15
        elif k == "g": ell_(f"{n}g{i}", (.105,) * 3, (px + .12, yy, zt + .175), om("glb", "#3f9be0", gloss=.5), .009, par); [ell_(f"{n}ga{i}{q}", (.05, .02, .04), (px + .12 + a, yy - .092 + abs(a) * .3, zt + .175 + b), om("glg", "#6cc04a"), 0, par, (0, .4, 0), 14, 10) for q, (a, b) in enumerate(((-.03, .03), (.045, -.03)))]; torus(f"{n}gr{i}", .125, .007, (px + .12, yy, zt + .175), (math.pi / 2, .4, 0), BRASS, c="noline", seg=36).parent = par; lth(f"{n}gb{i}", [(0, 0), (.06, 0), (.05, .018), (.014, .03), (.014, .06), (0, .06)], BRASS, (px + .12, yy, zt), .006, par, 20); px += .27
        elif k == "p": q = pot(f"{n}p{i}", (px + .10, yy, zt), .62, "#ff7a4a", "#3fae6a", 7, i + 2); q.parent = par; px += .22
        else: px += .12
def wallbits(n, x0, x1, z0, z1, y, mat, uv, hole=None, t=.24):
    """wall x0..x1, z0..z1 with an arched opening hole = (cx, half width, sill z, height where the arch begins); one piece each side, one below, one arch piece above"""
    f_ = lambda nm, a, b, c, d: wb(n + nm, b - a, t, d - c, ((a + b) / 2, y + t / 2, (c + d) / 2), mat, uv, c="noline")
    if not hole: return [f_("a", x0, x1, z0, z1)]
    cx, hw, zs, za = hole; L = [f_("l", x0, cx - hw, z0, z1), f_("r", cx + hw, x1, z0, z1), f_("b", cx - hw - .002, cx + hw + .002, z0, zs)]
    P_ = [(cx - hw, z1), (cx - hw, za)] + [(cx - hw * math.cos(a), za + hw * math.sin(a)) for a in (math.pi * i / 24 for i in range(1, 24))] + [(cx + hw, za), (cx + hw, z1)]; o = prism(n + "t", P_[::-1], y + t, t, mat, None, 0); T.uv_box(o, uv); L.append(o); return L
def archframe(n, hole, y, mat, r=.055, bars=2, rows=3, d=.0):
    """moulded frame of the arched window with thin bars; y = front of the wall"""
    cx, hw, zs, za = hole; P_ = [V((cx - hw, y, zs)), V((cx - hw, y, (zs + za) / 2)), V((cx - hw, y, za))] + [V((cx - hw * math.cos(a), y, za + hw * math.sin(a))) for a in (math.pi * i / 20 for i in range(1, 20))] + [V((cx + hw, y, za)), V((cx + hw, y, (zs + za) / 2)), V((cx + hw, y, zs))]; tubeobj(n + "f", P_, r, mat, .009, None, 12)
    yb = y + .11
    for i in range(1, bars + 1): x = cx - hw + 2 * hw * i / (bars + 1); zt = za + math.sqrt(max(0, hw * hw - (x - cx) ** 2)); hrod(f"{n}v{i}", V((x, yb, zs - .02)), V((x, yb, zt + .02)), .017, mat, .006)
    for i in range(1, rows + 1): z = lerp(zs, za, i / rows); hrod(f"{n}h{i}", V((cx - hw - .02, yb + .012, z)), V((cx + hw + .02, yb + .012, z)), .015, mat, .006)
    hb(n + "s", 2 * hw + .34, .34, .075, (cx, y - .06, zs - .03), mat, .015, .010)
def rug(n, x, y, r, cols=("#1f8f9a", "#ffd23f", "#17707f")):
    for i, (q, c) in enumerate(((1., cols[1]), (.94, cols[0]), (.66, cols[1]), (.62, cols[2]))): o = lathe(f"{n}{i}", [(0, 0), (r * q, 0), (r * q, .010 + .007 * i), (0, .010 + .007 * i)], oc("rug" + c[1:], c), "noline", 72); o.location = (x, y, .004); o.visible_shadow = False; _hull(o, .008, taper=0) if i == 0 else None
def legsof(d, st, m, sc=1.):
    """planted steps for pose(legs=): d = way gone, m = 0 standing .. 1 walking"""
    return [tuple(V(b).lerp(V(q), m)) for q, b in zip(walk_feet(d / (2 * st) / sc, st, .05), ((.085, 0, 0), (-.085, 0, 0)))]
