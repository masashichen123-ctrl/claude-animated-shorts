# 1046-1173: "The sun bleached them: the yellow ducks turned white, but they just kept swimming." One duck fades once from yellow to white, meets itself in the water, and swims off into the sunset with a frog that stayed green. Ends under the bath foam.
import os, sys; os.environ["BLIGHT"] = "sea"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx
DAY = ("#1f7cf0", "#58bcfc", "#fff2c0", "#2fa8dc"); SET_ = ("#6a3ab8", "#f0608a", "#ffc85a", "#c8587a")
WV = [(.15, 8.5, 80, .05, .6, 1.5), (.07, 4.1, 30, .04, 2.0, 1.4)]
WM, _ = watermat("w", ("#0b6ccc", "#1fa8ec", "#6ce2f6"), ("#5a3aa8", "#c85a9c", "#ffb878"), foam=("#ffffff", "#fff0d0"), haze=("#c8ecf6", "#ffbe6a"), z=(-.30, .32), hz=(26., 110.), fade=(16., 46.))
S = Sea("sea", WV, WM, c=(0., 4.), r0=80., R=190., n=200, s_=5.2, inkr=(14., 40.))
SUN = _em("sunb"); SUN.location = (0, 150, 40); SB = T.ell("sbb", (13., .5, 13.), (0, 0, 0), selflit("sunb", "#fff08a", 1.12), c="noline", seg=64, rings=32); SB.parent = SUN; SB.visible_shadow = False; SR = _em("sunr"); SR.parent = SUN
for i, (k, c, al) in enumerate(((1.28, "#fff6b0", .34), (1.62, "#fff0a0", .20))): o = T.ell(f"sbh{i}", (13. * k, .4, 13. * k), (0, 2 + i, 0), selflit(f"sunh{i}", c, 1.05, al), c="noline", seg=64, rings=32); o.parent = SUN; o.visible_shadow = False
for i in range(14):
    a = TAU * i / 14; bm = bmesh.new(); r0, r1, w = 18.5, 27 + 5 * (i % 2), .10; bm.faces.new([bm.verts.new((q * math.sin(a + s), 1., q * math.cos(a + s))) for q, s in ((r0, -w), (r1, -.02), (r1, .02), (r0, w))]); o = T.mesh_obj(f"ray{i}", bm, selflit("sunray", "#fff4a0", 1.08, .75), "noline", smooth=False); o.parent = SR; o.visible_shadow = False
CLM = soft("cl_sun", "#ffffff", shade=(.80, .74, .96), lo=-.2, hi=1.); CL = [cloud_(f"c{i}", p, s, i + 2, CLM, .05) for i, (p, s) in enumerate((((-20, 95, 17), 6.), ((21, 100, 27), 7.), ((-27, 110, 42), 8.), ((31, 105, 12), 5.), ((6, 120, 52), 7.)))]
D = Toy("duck", "du", .014, True); FG = Toy("frog", "fg", .014); RG = ringm("rg", .47, .06, 2, 1.12); RG2 = ringm("rg2", .47, .06, 4, 1.12); KF = .92
# its picture in the water: a second duck upside down, bluish, drawn a little nearer to the camera than the water
R_ = Toy("duck", "rf", .014, True); seen = {}
for o in R_.root.children_recursive:
    if o.type != "MESH": continue
    for sl in o.material_slots:
        m = sl.material
        if m.name not in seen:
            q = m.copy(); seen[m.name] = q; N, L = q.node_tree.nodes, q.node_tree.links; em = next((n for n in N if n.bl_idname == "ShaderNodeEmission"), None)
            if em:
                i = em.inputs["Color"]; src = i.links[0].from_socket if i.links else None
                if src is None: rgb = N.new("ShaderNodeRGB"); rgb.outputs[0].default_value = i.default_value; src = rgb.outputs[0]
                L.new(T._mix(N, L, src, _hx("#3aa6ea"), .55), i)
        o.data = o.data.copy() if o.data.users > 1 else o.data; o.material_slots[sl.slot_index].material = seen[m.name]
    o.visible_shadow = False
