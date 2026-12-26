# The market in golden light. 241-291 "Spent the coin. Kept the silver."   374-459 "And who notices a slightly smaller coin? Nobody."   560-647 "Shave the edge now and the ridges are gone. Busted."
import os; os.environ["BLIGHT"] = "golden"
from kit import *; from kit import _em, _hull, _cyl
from sets import half_timber, COBBLE, OAK, TIMBER, barrel, cart, stall
BUST = 631; FILE0, FILE1 = 562, 590
# ---------------- set
import sets as _ST
_ST.PLASC[:] = ["#ffd58a", "#ff9f6e", "#ffc24f", "#f7a3a0", "#ffe3a3", "#f2b45c"]; _ST.TIMBER = TIMBER = T.toon("mk_timber", "#ffffff", tex=P.planks("mk_timber", "#a0522e", "#5c2a22", 6, size=512, nails=False, grain=1.2), shadow=SH)
o = T.box("ground", (40, 30, .1), (0, 4, -.05), T.toon("mk_cob", "#ffffff", tex=P.tiles("mk_cob", "#f0c88e", "#b98262", n=7, size=1024, seed=17, bond=.5, jit=14), shadow=SH)); T.uv_box(o, 2.2)
x = -11.6
for k, (w_, h) in enumerate(((3.6, 4.2), (3.4, 3.7), (3.2, 4.5), (3.4, 3.9), (3.5, 4.4), (3.4, 3.8), (3.8, 4.3))): half_timber(x, x + w_, h, k + 1, c=FAR, y=5.4 + .3 * (k % 2)); x += w_
stall("sta", -4.2, 3.3, FAR, 0); stall("stb", 2.9, 3.5, FAR, 1); cart("crt", -1.75, 3.0, FAR, 25); barrel("br1", -.92, 2.3, FAR, 1.1); barrel("br2", -3.55, 1.45, FAR, 1.15); barrel("br3", -3.05, 1.8, FAR, 1.)
for i, a in enumerate(((-9, 30, 15, 2.6), (3, 34, 17, 3.2), (13, 30, 13, 2.2))): cloud(f"cl{i}", *a, 40 + i)
# strings of little flags across the square
for j, (xa, xb, y, z) in enumerate(((-5.2, -.4, 2.2, 2.75), (-.4, 4.2, 2.4, 2.85), (-6, 3, 4.2, 3.7))):
    L = [V((lerp(xa, xb, i / 14), y, z - .30 * math.sin(math.pi * i / 14))) for i in range(15)]
    for i, (a, b) in enumerate(zip(L, L[1:])): rod(f"fs{j}{i}", a, b, .010, INKT); m = (a + b) / 2; o = prism(f"fg{j}{i}", [(m.x - .10, m.z - .005), (m.x + .10, m.z - .005), (m.x, m.z - .22)][::-1], y, .006, (RED, BUTR, sf("teal", "#2fa39a"), WHT)[i % 4], None, .008)
