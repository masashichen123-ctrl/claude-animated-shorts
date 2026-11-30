// Shared set-building kit for "The Great Stink" (owner: sets): material shortcuts, gothic windows, walls with openings,
// benches, sacks, barges, the clock tower. Every builder adds to a Batch (merged per material) in the set's local frame.
import * as THREE from "three";
import * as P from "./paint";
import { ctex, rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, lathe, quad, V, woodM, shiny, plate, slab, lam } from "./build";

export const brickM = (c = "#b4513a") => texM("brick" + c, () => P.brickHD(c));
export const plasterM = (c = "#ecdcb6") => texM("plaster" + c, () => P.plasterHD(c));
export const stoneM = (c = "#d9b67e") => texM("stone" + c, () => P.plasterHD(c));
export const slateM = (c = "#56688a") => texM("slate" + c, () => P.shingleHD(c));
export const ironM = (c = "#3c4048") => texM("iron" + c, () => P.ironHD(c));
export const CREAM = "#efe4c8";
export const GOLD = "#e0b040";
export const GLASS = "#35506e";

/** pointed (equilateral) arch outline of half-width hw, springing at height h, apex h + 1.73 hw (counter-clockwise from the left foot) */
export const gothicPts = (hw: number, h: number, y0 = 0): THREE.Vector2[] => {
  const p: THREE.Vector2[] = [new THREE.Vector2(-hw, y0), new THREE.Vector2(hw, y0), new THREE.Vector2(hw, y0 + h)];
  for (let i = 1; i <= 10; i++) { const a = (Math.PI / 3) * (i / 10); p.push(new THREE.Vector2(-hw + 2 * hw * Math.cos(a), y0 + h + 2 * hw * Math.sin(a))); }
  for (let i = 9; i >= 1; i--) { const a = Math.PI - (Math.PI / 3) * (i / 10); p.push(new THREE.Vector2(hw + 2 * hw * Math.cos(a), y0 + h + 2 * hw * Math.sin(a))); }
  p.push(new THREE.Vector2(-hw, y0 + h));
  return p;
};
export const gothicGeo = (hw: number, h: number) => cached(`goth${hw}_${h}`, () => new THREE.ShapeGeometry(new THREE.Shape(gothicPts(hw, h)), 4));
export const gothicRing = (hw: number, h: number, t = 0.22, d = 0.16) => cached(`gring${hw}_${h}_${t}_${d}`, () => {
  const s = new THREE.Shape(gothicPts(hw + t, h, -0.05)); s.holes.push(new THREE.Path(gothicPts(hw, h, 0)));
  return new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelThickness: 0.015, bevelSize: 0.015, bevelSegments: 1, curveSegments: 4 });
});
/** a pointed window on a wall facing +z (ry = 0) or rotated by ry: glass, stone ring, mullion, sill */
export const gwin = (b: Batch, x: number, y: number, z: number, hw: number, h: number, ry = 0, glass: THREE.Material = col(GLASS), frame: THREE.Material = stoneM("#e6c690"), t = 0.22) => {
  b.add(gothicGeo(hw, h), glass, M4(x, y, z + 0.01, ry));
  b.add(gothicRing(hw, h, t), frame, M4(x, y, z, ry));
  if (h > 1.8) b.add(rbox(0.08, h + 0.6, 0.1, 0.02), frame, M4(x, y + (h + 0.6) / 2 - 0.05, z + 0.06, ry));
  b.add(rbox(2 * hw + 0.6, 0.16, 0.34, 0.04), frame, M4(x, y - 0.08, z + 0.1, ry));
};
/** a window with a see-through opening of `glow` sky colour */
export const skyWin = (b: Batch, x: number, y: number, z: number, hw: number, h: number, ry = 0, c = "#bfe0ff", k = 1.2) =>
  b.add(gothicGeo(hw, h), glow(c, k), M4(x, y, z + 0.01, ry));

