# French words. 953-1123 "The name is two French words squished together: velvet and hook. Soon it was on shoes, on jackets..."
import os; os.environ["BLIGHT"] = "cafe"
from vkit import *; from vkit import _em, _hull, _cyl, _solid
F0, F1 = 953, 1123; TWO, SQ, VEL, HOO, SHOE, STRAP, JACK, CLOSE = 967, 1004, 1032, 1049, 1069, 1088, 1103, 1111; I_ = "#33243a"
# ---------------- a little square in the evening: painted sky and roofs, cafe front, awning
def city(d, S):
    w, h = S; gradient(d, S, "#1f2a70", "#3f3f9c", "#a05ab0", "#ff8f8a", "#ffc48a"); R_ = random.Random(5)
    for i in range(46): x, y, r = R_.uniform(0, w), R_.uniform(0, h * .34), R_.uniform(2, 5); d.ellipse((x - r, y - r, x + r, y + r), fill="#fff3c8")
    d.ellipse((w * .70 - 118, h * .135 - 153, w * .70 + 118, h * .135 + 153), fill="#fff6d0"); [d.ellipse((w * .70 + x - r, h * .135 + (y - r) * 1.3, w * .70 + x + r, h * .135 + (y + r) * 1.3), fill="#f0dfae") for x, y, r in ((-40, -30, 24), (35, 22, 32), (-22, 52, 16), (48, -46, 14))]
    x = -40
    while x < w:
        b = R_.uniform(150, 250); t = h * R_.uniform(.60, .70); c, rf = R_.choice((("#8a6ab8", "#4f3f8a"), ("#a878b8", "#5a4694"), ("#7a62b0", "#463a80"))); d.rectangle((x, t, x + b, h), fill=c); d.polygon([(x - 10, t), (x + 26, t - 70), (x + b - 26, t - 70), (x + b + 10, t)], fill=rf); d.rectangle((x + b * .6, t - 112, x + b * .6 + 34, t - 50), fill=c)
        for i in range(3):
            for j in range(3): wx, wy = x + b * (.16 + .28 * i), t + 40 + 92 * j; d.rounded_rectangle((wx, wy, wx + 30, wy + 52), 12, fill="#ffd97a" if R_.random() < .6 else "#5a4a98")
        x += b + 6
pic("sky", tex("ca_city", (1500, 2000), city), 18, 24, (3.2, 9.5, 7.4), d=.02)
o = T.box("ground", (24, 18, .1), (0, 2, -.05), T.toon("ca_gr", "#ffffff", tex=P.tiles("ca_grp", "#d8b0a8", "#a87a90", 9, bond=.5, seed=2), shadow=SH), c="noline"); T.uv_box(o, 1.6)
YB = 2.1; WL = T.toon("ca_wall", "#ffffff", tex=P.tiles("ca_wallp", "#f2c79a", "#dba67e", 8, bond=.5, seed=4), shadow=SH); o = T.box("front", (3.9, .3, 3.1), (-1.15, YB + .15, 1.55), WL, c="noline"); T.uv_box(o, 1.8); _hull(o, .012, taper=0)
TRI = mv("catrim", "#2f8f86", shade=(.56, .58, .80)); ib("fr0", 3.98, .10, .22, (-1.15, YB - .02, .10), mv("cabase", "#8a5a78"), .01); ib("corn", 4.1, .44, .16, (-1.15, YB + .10, 3.12), TRI, .02)
def inside(d, S):
    w, h = S; gradient(d, S, "#ffcf6a", "#ffe9a8", "#ffc27a"); [d.rectangle((0, h * y, w, h * y + 12), fill="#b0683a") for y in (.34, .56)]; cs = ("#e2466a", "#3f9ad8", "#5ab85a", "#ff8a3c", "#8a5bd8")
    for j, y in enumerate((.34, .56)): [d.rounded_rectangle((w * (.05 + .13 * i), h * y - 74 - 18 * ((i + j) % 2), w * (.05 + .13 * i) + 46, h * y), 12, fill=cs[(i + j) % 5]) for i in range(7)]
