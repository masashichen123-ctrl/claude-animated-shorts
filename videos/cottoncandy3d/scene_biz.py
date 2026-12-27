# One house, two trades: candy on the left, teeth on the right. 1090-1182 "Coincidence? Or the best business plan ever?" Starts on the big tooth on the roof, ends in pink floss (scene_room goes on from it).
import os, sys; os.environ["BLIGHT"] = "autumn"
from ckit import *; from ckit import _em, _hull, _cyl, _solid
INNO, LOOK, BELT, FIVE, PINK = 1094, 1115, 1124, 1156, 1168
CRM = mk("bz_cr", "#fff2d8", shade=(.76, .64, .82)); PNK = mk("bz_pk", "#ff8fb8", shade=(.74, .52, .78)); MIN = mk("bz_mi", "#5cd0c0", shade=(.56, .60, .82)); GLD = mk("bz_gd", "#ffbf38", shade=(.80, .52, .50), gloss=.6); REDD = mk("bz_rd", "#ef4360", shade=(.64, .46, .70)); BLU = mk("bz_bl", "#3f86e8", shade=(.54, .54, .84)); WD = mk("bz_wd", "#c9713a", shade=(.60, .44, .62)); GRY = mk("bz_gy", "#6a5a98", shade=(.54, .50, .80)); STEE = mk("bz_st", "#d5def0", shade=(.56, .58, .86), gloss=.7); LEA = mk("bz_le", "#ff6a5a", shade=(.64, .46, .66), gloss=.4)
skyboard("bzsky", 16, 40, 24, 8, ("#3a7fe0", "#ff9fb0", "#ffe0a0"), [(.40, .42, .5), (.60, .32, .6), (.50, .62, .5), (.30, .60, .5)])
def pave(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#a884b8"); [d.rounded_rectangle((w * i / 4 + 6 - (j % 2) * w / 8, h * j / 4 + 6, w * (i + 1) / 4 - 6 - (j % 2) * w / 8, h * (j + 1) / 4 - 6), 18, fill=("#d8bcd8", "#ceb0d2", "#e2c8de")[(i % 4 + j * 2) % 3]) for i in range(5) for j in range(4)]
o = T.box("bzg", (30, 26, .1), (0, 3, -.05), T.toon("bz_g", "#ffffff", tex=tex("cc_bzpave", (768, 768), pave), shadow=SH), c="noline"); T.uv_box(o, 2.)
# neighbours left and right, far enough back
for i, (x, w, h, c, y) in enumerate(((-3.6, 2.6, 4.2, "#ffc05a", 3.4), (3.7, 2.6, 4.8, "#f0806a", 3.4), (-6.4, 2.6, 5.4, "#7a9cf0", 4.4), (6.5, 2.6, 4.0, "#b48af0", 4.4))):
    ib(f"nb{i}", w, 2.4, h, (x, y, h / 2), mk(f"bz_n{i}", c, shade=(.64, .52, .76)), .02, .016); ib(f"nbr{i}", w + .24, 2.6, .20, (x, y, h + .08), CRM, .02, .012); [ib(f"nbw{i}{a}{b}", .52, .10, .74, (x + (a - .5) * 1.1, y - 1.22, 1.6 + 1.25 * b), (GLD, BLU)[(a + b + i) % 2], .02, .012) for a in (0, 1) for b in range(int((h - 1.4) // 1.25))]
# ---------------- the house, open to the front like a doll's house
W, H, YB = 1.72, 2.62, 1.55
PWALL = tex("cc_bzpw", (1024, 1024), lambda d, S: wallpaint(d, S, "#ffb4d0", "#ffc4da", "#fff0e0", 8)); MWALL = tex("cc_bzmw", (1024, 1024), lambda d, S: wallpaint(d, S, "#8fe4d6", "#a4ecdf", "#f0fff8", 8))
for s, t in ((-1, PWALL), (1, MWALL)): o = T.box(f"hw{s}", (W, .12, H), (s * W / 2, YB + .06, H / 2), T.toon(f"bz_w{s}", "#ffffff", tex=t, shadow=SH), c="noline"); T.uv_box(o, 1.5); o = T.box(f"hf{s}", (W, 1.95, .10), (s * W / 2, .60, .06), T.toon(f"bz_f{s}", "#ffffff", tex=tex(f"cc_bzf{s}", (512, 512), lambda d, S, s=s: [d.rectangle((i * 128, j * 128, i * 128 + 128, j * 128 + 128), fill=(("#fff0dc", "#ff9cc0") if s < 0 else ("#f4fff8", "#6fd2c8"))[(i + j) % 2]) for i in range(4) for j in range(4)]), shadow=SH), c="noline"); T.uv_box(o, 1.2)
ib("hst", 2 * W + .3, .10, .16, (0, -.42, .055), CRM, .015, .010)
for s in (-1, 1): ib(f"hs{s}", .16, 1.99, H, (s * (W + .06), .62, H / 2), (PNK, None, MIN)[s + 1], .015, .012)
ib("hm", .13, 1.0, H, (0, 1.12, H / 2), CRM, 0, 0); [T.box(f"hmi{s}", (.012, .03, H), (s * .062, .615, H / 2), INKM, c="noline") for s in (-1, 1)]; ib("hr", 2 * W + .44, 2.16, .24, (0, .60, H + .10), CRM, .02, .014)
def awnx(name, x0, x1, y, z, d, dz, n, ma, mb):
    bm = bmesh.new(); w = (x1 - x0) / n
    for i in range(n):
        a, c = x0 + w * i, x0 + w * (i + 1); q = bm.faces.new([bm.verts.new(p) for p in ((a, y, z), (a, y - d, z - dz), (c, y - d, z - dz), (c, y, z))]); q.material_index = i % 2; m = 10; low = [bm.verts.new((a + w * k / m, y - d, z - dz - .07 - .07 * math.sin(math.pi * k / m))) for k in range(m + 1)]; q = bm.faces.new([bm.verts.new((a, y - d, z - dz))] + low + [bm.verts.new((c, y - d, z - dz))]); q.material_index = i % 2
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(name, bm, [ma, mb], "noline", smooth=False); _solid(o, .02); _hull(o, .012, taper=0); return o
awnx("ha1", -W - .12, -.03, -.50, H + .02, .42, .26, 7, REDD, CRM); awnx("ha2", .03, W + .12, -.50, H + .02, .42, .26, 7, BLU, CRM)
SGN = Candy("roofc", r=.52, L=.55, n=22, seed=3, ol=.014); SGN.at((-.86, .10, H + .62), (0, -.10, 0)); TS = tooth("rooft", .46, .016); TP = V((.86, .10, H + .82)); TS.location = TP; ir("rtp", (.86, .16, H + .2), (.86, .16, H + .62), .05, GLD, .010); ir("rcp", (-.86, .10, H + .18), (-.86, .10, H + .50), .05, GLD, .010)
# candy side: shelf, jars, machine; teeth side: chair, lamp, tooth picture, cupboard
for z in (1.92,): ib("sh1", 1.30, .26, .05, (-.92, YB - .13, z), WD, .012, .008); ib("sh2", 1.30, .26, .05, (.92, YB - .13, z), CRM, .012, .008)
SW = ("#ff5f8a", "#ffc93a", "#4ab8f0", "#7ad06a")
for i, c in enumerate(SW): o = lathe(f"bj{i}", [(0, 0), (.09, 0), (.10, .02), (.10, .20), (.07, .24), (.075, .30), (0, .31)], mk("bzj" + c[1:], c, gloss=.8), "noline", 28, smooth=True); o.location = (-1.42 + .33 * i, YB - .14, 1.945); _hull(o, .008, taper=0)
for i, k in enumerate((.10, .13, .10)): q = tooth(f"bt{i}", k, .008); q.location = (.50 + .30 * i, YB - .14, 1.95 + k * .98); q.rotation_euler = (0, 0, .3 - .3 * i)
for i, c in enumerate(("#ffc93a", "#ff6f6f")): b = brush(f"bb{i}", .22, c, .005); b.location = (1.34 + .06 * i, YB - .14, 2.06); b.rotation_euler = (0, (i - .5) * .4, 0)
o = lathe("bcu", [(0, 0), (.070, 0), (.082, .14), (.070, .14), (0, .12)], BLU, "noline", 26, smooth=True); o.location = (1.37, YB - .14, 1.945); _hull(o, .007, taper=0)
def tp_(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#ffd84a"); [d.pieslice((-w, -h * .5, 2 * w, h * 1.5), a, a + 11, fill="#ffe680") for a in range(0, 360, 22)]; paint_tooth(d, w / 2, h * .47, w * .27, 12, True)
q = pic("bzp", tex("cc_bztooth", (520, 620), tp_), .52, .62, (.48, YB - .02, 1.42), em=1., d=.012); lattice("bzpf", [(.48 - .30, .48 - .255), (.48 + .255, .48 + .30)], [(1.42 - .35, 1.42 - .305), (1.42 + .305, 1.42 + .35)], YB - .06, YB, REDD)
MC = Machine("bmc"); MC.root.location = (-1.28, 1.08, .11); CL = floss("bcl", .27, 1.2, 1., .9, 16, 5, "pink", .012, .46, 1.0, 20)
e = _em("chair"); e.location = (1.20, 1.02, .11); e.rotation_euler = (0, 0, -.35); ib("ch1", .50, .46, .12, (0, 0, .46), LEA, .04, .010, e); q = ib("ch2", .46, .12, .66, (0, .25, .82), LEA, .04, .010, e); ib("ch3", .30, .10, .20, (0, .26, 1.24), LEA, .04, .009, e); A(e, lathe("ch4", [(0, 0), (.24, 0), (.24, .04), (.07, .07), (.07, .42), (0, .42)], STEE, "noline", 32, smooth=False), .009); [ib(f"ch5{s}", .09, .34, .07, (s * .265, .02, .66), STEE, .015, .007, e) for s in (-1, 1)]
q = lathe("dl1", [(0, .12), (.05, .12), (.07, .10), (.19, 0), (.17, -.012), (.05, .06), (0, .06)], GLD, "noline", 32, smooth=True); q.location = (1.16, .80, 1.72); q.rotation_euler = (.12, .1, 0); _hull(q, .008, taper=0); glow("dlg", (1.16, .74, 1.68), .40, "#fff0b0", .5); ir("dl2", (1.16, .82, 1.82), (1.16, .84, H), .016, STEE, .006)
# two boxes to stand on, a belt that carries the customers from sugar to brush
for s, m in ((-1, PNK), (1, MIN)): ib(f"pd{s}", .62, .50, .34, (s * .46, .62, .28), m, .02, .010); ib(f"pdt{s}", .68, .56, .05, (s * .46, .62, .475), CRM, .012, .008)
BY = -.72; ib("blt0", 7., .54, .12, (0, BY, .07), GRY, .02, .010); ib("blt1", 7., .44, .05, (0, BY, .145), mk("bz_bb", "#40386e", shade=(.56, .52, .82)), .01, .006); BS = [ib(f"bs{i}", .10, .40, .022, (0, BY, .178), GLD, .006, .004) for i in range(20)]; BW = [_cyl(f"bw{i}", .052, .05, (-3.1 + .44 * i, BY - .28, .075), GLD, X90) for i in range(15)]; [_hull(o, .007, taper=0) for o in BW]
LV = _em("lever"); LV.location = (0, -.10, .10); ib("lvb", .16, .16, .55, (0, -.10, .37), REDD, .02, .009); LV.location = (0, -.10, .66); ir("lv1", (0, 0, 0), (0, 0, .28), .018, STEE, .006, LV); q = T.ell("lv2", (.045,) * 3, (0, 0, .30), GLD, c="noline", seg=18, rings=12); q.parent = LV; _hull(q, .007, taper=0)
finish_uv()
MO, LA = morrison(), lascaux(); CU = [citizen(i, f"cu{i}") for i in (0, 1, 2, 4, 5, 3)]; [(setattr(a.ch.root, "scale", (a.ch.scale * .80,) * 3), setattr(a.ch, "scale", a.ch.scale * .80)) for a in CU]
CC = [Candy(f"cc{i}", r=.125, L=.22, n=12, seed=i + 2) for i in range(6)]; BR = brush("hbr", .30, "#ffcf3f"); ST, GS, PU = Stars("st", 12), Stars("gs", 8, "#ffffff"), Puffs("pu", 8); BLN = Candy("lens", r=.62, L=.6, n=24, seed=8, ol=.010); QC = [quarter(f"qc{i}", .075) for i in range(14)]
SPN = 4.8; GAP = SPN / 6
def way(f): t = max(0, f - BELT); return .046 * (t - 5 * (1 - math.exp(-t / 5.)))
def anim(f):
    ST.reset(); GS.reset(); PU.reset(); off(*QC, BLN.root); w = math.sin(f * .19); g = way(f); mv = ss((f - BELT) / 5); MC.spin(f * .8); at(CL, V((-1.28, 1.08, 1.27 + .015 * w)), 1 + .05 * w, (0, 0, f * .03))
    SGN.at((-.86, .10, H + .62), (0, -.10 + .05 * w, 0)); TS.rotation_euler = (0, .04 * math.sin(f * .16 + 1) * ss((f - 1096) / 10), 0)
    for i, o in enumerate(BS): o.location.x = -3.3 + (i * .33 + g) % 6.6
    for i, o in enumerate(BW): o.rotation_euler = (math.pi / 2, g / .052, 0)
    pl = ss((f - BELT + 4) / 5); LV.rotation_euler = (0, lerp(-.5, .5, pl), 0)
    fv = ss((f - FIVE + 7) / 6) * (1 - ss((f - FIVE - 9) / 7)); hv = V((0, .40, 1.68)); lk = ss((f - LOOK) / 5) * (1 - ss((f - BELT + 1) / 5)); wh = 1 - ss((f - LOOK) / 5); z0 = .50
    # ---- customers on the belt: candy on the left, brush on the right, everybody shines
    feed = scrub = 0; tgt = None; sc = None
    for i, a in enumerate(CU):
        x = -2.62 + (i * GAP + .34 + g) % SPN; s_ = a.ch.scale; r1 = ss((x + .62) / .30); eat = ss((x + .20) / .42); br = bump(x, .56, .30) if abs(x - .56) < .30 else 0; dn = x > .74
        a.at(x, BY, lerp(20, -14, ss((x + 1.2) / 2.4)), .190); hc = V((x + .10 * s_, BY - .22 * s_, .19 + .58 * s_)); ex = "bs_want" if x < -.95 else "gr_awe" if x < -.50 else "cc_munch" if x < .22 else "shock" if x < .42 else "cc_teeth" if x < .74 else "cc_shine"
        if f < BELT: ex = ("bs_want", "ip_lick", "bs_want", "worried", "nervous", "smile")[i] if x < 0 else ("worried" if x < 1.2 else "happy")
        cn = r1 * (1 - eat); a.pose(f, ex, nb=True, armR=V((x - .15 * s_, BY - .02, .19 + .55 * s_)).lerp(hc + V((-.04, .0, 0)), cn), armL=V((x + .16 * s_, BY - .02, .19 + .55 * s_)).lerp(hc, max(cn, 0)).lerp(V((x + .24 * s_, BY - .06, .19 + 1.22 * s_)), 1. if dn and f > BELT else 0) if not (dn and f > BELT) else V((x + .16 * s_, BY - .02, .19 + .55 * s_)).lerp(V((x + .30 * s_, BY - .06, .19 + 1.22 * s_)), ss((x - .74) / .2)), head_tilt=.06 * math.sin(f * .2 + i), bob=.03 * abs(math.sin(f * .3 + i)) * (1 - mv) + .02 * abs(math.sin(f * .5 + i)) * mv)
        hand = V((-.13, .16, 1.14)); cp = hand.lerp(hc, r1); on = ss((x + 1.05) / .16) * (1 - eat) if f >= BELT or x > -.6 else 0; on = on if x < .3 else 0
        if x < -.32 and on > 0: feed = max(feed, 1 - ss((x + .50) / .16)); tgt = cp if x < -.40 else tgt
        CC[i].at(cp, (.15, .10, 0), on * lerp(1, .55, eat)); 
        if br > 0: scrub = max(scrub, ss(br * 3)); sc = V((x + .02, BY - .22 * s_, .19 + 1.02 * s_))
        if dn and f > BELT and x < 1.9: k = (x - .74) / .046; GS_ = f - k; glint(GS, i, f, round(GS_) + 2, V((x + .06, BY - .26, .19 + 1.05 * s_)), .07, 11)
    # ---- the two dentists
    hopM = .03 * abs(math.sin(f * .35)) * mv; tm = tgt if tgt is not None else V((-.13, .16, 1.14)); MO.at(-.42, .55, lerp(16, 24, fv), z0)
    idM = V((-.30, .30, .98)); mL = idM.lerp(V((LV.location.x + .30 * math.sin(lerp(-.5, .5, pl)), -.10, .66 + .30 * math.cos(lerp(-.5, .5, pl)))), 0).lerp(V((-.13, .16, 1.14)).lerp(tm, .5 if feed else 0), mv).lerp(hv + V((-.02, 0, 0)), fv); mR = V((-.64, .28, 1.04 + .02 * w)).lerp(V((-.80, .30, 1.58 + .05 * w)), mv)
    MO.pose(f, "cc_whistle" if f < LOOK else "smug" if f < BELT - 1 else "dl_joy" if f < FIVE - 5 else "cc_shine", nb=True, look=-1 if f < LOOK else 0, armL=mL, armR=mR, head_yaw=-.40 * wh + .35 * lk, head_tilt=-.08 * wh + .06 * w, head_nod=-.10 * wh, bob=hopM)
    LA.at(.42, .55, lerp(-16, -24, fv), z0); sb = V((.46, .10, 1.30)) if sc is None else V((.46, .10, 1.30)).lerp(V((sc.x + .04 * math.sin(f * 1.0), sc.y + .30, sc.z + .20)), scrub * .55); lR = V((.30, .30, .98)).lerp(hv + V((.02, 0, 0)), fv); lL = V((.64, .28, 1.04 - .02 * w)).lerp(sb + V((.10, 0, 0)), mv)
    LA.pose(f, "cc_whistle" if f < LOOK else "ip_sly" if f < BELT - 1 else "cc_teeth" if f < FIVE - 5 else "cc_shine", nb=True, look=1 if f < LOOK else 0, armR=lR, armL=lL, head_yaw=.40 * wh - .35 * lk, head_tilt=.08 * wh - .06 * w, head_nod=-.10 * wh, bob=hopM)
    BR.location = LA.ch.hand_world("L"); track(BR, V((-.35, -.75, -.10 + .10 * math.sin(f * 1.0) * scrub)), math.pi * .5); show(BR, mv)
    ST.ring(f, FIVE, hv + V((0, -.12, 0)), .16, .30, .06, 14, 52, 128, ids=range(6)); ST.ring(f, INNO + 2, V((-.46, .30, 2.02)), .06, .10, .0, 12, ids=[9])
    for i, o in enumerate(QC):
        t = f - FIVE - (i * 5 % 14) * .6; R = random.Random(i); a = (i % 7 - 3) / 3 + R.uniform(-.15, .15); p = hv + V((a * .036 * t, -.10 - .006 * t, .085 * t * (.8 + .4 * R.random()) - .0050 * t * t)) if t > 0 else hv
        if 0 < t < 34 and p.z > .5: at(o, p, clamp(t / 3), (t * .3, 0, t * .4 + i))
    S = [(1090, 0, 1112, TP + V((0, -.60, .095)), TP + V((0, 0, .095)), 46, (.10, -5.5, 2.20), (.02, 0, 1.95), 46, 0, 8, TP, .0), (1094, 17, 1150, (.03, -5.45, 1.95), (.0, 0, 1.80), 46, (.0, -5.15, 1.88), (.0, 0, 1.72), 46, 0, 8, lambda: V((0, .3, 1.5)), .0), (1146, 16, 1183, (.0, -4.95, 1.86), (.0, 0, 1.70), 46, (.0, -4.3, 1.80), (.0, 0, 1.62), 46, 0, 8, lambda: V((0, .3, 1.5)), .0)]
    cams(f, S); bpy.context.view_layer.update(); M = cam.matrix_world
    if f >= PINK - 5: u = clamp((f - PINK + 5) / 18); BLN.at(M @ V((lerp(-.5, .0, u), lerp(-2.8, -.54, ss(u * 1.1)), lerp(-2.6, -.70, u))), (0, .5 * (1 - u), 0), 1.)
KICKS += [(BELT, .2), (FIVE, .35)]
if __name__ == "__main__": run2(anim)
