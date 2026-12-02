// The two town sets of "The War of the Bucket": Bologna's city square with the stone well (red brick houses hung with red banners, brick towers),
// and Modena's plaza with the cathedral bell tower (the bucket's belfry window, the pulley beam, teal banners with golden buckets).
import * as THREE from "three";
import * as P from "./paint";
import { ctex, rng } from "./paint";
import { Batch, M4, rb, rbox, col, texM, cached, V, groundM, woodM, rod, shiny, lathe, uvFrom, SetRig, glow } from "./build";
import { brickM, plasterM, stoneM, slateM, ironM } from "./kit";
import { roundTree } from "./flora";
import { house, brickTower, bellTower, banner3D, MB, BOL_WALLS, BOL_ROOFS, MOD_WALLS, MOD_ROOFS } from "./bld";
import { SPOT } from "./story";

const wellStoneTex = () => ctex("wellStone", 512, 256, (g, r) => {
  g.fillStyle = "#4a4640"; g.fillRect(0, 0, 512, 256);
  const cols = ["#b9b3a4", "#a9a396", "#c8c2b2", "#9d978a", "#bdb7a8"];
  for (let row = 0; row < 4; row++) { const bw = 85, off = (row % 2) * bw / 2; for (let c = -1; c < 7; c++) { g.fillStyle = cols[Math.floor(r() * 5)]; g.beginPath(); (g as CanvasRenderingContext2D & { roundRect: (...a: number[]) => void }).roundRect(c * bw + off + 3, row * 64 + 3, bw - 6, 58, 9); g.fill(); } }
});
const cobM = () => { const m = texM("cobbleHD", () => P.cobbleHD()); m.userData.inkId = 1100; return m; };

/** the stone well at (x, z): a round stone ring, two posts, a crossbeam with a little tiled roof, a roller and a crank */
export const well = (b: Batch, x: number, z: number) => {
  const wm = texM("wellStoneM", wellStoneTex);
  const g = lathe("wellO", [[1.1, 0], [1.1, 0.98], [1.26, 1.0], [1.26, 1.14], [0.84, 1.14], [0.84, 0.55]], 28);
  b.add(uvFrom(g.clone(), (px, py, pz) => [(Math.atan2(px, pz) / (Math.PI * 2) + 0.5) * 5, py * 1.4]), wm, M4(x, 0, z));
  b.add(cached("wellWater", () => new THREE.CircleGeometry(0.84, 20).rotateX(-Math.PI / 2)), glow("#1c3a5a", 0.55), M4(x, 0.6, z));
  for (const s of [-1, 1]) b.add(rbox(0.24, 3.4, 0.24, 0.04), woodM("#6a4a2a"), M4(x + s * 1.4, 1.7, z));
  b.add(rbox(3.2, 0.26, 0.3, 0.04), woodM("#6a4a2a"), M4(x, 3.35, z));
  b.add(cached("roller", () => new THREE.CylinderGeometry(0.13, 0.13, 2.6, 10).rotateZ(Math.PI / 2)), woodM("#8a6a3a"), M4(x, 2.95, z));
  for (const sd of [-1, 1]) b.add(rbox(3.5, 0.14, 1.45, 0.03), slateM("#c25a34"), M4(x, 4.0, z + sd * 0.62, 0, 0, sd * 0.7));
  b.add(rbox(3.6, 0.14, 0.2, 0.03), woodM("#5a3a22"), M4(x, 4.42, z));
  b.add(rod(V(x + 1.3, 2.95, z), V(x + 1.9, 2.95, z), 0.05, 0.05, 6), woodM("#5a3a22"));
  b.add(rod(V(x + 1.9, 2.95, z), V(x + 1.9, 2.2, z), 0.05, 0.05, 6), woodM("#5a3a22"));
  b.add(cached("wcrank", () => new THREE.SphereGeometry(0.1, 8, 6)), woodM("#8a6a3a"), M4(x + 1.9, 2.15, z));
};

