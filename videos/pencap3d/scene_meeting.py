# The meeting that never ends. 266-414 "In meetings. All day long. And once in a while, somebody breathes in at the wrong moment."
import os; os.environ["BLIGHT"] = "interior"
from kit import *; from kit import _em, _hull, _cyl
MEET, ALL, DAYE, AND, SOME, BRE, IN, WRONG, DIVE = 271, 293, 322, 323, 360, 367, 382, 393, 404
# ---------------- set: a wall with one wide window, the town behind it, a long table
WALL = T.toon("mt_wall", "#ffffff", tex=tex("pk_mtwall", (1024, 1024), lambda d, S: (d.rectangle((0, 0, *S), fill="#ffb45c"), [d.rectangle((i * 128, 0, i * 128 + 64, 1024), fill="#f9a44a") for i in range(8)], [d.ellipse((i * 128 + 86, j * 128 + 50 + 64 * (i % 2), i * 128 + 106, j * 128 + 70 + 64 * (i % 2)), fill="#ffd58a") for i in range(8) for j in range(-1, 8)]))); WAIN = T.toon("mt_wain", "#ffffff", tex=P.planks("mt_wain", "#8a4a7a", "#4a2550", 7, size=512, knots=False, nails=False)); FLOOR = T.toon("mt_floor", "#ffffff", tex=P.tiles("mt_floor", "#c9d4ea", "#8d95bd", 6, seed=12, cracks=0., stains=2, jit=4)); TBL = T.toon("mt_tbl", "#ffffff", tex=P.planks("mt_tbl", "#c9682f", "#6b2c18", 5, size=1024, vertical=False, nails=False)); CRM = trim_mat("#fff0d6"); CHR = [sf("chr%d" % i, c) for i, c in enumerate(("#2f9ab8", "#e2574a", "#3aa86a"))]
YW, WX, Z0, Z1 = 1.55, 1.05, 1.06, 2.16
for n, w, h, x, z in (("l", 2.0, 3.6, -WX - 1.0, 1.8), ("r", 2.0, 3.6, WX + 1.0, 1.8), ("b", 2 * WX, Z0, 0, Z0 / 2), ("t", 2 * WX, 3.6 - Z1, 0, (3.6 + Z1) / 2)): o = box("w" + n, w, .10, h, (x, YW + .05, z), WALL, 0, c="noline")
box("wn", 6.2, .05, .80, (0, YW - .02, .40), WAIN, 0, c=W); box("wn2", 6.2, .08, .05, (0, YW - .04, .82), CRM, .01, c=W); box("sill", 2 * WX + .24, .22, .06, (0, YW - .06, Z0 - .02), CRM, .01, c=W); box("skirt", 6.2, .07, .12, (0, YW - .06, .06), CRM, 0, c=W)
for i, x in enumerate((-WX, -.35, .35, WX)): box(f"mu{i}", .06 if i in (1, 2) else .09, .10, Z1 - Z0 + .10, (x, YW - .01, (Z0 + Z1) / 2), CRM, .01, c=W)
box("mut", 2 * WX + .1, .10, .09, (0, YW - .01, Z1), CRM, .01, c=W); box("fl", 6.4, 7.6, .1, (0, -1.2, -.05), FLOOR, 0, c=W); box("ce", 6.4, 7.6, .1, (0, -1.2, 3.45), sf("mt_ceil", "#fbe6c4"), 0, c=W)
for s in (-1, 1): box(f"sw{s}", .1, 7.6, 3.6, (s * 2.6, -1.2, 1.8), WALL, 0, c=W)
SKY = bpy.data.materials.new("mt_sky"); SKY.use_nodes = True; nt = SKY.node_tree; nt.nodes.clear(); O_ = nt.nodes.new("ShaderNodeOutputMaterial"); EM = nt.nodes.new("ShaderNodeEmission"); MX = nt.nodes.new("ShaderNodeMix"); MX.data_type = "RGBA"; TC = nt.nodes.new("ShaderNodeTexCoord"); SX_ = nt.nodes.new("ShaderNodeSeparateXYZ")
CA, CB_ = [q for q in MX.inputs if q.type == "RGBA"][:2]; FAC = MX.inputs[0]; nt.links.new(TC.outputs["Generated"], SX_.inputs[0]); nt.links.new(SX_.outputs[2], FAC); nt.links.new([q for q in MX.outputs if q.type == "RGBA"][0], EM.inputs[0]); nt.links.new(EM.outputs[0], O_.inputs[0])
o = box("sky", 9, .02, 2.6, (0, 5.2, 2.0), SKY, 0, c="noline"); o.visible_shadow = False
SUN_ = T.ell("sund", (.30, .02, .30), (0, 5.1, 2), T.flat("sundm", "#fff07a", 1.2), c="noline", seg=32, rings=20); SUN_.visible_shadow = False
BLDS, WIN = [], []; rr = random.Random(4); BM_ = [T.flat(f"bld{i}", c) for i, c in enumerate(("#6f7fd0", "#8f6fc4", "#5a94cc"))]; WL = T.flat("winl", "#ffe27a", 1.3); WD_ = T.flat("wind", "#45508f")
for i in range(9):
    x = -2.3 + i * .57; w = rr.uniform(.44, .60); h = rr.uniform(.9, 1.75); q = box(f"bd{i}", w, .3, h + .8, (x, 4.6 + .1 * (i % 2), h / 2 + .2), BM_[i % 3], 0, c="noline"); _hull(q, .012, taper=0); q.visible_shadow = False
    for a in range(3):
        for b in range(6):
            z = h + .42 - b * .20
            if z > .9: d = box(f"wi{i}{a}{b}", .075, .01, .10, (x + (a - 1) * w * .28, 4.44 + .1 * (i % 2), z), WD_, 0, c="noline"); d.visible_shadow = False; d.data.materials.clear(); d.data.materials.append(WD_); WIN.append((d, rr.random()))
