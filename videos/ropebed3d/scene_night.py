# The rope hall at night. 0-123 "For two pennies, you can sleep on this rope. Not under it. ON it!" (ends in the snowy window, scene_street begins in the snow)
# 537-930 "So you sit down in a long row of strangers, and somebody pulls a rope tight ... Good night!" (ends behind shut eyelids, scene_morning opens them)
import os; os.environ["BLIGHT"] = "ropenight"
from rbkit import *; from rbkit import _em, _hull, _cyl
H = Hall(True); L = [lodger(i) for i in range(8)]; HE = L[1]; RP = Cable("rope", 240); TL = Cable("tail", 90); WA = warden(); Z1 = ZZ("za"); Z2 = ZZ("zb"); LD = Lids()
PG = [peg(f"pg{i}") for i in range(4)]; SK = [sock("so0", "#ff5f7e", "#fff0c8"), sock("so1", "#3fb8c8", "#ffd23f")]; SK[0].scale = (-.78, .78, .78); SK[1].scale = (.78,) * 3; WAT = mk("rb_wat", "#8fdcff", shade=(.62, .74, .98), gloss=.6)
DR = [T.mesh_obj(f"dr{i}", T.bm_sphere(1, 14, 10), WAT, "noline") for i in range(4)]; [_hull(o, .16, taper=0) for o in DR]
for o in DR:
    for me in (o.data, o.children[0].data):
        for v in me.vertices: v.co.z += .9 * max(0, v.co.z) ** 2; k = 1 - .45 * max(0, v.co.z / 1.9); v.co.x *= k; v.co.y *= k
DS = Tube("dstr", 24, .010, WAT, .005); SPL = _em("spl"); A(SPL, T.ell("sp0", (.038, .034, .017), O_, WAT, c="noline", seg=20, rings=10), .006)
finish_uv()
SIT0, SIT1, HAUL, TIGHT, ARMS, OVER, LEAN, LAUN, SNOR, DROO, ONYOU = 540, 552, 612, 643, 689, 704, 724, 784, 828, 877, 892
def dropat(o, p, k): o.location = p; o.scale = (k + 1e-5,) * 3
AWAKE = {0: "bored", 2: "skeptical", 3: "smug", 4: "worried", 5: "bs_huh", 6: "cc_narrow", 7: "rm_puzzle"}; ASLEEP = {0: "smile", 2: "tm_yawn", 3: "bored", 4: "smile", 5: "tm_yawn", 6: "neutral", 7: "smile"}
def sleeper(i, f, rp, t0=-99, amp=1.):
    """hangs over the rope, breathing, the head rolls a little"""
    p = i * 1.9; br = math.sin(f * .105 + p); return dict(head=(-.16 + .10 * math.sin(f * .021 + p), .13 * math.sin(p * 1.7) + .05 * math.sin(f * .037 + p), .17 + .045 * br), bob=.006 * br)
