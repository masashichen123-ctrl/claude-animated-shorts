# Today's sunny park. 1118-1244 "But the name still flies! So the next time one hits you in the head, be happy. Because..."   0-86 "The first Frisbees were full of pie! (In Connecticut ...)"   (one running time: g = f - 1245 for the end of the film)
import os; os.environ["BLIGHT"] = "day"
from fkit import *; from fkit import _em, _hull, _cyl, _add
BONK, HAPPY, SHOW, SPLAT, SLIP, LICK, BLOB = -57, -43, 49, 64, 72, 75, 84
# ---------------- set
G1 = ttex("pk_gr", tex("fb_grass", (768, 768), grass)); wbx("gr", 60, 34, .1, (0, 13, -.05), G1, 1.7)
def cl(d, S): pass
skypic("pk_sky", ("#1f74e0", "#3f9cf2", "#8fd0fb", "#e2f6ff"), ((.32, .60, .8), (.46, .70, .6), (.60, .56, .9), (.73, .67, .7), (.20, .70, .8), (.52, .40, .7), (.38, .34, .6), (.66, .32, .7), (.86, .52, .8), (.50, .16, .8), (.40, .08, .5), (.62, .12, .5)), w=80, h=52, y=32, z=20)
for i, (x, y, rx, h, c) in enumerate(((-9, 24, 11, 4.2, 1), (8, 26, 13, 5.0, 3), (0, 22, 9, 2.7, 0), (17, 23, 9, 3.6, 2), (-19, 23, 9, 3.8, 4))): hillsolid(f"hl{i}", x, y, rx, 5, h, LEAFG[c])
bm = bmesh.new(); R_ = []                      # winding path
for i in range(41): u = i / 40; y = -4 + 22 * u; x = 1.35 + 1.5 * math.sin(u * 5.2 + .4) - 1.2 * u; w = .62 - .10 * u; R_.append((bm.verts.new((x - w, y, .012)), bm.verts.new((x + w, y, .012)), bm.verts.new((x + w + .02, y, -.05)), bm.verts.new((x - w - .02, y, -.05))))
for p, q in zip(R_, R_[1:]): [bm.faces.new((p[a], p[(a + 1) % 4], q[(a + 1) % 4], q[a])) for a in (0, 1, 3)]
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); H(T.mesh_obj("path", bm, tn("pk_path", "#ffdf9e"), "noline", smooth=False), .012)
for i, (x, y, s) in enumerate(((-2.6, 3.4, 1.15), (3.0, 4.2, 1.2), (-4.6, 6.2, 1.3), (5.6, 7.6, 1.4), (.2, 9.5, 1.3), (-7.5, 9.5, 1.5), (8.6, 11, 1.5), (-1.9, 12, 1.4), (3.2, 13.5, 1.5), (-10.5, 14, 1.6), (12.0, 15, 1.7), (-5.5, 15, 1.5))): tree(f"tr{i}", x, y, s, i + 1)
for i, (x, y, s, c) in enumerate(((-1.75, 2.3, .9, "#ff7fa8"), (-3.6, 2.5, 1.0, "#ffffff"), (2.25, 2.75, .85, "#ffd23f"), (4.0, 2.9, 1., "#ff7fa8"), (-.15, 5.4, 1., None), (2.0, 7.2, 1., None), (-2.6, 7.4, 1., None))): bush(f"bu{i}", x, y, s, i + 1, c)
for i in range(22): x = -3.2 + .31 * i; y = (1.3, 1.9, -.75, 1.6, -.95, 2.1)[i % 6]; tuftg(f"tf{i}", x, y, .75 + .2 * (i % 3), ("#4fae44", "#5fc04e")[i % 2]) if abs(x - .22) > .35 and not (x < .1 and y < 1) else None
for i, (x, y, c) in enumerate(((1.02, .85, "#ff5f8a"), (1.18, 1.0, "#ffffff"), (.98, 1.2, "#ffd23f"), (-1.32, -.62, "#ff5f8a"), (-1.20, -.78, "#ffd23f"), (.92, -.72, "#ffffff"), (1.05, -.60, "#ff8a3d"), (-2.3, .9, "#ffffff"), (2.6, 1.2, "#ff5f8a"))): flower(f"fw{i}", x, y, c, .17 + .03 * (i % 3))
# bench for the dog
WD, IRN = mt("pk_wood", "#e8803a"), mt("pk_iron", "#3a5fb0", gloss=.3); BX, BY, BZ = -.74, .42, .43
for i in range(3): hb(f"bs{i}", 1.18, .115, .040, (BX, BY - .14 + .135 * i, BZ - .02), WD, .010, .008)
for i in range(2): hb(f"bb{i}", 1.18, .034, .115, (BX, BY + .245 + .03 * i, BZ + .20 + .15 * i), WD, .010, .008, rot=(-.16, 0, 0))
for s in (-1, 1): tubeobj(f"bl{s}", [V((BX + s * .47, BY - .20, -.03)), V((BX + s * .47, BY - .18, BZ - .055)), V((BX + s * .47, BY + .16, BZ - .055)), V((BX + s * .47, BY + .22, -.03))], .022, IRN, .008); tubeobj(f"bm{s}", [V((BX + s * .47, BY + .15, BZ - .055)), V((BX + s * .47, BY + .285, BZ + .10)), V((BX + s * .47, BY + .325, BZ + .40))], .020, IRN, .008)
# lamp post, playground slide far behind, bin
LX, LY = 1.62, 1.75; lth("lp0", [(0, -.03), (.10, -.03), (.10, .06), (.05, .14), (.032, .20), (.028, 2.25), (0, 2.25)], IRN, (LX, LY, 0), .009, seg=24); lth("lp1", [(0, 0), (.06, 0), (.13, .16), (.12, .19), (0, .19)], soft("fb_lampg", "#fff3b8", shade=(.9, .82, .7), lo=0., hi=1.), (LX, LY, 2.24), .009, seg=24); lth("lp2", [(0, .16), (.02, .15), (.17, .02), (.16, 0), (0, 0)], IRN, (LX, LY, 2.43), .009, seg=24)
SL = [mt("pk_sl0", "#ff5a6a", gloss=.4), mt("pk_sl1", "#ffc93a"), mt("pk_sl2", "#3fa8f0")]; PX, PY = -1.55, 6.0
for i, (x, y) in enumerate(((0, 0), (.7, 0), (0, .7), (.7, .7))): hrod(f"pl{i}", V((PX + x, PY + y, -.03)), V((PX + x, PY + y, 2.1)), .045, SL[2], .012)
hb("plf", .9, .9, .08, (PX + .35, PY + .35, 1.02), SL[1], .015, .012); xp = xprism("plr", [(PY - .12, 2.05), (PY + .35, 2.55), (PY + .82, 2.05)], PX - .12, PX + .82, SL[0]); H(xp, .014)
sl = [V((PX + .78, PY + .35, 1.08)), V((PX + 1.1, PY + .3, .95)), V((PX + 1.7, PY + .2, .45)), V((PX + 2.2, PY + .1, .14)), V((PX + 2.5, PY + .05, .12))]; bm = bmesh.new(); G = [[bm.verts.new(p + V((0, y, z))) for y, z in ((-.26, .14), (-.22, 0), (.22, 0), (.26, .14))] for p in sl]; [bm.faces.new((a[i], b[i], b[i + 1], a[i + 1])) for a, b in zip(G, G[1:]) for i in range(3)]; bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.04); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); H(T.mesh_obj("sld", bm, SL[0], "noline", smooth=False), .012)
finish_uv()
# ---------------- cast and props
K = parkkid(); DG = Dog("dog", 1.12); PIE = Disc("pie", "red", pie="cream"); STEAM = Steam("stm", 5); TR_ = Trail("trl"); ST = stars_ = [star(f"st{i}", "#ffe04a") for i in range(9)]; [(_hull(o, .12, taper=0), setattr(o, "visible_shadow", False)) for o in ST]
KX, KY = .24, .0; DX, DY, DZ = -.42, .40, BZ
# steel look for the first moment of the end: the tin of the bakery turns into the red disc, once and smoothly
TIN = Disc("tin", "tin")
# cream on the face: a wreath of blobs that leaves eyes and mouth free, with the cherry on top
CE = _em("cre"); CE.parent = K.ch.head; hy = lambda x, z: -RY * math.sqrt(max(.02, 1 - (x / RX) ** 2 - (z / RZ) ** 2)); CP = []
for i, (x, z, r) in enumerate(((0, .165, .062), (-.075, .150, .055), (.078, .150, .056), (-.140, .100, .050), (.142, .102, .048), (-.182, .030, .046), (.184, .030, .046), (-.178, -.045, .046), (.176, -.048, .048), (-.138, -.112, .052), (.136, -.114, .052), (-.068, -.160, .056), (.010, -.172, .058), (.082, -.156, .054))): CP.append(((x, hy(x, z) - .010, z), (r, r * .72, r * .92), (0, 0, 0)))
blob("crb", CP, CREAM, .008, CE); lth("crt", [(0, .16), (.018, .13), (.05, .095), (.06, .06), (.10, .045), (.115, .01), (.12, -.03), (0, -.03)], CREAM, (0, .0, RZ * 1.02), .008, CE, 28); q = T.ell("crc", (.034,) * 3, (0, 0, RZ * 1.02 + .165), CHER, c="noline", seg=20, rings=14); A(CE, q, .006)
DROP = [T.ell(f"dp{i}", (.030 + .012 * (i % 3),) * 3, (0, 0, -20), CREAM, c="noline", seg=16, rings=12) for i in range(16)]; [H(o, .006) for o in DROP]
BL = blob("blob", [((0, 0, 0), (.30, .12, .30), (0, 0, 0)), ((.22, 0, .12), (.16, .10, .15), (0, 0, 0)), ((-.20, 0, .16), (.17, .10, .16), (0, 0, 0)), ((.10, 0, -.24), (.16, .10, .18), (0, 0, 0)), ((-.16, 0, -.20), (.18, .10, .16), (0, 0, 0))], CREAM, .010, None); BL.visible_shadow = False
PATHC = [(-127, (.0, -7.4, 6.3), (.35, 6, 9.2), 47), (-104, (.0, -6.4, 5.2), (.30, 6, 7.0), 47), (-82, (.1, -4.9, 2.9), (.15, 2, 2.6), 46), (-60, (.10, -3.75, 1.50), (.05, 0, 1.32), 46), (-30, (.02, -3.35, 1.32), (.10, 0, 1.38), 47), (0, (.0, -3.20, 1.26), (.12, 0, 1.36), 47), (30, (.04, -3.12, 1.25), (.10, 0, 1.33), 47), (56, (.10, -2.75, 1.26), (.10, 0, 1.26), 46), (72, (.10, -2.30, 1.24), (.03, 0, 1.14), 45), (90, (.06, -2.12, 1.22), (.0, 0, 1.12), 45)]
HEADP = V((KX, KY, HEAD_C * .94)); P0 = V((-.04, -2.02, 1.545)); HOVER = lambda g: P0 + V((.045 * math.sin(g * .13), .0, .030 * math.sin(g * .21)))
PF = [(-127, (.05, -6.05, 7.05)), (-119, (.45, -3.6, 7.75)), (-106, (1.25, 1.2, 7.2)), (-92, (.6, 3.2, 4.9)), (-79, (-1.15, 1.9, 3.3)), (-68, (-.35, .9, 2.25)), (BONK, (KX + .02, KY - .02, HEADP.z + RZ + .075)), (-46, (KX + .16, -.10, 2.02)), (-32, (KX + .10, -.75, 2.02)), (-16, (.03, -1.55, 1.72)), (0, tuple(P0))]
FOVC = [47]; TURN = lambda g: ss((g + 126) / 15); SWAP = next(k / 10 for k in range(-1260, -1100) if TURN(k / 10) > .30)        # it turns over once in the air and comes round as the red disc
def disc(g):
    """place, direction of the open side, spin"""
    sp = g * .62
    if g < 0:
        p = path(g, PF); a = path(g - 1, PF); b = path(g + 1, PF); v = b - a; dn = V((-.9 * v.x * 2.0, -.35 + .0, -1)).normalized() if g < -70 else V((0, -.10, -1)); tl = ss((g + 40) / 34); w = bump(g, BONK + 4, 9); dn = dn.lerp(V((.16, .93, -.42)), tl) + V((.35 * w, 0, 0)); fl = TURN(g); dn = Matrix.Rotation(math.tau * fl, 3, V((1, .25, 0)).normalized()) @ dn if 0 < fl < 1 else dn; return p, dn, sp
    if g < 1e-6: g = 0
    fl = ss((g - 37) / 12); n = V((.16, .93, -.42)); m = V((.10, -.74, .66)); ax = V((1, .1, 0)).normalized(); q = Matrix.Rotation(-math.pi * .90 * fl, 3, ax) @ n; q = q.lerp(m, ss((g - 43) / 6)); q = q + V((.10 * math.sin((g - 49) * .7), 0, .08 * math.cos((g - 49) * .7))) * math.exp(-max(0, g - 49) / 5) * ss((g - 47) / 3)
    s = sp if g < 30 else 30 * .62 + .62 * (g - 30) * (1 - .5 * clamp((g - 30) / 20)) if g < 50 else 30 * .62 + .62 * 10
    gq = min(g, 57); e = ss((g - 6) / 34); P1 = cam_quad(1.42, FOVC[0])(.50 + .02 * math.sin(gq * .13), .235 + .012 * math.sin(gq * .21))
    if g <= 57: return mix(HOVER(g), P1, e), q, s
    u = clamp((g - 57) / (SPLAT - 57)); face = HEADP + V((-.01, -RY - .075, -.005)); p0 = P1; u2 = u ** 1.5; p = p0.lerp(face, u2) + V((0, 0, .26 * math.sin(math.pi * u))); n1 = Matrix.Rotation(-(math.pi / 2 + math.atan2(-m.y, m.z)) * ss(u / .85), 3, V((1, 0, 0))) @ V((m.x * (1 - ss(u)), m.y, m.z)); return p, n1, s
