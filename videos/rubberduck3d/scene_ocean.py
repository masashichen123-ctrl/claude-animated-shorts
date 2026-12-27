# The open sea. 0-104 the hook ("Twenty-eight thousand bath toys once escaped into the OCEAN!"), 1256-1277 back out of the foam beside the same duck ("Because..."): the film loops.
import os, sys; os.environ["BLIGHT"] = "sea"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rkit import *; from rkit import _em, _hull, _cyl, _add, _hx
N = 1278
WV = [(.34, 9.5, 62, .055, .6, 1.5), (.13, 4.3, 18, .045, 2.0, 1.4), (.30, 23., 100, .08, 0., 1.3)]
WM, _ = watermat("w", ("#0b5fc4", "#17a0ea", "#58dcf6"), ("#0b5fc4", "#17a0ea", "#58dcf6"), z=(-.55, .60), hz=(40., 135.), haze=("#8fd6f8", "#8fd6f8"), fade=(20., 60.))
S = Sea("sea", WV, WM, r0=70., R=190., n=210, s_=5.4, inkr=(16., 48.))
D = Toy("duck", "du", .013, True); RG = ringm("rg", .47, .06, 2, 1.12)
r = random.Random(8); M = flockmesh(("duck", "beaver", "frog", "turtle"), .022, .55); FAR_ = {k: lod(me, .22, k + "f") for k, me in M.items()}; RM = ringm("rm", .47, .07, 5, 1.12); RMF = RM.data; FL = []
y = -4.6
while y < 95:
    st = 1.55 + max(0, y) * .030; half = 4.4 + max(0, y + 8) * .34; x = -half + r.uniform(0, st)
    while x < half:
        px, py = x + r.uniform(-.38, .38) * st, y + r.uniform(-.38, .38) * st; q = math.hypot(px, py)
        if q > 2.15 and not (py < .2 and -1.0 < px < 2.6): k = r.choices(("duck", "beaver", "frog", "turtle"), (62, 13, 13, 12))[0]; FL.append((inst(f"fl{len(FL)}", (M if q < 15 else FAR_)[k]), inst(f"fr{len(FL)}", RMF) if q < 32 else None, px, py, r.uniform(-55, 55), q, r.uniform(.92, 1.12), r.uniform(0, 6)))
        x += st
    y += st * .92
print("flock", len(FL)); RM.hide_render = True
CL = [cloud_("c0", (-15, 95, 20), 6.5, 1), cloud_("c1", (17, 110, 31), 8., 3), cloud_("c2", (-5, 120, 45), 7., 5), cloud_("c3", (26, 120, 17), 5., 7), cloud_("c4", (-34, 120, 36), 8., 9)]
SP = Splash("sp", 14, .06, .009); WP = Wipe()
finish_uv(); UP0 = 73
def anim(f):
    g = f - N if f > 600 else f; w = math.sin(g * .16); light((.50, .74, -.62), 1.); SP.off()
    # ---- the proud duck: glasses go up on the forehead, one eye winks, down again
    sl = key(g, (30, 0.), (37, 1.), (60, 1.), (66, 0.)); wk = bump(g, 51, 6); hy = key(g, (28, -8.), (38, 6.), (62, 6.), (74, -14.), (104, -14.)); up = ss((g - 74) / 8)
    dz = 0 if g >= 0 else -1.75 * (1 - eo((g + 19) / 10, 2.2)) + .16 * bump(g, -9, 5); lid = .30 if .3 < sl else .46
    swim(D, S, 0, 0, g, 24 + 3 * math.sin(g * .07), 1., .75, dz, pitch=-3 + 2.5 * w, roll=2.5 * math.sin(g * .11)); D.act(lids=(lerp(lid, .34, wk), lerp(lid, 1., wk)), look=(.35 * sl, .10 - .1 * sl), yaw=hy, nod=4 * sl - 7 * up + 1.5 * w - 6 * (1 - sl) * (g < 74), tilt=5 * sl + 3 * math.sin(g * .09), beak=.75 * max(bump(g, 43, 5), bump(g, 86, 9)), wing=.10 + .95 * up * (.75 + .25 * math.sin(g * .7)), slip=sl); D.eyes[1].l.scale = (1 + .13 * ss(wk / .12),) * 3  # the winking lid clears the pupil
    RG.location = V((0, 0, float(S.h(0, 0, g)) + .005)); RG.rotation_quaternion = V((0, 0, 1)).rotation_difference(S.n(0, 0, g, .35)) @ Euler((0, 0, D2(24))).to_quaternion(); show(RG, 1. if g >= 0 else ss((g + 13) / 6))
    if g < 0: SP.go(g, -17, (0, 0, float(S.h(0, 0, g))), .62, 16, v=.075, vz=.13, clear=True)
    # ---- "OCEAN": the others come up all round, near ones first
    for o, rg, x, y, a, q, k, p in FL:
        t = g - UP0 - .55 * min(q, 26); on = t > 0
        o.hide_render = not on
        if rg: rg.hide_render = not on
        if on:
            e = min(1, t / 9); u = 1 - (1 - e) ** 3 + .30 * math.sin(math.pi * e) * (1 - e * .3); bput(o, S, x, y, g, a + 5 * math.sin(g * .06 + p), k, .7, 3 * math.sin(g * .13 + p)); o.location.z -= 1.35 * (1 - u)
            if rg: rg.location = (x, y, float(S.h(x, y, g)) + .01); rg.rotation_quaternion = o.rotation_quaternion; rg.scale = (k * ss(t / 7),) * 3
    k = 1 - ss((g - 70) / 26); c = V((0, 0, k * float(S.h(0, 0, g)))); q = lambda *p: V(p) + c                # the camera rides the same wave
    if g < 0: cams(g, [(-24, 0, 0, q(-.35, -2.55, .45), q(0, .0, .34), 46, q(.30, -2.72, .92), q(.02, -.05, .56), 44, -1.5, 6, V((0, -.45, .65)) + c, .0)])
    else: cams(g, [(0, 0, 80, q(.30, -2.72, .92), q(.02, -.05, .56), 44, q(.80, -2.30, .78), q(.03, -.05, .62), 43, -1.5, 6, V((0, -.45, .65)) + c, .0), (70, 27, 130, (1.1, -7.9, 4.3), (.0, 4.0, .30), 47, (1.9, -10.4, 6.6), (.0, 6.6, .0), 48, .8, 9, V((0, 0, .5)), .0)])
    S.set(g); WP.set(.5 + .5 * (f - 1255) / 13 if f > 600 else 0)
if __name__ == "__main__": finish(anim)
