// "Why aren't keyboards in ABC order?" (30 fps, timed to videos/keyboard/voice/words.json through cues.ts)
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
export type SetName = "desk" | "shop" | "wire" | "street";
export const SET_X: Record<SetName, number> = { desk: 0, shop: 400, wire: 800, street: 1200 };
export type Light = "day" | "golden" | "box" | "night";
export type ShotDef = { id: number; a: number; b: number; light: Light; set: SetName };
const A2 = C.first - 5, A3 = C.but - 5, A4 = C.then - 5, A5 = C.today - 6, A6 = TOTAL - 5;
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: A2, light: "day", set: "desk" },
  { id: 2, a: A2, b: A3, light: "box", set: "shop" },
  { id: 3, a: A3, b: A4, light: "night", set: "wire" },
  { id: 4, a: A4, b: A5, light: "golden", set: "street" },
  { id: 5, a: A5, b: A6, light: "day", set: "desk" },
  { id: 6, a: A6, b: TOTAL, light: "day", set: "desk" }, // = frame 0, held: the loop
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
export const XP = SET_X.shop, XM = SET_X.wire, XL = SET_X.street;
export const A2F = A2, A3F = A3, A4F = A4, A5F = A5;
const lin = (f: number, a: number, b: number) => clamp01((f - a) / (b - a));
export const ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
/** a layout: which slot (0-9 top row, 10-18 middle, 19-25 bottom) every letter sits in */
const layout = (s: string) => ABC.split("").map((l) => s.indexOf(l));
export const L_ABC = layout(ABC), L_ALMOST = layout("ABCDEFGIHJKLNMOPQRSTUVWXZY"), L_QWE = layout("QWERTYUIOPASDFGHJKLZXCVBNM");
const L_MIX = layout("QCEDBKUFOPAZHTJGSLRWXMVYNI"), L_M1 = layout("ABEDCFUIHPKLGMOJQSRTNVWXZY"), L_M2 = layout("QBERCYUIOPASGFHJDKLTNVWXZM");
export const L_NEW = layout("PHLNTXBROAUGESIKVCDYJWZFMQ");
export type Stage_ = { f: number; l: number[] };
/** column and row of a slot, in key pitches (rows are staggered like on a real keyboard) */
const ROW0 = [0, 10, 19], STAG = [0, 0.3, 0.8];
export const slotRC = (s: number): [number, number] => { const r = s < 10 ? 0 : s < 19 ? 1 : 2; return [s - ROW0[r] - 4.5 + STAG[r], r]; };
/** where a letter is while the letters move from layout to layout: column, row, hop height 0..1 */
export const keyAt = (st: Stage_[], l: number, f: number): [number, number, number] => {
  let i = 0; while (i + 1 < st.length && f >= st[i + 1].f) i++;
  const b = slotRC(st[i].l[l]); if (!i) return [b[0], b[1], 0];
  const a = slotRC(st[i - 1].l[l]), k = seg(f, st[i].f + ((l * 7) % 26) * 0.28, st[i].f + ((l * 7) % 26) * 0.28 + 12);
  return [lerp(a[0], b[0], k), lerp(a[1], b[1], k), (a[0] === b[0] && a[1] === b[1] ? 0.35 : 1) * Math.sin(Math.PI * k) * (0.55 + 0.45 * ((l * 5) % 7) / 6)];
};
/** a struck key: frame of the hit + letter */
export type Hit = { f: number; l: number };
const word = (w: string, f0: number, step: number): Hit[] => w.split("").map((c, i) => ({ f: Math.round(f0 + i * step), l: ABC.indexOf(c) }));
export const hitK = (h: Hit[], l: number, f: number, up = 3, dn = 4) => { let k = 0; for (const x of h) if (x.l === l) k = Math.max(k, f < x.f ? seg(f, x.f - up, x.f) : 1 - seg(f, x.f, x.f + dn)); return k; };

