// Timeline of "The War of the Bucket" (Modena vs Bologna, northern Italy, 1325): 10 story shots = 21 camera SEGMENTS (a cut inside a story shot is a
// new segment), locked to the voice (voice/words.json, SHOTS.md). Also the event frames the sound is timed to, the set anchors shared by sets /
// cast / cameras, the town placements per segment, and the camera grammar (continuous slow push-ins; symmetric smootherstep glides; every
// reframe is a cut; impacts are 7-frame flip kicks) and the per-segment depth of field.
//
// CONTRACTS (other owners import these; change them only together with the readers):
//   SetName, Light, ShotDef, SHOTS, XFADE, FLASH_AT, layersAt, setOf       -> Bucket.tsx, world.ts, stage.ts, sets
//   SPOT, EV, TOWNS                                                        -> sets + stage
//   camAt, keyEnd, kickAt, dofAt, focusAt, FOREGROUND                      -> world.ts, Bucket.tsx, sets
export const FPS = 30;
export const TOTAL = 1440;
export type V3 = [number, number, number];

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const easeOut = (u: number) => 1 - (1 - clamp01(u)) ** 4;
/** reference camera ease: symmetric smootherstep (attack = release) */
export const glide = (u: number) => { const x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10); };
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
export const add = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
export const lerp3 = (a: V3, b: V3, k: number): V3 => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];

// ---------------- shots ----------------
/** one THREE.Group per set (sets.ts buildSets); only the active segment's set is visible.
 *  valley: the green valley with the muddy battlefield, the two hill-top towns (portable per segment, see TOWNS) and the tents of the end;
 *  square: Bologna's city square with the stone well; tower: Modena's cathedral bell tower and its plaza; castle: the hill-top castle (and the
 *  sky behind the calendar); study: Tassoni's desk; page: the storybook page the poem comes alive on; opera: the little opera house */
export type SetName = "valley" | "square" | "tower" | "castle" | "study" | "page" | "opera";
export type Light = "day" | "interior" | "golden";
export type ShotDef = { id: number; a: number; b: number; set: SetName; light: Light; shot: number; sun?: { az: number; el: number } };
const D = { az: 126, el: 46 }, G = { az: 140, el: 26 }, I = { az: 118, el: 40 };
/** each segment is one camera setup: id, frames [a, b), set, light, the story shot (1..10) it belongs to */
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 140, set: "valley", light: "day", shot: 1, sun: D },
  { id: 2, a: 140, b: 162, set: "square", light: "day", shot: 1, sun: { az: 168, el: 40 } },
  { id: 3, a: 162, b: 248, set: "square", light: "golden", shot: 1, sun: { az: 172, el: 27 } },
  { id: 4, a: 248, b: 355, set: "valley", light: "golden", shot: 2, sun: G },
  { id: 5, a: 355, b: 437, set: "valley", light: "day", shot: 3, sun: D },
  { id: 6, a: 437, b: 500, set: "valley", light: "day", shot: 3, sun: D },
  { id: 7, a: 500, b: 587, set: "valley", light: "day", shot: 4, sun: D },
  { id: 8, a: 587, b: 630, set: "valley", light: "day", shot: 4, sun: D },
  { id: 9, a: 630, b: 695, set: "square", light: "golden", shot: 5, sun: { az: 172, el: 29 } },
  { id: 10, a: 695, b: 755, set: "square", light: "golden", shot: 5, sun: { az: 176, el: 29 } },
  { id: 11, a: 755, b: 830, set: "tower", light: "golden", shot: 6, sun: G },
  { id: 12, a: 830, b: 872, set: "tower", light: "golden", shot: 6, sun: G },
  { id: 13, a: 872, b: 960, set: "castle", light: "day", shot: 7, sun: D },
  { id: 14, a: 960, b: 997, set: "castle", light: "day", shot: 7, sun: D },
  { id: 15, a: 997, b: 1083, set: "study", light: "interior", shot: 7, sun: I },
  { id: 16, a: 1083, b: 1170, set: "page", light: "interior", shot: 8, sun: I },
  { id: 17, a: 1170, b: 1205, set: "opera", light: "interior", shot: 9, sun: I },
  { id: 18, a: 1205, b: 1235, set: "opera", light: "interior", shot: 9, sun: I },
  { id: 19, a: 1235, b: 1286, set: "valley", light: "golden", shot: 10, sun: G },
  { id: 20, a: 1286, b: 1318, set: "valley", light: "golden", shot: 10, sun: G },
  { id: 21, a: 1318, b: TOTAL, set: "valley", light: "golden", shot: 10, sun: { az: 150, el: 16 } },
];
/** 5-frame anchored dissolves into segments 13 (872) and 19 (1235); a white flash after the hook peaks at 238 (hides the cut at 248) */
export const XFADE: Record<number, number> = { 13: 5, 19: 5 };
export const FLASH_AT = 238;
/** the 10 story shots (contact sheet / stills) */
export const SHOT_RANGES: [number, number][] = [[0, 248], [248, 355], [355, 500], [500, 630], [630, 755], [755, 872], [872, 1030], [1030, 1170], [1170, 1235], [1235, 1440]];

