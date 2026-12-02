// Timeline of "The Pastry War" (France vs Mexico, 1838): 9 story shots = 29 camera SEGMENTS (a cut inside a story shot is a new segment),
// locked to the voice (voice/words.json, SHOTS.md). Also the event frames the sound is timed to, the set anchors shared by sets / cast /
// cameras, the prop timelines (the fleet, the rowboat, the bill scroll, the coin tower, the stamp), and the camera grammar (continuous slow
// push-ins; symmetric smootherstep glides; every reframe is a cut; impacts are 7-frame flip kicks) and the per-segment depth of field.
//
// CONTRACTS (other owners import these; change them only together with the readers):
//   SetName, Light, ShotDef, SHOTS, XFADE, FLASH_AT, layersAt, setOf       -> Pastry.tsx, world.ts, stage.ts, sets
//   SPOT, EV, shipPose, boatPose, scrollLen, coinsAt, stampK                -> sets + stage
//   camAt, keyEnd, kickAt, dofAt, focusAt, FOREGROUND                      -> world.ts, Pastry.tsx, sets
export const FPS = 30;
export const TOTAL = 1380;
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
 *  harbour: the sea, the Mexican coast with the fortress of San Juan de Ulua on its reef, the flag islet, the quay with the tea table, the fleet;
 *  street: a Mexico City street with colonial arcades, Remontel's striped-awning pastry shop, the bistro table (hook tray, the toy war, the cake) and the palace balcony;
 *  court: the king's hall (throne, red carpet) and, at x = 40, the council room with the giant bill */
