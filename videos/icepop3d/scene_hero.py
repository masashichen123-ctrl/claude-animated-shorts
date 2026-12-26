# 0-120. Frosty morning on the back porch: an ice pop as big as the boy; "ELEVEN" he pops up over its top, "ACCIDENT" he slips and lands on the ice.
import os, sys; os.environ["BLIGHT"] = "day"
from porch import *; from porch import _em, _hull
PX_, PY_ = .06, 0.
P1 = Pop("p1", glints=10); K = frank(); TG = Tongue(); ST = stars(7); CT = CatNap(); IC = patch("ipatch", 1.02, .62, 4)
ICL = [(icicle(f"ic{i}", .020 + .006 * (i % 3), .10 + .05 * ((i * 5) % 4) / 3), x) for i, x in enumerate((-1.02, -.90, -.80, -.62, .50, .66, .74, .90, 1.02, 1.12))]
for e, x in ICL: e.location = (x, YR - .10, .706)
SN = [T.ell(f"sn{i}", (.012,) * 3, (0, 0, 0), selflit("snow", "#ffffff"), c="noline", seg=8, rings=6) for i in range(16)]
finish_uv(); tinted(FROSTY)
KICKS += [(23, .5), (52, .7), (93, .55)]
EMP = [*ST]
def anim(f):
    tod(3.); FRO.default_value = .60; [hide(o) for o in EMP]; IC.location = (.04, -.36, 0); CT.set(f, (.86, YR - .02, .768), .92)
    pat = bump(f, 23, 4); bo = bump(f, 53, 5); sl = ss((f - 89) / 4) * (1 - ss((f - 95) / 8)); wob = .020 * math.sin((f - 23) * 1.25) * math.exp(-max(0, f - 23) / 5) * (f >= 23) + .035 * math.sin((f - 91) * .9) * math.exp(-max(0, f - 91) / 8) * (f >= 91)
    P1.put((PX_, PY_, .012), (0, wob, 0))
    top = V((PX_, 0, 1.14))
    if f < 40:                                  # hugs it, tongue ready; "ICE": a pat; then he ducks behind it
        x = lerp(-.52, -.49, ss(f / 8)); K.at(x, -.10, 66)
        near = V((-.285, -.235, .70)).lerp(V((-.36, -.27, .86)), bump(f, 18, 5)); far = V((-.24, .24, .80)); lick = .5 - .5 * math.cos(f * math.tau / 16); lv = ss((f - 31) / 3)
        ex = "ip_lick" if f < 17 else "grin" if f < 27 else "dl_joy"; kw = dict(head_yaw=-.52 - .34 * ss((f - 16) / 5), head_tilt=-.10 * lick * (1 - lv) + .10 * pat, head_nod=-.10 * lick * (1 - lv))
        if f < 31: K.pose(f, ex, armR=near, armL=far, lean=.13 - .03 * lick, squash=1 - .04 * pat, nb=0 if f < 30 else None, legs=[(.10, 0, 0), (-.10, .02, 0)], **kw)
        k = 1 - ss((f - 14) / 3)
        if k > .02: m = mouth(K, .07, .36); tip = V((-.335, -.13, lerp(.86, .97, lick))); tip = m.lerp(tip, k); TG.set(m - (tip - m) * .12, tip, .036)
        else: TG.hide()
        if f >= 31:                              # tiptoes round the corner
            u = ss((f - 31) / 9); q = V((x, -.10, 0)).lerp(V((-.60, .22, 0)), u); stride(K, f, q.x, q.y, 66 + 100 * u, .36 * u, min(1, u * 6), expr=ex, st=.24, **kw)
    else:
        TG.hide()
        if f < 45:
            u = ss((f - 40) / 5); q = V((-.60, .22, 0)).lerp(V((.02, .62, 0)), u); stride(K, f, q.x, q.y, 166 - 40 * u, .36 + .74 * u, 1 - .8 * u, expr="dl_joy", st=.24, squash=1 - .20 * u)
        elif f < 88:                            # up over the top edge, holds the rim
            up = eo((f - 48) / 5, 3) if f >= 48 else 0; z = lerp(-.45, .455, up) + .10 * math.sin(math.pi * ss((f - 48) / 9)) * (f < 57); x = lerp(.05, -.215, ss((f - 47) / 5)) + .05 * math.sin((f - 57) * .13) * ss((f - 57) / 6); sway = ss((f - 80) / 8)
            K.at(x - .05 * sway, .56, 4 - 8 * sway, z); g1, g2 = V((-.33, .27, 1.175)), V((-.095, .31, 1.185)); w = ss((f - 60) / 4) * (1 - ss((f - 78) / 4)); wave = V((-.50 + .05 * math.sin(f * .9), .10, 1.60))
            K.pose(f, "dl_joy" if f < 58 else "grin" if f < 76 else "happy" if f < 82 else "shock", armR=g1.lerp(wave, w), armL=g2, head_tilt=.09 * math.sin((f - 56) * .22) * ss((f - 56) / 5) - .10 * sway, head_yaw=.06, squash=1 + .10 * bo - .04 * bump(f, 58, 4), nb=0 if f < 60 else None)
        elif f < 120.5:                          # slips off to the left, thump on the ice, slides in front and spins to a stop
            u = max(0, min(1, (f - 86) / 7)); sat = ss((f - 88) / 5); p = V((lerp(-.265, -.56, ss(u * 1.7) - .45 * ss((u - .5) / .5)), lerp(.56, -.62, ss((u - .12) / .88)), max(0, lerp(.455, 0, u * u)) + .16 * math.sin(math.pi * min(1, u)))); s = eo((f - 93) / 24, 2.4) if f > 93 else 0
            p = p.lerp(V((.16, -.74, 0)), s); hz = -.30 * .84 * sat; bnc = .07 * math.sin(math.pi * ss((f - 93) / 6)) * (93 < f < 99); yaw = 20 * sat * math.cos((f - 92) * .30) * math.exp(-max(0, f - 93) / 11)
            K.at(p.x, p.y, yaw, p.z + hz + .035 * sat + bnc); fl = 1 - ss((f - 93) / 5); up_ = lambda q: K.W(q); a = f * .5
            K.pose(f, "pt_scream" if f < 97 else "ck_dizzy" if f < 109 else "dl_joy", armL=(.20 + .10 * fl, -.02 - .10 * fl, lerp(.42, 1.0, fl)), armR=(-.20 - .10 * fl, -.02 - .10 * fl, lerp(.42, 1.0, fl)), legs=[tuple(V((.085, 0, 0)).lerp(V((.13, -.36, .34 + .10 * bump(f, 95, 4))), sat)), tuple(V((-.085, 0, 0)).lerp(V((-.13, -.36, .34 + .10 * bump(f, 97, 4))), sat))], head_tilt=.16 * math.sin(f * .45) * (f > 95) * (1 - ss((f - 106) / 8)), squash=1 - .14 * bump(f, 94, 3), nb=None if f > 109 else 0, lean=-.05 * sat)
            burst(ST, f, 93, p + V((0, .02, .62)), .34, .66, .085, 16, .15, math.pi - .15)
    for i, o in enumerate(SN):                   # glitter of frost in the air
        q = (f * .0035 * (1 + .3 * (i % 3)) + i * .137) % 1; o.location = (-1.0 + 2.0 * ((i * .381) % 1) + .05 * math.sin(f * .05 + i), .30 + .25 * (i % 2), 2.3 - 2.0 * q); show(o, .9 * math.sin(math.pi * q) * (.6 + .4 * math.sin(f * .3 + i * 2)))
    cams(f, [(0, 0, 47, (.02, -3.34, 1.02), (-.13, 0, .86), 42.5, (-.12, -3.46, 1.16), (-.10, 0, .90), 42.5, -.4, 5, lambda: V((0, -.3, .8)), 0), (47, 12, 121, (-.14, -3.50, 1.24), (-.09, 0, .90), 43, (.02, -3.52, 1.06), (.02, 0, .78), 43, .3, 5, lambda: V((0, -.4, .8)), 0)])
    P1.twinkle(f + 6)
if __name__ == "__main__": finish(anim)
