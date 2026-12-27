# 865-964: "Some toys floated in giant circles for years." Seen from above, rings of toys go round and round on a big painted swirl; one duck gets dizzy and then very old. Night falls at the end and hands over to the Arctic sky.
import os, sys; os.environ["BLIGHT"] = "sea"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx
DAY = ("#1668e0", "#48aaf6", "#d2f2ff", "#1f9fd8"); NGT = ("#101c58", "#24409c", "#5a86d8", "#1c3f88")
WM, _ = watermat("w", ("#1490e0",) * 3, ("#1c3f98",) * 3, z=(-1., 1.), hz=(26., 120.), haze=("#a6e0fa", "#5a86d8"), fade=(.1, .2), glint=0.)
bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=96, radius=300.); T.mesh_obj("water", bm, WM, "noline", smooth=False)
SW = _em("swirl"); BL = [T.flat("gy_b0", "#3fb2f0"), T.flat("gy_b1", "#6fd0fa"), FOAMM]
def arc(n, r0, r1, a0, a1, w, z, mat, m=60, tw=.18):
    """spiral stroke with pointed ends, lying on the water"""
    bm = bmesh.new(); R = []
    for i in range(m + 1): u = i / m; r = lerp(r0, r1, u); a = lerp(a0, a1, u); h = w * (math.sin(math.pi * min(1, max(0.004, u))) ** tw if tw < .9 else math.sin(math.pi * max(.004, min(.996, u)))) / 2; R.append([bm.verts.new(((r + s * h) * math.cos(a), (r + s * h) * math.sin(a), z)) for s in (-1, 1)])
    [bm.faces.new((p[0], p[1], q[1], q[0])) for p, q in zip(R, R[1:])]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if sum(q.normal.z for q in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    o = T.mesh_obj(n, bm, mat, "noline", smooth=False); o.parent = SW; o.visible_shadow = False; return o
for i in range(5): a = TAU * i / 5; arc(f"ba{i}", .5, 24., a, a - 4.6, 2.3, .012, BL[0], 110, 1.); arc(f"bb{i}", 1.2, 20., a - .35, a - 4.4, .85, .024, BL[1], 100, 1.)
r = random.Random(9)
for i in range(74): q = 1.0 + 15 * (i / 74) ** .75; a = i * 2.39996; l = r.uniform(.8, 1.5) / max(1.2, q); arc(f"fo{i}", q, q + .10 * l * q * .5, a, a - l, r.uniform(.15, .24), .040, BL[2], 14, 1.)
# ---------------- the rings of toys, all turn the same way
M = flockmesh(("duck", "beaver", "frog", "turtle"), .024, .5); LO = {k: lod(m, .35, k + "l") for k, m in M.items()}; RM = ringm("rm", .47, .07, 5, 1.12); RM.hide_render = True; FL = []; RAD = (1.9, 3.3, 4.8, 6.3, 7.9, 9.6, 11.4); OM = lambda r: .026 / (r / 4.8) ** .55; HI = 2; K_ = .82
for j, R in enumerate(RAD):
    n = round(TAU * R / (1.30 if j < 5 else 1.5))
    for i in range(n):
        a = TAU * i / n + r.uniform(-.05, .05)
        if j == HI and min(i, n - i) < 2: continue
        if j in (3, 4) and any(abs((a + OM(R) * g - (-math.pi / 2 + OM(RAD[HI]) * (g - 918)) + math.pi) % TAU - math.pi) < (.36 if j == 3 else .30) for g in range(914, 960, 4)): continue
        k = r.choices(("duck", "beaver", "frog", "turtle"), (66, 12, 11, 11))[0]; FL.append((inst(f"fl{j}_{i}", (M if j < 5 else LO)[k]), inst(f"fr{j}_{i}", RM.data), R + r.uniform(-.14, .14), a, OM(R), r.uniform(0, 6)))
D = Toy("duck", "du", .015); RG = ringm("rg", .47, .06, 2, 1.12); ST = stars(6, "st", "#ffe04a"); WB = soft("beard", "#ffffff", shade=(.78, .78, .95), lo=-.1, hi=1.)
BD = _em("bd"); BD.parent = D.h; BD.location = (0, -.225, -.125); I(balls("bdb", [((0, .0, -.13), (.17, .085, .15)), ((-.10, .02, -.06), (.10, .075, .10)), ((.10, .02, -.06), (.10, .075, .10)), ((0, -.01, -.27), (.105, .065, .13)), ((.02, -.01, -.39), (.055, .045, .09))], WB, 22, 14), .013, BD, False)
EB = [_em(f"eb{s}") for s in (-1, 1)]
for e, s in zip(EB, (-1, 1)): e.parent = D.h; e.location = (s * .13, -.275, .225); o = shape(f"ebb{s}", WB, lambda x, y, z: (x * .085, y * .035, z * .028 + .02 * (1 - x * x)), 20, 12); o.rotation_euler = (0, s * .25, 0); I(o, .011, e, False)
D.all = [D.root, *D.root.children_recursive]
AUE, AUR = aurora(); finish_uv(); tinted(()); KICKS += [(935, .6)]
R0 = RAD[HI]; A0 = -math.pi / 2 - OM(R0) * 918
def anim(f):
    ng = ss((f - 949) / 13); STK.default_value = ng; sky2(DAY, NGT, ng); yr = .5 - .5 * math.cos(TAU * max(0, min(1, (f - 926) / 22)))
    a = mixc("#ffffff", "#8f92e8", max(.75 * yr, ng)); AMB.default_value = (*a[:3], 1); light((.50, .74, -.62), 1.); SW.rotation_euler = (0, 0, .020 * f); [show(o, 0) for o in ST]
    for o, rg, R, a, w, p in FL: b = a + w * f; o.location = (R * math.cos(b), R * math.sin(b), .03 * math.sin(f * .11 + p)); o.rotation_quaternion = Euler((D2(3) * math.sin(f * .13 + p), D2(5) * math.sin(f * .10 + p), b + math.pi + .15 * math.sin(f * .05 + p))).to_quaternion(); o.scale = (K_,) * 3; rg.location = (o.location.x, o.location.y, .05); rg.rotation_quaternion = Euler((0, 0, b + math.pi)).to_quaternion(); rg.scale = (K_, K_, K_ * .8)
    b = A0 + OM(R0) * f; c = V((R0 * math.cos(b), R0 * math.sin(b), 0)); out = V((math.cos(b), math.sin(b), 0)); tan = V((-math.sin(b), math.cos(b), 0))
    sp = 360 * 3.0 * (1 - ss((f - 890) / 40)) if f > 890 else 1080.; dz = ss((f - 902) / 14); old = ss((f - 931) / 5); yaw = math.degrees(b) + 90 + 90 * (1 - ss((f - 884) / 20)) - sp + 10 * math.sin(f * .16) * dz
    D.put(c + V((0, 0, .03 * math.sin(f * .12))), yaw, 1.0, None, roll=11 * math.sin(f * .24) * dz, pitch=5 * math.cos(f * .24) * dz); D.act(lid=lerp(lerp(.42, .10, dz), .42, old), look=(.62 * math.cos(f * .55) * dz * (1 - old), .62 * math.sin(f * .55) * dz * (1 - old)), tilt=12 * math.sin(f * .24 + 1) * dz, yaw=9 * math.sin(f * .17) * dz, beak=.55 * bump(f, 916, 9) + .5 * bump(f, 945, 7), wing=.25 + .2 * math.sin(f * .3)); [setattr(e.l, "scale", (1 + .13 * ss(old / .25),) * 3) for e in D.eyes]  # sleepy lids clear the pupils
    u = max(0, (f - 930) / 9); q = 1e-4 if u <= 0 else (1 - math.exp(-5 * u) * math.cos(7 * u)) if u < 3 else 1; BD.scale = (q, q, q * (1 + .06 * math.sin(f * .3))); [setattr(e, "scale", (q,) * 3) for e in EB]
    RG.location = c + V((0, 0, .05)); RG.rotation_quaternion = Euler((0, 0, D2(yaw))).to_quaternion(); show(RG, 1.)
    sw = dz * (1 - ss((f - 926) / 6)); hd = c + V((0, 0, 1.36))
    for i, o in enumerate(ST): q = TAU * i / 6 + f * .20; o.location = hd + V((.40 * math.cos(q), .40 * math.sin(q), .05 * math.sin(q * 2))); show(o, .075 * sw) if i < 5 else None
    # ---- camera: straight down first, then down to the dizzy one and round with it
    hi = lambda q: (V((0, -.6, 9.0)).lerp(V((0, -9.6, 12.5)), q), V((0, .2, 0)).lerp(V((0, -.9, 0)), q)); p0, l0 = hi(ss((f - 862) / 40)); s = ss((f - 893) / 32); u = ss((f - 953) / 11); p1 = c + out * (2.95 - .25 * ss((f - 915) / 40)) + tan * .30 + V((0, 0, 1.62)); l1 = c + V((0, 0, .66)) - out * .3; l1 = l1 + V((0, 0, 3.4)) * u - out * 1.2 * u
    AUR(f)
    if f >= 953: cams(965, [AR0]); C0 = cam.matrix_world.inverted()      # the Arctic sky, held where the next scene has it
    P_, L_ = p0.lerp(p1, s), l0.lerp(l1, s); cams(f, [(860, 0, 970, P_, L_, lerp(46, 43, s), P_, L_, lerp(46, 43, s), 1.0 * s, 8, c + V((0, 0, .6)), .0)])
    if f >= 953: AUE.matrix_world = cam.matrix_world @ C0
if __name__ == "__main__": finish(anim)
