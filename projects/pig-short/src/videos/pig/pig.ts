// The star of "The Pig War" (owner: characters): a plump pink farm pig, our own design, drawn with the toon.ts Pen (plum ink, two-tone
// painted shading). Side view (600 x 600 design, paws at y ~ 545, facing screen right), a front CU face (600 x 600), plus the small
// effect cards of the story: the potato, a ribbon, the question mark, calendar leaves, the war cloud, a tumbleweed, a songbird,
// the Kaiser's red seal puff, a thumbs-up trotter. No words, no digits: pictograms only.
import { Pen, INK, mul, mix, fxDustCloud } from "./toon";

type P2 = [number, number];
const rad = (d: number) => (d * Math.PI) / 180;
const ellPts = (cx: number, cy: number, rx: number, ry: number, a0 = 0, a1 = 360, rot = 0, n = 40): P2[] => {
  const r = rad(rot), pts: P2[] = [];
  for (let i = 0; i <= n; i++) { const a = rad(a0 + ((a1 - a0) * i) / n), x = rx * Math.cos(a), y = ry * Math.sin(a); pts.push([cx + x * Math.cos(r) - y * Math.sin(r), cy + x * Math.sin(r) + y * Math.cos(r)]); }
  return pts;
};
export const PINK = "#f7a5b8", PINK_D = "#d9708c", PINK_L = "#ffc9d6", SNOUT = "#ffb7c6", HOOF = "#8a4a62";

