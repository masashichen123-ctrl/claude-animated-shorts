# The giant red heel on the party stage. 0-129 "High heels were made for MEN! And not for parties. For HORSES!"   1281-1298 "Because..." (runs back into frame 0)
import os; os.environ["BLIGHT"] = "party"
from hkit import *; from hkit import _em, _hull, _cyl
MEN, PART, PUSH, HRS = 33, 74, 92, 99
# ---------------- set
YB = 2.9
def dance(d, S):
    n = 6; w = S[0] / n; C_ = ("#e23f9a", "#7a3fe0", "#2fa8e8", "#ffb52e", "#b03fd8", "#3f6fe8")
    for i in range(n):
        for j in range(n): x, y = i * w, j * w; d.rectangle((x, y, x + w, y + w), fill=C_[(i * 2 + j * 3) % 6]); d.rectangle((x, y, x + w, y + w), outline="#2a1450", width=9); d.line((x + 26, y + 24, x + w * .45, y + 24), fill="#ffe0f8", width=9)
def wall(d, S):
    grad(d, S, "#3a1f8a", "#6a2fb0", "#a03fb8"); w, h = S; r = random.Random(3)
    for i in range(26): x, y, q = r.uniform(.03, .97) * w, r.uniform(.03, .97) * h, r.choice((7, 10, 15)); d.polygon([(x + (q if k % 2 == 0 else q * .35) * math.sin(k * math.pi / 4), y + (q if k % 2 == 0 else q * .35) * math.cos(k * math.pi / 4)) for k in range(8)], fill="#ffd6f4")
wb("floor", 12, 9, .1, (0, -.6, -.05), ht_("sh_fl", tex("hh_sh_fl", (1200, 1200), dance)), 4.2, c="noline"); w_ = T.box("wall", (11, .1, 6.4), (0, YB + .5, 3.0), T.toon("hh_shwall", "#ffffff", tex=tex("hh_sh_wall", (1100, 700), wall), ao=False), c="noline"); uvplane(w_)
CUR = hm("curt", "#e8246a", shade=(.62, .40, .66)); curtain("cl", -5.2, -1.55, YB, -.02, 5.6, 9, CUR); curtain("cr", 1.55, 5.2, YB, -.02, 5.6, 9, CUR)
for i in range(5):                       # swags along the top
    x0 = -3.6 + 1.44 * i; G = [[V((x0 + 1.44 * k / 16, YB - .22 - .12 * math.sin(math.pi * k / 16) - .03 * v, 4.55 - v * (.18 + .55 * math.sin(math.pi * k / 16)))) for k in range(17)] for v in (0, .3, .6, .86, 1)]; o = grid_obj(f"sw{i}", G, [CUR, GOLDM], ol=.012)
    for p in o.data.polygons: p.material_index = int(p.index // 16 == 3)
    o.visible_shadow = False
hb("bar", 8, .16, .16, (0, YB - .22, 4.62), GOLDM, .03, .012)
LAM = []
for i in range(15): x = -2.8 + .4 * i; LAM.append(bulb(f"tb{i}", (x, YB - .36, 4.62), .055))
for s in (-1, 1):                        # tall light columns
    hb(f"lc{s}", .30, .24, 3.1, (s * 1.78, YB - .42, 1.56), hm("colu", "#5a2fc0"), .03, .012); [LAM.append(bulb(f"lb{s}{i}", (s * 1.78, YB - .58, .35 + .34 * i), .062)) for i in range(9)]
PH = .30; lth("pod", [(0, 0), (1.72, 0), (1.72, .13), (0, .13)], hm("pod1", "#ffc62e", gloss=.3), (0, .15, 0), .014, None, 72, False); lth("pod2", [(0, .12), (1.50, .12), (1.50, PH), (0, PH)], hm("pod2", "#8a3fe8"), (0, .15, 0), .014, None, 72, False); lth("pod3", [(1.44, PH - .01), (1.44, PH + .012), (1.36, PH + .012), (1.36, PH - .01)], hm("pod1", "#ffc62e"), (0, .15, 0), .006, None, 72, False)
for i in range(30): a = math.tau * (i + .5) / 30; LAM.append(bulb(f"pb{i}", (1.55 * math.cos(a), .15 + 1.55 * math.sin(a), .215), .040)) if math.sin(a) < .35 else None
finish_uv()
# ---------------- the shoe, the little captain, the disco ball, the horse
YAW = 62; SHX, SHY = .06, .16; S1 = Shoe("big", 2.30, .40, ol=.017); S1.put((SHX, SHY, PH), YAW)
C_ = scaled(count(shoes=False), 1.04); H = Horse(saddle=False); ST = stars(9); PF = puffs(5)
BALL = _em("ball"); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=22, v_segments=13, radius=.31); r_ = random.Random(5); DM = [hm("db" + str(i), c, shade=(.62, .58, .84)) for i, c in enumerate(("#dfe8fa", "#a9b8e8", "#ffffff", "#ff9ad8", "#8ad8ff", "#c8a8ff"))]
for q in sorted(bm.faces, key=lambda q: (round(q.calc_center_median().z, 3), round(math.atan2(q.calc_center_median().y, q.calc_center_median().x), 3))):   # sorted: blender hands the faces out in another order in every run
    q.material_index = r_.choice((0, 0, 1, 1, 2, 2, 3, 4, 5))
