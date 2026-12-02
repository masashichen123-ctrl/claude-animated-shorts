// The three warm interior sets of "The War of the Bucket": Tassoni's study (the desk, a candle, shelves of books, an arched window), the storybook page
// (a parchment pop-up diorama the poem comes alive on) and the little opera house (a stage with a rising curtain, a proscenium, a chandelier, balconies).
import * as THREE from "three";
import * as P from "./paint";
import { ctex, rng } from "./paint";
import { Batch, M4, rb, rbox, col, texM, cached, V, woodM, rod, shiny, SetRig, glow, plate, lam, sub, unlit } from "./build";
import { plasterM, stoneM, ironM, room, drapeGeo, chandelier, GOLD, CREAM } from "./kit";
import { banner3D, MB } from "./bld";
import { bucketMark } from "./art";
import { Pen } from "./toon";
import { SPOT, FPS } from "./story";

const bookCols = ["#b4352e", "#2a5a8a", "#2f7a52", "#d9a441", "#6a3a7a", "#c8602a", "#3a3a4a", "#8a5a34"];
/** a shelf unit against a wall: rows of coloured book spines (boxes), facing +z at base matrix */
const shelf = (b: Batch, base: THREE.Matrix4, w: number, h: number, seed: number) => {
  const r = rng(seed);
  b.add(rbox(w + 0.3, h, 0.55, 0.04), woodM("#5a3a22"), MB(base, 0, h / 2, 0));
  const rows = Math.round(h / 0.6);
  for (let k = 0; k < rows; k++) {
    const y = 0.15 + k * ((h - 0.2) / rows);
    b.add(rbox(w, 0.06, 0.5, 0.01), woodM("#7a5230"), MB(base, 0, y, 0.04));
    let x = -w / 2 + 0.08;
    while (x < w / 2 - 0.2) { const bw = 0.07 + r() * 0.1, bh = 0.34 + r() * 0.16; b.add(rbox(bw, bh, 0.32, 0.01), col(bookCols[Math.floor(r() * bookCols.length)]), MB(base, x + bw / 2, y + 0.03 + bh / 2, 0.14)); x += bw + 0.012; }
  }
};
const pageTex = () => ctex("pageSquig", 256, 256, (g, r) => {
  g.fillStyle = "#fbf4dc"; g.fillRect(0, 0, 256, 256); g.strokeStyle = "#6a5a48"; g.lineWidth = 4;
  for (let y = 30; y < 240; y += 24) { g.beginPath(); g.moveTo(22, y); for (let x = 22; x < 230 - (y % 48 ? 30 : 0); x += 18) g.lineTo(x + 9, y + (r() - 0.5) * 7); g.stroke(); }
});

