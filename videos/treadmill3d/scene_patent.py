# scene_patent.py: frames 871-964 of "treadmill": 1913, the patent office. The last calendar leaf flies off, the stamp comes down on the drawing, the inventor holds it into the lens
import os; os.environ["BLIGHT"] = "patent"
from tmkit import *
from tmkit import _em, _hull, _cyl, _solid
WP = ttex("wpan", P.planks("tm_wpan", "#c8783e", "#9a5428", 6, seed=5), sh=(.62, .50, .70)); GRN = m_("gwal", "#2f9a86", shade=(.56, .56, .76)); FLR = ttex("pfl", P.planks("tm_pfl", "#d8965a", "#a8683a", 6, seed=2), sh=(.64, .52, .74)); YB = 2.4
slab("fl", 12, 10, .1, (0, -2.0, -.05), FLR, 2.); box("wb", 12, .3, 4.6, (0, YB + .15, 2.2), GRN, 0); slab("wp", 12, .10, 1.25, (0, YB - .04, .60), WP, 1.7, .0); ib("wr", 12, .18, .12, (0, YB - .07, 1.27), WOODD, .02, .011); ib("wc", 12, .20, .22, (0, YB - .09, 4.15), WOODD, .03, .013); box("wce", 12, 9, .1, (0, YB - 4.4, 4.40), m_("ceilp", "#e8c890", shade=(.74, .62, .70)), 0).visible_shadow = False
for s_ in (-1, 1): q = box(f"wsd{s_}", .3, 9, 4.6, (s_ * 4.1, YB - 4.4, 2.2), GRN, 0); q.visible_shadow = False
# wall of little drawers, window with evening blue, framed drawings of funny inventions, lamp, clock
DR = _em("dr"); DR.location = (1.95, YB - .28, 0); A(DR, box("d0", 1.9, .50, 3.0, (0, 0, 1.50), WOODK, .02), .013)
for i in range(4):
    for j in range(6): x, z = -.69 + .46 * i, .36 + .47 * j; A(DR, box(f"dd{i}{j}", .40, .05, .40, (x, -.265, z), m_("drw" + str((i * 3 + j) % 3), ("#f0b25a", "#e89a4a", "#ffc878")[(i * 3 + j) % 3], shade=(.68, .52, .62)), .012), .009); A(DR, E_(f"dk{i}{j}", (.030, .03, .030), (x, -.315, z), GOLDK, DR, 0), .006)
window("win", -1.95, 2.75, 1.25, 1.55, YB - .02, tex("tm_pwin", (700, 860), lambda d, S: (gradient(d, S, "#4a8af0", "#a8dcff", "#ffe8b0"), clouds_(d, S, ((.35, .28, 1.4), (.8, .5, 1.1))))), m_("pwinf", "#fff4dc"), 1.08, 2, 3, True)
def inv(k):
    def fn(d, S):
        w, h = S; d.rectangle((0, 0, w, h), fill="#fff4d8"); I = "#3a4aa0"
        if k: d.ellipse((90, 250, 250, 410), outline=I, width=14); d.ellipse((350, 250, 510, 410), outline=I, width=14); d.line((170, 330, 300, 180, 430, 330), fill=I, width=14); d.polygon([(200, 170), (300, 60), (400, 170)], fill="#ff8a6a", outline=I)
        else: d.polygon([(130, 200), (470, 200), (420, 400), (180, 400)], fill="#ffd23a", outline=I); d.line((130, 200, 470, 200, 420, 400, 180, 400, 130, 200), fill=I, width=13); [d.line((x, 70, x + 30, 120, x, 170), fill=I, width=12) for x in (220, 300, 380)]
    return tex(f"tm_inv{k}", (600, 480), fn)
