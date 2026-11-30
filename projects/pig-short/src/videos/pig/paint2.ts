// Extra hand-painted textures of "The Pig War" (owner: sets): the Stars and Stripes, the Union Jack, the Hudson's Bay stripes,
// the black-and-ochre hull of an 1850s wooden warship, the relief map and the surveyor's map, potato rows, log walls,
// snow, marble. No words and no digits anywhere: flags, pictograms and map shapes only.
import * as THREE from "three";
import { ctex } from "./paint";

type G = CanvasRenderingContext2D;
const TAU = Math.PI * 2;
const INK = "#241726";

const star = (g: G, cx: number, cy: number, R: number, col: string) => {
  g.fillStyle = col; g.beginPath();
  for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, r = i % 2 ? R * 0.42 : R; g.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r); }
  g.closePath(); g.fill();
};

/** Stars and Stripes (520 x 320): 13 stripes, a blue canton with rows of white stars */
export const usFlagHD = () => ctex("usFlagHD", 780, 480, (g) => {
  const W = 780, H = 480, sh = H / 13;
  for (let i = 0; i < 13; i++) { g.fillStyle = i % 2 ? "#fbf8f2" : "#c8232c"; g.fillRect(0, i * sh, W, sh + 1); }
  const cw = W * 0.4, ch = sh * 7;
  g.fillStyle = "#23418c"; g.fillRect(0, 0, cw, ch);
  for (let r = 0; r < 9; r++) {
    const n = r % 2 ? 5 : 6, y = ch * ((r + 0.7) / 9.4);
    for (let k = 0; k < n; k++) star(g, cw * ((k + (r % 2 ? 1 : 0.5) + (r % 2 ? 0 : 0.0)) / 6.0) + (r % 2 ? 0 : 0), y, 11, "#ffffff");
  }
  g.strokeStyle = "rgba(36,23,38,0.55)"; g.lineWidth = 5; g.strokeRect(2, 2, W - 4, H - 4);
});

/** Union Jack (900 x 450): blue field, white and red saltires, white and red cross */
export const jackHD = () => ctex("jackHD", 900, 450, (g) => {
  const W = 900, H = 450;
  g.fillStyle = "#1c2f80"; g.fillRect(0, 0, W, H);
  g.save(); g.beginPath(); g.rect(0, 0, W, H); g.clip();
  const diag = (w: number, col: string, off = 0) => {
    g.strokeStyle = col; g.lineWidth = w; g.lineCap = "butt";
    g.beginPath(); g.moveTo(0 + off, 0 - off * 0.5); g.lineTo(W + off, H - off * 0.5); g.stroke();
    g.beginPath(); g.moveTo(W - off, 0 - off * 0.5); g.lineTo(0 - off, H - off * 0.5); g.stroke();
  };
  diag(86, "#f6f2ea"); diag(34, "#c8202c");
  g.restore();
  g.fillStyle = "#f6f2ea"; g.fillRect(W / 2 - 78, 0, 156, H); g.fillRect(0, H / 2 - 78, W, 156);
  g.fillStyle = "#c8202c"; g.fillRect(W / 2 - 46, 0, 92, H); g.fillRect(0, H / 2 - 46, W, 92);
  g.strokeStyle = "rgba(36,23,38,0.55)"; g.lineWidth = 6; g.strokeRect(3, 3, W - 6, H - 6);
});

/** the Hudson's Bay point-blanket stripes: cream flag with four broad bands (green, red, yellow, indigo) */
export const hbcFlagHD = () => ctex("hbcFlagHD", 600, 400, (g) => {
  g.fillStyle = "#f6efdc"; g.fillRect(0, 0, 600, 400);
  const cols = ["#2f8a4e", "#d0302e", "#f0b52e", "#2a3f86"];
  cols.forEach((c, i) => { g.fillStyle = c; g.fillRect(0, 40 + i * 78, 600, 52); });
  g.strokeStyle = "rgba(36,23,38,0.55)"; g.lineWidth = 6; g.strokeRect(3, 3, 594, 394);
});
/** striped trade blanket (a roll / bale side): same bands, repeating */
export const blanketHD = () => ctex("blanketHD", 256, 256, (g) => {
  g.fillStyle = "#f4ecd6"; g.fillRect(0, 0, 256, 256);
  const cols = ["#2f8a4e", "#d0302e", "#f0b52e", "#2a3f86"];
  cols.forEach((c, i) => { g.fillStyle = c; g.fillRect(0, 22 + i * 52, 256, 28); });
  g.fillStyle = "rgba(255,255,255,0.06)"; for (let y = 0; y < 256; y += 4) g.fillRect(0, y, 256, 1);
});

