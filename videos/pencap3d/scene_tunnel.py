# The wrong pipe, a cartoon tunnel with small puffs of air as passengers. 415-473 "And the cap goes down the wrong pipe."   545-642 "If the cap gets stuck, some air can still squeeze through."
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl
CAPF, GOES, B2, PLUG = 423, 430, 439, 457; IFC, STUCK, SOME, AIRW, STILL, SQ, THRU = 548, 566, 587, 591, 605, 613, 625
def flesh(name, a, b, c, n=26, seed=3):
    """soft painted wall: big round cells in close tones"""
    def fn(d, S):
        r = random.Random(seed); d.rectangle((0, 0, *S), fill=a); k = S[0] / n
        for j in range(-1, int(S[1] / k) + 2):
            for i in range(-1, n + 1): x, y = (i + .5 * (j % 2) + r.uniform(-.12, .12)) * k, (j + r.uniform(-.12, .12)) * k; q = k * r.uniform(.30, .43); d.ellipse((x - q, y - q, x + q, y + q), fill=b); d.ellipse((x - q * .55, y - q * .62, x - q * .02, y - q * .12), fill=c)
    return tex("pk_" + name, (1024, 1024), fn)
PINK = sf("tpink", "#ff7f9c", gloss=.3); CORAL = sf("tcoral", "#ff5d74", gloss=.3); DEEP = sf("tdeep", "#c23a72", gloss=.15); TONG = sf("ttong", "#ff8f8f", gloss=.35); WALLF = T.toon("tn_wall", "#ffffff", tex=flesh("tn_wall", "#e2527e", "#ee6a8f", "#f98aa6", 9)); CUT = sf("tcut", "#ffc4b8"); DARK = T.flat("tdark", "#3a0f2e")
# ================================================================ part A: the fork
GX, GY, GZ, GR = .45, 1.90, .53, .40
for i in range(13): y = GY - .1 - i * .40; r = torus(f"rb{i}", 1.26, .27, (0, y, 1.10), (math.pi / 2, 0, 0), (PINK, CORAL)[i % 2], c="noline", seg=72, rs=18); r.scale = (1, 1, 1); r.scale = (1.0, 1.32, 1.0); _hull(r, .010, taper=.1)
box("bw2", 4, .05, 4, (0, GY + .025, 1.3), WALLF, 0, c=W)
bm = T.bm_sphere(1, 40, 24)
for v in bm.verts: v.co = V((v.co.x * .98, v.co.y * 4.0 - .7, v.co.z * .16 - .10 - .035 * math.exp(-(v.co.x / .16) ** 2) * (v.co.z > 0)))
o = T.mesh_obj("tong", bm, TONG, "noline"); _hull(o, .012, taper=.2); box("flA", 4, 9, .05, (0, -2, -.16), DEEP, 0, c=W)
for s, n, bg in ((-1, "FOOD", "#ff7a1f"), (1, "AIR", "#3fa0ff")):
    q = _cyl(f"hl{s}", GR, .02, (s * GX, GY - .012, GZ), DARK, (math.pi / 2, 0, 0)); q.visible_shadow = False; q = torus(f"hr{s}", GR + .035, .062, (s * GX, GY - .02, GZ), (math.pi / 2, 0, 0), CUT, c="noline", seg=56, rs=16); _hull(q, .011, taper=0)
    e = sign("sg" + n, n, .60, .25, bg, "#ffffff", WHT, .66, .06); e.location = (s * GX, GY - .12, 1.26); [A(e, rod(f"sr{s}{k}", V((k * .2, .02, .14)), V((k * .2, .02, .95)), .010, INKT, c="noline"), 0) for k in (-1, 1)]
