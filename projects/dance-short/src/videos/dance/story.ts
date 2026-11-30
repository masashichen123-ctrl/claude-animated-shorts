// Timeline of "The Great Stink" (London, summer 1858): 11 narrative shots locked to the voice (voice/words.json, SHOTS.md),
// split here into 19 camera SEGMENTS (a segment = one set + one light + one camera program; a cut inside a shot starts a new
// segment). Also the event frames the sound is timed to, the set anchors shared by sets / cast / cameras, the camera grammar of
// the template (continuous slow push-ins; symmetric smootherstep glides 18-40 f; big reframes are cuts; impacts are 7-frame
// flip kicks; no hand-held float) and the per-segment depth of field.
//
// CONTRACTS (other owners import these; change them only together with the readers):
//   SetName, Light, ShotDef, SHOTS, XFADE, FLASH_AT, layersAt, setOf    -> Stink.tsx, world.ts, cast.ts, sets.ts
//   SPOT, EV                                                           -> sets + cast
//   camAt, keyEnd, kickAt, dofAt, focusAt, FOREGROUND                  -> world.ts, Stink.tsx, sets.ts
export const FPS = 30;
export const TOTAL = 1650;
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
 *  river: the Thames, the palace + clock tower, the terrace, the barges; chamber: the debating chamber; cutaway: the terrace of
 *  houses cut open (toilets, pipes, the outfall); cauldron: the river as a soup pot; ward: the cholera ward; treasury: the
 *  treasurer's office; xsection: the city cut open; office: Bazalgette's drawing office; sewer: the brick cathedral; pump: the
 *  beam-engine pumping station; country: the green edge of London */
export type SetName = "river" | "chamber" | "cutaway" | "cauldron" | "ward" | "treasury" | "xsection" | "office" | "sewer" | "pump" | "country";
export type Light = "day" | "overcast" | "interior" | "warm" | "golden";
/** alt: cuts inside the segment to another set from frame alt[i][0] */
export type ShotDef = { id: number; a: number; b: number; set: SetName; light: Light; shot: number };
// frame ranges from SHOTS.md (b = exclusive end)
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 108, set: "river", light: "day", shot: 1 },          // HOOK: the palace, the stink cloud rolls in, MPs pinch their noses
  { id: 2, a: 108, b: 131, set: "chamber", light: "interior", shot: 1 },  // the chamber, every MP with a peg; the gavel; FLASH
  { id: 3, a: 131, b: 203, set: "river", light: "day", shot: 2 },         // the Thames with barges, stink lines
  { id: 4, a: 203, b: 280, set: "cutaway", light: "warm", shot: 2 },      // toilets, pipes, the outfall
  { id: 5, a: 280, b: 316, set: "river", light: "day", shot: 3 },         // the blazing sun, the thermometer pops
  { id: 6, a: 316, b: 368, set: "cauldron", light: "day", shot: 3 },      // the river is a cauldron
  { id: 7, a: 368, b: 501, set: "river", light: "day", shot: 4 },         // up the riverbank to Parliament, the cloud moves in
  { id: 8, a: 501, b: 646, set: "chamber", light: "interior", shot: 5 },  // curtains soaked in chemicals; the finger tickles
  { id: 9, a: 646, b: 775, set: "chamber", light: "interior", shot: 6 },  // Disraeli and the Styx
  { id: 10, a: 775, b: 915, set: "ward", light: "overcast", shot: 7 },    // the calendar, the cholera ward
  { id: 11, a: 915, b: 1111, set: "chamber", light: "warm", shot: 8 },    // the lounging MPs sprint; the bill; the coins
  { id: 12, a: 1111, b: 1216, set: "treasury", light: "interior", shot: 9 }, // the treasurer, the map
  { id: 13, a: 1216, b: 1279, set: "xsection", light: "warm", shot: 9 },  // the city cut open
  { id: 14, a: 1279, b: 1375, set: "office", light: "interior", shot: 10 }, // Bazalgette
  { id: 15, a: 1375, b: 1466, set: "sewer", light: "interior", shot: 10 }, // the brick cathedral
  { id: 16, a: 1466, b: 1487, set: "pump", light: "interior", shot: 10 }, // the pumping station
  { id: 17, a: 1487, b: 1530, set: "country", light: "day", shot: 10 },   // the green edge of London
  { id: 18, a: 1530, b: 1593, set: "river", light: "day", shot: 11 },     // the clean Thames, tea on the terrace
  { id: 19, a: 1593, b: 1650, set: "river", light: "day", shot: 11 },     // the fish winks
];
/** 5-frame anchored dissolves (place / time changes) at 775, 1279, 1530; a white flash after the hook at 131 */
export const XFADE: Record<number, number> = { 10: 5, 14: 5, 18: 5 };
export const FLASH_AT = 131;

