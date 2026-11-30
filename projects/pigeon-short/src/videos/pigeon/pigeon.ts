// The stars of "Project Pigeon" (owner: characters): our own plump grey-blue pigeons drawn with the toon Pen (plum ink, painted
// crescent, soft flat colour), plus the story's small prop cards (cash, cheque, ballot slip, speech bubble, picture cards, the pigeon
// travel box, goggles on a peg, the ding ring). Pigeon canvas: 600 x 600 design units, soles at y = 545, side view faces +x.
// Poses: stand, peck (head dip / lunge), flutter (wing swing), raise a wing ("aye"), confused head tilt, proud puff, sigh, wink;
// harness + goggles variant, tiny peaked army cap. NEVER harmed: every face is cheerful, curious or dry.
import { Pen, INK, mul, mix, chaikin, ellPts, curve, rotAbout, lerp2, P2 } from "./toon";

export const PIG_FEET = 545 / 600;
const PC = { body: "#8e9db8", belly: "#b6c2d8", wing: "#6a79a0", wingD: "#4a577c", head: "#8393b6", tail: "#586792", beak: "#ecd6ca", cere: "#ffffff", eye: "#f7a01e", foot: "#f58aa2",
  green: "#2fbf94", purple: "#a063d6", strap: "#d08a2c", strapD: "#9a6218", brass: "#e2b340", glass: "#a9dcff", cap: "#6b7a46", capD: "#4c5a30" };
export type PigOpts = {
  view?: "side" | "front";
  head?: number;       // 0..1 head dip toward the ground (peck)
  lunge?: number;      // 0..1 head thrust forward (key peck)
  wing?: number;       // -0.3..1 wing angle (0 folded, 1 raised high; flutter = oscillating)
  tilt?: number;       // head tilt, radians (confused)
  puff?: number;       // 0..1 chest puff
  eye?: "open" | "shut" | "wink" | "droop" | "wide";
  look?: number;       // pupil -1..1 (side-eye = 1 toward the camera side)
  beak?: number;       // beak open 0..1
  harness?: boolean; goggles?: "down" | "up" | null; cap?: boolean;
  sigh?: number;       // 0..1 breath puff
  feet?: number;       // 0..1 feet tucked (hopping / flying)
  sit?: boolean;       // legs hidden (seated)
  brow?: number;       // 0..1 one eyebrow raised (a little ink arc)
  light?: number;
};
/** clip to the union of several closed shapes */
const clipU = (p: Pen, polys: P2[][], fn: () => void) => {
  const g = p.g; g.save(); g.beginPath();
  for (const pts of polys) { pts.forEach((q, i) => { const [x, y] = p.P(q[0], q[1]); if (i) g.lineTo(x, y); else g.moveTo(x, y); }); g.closePath(); }
  g.clip(); fn(); g.restore();
};
const smoothPoly = (pts: P2[], it = 2) => chaikin(pts, pts.map(() => false), it);
/** the union trick: ink every part first (stroke 2 x ol + ink fill), then fill every part: one clean outer outline */
const merged = (p: Pen, parts: { pts: P2[]; fill: string }[], ol: number) => {
  const g = p.g;
  for (const s of parts) { p.path(s.pts, true); g.fillStyle = INK; g.fill(); g.lineWidth = 2 * ol; g.strokeStyle = INK; g.lineJoin = "round"; g.stroke(); }
  for (const s of parts) { p.path(s.pts, true); g.fillStyle = s.fill; g.fill(); }
};
const star5 = (cx: number, cy: number, r: number): P2[] => { const o: P2[] = []; for (let j = 0; j < 10; j++) { const a = -Math.PI / 2 + (j * Math.PI) / 5, rr = j % 2 ? r * 0.45 : r; o.push([cx + rr * Math.cos(a), cy + rr * Math.sin(a)]); } return o; };