export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const setOf = (id: number, _f: number): SetName => SHOTS[id - 1].set;
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- event frames (SHOTS.md, locked: the sound is timed to them) ----------------
export const EV = {
  CLASH0: 0, TUMBLE1: 90, CHEER1: 101, WELL: 140, LIFT: 145, HUG: 162, GLOW: 179, FLASH: 238,
  CITIES: 252, STEAM: 281, FLAGR: 317, FLAGT: 334,
  CAPT: 358, SEA: 377, MARCH: 437, WAG: 458,
  CHARGE: 505, POPUP: 587, TUMBLE2: 605,
  CUP: 653, STROLL: 677, BUCKET_CU: 703, WELL_SAD: 729,
  HAUL: 765, HUNG: 785, GLOWT: 802, TOURISTS: 830,
  CASTLE: 895, FLAGFLIP: 919, CAL: 953, POET: 997, BULB: 1004, WRITE: 1036,
  PAGE: 1064, GROW: 1083, DUSTP: 1118, STICK: 1144,
  CURTAIN: 1177, ARIA: 1186, NOTES: 1205, APPLAUSE: 1211,
  SWEEP: 1242, SEA10: 1286, FADE: 1318, GLINT: 1370, PEEK: 1385, WINK: 1395,
};

// ---------------- set anchors (each set's local frame = world frame) ----------------
// valley: the battlefield BF is the flat muddy ground; the two towns are portable (TOWNS) and rebuilt per camera.
// square: the well WELL at the centre of Bologna's square, houses round it.  tower: the bell tower TOWER, the belfry window at WINDOW.
// castle: the hill-top castle.  study: the desk DESK.  page: the parchment, the golden bucket PAGEB.  opera: the stage STAGE.
export const SPOT = {
  BF: [0, 0, -22] as V3,
  WELL: [0, 0, -3] as V3, WELL_TOP: 2.4,
  TOWER: [3.0, 0, -6] as V3, WINDOW: [3.0, 8.4, -3.2] as V3, TOWER_BASE: [3.0, 0, 6] as V3,
  CASTLE: [0, 0, -34] as V3,
  DESK: [0, 0, -3.4] as V3, PAGE: [0, 0.92, -3.0] as V3,
  PAGEB: [0, 0, -5] as V3,
  STAGE: [0, 0.8, -3.5] as V3,
};
export type TownPos = { x: number; z: number; yaw: number; s?: number };
/** where the two towns stand in each valley segment: bol = Bologna (red brick, towers), mod = Modena (cream stone, bell tower, blue-green roofs);
 *  gate faces local +z (yaw turns it). Cameras are composed against these. */