# the bread stall
CX0, CX1, CZT = -.02, 1.70, .64; CLA = T.toon("mk_red", "#e2433a", shadow=SH); CLB = T.toon("mk_cream", "#fff3da", shadow=SH)
for i in range(9): T.box(f"cs{i}", ((CX1 - CX0) / 9, .30, CZT), (CX0 + (CX1 - CX0) * (i + .5) / 9, .32, CZT / 2), CLA if i % 2 else CLB)
box("ctop", CX1 - CX0 + .10, .42, .06, ((CX0 + CX1) / 2, .32, CZT + .01), WOODP, .012, c=W)
for x in (CX0 + .02, CX1 - .02): rod(f"sp{x}", V((x, 1.15, 0)), V((x, 1.15, 2.15)), .035, WOODP); rod(f"sq{x}", V((x, 1.15, 2.13)), V((x, .10, 1.92)), .025, WOODP)
for i in range(9): a = T.box(f"aw{i}", ((CX1 - CX0 + .3) / 9, 1.15, .03), (CX0 - .15 + (CX1 - CX0 + .3) * (i + .5) / 9, .62, 2.06), CLB if i % 2 else CLA, rot=(.20, 0, 0)); lathe(f"av{i}", [(0, 0), (.105, 0), (.105, .02), (0, .02)], CLB if i % 2 else CLA, W, 20).matrix_world = Matrix.Translation((CX0 - .15 + (CX1 - CX0 + .3) * (i + .5) / 9, .045, 1.935)) @ Matrix.Rotation(math.pi / 2, 4, "X")
for i in range(4): T.box(f"shf{i}", (1.5, .20, .03), (.84, 1.32, .55 + .36 * i), WOODP) if i < 3 else None
for i in range(10): o = loaf(f"ls{i}", .10, "noline", .007); o.location = (.22 + .30 * (i % 5), 1.32, .565 + .36 * (1 + i // 5))
for i, (x, y) in enumerate(((.86, .28), (1.14, .34), (1.42, .28), (1.28, .22))): o = loaf(f"lc{i}", .125, "noline", .008); o.location = (x, y, CZT + .04 + .0 * i)
box('awb', CX1 - CX0 + .34, .03, .15, ((CX0 + CX1) / 2, .025, 1.985), sf('teal', '#2fa39a'), .01, c=W)
# a crate as a work bench, to the left of the stall
BX, BY, BZ = -2.35, -.20, .46; box("crate", .56, .40, .05, (BX, BY, BZ - .025), WOODP, .008, c=W); T.box("crb", (.50, .34, BZ - .05), (BX, BY, (BZ - .05) / 2), T.toon("mk_dk", "#8f4a34", shadow=SH))
for z in (.09, .25, .385): box(f"crs{z}", .56, .40, .105, (BX, BY, z - .02), WOODP, .006, c=W)
finish_uv()
# ---------------- cast and props
TH = thief(); BK = baker(); GD = guard(); T1 = towns("t1", 0); T2 = towns("t2", 1, 12); T3 = towns("t3", 2, 15)
SK = sack("sk", k=.78); LF = loaf("lf", .125, "noline", .008); C1 = Coin("c1", .115, .020, "king", n=48, ridge=0., ol=.0065); C2 = Coin("c2", .150, .024, "king", n=48, ridge=0., ol=.007); DR = dashring("dr", .180, 18, w=.009); C3 = Coin("c3", .205, .040, "cat", n=46, ol=.008, depth=.075); FT = filetool("ft"); FT.scale = (.8,) * 3; SV = Rig("sv", 20, .022); ST = stars(8)
CRUMB = curlheap("cr", .10, .05, .035, 7); CRUMB.location = (BX + .16, BY - .10, BZ)
def townfolk(f, joy=0):
    w = math.sin(f * .25)
    for i, (a, x, y, yw, ex) in enumerate(((T1, -.70, 1.55, 10, "smile"), (T2, 1.95, 1.15, -28, "happy"), (T3, -4.6, 1.1, 40, "smile"))): a.at(x, y, yw); a.pose(f + 7 * i, ex, head_tilt=.05 * math.sin(f * .2 + i), head_yaw=.25 * math.sin(f * .08 + i * 2), armR=(-.17, -.05, .53 + .01 * w))
def anim(f):
    for o in [*ST, FT, SK, LF, DR, CRUMB]: show(o, 0)
    for c in (C1, C2, C3): c.put((0, 0, -9))
    SV.reset(); GD.hide(); w = math.sin(f * .33); townfolk(f)
    X, Y = -.27, .02; BXX, BYY = .50, .66
    if f < 330:                          # ---- the coin buys a loaf, the silver stays in the sack
        g = ss((f - 238) / 9); tk = ss((f - 256) / 8); bk = ss((f - 251) / 7); tn = ss((f - 262) / 8); sh = ss((f - 264) / 7); meet = V((.12, .28, 1.00)); lp0 = V((.30, .27, CZT + .04))
        hr0 = V((X + .08, Y - .30, .88)); hc = hr0.lerp(meet, g); own = f < 253; bh = V((BXX - .20, BYY - .22, .80)).lerp(meet + V((.03, .0, -.02)), ss((f - 242) / 8)).lerp(V((BXX - .02, BYY - .28, .92)), bk)
        push = ss((f - 249) / 7); lc = lp0.lerp(V((.05, .21, CZT + .04)), push); hug = V((X + .22, Y - .16, .74)); hl = hc if f < 254 else hc.lerp(lc + V((-.04, -.02, .10)), ss((f - 254) / 5)).lerp(hug + V((.04, -.02, .08)), tk) if f < 270 else hug + V((.04, -.02, .08))
        skp = V((X - .13, Y - .25, .60 + .012 * w)).lerp(V((X - .30, Y - .30, 1.02 + .03 * abs(math.sin(f * .42)))), sh)
        TH.at(X, Y, lerp(48, 4, tn), hop(f, 266, 275, .06)); TH.pose(f, "smug" if f < 247 else "smile" if f < 262 else "laugh" if f < 280 else "dl_joy", armL=hl, armR=skp, lean=.10 * g * (1 - tk), head_tilt=.07 * w * sh, head_yaw=.15 * (1 - tn), head_nod=.05)
        grab(SK, TH, "R", k=.78); SK.rotation_euler = (0, .16 * math.sin(f * .42) * sh, 0); LF.location = lc.lerp(hug, tk) if f < 270 else hug; LF.rotation_euler = (.5 * tk, 0, 0); show(LF, 1); LF.location.z += TH.z * (f >= 262)
        aw = ss((f - 266) / 13); BXX += .95 * aw; BK.at(BXX, BYY, -38 + 20 * bk + 80 * aw); BK.pose(f, "smile" if f < 250 else "happy", armR=bh, armL=lc + V((.12, .03, .08)) if f < 256 else V((BXX + .16, BYY - .22, .78)), lean=.16 * (1 - bk) * ss((f - 240) / 8), head_tilt=.05 * w)
        h = (TH if own else BK).ch.hand_world("L" if own else "R"); C1.put(h + V((.03, -.03, .085)), -10 + 8 * w, 0); burst(ST, f, 251, meet + V((0, -.05, .08)), .14, .30, .055, 13); burst(ST, f, 270, skp + V((0, 0, -.12)), .22, .34, .055, 16) if f >= 270 else None
        fk = lambda: V((X, Y, 1)); cams(f, [(241, 0, 268, (.50, -3.65, 1.30), (.14, .2, 1.03), 44, (.12, -3.15, 1.20), (.02, .2, 1.00), 44, 1.2, 4.5, fk, .3), (258, 14, 300, (-.10, -3.0, 1.15), (-.18, .1, 1.0), 43, (-.42, -2.35, 1.06), (-.27, .1, .98), 43, -1.4, 4.5, fk, .15)]); return
    if f < 500:                          # ---- nobody notices
        ring = ss((f - 396) / 5) * (1 - ss((f - 434) / 5)); shr = ss((f - 440) / 4); sh = shr * (1 - .25 * ss((f - 450) / 8)); wig = .10 * math.sin(f * .30) * (1 - ss((f - 392) / 5)); cp = V((BXX - .27, BYY - .34, .98)); dn = ss((f - 432) / 7); cp = cp.lerp(V((BXX - .30, BYY - .20, .92)), dn)
        BK.at(BXX, BYY, -12); hb = cp + V((.135, -.035, -.085)); BK.pose(f, "smile" if f < 390 else "skeptical" if f < 412 else "pt_huh" if f < 436 else "bs_huh", armR=hb, armL=V((BXX + .20, BYY - .20, .74)).lerp(V((BXX + .32, BYY - .18, 1.0)), shr), head_tilt=.10 * ss((f - 396) / 6) * (1 - shr) + .12 * shr, head_nod=.05, head_yaw=-.20 * (1 - shr), lean=.05 + .05 * ss((f - 396) / 6) * (1 - shr))
        C2.put(BK.ch.hand_world("R") + V((-.135, .035, .085)), 40 * wig * 2 - 6, 0); DR.location = C2.root.location + V((0, -.03, 0)); show(DR, ring * (1 + .10 * bump(f, 401, 5) + .03 * math.sin(f * .5))); DR.rotation_euler = (0, f * .03, 0)
        for a, x, y, yw, ex in ((T1, .04, 1.00, 8, "bs_huh"), (T2, lerp(1.75, 1.0, ss((f - 428) / 12)), .98, -16, "pt_huh")):
            s_ = ss((f - 441 - (3 if a is T1 else 5)) / 4); lk = ss((f - 398) / 8) * (1 - s_); a.at(x, y, yw); a.pose(f, "smile" if f < 398 else "neutral" if s_ < .1 else ex, armL=V((x + .17, y - .06, .55)).lerp(V((x + .30, y - .22, 1.0)), s_), armR=V((x - .17, y - .06, .55)).lerp(V((x - .30, y - .22, 1.0)), s_), head_yaw=(.35 if a is T1 else -.35) * lk, head_tilt=.13 * s_ * (1 if a is T1 else -1) + .03 * w)
        s_ = ss((f - 438) / 4); TH.at(X, Y - .06, 26 - 14 * s_); TH.pose(f, "smug" if f < 396 else "worried" if f < 434 else "smile" if f < 446 else "laugh", armL=V((X + .17, Y - .12, .56)).lerp(V((X + .30, Y - .30, 1.0)), s_), armR=V((X - .17, Y - .12, .56)).lerp(V((X - .28, Y - .30, 1.0)), s_), head_tilt=-.12 * s_ + .04 * w, head_yaw=.40 * ss((f - 380) / 6) * (1 - s_), lean=.04)
        fk = lambda: V((BXX, BYY, 1)); cams(f, [(374, 0, 432, (.52, -3.45, 1.16), (.17, .4, 1.03), 43, (.12, -3.20, 1.14), (.14, .4, 1.03), 43, -1.2, 4.5, fk, .3), (426, 14, 460, (.20, -4.08, 1.22), (.26, .4, 1.0), 44, (.36, -3.95, 1.18), (.27, .4, 1.0), 44, 1.0, 4.5, fk, .1)]); return
    # ---- ridges today: one stroke and everybody sees it
    BK.at(BXX, BYY, -12); BK.pose(f, "smile"); q = max(0, min(1, (f - FILE0) / (FILE1 - FILE0))); r_, g_ = C3.flat_cut(66, 33); C3.edge(1 - (1 - g_) * q, 1 - (1 - r_) * q); wk = f < FILE1
    p = 4.5; t = max(0, f - FILE0); k_, u = divmod(t, p); u /= p; sx = -.06 + .12 * (ss(u / .55) if u < .55 else 1 - ss((u - .55) / .45)); up = ss((f - FILE1 - 1) / 7); hx, hy = BX, BY + .37
    a0 = D2(66) - math.pi / 2; dr = V((math.cos(a0), 0, math.sin(a0))); n_ = V((math.cos(D2(66)), 0, math.sin(D2(66)))); base = V((BX - .02, BY + .02, BZ + .205)); hold = V((BX + .02, BY - .02, .805)); cp = base.lerp(hold, up); real = ss((f - 604) / 5); b = f >= BUST; jmp = hop(f, BUST - 1, BUST + 9, .10); cp = cp + V((0, 0, jmp)); jt = .012 * math.sin(f * 2.4) * (f > BUST)
    C3.put(cp + V((jt, 0, 0)), 24 * (1 - up) - 10 * up, -.45 * up * 0, 0); TH.at(hx + jt, hy, 0, jmp - .10 * (1 - up) * 0)
    con = cp + n_ * (.205 * (1 - .10 * q) + .012 + .02 * (u > .55) * wk) - dr * (.24 - sx * wk); hl, hr = cp + V((.19, .02, -.05)), cp + V((-.19, .02, -.05)); hR = con.lerp(hr, up); hL = (cp + V((.17, .0, -.10))).lerp(hl, up)
    gx = key(f, (594, BX + 1.75), (621, BX + .52), e=lambda u: max(0, min(1, u)) * .4 + .6 * ss(u)); GD.at(gx, BY + .52, -72)
    TH.pose(f, "smug" if f < 574 else "dl_joy" if f < 602 else "bs_huh" if f < 608 else "worried" if f < BUST else "pt_scream", armL=hL, armR=hR, lean=.16 * (1 - up) - .06 * b, head_tilt=.05 * w * (1 - b) + .05 * math.sin(f * 1.7) * b, head_nod=.18 * (1 - up) + .10 * real * (1 - b), head_yaw=.35 * ss((f - 616) / 5) * (1 - b), squash=1 + .10 * bump(f, BUST + 2, 4))
    if f > 592:
        hs = V((hx + .13, hy - .02, .90 + jmp)); rh = ss((f - BUST + 6) / 6); ov = .10 * math.sin(math.pi * rh)
        walk(GD, f, gx, BY + .52, lerp(-72, -40, ss((f - 620) / 8)), BX + 1.75 - gx, 1 - ss((f - 620) / 7), expr="angry" if f < 640 else "smug", armR=V((gx - .10, BY + .30, .60)).lerp(hs, rh) + V((0, 0, ov)), head_nod=.08, head_tilt=.04 * w)
    if up < 1 and f < FILE1 + 6: show(FT, .8 * (1 - ss((f - FILE1) / 5))); FT.location = TH.ch.hand_world("R"); FT.rotation_euler = (0, -a0, 0)
    SV.spray(f, FILE0, FILE1, lambda t: tuple(base + n_ * .20), BZ + .01, 2, (.012, -.006), 22); show(CRUMB, q)
    top = C3.root.location + V((.10, -.06, .17)); burst(ST, f, 608, top + V((.06, 0, .05)), .10, .20, .040, 10); burst(ST, f, BUST, V((hx + .12, hy - .1, 1.0)), .22, .46, .08, 15) if f >= BUST else None
    fk = lambda: V((BX, BY, .9)); cams(f, [(560, 0, 606, (BX + .55, -3.05, 1.10), (BX + .06, 0, .84), 43, (BX + .12, -2.45, 1.02), (BX + .04, 0, .88), 43, 1.2, 4.5, fk, .15), (602, 18, 648, (BX + .10, -3.25, 1.12), (BX + .24, 0, .93), 43, (BX + .20, -2.85, 1.06), (BX + .22, 0, .96), 43, -1.4, 4.5, fk, .15)])
def hop(f, a, b, h): u = (f - a) / (b - a); return h * math.sin(math.pi * u) if 0 < u < 1 else 0
KICKS += [(BUST, .8), (441, .25)]
if __name__ == "__main__": run2(anim)
