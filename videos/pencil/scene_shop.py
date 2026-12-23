# "Why are pencils yellow?" - the 1800s pencil workshop.
# Part A: the maker proudly shows a bare-wood pencil; then a shady rival paints over a knotty, cracked one and gets found out.
# Part B: three rival makers frantically paint pencils yellow while our maker looks in through the window.
import os; os.environ["BLIGHT"] = "interior"
from common import *; from common import _em, _hull, _add

# ================================================================ timing: every beat of the acting in one place
A0, A1 = 41, 216                      # part A, whole range (on screen 45-211)
A_LIFT = 72                           # the bare pencil goes up, stands tall on "best" (88)
A_WOW = 89                            # customer lights up, sparkles
A_CUT = 146                           # cut to the rival, "Paint" (148)
A_P1, A_P1E = 149, 160                # first red stroke along the wood
A_P2, A_P2E = 164, 172                # second stroke, covers the streaks
A_SHOW = 172                          # pencil offered to the customer
A_S, A_SE = 184, 197                  # knife scrapes the paint off: "cheap" (187) "wood" (196)
A_UGH = 200                           # disgust
B0, B1 = 716, 850                     # part B, whole range (on screen 720-845)
B_WALK, B_ARR = 722, 750              # maker strolls up outside
B_SEE = 757                           # sees them: shock ("other companies", 764)
B_MAD = 788                           # annoyed ("painting their pencils", 790)

# ================================================================ set (camera looks toward +y)
BT = 0.60                             # bench top
YW = 2.40; WX, WZ0, WZ1 = 0.88, 1.12, 2.50; OZ = 0.42                # back wall, window opening, street level outside
BLUE = T.toon("sh_blue", "#ffffff", tex=P.planks("sh_blue", "#d9603c", "#4a1c18", 3, size=256, knots=False, nails=False))
PLANK = T.toon("sh_plank", "#ffffff", tex=P.planks("sh_plank", "#e2a860", "#7a4a24", 4, size=512))
PALE = T.toon("sh_pale", "#ffffff", tex=P.planks("sh_pale", "#f0c88e", "#9a6a3c", 3, size=256, nails=False))
CRATEM = T.toon("sh_crate", "#ffffff", tex=P.planks("sh_crate", "#c4683a", "#4f2416", 4, vertical=False, size=512))
BENCHM = T.toon("sh_bench", "#ffffff", tex=P.planks("sh_bench", "#b8743c", "#4f2c16", 4, vertical=False, size=512, grain=1.2))
IRON = T.toon("sh_iron", "#4d5468", shadow=(0.55, 0.55, 0.8), gloss=0.35)
def turned(name, prof, mat, loc, c=W, seg=20, smooth=False): o = lathe(name, prof, mat, c, seg, smooth); o.location = loc; return o

class Group:
    """remembers everything built inside the with-block so it can be switched off in one go"""
    def __enter__(s): s.b = {o.name for o in bpy.data.objects}; return s
    def __exit__(s, *a): s.o = [o for o in bpy.data.objects if o.name not in s.b]; s.on = None
    def show(s, on):
        if s.on != on:
            for o in s.o: o.hide_render = not on
            s.on = on
class Pens:
    """many static pencils in one mesh"""
    def __init__(s, mats): s.bm = bmesh.new(); s.m = mats
    def add(s, c, d, L, r, k=0, sharp=True, spin=0.0):
        R = V(d).normalized().to_track_quat("Z", "Y").to_matrix(); t = r * 4.5 if sharp else 0; prof = [(r, -L / 2), (r, L / 2 - t)] + ([(r * 0.32, L / 2 - t * 0.32), (r * 0.04, L / 2)] if sharp else [])
        rows = [[s.bm.verts.new(V(c) + R @ V((q * math.cos(math.tau * i / 6 + spin), q * math.sin(math.tau * i / 6 + spin), z))) for q, z in prof] for i in range(6)]
        for i in range(6):
            a, b = rows[i], rows[(i + 1) % 6]
            for j in range(len(prof) - 1): s.bm.faces.new((a[j], b[j], b[j + 1], a[j + 1])).material_index = (k, 1, 2)[j]
        s.bm.faces.new([q[0] for q in rows][::-1]).material_index = 1; e = s.bm.faces.new([q[-1] for q in rows]); e.material_index = 2 if sharp else 1
    def obj(s, name, ol=0.0045):
        """drawn with a hull outline: Freestyle would turn a pile of thin things into a black mess"""
        s.bm.normal_update(); o = T.mesh_obj(name, s.bm, s.m, "noline", smooth=False); _hull(o, ol, taper=0.0); return o
WOODT = soft("sh_pw", "#f0bd7e", shade=(0.68, 0.48, 0.50), lo=0.0, hi=1.2); WOODT2 = soft("sh_pw2", "#dba466", shade=(0.68, 0.48, 0.50), lo=0.0, hi=1.2); LEADT = T.toon("sh_pl", "#3a3a4a"); YELT = soft("sh_py", "#ffae18", shade=(0.80, 0.52, 0.42), lo=0.0, hi=1.2, gloss=0.5)
BARE = [WOODT, WOODT2, LEADT]; YEL = [YELT, WOODT, LEADT]
def pot(name, x, y, z, col, r=0.075, h=0.12, paint=None, c=W):
    o = turned(name, [(0, 0), (r * 0.92, 0), (r, h * 0.25), (r, h * 0.86), (r * 1.10, h * 0.9), (r * 1.10, h), (r * 0.94, h), (r * 0.94, h * 0.84), (0, h * 0.84)], tc(col), (x, y, z), c, 22)
    if paint:
        T.cyl(name + "_p", r * 0.95, 0.006, (x, y, z + h * 0.87), tc(paint), c="noline", seg=22)
        for i, (a, l) in enumerate(((-1.9, 0.6), (-1.2, 0.35), (-2.5, 0.45))): T.ell(f"{name}_d{i}", (0.013, 0.013, h * l), (x + r * 1.07 * math.cos(a), y + r * 1.07 * math.sin(a), z + h * (1 - l * 0.8)), tc(paint), c="noline", seg=10, rings=8)
    return o
def curl(name, x, y, z, s_, seed, c=W, mat=None):
    """wood shaving: a rolled ribbon"""
    rr = random.Random(seed); bm = bmesh.new(); n = 15; turns = rr.uniform(1.0, 1.5); a0 = rr.uniform(0, 6); w = s_ * rr.uniform(0.35, 0.6); rows = []
    for i in range(n + 1):
        a = a0 + i / n * turns * math.tau; r = s_ * (0.24 + 0.32 * i / n); rows.append((bm.verts.new((r * math.cos(a), -w / 2, r * math.sin(a))), bm.verts.new((r * math.cos(a), w / 2 + 0.3 * w * i / n, r * math.sin(a)))))
    for a, b in zip(rows, rows[1:]): bm.faces.new((a[0], b[0], b[1], a[1]))
    o = T.mesh_obj(name, bm, mat or T.toon("sh_curl", "#f6cf92", shadow=(0.75, 0.56, 0.55)), c); lo = min(v.co.z for v in o.data.vertices); o.location = (x, y, z - lo); o.rotation_euler = (0, 0, rr.uniform(0, 6)); return o
def bench_(name, x0, x1, y0, y1, vise=True, c=W):
    b = MB(); b.box((x1 - x0, y1 - y0, 0.07), ((x0 + x1) / 2, (y0 + y1) / 2, BT - 0.035)); o = b.obj(name + "_t", BENCHM, c, 0.8)
    l = MB(); xm = (x0 + x1) / 2
    for x in (x0 + 0.06, x1 - 0.06):
        for y in (y0 + 0.06, y1 - 0.06): l.box((0.08, 0.08, BT - 0.07), (x, y, (BT - 0.07) / 2))
    l.box((x1 - x0 - 0.2, 0.03, 0.11), (xm, y0 + 0.06, BT - 0.125)); l.box((x1 - x0 - 0.2, 0.05, 0.05), (xm, (y0 + y1) / 2, 0.16)); l.obj(name + "_l", OAK, c, 0.7)
def crate(name, x, y, w, d, h, c=W, z=0.0):
    b = MB(); n = 3; t = 0.022; hh = h / n
    for i in range(n):
        zz = z + hh * (i + 0.5)
        for s in (-1, 1): b.box((w, t, hh - 0.012), (x, y + s * (d - t) / 2, zz)); b.box((t, d - 2 * t, hh - 0.012), (x + s * (w - t) / 2, y, zz))
    b.box((w - 2 * t, d - 2 * t, 0.02), (x, y, z + 0.01)); b.obj(name, CRATEM, c, 0.6); k = MB()
    for s in (-1, 1): k.box((0.045, 0.018, h), (x + s * (w / 2 - 0.045), y - d / 2 - 0.009, z + h / 2))
    k.obj(name + "k", OAK, c, 0.5)

