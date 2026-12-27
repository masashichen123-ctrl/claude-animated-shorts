# The dentist's bright room. 0-139 "Who invented cotton candy? A DENTIST! Yes. Really!" (ends in his head mirror); 1183-1272 "So when your dentist says no more candy, just ask..." (ends on frame 0).
import os, sys; os.environ["BLIGHT"] = "candy"
from ckit import *; from ckit import _em, _hull, _cyl
HEAD, NOD, REAL, DIVE = 60, 92, 116, 120; SAYS, NOMORE, ASK, END = 1190, 1218, 1250, 1273
YB = 2.2
# ---------------- room
def wallp(d, S):
    w, h = S; d.rectangle((0, 0, w, h), fill="#3f8fe8"); [d.rectangle((w * i / 8, 0, w * (i + .5) / 8, h), fill="#4a9cf2") for i in range(8)]
    for i in range(4):
        for j in range(4): d.polygon(tooth_poly(w * (i + .125 + .125) / 4, h * (j + .5 * (i % 2) + .25) / 4, 20), fill="#7fc0ff")
def tilep(d, S): n = 8; q = S[0] / n; d.rectangle((0, 0, *S), fill="#ffb8a8"); [d.rectangle((i * q, j * q, (i + 1) * q, (j + 1) * q), fill="#fff0da") for i in range(n) for j in range(n) if (i + j) % 2]
def dadop(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#bff0e4"); [(d.rectangle((w * i / 6 - 3, 0, w * i / 6 + 3, h), fill="#7fd0c4"), d.rectangle((0, h * i / 6 - 3, w, h * i / 6 + 3), fill="#7fd0c4")) for i in range(7)]
CRM = mk("rm_cr", "#fff4dc", shade=(.74, .68, .86)); COR = mk("rm_co", "#ff6f6a", shade=(.68, .48, .68)); MNT = mk("rm_mi", "#4fcfbc", shade=(.56, .58, .80)); YEL = mk("rm_ye", "#ffc93a", shade=(.76, .56, .54)); LIL = mk("rm_li", "#9a7be8", shade=(.60, .54, .82)); CHR = mk("rm_ch", "#d5deee", shade=(.58, .60, .86), gloss=.6)
room("rm", -4.5, 4.5, YB, 4.2, tex("cc_rwall", (1024, 1024), wallp), tex("cc_rfloor", (1024, 1024), tilep), None, uvw=2.0, uvf=2.2, yf=-6.5)
o = T.box("rmd", (9, .06, 1.02), (0, YB - .02, .51), T.toon("rm_dado", "#ffffff", tex=tex("cc_rdado", (768, 768), dadop), shadow=SH), c="noline"); T.uv_box(o, 1.0); ib("rmt", 9, .12, .08, (0, YB - .03, 1.05), COR, .012, .008); ib("rmb", 9, .11, .15, (0, YB - .03, .06), COR, .012, .008); ib("rmc", 9, .20, .22, (0, YB - .08, 3.75), CRM, .02, .010)
def view(d, S):
    w, h = S; gradient(d, S, "#6fc6ff", "#d8f4ff")
    for x, y, r in ((.25, .22, 60), (.38, .20, 78), (.52, .23, 58), (.80, .42, 46), (.90, .41, 60)): d.ellipse((w * x - r, h * y - r * .7, w * x + r, h * y + r * .7), fill="#ffffff")
    for x, r, c in ((.0, .34, "#58b868"), (.35, .26, "#6fcf72"), (.72, .32, "#4aa860"), (1.02, .30, "#6fcf72")): d.ellipse((w * (x - r), h * (.98 - r * .9), w * (x + r), h * (1.2 + r)), fill=c)
window("rw", -.98, 2.28, 1.0, 1.25, YB, tex("cc_rview", (600, 750), view), CRM, 1.05, 1, 1)
for s in (-1, 1): cloth(f"rcu{s}", -.98 + s * .74 - .17, -.98 + s * .74 + .17, YB - .20, 1.52, 3.12, 3, .045, YEL, .010)
ir("rrod", (-2.0, YB - .20, 3.16), (.04, YB - .20, 3.16), .022, COR, .007)
def poster(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#ffd84a"); [d.polygon([(w / 2, h * .5), (w / 2 + 900 * math.cos(D2(a)), h * .5 + 900 * math.sin(D2(a))), (w / 2 + 900 * math.cos(D2(a + 10)), h * .5 + 900 * math.sin(D2(a + 10)))], fill="#ffe88a") for a in range(0, 360, 20)]; paint_tooth(d, w / 2, h * .5, w * .33, 14, True)
def framed(n, x, z, w, h, path, m): ib(n + "f", w + .12, .06, h + .12, (x, YB - .035, z), m, .015, .008); pic(n, path, w, h, (x, YB - .078, z), em=1., d=.02)
framed("po1", 1.02, 2.42, .80, 1.02, tex("cc_rpost", (560, 714), poster), COR)
def dipl(d, S): w, h = S; d.rectangle((0, 0, w, h), fill="#fff8e4"); [d.line((w * .18, h * (.30 + .12 * i), w * (.82 - .1 * (i % 2)), h * (.30 + .12 * i)), fill="#b9a8d8", width=9) for i in range(4)]; d.ellipse((w * .66, h * .68, w * .84, h * .92), fill="#e2433f")
framed("po2", 1.90, 2.50, .56, .44, tex("cc_rdip", (420, 330), dipl), YEL); framed("po3", 1.90, 1.85, .50, .50, tex("cc_rdip2", (330, 330), lambda d, S: (d.rectangle((0, 0, *S), fill="#8fe0d0"), [d.ellipse((S[0] * .5 - r, S[1] * .5 - r, S[0] * .5 + r, S[1] * .5 + r), fill=c) for r, c in ((120, "#ffffff"), (90, "#ff8f8a"), (55, "#ffffff"))])), LIL)
# cupboard at the back with cups, brushes and a big model tooth
ib("cb", 1.5, .50, .86, (-1.05, YB - .30, .43), LIL, .02, .010); ib("cbt", 1.62, .60, .06, (-1.05, YB - .32, .90), CRM, .015, .008)
for i in range(3): ib(f"cbd{i}", .42, .05, .60, (-1.52 + .47 * i, YB - .56, .46), mk("rm_li2", "#b49af4", shade=(.62, .56, .84)), .015, .006); T.ell(f"cbk{i}", (.026,) * 3, (-1.40 + .47 * i, YB - .60, .60), GOLD, c="noline", seg=16, rings=10)
q = tooth("bigt", .24, .009); q.location = (-1.45, YB - .32, 1.17)
for i, (x, c1, c2) in enumerate(((-.98, "#ff6f6f", "#4fb0f0"), (-.62, "#ffc93a", "#5fd07a"))):
    o = lathe(f"cup{i}", [(0, 0), (.075, 0), (.092, .17), (.080, .17), (0, .15)], (MNT, COR)[i], "noline", 26, smooth=True); o.location = (x, YB - .32, .93); _hull(o, .007, taper=0)
    for j, c in enumerate((c1, c2)): b = brush(f"cu{i}{j}", .24, c, .005); b.location = (x + (-.03, .035)[j], YB - .32, 1.02); b.rotation_euler = (0, (-.22, .24)[j], (.5, -.4)[j])
# right side: wash basin with mirror
ib("wb", .80, .46, .16, (2.05, YB - .28, .88), CRM, .05, .010); o = lathe("wbf", [(0, 0), (.15, 0), (.09, .10), (.08, .72), (.16, .82), (0, .82)], CRM, "noline", 30, smooth=True); o.location = (2.05, YB - .24, -.02); _hull(o, .010, taper=0); ir("tap1", (2.05, YB - .16, .94), (2.05, YB - .16, 1.20), .020, CHR, .006); ir("tap2", (2.05, YB - .16, 1.19), (2.05, YB - .36, 1.15), .018, CHR, .006)
# ---------------- dentist's lamp from the ceiling
LA = _em("lamp"); A(LA, lathe("la1", [(0, .16), (.08, .15), (.24, .03), (.25, 0), (.225, 0), (.07, .11), (0, .12)], MNT, "noline", 40, smooth=True), .010); q = T.ell("la2", (.20, .20, .05), (0, 0, .02), flatm("la2", "#fff8d0", 1.3), c="noline", seg=30, rings=12); q.parent = LA; q.visible_shadow = False; LA.location = (.42, .10, 2.22); LA.rotation_euler = (.35, .25, 0)
ir("la3", (.46, .14, 2.38), (.95, .70, 2.75), .028, CHR, .008); ir("la4", (.95, .70, 2.75), (.75, 1.2, 3.9), .028, CHR, .008); q = T.ell("la5", (.05,) * 3, (.95, .70, 2.75), COR, c="noline", seg=20, rings=12); _hull(q, .008, taper=0)
# ---------------- the big chair (kid), turned a little to the left
KX, KY = .46, .10; CH = _em("chair"); CH.location = (KX, KY, 0); CH.rotation_euler = (0, 0, D2(-14))
A(CH, lathe("ch1", [(0, -.05), (.40, -.05), (.40, .02), (.34, .07), (.12, .10), (.10, .32), (0, .32)], CHR, "noline", 44, smooth=False), .010)
par(ib("ch2", .62, .50, .16, (0, .06, .42), COR, .05, 0), CH, .011); q = ib("ch3", .58, .16, .72, (0, .34, .86), COR, .06, 0); q.rotation_euler = (-.18, 0, 0); par(q, CH, .011); q = ib("ch3b", .40, .06, .52, (0, .245, .84), mk("rm_co2", "#ff948c", shade=(.70, .50, .70)), .025, 0); q.rotation_euler = (-.18, 0, 0); par(q, CH, .006)
q = ib("ch4", .34, .13, .20, (0, .42, 1.30), COR, .05, 0); q.rotation_euler = (-.18, 0, 0); par(q, CH, .010); A(CH, rod("ch4s", V((0, .40, 1.14)), V((0, .425, 1.27)), .025, CHR, c="noline"), .006)
for s in (-1, 1): par(ib(f"ch5{s}", .09, .46, .07, (s * .36, -.02, .66), CRM, .03, 0), CH, .008); A(CH, rod(f"ch6{s}", V((s * .36, .06, .42)), V((s * .36, .06, .66)), .022, CHR, c="noline"), .006)
A(CH, rod("ch7", V((0, -.14, .36)), V((0, -.33, .23)), .035, CHR, c="noline"), .008); q = ib("ch8", .46, .24, .05, (0, -.38, .235), CRM, .02, 0); q.rotation_euler = (.25, 0, 0); par(q, CH, .009)
# rolling cabinet in front of the dentist
CX, CYY = -.50, -.62; ib("ca", .84, .40, .62, (CX, CYY, .42), MNT, .03, .011); ib("cat", .94, .48, .055, (CX, CYY, .755), CRM, .02, .009)
for i in range(3): ib(f"cad{i}", .72, .05, .155, (CX, CYY - .21, .23 + .19 * i), mk("rm_mi2", "#86e6d6", shade=(.58, .62, .82)), .015, .006); T.ell(f"cak{i}", (.026,) * 3, (CX, CYY - .25, .23 + .19 * i), GOLD, c="noline", seg=16, rings=10)
for x in (-1, 1): q = _cyl(f"caw{x}", .055, .05, (CX + x * .28, CYY - .10, .055), INKM, (0, math.pi / 2, 0))
q = lathe("tray", [(0, .0), (.11, .0), (.13, .03), (.12, .03), (.10, .012), (0, .012)], CHR, "noline", 36, smooth=True); q.scale.y = .8; q.location = (-.74, CYY - .04, .784); _hull(q, .006, taper=0); q = tooth("trt", .055, .005); q.location = (-.74, CYY - .06, .855)
q = lathe("gls", [(0, 0), (.045, 0), (.055, .12), (.045, .12), (0, .10)], mk("rm_gl", "#bfe6ff", shade=(.66, .74, .94), gloss=.7), "noline", 24, smooth=True); q.location = (-.30, CYY - .10, .784); _hull(q, .006, taper=0)
finish_uv()
# ---------------- people
KD, DT = kid(), dentist(); CA = Candy("ca", .40, .52, seed=2, n=22, sz=1.0, sy=.62, ol=.013, cr=.062, sx=1.08); BR = brush("tb", .30, "#ff6f6f"); PU, ST = Puffs("pu", 14, .055), Stars("st", 8); BLN = Candy("lens", r=.62, L=.6, n=24, seed=8, ol=.010)
TUF = [floss(f"tuf{i}", (.085, .065, .055)[i], n=7, seed=i + 4, ol=.008, k=.52, uvk=1.5, seg=14) for i in range(3)]
KZ = .04; GR = V((.24, -.40, .90)); TL = -.50             # grip of the cone and its lean to the left at rest
LEGS = ((.085, -.36, .27), (-.085, -.36, .27)); SIDE = ((-.10, .02, 0), (-.22, .02, 0)); TUCK = ((.05, .16, .70), (-.05, .16, .70))
def tuck(k): return tuple(tuple(V(a).lerp(V(b), k)) for a, b in zip(SIDE, TUCK))
def candy_pose(p, tilt, k=1., rz=0., ry=0.): CA.at(p, (rz, tilt, ry), k)
def kidpose(f, ex, yaw=0, nod=0, tilt=0, g=None, **k):
    g = g or CA.root; bpy.context.view_layer.update(); M = CA.root.matrix_world; KD.at(KX - .02, KY - .02, -14, KZ); KD.pose(f, ex, legs=LEGS, armL=M @ V((.022, -.012, .050)), armR=M @ V((-.022, -.012, -.055)), head_yaw=yaw, head_nod=nod, head_tilt=tilt, **k)
def anim(f):
    PU.reset(f) if False else PU.reset(); ST.reset(); [off(o) for o in TUF]; show(BR, 0); w = math.sin(f * .21); LA.rotation_euler = (.35 + .02 * math.sin(f * .07), .25 + .03 * math.sin(f * .05), 0)
    if f < 1000:                                       # ---- "Who invented cotton candy? A DENTIST! Yes. Really!"
        sw = .025 * math.sin(f * .16); n = f - HEAD; hit = math.exp(-max(0, n) / 6) * math.sin(max(0, n) * .9) if n > 0 else 0; wob = .085 * bump(f, 47, 11) * math.sin((f - 36) * 1.05); sq = 1 - .05 * bump(f, 14, 5) - .05 * bump(f, 25, 5) + .05 * bump(f, 47, 11) * math.sin(f * 1.05 + 1) + .05 * math.sin(f * .3) * (n < 0) * .4 + .10 * hit
        candy_pose(GR + V((0, 0, .008 * math.sin(f * .3))), TL + sw * .6 + wob - .03 * hit); CA.cl.scale = (sq ** -.5 * (1 + .10 * ss(n / 5)), 1, sq * (1 + .04 * ss(n / 5)))
        c = CA.wc(); lick = ss((f - 14) / 8) * (1 - ss((f - 42) / 6))
        ex = "bs_want" if f < 9 else "ip_lick" if f < 22 else "cc_munch" if f < 41 else "pt_huh" if f < HEAD - 1 else "pt_scream" if f < 84 else "pt_huh" if f < 104 else "bs_huh" if f < 118 else "bored"
        kidpose(f, ex, yaw=(-.42 - .10 * lick) * (1 - ss((f - 112) / 7)), nod=-.10 + .05 * math.sin(f * .3) * (f < 44), tilt=-.10 * lick + .03 * w, nb=n > -4 and f < 84, lean=.03, bob=.05 * math.exp(-max(0, n) / 5) * math.sin(max(0, n) * .7) if n > 0 else 0, look=-1 if f < 112 else 0)
        # the dentist: hidden behind the cloud, then his head comes out of its middle
        u = ss((f - 55) / 6) * 1.; over = .07 * math.exp(-max(0, f - 61) / 5) * math.sin(max(0, f - 61) * .6) if f > 61 else 0; nodk = -math.sin((f - NOD) * .42) * ss((f - NOD + 1) / 3) * (1 - ss((f - 113) / 8)); hx, hy, hz = c.x + .0, lerp(.42, c.y - .20 - over, u), c.z - .02 + .21 * (1 - u)
        br_ = ss((f - 86) / 7) * (1 - ss((f - 112) / 6)); scr = .035 * math.sin(f * 1.15) * br_; dr = V((.92, .0, .40)).normalized(); LE = .5 * u
        def dpose(h=None): DT.pose(f, "neutral" if f < 58 else "cc_teeth" if f < 118 else "cc_shine" if f < 126 else "cc_teeth", nb=True, breathe=False, legs=tuck(1), lean=LE, head_nod=.20 * nodk - .05 - LE, head_tilt=.07 * math.sin((f - 60) * .16) * (n > 0) * (1 - ss((f - 116) / 6)), armR=h or V((c.x - .16, hy + .30, c.z - .04)), armL=V((c.x + .16, hy + .30, c.z - .04)))
        want = V((hx, hy, hz)); DT.at(hx, hy, 0, hz - 1.155); dpose(); d_ = want - head(DT); DT.at(hx + d_.x, hy + d_.y, 0, hz - 1.155 + d_.z); dpose(); mo = face_pt(DT, .08, -.34, 1.0) + V((0, -.055, 0)); hb = V((c.x - .16, hy + .30, c.z - .04)).lerp(mo - dr * (.27 + scr), br_); dpose(hb)
        if f > 50: [hide(o, f < 55) for o in ()]
        if n >= -3:
            for o, (x, z, r) in zip(TUF, ((.02, 1.10, .5), (-.12, 1.02, 1.4), (.15, .98, 2.2))): p = DT.ch.head.matrix_world @ V((x, .02, z * RZ + .055)); at(o, p, pop((n + 3) / 7), (0, r * .2 - .2, r))
        if br_ > .02: q = DT.ch.hand_world("R"); track(BR, dr, math.pi * .5); BR.location = q; show(BR, min(1, br_ * 1.6)); 
        f < HEAD - 2 and PU.burst(f, 38, c + V((.05, -.24, -.10)), v=.016, vz=.012, life=18, sy=.3, ids=range(5), k=.8)
        f >= HEAD - 2 and PU.burst(f, HEAD - 2, c + V((0, -.26, 0)), v=.030, vz=.02, life=36, sy=.35); ST.ring(f, HEAD, c + V((0, -.50, .04)), .42, .20, .055, 15); tp = face_pt(DT, .14, -.36, 1.06); glint(ST, 0, f, 82, tp, .065, 13); glint(ST, 1, f, 112, tp, .06, 12)
    else:                                              # ---- "So when your dentist says no more candy, just ask..."
        t = f - END; sn = ss((f - SAYS - 2) / 8); near = ss((f - 1183 + 8) / 14); nar = ss((f - 1226) / 8); up = ss((f - ASK) / 11); set_ = ss((f - 1262) / 11)
        gA = V((.66, -.36, .88)); gB = V((.36, -.98, 1.02)); g = gA.lerp(gB, up).lerp(GR, set_) + V((0, 0, .06 * math.sin(math.pi * set_))); ti = lerp(lerp(.36, -.16, up), TL, set_) + .03 * math.sin(f * .16); sw = .025 * math.sin((f - END) * .16)
        k = 1 + .0 * up; candy_pose(V(g) + V((0, 0, .008 * math.sin(t * .3) * set_)), lerp(ti, TL + sw * .6, set_), k, lerp(.0, .18, up * (1 - set_)) if up else 0); CA.cl.scale = (1, 1, 1 + .02 * math.sin(t * .3) * set_)
        wag = math.sin((f - 1196) * .50) * ss((f - 1196) / 5) * (1 - ss((f - 1246) / 6))
        kidpose(f, "cc_munch" if f < 1200 else "pt_huh" if f < 1226 else "cc_narrow" if f < 1262 else "bs_want", yaw=lerp(lerp(.25, -.40, ss((f - 1196) / 6)), .05, up) * (1 - set_) - .42 * set_, nod=-.10 * set_ + .04 * math.sin(f * .5) * (f < 1200), tilt=.05 * nar * (1 - set_), nb=f > 1224, lean=.03, look=-1)
        c = CA.wc(); hd = ss((f - 1251) / 9); DX = -.24 - .42 * hd; dz = -1.25 * hd; DT.at(DX, -.10, 24, .17 + dz); DT.pose(f, "cc_whistle" if f < 1192 else "angry" if f < 1212 else "neutral" if f < 1216 else "angry" if f < 1240 else "smug", nb=f < 1240, armR=V((DX - .24, -.10, .86))+ V((0, 0, dz)), armL=(V((DX + .36 + .02 * wag, -.32, 1.04 + .012 * abs(wag))).lerp(V((DX + .12, -.24, .90)), ss(hd * 2.2))) + V((0, 0, dz)), head_nod=.05 + .05 * wag, head_tilt=.07 * wag, head_yaw=.15 * (1 - set_), lean=.06 * (1 - set_))
        f > 1261 and DT.hide()
        q = DT.ch.hand_world("L"); track(BR, V((.34 + .42 * wag, -.05, 1)), 0); BR.location = q; show(BR, 1.05 * (1 - ss((f - 1251) / 6))); PU.burst(f, 1168, CA.wc() + V((-.1, -.2, 0)), v=.02, vz=.02, life=36, sy=.3, ids=range(6))
    if DIVE - 4 <= f < 1000: mp = DT.ch.mir.matrix_world.translation; md = (DT.ch.mir.matrix_world.to_3x3() @ V((0, -1, 0))).normalized()
    else: mp, md = V((-.2, -.6, 1.4)), V((0, -1, .3)).normalized()
    fk = lambda: V((.0, -.35, 1.1)); C0 = ((.09, -3.16, 1.20), (.07, 0, 1.16))
    S = [(0, 0, 96, *C0, 46, (.02, -2.78, 1.24), (.02, 0, 1.20), 46, 0, 7, fk, .1), (84, 26, 124, (.02, -2.78, 1.24), (.02, 0, 1.20), 46, (-.06, -2.45, 1.32), (-.05, 0, 1.30), 46, 0, 7, fk, .0)] if f < 1000 else \
        [(1183, 0, 1250, (.26, -3.45, 1.18), (.20, 0, 1.14), 46, (.12, -3.12, 1.18), (.16, 0, 1.15), 46, 0, 7, fk, .1), (1246, 24, 1273, (.14, -3.20, 1.18), (.16, 0, 1.15), 46, *C0, 46, 0, 7, fk, .0)]
    if DIVE <= f < 1000: S.append((DIVE, 20, 140, mp + md * .60, mp, 46, mp + md * .145, mp, 46, 0, 12, mp, .0))
    cams(f, S); off(BLN.root)
    if 1183 <= f < 1200: bpy.context.view_layer.update(); u = ss((f - 1183) / 15); BLN.at(cam.matrix_world @ V((lerp(.0, .95, u), lerp(-.54, -1.05, u), lerp(-.70, -1.3, u))), (0, .35 * u, 0), 1.)   # the pink of scene_biz swings away
KICKS += [(HEAD, .7)]
if __name__ == "__main__": run2(anim)