/** wall in the plane z = zc facing +z (or -z: dir = -1): between x0..x1, y0..y1, with rectangular openings [cx, hw, y0, y1]; thickness t behind */
export const wallZ = (b: Batch, mat: THREE.Material, x0: number, x1: number, zc: number, y0: number, y1: number, holes: [number, number, number, number][], t = 0.5, dir: 1 | -1 = 1, tile = 2) => {
  const hs = [...holes].sort((a, c) => a[0] - c[0]);
  const zA = dir > 0 ? zc - t : zc, zB = dir > 0 ? zc : zc + t;
  let x = x0;
  for (const [cx, hw, hy0, hy1] of hs) {
    if (cx - hw > x) rb(b, mat, x, cx - hw, y0, y1, zA, zB, 0.02, tile);
    rb(b, mat, cx - hw, cx + hw, y0, hy0, zA, zB, 0.02, tile); rb(b, mat, cx - hw, cx + hw, hy1, y1, zA, zB, 0.02, tile);
    x = cx + hw;
  }
  if (x1 > x) rb(b, mat, x, x1, y0, y1, zA, zB, 0.02, tile);
};
/** the same for a wall in the plane x = xc (facing +x when dir = 1), openings [cz, hw, y0, y1] */
export const wallX = (b: Batch, mat: THREE.Material, z0: number, z1: number, xc: number, y0: number, y1: number, holes: [number, number, number, number][], t = 0.5, dir: 1 | -1 = 1, tile = 2) => {
  const hs = [...holes].sort((a, c) => a[0] - c[0]);
  const xA = dir > 0 ? xc - t : xc, xB = dir > 0 ? xc : xc + t;
  let z = z0;
  for (const [cz, hw, hy0, hy1] of hs) {
    if (cz - hw > z) rb(b, mat, xA, xB, y0, y1, z, cz - hw, 0.02, tile);
    rb(b, mat, xA, xB, y0, hy0, cz - hw, cz + hw, 0.02, tile); rb(b, mat, xA, xB, hy1, y1, cz - hw, cz + hw, 0.02, tile);
    z = cz + hw;
  }
  if (z1 > z) rb(b, mat, xA, xB, y0, y1, z, z1, 0.02, tile);
};

/** a lit window pane + frame bars on a wall facing +z, rectangular */
export const rwin = (b: Batch, x: number, y0: number, y1: number, hw: number, z: number, ry = 0, c = "#bfe0ff", k = 1.15, frame = col(CREAM)) => {
  b.add(new THREE.PlaneGeometry(2 * hw, y1 - y0), glow(c, k), M4(x, (y0 + y1) / 2, z + 0.01, ry));
  rb(b, frame, x - 0.04, x + 0.04, y0, y1, z, z + 0.06, 0.01); rb(b, frame, x - hw, x + hw, (y0 + y1) / 2 - 0.04, (y0 + y1) / 2 + 0.04, z, z + 0.06, 0.01);
};

/** coloured velvet drape (merged) - flat folded sheet from y0 to y1 */
export const drapeGeo = (w: number, h: number, folds = 6, amp = 0.12) => cached(`drape${w}_${h}_${folds}_${amp}`, () => {
  const g = new THREE.PlaneGeometry(w, h, folds * 6, 8), p = g.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < p.count; i++) p.setZ(i, amp * Math.sin((p.getX(i) / w) * folds * Math.PI * 2));
  g.computeVertexNormals();
  return g;
});

/** a Commons-style bench block: tiers rising away from the aisle (side = +1 right of centre, -1 left); returns the seat heights */
export const benchBlock = (b: Batch, side: 1 | -1, x0: number, z0: number, z1: number, rows = 5) => {
  const leather = lam("benchLeather", () => ({ color: "#2f8a4e", map: ctex("leatherTuft", 128, 128, (g) => { g.fillStyle = "#35944f"; g.fillRect(0, 0, 128, 128); g.fillStyle = "rgba(10,60,30,0.35)"; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { g.beginPath(); g.arc(16 + i * 32, 16 + j * 32, 3.5, 0, 7); g.fill(); } }) }));
  const wood = woodM("#6a4226");
  for (let k = 0; k < rows; k++) {
    const xa = x0 + side * k * 1.25, xb = xa + side * 1.25, h = 0.45 + 0.5 * k;
    const lo = Math.min(xa, xb), hi = Math.max(xa, xb);
    rb(b, wood, lo, hi, 0, h, z0, z1, 0.03, 1.5);               // the tier
    rb(b, leather, lo + (side > 0 ? 0.0 : 0.25), hi - (side > 0 ? 0.25 : 0.0), h, h + 0.12, z0 + 0.04, z1 - 0.04, 0.05); // cushion
    const bx = side > 0 ? hi - 0.1 : lo + 0.1;                  // back rail (away from the aisle)
    rb(b, wood, bx - 0.05, bx + 0.05, h, h + 0.8, z0, z1, 0.02, 1.5); rb(b, leather, bx - 0.09 * side - 0.05, bx - 0.09 * side + 0.05, h + 0.2, h + 0.62, z0 + 0.05, z1 - 0.05, 0.03);
  }
};