/** Bologna's square: cobbles, red brick houses all round, red banners, a brick tower behind, barrels and crates, the well at WELL */
export const buildSquare = (): SetRig => {
  const group = new THREE.Group(); group.name = "square";
  const b = new Batch(), r = rng(41), W = SPOT.WELL;
  b.add(cached("sqFloor", () => { const g = new THREE.PlaneGeometry(120, 120).rotateX(-Math.PI / 2); const uv = g.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 30, uv.getY(i) * 30); return g; }), cobM(), M4(0, 0.0, -10));
  // a paler paved ring round the well
  b.add(cached("wellApron", () => new THREE.CylinderGeometry(2.6, 2.7, 0.08, 28)), (() => { const m = stoneM("#d8ccb4"); m.userData.inkId = 1103; return m; })(), M4(W[0], 0.04, W[2]));
  well(b, W[0], W[2]);
  // houses: a back row facing +z and side rows facing the square
  const mk = (x: number, z: number, w: number, d: number, h: number, yaw: number, ci: number) => {
    const wc = BOL_WALLS[ci % BOL_WALLS.length], rc = BOL_ROOFS[ci % BOL_ROOFS.length];
    house(b, M4(x, 0, z, yaw), w, d, h, ci % 3 === 2 ? plasterM(wc) : brickM(wc), slateM(rc), stoneM("#efe2c4"), ci, true);
  };
  const row = [[-17, 7.4, 10.5], [-9.4, 7.6, 9], [-1.5, 8.2, 11.2], [6.6, 8.0, 9.4], [14.4, 7.8, 10.2], [22, 7.6, 9.6]];
  row.forEach(([x, w, h], i) => mk(x, -16.2, w, 7, h, 0, i * 3 + 1));
  for (let i = 0; i < 4; i++) { mk(-14.4, -9.4 + i * 7.0, 7.2, 8.0 - (i % 2), 8.4 + i % 3, Math.PI / 2, i * 5 + 2); mk(14.2, -9.4 + i * 7.0, 7.2, 8.0 - (i % 2), 8.0 + (i % 2) * 2, -Math.PI / 2, i * 5 + 4); }
  // red banners hung on the facades (red field, white cross: Bologna)
  for (const [x, y] of [[-12.8, 5.6], [-5.6, 5.4], [2.6, 5.8], [10.4, 5.5], [18, 5.6]]) banner3D(b, M4(x, y, -12.6), "red", 1.5, 3.6);
  for (const z of [-5.8, 1.2, 8.2]) { banner3D(b, M4(-10.62, 5.2, z, Math.PI / 2), "red", 1.4, 3.4); banner3D(b, M4(10.6, 5.2, z - 1, -Math.PI / 2), "red", 1.4, 3.4); }
  // the brick towers behind the roofs
  brickTower(b, M4(-8, 0, -24), 4.0, 26, brickM("#b05a44"), slateM("#7a3224"));
  brickTower(b, M4(7, 0, -28), 3.6, 17, brickM("#c0654a"), slateM("#7a3224"), 0.055);
  banner3D(b, M4(-8, 19, -21.4), "red", 1.8, 4.2);
  // street life: barrels, crates, a cart, a tree in a tub, a bench by the wall
  for (const [x, z, k] of [[-6.4, -10.8, 0], [-5.4, -11.4, 1], [8.4, -10.9, 0], [10.2, -9.6, 1], [-9.0, 4.0, 0], [9.2, 3.6, 1]]) b.add(cached("barrel", () => new THREE.CylinderGeometry(0.46, 0.42, 0.95, 10)), woodM(k ? "#8a5a34" : "#6a4226"), M4(x, 0.5, z));
  for (const [x, z, ry] of [[-3.8, -11.2, 0.3], [4.0, -11.4, -0.2], [12.2, 1.6, 0.4]]) rb(b, woodM("#a8743c"), x - 0.5, x + 0.5, 0.0, 0.95, z - 0.5, z + 0.5, 0.03, 1, ry);
  roundTree(b, 11.5, 0, 5.5, 5.4, 4, 0);
  // sky-facing far ring: distant hills + roofs
  for (let i = 0; i < 22; i++) { const a = (i / 22) * 6.283, d = 60 + r() * 20; roundTree(b, Math.cos(a) * d, 0, -10 + Math.sin(a) * d - 20, 7 + 4 * r(), i + 3, 2); }
  b.build(group, true);
  return { name: "square", group, tick: () => undefined };
};

