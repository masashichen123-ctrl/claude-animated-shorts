# Shared pieces for the pizza table Short. Everything of ../tennis/common.py (which stacks bakersdozen, donut, trafficlight and jeans) plus the tiny table, pizza, pizza box, toppings with faces and the cast.
# A scene file does:   import os; os.environ["BLIGHT"] = "day"   # day | golden | interior
#                      from common import *   ... set, cast, props ...   def anim(f): ...; cams(f, SHOTS)     run(anim, soft={objects reshaped every frame})
# Render: python scene_x.py <out_dir> <a-b | list> [scale]        PREVIEW=1 = fast, no ink; SKIP=1 = resume
import os, sys, importlib.util as _iu
import numpy as np
_h = os.path.dirname(os.path.abspath(__file__)); _s = _iu.spec_from_file_location("tn_common", os.path.join(_h, "..", "tennis", "common.py")); TN = _iu.module_from_spec(_s); sys.modules["tn_common"] = TN; _s.loader.exec_module(TN)
globals().update({k: v for k, v in vars(TN).items() if not k.startswith("__") and k not in ("_h", "_s", "_iu")}); HERE = _h
PLASTIC = soft("pzplastic", "#fbfbff", shade=(.70, .74, .94), lo=0., hi=1.2, gloss=.6)
CARD = soft("pzcard", "#d9a566", shade=(.62, .50, .62), lo=0., hi=1.25); CARDIN = soft("pzcardin", "#efd3a2", shade=(.66, .56, .66), lo=0., hi=1.25); CARDWET = soft("pzcardwet", "#a8713f", shade=(.58, .46, .60), lo=0., hi=1.25, gloss=.3)
CRUST = soft("pzcrust", "#dd9440", shade=(.64, .44, .52), lo=0., hi=1.25); CHEESE = soft("pzcheese", "#ffcf4a", shade=(.80, .56, .50), lo=0., hi=1.25, gloss=.6); PEPP = soft("pzpepp", "#d43a2c", shade=(.60, .38, .52), lo=0., hi=1.25, gloss=.4)
BASIL = soft("pzbasil", "#3f9a3c", shade=(.48, .54, .62), lo=0., hi=1.25); OLIVE = soft("pzolive", "#3a3050", shade=(.56, .52, .76), lo=0., hi=1.25, gloss=.6); MUSH = soft("pzmush", "#f4e3cb", shade=(.70, .60, .74), lo=0., hi=1.25)
_WH = T.flat("pzwhite", "#ffffff", 1.0); _BK = T.flat("pzblack", "#1c1626", 1.0); _MO = T.flat("pzmouth", "#8a1f2c", 1.0)
def tiny_table(name="tt", r=.50, h=.52, ol=.010, mat=None):
    """THE STAR: round white plastic top on three legs, root at the feet, real shape at any size: root.scale = (.12,)*3 puts it in a pizza, 1.0 is a garden table for a doll"""
    root = _em(name); m = mat or PLASTIC; P_ = [lathe(name + "_top", [(0, h - .045), (r * .93, h - .045), (r, h - .03), (r, h - .005), (r * .95, h + .004), (r * .90, h - .006), (0, h - .006)], m, "noline", 40, True)]
    for i in range(3):
        a = math.tau * (i / 3 + .25); q = lathe(f"{name}_l{i}", [(0, 0), (.030, 0), (.036, .012), (.062, h - .05), (0, h - .05)], m, "noline", 14, True); q.location = (r * .66 * math.cos(a), r * .66 * math.sin(a), 0); P_.append(q)
    for o in P_: o.parent = root; _hull(o, ol, taper=0.0)
    return root
