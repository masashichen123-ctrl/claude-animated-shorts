# "Why barber poles are red and white" - full Short in the toon-3D look.
# python story.py <set: us1|shop|med|geo|us2> <out_dir> <a-b | list> [scale]      frames 0..1040 at 30 fps, one process = one set
import sys, os
SET, out_dir, spec = sys.argv[1:4]; os.environ["BSCALE"] = sys.argv[4] if len(sys.argv) > 4 else "1.0"
os.environ["BLIGHT"] = {"shop": "interior", "geo": "golden"}.get(SET, "day")
frames = list(range(int(spec.split("-")[0]), int(spec.split("-")[1]) + 1)) if "-" in spec else [int(x) for x in spec.split(",")]
os.makedirs(out_dir, exist_ok=True)
from sets import *; from cast3d import *; import sets as S_
D2 = math.radians; V = Vector
rad = lambda *a: [math.radians(x) for x in a]

# ------------------------------------------------ helpers
def blink(f, seed, off=False): return 0 if off else (1 if (f + seed * 37) % 74 in (0, 1, 2) else 0)
class Act:
    """keeps where a character stands so world-space hand targets can be converted"""
    def __init__(s, ch, seed): s.ch = ch; s.seed = seed; s.x = s.y = s.yaw = s.z = 0
    def at(s, x, y, yaw, z=0.0): s.x, s.y, s.yaw, s.z = x, y, D2(yaw), z; return s
    def loc(s, p): q = to_local(s.x, s.y, s.yaw, p); q.z -= s.z; return tuple(q)
    def pose(s, f, expr="neutral", armL=None, armR=None, look=0, nb=False, breathe=True, **k):
        L = lambda a: None if a is None else (s.loc(a) if isinstance(a, V) else a)
        k.setdefault("bob", 0.005 * math.sin(f * 0.075 + s.seed) if breathe else 0)
        s.ch.pose(s.x, s.y, yaw=s.yaw, z=s.z, expr=expr, blink=blink(f, s.seed, nb or expr in ("shock", "grin", "laugh", "pained", "happy")), look=look, armL=L(armL), armR=L(armR), **k)
    def hide(s): s.ch.pose(0, 0, z=-20)
REST = {"L": V((0.18, 0.0, 0.52)), "R": V((-0.18, 0.0, 0.52))}
SIT = ((0.085, -0.30, 0.012), (-0.085, -0.30, 0.012))
class Walk:
    def __init__(s, pts, f0, f1, stride=0.33):
        s.p = [V((*q, 0)) for q in pts]; s.f0, s.f1 = f0, f1; s.cl = [0.0]
        for a, b in zip(s.p, s.p[1:]): s.cl.append(s.cl[-1] + (b - a).length)
        s.L = s.cl[-1]; s.n = max(1, round(s.L / (2 * stride))); s.st = s.L / (2 * s.n)
        v = [max(0.0, min(1.0, i / 200 / 0.12, (1 - i / 200) / 0.16)) for i in range(201)]; s.g = [0.0]
        for i in range(1, 201): s.g.append(s.g[-1] + (v[i] + v[i - 1]) / 2)
    def dist(s, f):
        x = max(0.0, min(1.0, (f - s.f0) / (s.f1 - s.f0))) * 200; i = min(199, int(x)); return s.L * (s.g[i] + (s.g[i + 1] - s.g[i]) * (x - i)) / s.g[-1]
    def pos(s, d):
        for i in range(len(s.p) - 1):
            if d <= s.cl[i + 1] or i == len(s.p) - 2: return s.p[i].lerp(s.p[i + 1], (d - s.cl[i]) / max(1e-6, s.cl[i + 1] - s.cl[i]))
    def go(s, act, f, yaw_end=None, yaw0=None, turn=8, **k):
        """yaw in degrees at the end; feet stay planted"""
        d = s.dist(f); p = s.pos(d); a, b = s.pos(max(0, d - 0.12)), s.pos(min(s.L, d + 0.12)); w = math.degrees(math.atan2(b.x - a.x, -(b.y - a.y)))
        y = w
        if yaw0 is not None and f < s.f0 + turn: y = lerp(yaw0, w, ss((f - s.f0) / turn))
        if yaw_end is not None:
            dy = (yaw_end - w + 180) % 360 - 180; y = y + dy * ss((f - s.f1 + turn * 0.6) / turn)
        act.at(p.x, p.y, y); st = ((0.085, 0, 0), (-0.085, 0, 0)); ph = d / (2 * s.st)
        lg = [V(q) for q in walk_feet(ph, s.st, 0.085)]; m = min(ss((f - s.f0) / 4), 1 - ss((f - s.f1) / 4)); lg = [tuple(V(b_).lerp(a_, m)) for a_, b_ in zip(lg, st)]
        sw = 0.11 * math.sin(ph * 2 * math.pi) * m
        k.setdefault("armL", (0.175, sw, 0.53)); k.setdefault("armR", (-0.175, -sw, 0.53))
        act.pose(f, legs=lg, bob=0.016 * abs(math.sin(ph * 2 * math.pi)) * m, lean=0.05 * m, **k)
