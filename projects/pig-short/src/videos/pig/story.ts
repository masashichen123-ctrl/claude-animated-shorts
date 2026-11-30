// Timeline of "The Pig War" (San Juan Island, 1859): 10 story shots = 40 camera SEGMENTS (a cut inside a story shot is a new segment),
// locked to the voice (voice/words.json, SHOTS.md). Also the event frames the sound is timed to, the set anchors shared by sets / cast
// / cameras, the terrain height functions, the prop timelines (ships, rowboat, cannons, fuse, stamp, flags), the camera grammar of the
// template (continuous slow push-ins; symmetric smootherstep glides; every reframe is a cut; impacts are 7-frame flip kicks) and the
// per-segment depth of field.
//
// CONTRACTS (other owners import these; change them only together with the readers):
//   SetName, Light, ShotDef, SHOTS, XFADE, FLASH_AT, layersAt, setOf       -> Pig.tsx, world.ts, stage.ts, sets
//   SPOT, EV, terrain fns, prop timelines                                   -> sets + stage
//   camAt, keyEnd, kickAt, dofAt, focusAt, FOREGROUND                       -> world.ts, Pig.tsx, sets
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
/** one THREE.Group per set (sets.ts buildSets); only the active segment's set is visible.
 *  bay: the San Juan bay (beach, the American headland camp, warships, the sea, the snowy mountains); map: the relief map on a table;
 *  farm: Cutlar's potato garden + the Hudson's Bay trading post; valley: the standoff trenches / funeral / surveyor's table;
 *  island: the hilltop with two flagpoles, the seasons vignette, the two camps with the garden between them, the monument;
 *  study: the Kaiser's study */
