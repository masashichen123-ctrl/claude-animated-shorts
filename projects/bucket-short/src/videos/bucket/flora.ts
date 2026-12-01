// Generic 3D building blocks of "The Great Moon Hoax" sets (owner: sets): vertex-coloured ground, lumpy rocks, palms, acacias, round trees,
// lunar crystals, flowers, mushrooms and craters, a cloth-free flag pole, the Moon disc with its halo. Builders add to a Batch (merged per
// material) in the caller's local frame.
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
const frondGeo = () => cached("frond", () => {
  // a drooping palm frond: a tapering blade bent down, 7 leaflet pairs
  const parts: THREE.BufferGeometry[] = [];
  const N = 8;
  for (let i = 0; i < N; i++) {
    const t0 = i / N, t1 = (i + 1) / N, p = (t: number) => V(t * 2.6, 0.55 * Math.sin(t * 2.2) - 0.9 * t * t, 0);
    const a = p(t0), c = p(t1), w0 = 0.34 * Math.sin(Math.PI * Math.min(1, t0 * 1.3 + 0.1)), w1 = 0.34 * Math.sin(Math.PI * Math.min(1, t1 * 1.3 + 0.1));
    parts.push(tri(V(a.x, a.y, -w0 * 0.5), V(c.x, c.y - 0.04, -w1), V(c.x, c.y, 0)), tri(V(a.x, a.y, w0 * 0.5), V(c.x, c.y, 0), V(c.x, c.y - 0.04, w1)));
  }
  return mergeGeometries(parts, false);
});
/** a palm: a leaning ringed trunk, a crown of drooping fronds and a few coconuts */
export const palm = (b: Batch, x: number, y: number, z: number, h: number, seed: number, lean = 0.12) => {
  const r = rng(seed * 13 + 5), ry = r() * 6.28, top = V(x + Math.cos(ry) * lean * h, y + h, z + Math.sin(ry) * lean * h);
  const trunkM = col("#a8825a"), ringM = col("#8a6a44"), frM = [col("#4aa04a", THREE.DoubleSide), col("#5ab456", THREE.DoubleSide)];
  const mid = V((x + top.x) / 2 + Math.cos(ry + 1.5) * 0.12 * h, y + h * 0.5, (z + top.z) / 2 + Math.sin(ry + 1.5) * 0.12 * h);
  b.add(rod(V(x, y - 0.1, z), mid, 0.06 * h, 0.05 * h, 8), trunkM); b.add(rod(mid, top, 0.05 * h, 0.04 * h, 8), trunkM);
  for (let k = 1; k < 9; k++) { const t = k / 9, p = k < 5 ? V(x + (mid.x - x) * (t * 2), y + (mid.y - y) * (t * 2), z + (mid.z - z) * (t * 2)) : V(mid.x + (top.x - mid.x) * ((t - 0.5) * 2), mid.y + (top.y - mid.y) * ((t - 0.5) * 2), mid.z + (top.z - mid.z) * ((t - 0.5) * 2)); b.add(cached("palmring", () => new THREE.TorusGeometry(1, 0.22, 4, 8).rotateX(Math.PI / 2)), ringM, M4(p.x, p.y, p.z, 0, 0, 0, [0.055 * h, 0.5, 0.055 * h])); }
  const n = 9, s = h * 0.2;
  for (let i = 0; i < n; i++) b.add(frondGeo(), frM[i % 2], M4(top.x, top.y, top.z, (i / n) * Math.PI * 2 + r() * 0.4, 0.1 * (r() - 0.5), 0, [s * (0.9 + 0.3 * r()), s * (0.9 + 0.3 * r()), s * (0.9 + 0.3 * r())]));
  for (let i = 0; i < 3; i++) b.add(cached("coco", () => new THREE.SphereGeometry(0.16, 8, 6)), col("#6a4a2c"), M4(top.x + Math.cos(i * 2.1) * 0.28, top.y - 0.25, top.z + Math.sin(i * 2.1) * 0.28));
};
/** a flat-topped savanna acacia */
export const acacia = (b: Batch, x: number, y: number, z: number, h: number, seed: number) => {
  const r = rng(seed * 7 + 3), lean = (r() - 0.5) * 0.3;
  b.add(rod(V(x, y - 0.1, z), V(x + lean * h, y + h * 0.78, z), 0.045 * h, 0.03 * h, 7), col("#7a5a3a"));
  const lobe = cached("acLobe", () => new THREE.SphereGeometry(1, 12, 8));
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * 6.28 + r(), d = 0.26 * h * (i ? 1 : 0.2);
    b.add(lobe, col(["#7aa83e", "#8cb84a", "#6a9a36"][i % 3]), M4(x + lean * h + Math.cos(a) * d, y + h * (0.84 + 0.02 * r()), z + Math.sin(a) * d, 0, 0, 0, [0.24 * h, 0.075 * h, 0.24 * h]));
  }
};

