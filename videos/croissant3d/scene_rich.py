# Vienna 1848 and the last three words. 1162-1425 "And Zang? He went home, started a newspaper and got very RICH. So the moon is Austrian. The crunch is French. And the crumbs... Those are yours."
# 1162 begins behind a sheet of newspaper (scene_dough ends in it), 1425 ends inside a blue pigeon that flies into the lens (scene_paris 1426 begins there).
import os; os.environ["BLIGHT"] = "riches"
from crkit import *; from crkit import _em, _hull, _cyl
HOME, NEWS, RICH, HATM, CRUN, CRUMBS, YOURS = 1186, 1212, 1256, 1302, 1345, 1374, 1403; PX = 30.; N_SH = 34
def page(seed):
    """printed page: only grey lines and little pictures, no words"""
    def fn(d, S):
        w, h = S; R = random.Random(seed); d.rectangle((0, 0, w, h), fill="#fffaf0"); d.rectangle((40, 40, w - 40, 118), fill="#3a3048"); d.rectangle((40, 140, w - 40, 150), fill="#3a3048")
        for c in range(2):
            x = 40 + 270 * c; y = 180; pic = R.randrange(3)
            for r in range(5):
                if r == pic:
                    d.rectangle((x, y, x + 250, y + 130), fill=("#ffd98a", "#a8d8f0", "#ffc0b0")[(seed + c) % 3], outline="#3a3048", width=6)
                    k = (seed + c) % 3
                    if k == 0: d.chord((x + 60, y + 25, x + 190, y + 165), 180, 360, fill="#e08a30", outline="#3a3048", width=6)
                    elif k == 1: d.polygon([(x + 30, y + 118), (x + 100, y + 30), (x + 150, y + 90), (x + 185, y + 55), (x + 225, y + 118)], fill="#ffffff", outline="#3a3048", width=5)
                    else: d.ellipse((x + 85, y + 25, x + 165, y + 105), fill="#fff6c0", outline="#3a3048", width=6)
                    y += 150
                else:
                    for j in range(4): d.rectangle((x, y, x + (250 if j < 3 else 150), y + 13), fill="#a8a0b4"); y += 28
                    y += 14
    return tex(f"cr_page{seed}", (600, 840), fn)
PG_ = [tn(f"cr_pgm{i}", "#ffffff", tex=page(i)) for i in range(4)]; PSIDE = mk("papside", "#fff4e0", shade=(.78, .70, .84))
# ---------------- Vienna: square, houses, the printing press
floor("cob", -12, 12, -8, 12, tn("cob", "#ffffff", tex=tex("cr_cob", (1024, 1024), cobble)), 2.4)
for i, (x, y, yaw, w, fl, pal, sh, aw) in enumerate(((-3.3, 4.6, 0, 3.3, 3, 1, 1, None), (0, 4.9, 0, 3.3, 3, 4, 2, ("#ffb52e", "#fff4dc")), (3.3, 4.6, 0, 3.3, 3, 2, 3, ("#e8324a", "#fff4dc")), (-5.4, 2.0, 90, 3.6, 3, 3, 0, None), (5.4, 2.0, -90, 3.6, 3, 5, 4, None))): paris(f"V{i}", x, y, yaw, w, fl, pal, sh, aw, i + 30)
CL = [cloudc(f"c{i}", p, k) for i, (p, k) in enumerate((((-13, 60, 27), 4.4), ((4, 62, 31), 4.), ((17, 60, 24), 4.4)))]
PR = _em("pr"); PR.location = (1.42, 1.55, 0); PR.rotation_euler = (0, 0, D2(-16)); GRNP = mk("press", "#2f8f6a", shade=(.56, .50, .76), gloss=.4)
[ib(f"prl{a}", .14, .5, 2.0, (a * .62, 0, 1.0), GRNP, .02, .011, PR) for a in (-1, 1)]; ib("prt", 1.5, .56, .20, (0, 0, 2.06), GRNP, .03, .011, PR); ib("prb", 1.2, 1.0, .12, (0, -.10, .72), WOODL, .01, .010, PR); ib("prp", 1.0, .72, .10, (0, -.08, 1.08), IRON, .01, .010, PR); q = bpy.data.objects["prp"]; PLT = q; SCR = lth("prs", [(0, 0), (.055, 0), (.055, .92), (0, .92)], GOLD, (0, -.02, 1.13), .008, PR); 
import crkit as _K; _K.grab("trafficlight/scene_london.py", "sm", "par"); WHL, _ = _K.wheel("prw", .42, PR, (.80, 0, 1.45), "#ffc22e", 8)
# the pile of newspapers: a neat stack and loose sheets that keep arriving
HS = .040; PILE = []
for i in range(N_SH):
    R = random.Random(i + 3); w, d = lerp(1.9, .86, i / N_SH) * R.uniform(.96, 1.04), lerp(1.30, .74, i / N_SH) * R.uniform(.96, 1.04); e = _em(f"pi{i}"); o = ib(f"pib{i}", w, d, HS + .006, (0, 0, HS / 2), PSIDE, .008, .007, e); g = T.mesh_obj(f"pit{i}", T.bm_box(w * .94, d * .94, .006), PG_[i % 4], "noline"); g.parent = e; g.location = (0, 0, HS + .004); u = g.data.uv_layers[0] if g.data.uv_layers else g.data.uv_layers.new(name="UVMap")
    for l in g.data.loops: v = g.data.vertices[l.vertex_index].co; u.data[l.index].uv = (v.y / (d * .94) + .5, v.x / (w * .94) + .5)
    PILE.append((e, R.uniform(-.05, .05), R.uniform(-.04, .04), R.uniform(-.14, .14)))
