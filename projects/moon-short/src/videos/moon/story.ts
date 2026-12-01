// Timeline of "The Great Moon Hoax" (New York + the Cape of Good Hope, 1835): 10 story shots = 27 camera SEGMENTS (a cut inside a story shot is a
// new segment), locked to the voice (voice/words.json, SHOTS.md). Also the event frames the sound is timed to, the set anchors shared by sets /
// cast / cameras, the prop timelines (the newsboy's run, the rising Moon, the six papers, the growing stack, the telescope) and the camera grammar
// (continuous slow push-ins; symmetric smootherstep glides; every reframe is a cut; impacts are 7-frame flip kicks) and the per-segment depth of field.
//
// CONTRACTS (other owners import these; change them only together with the readers):
//   SetName, Light, ShotDef, SHOTS, XFADE, FLASH_AT, layersAt, setOf       -> Moon.tsx, world.ts, stage.ts, sets
//   SPOT, EV, prop timelines                                               -> sets + stage
//   camAt, keyEnd, kickAt, dofAt, focusAt, FOREGROUND, EYEPIECE            -> world.ts, Moon.tsx, sets
export const FPS = 30;
export const TOTAL = 1530;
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
 *  street: a New York street, 1835 (brick row houses, a gas lamp, the newspaper stand), also the street of shots 6 and 10;
 *  sky: the Moon over the rooftops, then the starry sky of the ending; press: the Sun's printing press room; cape: the observatory on the hill at
 *  the Cape of Good Hope with the giant telescope; lunar: the fantasy Moon landscape seen through the eyepiece (a plain cratered version too);
 *  office: the editor's desk; study: Herschel's study; park: the modern park bench with the phone */
