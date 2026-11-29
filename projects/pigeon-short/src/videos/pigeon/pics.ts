// Painted pictures for the sets (owner: sets): the chalkboard plan and rule, the screens' scrolling toy landscape, the lit key's bullseye,
// the nose-cone blueprint with the red cancel X, the radar scope with its sweep, calendar pages (marks only), the eagle emblem with stern
// eyebrows. Everything is a pictogram: no letters and no digits anywhere. Drawn on plain canvases (live textures are redrawn per frame).
import * as THREE from "three";

export type Live = { cv: HTMLCanvasElement; g: CanvasRenderingContext2D; tex: THREE.CanvasTexture; key: string };
export const live = (w: number, h: number): Live => {
  const cv = document.createElement("canvas"); cv.width = w; cv.height = h;
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  return { cv, g: cv.getContext("2d")!, tex, key: "" };
};
/** redraw a live texture only when its state key changes */
export const redraw = (L: Live, key: string, draw: (g: CanvasRenderingContext2D, w: number, h: number) => void) => {
  if (L.key === key) return;
  L.key = key; L.g.setTransform(1, 0, 0, 1, 0, 0); L.g.clearRect(0, 0, L.cv.width, L.cv.height); draw(L.g, L.cv.width, L.cv.height); L.tex.needsUpdate = true;
};
const ease = (x: number) => { const u = Math.max(0, Math.min(1, x)); return u * u * (3 - 2 * u); };
const rnd = (k: number) => { const x = Math.sin(k * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

export const bullseye = (g: CanvasRenderingContext2D, cx: number, cy: number, r: number, a = 1) => {
  g.save(); g.globalAlpha = a;
  const cols = ["#d8342e", "#ffffff", "#d8342e", "#ffffff", "#d8342e"];
  cols.forEach((c, i) => { g.fillStyle = c; g.beginPath(); g.arc(cx, cy, r * (1 - i * 0.2), 0, 7); g.fill(); });
  g.restore();
};

// ---------------- chalkboard ----------------
const chalk = (g: CanvasRenderingContext2D, w = 12) => { g.strokeStyle = "rgba(250,248,235,0.94)"; g.lineWidth = w; g.lineCap = "round"; g.lineJoin = "round"; };
const pigeonChalk = (g: CanvasRenderingContext2D, x: number, y: number, s: number) => {
  chalk(g, 11 * s);
  g.beginPath(); g.ellipse(x - 10 * s, y + 20 * s, 74 * s, 54 * s, -0.1, 0, 7); g.stroke();                      // body
  g.beginPath(); g.arc(x + 62 * s, y - 36 * s, 30 * s, 0, 7); g.stroke();                                       // head
  g.beginPath(); g.moveTo(x + 90 * s, y - 40 * s); g.lineTo(x + 122 * s, y - 30 * s); g.lineTo(x + 92 * s, y - 24 * s); g.stroke(); // beak
  g.beginPath(); g.moveTo(x - 70 * s, y + 10 * s); g.lineTo(x - 128 * s, y - 4 * s); g.lineTo(x - 116 * s, y + 40 * s); g.stroke();  // tail
  g.beginPath(); g.moveTo(x - 30 * s, y + 4 * s); g.quadraticCurveTo(x + 10 * s, y + 50 * s, x + 40 * s, y + 8 * s); g.stroke();       // wing
  g.fillStyle = "rgba(250,248,235,0.95)"; g.beginPath(); g.arc(x + 68 * s, y - 42 * s, 7 * s, 0, 7); g.fill();
  g.beginPath(); g.moveTo(x - 20 * s, y + 74 * s); g.lineTo(x - 20 * s, y + 104 * s); g.moveTo(x + 22 * s, y + 70 * s); g.lineTo(x + 22 * s, y + 104 * s); g.stroke();
};
const noseChalk = (g: CanvasRenderingContext2D, x: number, y: number, s: number) => {
  chalk(g, 11 * s);
  g.beginPath(); g.moveTo(x, y - 120 * s); g.bezierCurveTo(x + 70 * s, y - 70 * s, x + 80 * s, y + 20 * s, x + 80 * s, y + 110 * s); g.lineTo(x - 80 * s, y + 110 * s);
  g.bezierCurveTo(x - 80 * s, y + 20 * s, x - 70 * s, y - 70 * s, x, y - 120 * s); g.stroke();
  g.beginPath(); g.arc(x, y + 20 * s, 30 * s, 0, 7); g.stroke();
};
const arrowChalk = (g: CanvasRenderingContext2D, x0: number, y0: number, x1: number, y1: number, k: number) => {
  chalk(g, 12); const x = x0 + (x1 - x0) * k, y = y0 + (y1 - y0) * k;
  g.beginPath(); g.moveTo(x0, y0); g.lineTo(x, y); g.stroke();
  if (k > 0.85) { const a = Math.atan2(y1 - y0, x1 - x0); g.beginPath(); g.moveTo(x1 - 36 * Math.cos(a - 0.5), y1 - 36 * Math.sin(a - 0.5)); g.lineTo(x1, y1); g.lineTo(x1 - 36 * Math.cos(a + 0.5), y1 - 36 * Math.sin(a + 0.5)); g.stroke(); }
};
export const boardBase = (g: CanvasRenderingContext2D, w: number, h: number) => {
  const gr = g.createLinearGradient(0, 0, w, h); gr.addColorStop(0, "#27583f"); gr.addColorStop(1, "#1d4733"); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  for (let k = 0; k < 40; k++) { g.fillStyle = `rgba(230,240,225,${0.025 + 0.03 * rnd(k)})`; g.beginPath(); g.ellipse(w * rnd(k + 5), h * rnd(k + 9), 40 + 160 * rnd(k + 2), 8 + 24 * rnd(k + 3), rnd(k) * 3, 0, 7); g.fill(); }
};
/** the plan: pigeon -> arrow -> nose -> arrow -> bullseye; r = reveal 0..1 per item (pigeon, arrow, nose, arrow, bullseye) */
export const boardPlan = (g: CanvasRenderingContext2D, w: number, h: number, r: number[]) => {
  boardBase(g, w, h);
  const a = (i: number) => ease(r[i]);
  g.save(); g.globalAlpha = a(0); pigeonChalk(g, 250 * w / 1024, 250 * h / 970, 1.15 * w / 1024); g.restore();
  arrowChalk(g, 400 * w / 1024, 250 * h / 970, 560 * w / 1024, 250 * h / 970, a(1));
  g.save(); g.globalAlpha = a(2); noseChalk(g, 750 * w / 1024, 250 * h / 970, 1.0 * w / 1024); g.restore();
  arrowChalk(g, 750 * w / 1024, 400 * h / 970, 750 * w / 1024, 560 * h / 970, a(3));
  g.save(); g.globalAlpha = a(4); bullseye(g, 750 * w / 1024, 740 * h / 970, 130 * w / 1024); g.globalAlpha = a(4); chalk(g, 8); g.beginPath(); g.arc(750 * w / 1024, 740 * h / 970, 142 * w / 1024, 0, 7); g.stroke(); g.restore();
};
/** the rule: three pigeon heads, two with check marks and the third empty; k = progress 0..1 */
export const boardRule = (g: CanvasRenderingContext2D, w: number, h: number, k: number) => {
  boardBase(g, w, h);
  const head = (x: number, y: number) => { chalk(g, 11); g.beginPath(); g.arc(x, y, 92, 0, 7); g.stroke(); g.beginPath(); g.moveTo(x + 84, y - 8); g.lineTo(x + 140, y + 6); g.lineTo(x + 86, y + 26); g.stroke(); g.fillStyle = "rgba(250,248,235,.95)"; g.beginPath(); g.arc(x + 34, y - 22, 9, 0, 7); g.fill(); };
  const S = [0.0, 0.25, 0.5, 0.7, 0.9];
  const f = (i: number) => ease((k - S[i] * 0.9) / 0.25);
  for (let i = 0; i < 3; i++) { g.save(); g.globalAlpha = f(i); head(w * (0.2 + 0.3 * i), h * 0.34); g.restore(); }
  for (let i = 0; i < 2; i++) { g.save(); g.globalAlpha = f(3); g.strokeStyle = "#ffe36a"; g.lineWidth = 26; g.lineCap = "round"; g.lineJoin = "round"; const x = w * (0.2 + 0.3 * i), y = h * 0.64; g.beginPath(); g.moveTo(x - 64, y); g.lineTo(x - 16, y + 56); g.lineTo(x + 70, y - 70); g.stroke(); g.restore(); }
  g.save(); g.globalAlpha = f(4); chalk(g, 11); g.setLineDash([22, 22]); g.beginPath(); g.arc(w * 0.8, h * 0.64, 62, 0, 7); g.stroke(); g.restore();
  g.save(); g.globalAlpha = f(4); chalk(g, 12); g.beginPath(); g.moveTo(w * 0.1, h * 0.86); g.lineTo(w * 0.9, h * 0.86); g.stroke(); g.restore();
};

// ---------------- the screens' scrolling landscape (CRT view from the missile's nose) ----------------
/** a toy landscape seen from ahead: sky, fields in stripes, a winding river, a toy factory with a red target mark growing as it
 *  approaches; scroll >= 0 moves the world toward the viewer; lock 0..1 = the target is locked (ring) */
export const landscape = (g: CanvasRenderingContext2D, w: number, h: number, scroll: number, lock: number, glow = 1) => {
  const hor = h * 0.3;
  const sky = g.createLinearGradient(0, 0, 0, hor); sky.addColorStop(0, "#6fb6f0"); sky.addColorStop(1, "#dff1ff"); g.fillStyle = sky; g.fillRect(0, 0, w, hor);
  for (const [x, y, s] of [[0.2, 0.08, 1], [0.62, 0.13, 0.8], [0.88, 0.05, 0.6]]) { g.fillStyle = "rgba(255,255,255,0.92)"; g.beginPath(); g.ellipse(w * x, h * y, 90 * s, 28 * s, 0, 0, 7); g.ellipse(w * x + 50 * s, h * y - 12 * s, 60 * s, 24 * s, 0, 0, 7); g.fill(); }
  g.fillStyle = "#8fb98a"; g.beginPath(); g.moveTo(0, hor); for (let i = 0; i <= 12; i++) g.lineTo((w * i) / 12, hor - 16 - 14 * Math.sin(i * 1.7)); g.lineTo(w, hor); g.fill();   // far hills
  // ground: perspective bands, z = depth from the viewer (0.4 near .. 40 far); screen y = hor + (h - hor) * 0.5 / z * k
  const FIELD = ["#6fb04a", "#a8c850", "#4f9a46", "#d6c25a", "#78b855", "#c4a850"];
  g.fillStyle = "#6fb04a"; g.fillRect(0, hor, w, h - hor);
  const yOf = (z: number) => hor + ((h - hor) * 0.5) / z, per = 1.0;
  const z0 = scroll * 0.02;
  for (let i = 60; i >= 0; i--) {
    const zA = (i + 0.0) * per - (z0 % (6 * per)) + 0.3, zB = zA + per;
    if (zB < 0.45) continue;
    const yA = yOf(Math.max(0.45, zA)), yB = yOf(Math.max(0.45, zB)), band = Math.floor((i + Math.floor(z0 / (6 * per)) * 6)) % 6;
    g.fillStyle = FIELD[((band % 6) + 6) % 6]; g.fillRect(0, yB, w, yA - yB + 1);
    g.fillStyle = "rgba(0,0,0,0.07)"; for (let x = -((band * 37) % 80); x < w; x += 80) g.fillRect(x, yB, 3, yA - yB);
  }
  // the river: a blue ribbon winding across, width ~ 1 / z
  g.fillStyle = "#4aa8e8"; g.beginPath();
  const pts: [number, number, number][] = []; for (let z = 0.5; z < 30; z += 0.35) pts.push([z, yOf(z), w * 0.5 + (w * 0.34) * Math.sin(z * 0.45 + 1.3 - scroll * 0.0009) / (0.4 + z * 0.08)]);
  g.moveTo(pts[0][2] - 100, pts[0][1]); for (const [z, y, x] of pts) g.lineTo(x - (w * 0.1) / z - 8, y); for (let i = pts.length - 1; i >= 0; i--) g.lineTo(pts[i][2] + (w * 0.1) / pts[i][0] + 8, pts[i][1]); g.fill();
  // the toy factory: a box, a sawtooth roof, a striped chimney, a red target mark on the roof; approaches as scroll grows
  const q = Math.max(0, Math.min(1, scroll / 380)), size = 0.18 + 0.82 * q * q * (3 - 2 * q), fx = w * (0.5 - 0.12 * (1 - q)), fy = hor + (h - hor) * (0.13 + 0.5 * q);
  const bw = 210 * size, bh = 110 * size;
  g.fillStyle = "#e0b058"; g.fillRect(fx - bw / 2, fy - bh, bw, bh);
  g.fillStyle = "#b8803a"; g.fillRect(fx - bw / 2, fy - bh * 0.1, bw, bh * 0.1);
  g.fillStyle = "#9a4a3a"; g.beginPath(); g.moveTo(fx - bw / 2 - 8 * size, fy - bh); for (let i = 0; i < 3; i++) { g.lineTo(fx - bw / 2 + (bw * (i + 0.15)) / 3, fy - bh - 40 * size); g.lineTo(fx - bw / 2 + (bw * (i + 1)) / 3, fy - bh); } g.lineTo(fx + bw / 2 + 8 * size, fy - bh); g.fill();
  g.fillStyle = "#c8c8d0"; g.fillRect(fx + bw * 0.28, fy - bh - 90 * size, 30 * size, 90 * size); g.fillStyle = "#d8342e"; g.fillRect(fx + bw * 0.28, fy - bh - 62 * size, 30 * size, 14 * size);
  g.fillStyle = "#4a3a30"; for (let i = 0; i < 3; i++) g.fillRect(fx - bw * 0.36 + i * bw * 0.26, fy - bh * 0.7, bw * 0.16, bh * 0.38);
  bullseye(g, fx - bw * 0.16, fy - bh - 8 * size, 38 * size);                                                      // the red target mark on the roof
  if (lock > 0) { g.strokeStyle = `rgba(255,240,120,${lock})`; g.lineWidth = 7; const r = 70 * size + 30 * (1 - lock); g.beginPath(); g.arc(fx - bw * 0.16, fy - bh - 8 * size, r, 0, 7); g.stroke(); for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 + 0.78; g.beginPath(); g.moveTo(fx - bw * 0.16 + Math.cos(a) * (r + 6), fy - bh - 8 * size + Math.sin(a) * (r + 6)); g.lineTo(fx - bw * 0.16 + Math.cos(a) * (r + 30), fy - bh - 8 * size + Math.sin(a) * (r + 30)); g.stroke(); } }
  // CRT: scanlines, a green phosphor tint, a vignette
  g.fillStyle = "rgba(20,70,40,0.16)"; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 4) { g.fillStyle = "rgba(0,0,0,0.12)"; g.fillRect(0, y, w, 1.5); }
  const vg = g.createRadialGradient(w / 2, h / 2, h * 0.3, w / 2, h / 2, h * 0.75); vg.addColorStop(0, "rgba(0,0,0,0)"); vg.addColorStop(1, `rgba(0,10,5,${0.6 * glow})`); g.fillStyle = vg; g.fillRect(0, 0, w, h);
  if (glow < 1) { g.fillStyle = `rgba(4,18,10,${1 - glow})`; g.fillRect(0, 0, w, h); }
};

