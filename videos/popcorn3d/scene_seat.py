# "Why do we eat popcorn at the movies?" (frames 0-61): a full cinema, one happy viewer, popcorn everywhere.
import os; os.environ["BLIGHT"] = "interior"
from pc import *; from pc import _em, _hull, _cyl
F0, F1 = 0, 65            # and 1208-1247 "Pass the popcorn.", which runs back into frame 0
PL1, UP1, BITE1 = -7, 9, 21            # hand dives in / comes up / bite ("popcorn" 21-34)
PL2, UP2, BITE2 = 36, 42, 53           # second handful ("movies" 44-53)
# ---------------- set
CARPET = T.toon("pc_carp", "#7a2f5c", shadow=SH); WALLP = T.toon("pc_wall", "#ffffff", tex=P.planks("pc_wallp", "#2a93a8", "#1f7488", 7, knots=False, nails=False, grain=.2, size=512), shadow=SH); DADO = T.toon("pc_dado", "#8a3a2c", shadow=SH)
YB = 3.5
T.box("floor", (8, 4, .1), (0, -1.45, -.05), CARPET)
for i, y in enumerate((1.25, 2.15)): T.box(f"step{i}", (8, .92 if i == 0 else 1.6, .24 * (i + 1)), (0, y - .02 + .32 * i, .12 * (i + 1)), CARPET); T.box(f"stepn{i}", (8, .05, .05), (0, y - .49 - .02 * i, .24 * (i + 1) - .02), GOLDW)
w = T.box("bwall", (8, .15, 5), (0, YB + .08, 2.5), WALLP); T.uv_box(w, 1.4); T.box("dado", (8, .06, .10), (0, YB - .02, 1.62), GOLDW); T.box("dado2", (8, .04, 1.6), (0, YB, .80), DADO); T.box("corn", (8, .16, .16), (0, YB - .05, 3.55), GOLDW)
drape("dl", -2.1, -1.02, YB - .16, .3, 3.5, 5); drape("dr", 1.02, 2.1, YB - .16, .3, 3.5, 5); valance("va", -2.1, 2.1, YB - .28, 3.62, .52, 7)
box("booth", .86, .10, .52, (0, YB - .04, 2.72), GOLDW, .03, c=W); box("boothi", .72, .12, .38, (0, YB - .05, 2.72), T.toon("pc_dark", "#2c2440"), .02, c=W); lens = _cyl("lens", .11, .06, (.0, YB - .13, 2.72), T.flat("pc_lamp", "#fff7cf", 1.6), (math.pi / 2, 0, 0), c="noline"); _hull(lens, .012, taper=0)
for s in (-1, 1): sconce(f"sc{s}", s * .76, YB, 2.05)
bm = bmesh.new(); a_ = [bm.verts.new((.09 * math.cos(math.tau * i / 28), YB - .18, 2.72 + .09 * math.sin(math.tau * i / 28))) for i in range(28)]; b_ = [bm.verts.new((-.55 + 1.05 * math.cos(math.tau * i / 28), -3.4, 3.0 + .75 * math.sin(math.tau * i / 28))) for i in range(28)]
for i in range(28): bm.faces.new((a_[i], a_[(i + 1) % 28], b_[(i + 1) % 28], b_[i]))
beam = T.mesh_obj("beam", bm, T.flat("pc_beam", "#fff3c4", 1.0, .10), "noline"); beam.visible_shadow = False
R1, R2 = 1.18, 2.10; X1, X2 = (-.60, 0, .60, 1.2, -1.2), (-.92, -.31, .30, .91)
seat("s0", 0, 0, 0, .62)
for s in (-1, 1): seat(f"s0{s}", s * .64, 0, 0, .62)
for i, x in enumerate(X1): seat(f"s1{i}", x, R1, .24)
for i, x in enumerate(X2): seat(f"s2{i}", x, R2, .48)
finish_uv()
# ---------------- cast
SZ = -.18; k_ = Act(Char("kd", shirt="#ffc531", hair="#5a3a26"), 3)
PPL = [Act(Char("pa", shirt="#3f8fe0", hair="#d9843a"), 11), Act(Char("pb", shirt="#4fb05a", hair="#3a2a30"), 23), Act(Char("pc", shirt="#ff9a2e", hair="#6a3a2a"), 5), Act(Char("pd", shirt="#b45ac0", hair="#e2b84a"), 31), Act(Char("pe", shirt="#2fb0a0", hair="#8a4a2a"), 17), Act(Char("pf", shirt="#e2466a", hair="#2b2430"), 41)]
SPOT = [(X1[0], R1, .24), (X1[2], R1, .24)] + [(x, R2, .48) for x in X2]
LEGS = ((.09, -.27, .195), (-.09, -.27, .195)); LEGK = ((.165, -.27, .195), (-.165, -.27, .195))
BK = _em("bk"); bo = bucket("bkt", .125, .175, .33); bo.parent = BK; mo = mound("bkm", .165, .085, .034, 3); mo.parent = BK; mo.location = (0, 0, .315)
KB = .86; BK.scale = (KB,) * 3; BP = V((.0, -.295, .325))
FIST = kernels("fist", [((-.022, 0, .02), .024, 1), ((.026, -.01, .026), .025, 2), ((.0, -.02, .052), .025, 3)], .005); FIST2 = _em("f2")
FLY = [kernels(f"fl{i}", [((0, 0, 0), .026, 60 + i)], .005) for i in range(16)]
Q = qmark(); Q.data.materials[0] = soft("qm2", "#ffd021", shade=(.96, .66, .40), lo=0., hi=.9); _hull(Q, .020, taper=0.); Q.visible_shadow = False
def W3(a, p): return V((a.x, a.y, a.z)) + Matrix.Rotation(a.yaw, 3, "Z") @ V(p)
def key(f, *ks):
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = ss((f - a[0]) / max(1, b[0] - a[0])); r = V(a[1]).lerp(V(b[1]), u); r.y -= .07 * math.sin(math.pi * u) * ((V(a[1]) - V(b[1])).length > .1); return r
    return V(ks[-1][1])
