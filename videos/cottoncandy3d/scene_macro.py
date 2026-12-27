# Inside the machine, big as a house. 286-393 "...melts sugar, spins it around, and shoots it through tiny holes." The two inventors look in over the rim.
import os, sys; os.environ["BLIGHT"] = "golden"
from ckit import *; from ckit import _em, _hull, _cyl
MELT, SPIN, SHOOT, HOLES, FULL = 288, 310, 341, 364, 380
RW, RH, HH = 2.6, .62, .74                 # bowl wall, head radius, head height
# ---------------- the bowl from inside, workshop far behind
o = lathe("bw", [(0, -.06), (1.2, -.06), (2.0, .10), (2.45, .55), (RW, 1.25), (RW + .05, 1.34), (RW + .30, 1.34), (RW + .26, .5), (1.6, -.3), (0, -.3)], STL, "noline", 72, smooth=True); _hull(o, .022, taper=0); A(o, torus("bwr", RW + .16, .10, (0, 0, 1.36), (0, 0, 0), BRS, c="noline", seg=80, rs=12), .020)
for i, r in enumerate((1.25, 1.72)): q = torus(f"bwl{i}", r, .016, (0, 0, (-.045, .035)[i]), (0, 0, 0), STLI, c="noline", seg=72, rs=6)
WALL = T.toon("mc_wall", "#ffffff", tex=P.planks("ws_wall", "#2f8f94", "#1d6a78", 7, knots=False, nails=False, grain=.25, size=1024), shadow=SH); o = T.box("mw", (34, .2, 20), (0, 9.5, 5), WALL, c="noline"); T.uv_box(o, 6.); ib("mwc", 34, .7, .8, (0, 9.2, 11.6), mk("ws_wd", "#c9763a"), .05, .03)
WD = mk("ws_wd", "#c9763a", shade=(.58, .44, .62)); CRM = mk("ws_cr", "#fff0d0", shade=(.76, .66, .82))
def view(d, S): w, h = S; gradient(d, S, "#ff9e6a", "#ffd98a", "#fff0b8"); d.ellipse((w * .3, h * .3, w * .7, h * .3 + w * .4), fill="#fffbe0")
o = pic("mwv", tex("cc_mview", (400, 480), view), 4.4, 5.2, (0, 9.3, 6.6), em=1.05, d=.05); lattice("mwf", [(-2.5, -2.15), (-.12, .12), (2.15, 2.5)], [(3.7, 4.05), (6.5, 6.72), (9.1, 9.5)], 9.0, 9.4, CRM, .03)
for s in (-1, 1): ib(f"msh{s}", 5.6, 1.2, .24, (s * 6.0, 8.8, 5.2), WD, .04, .03); [jarq for jarq in ()]
for i, (x, c) in enumerate(((3.9, "#ff5f8a"), (5.2, "#ffc93a"), (6.5, "#4ab8f0"), (-3.9, "#ffffff"), (-5.3, "#5fc8a0"))):
    if x < 0 and i == 3: q = tooth("mto", .75, .03); q.location = (x, 8.6, 6.1); continue
    q = lathe(f"mj{i}", [(0, 0), (.5, 0), (.55, .1), (.55, 1.1), (.4, 1.35), (.4, 1.5), (0, 1.5)], mk("mj" + c[1:], c, gloss=.6), "noline", 28, smooth=True); q.location = (x, 8.6, 5.32); _hull(q, .03, taper=0); q = _cyl(f"mjl{i}", .46, .22, (x, 8.6, 6.88), WD); _hull(q, .03, taper=0)
# ---------------- the spinning head: open cup with glowing holes; the sugar lies in it
HE = _em("head"); HZ = .16; HE.location = (0, 0, HZ); PS = .72; HE.scale = (PS,) * 3
q = lathe("hd", [(0, -.10), (RH * .80, -.10), (RH, .02), (RH, HH - .06), (RH * .97, HH), (RH * .84, HH), (RH * .81, HH - .06), (RH * .81, .16), (0, .16)], BRS, "noline", 64, smooth=False); A(HE, q, .016)
for z, w in ((.10, .05), (HH - .13, .05)): A(HE, lathe(f"hb{z}", [(RH - .01, z), (RH + .025, z), (RH + .025, z + w), (RH - .01, z + w)], RDM, "noline", 64), .008)
NH = 12; HOL = []
for i in range(NH):
    a = math.tau * i / NH; d = V((math.cos(a), math.sin(a), 0)); e = _em(f"ho{i}"); e.parent = HE; e.location = d * (RH + .002) + V((0, 0, .33)); e.rotation_euler = (0, 0, a); HOL.append(e)
    q = torus(f"ho1{i}", .062, .018, (0, 0, 0), (0, math.pi / 2, 0), STL, c="noline", seg=26, rs=8); A(e, q, .006); q = _cyl(f"ho2{i}", .056, .016, (0, 0, 0), HOLE, (0, math.pi / 2, 0)); q.parent = e; q.visible_shadow = False