/** Tassoni's study: plank floor, plaster walls with a stone wainscot, a tall arched window, shelves, the desk with a glowing page, ink pot, candle, books */
export const STUDY = { desk: SPOT.DESK, pageY: 0.94 };
export const buildStudy = (): SetRig => {
  const group = new THREE.Group(); group.name = "study";
  const b = new Batch(), D = SPOT.DESK;
  const floor = texM("planksHD", () => P.planksHD()), wall = plasterM("#ead8b2"), ceil = woodM("#6a4a2e");
  room(b, -5.6, 5.6, -9.6, 3.6, 4.6, floor, wall, ceil, wall, 2);
  rb(b, stoneM("#a89e8c"), -5.6, 5.6, 0, 1.1, -9.6, -9.45, 0.04, 2); // wainscot on the back wall
  rb(b, stoneM("#a89e8c"), -5.6, -5.45, 0, 1.1, -9.6, 3.6, 0.04, 2); rb(b, stoneM("#a89e8c"), 5.45, 5.6, 0, 1.1, -9.6, 3.6, 0.04, 2);
  // a rug under the desk
  b.add(new THREE.PlaneGeometry(6.4, 4.8).rotateX(-Math.PI / 2), texM("carpetHD", () => P.carpetHD("#9a2a30", "#e0b050")), M4(0, 0.012, -3.2));
  // the arched window in the back wall, right of centre (glows warm)
  b.add(new THREE.PlaneGeometry(2.0, 2.6), glow("#fff0c0", 1.55), M4(2.6, 2.7, -9.42));
  b.add(cached("winArch", () => new THREE.CircleGeometry(1.0, 18, 0, Math.PI)), glow("#fff0c0", 1.55), M4(2.6, 4.0, -9.42));
  for (const sx of [-1, 1]) b.add(rbox(0.16, 3.6, 0.2, 0.03), stoneM("#e8d8b8"), M4(2.6 + sx * 1.08, 2.8, -9.36));
  b.add(rbox(2.4, 0.18, 0.4, 0.03), stoneM("#e8d8b8"), M4(2.6, 1.4, -9.3)); b.add(rbox(0.06, 3.6, 0.1, 0.01), woodM("#5a3a22"), M4(2.6, 2.8, -9.3)); b.add(rbox(2.0, 0.06, 0.1, 0.01), woodM("#5a3a22"), M4(2.6, 3.0, -9.3));
  // shelves of books on the back wall (left) and the left wall
  shelf(b, M4(-2.6, 0, -9.3), 3.2, 3.6, 3);
  shelf(b, M4(-5.3, 0, -4.5, Math.PI / 2), 3.4, 3.4, 7);
  // tapestries: a red banner and a teal one (the two cities) on the right wall
  banner3D(b, M4(5.5, 2.8, -6.2, -Math.PI / 2), "red", 1.5, 3.2); banner3D(b, M4(5.5, 2.8, -2.6, -Math.PI / 2), "teal", 1.5, 3.2);
  // the desk (3.4 x 1.4 m top at y = 0.94) with two drawer pedestals; the chair behind
  const dz = D[2];
  rb(b, woodM("#7a4a28"), -1.8, 1.8, 0.88, 0.96, dz - 0.75, dz + 0.75, 0.03, 1);
  for (const sx of [-1, 1]) rb(b, woodM("#6a4022"), sx * 1.5 - 0.25, sx * 1.5 + 0.25, 0, 0.88, dz - 0.7, dz + 0.7, 0.03, 1);
  rb(b, woodM("#5a3a22"), -1.45, 1.45, 0.3, 0.88, dz - 0.7, dz - 0.62, 0.02, 1);
  for (const sx of [-1, 1]) for (let k = 0; k < 2; k++) b.add(cached("knob", () => new THREE.SphereGeometry(0.05, 6, 5)), shiny("#e8c040", 80), M4(sx * 1.5, 0.3 + k * 0.4, dz + 0.72));
  rb(b, woodM("#6a4226"), -0.5, 0.5, 0.0, 0.5, dz - 1.55, dz - 1.15, 0.03, 1); rb(b, woodM("#6a4226"), -0.6, 0.6, 0.5, 0.58, dz - 1.6, dz - 1.1, 0.03, 1);
  rb(b, woodM("#6a4226"), -0.5, 0.5, 0.58, 1.75, dz - 1.62, dz - 1.54, 0.03, 1);
  rb(b, col("#9a2a30"), -0.45, 0.45, 0.58, 0.64, dz - 1.5, dz - 1.15, 0.02);
  // on the desk: the page (glows when the poem comes alive), an ink pot, a candle, books, a scroll, a quill
  b.add(rbox(1.2, 0.012, 0.9, 0.004), texM("pageSq", pageTex), M4(0, 0.97, dz + 0.1, 0.05));
  b.add(cached("inkPot", () => new THREE.LatheGeometry([[0.001, 0], [0.12, 0], [0.13, 0.1], [0.1, 0.17], [0.06, 0.2], [0.06, 0.22], [0.001, 0.22]].map(([r, y]) => new THREE.Vector2(r, y)), 14)), shiny("#242a44", 60), M4(-0.95, 0.96, dz - 0.15));
  for (let k = 0; k < 3; k++) rb(b, col(bookCols[k + 1]), 1.02 - k * 0.02, 1.52 - k * 0.02, 0.96 + k * 0.11, 1.06 + k * 0.11, dz - 0.5, dz + 0.0, 0.015, 0, 0.14 * k);
  b.add(cached("candleB", () => new THREE.CylinderGeometry(0.06, 0.07, 0.36, 10)), col("#f4ecd4"), M4(-1.3, 1.14, dz - 0.4));
  b.add(cached("candleP", () => new THREE.CylinderGeometry(0.16, 0.16, 0.04, 14)), shiny("#d9a83a", 80), M4(-1.3, 0.98, dz - 0.4));
  b.add(cached("flameB", () => new THREE.SphereGeometry(0.06, 8, 6).scale(0.8, 1.5, 0.8)), glow("#ffd878", 2.6), M4(-1.3, 1.4, dz - 0.4));
  b.add(cached("scrollC", () => new THREE.CylinderGeometry(0.06, 0.06, 0.7, 10).rotateZ(Math.PI / 2)), col("#f4ecd0"), M4(0.55, 0.99, dz + 0.5, 0.35));
  b.add(rod(V(1.1, 0.97, dz + 0.42), V(1.62, 1.12, dz + 0.55), 0.012, 0.01, 4), col("#f4efe2"));
  b.build(group, true);
  // the glowing page overlay (a thin additive-looking plane toggled on from EV.PAGE via the tick)
  const gb = new Batch(); gb.add(new THREE.PlaneGeometry(1.3, 1.0).rotateX(-Math.PI / 2), glow("#fff2b0", 1.9), M4(0, 0.985, dz + 0.1, 0.05));
  const pg = sub(group, gb, false); pg.visible = false;
  return { name: "study", group, tick: (t: number) => { pg.visible = t * FPS >= 1064 - 2; } };
};

