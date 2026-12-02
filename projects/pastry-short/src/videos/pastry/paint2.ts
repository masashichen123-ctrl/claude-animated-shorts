// Extra hand-painted textures of "The Pastry War" (owner: sets): the French tricolour, the Mexican flag (green-white-red with a tiny eagle
// pictogram), a union-jack-style flag, the cream-and-black hull of a wooden warship, deck planks, sails, the giant bill (rows of tally marks
// and pictograms, no words, no digits), a gold coin face, striped awnings, a checked bistro cloth, the blue toy-sea cloth.
import * as THREE from "three";
import { ctex } from "./paint";

type G = CanvasRenderingContext2D;
const TAU = Math.PI * 2;
const INK = "#241726";

/** French tricolour (900 x 600): three vertical stripes blue / white / red (blue at the hoist) */
export const frFlagHD = () => ctex("frFlagHD", 900, 600, (g) => {
  const w = 300;
  g.fillStyle = "#1f3f9a"; g.fillRect(0, 0, w + 1, 600);
  g.fillStyle = "#fbf8f2"; g.fillRect(w, 0, w + 1, 600);
  g.fillStyle = "#d3262e"; g.fillRect(2 * w, 0, w, 600);
  g.strokeStyle = "rgba(36,23,38,0.5)"; g.lineWidth = 6; g.strokeRect(3, 3, 894, 594);
});
/** Mexican flag (900 x 600): green / white / red vertical stripes, a tiny brown eagle pictogram on a cactus in the middle */
export const mxFlagHD = () => ctex("mxFlagHD", 900, 600, (g) => {
  const w = 300;
  g.fillStyle = "#1f8a4c"; g.fillRect(0, 0, w + 1, 600);
  g.fillStyle = "#fbf8f2"; g.fillRect(w, 0, w + 1, 600);
  g.fillStyle = "#d3262e"; g.fillRect(2 * w, 0, w, 600);
  // eagle pictogram: body, wings, head, beak, on a green nopal pad
  const cx = 450, cy = 300;
  g.fillStyle = "#3f8a3a"; g.beginPath(); g.ellipse(cx, cy + 56, 54, 30, 0, 0, TAU); g.fill();
  g.fillStyle = "#7a4a2a"; g.beginPath(); g.ellipse(cx, cy - 6, 30, 44, 0, 0, TAU); g.fill();
  g.beginPath(); g.moveTo(cx - 14, cy - 18); g.quadraticCurveTo(cx - 92, cy - 54, cx - 78, cy + 10); g.quadraticCurveTo(cx - 52, cy - 6, cx - 14, cy + 14); g.fill();
  g.beginPath(); g.moveTo(cx + 14, cy - 18); g.quadraticCurveTo(cx + 92, cy - 54, cx + 78, cy + 10); g.quadraticCurveTo(cx + 52, cy - 6, cx + 14, cy + 14); g.fill();
  g.beginPath(); g.arc(cx, cy - 56, 18, 0, TAU); g.fill();
  g.fillStyle = "#e8b040"; g.beginPath(); g.moveTo(cx + 12, cy - 60); g.lineTo(cx + 34, cy - 52); g.lineTo(cx + 12, cy - 46); g.fill();
  g.strokeStyle = "#e8d8b0"; g.lineWidth = 5; g.beginPath(); g.moveTo(cx - 8, cy + 18); g.lineTo(cx - 14, cy + 34); g.moveTo(cx + 8, cy + 18); g.lineTo(cx + 14, cy + 34); g.stroke();
  g.strokeStyle = "rgba(36,23,38,0.5)"; g.lineWidth = 6; g.strokeRect(3, 3, 894, 594);
});
/** Union-jack-style flag (900 x 450): blue field, white and red saltires, white and red cross */
export const jackHD = () => ctex("jackHD", 900, 450, (g) => {
  const W = 900, H = 450;
  g.fillStyle = "#1c2f80"; g.fillRect(0, 0, W, H);
  g.save(); g.beginPath(); g.rect(0, 0, W, H); g.clip();
  const diag = (w: number, col: string) => {
    g.strokeStyle = col; g.lineWidth = w; g.lineCap = "butt";
    g.beginPath(); g.moveTo(0, 0); g.lineTo(W, H); g.stroke();
    g.beginPath(); g.moveTo(W, 0); g.lineTo(0, H); g.stroke();
  };
  diag(86, "#f6f2ea"); diag(34, "#c8202c");
  g.restore();
  g.fillStyle = "#f6f2ea"; g.fillRect(W / 2 - 78, 0, 156, H); g.fillRect(0, H / 2 - 78, W, 156);
  g.fillStyle = "#c8202c"; g.fillRect(W / 2 - 46, 0, 92, H); g.fillRect(0, H / 2 - 46, W, 92);
  g.strokeStyle = "rgba(36,23,38,0.55)"; g.lineWidth = 6; g.strokeRect(3, 3, W - 6, H - 6);
});