window("cw", -2.05, 1.42, 1.35, 1.35, YB, tex("ca_in", (800, 800), inside), TRI, 1.15, 1, 0); ib("door", .92, .08, 2.02, (-.42, YB - .02, 1.01), TRI, .02); pic("dog", tex("ca_in", (800, 800), inside), .62, 1.10, (-.42, YB - .075, 1.32), em=1.15, d=.012); E_("dkn", (.034,) * 3, (-.10, YB - .10, .92), GLD, None, .006)
def awning(x0, x1, y0, y1, z0, z1, n=10):
    bm = bmesh.new(); m1, m2 = mv("aw1", "#e2443a"), mv("aw2", "#fff3dc"); L = (x1 - x0) / n; G = []
    for i in range(n + 1): G.append([bm.verts.new((x0 + L * i, y, z)) for y, z in ((y1, z1), ((y0 + y1) / 2, (z0 + z1) / 2 + .03), (y0, z0))])
    for i in range(n):
        for j in range(2): bm.faces.new((G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j])).material_index = i % 2
        a = [bm.verts.new((x0 + L * (i + k / 8), y0, z0 - .13 - .06 * math.sin(math.pi * k / 8))) for k in range(9)]; bm.faces.new([G[i][2]] + a + [G[i + 1][2]]).material_index = i % 2
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj("awn", bm, m1, "noline", smooth=False); o.data.materials.append(m2); _solid(o, .02); _hull(o, .010, taper=0)
awning(-3.0, .70, .95, YB, 2.28, 2.72)
def plant(nm, x, y, s, fl): lath(nm + "p", [(0, 0), (.16 * s, 0), (.21 * s, .30 * s), (.235 * s, .30 * s), (.235 * s, .37 * s), (0, .36 * s)], mv("cpot", "#d8683a"), (x, y, 0), .009, None, 30); puffball(nm + "g", [(0, 0, .56 * s, .24 * s), (.15 * s, .02, .48 * s, .17 * s), (-.15 * s, 0, .48 * s, .17 * s), (0, 0, .78 * s, .17 * s)], BUSHM2, .010).location = (x, y, 0); [E_(f"{nm}f{i}", (.040 * s,) * 3, (x + .24 * s * math.cos(i * 2.4) * (.5 + .1 * (i % 5)), y - .20 * s, (.42 + .075 * i) * s), mv("fl" + fl[1:], fl), None, .006, seg=12, rings=8) for i in range(6)]
plant("p0", .95, 1.75, 1.15, "#ff5a8a"); plant("p1", -1.22, 1.72, .9, "#ffd23f"); plant("p2", 3.1, 1.5, 1.3, "#ffffff")
# street lamp and a chain of lights
ic("lpf", .10, .16, (1.75, 2.4, .08), INKM, None, 0); ir("lpp", (1.75, 2.4, 0), (1.75, 2.4, 2.75), .035, mv("lpm", "#3a3a78"), .008); lath("lph", [(0, .34), (.05, .32), (.15, .20), (.11, .19), (.08, 0), (0, 0)], mv("lpm", "#3a3a78"), (1.75, 2.4, 2.76), .008, None, 24); E_("lpb", (.085, .085, .10), (1.75, 2.38, 2.88), flatm("lpb", "#fff2b0", 1.5), None, .007); glow("lpg", (1.75, 2.33, 2.88), .75, "#ffe08a", .55)
CH = [V((lerp(-3.0, 3.8, i / 40), 1.7, 3.02 - .34 * math.sin(math.pi * ((i / 40 * 2) % 1)))) for i in range(41)]; tubes("chn", [CH], .010, INKM, 0); [E_(f"chb{i}", (.045, .045, .055), CH[2 + 3 * i] + V((0, 0, -.055)), flatm("chb" + str(i % 3), ("#fff2a0", "#ff9ac0", "#9ae8ff")[i % 3], 1.35), None, .006, seg=14, rings=10) for i in range(13)]
# other tables behind
def table(nm, x, y, r, h, col):
    lath(nm + "t", [(0, h - .05), (r * .96, h - .05), (r, h - .03), (r, h), (0, h)], mv("ctab" + col[1:], col), (x, y, 0), .010, None, 48); ir(nm + "l", (x, y, 0), (x, y, h - .04), .035, IRONP); lath(nm + "f", [(0, 0), (r * .6, 0), (r * .55, .04), (0, .07)], IRONP, (x, y, 0), .008, None, 36)
