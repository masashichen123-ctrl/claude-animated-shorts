// Our own flat 2D cartoon cast (riflemen, officer, townsfolk, kid, parent) + 2D effects, drawn on a canvas.
// Construction v2 (characters.md, our own cast): superellipse heads (pointed crown 1.75 / full jaw 2.3, chin taper,
// seeded side bulge + tilt), bean torsos, single-stroke limbs with ink-dot hands, a thick-thin plum outline weighted
// away from the light, soft painted crescents, deadpan lidded eyes, no blush, no catchlights.
// Design space 600 x 1000 units (soles at y = 975); the canvas transform scales it.
import { drawTop } from "../common/mop";
export const INK = "#241726";
export const SKIN = "#fdfcff"; // white heads, as in our earlier Shorts
const WHITE = "#ffffff";
const MOUTH = "#5a1e28";
const TONGUE = "#e86e78";
type C3 = [number, number, number];
const SH_SKIN: C3 = [0.86, 0.85, 0.93]; // measured shadow/lit ratio on skin heads
const SH_CLOTH: C3 = [0.8, 0.76, 0.86]; // torsos: lit side -> far side ~0.65
const SH_FELT: C3 = [0.62, 0.62, 0.7];

export type Build = "adult" | "stout" | "kid";
export type Outfit = {
  jacket: string; pants: string; boots: string; hat?: string | null; belt?: string | null; buttons?: string; rifle?: boolean;
  sash?: string; sword?: boolean; moustache?: string; skin?: string; head?: number; cap?: string; hair?: string; dress?: string;
  /** black eye mask (thief) */ mask?: boolean;
  build?: Build; long?: boolean; tails?: boolean; cape?: string; tie?: string; bow?: string; quiff?: boolean; beard?: string;
};
type P2 = [number, number];

const rad = (d: number) => (d * Math.PI) / 180;
const clamp = (x: number, a: number, b: number) => Math.max(a, Math.min(b, x));
export const mul = (c: string, m: C3) => {
  const n = parseInt(c.slice(1), 16);
  const ch = (v: number, k: number) => Math.min(255, Math.round(v * k)).toString(16).padStart(2, "0");
  return `#${ch((n >> 16) & 255, m[0])}${ch((n >> 8) & 255, m[1])}${ch(n & 255, m[2])}`;
};
export const shade = (c: string, k: number) => mul(c, [k, k, k]);
export const mix = (a: string, b: string, t: number) => {
  const A = parseInt(a.slice(1), 16), B = parseInt(b.slice(1), 16);
  const ch = (s: number) => Math.round(((A >> s) & 255) * (1 - t) + ((B >> s) & 255) * t).toString(16).padStart(2, "0");
  return `#${ch(16)}${ch(8)}${ch(0)}`;
};
/** deterministic per-character random in [0, 1) */
const rnd = (seed: number, k: number) => { const x = Math.sin(seed * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const rotPts = (pts: P2[], a: number, cx: number, cy: number): P2[] =>
  pts.map(([x, y]) => [cx + (x - cx) * Math.cos(a) - (y - cy) * Math.sin(a), cy + (x - cx) * Math.sin(a) + (y - cy) * Math.cos(a)]);
const rotAbout = (q: P2, a: number, c: P2): P2 => rotPts([q], a, c[0], c[1])[0];
const lerp2 = (a: P2, b: P2, t: number): P2 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
/** smooth curve from a through (near) k to b, as a polyline */
export const curve = (a: P2, k: P2, b: P2, n = 10): P2[] => {
  const c: P2 = [2 * k[0] - (a[0] + b[0]) / 2, 2 * k[1] - (a[1] + b[1]) / 2], out: P2[] = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, s = 1 - t;
    out.push([s * s * a[0] + 2 * s * t * c[0] + t * t * b[0], s * s * a[1] + 2 * s * t * c[1] + t * t * b[1]]);
  }
  return out;
};

export const RIFLEMAN: Outfit = { jacket: "#357650", pants: "#3d4440", boots: INK, hat: "shako", belt: "#f1efe6", buttons: "#d9dde0", rifle: true };
export const OFFICER: Outfit = { ...RIFLEMAN, hat: "shako_tall", buttons: "#e8c45a", sash: "#c0353a", sword: true, moustache: "#4a3020", rifle: false, belt: null, build: "stout" };
export const KID: Outfit = { jacket: "#f08a2c", pants: "#3b5b9a", boots: "#f4f1ea", hat: "cap", cap: "#e2453c", build: "kid" };
export const PARENT: Outfit = { jacket: "#7b5ac9", pants: "#3b3f52", boots: "#5a3b2a", hat: "hair", hair: "#5a3b2a" };
export const SKINS = [SKIN, "#f5c9a0", "#ecd0b6", "#c99067"];

export const soldier = (v = 0, extra: Partial<Outfit> = {}): Outfit => {
  const o: Outfit = { ...RIFLEMAN, skin: SKINS[v % 4] };
  if (v % 4 === 1) o.moustache = "#4a3426";
  if (v % 4 === 3) o.moustache = "#2a201a";
  return { ...o, ...extra };
};

export const townsfolk = (v = 0): Outfit => {
  const coats = ["#3f6fb5", "#8c3b4a", "#5d7a3a", "#b5653f", "#2f5f6a", "#7b5ac9"];
  const o: Outfit = { jacket: coats[v % 6], pants: "#3b3f52", boots: "#4a3426", skin: SKINS[v % 4] };
  return v % 2 ? { ...o, hat: "bonnet", dress: ["#d9a441", "#c25a7a", "#5a8fc2"][v % 3] } : { ...o, hat: "tophat" };
};

export class Pen {
  g: CanvasRenderingContext2D;
  ol = 12;
  /** [angle, cx, cy] rotation about (cx, cy), optional post-translation [.., dx, dy] */
  rot: number[] | null = null;
  constructor(g: CanvasRenderingContext2D) { this.g = g; }
  P(x: number, y: number): P2 {
    if (!this.rot) return [x, y];
    const r = this.rot, a = r[0], cx = r[1], cy = r[2], dx = r.length > 3 ? r[3] : 0, dy = r.length > 4 ? r[4] : 0, c = Math.cos(a), s = Math.sin(a);
    return [cx + (x - cx) * c - (y - cy) * s + dx, cy + (x - cx) * s + (y - cy) * c + dy];
  }
  path(pts: P2[], close: boolean) {
    const g = this.g;
    g.beginPath();
    pts.forEach((p, i) => { const [x, y] = this.P(p[0], p[1]); if (i) g.lineTo(x, y); else g.moveTo(x, y); });
    if (close) g.closePath();
  }
  /** filled shape with an ink outline; fill=null draws the outline only */
  poly(pts: P2[], fill: string | null, ol?: number) {
    const g = this.g, w = ol ?? this.ol;
    this.path(pts, true);
    if (fill) { g.fillStyle = fill; g.fill(); }
    if (w) { g.lineWidth = w; g.strokeStyle = INK; g.lineJoin = "round"; g.stroke(); }
  }
  ell(cx: number, cy: number, rx: number, ry: number, fill: string | null, ol?: number, a0 = 0, a1 = 360, rot = 0) {
    this.poly(ellPts(cx, cy, rx, ry, a0, a1, rot), fill, ol);
  }
  /** thick round-capped limb with an ink rim (effects, rope) */
  line(pts: P2[], fill: string, w: number, ink = true) {
    const g = this.g;
    g.lineCap = "round"; g.lineJoin = "round";
    if (ink) { this.path(pts, false); g.strokeStyle = INK; g.lineWidth = w + 2 * this.ol * 0.9; g.stroke(); }
    this.path(pts, false); g.strokeStyle = fill; g.lineWidth = w; g.stroke();
  }
  stroke(pts: P2[], w: number, fill = INK) {
    const g = this.g;
    g.lineCap = "round"; g.lineJoin = "round";
    this.path(pts, false); g.strokeStyle = fill; g.lineWidth = w; g.stroke();
  }
  arc(cx: number, cy: number, rx: number, ry: number, a0: number, a1: number, w: number, fill = INK) {
    const pts: P2[] = [];
    for (let i = 0; i <= 24; i++) pts.push([cx + rx * Math.cos(rad(a0 + ((a1 - a0) * i) / 24)), cy + ry * Math.sin(rad(a0 + ((a1 - a0) * i) / 24))]);
    this.stroke(pts, w, fill);
  }
  dot(cx: number, cy: number, r: number, fill = INK) {
    const [x, y] = this.P(cx, cy);
    this.g.beginPath(); this.g.arc(x, y, r, 0, Math.PI * 2); this.g.fillStyle = fill; this.g.fill();
  }
  /** draw with a closed shape as clip */
  clip(pts: P2[], fn: () => void) { const g = this.g; g.save(); this.path(pts, true); g.clip(); fn(); g.restore(); }
  /** flat fill + soft crescent on the side away from the light (light = canvas angle the light comes FROM).
   *  Radial ramp centred `shift` R toward the light: flat out to ~0.6 R on the far side, full shadow by ~0.8 R. */
  shadedFill(pts: P2[], base: string, shadow: string, light: number, R: number, shift = 0.45, r0 = 1.05, r1 = 1.25) {
    const g = this.g, n = pts.length;
    let cx = 0, cy = 0;
    for (const [x, y] of pts) { cx += x / n; cy += y / n; }
    const [gx, gy] = this.P(cx + Math.cos(light) * shift * R, cy + Math.sin(light) * shift * R);
    const gr = g.createRadialGradient(gx, gy, 0, gx, gy, r1 * R);
    gr.addColorStop(0, base); gr.addColorStop(r0 / r1, base); gr.addColorStop(1, shadow);
    this.path(pts, true); g.fillStyle = gr; g.fill();
  }
  /** broad gradient across a shape along the light: lit edge = base, far edge = shadow (torsos, coats) */
  gradFill(pts: P2[], base: string, shadow: string, light: number, flat = 0.22) {
    const g = this.g, dx = Math.cos(light), dy = Math.sin(light), n = pts.length;
    let cx = 0, cy = 0, lo = Infinity, hi = -Infinity;
    for (const [x, y] of pts) { cx += x / n; cy += y / n; const d = x * dx + y * dy; lo = Math.min(lo, d); hi = Math.max(hi, d); }
    const dc = cx * dx + cy * dy;
    const [ax, ay] = this.P(cx + dx * (hi - dc), cy + dy * (hi - dc)), [bx, by] = this.P(cx + dx * (lo - dc), cy + dy * (lo - dc));
    const gr = g.createLinearGradient(ax, ay, bx, by);
    gr.addColorStop(0, base); gr.addColorStop(flat, base); gr.addColorStop(1, shadow);
    this.path(pts, true); g.fillStyle = gr; g.fill();
  }
  /** thick-thin ink ring: w(θ) = w0 (1 + k cos(θ − thick)), θ from the contour centroid (canvas angles) */
  inkRing(pts: P2[], w0: number, thick: number, k = 0.45, col = INK) {
    const n = pts.length;
    let cx = 0, cy = 0;
    for (const [x, y] of pts) { cx += x / n; cy += y / n; }
    const out: P2[] = [], inn: P2[] = [];
    pts.forEach((q, i) => {
      const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n];
      let nx = b[1] - a[1], ny = a[0] - b[0]; // outward normal for clockwise-on-screen contours
      const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
      const h = 0.5 * w0 * (1 + k * Math.cos(Math.atan2(q[1] - cy, q[0] - cx) - thick));
      out.push([q[0] + nx * h, q[1] + ny * h]); inn.push([q[0] - nx * h, q[1] - ny * h]);
    });
    const g = this.g;
    const trace = (r: P2[]) => { r.forEach(([x0, y0], i) => { const [x, y] = this.P(x0, y0); if (i) g.lineTo(x, y); else g.moveTo(x, y); }); g.closePath(); };
    g.beginPath(); trace(out); trace(inn.reverse());
    g.fillStyle = col; g.fill("evenodd");
  }
  /** flat strap with a thin ink rim (cross belts, sash, rifle, handles) */
  band(pts: P2[], fill: string, w: number, rim: number, cap: CanvasLineCap = "butt") {
    const g = this.g; g.lineCap = cap; g.lineJoin = "round";
    this.path(pts, false); g.strokeStyle = INK; g.lineWidth = w + 2 * rim; g.stroke();
    this.path(pts, false); g.strokeStyle = fill; g.lineWidth = w; g.stroke();
    g.lineCap = "round";
  }
}

export const ellPts = (cx: number, cy: number, rx: number, ry: number, a0 = 0, a1 = 360, rot = 0, n = 48): P2[] => {
  const r = rad(rot), pts: P2[] = [];
  for (let i = 0; i <= n; i++) {
    const a = rad(a0 + ((a1 - a0) * i) / n), x = rx * Math.cos(a), y = ry * Math.sin(a);
    pts.push([cx + x * Math.cos(r) - y * Math.sin(r), cy + x * Math.sin(r) + y * Math.cos(r)]);
  }
  return pts;
};

export const rrect = (x0: number, y0: number, x1: number, y1: number, r: number, n = 8): P2[] => {
  const pts: P2[] = [];
  for (const [cx, cy, a] of [[x1 - r, y0 + r, -90], [x1 - r, y1 - r, 0], [x0 + r, y1 - r, 90], [x0 + r, y0 + r, 180]])
    for (let i = 0; i <= n; i++) pts.push([cx + r * Math.cos(rad(a + (90 * i) / n)), cy + r * Math.sin(rad(a + (90 * i) / n))]);
  return pts;
};

