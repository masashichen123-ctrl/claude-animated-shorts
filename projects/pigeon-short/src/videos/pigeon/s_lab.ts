// The 1940s lab and Skinner's bench (owner: sets).
// LAB (warm window key, teal wainscot, oak floor, a red round rug): the gleaming nose cone on its stand with a round brass hatch (the
//   lid swings open in shot 1), a green chalkboard on the back wall (live chalk drawing: the plan, then the rule), the pigeon table, jar
//   shelves, a window glowing gold behind the cone.
// BENCH: a long lab bench with the Skinner training box (an open-front chamber, a lit bullseye key, a pellet chute and a cup) and the
//   ballot box with three slots, a green lamp and a toy missile hanging above it that swerves in time with the votes.
import * as THREE from "three";
import * as P from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, lathe, V, quad, ground, woodM, shiny, SetRig, Mat } from "./build";
import { SPOT, EV, hatchOpen, keyLit, swerve, smooth, clamp01 } from "./story";
import { brassM, steelL, steelD, goldM, chromeM } from "./mat";
import { plasterM, panelM, Hole, CREAM, gloss } from "./setkit";
import { room, windowIn, pendant, jarShelf, floorWood, ogive, noseGeo, toyMissile, deskLamp } from "./kit2";
import { live, redraw, boardPlan, boardRule, bullseye, Live } from "./pics";

const rug = () => texM("labRug", () => P.carpetHD("#b8402e", "#e8c060"));