export type PigPose = "stand" | "chew" | "root" | "trot" | "oink" | "startled" | "tumble" | "angel" | "wink" | "sit";
export type PigOpts = {
  pose: PigPose; phase?: number; light?: number; potato?: boolean; medal?: boolean; ribbon?: boolean; look?: number; blink?: number; thumb?: boolean;
};
/** a little pink potato-eating pig, side view facing screen right on a 600 x 600 canvas, paws at y ~ 545 */
export const pigDraw = (p: Pen, o: PigOpts) => {
  const g = p.g, ph = (o.phase ?? 0) * Math.PI * 2, light = o.light ?? rad(-120);
  const pose = o.pose, angel = pose === "angel", trot = pose === "trot", root = pose === "root", tumble = pose === "tumble", startled = pose === "startled", wink = pose === "wink";
  const chewing = pose === "chew" || pose === "trot" || pose === "wink" || pose === "stand" || pose === "sit";
  const body = PINK, dark = PINK_D;
  const bob = trot ? -9 * Math.abs(Math.sin(ph)) : startled ? -40 : angel ? -8 * Math.sin(ph) : 0;
  g.save();
  if (root) { g.translate(150, 520); g.rotate(rad(9)); g.translate(-150, -520); }
  if (tumble) { g.translate(300, 330); g.rotate(rad(-24)); g.translate(-300, -330); }
  if (angel) g.globalAlpha = 0.93;
  g.translate(0, bob);
  const hy0 = root ? 20 : 0;
  // ---- wings (angel): behind the body ----
  if (angel) {
    for (const [dx, dy, s] of [[0, 0, 1], [26, 22, 0.8]] as number[][]) {
      const pts: P2[] = [[240 + dx, 250 + dy], [150 + dx * 0.4, 130 + dy * 0.5], [60, 120 + dy * 0.6 + 10 * s], [96, 168 + dy * 0.5], [66, 196 + dy * 0.5], [120, 226 + dy * 0.4], [150 + dx, 262 + dy]];
      p.poly(pts, "#ffffff", 9);
      for (const [x0, y0, x1, y1] of [[210, 248, 120, 150], [190, 252, 96, 196]]) p.stroke([[x0 + dx, y0 + dy], [x1 + dx * 0.3, y1 + dy * 0.4]], 3.5, "#d8d2ea");
    }
  }
  // ---- tail: a curly spiral ----
  const tail: P2[] = [];
  for (let i = 0; i <= 26; i++) { const t = i / 26, a = t * Math.PI * 3.6 + 0.4, r = 7 + 36 * (1 - t); tail.push([92 - 10 + Math.cos(a) * r * 0.9, 300 - 22 + Math.sin(a) * r]); }
  p.stroke(tail, 15, INK); p.stroke(tail, 8.5, dark);
  // ---- legs (behind pair first) ----
  const leg = (hx: number, sw: number, c: string, back = false) => {
    const top = 400, fy = 545 + (tumble ? -60 : 0), x1 = hx + sw * 22 + (tumble ? (back ? -50 : 60) * 1 : 0), y1 = tumble ? top - 10 - (back ? 40 : 0) : fy;
    if (tumble) { // legs kicked up in the air
      const pts: P2[] = [[hx - 18, top], [hx + 18, top], [x1 + 14, y1 - 10], [x1 - 14, y1 - 10]];
      p.poly(pts, c, 9); p.ell(x1, y1 - 14, 17, 13, HOOF, 7);
      return;
    }
    const pts: P2[] = [[hx - 20, top], [hx + 20, top], [x1 + 17, fy - 14], [x1 - 17, fy - 14]];
    p.poly(pts, c, 9); p.ell(x1, fy - 8, 21, 14, HOOF, 7);
  };
  const s1 = trot ? Math.sin(ph) : 0, s2 = trot ? -Math.sin(ph) : 0;
  const lift = (v: number) => (trot && v > 0 ? 0 : 0);
  void lift;
  leg(150, s2, dark, true); leg(345, s1, dark);
  // ---- body: a big round barrel, lighter belly, a darker back crescent from the painted shading ----
  const bodyPts = ellPts(240, 335, 178, 128, 0, 360, -3, 56);
  p.shadedFill(bodyPts, body, dark, light, 170, 0.4, 1.0, 1.28);
  p.clip(bodyPts, () => { p.ell(250, 440, 150, 60, PINK_L, 0); });
  p.poly(bodyPts, null, 11);
  leg(190, s1, body, true); leg(385, s2, body);
  // ---- head: a round head with a short snout, floppy ear, little eye, blush ----
  const chew = chewing && o.potato !== false ? Math.sin(ph * 2) : 0;
  const hx = 430, hy = 318 + hy0 + (root ? 90 : 0) + (startled ? -14 : 0);
  if (root) { // the snout buries into the soil: the head swings down
    // (the head is drawn lower; the soil spray is an effect card)
  }
  const head = ellPts(hx, hy, 98, 90, 0, 360, 0, 48);
  p.shadedFill(head, body, dark, light, 100, 0.35, 1.0, 1.3);
  p.poly(head, null, 11);
  p.ell(hx + 30, hy + 28, 20, 14, "#ff8fa8", 0);                       // blush
  // snout
  const sny = hy + 26 + (pose === "oink" ? -4 : 0) + 3 * chew;
  p.ell(hx + 84, sny, 58, 46, SNOUT, 10);
  p.ell(hx + 100, sny - 6, 9, 14, "#7a2e48", 0); p.ell(hx + 70, sny - 6, 9, 14, "#7a2e48", 0);
  // mouth: a tiny smile line (open when oinking / startled)
  if (pose === "oink" || startled) { p.poly(ellPts(hx + 82, sny + 30, 28, 18, 0, 180), "#7a1e3a", 7); p.ell(hx + 84, sny + 40, 14, 8, "#ee6a88", 0); }
  else p.arc(hx + 74, sny + 24, 24, 11, 20, 160, 5);
  // potato in the mouth
  if (o.potato !== false && pose !== "tumble" && !startled) {
    const px = hx + 112, py = sny + 24 + 2 * chew;
    p.ell(px, py, 30, 22, "#d2a45e", 8, 0, 360, -20);
    p.dot(px - 8, py - 4, 3, "#8a6430"); p.dot(px + 8, py + 4, 3, "#8a6430"); p.dot(px + 2, py - 9, 2.6, "#8a6430");
  }
  // eye
  const ex = hx + 36, ey = hy - 20;
  const blink = o.blink ?? 0;
  if (angel || blink >= 1) { p.arc(ex, ey + 4, 14, 10, 200, 340, 6); }
  else if (wink) { p.stroke([[ex - 14, ey + 4], [ex + 2, ey - 6], [ex + 16, ey + 4]], 6); }
  else if (tumble) { for (let i = 1; i < 18; i++) { const a = i * 0.8; p.dot(ex + Math.cos(a) * i * 0.9, ey + Math.sin(a) * i * 0.9, 2.6); } }
  else if (startled) { p.ell(ex, ey, 20, 22, "#ffffff", 5); p.dot(ex + 3, ey + 2, 6); }
  else { p.ell(ex, ey, 11, 15 - 8 * blink, INK, 0); p.ell(ex + 3, ey - 5, 3.4, 3.4, "#ffffff", 0); p.stroke([[ex - 14, ey - 22], [ex + 16, ey - 26]], 6); }
  // ear: a floppy folded triangle over the eye
  const earUp = startled ? 34 : 0;
  p.poly([[hx - 22, hy - 78], [hx + 36, hy - 94 - earUp], [hx + 66, hy - 36 - earUp * 0.5], [hx + 12, hy - 36]], dark, 9);
  p.poly([[hx - 4, hy - 70], [hx + 30, hy - 82 - earUp], [hx + 46, hy - 46 - earUp * 0.5], [hx + 10, hy - 48]], mul(PINK_L, [1, 0.94, 0.96]), 0);
  // ---- extras ----
  if (angel) { // the halo + a trotter thumbs-up + a tiny medal
    p.ell(hx - 4, hy - 130, 56, 15, null, 0);
    p.ell(hx - 4, hy - 128, 58, 17, "rgba(0,0,0,0)", 12);
    p.ell(hx - 4, hy - 128, 56, 15, "#ffe36a", 0);
    p.arc(hx - 4, hy - 128, 56, 15, 0, 360, 9, "#f2b620");
  }
  if (o.medal || angel) {
    p.poly([[372, 392], [404, 392], [418, 452], [394, 458]], "#2f5ab8", 6); p.poly([[430, 392], [404, 392], [390, 452], [414, 458]], "#c0352e", 6);
    p.ell(404, 476, 28, 28, "#f2c23a", 8); p.ell(404, 476, 17, 17, "#ffe27a", 5);
  }
  if (angel && o.thumb) { // a raised front trotter with a thumb
    p.line([[372, 420], [440, 424], [470, 392]], body, 28, true);
    p.ell(474, 384, 17, 17, HOOF, 7); p.poly([[470, 368], [492, 340], [504, 350], [486, 380]], HOOF, 6);
  }
  if (o.ribbon) { // a little bow on the neck
    p.poly([[372, 296], [330, 268], [336, 330]], "#ff4a68", 6); p.poly([[372, 296], [414, 262], [418, 326]], "#ff4a68", 6); p.ell(372, 296, 12, 12, "#d8203e", 5);
  }
  g.restore();
};

