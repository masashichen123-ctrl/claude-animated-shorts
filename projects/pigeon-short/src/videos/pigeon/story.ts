// Timeline of "Project Pigeon" (B. F. Skinner's pigeon-guided missile, USA 1943-1953): 13 shots locked to the voice
// (voice/words.json, SHOTS.md), the event frames the sound is timed to, the set anchors shared by sets / stage / cameras, the
// props that move (the nose-cone hatch, the pellets, the screens' scrolling landscape, the ballot slips and swerving toy missile,
// the cash, the stamp, the calendar pages, the radar sweep, the steering toy missile), the camera grammar of the template
// (continuous slow push-ins; symmetric smootherstep glides 18-40 f; big reframes are cuts; impacts are 7-frame flip kicks;
// no hand-held float) and the per-shot depth of field.
//
// CONTRACTS (other owners import these; change them only together with the readers):
//   SetName, Light, ShotDef, SHOTS, XFADE, FLASH_AT, layersAt, setOf, lightAt   -> Pigeon.tsx, world.ts, stage.ts, sets.ts
//   SPOT, EV, hatchOpen / pelletAt / ...                                          -> sets + stage
//   camAt, keyEnd, kickAt, dofAt, focusAt, FOREGROUND                             -> world.ts, Pigeon.tsx, sets.ts
export const FPS = 30;
export const TOTAL = 1770;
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
/** one THREE.Group per set (sets.ts buildSets); only the active set is visible.
 *  lab: the 1940s lab (the nose cone on its stand, the chalkboard, the pigeon table); bench: Skinner's training box and the ballot
 *  box; cutaway: the nose cone cut open (three screens, three seats); sky: a bright sky over a toy landscape; office: the funding
 *  office; loft: the pigeon loft at golden hour; desk: the blueprint desk and the wall calendar; radar: the dim army radar room;
 *  navy: the 1948 Navy office with its window ledge; electro: the 1950s electronics lab (cabinet + rack); modern: the modern
 *  open-plan office; ledge: a stone window ledge in the sun */
export type SetName = "lab" | "bench" | "cutaway" | "sky" | "office" | "loft" | "desk" | "radar" | "navy" | "electro" | "modern" | "ledge";
/** light presets (lights.ts LIGHTS / LOOK, grade.ts GRADES) */
export type Light = "day" | "lab" | "loft" | "radar" | "office" | "modern";
/** alt: a cut inside the shot to another set from frame alt[0] (with its own light) */
export type ShotDef = { id: number; a: number; b: number; set: SetName; light: Light; alt?: [number, SetName, Light] };
// frame ranges from SHOTS.md (b = exclusive end)
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 168, set: "lab", light: "lab" },                                       // HOOK: the nose cone, the hatch, three pigeons
  { id: 2, a: 168, b: 285, set: "lab", light: "lab" },                                     // the chalkboard plan
  { id: 3, a: 285, b: 362, set: "bench", light: "lab" },                                   // the training box
  { id: 4, a: 362, b: 503, set: "cutaway", light: "lab" },                                 // the nose-cone cutaway
  { id: 5, a: 503, b: 655, set: "cutaway", light: "lab", alt: [600, "sky", "day"] },       // the screen POV, then the bright sky
  { id: 6, a: 655, b: 803, set: "lab", light: "lab" },                                     // mistakes, the rule, two out of three
  { id: 7, a: 803, b: 856, set: "bench", light: "lab" },                                   // the vote
  { id: 8, a: 856, b: 943, set: "office", light: "office" },                               // the funding office
  { id: 9, a: 943, b: 1066, set: "loft", light: "loft", alt: [996, "desk", "lab"] },       // the loft, then the cancel stamp
  { id: 10, a: 1066, b: 1184, set: "radar", light: "radar" },                              // the radar room
  { id: 11, a: 1184, b: 1375, set: "navy", light: "office" },                              // the 1948 Navy office
  { id: 12, a: 1375, b: 1570, set: "electro", light: "modern" },                           // Orcon: the drawer, the calendar, the rack
  { id: 13, a: 1570, b: 1770, set: "modern", light: "modern", alt: [1649, "ledge", "day"] }, // the modern office, then the window ledge
];
/** 5-frame anchored dissolves (place / time changes); a white flash after the hook */
export const XFADE: Record<number, number> = { 11: 5, 13: 5 };
export const FLASH_AT = 166;

