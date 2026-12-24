# "Why do clocks turn clockwise?" - medieval town: the first mechanical clock copies the shadow of a stick, then the stick goes and the direction stays.
# North is towards the camera (we look south): the shadow swings right -> towards us -> left, and on the dial above it the hand does 3 -> 6 -> 9: the same angle, the same way, in every frame.
import os, sys; os.environ["BLIGHT"] = "tower"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "barber3d"))
import look
look.PRESETS["tower"] = dict(top="#1d64d8", mid="#4f97ec", hor="#d6ecff", gnd="#a59b94", sun=(.36, .66, -.74), col="#fff0d6", tint=(1.03, 1.0, .94), k=1.0)
from common import *
from common import _em, _hull, _add, _cyl
from cast3d import puffs, pose_puffs, star
from sets import half_timber, barrel, cart, COBBLE, OAK as OAKT, TIMBER, SHING

# ================================================================ timing (TIMING.md): the only numbers to change when the voice moves
F0, F1 = 481, 709
GRAB = 508; SEAT = 540; SPIN = 546          # the last gear goes in ("mechanical" 540), first turn on "clocks" 553
CUT2 = 572; COPY = (586, 630)               # shadow and hand swing together ("the hand copy the shadow" 586-622)
CUT3 = 634; PULL = 641; TOSS = 651          # "stick" 640, "gone" 653
CATCH = 665; LAND = 672; JUMP = (669, 677)  # dog bites, dog lands; clockmaker hops off the mound
RUN = 684; CHEER = 679; ARROW = 682         # dog trots off; "direction" 676, "stayed" 685