/** the storybook page: a parchment diorama on a dark desk, pop-up paper hills and a painted backdrop; red camp left, blue-green camp right, the middle open */
const parchTex = () => ctex("parchPage", 1024, 1024, (g, r) => {
  g.fillStyle = "#f3e4bc"; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 1400; i++) { g.fillStyle = r() < 0.5 ? "rgba(190,150,90,0.07)" : "rgba(255,248,225,0.12)"; g.beginPath(); g.ellipse(r() * 1024, r() * 1024, 4 + r() * 22, 3 + r() * 14, r() * 3, 0, 6.3); g.fill(); }
  g.strokeStyle = "rgba(110,80,50,0.45)"; g.lineWidth = 3;
  for (let i = 0; i < 26; i++) { const x = r() * 1024, y = r() * 1024; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 40 + r() * 60, y - 28, x + 100 + r() * 70, y + (r() - 0.5) * 20); g.stroke(); }
  for (let i = 0; i < 18; i++) { const x = r() * 1024, y = r() * 1024; g.strokeStyle = "rgba(90,70,40,0.5)"; g.beginPath(); g.moveTo(x, y + 20); g.lineTo(x, y - 6); g.stroke(); g.fillStyle = "rgba(90,130,70,0.45)"; g.beginPath(); g.arc(x, y - 14, 12, 0, 6.3); g.fill(); }
  g.strokeStyle = "rgba(60,40,24,0.7)"; g.lineWidth = 10; g.strokeRect(14, 14, 996, 996);
  g.lineWidth = 3; g.strokeRect(34, 34, 956, 956);
});
const backdropTex = () => ctex("pageBackdrop", 1024, 512, (g, r) => {
  const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, "#5d9be0"); gr.addColorStop(0.7, "#cfe4f2"); gr.addColorStop(1, "#f6ebc8");
  g.fillStyle = gr; g.fillRect(0, 0, 1024, 512);
  for (let i = 0; i < 6; i++) { const x = r() * 1024, y = 60 + r() * 150; g.fillStyle = "rgba(255,255,255,0.95)"; for (let k = 0; k < 5; k++) { g.beginPath(); g.arc(x + k * 28, y + (k % 2) * 10, 30 + (k === 2 ? 14 : 0), 0, 6.3); g.fill(); } }
  g.fillStyle = "#9cc88a"; g.beginPath(); g.moveTo(0, 512); g.lineTo(0, 400); for (let x = 0; x <= 1024; x += 64) g.lineTo(x, 380 + 40 * Math.sin(x / 120)); g.lineTo(1024, 512); g.fill();
});
export const buildPage = (): SetRig => {
  const group = new THREE.Group(); group.name = "page";
  const b = new Batch(), r = rng(19);
  // dark desk all round, the parchment page on it, with a little thickness
  b.add(new THREE.PlaneGeometry(200, 200).rotateX(-Math.PI / 2), (() => { const m = woodM("#5a3a24"); m.userData.inkId = 1100; return m; })(), M4(0, -0.06, -10));
  b.add(rbox(26, 0.12, 26, 0.03), texM("parchPageM", parchTex), M4(0, 0.0, -9));
  b.add(rbox(26.4, 0.1, 0.4, 0.02), col("#e0c890"), M4(0, 0.02, 4.2)); b.add(rbox(26.4, 0.1, 0.4, 0.02), col("#e0c890"), M4(0, 0.02, -22.2));
  // the painted backdrop (a pop-up card standing at the back) and paper hills in front of it
  b.add(new THREE.PlaneGeometry(40, 20), unlit("backdropP", backdropTex), M4(0, 10, -21.8));
  const hills: [number, number, number, string][] = [[-8, -16, 10, "#6fa64e"], [9, -17, 11, "#5fa05a"], [-1, -19.4, 13, "#88b860"]];
  for (const [x, z, w, c] of hills) {
    const pts: [number, number][] = []; for (let i = 0; i <= 12; i++) { const u = i / 12; pts.push([-w / 2 + w * u, 0]); } for (let i = 12; i >= 0; i--) { const u = i / 12; pts.push([-w / 2 + w * u, 0.5 + (w * 0.22) * Math.sin(Math.PI * u) ** 1.4]); }
    b.add(plate(pts, 0.12, 0.02), col(c), M4(x, 0.05, z));
    b.add(plate(pts.map(([px, py]) => [px, py * 0.7] as [number, number]), 0.12, 0.02), col("#4e8a42"), M4(x + 0.3, 0.05, z + 0.5));
  }
  // paper trees along the sides
  for (let i = 0; i < 10; i++) { const x = (i % 2 ? 1 : -1) * (7 + r() * 4.5), z = -2 - r() * 12; b.add(cached("ptrunk", () => new THREE.CylinderGeometry(0.1, 0.12, 0.9, 6)), woodM("#6a4226"), M4(x, 0.45, z)); b.add(cached("pleaf", () => new THREE.ConeGeometry(0.8, 1.9, 8)), col(["#4e9a4a", "#5fae4e", "#3f8a44"][i % 3]), M4(x, 1.6, z)); }
  b.build(group, true);
  return { name: "page", group, tick: () => undefined };
};

