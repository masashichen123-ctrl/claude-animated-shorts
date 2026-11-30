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

