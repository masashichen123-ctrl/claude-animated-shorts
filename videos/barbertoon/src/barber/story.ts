// "Why barber poles are red and white" in the flat-characters-in-a-3D-toon-world style.
// Timeline: shots timed to the voice (videos/barberpole/voice/words.json, frames at 30 fps), the camera grammar of the
// look study (smootherstep glides 18-40 f, creeping push-ins on every hold, hard cuts on big reframes, flip kicks).
export const FPS = 30;
export const TOTAL = 1041;
export const D0 = 0; // ground height (build.ts houses default to y = D0)
export type V3 = [number, number, number];

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const easeOut = (u: number) => 1 - (1 - clamp01(u)) ** 4;

// word cues (frames): every reaction lands 0-3 f before its word
export const K = {
  why: 0, because: 83, surgeon: 130, middle: 155, barbers: 182, cut: 204, pulled: 230, teeth: 238, did: 260, blood: 266,
  patient: 290, squeezed: 299, wooden: 318, veins: 352, bulge: 389, after: 409, bandages: 436, hung: 473, pole: 506, dry: 521,
  wind: 539, twisted: 546, spiral: 578, red: 598, spinning: 636, became: 663, sign: 679, y1745: 713, english: 753, split: 769,
  surgeons: 789, but: 807, kept: 815, america: 833, blue: 865, added: 873, some: 891, flag: 911, so: 929, next: 931, see: 952,
  spin2: 965, remember: 983, its: 1001, bandage: 1007,
};

// ---------------- sets (one world, four places far apart) ----------------
export type SetName = "shop" | "med" | "geo" | "us";
export const SET_X: Record<SetName, number> = { shop: 0, med: 120, geo: 240, us: 360 };
/** shop interior: chair, patient, barber (all relative to the shop origin) */
export const CHAIR: V3 = [0, 0, -0.55];
export const STAFF: V3 = [0.62, 0, -0.4];
/** medieval street pole (bandages) */
export const MPOLE: V3 = [SET_X.med + 1.55, 0, -3.25];
export const MPOLE_H = 2.7;
/** 1745 pole */
export const GPOLE: V3 = [SET_X.geo + 0.9, 0, -3.25];
/** American wall pole: centre of the glass cylinder */
export const UPOLE: V3 = [SET_X.us + 0.95, 1.95, -3.62];
export const UFLAG: V3 = [SET_X.us - 1.9, 3.55, -3.8];

// ---------------- shots ----------------
export type Light = "day" | "golden" | "interior";
export type ShotDef = { id: number; a: number; b: number; light: Light; set: SetName };
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: 83, light: "day", set: "us" },
  { id: 2, a: 83, b: 290, light: "interior", set: "shop" },
  { id: 3, a: 290, b: 409, light: "interior", set: "shop" },
  { id: 4, a: 409, b: 713, light: "day", set: "med" },
  { id: 5, a: 713, b: 833, light: "golden", set: "geo" },
  { id: 6, a: 833, b: TOTAL, light: "day", set: "us" },
];
/** crossfades (frames) at place/time changes; a white 4-frame flash after the hook */
export const XFADE: Record<number, number> = { 4: 8, 5: 8, 6: 8 };
export const FLASH_AT = 83;

export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- camera ----------------
export type Cam = { pos: V3; look: V3; fov: number; roll: number };
type Shot = Partial<Cam> & { pos: V3; look: V3 };
type Key = { f: number; dur?: number; cut?: boolean; s: (f: number) => Shot };
export const glide = (u: number) => { const x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10); };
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
const pushK = (f: number, f0: number, rate: number, punch = 0, n = 35) => {
  const x = Math.max(0, f - f0);
  let s = rate * x;
  if (punch > rate) for (let i = 0; i < Math.min(x, n); i++) s += (punch - rate) * Math.max(0, Math.min(1, (i + 0.5) / 8, (n - i - 0.5) / 8));
  return Math.exp(-s);
};
const dolly = (pos: V3, look: V3, k: number, rest: Partial<Cam> = {}): Shot =>
  ({ pos: [look[0] + (pos[0] - look[0]) * k, look[1] + (pos[1] - look[1]) * k, look[2] + (pos[2] - look[2]) * k], look, ...rest });
const rolled = (s: (f: number) => Shot, roll: number) => (f: number): Shot => ({ ...s(f), roll });