export const TOWNS: Record<number, { bol?: TownPos; mod?: TownPos }> = {
  1: { bol: { x: -62, z: -70, yaw: 0.5 }, mod: { x: 58, z: -105, yaw: -0.4 } },
  4: { bol: { x: 1.3, z: -19.4, yaw: 0.3 }, mod: { x: -11.2, z: -132, yaw: 0.18 } },
  5: { bol: { x: -14, z: -34, yaw: 0.0 }, mod: { x: 70, z: -118, yaw: -0.3 } },
  6: { bol: { x: -14, z: -34, yaw: 0.0 }, mod: { x: 70, z: -118, yaw: -0.3 } },
  7: { bol: { x: -52, z: 24, yaw: 2.6 }, mod: { x: 60, z: -96, yaw: 0.2 } },
  8: { bol: { x: -52, z: 24, yaw: 2.6 }, mod: { x: 60, z: -96, yaw: 0.2 } },
  19: { bol: { x: -40, z: -16, yaw: 0.4 }, mod: { x: 50, z: -110, yaw: -0.4 } },
  20: { bol: { x: -40, z: -16, yaw: 0.4 }, mod: { x: 50, z: -110, yaw: -0.4 } },
  21: { bol: { x: -60, z: -40, yaw: 0.4 }, mod: { x: 56, z: -120, yaw: -0.4 } },
};

// ---------------- camera ----------------
export type Cam = { pos: V3; look: V3; fov: number; roll: number };
type Shot = Partial<Cam> & { pos: V3; look: V3 };
const mix = (a: Cam, b: Cam, k: number): Cam => ({
  pos: a.pos.map((v, i) => v + (b.pos[i] - v) * k) as V3, look: a.look.map((v, i) => v + (b.look[i] - v) * k) as V3,
  fov: a.fov + (b.fov - a.fov) * k, roll: a.roll + (b.roll - a.roll) * k,
});
const full = (c: Shot): Cam => ({ fov: 40, roll: 0, ...c });
const T = (f: number) => f / FPS;
/** push-in factor since f0: the subject grows ~rate per frame; `punch` raises it (8 f soft edges) for the first n frames */
const pushK = (f: number, f0: number, rate: number, punch = 0, n = 35) => {
  const x = Math.max(0, f - f0);
  let s = rate * x;
  if (punch > rate) for (let i = 0; i < Math.min(x, n); i++) s += (punch - rate) * Math.max(0, Math.min(1, (i + 0.5) / 8, (n - i - 0.5) / 8));
  return Math.exp(-s);
};
const dolly = (pos: V3, look: V3, k: number, rest: Partial<Cam> = {}): Shot =>
  ({ pos: [look[0] + (pos[0] - look[0]) * k, look[1] + (pos[1] - look[1]) * k, look[2] + (pos[2] - look[2]) * k], look, ...rest });
const C = (pos: V3, look: V3, fov: number, roll = 0): Cam => ({ pos, look, fov, roll });
const gl = (f: number, f0: number, dur: number) => glide((f - f0) / dur);
/** a camera segment: setup A, optional setup B reached by a glide (g0 frames after the start, over gd frames), a creeping push-in of
 *  `rate` per frame from the start, and optional punches [frame, strength, frames] */
type CamDef = { A: Cam; B?: Cam; g0?: number; gd?: number; rate?: number; punch?: [number, number, number][]; fn?: (f: number) => Cam };
const CAMS: Record<number, CamDef> = {};
const cam = (id: number, d: CamDef) => { CAMS[id] = d; };

// ---- per-segment cameras (positions are set-local) ----
// ---- helpers for followed shots ----
/** the Modenese captain's stroll away from the well toward the lens (shot 5): position at frame f */
export const capWalk = (f: number): { x: number; z: number } => { const wk = clamp01((f - EV.STROLL) / 90); return { x: lerp(0.5, 1.9, wk) + 0.04 * Math.sin(f * 0.2), z: lerp(-1.6, 4.4, wk) }; };
/** Bologna's captain on the ramp (shots 3): local ramp distance r at frame f */
export const bolCapR = (f: number) => (f < EV.MARCH - 24 ? 24 : 24 + 0.1 * (f - EV.MARCH + 24));

