// The creatures and small picture cards of "The Great Moon Hoax" (owner: characters): the cute friendly MAN-BATS (square cards, 600 x 600
// design, feet at y ~ 545), the rainbow-maned UNICORN, a cricket, the newspaper and its sun-face masthead, the coin-bag crown, the phone feed,
// thought bubbles, the invention stamp mark, a calendar leaf, hearts, the eye at the eyepiece. All drawn with the toon.ts Pen (plum ink,
// flat fills with painted crescents). No words, no digits: squiggle lines and pictograms only.
import { Pen, INK, mul, mix } from "./toon";

type P2 = [number, number];
const rad = (d: number) => (d * Math.PI) / 180;
export const ellPts = (cx: number, cy: number, rx: number, ry: number, a0 = 0, a1 = 360, rot = 0, n = 40): P2[] => {
  const r = rad(rot), pts: P2[] = [];
  for (let i = 0; i <= n; i++) { const a = rad(a0 + ((a1 - a0) * i) / n), x = rx * Math.cos(a), y = ry * Math.sin(a); pts.push([cx + x * Math.cos(r) - y * Math.sin(r), cy + x * Math.sin(r) + y * Math.cos(r)]); }
  return pts;
};
const rr = (x0: number, y0: number, x1: number, y1: number): P2[] => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
const quad = (a: P2, c: P2, b: P2, n = 8): P2[] => { // quadratic curve a -> b bowed through control point c
  const o: P2[] = [];
  for (let i = 0; i <= n; i++) { const t = i / n, s = 1 - t; o.push([s * s * a[0] + 2 * s * t * c[0] + t * t * b[0], s * s * a[1] + 2 * s * t * c[1] + t * t * b[1]]); }
  return o;
};

