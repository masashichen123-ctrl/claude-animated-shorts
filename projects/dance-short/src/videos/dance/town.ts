// The outdoor sets of "The Dancing Plague" (owner: sets): the Strasbourg market square (half-timbered houses, the pink-sandstone
// cathedral, the guildhall with its big doors, the council podium, market stalls, bunting, the stage that is built and torn down),
// the narrow street at dawn, the country road up to the hilltop chapel. All cartoon, no readable words.
import * as THREE from "three";
import * as P from "./paint";
import { ctex, rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, lam, rod, cached, V, groundM, terrain, woodM, shiny, addVeg, hillRing, SetRig, plate, tri } from "./build";
import { SPOT, EV, glide, SetName } from "./story";

export const plasterM = (c: string) => texM("plaster" + c, () => P.plasterHD(c));
export const roofM = (c: string) => texM("roof" + c, () => P.shingleHD(c));
export const BEAM = "#4a2c22";
const beamM = () => woodM("#4a2c22");
const GLASSM = () => col("#3a5578");

const PLASTER = ["#efc06e", "#e8946a", "#f0d6a4", "#e08c80", "#a8cbd0", "#e8cf6a", "#f2b48a", "#c9d8a0"];
const ROOFS = ["#b8502e", "#a8452c", "#c46a36", "#8a4a3a", "#9a3e30"];
const SHUT = ["#c0352e", "#2f6fb5", "#3a8a4e", "#e0a030", "#7a4aa0"];

/** a Batch that places everything through a base matrix (so a builder written for "front on +z" can be rotated) */
const through = (b: Batch, base: THREE.Matrix4): Batch => ({ add: (g: THREE.BufferGeometry, m: THREE.Material, mm?: THREE.Matrix4) => b.add(g, m, mm ? base.clone().multiply(mm) : base) } as unknown as Batch);
const put = (b: Batch, g: THREE.BufferGeometry, m: THREE.Material, base: THREE.Matrix4, lm: THREE.Matrix4) => b.add(g, m, base.clone().multiply(lm));

/** one half-timbered house, front face on local z = 0 facing +z, centred on x = 0, depth d behind; placed at (x, 0, z) yawed ry */
const WARM = ["#f2b450", "#ea8a58", "#f6d27a", "#ee9a84", "#f0c48a", "#e7a05a", "#f4e09a", "#e98f6a"];
export const house = (b: Batch, x: number, z: number, ry: number, w: number, d: number, n: number, seed: number, o: { shop?: boolean; warm?: boolean } = {}) => {
  const r = rng(seed * 13 + 5), base = M4(x, 0, z, ry), B = through(b, base);
  const wallC = o.warm ? WARM[Math.floor(r() * WARM.length)] : PLASTER[Math.floor(r() * PLASTER.length)], wall = plasterM(wallC), beam = beamM(), roofC = ROOFS[Math.floor(r() * ROOFS.length)];
  const shutC = SHUT[Math.floor(r() * SHUT.length)];
  const hs = [3.3, 2.8, 2.7, 2.4];
  let y = 0, ov = 0;
  for (let k = 0; k < n; k++) {
    const h = hs[Math.min(k, 3)], o2 = k === 0 ? 0 : 0.38, zf = (k === 0 ? 0 : ov + o2);
    ov = zf;
    const hw = w / 2 + (k === 0 ? 0 : 0.25 * k);
    rb(B, wall, -hw, hw, y, y + h, -d, zf, 0.05, 2.2);
    // timber frame on the front: sill + head beams, posts, a brace in alternating bays
    rb(B, beam, -hw - 0.04, hw + 0.04, y, y + 0.22, zf - 0.02, zf + 0.12, 0.03);
    rb(B, beam, -hw - 0.04, hw + 0.04, y + h - 0.2, y + h + 0.02, zf - 0.02, zf + 0.14, 0.03);
    const bays = Math.max(2, Math.round(w / 1.8)), bw = (2 * hw) / bays;
    for (let i = 0; i <= bays; i++) rb(B, beam, -hw + i * bw - 0.1, -hw + i * bw + 0.1, y, y + h, zf - 0.02, zf + 0.12, 0.03);
    for (let i = 0; i < bays; i++) {
      const cx = -hw + (i + 0.5) * bw;
      if ((i + k) % 2 === 0) { // diagonal brace in the bay's lower part
        const dx = bw - 0.22, dy = h * 0.42, L = Math.hypot(dx, dy), a = Math.atan2(dy, dx) * (i % 2 ? 1 : -1);
        B.add(rbox(L, 0.16, 0.1, 0.02), beam, M4(cx, y + h * 0.3, zf + 0.09, 0, a));
      }
      if (k === 0 && o.shop && i === Math.floor(bays / 2)) { // a door
        rb(B, col("#5a3420"), cx - 0.55, cx + 0.55, 0, 2.3, zf - 0.02, zf + 0.1, 0.05); B.add(cached("hdoor", () => new THREE.CircleGeometry(0.55, 10, 0, Math.PI)), col("#5a3420"), M4(cx, 2.3, zf + 0.1));
        B.add(cached("hknob", () => new THREE.SphereGeometry(0.07, 6, 5)), shiny("#e0b040", 60), M4(cx + 0.3, 1.1, zf + 0.14));
      } else { // window: glass pane, cream frame, two shutters
        const wy = y + h * 0.58, ww = Math.min(0.46, bw * 0.24), wh = Math.min(0.66, h * 0.24);
        rb(B, col("#f3e8cc"), cx - ww - 0.06, cx + ww + 0.06, wy - wh - 0.06, wy + wh + 0.06, zf + 0.02, zf + 0.09, 0.02);
        rb(B, o.warm ? col("#7fa4d2") : GLASSM(), cx - ww, cx + ww, wy - wh, wy + wh, zf + 0.06, zf + 0.12, 0.01);
        rb(B, col("#f3e8cc"), cx - 0.03, cx + 0.03, wy - wh, wy + wh, zf + 0.09, zf + 0.14, 0.01);
        rb(B, col("#f3e8cc"), cx - ww, cx + ww, wy - 0.03, wy + 0.03, zf + 0.09, zf + 0.14, 0.01);
        const sc = col(SHUT[(Math.floor(seed) + i + k) % SHUT.length]);
        if (o.warm || r() > 0.25) for (const s of [-1, 1]) rb(B, sc, cx + s * (ww + 0.07 + 0.3) - 0.3, cx + s * (ww + 0.07 + 0.3) + 0.3, wy - wh, wy + wh, zf + 0.04, zf + 0.1, 0.02);
        if (k > 0 && (o.warm || r() > 0.5)) rb(B, woodM("#6a4226"), cx - ww - 0.15, cx + ww + 0.15, wy - wh - 0.28, wy - wh - 0.1, zf + 0.06, zf + 0.5, 0.03); // flower box
        if (k > 0 && (o.warm || r() > 0.5)) for (let q = 0; q < 4; q++) B.add(cached("fl", () => new THREE.SphereGeometry(0.1, 6, 5)), col(["#e8455a", "#f2b234", "#ffffff", "#e8455a"][q]), M4(cx - ww + (q + 0.5) * (ww / 2), wy - wh - 0.1, zf + 0.42));
      }
    }
    y += h;
  }
  // gabled roof (ridge along z): a prism through the depth, tiled, overhanging; a plaster gable infill at the front
  const rh = Math.min(w * 0.62, 4.2), hwR = w / 2 + 0.25 * (n - 1) + 0.5;
  const zf = ov;
  B.add(plate([[-hwR, 0], [hwR, 0], [0, rh]], d + zf + 0.7, 0.05), roofM(roofC), M4(0, y, (zf - d) / 2 + 0.2));
  B.add(plate([[-hwR + 0.5, 0], [hwR - 0.5, 0], [0, rh - 0.4]], 0.15, 0.02), wall, M4(0, y + 0.02, zf + 0.2));
  B.add(rbox(0.2, rh, 0.1, 0.02), beam, M4(0, y + rh / 2 - 0.1, zf + 0.3));
  if (r() > 0.4) { rb(B, col("#2a2430"), -0.5, 0.5, y + rh * 0.3, y + rh * 0.62, zf + 0.26, zf + 0.34, 0.03); } // attic hatch
  if (r() > 0.4) rb(B, plasterM("#c9b49a"), w * 0.18, w * 0.18 + 0.7, y + rh * 0.3, y + rh * 1.05, -d * 0.6, -d * 0.6 + 0.7, 0.04); // chimney
  void shutC;
};