/** hull of a wooden warship (1024 x 256 per ~8 m of hull): black planking, a cream gun-deck band with black gun ports and a thin red line, a pale rail */
export const shipHullHD = () => ctex("shipHullHD2", 1024, 256, (g) => {
  g.fillStyle = "#1c1b26"; g.fillRect(0, 0, 1024, 256);
  g.fillStyle = "#2a2a38"; for (let y = 8; y < 256; y += 24) g.fillRect(0, y, 1024, 2);
  g.fillStyle = "#f2e6c0"; g.fillRect(0, 70, 1024, 112);
  g.fillStyle = "#c8a24a"; g.fillRect(0, 70, 1024, 6);
  g.fillStyle = "#c8323a"; g.fillRect(0, 176, 1024, 8);
  g.fillStyle = "#f6f0e0"; g.fillRect(0, 0, 1024, 14);                       // rail
  for (let k = 0; k < 4; k++) {
    const x = 70 + k * 256;
    g.fillStyle = "#15131c"; g.fillRect(x, 92, 86, 70);
    g.strokeStyle = INK; g.lineWidth = 6; g.strokeRect(x, 92, 86, 70);
    g.fillStyle = "#6a1c22"; g.fillRect(x + 6, 140, 74, 16);               // lid shadow
  }
});
/** deck planks for ships and boats */
export const deckHD = () => ctex("deckHD", 512, 512, (g, r) => {
  g.fillStyle = "#c79a62"; g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y += 42) { g.fillStyle = r() > 0.5 ? "#d2a96e" : "#bf9158"; g.fillRect(0, y, 512, 40); g.fillStyle = "#6a4426"; g.fillRect(0, y + 40, 512, 3); }
  for (let i = 0; i < 70; i++) { g.fillStyle = "rgba(90,60,30,0.25)"; g.fillRect(r() * 512, r() * 512, 20 + r() * 60, 2); }
});
/** sail canvas: warm white, panel seams, a little shading */
export const sailHD = () => ctex("sailHD", 256, 256, (g, r) => {
  g.fillStyle = "#f8efd6"; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = "rgba(120,100,70,0.45)"; g.lineWidth = 3;
  for (let x = 0; x <= 256; x += 51) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 256); g.stroke(); }
  for (let i = 0; i < 20; i++) { g.fillStyle = "rgba(150,120,80,0.1)"; g.beginPath(); g.ellipse(r() * 256, r() * 256, 40, 12, 0, 0, TAU); g.fill(); }
});