def anim(f):
    g = f - 1245 if f > 600 else f; w = math.sin(g * .33); [show(o, 0) for o in (*ST, *DROP)]; show(TIN.root, 0); glide(g, PATHC, .3, 9, (.1, 0, 1.1)); FOVC[0] = gpos(g, PATHC)[6]
    p, up, sp = disc(g); PIE.show_pie(g > 30)
    # ---- kid
    K.at(KX, KY, 0); bonk = ss((g - BONK) / 2) * math.exp(-max(0, g - BONK) / 7); wd = math.sin((g - BONK) * .9) * math.exp(-max(0, g - BONK) / 8) * (g > BONK)
    if g < BONK:                                             # strokes the dog, does not see it coming
        st = .035 * math.sin(g * .33); hd = V((DX + .175, DY - .19, DZ + .56 + st)); K.at(KX, KY + .06, -44); K.pose(g, "happy", armR=hd, armL=wpt(K, (.17, -.05, .58)), head_yaw=-.25, head_nod=.12, head_tilt=-.05 + .03 * w, lean=.07)
    elif g < 0 or g < SPLAT:
        t = ss((g - BONK) / 6); jy = ss((g - HAPPY) / 7); hopp = .10 * abs(math.sin((g - HAPPY) * .25)) * (HAPPY < g < HAPPY + 25); K.at(KX, KY + .06 * (1 - t), lerp(-44, 0, t), hopp); a, b = look_at(K, p); lo = [wpt(K, (.24, -.14, .80)), wpt(K, (-.24, -.14, .80))]; hi = [wpt(K, (.36, -.20, 1.20 + .035 * math.sin(g * .5))), wpt(K, (-.36, -.20, 1.20 + .035 * math.sin(g * .5 + 1.5)))]
        ct = ss((g - 52) / 6); fw = [mix(hi[i], wpt(K, (sx * .20, -.36, 1.03)), ct) for i, sx in enumerate((1, -1))]; ex = "shock" if g < BONK + 7 else "ck_awe" if g < HAPPY - 1 else "dl_joy" if g < 6 else "bs_want" if g < SHOW - 2 else "bs_drool" if g < 58 else "pt_scream"
        K.pose(g, ex, armL=mix(lo[0], hi[0], jy) if ct == 0 else fw[0], armR=mix(lo[1], hi[1], jy) if ct == 0 else fw[1], head_yaw=clamp(a, -.35, .35) * t, head_nod=clamp(b, -.35, .2) * t * .8 + .22 * bonk, head_tilt=.16 * wd, squash=1 - .14 * bonk, lean=.03, nb=True)
    else:
        q = bump(g, SPLAT + 1, 5); hold = ss((g - SLIP) / 5); ex = "ck_dizzy" if g < SLIP + 5 else "ip_lick" if g < LICK + 5 else "laugh"; hp = [wpt(K, (0, -.34, .775)) + V((sx * .243, .0, .012)) for sx in (1, -1)]; f0 = [wpt(K, (sx * .27, -.28, 1.04)) for sx in (1, -1)]; tk = .05 * math.sin(g * 1.1) * ss((g - LICK) / 3)
        K.pose(g, ex, armL=mix(f0[0], hp[0], hold), armR=mix(f0[1], hp[1], hold), head_tilt=.10 * ss((g - LICK) / 3) + tk, head_nod=-.18 * q, squash=1 - .08 * q, lean=.03 - .12 * q, nb=True)
    # ---- disc / pie
    TR_.off()
    if g >= SPLAT:
        s = ss((g - SLIP + 2) / 7); a = HEADP + V((-.01, -RY - .075 + .04 * bump(g, SPLAT, 3), -.005 - .05 * ss((g - SPLAT - 3) / 6))); b = wpt(K, (0, -.34, .775)); p = a.lerp(b, s) + V((0, -.10 * math.sin(math.pi * s), 0)); up = V((0, 1, 0)).lerp(V((0, -.30, 1)), s) if s < .5 or s > 0 else V((0, 1, 0)); up = Matrix.Rotation(-(math.pi / 2 + .29) * 0, 3, "X") @ up; PIE.show_pie(False)
    if g < 4: m = ss((g + 119) / 5); TR_.draw(g, lambda t: disc(t)[0], 6, .9 * (1 - ss((g + 12) / 10)) * (1 - bump(g, BONK, 5)) * m, f0=-119)
    PIE.put(p, up, sp, 1.)
    if g < SWAP: TIN.put(p, up, sp, 1.); show(PIE.root, 0)
    STEAM.up(g, p + V((0, -.02, .10)), .75, .40, .085, 34, ss((g - 46) / 8) * (1 - ss((g - 55) / 3)))
    [burst2(g, BONK, HEADP + V((0, -.05, .22)), .20, .46, .085, 15) if BONK < g < BONK + 18 else None]
    # ---- cream
    c = ss((g - SPLAT + .5) / 1.5); show(CE, c if g >= SPLAT else 0)
    for i, o in enumerate(DROP):
        t = g - SPLAT; r = random.Random(i + 3)
        if 0 < t < 24: a = math.tau * i / len(DROP) + r.uniform(-.2, .2); v = r.uniform(.030, .058); z = HEADP.z + math.sin(a) * (.16 + v * t) + .030 * t - .0042 * t * t; cx = abs(math.cos(a)) if -.95 < math.sin(a) < .75 else math.cos(a); o.location = (KX + cx * (.18 + v * t), -.26 - .016 * t, max(.03, z)); show(o, min(1, t / 2) * (1 - ss((t - 17) / 6)))
    # ---- dog
    j = ss((g - LICK + 5) / 6); hop = .12 * bump(g, BONK + 5, 6) + .07 * abs(math.sin(g * .28)) * (g > HAPPY and g < 34) ; lk = math.sin((g - LICK) * 1.05); D = V((KX, KY, 1.0)) if g < BONK else p; hh = clamp(math.atan2(D.x - DX, DY - D.y), -.95, .95) - D2(24); u2 = clamp((p.z - 1.0) * .30, -.1, .42)
    DG.pose(g, lerp(DX, DX + .235, j), lerp(DY, DY - .10, j), DZ, lerp(24, 62, j), hy=lerp(hh * .75, .28, j), nod=lerp(.30 if g < BONK else .28 - u2, -.02 + .16 * lk * (g > LICK), j), tilt=lerp(.10 * math.sin(g * .13), .16, j), look=(.4, .6 if g > BONK else .2), tongue=True, hop=hop + .05 * math.sin(math.pi * j), wag=1.3)
    if j > 0: DG.tg.scale = (1.25, 1.2, 1 + .9 * j + .5 * lk * j); DG.tg.rotation_euler = (-1.1 * j, 0, 0)
    else: DG.tg.rotation_euler = (0, 0, 0)
    # ---- a blob of cream flies into the lens
    u = clamp((g - 77) / 8); show(BL, 0)
    if g > 77: M = cam.matrix_world; a = HEADP + V((.12, -.25, .10)); b = M @ V((0, .02, -.36)); q = a.lerp(b, u ** 1.4) + V((0, 0, .16 * math.sin(math.pi * u))); BL.location = q; BL.rotation_euler = (M.to_euler().x - math.pi / 2, .9 * u, 0); show(BL, .16 + 1.75 * u ** 2.2)
def burst2(f, t0, c, r0, r1, s, life):
    for i, o in enumerate(ST): u = (f - t0 - i % 3) / life; a = math.pi * (.02 + .96 * i / (len(ST) - 1)); q = r0 + (r1 - r0) * eo(max(0, u), 2); o.location = V(c) + V((q * math.cos(a), -.02, q * math.sin(a))); o.rotation_euler = (0, u * 1.2 + i, 0); show(o, s * math.sin(math.pi * clamp(u))) if 0 < u < 1 else None
if __name__ == "__main__": run2(anim)