/** hull of a wooden warship (1024 x 256 per ~8 m of hull): black planking, an ochre gun-deck band with black gun ports, a pale rail */
export const shipHullHD = () => ctex("shipHullHD", 1024, 256, (g, r) => {
  g.fillStyle = "#1c1b26"; g.fillRect(0, 0, 1024, 256);
  g.fillStyle = "#2a2a38"; for (let y = 8; y < 256; y += 24) g.fillRect(0, y, 1024, 2);
  g.fillStyle = "#e4b44a"; g.fillRect(0, 70, 1024, 112);
  g.fillStyle = "#c99434"; g.fillRect(0, 70, 1024, 6); g.fillRect(0, 176, 1024, 6);
  g.fillStyle = "#f6f0e0"; g.fillRect(0, 0, 1024, 14);                       // rail
  for (let k = 0; k < 4; k++) {
    const x = 70 + k * 256;
    g.fillStyle = "#15131c"; g.fillRect(x, 92, 86, 70);
    g.strokeStyle = INK; g.lineWidth = 6; g.strokeRect(x, 92, 86, 70);
    g.fillStyle = "#6a1c22"; g.fillRect(x + 6, 140, 74, 16);               // lid shadow
  }
  void r;
});
/** deck planks for ships and boats */
export const deckHD = () => ctex("deckHD", 512, 512, (g, r) => {
  g.fillStyle = "#c79a62"; g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y += 42) { g.fillStyle = r() > 0.5 ? "#d2a96e" : "#bf9158"; g.fillRect(0, y, 512, 40); g.fillStyle = "#6a4426"; g.fillRect(0, y + 40, 512, 3); }
  for (let i = 0; i < 70; i++) { g.fillStyle = "rgba(90,60,30,0.25)"; g.fillRect(r() * 512, r() * 512, 20 + r() * 60, 2); }
});
/** sail canvas: warm white, panel seams, a little shading */
export const sailHD = () => ctex("sailHD", 256, 256, (g, r) => {
  g.fillStyle = "#f4ead0"; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = "rgba(120,100,70,0.45)"; g.lineWidth = 3;
  for (let x = 0; x <= 256; x += 51) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 256); g.stroke(); }
  for (let i = 0; i < 20; i++) { g.fillStyle = "rgba(150,120,80,0.1)"; g.beginPath(); g.ellipse(r() * 256, r() * 256, 40, 12, 0, 0, TAU); g.fill(); }
});