// ---------------- blueprint ----------------
export const blueprint = (g: CanvasRenderingContext2D, w: number, h: number, x: number) => {
  g.fillStyle = "#2c5fb0"; g.fillRect(0, 0, w, h);
  g.strokeStyle = "rgba(230,242,255,0.16)"; g.lineWidth = 2; for (let i = 1; i < 24; i++) { g.beginPath(); g.moveTo((w * i) / 24, 0); g.lineTo((w * i) / 24, h); g.moveTo(0, (h * i) / 24); g.lineTo(w, (h * i) / 24); g.stroke(); }
  g.strokeStyle = "#eaf4ff"; g.lineWidth = 7; g.lineJoin = "round"; g.lineCap = "round";
  const cx = w * 0.5, base = h * 0.84, top = h * 0.12, hw = w * 0.2;
  g.beginPath(); g.moveTo(cx, top); g.bezierCurveTo(cx + hw * 0.85, top + (base - top) * 0.28, cx + hw, base - (base - top) * 0.35, cx + hw, base); g.lineTo(cx - hw, base); g.bezierCurveTo(cx - hw, base - (base - top) * 0.35, cx - hw * 0.85, top + (base - top) * 0.28, cx, top); g.stroke();
  g.beginPath(); g.arc(cx, h * 0.34, hw * 0.34, 0, 7); g.stroke();                                                       // the hatch
  for (let i = -1; i <= 1; i++) { g.beginPath(); g.arc(cx + i * hw * 0.5, h * 0.62, hw * 0.17, 0, 7); g.stroke(); g.beginPath(); g.arc(cx + i * hw * 0.5, h * 0.74, hw * 0.1, 0, 7); g.stroke(); } // three screens, three seats
  g.lineWidth = 4; g.beginPath(); g.moveTo(cx + hw + 40, top); g.lineTo(cx + hw + 40, base); g.moveTo(cx + hw + 24, top); g.lineTo(cx + hw + 56, top); g.moveTo(cx + hw + 24, base); g.lineTo(cx + hw + 56, base); g.stroke();
  g.beginPath(); g.moveTo(cx - hw, base + 36); g.lineTo(cx + hw, base + 36); g.moveTo(cx - hw, base + 20); g.lineTo(cx - hw, base + 52); g.moveTo(cx + hw, base + 20); g.lineTo(cx + hw, base + 52); g.stroke();
  if (x > 0) { // the CANCEL stamp: a red X in a rough rounded frame (no word)
    g.save(); g.translate(cx, h * 0.5); g.rotate(-0.16); g.globalAlpha = Math.min(1, x * 1.4);
    g.strokeStyle = "#d8222a"; g.fillStyle = "rgba(216,34,42,0.1)"; g.lineWidth = 30; g.lineCap = "butt";
    g.beginPath(); g.moveTo(-w * 0.3, -h * 0.28); g.lineTo(w * 0.3, h * 0.28); g.moveTo(w * 0.3, -h * 0.28); g.lineTo(-w * 0.3, h * 0.28); g.stroke();
    g.lineWidth = 22; g.strokeRect(-w * 0.4, -h * 0.4, w * 0.8, h * 0.8);
    for (let k = 0; k < 140; k++) { g.fillStyle = "rgba(60,20,40,0.12)"; g.fillRect((rnd(k) - 0.5) * w * 0.84, (rnd(k + 9) - 0.5) * h * 0.84, 3 + 9 * rnd(k + 4), 3 + 6 * rnd(k + 5)); }
    g.restore();
  }
};

