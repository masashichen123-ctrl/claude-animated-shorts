# The picture palace. 137-270 "Early theaters wanted to be fancy. Thick carpets, silent films, and no crunching."   553-639 "Then movies got sound. Now nobody could hear you chew."
import os; os.environ["BLIGHT"] = "interior"
from pc2 import *; from pc2 import _em, _hull, _cyl
C2, C3, C4 = 189, 222, 243            # thick carpets / silent films / no crunching
NO = 247; TURN = 253; SND = 553; C6 = 593; PLOP = 200
# ---------------- set
WALLP = T.toon("pa_wall", "#ffffff", tex=P.planks("pa_wallp", "#1f8f86", "#156a66", 6, knots=False, nails=False, grain=.2, size=512), shadow=SH); DADO = T.toon("pa_dado", "#5b2a6b", shadow=SH); FLR = T.toon("pa_floor", "#6b2f58", shadow=SH); CRP = sf("carpet", "#e0303a"); CRPT = T.toon("pa_carp", "#c2263a", shadow=SH)
YB = 3.0; w_ = T.box("bwall", (9, .15, 6), (0, YB + .3, 2.8), WALLP); T.uv_box(w_, 1.5); T.box("floor", (9, 9, .1), (0, -1.2, -.05), FLR); T.box("stage", (6, .9, .52), (0, YB - .1, .26), DADO); T.box("staget", (6, .98, .07), (0, YB - .12, .53), GOLDW)
for i in range(11): bulb(f"fl{i}", (-1.5 + .3 * i, YB - .60, .60), .035)
SW, SHT, ZS = 2.05, 1.62, 1.72
FILM = {}
def film(d, S, k, i):
    w, h = S; d.rectangle((0, 0, w, h), fill="#d8d4c8"); d.ellipse((w * .08, -h * .10, w * .92, h * 1.10), fill="#f2efe2"); d.rectangle((0, h * .82, w, h), fill="#a8a49c"); I = "#2a2630"; a = i / 4 * math.tau
    if k == "silent":
        cx, cy = w * (.50 + .02 * math.sin(a)), h * .34; r = h * .15; bx, by = cx, h * .60
        d.line((bx, by + h * .10, bx - w * (.06 + .05 * math.sin(a)), h * .88), fill=I, width=16); d.line((bx, by + h * .10, bx + w * (.06 + .05 * math.sin(a)), h * .88), fill=I, width=16)
        for s in (-1, 1): e = (bx + s * w * .10, by - h * .05); q = (bx + s * w * .17, by - h * (.22 if (i + (s > 0) * 2) % 4 < 2 else -.04)); d.line((bx, by - h * .06, *e, *q), fill=I, width=15, joint="curve"); d.ellipse((q[0] - 15, q[1] - 15, q[0] + 15, q[1] + 15), fill=I)
        d.ellipse((bx - w * .055, by - h * .12, bx + w * .055, by + h * .14), fill="#77727c", outline=I, width=10); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill="#fdfbf2", outline=I, width=11)
        d.rectangle((cx - r * 1.25, cy - r * .86, cx + r * 1.25, cy - r * .64), fill=I); d.rectangle((cx - r * .80, cy - r * 1.75, cx + r * .80, cy - r * .74), fill=I)
        for s in (-1, 1): d.ellipse((cx + s * r * .40 - 11, cy - r * .20 - 14, cx + s * r * .40 + 11, cy - r * .20 + 14), fill=I)
        d.line((cx - r * .30, cy + r * .42, cx + r * .30, cy + r * .42), fill=I, width=12)
    else:
        op = (.55, 1., .75, .35)[i]; cx, cy = w * .5 + 8 * math.sin(a), h * .46; r = h * .29; d.ellipse((cx - r * .95, h * .70, cx + r * .95, h * 1.4), fill="#77727c", outline=I, width=13); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill="#fdfbf2", outline=I, width=14)
        d.pieslice((cx - r * 1.03, cy - r * 1.06, cx + r * 1.03, cy + r * .55), 188, 352, fill=I)
        for s in (-1, 1): d.arc((cx + s * r * .42 - 42, cy - r * .12 - 30, cx + s * r * .42 + 42, cy - r * .12 + 48), 195, 345, fill=I, width=15)
        d.ellipse((cx - r * .30, cy + r * (.46 - .30 * op), cx + r * .30, cy + r * (.46 + .34 * op)), fill=I); d.ellipse((cx - r * .18, cy + r * (.46 + .08 * op), cx + r * .18, cy + r * (.46 + .28 * op)), fill="#a89aa4")
        mx, my = cx + r * 1.02, cy + r * .72; d.line((mx, my, mx + r * .12, h), fill=I, width=16); d.ellipse((mx - r * .20, my - r * .34, mx + r * .20, my + r * .10), fill="#8f8a96", outline=I, width=11)