def closed(a, ex): a.ch.set_face(ex, 1, 0)
KA = [(0, (-2.90, -1.74, 1.26), (-1.00, .02, .82), 53), (30, (-2.84, -1.72, 1.22), (-1.02, .02, .80), 51), (61, (-2.72, -1.72, 1.10), (-1.12, -.02, .76), 47), (76, (-2.50, -1.92, .74), (-1.12, -.06, .56), 48), (88, (-2.20, -2.05, .46), (-1.18, -.06, .44), 46), (95, (-2.02, -1.98, .58), (-1.30, -.04, .58), 45), (105, (-1.66, -1.94, 1.14), (-1.36, -.08, .84), 44), (111, (-1.20, -1.90, 1.36), (-.2, .0, 1.12), 46), (118, (1.15, -.92, 1.80), (3.4, .46, 1.74), 38), (123, (2.45, .28, 1.79), (3.9, .53, 1.80), 32)]
KB_ = [(537, (-1.22, -2.45, 1.16), (HX, .0, .90), 48), (556, (-1.44, -2.55, 1.10), (HX, .0, .78), 48), (574, (-2.55, -2.35, 1.35), (-.75, .0, .76), 52), (592, (-3.10, -2.05, 1.44), (-.45, .05, .76), 54), (612, (-2.66, -2.95, 1.16), (-2.66, -.10, .78), 57), (640, (-2.46, -2.90, 1.06), (-2.66, -.12, .76), 55), (655, (-1.62, -2.30, 1.02), (-1.55, -.10, .74), 46), (676, (-1.34, -1.86, 1.02), (HX, -.12, .76), 44), (700, (-1.30, -2.10, 1.06), (HX, -.05, .82), 46), (716, (-1.62, -2.35, 1.18), (-1.25, .0, .80), 48), (736, (-2.85, -2.10, 1.40), (-.72, .0, .74), 53), (756, (-1.95, -2.75, 1.14), (-1.20, .0, .74), 48), (782, (-1.42, -2.60, .98), (HX, -.05, .74), 46), (800, (-1.30, -2.52, .98), (HX + .04, -.05, .76), 46), (826, (-.92, -2.25, 1.02), (-1.06, -.05, .84), 48), (846, (-1.24, -2.15, 1.0), (-1.30, -.08, .78), 46), (872, (-1.72, -1.98, .92), (-1.66, -.15, .70), 46), (896, (-1.62, -1.92, .92), (-1.60, -.15, .70), 45), (914, (-1.42, -1.80, 1.02), (HX, -.12, .86), 41), (931, (-1.40, -1.50, 1.0), (HX, -.12, .90), 36)]
KICKS += [(61, .45), (105, .7), (TIGHT, .7), (LAUN, .7), (ONYOU, .5)]
def scene_a(f):
    sw = .022 * math.sin(f * .115); rp = ropeline(f, 1., sw, .010 * math.exp(-max(0, f - 59) / 7) * (f >= 59) + .012 * math.exp(-max(0, f - 103) / 6) * (f >= 103))
    for i, a in enumerate(L):
        kw = sleeper(i, f, rp)
        if i != 1:
            hop = .03 * bump(f, 106 + abs(i - 1), 4); sit(a, f, XS[i], ASLEEP[i], 1., rp, nb=True, **{**kw, "bob": kw["bob"] + hop}); closed(a, ASLEEP[i])
        else:
            tr = e2(f, 66, 80); ex = pick(f, "cr_peek", (59, "pt_fear"), (82, "ip_pout"), (103, "dl_joy"), (109, "cc_teeth")); sh = .22 * math.sin((f - 81) * .75) * ss(1 - abs(f - 91) / 11.)
            hd = (lerp(-.72, -.30, tr) + sh, .10 * math.sin(f * .05), lerp(.02, .0, tr) - .05 * bump(f, 104, 9)); sit(a, f, XS[1], ex, 1., rp, head=hd, nb=True, bob=.030 * bump(f, 105, 5))
    Z1.at(f, L[2].ch.head.matrix_world.translation + V((.12, -.12, .20)), 60); Z2.at(f + 20, L[5].ch.head.matrix_world.translation + V((.10, -.10, .20)), 60); [show(z, 0) for z in Z1.o if f > 108]
    RP.set([rp(x) for x in np.linspace(PA + .0, PB - .0, 130)]); TL.set(tail(0, f)); WA.hide(); camk(f, KA, 9, HE.ch.head.matrix_world.translation if f < 110 else V((3.4, .5, 1.7)))
def tail(k, f, hand=None, h2=None):
    """rope end behind the ring: tied and hanging down the post"""
    r = V((PA, RY_ + .045, RZ_))
    if hand is None: return smooth_line([r + V((.012, 0, 0)), r + V((-.045, -.010, .004)), r + V((-.085, -.020, -.06)), r + V((-.090, -.02 + .004 * math.sin(f * .1), -.22)), r + V((-.085, -.02 + .006 * math.sin(f * .1), -.38))], 80)
    m = (r + hand) / 2; return smooth_line([r + V((.012, 0, 0)), r.lerp(hand, .5) + V((0, 0, -.004)), hand, h2, h2 + V((-.10, -.02, -.10)), h2 + V((-.13, -.05, -.32)), V((h2.x - .16, h2.y - .10, .05)), V((h2.x - .02, h2.y - .20, .032)), V((h2.x + .16, h2.y - .14, .032))], 120)
