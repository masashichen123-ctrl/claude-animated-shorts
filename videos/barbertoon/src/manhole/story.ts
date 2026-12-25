// "Why are manhole covers round?" (30 fps, timed to videos/manhole/voice/words.json through cues.ts)
// Camera rules: no cuts inside a place, only smootherstep glides between beats; 6-8 f crossfades between places; every hold
// creeps in; small tilts on dramatic beats; 7 f flip-shakes on impacts. The last frames fade into the first one (loop).
import { C, TOTAL } from "./cues";
export { C, TOTAL };
export const FPS = 30;
export const D0 = 0;
export type V3 = [number, number, number];
export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const seg = (f: number, a: number, b: number) => smooth((f - a) / Math.max(1, b - a));
export const easeOut = (u: number) => 1 - (1 - clamp01(u)) ** 4;
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
export const lerp3 = (a: V3, b: V3, k: number): V3 => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
/** 0 -> 1 with a small overshoot (pops) */
export const pop = (f: number, a: number, n = 8) => { const u = clamp01((f - a) / n); return u <= 0 ? 0 : u >= 1 ? 1 : 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2; };

// ---------------- places ----------------
export type SetName = "street" | "under" | "town";
export const SET_X: Record<SetName, number> = { street: 0, under: 400, town: 800 };
export type Light = "day" | "golden" | "box" | "night";
export type ShotDef = { id: number; a: number; b: number; light: Light; set: SetName };
const A2 = C.hole - 4, A3 = C.now - 5, A4 = C.no - 8, A5 = C.but2 - 8, A6 = TOTAL - 5;
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: A2, light: "day", set: "street" },
  { id: 2, a: A2, b: A3, light: "night", set: "under" },
  { id: 3, a: A3, b: A4, light: "box", set: "street" },
  { id: 4, a: A4, b: A5, light: "night", set: "town" },
  { id: 5, a: A5, b: A6, light: "night", set: "under" },
  { id: 6, a: A6, b: TOTAL, light: "day", set: "street" }, // = frame 0, held: the loop
];
export const XFADE: Record<number, number> = { 2: 8, 3: 8, 4: 8, 5: 8, 6: 8 };
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- motion shared by the 3D props and the cast ----------------
/** lid radius, hole radius, lid half thickness; the open holes in the road: round, square, second round one */
export const LR = 0.5, HR = 0.45, TH = 0.035, SQ = 0.45, HOLE: V3 = [0, 0, 0], SHOLE: V3 = [3.4, 0, 0], HOLE2: V3 = [-3.3, 0, 0];
/** pose of a lid: centre, tilt (0 = flat, PI/2 = standing upright), yaw, spin about its own axis */
export type LidPose = { p: V3; tilt: number; yaw: number; spin: number };
const UP = Math.PI / 2;
export const DAYX = 0.62; // where the round lid stands in the first shot
/** square lid: stands beside its hole, is lifted over it, turned to the diagonal, drops */
export const DROP = C.drops - 3;
export const squareLid = (f: number): LidPose => {
  const k = seg(f, C.lift - 5, C.lift + 10), t = seg(f, C.turn - 3, C.turn + 14), u = Math.max(0, f - DROP) / FPS;
  return { p: [SHOLE[0], lerp(SQ + 0.005, 0.74, k) - 7.5 * u * u, lerp(-0.62, 0, k)], tilt: UP, yaw: (Math.PI / 4) * t, spin: 0 };
};
/** below: the square lid comes down the shaft and lands next to the worker */
export const SLAM = C.below - 1, SHAFT: V3 = [SET_X.under - 0.45, 3.3, -0.35];
export const slamLid = (f: number): LidPose => {
  const u = Math.min(0, f - SLAM) / 9, w = f < SLAM ? 0 : Math.exp(-(f - SLAM) / 9) * Math.sin((f - SLAM) * 0.75);
  return { p: [SHAFT[0], SQ - 0.05 + 4.6 * u * u, SHAFT[2]], tilt: UP + 0.1 + 0.09 * w, yaw: Math.PI / 4 - 0.35, spin: f < SLAM ? 0 : 0.08 + 0.05 * w };
};
/** the round lid by day and at sunset */
export const JAM = C.fall - 1, FLOP = C.own + 6, TIP = C.but + 2, ROLL = C.roll - 6, STOP = C.back - 2, LAND = C.any + 4;
const SINK = LR - Math.sqrt(LR * LR - HR * HR);
export const roundLid = (id: number, f: number): LidPose => {
  if (id !== 3) return { p: [DAYX, LR, -0.5], tilt: UP, yaw: 2 * Math.PI * glide((f - C.looks) / (C.isnt - C.looks - 4)), spin: 0 };
  const k = seg(f, C.so - 8, C.so + 6), d = clamp01((f - C.fall + 9) / 8), z0 = -0.5;
  if (f < FLOP) { const j = f >= JAM ? 0.07 * Math.exp(-(f - JAM) / 7) * Math.sin((f - JAM) * 1.1) : 0; // over the hole, then stuck on its rim: it can not pass
    return { p: [0, lerp(lerp(LR, 0.84, k), LR - SINK, d * d), lerp(z0, 0, k)], tilt: UP + j, yaw: 0, spin: 2 * Math.PI * glide((f - C.same) / (C.so - 10 - C.same)) + j }; }
  if (f < TIP) { const u = clamp01((f - FLOP) / 8), a = UP * (1 - u * u), n = f - FLOP - 8, b = n > 0 ? 0.05 * Math.exp(-n / 4) * Math.abs(Math.sin(n * 0.8)) : 0;
    const pull = seg(f, C.weigh - 4, C.weigh + 8) * (1 - seg(f, C.carrying + 4, C.carrying + 12)) * (0.035 + 0.012 * Math.sin(f * 1.7)); const t = a + b + pull;
    return { p: [0, lerp(LR - SINK, TH, u) + LR * Math.sin(b + pull) * (u >= 1 ? 1 : 0), 0], tilt: t, yaw: 0, spin: 0 }; }
  const up = seg(f, TIP, ROLL - 1), g = seg(f, ROLL, STOP), x = lerp(0, HOLE2[0], g), dn = clamp01((f - STOP) / (LAND - STOP)), a = UP * up * (1 - dn * dn);
  const n = f - LAND, b = n > 0 ? 0.06 * Math.exp(-n / 5) * Math.abs(Math.sin(n * 0.7)) : 0, sp = x / LR;
  return { p: [x, TH + LR * Math.sin(a + b), -LR * (1 - Math.cos(a))], tilt: -(a + b), yaw: 0, spin: sp - 1.5 * (1 - Math.exp(-Math.max(0, f - STOP) / 12)) };
};
/** both hands on the rope that pulls at the flat lid */
export const ropeHand = (f: number): V3 => [0.012 * Math.sin(f * 1.9), 0.86 + 0.02 * Math.sin(f * 1.7), -0.62];
/** the valve the worker turns below the street */
export const VALVE: V3 = [SET_X.under + 1.12, 1.22, -0.95];
export const A5F = A5;
/** night town: the three-sided lids, along the way the water runs */
export const TRI = [-1.7, 0.4, 2.5, 4.6].map((x) => SET_X.town + x);

