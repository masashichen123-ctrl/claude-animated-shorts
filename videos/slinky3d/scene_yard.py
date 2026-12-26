# The engineer's test shop in a shipyard hall. 78-270 "In 1943, an engineer named Richard James was working with springs, to keep equipment steady on rocking ships."   271-397 "Then, one got knocked off a shelf. But it didn't just fall. It walked!"
import os; os.environ["BLIGHT"] = "sea"
from kit import *; from kit import _em, _hull, _cyl
# ---------------- hall
YB = 2.7; BR = ttex("yd_br", P.brick("sl_yd_brick", "#d2603c", "#a84a34", 14, 5, seed=4)); STE = tn("yd_ste", "#2f6fb0"); STEL = tn("yd_stel", "#4a90d0"); CRM = tn("yd_crm", "#ffeccb"); TEA = tn("yd_teal", "#1f8f8c")
FL = ttex("yd_fl", P.planks("sl_yd_floor", "#c9965c", "#82583c", 6, joints=True, size=1024))
wb("floor", 10, 8, .1, (1.2, -.7, -.05), FL, 1.7); wb("lwall", .15, 8, 5.4, (-3.1, -.7, 2.6), BR, 1.8); wb("rwall", .15, 8, 5.4, (5.2, -.7, 2.6), BR, 1.8)
WX0, WX1, WZ0, WZ1 = -1.95, .95, 1.18, 3.15
wb("bw1", 1.2, .16, 5.4, (WX0 - .6, YB + .08, 2.6), BR, 1.8); wb("bw2", 4.3, .16, 5.4, (WX1 + 2.15, YB + .08, 2.6), BR, 1.8); wb("bw3", WX1 - WX0 + .1, .16, WZ0 + .05, ((WX0 + WX1) / 2, YB + .08, (WZ0) / 2 - .02), BR, 1.8); wb("bw4", WX1 - WX0 + .1, .16, 2.2, ((WX0 + WX1) / 2, YB + .08, WZ1 + 1.05), BR, 1.8)
for i, (x0, x1) in enumerate(((-3.1, WX0 - .06), (WX0 - .1, WX1 + .1), (WX1 + .06, 5.2))): wb(f"dado{i}", x1 - x0 + .02, .05, .80, ((x0 + x1) / 2, YB - .015 - .002 * i, .40), TEA); 
wb("dador", 8.4, .12, .08, (1.05, YB - .05, .84), CRM)
w3 = (WX1 - WX0) / 3; lattice("win", [(WX0 - .10, WX0 + .06), (WX0 + w3 - .035, WX0 + w3 + .035), (WX0 + 2 * w3 - .035, WX0 + 2 * w3 + .035), (WX1 - .06, WX1 + .10)], [(WZ0 - .10, WZ0 + .06), (WZ0 + 1.0, WZ0 + 1.07), (WZ1 - .06, WZ1 + .10)], YB - .10, YB + .10, CRM); wb("sill", WX1 - WX0 + .5, .26, .08, ((WX0 + WX1) / 2, YB - .10, WZ0 - .14), CRM)
for x in (-2.55, 1.45, 4.3): hb(f"col{x}", .22, .20, 5.2, (x, YB - .14, 2.55), STE, .02, .010); hb(f"colf{x}", .34, .26, .24, (x, YB - .16, .10), STEL, .02, .009)
hb("beam", 8.3, .30, .30, (1.05, YB - .30, 4.05), STE, .02, .012); wb("ceil", 10, 8, .1, (1.2, -.7, 5.2), STE)
# outside: sky, harbour, big ship
SKY = T.emit_tex if False else None
def sky(d, S_):
    grad(d, S_, "#2f86e6", "#7cc4fa", "#dff3ff"); w, h = S_
    for x, y, r in ((.14, .22, .06), (.20, .19, .08), (.27, .23, .06), (.62, .33, .05), (.68, .30, .07), (.75, .34, .05), (.90, .14, .06)): d.ellipse((w * (x - r), h * y - w * r * .5, w * (x + r), h * y + w * r * .4), fill="#ffffff")