/** tapered stroke, thick end at a: brows, moustache halves */
const taper = (p: Pen, a: P2, b: P2, wa: number, wb: number, col = INK) => {
  const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l;
  p.poly([[a[0] + nx * wa / 2, a[1] + ny * wa / 2], [b[0] + nx * wb / 2, b[1] + ny * wb / 2],
    [b[0] - nx * wb / 2, b[1] - ny * wb / 2], [a[0] - nx * wa / 2, a[1] - ny * wa / 2]], col, 0);
  p.dot(a[0], a[1], wa / 2, col); p.dot(b[0], b[1], wb / 2, col);
};

/** arched brow: full in the middle, thinner at the outer end */
const browStroke = (p: Pen, a: P2, b: P2, u: number) => {
  const lv = Math.abs(a[1] - b[1]) > 4.5 * u ? 0 : 1; a = [a[0], a[1] - 1.7 * u * lv]; b = [b[0], b[1] + 1.9 * u * lv];                 // friendly level brows; only the stern V keeps its slant
  const pts: P2[] = [], w: number[] = [], n = 18, m: P2 = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 3.2 * u];
  for (let i = 0; i <= n; i++) { const t = i / n, s = 1 - t; pts.push([s * s * a[0] + 2 * s * t * m[0] + t * t * b[0], s * s * a[1] + 2 * s * t * m[1] + t * t * b[1]]); w.push(5.4 * u * (1 - 0.45 * t ** 1.4) * (0.55 + 0.45 * Math.sin(Math.PI * Math.min(1, 0.25 + t * 0.9)) ** 0.5)); }
  for (let i = 0; i < n; i++) { p.stroke([pts[i], pts[i + 1]], (w[i] + w[i + 1]) / 2); }
};

// ---------------- contours ----------------
export type Blob = { a: number; b: number; nTop: number; nBot: number; egg: number; asym: number; rot: number; noise: number; seed: number };

/** superellipse "bean": separate crown / jaw exponents, egg taper (neg = narrower chin), one-side bulge, soft noise.
 *  Points run right -> down -> left -> up (clockwise on screen). */
export const blobPts = (cx: number, cy: number, B: Blob, n = 72): P2[] => {
  const ph = [rnd(B.seed, 11), rnd(B.seed, 12), rnd(B.seed, 13)].map((v) => v * Math.PI * 2);
  const pts: P2[] = [];
  for (let i = 0; i < n; i++) {
    const t = (i / n) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), e = 2 / (s < 0 ? B.nTop : B.nBot);
    let X = Math.sign(c) * Math.abs(c) ** e;
    const Y = Math.sign(s) * Math.abs(s) ** e;
    X *= (1 + B.egg * Y) * (1 + B.asym * Math.sign(X));
    const r = 1 + B.noise * (Math.cos(2 * t + ph[0]) + 0.7 * Math.cos(3 * t + ph[1]) + 0.5 * Math.cos(4 * t + ph[2]));
    const x = B.a * X * r, y = B.b * Y * r;
    pts.push([cx + x * Math.cos(B.rot) - y * Math.sin(B.rot), cy + x * Math.sin(B.rot) + y * Math.cos(B.rot)]);
  }
  return pts;
};

/** measured head: H/W 0.94, slightly pointed crown (1.75), fuller jaw (2.3), chin taper -0.12, 8 % bulge to the facing side */
export const headBlob = (seed: number, a = 134, facing = 0): Blob => ({
  a, b: a * 0.93, nTop: 1.7, nBot: 2.26, egg: -0.125, asym: 0.024 * (facing || (rnd(seed, 6) < 0.5 ? -1 : 1)), rot: rad(5 * (rnd(seed, 7) - 0.5)), noise: 0, seed,
});

/** thickest outline direction: away from the light, pulled toward the ground (64 deg measured for upper-left light) */
export const thickAngle = (light: number) => Math.atan2(-Math.sin(light) + 0.8, -Math.cos(light));
const DEF_LIGHT = rad(-120);
/** outline width of the character being drawn, in % of the head width; cast.ts raises it for small / far cards so the
 *  line never drops under a fixed number of screen pixels */
export const INK_U = 3.3;
/** set by the body drawings: where the head looks (-1..1) */
let LOOK = 0, CAP = false;
let IW = INK_U;
/** limb stroke width and hand radius, % of the head width: never thinner than in the 3D original, thicker on small far cards */
const LW = () => Math.max(5.2, 1.12 * IW), HD = () => Math.max(5.4, 1.2 * IW);

// ---------------- faces ----------------
export type Expr = "neutral" | "stern" | "grin" | "laugh" | "whistle" | "nervous" | "shock" | "relief" | "relief_open" | "dazed"
  | "pained" | "wink" | "blank" | "smile" | "smile_closed" | "lick";
type EyeK = "dot" | "small" | "lid" | "slit" | "happy" | "dash" | "squeeze" | "shock" | "shockHalf" | "spiral";
type MouthK = "dash" | "frown" | "smirk" | "smile" | "smileWide" | "grin" | "laugh" | "o" | "O" | "wave" | "teeth" | "lick";
/** eyes [back, front], brows [inner, outer] offsets in u (+ = down), mouth kind */
const FACE: Record<Expr, { eye: [EyeK, EyeK]; brow: [number, number]; mouth: MouthK }> = {
  neutral: { eye: ["lid", "lid"], brow: [0, -1], mouth: "dash" },
  stern: { eye: ["lid", "lid"], brow: [3, -2], mouth: "frown" },
  grin: { eye: ["happy", "happy"], brow: [-1.5, -1.5], mouth: "grin" },
  laugh: { eye: ["squeeze", "squeeze"], brow: [-2, -2], mouth: "laugh" },
  whistle: { eye: ["dash", "dash"], brow: [-2, -4], mouth: "o" },
  nervous: { eye: ["small", "small"], brow: [-3, 2], mouth: "wave" },
  shock: { eye: ["shock", "shock"], brow: [-7, -6], mouth: "O" },
  relief: { eye: ["happy", "happy"], brow: [-2, 1], mouth: "smileWide" },
  relief_open: { eye: ["happy", "happy"], brow: [-2, 1], mouth: "grin" },
  dazed: { eye: ["spiral", "spiral"], brow: [-3, 2], mouth: "wave" },
  pained: { eye: ["squeeze", "lid"], brow: [-3, 2], mouth: "teeth" },
  smile: { eye: ["dot", "dot"], brow: [0, -1], mouth: "smirk" },
  smile_closed: { eye: ["happy", "happy"], brow: [0, -1], mouth: "smile" },
  wink: { eye: ["dot", "happy"], brow: [0, -4], mouth: "grin" },
  blank: { eye: ["dot", "dot"], brow: [0, 0], mouth: "dash" },
  lick: { eye: ["dot", "dot"], brow: [0, -1], mouth: "lick" },
};
const halfLid = (k: EyeK): EyeK => (k === "dot" || k === "small" ? "lid" : k === "lid" ? "slit" : k === "shock" ? "shockHalf" : k);
const eyeKind = (k: EyeK, lid: number): EyeK =>
  lid >= 1 && k !== "happy" && k !== "squeeze" && k !== "spiral" ? "dash" : lid > 0 ? halfLid(k) : k;
const lidOf = (b: boolean | number | undefined) => (b === true ? 1 : Number(b) || 0);

const eye = (p: Pen, kind: EyeK, x: number, ey: number, u: number, side: number, look: number, skin: string) => {
  const lx = x + look * 3 * u, lw = Math.max(4.4, 0.95 * IW) * u;
  switch (kind) {
    case "dot": p.ell(lx, ey, 4.4 * u, 6 * u, INK, 0); break;
    case "small": p.ell(lx, ey, 3 * u, 4.4 * u, INK, 0); break;
    case "lid": p.ell(lx, ey - u, 7 * u, 6 * u, INK, 0, 0, 180); p.stroke([[x - 9 * u, ey - u], [x + 9 * u, ey - u]], lw); break;
    case "slit": p.ell(lx, ey, 7 * u, 2.6 * u, INK, 0, 0, 180); p.stroke([[x - 9 * u, ey], [x + 9 * u, ey]], lw); break;
    case "happy": p.arc(x, ey + 3 * u, 8 * u, 6 * u, 200, 340, lw); break;
    case "dash": p.stroke([[x - 8.5 * u, ey], [x + 8.5 * u, ey]], lw); break;
    case "squeeze": p.stroke([[x + 6 * u * side, ey - 5 * u], [x - 6 * u * side, ey], [x + 6 * u * side, ey + 5 * u]], lw); break;
    case "shock": case "shockHalf":
      p.ell(x, ey, 11 * u, 11 * u, WHITE, 2.6 * u); p.dot(lx - side * 1.5 * u, ey + 1.5 * u, 3 * u);
      if (kind === "shockHalf") { p.ell(x, ey, 11 * u, 11 * u, skin, 0, 180, 360); p.stroke([[x - 11 * u, ey], [x + 11 * u, ey]], 2.6 * u); }
      break;
    default: {
      const s: P2[] = [];
      for (let t = 1; t < 15; t++) s.push([x + Math.cos(t * 0.9) * t * 0.55 * u, ey + Math.sin(t * 0.9) * t * 0.55 * u]);
      p.stroke(s, 2.4 * u);
    }
  }
};

/** open "D" mouth with a white teeth band (+ tongue) */
const dmouth = (p: Pen, mx: number, y: number, rx: number, ry: number, u: number, tongue = false) => {
  p.ell(mx, y, rx, ry, MOUTH, 0, 0, 180);
  p.clip([[mx - rx, y], [mx + rx, y], [mx + rx, y + 3 * u], [mx - rx, y + 3 * u]], () => p.ell(mx, y, rx, ry, WHITE, 0, 0, 180));
  if (tongue) p.ell(mx + 2 * u, y + 0.62 * ry, 0.4 * rx, 0.28 * ry, TONGUE, 0);
  p.ell(mx, y, rx, ry, null, 3 * u, 0, 180);
};

const mouth = (p: Pen, kind: MouthK, mx: number, my: number, u: number, k = 1) => {
  const mw = Math.max(4.4, 0.95 * IW) * u;
  switch (kind) {
    case "dash": p.stroke([[mx - 5.5 * u * k, my], [mx + 5.5 * u * k, my - 0.8 * u]], mw); break;
    case "frown": p.arc(mx, my + 3 * u, 6.5 * u * k, 3.5 * u, 200, 340, mw); break;
    case "smirk": p.arc(mx + u, my - 3 * u, 7 * u * k, 4 * u, 10, 150, mw); break;
    case "smile": p.arc(mx, my - 3 * u, 8 * u * k, 4.5 * u, 20, 160, mw); break;
    case "smileWide": p.arc(mx, my - 4 * u, 11 * u * k, 6 * u, 15, 165, mw); break;
    case "grin": dmouth(p, mx, my - u, 12 * u * k, 8 * u, u); break;
    case "laugh": dmouth(p, mx, my, 16 * u * k, 11 * u, u, true); break;
    case "o": p.ell(mx + 4 * u, my, 3.5 * u, 4 * u, MOUTH, 2.8 * u); break;
    case "O": p.ell(mx, my + 2 * u, 9 * u * k, 11 * u, MOUTH, 3.2 * u); break;
    case "wave": { const s: P2[] = []; for (let i = 0; i <= 12; i++) s.push([mx - 9 * u * k + i * 1.5 * u * k, my + 1.5 * u * Math.sin(i * 1.3)]); p.stroke(s, 4.4 * u); break; }
    case "teeth":
      p.poly([[mx - 12 * u * k, my - 4 * u], [mx + 12 * u * k, my - 4 * u], [mx + 11 * u * k, my + 4 * u], [mx - 11 * u * k, my + 4 * u]], WHITE, 3 * u);
      for (const j of [-1, 0, 1]) p.stroke([[mx + j * 6 * u * k, my - 4 * u], [mx + j * 6 * u * k, my + 4 * u]], 1.5 * u);
      break;
    case "lick": p.arc(mx, my - 3 * u, 8 * u * k, 4.5 * u, 20, 160, mw); p.ell(mx + 6 * u * k, my + 3 * u, 3.6 * u, 4.6 * u, TONGUE, 2.4 * u); break;
  }
};

/** face v2 (front / 3-4). u = 1 % of the head path width W. Eyes 26u apart on the centre line, brows 20u up, mouth 20u
 *  down, everything slid toward the facing side. No blush, no catchlights. */
/** set by the body drawings: this head wears an eye mask */
let MASK = false;
const maskBand = (p: Pen, xs: number[], y: number, u: number, skin: string) => {
  for (const x of xs) p.ell(x, y, 20 * u, 15 * u, INK, 0); p.ell((xs[0] + xs[1]) / 2, y, 36 * u, 9 * u, INK, 0);
  for (const x of xs) p.ell(x, y, 10 * u, 8 * u, skin, 0);
};
export const faceFront = (p: Pen, cx: number, cy: number, W: number, expr: Expr, facing: number, look: number, lid: number, brim: boolean,
  skin: string, moustache?: string, stout = false) => {
  const u = W / 100, F = FACE[expr], fx = cx + 7 * u * facing;
  cy += 4 * u;
  const ex = (F.eye[0] === "shock" ? 12 : 13) * u, ey = cy;
  if (MASK) maskBand(p, [fx - ex, fx + ex], ey, u, skin);
  for (const side of [-1, 1]) {
    const x = fx + side * ex;
    const kind = eyeKind(F.eye[(facing ? side === facing : side > 0) ? 1 : 0], lid);
    eye(p, kind, x, ey, u, side, look, skin);
    const [dI, dO] = F.brow, by = ey - (CAP ? 15 : brim ? 17 : 20) * u;
    if (kind === "shock" || kind === "shockHalf") p.arc(x, by - (brim ? 0 : 0.5) * u, 9 * u, 3 * u, 200, 340, 4 * u);
    else browStroke(p, [x - side * 8.5 * u, by + dI * u], [x + side * 9.5 * u, by + dO * u], u);
  }
  const mx = cx + 8 * u * facing, my = cy + 20 * u;
  mouth(p, F.mouth, mx, my, u);
  if (moustache) for (const s of [-1, 1])
    { const A: P2 = [mx + s * 3 * u, cy + 12 * u], B: P2 = [mx + s * 16 * u, cy + 14 * u]; taper(p, A, B, 12 * u, 6.5 * u, INK); taper(p, A, B, 8 * u, 3 * u, moustache); }
  if (expr === "nervous") p.ell(cx + 40 * u * (facing || 1), cy - 22 * u, 3 * u, 5 * u, "#9fd4ff", 2 * u);
};

