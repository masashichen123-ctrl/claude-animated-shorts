// "Why is there a tiny table in your pizza?" (1026 frames, 30 fps, timed to videos/pizzatable/TIMING.md)
// Camera rules: no cuts inside a place, only smootherstep glides (18-40 f) between beats; 8 f crossfades between places;
// every hold creeps in by 0.12-0.30 % per frame; 4-5 degree tilts on dramatic beats; 7 f flip-shakes on impacts.
export const FPS = 30;
export const TOTAL = 1026;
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
export type SetName = "plaza" | "box" | "ba" | "ny" | "sea" | "garden";
export const SET_X: Record<SetName, number> = { plaza: 0, box: 400, ba: 800, ny: 1200, sea: 1600, garden: 2000 };
export type Light = "day" | "golden" | "box" | "night";
export type ShotDef = { id: number; a: number; b: number; light: Light; set: SetName };
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 137, light: "day", set: "plaza" },
  { id: 2, a: 137, b: 301, light: "box", set: "box" },
  { id: 3, a: 301, b: 481, light: "night", set: "ba" },
  { id: 4, a: 481, b: 698, light: "day", set: "ny" },
  { id: 5, a: 698, b: 859, light: "golden", set: "sea" },
  { id: 6, a: 859, b: TOTAL, light: "night", set: "garden" },
];
export const XFADE: Record<number, number> = { 2: 6, 3: 8, 4: 8, 5: 8, 6: 8 };
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- prop motion shared by the world (3D props) and the cast (hands) ----------------
const XB = SET_X.box, XA = SET_X.ba, XN = SET_X.ny, XS = SET_X.sea, XG = SET_X.garden;
/** plaza: pizza box on the table */
export const BOX_A = { y: 0.8, z: 0.2, half: 0.43, h: 0.1 };
export const MINI_R = 0.115, MINI_H = 0.12;
/** the tiny table on the pizza, pulled out by dad's hand (its base point) */
export const miniA = (f: number): V3 => {
  const poke = f > 26 && f < 44 ? 0.012 * Math.sin((f - 26) * 1.4) * (1 - (f - 26) / 18) : 0;
  const k = seg(f, 72, 88), hold = seg(f, 90, 102);
  return [lerp(poke, -0.28, k) + 0.02 * hold, lerp(0.862, 1.26, k) + 0.3 * hold, lerp(0.2, 0.05, k) - 1.05 * hold];
};
/** lid angle (radians, 0 = shut, 3 = lying back) */
export const lidA = (f: number) => {
  if (f < 88) return 3.04;
  if (f < 102) return lerp(3.04, 1.0, seg(f, 88, 101)) + 0.05 * Math.sin(f * 0.9) * seg(f, 95, 99);
  if (f < 107) return lerp(1.0, 0, ((f - 102) / 5) ** 2);
  const c = f < 137 ? Math.max(0, Math.sin(((f - 107) / 8) * Math.PI * 2 - 1.2)) * 0.42 * seg(f, 108, 112) : 0;
  return c;
};
/** inside the box: how far the soaked lid has sunk (0 .. 1) and how wet it is */
export const sinkB = (f: number) => {
  let s = 0.12 * seg(f, 209, 250) + 0.5 * seg(f, 251, 276);
  if (f > 262 && f < 284) s -= 0.05 * Math.sin((f - 262) * 0.55) ** 2;
  return s + 0.5 * clamp01((f - 283) / 5) ** 2 - 0.03 * Math.sin(clamp01((f - 288) / 12) * Math.PI);
};
export const wetB = (f: number) => seg(f, 184, 240);
/** Buenos Aires: the box on the cafe table */
export const BOX_C = { y: 0.8, z: 0.12, half: 0.4, h: 0.145 };
export const lidC = (f: number) => 1.75 * seg(f, 374, 392) * (1 - seg(f, 403, 415)) + (f < 374 ? 0.05 * seg(f, 338, 344) * (1 - seg(f, 350, 356)) : 0);
export const sagC = (f: number) => (f < 400 ? 0.078 : 0.0) + (f >= 427 ? 0.03 * Math.exp(-(f - 427) / 5) * Math.cos((f - 427) * 0.9) : 0);
export const miniC = (f: number): V3 => {
  const inn = seg(f, 377, 397);
  return [XA + lerp(0.42, 0, inn), 0.853 + 0.42 * Math.sin((1 - inn) * 1.35), lerp(-0.1, BOX_C.z, inn)];
};
/** New York: the round table from Argentina (slides in) and hers */
export const DESK = { y: 0.82, z: 0.05 };
export const herMini = (f: number): V3 => {
  const down = seg(f, 566, 578), up = seg(f, 612, 628);
  const desk: V3 = [XN + 0.13, DESK.y, DESK.z + 0.12];
  return up > 0 ? lerp3(desk, [XN - 0.05, 1.42, -0.3], up) : lerp3([XN - 0.07, 1.16, -0.2], desk, down);
};
/** sea front: how far the giant lid is held up by the hero */
export const lidE = (f: number) => lerp(0.62, 0.05, seg(f, 700, 717)) + 0.42 * pop(f, 718, 9);
/** garden: the girl's path, where the tiny table is */
export const DOLLS: V3 = [XG + 2.6, 0, 0.5];
export const GSC = 1; // dolls' card scale lives in cast.ts
export const girlX = (f: number) => XG + lerp(-3.1, -1.2, smooth((f - 853) / 21)) + 3.55 * smooth((f - 905) / 26);
export const miniF = (f: number): V3 | null => (f < 929 ? null : f < 943 ? lerp3([XG + 2.59, 0.42, -0.6], DOLLS, seg(f, 932, 942)) : DOLLS);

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
const CAMS: Record<number, Key[]> = {
  1: [
    { f: 0, s: H(0, [0.2, 2.02, 2.95], [0.01, 1.06, -0.45], 43, 0.0022, -0.02) },          // everyone stares at it
    { f: 13, dur: 24, s: H(13, [0.32, 2.05, 2.35], [0, 0.89, 0.26], 20, 0.003, 0.03) },   // tilt down to the tiny table
    { f: 48, dur: 26, s: H(48, [-0.3, 1.85, 2.95], [-0.02, 1.16, -0.5], 47, 0.002, 0) }, // back up: dad pulls it out
    { f: 84, dur: 20, s: H(84, [0.8, 1.6, 3.45], [0.06, 1.16, -0.15], 46, 0.0025, -0.075) }, // the box wakes up
  ],
  2: [
    { f: 133, s: (f) => ({ ...H(133, [XB - 2.2, 1.35, 4.4], [XB - 0.9, 1.45, -1.8], 46, 0.0015)(f) }) },
    { f: 139, dur: 40, s: H(139, [XB + 0.9, 1.6, 5.2], [XB + 0.05, 1.65, -1.8], 46, 0.0022) },      // truck along the sauna
    { f: 196, dur: 28, s: H(196, [XB + 0.5, 1.1, 4.4], [XB, 2.7, -2.4], 50, 0.0018, 0.03) },         // tilt up to the wet lid
    { f: 236, dur: 24, s: H(236, [XB - 0.4, 1.4, 4.9], [XB, 1.45, -2.0], 46, 0.0028, -0.07) },       // down again: it sinks
    { f: 283, dur: 18, s: H(283, [XB, 0.95, 4.6], [XB, 0.75, -1.8], 40, 0.003, 0.0) },
  ],
  3: [
    { f: 297, s: H(297, [XA + 9, 17, 24], [XA - 2, 7, -40], 46, 0.002) },                          // over the roofs
    { f: 299, dur: 40, s: H(299, [XA + 0.55, 1.75, 3.2], [XA, 1.42, -0.6], 40, 0.0022) },           // crane down to the inventor
    { f: 370, dur: 24, s: H(370, [XA - 0.4, 1.9, 2.6], [XA, 0.98, 0.1], 27, 0.0025, 0.03) },        // tilt down to the box
    { f: 410, dur: 24, s: H(410, [XA + 0.9, 1.55, 3.1], [XA + 0.05, 1.2, -0.3], 40, 0.0025, -0.07) }, // it holds
    { f: 438, dur: 22, s: H(442, [XA - 0.1, 1.65, 4.4], [XA + 0.52, 1.3, -0.7], 40, 0.0024, 0) },    // never got rich
  ],
  4: [
    { f: 477, s: H(477, [XN + 3.4, 10.5, 15], [XN - 3, 19, -60], 48, 0.002) },                     // skyline
    { f: 484, dur: 40, s: H(484, [XN + 0.35, 1.72, 3.75], [XN, 1.3, -0.55], 42, 0.0022) },             // tilt down to the desk
    { f: 562, dur: 24, s: H(562, [XN + 0.3, 2.15, 2.4], [XN - 0.015, 0.87, 0.24], 28, 0.0028, 0.03) },      // two tables side by side
    { f: 608, dur: 26, s: H(608, [XN + 0.55, 1.5, 2.85], [XN - 0.4, 1.33, -0.6], 36, 0.0024, 0.07) }, // she names it
    { f: 660, dur: 28, s: H(660, [XN + 5.0, 1.75, 4.3], [XN + 5.2, 1.36, -1.2], 46, 0.0026, 0) },     // truck to the crowd
  ],
  5: [
    { f: 694, s: H(694, [XS - 6.0, 1.5, 6.1], [XS - 5.62, 1.2, -0.5], 45, 0.002, -0.05) },            // hero
    { f: 734, dur: 26, s: H(734, [XS + 0.3, 1.6, 5.4], [XS, 1.12, -0.6], 42, 0.0024, 0) },            // truck right: dinner for two
    { f: 774, dur: 28, s: H(774, [XS + 5.4, 1.55, 4.5], [XS + 5.7, 1.28, -0.6], 42, 0.0022, 0) },     // truck right: friends
    { f: 828, dur: 22, s: H(828, [XS + 5.95, 1.5, 3.75], [XS + 5.72, 1.26, -0.6], 43, 0.0028, 0.05) },
  ],
  6: [
    { f: 855, s: H(855, [XG - 1.6, 1.9, 5.6], [XG - 1.4, 1.15, -1.0], 42, 0.002) },
    { f: 868, dur: 26, s: H(868, [XG - 0.8, 1.35, 3.1], [XG - 1.15, 0.98, 0.0], 38, 0.003, -0.03) },   // she knows
    { f: 902, dur: 30, s: H(902, [XG + 2.2, 0.95, 3.6], [XG + 2.33, 0.55, -0.1], 38, 0.002, 0) },       // run along to the dolls
    { f: 940, dur: 26, s: H(940, [XG + 2.75, 0.62, 3.2], [XG + 2.51, 0.4, 0.4], 29, 0.003, 0.03) },
    { f: 976, dur: 24, s: H(976, [XG + 2.72, 0.6, 2.95], [XG + 2.535, 0.34, 0.5], 29, 0.003, 0) },     // one more tiny pizza
  ],
};
const KICKS: [number, number][] = [[107, 1.2], [257, 0.4], [288, 1.3], [398, 0.4], [427, 0.9], [556, 0.9], [718, 0.8], [763, 0.35], [988, 0.4]];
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
  { f: 0, cInf: 13, focus: [0, 1.2, -0.9] },
  { f: 16, dur: 18, cInf: 14, focus: [0, 0.95, 0.2] },
  { f: 50, dur: 20, cInf: 12, focus: [-0.2, 1.3, -0.9] },
  { f: 86, dur: 14, cInf: 10, focus: [0, 1.1, -0.1] },
  { f: 137, cInf: 0 },
  { f: 240, dur: 20, cInf: 10, focus: [XB, 1.2, -1.6] },
  { f: 301, cInf: 0 },
  { f: 322, dur: 18, cInf: 12, focus: [XA, 1.4, -0.95] },
  { f: 374, dur: 18, cInf: 13, focus: [XA, 0.9, 0.15] },
  { f: 412, dur: 18, cInf: 10, focus: [XA, 1.2, -0.4] },
  { f: 446, dur: 24, cInf: 0, focus: [XA, 1.4, -0.95] },
  { f: 481, cInf: 0 },
  { f: 508, dur: 18, cInf: 10, focus: [XN, 1.4, -0.6] },
  { f: 566, dur: 16, cInf: 14, focus: [XN, 0.9, 0.17] },
  { f: 612, dur: 20, cInf: 12, focus: [XN - 0.6, 1.4, -0.65] },
  { f: 664, dur: 20, cInf: 0 },
  { f: 832, dur: 18, cInf: 11, focus: [XS + 5.7, 1.4, -0.6] },
  { f: 859, cInf: 0 },
  { f: 872, dur: 20, cInf: 11, focus: [XG - 1.2, 1.0, 0.1] },
  { f: 904, dur: 20, cInf: 0 },
  { f: 942, dur: 20, cInf: 12, focus: [DOLLS[0], 0.15, DOLLS[2] - 0.05] },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)], k = d.dur ? smooth((f - d.f) / d.dur) : 1;
  const fo = d.focus && p.focus ? lerp3(p.focus, d.focus, k) : d.focus ?? p.focus;
  return { cInf: lerp(p.cInf, d.cInf, k), focus: d.cInf > 0 || k < 1 ? fo : undefined };
};

/** the clerk's stamp: lifted from the pad, slammed on the paper on "patent" */
export const stampAt = (f: number): V3 => {
  const X = SET_X.ny, up = seg(f, 540, 550), dn = f >= 551 ? Math.min(1, ((f - 551) / 5) ** 2) : 0, off = seg(f, 562, 572);
  const y = DESK.y + 0.01 + 0.42 * up * (1 - dn) + 0.3 * off;
  return [X + lerp(0.62, 0.5, up) + 0.14 * off, y, lerp(0.05, 0.2, up) - 0.1 * off];
};