// ---------------- camera ----------------
export type Cam = { pos: V3; look: V3; fov: number; roll: number };
type Shot = Partial<Cam> & { pos: V3; look: V3 };
type Key = { f: number; dur?: number; s: (f: number) => Shot };
export const glide = (u: number) => { const x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10); };
const mix = (a: Cam, b: Cam, k: number): Cam => ({ pos: lerp3(a.pos, b.pos, k), look: lerp3(a.look, b.look, k), fov: lerp(a.fov, b.fov, k), roll: lerp(a.roll, b.roll, k) });
const full = (c: Shot): Cam => ({ fov: 40, roll: 0, ...c });
const run = (keys: Key[], f: number) => {
  let cur = full(keys[0].s(f));
  for (let i = 1; i < keys.length; i++) { const k = keys[i]; if (f < k.f) break; cur = mix(cur, full(k.s(f)), glide((f - k.f) / (k.dur ?? 26))); }
  return cur;
};
/** hold: creeping dolly toward the look point, `rate` per frame */
const H = (f0: number, pos: V3, look: V3, fov: number, rate = 0.002, roll = 0) => (f: number): Shot => {
  const k = Math.exp(-rate * Math.max(0, f - f0));
  return { pos: lerp3(look, pos, k), look, fov, roll };
};
const XS = SHOLE[0], XU = SET_X.under, XT = SET_X.town;
const R0: Shot = { pos: [0.34, 1.95, 3.85], look: [0.25, 0.84, -0.2], fov: 42, roll: 0 };
const lidX = (f: number) => roundLid(3, f).p[0];
const CAMS: Record<number, Key[]> = {
  1: [
    { f: 0, s: H(0, R0.pos, R0.look, 42, 0.003) },
    { f: 14, dur: C.round - 4, s: H(14, [0.1, 2.7, 3.5], [0.3, 0.92, -0.2], 42, 0.0012, -0.05) },          // up and over the open hole
    { f: C.looks - 4, dur: 26, s: H(C.looks, [0.75, 1.4, 3.5], [0.34, 0.9, -0.4], 42, 0.0015, 0.03) },          // the lid shows off
    { f: C.try1 - 6, dur: 34, s: H(C.square, [XS + 0.3, 1.65, 3.5], [XS + 0.05, 0.92, -0.4], 42, 0.0012, 0.02) },   // along the street to the square one
    { f: C.wider - 8, dur: 26, s: H(C.wider, [XS + 0.1, 1.05, 2.7], [XS, 0.84, -0.5], 42, 0.0012) },
    { f: C.lift - 8, dur: 30, s: H(C.lift, [XS - 0.35, 2.1, 3.3], [XS, 0.8, -0.2], 42, 0.0012, -0.04) },
    { f: DROP - 2, dur: 26, s: H(DROP, [XS - 0.12, 2.95, 2.95], [XS, 0.68, -0.3], 42, 0.0012, -0.05) },             // look down the hole
  ],
  2: [
    { f: A2 - 6, s: H(A2 - 6, [XU + 0.35, 1.0, 4.9], [XU + 0.1, 1.9, -0.6], 44, 0.0015) },
    { f: A2 - 2, dur: 30, s: H(A2, [XU + 0.5, 1.5, 4.5], [XU + 0.18, 1.12, -0.6], 44, 0.0015, 0.03) },            // from the shaft down to the worker
    { f: C.below + 8, dur: 24, s: H(C.below, [XU + 0.45, 1.4, 3.5], [XU + 0.18, 1.12, -0.6], 42, 0.0025, 0.04) },
  ],
  3: [
    { f: A3 - 6, s: H(A3 - 6, [0.45, 1.5, 3.5], [0.1, 0.92, -0.4], 42, 0.002) },
    { f: C.same - 8, dur: 26, s: H(C.same, [0.05, 1.2, 2.75], [0.02, 0.84, -0.4], 42, 0.001) },
    { f: C.so - 8, dur: 28, s: H(C.so, [-0.5, 2.0, 3.2], [-0.02, 0.7, -0.2], 42, 0.0015, -0.04) },
    { f: C.weigh - 10, dur: 28, s: H(C.weigh, [0.4, 1.45, 3.5], [0.02, 0.86, -0.4], 42, 0.002, 0.04) },
    { f: C.but - 6, dur: 28, s: (f) => ({ pos: [lidX(f) + 0.35, 1.5, 4.0], look: [lidX(f) + 0.2, 0.82, -0.5], fov: 42, roll: 0.02 }) },  // rolls along with it
    { f: C.back + 4, dur: 28, s: H(C.back, [HOLE2[0] + 0.28, 2.3, 4.0], [HOLE2[0] + 0.09, 0.8, -0.4], 42, 0.001, -0.03) },
  ],
  4: [
    { f: A4 - 6, s: H(A4 - 6, [XT - 1.6, 1.9, 5.0], [XT - 0.9, 1.35, -1.0], 44, 0.0015) },
    { f: C.one - 6, dur: C.triangles - C.one + 16, s: H(C.one, [XT + 0.6, 3.1, 3.7], [XT + 0.45, 0.6, -0.3], 48, 0.001, -0.03) },
    { f: C.pointing - 6, dur: 44, s: H(C.pointing, [XT + 2.15, 3.1, 3.9], [XT + 1.95, 0.6, -0.3], 48, 0.001, 0.03) },              // along the flow
  ],
  5: [
    { f: A5 - 6, s: H(A5 - 6, [XU - 0.25, 0.8, 3.4], [XU - 0.66, 2.65, -0.6], 44, 0.002, -0.03) },                    // up at the round lid
    { f: C.job + 2, dur: 36, s: H(C.job, [XU + 0.3, 1.35, 4.6], [XU + 0.12, 1.45, -0.6], 44, 0.0015, 0.02) },
    { f: C.down - 12, dur: 24, s: H(C.down, [XU + 0.62, 1.4, 3.3], [XU + 0.32, 1.12, -0.6], 42, 0.002) },
  ],
  6: [{ f: 0, s: () => R0 }],
};
const KICKS: [number, number][] = [[SLAM, 2.0], [JAM, 1.0], [FLOP + 8, 1.2], [LAND, 0.9]];
export const kickAt = (f: number) => {
  let a = 0;
  for (const [f0, g] of KICKS) { const n = Math.floor(f - f0); if (n >= 0 && n < 7) a += g * (n % 2 ? -1 : 1) * (1 - n / 7) ** 1.5; }
  return a;
};
/** a little more air around the bigger heads */
const ROOM = 1.05;
export const camAt = (id: number, f: number): Cam => {
  const c0 = run(CAMS[id], f), c = { ...c0, fov: c0.fov * ROOM }, a = kickAt(f);
  if (!a) return c;
  const d: V3 = [c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]];
  const L = Math.hypot(...d), h = Math.hypot(d[0], d[2]) || 1, m = (5 / 640) * Math.tan((c.fov * Math.PI) / 360) * L * a;
  return { ...c, look: [c.look[0] - (d[2] / h) * m, c.look[1] + 0.8 * m, c.look[2] + (d[0] / h) * m], roll: c.roll + a * 0.006 };
};