/** a money sack (tied neck, pound-sign-free: a gold seal disc): at (x,y,z) base, radius r */
export const sackGeo = (r: number) => cached("sack" + r, () => lathe("sack" + r, [[0, 0], [r * 0.85, 0.02], [r * 1.05, r * 0.5], [r * 0.95, r * 1.0], [r * 0.55, r * 1.45], [r * 0.2, r * 1.62], [r * 0.34, r * 1.82], [r * 0.12, r * 1.9], [0, r * 1.88]], 14));

/** gas lamp on an iron post */
export const gasLamp = (b: Batch, x: number, z: number, h = 4, k = 1.6, c = "#ffe2a0") => {
  b.add(rod(V(x, 0, z), V(x, h, z), 0.09, 0.06, 7), ironM("#2a2f36"));
  b.add(cached("lampG", () => new THREE.SphereGeometry(0.3, 12, 10)), glow(c, k), M4(x, h + 0.35, z));
  b.add(cached("lampCap", () => new THREE.ConeGeometry(0.4, 0.3, 8)), ironM("#2a2f36"), M4(x, h + 0.78, z));
};

// ---------------- the clock tower of the palace (cartoon "Big Ben", no numerals) ----------------
const clockTex = () => texM("clockFace", () => ctex("clockFaceT", 256, 256, (g) => {
  g.fillStyle = "#f6efd8"; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = "#2a2430"; g.lineWidth = 5; g.beginPath(); g.arc(128, 128, 118, 0, 7); g.stroke();
  for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; g.lineWidth = i % 3 === 0 ? 10 : 6; g.beginPath(); g.moveTo(128 + Math.cos(a) * 92, 128 + Math.sin(a) * 92); g.lineTo(128 + Math.cos(a) * 112, 128 + Math.sin(a) * 112); g.stroke(); }
  g.lineWidth = 12; g.lineCap = "round"; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.cos(-2.1) * 60, 128 + Math.sin(-2.1) * 60); g.stroke();
  g.lineWidth = 8; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.cos(-0.5) * 90, 128 + Math.sin(-0.5) * 90); g.stroke();
  g.fillStyle = "#2a2430"; g.beginPath(); g.arc(128, 128, 9, 0, 7); g.fill();
}), { });
export const clockTower = (b: Batch, cx: number, zf: number, base: number, scale = 1) => {
  // zf = z of the shaft's front face; the tower stands on the ground y = base
  const S = scale, st = stoneM("#d6c09a"), st2 = stoneM("#c2a272"), sl = slateM("#4c607f");
  const y = (v: number) => base + v * S;
  const w = 3.3 * S, d = 8 * S;
  rb(b, st, cx - w, cx + w, y(0), y(18.6), zf - d, zf, 0.08, 3);                       // the shaft
  for (const sx of [-1, 1]) for (const zz of [zf - d, zf]) rb(b, st2, cx + sx * w - 0.3 * S, cx + sx * w + 0.3 * S, y(0), y(19.2), zz - 0.3 * S, zz + 0.3 * S, 0.05, 3); // corner buttresses
  for (const sx of [-1, 1]) for (const zz of [zf - d + 0.3 * S, zf - 0.3 * S]) b.add(cached("tpin", () => new THREE.ConeGeometry(0.42, 1.8, 6)), st2, M4(cx + sx * w, y(19.2) + 0.9 * S, zz, 0, 0, 0, [S, S, S]));
  for (let k = 0; k < 4; k++) { const yy = 3 + k * 3.6; gwin(b, cx, y(yy), zf + 0.0, 0.42 * S, 1.5 * S, 0, col("#2c4260"), st2, 0.12 * S); }   // slim windows up the shaft
  rb(b, st2, cx - w - 0.2, cx + w + 0.2, y(18.6), y(19.2), zf - d - 0.2, zf + 0.2, 0.05);   // cornice
  // clock stage
  const cw = 3.9 * S;
  rb(b, st, cx - cw, cx + cw, y(19.2), y(24.8), zf - d - 0.5, zf + 0.5, 0.1, 3);
  const face = clockTex();
  for (const [ry, ox, oz] of [[0, 0, zf + 0.52], [Math.PI, 0, zf - d - 0.52], [Math.PI / 2, cx + cw + 0.02, zf - d / 2], [-Math.PI / 2, cx - cw - 0.02, zf - d / 2]] as [number, number, number][]) {
    const px = ry === 0 || ry === Math.PI ? cx : ox, pz = ry === 0 || ry === Math.PI ? oz : oz;
    b.add(new THREE.CircleGeometry(2.25 * S, 32), unlitFace(face), M4(px, y(22.0), pz, ry));
    b.add(cached("clockRing", () => new THREE.TorusGeometry(2.3, 0.26, 8, 32)), shiny(GOLD, 60), M4(px, y(22.0), pz + (ry === 0 ? 0.02 : ry === Math.PI ? -0.02 : 0), ry, 0, 0, [S, S, S]));
    b.add(plate([[-2.0 * S, 0], [2.0 * S, 0], [0, 1.4 * S]], 0.5 * S, 0.04), st2, M4(px + (ry === Math.PI / 2 ? 0.2 : ry === -Math.PI / 2 ? -0.2 : 0), y(24.8), pz + (ry === 0 ? -0.15 : ry === Math.PI ? 0.15 : 0), ry));
  }
  // belfry
  const bw = 3.1 * S;
  rb(b, st, cx - bw, cx + bw, y(24.8), y(29.6), zf - d + 0.4, zf - 0.4, 0.06, 3);
  for (const sx of [-1.4, 0, 1.4]) gwin(b, cx + sx * S, y(25.6), zf - 0.38, 0.5 * S, 2.1 * S, 0, col("#1d2230"), st2, 0.12 * S);
  rb(b, st2, cx - cw - 0.1, cx + cw + 0.1, y(29.6), y(30.3), zf - d - 0.4, zf + 0.4, 0.05);
  // the pyramid roof + gold finial
  b.add(cached("tRoof", () => new THREE.ConeGeometry(1, 1, 4, 1).rotateY(Math.PI / 4)), sl, M4(cx, y(30.3) + 3.7 * S, zf - d / 2, 0, 0, 0, [4.9 * S * 0.98, 7.4 * S, 4.9 * S * 0.98]));
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(cached("tdorm", () => new THREE.ConeGeometry(0.6, 1.6, 4).rotateY(Math.PI / 4)), sl, M4(cx + sx * cw * 0.95, y(30.3) + 0.8 * S, zf - d / 2 + sz * (d / 2 + 0.2), 0, 0, 0, [S, S, S]));
  b.add(rod(V(cx, y(37.6), zf - d / 2), V(cx, y(41.8), zf - d / 2), 0.16 * S, 0.03, 6), shiny(GOLD, 70));
  b.add(cached("fball", () => new THREE.SphereGeometry(0.34, 10, 8)), shiny(GOLD, 70), M4(cx, y(37.7), zf - d / 2, 0, 0, 0, [S, S, S]));
};
const unlitFace = (m: THREE.Material) => {
  const t = (m as THREE.MeshLambertMaterial).map!;
  const key = "unlitClock";
  let u = faceMats.get(key);
  if (!u) { u = new THREE.MeshBasicMaterial({ map: t, color: new THREE.Color(0.96, 0.96, 0.96) }); faceMats.set(key, u); }
  return u;
};
const faceMats = new Map<string, THREE.MeshBasicMaterial>();