/** a gold coin face (256): ring, a sunburst pictogram, a star; no digits */
export const coinFaceHD = () => ctex("coinFaceHD", 256, 256, (g) => {
  g.fillStyle = "#f2bd2e"; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = "#a8741a"; g.lineWidth = 10; g.beginPath(); g.arc(128, 128, 112, 0, TAU); g.stroke();
  g.lineWidth = 4; g.beginPath(); g.arc(128, 128, 96, 0, TAU); g.stroke();
  g.fillStyle = "#c8921e";
  for (let i = 0; i < 16; i++) { const a = (i / 16) * TAU; g.beginPath(); g.moveTo(128 + Math.cos(a - 0.1) * 40, 128 + Math.sin(a - 0.1) * 40); g.lineTo(128 + Math.cos(a) * 86, 128 + Math.sin(a) * 86); g.lineTo(128 + Math.cos(a + 0.1) * 40, 128 + Math.sin(a + 0.1) * 40); g.fill(); }
  g.fillStyle = "#ffe27a"; g.beginPath(); g.arc(128, 128, 34, 0, TAU); g.fill();
  g.fillStyle = "#a8741a"; g.beginPath();
  for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, rr = i % 2 ? 11 : 26; g.lineTo(128 + Math.cos(a) * rr, 128 + Math.sin(a) * rr); }
  g.closePath(); g.fill();
});
/** coin edge (reeded gold) */
export const coinEdgeHD = () => ctex("coinEdgeHD", 128, 32, (g) => {
  g.fillStyle = "#d8a42a"; g.fillRect(0, 0, 128, 32);
  g.fillStyle = "#a8741a"; for (let x = 0; x < 128; x += 8) g.fillRect(x, 0, 3, 32);
});