TOPZ = .02 + HS * N_SH; CO = [coin(f"cn{i}") for i in range(64)]; BIGC = coin("bgc")
FLY = [Sheet(f"fs{i}", page(i % 4), .52, .72, 8, 10) for i in range(9)]
CASE = _em("case"); ib("cs1", .40, .16, .28, (0, 0, -.16), mk("trunk", "#b8622e", shade=(.6, .46, .64)), .03, .009, CASE); [ib(f"cs2{a}", .045, .175, .29, (a * .12, 0, -.16), GOLD, .01, .005, CASE) for a in (-1, 1)]; A(CASE, tubeobj("cs3", [V((-.07, 0, -.02)), V((-.05, 0, .02)), V((.05, 0, .02)), V((.07, 0, -.02))], .012, WOODD, 0), .005)
# ---------------- Paris roofs at x = 30: a parapet where moon, croissant and pigeons sit
ib("par", 9, .62, .16, (PX, 0, .92), STONE, .02, .012); ib("par2", 9, .46, 1.0, (PX, .02, .36), STONE2, .02, .012); [ib(f"parb{i}", .5, .05, .46, (PX - 2.1 + .84 * i, -.215, .40), STONE, .02, .008) for i in range(6)]; ib("led", 9, .95, .14, (PX, -.42, -.13), STONE, .02, .012); ib("led2", 9, .6, 1.0, (PX, -.30, -.68), STONE2, .02, .012)
for i, (x, y, z, w, pal) in enumerate(((-2.6, 5, -5.4, 3.3, 1), (.75, 5.6, -5.9, 3.3, 3), (4.1, 5, -5.2, 3.3, 5), (-4.6, 9, -4.4, 3.4, 4), (-1.2, 9.5, -4.9, 3.4, 0), (2.3, 9.2, -4.3, 3.4, 2), (5.7, 9.4, -4.7, 3.4, 1))): h = paris(f"R{i}", PX + x, y, 0, w, 3, pal, None, None, i + 50, lit=.5); h.location.z = z
CL2 = [cloudc(f"d{i}", p, k) for i, (p, k) in enumerate((((PX - 11, 60, 17), 4.4), ((PX + 9, 62, 21), 4.2), ((PX - 1, 62, 29), 3.8)))]
finish_uv()
Z = zang(); top_hat(Z.ch, "#2f3f7a", "#ffc23a"); ST = stars(9, "st"); PF = puffs("pf", 7, "#fff6e2")
M = Cres("moon", "moon", 5, False); AH, FE = alpine("alpn", .92); CR = Cres("cro"); MU = curl(CR); BR = beret3("brt", .98); KW, KB = kip("kw", .36, "cro", False), bitten("kb", .36, "cro", .12)
PGN = [Pigeon(f"pg{i}", c, nk, i + 2) for i, (c, nk) in enumerate((("#8f9ed8", True), ("#b8a8e0", True), ("#7fa0e8", False), ("#9fc0d8", True), ("#c8b0c8", True)))]; PGP = [(-.66, -.52, 18), (-.30, -.62, 8), (.02, -.50, 0), (.36, -.62, -10), (.70, -.52, -18)]; CB = [crumb(f"cb_{i}", i, .017 + .006 * (i % 4)) for i in range(60)]
KC = [(1161, (.0, -3.3, 1.42), (.0, 1.0, 1.15), 45), (1172, (-.15, -3.5, 1.42), (-.10, 1.0, 1.16), 46), (1186, (-.10, -3.7, 1.42), (.10, 1.0, 1.30), 47), (1204, (.30, -4.2, 1.45), (.25, 1.0, 1.52), 47), (1226, (.10, -4.0, 1.75), (.12, 1.0, 1.85), 46), (1244, (-.25, -3.3, 2.15), (.0, .7, 2.12), 45), (1260, (-.05, -3.0, 2.20), (.0, .7, 2.16), 45), (1270, (.05, -2.9, 2.25), (.0, .7, 2.22), 44), (1277, (.0, -2.8, 2.35), (.0, .7, 2.30), 44)]
KD = [(1278, (PX - .02, -4.0, 1.66), (PX - .02, .4, 1.66), 44), (1290, (PX - .07, -3.9, 1.56), (PX - .05, .4, 1.54), 44), (1303, (PX - .14, -3.7, 1.50), (PX - .07, .4, 1.46), 43), (1326, (PX + .06, -3.6, 1.46), (PX - .02, .4, 1.40), 43), (1346, (PX + .14, -3.45, 1.42), (PX + .02, .4, 1.36), 43), (1362, (PX + .10, -3.4, 1.24), (PX + .02, .3, 1.08), 44), (1376, (PX + .05, -3.35, .76), (PX + .02, -.2, .34), 44), (1390, (PX - .05, -3.2, .62), (PX + .02, -.3, .18), 42), (1406, (PX - .02, -2.9, .54), (PX + .02, -.3, .16), 41), (1425, (PX, -2.6, .50), (PX, -.3, .16), 41), (1426, (PX, -2.6, .50), (PX, -.3, .16), 41)]
KICKS += [(NEWS, .3), (RICH, .7), (HATM, .4), (CRUN, .8), (YOURS, .3)]
def stack(f):
    """number of sheets that lie on the pile, rising smoothly"""
    return 2 + (N_SH - 2) * ss((f - 1192) / 48)
