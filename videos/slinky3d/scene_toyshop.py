# The toy shop. 669-762 "But on a store shelf, it just looked like... a spring."
import os; os.environ["BLIGHT"] = "shop"
from kit import *; from kit import _em, _hull, _cyl, _ink_hull_mat
CRM = tn("ty_crm", "#fff0d2", (.80, .72, .84)); YB = 3.1
def dots(d, S_):
    w, h = S_; d.rectangle((0, 0, w, h), fill="#28b0b8")
    for i in range(5):
        for j in range(4): x = w * ((i + .5 * (j % 2) + .25) / 5); y = h * (j + .5) / 4; [d.ellipse((x + u - 17, y - 17, x + u + 17, y + 17), fill="#49c6c8") for u in (0, -w)]
WA = ttex("ty_wa", tex("sl_ty_wa", (640, 512), dots)); FL = ttex("ty_fl", P.tiles("sl_ty_fl", "#ffd98a", "#ef8a5a", n=6)); PNK = mt("ty_pnk", "#ff6f91"); PNK2 = mt("ty_pnk2", "#ffa0b4"); YEL = mt("ty_yel", "#ffc83a"); WD = mt("ty_wd", "#c8643c")
wb("floor", 9, 9, .1, (0, -.4, -.05), FL, 1.9); wb("back", 9, .14, 3.6, (0, YB + .07, 1.75), WA, 1.4); wb("lw", .14, 9, 3.6, (-3.0, -.4, 1.75), WA, 1.4); wb("rw", .14, 9, 3.6, (3.0, -.4, 1.75), WA, 1.4); wb("ceil", 9, 9, .1, (0, -.4, 3.4), CRM); wb("sk", 9, .06, .2, (0, YB - .02, .1), CRM)
# wall of toys behind
hb("bs", 4.5, .10, 2.5, (.1, YB - .06, 1.28), mt("ty_bs", "#7a4fc0"), .02, .011); [hb(f"bss{i}", .09, .46, 2.52, (x, YB - .26, 1.28), YEL, .012, .010) for i, x in enumerate((-2.15, -.72, .72, 2.25))]; ZS = (.42, 1.02, 1.62, 2.22); [hb(f"bsh{i}", 4.48, .44, .06, (.05, YB - .26, z), YEL, .010, .010) for i, z in enumerate(ZS)]
KI = ("teddy", "ball", "robot", "drum", "rocket", "blocks", "rings", "duck", "train", "gift"); CS = (("#c8783c", "#ffc23a", "#2f9fd8"), ("#e2332f", "#ffc23a", "#3f6fe0"), ("#3fb060", "#ff8a2a", "#e2466a"), ("#ff5f8a", "#fff0c8", "#8e5bd0"), ("#2f7fe0", "#ffd23f", "#e2332f")); R0 = random.Random(7); n = 0
for r, z in enumerate(ZS):
    for b, (x0, x1) in enumerate(((-2.10, -.77), (-.67, .67), (.77, 2.20))):
        for j in range(3): kd = KI[(n * 7 + r * 3 + b) % 10]; toy(f"bt{n}", kd, (lerp(x0, x1, (j + .5) / 3), YB - .28, z + .035), 1.18, R0.uniform(-14, 14), CS[(n * 3 + r) % 5]); n += 1