// ---------------------------------------------------------------- the bill: a long parchment strip (512 x 4096 = 2.6 m x 20.8 m of paper)
/** icon painters for the rows of the bill: pictograms only */
const iconCoin = (g: G, x: number, y: number, s: number) => {
  g.fillStyle = "#e8b02a"; g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); g.arc(x, y, s, 0, TAU); g.fill(); g.stroke();
  g.fillStyle = "#ffe27a"; g.beginPath(); g.arc(x, y, s * 0.6, 0, TAU); g.fill();
};
const iconShip = (g: G, x: number, y: number, s: number) => {
  g.strokeStyle = INK; g.lineWidth = 5;
  g.fillStyle = "#3a3a4c"; g.beginPath(); g.moveTo(x - s, y + s * 0.2); g.lineTo(x + s, y + s * 0.2); g.lineTo(x + s * 0.7, y + s * 0.65); g.lineTo(x - s * 0.7, y + s * 0.65); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#fbf6ea"; g.beginPath(); g.moveTo(x, y - s * 0.9); g.lineTo(x + s * 0.7, y + s * 0.1); g.lineTo(x, y + s * 0.1); g.closePath(); g.fill(); g.stroke();
  g.beginPath(); g.moveTo(x, y - s * 0.9); g.lineTo(x, y + s * 0.2); g.stroke();
};
const iconBarrel = (g: G, x: number, y: number, s: number) => {
  g.fillStyle = "#a8743c"; g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); g.ellipse(x, y, s * 0.8, s, 0, 0, TAU); g.fill(); g.stroke();
  g.strokeStyle = "#3a2a22"; g.lineWidth = 6; g.beginPath(); g.moveTo(x - s * 0.78, y - s * 0.4); g.lineTo(x + s * 0.78, y - s * 0.4); g.moveTo(x - s * 0.78, y + s * 0.4); g.lineTo(x + s * 0.78, y + s * 0.4); g.stroke();
};
const iconCannon = (g: G, x: number, y: number, s: number) => {
  g.fillStyle = "#3a3a4a"; g.strokeStyle = INK; g.lineWidth = 5;
  g.beginPath(); g.moveTo(x - s, y - s * 0.2); g.lineTo(x + s, y - s * 0.4); g.lineTo(x + s, y + s * 0.1); g.lineTo(x - s, y + s * 0.3); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#a8743c"; g.beginPath(); g.arc(x - s * 0.3, y + s * 0.5, s * 0.5, 0, TAU); g.fill(); g.stroke();
};
/** the tiny pastry shop: striped awning, a window with a cake, a door */
export const iconShop = (g: G, x: number, y: number, s: number) => {
  g.strokeStyle = INK; g.lineWidth = 6;
  g.fillStyle = "#f4e2b0"; g.fillRect(x - s, y - s * 0.4, 2 * s, s * 1.3); g.strokeRect(x - s, y - s * 0.4, 2 * s, s * 1.3);
  for (let i = 0; i < 6; i++) { g.fillStyle = i % 2 ? "#fbf8f2" : "#2f62b8"; g.beginPath(); g.moveTo(x - s * 1.1 + i * s * 0.37, y - s * 0.4); g.lineTo(x - s * 1.1 + (i + 1) * s * 0.37, y - s * 0.4); g.lineTo(x - s * 1.18 + (i + 1) * s * 0.39, y - s * 0.1); g.lineTo(x - s * 1.18 + i * s * 0.39, y - s * 0.1); g.closePath(); g.fill(); g.stroke(); }
  g.fillStyle = "#8a5a34"; g.fillRect(x - s * 0.15, y + s * 0.1, s * 0.4, s * 0.7); g.strokeRect(x - s * 0.15, y + s * 0.1, s * 0.4, s * 0.7);
  g.fillStyle = "#f8e6a0"; g.fillRect(x - s * 0.85, y + s * 0.05, s * 0.55, s * 0.4); g.strokeRect(x - s * 0.85, y + s * 0.05, s * 0.55, s * 0.4);
  g.fillStyle = "#fffaf0"; g.beginPath(); g.arc(x - s * 0.57, y + s * 0.3, s * 0.12, 0, TAU); g.fill();
  g.fillStyle = "#e8b04a"; g.beginPath(); g.arc(x + s * 0.55, y + s * 0.4, s * 0.16, 0, TAU); g.fill();
};
const tally = (g: G, x: number, y: number, n: number, s: number) => {
  g.strokeStyle = "#4a3422"; g.lineWidth = 8; g.lineCap = "round";
  for (let i = 0; i < n; i++) { const xx = x + (i % 5) * s * 0.34 + Math.floor(i / 5) * s * 2.0; g.beginPath(); g.moveTo(xx, y - s * 0.5); g.lineTo(xx, y + s * 0.5); g.stroke(); if (i % 5 === 4) { g.beginPath(); g.moveTo(xx - s * 1.5, y + s * 0.4); g.lineTo(xx + s * 0.2, y - s * 0.4); g.stroke(); } }
  g.lineCap = "butt";
};
export const BILL_ROWS = 13; // the last row (index 12) is the pastry shop
export const billHD = () => ctex("billHD", 512, 4096, (g, r) => {
  g.fillStyle = "#f3e6c4"; g.fillRect(0, 0, 512, 4096);
  for (let i = 0; i < 60; i++) { g.fillStyle = r() > 0.5 ? "rgba(190,150,90,0.10)" : "rgba(255,250,230,0.25)"; g.beginPath(); g.ellipse(r() * 512, r() * 4096, 30 + r() * 80, 14 + r() * 40, r() * 3, 0, TAU); g.fill(); }
  g.strokeStyle = "#8a5a34"; g.lineWidth = 12; g.strokeRect(14, 0, 484, 4096);
  g.strokeStyle = "#c8921e"; g.lineWidth = 4; g.strokeRect(34, -10, 444, 4116);
  // header: a big coin and ship pictograms
  iconCoin(g, 150, 180, 80); iconShip(g, 360, 180, 82);
  g.strokeStyle = "#4a3422"; g.lineWidth = 8; g.beginPath(); g.moveTo(70, 330); g.lineTo(442, 330); g.stroke();
  const rowH = 4096 / BILL_ROWS;
  const icons = [iconCoin, iconShip, iconBarrel, iconCannon];
  for (let k = 1; k < BILL_ROWS; k++) {
    const y = k * rowH + rowH / 2 - 80;
    if (k === BILL_ROWS - 1) { iconShop(g, 150, y + 40, 100); continue; }
    icons[k % 4](g, 100, y + 20, 56);
    tally(g, 190, y + 10, 4 + (k * 3) % 9, 30);
    g.strokeStyle = "rgba(74,52,34,0.5)"; g.lineWidth = 5; g.beginPath(); g.moveTo(60, y + 110); g.lineTo(452, y + 110); g.stroke();
    if (k % 3 === 0) { g.fillStyle = "#c8323a"; g.beginPath(); g.arc(430, y + 20, 26, 0, TAU); g.fill(); g.strokeStyle = INK; g.lineWidth = 5; g.stroke(); }
  }
});

