// The interior sets of "The Dancing Plague" (owner: sets): the council chamber (long table, high-backed chairs, tapestries, a
// great arched window) and the university library (shelves of coloured books, a chart easel, a globe, a ladder).
import * as THREE from "three";
import * as P from "./paint";
import { ctex, rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, lam, rod, cached, V, woodM, shiny, SetRig } from "./build";
import { room, chandelier, GOLD } from "./kit";
import { plasterM } from "./town";

export const CH = { X: 7, Z0: -14, Z1: 8, H: 7.5 };
const gothicFlat = (hw: number, h: number) => cached(`rgf${hw}_${h}`, () => {
  const pts: THREE.Vector2[] = [new THREE.Vector2(-hw, 0), new THREE.Vector2(hw, 0), new THREE.Vector2(hw, h)];
  for (let i = 1; i <= 8; i++) { const a = (Math.PI / 3) * (i / 8); pts.push(new THREE.Vector2(-hw + 2 * hw * Math.cos(a), h + 2 * hw * Math.sin(a))); }
  for (let i = 7; i >= 1; i--) { const a = Math.PI - (Math.PI / 3) * (i / 8); pts.push(new THREE.Vector2(hw + 2 * hw * Math.cos(a), h + 2 * hw * Math.sin(a))); }
  pts.push(new THREE.Vector2(-hw, h));
  return new THREE.ShapeGeometry(new THREE.Shape(pts), 3);
});
const archWin = (b: Batch, x: number, y: number, z: number, hw: number, h: number, ry: number, c = "#cfe6ff", k = 1.4) => {
  const m = M4(x, y, z, ry), add = (g: THREE.BufferGeometry, mt: THREE.Material, lm: THREE.Matrix4) => b.add(g, mt, m.clone().multiply(lm));
  add(gothicFlat(hw + 0.22, h + 0.2), plasterM("#d9b57e"), M4(0, -0.1, 0.02)); add(gothicFlat(hw, h), glow(c, k), M4(0, 0, 0.06));
  add(rbox(0.1, h + hw * 1.5, 0.1, 0.02), plasterM("#d9b57e"), M4(0, (h + hw * 1.5) / 2, 0.1)); add(rbox(2 * hw, 0.1, 0.1, 0.02), plasterM("#d9b57e"), M4(0, h * 0.6, 0.1));
  add(rbox(2 * hw + 0.8, 0.2, 0.5, 0.04), plasterM("#d9b57e"), M4(0, -0.12, 0.2));
};
const banner = (b: Batch, x: number, y: number, z: number, ry: number, c: string, w = 1.5, h = 3.4) => {
  const m = M4(x, y, z, ry), add = (g: THREE.BufferGeometry, mt: THREE.Material, lm: THREE.Matrix4) => b.add(g, mt, m.clone().multiply(lm));
  add(rbox(w, h, 0.06, 0.02), col(c), M4(0, 0, 0)); add(rbox(w + 0.2, 0.14, 0.12, 0.03), shiny(GOLD, 60), M4(0, h / 2, 0.02));
  add(cached("bcirc", () => new THREE.CircleGeometry(0.42, 14)), col("#f2c23a"), M4(0, 0.4, 0.05)); add(cached("btri", () => new THREE.CircleGeometry(0.26, 3)), col("#2a2430"), M4(0, 0.4, 0.07, 0, Math.PI / 2));
  for (let k = 0; k < 5; k++) add(cached("btas", () => new THREE.ConeGeometry(0.08, 0.35, 5).rotateX(Math.PI)), col("#f2c23a"), M4(-w / 2 + 0.12 + (k * (w - 0.24)) / 4, -h / 2 - 0.12, 0.04));
};
export const chair = (b: Batch, x: number, z: number, dir: 1 | -1, c = "#6a3a22") => {
  const w = woodM(c);
  rb(b, w, x - 0.3, x + 0.3, 0.42, 0.5, z - 0.3, z + 0.3, 0.03);
  for (const sx of [-0.27, 0.27]) for (const sz of [-0.27, 0.27]) rb(b, w, x + sx - 0.04, x + sx + 0.04, 0, 0.45, z + sz - 0.04, z + sz + 0.04, 0.01);
  rb(b, w, x + dir * 0.28 - 0.04 * 1, x + dir * 0.28 + 0.04, 0.45, 1.6, z - 0.3, z + 0.3, 0.03);                       // back, behind the sitter (away from the table)
  rb(b, col("#c0352e"), x + dir * 0.23 - 0.02, x + dir * 0.23 + 0.02, 0.62, 1.4, z - 0.24, z + 0.24, 0.02);
  for (const sz of [-0.3, 0.3]) b.add(cached("fin2", () => new THREE.SphereGeometry(0.06, 6, 5)), shiny(GOLD, 60), M4(x + dir * 0.28, 1.64, z + sz));
};

