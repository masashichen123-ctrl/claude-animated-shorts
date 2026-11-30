// The two table-top / interior sets of "The Pig War" (owner: sets): the relief map of the strait on a big wooden table (the camera zooms from
// the Pacific coast down into San Juan Island: little 3D firs, a snowy peak, paper boats) and the German emperor's study (panelled walls, a
// sunny window, shelves of coloured books, a globe, a heavy desk with the huge island map, a red seal that is stamped onto it).
import * as THREE from "three";
import * as P from "./paint";
import * as Q from "./paint2";
import { ctex, rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, V, shiny, woodM, SetRig, quad } from "./build";
import { room, chandelier, GOLD } from "./kit";
import { fir, peak, Cloth } from "./props3d";
import { SPOT, EV, FPS, stampK } from "./story";

// ---------------------------------------------------------------------------------------------------------------------------
// the relief map
// ---------------------------------------------------------------------------------------------------------------------------
export const buildMap = (): SetRig => {
  const group = new THREE.Group(); group.name = "map";
  const b = new Batch(), r = rng(5);
  // the table: a huge dark-wood top with a thick frame round the 20 x 20 m map
  b.add(new THREE.PlaneGeometry(260, 260).rotateX(-Math.PI / 2), texM("mapTable", () => P.planksHD()), M4(0, -0.35, 0));
  b.add(new THREE.PlaneGeometry(20, 20).rotateX(-Math.PI / 2), texM("strait2", Q.strait2HD), M4(0, 0, 0));
  rb(b, woodM("#6a4226"), -10.8, 10.8, -0.3, 0.22, -10.8, -10.0, 0.05, 2); rb(b, woodM("#6a4226"), -10.8, 10.8, -0.3, 0.22, 10.0, 10.8, 0.05, 2);
  rb(b, woodM("#6a4226"), -10.8, -10.0, -0.3, 0.22, -10.0, 10.0, 0.05, 2); rb(b, woodM("#6a4226"), 10.0, 10.8, -0.3, 0.22, -10.0, 10.0, 0.05, 2);
  // the island rises a little off the map (extruded from the painted outline), the mainland coast too
  const iw = Q.isleWorld(), shape = new THREE.Shape(iw.map(([x, z]) => new THREE.Vector2(x, -z)));
  const ig = new THREE.ExtrudeGeometry(shape, { depth: 0.18, bevelEnabled: true, bevelThickness: 0.06, bevelSize: 0.06, bevelSegments: 2, curveSegments: 4 }); ig.rotateX(-Math.PI / 2);
  const cx = iw.reduce((a, p) => a + p[0], 0) / iw.length, cz = iw.reduce((a, p) => a + p[1], 0) / iw.length;
  const sg = new THREE.ExtrudeGeometry(new THREE.Shape(iw.map(([x, z]) => new THREE.Vector2(cx + (x - cx) * 1.1, -(cz + (z - cz) * 1.1)))), { depth: 0.1, bevelEnabled: false }); sg.rotateX(-Math.PI / 2);
  b.add(sg, col("#d8343a"), M4(0, 0.0, 0));
  b.add(ig, col("#7cc058"), M4(0, 0.02, 0));
  for (const [fx, fz] of [[-3.9, -3.9], [-1.5, -2.2]]) b.add(rod(V(fx, 0.2, fz), V(fx, 1.5, fz), 0.03, 0.03, 4), col("#e8e0cc"));
  // little firs on the island, the other islands and the mainland
  const I = SPOT.ISLE_MAP;
  for (let i = 0; i < 22; i++) { const x = -5.0 + r() * 5.8, z = -4.9 + r() * 4.4; if (!inPoly(iw, x, z)) continue; fir(b, x, 0.2, z, 1.0 + 0.7 * r(), 100 + i, 1); }
  for (let i = 0; i < 46; i++) { const x = 3.8 + r() * 6.2, z = -9.4 + r() * 18.4; if (x < 4.6 && z > -4) continue; fir(b, x, 0.1, z, 0.9 + 0.8 * r(), 300 + i, 2); }
  for (const [x, z, n] of [[-8.0, 1.8, 3], [-6.9, 5.8, 3], [-9, 6.6, 4], [-4.6, 6.4, 3]] as number[][]) for (let i = 0; i < n; i++) fir(b, x + (r() - 0.5) * 1.4, 0.1, z + (r() - 0.5) * 1.0, 0.8 + 0.4 * r(), 500 + i + x, 2);
  // paper sailing boats on the water
  for (const [x, z, ry] of [[-6.5, -6, 0.4], [-2.6, 5.4, -0.8], [0.8, 3.2, 1.2], [-8.6, -2.2, 2.0], [-3.8, -8.4, -0.3]] as number[][]) {
    b.add(cached("hull", () => new THREE.CylinderGeometry(0.5, 0.3, 0.22, 8, 1)), col("#8a5a34"), M4(x, 0.12, z, ry, 0, 0, [1.4, 1, 0.6]));
    b.add(cached("sail", () => new THREE.ConeGeometry(0.34, 0.9, 3)), col("#fbf4de"), M4(x, 0.68, z, ry));
  }
  b.build(group, true);
  const pk = new THREE.Group(); group.add(pk);
  peak(pk, 0.9, -4.2, 1.5, 2.3, 21, 0.0); peak(pk, 7.4, -5.2, 2.0, 3.0, 22, 0.0); peak(pk, 8.0, 3.0, 1.7, 2.4, 23, 0.0); peak(pk, -9.2, -8.4, 1.4, 1.9, 24, 0.0);
  const fUS = new Cloth("us", 0.8, 0.5), fJ = new Cloth("jack", 0.8, 0.4);
  fUS.mesh.position.set(-3.9, 1.3, -3.9); fJ.mesh.position.set(-1.5, 1.3, -2.2); group.add(fUS.mesh, fJ.mesh);
  void I;
  return { name: "map", group, tick: (t: number) => { fUS.update(t, 1, 0); fJ.update(t, 1, 1); } };
};
const inPoly = (poly: [number, number][], x: number, z: number) => {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const [xi, zi] = poly[i], [xj, zj] = poly[j]; if ((zi > z) !== (zj > z) && x < ((xj - xi) * (z - zi)) / (zj - zi) + xi) c = !c; }
  return c;
};

