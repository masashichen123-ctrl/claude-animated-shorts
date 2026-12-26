# The staircase of a warm house. 0-77 "The Slinky was never meant to be a toy!"   985-1095 "Eighty feet of wire. Exactly one trick. And the best part?" (runs into frame 0)
import os; os.environ["BLIGHT"] = "day"
from kit import *; from kit import _em, _hull, _cyl
TOT = 1096; D, H = .46, .22; KT = 6; PER = 12; T0 = -11
# ---------------- set: stairs come down to -y, the hall floor is z = 0
WALL = ttex("st_wall", P.planks("sl_st_wall", "#ffae3a", "#ee8f2a", 6, knots=False, nails=False, grain=.12, size=512)); WAIN = tn("st_wain", "#8a2f4a"); CRM = tn("st_cream", "#fff0d0", (.80, .72, .84)); WD = ttex("st_wood", P.planks("sl_st_woodp", "#b5623a", "#7a3a28", 5, size=512, vertical=False, grain=.8)); WDR = tn("st_woodr", "#7a3626"); GRUN = tn("st_run", "#1f9fae"); GEDG = tn("st_edge", "#ffc83a")
FLO = ttex("st_floor", P.planks("sl_st_floorp", "#d98a46", "#8e4e2c", 6, joints=True, size=1024)); YB = 4.0; XL, XR = -1.05, .95; TOP = H * KT
wb("floor", 9, 9, .1, (0, -2.0, -.05), FLO, 1.6)
prof = [(-.23 + D, -.2)]
for k in range(1, KT + 1): prof += [(D * k - .23, H * k - .045), (D * k - .26, H * k - .045), (D * k - .26, H * k), (D * (k + 1) - .23, H * k)]
prof[0] = (D - .23, -.2); prof[-1] = (YB + .2, TOP); prof += [(YB + .2, -.2)]; xprism("stairs", prof, XL - .2, XR, WD, riser=(WDR, WDR))
r_ = .016; run_ = [(D - .23 - r_, -.03)]
for k in range(1, KT + 1): run_ += [(D * k - .23 - r_, H * k - .045 - r_), (D * k - .26 - r_, H * k - .045 - r_), (D * k - .26 - r_, H * k + r_), (D * (k + 1) - .23 - r_, H * k + r_)]
run_[-1] = (YB - .5, TOP + r_); run_ += [(YB - .5, TOP - .03), (D * KT, TOP - .06)] + [(D * k + .10, H * k - .06) for k in range(KT - 1, 0, -1)] + [(D - .10, -.03)]
rn = xprism("runner", run_, -.44, .44, GRUN, "noline", .055, GEDG, (tn("st_runr", "#157886"), tn("st_edgr", "#dc9f24")))
[hrod(f"srod{k}", V((-.50, D * k - .26 - r_ - .012, H * (k - 1) + .035)), V((.50, D * k - .26 - r_ - .012, H * (k - 1) + .035)), .014, GLD, .006) for k in range(1, KT + 1)]
RS = r_                                                                     # everything on the stairs stands on the carpet
wb("bwall", 9, .15, 7, (0, YB + .08, 3), WALL, 1.5); wb("lwall", .15, 9.8, 7, (XL - .08, -.8, 3), WALL, 1.5); wb("rwall", .15, 9.8, 7, (2.5, -.8, 3), WALL, 1.5); wb("ceil", 9, 10, .1, (0, -1, 4.25), CRM)
wb("bwain", 9, .06, .75, (0, YB - .01, TOP + .375), WAIN); wb("bwr", 9, .11, .07, (0, YB - .03, TOP + .78), CRM); wb("bsk", 9, .10, .16, (0, YB - .035, TOP + .06), CRM)
wb("rwain", .06, 9.5, .85, (2.42, -.9, .40), WAIN); wb("rwr", .11, 9.5, .07, (2.40, -.9, .86), CRM); wb("lfl", .06, 3.0, .85, (XL + .02, -1.35, .40), WAIN); wb("lfr", .11, 3.0, .07, (XL + .03, -1.35, .86), CRM)
sl_ = xprism("lstr", [(.10, -.1), (D * KT + .1, TOP - .02), (D * KT + .1, TOP + .74), (.10, .70)], XL - .02, XL + .05, WAIN); sr_ = xprism("lstr2", [(.08, .69), (D * KT + .12, TOP + .735), (D * KT + .12, TOP + .81), (.08, .765)], XL - .03, XL + .08, CRM)
# window over the landing with sky, hill and a little sun; curtains
def view(d, S_):
    grad(d, S_, "#3f9bef", "#8fd0fb", "#e6f6ff"); w, h = S_
    for x, y, r in ((.22, .30, .10), (.33, .27, .13), (.45, .31, .09), (.72, .46, .08), (.81, .44, .11)): d.ellipse((w * (x - r), h * y - w * r * .7, w * (x + r), h * y + w * r * .5), fill="#ffffff")
    d.ellipse((-w * .3, h * .70, w * .75, h * 1.5), fill="#5fbf5a"); d.ellipse((w * .35, h * .76, w * 1.4, h * 1.5), fill="#3fa050")