def anim(f):
    C.ARM_L = .27; g = lambda t, w=5: bump(f, t, w); [show(q, 0) for q in ST]; nopuff(PF); V1 = f < 1278
    for i, c in enumerate(CL): c.location.x = (-13, 4, 17)[i] + .012 * f - 14
    # ---- Vienna
    n = stack(f); top = .02 + HS * min(N_SH, n + ss((f - 1189) / 4))
    for i, (e, dx, dy, a) in enumerate(PILE):
        t = clamp(n - i) if i >= 2 else 1.; on(e, V1 and n > i); sd = 1 if i % 2 else -1; q = 1 - eo(t, 2); e.location = (dx + 1.5 * q * sd, .25 + dy + .35 * q, .02 + HS * i); e.rotation_euler = (0, 0, a + .6 * q); e.scale = (min(1, t * 5 + .02),) * 3      # slides in under his soles
    # press works: platen up and down, wheel turns, sheets fly out in an arc over to the pile
    ph = (f - 1186) * .42; dn = max(0, math.sin(ph)) * .20 * ss((f - 1186) / 8); PLT.location.z = 1.08 - dn; SCR.location.z = 1.13 - dn; WHL.rotation_euler = (0, ph, 0)
    for i, q in enumerate(FLY):
        per = 27; s = (f - 1190 - i * 3) % per; cyc = (f - 1190 - i * 3) // per; lf = s / 24; act = V1 and f >= 1190 + i * 3 and f - s < 1240 and lf < 1
        if not act: q.shape(lambda u, v: V((0, 0, -20)), False); continue
        sd = 1 if i % 2 else -1; a = V((1.30, 1.15, .98)); b = V((sd * .70, .35, top - .06)); hgt = 1.0 + .16 * (i % 4); c = a.lerp(b, lf) + V((.65 * sd * math.sin(math.pi * lf) * (1 if sd > 0 else 1.5), (1.0 if sd > 0 else .6) * math.sin(math.pi * lf), hgt * 4 * lf * (1 - lf))); gw = min(1, lf * 6) * min(1, (1 - lf) * 6 + .3); R = Euler((.9 * math.sin(lf * 7 + i), .8 * math.cos(lf * 6 + i * 2), lf * 4 + i)).to_matrix()
        R = Euler((lerp(.9 * math.sin(lf * 7 + i), 0, ss((lf - .8) / .2)), lerp(.8 * math.cos(lf * 6 + i * 2), 0, ss((lf - .8) / .2)), lf * 4 + i)).to_matrix(); q.shape(lambda u, v: c + R @ V(((u - .5) * .52 * gw, (.5 - v) * .72 * gw, .06 * math.sin(u * 5 + f * .5 + i) * gw)), True)
    # Zang comes home with his suitcase, steps on his first papers, rides up on the growing pile
    if V1:
        if f < 1188: ZG.go(Z, f, 0, 0, z=.10 * ss((f - 1181) / 5), expr=pick(f, "smile", (1182, "happy")), head_yaw=-.75 * (1 - ss((f - 1181) / 6)), armR=(-.23, -.05, .50) if f < 1186 else None, armL=(.25, -.10, .60 + .42 * ss((f - 1164) / 5) * (1 - ss((f - 1178) / 6))))
        else:
            wv = ss((f - 1194) / 6); rc = ss((f - RICH + 8) / 7); tp = V((0, .25, top)); hd = .30 + .06 * math.sin(f * .45)
            aR = V((-.24, .16, top + .52)).lerp(V((-.34, .14, top + 1.02 + .05 * math.sin(f * .42))), wv); aL = V((.24, .16, top + .52)).lerp(V((.25, .02, top + .58)), wv).lerp(V((.42, .16, top + 1.06 + .05 * math.cos(f * .42))), rc)
            Z.at(0, .25, 4 * math.sin(f * .07), top).pose(f, pick(f, "happy", (1198, "tn_glad"), (NEWS, "dl_joy"), (1228, "smug"), (1244, "ck_awe"), (RICH - 1, "dl_joy")), armL=aL, armR=aR, bob=.02 * abs(math.sin(f * .30)) + .04 * g(RICH, 6), look=0, lean=.03 * math.sin(f * .11), head_nod=-.10 * bump(f, 1246, 6))
        bpy.context.view_layer.update(); h = Z.ch.hand_world("R")
        if f < 1186: CASE.location = h + V((0, 0, -.01)); CASE.rotation_euler = (.0, .06 * math.sin(f * .7), .3)
        else: s = ss((f - 1186) / 8); CASE.location = CS0.lerp(V((-.74, -.50, .305)), s) + V((0, 0, .12 * 4 * s * (1 - s))); CASE.rotation_euler = (0, 0, .3)
        on(CASE, True); PP.shape(lambda u, v: h + V(((u - .5) * .40, -.052 + .010 * math.sin(u * 4 + f * .3), .28 - (v) * .50 + .10)), f >= 1200)
    else: Z.hide(); on(CASE, False); PP.shape(lambda u, v: V((0, 0, -20)), False)
    # rain of coins; they stay lying on the steps of the pile and on the ground
    for i, o in enumerate(CO):
        R = random.Random(i * 5 + 2); t0 = 1240 + .42 * i; a = R.uniform(0, TAU); rr = R.uniform(.34, 1.25); x, y = rr * math.cos(a) * 1.0, .25 + rr * .62 * math.sin(a) - .10
        # height of the pile at that place: the wider sheets lie lower
        lv = 0
        if abs(x) < .46 and y < .55: x = math.copysign(.46 + .5 * abs(x), x)
        for j in range(N_SH - 1, -1, -1):
            if abs(x) < lerp(1.9, .86, j / N_SH) / 2 - .05 and abs(y - .25) < lerp(1.30, .74, j / N_SH) / 2 - .05: lv = j + 1; break
        zf = .045 + HS * lv; t = f - t0
        T_ = (-.05 + math.sqrt(.0025 + 2 * .013 * (TOPZ + 2.2 - zf))) / .013
        z = TOPZ + 2.2 - .05 * t - .0065 * t * t; on(o, V1 and t > 0)
        if t < T_: o.location = (x, y, z); o.rotation_euler = (t * .35 + i, i, t * .22)
        else: b = t - T_; k = math.exp(-b / 4) * abs(math.sin(b * .8)); o.location = (x, y, zf + .14 * k + .012 * (i % 3)); o.rotation_euler = (math.pi / 2 + .5 * k + .10 * ((i % 5) - 2), 0, i)
        o.scale = (1.5,) * 3
    if 1255 < f < 1275: burst(ST, f, RICH, (0, -.10, TOPZ + .02), .56, .80, .06, 14)
    # one coin spins into the lens and covers the change of place
    bc = 1264 < f < 1292; on(BIGC, bc)
    # ---- roofs of Paris
    P_ = f >= 1278
    if P_:
        mz = lerp(2.9, 1.40, eo(clamp((f - 1277) / 14), 2.2)) + .012 * math.sin(f * .1); mx = PX - .26 - .06 * ss((f - 1322) / 8); jp = g(HATM + 1, 4.5)
        M.pose(f, mx, .06, mz, 4, pick(f, "smile", (1288, "ck_awe"), (HATM, "ck_strain"), (HATM + 4, "tn_glad"), (1316, "smug"), (1330, "bs_huh"), (CRUN, "shock"), (1354, "laugh"), (1368, "pt_huh")), sq=1 - .12 * jp + .06 * g(HATM + 7, 4), tilt=.06 * math.sin(f * .07), k=.84, look=pick(f, 0, (1322, 1), (1370, 0)))
        hx = M.w((-.19, .0, .475)); s = HATM - f; HK = .74
        if s > 0: AH.matrix_world = Matrix.Translation(hx + V((.03 * math.sin(s * .4), 0, .06 * s + .002 * s * s))) @ Euler((0, .12 * math.sin(s * .5) - .36, .08 * s)).to_matrix().to_4x4() @ Matrix.Scale(HK, 4)
        else: s = -s; w = math.exp(-s / 6) * math.cos(s * .9); AH.matrix_world = Matrix.Translation(hx) @ Euler((0, -.36 + .08 * w + M.b.rotation_euler.y, 0)).to_matrix().to_4x4() @ Matrix.Scale(HK, 4); FE.rotation_euler = (.18, .30 + .5 * w, -.2)
        on(AH, f > 1280); burst(ST, f, HATM, hx + V((0, -.12, .16)), .20, .38, .042, 13) if f < 1320 else burst(ST, f, CRUN, (PX + .40, -.25, 1.72), .22, .42, .042, 12)
        # croissant with beret hops in from the right, holds a piece, takes a loud bite
        u = clamp((f - 1316) / 12); cx_ = lerp(PX + 1.5, PX + .42, u); hp = .22 * 4 * u * (1 - u); bt = f - CRUN; up = ss((bt + 12) / 7); dw = ss((bt - 12) / 8); K = .62; lg = CR.LEG
        hold_ = V((-.02, -.40, lg + .10)).lerp(V((-.16, -.40, lg + .165)), up).lerp(V((-.02, -.42, lg + .02)), dw)
        CR.pose(f, cx_, -.02, 1.004 + hp, -6, pick(f, "happy", (1334, "bs_gape"), (CRUN, "ck_strain"), (CRUN + 5, "cc_munch"), (CRUN + 22, "tn_glad")), tuple(hold_ + V((.21, .02, 0))), tuple(hold_ + V((-.21, .02, 0))), None, 1 - .14 * g(1329, 4) - .08 * g(CRUN, 4) + .06 * g(CRUN + 6, 4), .03 * math.sin(f * .2), .05 * g(CRUN - 3, 4), 0, k=K, look=pick(f, 0, (CRUN + 24, -1)), nb=True)
        CR.wear(BR, 1.); [on(q, f >= 1314) for q in (CR.root, BR)]
        for q in (KW, KB): q.location = CR.root.matrix_world @ hold_; q.scale = (K,) * 3; q.rotation_euler = (.1, .1, D2(-6))
        on(KW, f >= 1314 and bt < 0); on(KB, bt >= 0)
        # pigeons down on the ledge
        for i, (p, (x, y, yw)) in enumerate(zip(PGN, PGP)):
            t = f - 1378 - 2 * i; w_ = f * .25 + i * 1.9; nt = f - YOURS; lk = 1 - ss((nt + 4 - i) / 5); hop = .05 * abs(math.sin(w_)) * (1 - ss((nt + 6) / 5)); fk = dict(head=.35 * math.sin(w_ * .5) * lk, tilt=.18 * math.sin(w_ * .7) * lk + .16 * (i % 2 * 2 - 1) * (1 - lk), look=(.6 * math.sin(w_ * .5) * lk, 1. * lk), jaw=max(0, math.sin(w_ * 1.7)) * lk, flap=.5 * max(0, math.sin(w_)) * lk)
            if i == 2 and f >= 1410:
                s = clamp((f - 1410) / 15); a = V((PX + x, y, -.058)); cm = V((PX, -2.6, .50)); e_ = ss(s); tgt = cm + V((0, .30, -.02)); q = a.lerp(tgt - Euler((-.10, 0, 0)).to_matrix() @ V((0, -.02, .165)) * lerp(1, 1.9, e_), s ** 1.5) + V((0, 0, .16 * math.sin(math.pi * s) * (1 - s))); p.pose(f, q.x, q.y, 0, q.z, flap=.55 + .55 * math.sin(f * 1.5), look=(0, 0), k=lerp(1, 1.9, e_), jaw=.6)
            else: p.pose(f, PX + x, y, yw, -.058, hop=hop, k=1.12 if i != 2 else 1., **fk)
        # crumbs fall from the bite down to the birds
        for i, o in enumerate(CB):
            R = random.Random(i * 3 + 1); a = R.uniform(0, TAU); v = R.random()
            if i < 22: fly(o, bt - i % 3, (PX + .30 + .03 * math.cos(a), -.30, 1.22), (-.004 - .024 * v, -.006 - .010 * v, .010 + .034 * R.random()), .0036, None, (.2 + .2 * v, .3, .15), .95, 40)
            else: j = i - 22; t0 = 1372 + .9 * j; x = PX - .78 + 1.56 * ((j * .7549) % 1); fly(o, f - t0, (x, -.66 - .26 * ((j * .5698) % 1), 1.55), (.0, 0, -.012), .0040, -.045, (.2 + .2 * v, .3, .15), 1.05, 90)
    else:
        M.hide(); CR.hide(); [on(q, False) for q in (AH, BR, KW, KB)]; [show(o, 0) for o in CB]; [setattr(p.root, "location", (PX, 0, -40)) for p in PGN]
    camk(f, KC if V1 else KD, 8 if V1 else 7, V((0, .1, 1.9)) if V1 else V((PX, 0, 1.3)) if f < 1368 else V((PX, -.5, .2)))
    bpy.context.view_layer.update(); H_ = cam.data.angle_y
    # sheet of paper over the lens at the start, coin over the lens at the change of place
    if f < 1174:
        d_ = .42; h_ = 2 * d_ * math.tan(H_ / 2); w_ = h_ * 9 / 16; M_ = cam.matrix_world; u = ss((f - 1161) / 12); cxx = lerp(0, -2.0, u); cyy = lerp(0, .5, u); an = lerp(0, .8, u); sc_ = lerp(1.75, .9, u); c_ = .20 * u
        def fn(a, b): x, y = (a - .5) * w_ * sc_ * 1.02, (.5 - b) * h_ * sc_ * .92; return M_ @ V((x * math.cos(an) - y * math.sin(an) + cxx * w_, x * math.sin(an) + y * math.cos(an) + cyy * h_, -d_ - c_ * .30 * math.sin(a * 5 + f * .7)))
        PAP.shape(fn, True)
    else: PAP.shape(lambda a, b: V((0, 0, -20)), False)
    if bc:
        u = (f - 1277.5) / 13; d_ = .5; h_ = 2 * d_ * math.tan(H_ / 2); w_ = h_ * 9 / 16; s_ = 1 - abs(u) ** 1.5; BIGC.location = cam.matrix_world @ V((.35 * u * w_, -1.75 * abs(u) ** 1.3 * math.copysign(1, u) * h_ * .62, -d_)); BIGC.rotation_euler = (Matrix.Rotation(u * 2.6, 3, "X")).to_euler(); r = lerp(.10, h_ * .66, ss(1 - abs(u) * 1.02 + .12)) / .052; BIGC.scale = (r,) * 3
ZG = Go([(-2.3, .62), (-.9, .46), (0, .25)], 1155, 1187, .33, .12); PP = Sheet("pp", page(1), .40, .5, 8, 10); PAP = Sheet("pap", page(7), .8, 1.12)
ZG.go(Z, 1185, 0, 0, z=.10, armR=(-.23, -.05, .50)); bpy.context.view_layer.update(); CS0 = Z.ch.hand_world("R").copy()
run2(anim)