export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
/** the set a segment shows at frame f */
export const setOf = (id: number, _f: number): SetName => SHOTS[id - 1].set;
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
  CLOUD1: 68, PEG1: 99, CUT1B: 108, GAVEL1: 127, FLASH: 131,
  STINK2: 150, STINK2B: 181, CUTAWAY: 203, FLUSH1: 209, FLUSH2: 225, DRAIN: 233, BLOOP2: 246, POUR: 257,
  SUN3: 280, THERMO: 299, CAULDRON: 316, BOIL: 326, LADLE: 340, COOK: 348,
  LOW4: 371, DRIFT4: 426, INSIDE4: 465, RUN4: 473,
  DUNK5: 515, HANG5: 563, HANGEND5: 577, CUT5: 600, FINGER5: 604, HAT5: 612,
  RISE6: 655, STYX6: 694, FERRY6: 706, MON6: 730, MON6B: 743, GASP6: 761,
  CAL7: 798, WARD7: 840, SHAKE7: 853, CART7: 862, WAVE7: 888,
  LOUNGE8: 915, WHIFF8: 945, LEAP8: 954, SPRINT8: 967, CALRIF8: 994, STAMP8: 1023, BAGS8: 1043, CRASH8: 1060, POINT8: 1078,
  TREAS9: 1111, CHEQUE9: 1133, SMILE9: 1179, MAP9: 1195, CUT9: 1216, PEER9: 1225, GULP9: 1253,
  STRIDE10: 1284, UNROLL10: 1306, DRAW10: 1336, SEWER10: 1375, FLOW10: 1390, CARRY10: 1421, PUMP10: 1466, EDGE10: 1487,
  BREATH11: 1554, TIP11: 1568, FISH11: 1593, UNPEG11: 1601, WINK11: 1610,
};

// ---------------- set anchors (each set's local frame = world frame) ----------------
// river: water plane y = 0 for z > -9; quay wall at z = -9; terrace y = 2.4 for z -16..-9; the palace facade on z = -16 (x 5..70
//   bays every 5.5 m, wing at x -10..-21), the clock tower x -3.5..3.5 (front z -15 .. -24, top ~42 m); the landing steps x 16..22.
// chamber: room x -11..11, z -18..8, benches x +-(3.5..9.5), the Speaker's chair at z -17, the table of the House z -9..-4.
export const SPOT = {
  TERRACE_Y: 2.4, FACADE_Z: -16, QUAY_Z: -9,
  TOWER: [0, 0, -19.5] as V3,
  THERMO: [14, 0, -6.5] as V3,
  TABLE: [0, 0.9, -9] as V3, BOX: [1.55, 1.0, -6.9] as V3, DESK: [0, 0.82, -1] as V3,
  CURT_X: -10.4,
  WINDOW_Z: [-12.5, -5.5, 1.5] as number[],
  PICTURE: [-10.8, 3.6, -9] as V3,
  CUT_X: [-9, 0, 9] as number[], CUT_FLOOR: 4.4,
  POT: [0, 0, -8] as V3,
  WARD_BED_Z: [-2, -5.6, -9.2, -12.8, -16.4, -20] as number[],
  DRAW: [0, 0.95, -2.2] as V3,
  BEAM: [0, 9.5, -8] as V3,
  XS_FACE: 0,
};
export const groundY = (_x: number, _z: number) => 0;

