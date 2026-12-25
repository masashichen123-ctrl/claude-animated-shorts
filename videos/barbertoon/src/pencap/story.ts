// "Why do pen caps have a hole?" (30 fps, timed to videos/pencap/voice/words.json through cues.ts)
// Camera rules: no cuts inside a place, only smootherstep glides between beats; 6-8 f crossfades between places; every hold
// creeps in; small tilts on dramatic beats; 7 f flip-shakes on impacts. The last frame is the first frame (seamless loop).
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
export type SetName = "klass" | "office" | "gate" | "lab";
export const SET_X: Record<SetName, number> = { klass: 0, office: 400, gate: 800, lab: 1200 };
export type Light = "day" | "golden" | "box" | "night";
export type ShotDef = { id: number; a: number; b: number; light: Light; set: SetName };
const A2 = C.meet - 8, A3 = C.goes + 14, A4 = C.standard - 10, A5 = C.ink2 - 8;
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: A2, light: "day", set: "klass" },
  { id: 2, a: A2, b: A3, light: "box", set: "office" },
  { id: 3, a: A3, b: A4, light: "night", set: "gate" },
  { id: 4, a: A4, b: A5, light: "night", set: "lab" },
  { id: 5, a: A5, b: TOTAL, light: "day", set: "klass" },
];
export const XFADE: Record<number, number> = { 2: 8, 3: 8, 4: 8, 5: 8 };
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- motion shared by the 3D props and the cast ----------------
const XO = SET_X.office, XG = SET_X.gate, XL = SET_X.lab;
/** classroom: the big pen stands on the desk (base), cap on top; its side hole */
export const DESK = 0.5, PEN: V3 = [-0.3, DESK, 0.2], PH = 1.12, CAPY = DESK + 0.62, CR = 0.16, TOP: V3 = [PEN[0], DESK + PH, PEN[2]], SIDE: V3 = [PEN[0] + 0.03, DESK + 0.36, PEN[2] + 0.125];
/** the ink drop: feet position, size, visible */
export const dropAt = (f: number): { p: V3; s: number; on: boolean } => {
  if (f < 600) {
    const up = pop(f, C.ink - 3, 9), dn = seg(f, C.hole2 + 6, C.hole2 + 15); const y = lerp(-0.34, -0.03, up) - 0.34 * dn;
    return { p: [TOP[0], TOP[1] + y, TOP[2]], s: 0.62, on: f >= C.ink - 3 && dn < 0.99 };
  }
  const k = clamp01((f - C.tiny) / 12) * (1 - clamp01((f - TOTAL + 20) / 11)), hop = Math.sin(Math.PI * k) * 0.22; // squeezes out of the side hole and lands on the desk
  return { p: [lerp(SIDE[0], 0.12, k), lerp(SIDE[1] - 0.05, DESK, k * k) + hop, lerp(SIDE[2], 0.62, k)], s: lerp(0.12, 0.62, smooth(k)), on: f >= C.tiny && f < TOTAL - 9 };
};
/** pupils in class: x of the desks */
export const PUPILS = [2.3, 3.15, 4.0], PZ = -0.75;
/** office: table edge, seats, chart */
export const TAB = 0.72, SEATS = [-0.92, 0.04, 1.0], CHART: V3 = [XO + 2.82, 1.45, -0.75];
/** gate: the two openings (centre), radius; the giant cap flying in: centre of its top disc, spin, plugged at PLUG */
export const FOOD: V3 = [XG - 1.15, 1.25, -1.5], AIR: V3 = [XG + 1.15, 1.25, -1.5], GR = 0.82, PLUG = C.pipe + 2;
export const capFly = (f: number): { p: V3; rx: number; ry: number } => {
  const u = clamp01((f - (PLUG - 26)) / 26), k = u * u * (3 - 2 * u);
  return { p: [lerp(XG + 0.2, AIR[0], k), lerp(5.2, AIR[1], u * u) , lerp(1.6, AIR[2] + 0.42, k)], rx: (1 - k) * 3.6, ry: (1 - k) * -1.1 };
};
/** the light behind the hole */
export const holeLit = (f: number) => pop(f, C.hole3 - 2, 7);
/** each puff of air slips through the hole: first frame */
export const slip = (i: number) => C.squeeze - 4 + i * 11;
/** lab: bench height, bottles, the frame each one lights up */
export const BENCH = 0.85, BOTX = Array.from({ length: 8 }, (_, i) => XL - 0.95 + 0.36 * i);
export const fillAt = (i: number) => C.much - 4 + Math.round((i * (C.minute + 6 - C.much)) / 7.5);
export const DOC = XL + 4.3;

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
const R0: Shot = { pos: [0.1, 1.6, 3.12], look: [0.06, 1.17, 0.1], fov: 42, roll: 0 };
const CAMS: Record<number, Key[]> = {
  1: [
    { f: 0, s: H(0, R0.pos, R0.look, 42, 0.003) },
    { f: 12, dur: C.hole - 8, s: H(12, [0.06, 3.0, 2.3], [0.06, 1.36, 0.02], 42, 0.0008, -0.04) },      // crane up and over the cap: look into the hole
    { f: C.guess, dur: 28, s: H(C.guess, [0.08, 1.95, 3.0], [0.07, 1.42, 0.05], 42, 0.0008, 0.03) },        // the ink pops out
    { f: C.wrong - 8, dur: 18, s: H(C.wrong, [-0.03, 2.4, 3.0], [0.03, 1.42, 0.05], 42, 0.0008, -0.03) },
    { f: C.real - 4, dur: 26, s: H(C.real, [0.35, 1.45, 2.9], [0.3, 1.12, -0.1], 42, 0.0025) },             // us
    { f: C.chew + 2, dur: 34, s: H(C.chew, [3.05, 1.8, 4.7], [3.15, 1.0, -0.7], 46, 0.001, 0.03) },          // along the pupils
  ],
  2: [
    { f: C.meet - 14, s: H(C.meet - 14, [XO - 0.8, 1.9, 6.3], [XO - 0.1, 1.45, -0.6], 46, 0.0015) },
    { f: C.meet - 12, dur: 46, s: H(C.meet, [XO + 0.12, 1.8, 5.5], [XO + 0.05, 1.5, -0.6], 46, 0.001, 0.02) },
    { f: C.once - 2, dur: 30, s: H(C.once, [XO + 1.95, 1.75, 6.1], [XO + 2.05, 1.32, -0.6], 46, 0.001, -0.02) },
    { f: C.moment - 12, dur: 22, s: H(C.moment, [XO + 1.05, 1.62, 2.5], [XO + 1.0, 1.42, -0.6], 42, 0.003, 0.05) },
    { f: C.goes, dur: 24, s: H(C.goes, [XO + 1.0, 1.46, 0.9], [XO + 1.0, 1.36, -0.6], 42, 0.004, 0.05) },   // into the mouth
  ],
  3: [
    { f: A3 - 6, s: H(A3 - 6, [XG + 0.1, 2.1, 8.1], [XG + 0.05, 1.55, -1], 46, 0.001) },
    { f: PLUG + 4, dur: 30, s: H(PLUG, [XG + 1.3, 1.75, 5.0], [XG + 1.55, 1.2, -1], 46, 0.0015, -0.03) },
    { f: C.hole3 - 10, dur: 26, s: H(C.hole3, [XG + 1.45, 1.6, 4.7], [XG + 1.42, 1.2, -1], 42, 0.0012, 0.03) },
    { f: C.stuck - 8, dur: 28, s: H(C.stuck, [XG + 1.95, 1.8, 5.1], [XG + 1.7, 1.1, -1], 46, 0.0018, 0.02) },
  ],
  4: [
    { f: A4 - 6, s: H(A4 - 6, [XL - 0.5, 1.8, 6.4], [XL - 0.4, 1.4, -0.4], 46, 0.001) },
    { f: C.much - 8, dur: C.minute - C.much + 14, s: H(C.much, [XL + 1.0, 1.75, 5.4], [XL + 0.95, 1.4, -0.4], 46, 0.001, 0.02) }, // along the bottles
    { f: C.buys - 4, dur: 34, s: H(C.buys, [DOC - 0.02, 1.7, 5.0], [DOC + 0.1, 1.25, -0.4], 44, 0.0018, -0.02) },
  ],
  5: [
    { f: A5 - 6, s: H(A5 - 6, [0.6, 1.75, 3.3], [0.08, 1.05, 0.1], 42, 0.002) },
    { f: C.look - 4, dur: 34, s: H(C.look, [0.22, 1.2, 3.05], [0.08, 0.98, 0.12], 40, 0.0012, 0.03) },      // the side of the pen
    { f: C.one - 6, dur: 28, s: H(C.one, [0.06, 1.45, 3.15], [0.09, 1.05, 0.12], 42, 0.001, -0.02) },
    { f: C.other - 8, dur: TOTAL - C.other + 8, s: () => R0 },
  ],
};
const KICKS: [number, number][] = [[C.wrong, 0.6], [PLUG, 1.8]];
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
  { f: 0, cInf: 8, focus: [PEN[0], 1.5, 0.3] },
  { f: C.real - 4, dur: 20, cInf: 9, focus: [0.32, 1.3, -0.25] },
  { f: C.chew + 4, dur: 26, cInf: 5, focus: [3.15, 1.2, -0.7] },
  { f: A2, cInf: 0 },
  { f: C.moment - 10, dur: 18, cInf: 9, focus: [XO + 1, 1.4, -0.55] },
  { f: A3, cInf: 0 },
  { f: C.hole3 - 8, dur: 20, cInf: 7, focus: [AIR[0], AIR[1], -1] },
  { f: C.stuck - 6, dur: 20, cInf: 0 },
  { f: A4, cInf: 7, focus: [XL, 1.2, -0.2] },
  { f: A5, cInf: 8, focus: [PEN[0], 1.0, 0.3] },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)], k = d.dur ? smooth((f - d.f) / d.dur) : 1;
  const fo = d.focus && p.focus ? lerp3(p.focus, d.focus, k) : d.focus ?? p.focus;
  return { cInf: lerp(p.cInf, d.cInf, k), focus: d.cInf > 0 || k < 1 ? fo : undefined };
};

