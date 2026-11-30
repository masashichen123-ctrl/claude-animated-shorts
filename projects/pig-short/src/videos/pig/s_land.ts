// The land sets of "The Pig War" (owner: sets): the farm (Cutlar's fenced potato garden with its cabin and scarecrow; the Hudson's Bay
// trading post with its striped flag, a picket fence with a pig-sized hole, blankets and furs), the standoff valley (two trench lines
// with sandbag walls, two cannons, a burning fuse, the pig's coffin, the surveyor's table) and the island (the two camps at opposite
// ends of a dirt path with the potato garden in the middle, the hilltop with two flagpoles, the seasons tree and tent, the pig
// monument). Ground is vertex-coloured (grass / sand / soil / snow); the world ink outlines everything.
import * as THREE from "three";
import * as P from "./paint";
import * as Q from "./paint2";
import { rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, V, addVeg, hillRing, SetRig, shiny, woodM, slab, uvFrom, groundM, terrain } from "./build";
import { SPOT, FPS, EV, SHOTS, farmY, valleyY, islandY, inTrench, smooth, glide, windAmp, fuseK, SEASON } from "./story";
import { groundVC, lerpC, forest, fir, peak, Cloth, pole, tent, barrel, crateAt, sandbags, balls, cannon, campfire, rock, log, tufts, picket, potatoRows, logCabin, blanketStack, furBundle, scarecrow, bunting, blanketM, monument, soilM, marbleM } from "./props3d";

const sst = (a: number, b: number, x: number) => smooth((x - a) / (b - a));
const GRASS_A = "#62b044", GRASS_B = "#4c9a3c", SOIL = "#6a4228";