// ---------------- barge (Thames sailing barge) ----------------
/** hull along +x (bow at +x): length L, centre at the origin, deck at y = 1.0 */
export const bargeGeo = (b: Batch, L = 14, hullCol = "#3a2c24", sail = "#c86a3a", cargo = true) => {
  const W = 2.2;
  const hull = [[-L / 2, -W * 0.8], [L / 2 - 2.6, -W], [L / 2, 0], [L / 2 - 2.6, W], [-L / 2, W * 0.8]] as [number, number][];
  b.add(slab(hull, -0.5, 1.5, 0.12), woodM(hullCol), M4(0, 0, 0));
  b.add(slab(hull.map(([x, z]) => [x * 0.96, z * 0.9] as [number, number]), 0.98, 0.1, 0.03), woodM("#a98655"), M4(0, 0, 0));
  rb(b, col("#c8302a"), -L / 2 + 0.2, L / 2 - 2.4, 0.55, 0.78, -W * 0.82, -W * 0.78, 0.01);            // red stripe
  rb(b, col("#c8302a"), -L / 2 + 0.2, L / 2 - 2.4, 0.55, 0.78, W * 0.78, W * 0.82, 0.01);
  rb(b, woodM("#7a4a2a"), -L / 2 + 0.8, -L / 2 + 3.6, 1.0, 2.7, -1.2, 1.2, 0.06);                       // deckhouse
  rb(b, col("#7fb0cf"), -L / 2 + 3.58, -L / 2 + 3.64, 1.5, 2.3, -0.7, 0.7, 0.01);
  rb(b, col("#2a2a30"), -L / 2 + 1.4, -L / 2 + 1.8, 2.7, 3.6, 0.3, 0.7, 0.02);                          // chimney
  rb(b, col("#c8302a"), -L / 2 + 0.6, -L / 2 + 3.8, 2.7, 2.95, -1.4, 1.4, 0.04);                                                    // cabin roof
  rb(b, col("#f4efe4"), -L / 2 + 0.2, L / 2 - 2.4, 0.95, 1.12, -W * 0.8, -W * 0.74, 0.01); rb(b, col("#f4efe4"), -L / 2 + 0.2, L / 2 - 2.4, 0.95, 1.12, W * 0.74, W * 0.8, 0.01);   // gunwale stripes
  for (let i = 0; i < 3; i++) for (let j = 0; j < 2 - (i % 2); j++) { rb(b, woodM("#c89a58"), L / 2 - 3.2 + i * 0.0 - 0.6, L / 2 - 1.9, 1.0 + j * 0.62, 1.6 + j * 0.62, -1.2 + i * 0.85, -0.5 + i * 0.85, 0.05); }   // a stack of crates
  b.add(plate([[0, 0], [1.4, 0.4], [0, 0.8]], 0.06, 0.01), col("#d83a2a"), M4(L * 0.08, 10.2, 0));                                                    // the masthead flag
  if (cargo) for (let i = 0; i < 4; i++) rb(b, texM("hayB", () => P.hayHD()), -L / 2 + 4.6 + i * 1.1, -L / 2 + 5.5 + i * 1.1, 1.0, 2.2 - 0.15 * i, -1.0, 1.0, 0.1, 1.5);
  b.add(rod(V(L * 0.08, 1.0, 0), V(L * 0.08, 10.6, 0), 0.13, 0.08, 7), woodM("#5a3a22"));                // mast
  b.add(rod(V(L * 0.08 - 0.3, 3.6, 0), V(L * 0.08 - 0.3 + 6.2, 3.6, 0), 0.07, 0.07, 6), woodM("#5a3a22")); // boom
  const sg = new THREE.PlaneGeometry(1, 1, 6, 4); const p = sg.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < p.count; i++) { const u = p.getX(i) + 0.5, v = p.getY(i) + 0.5; p.setXYZ(i, u * 4.4, 3.6 + v * 5.0 * (1 - 0.55 * u), 0.4 * Math.sin(u * 3) * (0.4 + v)); }
  sg.computeVertexNormals();
  b.add(sg, lam("sail" + sail, () => ({ color: sail, side: THREE.DoubleSide })), M4(L * 0.08 - 0.2, 0, 0));
};