export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
/** the set a shot shows at frame f */
export const setOf = (id: number, f: number): SetName => { const s = SHOTS[id - 1]; return s.alt && f >= s.alt[0] ? s.alt[1] : s.set; };
/** the light a shot has at frame f */
export const lightAt = (id: number, f: number): Light => { const s = SHOTS[id - 1]; return s.alt && f >= s.alt[0] ? s.alt[2] : s.light; };
/** layers to draw at frame f: base shot, plus the next shot fading in during a crossfade */
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- event frames (SHOTS.md, locked: the sound is timed to them) ----------------
export const EV = {
  PAT1: 93, HATCH1: 121, PEEK1: [125, 138, 151] as number[], PUSH1: 108,             // hook: pat the cone, the hatch pops, three pigeons peek out
  BOARD2: 184, NAME2: 222, PLAN2: [226, 240, 250, 258, 265] as number[],             // the chalkboard: pigeon, arrow, nose, arrow, bullseye
  TARGET3: 309, PECK3: [312, 324, 336] as number[],                                  // the training box: three pecks, three pellets, three pings
  SCREENS4: 406, HOP4: [440, 454, 468] as number[], LOOK4: 482,                      // the cutaway: screens glow, three hops, all look up
  SCREEN5: 503, SCROLL5: [508, 538] as [number, number], PECK5: 563, DING5: 566, CUT5: 600, BANK5: [607, 632] as [number, number],
  CLOUD6: 676, WORM6: 684, PALM6: 692, RULE6: 728, AYE6: [751, 756] as number[], TILT6: 763, JOIN6: 782, CUT6B: 725, CUT6C: 746,
  VOTE7: [818, 827, 836] as number[],
  SLIDE8: 866, COIN8: 874, WIDE8: 920,
  LOFT9: 943, FLUTTER9: [959, 984] as [number, number], CUT9: 996, STAMP9: 1002, CALCUT9: 1014, CAL9: 1021,
  SLUMP10: 1086, RADAR10: [1111, 1135] as [number, number], SALUTE10: 1121, SIDEEYE10: 1163,
  FOLDER11: 1237, DRAWING11: 1252, STAMP11: [1286, 1337] as [number, number], NOD11: 1337,
  DRAWER12: 1375, CAL12: [1408, 1429] as [number, number], CUT12: 1481, STEER12: [1495, 1539] as [number, number], HANG12: 1525, WAVE12: 1539,
  TEASE13: [1604, 1627] as [number, number], CUT13: 1649, PUFF13: [1688, 1730] as [number, number], WINK13: 1750,
};

// ---------------- set anchors (each set's local frame = world frame) ----------------
export const SPOT = {
  // lab: the room runs x -5..5, z -7..6 (the back wall at z = -7); the nose cone (tip up) stands on its cradle at the left, the
  // chalkboard on the back wall at the right, the pigeon table in the middle
  CONE: [-1.3, 0, -3.4] as V3, HATCH: [-1.3, 1.95, -2.52] as V3, HATCH_R: 0.5,
  BOARD: [1.3, 1.85, -6.9] as V3, BOARD_W: 1.9, BOARD_H: 1.8, TABLE: [1.1, 0.9, -3.6] as V3,
  // bench: the training box (open front) at the left, the ballot box with three slots, the hanging toy missile above it
  BOX: [-1.3, 0.95, -0.3] as V3, KEY: [-0.88, 1.62, -0.72] as V3, KEY_R: 0.15, TRAY: [-0.85, 1.0, -0.1] as V3, CHUTE: [-0.82, 1.5, -0.2] as V3,
  BAL: [0.4, 0.95, 0.0] as V3, SLOTS: [-0.15, 0.4, 0.95] as number[], BAL_TOP: 1.5, TOYM: [0.4, 2.55, -0.1] as V3,
  // cutaway: the arch-shaped nose cone section; three screens on the back panel, three seats in front of them
  CUT_Z: -2.6, SCR_X: [-1.1, 0, 1.1] as number[], SCR_Y: 1.55, SCR_R: 0.44, SEAT: [0.0, 1.0, -1.9] as V3,
  // sky: the toy landscape ground and the target model
  TGT: [-5, 0, -10] as V3,
  // office (funding): the desk, the official behind it, Skinner in front
  DESK8: [0, 0.95, -1.6] as V3,
  // loft
  PERCH: [0, 2.0, -1.0] as V3, PEGS: [1.0, 1.7, -4.8] as V3,
  // desk (blueprint) and calendar
  BP: [0, 0.93, -0.2] as V3, CAL: [0, 2.15, -1.9] as V3,
  // radar room
  SCOPE: [0, 1.5, -2.9] as V3, SKIN10: [-2.1, 0, -0.5] as V3,
  // navy office
  NDESK: [0, 0.95, -2.2] as V3, NWIN: [2.2, 1.7, -4.9] as V3,
  // electro: cabinet + calendar at the left, the rack + table at the right
  CAB: [-2.8, 0, -3.4] as V3, CAL12: [-2.8, 2.3, -3.75] as V3, RACK: [2.7, 0, -3.5] as V3, TABLE12: [2.2, 0.9, -1.6] as V3,
  // modern + ledge
  MWORK: [0.6, 0, -2.0] as V3, LEDGE: [0, 0.9, 0] as V3,
};
export const groundY = (_x: number, _z: number) => 0;