/** profile face (facing screen-right): one eye, brow, nose tick, mouth near the front edge; no skin bump nose, no ear */
const faceSide = (p: Pen, hx: number, hy: number, W: number, expr: Expr, lid: number, brim: boolean, skin: string, moustache?: string, stout = false) => {
  const u = W / 100, F = FACE[expr], ey = hy + 4 * u;
  if (MASK) maskBand(p, [hx + 13 * u, hx + 35 * u], ey, u, skin);
  for (const [ex, front] of [[hx + 13 * u, 0], [hx + 35 * u, 1]] as const) {
    const kind = eyeKind(F.eye[front], lid), side = front ? 1 : -1, by = ey - (CAP ? 15 : brim ? 17 : 20) * u, [dI, dO] = F.brow, w = front ? 7 : 9;
    eye(p, kind, ex, ey, u * (front ? 0.92 : 1), side, 0.5, skin);
    if (kind === "shock" || kind === "shockHalf") p.arc(ex, by - (brim ? 0 : 0.5) * u, w * u, 3 * u, 200, 340, 4 * u);
    else browStroke(p, [ex - side * w * u, by + dI * u], [ex + side * w * u, by + dO * u], u);
  }
  mouth(p, F.mouth, hx + 27 * u, ey + 20 * u, u, 0.8);
  if (moustache) for (const s of [-1, 1]) { const A: P2 = [hx + 27 * u + s * 3 * u, ey + 12 * u], B: P2 = [hx + 27 * u + s * 13 * u, ey + 14 * u]; taper(p, A, B, 12 * u, 6.5 * u, INK); taper(p, A, B, 8 * u, 3 * u, moustache); }
  if (expr === "nervous") p.ell(hx - 30 * u, hy - 14 * u, 3 * u, 5 * u, "#9fd4ff", 2 * u);
};

// ---------------- hats ----------------
const BONNET = "#e9cf8f", BONNET_BRIM = "#d6b46a";
/** parts of a hat that sit behind the head (bonnet) */
const hatBehind = (p: Pen, o: Outfit, H: Blob, cx: number, hc: number, light: number, thick: number, ow: number, side: boolean) => {
  if (o.hair && (o.long || o.tails)) {
    const c = o.hair, u = H.a / 50, dx = side ? -10 * u : 0;
    if (o.long) {
      for (const s of side ? [-1] : [-1, 1]) { // two locks falling past the jaw to the shoulders, open under the chin
        const X = (k: number) => cx + dx + s * k * H.a, Y = (k: number) => hc + k * H.b;
        const lk = [...curve([X(0.7), Y(-0.45)], [X(1.17), Y(0.1)], [X(1.13), Y(0.95)]), ...curve([X(1.13), Y(0.95)], [X(1.12), Y(1.36)], [X(0.94), Y(1.5)]), ...curve([X(0.94), Y(1.5)], [X(0.7), Y(1.2)], [X(0.6), Y(0.55)])];
        p.shadedFill(lk, c, mul(c, SH_CLOTH), light, H.a * 0.8); p.poly(lk, null, ow * 0.95);
      }
    } else for (const s of side ? [-1] : [-1, 1]) {
      const tl = ellPts(cx + s * 1.22 * H.a + (side ? 6 * u : 0), hc + 0.28 * H.b, 15 * u, 25 * u, 0, 360, -s * 16);
      p.shadedFill(tl, c, mul(c, SH_CLOTH), light, 24 * u); p.inkRing(tl, ow * 0.8, thick);
      p.dot(cx + s * 1.06 * H.a + (side ? 4 * u : 0), hc - 0.06 * H.b, 7 * u, INK); p.dot(cx + s * 1.06 * H.a + (side ? 4 * u : 0), hc - 0.06 * H.b, 5 * u, "#e0663a");
    }
  }
  if (o.hat !== "bonnet") return;
  const bb = blobPts(cx - (side ? 12 : 0) * (H.a / 50), hc - 0.07 * 2 * H.b, { ...H, a: H.a * 1.17, b: H.b * 1.13, asym: 0, egg: 0.04, seed: H.seed + 3 });
  p.shadedFill(bb, BONNET, mul(BONNET, SH_CLOTH), light, H.a * 1.17);
  p.inkRing(bb, ow * 0.85, thick);
};

/** a huge swept-up quiff: a tapering tube of hair that stands on the head, sways, and can flop down over one side */
const quiff = (p: Pen, o: Outfit, H: Blob, cx: number, hc: number, light: number, ow: number, [sw, flop]: [number, number]) => {
  const HH = 2 * H.b, W = 2 * H.a, u = W / 100, n = 14, c: P2[] = [], L: P2[] = [], Rr: P2[] = [], len = (0.86 + 0.08 * flop) * HH;
  let x = cx - 0.04 * W, y = hc - H.b + 0.2 * HH;
  for (let i = 0; i <= n; i++) {
    const t = i / n, a = rad(-90 - 34 * (1 - flop) - 14 * flop + sw * 16 * t + 165 * t ** 1.4 * (1 - flop) + flop * (18 + 215 * Math.min(1, t * 1.15) ** 1.2)), r = W * (0.2 * (1 - t) ** 0.6 + 0.21) * (t > 0.86 ? Math.sqrt(Math.max(0.05, 1 - ((t - 0.86) / 0.15) ** 2)) : 1) * (1 - 0.18 * flop);
    c.push([x, y]); L.push([x + Math.sin(a) * r, y - Math.cos(a) * r]); Rr.push([x - Math.sin(a) * r, y + Math.cos(a) * r]);
    x += (Math.cos(a) * len) / n; y += (Math.sin(a) * len) / n;
  }
  const pts = [...L, ...Rr.reverse()], col = o.hair!;
  p.shadedFill(pts, col, mul(col, SH_CLOTH), light, 0.6 * W);
  p.path(pts, false); p.g.lineWidth = ow; p.g.strokeStyle = INK; p.g.lineJoin = p.g.lineCap = "round"; p.g.stroke();
  for (const k of [-0.42, 0.1, 0.55]) p.stroke(c.slice(3, n - 1).map(([a, b], i) => [a + (L[i + 3][0] - a) * k, b + (L[i + 3][1] - b) * k] as P2), 2.6 * u, mix(col, INK, 0.55));
};

const hatOn = (p: Pen, o: Outfit, hp: P2[], H: Blob, cx: number, hc: number, light: number, seed: number, facing: number, side: boolean, back = false) => {
  const W = 2 * H.a, HH = 2 * H.b, u = W / 100, crown = hc - H.b, ow = 0.95 * IW * u;
  const a = H.rot + rad(4 * (rnd(seed, 20) - 0.5)); // tilt with the head, +-2 deg extra
  const R = (pts: P2[]) => rotPts(pts, a, cx, hc);
  const sag = (yb: number, wb: number): P2[] => {
    const base: P2[] = [];
    for (let i = 0; i <= 12; i++) { const t = i / 12; base.push([cx + wb * (2 * t - 1), yb + 3 * u * (1 - (2 * t - 1) ** 2)]); }
    return base;
  };
  if (o.hat === "hair" || o.hat === "cap") {
    const [X, Y] = p.P(cx, hc), yaw = back ? 180 : side ? 48 : 20 * facing + (facing ? 0 : 9 * LOOK);
    drawTop(p.g, o.hat === "cap" ? "cap" : "mop", o.hat === "cap" ? o.cap! : o.hair!, X, Y, H.a, (p.rot ? p.rot[0] : 0) + H.rot, yaw, rnd(seed, 23) < 0.5, light, ow);
    return;
  }
  if (o.hat === "shako" || o.hat === "shako_tall") {
    const tall = o.hat === "shako_tall", yb = crown + 0.25 * HH, ht = (tall ? 0.66 : 0.56) * HH, wb = 46 * u, wt = 52 * u;
    const body = R([...sag(yb, wb).reverse(), [cx - wt, yb - ht], [cx + wt, yb - ht]]);
    p.shadedFill(body, "#3a3d47", "#24262d", light, wt, 0.4);
    if (tall) p.clip(body, () => p.band(R([[cx - wt - 5 * u, yb - ht + 0.07 * HH], [cx + wt + 5 * u, yb - ht + 0.07 * HH]]), "#e8c45a", 0.06 * HH, 1.5 * u));
    p.poly(body, null, ow);
    const deg = (a * 180) / Math.PI;
    if (side) {
      p.poly(R([[cx + 36 * u, yb - 1 * u], [cx + 60 * u, yb + 8 * u], [cx + 34 * u, yb + 6 * u]]), "#16171b", 2.5 * u);
      const [tx, ty] = R([[cx + 24 * u, yb - ht - 6 * u]])[0];
      p.ell(tx, ty, 7 * u, 7 * u, "#2b7a4b", 2.5 * u);
    } else {
      const [px, py] = R([[cx + 3 * u * facing, yb + 3 * u]])[0];
      p.ell(px, py, 34 * u, 0.045 * HH, "#16171b", 2.5 * u, 0, 180, deg); // peak
      const [bx, by] = R([[cx, yb - 0.45 * ht]])[0];
      p.ell(bx, by, 7 * u, 6 * u, tall ? "#e8c45a" : "#c9ccd2", 2 * u, 0, 360, deg); // badge plate
      p.arc(bx, by, 3.5 * u, 2.8 * u, 200, 500, 1.6 * u);
      const [tx, ty] = R([[cx, yb - ht - 6 * u]])[0];
      p.ell(tx, ty, 7 * u, 7 * u, "#2b7a4b", 2.5 * u); // green tuft
    }
  } else if (o.hat === "hair" && back) {
    const up = hp.map(([x, y]) => { const d = (Math.atan2(x - cx, hc - y) * 180) / Math.PI, m = 1.07 + 0.13 * Math.exp(-(((d + 19) / 7.5) ** 2)) + 0.2 * Math.exp(-((d / 8) ** 2)) + 0.12 * Math.exp(-(((d - 20) / 7.5) ** 2)); return [cx + (x - cx) * m, hc + (y - hc) * m] as P2; }).filter(([, y]) => y < hc).sort((q, r) => Math.atan2(q[0] - cx, hc - q[1]) - Math.atan2(r[0] - cx, hc - r[1]));
    const g = p.g; p.shadedFill(up, o.hair!, mul(o.hair!, SH_CLOTH), light, H.a); g.lineCap = g.lineJoin = "round"; p.path(up, false); g.strokeStyle = INK; g.lineWidth = ow; g.stroke();
  } else if (o.hat === "hair") {
    const f = side ? 1 : facing, col = o.hair!, tilt0 = (rnd(seed, 22) - 0.5) * 14;
    // hairline height at x (-1..1 across the head): high over the brows, low at the temples / at the back in the side view
    const line = (t: number) => crown + (side ? 0.3 + 0.3 * clamp((0.35 - t) / 1.35, 0, 1) ** 1.3 : 0.27 + 0.16 * Math.abs(t - 0.12 * f) ** 2.2) * HH;
    const lump = (d: number) => { let m = 1.07; for (const [c, w, h] of [[-19, 7.5, 0.13], [0, 8, 0.2], [20, 7.5, 0.12]]) m += h * Math.exp(-(((d - c - tilt0) / w) ** 2)); return m; };
    const up = hp.map(([x, y]) => { const m = lump((Math.atan2(x - cx, hc - y) * 180) / Math.PI); return [cx + (x - cx) * m, hc + (y - hc) * m] as P2; })
      .filter(([x, y]) => y < line((x - cx) / H.a)).sort((q, r) => Math.atan2(q[0] - cx, hc - q[1]) - Math.atan2(r[0] - cx, hc - r[1]));
    if (up.length < 3) return;
    const [xl] = up[0], [xr] = up[up.length - 1], teeth = 9, low: P2[] = [];
    for (let i = 0; i <= teeth * 2; i++) {
      const t = i / (teeth * 2), x = xr + (xl - xr) * t;
      low.push([x, line((x - cx) / H.a) + (i === 0 || i === teeth * 2 ? 3 * u : i % 2 ? 1 : -1) * (2.1 + 1.3 * rnd(seed, 30 + i)) * (i === 0 || i === teeth * 2 ? 0.5 : u)]);
    }
    const all = [...up, ...low], g = p.g, L = [Math.cos(light), Math.sin(light)];
    const [gx, gy] = p.P(cx + L[0] * 0.5 * H.a, hc - 0.35 * H.b + L[1] * 0.45 * H.b);
    const gr = g.createRadialGradient(gx, gy, 0, gx, gy, 1.7 * H.a);
    gr.addColorStop(0, mix(col, "#ffffff", 0.24)); gr.addColorStop(0.3, col); gr.addColorStop(0.62, col); gr.addColorStop(1, mul(col, SH_FELT));
    p.path(all, true); g.fillStyle = gr; g.fill();
    for (const d of [-9, 11]) { // creases between the tufts
      const q = rad(d + tilt0), r0 = 1.12 * H.b, r1 = 0.84 * H.b;
      p.stroke([[cx + Math.sin(q) * r0, hc - Math.cos(q) * r0], [cx + Math.sin(q + 0.05) * r1, hc - Math.cos(q + 0.05) * r1]], 1.7 * u, mix(col, INK, 0.6));
    }
    p.poly(all, null, ow);
  } else if (o.hat === "cap") {
    const cut = crown + 0.3 * HH;
    const keep = (x: number, y: number) => y < cut;
    // start the arc at the first kept point after a dropped one, so the kept run is contiguous and the cut closes it
    const n = hp.length, startIdx = Math.max(0, hp.findIndex(([x, y], i) => keep(x, y) && !keep(hp[(i + n - 1) % n][0], hp[(i + n - 1) % n][1])));
    const arc = [...hp.slice(startIdx), ...hp.slice(0, startIdx)].filter(([x, y]) => keep(x, y))
      .map(([x, y]) => [cx + (x - cx) * 1.03, hc + (y - hc) * 1.03] as P2);
    if (arc.length < 3) return;
    const col = o.cap!;
    p.shadedFill(arc, col, mul(col, SH_FELT), light, H.a, 0.35);
    p.poly(arc, null, ow);
    {
      const deg = (a * 180) / Math.PI;
      if (side) p.poly(R([[cx + 40 * u, cut - 2 * u], [cx + 74 * u, cut + 4 * u], [cx + 40 * u, cut + 6 * u]]), shade(col, 0.8), ow);
      else {
        const s = facing || (rnd(seed, 21) < 0.5 ? -1 : 1), [px, py] = R([[cx + s * 4 * u, cut + 1.5 * u]])[0];
        p.ell(px, py, 32 * u, 0.06 * HH, shade(col, 0.8), ow, 0, 180, deg);
      }
    }
  } else if (o.hat === "fedora" || o.hat === "hardhat") {
    const hard = o.hat === "hardhat", yb = crown + 0.24 * HH, ht = (hard ? 0.36 : 0.42) * HH, wb = (hard ? 0.52 : 0.4) * W, col = o.cap!;
    const top: P2[] = hard ? ellPts(cx, yb, wb, ht, 180, 360) : [[cx - wb, yb], [cx - wb * 0.86, yb - ht * 0.85], [cx - wb * 0.5, yb - ht], [cx, yb - ht * 0.84], [cx + wb * 0.5, yb - ht], [cx + wb * 0.86, yb - ht * 0.85], [cx + wb, yb]];
    const body = R(top);
    p.shadedFill(body, col, mul(col, SH_FELT), light, wb, 0.4);
    if (hard) p.clip(body, () => p.band(R([[cx, yb], [cx, yb - ht * 1.1]]), mix(col, "#ffffff", 0.25), 0.13 * W, 0.8 * u));
    else p.clip(body, () => p.band(R([[cx - wb * 1.1, yb - 0.09 * HH], [cx + wb * 1.1, yb - 0.09 * HH]]), shade(col, 0.45), 0.1 * HH, 0));
    p.poly(body, null, ow);
    const [bx, by] = R([[cx + (hard && !back ? (side ? 10 * u : 2 * u * facing) : 0), yb + u]])[0];
    p.ell(bx, by, (hard ? 0.56 : 0.64) * W, (hard ? 0.05 : 0.065) * HH, shade(col, 0.86), ow, 0, 360, (a * 180) / Math.PI);
  } else if (o.hat === "tophat") {
    const yb = crown + 0.22 * HH, ht = 0.8 * HH, wb = 0.31 * W, wt = 0.33 * W, col = "#2e2a36";
    const body = R([...sag(yb, wb).reverse(), [cx - wt, yb - ht], [cx + wt, yb - ht]]);
    p.shadedFill(body, col, mul(col, SH_FELT), light, wt, 0.4);
    p.clip(body, () => p.band(R([[cx - wt - 4 * u, yb - 0.13 * HH], [cx + wt + 4 * u, yb - 0.13 * HH]]), shade(o.jacket, 0.9), 0.14 * HH, 0.8 * u));
    p.poly(body, null, ow);
    const [bx, by] = R([[cx, yb + 1 * u]])[0];
    p.ell(bx, by, 0.45 * W, 0.05 * HH, "#1d1b22", ow, 0, 360, (a * 180) / Math.PI);
  } else if (o.hat === "bonnet") {
    const [bx, by] = R([[cx + (side ? 6 * u : 0), crown + 0.16 * HH]])[0];
    p.arc(bx, by, 0.5 * W, 0.2 * HH, 200, 340, 7 * u, BONNET_BRIM);
    p.arc(bx, by, 0.5 * W + 3.5 * u, 0.2 * HH + 3.5 * u, 200, 340, 1.2 * u);
    const cy = hc + H.b * 0.98;
    p.stroke([[cx - 14 * u, cy - 4 * u], [cx, cy + 2 * u], [cx + 14 * u, cy - 4 * u]], 2 * u, BONNET_BRIM);
  }
};