// ---------------------------------------------------------------- the man-bat
export const FUR = "#8666bc", FUR_D = "#6446a0", BELLY = "#f2e2fa", EAR_IN = "#ff9fc0", WING = "#ffb08c", WING_D = "#ec7a62", BONE = "#7a5a9a";
export type MbArm = "down" | "wave" | "thumb" | "hold" | "cheer";
export type MbOpts = {
  armR?: MbArm; armL?: MbArm; wing?: number; flap?: number; eyes?: "open" | "wink" | "happy" | "up"; mouth?: "smile" | "open" | "grin"; paper?: boolean; wave?: number;
  light?: number; blink?: number; look?: number;
};
const wingDraw = (p: Pen, s: number, w: number, f: number) => {
  const S: P2 = [300 + s * 56, 350];
  const Wr: P2 = [300 + s * (118 + 176 * w), 308 - 96 * w - 70 * f];
  const F1: P2 = [300 + s * (172 + 250 * w), 270 - 70 * w - 110 * f];
  const F2: P2 = [300 + s * (150 + 200 * w), 392 - 36 * w - 50 * f];
  const F3: P2 = [300 + s * (118 + 140 * w), 452 - 12 * w - 18 * f];
  const H: P2 = [300 + s * 64, 478];
  const pts: P2[] = [S, Wr, F1, ...quad(F1, [(F1[0] + F2[0]) / 2 - s * 26, (F1[1] + F2[1]) / 2 - 8], F2).slice(1), ...quad(F2, [(F2[0] + F3[0]) / 2 - s * 24, (F2[1] + F3[1]) / 2 - 6], F3).slice(1),
    ...quad(F3, [(F3[0] + H[0]) / 2 - s * 18, (F3[1] + H[1]) / 2 - 4], H).slice(1)];
  p.poly(pts, WING, 11);
  // inner shade near the body and the finger bones
  p.poly([S, [S[0] + s * 40, S[1] + 30], [H[0] + s * 8, H[1] - 12], H], WING_D, 0);
  for (const F of [F1, F2, F3]) p.stroke([Wr, [(Wr[0] + F[0]) / 2, (Wr[1] + F[1]) / 2 - 6], F], 8, BONE);
  p.stroke([S, Wr], 11, BONE);
  p.dot(Wr[0], Wr[1], 10, "#f6e8ff");
};
const handAt = (p: Pen, x: number, y: number, r = 19) => {
  p.ell(x, y, r, r, FUR, 8);
  for (const k of [-1, 0, 1]) p.dot(x + k * 10, y - r * 0.8, 5.5, FUR);
};
const armDraw = (p: Pen, s: number, pose: MbArm, wv: number, paper: boolean) => {
  const S: P2 = [300 + s * 66, 362];
  if (pose === "down") { p.band([S, [S[0] + s * 26, 420], [S[0] + s * 24, 462]], FUR, 28, 6, "round"); handAt(p, S[0] + s * 24, 468, 17); return; }
  if (pose === "hold") { const hx = 300 + s * 100; p.band([S, [S[0] + s * 34, 420], [hx, 410]], FUR, 28, 6, "round"); handAt(p, hx, 408, 17); return; }
  if (pose === "thumb") {
    const hx = S[0] + s * 92, hy = 330; p.band([S, [S[0] + s * 52, 390], [hx, hy]], FUR, 28, 6, "round");
    p.ell(hx, hy, 24, 22, FUR, 8); p.poly([[hx - 10, hy - 6], [hx - 12, hy - 46], [hx + 4, hy - 50], [hx + 8, hy - 8]], FUR, 8);
    for (const k of [0, 1, 2]) p.stroke([[hx - 14 + k * 14, hy + 6], [hx - 10 + k * 14, hy + 14]], 3, FUR_D);
    return;
  }
  // wave / cheer: the arm up, the hand swinging side to side
  const sw = pose === "wave" ? 34 * wv : 0, up = pose === "cheer" ? 150 : 120;
  const hx = S[0] + s * (74 + (pose === "cheer" ? 14 : 0)) + sw, hy = S[1] - up - 40;
  p.band([S, [S[0] + s * 70, S[1] - 20], [hx, hy + 26]], FUR, 28, 6, "round");
  handAt(p, hx, hy, 21);
  void paper;
};
/** a small, friendly, big-eyed bat person (square card 600 x 600, feet at y ~ 545, facing the lens) */
export const mbDraw = (p: Pen, o: MbOpts) => {
  const wv = o.wave ?? 0, spread = o.wing ?? 0.25, flap = o.flap ?? 0;
  // wings behind everything
  wingDraw(p, -1, spread, flap); wingDraw(p, 1, spread, flap);
  // feet + body
  for (const s of [-1, 1]) { p.ell(300 + s * 44, 520, 34, 18, FUR_D, 9); for (const k of [-1, 0, 1]) p.stroke([[300 + s * 44 + k * 12, 524], [300 + s * 44 + k * 14, 534]], 3.5, INK); }
  p.ell(300, 398, 86, 108, FUR, 11);
  p.ell(300, 420, 56, 76, BELLY, 6);
  // tiny fur tufts on the belly
  for (const [x, y] of [[274, 392], [318, 372], [296, 432], [330, 420]]) p.stroke([[x - 7, y], [x, y + 9], [x + 7, y]], 3, mul(BELLY, [0.8, 0.74, 0.86]));
  // ears
  for (const s of [-1, 1]) {
    p.poly([[300 + s * 36, 168], [300 + s * 96, 52], [300 + s * 126, 70], [300 + s * 104, 170]], FUR, 11);
    p.poly([[300 + s * 52, 160], [300 + s * 93, 86], [300 + s * 108, 98], [300 + s * 98, 160]], EAR_IN, 0);
  }
  // head
  p.ell(300, 236, 106, 94, FUR, 12);
  p.ell(300, 270, 66, 50, BELLY, 0);
  p.poly(quad([282, 150], [300, 128], [318, 150]).concat([[318, 160], [300, 168], [282, 160]]), FUR_D, 0);
  // cheeks
  for (const s of [-1, 1]) p.ell(300 + s * 76, 266, 20, 13, "rgba(255,130,170,0.55)", 0);
  // eyes: big and shiny
  const lid = o.blink ?? 0;
  for (const s of [-1, 1]) {
    const ex = 300 + s * 40, ey = 232;
    const happy = o.eyes === "happy" || (o.eyes === "wink" && s === 1) || lid >= 1;
    if (happy) { p.arc(ex, ey + 6, 26, 22, 200, 340, 10, INK); continue; }
    p.ell(ex, ey, 31, 38 * (1 - 0.5 * lid), "#ffffff", 8);
    const px = ex + (o.look ?? 0) * 8 * (s > 0 ? 1 : 1), py = ey + (o.eyes === "up" ? -8 : 4) ;
    p.ell(px, py, 21, 27 * (1 - 0.5 * lid), "#2a2038", 0);
    p.dot(px - 7, py - 10, 8, "#ffffff"); p.dot(px + 8, py + 8, 3.6, "#ffffff");
  }
  // nose + mouth (small, sweet; never a fang)
  p.poly([[288, 262], [312, 262], [300, 276]], "#ff8fb0", 5);
  if (o.mouth === "open") { p.poly(ellPts(300, 296, 21, 15, 0, 180, 0, 14), "#7a2a40", 6); p.ell(300, 304, 11, 6, "#ff8a9a", 0, 180, 360); }
  else if (o.mouth === "grin") { p.poly(quad([268, 282], [300, 330], [332, 282]).concat([[300, 284]]), "#7a2a40", 6); p.ell(300, 306, 13, 7, "#ff8a9a", 0); }
  else { p.arc(300, 282, 24, 15, 20, 160, 6); }
  // arms
  armDraw(p, -1, o.armL ?? "down", wv, false);
  if (o.paper) {
    p.poly(rr(206, 334, 394, 470), "#f6f0dc", 8);
    p.stroke([[300, 338], [300, 466]], 3, "#b8ae92");
    for (const x of [222, 312]) for (let k = 0; k < 5; k++) p.stroke([[x, 352 + k * 22], [x + 18, 358 + k * 22], [x + 34, 352 + k * 22], [x + 56, 358 + k * 22], [x + 70, 352 + k * 22]], 3, "#8a8272");
    handAt(p, 196, 400, 17); handAt(p, 404, 400, 17);
  } else armDraw(p, 1, o.armR ?? "down", wv, false);
};

