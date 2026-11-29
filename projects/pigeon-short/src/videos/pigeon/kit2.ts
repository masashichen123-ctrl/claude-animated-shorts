// More set-building pieces for "Project Pigeon" (owner: sets), on top of setkit.ts: a room shell from four wall plates (with
// optional window holes), windows with warm / sky glow, pendant lamps, jar shelves, an executive desk, office chair, filing
// cabinet, flag, plant, a toy-missile builder, the nose-cone ogive, banker's lamp. Everything builds into a Batch.
import * as THREE from "three";
import * as P from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, lathe, V, quad, ground, woodM, shiny, Mat } from "./build";
import { brassM, steelL, steelD, goldM, chromeM } from "./mat";
import { wallPlate, surround, pane, bars, Hole, plasterM, panelM, CREAM } from "./setkit";

export const floorWood = (c = "#8a5a34") => texM("pfloor" + c, () => P.oldWoodHD(c));
export const flagM = () => texM("pflag", () => P.flagHD(), { side: THREE.DoubleSide });
export type RoomOpts = {
  X0: number; X1: number; Z0: number; Z1: number; H: number; back: Mat; left: Mat; right: Mat; front: Mat; floor: Mat; ceil: Mat;
  holes?: { back?: Hole[]; left?: Hole[]; right?: Hole[]; front?: Hole[] }; tile?: number; floorTile?: number;
};
export type Plates = { back: THREE.Matrix4; left: THREE.Matrix4; right: THREE.Matrix4; front: THREE.Matrix4;
  u: { back: (x: number) => number; left: (z: number) => number; right: (z: number) => number; front: (x: number) => number } };
