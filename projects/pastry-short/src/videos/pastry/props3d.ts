// 3D props of "The Pastry War" (owner: sets): cloth flags (waving), a wooden three-master (hull, masts, braced square sails, gun ports, tricolours),
// a field / ship cannon (barrel on a pivot), a rowboat with oars, flag poles, barrels and crates, and the pastries: croissants, eclairs, cream
// puffs, tarts, mille-feuilles, a silver tray, Remontel's big cream cake with its candle, the checked bistro table. Also the giant bill (a
// parchment ribbon that unrolls), gold coins and the hand stamp. Builders add to a Batch (merged per material) in the caller's local frame, or
// return an animated THREE.Group.
import * as THREE from "three";
import * as Q from "./paint2";
import { Batch, M4, rbox, rb, col, texM, glow, lam, rod, cached, lathe, V, slab, uvFrom, unlit, shiny, woodM, tri, UP } from "./build";

// ---------------------------------------------------------------------------------------------------------------------------
// materials
// ---------------------------------------------------------------------------------------------------------------------------
export const IRON = "#2c2e38";
export const ironM = () => col(IRON);
export type FlagKind = "fr" | "mx" | "uk";
export const flagMat = (kind: FlagKind) => unlit("flag_" + kind, kind === "fr" ? Q.frFlagHD : kind === "mx" ? Q.mxFlagHD : Q.jackHD);
export const sailM = () => texM("sailHD", Q.sailHD, { side: THREE.DoubleSide });
export const deckM = () => texM("deckHD", Q.deckHD);
export const hullM = () => texM("shipHullHD2", Q.shipHullHD);

// ---------------------------------------------------------------------------------------------------------------------------
// flags
// ---------------------------------------------------------------------------------------------------------------------------
/** a flag cloth hung from its left edge (the pole); update(t, amp) waves it */
export class Cloth {
  mesh: THREE.Mesh; w: number; h: number; private base: Float32Array;
  constructor(public kind: FlagKind, w: number, h: number) {
    this.w = w; this.h = h;
    const g = new THREE.PlaneGeometry(w, h, 16, 8).translate(w / 2, 0, 0);
    this.base = (g.attributes.position.array as Float32Array).slice();
    this.mesh = new THREE.Mesh(g, flagMat(kind));
    this.mesh.castShadow = false; this.mesh.frustumCulled = false;
  }
  update(t: number, amp = 1, ph = 0) {
    const p = this.mesh.geometry.attributes.position as THREE.BufferAttribute, w = this.w, h = this.h;
    for (let i = 0; i < p.count; i++) {
      const x = this.base[i * 3], y = this.base[i * 3 + 1], u = x / w;
      const wave = Math.sin(u * 7.5 - t * 8.5 + ph) * 0.2 * u * amp * h + Math.sin(u * 3.1 - t * 5.2 + ph * 1.7 + y * 2) * 0.07 * u * amp * h;
      p.setXYZ(i, x - 0.08 * u * u * amp * w * Math.abs(Math.sin(t * 3 + ph)), y - 0.06 * u * u * h * (1 + 0.3 * amp), wave);
    }
    p.needsUpdate = true;
    this.mesh.geometry.computeVertexNormals();
  }
}
/** a pole with a gold ball; returns the top point so the caller can hang a Cloth there */
export const pole = (b: Batch, x: number, y: number, z: number, h: number, c = "#e8e0cc") => {
  b.add(rod(V(x, y, z), V(x, y + h, z), 0.07, 0.05, 6), col(c));
  b.add(cached("polebal", () => new THREE.SphereGeometry(0.13, 10, 8)), shiny("#e8c040", 80), M4(x, y + h + 0.1, z));
  return V(x, y + h - 0.35, z);
};