// ---------------- radar scope ----------------
export const radarScope = (g: CanvasRenderingContext2D, w: number, h: number, ang: number) => {
  const cx = w / 2, cy = h / 2, R = w * 0.47;
  g.fillStyle = "#02120a"; g.fillRect(0, 0, w, h);
  const bg = g.createRadialGradient(cx, cy, 0, cx, cy, R); bg.addColorStop(0, "#0c3a22"); bg.addColorStop(1, "#04170d"); g.fillStyle = bg; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill();
  g.strokeStyle = "rgba(90,255,150,0.55)"; g.lineWidth = 3;
  for (const k of [0.25, 0.5, 0.75, 1]) { g.beginPath(); g.arc(cx, cy, R * k, 0, 7); g.stroke(); }
  g.beginPath(); g.moveTo(cx - R, cy); g.lineTo(cx + R, cy); g.moveTo(cx, cy - R); g.lineTo(cx, cy + R); g.stroke();
  const a0 = ang % (Math.PI * 2);
  for (let i = 0; i < 40; i++) { const a = a0 - i * 0.035; g.fillStyle = `rgba(110,255,160,${0.38 * (1 - i / 40) ** 1.5})`; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, R, a - 0.04, a + 0.002); g.closePath(); g.fill(); }
  g.strokeStyle = "rgba(190,255,210,0.95)"; g.lineWidth = 7; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + R * Math.cos(a0), cy + R * Math.sin(a0)); g.stroke();
  const blips: [number, number, number][] = [[0.55, 0.9, 0.0], [0.7, 3.3, 0.0], [0.35, 5.1, 0.0], [0.82, 2.0, 0.0]];
  for (const [r, a] of blips) { const d = ((a0 - a) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2), k = d < 1.6 ? Math.exp(-d * 1.6) : 0.1; g.fillStyle = `rgba(200,255,210,${0.25 + 0.75 * k})`; g.beginPath(); g.arc(cx + R * r * Math.cos(a), cy + R * r * Math.sin(a), 11 + 6 * k, 0, 7); g.fill(); }
  g.strokeStyle = "#0a0a0a"; g.lineWidth = 6; g.beginPath(); g.arc(cx, cy, R + 3, 0, 7); g.stroke();
};

