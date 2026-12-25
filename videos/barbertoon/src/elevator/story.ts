// "Why are there mirrors in elevators?" (1038 frames, 30 fps, timed to videos/elevator/voice/words.json)
// Camera rules: no cuts inside a place, only smootherstep glides between beats; 6-8 f crossfades between places; every hold
// creeps in; small tilts on dramatic beats; 7 f flip-shakes on impacts. Mirrors are real openings into a flipped copy of the room.
export const FPS = 30;
export const TOTAL = 1038;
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
export type SetName = "car" | "city" | "lobby" | "roof" | "book" | "flat" | "road";
export const SET_X: Record<SetName, number> = { car: 0, city: 400, lobby: 800, roof: 1200, book: 1600, flat: 2000, road: 2400 };
export type Light = "day" | "golden" | "box" | "night";
export type ShotDef = { id: number; a: number; b: number; light: Light; set: SetName };
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 86, light: "day", set: "car" },
  { id: 2, a: 86, b: 204, light: "day", set: "city" },
  { id: 3, a: 204, b: 243, light: "day", set: "lobby" },
  { id: 4, a: 243, b: 314, light: "golden", set: "roof" },
  { id: 5, a: 314, b: 549, light: "box", set: "lobby" },
  { id: 6, a: 549, b: 622, light: "box", set: "book" },
  { id: 7, a: 622, b: 757, light: "night", set: "flat" },
  { id: 8, a: 757, b: 903, light: "night", set: "flat" },
  { id: 9, a: 903, b: 945, light: "night", set: "road" },
  { id: 10, a: 945, b: TOTAL, light: "day", set: "car" },
];
export const XFADE: Record<number, number> = { 2: 6, 3: 6, 4: 6, 5: 6, 6: 8, 7: 8, 8: 6, 9: 8, 10: 8 };
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- motion shared by the 3D props and the cast ----------------
const XC = SET_X.city, XL = SET_X.lobby, XR = SET_X.roof, XB = SET_X.book, XF = SET_X.flat, XN = SET_X.road;
/** mirror planes (z) */
export const ZM = { car: -0.9, lobby: -0.03, flat: -1.55 };
/** doors: 0 shut .. 1 open */
export const doorCar = (f: number) => (f < 500 ? seg(f, -12, 14) : 1 - seg(f, 1016, 1031));
export const doorLobby = (f: number) => (f < 300 ? 0 : seg(f, 512, 525) * (1 - seg(f, 541, 549)));
export const doorFlat = (f: number) => (f < 757 ? seg(f, 648, 662) : 1);
/** the tower: car height in the shaft (crawling), the snail beside it (faster) */
export const carY = (f: number) => 6.2 + 0.0035 * (f - 86) + 0.012 * Math.sin(f * 0.7);
export const snailY = (f: number) => 5.3 + 0.026 * (f - 110);
/** floor dial needle: 0 .. 1 over the half circle */
export const dial = (f: number) => (f < 300 ? 0.36 + 0.004 * Math.sin(f * 0.9) : f < 505 ? 0.3 - 0.07 * seg(f, 404, 410) + 0.05 * seg(f, 424, 430) + 0.004 * Math.sin(f * 0.8) : lerp(0.28, 0.02, seg(f, 505, 514)));
/** the mirror being hung (centre x = -1.9): swings on its nail, knocked straight by two blows */
export const hangRot = (f: number) => (f < 337 ? -0.2 : f < 347 ? -0.2 + 0.09 * pop(f, 337, 7) : -0.11 + 0.11 * pop(f, 347, 7));
export const HUNG = 355;
export const hammerK = (f: number) => { const h = (a: number) => (f < a - 6 ? 0 : f < a ? ((f - a + 6) / 6) ** 2 : 1 - seg(f, a, a + 6)); return Math.max(h(337), h(347)); };
/** engineers' plan: metres of paper unrolled along the floor */
export const planL = (f: number) => 0.15 + 2.7 * seg(f, 262, 306);
/** the pop-up book: cover angle 0 = lying open on the left .. PI = shut */
export const coverA = (f: number) => (f < 604 ? 0.04 * seg(f, 596, 603) : 0.04 + (Math.PI - 0.12) * clamp01((f - 604) / 12) ** 2);
export const popUp = (f: number) => pop(f, 545, 12);

