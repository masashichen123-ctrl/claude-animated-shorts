# A muddy village field in golden light. 122-233 "Old soccer balls were plain brown leather. On the field? No problem."
# TVPIC=720 python scene_field.py <tmp> 234-446 : the same game as the old television shows it, grey ball on grey grass (clip b)
import os; os.environ["BLIGHT"] = "golden"
from kit import *; from kit import _em, _hull, _cyl, _tor
TV = bool(os.environ.get("TVPIC"))
# ---------------- set
def mud(d, S):
    w, h = S; r = random.Random(5); d.rectangle((0, 0, w, h), fill="#8fd046")
    for _ in range(34):
        x, y, a = r.uniform(0, w), r.uniform(0, h), r.uniform(40, 120)
        for X in (-w, 0, w): d.ellipse((x + X - a, y - a * .34, x + X + a, y + a * .34), fill="#a2de54" if _ % 2 else "#7cc23c")
    for _ in range(2600):
        x, y = r.uniform(0, w), r.uniform(0, h); k = r.uniform(5, 13); d.line((x, y, x + r.uniform(-4, 4), y - k), fill=("#aee65e", "#68b034", "#98d64c")[r.randrange(3)], width=3)
GR = T.toon("fd_grass", "#ffffff", tex=tex("fd_grassp", (1024, 1024), mud), shadow=(.56, .52, .76)); g_ = T.box("floor", (70, 60, .1), (0, 18, -.05), GR, c="noline"); T.uv_box(g_, 3.6)
MUDM = [sf("mud", "#a8703f"), sf("mud2", "#8a5830"), sf("puddle", "#8fc4e8", gloss=.7)]
def patch_(n, x, y, a, b, m, z, seed):
    r = random.Random(seed); bm = bmesh.new(); k = [r.uniform(.82, 1.12) for _ in range(9)]; P_ = []
    for i in range(54): t = i / 54 * 9; q = lerp(k[int(t)], k[(int(t) + 1) % 9], ss(t % 1)); P_.append(bm.verts.new((x + a * q * math.cos(math.tau * i / 54), y + b * q * math.sin(math.tau * i / 54), z)))
    bm.faces.new(P_); o = T.mesh_obj(n, bm, m, "noline", smooth=False); return o
if not TV:
    for i, (x, y, a, b) in enumerate(((-.9, -.2, 1.25, .36), (1.5, .3, 1.0, .32), (.2, 1.7, 1.3, .34), (3.2, -.5, 1.2, .4), (-3.4, .5, 1.3, .4), (4.8, 1.2, 1.2, .4), (.7, -1.15, .75, .20))): patch_(f"m{i}", x, y, a, b, MUDM[0], .006, i); patch_(f"n{i}", x + .05, y, a * .72, b * .66, MUDM[1], .012, i + 20); patch_(f"q{i}", x + .15, y - .02, a * .34, b * .34, MUDM[2], .018, i + 40)
