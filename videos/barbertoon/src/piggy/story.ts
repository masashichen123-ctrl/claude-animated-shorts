// "Why do we keep money in a pig?" (1069 frames, 30 fps, timed to videos/piggybank/voice/words.json)
// Camera rules: no cuts inside a place, only smootherstep glides between beats; 6-8 f crossfades between places; every hold
// creeps in; small tilts on dramatic beats; 7 f flip-shakes on impacts. The last frame is the first frame (seamless loop).
export const FPS = 30;
export const TOTAL = 1069;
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
export type SetName = "room" | "village" | "hall" | "java" | "museum";
export const SET_X: Record<SetName, number> = { room: 0, village: 400, hall: 800, java: 1200, museum: 1600 };
export type Light = "day" | "golden" | "box" | "night";
export type ShotDef = { id: number; a: number; b: number; light: Light; set: SetName };
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 103, light: "day", set: "room" },
  { id: 2, a: 103, b: 341, light: "day", set: "village" },
  { id: 3, a: 341, b: 488, light: "box", set: "hall" },
  { id: 4, a: 488, b: 744, light: "night", set: "java" },
  { id: 5, a: 744, b: 1000, light: "night", set: "museum" },
  { id: 6, a: 1000, b: 1054, light: "night", set: "room" },
  { id: 7, a: 1054, b: TOTAL, light: "day", set: "room" },
];
export const XFADE: Record<number, number> = { 2: 8, 3: 6, 4: 8, 5: 8, 6: 8, 7: 12 };
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- motion shared by the 3D props and the cast ----------------
const XV = SET_X.village, XH = SET_X.hall, XJ = SET_X.java, XM = SET_X.museum;
/** the bedroom: pig on the desk (feet), its size, the storybook (hinge) */
export const DESK = 0.5, PIG: V3 = [-0.3, DESK, 0.2], PS = 0.55, BOOK: V3 = [0.42, DESK, 0.44], BS = 0.42;
const TOP = DESK + 0.9 * PS;
/** the girl's coin: centre, and whether it is in her hand / visible */
export const coinRoom = (f: number): { p: V3; on: boolean; held: boolean } => {
  const x = PIG[0], z = PIG[2] - 0.03, hold = TOP + 0.17;
  if (f < 500) { const u = clamp01((f - 32) / 6), y = hold - (hold - TOP + 0.09) * u * u; return { p: [x, f < 32 ? hold + 0.012 * Math.sin(f * 0.3) * clamp01(f / 6) : y, z], on: f < 38, held: f < 32 }; }
  const k = seg(f, 1026, 1046); return { p: [lerp(0.2, x, k), lerp(DESK + 0.09, hold, k) + 0.24 * Math.sin(Math.PI * k), lerp(0.44, z, k)], on: true, held: f > 1021 };
};
/** storybook covers: PI = shut, 0 = lying open; hinge at BOOK / HBOOK */
export const coverRoom = (f: number) => (f < 500 ? Math.PI * (1 - seg(f, 52, 66)) : Math.PI);
export const HBOOK: V3 = [XH - 0.1, 0.8, 0.7];
export const coverHall = (f: number) => 0.03 + (Math.PI - 0.1) * clamp01((f - 344) / 11) ** 2;
export const tipOf = (h: V3, s: number, a: number): V3 => [h[0] - Math.cos(a) * 1.0 * s, h[1] + Math.sin(a) * 1.0 * s, h[2] + 0.3 * s];
/** village: coins into jars (frame of the drop, jar index), the sign, the clay pig on the wheel */
export const JARS = [-3.3, -2.55, -1.8, -1.05], DROPS: [number, number][] = [[128, 0], [146, 1], [163, 2]];
export const WHEEL: V3 = [XV + 2.5, 0.66, 0.15], SLAM = 295;
export const spinV = (f: number) => (f < 250 ? f * 0.5 : 125 + (f < 284 ? (f - 250) * 0.9 : 30.6));
/** records hall: drawer pulled out (0..1), ladder x */
export const drawer = (f: number) => pop(f, 430, 14), ladderX = (f: number) => XH - 4.4 + 4.6 * seg(f, 368, 412);
export const DRAWER: V3 = [XH + 2.15, 0.98, -1.1];
/** Java: stall counter height, hero pig, the blow */
export const COUNTER = 0.62, HERO: V3 = [XJ, COUNTER, 0.1], HS = 0.58, HIT = 713;
export const coinJava = (f: number) => { const u = clamp01((f - 589) / 7), y0 = COUNTER + 0.9 * HS + 0.2; return { y: y0 - 0.29 * u * u, on: f > 540 && f < 596, held: f < 589 }; };
/** mallet: hand position and direction of the handle (radians, 0 = pointing right) */
export const mallet = (f: number): { p: V3; a: number } => {
  const mx = HERO[0] - 0.82, top = COUNTER + 0.9 * HS, low: V3 = [mx + 0.34, 0.36, -0.42], up: V3 = [mx + 0.42, 1.5, -0.2], back: V3 = [mx + 0.36, 1.66, -0.2], hit: V3 = [HERO[0] - 0.4, top + 0.1, 0.1];
  const L = (a: V3, b: V3, k: number): V3 => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
  if (f < 684) { const k = seg(f, 664, 684); return { p: L(low, up, k), a: lerp(1.3, 1.45, k) }; }
  if (f < 707) { const k = seg(f, 686, 706); return { p: L(up, back, k), a: lerp(1.45, 2.0, k) }; }
  if (f < HIT + 9) { const k = clamp01((f - 706) / 7) ** 2; return { p: L(back, hit, k), a: lerp(2.0, -0.12, k) }; }
  const k = seg(f, HIT + 9, HIT + 21); return { p: L(hit, up, k), a: lerp(-0.12, 1.35, k) };
};
/** museum: case light, scroll length */
export const CASE: V3 = [XM + 0.9, 0.95, 0], caseLit = (f: number) => pop(f, 784, 6);
export const SCROLL: V3 = [XM + 2.95, 1.2, 0.55], scrollL = (f: number) => 0.12 + 1.75 * seg(f, 970, 991);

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
const R0: Shot = { pos: [0.02, 1.3, 3.05], look: [-0.01, 0.95, 0.12], fov: 40, roll: 0 };
const CAMS: Record<number, Key[]> = {
  1: [
    { f: 0, s: H(0, R0.pos, R0.look, 40, 0.004) },
    { f: 20, dur: 24, s: H(20, [0.0, 1.22, 2.86], [0.02, 0.92, 0.12], 40, 0.0025, -0.03) },      // into the pig's face
    { f: 48, dur: 30, s: H(48, [0.5, 1.8, 2.95], [0.36, 0.86, 0.2], 42, 0.0025, 0.04) },           // up and over: the storybook
  ],
  2: [
    { f: 99, s: H(99, [XV - 3.6, 1.95, 5.4], [XV - 2.6, 1.0, 0], 42, 0.002) },
    { f: 101, dur: 80, s: H(101, [XV - 1.0, 1.7, 4.3], [XV - 1.5, 1.05, -0.2], 42, 0.002, 0.02) }, // along the jars
    { f: 176, dur: 30, s: H(176, [XV + 0.15, 1.6, 6.0], [XV + 0.37, 1.45, -0.6], 40, 0.0016, -0.03) }, // the sign
    { f: 220, dur: 30, s: H(220, [XV + 2.3, 1.85, 6.9], [XV + 2.93, 1.12, 0], 42, 0.0007, 0.03) },     // potter
    { f: 278, dur: 18, s: H(278, [XV + 2.8, 1.65, 4.6], [XV + 2.58, 1.02, 0], 42, 0.0035, -0.03) },
    { f: 306, dur: 30, s: H(306, [XV + 2.35, 2.0, 7.4], [XV + 2.62, 1.5, 0], 46, 0.0022) },
  ],
  3: [
    { f: 337, s: H(337, [XH + 0.45, 1.9, 4.9], [XH + 0.42, 1.12, 0.5], 44, 0.003) },
    { f: 356, dur: 30, s: H(356, [XH - 0.9, 2.1, 5.4], [XH - 0.9, 1.55, -2.0], 48, 0.0022, -0.02) }, // crane up: the shelves
    { f: 418, dur: 26, s: H(418, [XH + 2.1, 2.2, 4.75], [XH + 2.16, 1.15, -1.0], 44, 0.0013, 0.03) }, // into the drawer
  ],
  4: [
    { f: 484, s: H(484, [XJ + 5.5, 7.6, 19], [XJ - 2, 5.2, -14], 46, 0.003) },
    { f: 487, dur: 72, s: H(487, [XJ + 0.15, 1.75, 5.4], [XJ, 1.15, -0.1], 42, 0.002) },           // down to the stall
    { f: 574, dur: 26, s: H(574, [XJ + 0.42, 1.6, 3.4], [XJ + 0.38, 1.08, 0.05], 42, 0.0008, 0.03) },
    { f: 664, dur: 28, s: H(664, [XJ - 0.1, 1.7, 5.3], [XJ, 1.15, 0], 42, 0.0026, -0.04) },
    { f: 722, dur: 18, s: H(722, [XJ + 0.05, 1.7, 5.6], [XJ, 1.12, 0], 44, 0.0026) },
  ],
  5: [
    { f: 740, s: H(740, [XM - 3.4, 1.65, 3.4], [XM - 3.0, 1.25, -0.6], 42, 0.002) },
    { f: 743, dur: 26, s: H(743, [XM - 2.6, 1.6, 3.2], [XM - 2.45, 1.22, -0.6], 42, 0.002) },
    { f: 764, dur: 28, s: H(764, [XM + 0.55, 1.75, 3.2], [XM + 0.9, 1.3, 0], 42, 0.002, 0.02) },         // past the broken ones
    { f: 818, dur: 26, s: H(818, [XM + 0.75, 1.7, 4.9], [XM + 0.95, 1.98, 0], 46, 0.002, -0.02) },       // up to the thought
    { f: 868, dur: 22, s: H(868, [XM + 0.85, 1.62, 2.7], [XM + 0.9, 1.32, 0], 40, 0.0026, 0.02) },
    { f: 892, dur: 26, s: H(892, [XM + 0.95, 1.65, 5.75], [XM + 0.88, 1.25, 0], 44, 0.0008, -0.02) },
    { f: 948, dur: 22, s: H(948, [XM + 2.55, 1.75, 5.2], [XM + 2.62, 1.12, 0.2], 44, 0.0016, 0.02) },     // the scroll
  ],
  6: [
    { f: 996, s: H(996, [0.5, 1.4, 3.6], [0.12, 0.95, 0], 42, 0.002, 0.02) },
    { f: 1000, dur: 68, s: () => R0 },
  ],
  7: [
    { f: 996, s: H(996, [0.5, 1.4, 3.6], [0.12, 0.95, 0], 42, 0.002, 0.02) },
    { f: 1000, dur: 68, s: () => R0 },
  ],
};
const KICKS: [number, number][] = [[37, 0.5], [SLAM, 1.1], [355, 1.0], [HIT, 1.8], [991, 0.4]];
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
  { f: 0, cInf: 8, focus: [PIG[0], 0.85, 0.45] },
  { f: 103, cInf: 0 },
  { f: 182, dur: 20, cInf: 9, focus: [XV + 0.35, 1.6, -0.6] },
  { f: 224, dur: 20, cInf: 0 },
  { f: 341, cInf: 10, focus: [XH + 0.3, 1.0, 0.6] },
  { f: 360, dur: 20, cInf: 0 },
  { f: 426, dur: 18, cInf: 8, focus: [XH + 2.15, 1.2, -0.9] },
  { f: 488, cInf: 0 },
  { f: 560, dur: 20, cInf: 10, focus: [XJ, 1.0, 0.2] },
  { f: 744, cInf: 7, focus: [XM, 1.2, -0.2] },
  { f: 1000, cInf: 8, focus: [PIG[0], 0.85, 0.45] },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)], k = d.dur ? smooth((f - d.f) / d.dur) : 1;
  const fo = d.focus && p.focus ? lerp3(p.focus, d.focus, k) : d.focus ?? p.focus;
  return { cInf: lerp(p.cInf, d.cInf, k), focus: d.cInf > 0 || k < 1 ? fo : undefined };
};

