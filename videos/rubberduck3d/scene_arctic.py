# 965-1045: "Some drifted all the way up to the Arctic ice." Down from the northern lights to a duck between the floes; it hops out beside a puzzled polar bear, wearing a tiny scarf.
import os, sys; os.environ["BLIGHT"] = "arctic"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx
SK0 = ("#101c58", "#24409c", "#5a86d8", "#1c3f88"); SK1 = ("#16246e", "#3558c0", "#9cc8f6", "#2a6fa8")
WV = [(.10, 7.5, 75, .045, .6, 1.4), (.05, 3.4, 20, .035, 2.0, 1.4)]
WM, _ = watermat("w", ("#12408c", "#1f6cc0", "#58b8ea"), ("#12408c", "#1f6cc0", "#58b8ea"), z=(-.22, .22), hz=(26., 90.), haze=("#8cbcf0", "#8cbcf0"), fade=(16., 40.))
S = Sea("sea", WV, WM, c=(0., 3.), R=150., n=180, s_=5.0, inkr=(10., 30.))
ICE = T.toon("ar_ice", "#fbfdff", shadow=(.66, .74, 1.), ao=False); AQ = T.toon("ar_aq", "#8fd8f6", shadow=(.56, .62, .92), ao=False); AQ2 = T.toon("ar_aq2", "#5ab4e6", shadow=(.56, .60, .92), ao=False)
def floe(n, x, y, r, h=.34, seed=1, sy=.8):
    """flat slab of ice: white top, blue broken side, a paler foot under water"""
    e = _em(n); e.location = (x, y, 0); q = random.Random(seed); m = 13; bm = bmesh.new(); rr = [r * q.uniform(.80, 1.12) for _ in range(m)]; L = []
    for k, z in ((1.0, h), (1.05, h - .05), (.98, .02), (.86, -.5)): L.append([bm.verts.new((rr[i] * k * math.cos(TAU * i / m), rr[i] * k * math.sin(TAU * i / m) * sy, z)) for i in range(m)])
    bm.faces.new(L[0]).material_index = 0
    for a, b in zip(L, L[1:]):
        for i in range(m): bm.faces.new((a[i], a[(i + 1) % m], b[(i + 1) % m], b[i])).material_index = 0 if a is L[0] else 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n + "m", bm, [ICE, AQ], "noline", smooth=False); I(o, .022, e, False); return e
MAIN = floe("fm", .30, .55, 1.62, .34, 3, .74); FS = [(floe(f"f{i}", x, y, r, h, i + 4), i) for i, (x, y, r, h) in enumerate(((-2.2, 3.0, .85, .26), (2.7, 3.4, 1.0, .3), (-1.5, 6.4, 1.3, .3), (3.2, 7.5, 1.5, .34), (-4.2, 5.0, 1.1, .3), (.6, 10.5, 1.7, .3), (-5.0, 11., 1.8, .4), (-2.45, -.55, .42, .2), (2.55, -.9, .40, .2)))]
mountain("bga", ((-9, 5.2), (-5.2, 7.4), (-2.2, 4.0), (4.6, 6.0), (8.8, 8.2), (13, 5)), 24, "#8fd0f4", ol=.06, depth=3., base=-.6); mountain("bgb", ((-24, 8), (-15, 11), (-7, 7.5), (1, 9.5), (10, 7), (19, 11.5), (28, 8)), 52, "#7fa8e4", ol=.09, depth=5., base=-1.)
AU = []
for i, (c, y, z, h, ph) in enumerate((("#4affb0", 100, 40, 22, 0.), ("#ff7ad0", 104, 52, 18, 1.7), ("#58d8ff", 108, 30, 20, 3.1))):
    for k in range(4):
        bm = bmesh.new(); R = []; hh = h * (1 - .22 * k)
        for j in range(61): x = -75 + 150 * j / 60; w = 6 * math.sin(x * .055 + ph) + 3 * math.sin(x * .12 + ph * 2); R.append([bm.verts.new((x, y - k * .5, z + w)), bm.verts.new((x, y - k * .5, z + w + hh * (.75 + .25 * math.sin(x * .21 + ph))))])
        [bm.faces.new((p[0], q[0], q[1], p[1])) for p, q in zip(R, R[1:])]; o = T.mesh_obj(f"au{i}{k}", bm, selflit(f"au{i}", c, 1., .17), "noline", smooth=False); o.visible_shadow = False; AU.append((o, ph + k * .15))
