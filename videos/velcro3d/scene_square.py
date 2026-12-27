# The village square at dusk. 1163-1291 "And the dog? No money, no statue, not even a cookie. So let's finally..."
import os; os.environ["BLIGHT"] = "dusk"
from vkit import *; from vkit import _em, _hull, _cyl, _solid
F0, F1 = 1163, 1291; MOTH, STAT, POOF, COOK, BITE, GULP = 1200, 1213, 1230, 1263, 1277, 1284
pic("sky", tex("sq_sky", (1500, 2800), lambda d, S: nightsky(d, S, ("#0c1238", "#0f163f", "#121a4a", "#141d50", "#171f57", "#1a2460", "#1b2562", "#1c2664", "#1d2766", "#2c2c78", "#5e3f98", "#b458a0", "#f58a88", "#ffb27a", "#ffb27a"))), SKYP["w"], SKYP["h"], SKYP["loc"], d=.02)
def ridge(nm, y, z0, amp, col, cap, seed, n=9):
    """row of mountains cut from one board"""
    R_ = random.Random(seed); W_ = 26; pk = [(-W_ / 2 + W_ * (i + .5) / n, z0 + amp * R_.uniform(.6, 1.1)) for i in range(n)]
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill=col); X = lambda x: (x + W_ / 2) / W_ * w; Z = lambda z: h * (1 - z / (z0 + amp * 1.1))
        for x, z in pk: d.polygon([(X(x), Z(z)), (X(x) + 70, Z(z - amp * .5)), (X(x) + 200, Z(0)), (X(x) + 330, Z(0))], fill=T_(col, .86)); s_ = W_ / n * .5 / max(.5, z - z0 * .72); d.polygon([(X(x), Z(z + .1)), (X(x - .9 * s_ - .12), Z(z - .85)), (X(x - .36 * s_), Z(z - .58)), (X(x), Z(z - 1.0)), (X(x + .36 * s_), Z(z - .58)), (X(x + .9 * s_ + .12), Z(z - .85))], fill=cap)
    T_ = lambda c, k: tuple(int(int(c[i:i + 2], 16) * k) for i in (1, 3, 5)); bm = bmesh.new(); L = [(-W_ / 2, 0)]
    for i, (x, z) in enumerate(pk): L += [(x - W_ / n * .5, z0 * .72)] * (i == 0) + [(x, z)] + [(x + W_ / n * .5, z0 * R_.uniform(.62, .85))]
    L.append((W_ / 2, 0)); f_ = bm.faces.new([bm.verts.new((x, y, z)) for x, z in L]); o = T.mesh_obj(nm, bm, emit_tex("sq_" + nm, tex("sq_" + nm, (1800, 700), fn)), "noline", smooth=False); uv = o.data.uv_layers.new().data; H_ = z0 + amp * 1.1
    for l in o.data.loops: v = o.data.vertices[l.vertex_index].co; uv[l.index].uv = ((v.x + W_ / 2) / W_, v.z / H_)
    o.visible_shadow = False; return o
