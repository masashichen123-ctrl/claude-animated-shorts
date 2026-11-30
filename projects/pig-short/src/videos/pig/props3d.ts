// 3D props of "The Pig War" (owner: sets): fir forests and snowy peaks, cloth flags (waving), bell tents, field cannon (barrel on a
// pivot), barrels / crates / sandbags / cannonballs, an 1850s wooden warship (hull, masts, braced square sails, funnel, gun ports,
// Union Jacks), a rowboat with oars, a log trading post, a picket fence, potato rows, a campfire, the pig monument.
// Builders add to a Batch (merged per material) in the caller's local frame, or return an animated THREE.Group.
import * as THREE from "three";
import * as P from "./paint";
import * as Q from "./paint2";
import { rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, lam, rod, cached, lathe, V, addVeg, slab, uvFrom, unlit, shiny, woodM, quad, tri, warmShade, UP } from "./build";

// ---------------------------------------------------------------------------------------------------------------------------
// materials
// ---------------------------------------------------------------------------------------------------------------------------
export const IRON = "#2c2e38";
export const ironM = () => col(IRON);
export const flagMat = (kind: "us" | "jack" | "hbc") => unlit("flag_" + kind, kind === "us" ? Q.usFlagHD : kind === "jack" ? Q.jackHD : Q.hbcFlagHD);
export const sailM = () => texM("sailHD", Q.sailHD, { side: THREE.DoubleSide });
export const deckM = () => texM("deckHD", Q.deckHD);
export const hullM = () => texM("shipHullHD", Q.shipHullHD);
export const logM = () => texM("logWallHD", Q.logWallHD);
export const soilM = () => texM("soilHD", Q.soilHD);
export const blanketM = () => texM("blanketHD", Q.blanketHD);
export const marbleM = () => texM("marbleHD2", Q.marbleHD2);
export const bronzeM = () => texM("bronzePig", Q.bronzeHD);

/** neutral detail texture for vertex-coloured ground (white with soft dapples + blades) */
const detailTex = () => P.ctex("detailHD", 512, 512, (g, r) => {
  g.fillStyle = "#f2f2f2"; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 160; i++) { g.fillStyle = r() > 0.5 ? "rgba(255,255,255,0.5)" : "rgba(120,120,120,0.22)"; g.beginPath(); g.ellipse(r() * 512, r() * 512, 10 + r() * 34, 5 + r() * 16, r() * 3, 0, 6.3); g.fill(); }
  for (let i = 0; i < 900; i++) { const x = r() * 512, y = r() * 512, l = 4 + r() * 10; g.strokeStyle = r() > 0.5 ? "rgba(255,255,255,0.55)" : "rgba(90,90,90,0.28)"; g.lineWidth = 1.6; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * 5, y - l); g.stroke(); }
});
const vcMat = () => {
  const m = lam("vcGround", () => ({ map: detailTex(), vertexColors: true }));
  m.userData.inkId = 1100; return warmShade(m, 0.5, "vc");
};
/** vertex-coloured ground mesh over [x0,x1] x [z0,z1] following hf; colour from cf(x, z, y); uv tiles every `tile` m */
export const groundVC = (parent: THREE.Object3D, x0: number, x1: number, z0: number, z1: number, hf: (x: number, z: number) => number,
  cf: (x: number, z: number, y: number) => THREE.Color | string, cell = 2, tile = 6) => {
  const nx = Math.max(1, Math.min(220, Math.round((x1 - x0) / cell))), nz = Math.max(1, Math.min(220, Math.round((z1 - z0) / cell)));
  const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0, nx, nz).rotateX(-Math.PI / 2).translate((x0 + x1) / 2, 0, (z0 + z1) / 2);
  const p = g.attributes.position as THREE.BufferAttribute, uv = g.attributes.uv as THREE.BufferAttribute;
  const cols = new Float32Array(p.count * 3), c = new THREE.Color();
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i), y = hf(x, z);
    p.setY(i, y); uv.setXY(i, x / tile, z / tile);
    const cc = cf(x, z, y); c.set(cc as THREE.ColorRepresentation);
    cols[i * 3] = c.r; cols[i * 3 + 1] = c.g; cols[i * 3 + 2] = c.b;
  }
  g.setAttribute("color", new THREE.BufferAttribute(cols, 3));
  g.computeVertexNormals();
  const m = new THREE.Mesh(g, vcMat()); m.receiveShadow = true; m.matrixAutoUpdate = false;
  parent.add(m);
  return m;
};
export const lerpC = (a: string, b: string, k: number) => new THREE.Color(a).lerp(new THREE.Color(b), Math.max(0, Math.min(1, k)));