export type SetName = "street" | "sky" | "press" | "cape" | "lunar" | "office" | "study" | "park";
export type Light = "day" | "interior" | "golden";
export type ShotDef = { id: number; a: number; b: number; set: SetName; light: Light; shot: number; sun?: { az: number; el: number } };
const D = { az: 126, el: 46 }, G = { az: 135, el: 30 }, I = { az: 118, el: 40 };
/** each segment is one camera setup: id, frames [a, b), set, light, the story shot (1..10) it belongs to */
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 122, set: "street", light: "golden", shot: 1, sun: { az: 150, el: 22 } },
  { id: 2, a: 122, b: 227, set: "sky", light: "golden", shot: 1, sun: { az: 140, el: 24 } },
  { id: 3, a: 227, b: 271, set: "press", light: "interior", shot: 2, sun: I },
  { id: 4, a: 271, b: 301, set: "press", light: "interior", shot: 2, sun: I },
  { id: 5, a: 301, b: 365, set: "press", light: "interior", shot: 2, sun: I },
  { id: 6, a: 365, b: 451, set: "cape", light: "golden", shot: 3, sun: G },
  { id: 7, a: 451, b: 496, set: "cape", light: "golden", shot: 3, sun: G },
  { id: 8, a: 496, b: 530, set: "cape", light: "golden", shot: 3, sun: G },
  { id: 9, a: 530, b: 547, set: "cape", light: "golden", shot: 4, sun: { az: 120, el: 26 } },
  { id: 10, a: 547, b: 594, set: "lunar", light: "day", shot: 4, sun: D },
  { id: 11, a: 594, b: 660, set: "lunar", light: "day", shot: 4, sun: D },
  { id: 12, a: 660, b: 700, set: "office", light: "interior", shot: 5, sun: I },
  { id: 13, a: 700, b: 776, set: "office", light: "interior", shot: 5, sun: I },
  { id: 14, a: 776, b: 825, set: "street", light: "day", shot: 6, sun: D },
  { id: 15, a: 825, b: 874, set: "street", light: "day", shot: 6, sun: D },
  { id: 16, a: 874, b: 929, set: "press", light: "interior", shot: 7, sun: I },
  { id: 17, a: 929, b: 975, set: "study", light: "interior", shot: 7, sun: I },
  { id: 18, a: 975, b: 995, set: "lunar", light: "day", shot: 7, sun: D },
  { id: 19, a: 995, b: 1017, set: "study", light: "interior", shot: 7, sun: I },
  { id: 20, a: 1017, b: 1085, set: "study", light: "interior", shot: 8, sun: I },
  { id: 21, a: 1085, b: 1144, set: "office", light: "interior", shot: 9, sun: I },
  { id: 22, a: 1144, b: 1198, set: "office", light: "interior", shot: 9, sun: I },
  { id: 23, a: 1198, b: 1262, set: "park", light: "day", shot: 10, sun: D },
  { id: 24, a: 1262, b: 1299, set: "park", light: "day", shot: 10, sun: D },
  { id: 25, a: 1299, b: 1413, set: "street", light: "day", shot: 10, sun: { az: 118, el: 42 } },
  { id: 26, a: 1413, b: 1468, set: "sky", light: "day", shot: 10, sun: { az: 130, el: 40 } },
  { id: 27, a: 1468, b: TOTAL, set: "sky", light: "day", shot: 10, sun: { az: 130, el: 40 } },
];
/** 5-frame anchored dissolves into segments 6 (365) and 23 (1198); a white flash after the hook at 224 (hides the cut at 227) */
export const XFADE: Record<number, number> = { 6: 5, 23: 5 };
export const FLASH_AT = 224;
/** the 10 story shots (contact sheet / stills) */
export const SHOT_RANGES: [number, number][] = [[0, 227], [227, 365], [365, 530], [530, 660], [660, 776], [776, 874], [874, 1017], [1017, 1085], [1085, 1198], [1198, 1530]];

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
  BOY1: 87, NEWS1: 100, REVEAL1: 122, PUSH1: 158, BAT1: 177, BATWAVE1: 187, FLASH: 224,
  PRESS2: 230, SUNSTAMP2: 245, SUNSTAMP2E: 251, RAN2: 271, PAPER1: 272, PAPER2: 277, PAPER3: 283, PAPER4: 289, PAPER5: 295, PAPER6: 300, CAL2: 301, LEAF2: 326, DING2: 331,
  ASTRO3: 388, HERSCHEL3: 412, HERSCHELE3: 423, HOIST3: 451, TELE3: 463, PAN3: 496, AFRICA3: 503,
  EYE4: 534, VIEW4: 547, UNI4: 562, UNIE4: 585, BATS4: 594, LOOP4: 608, BATSE4: 622,
  REVEAL5: 660, SCRIBBLE5: 666, THOUGHT5: 683, WINK5: 700, PAGES5: 730, PAGESE5: 755,
  GASP6: 785, HEARTS6: 793, FAN6: 821, TIP6: 837,
  STACK7: 874, CROWN7: 896, CUT7: 929, BROWS7: 949, TELEV7: 975, SHRUG7: 995,
  CHUCKLE8: 1031, LAUGH8: 1048, LAUGHE8: 1059,
  CAL9: 1085, HAND9: 1117, STAMP9: 1144, THOUGHT9: 1163,
  PHONE10: 1213, WILD10: 1229, WILDE10: 1261, QUEST10: 1280, STREET10: 1299, HATS10: 1324, HATSE10: 1394, MOON10: 1413, BATUP10: 1420, MOONE10: 1440, PAPER10: 1468, CATCH10: 1488, WINK10: 1500,
};