const gogLens = (p: Pen, x: number, y: number, r: number, tilt: number, ol = 5) => {
  p.ell(x, y, r + 7, r + 7, PC.brass, ol);
  const g = p.g; g.save(); g.globalAlpha = 0.34; p.ell(x, y, r - 1, r - 1, PC.glass, 0); g.restore();
  g.save(); g.globalAlpha = 0.9; p.ell(x - r * 0.3, y - r * 0.32, r * 0.3, r * 0.2, "#ffffff", 0, 0, 360, -35 + tilt); g.restore();
  p.ell(x, y, r + 7, r + 7, null, ol);
};
const eyeSide = (p: Pen, x: number, y: number, o: PigOpts, tilt: (x: number, y: number) => P2) => {
  const [ex, ey] = tilt(x, y), look = o.look ?? 0.3, k = o.eye ?? "open";
  if (k === "shut" || k === "wink") { p.stroke(curve([ex - 20, ey + 2], [ex, ey + (k === "wink" ? -14 : 6)], [ex + 20, ey + 2], 8), 8); return; }
  const r = k === "wide" ? 26 : 21;
  p.ell(ex, ey, r, r, PC.eye, 5);
  p.dot(ex + look * 6, ey + 1, k === "wide" ? 8 : 10, "#1a1220");
  if (k === "droop") { p.poly(ellPts(ex, ey - 6, r + 2, r - 2, 180, 360, 0, 14).concat([[ex + r + 2, ey - 6], [ex + r + 2, ey - r - 6], [ex - r - 2, ey - r - 6], [ex - r - 2, ey - 6]]), PC.head, 0); p.stroke([[ex - r, ey - 5], [ex + r, ey - 5]], 7); }
};
export const pigeonDraw = (p: Pen, o: PigOpts = {}) => {
  if (o.view === "front") return pigeonFront(p, o);
  const g = p.g, OL = 10, light = o.light ?? -2.1, puff = o.puff ?? 0, hd = o.head ?? 0, lg = o.lunge ?? 0, tilt = o.tilt ?? 0, ft = o.feet ?? 0;
  p.ol = OL;
  const Hx = 400 + lg * 52 + hd * 66, Hy = 240 + hd * 212 + lg * 16, NB: P2 = [318, 318];
  const T = (x: number, y: number): P2 => (tilt ? rotAbout([x, y], tilt, NB) : [x, y]);
  // legs (behind the body)
  if (!o.sit) for (const fx of [236, 302]) {
    const fy = 545 - ft * 62, hy2 = 474;
    p.line([[fx, hy2], [fx + (ft ? 14 : 0), fy]], PC.foot, 13);
    for (const [dx, dy] of ft ? [[24, 14], [18, 26], [2, 28]] : [[36, 4], [30, -6], [-18, 2]]) p.line([[fx + (ft ? 14 : 0), fy], [fx + (ft ? 14 : 0) + dx, fy + dy]], PC.foot, 10);
  }
  // tail
  p.poly(smoothPoly([[130, 328], [22, 300], [8, 366], [34, 420], [132, 420]], 2), PC.tail, OL);
  p.stroke([[110, 350], [30, 352]], 6, PC.wingD); p.stroke([[112, 382], [34, 394]], 6, PC.wingD);
  // body + neck + head: one merged silhouette
  const body: P2[] = [];
  for (let i = 0; i < 64; i++) { const a = (i / 64) * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), rx = 168 + (c > 0 ? puff * 36 * c : 0), ry = 134 + puff * 16 * Math.max(0, c); body.push([250 + rx * c, 372 + ry * s]); }
  const nA: P2 = [332, 312], nB: P2 = T(Hx - 16, Hy + 38), dx = nB[0] - nA[0], dy = nB[1] - nA[1], dl = Math.hypot(dx, dy) || 1, nx = -dy / dl, ny = dx / dl;
  const neck = smoothPoly([[nA[0] + nx * 62, nA[1] + ny * 62], [nB[0] + nx * 46, nB[1] + ny * 46], [nB[0] - nx * 46, nB[1] - ny * 46], [nA[0] - nx * 62, nA[1] - ny * 62]], 2);
  const hc = T(Hx, Hy), head = ellPts(hc[0], hc[1], 70, 66, 0, 360, (tilt * 180) / Math.PI, 40);
  merged(p, [{ pts: body, fill: PC.body }, { pts: neck, fill: PC.head }, { pts: head, fill: PC.head }], OL);
  // body shading + belly light + neck sheen
  p.shadedFill(body, PC.body, mul(PC.body, [0.74, 0.77, 0.9]), light, 176, 0.4);
  p.clip(body, () => { g.save(); g.globalAlpha = 0.7; p.ell(290, 430, 118, 74, PC.belly, 0, 0, 360, -8); g.restore(); });
  clipU(p, [neck, head], () => {
    const sx = (nA[0] + nB[0]) / 2, sy = (nA[1] + nB[1]) / 2, gr = g.createLinearGradient(sx - 60, sy - 30, sx + 60, sy + 50);
    gr.addColorStop(0, PC.green); gr.addColorStop(1, PC.purple);
    g.save(); g.globalAlpha = 0.95; g.fillStyle = gr; g.beginPath(); g.ellipse(sx + 4, sy + 18, 72, 54, 0.5 + tilt, 0, 7); g.fill(); g.restore();
  });
  p.shadedFill(head, "rgba(0,0,0,0)", "rgba(40,50,90,0.28)", light, 70, 0.5);
  // harness (over the body, under the wing)
  if (o.harness) {
    p.band(smoothPoly([[286, 252], [312, 372], [304, 502]], 2).slice(0, -1), PC.strap, 20, 4, "butt");
    p.band([[374, 300], [330, 404], [262, 496]], PC.strap, 18, 4, "butt");
    p.ell(336, 282, 15, 15, PC.brass, 5); p.ell(318, 440, 12, 12, PC.brass, 4);
  }
  // wing: a leaf rotated about the shoulder (0 = folded along the back, 1 = raised forward-up)
  const wa = ((o.wing ?? 0) * 125 * Math.PI) / 180, S: P2 = [322, 330];
  const wl: P2[] = smoothPoly([[0, -34], [-70, -52], [-160, -34], [-228, 24], [-172, 66], [-92, 60], [-16, 38]], 2);
  const W = wl.map(([x, y]) => { const [rx, ry] = [x * Math.cos(wa) - y * Math.sin(wa), x * Math.sin(wa) + y * Math.cos(wa)]; return [S[0] + rx, S[1] + ry] as P2; });
  p.shadedFill(W, PC.wing, mul(PC.wing, [0.78, 0.8, 0.9]), light, 160, 0.3);
  p.clip(W, () => {
    for (const bx of [-100, -140]) { const a: P2 = [bx, -70], b: P2 = [bx - 8, 80]; const pa = [a, b].map(([x, y]) => [S[0] + x * Math.cos(wa) - y * Math.sin(wa), S[1] + x * Math.sin(wa) + y * Math.cos(wa)] as P2); p.stroke(pa, 15, PC.wingD); }
  });
  p.poly(W, null, OL);
  // goggle strap / cap behind the face
  if (o.goggles === "down") { const [a, b] = [T(Hx - 66, Hy - 8), T(Hx + 18, Hy - 12)]; p.band([a, b], "#5a3a22", 14, 3, "butt"); }
  if (o.goggles === "up") { const [a, b] = [T(Hx - 66, Hy - 34), T(Hx + 62, Hy - 44)]; p.band([a, b], "#5a3a22", 14, 3, "butt"); }
  // beak + cere
  const bo = (o.beak ?? 0) * 22;
  const bs = (x: number, y: number) => T(Hx + x, Hy + y);
  p.poly([bs(46, 14 + bo * 0.4), bs(106, 18 + bo), bs(50, 30 + bo * 0.4)].map((q) => q), PC.beak, 7);
  if (bo > 4) p.poly([bs(48, 10), bs(104, 12), bs(104, 20 + bo), bs(48, 22)].map((q) => q), "#5a1e28", 0);
  p.poly(smoothPoly([bs(44, -6), bs(112, 8), bs(100, 16), bs(46, 24)], 1), PC.beak, 8);
  { const [cx, cy] = bs(58, -4); p.ell(cx, cy, 16, 12, PC.cere, 4); p.dot(cx + 6, cy, 3); }
  // eye
  eyeSide(p, Hx + 20, Hy - 14, o, T);
  if (o.brow) { const [a, b] = [T(Hx + 0, Hy - 44 - 8 * o.brow), T(Hx + 46, Hy - 38 - 20 * o.brow)]; p.stroke([a, b], 9); }
  if (o.goggles === "down") { const [lx, ly] = T(Hx + 20, Hy - 14); gogLens(p, lx, ly, 30, tilt); }
  if (o.goggles === "up") { const [lx, ly] = T(Hx + 4, Hy - 58); gogLens(p, lx, ly, 27, tilt); }
  if (o.cap) {
    const c = (x: number, y: number) => T(Hx + x, Hy + y);
    p.poly(smoothPoly([c(-54, -34), c(-48, -72), c(-12, -98), c(32, -90), c(52, -56), c(54, -32)], 2), PC.cap, 8);
    p.band([c(-56, -34), c(56, -30)], PC.capD, 17, 3, "butt");
    p.poly([c(30, -40), c(100, -34), c(96, -22), c(30, -28)], PC.capD, 6);
    const [bx, by] = c(14, -64); p.poly(star5(bx, by, 14), PC.brass, 3);
  }
  if ((o.sigh ?? 0) > 0) {
    const k = o.sigh!, [sx, sy] = bs(110 + 30 * k, 20 + 18 * k);
    g.save(); g.globalAlpha = 0.85 * (1 - 0.5 * k); p.ell(sx, sy, 22 + 16 * k, 16 + 10 * k, "#e8eef8", 4); p.ell(sx + 28 * k, sy + 12 * k, 14 + 10 * k, 11 + 7 * k, "#e8eef8", 3); g.restore();
  }
};