// ---------------------------------------------------------------------------------------------------------------------------
// camp props
// ---------------------------------------------------------------------------------------------------------------------------
/** a wooden barrel (bulged lathe, two dark hoops) */
export const barrel = (b: Batch, x: number, y: number, z: number, s = 1, c = "#9a6a3c") => {
  b.add(lathe("barrel", [[0.0, 0], [0.4, 0], [0.5, 0.35], [0.52, 0.6], [0.5, 0.85], [0.4, 1.0], [0, 1.0]], 14), col(c), M4(x, y, z, 0, 0, 0, [s, s, s]));
  for (const hy of [0.22, 0.78]) b.add(lathe("hoop", [[0.45, hy - 0.05], [0.53, hy - 0.04], [0.53, hy + 0.04], [0.45, hy + 0.05]], 14), col("#3a3038"), M4(x, y, z, 0, 0, 0, [s, s, s]));
};
/** a crate placed at (x, y, z) yawed ry */
export const crateAt = (b: Batch, x: number, y: number, z: number, w = 1, h = 0.8, d = 0.8, ry = 0, c = "#b98a52") => {
  b.add(rbox(w, h, d, 0.05), col(c), M4(x, y + h / 2, z, ry));
  b.add(rbox(w + 0.02, 0.08, d + 0.02, 0.02), col("#6a4426"), M4(x, y + h * 0.25, z, ry));
  b.add(rbox(w + 0.02, 0.08, d + 0.02, 0.02), col("#6a4426"), M4(x, y + h * 0.78, z, ry));
};
/** cannonball pyramid */
export const balls = (b: Batch, x: number, y: number, z: number, s = 1) => {
  const pos: [number, number, number][] = [[0, 0, 0], [0.34, 0, 0], [-0.34, 0, 0], [0.17, 0, 0.3], [-0.17, 0, 0.3], [0.17, 0, -0.3], [-0.17, 0, -0.3], [0, 0.27, 0.1], [0, 0.27, -0.1]];
  for (const [px, py, pz] of pos) b.add(cached("ball", () => new THREE.SphereGeometry(0.16, 10, 8)), col("#26262e"), M4(x + px * s, y + 0.16 + py * s, z + pz * s, 0, 0, 0, [s, s, s]));
};
/** a field cannon facing +x (rotate the returned group's y): carriage + two spoked wheels (static), barrel on a pivot (returned) */
export const cannon = (parent: THREE.Object3D, scale = 1) => {
  const root = new THREE.Group(), body = new Batch(), barrelB = new Batch();
  const wood = woodM("#a8743c"), dark = ironM();
  for (const sz of [-0.34, 0.34]) rb(body, wood, -0.9, 0.5, 0.45, 0.78, sz - 0.07, sz + 0.07, 0.03, 1.2);
  rb(body, wood, -1.3, -0.7, 0.2, 0.34, -0.05, 0.05, 0.02);
  rb(body, wood, -0.2, -0.0, 0.4, 0.5, -0.4, 0.4, 0.02);
  for (const sz of [-0.62, 0.62]) {
    body.add(cached("cwheel", () => new THREE.TorusGeometry(0.62, 0.075, 6, 22)), wood, M4(0, 0.62, sz));
    body.add(cached("chub", () => new THREE.CylinderGeometry(0.12, 0.12, 0.18, 8).rotateX(Math.PI / 2)), dark, M4(0, 0.62, sz));
    for (let k = 0; k < 6; k++) { const a = (k / 6) * 3.14159; body.add(rod(V(Math.cos(a) * 0.58, 0.62 + Math.sin(a) * 0.58, sz), V(-Math.cos(a) * 0.58, 0.62 - Math.sin(a) * 0.58, sz), 0.035, 0.035, 4), wood); }
  }
  body.build(root, true);
  const pivot = new THREE.Group(); pivot.position.set(0, 0.92, 0);
  barrelB.add(lathe("cbarrel", [[0.0, -0.7], [0.26, -0.7], [0.3, -0.5], [0.28, 0.2], [0.22, 1.5], [0.27, 1.62], [0.27, 1.75], [0.19, 1.76], [0.0, 1.76]], 16).clone().rotateZ(-Math.PI / 2), ironM(), M4(0, 0, 0));
  barrelB.add(cached("cknob", () => new THREE.SphereGeometry(0.12, 8, 6)), ironM(), M4(-0.78, 0, 0));
  barrelB.add(cached("cmuz", () => new THREE.CircleGeometry(0.13, 10).rotateY(Math.PI / 2)), col("#0a0a10"), M4(1.77, 0, 0));
  barrelB.build(pivot, true);
  root.add(pivot);
  root.scale.setScalar(scale);
  parent.add(root);
  return { root, pivot };
};