export const buildChamber = (): SetRig => {
  const rig: SetRig = { name: "chamber", group: new THREE.Group() }; rig.group.name = "chamber";
  const sh = new Batch(), b = new Batch(), { X, Z0, Z1, H } = CH;
  const wall = plasterM("#ecd3a2"), floor = texM("cFloor", () => P.planksHD()), ceil = texM("cCeil", () => P.panelHD("#7a4a2c")), oak = texM("cOak", () => P.panelHD("#8a5430"));
  room(sh, -X, X, Z0, Z1, H, floor, wall, ceil, undefined, 2);
  rb(b, oak, -X, X, 0, 2.3, Z0, Z0 + 0.12, 0.01, 2); for (const s of [-1, 1]) rb(b, oak, s > 0 ? X - 0.12 : -X, s > 0 ? X : -X + 0.12, 0, 2.3, Z0, Z1, 0.01, 2);
  rb(b, col(GOLD), -X, X, 2.3, 2.45, Z0, Z0 + 0.16, 0.01); for (const s of [-1, 1]) rb(b, col(GOLD), s > 0 ? X - 0.16 : -X, s > 0 ? X : -X + 0.16, 2.3, 2.45, Z0, Z1, 0.01);
  for (let z = Z0 + 1.6; z < Z1; z += 3.2) rb(b, woodM("#5a3420"), -X, X, H - 0.4, H, z, z + 0.3, 0.03, 2);   // ceiling beams
  for (const x of [-4.8, 0, 4.8]) rb(b, woodM("#5a3420"), x - 0.2, x + 0.2, H - 0.6, H, Z0, Z1, 0.03, 2);
  // the great arched window on the back wall, flanked by tapestries; side windows with sun
  archWin(b, 0, 1.4, Z0 + 0.1, 1.5, 3.6, 0, "#d4eaff", 1.5);
  banner(b, -4.4, 4.0, Z0 + 0.12, 0, "#c0352e"); banner(b, 4.4, 4.0, Z0 + 0.12, 0, "#2f6fb5");
  for (const z of [-8.5, -2.5]) { archWin(b, -X + 0.06, 1.6, z, 0.9, 2.8, Math.PI / 2, "#fff0c8", 1.45); archWin(b, X - 0.06, 1.6, z, 0.9, 2.8, -Math.PI / 2, "#fff0c8", 1.45); }
  banner(b, -X + 0.1, 4.4, 3.6, Math.PI / 2, "#e0a030", 1.3, 3.0); banner(b, X - 0.1, 4.4, 3.6, -Math.PI / 2, "#3a8a4e", 1.3, 3.0);
  // the long table with a red runner, goblets, scrolls, inkwells
  const [tz0, tz1] = [-8.2, 3.2];
  rb(b, shiny("#5a3420", 40), -1.15, 1.15, 0.0, 0.84, tz0, tz1, 0.04);
  rb(b, shiny("#6a4026", 40), -1.3, 1.3, 0.84, 0.92, tz0 - 0.15, tz1 + 0.15, 0.03);
  rb(b, col("#b8302a"), -0.35, 0.35, 0.92, 0.94, tz0 + 0.3, tz1 - 0.3, 0.01);
  for (let k = 0; k < 8; k++) { const zz = tz0 + 1 + k * 1.3, sx = k % 2 ? 1 : -1;
    b.add(cached("gob", () => new THREE.CylinderGeometry(0.07, 0.05, 0.14, 8)), shiny("#e0b040", 80), M4(sx * 0.7, 1.0, zz));
    b.add(cached("scr", () => new THREE.CylinderGeometry(0.05, 0.05, 0.5, 8).rotateZ(Math.PI / 2)), col("#f6ecd0"), M4(-sx * 0.75, 0.97, zz + 0.3, 0.4)); }
  // chairs: councillors on the left (x < 0, backs toward -x), physicians on the right, the chief at the head (far end)
  for (const z of [-6.4, -3.9, -1.4, 1.1]) { chair(b, -1.9, z, -1, "#5a2a22"); chair(b, 1.9, z, 1, "#3a3040"); }
  rb(b, woodM("#6a3a22"), -0.4, 0.4, 0.42, 0.5, tz0 - 1.3, tz0 - 0.7, 0.03); rb(b, woodM("#6a3a22"), -0.45, 0.45, 0.5, 2.3, tz0 - 1.34, tz0 - 1.24, 0.03); rb(b, col("#c0352e"), -0.3, 0.3, 0.7, 2.1, tz0 - 1.24, tz0 - 1.2, 0.02);
  rb(b, texM("cRug", () => P.carpetHD("#9a2a30", "#e0b050")), -3.2, 3.2, 0.0, 0.03, tz0 - 1.8, tz1 + 1.2, 0.005, 2);
  for (const z of [-7, -1.5, 4]) chandelier(b, 0, H - 1.7, z, 0.9, 1.7);
  // a brazier and a pair of potted trees by the door for colour
  for (const [x, z] of [[-6.2, 5.8], [6.2, 5.8]]) { b.add(cached("pot", () => new THREE.CylinderGeometry(0.5, 0.36, 0.7, 10)), col("#b8502e"), M4(x, 0.35, z)); b.add(cached("shrub", () => new THREE.SphereGeometry(0.8, 10, 8)), col("#3a8a4e"), M4(x, 1.3, z)); }
  sh.build(rig.group, false); b.build(rig.group, true);
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------------------
const spineTex = (seed: number) => texM("spines" + seed, () => ctex("spinesT" + seed, 512, 512, (g) => {
  const r = rng(seed * 11 + 3), cols = ["#c0352e", "#2f6fb5", "#3a8a4e", "#e0a030", "#7a4aa0", "#e8d4a6", "#d86a2a", "#2a6a6a", "#8a4a2a"];
  g.fillStyle = "#3a2214"; g.fillRect(0, 0, 512, 512);
  for (let row = 0; row < 5; row++) { const y0 = row * 102 + 6; g.fillStyle = "#5a3420"; g.fillRect(0, y0 + 90, 512, 12);
    let x = 4; while (x < 506) { const w = 14 + r() * 22, h = 62 + r() * 26; g.fillStyle = cols[Math.floor(r() * cols.length)]; g.fillRect(x, y0 + 90 - h, w, h); g.fillStyle = "rgba(255,255,255,0.25)"; g.fillRect(x + 2, y0 + 90 - h, 3, h); g.fillStyle = "rgba(40,20,10,0.55)"; g.fillRect(x, y0 + 90 - h + 10, w, 3); g.fillRect(x, y0 + 90 - 14, w, 3); x += w + 1; } }
}));
export const LIB = { X: 6, Z0: -12, Z1: 5, H: 6.6 };
export const buildLibrary = (): SetRig => {
  const rig: SetRig = { name: "library", group: new THREE.Group() }; rig.group.name = "library";
  const sh = new Batch(), b = new Batch(), { X, Z0, Z1, H } = LIB;
  room(sh, -X, X, Z0, Z1, H, texM("lFloor", () => P.planksHD()), plasterM("#e8c98a"), texM("lCeil", () => P.panelHD("#6a4026")), undefined, 2);
  // bookcases along both side walls and the back corners (each: a framed spine texture)
  const shelf = (x: number, z: number, ry: number, w: number, k: number) => {
    const m = M4(x, 0, z, ry), add = (g: THREE.BufferGeometry, mt: THREE.Material, lm: THREE.Matrix4) => b.add(g, mt, m.clone().multiply(lm));
    add(rbox(w + 0.3, 5.4, 0.5, 0.03), woodM("#5a3420"), M4(0, 2.7, -0.1)); add(new THREE.PlaneGeometry(w, 5.1), spineTex(k), M4(0, 2.7, 0.18));
  };
  for (let i = 0; i < 4; i++) { shelf(-X + 0.3, -9 + i * 3.7, Math.PI / 2, 3.4, i); shelf(X - 0.3, -9 + i * 3.7, -Math.PI / 2, 3.4, i + 4); }
  shelf(-4.4, Z0 + 0.3, 0, 3.0, 8); shelf(4.4, Z0 + 0.3, 0, 3.0, 9);
  archWinLib(b, 0, 1.2, Z0 + 0.1);
  // a rolling ladder, a globe, a reading desk with stacked big books, floor lamps, a rug
  rb(b, woodM("#8a5a34"), -X + 0.9, -X + 1.0, 0, 4.6, -3.2, -3.1, 0.01); rb(b, woodM("#8a5a34"), -X + 0.9, -X + 1.0, 0, 4.6, -2.4, -2.3, 0.01);
  for (let k = 0; k < 9; k++) rb(b, woodM("#8a5a34"), -X + 0.9, -X + 1.0, 0.5 + k * 0.5, 0.58 + k * 0.5, -3.2, -2.3, 0.01);
  rb(b, texM("lRug", () => P.carpetHD("#2a5a8a", "#e0b050")), -3.6, 3.6, 0, 0.03, -8, 3, 0.005, 2);
  rb(b, shiny("#5a3420", 40), -5.2, -3.4, 0, 0.9, -8.2, -6.6, 0.04);
  for (let k = 0; k < 4; k++) rb(b, col(["#c0352e", "#2f6fb5", "#3a8a4e", "#e0a030"][k]), -5.0 + k * 0.06, -3.7 + k * 0.02, 0.9 + k * 0.17, 1.07 + k * 0.17, -7.9 + k * 0.05, -6.9 + k * 0.05, 0.03);
  b.add(cached("globeS", () => new THREE.SphereGeometry(0.62, 16, 12)), texM("globeT", () => ctex("globeTx", 256, 128, (g) => { g.fillStyle = "#3a8ad8"; g.fillRect(0, 0, 256, 128); g.fillStyle = "#5aaa4a"; for (const [x, y, w, h] of [[30, 30, 60, 50], [110, 20, 50, 60], [170, 60, 50, 40], [60, 80, 30, 30]]) { g.beginPath(); g.ellipse(x, y, w / 2, h / 2, 0, 0, 7); g.fill(); } })), M4(4.4, 1.55, -5, 0.4, 0.4));
  b.add(rod(V(4.4, 0, -5), V(4.4, 0.95, -5), 0.06, 0.06, 6), woodM("#5a3420"));
  for (const [x, z] of [[-4.6, 2], [4.6, 2]]) { b.add(rod(V(x, 0, z), V(x, 3, z), 0.06, 0.04, 6), woodM("#2a2a30")); b.add(cached("lamS", () => new THREE.SphereGeometry(0.3, 10, 8)), glow("#ffd890", 1.5), M4(x, 3.2, z)); }
  chandelier(b, 0, H - 1.6, -4, 1.0, 1.8); chandelier(b, 0, H - 1.6, 1, 0.8, 1.7);
  // the chart easel (the historian's pictograms are cards in front of it): a big cream board on a wooden frame
  const ex = 1.1, ez = -7.8;
  rb(b, woodM("#6a4026"), ex - 1.8, ex + 1.8, 0.9, 3.8, ez - 0.1, ez + 0.0, 0.04); rb(b, col("#f6ecd0"), ex - 1.64, ex + 1.64, 1.06, 3.64, ez, ez + 0.05, 0.02);
  for (const sx of [-1.5, 1.5]) rb(b, woodM("#6a4026"), ex + sx - 0.08, ex + sx + 0.08, 0, 1.0, ez - 0.3, ez - 0.1, 0.03);
  sh.build(rig.group, false); b.build(rig.group, true);
  return rig;
};
const archWinLib = (b: Batch, x: number, y: number, z: number) => archWin(b, x, y, z, 1.4, 3.2, 0, "#ffe2a0", 1.5);
export const EASEL = [1.1, 2.35, -7.7] as [number, number, number];
void lam;