// ---------------- bodies ----------------
export type Arms = [P2[], P2[]];
/** held prop; for the hammer the number is the strike 0 (raised) .. 1 (struck) */
export type Prop = null | "icecream" | "shako" | ["hammer", number];

const BUILD: Record<Build, { a: number; torso: number; legs: number; tw: number }> = {
  adult: { a: 134, torso: 0.92, legs: 1.25, tw: 0.62 },
  stout: { a: 134, torso: 0.95, legs: 1.2, tw: 0.74 },
  kid: { a: 124, torso: 0.72, legs: 0.85, tw: 0.58 },
};

export type Tool = "scissors" | "pliers" | "lancet" | "bowl" | "cloth" | "fist" | "open" | "tooth" | "none" | "glass" | "mini" | "paper" | "pinch" | "comb" | "spanner";
export type ArmCtl = { dx: number; dy: number; bend?: number; tool?: Tool; k?: number; front?: boolean; /** not drawn (another card draws this arm) */ hide?: boolean };
export type FrontOpts = {
  phase?: number; expr?: Expr; mode?: "march" | "stroll" | "stand" | "sit" | "fall" | "chair"; look?: number; blink?: boolean | number; lift?: number;
  prop?: Prop; tilt?: number; headTilt?: number; wave?: number;
  /** sit mode only: 1 = still standing, 0 = seated (sitting down in between) */
  squat?: number;
  /** custom arms: hand offset from the shoulder in head-heights (x toward the arm's own side, y down), elbow bend, tool in hand */
  armR?: ArmCtl; armL?: ArmCtl; veins?: number; sweat?: number; pockets?: number; flap?: number;
  /** canvas angle the key light comes FROM (painted crescent + thick outline side) */
  light?: number; facing?: -1 | 0 | 1; seed?: number; ink?: number;
  /** seen from behind: hair instead of a face */ back?: boolean;
  /** quiff hair: [sway -1..1, flop 0 = standing tall .. 1 = hanging down] */ quiff?: [number, number];
};

const footStroke = (p: Pen, a: P2, b0: P2, w: number, col: string) => {
  const b: P2 = [a[0] + (b0[0] - a[0]) * 0.62, a[1] + (b0[1] - a[1]) * 0.62 - 0.28 * w]; a = [a[0], a[1] - 0.28 * w];
  if (col !== INK) p.stroke([a, b], w + 3, INK);
  p.stroke([a, b], w, col);
};

/** a tool held in a hand at (hx, hy); side = which way the arm points, k = tool action 0..1 (scissors open/shut, pliers pull) */
const tool = (p: Pen, t: Tool, hx: number, hy: number, u: number, side: number, k: number, elbow: P2) => {
  const ang = Math.atan2(hy - elbow[1], hx - elbow[0]); // forearm direction
  const R = (pts: P2[]) => rotPts(pts, ang, hx, hy);
  const steel = "#c3c9d3", steelD = "#8d949e";
  if (t === "scissors") {
    const op = rad(8 + 26 * (1 - k));
    for (const s of [-1, 1]) {
      const bl = rotPts([[hx + 6 * u, hy], [hx + 40 * u, hy - 2.5 * u], [hx + 40 * u, hy + 1 * u], [hx + 6 * u, hy + 4 * u]], ang + s * op / 2, hx, hy);
      p.poly(bl, steel, 1.8 * u);
      const ring = rotAbout([hx - 9 * u, hy + s * 6 * u], ang + s * op / 2, [hx, hy]);
      p.ell(ring[0], ring[1], 6 * u, 4.5 * u, null, 2.4 * u);
      p.ell(ring[0], ring[1], 6 * u, 4.5 * u, "#e0663a", 1.6 * u);
    }
    p.dot(hx, hy, HD() * u);
  } else if (t === "pliers") {
    const op = rad(6 + 16 * (1 - k));
    for (const s of [-1, 1]) {
      const jaw = rotPts([[hx + 4 * u, hy - 2 * u], [hx + 30 * u, hy - 3 * u], [hx + 32 * u, hy + 1 * u], [hx + 4 * u, hy + 3 * u]], ang + s * op / 2, hx, hy);
      p.poly(jaw, steelD, 1.8 * u);
      const hd = rotPts([[hx - 4 * u, hy - 2 * u], [hx - 26 * u, hy - 3 * u], [hx - 26 * u, hy + 3 * u], [hx - 4 * u, hy + 2 * u]], ang - s * op, hx, hy);
      p.poly(hd, "#6d4a32", 1.6 * u);
    }
    if (k > 0.5) { const tp = rotAbout([hx + 34 * u, hy], ang, [hx, hy]); p.ell(tp[0], tp[1], 5 * u, 6 * u, "#fbf6ea", 1.6 * u); }
    p.dot(hx, hy, HD() * u);
  } else if (t === "lancet") {
    p.poly(R([[hx + 2 * u, hy - 2 * u], [hx + 24 * u, hy - 1 * u], [hx + 30 * u, hy], [hx + 24 * u, hy + 1.5 * u], [hx + 2 * u, hy + 2 * u]]), steel, 1.6 * u);
    p.poly(R([[hx - 2 * u, hy - 3 * u], [hx - 16 * u, hy - 3 * u], [hx - 16 * u, hy + 3 * u], [hx - 2 * u, hy + 3 * u]]), "#e9dcc0", 1.6 * u);
    p.dot(hx, hy, HD() * u);
  } else if (t === "bowl") {
    // brass bowl carried level in the hand, rim facing up
    const by = hy - 4 * u;
    p.poly([[hx - 30 * u, by], [hx + 30 * u, by], [hx + 22 * u, by + 16 * u], [hx - 22 * u, by + 16 * u]], "#d9a43a", 2.2 * u);
    p.ell(hx, by, 30 * u, 6 * u, "#f0c95e", 2.2 * u);
    if (k > 0) p.ell(hx, by + 0.5 * u, 22 * u * Math.min(1, k), 3.6 * u * Math.min(1, k), "#b8323a", 0);
    p.dot(hx, hy + 8 * u, 5.5 * u);
  } else if (t === "cloth") {
    // bandage strips draped over the hand: white with red stains
    for (let i = 0; i < 3; i++) {
      const x0 = hx - 10 * u + i * 9 * u, len = (46 + 10 * i) * u;
      const pts: P2[] = [[x0 - 4 * u, hy - 2 * u], [x0 + 4 * u, hy - 2 * u], [x0 + 5 * u + 3 * u * Math.sin(i + k * 6), hy + len], [x0 - 3 * u + 3 * u * Math.sin(i + k * 6), hy + len]];
      p.poly(pts, "#f6f1e6", 1.8 * u);
      p.ell(x0 + 0.5 * u, hy + len * (0.45 + 0.15 * i), 3.2 * u, 5 * u, "#c8323a", 0);
    }
    p.dot(hx, hy, HD() * u);
  } else if (t === "fist") {
    p.dot(hx, hy, 7.2 * u);
    if (k > 0) for (let i = 0; i < 3; i++) { const a2 = -Math.PI / 2 + (i - 1) * 0.6; p.stroke([[hx + Math.cos(a2) * 11 * u, hy + Math.sin(a2) * 11 * u], [hx + Math.cos(a2) * (11 + 8 * k) * u, hy + Math.sin(a2) * (11 + 8 * k) * u]], 1.8 * u); }
  } else if (t === "glass") {
    p.poly([[hx - 9 * u, hy - 26 * u], [hx + 9 * u, hy - 26 * u], [hx + 7 * u, hy + 4 * u], [hx - 7 * u, hy + 4 * u]], "#dcecf2", 2 * u);
    p.poly([[hx - 8 * u, hy - 17 * u], [hx + 8 * u, hy - 17 * u], [hx + 6.6 * u, hy + 3 * u], [hx - 6.6 * u, hy + 3 * u]], "#d98a4a", 0);
    p.dot(hx + side * -2 * u, hy, 5.5 * u);
  } else if (t === "mini") { // the tiny plastic table, held by its top
    for (const lx of [-9, 0, 9]) p.band([[hx + lx * u, hy - 12 * u], [hx + lx * 1.15 * u, hy + 6 * u]], "#f4f1ea", 3 * u, 1.3 * u, "round");
    p.ell(hx, hy - 13 * u, 17 * u, 5 * u, "#fbf9f4", 2 * u);
    p.dot(hx, hy - 2 * u, 5.5 * u);
  } else if (t === "paper") {
    p.poly([[hx - 4 * u, hy - 38 * u], [hx + 32 * u, hy - 34 * u], [hx + 30 * u, hy + 8 * u], [hx - 6 * u, hy + 5 * u]], "#f7f0de", 2 * u);
    for (let i = 0; i < 3; i++) p.stroke([[hx + 2 * u, hy - (29 - i * 7) * u], [hx + 25 * u, hy - (26.5 - i * 7) * u]], 1.4 * u, "#a99b86");
    p.ell(hx + 20 * u, hy - 3 * u, 6 * u, 6 * u, "#c8423a", 1.4 * u); p.dot(hx, hy, HD() * u);
  } else if (t === "pinch") { // thumb and finger almost touching
    p.dot(hx, hy, 6 * u); const g = (2.4 + 2 * k) * u;
    p.stroke([[hx, hy], [hx - 7 * u, hy - 8 * u], [hx - g, hy - 15 * u]], 3.6 * u); p.stroke([[hx, hy], [hx + 7 * u, hy - 8 * u], [hx + g, hy - 15 * u]], 3.6 * u);
  } else if (t === "comb") { // teeth toward the hair (up)
    p.poly([[hx - 7 * u, hy - 5 * u], [hx + side * -48 * u, hy - 9 * u], [hx + side * -48 * u, hy - 2 * u], [hx - 7 * u, hy + 3 * u]], "#e2404a", 2.4 * u);
    for (let i = 0; i < 6; i++) { const x = hx - side * (13 + i * 6.4) * u; p.stroke([[x, hy - 6 * u], [x, hy - 19 * u]], 4.2 * u); p.stroke([[x, hy - 6 * u], [x, hy - 18 * u]], 2 * u, "#e2404a"); }
    p.dot(hx, hy, HD() * u);
  } else if (t === "spanner") {
    p.band(R([[hx - 22 * u, hy], [hx + 58 * u, hy]]), steelD, 9 * u, 2.4 * u, "round");
    p.poly(R([[hx + 52 * u, hy - 9 * u], [hx + 66 * u, hy - 18 * u], [hx + 84 * u, hy - 15 * u], [hx + 72 * u, hy - 5 * u], [hx + 72 * u, hy + 5 * u], [hx + 84 * u, hy + 15 * u], [hx + 66 * u, hy + 18 * u], [hx + 52 * u, hy + 9 * u]]), steel, 2.4 * u);
    p.dot(hx, hy, HD() * u);
  } else if (t === "none") {
  } else if (t === "tooth") {
    p.dot(hx, hy, HD() * u);
  } else p.dot(hx, hy, HD() * u);
};