def pizza(name="pz", r=.52, pepperoni=9, basil=7, olives=6, seed=1, ol=.007, bitten=False):
    """whole pizza, root at its underside; r = .52 fits PizzaBox(w=1.2). Toppings lie on the cheese (top at z = .062 for r=.52, scaled with r)"""
    root = _em(name); k = r / .52; R = random.Random(seed); crust = torus(name + "_cr", r * .93, .046 * k, (0, 0, .044 * k), (0, 0, 0), CRUST, c="noline", seg=48, rs=12)
    for i, v in enumerate(crust.data.vertices): a = math.atan2(v.co.y, v.co.x); v.co.z += .006 * k * math.sin(7 * a) + .004 * k * math.sin(13 * a + 1)
    ch = lathe(name + "_ch", [(0, .012 * k), (r * .92, .012 * k), (r * .92, .054 * k), (r * .60, .062 * k), (0, .064 * k)], CHEESE, "noline", 48, True); objs = [(crust, ol), (ch, 0)]; spots = []
    def spot(d):
        for _ in range(400):
            a, q = R.uniform(0, math.tau), math.sqrt(R.random()) * r * .78; p = (q * math.cos(a), q * math.sin(a))
            if all(math.hypot(p[0] - s[0], p[1] - s[1]) > (d + s[2]) for s in spots): spots.append((*p, d)); return p
        return None
    for i in range(pepperoni):
        p = spot(.075 * k)
        if p: objs.append((_cyl(f"{name}_p{i}", .070 * k, .014 * k, (*p, .068 * k), PEPP), .004 * k))
    for i in range(olives):
        p = spot(.034 * k)
        if p: objs.append((torus(f"{name}_o{i}", .022 * k, .010 * k, (*p, .070 * k), (0, 0, 0), OLIVE, c="noline", seg=18, rs=8), .003 * k))
    for i in range(basil):
        p = spot(.045 * k)
        if p: q = lathe(f"{name}_b{i}", [(0, 0), (.040 * k, .004 * k), (.034 * k, .010 * k), (0, .014 * k)], BASIL, "noline", 14, True); q.scale.y = .55; q.location = (*p, .064 * k); q.rotation_euler = (0, 0, R.uniform(0, 3)); objs.append((q, .003 * k))
    for o, l in objs: o.parent = root; _hull(o, l, taper=0.0) if l else None
    return root