/** soil with potato ridges (1024 px = 4 m; ridges run along canvas y): dark brown furrows, lighter crests */
export const soilHD = () => ctex("soilHD", 512, 512, (g, r) => {
  g.fillStyle = "#5a3a24"; g.fillRect(0, 0, 512, 512);
  for (let x = 0; x < 512; x += 64) {
    const gr = g.createLinearGradient(x, 0, x + 64, 0);
    gr.addColorStop(0, "#3e2616"); gr.addColorStop(0.35, "#7a5236"); gr.addColorStop(0.55, "#8a5e3e"); gr.addColorStop(1, "#3e2616");
    g.fillStyle = gr; g.fillRect(x, 0, 64, 512);
  }
  for (let i = 0; i < 700; i++) { g.fillStyle = r() > 0.5 ? "rgba(255,225,180,0.18)" : "rgba(30,15,8,0.3)"; g.beginPath(); g.arc(r() * 512, r() * 512, 1 + r() * 3, 0, TAU); g.fill(); }
});
/** log-cabin wall: rows of round logs (512 px = 2 m), dark seams, knots */
export const logWallHD = () => ctex("logWallHD", 512, 512, (g, r) => {
  const R = 64;
  for (let y = 0; y < 512; y += R) {
    const gr = g.createLinearGradient(0, y, 0, y + R);
    gr.addColorStop(0, "#b07a48"); gr.addColorStop(0.35, "#c58d58"); gr.addColorStop(0.8, "#8a5a34"); gr.addColorStop(1, "#4a2c18");
    g.fillStyle = gr; g.fillRect(0, y, 512, R);
    for (let i = 0; i < 6; i++) { g.strokeStyle = "rgba(60,35,18,0.4)"; g.lineWidth = 2; const yy = y + 8 + r() * 44, x = r() * 512; g.beginPath(); g.moveTo(x, yy); g.lineTo(x + 40 + r() * 120, yy + (r() - 0.5) * 4); g.stroke(); }
  }
  g.fillStyle = "rgba(255,255,255,0.0)";
});
/** snow ground (1024 px = 6 m): white with blue-grey dapple */
export const snowHD = () => ctex("snowHD", 512, 512, (g, r) => {
  g.fillStyle = "#f4f8fc"; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 90; i++) { g.fillStyle = r() > 0.5 ? "rgba(170,195,235,0.25)" : "rgba(255,255,255,0.7)"; g.beginPath(); g.ellipse(r() * 512, r() * 512, 20 + r() * 40, 8 + r() * 16, r() * 3, 0, TAU); g.fill(); }
  for (let i = 0; i < 300; i++) { g.fillStyle = "rgba(255,255,255,0.9)"; g.fillRect(r() * 512, r() * 512, 2, 2); }
});
/** white marble with grey veins (monument) */
export const marbleHD2 = () => ctex("marbleHD2", 512, 512, (g, r) => {
  g.fillStyle = "#f2efe8"; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 16; i++) {
    g.strokeStyle = `rgba(150,150,165,${0.15 + r() * 0.25})`; g.lineWidth = 1 + r() * 3; g.beginPath();
    let x = r() * 512, y = r() * 512; g.moveTo(x, y);
    for (let k = 0; k < 8; k++) { x += (r() - 0.3) * 80; y += (r() - 0.5) * 60; g.lineTo(x, y); }
    g.stroke();
  }
  for (let i = 0; i < 40; i++) { g.fillStyle = "rgba(255,255,255,0.4)"; g.beginPath(); g.ellipse(r() * 512, r() * 512, 30, 12, r() * 3, 0, TAU); g.fill(); }
});
/** bronze statue skin: warm gold-brown with a green-grey patina */
export const bronzeHD = () => ctex("bronzeHD", 256, 256, (g, r) => {
  g.fillStyle = "#b0803c"; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 40; i++) { g.fillStyle = r() > 0.5 ? "rgba(255,220,140,0.28)" : "rgba(90,130,110,0.25)"; g.beginPath(); g.ellipse(r() * 256, r() * 256, 18, 8, r() * 3, 0, TAU); g.fill(); }
});

// ---------------- maps ----------------
const blob = (g: G, pts: [number, number][], fill: string, line: string, lw: number) => {
  g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath();
  g.fillStyle = fill; g.fill(); g.lineJoin = "round"; g.strokeStyle = line; g.lineWidth = lw; g.stroke();
};
const smoothClosed = (pts: [number, number][], n = 4): [number, number][] => {
  let p = pts;
  for (let it = 0; it < n; it++) { const q: [number, number][] = []; for (let i = 0; i < p.length; i++) { const a = p[i], b = p[(i + 1) % p.length]; q.push([a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25], [a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]); } p = q; }
  return p;
};
/** a pictogram fir for maps */
const mapFir = (g: G, x: number, y: number, s: number) => {
  g.fillStyle = "#245c36"; g.strokeStyle = INK; g.lineWidth = Math.max(2, s * 0.08); g.lineJoin = "round";
  for (let k = 0; k < 3; k++) { const yy = y - k * s * 0.42, w = s * (0.62 - k * 0.14); g.beginPath(); g.moveTo(x - w, yy); g.lineTo(x + w, yy); g.lineTo(x, yy - s * 0.62); g.closePath(); g.fill(); g.stroke(); }
};
const mapMountain = (g: G, x: number, y: number, s: number) => {
  g.fillStyle = "#7d8fb4"; g.strokeStyle = INK; g.lineWidth = Math.max(2, s * 0.06); g.lineJoin = "round";
  g.beginPath(); g.moveTo(x - s, y); g.lineTo(x, y - s * 1.05); g.lineTo(x + s, y); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#ffffff"; g.beginPath(); g.moveTo(x - s * 0.34, y - s * 0.7); g.lineTo(x, y - s * 1.05); g.lineTo(x + s * 0.34, y - s * 0.7); g.lineTo(x + s * 0.12, y - s * 0.6); g.lineTo(x - s * 0.08, y - s * 0.72); g.closePath(); g.fill(); g.stroke();
};
/** the island outline (unit space 0..1 -> pictures): used by every map */
export const ISLE: [number, number][] = [[0.18, 0.55], [0.22, 0.34], [0.36, 0.2], [0.52, 0.12], [0.68, 0.2], [0.82, 0.14], [0.86, 0.3], [0.78, 0.44], [0.84, 0.6], [0.74, 0.8], [0.6, 0.9], [0.5, 0.78], [0.38, 0.84], [0.26, 0.74]];
export const isleAt = (x0: number, y0: number, w: number, h: number): [number, number][] => smoothClosed(ISLE.map(([x, y]) => [x0 + x * w, y0 + y * h] as [number, number]), 3);