// ---------------- set anchors (each set's local frame = world frame) ----------------
// street: the road runs along z (x -4..4), sidewalks to x = +-6.2, house facades at x = +-6.2; the camera sits at z > 0 looking toward -z.
// sky: the Moon at MOON_SKY far down -z; rooftops silhouetted at z -45 .. -75; the camera near the origin looking up.
// press: the room x -9..9, z -12..6, ceiling 9; the press mid-room, the delivery stack to its right.
// cape: the hilltop; the observatory building to the left (x -22..-6, z -26..-12), the giant telescope on the right (eyepiece end near the camera).
// lunar: the ground at y = 0 with craters, crystals, flowers; the unicorn on the crater at UNI; Earth hangs in the sky.
// office: the room x -7..7, z -9..5; the desk at DESK; study: x -7..7, z -10..6; park: bench at BENCH, path along x.
export const SPOT = {
  STAND: [-4.7, 0, 3.4] as V3, LAMP: [3.7, 0, -5.5] as V3, BOY_STOP: 3.6, MOON_STREET: [4, 60, -122] as V3, R_MOON_STREET: 36,
  MOON_SKY: [0, 14, -84] as V3, R_MOON_SKY: 15,
  PRESS: [0, 0, -6.2] as V3, STACK: [5.3, 0, -4.6] as V3, DELIVERY: [3.0, 1.7, -5.0] as V3,
  TELE_A: [5.2, 2.5, 9.6] as V3, TELE_B: [8.6, 14.2, -10.0] as V3, EYEPIECE: [3.7, 2.55, 9.9] as V3, MOON_CAPE: [27, 118, -158] as V3, R_MOON_CAPE: 26,
  OBS_DOOR: [-12.5, 1.1, -13.2] as V3,
  UNI: [-0.7, 0, -7.4] as V3, EARTH: [-9, 11, -70] as V3,
  DESK: [0, 0, -3.2] as V3, LOCKE: [0, 0, -4.5] as V3,
  DESK_S: [-3.9, 0, -6.4] as V3, ARMCHAIR: [3.5, 0, -5.4] as V3, TELE_S: [-5.4, 0, -1.8] as V3,
  BENCH: [0, 0, -3] as V3,
};