def bump(f, c, w): return ss(1 - abs(f - c) / w)
ARM = [T.mesh_obj(f"xa{i}", T.bm_cyl(1, 1, 12), INKT, "noline") for i in range(4)]; HND = [T.ell(f"xh{i}", (.030,) * 3, (0, 0, 0), INKT, c="noline", seg=14, rings=10) for i in range(2)]; GRB = [kernels(f"gr{i}", [((-.026, 0, .02), .026, 11 + i), ((.028, -.01, .024), .026, 12 + i), ((.0, -.02, .056), .026, 13 + i)], .005) for i in range(2)]
def guests_hands(g):
    """two hands from the next seats help themselves"""
    for i, (s, t0) in enumerate(((-1, -37), (1, -30))):   # "Pass" 1214 = -34, "popcorn" 1225 = -23
        a, b, c, d = t0, t0 + 9, t0 + 13, t0 + 23; on = a < g < d; far = BP + V((s * 1.05, -.02, .46)); dip = BP + V((s * .06, -.05, .335)); up_ = BP + V((s * .16, -.07, .50)); h = key(g, (a, far), (b - 2, up_), (b, dip), (c, dip), (c + 3, up_), (d, far)); el = (h + far) / 2 + V((s * .10, .02, -.10)); src = far + V((s * .35, .05, -.10))
        for o, (p, q) in zip(ARM[i * 2:i * 2 + 2], ((src, el), (el, h))): T.stick(o, p, q, .0135 if on else 0)
        HND[i].location = h; HND[i].scale = (1,) * 3 if on else (0,) * 3; GRB[i].location = h + V((0, -.012, .012)); GRB[i].scale = (1.1,) * 3 if b <= g < d else (0,) * 3
