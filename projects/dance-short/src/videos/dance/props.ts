// Hand-drawn 2D cards of "The Dancing Plague" (owner: characters): the calendar page with a sun pictogram, the council's scroll,
// the doctors' chart, the crossed-out drum and the crossed-out dancing sign, the historian's four pictogram panels, the wagon, a
// loaf. All drawn with the toon.ts Pen (plum ink); no words, no digits: pictograms and musical notes only.
import { Pen, INK } from "./toon";

type P2 = [number, number];
const hash = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const rr = (x0: number, y0: number, x1: number, y1: number, r = 14, n = 6): P2[] => {
  const o: P2[] = [];
  for (const [cx, cy, a0] of [[x1 - r, y0 + r, -90], [x1 - r, y1 - r, 0], [x0 + r, y1 - r, 90], [x0 + r, y0 + r, 180]] as number[][]) for (let i = 0; i <= n; i++) { const a = ((a0 + (90 * i) / n) * Math.PI) / 180; o.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); }
  return o;
};
const RED = "#d42f2f";

/** a stick-figure dancer pictogram: head, torso, one arm up, one out, legs kicking; centred on (x, y) = hip, size s */
export const dancerPict = (p: Pen, x: number, y: number, s: number, col = "#2a2430", skin = "#fbf7f2", mood = 0) => {
  const w = (v: number) => (v * s) / 60;
  const L = (pts: P2[], v: number) => p.stroke(pts.map(([a, b]) => [x + a * s, y + b * s] as P2), w(v), col);
  L([[0, 0], [-0.05, -0.55]], 12);                       // torso
  L([[0, -0.5], [-0.38, -0.8], [-0.5, -1.15]], 10);      // arm up
  L([[0, -0.5], [0.42, -0.58], [0.7, -0.3]], 10);        // arm out
  L([[0, 0], [-0.32, 0.45], [-0.28, 0.95]], 11);         // standing leg
  L([[0, 0], [0.45, 0.2], [0.78, 0.02]], 11);            // kicking leg
  p.ell(x - 0.06 * s, y - 0.8 * s, 0.22 * s, 0.24 * s, skin, Math.max(4, w(7)));
  if (mood === 1) p.arc(x - 0.06 * s, y - 0.74 * s, 0.1 * s, 0.07 * s, 20, 160, Math.max(3, w(4)));
  p.dot(x - 0.14 * s, y - 0.84 * s, Math.max(2.5, 0.035 * s), INK); p.dot(x + 0.02 * s, y - 0.84 * s, Math.max(2.5, 0.035 * s), INK);
};
const panel = (p: Pen, w: number, h: number, bg = "#f6ecd2") => { p.poly(rr(14, 14, w - 14, h - 14, 34), bg, 12); };

/** the calendar page flipping up to a big sun pictogram (600 x 700): k 0..1 */
export const calSunDraw = (p: Pen, o: { k: number }) => {
  const g = p.g;
  p.poly(rr(40, 40, 560, 680, 22), "#8a5a34", 14);
  p.poly(rr(66, 66, 534, 650, 14), "#f4efe6", 10);
  // the new page (underneath): a blazing sun on a warm sky
  p.poly([[66, 66], [534, 66], [534, 190], [66, 190]], "#c8302a", 0);
  for (let i = 0; i < 3; i++) p.dot(170 + i * 130, 128, 20, "#f4efe6");
  p.poly(rr(90, 212, 510, 630, 12), "#ffe9a0", 7);
  for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; p.stroke([[300 + 108 * Math.cos(a), 421 + 108 * Math.sin(a)], [300 + 168 * Math.cos(a), 421 + 168 * Math.sin(a)]], 18, "#f08a1a"); }
  p.ell(300, 421, 96, 96, "#ffcf2a", 10);
  p.arc(300, 421, 52, 36, 20, 160, 9); p.dot(268, 396, 10); p.dot(332, 396, 10);
  // the old page flipping up over the hinge
  if (o.k < 1) {
    g.save(); const sy = Math.max(0.04, Math.cos(o.k * Math.PI * 0.5)); g.translate(0, 66); g.scale(1, sy); g.translate(0, -66);
    p.poly([[66, 66], [534, 66], [534, 650], [66, 650]], "#ece6d8", 8);
    p.poly([[66, 66], [534, 66], [534, 190], [66, 190]], "#2f6aa8", 0);
    for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { const x = 92 + c * 70, y = 220 + r * 84; p.poly(rr(x, y, x + 56, y + 66, 4, 2), "#ffffff", 4); if (hash(r * 7 + c, 2) > 0.7) p.dot(x + 28, y + 33, 9, "#6a6a70"); }
    g.restore();
  }
  p.ell(300, 54, 22, 22, "#2a2430", 5);
};