for k in ("silent", "sing"):
    for i in range(4): FILM[k, i] = tex(f"pa_{k}{i}", (1000, 790), lambda d, S, k=k, i=i: film(d, S, k, i))
SCR = picture("screen", FILM["silent", 0], SW, SHT, (0, YB - .02, ZS), c=W, d=.04); SIM = [n for n in SCR.data.materials[0].node_tree.nodes if n.bl_idname == "ShaderNodeTexImage"][0]
for s in (-1, 1): box(f"sf{s}", .12, .14, SHT + .24, (s * (SW / 2 + .06), YB - .05, ZS), GOLDW, .02, c=W); box(f"sft{s}", SW + .24, .14, .12, (0, YB - .05, ZS + s * (SHT / 2 + .06)), GOLDW, .02, c=W)
drape("dl", -2.9, -1.12, YB - .22, .55, 3.9, 8); drape("dr", 1.12, 2.9, YB - .22, .55, 3.9, 8); valance("va", -2.7, 2.7, YB - .36, 3.72, .74, 7)
for s in (-1, 1): sconce(f"sc{s}", s * 2.4, YB - .05, 2.1)
# the thick carpet: a slab covered with soft tufts
TH = .13; T.box("cslab", (1.30, 7.2, .05), (0, -.95, .025), CRPT)
def tufts():
    bm = bmesh.new(); r = random.Random(3); st = .098; nx = 12
    for j in range(74):
        for i in range(nx):
            x = (i - (nx - 1) / 2 + (.5 if j % 2 else 0) - .25) * st + r.uniform(-.01, .01); y = -4.45 + j * st + r.uniform(-.01, .01); q = st * r.uniform(.60, .72); b = T.bm_sphere(1, 8, 5); vm = {v: bm.verts.new((x + v.co.x * q, y + v.co.y * q, .035 + max(-.1, v.co.z) * TH * r.uniform(.72, .82))) for v in b.verts}
            for fc in b.faces: bm.faces.new([vm[v] for v in fc.verts]).smooth = True
            b.free()
    return T.mesh_obj("tufts", bm, CRP, "noline")
TF = tufts(); [T.box(f"cge{s}", (.07, 7.2, .10), (s * .67, -.95, .05), GOLDW) for s in (-1, 1)]
def seatb(name, x, y, w=.56):
    """seat seen from behind: it faces the screen"""
    box(name + "b", w - .03, .11, .60, (x, y - .24, .60), VELV, .045, c=W); box(name + "p", w - .18, .03, .40, (x, y - .30, .60), VELD, .012, c=W); box(name + "s", w - .08, .44, .13, (x, y, .275), VELV, .04, c=W); box(name + "f", w - .10, .38, .20, (x, y, .10), VELD, .01, c=W); box(name + "g", w - .10, .12, .05, (x, y - .24, .91), GOLDW, .015, c=W)
ROW = (1.45, .60); SX_ = (.98, 1.54); PP = []
for j, y in enumerate(ROW):
    for i, x in enumerate(SX_):
        for s in (-1, 1): seatb(f"s{j}{i}{s}", s * x, y); PP.append((s * x, y))
