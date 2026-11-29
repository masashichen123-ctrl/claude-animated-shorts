// The nose-cone CUTAWAY and the bright toy SKY (owner: sets).
// CUTAWAY: an ogive-shaped section of the nose cone, cut open toward the lens like a dollhouse: a cream hull ring with an orange-red cut
//   rim, a teal back panel with three round CRT-style screens (a live scrolling toy landscape on each), brass pipes and rivets, a steel
//   floor and three little red seats; a blueprint-blue grid backdrop. Warm lamp + cool screen glow.
// SKY: a deep blue day over a toy diorama (quilted fields, a river, round toy trees, a toy factory with a red target on its roof)
//   and the toy-like test missile (no birds aboard) that banks toward the target.
import * as THREE from "three";
import * as P from "./paint";
import { ctex } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, lathe, V, quad, woodM, shiny, hillRing, SetRig } from "./build";
import { SPOT, EV, screenGlow, scrollAt, flightAt, clamp01 } from "./story";
import { brassM, steelL, steelD, goldM, dialM } from "./mat";
import { plasterM, panelM } from "./setkit";
import { toyMissile } from "./kit2";
import { live, redraw, landscape, bullseye, Live } from "./pics";

const archW = (y: number, R: number, Hh: number) => R * Math.pow(Math.max(0, 1 - Math.pow(Math.min(1, y / Hh), 1.7)), 0.5);
const archPoly = (R: number, Hh: number, y0: number, n = 36) => {
  const pts: THREE.Vector2[] = [];
  for (let i = 0; i <= n; i++) { const y = y0 + ((Hh - y0) * i) / n; pts.push(new THREE.Vector2(archW(y, R, Hh), y)); }
  for (let i = n; i >= 0; i--) { const y = y0 + ((Hh - y0) * i) / n; pts.push(new THREE.Vector2(-archW(y, R, Hh), y)); }
  return pts;
};
const gridBackdrop = () => ctex("cutBackdrop", 512, 512, (g) => {
  const gr = g.createRadialGradient(256, 200, 20, 256, 256, 420); gr.addColorStop(0, "#3a74c8"); gr.addColorStop(1, "#1a3f84"); g.fillStyle = gr; g.fillRect(0, 0, 512, 512);
  g.strokeStyle = "rgba(230,242,255,0.16)"; g.lineWidth = 2; for (let i = 0; i <= 16; i++) { g.beginPath(); g.moveTo(i * 32, 0); g.lineTo(i * 32, 512); g.moveTo(0, i * 32); g.lineTo(512, i * 32); g.stroke(); }
  g.strokeStyle = "rgba(230,242,255,0.3)"; g.lineWidth = 3; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 512); g.moveTo(0, i * 128); g.lineTo(512, i * 128); g.stroke(); }
});
type CutRig = SetRig & { scr: Live; mats: THREE.MeshBasicMaterial[] };
export const buildCutaway = (): CutRig => {
  const group = new THREE.Group(), b = new Batch(), z0 = SPOT.CUT_Z, D = 2.7, RO = 2.05, HO = 4.7, RI = 1.76, HI = 4.4, FL = 0.16;
  // backdrop: a blueprint-blue grid wall far behind, so the cut hull reads like a technical cutaway
  const bd = new THREE.MeshBasicMaterial({ map: gridBackdrop(), color: new THREE.Color(0.9, 0.9, 0.9) }); bd.userData.bloom = false; (bd.map as THREE.Texture).repeat.set(2, 2);
  const bk = new THREE.Mesh(new THREE.PlaneGeometry(26, 26), bd); bk.position.set(0, 3, z0 - 1.4); group.add(bk);
  // the hull ring: outer arch with the inner arch cut out (the floor slab is part of it)
  const sh = new THREE.Shape(archPoly(RO, HO, 0)); sh.holes.push(new THREE.Path(archPoly(RI, HI, FL)));
  const ring = new THREE.ExtrudeGeometry(sh, { depth: D, bevelEnabled: true, bevelThickness: 0.002, bevelSize: 0.002, bevelSegments: 1, curveSegments: 6 }); ring.translate(0, 0, z0);
  b.add(ring, texM("hullPaint", () => P.plasterHD("#ecd9ac")));
  const rim = new THREE.Shape(archPoly(RO + 0.02, HO + 0.02, 0)); rim.holes.push(new THREE.Path(archPoly(RI - 0.02, HI - 0.02, FL)));
  const rimG = new THREE.ExtrudeGeometry(rim, { depth: 0.1, bevelEnabled: true, bevelThickness: 0.002, bevelSize: 0.002, bevelSegments: 1, curveSegments: 6 }); rimG.translate(0, 0, z0 + D);
  b.add(rimG, col("#e8602a"));
  // inner lining ribs and the back panel (teal) with rivets
  const back = new THREE.ShapeGeometry(new THREE.Shape(archPoly(RI - 0.01, HI - 0.01, FL))); back.translate(0, 0, z0 + 0.04);
  b.add(back, panelM("#2a7480"));
  for (let k = 0; k < 4; k++) { const y = 0.9 + k * 0.9, w = archW(y, RI, HI) - 0.05; rb(b, steelD(), -w, w, y, y + 0.07, z0 + 0.04, z0 + 0.1, 0.02); for (let i = -6; i <= 6; i++) if (Math.abs(i * 0.26) < w - 0.1) b.add(cached("cutRivet", () => new THREE.SphereGeometry(0.03, 6, 5)), brassM(), M4(i * 0.26, y + 0.035, z0 + 0.11)); }
  for (const s of [-1, 1]) { b.add(rod(V(s * (RI - 0.18), FL, z0 + 0.3), V(s * (RI - 0.5), 3.4, z0 + 0.3), 0.07, 0.06, 8), brassM()); }
  // inner ribs across the ceiling arch (rings of the hull)
  for (const zz of [z0 + 0.9, z0 + 1.7]) { const rs = new THREE.Shape(archPoly(RI - 0.0, HI, FL)); rs.holes.push(new THREE.Path(archPoly(RI - 0.12, HI - 0.12, FL))); const rg = new THREE.ExtrudeGeometry(rs, { depth: 0.1, bevelEnabled: true, bevelThickness: 0.002, bevelSize: 0.002, bevelSegments: 1 }); rg.translate(0, 0, zz); b.add(rg, steelD()); }
  // floor: a steel plate with a front step
  rb(b, shiny("#8a97ab", 50), -RI, RI, FL - 0.02, FL + 0.02, z0 + 0.04, z0 + D, 0.01); rb(b, steelD(), -RI - 0.1, RI + 0.1, 0, FL, z0 + D - 0.05, z0 + D + 0.3, 0.03);
  // three round CRT-style screens: housings, bezels, live glass
  const scr = live(768, 768), mats: THREE.MeshBasicMaterial[] = [];
  for (const x of SPOT.SCR_X) {
    const sy = SPOT.SCR_Y, R = SPOT.SCR_R;
    b.add(cached("crtHouse", () => new THREE.CylinderGeometry(R + 0.07, R + 0.16, 0.2, 28).rotateX(Math.PI / 2)), steelD(), M4(x, sy, z0 + 0.12));
    b.add(cached("crtBezel", () => new THREE.TorusGeometry(R + 0.03, 0.06, 10, 36)), brassM(), M4(x, sy, z0 + 0.28));
    const m = new THREE.MeshBasicMaterial({ map: scr.tex, color: new THREE.Color(1, 1, 1) }); m.userData.bloom = false; mats.push(m);
    const gl = new THREE.Mesh(new THREE.CircleGeometry(R, 36), m); gl.position.set(x, sy, z0 + 0.285); group.add(gl);
    for (let k = 0; k < 3; k++) { b.add(cached("crtKnob", () => new THREE.CylinderGeometry(0.05, 0.05, 0.05, 10).rotateX(Math.PI / 2)), brassM(), M4(x - 0.18 + k * 0.18, sy - R - 0.2, z0 + 0.12)); }
    b.add(cached("crtDial", () => new THREE.CircleGeometry(0.1, 16)), dialM(false), M4(x, sy - R - 0.2, z0 + 0.1 + 0.02));
    // the seat: a post, a red cushion, a small backrest toward the screen; harness straps hang from the ceiling
    const sx = x - 0.4, seatY = SPOT.SEAT[1];   // each pigeon sits on a tall stool to the left of its screen and faces it
    b.add(cached("seatPost", () => new THREE.CylinderGeometry(0.06, 0.1, 0.74, 10)), steelD(), M4(sx, 0.16 + 0.37, SPOT.SEAT[2]));
    b.add(cached("seatCush", () => new THREE.CylinderGeometry(0.27, 0.27, 0.1, 18)), col("#c83a30"), M4(sx, seatY - 0.05, SPOT.SEAT[2]));
    b.add(cached("seatBase", () => new THREE.CylinderGeometry(0.22, 0.26, 0.06, 14)), steelD(), M4(sx, 0.19, SPOT.SEAT[2]));
  }
  // a hanging lamp at the apex, and a hatch outline in the ceiling
  b.add(rod(V(0, 4.1, z0 + 1.2), V(0, 3.6, z0 + 1.2), 0.015, 0.015, 4), col("#222")); b.add(cached("cutBulb", () => new THREE.SphereGeometry(0.13, 10, 8)), glow("#ffe2a0", 2.6), M4(0, 3.5, z0 + 1.2));
  b.add(cached("cutShade", () => new THREE.ConeGeometry(0.32, 0.22, 14, 1, true).translate(0, 0.11, 0)), col("#e8602a", THREE.DoubleSide), M4(0, 3.56, z0 + 1.2));
  b.build(group, true);
  return {
    name: "cutaway", group, scr, mats,
    tick: (t, id, f) => {
      const glw = id === 4 ? screenGlow(f) : 1, sc = id === 5 ? scrollAt(f) : 0;
      const lock = id === 5 && f >= EV.PECK5 ? clamp01(1 - (f - EV.PECK5) / 24) : 0;
      redraw(scr, `s${Math.round(glw * 12)}_${Math.round(sc)}_${Math.round(lock * 12)}`, (g, w, h) => { g.save(); g.beginPath(); g.rect(0, 0, w, h); g.clip(); landscape(g, w, h, sc, lock, glw); g.restore(); });
      const k = 0.1 + 0.9 * glw; for (const m of mats) m.color.setRGB(k * 1.05, k * 1.1, k * 1.0);
      void t;
    },
  };
};

