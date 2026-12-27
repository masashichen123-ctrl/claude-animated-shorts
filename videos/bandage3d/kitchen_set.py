# The dangerous kitchen of 1920: used by scene_kitchen (day) and scene_night (lamp light). Import after setting BLIGHT.
from bkit import *; from bkit import _em, _hull, _cyl
YB = 2.2; NIGHT = os.environ.get("BLIGHT") == "lampnight"
def ni(c, k=(.50, .46, .92)):
    """colour of the room in the lamp-lit night"""
    if not NIGHT: return c
    v = [int(c[i:i + 2], 16) * q for i, q in zip((1, 3, 5), k)]; return "#%02x%02x%02x" % tuple(int(min(255, x)) for x in v)
def checks(d, S):
    w, h = S; n = 4; q = w / n
    for i in range(n):
        for j in range(n): d.rectangle((i * q, j * q, i * q + q, j * q + q), fill="#f6ead0" if (i + j) % 2 else "#4aa39c")
    for i in range(n + 1): d.line((i * q, 0, i * q, h), fill="#3c7f7c", width=6); d.line((0, i * q, w, i * q), fill="#3c7f7c", width=6)
def tiles_(d, S):
    w, h = S; n = 6; q = w / n; r = random.Random(2); d.rectangle((0, 0, w, h), fill="#fff4dc")
    for i in range(n):
        for j in range(n): c = r.choice(("#ffe2a0", "#ffe2a0", "#ffd98a", "#ffeab8")); d.rounded_rectangle((i * q + 6, j * q + 6, i * q + q - 6, j * q + q - 6), 14, fill=c); d.line((i * q + 24, j * q + 26, i * q + 70, j * q + 26), fill="#fff8e0", width=7)