// ---------------------------------------------------------------------------------------------------------------------------
// nature
// ---------------------------------------------------------------------------------------------------------------------------
/** dark Douglas / Sitka fir (addVeg cone with the dark conifer green) */
export const fir = (b: Batch, x: number, y: number, z: number, h: number, seed: number, q = 1) => addVeg(b, "cone", x, y, z, h, seed, q);
/** a stand of firs scattered inside a rect (skipping any point `skip` says no to), heights h0..h1 */
export const forest = (b: Batch, x0: number, x1: number, z0: number, z1: number, n: number, seed: number, hf: (x: number, z: number) => number,
  h0 = 8, h1 = 14, skip?: (x: number, z: number) => boolean, q = 1) => {
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const x = x0 + (x1 - x0) * r(), z = z0 + (z1 - z0) * r();
    if (skip?.(x, z)) continue;
    fir(b, x, hf(x, z), z, h0 + (h1 - h0) * r(), seed * 31 + i, q);
  }
};
/** a snowy peak: noisy cone with vertex colours (slate-blue rock, white cap with a ragged line) */
export const peak = (parent: THREE.Object3D, x: number, z: number, R: number, H: number, seed: number, y0 = -2) => {
  const g = new THREE.CylinderGeometry(R * 0.015, R, H, 18, 10, true);
  const p = g.attributes.position as THREE.BufferAttribute, r = rng(seed);
  const ph = [r() * 6, r() * 6, r() * 6], cols = new Float32Array(p.count * 3), rock = new THREE.Color("#6f83ae"), rock2 = new THREE.Color("#8697bc"), snow = new THREE.Color("#fbfdff"), snow2 = new THREE.Color("#dfe8f8");
  const c = new THREE.Color();
  for (let i = 0; i < p.count; i++) {
    const vx = p.getX(i), vy = p.getY(i), vz = p.getZ(i), a = Math.atan2(vz, vx), t = (vy + H / 2) / H;
    const rr = Math.hypot(vx, vz) * (1 + 0.22 * Math.sin(a * 5 + ph[0]) * (1 - t) + 0.1 * Math.sin(a * 11 + ph[1]));
    p.setXYZ(i, Math.cos(a) * rr, vy * (1 + 0.04 * Math.sin(a * 3 + ph[2])), Math.sin(a) * rr);
    const edge = 0.56 + 0.1 * Math.sin(a * 7 + ph[2]) + 0.05 * Math.sin(a * 17 + ph[0]);
    c.copy(t > edge ? (Math.sin(a * 4 + ph[1]) > 0.2 ? snow2 : snow) : (Math.sin(a * 6 + ph[0]) > 0 ? rock : rock2));
    cols[i * 3] = c.r; cols[i * 3 + 1] = c.g; cols[i * 3 + 2] = c.b;
  }
  g.setAttribute("color", new THREE.BufferAttribute(cols, 3));
  g.computeVertexNormals();
  const m = new THREE.Mesh(g, lam("peakVC", () => ({ vertexColors: true, side: THREE.DoubleSide })));
  m.position.set(x, y0 + H / 2, z); m.matrixAutoUpdate = true; m.castShadow = false; m.receiveShadow = false;
  parent.add(m);
  return m;
};