export type SetName = "bay" | "map" | "farm" | "valley" | "island" | "study";
export type Light = "day" | "interior" | "golden";
export type ShotDef = { id: number; a: number; b: number; set: SetName; light: Light; shot: number; sun?: { az: number; el: number } };
const D = { az: 126, el: 46 }, Dm = { az: 112, el: 34 }, G = { az: 140, el: 15 }, I = { az: 118, el: 40 };
/** each segment is one camera setup: id, frames [a, b), set, light, the story shot (1..10) it belongs to */
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 147, set: "bay", light: "day", shot: 1, sun: D },
  { id: 2, a: 147, b: 194, set: "bay", light: "day", shot: 2, sun: { az: 130, el: 42 } },
  { id: 3, a: 194, b: 242, set: "map", light: "day", shot: 2, sun: { az: 120, el: 48 } },
  { id: 4, a: 242, b: 276, set: "island", light: "day", shot: 2, sun: { az: 110, el: 40 } },
  { id: 5, a: 276, b: 310, set: "island", light: "day", shot: 2, sun: { az: 120, el: 40 } },
  { id: 6, a: 310, b: 356, set: "farm", light: "day", shot: 3, sun: Dm },
  { id: 7, a: 356, b: 382, set: "farm", light: "day", shot: 3, sun: Dm },
  { id: 8, a: 382, b: 451, set: "farm", light: "day", shot: 3, sun: Dm },
  { id: 9, a: 451, b: 475, set: "farm", light: "day", shot: 3, sun: Dm },
  { id: 10, a: 475, b: 494, set: "farm", light: "day", shot: 4, sun: { az: 118, el: 36 } },
  { id: 11, a: 494, b: 515, set: "farm", light: "day", shot: 4, sun: { az: 118, el: 36 } },
  { id: 12, a: 515, b: 547, set: "farm", light: "day", shot: 4, sun: { az: 122, el: 36 } },
  { id: 13, a: 547, b: 566, set: "farm", light: "day", shot: 4, sun: { az: 122, el: 36 } },
  { id: 14, a: 566, b: 590, set: "farm", light: "day", shot: 4, sun: { az: 122, el: 36 } },
  { id: 15, a: 590, b: 640, set: "bay", light: "day", shot: 5, sun: D },
  { id: 16, a: 640, b: 683, set: "bay", light: "day", shot: 5, sun: D },
  { id: 17, a: 683, b: 724, set: "bay", light: "day", shot: 5, sun: { az: 130, el: 44 } },
  { id: 18, a: 724, b: 770, set: "bay", light: "day", shot: 5, sun: { az: 120, el: 44 } },
  { id: 19, a: 770, b: 825, set: "valley", light: "golden", shot: 6, sun: G },
  { id: 20, a: 825, b: 866, set: "valley", light: "golden", shot: 6, sun: G },
  { id: 21, a: 866, b: 896, set: "valley", light: "golden", shot: 7, sun: G },
  { id: 22, a: 896, b: 952, set: "valley", light: "golden", shot: 7, sun: G },
  { id: 23, a: 952, b: 1030, set: "valley", light: "golden", shot: 7, sun: { az: 130, el: 14 } },
  { id: 24, a: 1030, b: 1042, set: "island", light: "day", shot: 8, sun: D },
  { id: 25, a: 1042, b: 1054, set: "island", light: "day", shot: 8, sun: D },
  { id: 26, a: 1054, b: 1066, set: "island", light: "day", shot: 8, sun: D },
  { id: 27, a: 1066, b: 1082, set: "island", light: "day", shot: 8, sun: D },
  { id: 28, a: 1082, b: 1118, set: "island", light: "day", shot: 8, sun: { az: 118, el: 30 } },
  { id: 29, a: 1118, b: 1157, set: "island", light: "day", shot: 8, sun: { az: 118, el: 30 } },
  { id: 30, a: 1157, b: 1210, set: "island", light: "day", shot: 8, sun: { az: 100, el: 24 } },
  { id: 31, a: 1210, b: 1262, set: "study", light: "interior", shot: 9, sun: I },
  { id: 32, a: 1262, b: 1303, set: "study", light: "interior", shot: 9, sun: I },
  { id: 33, a: 1303, b: 1365, set: "study", light: "interior", shot: 9, sun: I },
  { id: 34, a: 1365, b: 1410, set: "bay", light: "day", shot: 9, sun: { az: 125, el: 30 } },
  { id: 35, a: 1410, b: 1462, set: "bay", light: "golden", shot: 10, sun: G },
  { id: 36, a: 1462, b: 1499, set: "bay", light: "golden", shot: 10, sun: G },
  { id: 37, a: 1499, b: 1516, set: "bay", light: "golden", shot: 10, sun: G },
  { id: 38, a: 1516, b: 1546, set: "bay", light: "golden", shot: 10, sun: G },
  { id: 39, a: 1546, b: 1600, set: "island", light: "golden", shot: 10, sun: G },
  { id: 40, a: 1600, b: TOTAL, set: "island", light: "golden", shot: 10, sun: G },
];
/** 5-frame anchored dissolves into segments 6 (310), 15 (590), 24 (1030), 31 (1210); a white flash after the hook at 147 */
export const XFADE: Record<number, number> = { 6: 5, 15: 5, 24: 5, 31: 5 };
export const FLASH_AT = 147;
/** the 10 story shots (contact sheet / stills) */
export const SHOT_RANGES: [number, number][] = [[0, 147], [147, 310], [310, 475], [475, 590], [590, 770], [770, 866], [866, 1030], [1030, 1210], [1210, 1410], [1410, 1650]];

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
  FLAGS1: 74, SWING1: 110, SWING1E: 122, PIG1: 133, FLASH: 147,
  CU2: 154, LOOK2: 164, MAP2: 194, ISLE2: 211, HILL2: 242, FLAGS2: 247, PULL2: 276,
  GARDEN3: 310, PROUD3: 356, TURN3: 382, ROOT3: 396, AIM3: 451, BANG3: 460, TUMBLE3: 467,
  POST4: 475, RIBBON4: 494, HOLE4: 505, RED4: 515, WHISTLE4: 537, BLANK4: 547, STOMP4: 566,
  LAND5: 602, PICK5: 615, PLANT5: 640, SHIPS5: 683, WARS5: 705, DECK5: 724, STAMP5: 744,
  DIG6: 785, CANN6: 825, FUSE6: 836, OUT6: 851, BIRD6: 856,
  FUN7: 866, COFF7: 896, GHOST7: 923, TABLE7: 952, MARK7: 973, QUEST7: 1019,
  CAL8: 1042, LEAF8: 1065, SPLIT8: 1082, CARDS8: 1118, PAN8: 1157,
  STUDY9: 1224, MAP9: 1238, STAMP9: 1282, CALF9: 1303, BAY9: 1365, WAVE9: 1376,
  FLAGS10: 1424, SHIPS10: 1462, SOLD10: 1499, CLOUD10: 1516, MON10: 1546, MON10B: 1560, WINK10: 1610,
};

