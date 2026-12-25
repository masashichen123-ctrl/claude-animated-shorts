// "Why do coins have ridges?" (30 fps, timed to videos/coins/voice/words.json through cues.ts)
// Camera rules: no cuts inside a place, only smootherstep glides between beats; 6-8 f crossfades between places; every hold
// creeps in; small tilts on dramatic beats; 7 f flip-shakes on impacts. The last frames fade into the first one (loop).
import { C, TOTAL } from "./cues";
export { C, TOTAL };
export const FPS = 30;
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
export type SetName = "street" | "shop" | "mint" | "london";
export const SET_X: Record<SetName, number> = { street: 0, shop: 400, mint: 800, london: 1200 };
export type Light = "day" | "golden" | "box" | "night";
export type ShotDef = { id: number; a: number; b: number; light: Light; set: SetName };
const A2 = C.old - 6, A3 = C.mint - 9, A4 = C.england - 8, A5 = C.but - 6, A6 = TOTAL - 5;
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: A2, light: "day", set: "street" },
  { id: 2, a: A2, b: A3, light: "night", set: "shop" },
  { id: 3, a: A3, b: A4, light: "box", set: "mint" },
  { id: 4, a: A4, b: A5, light: "night", set: "london" },
  { id: 5, a: A5, b: A6, light: "day", set: "street" },
  { id: 6, a: A6, b: TOTAL, light: "day", set: "street" }, // = frame 0, held: the loop
];
export const XFADE: Record<number, number> = { 2: 8, 3: 8, 4: 8, 5: 8, 6: 8 };
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- motion shared by the 3D props and the cast ----------------
/** coin radius and half thickness at scale 1; US quarter ridges (exactly 119) and the coarser old ones */
export const CR = 0.5, CT = 0.055, N119 = 119, NOLD = 60;
/** pose of a coin: centre, tilt (0 = flat, PI/2 = standing upright, face to +z), yaw, spin about its own axis, scale */
export type CoinPose = { p: V3; tilt: number; yaw: number; spin: number; s: number };
const UP = Math.PI / 2, RAD = Math.PI / 180;
export const XP = SET_X.shop, XM = SET_X.mint, XL = SET_X.london;
export const A2F = A2, A3F = A3, A4F = A4, A5F = A5;
/** street: the big quarter beside its owner, and the penny further along */
export const QP: V3 = [0.55, CR, -0.5], PENNY: V3 = [-2.62, CR * 0.785, -0.5];
export const YAW0 = 0.95;
export const quarter = (id: number, f: number): CoinPose => {
  if (id !== 5) return { p: QP, tilt: UP, yaw: YAW0 + 2 * Math.PI * glide((f - 10) / 44), spin: 0, s: 1 };
  return { p: QP, tilt: UP, yaw: lerp(YAW0 - 0.75, 1.32, glide((f - C.quarters) / 28)), spin: 0, s: 1 };
};
/** the finger that counts: a point on the quarter's rim, going down ridge by ridge */
export const COUNT0 = C.but2 + 6;
export const fingerAt = (f: number): V3 => {
  const c = quarter(5, f), n = Math.max(0, (f - C.all) / 5), step = Math.floor(n) + seg(n - Math.floor(n), 0, 0.5), a = (6 + 5 * Math.min(12, step)) * RAD, lift = 0.02 * Math.sin(Math.PI * Math.min(1, (n % 1) * 2)) * (f > C.all && step < 12 ? 1 : 0);
  const R = CR + 0.03 + lift; return [c.p[0] - Math.cos(c.yaw) * Math.sin(a) * R, c.p[1] + Math.cos(a) * R, c.p[2] + Math.sin(c.yaw) * Math.sin(a) * R];
};
/** workshop: bench top, the coin being shaved, the file, the bowl */
export const TOPS = 0.78, SS = 0.55, WX = 0.38, BOWL: V3 = [XP + WX, TOPS, 0.2];
const lin = (f: number, a: number, b: number) => clamp01((f - a) / (b - a));
export const SMALL = 0.86; // what is left of the radius
const T3 = [C.shave2 - 2, C.shave2 + 13, C.shave2 + 28]; // three quick ones
export const shopCoin = (f: number): CoinPose & { on: boolean } => {
  const S = (k: number) => SS * lerp(1, SMALL, k), at = (x: number, k: number, spin: number, y = 0): CoinPose & { on: boolean } => ({ p: [XP + x, TOPS + 0.03 + CR * S(k) + y, -0.08], tilt: UP, yaw: 0, spin, s: S(k), on: true });
  if (f < C.kept + 14) { const k = lin(f, C.shaved - 2, C.edge + 8), g = glide((f - C.spent + 2) / 20); return at(WX + (1.0 - WX) * g, k, 5.5 * k - ((1.0 - WX) * g) / (CR * S(1)), -0.028 * seg(g, 0, 0.25)); }
  for (const t of T3) if (f >= t && f < t + 15) { const u = f - t, a = seg(u, 0, 4), k = lin(u, 4, 11), b = clamp01((u - 11) / 4) ** 1.5, x = lerp(-1.1, WX, a) + 1.5 * b; return at(x, k, 3 * k - (x - WX) / (CR * SS)); }
  return { ...at(1.0, 1, 0.3, -0.028), on: f > C.whole + 12 };
};
/** the file in the workshop: 0 = lying on the bench, 1 = on the coin; handle end = hand */
export const shopFile = (f: number) => {
  const k = Math.max(seg(f, C.shaved - 14, C.shaved - 4) * (1 - seg(f, C.edge + 6, C.edge + 14)), seg(f, T3[0] - 8, T3[0]) * (1 - seg(f, T3[2] + 12, T3[2] + 20)));
  const c = shopCoin(f), near = Math.abs(c.p[0] - XP - WX) < 0.05 && c.on, top = near ? c.p[1] + CR * c.s : TOPS + 0.03 + 2 * CR * SS;
  const rub = 0.075 * Math.sin(f * 1.35) * (k > 0.98 ? 1 : 0);
  return { k, p: [lerp(XP - 0.42, XP + WX - 0.02 + rub, k), lerp(TOPS + 0.016, top + 0.016, k), lerp(0.14, -0.08, k)] as V3 };
};
export const heapAt = (f: number) => 0.4 * lin(f, C.shaved, C.edge + 8) + 0.6 * lin(f, T3[0] + 4, T3[2] + 11);
export const LUMP = C.whole - 1;
/** mint: the coin turns between two toothed bars (half a turn ridges the whole edge), then rolls out to the left */
export const TOPM = 0.62, SM = 0.46, MR = CR * SM, BAR = 0.06, MY = TOPM + BAR + MR, OUTX = -0.34;
export const PR0 = C.pressed - 4, PR1 = C.around + 4, OUT0 = PR1 + 1;
export const mintTurn = (f: number) => Math.PI * lerp(lin(f, PR0, PR1), glide(lin(f, PR0, PR1)), 0.5);
export const mintCoin = (f: number): CoinPose => { const o = OUTX * glide((f - OUT0) / 18), rub = f > C.shave3 && f < C.gone ? 0.5 * lin(f, C.shave3 + 6, C.gone - 4) - 0.25 : f >= C.gone ? 0.25 * (1 - seg(f, C.gone, C.gone + 8)) : -0.25 * seg(f, C.shave3 - 6, C.shave3);
  return { p: [XM + o, MY, 0], tilt: UP, yaw: 0, spin: -mintTurn(f) - o / MR + rub, s: SM }; };