def room():
    fl = T.box("floor", (8, 9, 0.1), (0, -2, -0.05), T.toon("sh_floor", "#ffffff", tex=P.planks("sh_floor", "#c08a58", "#5e3820", 6, vertical=True, size=1024, joints=True)), c="noline"); T.uv_box(fl, 1.9)
    wm = T.toon("sh_wall", "#ffffff", tex=P.plaster("sh_wall", "#86bcb0", seed=61, patches=5, cracks=7))
    bm = bmesh.new(); X, Z = (-3.2, -WX, WX, 3.2), (0, WZ0, WZ1, 4.4); fv, bv = [{(i, j): bm.verts.new((X[i], y, Z[j])) for i in range(4) for j in range(4)} for y in (YW, YW + 0.3)]      # one welded wall with a hole: no seams
    for i in range(3):
        for j in range(3):
            if (i, j) != (1, 1): q = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)); bm.faces.new([fv[k] for k in q]); bm.faces.new([bv[k] for k in q][::-1])
    hole = ((1, 1), (2, 1), (2, 2), (1, 2))
    for k in range(4): a, b = hole[k], hole[(k + 1) % 4]; bm.faces.new((fv[b], fv[a], bv[a], bv[b]))
    bm.normal_update(); T.uv_box(T.mesh_obj("wall", bm, wm, W, smooth=False), 2.4)
    for s in (-1, 1): o = T.box(f"sw{s}", (0.2, 9, 4.4), (s * 2.75, -2.0, 2.2), M["brick"] if s < 0 else wm); T.uv_box(o, 1.8); o.visible_shadow = False
    t = MB()
    for x in (-2.55, -1.18, 1.18, 2.55): t.box((0.17, 0.10, 4.4), (x, YW - 0.05, 2.2))
    t.box((5.4, 0.12, 0.20), (0, YW - 0.06, 0.10)); t.box((5.4, 0.12, 0.18), (0, YW - 0.06, 2.92))
    t.beam((1.28, 3.0), (2.45, 3.9), 0.13, 0.08, YW - 0.05); t.beam((-1.28, 3.0), (-2.45, 3.9), 0.13, 0.08, YW - 0.05); t.obj("posts", TIMBER, W, 0.8)
    for i, y in enumerate((1.3, -0.3)): b = T.box(f"cb{i}", (5.6, 0.20, 0.22), (0, y, 3.45), TIMBER); b.visible_shadow = False
    # window: deep frame, transom with small panes above, open below, blue shutters folded back inside
    f_ = MB()
    for s in (-1, 1): f_.box((0.10, 0.36, WZ1 - WZ0 + 0.1), (s * (WX + 0.0), YW + 0.13, (WZ0 + WZ1) / 2))
    f_.box((2 * WX + 0.3, 0.36, 0.11), (0, YW + 0.13, WZ1 + 0.02)); f_.box((2 * WX + 0.42, 0.50, 0.08), (0, YW + 0.08, WZ0 - 0.02)); f_.box((2 * WX, 0.07, 0.06), (0, YW + 0.16, 2.20))
    for x in (-0.44, 0, 0.44): f_.box((0.035, 0.05, 0.27), (x, YW + 0.16, 2.34))
    f_.obj("wframe", BLUE, W, 0.6); g = MB(); g.box((2 * WX, 0.01, 0.26), (0, YW + 0.18, 2.34)); g.obj("wpane", T.flat("sh_pane", "#cfeaf6", 1.0), "noline")
def street():
    pv = T.box("o_pave", (40, 7, 0.1), (0, YW + 3.9, OZ - 0.05), M["pave"], c=FAR); T.uv_box(pv, 1.6)
    x = -13.0
    for i, k in enumerate((1, 6, 2, 10, 5, 3, 8)):
        w_ = 3.6; h = 5.0 + (i * 3 % 4) * 0.5; y = YW + 8.5; b = MB(); b.box((w_, 4, h), (x + w_ / 2, y + 2, h / 2)); b.obj(f"oh{i}", fac_mat(k), FAR, 2.0); r = MB(); r.tri([(x - 0.15, h), (x + w_ + 0.15, h), (x + w_ / 2, h + 1.7)], y - 0.2, y + 4); r.obj(f"or{i}", SHING[i % 3], FAR, 2.0)
        fr, gl = MB(), MB()
        for a in (0.27, 0.73):
            for z in (1.9, 3.7): window3d(fr, gl, x + w_ * a, y, z, 0.8, 1.05, 1)
        fr.obj(f"owf{i}", M["trim"], FAR); gl.obj(f"owg{i}", glass_mat("warm" if i % 2 else "teal", (2, 2), i), FAR, "plane"); x += w_
    tree("ot0", -2.4, YW + 5.6, 2.5, c=FAR, r=0.9, seed=4); tree("ot1", 3.0, YW + 6.2, 2.7, c=FAR, r=1.0, seed=8)
    for i, a in enumerate(((-9, 50, 17, 3), (8, 60, 22, 4))): cloud(f"cl{i}", *a, 200 + i)
def shelves():
    sh = MB(); pn = Pens(BARE); rr = random.Random(5)
    for sx in (-1, 1):
        cx = sx * 1.86
        for z in (1.18, 1.72, 2.26):
            sh.box((1.16, 0.30, 0.05), (cx, YW - 0.26, z))
            for q in (-0.5, 0.5): sh.box((0.04, 0.22, 0.14), (cx + q, YW - 0.21, z - 0.09))
    sh.obj("shelf", OAK, W, 0.7); C = ("#d8573f", "#3f8f9a", "#5f7fb8", "#6a9a4e", "#a8553a")
    def rack(i, x, z, n, col):
        """a tub full of bare pencils, points up"""
        turned(f"rk{i}", [(0, 0), (0.095, 0), (0.115, 0.17), (0.125, 0.175), (0.125, 0.20), (0.10, 0.20), (0.10, 0.16), (0, 0.16)], tc(col), (x, YW - 0.27, z))
        for q in range(n): a = q * 2.4; r = 0.078 * math.sqrt((q + 0.4) / n); pn.add((x + r * math.cos(a), YW - 0.27 + r * math.sin(a), z + 0.235 + rr.uniform(-0.01, 0.02)), (0.9 * r * math.cos(a), 0.6 * r * math.sin(a), 0.3), 0.28, 0.017, spin=q)
    def lying(x, z, rows, L=0.34, r=0.020):
        """a pyramid of pencils seen end-on"""
        for j in range(rows):
            for i in range(rows - j): pn.add((x + (2 * i + j - rows + 1) * r * 1.02, YW - 0.27, z + r + j * r * 1.75), (0, -1, 0), L, r, spin=math.pi / 6)
    k = 0
    for sx, z, kinds in ((-1, 1.205, "rlr"), (-1, 1.745, "jrj"), (-1, 2.285, "ljr"), (1, 1.205, "lrj"), (1, 1.745, "rjr"), (1, 2.285, "jrl")):
        for q, kd in enumerate(kinds):
            x = sx * 1.86 + (q - 1) * 0.36; k += 1
            if kd == "r": rack(k, x, z, 11, C[k % 5])
            elif kd == "l": lying(x, z, 5)
            else: h = rr.uniform(0.18, 0.26); turned(f"jar{k}", [(0, 0), (0.09, 0), (0.10, h * 0.2), (0.10, h * 0.7), (0.06, h * 0.86), (0.06, h * 0.94), (0.075, h * 0.95), (0.075, h * 1.1), (0, h * 1.12)], tc(C[(k + 2) % 5]), (x, YW - 0.27, z), smooth=False)
    pn.obj("shelfpens")
def wheel(name, x, y, z, R, mat, rot):
    e = grp_root(name, x, y, W, 0); e.location.z = z; e.rotation_euler = rot; ps = [torus(name + "r", R, 0.030, (0, 0, 0), (0, 0, 0), mat, seg=36), T.cyl(name + "h", 0.05, 0.10, (0, 0, 0), IRON, seg=14)]
    for i in range(3): ps.append(T.box(f"{name}s{i}", (2 * R - 0.03, 0.035, 0.028), (0, 0, 0), mat, rot=(0, 0, i * math.pi / 3)))
    for p in ps: p.parent = e
    return e
def lathe_machine(x, y):
    """treadle lathe with a big flywheel, a stick of wood between its centres"""
    f_ = MB(); f_.box((1.15, 0.16, 0.07), (x, y, 0.72)); f_.box((1.15, 0.10, 0.05), (x, y - 0.16, 0.10))
    for s in (-0.5, 0.5): f_.box((0.09, 0.14, 0.72), (x + s, y, 0.36)); f_.box((0.09, 0.42, 0.07), (x + s, y, 0.035))
    f_.box((0.13, 0.15, 0.24), (x - 0.43, y, 0.86)); f_.box((0.12, 0.15, 0.24), (x + 0.36, y, 0.86)); f_.obj("lt_f", BENCHM, W, 0.6)
    T.cyl("lt_p", 0.085, 0.07, (x - 0.31, y, 0.92), tc("#d8573f"), seg=20, rot=(0, D2(90), 0)); T.cyl("lt_w", 0.034, 0.56, (x + 0.01, y, 0.92), PALE, seg=10, rot=(0, D2(90), 0)); T.cyl("lt_c", 0.018, 0.1, (x + 0.29, y, 0.92), IRON, seg=10, rot=(0, D2(90), 0))
    for s in (-0.05, 0.05): rod(f"lt_b{s}", (x - 0.31, y + s * 1.6, 0.92), (x - 0.31, y + s * 6.0, 0.42), 0.011, M["dark"])
    return wheel("lt_fw", x - 0.31, y, 0.40, 0.33, tc("#d8573f"), (0, D2(90), 0))