// ---------------------------------------------------------------------------------------------------------------------------
// the Kaiser's study
// ---------------------------------------------------------------------------------------------------------------------------
export const STUDY = { X: 7, Z0: -10, Z1: 6, H: 6.4 };
const spineTex = (seed: number) => texM("spinesP" + seed, () => ctex("spinesPT" + seed, 512, 512, (g) => {
  const r = rng(seed * 11 + 3), cols = ["#c0352e", "#2f6fb5", "#3a8a4e", "#e0a030", "#7a4aa0", "#e8d4a6", "#d86a2a", "#2a6a6a", "#8a4a2a"];
  g.fillStyle = "#3a2214"; g.fillRect(0, 0, 512, 512);
  for (let row = 0; row < 5; row++) {
    const y0 = row * 102 + 6; g.fillStyle = "#5a3420"; g.fillRect(0, y0 + 90, 512, 12);
    let x = 4; while (x < 506) { const w = 14 + r() * 22, h = 62 + r() * 26; g.fillStyle = cols[Math.floor(r() * cols.length)]; g.fillRect(x, y0 + 90 - h, w, h); g.fillStyle = "rgba(255,255,255,0.25)"; g.fillRect(x + 2, y0 + 90 - h, 3, h); g.fillStyle = "rgba(0,0,0,0.25)"; g.fillRect(x, y0 + 90 - h, 2, h); x += w + 1; }
  }
}));
const paintingTex = () => texM("paintingPig", () => ctex("paintingPigT", 512, 384, (g) => {
  g.fillStyle = "#9fd0ee"; g.fillRect(0, 0, 512, 384); g.fillStyle = "#e8f2f8"; g.beginPath(); g.ellipse(120, 70, 70, 26, 0, 0, 6.3); g.fill(); g.beginPath(); g.ellipse(360, 100, 90, 28, 0, 0, 6.3); g.fill();
  g.fillStyle = "#6a8ab8"; g.beginPath(); g.moveTo(0, 230); g.lineTo(140, 120); g.lineTo(260, 230); g.closePath(); g.fill(); g.fillStyle = "#fff"; g.beginPath(); g.moveTo(112, 148); g.lineTo(140, 120); g.lineTo(168, 148); g.closePath(); g.fill();
  g.fillStyle = "#2f8ad0"; g.fillRect(0, 230, 512, 154); g.fillStyle = "#58a84a"; g.beginPath(); g.ellipse(330, 250, 170, 40, 0, 0, 6.3); g.fill();
  for (const x of [270, 310, 350, 390]) { g.fillStyle = "#245c36"; g.beginPath(); g.moveTo(x - 16, 250); g.lineTo(x + 16, 250); g.lineTo(x, 190); g.closePath(); g.fill(); }
}));
export const buildStudy = (): SetRig => {
  const group = new THREE.Group(); group.name = "study";
  const sh = new Batch(), b = new Batch(), { X, Z0, Z1, H } = STUDY;
  const wall = texM("studyWall", () => P.wallpaperHD("study", "#b8302a", "#a02424")), panel = texM("studyPanel", () => P.panelHD("#6a3c22"));
  room(sh, -X, X, Z0, Z1, H, texM("studyFloor", () => P.planksHD()), wall, texM("studyCeil", () => P.panelHD("#5a3420")), undefined, 2);
  // wood panelling up to 2.3 m on three walls, gold rail
  rb(b, panel, -X, X, 0, 2.3, Z0, Z0 + 0.14, 0.01, 2); rb(b, panel, -X, -X + 0.14, 0, 2.3, Z0, Z1, 0.01, 2); rb(b, panel, X - 0.14, X, 0, 2.3, Z0, Z1, 0.01, 2);
  rb(b, col(GOLD), -X, X, 2.3, 2.42, Z0, Z0 + 0.18, 0.01); rb(b, col(GOLD), -X, -X + 0.18, 2.3, 2.42, Z0, Z1, 0.01);
  for (let z = Z0 + 1.8; z < Z1; z += 3.2) rb(b, woodM("#4a2c1a"), -X, X, H - 0.36, H, z, z + 0.3, 0.03, 2);
  // bookshelves: back wall (two big cases) and the left wall
  const shelf = (x: number, z: number, ry: number, w: number, k: number) => {
    const m = M4(x, 0, z, ry), add = (g: THREE.BufferGeometry, mt: THREE.Material, lm: THREE.Matrix4) => b.add(g, mt, m.clone().multiply(lm));
    add(rbox(w + 0.3, 5.2, 0.5, 0.03), woodM("#4a2c1a"), M4(0, 2.6, -0.1)); add(new THREE.PlaneGeometry(w, 4.9), spineTex(k), M4(0, 2.6, 0.18));
  };
  shelf(-4.4, Z0 + 0.3, 0, 3.2, 3); shelf(4.4, Z0 + 0.3, 0, 3.2, 4);
  for (let i = 0; i < 3; i++) shelf(-X + 0.3, -8 + i * 3.7, Math.PI / 2, 3.4, 6 + i);
  // a big framed painting of the island on the back wall between the cases, a gilded frame
  b.add(rbox(3.3, 2.4, 0.12, 0.04), shiny(GOLD, 60), M4(0, 3.4, Z0 + 0.1)); b.add(new THREE.PlaneGeometry(2.9, 2.04), paintingTex(), M4(0, 3.4, Z0 + 0.18));
  // the tall sunny windows in the right wall: warm glass + curtains (the wall is a shell, the window key comes through a real opening in the shadow caster below)
  for (const z of [-7.2, -2.2, 2.8]) {
    b.add(new THREE.PlaneGeometry(2.0, 3.6), glow("#cfe8ff", 1.55), M4(X - 0.05, 3.0, z, -Math.PI / 2));
    rb(b, woodM("#e8dcc0"), X - 0.2, X - 0.04, 1.1, 4.9, z - 1.15, z - 1.0, 0.02); rb(b, woodM("#e8dcc0"), X - 0.2, X - 0.04, 1.1, 4.9, z + 1.0, z + 1.15, 0.02);
    rb(b, woodM("#e8dcc0"), X - 0.2, X - 0.04, 2.9, 3.05, z - 1.0, z + 1.0, 0.01);
    for (const sd of [-1, 1]) rb(b, col("#a02428"), X - 0.5, X - 0.3, 0.2, 5.3, z + sd * 1.5 - 0.35, z + sd * 1.5 + 0.35, 0.05);
    rb(b, shiny(GOLD, 60), X - 0.5, X - 0.3, 5.3, 5.4, z - 1.9, z + 1.9, 0.02);
  }
  // the rug, the desk (heavy dark wood) with the huge map, the chair, a globe, candles, an inkwell
  rb(b, texM("studyRug", () => P.carpetHD("#8a1e26", "#e0b050")), -4.6, 4.6, 0, 0.03, -8.0, 2.2, 0.005, 2);
  const D = SPOT.DESK;
  rb(b, shiny("#4a2a18", 40), D[0] - 2.5, D[0] + 2.5, 0.0, 0.9, D[2] - 1.35, D[2] + 1.35, 0.04); rb(b, shiny("#5a3420", 40), D[0] - 2.7, D[0] + 2.7, 0.9, 0.98, D[2] - 1.5, D[2] + 1.5, 0.03);
  for (const sx of [-1, 1]) rb(b, shiny("#3a2012", 40), D[0] + sx * 2.1 - 0.5, D[0] + sx * 2.1 + 0.5, 0.1, 0.8, D[2] + 1.36, D[2] + 1.4, 0.01);
  b.add(new THREE.PlaneGeometry(3.9, 2.2).rotateX(-Math.PI / 2), texM("studyMap", Q.parchmentMapHD), M4(D[0], 0.985, D[2]));
  // the chair behind the desk, a tall carved back
  rb(b, woodM("#3a2012"), D[0] - 0.55, D[0] + 0.55, 0.4, 0.5, D[2] - 2.55, D[2] - 1.75, 0.03); rb(b, woodM("#3a2012"), D[0] - 0.55, D[0] + 0.55, 0.5, 2.1, D[2] - 2.6, D[2] - 2.5, 0.03); rb(b, col("#8a1e26"), D[0] - 0.45, D[0] + 0.45, 0.8, 1.9, D[2] - 2.5, D[2] - 2.46, 0.02);
  for (const [sx, sz] of [[-0.5, -2.5], [0.5, -2.5], [-0.5, -1.8], [0.5, -1.8]]) rb(b, woodM("#3a2012"), D[0] + sx - 0.04, D[0] + sx + 0.04, 0, 0.42, D[2] + sz - 0.04, D[2] + sz + 0.04, 0.01);
  b.add(cached("globe", () => new THREE.SphereGeometry(0.62, 18, 14)), texM("globeP", () => ctex("globePT", 256, 128, (g) => { g.fillStyle = "#3a8ad8"; g.fillRect(0, 0, 256, 128); g.fillStyle = "#5aaa4a"; for (const [x, y, w, h] of [[30, 30, 60, 50], [110, 50, 50, 40], [170, 20, 70, 60], [200, 80, 40, 30]]) { g.beginPath(); g.ellipse(x + w / 2, y + h / 2, w / 2, h / 2, 0, 0, 6.3); g.fill(); } })), M4(-3.4, 1.75, -3.6));
  b.add(rod(V(-3.4, 0, -3.6), V(-3.4, 1.12, -3.6), 0.07, 0.07, 6), woodM("#3a2012")); b.add(cached("globeRing", () => new THREE.TorusGeometry(0.68, 0.03, 6, 22)), shiny(GOLD, 60), M4(-3.4, 1.75, -3.6, 0, 0, 1.2));
  for (const sx of [-1.6, 1.8]) { b.add(rod(V(D[0] + sx, 0.98, D[2] - 0.9), V(D[0] + sx, 1.4, D[2] - 0.9), 0.05, 0.05, 6), shiny(GOLD, 70)); b.add(cached("flame", () => new THREE.SphereGeometry(0.07, 6, 5)), glow("#ffd890", 2.0), M4(D[0] + sx, 1.46, D[2] - 0.9, 0, 0, 0, [0.7, 1.3, 0.7])); }
  b.add(cached("inkw", () => new THREE.CylinderGeometry(0.12, 0.14, 0.18, 10)), col("#2a2430"), M4(D[0] - 1.9, 1.07, D[2] + 0.7));
  b.add(rod(V(D[0] - 1.9, 1.14, D[2] + 0.7), V(D[0] - 1.7, 1.55, D[2] + 0.6), 0.015, 0.01, 4), col("#f6f0e0"));
  for (const z of [-5, 0]) chandelier(b, 0, H - 1.6, z, 0.9, 1.8);
  for (const [x, z] of [[-6.0, 4.6], [6.0, 4.6]]) { b.add(cached("potS", () => new THREE.CylinderGeometry(0.5, 0.36, 0.7, 10)), col("#b8502e"), M4(x, 0.35, z)); b.add(cached("shrubS", () => new THREE.SphereGeometry(0.8, 10, 8)), col("#3a8a4e"), M4(x, 1.3, z)); }
  // the seal that is stamped onto the map (shown from STAMP9)
  const sealG = new THREE.Group(), sb = new Batch();
  sb.add(quad(V(-0.45, 0, 0.45), V(0.45, 0, 0.45), V(0.45, 0, -0.45), V(-0.45, 0, -0.45)), texM("sealMat", Q.sealHD, { transparent: true, alphaTest: 0.3, side: THREE.DoubleSide }), M4(0, 0, 0));
  sb.build(sealG, false); sealG.position.set(D[0] + 0.73, 0.995, D[2] - 0.8); group.add(sealG);
  sh.build(group, false); b.build(group, true);
  const tick = (t: number, id: number) => { const f = Math.round(t * FPS); sealG.visible = id === 31 || id === 32 || id === 33 ? f >= EV.STAMP9 : false; void stampK; };
  void Cloth; void fir; void peak;
  return { name: "study", group, tick };
};