ridge("rdA", 13.0, 3.2, 3.6, "#7a5cb8", "#ffd0c8", 3, 7); ridge("rdB", 12.4, 2.0, 2.2, "#5a4aa0", "#e8b8e0", 6, 9)
o = T.box("ground", (30, 22, .1), (0, 4, -.05), T.toon("sq_gr", "#ffffff", tex=P.tiles("sq_grp", "#b8a0c0", "#84709c", 9, bond=.5, seed=6), shadow=(.56, .52, .82)), c="noline"); T.uv_box(o, 1.5)
chalet("ch0", -2.9, 4.6, 1.15, 14, "#b0683a", "#7a3f5a", 1, lit_=True); chalet("ch1", 2.9, 4.9, 1.15, -14, "#c07a42", "#6a3f6a", 2, "#ffd23f", True); chalet("ch2", -.1, 7.2, 1.05, 0, "#a85f3a", "#7a3f5a", 3, "#ff8fd0", True); chalet("ch3", -6.6, 6.6, 1.1, 20, "#b0683a", "#6a3f6a", 4, lit_=True); chalet("ch4", 6.6, 6.6, 1.1, -20, "#a85f3a", "#7a3f5a", 5, lit_=True)
for i, (x, y, h) in enumerate(((-4.9, 7.4, 2.9), (-1.9, 8.6, 3.0), (1.7, 8.4, 2.8), (4.7, 7.6, 3.1), (-4.9, 3.6, 2.1), (5.0, 3.6, 2.2), (0.9, 9.4, 3.2))): pine(f"pi{i}", x, y, h, i)
for i, (x, y, s) in enumerate(((-1.7, 2.6, .9), (1.75, 2.8, .95), (-3.6, 1.9, .9), (3.5, 1.7, .9))): puffball(f"bu{i}", [(0, 0, .24 * s, .34 * s), (.38 * s, .03, .18 * s, .26 * s), (-.38 * s, .03, .18 * s, .26 * s)], BUSHM2, .012).location = (x, y, 0); [E_(f"bf{i}{j}", (.045,) * 3, (x + .13 * (j - 3) * s, y - .33 * s + .02 * abs(j - 3), (.20 + .13 * (j % 3)) * s), mv("fl" + ("ff4f6a", "ffd23f")[i % 2], ("#ff4f6a", "#ffd23f")[i % 2]), None, .006, seg=12, rings=8) for j in range(7)]
def lamp(nm, x, y): ic(nm + "f", .10, .16, (x, y, .08), mv("lpm", "#3a3a78")); ir(nm + "p", (x, y, 0), (x, y, 2.15), .035, mv("lpm", "#3a3a78"), .008); lath(nm + "h", [(0, .34), (.05, .32), (.15, .20), (.11, .19), (.08, 0), (0, 0)], mv("lpm", "#3a3a78"), (x, y, 2.14), .008, None, 24); E_(nm + "b", (.085, .085, .10), (x, y - .02, 2.26), flatm("lpb", "#fff2b0", 1.5), None, .007); glow(nm + "g", (x, y - .07, 2.26), .80, "#ffe08a", .55)
lamp("l0", -1.45, 1.7); lamp("l1", 1.75, 1.5)
CH = [V((lerp(-3.4, 3.6, i / 40), 3.1, 2.95 - .36 * math.sin(math.pi * ((i / 40 * 2) % 1)))) for i in range(41)]; tubes("chn", [CH], .010, INKM, 0); [E_(f"chb{i}", (.05, .05, .06), CH[2 + 3 * i] + V((0, 0, -.06)), flatm("chb" + str(i % 3), ("#fff2a0", "#ff9ac0", "#9ae8ff")[i % 3], 1.35), None, .006, seg=14, rings=10) for i in range(13)]
# the empty base
PX, PY = .34, .55; STN = T.toon("sq_st", "#ffffff", tex=P.tiles("sq_stp", "#e4d8e0", "#c4b4c8", 3, bond=.5, seed=9), shadow=(.60, .56, .84)); TOPZ = 1.02
for nm, w, h, z in (("a", 1.24, .20, .08), ("b", 1.02, .12, .22), ("c", .86, .62, .56), ("d", 1.04, .14, .95)): o = box("ped" + nm, w, w * .86, h, (PX, PY, z), STN if nm == "c" else mv("pstone", "#efe4ea", shade=(.60, .56, .84)), .02); T.uv_box(o, 1.2) if nm == "c" else None; _hull(o, .011, taper=0)
ib("plq", .52, .03, .26, (PX, PY - .385, .60), GLD, .012); [E_(f"pls{i}", (.014,) * 3, (PX + .22 * a, PY - .405, .60 + .095 * b), GLD, None, .003, seg=10, rings=8) for i, (a, b) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1)))]
# the empty bowl, the cookie, the moth
BWX, BWY = .16, -1.02; BO = _em("bowl"); BO.location = (BWX, BWY, 0); lath("bow", [(0, .012), (.115, .0), (.150, .0), (.120, .085), (.105, .085), (.088, .030), (0, .026)], mv("bowl", "#e2443a"), ZERO, .008, BO, 40); [A(BO, o, 0) for o in ()]
CK = _em("cook"); E_("ckb", (.078, .026, .078), ZERO, mv("cookie", "#d8924a"), CK, .007, seg=32, rings=16); [E_(f"ckc{i}", (.014, .008, .014), (.045 * math.cos(i * 2.4) * (.4 + .15 * i), -.023, .045 * math.sin(i * 2.4) * (.4 + .15 * i)), mv("choc", "#5a2f22"), CK, 0, seg=10, rings=8) for i in range(6)]; CRU = [T.ell(f"cru{i}", (.012,) * 3, ZERO, mv("cookie", "#d8924a"), c="noline", seg=8, rings=6) for i in range(10)]; [_hull(o, .004, taper=0) for o in CRU]
MO = _em("moth"); MW = []
for x in (-1, 1): h_ = _em(f"mw{x}"); h_.parent = MO; bm = bmesh.new(); bm.faces.new([bm.verts.new((x * px, 0, pz)) for px, pz in [(0, -.012), (.05, -.045), (.07, -.015), (.05, .005), (.078, .040), (.055, .065), (.012, .035)]][::x]); o = T.mesh_obj(f"mwm{x}", bm, mv("mothw", "#e4d2f0"), "noline", smooth=False); _solid(o, .005); o.parent = h_; _hull(o, .005, taper=0); MW.append(h_)
A(MO, rod("mob", V((0, 0, -.035)), V((0, 0, .045)), .010, mv("mothb", "#8a6a9a"), c="noline"), .003)
FF = [T.ell(f"ff{i}", (.016,) * 3, ZERO, flatm("fire", "#fff3a0", 1.6), c="noline", seg=8, rings=6) for i in range(16)]; [setattr(o, "visible_shadow", False) for o in FF]
# the golden dog of its dreams: one mesh, all gold
SD = Pet("sdog"); SD.pose(0, 0, 0, 0, 0, "sit", brow="proud", nod=-.10, look=(0, .3), nb=True); GOLD_ = mv("statue", "#ffc430", shade=(.74, .50, .56), gloss=.9); SME = bake(SD, "statue"); SOL = inst("stat", SME, 1.15, (PX, PY, TOPZ)); ink_ = [m for m in SME.materials if "ink" in m.name or "outline" in m.name or "hull" in m.name or "limb" in m.name]
for i, m in enumerate(SME.materials):
    if m not in ink_: SME.materials[i] = GOLD_ if m.name not in ("tb_glw",) else m