// ---------------- prop / actor timelines ----------------
export const step = (f: number, f0: number, dur = 8) => glide((f - f0) / dur);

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
/** zoom push (camera stays put): tan(fov/2) shrinks by k */
const zoom = (pos: V3, look: V3, fov: number, k: number, rest: Partial<Cam> = {}): Shot =>
  ({ pos, look, fov: (360 / Math.PI) * Math.atan(Math.tan((fov * Math.PI) / 360) * k), ...rest });
/** push a shot in from frame f0 at `rate` (punch as in pushK, starting at punchAt) */
const P = (s: Shot, f: number, f0: number, rate = 0.0025, punch = 0, n = 35, punchAt = f0): Shot =>
  dolly(s.pos, s.look, pushK(f, f0, rate) * (punch ? pushK(f, punchAt, 0, punch, n) : 1), { fov: s.fov, roll: s.roll });
/** zoom version of P */
const Z = (s: Shot, f: number, f0: number, rate = 0.0025, punches: [number, number, number][] = []): Shot => {
  let k = pushK(f, f0, rate);
  for (const [at, rt, n] of punches) k *= pushK(f, at, 0, rt, n);
  return zoom(s.pos, s.look, s.fov ?? 40, k, { roll: s.roll });
};
const gl = (f: number, f0: number, dur: number) => glide((f - f0) / dur);
const between = (a: Cam, b: Cam, u: number): Shot => mix(a, b, u);
const C = (pos: V3, look: V3, fov: number, roll = 0): Cam => ({ pos, look, fov, roll });

/** card heights (cast.ts design: an adult's head top stands ~1.75 m, the head blob is ~0.48 m) */
export const HEAD_TOP = 1.75, HEAD_H = 0.48;
/** eye point of a card standing at p (DOF focus) */
export const eyes = (p: V3, s = 1): V3 => [p[0], p[1] + 1.52 * s, p[2]];