const pigeonFront = (p: Pen, o: PigOpts) => {
  const g = p.g, OL = 10, light = o.light ?? -2.1, puff = o.puff ?? 0, tilt = o.tilt ?? 0, ft = o.feet ?? 0;
  p.ol = OL;
  const NB: P2 = [300, 312], dy = (o.head ?? 0) * 46, T = (x: number, y: number): P2 => { const yy = y < 300 ? y + dy : y; return tilt ? rotAbout([x, yy], tilt, NB) : [x, yy]; };
  if (!o.sit) for (const fx of [248, 352]) {
    const fy = 545 - ft * 60;
    p.line([[fx, 486], [fx, fy]], PC.foot, 13);
    for (const dx of [-26, 0, 26]) p.line([[fx, fy], [fx + dx, fy + 14 - Math.abs(dx) * 0.15]], PC.foot, 10);
  }
  const body = ellPts(300, 398, 148 + puff * 26, 142 + puff * 14, 0, 360, 0, 56);
  const hc = T(300, 228), head = ellPts(hc[0], hc[1], 82, 78, 0, 360, (tilt * 180) / Math.PI, 40);
  const neck = smoothPoly([[236, 330], [364, 330], [352, 270], [248, 270]].map(([x, y]) => (y < 300 ? T(x, y) : [x, y]) as P2), 2);
  merged(p, [{ pts: body, fill: PC.body }, { pts: neck, fill: PC.head }, { pts: head, fill: PC.head }], OL);
  p.shadedFill(body, PC.body, mul(PC.body, [0.74, 0.77, 0.9]), light, 160, 0.4);
  p.clip(body, () => { g.save(); g.globalAlpha = 0.7; p.ell(300, 440, 96, 78, PC.belly, 0, 0, 360, 0); g.restore(); });
  clipU(p, [neck, head], () => {
    const gr = g.createLinearGradient(220, 290, 380, 330); gr.addColorStop(0, PC.green); gr.addColorStop(0.5, PC.purple); gr.addColorStop(1, PC.green);
    g.save(); g.globalAlpha = 0.95; g.fillStyle = gr; g.beginPath(); g.ellipse(300, 306, 104, 40, 0, 0, 7); g.fill(); g.restore();
  });
  p.shadedFill(head, "rgba(0,0,0,0)", "rgba(40,50,90,0.25)", light, 80, 0.5);
  // folded wings: two darker lobes on the flanks; one swings out and up when raised
  const wi = o.wing ?? 0;
  for (const sd of [-1, 1]) {
    const raise = sd > 0 ? wi : 0, a = (-sd * raise * 128 * Math.PI) / 180, S: P2 = [300 + sd * 120, 330];
    const lobe: P2[] = smoothPoly([[0, -30], [sd * 40, -44], [sd * 62, 10], [sd * 54, 96], [sd * 8, 150], [-sd * 14, 100], [-sd * 12, 30]], 2);
    const R = lobe.map(([x, y]) => [S[0] + x * Math.cos(a) - y * Math.sin(a), S[1] + x * Math.sin(a) + y * Math.cos(a)] as P2);
    const rot = (raise ? R : lobe.map(([x, y]) => [S[0] + x, S[1] + y] as P2));
    p.shadedFill(rot, PC.wing, mul(PC.wing, [0.78, 0.8, 0.9]), light, 90, 0.3);
    p.poly(rot, null, OL);
  }
  // harness: two straps over the chest meeting at a brass ring
  if (o.harness) { p.band([[208, 330], [300, 372], [214, 520]], PC.strap, 18, 4, "butt"); p.band([[392, 330], [300, 372], [386, 520]], PC.strap, 18, 4, "butt"); p.ell(300, 372, 16, 16, PC.brass, 5); }
  // goggles strap
  if (o.goggles === "down") { const a = T(218, 214), b = T(382, 214); p.band([a, b], "#5a3a22", 14, 3, "butt"); }
  if (o.goggles === "up") { const a = T(220, 176), b = T(380, 176); p.band([a, b], "#5a3a22", 14, 3, "butt"); }
  // eyes
  for (const sd of [-1, 1]) {
    const [ex, ey] = T(300 + sd * 40, 222), k = o.eye ?? "open", closed = k === "shut" || (k === "wink" && sd > 0);
    if (closed) p.stroke(curve([ex - 20, ey + 2], [ex, ey + (k === "wink" ? -14 : 6)], [ex + 20, ey + 2], 8), 8);
    else { const r = k === "wide" ? 26 : 22; p.ell(ex, ey, r, r, PC.eye, 5); p.dot(ex + (o.look ?? 0) * 7, ey + 2, k === "wide" ? 8 : 10, "#1a1220"); if (k === "droop") { p.poly([[ex - r - 2, ey - r - 6], [ex + r + 2, ey - r - 6], [ex + r + 2, ey - 5], [ex - r - 2, ey - 5]], PC.head, 0); p.stroke([[ex - r, ey - 5], [ex + r, ey - 5]], 7); } }
    if (o.goggles === "down") gogLens(p, ex, ey, 31, tilt);
    if (o.goggles === "up") { const [lx, ly] = T(300 + sd * 44, 168); gogLens(p, lx, ly, 27, tilt); }
  }
  // beak + cere
  const bo = (o.beak ?? 0) * 18, b0 = T(300, 252);
  p.poly([[b0[0] - 20, b0[1] - 4], [b0[0] + 20, b0[1] - 4], [b0[0], b0[1] + 38 + bo]], PC.beak, 7);
  if (bo > 4) p.poly([[b0[0] - 10, b0[1] + 10], [b0[0] + 10, b0[1] + 10], [b0[0], b0[1] + 24 + bo]], "#5a1e28", 0);
  p.ell(b0[0], b0[1] - 10, 18, 11, PC.cere, 4);
  if (o.brow) { const a = T(300 + 14, 190 - 8 * o.brow), b = T(300 + 70, 176 - 18 * o.brow); p.stroke([a, b], 9); }
  if (o.cap) {
    const c = (x: number, y: number) => T(300 + x, y);
    p.poly(smoothPoly([c(-70, 168), c(-62, 120), c(-20, 90), c(30, 92), c(66, 122), c(72, 168)], 2), PC.cap, 8);
    p.band([c(-72, 166), c(74, 166)], PC.capD, 18, 3, "butt");
    p.poly([c(-50, 176), c(50, 176), c(60, 192), c(-60, 192)], PC.capD, 6);
    const [bx, by] = c(0, 130); p.poly(star5(bx, by, 15), PC.brass, 3);
  }
  if ((o.sigh ?? 0) > 0) { const k = o.sigh!; g.save(); g.globalAlpha = 0.85 * (1 - 0.5 * k); p.ell(340 + 30 * k, 300 + 20 * k, 20 + 14 * k, 14 + 8 * k, "#e8eef8", 4); g.restore(); }
};