// ---------------- prop / actor timelines ----------------
/** the nose cone's hatch lid, 0 shut .. 1 swung open (shot 1: pops at HATCH1) */
export const hatchOpen = (id: number, f: number): number => (id === 1 ? easeOut((f - EV.HATCH1 + 3) / 8) : 0);
/** the lit key's screen picture and the pellets (shot 3): 0 hidden .. 1 */
export const keyLit = (f: number): number => smooth((f - EV.TARGET3 + 4) / 6);
/** pellet k: 0 in the hopper, 0..1 falling, > 1 lying in the tray, -1 eaten */
export const pelletAt = (k: number, f: number): number => {
  const t0 = EV.PECK3[k] + 2;
  if (f < t0) return 0;
  if (f > t0 + 12 + 8) return -1;
  return (f - t0) / 8;
};
/** shot 4: the screens' glow 0..1; shot 5: the landscape scroll offset (px of a 1024 landscape) and the target lock ring */
export const screenGlow = (f: number): number => smooth((f - EV.SCREENS4 + 2) / 18);
export const scrollAt = (f: number): number => (f < EV.SCROLL5[0] ? 0 : (f - EV.SCROLL5[0]) * 7.5 + 40 * Math.max(0, f - 540) / 100);
/** shot 7: the toy missile's yaw (rad): a swerve toward each vote */
export const swerve = (f: number): number => {
  const v = EV.VOTE7, dir = [-1, 1, -1];
  let y = 0;
  for (let i = 0; i < 3; i++) { const u = (f - v[i]) / 14; if (u > 0) y += dir[i] * 0.5 * Math.sin(Math.min(1, u) * Math.PI * 0.5) * (i === 2 ? 1 : 1 - 0.0); }
  return y * 0.8 + 0.06 * Math.sin(f * 0.3);
};
/** shot 8: cash + cheque slide across the desk (0..1) */
export const slide8 = (f: number): number => glide((f - EV.SLIDE8) / 20);
/** shot 9: the stamp's height above the blueprint (m): hangs high, slams at STAMP9, stays pressed 6 f, lifts */
export const stampY = (f: number): number => {
  if (f < EV.STAMP9 - 10) return 0.9;
  if (f < EV.STAMP9) return lerp(0.9, 0.0, ((f - (EV.STAMP9 - 10)) / 10) ** 2.2);
  if (f < EV.STAMP9 + 8) return 0.0;
  return lerp(0.0, 0.5, easeOut((f - EV.STAMP9 - 8) / 12));
};
/** calendar page flips: the number of pages flipped by frame f and the progress of the current flip (0..1); shot 9 flips one at CAL9,
 *  shot 12 flips five across CAL12 */