/** Modena's plaza: pale paving, the cathedral nave, the bell tower (belfry window with the hook), cream houses with blue-green roofs */
export const TW = { x: SPOT.TOWER[0], z: SPOT.TOWER[2], w: 4.6, H: 20, winY: 8.2, WH: 3.4 };
export const buildTower = (): SetRig => {
  const group = new THREE.Group(); group.name = "tower";
  const b = new Batch(), r = rng(53);
  b.add(cached("plzFloor", () => { const g = new THREE.PlaneGeometry(140, 140).rotateX(-Math.PI / 2); const uv = g.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 34, uv.getY(i) * 34); return g; }), (() => { const m = groundM("plazaCob", () => P.cobbleHD()); return m; })(), M4(0, 0.0, -10));
  bellTower(b, M4(TW.x, 0, TW.z), TW.w, TW.H, true, TW.winY);
  // teal banners with golden buckets on the tower face, and a stone plinth
  for (const sx of [-1, 1]) banner3D(b, M4(TW.x + sx * 1.35, 5.2, TW.z + TW.w / 2 + 0.06), "teal", 1.0, 2.6);
  rb(b, stoneM("#d8c496"), TW.x - TW.w / 2 - 0.3, TW.x + TW.w / 2 + 0.3, 0, 0.5, TW.z - TW.w / 2 - 0.3, TW.z + TW.w / 2 + 0.3, 0.05, 2);
  // the cathedral nave to the left, the facade with a rose window
  b.add(rbox(9, 9.5, 15, 0.1, 2), stoneM("#f2e6c4"), M4(-7.8, 4.75, -9.5));
  for (const sd of [-1, 1]) b.add(rbox(5.4, 0.3, 15.8, 0.05), slateM("#3a8f86"), M4(-7.8 + sd * 2.1, 11.4, -9.5, 0, -sd * 0.72));
  b.add(new THREE.CircleGeometry(1.8, 18), col("#2a6f9a"), M4(-7.8, 7.0, -1.98)); b.add(new THREE.RingGeometry(1.8, 2.2, 18), stoneM("#fff2d0"), M4(-7.8, 7.0, -1.97));
  b.add(rbox(2.2, 3.4, 0.12, 0.03), col("#5a3a22"), M4(-7.8, 1.7, -1.96));
  // houses round the plaza (cream walls, blue-green roofs)
  const mk = (x: number, z: number, w: number, d: number, h: number, yaw: number, ci: number) => house(b, M4(x, 0, z, yaw), w, d, h, plasterM(MOD_WALLS[ci % MOD_WALLS.length]), slateM(MOD_ROOFS[ci % MOD_ROOFS.length]), stoneM("#fff2d0"), ci, true);
  [[12, 5.2, 7, 8.6], [18.4, 6.0, 7, 9.6], [26, 8, 7.5, 8.8]].forEach(([x, w, d, h], i) => mk(x, -8.0, w, d, h, -Math.PI / 2 * 0 + 0.0, i * 4 + 1));
  for (let i = 0; i < 4; i++) mk(-17.5 + i * 0, 4.5 + i * 7.5, 7.0, 8.0, 7.4 + (i % 2), Math.PI / 2, i * 3 + 2);
  for (let i = 0; i < 3; i++) mk(15.5, 4.0 + i * 7.5, 7.0, 7.6, 8.0 + (i % 2) * 1.5, -Math.PI / 2, i * 5 + 3);
  for (const [x, z] of [[-14, 8], [14, 12]]) banner3D(b, M4(x, 5, z, x < 0 ? Math.PI / 2 : -Math.PI / 2), "teal", 1.3, 3.2);
  for (const [x, z, k] of [[7.8, -1.4, 0], [8.8, -1.9, 1], [-2.6, -1.8, 0], [10.4, 3.4, 1]]) b.add(cached("barrel", () => new THREE.CylinderGeometry(0.46, 0.42, 0.95, 10)), woodM(k ? "#8a5a34" : "#6a4226"), M4(x, 0.5, z));
  for (let i = 0; i < 14; i++) { const a = (i / 14) * 6.283, d = 55 + r() * 20; roundTree(b, Math.cos(a) * d, 0, -10 + Math.sin(a) * d, 8 + 4 * r(), i + 8, 2); }
  b.build(group, true);
  return { name: "tower", group, tick: () => undefined };
};
void shiny; void ironM; void BOL_WALLS;
