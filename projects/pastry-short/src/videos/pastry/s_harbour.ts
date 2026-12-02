// The harbour set of "The Pastry War" (owner: sets): the sea (the shared water plane at y = 0), the green Mexican coast with a white town and a snowy peak,
// the fortress of San Juan de Ulua on its reef (sandstone walls, round towers, a harbour tower with a flag pole, a row of cannons, the commander's flag),
// the flag islet, the quay with the tea table, the wooden fleet, the little Mexican rowboat and the stone bricks that pop when the fort is hit.
import * as THREE from "three";
import { rng } from "./paint";
import * as Q from "./paint2";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, lathe, V, SetRig, shiny, woodM, hillRing } from "./build";
import { brickM, plasterM, stoneM } from "./kit";
import { groundVC, lerpC, sst, vnoise, rock, rockM, tufts, roundTree } from "./flora";
import { house, wallRun, roundTower, MB } from "./bld";
import { SPOT, FPS, EV, shipPose, boatPose, windAmp, glide, lerp, clamp01, SHOTS } from "./story";
import { Cloth, pole, cannon, warship, rowboat, barrel, crateAt, balls, DECK_Y } from "./props3d";

const tileM = (c = "#c2552e") => texM("tileRoofM" + c, () => Q.tileRoofHD(c));
const FY = 1.8; // the reef platform / courtyard level

/** the coast: a beach at z ~ -125, green land rising behind it into hills */
const coastY = (x: number, z: number) => {
  const sh = -128 + 7 * Math.sin(x * 0.03) + 3 * Math.sin(x * 0.11);
  if (z > sh + 3) return -0.6;
  const d = sh - z;
  return Math.min(0.5 + d * 0.05, 4) + 9 * sst(20, 130, d) * (0.55 + 0.7 * vnoise(x * 0.012, z * 0.012, 3)) + 0.7 * (vnoise(x * 0.12, z * 0.12, 5) - 0.5) + 14 * sst(180, 330, Math.abs(x)) * sst(10, 90, d);
};
/** a coconut palm: a leaning tapered trunk, a crown of drooping fronds */
const palm = (b: Batch, x: number, y: number, z: number, h: number, seed: number) => {
  const r = rng(seed), lean = (r() - 0.5) * 0.5, ry = r() * 6.28;
  const top = V(x + Math.sin(ry) * lean * h * 0.5, y + h, z + Math.cos(ry) * lean * h * 0.5);
  b.add(rod(V(x, y, z), top, 0.2, 0.1, 6), col("#a8805a"));
  for (let i = 0; i < 9; i++) {
    const a = (i / 9) * 6.283 + r() * 0.5;
    b.add(cached("frond", () => new THREE.ConeGeometry(0.32, 1, 6).rotateZ(-Math.PI / 2).translate(0.5, 0, 0)), col(i % 2 ? "#3f9a3a" : "#56ae44", THREE.DoubleSide),
      M4(top.x, top.y, top.z, a, -0.45 - 0.3 * r(), 0, [h * 0.32, 0.6, 1]));
  }
  b.add(cached("coco", () => new THREE.SphereGeometry(0.16, 8, 6)), col("#6a4a2a"), M4(top.x + 0.2, top.y - 0.3, top.z));
};

