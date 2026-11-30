// Hand-drawn 2D cards of "The Great Stink" (owner: characters): the stink cloud with frowning faces, the fish in a top hat, the
// Styx thought bubble, the wall calendar, money sacks, the cheque, the bill + stamp, a flying top hat, the green finger, the
// pouring pipe, a funeral cart. All drawn with the toon.ts Pen (plum ink); no words, no digits (the pound symbol is a drawn glyph).
import { Pen, INK, mix } from "./toon";

type P2 = [number, number];
const rad = (d: number) => (d * Math.PI) / 180;
const hash = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };

/** a tiny frowning face (eyes, angry brows, a frown) centred on (x, y), size s */
const frown = (p: Pen, x: number, y: number, s: number, mood = 0) => {
  p.dot(x - 0.32 * s, y - 0.05 * s, 0.1 * s, INK); p.dot(x + 0.32 * s, y - 0.05 * s, 0.1 * s, INK);
  p.stroke([[x - 0.55 * s, y - 0.32 * s - 0.1 * s * mood], [x - 0.12 * s, y - 0.18 * s + 0.1 * s * mood]], 0.09 * s);
  p.stroke([[x + 0.55 * s, y - 0.32 * s - 0.1 * s * mood], [x + 0.12 * s, y - 0.18 * s + 0.1 * s * mood]], 0.09 * s);
  p.arc(x, y + 0.62 * s, 0.34 * s, 0.2 * s, 205, 335, 0.09 * s);
};

/** the stink cloud: a green-yellow cartoon cloud with tiny frowning faces and wavy stink lines (640 x 420 canvas); t = 0..1 loop phase */
export const fxStinkCloud = (p: Pen, t: number, seed = 0, tone = 0) => {
  const lobes: [number, number, number, number][] = [];
  const n = 9;
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2 + hash(i, seed) * 0.4, rx = 150 + 28 * hash(i, seed + 3), ry = 74 + 22 * hash(i, seed + 5);
    lobes.push([320 + Math.cos(a) * 150 + 6 * Math.sin(t * 6.28 + i), 215 + Math.sin(a) * 78 + 4 * Math.cos(t * 6.28 + i * 2), rx * 0.55, ry * 0.85]);
  }
  lobes.push([320, 210, 160, 100]);
  const base = tone ? "#8fd048" : "#74c23c", mid = "#4f9e2e", hi = "#b4e66a";
  for (const [x, y, rx, ry] of lobes) p.ell(x, y, rx, ry, null, 11);
  for (const [x, y, rx, ry] of lobes) p.ell(x, y, rx, ry, base, 0);
  for (const [x, y, rx, ry] of lobes) p.ell(x + rx * 0.08, y + ry * 0.3, rx * 0.86, ry * 0.62, mid, 0);
  for (const [x, y, rx, ry] of lobes) p.ell(x - rx * 0.12, y - ry * 0.22, rx * 0.7, ry * 0.5, mix(base, hi, 0.4), 0);
  frown(p, 215 + 4 * Math.sin(t * 6.28), 188, 26, 0); frown(p, 405, 176 + 3 * Math.cos(t * 6.28), 30, 1); frown(p, 320, 262, 22, 0.5); frown(p, 500, 250, 18, 1); frown(p, 130, 252, 19, 0);
  for (const x of [200, 330, 450]) {
    const pts: P2[] = [];
    for (let i = 0; i <= 14; i++) { const y = 70 - i * 6 + 0; pts.push([x + 14 * Math.sin(i / 2 + t * 6.28 + x), 90 - i * 6 + 8 * 0 + y * 0]); }
    p.stroke(pts.map(([a, b]) => [a, b + 10] as P2), 11, "#3e6a2a"); p.stroke(pts.map(([a, b]) => [a, b + 10] as P2), 5, "#cde85a");
  }
};

