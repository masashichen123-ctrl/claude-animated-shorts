# "Because movie theaters lost a fight against it." (frames 58-137): the cinema owner boxes a giant bucket of popcorn on his own stage. And loses.
import os; os.environ["BLIGHT"] = "interior"
from pc import *; from pc import _em, _hull, _cyl
from char3d import FACES
from PIL import Image, ImageDraw
F0, F1 = 58, 140            # and 1127-1207 "So the snack they tried to keep out helped save the movies."
JAB = 82                  # his best punch: nothing happens ("lost" 91)
WIND = 98; HIT = 109      # "fight" 110
LANDS = 122               # "it" 125
# ---------------- set: the stage of a cinema, a boxing ring in front of the screen
def tex(name, size, fn):
    p = os.path.join(P.OUT, name + ".png"); im = Image.new("RGB", size); fn(ImageDraw.Draw(im), size); q = f"{p}.{os.getpid()}.png"; im.save(q); os.replace(q, p); return p
def _scr(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff3cf"); cx, cy = w / 2, h * .46
    d.pieslice((cx - 900, cy - 900, cx + 900, cy + 900), -90, 20, fill="#f7dfa6")
    for r in (300, 250): d.ellipse((cx - r, cy - r, cx + r, cy + r), outline="#c98d4e", width=12)
    d.line((0, cy, w, cy), fill="#c98d4e", width=8); d.line((cx, 0, cx, h), fill="#c98d4e", width=8)
PLK = T.toon("pc_stage", "#ffffff", tex=P.planks("pc_stagep", "#c9824e", "#6b3d26", 7, joints=True, size=1024), shadow=SH); MAT = T.toon("pc_mat", "#48b4d8", shadow=SH); SKIRT = T.toon("pc_skirt", "#5a3fa8", shadow=SH)
f_ = T.box("floor", (8, 4.0, .1), (0, 1.0, -.14), PLK); T.uv_box(f_, 1.5); T.box("mat", (2.9, 2.5, .09), (0, .38, -.045), MAT); T.box("matb", (2.98, 2.58, .05), (0, .38, -.07), GOLDW)
T.box("front", (8, .06, 1.2), (0, -1.02, -.69), SKIRT); T.box("fronte", (8, .12, .09), (0, -1.03, -.11), GOLDW); T.box("pit", (8, 3.5, .1), (0, -2.8, -1.35), T.toon("pc_carp", "#7a2f5c", shadow=SH))
for i in range(13):
    x = -1.5 + .25 * i; q = T.ell(f"ft{i}", (.045,) * 3, (x, -1.10, -.11), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=14, rings=8); _hull(q, .008, taper=0)
YS = 2.35
wl = T.box("bwall", (8, .15, 6), (0, YS + .30, 2.5), T.toon("pc_wall2", "#2a93a8", shadow=SH))
o = T.box("screen", (2.5, .04, 2.5), (0, YS, 1.72), T.toon("pc_scr", "#ffffff", tex=tex("pc_scr", (1000, 1000), _scr), ao=False)); uvplane(o)
for s in (-1, 1): T.box(f"sf{s}", (.10, .10, 2.7), (s * 1.30, YS - .02, 1.72), GOLDW)
T.box("sfb", (2.7, .10, .10), (0, YS - .02, .42), GOLDW); T.box("sft", (2.7, .10, .10), (0, YS - .02, 3.02), GOLDW)
drape("dl", -2.6, -1.02, YS - .28, -.05, 3.9, 7); drape("dr", 1.02, 2.6, YS - .28, -.05, 3.9, 7); valance("va", -2.4, 2.4, YS - .42, 3.75, .75, 6)
for s in (-1, 1):
    x = s * 1.18; o = _cyl(f"post{s}", .045, 1.10, (x, 1.42, .55), sf(("pblue", "pred")[s > 0], ("#2f6fd0", "#e2332f")[s > 0]), c=W); T.ell(f"knob{s}", (.07,) * 3, (x, 1.42, 1.13), GOLDW, c=W, seg=18, rings=10)
for z, c in ((.38, "#e2332f"), (.66, "#fffaf0"), (.94, "#2f6fd0")):
    m = T.toon("pc_rope" + c[1:], c, shadow=SH); rod(f"rb{z}", (-1.18, 1.42, z), (1.18, 1.42, z), .020, m)
    for s in (-1, 1): rod(f"rs{z}{s}", (s * 1.18, 1.42, z), (s * 1.30, -.95, z), .020, m)
finish_uv()
for o_ in bpy.data.objects:
    if o_.name.startswith(("va", "dl", "dr", "rs")): o_.visible_shadow = False
# ---------------- cast
O = Act(Char("ow", shirt="#3b3f7a", hair="#3a2a24", hair_style="none", moustache=True), 4); top_hat(O.ch, "#3b2f52", "#ffc23a"); tie(O.ch, "#e2332f", bow=True)
def glove(name, r, col, par):
    g = _em(name); m = sf("gl" + col[1:], col, gloss=.6); b = T.mesh_obj(name + "m", T.bm_sphere(1, 24, 16), m, "noline"); b.scale = (r, r * 1.12, r)
    for q in b.data.vertices: pass
    bm = T.bm_sphere(r, 24, 16); b.scale = (1, 1, 1); bm.to_mesh(b.data); b.data.materials.append(m) if not b.data.materials else None
    for p in b.data.polygons: p.use_smooth = True
    th = T.mesh_obj(name + "t", T.bm_sphere(r * .42, 16, 10), m, "noline"); th.location = (0, -r * .45, r * .78); c = torus(name + "c", r * .62, r * .20, (0, r * .85, 0), (math.pi / 2, 0, 0), WHT, c="noline", seg=24, rs=8)
    for q in (b, th, c): q.parent = g; _hull(q, .008, taper=.2)
    g.parent = par; return g
OG = {s: glove("og" + s, .088, "#2f7fe0", O.ch.root) for s in "LR"}
# the champion: a bucket with a face, arms and legs
P0 = _em("pop"); BD = _em("popb"); BD.parent = P0; ZB = .30; H = .80; R0, R1 = .265, .375
bo = bucket("pb", R0, R1, H, 60, .013, 12); bo.parent = BD; mo = mound("pm", .36, .20, .074, 7, .009); mo.parent = BD; mo.location = (0, 0, H - .03)
def front(z): return R0 + (R1 - R0) * z / H
def oval(name, rx, rz, zc, off, mat, uv=False, n=56):
    bm = bmesh.new(); L = bm.loops.layers.uv.new(); G = {}
    for j in range(9):
        for i in range(n): a = math.tau * i / n; q = j / 8; x, z = rx * q * math.cos(a), zc + rz * q * math.sin(a); R = front(z); b = x / R; G[j, i] = bm.verts.new(((R + off) * math.sin(b), -(R + off) * math.cos(b), z))
    for j in range(8):
        for i in range(n):
            ks = ((j, i), (j, (i + 1) % n), (j + 1, (i + 1) % n), (j + 1, i)); vs = [G[k] for k in ks]
            if j == 0: vs = vs[1:]; ks = ks[1:]
            if j == 0: vs = [G[0, 0], G[1, (i + 1) % n], G[1, i]]; ks = ((0, 0), (1, (i + 1) % n), (1, i))
            fc = bm.faces.new(vs)
            for lp, (jj, ii) in zip(fc.loops, ks): q = jj / 8; a = math.tau * ii / n; lp[L].uv = (.5 + .5 * q * math.cos(a) * .92, .5 + .5 * q * math.sin(a) * .92)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, mat, "noline"); o.parent = BD; o.visible_shadow = False; return o