export type SetName = "harbour" | "street" | "court";
export type Light = "day" | "warm" | "interior" | "golden";
export type ShotDef = { id: number; a: number; b: number; set: SetName; light: Light; shot: number; sun?: { az: number; el: number } };
const D = { az: 126, el: 46 }, W = { az: 150, el: 30 }, G = { az: 140, el: 22 }, I = { az: 118, el: 40 };
/** each segment is one camera setup: id, frames [a, b), set, light, the story shot (1..9) it belongs to */
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 71, set: "harbour", light: "day", shot: 1, sun: D },
  { id: 2, a: 71, b: 114, set: "harbour", light: "day", shot: 1, sun: D },
  { id: 3, a: 114, b: 139, set: "street", light: "warm", shot: 1, sun: { az: 160, el: 28 } },
  { id: 4, a: 139, b: 176, set: "street", light: "warm", shot: 1, sun: { az: 160, el: 28 } },
  { id: 5, a: 176, b: 270, set: "street", light: "warm", shot: 2, sun: W },
  { id: 6, a: 270, b: 331, set: "street", light: "warm", shot: 2, sun: W },
  { id: 7, a: 331, b: 376, set: "street", light: "warm", shot: 2, sun: W },
  { id: 8, a: 376, b: 400, set: "street", light: "warm", shot: 2, sun: W },
  { id: 9, a: 400, b: 440, set: "street", light: "warm", shot: 3, sun: { az: 140, el: 26 } },
  { id: 10, a: 440, b: 487, set: "court", light: "interior", shot: 3, sun: I },
  { id: 11, a: 487, b: 535, set: "court", light: "interior", shot: 3, sun: I },
  { id: 12, a: 535, b: 559, set: "court", light: "interior", shot: 4, sun: I },
  { id: 13, a: 559, b: 596, set: "court", light: "interior", shot: 4, sun: I },
  { id: 14, a: 596, b: 650, set: "court", light: "interior", shot: 4, sun: I },
  { id: 15, a: 650, b: 690, set: "court", light: "interior", shot: 4, sun: I },
  { id: 16, a: 690, b: 733, set: "street", light: "day", shot: 5, sun: D },
  { id: 17, a: 733, b: 795, set: "harbour", light: "day", shot: 5, sun: D },
  { id: 18, a: 795, b: 898, set: "harbour", light: "golden", shot: 6, sun: G },
  { id: 19, a: 898, b: 922, set: "harbour", light: "golden", shot: 6, sun: G },
  { id: 20, a: 922, b: 960, set: "harbour", light: "golden", shot: 6, sun: G },
  { id: 21, a: 960, b: 1013, set: "harbour", light: "golden", shot: 7, sun: { az: 150, el: 14 } },
  { id: 22, a: 1013, b: 1045, set: "harbour", light: "golden", shot: 7, sun: { az: 150, el: 14 } },
  { id: 23, a: 1045, b: 1095, set: "harbour", light: "golden", shot: 8, sun: { az: 140, el: 20 } },
  { id: 24, a: 1095, b: 1175, set: "harbour", light: "golden", shot: 8, sun: { az: 140, el: 20 } },
  { id: 25, a: 1175, b: 1203, set: "street", light: "warm", shot: 9, sun: { az: 150, el: 34 } },
  { id: 26, a: 1203, b: 1233, set: "street", light: "warm", shot: 9, sun: { az: 150, el: 34 } },
  { id: 27, a: 1233, b: 1262, set: "street", light: "warm", shot: 9, sun: { az: 150, el: 34 } },
  { id: 28, a: 1262, b: 1308, set: "street", light: "warm", shot: 9, sun: { az: 150, el: 34 } },
  { id: 29, a: 1308, b: TOTAL, set: "street", light: "warm", shot: 9, sun: { az: 150, el: 30 } },
];
/** 5-frame anchored dissolves into segments 12 (535) and 25 (1175); a white flash after the hook peaks at 176 (hides the cut) */
export const XFADE: Record<number, number> = { 12: 5, 25: 5 };
export const FLASH_AT = 176;
/** the 9 story shots (contact sheet / stills) */
export const SHOT_RANGES: [number, number][] = [[0, 176], [176, 400], [400, 535], [535, 690], [690, 795], [795, 960], [960, 1045], [1045, 1175], [1175, 1380]];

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
  FLAGS1: 71, MEX1: 100, TRAY: 114, FIRE: 139, FLASH: 176,
  SHOP: 195, REM: 231, PAN: 270, ARCH: 296, OFFI: 331, JOSTLE: 346, SPLAT: 376, JAW: 380,
  COIN: 407, MONEY: 415, KING: 440, ALARM: 449, RUSH: 487, EXCL: 498,
  UNROLL: 541, DEMAND: 547, COINS: 559, PESOS: 596, SHOPLINE: 629, CHECK: 640, STAMP: 669,
  NO: 698, SHIPS: 733, WALL: 752, BOAT: 776,
  FORT: 801, SALUTE: 824, TINY: 898, DROOP: 922, CRICKET: 934,
  BROAD: 966, BRICKS: 994, FLAGUP: 1013, CHEER: 1024,
  BRIT: 1051, STEPIN: 1066, SHAKE: 1085, DOVE: 1095, BAG: 1120, SIGH: 1131, TURN: 1135,
  WARSHIPS: 1181, WALL9: 1203, BOMB9: 1233, PULL9: 1262, CAKE: 1308, POP: 1340, WINK: 1360,
};

// ---------------- set anchors (each set's local frame = world frame) ----------------
// harbour: sea at y = 0; the fortress FORT on its reef (front wall along x at z = -50), the flag islet ISLET, the quay QUAY (top y .9) with the tea table;
//   the camera looks toward -z at the fleet, the fort and the green coast with the snowy peak.
// street: the shop front is the plane z = -8 (door at x = 0, awning, window with cakes), the cobbled street in front, the arcade to the right (x 8..60),
//   the palace with the balcony at x = -34; the bistro table TABLE (top y .8) in front of the shop.
// court: the king's hall x -13..13, z -36..4 (the dais at z -29..-24, the throne); the council room x 28..52, z -24..18 (the long table, the bill).
export const SPOT = {
  FORT: [0, 0, -62] as V3, WALL_Z: -50, WALL_Y: 5.4, ISLET: [17, 0, -24] as V3, QUAY: [0, 0, -3] as V3, QUAY_Y: 0.9, TEA: [0, 0.9, -3.2] as V3, TOWER: [11, 0, -57] as V3, TOWER_H: 12,
  SHOP: [0, 0, -8] as V3, DOOR: [0, 0, -7.6] as V3, TABLE: [1.5, 0, -4.2] as V3, TABLE_Y: 0.8, BALCONY: [-34, 0, -8] as V3,
  THRONE: [0, 0.7, -29] as V3, COUNCIL: [40, 0, -8] as V3, PAPER_X: 40, PAPER_Z0: -7.5,
};