// ---------------------------------------------------------------------------------------------------------------------------
// the farm
// ---------------------------------------------------------------------------------------------------------------------------
export const buildFarm = (): SetRig => {
  const group = new THREE.Group(); group.name = "farm";
  const b = new Batch(), r = rng(31), G = SPOT.GARDEN, PO = SPOT.POST;
  const inGarden = (x: number, z: number) => x > -8.6 && x < 8.6 && z > -7.2 && z < 5.2;
  groundVC(group, -90, 150, -60, 70, farmY, (x, z) => {
    const gx = Math.abs(x) < 7.9 && z > -6.4 && z < 4.0, yard = x > 50 && x < 72 && z > -2 && z < 12;
    const n = 0.5 + 0.5 * Math.sin(x * 0.45 + z * 0.3) * Math.cos(z * 0.35 - x * 0.1);
    const grass = lerpC(GRASS_A, GRASS_B, n * 0.8 + 0.1 * Math.sin(x * 0.07));
    if (gx) return lerpC(SOIL, "#7a5234", n);
    if (yard) return lerpC("#bc946a", "#a8805a", n).lerp(grass, sst(11, 14, z) * 0.5 + sst(70, 73, x) * 0.5 + sst(52, 49, x) * 0.5);
    return grass;
  }, 1.5, 6);
  // ---- the garden: ridges with potato plants, the picket fence all round (gate in front), a scarecrow, the cabin ----
  potatoRows(b, -6.3, 1.4, 10, -5.8, 3.0, 0.05, 3);
  const hf0 = (x: number, z: number) => farmY(x, z);
  picket(b, -8.4, 4.6, 8.4, 4.6, hf0, [[0.46, 0.54]], 1.05); picket(b, -8.4, -6.8, 8.4, -6.8, hf0, [], 1.05);
  picket(b, -8.4, -6.8, -8.4, 4.6, hf0, [], 1.05); picket(b, 8.4, -6.8, 8.4, 4.6, hf0, [], 1.05);
  for (const sx of [-0.95, 0.95]) b.add(rbox(0.2, 1.5, 0.2, 0.04), woodM("#6a4a2e"), M4(sx, 0.75, 4.6));
  scarecrow(b, 6.3, 0.2, -4.6, -0.4, 1.0);
  logCabin(b, SPOT.CABIN[0], 0, SPOT.CABIN[2], 8, 5.5, 0.35);
  for (let k = 0; k < 4; k++) for (let j = 0; j < 3 - (k % 2); j++) b.add(rod(V(-13.5 + k * 0.01, 0.2 + k * 0.32, -4.0 - j * 0.34 - (k % 2) * 0.17), V(-11.5, 0.2 + k * 0.32, -4.0 - j * 0.34 - (k % 2) * 0.17), 0.15, 0.15, 7), col("#a8743c"));  // woodpile
  barrel(b, -6.6, 0, -9.6, 1.0, "#8a5a34"); crateAt(b, -5.6, 0, -9.0, 0.9, 0.7, 0.7, 0.3);
  // ---- the trading post ----
  logCabin(b, PO[0], 0, PO[2], 12, 6, 0);
  const hfp = (x: number, z: number) => farmY(x, z);
  picket(b, 49.5, SPOT.POST_FENCE_Z, 72.5, SPOT.POST_FENCE_Z, hfp, [[0.605, 0.675]], 1.15, "#e8dcc0");
  // the broken pickets round the pig-sized hole: two leaning boards
  const hx = SPOT.HOLE_X;
  b.add(rbox(0.2, 1.1, 0.05, 0.015), col("#d8c8a8"), M4(hx - 0.78, 0.5, SPOT.POST_FENCE_Z + 0.1, 0, 0.5, 0.0));
  b.add(rbox(0.2, 0.8, 0.05, 0.015), col("#d8c8a8"), M4(hx + 0.8, 0.36, SPOT.POST_FENCE_Z + 0.12, 0, -0.62, 0.0));
  b.add(rbox(0.2, 0.5, 0.05, 0.015), col("#cdbb98"), M4(hx + 0.2, 0.1, SPOT.POST_FENCE_Z + 0.5, 0.6, 0.2, 1.4));
  for (const x of [49.5, 72.5]) b.add(rbox(0.22, 1.4, 0.22, 0.04), woodM("#6a4a2e"), M4(x, 0.7, SPOT.POST_FENCE_Z));
  blanketStack(b, 67.4, 0, 2.2, 5, 0.2); blanketStack(b, 69.2, 0, 3.2, 3, -0.3); furBundle(b, 66.0, 0, 3.6, 0.3); furBundle(b, 70.8, 0, 1.6, -0.5);
  barrel(b, 54.8, 0, -0.1, 1.0); barrel(b, 55.9, 0, 0.2, 0.9); crateAt(b, 53.6, 0, 0.8, 1.1, 0.9, 0.9, 0.2); crateAt(b, 53.9, 0.9, 0.7, 0.8, 0.6, 0.7, -0.2);
  // the striped emblem plaque on the porch wall and the bench
  b.add(cached("hbcPlaque", () => new THREE.CylinderGeometry(0.85, 0.85, 0.1, 18).rotateX(Math.PI / 2)), blanketM(), M4(PO[0] + 2.2, 3.1, PO[2] + 3.06));
  b.add(rbox(2.2, 0.12, 0.5, 0.03), woodM("#8a6a44"), M4(PO[0] + 3.4, 0.5, PO[2] + 3.4)); for (const sx of [-0.9, 0.9]) b.add(rbox(0.12, 0.5, 0.4, 0.02), woodM("#6a4a2e"), M4(PO[0] + 3.4 + sx, 0.25, PO[2] + 3.4));
  pole(b, 53, 0, 2, 8.6);
  // ---- trees + far country ----
  forest(b, -60, 40, -50, -16, 90, 41, hf0, 9, 17); forest(b, 40, 100, -50, -12, 70, 42, hf0, 9, 17);
  forest(b, -60, 150, 24, 60, 90, 43, hf0, 9, 16, (x, z) => x > 46 && x < 76 && z < 20);
  forest(b, -60, -10, -16, 20, 30, 44, hf0, 8, 14, (x, z) => inGarden(x, z) || (x > -17 && z < -4));
  for (const [x, z] of [[-12, 8], [-14, 3], [14, 6], [12, -5]]) addVeg(b, "round", x, 0, z, 6.5, Math.round(x * 3 + z), 1);
  tufts(b, 0, 8, 2, 14, 60, 4, hf0, 1.0); tufts(b, 60, 14, 2, 14, 50, 6, hf0, 1.0);
  rock(b, 12, 0, 9, 1.4, 0.9, 1.1, 5, 0.6); rock(b, -12.5, 0, 6.5, 1.0, 0.7, 0.8, 6, 0.2);
  b.build(group, true);
  const far = new Batch(); hillRing(far, 20, 0, 230, 8, 20, 12, "#2f6a48"); far.build(group, false);
  for (const [x, z, R, H, s] of [[-40, -240, 140, 140, 3], [100, -250, 120, 110, 5], [-170, -200, 100, 90, 7], [220, -200, 100, 90, 11]] as number[][]) peak(group, x, z, R, H, s, -6);
  // ---- the HBC flag (waving) ----
  const hbc = new Cloth("hbc", 2.7, 1.7); hbc.mesh.position.set(53, 8.25, 2); group.add(hbc.mesh);
  const tick = (t: number, id: number) => { const f = Math.round(t * FPS); hbc.update(t, windAmp(f) * 0.9, 0.5); void id; };
  void glow; void shiny; void slab; void uvFrom; void groundM; void terrain; void texM; void rb; void fir; void log; void sst; void SHOTS; void EV; void balls; void sandbags;
  return { name: "farm", group, tick };
};