oval("lab_i", .262, .262, .43, .004, INKT); oval("lab", .248, .248, .43, .009, soft("pc_label", "#fff6dc", shade=(.88, .80, .84), lo=0., hi=1.2)); FM = T.decal_mat("pc_face", os.path.join(FACES, "smug_0_1.png")); oval("pface", .248, .248, .43, .014, FM)
def pface(e, b=0, l=0): FM.node_tree.nodes["face"].image = bpy.data.images.load(os.path.join(FACES, f"{e}_{b}_{l + 1}.png"), check_existing=True)
def unit(n):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=1, radius2=1, depth=1); o = T.mesh_obj(n, bm, INKT, "noline"); o.parent = P0; return o
SEG = {k: unit("pl_" + k) for k in ("uL", "fL", "uR", "fR", "tL", "sL", "tR", "sR")}; JN = {}
for k in ("eL", "eR", "kL", "kR"): JN[k] = T.mesh_obj("pj" + k, T.bm_sphere(.019, 12, 8), INKT, "noline"); JN[k].parent = P0
FT = {}
for s in "LR": FT[s] = T.ell("pf" + s, (.05, .085, .035), (0, 0, 0), INKT, c="noline", seg=18, rings=10); FT[s].parent = P0
PG = {s: glove("pg" + s, .125, "#e2332f", P0) for s in "LR"}
PX = V((.37, .10, 0)); PYAW = D2(-40)
def ploc(p): return Matrix.Rotation(-PYAW, 3, "Z") @ (V(p) - PX)
def aim_glove(g, p, frm, extra=0):
    """cuff back toward the elbow"""
    d = (V(p) - V(frm)).normalized(); g.location = p; g.rotation_mode = "QUATERNION"; g.rotation_quaternion = V((0, -1, 0)).rotation_difference(d)