WX, WZ = -.05, TOP + 1.62; picture("win", tex("sl_st_view", (700, 760), view), 1.16, 1.26, (WX, YB - .015, WZ), c="noline", d=.03)
lattice("winf", ((WX - .66, WX - .56), (WX - .03, WX + .03), (WX + .56, WX + .66)), ((WZ - .71, WZ - .61), (WZ - .03, WZ + .03), (WZ + .61, WZ + .71)), YB - .14, YB + .02, CRM); wb("sill", 1.52, .22, .07, (WX, YB - .09, WZ - .73), CRM)
CUR = tn("st_cur", "#e2466a"); hrod("crod", V((WX - 1.02, YB - .30, WZ + .84)), V((WX + 1.02, YB - .30, WZ + .84)), .022, GLD, .007)
for s in (-1, 1):
    o = drape(f"cur{s}", WX + s * 1.02, WX + s * .60, YB - .28, WZ - .95, WZ + .85, 3, .045, mt("st_curt", "#e2466a"), False); T.coll("world").objects.unlink(o); T.link(o, "noline"); q = T.mesh_obj(f"curo{s}", bmesh.new(), None, "noline"); bpy.data.objects.remove(q); bmesh_ = bmesh.new(); bmesh_.from_mesh(o.data); bmesh.ops.solidify(bmesh_, geom=bmesh_.faces[:], thickness=.02); bmesh.ops.recalc_face_normals(bmesh_, faces=bmesh_.faces[:]); bmesh_.to_mesh(o.data); bmesh_.free(); _hull(o, .010, taper=0)
def pic(k):
    def fn(d, S_):
        w, h = S_; I = "#2a2240"
        if k == 0: grad(d, S_, "#ffd86a", "#ff9a5a"); d.polygon([(0, h), (w * .35, h * .35), (w * .6, h * .75), (w * .78, h * .5), (w, h * .85), (w, h)], fill="#7a4fd0", outline=I); d.ellipse((w * .62, h * .12, w * .84, h * .12 + w * .22), fill="#fff6d0")
        elif k == 1: d.rectangle((0, 0, w, h), fill="#bfe8f0"); d.ellipse((w * .2, h * .35, w * .8, h * .85), fill="#ff8a4a", outline=I, width=8); d.polygon([(w * .28, h * .45), (w * .25, h * .15), (w * .45, h * .37)], fill="#ff8a4a", outline=I); d.polygon([(w * .72, h * .45), (w * .75, h * .15), (w * .55, h * .37)], fill="#ff8a4a", outline=I); [d.ellipse((w * x - 12, h * .52, w * x + 12, h * .60), fill=I) for x in (.38, .62)]; d.arc((w * .40, h * .58, w * .60, h * .72), 20, 160, fill=I, width=8)
        else: d.rectangle((0, 0, w, h), fill="#2f5fb8"); d.polygon([(w * .15, h * .68), (w * .85, h * .68), (w * .72, h * .84), (w * .28, h * .84)], fill="#e2453a", outline=I); d.polygon([(w * .5, h * .12), (w * .5, h * .62), (w * .82, h * .62)], fill="#fff6e0", outline=I); d.polygon([(w * .46, h * .22), (w * .46, h * .62), (w * .22, h * .62)], fill="#ffd23f", outline=I)
    return fn