WLM = T.toon("ks_wall", ni("#ffffff", (.56, .44, .86)), tex=tex("ks_wallp", (768, 768), lambda d, S: wallpaint(d, S, "#f2745c", "#f5806a", "#ffb08a", 6)), shadow=SH); TIM = T.toon("ks_tile", ni("#ffffff", (.60, .52, .84)), tex=tex("ks_tilep", (1024, 1024), tiles_), shadow=SH)
CAB, CABD, TOPM, TRIM, WDT, WDL = bm_("cab", ni("#3f78c8"), shade=(.56, .56, .84)), bm_("cabd", ni("#5a94e0"), shade=(.58, .58, .86)), bm_("top", ni("#fff0d2"), shade=(.80, .72, .84)), bm_("trim", ni("#fff0d2"), shade=(.80, .72, .84)), bm_("wdt", "#d08a48", shade=(.66, .50, .64)), bm_("wdl", "#9a5a34", shade=(.62, .48, .66)); FE = bm_("fe", "#4a4f7a", shade=(.52, .50, .80), gloss=.5); FEL = bm_("fel", "#646ca0", shade=(.54, .52, .82), gloss=.5)
DX0, DX1, DH = 2.62, 3.72, 2.02; DXM = (DX0 + DX1) / 2
def wb(nm, x0, x1, z0, z1, m, k=1.5): o = T.box(nm, (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, YB + .08, (z0 + z1) / 2), m, c="noline"); T.uv_box(o, k)
for i, (a, b) in enumerate(((-6.5, DX0), (DX1, 8.5))): wb(f"wt{i}", a, b, 0, 1.22, TIM, 1.3); wb(f"wu{i}", a, b, 1.22, 5, WLM)
wb("wo", DX0, DX1, DH, 5, WLM); o = T.box("floor", (17, 9.4, .1), (1, -2.5, -.05), T.toon("ks_floor", ni("#ffffff"), tex=tex("ks_floorp", (1024, 1024), checks), shadow=SH), c="noline"); T.uv_box(o, 1.9)
for i, (a, b) in enumerate(((-6.5, DX0 - .12), (DX1 + .12, 8.5))): ib(f"mt{i}", b - a, .10, .07, ((a + b) / 2, YB - .02, 1.24), TRIM, .01, .007); ib(f"mb{i}", b - a, .10, .13, ((a + b) / 2, YB - .02, .055), TRIM, .01, .007)
def arch(nm, x0, x1, h, t, y0, y1, m):
    bm = bmesh.new(); pr = [(x0 - t, -.05), (x0, -.05), (x0, h), (x1, h), (x1, -.05), (x1 + t, -.05), (x1 + t, h + t), (x0 - t, h + t)]; a = [bm.verts.new((x, y0, z)) for x, z in pr]; b = [bm.verts.new((x, y1, z)) for x, z in pr]
    for q, fl in ((a, 1), (b, -1)): [bm.faces.new([q[i] for i in L][::fl]) for L in ((0, 1, 2, 7), (2, 3, 6, 7), (3, 4, 5, 6))]
    [bm.faces.new((a[i], b[i], b[(i + 1) % 8], a[(i + 1) % 8])) for i in range(8)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(nm, bm, m, "noline", smooth=False); _hull(o, .014, taper=0); return o
arch("dframe", DX0 + .02, DX1 - .02, DH - .02, .13, YB - .11, YB + .20, TRIM)
# the world outside, day and night in one picture that can change smoothly
def out_day(d, S):
    w, h = S; gradient(d, S, "#3f9af0", "#9ad4fa", "#e6f6ff"); [d.ellipse((w * x - r, h * y - r * .6, w * x + r, h * y + r * .6), fill="#ffffff") for x, y, r in ((.22, .20, 60), (.30, .17, 76), (.38, .21, 54), (.74, .30, 52), (.82, .27, 66))]; land(d, S, "#5cb84c", "#74c84c", "#ff8a5a", "#c84a3a", "#8fd0f4")
def out_night(d, S):
    w, h = S; gradient(d, S, "#141c54", "#28327c", "#4a4f9c"); r = random.Random(3); [d.ellipse((x - 4, y - 4, x + 4, y + 4), fill="#fff6c0") for x, y in ((r.uniform(0, w), r.uniform(0, h * .5)) for _ in range(40))]; d.ellipse((w * .66, h * .10, w * .82, h * .26), fill="#ffe9a0"); land(d, S, "#2a4a6a", "#34587a", "#6a4a7a", "#4a3468", "#ffd25a")
def land(d, S, g1, g2, hc, rc, wc):
    w, h = S; d.ellipse((-w * .3, h * .56, w * .8, h * 1.3), fill=g1); d.rectangle((w * .56, h * .46, w * .80, h * .70), fill=hc); d.polygon([(w * .52, h * .47), (w * .68, h * .32), (w * .84, h * .47)], fill=rc); d.rectangle((w * .61, h * .52, w * .66, h * .59), fill=wc); d.rectangle((w * .70, h * .52, w * .75, h * .59), fill=wc); d.ellipse((w * .2, h * .64, w * 1.4, h * 1.4), fill=g2)
def mix_emit(name, pa, pb, k=1.):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; [N.remove(n) for n in list(N)]; o = N.new("ShaderNodeOutputMaterial"); e = N.new("ShaderNodeEmission"); mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; e.inputs["Strength"].default_value = k
    for p, s in ((pa, "A"), (pb, "B")): i = N.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(p, check_existing=True); L.new(i.outputs[0], mx.inputs[s])
    L.new(mx.outputs["Result"], e.inputs[0]); L.new(e.outputs[0], o.inputs[0]); mx.inputs["Factor"].default_value = 0.; return m, mx.inputs["Factor"]
SKY, SKYF = mix_emit("ks_sky", tex("ks_day", (900, 900), out_day), tex("ks_night", (900, 900), out_night)); SKYF.default_value = 1. if NIGHT else 0.
WX = -1.62; o = pic("wiv", tex("ks_day", (900, 900), out_day), 1.10, 1.04, (WX, YB - .012, 1.98), d=.02); o.data.materials[0] = SKY
lattice("wif", [(WX - .63, WX - .54), (WX - .018, WX + .018), (WX + .54, WX + .63)], [(1.37, 1.47), (1.965, 1.998), (2.49, 2.58)], YB - .085, YB + .02, TRIM); ib("wis", 1.42, .22, .055, (WX, YB - .10, 1.36), TRIM, .012); ir("crod", (WX - .86, YB - .28, 2.68), (WX + .86, YB - .28, 2.68), .022, GLD); CUR = bm_("curt", ni("#ffc93a", (.62, .48, .80)), shade=(.80, .60, .60))
cloth("cu0", WX - .80, WX - .42, YB - .28, 1.44, 2.66, 4, .035, CUR); cloth("cu1", WX + .42, WX + .80, YB - .28, 1.44, 2.66, 4, .035, CUR)
o = pic("out", tex("ks_day", (900, 900), out_day), 5.4, 5.4, (DXM, 5.4, 1.5), d=.02); o.data.materials[0] = SKY; o = T.box("outg", (5, 3.0, .1), (DXM, 3.90, -.056), T.toon("ks_og", "#ffffff", tex=tex("ks_mead", (1024, 1024), meadow), shadow=(.5, .56, .78)), c="noline"); T.uv_box(o, 2.)
LEAF = _em("leaf"); LEAF.location = (DX1 - .045, YB - .06, 0); dm = T.toon("ks_door", ni("#ffffff"), tex=P.planks("ks_doorp", "#3f9e5a", "#2a6a48", 5, nails=False, knots=False, size=512), shadow=SH); o = box("lfb", 1.00, .07, 1.93, (-.515, 0, 1.0), dm, .012); T.uv_box(o, 1.1); A(LEAF, o, .009)
for z in (.38, 1.62): A(LEAF, box(f"lfs{z}", .88, .03, .12, (-.515, -.045, z), bm_("dstr", "#2f8a4c"), .008), .006)
E_("lfk", (.036, .036, .036), (-.92, -.085, 1.0), GLD, LEAF, .006)
def door(k): LEAF.rotation_euler = (0, 0, D2(112) * k)
# calendar with the year
def cal(d, S): d.rectangle((0, 0, *S), fill="#fffaf0"); d.rectangle((0, 0, S[0], S[1] * .24), fill="#e2402f"); word(d, S, "1920", "#2b1c2e", .34, .03, .02); [d.rectangle((S[0] * (.10 + .118 * i), S[1] * (.74 + .085 * j), S[0] * (.17 + .118 * i), S[1] * (.785 + .085 * j)), fill="#c8bcc8") for i in range(7) for j in range(2)]
CX, CZ = -.42, 2.02; ib("calb", .62, .035, .66, (CX, YB - .030, CZ), WDL, .008, .008); pic("calp", tex("ks_cal", (640, 680), cal), .54, .58, (CX, YB - .062, CZ - .01), d=.014)
PAGES = [Sheet(f"pg{i}", tex("ks_cal", (640, 680), cal), .54, .58, 8, 8, "#fff3d8", .006) for i in range(4)]
def pages(f, T0):
    for i, s in enumerate(PAGES):
        t = f - T0[i] if i < len(T0) else -1; on = 0 <= t < 34
        if not on: s.shape(None, False); continue
        g = t / 34; y0 = YB - .085 - .0185 * t; z0 = CZ - .01 + .035 * t - .0042 * t * t; x0 = CX + (-.052 if i % 2 else -.034) * t
        a = -1.2 * g + .3; b = 2.2 * g * (1 if i % 2 else -1)
        def fn(u, v, a=a, b=b, x0=x0, y0=y0, z0=z0): x, z = (u - .5) * .54, (.5 - v) * .58; y = -.10 * math.sin(min(1, t / 6) * (v * 3.0 + t * .25)) * min(1, t / 5); q = Euler((a * min(1, t / 6), 0, b)).to_matrix() @ V((x, y, z)); return q + V((x0, y0, z0))
        s.shape(fn)
# cupboards along the wall, left
for i, x in enumerate((-3.62, -2.82, -2.02, -1.22, -.42, .38)): ib(f"cb{i}", .80, .50, .74, (x, 1.93, .41), CAB, .012, .008); ib(f"cd{i}", .66, .04, .54, (x, 1.665, .43), CABD, .012, .007); ic(f"ck{i}", .024, .04, (x + (.24 if i % 2 else -.24), 1.632, .52), GLD, X90, .005)
ib("ctop", 4.92, .60, .07, (-1.62, 1.90, .815), TOPM, .014, .009)
lath("cr1", [(0, 0), (.09, 0), (.13, .08), (.13, .20), (.10, .24), (.11, .26), (0, .26)], bm_("crk", "#2fa39a", gloss=.4), (-2.9, 1.95, .845), .008, None, 32); lath("cr2", [(0, 0), (.07, 0), (.10, .06), (.10, .16), (.075, .19), (.085, .21), (0, .21)], bm_("crk2", "#ffc23a", gloss=.4), (-2.62, 1.90, .845), .008, None, 32)
ib("bbox", .46, .28, .22, (-2.12, 1.94, .955), WDT, .04, .008); lath("bowl", [(0, 0), (.08, 0), (.17, .09), (.18, .10), (.165, .10), (.07, .02), (0, .02)], bm_("bowl", "#fff4e4", gloss=.4), (-1.30, 1.90, .845), .008, None, 36); [E_(f"ap{i}", (.055, .055, .052), (-1.30 + .07 * math.cos(i * 2.1), 1.90 + .06 * math.sin(i * 2.1), .955 + .03 * (i == 3)), bm_("apl" + str(i % 2), ("#e2402f", "#8ac83a")[i % 2], gloss=.4), None, .006, seg=18, rings=12) for i in range(4)]
# knife block with eyes
KB = _em("kblk"); KB.location = (.40, 1.88, .85); o = box("kbb", .20, .16, .24, (0, 0, .11), WDT, .015); o.rotation_euler = (-.22, 0, 0); A(KB, o, .008); [A(KB, box(f"kbh{i}", .030, .034, .12, (-.06 + .06 * i, .055, .28 + .015 * (i % 2)), bm_("kfh", "#e2463a"), .008), .006) for i in range(3)]; KBE = Eyes("kbe", .034, 1.05, KB); KBE.e.location = (0, -.095, .145)
# shelf with plates and jars, pots on a rail
ib("shl", 1.42, .26, .05, (1.10, YB - .13, 1.86), WDT, .01); [ib(f"shb{x}", .05, .20, .16, (x, YB - .10, 1.76), WDL, .01, .006) for x in (.55, 1.65)]
for i, (c, h, r) in enumerate((("#4f9ae8", .24, .075), ("#ffd23f", .30, .065), ("#5ab85a", .20, .08), ("#b06af0", .27, .07), ("#ff7a5a", .22, .075))): lath(f"jr{i}", [(0, 0), (r, 0), (r, h * .75), (r * .7, h * .86), (r * .78, h), (0, h)], bm_("jr" + c[1:], ni(c, (.62, .58, .92)), gloss=.5), (.58 + .26 * i, YB - .13, 1.888), .007, None, 24)
ir("rail", (.42, YB - .16, 1.60), (1.78, YB - .16, 1.60), .014, GLD)
def hang(nm, x, r, c, up=.0):
    e = _em(nm); e.location = (x, YB - .20, 1.585); A(e, _cyl(nm + "p", r, .05, (0, 0, -.16 - r), bm_("hp" + c[1:], ni(c, (.62, .55, .90)), gloss=.5), X90), .007); tubes(nm + "h", [[V((0, 0, -.18)), V((0, 0, .02))]], .013, bm_("hp" + c[1:], ni(c, (.62, .55, .90)), gloss=.5), .006, e, 10); return e
HP = [hang("hp0", .62, .115, "#e8894a"), hang("hp1", .92, .090, "#c9ccd8"), hang("hp2", 1.20, .075, "#e8894a")]
# table
TY, TZ = .36, .66; ib("tab", 1.76, .78, .07, (0, TY, TZ - .035), WDT, .02, .010); ib("taba", 1.56, .60, .10, (0, TY, TZ - .11), WDL, .01, .008); [ir(f"tl{x}{y}", (x * .74, TY + y * .29, TZ - .06), (x * .76, TY + y * .30, -.06), .040, WDL, .009) for x in (-1, 1) for y in (-1, 1)]
# stove
SX, SY, SZ = 1.55, .62, .70
ib("st", .80, .66, .60, (SX, SY, .37), FE, .03, .010); ib("stt", .88, .74, .06, (SX, SY, SZ - .03), FEL, .015, .009); [ic(f"stl{x}{y}", .030, .12, (SX + x * .32, SY + y * .25, .02), FE, None, .006) for x in (-1, 1) for y in (-1, 1)]; ib("std", .46, .05, .30, (SX, SY - .345, .36), FEL, .02, .008); box("stf", .34, .02, .11, (SX, SY - .374, .30), flatm("fire2", "#ff9a2a", 1.25)); [box(f"stg{i}", .022, .02, .12, (SX - .12 + .08 * i, SY - .386, .30), FE).__setattr__("visible_shadow", False) for i in range(4)]
STE = Eyes("ste", .034, 1.6, None); STE.e.location = (SX, SY - .385, .445); ic("pipe", .075, 2.6, (SX + .18, SY + .22, 1.98), FEL, None, .010); lath("pipec", [(.075, 0), (.125, .0), (.125, .05), (.075, .05)], FE, (SX + .18, SY + .22, .70), .007, None, 28); [lath(f"rg{i}", [(0, 0), (r, 0), (r, .014), (0, .014)], FE, (x, y, SZ + .001), .006, None, 32) for i, (x, y, r) in enumerate(((SX - .22, SY - .10, .19), (SX + .22, SY - .14, .15)))]
KT = _em("kettle"); KT.location = (SX + .22, SY - .14, SZ + .016); KM = bm_("ket", "#ff9a3a", shade=(.76, .52, .56), gloss=.6); lath("ktb", [(0, 0), (.12, 0), (.135, .04), (.115, .13), (.06, .17), (.055, .185), (0, .19)], KM, ZERO, .008, KT, 36); E_("ktk", (.020,) * 3, (0, 0, .205), FE, KT, .005, seg=14, rings=10); tubes("kts", [[V((.11, 0, .06)), V((.16, 0, .10)), V((.19, 0, .165))]], .026, KM, .007, KT, 12, .017); tubes("kth", [[V((.10 * math.cos(a), 0, .16 + .12 * math.sin(a))) for a in np.linspace(.35, math.pi - .35, 12)]], .012, FE, .006, KT, 10); KTE = Eyes("kte", .026, 1.1, KT); KTE.e.location = (-.01, -.130, .085)
LAMP = lampshade("lamp", 0, .30, 2.28 if not NIGHT else 1.92, .30, "#3fa58a", 3.2); ib("beam", 14.5, .22, .20, (1, 1.2, 3.95), WDL, .02, .012); ib("beam2", 14.5, .22, .20, (1, -1.6, 3.95), WDL, .02, .012); T.box("ceil", (17, 9.4, .1), (1, -2.5, 4.15), bm_("ceil", ni("#f0dcc0"), shade=(.72, .62, .80)), c="noline")
o = T.ell("mat", (.62, .30, .022), (DXM, 1.45, .016), bm_("rmat", "#d8485a"), c="noline", seg=40, rings=10); _hull(o, .007, taper=0)
# table things
BRD = ib("brd", .52, .30, .035, (-.10, .42, TZ + .018), bm_("board", "#f0c080", shade=(.74, .58, .66)), .012, .007); VB = lath("vb", [(0, 0), (.09, 0), (.16, .08), (.17, .09), (.155, .09), (.08, .02), (0, .02)], bm_("vb", "#5aa8e8", gloss=.4), (-.62, .30, TZ + .001), .008, None, 36)
VG = _em("vg"); VG.location = (-.62, .30, TZ); [A(VG, E_(f"tm{i}", (.055, .055, .048), (.06 * math.cos(i * 2.1 + .4), .055 * math.sin(i * 2.1 + .4), .105 + .035 * (i == 3)), bm_("tm" + str(i % 2), ("#e2402f", "#6fb83a")[i % 2], gloss=.5), VG, .006, seg=18, rings=12), 0) for i in range(4)]
# the wall on the left: seen when the camera looks along the room
o = T.box("lwu", (.16, 9.6, 3.78), (-5.08, -2.5, 3.11), WLM, c="noline"); T.uv_box(o, 1.5); o = T.box("lwt", (.16, 9.6, 1.22), (-5.08, -2.5, .61), TIM, c="noline"); T.uv_box(o, 1.3); ib("lmt", .07, 9.4, .07, (-4.98, -2.6, 1.24), TRIM, .01, .007); ib("lmb", .07, 9.4, .13, (-4.98, -2.6, .055), TRIM, .01, .007)
ib("drs", .50, 1.70, .82, (-4.72, -.55, .45), CAB, .012, .009); ib("drt", .58, 1.80, .06, (-4.70, -.55, .885), TOPM, .012, .009); [ib(f"drd{i}", .04, .72, .58, (-4.465, -.97 + .84 * i, .46), CABD, .012, .007) for i in range(2)]
ib("drh", .26, 1.70, .05, (-4.86, -.55, 1.72), WDT, .01, .008); [lath(f"drp{i}", [(0, 0), (.13, .012), (.15, .03), (.14, .035), (0, .018)], bm_("plate" + str(i % 2), ("#fff4e4", "#5aa8e8")[i % 2], gloss=.4), (-4.88, -1.15 + .40 * i, 1.90), .008, None, 32, rot=(0, math.pi / 2 - .16, 0)) for i in range(4)]; lath("drj", [(0, 0), (.10, 0), (.15, .10), (.11, .22), (.12, .28), (0, .28)], bm_("drjm", "#ffc23a", gloss=.4), (-4.70, -.95, .915), .008, None, 32); lath("drj2", [(0, 0), (.08, 0), (.11, .07), (.07, .17), (.08, .21), (0, .21)], bm_("drj2m", "#3fa564", gloss=.4), (-4.70, -.42, .915), .008, None, 32)