export const bodyFront = (p: Pen, o: Outfit, opts: FrontOpts) => {
  LOOK = opts.look ?? 0; CAP = o.hat === "cap";
  MASK = !!o.mask;
  const { phase = 0, expr = "neutral", mode = "march", look = 0, blink = false, lift = 60, prop = null, tilt = 0, headTilt = 0, wave,
    light = DEF_LIGHT, facing = 0, seed = 1, armR, armL, veins = 0, sweat = 0, pockets = 0, flap = 0, squat = 0, back = false } = opts;
  const Bd = BUILD[o.build ?? "adult"], skin = o.skin ?? SKIN, two = Math.PI * 2, lid = lidOf(blink);
  const H = headBlob(seed, Bd.a, facing), W = 2 * H.a, HH = 2 * H.b, u = W / 100;
  const tall = (1 + Bd.torso + Bd.legs) * HH, sole = 975;
  // body bob 5 % (march) / 3 % (stroll) of the height, lowest at contact (phase 0 and 0.5)
  const bob = mode === "march" ? 0.025 * tall * Math.cos(2 * two * phase) : mode === "stroll" ? 0.015 * tall * Math.cos(2 * two * phase) : 0;
  const torsoBot = mode === "sit" ? sole - (0.2 + (Bd.legs - 0.2) * squat) * HH : mode === "chair" ? sole - 0.98 * HH : sole - Bd.legs * HH + bob;
  const chin = torsoBot - Bd.torso * HH, hc = chin - H.b, crown = hc - H.b, hipY = torsoBot - 0.12 * HH;
  IW = opts.ink ?? INK_U;
  const thick = thickAngle(light), ow = IW * u;
  const legCol = INK, armCol = INK, footCol = INK;
  const legW = LW() * u, footW = Math.max(9.6, 2 * IW) * u;
  // ---- legs + feet (not rotated) ----
  p.rot = null;
  if (mode === "chair") {
    for (const side of [-1, 1]) {
      const h: P2 = [300 + side * 16 * u, hipY], k: P2 = [300 + side * 25 * u, hipY + 0.16 * HH], f: P2 = [300 + side * 27 * u, sole - 6 * u];
      p.stroke([h, k, f], legW, legCol);
      footStroke(p, [f[0] - side * 2 * u, f[1]], [f[0] + side * 12 * u, f[1] - 2 * u], footW, footCol);
    }
  } else if (mode === "sit") {
    for (const side of [-1, 1]) {
      const q = squat, out = Math.sin(Math.PI * q) * 12 * u; // knees go out on the way down
      const h: P2 = [300 + side * 15 * u, hipY], f: P2 = [300 + side * (44 - 22 * q) * u, sole - (8 - 4 * q) * u];
      const k: P2 = [300 + side * (36 - 16 * q) * u + side * out, (hipY + 0.2 * HH) * (1 - q) + ((hipY + f[1]) / 2) * q];
      p.stroke(curve(h, k, f), legW, legCol);
      footStroke(p, [f[0] - side * 2 * u, f[1]], [f[0] + side * 12 * u, f[1] - 5 * u], footW, footCol);
    }
  } else if (mode === "fall") {
    const legs: [P2, P2, P2][] = [
      [[300 - 15 * u, hipY], [300 - 46 * u, hipY + 0.5 * HH], [300 - 70 * u, hipY + 0.72 * HH]],
      [[300 + 15 * u, hipY], [300 + 50 * u, hipY + 0.45 * HH], [300 + 76 * u, hipY + 0.22 * HH]],
    ];
    legs.forEach(([h, k, f], i) => {
      p.stroke(curve(h, k, f), legW, legCol);
      footStroke(p, f, [f[0] + (i ? 14 : -14) * u, f[1] + (i ? -6 : 4) * u], footW, footCol);
    });
  } else if (o.dress) {
    for (const side of [-1, 1]) {
      const fx = 300 + side * 12 * u, fy = sole - 4 * u;
      p.stroke([[fx, sole - 0.4 * HH], [fx + side * u, fy]], legW, legCol);
      footStroke(p, [fx - side * 3 * u, fy], [fx + side * 12 * u, fy + u], footW, footCol);
    }
  } else {
    const L = mode === "march" ? lift * 1.25 : mode === "stroll" ? lift * 0.55 : 0;
    for (const [side, ph] of [[-1, 0], [1, 0.5]] as const) {
      const up = Math.max(0, Math.sin(two * (phase + ph))) * L;
      const hx = 300 + side * 15 * u, fx = 300 + side * 22 * u, fy = sole - 4 * u - up;
      const k: P2 = [(hx + fx) / 2 + side * (1.5 * u + up * 0.16), (hipY + fy) / 2 - up * 0.08];
      p.stroke(curve([hx, hipY], k, [fx, fy]), legW, legCol);
      footStroke(p, [fx - side * 3 * u, fy], [fx + side * 13 * u, fy + 0.5 * u], footW, footCol);
    }
  }
  // ---- upper body: rotates about the hips (tilt + a small weight-shift sway on every step) ----
  const sway = mode === "march" ? 1.6 * Math.sin(two * phase) : mode === "stroll" ? 1.0 * Math.sin(two * phase) : 0;
  const A = tilt + sway;
  p.rot = A ? [rad(A), 300, hipY] : null;
  const dress = !!o.dress && mode !== "sit" && mode !== "fall" && mode !== "chair";
  const T: Blob = { a: ((Bd.tw / 2) * W) / 1.06, b: 0.5 * (torsoBot - (chin - 0.25 * HH)), nTop: 2.2, nBot: 2.6, egg: o.build === "stout" ? 0.17 : 0.12,
    asym: 0.04 * facing, rot: 0, noise: 0.006, seed: seed + 7 };
  const tcx = 300 + 3 * u * facing, tcy = torsoBot - T.b, tp = blobPts(tcx, tcy, T);
  const sh = (side: number): P2 => [tcx + side * 0.85 * T.a, chin + 0.12 * HH];
  const hang = (side: number, fwd: number): [P2, P2, P2] => {
    const S = sh(side), ex = tcx + side * (1.12 * T.a + 4 * u);
    const hx = ex + side * 3 * u - side * 6 * u * Math.max(0, fwd) + side * 4 * u * Math.max(0, -fwd);
    return [S, [ex, S[1] + 0.48 * HH], [hx, chin + 1.04 * HH - Math.abs(fwd) * 9 * u]];
  };
  const sw = mode === "march" || mode === "stroll" ? Math.sin(two * phase) : 0;
  // rifle at the order: butt by the right hip, held by the hanging right hand, muzzle past the crown
  const R0: P2 = [300 + 47 * u, torsoBot + 0.12 * HH], R1: P2 = [300 + 64 * u, crown - 0.32 * HH];
  const rifle = !!o.rifle && (mode === "march" || mode === "stand" || mode === "stroll");
  type Arm = { pts: [P2, P2, P2]; front: boolean; side?: number; c?: ArmCtl };
  const arms: Arm[] = [];
  const custom = (side: number, c: ArmCtl): Arm => {
    const S = sh(side), Hd: P2 = [S[0] + side * c.dx * HH, S[1] + c.dy * HH];
    const mx = (S[0] + Hd[0]) / 2, my = (S[1] + Hd[1]) / 2, dl = Math.hypot(Hd[0] - S[0], Hd[1] - S[1]) || 1;
    const b = (c.bend ?? 0.25) * Math.max(0, 1.0 * HH - dl * 0.9);
    // elbow pushed outward/down, perpendicular to the shoulder-hand line
    let nx = -(Hd[1] - S[1]) / dl, ny = (Hd[0] - S[0]) / dl;
    if (nx * side < 0 || (Math.abs(nx) < 0.2 && ny < 0)) { nx = -nx; ny = -ny; }
    return { pts: [S, [mx + nx * b, my + ny * b], Hd], front: c.front ?? true, side, c };
  };
  if (armR || armL) {
    const l = armL ? custom(-1, armL) : mode === "chair" ? { pts: [sh(-1), [tcx - (1.1 * T.a + 6 * u), sh(-1)[1] + 0.4 * HH], [tcx - (1.15 * T.a + 8 * u), torsoBot + 0.02 * HH]] as [P2, P2, P2], front: false } : { pts: hang(-1, -sw), front: false };
    const r = armR ? custom(1, armR) : mode === "chair" ? { pts: [sh(1), [tcx + (1.1 * T.a + 6 * u), sh(1)[1] + 0.4 * HH], [tcx + (1.15 * T.a + 8 * u), torsoBot + 0.02 * HH]] as [P2, P2, P2], front: false } : { pts: hang(1, sw), front: false };
    arms.push(l, r);
  } else if (mode === "chair") for (const side of [-1, 1]) arms.push({ pts: [sh(side), [tcx + side * (1.1 * T.a + 6 * u), sh(side)[1] + 0.4 * HH], [tcx + side * (1.15 * T.a + 8 * u), torsoBot + 0.02 * HH]], front: false });
  else if (mode === "sit") for (const side of [-1, 1]) arms.push({ pts: [sh(side), [tcx + side * (1.1 * T.a + 6 * u), sh(side)[1] + 0.4 * HH], [tcx + side * (1.2 * T.a + 10 * u), torsoBot + 0.04 * HH]], front: false });
  else if (mode === "fall") for (const side of [-1, 1]) arms.push({ pts: [sh(side), [tcx + side * (1.15 * T.a + 12 * u), sh(side)[1] - 0.25 * HH], [tcx + side * (1.3 * T.a + 24 * u), sh(side)[1] - 0.68 * HH]], front: false });
  else {
    arms.push({ pts: prop === "shako" ? hang(-1, 0) : hang(-1, -sw), front: false });
    if (rifle) {
      const G = lerp2(R0, R1, 0.1);
      arms.push({ pts: [sh(1), [tcx + 1.12 * T.a + 5 * u, sh(1)[1] + 0.45 * HH], G], front: false });
    } else if (wave !== undefined) {
      const S = sh(1);
      arms.push({ pts: [S, [tcx + 1.1 * T.a + 10 * u + 3 * u * wave, S[1] - 0.22 * HH], [tcx + 1.18 * T.a + 16 * u + 12 * u * wave, S[1] - 0.6 * HH]], front: false });
    } else if (prop === "icecream") {
      const S = sh(1);
      arms.push({ pts: [S, [tcx + 1.05 * T.a + 4 * u, S[1] + 0.45 * HH], [tcx + 0.5 * T.a, S[1] + 0.4 * HH]], front: true });
    } else if (Array.isArray(prop)) {
      const S = sh(1), k = clamp(prop[1], 0, 1);
      const E = lerp2([tcx + 1.1 * T.a + 10 * u, S[1] - 0.15 * HH], [tcx + 1.2 * T.a + 10 * u, S[1] + 0.3 * HH], k);
      const Hd = lerp2([tcx + 1.15 * T.a + 14 * u, S[1] - 0.55 * HH], [tcx + 1.45 * T.a + 22 * u, S[1] + 0.35 * HH], k);
      arms.push({ pts: [S, E, Hd], front: true });
    } else arms.push({ pts: hang(1, sw), front: false });
  }
  const drawArm = (a: Arm) => {
    if (a.c?.hide) return;
    const pl = curve(a.pts[0], a.pts[1], a.pts[2]);
    p.stroke(a.pts, LW() * u, armCol);
    if (a.side === 1 && veins > 0) { // bulging veins: blue squiggles along the forearm, popping out with `veins`
      for (let j = 0; j < 3; j++) {
        const i0 = 4 + j * 2, A = pl[i0], B = pl[Math.min(pl.length - 1, i0 + 3)], nx = -(B[1] - A[1]), ny = B[0] - A[0], nl = Math.hypot(nx, ny) || 1;
        const off = (j - 1) * 2.2 * u * veins;
        const pts: P2[] = [];
        for (let k = 0; k <= 6; k++) { const t2 = k / 6, w = Math.sin(t2 * Math.PI * 2 + j) * 2.4 * u * veins; pts.push([A[0] + (B[0] - A[0]) * t2 + (nx / nl) * (off + w), A[1] + (B[1] - A[1]) * t2 + (ny / nl) * (off + w)]); }
        p.stroke(pts, 1.6 * u + 1.4 * u * veins, "#5b7fd8");
      }
    }
    const [hx, hy] = a.pts[2], tl = a.c?.tool, k = a.c?.k ?? 0, sd = a.side ?? 1;
    if (tl) tool(p, tl, hx, hy, u, sd, k, a.pts[1]);
    else p.dot(hx, hy, HD() * u);
  };
  if (o.cape) { // a hero cape streaming to screen left
    const w = (i: number) => 9 * u * Math.sin(flap * 6.283 + i * 1.7) * (i / 3), y0 = chin + 0.02 * HH;
    const c: P2[] = [[tcx + 0.7 * T.a, y0], [tcx - 0.8 * T.a, y0], [tcx - 1.5 * T.a - 14 * u, y0 + 0.4 * HH + w(1)], [tcx - 2.1 * T.a - 22 * u, y0 + 0.85 * HH + w(2)], [tcx - 2.3 * T.a - 30 * u, y0 + 1.3 * HH + w(3)],
      [tcx - 1.4 * T.a - 12 * u, y0 + 1.42 * HH - w(3)], [tcx - 0.5 * T.a, y0 + 1.5 * HH + w(2)], [tcx + 0.6 * T.a, y0 + 1.3 * HH]];
    p.gradFill(c, o.cape, mul(o.cape, SH_CLOTH), light); p.poly(c, null, ow * 0.9);
  }
  // behind the body: rifle, sword, arms
  if (rifle) {
    p.band([R0, R1], "#7a4b2a", 5 * u, 1.5 * u, "round");
    p.band([lerp2(R0, R1, 0.6), R1], "#8d949c", 2.4 * u, 1.2 * u, "round");
  }
  if (o.sword && mode !== "sit") {
    const s0: P2 = [tcx - 0.75 * T.a, torsoBot - 0.2 * HH];
    p.band([s0, [s0[0] - Math.sin(rad(25)) * 0.8 * HH, s0[1] + Math.cos(rad(25)) * 0.8 * HH]], "#c9ccd2", 3 * u, 1.2 * u, "round");
  }
  for (const a of arms) if (!a.front) drawArm(a);
  // torso / dress: shaded fill -> clothing clipped to it -> thick-thin ink ring
  if (dress) {
    const D: Blob = { a: 0.5 * W * 0.98, b: 0.5 * ((sole - 0.35 * HH) - (chin - 0.2 * HH)), nTop: 2.0, nBot: 3.0, egg: 0.35, asym: 0.03 * facing, rot: 0, noise: 0.006, seed: seed + 9 };
    const dp = blobPts(300, sole - 0.35 * HH - D.b, D);
    p.gradFill(dp, o.dress!, mul(o.dress!, SH_CLOTH), light);
    p.inkRing(dp, ow, thick);
    const Sw: Blob = { a: 0.37 * W, b: 0.3 * HH, nTop: 2.2, nBot: 2.4, egg: 0.1, asym: 0, rot: 0, noise: 0.006, seed: seed + 8 };
    const sp = blobPts(300, chin + 0.12 * HH, Sw);
    p.gradFill(sp, o.jacket, mul(o.jacket, SH_CLOTH), light);
    p.inkRing(sp, ow * 0.9, thick);
  } else {
    p.gradFill(tp, o.jacket, mul(o.jacket, SH_CLOTH), light);
    p.clip(tp, () => {
      if (o.belt) {
        for (const s of [-1, 1]) p.band([[tcx - s * 0.75 * T.a, chin - 0.05 * HH], [tcx + s * 0.8 * T.a, torsoBot - 0.1 * HH]], o.belt!, 5.5 * u, 1.8 * u);
        const xc = tcx + 0.025 * T.a, yc = chin - 0.05 * HH + (torsoBot - 0.1 * HH - (chin - 0.05 * HH)) * (0.75 / 1.55);
        p.poly([[xc - 3.5 * u, yc - 3.5 * u], [xc + 3.5 * u, yc - 3.5 * u], [xc + 3.5 * u, yc + 3.5 * u], [xc - 3.5 * u, yc + 3.5 * u]], "#d9dde0", 1.5 * u);
      }
      if (o.sash) p.band([[tcx - 1.3 * T.a, torsoBot - 0.32 * HH], [tcx + 1.3 * T.a, torsoBot - 0.32 * HH]], o.sash, 0.13 * HH, 1.8 * u);
      if (o.tie && !back) { const x = tcx + 3 * u * facing, y0 = chin - 0.02 * HH, y1 = chin + 0.62 * HH; p.poly([[x - 4 * u, y0], [x + 4 * u, y0], [x + 6 * u, y1 - 6 * u], [x, y1], [x - 6 * u, y1 - 6 * u]], o.tie, 2 * u); }
      if (o.buttons && !back) for (let i = 0; i < 4; i++) {
        const y = chin + 0.12 * HH + i * 0.2 * HH;
        if (o.sash && Math.abs(y - (torsoBot - 0.32 * HH)) < 0.08 * HH) continue;
        p.dot(tcx + 2 * u * facing, y, 2.2 * u + 0.8 * u, INK); p.dot(tcx + 2 * u * facing, y, 2.2 * u, o.buttons ?? shade(o.jacket, 0.7));
      }
    });
    if (o.sash) { const s = facing || 1; p.poly([[tcx + s * 0.55 * T.a, torsoBot - 0.3 * HH], [tcx + s * 0.75 * T.a, torsoBot + 0.05 * HH], [tcx + s * 0.45 * T.a, torsoBot + 0.02 * HH]], o.sash, 1.6 * u); }
    p.inkRing(tp, ow, thick);
  }
  if (o.bow && !back) { const x = tcx + 3 * u * facing, y = chin + 0.1 * HH; for (const s of [-1, 1]) p.poly([[x, y - 2 * u], [x + s * 15 * u, y - 8 * u], [x + s * 15 * u, y + 8 * u], [x, y + 2 * u]], o.bow, 2.2 * u); p.ell(x, y, 4 * u, 4.6 * u, o.bow, 2 * u); }
  if (pockets > 0) for (const s of [-1, 1]) { // empty pockets turned inside out
    const px = tcx + s * 0.82 * T.a, py = torsoBot - 0.3 * HH, L = 17 * u * pockets;
    p.poly([[px - 5 * u, py], [px + 5 * u, py], [px + s * 6 * u + 6 * u, py + L], [px + s * 6 * u - 6 * u, py + L]], "#f3ecdc", 1.8 * u);
  }
  // in front of the body: hands holding props
  for (const a of arms) if (a.front) {
    drawArm(a);
    const [hx, hy] = a.pts[2];
    if (prop === "icecream") {
      p.poly([[hx - 8 * u, hy - 12 * u], [hx + 8 * u, hy - 12 * u], [hx, hy + 7 * u]], "#e0a35a", 1.8 * u);
      p.ell(hx, hy - 19 * u, 11 * u, 10 * u, "#f7c6d9", 2.2 * u);
      p.dot(hx, hy, HD() * u);
    } else if (Array.isArray(prop)) {
      const ang = rad(-70 + 105 * clamp(prop[1], 0, 1));
      const Rh = (pts: P2[]) => rotPts(pts, ang, hx, hy);
      p.band(Rh([[hx, hy + 12 * u], [hx, hy - 44 * u]]), "#8a5a34", 5 * u, 1.5 * u, "round");
      p.poly(Rh([[hx - 12 * u, hy - 58 * u], [hx + 20 * u, hy - 58 * u], [hx + 20 * u, hy - 42 * u], [hx - 12 * u, hy - 42 * u]]), "#7d848c", 2.2 * u);
      p.dot(hx, hy, HD() * u);
    }
  }
  if (prop === "shako") { // carried by the left hand
    const [hx, hy] = arms[0].pts[2];
    p.poly([[hx - 14 * u, hy + 3 * u], [hx + 14 * u, hy + 3 * u], [hx + 16 * u, hy + 30 * u], [hx - 16 * u, hy + 30 * u]], "#3a3d47", 2.2 * u);
    p.ell(hx, hy + 31 * u, 3.5 * u, 3.5 * u, "#2b7a4b", 1.5 * u);
    p.dot(hx, hy, HD() * u);
  }
  // ---- head: rotates with the body, plus its own tilt about the chin ----
  const Ah = A + headTilt, [cpx, cpy] = rotAbout([300, chin], rad(A), [300, hipY]);
  p.rot = Ah ? [rad(Ah), 300, chin, cpx - 300, cpy - chin] : null;
  hatBehind(p, o, H, 300, hc, light, thick, ow, false);
  const hp = blobPts(300, hc, H);
  p.shadedFill(hp, skin, mul(skin, SH_SKIN), light, H.a);
  p.inkRing(hp, ow, thick);
  if (back && o.hat !== "hair") { // the back of the head: hair down to the neck
    const c = o.hair ?? "#5e3626", dk = mix(c, INK, 0.5);
    p.shadedFill(hp, c, mul(c, SH_CLOTH), light, H.a);
    p.clip(hp, () => { for (const k of [-0.55, -0.18, 0.2, 0.58]) p.stroke(curve([300 + k * 0.7 * H.a, hc + 0.05 * H.b], [300 + k * 1.05 * H.a, hc + 0.4 * H.b], [300 + k * 0.85 * H.a, hc + (0.86 - 0.2 * Math.abs(k)) * H.b]), 2.6 * u, dk); });
    p.inkRing(hp, ow, thick);
  }
  hatOn(p, o, hp, H, 300, hc, light, seed, facing, false, back);
  if (o.quiff) quiff(p, o, H, 300, hc, light, ow, opts.quiff ?? [0, 0]);
  const brim = !!o.hat && o.hat !== "hair" && o.hat !== "bonnet" && o.hat !== "cap";
  if (!back) faceFront(p, 300, hc, W, expr, facing, look, lid, brim, skin, o.moustache, o.build === "stout");
  if (o.beard && !back) { // an old beard down to the waist
    const bx = 300 + 8 * u * facing, by = hc + 30 * u, B: P2[] = [[bx - 24 * u, by - 2 * u], [bx, by + 6 * u], [bx + 24 * u, by - 2 * u], [bx + 23 * u, by + 60 * u], [bx + 9 * u, by + 112 * u], [bx - 2 * u, by + 122 * u], [bx - 12 * u, by + 108 * u], [bx - 24 * u, by + 56 * u]];
    p.shadedFill(B, o.beard, mul(o.beard, SH_CLOTH), light, 30 * u); p.poly(B, null, ow * 0.8); for (const k of [-9, 6]) p.stroke([[bx + k * u, by + 30 * u], [bx + k * 0.7 * u, by + 84 * u]], 2.6 * u, mix(o.beard, INK, 0.4));
  }
  if (sweat > 0) for (const [sx, sy, sk] of [[1, -0.1, 1], [-1, 0.05, 0.8]] as const) {
    const dx = 300 + sx * (H.a + 12 * u), dy = hc + sy * HH - 6 * u * sweat;
    p.poly([[dx, dy - 12 * u * sk], [dx + 5 * u * sk, dy], [dx, dy + 5 * u * sk], [dx - 5 * u * sk, dy]], "#9fd3f2", 1.6 * u);
  }
  p.rot = null;
};