// ---------------------------------------------------------------------------------------------------------------------------
// the standoff valley
// ---------------------------------------------------------------------------------------------------------------------------
/** the fuse path from the American cannon's touch hole back over the parapet: s = 0 at the cannon, 1 at the far (burning) end */
export const FUSE_N = 14;
export const fusePt = (s: number): [number, number, number] => {
  const x = 0.15 + s * 3.6, z = 7.55 + s * 5.0 + 0.45 * Math.sin(s * 5), y = s < 0.06 ? 1.25 * (1 - s / 0.06) + valleyY(x, z) : valleyY(x, z) + 0.06;
  return [x, y, z];
};
export const buildValley = (): SetRig => {
  const group = new THREE.Group(); group.name = "valley";
  const b = new Batch(), r = rng(51), US = SPOT.US_LINE_Z, BR = SPOT.BR_LINE_Z;
  const vcol = (x: number, z: number, y: number) => {
    const n = 0.5 + 0.5 * Math.sin(x * 0.4 + z * 0.23) * Math.cos(z * 0.31 - x * 0.12);
    let c = lerpC("#9cbc50", "#7ea848", n * 0.8 + 0.15 * Math.sin(z * 0.11)).lerp(new THREE.Color("#c8b060"), 0.22 * Math.sin(x * 0.05 + 1) ** 2);
    for (const zc of [US, BR]) {
      const dz = Math.abs(z - zc), lim = 1 - sst(8.8, 10.8, Math.abs(x));
      if (lim > 0) c = c.lerp(new THREE.Color(y < 0.0 ? "#6a4a30" : "#9a7048"), lim * (1 - sst(0.9, 3.6, dz)) * 0.9);
    }
    if (Math.abs(x) > 18) c = c.lerp(new THREE.Color("#4e8a3e"), sst(18, 30, Math.abs(x)) * 0.6);
    return c;
  };
  groundVC(group, -14, 14, -34, 34, valleyY, vcol, 0.5, 6);
  groundVC(group, -140, -14, -70, 90, valleyY, vcol, 2.5, 6); groundVC(group, 14, 140, -70, 90, valleyY, vcol, 2.5, 6);
  groundVC(group, -14, 14, -70, -34, valleyY, vcol, 2.5, 6); groundVC(group, -14, 14, 34, 90, valleyY, vcol, 2.5, 6);
  // ---- trench lines: wooden revetment posts along the ditch, sandbag walls (built in quarters, toggled by the tick), barrels + crates ----
  const quarters: THREE.Group[][] = [[], []];
  [[US, 1], [BR, -1]].forEach(([zc, dir], li) => {
    for (let k = 0; k < 4; k++) {
      const qb = new Batch(), x0 = -9 + k * 4.5, xc = x0 + 2.25, zf = zc - dir * 2.5;
      sandbags(qb, xc, valleyY(xc, zf) - 0.05, zf, 4.4, 3, 0, 7 + k + li * 9);
      const gp = new THREE.Group(); qb.build(gp, true); group.add(gp); quarters[li].push(gp);
    }
    for (let x = -9; x <= 9.1; x += 1.8) for (const sd of [-1, 1]) { const z = zc + sd * TRENCH_HW; b.add(rbox(0.14, 1.0, 0.14, 0.03), woodM("#6a4a2e"), M4(x, valleyY(x, z) + 0.25, z)); }
    for (const sd of [-1, 1]) { const z = zc + sd * TRENCH_HW; b.add(rbox(19.4, 0.12, 0.1, 0.02), woodM("#8a6a44"), M4(0, valleyY(0, z) + 0.7, z)); }
    for (const [x, o] of [[-7.5, 1.4], [6.8, 1.6], [-4.8, 1.8]] as number[][]) { barrel(b, x, valleyY(x, zc + dir * o), zc + dir * o, 1.0); }
    for (const [x, o] of [[-6.6, 1.5], [7.8, 1.7]] as number[][]) crateAt(b, x, valleyY(x, zc + dir * o), zc + dir * o, 1.0, 0.8, 0.8, 0.3);
  });
  // ---- the coffin (small, brown wood, a pale lid) on two trestles, a tiny flag draped over it + a union pennant; a few flowers ----
  const CO = SPOT.COFFIN, cy = valleyY(CO[0], CO[2]);
  for (const sx of [-0.55, 0.55]) { b.add(rbox(0.12, 0.45, 0.62, 0.02), woodM("#6a4a2e"), M4(CO[0] + sx, cy + 0.22, CO[2])); }
  b.add(rbox(1.5, 0.5, 0.78, 0.12), col("#8a5a34"), M4(CO[0], cy + 0.7, CO[2])); b.add(rbox(1.56, 0.1, 0.84, 0.05), col("#a8743c"), M4(CO[0], cy + 0.98, CO[2]));
  for (const [dx, c2] of [[-1.0, "#ff8fb0"], [-0.8, "#ffd84a"], [-1.15, "#ff8fb0"], [-0.7, "#ffffff"]] as [number, string][]) b.add(cached("flwr", () => new THREE.SphereGeometry(0.14, 8, 6)), col(c2), M4(CO[0] + dx, cy + 0.2 + 0.08 * dx, CO[2] + 0.2 * Math.sin(dx * 9)));
  for (const dx of [-1.0, -0.8, -1.15, -0.7]) b.add(rod(V(CO[0] + dx, cy, CO[2]), V(CO[0] + dx, cy + 0.2, CO[2]), 0.02, 0.02, 3), col("#3f8a3a"));
  // ---- the surveyor's table with the island map, a tripod theodolite ----
  const TB = SPOT.TABLE, ty = valleyY(TB[0], TB[2]);
  b.add(rbox(3.0, 0.1, 1.7, 0.03), woodM("#8a6a44"), M4(TB[0], ty + 0.95, TB[2]));
  for (const [sx, sz] of [[-1.3, -0.7], [1.3, -0.7], [-1.3, 0.7], [1.3, 0.7]]) b.add(rbox(0.12, 0.95, 0.12, 0.02), woodM("#6a4a2e"), M4(TB[0] + sx, ty + 0.47, TB[2] + sz));
  b.add(new THREE.PlaneGeometry(2.5, 1.45).rotateX(-Math.PI / 2), texM("parchMap", Q.parchmentMapHD), M4(TB[0], ty + 1.016, TB[2]));
  for (let k = 0; k < 3; k++) { const a = (k / 3) * 6.28; b.add(rod(V(TB[0] + 2.6, ty + 1.4, TB[2] + 0.4), V(TB[0] + 2.6 + Math.cos(a) * 0.5, ty, TB[2] + 0.4 + Math.sin(a) * 0.5), 0.03, 0.025, 4), col("#6a4a2e")); }
  b.add(cached("theo", () => new THREE.CylinderGeometry(0.1, 0.1, 0.34, 10)), shiny("#d9a83a", 80), M4(TB[0] + 2.6, ty + 1.55, TB[2] + 0.4));
  b.add(cached("theo2", () => new THREE.CylinderGeometry(0.05, 0.05, 0.5, 8).rotateZ(Math.PI / 2)), shiny("#c8942a", 80), M4(TB[0] + 2.6, ty + 1.74, TB[2] + 0.4));
  // ---- forests on the ridges, boulders, grass tufts, a gnarled fir or two near the clearing ----
  const hv = (x: number, z: number) => valleyY(x, z);
  forest(b, -90, -22, -50, 60, 90, 61, hv, 9, 17); forest(b, 22, 90, -50, 60, 90, 62, hv, 9, 17); forest(b, -30, 30, -64, -36, 50, 63, hv, 9, 17); forest(b, -30, 30, 40, 70, 40, 64, hv, 8, 14);
  for (const [x, z, s] of [[-12, -4, 1.4], [13, 2, 1.8], [-14, 14, 1.2], [11, -22, 1.5], [5, -9, 0.8], [-6, 3.5, 0.7]] as number[][]) rock(b, x, valleyY(x, z) - 0.1, z, 1.2 * s, 0.8 * s, 1.0 * s, Math.round(x + z), r() * 3, 1);
  tufts(b, 0, -2, 1, 11, 140, 9, hv, 1.1, ["#9cc060", "#c8c870", "#7fb04e"]);
  b.build(group, true);
  const far = new Batch(); hillRing(far, 0, 0, 220, 10, 24, 14, "#3a6a4a"); far.build(group, false);
  for (const [x, z, R, H, s] of [[-60, -250, 140, 130, 3], [120, -260, 120, 110, 5], [-190, -190, 100, 90, 7]] as number[][]) peak(group, x, z, R, H, s, -6);
  // ---- animated: two cannons (swing round from 785 to 825), the flags, the fuse segments + the draped flag on the coffin ----
  const cUS = cannon(group, 1.45), cBR = cannon(group, 1.45);
  cUS.root.position.set(0.0, valleyY(0, 6.6) + 0.0, 6.6); cBR.root.position.set(0.0, valleyY(0, -12.4), -12.4);
  const fOb = new THREE.Group(); const fb = new Batch();
  for (let k = 0; k < FUSE_N; k++) { const a = fusePt(k / FUSE_N), c = fusePt((k + 1) / FUSE_N); fb.add(rod(V(...a), V(...c), 0.045, 0.045, 5), col(k % 2 ? "#5a4028" : "#3a2a20")); }
  const fuseSegs: THREE.Mesh[] = [];
  for (let k = 0; k < FUSE_N; k++) { const fb1 = new Batch(); const a = fusePt(k / FUSE_N), c = fusePt((k + 1) / FUSE_N); fb1.add(rod(V(...a), V(...c), 0.05, 0.05, 5), col(k % 2 ? "#6a4a30" : "#3a2a20")); const g1 = new THREE.Group(); fb1.build(g1, false); fOb.add(g1); fuseSegs.push(g1 as unknown as THREE.Mesh); }
  group.add(fOb); void fb;
  const flUS = new Cloth("us", 2.6, 1.6), flBR = new Cloth("jack", 2.6, 1.3);
  const pb = new Batch(); pole(pb, -8.6, valleyY(-8.6, US + 1.6), US + 1.6, 7); pole(pb, 8.6, valleyY(8.6, BR - 1.6), BR - 1.6, 7); pb.build(group, false);
  flUS.mesh.position.set(-8.6, valleyY(-8.6, US + 1.6) + 6.65, US + 1.6); flBR.mesh.position.set(8.6, valleyY(8.6, BR - 1.6) + 6.65, BR - 1.6); group.add(flUS.mesh, flBR.mesh);
  const drape = new Cloth("us", 1.1, 0.62); drape.mesh.rotation.x = -Math.PI / 2; drape.mesh.position.set(CO[0] - 0.55, cy + 1.04, CO[2] + 0.31); group.add(drape.mesh);
  const pen = new Cloth("jack", 0.5, 0.26); pen.mesh.position.set(CO[0] + 0.62, cy + 1.45, CO[2]); group.add(pen.mesh);
  const pol = new Batch(); pol.add(rod(V(CO[0] + 0.62, cy + 1.0, CO[2]), V(CO[0] + 0.62, cy + 1.62, CO[2]), 0.02, 0.02, 4), col("#e8e0cc")); pol.build(group, false);
  const tick = (t: number, id: number) => {
    const f = Math.round(t * FPS), k = glide((f - 785) / 40);
    cUS.root.rotation.y = Math.PI / 2 + (1 - k) * 0.85; cBR.root.rotation.y = -Math.PI / 2 - (1 - k) * 0.85;
    quarters.forEach((qs) => qs.forEach((g, i) => { g.visible = f >= [799, 805, 811, 817][i] - 2 || id < 19 || id > 20; }));
    const fk = fuseK(f), show = id === 20 || id === 19;
    fuseSegs.forEach((g, i) => { (g as unknown as THREE.Group).visible = show && ((i + 1) / FUSE_N <= fk + 1e-6 || (f >= EV.OUT6 && i < 2)); });
    fOb.visible = show;
    flUS.update(t, windAmp(f) * 0.8, 0.2); flBR.update(t, windAmp(f) * 0.8, 1.1); drape.update(t, 0.15, 0.4); pen.update(t, 0.9, 0.8);
    void id;
  };
  return { name: "valley", group, tick };
};
const TRENCH_HW = 1.25;