const XU = SET_X.us, XM = SET_X.med, XG = SET_X.geo;
// shot 1 (hook): low on the customer staring up at the spinning pole, push in; punch on "stripes"
const S1a = (f: number) => dolly([XU + 0.15, 1.2, 1.9], [XU + 0.45, 1.75, -3.0], pushK(f, 0, 0.0025, 0.005, 30), { fov: 42, roll: -0.03 });
// shot 2 (shop): wide room as the barber walks in -> two-shot for the haircut -> closer for teeth -> bloodletting
const S2a = (f: number) => dolly([0.55, 1.75, 4.6], [-0.1, 1.15, -1.0], pushK(f, 83, 0.0018), { fov: 44 });
const S2b = (f: number) => dolly([-0.35, 1.5, 2.75], [-0.28, 1.22, -0.6], pushK(f, 182, 0.0025), { fov: 40, roll: 0.03 });
const S2c = (f: number) => dolly([-0.4, 1.42, 2.3], [-0.38, 1.25, -0.5], pushK(f, 227, 0.002, 0.006, 26), { fov: 42, roll: -0.035 });
const S2d = (f: number) => dolly([0.25, 1.5, 2.6], [0.0, 1.0, -0.6], pushK(f, 258, 0.0025), { fov: 40, roll: 0.02 });
// shot 3: the patient's arm on the staff; closer on "bulge"
const S3a = (f: number) => dolly([0.75, 1.32, 2.45], [0.3, 1.08, -0.5], pushK(f, 290, 0.0025), { fov: 42, roll: -0.03 });
const S3b = (f: number) => dolly([0.62, 1.25, 1.75], [0.32, 1.1, -0.45], pushK(f, 383, 0.002, 0.007, 22), { fov: 38, roll: 0.04 });
// shot 4: medieval street wide -> MS at the pole ("hung") -> wind wide -> pole close-up spinning -> pull back to the shop sign
const S4a = (f: number) => dolly([XM + 4.2, 1.9, 7.0], [XM + 0.6, 1.5, -3.0], pushK(f, 405, 0.0016), { fov: 46 });
const S4b = (f: number) => dolly([XM + 2.6, 1.55, 1.6], [XM + 1.2, 1.55, -3.2], pushK(f, 470, 0.002), { fov: 40, roll: 0.03 });
const S4c = (f: number) => dolly([XM + 3.4, 1.8, 2.9], [XM + 1.45, 1.7, -3.2], pushK(f, 533, 0.0022, 0.005, 30), { fov: 42, roll: -0.04 });
const S4d = (f: number) => dolly([XM + 2.05, 1.85, -1.55], [XM + 1.55, 1.8, -3.25], pushK(f, 624, 0.002, 0.006, 26), { fov: 38 });
const S4e = (f: number) => dolly([XM + 1.6, 2.3, 5.2], [XM + 0.7, 2.2, -3.2], pushK(f, 660, 0.002), { fov: 44, roll: 0.02 });
// shot 5 (1745, golden): wide two-shot at the pole, they split, the barber comes back and hugs it
const S5a = (f: number) => dolly([XG + 0.6, 1.7, 5.2], [XG + 0.6, 1.4, -3.0], pushK(f, 709, 0.002), { fov: 44 });
const S5b = (f: number) => dolly([XG + 1.0, 1.6, 6.8], [XG + 0.6, 1.3, -3.0], pushK(f, 766, 0.0015), { fov: 46 });
const S5c = (f: number) => dolly([XG + 1.6, 1.5, 1.6], [XG + 0.75, 1.45, -3.1], pushK(f, 805, 0.003, 0.006, 24), { fov: 40, roll: -0.04 });
// shot 6 (America): wide storefront -> pole close-up (blue added) -> flag -> customer walks up -> close on him -> grimace
const S6a = (f: number) => dolly([XU + 2.2, 1.8, 6.4], [XU - 0.2, 2.0, -3.6], pushK(f, 829, 0.0018), { fov: 46 });
const S6b = (f: number) => dolly([XU + 1.55, 1.95, -1.35], [XU + 0.95, 1.95, -3.62], pushK(f, 860, 0.0022, 0.006, 26), { fov: 38, roll: 0.03 });
const S6c = (f: number) => dolly([XU - 0.45, 2.5, 3.9], [XU - 0.45, 2.55, -3.7], pushK(f, 889, 0.0018), { fov: 52, roll: -0.03 });
const S6d = (f: number) => dolly([XU + 2.6, 1.6, 4.4], [XU + 0.5, 1.5, -3.0], pushK(f, 925, 0.0018), { fov: 44 });
const S6e = (f: number) => dolly([XU + 0.95, 1.85, -1.4], [XU + 0.95, 1.95, -3.62], pushK(f, 961, 0.003), { fov: 38, roll: -0.03 });
const S6f = (f: number) => dolly([XU + 0.75, 1.7, 0.55], [XU + 0.45, 1.8, -2.9], pushK(f, 980, 0.0025, 0.007, 30), { fov: 42, roll: 0.03 });

