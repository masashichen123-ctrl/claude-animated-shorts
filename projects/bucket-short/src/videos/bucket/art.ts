// The small picture cards of "The War of the Bucket" (owner: characters): waving banners (Bologna = red with a white cross, Modena = blue-green with
// a golden bucket), steel helmets, the trophy cup, a lightbulb, the calendar leaf with seasons, the red thumbtack sticker, a phone, a tiny
// scroll. All drawn with the toon.ts Pen (plum ink, flat fills). Square cards of 600 x 600 design units. No words, no digits: pictograms only.
import { Pen, INK, mul } from "./toon";

type P2 = [number, number];
const rad = (d: number) => (d * Math.PI) / 180;
export const ellPts = (cx: number, cy: number, rx: number, ry: number, a0 = 0, a1 = 360, rot = 0, n = 40): P2[] => {
  const r = rad(rot), pts: P2[] = [];
  for (let i = 0; i <= n; i++) { const a = rad(a0 + ((a1 - a0) * i) / n), x = rx * Math.cos(a), y = ry * Math.sin(a); pts.push([cx + x * Math.cos(r) - y * Math.sin(r), cy + x * Math.sin(r) + y * Math.cos(r)]); }
  return pts;
};
const rr = (x0: number, y0: number, x1: number, y1: number): P2[] => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];

export const RED = "#d4322e", TEAL = "#1f9a8c", GOLD = "#f2b82a";