# shop table in front
hb("tb", 3.6, .62, .08, (.05, .30, .58), YEL, .015, .011); hb("tbf", 3.4, .06, .46, (.05, .06, .30), PNK, .012, .010); hb("tbb", 3.4, .50, .50, (.05, .32, .29), PNK, .012, .010); [hb(f"tbp{i}", .30, .03, .30, (-1.42 + .42 * i, .022, .30), PNK2, .012, .007) for i in range(8)]
Z0 = .62; TOYS = [toy("a0", "train", (-1.02, .28, Z0), 1.15, 14, CS[1]), toy("a1", "robot", (-.56, .30, Z0), 1.02, 8, CS[2]), toy("a3", "ball", (.86, .32, Z0), .92, 20, CS[1]), toy("a4", "rings", (1.20, .30, Z0), 1.0, 0, CS[1]), toy("a5", "duck", (-1.48, .30, Z0), 1.2, -20), toy("a6", "rocket", (1.52, .30, Z0), 1.0, 10, CS[4])]; TED = toy("ted", "teddy", (.46, .30, Z0), 1.05, -8, CS[0])
TAG = _em("tag"); TAG.location = (.0, .075, Z0); hb("tgb", .16, .012, .11, (0, 0, .062), mt("ty_tag", "#fff6de"), .003, .006, TAG); [hb(f"tgl{i}", (.10, .06)[i], .006, .014, (0, -.008, .080 - .034 * i), mt("ty_tgl", "#c8405a"), 0.0005, 0, TAG) for i in range(2)]; TAG.rotation_euler = (-.12, 0, .05)
pendant("l0", (-1.0, 1.3, 2.75), .6, "#e2332f", 1.1); pendant("l1", (.95, 1.3, 2.75), .6, "#e2332f", 1.1)
bn = [bpy.data.objects.get("x")]
for i in range(11): x = -2.5 + i * .5; z = 2.98 - .22 * math.sin(math.pi * ((i % 5.5) / 5.5)) ; q = prism(f"bn{i}", [(-.14, 0), (.14, 0), (0, -.26)], 0, .02, mt("ty_bn" + str(i % 4), ("#e2332f", "#ffc23a", "#ffffff", "#3f7fd8")[i % 4]), None, .007); q.location = (x, 2.45, z)
tubeobj("bnl", [V((-2.75 + .25 * i, 2.47, 2.98 - .22 * math.sin(math.pi * ((max(0, (i - 1) / 2) % 5.5) / 5.5)) + .012)) for i in range(23)], .012, mt("ty_bnl", "#fff0c8"), .005)
finish_uv()
SP = Spring(R=.165, ra=.0135, rr=.022, ol=.0068); A0, A1, A2, A3 = shopper(0), shopper(2), shopper(3), shopper(5); KD = kid()
PATH = [(669, (.55, -2.75, 1.40), (.14, .8, 1.00), 47), (700, (.26, -2.40, 1.28), (.12, .8, .97), 47), (730, (.10, -2.10, 1.18), (.10, .8, .93), 47), (763, (-.06, -1.72, 1.02), (.03, .8, .87), 47)]
def anim(f):
    w = math.sin(f * .33); c = V((0, .30, .80)); g = f - 669
    # the sad spring: hangs its upper end lower and lower, sighs, slumps on its word
    sg = .55 * ss((f - 672) / 30) + .45 * ss((f - 736) / 8); br = .035 * math.sin(f * .16); dr = bump(f, 746, 6); SP.stack((0, .30, Z0), .98 + br - .14 * ss((f - 741) / 4) + .10 * bump(f, 736, 6), yaw=-90, top=V((-.10 * sg - .02 * math.sin(f * .16), -.07 * sg, 0)))
    x, y, yw, d, m = go(A0, f, 660, 712, -1.1, 1.75, 1.12, 40); walk(A0, f, x, y, yw, d, m, st=.30, expr="happy" if f < 688 else "smile", head_yaw=-.62, armR=wpt(A0, (-.17, -.10 * math.sin(d * 5), .55)))
    if f < 737:
        x, y, yw, d, m = go(A1, f, 676, 707, -1.75, .16, 1.02, 0); s = ss((f - 706) / 6); walk(A1, f, x, y, yw, d, m, st=.30, expr="smile" if f < 702 else "pt_ooh" if f < 712 else "confused" if f < 722 else "skeptical", armL=wpt(A1, (.17, -.05, .55)).lerp(V((.05, .62, .98 + .02 * w)), s * (1 - ss((f - 714) / 6))), armR=wpt(A1, (-.17, -.05, .55)).lerp(wpt(A1, (-.24, -.14, .92 + .03 * math.sin(f * .9))), ss((f - 713) / 5)), head_nod=.10 * s, head_tilt=.16 * math.sin((f - 709) * .13) * s, lean=.07 * s, nb=f > 700); hd = None
    else:
        tk = ss((f - 737) / 5); x1 = lerp(.16, .36, ss((f - 737) / 7)); u = clamp((f - 746) / 22); x = x1 + 1.5 * u; yw = 26 * tk + 48 * ss((f - 745) / 4); m = max(ss((f - 746) / 3), bump(f, 740, 4)); hold = ss((f - 743) / 4); A1.at(x, 1.02, yw); g0 = V((.46, .44, Z0 + .20)); ho = wpt(A1, (.02, -.30, .66)); walk(A1, f, x, 1.02, yw, x, m, st=.30, expr="pt_ooh" if f < 743 else "dl_joy", armL=(wpt(A1, (.17, -.05, .55)).lerp(g0 + V((.09, 0, 0)), tk)).lerp(ho + V((.09, 0, 0)), hold), armR=(wpt(A1, (-.24, -.14, .92)).lerp(g0 + V((-.09, 0, 0)), tk)).lerp(ho + V((-.09, 0, 0)), hold), head_nod=.18 * (1 - hold), head_yaw=-.6 * hold, lean=.10 * (1 - hold), nb=True); hd = hold
    if hd: h = (A1.ch.hand_world("L") + A1.ch.hand_world("R")) / 2; TED.location = V((.46, .30, Z0)).lerp(h + V((0, -.02, -.17)), hd)
    x, y, yw, d, m = go(A2, f, 684, 742, 2.3, -1.9, 1.75, -40); walk(A2, f, x, y, yw, d, m, st=.30, expr="grin" if f < 712 else "smile", head_yaw=.62)
    x, y, yw, d, m = go(KD, f, 690, 746, 2.6, -1.7, 1.55, -40); walk(KD, f, x, y, yw, d / .86, m, st=.26, expr="dl_joy", head_yaw=.6, armL=(.22, -.25, .80 + .05 * w))
    x, y, yw, d, m = go(A3, f, 727, 790, -1.9, 2.2, 1.55, 40); walk(A3, f, x, y, yw, d, m, st=.30, expr="happy" if f < 744 else "smile", head_yaw=-.6)
    glide(f, PATH, -.4, 7, (0, .4, .8))
if __name__ == "__main__": run2(anim, soft=set(SP.o))
