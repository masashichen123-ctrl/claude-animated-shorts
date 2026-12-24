# Shared pieces for the tennis Short. Everything of ../bakersdozen/common.py (engine in ../jeans/common.py, box() and hats in ../trafficlight/common.py) plus balls, rackets, a net and a television.
# A scene file does:   import os; os.environ["BLIGHT"] = "day"   # day | golden | interior
#                      from common import *   ... set, cast, props ...   def anim(f): ...; cams(f, SHOTS)     run(anim, soft={objects reshaped every frame})
# Render: python scene_x.py <out_dir> <a-b | list> [scale]        PREVIEW=1 = fast, no ink; SKIP=1 = resume
import os, sys, importlib.util as _iu
_h = os.path.dirname(os.path.abspath(__file__)); _s = _iu.spec_from_file_location("bd_common", os.path.join(_h, "..", "bakersdozen", "common.py")); BD = _iu.module_from_spec(_s); sys.modules["bd_common"] = BD; _s.loader.exec_module(BD)
globals().update({k: v for k, v in vars(BD).items() if not k.startswith("__") and k not in ("_h", "_s", "_iu")}); HERE = _h
WBALL = soft("tnwhite", "#fdfaf2", shade=(.76, .76, .90), lo=0., hi=1.2); YBALL = soft("tnyellow", "#d8f02a", shade=(.70, .74, .42), lo=0., hi=1.25); BBALL = soft("tnblack", "#3a3644", shade=(.60, .58, .76), lo=0., hi=1.2)
SEAM = {"white": T.flat("tnseamw", "#b9b4c6", 1.0), "yellow": T.flat("tnseamy", "#ffffff", 1.0), "black": T.flat("tnseamb", "#8a859a", 1.0)}
WALNUT = soft("tnwalnut", "#8a5230", shade=(.62, .50, .60), lo=0., hi=1.2, gloss=.3); STRING = T.flat("tnstring", "#fff6dc", 1.0); CHROME = soft("tnchrome", "#c9ccd8", shade=(.60, .60, .78), lo=0., hi=1.25, gloss=.6)
def ball(name="tb", r=.075, col="yellow"):
    """tennis ball with the curved seam; root in its middle, oversized so it reads on a phone. Turn it with rotation_euler, move it with location. col: white | yellow | black"""
    root = _em(name); m = {"white": WBALL, "yellow": YBALL, "black": BBALL}[col]; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=r)
    b = T.mesh_obj(name + "_b", bm, m, "noline", smooth=True); b.parent = root; _hull(b, .006 * r / .075, taper=0.0); pts = []
    for i in range(65):
        t = math.tau * i / 64; a, k = .75, .25; p = V((a * math.cos(t) + k * math.cos(3 * t), a * math.sin(t) - k * math.sin(3 * t), 2 * math.sqrt(a * k) * math.sin(2 * t))).normalized(); pts.append(p * r * 1.012)
    for i in range(64): q = rod(f"{name}_s{i}", pts[i], pts[i + 1], r * .045, SEAM[col], c="noline"); q.parent = root; q.visible_shadow = False
    return root