# ================================================================ helpers
def key(f, ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def wp(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def grip(a, f, **t):
    for s, w in t.items():
        d = (a.ch.hand_world(s) - V(w)).length
        if d > .015: print(f"REACH {f} {a.ch.name}{s} {d:.3f}", flush=True)
def show(on, *os_):
    for r in os_:
        r = r.ch.root if isinstance(r, Act) else r
        for o in [r, *r.children_recursive]: o.hide_render = not on
def sm(n, c, **k): return soft("tw_" + n + c[1:], c, **{**dict(shade=(.58, .52, .74), lo=0., hi=1.25), **k})
def par(root, *os_, ol=0):
    for o in os_:
        o.parent = root
        if ol: _hull(o, ol, taper=0.0)
    return root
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
def prism(name, pts, y0, y1, mat, c=W):
    bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in pts]; b = [bm.verts.new((x, y1, z)) for x, z in pts]; bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((a[i], b[i], b[j], a[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return T.mesh_obj(name, bm, mat, c, smooth=False)

# ================================================================ the clock: big wheel behind the dial, a small gear, and the crank wheel; all turn about y
CX, CZ = -.28, 1.80; R1, N1, R2, N2, R3, N3 = .70, 40, .14, 8, .2625, 15
A12, A23 = D2(128), D2(100)                 # directions wheel -> small gear -> crank wheel, clockwise from 12
C1 = V((CX, .20, CZ)); C2 = C1 + pt(A12, R1 + R2); C3 = C2 + pt(A23, R2 + R3); HR = .145   # HR = radius of the crank handle
MH = .30; S = V((-.28, -.80, MH))              # the stick stands on a little walled mound, MH high
WALL = .62; DECK = .26

# ================================================================ set
STN = T.toon("tw_stone", "#ffffff", tex=P.tiles("tw_stone", "#d9c6a2", "#94805f", 5, bond=.5, seed=31)); STN2 = T.toon("tw_stone2", "#f1e3c2", gloss=.1); PLNK = T.toon("tw_plank", "#ffffff", tex=P.planks("tw_plank", "#d79a58", "#7a4a26", 4, size=512, vertical=False, grain=1.0))
SAND = T.toon("tw_sand", "#f3deaa", shadow=(.80, .72, .82)); POLE = T.toon("tw_pole", "#c08648"); ROPE = T.toon("tw_rope", "#e9cf94"); ROOF = T.toon("tw_roof", "#ffffff", tex=P.tiles("tw_roof", "#c8553c", "#7a2f2c", 7, bond=.5, seed=41))
WALLC = T.toon("tw_wallc", "#d8c39a", gloss=.1); DARK = T.flat("tw_dark", "#3a2c48"); LEAFG = T.toon("tw_grass", "#7cb84a")
def tower():
    w = 2.7; x = CX + .10; h = 5.4
    b = T.box("tw", (w, 2.6, h), (x, WALL + 1.3, h / 2), STN); T.uv_box(b, 1.7); t, d = MB(), MB()
    for sx in (-1, 1):
        for z in range(13): t.box((.46 if z % 2 else .30, .10, .36), (x + sx * (w / 2 - (.21 if z % 2 else .13)), WALL - .03, .22 + .41 * z))      # corner stones
    for z, q in ((.12, .30), (3.62, .24), (h, .40)): t.box((w + q, .22, .20), (x, WALL - .06, z))
    for i in range(9): t.box((.14, .20, .20), (x - w / 2 + .15 + i * (w - .3) / 8, WALL - .08, h - .22))
    t.obj("tw_t", STN2, W); X0, X1 = x - .42, x + .42
    prism("bf_f", [(x - .52, 3.95), (x + .52, 3.95), (x + .52, 4.72), *[(x + .52 * math.cos(math.pi * i / 10), 4.72 + .42 * math.sin(math.pi * i / 10)) for i in range(1, 10)], (x - .52, 4.72)], WALL - .06, WALL, STN2)      # belfry with its bell
    prism("bf_d", [(X0, 4.05), (X1, 4.05), (X1, 4.70), *[(x + .42 * math.cos(math.pi * i / 10), 4.70 + .33 * math.sin(math.pi * i / 10)) for i in range(1, 10)], (X0, 4.70)], WALL - .08, WALL - .06, DARK, "noline")
    bl = lathe("bell", [(0, .40), (.07, .39), (.11, .33), (.14, .16), (.20, .03), (.22, 0), (0, 0)], BRS, "noline", 32, smooth=True); bl.location = (x, WALL - .20, 4.30); _hull(bl, .012, taper=0.0); rod("bellr", (x, WALL - .2, 4.68), (x, WALL - .2, 5.0), .02, ROPE)
    T.cyl("tw_r", 2.25, 2.3, (x, WALL + 1.3, h + 1.25), ROOF, seg=4, r2=.05, rot=(0, 0, D2(45))); T.ell("tw_k", (.13,) * 3, (x, WALL + 1.3, h + 2.45), GOLD, seg=16, rings=10)
    for sx in (-1, 1):                                                           # slit windows, banners
        T.box(f"sl{sx}", (.16, .04, .52), (x + sx * .92, WALL - .01, 2.95), DARK); T.box(f"slf{sx}", (.30, .08, .07), (x + sx * .92, WALL - .03, 2.64), STN2); T.box(f"slg{sx}", (.30, .08, .07), (x + sx * .92, WALL - .03, 3.26), STN2)
def scaffold():
    """poles in front of the tower, a working deck on the right, a high deck with buckets, a ladder"""
    y0, y1 = -.02, .50; xs = (-1.22, 1.42)
    for i, x in enumerate(xs):
        for j, y in enumerate((y0, y1)): T.cyl(f"sp{i}{j}", .040, 3.5, (x, y, 1.75), POLE, seg=12)
        rod(f"sc{i}", (x, y0 - .1, 2.86), (x, y1 + .1, 2.86), .034, POLE)
        for q, z in enumerate((2.86, .16 if i else 1.0)): torus(f"sk{i}{q}", .050, .016, (x, y0, z), (.3, 0, 0), ROPE, seg=16, rs=6)
    rod("sb0", (-1.45, y0 - .05, 2.86), (1.65, y0 - .05, 2.86), .036, POLE); rod("sb1", (-1.45, y1, 2.86), (1.65, y1, 2.86), .036, POLE)
    for i in range(3): b = T.box(f"hd{i}", (3.0, .19, .05), (.10 + .03 * i, .03 + .21 * i, 2.925), PLNK); T.uv_box(b, 1.0)
    T.cyl("bk", .13, .22, (-.95, .15, 3.06), POLE, seg=18, r2=.16); T.cyl("bk1", .155, .03, (-.95, .15, 3.13), IRONP, seg=18, r2=.158); [T.box(f"bs{i}", (.26, .17, .13), (1.02 + .13 * (i // 2) - .14 * (i % 2 == 0), .15, 3.015 + .135 * (i // 2)), STN2) for i in range(3)]
    for i in range(3): b = T.box(f"ld{i}", (1.04, .23, .06), (1.02, -.38 + .24 * i, DECK - .03), PLNK); T.uv_box(b, .8)             # low deck he works on
    for i, x in enumerate((.58, 1.46)): T.box(f"lt{i}", (.09, .66, DECK - .06), (x, -.14, (DECK - .06) / 2), OAKT)
    for s_ in (-1, 1): rod(f"la{s_}", (1.60 + s_ * .15, -.22, 0), (1.46 + s_ * .15, .10, 3.35), .026, POLE)
    for i in range(9): u = (i + .7) / 10; q = V((1.60, -.22, 0)).lerp(V((1.46, .10, 3.35)), u); rod(f"lr{i}", q - V((.15, 0, 0)), q + V((.15, 0, 0)), .018, POLE)
    # the beam that carries the clock: two posts and a cross beam on the wall, behind the wheels
    for x in (CX - .30, CX + .30): T.box(f"cp{x:.1f}", (.13, .14, 2.72), (x, WALL - .08, 1.36), OAKT)
    T.box("cb", (1.9, .14, .15), (CX + .35, WALL - .16, C1.z), OAKT); T.box("cb2", (.80, .14, .13), ((C2.x + C3.x) / 2, WALL - .16, (C2.z + C3.z) / 2), OAKT); T.box("cb3", (.12, .16, 1.30), (C3.x + .02, WALL - .10, .65), OAKT)
def square():
    g = T.box("cob", (60, 40, .12), (0, 8, -.06), COBBLE); T.uv_box(g, 1.6)
    for i, (x0, x1, h, k, y) in enumerate(((-6.4, -2.35, 4.6, 1, 3.2), (2.75, 6.6, 4.9, 2, 3.4), (-10.8, -6.5, 5.6, 4, 2.4), (6.8, 11, 5.6, 5, 2.6), (-3.4, .4, 5.2, 3, 11), (.8, 4.4, 5.6, 8, 12))): half_timber(x0, x1, h, k, c=FAR, y=y)
    T.cyl("chs", 1.3, 8, (3.0, 26, 9), SHING[1], c=FAR, seg=4, r2=.05, rot=(0, 0, D2(45)))
    for i, (x, y, rx, rz, c) in enumerate(((-30, 90, 50, 22, "#7fc06a"), (40, 100, 60, 26, "#8fb8d8"))): T.ell(f"hl{i}", (rx, 20, rz), (x, y, -2), tc(c, (.75, .75, .88)), c=FAR)
    for i, q in enumerate(((-26, 110, 40, 6), (22, 120, 34, 6), (4, 125, 60, 7), (-50, 120, 58, 9), (48, 120, 66, 8))): cloud(f"cl{i}", *q, 90 + i)
    barrel("ba0", -1.62, .15, s_=.9); barrel("ba1", -1.98, -.10, s_=.75); barrel("ba2", 2.15, .25, s_=.9); cart("ct", -3.3, 1.0, c=FAR, yaw=D2(10)); tree("tr", 3.9, 2.0, 2.0, c=FAR, r=.8, seed=5)
    for i, (x, y) in enumerate(((2.25, -.55), (-2.45, -.15), (1.55, -1.55))): planter(f"pl{i}", x, y, r=.20, h=.28, flowers=("#ff6f91", "#ffd23f", "#ff6f91")[i])
    o = lathe("sand", [(0, .008), (.64, .008), (.70, -.02), (0, -.02)], SAND, W, 48); o.location = S                              # pale earth on a walled mound: the stick stands in the ground
    o = lathe("mnd", [(0, -.004), (.70, -.004), (.76, -.05), (.76, -MH), (0, -MH)], LEAFG, W, 48); o.location = S
    for j in range(2):
        for i in range(17): a = math.tau * (i + .5 * j) / 17; q = box(f"mw{j}{i}", .272, .10, MH / 2 - .012, (S.x + math.sin(a) * .745, S.y + math.cos(a) * .745, MH * (.25 + .5 * j) - .012), (STN2, WALLC)[(i * 3 + j) % 4 == 1], .025, c=W); q.rotation_euler = (0, 0, -a)
    for i in range(16): a = i * 2.399; r_ = .705 + .02 * math.sin(i * 5); q = T.ell(f"tf{i}", (.075, .055, .05), (S.x + math.cos(a) * r_, S.y + math.sin(a) * r_, MH - .005), LEAFG, seg=10, rings=6)
    m = [tc(c) for c in ("#d8453a", "#fff0c8", "#3f7f9a", "#e8a03a")]                                                                   # bunting between houses and tower
    for j, (a, b) in enumerate(((V((-4.4, 3.0, 4.5)), V((-1.5, .7, 4.9))), (V((1.15, .7, 4.9)), V((4.4, 3.2, 4.6))))):
        for i in range(11): u = (i + .5) / 11; p = a.lerp(b, u) - V((0, 0, .5 * math.sin(math.pi * u))); prism(f"bu{j}{i}", [(p.x - .13, p.z), (p.x + .13, p.z), (p.x, p.z - .30)], p.y, p.y + .012, m[(i + j) % 4], FAR)
def toolbox(x, y):
    """his open crate in the foreground: spare gears, mallet, a roll of plans"""
    e = _em("tbx"); e.location = (x, y, 0); e.rotation_euler = (0, 0, .22); P_ = [box("tx0", .74, .40, .04, (0, 0, .03), WOODP, .01)]
    for sy in (-1, 1): P_ += [box(f"tx1{sy}{j}", .76, .035, .115, (0, sy * .20, .085 + .13 * j), (WOODP, OAK2)[j], .012) for j in range(2)]
    for sx in (-1, 1): P_ += [box(f"tx2{sx}", .035, .40, .25, (sx * .365, 0, .15), OAK2, .012)]
    a = gear("tg0", .17, 12, .05, spokes=2); a.location = (-.18, -.02, .30); a.rotation_euler = (-.35, .1, .15); b = gear("tg1", .12, 9, .05, soft("tw_cop2", "#e0703a", shade=(.62, .42, .46), lo=0., hi=1.2, gloss=.6), spokes=2); b.location = (.05, .08, .29); b.rotation_euler = (-.3, .3, -.2); h = hammer("thm", .34); h.location = (.17, .02, .20); h.rotation_euler = (1.25, .35, -.25); par(e, a, b, h); par(e, *P_, ol=.007)
    g = gear("tg2", .15, 11, .05, spokes=2); g.location = (x - .56, y + .02, .035); g.rotation_euler = (math.pi / 2, 0, .3)
tower(); scaffold(); square(); toolbox(-.42, -2.28)

DL = Dial("dl", r=.56, numbers="roman", minute=False); DL.root.location = (CX, .02, CZ); DL.hh.scale = (1.45, 1, 1.58)
G1 = gear("g1", R1, N1, .06, spokes=3); G1.location = C1; G2 = gear("g2", R2, N2, .09, soft("tw_cop", "#e0703a", shade=(.62, .42, .46), lo=0., hi=1.2, gloss=.6), spokes=2); G3 = gear("g3", R3, N3, .06, spokes=3); G3.location = C3
AX = [_cyl("ax1", .045, .34, (CX, .28, CZ), IRONP, (math.pi / 2, 0, 0)), _cyl("ax2", .026, .34, (C2.x, .26, C2.z), IRONP, (math.pi / 2, 0, 0)), _cyl("ax3", .040, .34, (C3.x, .28, C3.z), IRONP, (math.pi / 2, 0, 0))]
CR = _em("crank"); CR.location = C3; b = box("cr_a", .05, .03, HR + .05, (0, -.09, HR / 2), IRONP, .008); h = _cyl("cr_h", .024, .17, (0, -.18, HR), WOODP, (math.pi / 2, 0, 0)); k = _cyl("cr_k", .045, .10, (0, -.07, 0), IRONP, (math.pi / 2, 0, 0)); par(CR, b, h, k, ol=.005)
DRUM = .10; wt = _em("wt"); par(wt, lathe("wt_b", [(0, .22), (.05, .22), (.085, .18), (.10, .10), (.10, 0), (0, 0)], STONE, "noline", 28, smooth=True), torus("wt_r", .035, .010, (0, 0, .245), (math.pi / 2, 0, 0), IRONP, c="noline", seg=18, rs=8), ol=.006)      # stone weight: sinks as the wheel turns
WR = rod("wrope", (0, 0, 0), (0, 0, 1), .010, ROPE, c="noline")
def clock(a, small=True):
    """everything geared to the hand angle a (clockwise). Tooth i of a gear with n teeth sits at angle 2 pi i / n + turn (+ a small offset), so meshing pairs keep tooth against gap"""
    DL.set(a, 0); G1.rotation_euler.y = a; p1, p2, p3 = math.tau / N1, math.tau / N2, math.tau / N3; o1, o2, o3 = p1 / 8, p2 / 8, p3 / 8
    u = ((A12 - o1 - a) / p1) % 1.0; r2 = A12 + math.pi - o2 + p2 * (u + .5); G2.rotation_euler.y = r2                    # tooth phase at the contact point; opposite turning
    v = ((A23 - o2 - r2) / p2) % 1.0; r3 = A23 + math.pi - o3 + p3 * (v + .5)
    base = a * N1 / N3; r3 += round((base - r3) / p3) * p3; G3.rotation_euler.y = r3; CR.rotation_euler.y = r3 + CR0
    z = 1.02 - DRUM * (a - A0); wt.location = (CX + DRUM, .34, z - .28); T.stick(WR, V((CX + DRUM, .34, z - .02)), V((CX + DRUM, .34, CZ)), .010); return CR.matrix_basis
CR0 = 0.0
def handle(): bpy.context.view_layer.update(); return CR.matrix_world @ V((0, -.215, HR))

STK = Stick("sk", h=.92, r=.040); STK.root.location = S + V((0, 0, .012)); STK.ring(.60, 12, .055)
for o in STK.stones: o.parent = None; o.location = V(o.location) + S
SKB = _em("skb"); SKB.parent = STK.root; [setattr(o, "parent", SKB) for o in list(STK.root.children) if o not in (STK.sh, SKB)]       # the wooden part, so it can fly away from its shadow

class Dog:
    """town mutt, nose to +x, feet on z = 0 of the root"""
    def __init__(s, n="dog"):
        s.r = _em(n); B_, E_, O = sm("dg", "#e8a85a"), sm("dg2", "#7a4630"), (0, 0, 0); WH = sm("dg3", "#fff1d6")
        s.b = _em(n + "bd"); s.b.parent = s.r; par(s.b, melt(n + "b", [((0, 0, 0), (.20, .105, .11), O), ((.13, 0, .02), (.12, .11, .13), O), ((-.15, 0, 0), (.11, .10, .105), O), ((.21, 0, .10), (.08, .075, .11), (0, .5, 0))], B_), ol=.009)
        s.h = _em(n + "h"); s.h.parent = s.b; s.h.location = (.27, 0, .20); par(s.h, melt(n + "hd", [((0, 0, .03), (.125, .12, .12), O), ((.11, 0, -.02), (.09, .07, .06), O)], B_), T.ell(n + "sn", (.055, .060, .042), (.165, 0, -.032), WH, c="noline", seg=18, rings=12), ol=.009)
        par(s.h, T.ell(n + "no", (.030, .034, .026), (.215, 0, .008), T.flat("limb_ink", INK), c="noline", seg=14, rings=10))
        for q in (-1, 1):
            e = T.ell(f"{n}e{q}", (.022, .030, .042), (.098, q * .058, .070), T.flat("tw_wh", "#ffffff"), c="noline", seg=16, rings=10); par(s.h, e, ol=.005); par(s.h, T.ell(f"{n}p{q}", (.012, .015, .022), (.116, q * .060, .066), T.flat("limb_ink", INK), c="noline", seg=12, rings=8))
        s.ear = []
        for q in (-1, 1): a = _em(f"{n}ea{q}"); a.parent = s.h; a.location = (-.02, q * .105, .10); par(a, T.ell(f"{n}er{q}", (.050, .022, .085), (-.01, q * .012, -.070), E_, c="noline", seg=16, rings=10), ol=.007); s.ear.append(a)
        s.t = _em(n + "t"); s.t.parent = s.b; s.t.location = (-.23, 0, .06); par(s.t, T.ell(n + "tl", (.030, .030, .105), (-.02, 0, .09), E_, c="noline", seg=14, rings=10), ol=.007); s.L = []
        for i, (x, y) in enumerate(((.17, -.070), (.17, .070), (-.17, -.070), (-.17, .070))):
            l = T.mesh_obj(f"{n}l{i}", T.bm_cyl(1, 1, 12), B_, "noline"); l2 = T.mesh_obj(f"{n}L{i}", T.bm_cyl(1, 1, 12), bpy.data.materials["char_outline"], "noline"); l.parent = l2.parent = s.r; bmf = l2.data; [setattr(p, "vertices", tuple(reversed(p.vertices))) for p in bmf.polygons]; bmf.update()
            p = T.ell(f"{n}w{i}", (.045, .036, .028), (0, 0, 0), WH, c="noline", seg=14, rings=8); par(s.r, p, ol=.007); s.L.append((x, y, l, l2, p))
    def pose(s, x, y, z=0., yaw=0., f=0, mode="stand", ph=0., pitch=0., nod=0., ear=0.):
        s.r.location = (x, y, z); s.r.rotation_euler = (0, 0, D2(yaw)); H = .30; bk = (0, 0)
        if mode == "sit": s.b.location = (-.02, 0, .245); s.b.rotation_euler = (0, -.62, 0); s.h.rotation_euler = (0, .62 + nod, .12 * math.sin(f * .1))
        else: s.b.location = (0, 0, H + (.03 * math.sin(ph * math.tau) if mode == "run" else 0)); s.b.rotation_euler = (0, -pitch, 0); s.h.rotation_euler = (0, .6 * pitch + nod, 0)
        s.t.rotation_euler = (.75 * math.sin(f * .85), -.5, 0); [setattr(e, "rotation_euler", (q * (.10 + ear), 0, 0)) for e, q in zip(s.ear, (-1, 1))]; Mb = Matrix.Translation(s.b.location) @ s.b.rotation_euler.to_matrix().to_4x4()
        for i, (lx, ly, l, l2, p) in enumerate(s.L):
            hp = Mb @ V((lx, ly, -.03)); fr = lx > 0
            if mode == "sit": ft = V((.17, ly * 1.1, .02)) if fr else V((-.03, ly * 1.6, .02)); hp = hp if fr else V((-.12, ly * 1.3, .13))
            elif mode == "run": c = ph + (0 if fr else .45) + (.08 if ly > 0 else 0); ft = V((lx + .16 * math.cos(c * math.tau), ly, .02 + .10 * max(0, math.sin(c * math.tau))))
            elif mode == "leap": ft = hp + V((.17, 0, -.05)) if fr else hp + V((-.17, 0, -.10))
            else: ft = V((lx, ly, .02))
            T.stick(l, hp, ft, .030); T.stick(l2, hp, ft, .0375); p.location = ft + V((.015, 0, 0)); p.rotation_euler = (0, -pitch if mode == "leap" else 0, 0)
    def mouth(s): bpy.context.view_layer.update(); return s.h.matrix_world @ V((.17, 0, -.070))
dog = Dog()

# ================================================================ cast
cm = clockmaker(); v1 = townswoman("v1", "#e2574a", seed=6); v3 = townsman("v3", "#e8a83a", "#3f7f5a", seed=9, moustache=True)
PF = puffs(7); ST = [star(f"cst{i}", ("#ffd84a", "#fff6c8")[i % 2]) for i in range(7)]
def arrow_mesh(n=40):
    """big curved arrow round the clock, drawn clockwise; rebuilt every frame"""
    bm = bmesh.new()
    for i in range(n + 3): [bm.verts.new((0, 0, i)) for _ in range(2)]
    bm.verts.ensure_lookup_table()
    for i in range(n - 1): bm.faces.new((bm.verts[2 * i], bm.verts[2 * i + 1], bm.verts[2 * i + 3], bm.verts[2 * i + 2]))
    bm.faces.new((bm.verts[2 * n], bm.verts[2 * n + 1], bm.verts[2 * n + 2])); return bm
ARN = 40; AR = T.mesh_obj("arw", arrow_mesh(), T.flat("tw_arw", "#ff5a2b", 1.0), "noline", smooth=False); ARO = T.mesh_obj("arwo", arrow_mesh(), T.flat("limb_ink", INK), "noline", smooth=False)
[setattr(o, "visible_shadow", False) for o in (AR, ARO)]
def arrow(a0, a1, R, w):
    for o, e, y in ((AR, 0, -.14), (ARO, .016, -.13)):
        co = []; th = (w * 2.3) / R; ab = max(a0 + .01, a1 - th)
        for i in range(ARN): a = lerp(a0 - e / R, ab, i / (ARN - 1)); q = (w * (.45 + .55 * i / (ARN - 1)) + e); co += [*pt(a, R - q, y), *pt(a, R + q, y)]
        co += [*pt(ab - e * 1.0 / R, R - w * 2.1 - e * 2.0, y), *pt(ab - e * 1.0 / R, R + w * 2.1 + e * 2.0, y), *pt(a1 + e * 2.2 / R, R, y), 0, 0, 0, 0, 0, 0, 0, 0, 0]
        o.data.vertices.foreach_set("co", co); o.data.update(); o.location = (CX, 0, CZ)

# ================================================================ story
A0 = D2(100); A1 = D2(214)
def ang(f):
    """one angle for the shadow AND the hand"""
    if f < CUT2: return A0 - D2(9) * (1 - ss((f - SPIN) / 9))
    if f < COPY[0]: return A0
    if f < COPY[1] + 4: u = (f - COPY[0]) / (COPY[1] + 4 - COPY[0]); return lerp(A0, A1, u + .06 * math.sin(math.tau * u) * -1)
    return A1 + D2(2.1) * (f - COPY[1] - 4)
def shlen(a): return .40 + .15 * min(1.2, abs(a - math.pi) / (math.pi / 2)) ** 1.6
def feet_hop(f, s, amp): h = abs(math.sin((f + s) * .36)); return amp * h
def shot_build(f):
    a = ang(f); clock(a); STK.set(a, shlen(a)); cm.at(.66, -.14, -14, DECK)
    k = ss((f - GRAB) / (SEAT - 5 - GRAB)); push = ss((f - SEAT + 5) / 5)
    p = mix(V((.56, -.50, .92)), C2 + V((.03, -.24, 0)), k, .06) + V((.01 * math.sin(f * .3), 0, .012 * math.sin(f * .21))) * (1 - k)
    if f >= SEAT - 5: p = p.lerp(C2, push)
    G2.location = p
    if f < SPIN: G2.rotation_euler.y = lerp(.9, G2.rotation_euler.y % (math.tau / N2), k)
    g = p + V((0, -.055, 0)); off = V((.10, 0, -.07)); hl = g + V((.13, 0, -.03)); hr = g + V((-.13, 0, -.03)); t = f - SPIN
    if t > -3:                                                                        # lets go, flicks it round
        q = ss((t + 3) / 5); fl = ss((t - 1) / 7); hr = mix(hr, C2 + V((-.10 + .20 * fl, -.07, .12)), q, 0); hl = mix(hl, wp(cm, (.30, -.14, 1.02)), ss((t + 2) / 8))
    e = "smile" if f < SEAT - 6 else "nervous" if f < SEAT else "grin"
    cm.pose(f, e, armL=hl, armR=hr, look=-1 if f > GRAB + 10 and f < SEAT + 4 else 0, head_yaw=key(f, [(GRAB, .10), (SEAT - 8, -.36), (SEAT + 3, -.30), (SEAT + 11, .08)]), head_nod=key(f, [(F0, .10), (GRAB, .06), (SEAT, .0)]), head_tilt=.05 * math.sin(f * .16), lean=.10 * push * (1 - ss((f - SEAT - 3) / 6)))
    v1.at(-1.0, -.38, 34); v1.pose(f, "smile" if f < SEAT else "happy", look=1, head_yaw=.15 + .06 * math.sin(f * .1), head_nod=-.10, armL=(.12, -.24, .76 + .04 * (f > SEAT) * math.sin(f * .7)), armR=(-.06, -.25, .76))
    v3.at(1.14, -.78, -36); v3.pose(f, "skeptical" if f < SEAT + 2 else "smile", look=-1, head_yaw=-.12, armL=(.10, -.20, .72), armR=(-.10, -.20, .74))
    dog.pose(.74, -1.42, 0, 150, f, "sit", nod=-.12)
def shot_copy(f):
    a = ang(f); clock(a); STK.set(a, shlen(a)); G2.location = C2; H = handle(); cm.at(.96, -.30, -28, DECK)
    e = "smile" if f < COPY[0] - 4 else "smug" if f < COPY[0] + 22 else "grin"; w = math.sin(math.pi * 0)
    up = ss((f - CUT2 - 2) / 8); sh_ = STK.tip(); d = (sh_ - wp(cm, (.0, 0, .85))).normalized()
    lk = math.sin((f - COPY[0]) * .20)                                                # eyes: shadow, dial, shadow
    cm.pose(f, e, armR=H, armL=mix(wp(cm, (.18, -.10, .55)), wp(cm, (.13, -.36, .74 + .02 * math.sin(f * .3))), up), look=-1, head_yaw=-.10 + .07 * lk, head_nod=.05 + .09 * lk, head_tilt=-.05 + .04 * lk, lean=.05 + .04 * math.sin(CR.rotation_euler.y), bob=.012 * math.sin(CR.rotation_euler.y))
    grip(cm, f, R=H); dog.pose(.92, -1.50, 0, 165, f, "sit", nod=-.10 + .08 * math.sin(f * .12), ear=.05)
    show(False, v1, v3)
MX, MY = S.x - .30, S.y - .10
def dog_at(f):
    """waits, crouches, leaps, bites, lands, runs off with it"""
    if f < TOSS - 2: dog.pose(-1.78, -.62, 0, 12, f, "sit", nod=-.15, ear=.1)
    elif f < TOSS + 4: dog.pose(-1.78, -.62, 0, 12, f, "stand", pitch=-.10 * ss((f - TOSS + 2) / 5), nod=-.25)
    elif f < LAND: q = (f - TOSS - 4) / (LAND - TOSS - 4); dog.pose(lerp(-1.80, -1.84, q), lerp(-.62, -.72, q), .66 * math.sin(math.pi * q ** .85), lerp(12, -52, ss((q - .35) / .6)), f, "leap", pitch=lerp(.75, -.10, ss(q * 1.2)), nod=-.2 * (1 - q), ear=.5 * math.sin(math.pi * q))
    elif f < RUN: q = f - LAND; dog.pose(-1.84, -.72, .05 * abs(math.sin(q * .55)), -52, f, "stand", nod=-.18 + .06 * math.sin(q * .55), ear=.15)
    else: q = f - RUN; dog.pose(-1.84 - .05 * q, -.72, 0, lerp(-52, -172, ss(q / 6)), f, "run", ph=q * .11, ear=.35, nod=-.15)
_cp = []
def catch_point():
    if not _cp: dog_at(CATCH); _cp.append(dog.mouth())
    return _cp[0]
W1 = Walk([(2.7, -1.02), (.63, -1.02)], TOSS + 13, CHEER + 4, .30); W3 = Walk([(3.2, -.66), (1.08, -.66)], TOSS + 15, CHEER + 6, .30)
def shot_gone(f):
    a = ang(f); clock(a); G2.location = C2; t = f - PULL; held = f < TOSS
    # the stick: wiggled, pulled, thrown over his shoulder, caught
    st = math.exp(-max(0, t) / 4); p0 = V(S); wig = .05 * math.sin(f * 1.7) * ss((f - CUT3) / 3) * (t < 0); lift = eo(t / 5, 3) * .34 if t > 0 else 0; bk = ss((f - TOSS + 5) / 5)
    ax = V((wig + .10 * ss(t / 5), -.05 * ss(t / 5), 1)).normalized(); base = S + V((-.08 * ss(t / 4) * (1 - bk), 0, .012 + lift))
    ax = V((ax.x - .22 * bk, ax.y, ax.z)).normalized(); mid = base + ax * .60 + V((0, -.14 * bk, .06 * bk))
    CP = catch_point()
    if not held:
        u = (f - TOSS) / (CATCH - TOSS); r0 = -.12; spin = r0 - math.tau * 1.0 * min(1, u) - (math.pi / 2 - .24) * min(1, u)
        A_ = S + V((-.072, -.170, .996)); mid = A_.lerp(CP, u) + V((.20 * math.sin(math.pi * min(1, u * 3.5)), .44 * ss(u * 4) * (1 - ss((u - .55) / .45)), 4 * .62 * u * (1 - u))); ax = V((math.sin(spin), 0, math.cos(spin)))
    # dog: waits, runs in, leaps, bites, lands, runs off with it
    dog_at(f)
    if f >= CATCH: mid = dog.mouth(); yw = dog.r.rotation_euler.z; ax = V((1, 0, 0)).lerp(V((math.cos(yw + 1.5), math.sin(yw + 1.5), .10)), ss((f - CATCH + 1) / 4)).normalized()
    c = mid - ax * .55; SKB.parent = None; SKB.matrix_world = Matrix.Translation(c) @ V((0, 0, 1)).rotation_difference(ax).to_matrix().to_4x4()
    STK.set(a, shlen(a) * (1 - ss((t - 0) / 4)) if t < 4 else .01); STK.sh.hide_render = t >= 4
    for i, o in enumerate(ST):                                                       # little burst when the dog bites
        u = (f - CATCH) / 10; show(0 <= u < 1, o)
        if 0 <= u < 1: q = i * math.tau / 7 + .3; o.location = CP + V((math.cos(q) * .46 * eo(u + .1, 2.4), -.22, math.sin(q) * .46 * eo(u + .1, 2.4))); o.scale = (.085 * math.sin(math.pi * min(1, u * .8 + .2)),) * 3; o.rotation_euler = (0, 2 * u + i, 0)
    # the clockmaker
    tr = ss((f - TOSS - 6) / 9); up = ss((f - CHEER + 5) / 8); j = max(0, min(1, (f - JUMP[0]) / (JUMP[1] - JUMP[0]))); hop = lerp(MH, 0, j) + .95 * j * (1 - j) + feet_hop(f - JUMP[1] - 6, 0, .08) * (f > JUMP[1] + 6)
    cm.at(lerp(MX, -1.08, j), lerp(MY, -1.12, j), lerp(52, 24, tr), hop); sq = math.exp(-abs(f - JUMP[0] + 1) / 1.6) + 1.3 * math.exp(-abs(f - JUMP[1] - 1) / 1.6); str_ = (t < 0) * ss((f - CUT3) / 4)
    if held: g1_, g2_ = base + ax * lerp(.68, .54, ss(t / 4)), base + ax * lerp(.80, .66, ss(t / 4))
    if held and bk > 0: g1_, g2_ = mix(g1_, mid - ax * .14, bk), mix(g2_, mid - ax * .02, bk)
    q = f - TOSS; fin = S + V((-.09, -.17, .87)); dust = math.sin(q * 1.15)
    if held: hl, hr = g1_, g2_
    else:
        d1, d2 = wp(cm, (.03 + .05 * dust, -.27, .86 + .05 * dust)), wp(cm, (-.03 - .0 * dust, -.27, .86 - .05 * dust)); k1 = ss(q / 8); hl, hr = mix(fin, d1, k1, .30), mix(fin + V((-.02, 0, .10)), d2, k1, .34)
        hl = mix(hl, wp(cm, (.30, -.10, 1.16 + .03 * math.sin(f * .7))), up); hr = mix(hr, wp(cm, (-.31, -.08, 1.10 + .03 * math.sin(f * .7 + 1))), up)
    e = "pained" if t < 1 else "grin" if t < 9 else "smug" if f < CHEER - 2 else "laugh"
    cm.pose(f, e, armL=hl, armR=hr, look=1 if f < CHEER - 2 and t > 8 else 0, lean=.20 * str_ - .07 * ss(t / 4) * (1 - ss((f - TOSS - 3) / 6)), bob=-.05 * str_ + .02 * ss(t / 4) * (1 - tr) - .045 * sq, squash=1 - .06 * str_ - .07 * sq + .05 * math.exp(-abs(t - 2) / 2) * (t >= 0), head_yaw=key(f, [(CUT3, -.35), (TOSS, -.42), (TOSS + 12, .10), (CHEER - 2, .25), (CHEER + 6, -.05)]), head_nod=key(f, [(PULL, .12), (PULL + 5, -.10), (TOSS + 8, .04), (CHEER - 4, -.22), (CHEER + 5, -.06)]), head_tilt=.06 * math.sin(f * .25))
    if held: grip(cm, f, L=hl, R=hr)
    for w in (cm, v1, v3):                                                             # the stick may never touch anyone
        mw = w.ch.head.matrix_world.inverted(); q = min((V((e.x / RX, e.y / RY, e.z / (RZ * (1.5 if e.z > 0 else 1)))).length for e in (mw @ (c + ax * (.92 * j / 30)) for j in range(31))))
        mt = w.ch.torso.matrix_world.inverted(); q2 = min((V((e.x / .136, e.y / .115, e.z / .212)).length for e in (mt @ (c + ax * (.92 * j / 30)) for j in range(31))))
        if min(q, q2) < 1.12 and f < F1 - 10 and w is cm: print(f"HIT {f} {w.ch.name} head {q:.2f} body {q2:.2f}", flush=True)
    if 0 <= t < 14: pose_puffs(PF, S + V((0, -.03, .10)), .44, (t + 1) / 15, .06); show(True, *PF)
    # the town
    for i, (v, w, x, y, yw) in enumerate(((v1, W1, .63, -1.02, -18), (v3, W3, 1.08, -.66, -24))):
        if f < w.f1: w.go(v, f, yaw_end=yw, expr=("smile", "grin", "smile")[i], head_nod=-.06); continue
        t0 = w.f1; k = ss((f - t0 + 1) / 5); h = feet_hop(f - t0, 0, .10); ar = 1.10 + .05 * math.sin(f * .8 + i); v.at(x, y, yw, h)
        v.pose(f, ("laugh", "grin", "happy")[i], armL=mix(wp(v, (.175, 0, .53)), wp(v, (.29, -.08, ar)), k), armR=mix(wp(v, (-.175, 0, .53)), wp(v, (-.29, -.08, ar + .03)), k), head_nod=-.10 * (1 - .5 * k), head_tilt=.07 * math.sin(f * .3 + 2 * i) * k)
    on = f >= ARROW; show(on, AR, ARO)
    if on: g = eo((f - ARROW) / 14, 2.2); s0 = D2(-62); arrow(s0, s0 + D2(12) + D2(142) * g, .90, .050 * min(1, (f - ARROW + 2) / 5))

# ================================================================ cameras
CAMS = [(F0, 0, CUT2, (.55, -8.8, 1.80), (.06, 0, 2.45), 44, (-.10, -6.7, 1.70), (.09, 0, 1.56), 45, -.5, 4.5, V((.3, 0, 1.3)), .15),
        (CUT2, 0, CUT3, (.22, -6.60, 3.62), (.08, -.30, .57), 37.5, (.06, -6.42, 3.53), (.08, -.30, .57), 37.5, .4, 5.0, V((.1, -.4, 1.0)), .1),
        (CUT3, 0, F1, (2.75, -6.5, 3.05), (-.84, -.45, 1.17), 38.5, (2.65, -6.5, 3.0), (-.84, -.45, 1.18), 38.5, -.4, 5.0, V((-.4, -.7, 1.2)), 0.0),
        (LAND + 1, 18, F1, (1.0, -7.2, 2.15), (-.09, -.40, 1.26), 46, (.45, -7.1, 2.0), (-.09, -.40, 1.28), 45.5, -.4, 5.0, V((-.2, -.7, 1.2)), 0.0)]
KICKS.append((SEAT, .5)); KICKS.append((PULL, .5))
def anim(f):
    s = 0 if f < CUT2 else 1 if f < CUT3 else 2; show(True, v1, v3, cm); show(False, *PF, *ST, AR, ARO); STK.sh.hide_render = False
    if s < 2: SKB.parent = STK.root; SKB.matrix_basis = Matrix.Identity(4)
    cams(f, CAMS); (shot_build, shot_copy, shot_gone)[s](f)
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), len(bpy.data.objects)); sc.eevee.shadow_pool_size = "128"
    run(anim, soft={AR, ARO})