framed("fr0", inv(0), .74, .59, (-.42, YB, 2.95), "#ffc22e"); framed("fr1", inv(1), .74, .59, (-.42, YB, 2.08), "#ff7a5a"); pot("p0", (-3.2, 1.7, 0), 2.3, "#ff7a4a"); LMP = pendant("lp", (.35, -.1, 2.95), 1.4, "#22a070", 1.7)
# desk with papers, ink pot, stamp and its pad
DZ = .92; ib("dt", 2.9, 1.15, .10, (0, 0, DZ - .05), WOODL, .025, .013); ib("db", 2.6, .85, DZ - .10, (0, 0, (DZ - .10) / 2), WOODK, .02, .013); [ib(f"dp{x}", .74, .05, .56, (x, -.45, .44), WOODL, .015, .010) for x in (-.88, 0, .88)]
[ib(f"pa{i}", .46, .60, .035, (-1.08 + .012 * i, .12, DZ + .022 + .038 * i), m_("pap" + str(i % 2), ("#fffaf0", "#ffe9c0")[i % 2]), .004, .007).__setattr__("rotation_euler", (0, 0, .08 * math.sin(i * 2))) for i in range(5)]
lath("ink", [(0, 0), (.075, 0), (.08, .05), (.045, .09), (.045, .12), (0, .12)], m_("inkp", "#3a5ae0", gloss=.6), (1.12, .22, DZ), .008); tubes("quill", [[V((1.12 + .10 * t, .22 + .03 * t, DZ + .06 + .36 * t)) for t in np.linspace(0, 1, 7)]], .016, m_("quil", "#ffffff"), .006, None, 8, .004); PAD = ib("pad", .24, .20, .05, (.78, .10, DZ + .024), m_("padr", "#e02f3a"), .012, .008)
def paper(d, S, seal=False):
    w, h = S; d.rectangle((0, 0, w, h), fill="#fff2d2"); d.rectangle((26, 26, w - 26, h - 26), outline="#d8a85a", width=10); I = "#3a3f9a"
    word(d, (w, int(h * .30)), "TRAINING", I, .30, dy=-.10); word(d, (w, int(h * .30)), "MACHINE", I, .30, dy=.26)
    x0, x1, y = w * .14, w * .84, h * .70; d.polygon([(x0, y), (x1, y - 40), (x1, y + 34), (x0, y + 74)], fill="#ffd98a"); d.line([(x0, y), (x1, y - 40), (x1, y + 34), (x0, y + 74), (x0, y)], fill=I, width=13, joint="curve")
    for xx, yy in ((x0, y + 37), (x1, y - 3)): d.ellipse((xx - 40, yy - 40, xx + 40, yy + 40), fill="#ff9a7a", outline=I, width=12)
    d.line((x1 - 26, y - 40, x1 - 8, y - 300, x1 - 130, y - 330), fill=I, width=17, joint="curve"); X, Y = w * .46, y - 26          # a little man runs on it
    d.line((X, Y - 150, X + 26, Y - 250), fill=I, width=16); d.line((X, Y - 150, X + 74, Y - 90, X + 40, Y - 14), fill=I, width=15, joint="curve"); d.line((X, Y - 150, X - 60, Y - 80, X - 128, Y - 84), fill=I, width=15, joint="curve"); d.line((X + 22, Y - 236, X + 82, Y - 200, X + 120, Y - 238), fill=I, width=13, joint="curve"); d.line((X + 22, Y - 236, X - 40, Y - 206, X - 66, Y - 160), fill=I, width=13, joint="curve"); d.ellipse((X - 14, Y - 366, X + 104, Y - 248), fill="#ffffff", outline=I, width=13); d.ellipse((X + 52, Y - 322, X + 66, Y - 306), fill=I); d.ellipse((X + 78, Y - 322, X + 92, Y - 306), fill=I)
    d.line((x0 + 90, y + 130, x1 - 150, y + 96), fill="#e8483f", width=12); d.polygon([(x0 + 60, y + 133), (x0 + 116, y + 104), (x0 + 118, y + 150)], fill="#e8483f")