// ---------------- calendar ----------------
const MONTH_COLS = ["#c8372e", "#2e6ab8", "#3f9a56", "#e0a020", "#7a4ab8", "#d8602a"];
/** a wall-calendar page: a coloured header band, a hanging ring strip, a grid of squares with dot marks and a few crossed days
 *  (v picks the colour and the marks: no digits) */
export const calendarPage = (g: CanvasRenderingContext2D, w: number, h: number, v: number) => {
  g.fillStyle = "#fbf6e8"; g.fillRect(0, 0, w, h);
  g.fillStyle = MONTH_COLS[v % MONTH_COLS.length]; g.fillRect(0, 0, w, h * 0.22);
  g.fillStyle = "rgba(255,255,255,0.9)"; g.beginPath(); g.arc(w * 0.5, h * 0.11, h * 0.065, 0, 7); g.fill();                  // a sun/moon glyph instead of a title
  g.fillStyle = MONTH_COLS[v % MONTH_COLS.length]; g.beginPath(); g.arc(w * 0.5 + h * 0.025, h * 0.11, h * 0.055, 0, 7); g.fill();
  const cols = 5, rows = 5, x0 = w * 0.08, y0 = h * 0.3, cw = (w * 0.84) / cols, ch = (h * 0.62) / rows;
  g.strokeStyle = "rgba(60,50,60,0.55)"; g.lineWidth = 3;
  for (let r = 0; r <= rows; r++) { g.beginPath(); g.moveTo(x0, y0 + r * ch); g.lineTo(x0 + cols * cw, y0 + r * ch); g.stroke(); }
  for (let c = 0; c <= cols; c++) { g.beginPath(); g.moveTo(x0 + c * cw, y0); g.lineTo(x0 + c * cw, y0 + rows * ch); g.stroke(); }
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const k = r * cols + c + v * 7, x = x0 + (c + 0.5) * cw, y = y0 + (r + 0.5) * ch;
    g.fillStyle = "rgba(60,50,60,0.7)"; g.beginPath(); g.arc(x - cw * 0.2, y - ch * 0.2, cw * 0.07, 0, 7); g.fill();
    if (rnd(k) < 0.25) { g.strokeStyle = "#c8222a"; g.lineWidth = 6; g.beginPath(); g.moveTo(x - cw * 0.3, y - ch * 0.3); g.lineTo(x + cw * 0.3, y + ch * 0.3); g.moveTo(x + cw * 0.3, y - ch * 0.3); g.lineTo(x - cw * 0.3, y + ch * 0.3); g.stroke(); }
  }
};