/** a clean fish with a tiny top hat; side view facing right; 600 x 600 design. wink 0..1, sniff 0..1 (nose bubbles), peg on the fin */
export const fishDraw = (p: Pen, o: { peg: boolean; wink: number; sniff: number; smile?: number; flick?: number }) => {
  const tail = Math.sin((o.flick ?? 0) * 6.28) * 14;
  // tail
  p.poly([[110, 330], [30, 250 + tail], [60, 335], [28, 420 - tail], [120, 360]], "#f08a28", 11);
  // body
  const body: P2[] = [];
  for (let i = 0; i < 40; i++) { const a = (i / 40) * Math.PI * 2; body.push([300 + Math.cos(a) * 205, 345 + Math.sin(a) * 125 + (Math.sin(a) > 0 ? Math.sin(a) * 6 : 0)]); }
  p.poly(body, "#f6a53a", 12);
  p.clip(body, () => {
    p.ell(300, 440, 230, 70, "#ffe7a8", 0);
    p.ell(300, 300, 220, 60, "#ffc060", 0);
    for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) p.arc(250 + c * 38 + (r % 2) * 19, 330 + r * 30, 18, 18, 20, 160, 6, "rgba(190,90,20,0.55)");
  });
  p.poly(body, null, 12);
  // dorsal fin + pectoral fin
  p.poly([[240, 230], [290, 170], [350, 160], [400, 235]], "#e8781e", 10);
  p.poly([[270, 370], [215, 440], [300, 425], [330, 380]], "#f08a28", 9);
  // gill
  p.arc(380, 345, 30, 70, 100, 260, 8);
  // eye
  p.ell(442, 322, 34, 34, "#ffffff", 8);
  if (o.wink > 0.5) { p.arc(442, 326, 22, 12, 200, 340, 9); p.stroke([[420, 310], [466, 306]], 7); }
  else { p.dot(450, 324, 15); p.dot(455, 318, 5, "#ffffff"); p.stroke([[414, 288], [470, 296]], 8); }
  // mouth + sniff
  const sm = o.smile ?? 0.4;
  p.arc(496, 372, 26, 14 + 8 * sm, 20, 140, 8);
  p.dot(503, 335, 4);
  if (o.sniff > 0) for (let k = 0; k < 3; k++) { const u = Math.min(1, o.sniff * 1.2 - k * 0.2); if (u > 0 && u < 1) p.ell(530 + 14 * k, 300 - 40 * u * (k + 1), 9 + 4 * k, 9 + 4 * k, "rgba(255,255,255,0.8)", 4); }
  // the tiny top hat, tilted
  const g = p.g; g.save(); g.translate(395, 222); g.rotate(rad(-14)); g.translate(-395, -222);
  p.poly([[345, 232], [445, 232], [440, 218], [350, 218]], "#1c1822", 9);
  p.poly([[362, 222], [428, 222], [424, 150], [366, 150]], "#2b2530", 9);
  p.poly([[363, 214], [427, 214], [426, 196], [364, 196]], "#d33a30", 0);
  g.restore();
  // the clothes peg on the pectoral fin
  if (o.peg) {
    p.poly([[236, 410], [262, 396], [270, 438], [244, 450]], "#e6b060", 7); p.stroke([[253, 403], [257, 444]], 4);
    p.ell(240, 404, 9, 9, "#9aa0a8", 4);
  }
};