/** the newsboy's run toward the lens: z from far down the street to the stand, braking by BOY1 */
export const boyZ = (f: number) => lerp(-24, SPOT.BOY_STOP, 1 - (1 - clamp01(f / 84)) ** 1.7);
/** the Moon rises behind the rooftops (segment 2) */
export const moonSkyY = (f: number) => lerp(3.0, 15.5, glide((f - 122) / 96));
/** the six papers flying from the press to the stack: start frames, 11 f flights */
export const PAPER_F = [EV.PAPER1, EV.PAPER2, EV.PAPER3, EV.PAPER4, EV.PAPER5, EV.PAPER6];
export const paperK = (k: number, f: number) => clamp01((f - PAPER_F[k]) / 11);
/** the height of the press-room stack: six papers add a little each (shot 2); in shot 7 it climbs past the ceiling */
export const stackH = (f: number) => {
  if (f < EV.STACK7) return 0.1 + 0.07 * PAPER_F.filter((p) => f >= p + 11).length;
  return 0.6 + 9.0 * glide((f - EV.STACK7) / 26);
};
/** the printing press: bed slides, rollers turn */
export const pressK = (f: number) => (f >= EV.PRESS2 - 4 && f < 365) || (f >= 874 && f < 929) ? 1 : 0;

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
// 1 hook: the street, the newsboy sprints at the lens; a creeping push
cam(1, { A: C([0.5, 1.0, 7.6], [0.0, 1.45, 0.0], 46, 0.012), rate: 0.0008 });
// 2 the huge Moon rising over the rooftops: a tilt and a push; the man-bat waves over the rim
cam(2, { A: C([0, 1.6, 0], [0, 13, -84], 42, 0.0), B: C([0, 2.0, -9], [0, 22, -84], 38, 0.0), g0: 0, gd: 105, rate: 0.0004 });
// 3 the press room wide: the masthead is stamped
cam(3, { A: C([-0.4, 2.4, 6.4], [0.3, 2.3, -6], 46, 0.01), rate: 0.0016 });
// 4 the six papers fly into the stack
cam(4, { A: C([4.2, 1.7, 1.0], [4.2, 1.6, -4.6], 46, -0.01), rate: 0.0014 });
// 5 the calendar leaf flips beside the stack
cam(5, { A: C([2.4, 2.2, 3.4], [2.6, 2.1, -4.6], 46, 0.01), rate: 0.0014 });
// 6 the observatory at dusk, Herschel steps out
cam(6, { A: C([-4.0, 1.8, 11.0], [-12.5, 3.6, -14.0], 46, 0.012), B: C([-5.6, 2.0, 9.0], [-12.5, 3.0, -14.0], 44, -0.01), g0: 0, gd: 80, rate: 0.0008 });
// 7 workers hoist the giant telescope
cam(7, { A: C([8.4, 1.3, 16.5], [8.6, 5.6, 3.0], 58, 0.012), rate: 0.0016 });
// 8 the pan along the telescope up to the Moon
cam(8, { A: C([2.6, 2.0, 18.0], [3.4, 2.4, 10.2], 40, 0.0), B: C([3.6, 2.4, 13.4], [34.8, 104.7, -161.6], 52, 0.0), g0: 6, gd: 30, rate: 0.0 });
// 9 CU of Herschel's eye at the eyepiece
cam(9, { A: C([3.2, 2.55, 13.4], [3.2, 2.55, 11.2], 38, 0.0), rate: 0.002 });
// 10 the eyepiece view: the unicorn grazes on its crater
cam(10, { A: C([0.3, 0.9, 0.0], [-0.5, 0.15, -7.4], 50, 0.0), rate: 0.0016 });
// 11 the flock of man-bats across the sky
cam(11, { A: C([0, 1.2, 0.5], [0.5, 8.5, -16], 62, 0.0), B: C([0.4, 1.4, -1.0], [1.2, 9.0, -16], 58, 0.0), g0: 0, gd: 66, rate: 0.0008 });
// 12 Locke reveals at his desk
cam(12, { A: C([0.9, 2.3, 2.6], [0.1, 1.6, -4.2], 40, 0.01), rate: 0.0018 });
// 13 the wink, the pages pile up
cam(13, { A: C([0.5, 2.2, 1.4], [0.0, 2.0, -4.3], 40, -0.01), rate: 0.0016 });
// 14 the crowd at the newspaper stand
cam(14, { A: C([2.6, 1.5, 11.0], [-3.6, 1.7, 2.6], 44, 0.012), rate: 0.0012 });
// 15 reactions: the woman, the man, the child
cam(15, { A: C([-0.2, 1.5, 9.4], [-3.0, 1.9, 2.0], 44, -0.01), rate: 0.0014 });
// 16 the stack grows up past the ceiling
cam(16, { A: C([1.2, 2.0, 8.4], [4.6, 2.4, -4.6], 52, 0.01), B: C([1.2, 2.4, 9.4], [4.9, 8.6, -4.6], 62, -0.01), g0: 4, gd: 38, rate: 0.0006 });
// 17 Herschel with his tea reads the paper
cam(17, { A: C([-1.4, 1.9, -2.2], [-3.9, 1.6, -7.2], 38, 0.01), rate: 0.0016 });
// 18 the eyepiece view of the plain Moon
cam(18, { A: C([0, 1.5, 5.0], [0, 1.2, -10], 50, 0.0), rate: 0.0016 });
// 19 Herschel shrugs by his telescope, the cricket chirps
cam(19, { A: C([-1.0, 1.6, 3.0], [-4.7, 1.5, -1.8], 46, -0.01), rate: 0.0016 });
// 20 the armchair: he chuckles, then laughs out loud
cam(20, { A: C([1.4, 1.9, 0.0], [3.5, 1.5, -5.4], 40, 0.01), B: C([2.0, 1.6, -0.6], [3.5, 1.5, -5.4], 34, -0.01), g0: 20, gd: 40, rate: 0.0012 });
// 21 the newspaper office: the calendar, the sheepish hand
cam(21, { A: C([0.7, 1.8, 2.6], [0.1, 1.5, -4.2], 40, 0.01), rate: 0.0016 });
// 22 the stamp, the thought bubble pops
cam(22, { A: C([-0.6, 2.2, 2.2], [0.0, 1.6, -4.0], 44, -0.01), rate: 0.0016 });
// 23 a person scrolls a phone on a park bench
cam(23, { A: C([0.9, 1.4, 3.6], [0.45, 1.2, -3.0], 42, 0.01), rate: 0.0014 });
// 24 the wild post: a man-bat on a unicorn; an eyebrow goes up
cam(24, { A: C([0.55, 1.4, 2.2], [0.45, 1.3, -3.0], 40, -0.01), rate: 0.0016 });
// 25 1835: crowds nod at a paper and tip their hats to the Moon
cam(25, { A: C([0.8, 0.9, 9.2], [-0.4, 3.4, -4], 52, 0.012), B: C([0.4, 1.0, 8.6], [-0.6, 4.6, -4], 50, -0.01), g0: 20, gd: 70, rate: 0.0006 });
// 26 the big Moon fills the sky, a man-bat over the rim
cam(26, { A: C([0, 2.0, 0], [0, 12, -84], 46, 0.0), rate: 0.0007, B: C([0, 3, -18], [0, 14, -84], 42, 0.0), g0: 0, gd: 55 });
// 27 the newspaper floats up, the man-bat reads, thumbs-up and winks; push-in to the end
cam(27, { A: C([0.4, 4, -12], [0, 16, -84], 42, 0.012), rate: 0.0012 });