// ---------------------------------------------------------------- the Moon, its halo, stars
/** a painted cartoon Moon disc (square canvas): warm yellow with a lit rim, craters with soft shading, a few bright marks */
export const moonTex = (key = "moonDisc", base = "#ffe27a") => ctex(key, 1024, 1024, (g, r) => {
  const S = 1024, c = S / 2;
  const gr = g.createRadialGradient(c - 70, c - 80, 20, c, c, c);
  gr.addColorStop(0, "#fffbd8"); gr.addColorStop(0.55, base); gr.addColorStop(1, "#f4c85a");
  g.fillStyle = gr; g.beginPath(); g.arc(c, c, c - 2, 0, 6.283); g.fill();
  g.save(); g.beginPath(); g.arc(c, c, c - 2, 0, 6.283); g.clip();
  const crater = (x: number, y: number, rad: number) => {
    g.fillStyle = "rgba(214,170,72,0.42)"; g.beginPath(); g.ellipse(x, y, rad, rad * 0.92, 0, 0, 6.283); g.fill();
    g.fillStyle = "rgba(255,250,222,0.7)"; g.beginPath(); g.ellipse(x - rad * 0.18, y - rad * 0.2, rad * 0.78, rad * 0.7, 0, 0, 6.283); g.fill();
    g.strokeStyle = "rgba(196,142,50,0.55)"; g.lineWidth = 6; g.beginPath(); g.ellipse(x, y, rad, rad * 0.92, 0, 0.7, 3.5); g.stroke();
  };
  for (const [x, y, rad] of [[360, 330, 110], [640, 300, 70], [700, 560, 130], [380, 650, 80], [520, 480, 52], [250, 520, 46], [610, 780, 74], [800, 400, 40], [470, 860, 44], [300, 220, 40], [830, 700, 52]] as number[][]) crater(x, y, rad);
  for (let i = 0; i < 40; i++) { g.fillStyle = "rgba(255,255,255,0.25)"; g.beginPath(); g.arc(r() * S, r() * S, 4 + r() * 8, 0, 6.283); g.fill(); }
  // a soft shaded limb on the lower right
  const sh = g.createRadialGradient(c - 150, c - 170, c * 0.5, c - 150, c - 170, c * 1.55);
  sh.addColorStop(0, "rgba(220,160,50,0)"); sh.addColorStop(1, "rgba(220,150,50,0.38)");
  g.fillStyle = sh; g.fillRect(0, 0, S, S);
  g.restore();
});
const haloTexM = () => ctex("moonHalo", 256, 256, (g) => {
  const im = g.createImageData(256, 256);
  for (let y = 0; y < 256; y++) for (let x = 0; x < 256; x++) {
    const u = Math.hypot(x - 127.5, y - 127.5) / 128, a = (0.5 * Math.exp(-((u / 0.62) ** 2)) + 0.3 * Math.exp(-((u / 0.9) ** 2))) * (1 - Math.min(1, Math.max(0, (u - 0.85) / 0.15)));
    const i = (y * 256 + x) * 4; im.data[i] = 255; im.data[i + 1] = 226; im.data[i + 2] = 150; im.data[i + 3] = Math.round(255 * Math.min(1, a));
  }
  g.putImageData(im, 0, 0);
});
/** the Moon as a group: a glowing disc facing +z (radius R) and a soft additive halo behind it; position the group where you want it */
export const moon = (R: number, key = "moonDisc", base = "#ffd96a", k = 1.15) => {
  const grp = new THREE.Group();
  const disc = new THREE.Mesh(new THREE.CircleGeometry(R, 64), new THREE.MeshBasicMaterial({ map: moonTex(key, base), color: new THREE.Color(k, k, k), transparent: false, alphaTest: 0.5, side: THREE.DoubleSide, fog: false }));
  disc.userData.inkId = 3300;
  grp.add(disc);
  const halo = new THREE.Mesh(new THREE.PlaneGeometry(R * 3.2, R * 3.2), new THREE.MeshBasicMaterial({ map: haloTexM(), fog: false, depthWrite: false, transparent: true, blending: THREE.AdditiveBlending, opacity: 0.55, side: THREE.DoubleSide }));
  halo.position.z = -2.5; halo.layers.set(NOINK); halo.renderOrder = 5;
  grp.add(halo);
  return { group: grp, disc, halo };
};
/** a scatter of small star sparkles on a sphere shell around the origin (above the horizon), merged into one mesh on the no-ink layer */
export const stars = (parent: THREE.Object3D, n: number, R: number, seed: number, size = 1.0, k = 1.6) => {
  const r = rng(seed), parts: THREE.BufferGeometry[] = [];
  for (let i = 0; i < n; i++) {
    const a = r() * 6.283, el = (0.04 + 0.96 * Math.pow(r(), 0.8)) * 1.4, s = (0.5 + r() * 1.1) * size * (R / 400) * 1.7;
    const dir = V(Math.cos(a) * Math.cos(el), Math.sin(el), Math.sin(a) * Math.cos(el)).normalize();
    const g = new THREE.BufferGeometry(), up = Math.abs(dir.y) > 0.95 ? V(1, 0, 0) : V(0, 1, 0), rt = new THREE.Vector3().crossVectors(up, dir).normalize(), u = new THREE.Vector3().crossVectors(dir, rt);
    const c = dir.clone().multiplyScalar(R), P = (sx: number, sy: number) => c.clone().addScaledVector(rt, sx * s).addScaledVector(u, sy * s);
    const pts = [P(0, 1.5), P(0.28, 0.28), P(1.5, 0), P(0.28, -0.28), P(0, -1.5), P(-0.28, -0.28), P(-1.5, 0), P(-0.28, 0.28)];
    const pos: number[] = [];
    for (let j = 0; j < 8; j++) { const A = pts[j], B = pts[(j + 1) % 8]; pos.push(c.x, c.y, c.z, A.x, A.y, A.z, B.x, B.y, B.z); }
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute("uv", new THREE.Float32BufferAttribute(new Float32Array((pos.length / 3) * 2), 2));
    g.setAttribute("normal", new THREE.Float32BufferAttribute(pos.map((_, q) => (q % 3 === 0 ? dir.x : q % 3 === 1 ? dir.y : dir.z)), 3));
    parts.push(g);
  }
  const m = new THREE.Mesh(mergeGeometries(parts, false), new THREE.MeshBasicMaterial({ color: new THREE.Color(k, k, k * 0.95), side: THREE.DoubleSide, fog: false }));
  m.layers.set(NOINK); m.frustumCulled = false; m.renderOrder = -0.6;
  parent.add(m);
  return m;
};