def anim(f):
    end = f > 1000; f = f - 1248 if end else f
    # the hero
    k_.at(0, 0, 6, SZ); chew = BITE1 + 2 <= f < UP2 + 4 or f >= BITE2 + 2; near = max(ss((f - UP1) / 9) * (1 - ss((f - BITE1 - 3) / 8)), ss((f - UP2) / 9) * (1 - ss((f - BITE2 - 4) / 8)))
    ex = "happy" if chew or f < -34 else "pt_huh" if f < -21 else "happy" if f < -9 else "bs_want"; guests_hands(f)
    kw = dict(expr=ex, nb=True, legs=LEGK, head_nod=.10 * near + .05 * chew * math.sin(f * .8), head_tilt=.07 * math.sin(f * .13) + .05 * near, head_yaw=-.05, lean=.03 + .04 * near, squash=1 + .012 * math.sin(f * .8) * chew)
    sh = .006 * math.sin(f * .5); BK.location = BP + V((0, 0, sh + .012 * bump(f, PL2 + 1, 4))); BK.rotation_euler = (.10, .03 * math.sin(f * .21), .1)
    side = BP + V((.150, -.075, .15 + sh)); inn = BP + V((-.075, -.05, .35)); top = BP + V((-.13, -.05, .44))
    k_.pose(f, armL=side, armR=inn, **kw); m = k_.ch.head.matrix_world @ V((-.045, -RY - .035, -.105))
    h = key(f, (PL1, inn), (UP1, inn), (BITE1, m), (BITE1 + 4, m), (BITE1 + 8, m + V((-.03, -.10, -.09))), (PL2 - 5, top + V((.02, -.06, .06))), (PL2, inn), (UP2, inn), (BITE2, m), (BITE2 + 5, m), (BITE2 + 9, m + V((-.03, -.10, -.09))), (F1 + 4, top))
    k_.pose(f, armL=side, armR=h, **kw); hw = k_.ch.hand_world("R"); hold_ = UP1 - 3 <= f < BITE1 + 2 or UP2 - 3 <= f < BITE2 + 2
    FIST.location = hw + V((.008, -.012, .006)); FIST.scale = (1,) * 3 if hold_ else (0,) * 3
    # popcorn thrown up by the diving hand, falls back into the bucket
    for i, o in enumerate(FLY):
        r = random.Random(i); a = D2((i * 37) % 70 - 35) + math.pi * (i % 2); o.scale = (0,) * 3
        for t0 in (PL1, PL2):
            t = f - t0 - .25 * (i % 4); vz = .046 + .034 * r.random(); g = .0058; z = .02 + vz * t - g * t * t / 2
            if t > 0 and z > 0:
                d = t / (2 * vz / g); q = .05 + (.12 + .30 * r.random()) * math.sin(math.pi * min(1, d)) * (.5 + .5 * r.random()); o.location = BP + V((q * math.cos(a), q * math.sin(a) * .5 - .03, .30 + z)); o.scale = (1,) * 3; o.rotation_euler = (t * .3 + i, t * .25, i)
    # the others
    for i, (a, (x, y, z)) in enumerate(zip(PPL, SPOT)):
        lk = i in (0, 1); lean = (.10 + .06 * ss((f - 14) / 14)) if lk else 0; a.at(x, y, (16, -16, 8, 3, -3, -8)[i], z + SZ)
        a.pose(f, ("bs_drool", "bs_want", "smile", "happy", "grin", "smile")[i], legs=LEGS, armL=W3(a, (.15, -.27, .60)), armR=W3(a, (-.15, -.27, .60)), look=(1, -1, 0, 0, 0, 0)[i], lean=lean, head_tilt=.05 * math.sin(f * .11 + i * 2) + (.12 if i == 0 else -.12 if i == 1 else 0), head_nod=.04 * math.sin(f * .17 + i) + .08 * lk)
    e = 1 + .12 * math.exp(-max(f, 0) / 5) * math.cos(f * .75) + .08 * bump(f, 22, 6) + .06 * bump(f, 46, 6)
    Q.location = (.02 + .012 * math.sin(f * .11), -.05, 1.30 + .012 * math.sin(f * .17)); qk = 1 if f >= 0 else ss((f + 6) / 6); Q.scale = (1.02 * (2 - e) ** .5 * qk, qk, 1.02 * e * qk); Q.rotation_euler = (D2(-4), .10 * math.sin(f * .16 + .6), D2(8))
    fk = lambda: head(k_) + V((0, -.2, 0))
    cams(f, [(-41, 0, 0, (.10, -2.75, 1.26), (.0, 0, .99), 46, (.58, -2.36, 1.20), (.0, 0, .985), 46, -1.5, 3.6, fk, 0)] * (f < 0) + [(F0, 0, F1, (.58, -2.36, 1.20), (.0, 0, .985), 46, (.12, -2.12, 1.12), (0, 0, .975), 46, -1.5, 3.6, fk, .15)])
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim)
