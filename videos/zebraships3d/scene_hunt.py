# The gray and the blue ship. 143-407: "It's 1917. German submarines are sinking British ships, and you can't hide a ship on the open sea. Gray? They see you. Blue? They see the SMOKE!"
import os, sys; os.environ["BLIGHT"] = "zday"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zkit import *; from zkit import _em, _hull, _cyl, _hx
WV = [(.24, 10.0, 62, .050, .6, 1.5), (.10, 4.3, 18, .040, 2.0, 1.4), (.18, 23., 100, .07, 0., 1.3)]
WM, _ = watermat("w", ("#123a86", "#1f6cc0", "#5cb8ec"), ("#123a86", "#1f6cc0", "#5cb8ec"), z=(-.42, .46), hz=(40., 140.), haze=("#f2dfd6", "#f2dfd6"), fade=(20., 60.))
S = FSea("sea", WV, WM, r0=90., R=190., n=190, s_=5.2, inkr=(16., 48.)); U0 = .085
def plate(base, dark, light_):
    def fn(d, S_):
        w, h = S_; X = lambda u: (u / UW + .5) * w; Z = lambda z: h - z / ZH * h; d.rectangle((0, 0, w, h), fill=base); k = w / UW
        for z in (1.05,): d.line((0, Z(z), w, Z(z)), fill=dark, width=int(k * .035))
        for i in range(-11, 12):
            d.line((X(i), Z(.2), X(i), Z(2.9)), fill=dark, width=int(k * .025))
            if abs(i) < 9: x, y, r = X(i + .5), Z(1.52), k * .17; d.ellipse((x - r, y - r, x + r, y + r), fill="#ffe08a", outline="#2a2440", width=int(k * .055)); d.ellipse((x - r * .5, y - r * .5, x, y), fill="#fff8dc")
        for z in (3.45, 4.1): d.line((0, Z(z), w, Z(z)), fill=light_, width=int(k * .03))
    return fn