def chair(nm, x, y, yaw, col):
    e = _em(nm); e.location = (x, y, 0); e.rotation_euler = (0, 0, D2(yaw)); m = mv("cch" + col[1:], col); o = _cyl(nm + "s", .20, .045, (0, 0, .47), m); A(e, o, .009); tubes(nm + "g", [[V((a * .15, b * .15, .47)), V((a * .20, b * .20, -.05))] for a in (-1, 1) for b in (-1, 1)] + [[V((.17 * math.cos(t), .15 + .05 * math.sin(t), .47 + .50 * math.sin(t))) for t in (math.pi * i / 14 for i in range(15))]], .018, m, .007, e, 10)
table("tb", 1.55, 1.15, .36, .72, "#fff3dc"); chair("cha", 2.15, 1.25, -80, "#3f9ad8"); chair("chb", 1.02, 1.30, 70, "#3f9ad8"); table("tc", -2.2, .95, .36, .72, "#fff3dc"); chair("chc", -2.80, 1.05, 70, "#3f9ad8")
# ---------------- the table in front with its two word cards
TX, TY, TZ, TR = 0., -.68, .70, .62; table("tm", TX, TY, TR, TZ, "#fff3dc"); chair("chm", .0, .62, 0, "#3f9ad8")
def cardp(s, col, bg):
    def fn(d, S): w, h = S; d.rectangle((0, 0, w, h), fill=bg); d.rounded_rectangle((16, 16, w - 16, h - 16), 26, outline=col, width=14); word(d, S, s, col, .42, .02, -.02)
    return tex("ca_" + s.lower(), (900, 380), fn)
class Card:
    def __init__(s, nm, txt, col, bg): e = s.e = _em(nm); A(e, box(nm + "b", .42, .05, .19, (0, 0, .095), mv("cd" + bg[1:], bg), .014), .010); pic(nm + "p", cardp(txt, col, bg), .392, .166, (0, -.031, .095), e, d=.008)
CA, CB = Card("cva", "VELOURS", "#a8185a", "#ffd0e2"), Card("cvb", "CROCHET", "#c8641a", "#fff0b0")
# velvet cloth: a soft hanging square with folds; the crochet hook with a bit of yarn
VC = Dyn("velv", 15 * 13, [(j * 15 + i, j * 15 + i + 1, (j + 1) * 15 + i + 1, (j + 1) * 15 + i) for j in range(12) for i in range(14)], mv("velvm", "#d02a74", shade=(.52, .34, .60), gloss=.35)); VR = Tube("velr", 55, .0095, INKM, .0001, 6); hide(VR.b.o, True); VRI = list(range(15)) + [j * 15 + 14 for j in range(1, 13)] + [12 * 15 + i for i in range(13, -1, -1)] + [j * 15 for j in range(11, -1, -1)] + [0]; VRI = VRI[:55] if len(VRI) >= 55 else VRI + [VRI[-1]] * (55 - len(VRI))
CK = _em("ck"); CKM = mv("ckm", "#ffc23a", shade=(.80, .54, .50), gloss=.6); tubes("ckb", [[V((0, 0, -.20)), V((0, 0, .10)), V((0, 0, .24))] + [V((.036 - .036 * math.cos(D2(t)), 0, .24 + .036 * math.sin(D2(t)))) for t in range(20, 211, 19)]], .017, CKM, .007, CK, 14); A(CK, _cyl("ckh", .030, .19, (0, 0, -.13), mv("ckg", "#3fae8a")), .007); YB_ = _em("yarn"); E_("yaw", (.10,) * 3, (0, 0, .10), mv("yarn", "#ff8a3c"), YB_, .009); tubes("yal", [[V((.101 * math.cos(t) * math.cos(a) , .101 * math.sin(t), .10 + .101 * math.cos(t) * math.sin(a))) for t in (math.tau * i / 28 for i in range(29))] for a in (.2, .5, .8, 1.9, 2.2)], .0045, mv("yarnd", "#c85a1a"), 0, YB_, 6)
# ---------------- shoe with a strap, jacket with a front that closes: seen big, in a second corner of the square
QX = 5.2; ib("bench", 1.9, .46, .07, (QX - .15, .80, .50), WOODP, .02); [ib(f"bnl{x}", .10, .40, .50, (QX - .15 + x * .75, .80, .235), IRONP, .012) for x in (-1, 1)]; tubes("bnb", [[V((QX - .15 + x * .8, 1.0, .5)), V((QX - .15 + x * .8, 1.10, 1.02))] for x in (-1, 1)], .025, IRONP, .008); [ib(f"bns{z}", 1.86, .05, .12, (QX - .15, 1.07 + .06 * i, z), WOODP, .012) for i, z in enumerate((.70, .92))]
puffball("hed", [(QX - 3.0 + .42 * i, 2.7 + .1 * (i % 2), .40 + .10 * (i % 3), .46) for i in range(15)], BUSHM2, .014, .9); [E_(f"hdf{i}", (.055,) * 3, (QX - 2.6 + .37 * i, 2.22 + .05 * (i % 2), .35 + .17 * ((i * 2) % 4)), mv("fl" + ("ff5a8a", "ffffff", "ffd23f")[i % 3], ("#ff5a8a", "#ffffff", "#ffd23f")[i % 3]), None, .007, seg=12, rings=8) for i in range(15)]
finish_uv(); sc.view_settings.exposure = .05
GE = george("ge", cap=True); DS = Pet("dogt"); WT = coll1("wt"); KD = boy("kd"); ST = starset(8); W2 = ClothWipe("cwv", velvet_tex()); FL = Flash("#fff6d0")
SHM_ = mv("shoe", "#2f8fe0", shade=(.56, .56, .80)); SHO = []
for i in (0, 1):
    e = _em(f"sho{i}"); bm = T.bm_sphere(1, 28, 20)
    for v in bm.verts: x, y, z = v.co; v.co = V((x * .070 * (1 - .10 * y), y * .125 - .040, max(-.30, z) * (.072 + .030 * max(0, y)) + .042))
    A(e, T.mesh_obj(f"shu{i}", bm, SHM_, "noline"), .009); o = T.mesh_obj(f"shs{i}", T.bm_cyl(1, 1, 30), mv("sole", "#fff8ea"), "noline"); o.scale = (.077, .134, .034); o.location = (0, -.040, .016); A(e, o, .008); E_(f"shc{i}", (.052, .050, .028), (0, -.135, .052), mv("sole", "#fff8ea"), e, .007); SHO.append(e)
