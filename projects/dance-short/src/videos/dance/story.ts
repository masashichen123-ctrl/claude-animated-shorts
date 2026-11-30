// Timeline of "The Dancing Plague" (Strasbourg, 1518): 11 shots = 11 camera SEGMENTS locked to the voice (voice/words.json,
// SHOTS.md); a cut inside a shot is a `cut` key in CAMS. Also the event frames the sound is timed to, the set anchors shared by
// sets / cast / cameras, the camera grammar of the template (continuous slow push-ins; symmetric smootherstep glides; big
// reframes are cuts; impacts are 7-frame flip kicks) and the per-segment depth of field.
//
// CONTRACTS (other owners import these; change them only together with the readers):
//   SetName, Light, ShotDef, SHOTS, XFADE, FLASH_AT, layersAt, setOf    -> Dance.tsx, world.ts, cast.ts, sets.ts
//   SPOT, EV                                                           -> sets + cast
//   camAt, keyEnd, kickAt, dofAt, focusAt, FOREGROUND                  -> world.ts, Dance.tsx, sets.ts
//   SPOT, EV                                                           -> sets + cast
//   camAt, keyEnd, kickAt, dofAt, focusAt, FOREGROUND                  -> world.ts, Stink.tsx, sets.ts
export const FPS = 30;
export const TOTAL = 1740;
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
 *  square: the Strasbourg market square (houses, cathedral, guildhall, podium, the stage that is built and torn down);
 *  street: a narrow street at dawn; chamber: the council chamber; country: the road and the hilltop chapel; library */
export type SetName = "square" | "street" | "chamber" | "country" | "library";
export type Light = "day" | "overcast" | "interior" | "warm" | "golden";
export type ShotDef = { id: number; a: number; b: number; set: SetName; light: Light; shot: number };
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 165, set: "square", light: "day", shot: 1 },
  { id: 2, a: 165, b: 370, set: "street", light: "day", shot: 2 },
  { id: 3, a: 370, b: 518, set: "square", light: "day", shot: 3 },
  { id: 4, a: 518, b: 662, set: "chamber", light: "interior", shot: 4 },
  { id: 5, a: 662, b: 808, set: "chamber", light: "interior", shot: 5 },
  { id: 6, a: 808, b: 940, set: "square", light: "golden", shot: 6 },
  { id: 7, a: 940, b: 1100, set: "square", light: "warm", shot: 7 },
  { id: 8, a: 1100, b: 1290, set: "square", light: "golden", shot: 8 },
  { id: 9, a: 1290, b: 1385, set: "country", light: "golden", shot: 9 },
  { id: 10, a: 1385, b: 1540, set: "library", light: "interior", shot: 10 },
  { id: 11, a: 1540, b: 1740, set: "square", light: "golden", shot: 11 },
];
/** 5-frame anchored dissolves at 1385 and 1540; a white flash after the hook at 165 */
export const XFADE: Record<number, number> = { 10: 5, 11: 5 };
export const FLASH_AT = 165;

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
  DANCE1: 70, WIPE1: 119, PURSE1: 134, BAND1: 149, FLASH: 165,
  CAL2: 198, SPIRE2: 217, DOOR2: 247, EYES2: 254, STEP2: 296, KICK2: 336, SWIRL2: 350,
  SWEAT3: 389, BAKER3: 416, COBBLER3: 425, CHILD3: 433, MERCH3: 443, CRANE3: 472, HUND3: 479, HUND3B: 494,
  LEAN4: 538, CONF4: 557, CHART4: 596, BLINK4: 640, JIG4: 648,
  BEAM5: 690, UNROLL5: 703, CUT5: 737, PICT5: 755, GULP5: 775,
  DOORS6: 809, LIGHT6: 826, CUT6: 848, BUNT6: 857, MUS6: 883, PRO6: 914, PIRO6: 928,
  FAST7: 958, CHAOS7: 967, CUT7: 999, FLOP7: 1015, FLOP7B: 1034, FLOP7C: 1062, FLOP7D: 1075,
  WIPE8: 1103, SHAKE8: 1138, SLAP8: 1182, DRUMX8: 1197, TEAR8: 1216, CRASH8: 1235, CRIER8: 1249, SIGN8: 1278,
  WAGON9: 1310, SENT9: 1336, PRAY9: 1349, STILL9: 1363,
  HIST10: 1390, CROWD10: 1415, BOWL10: 1484, SICK10: 1504, STRESS10: 1520, NOD10: 1533,
  LONE11: 1574, SWAY11: 1590, CUTSTAGE11: 1635, HAND11: 1651, SHRUG11: 1676, WINK11: 1700,
};