// ---------------- eagle emblem with stern eyebrows ----------------
export const eagleEmblem = (g: CanvasRenderingContext2D, w: number, h: number, ink = "#16264a", gold = "#e2b340", bg = true) => {
  const cx = w / 2, cy = h / 2, R = Math.min(w, h) * 0.46;
  if (bg) { g.fillStyle = ink; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill(); g.strokeStyle = gold; g.lineWidth = R * 0.06; g.beginPath(); g.arc(cx, cy, R * 0.93, 0, 7); g.stroke(); }
  g.fillStyle = gold; g.strokeStyle = gold;
  for (let i = 0; i < 13; i++) { const a = Math.PI * (0.1 + (0.8 * i) / 12) + Math.PI, x = cx + R * 0.8 * Math.cos(a), y = cy + R * 0.8 * Math.sin(a); g.beginPath(); for (let j = 0; j < 10; j++) { const aa = -Math.PI / 2 + (j * Math.PI) / 5, rr = j % 2 ? R * 0.025 : R * 0.055; g.lineTo(x + rr * Math.cos(aa), y + rr * Math.sin(aa)); } g.fill(); }
  // wings (spread, three feather steps each side), body, tail, head with a hooked beak and angry brows, a shield
  for (const s of [-1, 1]) {
    g.beginPath(); g.moveTo(cx + s * R * 0.12, cy - R * 0.1);
    g.lineTo(cx + s * R * 0.78, cy - R * 0.5); g.lineTo(cx + s * R * 0.7, cy - R * 0.28); g.lineTo(cx + s * R * 0.84, cy - R * 0.14); g.lineTo(cx + s * R * 0.66, cy - R * 0.02); g.lineTo(cx + s * R * 0.74, cy + R * 0.12); g.lineTo(cx + s * R * 0.4, cy + R * 0.16); g.lineTo(cx + s * R * 0.14, cy + R * 0.14); g.closePath(); g.fill();
  }
  g.beginPath(); g.moveTo(cx - R * 0.16, cy - R * 0.2); g.lineTo(cx + R * 0.16, cy - R * 0.2); g.lineTo(cx + R * 0.2, cy + R * 0.3); g.lineTo(cx + R * 0.34, cy + R * 0.6); g.lineTo(cx, cy + R * 0.52); g.lineTo(cx - R * 0.34, cy + R * 0.6); g.lineTo(cx - R * 0.2, cy + R * 0.3); g.closePath(); g.fill();
  g.beginPath(); g.arc(cx, cy - R * 0.32, R * 0.15, 0, 7); g.fill();
  g.beginPath(); g.moveTo(cx - R * 0.02, cy - R * 0.32); g.lineTo(cx + R * 0.26, cy - R * 0.24); g.lineTo(cx + R * 0.08, cy - R * 0.16); g.closePath(); g.fillStyle = "#f6d97a"; g.fill();
  g.fillStyle = ink; g.beginPath(); g.arc(cx - R * 0.04, cy - R * 0.36, R * 0.032, 0, 7); g.fill();
  g.strokeStyle = ink; g.lineWidth = R * 0.05; g.lineCap = "round"; g.beginPath(); g.moveTo(cx - R * 0.17, cy - R * 0.46); g.lineTo(cx + R * 0.12, cy - R * 0.4); g.stroke();   // the stern eyebrow
  g.fillStyle = ink; g.beginPath(); g.moveTo(cx - R * 0.12, cy - R * 0.06); g.lineTo(cx + R * 0.12, cy - R * 0.06); g.lineTo(cx + R * 0.12, cy + R * 0.18); g.lineTo(cx, cy + R * 0.28); g.lineTo(cx - R * 0.12, cy + R * 0.18); g.closePath(); g.fill();
  g.fillStyle = "#c8372e"; g.fillRect(cx - R * 0.12, cy - R * 0.06, R * 0.24, R * 0.07); g.fillStyle = "#ffffff"; g.fillRect(cx - R * 0.12, cy + R * 0.01, R * 0.24, R * 0.05);
};