/** the Styx thought bubble: 700 x 640 canvas. t = overall open 0..1, boat = ferry progress 0..1, m1 / m2 = monster pop 0..1 */
export const styxBubble = (p: Pen, o: { open: number; boat: number; m1: number; m2: number; m3: number; ph: number }) => {
  const g = p.g, e = 1 - (1 - Math.min(1, o.open)) ** 3;
  g.save(); g.translate(350, 330); g.scale(0.25 + 0.75 * e, 0.25 + 0.75 * e); g.translate(-350, -330);
  // trailing thought circles
  p.ell(150, 590, 20, 18, "#f4efe6", 8); p.ell(95, 625, 11, 10, "#f4efe6", 7);
  // bubble outline
  const bub: P2[] = [];
  for (let i = 0; i < 72; i++) { const a = (i / 72) * Math.PI * 2, wob = 1 + 0.055 * Math.sin(a * 9 + 1); bub.push([350 + Math.cos(a) * 330 * wob, 300 + Math.sin(a) * 262 * wob]); }
  p.poly(bub, "#f4efe6", 13);
  p.clip(bub.map(([x, y]) => [350 + (x - 350) * 0.93, 300 + (y - 300) * 0.93] as P2), () => {
    // night sky
    const gr = g.createLinearGradient(0, 40, 0, 560); gr.addColorStop(0, "#1b1a44"); gr.addColorStop(0.45, "#3a2f6a"); gr.addColorStop(0.62, "#2a5a5a"); gr.addColorStop(1, "#0f2e3a");
    g.fillStyle = gr; g.fillRect(0, 0, 700, 640);
    p.ell(560, 130, 44, 44, "#fff3b0", 0); p.ell(572, 120, 38, 38, "#2a2860", 0);
    for (let i = 0; i < 14; i++) p.dot(90 + hash(i, 4) * 520, 60 + hash(i, 5) * 150, 3 + 2 * hash(i, 6), "#fff8d0");
    // far shore
    p.poly([[40, 330], [160, 300], [230, 320], [320, 290], [420, 322], [520, 296], [660, 330], [660, 360], [40, 360]], "#14122e", 0);
    // the black river with ripples
    for (let k = 0; k < 7; k++) { const y = 360 + k * 32, pts: P2[] = []; for (let i = 0; i <= 20; i++) pts.push([30 + i * 32, y + 8 * Math.sin(i * 0.9 + k * 1.3 + o.ph * 6.28)]); p.stroke(pts, 7, k % 2 ? "#2b6a68" : "#3d8a7a"); }
    // monsters popping out of the river (green, tiny frowning faces, wavy arms)
    const mon = (x: number, y: number, s: number, m: number, k: number) => {
      if (m <= 0) return;
      const up = Math.min(1, m), yy = y + (1 - up) * 90 * s, w = Math.sin(o.ph * 6.28 * 2 + k) * 14;
      const arm = (sd: number) => p.line([[x + sd * 28 * s, yy + 6 * s], [x + sd * (60 + w * sd) * s, yy - 30 * s], [x + sd * (86 + w) * s, yy - 70 * s - w]], "#7fc83a", 12 * s);
      arm(-1); arm(1);
      p.poly([[x - 34 * s, yy + 48 * s], [x - 38 * s, yy - 10 * s], [x - 22 * s, yy - 52 * s], [x, yy - 62 * s], [x + 24 * s, yy - 50 * s], [x + 38 * s, yy - 8 * s], [x + 34 * s, yy + 48 * s]], "#8ed23e", 9);
      frown(p, x, yy - 14 * s, 30 * s, 1);
      p.ell(x - 14 * s, yy - 40 * s, 8 * s, 5 * s, "#d8f08a", 0);
    };
    mon(150, 430, 1.05, o.m1, 0); mon(560, 440, 1.0, o.m3, 2); mon(350, 400, 1.2, o.m2, 1);
    // Charon's ferry: a dark boat with a hooded ferryman, a long pole and a warm lantern
    const bx = 120 + 330 * o.boat, by = 470 + 5 * Math.sin(o.ph * 12);
    p.poly([[bx - 120, by - 10], [bx + 130, by - 18], [bx + 100, by + 34], [bx - 90, by + 36]], "#3a2a22", 9);
    p.poly([[bx - 30, by - 14], [bx - 44, by - 100], [bx - 14, by - 130], [bx + 18, by - 102], [bx + 10, by - 14]], "#1a1624", 8);
    p.ell(bx - 14, by - 104, 17, 20, "#07060c", 0); p.dot(bx - 18, by - 108, 3, "#e8f0a0"); p.dot(bx - 6, by - 108, 3, "#e8f0a0");
    p.line([[bx + 40, by - 150], [bx + 22, by + 40]], "#6a4a2a", 7, true);
    p.stroke([[bx + 70, by - 14], [bx + 98, by - 82]], 6);
    p.ell(bx + 100, by - 98, 24, 28, "#ffd86a", 7); p.ell(bx + 100, by - 98, 40, 44, "rgba(255,210,100,0.35)", 0);
  });
  p.poly(bub, null, 13);
  g.restore();
};