/** the big relief-map table top (2048 x 2048 = 20 m x 20 m): blue strait, the mainland coast along the east edge, the island's shore marked */
export const strait2HD = () => ctex("straitMapHD", 1024, 1024, (g, r) => {
  const S = 1024;
  g.fillStyle = "#cfe6f4"; g.fillRect(0, 0, S, S);
  const gr = g.createLinearGradient(0, 0, S, 0); gr.addColorStop(0, "#2f88d2"); gr.addColorStop(1, "#6ab4ea");
  g.fillStyle = gr; g.fillRect(24, 24, S - 48, S - 48);
  g.strokeStyle = "rgba(255,255,255,0.55)"; g.lineWidth = 4; g.lineCap = "round";
  for (let i = 0; i < 90; i++) { const x = 40 + r() * 940, y = 40 + r() * 940, w = 16 + r() * 22; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + w / 2, y - w / 3, x + w, y); g.stroke(); }
  // mainland (east + north) in tan and green, with a coast line
  const land: [number, number][] = [[1024, 0], [0, 0], [0, 110], [160, 90], [300, 150], [420, 100], [600, 170], [700, 150], [760, 300], [700, 450], [800, 560], [740, 720], [830, 860], [780, 1024], [1024, 1024]];
  blob(g, smoothClosed(land, 2), "#8cc462", "#243a2a", 8);
  for (let i = 0; i < 26; i++) { const x = 700 + r() * 300, y = 80 + r() * 880; if (x < 800 && y > 200) continue; mapFir(g, x, y, 34 + r() * 20); }
  mapMountain(g, 880, 240, 90); mapMountain(g, 930, 520, 70); mapMountain(g, 150, 70, 60);
  // the other islands (little green bumps) and the big one
  for (const [x, y, s] of [[200, 600, 70], [260, 800, 54], [120, 880, 80], [400, 880, 60]]) blob(g, smoothClosed([[x - s, y], [x - s * 0.4, y - s * 0.7], [x + s * 0.5, y - s * 0.6], [x + s, y + s * 0.1], [x + s * 0.2, y + s * 0.6], [x - s * 0.6, y + s * 0.5]], 3), "#7ab85a", "#243a2a", 6);
  blob(g, isleAt(250, 250, 300, 240), "#86c45e", "#243a2a", 9);
  for (const [x, y] of [[330, 330], [400, 300], [470, 340], [520, 280], [570, 330], [360, 400], [430, 420], [500, 400], [450, 470]]) mapFir(g, x, y + 20, 26);
  mapMountain(g, 560, 300, 50);
  // dotted border + compass pictogram (a four-point star, no letters)
  g.strokeStyle = "#5a3a22"; g.lineWidth = 8; g.setLineDash([22, 14]); g.strokeRect(12, 12, S - 24, S - 24); g.setLineDash([]);
  g.save(); g.translate(150, 190); g.fillStyle = "#fbf4de"; g.beginPath(); g.arc(0, 0, 62, 0, TAU); g.fill(); g.strokeStyle = INK; g.lineWidth = 5; g.stroke();
  g.fillStyle = "#c8232c"; g.beginPath(); g.moveTo(0, -56); g.lineTo(12, 0); g.lineTo(-12, 0); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#2a2430"; g.beginPath(); g.moveTo(0, 56); g.lineTo(12, 0); g.lineTo(-12, 0); g.closePath(); g.fill(); g.stroke(); g.restore();
});