CL = _em("clock"); CL.location = (0, YW - .06, 2.62); A(CL, _cyl("clf", .27, .06, (0, 0, 0), sf("clr", "#e2433a", gloss=.3), (math.pi / 2, 0, 0)), .012); A(CL, _cyl("clw", .225, .02, (0, -.035, 0), WHT, (math.pi / 2, 0, 0)), 0)
for i in range(12): a = math.tau * i / 12; q = box(f"clt{i}", .016, .01, .045 if i % 3 == 0 else .025, (.185 * math.sin(a), -.05, .185 * math.cos(a)), INKT, 0, c="noline"); q.rotation_euler = (0, a, 0); q.parent = CL
HH, MH = _em("hh"), _em("mh"); [setattr(q, "parent", CL) for q in (HH, MH)]; A(HH, box("hhb", .026, .012, .13, (0, -.056, .05), INKT, .005), 0); A(MH, box("mhb", .018, .012, .185, (0, -.066, .075), INKT, .005), 0); A(CL, T.ell("clc", (.02, .012, .02), (0, -.076, 0), RED, c="noline", seg=14, rings=8), 0)
TY, TZ, TD = -.70, .50, .74; box("tab", 2.70, TD, .06, (0, TY, TZ - .03), TBL, .02, c=W); box("tabp", 2.3, .06, .34, (0, TY - .1, .29), sf("tabp", "#8a4322"), .0, c=W); [box(f"tl{s}", .10, .56, .46, (s * 1.15, TY, .23), sf("tabp", "#8a4322"), .01, c=W) for s in (-1, 1)]
XS = (-.64, 0, .64)
for i, x in enumerate(XS): box(f"cb{i}", .40, .06, .50, (x, .20, .60), CHR[i], .03, c=W); box(f"cs{i}", .42, .40, .07, (x, 0, .235), CHR[i], .03, c=W); rod(f"cl{i}", V((x, 0, .02)), V((x, 0, .22)), .035, STEEL2, c="noline"); T.cyl(f"cf{i}", .17, .03, (x, 0, .02), STEEL2, c="noline", seg=24)
for s in (-1, 1): e = _em(f"pl{s}"); e.location = (s * .92, -.70, 2.60); A(e, rod(f"plr{s}", V((0, 0, .15)), V((0, 0, .85)), .010, INKT, c="noline"), 0); A(e, lathe(f"pls{s}", [(.05, .16), (.20, 0), (.19, 0), (.04, .145)], sf("plsh", "#e2433a"), "noline", 32), .009); q = T.ell(f"plg{s}", (.075, .075, .06), (0, 0, .01), T.flat("pc_glow", "#fff2a8", 1.4), c="noline", seg=18, rings=10); q.parent = e
FC = _em("flip"); FC.location = (.60, 1.12, 0); A(FC, box("fcb", .64, .04, .80, (0, 0, 1.36), sf("fcb", "#ffc23a"), .02), .010)
def page(n):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#fffdf4"); q = lambda *a: [v * w / 100 for v in a]; ink = "#2a2240"
        if n == 0: [d.rectangle(q(14 + 19 * i, 100 - k, 28 + 19 * i, 104), fill=c, outline=ink, width=6) for i, (k, c) in enumerate(((20, "#3fa0ff"), (36, "#22a35a"), (52, "#ffc21f"), (72, "#e8413a")))]
        elif n == 1: d.ellipse(q(18, 26, 82, 90), fill="#3fa0ff", outline=ink, width=6); d.pieslice(q(18, 26, 82, 90), -90, 40, fill="#ffc21f", outline=ink, width=6)
        else: d.line(q(12, 34, 34, 62, 52, 48, 86, 96), fill="#e8413a", width=26, joint="curve"); d.line(q(12, 20, 12, 108, 90, 108), fill=ink, width=8)
    return fn
