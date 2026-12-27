# The shop. 837-1074 "...selling them. And almost nobody buys them. The first ones were 18 inches long! You had to cut them... with scissors!"
import os; os.environ["BLIGHT"] = "store"
from bkit import *; from bkit import _em, _hull, _cyl, _solid
YB = 1.9; TW0, TW1 = 864, 908; CI0, CI1, CO0, CO1 = 880, 905, 919, 942; LI0, LI1, GR_, LO0, LO1 = 934, 957, 962, 965, 1003; SC0, SC1, SNAP = 1018, 1032, 1048
def wallp(d, S): wallpaint(d, S, "#ffd45a", "#ffde7c", "#fff0b0", 6)
def street(d, S):
    w, h = S; gradient(d, S, "#3f9af0", "#8fd0fa", "#dff4ff", "#eafaff"); [d.ellipse((w * x - r, h * y - r * .55, w * x + r, h * y + r * .55), fill="#ffffff") for x, y, r in ((.20, .13, 70), (.31, .10, 90), (.42, .14, 60), (.80, .20, 70))]
    for x0, x1, t, c, rf, aw in ((.00, .30, .36, "#ff9a7a", "#c8505a", "#fff4dc"), (.30, .63, .28, "#8fd0c8", "#4a7ab0", "#ffd23f"), (.63, 1.0, .38, "#f4b0d0", "#a85a9a", "#7ad0f0")):
        d.rectangle((w * x0, h * t, w * x1, h), fill=c, outline=INK, width=7); d.polygon([(w * x0 - 14, h * t), (w * (x0 + .04), h * (t - .09)), (w * (x1 - .04), h * (t - .09)), (w * x1 + 14, h * t)], fill=rf, outline=INK); [d.rectangle((w * (x0 + .06 + .11 * i), h * (t + .06), w * (x0 + .12 + .11 * i), h * (t + .16)), fill="#fff8d8", outline=INK, width=6) for i in range(2)]; d.rectangle((w * (x0 + .03), h * .66, w * (x1 - .03), h * .96), fill="#5a78a8", outline=INK, width=7)
        n = 6; [d.polygon([(w * lerp(x0 + .02, x1 - .02, i / n), h * .59), (w * lerp(x0 + .02, x1 - .02, (i + 1) / n), h * .59), (w * lerp(x0, x1, (i + 1) / n), h * .69), (w * lerp(x0, x1, i / n), h * .69)], fill=aw if i % 2 else rf, outline=INK) for i in range(n)]