/** the front CU face on a 600 x 600 canvas: big round head, floppy ears, deadpan half-lidded eyes, a wide snout, a potato in a bulging cheek.
 *  look: 0 = eyes aside, 1 = straight to camera; chew = phase 0..1 */
export const pigFace = (p: Pen, o: { chew: number; look: number; light?: number; blink?: number; pose?: "chew" | "wink" | "angel" }) => {
  const g = p.g, ph = o.chew * Math.PI * 2, light = o.light ?? rad(-120);
  const cx = 300, cy = 312, sn = Math.sin(ph * 2), cm = 0.5 + 0.5 * Math.sin(ph * 2 + 1);
  // ears: big floppy triangles drooping from the top of the head
  for (const sd of [-1, 1]) {
    const pts: P2[] = [[cx + sd * 70, cy - 150], [cx + sd * 218, cy - 176], [cx + sd * 246, cy - 60 + 10 * sd * 0], [cx + sd * 160, cy - 100]];
    p.poly(pts, PINK_D, 11);
    p.poly([[cx + sd * 96, cy - 144], [cx + sd * 200, cy - 160], [cx + sd * 216, cy - 94], [cx + sd * 150, cy - 112]], PINK_L, 0);
  }
  // head
  const head = ellPts(cx, cy, 218, 192, 0, 360, 0, 64);
  p.shadedFill(head, PINK, PINK_D, light, 210, 0.38, 1.0, 1.28);
  p.poly(head, null, 13);
  // cheeks (the chewing cheek bulges)
  p.ell(cx - 150, cy + 50, 42, 30, "#ff8fa8", 0); p.ell(cx + 150 + 6 * cm, cy + 50, 42 + 10 * cm, 30 + 8 * cm, "#ff8fa8", 0);
  // eyes: small black beads under heavy deadpan lids
  const lid = o.pose === "angel" || (o.blink ?? 0) >= 1 ? 1 : 0.55 + 0.1 * (1 - o.look);
  for (const sd of [-1, 1]) {
    const ex = cx + sd * 92, ey = cy - 40, lx = (1 - o.look) * sd * -7 + (1 - o.look) * 10;
    if (o.pose === "wink" && sd > 0) { p.stroke([[ex - 22, ey + 6], [ex, ey - 8], [ex + 22, ey + 6]], 8); continue; }
    if (lid >= 1) { p.arc(ex, ey + 4, 20, 12, 200, 340, 8); continue; }
    p.ell(ex, ey, 21, 24, "#ffffff", 0);
    p.ell(ex + lx, ey + 2, 12, 14, INK, 0); p.ell(ex + lx + 3, ey - 3, 4, 4, "#ffffff", 0);
    // the lid: a skin-coloured cap over the top of the eye + a heavy ink line
    p.poly([[ex - 26, ey - 30], [ex + 26, ey - 30], [ex + 26, ey - 24 + lid * 24], [ex - 26, ey - 24 + lid * 24]], PINK, 0);
    p.stroke([[ex - 26, ey - 24 + lid * 24], [ex + 26, ey - 24 + lid * 24]], 8, INK);
    p.stroke([[ex - 30, ey - 54], [ex + 30, ey - 54 - 4 * sd]], 8);
  }
  // snout: a big lighter disc with two nostril ovals; it works up and down while chewing
  const sy = cy + 78 + 6 * sn, sx = cx + 5 * Math.sin(ph);
  const snoutPts = ellPts(sx, sy, 132, 92, 0, 360, 0, 48);
  p.shadedFill(snoutPts, SNOUT, mul(SNOUT, [0.9, 0.7, 0.78]), light, 130, 0.35, 1.0, 1.3);
  p.poly(snoutPts, null, 12);
  for (const sd of [-1, 1]) p.ell(sx + sd * 44, sy - 8, 20, 30, "#7a2e48", 5);
  // mouth + the potato poking out of the cheek corner
  p.arc(sx, sy + 56, 70, 30, 20, 160, 8);
  const px = sx + 118 - 6 * cm, py = sy + 64 + 3 * sn;
  p.ell(px, py, 62, 44, "#d2a45e", 10, 0, 360, -24);
  p.poly([[px - 6, py - 30], [px + 22, py - 26], [px + 8, py - 6]], "#f3e3b8", 0);            // the bitten white flesh
  for (const [dx, dy] of [[-28, -4], [14, 18], [-6, 22], [30, -18]]) p.dot(px + dx, py + dy, 4.2, "#8a6430");
};

