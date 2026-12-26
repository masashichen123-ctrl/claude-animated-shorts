# Today"s elevator by day. 0-85 "Why are there mirrors in elevators? Not for your hair."   947-1037 "So when somebody fixes their hair, ask them one question." -> runs back into frame 0
import os; os.environ["BLIGHT"] = "day"
from ekit import *; from ekit import _em, _hull, _cyl
F0, F1 = 0, 85; STOPC, FLOP = 58, 71; ARR, TAP, ASK = 994, 1008, 1015
YM = 1.0; YD = -.72; HX = 1.02          # mirror plane, door wall, half width of the car
light((.50, .52, -.70))
# ---------------- set: the car
PAN = T.toon("ca_pan", "#ffffff", tex=P.planks("ca_pan", "#1fb0a6", "#127a80", 4, knots=False, nails=False, grain=.12, size=512), shadow=SH); KICK = T.toon("ca_kick", "#7a3fae", shadow=SH); CEIL = T.toon("ca_ceil", "#fff0cf", shadow=(.80, .74, .84))
def chk(d, S, a="#ffd98a", b="#f08a4a"): n = 4; q = S[0] / n; [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill=(a, b)[(i + j) % 2]) for i in range(n) for j in range(n)]
MI = Mirror("mi", (-HX - .1, HX + .1, -.05, 2.72), YM, PAN, GLD, .085, 1.6); MI.shape(0, 1.42, .80, .82, .10)
kb = wbox("kickb", 2.2, .03, .34, (0, YM - .017, .17), KICK); NOMIR.append(kb)
wbox("cfloor", 2.2, YM - YD, .06, (0, (YM + YD) / 2, -.03), T.toon("ca_floor", "#ffffff", tex=tex("ca_chk", (1024, 1024), chk), shadow=SH), 1.7)
for s in (-1, 1): wbox(f"side{s}", .06, YM - YD - .001, 2.72, (s * (HX + .03), (YM + YD) / 2 - .001, 1.33), PAN, 1.6); wbox(f"sk{s}", .02, YM - YD, .34, (s * (HX - .008), (YM + YD) / 2, .17), KICK); wbox(f"sg{s}", .03, YM - YD, .05, (s * (HX - .012), (YM + YD) / 2, .36), GOLDW); o = rod(f"rail{s}", V((s * (HX - .075), YM - .12, .86)), V((s * (HX - .075), YD + .30, .86)), .022, GLD, c="noline"); _hull(o, .008, taper=0)
wbox("ceil", 1.1 + HX - .012, YM - YD - .015, .06, ((HX - .012 - 1.1) / 2, (YM + YD - .015) / 2, 2.66), CEIL); o = wbox("ceil2", 7, 2.2, .06, (0, YD - 1.1 - .001, 2.66), CEIL); NOMIR.append(o); o.visible_shadow = False; o = wbox("ceil3", 2.4, 3, .06, (-2.301, .78, 2.66), CEIL); NOMIR.append(o); o.visible_shadow = False; wbox("lampf", 1.3, 1.0, .03, (0, .15, 2.62), GOLDW); q = wbox("lamp", 1.16, .86, .03, (0, .15, 2.605), T.flat("ca_lamp", "#fffbe0", 1.5))
# button panel on the left wall
bp = box("bp", .03, .30, .74, (-HX + .012, .30, 1.42), GLD, .012); _hull(bp, .008, taper=0)
BT = []
for i in range(8): b = _cyl(f"bt{i}", .036, .03, (-HX + .035, .30 + (-.062 if i % 2 else .062), 1.18 + .115 * (i // 2)), WHT, (0, math.pi / 2, 0)); _hull(b, .005, taper=0); BT.append(b)
LITB = T.flat("ca_lit", "#ff8a1f", 1.3); BT[5].data.materials[0] = LITB; dsp = box("dsp", .02, .22, .11, (-HX + .035, .30, 1.71), T.flat("ca_dsp", "#2c2440"), .01)
for i, z in enumerate((-.018, .018)): rod(f"arw{i}", V((-HX + .050, .30 + .045 * (1 if i else -1), 1.69)), V((-HX + .050, .30, 1.74)), .009, LITB, c="noline")
# door wall and doors pushed aside, seen in the mirror
DW = .80; HALLW = T.toon("ha_wall", "#ffffff", tex=P.planks("ha_wallp", "#ffc95c", "#f0a83c", 5, knots=False, nails=False, grain=.12, size=512), shadow=SH); FRM = T.toon("ha_frm", "#e2476a", shadow=SH)
for s in (-1, 1): wbox(f"dwl{s}", 6 - DW, .10, 3.2, (s * (DW + 6) / 2, YD - .05, 1.6), HALLW, 2.0); wbox(f"dfr{s}", .13, .20, 2.30, (s * (DW + .045), YD - .06, 1.15), FRM); wbox(f"dwd{s}", 6 - DW, .04, .95, (s * (DW + .13 + 6) / 2, YD - .115, .475), T.toon("ha_dado", "#e8743c", shadow=SH))
wbox("dwt", 2 * DW, .10, .95, (0, YD - .05, 2.725), HALLW, 2.0); wbox("dft", 2 * DW + .22, .20, .13, (0, YD - .06, 2.30), FRM); wbox("sill", 2 * DW, .16, .02, (0, YD - .04, .004), GOLDW)
wbox("ffl", 1.2, 3, .06, (-1.70, .78, -.031), T.toon("ha_floor0", "#e8c98f")); NOMIR.append(bpy.data.objects["ffl"])
# hallway; the wall behind the camera lives only in the reflection
YB = -4.6; wbox("hfloor", 12, YD - YB, .06, (0, (YD + YB) / 2, -.03), T.toon("ha_floor", "#ffffff", tex=P.tiles("ha_floor", "#f3dcae", "#c79a62", n=5, size=1024, seed=5), shadow=SH), 2.4)
def city(d, S):
    w, h = S; [d.line((0, y, w, y), fill=tuple(int(lerp(a, b, y / h)) for a, b in zip((52, 132, 236), (196, 232, 252)))) for y in range(h)]; r = random.Random(4)
    for cx, cy, k in ((.25, .22, 1), (.72, .13, .8), (.9, .30, .7)): [d.ellipse((w * cx + dx * k - 60 * k, h * cy + dy * k - 40 * k, w * cx + dx * k + 60 * k, h * cy + dy * k + 40 * k), fill="#ffffff") for dx, dy in ((-60, 10), (0, -14), (62, 8))]
    x = 0; cols = ("#ff9f6a", "#ffd36a", "#8f7be0", "#5fc7b4", "#f2768a", "#6aa0ea")
    for i in range(14):
        bw = r.randint(70, 130); bh = r.randint(int(h * .22), int(h * .58)); d.rectangle((x, h - bh, x + bw, h), fill=cols[i % 6], outline="#2a2240", width=5)
        [d.rectangle((x + 14 + a * 28, h - bh + 18 + b * 40, x + 30 + a * 28, h - bh + 42 + b * 40), fill="#fff6d8") for a in range((bw - 14) // 28) for b in range(int((bh - 20) // 40))]; x += bw
MO_ = []
def mo(o): MO_.append(o); return o
mo(wbox("ow", 12, .10, 3.2, (0, YB - .05, 1.6), HALLW, 2.0)); mo(wbox("owd", 12, .04, .95, (0, YB + .02, .475), T.toon("ha_dado", "#e8743c", shadow=SH))); mo(wbox("owr", 12, .06, .07, (0, YB + .03, .97), WHT))
for i, x in enumerate((-2.9, .35, 3.2)): mo(wbox(f"wf{i}", 1.95, .08, 1.62, (x, YB + .03, 1.86), WHT)); o = mo(wbox(f"wg{i}", 1.75, .06, 1.42, (x, YB + .05, 1.86), emit_tex(f"ci{i}", tex("ca_city", (1100, 900), city), 1.05))); uvplane(o); [mo(wbox(f"wm{i}{j}", *(.06, .05, 1.42) if j == 0 else (1.75, .05, .06), (x, YB + .09, 1.86), WHT)) for j in range(2)]
hc_ = mo(wbox("hceil", 12, YD - YB, .06, (0, (YD + YB) / 2, 3.2), CEIL)); PT = [pot("po1", -1.15, YB + .42, 1.35, "#2f8fd0"), pot("po2", 1.72, YB + .42, 1.35, "#e2476a", 1)]; MO_ += [bpy.data.objects[n] for n in ("side-1", "sk-1", "sg-1", "rail-1", "dwl-1", "dwl1", "dfr-1", "dfr1", "dwd-1", "dwd1", "dwt", "dft", "bp", "dsp", "arw0", "arw1", *(f"bt{i}" for i in range(8)))]; MIRONLY.extend(MO_ + PT)      # the camera flies through the near left corner of the car: those walls exist only in the reflection
for o in MO_: o.visible_shadow = False
bpy.context.view_layer.update(); plate("dfr-1", "dfr1", "dft", "wf0", "wf1", "wf2", "owr", "wg0", "wg1", "wg2", "dwt"); finish_uv(); [setattr(bpy.data.objects[n], "visible_shadow", False) for n in ("ceil", "dwl-1", "dwl1", "dwt", "dft", "side-1", "side1", "lampf", "lamp")]
# ---------------- cast
H = HairMan(); D = Driver(); WCH = Chair(); CB = comb(); QM = qmark(); _hull(QM, .012, taper=0)
HXY = (-.10, .50); DXY = (.52, .04); DYAW = -74
def reach(a, s, p, m=.385):
    """keep a hand target within the arm"s length"""
    sh = a.ch.root.matrix_world @ V(((.105 if s == "L" else -.105), 0, .87)); d = V(p) - sh; return sh + d * min(1, m / d.length)
def anim(f):
    g = f if f < 200 else f - 1038; w = math.sin(g * .33); late = f > 200
    # ---- him: combs his quiff in front of the mirror
    stop = 0 if late else ss((f - STOPC) / 4); fl = 0.; turn = 0.
    if not late and f > STOPC: n = f - FLOP; fl = ss((n + 4) / 7) * (1 + .16 * math.exp(-max(0, n - 3) / 4) * math.sin(max(0, n - 3) * .9)) - .10 * bump(f, 64, 5)
    if late: turn = ss((f - TAP - 3) / 7) * (1 - ss((f - 1026) / 10))
    st = 1 - max(stop, turn); ph = g * .42; cb = math.sin(ph); x, y = HXY; yaw = 176 - 158 * turn
    ex = "rm_adore" if f < STOPC else "pt_huh" if f < FLOP - 1 else "shock" if f < FLOP + 7 else "bs_beg"
    if late: ex = ("smug" if f < 966 else "rm_adore") if f < TAP + 1 else "rm_adore" if f > 1030 else "pt_huh" if f < ASK + 9 else "confused"
    jump = .05 * bump(f, TAP + 5, 5); H.at(x, y, yaw, jump)
    hr = V((x + .275 + .015 * cb, y - .02 + .05 * cb, 1.215 + .045 * math.cos(ph) * st)); low = V((x + .24, y + .05, .86)) if not late else V((x - .19, y - .14, .74)); hr = hr.lerp(low, max(turn, 0 if late else .55 * ss((f - FLOP) / 8))) + V((.10, -.30, 0)) * math.sin(math.pi * turn)
    H.pose(f, ex, nb=True, armR=hr, armL=V((x - .20, y + .10, .66 + .02 * w)).lerp(V((x + .22, y + .08, .60)), turn) + V((0, .22, 0)) * math.sin(math.pi * turn), head_tilt=.07 * cb * st, head_nod=-.05 + .10 * fl, bob=.008 * abs(cb) * st - .015 * fl, squash=1 - .03 * bump(f, FLOP + 2, 5)); H.quiff(fl, .30 * math.sin(ph + .8) * st + .45 * math.sin(g * .9) * bump(f, TAP + 6, 9), .3 * math.cos(ph) * st)
    CB.location = H.ch.hand_world("R") + V((-.02, 0, .035)); CB.rotation_euler = (0, -1.05 + .25 * cb * st + .9 * turn + .5 * fl, 0)
    # ---- her, beside him: she is the one who asks
    dx, dy = DXY; say = g < 50 and g > -14 and (g // 3) % 3 != 0; hy = 0; mv = 0
    if late: e = "bored" if f < 972 else "smug" if f < TAP - 1 else "smile" if f < 1024 else "bs_want" if say else "smile"; hy = .75 * ss((f - 964) / 8) * (1 - ss((f - 984) / 8)); mv = .14 * (1 - ss((f - 984) / 16))
    else: e = ("bs_want" if say else "smile") if f < STOPC - 6 else "skeptical" if f < FLOP + 3 else "dl_wink"; hy = .16 * math.sin((f - STOPC) * .62) * (STOPC <= f < FLOP + 6) * bump(f, 67, 12) * 1.6 + .55 * ss((f - 74) / 7)
    a_ = D2(DYAW); sit(D, WCH, f, dx - mv * math.sin(a_), dy + mv * math.cos(a_), DYAW, -mv, e, nb=True, push=.25 + (1.1 * (mv - .14) + .9 * bump(f, 984, 9) if late else 0), armR=hand(f), head_yaw=-.12 + hy, head_tilt=.05 * w, head_nod=-.12)
    # question mark: pops at "question", stays over the cut to frame 0
    n = f - ASK - 6 if late else f + 17; q = 0 if n < 0 else min(1.0, n / 5) * (1 + .22 * math.exp(-n / 4) * math.cos(n * .8)); q *= 1 if late else 1 - ss((f - 48) / 8); QM.scale = (.95 * q,) * 3; QM.location = V((dx + .01, dy + .02, 1.36 + .02 * w)); QM.rotation_euler = (0, .10 * math.sin(n * .2), math.radians(-14))
    fk = lambda: V((.0, .6, 1.2)); q = lambda t, dist, ang, z: V((t[0] - dist * math.sin(D2(ang)), t[1] - dist * math.cos(D2(ang)), z)); a, b, c_, d_ = (.09, .55, 1.12), (.09, .56, 1.13), (.18, .55, 1.14), (.08, .60, 1.15)
    cams(f, [(0, 0, 60, q(a, 4.95, 34, 1.62), a, 40, q(b, 4.75, 36, 1.56), b, 40, 1.0, 9, fk, .15), (56, 14, 86, q(b, 4.75, 36, 1.56), b, 40, q(d_, 4.6, 39, 1.48), d_, 41, -1.0, 9, fk, .15)] if f < 200 else
         [(947, 0, 1037, q(a, 5.5, 22, 1.30), (.10, .52, 1.12), 41, q(a, 4.96, 33.9, 1.62), a, 40, 1.0, 9, fk, .0)])
def hand(f):
    """her hand nearest to him (her right): taps his arm, then stays up, presenting the question"""
    dx, dy = DXY; WCH.put(dx, dy, DYAW, 0); rest = WCH.rim(-1, .25); up = V((dx - .24, dy + .22, .98)); near = V((dx - .26, dy + .20, .90)); tch = V((HXY[0] + .225, HXY[1] - .03, .83))
    if f > 900: return None if f < 1000 else key(f, (1000, rest), (TAP - 4, near), (TAP, tch), (TAP + 3, near), (TAP + 6, tch), (TAP + 11, near), (ASK + 12, up))
    return key(f, (0, up), (44, up), (58, rest)) + V((0, 0, .02 * math.sin(f * .5) * (1 - ss((f - 36) / 8))))
KICKS += [(FLOP + 2, .4), (TAP, .2)]
if __name__ == "__main__":
    reflect(YM); print("polys", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True); run(anim, soft=(MI.wall.o, MI.fr.o, MI.ink.o))