// ---------------------------------------------------------------------------------------------------------------------------
// flags
// ---------------------------------------------------------------------------------------------------------------------------
/** a flag cloth hung from its left edge (the pole); update(t, amp) waves it */
export class Cloth {
  mesh: THREE.Mesh; w: number; h: number; private base: Float32Array;
  constructor(public kind: "us" | "jack" | "hbc", w: number, h: number) {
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
/** a bell tent: canvas cone on a short wall, a dark door flap facing +z (rotated by ry), a knob on top, guy pegs */
export const tent = (b: Batch, x: number, y: number, z: number, ry: number, c: string, s = 1, trim = "#f4efe0") => {
  const m = M4(x, y, z, ry, 0, 0, [s, s, s]), c2 = c;
  b.add(cached("tentWall", () => new THREE.CylinderGeometry(1.9, 1.95, 0.9, 16, 1, true)), col(c2, THREE.DoubleSide), m.clone().multiply(M4(0, 0.45, 0)));
  b.add(cached("tentCone", () => new THREE.ConeGeometry(1.95, 2.3, 16, 1, true)), col(c2, THREE.DoubleSide), m.clone().multiply(M4(0, 2.05, 0)));
  b.add(cached("tentTrim", () => new THREE.CylinderGeometry(1.96, 1.96, 0.16, 16, 1, true)), col(trim, THREE.DoubleSide), m.clone().multiply(M4(0, 0.86, 0)));
  b.add(cached("tentKnob", () => new THREE.SphereGeometry(0.14, 8, 6)), col("#6a4a2a"), m.clone().multiply(M4(0, 3.25, 0)));
  b.add(tri(V(-0.52, 0, 0), V(0.52, 0, 0), V(0, 1.55, 0)), col("#2a2230", THREE.DoubleSide), m.clone().multiply(M4(0, 0, 1.93)));
  b.add(tri(V(-0.62, 0, 0), V(-0.05, 1.7, 0), V(-0.12, 0, 0)), col(trim, THREE.DoubleSide), m.clone().multiply(M4(0, 0, 1.97, 0.0)));
  for (let k = 0; k < 6; k++) { const a = (k / 6) * 6.28 + 0.4, X = Math.cos(a) * 2.7, Z = Math.sin(a) * 2.7; b.add(rod(V(0, 2.0, 0).applyMatrix4(m), V(X, 0.05, Z).applyMatrix4(m), 0.018, 0.018, 3), col("#ece4d0")); }
};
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
/** sandbags: rows of tan rounded bags (a wall along local x of length L, rows n), centred at (x, y, z) yawed ry */
export const sandbags = (b: Batch, x: number, y: number, z: number, L: number, rows: number, ry = 0, seed = 1, c = "#cdb27a") => {
  const r = rng(seed), n = Math.round(L / 0.8), M = M4(x, y, z, ry);
  for (let k = 0; k < rows; k++) for (let i = 0; i < n - (k % 2); i++) {
    const px = -L / 2 + (i + 0.5 + (k % 2) * 0.5) * (L / n);
    b.add(rbox(L / n * 0.98, 0.3, 0.55, 0.12), col(r() > 0.7 ? "#bfa26a" : c), M.clone().multiply(M4(px, 0.15 + k * 0.28, (r() - 0.5) * 0.06, (r() - 0.5) * 0.08, (r() - 0.5) * 0.05)));
  }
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
  // carriage cheeks
  for (const sz of [-0.34, 0.34]) rb(body, wood, -0.9, 0.5, 0.45, 0.78, sz - 0.07, sz + 0.07, 0.03, 1.2);
  rb(body, wood, -1.3, -0.7, 0.2, 0.34, -0.05, 0.05, 0.02);                      // trail
  rb(body, wood, -0.2, -0.0, 0.4, 0.5, -0.4, 0.4, 0.02);                          // axle block
  for (const sz of [-0.62, 0.62]) {
    const wm = M4(0.0, 0.62, sz, 0, 0, Math.PI / 2);
    body.add(cached("cwheel", () => new THREE.TorusGeometry(0.62, 0.075, 6, 22)), wood, M4(0, 0.62, sz));
    body.add(cached("chub", () => new THREE.CylinderGeometry(0.12, 0.12, 0.18, 8).rotateX(Math.PI / 2)), dark, M4(0, 0.62, sz));
    for (let k = 0; k < 6; k++) { const a = (k / 6) * 3.14159; body.add(rod(V(Math.cos(a) * 0.58, 0.62 + Math.sin(a) * 0.58, sz), V(-Math.cos(a) * 0.58, 0.62 - Math.sin(a) * 0.58, sz), 0.035, 0.035, 4), wood); }
    void wm;
  }
  body.build(root, true);
  // barrel: tapered tube from breech (x = -0.6) to the muzzle (x = 1.5), a muzzle ring and a cascabel knob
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
/** a campfire: three crossed logs, ring of stones (the flame / smoke are fx cards) */
export const campfire = (b: Batch, x: number, y: number, z: number, s = 1) => {
  for (let k = 0; k < 6; k++) { const a = (k / 6) * 6.28; b.add(cached("fstone", () => new THREE.SphereGeometry(0.2, 8, 6)), col("#8a8a92"), M4(x + Math.cos(a) * 0.62 * s, y + 0.1, z + Math.sin(a) * 0.62 * s, 0, 0, 0, [1, 0.7, 1])); }
  for (let k = 0; k < 3; k++) { const a = (k / 3) * 3.14 + 0.3; b.add(rod(V(x - Math.cos(a) * 0.5 * s, y + 0.18, z - Math.sin(a) * 0.5 * s), V(x + Math.cos(a) * 0.5 * s, y + 0.3, z + Math.sin(a) * 0.5 * s), 0.09, 0.08, 6), col("#4a2e1c")); }
  b.add(cached("embers", () => new THREE.CircleGeometry(0.34, 10).rotateX(-Math.PI / 2)), glow("#ff8a30", 1.8), M4(x, y + 0.2, z));
};
/** a picket fence along (ax, az) -> (bx, bz) on terrain hf: posts every step, a pale picket per 0.32 m, two rails; gaps = [t0, t1] fractions with no pickets (the pig hole) */
export const picket = (b: Batch, ax: number, az: number, bx: number, bz: number, hf: (x: number, z: number) => number, gaps: [number, number][] = [], h = 1.0, c = "#f0e4c8") => {
  const L = Math.hypot(bx - ax, bz - az), n = Math.max(2, Math.round(L / 0.32)), ry = Math.atan2(-(bz - az), bx - ax);
  for (const t of [0.25, 0.7]) b.add(rod(V(ax, hf(ax, az) + h * t, az), V(bx, hf(bx, bz) + h * t, bz), 0.04, 0.04, 4), woodM("#9a7a58"));
  for (let i = 0; i <= n; i++) {
    const t = i / n; if (gaps.some(([a, c2]) => t > a && t < c2)) continue;
    const x = ax + (bx - ax) * t, z = az + (bz - az) * t, y = hf(x, z);
    b.add(rbox(0.2, h + (i % 5 === 0 ? 0.12 : 0), 0.05, 0.015), col(i % 2 ? c : "#e8dcc0"), M4(x, y + h / 2, z, ry));
  }
};
/** potato rows: n ridges along z (each a low mound) at x0 + k * step, over [z0, z1], with green potato plants */
export const potatoRows = (b: Batch, x0: number, step: number, n: number, z0: number, z1: number, y: number, seed: number) => {
  const r = rng(seed), L = z1 - z0;
  for (let k = 0; k < n; k++) {
    const x = x0 + k * step;
    b.add(cached("ridge" + Math.round(L), () => new THREE.CylinderGeometry(0.32, 0.46, L, 8, 1, false).rotateX(Math.PI / 2).scale(1, 0.6, 1)), soilM(), M4(x, y + 0.08, (z0 + z1) / 2));
    const m = Math.round(L / 0.8);
    for (let i = 0; i < m; i++) {
      const z = z0 + (i + 0.5) * (L / m) + (r() - 0.5) * 0.15, s = 0.8 + 0.4 * r();
      b.add(cached("potPlant", () => new THREE.SphereGeometry(0.3, 8, 6)), col(r() > 0.5 ? "#4f9a3a" : "#5fae44"), M4(x, y + 0.34, z, 0, 0, 0, [s, 0.75 * s, s]));
      b.add(cached("potPlant2", () => new THREE.SphereGeometry(0.2, 7, 5)), col("#6bbd4c"), M4(x + 0.1 * s, y + 0.5, z + 0.06, 0, 0, 0, [s, 0.8 * s, s]));
    }
  }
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
/** the 1850s wooden warship (bow +x, waterline y = 0, deck at DECK_Y = 2.8): returns the group with its flags for waving */
export const warship = (parent: THREE.Object3D, o: { flagJack?: boolean; sails?: boolean; funnel?: boolean } = {}) => {
  const root = new THREE.Group(), b = new Batch(), fb = new Batch(), cloths: Cloth[] = [];
  const half = HULL.map(([x, z]) => [x, z] as [number, number]);
  const pts: [number, number][] = [...half, ...half.slice().reverse().map(([x, z]) => [x, -z] as [number, number])];
  const hullG = slab(pts, -1.0, 3.9, 0.12);
  uvFrom(hullG, (x, y) => [x * 0.125, (y + 1.0) / 3.9]);
  b.add(hullG, hullM());
  // deck + bulwark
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
  if (o.sails !== false) {
    const sail = (mx: number, y: number, w: number, h: number, yaw: number) => {
      sb.add(rod(V(mx, y + h * 0.5, -w / 2).applyAxisAngle(UP, 0), V(mx, y + h * 0.5, w / 2), 0.07, 0.07, 5), woodM("#4a3220"), M4(0, 0, 0));
      const g = new THREE.PlaneGeometry(w, h, 8, 4), p = g.attributes.position as THREE.BufferAttribute;
      for (let i = 0; i < p.count; i++) { const u = p.getX(i) / w + 0.5, v = p.getY(i) / h + 0.5; p.setZ(i, 0.55 * Math.sin(Math.PI * u) * (0.35 + 0.65 * Math.sin(Math.PI * v))); }
      g.computeVertexNormals();
      sb.add(uvFrom(g, (x, y) => [x / 3 + 0.5, y / 3 + 0.5]), sailM(), M4(mx + 0.12, y, 0, yaw + Math.PI / 2).clone().multiply(new THREE.Matrix4().identity()));
    };
    // the yards are drawn braced round ~35 degrees so the broadside shows the sails
    const ya = 0.62;
    sail(-0.8, DECK_Y + 2.2, 5.6, 3.6, ya); sail(-0.8, DECK_Y + 6.0, 4.6, 3.4, ya); sail(-0.8, DECK_Y + 9.4, 3.4, 3.0, ya); sail(-0.8, DECK_Y + 12.2, 2.2, 2.0, ya);
    sail(3.4, DECK_Y + 2.0, 4.6, 3.2, ya); sail(3.4, DECK_Y + 5.4, 3.8, 3.0, ya); sail(3.4, DECK_Y + 8.4, 2.8, 2.6, ya);
    sail(-4.6, DECK_Y + 2.0, 3.6, 2.8, ya); sail(-4.6, DECK_Y + 5.0, 2.8, 2.4, ya);
  }
  // bowsprit, jibs, rigging
  b.add(rod(V(7.6, DECK_Y + 0.2, 0), V(11.4, DECK_Y + 2.0, 0), 0.14, 0.08, 6), woodM("#5a3e26"));
  b.add(tri(V(7.4, DECK_Y + 6.8, 0), V(11.2, DECK_Y + 2.2, 0.0), V(7.8, DECK_Y + 2.6, 0.0)), sailM(), M4(0, 0, 0));
  b.add(tri(V(3.6, DECK_Y + 10.6, 0), V(7.0, DECK_Y + 6.4, 0.0), V(3.9, DECK_Y + 3.0, 0.0)), sailM(), M4(0, 0, 0));
  for (const sd of [-1, 1]) {
    for (const [mx, mh] of masts) for (const dx of [-0.6, 0.6]) b.add(rod(V(mx, DECK_Y + mh * 0.62, 0), V(mx + dx, DECK_Y + 0.9, sd * (hullHalf(mx + dx) - 0.15)), 0.025, 0.025, 3), col("#3a2c24"));
  }
  b.add(rod(V(3.4, DECK_Y + 11.5, 0), V(11.2, DECK_Y + 2.1, 0), 0.025, 0.025, 3), col("#3a2c24"));
  b.add(rod(V(-0.8, DECK_Y + 14.0, 0), V(-7.2, DECK_Y + 2.0, 0), 0.025, 0.025, 3), col("#3a2c24"));
  // funnel, stern cabin, wheel house
  if (o.funnel !== false) {
    fb.add(cached("funnel", () => new THREE.CylinderGeometry(0.62, 0.78, 3.4, 14)), col("#23222c"), M4(1.3, DECK_Y + 1.7, 0));
    fb.add(cached("funnelBand", () => new THREE.CylinderGeometry(0.66, 0.66, 0.4, 14)), col("#c8323a"), M4(1.3, DECK_Y + 3.0, 0));
    fb.add(cached("funnelTop", () => new THREE.CylinderGeometry(0.7, 0.62, 0.18, 14)), col("#23222c"), M4(1.3, DECK_Y + 3.45, 0));
  }
  rb(b, col("#ecdcb8"), -7.2, -4.9, DECK_Y, DECK_Y + 1.6, -1.5, 1.5, 0.08);
  rb(b, col("#6a3a28"), -7.3, -4.8, DECK_Y + 1.55, DECK_Y + 1.78, -1.6, 1.6, 0.05);
  for (const z of [-0.8, 0, 0.8]) b.add(new THREE.PlaneGeometry(0.5, 0.55), glow("#ffe9a8", 1.1), M4(-7.22, DECK_Y + 0.9, z, -Math.PI / 2));
  // stern flag staff + Union Jack, masthead jack
  b.add(rod(V(-7.1, DECK_Y + 1.7, 0), V(-7.1, DECK_Y + 5.2, 0), 0.07, 0.05, 5), col("#e8e0cc"));
  b.build(root, true);
  const funG = new THREE.Group(); fb.build(funG, true); root.add(funG);
  const sailG = new THREE.Group(); sb.build(sailG, true); root.add(sailG);
  const stern = new Cloth("jack", 2.6, 1.3); stern.mesh.position.set(-7.1, DECK_Y + 4.55, 0); root.add(stern.mesh); cloths.push(stern);
  const top = new Cloth("jack", 2.0, 1.0); top.mesh.position.set(-0.8, DECK_Y + 13.3, 0); root.add(top.mesh); cloths.push(top);
  if (o.flagJack) { const j = new Cloth("jack", 1.4, 0.7); j.mesh.position.set(11.3, DECK_Y + 2.3, 0); root.add(j.mesh); cloths.push(j); }
  parent.add(root);
  return { root, cloths, funG, sailG };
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
// buildings
// ---------------------------------------------------------------------------------------------------------------------------
/** log cabin front (+z), w x d, wall height 3.0, gable roof of dark shingles; a porch roof on two posts; door + window */
export const logCabin = (b: Batch, x: number, y: number, z: number, w = 10, d = 6, ry = 0, flagPole = true) => {
  const M = M4(x, y, z, ry), put = (g: THREE.BufferGeometry, mat: THREE.Material, lm: THREE.Matrix4) => b.add(g, mat, M.clone().multiply(lm));
  put(uvFrom(rbox(w, 3.0, d, 0.1).clone(), (px, py, pz) => [(px + pz) * 0.5, py * 0.5]), logM(), M4(0, 1.5, 0));
  // gable roof (two slabs), overhanging
  for (const s of [-1, 1]) put(rbox(w + 1.0, 0.22, d / 2 + 1.0, 0.04), texM("shingleDk", () => P.shingleHD("#5a4030")), M4(0, 3.7, s * d * 0.25, 0, 0, s * 0.5).multiply(new THREE.Matrix4().makeRotationX(s * 0.42)));
  // door + window + porch
  put(rbox(1.3, 2.2, 0.18, 0.04), woodM("#4a2e1c"), M4(-w * 0.12, 1.1, d / 2 + 0.05));
  put(rbox(1.5, 1.1, 0.14, 0.04), col("#3a5478"), M4(w * 0.2, 1.8, d / 2 + 0.05));
  put(rbox(1.7, 0.1, 0.2, 0.02), woodM("#6a4a2e"), M4(w * 0.2, 1.2, d / 2 + 0.12));
  put(rbox(w * 0.62, 0.2, 2.0, 0.04), woodM("#7a5a38"), M4(-w * 0.12, 2.9, d / 2 + 1.1));
  for (const sx of [-w * 0.4, w * 0.16]) put(rbox(0.16, 2.8, 0.16, 0.03), woodM("#6a4a2e"), M4(sx, 1.4, d / 2 + 2.0));
  put(rbox(w * 0.62, 0.14, 2.0, 0.03), woodM("#8a6a44"), M4(-w * 0.12, 0.08, d / 2 + 1.1));
  put(rbox(0.7, 1.8, 0.7, 0.05), col("#6a5448"), M4(w * 0.35, 4.2, -d * 0.2));   // chimney
  void flagPole;
};
/** striped trade-blanket bundle (a stack of folded blankets) and a roll of furs */
export const blanketStack = (b: Batch, x: number, y: number, z: number, n = 4, ry = 0) => {
  for (let k = 0; k < n; k++) b.add(rbox(1.5, 0.3, 1.1, 0.1), blanketM(), M4(x, y + 0.15 + k * 0.3, z, ry + (k % 2 ? 0.1 : -0.08)));
  b.add(rod(V(x - 0.7, y + 0.1 + n * 0.3, z), V(x + 0.7, y + 0.1 + n * 0.3, z), 0.03, 0.03, 4), col("#d9c9a6"));
};
export const furBundle = (b: Batch, x: number, y: number, z: number, ry = 0) => {
  b.add(rbox(1.2, 0.5, 0.8, 0.2), col("#8a5a3a"), M4(x, y + 0.25, z, ry));
  b.add(rbox(1.0, 0.3, 0.7, 0.14), col("#6a4228"), M4(x + 0.05, y + 0.62, z, ry + 0.2));
  b.add(rod(V(x - 0.62, y + 0.3, z - 0.2), V(x - 0.62, y + 0.3, z + 0.2), 0.04, 0.04, 4), col("#d9c9a6"));
};

// ---------------------------------------------------------------------------------------------------------------------------
// the pig monument: marble steps + plinth, a bronze pig (ellipsoid body, head, snout, ears, legs, curly tail), a laurel wreath, flag poles
// ---------------------------------------------------------------------------------------------------------------------------
export const monument = (parent: THREE.Object3D, x: number, y: number, z: number, ry = 0, s = 1) => {
  const root = new THREE.Group(), b = new Batch(), bz = new Batch(), M = M4(0, 0, 0);
  rb(b, marbleM(), -3.2, 3.2, 0, 0.35, -2.6, 2.6, 0.06, 2); rb(b, marbleM(), -2.6, 2.6, 0.35, 0.7, -2.1, 2.1, 0.06, 2);
  rb(b, marbleM(), -1.7, 1.7, 0.7, 2.4, -1.2, 1.2, 0.08, 2); rb(b, marbleM(), -2.0, 2.0, 2.4, 2.7, -1.5, 1.5, 0.06, 2);
  rb(b, col("#c9a24a"), -1.75, 1.75, 1.2, 1.4, 1.17, 1.28, 0.04);                                   // a gold band on the plinth front
  // bronze pig on the plinth (faces +x): y base 2.7
  const bz2 = bronzeM(), Y = 2.7;
  bz.add(cached("pigBody", () => new THREE.SphereGeometry(1, 20, 14)), bz2, M4(0, Y + 1.0, 0, 0, 0, 0, [1.25, 0.88, 0.85]));
  bz.add(cached("pigHead", () => new THREE.SphereGeometry(1, 16, 12)), bz2, M4(1.25, Y + 1.15, 0, 0, 0, 0, [0.8, 0.76, 0.76]));
  bz.add(cached("pigSnout", () => new THREE.CylinderGeometry(0.4, 0.44, 0.45, 14).rotateZ(Math.PI / 2)), bz2, M4(2.05, Y + 1.0, 0));
  bz.add(cached("pigNost", () => new THREE.SphereGeometry(0.07, 6, 5)), col("#1a1418"), M4(2.3, Y + 1.04, 0.14)); bz.add(cached("pigNost", () => new THREE.SphereGeometry(0.07, 6, 5)), col("#1a1418"), M4(2.3, Y + 1.04, -0.14));
  for (const sz of [-0.3, 0.3]) bz.add(cached("pigEar", () => new THREE.ConeGeometry(0.28, 0.8, 8)), bz2, M4(1.02, Y + 1.95, sz * 1.1, 0, -sz * 0.6, 0.0));
  for (const [lx, lz] of [[0.7, 0.42], [0.7, -0.42], [-0.7, 0.42], [-0.7, -0.42]]) bz.add(cached("pigLeg", () => new THREE.CylinderGeometry(0.16, 0.2, 0.55, 8)), bz2, M4(lx, Y + 0.27, lz));
  bz.add(cached("pigTail", () => new THREE.TorusGeometry(0.3, 0.08, 8, 16, 5.0)), bz2, M4(-1.45, Y + 1.4, 0, Math.PI / 2));
  bz.add(cached("pigEyeL", () => new THREE.SphereGeometry(0.09, 6, 5)), col("#1a1418"), M4(1.7, Y + 1.38, 0.38));
  bz.add(cached("pigEyeL", () => new THREE.SphereGeometry(0.09, 6, 5)), col("#1a1418"), M4(1.7, Y + 1.38, -0.38));
  // laurel wreath on the pedestal's front corner + a ring of leaves around the plinth foot
  for (let k = 0; k < 16; k++) { const a = (k / 16) * 6.28; b.add(cached("laurel", () => new THREE.SphereGeometry(0.16, 6, 5)), col(k % 2 ? "#3f8a3a" : "#56a04a"), M4(Math.cos(a) * 0.62, 1.55 + Math.sin(a) * 0.62, 1.32, 0, 0, 0, [1, 1, 0.4])); }
  b.add(cached("laurelRing", () => new THREE.TorusGeometry(0.62, 0.05, 5, 24)), col("#d8b84a"), M4(0, 1.55, 1.3));
  b.build(root, true); bz.build(root, true);
  root.position.set(x, y, z); root.rotation.y = ry; root.scale.setScalar(s);
  parent.add(root);
  void M;
  return root;
};
export const _unused = { quad, uvFrom, UP };

// ---------------------------------------------------------------------------------------------------------------------------
// rocks, driftwood, tufts
// ---------------------------------------------------------------------------------------------------------------------------
const nz = (x: number, z: number, s: number) => { const h = (a: number, c: number) => { const v = Math.sin(a * 127.1 + c * 311.7 + s * 17.3) * 43758.5453; return v - Math.floor(v); }; const ix = Math.floor(x), iz = Math.floor(z), fx = x - ix, fz = z - iz, u = fx * fx * (3 - 2 * fx), w = fz * fz * (3 - 2 * fz); return (h(ix, iz) * (1 - u) + h(ix + 1, iz) * u) * (1 - w) + (h(ix, iz + 1) * (1 - u) + h(ix + 1, iz + 1) * u) * w; };
const lumpGeo = (seed: number) => cached("lump" + seed, () => {
  const g = new THREE.IcosahedronGeometry(1, 3), p = g.attributes.position as THREE.BufferAttribute, v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    const n = nz(v.x * 1.6 + seed, v.z * 1.6 - seed, seed) * 0.55 + nz(v.x * 3.4 - v.y * 2.1, v.z * 3.4 + seed, seed + 1) * 0.3;
    v.multiplyScalar(0.84 + 0.3 * n + 0.04 * Math.sin(v.y * 9 + seed));
    p.setXYZ(i, v.x, v.y, v.z);
  }
  g.computeVertexNormals();
  return uvFrom(g, (x, y, z) => [(x + z) * 0.6, y * 0.6]);
});
export const rockM = (k = 0) => texM("rockPig" + k, () => P.rockHD("rockHDpig" + k, ["#7a7468", "#8a8478", "#6a645c"][k % 3]));
/** a lumpy grey rock: centre, radii, seed */
export const rock = (b: Batch, x: number, y: number, z: number, sx: number, sy: number, sz: number, seed: number, ry = 0, k = 0) => {
  const gg = lumpGeo(seed % 7).clone(); uvFrom(gg, (px, py, pz) => [(px * sx + pz * sz) / 8, (py * sy) / 8]);
  b.add(gg, rockM(k), M4(x, y, z, ry, 0, 0, [sx, sy, sz]));
};
/** a driftwood log lying on the sand */
export const log = (b: Batch, x: number, y: number, z: number, L: number, R: number, ry: number) => {
  b.add(rod(V(-L / 2, 0, 0), V(L / 2, 0, 0), R, R * 0.85, 9), col("#c9b79a"), M4(x, y + R * 0.8, z, ry));
  b.add(cached("logEnd2", () => new THREE.CircleGeometry(1, 9).rotateY(Math.PI / 2)), col("#e6d9bf"), M4(x, y + R * 0.8, z, ry).multiply(M4(L / 2 + 0.003, 0, 0, 0, 0, 0, [1, R, R])));
};
/** grass tufts scattered in a ring */
export const tufts = (b: Batch, cx: number, cz: number, r0: number, r1: number, n: number, seed: number, hf: (x: number, z: number) => number, size = 1, cols = ["#7fb04e", "#9cc060", "#c9b878"]) => {
  const r = rng(seed), g = cached("tuftPig", () => {
    const parts: THREE.BufferGeometry[] = [];
    for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2 + i, h = 0.25 + 0.15 * ((i * 37) % 7) / 7, lean = 0.12 + 0.06 * (i % 3), w = 0.05, dx = Math.cos(a), dz = Math.sin(a); parts.push(tri(V(-dz * w, 0, dx * w), V(dz * w, 0, -dx * w), V(dx * lean, h, dz * lean))); }
    return mergeGeos(parts);
  });
  for (let i = 0; i < n; i++) {
    const a = r() * 6.28, d = r0 + (r1 - r0) * Math.sqrt(r()), x = cx + Math.cos(a) * d, z = cz + Math.sin(a) * d, s = (0.8 + 0.8 * r()) * size;
    b.add(g, col(cols[i % 3], THREE.DoubleSide), M4(x, hf(x, z) - 0.03, z, r() * 6.28, 0, 0, [s * 1.3, s * 1.9, s * 1.3]));
  }
};
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
const mergeGeos = (parts: THREE.BufferGeometry[]) => mergeGeometries(parts, false);

/** a string of triangular bunting flags from a to c, sagging by `sag` */
export const bunting = (b: Batch, a: [number, number, number], c: [number, number, number], sag: number, seed: number, n = 12, cols = ["#e8455a", "#f2c23a", "#3a8ad8", "#ffffff", "#4aaa5a"]) => {
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const t = (i + 0.5) / n, x = a[0] + (c[0] - a[0]) * t, y = a[1] + (c[1] - a[1]) * t - sag * 4 * t * (1 - t), z = a[2] + (c[2] - a[2]) * t, yaw = Math.atan2(c[0] - a[0], c[2] - a[2]) - Math.PI / 2;
    b.add(tri(V(-0.3, 0, 0), V(0.3, 0, 0), V(0, -0.62, 0)), col(cols[Math.floor(r() * cols.length)], THREE.DoubleSide), M4(x, y, z, yaw));
  }
  b.add(rod(V(...a), V(c[0], c[1] - 0.02, c[2]), 0.02, 0.02, 4), col("#4a3a30"));
};
/** a scarecrow in a straw hat on a cross of poles, a red plaid shirt, a sack face */
export const scarecrow = (b: Batch, x: number, y: number, z: number, ry = 0, s = 1) => {
  const M = M4(x, y, z, ry, 0, 0, [s, s, s]), put = (g: THREE.BufferGeometry, m: THREE.Material, lm: THREE.Matrix4) => b.add(g, m, M.clone().multiply(lm));
  put(rod(V(0, 0, 0), V(0, 2.5, 0), 0.07, 0.07, 6), woodM("#7a5a38"), M4(0, 0, 0));
  put(rod(V(-1.2, 1.9, 0), V(1.2, 1.9, 0), 0.06, 0.06, 6), woodM("#7a5a38"), M4(0, 0, 0));
  put(rbox(0.9, 0.9, 0.34, 0.12), col("#c8452e"), M4(0, 1.6, 0));
  for (const sx of [-1.15, 1.15]) put(rbox(0.5, 0.3, 0.26, 0.1), col("#c8452e"), M4(sx, 1.88, 0));
  put(cached("scHead", () => new THREE.SphereGeometry(0.32, 12, 10)), col("#e8d4a0"), M4(0, 2.35, 0));
  for (const sx of [-0.12, 0.12]) put(cached("scEye", () => new THREE.SphereGeometry(0.05, 6, 5)), col("#1a1418"), M4(sx, 2.4, 0.3));
  put(cached("scBrim", () => new THREE.CylinderGeometry(0.62, 0.62, 0.05, 14)), col("#e4c568"), M4(0, 2.6, 0));
  put(cached("scCrown", () => new THREE.CylinderGeometry(0.28, 0.34, 0.3, 12)), col("#e4c568"), M4(0, 2.76, 0));
  for (const sx of [-0.12, 0.1, 0.0]) put(rod(V(sx, 1.2, 0.1), V(sx * 1.6, 0.78, 0.12), 0.03, 0.02, 3), col("#d9b858"), M4(0, 0, 0));
};

/** a snowy mountain range seen from the south: a ridged-noise heightfield (x along the range, z back), vertex colours by height: dark green
 *  foothills, blue rock, white snow with a ragged line. Centred on (cx, cz): front edge at cz, back edge at cz - D. */
export const massif = (parent: THREE.Object3D, cx: number, cz: number, W: number, D: number, H: number, seed: number, y0 = -3) => {
  const nx = 90, nz = 26, g = new THREE.PlaneGeometry(W, D, nx, nz).rotateX(-Math.PI / 2).translate(0, 0, -D / 2);
  const p = g.attributes.position as THREE.BufferAttribute, cols = new Float32Array(p.count * 3), c = new THREE.Color();
  const rk = new THREE.Color("#4a68a2"), rk2 = new THREE.Color("#5f7cb4"), sn = new THREE.Color("#f6faff"), sn2 = new THREE.Color("#dbe6fa"), fo = new THREE.Color("#2c5a48");
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i), u = x / W + 0.5, v = -z / D;
    const env = Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, u))), 0.8) * (1 - v * 0.55) * (0.35 + 0.65 * nz2(u * 3.2, seed));
    const rid = 1 - Math.abs(2 * nz2(u * 9 + v * 3, seed + 1) - 1), rid2 = 1 - Math.abs(2 * nz2(u * 22 + v * 9, seed + 2) - 1);
    const h = H * env * (0.55 + 0.35 * rid + 0.14 * rid2) * (0.25 + 0.75 * Math.min(1, v * 4 + 0.2));
    p.setY(i, y0 + h);
    const t = h / H, edge = 0.46 + 0.1 * nz2(u * 40 + v * 11, seed + 3) - 0.08 * v;
    c.copy(t < 0.12 ? fo : t > edge ? (nz2(u * 30 + v * 7, seed + 4) > 0.55 ? sn2 : sn) : (nz2(u * 17, seed + 5) > 0.5 ? rk : rk2));
    cols[i * 3] = c.r; cols[i * 3 + 1] = c.g; cols[i * 3 + 2] = c.b;
  }
  g.setAttribute("color", new THREE.BufferAttribute(cols, 3)); g.computeVertexNormals();
  const m = new THREE.Mesh(g, lam("peakVC", () => ({ vertexColors: true, side: THREE.DoubleSide })));
  m.position.set(cx, 0, cz); m.castShadow = false; m.receiveShadow = false; parent.add(m);
  return m;
};
const nz2 = (a: number, s: number) => { const h = (k: number) => { const v = Math.sin(k * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); }; const i = Math.floor(a), f = a - i, u = f * f * (3 - 2 * f); return h(i) * (1 - u) + h(i + 1) * u; };