// ---------------- prop / actor timelines ----------------
export const step = (f: number, f0: number, dur = 8) => glide((f - f0) / dur);
/** wind in the flags */
export const windAmp = (f: number) => 1.1 + 0.4 * Math.sin(f * 0.05);
/** warship poses: group centre (x, z), yaw (local +x = bow -> world (cos ry, -sin ry)), uniform scale */
export type ShipPose = { x: number; z: number; ry: number; vis: boolean; s: number };
const HIDE: ShipPose = { x: 0, z: -400, ry: 0, vis: false, s: 1 };
/** the line of battle in the blockade (segment 17): echelon across the harbour mouth */
const WALL_BASE: [number, number][] = [[-18, -24], [-9, -29], [0, -34], [9, -39], [18, -44], [27, -49]];
/** the broadside ships of the bombardment (segment 21): column in front of the fort */
const BOMB_BASE: [number, number, number][] = [[-12, -18, 0.18], [3, -25, 0.12], [-24, -30, 0.22], [14, -33, 0.1]];
export const shipPose = (k: number, f: number): ShipPose => {
  if (f < 114) { // the hook: one frigate rolls across the sea toward the coast
    if (k !== 0) return HIDE;
    return { x: -17 + 0.175 * f, z: -30, ry: 0.04, vis: true, s: 1 };
  }
  if (f >= 733 && f < 795) { // sailing in from the left to form the wall
    const s = f - 733, u = glide(s / 46);
    const [bx, bz] = WALL_BASE[k];
    return { x: bx - 60 * (1 - u) + 0.0, z: bz, ry: -0.12 + 0.12 * u, vis: true, s: 1 };
  }
  if (f >= 960 && f < 1045) { // the broadside
    if (k >= BOMB_BASE.length) return HIDE;
    const [bx, bz, ry] = BOMB_BASE[k];
    return { x: bx + 0.04 * (f - 960), z: bz, ry, vis: true, s: 1 };
  }
  if (f >= 1045 && f < 1175) { // the fleet waits in the haze, then turns away
    if (k >= 4) return HIDE;
    const base: [number, number][] = [[-22, -40], [-6, -48], [10, -42], [26, -52]];
    const u = glide((f - EV.TURN - k * 5) / 40);
    return { x: base[k][0] - 34 * u * (k % 2 ? 0.7 : 1), z: base[k][1] - 10 * u, ry: 0.15 + 2.9 * u * (k % 2 ? 0.85 : 1), vis: true, s: 1 };
  }
  return HIDE;
};
/** the sad little Mexican rowboat: behind the wall (segment 17), alone and drifting (segments 19-20) */
export const boatPose = (f: number): { x: number; z: number; ry: number; vis: boolean } => {
  if (f >= 733 && f < 795) return { x: 8 + 0.4 * Math.sin(f * 0.12), z: -12, ry: -0.5 + 0.06 * Math.sin(f * 0.2), vis: true };
  if (f >= 898 && f < 960) return { x: 5.5 + 0.012 * (f - 898), z: -23 + 0.02 * (f - 898), ry: -2.55 + 0.05 * Math.sin(f * 0.16), vis: true };
  return { x: 0, z: 0, ry: 0, vis: false };
};
/** the unrolled length (m) of the bill: unrolls from UNROLL to ~575, a last 2 m at the end */
export const SCROLL_MAX = 24;
export const scrollLen = (f: number) => SCROLL_MAX * easeOut((f - EV.UNROLL) / 36);
/** number of coins in each of the coin stacks at frame f (stack 0..4) */
export const COIN_MAX = [22, 30, 36, 28, 18];
export const coinsAt = (k: number, f: number) => Math.floor(COIN_MAX[k] * clamp01((f - EV.COINS - k * 3.5) / 30));
/** the bill stamp: 0 raised .. 1 down on the paper (STAMP), then it lifts */
export const stampK = (f: number) => (f < EV.STAMP - 12 ? 0 : f < EV.STAMP ? glide((f - (EV.STAMP - 12)) / 12) : 1 - glide((f - EV.STAMP - 6) / 12));
/** the cannon of the hook fires at FIRE (the recoil) */
export const recoil = (f: number) => (f < EV.FIRE ? 0 : Math.exp(-(f - EV.FIRE) / 3.5) * Math.min(1, (f - EV.FIRE + 1) / 1.5));
/** the tray's pastries bounce when the cannon fires */
export const bounce = (f: number, i: number) => { const s = (f - EV.FIRE - (i % 5) * 0.6) / FPS; return s < 0 ? 0 : Math.max(0, 0.34 * Math.exp(-s * 5) * Math.abs(Math.sin(s * 13 + i))); };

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
// 1 hook: a French frigate rolls across the blue sea toward the green coast, the islet flag and the fort beyond
cam(1, { A: C([6, 2.0, 7], [-6, 7.0, -30], 48, 0.012), B: C([3, 2.4, 7], [-1, 7.2, -30], 46, -0.01), g0: 0, gd: 71, rate: 0.0005 });
// 2 the flags: the frigate's flags and the Mexican flag on the islet wave, close and big
cam(2, { A: C([12, 2.6, -2], [10, 7.6, -27], 46, -0.01), rate: 0.0016, fn: (f) => {
  const s = shipPose(0, f), x = s.x + 9.5;
  return C([x + 3.8, 2.6, -3.0], [x + 2.5, 7.4, -27], 46, -0.01);
} });
// 3 MONEY SHOT: a huge tray of cream pastries and croissants gleams in warm light
cam(3, { A: C([0.15, 1.5, -2.35], [1.5, 0.96, -4.2], 38, 0.012), rate: 0.0022 });
// 4 the cannon fires, the pastries bounce
cam(4, { A: C([0.0, 1.45, -2.4], [1.55, 0.98, -4.2], 40, -0.012), rate: 0.0016, punch: [[139, 0.01, 12]] });
// 5 Remontel steps out of his shop with his tray, proud
cam(5, { A: C([0.9, 1.5, 4.6], [0.3, 1.55, -6.5], 50, 0.012), rate: 0.0012 });
// 6 the camera pans along the colonial arcade
cam(6, { A: C([0.9, 1.5, 4.6], [0.3, 1.55, -6.5], 50, 0.012), B: C([16, 1.9, 3.8], [22, 2.4, -8], 54, -0.01), g0: 0, gd: 56, rate: 0.0004 });
// 7 the officers burst in laughing
cam(7, { A: C([10.5, 1.5, 3.2], [5.2, 1.7, -5.2], 50, -0.01), rate: 0.0014 });
// 8 the tray flies, the cake splats on a shako, Remontel's jaw drops
cam(8, { A: C([2.6, 1.55, 1.6], [1.2, 1.75, -4.8], 42, 0.012), rate: 0.002 });
// 9 Remontel shakes the coin bag at the lens
cam(9, { A: C([0.4, 1.7, -2.4], [0.0, 1.7, -6.6], 34, 0.01), rate: 0.002 });
// 10 the king reads the letter and gasps
cam(10, { A: C([0.4, 2.2, -17], [0, 2.4, -27.5], 38, 0.01), rate: 0.0016 });
// 11 the ministers rush around the hall with scrolls, a giant exclamation pops
cam(11, { A: C([-5.6, 3.8, -7], [0.5, 2.4, -22], 56, 0.012), rate: 0.0006 });
// 12 MONEY SHOT: the giant bill unrolls and tumbles across the floor toward us
cam(12, { A: C([41.6, 0.9, 9.5], [40.2, 0.8, -1.5], 54, 0.012), rate: 0.0016 });
// 13 MONEY: the coins stack into a towering pile
cam(13, { A: C([37.0, 1.5, 3.6], [35.6, 2.7, -5.2], 52, -0.01), rate: 0.0012 });
// 14 the tiny pastry shop on the bill, ticked off
cam(14, { A: C([40.6, 2.6, 13], [40.0, 0.1, 7.6], 44, 0.01), rate: 0.0016 });
// 15 the stamp slams down on the bill
cam(15, { A: C([41.6, 2.1, 11.6], [40.0, 0.7, 7.6], 40, -0.012), rate: 0.0016, punch: [[669, 0.01, 12]] });
// 16 the Mexican palace balcony: the official shakes his head, X
cam(16, { A: C([-33.4, 3.0, 4.2], [-34, 5.9, -8], 46, 0.012), rate: 0.0014 });
// 17 the blockade: the line of French warships; a small Mexican boat bobs sadly behind it
cam(17, { A: C([5.5, 2.1, -1.5], [3, 6.2, -34], 52, 0.012), rate: 0.0008 });
// 18 the sturdy fortress on its reef, the commander salutes with the flag
cam(18, { A: C([-2.5, 3.4, -25], [-3.5, 6.6, -50], 46, 0.01), B: C([-3.5, 4.4, -29], [-4.6, 7.0, -50.5], 38, -0.012), g0: 36, gd: 50, rate: 0.0006 });
// 19 a single tiny rowboat drifts alone on the harbour
cam(19, { A: C([4.2, 1.0, -13], [5.8, 1.0, -23.5], 42, 0.012), rate: 0.0022 });
// 20 the commander's plume droops, a cricket chirps
cam(20, { A: C([-5.0, 6.7, -44], [-5.0, 7.3, -50.3], 34, -0.01), rate: 0.0022 });
// 21 MONEY SHOT: the fleet fires a broadside at the fortress, smoke puffs and booms
cam(21, { A: C([4, 2.6, 11], [-1, 6.6, -28], 56, 0.012), B: C([2, 3.2, 8], [-2, 6.8, -28], 50, -0.012), g0: 0, gd: 53, rate: 0.0006 });
// 22 the French flag goes up the harbour tower, the sailors cheer
cam(22, { A: C([5, 2.4, -34], [10.5, 9.4, -56.5], 50, 0.01), rate: 0.0016 });
// 23 the British diplomat strolls in with his tea
cam(23, { A: C([1.8, 1.9, 8.2], [0.2, 1.8, -2.8], 46, 0.012), rate: 0.0012 });
// 24 the coin bag is pushed across; the fleet turns away
cam(24, { A: C([-1.8, 1.8, 7.0], [0.2, 2.1, -2.8], 44, -0.012), B: C([2.0, 2.6, 8.6], [-0.5, 3.2, -4.0], 52, 0.01), g0: 20, gd: 50, rate: 0.0008 });
// 25 the toy frigate sails over the blue cloth (macro: it is the table in Remontel's street)
cam(25, { A: C([0.45, 1.0, -3.0], [1.35, 1.02, -4.15], 34, 0.012), rate: 0.0016 });
// 26 the toy fleet in a wall
cam(26, { A: C([2.6, 1.02, -3.05], [1.5, 1.03, -4.2], 34, -0.01), rate: 0.0016 });
// 27 the toy bombardment: cotton puffs
cam(27, { A: C([0.8, 1.35, -3.0], [1.45, 1.0, -4.3], 36, 0.01), rate: 0.0016 });
// 28 pull back: all of it sits on a tiny round table next to Remontel's single cream cake
cam(28, { A: C([0.8, 1.35, -3.0], [1.45, 1.0, -4.3], 36, 0.01), B: C([-0.1, 1.7, 0.4], [1.5, 1.08, -4.5], 44, -0.01), g0: 0, gd: 44, rate: 0.0004 });
// 29 the lone cake with its candle; Remontel pops up behind it, bites and winks; a creeping push-in
cam(29, { A: C([0.35, 1.5, -0.6], [1.5, 1.22, -4.6], 38, 0.01), rate: 0.0016 });