// ---------------------------------------------------------------------------------------------------------------------------
// the island: camps, garden, path, hilltop, seasons, monument
// ---------------------------------------------------------------------------------------------------------------------------
export const buildIsland = (): SetRig => {
  const group = new THREE.Group(); group.name = "island";
  const b = new Batch(), r = rng(71), H = SPOT.HILL, USC = SPOT.US_CAMP, BRC = SPOT.BR_CAMP;
  const hf = islandY;
  const onPath = (x: number, z: number) => Math.abs(x - 0.6 * Math.sin(z * 0.05)) < 1.7 && Math.abs(z) < 40;
  groundVC(group, -130, 130, -90, 90, hf, (x, z, y) => {
    const n = 0.5 + 0.5 * Math.sin(x * 0.31 + z * 0.17) * Math.cos(z * 0.23 - x * 0.09);
    let c = lerpC("#6ab446", "#4f9c3c", n * 0.8 + 0.1 * Math.sin(x * 0.05));
    c = c.lerp(new THREE.Color("#ecd9a8"), 1 - sst(0.1, 0.55, y));
    if (onPath(x, z)) c = lerpC("#c8a068", "#b48a58", n);
    if (x > -9.8 && x < 9.8 && z > -6.4 && z < 6.4) c = lerpC("#6a4228", "#7a5234", n);
    if (Math.hypot(x - SPOT.MONUMENT[0], z - SPOT.MONUMENT[2]) < 9) c = c.lerp(new THREE.Color("#8cc858"), 0.5);
    return c;
  }, 2, 6);
  // the dirt path winds along the island's long axis (a ribbon on top of the ground)
  const pts: THREE.Vector3[] = []; for (let i = 0; i <= 50; i++) { const z = 40 - i * 1.6, x = 0.6 * Math.sin(z * 0.05); pts.push(V(x, hf(x, z) + 0.04, z)); }
  const pos: number[] = [], idx: number[] = [], uv: number[] = [];
  pts.forEach((p, i) => { const q = pts[Math.min(i + 1, pts.length - 1)], pr = pts[Math.max(i - 1, 0)], tx = q.x - pr.x, tz = q.z - pr.z, L = Math.hypot(tx, tz) || 1, nx = -tz / L, nz = tx / L, hw = 1.5;
    pos.push(p.x + nx * hw, p.y, p.z + nz * hw, p.x - nx * hw, p.y, p.z - nz * hw); uv.push(0, i * 0.4, 1, i * 0.4); if (i < pts.length - 1) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); });
  const rg = new THREE.BufferGeometry(); rg.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); rg.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); rg.setIndex(idx); rg.computeVertexNormals();
  b.add(rg, groundM("isleDirt", () => P.dirtRoadHD()));
  // ---- the garden across the middle of the path: two blocks of potato rows either side of a narrow walkway + the white midline ----
  potatoRows(b, -8.6, 1.4, 6, -5.6, 5.6, hf(-8, 0) + 0.02, 5); potatoRows(b, 2.0, 1.4, 6, -5.6, 5.6, hf(4, 0) + 0.02, 6);
  picket(b, -9.8, 6.2, -1.3, 6.2, hf, [], 0.85); picket(b, 1.3, 6.2, 9.8, 6.2, hf, [], 0.85); picket(b, -9.8, -6.2, -1.3, -6.2, hf, [], 0.85); picket(b, 1.3, -6.2, 9.8, -6.2, hf, [], 0.85);
  picket(b, -9.8, -6.2, -9.8, 6.2, hf, [], 0.85); picket(b, 9.8, -6.2, 9.8, 6.2, hf, [], 0.85);
  scarecrow(b, -5.6, hf(-5.6, 0.2), 0.2, 0.2, 1.0);
  for (let i = -3; i <= 3; i++) b.add(cached("midStone", () => new THREE.SphereGeometry(0.2, 8, 6)), col("#fbf8f0"), M4(i * 0.38, hf(i * 0.38, 0) + 0.12, 0, 0, 0, 0, [1.4, 0.8, 1.0]));
  // ---- the American camp (z +28): blue tents round a flag, a campfire, barrels, crates, a card table; the British camp (z -28): red tents, a cannon (never fired) ----
  const camp = (c: V3_, tents: [number, number, number, string, number][], props: boolean) => {
    for (const [dx, dz, ry, colr, s] of tents) tent(b, c[0] + dx, hf(c[0] + dx, c[2] + dz), c[2] + dz, ry, colr, s);
    void props;
  };
  camp(USC as V3_, [[-6.4, 2, 0.6, "#3f78c8", 1.05], [6.6, 3.2, -0.5, "#3b6fba", 1.0], [-5.2, 8, 0.2, "#4a82d2", 0.95], [5.6, 8.6, -0.2, "#3f78c8", 0.9], [0.2, 10.5, 0.0, "#3b6fba", 1.0]], true);
  camp(BRC as V3_, [[-6.4, -2, 3.7, "#c8372f", 1.05], [6.6, -3.2, 2.6, "#b8302a", 1.0], [-5.2, -8, 3.3, "#d44a3a", 0.95], [5.6, -8.6, 3.0, "#c8372f", 0.9], [0.2, -10.5, 3.14, "#b8302a", 1.0]], true);
  campfire(b, 2.2, hf(2.2, 27), 27, 1.0); campfire(b, -2.6, hf(-2.6, -27), -27, 1.0);
  barrel(b, -2.4, hf(-2.4, 31.4), 31.4, 1.0); crateAt(b, -3.9, hf(-3.9, 31), 31.4, 1.0, 0.8, 0.8, 0.2); barrel(b, 3.0, hf(3.0, 33), 33, 0.9);
  barrel(b, -2.8, hf(-2.8, -24), -24, 1.0, "#8a5a34"); crateAt(b, 3.6, hf(3.6, -25), -25, 1.0, 0.8, 0.8, -0.2); balls(b, 4.4, hf(4.4, -22.5), -22.5, 1.0);
  pole(b, 0, hf(0, 34), 34, 8.6); pole(b, 0, hf(0, -34), -34, 8.6);
  bunting(b, [-6.4, hf(-6.4, 30) + 3.6, 30], [0.2, hf(0.2, 38.5) + 3.8, 38.5], 0.5, 12, 12, ["#3a78d0", "#ffffff", "#c8232c"]); bunting(b, [0.2, hf(0.2, 38.5) + 3.8, 38.5], [5.6, hf(5.6, 36.6) + 3.6, 36.6], 0.5, 13, 10, ["#3a78d0", "#ffffff", "#c8232c"]);
  bunting(b, [-6.4, hf(-6.4, -30) + 3.6, -30], [0.2, hf(0.2, -38.5) + 3.8, -38.5], 0.5, 14, 12, ["#c8232c", "#ffffff", "#2a3f86"]); bunting(b, [0.2, hf(0.2, -38.5) + 3.8, -38.5], [5.6, hf(5.6, -36.6) + 3.6, -36.6], 0.5, 15, 10, ["#c8232c", "#ffffff", "#2a3f86"]);
  // a card table (a plank on two barrels) in each camp
  for (const [x, z] of [[-2.0, 24.0], [2.4, -23.4]]) { barrel(b, x - 0.8, hf(x, z), z, 0.7); barrel(b, x + 0.8, hf(x, z), z, 0.7); b.add(rbox(2.4, 0.1, 1.1, 0.03), woodM("#8a6a44"), M4(x, hf(x, z) + 0.72, z)); }
  // ---- the hilltop with two flagpoles ----
  const hy = hf(H[0], H[2]);
  pole(b, H[0] - 1.35, hf(H[0] - 1.35, H[2]), H[2], 6.6); pole(b, H[0] + 1.35, hf(H[0] + 1.35, H[2]), H[2], 6.6);
  for (const [dx, dz, s] of [[-5, 2.5, 1.3], [4.8, 3.2, 1.0], [-2.5, -4, 0.8]] as number[][]) rock(b, H[0] + dx, hf(H[0] + dx, H[2] + dz) - 0.1, H[2] + dz, 1.3 * s, 0.9 * s, 1.1 * s, Math.round(dx * 3 + 5), 0.4, 1);
  tufts(b, H[0], H[2], 1, 9, 40, 8, hf, 1.0);
  // ---- shore rocks, forests, far peaks ----
  const sk = (x: number, z: number) => onPath(x, z) || (Math.abs(x) < 16 && Math.abs(z) > 17 && Math.abs(z) < 42) || (Math.abs(x) < 12 && Math.abs(z) < 8) || Math.hypot(x - SPOT.MONUMENT[0], z - SPOT.MONUMENT[2]) < 13 || Math.hypot(x - H[0], z - H[2]) < 9
    || Math.hypot(x - SPOT.SEASON_TREE[0], z - SPOT.SEASON_TREE[2]) < 4 || islandY(x, z) < 0.4;
  forest(b, -105, 105, -70, 70, 190, 72, hf, 8, 15, sk);
  for (let i = 0; i < 34; i++) { const a = r() * 6.28, rr = 0.97 + 0.04 * r(), x = Math.cos(a) * 112 * rr, z = Math.sin(a) * 74 * rr; if (hf(x, z) > -0.3) rock(b, x, Math.max(hf(x, z), -0.3) - 0.1, z, 2.2 + 1.5 * r(), 1.2 + r(), 1.8 + r(), i, r() * 3, 2); }
  tufts(b, 0, 0, 3, 40, 160, 12, hf, 1.0);
  b.build(group, true);
  const far = new Batch(); hillRing(far, 0, 0, 250, 10, 26, 16, "#2f6a48"); far.build(group, false);
  for (const [x, z, R, H2, s] of [[-60, -260, 150, 150, 3], [120, -270, 130, 120, 5], [-200, -200, 120, 100, 7], [-40, 280, 140, 130, 9], [180, 220, 110, 100, 13]] as number[][]) peak(group, x, z, R, H2, s, -6);
  // ---- seasons: the tree + the tent at the corner of the American camp (four tree variants, a snow cap, flowers, fallen leaves) ----
  const TT = SPOT.SEASON_TREE, tty = hf(TT[0], TT[2]);
  const trees: THREE.Group[] = [];
  for (const leafI of [5, 3, 7, 9]) { const tb = new Batch(); addVeg(tb, "fat", TT[0], tty, TT[2], 7.8, 77, 0, leafI); const g1 = new THREE.Group(); tb.build(g1, true); group.add(g1); trees.push(g1); }
  const bare = new Batch(); // winter: bare branches over the snowy crown
  for (let k = 0; k < 7; k++) { const a = (k / 7) * 6.28; bare.add(rod(V(TT[0], tty + 3.4, TT[2]), V(TT[0] + Math.cos(a) * 2.0, tty + 5.2 + 0.4 * (k % 3), TT[2] + Math.sin(a) * 2.0), 0.08, 0.04, 4), col("#5a3e2c")); }
  const bareG = new THREE.Group(); bare.build(bareG, false); group.add(bareG);
  const snow = new THREE.Group(), sb = new Batch();
  sb.add(new THREE.CircleGeometry(15, 40).rotateX(-Math.PI / 2), texM("snowTex", Q.snowHD), M4(1, 0, 24));
  for (const [dx, dz, ry, s] of [[-6.4, 2, 0.6, 1.05], [6.6, 3.2, -0.5, 1.0], [-5.2, 8, 0.2, 0.95], [5.6, 8.6, -0.2, 0.9], [0.2, 10.5, 0, 1.0]] as number[][])
    sb.add(cached("tentSnow", () => new THREE.ConeGeometry(1.7, 1.2, 16)), col("#f6f9fd"), M4(USC[0] + dx, hf(USC[0] + dx, USC[2] + dz) + 3.0 * s, USC[2] + dz, ry, 0, 0, [s, s, s]));
  sb.build(snow, false);
  snow.children.forEach((c) => { if ((c as THREE.Mesh).isMesh) (c as THREE.Mesh).position.y += 0.05; });
  snow.position.y = 0.05; group.add(snow);
  const flowers = new THREE.Group(), fb2 = new Batch();
  for (let i = 0; i < 90; i++) { const x = TT[0] + (r() - 0.5) * 20, z = 23 + (r() - 0.5) * 14; fb2.add(cached("flower", () => new THREE.SphereGeometry(0.12, 6, 5)), col(["#ffffff", "#ffd84a", "#ff8fb0", "#c898f0"][i % 4]), M4(x, hf(x, z) + 0.14, z)); }
  fb2.build(flowers, false); group.add(flowers);
  const fall = new THREE.Group(), fb3 = new Batch();
  for (let i = 0; i < 120; i++) { const x = TT[0] + (r() - 0.5) * 12, z = TT[2] + (r() - 0.5) * 12; fb3.add(new THREE.CircleGeometry(0.2, 5).rotateX(-Math.PI / 2), col(["#e8862a", "#c8452a", "#e8b030"][i % 3]), M4(x, hf(x, z) + 0.06, z, r() * 6)); }
  fb3.build(fall, false); group.add(fall);
  // ---- the monument at golden hour ----
  const MO = SPOT.MONUMENT; monument(group, MO[0], hf(MO[0], MO[2]), MO[2], -0.55, 1.0);
  const mf = new Batch(); pole(mf, MO[0] - 0.4, hf(MO[0], MO[2] - 4.6), MO[2] - 4.6, 5.2); pole(mf, MO[0] - 0.4, hf(MO[0], MO[2] + 4.6), MO[2] + 4.6, 5.2); mf.build(group, false);
  const mUS = new Cloth("us", 2.2, 1.4), mJ = new Cloth("jack", 2.2, 1.1);
  mUS.mesh.position.set(MO[0] - 0.4, hf(MO[0], MO[2] - 4.6) + 4.9, MO[2] - 4.6); mJ.mesh.position.set(MO[0] - 0.4, hf(MO[0], MO[2] + 4.6) + 4.9, MO[2] + 4.6); mUS.mesh.rotation.y = Math.PI / 2; mJ.mesh.rotation.y = Math.PI / 2; group.add(mUS.mesh, mJ.mesh);
  // gravel apron around the monument
  const gm = new Batch(); gm.add(new THREE.CircleGeometry(7, 36).rotateX(-Math.PI / 2), groundM("gravel", () => P.dirtRoadHD()), M4(MO[0], hf(MO[0], MO[2]) + 0.03, MO[2])); gm.build(group, false);
  // ---- animated flags ----
  const flUS = new Cloth("us", 3.0, 1.9), flBR = new Cloth("jack", 3.0, 1.5), flH1 = new Cloth("us", 3.0, 1.9), flH2 = new Cloth("jack", 3.0, 1.5);
  flUS.mesh.position.set(0, hf(0, 34) + 8.2, 34); flBR.mesh.position.set(0, hf(0, -34) + 8.2, -34);
  flH1.mesh.position.set(H[0] - 1.35, hf(H[0] - 1.35, H[2]) + 6.2, H[2]); flH2.mesh.position.set(H[0] + 1.35, hf(H[0] + 1.35, H[2]) + 6.2, H[2]);
  group.add(flUS.mesh, flBR.mesh, flH1.mesh, flH2.mesh);
  void hy; void shiny; void rb; void glow; void slab; void uvFrom; void terrain; void FPS; void EV; void SHOTS; void blanketM; void marbleM; void soilM; void fir; void log; void blanketStack; void furBundle; void sandbags; void rod;
  const tick = (t: number, id: number) => {
    const f = Math.round(t * FPS), se = SEASON(id), season = se < 0 ? 1 : se;
    trees.forEach((g, i) => (g.visible = i === season)); bareG.visible = season === 3;
    snow.visible = season === 3; flowers.visible = season === 0; fall.visible = season === 2;
    flUS.update(t, windAmp(f), 0.0); flBR.update(t, windAmp(f), 1.0); flH1.update(t, windAmp(f) * 1.1, 0.3); flH2.update(t, windAmp(f) * 1.1, 1.5);
    mUS.update(t, 0.9, 0.5); mJ.update(t, 0.9, 1.2);
  };
  return { name: "island", group, tick };
};
type V3_ = [number, number, number];