finish_uv()
# ---------------- cast and props
O = owner(); L = lady(); G = guest("gg", 12, "#3f8fe0", "#3a2a30"); HAIR = ("#3a2a30", "#e2b84a", "#8a4a2a", "#5a3a26", "#d9843a", "#2b2430", "#6a3a2a", "#b8763a"); SHR = ("#ff9a2e", "#4fb05a", "#b45ac0", "#2fb0a0", "#e2466a", "#ffc531", "#6a4fb0", "#4f8fe0")
AU = [Act(Char(f"au{i}", shirt=SHR[i], hair=HAIR[i]), 7 * i + 3) for i in range(8)]
BG = popbag("bg", 1.2); BG2 = popbag("bg2", 1.2); FIST = kernels("fist", [((-.02, 0, .02), .022, 1), ((.022, -.01, .022), .022, 2), ((0, -.015, .046), .022, 3)], .005); FL = Fly("fl", 24, .022, .005); ST = [star(f"st{i}", "#ffe04a") for i in range(7)]; [_hull(o, .10, taper=0.) for o in ST]
NT = [note(f"nt{i}", c) for i, c in enumerate(("#ffd021", "#ff5fa0", "#4fc3ff", "#7ae05a", "#ff8a2b", "#b98cff", "#ffd021", "#ff5fa0"))]
PF = puffs(6)
def aud(f, turn=0., ex="angry", hop=0.):
    for i, (a, (x, y)) in enumerate(zip(AU, PP)):
        q = ss(turn - .10 * (i % 4)); h = hop * abs(math.sin(f * .32 + i)); s = 1 if x > 0 else -1; a.at(x, y - .02, 180, -.18 + h); a.pose(f, ex if q > .4 else "smile", nb=q > .4, legs=((.09, -.27, .195 - h), (-.09, -.27, .195 - h)), armL=(.13, -.22, .62), armR=(-.13, -.22, .62), head_yaw=(math.pi - .15) * q * (1 if i % 2 else -1), head_tilt=.04 * math.sin(f * .1 + i * 2) + hop * .8 * math.sin(f * .25 + i))