// ---------------- set anchors (each set's local frame = world frame) ----------------
// square: ground y = 0; back row of houses on z = -30 (facing +z), side rows on x = +-30; the guildhall facade at z = -30 x -18..-4;
//   the cathedral tower at x 15, z -34; the podium (council platform) at x 14, z -8; the stage at x 0, z -14 (front edge z -11)
// street: x -4.5..4.5, houses both sides, z -44..18; Frau Troffea's door on the left side
// chamber: room x -7..7, z -14..8; the long table along z at x -1.1..1.1
export const SPOT = {
  PODIUM: [14, 1.5, -8] as V3, STAGE: [0, 0, -14] as V3, STAGE_W: 10, STAGE_D: 6, STAGE_H: 1.5,
  GUILD: [-11, 0, -30] as V3, TOWER: [15, 0, -34] as V3, DOOR: [-4.45, 0, -6] as V3,
  MINI: [-6, 0, 9] as V3,
  TABLE_Z: [-8.2, 3.2] as number[], SEATL: -1.95, SEATR: 1.95,
  LIB: [0, 0, -6] as V3,
  ROAD: [[16, 0, 34], [6, 0, 14], [-6, 0, -4], [0, 0, -22], [7, 0, -40], [7, 0, -52]] as V3[],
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
const S1 = (f: number): Shot => {
  const a = C([-5, 3.0, 31], [8, 14.3, -24], 50, 0.012), b = C([10.4, 2.5, -1.4], [13.1, 2.9, -8], 38, -0.01), c = C([11.5, 3.0, 3.0], [14.6, 3.4, -8], 40, 0.01);
  if (f >= EV.BAND1 - 6) return P(between(b, c, gl(f, EV.BAND1 - 6, 24)) as Cam, f, 0, 0.0004, 0.004, 10, EV.BAND1 - 3);
  const x = between(a, b, gl(f, 84, 46)) as Cam;
  return f < 84 ? P(a, f, 0, 0.0018) : P(x, f, 84, 0.0012);
};
const S2 = (f: number): Shot => {
  if (f >= EV.KICK2 - 4) return P(between(C([1.0, 1.5, 3.6], [-1.6, 1.4, -6.0], 40, 0.012), C([1.6, 1.8, 6.8], [-1.4, 1.5, -5.6], 44, -0.012), gl(f, EV.KICK2 + 4, 36)) as Cam, f, EV.KICK2 - 4, 0.0012, 0.005, 12, EV.KICK2 - 3);
  if (f >= EV.STEP2 - 6) return P(between(C([1.2, 1.5, -1.0], [-3.4, 1.45, -6.2], 38, 0.015), C([1.4, 1.55, 0.4], [-2.0, 1.4, -6.0], 40, -0.01), gl(f, EV.STEP2, 40)) as Cam, f, EV.STEP2 - 6, 0.0016, 0.005, 12, EV.STEP2 - 3);
  if (f >= EV.DOOR2 - 3) return P(C([1.6, 1.55, -2.4], [-3.6, 1.5, -6.2], 36, 0.012), f, EV.DOOR2 - 3, 0.0022, 0.004, 12, EV.EYES2 - 3);
  if (f >= EV.SPIRE2 - 2) return P(between(C([0.6, 1.2, 12], [0.8, 12, -40], 54, 0.01), C([0.6, 2.0, 10], [0.8, 26, -40], 50, -0.01), gl(f, 219, 26)) as Cam, f, EV.SPIRE2 - 2, 0.001);
  if (f >= EV.CAL2 - 3) return P(C([0, 2.9, 7.6], [0, 2.9, 0], 40, 0.0), f, EV.CAL2 - 3, 0.003);
  return P(between(C([2.0, 2.4, 16], [-1.5, 3.2, -8], 44, 0.015), C([1.0, 2.1, 10.5], [-2.0, 3.0, -8], 42, -0.01), gl(f, 165, 36)) as Cam, f, 165, 0.0014);
};
const S3 = (f: number): Shot => {
  if (f >= EV.CRANE3 - 3) return P(between(C([0.6, 2.2, 8.5], [0, 2.1, -1], 44, 0.012), C([1, 13, 25], [0, 0.5, -4], 50, -0.01), gl(f, EV.CRANE3 - 2, 34)) as Cam, f, EV.CRANE3 - 2, 0.0008);
  if (f >= EV.MERCH3 - 2) return P(C([0.2, 1.6, 8.2], [0, 1.6, 0.4], 42, 0.015), f, EV.MERCH3 - 2, 0.0024, 0.004, 10, EV.MERCH3 - 2);
  if (f >= EV.CHILD3 - 2) return P(C([0.4, 0.9, 5.4], [-0.2, 1.2, 0.2], 40, -0.015), f, EV.CHILD3 - 2, 0.0024, 0.004, 10, EV.CHILD3 - 2);
  if (f >= EV.COBBLER3 - 2) return P(C([1.1, 1.5, 7.4], [1.1, 1.5, 0.3], 44, 0.012), f, EV.COBBLER3 - 2, 0.0024, 0.004, 10, EV.COBBLER3 - 2);
  if (f >= EV.BAKER3 - 3) return P(C([-0.9, 1.5, 7.6], [-1.1, 1.5, 0.4], 44, -0.012), f, EV.BAKER3 - 3, 0.0024, 0.004, 10, EV.BAKER3 - 3);
  return P(between(C([-3.4, 1.4, 7.4], [0, 1.6, 0], 40, 0.015), C([-1.8, 1.5, 6.4], [0.2, 1.7, 0], 38, -0.012), gl(f, 372, 30)) as Cam, f, 370, 0.0014, 0.005, 12, EV.SWEAT3 - 3);
};
const S4 = (f: number): Shot => {
  if (f >= EV.JIG4 - 4) return P(C([0.4, 2.5, 6.6], [0.2, 1.4, -4.6], 50, 0.01), f, EV.JIG4 - 4, 0.0022, 0.005, 12, EV.JIG4 - 3);
  if (f >= EV.CHART4 - 8) return P(between(C([-0.5, 1.9, 1.9], [1.9, 1.5, -3.2], 42, -0.012), C([-0.2, 1.9, 1.4], [1.8, 1.6, -3.4], 40, 0.012), gl(f, 610, 24)) as Cam, f, EV.CHART4 - 8, 0.0014);
  if (f >= EV.CONF4 - 8) return P(C([-0.5, 1.9, 1.9], [1.9, 1.5, -3.2], 42, 0.012), f, EV.CONF4 - 8, 0.0016, 0.005, 12, EV.CONF4 - 3);
  if (f >= EV.LEAN4 - 6) return P(C([0.1, 1.9, -2.6], [0, 1.65, -9.2], 38, 0.012), f, EV.LEAN4 - 6, 0.0018, 0.005, 12, EV.LEAN4 - 3);
  return P(between(C([0.3, 2.6, 7.2], [0, 1.5, -5.0], 50, 0.01), C([0.2, 2.3, 5.4], [0, 1.6, -5.5], 46, -0.01), gl(f, 526, 10)) as Cam, f, 518, 0.0014);
};
const S5 = (f: number): Shot => {
  if (f >= EV.PICT5 + 3) return P(C([1.5, 1.9, -11.2], [-1.95, 1.45, -3.6], 44, 0.012), f, EV.PICT5 + 3, 0.0012, 0.005, 12, EV.PICT5 + 4);
  if (f >= EV.CUT5 - 2) return P(C([0.1, 1.95, 0.2], [0, 1.45, -7.0], 46, 0.012), f, EV.CUT5 - 2, 0.0022, 0.006, 12, EV.CUT5);
  return P(between(C([0.4, 2.3, 4.6], [0, 1.8, -6.5], 46, 0.012), C([0.1, 1.9, -2.4], [0, 1.7, -8.6], 38, -0.01), gl(f, 668, 34)) as Cam, f, 662, 0.0012, 0.006, 12, EV.UNROLL5 - 3);
};
const S6 = (f: number): Shot => {
  if (f >= EV.PRO6 - 3) return P(between(C([-1.0, 3.2, 3.5], [0.5, 3.0, -14], 46, 0.012), C([2.4, 2.6, 1.0], [0.4, 3.0, -14], 36, -0.012), gl(f, EV.PIRO6 - 8, 24)) as Cam, f, EV.PRO6 - 3, 0.0012, 0.005, 12, EV.PIRO6 - 3);
  if (f >= EV.MUS6 - 4) return P(C([-3.4, 1.7, -3.6], [2.2, 2.1, -13], 44, 0.012), f, EV.MUS6 - 4, 0.0018, 0.004, 12, EV.MUS6 - 3);
  if (f >= EV.CUT6 - 2) return P(between(C([-6.5, 2.6, -4.5], [0.2, 2.4, -14], 46, 0.015), C([-5.2, 2.2, -6.0], [0.2, 2.4, -14], 42, -0.01), gl(f, EV.BUNT6 - 8, 30)) as Cam, f, EV.CUT6 - 2, 0.0012, 0.004, 12, EV.BUNT6 - 3);
  return P(between(C([-6.0, 2.2, -14.5], [-11, 3.6, -30], 52, 0.012), C([-9.5, 2.4, -17], [-11, 3.6, -30], 42, -0.01), gl(f, 811, 30)) as Cam, f, 808, 0.0012, 0.006, 12, EV.DOORS6 - 3);
};
const S7 = (f: number): Shot => {
  if (f >= EV.CUT7 - 2) return P(between(C([-1.6, 1.4, 3.8], [0.2, 1.1, -1.0], 44, 0.015), C([1.6, 1.3, 4.6], [-0.2, 1.1, -0.6], 40, -0.015), gl(f, 1030, 44)) as Cam, f, EV.CUT7 - 2, 0.0012, 0.004, 12, EV.FLOP7 - 3);
  return P(between(C([-1.0, 2.7, 9.0], [1.0, 2.0, -9.5], 50, 0.012), C([0.6, 2.2, 5.6], [0.4, 1.8, -8.5], 44, -0.02), gl(f, 962, 30)) as Cam, f, 940, 0.0016, 0.006, 12, EV.FAST7 - 3);
};
const S8 = (f: number): Shot => {
  if (f >= EV.CRIER8 - 3) return P(C([-3.4, 2.3, 4.4], [0.8, 1.9, -1.0], 44, 0.012), f, EV.CRIER8 - 3, 0.0018, 0.005, 12, EV.CRIER8 - 3);
  if (f >= EV.TEAR8 - 4) return P(between(C([-5.2, 2.0, -2.8], [0.5, 2.4, -14], 46, 0.015), C([-3.4, 2.2, -4.5], [0.4, 2.6, -14], 42, -0.01), gl(f, EV.CRASH8 - 12, 30)) as Cam, f, EV.TEAR8 - 4, 0.0012, 0.006, 12, EV.CRASH8 - 3);
  if (f >= EV.SLAP8 - 3) return P(C([3.2, 1.6, 4.4], [-0.4, 1.4, -1.0], 38, -0.015), f, EV.SLAP8 - 3, 0.0024, 0.006, 12, EV.DRUMX8 - 3);
  return P(between(C([2.6, 3.0, 9.0], [10.5, 2.5, -9.5], 46, 0.012), C([7.4, 2.5, 3.6], [11.5, 2.5, -8.0], 38, -0.01), gl(f, 1120, 40)) as Cam, f, 1100, 0.0012, 0.005, 12, EV.WIPE8 - 3);
};
const roadPos = (s: number): V3 => {
  const R = SPOT.ROAD, n = R.length - 1, u = Math.max(0, Math.min(0.9999, s)) * n, i = Math.floor(u), k = u - i;
  return lerp3(R[i], R[i + 1], k);
};
export const wagonS = (f: number) => Math.max(0, Math.min(0.78, 0.1 + (f - 1290) * 0.0058));
const S9 = (f: number): Shot => {
  const w = roadPos(wagonS(f));
  if (f >= EV.PRAY9 - 3) return P(C([-5.5, 14.3, -48.0], [7.2, 13.8, -55.5], 44, -0.012), f, EV.PRAY9 - 3, 0.002, 0.004, 12, EV.PRAY9 - 3);
  if (f >= EV.SENT9 - 4) return P(between(C([-9, 6.5, 6.5], [-2, 5.0, -14], 46, 0.012), C([-5, 8.0, -20], [4, 11.5, -50], 46, -0.012), gl(f, EV.SENT9, 40)) as Cam, f, EV.SENT9 - 4, 0.0006);
  return P(between(C([w[0] + 7.5, w[1] + 2.0, w[2] + 9.0], [w[0] - 2, w[1] + 1.8, w[2] - 4], 44, 0.015), C([w[0] + 6.5, w[1] + 2.4, w[2] + 8.0], [w[0] - 1, w[1] + 1.8, w[2] - 4], 40, -0.01), gl(f, 1320, 26)) as Cam, f, 1290, 0.0008, 0.005, 12, EV.WAGON9 - 3);
};
const S10 = (f: number): Shot => {
  if (f >= EV.STRESS10 - 4) return P(C([0.6, 2.0, 0.8], [0.5, 1.8, -6], 36, 0.012), f, EV.STRESS10 - 4, 0.002, 0.004, 12, EV.STRESS10 - 3);
  return P(between(C([-0.8, 2.2, 3.4], [0.8, 1.8, -6], 44, 0.012), C([0.4, 2.0, 2.2], [0.9, 1.8, -6], 38, -0.01), gl(f, 1420, 40)) as Cam, f, 1385, 0.0014, 0.004, 12, EV.CROWD10 - 3);
};
const S11 = (f: number): Shot => {
  if (f >= EV.SHRUG11 - 4) return P(C([-5.9, 1.6, 12.8], [-6.2, 1.55, 8.4], 34, 0.01), f, EV.SHRUG11 - 4, 0.0022, 0.004, 12, EV.WINK11 - 3);
  if (f >= EV.CUTSTAGE11 - 2) return P(between(C([-4.6, 2.3, 15.5], [-6.0, 1.9, 8.4], 40, 0.012), C([-5.6, 1.8, 13.2], [-6.2, 1.8, 8.4], 34, -0.01), gl(f, EV.CUTSTAGE11 + 10, 40)) as Cam, f, EV.CUTSTAGE11 - 2, 0.0012);
  return P(between(C([2.0, 2.5, 34], [11, 17, -34], 48, 0.012), C([6, 2.0, 18], [-4, 4.0, -6], 42, -0.01), gl(f, 1570, 55)) as Cam, f, 1540, 0.0006);
};

const CAMS: Record<number, Key[]> = {
  1: [{ f: 0, s: S1 }], 2: [{ f: 165, s: S2 }, { f: EV.CAL2 - 3, cut: true, s: S2 }, { f: EV.SPIRE2 - 2, cut: true, s: S2 }, { f: EV.DOOR2 - 3, cut: true, s: S2 }, { f: EV.STEP2 - 6, cut: true, s: S2 }, { f: EV.KICK2 - 4, cut: true, s: S2 }],
  3: [{ f: 370, s: S3 }, { f: EV.BAKER3 - 3, cut: true, s: S3 }, { f: EV.COBBLER3 - 2, cut: true, s: S3 }, { f: EV.CHILD3 - 2, cut: true, s: S3 }, { f: EV.MERCH3 - 2, cut: true, s: S3 }, { f: EV.CRANE3 - 3, cut: true, s: S3 }],
  4: [{ f: 518, s: S4 }, { f: EV.LEAN4 - 6, cut: true, s: S4 }, { f: EV.CONF4 - 8, cut: true, s: S4 }, { f: EV.CHART4 - 8, cut: true, s: S4 }, { f: EV.JIG4 - 4, cut: true, s: S4 }],
  5: [{ f: 662, s: S5 }, { f: EV.CUT5 - 2, cut: true, s: S5 }, { f: EV.PICT5 + 3, cut: true, s: S5 }],
  6: [{ f: 808, s: S6 }, { f: EV.CUT6 - 2, cut: true, s: S6 }, { f: EV.MUS6 - 4, cut: true, s: S6 }, { f: EV.PRO6 - 3, cut: true, s: S6 }],
  7: [{ f: 940, s: S7 }, { f: EV.CUT7 - 2, cut: true, s: S7 }],
  8: [{ f: 1100, s: S8 }, { f: EV.SLAP8 - 3, cut: true, s: S8 }, { f: EV.TEAR8 - 4, cut: true, s: S8 }, { f: EV.CRIER8 - 3, cut: true, s: S8 }],
  9: [{ f: 1290, s: S9 }, { f: EV.SENT9 - 4, cut: true, s: S9 }, { f: EV.PRAY9 - 3, cut: true, s: S9 }],
  10: [{ f: 1385, s: S10 }, { f: EV.STRESS10 - 4, cut: true, s: S10 }],
  11: [{ f: 1540, s: S11 }, { f: EV.CUTSTAGE11 - 2, cut: true, s: S11 }, { f: EV.SHRUG11 - 4, cut: true, s: S11 }],
};

export const KICKS: [number, number][] = [[EV.BAND1 / FPS, 0.5], [EV.STEP2 / FPS, 0.3], [EV.CHILD3 / FPS, 0.3], [EV.JIG4 / FPS, 0.3], [EV.DOORS6 / FPS, 1.0],
  [EV.BUNT6 / FPS, 0.5], [EV.CHAOS7 / FPS, 0.5], [EV.DRUMX8 / FPS, 0.9], [EV.CRASH8 / FPS, 1.0], [EV.SIGN8 / FPS, 0.5], [EV.WINK11 / FPS, 0.3]];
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


// ---------------- foreground layer ----------------
/** Near framing props, cut by a frame edge and blurred by the shot's DOF. Kits: bunt (a bunting garland) */
export type Fg = { a: number; b: number; kit: string; pos: V3; s?: number; yaw?: number; space?: "world" | "cam"; tilt?: number };
export const FOREGROUND: Fg[] = [];

// ---------------- lens: depth of field ----------------
export type Dof = { f: number; dur?: number; cInf: number; focus?: (f: number) => V3 };
export const DOF: Dof[] = [
  { f: 0, cInf: 3, focus: () => [0, 2, -4] },
  { f: 100, cInf: 5, focus: () => [14, 3.0, -8] },
  { f: 165, cInf: 4, focus: () => [-2, 3, -8] },
  { f: 195, cInf: 4, focus: () => [0, 2.9, 0] },
  { f: 217, cInf: 0 },
  { f: 244, cInf: 8, focus: () => [-3.4, 1.5, -6.4] },
  { f: 290, cInf: 6, focus: () => [-2.5, 1.5, -5] },
  { f: 370, cInf: 6, focus: () => [0, 1.6, 0] },
  { f: 412, cInf: 8, focus: () => [-1.5, 1.5, 0.2] },
  { f: 468, cInf: 3, focus: () => [0, 1.5, -2] },
  { f: 472, cInf: 0 },
  { f: 518, cInf: 6, focus: () => [0, 1.7, -5] },
  { f: 549, cInf: 8, focus: () => [0.8, 1.7, -3.8] },
  { f: 588, cInf: 8, focus: () => [-0.2, 1.7, -3.5] },
  { f: 644, cInf: 6, focus: () => [0, 1.5, -3.5] },
  { f: 662, cInf: 6, focus: () => [0, 1.8, -6.5] },
  { f: 735, cInf: 7, focus: () => [0, 1.55, -6.0] },
  { f: 808, cInf: 3, focus: () => [-11, 3.6, -29] },
  { f: 846, cInf: 6, focus: () => [0.2, 2.4, -14] },
  { f: 879, cInf: 6, focus: () => [2.2, 2.1, -13] },
  { f: 911, cInf: 6, focus: () => [0.4, 3.0, -14] },
  { f: 940, cInf: 3, focus: () => [0.4, 1.8, -8.5] },
  { f: 997, cInf: 9, focus: () => [0.2, 1.1, -1.0] },
  { f: 1100, cInf: 3, focus: () => [11, 2.5, -8] },
  { f: 1179, cInf: 8, focus: () => [-0.4, 1.4, -1.0] },
  { f: 1212, cInf: 3, focus: () => [0.4, 2.6, -14] },
  { f: 1246, cInf: 6, focus: () => [0.8, 1.9, -1.0] },
  { f: 1290, cInf: 3, focus: () => [0, 2, -3] },
  { f: 1346, cInf: 0 },
  { f: 1385, cInf: 7, focus: () => [0.8, 1.8, -6] },
  { f: 1516, cInf: 7, focus: () => [0.5, 1.8, -6] },
  { f: 1540, cInf: 2, focus: () => [-4, 4.0, -6] },
  { f: 1633, cInf: 9, focus: () => [-6.0, 1.8, 8.4] },
  { f: 1672, cInf: 9, focus: () => [-6.2, 1.55, 8.4] },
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