// 1 hook: the clash seen across the valley
cam(1, { A: C([0.6, 3.0, -8.2], [-0.1, 2.3, -22], 52, 0.01), rate: 0.0012 });
// 2 the well in Bologna's square: soldiers tiptoe in
cam(2, { A: C([-1.0, 1.5, 4.4], [1.0, 1.25, -2.2], 46, 0.01), rate: 0.002 });
// 3 MONEY SHOT: the bucket hugged to the thief's chest fills the frame
cam(3, { A: C([1.25, 1.35, 1.0], [1.03, 1.2, -1.25], 40, -0.01), rate: 0.0022, punch: [[162, 0.012, 14]] });
// 4 two rival cities across the valley, a slow pan from Bologna to Modena
cam(4, { A: C([20, 20, 40], [2, 10, -24], 60, 0.012), B: C([16, 24, 30], [-9, 16, -128], 38, -0.01), g0: 48, gd: 52, rate: 0.0004 });
// 5 the pompous captain on the ramp; the camera pulls back and up over the sea of red soldiers
cam(5, { A: C([-6.5, 11.5, 2.5], [-13.2, 11.0, -12], 50, 0.012), B: C([-1.5, 17.5, 33], [-13, 5.2, -6], 60, -0.01), g0: 14, gd: 52, rate: 0.0004 });
// 6 they march out of the gate, stomping; the captain wags a finger (a follow shot)
cam(6, { A: C([-4, 9.5, 31], [-13.5, 5.5, -4], 56, 0.01), rate: 0.0006, fn: (f) => {
  const r = bolCapR(f), z = -34 + r, y = Math.max(0, 10 * (1 - ((u) => u * u * (3 - 2 * u))(clamp01((r - 17) / 29)))) + 0.07;
  const k = glide((f - 440) / 16), A = C([-4, 9.5, 31], [-13.5, 5.5, -4], 56, 0.01), B = C([-8.4, y + 3.4, z + 12.5], [-13.0, y + 1.0, z], 46, -0.012);
  return mix(A, B, k);
} });
// 7 the red army charges toward us (from the Modena side), banners high
cam(7, { A: C([0.8, 2.7, -35.5], [-0.2, 2.5, -20.5], 54, 0.012), rate: 0.0008 });
// 8 the little blue-green army pops up; the red front rows tumble
cam(8, { A: C([-1.0, 1.55, -41.5], [0.2, 1.7, -30.5], 58, -0.014), rate: 0.0012 });
// 9 the trophy cup pops over Bologna's square; the Modenese captain strolls off with the bucket
cam(9, { A: C([2.3, 1.5, 3.8], [0.3, 1.5, -1.8], 50, 0.01), rate: 0.0012 });
// 10 MONEY SHOT: CU on the big oak bucket swinging from the captain's hand; the well behind (a follow shot)
cam(10, { A: C([2, 0.8, 4], [1, 0.6, 2], 38, 0.0), rate: 0.0018, fn: (f) => {
  const w = capWalk(f), look: V3 = [w.x + 0.55, 0.62, w.z + 0.1];
  return C([look[0] + 0.6, 0.95, look[2] + 2.5], [look[0], 0.7, look[2]], 40, 0.012);
} });
// 11 workers haul the bucket up the bell tower by a rope; it is hung on the hook in the belfry window
cam(11, { A: C([9.0, 3.0, 19.5], [3.6, 6.2, -3.5], 58, 0.012), B: C([6.8, 4.6, 12.5], [3.2, 9.4, -3.5], 50, -0.01), g0: 22, gd: 40, rate: 0.0006 });
// 12 tourists file in and gaze up at the glowing bucket
cam(12, { A: C([-4.6, 1.5, 12.0], [1.9, 5.4, -1.8], 52, -0.01), rate: 0.0012 });
// 13 the hill-top castle, the flag flips from red to blue-green
cam(13, { A: C([2, 6.5, 22], [0, 20.5, -34], 52, 0.01), rate: 0.0007 });
// 14 the calendar leaf flips again and again; the seasons whirl
cam(14, { A: C([0.0, 11.5, 2.5], [0, 40, -22], 52, 0.014), rate: 0.0016 });
// 15 Tassoni at his desk: the idea; then down to the page
cam(15, { A: C([0.75, 1.65, -2.2], [0.0, 1.5, -4.85], 40, 0.01), B: C([0.35, 1.8, -1.0], [0, 1.05, -3.0], 42, -0.012), g0: 40, gd: 26, rate: 0.0014 });
// 16 the storybook page: the golden bucket between the two armies
cam(16, { A: C([0.3, 1.5, 2.3], [0, 1.15, -5.0], 50, -0.01), rate: 0.0012 });
// 17 the little opera: the curtain rises
cam(17, { A: C([0.5, 2.3, 4.6], [0, 2.7, -3.5], 52, 0.01), rate: 0.0012 });
// 18 the balcony applauds
cam(18, { A: C([1.0, 3.2, 7.0], [8.0, 3.6, 1.5], 52, -0.01), rate: 0.0012 });
// 19 the vast quiet valley with the armies' tents: a slow sweep
cam(19, { A: C([-8, 2.0, 0], [-1, 3.6, -45], 58, 0.012), B: C([8, 2.2, -2], [1, 3.6, -48], 58, -0.012), g0: 0, gd: 52, rate: 0.0003 });
// 20 a sea of tiny soldiers silhouetted against the setting sun
cam(20, { A: C([0, 1.2, -5], [0, 2.7, -40], 42, 0.01), rate: 0.0012 });
// 21 one oak bucket in the foreground; the captain peeks over the rim and winks
cam(21, { A: C([0.6, 1.5, 7.4], [0, 1.5, -0.2], 42, 0.01), rate: 0.0012 });