class PizzaBox:
    """cardboard pizza box, root on the ground in the middle of the tray, front to -y, w x w x h. The lid is hinged along the back.
    lid(deg, sag=0..1, wet=False, prop=None): 0 = closed, 105 = open; sag = the soaked middle hangs down (1 = down to the pizza). prop = height above the root of something that holds up the middle.
    monster(on, look=(0,0)): two big eyes on top of the front edge of the lid, for the box that eats cheese (open the lid 15-45 deg like a mouth; teeth and tongue show).
    .lid_o and its outline .hl are reshaped by lid(): give them to run(soft={b.lid_o, b.hl})."""
    N = 16
    def __init__(s, name="pb", w=1.2, h=.17, mat=None):
        s.w, s.h = w, h; s.root = _em(name); m = mat or CARD; t = .014; s.hinge = _em(name + "_hg"); s.hinge.parent = s.root; s.hinge.location = (0, w / 2, h); P_ = [box(name + "_bt", w, w, t, (0, 0, t / 2), m)]
        P_ += [box(name + "_s0", w, t, h, (0, -w / 2, h / 2), m), box(name + "_s1", w, t, h, (0, w / 2, h / 2), m), box(name + "_s2", t, w, h, (-w / 2, 0, h / 2), m), box(name + "_s3", t, w, h, (w / 2, 0, h / 2), m)]
        inn = box(name + "_in", w - .03, w - .03, .004, (0, 0, t + .003), CARDIN); inn.parent = s.root
        for o in P_: o.parent = s.root; _hull(o, .008, taper=0.0)
        n = s.N; bm = bmesh.new(); s.uv = []; g = []
        for q in (0, 1):
            g.append([[bm.verts.new(((i / n - .5) * w, -j / n * w, .014 * (1 - q))) for i in range(n + 1)] for j in range(n + 1)]); s.uv += [(i / n, j / n, q) for j in range(n + 1) for i in range(n + 1)]
        for q in (0, 1):
            for j in range(n):
                for i in range(n):
                    a = (g[q][j][i], g[q][j][i + 1], g[q][j + 1][i + 1], g[q][j + 1][i]); f = bm.faces.new(a if q else a[::-1]); f.material_index = q
        ed = [(0, i) for i in range(n)] + [(j, n) for j in range(n)] + [(n, n - i) for i in range(n)] + [(n - j, 0) for j in range(n)]
        for a, b in zip(ed, ed[1:] + ed[:1]): bm.faces.new((g[0][a[0]][a[1]], g[0][b[0]][b[1]], g[1][b[0]][b[1]], g[1][a[0]][a[1]]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); s.lid_o = T.mesh_obj(name + "_lid", bm, m, "noline", smooth=False); s.lid_o.data.materials.append(CARDIN); s.lid_o.parent = s.hinge; s.mats = (m, CARDIN); s.hl = _hull(s.lid_o, .008, taper=0.0) or s.lid_o.children[0]
        s.flap = box(name + "_fl", w * .96, t, h * .62, (0, -w + t, -h * .31), m); s.flap.parent = s.hinge; _hull(s.flap, .007, taper=0.0)
        s.mon = _em(name + "_mo"); s.mon.parent = s.hinge; s.pup = []
        for x in (-1, 1):
            e = T.sphere(f"{name}_ey{x}", .125, (x * .17, -w + .15, .11), _WH, c="noline") if hasattr(T, "sphere") else lathe(f"{name}_ey{x}", [(.125 * math.sin(math.pi * i / 14), -.125 * math.cos(math.pi * i / 14)) for i in range(15)], _WH, "noline", 24, True)
            e.location = (x * .17, -w + .15, .11); e.parent = s.mon; _hull(e, .010, taper=0.0); p = lathe(f"{name}_pu{x}", [(.052 * math.sin(math.pi * i / 10), -.052 * math.cos(math.pi * i / 10)) for i in range(11)], _BK, "noline", 18, True); p.parent = s.mon; s.pup.append((p, x))
        s.teeth = [lathe(f"{name}_t{i}", [(0, -.10), (.046, 0), (0, 0)], _WH, "noline", 4) for i in range(9)]
        for i, o in enumerate(s.teeth): o.parent = s.mon; o.location = ((i - 4) * w * .108, -w + .012, -h * .60); _hull(o, .006, taper=0.0)
        s.monster(False); s.lid(0)
    def lid(s, deg, sag=0., wet=False, prop=None):
        s.hinge.rotation_euler = (-D2(deg), 0, 0); d = s.h - .078; co = []
        for u, v, q in s.uv:
            b = math.sin(math.pi * u) ** .8 * math.sin(math.pi * v) ** .8 if 0 < u < 1 and 0 < v < 1 else 0; z = -sag * d * b
            if prop is not None: k = max(0, 1 - math.hypot(u - .5, v - .5) / .16); z = max(z, prop - s.h) if k > 0 else z
            co += [(u - .5) * s.w, -v * s.w, z + (.014 if q == 0 else 0)]
        s.lid_o.data.vertices.foreach_set("co", co); s.lid_o.data.update(); nn = np.empty(len(co), 'f4'); s.lid_o.data.vertex_normals.foreach_get('vector', nn); s.hl.data.vertices.foreach_set("co", np.array(co, 'f4') + nn * .008); s.hl.data.update()          # the ink outline follows
        s.lid_o.data.materials[0] = CARDWET if wet else s.mats[0]
    def monster(s, on=True, look=(0, 0)):
        for o in s.mon.children_recursive: o.hide_render = not on
        for p, x in s.pup: v = V((look[0], -1, look[1])).normalized() * .088; p.location = (x * .17 + v.x, -s.w + .15 + v.y, .11 + v.z)
class Topping:
    """little pizza person: kind = "pepperoni" | "olive" | "mushroom" | "tomato"; about .62 high at scale 1, root between the feet, front to -y. face("happy" | "scared" | "flat"); look(x, z) -1..1; arms(l, r) degrees, 0 = hanging, 170 = up"""
    def __init__(s, name="tp", kind="pepperoni"):
        s.root = _em(name); s.body = _em(name + "_b"); s.body.parent = s.root; s.body.location = (0, 0, .36); B = []; col = soft("pzcharblk", "#241c30", shade=(.7, .7, .8), lo=0., hi=1.2)
        if kind == "pepperoni": B.append(_cyl(name + "_d", .24, .10, (0, 0, 0), PEPP, (math.pi / 2, 0, 0))); y = -.052
        elif kind == "mushroom": B += [lathe(name + "_c", [(0, .24), (.12, .225), (.22, .15), (.25, .05), (.22, .02), (0, .02)], MUSH, "noline", 28, True), lathe(name + "_s", [(0, -.24), (.10, -.24), (.13, -.20), (.12, .03), (0, .03)], MUSH, "noline", 24, True)]; y = -.135
        else: B.append(lathe(name + "_o", [(.21 * math.sin(math.pi * i / 16), -(.21 if kind == "tomato" else .24) * math.cos(math.pi * i / 16)) for i in range(17)], OLIVE if kind == "olive" else PEPP, "noline", 28, True)); y = -.205
        for o in B: o.parent = s.body; _hull(o, .010, taper=0.0)
        zf = -.07 if kind == "mushroom" else .03; s.y, s.zf = y, zf; s.pu = []; s.fc = {}
        for x in (-1, 1):
            e = lathe(f"{name}_e{x}", [(.058 * math.sin(math.pi * i / 10), -.058 * math.cos(math.pi * i / 10)) for i in range(11)], _WH, "noline", 18, True); e.parent = s.body; e.location = (x * .062, y - .012, zf + .03); e.scale.y = .5; _hull(e, .005, taper=0.0)
            p = lathe(f"{name}_p{x}", [(.024 * math.sin(math.pi * i / 8), -.024 * math.cos(math.pi * i / 8)) for i in range(9)], _BK, "noline", 12, True); p.parent = s.body; s.pu.append((p, x))
        ln = lambda nm, pts: [setattr(q, "parent", s.body) or q for q in (rod(f"{nm}{i}", V((a[0], y - .010, a[1])), V((b[0], y - .010, b[1])), .009, _BK, c="noline") for i, (a, b) in enumerate(zip(pts, pts[1:])))]
        s.fc["happy"] = ln(name + "_mh", [(.06 * math.cos(D2(200 + 14 * i)), zf - .045 + .045 * math.sin(D2(200 + 14 * i))) for i in range(11)]); s.fc["flat"] = ln(name + "_mf", [(-.045, zf - .075), (.045, zf - .075)])
        o = _cyl(name + "_ms", .036, .02, (0, y - .004, zf - .085), _MO, (math.pi / 2, 0, 0)); o.parent = s.body; _hull(o, .006, taper=0.0); s.fc["scared"] = [o, *o.children_recursive]
        s.leg = [rod(f"{name}_l{x}", V((x * .07, 0, .22)), V((x * .08, 0, .012)), .013, col, c="noline") for x in (-1, 1)]; s.arm = []
        for l in s.leg: l.parent = s.root
        for x in (-1, 1): e = _em(f"{name}_ar{x}"); e.parent = s.body; e.location = (x * (.12 if kind == "mushroom" else .19), y * .3, zf - .03); r = rod(f"{name}_a{x}", V((0, 0, 0)), V((0, 0, -.19)), .012, col, c="noline"); r.parent = e; s.arm.append((e, x))
        s.face("happy"); s.look(0, 0); s.arms(20, 20)
    def face(s, k):
        for n, L in s.fc.items():
            for o in L: o.hide_render = n != k
    def look(s, x, z):
        for p, sx in s.pu: p.location = (sx * .062 + .024 * x, s.y - .036, s.zf + .03 + .024 * z)
    def arms(s, l, r):
        for (e, x), a in zip(s.arm, (l, r)): e.rotation_euler = (0, -x * D2(a), 0)

# ------------------------------------------------ recurring cast (use these, do not restyle them)
def dad(name="dd", seed=3): return Act(Char(name, shirt="#4a7fe0", hair="#5a3420"), seed)                                              # today's family
def mum(name="mm", seed=8): return Act(Char(name, shirt="#e2569a", hair="#c9612a"), seed)
def girl(name="gl", seed=9): return Act(Char(name, shirt="#ffb52e", hair="#3a2a30", scale=.84), seed)                                  # the kid who knows what it is for, yellow shirt
def argentine(name="ag", seed=5): return Act(Char(name, shirt="#6fb7ea", hair="#2b2430", moustache=True), seed)                        # 1974 inventor: sky-blue shirt, black hair, moustache
def newyorker(name="ny", seed=6): return Act(Char(name, shirt="#8a4fc8", hair="#7a2f1e"), seed)                                        # 1985 patent holder: purple shirt, dark red hair
def pizzaiolo(name="pi", seed=2): a = Act(Char(name, shirt="#fbf7ee", hair="#2b2430", hair_style="none", moustache=True), seed); bakers_cap(a.ch); apron(a.ch, "#d8463c"); return a      # pizza baker, white cap, red apron
def local(name="lc", shirt="#3fae6a", hair="#2b2430", seed=7): return Act(Char(name, shirt=shirt, hair=hair), seed)                     # guests and passers-by, vary the colours