[bpy.data.objects.remove(q, do_unlink=True) for q in [*SD.root.children_recursive, SD.root]]
finish_uv(); sc.view_settings.exposure = .08
DG = Pet("dogt"); GE = george("ge"); ST = starset(10); PF = puffs(7); W3 = ClothWipe("cwc", coat_tex()); KX, KY = .40, -.62; DX, DY = -.30, -.78
CAM = [(1163, UP0, UP1, 34), (1175, (0, -4.55, 1.40), (.05, .3, 1.02), 42), (1186, (-.02, -4.1, 1.15), (.0, 0, .86), 42), (1202, (-.02, -3.35, .92), (-.02, -.5, .60), 41), (1216, (-.02, -4.15, 1.20), (.02, 0, 1.0), 42), (1229, (-.02, -4.05, 1.20), (.02, 0, 1.0), 42), (1246, (-.20, -2.55, .72), (-.24, -.7, .47), 38), (1257, (-.22, -2.30, .66), (-.25, -.7, .46), 38), (1268, (.10, -3.30, .86), (.10, -.6, .64), 40), (1292, (.10, -3.10, .84), (.10, -.6, .64), 40)]
def anim(f):
    reset(ST); [show(o, 0) for o in CRU]; w = math.sin(f * .2); g = f - F0
    for i, o in enumerate(FF): r = random.Random(i); o.location = (r.uniform(-2.2, 2.2) + .2 * math.sin(f * .03 + i), r.uniform(1.0, 2.6), r.uniform(.4, 2.2) + .15 * math.sin(f * .05 + i * 2)); show(o, .6 + .5 * math.sin(f * .16 + i * 1.7))
    # ---- the dog: looks up at us, into its bowl, up to the base, at us again, and then ... a cookie
    b1 = fade(f, 1189, 1194) * (1 - fade(f, 1203, 1209)); b2 = fade(f, STAT - 4, STAT + 2) * (1 - fade(f, POOF + 5, POOF + 10)); joy = fade(f, COOK + 2, COOK + 7); eat = f >= BITE; op = COOK + 4 < f < BITE or (f > GULP + 1); yaw = lerp(lerp(lerp(10, 34, b1), 38, b2), 46, joy); chew = .035 * math.sin((f - BITE) * 1.7) * (BITE < f < GULP)
    DG.pose(f, DX, DY, 0, yaw, "sit", hy=.18 * b1 + 1.05 * b2 - .10 * (1 - b1) * (1 - b2) * (1 - joy) + .15 * joy, nod=.36 * b1 - .42 * b2 + .10 * fade(f, 1236, 1243) * (1 - joy) - .12 * joy + chew, tilt=.16 * bump(f, 1181, 9) + .10 * b2 * w * .4 - .14 * bump(f, 1252, 10) * (1 - joy), look=(.5 * b2 + .1, .35 * b2 + (.55 if 1238 < f < COOK else 0) - .3 * b1), brow="up" if f < 1188 or STAT < f < POOF or f >= COOK else "sad", mouth="open" if STAT + 1 < f < POOF - 1 or op else "sad" if f > 1196 and f < COOK + 2 else "smile" if f >= COOK else "none", eye="happy" if BITE + 1 < f < GULP + 3 else "open", wide=1 + .12 * b2 + .20 * fade(f, 1240, 1248) * (1 - fade(f, BITE - 2, BITE + 2)), ear=.45 * bump(f, STAT, 5) - .12 * fade(f, 1234, 1240) * (1 - joy) + .5 * damp(f - COOK - 2, 8, .7), wag=.25 + .5 * b2 + .9 * joy, wagv=.4 if f < STAT else 1.0, pant=op and f > GULP, nb=1238 < f < COOK or STAT < f < POOF, hop=.05 * abs(math.sin((f - GULP) * .5)) * (GULP < f), paws={0: V((BWX - .13, BWY + .06, .05 + .03 * abs(math.sin(f * .9))))} if 1195 < f < 1202 and False else {})
    BO.rotation_euler = (0, .10 * damp(f - 1196, 8, 1.1), 0)
    # ---- a moth flutters out of the bowl
    t = f - MOTH; on = 0 < t < 40; tagv(MO, on)
    if on: u = t / 40; MO.location = V((BWX + .75 * u + .07 * math.sin(t * .5), BWY - .10 + .25 * u, .06 + 1.7 * u ** .9 + .05 * math.sin(t * .8))); MO.rotation_euler = (.5, .2 * math.sin(t * .4), .4); s_ = 1.5 * min(1, t / 3); MO.scale = (s_,) * 3; [setattr(h_, "rotation_euler", (0, 0, (-1) ** j * (.15 + 1.1 * abs(math.sin(t * .9))))) for j, h_ in enumerate(MW)]
    # ---- the statue it dreams of
    k = clamp((f - STAT) / 6); kk = (k + .22 * math.sin(math.pi * k)) * (1 - ss((f - POOF) / 3)) if f > STAT else 0; hide(SOL, kk <= .01); SOL.scale = (1.15 * max(kk, .001),) * 3; SOL.rotation_euler = (0, 0, D2(-14 + 6 * math.sin(f * .08))); burst(ST, f, STAT + 1, (PX, PY - .4, TOPZ + .50), .52, .78, .085, 17); pose_puffs(PF, (PX, PY - .25, TOPZ + .28), .42, (f - POOF) / 15)
    # ---- George kneels with a cookie, later he lifts the white coat
    if f > 1250:
        lift = fade(f, GULP - 2, 1291); GE.at(KX, KY, -64, -.30); mu = DG.HW((0, -.285, .010)); give = fade(f, COOK, BITE - 1); c = V((KX - .24, KY - .20, .56)).lerp(V(mu) + V((.045, -.01, .0)), give); hR = c + V((.075, .0, -.02)); bk = fade(f, BITE + 2, BITE + 7); hR = hR.lerp(V((KX - .24, KY - .22, .52)), bk); hL = V((KX + .05, KY - .26, .50)); hL = hL.lerp(V((KX - .02, KY - .30, 1.12)), lift); hR = hR.lerp(V((KX - .32, KY - .26, 1.08)), lift)
        GE.pose(f, "smile" if f < BITE else "rm_adore" if f < GULP else "tn_glad", armR=hR, armL=hL, legs=KNEEL, head_nod=.14 * (1 - lift), head_tilt=.06 * w, lean=.16 * give * (1 - bk), nb=f > GULP, breathe=True); tagv(CK, f < GULP); CK.location = c; bite = 1 if f < BITE else .62 if f < BITE + 4 else .3; CK.scale = (bite,) * 3; CK.rotation_euler = (0, .2 * w, -.25)
        for i, o in enumerate(CRU):
            t = f - BITE - (4 if i > 4 else 0)
            if 0 < t < 16: r = random.Random(i); o.location = V(mu) + V((r.uniform(-.018, .022) * t, -.02 - .006 * t, .010 * t * r.uniform(.3, 1) - .0032 * t * t)); show(o, 1 - t / 16)
        burst(ST, f, GULP + 1, (DX + .02, DY - .1, .95), .26, .44, .05, 13)
    else: GE.hide(); tagv(CK, False)
    glide(f, CAM, 0, 7, (0, 13, 14) if f < 1167 else (DX, DY, .5) if f > 1235 else (.1, -.3, .7)); W3.set((f - 1284.5) / 14, 0)
KICKS += [(STAT + 2, .35), (POOF, .3), (BITE, .15)]
if __name__ == "__main__": run2(anim)