// ---------------- set anchors (each set's local frame = world frame) ----------------
// bay: the shore runs along x; the strait is toward -z (water edge z ~ -3), the beach z -3..22, the American headland hill at the left
//   (x -16..-2, top y ~ 3.6), firs behind the camera, snowy peaks far across the water.
// map: the relief map on a table: 20 x 20 m centred on the origin, the island at about (-2.2, 0, -2.7).
// farm: the potato garden at the origin (rows along z, the picket fence round it, the cabin at the back left); the trading post at x = 60.
// valley: the standoff valley: the American trench line at z = +9, the British line at z = -15, the clearing between them.
// island: the camps along z (the American camp at z +28, the British at z -28, the path along x = 0 with the garden between them), the
//   hilltop with two flagpoles at (70, -40), the season vignette at the American camp, the monument at (-34, 0).
// study: the room x -7..7, z -10..6; the desk at (0, 0, -3.2).
export const SPOT = {
  // bay
  CAMP: [-6.2, 0, -9] as V3, FLAG_US: [-1.9, 0, -7.2] as V3, CANNON_US: [-1.4, 0, -4.4] as V3, BEACH_Z: -3,
  LAND: [2.6, 0, -3.6] as V3, PLANT: [4.6, 0, 3.2] as V3,
  // map
  ISLE_MAP: [-2.2, 0.05, -2.7] as V3,
  // farm
  GARDEN: [0, 0, 0] as V3, CUTLAR: [-3.4, 0, -0.6] as V3, PIG_ROOT: [2.8, 0, -2.0] as V3, FENCE_Z: 4.6, CABIN: [-10, 0, -9] as V3,
  POST: [60, 0, -4] as V3, GRIFFIN: [60.5, 0, 5.2] as V3, POST_FENCE_Z: 12.5, HOLE_X: 64.2,
  // valley
  US_LINE_Z: 9, BR_LINE_Z: -15, COFFIN: [0, 0, -3] as V3, TABLE: [0, 0, -6] as V3,
  // island
  HILL: [70, 0, -40] as V3, US_CAMP: [0, 0, 28] as V3, BR_CAMP: [0, 0, -28] as V3, GARDEN8: [-9, 0, 0] as V3, MIDLINE_Z: 0, MONUMENT: [-34, 0, 0] as V3,
  SEASON_TENT: [3.5, 0, 18] as V3, SEASON_TREE: [-3.5, 0, 20.5] as V3,
  // study
  DESK: [0, 0, -3.2] as V3, KAISER: [0.2, 0, -4.4] as V3,
};