def swirl(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#ffa428"); cx, cy = w / 2, h / 2
    for a in range(5):
        pts = [(cx + t * w * .0052 * math.cos(a * math.tau / 5 + t * .045), cy + t * h * .0052 * math.sin(a * math.tau / 5 + t * .045)) for t in range(4, 100)]
        for (p, q_), k in zip(zip(pts, pts[1:]), range(100)): d.line((p, q_), fill=("#ffd45a", "#ff7f1e")[a % 2] if a < 4 else "#fff0a8", width=int(8 + k * .26))
SYM = emit_tex("mc_syr", tex("cc_syrup", (768, 768), swirl), 1.08); bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=56, radius=RH * .815); SYR = T.mesh_obj("syr", bm, SYM, "noline", smooth=False); uv = SYR.data.uv_layers.new().data
for p in SYR.data.polygons:
    for li in p.loop_indices: v = SYR.data.vertices[SYR.data.loops[li].vertex_index].co; uv[li].uv = (.5 + v.x / RH / 1.7, .5 + v.y / RH / 1.7)
SYR.parent = HE; SYR.visible_shadow = False
SGM = mk("ws_sug", "#ffffff", shade=(.80, .78, .96)); R_ = random.Random(3)
def cubes(name, items, ol=.006):
    bm = bmesh.new()
    for p, s, sd in items:
        r = random.Random(sd); q = Euler((r.uniform(0, 6), r.uniform(0, 6), r.uniform(0, 6))).to_matrix(); b = T.bm_box(s, s, s); bmesh.ops.bevel(b, geom=b.edges[:], offset=s * .16, segments=1, affect="EDGES"); vm = {v: bm.verts.new(V(p) + q @ v.co) for v in b.verts}; [bm.faces.new([vm[v] for v in f_.verts]) for f_ in b.faces]; b.free()
    o = T.mesh_obj(name, bm, SGM, "noline", smooth=False); _hull(o, ol, taper=0); return o