// ---------------- prop + effect cards (600 x 600 unless noted) ----------------
const paper = (p: Pen, pts: P2[], fill = "#fbf6e6", ol = 5) => p.poly(pts, fill, ol);
/** a thick wad of banknotes (green, a white band, a star emblem: no digits) with a few gold coins */
export const fxCash = (p: Pen) => {
  const G = ["#4f9a52", "#5aa85a", "#6ab868"];
  for (let k = 0; k < 4; k++) p.poly([[70 + k * 4, 330 - k * 26], [514 + k * 4, 318 - k * 26], [524 + k * 4, 416 - k * 26], [78 + k * 4, 430 - k * 26]], G[k % 3], 7);
  p.poly([[74, 326], [518, 314], [528, 412], [82, 426]], "#6cc06a", 7);
  p.poly([[74, 326], [518, 314], [528, 412], [82, 426]], null, 7);
  p.ell(300, 372, 54, 46, "#4f9a52", 6); p.poly(star5(300, 372, 36), "#f3e6a0", 4);
  p.poly([[70, 336], [96, 334], [104, 424], [78, 426]], "#2e7a3a", 0); p.poly([[498, 316], [524, 314], [532, 410], [506, 412]], "#2e7a3a", 0);
  p.band([[246, 300], [250, 468]], "#f4efe0", 56, 6, "butt");
  p.poly(star5(248, 384, 22), "#4f9a52", 0);
  for (const [x, y, r] of [[470, 470, 38], [420, 500, 30], [530, 506, 26]]) { p.ell(x, y, r, r * 0.92, "#e8b020", 6); p.ell(x, y, r * 0.62, r * 0.56, "#ffd84a", 3); }
};
/** a cheque: cream paper, blue border, a coin emblem, scribble lines, a loopy signature (pictures only) */
export const fxCheque = (p: Pen) => {
  paper(p, [[40, 150], [560, 140], [566, 440], [46, 452]]);
  p.poly([[62, 172], [538, 164], [544, 420], [68, 430]], null, 5);
  p.ell(112, 224, 40, 40, "#e8b020", 6); p.ell(112, 224, 24, 24, "#ffd84a", 3);
  for (const [y, w] of [[226, 280], [276, 340], [326, 200]]) p.stroke([[190, y], [190 + w, y - 2]], 9, "#3a4a7a");
  p.stroke(curve([330, 396], [380, 350], [430, 392], 8).concat(curve([430, 392], [470, 420], [520, 360], 8)), 7, "#2a3a8a");
  p.ell(480, 232, 40, 40, null, 6); p.poly(star5(480, 232, 30), "#cf3a34", 3);
};
/** a ballot slip (a small paper with a bullseye mark) */
export const fxSlip = (p: Pen) => {
  paper(p, [[150, 150], [450, 160], [440, 440], [160, 430]], "#ffffff", 7);
  p.ell(300, 300, 84, 84, "#ffffff", 7); p.ell(300, 300, 58, 58, "#d8342e", 0); p.ell(300, 300, 32, 32, "#ffffff", 0); p.ell(300, 300, 14, 14, "#d8342e", 0);
};
/** a bullseye target picture card on a little easel board */
export const fxPicture = (p: Pen, kind: "bullseye" | "cloud" | "worm") => {
  p.poly([[80, 80], [520, 80], [520, 520], [80, 520]], "#f6f0dc", 9);
  if (kind === "bullseye") { for (const [r, c] of [[170, "#d8342e"], [128, "#ffffff"], [88, "#d8342e"], [48, "#ffffff"], [20, "#d8342e"]] as [number, string][]) p.ell(300, 300, r, r, c, 5); }
  else if (kind === "cloud") { p.poly([[140, 400], [120, 330], [180, 270], [230, 280], [260, 220], [340, 220], [380, 270], [440, 270], [480, 340], [450, 400]], "#ffffff", 7); p.ell(210, 300, 52, 44, "#ffffff", 0); p.ell(370, 290, 70, 58, "#ffffff", 0); p.poly([[140, 400], [450, 400]], null, 0); }
  else { const w = curve([150, 420], [260, 250], [330, 380], 12).concat(curve([330, 380], [400, 480], [460, 300], 12)); p.stroke(w, 46, INK); p.stroke(w, 34, "#e8809a"); p.dot(150, 420, 22, "#e8809a"); p.dot(458, 306, 22, "#e8809a"); p.dot(150, 414, 5); }
};
/** a speech bubble with a pigeon pictogram inside (the coworker's tease) 600 x 600, the tail points down-left */
export const fxSpeechPig = (p: Pen) => {
  p.poly(chaikin([[70, 140], [530, 130], [548, 400], [60, 410]], [false, false, false, false], 3).concat([]), "#ffffff", 9);
  p.poly([[150, 396], [120, 520], [250, 404]], "#ffffff", 9); p.poly([[140, 390], [250, 394], [152, 440]], "#ffffff", 0);
  const g = p.g; g.save(); g.translate(300, 276); g.scale(0.34, 0.34); g.translate(-300, -300); pigeonDraw(p, { view: "side", eye: "open", look: 0.3 }); g.restore();
};
/** the pigeon travel box (shot 10): a slatted wooden crate with a handle, a pigeon head peeking over the rim, side-eye option */
export const fxPigeonBox = (p: Pen, sideEye: number) => {
  const g = p.g; g.save(); g.translate(300, 230); g.scale(0.46, 0.46); g.translate(-300, -300);
  pigeonDraw(p, { view: "front", eye: sideEye > 0.5 ? "droop" : "open", look: sideEye > 0.5 ? 1 : 0, tilt: sideEye > 0.5 ? 0.14 : 0, sit: true }); g.restore();
  p.poly([[110, 300], [490, 300], [500, 540], [100, 540]], "#c8944e", 9);
  for (const x of [160, 240, 320, 400, 460]) p.stroke([[x, 308], [x - 2, 534]], 6, "#8a5c2a");
  for (const [x, y] of [[200, 420], [300, 420], [400, 420]]) p.ell(x, y, 15, 15, "#2a1c28", 0);
  p.stroke([[190, 300], [200, 258], [400, 258], [410, 300]], 12, INK);
};
/** tiny aviator goggles hanging on a peg / hook (item card) */
export const fxGogglesHang = (p: Pen) => {
  p.stroke([[300, 60], [300, 150]], 12, "#5a3a22"); p.ell(300, 60, 20, 20, "#8a8a98", 6);
  p.band(curve([210, 220], [300, 150], [390, 220], 10), "#5a3a22", 14, 3, "round");
  for (const x of [226, 374]) { p.ell(x, 262, 54, 54, PC.brass, 7); p.ell(x, 262, 40, 40, PC.glass, 0); p.ell(x - 14, 248, 14, 9, "#ffffff", 0, 0, 360, -35); p.ell(x, 262, 54, 54, null, 7); }
};
/** a pigeon harness hanging on a hook (straps and a brass ring) */
export const fxHarnessHang = (p: Pen) => {
  p.ell(300, 70, 22, 22, "#8a8a98", 6);
  p.band([[300, 86], [208, 300], [250, 460]], PC.strap, 26, 5, "butt"); p.band([[300, 86], [392, 300], [350, 460]], PC.strap, 26, 5, "butt");
  p.band([[208, 300], [392, 300]], PC.strap, 22, 5, "butt");
  p.ell(300, 300, 24, 24, PC.brass, 6); p.ell(300, 86, 16, 16, PC.brass, 5);
  p.stroke([[250, 460], [350, 460]], 18, INK); p.stroke([[250, 460], [350, 460]], 10, PC.strapD);
};
/** the "ding": a gold ring + star flash for a hit (t 0..1) 600 x 600 */
export const fxDing = (p: Pen, t: number) => {
  const r = 60 + 190 * t, a = 1 - t, g = p.g;
  g.save(); g.globalAlpha = Math.max(0, a);
  p.ell(300, 300, r, r, null, 16); g.strokeStyle = "#fff2a8"; g.lineWidth = 22 * (1 - t); g.beginPath(); g.arc(300, 300, r, 0, 7); g.stroke();
  for (let k = 0; k < 8; k++) { const an = (k * Math.PI) / 4 + 0.3, r0 = r * 0.5, r1 = r * 0.86; p.stroke([[300 + r0 * Math.cos(an), 300 + r0 * Math.sin(an)], [300 + r1 * Math.cos(an), 300 + r1 * Math.sin(an)]], 12, "#ffd84a"); }
  g.restore();
};
/** a tiny pellet (item card) */
export const fxPellet = (p: Pen) => { p.ell(300, 300, 120, 100, "#a8743a", 22); p.ell(270, 266, 36, 22, "#d4a066", 0, 0, 360, -20); };
export { mix };

