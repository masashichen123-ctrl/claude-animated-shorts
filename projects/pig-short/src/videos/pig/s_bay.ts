// The bay set of "The Pig War" (owner: sets): the San Juan strait on a bright day (rich blue water, a sand beach, rocks, driftwood), the
// grassy American headland with the blue-tent camp, the flag and the cannon, dark firs, far green islands and snowy peaks; three
// 1850s wooden warships, four rowboats, the planted Stars and Stripes and the two huge finale flags. The tick poses everything from
// the story timelines (ships, boats, oars, flags, the swinging cannons).
import * as THREE from "three";
import { rng } from "./paint";
import { Batch, M4, rbox, rb, col, hillRing, SetRig, shiny } from "./build";
import { SPOT, FPS, EV, bayY, bayShore, shipPose, boatPose, marineBoat, windAmp, swingK, glide, smooth, lerp, SHOTS } from "./story";
import { groundVC, lerpC, forest, fir, peak, massif, Cloth, pole, tent, barrel, crateAt, sandbags, balls, cannon, campfire, warship, rowboat, rock, log, tufts, DECK_Y } from "./props3d";

const sst = (a: number, b: number, x: number) => smooth((x - a) / (b - a));

export const buildBay = (): SetRig => {
  const group = new THREE.Group(); group.name = "bay";
  const b = new Batch(), r = rng(11);
  // ---- ground: sand along the water, grass inland and up the headland, a darker green under the firs ----
  groundVC(group, -120, 120, -34, 70, bayY, (x, z, y) => {
    const sz = bayShore(x), n = Math.sin(x * 0.7) * Math.cos(z * 0.5) * 0.04;
    const grass = Math.max(sst(sz + 6, sz + 12, z), sst(0.9, 2.4, y));
    const sand = lerpC("#ecd9a8", "#d9c08a", sst(0, 5, z - sz) + n);
    const wet = lerpC("#cdb88a", "#ecd9a8", sst(-1.2, 0.2, y));
    const gcol = lerpC("#5fae42", "#4a9a3a", sst(0, 14, z - sz) + 0.4 * Math.sin(x * 0.3 + z * 0.2)).lerp(new THREE.Color("#7cc050"), sst(1.5, 3.8, y) * 0.5);
    return (y < 0.28 ? wet : sand).clone().lerp(gcol, grass);
  }, 2, 7);
  // ---- shore rocks and driftwood, grass tufts ----
  for (const [x, z, s] of [[-18, -5, 1.7], [-14, -9, 1.2], [-1.5, -4.8, 1.0], [7.8, -3.4, 1.3], [13, -3.2, 0.9], [-26, -2, 1.8], [22, -3.6, 1.4], [-6.6, -12.5, 1.5]] as number[][])
    rock(b, x, Math.max(bayY(x, z), 0) - 0.05, z, 1.3 * s, 0.8 * s, 1.0 * s, Math.round(x + z), r() * 3, Math.round(x) % 3);
  for (const [x, z, L, ry] of [[10.5, 5.4, 5.2, 0.3], [-9.5, 9, 4.0, -0.2], [20, 2, 3.4, 0.5]] as number[][]) log(b, x, bayY(x, z), z, L, 0.28, ry);
  tufts(b, 0, 14, 4, 24, 70, 5, bayY, 1.0); tufts(b, -9, 6, 2, 14, 50, 8, bayY, 1.0); tufts(b, 12, 12, 2, 12, 40, 9, bayY, 1.0);
  // ---- firs: on the headland flanks and behind the camp, a wooded rise behind the camera, left and right edges ----
  forest(b, -34, -8, -26, 10, 46, 21, bayY, 8, 15, (x, z) => { const dx = (x + 6.2) / 7.2, dz = (z + 9) / 8.2; return dx * dx + dz * dz < 0.7 || z > 4 && x > -12; });
  forest(b, -70, -34, -30, 30, 40, 23, bayY, 9, 16);
  forest(b, 28, 70, -20, 24, 36, 24, bayY, 9, 15);
  forest(b, -60, 60, 26, 52, 70, 25, bayY, 8, 15);
  for (const [x, z, h] of [[-11.5, -15, 11], [-7, -18, 12], [-13.5, -4, 10], [0.0, -14, 9], [-12, 0.5, 9]] as number[][]) fir(b, x, bayY(x, z), z, h, Math.round(x * 7 + z), 0);
  // ---- the American camp on the headland ----
  const camp = (x: number, z: number) => bayY(x, z);
  tent(b, -8.6, camp(-8.6, -11.4), -11.4, 0.5, "#3f78c8", 1.45); tent(b, -4.2, camp(-4.2, -12.2), -12.2, -0.2, "#3b6fba", 1.3);
  tent(b, -10.6, camp(-10.6, -7.4), -7.4, 0.9, "#4a82d2", 1.25); tent(b, -6.4, camp(-6.4, -6.8), -6.8, 0.1, "#3f78c8", 1.1);
  campfire(b, -4.9, camp(-4.9, -9.2), -9.2, 1.0);
  for (const [x, z, s] of [[-2.6, -9.6, 1], [-2.4, -8.9, 0.9], [-11.2, -10.8, 1]] as number[][]) barrel(b, x, camp(x, z), z, s);
  for (const [x, z, ry] of [[-2.0, -10.9, 0.3], [-1.8, -11.9, -0.2], [-12.0, -9.2, 0.7]] as number[][]) crateAt(b, x, camp(x, z), z, 1.0, 0.8, 0.8, ry);
  balls(b, -0.8, camp(-0.8, -6.2), -6.2, 1.0);
  sandbags(b, -1.2, camp(-1.2, -3.0), -3.0, 3.0, 2, -0.7, 4);
  pole(b, SPOT.FLAG_US[0], camp(SPOT.FLAG_US[0], SPOT.FLAG_US[2]), SPOT.FLAG_US[2], 6.6);
  b.build(group, true);
  // ---- far water: green islands with firs, the far shore, snowy peaks ----
  const far = new Batch();
  for (const [x, z, R, H] of [[-52, -84, 30, 9], [62, -100, 40, 12], [4, -140, 70, 16], [-100, -120, 50, 12]] as number[][]) {
    rock(far, x, -2, z, R, H, R * 0.6, Math.round(x + z), 0.3, 2);
    for (let i = 0; i < 18; i++) { const a = r() * 6.28, d = r() * R * 0.7, fx = x + Math.cos(a) * d, fz = z + Math.sin(a) * d * 0.6; fir(far, fx, H * 0.75 - 2 + 0.4 * r(), fz, 7 + 5 * r(), Math.round(fx * 3 + fz), 2); }
  }
  far.build(group, false);
  for (const [x, z, W, H, s] of [[10, -250, 560, 130, 3], [-340, -200, 320, 95, 7], [330, -190, 300, 85, 11]] as number[][]) massif(group, x, z, W, 90, H, s);
  // far green ridges behind the water
  const ridge = new Batch(); hillRing(ridge, 0, 0, 230, 8, 22, 12, "#2f6a48"); ridge.build(group, false);

  // ---- animated pieces ----
  const flagUS = new Cloth("us", 2.5, 1.5); flagUS.mesh.position.set(SPOT.FLAG_US[0], camp(SPOT.FLAG_US[0], SPOT.FLAG_US[2]) + 6.3, SPOT.FLAG_US[2]); group.add(flagUS.mesh);
  const can = cannon(group, 1.5); can.root.position.set(SPOT.CANNON_US[0], camp(SPOT.CANNON_US[0], SPOT.CANNON_US[2]), SPOT.CANNON_US[2]);
  const ships = [0, 1, 2].map(() => warship(group, { flagJack: true }));
  const bowGuns = ships.map((s) => { const c = cannon(s.root, 1.3); c.root.position.set(6.4, DECK_Y, 0); return c; });
  const boats = [0, 1, 2, 3].map((k) => rowboat(group, k === 3 ? "#8a5a34" : "#7a4e2c"));
  // Pickett's flag, planted at PLANT5; the two finale flags
  const planted = new THREE.Group(), pb = new Batch(); pole(pb, 0, 0, 0, 3.3); pb.build(planted, false);
  const flagP = new Cloth("us", 1.5, 0.95); flagP.mesh.position.set(0, 3.0, 0); planted.add(flagP.mesh);
  planted.position.set(SPOT.PLANT[0], bayY(SPOT.PLANT[0], SPOT.PLANT[2]), SPOT.PLANT[2]); group.add(planted);
  const fin = new THREE.Group(), fb = new Batch();
  for (const x of [-3.6, 3.4]) pole(fb, x, 0, 0, 10.5);
  fb.build(fin, false);
  const finUS = new Cloth("us", 5.0, 3.1), finJ = new Cloth("jack", 5.0, 2.5);
  finUS.mesh.position.set(-3.5, 9.4, 0); finJ.mesh.position.set(3.5, 9.4, 0); finJ.mesh.scale.x = -1;
  fin.add(finUS.mesh, finJ.mesh); fin.position.set(0, bayY(0, 4), 4); group.add(fin);
  for (const s of ships) s.root.visible = false;
  boats.forEach((o) => (o.root.visible = false));
  const wk = (c: Cloth, f: number, ph: number, amp = windAmp(f)) => c.update(f / FPS, amp, ph);

  const tick = (t: number, id: number) => {
    const f = Math.round(t * FPS), S = SHOTS[id - 1];
    // US cannon + the bow gun of ship 0: swing round to face each other in the hook
    const k = f < 200 ? swingK(f) : 1;
    can.root.rotation.y = lerp(-2.0, 0.8, k);
    for (const [i, bg] of bowGuns.entries()) bg.root.rotation.y = i === 0 && f < 200 ? lerp(1.5, 0.0, k) : 0;
    // warships
    ships.forEach((s, i) => {
      const p = shipPose(i, f); s.root.visible = p.vis;
      if (!p.vis) return;
      const bob = 0.05 * Math.sin(t * 1.6 + i * 2), pitch = 0.012 * Math.sin(t * 1.2 + i);
      s.root.position.set(p.x, bob, p.z); s.root.rotation.set(0, p.ry, pitch, "YXZ"); s.root.scale.setScalar(p.s);
      s.funG.visible = !(id === 18 && i === 0); s.sailG.visible = !(id === 18 && i === 0);
      s.cloths.forEach((c, j) => c.update(t, windAmp(f), i + j * 1.3));
    });
    // flags
    flagUS.mesh.visible = S.set === "bay"; wk(flagUS, f, 0.3);
    planted.visible = f >= EV.PLANT5 - 4 && f < 770; wk(flagP, f, 1.1, 1.0);
    fin.visible = f >= 1410 && f < 1462; wk(finUS, f, 0.2, 1.8); wk(finJ, f, 1.4, 1.8);
    // boats: the landing boat (segments 15-16), the Marines' boats (segment 34)
    const bp = boatPose(f), landing = f >= 566 && f < 683;
    boats[0].root.visible = landing; boats[0].root.position.set(bp.x, bayY(bp.x, bp.z) < 0 ? 0.08 : 0.08, bp.z); boats[0].root.rotation.set(0, bp.ry, 0.02 * Math.sin(f * 0.3));
    boats[0].oars.forEach((o, j) => { o.rotation.y = (j ? -1 : 1) * (1.15 + 0.35 * Math.sin(bp.row + j)); });
    for (let j = 0; j < 3; j++) {
      const mb = marineBoat(j, f), vis = f >= 1365 && f < 1410, o = boats[j + 1];
      o.root.visible = vis; o.root.position.set(mb.x, 0.08 + 0.04 * Math.sin(f * 0.2 + j), mb.z); o.root.rotation.set(0, mb.ry, 0.02 * Math.sin(f * 0.25 + j));
      o.oars.forEach((oo, q) => { oo.rotation.y = (q ? -1 : 1) * (1.15 + 0.3 * Math.sin(mb.row + q + j)); });
    }
  };
  void M4; void rbox; void rb; void col; void shiny; void glide;
  return { name: "bay", group, tick };
};
