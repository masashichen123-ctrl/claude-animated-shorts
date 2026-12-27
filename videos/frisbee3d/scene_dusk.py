# The bakery's last evening. 993-1117 "Not long after, the bakery closed. The pies were gone. But the name (still flies!)"
import os; os.environ["BLIGHT"] = "dusk"
from bakery_set import *; from bakery_set import _em, _hull, _cyl, _add
HANG, OFF, LIFT = 1016, 1038, 1103
# hat hook on the wall, pull cord of the lamp, a cold tray, one last tin on the window sill
HK = V((1.46, YB - .115, 1.60)); hb("hkb", .17, .04, .17, (HK.x, YB - .02, HK.z), OAKL, .012, .008); hrod("hk1", V((HK.x, YB - .03, HK.z)), HK, .014, IRN, .006); q = T.ell("hk2", (.026,) * 3, HK, IRN, c="noline", seg=14, rings=10); H(q, .006)
LX, LY_ = 1.05, .95; CORD = Tube("cord", 6, .006, INKM, .0001, 6); CB = T.ell("cob", (.024, .024, .034), (0, 0, 0), mt("dk_cb", "#ffd23f"), c="noline", seg=14, rings=10); H(CB, .006)
ib("trd", .60, .50, .03, (-1.15, .16, TBZ - .008), STLD, .008, .007); lth("pin", [(0, -.20), (.018, -.20), (.022, -.145), (.034, -.14), (.034, .14), (.022, .145), (.018, .20), (0, .20)], CRM, (.36, .06, TBZ + .050), .007, seg=20, rot=(0, math.pi / 2, .3))
# cobweb in the empty shelf, crumbs, a mouse with the very last crumb
WEBM = flatm("web", "#e8dcff", 1., .8); CX, CZ = SX1 - .05, SHZ[2] - .035; WB = [V((CX - .40 * math.sin(a), YB - .10, CZ - .36 * math.cos(a))) for a in (.12, .55, .98, 1.42)]
[tubeobj(f"web{i}", [V((CX, YB - .10, CZ)), p], .005, WEBM, 0) for i, p in enumerate(WB)]; [tubeobj(f"wec{j}", [V((CX, YB - .10, CZ)).lerp(p, u) for p in WB], .0045, WEBM, 0) for j, u in enumerate((.4, .68, .94))]
MS = _em("mouse"); MG, MP = mt("ms_g", "#b9a8d8"), mt("ms_p", "#ff9fb8"); q = blob("msb", [((0, 0, .062), (.052, .060, .064), (0, 0, 0)), ((-.030, -.030, .012), (.022, .034, .014), (0, 0, 0)), ((.030, -.030, .012), (.022, .034, .014), (0, 0, 0))], MG, .006, MS); MH = _em("msh"); MH.parent = MS; MH.location = (0, -.012, .135)
q = lathe("mhd", [(.0, -.052), (.030, -.046), (.050, -.018), (.052, .010), (.036, .040), (.014, .064), (0, .068)], MG, "noline", 28, smooth=True); q.rotation_euler = (math.pi / 2, 0, 0); A(MH, q, .006); q = T.ell("mhn", (.012,) * 3, (0, -.070, .004), MP, c="noline", seg=12, rings=8); A(MH, q, .004)
for s in (-1, 1):
    q = T.ell(f"mhe{s}", (.034, .012, .036), (s * .048, .010, .050), MG, c="noline", seg=22, rings=14); A(MH, q, .006); q = T.ell(f"mhi{s}", (.022, .008, .024), (s * .048, .000, .050), MP, c="noline", seg=18, rings=10); q.parent = MH; q = T.ell(f"mhw{s}", (.0135, .009, .016), (s * .021, -.041, .020), flatm("bdey2", "#ffffff"), c="noline", seg=14, rings=10); A(MH, q, .003); q = T.ell(f"mhp{s}", (.007, .005, .009), (s * .020, -.050, .020), INKM, c="noline", seg=12, rings=8); q.parent = MH