export type SideOpts = {
  phase?: number; expr?: Expr; mode?: "march" | "stand" | "swing" | "push" | "sit"; blink?: boolean | number; stomp?: number; pose?: number;
  /** step length as a multiple of 0.8 m (370 units): matches 1.6 m/s at 2 steps/s; scale by the view's foreshortening */
  stride?: number; light?: number; seed?: number; ink?: number;
  /** march mode: the near hand holds this point; push mode: where the hands land at pose 1, in final canvas units (e.g. the swing kid's back) */
  hand?: [number, number]; quiff?: [number, number];
};

/** two-bone leg, knee bending forward (+x) */
const ik = (hip: P2, ank: P2, l1: number, l2: number): P2 => {
  const dx = ank[0] - hip[0], dy = ank[1] - hip[1], d = clamp(Math.hypot(dx, dy), 1, l1 + l2 - 0.01);
  const A = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), k = Math.atan2(dy, dx) - A;
  return [hip[0] + l1 * Math.cos(k), hip[1] + l1 * Math.sin(k)];
};

/** hip height of the seated kid in `swing` mode (design units); swingKid seats the torso bottom on the plank */
const SWING_HIP = 733;

/** side view facing screen-right; march footfalls land at phase 0 (near foot) and 0.5 (far foot), like the front view.
 *  The stance foot is planted: it slides back at exactly the walking speed while the hip rises and falls over it. */