// ---------------- terrain ----------------
const sstep = (a: number, b: number, x: number) => smooth((x - a) / (b - a));
const vnoise = (x: number, z: number, s = 0) => { const h = (a: number, b: number) => { const v = Math.sin(a * 127.1 + b * 311.7 + s * 17.3) * 43758.5453; return v - Math.floor(v); }; const ix = Math.floor(x), iz = Math.floor(z), fx = x - ix, fz = z - iz, u = fx * fx * (3 - 2 * fx), w = fz * fz * (3 - 2 * fz); return (h(ix, iz) * (1 - u) + h(ix + 1, iz) * u) * (1 - w) + (h(ix, iz + 1) * (1 - u) + h(ix + 1, iz + 1) * u) * w; };
/** bay: sand beach, the strait floor sloping away, the American headland hill, a low wooded rise behind the camera */
export const bayShore = (x: number) => -3 + 1.4 * Math.sin(x * 0.18) + 0.8 * Math.sin(x * 0.07 + 1);
export const bayY = (x: number, z: number) => {
  const sz = bayShore(x);
  let y = z > sz ? 0.3 : 0.3 - 0.07 * (sz - z);
  y = Math.max(y, -3.5);
  const dx = (x + 6.2) / 7.8, dz = (z + 9) / 8.8, d = dx * dx + dz * dz;
  if (d < 1) y += 4.2 * sstep(0, 0.5, 1 - d) * (0.92 + 0.08 * vnoise(x * 0.4, z * 0.4));
  y += 0.5 * sstep(14, 40, z) * (1 + 0.5 * vnoise(x * 0.12, z * 0.12)) + 0.18 * (vnoise(x * 0.5, z * 0.5) - 0.5) * sstep(0, 6, z - sz);
  return y;
};
export const farmY = (x: number, z: number) => 0.25 * (vnoise(x * 0.12, z * 0.12) - 0.4) + 0.15 * sstep(14, 40, z) + 0.12 * (vnoise(x * 0.6, z * 0.6, 4) - 0.5) * 0;
/** the standoff valley: gentle rolling meadow rising to wooded ridges, with two trench lines cut in */
export const TRENCH_W = 1.25;
export const inTrench = (x: number, z: number, zc: number) => Math.abs(z - zc) < TRENCH_W && Math.abs(x) < 9.5;
export const valleyY = (x: number, z: number) => {
  let y = 0.3 + 0.22 * (vnoise(x * 0.09, z * 0.09, 2) - 0.5) + 0.2 * (vnoise(x * 0.5, z * 0.5, 5) - 0.5) * 0.5 + 2.4 * sstep(18, 46, Math.abs(x)) + 1.0 * sstep(26, 60, z);
  for (const zc of [SPOT.US_LINE_Z, SPOT.BR_LINE_Z]) {
    const dz = Math.abs(z - zc), ax = Math.abs(x), lim = 1 - sstep(8.8, 10.6, ax);
    // earth parapet either side of the ditch, the ditch floor 0.8 m down
    y += lim * (0.36 * Math.exp(-(((dz - 2.3) / 0.75) ** 2)) - 1.0 * (1 - sstep(TRENCH_W - 0.3, TRENCH_W + 0.25, dz)));
  }
  return y;
};
export const islandY = (x: number, z: number) => {
  const dx = x / 112, dz = z / 74, d = dx * dx + dz * dz;
  let y = d < 1 ? 0.9 * sstep(1.0, 0.7, d) + 0.25 * sstep(0.8, 0.0, d) : -2.0 * Math.min(1, (d - 1) * 3.5);
  y = Math.max(y, -3);
  if (y > 0) y += 0.18 * (vnoise(x * 0.18, z * 0.18, 8) - 0.5) + 0.06 * (vnoise(x * 0.9, z * 0.9, 9) - 0.5);
  const hx = (x - SPOT.HILL[0]) / 13, hz = (z - SPOT.HILL[2]) / 13, hd = hx * hx + hz * hz;
  if (hd < 1) y += 5.2 * sstep(0, 0.9, 1 - hd);
  return y;
};

// ---------------- prop / actor timelines ----------------
export const step = (f: number, f0: number, dur = 8) => glide((f - f0) / dur);

