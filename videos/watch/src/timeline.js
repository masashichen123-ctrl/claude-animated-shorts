// Shared timeline (browser + node): speed schedule, simulated time, escapement kinematics, shots, captions.
export const FPS = 30, NF = 1350;
export const HZ = 4;                       // balance full oscillations per second (8 beats/s = 28,800 bph)
export const OMEGA = 2 * Math.PI * HZ;
export const AMP = 4.6;                    // balance amplitude (rad, ~265 deg)
export const BW = 0.26;                     // lift half-angle: pin is inside the fork slot while |beta| < BW
export const PITCH = 2 * Math.PI / 15;     // escape wheel tooth pitch (15 teeth)

// speed keys: [frame, speed]; log-linear between consecutive keys
export const SK = [[0, 1], [128, 1], [146, 30], [224, 30], [244, 1], [338, 1], [372, 1 / 30], [553, 1 / 30], [569, 1 / 10], [748, 1 / 10], [766, 1 / 30], [972, 1 / 30], [1010, 1], [NF, 1]];
export function speedAt(f) { for (let i = 1; i < SK.length; i++) if (f <= SK[i][0]) { const [a, sa] = SK[i - 1], [b, sb] = SK[i]; const k = (f - a) / (b - a || 1); const e = k * k * (3 - 2 * k); return Math.exp(Math.log(sa) + (Math.log(sb) - Math.log(sa)) * e); } return 1; }
export let S0 = 0.1805; // phase offset (sim seconds), tuned so slow-mo beats land mid-shot
export let SIM; export function buildSim() { SIM = (() => { const s = new Float64Array(NF + 1); let acc = 0; for (let f = 0; f <= NF; f++) { s[f] = acc; for (let k = 0; k < 8; k++) acc += speedAt(f + (k + 0.5) / 8) / FPS / 8; } return s; })(); }
buildSim();
export function simAt(f) { const i = Math.floor(f), k = f - i; return i >= NF ? SIM[NF] : SIM[i] + (SIM[i + 1] - SIM[i]) * k; }
export function setS0(v) { S0 = v; }

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const sstep = x => { x = clamp(x); return x * x * (3 - 2 * x); };
// mechanism state at sim time s
export function mech(s) {
  const ph = OMEGA * (s - S0);
  const beta = AMP * Math.sin(ph);                         // balance angle
  const h = Math.floor(ph / Math.PI + 0.5);                // nearest zero crossing (beat index)
  const sg = (h % 2 === 0) ? 1 : -1;                       // +1: beta increasing through this crossing
  const u = clamp((sg * beta + BW) / (2 * BW));            // progress through the lift window
  const ue = sstep((u - 0.3) / 0.7);                       // escape wheel moves once the stone is clear
  const esc = -(PITCH / 2) * (h + ue);                     // escape wheel angle (clockwise steps of half a tooth)
  const bc = clamp(beta, -BW, BW);                         // fork follows the pin only inside the window
  return { beta, h, u, ue, esc, bc, betaDot: AMP * OMEGA * Math.cos(ph) };
}
// sim time of beat h's drop (wheel lands on the next stone)
export function dropSim(h) { return S0 + (h * Math.PI + Math.asin(BW / AMP) * 1.0) / OMEGA; }
export function frameOfSim(s) { let lo = 0, hi = NF; if (s < SIM[0] || s > SIM[NF]) return -1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (SIM[m] <= s) lo = m; else hi = m; } return lo + (s - SIM[lo]) / (SIM[hi] - SIM[lo]); }
export function beatsBetween(f0, f1) { const out = []; const ha = Math.floor(OMEGA * (SIM[f0] - S0) / Math.PI) - 1, hb = Math.ceil(OMEGA * (SIM[Math.min(f1, NF)] - S0) / Math.PI) + 1; for (let h = ha; h <= hb; h++) { const f = frameOfSim(dropSim(h)); if (f >= f0 && f < f1) out.push({ h, f }); } return out; }

// ---- shots: camera target, distance, azimuth, elevation, from a -> b
export const SHOTS = [
  { a: 0, b: 120, t: [0.6, -0.4, 0], d: [46, 41], az: [-0.32, -0.14], el: [0.14, 0.08] },
  { a: 120, b: 225, t: [0.0, -6.6, 0], d: [24, 19.5], az: [0.32, 0.16], el: [-0.02, 0.08] },
  { a: 225, b: 330, t: [0.5, -1.0, -0.2], d: [27, 24], az: [0.42, 0.26], el: [0.2, 0.12] },
  { a: 330, b: 435, t: [1.8, 3.8, 0], d: [17, 10], az: [-0.24, -0.08], el: [0.12, 0.08] },
  { a: 435, b: 540, t: [1.75, 4.15, 0.1], d: [8.6, 7.6], az: [0.3, 0.1], el: [0.14, 0.08] },
  { a: 540, b: 645, t: [1.276, 6.5, 0.6], d: [17, 13], az: [-0.3, -0.14], el: [0.1, 0.06] },
  { a: 645, b: 750, t: [1.276, 6.711, 1.0], d: [10.5, 9], az: [0.16, 0.02], el: [0.16, 0.26] },
  { a: 750, b: 855, t: [1.45, 5.5, 0.3], d: [13.5, 12], az: [0.55, 0.36], el: [0.24, 0.18] },
  { a: 855, b: 960, t: [1.33, 5.7, 0.3], d: [7.6, 6.6], az: [-0.26, -0.12], el: [-0.14, -0.22] },
  { a: 960, b: 1065, t: [0.8, 1.6, 0], d: [15, 25], az: [0.36, 0.16], el: [0.12, 0.08] },
  { a: 1065, b: 1170, t: [0.6, -0.4, 0], d: [36, 32], az: [-0.52, -0.32], el: [0.3, 0.2] },
  { a: 1170, b: NF, t: [0.6, -0.4, 0], d: [37, 45], az: [0.1, -0.04], el: [0.08, 0.04] },
];
// captions: {word} = yellow key word
export const CAPS = [
  { a: 124, b: 225, text: 'A COILED {SPRING} STORES THE POWER' },
  { a: 229, b: 330, text: '{GEARS} SPEED IT UP, STEP BY STEP' },
  { a: 334, b: 435, text: "BUT THE {ESCAPE WHEEL} CAN'T SPIN FREE" },
  { a: 437, b: 540, text: 'A FORK LOCKS IT, THEN LETS IT {TICK}' },
  { a: 544, b: 645, text: 'THE {BALANCE WHEEL} SWINGS BACK AND FORTH' },
  { a: 649, b: 750, text: 'A {HAIRSPRING} PULLS IT BACK EVERY TIME' },
  { a: 754, b: 855, text: 'EACH SWING {UNLOCKS} THE FORK' },
  { a: 859, b: 960, text: 'AND GETS A TINY {KICK} BACK' },
  { a: 964, b: 1065, text: '{8 BEATS} EVERY SECOND KEEP THE TIME' },
  { a: 1069, b: 1170, text: 'NO BATTERY. JUST A {SPRING.}' },
];
export const STEPS = [{ a: 124, b: 225, n: 1, label: 'MAINSPRING' }, { a: 229, b: 330, n: 2, label: 'GEAR TRAIN' }, { a: 334, b: 540, n: 3, label: 'ESCAPEMENT' }, { a: 544, b: 960, n: 4, label: 'BALANCE WHEEL' }];
export const TITLE = { a: 4, b: 116 }, END = { a: 1182, b: NF };