export const buildHarbour = (): SetRig => {
  const group = new THREE.Group(); group.name = "harbour";
  const b = new Batch(), r = rng(17);
  const FZ = SPOT.FORT[2];
  // ---------------------------------------------------------------- the coast, the town, the peak
  groundVC(group, -340, 340, -340, -118, coastY, (x, z, y) => {
    const sh = -128 + 7 * Math.sin(x * 0.03) + 3 * Math.sin(x * 0.11), grass = sst(0.5, 2.0, y) + 0.2 * Math.sin(x * 0.3);
    return lerpC("#ecd9a8", "#5fae42", grass).lerp(new THREE.Color("#3f9a3a"), sst(4, 14, y) * 0.55).lerp(new THREE.Color("#7cc050"), 0.12 * Math.sin(x * 0.1 + z * 0.07)).multiplyScalar(1 + 0 * sh);
  }, 4, 8);
  for (let i = 0; i < 50; i++) { const x = -200 + r() * 400, z = -135 - r() * 120, y = coastY(x, z); if (y > 0.3) roundTree(b, x, y, z, 7 + 6 * r(), i + 3, 2); }
  for (let i = 0; i < 26; i++) { const x = -90 + r() * 200, z = -126 - r() * 14, y = coastY(x, z); palm(b, x, y, z, 6 + 3 * r(), i + 9); }
  // the white town with red roofs and a church
  for (let i = 0; i < 16; i++) {
    const x = 28 + (i % 6) * 12 + 4 * r(), z = -146 - Math.floor(i / 6) * 11 - 4 * r(), y = coastY(x, z), w = 7 + 4 * r(), d = 6 + 3 * r(), h = 4.5 + 3 * r();
    house(b, M4(x, y, z, (r() - 0.5) * 0.5), w, d, h, plasterM("#fbf4e4"), tileM(), plasterM("#f2e2c0"), i + 1, false);
  }
  { const x = 58, z = -158, y = coastY(x, z); house(b, M4(x, y, z), 14, 10, 9, plasterM("#fbf4e4"), tileM("#b84a2a"), plasterM("#f2e2c0"), 3, false);
    for (const sx of [-1, 1]) { b.add(rbox(3.4, 15, 3.4, 0.1), plasterM("#fbf4e4"), M4(x + sx * 5.2, y + 7.5, z + 5.5)); b.add(cached("churchCone", () => new THREE.ConeGeometry(2.8, 5, 4)), tileM("#b84a2a"), M4(x + sx * 5.2, y + 17.5, z + 5.5, Math.PI / 4)); } }
  b.build(group, false);
  // the snowy peak far behind the coast (a cone with a white cap)
  { const pg = new THREE.ConeGeometry(120, 160, 20, 6, true), p = pg.attributes.position as THREE.BufferAttribute, cols = new Float32Array(p.count * 3), c = new THREE.Color();
    for (let i = 0; i < p.count; i++) { const y = p.getY(i), t = (y + 80) / 160, a = Math.atan2(p.getZ(i), p.getX(i)), edge = 0.62 + 0.05 * Math.sin(a * 7) + 0.03 * Math.sin(a * 17);
      c.set(t > edge ? "#fdfeff" : Math.sin(a * 5) > 0 ? "#6f86b4" : "#7e94c0"); if (t < 0.18) c.set("#4a8a5a"); cols[i * 3] = c.r; cols[i * 3 + 1] = c.g; cols[i * 3 + 2] = c.b;
      const k = 1 + 0.12 * Math.sin(a * 5 + 1) * (1 - t); p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * k); }
    pg.setAttribute("color", new THREE.BufferAttribute(cols, 3)); pg.computeVertexNormals();
    const m = new THREE.Mesh(pg, new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide })); m.position.set(-95, 70, -370); m.userData.inkId = 1100; group.add(m); }
  const ridge = new Batch(); hillRing(ridge, 0, -120, 360, 10, 26, 12, "#3f8a58"); ridge.build(group, false);

  // ---------------------------------------------------------------- the fortress of San Juan de Ulua on its reef
  const fb = new Batch();
  const wall = brickM("#d3b98a"), wall2 = brickM("#c4a672"), roofT = tileM("#c2552e");
  // the reef: a big flat-topped rock with rubble round its foot
  rock(fb, 0, FY - 3.0, FZ - 11, 36, 3.2, 19, 4, 0.2, rockM("#8f7d66", "reef"));
  for (let i = 0; i < 22; i++) { const a = (i / 22) * 6.283, x = Math.cos(a) * 32, z = FZ - 11 + Math.sin(a) * 15; rock(fb, x, 0.2 - 0.4 * r(), z, 3 + 3 * r(), 1.4 + 1.4 * r(), 2.6 + 2.2 * r(), i + 11, r() * 3); }
  const WY = FY;
  const base = (x: number, z: number, ry = 0) => M4(x, WY, z, ry);
  wallRun(fb, base(0, -50), 31, 4.2, wall, 1.8);                      // front wall (+z face), merlons toward the harbour
  wallRun(fb, base(0, -74, Math.PI), 31, 4.2, wall2, 1.8);
  wallRun(fb, base(-15.5, -62, Math.PI / 2), 24, 4.2, wall2, 1.8);    // west wall
  wallRun(fb, base(15.5, -62, -Math.PI / 2), 24, 4.2, wall2, 1.8);
  rb(fb, stoneM("#e8d8b0"), -16, 16, WY + 4.1, WY + 4.35, -51.0, -49.0, 0.03, 2);   // a pale cornice along the front
  rb(fb, col("#6a5a46"), -16, 16, WY, WY + 0.5, -51.1, -48.9, 0.04);                // a dark plinth
  for (const [x, z] of [[-15.5, -50], [15.5, -50], [-15.5, -74], [15.5, -74]] as number[][]) roundTower(fb, base(x, z), 3.0, 7.0, wall, roofT);
  // a heavy gate with an arch in the front wall + two flags' worth of banners (stripes only)
  rb(fb, col("#3a2a22"), -2.2, 2.2, WY, WY + 3.2, -49.9, -49.0, 0.08);
  fb.add(cached("gateArch", () => new THREE.CylinderGeometry(2.2, 2.2, 0.9, 16, 1, false, 0, Math.PI).rotateX(Math.PI / 2)), col("#3a2a22"), M4(0, WY + 3.2, -49.4));
  for (const x of [-2.5, 2.5]) rb(fb, stoneM("#f0e2bc"), x - 0.35, x + 0.35, WY, WY + 3.6, -49.95, -48.8, 0.05);
  // inside: barracks with red roofs, the courtyard
  for (const [x, z, w, d, h, s] of [[-6, -62, 10, 7, 4.5, 1], [6, -66, 9, 6, 5.2, 2], [-8, -69, 8, 5, 4.2, 3]] as number[][]) house(fb, base(x, z), w, d, h, wall, roofT, stoneM("#efe2bc"), s, false);
  rb(fb, col("#b8a078"), -14.5, 14.5, 0.9, WY + 0.05, -73, -51, 0.05);                // the courtyard floor
  // the harbour tower: a tall sandstone lighthouse with a gallery, a lantern and a flag pole
  const TX = SPOT.TOWER[0], TZ = SPOT.TOWER[2], TH = SPOT.TOWER_H;
  fb.add(cached("tower", () => new THREE.CylinderGeometry(2.0, 2.6, TH, 14)), wall, M4(TX, WY + TH / 2, TZ));
  rb(fb, stoneM("#efe2bc"), TX - 3, TX + 3, WY + TH, WY + TH + 0.4, TZ - 3, TZ + 3, 0.06);
  fb.add(cached("towerRail", () => new THREE.TorusGeometry(2.9, 0.08, 6, 24).rotateX(Math.PI / 2)), col("#2a2a30"), M4(TX, WY + TH + 1.1, TZ));
  fb.add(cached("lantern", () => new THREE.CylinderGeometry(1.4, 1.4, 1.8, 12)), glow("#fff0b0", 1.5), M4(TX, WY + TH + 1.3, TZ));
  fb.add(cached("towerCone", () => new THREE.ConeGeometry(1.8, 1.8, 12)), tileM("#b84a2a"), M4(TX, WY + TH + 3.1, TZ));
  for (let k = 1; k < 4; k++) rb(fb, col("#3a3040"), TX - 0.1, TX + 0.1, WY + TH * k * 0.25, WY + TH * k * 0.25 + 0.9, TZ + 1.9, TZ + 2.1, 0.02);
  // the commander's flag pole on the wall, balls and barrels
  const CPX = -3.3;
  const pb = new Batch(); pole(pb, CPX, WY + 4.2, -50.3, 7.4); pb.build(group, true);
  for (const [x, z] of [[9.5, -52.5], [10.5, -53.8], [-11, -52.5]] as number[][]) barrel(fb, x, WY + 4.2, z, 0.8);
  balls(fb, 12, WY + 4.2, -52.2, 1.2); balls(fb, -13, WY + 4.2, -52.2, 1.2);
  fb.build(group, true);
  // the row of cannons along the front wall top (static, muzzles toward +z)
  const CAN_X = [-11.5, -8.2, 1.2, 4.6, 8.0, 13.0];
  for (const x of CAN_X) { const c = cannon(group, 0.95); c.root.position.set(x, WY + 4.2, -50.55); c.root.rotation.y = -Math.PI / 2; }
  // the harbour tower pole + the French flag (hoisted at FLAGUP), the Mexican flag on the commander's pole
  const tp = new Batch(); pole(tp, TX, WY + TH + 4.0, TZ, 5); tp.build(group, true);
  const frHigh = new Cloth("fr", 3.6, 2.4), mxWall = new Cloth("mx", 4.4, 2.9);
  group.add(frHigh.mesh, mxWall.mesh);
  mxWall.mesh.position.set(CPX, WY + 4.2 + 7.0 - 0.5, -50.3);

  // ---------------------------------------------------------------- the islet with the Mexican flag
  const ib = new Batch();
  rock(ib, SPOT.ISLET[0], -0.6, SPOT.ISLET[2], 5.5, 2.4, 4.6, 7, 0.4);
  rock(ib, SPOT.ISLET[0] + 4, -0.5, SPOT.ISLET[2] + 1.5, 2.2, 1.2, 2.0, 8, 1.0);
  rock(ib, SPOT.ISLET[0] - 3.5, -0.5, SPOT.ISLET[2] - 1, 1.8, 1.0, 1.7, 9, 2.0);
  palm(ib, SPOT.ISLET[0] - 1.2, 1.2, SPOT.ISLET[2] - 0.5, 6.5, 4);
  pole(ib, SPOT.ISLET[0] + 1.0, 1.3, SPOT.ISLET[2], 9.0);
  ib.build(group, true);
  const flagIsle = new Cloth("mx", 6.0, 4.0); flagIsle.mesh.position.set(SPOT.ISLET[0] + 1.0, 1.3 + 8.0, SPOT.ISLET[2]); group.add(flagIsle.mesh);

  // ---------------------------------------------------------------- the quay with the tea table (top y = QUAY_Y)
  const qb = new Batch(), QY = SPOT.QUAY_Y;
  rb(qb, stoneM("#d6c49c"), -14, 14, -1.5, QY, -10, 3.4, 0.08, 2);
  rb(qb, stoneM("#e8dab4"), -14.3, 14.3, QY - 0.18, QY + 0.1, 2.9, 3.7, 0.04, 2);   // the coping on the sea edge
  for (const x of [-10, -4, 4, 10]) qb.add(cached("bollard", () => new THREE.CylinderGeometry(0.2, 0.3, 0.6, 10)), col("#2a2a30"), M4(x, QY + 0.3, 3.1));
  barrel(qb, -10.8, QY, -6.6, 1.0, "#8a5a34"); barrel(qb, -9.6, QY, -7.4, 0.9, "#6a4226"); crateAt(qb, 10.6, QY, -7.2, 1.3, 1.0, 1.0, 0.3); crateAt(qb, 9.4, QY, -6.2, 1.0, 0.8, 0.8, -0.2); balls(qb, 8.2, QY, -7.6, 1.2);
  // lamp posts with glowing lanterns
  for (const x of [-8, 8]) { qb.add(rod(V(x, QY, -8.6), V(x, QY + 4.2, -8.6), 0.08, 0.06, 6), col("#2a2a30")); qb.add(rbox(0.5, 0.7, 0.5, 0.06), glow("#ffd890", 2.0), M4(x, QY + 4.5, -8.6)); }
  // the tea table: a round table with a white cloth, four chairs
  const T = SPOT.TEA;
  qb.add(lathe("teaFoot", [[0, 0], [0.5, 0], [0.55, 0.05], [0.1, 0.12], [0.07, 0.2], [0.07, 0.72], [0, 0.74]], 18), woodM("#6a4226"), M4(T[0], QY, T[2]));
  qb.add(cached("teaTop", () => new THREE.CylinderGeometry(0.95, 0.95, 0.05, 32)), col("#fbf6ea"), M4(T[0], QY + 0.76, T[2]));
  qb.add(cached("teaSkirt", () => new THREE.CylinderGeometry(0.97, 1.1, 0.34, 32, 1, true)), col("#fbf6ea", THREE.DoubleSide), M4(T[0], QY + 0.6, T[2]));
  for (const [dx, dz, ry] of [[-1.5, -0.3, 1.2], [1.5, -0.3, -1.2], [-0.6, -1.5, 0.35]] as number[][]) {
    qb.add(rbox(0.5, 0.06, 0.5, 0.02), woodM("#8a5a34"), M4(T[0] + dx, QY + 0.46, T[2] + dz, ry));
    for (const [sx, sz] of [[-0.2, -0.2], [0.2, -0.2], [-0.2, 0.2], [0.2, 0.2]]) qb.add(rod(V(T[0] + dx + sx, QY, T[2] + dz + sz), V(T[0] + dx + sx, QY + 0.45, T[2] + dz + sz), 0.025, 0.025, 4), woodM("#6a4226"));
    qb.add(rbox(0.5, 0.5, 0.05, 0.02), woodM("#8a5a34"), M4(T[0] + dx + Math.sin(ry) * 0.22, QY + 0.75, T[2] + dz + Math.cos(ry) * 0.22, ry));
  }
  // the tea set: a pot, cups on saucers, a plate of little cakes
  qb.add(lathe("teapot", [[0, 0], [0.1, 0], [0.14, 0.05], [0.15, 0.12], [0.12, 0.19], [0.05, 0.21], [0, 0.22]], 14), shiny("#f4f0e8", 90), M4(T[0] - 0.25, QY + 0.785, T[2] + 0.1));
  qb.add(rod(V(T[0] - 0.12, QY + 0.9, T[2] + 0.1), V(T[0] - 0.02, QY + 0.96, T[2] + 0.1), 0.02, 0.02, 4), shiny("#f4f0e8", 90));
  for (const [dx, dz] of [[0.3, 0.2], [-0.5, -0.25], [0.45, -0.3]]) { qb.add(cached("cupS", () => new THREE.CylinderGeometry(0.1, 0.08, 0.012, 14)), col("#fbf8f0"), M4(T[0] + dx, QY + 0.79, T[2] + dz)); qb.add(lathe("cupB", [[0, 0], [0.05, 0], [0.065, 0.06], [0.06, 0.07], [0, 0.065]], 12), col("#fbf8f0"), M4(T[0] + dx, QY + 0.8, T[2] + dz)); }
  qb.add(cached("plate", () => new THREE.CylinderGeometry(0.18, 0.16, 0.014, 18)), col("#fbf8f0"), M4(T[0] + 0.0, QY + 0.79, T[2] + 0.45));
  for (let k = 0; k < 3; k++) qb.add(cached("teaCake", () => new THREE.SphereGeometry(0.05, 10, 8)), col(["#f0c0c8", "#e6c070", "#fffaf0"][k]), M4(T[0] - 0.08 + 0.08 * k, QY + 0.82, T[2] + 0.45));
  // the treaty: a flat sheet with ribbon seals (pictograms only) in the middle
  qb.add(rbox(0.7, 0.012, 0.48, 0.004), col("#f6ecd0"), M4(T[0] + 0.05, QY + 0.795, T[2] - 0.35, 0.1));
  qb.add(cached("seal", () => new THREE.CylinderGeometry(0.04, 0.04, 0.014, 12)), col("#c8232c"), M4(T[0] + 0.28, QY + 0.8, T[2] - 0.4));
  qb.add(cached("seal", () => new THREE.CylinderGeometry(0.04, 0.04, 0.014, 12)), col("#2a5db8"), M4(T[0] - 0.18, QY + 0.8, T[2] - 0.32));
  for (let k = 0; k < 4; k++) qb.add(rbox(0.5 - 0.04 * k, 0.004, 0.012, 0.002), col("#8a7a5a"), M4(T[0] + 0.05, QY + 0.802, T[2] - 0.5 + 0.06 * k, 0.1));
  qb.build(group, true);

  // ---------------------------------------------------------------- animated pieces
  const ships = [0, 1, 2, 3, 4, 5].map(() => warship(group));
  const boat = rowboat(group, "#9a6a3c");
  { const pb2 = new Batch(); pole(pb2, 1.2, 0.5, 0, 3.0); pb2.build(boat.root, false); }
  const boatFlag = new Cloth("mx", 1.5, 1.0); boatFlag.mesh.position.set(1.2, 3.2, 0); boat.root.add(boatFlag.mesh);
  for (const s of ships) s.root.visible = false;
  boat.root.visible = false;
  // flying stone bricks: 40 small blocks, flung up and out when the fort is hit (BRICKS)
  const brickMeshes: THREE.Mesh[] = [];
  const brickMat = brickM("#d9c28e");
  for (let i = 0; i < 40; i++) { const m = new THREE.Mesh(cached("flyBrick", () => new THREE.BoxGeometry(0.9, 0.6, 0.6)), brickMat); m.castShadow = true; m.visible = false; group.add(m); brickMeshes.push(m); }
  const bseed = Array.from({ length: 40 }, (_, i) => { const q = rng(i * 7 + 3); return [(q() - 0.5) * 24, 3.5 + 3 * q(), -50 - 4 * q(), (q() - 0.5) * 7, 7 + 8 * q(), 4 + 7 * q(), q() * 6, (q() - 0.5) * 10]; });
  const wk = (c: Cloth, f: number, ph: number, amp = windAmp(f)) => c.update(f / FPS, amp, ph);

  const tick = (t: number, id: number) => {
    const f = Math.round(t * FPS), S = SHOTS[id - 1];
    ships.forEach((s, i) => {
      const p = shipPose(i, f); s.root.visible = p.vis;
      if (!p.vis) return;
      const bob = 0.1 * Math.sin(t * 1.6 + i * 2), roll = 0.02 * Math.sin(t * 1.2 + i), pitch = 0.012 * Math.sin(t * 1.0 + i * 1.7);
      s.root.position.set(p.x, bob, p.z); s.root.rotation.set(roll, p.ry, pitch, "YXZ"); s.root.scale.setScalar(p.s);
      s.cloths.forEach((c, j) => c.update(t, windAmp(f), i + j * 1.3));
    });
    const bp = boatPose(f); boat.root.visible = bp.vis;
    if (bp.vis) { boat.root.position.set(bp.x, 0.12 + 0.06 * Math.sin(f * 0.13), bp.z); boat.root.rotation.set(0.03 * Math.sin(f * 0.17), bp.ry, 0.04 * Math.sin(f * 0.11), "YXZ"); boat.oars.forEach((o, j) => { o.rotation.y = (j ? -1 : 1) * (0.5 + 0.05 * Math.sin(f * 0.1)); }); wk(boatFlag, f, 0.4, 0.9); }
    // the flags: the Mexican flag on the islet and on the commander's pole; the French flag climbs the harbour tower at FLAGUP
    wk(flagIsle, f, 0.3); mxWall.mesh.visible = f < EV.FLAGUP; wk(mxWall, f, 1.1);
    const up = clamp01((f - EV.FLAGUP) / 24);
    frHigh.mesh.visible = f >= EV.FLAGUP - 1 && S.set === "harbour";
    frHigh.mesh.position.set(TX, WY + SPOT.TOWER_H + 0.4 + 3.6 * glide(up) + 0.0, TZ); wk(frHigh, f, 0.8, 1.3);
    // bricks
    brickMeshes.forEach((m, i) => {
      const s = (f - EV.BRICKS - (i % 8) * 0.6) / FPS, d = bseed[i];
      const on = s >= 0 && s < 2.2; m.visible = on;
      if (!on) return;
      const g = 9.8, y = d[1] + d[4] * s - 0.5 * g * s * s;
      m.position.set(d[0] + d[3] * s, Math.max(0.6, y), d[2] + d[5] * s); m.rotation.set(d[6] + s * d[7], s * d[7] * 0.6, s * 3);
      m.scale.setScalar(0.75 + 0.1 * (i % 3));
    });
  };
  void FZ; void tufts; void lerp; void EV; void plasterM; void DECK_Y;
  return { name: "harbour", group, tick };
};
