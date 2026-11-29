// The pigeon LOFT at golden hour and the window LEDGE in the sun (owner: sets).
// LOFT: a cosy wooden loft: planked walls, straw floor and bales, a wall of nest cubbies, perches, a peg board with three hooks, a big
//   arched opening glowing gold on the right (low warm sun, blue shadows).
// LEDGE: a stone parapet / window ledge high over a sunny city: a moulded slab, blocks below, a distant skyline; open blue sky.
import * as THREE from "three";
import * as P from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, V, quad, ground, woodM, shiny, hillRing, SetRig } from "./build";
import { SPOT } from "./story";
import { brassM, steelD } from "./mat";
import { plasterM, Hole } from "./setkit";
import { room, pendant, floorWood, toyMissile } from "./kit2";

export const buildLoft = (): SetRig => {
  const group = new THREE.Group(), sh = new Batch(), cb = new Batch(), b = new Batch();
  const X0 = -4.2, X1 = 4.2, Z0 = -5.0, Z1 = 4.0, H = 3.5;
  const plank = texM("loftPlank", () => P.oldWoodHD("#b98a54")), dark = woodM("#6a4228");
  const door: Hole = { u0: 1.0, u1: 4.6, v0: 0.0, v1: 3.0, arch: true };
  const pl = room(sh, cb, { X0, X1, Z0, Z1, H, back: plank, left: plank, right: plank, front: plank, floor: texM("loftStraw", () => P.hayHD()), ceil: dark, holes: { right: [door] }, tile: 2, floorTile: 1.5 });
  // the arched opening: a gold sky pane, a thick timber frame
  const mid = (door.u0 + door.u1) / 2;
  sh.add(new THREE.PlaneGeometry(3.8, 3.4).translate(mid, 1.55, -0.45), glow("#ffc268", 2.3), pl.right);
  for (const x of [door.u0 - 0.1, door.u1 + 0.05]) sh.add(rbox(0.16, 3.1, 0.3, 0.02).translate(x, 1.5, 0.0), dark, pl.right);
  // the nest-cubby wall: three rows of six, each with straw
  for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) {
    const x = -3.9 + c * 0.7 + 0.35, y = 0.3 + r * 0.72;
    rb(b, woodM("#8a5a34"), x - 0.35, x + 0.35, y, y + 0.05, Z0, Z0 + 0.55, 0.01); rb(b, woodM("#8a5a34"), x - 0.35, x - 0.31, y, y + 0.72, Z0, Z0 + 0.55, 0.01);
    rb(b, col("#2a1c18"), x - 0.31, x + 0.31, y + 0.05, y + 0.7, Z0 + 0.0, Z0 + 0.04, 0.005);
    b.add(cached("strawNest", () => new THREE.SphereGeometry(0.2, 10, 6).scale(1.4, 0.4, 1)), col(["#e0c060", "#d8b050", "#e8cc70"][(r + c) % 3]), M4(x, y + 0.09, Z0 + 0.28));
  }
  rb(b, woodM("#8a5a34"), 3.9 - 0.0, 3.95, 0.3, 2.45, Z0, Z0 + 0.55, 0.01);
  // perches (horizontal dowels across the loft), the peg board with three hooks
  for (const [y, z] of [[1.0, -1.6], [1.6, -2.6], [2.3, -3.4]] as [number, number][]) { b.add(rod(V(-3.8, y, z), V(3.8, y, z), 0.03, 0.03, 6), woodM("#b88a54")); for (const x of [-3.8, 3.8]) rb(b, dark, x - 0.04, x + 0.04, y - 0.5, y + 0.05, z - 0.04, z + 0.04, 0.01); }
  const PG = SPOT.PEGS;
  rb(b, woodM("#7a4a2a"), PG[0] - 0.2, PG[0] + 1.3, PG[1] - 0.25, PG[1] + 0.3, Z0, Z0 + 0.07, 0.02);
  for (let k = 0; k < 3; k++) { b.add(rod(V(PG[0] + 0.1 + k * 0.45, PG[1] + 0.05, Z0 + 0.07), V(PG[0] + 0.1 + k * 0.45, PG[1] + 0.05, Z0 + 0.24), 0.025, 0.025, 6), brassM()); b.add(cached("pegBall", () => new THREE.SphereGeometry(0.04, 8, 6)), brassM(), M4(PG[0] + 0.1 + k * 0.45, PG[1] + 0.05, Z0 + 0.25)); }
  // bales, a seed sack, a water dish, a ladder
  for (const [x, z, ry] of [[-2.8, 1.2, 0.2], [-2.1, 1.0, -0.3], [3.0, -1.6, 0.1]] as [number, number, number][]) { b.add(rbox(1.0, 0.55, 0.6, 0.06).translate(0, 0.28, 0), col("#e0b858"), M4(x, 0, z, ry)); b.add(rbox(1.02, 0.04, 0.62, 0.01), col("#a8803a"), M4(x, 0.18, z, ry)); b.add(rbox(1.02, 0.04, 0.62, 0.01), col("#a8803a"), M4(x, 0.38, z, ry)); }
  b.add(cached("dish", () => new THREE.CylinderGeometry(0.22, 0.18, 0.08, 14)), col("#6aa8d8"), M4(0.8, 0.05, 1.2));
  for (const x of [-0.2, 0.2]) b.add(rod(V(-3.9 + x, 0, 1.5), V(-3.5 + x, 2.4, 1.5), 0.04, 0.04, 6), dark);
  for (let k = 0; k < 6; k++) b.add(rod(V(-3.88 + k * 0.07, 0.35 + k * 0.38, 1.5), V(-3.5 + k * 0.07, 0.35 + k * 0.38, 1.5), 0.03, 0.03, 5), dark);
  pendant(b, -1.5, H, 2.8, -0.5, "#7a4a2a", 1.6, "#ffcf80");
  sh.build(group, false); cb.build(group, false); b.build(group, true);
  return { name: "loft", group };
};

