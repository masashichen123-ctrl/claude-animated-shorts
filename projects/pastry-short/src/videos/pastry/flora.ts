// Generic 3D building blocks of the sets of "The War of the Bucket" (owner: sets): vertex-coloured ground, lumpy rocks, grass tufts and round trees.
// Builders add to a Batch (merged per material) in the caller's local frame.
import * as THREE from "three";
import * as P from "./paint";
import { rng, ctex } from "./paint";
import { Batch, M4, col, texM, glow, rod, cached, V, shiny, lam, warmShade, uvFrom, tri, addVeg, rbox } from "./build";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { NOINK } from "./ink";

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
export const sst = (a: number, b: number, x: number) => { const u = Math.max(0, Math.min(1, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
export const vnoise = (x: number, z: number, s = 0) => { const h = (a: number, b: number) => { const v = Math.sin(a * 127.1 + b * 311.7 + s * 17.3) * 43758.5453; return v - Math.floor(v); }; const ix = Math.floor(x), iz = Math.floor(z), fx = x - ix, fz = z - iz, u = fx * fx * (3 - 2 * fx), w = fz * fz * (3 - 2 * fz); return (h(ix, iz) * (1 - u) + h(ix + 1, iz) * u) * (1 - w) + (h(ix, iz + 1) * (1 - u) + h(ix + 1, iz + 1) * u) * w; };

// ---------------------------------------------------------------- rocks
const lumpGeo = (seed: number) => cached("lump" + seed, () => {
  const g = new THREE.IcosahedronGeometry(1, 3), p = g.attributes.position as THREE.BufferAttribute, v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    const n = vnoise(v.x * 1.6 + seed, v.z * 1.6 - seed, seed) * 0.55 + vnoise(v.x * 3.4 - v.y * 2.1, v.z * 3.4 + seed, seed + 1) * 0.3;
    v.multiplyScalar(0.84 + 0.3 * n + 0.04 * Math.sin(v.y * 9 + seed));
    p.setXYZ(i, v.x, v.y, v.z);
  }
  g.computeVertexNormals();
  return uvFrom(g, (x, y, z) => [(x + z) * 0.6, y * 0.6]);
});
export const rockM = (base = "#8a8478", k = "rock") => texM("rockM" + k + base, () => P.rockHD("rockHDm" + k + base, base));
export const rock = (b: Batch, x: number, y: number, z: number, sx: number, sy: number, sz: number, seed: number, ry = 0, mat?: THREE.Material) => {
  const gg = lumpGeo(seed % 7).clone(); uvFrom(gg, (px, py, pz) => [(px * sx + pz * sz) / 8, (py * sy) / 8]);
  b.add(gg, mat ?? rockM(), M4(x, y, z, ry, 0, 0, [sx, sy, sz]));
};
/** grass tufts scattered in a ring */
export const tufts = (b: Batch, cx: number, cz: number, r0: number, r1: number, n: number, seed: number, hf: (x: number, z: number) => number, size = 1, cols = ["#7fb04e", "#9cc060", "#c9b878"]) => {
  const r = rng(seed), g = cached("tuftM", () => {
    const parts: THREE.BufferGeometry[] = [];
    for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2 + i, h = 0.25 + 0.15 * ((i * 37) % 7) / 7, lean = 0.12 + 0.06 * (i % 3), w = 0.05, dx = Math.cos(a), dz = Math.sin(a); parts.push(tri(V(-dz * w, 0, dx * w), V(dz * w, 0, -dx * w), V(dx * lean, h, dz * lean))); }
    return mergeGeometries(parts, false);
  });
  for (let i = 0; i < n; i++) {
    const a = r() * 6.28, d = r0 + (r1 - r0) * Math.sqrt(r()), x = cx + Math.cos(a) * d, z = cz + Math.sin(a) * d, s = (0.8 + 0.8 * r()) * size;
    b.add(g, col(cols[i % 3], THREE.DoubleSide), M4(x, hf(x, z) - 0.03, z, r() * 6.28, 0, 0, [s * 1.3, s * 1.9, s * 1.3]));
  }
};

// ---------------------------------------------------------------- trees
/** a round street / park tree: trunk + clustered canopy (addVeg "round") */
export const roundTree = (b: Batch, x: number, y: number, z: number, h: number, seed: number, q = 0) => addVeg(b, "round", x, y, z, h, seed, q);
