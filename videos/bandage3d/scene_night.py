# The kitchen at night, one lamp. 558-747 "So Earle takes a long strip of tape, and puts a little gauze down the middle. Now she can just snip... and stick! Done!"
import os; os.environ["BLIGHT"] = "lampnight"
from kitchen_set import *; from bkit import _em, _hull, _cyl, _solid
finish_uv(); sc.view_settings.exposure = .10
R0, R1 = 574, 622; LAND = [632 + 5 * i for i in range(8)]; JW0, JW1 = 668, 688; SNIP, PRESS, STICK, DONE = 703, 714, 719, 737
for o in (BRD, VB, VG): hide(o, True)
J = Jo("jo", sw=2.3); H2 = J.h; EA = earle(); CT = Pet("cat", "cat", .74); CA = Carrot("ca", .80); GW = ClothWipe("gw", gauze_cloth()); ST = starset(12, "st"); ST2 = starset(8, "su"); GR = big_roll("gr", .15, .17, .009)
SYY, XL, XR, SWD = .52, -.80, .60, .055; XC = -.63; PX = [-.715 + .17 * i for i in range(8)]; STK = V((.30, .665, TZ))
TAPE = bm_("tape", "#f4a869", shade=(.78, .60, .74)); TAPD = bm_("taped", "#d98848", shade=(.78, .60, .74)); PADM = T.toon("ks_pad", "#ffffff", tex=tex("ks_padp", (200, 200), lambda d, S: (d.rectangle((0, 0, *S), fill="#fffaf0"), [d.line((x, 0, x, 200), fill="#e4d8d0", width=5) for x in range(25, 200, 38)], [d.line((0, x, 200, x), fill="#e4d8d0", width=5) for x in range(25, 200, 38)])), shadow=(.80, .74, .90), ao=False)
def strip(nm):
    """unit strip from x = 0 to 1; scaled to its length"""
    e = _em(nm); o = box(nm + "b", 1, SWD, .008, (.5, 0, .004), TAPE, 0); A(e, o, 0); h = box(nm + "h", 1, SWD + .014, .004, (.5, 0, .0015), INKM, 0); h.parent = e; h.visible_shadow = False
    for s in (-1, 1): q = box(f"{nm}e{s}", 1, .007, .002, (.5, s * (SWD / 2 - .0055), .0086), TAPD, 0); q.parent = e; q.visible_shadow = False
    return e