// ---- per-segment cameras ----
const S1 = (f: number): Shot => P(between(C([-3, 4.5, 62], [-2, 19.5, -20], 40, 0.01), C([9.5, 7.2, 24], [9.5, 9.6, -16], 38, -0.01), gl(f, 10, 92)) as Cam, f, 0, 0.0016);
const S2 = (f: number): Shot => P({ pos: [-1.6, 1.8, 0.6], look: [2.4, 1.9, -7.5], fov: 52, roll: 0.02 }, f, 108, 0.004, 0.006, 12, EV.GAVEL1 - 3);
const S3 = (f: number): Shot => P(between(C([10, 4.4, 40], [2, 3.8, 0], 46, 0.015), C([8, 4.0, 33], [1, 3.4, -2], 44, -0.01), gl(f, 131, 70)) as Cam, f, 131, 0.0018);
const S4 = (f: number): Shot => {
  const a0 = C([-8.9, 5.6, 12.0], [-8.7, 4.7, -2], 38, 0.015), a = C([-8.8, 5.6, 8.0], [-8.8, 5.3, -2], 32, -0.01), b = C([-6.0, 2.4, 17.0], [-6.0, 2.4, -2], 46, -0.02), c = C([28.0, 0.6, 3.5], [17.4, -1.9, -3.2], 40, 0.02), d = C([4, 5.0, 40], [2, 4.6, -1], 46, -0.01);
  const x = f < EV.DRAIN - 4 ? between(between(a0, a, gl(f, 203, 12)) as Cam, b, gl(f, EV.FLUSH1 + 12, 16)) as Cam : c;
  return P(between(x, d, gl(f, EV.POUR + 6, 22)) as Cam, f, 203, 0.0016, 0.006, 12, EV.DRAIN - 3);
};
const S5 = (f: number): Shot => P(between(C([12, 2.2, 28], [10, 11, -8], 54, 0.02), C([12, 2.2, 28], [11, 15, -8], 54, -0.01), gl(f, EV.THERMO - 12, 22)) as Cam, f, 280, 0.0016, 0.006, 12, EV.THERMO - 3);
const S6 = (f: number): Shot => P(between(C([-2, 13, 13], [0, 3.4, -8], 46, 0.02), C([3, 12, 12], [0, 3.4, -8], 44, -0.02), gl(f, 330, 38)) as Cam, f, 316, 0.002, 0.006, 12, EV.BOIL - 3);
const S7 = (f: number): Shot => {
  const a = C([8, 1.0, 16], [3, 10, -14], 50, 0.02), b = C([15, 3.4, 0.5], [12.5, 5.0, -13], 38, -0.015), c = C([14, 4.4, -1.5], [11.5, 5.6, -13], 34, 0.01);
  return P(between(between(a, b, gl(f, 396, 40)) as Cam, c, gl(f, 452, 22)) as Cam, f, 368, 0.0014, 0.006, 12, EV.RUN4 - 3);
};
const S8 = (f: number): Shot => {
  if (f >= EV.CUT5) return P(C([-5.0, 2.4, 0.2], [-9.7, 2.3, -6.2], 36, -0.02), f, EV.CUT5, 0.0028, 0.006, 12, EV.HAT5 - 3);
  const a = C([0.6, 2.3, -0.2], [-10, 2.9, -6.6], 44, 0.02), b = C([-0.4, 2.3, -1.4], [-10, 3.2, -6.8], 40, -0.02);
  return P(between(a, b, gl(f, EV.HANG5 - 14, 28)) as Cam, f, 501, 0.0016, 0.005, 12, EV.DUNK5 - 3);
};
const S9 = (f: number): Shot => P(between(C([0.6, 2.4, 4.6], [0.7, 3.0, -6], 46, 0.02), C([0.4, 2.8, 4.8], [0.8, 4.0, -6], 48, -0.015), gl(f, EV.STYX6 - 12, 40)) as Cam, f, 646, 0.0012, 0.006, 12, EV.STYX6 - 3);
const S10 = (f: number): Shot => {
  if (f < EV.WARD7) return P(C([0.4, 2.7, -8.5], [0, 3.0, -19], 36, 0.02), f, 775, 0.002, 0.004, 12, EV.CAL7 - 3);
  const a = C([-0.2, 1.5, -1.0], [4.6, 1.4, -7.5], 46, -0.02), b = C([0.2, 1.5, -1.6], [4.4, 1.4, -9], 44, 0.015);
  return P(between(a, b, gl(f, 880, 26)) as Cam, f, EV.WARD7, 0.0016, 0.006, 12, EV.SHAKE7 - 3);
};
const S11 = (f: number): Shot => {
  if (f >= EV.POINT8) return P(C([-3.0, 3.0, 2.0], [-10.4, 5.2, -8.0], 42, 0.02), f, EV.POINT8, 0.002, 0.005, 12, EV.POINT8 - 2);
  if (f >= EV.BAGS8) return P(C([0.2, 1.5, 0.5], [0, 1.6, -7], 54, -0.015), f, EV.BAGS8, 0.0018, 0.008, 12, EV.CRASH8 - 3);
  if (f >= EV.CALRIF8 - 2) return P(C([0.2, 2.7, -2.0], [0, 1.1, -7.6], 40, 0.02), f, EV.CALRIF8 - 2, 0.002, 0.008, 12, EV.STAMP8 - 3);
  return P(between(C([-0.8, 1.9, 0.8], [4.0, 1.8, -9.5], 50, 0.02), C([-1.9, 1.9, 1.8], [2.8, 1.9, -7], 50, -0.02), gl(f, 946, 36)) as Cam, f, 915, 0.0012, 0.006, 12, EV.LEAP8 - 3);
};
const S12 = (f: number): Shot => {
  if (f >= EV.SMILE9 - 2) return P(C([0.4, 2.0, 1.6], [0, 1.9, -4], 34, 0.02), f, EV.SMILE9 - 2, 0.0018, 0.005, 12, EV.MAP9 - 3);
  return P(between(C([0.0, 1.9, 4.5], [0, 1.7, -6], 42, 0.02), C([0.4, 1.9, 2.5], [0, 1.8, -5], 38, -0.015), gl(f, 1140, 36)) as Cam, f, 1111, 0.0014, 0.006, 12, EV.TREAS9 - 3);
};
const S13 = (f: number): Shot => P(between(C([2, -3.5, 32], [0, -3.8, 0], 46, 0.015), C([-2.0, -6.0, 13.5], [-4.6, -6.6, 0], 38, -0.02), gl(f, EV.PEER9 - 8, 30)) as Cam, f, 1216, 0.0016, 0.006, 12, EV.PEER9 - 3);
const S14 = (f: number): Shot => P(between(C([2.6, 1.7, 0.8], [-0.4, 1.7, -4.0], 44, 0.02), C([1.0, 2.1, -0.4], [0, 1.1, -3.2], 38, -0.015), gl(f, EV.UNROLL10 - 8, 40)) as Cam, f, 1279, 0.0014, 0.006, 12, EV.UNROLL10 - 3);
const S15 = (f: number): Shot => {
  const k = glide((f - EV.CARRY10 + 6) / 40);
  return P(C([0.25, 1.95, 10 - 16 * k], [0, 3.2, -30 - 16 * k], 58 - 8 * k, 0.012 - 0.025 * k), f, EV.SEWER10, 0.0012, 0.005, 12, EV.FLOW10 - 3);
};
const S16 = (f: number): Shot => P(C([1.0, 1.6, 11.5], [0.2, 9.6, -8], 62, 0.02), f, EV.PUMP10, 0.0018, 0.005, 12, EV.PUMP10 - 3);
const S17 = (f: number): Shot => P(between(C([-16, 5.0, 34], [-6, 7.0, -22], 52, 0.02), C([10, 5.0, 28], [30, 3.0, -18], 50, -0.015), gl(f, 1487, 42)) as Cam, f, 1487, 0.0008);
const S18 = (f: number): Shot => f >= EV.TIP11 - 2 ? P(C([8.0, 5.0, -15.6], [8.0, 3.8, -9], 66, 0.01), f, EV.TIP11 - 2, 0.0016, 0.004, 12, EV.TIP11 - 2) : P(between(C([9, 6.0, 30], [6, 8.0, -12], 46, 0.015), C([8, 5.6, 8], [8.4, 4.2, -12], 38, -0.01), gl(f, 1534, 58)) as Cam, f, 1530, 0.0012, 0.006, 12, EV.TIP11 - 3);
const S19 = (f: number): Shot => P(C([7.6, 0.55, 9.0], [7.2, 0.75, 4.0], 30, 0.01), f, EV.FISH11, 0.0018, 0.006, 12, EV.WINK11 - 3);