/** a golden bucket pictogram centred at (cx, cy), width w */
export const bucketMark = (p: Pen, cx: number, cy: number, w: number) => {
  const h = w * 0.9, k = w / 100;
  p.arc(cx, cy - h * 0.35, w * 0.42, h * 0.42, 180, 360, 5 * k, "#8a5a10");
  p.poly([[cx - w * 0.5, cy - h * 0.32], [cx + w * 0.5, cy - h * 0.32], [cx + w * 0.38, cy + h * 0.5], [cx - w * 0.38, cy + h * 0.5]], GOLD, 4 * k);
  p.ell(cx, cy - h * 0.32, w * 0.5, w * 0.1, "#fff0a8", 3 * k);
  p.band([[cx - w * 0.46, cy - h * 0.02], [cx + w * 0.46, cy - h * 0.02]], "#b87a14", 7 * k, 0);
  p.band([[cx - w * 0.4, cy + h * 0.28], [cx + w * 0.4, cy + h * 0.28]], "#b87a14", 7 * k, 0);
};
/** a waving banner on a pole standing at the bottom of a 600 x 600 card. col "red" | "teal"; ph 0..1 wave phase; w = flag width factor */
export const flagDraw = (p: Pen, o: { c: "red" | "teal"; ph: number; w?: number }) => {
  const W = 330 * (o.w ?? 1), H = 250, x0 = 130, y0 = 50, ph = o.ph * Math.PI * 2;
  const X = (x: number, y: number): P2 => [x0 + x, y0 + y + 14 * Math.sin(x / 70 + ph) * (x / W)];
  p.band([[x0 - 4, 590], [x0 - 4, 24]], "#8a5a30", 14, 3.5, "round");
  p.dot(x0 - 4, 22, 14, "#e8c040");
  const top: P2[] = [], bot: P2[] = [];
  for (let i = 0; i <= 12; i++) top.push(X((i * W) / 12, 0));
  for (let i = 12; i >= 0; i--) bot.push(X((i * W) / 12, H));
  const base = o.c === "red" ? RED : TEAL;
  p.poly([...top, ...bot], base, 9);
  p.g.save();
  const poly = [...top, ...bot]; p.path(poly, true); p.g.clip();
  p.stroke([X(W * 0.1, H * 0.1), X(W * 0.6, H * 0.06), X(W, H * 0.12)], 6, mul(base, [1.15, 1.15, 1.15]));
  p.stroke([X(W * 0.1, H * 0.9), X(W * 0.6, H * 0.93), X(W, H * 0.88)], 8, mul(base, [0.66, 0.66, 0.74]));
  if (o.c === "red") {
    const cx = W * 0.5, cy = H * 0.5;
    p.band([X(cx, cy - 92), X(cx, cy + 92)], "#fffaf0", 34, 0);
    p.band([X(cx - 78, cy - 8), X(cx + 78, cy - 8)], "#fffaf0", 34, 0);
  } else {
    const [bx, by] = X(W * 0.5, H * 0.5);
    bucketMark(p, bx, by, 118);
  }
  p.g.restore();
  p.poly([...top, ...bot], null, 9);
};
/** a steel helmet flying (hat knocked off), 600 x 600 */
export const helmetDraw = (p: Pen, o: { plume?: string } = {}) => {
  if (o.plume) p.poly([[300, 150], [280, 60], [210, 40], [160, 100], [210, 90], [250, 120]], o.plume, 8);
  p.poly(ellPts(300, 330, 230, 60, 0, 360, 0, 30), "#8d98a8", 9);
  const dome: P2[] = []; for (let i = 0; i <= 24; i++) { const t = Math.PI * (1 + i / 24); dome.push([300 + 170 * Math.cos(t), 330 + 170 * Math.sin(t)]); }
  p.poly(dome, "#a4aebc", 10);
  p.stroke([[190, 250], [230, 200], [290, 180]], 12, "rgba(255,255,255,0.55)");
  p.band([[140, 320], [460, 320]], "#6e7886", 18, 4);
  for (let k = 0; k < 5; k++) p.dot(190 + k * 55, 320, 6, "#eee9de");
};
/** the golden trophy cup (a small golden cup with two handles), 600 x 600 */
export const cupDraw = (p: Pen) => {
  p.poly(rr(200, 500, 400, 550), "#8a5a10", 9);
  p.poly([[270, 410], [330, 410], [340, 500], [260, 500]], "#e0a020", 9);
  for (const s of [-1, 1]) p.arc(300 + s * 150, 250, 70, 80, s > 0 ? -80 : 100, s > 0 ? 80 : 260, 16, "#8a5a10");
  p.poly([[130, 140], [470, 140], [440, 300], [380, 390], [300, 410], [220, 390], [160, 300]], GOLD, 11);
  p.ell(300, 140, 170, 30, "#fff0a8", 9);
  p.stroke([[190, 190], [215, 290], [260, 350]], 16, "rgba(255,255,255,0.65)");
  p.poly(Array.from({ length: 10 }, (_, i) => { const a = (i * Math.PI) / 5 - Math.PI / 2, r = i % 2 ? 22 : 50; return [300 + Math.cos(a) * r, 250 + Math.sin(a) * r] as P2; }), "#fff6c0", 5);
};
/** a lightbulb pictogram with rays, 600 x 600 */
export const bulbDraw = (p: Pen) => {
  for (let i = 0; i < 9; i++) { const a = rad(-160 + i * 20), c = Math.cos(a), s = Math.sin(a); p.stroke([[300 + c * 210, 250 + s * 210], [300 + c * 275, 250 + s * 275]], 16, "#ffb02e"); }
  p.ell(300, 240, 140, 150, "#fff3a0", 11);
  p.ell(255, 195, 26, 44, "rgba(255,255,255,0.8)", 0, 0, 360, 20);
  p.poly([[240, 360], [360, 360], [350, 420], [250, 420]], "#c9ccd2", 9);
  p.band([[246, 384], [354, 384]], "#8a9098", 9, 0);
  p.ell(300, 438, 40, 22, "#6e7480", 8);
  p.stroke([[276, 360], [276, 262]], 7, "#e08a10"); p.stroke([[324, 360], [324, 262]], 7, "#e08a10"); p.ell(300, 246, 28, 20, null, 7);
};
const icon = (p: Pen, kind: number, cx: number, cy: number, s: number) => {
  const g = p.g; g.save(); g.translate(cx, cy); g.scale(s, s);
  if (kind === 0) { // flower (spring)
    for (let i = 0; i < 5; i++) { const a = rad(i * 72); p.ell(Math.cos(a) * 26, Math.sin(a) * 26, 18, 18, "#ff8fb4", 5); }
    p.ell(0, 0, 14, 14, "#ffd23a", 5);
  } else if (kind === 1) { // sun (summer)
    for (let i = 0; i < 10; i++) { const a = rad(i * 36); p.stroke([[Math.cos(a) * 38, Math.sin(a) * 38], [Math.cos(a) * 58, Math.sin(a) * 58]], 8, "#ff9a1e"); }
    p.ell(0, 0, 32, 32, "#ffd23a", 6);
  } else if (kind === 2) { // leaf (autumn)
    p.poly([[0, -50], [32, -14], [28, 26], [0, 50], [-28, 26], [-32, -14]], "#e0662a", 6); p.stroke([[0, -40], [0, 70]], 6, "#7a3a14");
  } else { // snowflake (winter)
    for (let i = 0; i < 3; i++) { const a = rad(i * 60); p.stroke([[Math.cos(a) * 50, Math.sin(a) * 50], [-Math.cos(a) * 50, -Math.sin(a) * 50]], 9, "#7ab8e8"); }
    p.dot(0, 0, 11, "#e8f4ff");
  }
  g.restore();
};
export const seasonDraw = (p: Pen, o: { kind: number }) => icon(p, o.kind % 4, 300, 300, 4.6);
/** a wall-calendar leaf: ring binding, a grid of dots (no digits) and a season icon; k = flip 0..1 (the leaf lifts and swings away) */
export const calendarDraw = (p: Pen, o: { k: number; kind: number }) => {
  const g = p.g, k = Math.max(0, Math.min(1, o.k));
  const leaf = (kind: number, sx: number, sy: number, a: number) => {
    g.save(); g.translate(300, 110); g.rotate(a); g.scale(sx, sy); g.translate(-300, -110);
    p.poly(rr(90, 100, 510, 560), "#fbf6ea", 11);
    p.poly(rr(90, 100, 510, 200), kind % 2 ? "#3a9ad0" : "#d8462e", 9);
    for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) p.dot(138 + c * 64, 250 + r * 56 + (kind % 2) * 4, 8, "#5a5266");
    icon(p, kind, 300, 150, 0.8);
    g.restore();
  };
  leaf(o.kind + 1, 1, 1, 0);
  if (k < 0.99) leaf(o.kind, 1 - 0.12 * k, Math.max(0.08, 1 - k * 1.08), -0.5 * k);
  for (let i = 0; i < 7; i++) p.ell(130 + i * 56.7, 100, 11, 22, "#4a4658", 6);
};
/** a red thumbtack / push-pin sticker seen from the front, 600 x 600 */
export const stickerDraw = (p: Pen) => {
  p.ell(300, 300, 250, 250, null, 0);
  p.poly(ellPts(300, 300, 210, 210, 0, 360, 0, 32), "#e23a30", 14);
  p.ell(300, 300, 128, 128, "#ff6a58", 8);
  p.ell(248, 240, 38, 54, "rgba(255,255,255,0.75)", 0, 0, 360, 30);
  for (let i = 0; i < 12; i++) { const a = rad(i * 30); p.poly([[300 + Math.cos(a) * 214, 300 + Math.sin(a) * 214], [300 + Math.cos(a + 0.12) * 262, 300 + Math.sin(a + 0.12) * 262], [300 + Math.cos(a + 0.24) * 214, 300 + Math.sin(a + 0.24) * 214]], GOLD, 7); }
};
/** a phone (square card 600 x 600, phone upright) showing a golden bucket pictogram and a camera flash star */
export const phoneDraw = (p: Pen, o: { flash?: number } = {}) => {
  p.poly([[190, 60], [410, 60], [426, 76], [426, 524], [410, 540], [190, 540], [174, 524], [174, 76]], "#2a2a34", 12);
  p.poly(rr(196, 110, 404, 490), "#bfe6f4", 6);
  p.ell(300, 300, 78, 78, "#7ac0e8", 0); bucketMark(p, 300, 300, 96);
  p.ell(300, 84, 8, 8, "#0b0b10", 0);
  if (o.flash) p.poly(Array.from({ length: 16 }, (_, i) => { const a = (i * Math.PI) / 8, r = i % 2 ? 40 : 120 * o.flash!; return [300 + Math.cos(a) * r, 300 + Math.sin(a) * r] as P2; }), "#ffffff", 0);
};
/** a rolled scroll / page with ink squiggles (square card 600) */
export const pageDraw = (p: Pen) => {
  p.poly([[110, 60], [490, 52], [500, 540], [100, 548]], "#f7f0dc", 11);
  for (let k = 0; k < 9; k++) { const y = 120 + k * 48; p.stroke([[150, y], [190, y + 6], [230, y - 4], [270, y + 6], [310, y - 3], [350, y + 5], [400 - (k % 3) * 30, y]], 6, "#4a4458"); }
};
/** a comic impact star (yellow, 600) */
export const powDraw = (p: Pen) => {
  const pts: P2[] = [];
  for (let i = 0; i < 24; i++) { const a = (i * Math.PI) / 12, r = i % 2 ? 150 : 270; pts.push([300 + Math.cos(a) * r, 300 + Math.sin(a) * r]); }
  p.poly(pts, "#ffe03a", 12);
  p.poly(pts.map(([x, y]) => [300 + (x - 300) * 0.62, 300 + (y - 300) * 0.62] as P2), "#fff6a8", 0);
};
/** a heart / "applause" clapping hands burst is drawn with stars; a banner-bunting string for the opera */
export const bunting = (p: Pen) => {
  p.stroke([[20, 120], [300, 220], [580, 120]], 8, INK);
  for (let i = 0; i < 6; i++) { const t = (i + 0.5) / 6, x = 20 + 560 * t, y = 120 + (220 - 120) * (1 - (2 * t - 1) ** 2); p.poly([[x - 36, y], [x + 36, y], [x, y + 90]], [RED, GOLD, TEAL][i % 3], 7); }
};
void bucketMark;
/** a stern frowning face pictogram (square card 600): thick slanted brows, dot eyes, a downturned mouth, steam puffs from the sides */
export const frownDraw = (p: Pen) => {
  p.ell(300, 310, 210, 230, "#f6e6c4", 12);
  for (const s of [-1, 1]) { p.band([[300 + s * 40, 220], [300 + s * 150, 170]], INK, 30, 0, "round"); p.ell(300 + s * 86, 276, 20, 24, INK, 0); p.dot(300 + s * 80, 268, 6, "#fff"); }
  p.arc(300, 470, 96, 62, 200, 340, 22);
  for (const s of [-1, 1]) for (let i = 0; i < 2; i++) p.ell(300 + s * (230 + i * 34), 250 - i * 60, 34 - i * 6, 26, "#ffffff", 7);
};
