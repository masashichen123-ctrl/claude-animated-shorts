// The street set of "The Pastry War" (owner: sets): a Mexico City street of 1838 (cobbles, pastel colonial buildings, a long arcade with arches), Remontel's
// charming pastry shop (striped awning, a window of cakes, a croissant plaque, a balcony with flowers), the palace with its balcony and flags, and the
// bistro table in front of the shop: the hook's tray of pastries and the deck piece with the cannon, then the toy war (a fort and a fleet on a blue cloth) and
// Remontel's single cream cake. The tick poses the tray's pastries (they bounce), the cannon recoil, the flags and the toy fleet.
import * as THREE from "three";
import { rng, ctex } from "./paint";
import * as P from "./paint";
import * as Q from "./paint2";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, lathe, V, SetRig, shiny, woodM, quad, tri, uvFrom, buildNoInk } from "./build";
import { brickM, plasterM, stoneM } from "./kit";
import { roundTree, rock } from "./flora";
import { house, MB, wallRun, roundTower } from "./bld";
import { SPOT, FPS, EV, bounce, recoil, windAmp, shipPose, clamp01, glide, lerp } from "./story";
import { Cloth, pole, cannon, warship, croissant, eclair, puff, millefeuille, tart, tray, bistroTable, bigCake, barrel, crateAt } from "./props3d";

const tileM = (c = "#c2552e") => texM("tileRoofM" + c, () => Q.tileRoofHD(c));
const group3 = (fn: (b: Batch) => void) => { const g = new THREE.Group(), b = new Batch(); fn(b); b.build(g, true); return g; };
const PASTEL = ["#f0c27a", "#e0765a", "#eaa89a", "#f4e4b4", "#9ec4d0", "#e9b46a", "#d4825e"];
const TRIM = "#f8f2e2", BLUE = "#2a5db8";

/** a wall panel in the plane z = zf facing +z: x from cx - w/2 to cx + w/2, y y0..y0+H, depth d behind, with an optional round-arched opening */
const archWall = (b: Batch, mat: THREE.Material, cx: number, w: number, y0: number, H: number, zf: number, d: number, hole?: { hw: number; h: number; dx?: number }) => {
  const s = new THREE.Shape(); s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(w / 2, H); s.lineTo(-w / 2, H); s.closePath();
  if (hole) { const p = new THREE.Path(), hx = hole.dx ?? 0; p.moveTo(hx - hole.hw, 0); p.lineTo(hx - hole.hw, hole.h); p.absarc(hx, hole.h, hole.hw, Math.PI, 0, true); p.lineTo(hx + hole.hw, 0); p.closePath(); s.holes.push(p); }
  const g = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: false, curveSegments: 12 });
  uvFrom(g, (x, y, z) => [(x + z) * 0.35, y * 0.35]);
  b.add(g, mat, M4(cx, y0, zf - d));
};
/** a framed window with shutters on a wall facing +z */
const win = (b: Batch, x: number, y: number, z: number, w: number, h: number, shut: string | null, trim = TRIM, glass = "#9ab8d0") => {
  b.add(rbox(w + 0.3, h + 0.3, 0.14, 0.03), col(trim), M4(x, y, z + 0.04));
  b.add(new THREE.PlaneGeometry(w, h), glow(glass, 0.8), M4(x, y, z + 0.13));
  b.add(rbox(0.06, h, 0.05, 0.01), col(trim), M4(x, y, z + 0.16)); b.add(rbox(w, 0.06, 0.05, 0.01), col(trim), M4(x, y + h * 0.1, z + 0.16));
  b.add(rbox(w + 0.5, 0.14, 0.34, 0.03), col(trim), M4(x, y - h / 2 - 0.2, z + 0.2));
  if (shut) for (const sd of [-1, 1]) b.add(rbox(w * 0.52, h + 0.1, 0.06, 0.015), col(shut), M4(x + sd * (w / 2 + w * 0.3), y, z + 0.1));
};
/** a wrought-iron balcony in front of a wall: slab, rail, posts */
const balcony = (b: Batch, x: number, y: number, z: number, w: number, dpt = 1.0, rail = "#2a2a34") => {
  b.add(rbox(w, 0.16, dpt, 0.03), stoneM("#efe2bc"), M4(x, y, z + dpt / 2));
  b.add(rbox(w, 0.06, 0.06, 0.01), col(rail), M4(x, y + 1.05, z + dpt));
  for (const sd of [-1, 1]) b.add(rbox(0.06, 1.05, dpt, 0.01), col(rail), M4(x + sd * (w / 2 - 0.03), y + 0.55, z + dpt / 2));
  for (let k = 0; k <= Math.round(w / 0.28); k++) b.add(rod(V(x - w / 2 + 0.03 + k * (w - 0.06) / Math.round(w / 0.28), y + 0.08, z + dpt), V(x - w / 2 + 0.03 + k * (w - 0.06) / Math.round(w / 0.28), y + 1.05, z + dpt), 0.015, 0.015, 3), col(rail));
};
const flowerBox = (b: Batch, x: number, y: number, z: number, w: number, seed: number) => {
  b.add(rbox(w, 0.3, 0.34, 0.04), woodM("#6a4226"), M4(x, y, z));
  const r = rng(seed);
  for (let k = 0; k < Math.round(w / 0.22); k++) b.add(cached("flb", () => new THREE.SphereGeometry(0.12, 7, 6)), col(["#ff5a7a", "#ffd23a", "#ff8a3a", "#ffffff", "#c86ae0"][Math.floor(r() * 5)]), M4(x - w / 2 + 0.12 + k * 0.22, y + 0.26, z, 0, 0, 0, [1, 0.9, 1]));
  b.add(rbox(w, 0.14, 0.3, 0.03), col("#3f9a3a"), M4(x, y + 0.2, z));
};