export const calFlips = (id: number, f: number): { n: number; u: number } => {
  if (id === 9) { const u = (f - EV.CAL9) / 7; return { n: u >= 1 ? 1 : 0, u: clamp01(u) }; }
  const [a, b] = EV.CAL12, step = (b - a) / 5, k = Math.floor((f - a) / step);
  if (f < a) return { n: 0, u: 0 };
  if (f >= b) return { n: 5, u: 1 };
  return { n: k, u: clamp01(((f - a) / step - k) / 0.8) };
};
/** shot 10: the radar sweep angle (rad) */
export const sweepAt = (f: number): number => (f / FPS) * 3.4;
/** shot 12: the steering toy missile: along-track param and the box's beep (0..1 pulses) */
export const toyAt = (f: number): number => clamp01((f - EV.STEER12[0]) / (EV.STEER12[1] - EV.STEER12[0] + 14));
export const beepAt = (f: number): number => (f >= EV.STEER12[0] - 4 && f < EV.STEER12[1] + 12 && Math.floor(f / 6) % 2 === 0 ? 1 : 0);
/** shot 5b: the toy test missile's flight over the toy landscape (a smooth bank toward the target model) */
export const flightPos = (f: number): V3 => {
  const w = glide((f - EV.CUT5 + 2) / (EV.BANK5[1] - EV.CUT5 + 34));
  return [lerp(5.5, -4.2, w), lerp(15, 3.4, w ** 1.25), lerp(2.0, -9.6, w) + 2.6 * Math.sin(Math.PI * w)];
};
export const flightAt = (f: number): { p: V3; yaw: number; bank: number } => {
  const a = flightPos(f), b = flightPos(f + 2), w = glide((f - EV.CUT5 + 2) / (EV.BANK5[1] - EV.CUT5 + 34));
  return { p: a, yaw: Math.atan2(b[0] - a[0], b[2] - a[2]), bank: 0.55 * Math.sin(Math.PI * Math.min(1, w * 1.3)) };
};

// ---------------- camera ----------------
export type Cam = { pos: V3; look: V3; fov: number; roll: number };
type Shot = Partial<Cam> & { pos: V3; look: V3 };
type Key = { f: number; dur?: number; cut?: boolean; s: (f: number) => Shot };
const mix = (a: Cam, b: Cam, k: number): Cam => ({
  pos: a.pos.map((v, i) => v + (b.pos[i] - v) * k) as V3, look: a.look.map((v, i) => v + (b.look[i] - v) * k) as V3,
  fov: a.fov + (b.fov - a.fov) * k, roll: a.roll + (b.roll - a.roll) * k,
});
const full = (c: Shot): Cam => ({ fov: 40, roll: 0, ...c });
const run = (keys: Key[], f: number) => {
  let cur = full(keys[0].s(f));
  for (let i = 1; i < keys.length; i++) {
    const k = keys[i];
    if (f < k.f) break;
    cur = k.cut ? full(k.s(f)) : mix(cur, full(k.s(f)), glide((f - k.f) / (k.dur ?? 24)));
  }
  return cur;
};
const T = (f: number) => f / FPS;
/** push-in factor since f0: the subject grows ~rate per frame; `punch` raises it (8 f soft edges) for the first n frames */
const pushK = (f: number, f0: number, rate: number, punch = 0, n = 35) => {
  const x = Math.max(0, f - f0);
  let s = rate * x;
  if (punch > rate) for (let i = 0; i < Math.min(x, n); i++) s += (punch - rate) * Math.max(0, Math.min(1, (i + 0.5) / 8, (n - i - 0.5) / 8));
  return Math.exp(-s);
};
/** dolly push: camera slides toward the look point by factor k */
const dolly = (pos: V3, look: V3, k: number, rest: Partial<Cam> = {}): Shot =>
  ({ pos: [look[0] + (pos[0] - look[0]) * k, look[1] + (pos[1] - look[1]) * k, look[2] + (pos[2] - look[2]) * k], look, ...rest });
/** push a shot in from frame f0 at `rate` (punch as in pushK, starting at punchAt) */
const P = (s: Shot, f: number, f0: number, rate = 0.0025, punch = 0, n = 35, punchAt = f0): Shot =>
  dolly(s.pos, s.look, pushK(f, f0, rate) * (punch ? pushK(f, punchAt, 0, punch, n) : 1), { fov: s.fov, roll: s.roll });
const gl = (f: number, f0: number, dur: number) => glide((f - f0) / dur);
const between = (a: Cam, b: Cam, u: number): Shot => mix(a, b, u);
const C = (pos: V3, look: V3, fov: number, roll = 0): Cam => ({ pos, look, fov, roll });