export const buildLedge = (): SetRig => {
  const group = new THREE.Group(), b = new Batch(), L = SPOT.LEDGE;
  const stone = texM("ledgeStone2", () => P.stoneBlockHD("#d0c4a8")), cap = texM("ledgeCap", () => P.stoneBlockHD("#e0d6bc"));
  // the parapet: a moulded cap slab, a plinth course and the wall below; the top face is y = 0.9
  rb(b, cap, L[0] - 4.5, L[0] + 4.5, 0.78, 0.9, -0.55, 0.5, 0.03, 2); rb(b, cap, L[0] - 4.6, L[0] + 4.6, 0.7, 0.78, -0.6, 0.56, 0.02, 2);
  rb(b, stone, L[0] - 4.4, L[0] + 4.4, -8, 0.7, -0.4, 0.4, 0.02, 2);
  for (let k = 0; k < 9; k++) rb(b, cap, L[0] - 4.2 + k, L[0] - 4.1 + k, -8, 0.7, 0.4, 0.46, 0.01);
  // a distant skyline: pale hazy towers in two rings
  const r = P.rng(21);
  for (let i = 0; i < 46; i++) {
    const a = (i / 46) * Math.PI * 2 + 0.1 * r(), d = 120 + 90 * r(), w = 8 + 16 * r(), h = 30 + 70 * r() * (i % 3 === 0 ? 1.4 : 1), x = Math.cos(a) * d, z = Math.sin(a) * d - 20;
    b.add(rbox(w, h, w * (0.7 + 0.6 * r()), 0.2), col(["#c4d0e0", "#b4c4d8", "#d0d8e4", "#a8bcd4"][i % 4]), M4(x, h / 2 - 60, z));
  }
  hillRing(b, 0, -20, 380, 6, 14, 3, "#a8c4b0");
  b.build(group, true);
  const toy = toyMissile(0.7); toy.rotation.set(0, Math.PI / 2 + 0.25, 0); toy.position.set(L[0] + 0.72, L[1] + 0.18, L[2] + 0.12); group.add(toy);
  const sb = new Batch(); rb(sb, woodM("#7a4a2a"), L[0] + 0.52, L[0] + 0.92, L[1], L[1] + 0.06, L[2] - 0.08, L[2] + 0.32, 0.01); rb(sb, woodM("#7a4a2a"), L[0] + 0.66, L[0] + 0.7, L[1] + 0.06, L[1] + 0.14, L[2] + 0.0, L[2] + 0.2, 0.01); rb(sb, woodM("#7a4a2a"), L[0] + 0.74, L[0] + 0.78, L[1] + 0.06, L[1] + 0.14, L[2] + 0.0, L[2] + 0.2, 0.01); sb.build(group, true);
  return { name: "ledge", group };
};
void ground; void quad; void shiny; void steelD; void plasterM; void floorWood;