STP = Strip("strap", .30, .058, .014, mv("strp", "#ffc23a"), 24); STP2 = [tubes(f"stt{i}", [hook_path((.0, y, 0), .024, .007, 0) for y in (-.018, .0, .018)], .0028, HOOKM, .0018, None, 6) for i in range(5)]; [setattr(o, "rotation_mode", "QUATERNION") for o in STP2]; PAD_ = box("spad", .012, .052, .058, ZERO, LOOPM, .003, c="noline"); _hull(PAD_, .004, taper=0); PAD_.parent = SHO[0]; PAD_.location = (.0705, -.030, .075)
# jacket halves lie round the boy's body; the right one swings shut
fr = lambda x, z: -math.sqrt(max(0, 1 - (x / .158) ** 2)) * .138
def half(nm, sx):
    bm = bmesh.new(); G = []
    for i in range(13):
        a = math.pi * i / 12; G.append([bm.verts.new((sx * (.004 + 0) + sx * .176 * math.sin(a) * (1 - .22 * t ** 3) * (1 if 0 < i < 12 else 0) , -.158 * math.cos(a) * (1 - .22 * t ** 3), lerp(-.155, .155, t))) for t in (j / 8 for j in range(9))])
    [bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1])) for i in range(12) for j in range(8)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(nm, bm, mv("jack", "#7a4fd0", shade=(.56, .50, .80)), "noline"); _solid(o, .016); _hull(o, .008, taper=0); e = _em(nm + "e"); e.parent = KD.ch.torso; e.location = (0, 0, .01); h = _em(nm + "h"); h.parent = e; h.location = (sx * .172, .02, 0); o.parent = h; o.location = (-sx * .172, -.02, 0); return h, o