WL_ = [shape(f"wl{i}", FOAMM, lambda x, y, z: (x * .17, y * .016 * (1 - x * x * .5), z * .004), 20, 8) for i in range(5)]; [setattr(o, "visible_shadow", False) for o in WL_]
DR = [I(T.ell(f"dr{i}", (.030, .024, .042), (0, 0, 0), DROPM, c="noline", seg=14, rings=10), .008, None, False) for i in range(4)]
r = random.Random(6); M = flockmesh(("duck", "beaver", "frog", "turtle"), .022, .55); RM = ringm("rm", .47, .07, 5, 1.12); RM.hide_render = True; FL = []
for i in range(34):
    y = 3.0 + i * .95; x = (1 if i % 2 else -1) * r.uniform(1.1 + .02 * y, 2.0 + .25 * y); k = ("duck", "duck", "frog", "duck", "beaver", "turtle", "duck")[i % 7]; FL.append((inst(f"fl{i}", M[k]), inst(f"fr{i}", RM.data), x, y, r.uniform(0, 6), r.uniform(-50, 50)))
WP = Wipe(); SPK = stars(6, "sk", "#ffffff"); finish_uv(); tinted(("sunb",) if False else ()); KICKS += [(1121, .4)]
def anim(f):
    u = ss((f - 1112) / 26); STK.default_value = u; sky2(DAY, SET_, u); a = mixc("#ffffff", "#ffd8d0", u); AMB.default_value = (*a[:3], 1); light(V((-.30, -.52, -.80)).lerp(V((.20, -.88, -.42)), u) if False else V((.36, .62, -.70)).lerp(V((-.22, .55, -.80)), u), 1.)
    SUN.location = V((13, 150, 60)).lerp(V((0, 150, 9.5)), ss((f - 1106) / 34)); SUN.scale = (1 + .02 * math.sin(f * .2),) * 3; SR.rotation_euler = (0, f * .012, 0)
    for i, c in enumerate(CL): c.location.x += 0
    bl = ss((f - 1056) / 52) if f < 1108 else 1.; go = max(0, f - 1124); y = .052 * max(0, go - 6) + .0033 * min(go, 12) ** 2 * .5; tr = ss((f - 1121) / 14); w = math.sin(f * .20)
    lk = ss((f - 1096) / 7) * (1 - ss((f - 1119) / 5)); sh = bump(f, 1108, 6); hot = ss((f - 1052) / 8) * (1 - ss((f - 1092) / 8)); bk = ss((f - 1150) / 7) * (1 - ss((f - 1164) / 5)); sl = key(f, (1115, 1.), (1117, .90), (1118, .10), (1120, 0.))
    X = -.10 - .28 * tr; swim(D, S, X, y, f, lerp(6, 172, tr), 1., .75, 0, pitch=3 * w * (.4 + tr) + 5 * lk, roll=3 * math.sin(f * .13), sq=1 - .03 * hot * math.sin(f * .3))
    D.act(lid=lerp(lerp(.40, .62, hot), .02 + .0 * lk, lk) if f < 1116 else .46, look=(.0, -.5 * lk), nod=26 * lk * (1 - .25 * sh) - 8 * hot + 2 * w, tilt=6 * math.sin(f * .13) * hot + 7 * bk, yaw=-118 * bk, beak=max(.45 * hot * (.6 + .4 * math.sin(f * .35)), .9 * sh, .6 * bump(f, 1124, 5)), wing=.10 + .5 * sh + .45 * hot * abs(math.sin(f * .33)) + tr * (.25 + .2 * math.sin(f * .4)), bleach=bl, slip=sl)
    if f < 1094: [setattr(e.l, "scale", (1.13,) * 3) for e in D.eyes]  # the lids clear the pupils and their lights all through the sunbath
    RG.location = (X, y, float(S.h(X, y, f)) + .005); RG.rotation_quaternion = V((0, 0, 1)).rotation_difference(S.n(X, y, f, .35)) @ Euler((0, 0, D2(lerp(6, 172, tr)))).to_quaternion(); show(RG, 1)
    fx, fy = lerp(1.02, .62, tr), .55 * (1 - tr) + y + .25 * tr; hp = .22 * abs(math.sin((f - 1131) * math.pi / 13)) * (1131 <= f <= 1157); swim(FG, S, fx, fy, f, lerp(-14, 186, tr), KF, .75, hp, roll=4 * math.sin(f * .11 + 2)); FG.act(lid=.42 if f < 1100 else lerp(.05, .35, ss((f - 1116) / 5)), look=(-.6 * ss((f - 1066) / 8) * (1 - tr), 0), yaw=-24 * ss((f - 1066) / 8) * (1 - tr) + 95 * bk, wing=.2 + 2 * hp, tilt=5 * math.sin(f * .1), nod=0)
    RG2.location = (fx, fy, float(S.h(fx, fy, f)) + .005); RG2.rotation_quaternion = Euler((0, 0, D2(-14))).to_quaternion(); show(RG2, KF)
    for i, o in enumerate(DR): t = ((f - 1058) / 17 + i / 4) % 1; s = 1 if i % 2 else -1; o.location = V((X + s * (.33 + .26 * t), -.18, 1.02 + .22 * t - .75 * t * t)); show(o, hot * math.sin(math.pi * t) ** .5 if hot > .02 else 0)
    for o, rg, x, y0, p, yw in FL: yy = y0 + .040 * go * (y0 < 60); ya = lerp(yw, 180 + yw * .3, ss((f - 1116 - p * 2) / 14)); bput(o, S, x, yy, f, ya + 5 * math.sin(f * .07 + p), .95, .7, 4 * math.sin(f * .13 + p)); o.color = (1 - bl, 1, 1, 1); rg.location = (x, yy, o.location.z + .01); rg.rotation_quaternion = o.rotation_quaternion; rg.scale = (.95,) * 3
    [show(o, 0) for o in SPK]; burst(SPK, f, 1120, V((X, y - .25, .95)), .42, .78, .07, 13, -.1, math.pi + .1)
    cams(f, [(1040, 0, 1100, (.62, -3.95, 1.05), (.26, .3, .86), 45, (.34, -3.25, 1.10), (.16, .1, .72), 43, -1., 7, V((0, -.2, .8)), .0), (1088, 17, 1122, (.05, -3.35, 1.50), (.02, 0, -.02), 47, (-.05, -3.10, 1.48), (-.02, 0, .0), 46, .8, 7, V((0, -.2, .7)), .0), (1116, 24, 1178, (.10, y - 3.9, 1.75), (.06, y + 4, 1.35), 45, (.0, y - 5.4, 2.5), (.02, y + 6, 1.9), 46, .8, 9, V((X, y, .6)), .0)])
    S.set(f)
    # ---- the picture in the water: same line of sight, a bit nearer
    on = ss((f - 1088) / 12) * (1 - ss((f - 1117) / 9)); R_.hide(on < .02); [show(o, 0) for o in WL_]
    if on >= .02:
        c = cam.location; k = .40; h0 = float(S.h(X, y, f)); p = V((X, y, h0)); z = lambda q: c + (V(q) - c) * k; wb = .012 * math.sin(f * .35); R_.root.location = z(p + V((0, -.12, -.30 - 1.7 * (1 - on)))); R_.root.rotation_quaternion = Euler((0, D2(-3) * math.sin(f * .13), D2(lerp(6, 172, tr)))).to_quaternion(); R_.root.scale = (k * (1 + wb), k, -k * (.92 + wb)); R_.act(lid=.02 if f < 1116 else .46, look=(0, -.5), nod=26 * lk * (1 - .25 * sh), beak=.9 * sh, wing=.1 + .5 * sh, bleach=bl, slip=sl)
        for i, o in enumerate(WL_): q = V((X + (-.22, .24, -.05, .30, -.30)[i] + .03 * math.sin(f * .2 + i), y, h0 - .42 - .20 * i)); o.location = c + (q - c) * .33; o.rotation_euler = (1.2, 0, 0); show(o, .33 * on * (.8 + .3 * math.sin(f * .3 + i)))
    WP.set(.5 * (f - 1164) / 9.5 if f > 1164 else 0)
if __name__ == "__main__": finish(anim)