// ---------------------------------------------------------------------------------------------------------------------------
// the cathedral: a pink-sandstone west front with a single tall openwork tower and spire (our own cartoon, no inscription)
// ---------------------------------------------------------------------------------------------------------------------------
const sandM = () => plasterM("#dd9484"); const sand2 = () => plasterM("#c97f72");
const gothicFlat = (hw: number, h: number) => cached(`gf${hw}_${h}`, () => {
  const pts: THREE.Vector2[] = [new THREE.Vector2(-hw, 0), new THREE.Vector2(hw, 0), new THREE.Vector2(hw, h)];
  for (let i = 1; i <= 8; i++) { const a = (Math.PI / 3) * (i / 8); pts.push(new THREE.Vector2(-hw + 2 * hw * Math.cos(a), h + 2 * hw * Math.sin(a))); }
  for (let i = 7; i >= 1; i--) { const a = Math.PI - (Math.PI / 3) * (i / 8); pts.push(new THREE.Vector2(hw + 2 * hw * Math.cos(a), h + 2 * hw * Math.sin(a))); }
  pts.push(new THREE.Vector2(-hw, h));
  return new THREE.ShapeGeometry(new THREE.Shape(pts), 3);
});
const lancet = (B: Batch, x: number, y: number, z: number, hw: number, h: number, c = "#26344f") => {
  B.add(gothicFlat(hw + 0.18, h + 0.18), sand2(), M4(x, y - 0.1, z + 0.02)); B.add(gothicFlat(hw, h), col(c), M4(x, y, z + 0.06));
};
export const cathedral = (b: Batch, cx: number, zf: number, S = 0.8) => {
  const B = through(b, M4(cx, 0, zf, 0, 0, 0, [S, S, S])), st = sandM(), st2 = sand2(), roof = roofM("#4a6a8a");
  // west front, x -10..10, height 16, depth 22 (nave behind)
  rb(B, st, -10, 10, 0, 16, -24, 0, 0.1, 2.5);
  for (const sx of [-10, -3.4, 3.4, 10]) rb(B, st2, sx - 0.5, sx + 0.5, 0, 17.4, -0.2, 0.9, 0.1, 2);   // buttresses
  for (const sx of [-10, -3.4, 3.4, 10]) B.add(cached("pinn", () => new THREE.ConeGeometry(0.7, 2.6, 6)), st2, M4(sx, 18.6, 0.35));
  // portals: three pointed doorways with dark doors, gables above
  for (const [px, hw, h] of [[-6.6, 1.5, 4.2], [0, 2.1, 5.4], [6.6, 1.5, 4.2]] as number[][]) {
    B.add(gothicFlat(hw + 0.5, h + 0.5), st2, M4(px, 0, 0.1)); B.add(gothicFlat(hw, h), col("#2e1c16"), M4(px, 0, 0.16));
    B.add(cached("gable" + hw, () => new THREE.ConeGeometry(hw + 0.8, 2.6, 3).rotateZ(0)), st2, M4(px, h + hw * 1.4 + 1.8, 0.2));
  }
  // great rose window: glowing disc + stone ring + spokes
  B.add(cached("roseD", () => new THREE.CircleGeometry(2.3, 28)), glow("#ffd890", 1.15), M4(0, 9.6, 0.1));
  B.add(cached("roseR", () => new THREE.TorusGeometry(2.4, 0.28, 6, 28)), st2, M4(0, 9.6, 0.14));
  for (let k = 0; k < 8; k++) B.add(rbox(0.12, 4.4, 0.1, 0.02), st2, M4(0, 9.6, 0.16, 0, (k * Math.PI) / 8));
  for (const sx of [-6.6, 6.6]) { lancet(B, sx - 1.0, 8.6, 0.1, 0.5, 3.2); lancet(B, sx + 1.0, 8.6, 0.1, 0.5, 3.2); }
  rb(B, st2, -10.3, 10.3, 15.6, 16.3, -0.3, 1.0, 0.06); // cornice
  // the nave roof + a second, shorter gable
  B.add(plate([[-10.4, 0], [10.4, 0], [0, 7]], 24, 0.1), roof, M4(0, 16.3, -12));
  // the tower on the right (x 5.5..9.5 of this local frame stays inside the front; it rises from z -9 .. 0.6 behind the front face)
  const tx = 5.4, tw = 3.7;
  rb(B, st, tx - tw, tx + tw, 16, 30, -9, 0.4, 0.08, 2.5);                        // stage 2 (square)
  for (const sx of [-1, 1]) for (const zz of [-9, 0.4]) rb(B, st2, tx + sx * tw - 0.35, tx + sx * tw + 0.35, 16, 30.8, zz - 0.35, zz + 0.35, 0.06);
  for (const k of [-1.5, 0, 1.5]) { lancet(B, tx + k * 0.9, 19, 0.44, 0.4, 3.4); lancet(B, tx + k * 0.9, 25, 0.44, 0.4, 3.0, "#1c2740"); }
  rb(B, st2, tx - tw - 0.3, tx + tw + 0.3, 30, 30.8, -9.3, 0.7, 0.05);
  // octagonal lantern stage 30.8..40 with tall openings
  B.add(cached("octS", () => new THREE.CylinderGeometry(2.9, 3.2, 9.2, 8, 1)), st, M4(tx, 35.4, -4.3, Math.PI / 8));
  for (let k = 0; k < 8; k++) { const a = (k / 8) * 6.28 + Math.PI / 8 * 0 ; const rx = Math.cos(a) * 3.0, rz = Math.sin(a) * 3.0;
    B.add(cached("octW", () => new THREE.PlaneGeometry(0.9, 4.2)), col("#1c2740", THREE.DoubleSide), M4(tx + rx * 1.02, 35.6, -4.3 + rz * 1.02, -a + Math.PI / 2)); }
  B.add(cached("octC", () => new THREE.CylinderGeometry(3.3, 3.3, 0.6, 8)), st2, M4(tx, 40.1, -4.3, Math.PI / 8));
  // the spire: stacked, tapering octagonal cones with lace rings, four corner spirelets, a gold cross-less finial
  B.add(cached("spire1", () => new THREE.ConeGeometry(2.9, 16, 8, 1)), st, M4(tx, 48.4, -4.3, Math.PI / 8));
  for (const [yy, rr2] of [[42.4, 2.6], [45.4, 2.0], [48.4, 1.5], [51.4, 1.0]] as number[][]) b.add(cached("lace" + rr2, () => new THREE.TorusGeometry(rr2, 0.2, 5, 8).rotateX(Math.PI / 2)), st2, M4(tx, yy, -4.3, Math.PI / 8));
  for (let k = 0; k < 4; k++) { const a = (k / 4) * 6.28 + Math.PI / 4; b.add(cached("spl", () => new THREE.ConeGeometry(0.62, 6.5, 6)), st2, M4(tx + Math.cos(a) * 3.2, 43.4, -4.3 + Math.sin(a) * 3.2)); }
  B.add(cached("fin", () => new THREE.SphereGeometry(0.42, 8, 6)), shiny("#e0b040", 70), M4(tx, 56.6, -4.3));
  B.add(rod(V(tx, 56.5, -4.3), V(tx, 59.5, -4.3), 0.12, 0.03, 5), shiny("#e0b040", 70));
};