WM = T.toon("sh_wall", "#ffffff", tex=tex("sh_wallp", (768, 768), wallp), shadow=SH); FL = T.toon("sh_floor", "#ffffff", tex=P.planks("sh_floorp", "#d8945a", "#a8683c", 7, nails=False, knots=False, size=1024), shadow=SH); TQ, TQL, CRM, SHF, SHB = bm_("tq", "#2fa8a8", shade=(.56, .54, .80)), bm_("tql", "#4cc4bc", shade=(.58, .56, .82)), bm_("crm", "#fff3d8", shade=(.80, .72, .86)), bm_("shf", "#e8763c", shade=(.68, .50, .64)), bm_("shb", "#a8482e", shade=(.62, .46, .64))
DX0, DX1, DH = 1.38, 2.34, 2.06; DXM = (DX0 + DX1) / 2
def wb(nm, x0, x1, z0, z1, k=1.5): o = T.box(nm, (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, YB + .08, (z0 + z1) / 2), WM, c="noline"); T.uv_box(o, k)
wb("w0", -6, DX0, 0, 4.8); wb("w1", DX1, 8, 0, 4.8); wb("wo", DX0, DX1, DH, 4.8); o = T.box("floor", (15, 9.4, .1), (1, -2.6, -.05), FL, c="noline"); T.uv_box(o, 1.9); [ib(f"mb{i}", b - a, .10, .15, ((a + b) / 2, YB - .02, .065), CRM, .01, .007) for i, (a, b) in enumerate(((-6, DX0 - .13), (DX1 + .13, 8)))]
def arch(nm, x0, x1, h, t, y0, y1, m):
    bm = bmesh.new(); pr = [(x0 - t, -.05), (x0, -.05), (x0, h), (x1, h), (x1, -.05), (x1 + t, -.05), (x1 + t, h + t), (x0 - t, h + t)]; a = [bm.verts.new((x, y0, z)) for x, z in pr]; b = [bm.verts.new((x, y1, z)) for x, z in pr]
    for q, fl in ((a, 1), (b, -1)): [bm.faces.new([q[i] for i in L][::fl]) for L in ((0, 1, 2, 7), (2, 3, 6, 7), (3, 4, 5, 6))]
    [bm.faces.new((a[i], b[i], b[(i + 1) % 8], a[(i + 1) % 8])) for i in range(8)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = T.mesh_obj(nm, bm, m, "noline", smooth=False); _hull(o, .020, taper=0)
arch("dfr", DX0 + .02, DX1 - .02, DH - .02, .12, YB - .11, YB + .20, CRM); pic("out", tex("sh_street", (1100, 1000), street), 6.4, 5.8, (DXM + .3, 6.2, 2.1), d=.02); o = T.box("outg", (6, 4.4, .1), (DXM, 4.15, -.056), bm_("pave", "#d8c8d0", shade=(.66, .62, .84)), c="noline"); ib("kerb", 6, .16, .10, (DXM, 4.6, .03), bm_("kerb", "#fff0e0", shade=(.74, .68, .86)), .02, .008)
# leaf of the glass door, open to the outside
DL = _em("dl"); DL.location = (DX1 - .05, YB + .22, 0); DL.rotation_euler = (0, 0, -D2(100)); q = lattice("dlf", [(-.84, -.72), (-.12, 0)], [(.015, .60), (1.86, 1.98)], -.025, .025, bm_("dlm", "#e2564a", shade=(.64, .48, .66)), .009); q.parent = DL
# clock over the door
def ckl(nm, r, h, y, m): o = lathe(nm, [(0, -h / 2), (r, -h / 2), (r, h / 2), (0, h / 2)], m, "noline", 96, smooth=False); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, y, 0); return o
CK = _em("ck"); CK.location = (DXM, YB - .05, 2.58); A(CK, ckl("ckb", .25, .07, 0, SHB), .010); q = ckl("ckf", .205, .02, -.04, CRM); q.parent = CK; [setattr(ink_line(f"ckt{i}", [(.16 * math.sin(i * math.pi / 6), -.054, .16 * math.cos(i * math.pi / 6)), (.188 * math.sin(i * math.pi / 6), -.054, .188 * math.cos(i * math.pi / 6))], .007, CK), "visible_shadow", False) for i in range(12)]; CKH = []
for i, (L, w) in enumerate(((.105, .012), (.155, .009))): e = _em(f"ckh{i}"); e.parent = CK; e.location = (0, -.064 - .010 * i, 0); q = box(f"cko{i}", w * 2, .006, L, (0, 0, L / 2), INKM, .003); q.parent = e; CKH.append(e)
E_("ckn", (.020, .012, .020), (0, -.082, 0), GLD, CK, .004)
# the wall of packets nobody wants
SX0, NC = -1.62, 8; PK = []
for j, z in enumerate((.62, .98, 1.34, 1.70, 2.06, 2.42)): ib(f"sh{j}", NC * .37 + .10, .32, .04, (SX0 + (NC - 1) * .185, YB - .19, z), SHF, .008, .007)
ib("shs", .05, .34, 2.56, (SX0 - .235, YB - .19, 1.27), SHB, .008, .008); ib("shs2", .05, .34, 2.56, (SX0 + NC * .37 - .135, YB - .19, 1.27), SHB, .008, .008); T.box("shk", (NC * .37 + .085, .03, 2.62), (SX0 + (NC - 1) * .185, YB - .035, 1.30), bm_("shk", "#8a3a34", shade=(.62, .48, .68)), c="noline")
for j, z in enumerate((.64, 1.0, 1.36, 1.72, 2.08)):
    for i in range(NC): e = packet(f"pk{j}{i}", .31, .20, .13, 0 if (i + j) % 4 else (1 + j % 2), .007); e.location = (SX0 + .37 * i, YB - .235, z + .003); e.rotation_euler = (0, 0, .04 * math.sin(i * 3 + j)); PK.append(e)