// ---------------------------------------------------------------------------------------------------------------------------
// ships and boats
// ---------------------------------------------------------------------------------------------------------------------------
/** half-beam of the warship hull at x (planform interpolation) */
const HULL: [number, number][] = [[7.9, 0], [7.2, 0.9], [5.8, 1.7], [3.0, 2.2], [-2.0, 2.35], [-5.6, 2.1], [-7.4, 1.4], [-7.9, 0.5]];
export const hullHalf = (x: number) => {
  for (let i = 0; i < HULL.length - 1; i++) { const [x1, z1] = HULL[i], [x2, z2] = HULL[i + 1]; if (x <= x1 && x >= x2) return z1 + ((z2 - z1) * (x - x1)) / (x2 - x1); }
  return 0.4;
};
export const DECK_Y = 2.8;
/** the wooden three-master (bow +x, waterline y = 0, deck at DECK_Y = 2.8): returns the group with its flags for waving */
export const warship = (parent: THREE.Object3D) => {
  const root = new THREE.Group(), b = new Batch(), cloths: Cloth[] = [];
  const half = HULL.map(([x, z]) => [x, z] as [number, number]);
  const pts: [number, number][] = [...half, ...half.slice().reverse().map(([x, z]) => [x, -z] as [number, number])];
  const hullG = slab(pts, -1.0, 3.9, 0.12);
  uvFrom(hullG, (x, y) => [x * 0.125, (y + 1.0) / 3.9]);
  b.add(hullG, hullM());
  const inset = pts.map(([x, z]) => [x * 0.93, z * 0.9] as [number, number]);
  b.add(uvFrom(slab(inset, DECK_Y - 0.08, 0.1, 0.01), (x, _y, z) => [x * 0.3, z * 0.3]), deckM());
  for (let i = 0; i < pts.length; i++) {
    const a = pts[i], c = pts[(i + 1) % pts.length], A = V(a[0] * 0.97, DECK_Y + 0.45, a[1] * 0.97), B = V(c[0] * 0.97, DECK_Y + 0.45, c[1] * 0.97);
    if (A.distanceTo(B) < 0.05) continue;
    b.add(rod(A, B, 0.34, 0.34, 4), col("#2a2430"));
    b.add(rod(A.clone().setY(DECK_Y + 0.9), B.clone().setY(DECK_Y + 0.9), 0.1, 0.1, 5), col("#f4ecd8"));
  }
  // gun barrels poking out of the ports (x = 0.88 + 2k, y ~ 1.0)
  for (let k = -3; k <= 3; k++) {
    const x = 0.88 + 2 * k; if (Math.abs(x) > 5.6) continue;
    for (const sd of [-1, 1]) b.add(cached("shipGun", () => new THREE.CylinderGeometry(0.13, 0.17, 0.75, 8).rotateX(Math.PI / 2)), ironM(), M4(x, 1.02, sd * (hullHalf(x) + 0.12)));
  }
  // masts, yards, sails
  const masts: [number, number, number][] = [[3.4, 11.5, 1.0], [-0.8, 14.0, 1.0], [-4.6, 9.5, 0.9]];
  for (const [mx, mh] of masts) {
    b.add(rod(V(mx, DECK_Y, 0), V(mx, DECK_Y + mh, 0), 0.2, 0.1, 8), woodM("#6a4a2e"));
    b.add(cached("maststop", () => new THREE.CylinderGeometry(0.32, 0.32, 0.18, 8)), woodM("#4a3220"), M4(mx, DECK_Y + mh * 0.62, 0));
  }
  const sb = new Batch();
  const sail = (mx: number, y: number, w: number, h: number, yaw: number) => {
    sb.add(rod(V(mx, y + h * 0.5, -w / 2), V(mx, y + h * 0.5, w / 2), 0.07, 0.07, 5), woodM("#4a3220"), M4(0, 0, 0));
    const g = new THREE.PlaneGeometry(w, h, 8, 4), p = g.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < p.count; i++) { const u = p.getX(i) / w + 0.5, v = p.getY(i) / h + 0.5; p.setZ(i, 0.55 * Math.sin(Math.PI * u) * (0.35 + 0.65 * Math.sin(Math.PI * v))); }
    g.computeVertexNormals();
    sb.add(uvFrom(g, (x, y) => [x / 3 + 0.5, y / 3 + 0.5]), sailM(), M4(mx + 0.12, y, 0, yaw + Math.PI / 2));
  };
  const ya = 0.62;
  sail(-0.8, DECK_Y + 2.2, 5.6, 3.6, ya); sail(-0.8, DECK_Y + 6.0, 4.6, 3.4, ya); sail(-0.8, DECK_Y + 9.4, 3.4, 3.0, ya); sail(-0.8, DECK_Y + 12.2, 2.2, 2.0, ya);
  sail(3.4, DECK_Y + 2.0, 4.6, 3.2, ya); sail(3.4, DECK_Y + 5.4, 3.8, 3.0, ya); sail(3.4, DECK_Y + 8.4, 2.8, 2.6, ya);
  sail(-4.6, DECK_Y + 2.0, 3.6, 2.8, ya); sail(-4.6, DECK_Y + 5.0, 2.8, 2.4, ya);
  // bowsprit, jibs, rigging
  b.add(rod(V(7.6, DECK_Y + 0.2, 0), V(11.4, DECK_Y + 2.0, 0), 0.14, 0.08, 6), woodM("#5a3e26"));
  b.add(tri(V(7.4, DECK_Y + 6.8, 0), V(11.2, DECK_Y + 2.2, 0.0), V(7.8, DECK_Y + 2.6, 0.0)), sailM(), M4(0, 0, 0));
  b.add(tri(V(3.6, DECK_Y + 10.6, 0), V(7.0, DECK_Y + 6.4, 0.0), V(3.9, DECK_Y + 3.0, 0.0)), sailM(), M4(0, 0, 0));
  for (const sd of [-1, 1]) {
    for (const [mx, mh] of masts) for (const dx of [-0.6, 0.6]) b.add(rod(V(mx, DECK_Y + mh * 0.62, 0), V(mx + dx, DECK_Y + 0.9, sd * (hullHalf(mx + dx) - 0.15)), 0.025, 0.025, 3), col("#3a2c24"));
  }
  b.add(rod(V(3.4, DECK_Y + 11.5, 0), V(11.2, DECK_Y + 2.1, 0), 0.025, 0.025, 3), col("#3a2c24"));
  b.add(rod(V(-0.8, DECK_Y + 14.0, 0), V(-7.2, DECK_Y + 2.0, 0), 0.025, 0.025, 3), col("#3a2c24"));
  // stern cabin with glowing windows and a gold rail
  rb(b, col("#ecdcb8"), -7.2, -4.9, DECK_Y, DECK_Y + 1.6, -1.5, 1.5, 0.08);
  rb(b, col("#6a3a28"), -7.3, -4.8, DECK_Y + 1.55, DECK_Y + 1.78, -1.6, 1.6, 0.05);
  for (const z of [-0.8, 0, 0.8]) b.add(new THREE.PlaneGeometry(0.5, 0.55), glow("#ffe9a8", 1.1), M4(-7.22, DECK_Y + 0.9, z, -Math.PI / 2));
  b.add(rod(V(-7.1, DECK_Y + 1.7, 0), V(-7.1, DECK_Y + 5.2, 0), 0.07, 0.05, 5), col("#e8e0cc"));
  b.add(rod(V(-0.8, DECK_Y + 14.0, 0), V(-0.8, DECK_Y + 15.9, 0), 0.05, 0.04, 4), col("#e8e0cc"));
  b.build(root, true);
  const sailG = new THREE.Group(); sb.build(sailG, true); root.add(sailG);
  // the tricolours: stern staff, main masthead, bowsprit pennant
  const stern = new Cloth("fr", 2.9, 1.9); stern.mesh.position.set(-7.1, DECK_Y + 4.3, 0); root.add(stern.mesh); cloths.push(stern);
  const top = new Cloth("fr", 3.0, 2.0); top.mesh.position.set(-0.8, DECK_Y + 14.9, 0); root.add(top.mesh); cloths.push(top);
  const fore = new Cloth("fr", 1.8, 1.2); fore.mesh.position.set(3.4, DECK_Y + 12.4, 0); root.add(fore.mesh); cloths.push(fore);
  parent.add(root);
  return { root, cloths, sailG };
};
/** a rowboat (bow +x): planked hull, inner floor, three thwarts, two oars on pivots (returned for rowing animation) */
export const rowboat = (parent: THREE.Object3D, c = "#8a5a34") => {
  const root = new THREE.Group(), b = new Batch();
  const pts: [number, number][] = [[2.4, 0], [1.9, 0.62], [0.6, 0.86], [-1.4, 0.8], [-2.1, 0.5], [-2.2, 0], [-2.1, -0.5], [-1.4, -0.8], [0.6, -0.86], [1.9, -0.62]];
  b.add(slab(pts, 0.0, 0.62, 0.06), col(c));
  b.add(slab(pts.map(([x, z]) => [x * 0.9, z * 0.84] as [number, number]), 0.5, 0.08, 0.01), col("#d2a56a"));
  for (const x of [1.1, -0.2, -1.2]) rb(b, col("#b98a52"), x - 0.14, x + 0.14, 0.38, 0.5, -0.78, 0.78, 0.03);
  b.add(rod(V(2.3, 0.62, 0), V(2.6, 0.8, 0), 0.05, 0.05, 4), col("#d9c9a6"));
  b.build(root, true);
  const oars: THREE.Group[] = [];
  for (const sd of [-1, 1]) {
    const og = new THREE.Group(), ob = new Batch();
    ob.add(rod(V(-1.0, 0, 0), V(1.8, 0, 0), 0.05, 0.04, 5), col("#d6b680"));
    ob.add(rbox(0.7, 0.04, 0.22, 0.02), col("#b08850"), M4(2.1, 0, 0));
    ob.build(og, false);
    og.position.set(-0.2, 0.74, sd * 0.84); og.rotation.set(0, sd * 1.15, 0.12 * sd);
    root.add(og); oars.push(og);
  }
  parent.add(root);
  return { root, oars };
};