/** card heights (cast.ts design: an adult's head top stands ~1.75 m, the head blob is ~0.48 m) */
export const HEAD_TOP = 1.75, HEAD_H = 0.48;
/** eye point of a card standing at p (DOF focus) */
export const eyes = (p: V3, s = 1): V3 => [p[0], p[1] + 1.52 * s, p[2]];


// ---- per-shot cameras ----
const CN = SPOT.CONE, HT = SPOT.HATCH, BD = SPOT.BOARD, BX = SPOT.BOX, BL = SPOT.BAL, CZ = SPOT.CUT_Z, MECH_UNUSED = 0;
// 1 (0-167): the lab, the gleaming nose cone on its stand; Skinner pats it; the camera pushes in on the hatch as the pigeons peek
const S1 = (f: number): Shot => {
  const a = C([1.7, 1.5, 5.0], [-0.95, 1.95, -3.2], 42, 0.02), b = C([HT[0] + 0.0, 2.0, 1.15], [HT[0], 2.0, HT[2]], 40, -0.015);
  return P(between(a, b, gl(f, EV.PUSH1, 26)), f, 0, 0.0014, 0.006, 12, EV.HATCH1 - 3);
};
// 2 (168-284): Skinner at the chalkboard, the pictogram plan
const S2 = (f: number): Shot => {
  const a = C([0.9, 1.6, 0.9], [1.0, 1.75, -6.7], 44, 0.02), b = C([1.0, 1.62, -0.5], [1.1, 1.8, -6.8], 42, -0.015);
  return P(between(a, b, gl(f, EV.NAME2 - 12, 40)), f, 168, 0.0016, 0.005, 12, EV.NAME2 - 3);
};
// 3 (285-361): the training box close-up, push in on the pecking pigeon
const S3 = (f: number): Shot => P({ pos: [BX[0] + 0.05, 1.62, 2.75], look: [BX[0] + 0.05, 1.5, BX[2]], fov: 38, roll: -0.015 }, f, 285, 0.0026, 0.006, 12, EV.PECK3[0] - 3);
// 4 (362-502): the nose-cone cutaway: three screens glow, three pigeons hop into their seats
const S4 = (f: number): Shot => {
  const a = C([-0.4, 2.1, 6.4], [-0.4, 1.9, CZ + 0.4], 44, 0.012), b = C([-0.4, 1.7, 5.3], [-0.4, 1.45, CZ + 0.2], 42, -0.012);
  return P(between(a, b, gl(f, EV.HOP4[0] - 24, 60)), f, 362, 0.0016, 0.005, 12, EV.SCREENS4 - 3);
};
// 5a (503-599): the screen close-up, pull back for the peck; 5b (600-654): the bright sky, the toy missile
const S5a = (f: number): Shot => {
  const a = C([-0.1, 1.5, 0.7], [-0.1, 1.5, CZ], 38, 0.015), b = C([-0.2, 1.3, 0.5], [-0.15, 1.35, CZ], 40, -0.01);
  return P(between(a, b, gl(f, EV.PECK5 - 22, 26)), f, 503, 0.0026, 0.005, 12, EV.PECK5 - 3);
};
const S5b = (f: number): Shot => P({ pos: [-1, 9.5, 17.5], look: [-1.5, 8.2, -3], fov: 52, roll: 0.03 }, f, EV.CUT5, 0.0012);
// 6a (655-724): the table of mistakes, Skinner's face-palm; 6b (725-745): the rule on the chalkboard; 6c (746-802): the vote of three
const S6a = (f: number): Shot => P({ pos: [1.25, 1.45, 1.3], look: [1.25, 1.2, SPOT.TABLE[2]], fov: 46, roll: 0.015 }, f, 655, 0.0018, 0.006, 12, EV.CLOUD6 - 3);
const S6b = (f: number): Shot => P({ pos: [1.2, 1.6, -1.6], look: [1.3, 1.75, -6.8], fov: 40, roll: -0.015 }, f, EV.CUT6B, 0.0022);
const S6c = (f: number): Shot => P({ pos: [1.1, 1.4, 0.1], look: [1.1, 1.28, SPOT.TABLE[2]], fov: 40, roll: 0.02 }, f, EV.CUT6C, 0.002, 0.006, 12, EV.AYE6[0] - 3);
// 7 (803-855): the ballot box with the toy missile above it
const S7 = (f: number): Shot => P({ pos: [BL[0] + 0.1, 1.95, 3.3], look: [BL[0] + 0.1, 1.8, BL[2]], fov: 44, roll: 0.012 }, f, 803, 0.0024, 0.006, 12, EV.VOTE7[0] - 3);
// 8 (856-942): the funding office: the desk, the cash sliding to Skinner
const S8 = (f: number): Shot => {
  const a = C([0.3, 1.6, 3.0], [0.1, 1.45, -1.6], 46, 0.02), b = C([-0.1, 1.5, 2.0], [-0.05, 1.3, -1.2], 42, -0.015);
  return P(between(a, b, gl(f, EV.SLIDE8 - 6, 40)), f, 856, 0.0016, 0.006, 12, EV.SLIDE8 - 3);
};
// 9a (943-995): the pigeon loft at golden hour; 9b (996-1065): the cancel stamp on the blueprint, then the wall calendar
const S9a = (f: number): Shot => P({ pos: [0.6, 1.55, 2.6], look: [0.0, 1.8, -2.3], fov: 46, roll: 0.02 }, f, 943, 0.0018, 0.005, 12, EV.FLUTTER9[0] - 3);
const S9b = (f: number): Shot => {
  const a = C([0.1, 2.0, 1.7], [0, 0.95, -0.2], 40, 0.02), c = C([0.0, 2.15, 0.0], [0.0, 2.15, -1.9], 38, -0.01);
  return P(between(a, c, gl(f, EV.CALCUT9 - 2, 10)), f, EV.CUT9, 0.002, 0.007, 12, EV.STAMP9 - 3);
};
// 10 (1066-1183): the radar room: Skinner slumps at the edge, the officers salute the sweep, the pigeon's side-eye
const S10 = (f: number): Shot => {
  const a = C([-0.6, 1.5, 3.6], [-0.7, 1.4, -1.0], 44, 0.02), b = C([0.2, 1.5, 1.2], [0.0, 1.55, SPOT.SCOPE[2]], 40, -0.015), c = C([-1.5, 1.2, 1.4], [-2.0, 1.1, -0.5], 38, 0.015);
  return P(between(between(a, b, gl(f, EV.RADAR10[0] - 28, 34)) as Cam, c, gl(f, EV.SIDEEYE10 - 20, 22)), f, 1066, 0.0012, 0.004, 12, EV.SLUMP10 - 3);
};
// 11 (1184-1374): the Navy office: wide, the folder, the drawing, the stamp, the nod
const S11 = (f: number): Shot => {
  const a = C([0.3, 1.6, 2.4], [0.1, 1.55, -2.6], 46, 0.02), b = C([0.0, 1.9, -0.2], [-0.1, 1.0, -2.2], 38, -0.012), c = C([0.2, 1.65, 1.2], [0.1, 1.55, -2.4], 40, 0.012);
  return P(between(between(a, b, gl(f, EV.FOLDER11 - 8, 30)) as Cam, c, gl(f, EV.STAMP11[0] - 24, 30)), f, 1184, 0.0012, 0.005, 12, EV.FOLDER11 - 3);
};
// 12a (1375-1480): the drawer + the calendar; 12b (1481-1569): the electronics rack and the steering toy missile
const S12a = (f: number): Shot => P({ pos: [-2.2, 1.65, 1.0], look: [-2.8, 1.75, -3.5], fov: 44, roll: 0.02 }, f, 1375, 0.0016, 0.005, 12, EV.CAL12[0] - 3);
const S12b = (f: number): Shot => {
  const a = C([1.2, 1.7, 2.4], [2.5, 1.6, -3.3], 46, -0.02), b = C([2.0, 1.45, 1.4], [2.9, 1.3, -2.3], 42, 0.015);
  return P(between(a, b, gl(f, EV.HANG12 - 18, 40)), f, EV.CUT12, 0.0016, 0.005, 12, EV.STEER12[0] - 3);
};
// 13a (1570-1648): the modern office: the tease; 13b (1649-1769): the ledge, the proud pigeon, the wink
const S13a = (f: number): Shot => P({ pos: [0.8, 1.55, 2.4], look: [0.0, 1.35, -2.0], fov: 46, roll: -0.02 }, f, 1570, 0.0016, 0.005, 12, EV.TEASE13[0] - 3);
const S13b = (f: number): Shot => {
  const L = SPOT.LEDGE, a = C([L[0] + 0.45, L[1] + 0.55, 3.8], [L[0] + 0.05, L[1] + 0.55, 0.1], 38, 0.02), b = C([L[0] + 0.25, L[1] + 0.58, 2.7], [L[0] + 0.0, L[1] + 0.6, 0.1], 34, -0.01);
  return P(between(a, b, gl(f, EV.PUFF13[0] - 12, 60)), f, EV.CUT13, 0.0022, 0.005, 12, EV.PUFF13[0] - 3);
};