LN = T.flat("fd_line", "#fff8e0")
o = T.box("l0", (60, .10, .004), (0, 7.4, .008), LN, c="noline"); o.visible_shadow = False
# hills, trees, barn, fence, an old wooden goal
for i, (x, y, a, b, c) in enumerate(((-13, 44, 17, 6.2, "#5aa050"), (12, 48, 20, 7.6, "#6aac4a"), (0, 54, 26, 9.4, "#7a9ac0"), (-26, 50, 18, 8, "#4f8f58"), (28, 50, 18, 8, "#5a9a58"))): T.ell(f"hill{i}", (a, 6, b), (x, y, -.6), T.toon("hill" + c[1:], c, shadow=(.62, .56, .80)), c=FAR, seg=48, rings=20)
for i, (x, y, h, r) in enumerate(((-8.6, 15.5, 2.3, 1.5), (-5.2, 17.5, 2.0, 1.25), (9.0, 16.5, 2.2, 1.45), (-13, 17, 2.4, 1.7), (13.6, 18, 2.4, 1.6), (4.9, 20, 1.9, 1.3))): tree(f"tr{i}", x, y, h, r=r, seed=i, low=False)
BX, BY = 1.6, 19.5; BR = T.toon("fd_barn", "#ffffff", tex=P.planks("fd_barnp", "#cc4433", "#8a2a2c", 7, size=512), shadow=SH); b_ = T.box("barn", (5.0, 4, 3.0), (BX, BY, 1.5), BR); T.uv_box(b_, 2.0)
bm = bmesh.new(); A_ = [bm.verts.new((x, y, z)) for y in (-2.25, 2.25) for x, z in ((-2.95, -.25), (0, 1.75), (2.95, -.25), (2.95, .02), (0, 2.05), (-2.95, .02))]; [bm.faces.new(q) for q in (A_[:6], A_[:5:-1])]; [bm.faces.new((A_[i], A_[(i + 1) % 6], A_[6 + (i + 1) % 6], A_[6 + i])) for i in range(6)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("roof", bm, sf("broof", "#6a4a8a"), W, smooth=False); o.location = (BX, BY, 3.1)
bm = bmesh.new(); A_ = [bm.verts.new((x, y, z)) for y in (-2.03, 2.0) for x, z in ((-2.5, 0), (2.5, 0), (0, 1.72))]; bm.faces.new(A_[:3]); bm.faces.new(A_[:2:-1]); [bm.faces.new((A_[i], A_[(i + 1) % 3], A_[3 + (i + 1) % 3], A_[3 + i])) for i in range(3)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("gable", bm, BR, W, smooth=False); o.location = (BX, BY, 2.98); T.uv_box(o, 2.)
frame("bdoor", 1.5, 1.7, .14, (BX - .8, BY - 2.0, .95), -.12, .10, sf("cream", "#fff0d0")); T.box("bdoor2", (1.5, .06, 1.7), (BX - .8, BY - 2.02, .95), sf("bdoor", "#7a3040"), c="noline"); frame("bwin", .7, .7, .12, (BX + 1.4, BY - 2.0, 1.9), -.12, .10, sf("cream", "#fff0d0")); T.box("bwin2", (.7, .06, .7), (BX + 1.4, BY - 2.02, 1.9), T.flat("bw", "#ffe08a"), c="noline")
FN = sf("fence", "#c98d56"); lattice("fence", [(-20 + 1.5 * i, -19.84 + 1.5 * i) for i in range(28)], ((0, 0), (.30, .44), (.66, .80), (.96, .96)), 12.4, 12.52, FN, c="noline"); _hull(bpy.data.objects["fence"], .022, taper=0)
GP = sf("oldpost", "#e8c08a"); g = lattice("goal", ((-1.80, -1.66), (1.66, 1.80)), ((0, 0), (1.62, 1.76)), -.07, .07, GP, c="noline"); g.location = (-1.0, 9.4, 0); _hull(g, .018, taper=0)
for i in range(24): r = random.Random(i + 60); x, y = r.uniform(-7, 7), r.uniform(2.6, 11); q = 1; [rod(f"tf{i}{j}", V((x + .05 * j, y, -.01)), V((x + .11 * j, y - .03, .16 + .03 * (j == 0))), .016, sf("tuft", "#4f8f2c"), c="noline") for j in (-1, 0, 1)]
for i, (x, y, c) in enumerate(((-2.2, 3.0, "#ffe04a"), (2.4, 3.4, "#ffffff"), (-1.7, 4.6, "#ffffff"), (1.9, 5.2, "#ffe04a"), (3.2, 2.7, "#ff8ab0"), (-3.0, 5.4, "#ff8ab0"))): rod(f"fs{i}", V((x, y, 0)), V((x, y, .15)), .010, sf("tuft", "#4f8f2c"), c="noline"); q = T.ell(f"fh{i}", (.05, .05, .028), (x, y, .165), sf("fl" + c[1:], c), c="noline", seg=14, rings=8); _hull(q, .007, taper=0)
for i, (x, y, z, s) in enumerate(((-8, 60, 21, 2.2), (9, 62, 25, 2.6), (1, 64, 17.6, 1.6))): cloud(f"cl{i}", x, y, z, s, 7 + i)
finish_uv()
# ---------------- cast: plain shirts, no numbers, no badges
A1 = Act(Char("fa", shirt="#fff3df", hair="#6a3d22", moustache=True), 3); A2 = Act(Char("fb", shirt="#f0803a", hair="#2b2430"), 7); A3 = Act(Char("fc", shirt="#fff3df", hair="#d98a3a", hair_style="none"), 5); flat_cap(A3.ch, "#7a5a8a"); A4 = Act(Char("fd", shirt="#f0803a", hair="#8a3a22"), 11)
RB = .165; GCOL = ("#6d8449", "#637841", "#3f532a", "#a8c288", "#2c3b1c"); GONE = "#738a4f"; GREY = [T.flat(f"fd_g{i}", c) for i, c in enumerate(GCOL)]; GREY[4].use_backface_culling = True
BL = old_ball("ob", RB, .0075 if not TV else .003); SHB = shade("shb", .17, .12, (0, 0, .022), .30); DROPS = [T.ell(f"dr{i}", (.014 + .007 * (i % 3),) * 3, (0, 0, -5), MUDM[i % 2], c="noline", seg=10, rings=7) for i in range(16)]; [_hull(o, .005, taper=0) for o in DROPS]
if TV:                                       # on the old television leather and grass have the same grey: a ball painted in the tone of the grass
    BG = old_ball("og", RB, .0025, mats=GREY); BG.children[0].children[0].data.materials[0] = GREY[4]
    def tone(f):
        """leather, seams and outline sink into the tone of the grass"""
        k = ss((f - 292) / (LOST - 292)); a = ss((f - LOST - 4) / 14); G_ = V(T.hexrgb(GONE)[:3])
        for m, c in zip(GREY, GCOL):
            for n in m.node_tree.nodes:
                if n.bl_idname == "ShaderNodeEmission": n.inputs["Color"].default_value = (*V(T.hexrgb(c)[:3]).lerp(G_, k), 1)
        vis(BG, a < .999)
def splash(f, hits):
    for o in DROPS: show(o, 0)
    for n, (t0, p) in enumerate(hits):
        t = f - t0
        if not 0 < t < 16: continue
        for i, o in enumerate(DROPS):
            r = random.Random(i * 3 + n); a = i * 2.4; v = r.uniform(.018, .036); z = p[2] + r.uniform(.045, .085) * t - .0065 * t * t / 1.6
            if z < .01: continue
            o.location = (p[0] + v * t * math.cos(a), p[1] + v * .5 * t * math.sin(a) - .03, z); show(o, 1 - .5 * t / 16)
def stand(a, f, x, y, yaw, ex, **k): a.at(x, y, yaw); a.pose(f, ex, **k)
def putb(p, q, b=None):
    b = b or BL; b.location = p; b.rotation_quaternion = q; h = max(0, p.z - RB); k = 1 / (1 + .6 * h); SHB.location = (p.x + .25 * h, p.y + .3 * h, .022); SHB.scale = (RB * 1.1 * k, RB * .8 * k, 1)
def run_(a, f, x, y, yaw, d, ex, st=.36, **k):
    ph = d / (2 * st); s = .13 * math.sin(ph * math.tau); a.at(x, y, yaw); k.setdefault("armL", (.21, s - .04, .64)); k.setdefault("armR", (-.21, -s - .04, .64)); a.pose(f, ex, legs=[(q[0] / .075 * .085, q[1], q[2]) for q in walk_feet(ph, st, .11)], bob=.028 * abs(math.sin(ph * math.tau)), lean=k.pop("lean", .09), **k)
T1, KICK, HEAD_ = 176, 190, 212               # he stops the ball, chips it up, the other one heads it ("problem" 214)
def cpos(f):
    """the camera runs along with him, then opens up to both men"""
    u = ss((f - 172) / 26); x = dx(f) + .27; a = clamp((f - 122) / 54); p = V((x - .30 + .45 * a, -3.35 - .15 * a, .62 + .30 * a)); l = V((x + .05 * a, .5, .93)); v = clamp((f - 172) / 62); return p.lerp(V((.50 + .06 * v, -4.05 + .10 * v, 1.08)), u), l.lerp(V((.54, .5, 1.00 + .05 * v)), u)
def dx(f): return key(f, (122, -2.35), (T1, .02), e=lambda u: 1 - (1 - u) ** 1.35)
def field(f):
    w = math.sin(f * .33); xs = dx(f); Y0 = -.30; hop = lambda t: 0.
    fn = lambda t: V((dx(t) + .46 + .10 * math.sin((t - 122) * .24) * clamp((T1 - t) / 10), Y0, RB)); H2 = V((1.09, -.20, 1.52)); G = fn(KICK)
    if f <= KICK: p = fn(f); q = rollq(fn, f, 122, RB)
    elif f <= HEAD_: u = (f - KICK) / (HEAD_ - KICK); p = arc(G, H2, .42, u); q = spinq((.3, 1, 0), (f - KICK) * .22, rollq(fn, KICK, 122, RB))
    else: u = (f - HEAD_) / 21; c_, l_ = cpos(f); u = clamp((f - HEAD_) / 19); e = c_ + (l_ - c_).normalized() * .235; p = H2.lerp(e, u ** 1.15); p.z += .22 * 4 * u * (1 - u); q = spinq((1, .3, 0), (f - HEAD_) * .17, spinq((.3, 1, 0), (HEAD_ - KICK) * .22, rollq(fn, KICK, 122, RB)))
    putb(p, q)
    # the dribbler: runs beside the ball, rests a foot on it, shrugs, chips it
    d = xs + 2.35
    if f < T1 - 2: run_(A1, f, xs, Y0 + .10, 62, d, "happy" if f < 150 else "dl_joy", armL=None or (.24, -.04 + .12 * math.sin(d / .72 * math.tau), .66))
    else:
        on = ss((f - T1 + 2) / 6) * (1 - ss((f - KICK + 4) / 4)); up = bump(f, KICK + 2, 6); yw = lerp(62, 22, ss((f - T1) / 7)); A1.at(xs, Y0 + .10, yw); q = A1.loc(p + V((-.02, 0, RB * .96)) if f <= KICK else V((xs + .42, Y0, .30))); fl = V((.085, 0, 0)).lerp(V(q), max(on, up)); sh = ss((f - T1 - 3) / 5) * (1 - ss((f - KICK + 5) / 5)); ch = ss((f - HEAD_ - 3) / 5)
        A1.pose(f, "smug" if f < KICK - 1 else "pt_ooh" if f < HEAD_ + 1 else "laugh", legs=(tuple(fl), (-.085, 0, 0)), armL=V((xs + .22, Y0 - .10, .62)).lerp(V((xs + .40, Y0 - .20, .98 + .02 * w)), sh).lerp(V((xs + .40, Y0 - .10, 1.27 + .04 * w)), ch), armR=V((xs - .22, Y0 + .10, .60)).lerp(V((xs - .36, Y0 - .12, .98 - .02 * w)), sh).lerp(V((xs - .40, Y0 + .05, 1.27 - .04 * w)), ch), head_tilt=.08 * sh, bob=.06 * abs(w) * ch + .02 * sh, head_yaw=.15 * (f > KICK), lean=.05)
    # the header: waits, jumps, bonk, both arms up
    x2 = 1.06; j = max(0, 1 - ((f - HEAD_) / 9) ** 2) * .16 if abs(f - HEAD_) < 9 else 0; cr = bump(f, HEAD_ - 11, 5); win = ss((f - HEAD_ - 9) / 5); hit = bump(f, HEAD_ + 1, 4); d2 = clamp((f - 126) / 40) * 1.5; ex = "pt_ooh" if f < HEAD_ - 3 else "ck_strain" if f < HEAD_ + 4 else "grin"
    if f < 166: run_(A2, f, x2 + 1.5 - d2, .06 + .5 * (1 - d2 / 1.5), -80 + 40 * ss((f - 156) / 10), d2, "pt_ooh")
    else: A2.at(x2, .06, -40 + 25 * ss((f - 200) / 8), j); A2.pose(f, ex, bob=-.05 * cr + .05 * abs(w) * win, squash=1 - .09 * hit, armL=V((x2 + .30, -.05, .74)).lerp(V((x2 + .40, -.04, 1.27)), max(win, .7 * (j > 0))), armR=V((x2 - .28, -.08, .74)).lerp(V((x2 - .40, -.08, 1.27)), max(win, .5 * (j > 0))), legs=((.085, .05 * (j > .02), .0), (-.085, .10 * (j > .02), .03 * (j > .02))), head_nod=-.20 * bump(f, HEAD_ - 4, 6) + .16 * hit, head_tilt=.05 * w * win)
    stand(A3, f, -1.0 + .3 * math.sin(f * .06), 9.0, 4 * w, "grin", armL=(.40, -.05, 1.24 + .05 * w), armR=(-.40, -.05, 1.24 - .05 * w), bob=.05 * abs(w)); d4 = min(2.2, (f - 122) * .030); (run_(A4, f, 3.0 - d4, 4.4, -70, d4, "ck_strain") if d4 < 2.2 else stand(A4, f, .8, 4.4, -20, "bs_gape", armL=(.40, -.05, 1.26), armR=(-.40, -.05, 1.26), bob=.05 * abs(w)))
    splash(f, [(127, (dx(127) + .5, Y0, .02)), (143, (dx(143) + .55, Y0, .02)), (159, (dx(159) + .5, Y0, .02)), (KICK, (G.x, G.y, .02)), (KICK - 13, (G.x, G.y, .02))]) if f < 200 else splash(f, [])
    fk = lambda: V((p.x, max(p.y, -1.9), 1.0)) if f < 218 else BL.location; c_, l_ = cpos(f); cams(f, [(122, 0, 9999, c_, l_, 46, c_, l_, 46, .8 * math.sin((f - 122) * .03), 6, fk, 0.)])
# ---- the picture on the old television: 234-446
LOST = 349                                   # "gray on gray": the ball rolls to a stop and is gone
HXY = (.64, .06)                              # the player whose head gets taken for the ball
CB, LB = V((-.25, -3.3, 1.05)), V((-.25, 2, .66))
def game(f):
    w = math.sin(f * .33); t = f - 234; PTS = [(14, V((-.75, -.60, RB))), (30, V((-.45, -.30, RB))), (52, V((-1.15, .10, RB))), (82, V((.30, -.45, RB))), (LOST - 234, V((-.42, -.52, RB)))]
    fn = lambda tt: key(tt, *PTS, e=lambda x: eo(clamp(x), 1.5)); p = fn(t); Q0 = spinq((1, .1, 0), -1.7); q = rollq(fn, t, 14, RB, Q0, 1.); BL.location = (0, 0, -9)
    if t < 14: u = t / 14; e = CB + (LB - CB).normalized() * .24; p = e.lerp(PTS[0][1], u); p.z = e.z + .20 * 4 * u * (1 - u) * .5 + (RB - e.z) * u * u; q = spinq((1, .1, 0), -1.7 * u)          # it bounces off the lens
    putb(p, q, BG); show(SHB, 0); tone(f)
    lost = f > LOST + 6; look = math.sin((f - LOST) * .13)
    # they chase it, then stand and search
    x1 = p.x - .55; d1 = p.x * 1.3 + 3; 
    if not lost: run_(A1, f, x1, .30, 62 if 46 < t < 76 or t < 20 else 40, d1, "happy", lean=.06)
    else: stand(A1, f, x1, .30, 45 * look, "pt_huh", armL=(.30, -.10, .98 + .03 * w), armR=(-.30, -.10, .98 - .03 * w), head_tilt=.10 * math.sin(f * .12))
    stand(A2, f, 1.46, .70, -40 if not lost else -40 * look, "pt_ooh" if not lost else "rm_puzzle", armL=(.28, -.06, .74) if not lost else (.24, -.18, 1.12), armR=(-.28, -.06, .74), bob=.02 * abs(w), head_tilt=0 if not lost else .12 * look)
    # the bald one: the family thinks his head is the ball
    poke = ss((f - 402) / 4); no = ss((f - 408) / 4); sh = .42 * math.sin((f - 408) * .55) * no; A3.at(0, 9.0, 0); A3.hide(); BALD.at(HXY[0], HXY[1] + .0, 0); up = ss((f - 366) / 12) ; BALD.pose(f, "smile" if f < 384 else "bs_huh" if f < 404 else "angry", head_yaw=sh, armL=(.26, -.06, .66) if not no else (.24, -.10, .60), armR=(-.26, -.06, .66) if not no else (-.24, -.10, .60), bob=.012 * w)
    stand(A4, f, -1.75 + .1 * math.sin(f * .06), 2.6, 40, "happy" if not lost else "pt_huh", armL=(.28, -.06, .74), armR=(-.28, -.06, .74))
    c0, l0 = CB, LB; c1, l1 = V((.10, -2.9, 1.10)), V((.16, 2, .86)); cams(f, [(234, 0, 340, c0, l0, 40, c0 + V((.25, .2, 0)), l0 + V((.2, 0, 0)), 40, 0, 12, lambda: V((0, .2, .7)), .1), (352, 40, 447, c1, l1, 40, c1 + V((.05, .15, 0)), l1 + V((.03, 0, 0)), 40, 0, 12, lambda: V((0, .2, .7)), .1)])
if TV: BALD = Act(Char("bd", shirt="#fff3df", hair="#6a3d22", hair_style="none"), 9)
KICKS += [(HEAD_, .55)] if not TV else []
if __name__ == "__main__": tv_render(game, "b") if TV else run2(field)