def rib_face(): return cam.matrix_world.translation
def kick(f, f0, g=1.0): n = f - f0; return g * (1 if n % 2 else -1) * (1 - n / 7) ** 1.5 if 0 <= n < 7 else 0.0
KICKS = [(243, 1.0), (389, 0.8), (627, 0.6), (864, 0.6), (1007, 1.0)]
LENS = lambda fov: 12 / math.tan(math.radians(fov) / 2)
def cams(f, shots):
    """shots: (f_start, blend_frames, f_end, posA, lookA, fovA, posB, lookB, fovB, roll_deg, fstop, focus(point fn), ease)"""
    def ev(s, f):
        u = max(0.0, min(1.0, (f - s[0]) / max(1, s[2] - s[0]))); e = s[12] if len(s) > 12 else 0.45
        k = e * eo(u, 3) + (1 - e) * u
        return [V(s[3]).lerp(V(s[6]), k), V(s[4]).lerp(V(s[7]), k), lerp(s[5], s[8], k), s[9] * (1 + 0.25 * u), s[10], V(s[11]() if callable(s[11]) else s[11])]
    i = max(j for j, s in enumerate(shots) if f >= s[0] or j == 0); c = ev(shots[i], f)
    if shots[i][1] and f < shots[i][0] + shots[i][1] and i:
        a = ev(shots[i - 1], f); w = ss((f - shots[i][0]) / shots[i][1]); c = [x.lerp(y, w) if isinstance(x, V) else lerp(x, y, w) for x, y in zip(a, c)]
    p, t, fov, roll, fs, foc = c; a = sum(kick(f, *q) for q in KICKS); t = t + V((0.012, 0, 0.018)) * a * (t - p).length * 0.35
    T.aim(cam, p, t, roll=D2(roll + a * 0.4), lens=LENS(fov), focus=(foc - p).length, fstop=fs); bpy.context.view_layer.update()
def head(a): return head_c(a.ch)

# ================================================================ America (hook 0-83 and 829-1040)
if SET in ("us1", "us2"):
    S = us_street(); planter("fg0", -2.7, -0.2, c=FAR, r=0.26, h=0.42); finish_uv(); pole = S["pole"]
    cust = Act(Char("cust", shirt="#3a6fd0", hair="#2b211e"), 1)
    barb = Act(Char("barb", shirt="#f4f0e8", hat="cap", hat_col="#c8323a", moustache=True, hair="#4a3326", hair_style="none", apron="#ffffff"), 2)
    q = qmark(); pf = puffs(); sc_, bl = scissors(); sc_.scale = (1.15,) * 3; dr = [drop(f"sw{i}", "#8fd0ff", 1.5) for i in range(2)]
    PP = V((S["PX"], S["PY"], S["PZ"]))
    w_c = Walk([(5.2, -1.15), (3.2, -0.75), (1.35, -0.12)], 917, 957, 0.36)
    CU = (1.42, 0.36)
    def anim(f):
        pole.rotation_euler = (0, 0, -f * 0.11); pose_flag(S, f); pose_puffs(pf, PP + V((-0.05, -0.12, 0)), 0.42, (f - 864) / 13)
        pole.data.materials[0] = S["bwr"] if f >= 866 else RW
        for d in dr: d.scale = (0, 0, 0)
        sc_.scale = (0, 0, 0); q.scale = (0, 0, 0)
        if f < 200:
            up = V((-0.26, -0.03, HEAD_C + 0.07)); k = ss((f - 28) / 10)      # looks up, scratches his head
            sx = 0.012 * math.sin(f * 0.8) * k
            aR = tuple(V((-0.18, 0, 0.52)).lerp(up, k) + V((sx, -0.10 * math.sin(math.pi * k), sx)))
            cust.at(*CU, -84).pose(f, "confused", armR=aR, head_yaw=-0.42, head_nod=-0.16 - 0.04 * math.sin(f * 0.09), head_tilt=0.10 * math.sin(f * 0.06), look=-1)
            S["hinge"].rotation_euler = (0, 0, 0); barb.hide()
            if f >= 44:
                u = f - 44; s_ = min(1.0, u / 5) * (1 + 0.35 * math.exp(-u / 3) * math.sin(u * 0.9)); q.scale = (s_,) * 3
                q.location = head(cust) + V((0.02, 0, 0.33 + 0.02 * math.sin(u * 0.2))); q.rotation_euler = (0, 0.15 * math.sin(u * 0.13), D2(-62))
            c = head(cust)
            cams(f, [(0, 0, 83, (-1.75, -0.85, 0.72), (1.25, 0.62, 1.32), 52, (-1.15, -0.62, 0.86), (1.25, 0.62, 1.34), 52, -3.0, 2.2, c)])
            return
        S["hinge"].rotation_euler = (0, 0, D2(95))
        # barber beside his pole, waves
        by = barb.at(1.02, 0.60 - (0.5 * (1 - ss((f - 884) / 14)) if 860 <= f < 900 else 0), -68)
        wave = ss((f - 838) / 8) * (1 - ss((f - 880) / 10)); wv = V((-0.30 + 0.05 * math.sin(f * 0.5), -0.05, 1.18))
        sneak = ss((f - 985) / 14)
        if f < 975:
            barb.pose(f, "smile" if f < 930 else "grin", armR=tuple(V((-0.18, 0, 0.52)).lerp(wv, wave)), look=1, head_yaw=0.35 * ss((f - 926) / 14), head_nod=-0.12 * (ss((f - 888) / 10) - ss((f - 922) / 8)))
        if f < 975: w_c.go(cust, f, yaw_end=-84, expr="smile" if f < 950 else "smile", look=-1, head_yaw=-0.3 * ss((f - 950) / 8), head_nod=-0.16 * ss((f - 950) / 8))
        else:
            it = f >= 1002; k = eo((f - 1002) / 6) if it else 0
            cust.at(1.35, -0.12, lerp(-84, -74, k)); hy = lerp(-0.30, 0.0, k)
            Rh = Matrix.Rotation(hy, 3, "Z"); cL = Rh @ V((0.15, -0.215, -0.085)) + V((0, 0, HEAD_C)); cR = Rh @ V((-0.15, -0.215, -0.085)) + V((0, 0, HEAD_C)); wob = 0.006 * math.sin(f * 0.9)
            cust.pose(f, "shock" if it else "smile", nb=it, look=-1 if not it else 0, head_yaw=hy, head_nod=lerp(-0.16, 0.0, k), lean=-0.10 * k,
                      armL=tuple(V((0.18, 0, 0.52)).lerp(cL, k) + V((0, 0, wob))), armR=tuple(V((-0.18, 0, 0.52)).lerp(cR, k) - V((0, 0, wob))), poles={"L": (0.6, 0.05, -0.25), "R": (-0.6, 0.05, -0.25)} if it else None)
            for i, d in enumerate(dr):
                u = ((f - 1004 - i * 9) % 20) / 20
                if f >= 1004 + i * 9: d.scale = (1 - u * 0.4,) * 3; d.location = cust.ch.head.matrix_world @ V((-0.27 if i == 0 else 0.29, -0.06, 0.14 - 0.16 * u))
            # the barber leans in from the left with his scissors
            barb.at(lerp(1.02, 1.28, sneak), lerp(0.60, 0.60, sneak), lerp(-68, -55, sneak))
            st = 0.05 * math.sin(math.pi * min(1, sneak * 2 % 1.0)) if 0 < sneak < 1 else 0
            hs = V((1.06, 0.26, 0.80)); hr = V((1.32, 0.40, 0.53)); up = ss((f - 1000) / 9)
            barb.pose(f, "grin", armL=hr.lerp(hs, up), head_yaw=0.15, look=1, legs=((0.085, 0, st), (-0.085, 0, 0.05 * math.sin(math.pi * sneak) - st if 0 < sneak < 1 else 0)))
            if f >= 996:
                g = min(1, (f - 996) / 5) * 1.15; sc_.scale = (g,) * 3; opn = 0.5 + 0.5 * math.cos((f - 1002) * 2 * math.pi / 9); h = D2(lerp(3, 26, opn)); bl[0].rotation_euler = (0, 0, h); bl[1].rotation_euler = (0, 0, -h)
        cc = lambda: head(cust)
        cams(f, [(829, 0, 860, (-3.0, -1.55, 0.95), (1.0, 0.42, 1.55), 56, (-2.3, -1.25, 1.0), (1.0, 0.45, 1.55), 55, -2.0, 4.0, PP),
                 (860, 0, 889, (-0.95, 0.35, 1.62), (1.08, 1.14, 1.86), 38, (-0.72, 0.42, 1.66), (1.08, 1.14, 1.85), 37, 4.0, 2.0, PP),
                 (889, 24, 925, (-2.1, -1.20, 1.0), (1.05, 0.52, 2.35), 66, (-1.95, -1.10, 1.0), (1.08, 0.52, 2.38), 65, -4.0, 4.0, PP),
                 (925, 0, 961, (-2.35, -1.10, 0.92), (1.25, 0.14, 1.12), 56, (-1.75, -0.95, 0.95), (1.25, 0.20, 1.14), 55, 2.0, 2.8, cc),
                 (961, 0, 982, (-0.90, 0.75, 1.56), (1.08, 1.17, 1.86), 40, (-0.62, 0.78, 1.60), (1.08, 1.17, 1.86), 38, -5.0, 2.0, PP),
                 (982, 0, 1040, (-1.35, -0.85, 0.98), (1.25, 0.20, 1.04), 54, (-0.85, -0.72, 1.0), (1.27, 0.20, 1.04), 53, 3.5, 2.2, cc, 0.2)])
        if f >= 996: hw = barb.ch.hand_world("L"); d = V((0.2, -0.35, -1.0)).lerp(V((-0.12, -0.22, 1.0)), ss((f - 1000) / 9)); hold(sc_, hw + d * 0.092, d, rib_face())