// ---- the big modern keyboard on the desk ----
export const DP = 0.158, DTOP = 0.72, DT = 0.62; // key pitch, desk top, slope
export const DS: Stage_[] = [{ f: -99, l: L_QWE }, { f: C.used - 3, l: L_ABC }];
export const DS5: Stage_[] = [{ f: -99, l: L_QWE }];
/** keyboard coordinates (u right, v up the slope, h off the board) -> world */
export const desk = (u: number, v: number, h: number): V3 => [u, DTOP + 0.05 + (v + 0.3) * Math.sin(DT) + h * Math.cos(DT), 0.5 - (v + 0.3) * Math.cos(DT) + h * Math.sin(DT)];
export const deskKey = (l: number, f: number, five: boolean): [number, number, number] => { const [c, r, h] = keyAt(five ? DS5 : DS, l, f); return [c * DP, (1 - r) * DP, h * 0.24]; };
const TW0 = C.spell + 6, TWS = (C.typewriter + 14 - TW0) / 9;
export const TWHITS = word("TYPEWRITER", TW0, TWS);
export const DHITS: Hit[] = [...word("KEYSCANTJAMATALL", C.no - 6, 4.2), ...TWHITS];

// ---- the old typewriter: everything in its own coordinates, origin = middle of the base ----
export const TPW = 0.087, ST: V3 = [0, 0.63, 0.02], AL = 0.26, NARM = 26;
export const twKey = (c: number, r: number, h: number): V3 => [c * TPW, 0.245 - r * 0.058 + h * 0.2, 0.36 + r * 0.086 + h * 0.05];
export const armTh = (i: number) => lerp(-1.25, 1.25, i / (NARM - 1));
export const TOPS = 0.78;
export type Mach = { x: number; z: number; s: number; y: number };
export const M2: Mach = { x: XP + 0.3, y: TOPS, z: 0, s: 1 }, M3: Mach = { x: XM + 0.3, y: TOPS, z: 0, s: 1 };
export const M4S: Mach[] = [-1.1, 0, 1.1].map((x) => ({ x: XL + x, y: TOPS, z: 0.02, s: 0.66 }));
export const toW = (m: Mach, p: V3): V3 => [m.x + p[0] * m.s, m.y + p[1] * m.s, m.z + p[2] * m.s];
export const S2: Stage_[] = [{ f: -99, l: L_ALMOST }, { f: C.shuffled - 2, l: L_MIX }];
export const S3: Stage_[] = [{ f: -99, l: L_ALMOST }, { f: C.letters3 - 2, l: L_M1 }, { f: C.moving - 2, l: L_M2 }, { f: C.until + 4, l: L_QWE }];
export const S4: Stage_[] = [{ f: -99, l: L_QWE }];
export const CRASH = C.crashed + 2, FREE = C.shuffled - 6;
const JAM = [8, 11, 13, 15, 18];
export const H2: Hit[] = [...word("GOODMORNING", A2 + 8, 9).filter((h) => h.f < C.inside - 4), { f: C.arm + 2, l: 12 }, ...word("QUICKERANDFASTER", C.type, 3.1).filter((h) => h.f < CRASH - 3), ...word("SMOOTHAGAIN", C.stop + 6, 5)];
export const H3: Hit[] = [...word("STOPSENDMORETEASTOP", C.telegraph - 18, 6.4), ...word("WHERE", C.old - 4, 16), ...word("GOODNEWSATLASTSTOPWEAREFAST", C.until + 22, 3)].filter((h, i, a) => !i || h.f > a[i - 1].f + 1);
export const H4 = (i: number): Hit[] => word(["EVERYBODYTYPESTHISWAYNOWANDTHATISTHAT", "THESAMEKEYSFOREVERYONEINTHEWHOLETOWN", "FASTERANDFASTERWITHTENLITTLEFINGERS"][i], A4 - 6 + i * 2, 4.6);
/** type bar i of a machine: 0 = resting, 1 = at the paper */
export const barK = (id: number, i: number, f: number): number => {
  if (id === 2) {
    const j = JAM.indexOf(i); let k = i === 12 ? seg(f, C.little - 8, C.arm + 2) * (1 - seg(f, C.arm + 8, C.arm + 18)) : 0;
    if (j >= 0) k = Math.max(k, seg(f, CRASH - 7 + j * 1.3, CRASH - 1 + j * 0.6) * (0.86 - 0.035 * ((j * 3) % 5)) * (1 - seg(f, FREE + j, FREE + 8 + j)) + (f > CRASH && f < FREE ? 0.012 * Math.sin(f * 1.9 + j) * (0.25 + seg(f, C.stuck - 4, C.stuck + 2) * (1 - seg(f, C.stuck + 16, C.stuck + 22))) : 0));
    if (f >= CRASH - 7 && f < FREE + 10) return k; return Math.max(k, i === 12 ? 0 : hitK(H2, i, f));
  }
  return hitK(id === 3 ? H3 : H4(0), i, f);
};
/** the hand that types: glides to the next key of its side, dips on the hit */
export const typing = (hits: Hit[], side: -1 | 1, f: number, at: (l: number) => V3, colOf: (l: number) => number, rest: V3): V3 => {
  const h = hits.filter((x) => (colOf(x.l) < 0 ? -1 : 1) === side); let a: Hit | null = null, b: Hit | null = null;
  for (const x of h) { if (x.f <= f) a = x; else { b = x; break; } }
  const pa = a && f - a.f < 26 ? at(a.l) : rest, near = b && b.f - f < 26, pb = near ? at(b!.l) : rest;
  const t0 = a ? a.f + 1 : f - 1, t1 = near ? b!.f : (a ? a.f : f) + 14, k = near ? seg(f, Math.max(t0, t1 - 9), t1 - 1) : seg(f, t0, t1), up = 0.05 * Math.sin(Math.PI * k);
  return [lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k) + up, lerp(pa[2], pb[2], k)];
};
/** telegraph beeps: frame + long or short */
export const BEEPS = Array.from({ length: 46 }, (_, i) => ({ f: C.telegraph + 8 + Math.round(i * 5.2), dash: "0100110101101001110100110101101001011010011010"[i] === "1" })).filter((b) => b.f < A4 - 6);
export const SOUND: V3 = [XM - 0.62, TOPS + 0.12, 0.3];
/** street: the inventor's new board */
export const BOARD = (f: number): { p: V3; tilt: number } => { const k = seg(f, C.inventor - 6, C.inventor + 10), d = seg(f, C.late - 2, C.late + 10); return { p: [XL + 2.5, lerp(0.95, 1.12, k) - 0.22 * d, -0.35], tilt: -0.15 + 0.5 * d }; };
/** phone in the hand */
export const PHONE = (f: number): V3 => [0.1, lerp(0.8, 1.5, pop(f, C.phone - 10, 14)) - 0.7 * seg(f, C.top - 10, C.top + 4), -0.12];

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
const R0: Shot = { pos: [0.35, 1.8, 4.7], look: [0.0, 1.24, -0.1], fov: 42, roll: 0 };
const CAMS: Record<number, Key[]> = {
  1: [
    { f: 0, s: H(0, R0.pos, R0.look, 42, 0.004) },
    { f: 10, dur: 32, s: H(10, [0.7, 1.85, 4.0], [0.03, 1.22, 0], 42, 0.0012, 0.03) },
    { f: C.used - 10, dur: 26, s: H(C.used, [-0.25, 2.0, 4.6], [0.0, 1.22, 0], 42, 0.0012, -0.02) },
  ],
  2: [
    { f: A2 - 6, s: H(A2 - 6, [XP + 0.7, 1.75, 4.7], [XP + 0.02, 1.28, -0.1], 42, 0.002) },
    { f: C.typewriters, dur: 34, s: H(C.typewriters, [XP + 0.4, 2.05, 3.75], [XP - 0.1, 1.24, 0], 42, 0.0012, 0.03) },
    { f: C.inside - 6, dur: 32, s: H(C.inside, [XP + 0.05, 1.75, 1.9], [XP + 0.27, 1.27, 0.0], 42, 0.0015, -0.02) },     // into the basket of arms
    { f: C.type - 8, dur: 26, s: H(C.type, [XP + 0.3, 1.75, 3.75], [XP - 0.12, 1.3, 0], 42, 0.0015, 0.02) },
    { f: C.stuck - 10, dur: 24, s: H(C.stuck, [XP - 0.35, 1.65, 3.3], [XP - 0.19, 1.36, 0], 42, 0.0015, -0.04) },
    { f: C.story + 6, dur: 30, s: H(C.shuffled, [XP + 0.45, 2.1, 3.75], [XP - 0.1, 1.24, 0], 42, 0.0012, 0.02) },
  ],
  3: [
    { f: A3 - 6, s: H(A3 - 6, [XM - 0.6, 1.8, 5.0], [XM - 0.05, 1.4, -0.3], 42, 0.002) },
    { f: C.some - 4, dur: 36, s: H(C.some, [XM + 0.4, 1.75, 4.2], [XM - 0.16, 1.32, -0.1], 42, 0.0012, 0.02) },
    { f: C.typed - 4, dur: 32, s: H(C.typed, [XM - 0.75, 1.65, 3.7], [XM - 0.26, 1.34, -0.1], 42, 0.0012, -0.03) },
    { f: C.old - 6, dur: 30, s: H(C.old, [XM + 0.1, 1.85, 3.9], [XM - 0.24, 1.46, -0.1], 42, 0.0012, 0.03) },
    { f: C.letters3 - 8, dur: 30, s: H(C.letters3, [XM + 0.4, 2.1, 3.9], [XM - 0.16, 1.4, 0], 42, 0.0012, -0.02) },
    { f: C.until + 10, dur: 30, s: H(C.worked, [XM - 0.3, 1.75, 3.8], [XM - 0.2, 1.38, -0.1], 42, 0.0015, 0.02) },
  ],
  4: [
    { f: A4 - 6, s: H(A4 - 6, [XL - 1.7, 1.7, 3.9], [XL - 0.9, 1.3, -0.4], 42, 0.002) },
    { f: A4 + 2, dur: 62, s: H(A4 + 2, [XL + 0.3, 1.85, 5.6], [XL + 0.45, 1.32, -0.5], 44, 0.001, 0.02) },                 // along the whole table
    { f: C.even - 6, dur: 40, s: H(C.even, [XL + 2.55, 1.6, 4.1], [XL + 2.12, 1.25, -0.5], 42, 0.0012, -0.02) },
    { f: C.too - 10, dur: 24, s: H(C.too, [XL + 2.1, 1.6, 3.5], [XL + 2.2, 1.28, -0.5], 42, 0.0015, 0.03) },
  ],
  5: [
    { f: A5 - 6, s: H(A5 - 6, [-0.6, 1.8, 4.7], [-0.02, 1.2, -0.1], 42, 0.002) },
    { f: C.no - 8, dur: 32, s: H(C.no, [0.6, 1.95, 4.2], [0.02, 1.24, 0], 42, 0.0012, 0.03) },
    { f: C.but3 - 6, dur: 28, s: H(C.but3, [0.0, 1.7, 3.0], [-0.14, 1.46, -0.2], 42, 0.0012, -0.02) },
    { f: C.top - 14, dur: 30, s: H(C.top, [0.3, 2.0, 4.6], [0.04, 1.3, -0.1], 42, 0.0012, 0.02) },
    { f: C.go - 4, dur: 26, s: H(C.go, [0.2, 1.8, 4.6], [0.03, 1.27, -0.1], 42, 0.0015) },
  ],
  6: [{ f: 0, s: () => R0 }],
};
const KICKS: [number, number][] = [[C.used + 14, 0.5], [CRASH, 1.4], [C.late - 1, 0.6]];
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
  { f: 0, cInf: 9, focus: [0, 1.2, 0.0] },
  { f: A2, cInf: 9, focus: [XP + 0.1, 1.2, 0.0] },
  { f: A3, cInf: 9, focus: [XM - 0.1, 1.3, -0.1] },
  { f: A4, cInf: 7, focus: [XL, 1.3, -0.3] },
  { f: C.even, dur: 24, cInf: 9, focus: [XL + 2.4, 1.3, -0.4] },
  { f: A5, cInf: 9, focus: [0, 1.25, 0.0] },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)], k = d.dur ? smooth((f - d.f) / d.dur) : 1;
  const fo = d.focus && p.focus && d.dur ? lerp3(p.focus, d.focus, k) : d.focus ?? p.focus;
  return { cInf: lerp(p.cInf, d.cInf, k), focus: d.cInf > 0 || k < 1 ? fo : undefined };
};