/** wind in the flags: calm breeze, a gust snapping both flags in the hook, a stiff breeze in the finale */
export const windAmp = (f: number) => 0.7 + 1.6 * smooth((f - 70) / 6) * (1 - smooth((f - 108) / 14));
/** the cannons swing round to face each other (hook): 0 before SWING1 .. 1 by SWING1E */
export const swingK = (f: number) => glide((f - EV.SWING1) / (EV.SWING1E - EV.SWING1));
/** warship poses: group centre (x, z), yaw (local +x = bow -> world (cos ry, -sin ry)), steaming speed for the wake */
export type ShipPose = { x: number; z: number; ry: number; vis: boolean; s: number };
export const shipPose = (k: number, f: number): ShipPose => {
  const hook = (_f: number): ShipPose => (k === 0 ? { x: 1.4, z: -17, ry: -2.55, vis: true, s: 0.76 } : { x: 0, z: 0, ry: 0, vis: false, s: 1 });
  if (f < 190) return hook(f);
  if (f >= 683 && f < 770) { // three warships steaming in an echelon across the bay, bow to screen right
    const s = f - 683, base: [number, number][] = [[1.0, -19], [-12, -32], [-25, -45]];
    return { x: base[k][0] + 0.17 * s, z: base[k][1], ry: -0.28, vis: true, s: 1 };
  }
  if (f >= 1365 && f < 1410) { // anchored, the Marines climbing aboard
    const base: [number, number, number][] = [[6, -22, -2.2], [-8, -34, -2.5], [-24, -26, -2.0]];
    return { x: base[k][0], z: base[k][1], ry: base[k][2] + 0.02 * Math.sin(f * 0.1 + k), vis: true, s: 1 };
  }
  if (f >= 1410 && f < 1546) { // the finale line of warships steaming across the golden bay
    const base: [number, number][] = [[-4, -22], [-26, -33], [-48, -44]], s = f - 1462;
    return { x: base[k][0] + 0.2 * s, z: base[k][1], ry: -0.3, vis: true, s: 1 };
  }
  return { x: 0, z: -80, ry: 0, vis: false, s: 1 };
};
/** the landing rowboat (segments 15-16): approaching from the strait, grounding at LAND at LAND5, the soldiers leap out after */
export const boatPose = (f: number): { x: number; z: number; ry: number; row: number } => {
  const L = SPOT.LAND, u = glide((f - 566) / (EV.LAND5 - 566));
  return { x: L[0] + 1.0 * (1 - u), z: lerp(L[2] - 15, L[2], u), ry: -Math.PI / 2 - 0.1 + 0.06 * Math.sin(f * 0.2), row: f * 0.32 };
};
/** the rowboats that carry the Marines away (segment 34) */
export const marineBoat = (k: number, f: number) => {
  const from: [number, number][] = [[3.0, -2.2], [7.5, -2.6], [-1.0, -2.0]], to: [number, number][] = [[6, -17], [-8, -29], [-24, -22]];
  const u = glide((f - (EV.BAY9 + 8 + k * 6)) / 40);
  return { x: lerp(from[k][0], to[k][0], u), z: lerp(from[k][1], to[k][1], u), ry: Math.atan2(-(to[k][1] - from[k][1]), to[k][0] - from[k][0]) * 1.0, u, row: f * 0.3 };
};
/** the fuse on the American cannon: burning 836 -> 851 (0 = out, 1 = full length), stamped out at OUT6 */
export const fuseK = (f: number) => (f < EV.FUSE6 - 4 ? 1 : f >= EV.OUT6 ? 0 : 1 - 0.75 * ((f - (EV.FUSE6 - 4)) / (EV.OUT6 - EV.FUSE6 + 4)));
/** the Kaiser's stamp: 0 raised .. 1 down on the map (STAMP9), then it lifts */
export const stampK = (f: number) => (f < EV.STAMP9 - 14 ? 0 : f < EV.STAMP9 ? glide((f - (EV.STAMP9 - 14)) / 14) : 1 - glide((f - EV.STAMP9 - 8) / 14));
export const SEASON = (id: number) => (id <= 24 ? 0 : id === 25 ? 1 : id === 26 ? 2 : id === 27 ? 3 : -1);