JL, JR = half("jl", 1), half("jr", -1); JK = [(tubes(f"jh{i}", [hook_path((-.012, 0, z), .026, .0075, 0) for z in ZERO[:1]], .0032, HOOKM, .002, None, 6)) for i in range(4)]; JB = [box(f"jlb{i}", .040, .010, .045, ZERO, LOOPM, .004, c="noline") for i in range(4)]
for i, (a, b) in enumerate(zip(JK, JB)): z = -.10 + .066 * i; a.parent = JR[0]; a.location = (.172 + .012, -.180, z); a.rotation_euler = (math.pi / 2, 0, 0); b.parent = JL[0]; b.location = (-.172 + .026, -.190, z); _hull(b, .004, taper=0)
CAM = [(953, (.05, -3.55, 1.32), (0, 0, 1.0), 41), (980, (.0, -3.15, 1.24), (0, 0, 1.0), 41), (SQ, (.0, -2.65, 1.14), (0, -.2, .98), 40), (1026, (-.02, -2.95, 1.14), (-.03, -.2, 1.0), 41), (1050, (.12, -3.0, 1.16), (.08, -.2, 1.0), 41), (1063, (.50, -3.1, 1.16), (.60, .1, .95), 41), (1072, (QX - .16, -1.75, .86), (QX + .02, .5, .72), 41), (1096, (QX + .12, -1.42, .82), (QX + .06, .5, .69), 41), (1104, (QX + .08, -2.3, 1.05), (QX + .02, .5, .90), 41), (1113, (QX + .02, -2.15, 1.12), (QX + .02, .5, .93), 41), (1121, (6.75, 1.2, 9.2), (6.8, 9.5, 16.16), 18), (1124, (6.75, 1.3, 9.3), (6.8, 9.5, 16.16), 15)]
def anim(f):
    reset(ST); w = math.sin(f * .2); tab = f < 1072; q2 = f > 1058
    tagv(DS.root, tab)
    # ---- two words, squeezed into one
    u1, u2 = fade(f, 957, 966), fade(f, 972, 982); pr = fade(f, SQ - 9, SQ); sq = 1 - .30 * bump(f, SQ + 1, 6) - .14 * fade(f, SQ - 1, SQ + 4) * (1 - fade(f, 1026, 1031)) + .10 * damp(f - SQ - 6, 6, .9); back = fade(f, 1023, 1030); gx = lerp(.265, .206 * sq, pr); gx = lerp(gx, .235, back); hopa, hopb = .26 * (1 - u1), .26 * (1 - u2)
    for c, sx, u, hp in ((CA, -1, u1, hopa), (CB, 1, u2, hopb)): c.e.location = (TX + sx * gx + sx * .35 * (1 - u), TY + .40, TZ + .004 + .12 * math.sin(math.pi * u) * (1 - u)); c.e.scale = (max(.001, min(1, u * 1.4)) * sq, 1, min(1, u * 1.4) * (1 + .5 * (1 - sq))) if u > 0 else ZERO; c.e.rotation_euler = (-.10, 0, sx * -.10 * (1 - pr) - sx * .06 * back)
    burst(ST, f, 965, (TX - .32, TY + .30, TZ + .10), .20, .28, .045, 12); burst(ST, f, 981, (TX + .32, TY + .30, TZ + .10), .20, .28, .045, 12); burst(ST, f, SQ + 1, (TX, TY + .30, TZ + .08), .40, .54, .055, 15, 0, .30)
    # ---- velvet and hook held up
    v1 = fade(f, VEL - 9, VEL); h1 = fade(f, HOO - 9, HOO); vx, vz = lerp(-.10, -.41, v1), lerp(.66, 1.17, v1); HV = V((vx, -.11 + .06 * (1 - v1), vz + .02 * w)); hide(VC.o, v1 <= 0 or f > 1071); VR.set([(0, 0, 0)] * 55, v1 > 0 and f <= 1071); hide(VR.b.o, True)
    if v1 > 0:
        co = []
        for j in range(13):
            for i in range(15): a, b = i / 14 - .5, j / 12; s_ = lerp(.35, 1, ss(b * 2.2)); co.append((HV.x + a * .28 * s_ + .02 * b * math.sin(f * .18 + b * 2), HV.y - .02 + .028 * math.sin(a * 17 + b * 2) * min(1, b * 3 + .2) + .02 * b * math.sin(f * .2 + a * 4), HV.z + .03 - (.36 * b + .06 * abs(a) * 2 * (1 - b)) * min(1, v1 * 1.2)))
        VC.set(co); VR.set([co[i] for i in VRI]); hide(VR.b.o, True)
    HK_ = V((lerp(.12, .41, h1), -.11 + .06 * (1 - h1), lerp(.66, 1.10, h1) - .02 * w)); CK.location = HK_ + V((0, -.02, .10)); CK.rotation_euler = (0, .16 + .22 * math.sin(f * .33) * h1, 0); CK.scale = (max(.001, min(1, h1 * 1.5)) * 1.15,) * 3; hide(CK, False); tagv(CK, h1 > 0 and tab); YB_.location = (1.50, 1.05, .724); tagv(YB_, tab)
    burst(ST, f, VEL + 1, (-.48, -.2, 1.0), .15, .24, .05, 13) if VEL + 1 < f < VEL + 18 else None; burst(ST, f, HOO + 1, (.50, -.2, 1.26), .12, .20, .05, 13) if f > HOO + 1 else None
    if tab:
        GE.at(0, .12, 0); hA = V((TX - gx - .215 * sq, TY + .41, TZ + .10)); hB = V((TX + gx + .215 * sq, TY + .41, TZ + .10)); hold = fade(f, SQ - 15, SQ - 9) * (1 - back); idle = lambda sx: V((sx * .27, -.14, TZ + .06 + .03 * math.sin(f * .3 + sx)))
        pt1 = bump(f, 964, 10); pt2 = bump(f, 980, 10); aR = idle(-1).lerp(V((-.36, -.10, TZ + .30)), pt1).lerp(hA, hold); aL = idle(1).lerp(V((.36, -.10, TZ + .30)), pt2).lerp(hB, hold)
        if v1 > 0: aR = aR.lerp(HV + V((0, .0, .035)), fade(f, VEL - 9, VEL - 6))
        if h1 > 0: aL = aL.lerp(HK_ + V((0, 0, .0)), fade(f, HOO - 9, HOO - 6))
        ex = "dl_wink" if f < 970 else "happy" if f < SQ - 14 else "ck_strain" if f < SQ + 7 else "dl_joy" if f < 1026 else "smug" if f < 1044 else "gr_awe"; GE.pose(f, ex, armL=aL, armR=aR, head_tilt=.10 * bump(f, 964, 12) - .10 * bump(f, 980, 12) + .04 * w + .08 * v1 * (1 - h1) - .06 * h1, head_nod=.14 * hold, lean=.10 * hold, nb=f > SQ - 16, look=-1 if VEL - 4 < f < VEL + 8 else 1 if HOO - 4 < f < HOO + 8 else 0)
        DS.pose(f, .92, .10, .0, -24, "sit", look=(-.6, .5), hy=-.3 + .2 * bump(f, SQ, 12), mouth="open", pant=True, brow="up" if f > SQ - 2 else None, ear=.4 * damp(f - SQ, 8, .7), tilt=.18 * bump(f, 1036, 14) - .16 * bump(f, 1054, 12)); 
    else: GE.hide()
    WT.hide() if f > 1075 else (WT.at(-1.75, 1.35, 20), WT.pose(f, "smile" if f < SQ else "gr_awe", head_yaw=.35, armL=(.14, -.30, .78), armR=(-.18, -.10, .55)))
    # ---- the boy on the bench: strap over the shoe; then he stands up and his jacket closes
    if q2:
        st = fade(f, 1097, 1103); seat = 1 - st; kx, ky = QX, lerp(.62, .38, st); tw = .02 * math.sin(f * .35) * seat; k_ = .86; KD.at(kx, ky, lerp(-14, 0, st), lerp(.17, 0, st) + .06 * math.sin(math.pi * st)); cl = eo((f - STRAP) / 5, 2) if f > STRAP else 0; ap = fade(f, 1078, STRAP - 2)
        fa, fb = (.10, -.56, .22 + tw), (-.10, -.46, .08); lg = (tuple(V(fa).lerp(V((.085, 0, 0)), st)), tuple(V(fb).lerp(V((-.085, 0, 0)), st))); bpy.context.view_layer.update()
        for i, e in enumerate(SHO): p = V(lg[i]); W_ = V((kx, ky, KD.z if hasattr(KD, "z") else 0)) + Matrix.Rotation(D2(lerp(-14, 0, st)), 3, "Z") @ (p * k_); e.location = W_ + V((0, 0, -.004 if st == 1 else 0)); e.rotation_euler = (lerp(-.12 if i == 0 else -.2, 0, st), 0, lerp(D2(-14) + (-.85 if i == 0 else 0), 0, st)); e.scale = (1.0,) * 3
        bpy.context.view_layer.update(); M0 = SHO[0].matrix_world; opn = (1 - cl); pts = []; p = V((-.083, -.028, .060)); a = 0
        for i in range(25):
            s_ = i / 24; pts.append(p.copy()); wr = D2(90) - lerp(D2(10), D2(188), clamp((s_ - .04) / .87)); op_ = D2(105 + 14 * math.sin(f * .5) * opn) - D2(40) * s_; th = lerp(wr, op_, opn); p = p + V((math.cos(th), 0, math.sin(th))) * (.30 / 24)
        pts = [V((q.x, q.y, .060 + (q.z - .060) * lerp(.72, 1, opn))) for q in pts]; STP.set([M0 @ q for q in pts], (M0.to_3x3() @ V((0, 1, 0))).normalized())
        for i, o in enumerate(STP2): j = 15 + 2 * i; nn = -V(STP.N[j]); nn = nn if (M0.to_3x3().inverted() @ nn).dot(V((1, 0, -.2)) if opn > .5 else V((-1, 0, 0))) > 0 else -nn; dd = V(STP.D[j]); o.location = V(STP.P[j]) + nn * .006; o.rotation_quaternion = Matrix((dd, nn.cross(dd), nn)).transposed().to_quaternion(); hide(o, cl > .85); [hide(c, cl > .85) for c in o.children]
        burst(ST, f, STRAP + 3, tuple(M0 @ V((0, -.10, .10))), .14, .24, .032, 13) if f > STRAP + 2 and f < STRAP + 20 else None
        endp = M0 @ pts[-1]; j2 = fade(f, 1104, CLOSE - 1); jc = eo((f - CLOSE + 4) / 5, 2) if f > CLOSE - 4 else 0
        kp = dict(legs=lg, lean=.30 * seat * ap * (1 - fade(f, STRAP + 5, STRAP + 10)), head_nod=.25 * seat * (1 - fade(f, STRAP + 5, STRAP + 10)), nb=f > 1080); KD.pose(f, "happy", **kp)          # the body first: the hands go to where the jacket is in THIS frame
        [setattr(h, "rotation_euler", (0, 0, sx * lerp(1.15 + .05 * w, 0, jc))) for (h, o), sx in ((JL, 1), (JR, -1))]; bpy.context.view_layer.update(); eL = JL[0].matrix_world @ V((-.150, -.190, .02)); eR = JR[0].matrix_world @ V((.150, -.190, .02))
        sitR = V((QX + .02, ky - .30, .62)); aL = endp + V((.0, -.012, .01)); aL = aL.lerp(V((kx + .26, ky - .2, .60)), fade(f, STRAP + 5, STRAP + 9)); aR = V((QX - .30, ky - .02, .58)); aL = aL.lerp(eL, fade(f, 1099, 1104)); aR = aR.lerp(eR, fade(f, 1099, 1104)); up = fade(f, CLOSE + 3, CLOSE + 8); aL = aL.lerp(V((kx + .30, ky - .1, 1.24)), up); aR = aR.lerp(V((kx - .30, ky - .1, 1.24)), up)
        KD.pose(f, "happy" if f < 1082 else "gr_awe" if f < STRAP + 1 else "dl_joy" if f < 1102 else "happy" if f < CLOSE else "laugh", armL=aL, armR=aR, **kp)
        burst(ST, f, CLOSE + 1, (QX, .1, .72), .30, .44, .06, 14, 0, .1) if f > CLOSE + 1 else None
    else: KD.hide(); [setattr(e, "location", (0, 0, -9)) for e in SHO]; STP.set([V((0, 0, -9 - .01 * i)) for i in range(25)], V((0, 1, 0))); [setattr(o, "location", (0, 0, -9)) for o in STP2]
    glide(f, CAM, 0, 6, (TX, TY, .9) if f < 1064 else (QX, .3, .5) if f < 1100 else (QX, .3, .9) if f < 1116 else (QX + 4, 9, 12)); W2.set((f - 945.5) / 14, 180); FL.set(fade(f, 1120, 1123) * 1.12)
KICKS += [(SQ + 1, .5), (STRAP + 4, .35), (CLOSE, .35)]
if __name__ == "__main__": run2(anim)