// ---------------- the bright sky and the toy diorama ----------------
const TGT = SPOT.TGT;
/** the quilted ground: world x in [-90, 90], z in [-110, 70]; fields in patches, a winding river, the target's lot */
const GX0 = -90, GX1 = 90, GZ0 = -110, GZ1 = 70;
const quilt = () => ctex("toyQuilt", 1024, 1024, (g, r) => {
  const W = 1024, sx = (x: number) => ((x - GX0) / (GX1 - GX0)) * W, sz = (z: number) => ((z - GZ0) / (GZ1 - GZ0)) * W;
  g.fillStyle = "#5fb04a"; g.fillRect(0, 0, W, W);
  const cols = ["#78c050", "#a8c84a", "#4f9e44", "#e0c458", "#8ccc58", "#d6b050", "#5aa84c"];
  for (let i = 0; i < 17; i++) for (let j = 0; j < 17; j++) {
    const x = (i * W) / 17, y = (j * W) / 17, c = cols[Math.floor(r() * cols.length)];
    g.fillStyle = c; g.fillRect(x + 2, y + 2, W / 17 - 4, W / 17 - 4);
    g.strokeStyle = "rgba(60,90,30,0.22)"; g.lineWidth = 2; const horiz = r() < 0.5;
    for (let k = 0; k < 9; k++) { g.beginPath(); if (horiz) { g.moveTo(x + 2, y + 6 + k * 6.4); g.lineTo(x + W / 17 - 2, y + 6 + k * 6.4); } else { g.moveTo(x + 6 + k * 6.4, y + 2); g.lineTo(x + 6 + k * 6.4, y + W / 17 - 2); } g.stroke(); }
  }
  // the river: a wide blue ribbon passing the target lot
  g.strokeStyle = "#2f7fd0"; g.lineWidth = 46; g.lineCap = "round"; g.beginPath();
  g.moveTo(sx(-60), sz(70)); g.bezierCurveTo(sx(-40), sz(20), sx(10), sz(0), sx(-10), sz(-30)); g.bezierCurveTo(sx(-30), sz(-60), sx(30), sz(-80), sx(20), sz(-120)); g.stroke();
  g.strokeStyle = "#9ad4ff"; g.lineWidth = 12; g.beginPath(); g.moveTo(sx(-60), sz(70)); g.bezierCurveTo(sx(-40), sz(20), sx(10), sz(0), sx(-10), sz(-30)); g.bezierCurveTo(sx(-30), sz(-60), sx(30), sz(-80), sx(20), sz(-120)); g.stroke();
  // the target lot: a pale paved square, with a road
  g.fillStyle = "#cfc9b8"; g.fillRect(sx(TGT[0]) - 55, sz(TGT[2]) - 50, 110, 100);
  g.strokeStyle = "#8a8678"; g.lineWidth = 16; g.beginPath(); g.moveTo(sx(TGT[0]), sz(TGT[2]) + 50); g.bezierCurveTo(sx(TGT[0]), sz(TGT[2]) + 140, sx(TGT[0] + 30), sz(TGT[2]) + 200, sx(TGT[0] + 60), sz(70)); g.stroke();
});
type SkyRig = SetRig & { toy: THREE.Group };
export const buildSky = (): SkyRig => {
  const group = new THREE.Group(), b = new Batch();
  const gm = texM("toyQuiltM", () => quilt()); gm.userData.inkId = 1100;
  b.add(quad(V(GX0, 0, GZ1), V(GX1, 0, GZ1), V(GX1, 0, GZ0), V(GX0, 0, GZ0), 1, 1), gm);
  hillRing(b, 0, -20, 330, 14, 34, 5, "#7fae86");
  // toy trees (lollipops) and haystack-like round bushes scattered on the quilt
  const r = P.rng(8);
  for (let i = 0; i < 90; i++) {
    const x = -70 + 140 * r(), z = -100 + 160 * r(); if (Math.hypot(x - TGT[0], z - TGT[2]) < 10) continue;
    const s = 0.8 + 0.9 * r();
    b.add(rod(V(x, 0, z), V(x, 1.6 * s, z), 0.14 * s, 0.14 * s, 6), col("#8a5a34")); b.add(cached("toyTree", () => new THREE.SphereGeometry(1, 10, 8)), col(["#3f9a46", "#56ae4c", "#2f8a44"][i % 3]), M4(x, 2.1 * s, z, 0, 0, 0, [1.1 * s, 1.1 * s, 1.1 * s]));
  }
  // the toy factory with the red target on its roof
  const fx = TGT[0], fz = TGT[2];
  rb(b, col("#f0d8a0"), fx - 2.6, fx + 2.6, 0, 2.2, fz - 1.8, fz + 1.8, 0.1); rb(b, col("#c8402e"), fx - 2.7, fx + 2.7, 2.2, 2.42, fz - 1.9, fz + 1.9, 0.05);
  for (let k = 0; k < 3; k++) rb(b, col("#c8402e"), fx - 2.6 + k * 1.75, fx - 1.0 + k * 1.75, 2.42, 3.2, fz - 1.8, fz + 1.8, 0.03);
  b.add(cached("factoryStack", () => new THREE.CylinderGeometry(0.34, 0.4, 2.8, 12)), col("#e8e0d0"), M4(fx + 1.9, 3.5, fz - 0.9)); b.add(cached("factoryStripe", () => new THREE.CylinderGeometry(0.36, 0.36, 0.38, 12)), col("#d8342e"), M4(fx + 1.9, 4.2, fz - 0.9));
  for (let k = 0; k < 4; k++) rb(b, col("#4a3a40"), fx - 2.2 + k * 1.2, fx - 1.5 + k * 1.2, 0.5, 1.5, fz + 1.8, fz + 1.86, 0.01);
  const roof = new THREE.Mesh(new THREE.CircleGeometry(1.1, 32).rotateX(-Math.PI / 2), texM("roofTarget", () => ctex("roofTargetTex", 256, 256, (g) => { g.fillStyle = "#ffffff"; g.fillRect(0, 0, 256, 256); bullseye(g, 128, 128, 126); }))); roof.position.set(fx - 0.9, 3.36, fz + 0.2); group.add(roof);
  const hide = new THREE.Mesh(new THREE.CircleGeometry(1.1, 32).rotateX(-Math.PI / 2), col("#d8342e")); hide.visible = false;
  b.build(group, true);
  // the toy test missile (no birds aboard)
  const toy = new THREE.Group(), tm = toyMissile(3.4); toy.add(tm); group.add(toy);
  return {
    name: "sky", group, toy,
    tick: (t, id, f) => {
      const fl = flightAt(f), nx = flightAt(f + 2).p;
      toy.position.set(...fl.p);
      const dx = nx[0] - fl.p[0], dy = nx[1] - fl.p[1], dz = nx[2] - fl.p[2];
      toy.rotation.order = "YXZ"; toy.rotation.set(Math.atan2(-dy, Math.hypot(dx, dz)), fl.yaw, -fl.bank);
      toy.visible = id === 5; void t;
    },
  };
};
void plasterM; void rbox; void lathe; void woodM; void goldM; void steelL; void EV;