/** soft light shaft quad (additive-looking via a pale transparent material is avoided: unlit pale card on NOINK is made in stage) */
export const rnd = rng;
export { quad };

/** a room shell: floor, four walls, ceiling (no shadows cast, so the window key gets in); walls inward */
export const room = (sh: Batch, x0: number, x1: number, z0: number, z1: number, H: number, floor: THREE.Material, wall: THREE.Material, ceil: THREE.Material, wallFront?: THREE.Material, tile = 2) => {
  sh.add(quad(V(x0, 0, z1), V(x1, 0, z1), V(x1, 0, z0), V(x0, 0, z0), (x1 - x0) / tile, (z1 - z0) / tile), floor);
  sh.add(quad(V(x0, 0, z0), V(x1, 0, z0), V(x1, H, z0), V(x0, H, z0), (x1 - x0) / tile, H / tile), wall);
  sh.add(quad(V(x1, 0, z1), V(x0, 0, z1), V(x0, H, z1), V(x1, H, z1), (x1 - x0) / tile, H / tile), wallFront ?? wall);
  sh.add(quad(V(x0, 0, z1), V(x0, 0, z0), V(x0, H, z0), V(x0, H, z1), (z1 - z0) / tile, H / tile), wall);
  sh.add(quad(V(x1, 0, z0), V(x1, 0, z1), V(x1, H, z1), V(x1, H, z0), (z1 - z0) / tile, H / tile), wall);
  sh.add(quad(V(x0, H, z0), V(x1, H, z0), V(x1, H, z1), V(x0, H, z1), (x1 - x0) / tile, (z1 - z0) / tile), ceil);
};
/** hanging chandelier: ring + glowing bulbs */
export const chandelier = (b: Batch, x: number, y: number, z: number, r = 0.7, k = 1.7) => {
  b.add(rod(V(x, y + 1.3, z), V(x, y, z), 0.03, 0.03, 5), col("#3a3a40"));
  b.add(cached("chand" + r, () => new THREE.TorusGeometry(r, 0.045, 5, 24).rotateX(Math.PI / 2)), shiny(GOLD), M4(x, y - 0.1, z));
  for (let q = 0; q < 8; q++) { const a = (q / 8) * 6.28; b.add(cached("chb", () => new THREE.SphereGeometry(0.1, 8, 6)), glow("#ffe9b0", k), M4(x + Math.cos(a) * r, y + 0.02, z + Math.sin(a) * r)); }
};