// ---------------------------------------------------------------------------------------------------------------------------
// the pastries (design units: metres; a croissant is ~0.32 m long)
// ---------------------------------------------------------------------------------------------------------------------------
const DOUGH = ["#dc9a40", "#c97a2c"], CREAM = "#fffaf0";
/** a croissant lying on a surface at (x, y, z), yawed ry, scale s: a crescent of nine tapering golden-brown segments */
export const croissant = (b: Batch, x: number, y: number, z: number, ry = 0, s = 1) => {
  const N = 9, Rc = 0.13 * s, base = M4(x, y, z, ry), sph = cached("crSeg", () => new THREE.SphereGeometry(1, 14, 10));
  for (let i = 0; i < N; i++) {
    const t = i / (N - 1), a = (t - 0.5) * 2.5, r = s * (0.02 + 0.055 * Math.sin(Math.PI * t) ** 0.85), len = Rc * 2.5 / (N - 1);
    const px = Rc * Math.sin(a), pz = -Rc * Math.cos(a) + Rc * 0.55;
    b.add(sph, col(DOUGH[i % 2]), base.clone().multiply(M4(px, r * 0.9, pz, -a, 0, 0, [len * 0.95, r, r * 1.05])));
  }
  b.add(sph, col("#e8b862"), base.clone().multiply(M4(0, 0.078 * s, -Rc * 0.45, 0, 0, 0, [0.05 * s, 0.012 * s, 0.05 * s])));
};
/** an eclair: golden dough, a chocolate glaze on top, a cream seam */
export const eclair = (b: Batch, x: number, y: number, z: number, ry = 0, s = 1) => {
  const base = M4(x, y, z, ry);
  b.add(rbox(0.34 * s, 0.07 * s, 0.1 * s, 0.032 * s), col("#e2a85a"), base.clone().multiply(M4(0, 0.035 * s, 0)));
  b.add(rbox(0.346 * s, 0.012 * s, 0.104 * s, 0.005 * s), col(CREAM), base.clone().multiply(M4(0, 0.04 * s, 0)));
  b.add(rbox(0.32 * s, 0.026 * s, 0.092 * s, 0.012 * s), col("#4a2616"), base.clone().multiply(M4(0, 0.082 * s, 0)));
  for (let k = -2; k <= 2; k++) b.add(rbox(0.018 * s, 0.006 * s, 0.07 * s, 0.002 * s), col("#fff1d4"), base.clone().multiply(M4(k * 0.055 * s, 0.098 * s, 0, 0.35)));
};
/** a choux cream puff: a golden bun, a swirl of whipped cream, a red cherry */
export const puff = (b: Batch, x: number, y: number, z: number, s = 1, cherry = true) => {
  const base = M4(x, y, z, 0, 0, 0, [s, s, s]);
  b.add(cached("puffBun", () => new THREE.SphereGeometry(0.1, 16, 12)), col("#dc9c4a"), base.clone().multiply(M4(0, 0.07, 0, 0, 0, 0, [1.08, 0.76, 1.08])));
  b.add(lathe("swirl", [[0, 0], [0.09, 0], [0.092, 0.014], [0.072, 0.03], [0.08, 0.046], [0.058, 0.06], [0.062, 0.076], [0.038, 0.09], [0.034, 0.106], [0.014, 0.124], [0, 0.142]], 14), col(CREAM), base.clone().multiply(M4(0, 0.1, 0)));
  if (cherry) b.add(cached("cherry", () => new THREE.SphereGeometry(0.026, 10, 8)), shiny("#d6283a", 80), base.clone().multiply(M4(0, 0.255, 0)));
};
/** a mille-feuille slice: layered pastry and cream under a pink glaze with chocolate stripes */
export const millefeuille = (b: Batch, x: number, y: number, z: number, ry = 0, s = 1) => {
  const base = M4(x, y, z, ry);
  for (let k = 0; k < 3; k++) b.add(rbox(0.22 * s, 0.017 * s, 0.1 * s, 0.006 * s), col("#e6bc66"), base.clone().multiply(M4(0, (0.01 + k * 0.045) * s, 0)));
  for (let k = 0; k < 2; k++) b.add(rbox(0.226 * s, 0.026 * s, 0.104 * s, 0.01 * s), col(CREAM), base.clone().multiply(M4(0, (0.033 + k * 0.045) * s, 0)));
  b.add(rbox(0.22 * s, 0.014 * s, 0.1 * s, 0.005 * s), col("#f4a8bc"), base.clone().multiply(M4(0, 0.114 * s, 0)));
  for (let k = -1; k <= 1; k++) b.add(rbox(0.2 * s, 0.006 * s, 0.01 * s, 0.002 * s), col("#5a2e1c"), base.clone().multiply(M4(0, 0.123 * s, k * 0.03 * s)));
};
/** a fruit tart: a fluted golden shell, cream, three strawberries */
export const tart = (b: Batch, x: number, y: number, z: number, s = 1) => {
  const base = M4(x, y, z, 0, 0, 0, [s, s, s]);
  b.add(lathe("tartShell", [[0, 0], [0.095, 0], [0.11, 0.035], [0.1, 0.04], [0, 0.04]], 16), col("#dca04c"), base);
  b.add(lathe("tartCream", [[0, 0.03], [0.088, 0.03], [0.09, 0.05], [0.04, 0.06], [0, 0.064]], 16), col(CREAM), base);
  for (let k = 0; k < 5; k++) { const a = (k / 5) * 6.28; b.add(cached("berry", () => new THREE.SphereGeometry(0.03, 10, 8)), shiny("#d9253a", 70), base.clone().multiply(M4(Math.cos(a) * 0.052, 0.082, Math.sin(a) * 0.052, 0, 0, 0, [1, 1.15, 1]))); }
  b.add(cached("berry", () => new THREE.SphereGeometry(0.03, 10, 8)), shiny("#d9253a", 70), base.clone().multiply(M4(0, 0.1, 0, 0, 0, 0, [1, 1.15, 1])));
};
/** a silver round tray with a lace doily */
export const tray = (b: Batch, x: number, y: number, z: number, r = 0.5) => {
  const k = r / 0.5, base = M4(x, y, z, 0, 0, 0, [k, k, k]);
  b.add(lathe("trayLathe", [[0, 0], [0.44, 0], [0.5, 0.025], [0.52, 0.055], [0.5, 0.058], [0.46, 0.036], [0, 0.034]], 28), shiny("#d9dde8", 90), base);
  b.add(cached("doily", () => new THREE.CylinderGeometry(0.4, 0.4, 0.004, 26)), col("#fbf6ea"), base.clone().multiply(M4(0, 0.038, 0)));
};
/** the bistro table: iron pedestal, a round top with a checked cloth hanging down; y = 0 at the floor, top at 0.8 */
export const bistroTable = (b: Batch, x: number, z: number, R = 0.9) => {
  b.add(lathe("bistroFoot", [[0, 0], [0.34, 0], [0.36, 0.03], [0.1, 0.08], [0.05, 0.14], [0.05, 0.7], [0, 0.72]], 18), ironM(), M4(x, 0, z));
  b.add(cached("clothTop" + R, () => new THREE.CylinderGeometry(R, R, 0.04, 32)), texM("checkClothM", Q.checkClothHD), M4(x, 0.78, z));
  b.add(cached("clothSkirt" + R, () => new THREE.CylinderGeometry(R * 1.02, R * 1.22, 0.32, 32, 1, true)), texM("checkClothM", Q.checkClothHD, { side: THREE.DoubleSide }), M4(x, 0.62, z));
};
/** Remontel's big cream cake: golden sponge layers between cream, whipped-cream rosettes round the top, strawberries, one striped candle (flame = glow) */
export const bigCake = (b: Batch, x: number, y: number, z: number, s = 1, flame = true) => {
  const base = M4(x, y, z, 0, 0, 0, [s, s, s]);
  for (let k = 0; k < 3; k++) {
    b.add(lathe("cakeSponge", [[0, 0], [0.38, 0], [0.39, 0.012], [0.39, 0.085], [0.38, 0.1], [0, 0.1]], 28), col("#efc66e"), base.clone().multiply(M4(0, k * 0.135, 0)));
    b.add(lathe("cakeCream", [[0, 0], [0.4, 0], [0.415, 0.01], [0.415, 0.03], [0.4, 0.04], [0, 0.04]], 28), col(CREAM), base.clone().multiply(M4(0, 0.1 + k * 0.135, 0)));
  }
  b.add(lathe("cakeTop", [[0, 0], [0.41, 0], [0.42, 0.02], [0.4, 0.04], [0.3, 0.06], [0, 0.07]], 28), col(CREAM), base.clone().multiply(M4(0, 0.4, 0)));
  for (let k = 0; k < 12; k++) {
    const a = (k / 12) * 6.283;
    b.add(lathe("cakeRosette", [[0, 0], [0.05, 0], [0.052, 0.014], [0.04, 0.026], [0.042, 0.04], [0.026, 0.05], [0.02, 0.064], [0.008, 0.078], [0, 0.09]], 12), col("#fffdf6"), base.clone().multiply(M4(Math.cos(a) * 0.33, 0.45, Math.sin(a) * 0.33)));
    if (k % 2 === 0) b.add(cached("cakeBerry", () => new THREE.SphereGeometry(0.036, 10, 8)), shiny("#d9253a", 70), base.clone().multiply(M4(Math.cos(a) * 0.33, 0.56, Math.sin(a) * 0.33, 0, 0, 0, [1, 1.1, 1])));
  }
  for (let k = 0; k < 8; k++) { const a = (k / 8) * 6.283 + 0.4; b.add(lathe("cakeRosette", [[0, 0], [0.05, 0], [0.052, 0.014], [0.04, 0.026], [0.042, 0.04], [0.026, 0.05], [0.02, 0.064], [0.008, 0.078], [0, 0.09]], 12), col("#fffdf6"), base.clone().multiply(M4(Math.cos(a) * 0.19, 0.46, Math.sin(a) * 0.19))); }
  // candle
  for (let k = 0; k < 5; k++) b.add(cached("candleSeg", () => new THREE.CylinderGeometry(0.022, 0.022, 0.05, 10)), col(k % 2 ? "#d9323a" : "#fbf6ea"), base.clone().multiply(M4(0, 0.5 + k * 0.05 + 0.02, 0)));
  if (flame) {
    b.add(cached("candleWick", () => new THREE.CylinderGeometry(0.004, 0.004, 0.03, 4)), col("#2a1a14"), base.clone().multiply(M4(0, 0.78, 0)));
    b.add(cached("flameCone", () => new THREE.ConeGeometry(0.03, 0.12, 10)), glow("#ffc84a", 2.2), base.clone().multiply(M4(0, 0.855, 0)));
    b.add(cached("flameBall", () => new THREE.SphereGeometry(0.03, 10, 8)), glow("#ffd868", 2.2), base.clone().multiply(M4(0, 0.805, 0)));
  }
};