/** the surveyor's / Kaiser's parchment (1024 x 1024): the island, a dotted border, a compass star, firs, a mountain, a sea margin with waves */
export const parchmentMapHD = () => ctex("parchmentMapHD", 1024, 1024, (g, r) => {
  const S = 1024;
  g.fillStyle = "#f1e2b8"; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 80; i++) { g.fillStyle = "rgba(150,110,60,0.06)"; g.beginPath(); g.ellipse(r() * S, r() * S, 40 + r() * 80, 20 + r() * 40, r() * 3, 0, TAU); g.fill(); }
  g.fillStyle = "#9fd0ee"; g.fillRect(60, 60, S - 120, S - 120);
  g.strokeStyle = "rgba(255,255,255,0.8)"; g.lineWidth = 4; g.lineCap = "round";
  for (let i = 0; i < 70; i++) { const x = 90 + r() * 840, y = 90 + r() * 840, w = 16 + r() * 18; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + w / 2, y - w / 3, x + w, y); g.stroke(); }
  blob(g, isleAt(190, 210, 660, 600), "#8cc462", "#243a2a", 10);
  g.strokeStyle = "rgba(36,58,42,0.35)"; g.lineWidth = 3; blob(g, isleAt(250, 270, 540, 480), "rgba(0,0,0,0)", "rgba(36,58,42,0.35)", 3);
  for (const [x, y] of [[300, 440], [380, 360], [470, 400], [560, 330], [640, 420], [330, 560], [440, 600], [560, 560], [650, 620], [500, 700], [420, 460]]) mapFir(g, x, y, 34);
  mapMountain(g, 700, 330, 70); mapMountain(g, 300, 330, 54);
  g.strokeStyle = "#c8232c"; g.lineWidth = 6; g.setLineDash([16, 14]); g.beginPath(); g.moveTo(330, 640); g.quadraticCurveTo(500, 480, 640, 560); g.stroke(); g.setLineDash([]);
  g.strokeStyle = "#5a3a22"; g.lineWidth = 8; g.strokeRect(36, 36, S - 72, S - 72);
  g.save(); g.translate(880, 880); g.fillStyle = "#fbf4de"; g.beginPath(); g.arc(0, 0, 60, 0, TAU); g.fill(); g.strokeStyle = INK; g.lineWidth = 5; g.stroke();
  g.fillStyle = "#c8232c"; g.beginPath(); g.moveTo(0, -54); g.lineTo(12, 0); g.lineTo(-12, 0); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#2a2430"; g.beginPath(); g.moveTo(0, 54); g.lineTo(12, 0); g.lineTo(-12, 0); g.closePath(); g.fill(); g.stroke(); g.restore();
});
/** the red seal stamped on the map: a ring with a crown-ish star, no letters */
export const sealHD = () => ctex("sealHD", 512, 512, (g) => {
  g.clearRect(0, 0, 512, 512);
  g.fillStyle = "rgba(200,30,40,0.92)"; g.beginPath(); g.arc(256, 256, 236, 0, TAU); g.arc(256, 256, 190, 0, TAU, true); g.fill("evenodd");
  g.beginPath(); g.arc(256, 256, 170, 0, TAU); g.arc(256, 256, 160, 0, TAU, true); g.fill("evenodd");
  star(g, 256, 266, 130, "rgba(200,30,40,0.92)");
  for (let i = 0; i < 16; i++) { g.fillStyle = "rgba(255,255,255,0.12)"; g.fillRect(Math.random() * 480, Math.random() * 480, 22, 4); }
});
/** a wooden-framed map board for the Kaiser's study wall: same island, bigger sea */
export const wallMapHD = () => parchmentMapHD();
/** plain parchment strip (rug / paper) */
export const crestHD = () => ctex("crestHD", 64, 64, (g) => { g.fillStyle = "#fff"; g.fillRect(0, 0, 64, 64); });

export const texMaps = { usFlagHD, jackHD, hbcFlagHD } as Record<string, () => THREE.Texture>;

/** the island's outline in map-table metres (x, z), smoothed like the painted map (the relief island is extruded from it) */
export const isleWorld = (): [number, number][] => isleAt(250, 250, 300, 240).map(([x, y]) => [(x / 1024 - 0.5) * 20, (y / 1024 - 0.5) * 20] as [number, number]);