picture("sky", tex("sl_yd_sky", (1400, 900), sky), 26, 16, (-1, 24, 6.5), c="noline", d=.05); wb("water", 26, 21, .05, (-1, 13.6, -.55), tn("yd_wat", "#2f9ad0"), c="noline"); wb("quay", 12, 1.6, .5, (0, 3.75, .05), tn("yd_quay", "#c9b8a8")); 
for i in range(7): wv = T.ell(f"wv{i}", (.8, .10, .03), (-5.4 + i * 1.6, 5.4 + (i * 1.7) % 2.4, -.52), tn("yd_wav", "#a8e0f6"), c="noline", seg=20, rings=8)
SH = _em("ship"); SH.location = (-.6, 10, -.5); HUL = mt("yd_hul", "#9aa6b8", shade=(.60, .60, .80)); HUR = mt("yd_hur", "#d8433a"); DEC = mt("yd_dec", "#c8d2de")
def hull_part(n, z0, z1, k0, k1, m):
    bm = bmesh.new(); R_ = []
    for z, k in ((z0, k0), (z1, k1)): R_.append([bm.verts.new((x * (1 + .06 * (k - 1)), y * k, z)) for x, y in ((-4.6 - .9 * (k - .8), 0), (-3.2, .9), (-1.2, 1.25), (3.8, 1.25), (4.6, .8), (4.6, -.8), (3.8, -1.25), (-1.2, -1.25), (-3.2, -.9))])
    for j in range(9): bm.faces.new((R_[0][j], R_[0][(j + 1) % 9], R_[1][(j + 1) % 9], R_[1][j]))
    bm.faces.new(R_[0]); bm.faces.new(R_[1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(n, bm, m, "noline", smooth=False); o.parent = SH; _hull(o, .035, taper=0); return o
hull_part("h0", -.5, .62, .78, .86, HUR); hull_part("h1", .55, 2.9, .85, 1.0, HUL); hull_part("h2", 2.82, 3.02, 1.04, 1.04, DEC)
for i, (sx, sy, sz, x, z, c) in enumerate(((3.4, 1.7, .95, 1.2, 3.42, "#e9eef4"), (2.3, 1.5, .80, .8, 4.24, "#d5dde8"), (1.3, 1.3, .55, .5, 4.88, "#e9eef4"))): hb(f"su{i}", sx, sy, sz, (x, 0, z), mt("su" + c[1:], c, shade=(.62, .62, .82)), .04, .03, SH)
for i in range(4): hb(f"swn{i}", .32, .1, .26, (.02 + i * .52, -.76, 4.30), mt("yd_swn", "#2c4a80"), .02, .02, SH)
for i in range(7): lth(f"ph{i}", [(0, .05), (.15, .05), (.15, -.05), (0, -.05)], mt("yd_swn", "#2c4a80"), (-2.6 + i * .95, -1.20 if i > 0 else -1.02, 2.15), .025, SH, 20, rot=X90)
lth("fun", [(0, -.1), (.42, -.1), (.36, 1.3), (.28, 1.3), (.26, 1.1), (0, 1.1)], mt("yd_fun", "#f0a92e"), (2.1, 0, 3.9), .03, SH, 28); lth("fun2", [(.375, .98), (.41, .98), (.40, 1.32), (.365, 1.32)], mt("yd_fub", "#2b2a4a"), (2.1, 0, 3.9), .02, SH, 28)
hrod("mast", V((-.2, 0, 4.9)), V((-.2, 0, 7.4)), .06, HUL, .025, SH); hrod("mast2", V((-1.0, 0, 6.6)), V((.6, 0, 6.6)), .045, HUL, .022, SH); hrod("mast3", V((-3.0, 0, 2.9)), V((-3.0, 0, 5.4)), .055, HUL, .025, SH)
# ---------------- shop furniture along the back wall: long bench, pegboard, blueprints, shelf with springs
WD = tn("yd_wd", "#a85a34"); WDL = tn("yd_wdl", "#e39a4e")
def blueprint(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#2a63c4"); c = "#dcecff"
    for i in range(1, 9): d.line((0, h * i / 9, w, h * i / 9), fill="#3a76d8", width=3); d.line((w * i / 9, 0, w * i / 9, h), fill="#3a76d8", width=3)
    for i in range(6): d.ellipse((w * .28, h * (.18 + .09 * i), w * .72, h * (.18 + .09 * i) + h * .16), outline=c, width=9)
    d.line((w * .18, h * .22, w * .18, h * .78), fill=c, width=7); d.line((w * .14, h * .22, w * .22, h * .22), fill=c, width=7); d.line((w * .14, h * .78, w * .22, h * .78), fill=c, width=7)
def sheet2(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#fff4d8"); d.arc((w * .12, h * .30, w * .62, h * .92), 180, 360, fill="#d8433a", width=14); d.arc((w * .40, h * .42, w * .90, h * .92), 180, 360, fill="#2a63c4", width=14); d.line((w * .08, h * .68, w * .92, h * .68), fill="#3a3050", width=8)
picture("bp", tex("sl_yd_bp", (420, 520), blueprint), .62, .78, (1.98, YB - .035, 1.98), d=.03); picture("bp2", tex("sl_yd_bp2", (420, 320), sheet2), .56, .42, (2.72, YB - .035, 2.15), d=.03)
peg = wb("peg", 1.15, .05, .95, (3.45, YB - .03, 1.95), WDL)
for i, (x, z) in enumerate(((3.08, 2.15), (3.30, 2.15), (3.52, 2.15), (3.78, 2.15))): hrod(f"hm{i}", V((x, YB - .10, z - .42)), V((x, YB - .10, z)), .020, WD if i != 2 else TEA, .007); hb(f"hh{i}", (.20, .10, .07, .22)[i], .07, (.09, .16, .20, .07)[i], (x, YB - .10, z + .05), mt("yd_iron", "#8792ac"), .012, .007)
hb("shelf", 2.2, .30, .055, (2.95, YB - .17, 1.22), WDL, .01, .009)
minis = []
for i, (x, k, sq) in enumerate(((2.10, .62, 1.0), (2.48, .50, 1.9), (2.84, .70, .9), (3.24, .48, 2.4), (3.62, .60, 1.3))): m = Spring(f"mi{i}", N=5 + i % 3, R=.165, mat=(RUSTY, RUSTI) if i % 2 else None, ol=.010); m.stack((x, YB - .19, 1.25), sq * 1.25, k=k, yaw=90); minis.append(m)
pot("ypl", (4.62, 1.9, 0), 1.7, "#2f6fb0", "#3fb060"); lth("bar", [(0, 0), (.26, 0), (.31, .22), (.31, .50), (.26, .74), (.22, .74), (.22, .70), (0, .70)], mt("yd_bar", "#ffb52e"), (3.95, 1.85, 0), .010); [torus(f"bah{i}", .305, .018, (3.95, 1.85, z), (0, 0, 0), mt("yd_iron", "#8792ac"), c="noline", seg=36) for i, z in enumerate((.20, .52))]
hb("cr0", .72, .60, .56, (-2.35, 1.9, .28), mt("yd_cr", "#e39a4e"), .015, .010); hb("cr1", .54, .48, .42, (-2.38, 1.92, .78), mt("yd_cr1", "#c8763c"), .015, .010); [hb(f"crs{i}", .74, .03, .07, (-2.35, 1.585, z), mt("yd_crs", "#a85a34"), .008, .006) for i, z in enumerate((.10, .46))]
LMP = [pendant(f"lm{i}", (x, 1.35, 2.72), 2.4, c, 1.15) for i, (x, c) in enumerate(((-1.25, "#ffc23a"), (1.55, "#ffc23a"), (3.4, "#ffc23a")))]
for i, l in enumerate(LMP): l.location.z = 4.6; [setattr(o, "location", o.location + V((0, 0, -1.9))) for o in l.children]
# ---------------- rocking table with the level instrument
PX, PY = -.36, .85; hb("tb", 1.02, .62, .09, (PX, PY, .09), STE, .015, .010); hb("tb2", .20, .44, .34, (PX, PY, .29), STEL, .02, .010); [hb(f"tbw{i}", .14, .70, .10, (PX + s * .42, PY, .05), STE, .015, .009) for i, s in enumerate((-1, 1))]
PL = _em("pl"); PL.location = (PX, PY, .52); hb("plb", 1.06, .60, .07, (0, 0, .035), mt("yd_plb", "#ffb52e"), .015, .010, PL); hb("plr", 1.10, .05, .05, (0, -.31, .04), mt("yd_plr", "#d8433a"), .012, .008, PL); ax = lth("axl", [(0, -.36), (.055, -.36), (.055, .36), (0, .36)], mt("yd_iron", "#8792ac"), (0, 0, 0), .008, PL, 20, rot=X90)
hrod("hd1", V((.50, -.0, .035)), V((.66, 0, .035)), .022, mt("yd_iron", "#8792ac"), .007, PL); lth("hd2", [(0, -.05), (.036, -.05), (.042, 0), (.036, .05), (0, .05)], mt("yd_plr", "#d8433a"), (.68, 0, .035), .007, PL, 18, rot=(0, math.pi / 2, 0))
IN = _em("ins"); hb("inb", .50, .34, .34, (0, 0, .17), mt("yd_inb", "#2f9c96", gloss=.4), .035, .011, IN); hb("inp", .54, .38, .05, (0, 0, -.005), mt("yd_inp", "#8a4a30"), .012, .009, IN)
def dial(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#fff6e0"); c = "#2a2240"
    for i in range(9): a = math.pi * (1 + i / 8); d.line((w / 2 + w * .34 * math.cos(a), h * .62 + w * .34 * math.sin(a), w / 2 + w * .44 * math.cos(a), h * .62 + w * .44 * math.sin(a)), fill=c, width=12)
    d.pieslice((w * .2, h * .32, w * .8, h * .92), 250, 290, fill="#5fc25a")
dl = lth("dlr", [(.135, -.012), (.165, -.012), (.165, .035), (.135, .035)], GLD, (0, -.170, .19), .007, IN, 40, rot=X90); dd = lathe("dlf", [(0, .012), (.142, .012), (.142, -.01), (0, -.01)], T.toon("sl_dial", "#ffffff", tex=tex("sl_yd_dial", (400, 400), dial), shadow=(.85, .80, .90)), "noline", 40, smooth=False); dd.rotation_euler = X90; dd.location = (0, -.172, .19); dd.parent = IN; T_uv = dd.data.uv_layers.new(name="UVMap") if not dd.data.uv_layers else dd.data.uv_layers[0]
for lp in dd.data.loops: v = dd.data.vertices[lp.vertex_index].co; T_uv.data[lp.index].uv = (.5 + v.x / .30, .5 + (-v.y if False else v.y) / .30)
NED = _em("ned"); NED.parent = IN; NED.location = (0, -.192, .155); hb("nd", .016, .008, .125, (0, 0, .055), mt("yd_plr", "#d8433a"), .002, .003, NED); q = lth("ndc", [(0, .008), (.020, .008), (.020, -.008), (0, -.008)], INKT, (0, 0, 0), 0, NED, 16, rot=X90)
CUP = _em("cup"); CUP.parent = IN; CUP.location = (.10, .03, .345); lth("cpb", [(0, 0), (.045, 0), (.056, .10), (.048, .10), (.042, .07), (0, .07)], mt("yd_cup", "#fff6e0"), (0, 0, 0), .006, CUP, 26); lth("cpt", [(0, .078), (.045, .078), (0, .08)], mt("yd_tea", "#a85a34"), (0, 0, 0), 0, CUP, 26); lth("inl", [(0, 0), (.05, 0), (.05, .02), (.035, .05), (0, .065)], mt("yd_plr", "#d8433a", gloss=.6), (-.13, .02, .335), .006, IN, 24)
LEGS = [Spring(f"ls{i}", N=6, R=.062, ra=.0085, rr=.012, ol=.005, seg=26, m=8) for i in range(4)]; LP = [(sx * .19, sy * .12) for sx in (-1, 1) for sy in (-1, 1)]
# ---------------- shelf, pile of books, little table: the way of the spring
FY = .52; GX = [1.20, 1.68, 2.16, 2.64]; GZ = [.80, .535, .275, 0.]
CAB = mt("yd_cab", "#7a4fc0"); hb("cab", .44, .46, .70, (GX[0], FY, .37), CAB, .015, .010); hb("cabt", .47, .50, .05, (GX[0], FY, .775), mt("yd_cabt", "#ffc23a"), .012, .009); [hb(f"cad{i}", .34, .03, .27, (GX[0], FY - .235, .20 + .31 * i), mt("yd_cad", "#9a72dc"), .012, .006) for i in range(2)]; [T.ell(f"cak{i}", (.022,) * 3, (GX[0], FY - .265, .22 + .31 * i), GLD, c="noline", seg=14, rings=10) for i in range(2)]
z = 0
for i, (h, c, dx, w) in enumerate(((.125, "#d8433a", .0, .45), (.105, "#2f9c96", .012, .42), (.115, "#ffb52e", -.01, .44), (.095, "#3f6fd0", .006, .42), (.095, "#8e5bd0", 0, .44))):
    e = _em(f"bk{i}"); e.location = (GX[1] + dx, FY, z); hb(f"bkc{i}", w, .42, .022, (0, 0, .011), mt("bkc" + c[1:], c), .005, .006, e); hb(f"bkd{i}", w, .42, .022, (0, 0, h - .011), mt("bkc" + c[1:], c), .005, .006, e); hb(f"bke{i}", .03, .42, h - .01, (-w / 2 + .016, 0, h / 2), mt("bkc" + c[1:], c), .008, .006, e); hb(f"bkp{i}", w - .04, .39, h - .040, (.0, 0, h / 2), mt("bkp", "#fff2d6"), .003, 0, e); z += h
lth("stt", [(0, 0), (.225, 0), (.235, .02), (.225, .045), (0, .045)], mt("yd_cabt", "#ffc23a"), (GX[2], FY, .228), .009, seg=44); [hrod(f"stl{i}", V((GX[2] + .15 * math.cos(a), FY + .15 * math.sin(a), .235)), V((GX[2] + .19 * math.cos(a), FY + .19 * math.sin(a), .0)), .022, WD, .008) for i, a in enumerate((.6, 2.5, 3.8, 5.6))]
mat = lathe("fmat", [(0, .012), (.62, .012), (.62, -.01), (0, -.01)], tn("yd_mat", "#2f9c96"), "noline", 56); mat.location = (GX[3], FY, 0); mat.scale.y = .66; _hull(mat, .010, taper=0); m2 = lathe("fmat2", [(0, .001), (.52, .001), (.52, -.01), (0, -.01)], tn("yd_mat2", "#ffd86a"), "noline", 56); m2.location = (GX[3], FY, .0185); m2.scale.y = .64
finish_uv()
# ---------------- cast
R_ = richard(); SP = Spring(R=.19, ra=.0145, rr=.024, ol=.007); HS = Spring("hs", N=5, R=.165, ra=.022, rr=.030, ol=.012); ST = stars(9); HIT, T0, PER = 293, 295, 21; G = [V((x, FY, z)) for x, z in zip(GX, GZ)]; G[3].z = .020
PATH = [(78, (-.55, -4.00, 1.62), (-.10, 1.0, 1.42), 47), (125, (-.20, -3.05, 1.38), (.02, .9, 1.06), 47), (185, (.30, -2.55, 1.20), (.10, .9, .94), 47), (240, (.42, -2.62, 1.18), (.16, .9, .93), 47), (288, (1.05, -2.70, 1.18), (.90, .8, .86), 47), (330, (1.75, -2.65, 1.06), (1.62, .8, .78), 47), (366, (2.62, -2.40, .92), (2.38, .8, .74), 47), (398, (2.86, -2.12, .86), (2.48, .8, .76), 47)]
def anim(f):
    w = math.sin(f * .33); [show(o, 0) for o in ST]; am = 1 - ss((f - 268) / 18); ti = (.17 * math.sin((f - 78) * .20) * (.55 + .45 * ss((f - 160) / 30))) * am - .02 * (1 - am) + .015 * math.sin(f * .2) * (1 - am); sw = .055 * math.sin((f - 78) * .10 + .6)
    PL.rotation_euler = (0, ti, 0); SH.rotation_euler = (.02 * math.sin(f * .07), .035 * math.sin(f * .083 + .5), 0); SH.location.z = -.5 + .10 * math.sin(f * .083 + 1.4)
    for i, l in enumerate(LMP): l.rotation_euler = (0, .11 * math.sin(f * .115 + i * .5), 0)
    dz = .012 * math.sin((f - 78) * .20 - 1.0) * am; IN.location = (PX + .012 * math.sin((f - 78) * .2) * am, PY, .865 + dz); NED.rotation_euler = (0, .10 * math.sin(f * .5) * am, 0); Mp = Matrix.Translation(PL.location) @ Euler((0, ti, 0)).to_matrix().to_4x4(); up = (Mp.to_3x3() @ V((0, 0, 1)))
    for s, (lx, ly) in zip(LEGS, LP): a = Mp @ V((lx * 1.15, ly, .070 + s.ra + s.ol)); b = V(IN.location) + V((lx, ly, -.030 - s.ra - s.ol)); s.arc(a, b, up, (0, 0, 1), h=(b - a).length * .33, side=(0, 1, 0), even=1.)
    c = SP.at(5.5); hx = Mp @ V((.68, 0, .035))
    if f < HIT + 1:
        q = eo(clamp((f - HIT + 3) / 4), 2); SP.stack(G[0], 1 + .03 * math.sin(f * .2) * am * 0, yaw=0, top=V((.10 * ss((f - HIT) / 2), 0, 0)))
        back = ss((f - 268) / 12); x = lerp(.515, .74, back); R_.at(x, PY + .04 + .02 * back, lerp(-22, -8, back)); nod = .06 * math.sin((f - 78) * .2) * am
        ex = "ck_strain" if False else ("smile" if f < 104 else "grin" if f < 150 else "skeptical" if f < 196 else "pt_ooh" if f < 226 else "happy" if f < 262 else "smug" if f < HIT else "pt_huh")
        # left hand: pointing at the dial / pencil idea / proud fist on the hip that sticks out the elbow
        la = wpt(R_, (.24, -.12, .56)); lb = wpt(R_, (.25, -.24, .76 + .03 * w)); lc = wpt(R_, (.10, -.13, .60)); hipk = ss((f - 276) / 7)
        u1 = bump(f, 122, 14); u2 = ss((f - 158) / 7) * (1 - ss((f - 228) / 9)); L_ = la.lerp(lb, max(u1, u2)).lerp(lc, hipk); el = lerp(0, .10, q)
        R_.pose(f, ex, armR=(hx + V((.045, -.01, .025))).lerp(wpt(R_, (-.20, -.14, .62)), back), armL=L_ + V((-el * .3, 0, 0)), head_yaw=lerp(-.42 + .10 * math.sin(f * .07), .0 if f < HIT - 4 else .35, hipk), head_nod=.08 + nod, head_tilt=sw * 1.2 * am, lean=.05 + .04 * math.sin((f - 78) * .2) * am, poles=None if hipk < .02 else {"L": (1.2, .15, .35)}, squash=1 - .03 * math.sin((f - 78) * .2) * am, nb=f in range(284, 300)); reach(f, R_, "R", hx) if f < 268 else None
    else:
        j, u = SP.walk(f, G, T0, PER); c = SP.at(5.5); [burst(ST[:9], f, t, G[k] + V((0, -.12, .06)), .24, .44, .055, 11) for k, t in ((1, T0 + PER * .5), (2, T0 + PER * 1.5), (3, T0 + PER * 2.5)) if t <= f < t + 11]
        # he follows behind the furniture with his eyes on it
        W_ = lambda t: (.28 * ss((t - 316) / 14) + .72 * ss((t - 331) / 33)); x = lerp(.74, 2.12, W_(f)); y = lerp(PY + .06, 1.06, ss((f - 306) / 12)); d = (x - .74) * 1.0; yw = lerp(-8, 38, ss((f - 304) / 10)) - 24 * ss((f - 356) / 12); hp = .11 * abs(math.sin((f - 378) * .26)) * (378 <= f < 378 + 24); R_.at(x, y, yw, hp); a, b = look_at(R_, c); m = ss((f - 312) / 5) * (1 - ss((f - 358) / 6)); jy = ss((f - 374) / 5); sh = ss((f - HIT) / 3) * (1 - ss((f - 312) / 8))
        lo = [wptf_(R_, (.22, -.14, .62)), wptf_(R_, (-.22, -.14, .62))]; up_ = [wptf_(R_, (.32, -.16, .92 + .02 * w)), wptf_(R_, (-.32, -.16, .92 - .02 * w))]; hi = [wptf_(R_, (.30, -.10, 1.36 + .05 * math.sin(f * .9))), wptf_(R_, (-.30, -.10, 1.36 + .05 * math.sin(f * .9 + 1)))]; aw = ss((f - 332) / 8)
        A2 = [lo[i].lerp(up_[i], max(sh, aw * .8)).lerp(hi[i], jy) for i in (0, 1)]; ex = "shock" if f < 311 else "pt_ooh" if f < 334 else "confused" if f < 345 else "gr_awe" if f < 374 else "dl_joy"
        walk(R_, f, x, y, yw, d, m, st=.26, expr=ex, armL=A2[0], armR=A2[1], head_yaw=clamp(a, -.75, .75), head_nod=clamp(b, -.3, .32), lean=.06 + .10 * aw * (1 - jy), nb=True, squash=1 + .05 * bump(f, 374, 5)) if hp == 0 else R_.pose(f, ex, armL=A2[0], armR=A2[1], head_yaw=clamp(a, -.75, .75), head_nod=clamp(b, -.3, .32), lean=.06, nb=True)
    h = R_.ch.hand_world("L"); a_ = R_.yaw; dv = Matrix.Rotation(a_, 3, "Z") @ V((.10, -.10, .02)); sq = 1.25 + .55 * math.sin(f * .42) * ss((f - 160) / 6) * (1 - ss((f - 226) / 8)); HS.stack(h + dv + V((0, 0, -HS.h * .40 * .5 * sq)), sq, yaw=20, k=.40)
    glide(f, PATH, .35 * math.sin((f - 78) * .10) * am, 7, (lerp(.1, 2.5, ss((f - 280) / 90)), .7, .9))
def wptf_(a, p): return wpt(a, p)
KICKS += [(T0 + PER // 2 + 1, .35), (T0 + PER * 3 // 2 + 1, .4), (T0 + PER * 5 // 2 + 1, .5)]
if __name__ == "__main__": run2(anim, soft=set(SP.o))