GRY = ctex("gray", (4096, 1536), plate("#9aa3b4", "#7f889c", "#b4bccb")); BLU_ = ctex("bluep", (4096, 1536), plate("#2f7fd0", "#2468b0", "#5a9fe4"))
HM, HK = wipemat("zb_two", GRY, BLU_, -1., 0., .16); SH = Ship("sh", HM, .026); BW = BowWave("bw", S); SM = Smoke("sm", 30, "#3a3350", life=84)
CA = ride(captain("ca", 5), SH.root); RG = lifering("ring", None); RG.parent = SH.root; gl_ = glyphs("yr", "1917", .36, .165, T.flat("zyear", "#1c2f72"), -.103, 21); gl_.parent = RG
rs = .865; RP = V((rs * LB(1.) + .10, -float(HW(rs, 1.)) - .02, float(ZT(rs)) + .70)); RG.location = RP; RG.rotation_euler = (0, 0, D2(24)); I(rod("rgp", RP + V((0, .02, -.40)), RP + V((0, .02, -.78)), .03, RAILM, c="noline"), .009, SH.root, False)
S2 = ride(sailor2("s2", 8), SH.root)
PE = [Peri(f"pe{i}", 1.5, k) for i, k in enumerate((1., .9, .95, .9))]; PRG = [ringm(f"prg{i}", .30, .06, i + 2, 1.1) for i in range(4)]
SHM = selflit("zshadow", "#0f2c6e", 1., .62); SB = [subshape(f"sb{i}", SHM, 1.15) for i in range(3)]
CLM = soft("zcl", "#fff4f0", shade=(.72, .74, .94), lo=-.2, hi=1.0); CL = [cloud_(f"c{i}", p, s, i + 1, CLM) for i, (p, s) in enumerate((((-70, 70, 14), 8.), ((-95, 30, 26), 10.), ((-30, 120, 18), 9.), ((-60, 110, 34), 10.), ((-5, 130, 34), 10.), ((60, 110, 16), 9.), ((-110, 0, 15), 8.)))]
FG = [FlyGull(f"fg{i}", 1.) for i in range(2)]; WP = Wipe(); CV = Cover("csmk", "#3a3350", "#4c4468"); finish_uv(); tinted((), skip=("char_outline", "sky_"))
E_ = lambda f, *ks: next((k[1] for k in reversed(ks) if f >= k[0]), ks[0][1])
KICKS += [(346, .8), (388, 1.2)]
C1 = V((14.6, -13.4, 2.0)); P1 = C1 + V((-1.75, 1.72, 0)); HERO = (P1.x, P1.y)      # the periscope of the close shot
def anim(f):
    g = f - 143; S.D = U0 * g; OFFK.default_value = (S.D, 0, 0, 1); sky("#2447a0", "#6f9ae0", "#ffe2c8", "#1f6cc0"); AMB.default_value = (.94, .95, 1.05, 1); light((.42, .80, -.60), 1.)
    M = SH.root; M.location = (0, 0, .05 * math.sin(g * .075) + .4 * float(S.h(0, 0, g))); M.rotation_euler = (.012 * math.sin(g * .06), -.010 * math.sin(g * .075 + .6), 0); HK.default_value = lerp(-12., 12., ss((f - 350) / 22))
    # ---- captain at the bow: looks out, sees them, hides behind the ring, looks up at the smoke
    hd = ss((f - 268) / 9) * (1 - ss((f - 330) / 6)); st_ = ss((f - 262) / 11) * (1 - ss((f - 330) / 6)); tx = V((math.cos(D2(24)), math.sin(D2(24)), 0)); cp = RP + V((-tx.y, tx.x, 0)) * .44 - tx * (.66 if f < 300 else 1.0) * (1 - st_); cx, cy = cp.x, cp.y; stp = [.10 * max(0, math.sin(math.pi * 3 * st_ + q)) * (0 < st_ < 1) for q in (0, math.pi)]; br_ = .10 * bump(f, 286, 5) + .10 * bump(f, 296, 5); dz = .45 * hd - br_ * hd; CA.at(cx, cy, 27 + 5 * hd); CA.z = float(ZT(rs)) - dz; fr = ss((f - 200) / 10) * (1 - hd); sm_ = ss((f - 384) / 6); fall = ss((f - 394) / 5); sh = ss((f - 150) / 7) * (1 - ss((f - 198) / 6)); sw = math.sin((f - 150) * .10)
    aR = V((-.20, -.05, .62)).lerp(V((-.235, -.20, 1.22)), sh).lerp(V((-.25, -.10, 1.03 + .02 * math.sin(f * 1.1))), fr).lerp(V((-.19, -.18, .86)), hd); aL = V((.20, -.05, .62)).lerp(V((.25, -.10, 1.03 + .02 * math.sin(f * 1.1 + 2))), fr).lerp(V((.19, -.18, .86)), hd)
    if f > 340: aR = V((-.20, -.05, .62)).lerp(V((-.19, -.02, .50)), fall); aL = V((.20, -.05, .62)).lerp(V((.19, -.02, .50)), fall)
    CA.pose(f, E_(f, (143, "smile"), (198, "pt_huh"), (211, "pt_fear"), (228, "pt_scream"), (262, "nervous"), (277, "pt_fear"), (306, "nervous"), (340, "happy"), (383, "pt_ooh"), (393, "bs_beg")), armL=tuple(aL), armR=tuple(aR), legs=((.085 + .06 * hd, .02 * hd, dz + stp[0]), (-.085 - .06 * hd, .02 * hd, dz + stp[1])), head_yaw=.45 * sw * sh + .10 * math.sin(f * .5) * fr, head_tilt=.05 * math.sin(f * .11), head_nod=-.30 * sm_ * (1 - fall) + .10 * fall, lean=.04 * hd, look=0)
    su = .60; S2.at(su * LB(1.), -.9, 60); S2.z = float(ZT(su)); S2.pose(f, E_(f, (143, "smile"), (204, "pt_fear"), (340, "smile"), (384, "shock")), armL=(.18, -.08, .60), armR=(-.18, -.08, .60), head_yaw=.2 * math.sin(f * .08))
    # ---- long shadows glide in under the ship
    for i, ((d, X, Y), (x0, y0, x1, y1, t0)) in enumerate(zip(SB, ((17, -20, 9.6, -7.2, 194), (-6, -21, 3.2, -8.4, 197), (27, -9, 15.2, -2.6, 200)))):
        u = eo(max(0, (f - t0) / 52), 2); x, y = lerp(x0, x1, u), lerp(y0, y1, u); a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a); Xw, Yw = x + X * c - Y * s + 0, y + X * s + Y * c; d.set(np.stack([Xw, Yw, S.h(Xw, Yw, g) + .035], 1)); d.o.hide_render = not 194 <= f < 326
    # ---- periscopes
    SPT = ((9.4, -6.9, 211), (3.4, -8.0, 219), (15.0, -2.5, 226), (*HERO, 326))
    for i, (p, (x, y, t0), r) in enumerate(zip(PE, SPT, PRG)):
        up = eo((f - t0) / 9, 2.4) + .10 * bump(f, t0 + 10, 5); on = t0 <= f and (i == 3 or f < 327); z = float(S.h(x, y, g)); face = math.degrees(math.atan2(8.6 - x, -(0 - y)))
        if i == 3:
            up = 1 + .10 * ss((f - 383) / 4); face = key(f, (326, 206), (337, 200), (345, 38), (357, 38), (366, 118), (373, 96), (381, 150), (420, 160)); lk = (0, 0) if f < 366 else (.3 * math.sin(f * .3), 0); nod = -24 * ss((f - 381) / 6); lid = key(f, (326, .30), (346, .02), (356, .30), (366, .55), (378, .50), (384, .0)); p.act(lid, lk)
        else: nod = 0; p.act(.30 - .28 * bump(f, t0 + 14, 9), (.25 * math.sin(f * .13 + i), 0))
        p.put((x, y, z - .02 + (.55 if i == 3 else 0)), face + 5 * math.sin(f * .08 + i), up, 3 * math.sin(f * .07 + i), nod); [setattr(o, "hide_render", not on) for o in p.all]; r.hide_render = not on; r.location = (x, y, z + .01); show(r, min(1, max(0, (f - t0) / 5)) * (1 + .08 * math.sin(f * .3)))
    for i, b in enumerate(FG): b.put(V((4 + 5 * i + .04 * g, 7 + 3 * i, 7.5 + i + .3 * math.sin(g * .06 + i))), -5, g + i * 9, .9)
    bpy.context.view_layer.update(); src = lambda b: SH.funnel(1 if int(b * 7) % 2 else -1); kf = lambda b: .42 + 2.0 * ss((b - 209) / 18); SM.go(g, src, lambda b: V((-.060, .004, lerp(.075, .150, ss((b - 209) / 16)))), 1., kf=kf); BW.set(g, 1., 1., U=U0)
    # ---- camera
    cz = float(ZT(rs)); A = V((RP.x + 1.45, RP.y - 2.75, cz + 1.15)); mx = RP - tx * .34; B = V((mx.x, mx.y, cz + .86)); A2 = V((RP.x + 1.05, RP.y - 1.75, cz + .92)); B2 = V((cx + .04, cy, cz + .74))
    cams(f, [(143, 0, 200, A + V((.7, -1.1, .3)), B + V((0, 0, .02)), 42, A, B, 42, 1.0, 9, V((cx, cy, cz + 1.)), .1), (194, 16, 236, (15.5, -15.5, 14.5), (7.6, -5.6, .3), 50, (15.0, -14.2, 12.5), (8.0, -5.0, .4), 50, 1.5, 11, V((8, -3, 1)), .1), (228, 15, 296, A, B, 40, A2, B2, 39, -1.0, 9, V((cx, cy, cz + .8)), .2), (288, 22, 327, (15.5, -12.0, 6.0), (6., -.5, 2.), 48, (24.5, -25.5, 12.5), (4., .5, .9), 46, 0, 11, V((6, 0, 2)), .1),
             (328, 0, 384, C1, C1 + V((-3.2, 3.75, .02)), 46, C1 + V((-.35, .1, .05)), C1 + V((-3.45, 3.9, .15)), 46, -1.5, 8, V((P1.x, P1.y, 1.5)), .1), (374, 18, 408, (16.2, -7.2, 3.3), (6.6, -1.05, 5.0), 51, (15.3, -6.7, 3.2), (6.7, -1.1, 5.0), 49, -1.0, 9, V((cx, cy, cz + 1.)), .1)])
    S.set(g); WP.set(.5 + .5 * (f - 142) / 12 if f < 154 else 0); CV.set(max(0, (f - 399) / 8))
if __name__ == "__main__": air_noshadow(); finish(anim, set(S.objs) | set(BW.objs))
