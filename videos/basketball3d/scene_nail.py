# frames 544-679 of basketball3d: the teacher on a ladder nails a basket to the balcony; the measuring tape drops from the rail: 10 FT
import os; os.environ["BLIGHT"] = "gym"
from bkit import *
from bkit import _em
H = Hall(far=False); JN = naismith(); JA = janitor(); mo_len(JA, 1.5); BK = Basket(); BR = bracket("bk"); BR.location = HC; B2 = Basket("b2"); B2.r.location = (-.80, -1.30, Basket.H + .02); LD = Ladder(); LD.put((.88, -1.02, 0), 0, .318); HM = hammer_(); TP = Tape(down=True, side=1)
ST = [student(i) for i in (0, 3, 6, 9, 10)]; PE = [peach(f"pe{i}", .085, i) for i in range(4)]; OB = oldball(); OB.location = (-1.75, -2.4, .155); bench("bn1", (-3.75, -2.7, 0), 2.0, 90)
SK = stars(5, "sk")
finish_uv()
HITS = (555, 563, 571, 578, 586); NX = V((.40, HC.y + HR - .03, HC.z - .035)); LC = NX + V((-.80, 0, 0))
KICKS.extend([(h, .45) for h in HITS] + [(636, .9)])
CAM = [(544, (-1.35, -4.50, 1.45), (.46, -.55, 1.80), 48), (575, (-1.00, -4.75, 1.55), (.48, -.5, 1.80), 48), (602, (-.55, -5.3, 1.55), (.46, -.55, 1.62), 50), (632, (-.10, -5.85, 1.45), (.42, -.6, 1.46), 50), (680, (.30, -5.5, 1.40), (.42, -.6, 1.48), 48)]
def anim(f):
    gain(1.03, .985, .90); glide(f, CAM, 0, 9)
    # the hammer: up slowly, down fast
    nx = next((h for h in HITS if h >= f), None); pv = max([h for h in HITS if h <= f] or [544]); a = 0.
    if nx is not None: gp = nx - pv; u = clamp((f - pv) / max(1, gp), 0, 1); a = 1.25 * (ss(u / .68) if u < .68 else 1 - ((u - .68) / .32) ** 2)
    out = -.07 * (1 - sum(f >= h for h in HITS) / 5)            # how far the nail still sticks out
    don = ss((f - 588) / 8); g = NX + V((.0, -.115 + out, -.24)) + V((.03 * a, -.16 * a, -.02 * a)); shk = sum(.03 * math.exp(-(f - h) / 2.2) * math.cos((f - h) * 2.2) for h in HITS if f >= h)
    BK.r.location = HC + V((0, 0, .3 * shk)); BK.r.rotation_euler = (.6 * shk, 0, 0) if f < 586 + 12 else (0, 0, 0); BR.rotation_euler = (0, .10 * (1 - ss((f - 555) / 2)) * 0, 0)
    q = 4.; JN.arm = .35 + .085 * (1 - ss((f - 588) / 10)); tp0 = V((.55, -.27, 2.40))
    pick = ss((f - 590) / 6); put = ss((f - 597) / 9); LDh = LD.at(.21, 2.36, -.03)
    climbpose(JN, f, LD, q, 288, off=-.25, hands=False, expr="neutral"); hipR = JN.W((-.215, -.02, .66)); hipc = V(hipR); hipc = hipc.lerp(tp0, put); aR = LDh.lerp(V(hipR), pick) if f < 597 else hipc
    sn = ss((f - 636) / 3); gg = g.lerp(JN.W((.29, -.10, .62)), don)
    L = look(JN, NX if f < 590 else tp0 if f < 612 else (.4, -1.0, .2) if f < 645 else (-.3, -4.6, 1.5)); w = ss((f - 590) / 8); L0, L1, L2 = look(JN, NX), look(JN, (.45, -.5, 1.6)), look(JN, (-.3, -4.9, 1.7)); m = ss((f - 600) / 9); n = ss((f - 648) / 8); mixl = {k: lerp(lerp(L0[k], L1[k], m), L2[k], n) for k in L0}
    climbpose(JN, f, LD, q, 288, off=-.25, hands=False, expr=ex(f, (0, "ck_strain"), (586, "happy"), (598, "smile"), (618, "pt_ooh"), (634, "shock"), (645, "dl_joy")), armL=gg, armR=aR if f >= 590 else LDh, poles=dict(L=(.5, .3, -.3), R=(-.5, .3, -.2)), head_tilt=.06 * a, squash=1 - .02 * shk * 20 * 0, nb=f > 630, **{**mixl, 'head_yaw': mixl['head_yaw'] * lerp(.30, 1, n)})
    # hammer: striking face to the wall, tilted back while it is lifted; later it hangs at his side
    HM.location = gg; HM.rotation_euler = (Euler((a * 1.05, 0, 0)).to_quaternion().slerp(Euler((2.85, 0, D2(20))).to_quaternion(), don)).to_euler()
    drop_ = 0 if f < 617 else clamp((f - 617) / 19, 0, 1) ** 1.9; bn = .06 * math.sin(math.pi * clamp((f - 636) / 5, 0, 1)); TP.r.location = (hipc.x + .0, hipc.y, hipc.z + .05); L_ = lerp(.07, 2.45, drop_) - bn; TP.set(L_, eo((f - 639) / 7, 3) if f > 639 else 0, .66)
    TP.r.rotation_euler = (0, 0, lerp(D2(108), 0, put))
    # the janitor holds the ladder
    JA.arm = .30; JA.at(1.46, -1.30, 284); lw = V((LD.at(.23, .95, 0))); lw2 = V((LD.at(.23, .62, 0))); JL = look(JA, JN.W((0, 0, 1.2))); hitk = sum(math.exp(-(f - h) / 3) * math.cos((f - h) * 1.8) for h in HITS if f >= h) if f < 610 else 0; JA.pose(f, ex(f, (0, "worried"), (590, "smile"), (622, "bs_huh"), (641, "gr_awe")), armL=lw, armR=lw2, poles=dict(L=(.5, .2, -.3), R=(-.5, .2, -.3)), squash=1 - .015 * hitk, **{**JL, "head_nod": max(JL["head_nod"], -.42)})
    TG = V((.35, -.5, 2.2)); TG2 = V((.35, -.5, lerp(2.3, .4, drop_)))
    for i, (a_, (x, y, yw)) in enumerate(zip(ST, ((-1.10, -.55, 72), (-.28, .34, 40), (1.95, .40, -50), (-1.95, .0, 62), (-.84, .46, 48)))):
        t = f + 17 * i; a_.at(x, y, yw, hop(f, 646 + 2 * i, .09, 10)); L = look(a_, TG.lerp(TG2, ss((f - 612) / 5)).lerp(V((.1, -.5, 1.9)), ss((f - 640) / 6))); k = {}
        if i == 1: bite = bump((f - 552) % 30, 14, 12); m_ = a_.W((.02 + .1 * (1 - bite), -.34, .98 + .0 * bite)); PE[0].location = m_; k = dict(armL=m_ + V((.0, 0, -.085)) + Matrix.Rotation(a_.yaw, 3, "Z") @ V((.02, .0, 0)), armR=(-.19, -.02, .55))
        elif i == 0: k = dict(armL=(.08, .17, .62), armR=(-.08, .17, .62))
        elif i == 4: up = ss((f - 640) / 6); k = dict(armL=tuple(V((.17, -.12, .72)).lerp(V((.28, -.02, 1.26)), up)), armR=tuple(V((-.17, -.12, .72)).lerp(V((-.28, -.02, 1.26)), up)))
        else: k = dict(armL=(.19, -.03, .55), armR=(-.17, -.12, .70))
        a_.pose(f, ex(f, (0, ("bs_huh", "bs_chewa", "pt_ooh", "skeptical", "gr_awe")[i]), (590, ("smile", "bs_chewb", "smile", "bs_huh", "happy")[i]), (640, ("pt_ooh", "shock", "dl_joy", "gr_awe", "dl_joy")[i])), **k, **L)
    for i, (x, y, z) in enumerate(((0, 0, 0), (-.1, .08, .0), (.10, .06, .02))): PE[i + 1].location = B2.r.location + V((x, y, z - .10)); PE[i + 1].rotation_euler = (0, 0, i)
    for i, o in enumerate(SK):
        h = max([h for h in HITS if h <= f] or [0]); u = (f - h) / 7; a1 = math.tau * (i + .3) / 5; o.location = NX + V(((.10 + .16 * u) * math.cos(a1), -.16, (.10 + .16 * u) * math.sin(a1))); show(o, .06 * math.sin(math.pi * u) if 0 < u < 1 else 0); o.rotation_euler = (0, i + u, 0)
    glide(f, CAM, 0, 9)
if __name__ == "__main__": run2(anim)