// ---------------------------------------------------------------------------------------------------------------------------
// the bill: a parchment ribbon unrolled from the official's hand, over the floor, ending in a rolling roll
// ---------------------------------------------------------------------------------------------------------------------------
const PAPER_W = 2.0, HANG = 1.35, RC = 0.9;
export class Bill {
  group = new THREE.Group(); mesh: THREE.Mesh; roll: THREE.Group; private N = 140; private M = 6; max: number;
  /** (x0, z0) = where the paper leaves the hand (y = handY), the paper runs toward +z along the floor */
  constructor(parent: THREE.Object3D, public x0: number, public z0: number, public handY = 2.25, max = 16) {
    this.max = max;
    const g = new THREE.BufferGeometry(), n = (this.N + 1) * (this.M + 1);
    g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    g.setAttribute("normal", new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    const uv = new Float32Array(n * 2), idx: number[] = [];
    for (let i = 0; i <= this.N; i++) for (let j = 0; j <= this.M; j++) { uv[(i * (this.M + 1) + j) * 2] = j / this.M; uv[(i * (this.M + 1) + j) * 2 + 1] = 1 - i / this.N; }
    for (let i = 0; i < this.N; i++) for (let j = 0; j < this.M; j++) { const a = i * (this.M + 1) + j, c = a + this.M + 1; idx.push(a, c, a + 1, a + 1, c, c + 1); }
    g.setAttribute("uv", new THREE.BufferAttribute(uv, 2)); g.setIndex(idx);
    this.mesh = new THREE.Mesh(g, texM("billM", Q.billHD, { side: THREE.DoubleSide }));
    this.mesh.castShadow = true; this.mesh.receiveShadow = true; this.mesh.frustumCulled = false;
    this.mesh.userData.inkId = 5001;
    this.group.add(this.mesh);
    // the roll at the free end + the roll in the hand
    this.roll = new THREE.Group();
    const rb2 = new Batch();
    rb2.add(cached("billRoll", () => new THREE.CylinderGeometry(1, 1, PAPER_W + 0.14, 20).rotateZ(Math.PI / 2)), col("#efe0b6"), M4(0, 0, 0));
    for (const sd of [-1, 1]) rb2.add(cached("billCap", () => new THREE.CylinderGeometry(0.34, 0.34, 0.09, 12).rotateZ(Math.PI / 2)), col("#8a5a34"), M4(sd * (PAPER_W / 2 + 0.1), 0, 0));
    rb2.build(this.roll, true);
    this.group.add(this.roll);
    parent.add(this.group);
  }
  /** pose for an unrolled length L (m) at time t */
  update(L: number) {
    const p = this.mesh.geometry.attributes.position as THREE.BufferAttribute, nn = this.mesh.geometry.attributes.normal as THREE.BufferAttribute;
    const pre = HANG + (Math.PI / 2) * RC;
    const at = (s: number): [number, number, number, number, number] => { // [z, y, nz, ny, along-floor flag]
      if (s <= HANG) return [this.z0, this.handY - s, 1, 0, 0];
      if (s <= pre) { const a = (s - HANG) / RC; return [this.z0 + RC * (1 - Math.cos(a)), this.handY - HANG - RC * Math.sin(a), Math.cos(a), Math.sin(a), 0]; }
      return [this.z0 + RC + (s - pre), this.handY - HANG - RC, 0, 1, 1];
    };
    const end = Math.max(0.05, L);
    for (let i = 0; i <= this.N; i++) {
      const s = (end * i) / this.N, [z, y, nz, ny, fl] = at(s), rip = fl ? 0.035 * Math.sin(s * 2.1) * Math.min(1, (s - pre) / 3) : 0;
      for (let j = 0; j <= this.M; j++) {
        const u = j / this.M - 0.5, k = i * (this.M + 1) + j, crown = 0.025 * (1 - 4 * u * u);
        p.setXYZ(k, this.x0 + u * PAPER_W, y + ny * (crown + rip) + (fl ? 0.014 : 0), z + nz * (crown + rip));
        nn.setXYZ(k, 0, ny, nz);
      }
    }
    p.needsUpdate = true; nn.needsUpdate = true;
    this.mesh.geometry.computeBoundingSphere();
    // the free-end roll, rolling over the floor
    const [z, y] = at(end), rr = Math.max(0.12, 0.34 * (1 - L / this.max) + 0.12);
    this.roll.position.set(this.x0, Math.max(rr, y + (L < pre ? 0 : rr)), z + (L < pre ? 0 : rr * 0.4));
    this.roll.scale.set(1, rr, rr);
    this.roll.rotation.set(L * 0.9 / Math.max(rr, 0.1), 0, 0);
    this.roll.visible = L > 0.1;
  }
  /** world z of the paper at arc length s (on the floor) */
  zAt(s: number) { return this.z0 + RC + (s - (HANG + (Math.PI / 2) * RC)); }
}

// ---------------------------------------------------------------------------------------------------------------------------
// coins and the stamp
// ---------------------------------------------------------------------------------------------------------------------------
export const coinMats = () => [shiny("#e0a82a", 90), texM("coinFaceM", Q.coinFaceHD), texM("coinFaceM", Q.coinFaceHD)];
export const coinGeo = () => cached("coinGeo", () => new THREE.CylinderGeometry(0.5, 0.5, 0.11, 22));
/** the hand stamp (a round knob, a neck, a heavy block with a red inked base), grip at the top; origin = the stamping face */
export const stamp = (parent: THREE.Object3D) => {
  const g = new THREE.Group(), b = new Batch(), k = 1;
  b.add(lathe("stampKnob", [[0, 0.95], [0.34, 0.95], [0.4, 1.12], [0.3, 1.34], [0.12, 1.4], [0, 1.4]], 16), woodM("#8a5a34"), M4(0, 0, 0, 0, 0, 0, [k, k, k]));
  b.add(lathe("stampNeck", [[0, 0.3], [0.16, 0.3], [0.16, 0.96], [0, 0.96]], 12), woodM("#6a4226"), M4(0, 0, 0));
  b.add(rbox(1.5, 0.3, 1.1, 0.05), woodM("#4a2e1c"), M4(0, 0.4, 0));
  b.add(rbox(1.46, 0.07, 1.06, 0.02), col("#c8232c"), M4(0, 0.185, 0));
  b.build(g, true);
  parent.add(g);
  return g;
};
export const _unused = { UP, lam, V };