const CAMS: Record<number, Key[]> = {
  1: [{ f: 0, s: S1a }],
  2: [
    { f: 83, s: S2a },
    { f: 182, cut: true, s: S2b }, // cut on "barbers didn't just cut hair"
    { f: 227, cut: true, s: S2c }, // cut on "pulled teeth"
    { f: 258, dur: 22, s: S2d },   // glide out for "bloodletting"
  ],
  3: [
    { f: 290, s: S3a },
    { f: 383, dur: 20, s: S3b },   // in on "bulge"
  ],
  4: [
    { f: 405, s: S4a },
    { f: 470, cut: true, s: S4b }, // cut on "hung"
    { f: 533, cut: true, s: S4c }, // cut on "The wind"
    { f: 624, cut: true, s: S4d }, // cut on "and that spinning spiral"
    { f: 660, dur: 34, s: S4e },   // pull back to the shop on "became the sign"
  ],
  5: [
    { f: 709, s: S5a },
    { f: 766, dur: 24, s: S5b },   // ease back on "split"
    { f: 805, cut: true, s: S5c }, // cut on "but they kept the pole"
  ],
  6: [
    { f: 829, s: S6a },
    { f: 860, cut: true, s: S6b }, // cut to the pole on "blue"
    { f: 889, dur: 26, s: S6c },   // pull back: pole, flag and barber
    { f: 925, cut: true, s: S6d }, // cut on "So next time"
    { f: 961, cut: true, s: S6e }, // cut on "spinning"
    { f: 980, cut: true, s: S6f }, // cut on "remember"
    { f: 998, dur: 20, s: rolled(S6f, -0.04) }, // roll on "it's a bandage"
  ],
};

// impact kicks: flip sign every frame, decay over 7 f
const KICKS: [number, number][] = [[K.teeth + 2, 1], [K.bulge, 0.6], [K.spinning - 9, 0.5], [K.blue - 8, 0.6], [K.bandage, 0.8]];
export const kickAt = (f: number) => {
  let a = 0;
  for (const [f0, g] of KICKS) { const n = Math.floor(f - f0); if (n >= 0 && n < 7) a += g * (n % 2 ? -1 : 1) * (1 - n / 7) ** 1.5; }
  return a;
};
export const camAt = (id: number, f: number): Cam => {
  const c = run(CAMS[id], f), a = kickAt(f);
  if (!a) return c;
  const d: V3 = [c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]];
  const L = Math.hypot(...d), h = Math.hypot(d[0], d[2]) || 1;
  const m = (3 / 640) * Math.tan((c.fov * Math.PI) / 360) * L * a;
  return { ...c, look: [c.look[0] - (d[2] / h) * m, c.look[1] + 0.6 * m, c.look[2] + (d[0] / h) * m], roll: c.roll + a * 0.004 };
};

// ---------------- lens ----------------
export type Dof = { f: number; dur?: number; cInf: number; focus?: (f: number) => V3 };
export const DOF: Dof[] = [
  { f: 0, cInf: 13, focus: () => [XU + 0.25, 1.6, -2.6] },        // hook: customer's face sharp, street soft
  { f: 83, cInf: 0 },                                              // shop wide
  { f: 182, cInf: 10, focus: () => [-0.1, 1.3, -0.5] },            // haircut two-shot
  { f: 227, cInf: 11, focus: () => [-0.25, 1.25, -0.4] },           // teeth
  { f: 258, dur: 22, cInf: 10, focus: () => [0.0, 1.2, -0.5] },    // bloodletting
  { f: 290, cInf: 11, focus: () => [0.15, 1.25, -0.5] }, // the hand on the staff
  { f: 409, cInf: 0 },                                             // medieval street wide
  { f: 470, cInf: 10, focus: () => [XM + 1.3, 1.6, -3.2] },        // barber at the pole
  { f: 533, cInf: 6 },                                             // wind
  { f: 624, cInf: 13, focus: () => [MPOLE[0], 1.8, MPOLE[2]] },    // spinning spiral close-up
  { f: 660, dur: 34, cInf: 0 },                                    // pull back to the sign
  { f: 713, cInf: 5 },                                             // golden 1745
  { f: 805, cInf: 11, focus: () => [XG + 0.7, 1.5, -3.15] },       // the hug
  { f: 833, cInf: 0 },                                             // America wide
  { f: 860, cInf: 12, focus: () => [UPOLE[0], UPOLE[1], UPOLE[2]] }, // pole close-up
  { f: 889, dur: 26, cInf: 0 },                                    // flag
  { f: 925, cInf: 0 },                                             // customer walks up
  { f: 961, cInf: 12, focus: () => [UPOLE[0], UPOLE[1], UPOLE[2]] },
  { f: 980, cInf: 11, focus: () => [XU + 0.05, 1.6, -2.75] },       // the grimace
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)];
  const k = d.dur ? Math.min(1, (f - d.f) / d.dur) : 1;
  return { cInf: p.cInf + (d.cInf - p.cInf) * k, focus: d.focus };
};