def champ(f, gl, gr, tilt=(0, 0), sq=1.0, hop=0.0):
    P0.location = PX; P0.rotation_euler = (0, 0, PYAW); BD.location = (0, 0, ZB + hop); BD.rotation_euler = (tilt[0], tilt[1], 0); BD.scale = (sq ** -.5, sq ** -.5, sq); bpy.context.view_layer.update()
    inv = P0.matrix_world.inverted()
    for s, sx, t in (("L", 1, gl), ("R", -1, gr)):
        sh = inv @ (BD.matrix_world @ V((sx * front(.5) * .97, -.02, .52))); e, h = Char.ik(sh, t, .235, .235, sh + V((sx * .35, .1, -.35))); T.stick(SEG["u" + s], sh, e, .019); T.stick(SEG["f" + s], e, h, .019); JN["e" + s].location = e; aim_glove(PG[s], h, e)
        hp_ = inv @ (BD.matrix_world @ V((sx * .13, 0, .02))); ft = V((sx * .17, 0, .03)); k, t2 = Char.ik(hp_, ft, .165, .165, hp_ + V((sx * .2, -.5, -.1))); T.stick(SEG["t" + s], hp_, k, .019); T.stick(SEG["s" + s], k, t2, .019); JN["k" + s].location = k; FT[s].location = ft + V((0, -.03, .0)); FT[s].rotation_euler = (0, 0, sx * .3)
# the crowd in the pit
CR = [Act(Char("ca", shirt="#ff9a2e", hair="#8a4a2a", scale=.74), 2), Act(Char("cb", shirt="#4fb05a", hair="#2b2430", scale=.74), 13), Act(Char("cc", shirt="#e2466a", hair="#d9a03a", scale=.74), 29)]
CX = ((-.50, -1.55), (.0, -1.62), (.50, -1.55))
FLY = [kernels(f"fl{i}", [((0, 0, 0), .050, 90 + i)], .008) for i in range(22)]; STARS = [star(f"st{i}", "#ffe04a") for i in range(5)]; BAM = [star(f"bm{i}", c) for i, c in enumerate(("#ff8a2b", "#fff6c8"))]
for o in STARS + BAM: _hull(o, .10, taper=0.); o.visible_shadow = False
def bump(f, c, w): return ss(1 - abs(f - c) / w)
def k1(f, *ks, e=ss):
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]: u = e((f - a[0]) / (b[0] - a[0])); return a[1].lerp(b[1], u) if isinstance(a[1], V) else lerp(a[1], b[1], u)
    return ks[-1][1]