/** the little opera house: a stage at SPOT.STAGE height with a painted backdrop, a gold proscenium with red valance and drapes, a main curtain that rises,
 *  a chandelier, side balconies with red velvet fronts */
const opBackdrop = () => ctex("opBack", 1024, 512, (g, r) => {
  const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, "#2a3a8a"); gr.addColorStop(0.6, "#d9a85c"); gr.addColorStop(1, "#f2d890");
  g.fillStyle = gr; g.fillRect(0, 0, 1024, 512);
  g.fillStyle = "#fff0b0"; g.beginPath(); g.arc(760, 150, 70, 0, 6.3); g.fill();
  for (let i = 0; i < 40; i++) { g.fillStyle = "rgba(255,240,190,0.9)"; g.beginPath(); g.arc(r() * 1024, r() * 200, 2 + r() * 2.5, 0, 6.3); g.fill(); }
  g.fillStyle = "#5a7a4a"; g.beginPath(); g.moveTo(0, 512); g.lineTo(0, 360); for (let x = 0; x <= 1024; x += 64) g.lineTo(x, 330 + 36 * Math.sin(x / 90)); g.lineTo(1024, 512); g.fill();
  g.fillStyle = "#3f5a38"; g.beginPath(); g.moveTo(0, 512); g.lineTo(0, 430); for (let x = 0; x <= 1024; x += 64) g.lineTo(x, 410 + 28 * Math.sin(x / 70 + 1)); g.lineTo(1024, 512); g.fill();
  const pen = new Pen(g); bucketMark(pen, 300, 360, 150);
});
export const OP = { sy: 0.8, curtainTop: 5.4 };
export const buildOpera = (): SetRig => {
  const group = new THREE.Group(); group.name = "opera";
  const b = new Batch();
  const velvet = lam("velvet", () => ({ color: "#a8242c", side: THREE.DoubleSide }));
  const gold = shiny(GOLD, 70);
  // house floor, the stage (planks), the pit
  b.add(new THREE.PlaneGeometry(40, 40).rotateX(-Math.PI / 2), texM("carpetHD", () => P.carpetHD("#9a2a30", "#e0b050")), M4(0, 0, 8));
  rb(b, woodM("#8a5a34"), -5.6, 5.6, 0, OP.sy, -9.4, 0.4, 0.04, 1);
  b.add(new THREE.PlaneGeometry(11.2, 9.8).rotateX(-Math.PI / 2), texM("planksHD", () => P.planksHD()), M4(0, OP.sy + 0.005, -4.5));
  rb(b, velvet, -5.6, 5.6, 0.1, 0.7, 0.42, 0.55, 0.02);
  // walls: dark wood + gold trim, the painted backdrop on the back wall
  b.add(new THREE.PlaneGeometry(11.2, 6.4), unlit("opBackM", opBackdrop), M4(0, OP.sy + 3.2, -9.3));
  const wallC = col("#6a2430");
  for (const sx of [-1, 1]) { rb(b, wallC, sx * 5.6 - 0.1 + (sx > 0 ? 0.1 : -0.1), sx * 5.6 + (sx > 0 ? 0.1 : -0.1), 0, 7.4, -10, 0.4, 0.02); rb(b, wallC, sx * 11.2 - 0.1, sx * 11.2 + 0.1, 0, 8.2, -10, 14, 0.02); }
  rb(b, wallC, -11.3, 11.3, 0, 8.2, -10.1, -9.9, 0.02);
  rb(b, wallC, -11.3, 11.3, 0, 8.2, 13.4, 13.6, 0.02);
  rb(b, col("#3a1a22"), -11.3, 11.3, 8.2, 8.4, -10, 14, 0.02);
  // the proscenium: two gold-and-cream columns, an arch beam, a red valance with a gold fringe
  for (const sx of [-1, 1]) {
    b.add(cached("opCol", () => new THREE.CylinderGeometry(0.42, 0.5, 5.6, 14)), plasterM(CREAM), M4(sx * 4.7, OP.sy + 2.8, 0.2));
    b.add(cached("opCap", () => new THREE.CylinderGeometry(0.62, 0.45, 0.4, 14)), gold, M4(sx * 4.7, OP.sy + 5.8, 0.2));
    b.add(cached("opBase", () => new THREE.CylinderGeometry(0.62, 0.62, 0.35, 14)), gold, M4(sx * 4.7, OP.sy + 0.18, 0.2));
  }
  rb(b, gold, -5.5, 5.5, OP.sy + 6.0, OP.sy + 6.7, 0.0, 0.5, 0.05);
  b.add(rbox(11, 0.9, 0.2, 0.04), velvet, M4(0, OP.sy + 5.5, 0.3));
  for (let i = 0; i < 22; i++) b.add(cached("fringe", () => new THREE.ConeGeometry(0.1, 0.34, 5).rotateX(Math.PI)), gold, M4(-5.1 + i * 0.465, OP.sy + 4.95, 0.42));
  // side drapes (folded velvet) at the proscenium
  for (const sx of [-1, 1]) b.add(drapeGeo(1.8, 5.0, 4, 0.16), velvet, M4(sx * 4.2, OP.sy + 2.6, 0.1));
  // the chandelier over the house
  chandelier(b, 0, 6.4, 5.0, 1.0, 1.9);
  // balconies on both sides: curved fronts of red velvet with a gold rail
  for (const sx of [-1, 1]) {
    for (let k = 0; k < 2; k++) {
      const y = 2.2 + k * 2.4, z0 = -1.0 + 0, w = 2.2;
      b.add(rbox(w, 1.0, 6.4, 0.06), velvet, M4(sx * 8.4, y, z0 + 3.4)); b.add(rbox(w + 0.1, 0.12, 6.6, 0.03), gold, M4(sx * 8.4, y + 0.56, z0 + 3.4));
      b.add(rbox(w, 0.2, 6.4, 0.03), col("#5a3a22"), M4(sx * 8.4, y - 0.6, z0 + 3.4));
      b.add(rbox(w, 0.06, 6.4, 0.02), col("#3a1a22"), M4(sx * 8.4, y - 0.1 + 0.0, z0 + 3.4));
    }
  }
  // seat rows in the pit (dark heads of red seats)
  for (let k = 0; k < 4; k++) for (const sx of [-1, 1]) for (let j = 0; j < 3; j++) b.add(rbox(1.0, 0.8, 0.5, 0.05), velvet, M4(sx * (1.3 + j * 1.4), 0.4, 3.2 + k * 1.8));
  b.build(group, true);
  // the main curtain: a deep red drape across the proscenium that rises past the valance (tick)
  const cb = new Batch(); cb.add(drapeGeo(10.6, 5.4, 9, 0.22), velvet, M4(0, 0, 0)); const curtain = sub(group, cb, true);
  return {
    name: "opera", group, tick: (t: number) => {
      const f = t * FPS, k = Math.max(0, Math.min(1, (f - 1177) / 26)), e = k * k * (3 - 2 * k);
      curtain.position.set(0, OP.sy + 2.7 + e * 6.4, -0.02); curtain.visible = k < 0.999;
    },
  };
};
void ironM; void banner3D; void rod; void SPOT;