export const buildStreet = (): SetRig => {
  const group = new THREE.Group(); group.name = "street";
  const b = new Batch(), r = rng(23);
  const SZ = SPOT.SHOP[2]; // -8: the front plane of the shop row
  // ---------------------------------------------------------------- ground
  b.add(cached("cobbleG", () => { const g = new THREE.PlaneGeometry(260, 120).rotateX(-Math.PI / 2); const uv = g.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 65, uv.getY(i) * 30); return g; }),
    (() => { const m = texM("cobbleHD", () => P.cobbleHD()); m.userData.inkId = 1100; return m; })(), M4(0, 0.0, 30));
  rb(b, stoneM("#d6c9a8"), -70, 70, 0, 0.16, SZ, SZ + 2.3, 0.03, 1.2); // the raised pavement along the shop row
  rb(b, stoneM("#b8ab8e"), -70, 70, 0, 0.18, SZ + 2.3, SZ + 2.5, 0.02, 1.2);
  // ---------------------------------------------------------------- Remontel's shop (x -4.2 .. 4.2), two storeys, butter yellow with blue woodwork
  const wallS = plasterM("#f7e2ac"), H1 = 3.9, HS = 7.4;
  archWall(b, wallS, 0, 8.4, 0, HS, SZ, 8);
  rb(b, col(BLUE), -4.2, 4.2, 0, 0.7, SZ, SZ + 0.12, 0.03);                      // blue plinth
  for (const sx of [-1, 1]) rb(b, col(BLUE), sx * 4.2 - 0.25, sx * 4.2 + 0.25, 0, HS, SZ, SZ + 0.22, 0.04);   // blue corner pilasters
  rb(b, col(BLUE), -4.2, 4.2, H1, H1 + 0.5, SZ, SZ + 0.2, 0.03);                // the fascia above the shop windows
  for (const sx of [-1, 1]) {
    const x = sx * 2.65;
    b.add(rbox(3.2, 2.4, 0.2, 0.04), col(BLUE), M4(x, 1.95, SZ + 0.08));
    b.add(new THREE.PlaneGeometry(2.8, 2.05), glow("#ffffff", 1.18), M4(x, 1.97, SZ + 0.2).multiply(new THREE.Matrix4()));
    b.add(new THREE.PlaneGeometry(2.8, 2.05), texM("shopWinM", Q.shopWindowHD), M4(x, 1.97, SZ + 0.205));
    for (const k of [-0.7, 0.7]) b.add(rbox(0.08, 2.1, 0.08, 0.01), col(BLUE), M4(x + k, 1.97, SZ + 0.24));
    b.add(rbox(3.4, 0.12, 0.5, 0.03), stoneM("#efe2bc"), M4(x, 0.72, SZ + 0.3));
  }
  // the door, a step and a mat
  b.add(rbox(1.9, 3.2, 0.2, 0.04), col(BLUE), M4(0, 1.75, SZ + 0.09)); b.add(rbox(1.5, 2.9, 0.14, 0.03), col("#3f78d0"), M4(0, 1.6, SZ + 0.2));
  b.add(new THREE.PlaneGeometry(1.1, 1.5), glow("#ffe2a0", 1.1), M4(0, 2.0, SZ + 0.28)); b.add(rbox(0.08, 1.5, 0.05, 0.01), col(BLUE), M4(0, 2.0, SZ + 0.31));
  b.add(cached("knob", () => new THREE.SphereGeometry(0.07, 6, 5)), shiny("#e8c040", 80), M4(0.5, 1.4, SZ + 0.33));
  b.add(rbox(2.2, 0.16, 0.7, 0.03), stoneM("#d6cdb8"), M4(0, 0.2, SZ + 0.55));
  // the striped awning: a sloping cloth over the whole front, a scalloped valance, two side flaps
  const AW = texM("awningM", Q.awningHD, { side: THREE.DoubleSide }), aw0 = V(-4.5, 3.55, SZ + 0.2), aw1 = V(4.5, 3.55, SZ + 0.2), aw2 = V(4.5, 2.85, SZ + 2.6), aw3 = V(-4.5, 2.85, SZ + 2.6);
  b.add(quad(aw3, aw2, aw1, aw0, 4, 1), AW);
  b.add(rbox(9.0, 0.5, 0.06, 0.02), AW, M4(0, 2.62, SZ + 2.62)); b.add(rbox(9.0, 0.08, 0.1, 0.02), col("#d3262e"), M4(0, 2.36, SZ + 2.62));
  for (const sx of [-1, 1]) b.add(tri(V(sx * 4.5, 3.55, SZ + 0.2), V(sx * 4.5, 2.85, SZ + 2.6), V(sx * 4.5, 2.5, SZ + 2.6)), col("#fbf8f2", THREE.DoubleSide));
  for (const sx of [-1, 1]) b.add(rod(V(sx * 4.4, 0.1, SZ + 2.55), V(sx * 4.4, 2.8, SZ + 2.55), 0.05, 0.05, 6), col("#2a2a34"));
  // the croissant plaque + gold bracket above the awning; upper floor windows, the balcony with flowers
  b.add(rod(V(0, 4.95, SZ + 0.1), V(0, 4.95, SZ + 0.8), 0.04, 0.04, 5), shiny("#e8c040", 80));
  b.add(new THREE.CircleGeometry(0.95, 28), texM("croissantSignM", Q.croissantSignHD, { side: THREE.DoubleSide }), M4(0, 4.95, SZ + 0.9));
  b.add(cached("ringSign", () => new THREE.TorusGeometry(0.96, 0.06, 6, 28)), shiny("#e8c040", 80), M4(0, 4.95, SZ + 0.9));
  for (const x of [-2.7, 2.7]) win(b, x, 5.85, SZ, 1.2, 1.9, "#2a5db8");
  win(b, 0, 6.1, SZ, 1.4, 2.1, "#2a5db8");
  balcony(b, 0, 4.9, SZ + 0.05, 3.4, 0.9); flowerBox(b, 0, 5.1, SZ + 0.9, 3.0, 5);
  for (const x of [-2.7, 2.7]) flowerBox(b, x, 4.75, SZ + 0.4, 1.7, x + 9);
  // cornice, parapet, a tiled hip behind, a chimney
  rb(b, stoneM("#efe2bc"), -4.6, 4.6, HS, HS + 0.45, SZ - 0.1, SZ + 0.7, 0.05); rb(b, wallS, -4.3, 4.3, HS + 0.45, HS + 1.1, SZ, SZ + 0.3, 0.04);
  rb(b, tileM() as THREE.Material, -4.2, 4.2, HS + 0.5, HS + 1.7, SZ - 8, SZ - 3, 0.05);
  // bunting along the cornice: tricolour pennants (stripes only)
  const bunt = (x0: number, x1: number, y: number, z: number, n: number) => {
    for (let i = 0; i < n; i++) { const t = (i + 0.5) / n, x = x0 + (x1 - x0) * t, sag = -0.5 * Math.sin(Math.PI * t) * 0.9, yy = y + sag; b.add(tri(V(x - 0.17, yy, z), V(x + 0.17, yy, z), V(x, yy - 0.42, z)), col(["#1f3f9a", "#fbf8f2", "#d3262e"][i % 3], THREE.DoubleSide)); }
    b.add(rod(V(x0, y, z), V(x1, y, z), 0.012, 0.012, 3), col("#5a4a3a"));
  };
  bunt(-3.9, 3.9, HS - 0.3, SZ + 0.78, 15);
  // ---------------------------------------------------------------- the row of buildings left (x -22 .. -4.2) and right: a long arcade
  const bay = (cx: number, w: number, ci: number, floors: number) => {
    const c = PASTEL[ci % PASTEL.length], wallM = plasterM(c), Hh = floors * 3.5 + 0.8, dep = 7;
    archWall(b, wallM, cx, w, 0, Hh, SZ, dep);
    rb(b, stoneM("#efe2bc"), cx - w / 2 - 0.1, cx + w / 2 + 0.1, Hh, Hh + 0.4, SZ - 0.1, SZ + 0.5, 0.05); rb(b, wallM, cx - w / 2, cx + w / 2, Hh + 0.4, Hh + 1.0, SZ, SZ + 0.3, 0.04);
    rb(b, col("#6a4a38"), cx - w / 2, cx + w / 2, 0, 0.7, SZ, SZ + 0.1, 0.03);
    for (let f = 0; f < floors; f++) for (const k of [-0.28, 0.28]) win(b, cx + k * w, 2.6 + f * 3.4, SZ, 1.0, 1.7, ["#2f7a58", "#2a5db8", "#6a3a2a"][(ci + f) % 3], TRIM, "#8fb0c8");
    b.add(rbox(1.5, 2.7, 0.2, 0.04), col(["#2a5db8", "#2f7a58", "#7a2a2a"][ci % 3]), M4(cx, 1.4, SZ + 0.1)); b.add(rbox(1.2, 2.4, 0.14, 0.03), col(["#3f78d0", "#3f9a68", "#9a3a2a"][ci % 3]), M4(cx, 1.3, SZ + 0.2));
    if (floors > 1) { balcony(b, cx, 3.5, SZ, w * 0.6, 0.8); flowerBox(b, cx, 3.7, SZ + 0.8, w * 0.5, ci + 30); }
    b.add(tileM("#b84a2a") as THREE.Material && rbox(w, 1.0, 5, 0.05), tileM("#b84a2a"), M4(cx, Hh + 1.1, SZ - 3.5));
  };
  let x = -4.2 - 0.05; for (let i = 0; i < 4; i++) { const w = 6.8 + 1.4 * r(); bay(x - w / 2, w, i + 2, 2 + (i % 2)); x -= w + 0.05; }
  // the arcade on the right (x 4.2 ..): bays of arches on round columns, an upper floor with balconies
  let ax = 4.25; const AR_W = 5.2;
  for (let i = 0; i < 10; i++) {
    const cx = ax + AR_W / 2, c = PASTEL[(i * 3 + 1) % PASTEL.length], wallM = plasterM(c), Hh = 8.2;
    archWall(b, wallM, cx, AR_W, 0, Hh, SZ, 0.9, { hw: 2.05, h: 2.2 });
    // the shell behind the arches: dark inside, a warm lit shop door in every other bay, a floor in tile
    rb(b, wallM, cx - AR_W / 2, cx + AR_W / 2, 0, Hh, SZ - 7, SZ - 3.2, 0.03);
    b.add(rbox(AR_W, 0.1, 3.4, 0.02), texM("tileFloorM", Q.tileFloorHD), M4(cx, 0.1, SZ - 1.7));
    b.add(rbox(AR_W - 0.2, 4.3, 0.1, 0.02), col("#3a2a28"), M4(cx, 2.15, SZ - 3.3));
    b.add(rbox(1.5, 2.7, 0.14, 0.03), col(["#3f78d0", "#3f9a68", "#9a3a2a"][i % 3]), M4(cx + (i % 2 ? 1 : -1), 1.4, SZ - 3.2)); b.add(new THREE.PlaneGeometry(1.0, 1.4), glow("#ffd890", 1.4), M4(cx + (i % 2 ? 1 : -1), 1.7, SZ - 3.12));
    b.add(rbox(AR_W + 0.2, 0.4, 0.5, 0.04), stoneM("#efe2bc"), M4(cx, 4.9, SZ + 0.25));
    win(b, cx - 1.2, 6.4, SZ + 0.88, 1.1, 1.8, ["#2f7a58", "#2a5db8", "#6a3a2a"][i % 3], TRIM, "#8fb0c8"); win(b, cx + 1.2, 6.4, SZ + 0.88, 1.1, 1.8, ["#2f7a58", "#2a5db8", "#6a3a2a"][i % 3], TRIM, "#8fb0c8");
    balcony(b, cx, 5.0, SZ + 0.9, 3.8, 0.8); flowerBox(b, cx, 5.2, SZ + 1.7, 3.4, i + 60);
    rb(b, stoneM("#efe2bc"), cx - AR_W / 2 - 0.1, cx + AR_W / 2 + 0.1, Hh, Hh + 0.4, SZ - 0.1, SZ + 1.5, 0.05); rb(b, wallM, cx - AR_W / 2, cx + AR_W / 2, Hh + 0.4, Hh + 1.1, SZ + 0.6, SZ + 0.9, 0.04);
    b.add(rbox(AR_W, 1.0, 5, 0.05), tileM("#b84a2a"), M4(cx, Hh + 1.1, SZ - 3.5));
    // columns between the arches
    b.add(cached("colS", () => new THREE.CylinderGeometry(0.34, 0.4, 3.4, 12)), stoneM("#f0e4c4"), M4(ax, 1.9, SZ + 0.55)); b.add(rbox(0.95, 0.3, 0.95, 0.05), stoneM("#e8d8b0"), M4(ax, 3.7, SZ + 0.55)); b.add(rbox(0.95, 0.3, 0.95, 0.05), stoneM("#e8d8b0"), M4(ax, 0.15, SZ + 0.55));
    if (i === 9) { b.add(cached("colS", () => new THREE.CylinderGeometry(0.34, 0.4, 3.4, 12)), stoneM("#f0e4c4"), M4(ax + AR_W, 1.9, SZ + 0.55)); }
    ax += AR_W;
  }
  bunt(4.5, 40, 6.9, SZ + 1.9, 60);
  // ---------------------------------------------------------------- the palace with the balcony (x -48 .. -20): red volcanic stone, white frames
  { const PX = SPOT.BALCONY[0], wallP = brickM("#a9462f"), w = 28;
    archWall(b, wallP, PX, w, 0, 10.4, SZ, 9);
    rb(b, stoneM("#f4eddb"), PX - w / 2, PX + w / 2, 0, 0.9, SZ, SZ + 0.15, 0.03); rb(b, stoneM("#f4eddb"), PX - w / 2 - 0.2, PX + w / 2 + 0.2, 10.4, 10.9, SZ - 0.1, SZ + 0.6, 0.05);
    rb(b, stoneM("#f4eddb"), PX - w / 2 - 0.2, PX + w / 2 + 0.2, 4.55, 4.75, SZ, SZ + 0.3, 0.03);
    for (let i = 0; i < 5; i++) { const x = PX - 10.5 + i * 5.25; if (i === 2) continue; b.add(rbox(2.8, 3.4, 0.3, 0.05), stoneM("#f4eddb"), M4(x, 2.2, SZ + 0.12)); b.add(rbox(2.2, 3.0, 0.2, 0.05), col("#2a2026"), M4(x, 1.7, SZ + 0.3)); b.add(cached("pArch", () => new THREE.CylinderGeometry(1.1, 1.1, 0.2, 14, 1, false, 0, Math.PI).rotateX(Math.PI / 2)), col("#2a2026"), M4(x, 3.2, SZ + 0.3)); }
    for (let i = 0; i < 7; i++) { const x = PX - 12.5 + i * 4.16; if (Math.abs(x - PX) < 3.4) continue; win(b, x, 7.7, SZ, 1.3, 2.3, null, "#f4eddb", "#80a0b8"); }
    // the central balcony: a wide white balcony slab, a tall arched door behind it, columns, a pediment
    balcony(b, PX, 5.4, SZ + 0.1, 7.4, 1.6, "#f4eddb");
    b.add(rbox(3.0, 4.2, 0.3, 0.05), stoneM("#f4eddb"), M4(PX, 7.6, SZ + 0.14)); b.add(rbox(2.4, 3.6, 0.2, 0.05), col("#2a2026"), M4(PX, 7.35, SZ + 0.3));
    b.add(cached("pArch2", () => new THREE.CylinderGeometry(1.2, 1.2, 0.2, 14, 1, false, 0, Math.PI).rotateX(Math.PI / 2)), col("#2a2026"), M4(PX, 9.15, SZ + 0.3));
    for (const sx of [-1, 1]) { b.add(cached("pCol", () => new THREE.CylinderGeometry(0.3, 0.34, 4.6, 12)), stoneM("#f4eddb"), M4(PX + sx * 2.3, 7.7, SZ + 0.4)); }
    b.add(cached("pedi", () => new THREE.ShapeGeometry(new THREE.Shape([new THREE.Vector2(-3.3, 0), new THREE.Vector2(3.3, 0), new THREE.Vector2(0, 1.8)]))), stoneM("#f4eddb"), M4(PX, 10.5, SZ + 0.3));
    b.add(rbox(6.6, 0.3, 0.8, 0.05), stoneM("#f4eddb"), M4(PX, 10.2, SZ + 0.4));
    // the bell cote + roof line
    b.add(rbox(1.4, 2.0, 1.0, 0.05), stoneM("#f4eddb"), M4(PX, 12, SZ - 3)); b.add(cached("bellCone", () => new THREE.ConeGeometry(1.2, 1.1, 4)), tileM("#b84a2a"), M4(PX, 13.5, SZ - 3, Math.PI / 4));
    b.add(cached("bellG", () => new THREE.CylinderGeometry(0.34, 0.48, 0.7, 10)), shiny("#d9a83a", 60), M4(PX, 11.8, SZ - 2.6));
  }
  // ---------------------------------------------------------------- street furniture: lamps, tubs of orange trees, a fountain in the middle distance, the far town
  const lamp = (x: number, z: number) => {
    b.add(cached("lampBase", () => new THREE.CylinderGeometry(0.14, 0.2, 0.6, 8)), col("#2a2a30"), M4(x, 0.3, z)); b.add(rod(V(x, 0.5, z), V(x, 4.1, z), 0.07, 0.05, 7), col("#2a2a30"));
    b.add(rbox(0.5, 0.7, 0.5, 0.06), glow("#ffd890", 2.2), M4(x, 4.5, z)); b.add(cached("lampCap", () => new THREE.ConeGeometry(0.42, 0.34, 4)), col("#2a2a30"), M4(x, 5.05, z, Math.PI / 4));
  };
  for (const [lx, lz] of [[-6.6, SZ + 1.8], [8.8, SZ + 2.0], [30, SZ + 2.0], [-24, SZ + 1.9]] as number[][]) lamp(lx, lz);
  for (const [tx, tz, h] of [[-5.9, SZ + 1.5, 4.2], [5.7, SZ + 1.6, 4.0], [14.5, SZ + 2.0, 4.3]] as number[][]) { b.add(cached("tubO", () => new THREE.CylinderGeometry(0.5, 0.42, 0.7, 10)), woodM("#6a4226"), M4(tx, 0.35, tz)); roundTree(b, tx, 0.5, tz, h, Math.round(tx * 3), 0); }
  { const FX = 16, FZ = 18; b.add(lathe("fountain", [[0, 0], [2.6, 0], [2.7, 0.3], [2.4, 0.8], [2.2, 0.8], [2.2, 0.4], [0.5, 0.4], [0.4, 1.4], [1.1, 1.8], [0.2, 1.9], [0, 2.1]], 22), stoneM("#e8dcc0"), M4(FX, 0, FZ)); b.add(cached("fwater", () => new THREE.CylinderGeometry(2.1, 2.1, 0.05, 22)), glow("#7fc4e8", 0.9), M4(FX, 0.62, FZ)); }
  // the far town behind the camera side: low colourful blocks with tile roofs, a cathedral, volcanoes; they only show in wide pans
  for (let i = 0; i < 26; i++) { const xx = -120 + i * 10 + 3 * r(), zz = 70 + 10 * r(), w = 8 + 3 * r(), h = 5 + 5 * r(); b.add(rbox(w, h, 8, 0.1), plasterM(PASTEL[i % PASTEL.length]), M4(xx, h / 2, zz)); b.add(rbox(w + 0.4, 0.6, 8.4, 0.05), tileM("#b84a2a"), M4(xx, h + 0.3, zz)); }
  for (let i = 0; i < 26; i++) { const xx = -120 + i * 10 + 3 * r(), zz = -40 - 6 * r(), w = 8 + 3 * r(), h = 6 + 7 * r(); b.add(rbox(w, h, 8, 0.1), plasterM(PASTEL[(i + 2) % PASTEL.length]), M4(xx, h / 2, zz)); b.add(rbox(w + 0.4, 0.6, 8.4, 0.05), tileM("#b84a2a"), M4(xx, h + 0.3, zz)); }
  { const CX = 50, CZ = -42; b.add(rbox(16, 14, 10, 0.1), plasterM("#f2e6c8"), M4(CX, 7, CZ)); for (const sx of [-1, 1]) { b.add(rbox(4.4, 26, 4.4, 0.1), plasterM("#f2e6c8"), M4(CX + sx * 7, 13, CZ + 5)); b.add(cached("cathCone", () => new THREE.ConeGeometry(3.2, 6, 8)), tileM("#4a8a8a"), M4(CX + sx * 7, 29, CZ + 5)); } b.add(cached("dome", () => new THREE.SphereGeometry(4, 16, 10, 0, 6.3, 0, 1.6)), tileM("#4a8a8a"), M4(CX, 14, CZ)); }
  b.build(group, true);
  // volcanoes
  for (const [px, pz, R, Hh] of [[-90, -150, 90, 120], [60, -190, 110, 150]] as number[][]) {
    const pg = new THREE.ConeGeometry(R, Hh, 20, 6, true), p = pg.attributes.position as THREE.BufferAttribute, cols = new Float32Array(p.count * 3), c = new THREE.Color();
    for (let i = 0; i < p.count; i++) { const y = p.getY(i), t = (y + Hh / 2) / Hh, a = Math.atan2(p.getZ(i), p.getX(i)); c.set(t > 0.6 + 0.04 * Math.sin(a * 6) ? "#fdfeff" : Math.sin(a * 5) > 0 ? "#7a8fc0" : "#8a9dc8"); if (t < 0.2) c.set("#5a8a68"); cols[i * 3] = c.r; cols[i * 3 + 1] = c.g; cols[i * 3 + 2] = c.b; }
    pg.setAttribute("color", new THREE.BufferAttribute(cols, 3)); pg.computeVertexNormals();
    const m = new THREE.Mesh(pg, new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide })); m.position.set(px, Hh / 2 - 6, pz); m.userData.inkId = 1100; group.add(m);
  }

  // ---------------------------------------------------------------- the bistro table and what sits on it
  const TB = SPOT.TABLE, TY = SPOT.TABLE_Y;
  const tb = new Batch(); bistroTable(tb, TB[0], TB[2], 0.95); tb.build(group, true);
  // two little bistro chairs for scale
  for (const [dx, dz, ry] of [[-1.35, 0.3, 1.2], [-0.9, -1.2, 0.6]] as number[][]) {
    const cb = new Batch(), cx = TB[0] + dx, cz = TB[2] + dz;
    cb.add(rbox(0.46, 0.05, 0.46, 0.02), woodM("#8a5a34"), M4(cx, 0.46, cz, ry));
    for (const [sx, sz] of [[-0.2, -0.2], [0.2, -0.2], [-0.2, 0.2], [0.2, 0.2]]) cb.add(rod(V(cx + sx * Math.cos(ry) + sz * Math.sin(ry), 0, cz - sx * Math.sin(ry) + sz * Math.cos(ry)), V(cx + sx * Math.cos(ry) + sz * Math.sin(ry), 0.45, cz - sx * Math.sin(ry) + sz * Math.cos(ry)), 0.02, 0.02, 4), col("#2a2a34"));
    cb.add(rbox(0.46, 0.4, 0.04, 0.02), woodM("#8a5a34"), M4(cx - Math.sin(ry) * 0.22, 0.72, cz - Math.cos(ry) * 0.22, ry));
    cb.build(group, true);
  }
  // the hook: the tray and its pastries (separate meshes: they bounce when the cannon fires)
  const trayG = new THREE.Group(); { const t2 = new Batch(); tray(t2, 0, 0, 0, 0.52); t2.build(trayG, true); }
  trayG.position.set(TB[0], TY + 0.02, TB[2]); group.add(trayG);
  const pastries: { g: THREE.Group; x: number; z: number; y: number }[] = [];
  const addP = (x: number, z: number, y: number, fn: (b: Batch) => void) => { const g = group3(fn); g.position.set(TB[0] + x, TY + 0.02 + 0.045 + y, TB[2] + z); group.add(g); pastries.push({ g, x, z, y }); };
  for (let k = 0; k < 7; k++) { const a = (k / 7) * 6.283 + 0.2; addP(Math.cos(a) * 0.36, Math.sin(a) * 0.36, 0, (bb) => croissant(bb, 0, 0, 0, Math.PI / 2 - a, 1.08)); }
  for (let k = 0; k < 5; k++) { const a = (k / 5) * 6.283 + 0.9; addP(Math.cos(a) * 0.19, Math.sin(a) * 0.19, 0, (bb) => eclair(bb, 0, 0, 0, Math.atan2(-Math.cos(a), -Math.sin(a)), 1.0)); }
  for (let k = 0; k < 3; k++) { const a = (k / 3) * 6.283 + 0.3; addP(Math.cos(a) * 0.085, Math.sin(a) * 0.085, 0, (bb) => puff(bb, 0, 0, 0, 1.1)); }
  addP(0, 0, 0.11, (bb) => puff(bb, 0, 0, 0, 1.0));
  for (let k = 0; k < 5; k++) { const a = (k / 5) * 6.283 + 0.55; addP(Math.cos(a) * 0.45, Math.sin(a) * 0.45, 0, (bb) => (k % 2 ? tart(bb, 0, 0, 0, 0.8) : millefeuille(bb, 0, 0, 0, Math.PI / 2 - a, 1.0))); }
  // the deck piece with the hook's cannon: planks, a rail, a coil of rope, the cannon facing -x
  const deck = new THREE.Group(); deck.position.set(TB[0] + 3.2, 0, TB[2]);
  { const db = new Batch();
    db.add(rbox(3.4, 0.22, 2.8, 0.04), texM("deckM2", Q.deckHD), M4(0.5, 0.11, 0));
    db.add(rbox(0.3, 1.2, 2.9, 0.04), col("#2a2430"), M4(2.2, 0.8, 0)); db.add(rbox(0.12, 0.12, 2.9, 0.03), col("#f4ecd8"), M4(2.2, 1.45, 0));
    db.add(rbox(3.4, 0.5, 0.1, 0.03), col("#2a2430"), M4(0.5, 0.45, 1.45)); db.add(rbox(3.4, 0.08, 0.12, 0.02), col("#f4ecd8"), M4(0.5, 0.72, 1.45));
    db.add(rbox(3.4, 0.5, 0.1, 0.03), col("#2a2430"), M4(0.5, 0.45, -1.45)); db.add(rbox(3.4, 0.08, 0.12, 0.02), col("#f4ecd8"), M4(0.5, 0.72, -1.45));
    db.add(cached("coil", () => new THREE.TorusGeometry(0.22, 0.07, 6, 14).rotateX(Math.PI / 2)), col("#c8a468"), M4(1.5, 0.3, 0.9));
    db.build(deck, true); }
  const hookCan = cannon(deck, 1.0); hookCan.root.position.set(0.5, 0.22, 0); hookCan.root.rotation.y = Math.PI;
  group.add(deck);
  // the finale: Remontel's cream cake, the toy sea cloth with the fort, the toy fleet
  const cakeG = group3((bb) => bigCake(bb, 0, 0, 0, 1.0)); cakeG.position.set(TB[0] - 0.45, TY + 0.02, TB[2] - 0.2); group.add(cakeG);
  const toy = new THREE.Group(); toy.position.set(TB[0] + 0.35, TY + 0.02, TB[2] + 0.05); group.add(toy);
  { const tb2 = new Batch();
    tb2.add(cached("toySeaDisc", () => new THREE.CylinderGeometry(0.5, 0.52, 0.05, 36)), [texM("toySeaM", Q.toySeaHD)].map((m) => m)[0], M4(0, 0.025, 0));
    // the toy fort: a sandstone block with merlons, two towers and a gate, a Mexican flag
    const base = M4(0.0, 0.05, -0.34, 0, 0, 0, [0.04, 0.04, 0.04]);
    wallRun(tb2, base.clone().multiply(M4(0, 0, 0)), 11, 3.4, brickM("#d3b98a"), 1.6);
    for (const sx of [-1, 1]) roundTower(tb2, base.clone().multiply(M4(sx * 5.6, 0, 0)), 1.6, 5.4, brickM("#d3b98a"), tileM("#c2552e"));
    tb2.add(rbox(2.4, 3.0, 0.3, 0.05), col("#3a2a22"), base.clone().multiply(M4(0, 1.5, 0.85)));
    tb2.build(toy, true); }
  const toyFlag = new Cloth("mx", 0.16, 0.11); toyFlag.mesh.position.set(0.0, 0.31, -0.34); toy.add(toyFlag.mesh);
  { const pb = new Batch(); pole(pb, 0.0, 0.05, -0.34, 0.27); pb.build(toy, false); }
  const toyShips = [0, 1, 2, 3].map(() => { const s = warship(toy); s.root.scale.setScalar(0.021); s.root.visible = false; return s; });
  const toyCan = cannon(toy, 0.022); toyCan.root.visible = false;
  // flags: the tricolour from Remontel's upper balcony, two Mexican flags on the palace
  const frShop = new Cloth("fr", 1.7, 1.15); frShop.mesh.position.set(-3.7, 8.0, SZ + 0.9); group.add(frShop.mesh);
  { const pb = new Batch(); pb.add(rod(V(-3.7, 7.0, SZ + 0.3), V(-3.7, 8.7, SZ + 0.9), 0.04, 0.04, 5), col("#e8e0cc")); pb.build(group, false); }
  const PX = SPOT.BALCONY[0], mxP = [0, 1].map((k) => { const c = new Cloth("mx", 3.6, 2.4); c.mesh.position.set(PX + (k ? 5 : -5) - 0.0, 9.6, SZ + 1.1); group.add(c.mesh); return c; });
  { const pb = new Batch(); for (const sx of [-1, 1]) pb.add(rod(V(PX + sx * 5, 6.0, SZ + 0.8), V(PX + sx * 5, 11.2, SZ + 1.1), 0.07, 0.06, 6), col("#e8e0cc")); pb.build(group, true); }
  const flags = [frShop, ...mxP];

  const tick = (t: number, id: number) => {
    const f = Math.round(t * FPS);
    // the hook: the tray + its pastries visible until the flash; bounce at FIRE
    const hook = f < 176;
    trayG.visible = hook; pastries.forEach((p, i) => { p.g.visible = hook; p.g.position.y = TY + 0.02 + 0.045 + p.y + bounce(f, i); p.g.rotation.set(0.12 * Math.sin(f * 0.9 + i) * (bounce(f, i) > 0.01 ? 1 : 0), 0, 0.1 * Math.cos(f * 0.8 + i * 2) * (bounce(f, i) > 0.01 ? 1 : 0)); });
    deck.visible = f < 176;
    hookCan.pivot.position.x = -0.35 * recoil(f) * 1.0 * 1.0;
    // the finale props
    const fin = f >= 1175;
    cakeG.visible = f >= 1262 - 4 && id >= 25; toy.visible = fin;
    toyShips.forEach((s, i) => {
      s.root.visible = fin && (id === 25 || id === 26 || id === 27 || id === 28 || id === 29) && !(id === 27 && i > 1);
      // 25: one frigate sails across the blue cloth; 26: a wall of four; 27: two ships + smoke; 28-29: the whole scene
      const u = glide((f - 1175) / 28), x = id === 25 ? lerp(-0.25, 0.1, u) + (i ? 5 : 0) : id === 26 ? -0.36 + i * 0.24 : id === 27 ? -0.12 + i * 0.3 : -0.3 + i * 0.22;
      const z = id === 25 ? 0.02 : id === 26 ? 0.04 - i * 0.0 : id === 27 ? 0.02 - i * 0.02 : 0.0 + 0.04 * (i % 2);
      s.root.position.set(x, 0.05 + 0.002 * Math.sin(t * 3 + i), z); s.root.rotation.set(0, id === 25 ? 0.15 : id === 26 ? 0.0 : 0.25 - 0.1 * i, 0.02 * Math.sin(t * 2 + i), "YXZ");
      s.cloths.forEach((c, j) => c.update(t, 1.0, i + j));
    });
    toyCan.root.visible = false;
    flags.forEach((c, i) => { c.mesh.visible = true; c.update(t, windAmp(f) * (i ? 1 : 0.9), i * 1.3); });
    toyFlag.update(t, 1.0, 0.5);
    void toyCan; void shipPose; void clamp01; void EV; void ctex; void rock; void house; void MB; void tri; void buildNoInk; void barrel; void crateAt;
  };
  return { name: "street", group, tick };
};