UV_ = _em("uvu"); UV_.location = (0, .55, 2.42); A(UV_, lathe("uvb", [(0, -.52), (.075, -.50), (.115, -.42), (.105, -.32), (.055, -.16), (.075, 0), (.20, .10)], CORAL, "noline", 32, smooth=True), .010)
CPA = cap("ca", .375, .82, False, None, .011); AP = [Tiny(f"a{i}", "air") for i in range(4)]; SU = [suitcase(f"su{i}", c) for i, c in enumerate(("#c9653a", "#7a45d8"))]; HATS = []
def bowler(par, col): m = soft("bw" + col[1:], col, shade=(.5, .5, .7), lo=0., hi=1.3, gloss=.4); o = lathe("bow" + par.name, [(0, .0), (.150, 0), (.155, .012), (.098, .022), (.095, .075), (.060, .115), (0, .125)], m, "noline", 32); o.parent = par; o.location = (0, -.01, .285); _hull(o, .008, taper=0); return o
bowler(AP[0].b, "#3b3f7a"); bowler(AP[2].b, "#e2433a")
DN = _em("dn"); A(DN, torus("dnb", .13, .070, (0, 0, 0), (0, 0, 0), sf("dough", "#e39a4a"), c="noline", seg=40, rs=16), .010); q = torus("dni", .13, .062, (0, 0, .020), (0, 0, 0), sf("icing", "#ff7fc0", gloss=.5), c="noline", seg=40, rs=16); q.parent = DN; q = torus("dni2", .13, .062, (0, 0, -.020), (0, 0, 0), sf("icing", "#ff7fc0", gloss=.5), c="noline", seg=40, rs=16); q.parent = DN
rr = random.Random(2)
for i in range(22): a, s = i * .97, (-1) ** i; q = T.ell(f"spk{i}", (.016, .006, .006), ((.13 + rr.uniform(-.03, .03)) * math.cos(a), (.13 + rr.uniform(-.03, .03)) * math.sin(a), s * .078), sf("sp" + "abcd"[i % 4], ("#ffd21f", "#3fa0ff", "#ffffff", "#22c36a")[i % 4]), c="noline", seg=8, rings=6); q.rotation_euler = (0, 0, a * 2); q.parent = DN
BR = _em("br"); A(BR, T.ell("brs", (.105, .105, .10), (0, 0, 0), sf("appl", "#e8413a", gloss=.5), c="noline", seg=28, rings=18), .010); A(BR, rod("brt", V((0, 0, .08)), V((.02, 0, .15)), .010, WOODP, c="noline"), .003); A(BR, T.ell("brl", (.045, .012, .022), (.055, 0, .135), sf("leaf", "#3aa84a"), c="noline", seg=14, rings=8), .005)
PF = puffs(10); LN = []
# ================================================================ part B: the pipe cut open, the cap stuck in it, the lungs below
O = V((30, 0, 0)); RP = .50; HC_ = .98; RC = .475
bm = bmesh.new(); prof = [(RP, 3.2), (RP, .55), (RP * 1.0, 0), (RP, -.62), (RP + .10, -.80), (RP + .26, -.80), (RP + .16, -.62), (RP + .16, 3.2)]; seg = 72; rows = [[bm.verts.new((r * math.cos(math.tau * i / seg), r * math.sin(math.tau * i / seg), z)) for r, z in prof] for i in range(seg)]
for i in range(seg):
    for j in range(len(prof)): a, b = rows[i], rows[(i + 1) % seg]; k = (j + 1) % len(prof); q = bm.faces.new((a[j], b[j], b[k], a[k])); q.material_index = 0 if j < 4 else 2
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, .02, 0), plane_no=(0, -1, 0), clear_outer=True); r = bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary]); [setattr(q, "material_index", 1) for q in r["faces"]]
PIPE = T.mesh_obj("pipe", bm, [CORAL, CUT, PINK], "noline"); sharp(PIPE); PIPE.location = O; _hull(PIPE, .012, taper=0)
for i, z in enumerate((2.75, 2.3, 1.85, 1.40, -.30)):      # soft rings on the inner wall
    bm = bmesh.new(); m = 40; n = 10; R_ = [[bm.verts.new(((RP + .012 + .040 * math.cos(math.tau * k / n)) * math.cos(math.pi * u / m), (RP + .012 + .040 * math.cos(math.tau * k / n)) * math.sin(math.pi * u / m) + .02, z + .06 * math.sin(math.tau * k / n))) for k in range(n)] for u in range(m + 1)]
    [bm.faces.new((R_[u][k], R_[u + 1][k], R_[u + 1][(k + 1) % n], R_[u][(k + 1) % n])) for u in range(m) for k in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(f"rr{i}", bm, DEEP, "noline"); o.location = O
box("bgB", 9, .05, 20, O + V((0, 1.9, -3)), WALLF, 0, c=W); box("bgF", 9, 12, .05, O + V((0, -2, -7)), DEEP, 0, c=W)
for i, (x, z, r) in enumerate(((-1.05, 1.5, .34), (1.10, .75, .30), (-1.15, .15, .28), (1.2, 2.1, .36), (-1.0, 2.7, .3), (1.25, -.35, .26))): q = T.ell(f"blob{i}", (r, .16, r * .92), O + V((x, 1.2, z)), (DEEP, CORAL)[i % 2], c="noline", seg=36, rings=20); _hull(q, .012, taper=.2)
CPB = cap("cb", RC, HC_, True, sf("capb2", "#2468e8", gloss=.12), .011, clip=False); CPB.location = O; LU = [Tiny(f"lu{i}", "air", "#ff9db4", legs=False) for i in range(2)]; BP = [Tiny(f"b{i}", "air") for i in range(3)]; bowler(BP[0].b, "#3b3f7a"); bowler(BP[2].b, "#e2433a"); ST = [star(f"st{i}", "#ffe04a") for i in range(6)]; [_hull(o, .10, taper=0.) for o in ST]
IRIS = T.mesh_obj("iris", T.bm_sphere(1, 40, 20), DARK, "noline"); IRIS.visible_shadow = False
LP = bpy.data.lights.new("pl", "POINT"); LP.energy = 60; LP.shadow_soft_size = .4; LO = bpy.data.objects.new("pl", LP); sc.collection.objects.link(LO); LO.location = (0, -.6, 1.9)
finish_uv()
def arc(p, q, h, u): return V(p).lerp(V(q), u) + V((0, 0, 4 * h * u * (1 - u)))
def anim(f):
    w = math.sin(f * .33)
    for o in (IRIS, DN, BR, *PF, *ST, *SU): show(o, 0)
    for t in AP + BP + LU: t.hide()
    if f < 500:
        # ---- traffic: food to the left, air to the right
        u = (f - 407) / 27; y = lerp(-1.35, GY + .35, u); DN.location = (-GX + .05 * (1 - u), y, .205 + .06 * abs(math.sin(u * 9))); show(DN, 1 if u < 1 else 0); DN.rotation_euler = (Matrix.Rotation(-y / .2, 3, "X") @ Matrix.Rotation(math.pi / 2, 3, "Y")).to_euler()
        u = (f - 424) / 21; y = lerp(-1.6, GY + .35, u); BR.location = (-GX - .12 * (1 - u), y, .11 + .05 * abs(math.sin(u * 11))); BR.rotation_euler = (-(y / .11), 0, .3); show(BR, 1 if 0 < u < 1 else 0)
        # ---- the cap: drops in over our heads, two bounces, plug
        P0, P1, P2, P3 = V((-.10, -1.75, 3.0)), V((-.05, -.10, .46)), V((.02, .95, .44)), V((GX, GY - .30, GZ))
        if f < GOES: p = P0.lerp(P1, max(0, (f - 416) / (GOES - 416))); p.z = lerp(3.0, .46, max(0, (f - 416) / (GOES - 416)) ** 1.8)
        elif f < B2: p = arc(P1, P2, .50, (f - GOES) / (B2 - GOES))
        elif f < PLUG: u = (f - B2) / (PLUG - B2); p = arc(P2, P3 + V((0, -.12 * (1 - u), 0)), .62, u)
        else: p = P3 + V((0, .10 * math.exp(-(f - PLUG) / 3) * math.cos((f - PLUG) * 1.1) - .10 * (f > PLUG) * 0, 0))
        an = (PLUG - f) * .235 if f < PLUG else 0; d = V((0, -math.cos(an), math.sin(an))); side = .5 * math.sin(max(0, PLUG - f) * .16); d = (Matrix.Rotation(side, 3, "Z") @ d).normalized(); up = V((0, math.sin(an), math.cos(an))); aim(CPA, p - d * .41, d, up); sq = bump(f, GOES + 1, 4) + bump(f, B2 + 1, 4) + .8 * bump(f, PLUG + 1, 4); CPA.scale = (1 + .07 * sq, 1 + .07 * sq, 1 - .09 * sq)
        for t0, c, r in ((GOES, (P1.x, P1.y, .05), .30), (B2, (P2.x, P2.y, .05), .28), (PLUG, (GX, GY - .10, GZ), .50)):
            if t0 <= f < t0 + 14: pose_puffs(PF, c, r, (f - t0) / 14, .05)
        # ---- passengers: 0 walks into AIR, 1 conductor, 2 and 3 wait with their bags
        hop = lambda t0, h=.16, n=8: h * math.sin(math.pi * max(0, min(1, (f - t0) / n)))
        u = ss((f - 410) / 24); y = lerp(.75, GY + .35, u)
        if u < 1: AP[0].pose(f, V((GX, y, .03)), "smile", yaw=180 - 18 * math.sin(f * .3), k=.92, step=y / .3, aL=(.30, -.04, .10), aR=(-.30, -.04, .10)); SU[0].location = V((GX - .30, y, .28)); show(SU[0], .9)
        look_ = CAPF - 1 <= f < PLUG; post = f >= PLUG
        sw = .10 * math.sin(f * .5); ex1 = "happy" if f < CAPF else "tn_awe" if f < GOES else "pt_scream" if f < PLUG + 8 else "pt_huh"
        AP[1].pose(f, V((lerp(.0, -.30, ss((f - B2 - 6) / 9)), 1.52, .03 + hop(GOES, .12) + hop(B2, .14) + hop(PLUG, .16))), ex1, yaw=lerp(14, 58, ss((f - PLUG - 6) / 8)), k=.88, sq=1 - .10 * bump(f, PLUG + 9, 5), aL=(.34, -.10, .30 + sw) if f < CAPF else (.31, -.12, .46), aR=(-.31, -.10, .26) if f < CAPF else (-.31, -.12, .46), nb=look_, tilt=.05 * w)
        for i, (x0, y0, x1, y1, k, sd) in enumerate(((.60, .92, .80, .84, .80, 1), (-.84, 1.36, -.86, 1.34, .74, 2))):
            m = ss((f - GOES) / 9); ex = ("smile" if f < CAPF else "pt_ooh" if f < B2 else "pt_scream" if f < PLUG + 7 else ("bs_huh", "confused")[i]); wk = f < CAPF; tu = ss((f - PLUG - 5) / 9)
            p = V((lerp(x0, x1, m), lerp(y0, y1, m), .03 + hop(GOES + 1 + i, .14) + hop(B2 + i, .12) + hop(PLUG + i, .18))); AP[2 + i].pose(f + i * 9, p, ex, yaw=lerp((-24, 30)[i], (-30, 48)[i], tu) + 5 * w, k=k, sq=1 + .05 * math.sin(f * .3 + i) - .12 * bump(f, GOES + 9 + i, 4), aL=(.31, -.05, .10 + .30 * (CAPF < f < PLUG + 10)), aR=(-.31, -.05, .12 + .30 * (GOES < f < PLUG + 10)), nb=look_, tilt=(.10 if tu else .04) * w)
            if i == 0: SU[1].location = V((x0 + .02, y0 - .34, .165)); show(SU[1], .9)
        UV_.rotation_euler = (.12 * math.sin(f * .22) + .5 * math.exp(-max(0, f - CAPF) / 9) * math.sin((f - CAPF) * .5) * (f > CAPF), .06 * math.sin(f * .17), 0)
        iu = ss((f - 412) / 6); IRIS.location = V((0, 1.2, .9))      # out of the dark: the tunnel's own shade opens
        gain(*(lerp(a, 1.0, iu) for a in (.16, .06, .12)))
        fc = lambda: V((GX, GY - .7, GZ)); cams(f, [(415, 0, 462, (-.05, -3.0, 1.04), (0, 1.5, .98), 47, (.05, -2.55, 1.0), (.06, 1.5, .90), 47, 1.2, 6., fc, 0), (452, 22, 474, (.36, .05, .62), (GX, 1.4, GZ), 46, (GX, .48, GZ), (GX, 1.4, GZ), 45, 0, 6., fc, .1)])
        return
    # ================================================================ "some air can still squeeze through"
    gain(1, 1, 1); LO.location = O + V((0, -1.6, 1.6)); top = O + V((0, 0, HC_)); ld = math.exp(-max(0, f - STUCK) / 5) * math.sin((f - STUCK) * 1.2) * (f > STUCK); CPB.location = O + V((0, 0, .012 * ld)); CPB.rotation_euler = (0, .02 * ld, 0)
    tin = {0: (SQ - 2, THRU - 1), 1: (626, 634), 2: (999, 1000)}; land = (STUCK - 8, STUCK - 2, STUCK + 5); spot = (V((-.27, -.10, 0)), V((.29, -.02, 0)), V((.02, .20, 0)))
    for i, t in enumerate(BP):
        p = top + spot[i]; k = (.54, .52, .46)[i]; fall = (f - land[i] + 14) / 14
        if fall <= 0: continue
        a, b = tin[i]; hp = 0.; e = "smile"; yaw = (18, -20, 0)[i]; sq = 1.; aL, aR = (.31, -.06, .24), (-.31, -.06, .24)
        if fall < 1: p = p + V((0, 0, 1.9 * (1 - fall ** 1.7))); e = "tn_glad"; sq = 1.10; aL, aR = (.30, -.06, .50), (-.30, -.06, .50)
        elif f < SOME - 3:            # they jump on it: nothing moves
            u = ((f - land[i]) / 12) % 1; hp = .17 * math.sin(math.pi * u); sq = 1 - .16 * bump(u, 0, .16) - .16 * bump(u, 1, .16) + .06 * math.sin(math.pi * u); e = ("ck_strain" if u < .3 else "tn_down") if i == 0 else ("skeptical" if i == 1 else "tn_down")
        elif f < a - 7: lk = ss((f - SOME + 3) / 6); e = "pt_huh" if f < AIRW else "tn_awe" if f < STILL else "bs_want"; e = e if i != 2 else ("tn_down" if f < AIRW + 6 else "smile"); yaw = lerp(yaw, (62, -62, 0)[i], lk * .6); hp = .05 * abs(math.sin((f - AIRW) * .30)) * (f > AIRW)
        if fall >= 1 and f >= a - 7:                    # over the hole, thin as a noodle, and down
            u = ss((f - a + 7) / 8); v = max(0, min(1, (f - a) / (b - a))); p = p.lerp(top + V((0, -.02, .02)), u); hp = .16 * math.sin(math.pi * u); e = "rm_adore" if v <= 0 else "ck_strain" if v < .45 else "pt_ooh"; yaw = lerp(yaw, 0, u)
            if v > 0: t.pose(f, p + V((0, 0, -.62 * v ** 1.6)), e, yaw=0, k=k, sq=lerp(1, 1.85, ss(v * 1.8)), nar=lerp(1, .74, ss(v * 1.8)), aL=(.16, -.10, .52), aR=(-.16, -.10, .52), legs=1 - ss(v * 2) * .9, nb=True)
            if v >= 1:                 # out under the cap, round again, down to the lungs
                q = (f - b) / 14; z = lerp(-.12, -.62, eo(q, 2)); xk = (-.20, .20)[i % 2] * ss(q); t.pose(f, O + V((xk, -.10 - .22 * ss(q), z - .30)), "dl_joy", yaw=0, k=k * lerp(.55, .95, ss(q * 2.2)), sq=1 + .5 * math.exp(-q * 4), aL=(.33, -.08, .50), aR=(-.33, -.08, .50), legs=1, tilt=.12 * math.sin(f * .5), nb=True)
            if v > 0: continue
        t.pose(f, p + V((0, 0, hp)), e, yaw=yaw, k=k, sq=sq, aL=aL, aR=aR, tilt=.05 * math.sin(f * .3 + i), nb=f % 40 > 6 and f > AIRW)
    for i, o in enumerate(ST): u = (f - THRU - i % 2) / 13; a = math.tau * i / 6 + .4; o.location = O + V(((.30 + .26 * u) * math.cos(a), -.55, -.20 + (.18 + .20 * u) * math.sin(a))); show(o, .065 * math.sin(math.pi * max(0, min(1, u))))
    if STUCK - 1 <= f < STUCK + 13: pose_puffs(PF, top + V((0, -.2, .05)), .34, (f - STUCK + 1) / 14, .05)
    fill = ss((f - THRU - 3) / 9) + .5 * bump(f, 637, 5)
    for i, t in enumerate(LU):
        x = (-1, 1)[i] * lerp(.42, .47, fill); br = .02 * math.sin(f * .16 + i); e = ("bored", "neutral")[i] if f < AIRW else "tn_awe" if f < THRU + 2 else ("dl_joy", "laugh")[i]
        t.pose(f, O + V((x, .10, -1.62 + .03 * bump(f, THRU + 6, 6))), e, yaw=(16, -16)[i], k=lerp(1.30, 1.62, fill), sq=1.06 + br + .10 * bump(f, THRU + 5, 6), legs=0, aL=(.33, -.10, .20 + (.32 if i else -.08) * fill), aR=(-.33, -.10, .20 + (-.08 if i else .32) * fill), seed=i + 1, tilt=(.10, -.10)[i] * (1 - fill))
    fo = lambda: O + V((0, -.3, .4)); cams(f, [(545, 0, 560, O + V((0, -.42, 2.22)), O + V((0, -.02, HC_)), 45, O + V((0, -.95, 2.30)), O + V((0, 0, HC_)), 45, 0, 7., fo, 0), (549, 24, 612, O + V((.10, -3.70, 1.95)), O + V((0, 0, .46)), 45, O + V((-.08, -3.20, 2.10)), O + V((0, 0, .72)), 45, .8, 7., fo, 0),
             (608, 22, 637, O + V((-.05, -3.55, 1.45)), O + V((0, 0, .10)), 45, O + V((.05, -3.70, .75)), O + V((0, 0, -.12)), 45, -.8, 7., fo, 0), (636, 7, 643, O + V((0, -3.4, -1.0)), O + V((0, 0, -2.2)), 45, O + V((0, -3.4, -1.80)), O + V((0, 0, -3.15)), 45, 0, 7., fo, 0)])
KICKS += [(GOES, .5), (B2, .5), (PLUG, 1.0), (STUCK, .5)]
if __name__ == "__main__": run(anim)