def scene_b(f):
    snore = e2(f, 800, 822) * (1 - .55 * e2(f, 848, 870)); phs = (f - SNOR) * TAU / 40; sw = .016 * math.sin(f * .115) * e2(f, 730, 760) + .055 * math.sin(phs) * snore + .030 * math.sin((f - 745) * .20) * e2(f, 743, 752) * (1 - e2(f, 790, 806))
    pull = lerp(.0, 1., e2(f, HAUL + 4, TIGHT)); st = lin(f, HAUL + 4, TIGHT); pull = clamp(st + .05 * math.sin(st * TAU * 3) * (1 - st)); Y = key(f, (HAUL + 4, -.485), (TIGHT, -.300), (695, -.300), (703, RY_)); zz = key(f, (HAUL + 4, .035), (TIGHT, RZ_)) if f < HAUL + 4 else lerp(.035, RZ_, pull)
    vb = .014 * math.exp(-max(0, f - TIGHT) / 9) * (f >= TIGHT); rp = ropeline(f, 1., sw, vb, Y, zz)
    for i, a in enumerate(L):
        d = abs(i - 1); u = e2(f, ARMS - 4 + d * .5, ARMS + 5 + d * .5); k = e2(f, OVER - 3 + d * .4, OVER + 8 + d * .4); ln = .10 * k + .90 * e2(f, LEAN - 2 + 2.6 * d, LEAN + 8 + 2.6 * d); over = 1.25 * bump(f, LEAN + 9 + 2.6 * d, 7) * .10; ln += over; kw = sleeper(i, f, rp); zs = e2(f, 745 + 3 * d, 765 + 3 * d)
        if i != 1:
            tn_ = e2(f, 556 + 3 * d, 564 + 3 * d) * (1 - e2(f, 594, 606)); side = -1 if i > 1 else 1; lk = lerp(0, .62 * side, tn_); lookw = e2(f, 606 + 2 * d, 616 + 2 * d) * (1 - e2(f, 646, 658)); lk += lookw * (-.50 if i else -.42)
            hd0 = (lk + .05 * math.sin(f * .05 + i), .05 * math.sin(f * .043 + i * 2), .02 + .16 * bump(f, 672 + d, 18)); hd = tuple(lerp(p, q, zs) for p, q in zip(hd0, kw["head"]))
            ex = AWAKE[i] if f < 606 + d else pick(f, "pt_ooh", (TIGHT + d, "shock"), (662, AWAKE[i]), (ARMS + 2, "happy" if i % 2 else "smile")); ex = ASLEEP[i] if f >= 752 + 3 * d else ex
            if i == 2 and f >= 752: hd = (-.10, .06 * math.sin(phs), .10 - .16 * math.sin(phs) * snore)
            if i == 0 and f >= 800: q = e2(f, 842, 868); hd = (lerp(hd[0], .34, q), lerp(hd[1], .30, q), lerp(hd[2], .12, q)); ex = "bs_drool" if f >= 850 else ex
            sit(a, f, XS[i], ex, k, rp, up=u, head=hd, ln=ln, nb=f >= 752, bob=kw["bob"] * zs + (.012 * math.sin(phs) * snore if i == 2 else 0))
            if f >= 752 + 3 * d: closed(a, ex)
            if i == 2: a.wal.location.z = a.wz + .034 * (.5 - .5 * math.sin(phs - .5)) * snore + .012 * e2(f, 752, 764); a.wal.rotation_euler = (.06, .10 * math.sin(f * 1.3) * snore * (math.sin(phs) > 0) * math.sin(phs), 0)
        else:
            s = e2(f, SIT0, SIT1); ex = pick(f, "nervous", (SIT1, "worried"), (570, "smile"), (578, "nervous"), (596, "worried"), (614, "pt_huh"), (TIGHT, "shock"), (657, "tn_down"), (672, "tn_cross"), (686, "worried"), (OVER, "confused"), (LEAN + 2, "pt_fear"), (752, "worried"), (LAUN - 2, "ck_dizzy"), (799, "bored"), (SNOR - 8, "pained"), (836, "rm_dead"), (854, "bs_huh"), (DROO - 3, "pt_fear"), (ONYOU - 1, "shock"), (904, "bs_beg"), (916, "rm_dead"))
            lookw = e2(f, 606, 616) * (1 - e2(f, 646, 656)); yw = .30 * math.sin((f - 560) * .20) * e2(f, 556, 564) * (1 - e2(f, 594, 604)) - .55 * lookw + .42 * e2(f, 806, 818) * (1 - e2(f, 842, 852)) - .46 * e2(f, 852, 862) * (1 - e2(f, 902, 912)); nd = .20 * e2(f, 652, 660) * (1 - e2(f, 684, 692)) + .12 * e2(f, LEAN, LEAN + 10) + .16 * e2(f, 852, 862) * (1 - e2(f, 896, 906)) + .16 * e2(f, 908, 926)
            tl = .05 * math.sin(f * .05) + .10 * math.sin((f - 745) * .20) * e2(f, 743, 752) * (1 - e2(f, 790, 806)); wv = 1 - s; lx = 1 if ex in ("pt_huh",) else 0
            sit(a, f, HX, ex, k, rp, up=u, head=(yw, tl, nd), ln=ln, dy=-.335 * (1 - s), dz=-ZS * (1 - s), lf=.26 * math.sin(math.pi * s), nb=ex in ("nervous",), bob=.006 * math.sin(f * .12) + .02 * bump(f, SIT1 + 1, 4), arms={} if s >= 1 else {"L": V((HX + .115, -.235 - .335 * (1 - s) * .5, lerp(.56, .47, s))), "R": V((HX - .115, -.235 - .335 * (1 - s) * .5, lerp(.56, .47, s)))}) if True else None
            if f >= 918: closed(a, "rm_dead")
    RP.set([rp(x) for x in np.linspace(PA, PB, 130)])
    # the warden hauls hand over hand
    if HAUL - 40 < f < 672:
        out = e2(f, 662, 671); ph = st * 3; b = abs(math.sin(math.pi * ph)) if 0 < st < 1 else 0; hx = -2.90; yk = .10 * b * (st < 1); x = -3.13 - .05 * b
        h1 = V((hx - yk, -.20, .62 + .02 * b)); h2 = V((-3.02 - yk * .5, -.27, .56)); ex = pick(f, "ip_sly", (HAUL + 4, "ck_strain"), (TIGHT, "cc_teeth"), (656, "smug")); WA.at(x, -.12, 62).pose(f, ex, armL=h2, armR=h1, lean=-.16 * b - .04, legs=((.10, -.10, 0), (-.10, .10, 0)), head_yaw=-.34, head_nod=.06, nb=ex == "ck_strain"); TL.set(tail(1, f, h1 + V((0, -.0, .0)), h2))
    else: WA.hide(); TL.set(tail(0, f))
    # pegs and socks drop onto the rope like on a washing line, and fly off again
    for i, o in enumerate(PG):
        t0 = LAUN - 13 + i; x = (HX - .150, HX + .150, HX - .345, HX + .33)[i]; dn = lin(f, t0, t0 + 10); dn = dn * dn; upw = lin(f, 799 + i, 809 + i); p = rp(x); o.location = p + V((0, -.004, .050 + (1 - dn) * 1.5 + 1.7 * upw * upw)); o.rotation_euler = (0, .10 * math.sin(f * .3 + i) * dn + (1 - dn) * .8 * (-1) ** i + upw * 2 * (-1) ** i, 0); on(o, 0 < dn and upw < 1)
        if i > 1: s_ = SK[i - 2]; s_.location = o.location + V((0, -.012, -.045)); s_.rotation_euler = (.30 * math.sin(f * .19 + i) * dn, .16 * math.sin(f * .16 + 2 * i), 0); on(s_, 0 < dn and upw < 1)
    # wet washing drips
    for j in (0, 1): t = (f - LAUN - 4 - 7 * j) % 15; q = 0 <= f - LAUN - 4 - 7 * j < 15; p = HE.ch.hand_world("LR"[j]); dropat(DR[j], p + V((0, -.03, -.05 - .0065 * t * t)), .017 * min(1, t / 3) * q * (p.z - .05 - .0065 * t * t > .02))
    # the snore, the drool
    [show(z, 0) for z in Z1.o + Z2.o]
    if f > 800: Z1.at(f, L[2].ch.head.matrix_world.translation + V((-.06, -.16, .24)), 40, e2(f, 806, 816) * (1 - e2(f, 846, 856)))
    if f > 762: Z2.at(f, L[5].ch.head.matrix_world.translation + V((.10, -.10, .2)), 60, e2(f, 762, 770))
    m = L[0].ch.head.matrix_world @ V((.052, -.205, -.115)); hh = HE.ch.hand_world("R"); g = e2(f, 852, DROO + 4); DET = ONYOU - 6; tgt = V((hh.x, hh.y - .0, hh.z + .026))
    if 852 < f:
        ln_ = .02 + .17 * g; bot = m + V((0, 0, -ln_)); hold = lin(f, DET, DET + 5); L2 = ln_ * (1 - .75 * ss(hold)); DS.set([m + V((.010 * math.sin(u * 5 + f * .2) * u, 0, -L2 * u)) for u in np.linspace(0, 1, 24)], g > .02)
        fl = lin(f, DET, ONYOU); dropat(DR[2], bot.lerp(tgt, fl * fl), .024 * min(1, g * 1.5) * (fl < 1)); s_ = e2(f, ONYOU - 1, ONYOU + 2); SPL.location = tgt + V((0, -.004, .0)); SPL.scale = (s_ * lerp(1.25, 1, e2(f, ONYOU + 2, ONYOU + 7)) + 1e-5,) * 3
    else: DS.set([(0, 0, 0)] * 24, False); show(DR[2], 0); show(SPL, 0)
    show(DR[3], 0); camk(f, KB_, 9, HE.ch.head.matrix_world.translation if f > 650 or f < 560 else V((-1.6, 0, .8)))
def anim(f):
    if f < 200:
        LD.set(0); [show(o, 0) for o in [*PG, *SK, *DR, SPL]]; DS.set([(0, 0, 0)] * 24, False); scene_a(f)
    else: scene_b(f); LD.set(e2(f, 917, 929))
    H.at(f); H.clk.hand(10.2 if f < 200 else 9.5 + (f - 537) * .0012)
run2(anim)