def lay(e, x0, x1, on=True, dz=0., y=SYY): tagv(e, on and x1 - x0 > .004); e.location = (x0, y, TZ + .0015 + dz); e.scale = (max(.004, x1 - x0), 1, 1)
SA, SB, SC = strip("sa"), strip("sb"), strip("sc"); ENDS = [box(f"en{i}", .006, SWD + .014, .008, ZERO, INKM, 0) for i in range(4)]
PD = []
for i in range(8): e = _em(f"pd{i}"); o = box(f"pdb{i}", .072, .046, .012, (0, 0, .006), PADM, .004); T.uv_box(o, .05); A(e, o, .0045); PD.append(e)
TR = _em("tr"); trb = lathe("trb", [(.030, -.031), (.092, -.031), (.095, -.028), (.095, .028), (.092, .031), (.030, .031)], TAPE, "noline", 44, smooth=False); trb.rotation_euler = X90; A(TR, trb, .007); q = _cyl("trc", .040, .066, ZERO, bm_("trcore", "#fff1da"), X90); A(TR, q, .005); [setattr(q := tubes(f"trs{s}", [[V((.092 * (.5 + .46 * i / 60) * math.cos(i * .33), s * .0325, .092 * (.5 + .46 * i / 60) * math.sin(i * .33))) for i in range(61)]], .0022, TAPD, 0, TR, 6), "visible_shadow", False) for s in (-1, 1)]
r_ = H2.FG[1][3] * 1.055; LP = 2 * math.pi * r_ * .97; BD = [plaster(f"bd{i}", LP, H2.FG[1][3] * 2.3, r_ * k, .020, "tan", .021) for i, k in enumerate((4., 2.2, 1.45, 1.15))]; SCS, scs_a = scissors("scs", .62)
def rroll(x): return lerp(.095, .058, clamp((x - XL) / (XR - XL)))
CAM_ = [(545, (.10, -2.35, 1.46), (-.06, .75, .92), 45), (575, (-.12, -2.15, 1.50), (-.16, .75, .98), 45), (612, (.16, -2.05, 1.66), (.16, .70, .94), 45), (645, (.10, -1.92, 1.76), (.10, .65, .92), 45), (672, (-.06, -1.75, 1.62), (-.08, .75, .94), 44), (696, (-.46, -1.02, 1.44), (-.44, .80, .92), 43), (716, (-.52, -.86, 1.40), (-.49, .80, .90), 43), (732, (-.36, -.88, 1.16), (-.35, .80, 1.00), 43), (739, (-.33, -.80, 1.08), (-.33, .80, .99), 43), (748, (-.313, .43, .923), (-.313, .66, .921), 40)]
def anim(f):
    reset(ST); reset(ST2); C.ARM_L = .235; w = math.sin(f * .2)
    LAMP.rotation_euler = (0, .035 * math.sin(f * .07), 0); door(0); pages(f, ()); PA_ = None
    STE.pose(.13, (0, 0), None); KTE.pose(.13, (0, 0), None); KBE.pose(.13 if f < SNIP or f > SNIP + 22 else 1.1, (.3, -.3), None if f < SNIP or f > SNIP + 22 else "up"); [setattr(e, "rotation_euler", (0, .02 * math.sin(f * .07 + i), 0)) for i, e in enumerate(HP)]; KT.rotation_euler = (0, 0, 0)
    # ---------------- tape
    u = clamp((f - R0) / (R1 - R0)); u = .75 * u + .25 * ss(u); rx = lerp(XL + .10, XR, u); r = rroll(rx); off = fade(f, R1 + 1, R1 + 9); up = V((rx, SYY, TZ + r + .004)); TR.location = up.lerp(V((.78, .30, TZ + r + .004)), off) + V((0, 0, .10 * math.sin(math.pi * off))); TR.scale = (r / .095, 1, r / .095); TR.rotation_euler = (0, (rx - XL) / .078 + 2.0 * off, 0)
    cut = f >= SNIP; prs = f >= PRESS + 1; gap = .035 * eo((f - SNIP) / 5) if cut else 0
    lay(SA, XL, rx if f < R1 + 2 else XR, not cut); lay(SB, XL - gap, XC - gap, cut and not prs); lay(SC, XC, XR, cut)
    for o, x, on in zip(ENDS, (XL - gap, XR, XC - gap, XC), (not prs, f >= R1 + 2, cut and not prs, cut)): hide(o, not on); o.location = (x, SYY, TZ + .004)
    # ---------------- gauze pads: a stack, dealt like cards
    for i, e in enumerate(PD):
        q = clamp((f - (LAND[i] - 8)) / 8); a = STK + V((0, 0, .0125 * (7 - i) + .001)); b = V((PX[i] - (gap if i == 0 else 0), SYY, TZ + .0108)); p = a.lerp(b, q) + V((0, 0, (.20 + .10 * (7 - i) / 7) * 4 * q * (1 - q))); e.location = p; e.rotation_euler = (0, -math.tau * ss(q) * (1 if q < 1 else 0), 0); n = f - LAND[i]; k = .35 * damp(n, 3, 1.3) if n > 0 else 0; e.scale = (1 + k * .4, 1 + k * .4, 1 - k); tagv(e, not (i == 0 and prs))
        if 0 <= n < 9: ST2[(2 * i) % 8].location = b + V((.045, -.03, .02 + .012 * n)); show(ST2[(2 * i) % 8], .022 * math.sin(math.pi * (n + 1) / 10)); ST2[(2 * i + 1) % 8].location = b + V((-.045, -.03, .02 + .010 * n)); show(ST2[(2 * i + 1) % 8], .017 * math.sin(math.pi * (n + 1) / 10))
    # ---------------- Earle rolls, then deals
    HX = .06; ex0 = rx - HX; back = fade(f, R1 + 2, R1 + 12); ed = (ex0 - (XL + .10 - HX)); mv = fade(f, R0, R0 + 4) * (1 - fade(f, R1 - 4, R1)); exx = lerp(ex0, .38, back); yaw = 78 * (1 - fade(f, R1, R1 + 8)); m2 = bump(f, R1 + 7, 6); lg = [tuple(V(b).lerp(V(q), max(mv, 0))) for q, b in zip(walk_feet(ed / .60, .30, .075), ((.085, 0, 0), (-.085, 0, 0)))]
    nx = next((i for i, t in enumerate(LAND) if f < t - 6), 8); tl = LAND[min(nx, 7)] - 8; ph = (f - tl) if nx < 8 else 99; dl = fade(f, 618, 624) * (1 - fade(f, 662, 670)); top = STK + V((.0, .012, .0125 * (8 - min(nx, 7)) + .012)); fl = max(0, 1 - abs(f - (LAND[max(nx - 1, 0)] - 6)) / 2.6) if nx > 0 else 0
    fl = max([max(0, 1 - abs(f - (t - 5.5)) / 2.4) for t in LAND]); idle = V((exx - .20, .84, .66)); aRr = TR.location + V((-.01, .02, r + .012)); aR = aRr.lerp(top + V((-.10 * fl, -.02 * fl, .13 * fl)), fade(f, R1, R1 + 5)).lerp(V((.24, .62, .70)), fade(f, 664, 672))
    aL = V((exx - .02, 1.12, .66)) if f < R1 else (V((exx - .02, 1.12, .66)).lerp(V((.60, .62, .70)), back) if f < 736 else V((.60, .62, .70)).lerp(V((.70, .74, 1.24)), fade(f, 733, 738)))
    if f >= R1: aL = (V((rx - .05, .98, .80))).lerp(TR.location + V((.02, .05, r + .01)), fade(f, R1, R1 + 2)) if f < R1 + 9 else TR.location.lerp(V((.60, .66, .70)), fade(f, R1 + 9, R1 + 16)) + V((0, .03, .03)) if f < 733 else aL
    EA.at(exx, .90, yaw); EA.pose(f, pick(f, "happy", (R0, "dl_joy"), (R1, "smile"), (626, "tn_down"), (668, "tn_glad"), (SNIP, "gr_awe"), (STICK, "tn_awe"), (DONE, "cc_shine")), armL=aL, armR=aR, legs=lg, lean=.06 * mv, bob=.014 * abs(math.sin(ed / .60 * math.tau)) * mv, head_yaw=(-.62 * (1 - fade(f, R1, R1 + 6)) if f < R1 + 6 else 0) - .35 * fade(f, 668, 676) - .22 * dl * math.sin((f - 624) * .2) * 0, head_nod=.16 * fade(f, 622, 628) * (1 - fade(f, 733, 737)), head_tilt=.03 * math.sin(f * .63) * dl)
    if f >= DONE - 2: EA.a = 0; EA.at(exx, .90, 0, .05 * abs(math.sin((f - DONE) * .35))); EA.pose(f, "cc_shine", armL=V((.64, .84, 1.30)), armR=V((.24, .62, .70)), head_yaw=-.35)
    # ---------------- Josephine
    dj = clamp((f - JW0) / (JW1 - JW0)); dj = .8 * dj + .2 * ss(dj); jx = lerp(-1.02, -.50, dj); mj = fade(f, JW0, JW0 + 3) * (1 - fade(f, JW1 - 3, JW1)); lj = [tuple(V(b).lerp(V(q), mj)) for q, b in zip(walk_feet(dj * .52 / .52, .26, .07), ((.085, 0, 0), (-.085, 0, 0)))]; yj = 26 * (1 - fade(f, JW1 - 6, JW1)) + 50 * mj
    ar = 0.; rs = V((jx - .24, .74, .80)); ct = V((XC, .705, TZ + .040)); aw = V((-.84, .72, .90)); hr = rs.lerp(ct, fade(f, 688, 697)).lerp(aw, fade(f, SNIP + 2, SNIP + 9)); ori = lerp(.45, math.pi / 2, fade(f, 688, 696) * (1 - fade(f, SNIP + 2, SNIP + 8))); sna = .10 + .22 * fade(f, 690, 697); sna = sna * (1 - ss((f - SNIP + 3) / 3)) if f < SNIP + 1 else .02 + .26 * fade(f, SNIP + 3, SNIP + 7)
    for q in (640, 650, 676): sna += .30 * bump(f, q, 4) if f < 686 else 0
    wr = V((-.715 - gap + .046, SYY + .116, TZ + .046)); hv = V((-.28, .66, .80)); rest = V((jx + .20, .72, .82)); hl = rest.lerp(wr + V((.02, .02, .10)), fade(f, SNIP - 2, SNIP + 7)).lerp(wr, fade(f, SNIP + 6, PRESS)).lerp(wr + V((0, 0, .05)), fade(f, PRESS + 1, STICK)).lerp(hv, fade(f, STICK - 1, STICK + 9))
    q1 = fade(f, SNIP - 2, SNIP + 6) * (1 - fade(f, STICK, STICK + 8)); ang = q1 * math.pi / 2; up_ = V((.10 * (1 - q1), -math.sin(ang), math.cos(ang))); pal = V((0, -math.cos(ang), -math.sin(ang) - .001))
    cure = fade(f, STICK, STICK + 10); fat = (1, 1.35 - .30 * cure + .12 * damp(f - STICK, 5, .9), 1, 1, 1); red = (0, 1 - cure, 0, 0, 0); joy = f > DONE - 3; fc = ("open" if joy else "smile", "smile" if f > STICK + 5 else "sad", *(["open" if joy else "smile"] * 3)); n = f - DONE
    elf = fade(f, SNIP, SNIP + 4) * (1 - fade(f, STICK + 2, STICK + 9))   # elbow comes round in front of the apron while she reaches across
    J.at(jx, .90, yj, .045 * abs(math.sin(n * .5)) * math.exp(-n / 9) if n > 0 else 0); J.a.pose(f, pick(f, "smile", (636, "gr_awe"), (JW0, "smile"), (692, "tn_down"), (SNIP + 3, "nervous"), (STICK, "pt_ooh"), (728, "gr_awe"), (DONE - 1, "tn_glad")), armL=hl, armR=hr, poles={"L": (.4 + .25 * elf, .25 - 1.15 * elf, -.2 + .25 * elf)} if elf > 0 else None, legs=lj, bob=.012 * abs(math.sin(dj * math.tau)) * mj, lean=.10 * fade(f, 688, 696) * (1 - fade(f, STICK, STICK + 6)), head_yaw=.45 * (1 - fade(f, JW0, JW1)) * (f < JW1) + .30 * fade(f, STICK + 3, STICK + 10) * (1 - fade(f, DONE - 4, DONE - 1)), head_nod=.18 * fade(f, 688, 696) * (1 - fade(f, STICK + 2, STICK + 8)), head_tilt=.06 * w * (f > DONE), nb=PRESS < f < STICK + 5)
    J.hand(f, up_, pal, strip=(0, float(f >= STICK), 0, 0, 0), fat=fat, red=red, face=fc, wide=(1, 1 + .15 * joy, 1, 1, 1), bend=[2.5 * math.sin(f * .16 + i) for i in range(5)], curl=[-14 * q1 if i != 1 else 0 for i in range(5)])
    H2.tip(1); M = H2.f[1]["e"].matrix_world @ Matrix.Translation((0, 0, H2.f[1]["L"] * .30))
    for i, o in enumerate(BD): on = f == PRESS + 1 + i; tagv(o, on); o.matrix_world = M @ Matrix.Translation((0, -r_, 0))
    R_ = Euler((ori, 0, .0)).to_matrix(); SCS.location = J.ch.hand_world("R") + R_ @ V((0, 0, .145 * .62)); SCS.rotation_euler = (ori, 0, 0); scs_a(sna)
    burst(ST, f, STICK, H2.tip(1, .35) + V((0, -.03, 0)), .05, .13, .030, 14); burst(ST, f, DONE, H2.tip(1, .35) + V((.05, .02, -.02)), .09, .17, .028, 9) if f >= DONE else None
    # ---------------- pets and things
    CT.pose(f, .745, .20, TZ, -35 if f < 760 else 0, "sit", mouth="smile", eye="open" if f % 53 > 4 else "happy", hy=-.75 + .55 * fade(f, R0, R1) - .5 * fade(f, 625, 632) + .35 * math.sin((f - 630) * math.tau / 5 * .5) * (626 < f < 668), wag=.6); GR.location = (-1.72, 1.86, .85 + .151); GR.rotation_euler = (0, 0, .5); CA.pose((-1.02, 1.86, .852), 20, 0, 0, 0, "smile", None, 1, (.4, -.4))
    cure_ = H2.f[1]["st"].matrix_world.translation; glide(f, CAM_, 0, 9 if f < 735 else 11, V((lerp(0, -.5, fade(f, 670, 696)), .75, .85)).lerp(cure_, fade(f, 736, 742)))
    GW.set((f - 545) / 26., 0)
KICKS += [(q, .16) for q in LAND] + [(SNIP, .35), (STICK, .4), (DONE, .5)]
if __name__ == "__main__": run2(anim)