def owner(f):
    X0, Y0 = -.52, .02; G = lambda s, d: V((s * .15, -.19 - .04 * d, .80 + .03 * d)); w = math.sin(f * .55)
    if f < HIT:
        go = ss((f - JAB + 7) / 6) * (1 - ss((f - JAB - 8) / 9)); hop = .045 * abs(math.sin(f * .30)) * (1 - go) * (f < JAB + 12); shake = .012 * math.sin(f * 2.4) * (f > JAB + 12)
        O.at(X0 + .13 * go + shake, Y0 - .02 * go, 58); jab = k1(f, (JAB - 9, 0.), (JAB - 4, -.6), (JAB, 1.), (JAB + 5, 1.), (JAB + 12, 0.)); aL, aR = G(1, w), G(-1, -w) + V((.10 * max(0, jab), -.13 * jab, .02 * jab))
        if f > JAB + 12: q = ss((f - JAB - 12) / 6); aL, aR = aL.lerp(V((.20, -.16, 1.06)), q), aR.lerp(V((-.20, -.20, .98)), q)
        ex = "smug" if f < JAB - 8 else "angry" if f < JAB + 5 else "confused" if f < JAB + 13 else "pt_scream"
        st = .10 * go; O.pose(f, ex, armL=tuple(aL), armR=tuple(aR), legs=((.09, -.05 - st, hop), (-.09, .07, hop)), bob=hop - .02 * go, lean=.10 + .22 * go - .22 * ss((f - WIND) / 7), head_tilt=.05 * w, head_nod=-.05, nb=ex == "pt_scream", arm_space="root"); O.ch.root.rotation_euler.x = 0
    else:
        u = min(1, (f - HIT) / (LANDS - HIT)); n = f - LANDS; e = eo(u, 1.6); b = .05 * math.exp(-max(0, n) / 3) * abs(math.sin(n * .7)) if n >= 0 else 0
        x, y = lerp(X0, -.42, e) + .09 * math.sin(math.pi * u), lerp(Y0, .50, e); z = -.43 * ss(u) + .34 * math.sin(math.pi * u) ** .9 * (u < 1) + b; O.at(x, y, lerp(58, 24, e), z); fl = math.sin(math.pi * min(1, u))
        sw = .10 * math.sin(n * .28) * (n > 0); O.pose(f, "pt_scream" if n < 0 else "ck_dizzy", nb=True, breathe=False, armL=tuple(V((.25, -.05, .52)).lerp(V((.34, -.12, 1.05)), fl)), armR=tuple(V((-.25, -.05, .52)).lerp(V((-.34, -.12, 1.05)), fl)),
            legs=tuple(tuple(V((c * .09, -.05 * c, .02)).lerp(V((c * .13, -.56, .455)).lerp(V((c * .15, -.36, .46 + .04 * c)), fl), ss(u * 2.2))) for c in (1, -1)), lean=-.10 - .30 * fl, head_tilt=sw, head_nod=.10 * math.cos(n * .28) * (n > 0) - .25 * fl, squash=1 - .16 * math.exp(-max(0, n) / 2.5) * (n >= 0))
        O.ch.root.rotation_euler.x = -.25 * fl
    for s in "LR": h = O.ch.hand[s].location; aim_glove(OG[s], h, O.ch.joint["elbow" + s].location)
    bpy.context.view_layer.update()