// ---------------------------------------------------------------- street + shop
/** striped awning cloth: n stripes blue / white */
export const awningHD = () => ctex("awningHD", 256, 128, (g) => {
  for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#fbf8f2" : "#2a5db8"; g.fillRect(i * 32, 0, 33, 128); }
  g.fillStyle = "rgba(0,0,0,0.06)"; for (let y = 0; y < 128; y += 4) g.fillRect(0, y, 256, 1);
});
/** red-white checked bistro cloth */
export const checkClothHD = () => ctex("checkClothHD", 256, 256, (g) => {
  g.fillStyle = "#fbf4e6"; g.fillRect(0, 0, 256, 256);
  g.fillStyle = "#d84a4a"; for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if ((i + j) % 2 === 0) g.fillRect(i * 32, j * 32, 32, 32);
  g.fillStyle = "rgba(255,255,255,0.06)"; for (let y = 0; y < 256; y += 4) g.fillRect(0, y, 256, 1);
});
/** the toy sea: a blue table cloth with wave crests (1024 px = 2 m) */
export const toySeaHD = () => ctex("toySeaHD", 1024, 1024, (g, r) => {
  const gr = g.createLinearGradient(0, 0, 0, 1024); gr.addColorStop(0, "#2f86d0"); gr.addColorStop(1, "#1b66b8");
  g.fillStyle = gr; g.fillRect(0, 0, 1024, 1024);
  g.lineCap = "round";
  for (let i = 0; i < 90; i++) { const x = r() * 1024, y = r() * 1024, w = 40 + r() * 70; g.strokeStyle = r() > 0.3 ? "rgba(240,250,255,0.85)" : "rgba(10,60,130,0.5)"; g.lineWidth = 7 + r() * 4; g.beginPath(); g.moveTo(x - w, y); g.quadraticCurveTo(x - w / 2, y - 26, x, y); g.quadraticCurveTo(x + w / 2, y + 22, x + w, y - 6); g.stroke(); }
});
/** terracotta barrel-tile roof */
export const tileRoofHD = (base = "#c2552e") => ctex("tileRoofHD" + base, 256, 256, (g, r) => {
  g.fillStyle = "#6a2a1a"; g.fillRect(0, 0, 256, 256);
  for (let row = 0; row < 8; row++) for (let c = 0; c < 8; c++) { const x = c * 32 + (row % 2) * 16, y = row * 32; g.fillStyle = r() > 0.5 ? base : "#b8482a"; g.beginPath(); g.moveTo(x, y + 2); g.lineTo(x + 31, y + 2); g.lineTo(x + 31, y + 22); g.arc(x + 16, y + 22, 15, 0, Math.PI); g.closePath(); g.fill(); g.fillStyle = "rgba(255,210,170,0.18)"; g.fillRect(x + 4, y + 4, 9, 3); }
});
/** painted tile floor (checker, cream + terracotta) */
export const tileFloorHD = () => ctex("tileFloorHD", 256, 256, (g, r) => {
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { g.fillStyle = (i + j) % 2 ? "#e8d4a8" : "#c06a44"; g.fillRect(i * 64, j * 64, 64, 64); g.fillStyle = "rgba(60,30,20,0.18)"; g.fillRect(i * 64, j * 64, 64, 3); g.fillRect(i * 64, j * 64, 3, 64); }
  for (let i = 0; i < 40; i++) { g.fillStyle = "rgba(120,80,50,0.1)"; g.fillRect(r() * 256, r() * 256, 12 + r() * 20, 2); }
});
/** the shop window: a warm-lit shelf of cakes and croissants (painted, emissive) */
export const shopWindowHD = () => ctex("shopWindowHD", 512, 384, (g, r) => {
  const gr = g.createLinearGradient(0, 0, 0, 384); gr.addColorStop(0, "#ffe9b0"); gr.addColorStop(1, "#f4c878"); g.fillStyle = gr; g.fillRect(0, 0, 512, 384);
  for (const y of [120, 250]) { g.fillStyle = "#8a5a34"; g.fillRect(0, y, 512, 12); g.fillStyle = "rgba(60,30,10,0.25)"; g.fillRect(0, y + 12, 512, 10); }
  const cake = (x: number, y: number, c: string, s: number) => { g.strokeStyle = INK; g.lineWidth = 4; g.fillStyle = c; g.beginPath(); g.roundRect(x - 32 * s, y - 28 * s, 64 * s, 28 * s, 6); g.fill(); g.stroke(); g.fillStyle = "#fffaf0"; g.beginPath(); g.ellipse(x, y - 28 * s, 32 * s, 9 * s, 0, 0, TAU); g.fill(); g.stroke(); g.fillStyle = "#d83a4a"; g.beginPath(); g.arc(x, y - 36 * s, 7 * s, 0, TAU); g.fill(); g.stroke(); };
  const croissant = (x: number, y: number) => { g.strokeStyle = INK; g.lineWidth = 4; g.fillStyle = "#d89a42"; g.beginPath(); g.moveTo(x - 36, y); g.quadraticCurveTo(x, y - 46, x + 36, y); g.quadraticCurveTo(x + 18, y - 14, x, y - 12); g.quadraticCurveTo(x - 18, y - 14, x - 36, y); g.fill(); g.stroke(); };
  const cols = ["#f0c0c8", "#c98a4a", "#f6e2a0", "#8a5a3a", "#f0c0c8"];
  for (let k = 0; k < 4; k++) cake(70 + k * 125, 118, cols[k], 1);
  for (let k = 0; k < 4; k++) k % 2 ? cake(70 + k * 125, 248, cols[(k + 2) % 5], 0.95) : croissant(70 + k * 125, 248);
  for (let k = 0; k < 5; k++) croissant(60 + k * 100, 378);
  g.fillStyle = "rgba(255,255,255,0.18)"; g.beginPath(); g.moveTo(0, 0); g.lineTo(180, 0); g.lineTo(60, 384); g.lineTo(0, 384); g.fill();
});
/** a croissant pictogram on a round gold sign (256) */
export const croissantSignHD = () => ctex("croissantSignHD", 256, 256, (g) => {
  g.fillStyle = "#2a5db8"; g.beginPath(); g.arc(128, 128, 124, 0, TAU); g.fill();
  g.strokeStyle = "#f2c23a"; g.lineWidth = 10; g.beginPath(); g.arc(128, 128, 110, 0, TAU); g.stroke();
  g.strokeStyle = INK; g.lineWidth = 6; g.fillStyle = "#e8a850";
  g.beginPath(); g.moveTo(40, 150); g.quadraticCurveTo(128, 20, 216, 150); g.quadraticCurveTo(172, 112, 128, 104); g.quadraticCurveTo(84, 112, 40, 150); g.fill(); g.stroke();
  g.strokeStyle = "#a8602a"; g.lineWidth = 5; for (const a of [-0.9, -0.3, 0.3, 0.9]) { g.beginPath(); g.moveTo(128 + a * 60, 98 + Math.abs(a) * 18); g.lineTo(128 + a * 84, 140 + Math.abs(a) * 18); g.stroke(); }
});
/** red velvet royal drape with a gold border (512), for the hall banners (stripes only) */
export const bannerHD = () => ctex("bannerFrHD", 256, 512, (g) => {
  g.fillStyle = "#1f3f9a"; g.fillRect(0, 0, 86, 512); g.fillStyle = "#fbf8f2"; g.fillRect(85, 0, 86, 512); g.fillStyle = "#d3262e"; g.fillRect(170, 0, 86, 512);
  g.fillStyle = "#e0b040"; g.fillRect(0, 0, 256, 20); g.fillRect(0, 440, 256, 10);
});