it = []
for i in range(150): a = i * 2.39996; q = math.sqrt((i + .5) / 150); it.append(((q * RH * .72 * math.cos(a), q * RH * .72 * math.sin(a), .34 * (1 - q * q) + R_.uniform(-.02, .02)), .105, i))
HEAP = cubes("heap", it); HEAP.parent = HE; FALL = [cubes(f"fa{i}", [((0, 0, 0), .088, 400 + i)]) for i in range(33)]      # the last one is under the rim before the faces come into view
GL = glow("syg", (0, -.02, HZ + .62), 1.25, "#ffb84a", .36); GL2 = glow("syg2", (0, 0, HZ + HH * PS + .05), .9, "#ffd070", .5, flat=True)
# ---------------- threads: thick strings of syrup that bend with the spin and turn pink on the way
NT = 12; TM = [mk("mc_t0", "#ffb52e", shade=(.90, .62, .50), gloss=.6), mk("mc_t1", "#ff9ccb", shade=(.84, .60, .86), gloss=.3)]; TH = [Tube(f"th{i}", 26, .027, TM[0], .009) for i in range(NT)]
for i, t in enumerate(TH):
    me = t.a.o.data; me.materials.append(TM[1])
    for k, p in enumerate(me.polygons): p.material_index = int(k // 8 >= 9) if k < 25 * 8 else int(k > 25 * 8)
DR = [T.ell(f"dr{i}", (.050,) * 3, (0, 0, 0), TM[1], c="noline", seg=14, rings=10) for i in range(NT)]; [_hull(o, .010, taper=0) for o in DR]
RING = [floss(f"ri{i}", .62, 1.1, .8, .9, 14, 30 + i, "pink", .020, .46, .7, 18) for i in range(10)]; FRONT = [floss(f"fr{i}", .60, 1.1, .7, 1., 14, 50 + i, "pink", .012, .46, .9, 20) for i in range(7)]
finish_uv()
MO, WH = morrison(), wharton(); [setattr(a.ch.root, "scale", (3.1,) * 3) or setattr(a.ch, "scale", 3.1) for a in (MO, WH)]
ST = Stars("st", 6)
def ang(f):
    """angle of the head: rests, runs up, then turns evenly"""
    t = max(0, f - SPIN + 2); return .0060 * t * t if t < 26 else .0060 * 676 + .312 * (t - 26)
def anim(f):
    ST.reset(); a = ang(f); HE.rotation_euler = (0, 0, a); w = math.sin(f * .21); ml = ss((f - MELT - 4) / 24); fast = ss((f - SPIN) / 20)
    HEAP.scale = (lerp(1, 1.06, ml), lerp(1, 1.06, ml), max(.001, 1 - ml * .98)); HEAP.location = (0, 0, lerp(.17, .20, ml)); hide(HEAP, ml > .97)
    SYR.location = (0, 0, lerp(.165, .44, ml)); SYR.scale = (1,) * 3; GL.scale = (.85 * (.55 + .45 * ml + .03 * w),) * 3; hide(GL, ml < .05); GL2.scale = (.62 * ml + .001,) * 3
    for i, o in enumerate(FALL):
        t = f - 272 - i * .95; r = random.Random(i); z = 3.6 - .11 * t - .010 * t * t; x, y = r.uniform(-.17, .17), r.uniform(-.17, .17); at(o, V((x, y, z)), 1. if t > 0 and z > HZ + .32 else 0, (t * .2 + i, t * .15, i))
    # threads: tip runs from the hole to the wall
    for i, t in enumerate(TH):
        u = clamp((f - SHOOT - (i * 5) % 12 * .55) / 13); on = u > .02; a0 = a + math.tau * i / NH; L = lerp(0, RW - RH * PS - .16, 1 - (1 - u) ** 1.6) * lerp(1, .30, ss((f - FULL + 3) / 8)); pts = []
        if on:
            for k in range(26): s = k / 25 * L; th = a0 - .62 * (s / 1.8) ** 1.15; rr = RH * PS + .02 + s; pts.append(V((rr * math.cos(th), rr * math.sin(th), HZ + .33 * PS + .42 * (s / 1.8) ** 2 + .035 * math.sin(s * 7 - f * .9 + i) * min(1, s * 2))))
            t.set(pts); at(DR[i], pts[-1], 1 if u < 1 else 0)
        else: t.set([], False); off(DR[i])
    for i, o in enumerate(RING): b = -math.pi / 2 + (1 if i % 2 else -1) * lerp(.95, math.pi - .28, (i // 2) / 4); k = pop((f - 352 - (i * 3) % 10 * 1.3) / 12) * lerp(.55, 1.15, ss((f - 356) / 34)); at(o, V((2.10 * math.cos(b), 2.10 * math.sin(b), .92 + .04 * math.sin(f * .2 + i))), k, (0, 0, .15 * math.sin(f * .1 + i)))
    M = cam.matrix_world
    # the two inventors over the far rim
    for A_, x, s in ((MO, -.84, 1), (WH, .84, -1)):
        lean = .04 * math.sin(f * .2 + s); A_.at(x, 3.75, -4 * s, -1.42 + .05 * abs(math.sin(f * .3 + s))); fl = f >= SHOOT
        A_.pose(f, ("smile" if f < 298 else "pt_ooh" if f < SPIN + 4 else "tn_glad" if f < SHOOT else "gr_awe" if f < 372 else "dl_joy") if s > 0 else ("tn_awe" if f < SPIN + 2 else "ck_dizzy" if f < SHOOT - 2 else "pt_scream" if f < 356 else "dl_joy"), nb=True, armL=V((x + .62, 2.78, 1.46)), armR=V((x - .62, 2.78, 1.46)), head_nod=.18, head_tilt=lean + (.16 * math.sin(a * 1.) * fast * (f < SHOOT) if s < 0 else 0))
    CA_ = [(286, 0, 316, (.0, -1.45, 2.55), (.0, .02, .50), 46, (.30, -2.10, 2.35), (.0, .1, .80), 50, 0, 10, (0, 0, .8), .0), (306, 22, 356, (.50, -2.46, 2.05), (.0, .4, 1.34), 57, (.16, -2.42, 1.88), (.0, .4, 1.27), 57, 0, 10, (0, 0, .8), .0), (350, 15, 374, (.16, -2.20, 1.62), (.0, .2, .84), 52, (.0, -1.66, 1.14), (.0, -.2, .42), 48, 0, 10, (0, -.5, .6), .0), (370, 13, 394, (.0, -2.0, 1.50), (.0, .3, 1.06), 52, (.0, -2.16, 1.72), (.0, .4, 1.22), 52, 0, 10, (0, -.5, .6), .0)]
    cams(f, CA_); M = cam.matrix_world
    # floss closes in front of the lens
    for i, o in enumerate(FRONT): u = ss((f - FULL + 1 - i * 1.2) / 9); q = ((-.26, -.44), (.26, -.30), (-.24, .06), (.25, .24), (-.04, .50), (.02, -.08), (.0, -.56))[i]; at(o, M @ V((q[0] * lerp(2.3, 1.0, u), q[1] * lerp(2.0, 1.0, u), -1.32 - .03 * i)), .02 + .56 * u if u > 0 else 0, (0, .1 * i, i))
    bpy.context.view_layer.update()
KICKS += [(SHOOT, .35)]
if __name__ == "__main__": run2(anim, soft=tuple(t.a.o for t in TH) + tuple(t.b.o for t in TH))
