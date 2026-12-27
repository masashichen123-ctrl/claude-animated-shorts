# the little theatre: proscenium, red curtain, footlights, audience. Shared by scene_stage and scene_lake (both show the closed curtain at the cut 559 | 560). Import after setting BLIGHT.
from pkit import *; from pkit import _em, _hull, _cyl, _solid
CY, OW, OH = -.75, 1.35, 2.75           # curtain plane, half width and height of the opening
GD = mk("thgold", "#ffbe32", shade=(.70, .50, .58), gloss=.45); WALLM = tn("th_wall", "#ffffff", tex=tex("th_wallp", (1024, 1024), lambda d, S: flowers(d, S, "#1f8a96", "#279aa4", "#4ab8b8", "#ffd23f", "#1a7580", 4)))
def theatre(audience=True, gold=True):
    """everything in front of the curtain; returns the curtain"""
    floor("thf", -4.5, 4.5, -2.25, .0, woodtex("thf", "#e0a058", "#8f5230", 8, True), 1.6)
    for s in (-1, 1): o = T.box(f"thw{s}", (3.2, .18, 5.6), (s * (OW + .10 + 1.6), -.98, 2.0), WALLM, c="noline"); T.uv_box(o, 1.9)
    o = T.box("thwt", (9.6, .18, 2.8), (0, -.985, OH + .10 + 1.4), WALLM, c="noline"); T.uv_box(o, 1.9)
    # frame round the opening as one welded solid
    bm = bmesh.new(); pr = [(0, 0), (.0, -.10), (.07, -.15), (.15, -.10), (.19, -.13), (.26, -.05), (.26, 0)]; path = [(-OW, -.06), (-OW, OH), (OW, OH), (OW, -.06)]; R = []
    for i, (x, z) in enumerate(path): dx, dz = (-1 if x < 0 else 1), (1 if z > 1 else 0); R.append([bm.verts.new((x + dx * (a - .02), -1.06 + b, z + dz * (a - .02))) for a, b in pr] )
    n = len(pr)
    for a, b in zip(R, R[1:]): [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("thfr", bm, GD, "noline", smooth=False); _hull(o, .012, taper=0)
    for i in range(9): x = lerp(-OW - .1, OW + .1, i / 8); lth(f"thb{i}", [(0, 0), (.045, .01), (.055, .05), (.03, .09), (0, .10)], BON, (x, -1.20, OH + .06), .007, None, 16, True, X90)
    # swags of cloth under the top
    w = 2 * OW / 5
    for i in range(5):
        bm = bmesh.new(); m = 16; x0 = -OW + w * i - .02; G = [[bm.verts.new((x0 + (w + .04) * k / m, -.90 - .10 * math.sin(math.pi * k / m) * (1 - .3 * v) + .012 * (i % 2), OH + .06 - v * .46 * (.45 + .55 * math.sin(math.pi * k / m)))) for k in range(m + 1)] for v in (0, .3, .6, .86, 1)]
        for j in range(4):
            for k in range(m): q = bm.faces.new((G[j][k], G[j + 1][k], G[j + 1][k + 1], G[j][k + 1])); q.material_index = int(j == 3)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        if sum(q.normal.y for q in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
        o = T.mesh_obj(f"thv{i}", bm, [VEL, GD], "noline"); _solid(o, .02); _hull(o, .010, taper=0)
    ib("thst", 9.4, .16, .95, (0, -2.31, -.46), mk("thst", "#7a2f5a"), .02, .012); ib("thsg", 9.4, .20, .07, (0, -2.32, -.03), GD, .02, .009)
    for i in range(7): x = -1.5 + .5 * i; e = _em(f"thl{i}"); e.location = (x, -2.12, 0); e.scale = (1.35, .55, 1.25); lth(f"thls{i}", [(0, 0), (.09, 0), (.10, .03), (.085, .10), (.05, .13), (0, .14)], GD, (0, .0, 0), .007, e, 18)
    T.box("thp", (14, 8, .1), (0, -6.4, -.95), tn("th_pf", "#5a2348"), c="noline")
    if audience:
        for i, (x, y, c) in enumerate(((-1.02, -4.70, "#8a4a26"), (-.38, -4.62, "#2b2430"), (.30, -4.68, "#e0a040"), (.95, -4.60, "#5a2f22"), (1.6, -4.7, "#c8562c"), (-1.65, -4.66, "#7a4a8a"))):
            m = mk("aud" + c[1:], c, shade=(.52, .48, .72), gloss=.15); bm = T.bm_sphere(1, 30, 20)
            for v in bm.verts: a = math.atan2(v.co.x, v.co.z); v.co = V((v.co.x * .235, v.co.y * .22, v.co.z * .225)) * (1 + .035 * math.sin(a * 11 + i) * max(0, -v.co.y * .5 + .5))
            o = T.mesh_obj(f"aud{i}", bm, m, "noline"); o.location = (x, y, .60 + .05 * (i % 2)); _hull(o, .012, taper=0); ib(f"auds{i}", .52, .14, .8, (x, y - .30, -.42), mk("audst", "#c22f4a"), .06, .011)
    for s in (-1, 1): lth(f"thsc{s}", [(.05, 0), (.15, .20), (.14, .20), (.04, .01)], T.toon("pc_shade", "#fff0c0", shadow=(.95, .80, .6)), (s * 2.05, -1.22, 1.75), .008, None, 24); ib(f"thsp{s}", .10, .10, .26, (s * 2.05, -1.10, 1.72), GD, .015, .008); glow(f"thgl{s}", (s * 2.05, -1.28, 2.05), .55, "#ffe08a", .35)
    return Curtain("cur", 2 * OW + .10, OH + .12, CY, -.0, n=9)
