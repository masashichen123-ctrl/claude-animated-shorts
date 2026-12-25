// "Why do we eat popcorn at the movies?" (30 fps, timed to videos/popcorn/voice/words.json through cues.ts)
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
export type SetName = "cinema" | "palace" | "street" | "lobby";
export const SET_X: Record<SetName, number> = { cinema: 0, palace: 400, street: 800, lobby: 1200 };
export type Light = "day" | "golden" | "box" | "night";
export type ShotDef = { id: number; a: number; b: number; light: Light; set: SetName };
const A2 = C.early - 5, A3 = C.but - 4, A4 = C.then - 5, A5 = C.and2 - 5, A6 = C.first - 5, A7 = C.so3 - 5, A8 = TOTAL - 5;
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: A2, light: "box", set: "cinema" },
  { id: 2, a: A2, b: A3, light: "box", set: "palace" },
  { id: 3, a: A3, b: A4, light: "day", set: "street" },
  { id: 4, a: A4, b: A5, light: "box", set: "palace" },
  { id: 5, a: A5, b: A6, light: "night", set: "street" },
  { id: 6, a: A6, b: A7, light: "box", set: "lobby" },
  { id: 7, a: A7, b: A8, light: "box", set: "cinema" },
  { id: 8, a: A8, b: TOTAL, light: "box", set: "cinema" }, // = frame 0, held: the loop
];
export const XFADE: Record<number, number> = { 2: 8, 3: 8, 4: 8, 5: 8, 6: 8, 7: 8, 8: 8 };
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- motion shared by the 3D props and the cast ----------------
export const XP = SET_X.palace, XS = SET_X.street, XL = SET_X.lobby;
export const A2F = A2, A3F = A3, A4F = A4, A5F = A5, A6F = A6, A7F = A7;
const mixV = (a: V3, b: V3, k: number): V3 => lerp3(a, b, k);
/** a hand that feeds a mouth: from the food to the mouth and back, one bite every `n` frames */
export const feed = (f: number, food: V3, mouth: V3, n = 30, o = 0): V3 => { const u = (((f + o) % n) + n) % n / n, k = u < 0.3 ? smooth(u / 0.3) : u < 0.55 ? 1 : u < 0.8 ? 1 - smooth((u - 0.55) / 0.25) : 0; const p = mixV(food, mouth, k); p[2] += 0.12 * Math.sin(Math.PI * k); return p; };
export const biting = (f: number, n = 30, o = 0) => { const u = (((f + o) % n) + n) % n / n; return u > 0.28 && u < 0.6; };
// ---- the cinema: two friends and one giant bucket ----
export const AX = -0.38, BX = 0.42, SEATZ = 0;
export const bucket = (f: number, id: number): V3 => { const k = id === 7 ? seg(f, C.pas - 2, C.corn + 14) : 0; return [lerp(AX + 0.02, BX - 0.02, k), 0.42 + 0.2 * Math.sin(Math.PI * k) + (id === 7 ? 0.05 * Math.max(0, Math.sin((f - C.save) * 0.5)) * (f > C.save && f < C.pas - 4 ? 1 : 0) : 0), 0.3]; };
export const BURST = C.lost, BURST7 = C.save;
// ---- the picture palace ----
export const OX = XP - 0.6, OZ = -0.6, QX = XP + 0.6, QZ = -0.6;                       // owner, guest
export const CTX = XP + 3.5, CTOP = 0.86;                                             // coat counter
export const hold = (x: number, z: number): V3 => [x + 0.1, 0.86, z + 0.22];            // a bag held in front of the belly
/** the guest walks over to the coat counter */
export const guestX = (f: number) => lerp(QX, XP + 2.73, smooth(clamp01((f - (C.some - 2)) / (C.leave + 4 - (C.some - 2)))));
export const HANG: V3 = [XP + 4.6, 1.24, -1.72];
/** the guest's bag: in the hand, over the counter, up between the coats */
export const bag2 = (f: number): V3 => {
  const w = hold(guestX(f), QZ), on: V3 = [CTX - 0.02, CTOP, 0.02]; w[0] += 0.12 * seg(f, C.some - 2, C.some + 3);
  const a = seg(f, C.leave + 6, C.leave + 16), b = seg(f, C.leave + 22, C.coats + 6), p = mixV(mixV(w, on, a), HANG, b);
  p[1] += 0.14 * Math.sin(Math.PI * a); return p;
};
// ---- the street ----
export const CART0 = XS - 1.6, CART1 = XS + 1.5;
const cartU = (f: number) => { const u = clamp01((f - (C.follow - 6)) / (C.parked + 8 - (C.follow - 6))); return u < 0.12 ? (u * u) / 0.24 / 0.88 : u > 0.94 ? 1 : (u - 0.06) / 0.88; };
export const cartX = (f: number) => (f >= A5 ? CART1 : lerp(CART0, CART1, clamp01(cartU(f))));
export const STOPF = C.parked + 5;
export const handle = (cx: number): V3 => [cx - 0.72, 0.93, 0.2];
/** the owner comes out of the door with a white flag */
export const ownerS = (f: number): [number, number] => { const k = seg(f, C.whil + 4, C.so2 - 4); return [XS - 0.62 + 0.3 * k, lerp(-2.15, -0.75, k)]; };
export const FLAG = (f: number): V3 => { const [x, z] = ownerS(f), k = seg(f, C.owners, C.gave); return [x - 0.36, lerp(0.7, 1.18, k), z + 0.12]; };
export const CUST = XS + 2.72;
export const bag5 = (f: number): V3 => { const s: V3 = [CART1 + 0.62, 0.93, 0.14], h: V3 = [CUST - 0.18, 0.92, 0.2]; const k = seg(f, C.cost - 6, C.cost + 8), p = mixV(s, h, k); p[1] += 0.12 * Math.sin(Math.PI * k); return p; };
export const coin5 = (f: number): V3 => { const h: V3 = [CUST - 0.2, 1.05, 0.25], s: V3 = [CART1 + 0.5, 0.86, 0.2]; const k = seg(f, C.bag - 4, C.bag + 14), p = mixV(h, s, k); p[1] += 0.3 * Math.sin(Math.PI * k); return p; };
// ---- the lobby ----
export const LC = XL + 0.72, LS = XL + 0.0, LO = XL - 0.85, BM = XL + 3.7, BOX = XL + 2.72;
export const coin6 = (f: number): V3 => { const a: V3 = [LS - 0.2, 1.12, -0.2], b: V3 = [LO + 0.3, 1.1, -0.2]; const k = seg(f, C.rented - 6, C.rented + 10), p = mixV(a, b, k); p[1] += 0.25 * Math.sin(Math.PI * k); return p; };
export const LAND = C.own + 4;
export const bigY = (f: number) => { const u = clamp01((f - (LAND - 12)) / 12); return f < LAND ? 3.4 * (1 - u * u) : 0.1 * Math.max(0, Math.sin(((f - LAND) / 9) * Math.PI)) * (f < LAND + 9 ? 1 : 0); };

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
const R0: Shot = { pos: [0.4, 1.6, 3.9], look: [0.02, 1.06, -0.2], fov: 42, roll: 0 };
const p = (X: number, a: V3): V3 => [X + a[0], a[1], a[2]];
const CAMS: Record<number, Key[]> = {
  1: [
    { f: 0, s: H(0, R0.pos, R0.look, 42, 0.004) },
    { f: 14, dur: 36, s: H(14, [-0.5, 1.75, 3.5], [0.0, 1.05, -0.1], 42, 0.0015, -0.03) },
    { f: C.because - 4, dur: 32, s: H(C.because, [0.25, 1.95, 4.3], [0.0, 1.12, -0.3], 42, 0.002, 0.03) },
  ],
  2: [
    { f: A2 - 6, s: H(A2 - 6, p(XP, [0.9, 2.1, 5.8]), p(XP, [0.0, 1.75, -1.2]), 44, 0.002) },
    { f: C.early + 4, dur: 34, s: H(C.fancy, p(XP, [0.4, 1.7, 4.2]), p(XP, [-0.1, 1.35, -0.8]), 42, 0.0015, 0.02) },
    { f: C.thick - 8, dur: 26, s: H(C.thick, p(XP, [-0.9, 0.95, 3.1]), p(XP, [-0.2, 0.62, -0.5]), 44, 0.0012, -0.04) },       // down to the carpet
    { f: C.silent - 8, dur: 26, s: H(C.silent, p(XP, [0.0, 1.85, 0.6]), p(XP, [0.0, 2.15, -4.2]), 46, 0.003, 0.02) },          // up to the silent film
    { f: C.nocr - 6, dur: 24, s: H(C.nocr, p(XP, [0.35, 1.6, 3.6]), p(XP, [0.05, 1.22, -0.6]), 42, 0.0015, -0.03) },
    { f: C.some - 6, dur: 44, s: H(C.some, p(XP, [3.0, 1.75, 4.6]), p(XP, [3.2, 1.22, -0.6]), 42, 0.0012, 0.02) },
    { f: C.leave + 18, dur: 28, s: H(C.coats, p(XP, [4.05, 1.75, 4.3]), p(XP, [3.9, 1.3, -0.9]), 42, 0.0015, -0.02) },
  ],
  3: [
    { f: A3 - 6, s: H(A3 - 6, p(XS, [-1.0, 1.7, 5.0]), p(XS, [-1.85, 1.3, -0.4]), 42, 0.002) },
    { f: C.machines - 14, dur: 30, s: H(C.machines, p(XS, [-2.2, 1.2, 3.6]), p(XS, [-1.72, 0.95, 0]), 42, 0.0012, 0.03) },
    { f: C.follow - 12, dur: 26, s: H(C.follow, p(XS, [-0.45, 1.65, 5.5]), p(XS, [-0.35, 1.25, -0.2]), 42, 0.0012, 0.01) },
    { f: C.crowd, dur: C.parked + 14 - C.crowd, s: H(C.parked, p(XS, [1.2, 1.9, 6.2]), p(XS, [0.62, 1.4, -0.6]), 42, 0.0012, -0.02) }, // along with the cart
  ],
  4: [
    { f: A4 - 6, s: H(A4 - 6, p(XP, [0.02, 1.9, 0.6]), p(XP, [0.0, 2.2, -4.2]), 46, 0.003, -0.02) },
    { f: C.sound + 6, dur: 34, s: H(C.now, p(XP, [0.5, 1.7, 3.8]), p(XP, [0.02, 1.3, -0.6]), 42, 0.0015, 0.03) },
    { f: C.hear - 4, dur: 26, s: H(C.hear, p(XP, [0.7, 1.5, 2.7]), p(XP, [0.34, 1.26, -0.6]), 42, 0.002, -0.02) },
  ],
  5: [
    { f: A5 - 6, s: H(A5 - 6, p(XS, [1.0, 2.0, 8.0]), p(XS, [0.35, 1.95, -1.6]), 44, 0.002) },
    { f: C.money - 14, dur: 32, s: H(C.money, p(XS, [3.1, 1.65, 3.7]), p(XS, [2.45, 1.2, 0]), 42, 0.0012, 0.03) },
    { f: C.cents + 4, dur: 34, s: H(C.theaters3, p(XS, [-1.2, 1.7, 2.3]), p(XS, [-0.66, 1.45, -2.1]), 42, 0.0012, -0.03) },
    { f: C.whil - 2, dur: 34, s: H(C.seller, p(XS, [2.2, 1.75, 4.7]), p(XS, [1.75, 1.2, 0]), 42, 0.0015, 0.02) },
    { f: C.so2 - 6, dur: 32, s: H(C.owners, p(XS, [-0.5, 1.8, 5.1]), p(XS, [-0.25, 1.4, -0.5]), 42, 0.0015, -0.03) },
  ],
  6: [
    { f: A6 - 6, s: H(A6 - 6, p(XL, [-0.8, 1.75, 4.7]), p(XL, [-0.35, 1.3, -0.3]), 42, 0.002) },
    { f: C.rented + 4, dur: 34, s: H(C.spot, p(XL, [0.5, 2.0, 6.0]), p(XL, [-0.02, 1.45, -0.6]), 42, 0.0012, 0.02) },
    { f: C.then3 - 6, dur: 34, s: H(C.bought, p(XL, [3.2, 1.75, 5.2]), p(XL, [3.42, 1.4, -0.3]), 42, 0.0012, -0.03) },
    { f: C.and3 - 4, dur: 34, s: H(C.snacks, p(XL, [4.4, 1.9, 7.6]), p(XL, [4.15, 1.75, -0.5]), 42, 0.0012, 0.02) },
  ],
  7: [
    { f: A7 - 6, s: H(A7 - 6, [-0.7, 1.9, 4.6], [0.0, 1.15, -0.4], 42, 0.002) },
    { f: C.tried - 6, dur: 34, s: H(C.tried, [0.5, 1.7, 3.5], [0.0, 1.05, -0.1], 42, 0.0015, 0.03) },
    { f: C.pas - 10, dur: 28, s: H(C.pas, [0.3, 1.65, 3.9], [0.02, 1.08, -0.2], 42, 0.0015) },
  ],
  8: [{ f: 0, s: () => R0 }],
};
const KICKS: [number, number][] = [[C.lost, 0.8], [C.nocr + 2, 0.7], [STOPF, 0.6], [LAND, 1.4], [C.save, 0.8]];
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
  { f: 0, cInf: 11, focus: [0, 1.1, 0.0] },
  { f: A2, cInf: 6, focus: [XP, 1.3, -0.6] },
  { f: C.silent - 8, dur: 20, cInf: 8, focus: [XP, 2.0, -4.0] },
  { f: C.nocr - 6, dur: 18, cInf: 11, focus: [XP, 1.3, -0.6] },
  { f: C.some, dur: 24, cInf: 9, focus: [XP + 3.6, 1.2, -0.6] },
  { f: C.leave + 18, dur: 24, cInf: 9, focus: [XP + 4.3, 1.3, -1.5] },
  { f: A3, cInf: 9, focus: [XS - 1.7, 1.1, 0.0] },
  { f: A4, cInf: 8, focus: [XP, 2.0, -4.0] },
  { f: C.sound + 8, dur: 24, cInf: 11, focus: [XP, 1.3, -0.6] },
  { f: A5, cInf: 6, focus: [XS, 1.4, -1.6] },
  { f: C.money - 14, dur: 26, cInf: 10, focus: [XS + 2.4, 1.2, 0] },
  { f: C.cents + 4, dur: 28, cInf: 10, focus: [XS - 0.6, 1.4, -2.1] },
  { f: C.whil - 2, dur: 28, cInf: 10, focus: [XS + 1.8, 1.2, 0] },
  { f: C.so2 - 6, dur: 26, cInf: 10, focus: [XS + 0.2, 1.3, -0.5] },
  { f: A6, cInf: 9, focus: [XL, 1.2, -0.3] },
  { f: C.then3 - 6, dur: 30, cInf: 8, focus: [XL + 3.3, 1.3, -0.3] },
  { f: A7, cInf: 11, focus: [0, 1.1, 0.0] },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)], k = d.dur ? smooth((f - d.f) / d.dur) : 1;
  const fo = d.focus && p.focus && d.dur ? lerp3(p.focus, d.focus, k) : d.focus ?? p.focus;
  return { cInf: lerp(p.cInf, d.cInf, k), focus: d.cInf > 0 || k < 1 ? fo : undefined };
};