// impact kicks: the image offset flips sign every frame (~3 px at 720p per unit), decays to 0 in 7 f, roll +-0.23 deg per unit
export const KICKS: [number, number][] = [[EV.FIRE / FPS, 1.0], [EV.SPLAT / FPS, 0.7], [EV.STAMP / FPS, 1.0], [EV.BROAD / FPS, 1.0], [(EV.BROAD + 12) / FPS, 0.6], [EV.BRICKS / FPS, 0.8], [EV.POP / FPS, 0.3], [EV.WINK / FPS, 0.3]];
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
  { f: 0, cInf: 2, focus: () => [-6, 6, -30] },
  { f: 71, cInf: 9, focus: (f) => { const s = shipPose(0, f); return [s.x + 9.5, 6.5, -27]; } },
  { f: 114, cInf: 13, focus: () => [1.5, 0.95, -4.2] },
  { f: 139, cInf: 11, focus: () => [1.55, 1.0, -4.2] },
  { f: 176, cInf: 5, focus: () => [0.3, 1.6, -5.8] },
  { f: 270, cInf: 3, focus: () => [8, 2.0, -8] },
  { f: 331, cInf: 8, focus: () => [4.4, 1.7, -4.6] },
  { f: 376, cInf: 10, focus: () => [1.3, 1.7, -4.7] },
  { f: 400, cInf: 12, focus: () => [0.0, 1.7, -6.6] },
  { f: 440, cInf: 10, focus: () => [0, 2.3, -27] },
  { f: 487, cInf: 4, focus: () => [0.5, 2.2, -19] },
  { f: 535, cInf: 8, focus: () => [40, 0.4, 2] },
  { f: 559, cInf: 6, focus: () => [35.6, 2.5, -5.4] },
  { f: 596, cInf: 11, focus: () => [40, 0.2, 7.5] },
  { f: 650, cInf: 12, focus: () => [40, 0.5, 7.5] },
  { f: 690, cInf: 8, focus: () => [-34, 5.7, -7] },
  { f: 733, cInf: 4, focus: () => [3, 6, -30] },
  { f: 795, cInf: 4, focus: () => [-4, 6.5, -50] },
  { f: 898, cInf: 12, focus: () => [5.8, 0.6, -23.5] },
  { f: 922, cInf: 13, focus: () => [-5, 7.0, -50.3] },
  { f: 960, cInf: 3, focus: () => [-2, 6, -26] },
  { f: 1013, cInf: 6, focus: () => [10.5, 9.0, -56.5] },
  { f: 1045, cInf: 9, focus: () => [0.2, 1.8, -3] },
  { f: 1095, cInf: 8, focus: () => [0.0, 2.0, -3.2] },
  { f: 1175, cInf: 13, focus: (f) => lerp3([1.2, 1.0, -4.15], [1.5, 1.04, -4.2], clamp01((f - 1175) / 28)) },
  { f: 1203, cInf: 13, focus: () => [1.5, 1.03, -4.2] },
  { f: 1233, cInf: 12, focus: () => [1.45, 1.0, -4.3] },
  { f: 1262, cInf: 8, focus: () => [1.5, 1.0, -4.3] },
  { f: 1308, cInf: 12, focus: () => [1.5, 1.25, -4.6] },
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