def tools():
    """saws, planes and mallets hung on the walls, a hanging oil lamp, planks leaning in the corner"""
    for i, (x, z) in enumerate(((-0.55, 2.72), (0.45, 2.72))):                       # hand saws above the window
        bm = bmesh.new(); pr = [(0, 0), (0.50, 0.045), (0.50, 0.10), (0, 0.17)]; a = [bm.verts.new((px, 0, pz)) for px, pz in pr]; b = [bm.verts.new((px, 0.012, pz)) for px, pz in pr]; bm.faces.new(a); bm.faces.new(b[::-1])
        for q in range(4): bm.faces.new((a[q], b[q], b[(q + 1) % 4], a[(q + 1) % 4]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"saw{i}", bm, T.toon("sh_steel", "#b9c4d4", shadow=(0.55, 0.55, 0.78), gloss=0.4), W, smooth=False); o.location = (x - 0.2, YW - 0.03, z); o = T.box(f"sawh{i}", (0.13, 0.035, 0.18), (x - 0.25, YW - 0.03, z + 0.085), tc("#a8443a"))
    pl = MB()
    for i in range(6): a = 0.10 + 0.012 * (i % 3); x = 2.18 + 0.075 * i - 0.12 * (i % 2); pl.beam((x, 0.0), (x + 0.12 + a, 2.0 + 0.16 * ((i * 5) % 4)), 0.13, 0.035, 1.86 - 0.055 * i)
    pl.obj("lean", PALE, W, 0.9)
    b = MB(); rr = random.Random(3)
    for j in range(4):
        for i in range(4 - j // 2): b.box((0.90 + rr.uniform(-0.06, 0.06), 0.12, 0.05), (1.72 + rr.uniform(-0.03, 0.03), 1.12 + 0.135 * i + 0.06 * (j % 2), 0.055 + 0.056 * j))
    b.obj("stack", PALE, W, 0.9); barrel("brl", -2.25, 0.55); T.cyl("brl_t", 0.215, 0.02, (-2.25, 0.55, 0.70), BENCHM, seg=20)
    pot("brl_p", -2.25, 0.55, 0.71, "#3f8f9a", 0.09, 0.15)
    for i, (x, y) in enumerate(((-1.18, 0.9), (1.25, 0.7))):                          # oil lamps on chains
        rod(f"lm_c{i}", (x, y, 3.4), (x, y, 2.52), 0.010, M["dark"]); turned(f"lm_s{i}", [(0.02, 0.17), (0.19, 0.0), (0.175, 0.0), (0.02, 0.14)], tc("#2f8a6a"), (x, y, 2.38)); T.ell(f"lm_g{i}", (0.065, 0.065, 0.085), (x, y, 2.35), M["lampg"], seg=16, rings=10)
def front():
    """things close to the camera, low in the picture: a crate of bare pencils and a basket of shavings"""
    crate("fgc", -0.60, -0.68, 0.50, 0.36, 0.26); pn = Pens(BARE); rr = random.Random(8)
    for q in range(16): a = rr.uniform(-0.2, 0.2); pn.add((-0.60 + rr.uniform(-0.02, 0.02), -0.68 - 0.13 + 0.037 * (q % 8) , 0.25 + 0.045 * (q // 8)), (math.cos(a) * rr.choice((-1, 1)), 0.25 * math.sin(a), 0), 0.40, 0.022, spin=q)
    pn.obj("fgp"); turned("fgb", [(0, 0), (0.16, 0), (0.21, 0.24), (0.225, 0.245), (0.225, 0.275), (0.195, 0.275), (0.185, 0.2), (0, 0.2)], tc("#3f8f9a"), (0.62, -0.66, 0), seg=28)
    for i in range(16): a = i * 2.4; r = 0.15 * math.sqrt((i + 0.3) / 16); curl(f"fgs{i}", 0.62 + r * math.cos(a), -0.66 + r * math.sin(a), 0.235 + 0.05 * (1 - r / 0.15), 0.085, 300 + i)
    for i, (x, y) in enumerate(((0.30, -1.05), (0.05, -1.25), (-0.15, -0.85), (0.38, -1.35), (-0.32, -1.40), (0.10, -0.62), (0.95, -1.35), (-0.95, -1.35))): curl(f"fgl{i}", x, y, 0, 0.09 + 0.012 * (i % 3), 330 + i)
def shafts():
    """soft beams of daylight falling in through the window"""
    m = T.flat("sh_beam", "#fff0b8", 1.0, alpha=0.07)
    for i, (x, w) in enumerate(((-0.62, 0.34), (-0.10, 0.42), (0.48, 0.30))):
        bm = bmesh.new(); a = [bm.verts.new(p) for p in ((x, YW, 2.12), (x + w, YW, 2.12), (x + w * 1.7 - 0.55, 0.95, 0.0), (x - w * 0.7 - 0.55, 0.95, 0.0))]; bm.faces.new(a); o = T.mesh_obj(f"beam{i}", bm, m, "noline"); o.visible_shadow = False
def litter():
    rr = random.Random(9)
    for i in range(46):
        x, y = rr.uniform(-1.9, 1.9), rr.uniform(-1.5, 1.7); curl(f"cu{i}", x, y, 0.0, rr.uniform(0.05, 0.10), i)
    for i, (x, y, s) in enumerate(((-1.5, 1.05, 0.34), (0.95, 1.55, 0.26))): blob(f"dust{i}", (s, s * 0.8, s * 0.35), (x, y, 0.0), T.toon("sh_dust", "#ffffff", tex=P.plaster("sh_dust", "#f3cc8c", seed=15, patches=0, cracks=0)), W, 30 + i, seg=16, rings=8)
T.sky(top="#3f8fe6", mid="#7cc0f2", horizon="#cfeaf8", ground="#a58a7c")
room(); street(); shelves(); FLY = lathe_machine(-1.42, 1.55); tools(); litter()

# ---------------------------------------------------------------- part A: one long bench, seen from two sides
def bench_a():
    bench_("ba", -1.12, 1.12, -0.32, 0.14)
    pn = Pens(BARE)
    for j in range(4):
        for i in range(6 - j): pn.add((0.80 + (2 * i + j - 5) * 0.0205, -0.02, BT + 0.021 + j * 0.036), (0, -1, 0), 0.34, 0.021, spin=math.pi / 6)
    pn.obj("ba_pens")
    v = MB(); v.box((0.20, 0.10, 0.13), (-0.72, -0.35, BT - 0.075)); v.box((0.20, 0.05, 0.13), (-0.72, -0.44, BT - 0.075)); v.obj("vise", IRON, W, 0.5); rod("vise_s", (-0.72, -0.30, BT - 0.10), (-0.72, -0.52, BT - 0.10), 0.018, M["metal"]); rod("vise_h", (-0.80, -0.52, BT - 0.10), (-0.64, -0.52, BT - 0.10), 0.011, M["metal"])
    for i, (x, y) in enumerate(((-0.42, -0.18), (-0.16, -0.12), (0.12, -0.20), (0.42, -0.16), (0.55, -0.22), (-0.30, -0.05), (0.30, -0.02))): curl(f"bc{i}", x, y, BT, 0.045 + 0.008 * (i % 3), 70 + i)
def hand_plane():
    e = grp_root("plane", -0.96, 0.02, W, 0.25); e.location.z = BT
    for p in (T.box("pl_b", (0.085, 0.30, 0.07), (0, 0, 0.035), OAK), T.box("pl_i", (0.055, 0.02, 0.12), (0, 0.01, 0.10), M["metal"], rot=(-0.6, 0, 0)), T.ell("pl_k", (0.024, 0.024, 0.032), (0, -0.10, 0.095), tc("#a8443a"), seg=14, rings=8), T.box("pl_h", (0.03, 0.05, 0.09), (0, 0.10, 0.11), OAK, rot=(-0.3, 0, 0))): p.parent = e
with Group() as GA: bench_a(); hand_plane(); front(); shafts()
with Group() as GA1: pot("glue", -0.62, -0.12, BT, "#c9763c", 0.07, 0.12)
RED = "#e0302c"; POT_A = V((0.02, -0.08, BT))
with Group() as GA2: pot("redpot", POT_A.x, POT_A.y, BT, "#b9c0cc", 0.085, 0.125, RED)

# ================================================================ painted pencils: the paint edge follows the brush
def ugly_tex():
    from PIL import Image, ImageDraw
    fn = os.path.join(P.OUT, "sh_ugly.png"); w, h = 1024, 512; im = Image.new("RGB", (w, h), "#a98560"); d = ImageDraw.Draw(im); r = random.Random(4)
    for i in range(38):                                                              # coarse uneven grain along x
        y = r.uniform(0, h); a = r.uniform(3, 9); p = r.uniform(0, 6); d.line([(x, y + a * math.sin(x * 0.012 + p) + a * 0.5 * math.sin(x * 0.03 + p * 2)) for x in range(0, w + 8, 8)], fill=r.choice(("#96683f", "#8a5c38", "#cfa674", "#a57748")), width=r.choice((3, 4, 6)))
    for x, y, s in ((120, 110, 46), (330, 170, 54), (570, 110, 48), (790, 170, 58), (930, 90, 36), (200, 400, 36), (460, 380, 40), (715, 380, 58), (925, 385, 46)):
        for k, c in ((2.0, "#a87a4a"), (1.6, "#7a4c2c"), (1.3, "#9a6a3e"), (0.95, "#5a3420"), (0.45, "#2e1a14")): d.ellipse((x - s * k * 1.25, y - s * k * 0.8, x + s * k * 1.25, y + s * k * 0.8), fill=c)
    def crack(x, y, L, a):
        pts = [(x, y)]
        while x < pts[0][0] + L: x += r.uniform(18, 34); y += r.uniform(-a, a); pts.append((x, y))
        for (p, q), n in zip(zip(pts, pts[1:]), range(99)): d.line((p, q), fill="#24130f", width=int(4 + 9 * math.sin(math.pi * min(1, (n + 0.6) / len(pts)))))
        for q in pts[2::3]: d.line((q, (q[0] + r.uniform(18, 34), q[1] + r.choice((-1, 1)) * r.uniform(14, 30))), fill="#24130f", width=4)
    crack(10, 60, 330, 16); crack(380, 70, 320, 18); crack(640, 215, 330, 18); crack(150, 230, 300, 14); crack(500, 325, 500, 14); crack(560, 450, 420, 12); crack(250, 20, 240, 12); crack(560, 400, 200, 12); im.save(fn); return fn
def fine_tex():
    from PIL import Image, ImageDraw
    fn = os.path.join(P.OUT, "sh_fine.png"); w, h = 512, 256; im = Image.new("RGB", (w, h), "#eebb80"); d = ImageDraw.Draw(im); r = random.Random(2)
    for i in range(16): y = r.uniform(0, h); p = r.uniform(0, 6); d.line([(x, y + 3 * math.sin(x * 0.012 + p)) for x in range(0, w + 8, 8)], fill=r.choice(("#dca265", "#e3ac70", "#f7cf9c")), width=2)
    im.save(fn); return fn
UGLY, FINE = ugly_tex(), fine_tex()
def paint_mat(name, tex, col, L, r):
    """soft() whose colour is wood texture, covered with paint up to p1 (streaky first coat) and p2 (full coat), minus the scraped stretch s0..s1.
    All four are metres along the pencil from its butt end."""
    m = soft(name, "#ffffff", shade=(0.74, 0.54, 0.54), lo=0.0, hi=1.2, gloss=0.35); nt = m.node_tree; N = nt.nodes; K = nt.links
    mix = [n for n in N if n.bl_idname == "ShaderNodeMix" and not n.inputs["A"].is_linked and n.outputs["Result"].is_linked][0]
    mix = [n for n in N if n.bl_idname == "ShaderNodeMix"][0]
    im = N.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(tex, check_existing=True); co = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); K.new(co.outputs["Object"], sp.inputs[0])
    def mth(op, a, b=None, c=None):
        n = N.new("ShaderNodeMath"); n.operation = op
        for i, q in enumerate((a, b, c)):
            if q is None: continue
            if isinstance(q, (int, float)): n.inputs[i].default_value = q
            else: K.new(q, n.inputs[i])
        return n.outputs[0]
    def noise(sc_, detail=1.0):
        mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = sc_; K.new(co.outputs["Object"], mp.inputs[0]); n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 1.0; n.inputs["Detail"].default_value = detail; K.new(mp.outputs[0], n.inputs["Vector"]); return n.outputs[0]
    vals = {}
    for k in ("p1", "p2", "s0", "s1"): n = N.new("ShaderNodeValue"); n.label = k; n.outputs[0].default_value = -1.0; vals[k] = n.outputs[0]
    y = mth("ADD", sp.outputs["Y"], L / 2); edge = mth("MULTIPLY", mth("SUBTRACT", noise((2.2 / r, 0.4 / r, 2.2 / r)), 0.5), r * 2.6)      # bristle-streaked paint edge
    ye = mth("ADD", y, edge); streak = noise((2.6 / r, 0.12 / r, 2.6 / r), 0.0)
    m1 = mth("MULTIPLY", mth("LESS_THAN", ye, vals["p1"]), mth("GREATER_THAN", streak, 0.43)); m2 = mth("LESS_THAN", ye, vals["p2"]); pm = mth("MAXIMUM", m1, m2)
    rough = mth("MULTIPLY", mth("SUBTRACT", noise((1.1 / r, 0.7 / r, 1.1 / r)), 0.5), r * 1.6)
    ys = mth("ADD", y, rough); sm = mth("MULTIPLY", mth("GREATER_THAN", ys, vals["s0"]), mth("LESS_THAN", ys, vals["s1"])); sm = mth("MULTIPLY", sm, mth("GREATER_THAN", mth("ADD", sp.outputs["Z"], rough), -0.42 * r))
    pm = mth("MULTIPLY", pm, mth("SUBTRACT", 1.0, sm))
    mc = N.new("ShaderNodeMix"); mc.data_type = "RGBA"; K.new(pm, mc.inputs["Factor"]); K.new(im.outputs[0], mc.inputs["A"]); mc.inputs["B"].default_value = T.hexrgb(col)
    sh = N.new("ShaderNodeMix"); sh.data_type = "RGBA"; sh.blend_type = "MULTIPLY"; sh.inputs["Factor"].default_value = 1.0; K.new(mc.outputs["Result"], sh.inputs["A"]); sh.inputs["B"].default_value = (0.74, 0.50, 0.52, 1)
    K.new(mc.outputs["Result"], mix.inputs["A"]); K.new(sh.outputs["Result"], mix.inputs["B"])
    return m, vals
class PaintPencil:
    """root empty at the middle, point toward +Y; .paint(p1, p2, s0, s1) moves the paint"""
    def __init__(s, name, L, r, col, ugly=False, ol=0.008):
        s.root = _em(name); s.L, s.r = L, r; t = r * 4.2; s.body = L - t; m, s.v = paint_mat(name + "_m", UGLY if ugly else FINE, col, L, r)
        n = 40 if ugly else 1; seg = 12 if ugly else 6; bm = bmesh.new(); uv = bm.loops.layers.uv.new(); rr = random.Random(3); rows = []
        knots = [(rr.uniform(0.06, 0.94), math.pi / 2 + (q - 3) * 0.9 + rr.uniform(-0.3, 0.3), rr.uniform(0.10, 0.20)) for q in range(7)]
        for j in range(n + 1):
            u = j / n; row = []; bx = 0.10 * r * math.sin(u * 7) if ugly else 0; bz = 0.16 * r * math.sin(u * 5 + 1) if ugly else 0
            for i in range(seg):
                a = math.tau * i / seg; k = r
                if ugly:
                    k *= 1 + 0.05 * math.sin(u * 23 + i * 1.3) + 0.03 * math.cos(3 * a)
                    for ku, ka, kh in knots: dd = ((u - ku) * s.body / r) ** 2 + (2 * math.sin((a - ka) / 2)) ** 2; k += r * kh * math.exp(-dd / 0.30)
                row.append(bm.verts.new((k * math.cos(a) + bx, -L / 2 + u * s.body, k * math.sin(a) + bz)))
            rows.append(row)
        for j in range(n):
            for i in range(seg):
                f = bm.faces.new((rows[j][i], rows[j + 1][i], rows[j + 1][(i + 1) % seg], rows[j][(i + 1) % seg]))
                for lp, (a, b) in zip(f.loops, ((j, i), (j + 1, i), (j + 1, i + 1), (j, i + 1))): lp[uv].uv = (a / n, b / seg)
        bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); s.b = T.mesh_obj(name + "_b", bm, m, "noline", smooth=ugly); s.b.parent = s.root; _hull(s.b, ol, taper=0.0); s.parts = [s.b]
        cm = soft("sh_uglyc", "#ab875f", shade=(0.70, 0.52, 0.54), lo=0.0, hi=1.2) if ugly else WOODP
        for nm, prof, mt, sg in (("c", [(r, 0), (r * 0.32, t * 0.68)], cm, seg), ("t", [(r * 0.32, t * 0.68), (r * (0.16 if ugly else 0.04), t * (0.88 if ugly else 1.0)), (0, t * (0.90 if ugly else 1.0))], LEAD, 10)):
            o = lathe(f"{name}_{nm}", prof, mt, "noline", sg); o.location = (0, L / 2 - t, 0); o.rotation_euler = (-math.pi / 2, 0, 0); o.parent = s.root; _hull(o, ol, taper=0.0); s.parts.append(o)
        if ugly:                                                                     # splinters sticking out
            for i, (u, a, l) in enumerate(((0.20, 1.2, 1.0), (0.52, 1.9, 0.8), (0.80, 1.1, 1.1), (0.40, -1.4, 0.9))):
                o = lathe(f"{name}_s{i}", [(r * 0.20, 0), (r * 0.02, r * l)], cm, "noline", 6); d = V((math.cos(a), 0.9, math.sin(a))); o.location = (r * 0.9 * math.cos(a), -L / 2 + u * s.body, r * 0.9 * math.sin(a)); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.parent = s.root; _hull(o, ol * 0.8, taper=0.0); s.parts.append(o)
    def paint(s, p1=-1.0, p2=-1.0, s0=-1.0, s1=-1.0):
        for k, x in zip(("p1", "p2", "s0", "s1"), (p1, p2, s0, s1)): s.v[k].default_value = x
def brush(name, col, k=1.0):
    """flat paint brush; origin = grip, bristle tip at y = +0.20 k"""
    e = _em(name); BR = 0.20 * k
    h = lathe(name + "_h", [(0, -0.10 * k), (0.013 * k, -0.09 * k), (0.017 * k, -0.02 * k), (0.012 * k, 0.05 * k), (0.024 * k, 0.085 * k)], soft("sh_brh", "#c23b3b" if col != RED else "#2f6fb0", shade=(0.55, 0.45, 0.65)), "noline", 12, True); h.rotation_euler = (-math.pi / 2, 0, 0)
    f_ = T.mesh_obj(name + "_f", T.bm_box(0.070 * k, 0.040 * k, 0.030 * k), soft("sh_brf", "#c3cbd6", shade=(0.5, 0.52, 0.7), gloss=0.6), "noline", smooth=False); f_.location = (0, 0.10 * k, 0)
    bm = T.bm_box(0.066 * k, 0.09 * k, 0.026 * k); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=3, use_grid_fill=True)
    for v in bm.verts:
        u = v.co.y / (0.09 * k) + 0.5; v.co.x *= 1 + 0.18 * u - 0.35 * max(0, u - 0.7); v.co.z *= 1 + 0.3 * u - 0.9 * max(0, u - 0.6); v.co.y -= abs(v.co.x) * 0.25 * u
    b = T.mesh_obj(name + "_b", bm, soft("sh_brb" + col[1:], col, shade=(0.72, 0.50, 0.50), gloss=0.4), "noline"); b.location = (0, 0.158 * k, 0)
    for o in (h, f_, b): o.parent = e; _hull(o, 0.007, taper=0.0)
    return e, BR
def knife():
    e = _em("knife"); h = T.mesh_obj("kn_h", T.bm_box(0.034, 0.13, 0.026), soft("sh_knh", "#7a4630", shade=(0.55, 0.45, 0.6)), "noline", smooth=False); h.location = (0, 0.0, 0)
    bm = bmesh.new(); pr = [(-0.020, 0.06), (0.022, 0.06), (0.026, 0.225), (-0.002, 0.265), (-0.022, 0.25)]; a = [bm.verts.new((x, y, 0.004)) for x, y in pr]; b = [bm.verts.new((x, y, -0.004)) for x, y in pr]; bm.faces.new(a); bm.faces.new(b[::-1])
    for q in range(5): bm.faces.new((a[q], b[q], b[(q + 1) % 5], a[(q + 1) % 5]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bl = T.mesh_obj("kn_b", bm, soft("scis_steel", "#a9b4c8", gloss=0.9), "noline", smooth=False)
    for o in (h, bl): o.parent = e; _hull(o, 0.006, taper=0.0)
    return e

# ================================================================ cast
def bowler(ch, col="#7a4630", band="#2f2430"):
    m = soft(f"bow_{ch.name}", col, shade=(0.55, 0.50, 0.70), lo=0.0, hi=1.4, gloss=0.35); z = RZ * 0.60; pr = [(0, z), (RX * 1.24, z + .015), (RX * 1.32, z + .045), (RX * 1.20, z + .035), (RX * 0.95, z + .03)] + [(RX * 0.95 * math.cos(a) ** 0.8, z + .03 + 0.18 * math.sin(a)) for a in [i * math.pi / 16 for i in range(1, 8)]] + [(0, z + 0.21)]
    o = lathe(f"{ch.name}_bw", pr, m, "chars", 40, True); o.location = (0, 0.012, 0); _add(ch, o); b = lathe(f"{ch.name}_bwb", [(RX * 0.965, z + .035), (RX * 0.95, z + .075)], soft(f"bowb_{ch.name}", band), "chars", 40); b.location = (0, 0.012, 0); _add(ch, b, 0)
def slouch(ch, col="#2f3a34", band="#8fbf3a"):
    """wide-brimmed hat of the shady rival, tipped over one eye"""
    m = soft(f"slo_{ch.name}", col, shade=(0.55, 0.50, 0.75), lo=0.0, hi=1.4, gloss=0.3); z = RZ * 0.62; pr = [(0, z), (RX * 1.62, z - .010), (RX * 1.66, z + .008), (RX * 0.90, z + .035), (RX * 0.84, z + .17), (RX * 0.66, z + .225), (RX * 0.25, z + .195), (0, z + .19)]
    o = lathe(f"{ch.name}_sl", pr, m, "chars", 44); o.location = (0, 0.012, 0.0); o.rotation_euler = (0.03, 0.10, 0); _add(ch, o); b = lathe(f"{ch.name}_slb", [(RX * 0.905, z + .037), (RX * 0.875, z + .095)], soft(f"slob_{ch.name}", band), "chars", 44); b.location = o.location; b.rotation_euler = o.rotation_euler; _add(ch, b, 0)
mk = maker()
cu = Act(Char("cu", shirt="#ee6f26", hair="#7a4630", hair_style="none"), 5); bowler(cu.ch, "#8a5030", "#e8dcc0")
rv = Act(Char("rv", shirt="#8a45b0", hair="#1e1a22", hair_style="none", moustache=True), 9); slouch(rv.ch)
b2 = Act(Char("rb", shirt="#d23f5a", hair="#4a2418", hair_style="none", hat="cap", hat_col="#3a7fc0", moustache=True, apron="#f4ead6"), 13)
b3 = Act(Char("rc", shirt="#ee6f26", hair="#4a3026", apron="#f4ead6"), 17); felt_hat(b3.ch, "#3f7f4a")
stars = [star(f"ys{i}", "#fff0a0") for i in range(4)]
GOOD = pencil("good", None, L=0.56, r=0.034, end=None, ol=0.009); fg = GOOD.children[0]
RAG = blob("rag", (0.055, 0.04, 0.045), (0, 0, 0), soft("sh_rag", "#ef6a5c", shade=(0.66, 0.46, 0.60)), "noline", 5, seg=16, rings=10); _hull(RAG, 0.008, taper=0.0)
BAD = PaintPencil("bad", 0.66, 0.050, RED, True, 0.009); BRA, BRL = brush("bra", RED, 1.0); KN = knife()
CURL = curl("pcurl", 0, 0, 0, 0.085, 3, "noline", soft("sh_pc", RED, shade=(0.6, 0.35, 0.45))); _hull(CURL, 0.006, taper=0.0)
DR = [drop(f"rd{i}", RED, 1.0) for i in range(6)]
def put(o, *p): o.location = p if len(p) == 3 else p[0]
def away(*os_):
    for o in os_: o.location = (0, 0, -30)

# ---------------------------------------------------------------- part B: three benches with crates
YELLOW = "#ffb91c"; BL, BR_ = 0.46, 0.029
SPOT = [(rv, -0.68, 0.55), (b2, 0.0, -0.18), (b3, 0.68, 0.55)]                       # maker, x, y
CYC = 36; OFF = [-9, -21, -31]; NP = 5                                               # frames per pencil, where in the cycle each one is at B0
def slot(i, n):
    """n-th waiting pencil of maker i: a flat stack on the bench, taken from the top"""
    x, y = SPOT[i][1:]; q = NP - 1 - n; return V((x - 0.03, y - 0.25 - 0.062 * (q % 2), BT + 0.032 + 0.052 * (q // 2) + (0 if q % 2 == 0 or True else 0)))
CR = [(x, y - 0.98, 0.0) for _, x, y in SPOT]; CRW, CRD, CRH = 0.60, 0.36, 0.30
def land(i, n):
    x, y, z = CR[i]; a = (0.10, -0.16, 0.22, -0.08, 0.15)[n]; return V((x + (-0.03, 0.05, 0.0, -0.05, 0.04)[n], y + (-0.07, 0.05, 0.0, -0.04, 0.06)[n], CRH + 0.075 + 0.042 * n)), V((math.cos(a), math.sin(a), 0.04 * (-1) ** n))
def benches_b():
    rr = random.Random(21)
    for i, (_, x, y) in enumerate(SPOT):
        bench_(f"bb{i}", x - 0.35, x + 0.35, y - 0.56, y - 0.17); crate(f"cr{i}", *CR[i][:2], CRW, CRD, CRH)
        pot(f"yp{i}", x + 0.23, y - 0.25, BT, ("#5f7fb8", "#c9d0da", "#c9763c")[i], 0.072, 0.115, YELLOW); pn = Pens(YEL)
        for j in range(4):
            for q in range(5): pn.add((CR[i][0] + rr.uniform(-0.03, 0.03), CR[i][1] - 0.128 + 0.064 * q, 0.14 + 0.055 * j + rr.uniform(-0.008, 0.008)), (rr.choice((-1, 1)), rr.uniform(-0.05, 0.05), rr.uniform(-0.03, 0.03)), 0.46, 0.027, spin=rr.uniform(0, 1))
        pn.obj(f"cp{i}")
        for q in range(7): T.ell(f"spl{i}{q}", (rr.uniform(0.015, 0.04), 0.006, rr.uniform(0.012, 0.03)), (x + rr.uniform(-0.3, 0.3), y - 0.563, BT - 0.035 + rr.uniform(-0.01, 0.01)), tc(YELLOW), c="noline", seg=12, rings=8)
        for q in range(5): T.ell(f"spt{i}{q}", (rr.uniform(0.02, 0.05), rr.uniform(0.015, 0.03), 0.004), (x + rr.uniform(-0.28, 0.28), y - rr.uniform(0.40, 0.53), BT + 0.001), tc(YELLOW), c="noline", seg=14, rings=6)
        for q in range(6): T.ell(f"spf{i}{q}", (rr.uniform(0.02, 0.07), rr.uniform(0.02, 0.05), 0.003), (x + rr.uniform(-0.4, 0.4), y - rr.uniform(0.60, 1.4), 0.001), tc(YELLOW), c="noline", seg=14, rings=6)
    for k, (x, y) in enumerate(((-1.62, 0.30), (1.62, 0.55))):                        # full crates waiting at the sides
        for j in range(2):
            z = j * 0.34; crate(f"fx{k}{j}", x + 0.03 * j, y, 0.56, 0.42, 0.32, z=z); pn = Pens(YEL)
            for q in range(16 if j else 0): pn.add((x + 0.03 + rr.uniform(-0.01, 0.01), y - 0.155 + 0.052 * (q % 7) + 0.026 * (q // 7), z + 0.30 + 0.045 * (q // 7)), (1, rr.uniform(-0.04, 0.04), 0), 0.46, 0.025, spin=q)
            if j: pn.obj(f"fxp{k}")
            else: pn.bm.free()
with Group() as GB: benches_b()
PB = [[PaintPencil(f"pb{i}{n}", BL, BR_, YELLOW, ol=0.007) for n in range(NP)] for i in range(3)]; BRB = [brush(f"brb{i}", YELLOW, 0.95) for i in range(3)]
YD = [drop(f"yd{i}", YELLOW, 1.15) for i in range(24)]; ST = puffs(4)
finish_uv()

# ================================================================ helpers
def key(f, ks, e=ss):
    if f <= ks[0][0]: return list(ks[0][1:])
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
    return list(ks[-1][1:])
def mix(a, b, k, up=0.0): return V(a).lerp(V(b), k) + V((0, 0, up * math.sin(math.pi * max(0, min(1, k)))))
def rest(act, s): return V((act.x, act.y, act.z)) + Matrix.Rotation(act.yaw, 3, "Z") @ REST[s]
def grip(act, name, f, **t):
    for s, w in t.items():
        d = (act.ch.hand_world(s) - w).length
        if d > 0.012: print(f"REACH {f} {name}{s} {d:.3f}", flush=True)
def pop(i, p, f, f0, k=0.07, n=14):
    u = (f - f0) / n; s = stars[i]; s.scale = (0,) * 3 if not 0 < u < 1 else (k * math.sin(math.pi * min(1, u * 1.1 + 0.05)),) * 3; s.location = V(p); s.rotation_euler = (0, 0.6 * u, 0)
CAMP = V((0, -3, 1.2))

# ================================================================ story A
def shot_proud(f):
    """the maker polishes a bare pencil, then holds it up; the customer is delighted"""
    mk.at(-0.42, 0.35, 20); cu.at(0.47, 0.37, -24)
    k = ss((f - A_LIFT) / 14); over = 0.04 * math.sin(math.pi * max(0, min(1, (f - A_LIFT - 8) / 12)))
    # pencil: level in front of his chest while he rubs it, butt end in the right hand; then the left hand takes it and swings it up between the two heads
    c = mix((-0.30, 0.03, 0.80), (-0.05, 0.13, 1.10 + over), k); an = lerp(D2(2), D2(80), k) + 0.05 * math.sin((f - A_LIFT) * 0.11) * k + 0.10 * math.sin((f - A_WOW - 32) * 0.55) * ss((f - A_WOW - 32) / 5) * (1 - ss((f - A_WOW - 46) / 7)); d = V((math.cos(an), 0, math.sin(an)))
    hold(GOOD, c, d, CAMP); fr = V((0, -0.036, 0)); G0 = A_LIFT - 9                    # G0: rubbing stops, the cloth is dropped
    rub = 0.09 * math.sin((f - A0) * 0.62) * ss((G0 + 1 - f) / 4); rg = c + d * (0.05 + rub) + V((0, -0.030, 0.050)); drop_ = V((-0.17, 0.05, BT + 0.045)); rg0 = V((-0.25, 0.0, 0.85)); up = V((0, -0.01, 0.03)); q = ss((f - G0) / 5)
    RAG.location = rg if f <= G0 else mix(rg0, drop_, q); RAG.rotation_euler = (0, rub * 4, 0); lg = c - d * 0.12 + fr
    L_ = V(RAG.location) + up if f <= G0 + 5 else mix(drop_ + up, lg, ss((f - G0 - 5) / 4), 0.01)
    Qm = lambda p: V((mk.x, mk.y, 0)) + Matrix.Rotation(mk.yaw, 3, "Z") @ V(p); rg_ = c - d * 0.22 + fr
    R_ = mix(rg_, Qm((-0.33, -0.12, 0.90 + 0.02 * math.sin(f * 0.2))), ss((f - A_LIFT - 1) / 10))
    gx = "smile" if f < A_LIFT + 4 else "grin" if f < A_WOW + 34 else "smug"
    mk.pose(f, gx, armL=L_, armR=R_, look=1 if f > A_LIFT else 0, head_yaw=lerp(-0.05, 0.15, k), head_nod=lerp(0.14, -0.08, k), head_tilt=0.03 * math.sin(f * 0.09), lean=lerp(0.06, 0.0, k), bob=0.012 * math.sin(math.pi * max(0, min(1, (f - A_LIFT) / 14))) + 0.004 * math.sin(f * 0.08))
    grip(mk, "mk", f, L=L_, R=R_)
    j = ss((f - A_WOW) / 7); hop = sum(0.055 * math.sin(math.pi * u) for u in [(f - s0) / 9 for s0 in (A_WOW + 4, A_WOW + 15)] if 0 < u < 1); cu.z = hop
    cl = 0.045 * abs(math.sin((f - A_WOW) * 0.42)) * (1 - ss((f - A_WOW - 40) / 10)) * (f > A_WOW + 6)
    Q = lambda p: V((cu.x, cu.y, cu.z)) + Matrix.Rotation(cu.yaw, 3, "Z") @ V(p)
    aL, aR = mix(Q((0.17, -0.12, 0.62)), Q((0.03 + cl, -0.25, 0.86)), j), mix(Q((-0.17, -0.12, 0.62)), Q((-0.03 - cl, -0.25, 0.86)), j)
    cu.pose(f, "neutral" if f < A_LIFT + 8 else "shock" if f < A_WOW + 3 else "laugh" if f < A_WOW + 34 else "happy", armL=aL, armR=aR, look=-1, head_yaw=-0.10, head_nod=lerp(0.12, -0.06, ss((f - A_LIFT) / 12)), lean=0.06 * ss((f - A_WOW - 38) / 12), head_tilt=0.05 * math.sin(f * 0.13) * j, bob=0.012 * math.sin((f - A_WOW - 32) * 0.55) * ss((f - A_WOW - 32) / 5) * (1 - ss((f - A_WOW - 46) / 7)))
    tip = c + d * 0.28
    for i, (o_, t) in enumerate((((0.13, -0.06, 0.02), 0), ((-0.11, -0.06, -0.12), 5), ((0.12, -0.06, -0.26), 10), ((-0.02, -0.08, 0.10), 26))): pop(i, tip + V(o_), f, A_WOW - 2 + t)
def red_front(f):
    """brush contact along the pencil (metres from the butt) and the two coats"""
    a, b = 0.10, BAD.body + 0.05
    x1 = lerp(a, b, ss((f - A_P1) / (A_P1E - A_P1))); x2 = lerp(a, b, ss((f - A_P2) / (A_P2E - A_P2)))
    return x1, x2, a, b
def shot_rival(f):
    away(GOOD, RAG)
    for s in stars: s.scale = (0,) * 3
    rv.at(-0.41, 0.29, 14); cu.at(0.47, 0.31, -30); cu.z = 0
    show = ss((f - A_SHOW) / 11); sc_ = max(0, min(1, (f - A_S) / (A_SE - A_S))); rec = ss((f - A_UGH) / 6)
    # the pencil: held level by its butt end, then pushed across to the customer
    c = mix((-0.36, 0.00, 0.79), (-0.01, -0.01, 0.85), show) + V((0, 0, 0.006 * math.sin(f * 0.8) * (A_S < f < A_SE))); c = mix(c, c + V((-0.06, 0, -0.05)), rec)
    an = lerp(0.04, 0.10, show); d = V((math.cos(an), 0, math.sin(an))); hold(BAD.root, c, d, CAMP); up = V((-math.sin(an), 0, math.cos(an)))
    x1, x2, a, b = red_front(f); s0 = BAD.body - 0.02 - (BAD.body - 0.28) * ss(sc_)
    BAD.paint(x1 if f >= A_P1 else -1, x2 if f >= A_P2 else -1, s0 if f >= A_S else 9, 9)
    at = lambda q: c + d * (q - BAD.L / 2)
    R_ = at(0.045) + V((0, -0.045, -0.005))
    # brush: from the pot onto the wood, along it, back to the pot for more, along it again
    dip = POT_A + V((0.0, 0.0, 0.13)); on1, on2 = at(x1 if f < A_P2 - 3 else a), at(x2)
    con = lambda p: p + V((0, -0.030, BAD.r * 0.75))
    tip = mix(dip, con(at(a)), ss((f - (A_P1 - 7)) / 7), 0.10) if f < A_P1 else con(at(x1)) if f <= A_P1E else mix(con(at(b)), con(at(a)), ss((f - A_P1E) / (A_P2 - A_P1E)), 0.10) if f < A_P2 else con(at(x2)) if f <= A_P2E else mix(con(at(b)), (0.02, 0.13, 1.02), ss((f - A_P2E) / 9), 0.03)
    if f > A_SHOW: tip = mix((0.02, 0.13, 1.02), (-0.56, 0.16, 1.06), 0) 
    pr = 0 if f < A_P1 else (x1 - a) / (b - a) if f <= A_P1E else 1 - ss((f - A_P1E) / (A_P2 - A_P1E)) if f < A_P2 else (x2 - a) / (b - a)
    bd = V((lerp(-0.75, -0.25, pr) + 1.2 * (1 - ss((f - A_P1 + 7) / 7)), -0.20, -0.70)).normalized()
    if f > A_P2E: k = ss((f - A_P2E) / 9); bd = bd.lerp(V((0.35, -0.25, 0.9)), k).normalized(); tip = mix(con(at(b)), V((-0.10, 0.18, 0.86)) + V((0, 0, 0.10)), k, 0.04)
    if f > A_P2E: gh = mix(con(at(b)) - V((-0.25, -0.20, -0.70)).normalized() * BRL, V((-0.14, 0.16, 0.78)), ss((f - A_P2E) / 9)); 
    else: gh = tip - bd * BRL
    # after the painting he hides the wet brush behind his back side (his left hand, seen beside him)
    if f > A_P2E + 2: gh = mix(gh, V((-0.16, 0.24, 0.75)), ss((f - A_P2E - 2) / 9)); bd = bd.lerp(V((0.5, 0.1, 0.85)), ss((f - A_P2E - 2) / 9)).normalized()
    hold(BRA, gh, bd, CAMP); L_ = V(gh)
    ex = "smug" if f < A_P1 else "grin" if f < A_S + 6 else "nervous"
    rv.pose(f, ex, armL=L_, armR=R_, look=0 if f < A_SHOW else 1, head_yaw=lerp(-0.12, 0.25, show), head_nod=lerp(0.12, -0.02, show), lean=0.05 * (1 - show) + 0.03 * show - 0.08 * rec, head_tilt=0.04 * math.sin(f * 0.3) * (f < A_SHOW), bob=0.008 * math.sin(f * 0.5) * (f < A_P2E))
    grip(rv, "rv", f, L=L_, R=R_)
    # customer: watches, takes his knife to it, sees the wood, recoils
    Q = lambda p: V((cu.x, cu.y, cu.z)) + Matrix.Rotation(cu.yaw, 3, "Z") @ V(p)
    ks = at(s0) + V((0, -0.035, BAD.r * 0.55)); kd = V((-0.92, -0.14, -0.20)).normalized(); kh = ks - kd * 0.245; wait = Q((-0.20, -0.16, 0.66)); kk = ss((f - (A_S - 11)) / 10)
    if f <= A_SE: kp = mix(wait, kh, kk, 0.03); kq = V((-0.2, -0.3, 0.9)).lerp(kd, kk)
    else: k = ss((f - A_SE - 1) / 8); kp = mix(kh, Q((-0.27, -0.12, 0.72)), k, 0.05); kq = kd.lerp(V((-0.3, -0.2, 0.9)), k)
    hold(KN, kp, kq.normalized(), CAMP); jolt = max(0, 1 - abs(f - A_UGH - 2) / 5)
    aL = mix(Q((0.17, -0.12, 0.62)), Q((0.20, -0.26, 0.90)), rec)
    cu.at(0.47 + 0.02 * rec, 0.31, -30); cu.pose(f, "confused" if f < A_SHOW + 4 else "skeptical" if f < A_SE - 6 else "shock" if f < A_UGH + 6 else "pained" if f < A_UGH + 16 else "angry", armL=aL, armR=kp, look=-1, head_yaw=lerp(-0.12, -0.02, rec), head_nod=0.10 * ss((f - A_SHOW) / 8) * (1 - rec), lean=0.25 * kk * (1 - rec) - 0.10 * rec, bob=0.02 * jolt, head_tilt=0.06 * rec + 0.03 * math.sin(f * 0.9) * jolt)
    grip(cu, "cu", f, R=kp)
    # the red curl grows on the blade and drops when the knife stops
    if A_S < f: g = max(0.15, ss(sc_)); CURL.scale = (g,) * 3; p = ks + V((-0.03, -0.03, 0.02 + 0.03 * g)); t = max(0, f - A_SE); z = max(BT + 0.055, p.z + 0.012 * t - 0.0055 * t * t); fell = min(1, t / 9); CURL.location = (p.x - 0.03 * fell, p.y - 0.09 * fell, z); CURL.rotation_euler = (0, -0.25 * (f - A_S) if f < A_SE else -0.25 * (A_SE - A_S) - 0.2 * min(t, 9), 0.5)
    else: away(CURL)
    for i, o in enumerate(DR):                                                       # red drops flicked off at the end of both strokes
        t = f - ((A_P1E, A_P2E)[i % 2] - 2 + i // 2); q0 = con(at(b)); vx = 0.006 + 0.004 * (i % 3); vz = 0.030 + 0.008 * (i // 2)
        p = q0 + V((vx * t, -0.006 * t * (1 + i % 2), vz * t - 0.0045 * t * t))
        if 0 < t and p.z > BT: o.location = p; o.scale = (1.0,) * 3
        else: away(o)

# ================================================================ story B
def shot_row(f):
    wd = 0
    for i, (act, x, y) in enumerate(SPOT):
        act.at(x, y, (10, 0, -10)[i]); T0 = B0 + OFF[i]; n = (f - T0) // CYC; g = f - T0 - n * CYC; w = V((x - 0.02, y - 0.27, 0.80)); rel = 29; fly = 11
        jig = 0.010 * math.sin(f * 1.1 + i)
        def stroke(g):
            """brush place along the pencil: out, back, out, back"""
            u = (g - 8) / 5.0; k = int(u); q = ss(u - k); return q if k % 2 == 0 else 1 - q
        carry = lambda m, g: mix(slot(i, m), w, ss(g / 7), 0.05)
        for m, pc in enumerate(PB[i]):
            if m > n or (m == n and g < 0): hold(pc.root, slot(i, m), (1, 0, 0), CAMP); pc.paint(); continue
            t = (n - m) * CYC + g                                                     # frames since this pencil was picked up
            if t < rel - 5: p = carry(m, t) + V((0, 0, jig if t > 7 else 0)); dv = V((1, 0, 0.10 * ss(t / 7)))
            elif t < rel: k = ss((t - rel + 5) / 5); p = w + V((0, 0.0, 0)) + V((0, -0.05 * k, 0.09 * k)); dv = V((1, 0, 0.10))
            else:
                u = min(1, (t - rel) / fly); e, ed = land(i, m); s = w + V((0, -0.05, 0.09)); p = s.lerp(e, u) + V((0, 0, 0.26 * 4 * u * (1 - u) * 0.9)); dv = V((1, 0, 0.10)).lerp(ed, u)
                if u < 1: dv = V((math.cos(0.0), 0, 0)) * 0 + V((1, 0, 0.10 * (1 - u))).lerp(ed, u)
            hold(pc.root, p, dv, CAMP if t < rel else V((x, y - 3, 6))); 
            if t >= 8: far = pc.L + 0.05; q1 = far if t >= 13 else 0.07 + far * stroke(t); q2 = -1 if t < 18 else far if t >= 23 else 0.07 + far * stroke(t); pc.paint(min(q1, far), min(q2, far))
            else: pc.paint()
            if m == n: cur = p; cdv = dv.normalized()
        # R hand: takes the pencil at its butt end, lets go, reaches for the next one
        off = V((-0.14, -0.030, 0.0))
        if g < rel: R_ = cur + cdv * -0.14 + V((0, -0.030, 0))
        else: R_ = mix(w + V((0, -0.05, 0.09)) + off, slot(i, min(NP - 1, n + 1)) + off, ss((g - rel) / (CYC - rel)), 0.03)
        # L hand: brush on the wood, dips into the pot while the other hand throws
        pt = V((x + 0.23, y - 0.25, BT + 0.115)); dv = V((1, 0, 0.10)).normalized()
        con = lambda gg: w + V((0, -0.028, jig + BR_ * 0.7)) + dv * (-0.14 + 0.32 * stroke(gg))
        if g < 8: tip = mix(pt, con(8), ss((g - 2) / 6), 0.08)
        elif g < 28: tip = con(g)
        else: tip = mix(con(28 - 1e-4), pt, ss((g - 28) / 6), 0.08)
        sw = math.cos((g - 8) / 5.0 * math.pi) if 8 <= g < 28 else 0; bd = V((-0.80 - 0.25 * sw, 0.10, -0.55)).normalized(); e, bl = BRB[i]; gh = tip - bd * bl; hold(e, gh, bd, CAMP)
        ex = (("grin", "smug"), ("laugh", "pained"), ("grin", "shock"))[i][(f - B0 + i * 19) // 40 % 2]
        act.pose(f, ex, armL=gh, armR=R_, look=0, breathe=False, bob=0.014 * math.sin(f * 0.63 + i * 2), lean=0.10, head_nod=0.12 + 0.05 * math.sin(f * 0.63 + i), head_tilt=0.07 * math.sin(f * 0.314 + i * 2), head_yaw=0.10 * math.sin(f * 0.2 + i) + (0.1, 0, -0.1)[i])
        grip(act, f"r{i}", f, L=gh, R=R_)
        # paint flying off at every turn of the brush
        for q in range(8):
            o = YD[i * 8 + q]; turn = (13, 18, 23, 28)[q % 4]; t = (g - turn) % CYC; o0 = w + V((0, -0.05, 0.05)) + dv * (0.18 if turn in (13, 23) else -0.14); vx = (1 if turn in (13, 23) else -1) * (0.012 + 0.007 * (q // 4) + 0.003 * (q % 3))
            p = o0 + V((vx * t, -0.010 * (1 + q // 4) * t, (0.040 + 0.010 * ((q * 3) % 4)) * t - 0.0042 * t * t))
            if 0 < t < 24 and p.z > 0.02 and (f - t) >= B0 - 30: o.location = p; o.scale = (1.0 if t > 1 else 0.6,) * 3
            else: away(o)
    # our maker strolls past outside, looks in, cannot believe it
    out = lambda x_, y_, yw, z=0.0: Act.at(mk, x_, y_, yw, OZ + z); mk.at = out
    MY = YW + 0.50
    if f < B_ARR: STROLL.go(mk, f, yaw_end=0, expr="smile" if f < B_ARR - 6 else "neutral", look=0, head_yaw=0.95 * (1 - ss((f - B_ARR + 7) / 8)))
    else:
        jump = max(0, math.sin(math.pi * (f - B_SEE) / 8)) if B_SEE <= f < B_SEE + 8 else 0; md = ss((f - B_MAD) / 7); st = ss((f - B_ARR) / 7)
        sh = 0.008 * math.sin(f * 1.7) * md; mk.at(sh, MY, 0, 0.05 * jump); sill = lambda s: V((s * 0.21 + sh, YW + 0.30, WZ0 + 0.045))
        thump = lambda ph: 0.07 * max(0, math.sin((f - B_MAD) * 0.55 + ph)) * md
        aL, aR = mix(rest(mk, "L"), sill(1), st, 0.05) + V((0, 0, thump(0))), mix(rest(mk, "R"), sill(-1), st, 0.05) + V((0, 0, thump(math.pi)))
        sweep = 0.30 * math.sin((f - B_SEE) * 0.13) * ss((f - B_SEE) / 5)
        mk.pose(f, "neutral" if f < B_SEE else "shock" if f < B_MAD else "angry", armL=aL, armR=aR, look=0 if f < B_MAD else (-1 if (f // 22) % 2 else 1), head_yaw=sweep, lean=0.10 * st, head_nod=0.10 * st, head_tilt=0.04 * math.sin(f * 1.3) * md)
        grip(mk, "mk", f, L=aL, R=aR)
    for i, o in enumerate(ST):                                                       # little puffs of steam from under the hat
        t = (f - B_MAD - 5 * i) % 20 if f >= B_MAD + 5 * i else -1; s = 1 if i % 2 else -1; u = t / 20
        if t < 0: o.scale = (0,) * 3; continue
        o.location = head(mk) + V((s * (0.27 + 0.16 * eo(u, 2)), -0.03, 0.10 + 0.13 * u)); o.scale = (0.075 * math.sin(math.pi * min(1, u * 0.92 + 0.08)),) * 3
STROLL = Walk([(1.60, YW + 0.50), (0.0, YW + 0.50)], B_WALK, B_ARR)

def tree_of(o): return [o] + [q for c in o.children for q in tree_of(c)]
MOVERS = None
def cull():
    """things parked under the floor or shrunk to nothing are switched off: Freestyle would still spend time on them"""
    global MOVERS
    if MOVERS is None: g = {o.name for q in (GA, GA1, GA2, GB) for o in q.o}; MOVERS = [[o, tree_of(o), None] for o in bpy.data.objects if o.parent is None and o.name not in g and o.type in ("EMPTY", "MESH")]
    for m in MOVERS:
        off = m[0].location.z < -15 or max(m[0].scale) < 1e-4
        if off != m[2]:
            for o in m[1]: o.hide_render = off
            m[2] = off
def anim(f):
    global CAMP
    A = f < (A1 + B0) / 2; one = f < A_CUT; GA.show(A); GA1.show(A and one); GA2.show(A and not one); GB.show(not A); FLY.rotation_euler = (0.0 + f * 0.02, D2(90), 0)
    cams(f, SHOTS); CAMP = cam.location.copy()                                    # camera first: props turn toward it, and a frame must not depend on the one before
    if A:
        for p in PB:
            for q in p: away(q.root)
        for e, _ in BRB: away(e)
        away(*YD); away(b2.ch.root, b3.ch.root)
        for o in ST: o.scale = (0,) * 3
        mk.__dict__.pop("at", None)
        if one: shot_proud(f); away(BAD.root, BRA, KN, CURL, *DR); rv.hide()
        else: shot_rival(f); mk.hide()
    else:
        for s in stars: s.scale = (0,) * 3
        away(GOOD, RAG, BAD.root, BRA, KN, CURL, *DR); cu.hide(); shot_row(f)
    cull(); bpy.context.view_layer.update()
SHOTS = [(A0, 0, A_CUT, (0.48, -2.95, 1.55), (0.0, 0.35, 0.95), 62, (-0.12, -2.45, 1.30), (0.02, 0.3, 0.92), 60, -1.0, 4.0, V((0, 0.25, 1.0)), 0.25),
         (A_CUT, 0, A1, (-0.45, -2.85, 1.18), (0.02, 0.3, 0.92), 60, (0.30, -2.46, 1.42), (0.05, 0.3, 0.90), 61, 1.0, 4.0, V((0, 0.15, 0.9)), 0.1),
         (B0, 0, B1, (-0.50, -3.15, 1.75), (-0.03, 0.3, 0.84), 60.5, (0.25, -3.25, 2.25), (0.0, 0.5, 0.93), 60, -1.0, 6.0, V((0, 0.6, 1.0)), 0.3)]
if __name__ == "__main__":
    if os.environ.get("DRY"):                                                        # no pictures, only the check that hands reach what they hold
        for f in frames: sc.frame_set(f); anim(f)
    else: run(anim)