// impact kicks: the image offset flips sign every frame (~3 px at 720p per unit), decays to 0 in 7 f, roll +-0.23 deg per unit
export const KICKS: [number, number][] = [[EV.FLASH / FPS, 0.0], [EV.SUNSTAMP2 / FPS, 0.9], [EV.STAMP9 / FPS, 1.0], [EV.WINK10 / FPS, 0.0]];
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
/** the round eyepiece mask (Moon.tsx) is on for these frames [a, b) */
export const EYEPIECE: [number, number][] = [[547, 660], [975, 995]];

// ---------------- lens: depth of field ----------------
/** cInf = blur-disc radius in px at 1080x1920 for things at infinity; 0 = all sharp. CU 12-16, MS 10-12, wides 0-6. */
export type Dof = { f: number; dur?: number; cInf: number; focus?: (f: number) => V3 };
export const DOF: Dof[] = [
  { f: 0, cInf: 3, focus: () => [0, 1.0, 3.6] },
  { f: 122, cInf: 1, focus: () => [0, 14, -84] },
  { f: 227, cInf: 3, focus: () => [0, 2.2, -6] },
  { f: 271, cInf: 5, focus: () => [4.4, 1.6, -4.6] },
  { f: 301, cInf: 5, focus: () => [2.6, 2.1, -4.6] },
  { f: 365, cInf: 3, focus: () => [-11, 2.4, -14] },
  { f: 451, cInf: 4, focus: () => [6.8, 6.6, 2] },
  { f: 496, cInf: 2, focus: () => [6, 4, 2] },
  { f: 530, cInf: 12, focus: () => [3.2, 2.55, 11.2] },
  { f: 547, cInf: 3, focus: () => [-0.7, 0.8, -7.4] },
  { f: 594, cInf: 2, focus: () => [0.5, 6.5, -16] },
  { f: 660, cInf: 7, focus: () => [0, 1.55, -4.4] },
  { f: 700, cInf: 9, focus: () => [0, 1.6, -4.4] },
  { f: 776, cInf: 4, focus: () => [-3.6, 1.6, 2.6] },
  { f: 825, cInf: 7, focus: () => [-3.0, 1.6, 2.2] },
  { f: 874, cInf: 2, focus: () => [4.8, 3.0, -4.6] },
  { f: 929, cInf: 8, focus: () => [-3.9, 1.6, -6.4] },
  { f: 975, cInf: 3, focus: () => [0, 1.2, -10] },
  { f: 995, cInf: 7, focus: () => [-5.2, 1.4, -1.8] },
  { f: 1017, cInf: 8, focus: () => [3.5, 1.5, -5.4] },
  { f: 1085, cInf: 7, focus: () => [0, 1.55, -4.4] },
  { f: 1144, cInf: 8, focus: () => [0, 1.6, -4.2] },
  { f: 1198, cInf: 5, focus: () => [0, 1.0, -3] },
  { f: 1262, cInf: 10, focus: () => [0, 1.2, -3] },
  { f: 1299, cInf: 3, focus: () => [-0.5, 1.8, 1.5] },
  { f: 1413, cInf: 1, focus: () => [0, 14, -84] },
  { f: 1468, cInf: 2, focus: () => [0, 14, -80] },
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