r = random.Random(5); o = balls("stars", [((r.uniform(-70, 70), 118, r.uniform(26, 95)), r.uniform(.16, .36)) for _ in range(70)], selflit("ar_star", "#fff6d0", 1.1), 8, 6); o.visible_shadow = False
# ---------------- the polar bear, sitting
FUR = soft("ar_fur", "#fffaf0", shade=(.66, .68, .95), lo=.0, hi=1.4); MUZ = soft("ar_muz", "#fff0dc", shade=(.76, .72, .92), lo=0., hi=1.1); PAD = soft("ar_pad", "#8a6a86", shade=(.6, .54, .8), lo=0., hi=1.1); OL = .020; J = lambda o, p, k=1., e=False: I(o, OL * k, p, e)
BR = _em("bear"); BR.parent = MAIN; BR.location = (.42, .10, .34); BB = _em("bearb"); BB.parent = BR; J(shape("bbod", FUR, lambda x, y, z: (x * .60 * (1 - .24 * z), y * .52 * (1 - .20 * z), z * .62 + .56 - .06 * (z < -.8)), 40, 26), BB)
for s in (-1, 1): J(shape(f"bleg{s}", FUR, lambda x, y, z: (x * .19, y * .33, z * .19), 28, 16), BB); bpy.data.objects[f"bleg{s}"].location = (s * .38, -.44, .19); J(T.ell(f"bpad{s}", (.10, .03, .10), (s * .38, -.765, .19), PAD, c="noline"), BB, .5)
BH = _em("bearh"); BH.parent = BB; BH.location = (0, -.10, 1.30); J(shape("bhd", FUR, lambda x, y, z: (x * .44, y * .39, z * .37), 40, 26), BH)
for s in (-1, 1): J(T.ell(f"bear{s}", (.13, .08, .13), (s * .33, .02, .29), FUR, c="noline", seg=26, rings=14), BH); T.ell(f"beai{s}", (.075, .03, .075), (s * .33, -.055, .285), PAD, c="noline").parent = BH
J(T.ell("bmz", (.205, .19, .150), (0, -.33, -.10), MUZ, c="noline", seg=30, rings=18), BH); J(T.ell("bns", (.085, .055, .058), (0, -.505, -.025), INKT, c="noline"), BH, 0); T.ell("bng", (.022, .012, .013), (-.028, -.556, -.006), GLN, c="noline").parent = BH; MO = _em("bmo"); MO.parent = BH; MO.location = (0, -.515, -.155); J(T.ell("bmo1", (.040, .03, .040), (0, .0, 0), soft("ar_mo", "#8a2f4a", shade=(.6, .5, .7), lo=0., hi=1.1), c="noline"), MO, .7)
EY = [Eye(BH, f"be{s}", (s * .165, -.300, .095), (.105, .080, .125), FUR, .016, s * .22, .48) for s in (-1, 1)]; BW = []
for s in (-1, 1): e = _em(f"bbr{s}"); e.parent = BH; e.location = (s * .17, -.285, .270); o = pline(f"bbrl{s}", [V((lerp(-.085, .085, i / 6), .0, .030 * math.sin(math.pi * i / 6))) for i in range(7)], .017); o.parent = e; BW.append((e, s))
AR = []
for s in (-1, 1): e = _em(f"bar{s}"); e.parent = BB; e.location = (s * .47, -.12, .86); J(shape(f"barm{s}", FUR, lambda x, y, z: (x * .135 * (1 + .12 * z), y * .145, z * .33 - .27), 28, 18), e); AR.append((e, s))
D = Toy("duck", "du", .021); SCF = duckscarf(D, "#ff4a5e", .010); RG = ringm("rg", .47, .06, 2, 1.12); SP = Splash("sp", 16, .06, .009); SN = [T.ell(f"sn{i}", (1, 1, 1), (0, 0, 0), selflit("ar_sn", "#ffffff", 1.05), c="noline", seg=10, rings=6) for i in range(34)]; [setattr(o, "visible_shadow", False) for o in SN]
finish_uv(); tinted(("ar_ice",) if False else ()); KICKS += [(1031, .4)]; PJ = 1006; PL_ = 1016
def anim(f):
    AMB.default_value = (1, 1, 1, 1); u = ss((f - 965) / 20); sky2(SK0, SK1, u); light((.56, .70, -.50), 1.); SP.off()
    for o, p in AU: o.location = (4 * math.sin(f * .035 + p), 0, 46 * (1 - ss((f - 955) / 24)) + 2.2 * math.sin(f * .05 + p * 2))
    for e, i in FS: p = e.location; p.z = float(S.h(p.x, p.y, f)) * .8; e.rotation_euler = (.03 * math.sin(f * .05 + i), .03 * math.sin(f * .043 + i * 2), .1 * math.sin(f * .01 + i))
    dip = -.05 * math.exp(-max(0, f - PL_) / 8) * math.sin((f - PL_) * .4) * (f > PL_); MAIN.location = (.30, .55, float(S.h(.3, .55, f)) * .7 + dip); MAIN.rotation_euler = (.012 * math.sin(f * .05), .015 * math.sin(f * .045 + 1), 0); bpy.context.view_layer.update()
    for i, o in enumerate(SN): r = random.Random(i); y = r.uniform(-1.6, 5); z = 3.6 - ((f * r.uniform(.016, .026) + r.uniform(0, 4)) % 3.7); o.location = (r.uniform(-2.2, 2.2) + .2 * math.sin(f * .05 + i), y, z); show(o, r.uniform(.012, .022) * ss((3.6 - z) / .3) * ss((z + .1) / .3) * (0 if abs(o.location.x) < .75 and y < .4 else 1))
    # ---- the duck drifts in from the left, shivers, hops out on the ice
    TP = MAIN.matrix_world @ V((-.62, -.42, .34 + .14 * .62)); K = .62; w0 = V((-.62, -1.22, 0)); q = max(0, min(1, (f - 960) / (PJ - 960))); x = lerp(-.48, w0.x, ss(q)); y = lerp(-2.3, w0.y, 1 - (1 - q) ** 1.3); shv = .02 * math.sin(f * 2.4) * (bump(f, 994, 10) + bump(f, 1024, 5))
    if f < PJ: swim(D, S, x + shv, y, f, lerp(20, 58, q), K, .7, -.10 * bump(f, PJ - 1, 5), roll=4 * math.sin(f * .13))
    elif f < PL_: v = (f - PJ) / (PL_ - PJ); p = V((w0.x, w0.y, float(S.h(w0.x, w0.y, f)))).lerp(TP, v); p.z += 4 * .55 * v * (1 - v); D.put(p, lerp(58, 14, v), K, None, pitch=-360 * ss(v), sq=1 + .12 * bump(f, PJ + 3, 4)); SP.go(f, PJ, (w0.x, w0.y, 0), .5, 18, v=.085, vz=.14, rk=.6)
    else: D.put(TP + V((shv, 0, 0)), 14 + 26 * ss((f - 1019) / 6) - 20 * ss((f - 1036) / 6), K, None, roll=-10 * bump(f, 1033, 5), sq=1 - .20 * bump(f, PL_ + 1, 3) - .16 * bump(f, 1032, 3)); SP.go(f, PJ, (w0.x, w0.y, 0), .5, 18, v=.085, vz=.14, rk=.6)
    D.act(lid=.42 if f < PJ else lerp(.10, .42, ss((f - 1018) / 4)), look=(.5 * ss((f - 1018) / 6) * (1 - ss((f - 1036) / 5)), .5 * ss((f - 1018) / 6) * (1 - ss((f - 1036) / 5))), beak=.8 * max(bump(f, 992, 6), bump(f, 1033, 5), bump(f, PJ + 4, 5)), wing=.12 + .9 * bump(f, PJ + 5, 7) + .25 * abs(math.sin(f * .8)) * bump(f, 994, 10), nod=-12 * ss((f - 1018) / 6) * (1 - ss((f - 1036) / 6)), tilt=6 * math.sin(f * .12), yaw=14 * ss((f - 1018) / 6) * (1 - ss((f - 1036) / 6)))
    RG.location = (x, y, float(S.h(x, y, f)) + .01); RG.rotation_quaternion = Euler((0, 0, D2(50))).to_quaternion(); show(RG, K if f < PJ else 0)
    # ---- the bear looks, does not understand, pokes it
    br = .012 * math.sin(f * .14); BB.scale = (1 + br, 1 + br, 1 - br); lk = ss((f - 1000) / 8); pz = ss((f - 1019) / 5); pk = ss((f - 1025) / 5) * (1 - ss((f - 1035) / 6)); sb = bump(f, 1033, 4)
    BR.rotation_euler = (0, 0, D2(-8 - 8 * lk)); BH.rotation_euler = (.10 + .20 * lk + .06 * math.sin(f * .08), D2(16) * pz - D2(24) * ss((f - 1037) / 6), D2(-20) * lk + D2(6) * math.sin(f * .07) * (1 - lk)); BB.rotation_euler = (.10 * pk, .0, 0)
    [e.set(lerp(.25, .06, max(lk * .6, sb)) if bump(f, 1010, 3) < .3 and bump(f, 978, 3) < .3 else .95, (-.55 * lk + .25 * math.sin(f * .06) * (1 - lk), -.40 * lk)) for e in EY]
    for e, s in BW: e.location.z = .270 + .05 * pz * (s < 0) - .01 * pz * (s > 0) + .03 * sb; e.rotation_euler = (0, -.10 * s + .30 * pz * (1 if s > 0 else .6), s * .22)
    MO.scale = (1, 1, .35 + .9 * max(sb, .6 * bump(f, 1018, 6)))
    for e, s in AR: e.rotation_euler = (-.55 - .10 * math.sin(f * .07), -.12 * s, 0) if s > 0 else (lerp(-.55, -.95, pk) + .10 * bump(f, 1032, 2.5), lerp(.12, .72, pk), 0)
    cams(f, [(950, 0, 975, (-.1, -4.9, 1.9), (-.1, 3.0, 5.8), 44, (-.15, -4.9, 1.8), (-.15, 3.0, 4.9), 44, .8, 8, V((-.6, 0, .6)), .0), (965, 30, 1016, (-.04, -5.85, 1.62), (-.03, 0, .92), 44, (-.02, -5.35, 1.50), (.0, .2, .94), 43, -.8, 7, V((-.5, -.3, .8)), .0), (1008, 22, 1050, (.04, -4.85, 1.30), (.07, .2, 1.02), 42, (.08, -4.25, 1.22), (.15, .2, 1.03), 41, .8, 7, V((0, 0, .9)), .0)]); S.set(f)
if __name__ == "__main__": finish(anim)