/** a flipping wall calendar page (600 x 700): marks only (no digits); k = flip progress of the top page 0..1, n = page index */
export const calendarDraw = (p: Pen, o: { k: number; n: number; stamp?: number }) => {
  const g = p.g;
  p.poly([[60, 60], [540, 60], [540, 660], [60, 660]], "#8a5a34", 14);                        // backing board
  p.poly([[80, 80], [520, 80], [520, 640], [80, 640]], "#f4efe6", 10);
  const page = (n: number, sq: number) => {
    p.poly([[80, 80], [520, 80], [520, 200], [80, 200]], n % 2 ? "#c8302a" : "#2f6aa8", 0);       // coloured month header
    for (let i = 0; i < 3; i++) p.dot(180 + i * 120, 140, 18, "#f4efe6");
    for (let r = 0; r < 5; r++) for (let c = 0; c < 7; c++) { const x = 100 + c * 58, y = 222 + r * 74; p.poly([[x, y], [x + 46, y], [x + 46, y + 56], [x, y + 56]], "#ffffff", 4); if (hash(n * 31 + r * 7 + c, 2) > 0.7) p.dot(x + 23, y + 28, 9, "#6a6a72"); }
    const m = Math.floor(hash(n, 9) * 20) + 8, x = 100 + (m % 7) * 58, y = 222 + Math.floor((m / 7) % 5) * 74;
    p.ell(x + 23, y + 28, 30, 28, null, 7); g.strokeStyle = "#d52a2a"; g.lineWidth = 7; g.beginPath(); g.ellipse(x + 23, y + 28, 28, 26, 0, 0, 7); g.stroke();
    void sq;
  };
  page(o.n, 0);
  // the page flipping up over the top hinge
  if (o.k > 0 && o.k < 1) {
    g.save(); const sy = Math.cos(o.k * Math.PI); g.translate(0, 80); g.scale(1, Math.abs(sy) < 0.06 ? 0.06 : sy); g.translate(0, -80);
    if (o.k < 0.5) { g.translate(0, 0); page(o.n + 1, 1); } else { p.poly([[80, 80], [520, 80], [520, 640], [80, 640]], "#e9e3d6", 8); }
    g.restore();
  }
  p.ell(300, 62, 20, 20, "#2a2430", 5);
};