const CAMS: Record<number, Key[]> = {
  1: [{ f: 0, s: S1 }],
  2: [{ f: 168, s: S2 }],
  3: [{ f: 285, s: S3 }],
  4: [{ f: 362, s: S4 }],
  5: [{ f: 503, s: S5a }, { f: EV.CUT5, cut: true, s: S5b }],
  6: [{ f: 655, s: S6a }, { f: EV.CUT6B, cut: true, s: S6b }, { f: EV.CUT6C, cut: true, s: S6c }],
  7: [{ f: 803, s: S7 }],
  8: [{ f: 856, s: S8 }],
  9: [{ f: 943, s: S9a }, { f: EV.CUT9, cut: true, s: S9b }],
  10: [{ f: 1066, s: S10 }],
  11: [{ f: 1184, s: S11 }],
  12: [{ f: 1375, s: S12a }, { f: EV.CUT12, cut: true, s: S12b }],
  13: [{ f: 1570, s: S13a }, { f: EV.CUT13, cut: true, s: S13b }],
};

// impact kicks: the image offset flips sign every frame (~3 px at 720p per unit), decays to 0 in 7 f, roll +-0.23 deg
// per unit; they start on the first frame at/after the event. No hand-held float.
export const KICKS: [number, number][] = [[EV.HATCH1 / FPS, 0.6], [EV.PECK3[0] / FPS, 0.3], [EV.PECK3[1] / FPS, 0.3], [EV.PECK3[2] / FPS, 0.3], [EV.PECK5 / FPS, 0.4], [EV.VOTE7[0] / FPS, 0.3],
  [EV.VOTE7[1] / FPS, 0.3], [EV.VOTE7[2] / FPS, 0.3], [EV.COIN8 / FPS, 0.4], [EV.STAMP9 / FPS, 1.4], [EV.PALM6 / FPS, 0.3], [EV.STAMP11[0] / FPS, 0.5]];