/** painted river water (1024 x 512 = 14 m): horizontal ripple arcs, soft sheen bands, glint dashes; seamless in x. kind = murk | clean */
export const riverTex = (kind: "murk" | "clean") => ctex("river_" + kind, 1024, 512, (g, r) => {
  const C = kind === "murk"
    ? { base: "#5b5a36", sheen: "rgba(170,196,200,0.26)", hi: "rgba(222,226,140,0.7)", lo: "rgba(34,30,14,0.38)", dash: "rgba(250,250,225,0.85)", blot: "rgba(120,110,50,0.3)" }
    : { base: "#2a86d6", sheen: "rgba(200,236,255,0.28)", hi: "rgba(196,238,255,0.85)", lo: "rgba(8,58,150,0.35)", dash: "rgba(255,255,255,0.95)", blot: "rgba(70,160,236,0.3)" };
  g.fillStyle = C.base; g.fillRect(0, 0, 1024, 512);
  const wrap = (x: number, w: number, fn: (x: number) => void) => { fn(x); if (x + w > 1024) fn(x - 1024); if (x - w < 0) fn(x + 1024); };
  for (let i = 0; i < 30; i++) { const x = r() * 1024, y = r() * 512, rad = 40 + 90 * r(); wrap(x, rad, (xx) => { const gr = g.createRadialGradient(xx, y, 0, xx, y, rad); gr.addColorStop(0, i % 2 ? C.blot : C.lo); gr.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = gr; g.fillRect(xx - rad, y - rad, 2 * rad, 2 * rad); }); }
  for (let i = 0; i < 9; i++) { const y = r() * 512; g.fillStyle = C.sheen; g.fillRect(0, y, 1024, 6 + 14 * r()); }
  g.lineCap = "round";
  for (let i = 0; i < 120; i++) { const x = r() * 1024, y = r() * 512, rx = 24 + 90 * r(), ry = 3 + 7 * r(); g.strokeStyle = i % 3 ? C.hi : C.lo; g.lineWidth = 2 + 3 * r(); wrap(x, rx, (xx) => { g.beginPath(); g.ellipse(xx, y, rx, ry, 0, Math.PI * (0.1 + 0.2 * r()), Math.PI * (0.8 + 0.1 * r())); g.stroke(); }); }
  for (let i = 0; i < 60; i++) { const x = r() * 1024, y = r() * 512, l = 8 + 26 * r(); g.strokeStyle = C.dash; g.lineWidth = 3; wrap(x, l, (xx) => { g.beginPath(); g.moveTo(xx, y); g.lineTo(xx + l, y); g.stroke(); }); }
});