/** a pound symbol glyph (drawn, not text), centre (cx, cy), size s */
export const poundGlyph = (p: Pen, cx: number, cy: number, s: number, col = "#fff0a0", ink = true) => {
  const pts: P2[] = [[cx + 0.42 * s, cy - 0.74 * s], [cx + 0.3 * s, cy - 0.98 * s], [cx + 0.0, cy - 1.06 * s], [cx - 0.3 * s, cy - 0.9 * s], [cx - 0.36 * s, cy - 0.55 * s], [cx - 0.3 * s, cy - 0.1 * s], [cx - 0.36 * s, cy + 0.45 * s], [cx - 0.6 * s, cy + 0.74 * s]];
  if (ink) p.stroke(pts, 0.34 * s, INK);
  p.stroke(pts, 0.2 * s, col);
  if (ink) { p.stroke([[cx - 0.6 * s, cy + 0.74 * s], [cx + 0.55 * s, cy + 0.74 * s]], 0.34 * s, INK); p.stroke([[cx - 0.68 * s, cy - 0.12 * s], [cx + 0.22 * s, cy - 0.12 * s]], 0.3 * s, INK); }
  p.stroke([[cx - 0.6 * s, cy + 0.74 * s], [cx + 0.55 * s, cy + 0.74 * s]], 0.2 * s, col); p.stroke([[cx - 0.68 * s, cy - 0.12 * s], [cx + 0.22 * s, cy - 0.12 * s]], 0.16 * s, col);
};
/** a money sack with the pound symbol (600 x 600 design) */
export const sackDraw = (p: Pen, o: { tone?: number } = {}) => {
  const body: P2[] = [[190, 540], [110, 430], [120, 330], [200, 250], [240, 190], [210, 150], [300, 130], [390, 150], [360, 190], [400, 250], [480, 330], [490, 430], [410, 540]];
  p.shadedFill(body, o.tone ? "#c8a56a" : "#d6b878", "#9a7a46", rad(-130), 260, 0.4); p.poly(body, null, 12);
  p.stroke([[215, 238], [300, 262], [385, 238]], 12);                                   // the cord
  p.poly([[225, 232], [200, 190], [255, 200]], "#b8902e", 7); p.poly([[375, 232], [400, 190], [345, 200]], "#b8902e", 7);
  poundGlyph(p, 300, 400, 80, "#ffe27a");
};
/** a flat cheque / paper with scribble lines and a seal (600 x 420) */
export const chequeDraw = (p: Pen) => {
  p.poly([[40, 70], [560, 50], [570, 350], [50, 370]], "#fbf6e4", 11);
  for (let i = 0; i < 4; i++) p.stroke([[100, 130 + i * 48], [330 - 30 * (i % 2), 126 + i * 48]], 9, "#8a8a92");
  poundGlyph(p, 460, 150, 44, "#e8b020");
  p.stroke([[110, 320], [150, 290], [190, 330], [240, 285], [300, 322]], 7, "#2b3a8a");
  p.ell(440, 296, 36, 36, "#d33a30", 7);
};
/** a parliamentary bill with a red wax seal and ribbon (700 x 520); stamp = 0..1 how inked the stamp mark is */
export const billDraw = (p: Pen, o: { stamp: number }) => {
  p.poly([[50, 40], [650, 40], [650, 480], [50, 480]], "#fbf6e6", 12);
  for (let i = 0; i < 8; i++) p.stroke([[110, 110 + i * 44], [590 - 50 * (i % 3), 110 + i * 44]], 8, i % 4 === 3 ? "#5a5a66" : "#8a8a96");
  p.poly([[80, 70], [620, 70], [620, 86], [80, 86]], "#d9a840", 0);
  if (o.stamp > 0) {
    const g = p.g; g.save(); g.translate(350, 300); g.rotate(rad(-8)); g.scale(0.6 + 0.4 * o.stamp, 0.6 + 0.4 * o.stamp); g.translate(-350, -300);
    p.ell(350, 300, 150, 100, null, 14); g.strokeStyle = "#d52a2a"; g.lineWidth = 16; g.beginPath(); g.ellipse(350, 300, 142, 92, 0, 0, 7); g.stroke();
    g.strokeStyle = "#d52a2a"; g.lineWidth = 12; g.beginPath(); g.moveTo(270, 290); g.lineTo(330, 345); g.lineTo(440, 250); g.stroke();
    g.restore();
  }
  p.ell(560, 420, 34, 30, "#c8302a", 8);
};
/** a rubber stamp (handle up, face down), 400 x 500 design */
export const stampDraw = (p: Pen) => {
  p.poly([[110, 380], [290, 380], [300, 450], [100, 450]], "#2a2630", 11);
  p.poly([[130, 380], [270, 380], [262, 300], [138, 300]], "#8a4a28", 10);
  p.ell(200, 210, 74, 100, "#a65a30", 11); p.ell(188, 190, 22, 50, "#c07a4a", 0);
  p.poly([[110, 440], [290, 440], [296, 468], [104, 468]], "#d52a2a", 8);
};
/** a flying top hat (600 x 600) */
export const topHatDraw = (p: Pen) => {
  p.poly([[110, 420], [490, 420], [470, 390], [130, 390]], "#1c1822", 12);
  p.poly([[170, 400], [430, 400], [415, 150], [185, 150]], "#2b2530", 12);
  p.poly([[172, 380], [428, 380], [424, 330], [176, 330]], "#c8302a", 0);
  p.ell(300, 150, 118, 22, "#3a3340", 9);
};
/** a thin green stink tendril poking through a curtain, tip curling (300 x 500): t = growth 0..1 */
export const fingerDraw = (p: Pen, t: number, ph: number) => {
  const pts: P2[] = [];
  const L = 380 * Math.min(1, t);
  for (let i = 0; i <= 24; i++) { const u = i / 24, y = 480 - u * L; pts.push([150 + 26 * Math.sin(u * 7 + ph * 6.28) * (0.3 + u) + (u > 0.8 ? 30 * (u - 0.8) : 0), y]); }
  p.stroke(pts, 40, INK); p.stroke(pts, 28, "#8cc83a"); p.stroke(pts, 10, "#d2ee7a");
  const e = pts[pts.length - 1];
  p.ell(e[0], e[1] - 6, 22, 26, "#9ad448", 9);
  p.arc(e[0] + 30, e[1] - 34, 22, 22, 180, 400, 12, INK); p.arc(e[0] + 30, e[1] - 34, 22, 22, 180, 400, 6, "#9ad448");
};
/** a brown-green gunk stream pouring from a pipe mouth (240 x 520): t = loop phase */
export const pourDraw = (p: Pen, t: number) => {
  const w = 56;
  p.poly([[120 - w, 0], [120 + w, 0], [120 + w * 0.75, 380], [120 - w * 0.75, 380]], "#7a7a34", 10);
  p.poly([[120 - w * 0.5, 0], [120 + w * 0.1, 0], [120 + w * 0.05, 380], [120 - w * 0.45, 380]], "#a4a24a", 0);
  for (let i = 0; i < 5; i++) { const y = ((t + i / 5) % 1) * 380; p.ell(120 + 14 * Math.sin(i * 2), y, 30, 22, "#5d6a2a", 6); }
  p.ell(120, 440, 90, 40, "#8a9a3a", 9); p.ell(120, 436, 56, 22, "#c5d160", 0);
  for (let i = 0; i < 4; i++) p.ell(60 + i * 40, 400 - 18 * Math.sin((t + i * 0.2) * 6.28), 12, 12, "#9ab040", 5);
};
/** a funeral hearse seen from the side, drawn small and quiet: black carriage with plumes + a dark horse (700 x 420) */
export const hearseDraw = (p: Pen, ph: number) => {
  p.poly([[250, 130], [660, 130], [660, 300], [250, 300]], "#241f2c", 11);
  p.poly([[230, 118], [680, 118], [680, 136], [230, 136]], "#3a3446", 8);
  for (const x of [280, 360, 440, 520, 600]) p.stroke([[x, 118], [x, 70]], 10, "#2a2430");
  for (const x of [290, 450, 610]) { p.ell(x, 60, 22, 34, "#e8e4ea", 7); }
  p.ell(300, 330, 50, 50, "#5a3a22", 10); p.ell(300, 330, 14, 14, "#caa060", 0); p.ell(600, 330, 50, 50, "#5a3a22", 10); p.ell(600, 330, 14, 14, "#caa060", 0);
  // horse
  const by = 220 + 3 * Math.sin(ph * 6.28);
  p.poly([[40, by - 40], [190, by - 50], [230, by], [190, by + 50], [60, by + 50], [20, by]], "#2a2428", 10);
  p.line([[200, by - 30], [150, by - 120], [130, by - 90]], "#2a2428", 40);
  p.ell(125, by - 98, 40, 28, "#2a2428", 8, 0, 360, 25);
  for (const [x, s] of [[60, 1], [110, -1], [160, 1], [200, -1]] as [number, number][]) p.line([[x, by + 40], [x + 12 * s * Math.sin(ph * 6.28), by + 110], [x + 16 * s, by + 150]], "#1c181e", 20);
};
/** a heat-wave steam puff of green-white breath (clean air): small happy clouds (400 x 300) */
export const breathDraw = (p: Pen, t: number) => {
  const g = p.g; g.save(); g.globalAlpha = Math.max(0, 1 - t);
  for (let i = 0; i < 4; i++) { const u = Math.min(1, t * 1.2 + i * 0.08); p.ell(60 + 60 * i * (0.5 + u), 150 - 30 * u * i * 0.5, 26 + 14 * u, 22 + 12 * u, "#f4fbff", 7); }
  g.restore();
};
/** a clean-water sparkle star (200 x 200): t = twinkle phase 0..1 */
export const glintDraw = (p: Pen, t: number) => {
  const s = Math.sin(t * Math.PI), r = 18 + 70 * s;
  p.poly([[100, 100 - r], [100 + r * 0.16, 100 - r * 0.16], [100 + r, 100], [100 + r * 0.16, 100 + r * 0.16], [100, 100 + r], [100 - r * 0.16, 100 + r * 0.16], [100 - r, 100], [100 - r * 0.16, 100 - r * 0.16]], "#ffffff", 0);
};