def screen(f, k): SIM.image = bpy.data.images.load(FILM[k, (f // 5) % 4], check_existing=True)
def munch(a, bag, f, ph, ex=("happy", "grin"), side="R", per=26, z=0):
    """hold the bag in one hand and eat from it with the other"""
    s = 1 if side == "R" else -1; u = ((f + ph) % per) / per; dip = V((-s * .10, -.32, .93)); m = V((-s * .05, -.32, 1.02)); L_ = "L" if side == "R" else "R"
    h = dip.lerp(m, ss(u / .35)) if u < .5 else m.lerp(dip, ss((u - .5) / .3)); e = ex[(f + ph) // 5 % 2] if u > .42 or u < .2 else "bs_want"; return dict(expr=e, h=tuple(h), bite=u, hold=(s * .06, -.27, .74))
def anim(f):
    for o in [BG, BG2, FIST, *ST, *NT, *PF]: show(o, 0)
    FL.reset(); [a.hide() for a in (O, L, G)]; w = math.sin(f * .33); D_ = .075
    if f < C2:                             # "Early theaters wanted to be fancy."
        screen(f, "silent"); aud(f); sp = ss((f - 141) / 12); ta = ss((f - 168) / 8); bow = bump(f, 158, 9)
        O.at(0, -.55, 180 - 180 * sp, D_); O.pose(f, "smug" if f < 170 else "grin", nb=f >= 170, armL=tuple(V((.17, -.06, .60)).lerp(V((.40, -.10, 1.02 + .02 * w)), ta)), armR=tuple(V((-.17, -.06, .60)).lerp(V((-.12, -.24, .80)), bow).lerp(V((-.40, -.10, 1.02 - .02 * w)), ta)), lean=.30 * bow, head_nod=.20 * bow - .08 * ta, squash=1 + .05 * bump(f, 174, 5))
        for i, o in enumerate(ST): u = (f - 171 - i % 3) / 17; a = math.pi * (.08 + .84 * i / 6); q = math.sin(math.pi * min(1, max(0, u))); o.location = head(O) + V(((.46 + .22 * u) * math.cos(a), .02, (.52 + .24 * u) * math.sin(a) + .12)); show(o, .085 * q); o.rotation_euler = (0, u * 1.5 + i, 0)
        fk = lambda: head(O); cams(f, [(137, 0, C2, (.75, -6.6, 1.95), (0, .3, 1.52), 47, (-.12, -4.45, 1.20), (0, -.3, 1.02), 46, -1.6, 4.5, fk, .25)]); return
    if f < C3:                             # "Thick carpets,": he hops, and sinks in
        screen(f, "silent"); aud(f); k = PLOP; t = f - k; u = max(0, min(1, (f - k + 11) / 11)); jz = .26 * math.sin(math.pi * u) * (t < 0) if u > 0 else 0; sink = (-.13 + .03 * math.exp(-t / 5) * math.cos(t * .8)) if t >= 0 else 0; sway = .06 * math.sin(max(0, t) * .35) * (t > 0)
        O.at(0, -.9, 14, D_ + jz + sink); fly_ = jz / .26; O.pose(f, "grin" if f < k - 1 else "pt_huh" if f < k + 9 else "rm_adore", nb=True, armL=tuple(V((.22, -.06, .66)).lerp(V((.38, -.04, 1.06)), fly_)), armR=tuple(V((-.22, -.06, .66)).lerp(V((-.38, -.04, 1.06)), fly_)), legs=((.09, 0, .05 * fly_), (-.09, 0, .05 * fly_)), head_nod=.22 * ss((f - k) / 5) * (1 - ss((f - k - 9) / 6)), head_tilt=sway, squash=1 - .14 * math.exp(-max(0, t) / 3) * (t >= 0) + .05 * fly_)
        pose_puffs(PF, (0, -.95, .10), .34, (f - k) / 14, .05); fk = lambda: V((0, -1, .6)); cams(f, [(C2, 0, C3, (-.62, -4.7, .62), (0, -.7, .80), 46, (-.20, -4.3, .50), (0, -.7, .78), 46, 2.0, 3.6, fk, .1)]); return
    if f < C4:                             # "silent films,"
        screen(f, "silent"); aud(f); fk = lambda: V((0, YB, 1.7)); cams(f, [(C3, 0, C4, (.30, -3.6, 1.55), (.0, YB, 1.62), 44, (.0, -2.0, 1.50), (0, YB, 1.68), 44, 1.0, 6, fk, .1)]); return
    if f < 300:                            # "and no crunching."
        screen(f, "silent"); ar = ss((f - NO + 5) / 6); st = f > NO; aud(f, (f - TURN) / 6)
        LX, LY = .30, -.80; L.at(LX, LY, -6, D_); wig = .012 * math.sin(f * 2.2) * (f > TURN + 2); hh = key(f, (C4, V((-.12, -.32, .92))), (NO - 1, V((-.05, -.33, 1.03))), (TURN, V((-.10, -.36, .98))))
        L.pose(f, "bs_want" if not st else "pt_fear", nb=True, armL=(.06, -.27, .74), armR=(hh.x + wig, hh.y, hh.z), head_tilt=wig * 2, look=0 if not st else -1); hold(BG, L, "L", (0, -.05, -.09)); hold(FIST, L, "R", (0, -.01, .005))
        O.at(lerp(-1.25, -.36, eo(ar, 2)), -.86, lerp(80, 40, ar), D_); wag = .05 * math.sin(f * .8) * (f > NO + 3); O.pose(f, "angry", armL=tuple(V((.18, -.10, .60)).lerp(V((.22 + wag, -.36, 1.02)), ar)), armR=tuple(V((-.17, .02, .60)).lerp(V((-.20, -.03, .66)), ar)), lean=.10 * ar, head_tilt=.06 * w)
        FL.burst(f, NO, L.ch.hand_world("R") + V((0, -.02, .03)), range(5), v=.014, vz=.035, floor=.14, seed=3); fk = lambda: head(L); cams(f, [(C4, 0, 271, (.25, -5.0, 1.42), (0, -.6, 1.12), 45, (-.05, -4.45, 1.28), (0, -.6, 1.12), 45, -1.8, 4.5, fk, .3)]); return
    if f < C6:                             # "Then movies got sound."
        s0 = 573; on = f >= s0; screen(f, "sing" if on else "silent"); aud(f, 0, hop=.05 * ss((f - s0) / 4)); j = max(0, min(1, (f - s0) / 11)); jz = .24 * math.sin(math.pi * j); yw = 180 if f < s0 + 1 else lerp(180, 22, ss((f - s0) / 7))
        O.at(-.44, -.75, yw, D_ + jz); up = ss((f - s0) / 4); O.pose(f, "smug" if not on else "pt_scream" if f < s0 + 16 else "tn_awe", nb=True, armL=tuple(V((.18, -.02, .58)).lerp(V((.34, -.08, 1.08 + .02 * w)), up)), armR=tuple(V((-.18, -.02, .58)).lerp(V((-.34, -.08, 1.08 - .02 * w)), up)), legs=((.10, 0, .05 * (jz > .02)), (-.10, 0, .05 * (jz > .02))))
        for i, o in enumerate(NT):
            t = f - s0 - i * 3
            if t < 0: continue
            u = (t % 26) / 26; a = (-1) ** i * (.35 + .17 * (i // 2)); o.location = V((a * (.5 + 1.5 * u), YB - .3 - 3.1 * u, 1.75 + .30 * math.sin(i * 1.9) + .35 * u + .06 * math.sin(f * .4 + i))); show(o, 1.5 * min(1, u * 6, (1 - u) * 5)); o.rotation_euler = (0, .25 * math.sin(f * .3 + i), 0)
        fk = lambda: V((0, 0, 1.4)); cams(f, [(SND, 0, 580, (.10, -4.6, 1.60), (0, YB, 1.70), 45, (.0, -5.3, 1.60), (0, YB, 1.55), 45, 1.4, 7, fk, .1), (570, 16, C6, (-.10, -5.6, 1.55), (0, .5, 1.36), 45, (-.30, -5.3, 1.45), (0, .5, 1.34), 45, -1.0, 6, fk, .1)]); return
    # "Now nobody could hear you chew."
    screen(f, "sing"); aud(f, 0, hop=.04)
    for a, bag, x, yw, ph, sd in ((L, BG, .45, -8, 0, "R"), (G, BG2, -.45, 8, 12, "L")):
        a.at(x, -1.0, yw, D_); q = munch(a, bag, f, ph, side=sd); o_ = "L" if sd == "R" else "R"; kw = {"arm" + sd: q["h"], "arm" + o_: q["hold"]}; a.pose(f, q["expr"], nb=True, head_nod=.05 * math.sin(f * .9 + ph), head_tilt=.06 * math.sin(f * .2 + ph), squash=1 + .012 * math.sin(f * .9 + ph), **kw); hold(bag, a, o_, (0, -.05, -.09))
        for b in range(3): t0 = C6 - 10 + b * 26 - ph + 11; FL.burst(f, t0, a.ch.head.matrix_world @ V((0, -RY - .05, -.165)), range((0 if sd == "R" else 12), (5 if sd == "R" else 17)), v=.016, vz=.012, g=.0055, floor=.14, life=24, seed=b * 5 + ph)
    ln = .10 * math.sin(f * .12); O.at(.0, .10, 8 + 20 * ln, D_); O.pose(f, "confused" if f < 616 else "bs_huh", nb=True, armL=(.255, -.10, 1.17), armR=(-.20, -.02, .62), head_tilt=.16 + ln, lean=.06)
    for i, o in enumerate(NT):
        u = ((f + i * 7) % 40) / 40; s = (-1) ** i; o.location = V((s * (.62 + .10 * (i % 3)), .4 - .9 * u, 1.55 + .55 * u + .05 * math.sin(f * .3 + i))); show(o, 1.05 * min(1, u * 6, (1 - u) * 5)); o.rotation_euler = (0, .25 * math.sin(f * .3 + i), 0)
    fk = lambda: head(L); cams(f, [(C6, 0, 640, (.35, -5.4, 1.38), (0, -.6, 1.15), 46, (-.15, -5.0, 1.28), (0, -.6, 1.15), 46, 1.6, 4, fk, .25)])
def hold(o, a, s, off=(0, 0, 0), k=None): o.location = a.ch.hand_world(s) + V(off); show(o, k or (1.2 if o in (BG, BG2) else 1.0))
KICKS += [(PLOP, .6), (NO, .4), (573, .7)]
if __name__ == "__main__":
    print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim)