ib("shc", NC * .37 + .24, .38, .10, (SX0 + (NC - 1) * .185, YB - .20, 2.60), SHB, .015, .009)
# counter
CT0 = .80; ib("ctt", 2.42, .52, .07, (-.06, .52, CT0 - .035), CRM, .02, .010); ib("ctb", 2.26, .40, .74, (-.06, .53, .36), TQ, .012, .009); [ib(f"ctp{i}", .44, .03, .46, (-.90 + .56 * i, .325, .40), TQL, .012, .007) for i in range(4)]
for i, (x, z) in enumerate(((-1.02, 0), (-.68, 0), (-.34, 0), (-.85, .203), (-.51, .203), (-.68, .406))): e = packet(f"py{i}", .31, .20, .14, 0, .007); e.location = (x, .55, CT0 + .002 + z); e.rotation_euler = (0, 0, .05 * math.sin(i * 2))
PX, PY = .52, .55; BX = packet("bx", .34, .19, .15, 0, .008); BX.location = (PX, PY, CT0 + .002); q = box("bxh", .014, .115, .150, (.170, 0, .095), INKM, .003); q.parent = BX
finish_uv(); sc.view_settings.exposure = .0
def striptex(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#f4a869"); d.rectangle((0, 0, w, h * .09), fill=INK); d.rectangle((0, h * .91, w, h), fill=INK); [d.ellipse((x * w / 6 + 24, y - 9, x * w / 6 + 42, y + 9), fill="#d98848") for x in range(6) for y in (h * .19, h * .81)]; d.rectangle((0, h * .29, w, h * .71), fill="#fff8ec"); d.line((0, h * .29, w, h * .29), fill="#d9b8a0", width=7); d.line((0, h * .71, w, h * .71), fill="#d9b8a0", width=7); [d.line((x * w / 10, h * .31, x * w / 10, h * .69), fill="#e6dace", width=5) for x in range(10)]; d.line((0, h * .5, w, h * .5), fill="#e6dace", width=5)
RB = Ribbon("rb", 60, .125, T.toon("sh_strip", "#ffffff", tex=tex("sh_stripp", (512, 256), striptex), shadow=(.78, .64, .80), ao=False, grad=.3), uvl=.30); NP = 12; PC = [plaster(f"pc{i}", .27, .110, None, .012, "tan", .007) for i in range(NP)]
GRO = grocer(); CL = client(); LA = lady2(); SCS, sca = scissors("scs", 2.0); ST = starset(14, "st"); PF = puffs(6); PW = PlasterWipe(); PW2 = PlasterWipe("pw2", "blue")
TWD = _em("tw"); r9 = random.Random(4)
for i in range(9): ax = V((r9.gauss(0, 1), r9.gauss(0, 1), r9.gauss(0, 1))).normalized(); a = ax.orthogonal().normalized(); b = ax.cross(a); k = r9.uniform(.78, 1.); tubes(f"tw{i}", [[(a * math.cos(t) + b * math.sin(t)) * .175 * k * (1 + .10 * math.sin(t * 5 + i)) + ax * .05 * math.sin(t * 3 + i) for t in np.linspace(0, math.tau * .97, 34)]], .0125, bm_("twg" + str(i % 2), ("#c08a4a", "#8f5e34")[i % 2], shade=(.70, .54, .64)), .006, TWD, 8)
WCI = Walk([(1.95, 3.4), (1.82, 1.7), (1.62, .60), (1.18, -.10)], CI0, CI1, .34); WCO = Walk([(1.18, -.10), (1.55, .45), (1.82, 1.7), (1.95, 3.6)], CO0, CO1, .42); WLI = Walk([(-1.45, -.45), (-.4, -.22), (.94, -.06)], LI0, LI1, .34); WLO = Walk([(.94, -.06), (1.42, .42), (1.84, 1.62), (2.20, 2.70)], LO0, LO1, .32)
CAM_ = [(828, (-.35, -2.05, 1.50), (-.30, 1.0, 1.28), 45), (846, (-.18, -2.25, 1.48), (-.14, 1.0, 1.26), 45), (872, (.16, -2.85, 1.46), (.16, 1.0, 1.10), 46), (900, (.68, -3.25, 1.44), (.72, 1.0, 1.05), 46), (922, (.72, -2.95, 1.42), (.74, 1.0, 1.06), 46), (944, (.40, -2.75, 1.42), (.42, 1.0, 1.05), 46), (964, (.62, -2.45, 1.40), (.64, 1.0, 1.02), 46), (1000, (1.00, -3.95, 1.46), (1.00, 1.0, 1.05), 47), (1022, (.92, -3.75, 1.44), (.92, 1.0, 1.05), 46), (1044, (.86, -3.30, 1.40), (.88, 1.0, 1.04), 46), (1060, (.88, -3.00, 1.38), (.90, 1.0, 1.06), 46), (1076, (.92, -2.45, 1.36), (.94, 1.0, 1.08), 46)]
GX, GY = .10, 1.00
def anim(f):
    reset(ST); [show(o, 0) for o in PF]; C.ARM_L = .235; w = math.sin(f * .2); tt = f + 46 * fade(f, 862, 900) * 9; CKH[1].rotation_euler = (0, tt * .05, 0); CKH[0].rotation_euler = (0, 1. + tt * .05 / 12, 0)
    # ---------------- tumbleweed
    u = (f - TW0) / (TW1 - TW0); hide(TWD, not 0 < u < 1)
    if 0 < u < 1: b_ = abs(math.sin(u * math.pi * 4.5)); TWD.location = (lerp(-1.25, 2.35, u), -.45, .185 + .20 * b_ * (1 - .4 * u)); TWD.rotation_euler = (0, u * 21., .3)
    # ---------------- customer one: looks and leaves
    if CI0 <= f < CO1:
        if f < CI1: WCI.go(CL, f, yaw_end=-142, yaw0=0, expr="smile", armL=(.17, -.05, .56), armR=(-.17, -.05, .56))
        elif f < CO0:
            k = fade(f, 906, 909); sh = fade(f, 914, 916) * (1 - fade(f, CO0 - 1, CO0 + 2)); CL.at(1.18, -.10, lerp(-142, -128, k)); CL.pose(f, pick(f, "skeptical", (911, "bs_huh"), (914, "bored")), lean=.13 * k * (1 - sh), head_yaw=.12 * k + .45 * math.sin((f - 911) * 1.5) * bump(f, 914, 5), head_nod=.12 * k * (1 - sh), armL=V((1.05, -.42, .62)).lerp(V((.95, -.42, .96)), sh), armR=V((1.13, .14, .62)).lerp(V((1.10, .22, .96)), sh))
        else: WCO.go(CL, f, yaw_end=172, yaw0=-128, expr="bored", armL=(.17, -.05, .56), armR=(-.17, -.05, .56))
    else: CL.hide()
    # ---------------- customer two and the strip
    rb0 = V((PX + .165, PY, CT0 + .10)); tip0 = rb0 + V((.13, -.03, -.005)); end = tip0; fl = clamp((f - SNAP) / 5)
    if LI0 <= f:
        if f < LI1: WLI.go(LA, f, yaw_end=-168, yaw0=60, expr="happy", armL=(.17, -.05, .56), armR=(-.17, -.05, .56))
        elif f < LO0: k = fade(f, LI1, GR_); LA.at(.94, -.06, -168); hx = V((1.08, .22, .62)).lerp(tip0 + V((.01, -.02, 0)), k); LA.pose(f, pick(f, "smile", (LI1 + 1, "gr_awe")), armL=(.17, -.05, .56), armR=hx, head_nod=.10 * k)
        elif f < LO1:
            WLO.go(LA, f, yaw_end=165, yaw0=80, expr="smile", armL=(.17, -.05, .56), armR=(-.12, .12, .8)); a = LA.yaw; fw = V((math.sin(a), -math.cos(a), 0)); rt = V((math.cos(a), math.sin(a), 0)); k = fade(f, LO0, LO0 + 4); hd = (tip0 + V((.01, -.02, 0))).lerp(V((LA.x, LA.y, .96)) - fw * .10 + rt * -.16, k)
            WLO.go(LA, f, yaw_end=165, yaw0=80, expr=pick(f, "smile", (974, "bs_huh"), (988, "shock"), (999, "pt_scream")), armL=(.17, -.05, .56), armR=hd, head_yaw=.5 * bump(f, 980, 9))
        else:
            q = fade(f, LO1, LO1 + 8); rc = fade(f, SNAP, SNAP + 4) * (1 - fade(f, SNAP + 10, SNAP + 18)); LA.at(2.20, 2.70, lerp(165, -30, q), .10 * math.sin(math.pi * clamp((f - SNAP) / 9)) if f > SNAP else 0); r1 = V((LA.x - .24, LA.y - .16, .96)); LA.pose(f, pick(f, "pt_scream", (1009, "confused"), (1034, "pt_fear"), (SNAP, "pt_scream"), (1060, "tn_awe")), armL=(.17, -.05, .56), armR=V((LA.x + .16, LA.y + .05, .96)).lerp(r1, q) + V((0, 0, .22 * rc - .20 * math.sin(math.pi * q))), lean=-.12 * rc)
        if f >= GR_: end = LA.ch.hand_world("R")
    else: LA.hide()
    on = f < SNAP; pop_ = 0; L = (end - rb0).length; s_ = np.linspace(0, 1, 60); A0, B0 = np.array(tuple(rb0)), np.array(tuple(end)); d_ = (end - rb0); nn = V((-d_.y, d_.x, 0)).normalized() if d_.xy.length > .01 else V((0, 1, 0)); env = np.sin(math.pi * s_); wav = .055 * np.sin(s_ * L * 5.2 - f * .42) * env * min(1, L) + .0; Q = A0 * (1 - s_[:, None]) + B0 * s_[:, None]; tens = fade(f, 1000, 1006); Q += np.array(tuple(nn)) * wav[:, None] * (1 - .55 * tens); Q[:, 2] += .05 * np.sin(s_ * L * 3.6 - f * .35) * env * min(1, L) * (1 - .6 * tens) - .05 * env * min(1, L); Sd = np.repeat([[0, 0, 1.]], 60, 0); Sd[:, :2] += (np.array(tuple(nn))[:2] * (.35 * np.sin(s_ * L * 2.2 + f * .2) * env)[:, None]); Sd /= np.linalg.norm(Sd, axis=1, keepdims=True); RB.show(on); 
    if on: RB.set(Q, Sd, np.repeat([tuple(nn)], 60, 0), L=(L - s_ * L)[::1] / .30)
    BX.location = (PX, PY, CT0 + .002 + .05 * abs(damp(f - SNAP, 4, .9)) * (f > SNAP)); BX.rotation_euler = (0, .05 * math.sin(f * .9) * (LO0 < f < LO1), .04 * math.sin(f * .7) * (LO0 < f < LO1))
    # ---------------- snap: the strip is twelve small ones now
    for i, o in enumerate(PC):
        t = f - SNAP; hide(o, t < 0)
        if t < 0: continue
        s = (i + .5) / NP; p0 = rb0.lerp(end if f < SNAP + 1 else V((1.96, 2.54, .96)), s) + V((0, 0, -.05 * math.sin(math.pi * s))); yw = math.atan2(2.54 - PY, 1.96 - PX - .165); r8 = random.Random(i); g = clamp(t / 26); tx, tz = r8.uniform(.05, 1.95), r8.uniform(.75, 2.15); p1 = V((tx, r8.uniform(-.7, -.1), tz)); e_ = 1 - (1 - g) ** 1.8; p = p0.lerp(p1, e_) + V((.05 * math.sin(t * .3 + i), 0, .34 * math.sin(math.pi * min(1, g)) + .05 * math.sin(t * .24 + i * 2))); q_ = min(1, t / 9); o.location = p; o.rotation_euler = (.5 * math.sin(t * .28 + i) * q_, (r8.uniform(-1, 1) + t * .10 * (1 if i % 2 else -1)) * q_, yw * (1 - ss(q_)) + .5 * math.sin(t * .2 + i * 3) * q_); o.scale = (.97, 1, 1)
    burst(ST, f, SNAP, (1.02, .74, .98), .16, .46, .085, 15)
    # ---------------- the grocer
    hope = fade(f, 900, 906) * (1 - fade(f, 913, 917)); sad = fade(f, 868, 880) * (1 - fade(f, 893, 899)) + fade(f, 915, 921) * (1 - fade(f, 940, 948)); ta = (1 - fade(f, 860, 870)); up = fade(f, SC0 + 4, SC1); dn = fade(f, SC0 - 4, SC0 + 2) * (1 - fade(f, SC0 + 5, SC0 + 11)); hold = fade(f, 950, 956) * (1 - fade(f, SC0 - 6, SC0 - 1)); pr = max(hope, 0)
    GRO.at(GX, GY, 0, .035 * abs(math.sin(f * .30)) * ta); lean = .10 * hold; sag = .10 * sad; rl, rr = V((GX + .22, GY - .24, CT0 + .012)), V((GX - .22, GY - .24, CT0 + .012)); tl, tr = V((GX + .32, GY - .08, 1.13 + .04 * w)), V((GX - .32, GY - .08, 1.13 - .04 * w)); bxp = V((PX - .172, PY + .03, CT0 + .12)); bxt = V((PX - .04, PY + .06, CT0 + .205)); aL = rl.lerp(tl, ta).lerp(V((PX - .10, PY + .10, CT0 + .16)), pr).lerp(bxt, hold); aR = rr.lerp(tr, ta).lerp(V((GX - .20, GY - .24, 1.02)), pr).lerp(bxp + V((-.0, .04, -.04)), hold * 0)
    # giant scissors come up from behind the counter
    wz = lerp(.05, .955, ss((f - SC0 - 2) / (SC1 - SC0 - 2))); trn = fade(f, SC1 - 8, SC1 + 2); op = .06 + .30 * fade(f, SC1, SC1 + 10); op = op * (1 - ss((f - SNAP + 2.5) / 2.5)) if f <= SNAP else .015 + .10 * abs(damp(f - SNAP, 5, .8)); kx = .10 * bump(f, SNAP, 4); SCS.location = V((.44, .80, .02)).lerp(V((.44, .80, .955)), ss((f - SC0 - 2) / (SC1 - SC0 - 4))).lerp(V((.72 + kx, .87, .975)), trn); SCS.rotation_euler = (0, (math.pi / 2 - .17) * trn + .03 * math.sin(f * .5) * trn * (f < SNAP - 6), 0); sca(op); hide(SCS, f < SC0 + 1)
    if f > SC0 - 5:
        Rm = Euler(SCS.rotation_euler).to_matrix(); gl, gr = SCS.location + Rm @ ring_of(None, -1, op, 2.0), SCS.location + Rm @ ring_of(None, 1, op, 2.0); m_ = fade(f, SC0 - 4, SC0 + 3); k = SCS.location; lo = V((GX + .22, GY - .10, .52)); lo2 = V((GX + .10, GY - .20, .55)); aL = aL.lerp(lo if gl.z < .45 else gl, m_); aR = aR.lerp(lo2 if gr.z < .45 else gr, m_)
    ex = pick(f, "dl_joy", (854, "tn_glad"), (864, "smile"), (870, "confused"), (878, "worried"), (888, "tn_down"), (896, "gr_awe"), (902, "bs_beg"), (915, "shock"), (922, "bs_beg"), (930, "worried"), (944, "gr_awe"), (958, "happy"), (975, "grin"), (992, "ip_sly"), (1012, "nervous"), (SC0 + 4, "tn_down"), (SC1, "ip_sly"), (1040, "ck_strain"), (SNAP, "cc_teeth"), (1058, "pt_ooh"))
    look = clamp((lerp(-1.25, 2.35, u) - GX) * .55, -.7, .7) * bump(f, 886, 20) if f < 906 else .62 * fade(f, 898, 906) * (1 - fade(f, 936, 944)) - .55 * bump(f, 946, 9) + .55 * fade(f, 955, 964) * (1 - fade(f, SC0 - 4, SC0)) + .42 * fade(f, SC1, SC1 + 6)
    C.ARM_L = .235 + .055 * fade(f, SC0 + 2, SC1)   # both hands stay in the rings of the big scissors
    GRO.pose(f, ex, armL=aL, armR=aR, lean=lean + sag + .30 * dn, head_nod=.18 * sad + .10 * dn, head_yaw=look, head_tilt=.08 * math.sin(f * .3) * ta + .10 * sad, nb=f > 1036, bob=0); C.ARM_L = .235
    glide(f, CAM_, 0, 8, V((.3, 1., 1.1)) if f < 895 else V((.9, .6, 1.)))
    PW.set((f - 827) / 20.); PW2.set((f - 1064.5) / 20.)
KICKS += [(SNAP, .9), (917, .15)]
if __name__ == "__main__": run2(anim)