// impact kicks: the image offset flips sign every frame (~3 px at 720p per unit), decays to 0 in 7 f, roll +-0.23 deg per unit
export const KICKS: [number, number][] = [[EV.LIFT / FPS, 0.5], [EV.POPUP / FPS, 0.9], [EV.TUMBLE2 / FPS, 1.0], [EV.STICK / FPS, 1.0], [EV.HUNG / FPS, 0.5], [EV.WINK / FPS, 0.3]];
export const kickAt = (t: number) => {
  let a = 0;
  for (const [t0, g] of KICKS) {
    const n = Math.floor((t - t0) * FPS + 1e-6);
    if (n >= 0 && n < 7) a += g * (n % 2 ? -1 : 1) * (1 - n / 7) ** 1.5;
  }
  return a;
};
export const camAt = (id: number, f: number): Cam => {
  const S = SHOTS[id - 1], d = CAMS[id];
  let c = full(d.fn ? d.fn(f) : d.A);
  if (d.B) c = mix(full(d.A), full(d.B), gl(f, S.a + (d.g0 ?? 0), d.gd ?? 24));
  const rate = d.rate ?? 0.0016;
  let k = pushK(f, S.a, rate);
  for (const [at, rt, n] of d.punch ?? []) k *= pushK(f, at, 0, rt, n);
  const pp = dolly(c.pos, c.look, k, { fov: c.fov, roll: c.roll });
  c = { pos: pp.pos, look: pp.look, fov: c.fov, roll: c.roll };
  const a = kickAt(T(f));
  if (!a) return c;
  const dd: V3 = [c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]];
  const L = Math.hypot(...dd), h = Math.hypot(dd[0], dd[2]) || 1;
  const m = (3 / 640) * Math.tan((c.fov * Math.PI) / 360) * L * a;
  return { ...c, look: [c.look[0] - (dd[2] / h) * m, c.look[1] + 0.6 * m, c.look[2] + (dd[0] / h) * m], roll: c.roll + a * 0.004 };
};
/** frame at which the current key's move has finished (for picking billboard views per key, not per frame) */
export const keyEnd = (id: number, f: number) => Math.max(f, SHOTS[id - 1].a + (CAMS[id].g0 ?? 0) + (CAMS[id].gd ?? 24));