/** a velvet curtain being soaked: red velvet from the top, glowing green chemical rising from the bottom (soak 0..1); 600 x 700 */
export const curtainDraw = (p: Pen, o: { soak: number; drip: number }) => {
  const g = p.g, top = 40, bot = 640, sk = Math.min(1, o.soak);
  const body: P2[] = [[100, top], [500, top], [520, bot - 20], [450, bot], [380, bot - 24], [300, bot], [220, bot - 20], [150, bot], [80, bot - 18]];
  p.poly(body, "#9a1e2e", 12);
  p.clip(body, () => {
    for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "rgba(60,0,10,0.35)" : "rgba(255,120,130,0.22)"; g.fillRect(100 + i * 52, top, 26, bot); }
    const y0 = bot - (bot - top) * sk;
    const gr = g.createLinearGradient(0, y0 - 40, 0, y0 + 30); gr.addColorStop(0, "rgba(90,200,50,0)"); gr.addColorStop(1, "rgba(110,235,60,0.95)"); g.fillStyle = gr; g.fillRect(60, y0 - 40, 480, bot);
    g.fillStyle = "rgba(120,240,70,0.9)"; g.fillRect(60, y0 + 30, 480, bot);
    for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "rgba(20,90,20,0.3)" : "rgba(220,255,160,0.25)"; g.fillRect(100 + i * 52, y0 + 20, 26, bot); }
  });
  p.poly(body, null, 12);
  p.poly([[70, top - 18], [530, top - 18], [530, top + 8], [70, top + 8]], "#e0b040", 9);
  if (o.drip > 0) for (let k = 0; k < 3; k++) { const y = bot + 10 + 60 * ((o.drip + k * 0.33) % 1); p.ell(200 + k * 110, y, 12, 18, "#7cf04a", 5); }
};
/** a newspaper held up: grey columns of scribble, a big picture block (no words), 600 x 700 */
export const paperDraw = (p: Pen) => {
  p.poly([[60, 60], [540, 40], [560, 640], [40, 660]], "#f2ecda", 12);
  p.poly([[100, 110], [500, 98], [500, 230], [100, 240]], "#9a9aa6", 6);
  for (let c = 0; c < 2; c++) for (let i = 0; i < 9; i++) p.stroke([[90 + c * 230, 280 + i * 40], [290 + c * 230 - 30 * (i % 3), 276 + i * 40]], 9, "#7a7a86");
};
/** a clothes peg (item, 600 x 600) */
export const pegDraw = (p: Pen) => {
  p.poly([[230, 140], [330, 150], [350, 470], [260, 480]], "#e0aa5e", 14); p.poly([[300, 140], [390, 130], [360, 470], [330, 470]], "#c4883e", 12);
  p.ell(310, 250, 38, 38, "#9aa0a8", 10);
};
/** a pickaxe (item, 600 x 600) */
export const pickDraw = (p: Pen) => {
  p.line([[300, 540], [310, 130]], "#9a6a36", 36, true);
  p.poly([[110, 190], [200, 120], [310, 100], [420, 120], [500, 190], [430, 160], [310, 150], [190, 160]], "#8a929e", 12);
};
/** a brown-green blob of flow (200 x 200) */
export const gloopDraw = (p: Pen) => { p.ell(100, 104, 74, 58, "#8a8a38", 11); p.ell(78, 82, 26, 16, "#d2da72", 0); p.ell(124, 120, 12, 9, "#5d6a2a", 0); };