export const bodySide = (p: Pen, o: Outfit, opts: SideOpts) => {
  CAP = o.hat === "cap";
  MASK = !!o.mask;
  const { phase = 0, expr = "neutral", mode = "march", blink = false, stomp = 1, pose = 0, stride = 1, light = DEF_LIGHT, seed = 1 } = opts;
  const Bd = BUILD[o.build ?? "adult"], skin = o.skin ?? SKIN, two = Math.PI * 2, lid = lidOf(blink);
  const H: Blob = { ...headBlob(seed, Bd.a, 1), asym: 0.12, rot: rad(3 + 3 * (rnd(seed, 7) - 0.5)) };
  const W = 2 * H.a, HH = 2 * H.b, u = W / 100, sole = 975, ankY = sole - 4 * u;
  IW = opts.ink ?? INK_U;
  const thick = thickAngle(light), ow = IW * u;
  const legLen = (Bd.legs + 0.12) * HH - 4 * u, l1 = legLen / 2, l2 = legLen / 2;
  const nearCol = INK, farCol = INK, footCol = INK;
  type LegS = { ank: P2; pitch: number; near: boolean };
  const legs: LegS[] = [];
  let hipY = ankY - legLen * 0.995, lean = 0, nearFwd = 0;
  if (mode === "march") {
    const S = 370 * stride, liftH = Math.max(22, 40 + 70 * (stomp - 1));
    const st = (ph: number) => {
      const c = (((phase + ph) % 1) + 1) % 1;
      if (c < 0.5) { const s = c / 0.5; return { x: S / 2 - S * s, h: 0, stance: true, s }; }
      const s = (c - 0.5) / 0.5; // swing: cycloid in world space, so the foot leaves and lands at zero ground speed
      return { x: -S / 2 + S * s - (S / Math.PI) * Math.sin(2 * Math.PI * s), h: liftH * Math.sin(Math.PI * s), stance: false, s };
    };
    const nL = st(0), fL = st(0.5), stance = nL.stance ? nL : fL;
    const Leff = legLen * (1 - 0.035 * Math.sin(Math.PI * stance.s));
    hipY = ankY - Math.sqrt(Math.max(1, Leff * Leff - stance.x * stance.x));
    for (const [L, near] of [[fL, false], [nL, true]] as const)
      legs.push({ ank: [300 + L.x, ankY - L.h], pitch: L.stance ? 0 : rad(35 * Math.sin(Math.PI * L.s) * (1 - 1.6 * L.s)), near });
    lean = 4 + 3 * Math.cos(2 * two * phase); // 7 deg at contact, 1 deg at passing
    nearFwd = nL.x / (S / 2);
  } else if (mode === "push") {
    hipY = ankY - 0.87 * legLen;
    legs.push({ ank: [300 - 0.5 * legLen, ankY], pitch: rad(-8), near: false }, { ank: [300 + 0.32 * legLen, ankY], pitch: 0, near: true });
    lean = 14 * pose;
  } else if (mode === "swing" || mode === "sit") {
    hipY = SWING_HIP;
    const a = rad(60 * pose);
    for (const [dx, near] of [[-6, false], [0, true]] as const) {
      const knee: P2 = [300 + l1 * 0.98 + dx * u, hipY + 6 * u];
      legs.push({ ank: [knee[0] + l2 * Math.sin(a), knee[1] + l2 * Math.cos(a)], pitch: -a * 0.5, near });
    }
  } else {
    legs.push({ ank: [300 - 4 * u, ankY], pitch: 0, near: false }, { ank: [300 + 4 * u, ankY], pitch: 0, near: true });
  }
  const torsoBot = hipY + 0.12 * HH, chin = torsoBot - Bd.torso * HH, hc = chin - H.b, crown = hc - H.b, hip: P2 = [300, hipY];
  p.rot = null;
  for (const L of legs) {
    const knee = mode === "swing" || mode === "sit" ? ([300 + l1 * 0.98 + (L.near ? 0 : -6 * u), hipY + 6 * u] as P2) : ik(hip, L.ank, l1, l2);
    const hp0: P2 = [300 + (L.near ? 0 : -5 * u), hipY];
    p.stroke([hp0, knee, L.ank], LW() * u, L.near ? nearCol : farCol);
    const c = Math.cos(L.pitch), s = Math.sin(L.pitch);
    footStroke(p, [L.ank[0] - 3 * u * c, L.ank[1] - 3 * u * s], [L.ank[0] + 13 * u * c, L.ank[1] + 13 * u * s + 0.5 * u],
      Math.max(9.6, 2 * IW) * u, L.near ? footCol : footCol === INK ? INK : shade(footCol, 0.82));
  }
  // ---- upper body leans about the hip ----
  p.rot = lean ? [rad(lean), 300, hipY] : null;
  const T: Blob = { a: (o.build === "stout" ? 0.33 : 0.28) * W, b: 0.5 * (torsoBot - (chin - 0.25 * HH)), nTop: 2.2, nBot: 2.5, egg: 0.1, asym: 0.06,
    rot: 0, noise: 0.006, seed: seed + 7 };
  const tcx = 300 + 2 * u, tcy = torsoBot - T.b, tp = blobPts(tcx, tcy, T);
  const armCol = INK, farArm = INK;
  const S: P2 = [tcx + 0.05 * T.a, chin + 0.14 * HH], aLen = 0.95 * HH;
  const swingArm = (ang: number): [P2, P2, P2] => {
    const e: P2 = [S[0] + Math.sin(ang) * aLen * 0.5, S[1] + Math.cos(ang) * aLen * 0.5], a2 = ang + rad(16) * Math.sign(ang || 1);
    return [S, e, [e[0] + Math.sin(a2) * aLen * 0.5, e[1] + Math.cos(a2) * aLen * 0.5]];
  };
  const rifle = !!o.rifle && (mode === "march" || mode === "stand");
  const B0: P2 = [tcx + 0.72 * T.a, chin + 0.58 * HH], B1: P2 = [tcx - 0.95 * T.a - 22 * u, crown - 0.4 * HH];
  let near: [P2, P2, P2], far: [P2, P2, P2] | null;
  if (mode === "swing") { near = [S, [S[0] + 12 * u, S[1] - 0.16 * HH], [300 + 6 * u, chin - 0.3 * HH]]; far = [S, [S[0] + 8 * u, S[1] - 0.18 * HH], [300 + 2 * u, chin - 0.36 * HH]]; }
  else if (mode === "push") {
    const reach = 0.55 * HH + 0.45 * HH * pose;
    let hN: P2 = [S[0] + reach, S[1] + 0.06 * HH];
    if (opts.hand) {
      // target is in final canvas units; the arm is drawn inside the lean rotation, so undo it
      const th = -rad(lean), dx = opts.hand[0] - 300, dy = opts.hand[1] - hipY;
      const tg: P2 = [300 + dx * Math.cos(th) - dy * Math.sin(th), hipY + dx * Math.sin(th) + dy * Math.cos(th)];
      hN = [hN[0] + (tg[0] - hN[0]) * pose, hN[1] + (tg[1] - hN[1]) * pose];
    }
    near = [S, [(S[0] + hN[0]) / 2, (S[1] + hN[1]) / 2 + 0.06 * HH], hN];
    far = [S, [(S[0] + hN[0]) / 2 - 4 * u, (S[1] + hN[1]) / 2 - 0.02 * HH], [hN[0] - 6 * u, hN[1] - 0.08 * HH]];
  } else if (rifle) { near = [S, [S[0] - 4 * u, S[1] + 0.42 * HH], B0]; far = mode === "march" ? swingArm(rad(30) * nearFwd) : swingArm(0); }
  else if (opts.hand) { // walking / rolling while carrying something: the near hand stays on it (target in final canvas units, undo the lean)
    const th = -rad(lean), dx = opts.hand[0] - 300, dy = opts.hand[1] - hipY;
    const h: P2 = [300 + dx * Math.cos(th) - dy * Math.sin(th), hipY + dx * Math.sin(th) + dy * Math.cos(th)];
    near = [S, [(S[0] + h[0]) / 2 - 7 * u, (S[1] + h[1]) / 2 + 9 * u], h]; far = mode === "march" ? swingArm(rad(30) * nearFwd) : null;
    if (mode === "sit") near = [S, [(S[0] + h[0]) / 2 - 20 * u, (S[1] + h[1]) / 2 + 4 * u], h];
  }
  else { near = swingArm(rad(-30) * nearFwd); far = mode === "march" ? swingArm(rad(30) * nearFwd) : null; }
  if (far) { p.stroke(far, LW() * u, farArm); p.dot(far[2][0], far[2][1], HD() * u); }
  p.gradFill(tp, o.jacket, mul(o.jacket, SH_CLOTH), light);
  p.clip(tp, () => {
    if (o.belt) p.band([[tcx - 0.65 * T.a, chin - 0.05 * HH], [tcx + 0.75 * T.a, torsoBot - 0.1 * HH]], o.belt!, 5.5 * u, 1.8 * u);
    if (o.sash) p.band([[tcx - 1.3 * T.a, torsoBot - 0.32 * HH], [tcx + 1.3 * T.a, torsoBot - 0.32 * HH]], o.sash, 0.13 * HH, 1.8 * u);
    if (!o.dress && o.buttons) for (let i = 0; i < 3; i++) { const y = chin + 0.16 * HH + i * 0.24 * HH; p.dot(tcx + 0.8 * T.a, y, 3 * u, INK); p.dot(tcx + 0.8 * T.a, y, 2.2 * u, o.buttons ?? shade(o.jacket, 0.7)); }
  });
  p.inkRing(tp, ow, thick);
  if (rifle) {
    p.band([B0, B1], "#7a4b2a", 5 * u, 1.5 * u, "round");
    p.band([lerp2(B0, B1, 0.6), B1], "#8d949c", 2.4 * u, 1.2 * u, "round");
  }
  p.stroke(near, LW() * u, armCol); p.dot(near[2][0], near[2][1], HD() * u);
  // ---- head ----
  const hx = 300 + 4 * u;
  hatBehind(p, o, H, hx, hc, light, thick, ow, true);
  const hp = blobPts(hx, hc, H);
  p.shadedFill(hp, skin, mul(skin, SH_SKIN), light, H.a);
  p.inkRing(hp, ow, thick);
  hatOn(p, o, hp, H, hx, hc, light, seed, 1, true);
  const brim = !!o.hat && o.hat !== "hair" && o.hat !== "bonnet" && o.hat !== "cap";
  if (o.quiff) quiff(p, o, H, hx, hc, light, ow, opts.quiff ?? [0, 0]);
  faceSide(p, hx, hc, W, expr, lid, brim, skin, o.moustache, o.build === "stout");
  p.rot = null;
};

/** rope + seat + seated kid on a 700 x 2300 canvas; the pivot is design (350, 20); kid drawn at 0.92 scale */
export const swingKid = (p: Pen, o: Outfit, kick: number, expr: Expr, light = DEF_LIGHT, blink: number = 0) => {
  const rope = 1830, k = 1.1, HH = 2 * headBlob(5, BUILD[o.build ?? "adult"].a, 1).b;
  // two ropes from the pivot to the ends of a wide plank, the kid framed between them: a single rope behind the kid
  // ended at the cap and read as a hanging. Far rope behind the kid, near rope drawn over (clear of the face).
  const seat = rope + 18, x0 = 150, x1 = 550;
  p.line([[350, 20], [x0 + 16, seat + 4]], "#a07a4c", 10);
  p.poly(rrect(x0, seat, x1, seat + 36, 10), "#b5653f", 9);
  const g = p.g;
  g.save();
  g.translate(350 - 300 * k, rope + 18 - (SWING_HIP + 0.12 * HH) * k);
  g.scale(k, k);
  bodySide(new Pen(g), o, { expr, mode: "swing", pose: kick, light, seed: 5, blink });
  g.restore();
  p.line([[350, 20], [x1 - 16, seat + 4]], "#a07a4c", 10);
};

// ---------------- effects ----------------
export const fxNote = (p: Pen, kind: number, col = "#1f2a44") => {
  p.ell(70, 200, 46, 34, col, 8, 0, 360, -20);
  p.stroke([[110, 190], [110, 40]], 14);
  if (kind === 0) p.poly([[110, 40], [170, 70], [170, 110], [110, 82]], col, 8);
  else {
    p.ell(150, 170, 40, 30, col, 8, 0, 360, -20);
    p.stroke([[186, 160], [186, 20]], 14);
    p.poly([[110, 40], [186, 20], [186, 50], [110, 70]], col, 8);
  }
};

/** spark / impact star on a 500 x 500 canvas; t in 0..1 */
export const fxBurst = (p: Pen, t: number, col = "#fff3b0", rays = 10, r0 = 40, r1 = 230) => {
  const c = 250, e = 1 - (1 - t) ** 3;
  for (let i = 0; i < rays; i++) {
    const a = rad((i * 360) / rays + 7 * (i % 2)), ra = r0 + (r1 - r0) * e * (0.75 + 0.25 * (i % 2));
    p.poly([[c + r0 * 0.5 * Math.cos(a + 0.18), c + r0 * 0.5 * Math.sin(a + 0.18)], [c + ra * Math.cos(a), c + ra * Math.sin(a)],
      [c + r0 * 0.5 * Math.cos(a - 0.18), c + r0 * 0.5 * Math.sin(a - 0.18)]], col, Math.max(3, 8 * (1 - t)));
  }
  if (t < 0.5) p.ell(c, c, r0 * (1.4 - t), r0 * (1.4 - t), WHITE, 8);
};