/** the four walls (plates facing into the room), floor and a ceiling; returns the plate frames and world -> plate-u maps */
export const room = (b: Batch, ceilB: Batch, o: RoomOpts): Plates => {
  const { X0, X1, Z0, Z1, H } = o, t = o.tile ?? 2, h = o.holes ?? {};
  b.add(ground(X0, X1, Z0, Z1, 0, o.floorTile ?? 2), o.floor);
  ceilB.add(quad(V(X0, H, Z0), V(X1, H, Z0), V(X1, H, Z1), V(X0, H, Z1), 3, 3), o.ceil);
  const back = M4(0, 0, Z0, 0), left = M4(X0, 0, Z1, Math.PI / 2), right = M4(X1, 0, Z0, -Math.PI / 2), front = M4(0, 0, Z1, Math.PI);
  wallPlate(b, o.back, X0, X1, 0, H, h.back ?? [], 0.5, back, t);
  wallPlate(b, o.left, 0, Z1 - Z0, 0, H, h.left ?? [], 0.5, left, t);
  wallPlate(b, o.right, 0, Z1 - Z0, 0, H, h.right ?? [], 0.5, right, t);
  wallPlate(b, o.front, -X1, -X0, 0, H, h.front ?? [], 0.5, front, t);
  return { back, left, right, front, u: { back: (x) => x, left: (z) => Z1 - z, right: (z) => z - Z0, front: (x) => -x } };
};
/** a window in a plate: sill + frame surround + glow pane + mullions */
export const windowIn = (b: Batch, h: Hole, place: THREE.Matrix4, c: string, k: number, nv = 1, nh = 1, frame: Mat = col(CREAM)) => {
  surround(b, frame, h, 0.12, 0.14, place); pane(b, h, -0.28, c, k, place); bars(b, frame, h, nv, nh, 0.03, -0.1, place);
};
/** a pendant lamp: a chain, a conical metal shade and a glowing bulb */
export const pendant = (b: Batch, x: number, H: number, y: number, z: number, shade = "#2a6a5a", k = 2.6, c = "#ffe2a0") => {
  b.add(rod(V(x, H, z), V(x, y + 0.3, z), 0.015, 0.015, 4), col("#222"));
  b.add(cached("pendShade", () => new THREE.ConeGeometry(0.36, 0.26, 16, 1, true).translate(0, 0.13, 0)), col(shade, THREE.DoubleSide), M4(x, y + 0.02, z));
  b.add(cached("pendBulb", () => new THREE.SphereGeometry(0.11, 10, 8)), glow(c, k), M4(x, y - 0.02, z));
};
/** a banker's desk lamp (green shade, brass stand, glowing bulb) */
export const deskLamp = (b: Batch, x: number, y: number, z: number, ry = 0) => {
  b.add(cached("dlBase", () => new THREE.CylinderGeometry(0.1, 0.12, 0.04, 14)), brassM(), M4(x, y + 0.02, z));
  b.add(rod(V(x, y, z), V(x, y + 0.34, z), 0.018, 0.016, 6), brassM());
  b.add(cached("dlShade", () => new THREE.CylinderGeometry(0.08, 0.17, 0.14, 14, 1, true).rotateZ(Math.PI / 2).translate(0, 0, 0)), col("#1f6a4a", THREE.DoubleSide), M4(x + 0.1 * Math.cos(ry), y + 0.38, z - 0.1 * Math.sin(ry), ry, 0, 0));
  b.add(cached("dlBulb", () => new THREE.SphereGeometry(0.045, 8, 6)), glow("#ffe6a0", 2.4), M4(x + 0.1 * Math.cos(ry), y + 0.36, z - 0.1 * Math.sin(ry)));
};
/** a shelf of jars / flasks / boxes along x at height y, depth z0..z1 */
export const jarShelf = (b: Batch, x0: number, x1: number, y: number, z0: number, z1: number, seed: number, wood = woodM("#7a5230")) => {
  rb(b, wood, x0, x1, y, y + 0.05, z0, z1, 0.015);
  const r = P.rng(seed), cols = ["#e8803a", "#4aa8d8", "#7ac85a", "#d8d048", "#c8402e", "#a8e0d8"];
  for (let x = x0 + 0.2; x < x1 - 0.15; x += 0.26 + 0.14 * r()) {
    const k = Math.floor(r() * 3), c = cols[Math.floor(r() * cols.length)], zc = (z0 + z1) / 2;
    if (k === 0) { b.add(cached("jarA", () => new THREE.CylinderGeometry(0.09, 0.09, 0.26, 12)), col("#cfe8e4"), M4(x, y + 0.18, zc)); b.add(cached("jarAf", () => new THREE.CylinderGeometry(0.086, 0.086, 0.15, 12)), glow(c, 1.0), M4(x, y + 0.13, zc)); }
    else if (k === 1) { b.add(cached("flask", () => new THREE.SphereGeometry(0.11, 12, 10)), col("#d8ece8"), M4(x, y + 0.16, zc)); b.add(cached("flaskN", () => new THREE.CylinderGeometry(0.03, 0.03, 0.14, 8)), col("#d8ece8"), M4(x, y + 0.32, zc)); b.add(cached("flaskL", () => new THREE.SphereGeometry(0.09, 10, 8).scale(1, 0.6, 1)), glow(c, 1.0), M4(x, y + 0.12, zc)); }
    else rb(b, col(c), x - 0.09, x + 0.09, y + 0.05, y + 0.29, zc - 0.1, zc + 0.1, 0.02);
  }
};
/** an executive desk: a big top, two drawer pedestals, brass pulls; width w along x, depth d along z, top at ty */
export const execDesk = (b: Batch, x: number, z: number, w: number, d: number, ty = 0.95, wood = woodM("#7a3f22"), top = woodM("#8a4a28")) => {
  rb(b, top, x - w / 2, x + w / 2, ty - 0.07, ty, z - d / 2, z + d / 2, 0.03);
  for (const s of [-1, 1]) {
    rb(b, wood, x + s * (w / 2 - 0.4) - 0.36, x + s * (w / 2 - 0.4) + 0.36, 0, ty - 0.07, z - d / 2 + 0.06, z + d / 2 - 0.06, 0.03);
    for (let k = 0; k < 3; k++) { rb(b, wood, x + s * (w / 2 - 0.4) - 0.3, x + s * (w / 2 - 0.4) + 0.3, 0.12 + k * 0.26, 0.34 + k * 0.26, z + d / 2 - 0.045, z + d / 2 - 0.0, 0.015); b.add(cached("pull", () => new THREE.SphereGeometry(0.03, 8, 6)), brassM(), M4(x + s * (w / 2 - 0.4), 0.23 + k * 0.26, z + d / 2 + 0.03)); }
  }
  rb(b, wood, x - w / 2 + 0.78, x + w / 2 - 0.78, 0.3, ty - 0.07, z - d / 2 + 0.02, z - d / 2 + 0.1, 0.01);
};
export const officeChair = (b: Batch, x: number, z: number, ry = 0, c = "#c8402e", back = 1.0) => {
  const m = M4(x, 0, z, ry), put = (g: THREE.BufferGeometry, mat: Mat, lm: THREE.Matrix4) => b.add(g, mat, m.clone().multiply(lm));
  put(cached("ocStem", () => new THREE.CylinderGeometry(0.04, 0.04, 0.4, 8)), steelD(), M4(0, 0.25, 0));
  put(cached("ocBase", () => new THREE.CylinderGeometry(0.28, 0.28, 0.04, 5)), steelD(), M4(0, 0.04, 0));
  put(rbox(0.5, 0.1, 0.5, 0.04), col(c), M4(0, 0.48, 0)); put(rbox(0.48, 0.5 * back, 0.08, 0.04), col(c), M4(0, 0.78, -0.24, 0, 0, -0.12));
};
export const filingCabinet = (b: Batch, x: number, z: number, h = 1.5, w = 0.55, d = 0.6, c = "#7a8a98", open = 0, ry = 0) => {
  const m = M4(x, 0, z, ry), put = (g: THREE.BufferGeometry, mat: Mat, lm: THREE.Matrix4) => b.add(g, mat, m.clone().multiply(lm));
  put(rbox(w, h, d, 0.03), shiny(c, 40), M4(0, h / 2, 0));
  const n = Math.round(h / 0.38), dh = h / n;
  for (let k = 0; k < n; k++) {
    const y = dh * (k + 0.5), out = k === n - 1 ? open : 0;
    put(rbox(w - 0.06, dh - 0.05, 0.04, 0.015), shiny("#8a9aa8", 40), M4(0, y, d / 2 + 0.01 + out * 0.45));
    put(rbox(0.16, 0.035, 0.04, 0.012), brassM(), M4(0, y + 0.06, d / 2 + 0.05 + out * 0.45));
    put(rbox(0.12, 0.05, 0.002, 0.001), col("#f4f0dc"), M4(0, y - 0.05, d / 2 + 0.035 + out * 0.45));
  }
};
export const flagPole = (b: Batch, x: number, z: number, w = 0.75, c = "#d8a830") => {
  b.add(rod(V(x, 0, z), V(x, 2.9, z), 0.03, 0.025, 6), woodM("#5a3a22")); b.add(cached("fpBall", () => new THREE.SphereGeometry(0.05, 8, 6)), goldM(), M4(x, 2.95, z));
  const g = new THREE.PlaneGeometry(w, w * 0.62, 8, 4); const p = g.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < p.count; i++) p.setZ(i, 0.06 * Math.sin((p.getX(i) / w) * 7 + p.getY(i) * 3) * (p.getX(i) / w + 0.5));
  g.computeVertexNormals(); b.add(g, flagM(), M4(x + w / 2 + 0.03, 2.5, z)); void c;
};
export const plantPot = (b: Batch, x: number, z: number, s = 1, leaf = "#3f9a46") => {
  b.add(cached("potA", () => new THREE.CylinderGeometry(0.22, 0.16, 0.34, 12)), col("#c8704a"), M4(x, 0.17 * s, z, 0, 0, 0, [s, s, s]));
  for (let k = 0; k < 8; k++) { const a = (k / 8) * 6.283, r = 0.1 + 0.05 * (k % 2); b.add(cached("leafA", () => new THREE.SphereGeometry(0.16, 8, 6).scale(0.4, 1.6, 0.18).translate(0, 0.3, 0)), col(leaf, THREE.DoubleSide), M4(x + Math.cos(a) * r * s, 0.36 * s, z + Math.sin(a) * r * s, a, 0.5 * Math.cos(k), 0.35 * Math.sin(k), [s, s, s])); }
};
// ---------------- the nose cone (ogive) and the toy missile ----------------
/** radius of the ogive at height u (0..1 from the base to the tip) */
export const ogive = (u: number, R: number) => R * Math.pow(Math.max(0, 1 - Math.pow(u, 1.7)), 0.5);
export const noseGeo = (R: number, h: number, seg = 40) => lathe(`nose${R}_${h}`, Array.from({ length: 41 }, (_, i) => { const u = i / 40; return [ogive(u, R) + 0.0001, u * h] as [number, number]; }), seg);
/** a toy test missile along +z (nose forward), length L: white body, red nose, blue stripe, four red fins; origin at the middle */
export const toyMissile = (L = 1, bodyC = "#f4f0e6", noseC = "#d8342e", finC = "#d8342e") => {
  const g = new THREE.Group(), b = new Batch(), r = L * 0.1;
  const body = cached(`tmBody${L}`, () => new THREE.CylinderGeometry(r, r, L * 0.62, 16).rotateX(Math.PI / 2));
  b.add(body, shiny(bodyC, 60), M4(0, 0, -L * 0.1));
  b.add(cached(`tmNose${L}`, () => new THREE.LatheGeometry(Array.from({ length: 13 }, (_, i) => { const u = i / 12; return new THREE.Vector2(Math.max(0.001, r * Math.pow(1 - u ** 1.8, 0.5)), u * L * 0.3); }), 16).rotateX(Math.PI / 2)), shiny(noseC, 70), M4(0, 0, L * 0.21));
  b.add(cached(`tmStripe${L}`, () => new THREE.CylinderGeometry(r * 1.02, r * 1.02, L * 0.06, 16).rotateX(Math.PI / 2)), col("#2a62b8"), M4(0, 0, L * 0.02));
  b.add(cached(`tmNozzle${L}`, () => new THREE.CylinderGeometry(r * 0.7, r * 0.9, L * 0.08, 12).rotateX(Math.PI / 2)), steelD(), M4(0, 0, -L * 0.45));
  for (let k = 0; k < 4; k++) b.add(rbox(L * 0.02, L * 0.2, L * 0.16, 0.006), col(finC), M4(Math.sin((k * Math.PI) / 2) * (r + L * 0.07), Math.cos((k * Math.PI) / 2) * (r + L * 0.07), -L * 0.36, 0, 0, 0)
    .multiply(new THREE.Matrix4().makeRotationZ((-k * Math.PI) / 2)));
  b.build(g, true);
  return g;
};