export const kickAt = (t: number) => {
  let a = 0;
  for (const [t0, g] of KICKS) {
    const n = Math.floor((t - t0) * FPS + 1e-6);
    if (n >= 0 && n < 7) a += g * (n % 2 ? -1 : 1) * (1 - n / 7) ** 1.5;
  }
  return a;
};
export const camAt = (id: number, f: number): Cam => {
  const c = run(CAMS[id], f), a = kickAt(T(f));
  if (!a) return c;
  const d: V3 = [c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]];
  const L = Math.hypot(...d), h = Math.hypot(d[0], d[2]) || 1;
  const m = (3 / 640) * Math.tan((c.fov * Math.PI) / 360) * L * a; // metres at the look distance for 3 px x a
  return { ...c, look: [c.look[0] - (d[2] / h) * m, c.look[1] + 0.6 * m, c.look[2] + (d[0] / h) * m], roll: c.roll + a * 0.004 };
};
/** frame at which the current key's move has finished (for picking billboard views per key, not per frame) */
export const keyEnd = (id: number, f: number) => {
  let e = 0;
  for (const k of CAMS[id]) if (f >= k.f) e = k.f + (k.cut ? 0 : k.dur ?? 24);
  return Math.max(f, e);
};

// ---------------- foreground layer (composition.md 3.3, depth.md 3.5.4) ----------------
/** Near framing props, cut by a frame edge and blurred by the shot's DOF. space "cam": pos is in camera space (x right,
 *  y up, z forward, metres); "world": a world position. Drawn by sets.ts fgUpdate from these kit names.
 *  Kits: flask (a lab flask), cogs (a pair of brass gears), tubes (a glowing tube), plant (a leafy office plant). */