# ================================================================ the medieval shop (83-412)
if SET == "shop":
    shop_interior(); finish_uv(); CZ = -0.14
    barb = Act(Char("barb", shirt="#f4f0e8", moustache=True, hair="#4a3326", hair_style="none", apron="#ffffff"), 2); felt_hat(barb.ch, "#b8392f")
    pat = Act(Char("pat", shirt="#e09a34", hair="#a8622c"), 1)
    sc_, bl = scissors(); pl, pj = pliers(); sw = saw(); bw, liq = bowl(); th = tooth(); ds = [drop(f"bd{i}") for i in range(3)]; swt = drop("swt", "#8fd0ff", 1.7); st_ = [star(f"st{i}") for i in range(5)]
    band = T.cyl("band", 0.028, 0.075, (0, 0, 0), T.toon("rib#fbf6ee"[0:4] + "w", "#fbf6ee", shadow=(0.72, 0.66, 0.84), ao=False), c="noline"); band2 = T.cyl("band2", 0.030, 0.025, (0, 0, 0), T.flat("bandr", "#d8323a"), c="noline")
    veins = [T.ell(f"vn{i}", (0.020, 0.020, 0.028), (0, 0, -9), soft("vein", "#5f7ff0", shade=(0.6, 0.5, 0.8), gloss=0.6), c="noline", seg=14, rings=10) for i in range(6)]
    hb = T.flat("hairbit", "#8a4f22", 1.0); BIT = [T.box(f"hb_{i}", (rng.uniform(0.035, 0.06), 0.014, 0.010), (0, 0, -5), hb, c="noline") for i in range(18)]; BR = [[rng.uniform(-1, 1) for _ in range(5)] for _ in range(18)]
    BP = (-0.60, 0.02); w_b = Walk([(-1.95, 0.24), BP], 80, 114, 0.34)
    PC = V((CHX, CHY, 0))
    def anim(f):
        for o in (sc_, pl, sw, bw, th, band, band2, swt, *ds, *veins, *BIT, *st_): o.scale = (0, 0, 0)
        pat.at(CHX, CHY, 0, CZ); hc0 = V((CHX, CHY, HEAD_C + CZ))
        # ---------------- patient
        k_arm = ss((f - 255) / 9) * (1 - ss((f - 290) / 1)) if f < 290 else 0
        ex = "smile" if f < 118 else "shock" if f < 160 else "worried" if f < 200 else "nervous" if f < 236 else "shock" if f < 256 else "pained" if f < 290 else "nervous" if f < 299 else "pained" if f < 386 else "shock"
        aR = V((CHX - 0.20, CHY - 0.16, 0.44)); aL = V((CHX + 0.20, CHY - 0.16, 0.44)); tr = 0.004 * math.sin(f * 1.7) if f > 225 else 0
        arm_out = V((CHX - 0.36, CHY - 0.24, 0.80))
        if f < 290: aR = aR.lerp(arm_out, k_arm)
        grip = V((STX - 0.005, STY - 0.03, 0.83))
        if f >= 290:
            aL = grip + V((0, 0, 0.006 * math.sin(f * 0.9) * (f >= 299))); aR = V((CHX - 0.20, CHY - 0.16, 0.44))
        pull = eo((f - 239) / 4) * (1 - ss((f - 247) / 8)) if f >= 239 else 0
        hy = 0.28 * ss((f - 292) / 8) - (0.30 * ss((f - 116) / 6) * (1 - ss((f - 215) / 8)) if f < 290 else 0)
        pat.pose(f, ex, look=1 if f >= 290 else (-1 if f < 236 else 0), nb=f in range(236, 260), armL=aL, armR=aR, legs=tuple((x, y, z - CZ) for x, y, z in SIT), head_yaw=hy, head_tilt=-0.16 * pull + tr, head_nod=(-0.10 * pull if f < 290 else 0.05 * math.sin(f * 0.9) * (f >= 299) * 0.4), squash=1 + (0.02 * math.sin(f * 0.9) if 299 <= f < 392 else 0))
        hc = head(pat); face = cam_pos(f)
        if 225 < f < 409 and ex != "nervous":
            u = (f % 22) / 22; swt.scale = (1 - 0.4 * u,) * 3; swt.location = pat.ch.head.matrix_world @ V((0.265, -0.07, 0.13 - 0.16 * u))
        # ---------------- barber
        if f < 182:
            up = ss((f - 122) / 7); lo = 0
            if f < 126: w_b.go(barb, f, yaw_end=42, expr="smile", look=1)
            sway = 0.02 * math.sin(f * 0.25)
            hr = V((BP[0] + 0.02, BP[1] - 0.18, 0.55)); hu = V((BP[0] + 0.33, BP[1] - 0.12, 1.10 + sway))
            if f >= 126:
                barb.at(*BP, 42).pose(f, "grin" if f >= 128 else "smile", armL=hr.lerp(hu, up), look=1, head_yaw=0.1)
            if f >= 116:
                g = min(1, (f - 116) / 5); sw.scale = (g * 1.0,) * 3; hw = barb.ch.hand_world("L"); d = V((0.25, -0.4, -1)).lerp(V((0.22 + sway, -0.10, 1)), up); hold(sw, hw, d, face)
                if 129 <= f < 150:
                    u = (f - 129) / 21; s_ = st_[0]; s_.location = hw + V((0.10, -0.06, 0.44)); k = 0.11 * math.sin(math.pi * min(1, u * 1.2)) if u < 0.83 else 0; s_.scale = (k, k, k); s_.rotation_euler = (0, u * 2, D2(5))
        elif f < 227:       # haircut
            barb.at(*BP, 42); sd = V((BP[0] - hc.x, BP[1] - hc.y - 0.12, 0)).normalized(); d = (-sd + V((0, 0, 0.10))).normalized(); clip = hc + sd * 0.262 + V((0, 0, 0.09)); opn = 0.5 + 0.5 * math.cos((f - 182) * 2 * math.pi / 8)
            hb_w = clip - d * 0.312 * 0.98 + d * 0.012 * (1 - opn); barb.pose(f, "grin", armL=hb_w, look=1, head_yaw=0.08 * math.sin(f * 0.2), head_tilt=0.05 * math.sin(f * 0.26))
            hw = barb.ch.hand_world("L"); sc_.scale = (1.2,) * 3; hold(sc_, hw + d * 0.096, d, face); h = D2(lerp(2, 27, opn)); bl[0].rotation_euler = (0, 0, h); bl[1].rotation_euler = (0, 0, -h)
            for i, b in enumerate(BIT):
                t0 = 186 + 8 * (i // 4) + (i % 4) * 0.6
                if f < t0: continue
                dt = f - t0; r = BR[i]; b.location = clip + V((r[0] * 0.04 + r[3] * 0.012 * dt, -0.03 + r[1] * 0.03 - 0.006 * dt, 0.03 + 0.02 * min(dt, 3) - 0.0022 * dt * dt)); b.rotation_euler = (dt * 0.4 + i, dt * 0.3, i); b.scale = (1, 1, 1) if b.location.z > 0.05 else (0, 0, 0)
        elif f < 256:       # pliers
            mouth = pat.ch.head.matrix_world @ V((-0.03, -0.235, -0.09)); barb.at(*BP, 42); up = eo((f - 227) / 6); pk = eo((f - 240) / 4) if f >= 240 else 0
            d = (mouth - V((BP[0] + 0.16, BP[1] - 0.25, 0.92))).normalized(); grab = mouth - d * 0.215 + V((0.0, 0, 0.004 * math.sin(f * 2.2) * (232 < f < 240)))
            tgt = V((BP[0] + 0.15, BP[1] - 0.2, 0.7)).lerp(grab, up).lerp(V((BP[0] + 0.36, BP[1] - 0.26, 0.64 + 0.012 * math.sin(f * 0.9))), pk)
            barb.pose(f, "angry" if f < 240 else "laugh", armL=tgt, look=1, lean=-0.10 * (232 < f < 240) * ss((f - 232) / 4) + 0.0)
            hw = barb.ch.hand_world("L"); dd = d.lerp(V((0.22, -0.12, 0.95)), pk).normalized(); pl.scale = (1.25,) * 3; hold(pl, hw, dd, face)
            for g, e in zip((1, -1), pj): e.rotation_euler = (0, 0, 0.05 * g + 0.25 * g * (1 - ss((f - 230) / 3)))
            if f >= 240:
                u = f - 240; th.scale = (1.0,) * 3; th.location = hw + dd * 0.262; th.rotation_euler = (0.1, 0.25 * math.sin(f * 0.9), 0.1)   # stays in the jaws
                for i, s_ in enumerate(st_):
                    v = u / 11
                    if v < 1: a = i * 1.256 + 0.4; s_.location = mouth + V((math.cos(a) * 0.32 * eo(v), -0.12, math.sin(a) * 0.32 * eo(v))); k = 0.055 * math.sin(math.pi * min(1, v + 0.15)); s_.scale = (k, k, k); s_.rotation_euler = (0, a + v, 0)
        else:               # bowl under the outstretched arm / watching him squeeze
            barb.at(*BP, 42); bc = V((CHX - 0.33, CHY - 0.24, 0.60)) if f < 290 else V((BP[0] + 0.20, BP[1] - 0.26, 0.66)); bc.z += 0.004 * math.sin(f * 0.3)
            hd = bc + V((-0.13, 0.02, 0.0)); barb.pose(f, "happy" if f < 290 else ("smile" if f < 386 else "laugh"), armL=hd, armR=None, look=1, head_nod=0.10 if f < 290 else 0.0, head_yaw=0.05 + 0.03 * math.sin(f * 0.1))
            bw.location = barb.ch.hand_world("L") + V((0.13, -0.02, 0.0)); bw.scale = (1, 1, 1); bw.rotation_euler = (0.10 * math.sin(f * 0.12), 0, 0)
            fill = ss((f - 262) / 28); liq.location = (0, 0, lerp(-0.03, 0.018, fill)); liq.scale = (lerp(0.7, 1.0, fill),) * 2 + (1,)
            if f < 290 and k_arm > 0.9:
                e = pat.ch.seg["farmR"].matrix_world; mid = e @ V((0, 0, 0.0))
                for i, d in enumerate(ds):
                    u = ((f - 264 - i * 5) % 15) / 15
                    if f >= 264 + i * 5: d.location = mid + V((0, -0.01, -0.02 - 0.15 * u * u)); d.scale = (0.8,) * 3
            if f >= 290:
                mt = pat.ch.seg["farmR"].matrix_world
                for b_, z in ((band, 0.0), (band2, 0.0)): b_.location = mt @ V((0, 0, z)); b_.rotation_euler = pat.ch.seg["farmR"].rotation_euler; b_.scale = (1, 1, 1)
        if f >= 340:        # veins bulge
            k = ss((f - 346) / 30) * 0.45 + 0.75 * eo((f - 386) / 5) * (f >= 386); pu = 1 + 0.12 * math.sin(f * 0.8)
            for nm in ("farmL", "uarmL"): s_ = pat.ch.seg[nm]; g = 1 + 1.3 * k * pu * (1 if nm == "farmL" else 0.7); s_.scale = (s_.scale.x * g, s_.scale.y * g, s_.scale.z)
            jl = pat.ch.joint["elbowL"]; jl.scale = (1 + 1.1 * k,) * 3; bpy.context.view_layer.update()
            for i, v in enumerate(veins):
                m = pat.ch.seg["farmL" if i < 3 else "uarmL"].matrix_world; z = (-0.30, 0.0, 0.30)[i % 3]; p = m @ V((0, 0, z)); r = 0.0135 * (1 + 1.3 * k); ca = (face - p).normalized()
                v.location = p + ca * r * 0.85 + V((0, 0, 0.012 * (1 if i % 2 else -1))); v.scale = (1.0 * k * pu,) * 3; v.rotation_euler = pat.ch.seg["farmL" if i < 3 else "uarmL"].rotation_euler
        else: 
            pat.ch.joint["elbowL"].scale = (1, 1, 1)
        cams(f, SH)
    H = lambda: V((CHX, CHY - 0.1, 1.0))
    SH = [(83, 0, 182, (1.05, -3.10, 1.12), (-0.22, 0.35, 0.95), 60, (0.62, -2.45, 1.02), (-0.24, 0.2, 0.92), 58, 2.0, 5.6, H, 0.35),
          (182, 0, 227, (-0.45, -2.25, 1.00), (-0.21, 0.1, 0.88), 55, (-0.36, -2.05, 1.00), (-0.20, 0.1, 0.90), 55, 3.0, 2.8, H),
          (227, 0, 256, (0.35, -2.15, 0.92), (-0.22, 0.05, 0.95), 52, (0.25, -1.90, 0.92), (-0.22, 0.05, 0.97), 52, -4.0, 2.8, H),
          (256, 0, 290, (-0.42, -2.30, 1.24), (-0.26, 0.0, 0.84), 52, (0.10, -1.95, 1.18), (-0.24, 0.0, 0.84), 51, 2.0, 2.8, H),
          (290, 0, 383, (0.95, -2.42, 0.98), (-0.13, 0.05, 0.87), 57, (0.80, -2.15, 0.93), (-0.13, 0.02, 0.87), 56, -3.0, 2.8, H, 0.2),
          (383, 14, 413, (0.80, -1.35, 0.86), (0.20, 0.02, 0.88), 50, (0.76, -1.24, 0.86), (0.21, 0.02, 0.89), 49, 4.0, 2.4, H)]
    def cam_pos(f): s = [q for q in SH if f >= q[0]][-1]; return V(s[3]).lerp(V(s[6]), 0.5)

# ================================================================ medieval street (405-716)
if SET == "med":
    M_ = med_street(); planter("fgm", -2.6, -1.0, c=FAR, r=0.24, h=0.4, flowers="#f6d24a"); finish_uv(); mp, ribs = M_["pole"], M_["ribs"]
    barb = Act(Char("barb", shirt="#f4f0e8", moustache=True, hair="#4a3326", hair_style="none", apron="#ffffff"), 2); felt_hat(barb.ch, "#b8392f")
    f1 = Act(Char("folka", shirt="#4f8a5a", hair="#6a3a22"), 3); f2 = Act(Char("folkb", shirt="#8a4f8f", hair_style="none"), 4); coif(f2.ch, "#f2ead6")
    pf = puffs(11); st_ = [star(f"st{i}") for i in range(6)]
    TB = V((0.15, -0.28, 0)); bm = T.bm_cyl(0.30, 0.34, 28, 0.36); o = T.mesh_obj("tub", bm, TIMBER, W, smooth=False); o.location = (TB.x, TB.y, 0.42); T.uv_box(o, 0.7)
    TUB = [o, T.cyl("tubw", 0.33, 0.02, (TB.x, TB.y, 0.595), T.flat("water", "#8fc4e8"), c="noline"), T.cyl("tubh", 0.345, 0.05, (TB.x, TB.y, 0.42), M["dark"]), T.box("tubs", (0.55, 0.55, 0.24), (TB.x, TB.y, 0.12), OAK)]
    c1, c2 = cloth("clw", "#fbf6ee"), cloth("clr", "#d8323a"); drp = [drop(f"wd{i}", "#a8d8f4", 1.1) for i in range(8)]
    lf = [T.mesh_obj(f"lf{i}", T.bm_sphere(1, 10, 6), T.flat(f"lfc{i % 3}", ("#d98a2f", "#7a9a3a", "#c8532f")[i % 3]), "noline") for i in range(14)]
    for o in lf:
        for v in o.data.vertices: v.co = V((v.co.x * 0.05, v.co.y * 0.03, v.co.z * 0.006))
    BS = (0.88, 0.12); HIP = V((BS[0] + 0.0, BS[1] + 0.21, 0.62))
    streak = []
    for i in range(5):
        bm = bmesh.new(); N = 40; vv = []
        for k in range(N + 1):
            u = k / N; x = -0.9 + 1.8 * u; z = 0.05 * math.sin(u * 7 + i)
            if u > 0.72: a = (u - 0.72) / 0.28 * 5.2; x = -0.9 + 1.8 * 0.72 + 0.17 * math.sin(a) * (1 - 0.1 * a); z = 0.17 * (1 - math.cos(a)) * (1 - 0.09 * a) + 0.05 * math.sin(0.72 * 7 + i)
            w = 0.016 * math.sin(math.pi * min(1, u * 1.02)) ** 0.5; vv.append((bm.verts.new((x, 0, z + w)), bm.verts.new((x, 0, z - w))))
        for a, b in zip(vv, vv[1:]): bm.faces.new((a[0], b[0], b[1], a[1]))
        streak.append(T.mesh_obj(f"wst{i}", bm, T.flat("windm", "#ffffff"), "noline", smooth=False))
    wa = Walk([(6.6, -1.6), (4.0, -1.2), (1.75, -0.68)], 646, 700, 0.36); wb = Walk([(7.4, 0.0), (4.8, 0.0), (3.1, 0.32)], 650, 706, 0.36)
    BS0 = BS
    def anim(f):
        off = 0.42 * (1 - ss((f - 654) / 16)) if f >= 624 else 0.0; BS = (BS0[0], BS0[1] - off); HIP = V((BS[0], BS[1] + 0.21, 0.62))
        for o in (*pf, *st_, c1, c2, *drp, *lf, *streak): o.scale = (0, 0, 0)
        for o in TUB: o.scale = (1, 1, 1) if f < 470 else (0, 0, 0)
        for r in ribs: r.scale = (1, 1, 1) if 476 <= f < 627 else (0, 0, 0)
        mp.scale = (1, 1, 1) if f >= 627 else (0, 0, 0); mp.rotation_euler = (0, 0, -(f - 627) * lerp(0.28, 0.11, ss((f - 640) / 30)))
        wind = ss((f - 531) / 9) * (1 - 0.6 * ss((f - 606) / 16)); tw = ss((f - 545) / 48); spin = -0.12 * max(0, f - 560) * ss((f - 560) / 30)
        if 476 <= f < 627:
            for i, r in enumerate(ribs): pose_ribbon(r, i, tw, f, wind, drop=max(0.02, eo((f - 476 - i * 1.5) / 11, 2.5) * (1 + 0.06 * math.exp(-max(0, f - 486) / 5) * math.sin(f))), spin=spin)
        pose_puffs(pf, V((MPX - 0.08, MPY - 0.14, MPZ)), 0.50, (f - 624) / 14)
        if 628 <= f < 650:
            for i, s_ in enumerate(st_): a = i * 1.05 + 0.3; v = (f - 628) / 22; s_.location = V((MPX, MPY - 0.2, MPZ)) + V((math.cos(a) * 0.62 * eo(v), 0, math.sin(a) * 0.62 * eo(v))); k = 0.06 * math.sin(math.pi * v); s_.scale = (k, k, k); s_.rotation_euler = (0, a + v * 2, D2(-40))
        # barber
        if f < 470:         # washing the bandages in the tub
            dk = 0.5 + 0.5 * math.cos((f - 412) * 2 * math.pi / 22); z = 0.60 + 0.42 * dk; x, y = 0.60, -0.24
            barb.at(x, y, -84); hL = V((TB.x + 0.10, TB.y - 0.10, z + 0.02)); hR = V((TB.x + 0.10, TB.y + 0.16, z + 0.05))
            barb.pose(f, "smile", armL=hL, armR=hR, look=0, head_nod=0.10, lean=0.08 + 0.08 * (1 - dk))
            for c, h in ((c1, "L"), (c2, "R")): c.location = barb.ch.hand_world(h); c.scale = (1.0, 1.0, max(0.2, min(1, (c.location.z - 0.58) / 0.30))); c.rotation_euler = (0, 0, D2(-50) + 0.15 * math.sin(f * 0.3))
            for i, d in enumerate(drp):
                u = ((f - 412 - 13) % 22) / 13
                if f > 424 and u < 1: a = i * 0.785; d.location = TB + V((math.cos(a) * (0.12 + 0.26 * u), math.sin(a) * (0.12 + 0.26 * u), 0.62 + 0.55 * u - 0.75 * u * u)); d.scale = (1 - 0.5 * u,) * 3
        elif f < 531:       # throws them over the pole, admires
            up = ss((f - 466) / 7); j = math.sin(math.pi * max(0, min(1, (f - 470) / 9))); back = ss((f - 482) / 10); barb.at(*BS, lerp(-120, -72, ss((f - 482) / 12)), 0.16 * j)
            hi = V((MPX - 0.12, MPY - 0.42, 1.32 + 0.16 * j)); lo = V((BS[0] - 0.05, BS[1] + 0.22, 0.60))
            lg = ((0.085, 0, 0), (-0.085, 0, 0)) if j < 0.02 else ((0.10, 0.03, 0.0), (-0.10, 0.06, 0.02))
            barb.pose(f, "grin" if f < 490 else "happy", armR=lo.lerp(hi, up * (1 - back)) if f < 486 else hi.lerp(HIP, back), look=-1, legs=lg, head_yaw=-0.25 * ss((f - 484) / 8), head_nod=-0.14)
            if f < 479:
                u = max(0, (f - 472) / 7); p = barb.ch.hand_world("R").lerp(V((MPX, MPY - 0.1, MPZ + MPL / 2)), u) + V((0, 0, 0.35 * u * (1 - u) * 2))
                for c, q in ((c1, 0.0), (c2, 0.05)): c.location = p + V((q, -q, 0)); c.scale = (1, 1, 1); c.rotation_euler = (-1.4 * u + 0.3, 0.8 * u, D2(-40))
        elif f < 640:       # the gust: holds his hat
            k = ss((f - 531) / 6) * (1 - ss((f - 624) / 8)); barb.at(*BS, -72 - 6 * k); hat = V((BS[0] - 0.12, BS[1] - 0.20, 1.45))
            barb.pose(f, "shock" if f < 612 else "smile", nb=True, armL=tuple(V(barb.loc(HIP + V((0, -0.42, 0)))).lerp(V(barb.loc(hat)), k)), armR=HIP.lerp(V((BS[0] - 0.05, BS[1] + 0.33, 0.95 + 0.02 * math.sin(f * 0.9))), k), look=-1, head_yaw=-0.2, lean=-0.06 * k, head_tilt=0.10 * k + 0.02 * math.sin(f * 0.7) * k)
        else:
            k = ss((f - 664) / 8); wv = 0.03 * math.sin(f * 0.45); barb.at(*BS, -72)
            barb.pose(f, "grin" if f >= 668 else "happy", armR=HIP.lerp(V((BS[0] + 0.02, BS[1] + 0.36, 1.10 + wv)), k), look=-1 if f < 690 else 1, head_yaw=-0.2 + 0.4 * ss((f - 690) / 10))
        for i, o in enumerate(streak):
            u = (f - 533 - i * 13) / 26
            if 0 < u < 1: o.location = (0.6 + 0.1 * i, lerp(1.5, -1.4, u), (1.95, 1.82, 2.25, 1.75, 2.1)[i]); g = math.sin(math.pi * u) ** 0.6; o.scale = (g * 0.7, 1, g * 0.7); o.rotation_euler = (0, 0, D2(-72))
        for i, o in enumerate(lf):
            u = ((f - 531 - i * 6.1) % 46) / 46
            if 531 <= f - i * 6.1 and f < 640: o.location = (0.3 + 1.4 * ((i * 0.37) % 1), lerp(1.45, -2.2, u), 0.5 + (i % 5) * 0.42 + 0.18 * math.sin(u * 9 + i)); o.rotation_euler = (f * 0.3 + i, f * 0.23, f * 0.17 + i); o.scale = (1, 1, 1)
        if f >= 640: wa.go(f1, f, yaw_end=-80, expr="smile", look=-1, head_nod=-0.1 * ss((f - 695) / 8)); wb.go(f2, f, yaw_end=-75, expr="confused" if f < 690 else "smile", look=-1)
        else: f1.hide(); f2.hide()
        P0 = V((MPX, MPY, MPZ)); B0 = lambda: head(barb)
        cams(f, [(405, 0, 470, (-3.2, -1.85, 1.30), (0.95, 0.10, 1.32), 58, (-2.1, -1.10, 1.08), (0.70, 0.02, 1.10), 56, -2.5, 4.0, B0, 0.25),
                 (470, 0, 533, (-1.50, -0.80, 0.80), (0.98, 0.42, 1.36), 58, (-1.25, -0.68, 0.84), (0.98, 0.42, 1.38), 58, 3.5, 2.8, B0),
                 (533, 0, 624, (-1.75, -0.35, 0.92), (0.98, 0.38, 1.34), 59, (-1.15, -0.95, 0.84), (0.98, 0.38, 1.36), 58, -4.0, 2.8, P0, 0.15),
                 (624, 0, 660, (-0.55, -0.05, 1.35), (1.10, 0.88, 1.74), 50, (-0.35, 0.05, 1.40), (1.12, 0.90, 1.74), 49, 4.0, 2.0, P0),
                 (660, 30, 717, (-2.20, -1.45, 1.0), (1.20, 0.06, 1.30), 60, (-2.50, -1.60, 1.0), (1.30, 0.04, 1.32), 60, -2.0, 4.0, P0)])

# ================================================================ London 1745 (709-836)
if SET == "geo":
    G_ = geo_street(); finish_uv(); gp = G_["pole"]
    barb = Act(Char("barb", shirt="#f4f0e8", moustache=True, hair="#4a3326", hair_style="none", apron="#ffffff"), 2); wig(barb.ch)
    surg = Act(Char("surg", shirt="#3b3f6e", hair_style="none"), 5); wig(surg.ch, "#d9cbb4"); tricorn(surg.ch)
    bg = bag(); hrt = [star(f"h{i}", "#ff6a5a") for i in range(4)]; pf = puffs(6)
    B, U = (0.30, 0.66), (0.26, -0.44); ws = Walk([U, (1.3, -1.0), (4.6, -1.35)], 775, 824, 0.36)
    def anim(f):
        gp.rotation_euler = (0, 0, -f * 0.10)
        for h in hrt: h.scale = (0, 0, 0)
        pose_puffs(pf, V((1.0, 0.0, 0.1)), 0.25, (f - 776) / 14)
        tug = 0.03 * math.sin(f * 0.55) * ss((f - 745) / 8) * (1 - ss((f - 766) / 3)); gh = V((GPX - 0.09, GPY, 0.93))
        mad = f >= 753
        if f < 770:
            barb.at(B[0], B[1] + tug, -62).pose(f, "smile" if not mad else "angry", armL=gh + V((0, 0.07, 0)), look=1, lean=0.0, head_yaw=0.25 * ss((f - 748) / 6), nb=mad)
            surg.at(U[0], U[1] + tug, -98).pose(f, "smug" if not mad else "angry", armR=gh + V((0, -0.07, 0.05)), look=-1, head_yaw=-0.25 * ss((f - 748) / 6), nb=mad)
        elif f < 805:
            k = ss((f - 770) / 5); barb.at(B[0], B[1], -62 + 14 * k).pose(f, "angry" if f < 790 else "skeptical", armL=(gh + V((0, 0.07, 0))), look=1, head_yaw=0.25)
            if f < 775: surg.at(*U, lerp(-98, 20, k)).pose(f, "angry", armR=(gh + V((0, -0.07, 0.05))).lerp(V((U[0] - 0.12, U[1] - 0.12, 0.55)), k), look=1)
            else: ws.go(surg, f, yaw0=20, expr="angry", look=1)
        else:
            ws.go(surg, f, yaw0=20, expr="angry", look=1); sq = 0.012 * math.sin(f * 0.5); k = 1.0      # already hugging the pole at the cut
            barb.at(lerp(B[0], GPX - 0.02, k), lerp(B[1], GPY + 0.27, k), -52).pose(f, "happy", armL=V((GPX + 0.02, GPY - 0.10, 0.98 + sq)), armR=V((GPX - 0.10, GPY - 0.05, 0.82 + sq)), head_tilt=0.14, look=1, head_yaw=0.05)
            for i, h in enumerate(hrt):
                u = ((f - 808 - i * 5) % 22) / 22
                if f >= 808 + i * 5: h.location = head(barb) + V((-0.10, 0.28 - 0.13 * i, 0.30 + 0.35 * u)); k = 0.05 * math.sin(math.pi * u); h.scale = (k, k, k); h.rotation_euler = (0, u + i, D2(-72))
        bg.location = surg.ch.hand_world("L"); bg.rotation_euler = (0, 0, surg.yaw + D2(90) * 0)
        P0 = V((GPX, GPY - 0.1, 1.3)); B0 = lambda: head(barb)
        cams(f, [(709, 0, 766, (-3.0, -1.25, 0.95), (0.35, 0.04, 1.30), 57, (-2.45, -0.98, 0.92), (0.32, 0.04, 1.26), 56, -2.5, 4.0, P0),
                 (766, 20, 805, (-2.6, -0.95, 0.98), (0.45, -0.02, 1.20), 56, (-2.8, -1.0, 1.0), (0.50, -0.05, 1.20), 56, 2.0, 4.0, P0),
                 (805, 0, 837, (-1.55, -0.55, 0.95), (0.33, 0.16, 1.26), 52, (-1.25, -0.45, 0.98), (0.33, 0.17, 1.26), 51, -4.0, 2.4, B0)])

# Freestyle ignores faces that run past the camera as covers (hidden lines shine through them): slice long static pieces across the street
def slice_long():
    n = 0; soft_ = {S["flag"]} if SET in ("us1", "us2") else set(ribs) if SET == "med" else set()   # reshaped every frame: leave alone
    for o in list(bpy.data.objects):
        if o in soft_ or o.type != "MESH" or o.parent or SET == "shop" or any(c.name not in ("world",) for c in o.users_collection): continue
        mw = o.matrix_world; xs = [(mw @ V(b)).x for b in o.bound_box]
        if max(xs) - min(xs) < 1.4 or min(xs) > 0 or max(xs) < -3.4: continue
        bm = bmesh.new(); bm.from_mesh(o.data); inv = mw.inverted(); nrm = (mw.to_3x3().transposed() @ V((1, 0, 0))).normalized()
        for x in (-3.0, -2.2, -1.4, -0.6, 0.2, 1.0, 1.8):
            if min(xs) + 0.05 < x < max(xs) - 0.05: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=inv @ V((x, 0, 0)), plane_no=nrm, dist=1e-5)
        bm.to_mesh(o.data); bm.free(); n += 1
    print("sliced", n, flush=True)