// ---------------- lens (blur px at 1080 wide; 0 = everything sharp) ----------------
export type Dof = { f: number; dur?: number; cInf: number; focus?: V3 };
export const DOF: Dof[] = [
  { f: 0, cInf: 8, focus: [0.2, 1.0, -0.5] },
  { f: C.try1, dur: 30, cInf: 8, focus: [SHOLE[0], 1.0, -0.5] },
  { f: A2, cInf: 5, focus: [XU + 0.3, 1.2, -0.5] },
  { f: A3, cInf: 9, focus: [0, 1.0, -0.5] },
  { f: C.but, dur: 20, cInf: 7, focus: [-1.6, 1.0, -0.5] },
  { f: C.back, dur: 16, cInf: 7, focus: [HOLE2[0], 0.8, -0.4] },
  { f: A4, cInf: 0 },
  { f: A5, cInf: 5, focus: [XU + 0.2, 1.5, -0.5] },
  { f: A6, cInf: 8, focus: [0.2, 1.0, -0.5] },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)], k = d.dur ? smooth((f - d.f) / d.dur) : 1;
  const fo = d.focus && p.focus ? lerp3(p.focus, d.focus, k) : d.focus ?? p.focus;
  return { cInf: lerp(p.cInf, d.cInf, k), focus: d.cInf > 0 || k < 1 ? fo : undefined };
};