/** a rubber stamp held by an arm that comes from the top of the card (600 x 600): a turned wooden handle, a dark collar, a red block;
 *  the block bottom is at y = 540; sleeve = the cuff colour of the arm (grey suit / white uniform) */
export const fxStamp = (p: Pen, sleeve = "#5a5a6e", cuff = "#f4efe6") => {
  p.band([[330, -40], [310, 90]], sleeve, 96, 4, "butt"); p.band([[310, 70], [304, 130]], cuff, 104, 4, "butt");
  p.poly([[240, 330], [360, 330], [352, 470], [248, 470]], "#1f1a22", 8);
  p.poly(smoothPoly([[252, 130], [352, 130], [372, 250], [350, 330], [252, 330], [232, 250]], 2), "#b8794a", 9);
  p.stroke([[262, 170], [262, 300]], 12, "#e0a874");
  for (const x of [270, 330]) p.stroke([[x - 22, 118], [x + 22, 118]], 0.01, INK);
  p.ell(300, 132, 64, 40, "#fbf7f2", 7);                         // the fist wrapped round the handle
  p.stroke(curve([262, 150], [300, 170], [340, 150], 8), 6, "#a09088");
  p.poly([[226, 470], [374, 470], [388, 540], [212, 540]], "#d8222a", 9);
  p.poly([[236, 480], [364, 480], [372, 500], [228, 500]], "#ff6a62", 0);
};
/** a thick project folder lying flat (manila, a red band with a bullseye) */
export const fxFolderCard = (p: Pen) => {
  p.poly([[100, 190], [220, 170], [260, 130], [520, 150], [520, 470], [100, 480]], "#e4c27a", 9);
  p.poly([[100, 210], [520, 196], [520, 470], [100, 480]], "#f0d28c", 9);
  p.band([[100, 330], [520, 322]], "#d8342e", 40, 5, "butt");
  p.ell(310, 330, 52, 52, "#ffffff", 7); p.ell(310, 330, 32, 32, "#d8342e", 0); p.ell(310, 330, 12, 12, "#ffffff", 0);
  for (let k = 0; k < 3; k++) p.stroke([[110, 480 + k * 7], [520, 470 + k * 7]], 5, "#f4efe0");
};