/** a potato (square card, 300 x 300 design) */
export const fxSpud = (p: Pen, seed = 0) => {
  const tones = ["#d2a45e", "#c8964e", "#dcb06a"], c = tones[seed % 3];
  p.ell(150, 150, 82, 62, c, 11, 0, 360, -20 + 14 * seed);
  for (const [dx, dy] of [[-30, -8], [22, 20], [-6, 30], [38, -18], [-20, -34]]) p.dot(150 + dx, 150 + dy, 5.2, "#8a6430");
  p.ell(124, 120, 18, 10, "rgba(255,255,255,0.5)", 0, 0, 360, -20);
};
/** a bow of ribbon (the pig's, held up by Griffin) 300 x 300 */
export const ribbonDraw = (p: Pen) => {
  p.poly([[150, 150], [60, 90], [50, 200]], "#ff4a68", 9); p.poly([[150, 150], [240, 84], [252, 204]], "#ff4a68", 9);
  p.poly([[132, 168], [100, 270], [136, 250], [150, 280]], "#e8304e", 8); p.poly([[168, 168], [200, 266], [166, 246], [150, 276]], "#e8304e", 8);
  p.ell(150, 150, 24, 24, "#d8203e", 8);
};
/** a big question mark in a speech bubble (pictogram) 400 x 400 */
export const questionDraw = (p: Pen, o: { k: number }) => {
  const g = p.g, k = Math.max(0.01, o.k); g.save(); g.translate(200, 360); g.scale(k, k); g.translate(-200, -360);
  p.poly(ellPts(200, 180, 168, 140, 0, 360, 0, 40).concat([[120, 300], [96, 372], [170, 316]] as P2[]), "#fbf8ee", 11);
  const qm: P2[] = [];
  for (let i = 0; i <= 18; i++) { const a = rad(-170 + i * 14), r = 56; qm.push([200 + Math.cos(a) * r, 128 + Math.sin(a) * r * 0.96]); }
  qm.push([200, 220], [200, 242]);
  p.stroke(qm.slice(0, 19).concat([[200, 190]]), 26, INK); p.stroke([[200, 190], [200, 222]], 26, INK);
  p.dot(200, 262, 15, INK);
  g.restore();
};
/** a calendar leaf: a page with a header band and rows of little squares (marks only), t = tilt flutter */
export const leafDraw = (p: Pen, o: { s: number }) => {
  const rr = (x0: number, y0: number, x1: number, y1: number): P2[] => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
  p.poly(rr(40, 20, 260, 280), "#fbf8ee", 9);
  p.poly(rr(40, 20, 260, 84), o.s % 2 ? "#c8232c" : "#2f6aa8", 9);
  for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) { const x = 58 + c * 40, y = 100 + r * 44; p.poly(rr(x, y, x + 28, y + 30), (r * 5 + c + o.s) % 7 === 0 ? "#e8b030" : "#ffffff", 4); }
  p.dot(150, 34, 9, "#2a2430");
};
/** the wall calendar board with a stack of leaves (500 x 640) */
export const calendarDraw = (p: Pen, o: { n: number }) => {
  const rr = (x0: number, y0: number, x1: number, y1: number): P2[] => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
  p.poly(rr(60, 40, 440, 600), "#8a5a34", 12);
  for (let k = 0; k < Math.max(1, o.n); k++) p.poly(rr(84 + k * 2, 70 + k * 3, 416 + k * 2, 570 + k * 3), k % 2 ? "#f1ecdf" : "#fbf8ee", 6);
  p.poly(rr(84, 70, 416, 160), "#c8232c", 7);
  for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { const x = 100 + c * 52, y = 188 + r * 72; p.poly(rr(x, y, x + 40, y + 52), (r + c) % 5 === 0 ? "#e8b030" : "#ffffff", 4); }
  p.ell(250, 44, 22, 22, "#2a2430", 6);
};
/** the island map on a sheet of parchment, two edges for the tug (600 x 420) */
export const mapSheetDraw = (p: Pen, o: { wob: number }) => {
  const g = p.g, w = o.wob;
  const sheet: P2[] = [[30, 40 + 8 * w], [300, 20 - 6 * w], [570, 44 + 8 * w], [584, 210], [566, 380 - 8 * w], [300, 398 + 6 * w], [34, 376 - 8 * w], [18, 210]];
  p.poly(sheet, "#f2e2b8", 11);
  g.save(); g.beginPath(); sheet.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.clip();
  p.poly(ellPts(300, 210, 250, 160, 0, 360, 0, 6), "#9fd0ee", 0);
  p.poly([[120, 220], [150, 140], [240, 100], [330, 90], [420, 120], [470, 190], [430, 270], [340, 320], [250, 300], [170, 280]], "#86c45e", 9);
  for (const [x, y] of [[200, 190], [260, 150], [330, 190], [390, 160], [300, 250], [240, 240]]) { p.poly([[x - 20, y + 16], [x + 20, y + 16], [x, y - 28]], "#245c36", 5); }
  p.poly([[380, 150], [420, 90], [460, 150]], "#7d8fb4", 6); p.poly([[400, 120], [420, 90], [440, 120]], "#ffffff", 0);
  g.restore();
  p.stroke([[40, 60], [560, 60], [560, 360], [40, 360], [40, 60]], 4, "#8a5a34");
};
/** a rolling tumbleweed (300 x 300): a ball of tangled twigs, rot = spin */
export const tumbleDraw = (p: Pen, o: { rot: number }) => {
  const g = p.g; g.save(); g.translate(150, 150); g.rotate(o.rot); g.translate(-150, -150);
  p.stroke(ellPts(150, 150, 92, 92, 0, 360, 0, 28), 8, "#6a4a2c");
  for (let k = 0; k < 14; k++) { const a = k * 0.9, r = 20 + (k % 4) * 18; p.stroke([[150 + Math.cos(a) * r, 150 + Math.sin(a) * r], [150 + Math.cos(a + 2.1) * (r + 40), 150 + Math.sin(a + 2.1) * (r + 40)], [150 + Math.cos(a + 4) * 80, 150 + Math.sin(a + 4) * 80]], 5, k % 2 ? "#8a6a3c" : "#5a3e22"); }
  g.restore();
};
/** a small songbird on a perch (square card): a bright blue-and-yellow chirper */
export const birdDraw = (p: Pen, o: { beak: number }) => {
  p.poly(ellPts(150, 170, 70, 54, 0, 360, -10, 24), "#3a8ad8", 9);
  p.poly(ellPts(150, 190, 48, 30, 0, 360, -10, 20), "#ffd84a", 0);
  p.poly(ellPts(214, 128, 40, 38, 0, 360, 0, 24), "#3a8ad8", 9);
  p.poly([[246, 120], [286, 124 - 8 * o.beak], [248, 136]], "#f08a1a", 6);
  if (o.beak > 0.3) p.poly([[246, 136], [284, 136 + 12 * o.beak], [248, 146]], "#f08a1a", 6);
  p.dot(222, 120, 6);
  p.poly([[96, 170], [30, 140], [40, 190]], "#2a6ac0", 8);
  p.stroke([[140, 222], [140, 250]], 6); p.stroke([[160, 222], [160, 250]], 6);
};
/** the war cloud (600 x 600): a giant swirling grey-brown brawl cloud with crossed sabers and little lightning bolts; t = spin phase 0..1 */
export const warCloud = (p: Pen, o: { t: number }) => {
  const g = p.g, a0 = o.t * Math.PI * 2;
  const lobes: [number, number, number, string][] = [[300, 300, 190, "#8a8290"], [170, 230, 120, "#9a92a2"], [430, 220, 130, "#9a92a2"], [160, 400, 120, "#7a7284"], [440, 410, 130, "#7a7284"], [300, 130, 110, "#a8a0b0"], [300, 470, 110, "#6e667a"]];
  const lp = lobes.map(([x, y, r, c]) => ({ x: 300 + (x - 300) * Math.cos(a0 * 0.3) - (y - 300) * Math.sin(a0 * 0.3), y: 300 + (x - 300) * Math.sin(a0 * 0.3) + (y - 300) * Math.cos(a0 * 0.3), r, c }));
  for (const l of lp) p.ell(l.x, l.y, l.r + 7, l.r * 0.92 + 7, INK, 0);
  for (const l of lp) p.ell(l.x, l.y, l.r, l.r * 0.92, l.c, 0);
  for (let r = 70; r <= 210; r += 70) p.arc(300, 300, r, r * 0.8, a0 * 57.3 + r, a0 * 57.3 + r + 250, 12, "rgba(40,30,50,0.6)");
  // crossed sabers
  for (const sd of [-1, 1]) {
    const x0 = 300 - sd * 120, y0 = 410, x1 = 300 + sd * 120, y1 = 190;
    p.band([[x0, y0], [x1, y1]], "#dfe4ea", 16, 4, "round");
    const gx = x0 + (x1 - x0) * 0.1, gy = y0 + (y1 - y0) * 0.1;
    p.stroke([[gx - 22 * sd, gy + 10], [gx + 22 * sd, gy - 10]], 12, "#e8c040");
    p.dot(x0 - 10 * sd, y0 + 8, 11, "#e8c040");
  }
  // lightning bolts
  for (const [x, y, s] of [[96, 140, 1], [506, 150, -1], [120, 480, -1], [490, 470, 1]] as number[][]) {
    p.poly([[x, y - 44], [x + 20 * s, y - 6], [x + 4 * s, y - 6], [x + 22 * s, y + 44], [x - 16 * s, y + 4], [x - 2 * s, y + 4]], "#ffe03a", 7);
  }
  void g;
};
/** a trotter-sized thumb badge unused placeholder for the seal puff: a red round seal (300 x 300) */
export const sealPuff = (p: Pen, t: number) => fxDustCloud(p, t, 1, "#e9dcc4");
export const mixc = mix;