framed("pa", tex("sl_st_p0", (420, 500), pic(0)), .42, .50, (1.42, YB, TOP + 1.75), "#ffc23a"); framed("pb", tex("sl_st_p1", (420, 420), pic(1)), .34, .34, (1.45, YB, TOP + 1.14), "#2fa39a")
for i, (y, z, k) in enumerate(((.55, 1.62, 2), (1.55, 2.12, 0), (2.55, 2.60, 1))): framed(f"pl{i}", tex(f"sl_st_p{k}", (420, 500 if k != 1 else 420), pic(k)), .46, .54, (XL, y, z), ("#ffc23a", "#2fa39a", "#e2466a")[i], yaw=90)
# banister on the open side
IVO = mt("st_ivo", "#fff2da", shade=(.78, .72, .86)); RAILM = mt("st_rail", "#a8482f", gloss=.35); XB = XR - .09
def newel(n, x, y, z, h=.92): e = _em(n); e.location = (x, y, z); hb(n + "a", .13, .13, h, (0, 0, h / 2 - .02), RAILM, .012, .009, e); hb(n + "b", .17, .17, .06, (0, 0, h), RAILM, .012, .008, e); q = T.ell(n + "c", (.075,) * 3, (0, 0, h + .09), GLD, c="noline", seg=24, rings=16); q.parent = e; _hull(q, .008, taper=0)
newel("nw0", XB, -.05, 0, 1.0); newel("nw1", XB, D * KT - .10, TOP, .92)
tubeobj("rail", [V((XB, -.05, .90)), V((XB, D * KT - .10, TOP + .82))], .040, RAILM, .009)
for k in range(1, KT): lth(f"bal{k}", [(0, -.03), (.030, -.03), (.030, .08), (.018, .12), (.036, .24), (.018, .42), (.018, .64), (.030, .68), (.030, .80), (0, .80)], IVO, (XB, D * k - .02, H * k), .007, seg=20)
tubeobj("rail2", [V((XB, D * KT - .10, TOP + .82)), V((XB, YB + .05, TOP + .82))], .040, RAILM, .009); [lth(f"bat{k}", [(0, -.03), (.030, -.03), (.030, .08), (.018, .12), (.036, .24), (.018, .42), (.018, .64), (.030, .68), (.030, .78), (0, .78)], IVO, (XB, D * KT + .22 + .28 * k, TOP), .007, seg=20) for k in range(3)]
# hall: chest with a lamp and a plant right of the stairs, coat rack, rug
hb("ch", .80, .44, .66, (1.72, 1.35, .35), mt("st_ch", "#7a4fc0"), .02, .010); hb("cht", .88, .52, .05, (1.72, 1.35, .70), mt("st_cht", "#ffc23a"), .012, .008)
for i in range(2): hb(f"chd{i}", .66, .04, .24, (1.72, 1.12, .20 + .29 * i), mt("st_chd", "#9a72dc"), .012, .006); [T.ell(f"chk{i}{s}", (.024,) * 3, (1.72 + s * .18, 1.085, .20 + .29 * i), GLD, c="noline", seg=14, rings=10) for s in (-1, 1)]
pot("pl", (1.52, 1.32, .725), 1.05, "#ff7a4a"); 
lth("lmp", [(0, 0), (.09, 0), (.09, .02), (.02, .05), (.05, .14), (.02, .24), (.015, .32), (0, .32)], GLD, (1.96, 1.36, .725), .007); lth("lmps", [(.09, .30), (.16, .10), (.145, .10), (.08, .29)], mt("st_lms", "#fff0b0", shade=(.92, .78, .66)), (1.96, 1.36, .90), .008)
rg = lathe("rug", [(0, .014), (1.0, .014), (1.0, -.02), (0, -.02)], tn("st_rug", "#e2466a"), "noline", 64); rg.scale = (1.30, .82, 1); rg.location = (.05, -1.02, 0); _hull(rg, .010, taper=0)
for i, (r, c) in enumerate(((.90, "#ffc83a"), (.80, "#e2466a"), (.45, "#ffc83a"), (.38, "#8a2f6a"))): o = lathe(f"rug{i}", [(0, .001), (r, .001), (r, -.01), (0, -.01)], tn("rg" + c[1:], c), "noline", 64); o.scale = (1.30, .82, 1); o.location = (.05, -1.02, .017 + .003 * i)
finish_uv()
# ---------------- cast
K = kid(); DG = Dog(); SP = Spring(R=.19, ra=.0145, rr=.024, ol=.007); ST = stars(8)
G = [V((0, D * k, H * k + RS)) for k in range(KT, -1, -1)]; G[-1].z = 0.; GT = G[0]
KX, KY, DX, DY = .39, D * KT + .22, -.47, D * KT + .24; PULL0, LET, HOME = -99, -66, -56                                       # 997 "eighty feet", 1030 "exactly one", 1040
PATH = [(-111, (.30, -4.55, 1.42), (.06, 0, 1.12), 47), (-84, (.12, -4.75, 1.30), (.05, 0, 1.12), 47), (-60, (.16, -4.70, 1.45), (.12, .3, 1.14), 47), (-38, (.20, -3.15, 1.85), (.12, 1.5, 1.22), 47), (-18, (.04, -.55, 2.30), (.02, 2.5, 1.72), 47), (0, (.02, .12, 2.16), (.0, 2.62, 1.70), 47), (22, (.05, -.85, 1.86), (.0, 2.1, 1.34), 48), (46, (.10, -2.20, 1.22), (.0, 1.35, 1.10), 48), (64, (.06, -2.80, .94), (.0, .9, 1.05), 48), (80, (.0, -2.66, .86), (.0, .9, 1.02), 48)]
def anim(f):
    g = f - TOT if f > 600 else f; [show(o, 0) for o in ST]; w = math.sin(g * .33)
    if g > -12:                                                      # ---- it walks down
        j, u = SP.walk(g, G, T0, PER); c = SP.at(5.5); FL = T0 + PER * 5 + PER * .5; joy = ss((g - FL + 2) / 5); aw = ss((g + 8) / 7); hop = .10 * abs(math.sin((g - FL) * .30)) * (FL < g < FL + 21); K.at(KX, KY, -14, TOP + hop); a, b = look_at(K, c)
        poke = V((.17, D * KT + .05, GT.z + SP.h + .035)); r0 = poke.lerp(V((.16, D * KT - .12, GT.z + SP.h - .02)), ss((g + 12) / 3)); lo = [wpt(K, (.15, -.20, .60 + .012 * w)), wpt(K, (-.15, -.20, .60 - .012 * w))]; hi = [wpt(K, (.30, -.08, 1.34 + .05 * math.sin(g * .9))), wpt(K, (-.30, -.08, 1.34 + .05 * math.sin(g * .9 + 1)))]
        K.pose(g, "smile" if g < -5 else "gr_awe" if g < 14 else "pt_ooh" if g < 21 else "gr_awe" if g < FL - 1 else "dl_joy", armL=lo[0].lerp(hi[0], joy), armR=r0.lerp(lo[1], aw).lerp(hi[1], joy), head_yaw=clamp(a, -.6, .6), head_nod=clamp(b, -.35, .34), lean=lerp(.05, .16 * (1 - joy), aw), nb=g > 14, squash=1 + .05 * bump(g, 23, 5))
        DG.pose(g, DX, DY, TOP, 10, hy=clamp(math.atan2(c.x - DX, DY - c.y), -.9, .9) * .5, nod=lerp(.20, .42, ss(g / 40)), tilt=.10 * math.sin(g * .13) * ss((g + 12) / 9), look=(.5, -.7), tongue=g > 8, hop=.05 * abs(math.sin((g - FL) * .30)) * (FL < g < FL + 21))
        burst(ST, g, FL, (0, .02, .12), .26, .50, .07, 16)
    else:                                                            # ---- he drags the end over his shoulder through the hall, it slips, shoots back up, he runs after it
        A_ = GT + V((0, 0, SP.ra + SP.p0 * 2.2)); gone = 1.62 * (ss((g + 113) / 50) * .55 + .45 * clamp((g + 113) / 47)); y0 = -.25; kx = .30
        kyp = lambda t: y0 - 1.62 * (ss((t + 113) / 50) * .55 + .45 * clamp((t + 113) / 47)); yL = kyp(LET); ky = kyp(min(g, LET)); end = lambda y, t: V((kx - .33, y + .10, .86 + .012 * math.sin(t * 1.3)))
        DG.pose(g, DX, DY, TOP, 10, hy=.45 if g < LET else .35 - .10 * ss((g + 40) / 20), nod=.30 if g < LET else .16 + .2 * bump(g, HOME, 8), tilt=.10 * math.sin(g * .13), look=(.5, -.7), tongue=HOME + 2 < g < -13, paw=(GT + V((-.14, .10, SP.p0 * 2.6 + .03))).lerp(V((DX + .08, DY - .21, TOP)), ss((g - LET) / 4)) if g < LET + 5 else None, hop=.10 * bump(g, HOME + 2, 5))
        if g < LET:
            e = end(ky, g); d = (e - A_).normalized(); pulled(A_, e, d, 2.2, .10, .03 * math.sin(math.pi * clamp((g + 111) / 45)), g * .6); d_ = (y0 - ky) / .86; K.at(kx, ky, 4); h = ringpt(SP, V((kx - .13, ky - .10, .74))); h2 = ringpt(SP, V((kx - .13, ky - .10, .92)))
            K_walk(g, kx, ky, 4, d_, 1., expr="grin" if g < -92 else "ck_strain", lean=.20 + .03 * math.sin(g * .5), armR=h, armL=V((kx - .02, ky - .19, .66 + .02 * w)), head_nod=.0, head_tilt=.08 * math.sin(g * .26)); reach(g, K, "R", h)
        else:
            n = g - LET; u = clamp(n / (HOME - LET))
            if u < 1: v = u ** 1.6; e = end(yL, LET).lerp(GT + V((0, 0, .55)), v) + V((0, 0, .50 * math.sin(math.pi * v))); pulled(A_, e, (e - A_).normalized(), 2.2, .10 * (1 - v), .06 * (1 - v), g * 1.4)
            else: m = g - HOME; SP.stack(GT, 1 + .34 * math.exp(-m / 7) * math.cos(m * .85), yaw=-90, top=V((.06 * math.exp(-m / 9) * math.sin(m * .8), 0, 0))); burst(ST, g, HOME, GT + V((0, -.1, .2)), .30, .52, .07, 15)
            # stumble -66..-55, spin round, run -53..-41, stairs -41..-19, turn -19..-12
            st = min(.30, .30 * eo(clamp(n / 9), 2)); yS = yL - st; r = clamp((g + 54) / 13); r = r * r * (1.5 - .5 * r); yB = lerp(yS, -.04, r); q = clamp((g + 41) / 19.) * 6
            if g < -41:
                yw = 4 + 176 * ss((g + 60) / 8); mv = ss(n / 2) * (1 - ss((n - 8) / 3)) + ss((g + 54) / 3); fl = 1 - ss((n - 7) / 5)
                K_walk(g, lerp(kx, KX - .03, r), yB, yw, (yS - yB if g < -54 else yB - yS) / .86 if g >= -54 else (yL - yB + 0) / .86, clamp(mv), expr="pt_scream" if n < 8 else "pt_ooh" if g < -54 else "dl_joy", lean=.30 * bump(n, 4, 6) + .14 * ss((g + 54) / 3), armL=wptf(K, (.34, -.18 - .1 * math.sin(n * .9), .95 + .1 * math.cos(n * .9)), (.20, -.10 * math.sin(g * .75), .62), fl), armR=wptf(K, (-.34, -.18 + .1 * math.sin(n * .9), .95 + .1 * math.sin(n * .9)), (-.20, .10 * math.sin(g * .75), .62), fl), head_nod=-.12 * ss((g + 58) / 5))
            elif g < -22: climb(K, g, KX - .03, -.04, q, 180, D, H, expr="dl_joy", lean=.20, armL=(.21, -.12 * math.sin(q * math.pi), .64), armR=(-.21, .12 * math.sin(q * math.pi), .64), head_nod=-.10)
            else:
                v = ss((g + 22) / 7); yE = -.04 + D * 6; K.at(lerp(KX - .03, KX, v), lerp(yE, KY, v), 180 - 194 * v, TOP + .05 * math.sin(math.pi * v)); a, b = look_at(K, SP.at(5)); poke = V((.17, D * KT + .05, GT.z + SP.h + .035)); z = ss((g + 15) / 3)
                K.pose(g, "dl_joy" if g < -13 else "smile", lean=.10 * (1 - v) + .05 * v, armR=V(wpt(K, (-.20, -.05, .62))).lerp(poke, z), armL=wpt(K, (.18, -.08, .60)), head_yaw=clamp(a, -.6, .6) * v, head_nod=clamp(b, -.3, .3) * v); reach(g, K, "R", poke) if g > -13 else None
    glide(g, PATH, .3, 9, (.1, 1.5, 1.0))