def racket(name="rk", frame=None, strings=STRING):
    """old wooden racket, 0.62 m: root at the middle of the grip, head up along +z, strings facing -y"""
    frame = frame or WALNUT; root = _em(name); P_ = []; hw, hh, cz = .115, .150, .40
    bm = bmesh.new(); R = []; n, m = 48, 10
    for i in range(n):
        a = math.tau * i / n; c = V((math.sin(a) * hw, 0, cz + math.cos(a) * hh)); out = V((math.sin(a) / hw, 0, math.cos(a) / hh)).normalized()
        R.append([bm.verts.new(c + out * (.013 * math.cos(math.tau * j / m)) + V((0, .013 * math.sin(math.tau * j / m), 0))) for j in range(m)])
    for i in range(n):
        for j in range(m): bm.faces.new((R[i][j], R[(i + 1) % n][j], R[(i + 1) % n][(j + 1) % m], R[i][(j + 1) % m]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); P_.append((T.mesh_obj(name + "_o", bm, frame, "noline", smooth=True), .005))
    for i in range(-4, 5):
        x = i * .023; z = hh * math.sqrt(max(0, 1 - (x / hw) ** 2)); P_.append((rod(f"{name}_v{i}", V((x, 0, cz - z)), V((x, 0, cz + z)), .0022, strings, c="noline"), 0))
    for i in range(-5, 6):
        z = i * .024; x = hw * math.sqrt(max(0, 1 - (z / hh) ** 2)); P_.append((rod(f"{name}_h{i}", V((-x, 0, cz + z)), V((x, 0, cz + z)), .0022, strings, c="noline"), 0))
    P_ += [(rod(name + "_t1", V((0, 0, .09)), V((-.055, 0, cz - .125)), .011, frame, c="noline"), .005), (rod(name + "_t2", V((0, 0, .09)), V((.055, 0, cz - .125)), .011, frame, c="noline"), .005), (rod(name + "_g", V((0, 0, -.09)), V((0, 0, .11)), .019, T.flat("tngrip", "#c8452f", 1.0), c="noline"), .005)]
    for o, ol in P_: o.parent = root; _hull(o, ol, taper=0.0) if ol else None
    return root
def net(name="nt", w=5.0, h=.80, post=True):
    """tennis net along x, root on the ground in the middle: white band on top, dark mesh, centre strap"""
    root = _em(name); cord = T.flat("tncord", "#3a3550", 1.0); band = soft("tnband", "#ffffff", shade=(.78, .78, .92), lo=0., hi=1.2); P_ = [(box(name + "_b", w, .03, .075, (0, 0, h - .037), band), .005), (box(name + "_c", .05, .032, h, (0, 0, h / 2), band), .004)]
    n = int(w / .13); P_ += [(rod(f"{name}_v{i}", V((-w / 2 + w * i / n, 0, .03)), V((-w / 2 + w * i / n, 0, h - .07)), .0035, cord, c="noline"), 0) for i in range(n + 1)]
    m = int(h / .12); P_ += [(rod(f"{name}_h{i}", V((-w / 2, 0, .03 + i * .12)), V((w / 2, 0, .03 + i * .12)), .0035, cord, c="noline"), 0) for i in range(m)]
    if post: P_ += [(_cyl(f"{name}_p{s}", .045, h + .10, (s * w / 2, 0, (h + .10) / 2), soft("tnpost", "#2f7d56", shade=(.58, .60, .78), lo=0., hi=1.2)), .007) for s in (-1, 1)]
    for o, ol in P_: o.parent = root; _hull(o, ol, taper=0.0) if ol else None
    return root
class TV:
    """1960s-70s set on legs, screen to -y, root on the floor. s.screen = empty in the middle of the glass (x right, z up); parent small things to it at y about -.02 to show a picture. sw, sh = size of the glass."""
    def __init__(s, name="tv", w=1.25, h=.92, legs=.34, body=None, grass="#3d8f42"):
        s.root = _em(name); body = body or WALNUT; P_ = []; s.sw, s.sh = w * .66, h * .74; z = legs + h / 2; cx = -w * .115
        P_ += [(box(name + "_b", w, .50, h, (0, 0, z), body), .010), (box(name + "_bz", s.sw + .10, .03, s.sh + .10, (cx, -.260, z), soft("tnbezel", "#f4e6c4", shade=(.78, .70, .80), lo=0., hi=1.2)), .006), (box(name + "_gl", s.sw, .02, s.sh, (cx, -.272, z), T.flat(name + "_grass", grass, 1.0)), .004)]
        px = w * .375
        for i, (dz, r) in enumerate(((.26, .062), (.09, .062))): P_.append((_cyl(f"{name}_k{i}", r, .05, (px, -.275, z + h * dz / .92), CHROME, (math.pi / 2, 0, 0)), .005))
        for i in range(5): P_.append((box(f"{name}_g{i}", w * .16, .02, .014, (px, -.258, z - h * (.10 + .055 * i)), T.flat("tngrille", "#4a2c22", 1.0)), 0))
        for x in (-1, 1):
            for y in (-1, 1): P_.append((rod(f"{name}_l{x}{y}", V((x * w * .38, y * .17, legs + .01)), V((x * w * .44, y * .21, 0)), .022, body, c="noline"), .005))
            P_.append((rod(f"{name}_a{x}", V((x * .03, .05, legs + h)), V((x * .30, .05, legs + h + .48)), .010, CHROME, c="noline"), .004))
        P_.append((_cyl(name + "_ab", .07, .05, (0, .05, legs + h + .02), CHROME), .005))
        for o, ol in P_: o.parent = s.root; _hull(o, ol, taper=0.0) if ol else None
        s.screen = _em(name + "_scr"); s.screen.parent = s.root; s.screen.location = (cx, -.285, z)

# ------------------------------------------------ recurring cast (use these, do not restyle them)
def fan(name="fn", seed=3): return Act(Char(name, shirt="#ff7a45", hair="#3a2a30"), seed)                      # today's viewer on the couch: orange shirt
def granny(name="gr", seed=9): return Act(Char(name, shirt="#b45ac0", hair="#d9d4e2"), seed)                   # second viewer: plum cardigan, silver hair
def player(name="pl", hair="#7a4a2a", seed=5, moustache=False): return Act(Char(name, shirt="#fbf7ee", hair=hair, moustache=moustache), seed)      # tennis whites; vary the hair
def tester(name="ts", hair="#c9853a", seed=7): return Act(Char(name, shirt="#dfeaf5", hair=hair), seed)        # white-coated ball tester
def official(name="of", seed=6):
    """stern club official: dark green blazer, straw hat, moustache"""
    a = Act(Char(name, shirt="#2f6b4f", hair="#a9a4b0", hair_style="none", moustache=True), seed); felt_hat(a.ch, "#f0dca0", "#6a3f8a"); return a
def local(name="lc", shirt="#e2466a", hair="#2b2430", seed=8): return Act(Char(name, shirt=shirt, hair=hair), seed)      # spectators, vary the shirts