/** the unrolling scroll (900 x 620): open 0 rolled .. 1 fully open; pict shows the band-and-dancers picture */
export const scrollDraw = (p: Pen, o: { open: number; pict: number }) => {
  const g = p.g, W = 820, h = 90 + 440 * o.open, y0 = 310 - h / 2;
  p.poly(rr(450 - W / 2, y0, 450 + W / 2, y0 + h, 18), "#f6ecd0", 12);
  g.save(); g.beginPath(); g.rect(450 - W / 2, y0, W, h); g.clip();
  if (o.pict > 0.05) {
    // a drum, a fiddle, two dancers and a big musical note
    p.poly(rr(200, 330, 340, 440, 10), "#f1ece0", 8); p.poly(rr(192, 318, 348, 342, 8), "#c9373a", 7); p.poly(rr(192, 428, 348, 452, 8), "#c9373a", 7);
    p.line([[212, 344], [250, 428], [290, 344], [328, 428]], INK, 5);
    p.ell(470, 400, 56, 38, "#c0662c", 8, 0, 360, -20); p.stroke([[500, 380], [600, 330]], 9, "#3a2216"); p.stroke([[430, 360], [560, 440]], 5, INK);
    dancerPict(p, 280, 262, 70, "#2a2430", "#fbf7f2", 1); dancerPict(p, 640, 280, 74, "#c0352e", "#fbf7f2", 1);
    p.ell(450, 190, 30, 22, "#1f2a44", 6, 0, 360, -20); p.stroke([[477, 184], [477, 100]], 9, "#1f2a44"); p.poly([[477, 100], [520, 118], [520, 146], [477, 128]], "#1f2a44", 5);
  }
  g.restore();
  p.ell(450 - W / 2, y0 + 6, 20, 26, "#b8884a", 9); p.ell(450 + W / 2, y0 + 6, 20, 26, "#b8884a", 9);
  p.ell(450 - W / 2, y0 + h - 6, 20, 26, "#b8884a", 9); p.ell(450 + W / 2, y0 + h - 6, 20, 26, "#b8884a", 9);
};

/** the physicians' chart (520 x 620): a dancing figure and a green tick */
export const chartDraw = (p: Pen) => {
  panel(p, 520, 620, "#fbf6e6");
  dancerPict(p, 240, 330, 150, "#2a2430", "#fbf7f2", 1);
  p.stroke([[330, 80], [370, 130], [450, 40]], 34, "#ffffff"); p.stroke([[330, 80], [370, 130], [450, 40]], 22, "#2f9a3e");
};

/** a crossed-out drum pictogram (520 x 520): x 0..1 draws the red X */
export const drumXDraw = (p: Pen, o: { x: number }) => {
  p.poly(rr(110, 190, 410, 400, 22), "#f1ece0", 11); p.poly(rr(94, 164, 426, 214, 18), "#c9373a", 10); p.poly(rr(94, 372, 426, 424, 18), "#c9373a", 10);
  p.line([[134, 220], [186, 372], [238, 220], [290, 372], [342, 220], [394, 372]], INK, 7);
  p.ell(260, 164, 166, 28, "#f7f3ea", 10);
  if (o.x > 0) {
    const a = Math.min(1, o.x * 2), b = Math.max(0, Math.min(1, o.x * 2 - 1));
    const A: P2[] = [[60, 90], [60 + 400 * a, 90 + 400 * a]], B2: P2[] = [[460, 90], [460 - 400 * b, 90 + 400 * b]];
    for (const [pts, on] of [[A, a > 0], [B2, b > 0]] as [P2[], boolean][]) if (on) { p.stroke(pts, 66, "#ffffff"); p.stroke(pts, 48, RED); }
  }
};

/** the crier's sign on a post (400 x 900): a dancing figure crossed out by a red ring and slash */
export const signDraw = (p: Pen) => {
  p.poly(rr(176, 300, 224, 890, 10), "#8a5a34", 9);
  p.poly(rr(20, 20, 380, 400, 36), "#f6ecd2", 12);
  dancerPict(p, 200, 250, 110, "#2a2430", "#fbf7f2", 1);
  p.ell(200, 210, 150, 150, null, 0); const g = p.g; g.strokeStyle = "#ffffff"; g.lineWidth = 40; g.beginPath(); g.arc(200, 210, 150, 0, 7); g.stroke(); g.strokeStyle = RED; g.lineWidth = 28; g.beginPath(); g.arc(200, 210, 150, 0, 7); g.stroke();
  p.stroke([[100, 104], [300, 316]], 40, "#ffffff"); p.stroke([[100, 104], [300, 316]], 26, RED);
};