// ---------------- small item cards ----------------
/** a spade tossed in the air (300 x 300) */
export const shovelDraw = (p: Pen) => {
  p.band([[70, 250], [190, 70]], "#a8784a", 14, 4, "round");
  p.poly([[190, 56], [236, 84], [226, 136], [190, 150], [160, 120], [166, 80]], "#8a929a", 9);
  p.stroke([[60, 262], [86, 238]], 16, "#3a2a22");
};
/** a clay jug (300 x 300) */
export const jugDraw = (p: Pen) => {
  p.poly(ellPts(150, 180, 78, 86, 0, 360, 0, 28), "#c9783a", 10);
  p.poly([[124, 110], [176, 110], [170, 60], [130, 60]], "#c9783a", 10);
  p.ell(150, 58, 30, 12, "#8a4a22", 7);
  p.arc(232, 150, 36, 44, -80, 80, 12, "#c9783a"); p.stroke([[120, 190], [180, 190]], 6, "#8a4a22");
};
/** a round loaf (300 x 300) */
export const loafItem = (p: Pen) => {
  p.poly(ellPts(150, 170, 100, 66, 0, 360, 0, 28), "#d9a050", 10);
  for (const x of [100, 150, 200]) p.stroke([[x - 14, 150], [x + 14, 128]], 8, "#a8702a");
};
/** a playing card back (pictogram, no digits): blue with a gold diamond (200 x 300) */
export const cardDraw = (p: Pen) => {
  p.poly([[40, 30], [200, 30], [200, 270], [40, 270]], "#fbf8ee", 8);
  p.poly([[56, 46], [184, 46], [184, 254], [56, 254]], "#2a58a8", 4);
  p.poly([[120, 90], [160, 150], [120, 210], [80, 150]], "#f2c23a", 5);
};
/** the Kaiser's stamp as an item (300 x 300): the knob at the top (the hand holds it), a neck, a heavy block, a red inked base */
export const stampItem = (p: Pen) => {
  p.ell(150, 52, 40, 30, "#8a5a34", 9);
  p.poly([[134, 74], [166, 74], [172, 140], [128, 140]], "#6a4226", 8);
  p.poly([[78, 140], [222, 140], [222, 214], [78, 214]], "#4a2e1c", 9);
  p.poly([[80, 214], [220, 214], [212, 238], [88, 238]], "#c8232c", 7);
};
/** a calendar leaf flipping: k 0 = flat .. 1 = turned over (squashed about its top hinge, 300 x 300) */
export const leafFlip = (p: Pen, o: { k: number }) => {
  const g = p.g, c = Math.cos(o.k * Math.PI);
  g.save(); g.translate(0, 20); g.scale(1, Math.abs(c) < 0.06 ? 0.06 : c); g.translate(0, -20);
  leafDraw(p, { s: c > 0 ? 0 : 1 });
  g.restore();
};
/** a drifting petal / leaf / snowflake (128 x 128) */
export const driftDraw = (p: Pen, o: { kind: number; v: number }) => {
  const g = p.g;
  if (o.kind === 0) { p.ell(64, 64, 34, 18, o.v % 2 ? "#ffc4d4" : "#ffffff", 5, 0, 360, 30 + o.v * 20); }
  else if (o.kind === 2) { p.poly([[24, 70], [60, 24], [104, 60], [70, 104]], ["#e8862a", "#c8452a", "#e8b030"][o.v % 3], 5); p.stroke([[30, 90], [92, 36]], 4, "#7a3a1a"); }
  else if (o.kind === 3) { g.save(); g.fillStyle = "#ffffff"; g.beginPath(); g.arc(64, 64, 30, 0, 6.3); g.fill(); g.strokeStyle = "rgba(150,180,230,0.9)"; g.lineWidth = 5; g.stroke(); g.restore(); }
  else { p.ell(64, 64, 24, 24, "rgba(255,240,170,0.9)", 0); }
};
/** a golden spark ring used as a puff-of-dust accent: a ring of small stars (300 x 300) */
export const starsRing = (p: Pen, o: { k: number }) => {
  for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2 + o.k, r = 60 + 70 * o.k; p.poly(Array.from({ length: 8 }, (_, j) => { const b = (j * Math.PI) / 4, rr = j % 2 ? 6 : 16; return [150 + Math.cos(a) * r + Math.cos(b) * rr, 150 + Math.sin(a) * r + Math.sin(b) * rr] as P2; }), "#ffe03a", 3); }
};

/** an opaque cartoon smoke puff (ink outline round a cluster of lobes, hard cut-out so it hides the world's lines), k = growth 0..1 */
export const smokeToon = (p: Pen, o: { k: number; seed: number }) => {
  const n = 9, lobes: [number, number, number][] = [];
  for (let i = 0; i < n; i++) { const a = (i / n) * 6.283 + o.seed, rr = 80 * (0.5 + 0.5 * o.k), j = 0.8 + 0.4 * Math.sin(i * 2.3 + o.seed); lobes.push([300 + Math.cos(a) * rr * j, 300 + Math.sin(a) * rr * j * 0.9, 120 + 30 * o.k]); }
  lobes.push([300, 300, 170 * (0.6 + 0.4 * o.k)]);
  for (const [x, y, r] of lobes) p.ell(x, y, r + 9, r + 9, INK, 0);
  lobes.forEach(([x, y, r], i) => p.ell(x, y, r, r, i % 2 ? "#ffffff" : "#f0eef4", 0));
  for (const [x, y, r] of lobes.slice(0, 5)) p.arc(x, y, r * 0.7, r * 0.7, 200, 300, 7, "rgba(150,145,170,0.5)");
};