// ---------------------------------------------------------------- lunar fantasy
const CRYSTAL = ["#d4287c", "#12a6c8", "#6a38d8", "#dc9a10", "#18b070"];
/** a cluster of faceted crystal spires (bright glossy colours, a pale glow tip) */
export const crystals = (b: Batch, x: number, y: number, z: number, s: number, seed: number, n = 5) => {
  const r = rng(seed);
  const spire = cached("spire", () => { const g = new THREE.ConeGeometry(0.5, 1, 6, 1).translate(0, 0.5, 0); const base = new THREE.CylinderGeometry(0.5, 0.5, 0.6, 6).translate(0, 0.3, 0); const top = new THREE.ConeGeometry(0.5, 0.7, 6).translate(0, 0.95, 0); void g; return mergeGeometries([base.toNonIndexed(), top.toNonIndexed()], false); });
  for (let i = 0; i < n; i++) {
    const h = s * (0.8 + r() * 1.6) * (i === 0 ? 1.5 : 1), w = s * (0.3 + r() * 0.3), a = r() * 6.28, d = i ? s * (0.5 + r() * 0.8) : 0, tilt = (r() - 0.5) * 0.5;
    b.add(spire, col(CRYSTAL[(((i + seed) % 5) + 5) % 5]), M4(x + Math.cos(a) * d, y, z + Math.sin(a) * d, r() * 6.28, tilt, (r() - 0.5) * 0.4, [w * 2.2, h / 1.3, w * 2.2]));
  }
};
/** a big fantasy flower: stem, leaves, petals around a bright centre */
export const flower = (b: Batch, x: number, y: number, z: number, h: number, seed: number) => {
  const r = rng(seed * 5 + 1), petals = ["#e8508a", "#e8b020", "#e8702a", "#8a58e8", "#f2eef8"][((seed % 5) + 5) % 5], centre = ((seed % 5) + 5) % 5 === 1 ? "#e8582a" : "#f0c020";
  const lean = (r() - 0.5) * 0.2;
  b.add(rod(V(x, y, z), V(x + lean * h, y + h, z), 0.035 * h, 0.03 * h, 5), col("#4aa04e"));
  for (const sd of [-1, 1]) b.add(cached("leafF", () => new THREE.SphereGeometry(1, 8, 5)), col("#58b458"), M4(x + sd * 0.14 * h, y + h * 0.35, z, 0, sd * 0.7, 0, [0.16 * h, 0.04 * h, 0.07 * h]));
  const cx = x + lean * h, cy = y + h;
  for (let i = 0; i < 7; i++) b.add(cached("petal", () => new THREE.SphereGeometry(1, 8, 6)), col(petals), M4(cx + Math.cos(i * 0.898) * 0.2 * h, cy + 0.02 * h, cz(z, i, h), 0, 0, 0, [0.12 * h, 0.04 * h, 0.12 * h]));
  b.add(cached("fcen", () => new THREE.SphereGeometry(1, 10, 8)), col(centre), M4(cx, cy + 0.04 * h, z, 0, 0, 0, [0.1 * h, 0.07 * h, 0.1 * h]));
};
const cz = (z: number, i: number, h: number) => z + Math.sin(i * 0.898) * 0.2 * h;
/** a glowing mushroom: cream stem, a spotted cap in a bright colour */
export const mushroom = (b: Batch, x: number, y: number, z: number, h: number, c: string) => {
  b.add(rod(V(x, y, z), V(x, y + h * 0.7, z), 0.09 * h, 0.07 * h, 7), col("#f6ecd8"));
  b.add(cached("cap", () => new THREE.SphereGeometry(1, 12, 6, 0, 6.283, 0, 1.6)), col(c), M4(x, y + h * 0.66, z, 0, 0, 0, [0.34 * h, 0.3 * h, 0.34 * h]));
  for (let i = 0; i < 4; i++) b.add(cached("spot", () => new THREE.SphereGeometry(1, 6, 4)), col("#fffaf0"), M4(x + Math.cos(i * 1.6) * 0.2 * h, y + h * (0.84 - 0.04 * (i % 2)), z + Math.sin(i * 1.6) * 0.2 * h, 0, 0, 0, [0.05 * h, 0.03 * h, 0.05 * h]));
};
/** a crater: a raised rim ring and a darker bowl, on the ground at (x, z) */
export const crater = (b: Batch, x: number, y: number, z: number, R: number, rimMat: THREE.Material, bowlMat: THREE.Material) => {
  b.add(cached("craterRim", () => new THREE.TorusGeometry(1, 0.16, 8, 28).rotateX(Math.PI / 2)), rimMat, M4(x, y + 0.04, z, 0, 0, 0, [R, R * 0.9, R]));
  b.add(cached("craterBowl", () => new THREE.CircleGeometry(1, 28).rotateX(-Math.PI / 2)), bowlMat, M4(x, y + 0.03, z, 0, 0, 0, [R * 0.96, 1, R * 0.96]));
};
void glow; void shiny; void rbox;