def K_walk(g, x, y, yaw, d, m, **k): K.at(x, y, yaw); walk(K, g, x, y, yaw, d, m, st=.27, **k)
def wptf(a, p, q, m): return tuple(V(q).lerp(V(p), m))
def pulled(A_, e, d, b, sag, wob, ph):
    """the first b coils lie on the landing under the paw, the rest is pulled out to e"""
    z0 = SP.ra + .002; up = np.array((0, 0, 1.)); K_ = SP.k; P_ = np.zeros((SP.n, 3)); i0 = K_ <= b; P_[i0] = np.array(GT) + up * (z0 + SP.p0 * K_[i0])[:, None]; A = np.array(GT) + up * (z0 + SP.p0 * b); E_ = np.array(e); u = np.clip((K_[~i0] - b) / (SP.N - b), 0, 1); L = float(np.linalg.norm(E_ - A)); h = min(.42, L * .3); dn = np.array(V(d)); Q = [A, A + up * h, E_ - dn * L * .45, E_]; t = u[:, None]; t = t * .55 + .45 * t * t * (3 - 2 * t)
    bz = (1 - t) ** 3 * Q[0] + 3 * t * (1 - t) ** 2 * Q[1] + 3 * t * t * (1 - t) * Q[2] + t ** 3 * Q[3]; s_ = np.sin(math.pi * u)[:, None]; bz += up * (-sag * s_ + wob * s_ * np.sin(u * 11 - ph)[:, None]); P_[~i0] = bz; Tn = np.gradient(P_, axis=0); Tn[i0] = up; SP.curve(P_, Tn, np.array([(1., 0, 0)]))
if __name__ == "__main__": run2(anim, soft=set(SP.o))