// ---------------- foreground layer ----------------
/** Near framing props (none in this story); kept for world.ts */
export type Fg = { a: number; b: number; kit: string; pos: V3; s?: number; yaw?: number; space?: "world" | "cam"; tilt?: number };
export const FOREGROUND: Fg[] = [];

// ---------------- lens: depth of field ----------------
/** cInf = blur-disc radius in px at 1080x1920 for things at infinity; 0 = all sharp. CU 12-16, MS 10-12, wides 0-6. */
export type Dof = { f: number; dur?: number; cInf: number; focus?: (f: number) => V3 };
export const DOF: Dof[] = [
  { f: 0, cInf: 3, focus: () => [0, 2.2, -22] },
  { f: 140, cInf: 6, focus: () => [1.0, 1.1, -1.6] },
  { f: 162, cInf: 14, focus: () => [1.03, 1.0, -1.2] },
  { f: 248, cInf: 1, focus: () => [0, 14, -50] },
  { f: 355, cInf: 5, focus: () => [-13.2, 9.8, -11.5] },
  { f: 437, cInf: 3, focus: (f) => { const r = bolCapR(f), z = -34 + r; return [-13, 6, z]; } },
  { f: 500, cInf: 4, focus: () => [0, 2.3, -24] },
  { f: 587, cInf: 7, focus: () => [0.2, 1.4, -31] },
  { f: 630, cInf: 7, focus: () => [0.8, 1.3, -1.0] },
  { f: 695, cInf: 14, focus: (f) => { const w = capWalk(f), k = glide((f - 722) / 18); return lerp3([w.x + 0.55, 0.5, w.z + 0.1], [SPOT.WELL[0], 1.0, SPOT.WELL[2]], k); } },
  { f: 755, cInf: 3, focus: () => [3.2, 6, -3] },
  { f: 830, cInf: 6, focus: () => [-0.6, 1.3, 6.2] },
  { f: 872, cInf: 1, focus: () => [0, 22, -34] },
  { f: 960, cInf: 4, focus: () => [0, 20.2, -14] },
  { f: 997, cInf: 9, focus: () => [0, 1.6, -4.85] },
  { f: 1083, cInf: 7, focus: () => [0, 1.2, -5] },
  { f: 1170, cInf: 6, focus: () => [0, 3.0, -2.8] },
  { f: 1205, cInf: 7, focus: () => [8.0, 3.6, 0.6] },
  { f: 1235, cInf: 1, focus: () => [0, 5, -60] },
  { f: 1286, cInf: 2, focus: () => [0, 2.5, -30] },
  { f: 1318, cInf: 8, focus: () => [0, 1.0, -0.2] },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)];
  const k = d.dur ? Math.min(1, (f - d.f) / d.dur) : 1;
  return { cInf: p.cInf + (d.cInf - p.cInf) * k, focus: d.focus };
};
export const focusAt = (id: number, f: number): V3 => {
  const d = dofAt(f);
  return d.focus ? d.focus(f) : camAt(id, f).look;
};
/** card heights (stage.ts design: an adult's head top stands ~1.75 m) */
export const HEAD_TOP = 1.75, HEAD_H = 0.48;
/** eye point of a card standing at p (DOF focus) */
export const eyes = (p: V3, s = 1): V3 => [p[0], p[1] + 1.52 * s, p[2]];