// ---------------------------------------------------------------- the unicorn
export type UniOpts = { pose: "graze" | "stand" | "prance"; phase: number; blink?: number };
const RAINBOW = ["#ff5a7a", "#ff9a3c", "#ffd83a", "#52c46a", "#3aa0f0", "#9a64e0"];
const stripes = (p: Pen, path: P2[], w: number, off: P2) => { // parallel coloured strokes along a path
  RAINBOW.forEach((c, i) => p.stroke(path.map(([x, y]) => [x + off[0] * (i - 2.5), y + off[1] * (i - 2.5)] as P2), w, c));
};
/** a white unicorn with a rainbow mane, side view facing screen right on a 600 x 600 canvas, hooves at y ~ 525 */
export const unicornDraw = (p: Pen, o: UniOpts) => {
  const ph = o.phase, bob = o.pose === "prance" ? 12 * Math.abs(Math.sin(ph * Math.PI * 2)) : 0;
  const WHITE = "#fffaf6", SHADE = "#dcd4ee", HOOF = "#ffc86a";
  const graze = o.pose === "graze";
  // tail (behind): a fat rainbow swoosh
  const tail: P2[] = quad([118, 330 - bob], [40, 300 - bob], [60, 450 - bob], 10).concat(quad([60, 450 - bob], [90, 500], [150, 470], 8).slice(1));
  p.stroke(tail, 70, INK); stripes(p, tail, 11, [5, 4]);
  // legs: far pair darker, near pair white
  const leg = (x: number, far: boolean, swing: number) => {
    const top: P2 = [x, 410 - bob], bot: P2 = [x + swing, 508];
    p.band([top, [x + swing * 0.4, 460], bot], far ? SHADE : WHITE, 32, 7, "round");
    p.poly([[bot[0] - 17, 498], [bot[0] + 17, 498], [bot[0] + 19, 524], [bot[0] - 19, 524]], HOOF, 6);
  };
  const sw = o.pose === "prance" ? 22 * Math.sin(ph * Math.PI * 2) : 0;
  leg(190, true, -sw); leg(352, true, sw); leg(150, false, sw); leg(396, false, -sw);
  // body
  p.shadedFill(ellPts(270, 370 - bob, 170, 92), WHITE, SHADE, rad(-110), 170, 0.45);
  p.poly(ellPts(270, 370 - bob, 170, 92), null, 11);
  // neck + head
  const nk: P2[] = graze
    ? [[372, 330 - bob], [452, 330], [486, 420], [470, 486], [412, 470], [418, 410], [350, 400]]
    : [[372, 330 - bob], [430, 270], [470, 226], [510, 252], [470, 330], [420, 400], [350, 400]];
  p.poly(nk, WHITE, 11);
  const hc: P2 = graze ? [468, 492] : [514, 236], hr = graze ? 62 : 56;
  const hrot = graze ? 70 : -28;
  // mane along the back of the neck
  const mane: P2[] = graze ? quad([362, 316 - bob], [430, 290], [470, 360]).concat(quad([470, 360], [490, 400], [466, 456]).slice(1)) : quad([380, 312 - bob], [410, 230], [468, 186]);
  p.stroke(mane, 56, INK); stripes(p, mane, 10, [graze ? 6 : 4, graze ? -4 : 5]);
  // head
  p.poly(ellPts(hc[0], hc[1], hr + 12, hr - 8, 0, 360, hrot), WHITE, 11);
  const mz: P2 = graze ? [hc[0] + 6, hc[1] + 44] : [hc[0] + 44, hc[1] + 16];
  p.ell(mz[0], mz[1], 30, 22, "#ffe9f0", 7, 0, 360, hrot);
  p.dot(mz[0] + (graze ? 8 : 12), mz[1] + (graze ? 2 : -2), 4.5, INK);
  // chewing mouth
  const ch = graze ? 4 * Math.sin(ph * Math.PI * 4) : 0;
  p.arc(mz[0] - 6, mz[1] + 10 + ch, 12, 6, 20, 160, 4.5);
  // horn: golden spiral cone out of the forehead
  const hb: P2 = graze ? [hc[0] + 32, hc[1] - 30] : [hc[0] + 4, hc[1] - 44];
  const dir: P2 = graze ? [0.78, 0.63] : [0.35, -0.94];
  const tip: P2 = [hb[0] + dir[0] * 120, hb[1] + dir[1] * 120];
  const nx = -dir[1] * 17, ny = dir[0] * 17;
  p.poly([[hb[0] + nx, hb[1] + ny], tip, [hb[0] - nx, hb[1] - ny]], "#ffd84a", 9);
  for (let k = 1; k < 5; k++) { const t = k / 5.4, cx = hb[0] + dir[0] * 120 * t, cy = hb[1] + dir[1] * 120 * t, w = 1 - t; p.stroke([[cx + nx * w, cy + ny * w + 5], [cx - nx * w, cy - ny * w - 5]], 5, "#e8a020"); }
  // ear + eye
  const ear: P2 = graze ? [hc[0] - 36, hc[1] - 36] : [hc[0] - 34, hc[1] - 40];
  p.poly([[ear[0] - 14, ear[1] + 14], [ear[0] - 6, ear[1] - 34], [ear[0] + 16, ear[1] + 8]], WHITE, 8); p.poly([[ear[0] - 8, ear[1] + 8], [ear[0] - 4, ear[1] - 20], [ear[0] + 8, ear[1] + 6]], "#ffb6cc", 0);
  const ex = hc[0] + (graze ? -4 : 14), ey = hc[1] - (graze ? 6 : 4);
  if (graze || (o.blink ?? 0) >= 1) { p.arc(ex, ey + 4, 14, 10, 200, 340, 6); p.stroke([[ex - 14, ey - 2], [ex - 20, ey - 8]], 3.5); }
  else { p.ell(ex, ey, 16, 20, "#ffffff", 6); p.ell(ex + 2, ey + 2, 10, 14, "#3a2a5a", 0); p.dot(ex - 2, ey - 6, 5, "#ffffff"); }
  p.ell(ex - 18, ey + 24, 12, 8, "rgba(255,130,170,0.5)", 0);
  // little sparkles
  for (const [x, y, s] of [[90, 140, 1], [520, 110, 0.8], [560, 330, 0.7]] as number[][]) {
    p.poly([[x, y - 22 * s], [x + 6 * s, y - 6 * s], [x + 22 * s, y], [x + 6 * s, y + 6 * s], [x, y + 22 * s], [x - 6 * s, y + 6 * s], [x - 22 * s, y], [x - 6 * s, y - 6 * s]], "#fff6a8", 0);
  }
};