const mod = (x: number, m: number) => ((x % m) + m) % m;
/** is the ridge at angle a (radians round the coin) there at frame f? */
export const GAP = 50 * RAD;
export const mintRidge = (a: number, f: number) => {
  const th = mintTurn(f); if (mod(Math.PI - a + th, Math.PI) > th + 1e-4) return false;
  const g = GAP * lin(f, C.shave3 + 4, C.gone - 4), mid = Math.PI - (-Math.PI - OUTX / MR), d = mod(a - mid + Math.PI, 2 * Math.PI) - Math.PI;
  return g <= 0 || Math.abs(d) > g;
};
export const mintFile = (f: number) => {
  const k = seg(f, C.shave3 - 4, C.shave3 + 4) * (1 - seg(f, C.gone - 2, C.gone + 8)), rub = 0.07 * Math.sin(f * 1.35) * (k > 0.98 ? 1 : 0);
  return { k, on: f > C.shave3 - 5, p: [lerp(XM - 0.95, XM + OUTX - 0.02 + rub, k), lerp(TOPM + 0.016, MY + MR + 0.012, k), lerp(0.2, 0, k)] as V3 };
};
/** crank angle: the gear rolls on the upper bar */
export const crankAt = (f: number) => (mintTurn(f) * MR) / 0.11;
export const GEAR: V3 = [XM + 0.7, MY + MR + BAR + 0.13, 0];
/** London: the chase, then the apple */
export const XN = XL + 1.6, VRUN = 2.7, HIT = C.gravity + 5, NSTOP = A4 - 4 + ((5.15 / VRUN) * FPS);
export const thiefX = (f: number) => XL - 2.15 + (VRUN * (f - A4 + 4)) / FPS;
export const newtonX = (f: number) => Math.min(XN, XL - 3.55 + (VRUN * (f - A4 + 4)) / FPS);
export const apple = (f: number): { p: V3; r: number } => {
  const y0 = 2.44, yh = 1.79, t = (f - HIT) / FPS, g = 9.8, x = XN + 0.03, z = -0.8;
  if (t < 0) { const u = Math.max(0, t + Math.sqrt((2 * (y0 - yh)) / g)); return { p: [x, y0 - 0.5 * g * u * u, z], r: 0 }; }
  const v = 2.3, tb = (v + Math.sqrt(v * v + 2 * g * (yh - 0.09))) / g; // up off the head, then to the ground
  if (t < tb) return { p: [x + 0.62 * t, yh + v * t - 0.5 * g * t * t, z + 0.75 * t], r: 6 * t };
  const w = t - tb, tb2 = 0.36, h = w < tb2 ? 1.75 * w - 0.5 * 9.72 * w * w : 0, s = 0.62 * tb + 0.3 * (1 - Math.exp(-w * 3)); return { p: [x + s, 0.09 + Math.max(0, h), z + 0.75 * tb], r: 6 * tb + 3 * (1 - Math.exp(-w * 3)) };
};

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
const R0: Shot = { pos: [0.5, 1.5, 3.7], look: [0.22, 0.9, -0.4], fov: 42, roll: 0 };
const CAMS: Record<number, Key[]> = {
  1: [
    { f: 0, s: H(0, R0.pos, R0.look, 42, 0.004) },
    { f: 8, dur: 30, s: H(8, [0.95, 1.3, 2.65], [0.26, 1.0, -0.5], 42, 0.0012, 0.03) },                 // in to the ridges
    { f: C.grip - 8, dur: 28, s: H(C.grip, [-0.05, 1.7, 3.5], [0.24, 0.9, -0.5], 42, 0.0015, -0.03) },
    { f: C.they - 6, dur: 32, s: H(C.they, [0.75, 1.5, 4.7], [0.56, 0.95, -0.5], 44, 0.0015) },              // room for the thief
  ],
  2: [
    { f: A2 - 6, s: H(A2 - 6, [XP + 0.15, 1.75, 4.3], [XP + 0.2, 1.2, -0.4], 42, 0.002) },
    { f: A2, dur: 34, s: H(A2, [XP + 0.55, 1.5, 3.2], [XP + 0.17, 1.17, -0.2], 42, 0.001, 0.02) },
    { f: C.shaved - 10, dur: 30, s: H(C.shaved, [XP + 0.85, 1.6, 2.65], [XP + 0.18, 1.17, -0.2], 42, 0.0012, 0.03) },
    { f: C.spent - 12, dur: 26, s: H(C.spent, [XP + 0.72, 1.55, 4.7], [XP + 0.66, 1.12, -0.3], 42, 0.0012) },   // along with the rolling coin
    { f: C.kept - 6, dur: 26, s: H(C.kept, [XP + 0.35, 1.85, 2.75], [XP + 0.2, 1.12, -0.1], 42, 0.001, -0.03) },
    { f: C.who - 8, dur: 30, s: H(C.who, [XP + 0.95, 1.45, 4.1], [XP + 0.92, 1.12, -0.3], 42, 0.0012, 0.02) },
  ],
  3: [
    { f: A3 - 6, s: H(A3 - 6, [XM + 0.5, 1.7, 5.0], [XM + 0.68, 1.15, -0.5], 44, 0.002) },
    { f: C.clever, dur: 28, s: H(C.pressed, [XM + 0.45, 1.35, 3.7], [XM + 0.68, 1.05, -0.4], 46, 0.001, 0.03) },
    { f: C.pressed + 8, dur: 26, s: H(C.pressed, [XM - 0.15, 1.2, 1.95], [XM + 0.02, 0.95, 0], 42, 0.001, -0.02) },       // close: the teeth press the ridges in
    { f: C.around + 3, dur: 26, s: H(C.around, [XM - 0.1, 1.35, 3.0], [XM - 0.42, 1.0, -0.3], 44, 0.001, -0.02) },   // back along the rail to the thief
    { f: C.gone + 8, dur: 24, s: H(C.gone, [XM + 0.2, 1.5, 5.4], [XM + 0.22, 1.08, -0.4], 46, 0.0015, 0.03) },
  ],
  4: [
    { f: A4 - 6, s: (f) => ({ pos: [Math.min(XN - 0.5, thiefX(f) - 0.5), 1.25, 4.8], look: [Math.min(XN - 0.35, thiefX(f) - 0.65), 1.05, -0.9], fov: 44, roll: 0.03 }) }, // runs alongside
    { f: C.crooks - 4, dur: 34, s: H(C.crooks, [XN + 0.35, 1.45, 3.1], [XN + 0.08, 1.32, -0.8], 42, 0.0012, -0.02) },
    { f: C.gravity - 12, dur: 26, s: H(C.gravity, [XN - 0.25, 1.25, 3.2], [XN + 0.12, 1.4, -0.8], 44, 0.0015, 0.03) },
  ],
  5: [
    { f: A5 - 6, s: H(A5 - 6, [-2.4, 1.55, 3.9], [-2.9, 0.93, -0.5], 42, 0.0025) },
    { f: C.smooth - 2, dur: 26, s: H(C.smooth, [-2.2, 1.35, 3.1], [-2.93, 0.93, -0.5], 42, 0.0012, 0.02) },
    { f: C.today - 8, dur: 36, s: H(C.today, [0.05, 1.45, 3.7], [0.24, 0.92, -0.5], 42, 0.0015, -0.02) },      // back along the street
    { f: C.no - 12, dur: 28, s: H(C.no, [0.75, 1.4, 2.7], [0.24, 0.95, -0.5], 42, 0.001, 0.03) },
    { f: C.all - 8, dur: 34, s: H(C.all, [0.1, 1.45, 2.55], [0.24, 0.95, -0.5], 42, 0.001) },
    { f: C.go - 6, dur: 28, s: H(C.go, [0.42, 1.45, 3.4], [0.22, 0.92, -0.45], 42, 0.002) },
  ],
  6: [{ f: 0, s: () => R0 }],
};
const KICKS: [number, number][] = [[C.nope, 0.7], [LUMP, 0.8], [C.busted, 1.2], [HIT, 1.3]];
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
  { f: 0, cInf: 9, focus: [0.3, 1.0, -0.6] },
  { f: A2, cInf: 9, focus: [XP + 0.2, 1.2, -0.3] },
  { f: A3, cInf: 7, focus: [XM + 0.2, 1.1, -0.3] },
  { f: A4, cInf: 0 },
  { f: C.crooks, dur: 24, cInf: 8, focus: [XN, 1.4, -0.9] },
  { f: A5, cInf: 9, focus: [-2.9, 1.0, -0.6] },
  { f: C.today, dur: 24, cInf: 9, focus: [0.3, 1.0, -0.6] },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)], k = d.dur ? smooth((f - d.f) / d.dur) : 1;
  const fo = d.focus && p.focus && d.dur ? lerp3(p.focus, d.focus, k) : d.focus ?? p.focus;
  return { cInf: lerp(p.cInf, d.cInf, k), focus: d.cInf > 0 || k < 1 ? fo : undefined };
};