const CAMS: Record<number, Key[]> = {
  1: [{ f: 0, s: S1 }], 2: [{ f: 108, s: S2 }], 3: [{ f: 131, s: S3 }], 4: [{ f: 203, s: S4 }], 5: [{ f: 280, s: S5 }], 6: [{ f: 316, s: S6 }],
  7: [{ f: 368, s: S7 }], 8: [{ f: 501, s: S8 }, { f: EV.CUT5, cut: true, s: S8 }], 9: [{ f: 646, s: S9 }],
  10: [{ f: 775, s: S10 }, { f: EV.WARD7, cut: true, s: S10 }],
  11: [{ f: 915, s: S11 }, { f: EV.CALRIF8 - 2, cut: true, s: S11 }, { f: EV.BAGS8, cut: true, s: S11 }, { f: EV.POINT8, cut: true, s: S11 }],
  12: [{ f: 1111, s: S12 }, { f: EV.SMILE9 - 2, cut: true, s: S12 }], 13: [{ f: 1216, s: S13 }], 14: [{ f: 1279, s: S14 }],
  15: [{ f: 1375, s: S15 }], 16: [{ f: 1466, s: S16 }], 17: [{ f: 1487, s: S17 }], 18: [{ f: 1530, s: S18 }, { f: EV.TIP11 - 2, cut: true, s: S18 }], 19: [{ f: 1593, s: S19 }],
};

// impact kicks: the image offset flips sign every frame (~3 px at 720p per unit), decays to 0 in 7 f, roll +-0.23 deg
// per unit; they start on the first frame at/after the event. No hand-held float.
export const KICKS: [number, number][] = [[EV.GAVEL1 / FPS, 0.8], [EV.DRAIN / FPS, 0.4], [EV.POUR / FPS, 0.3], [EV.THERMO / FPS, 0.7], [EV.BOIL / FPS, 0.3],
  [EV.INSIDE4 / FPS, 0.2], [EV.HAT5 / FPS, 0.5], [EV.GASP6 / FPS, 0.3], [EV.LEAP8 / FPS, 0.3], [EV.STAMP8 / FPS, 0.9], [EV.CRASH8 / FPS, 1.0],
  [EV.GULP9 / FPS, 0.4], [EV.WINK11 / FPS, 0.3]];