bpy.context.view_layer.update(); slice_long()
bpy.context.view_layer.update()
for o in bpy.data.objects:          # houses across the street never shade the stage
    if o.type == 'MESH' and SET in ('med', 'geo') and (o.matrix_world @ V(o.bound_box[0])).y < -4.5: o.visible_shadow = False
PO.setup(sc, float(os.environ["BSCALE"])); sc.eevee.taa_render_samples = int(os.environ.get("SAMPLES", "8"))
if os.environ.get("PREVIEW"): sc.render.use_freestyle = False; sc.eevee.taa_render_samples = 3
if os.environ.get("PREVIEW"):
    ng = sc.compositing_node_group; ao_ = [n for n in ng.nodes if n.bl_idname == "CompositorNodeAlphaOver"][0]
    for l in list(ao_.inputs["Foreground"].links): ng.links.remove(l)
    ao_.inputs["Foreground"].default_value = (0, 0, 0, 0)
print("OBJ", len(bpy.data.objects), "POLY", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
for f in frames:
    fn = os.path.join(out_dir, f"f{f:05d}.png")
    if os.environ.get("SKIP") and os.path.exists(fn): continue
    sc.frame_set(f); anim(f); bpy.context.view_layer.update(); sc.render.filepath = fn + ".tmp.png"
    t0 = time.time(); bpy.ops.render.render(write_still=True); os.replace(fn + ".tmp.png", fn); print("frame", f, round(time.time() - t0, 1), flush=True)