PGS = [picture(f"pg{i}", tex(f"pk_page{i}", (560, 700), page(i)), .56, .70, (0, -.034 - .004 * (3 - i), 1.36), FC) for i in range(3)]
for s in (-1, 1): A(FC, rod(f"fcl{s}", V((s * .22, .02, 1.0)), V((s * .34, .10 * s, 0)), .018, WOODP, c="noline"), .006)
PAP = []; rr = random.Random(9)
for i in range(7): x, y = ((-.72, -.66), (.02, -.70), (.70, -.62), (-.28, -.80), (.34, -.84), (-.08, -.56), (.46, -.60))[i]; e = _em(f"pp{i}"); A(e, box(f"ppb{i}", .20, .15, .004, (0, 0, 0), WHT, 0), .005); [A(e, box(f"ppl{i}{j}", .13, .008, .002, (0, -.04 + .035 * j, .0035), BLU, 0), 0) for j in range(3)]; PAP.append((e, V((x, y, TZ + .004 + .001 * i)), rr.uniform(-.4, .4)))
def cup(n, c): e = _em(n); m = sf("cupc" + c[1:], c, gloss=.4); A(e, lathe(n + "b", [(0, 0), (.040, 0), (.052, .095), (.045, .095), (.040, .07), (0, .07)], m, "noline", 28), .006); A(e, torus(n + "h", .028, .008, (.066, 0, .05), (math.pi / 2, 0, 0), m, c="noline", seg=20, rs=6), .004); q = _cyl(n + "c", .042, .004, (0, 0, .076), sf("coffee", "#6b3a22")); q.parent = e; return e
CUPS = [(cup(f"cu{i}", ("#ffffff", "#ffc21f", "#3fa0ff", "#ff6fa3")[i % 4]), V(((-.96, -.50), (.30, -.52), (.96, -.52), (-.42, -.52), (-.90, -.78), (.86, -.82), (-.50, -.70), (.62, -.80))[i] + (TZ,))) for i in range(8)]
finish_uv()
# ---------------- cast
B = boss(); GL, GR, PRS = grown(1), grown(4), grown(2); SP = [small(f"sp{k}", COL[k]) for k in "rgpo"]; CP = bpy.data.objects["sprcp"]; NIB = _em("nibe"); NIB.parent = SP[0]; A(NIB, rod("nib", V((0, 0, -.06)), V((0, 0, -.028)), .010, WHT, c="noline"), .003)
IRIS = T.mesh_obj("iris", T.bm_sphere(1, 40, 20), T.flat("irisd", "#3a0f2e"), "noline"); IRIS.visible_shadow = False
WL_ = [T.mesh_obj(f"wl{i}", T.bm_cyl(1, 1, 10), T.flat("windl", "#ffffff", 1.0), "noline") for i in range(7)]; [setattr(o, "visible_shadow", False) for o in WL_]
hexc = lambda c: tuple(T.srgb(c)) if hasattr(T, "srgb") else tuple(((int(c[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (1, 3, 5))
def ramp(f, *ks):
    for (a, ca), (b, cb) in zip(ks, ks[1:]):
        if f <= b: u = max(0, (f - a) / (b - a)); return [lerp(x, y, u) for x, y in zip(hexc(ca), hexc(cb))]
    return list(hexc(ks[-1][1]))
def anim(f):
    d = ss((f - ALL) / (DAYE - ALL)) * .6 + .4 * max(0, min(1, (f - ALL) / (DAYE - ALL))); lt = (f - ALL) / 30; fast = ALL <= f <= DAYE; w = math.sin(f * .33)
    CA.default_value = (*ramp(d, (0, "#d8f2ff"), (.55, "#ffe9b0"), (.8, "#ff9a4a"), (1, "#ff7a5a")), 1); CB_.default_value = (*ramp(d, (0, "#4fb2f2"), (.55, "#7fc0ee"), (.8, "#c46aa8"), (1, "#4a3a9a")), 1)
    a = lerp(2.5, .05, d); SUN_.location = (2.0 * math.cos(a) * 1.05, 5.1, 1.35 + 1.75 * math.sin(a)); SUN_.scale = (1 + .25 * d,) * 3
    for o, r in WIN: o.data.materials[0] = WL if d > .72 + .25 * r else WD_
    gain(*(lerp(a_, b_, max(0, min(1, (d - .25) / .75))) for a_, b_ in zip((1., 1., 1.), (1.015, .98, .935)))); sun.rotation_euler = V((lerp(.62, -.62, d), .62, -.62)).to_track_quat("-Z", "Y").to_euler()
    MH.rotation_euler = (0, math.tau * (.0 + 4 * d + (f - 266) * .0008), 0); HH.rotation_euler = (0, math.tau * (9 / 12 + 9 / 12 * d), 0); CL.rotation_euler = (0, .05 * math.sin(f * 1.3) * fast, 0); CL.scale = (1 + .06 * bump(f, 308, 18),) * 3
    # cups pile up, pages flip
    for i, (e, p) in enumerate(CUPS): t = (ALL - 40 if i < 2 else ALL + 1 + (i - 2) * 4.2); u = (f - t) / 5; k = 0 if u <= 0 else 1 + .35 * math.exp(-u * 2) * math.cos(u * 5) if u > .4 else u * 2.6; e.location = p + V((0, 0, .10 * max(0, 1 - u) if i > 1 else 0)); e.scale = (k,) * 3; e.rotation_euler = (0, 0, i * 1.1)
    n = 0 if f < 300 else 1 if f < 345 else 2
    for i, o in enumerate(PGS):
        t = (300, 345, 999)[i]; u = ss((f - t) / 7); o.scale = (1, 1, max(.001, 1 - u)) if u < 1 else (0, 0, 0); o.location.z = 1.36 + .35 * u; o.location.y = -.034 - .004 * (3 - i) - .05 * math.sin(math.pi * u)
    # neighbours keep chewing, deeper and deeper in their chairs
    dr = .10 * d
    for q, (a_, x, sp, si) in enumerate(((GL, XS[0], SP[1], "R"), (GR, XS[2], SP[2], "L"))):
        a_.at(x, 0, -4 if q else 6, SZ - .03 * d); chew(a_, f * (1.0 if not fast else 1.6), sp, si, t=1 + q * 2.1, legs=SITL, other=V((x + (.19 if q == 0 else -.19), -.38, TZ + .03)), head_tilt=(.10 if q else -.10) * d + .05 * math.sin(f * .12 + q), lean=dr)
    # presenter: knows it by heart, chews too
    PRS.at(-.40, 1.02, 8 + 4 * math.sin(f * .10)); tapp = V((-.05, .82, 1.02 + .10 * math.sin(f * (.25 if not fast else .8)))); chew(PRS, f, SP[3], "R", t=4., other=tapp, head_yaw=.25 * math.sin(f * .07))
    # ---- the boss: yawns with the cap between his lips
    B.at(0, 0, 0, SZ); og = ss((f - BRE + 1) / 14); suck = ss((f - WRONG - 1) / 9); oth = V((-.18, -.39, TZ + .03)); pn = SP[0]; cap_in = CP
    if f < BRE:
        ex = None if f < 352 else "rm_dead" if (f // 7) % 2 else "bs_chewb"; chew(B, f * 1.0, pn, "L", t=0, legs=SITL, other=oth, ex=ex, head_tilt=.05 * math.sin(f * .11) + .10 * ss((f - 335) / 20) * math.sin(f * .16)); CP.location = (0, 0, -.11); CP.rotation_euler = (0, 0, 0); show(CP); show(NIB, 0)
    else:
        ex = "bs_want" if f < BRE + 4 else "bs_gape" if f < 415 else "pt_huh"; sh = .012 * math.sin(f * 2.1) * og * (f < DIVE); nod = lerp(0, -.20, og) + .22 * suck; hand = V((.27, -.36, .62))
        B.pose(f, ex, armL=hand, armR=oth, legs=SITL, head_nod=nod + sh, head_tilt=.10 * og, squash=1 + .07 * og - .06 * suck, nb=True); m = mouth(B, -.52, .0, .0); lip = mouth(B, -.72, .055, .012); dn = ss((f - WRONG + 1) / 7); d_ = V((-.42, .62, .62)).normalized(); g = (lip - d_ * .185).lerp(hand, dn); d_ = d_.lerp(V((-.35, -.15, .9)), dn).normalized(); bl = ss((f - BRE + 1) / 8); wc = B.ch.head.matrix_world.to_3x3() @ V((.40, -.72, -.62)); wc.normalize(); g = (mouth(B) + wc * .173).lerp(g, bl); d_ = (-wc).lerp(d_, bl).normalized(); L_ = .185
        B.pose(f, ex, armL=g + V((0, 0, -.028)), armR=oth, legs=SITL, head_nod=nod + sh, head_tilt=.10 * og, squash=1 + .07 * og - .06 * suck, nb=True); end = g + d_ * L_; aim(pn, end + d_ * .0, d_); bpy.context.view_layer.update(); pm = pn.matrix_world.inverted()
        if f < WRONG - 3: CP.location = (0, 0, -.11 + .010 * abs(math.sin(f * 1.4)) * og); CP.rotation_euler = (0, 0, 0); show(NIB, 0); show(CP)
        else:                               # plop: the cap leaves the pen, spins once in the air, and is gone
            show(NIB, 1); u = max(0, min(1, (f - WRONG + 3) / 14)); p0 = end - d_ * .055; p1 = m + V((.10, -.26, .02)); p2 = m + V((0, .02, -.01)); q = p0.lerp(p1, u).lerp(p1.lerp(p2, u), u); CP.location = pm @ q; CP.rotation_euler = (u * 7.5, u * 3, 0); show(CP, lerp(1.25, .75, u) if u < .97 else 0)
    # papers and wind drawn to the open mouth
    mo = mouth(B, -.5); wd = ss((f - BRE - 3) / 12)
    for i, (e, p, r) in enumerate(PAP):
        u = wd * (.55 + .45 * (i % 3) / 2); lift = u * (.10 + .10 * (i % 3)); tgt = V((mo.x + (.36 if p.x > 0 else -.36) + .06 * math.sin(i), -.62, .80 + .10 * (i % 3))); e.location = p.lerp(tgt, .62 * u) + V((.012 * math.sin(f * .9 + i), 0, lift * .4 + .012 * math.sin(f * 1.1 + 2 * i) * u)); e.rotation_euler = (.9 * u + .16 * u * math.sin(f * .8 + i), .35 * u * math.sin(f * .6 + i * 2), r)
    for i, o in enumerate(WL_):
        u = ((f - BRE - 4) / 9 + i * .37) % 1; on = wd * (f < 409); a = i * math.tau / 7 + .4; far = mo + V((.55 * math.cos(a), -.55, .42 * math.sin(a))); p = far.lerp(mo + V((0, -.03, 0)), u); q = far.lerp(mo + V((0, -.03, 0)), min(1, u + .16 * (1 - u) + .05)); T.stick(o, p, q, .007 * math.sin(math.pi * u) * on + 1e-5)
    iu = ss((f - DIVE - 3) / 7); IRIS.location = mo + V((0, .02, .0)); show(IRIS, .33 * iu ** 1.6 if f > DIVE else 0); IRIS.scale.y = IRIS.scale.x * .5
    hd = lambda: head(B); X0 = .42; Y0 = -1.62
    cams(f, [(266, 0, 292, (.02, -1.52, 1.06), (0, 0, .955), 45, (.10, -1.95, 1.18), (0, .1, 1.02), 45, 0, 3.4, hd, 0), (278, 20, 330, (.14, -4.05, 1.70), (.0, .3, 1.36), 46, (-.08, -3.80, 1.62), (0, .3, 1.34), 46, .8, 6., hd, 0),
             (331, 17, 374, (-.24, -2.05, 1.18), (0, .05, 1.02), 45, (-.12, -1.75, 1.10), (0, .05, .99), 45, -.8, 3.4, hd, 0), (366, 24, 404, (.10, -1.72, 1.02), (0, 0, .96), 45, (.06, -1.52, .98), (0, 0, .94), 44, 1.0, 3.4, hd, 0), (402, 11, 415, (.02, -.95, .92), tuple(mo), 44, (.0, -.50, mo.z), tuple(mo), 44, 0, 4., hd, .1)])
KICKS += [(WRONG - 3, .4)]
if __name__ == "__main__": run(anim)