/** world point of a ship-local point (lx, ly, lz): the ship k at frame f */
export const DECK_Y2 = 2.8;
export const deckPt = (k: number, f: number, lx: number, ly: number, lz: number): V3 => {
  const p = shipPose(k, f), c = Math.cos(p.ry), s = Math.sin(p.ry);
  return [p.x + p.s * (lx * c + lz * s), p.s * ly, p.z + p.s * (-lx * s + lz * c)];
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
// 1 hook: the bay, the camp on the hill at the left, the warship at the right; a creeping push; the pig trots in at the end
cam(1, { A: C([0.4, 2.0, 12.5], [-1.0, 3.4, -10], 58, 0.012), B: C([0.2, 1.8, 11.2], [-0.6, 2.8, -9], 56, -0.01), g0: 78, gd: 66, rate: 0.0006 });
// 2 pig CU: the face fills the lower frame, the bay blurred behind
cam(2, { A: C([0.1, 1.15, 11.4], [0.0, 1.2, 8.6], 40, 0.0), rate: 0.0016 });
// 3 map zoom: from the coast overview down to the island, fir trees and the snowy mountain beyond
cam(3, { A: C([6, 17, 15], [3, 0, 3], 44, 0.012), B: C([-1.4, 3.4, 1.9], [-2.2, 0.8, -3.2], 42, -0.01), g0: 0, gd: 30, rate: 0.0016 });
// 4 the hilltop flags
cam(4, { A: C([69.4, 0, -26.5], [70.1, 0, -40], 58, 0.012), rate: 0.0016, fn: () => { const y = islandY(69.4, -33.5) + 1.8; return C([69.4, y, -33.5], [70.1, islandY(70, -40) + 6.2, -40], 56, 0.012); } });
// 5 two officers tug the map
cam(5, { A: C([70, 0, -32], [70, 0, -37.5], 42, -0.008), rate: 0.0022, fn: () => { const y = islandY(70, -36); return C([70, y + 1.7, -31.5], [70, y + 1.6, -37.2], 42, -0.008); } });
// 6 Cutlar in the potato patch
cam(6, { A: C([-6.6, 1.5, 3.4], [-2.2, 1.4, -1.2], 46, 0.012), rate: 0.0012 });
// 7 Cutlar proud CU
cam(7, { A: C([-3.0, 1.55, 4.2], [-3.4, 1.55, -0.6], 38, -0.01), rate: 0.002 });
// 8 the pig rooting: spuds fly
cam(8, { A: C([6.4, 1.3, 3.8], [2.2, 0.9, -1.4], 46, 0.012), B: C([5.4, 1.2, 3.2], [2.4, 0.9, -1.6], 44, -0.01), g0: 30, gd: 36, rate: 0.0016 });
// 9 aim, BANG, tumble
cam(9, { A: C([0.5, 1.5, 4.4], [0.1, 1.35, -1.0], 48, 0.012), rate: 0.0016, punch: [[EV.BANG3 - 1, 0.012, 10]] });
// 10 the trading post
cam(10, { A: C([58.0, 2.4, 19.5], [60.5, 2.6, -2], 50, 0.012), rate: 0.0018 });
// 11 Griffin with the ribbon
cam(11, { A: C([60.6, 1.7, 9.6], [60.5, 1.55, 3.4], 38, -0.01), rate: 0.0022 });
// 12 the pig hole + the steam
cam(12, { A: C([63.6, 1.2, 16.6], [63.0, 1.5, 9], 42, 0.012), B: C([63.0, 1.4, 15.6], [62.7, 1.7, 8], 40, -0.01), g0: 6, gd: 24, rate: 0.0018 });
// 13 the blankets and furs
cam(13, { A: C([66, 1.7, 9.4], [66.5, 1.1, 0.4], 42, 0.012), rate: 0.002 });
// 14 the stamp
cam(14, { A: C([60.6, 1.2, 8.2], [60.5, 1.2, 3.4], 38, -0.01), rate: 0.0026 });
// 15 the rowboat lands
cam(15, { A: C([-1.4, 1.5, 7.6], [3.4, 1.4, -4.4], 54, 0.012), rate: 0.0012 });
// 16 Pickett plants the flag
cam(16, { A: C([2.4, 1.5, 9.6], [4.4, 1.6, 3.0], 42, -0.01), rate: 0.0022 });
// 17 three warships in an echelon
cam(17, { A: C([1.0, 2.2, 12.5], [-5, 4.2, -30], 56, 0.012), B: C([2.4, 2.4, 11.5], [-3, 4.4, -30], 54, -0.01), g0: 0, gd: 41, rate: 0.0012 });
// 18 the deck of the nearest warship: from the bow end, looking back along the ranks to the stern cabin and the Union Jack
cam(18, { A: C([0, 0, 0], [0, 0, 1], 56, 0.012), rate: 0, fn: (f) => {
  const a = deckPt(0, f, 3.6, DECK_Y2 + 2.6, 0.35), b = deckPt(0, f, -5.2, DECK_Y2 + 1.5, 0);
  return C(a, b, 58, 0.012);
} });
// 19 the standoff: trenches going up, shovels flying
cam(19, { A: C([6.0, 2.6, 17.5], [0.4, 1.4, -2], 52, 0.014), B: C([4.8, 2.4, 16], [0.2, 1.4, -2], 50, -0.01), g0: 6, gd: 46, rate: 0.0012 });
// 20 the cannons face each other; the fuse; the stamp-out; the relief
cam(20, { A: C([5.6, 2.0, 17], [-2.5, 1.5, 4], 46, 0.012), B: C([-1.8, 2.4, 20], [0.4, 1.6, -3], 52, -0.01), g0: 24, gd: 18, rate: 0.0016 });
// 21 the funeral
cam(21, { A: C([4.2, 1.5, 6.0], [0, 1.3, -3], 50, 0.012), rate: 0.0016 });
// 22 the coffin + the ghost
cam(22, { A: C([1.2, 1.2, 2.2], [0.0, 1.2, -3], 44, -0.01), rate: 0.0016 });
// 23 the surveyor's table
cam(23, { A: C([1.5, 1.9, 0.6], [0.0, 1.2, -6], 46, 0.012), rate: 0.0014 });
// 24-27 the seasons turn behind the calendar leaves (the American camp corner)
for (const id of [24, 25, 26, 27]) cam(id, { A: C([-1.0, 1.9, 33], [0.4, 2.0, 19], 50, 0.012), rate: 0.0016 });
// 28 the island split in two: the American camp at the near end, the British far away
cam(28, { A: C([4.5, 4.0, 41.5], [0, 1.6, 0], 56, 0.012), B: C([3.2, 3.6, 37.5], [0, 1.6, -2], 54, -0.01), g0: 0, gd: 36, rate: 0.001 });
// 29 the middle line: cards, trading, waving
cam(29, { A: C([5.4, 1.5, 7.2], [0.4, 1.3, 0.2], 46, 0.012), rate: 0.0016 });
// 30 the slow pan from the American camp to the British camp, the garden in the middle of the path
cam(30, { A: C([-6.5, 2.6, 24], [-2, 1.7, 8], 54, 0.01), B: C([5.5, 2.6, -14], [0, 1.9, -28], 56, -0.012), g0: 0, gd: 53, rate: 0 });
// 31 the Kaiser studies the map
cam(31, { A: C([1.0, 3.0, 0.4], [0.15, 1.65, -4.2], 42, 0.012), rate: 0.0014 });
// 32 the stamp
cam(32, { A: C([0.9, 2.9, -0.2], [0.45, 1.25, -3.8], 40, -0.01), rate: 0.0016, punch: [[EV.STAMP9 - 1, 0.01, 10]] });
// 33 the calendar leaf
cam(33, { A: C([-0.9, 2.7, 0.2], [-0.9, 1.45, -3.7], 44, 0.01), rate: 0.0016 });
// 34 the bay at morning: the Marines row away
cam(34, { A: C([-3.6, 1.8, 7.8], [1.4, 1.6, -9], 54, 0.012), B: C([-2.4, 1.9, 7.2], [1.0, 1.9, -12], 52, -0.01), g0: 0, gd: 45, rate: 0.001 });
// 35 two huge flags side by side
cam(35, { A: C([-0.6, 1.2, 12], [-0.4, 5.6, 0], 62, 0.012), rate: 0.0012 });
// 36 a line of warships
cam(36, { A: C([1.0, 2.2, 12.5], [-5, 4.2, -30], 56, -0.012), rate: 0.0012 });
// 37 a line of soldiers
cam(37, { A: C([2.4, 1.1, 8.6], [-0.6, 1.5, 2.6], 52, 0.012), rate: 0.0014 });
// 38 the war cloud
cam(38, { A: C([0, 3.0, 14], [0, 4.6, -4], 54, 0.0), rate: 0.002 });
// 39 the monument at golden hour
cam(39, { A: C([-19.5, 3.0, 3.8], [-33.5, 3.9, 0.2], 48, 0.012), B: C([-21.5, 3.0, 2.0], [-33.6, 4.1, 0.1], 46, -0.01), g0: 0, gd: 54, rate: 0.0012 });
// 40 the pig sits beside the statue and winks; push-in to the end
cam(40, { A: C([-26.5, 1.0, 5.2], [-32.4, 1.1, 0.4], 42, -0.01), rate: 0.0016 });

// impact kicks: the image offset flips sign every frame (~3 px at 720p per unit), decays to 0 in 7 f, roll +-0.23 deg per unit
export const KICKS: [number, number][] = [[EV.PIG1 / FPS, 0.3], [EV.STAMP5 / FPS, 0.3], [(EV.BANG3 + 1) / FPS, 1.5], [EV.FLASH / FPS, 0.0], [EV.STOMP4 / FPS, 0.5],
  [769 / FPS, 0.6], [EV.OUT6 / FPS, 0.4], [EV.STAMP9 / FPS, 1.2], [EV.MON10B / FPS, 0.0]];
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
/** Near framing props, cut by a frame edge and blurred by the shot's DOF. Kits: grass (a tuft of grass) */
export type Fg = { a: number; b: number; kit: string; pos: V3; s?: number; yaw?: number; space?: "world" | "cam"; tilt?: number };
export const FOREGROUND: Fg[] = [];

// ---------------- lens: depth of field ----------------
/** cInf = blur-disc radius in px at 1080x1920 for things at infinity; 0 = all sharp. CU 12-16, MS 10-12, wides 0-6. */
export type Dof = { f: number; dur?: number; cInf: number; focus?: (f: number) => V3 };
export const DOF: Dof[] = [
  { f: 0, cInf: 2, focus: () => [0, 2.0, -4] },
  { f: 96, cInf: 3, focus: () => [0.4, 0.9, 10] },
  { f: 147, cInf: 12, focus: () => [0, 1.1, 8.6] },
  { f: 194, cInf: 4, focus: () => [-2.2, 0.6, -2.7] },
  { f: 242, cInf: 3, focus: () => [70, 5, -40] },
  { f: 276, cInf: 7, focus: () => [70, 1.7, -37.5] },
  { f: 310, cInf: 5, focus: () => [-2.4, 1.4, -1.0] },
  { f: 356, cInf: 10, focus: () => [-3.4, 1.6, -0.6] },
  { f: 382, cInf: 7, focus: () => [2.8, 0.8, -1.8] },
  { f: 451, cInf: 6, focus: () => [-0.4, 1.3, -1.0] },
  { f: 475, cInf: 3, focus: () => [60.5, 2.2, -2] },
  { f: 494, cInf: 9, focus: () => [60.5, 1.55, 3.4] },
  { f: 515, cInf: 8, focus: () => [62.2, 1.4, 5.4] },
  { f: 547, cInf: 7, focus: () => [66.5, 1.0, 0.4] },
  { f: 566, cInf: 9, focus: () => [60.5, 1.2, 3.4] },
  { f: 590, cInf: 3, focus: () => [3.4, 1.4, -4.4] },
  { f: 640, cInf: 7, focus: () => [4.4, 1.6, 3.0] },
  { f: 683, cInf: 0 },
  { f: 724, cInf: 4, focus: () => [0, 4.0, -9] },
  { f: 770, cInf: 2, focus: () => [0.6, 1.4, -4] },
  { f: 825, cInf: 4, focus: () => [-1, 1.6, 6] },
  { f: 866, cInf: 5, focus: () => [0, 1.3, -3] },
  { f: 896, cInf: 9, focus: () => [0, 1.2, -3] },
  { f: 952, cInf: 6, focus: () => [0, 1.2, -6] },
  { f: 1030, cInf: 6, focus: () => [0.4, 2.0, 19] },
  { f: 1082, cInf: 1.5, focus: () => [0, 1.6, 0] },
  { f: 1118, cInf: 6, focus: () => [0.4, 1.3, 0.2] },
  { f: 1157, cInf: 2, focus: () => [0, 1.7, 0] },
  { f: 1210, cInf: 6, focus: () => [0.1, 1.6, -3.8] },
  { f: 1262, cInf: 8, focus: () => [0.0, 1.2, -3.2] },
  { f: 1303, cInf: 8, focus: () => [-0.8, 1.55, -3.4] },
  { f: 1365, cInf: 2, focus: () => [1.4, 1.6, -9] },
  { f: 1410, cInf: 3, focus: () => [-0.4, 5.6, 0] },
  { f: 1462, cInf: 0 },
  { f: 1499, cInf: 5, focus: () => [-0.6, 1.5, 2.6] },
  { f: 1516, cInf: 2, focus: () => [0, 4.6, -4] },
  { f: 1546, cInf: 3, focus: () => [-33.5, 3.0, -0.4] },
  { f: 1600, cInf: 8, focus: () => [-32.4, 1.1, 0.4] },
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