/** the historian's four pictogram panels (560 x 560): 0 crowd with swirly heads, 1 empty bowl, 2 sick figure with thermometer, 3 stress face with a clock */
export const histDraw = (p: Pen, o: { kind: number; t?: number }) => {
  const g = p.g, t = o.t ?? 0;
  panel(p, 560, 560, ["#fdf2d8", "#fdf2d8", "#e8f4d8", "#fde4d8"][o.kind]);
  if (o.kind === 0) {
    for (const [x, y, s] of [[160, 400, 0.8], [280, 360, 1], [400, 400, 0.8], [220, 470, 0.7], [350, 480, 0.7]] as number[][]) {
      p.stroke([[x, y], [x, y - 60 * s]], 10 * s, "#2a2430"); p.ell(x, y - 90 * s, 34 * s, 36 * s, "#fbf7f2", 7);
      g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); for (let i = 0; i < 40; i++) { const a = i * 0.45 + t * 6, r = 2 + i * 0.5 * s; const px = x + r * Math.cos(a), py = y - 90 * s + r * Math.sin(a); if (i) g.lineTo(px, py); else g.moveTo(px, py); } g.stroke();
    }
    for (let i = 0; i < 3; i++) { const a = -0.9 + i * 0.9; p.ell(280 + 220 * Math.sin(a), 150 + 40 * Math.cos(a), 26, 20, "#c9373a", 6); }
  } else if (o.kind === 1) {
    p.ell(280, 340, 170, 60, "#c0662c", 10, 0, 360, 0); p.poly([[110, 340], [450, 340], [400, 450], [160, 450]], "#c0662c", 10); p.ell(280, 340, 150, 40, "#f6e2b8", 8);
    p.ell(280, 345, 100, 18, "#e8c890", 0);
    for (const [x, y] of [[190, 250], [370, 240], [280, 215]]) { p.stroke([[x - 14, y - 14], [x + 14, y + 14]], 10, RED); p.stroke([[x + 14, y - 14], [x - 14, y + 14]], 10, RED); }
  } else if (o.kind === 2) {
    p.stroke([[280, 460], [280, 300]], 14, "#2a2430"); p.ell(280, 240, 78, 80, "#a8d870", 9);
    p.stroke([[240, 225], [262, 240]], 7); p.stroke([[262, 225], [240, 240]], 7); p.stroke([[300, 225], [322, 240]], 7); p.stroke([[322, 225], [300, 240]], 7);
    p.arc(280, 282, 24, 14, 200, 340, 7);
    p.band([[330, 270], [440, 170]], "#ffffff", 20, 3, "round"); p.band([[342, 258], [418, 190]], RED, 8, 0, "round"); p.dot(326, 274, 18, RED);
    p.stroke([[150, 140], [190, 100]], 8, "#6aa040"); p.stroke([[110, 190], [150, 170]], 8, "#6aa040");
  } else {
    p.ell(240, 300, 100, 104, "#fbf7f2", 9); p.stroke([[190, 276], [226, 290]], 9); p.stroke([[254, 290], [290, 276]], 9);
    p.dot(210, 318, 9); p.dot(270, 318, 9); p.arc(240, 372, 36, 22, 200, 340, 8);
    for (const [x, s] of [[130, -1], [350, 1]] as number[][]) for (let i = 0; i < 3; i++) p.stroke([[x + s * 10, 230 - i * 24], [x + s * (36 + 8 * i), 190 - i * 36]], 8, "#b8c4d4");
    p.ell(440, 180, 64, 64, "#fbf7f2", 9); p.stroke([[440, 180], [440, 134]], 7); p.stroke([[440, 180], [476, 192]], 7);
    p.stroke([[160, 130], [190, 100]], 8, RED); p.stroke([[190, 130], [160, 100]], 8, RED);
  }
};

/** a loaf of bread (300 x 200) */
export const loafDraw = (p: Pen) => {
  p.ell(150, 110, 110, 62, "#d8a050", 11);
  for (const k of [-1, 0, 1]) p.stroke([[150 + k * 36 - 10, 74], [150 + k * 36 + 12, 126]], 8, "#a8702a");
};

/** a cart (1024 x 640), side view facing right: wooden bed, high sideboards, a hay mat, two spoked wheels turned by ph (0..1), a shaft */
export const wagonDraw = (p: Pen, o: { ph: number }) => {
  const g = p.g;
  p.poly(rr(120, 300, 800, 420, 18), "#a8743c", 12);
  p.poly(rr(130, 250, 790, 306, 12), "#c08a50", 10);
  for (let i = 0; i < 7; i++) p.stroke([[170 + i * 100, 262], [170 + i * 100, 410]], 6, "#7d5234");
  p.stroke([[800, 380], [1010, 330]], 18, "#8a5a34");
  for (const wx of [250, 640]) {
    p.ell(wx, 470, 108, 108, "#8a5a34", 13); p.ell(wx, 470, 84, 84, "#d8b070", 7);
    for (let i = 0; i < 8; i++) { const a = (i / 8 + o.ph) * Math.PI * 2; p.stroke([[wx, 470], [wx + 88 * Math.cos(a), 470 + 88 * Math.sin(a)]], 8, "#8a5a34"); }
    p.ell(wx, 470, 22, 22, "#5a3a22", 7);
  }
  void g;
};

/** a boot (300 x 300) seen from the side: the foot that will not stop tapping */
export const bootDraw = (p: Pen) => {
  p.poly([[70, 40], [170, 40], [176, 170], [270, 200], [276, 262], [60, 262]], "#7a4a22", 11);
  p.band([[60, 250], [276, 250]], "#3a2216", 14, 0);
  p.stroke([[80, 70], [160, 70]], 8, "#a8702a");
};