export type Fg = { a: number; b: number; kit: string; pos: V3; s?: number; yaw?: number; space?: "world" | "cam"; tilt?: number };
export const FOREGROUND: Fg[] = [
  { a: 168, b: 285, kit: "flask", pos: [0.5, -0.8, 1.9], space: "cam", yaw: 0.0, s: 0.5 },
  { a: 1375, b: 1481, kit: "tubes", pos: [0.55, -0.7, 1.8], space: "cam", yaw: 0.3, s: 1.0 },
  { a: 1570, b: 1649, kit: "plant", pos: [-0.62, -0.74, 1.9], space: "cam", yaw: 0.3, s: 1.0 },
];

// ---------------- lens: depth of field ----------------
/** Lens blur per beat (thin lens). cInf = blur-disc radius in px at 1080x1920 for things at infinity; 0 = all sharp.
 *  CU 12-16, MS 10-12, wides / aerials 0. Entries switch on cuts (no dur) or ramp with the camera move they share
 *  f / dur with. focus = world point (else the camera look point). */
export type Dof = { f: number; dur?: number; cInf: number; focus?: (f: number) => V3 };
export const DOF: Dof[] = [
  { f: 0, cInf: 5, focus: () => [-0.9, 1.9, -3.0] },
  { f: EV.PUSH1, dur: 26, cInf: 9, focus: () => [HT[0], 2.0, HT[2] + 0.1] },
  { f: 168, cInf: 7, focus: () => [0.5, 1.6, -6.0] },
  { f: 285, cInf: 11, focus: () => [BX[0] - 0.1, 1.38, BX[2]] },
  { f: 362, cInf: 4, focus: () => [0, 1.2, CZ + 0.7] },
  { f: 503, cInf: 12, focus: () => [0, 1.5, CZ] },
  { f: EV.PECK5 - 22, dur: 26, cInf: 9, focus: () => [-0.15, 1.3, CZ + 0.6] },
  { f: EV.CUT5, cInf: 0 },
  { f: 655, cInf: 8, focus: () => [1.0, 1.2, SPOT.TABLE[2]] },
  { f: EV.CUT6B, cInf: 7, focus: () => [1.2, 1.7, -6.5] },
  { f: EV.CUT6C, cInf: 10, focus: () => [1.05, 1.25, SPOT.TABLE[2]] },
  { f: 803, cInf: 9, focus: () => [BL[0], 1.7, BL[2]] },
  { f: 856, cInf: 7, focus: () => [0.0, 1.4, -1.4] },
  { f: 943, cInf: 7, focus: () => [0.0, 1.9, -1.0] },
  { f: EV.CUT9, cInf: 10, focus: () => SPOT.BP },
  { f: EV.CALCUT9 - 2, dur: 10, cInf: 8, focus: () => SPOT.CAL },
  { f: 1066, cInf: 6, focus: () => [-1.0, 1.3, -0.7] },
  { f: EV.RADAR10[0] - 28, dur: 34, cInf: 8, focus: () => [0.0, 1.5, SPOT.SCOPE[2] + 1.2] },
  { f: EV.SIDEEYE10 - 20, dur: 22, cInf: 10, focus: () => [-2.0, 1.0, -0.5] },
  { f: 1184, cInf: 6, focus: () => [0, 1.5, -2.4] },
  { f: EV.FOLDER11 - 8, dur: 30, cInf: 10, focus: () => [0, 1.0, -2.2] },
  { f: EV.STAMP11[0] - 24, dur: 30, cInf: 7, focus: () => [0.1, 1.5, -2.5] },
  { f: 1375, cInf: 7, focus: () => [-2.5, 1.6, -3.4] },
  { f: EV.CUT12, cInf: 7, focus: () => [2.6, 1.5, -3.0] },
  { f: 1570, cInf: 6, focus: () => [0.2, 1.3, -2.0] },
  { f: EV.CUT13, cInf: 9, focus: () => [SPOT.LEDGE[0], SPOT.LEDGE[1] + 0.7, 0.1] },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)];
  const k = d.dur ? Math.min(1, (f - d.f) / d.dur) : 1;
  return { cInf: p.cInf + (d.cInf - p.cInf) * k, focus: d.focus };
};
/** what the lens focuses on (DOF): the DOF table's focus point, else the camera look point */
export const focusAt = (id: number, f: number): V3 => {
  const d = dofAt(f);
  return d.focus ? d.focus(f) : camAt(id, f).look;
};