SHAKE, SAVE = 1150, 1181
def friends(f):
    """the two shake gloves, then cheer together"""
    w = math.sin(f * .33); go = ss((f - 1137) / 10); up = ss((f - SAVE + 5) / 7); hp = .06 * abs(math.sin((f - SAVE) * .30)) * (f > SAVE); X0, Y0 = -.50, .02
    sh = .035 * math.sin((f - SHAKE) * .62) * ss((f - SHAKE) / 4) * (1 - up); mid = V((-.13, -.24, .84 + sh)); top_ = V((-.22, -.16, 1.17 + .7 * hp)); m = mid.lerp(top_, up)
    O.at(X0, Y0, 58 - 34 * up, hp); aL = V((X0 + .10, Y0 - .19, .66)).lerp(m, go); aR = V((X0 - .16, Y0 - .12, .60)).lerp(V((X0 - .27, Y0 - .10, 1.14 + hp)), up)
    O.pose(f, "bs_beg" if f < SHAKE - 4 else "smile" if f < SHAKE + 12 else "grin" if f < SAVE - 2 else "laugh", nb=True, armL=aL, armR=aR, lean=.08 * go * (1 - up), head_tilt=.05 * w, head_nod=.10 * (1 - go)); O.ch.root.rotation_euler.x = 0
    for s in "LR": aim_glove(OG[s], O.ch.hand[s].location, O.ch.joint["elbow" + s].location)
    bpy.context.view_layer.update(); gr = V((-.34, -.27, .84)).lerp(ploc(m + V((.17, .01, .0))), go); gl = V((.36, -.24, .80 + .02 * w)).lerp(V((.44, -.06, 1.30 + .05 * w)), up)
    champ(f, gl, gr, (.03 * w * up, .03 * math.sin(f * .16)), 1 + .012 * w, hp); pface("skeptical" if f < SHAKE - 6 else "smile" if f < SHAKE + 10 else "grin" if f < SAVE - 2 else "laugh", 0, -1 if f < SHAKE - 6 else 0); tp = BD.matrix_world @ V((0, 0, H + .10))
    for i, o in enumerate(FLY):
        r = random.Random(i + 9); a = i * 2.4; o.scale = (0,) * 3; t = f - SAVE - (i % 2) * 7; vz = .080 + .06 * r.random(); v = .012 + .024 * r.random(); g = .0060
        if t > 0:
            tl = (vz + math.sqrt(vz * vz + 2 * g * tp.z)) / g; tt = min(t, tl); o.location = V((tp.x - .2 + v * 1.4 * math.cos(a) * tt, tp.y + v * .7 * math.sin(a) * tt - .1, max(.05, tp.z + vz * tt - g * tt * tt / 2))); o.scale = (1,) * 3; o.rotation_euler = (tt * .25 + i, tt * .2, i)
    for i, o in enumerate(BAM): q = (f >= SAVE) * (1 - ss((f - SAVE - 3 + i) / 6)) * min(1, (f - SAVE + 1.6) / 2.5); o.scale = ((.30 - .11 * i) * q,) * 3; o.location = V((-.20, -.42 - .05 * i, 1.24)); o.rotation_euler = (0, .4 + .3 * i, 0)
    for i, o in enumerate(STARS): u = (f - SAVE - 3 - i) / 16; o.scale = (.085 * math.sin(math.pi * max(0, min(1, u))),) * 3; o.location = V((-.85 + .42 * i, .3, 1.75 + .16 * (i % 2))); o.rotation_euler = (0, u + i, 0)
    crowd(f, SAVE); fk = lambda: V((0, -.1, 1.0)); cams(f, [(1127, 0, 1174, (-.40, -4.05, 1.25), (-.02, .1, .90), 44, (-.10, -3.80, 1.20), (-.02, .1, .92), 44, -1.2, 4.0, fk, .1), (1170, 14, 1208, (.10, -4.35, 1.30), (-.02, .1, 1.02), 45, (.35, -4.65, 1.38), (-.02, .1, 1.04), 45, 1.4, 4.0, fk, .1)])
def crowd(f, t0):
    for i, (a, (x, y)) in enumerate(zip(CR, CX)):
        up = ss((f - t0 - i) / 5); jp = .05 * abs(math.sin((f + 5 * i) * .3)) * (.3 + .7 * up); a.at(x, y, 180 + (14, 0, -14)[i], -.86); ar = lerp(.70, 1.42, up); a.pose(f, "happy", armL=(.26, -.06, ar), armR=(-.26, -.06, ar), bob=jp, head_tilt=.05 * math.sin(f * .2 + i * 2))