// ---------------------------------------------------------------- small cards
/** a cricket (square card 300 x 300): chirping, rubbing its wings; ph 0..1 */
export const cricketDraw = (p: Pen, o: { ph: number }) => {
  const k = Math.sin(o.ph * Math.PI * 2);
  p.stroke([[170, 140], [220, 60], [250, 40]], 5, INK); p.stroke([[184, 150], [250, 100], [284, 96]], 5, INK);
  for (const x of [120, 150]) p.stroke([[x, 205], [x - 30, 250 + 6 * k], [x - 50, 270]], 9, INK);
  p.stroke([[190, 205], [220, 250], [240, 270]], 9, INK);
  p.poly(ellPts(130, 175, 78, 42, 0, 360, -10, 20), "#6ab04a", 9);
  p.poly(ellPts(204, 150, 36, 32, 0, 360, 0, 20), "#7cc25a", 9);
  p.poly([[80, 160], [150, 120 - 12 * k], [190, 170 + 6 * k], [100, 190]], "#4a8a38", 7);
  p.dot(216, 142, 7, "#ffffff"); p.dot(218, 143, 3.6);
  p.arc(214, 164, 12, 8, 20, 160, 3.5);
};
/** a heart (square card 200 x 200) */
export const heartDraw = (p: Pen) => {
  const pts: P2[] = [];
  for (let i = 0; i <= 40; i++) { const t = (i / 40) * Math.PI * 2, x = 16 * Math.sin(t) ** 3, y = 13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t); pts.push([100 + x * 5.2, 96 - y * 5.2]); }
  p.poly(pts, "#ff5a86", 9);
  p.ell(72, 66, 14, 8, "rgba(255,255,255,0.6)", 0, 0, 360, -30);
};
/** the sun-face pictogram (square card 400 x 400): a cheerful sun with a face and rays */
export const sunFaceDraw = (p: Pen) => {
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), w = 0.16;
    p.poly([[200 + c * 118 - s * 20, 200 + s * 118 + c * 20], [200 + c * 186, 200 + s * 186], [200 + c * 118 + s * 20, 200 + s * 118 - c * 20]], i % 2 ? "#ffb02e" : "#ff8a1e", 8); void w;
  }
  p.ell(200, 200, 112, 112, "#ffd23a", 11);
  p.ell(200, 214, 100, 90, "#ffe27a", 0, 0, 360);
  p.ell(162, 184, 11, 15, INK, 0); p.ell(238, 184, 11, 15, INK, 0);
  p.dot(158, 178, 4, "#fff"); p.dot(234, 178, 4, "#fff");
  p.arc(200, 214, 52, 36, 20, 160, 9);
  for (const s of [-1, 1]) p.ell(200 + s * 74, 220, 18, 11, "rgba(255,110,90,0.55)", 0);
};
/** a newspaper sheet (square card 400 x 400): a masthead plate with the sun face, squiggle columns, a picture box with the Moon */
export const newspaperDraw = (p: Pen, o: { fold?: number } = {}) => {
  const f = o.fold ?? 0;
  p.poly([[60, 40 + f * 6], [340, 34], [348, 366], [54, 372 - f * 6]], "#f7f1de", 9);
  p.poly(rr(78, 56, 322, 112), "#efe4c4", 5);
  p.ell(200, 84, 22, 22, "#ffbe2e", 5); for (let i = 0; i < 8; i++) { const a = (i / 8) * 6.283; p.stroke([[200 + Math.cos(a) * 28, 84 + Math.sin(a) * 28], [200 + Math.cos(a) * 38, 84 + Math.sin(a) * 38]], 4, "#ff8a1e"); }
  for (const s of [-1, 1]) for (let k = 0; k < 2; k++) p.stroke([[200 + s * 56, 74 + k * 18], [200 + s * 104, 74 + k * 18], [200 + s * 116, 80 + k * 18]], 5, "#6a6252");
  // picture box
  p.poly(rr(82, 126, 190, 226), "#2a3a78", 5); p.ell(150, 168, 30, 30, "#ffd84a", 4); p.dot(140, 160, 6, "#e6b630"); p.dot(160, 176, 5, "#e6b630");
  for (const [x, y] of [[96, 140], [104, 206], [176, 146], [100, 176]]) p.dot(x, y, 2.4, "#ffffff");
  // squiggle columns
  for (let k = 0; k < 6; k++) { const y = 140 + k * 17; p.stroke([[204, y], [224, y + 5], [244, y - 3], [264, y + 5], [284, y - 2], [310, y + 4]], 4, "#8a8272"); }
  for (let k = 0; k < 6; k++) { const y = 246 + k * 19; for (const x0 of [82, 206]) p.stroke([[x0, y], [x0 + 22, y + 5], [x0 + 44, y - 3], [x0 + 66, y + 5], [x0 + 88, y - 2], [x0 + 112, y + 4]], 4, "#8a8272"); }
};
/** the masthead plate (wide card 600 x 300): a big sun face between squiggle bars, framed in ink */
export const mastheadDraw = (p: Pen) => {
  p.poly(rr(30, 40, 570, 260), "#f4ecd2", 12);
  p.poly(rr(48, 58, 552, 242), null, 5);
  p.g.save(); p.g.translate(210, 40); p.g.scale(0.5, 0.5); sunFaceDraw(p); p.g.restore();
  for (let k = 0; k < 3; k++) { p.stroke([[330, 100 + k * 36], [370, 110 + k * 36], [410, 98 + k * 36], [450, 110 + k * 36], [500, 100 + k * 36]], 9, "#4a4458"); p.stroke([[80, 100 + k * 36], [110, 108 + k * 36], [140, 98 + k * 36], [170, 108 + k * 36]], 9, "#4a4458"); }
};
/** a sack of coins tied at the neck, a coin pictogram (a ring and a star) on it (square card 400 x 400) */
export const bagDraw = (p: Pen) => {
  p.poly(ellPts(200, 250, 118, 112, 0, 360, 0, 28), "#d9b46a", 11);
  p.poly([[150, 150], [250, 150], [236, 186], [164, 186]], "#c89c52", 9);
  p.poly([[150, 150], [120, 96], [160, 120], [200, 80], [240, 120], [280, 96], [250, 150]], "#d9b46a", 9);
  p.band([[150, 168], [250, 168]], "#b8432c", 16, 4);
  p.ell(200, 252, 56, 56, "#ffd23a", 9); p.ell(200, 252, 40, 40, null, 4);
  p.poly(Array.from({ length: 10 }, (_, i) => { const a = (i * Math.PI) / 5 - Math.PI / 2, r = i % 2 ? 11 : 24; return [200 + Math.cos(a) * r, 252 + Math.sin(a) * r] as P2; }), "#e8a020", 4);
  for (const [x, y] of [[300, 120], [90, 110], [330, 200]]) p.poly([[x, y - 16], [x + 5, y - 5], [x + 16, y], [x + 5, y + 5], [x, y + 16], [x - 5, y + 5], [x - 16, y], [x - 5, y - 5]], "#fff6a8", 0);
};
/** the invention mark: a lightbulb with two little bat wings, inked in red like a rubber-stamp imprint (square card 400 x 400) */
export const inventionMark = (p: Pen) => {
  const red = "#d22a3a";
  p.ell(200, 200, 168, 168, null, 0); p.arc(200, 200, 172, 172, 0, 360, 14, red); p.arc(200, 200, 140, 140, 0, 360, 6, red);
  for (const s of [-1, 1]) p.poly([[200 + s * 50, 180], [200 + s * 100, 120], [200 + s * 160, 110], [200 + s * 140, 150], [200 + s * 170, 170], [200 + s * 128, 186], [200 + s * 146, 224], [200 + s * 100, 206], [200 + s * 52, 236]], red, 0);
  p.ell(200, 170, 56, 62, "#fbe9ea", 11);
  p.poly([[176, 220], [224, 220], [218, 262], [182, 262]], "#d9a8a8", 8);
  p.stroke([[184, 232], [216, 232]], 5, red); p.stroke([[186, 246], [214, 246]], 5, red);
  p.stroke([[184, 160], [200, 196], [216, 160]], 6, red);
};
/** a thought bubble holding a unicorn and a man-bat (square card 600 x 600); k = pop-in growth 0..1 */
export const thoughtDraw = (p: Pen, o: { k: number; ph?: number }) => {
  const g = p.g, k = Math.max(0.02, o.k);
  g.save(); g.translate(300, 560); g.scale(k, k); g.translate(-300, -560);
  for (const [x, y, r] of [[310, 520, 14], [270, 480, 22], [232, 430, 30]] as number[][]) p.ell(x, y, r, r, "#fbf8ee", 8);
  const lobes: [number, number, number][] = [[300, 230, 190], [140, 250, 110], [460, 250, 110], [210, 130, 100], [400, 130, 100], [300, 340, 120]];
  for (const [x, y, r] of lobes) p.ell(x, y, r + 8, r + 8, INK, 0);
  for (const [x, y, r] of lobes) p.ell(x, y, r, r, "#fbf8ee", 0);
  g.save(); g.translate(90, 160); g.scale(0.34, 0.34); unicornDraw(p, { pose: "stand", phase: 0.2 }); g.restore();
  g.save(); g.translate(290, 130); g.scale(0.34, 0.34); mbDraw(p, { armR: "wave", wing: 0.6, flap: 0.4, wave: 0.5, mouth: "grin" }); g.restore();
  g.restore();
};
/** the phone (square card 600 x 600, phone upright centred): a feed of pictogram posts scrolling by `sc`; wild = the man-bat on a unicorn post */
export const phoneDraw = (p: Pen, o: { sc: number; wild?: boolean }) => {
  const g = p.g;
  p.poly([[170, 30], [430, 30], [446, 46], [446, 554], [430, 570], [170, 570], [154, 554], [154, 46]], "#2a2a34", 12);
  p.poly([[176, 62], [424, 62], [424, 538], [176, 538]], "#f4f6fb", 4);
  g.save(); g.beginPath(); g.rect(176, 62, 248, 476); g.clip();
  const post = (i: number, y: number) => {
    const kind = ((i % 5) + 5) % 5, bg = ["#bfe6ff", "#ffe0c0", "#d8f0c8", "#f0d0f0", "#ffeaa0"][kind];
    p.ell(204, y + 24, 16, 16, ["#e8764a", "#4a9ae8", "#58b868", "#d85a9a", "#9a68d8"][kind], 0);
    p.stroke([[232, y + 20], [300, y + 20]], 7, "#8a90a0"); p.stroke([[232, y + 38], [270, y + 38]], 6, "#b8bdc8");
    p.poly(rr(188, y + 54, 412, y + 170), bg, 4);
    if (kind === 0) { p.poly(ellPts(300, y + 118, 34, 30), "#ffc84a", 4); p.dot(288, y + 110, 4); p.dot(312, y + 110, 4); p.arc(300, y + 124, 12, 7, 20, 160, 3); }
    else if (kind === 1) { p.poly([[220, y + 160], [270, y + 90], [310, y + 160]], "#8a9ab8", 4); p.poly([[290, y + 160], [340, y + 100], [390, y + 160]], "#6a82a8", 4); p.ell(370, y + 84, 14, 14, "#ffd84a", 3); }
    else if (kind === 2) { p.poly(Array.from({ length: 10 }, (_, j) => { const a = (j * Math.PI) / 5 - Math.PI / 2, r = j % 2 ? 16 : 42; return [300 + Math.cos(a) * r, y + 116 + Math.sin(a) * r] as P2; }), "#ffd84a", 4); }
    else if (kind === 3) { g.save(); g.translate(262, y + 70); g.scale(0.12, 0.12); heartDraw(p); g.restore(); }
    else { p.ell(300, y + 118, 48, 30, "#8a5a34", 4); p.poly([[276, y + 100], [300, y + 70], [324, y + 100]], "#58b868", 4); }
    p.stroke([[190, y + 184], [260, y + 184]], 6, "#c8ccd6");
  };
  const H = 200, off = (o.sc * H) % H;
  for (let i = -1; i < 4; i++) post(i + Math.floor(o.sc), 62 + i * H - off);
  if (o.wild) {
    // the wild post slides in over the feed: a man-bat riding a unicorn across a starry sky
    p.poly(rr(176, 150, 424, 462), "#f4f6fb", 4);
    p.ell(204, 176, 16, 16, "#e8764a", 0); p.stroke([[232, 172], [300, 172]], 7, "#8a90a0"); p.stroke([[232, 190], [270, 190]], 6, "#b8bdc8");
    p.poly(rr(188, 210, 412, 410), "#2a3a78", 4);
    for (const [x, y] of [[210, 230], [380, 240], [330, 222], [226, 380], [392, 392], [250, 252]]) p.dot(x, y, 2.6, "#ffffff");
    p.ell(372, 262, 22, 22, "#ffd84a", 3);
    g.save(); g.translate(188, 262); g.scale(0.27, 0.27); unicornDraw(p, { pose: "prance", phase: 0.15 }); g.restore();
    g.save(); g.translate(262, 216); g.scale(0.17, 0.17); mbDraw(p, { armR: "cheer", wing: 0.7, flap: 0.3, wave: 0.2, mouth: "grin" }); g.restore();
    p.stroke([[190, 428], [270, 428]], 6, "#c8ccd6");
  }
  g.restore();
  p.dot(300, 552, 6, "#c8ccd6");
};
/** a big eye at the eyepiece (square card 600 x 600): lashes, a brow, a round brass rim; look = pupil shift; open 0..1 */
export const eyeDraw = (p: Pen, o: { open: number; look?: number }) => {
  p.ell(300, 300, 270, 270, "#c89a3a", 14);
  p.ell(300, 300, 232, 232, "#6a4a1c", 8);
  p.ell(300, 300, 214, 214, "#2a1a24", 0);
  const oh = 118 * Math.max(0.08, o.open);
  p.poly(ellPts(300, 300, 168, oh, 0, 360, 0, 30), "#fffaf2", 11);
  p.ell(300 + (o.look ?? 0) * 40, 300, 72 * Math.min(1, 0.4 + o.open), oh * 0.86, "#4a7ad0", 0);
  p.ell(300 + (o.look ?? 0) * 40, 300, 36, oh * 0.5, "#1a1a28", 0);
  p.dot(280 + (o.look ?? 0) * 40, 262, 14, "#ffffff");
  p.stroke([[130, 240 - 30 * o.open], [200, 200 - 40 * o.open], [300, 190 - 50 * o.open], [400, 200 - 40 * o.open], [470, 240 - 30 * o.open]], 16, INK);
};
/** ink splatter (square card 300 x 300) */
export const inkSplat = (p: Pen, o: { k: number }) => {
  const k = Math.max(0.1, o.k);
  p.poly(ellPts(150, 150, 54 * k, 46 * k, 0, 360, 0, 14), "#1a1a3a", 0);
  for (let i = 0; i < 9; i++) { const a = i * 0.7 + 0.3, d = (62 + 24 * (i % 3)) * k; p.dot(150 + Math.cos(a) * d, 150 + Math.sin(a) * d, (9 - i % 4 * 2) * k, "#1a1a3a"); }
};
/** a question mark in a speech bubble (400 x 400) */
export const questionDraw = (p: Pen, o: { k: number }) => {
  const g = p.g, k = Math.max(0.01, o.k); g.save(); g.translate(200, 360); g.scale(k, k); g.translate(-200, -360);
  p.poly(ellPts(200, 180, 168, 140, 0, 360, 0, 40).concat([[120, 300], [96, 372], [170, 316]] as P2[]), "#fbf8ee", 11);
  const qm: P2[] = [];
  for (let i = 0; i <= 18; i++) { const a = rad(-170 + i * 14), r = 56; qm.push([200 + Math.cos(a) * r, 128 + Math.sin(a) * r * 0.96]); }
  p.stroke(qm.slice(0, 19).concat([[200, 190]]), 26, INK); p.stroke([[200, 190], [200, 222]], 26, INK);
  p.dot(200, 262, 15, INK);
  g.restore();
};
/** a calendar leaf: a page with a header band and rows of little squares (marks only) */
export const leafDraw = (p: Pen, o: { s: number }) => {
  p.poly(rr(40, 20, 260, 280), "#fbf8ee", 9);
  p.poly(rr(40, 20, 260, 84), o.s % 2 ? "#c8232c" : "#2f6aa8", 9);
  for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) { const x = 58 + c * 40, y = 100 + r * 44; p.poly(rr(x, y, x + 28, y + 30), (r * 5 + c + o.s) % 7 === 0 ? "#e8b030" : "#ffffff", 4); }
  p.dot(150, 34, 9, "#2a2430");
};
/** a calendar leaf flipping: k 0 = flat .. 1 = turned over (squashed about its top hinge, 300 x 300) */
export const leafFlip = (p: Pen, o: { k: number }) => {
  const g = p.g, c = Math.cos(o.k * Math.PI);
  g.save(); g.translate(0, 20); g.scale(1, Math.abs(c) < 0.06 ? 0.06 : c); g.translate(0, -20);
  leafDraw(p, { s: c > 0 ? 0 : 1 });
  g.restore();
};
/** a gold top hat tipped in greeting is drawn by toon.ts; this is a plain black top hat item (square card 300 x 300) */
export const hatItem = (p: Pen) => {
  p.poly(ellPts(150, 200, 120, 26), "#2e2a36", 9); p.poly([[84, 200], [96, 70], [204, 70], [216, 200]], "#2e2a36", 9); p.ell(150, 70, 54, 14, "#3a3644", 7);
  p.band([[88, 176], [212, 176]], "#a02a30", 22, 3);
};
/** a bell ding mark: three little arcs round a spark (square card 300 x 300) */
export const dingDraw = (p: Pen, o: { k: number }) => {
  const k = Math.max(0.2, o.k);
  p.poly(Array.from({ length: 12 }, (_, i) => { const a = (i * Math.PI) / 6, r = i % 2 ? 26 * k : 70 * k; return [150 + Math.cos(a) * r, 150 + Math.sin(a) * r] as P2; }), "#fff3a0", 7);
  for (let i = 0; i < 3; i++) p.arc(150, 150, (80 + 22 * i) * k, (80 + 22 * i) * k, -30 + i * 12, 30 - i * 12, 7, "#ffd23a");
};
void mix;