TAIL = Tube("mtl", 10, .007, MP, .004, 8); PAW = [T.ell(f"mpw{s}", (.012,) * 3, (0, 0, 0), MP, c="noline", seg=12, rings=8) for s in (-1, 1)]; [A(MS, q, .004) for q in PAW]; CR_ = T.ell("mcr", (.022, .016, .016), (0, 0, 0), CRU, c="noline", seg=12, rings=8); A(MS, CR_, .005)
CRMB = [T.ell(f"cr{i}", (.010 + .004 * (i % 3), .009, .007), (SX0 + .35 + .23 * i, YB - .34 + .05 * (i % 3), SHZ[1 if i % 2 else 0] + .036), CRU, c="noline", seg=10, rings=6) for i in range(9)]; [H(o, .003) for o in CRMB]
finish_uv()
B = baker(); TT = Disc("tt", "tin"); TRL = Trail("trl"); LEAVES = []
for i in range(9): o = prism2(f"lf{i}", [(0, -.050), (.026, -.015), (.024, .018), (0, .052), (-.024, .018), (-.026, -.015)], -.004, .004, mt("dl" + str(i % 3), ("#ff9a3a", "#ffd23f", "#e2553d")[i % 3]), None, .004); LEAVES.append(o)
DM = T.flat("fb_dim", "#1c1458", 1., .30); DIM = T.mesh_obj("dim", T.bm_box(1, 1, 1) if hasattr(T, "bm_box") else bmesh.new(), DM, "noline", smooth=False) if False else box("dim", 1, 1, .0005, (0, 0, 0), DM); DIM.visible_shadow = False; DFAC = next(n for n in DM.node_tree.nodes if n.bl_idname == "ShaderNodeMixShader").inputs[0]
RELP, RELU = V((.0174 - .043, .4473 - .089, -1.4789 + .283)), V((-.02, -.855, .52)); SILL = V((2.68, YB - .26, WZ0 + .062))
KN = [(993, (.62, -2.55, 1.36), (.62, 1.4, 1.17), 46), (1012, (1.12, -1.35, 1.44), (1.22, 1.9, 1.36), 46), (1026, (1.14, -1.75, 1.43), (1.18, 1.8, 1.30), 47), (1039, (.98, -2.15, 1.42), (.98, 1.8, 1.24), 47), (1047, (.60, -1.95, 1.44), (.50, 2.0, 1.30), 47), (1056, (-.12, -1.35, 1.49), (-.34, 2.3, 1.42), 46), (1066, (-.36, -.45, 1.62), (-.45, 2.5, 1.58), 46), (1080, (-.04, -.06, 1.66), (.02, 2.5, 1.60), 46), (1092, (1.60, -.30, 1.58), (1.95, 2.5, 1.46), 46), (1102, (2.46, -.12, 1.42), (2.66, 2.6, 1.34), 46), (1111, (2.58, .10, 1.36), (2.74, 3.4, 1.95), 47), (1118, (2.62, .28, 1.36), (2.78, 4.0, 2.52), 47)]
TK_ = [(LIFT, SILL), (1108, SILL + V((.02, -.16, .28))), (1113, V((2.66, 1.90, 1.98)))]
def camp(f): M = gpos(f, KN); return V(M[:3]), V(M[3:6])
def anim(f):
    glide(f, KN, .25 * math.sin(f * .05) * (1 - ss((f - 1105) / 10)), 9, (0, .8, 1.)); w = math.sin(f * .3); wind = ss((f - 1088) / 7); gust = wind * (.55 + .30 * math.sin(f * .62) + .25 * ss((f - 1099) / 5)); [c.set(f, .04 + gust) for c in CUR]
    on = f < OFF; TRL.off()
    # ---- lamps: one goes out at the pull of the cord, once
    for l in LMPS:
        for o in l.children:
            if o.name.endswith("g"): tagv(o, on)
            if o.name.startswith("la") and o.name.endswith("b"): o.data.materials[0] = flatm("bulbw", "#fffbe0", 1.6) if on else tn("dk_bulb", "#b8a8d8")
    DFAC.default_value = .30 * ss((f - OFF + 1) / 2); M = cam.matrix_world; d = .16; DIM.matrix_world = M @ Matrix.Translation((0, 0, -d)) @ Matrix.Diagonal((.4, .4, 1, 1)); tagv(DIM, f >= OFF)
    # ---- the baker hangs up his cap, puts out the light, goes
    x0, y0, x1, y1, x2, y2 = .42, 1.45, 1.30, 2.02, 1.40, 1.12; a1 = ss((f - 991) / 16); a2 = ss((f - 1021) / 9); a3 = clamp((f - 1043) / 24); a3 = .75 * a3 + .25 * ss(a3)
    x, y = lerp(lerp(lerp(x0, x1, a1), x2, a2), -2.3, a3), lerp(lerp(lerp(y0, y1, a1), y2, a2), 1.30, a3); yw = lerp(58, 138, ss((f - 1004) / 5)); yw = lerp(yw, 6, ss((f - 1020) / 7)); yw = lerp(yw, -68, ss((f - 1041) / 6)); m = max(pulse(f, 985, 1007, 3), .8 * pulse(f, 1021, 1030, 2), ss((f - 1042) / 3)); d_ = 1.04 * a1 + .6 * a2 + 3.5 * a3
    B.at(x, y, yw); tagv(B.ch.root, f < 1068); lo = [wpt(B, (sx * .185, -.08, .56 + .02 * w)) for sx in (1, -1)]; tk = ss((f - 1000) / 5); hg = ss((f - HANG + 7) / 7); rl = ss((f - HANG - 1) / 6)
    mh = B.ch.head
    bpy.context.view_layer.update()
    # the cap: on the head, in his hands, on the hook
    HOOKP = V((HK.x, HK.y - .055, HK.z - .10)); hold = wpt(B, (0, -.34, 1.14)); pl = ss((f - OFF + 8) / 6) * (1 - ss((f - OFF - 2) / 5)); cy = .07 * bump(f, OFF - 2, 5); cobp = V((LX, LY_, 1.27 - cy)); kd = pl * 0
    topc = V((LX, LY_, 2.42)); CORD.set([topc.lerp(cobp + V((0, 0, .03)), i / 5) + V((.012 * math.sin(f * .7) * math.sin(math.pi * i / 5) * (1 if OFF < f < OFF + 25 else .2), 0, 0)) for i in range(6)]); CB.location = cobp
    capp = mix(hold, HOOKP + V((0, -.02, .03)), hg); up_ = wpt(B, (0, 0, 1.40)); aL, aR = lo
    if f < HANG + 8: g = tk * (1 - rl); q0 = wpt(B, (.20, -.05, 1.38)); q1 = wpt(B, (-.20, -.05, 1.38)); s_ = V((math.cos(B.yaw), math.sin(B.yaw), 0)); cc = capp if f >= 1005 else None; k = ss((f - 1005) / 4); aL = mix(lo[0], mix(q0, capp + s_ * .19, k), g); aR = mix(lo[1], mix(q1, capp - s_ * .19, k), g)
    aR = mix(aR, cobp + V((0, .02, -.01)), pl)
    ex = pick(f, (0, "bs_beg"), (1008, "ip_pout"), (1022, "bs_beg")); a_, b_ = look_at(B, HOOKP if f < 1020 else cobp if f < OFF else V((-2, .3, .7))); walk(B, f, x, y, yw, d_, m, st=.17, expr=ex, armL=aL, armR=aR, head_yaw=clamp(a_, -.5, .5) * .7, head_nod=.16 + .10 * w * .3 + .08 * ss((f - 1042) / 6) - .22 * pl, head_tilt=.03 * w, lean=.05 + .06 * ss((f - 1042) / 5))
    if f < 1005: worn(B.hat, B)
    else:
        worn(B.hat, B); hp, hq = B.hat.location.copy(), B.hat.rotation_quaternion.copy(); k = ss((f - 1005) / 4); upx = Euler((-.35, 0, 0)).to_quaternion(); hz = RZ * .62
        tq = (Euler((0, 0, B.yaw)).to_quaternion() @ Euler((.2, 0, 0)).to_quaternion()).slerp(Euler((1.20, 0, .05 * math.sin(f * .45) * bump(f, HANG, 18))).to_quaternion(), hg); tp = capp - tq @ V((0, 0, hz)); B.hat.location = hp.lerp(tp, k); B.hat.rotation_quaternion = hq.slerp(tq, k)
    # ---- the mouse
    sh = pulse(f, 1078, 1086, 3); MS.location = (-.14, YB - .30, SHZ[1] + .029); MS.rotation_euler = (0, 0, .25 - .5 * ss((f - 1084) / 6)); ch_ = math.sin(f * 1.9) * (f < 1076); MH.rotation_euler = (.10 * ch_ - .12 * sh + .10, .16 * sh, .5 * math.sin(f * .14)); gn = ss((f - 1072) / 3); show(CR_, 1 - gn); CR_.location = (0, -.082, .098 + .004 * ch_)
    for q, s in zip(PAW, (-1, 1)): q.location = mix(V((s * .020, -.076, .092 + .004 * ch_)), V((s * .085, -.045, .100)), max(sh, 0)) if f < 1088 else V((s * .030, -.066, .075))
    TAIL.set([MS.location + V((.03 + .020 * i, .05 - .004 * i, .012 + .020 * math.sin(i * .7 + f * .22) * (i / 9) + .0035 * i)) for i in range(10)])
    # ---- the last tin: rattles in the wind, lifts, sails to the lens
    rt = ss((f - 1092) / 5) * (1 - ss((f - LIFT - 1) / 4)); sp = 0 if f < LIFT - 4 else .030 * (f - LIFT + 4) ** 2
    if f < LIFT: p, u = SILL + V((.012 * math.sin(f * 2.3) * rt, 0, .155 * math.hypot(.10 * math.sin(f * 1.7), .06 * math.sin(f * 2.1)) * rt)), V((.10 * math.sin(f * 1.7) * rt, .06 * math.sin(f * 2.1) * rt, 1))
    else:
        C_, L_ = camp(1117); fw = (L_ - C_).normalized(); rt_ = fw.cross(V((0, 0, 1))).normalized(); upv = rt_.cross(fw); E1 = C_ + rt_ * RELP.x + upv * RELP.y - fw * RELP.z; U1 = rt_ * RELU.x + upv * RELU.y - fw * RELU.z
        p = path(f, [*TK_, (1117, E1)]); v = ss((f - LIFT) / 12); u = Matrix.Rotation(-math.pi * .5 * ss((f - LIFT) / 7), 3, "X") @ V((0, 0, 1)); u = u.lerp(U1, v) if v < 1 else U1
        TRL.draw(f, lambda t: path(t, [*TK_, (1117, E1)]), 5, .8 * (1 - ss((f - 1109) / 3)), f0=LIFT)
    TT.put(p, u, sp)
    for i, o in enumerate(LEAVES):
        r = random.Random(i + 5); t = (f - 1090 - 3.1 * i) / 26; ok = 0 < t < 1; tagv(o, ok)
        if ok: o.location = (3.6 - 2.3 * t + r.uniform(-.3, .3), 3.4 - 2.6 * t + r.uniform(-.2, .2) if i % 2 else 3.6 - 1.4 * t, r.uniform(1.35, 2.15) + .16 * math.sin(t * 7 + i) - .25 * t); o.rotation_euler = (f * .23 + i, f * .17 + i * 2, i); show(o, min(1, t * 6, (1 - t) * 6))
KICKS += [(OFF, .2), (LIFT, .3)]
if __name__ == "__main__": run2(anim)