// ---------------------------------------------------------------------------------------------------------------------------
// props shared by the outdoor sets
// ---------------------------------------------------------------------------------------------------------------------------
const stripeTex = (a: string, c: string) => texM("stripe" + a + c, () => ctex("stripeT" + a + c, 128, 128, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? c : a; g.fillRect(i * 16, 0, 16, 128); } }), { side: THREE.DoubleSide });
/** a market stall: wooden counter, striped awning on two poles, baskets of produce (front toward +z) */
export const stall = (b: Batch, x: number, z: number, ry: number, k: number) => {
  const base = M4(x, 0, z, ry), B = through(b, base), AW = [["#c0352e", "#f6f0e0"], ["#2f6fb5", "#f2d46a"], ["#3a8a4e", "#f6f0e0"], ["#e08a2a", "#f6f0e0"]][k % 4];
  rb(B, woodM("#8a5a34"), -1.4, 1.4, 0, 0.95, -0.5, 0.5, 0.05);
  for (const sx of [-1.3, 1.3]) B.add(rod(V(sx, 0, -0.45), V(sx, 2.7, -0.45), 0.07, 0.07, 6), woodM("#5a3a22"));
  B.add(plate([[-1.7, 0], [1.7, 0], [1.7, 0.18], [-1.7, 0.18]], 1.6, 0.02), stripeTex(AW[0], AW[1]), M4(0, 2.5, -0.1, 0, 0.0));
  B.add(new THREE.PlaneGeometry(3.4, 1.0), stripeTex(AW[0], AW[1]), M4(0, 2.5, 0.78, 0, 0.0, -0.55));
  for (let q = 0; q < 3; q++) {
    B.add(cached("basket", () => new THREE.CylinderGeometry(0.32, 0.24, 0.3, 10)), woodM("#a8824a"), M4(-0.9 + q * 0.9, 1.1, 0.05));
    B.add(cached("prod", () => new THREE.SphereGeometry(0.28, 8, 6)), col(["#d83a2a", "#e0a030", "#5aa040", "#a04a8a"][(k + q) % 4]), M4(-0.9 + q * 0.9, 1.32, 0.05, 0, 0, 0, [1, 0.6, 1]));
  }
};
/** a bunting garland sagging between two points; triangles in bright colours */
export const bunting = (b: Batch, a: [number, number, number], c: [number, number, number], sag: number, seed: number, n = 14) => {
  const r = rng(seed), cols = ["#e8455a", "#f2c23a", "#3a8ad8", "#ffffff", "#4aaa5a", "#e87a2a"];
  for (let i = 0; i < n; i++) {
    const t = (i + 0.5) / n, x = a[0] + (c[0] - a[0]) * t, y = a[1] + (c[1] - a[1]) * t - sag * 4 * t * (1 - t), z = a[2] + (c[2] - a[2]) * t, yaw = Math.atan2(c[0] - a[0], c[2] - a[2]) - Math.PI / 2;
    b.add(tri(V(-0.3, 0, 0), V(0.3, 0, 0), V(0, -0.62, 0)), col(cols[Math.floor(r() * 6)], THREE.DoubleSide), M4(x, y, z, yaw));
  }
  b.add(rod(V(...a), V(c[0], c[1] - 0.02, c[2]), 0.02, 0.02, 4), col("#4a3a30"));
};
const bench = (b: Batch, x: number, z: number, ry: number) => {
  const B = through(b, M4(x, 0, z, ry)), w = woodM("#9a6a3c"), d = woodM("#5a3a22");
  rb(B, w, -0.95, 0.95, 0.38, 0.46, -0.24, 0.24, 0.02, 1.2); rb(B, w, -0.95, 0.95, 0.7, 0.92, -0.26, -0.2, 0.02, 1.2);
  for (const sx of [-0.8, 0.8]) { rb(B, d, sx - 0.05, sx + 0.05, 0, 0.4, -0.2, 0.2, 0.02); rb(B, d, sx - 0.05, sx + 0.05, 0.4, 0.95, -0.26, -0.18, 0.02); }
};
const fountain = (b: Batch, x: number, z: number) => {
  b.add(cached("fb", () => new THREE.CylinderGeometry(2.4, 2.6, 0.9, 20)), texM("fst", () => P.stoneHD()), M4(x, 0.45, z));
  b.add(cached("fw", () => new THREE.CircleGeometry(2.1, 20).rotateX(-Math.PI / 2)), glow("#6ab4e8", 1.0), M4(x, 0.86, z));
  b.add(cached("fc", () => new THREE.CylinderGeometry(0.3, 0.45, 2.6, 10)), texM("fst", () => P.stoneHD()), M4(x, 1.8, z));
  b.add(cached("fc2", () => new THREE.CylinderGeometry(1.0, 0.3, 0.4, 14)), texM("fst", () => P.stoneHD()), M4(x, 2.5, z));
};