// =================================================================================================================
// LAB
// =================================================================================================================
type LabRig = SetRig & { board: Live; lid: THREE.Group };
export const buildLab = (): LabRig => {
  const group = new THREE.Group(), sh = new Batch(), cb = new Batch(), b = new Batch();
  const X0 = -5.2, X1 = 5.2, Z0 = -7, Z1 = 6, H = 6.2, C = SPOT.CONE, HT = SPOT.HATCH, BD = SPOT.BOARD;
  const win1: Hole = { u0: -4.3, u1: -2.5, v0: 1.3, v1: 4.6, arch: true }, win2: Hole = { u0: 6.8, u1: 9.4, v0: 1.25, v1: 4.2, arch: true };
  const pl = room(sh, cb, { X0, X1, Z0, Z1, H, back: plasterM("#f2e3b8"), left: plasterM("#ecd9a8"), right: plasterM("#ecd9a8"), front: plasterM("#ecd9a8"), floor: floorWood("#9a6238"), ceil: plasterM("#d9c8a0"),
    holes: { back: [win1], left: [win2] } });
  windowIn(sh, win1, pl.back, "#ffd48a", 1.9, 2, 1); windowIn(sh, win2, pl.left, "#ffd48a", 1.9, 3, 1);
  // teal wainscot with a wooden rail
  const teal = panelM("#2f8a84"), rail = woodM("#6a4228");
  rb(sh, teal, X0, X1, 0, 1.1, Z0 + 0.0, Z0 + 0.1, 0.02, 2); rb(sh, teal, X0, X0 + 0.1, 0, 1.1, Z0, Z1, 0.02, 2); rb(sh, teal, X1 - 0.1, X1, 0, 1.1, Z0, Z1, 0.02, 2);
  rb(sh, rail, X0, X1, 1.1, 1.17, Z0, Z0 + 0.14, 0.015); rb(sh, rail, X0, X0 + 0.14, 1.1, 1.17, Z0, Z1, 0.015); rb(sh, rail, X1 - 0.14, X1, 1.1, 1.17, Z0, Z1, 0.015);
  // skirting
  rb(sh, woodM("#4a2e1a"), X0, X1, 0, 0.14, Z0, Z0 + 0.06, 0.01);
  // ---- the red round rug under the cone ----
  b.add(new THREE.CircleGeometry(2.1, 40).rotateX(-Math.PI / 2).translate(C[0], 0.012, C[2] + 0.2), rug());
  // ---- the nose cone on its stand ----
  const HR = SPOT.HATCH_R, R = 1.0, CH = 3.5, y0 = 0.5, steel = shiny("#cfd9ea", 90), cone = noseGeo(R, CH, 48);
  b.add(cached("labPlate", () => new THREE.CylinderGeometry(1.3, 1.35, 0.14, 28)), steelD(), M4(C[0], 0.07, C[2]));
  b.add(cached("labCol", () => new THREE.CylinderGeometry(0.9, 1.05, 0.36, 28)), steelD(), M4(C[0], 0.32, C[2]));
  for (let k = 0; k < 3; k++) { const a = (k / 3) * 6.283 + 0.4; b.add(rod(V(C[0] + 1.2 * Math.cos(a), 0.1, C[2] + 1.2 * Math.sin(a)), V(C[0] + 0.62 * Math.cos(a), 0.9, C[2] + 0.62 * Math.sin(a)), 0.05, 0.04, 8), steelD()); }
  b.add(cone, steel, M4(C[0], y0, C[2]));
  b.add(lathe("noseRed", Array.from({ length: 12 }, (_, i) => { const u = 0.86 + (0.14 * i) / 11; return [ogive(u, R) + 0.012, u * CH] as [number, number]; }), 40), shiny("#d8342e", 80), M4(C[0], y0, C[2]));
  for (const u of [0.1, 0.3, 0.62]) b.add(cached(`noseBand${u}`, () => new THREE.TorusGeometry(ogive(u, R) + 0.012, 0.03, 8, 40).rotateX(Math.PI / 2)), u === 0.1 ? col("#d8342e") : steelD(), M4(C[0], y0 + u * CH, C[2]));
  for (let k = 0; k < 18; k++) { const a = (k / 18) * 6.283, u = 0.3, r2 = ogive(u, R) + 0.03; b.add(cached("rivet", () => new THREE.SphereGeometry(0.03, 6, 5)), brassM(), M4(C[0] + Math.cos(a) * r2, y0 + u * CH + 0.07, C[2] + Math.sin(a) * r2)); }
  // the hatch: a steel collar, a brass ring, the dark inside, a sill (hides the pigeons' bodies); the lid swings on a hinge
  b.add(cached("hatchCollar" + HR, () => new THREE.CylinderGeometry(HR + 0.06, HR + 0.06, 0.5, 28, 1, true).rotateX(Math.PI / 2)), steelD(), M4(HT[0], HT[1], HT[2] - 0.2));
  b.add(cached("hatchDark" + HR, () => new THREE.CircleGeometry(HR, 28)), col("#2a1c30"), M4(HT[0], HT[1], HT[2] - 0.3));
  b.add(cached("hatchRing" + HR, () => new THREE.TorusGeometry(HR + 0.02, 0.065, 10, 32)), brassM(), M4(HT[0], HT[1], HT[2] + 0.03));
  rb(b, steelL(), HT[0] - HR - 0.07, HT[0] + HR + 0.07, HT[1] - HR + 0.02, HT[1] - HR + 0.16, HT[2] - 0.35, HT[2] + 0.26, 0.04);
  const lid = new THREE.Group(), lb = new Batch();
  lb.add(cached("hatchLid" + HR, () => new THREE.CylinderGeometry(HR + 0.08, HR + 0.08, 0.09, 28).rotateX(Math.PI / 2)), steel, M4(HR + 0.1, 0, 0));
  lb.add(cached("hatchLidRing" + HR, () => new THREE.TorusGeometry(HR - 0.08, 0.035, 8, 28)), brassM(), M4(HR + 0.1, 0, 0.06));
  lb.add(cached("hatchWheel", () => new THREE.TorusGeometry(0.15, 0.03, 8, 20)), brassM(), M4(HR + 0.1, 0, 0.12));
  for (let k = 0; k < 4; k++) lb.add(rod(V(HR + 0.1 - 0.15 * Math.cos((k * Math.PI) / 4), -0.15 * Math.sin((k * Math.PI) / 4), 0.12), V(HR + 0.1 + 0.15 * Math.cos((k * Math.PI) / 4), 0.15 * Math.sin((k * Math.PI) / 4), 0.12), 0.02, 0.02, 5), brassM());
  lb.build(lid, true); lid.position.set(HT[0] - HR - 0.1, HT[1], HT[2] + 0.07); group.add(lid);
  // ---- the chalkboard ----
  const bw = SPOT.BOARD_W, bh = SPOT.BOARD_H, board = live(1024, 970);
  rb(b, woodM("#5a3a22"), BD[0] - bw / 2 - 0.1, BD[0] + bw / 2 + 0.1, BD[1] - bh / 2 - 0.1, BD[1] + bh / 2 + 0.1, Z0 + 0.0, Z0 + 0.07, 0.02);
  rb(b, woodM("#5a3a22"), BD[0] - bw / 2 - 0.1, BD[0] + bw / 2 + 0.1, BD[1] - bh / 2 - 0.2, BD[1] - bh / 2 - 0.08, Z0 + 0.0, Z0 + 0.2, 0.02);
  for (let k = 0; k < 3; k++) rb(b, col("#fbf6e6"), BD[0] - 0.6 + k * 0.12, BD[0] - 0.54 + k * 0.12, BD[1] - bh / 2 - 0.08, BD[1] - bh / 2 - 0.05, Z0 + 0.08, Z0 + 0.14, 0.005);
  rb(b, col("#c8a050"), BD[0] + 0.5, BD[0] + 0.75, BD[1] - bh / 2 - 0.08, BD[1] - bh / 2 - 0.03, Z0 + 0.06, Z0 + 0.16, 0.012);
  const bm = new THREE.MeshBasicMaterial({ map: board.tex, color: new THREE.Color(0.88, 0.88, 0.88) }); bm.userData.bloom = false;
  const bp = new THREE.Mesh(new THREE.PlaneGeometry(bw, bh), bm); bp.position.set(BD[0], BD[1], Z0 + 0.075); group.add(bp);
  // ---- the pigeon table ----
  const T = SPOT.TABLE, tw = woodM("#7a4a28");
  rb(b, woodM("#a86a38"), T[0] - 1.5, T[0] + 1.5, T[1] - 0.08, T[1], T[2] - 0.55, T[2] + 0.55, 0.03);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) rb(b, tw, T[0] + sx * 1.38 - 0.05, T[0] + sx * 1.38 + 0.05, 0, T[1] - 0.08, T[2] + sz * 0.45 - 0.05, T[2] + sz * 0.45 + 0.05, 0.015);
  rb(b, tw, T[0] - 1.4, T[0] + 1.4, 0.3, 0.36, T[2] - 0.45, T[2] - 0.4, 0.01);
  b.add(cached("seedBag", () => new THREE.CylinderGeometry(0.15, 0.2, 0.34, 10)), col("#d8b878"), M4(T[0] - 1.35, T[1] + 0.17, T[2] - 0.35));
  // ---- the right wall: jar shelves, a tall cabinet, the wall clock ----
  jarShelf(b, 2.2, 5.0, 1.7, Z0 + 0.12, Z0 + 0.5, 4); jarShelf(b, 2.2, 5.0, 2.4, Z0 + 0.12, Z0 + 0.5, 9); jarShelf(b, 2.2, 5.0, 3.1, Z0 + 0.12, Z0 + 0.5, 14);
  rb(b, woodM("#6a4228"), X1 - 0.8, X1 - 0.05, 0, 2.2, -3.0, -1.2, 0.04); rb(b, glowless("#bfe4e0"), X1 - 0.78, X1 - 0.5, 0.3, 2.0, -2.95, -1.25, 0.02);
  jarShelf(b, -5.0, -3.2, 1.2, Z0 + 0.12, Z0 + 0.5, 21);
  b.add(cached("labClock", () => new THREE.CylinderGeometry(0.34, 0.34, 0.1, 24).rotateX(Math.PI / 2)), brassM(), M4(-0.2, 3.25, Z0 + 0.12)); b.add(cached("labClockD", () => new THREE.CircleGeometry(0.29, 24)), cachedDial(), M4(-0.2, 3.25, Z0 + 0.18));
  pendant(b, -1.3, H, 3.1, -3.4, "#2a7a6a"); pendant(b, 1.3, H, 3.1, -2.4, "#2a7a6a");
  b.add(cached("stool", () => new THREE.CylinderGeometry(0.22, 0.22, 0.06, 14)), woodM("#8a5a34"), M4(3.2, 0.6, -1.0)); for (const k of [0, 1, 2]) { const a = k * 2.1; b.add(rod(V(3.2 + 0.16 * Math.cos(a), 0, -1.0 + 0.16 * Math.sin(a)), V(3.2 + 0.13 * Math.cos(a), 0.6, -1.0 + 0.13 * Math.sin(a)), 0.025, 0.022, 5), woodM("#8a5a34")); }
  sh.build(group, false); cb.build(group, false); b.build(group, true);
  return {
    name: "lab", group, board, lid,
    tick: (t, id, f) => {
      lid.rotation.y = -2.5 * hatchOpen(id, f);
      if (id === 2) { const r = EV.PLAN2.map((f0, i) => Math.round(Math.max(0, Math.min(1, (f - f0 + (i === 0 ? 14 : 8)) / (i % 2 === 1 ? 8 : 12))) * 20) / 20); redraw(board, "p" + r.join(","), (g, w, h) => boardPlan(g, w, h, r)); }
      else if (id === 6) { const k = Math.round(clamp01((f - EV.RULE6 + 2) / 18) * 24) / 24; redraw(board, "r" + k, (g, w, h) => boardRule(g, w, h, k)); }
      else redraw(board, "p1,1,1,1,1", (g, w, h) => boardPlan(g, w, h, [1, 1, 1, 1, 1]));
      void t;
    },
  };
};
const glowless = (c: string) => col(c);
const cachedDial = () => texM("labDial", () => P.dialHD("#f6efdc", false));