/** wheelchair on the ground: position, heading (0 = towards +z, PI = into the elevator), metres rolled */
export type Chair = { x: number; z: number; yaw: number; roll: number };
export const chairAt = (f: number): Chair => {
  if (f < 757) { // apartment house: along the hall, into the car, tries to turn: bump, bump
    const u = seg(f, 612, 654), x = lerp(-3.9, 0, u), k = seg(f, 664, 690), z = lerp(1.35, -0.72, k), t = seg(f, 650, 664);
    const a = (Math.PI / 4.1) * (seg(f, 700, 716) - seg(f, 719, 727)), b = (Math.PI / 4.1) * (seg(f, 727, 736) - seg(f, 739, 749));
    const bump = (f0: number, s: number) => (f >= f0 && f < f0 + 9 ? s * 0.05 * Math.sin((f - f0) * 1.6) * (1 - (f - f0) / 9) : 0);
    return { x: XF + x, z, yaw: Math.PI / 2 + (Math.PI / 2) * t + a - b + bump(716, 1) + bump(736, -1), roll: x + 1.35 - z };
  }
  if (f < 903) { // in forwards, out backwards, round the cat and the banana
    const z = lerp(2.3, -0.72, seg(f, 748, 792)) + 3.0 * smooth((f - 806) / 98), wx = (q: number) => -0.42 * Math.exp(-(((q - 1.0) / 0.42) ** 2)) + 0.3 * smooth((q - 1.4) / 0.7);
    const out = f > 800, x = out ? wx(z) : 0, d = out ? (wx(z + 0.02) - wx(z - 0.02)) / 0.04 : 0;
    return { x: XF + x, z, yaw: Math.PI + Math.atan(d) * 0.75, roll: -z };
  }
  if (f < 945) { const z = lerp(-0.5, 1.5, seg(f, 900, 938)); return { x: XN, z, yaw: Math.PI + 0.12 * Math.sin((f - 900) * 0.12) * (1 - seg(f, 925, 938)), roll: -z }; }
  const z = lerp(3.4, 0.16, seg(f, 950, 996));
  return { x: 0.36, z, yaw: Math.PI + 0.16 * seg(f, 992, 1002), roll: -z };
};
/** hall lamps click on one by one */
export const LAMPS_ON = [624, 634, 644, 654];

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
    { f: 0, s: H(0, [0.95, 1.62, 4.1], [-0.12, 1.32, 0], 40, 0.006) },                          // through the opening doors
    { f: 16, dur: 34, s: H(16, [0.72, 1.62, 2.75], [-0.23, 1.42, -0.3], 43, 0.0024, 0.02) },
    { f: 56, dur: 18, s: H(56, [0.2, 1.62, 2.35], [-0.35, 1.44, 0], 43, 0.0035, -0.05) },       // not for your hair
  ],
  2: [
    { f: 82, s: H(82, [XC + 15, 31, 40], [XC - 1, 14, -22], 46, 0.003) },                      // over the roofs
    { f: 92, dur: 40, s: H(92, [XC + 1.0, 8.6, 8.6], [XC + 0.05, 7.0, -3.6], 44, 0.0022) },       // down to the shaft
    { f: 160, dur: 34, s: (f) => ({ pos: [XC - 0.75, 7.2 + 0.006 * (f - 160), 4.3 - 0.008 * (f - 160)], look: [XC + 0.02, 7.35 + 0.006 * (f - 160), -3.4], fov: 43, roll: 0.04 }) },
  ],
  3: [
    { f: 200, s: H(200, [XL - 1.5, 1.85, 7.4], [XL - 0.9, 1.6, 0.6], 44, 0.002) },
    { f: 202, dur: 38, s: H(202, [XL + 0.8, 1.75, 6.6], [XL + 0.1, 1.62, 0.6], 44, 0.002, 0.03) }, // along the angry queue
  ],
  4: [
    { f: 239, s: H(239, [XR + 2.9, 2.2, 6.2], [XR + 0.68, 1.3, -0.7], 46, 0.002, -0.03) },
    { f: 241, dur: 36, s: H(241, [XR - 0.2, 1.8, 6.2], [XR + 0.58, 1.35, -0.6], 46, 0.0022) },   // orbit the winch
    { f: 280, dur: 26, s: H(280, [XR - 1.0, 2.75, 5.0], [XR - 0.2, 0.7, 0.9], 42, 0.0024, 0.05) }, // tilt down the plan
  ],
  5: [
    { f: 310, s: H(310, [XL + 0.6, 1.9, 6.4], [XL - 1.2, 1.5, 0], 44, 0.002) },
    { f: 312, dur: 34, s: H(312, [XL - 1.75, 1.65, 4.75], [XL - 2.12, 1.42, 0.2], 44, 0.0026, 0.02) },  // Caretaker
    { f: 388, dur: 26, s: H(388, [XL - 0.3, 2.6, 4.2], [XL - 0.16, 2.82, 0], 42, 0.0028, -0.05) },          // tilt up: the dial
    { f: 438, dur: 32, s: H(438, [XL + 0.8, 2.25, 4.8], [XL + 2.0, 1.42, 0.2], 44, 0.0016, 0.02) },
    { f: 470, dur: 40, s: H(470, [XL + 1.6, 2.2, 4.7], [XL + 2.6, 1.45, 0.2], 44, 0.0016) },         // along the mirrors
    { f: 500, dur: 24, s: H(500, [XL, 2.05, 8.3], [XL, 1.5, 0], 54, 0.0024) },                      // nobody gets in
  ],
  6: [
    { f: 545, s: H(545, [XB + 0.25, 1.75, 2.0], [XB + 0.42, 1.12, 0], 46, 0.0024, -0.03) },
    { f: 570, dur: 32, s: H(570, [XB + 0.75, 1.62, 1.75], [XB + 0.43, 1.1, 0.02], 50, 0.0028, 0.04) },
    { f: 602, dur: 16, s: H(602, [XB + 0.35, 1.85, 2.3], [XB + 0.3, 1.05, 0], 42, 0.002) },
  ],
  7: [
    { f: 618, s: (f) => ({ pos: [XF - 3.0 + 0.012 * (f - 618), 1.0, 4.6], look: [XF - 2.9 + 0.02 * (f - 618), 1.0, 0.8], fov: 42 }) },
    { f: 620, dur: 20, s: (f) => { const x = chairAt(f).x, k = 0.002 * (f - 624); return { pos: [x + 0.5, 1.1, 5.2 - k * 4], look: [x + 0.12, 1.05, 0.8], fov: 42 }; } },              // roll along with her
    { f: 662, dur: 34, s: H(662, [XF + 0.62, 2.55, 2.75], [XF, 0.85, -0.75], 41, 0.0024, 0.03) },      // up and over: roof off
    { f: 706, dur: 30, s: H(706, [XF - 0.5, 2.5, 2.35], [XF, 0.85, -0.75], 41, 0.0026, -0.05) },
  ],
  8: [
    { f: 753, s: H(753, [XF + 0.7, 1.5, 5.2], [XF, 1.12, 0], 42, 0.003) },
    { f: 762, dur: 34, s: H(762, [XF + 0.62, 1.75, 2.7], [XF, 1.2, -1.0], 42, 0.0022) },                // in behind her
    { f: 822, dur: 34, s: H(822, [XF + 0.42, 1.95, 1.9], [XF - 0.03, 1.36, -1.55], 27, 0.0012, 0.02) },     // into the mirror
    { f: 862, dur: 40, s: H(862, [XF - 0.3, 2.1, 5.2], [XF + 0.05, 1.0, 0.6], 42, 0.002) },
  ],
  9: [
    { f: 899, s: H(899, [XN + 0.5, 1.9, 3.9], [XN, 1.75, -1.6], 40, 0.003) },
    { f: 903, dur: 34, s: H(903, [XN - 0.55, 1.85, 5.4], [XN, 1.42, -1.0], 44, 0.002, 0.03) },
  ],
  10: [
    { f: 941, s: H(941, [0.5, 1.7, 5.6], [0, 1.3, 0], 42, 0.002) },
    { f: 950, dur: 40, s: H(950, [-0.22, 2.2, 3.95], [-0.02, 1.2, -0.3], 43, 0.0022) },
    { f: 1010, dur: 26, s: H(1010, [-0.1, 2.0, 3.75], [0, 1.28, 0.5], 42, 0.003) },
  ],
};
const KICKS: [number, number][] = [[337, 0.6], [347, 0.9], [716, 0.7], [736, 0.6], [616, 1.3], [62, 0.4]];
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
  { f: 0, cInf: 0 },
  { f: 54, dur: 16, cInf: 12, focus: [-0.3, 1.4, 0] },
  { f: 86, cInf: 0 },
  { f: 164, dur: 24, cInf: 9, focus: [XC, 7.3, -3.4] },
  { f: 204, cInf: 10, focus: [XL, 1.5, 1.0] },
  { f: 243, cInf: 0 },
  { f: 284, dur: 20, cInf: 10, focus: [XR - 0.4, 1.2, 0] },
  { f: 314, cInf: 0 },
  { f: 392, dur: 20, cInf: 10, focus: [XL, 2.75, 0] },
  { f: 436, dur: 20, cInf: 0 },
  { f: 549, cInf: 14, focus: [XB + 0.42, 1.1, 0.1] },
  { f: 622, cInf: 0 },
  { f: 760, cInf: 0 },
  { f: 903, cInf: 8, focus: [XN, 1.2, 0.4] },
  { f: 945, cInf: 0 },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)], k = d.dur ? smooth((f - d.f) / d.dur) : 1;
  const fo = d.focus && p.focus ? lerp3(p.focus, d.focus, k) : d.focus ?? p.focus;
  return { cInf: lerp(p.cInf, d.cInf, k), focus: d.cInf > 0 || k < 1 ? fo : undefined };
};