def sealed(d, S):
    paper(d, S); w, h = S; x, y, r = w * .18, h * .42, 104; d.regular_polygon((x, y, r), 24, fill="#f03a44"); d.ellipse((x - 78, y - 78, x + 78, y + 78), fill="#fff2d2"); d.ellipse((x - 66, y - 66, x + 66, y + 66), fill="#f03a44"); d.line((x - 30, y + 2, x - 8, y + 28, x + 34, y - 28), fill="#fff2d2", width=17, joint="curve")
PW, PH = .62, .80; TXP = tex("tm_patent", (930, 1200), paper); PP = Sheet("pp", TXP, PW, PH, 12, 14); PP2 = Sheet("pp2", tex("tm_patent2", (930, 1200), sealed), PW, PH, 12, 14)
STP = _em("stp"); A(STP, _cyl("st0", .082, .055, (0, 0, .028), WOODD), .008); lath("st1", [(.035, .05), (.028, .09), (.034, .14), (.058, .17), (.060, .21), (.035, .24), (0, .25)], REDK, ZERO, .008, STP, 24)
CK = clerk_(); IV = inventor()
def leaf(d, S): n = 1913; w, h = S; d.rectangle((0, 0, w, h), fill="#fffaf0"); d.rectangle((0, 0, w, h * .24), fill="#f0453c"); [d.ellipse((w * x - 22, h * .09, w * x + 22, h * .09 + 44), fill="#7a1f3a") for x in (.25, .75)]; word(d, S, str(n), "#3a2f6a", .30, dy=.10); d.rectangle((6, 6, w - 6, h - 6), outline="#e0c8a8", width=6)
CV = Card("cv", tex("tm_y1913", (640, 720), leaf)); ST = starset(7, "st", "#ffd83a"); finish_uv(); HIT = 908
def anim(f):
    reset(ST); j = f - HIT; sl = eo(clamp((f - 914) / 8), 2.0)
    up = ss((f - 914) / 10); fl = V((.02, .16, DZ + .009)); T_ = V((fl.x - .32 * PW, fl.y + .08 * PH, DZ + .016)); lift = ss((f - 889) / 10); dn = clamp((f - 903) / 5) ** 2; bk = between(f, 884, 902, 6)          # clerk behind the desk stamps
    a = V((-.10, .40, DZ + .08 + .012 * math.sin(f * .35) * (1 - lift))); b = V((-.10, .42, DZ + .28)); c = T_ + V((0, 0, .003)); d_ = V((-.12, .40, DZ + .17)); p = a.lerp(b, lift).lerp(c, dn) if f < 912 else c.lerp(d_, up)
    STP.location = p; hnd = p + V((0, .012, .215)); CK.at(-.50, .73, 10, .10); CK.pose(f, "confused" if f < 893 else "ck_strain" if f < 909 else "happy" if f < 930 else "smile", armR=V((-.78, .46, DZ + .03)).lerp(fl + V((-.27 + .12 * min(sl, .6), .37 - .30 * min(sl, .6), .02)), between(f, 910, 919, 3)), armL=hnd, lean=.12 + .16 * dn * (1 - up), head_yaw=lerp(14, 34, up), head_nod=12 * (1 - up), bob=.02 * lift * (1 - dn))
    # paper: lies on the desk, then the inventor grabs it and holds it up, at the end right into the lens
    g = ss((f - 922) / 9); g2 = ss((f - 928) / 9); h = ss((f - 947) / 16); hold = V((.46, -1.16, .64)); wav = .012 * math.sin(f * .5) * g
    fs = fl + V((.12 * sl, -.30 * sl, 0))          # the clerk pushes the stamped paper across the desk
    ivx, ivy = lerp(lerp(.70, .56, ss((f - 911) / 9)), .46, g2), -.74; ivw = lerp(-50, 0, g2); dl = V((0, 0, 0))
    def on_(u, v):
        x, y = (u - .5) * PW, (v - .5) * PH; q0 = fs + V((x, -y, .004 * abs(math.sin(j * .9)) * (u - .5) ** 2 * math.exp(-max(0, j) / 5) if 0 < j < 20 else 0)); q1 = hold + V((x, .05 * math.sin(u * math.pi) + wav * math.sin(v * 3 + u * 2), -y)); q = q0.lerp(q1, g); q.x = lerp(q0.x, q1.x, g2); q.z += .07 * math.sin(math.pi * g) * (1 - v); q.x -= .07 * math.sin(math.pi * g); q.y -= .24 * math.sin(math.pi * g); q = q + dl; q.z = max(q.z, DZ + .014 - 6 * max(0, -.64 - q.y)) if g > 0 else q.z; return q          # it slides over the edge of the desk, never through it
    SH = lambda u, v: on_(u, v)
    if f >= 919:          # the paper never leaves the reach of the hand that holds it
        a0 = on_(.97, lerp(.93, .07, g)); shd = V((ivx, ivy, .93)) + Matrix.Rotation(D2(ivw), 3, "Z") @ V((.14, -.01, 0)); w_ = a0 - shd; n_ = w_.length; dl = w_ * (min(1, .47 / n_) - 1) * ss((f - 921) / 2)
    K = [(870, (.04, -1.75, 2.30), (.02, .16, 1.0), 46), (886, (.28, -3.5, 2.0), (.24, .1, 1.08), 48), (904, (.30, -3.45, 1.85), (.29, .1, 1.10), 47), (917, (.33, -3.6, 1.70), (.33, .0, 1.06), 47), (930, (.44, -3.6, 1.45), (.40, -.4, .98), 47), (946, (.46, -3.2, 1.25), (.45, -.7, .92), 46), (956, (.46, -2.5, .90), (.46, -1.1, .74), 45), (965, (.46, -1.92, .66), (.46, -1.1, .64), 45)]
    camk(f, K, 7)
    PP.shape(lambda u, v: tuple(SH(u, v)), f < HIT); PP2.shape(lambda u, v: tuple(SH(u, v)), f >= HIT)          # the print appears under the stamp
    if j > 0 and f < 925: burst(ST, f, HIT, T_ + V((0, -.02, .06)), .10, .34, .055, 11, .05)
    # inventor beside the desk: hopes, cheers, lifts his paper
    nerv = 1 - ss((f - 906) / 5); hopz = .10 * abs(math.sin((f - 909) * .30)) * between(f, 909, 922, 3); IV.at(ivx, ivy, ivw, 0); tk = ss((f - 917) / 5); gv = lerp(.93, .07, g)
    hl, hr = V(SH(.97, gv)), V(SH(.03, .07)); l0, r0 = V((.54, -.92, .76)), V((.50, -.80, .76))
    IV.pose(f, "nervous" if f < 908 else "gr_awe" if f < 921 else "grin", armL=l0.lerp(hl, tk) + V((0, 0, .02 * math.sin(f * .7) * nerv + hopz)), armR=r0.lerp(hr, ss((f - 930) / 6)) + V((0, 0, -.02 * math.sin(f * .7) * nerv + hopz)), bob=hopz, head_yaw=lerp(-8, 0, g2), head_tilt=4 * math.sin(f * .25))
    LMP.rotation_euler = (0, .05 * math.sin(f * .07), 0)
    if f < 886:
        bpy.context.view_layer.update(); Q = cam_quad(.30, math.degrees(cam.data.angle)); k = f - 871; t = max(0, k) / 9; dx, dy = 1.7 * t ** 1.8, -1.0 * t ** 1.6; ro = .6 * t; z_ = 1 + .10 * t
        CV.put(lambda u, v: Q(.5 + (u - .5) * 1.95 * z_ + dx - ro * (v - .5) * .6, .5 + (v - .54) * 1.24 * z_ + dy + ro * (u - .5) * .3))
    else: CV.put(None)
run2(anim)