def anim(f):
    if f > 1000: return friends(f)
    owner(f); j = f - JAB; h = f - HIT; w = math.sin(f * .33)
    gl, gr = V((.34, -.30, .82 + .02 * w)), V((-.33, -.25, .90 - .02 * w))
    hitp = ploc((-.40, -.10, 1.10)); back = V((-.46, .10, .60))
    gr = k1(f, (WIND, gr), (HIT - 4, back), (HIT, hitp), (HIT + 4, hitp + V((-.02, 0, .10))), (HIT + 15, V((-.44, -.06, 1.30)))); gl = k1(f, (HIT + 4, gl), (HIT + 15, V((.44, -.06, 1.30))))
    if f > HIT + 15: d = .05 * math.sin((f - HIT - 15) * .55); gl = gl + V((0, 0, d)); gr = gr + V((0, 0, d))
    dent = math.exp(-max(0, j) / 4) * math.cos(j * .9) * (j >= 0); win = ss((f - HIT - 8) / 8); wind = ss((f - WIND) / 6) * (1 - ss((f - HIT + 3) / 3)); punch = ss((f - HIT + 3) / 3) * (1 - ss((f - HIT - 5) / 8)); hop = .06 * abs(math.sin((f - HIT - 8) * .30)) * win
    champ(f, gl, gr, (.02 * w + .10 * punch - .06 * wind, -.05 * dent + .03 * math.sin(f * .16) + .10 * wind - .13 * punch), 1 + .012 * w - .07 * dent - .06 * wind + .07 * punch, hop)
    e = "skeptical" if f < JAB else "bored" if f < WIND - 2 else "angry" if f < HIT + 6 else "laugh"; pface(e, 1 if e in ("skeptical", "bored") and f % 41 in (0, 1, 2) else 0, -1 if e != "laugh" else 0)
    # popcorn flies out at the punch and again when it cheers
    top = BD.matrix_world @ V((0, 0, H + .10))
    for i, o in enumerate(FLY):
        r = random.Random(i + 5); a = i * 2.4; o.scale = (0,) * 3; t0 = HIT - 1 if i < 12 else HIT + 9 + (i % 5); t = f - t0; vz = .070 + .05 * r.random(); v = .010 + .020 * r.random(); g = .0060
        if t > 0:
            z = top.z + .05 + vz * t - g * t * t / 2; p = V((top.x + v * 1.2 * math.cos(a) * t, top.y + v * .7 * math.sin(a) * t, z)); gone = (p - top).xy.length < .30 and z < top.z and vz < g * t
            if z < .05: tl = (vz + math.sqrt(vz * vz + 2 * g * (top.z + .0))) / g; p = V((top.x + v * 1.2 * math.cos(a) * tl, top.y + v * .7 * math.sin(a) * tl, .05)); t = tl
            if not gone: o.location = p; o.scale = (1,) * 3; o.rotation_euler = (t * .25 + i, t * .2, i)
    for i, o in enumerate(BAM):
        q = 0
        for c, k in ((JAB, .55), (HIT, 1.0)): q = max(q, k * (f >= c) * (1 - ss((f - c - 2 + i) / 5)) * min(1, (f - c + 1.6) / 2.5))
        o.scale = ((.30 - .11 * i) * q,) * 3; o.location = V((-.02, -.36 - .05 * i, .84)) if f < HIT else V((-.30, -.42 - .05 * i, 1.10)); o.rotation_euler = (0, .4 + .3 * i, 0)
    c = head(O); n = f - LANDS
    for i, o in enumerate(STARS): a = math.tau * i / 5 + n * .16; q = ss(n / 5); o.scale = (.070 * q,) * 3; o.location = c + V((.40 * math.cos(a), .34 * math.sin(a), .13 + .02 * math.sin(a * 2))); o.rotation_euler = (0, a, 0)
    for i, (a, (x, y)) in enumerate(zip(CR, CX)):
        up = ss((f - HIT - i) / 5); jp = .05 * abs(math.sin((f + 5 * i) * .3)) * (.3 + .7 * up); a.at(x, y, 180 + (14, 0, -14)[i], -.86); ar = lerp(.70, 1.42, up); a.pose(f, "happy", armL=(.26, -.06, ar), armR=(-.26, -.06, ar), bob=jp, head_tilt=.05 * math.sin(f * .2 + i * 2))
    fk = lambda: V((0, -.1, 1.0))
    cams(f, [(F0, 0, HIT - 4, (.42, -4.35, 1.42), (.0, .1, .86), 44, (.16, -3.92, 1.34), (.0, .1, .86), 44, 1.2, 4.0, fk, .1), (HIT - 6, 14, F1, (-.26, -4.36, 1.36), (-.06, .15, .88), 44, (-.40, -4.12, 1.32), (-.02, .15, .88), 44, -1.6, 4.0, fk, .1)])
KICKS += [(JAB, .35), (HIT, 1.0), (LANDS, .5), (1181, .8)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim)