/** water splash crown on an 800 x 800 canvas; t in 0..1 */
export const fxSplash = (p: Pen, t: number) => {
  const c = 400, size = 800, rise = Math.sin(Math.min(1, t * 1.3) * Math.PI);
  const blue = "#bfe8ff", deep = "#6cc0f0";
  if (rise > 0.02) {
    const pts: P2[] = [];
    for (let i = 0; i < 19; i++) {
      const h = (i % 2 ? 260 : 130) * rise * (0.7 + 0.3 * Math.sin(i * 1.7));
      pts.push([c - 330 + (660 * i) / 18, size - 120 - h]);
    }
    p.poly([...pts, [c + 330, size - 90], [c - 330, size - 90]], blue, 10);
    p.ell(c, size - 100, 360, 46, deep, 10);
  }
  for (let i = 0; i < 8; i++) {
    const a = rad(200 + i * 18), d = 120 + 380 * t, y = size - 160 + d * Math.sin(a) + 520 * t * t, r = 26 * (1 - t) + 6;
    if (t > 0.08 && y < size - 40) p.ell(c + d * Math.cos(a), y, r, r * 1.25, blue, 7);
  }
};

/** dust puff on a 300 x 300 canvas; t in 0..1 */
export const fxPuff = (p: Pen, t: number) => {
  for (let i = 0; i < 5; i++) {
    const a = rad(160 + i * 55), d = 40 + 70 * t, r = (34 + 20 * (i % 2)) * (1 - 0.6 * t);
    p.ell(150 + d * Math.cos(a), 180 + d * 0.45 * Math.sin(a), r, r * 0.8, `rgba(238,225,205,${(1 - t).toFixed(3)})`, 0);
  }
};

/** circling stars on a 420 x 210 canvas */
export const fxStars = (p: Pen, t: number) => {
  for (let i = 0; i < 4; i++) {
    const a = t * Math.PI * 2 + (i * Math.PI) / 2, x = 210 + 150 * Math.cos(a), y = 110 + 40 * Math.sin(a), pts: P2[] = [];
    for (let k = 0; k < 10; k++) { const r = k % 2 ? 14 : 34, b = rad(k * 36 - 90); pts.push([x + r * Math.cos(b), y + r * Math.sin(b)]); }
    p.poly(pts, "#ffd84a", 6);
  }
};

/** three jittering strain ticks on a 300 x 300 canvas */
export const fxCreak = (p: Pen, t: number) => {
  const j = 6 * Math.sin(t * 40);
  for (const a of [-30, 0, 30]) {
    const b = rad(a - 90);
    p.stroke([[150 + 70 * Math.cos(b) + j, 230 + 70 * Math.sin(b)], [150 + 100 * Math.cos(b) + 10 + j, 230 + 100 * Math.sin(b)],
      [150 + 130 * Math.cos(b) + j, 230 + 130 * Math.sin(b)]], 10);
  }
};

/** flat water ring (drawn top-down) on a 600 x 600 canvas; t in 0..1 */
export const fxRing = (p: Pen, t: number) => {
  // thin light water rings (white crest, pale blue trailing rings), thinning as they spread
  const g = p.g;
  for (let k = 0; k < 3; k++) {
    const u = t - k * 0.22;
    if (u <= 0 || u >= 1) continue;
    g.beginPath(); g.ellipse(300, 300, 60 + 230 * u, 60 + 230 * u, 0, 0, Math.PI * 2);
    g.strokeStyle = k === 0 ? "#f6fcff" : "#cfe8fa"; g.lineWidth = 9 * (1 - u) + 3; g.stroke();
  }
};

/** text-free sign on a 700 x 520 canvas: "no marching in step on the bridge". A bridge (deck + arch + piers), four
 *  identical pairs of marching legs in the same stride (in step), a bold red X over all of it. */
export const fxSign = (p: Pen) => {
  const g = p.g, RED = "#d42f2f";
  p.poly(rrect(14, 14, 686, 506, 40), "#f6ecd2", 0);
  p.poly(rrect(14, 14, 686, 506, 40), null, 14);
  // bridge: deck, stone arch underneath, two piers
  p.poly(rrect(70, 352, 630, 384, 8), "#8a5a3a", 9);
  g.beginPath(); g.moveTo(112, 470); g.quadraticCurveTo(350, 300, 588, 470);
  g.strokeStyle = INK; g.lineWidth = 16; g.lineCap = "round"; g.stroke();
  for (const x of [88, 612]) p.poly(rrect(x - 16, 384, x + 16, 470, 4), "#8a5a3a", 9);
  // four identical soldiers' legs mid-stride: same leg forward on every one = in step
  for (const x of [150, 278, 406, 534]) {
    p.poly(rrect(x - 30, 150, x + 30, 214, 14), "#357650", 9);                  // coat hem
    p.stroke([[x - 8, 210], [x + 34, 262], [x + 46, 338]], 15, INK);           // front leg
    p.stroke([[x + 6, 210], [x - 12, 274], [x - 36, 336]], 15, INK);           // back leg
    p.poly(rrect(x + 30, 330, x + 74, 350, 9), INK, 0);                          // boots point forward
    p.poly(rrect(x - 52, 328, x - 8, 348, 9), INK, 0);
  }
  // big red X
  for (const [a, b] of [[[96, 70], [604, 452]], [[604, 70], [96, 452]]] as [[number, number], [number, number]][]) {
    p.stroke([a, b], 58, "#ffffff");
    p.stroke([a, b], 42, RED);
  }
};

/** soft cartoon cloud on a 600 x 300 canvas */
export const fxCloud = (p: Pen, seed: number) => {
  const blobs: [number, number, number][] = [[150, 190, 80], [250, 150, 105], [360, 160, 95], [450, 195, 70], [300, 210, 90]];
  for (const [x, y, r] of blobs) p.ell(x + ((seed * 37) % 20) - 10, y, r, r * 0.8, "#ffffff", 0);
  p.ell(300, 235, 230, 40, "#ffffff", 0);
};

/** cast shadow on a 128 x 256 canvas: dark soft contact pool at the feet (y 205) and a softer tail that runs up the
 *  canvas = away from the sun, fading with distance; multiply colour (sRGB-encoded linear ratio), white = no change */
export const fxShadow = (p: Pen, col: string) => {
  const g = p.g;
  g.fillStyle = WHITE; g.fillRect(0, 0, 128, 256);
  g.save(); g.filter = "blur(9px)";
  const lg = g.createLinearGradient(0, 205, 0, 22);
  lg.addColorStop(0, mix(col, WHITE, 0.08)); lg.addColorStop(0.55, mix(col, WHITE, 0.3)); lg.addColorStop(1, mix(col, WHITE, 0.85));
  g.fillStyle = lg;
  g.beginPath(); g.moveTo(40, 205); g.bezierCurveTo(36, 120, 46, 50, 64, 30); g.bezierCurveTo(82, 50, 92, 120, 88, 205); g.closePath(); g.fill();
  g.fillStyle = col; g.beginPath(); g.ellipse(64, 205, 30, 17, 0, 0, Math.PI * 2); g.fill();
  g.restore();
};

/** tight contact shadow right under the feet on a 128 x 128 canvas: dark core, short fall-off (multiply colour) */
export const fxContact = (p: Pen, col: string) => {
  const g = p.g;
  g.fillStyle = WHITE; g.fillRect(0, 0, 128, 128);
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  for (const [r, k] of [[0, 0], [0.32, 0.02], [0.5, 0.22], [0.66, 0.58], [0.82, 0.88], [1, 1]] as const) gr.addColorStop(r, mix(col, WHITE, k));
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
};

/** floating wooden plank, side-on, on a 320 x 110 canvas */
export const fxPlank = (p: Pen) => {
  p.poly(rrect(14, 30, 306, 78, 10), "#a8744a", 9);
  p.line([[40, 46], [150, 44], [270, 50]], "#7d5234", 4);
  p.line([[60, 62], [200, 64], [284, 60]], "#7d5234", 4);
  p.dot(36, 54, 5, INK); p.dot(284, 54, 5, INK);
};

/** floating marching drum (no text) on a 260 x 240 canvas: white shell, red hoops, ink zig-zag cord */
export const fxDrum = (p: Pen) => {
  p.poly(rrect(40, 70, 220, 190, 16), "#f1ece0", 9);
  p.poly(rrect(32, 58, 228, 86, 12), "#c9373a", 8);
  p.poly(rrect(32, 176, 228, 204, 12), "#c9373a", 8);
  p.line([[52, 88], [82, 172], [112, 88], [142, 172], [172, 88], [202, 172]], INK, 6);
  p.ell(130, 58, 98, 18, "#f7f3ea", 8);
};

/** soft ground contact blob on a 128 x 128 canvas, multiply colour (sRGB-encoded linear ratio) in the centre */
export const fxBlob = (p: Pen, col: string) => {
  const g = p.g;
  g.fillStyle = WHITE; g.fillRect(0, 0, 128, 128);
  // soft contact shadow: flat core, then a long smooth (roughly gaussian) fall-off to white = no change
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  for (const [r, k] of [[0, 0], [0.5, 0.04], [0.64, 0.18], [0.76, 0.42], [0.87, 0.72], [0.95, 0.92], [1, 1]] as const) gr.addColorStop(r, mix(col, WHITE, k));
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
};

// ---------------- pizza toppings with faces (bean bodies on stick legs) ----------------
export type Topping = "pepperoni" | "mushroom" | "olive" | "tomato";
export type TopOpts = { expr: Expr; look?: number; lid?: number; arms: "rest" | "up" | "hip" | "wave"; k?: number; light?: number; phase?: number; sweat?: number; towel?: boolean };
export const topping = (p: Pen, kind: Topping, o: TopOpts) => {
  const { expr, look = 0, lid = 0, arms, k = 0, light = DEF_LIGHT, phase = 0, sweat = 0 } = o, u = 2.36, thick = thickAngle(light), ow = 7 * u;
  const D = { pepperoni: { c: "#c4483a", a: 165, b: 160, legs: 150 }, mushroom: { c: "#ecdcc4", a: 96, b: 175, legs: 120 }, olive: { c: "#5c5a86", a: 125, b: 165, legs: 170 }, tomato: { c: "#d4604a", a: 150, b: 140, legs: 110 } }[kind];
  const cy = 975 - D.legs - D.b + 14, sw = Math.sin(phase * 6.283) * 5;
  for (const s of [-1, 1]) { // legs
    const fx = 300 + s * 0.42 * D.a, h: P2 = [300 + s * 0.35 * D.a, cy + D.b * 0.8];
    p.stroke(curve(h, [fx + s * 14, (h[1] + 966) / 2], [fx, 966]), 5.8 * u); p.stroke([[fx - s * 6, 966], [fx + s * 28, 967]], 7.5 * u);
  }
  const arm = (s: number) => {
    const S: P2 = [300 + s * D.a * 0.93, cy + 24]; let E: P2, H: P2;
    if (arms === "up") { E = [S[0] + s * 34, S[1] - 60]; H = [S[0] + s * (18 + sw * 0.4), S[1] - 150 - 70 * k]; }
    else if (arms === "hip") { E = [S[0] + s * 52, S[1] + 34]; H = [S[0] + s * 4, S[1] + 74]; }
    else if (arms === "wave" && s > 0) { E = [S[0] + 46, S[1] - 14]; H = [S[0] + 56 + sw * 2, S[1] - 104]; }
    else { E = [S[0] + s * 34, S[1] + 36]; H = [S[0] + s * (30 + sw * 0.5), S[1] + 92]; }
    p.stroke(curve(S, E, H), 5.4 * u); p.dot(H[0], H[1], 5.8 * u);
  };
  arm(-1); arm(1);
  const B = blobPts(300, cy, { a: D.a, b: D.b, nTop: 2.1, nBot: 2.2, egg: kind === "olive" ? 0.1 : 0.02, asym: 0, rot: 0, noise: 0.012, seed: kind.length });
  p.shadedFill(B, D.c, mul(D.c, [0.7, 0.62, 0.7]), light, D.a, 0.4); p.inkRing(B, ow, thick);
  if (kind === "pepperoni") {
    const r = ellPts(300, cy, D.a * 0.86, D.b * 0.86); p.path(r, true); p.g.lineWidth = 7; p.g.strokeStyle = "rgba(120,30,30,0.35)"; p.g.stroke();
    for (const [x, y, q] of [[-88, -84, 14], [82, -96, 11], [104, 40, 13], [-104, 48, 10], [-20, 112, 12], [30, -124, 9]]) p.dot(300 + x, cy + y, q, "rgba(238,190,150,0.55)");
  } else if (kind === "olive") { p.ell(300, cy - D.b * 0.84, 36, 13, "#c4483a", 7); }
  else if (kind === "mushroom") {
    const cap: P2[] = []; for (let i = 0; i <= 30; i++) { const a = Math.PI + (i / 30) * Math.PI; cap.push([300 + 190 * Math.cos(a), cy - 84 + 150 * Math.sin(a)]); }
    for (let i = 0; i <= 12; i++) { const t = i / 12; cap.push([490 - 380 * t, cy - 84 + 26 * Math.sin(t * Math.PI)]); }
    p.shadedFill(cap, "#d9b48c", mul("#d9b48c", SH_CLOTH), light, 190, 0.4); p.poly(cap, null, ow * 0.95);
    for (const [x, y, q] of [[-90, -140, 20], [10, -190, 26], [100, -140, 17]]) p.dot(300 + x, cy + y, q, "rgba(250,236,212,0.7)");
  } else for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + (i - 2) * 0.62; p.poly([[300 - 14, cy - D.b + 8], [300 + 14, cy - D.b + 8], [300 + 92 * Math.cos(a), cy - D.b + 6 + 46 * Math.sin(a) + 14]], "#6a9a4c", 7); }
  const fy = cy + (kind === "mushroom" ? 14 : -10);
  faceFront(p, 300, fy, kind === "mushroom" ? 200 : 250, expr, 0, look, lid, false, D.c);
  if (sweat > 0) for (const s of [-1, 1]) { const x = 300 + s * (D.a + 26), y = cy - 70; p.poly([[x, y - 26], [x + 12, y], [x, y + 12], [x - 12, y]], "#9fd3f2", 4); }
};