/** frame at which the current key's move has finished (for picking billboard views per key, not per frame) */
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
export const keyEnd = (id: number, f: number) => {
  let e = 0;
  for (const k of CAMS[id]) if (f >= k.f) e = k.f + (k.cut ? 0 : k.dur ?? 24);
  return Math.max(f, e);
};

// ---------------- foreground layer (composition.md 3.3, depth.md 3.5.4) ----------------
/** Near framing props, cut by a frame edge and blurred by the shot's DOF. space "cam": pos is in camera space (x right,
 *  y up, z forward, metres); "world": a world position. Drawn by sets.ts fgUpdate from these kit names. Kits: reed, post. */
export type Fg = { a: number; b: number; kit: string; pos: V3; s?: number; yaw?: number; space?: "world" | "cam"; tilt?: number };
export const FOREGROUND: Fg[] = [
  { a: 131, b: 203, kit: "post", pos: [-1.5, -0.9, 3.0], space: "cam", yaw: 0.2, s: 1.0 },
  { a: 1530, b: 1593, kit: "post", pos: [1.55, -1.0, 3.2], space: "cam", yaw: -0.2, s: 1.0 },
];

// ---------------- lens: depth of field ----------------
/** Lens blur per beat (thin lens). cInf = blur-disc radius in px at 1080x1920 for things at infinity; 0 = all sharp.
 *  CU 12-16, MS 10-12, wides / aerials 0. Entries switch on cuts (no dur) or ramp with the camera move they share
 *  f / dur with. focus = world point (else the camera look point). */
export type Dof = { f: number; dur?: number; cInf: number; focus?: (f: number) => V3 };
export const DOF: Dof[] = [
  { f: 0, cInf: 0 },
  { f: 108, cInf: 7, focus: () => [0.5, 1.9, -7] },
  { f: 131, cInf: 3, focus: () => [0, 2.5, 8] },
  { f: 203, cInf: 4, focus: () => [-8.8, 4.8, -1.5] },
  { f: 225, dur: 24, cInf: 2, focus: () => [-4.5, 0.2, 0] },
  { f: 232, cInf: 0, focus: () => [17.4, -1.8, -2.2] },
  { f: 280, cInf: 0 },
  { f: 316, cInf: 5, focus: () => [0, 5, -4] },
  { f: 368, cInf: 0 },
  { f: 501, cInf: 7, focus: () => [-10, 2.6, -6.5] },
  { f: 600, cInf: 8, focus: () => [-9.2, 2.3, -6.0] },
  { f: 646, cInf: 8, focus: () => [0.2, 2.5, -8.8] },
  { f: 775, cInf: 7, focus: () => [0, 3.0, -18] },
  { f: 840, cInf: 6, focus: () => [0, 1.4, -12] },
  { f: 915, cInf: 6, focus: () => [0, 1.9, -7] },
  { f: 994, cInf: 6, focus: () => [0, 1.2, -7.4] },
  { f: 1043, cInf: 5, focus: () => [0, 1.0, -4] },
  { f: 1078, cInf: 8, focus: () => [-9.8, 2.6, -9] },
  { f: 1111, cInf: 7, focus: () => [0, 1.7, -4.8] },
  { f: 1179, cInf: 10, focus: () => [0, 1.9, -3.6] },
  { f: 1216, cInf: 0 },
  { f: 1279, cInf: 7, focus: () => [0, 1.5, -3] },
  { f: 1375, cInf: 3, focus: () => [0, 2.2, -16] },
  { f: 1466, cInf: 3, focus: () => [-0.5, 5, -7] },
  { f: 1487, cInf: 0 },
  { f: 1530, cInf: 2, focus: () => [8, 4.6, -12] },
  { f: 1566, cInf: 4, focus: () => [8.0, 3.8, -11.2] },
  { f: 1593, cInf: 13, focus: () => [7.2, 0.7, 4] },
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