// =================================================================================================================
// BENCH
// =================================================================================================================
type BenchRig = SetRig & { keyMat: THREE.MeshBasicMaterial; lamp: THREE.MeshBasicMaterial; toy: THREE.Group; keyTex: Live };
export const buildBench = (): BenchRig => {
  const group = new THREE.Group(), sh = new Batch(), cb = new Batch(), b = new Batch();
  const X0 = -5, X1 = 5, Z0 = -4, Z1 = 4, H = 3.7, BX = SPOT.BOX, K = SPOT.KEY, BL = SPOT.BAL, TY = 0.95;
  const win: Hole = { u0: 7.0, u1: 8.6, v0: 1.3, v1: 3.1 };
  const pl = room(sh, cb, { X0, X1, Z0, Z1, H, back: plasterM("#3f8f8a"), left: plasterM("#ecd9a8"), right: plasterM("#ecd9a8"), front: plasterM("#ecd9a8"), floor: floorWood("#8a5a34"), ceil: plasterM("#d9c8a0"), holes: { left: [win] } });
  windowIn(sh, win, pl.left, "#ffd48a", 1.9, 1, 1);
  rb(sh, panelM("#2a6a66"), X0, X1, 0, 1.2, Z0, Z0 + 0.1, 0.02, 2);
  jarShelf(b, -4.6, 0.6, 2.3, Z0 + 0.1, Z0 + 0.5, 31); jarShelf(b, 0.8, 4.6, 2.9, Z0 + 0.1, Z0 + 0.5, 32); jarShelf(b, -4.6, -0.4, 3.3, Z0 + 0.1, Z0 + 0.5, 33);
  // the bench: a thick top, drawer fronts, brass pulls
  rb(b, woodM("#a86a38"), -4.8, 4.8, TY - 0.09, TY, -1.5, 1.7, 0.035);
  rb(b, woodM("#6a4228"), -4.7, 4.7, 0, TY - 0.09, -1.4, 1.6, 0.03);
  for (let k = 0; k < 8; k++) { rb(b, woodM("#8a5a34"), -4.5 + k * 1.15, -3.5 + k * 1.15, 0.12, 0.82, 1.6, 1.64, 0.012); b.add(cached("bnKnob", () => new THREE.SphereGeometry(0.035, 8, 6)), brassM(), M4(-4.0 + k * 1.15, 0.5, 1.68)); }
  // ---- the Skinner training box: an open-front chamber ----
  const wd = woodM("#5a3a22"), steel = steelL(), IW = 0.65, bx0 = BX[0] - IW, bx1 = BX[0] + IW, by1 = 2.1, bz0 = -0.85, bz1 = 0.35;
  rb(b, col("#f0e2b0"), bx0, bx1, TY, by1, bz0 - 0.04, bz0, 0.01);                                  // back wall (cream enamel)
  rb(b, col("#e8d9a4"), bx0 - 0.06, bx0, TY, by1, bz0, bz1, 0.01); rb(b, col("#e8d9a4"), bx1, bx1 + 0.06, TY, by1, bz0, bz1, 0.01);  // side walls
  rb(b, col("#e0d0a0"), bx0 - 0.06, bx1 + 0.06, by1, by1 + 0.07, bz0 - 0.04, bz1 + 0.04, 0.02);                                      // ceiling
  for (let k = 0; k < 26; k++) b.add(rod(V(bx0 + 0.04 + k * ((bx1 - bx0 - 0.08) / 25), TY + 0.05, bz0 + 0.02), V(bx0 + 0.04 + k * ((bx1 - bx0 - 0.08) / 25), TY + 0.05, bz1 - 0.02), 0.012, 0.012, 5), steel);   // the grid floor
  rb(b, steelD(), bx0 - 0.06, bx1 + 0.06, TY, TY + 0.04, bz0 - 0.04, bz1 + 0.04, 0.01);
  // front frame: walnut posts + a top rail + a low rail, brass corner caps
  for (const x of [bx0 - 0.1, bx1 + 0.04]) { rb(b, wd, x, x + 0.1, TY, by1 + 0.1, bz1 - 0.02, bz1 + 0.1, 0.02); b.add(cached("bxCap", () => new THREE.SphereGeometry(0.07, 8, 6)), brassM(), M4(x + 0.05, by1 + 0.15, bz1 + 0.05)); }
  rb(b, wd, bx0 - 0.1, bx1 + 0.14, by1 + 0.0, by1 + 0.12, bz1 - 0.02, bz1 + 0.1, 0.02); rb(b, wd, bx0 - 0.1, bx1 + 0.14, TY, TY + 0.1, bz1 - 0.02, bz1 + 0.1, 0.02);
  // the lit key: a round brass-rimmed panel with the bullseye picture
  const keyTex = live(512, 512), keyMat = new THREE.MeshBasicMaterial({ map: keyTex.tex, color: new THREE.Color(1, 1, 1) });
  const kd = new THREE.Mesh(new THREE.CircleGeometry(SPOT.KEY_R, 32), keyMat); kd.position.set(K[0], K[1], bz0 + 0.012); group.add(kd);
  b.add(cached("keyRim", () => new THREE.TorusGeometry(SPOT.KEY_R + 0.025, 0.03, 8, 32)), brassM(), M4(K[0], K[1], bz0 + 0.03));
  // the pellet chute (a brass pipe from the ceiling), the cup on the floor, the hopper jar on top
  b.add(rod(V(-1.14, by1, bz0 + 0.1), V(-1.14, 1.45, bz0 + 0.1), 0.045, 0.045, 8), brassM()); b.add(cached("chuteMouth", () => new THREE.CylinderGeometry(0.06, 0.04, 0.07, 10)), brassM(), M4(-1.14, 1.42, bz0 + 0.1));
  b.add(cached("hopper", () => new THREE.CylinderGeometry(0.2, 0.2, 0.34, 16)), col("#cfe8e4"), M4(-1.14, by1 + 0.3, bz0 + 0.1)); b.add(cached("hopperFill", () => new THREE.CylinderGeometry(0.18, 0.18, 0.2, 16)), col("#a8743a"), M4(-1.14, by1 + 0.24, bz0 + 0.1));
  b.add(cached("hopperCap", () => new THREE.CylinderGeometry(0.1, 0.2, 0.08, 16)), brassM(), M4(-1.14, by1 + 0.51, bz0 + 0.1));
  b.add(cached("cup", () => new THREE.CylinderGeometry(0.1, 0.075, 0.05, 14)), steelL(), M4(-1.14, TY + 0.075, -0.3));
  b.add(cached("lampRed", () => new THREE.SphereGeometry(0.06, 10, 8)), glow("#ff5a3a", 2.0), M4(bx1 - 0.15, by1 + 0.15, bz0 + 0.3));
  // ---- the ballot box: a wooden box with three slots, brass bands and a star plate, a green lamp, the toy missile above ----
  const bb0 = BL[0] - 0.75, bb1 = BL[0] + 0.75, bt = 1.5, zb0 = -0.35, zb1 = 0.35, bwd = woodM("#8a5230");
  rb(b, bwd, bb0, bb1, TY, bt, zb0, zb1, 0.04); rb(b, woodM("#6a4228"), bb0 - 0.04, bb1 + 0.04, bt - 0.04, bt + 0.04, zb0 - 0.04, zb1 + 0.04, 0.03);
  for (const x of [bb0 + 0.12, bb1 - 0.12]) rb(b, brassM(), x - 0.04, x + 0.04, TY, bt, zb0 - 0.01, zb1 + 0.01, 0.01);
  for (const x of SPOT.SLOTS) { rb(b, col("#1a1018"), x - 0.15, x + 0.15, bt + 0.04, bt + 0.052, 0.04, 0.12, 0.003); rb(b, brassM(), x - 0.19, x + 0.19, bt + 0.04, bt + 0.06, 0.01, 0.16, 0.006); rb(b, col("#1a1018"), x - 0.15, x + 0.15, bt + 0.058, bt + 0.065, 0.045, 0.115, 0.002); }
  b.add(cached("balPlate", () => new THREE.CircleGeometry(0.17, 24)), brassM(), M4(BL[0] + 0.22, 1.22, zb1 + 0.012));
  const lampM = new THREE.MeshBasicMaterial({ color: new THREE.Color(0.2, 0.9, 0.3) });
  const lampMesh = new THREE.Mesh(new THREE.SphereGeometry(0.075, 12, 10), lampM); lampMesh.position.set(BL[0] - 0.4, 1.22, zb1 + 0.05); group.add(lampMesh);
  b.add(cached("lampRing", () => new THREE.TorusGeometry(0.085, 0.022, 6, 16)), brassM(), M4(BL[0] - 0.4, 1.22, zb1 + 0.03));
  // the toy missile: a wire from the ceiling to a little pivot head, the missile hangs level
  const toy = new THREE.Group(), tm = toyMissile(0.95); toy.add(tm); toy.position.set(SPOT.TOYM[0], SPOT.TOYM[1], SPOT.TOYM[2]);
  const wire = new Batch(); wire.add(rod(V(0, 0.0, 0), V(0, H - SPOT.TOYM[1], 0), 0.008, 0.008, 4), col("#222")); wire.add(cached("pivot", () => new THREE.SphereGeometry(0.05, 8, 6)), brassM(), M4(0, 0.06, 0)); wire.build(toy, false);
  tm.position.set(0, -0.02, 0); toy.add(tm); group.add(toy);
  // clutter: a seed sack, a stopwatch, a stack of record cards
  b.add(cached("sack", () => new THREE.SphereGeometry(0.28, 10, 8).scale(1, 0.8, 0.8)), col("#d8b878"), M4(3.4, TY + 0.22, 0.3)); rb(b, col("#fbf6e6"), 2.6, 3.0, TY, TY + 0.1, 0.4, 0.9, 0.01); deskLamp(b, 4.0, TY, -0.8, 0);
  pendant(b, -1.4, H, 3.1, 0.4, "#2a7a6a"); pendant(b, 1.6, H, 3.1, 0.4, "#2a7a6a");
  sh.build(group, false); cb.build(group, false); b.build(group, true);
  return {
    name: "bench", group, keyMat, lamp: lampM, toy, keyTex,
    tick: (t, id, f) => {
      const lit = id === 3 ? keyLit(f) : 0;
      let flash = 0;
      for (const p of EV.PECK3) if (id === 3 && f >= p && f < p + 6) flash = 1 - (f - p) / 6;
      redraw(keyTex, "k" + Math.round(lit * 10) + "f" + Math.round(flash * 4), (g, w, h) => {
        g.fillStyle = "#fff6d0"; g.fillRect(0, 0, w, h); bullseye(g, w / 2, h / 2, w * 0.46);
        if (lit < 1) { g.fillStyle = `rgba(30,22,34,${1 - lit})`; g.fillRect(0, 0, w, h); }
        if (flash > 0) { g.fillStyle = `rgba(255,255,255,${0.5 * flash})`; g.fillRect(0, 0, w, h); }
      });
      const kk = 0.72 + 0.28 * lit + 0.45 * flash; keyMat.color.setRGB(kk, kk, kk);
      let pulse = 0; for (const v of EV.VOTE7) if (id === 7 && f >= v + 4 && f < v + 12) pulse = Math.sin(((f - v - 4) / 8) * Math.PI);
      lampM.color.setRGB(0.1 + 0.5 * pulse, 0.45 + 1.7 * pulse, 0.15 + 0.4 * pulse);
      toy.rotation.set(0, id === 7 ? swerve(f) : 0, id === 7 ? 0.12 * Math.sin(f * 0.35) : 0);
      void t;
    },
  };
};
void smooth; void chromeM; void goldM; void gloss; void quad; void ground; void CREAM; void ({} as Mat);