// ---------------------------------------------------------------------------------------------------------------------------
// the market square
// ---------------------------------------------------------------------------------------------------------------------------
const stageParts = () => {
  const [sx, , sz] = SPOT.STAGE, W = SPOT.STAGE_W, D = SPOT.STAGE_D, H = SPOT.STAGE_H, wood = woodM("#b07a46"), dark = woodM("#6a4226");
  const frame = new Batch(), deck = new Batch(), back = new Batch(), flags = new Batch();
  const x0 = sx - W / 2, x1 = sx + W / 2, z0 = sz - D / 2, z1 = sz + D / 2;
  for (const x of [x0, x0 + W / 3, x0 + (2 * W) / 3, x1]) for (const z of [z0, z0 + D / 2, z1]) rb(frame, dark, x - 0.12, x + 0.12, 0, H, z - 0.12, z + 0.12, 0.03);
  for (const z of [z0, z0 + D / 2, z1]) rb(frame, dark, x0, x1, H - 0.3, H - 0.1, z - 0.06, z + 0.06, 0.02);
  for (const k of [0, 1, 2]) { const xa = x0 + (k * W) / 3 + W / 6; rb(frame, dark, xa - 0.05, xa + 0.05, 0.2, H - 0.3, z1 + 0.1, z1 + 0.2, 0.02); }
  rb(deck, wood, x0 - 0.15, x1 + 0.15, H - 0.12, H + 0.08, z0 - 0.1, z1 + 0.25, 0.03, 1.2);
  rb(deck, wood, x0 - 0.15, x1 + 0.15, H - 0.9, H - 0.12, z1 + 0.18, z1 + 0.28, 0.03, 1.2);                // front skirt
  for (let k = 0; k < 4; k++) rb(deck, wood, x0 + W * 0.5 - 1.2 + 0.0, x0 + W * 0.5 + 1.2, H * (0.25 * k), H * (0.25 * k + 0.25), z1 + 0.3 + (3 - k) * 0.35, z1 + 0.3 + (4 - k) * 0.35, 0.02, 1.2); // steps
  rb(back, woodM("#c08a50"), x0, x1, H, H + 5.4, z0 - 0.1, z0 + 0.05, 0.03, 1.2);                           // back wall
  rb(back, col("#c0352e"), x0 + 0.3, x1 - 0.3, H + 3.6, H + 5.0, z0 + 0.04, z0 + 0.12, 0.02);              // red valance
  for (const px of [x0, x1]) rb(back, dark, px - 0.14, px + 0.14, H, H + 6.2, z0 - 0.14, z0 + 0.14, 0.03);
  for (let k = 0; k < 3; k++) rb(back, col(["#f2c23a", "#3a8ad8", "#e8455a"][k]), x0 + 1.2 + k * 3.2, x0 + 3.0 + k * 3.2, H + 0.4, H + 3.2, z0 + 0.04, z0 + 0.1, 0.03);
  bunting(flags, [x0, H + 6.0, z0], [x1, H + 6.0, z0], 0.9, 41, 14); bunting(flags, [x0, H + 6.0, z0], [x0 - 0.2, H + 2.0, z1], 0.5, 42, 6); bunting(flags, [x1, H + 6.0, z0], [x1 + 0.2, H + 2.0, z1], 0.5, 43, 6);
  bunting(flags, [x0, H + 2.0, z1], [x1, H + 2.0, z1], 0.55, 44, 14);
  return { frame, deck, back, flags };
};
export const buildSquare = (): SetRig => {
  const b = new Batch(), rig: SetRig = { name: "square", group: new THREE.Group() }; rig.group.name = "square";
  const cob = groundM("cobbleSq", () => P.cobbleHD());
  terrain(b, cob, -52, 52, -62, 80, 4);
  // back row (z = -30, facing +z)
  const row = (x0: number, x1: number, z: number, ry: number, seed0: number, alongX: boolean) => {
    let p = x0, i = 0; const r = rng(seed0);
    while (p < x1 - 3) {
      const w = 5.2 + 1.8 * r(), n = 3 + Math.floor(r() * 2), d = 9;
      const c = p + w / 2, hx = alongX ? c : z, hz = alongX ? z : c;
      house(b, hx, hz, ry, w, d, n, seed0 * 7 + i, { shop: true }); p += w + 0.15; i++;
    }
  };
  row(-62, -19, -30, 0, 3, true); row(-3, 5, -30, 0, 4, true); row(25, 62, -30, 0, 5, true);
  row(-30, 44, -30, Math.PI / 2, 6, false); // left row: x = -30 facing +x (ry = +90deg: local +z -> world +x)
  { // right row facing -x
    let p = -26; const r = rng(8); let i = 0;
    while (p < 44) { const w = 5.2 + 1.8 * r(), n = 3 + Math.floor(r() * 2); house(b, 30, p + w / 2, -Math.PI / 2, w, 9, n, 90 + i, { shop: true }); p += w + 0.15; i++; }
  }
  // a second skyline of taller roofs behind the back row, and far backdrop
  for (let i = 0; i < 12; i++) house(b, -60 + i * 10.4, -44, 0, 6.5, 8, 4, 200 + i);
  for (let i = 0; i < 6; i++) { house(b, -44, 40 - i * 14, Math.PI / 2, 6.5, 8, 4, 220 + i); house(b, 44, 40 - i * 14, -Math.PI / 2, 6.5, 8, 4, 240 + i); }
  cathedral(b, 15, -30);
  // the guildhall: x -19..-3, z -30, wide stone-and-timber hall with a big arched doorway (doors animate), steps, banners
  const g0 = -19, g1 = -3, gz = -30, gh = 11, st = plasterM("#e8d4a6"), gx = (g0 + g1) / 2;
  rb(b, st, g0, g1, 0, 5.2, gz - 10, gz, 0.1, 2.2);
  rb(b, plasterM("#efc06e"), g0 - 0.2, g1 + 0.2, 5.2, gh, gz - 10, gz + 0.5, 0.06, 2.2);
  for (let i = 0; i <= 8; i++) rb(b, beamM(), g0 + i * 2 - 0.12, g0 + i * 2 + 0.12, 5.2, gh, gz + 0.45, gz + 0.62, 0.03);
  rb(b, beamM(), g0 - 0.2, g1 + 0.2, 5.1, 5.5, gz + 0.4, gz + 0.66, 0.03);
  for (let i = 0; i < 4; i++) { const wx = g0 + 2.2 + i * 4.2; rb(b, col("#f3e8cc"), wx - 0.7, wx + 0.7, 7.1, 9.3, gz + 0.52, gz + 0.62, 0.02); rb(b, GLASSM(), wx - 0.6, wx + 0.6, 7.2, 9.2, gz + 0.62, gz + 0.68, 0.01); }
  b.add(plate([[-8.6, 0], [8.6, 0], [0, 5.2]], 11, 0.06), roofM("#a8452c"), M4(gx, gh, gz - 5));
  rb(b, plasterM("#cdb68a"), gx - 3.1, gx + 3.1, 0, 6.9, gz - 0.1, gz + 0.9, 0.1);                           // doorway surround
  b.add(gothicFlat(2.8, 4.6), col("#3a2a2a"), M4(gx, 0, gz + 0.92));
  b.add(gothicFlat(2.6, 4.5), glow("#ffd58a", 1.25), M4(gx, 0, gz + 0.95));
  for (const px2 of [-1.5, 0, 1.5]) rb(b, col("#6a3a22"), gx + px2 - 0.12, gx + px2 + 0.12, 0, 4.2, gz + 0.96, gz + 1.04, 0.02);
  rb(b, col("#6a3a22"), gx - 2.5, gx + 2.5, 3.0, 3.2, gz + 0.96, gz + 1.04, 0.02);                                   // the lit hall behind the doors
  for (let k = 0; k < 4; k++) rb(b, plasterM("#cdb68a"), gx - 4.6 - k * 0.2, gx + 4.6 + k * 0.2, k * 0.22, k * 0.22 + 0.22, gz + 0.9 + (3 - k) * 0.5, gz + 1.0 + (4 - k) * 0.5, 0.03); // steps
  for (const sx of [-1, 1]) { rb(b, col("#c0352e"), gx + sx * 5.0 - 0.6, gx + sx * 5.0 + 0.6, 2.2, 5.2, gz + 0.9, gz + 0.96, 0.02); b.add(cached("crest", () => new THREE.CircleGeometry(0.34, 10)), col("#f2c23a"), M4(gx + sx * 5.0, 3.9, gz + 0.98)); }
  // the podium (council platform) with steps, red cloth and a banner pole
  const [px, , pz] = SPOT.PODIUM;
  rb(b, woodM("#a8743c"), px - 3.4, px + 3.4, 0, 1.5, pz - 1.6, pz + 1.6, 0.05, 1.2);
  rb(b, col("#c0352e"), px - 3.45, px + 3.45, 0.3, 0.9, pz + 1.55, pz + 1.66, 0.03);
  for (const sx of [-3.3, 3.3]) { rb(b, woodM("#6a4226"), px + sx - 0.1, px + sx + 0.1, 1.5, 4.2, pz - 1.5, pz - 1.3, 0.03); }
  for (let k = 0; k < 3; k++) rb(b, woodM("#a8743c"), px - 3.4 - 0.9 * (k + 1), px - 3.4 - 0.9 * k, 0, 1.5 - 0.5 * (k + 1), pz - 0.6, pz + 0.9, 0.03);
  bunting(b, [px - 3.3, 4.1, pz - 1.4], [px + 3.3, 4.1, pz - 1.4], 0.7, 51, 10);
  fountain(b, -14, 8);
  for (const [bx, bz, br] of [[-1.0, -1.2, 0], [1.6, -1.5, 0], [-8, 4, 0.3], [9, 6, -0.3], [-18, -4, Math.PI / 2], [18, 2, -Math.PI / 2], [4, 14, 0]] as number[][]) bench(b, bx, bz, br);
  // stalls around the edges
  for (let k = 0; k < 5; k++) stall(b, -26.5, 6 + 7 * k - 12, Math.PI / 2, k);
  for (let k = 0; k < 5; k++) stall(b, 26.5, 8 + 7 * k - 14, -Math.PI / 2, k + 2);
  for (let k = 0; k < 3; k++) stall(b, -26 + k * 5, -26, 0, k + 1);
  // garlands of bunting across the square, hung between the house rows
  for (const [k, zz] of [[0, 0], [1, -10], [2, -22]] as number[][]) bunting(b, [-30, 9.2, zz], [30, 9.2, zz - 2], 1.8, 60 + k, 26);
  // linden trees
  addVeg(b, "round", -22, 0, 18, 8, 3, 0); addVeg(b, "round", 23, 0, 12, 9, 5, 0); addVeg(b, "fat", 22, 0, 30, 8, 7, 0); addVeg(b, "round", -23, 0, 32, 8, 9, 0);
  b.build(rig.group, true);
  // the miniature stage of the last shot (a joke: the band again), hidden until shot 11's cut
  const mb = new Batch(), [mx, , mz] = SPOT.MINI;
  rb(mb, woodM("#b07a46"), mx - 2.6, mx + 2.6, 0, 0.5, mz - 1.3, mz + 1.3, 0.04, 1.2);
  for (let k = 0; k < 2; k++) rb(mb, woodM("#b07a46"), mx - 0.7, mx + 0.7, 0.25 * k, 0.25 * k + 0.25, mz + 1.3 + (1 - k) * 0.4, mz + 1.7 + (1 - k) * 0.4, 0.02, 1.2);
  rb(mb, col("#2f78b8"), mx - 2.6, mx + 2.6, 0.5, 3.2, mz - 1.3, mz - 1.15, 0.03);
  for (let k = 0; k < 3; k++) rb(mb, col("#f2c23a"), mx - 2.0 + k * 1.7, mx - 1.6 + k * 1.7, 0.7, 2.1, mz - 1.14, mz - 1.1, 0.02);
  rb(mb, col("#c0352e"), mx - 2.4, mx + 2.4, 2.3, 3.0, mz - 1.15, mz - 1.08, 0.02);
  for (const sx of [-2.6, 2.6]) rb(mb, woodM("#6a4226"), mx + sx - 0.1, mx + sx + 0.1, 0, 3.6, mz - 1.4, mz - 1.2, 0.03);
  bunting(mb, [mx - 2.6, 3.5, mz - 1.3], [mx + 2.6, 3.5, mz - 1.3], 0.5, 81, 9); bunting(mb, [mx - 2.6, 3.5, mz - 1.3], [mx - 2.6, 1.0, mz + 1.3], 0.3, 82, 5); bunting(mb, [mx + 2.6, 3.5, mz - 1.3], [mx + 2.6, 1.0, mz + 1.3], 0.3, 83, 5);
  const mini = new THREE.Group(); mb.build(mini, true); rig.group.add(mini);
  // the guildhall doors: two leaves hinged at the jambs
  const doorB = [new Batch(), new Batch()];
  for (const [i, sx] of [[0, -1], [1, 1]] as number[][]) {
    rb(doorB[i], woodM("#6a4226"), sx < 0 ? 0 : -2.6, sx < 0 ? 2.6 : 0, 0, 4.1, -0.08, 0.08, 0.03);
    for (const yy of [0.8, 2.0, 3.2]) rb(doorB[i], col("#2a2a30"), sx < 0 ? 0.1 : -2.5, sx < 0 ? 2.5 : -0.1, yy, yy + 0.18, 0.06, 0.12, 0.02);
    doorB[i].add(cached("dk", () => new THREE.SphereGeometry(0.12, 8, 6)), shiny("#e0b040", 60), M4(sx < 0 ? 2.2 : -2.2, 1.9, 0.14));
  }
  const doors = [0, 1].map((i) => { const g = new THREE.Group(); doorB[i].build(g, true); g.position.set(gx + (i === 0 ? -2.6 : 2.6), 0, gz + 1.0); rig.group.add(g); return g; });
  // the stage (built / torn down by tick) + bunting
  const sp = stageParts(), sg = { frame: new THREE.Group(), deck: new THREE.Group(), back: new THREE.Group(), flags: new THREE.Group() };
  (Object.keys(sg) as (keyof typeof sg)[]).forEach((k) => { sp[k].build(sg[k], true); rig.group.add(sg[k]); });
  rig.tick = (t, id) => {
    const f = Math.round(t * 30);
    // doors (shot 6): closed until 809, swing open over 18 f with a boom
    const u = id === 6 ? glide((f - EV.DOORS6) / 18) : id === 8 || id === 7 || id === 11 ? 1 : 0, ang = u * 1.35;
    doors[0].rotation.y = ang; doors[1].rotation.y = -ang;
    let fr = false, dk = false, bk = false, fl = false;
    if (id === 6) { fr = f >= EV.CUT6; dk = f >= EV.CUT6 + 4; bk = f >= EV.CUT6 + 7; fl = f >= EV.BUNT6; }
    else if (id === 7) fr = dk = bk = fl = true;
    else if (id === 8) { fr = f < EV.CRASH8; dk = f < EV.CRASH8 - 5; bk = f < EV.TEAR8 + 8; fl = f < EV.TEAR8 + 2; }
    mini.visible = id === 11 && f >= EV.CUTSTAGE11 - 3;
    sg.frame.visible = fr; sg.deck.visible = dk; sg.back.visible = bk; sg.flags.visible = fl;
  };
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------------------
// the narrow street at dawn (shot 2): Frau Troffea's door on the left, the cathedral at the end
// ---------------------------------------------------------------------------------------------------------------------------
export const buildStreet = (): SetRig => {
  const b = new Batch(), rig: SetRig = { name: "street", group: new THREE.Group() }; rig.group.name = "street";
  terrain(b, groundM("cobbleSt", () => P.cobbleHD()), -20, 20, -80, 40, 3);
  const r = rng(21);
  const LH = [[-8, 6.0, 4], [-1.5, 6.4, 3], [5.5, 5.6, 4], [-14, 6, 3], [-20, 6.5, 4], [14, 6, 3], [-28, 6, 3], [-35, 6, 4], [-42, 6.4, 3]];
  // left side (x = -4.5, front facing +x: ry = +90), the door of house at z = -6 is the hero
  let z = 30, i = 0;
  while (z > -62) { const w = 5.0 + 1.9 * r(), n = 3 + Math.floor(r() * 2); house(b, -4.5, z - w / 2, Math.PI / 2, w, 8, n, 300 + i, { shop: Math.abs(z - w / 2 + 6) > 3, warm: true }); z -= w + 0.1; i++; }
  z = 30; i = 0;
  while (z > -62) { const w = 5.0 + 1.9 * r(), n = 3 + Math.floor(r() * 2); house(b, 4.5, z - w / 2, -Math.PI / 2, w, 8, n, 400 + i, { shop: true, warm: true }); z -= w + 0.1; i++; }
  void LH;
  // Frau Troffea's door: a bigger, proper door with a step, in the left wall at z = -6 (houses were laid with a gap check above, so cut a doorway slab over it)
  const dz = SPOT.DOOR[2];
  rb(b, col("#5a3420"), -4.45, -4.3, 0, 2.3, dz - 0.6, dz + 0.6, 0.04);
  b.add(cached("sdoorA", () => new THREE.CircleGeometry(0.6, 10, 0, Math.PI).rotateY(Math.PI / 2)), col("#5a3420"), M4(-4.3, 2.3, dz));
  const gb = new Batch(); gb.add(cached("sdoorG", () => new THREE.PlaneGeometry(1.0, 2.4).rotateY(Math.PI / 2)), glow("#ffdca0", 1.1), M4(-4.28, 1.2, dz));
  rb(b, woodM("#8a5a34"), -4.1, -3.4, 0, 0.18, dz - 0.9, dz + 0.9, 0.03);
  for (const [bx, bz] of [[-1, -1.5], [1, -9.5], [-1, -15.5], [1, 2.5]] as number[][]) { // balconies with solid panels (neighbours lean out of them)
    const x0 = bx * 3.1, x1 = bx * 4.3, lo = Math.min(x0, x1), hi = Math.max(x0, x1);
    rb(b, woodM("#8a5a34"), lo, hi, 3.2, 3.42, bz - 1.1, bz + 1.1, 0.03);
    rb(b, plasterM("#c0352e"), bx * 3.05 - 0.05, bx * 3.05 + 0.05, 3.42, 4.5, bz - 1.1, bz + 1.1, 0.03);
    for (const sz of [-1.1, 1.1]) rb(b, plasterM("#c0352e"), lo, hi, 3.42, 4.5, bz + sz - 0.05, bz + sz + 0.05, 0.03);
    rb(b, woodM("#5a3420"), bx * 3.05 - 0.1, bx * 3.05 + 0.1, 4.45, 4.62, bz - 1.15, bz + 1.15, 0.03);
    for (let q = 0; q < 5; q++) b.add(cached("fl", () => new THREE.SphereGeometry(0.1, 6, 5)), col(["#e8455a", "#f2b234", "#ffffff", "#e8455a", "#f2b234"][q]), M4(bx * 3.05, 4.7, bz - 0.9 + q * 0.45));
  }
  cathedral(b, 1.0, -62, 0.9);
  for (let k = 0; k < 5; k++) bunting(b, [-4.4, 7.5 + 0.6 * (k % 2), 18 - k * 14], [4.4, 7.5 + 0.6 * ((k + 1) % 2), 18 - k * 14], 1.0, 70 + k, 12);
  b.build(rig.group, true);
  const dg = new THREE.Group(); gb.build(dg, false); rig.group.add(dg);
  rig.tick = (t, id) => { dg.visible = id === 2 && t * 30 >= 238; };
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------------------
// the country road and the hilltop chapel (Saint Vitus shrine)
// ---------------------------------------------------------------------------------------------------------------------------
export const hillH = (x: number, z: number) => {
  const dx = x - 7, dz = z + 56, hill = 15 * Math.exp(-(dx * dx + dz * dz) / 900);
  return hill + 0.8 * Math.sin(x * 0.11 + z * 0.07) + 0.5 * Math.sin(x * 0.23 - z * 0.13) - Math.max(0, (z - 40)) * 0.02;
};
export const roadAt = (s: number): [number, number, number] => {
  const R = SPOT.ROAD, n = R.length - 1, u = Math.max(0, Math.min(0.9999, s)) * n, i = Math.floor(u), k = u - i;
  const x = R[i][0] + (R[i + 1][0] - R[i][0]) * k, z = R[i][2] + (R[i + 1][2] - R[i][2]) * k;
  return [x, hillH(x, z) + 0.05, z];
};
export const buildCountry = (): SetRig => {
  const b = new Batch(), rig: SetRig = { name: "country", group: new THREE.Group() }; rig.group.name = "country";
  terrain(b, groundM("pasture", () => P.pastureHD("pastureHD", "#78b44a")), -120, 120, -140, 80, 8, hillH, 3);
  // the road: a dirt ribbon following the waypoints, hugging the terrain
  const pts: THREE.Vector3[] = []; for (let i = 0; i <= 60; i++) { const p = roadAt(i / 60); pts.push(V(p[0], p[1] + 0.06, p[2])); }
  const pos: number[] = [], idx: number[] = [], uv: number[] = [];
  pts.forEach((p, i) => { const q = pts[Math.min(i + 1, pts.length - 1)], pr = pts[Math.max(i - 1, 0)], tx = q.x - pr.x, tz = q.z - pr.z, L = Math.hypot(tx, tz) || 1, nx = -tz / L, nz = tx / L, hw = 2.4;
    pos.push(p.x + nx * hw, p.y, p.z + nz * hw, p.x - nx * hw, p.y, p.z - nz * hw); uv.push(0, i * 0.5, 1, i * 0.5); if (i < pts.length - 1) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); });
  const rg = new THREE.BufferGeometry(); rg.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); rg.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); rg.setIndex(idx); rg.computeVertexNormals();
  b.add(rg, groundM("dirtRoad", () => P.dirtRoadHD()));
  // the chapel on the hilltop (7, ., -56): white walls, red roof, a little bell tower, a dark pointed door
  const cy = hillH(7, -56), ch = M4(7, cy, -56);
  const C = through(b, ch), wall = plasterM("#f6ecd8");
  rb(C, wall, -3.0, 3.0, 0, 4.4, -4.5, 3.5, 0.08, 2); C.add(plate([[-3.5, 0], [3.5, 0], [0, 3.0]], 8.6, 0.06), roofM("#b8502e"), M4(0, 4.4, -0.5));
  rb(C, wall, -1.1, 1.1, 4.4, 9.0, -4.4, -2.2, 0.06, 2); C.add(cached("bellroof", () => new THREE.ConeGeometry(1.7, 2.6, 4).rotateY(Math.PI / 4)), roofM("#b8502e"), M4(0, 10.3, -3.3));
  C.add(gothicFlat(0.5, 1.2), col("#1c2740"), M4(0, 5.6, -2.18)); C.add(gothicFlat(0.5, 1.2), col("#1c2740"), M4(0, 5.6, -2.18));
  C.add(gothicFlat(0.95, 2.2), glow("#ffb85a", 1.1), M4(0, 0, 3.52)); 
  for (const sx of [-1.8, 1.8]) C.add(gothicFlat(0.35, 1.4), glow("#ffd890", 1.05), M4(sx, 1.4, 3.52));
  rb(C, woodM("#8a5a34"), -0.1, 0.1, 11.6, 13.0, -3.4, -3.2, 0.02); rb(C, woodM("#8a5a34"), -0.5, 0.5, 12.2, 12.4, -3.4, -3.2, 0.02);
  // fence and stones, trees, haystacks, a far village on a blue-hazed ridge
  for (let i = 0; i < 10; i++) { const a = -3.2 + i * 0.72, fx = 7 + a * 2.2, fz = -49 + Math.abs(a) * 0.3; rb(b, woodM("#8a6a44"), fx - 0.06, fx + 0.06, hillH(fx, fz), hillH(fx, fz) + 1.1, fz - 0.06, fz + 0.06, 0.02); }
  const r = rng(77);
  for (let i = 0; i < 46; i++) { const x = -90 + r() * 180, z = -110 + r() * 150; if (Math.abs(x - roadAt(Math.max(0, Math.min(1, (40 - z) / 100)))[0]) < 6 && z > -70) continue; if (Math.hypot(x - 7, z + 56) < 10) continue;
    addVeg(b, r() > 0.5 ? "round" : "fat", x, hillH(x, z), z, 5.5 + 3 * r(), 100 + i, 1); }
  for (let i = 0; i < 8; i++) { const x = -30 + 10 * i, z = -10 - 16 * ((i * 5) % 4); b.add(cached("hay", () => new THREE.SphereGeometry(1.4, 10, 8)), texM("hayT", () => P.hayHD()), M4(x + 30, hillH(x + 30, z) + 0.6, z, 0, 0, 0, [1, 0.9, 1])); }
  hillRing(b, 0, -20, 260, 20, 38, 12, "#9db6c4");
  b.build(rig.group, true);
  return rig;
};

export const SETS_TOWN: Record<"square" | "street" | "country", () => SetRig> = { square: buildSquare, street: buildStreet, country: buildCountry };
void lam; void SPOT; void ({} as SetName);