o = T.mesh_obj("dball", bm, DM, "noline", smooth=False); A(BALL, o, .014); lth("dcap", [(0, .27), (.075, .27), (.075, .36), (0, .36)], GOLDM, (0, 0, 0), .008, BALL, 20); _s = hrod("dstr", V((0, 0, .35)), V((0, 0, 4.2)), .010, INKT, 0, BALL); [setattr(q, 'visible_shadow', False) for q in bpy.data.objects if q.name.startswith('dstr')]
DOT = []
for i in range(16): q = T.ell(f"dot{i}", (1, .004, 1), (0, 0, 0), T.flat(f"hh_dot{i % 4}", ("#fff2a8", "#8ae8ff", "#ffa8e8", "#c8ffb0")[i % 4], 1., .75), c="noline", seg=20, rings=8); q.visible_shadow = False; DOT.append(q)
PATH = [(-19, (1.30, -5.55, 1.75), (.10, 0, 1.30), 45), (0, (.72, -5.25, 1.62), (.04, 0, 1.36), 45), (34, (.30, -5.20, 1.52), (.09, 0, 1.42), 45), (74, (-.12, -5.20, 1.60), (.08, 0, 1.46), 45), (100, (.02, -5.15, 1.62), (.12, 0, 1.52), 45), (131, (.34, -4.70, 1.66), (.20, 0, 1.62), 45)]
def anim(f):
    g = f - 1299 if f > 1000 else f; w = math.sin(g * .33); [show(o, 0) for o in (*ST, *PF, *DOT)]
    for i, b in enumerate(LAM): lit(b, (i + (g + 1200) // 6) % 3 != 0)
    # the shoe rocks a little, like a boat; a jump on MEN
    hopz = .10 * math.sin(math.pi * clamp((g - MEN + 5) / 9)) if MEN - 5 <= g < MEN + 5 else 0; rk = .020 * math.sin(g * .11); S1.r.rotation_euler = (0, rk, D2(YAW)); S1.r.location = (SHX, SHY, PH + .004)
    q = V(S1.pt(.735, 0, 1)) * 2.30; p = S1.r.location + Euler((0, rk, D2(YAW))).to_matrix() @ q; j = hop(g, 107, .09, 11) + hop(g, 118, .07, 11)
    # ---- the horse: comes from the right on HORSES
    e = ss((g - 90) / 11) if g > 40 else 1 - ss((g + 18) / 15); hx = lerp(4.9, 2.12, e) - .06 * math.exp(-max(0, g - HRS) / 5) * math.sin(max(0, g - HRS) * .7) * (g > 40); nd = .10 * math.sin((g - HRS) * .38) * ss((g - HRS - 4) / 6)
    H.r.scale = (1.5,) * 3; H.at(hx, 1.98, -90 + 5 * e); H.stand(g); vis(H.r, e > .002); H.head(D2(58) * ss((g - 94) / 8) if g > 40 else D2(50), .06 + nd, .09 * math.sin((g - HRS) * .19) * e); H.expr("grin" if (g < 116 or g > 125) else "laugh", (-.55 if g > 112 else .1, .1), -.35, .0 if g < 116 else 0, f=g)
    # ---- the disco ball: drops on "parties", is pushed off on "For"
    dz = eo((g - PART + 9) / 9, 2) if g < PART else 1 + .07 * math.exp(-(g - PART) / 5) * math.sin((g - PART) * .8); bx, by = .39, .25; sw = 0
    if g >= PUSH: u = (g - PUSH) / 10; sw = -1.05 * ss(u) if u < 1 else -1.05
    PV = V((bx, by, 6.0)); BALL.rotation_euler = (0, sw, 0); L_ = 3.98; zz = lerp(4.9, 2.02, dz) if g > 40 else 4.9; top = V((bx, by, zz + 4.2)); BALL.location = top + Matrix.Rotation(sw, 3, "Y") @ V((0, 0, -4.2)); vis(BALL, PART - 10 < g < PUSH + 14); o.rotation_euler = (0, 0, g * .10)
    k = ss((g - PART + 2) / 5) * (1 - ss((g - PUSH) / 7))
    if k > 0:
        for i, d in enumerate(DOT): a = i * 2.4 + g * .035; d.location = (1.5 * math.cos(a) * (.55 + .5 * ((i * 7) % 5) / 5), YB + .30, 2.75 + 1.25 * math.sin(a * 1.0 + i) ); s = .11 * k * (1 + .25 * math.sin(g * .3 + i)); d.scale = (s, 1, s)
    # ---- the captain
    C_.at(p.x, p.y, 14 + 10 * ss((g - 92) / 6) * (g > 40) + 10 * bump(g, 74, 14), p.z + hopz + j); hip = (-.205, -.07, .63); up = (.36, -.13, 1.02 + .02 * w); A_ = dict(armL=up, armR=hip, poles={"R": (-1.2, .15, .1)})
    if g < 44:
        m = ss((g - MEN + 4) / 4) * (1 - ss((g - 44) / 5)); ex = "smug" if g < MEN - 3 else "dl_joy"; A_["armL"] = key(g, (0, V(up)), (10, V((.30, -.18, .92))), (22, V((.36, -.12, 1.04))), (MEN - 3, V((.20, -.20, .70))), (MEN, V((.34, -.06, 1.30)))); A_["armR"] = key(g, (MEN - 4, V(hip)), (MEN, V((-.34, -.06, 1.30)))); A_["armL"], A_["armR"] = tuple(A_["armL"]), tuple(A_["armR"]); A_["poles"] = {"R": (-1.2, .15, .1)} if g < MEN - 3 else None
    elif g < 72:                         # "And not for": wags a finger
        t = ss((g - 44) / 6); fg = V((.24 + .06 * math.sin(g * .75), -.24, .90)); A_ = dict(armL=tuple(V((.34, -.06, 1.30)).lerp(fg, t)), armR=tuple(V((-.34, -.06, 1.30)).lerp(V((-.205, -.07, .63)), t)), poles={"R": (-1.2, .15, .1)} if t > .5 else None); ex = "skeptical"
    elif g < PUSH + 8:                   # the ball; he looks at it, then shoves it off
        t = ss((g - PUSH + 7) / 4); s = ss((g - PUSH + 2) / 4); a = V((.20, -.14, .70)).lerp(V((.16, -.22, .92)), t).lerp(V((.44, -.10, 1.04)), s); A_ = dict(armL=tuple(a), armR=hip, poles={"R": (-1.2, .15, .1)}); ex = "pt_huh" if g < 84 else "angry" if g < PUSH else "ck_strain"
    else:                                # HORSES!
        t = ss((g - PUSH - 5) / 6); A_ = dict(armL=tuple(V((.44, -.10, 1.04)).lerp(V((.38, -.10, .98 + .03 * math.sin(g * .5))), t)), armR=tuple(V(hip).lerp(V((-.30, -.08, 1.14 + .03 * math.sin(g * .5 + 1))), t)), poles=None); ex = "shock" if g < 108 else "dl_joy"
    lk = dict(head_yaw=.50 * ss((g - 72) / 5) * (1 - ss((g - PUSH - 1) / 5)) + .45 * ss((g - PUSH - 3) / 6), head_nod=-.05 - .10 * bump(g, 76, 8)) if g > 60 else dict(head_yaw=.0, head_nod=-.05 * bump(g, MEN, 10))
    if g < 0: ex = "smug"
    C_.pose(g, ex, nb=True, head_tilt=.05 * math.sin(g * .17), squash=1 + .05 * bump(g, MEN, 5) - .05 * bump(g, MEN + 5, 4), lean=.05 * bump(g, 56, 12), **lk, **A_)
    burst(ST, g, MEN, head(C_) + V((0, .10, .05)), .42, .80, .085, 17)
    fk = V((0, 0, 1.4)); glide(g, PATH, 0, 9, fk)
KICKS += [(MEN + 1, .6), (HRS + 1, .7)]
if __name__ == "__main__": run2(anim)
