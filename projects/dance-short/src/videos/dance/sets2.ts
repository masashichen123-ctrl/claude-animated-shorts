// Sets 2 of "The Great Stink" (owner: sets): the cutaway terrace of houses (toilets, pipes, the outfall), the river cauldron, the
// cholera ward, the treasury. (sets3.ts: city cross-section, drawing office, sewer, pumping station, countryside.)
import * as THREE from "three";
import * as P from "./paint";
import { ctex } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, lam, rod, cached, lathe, V, woodM, shiny, SetRig, unlit, uvFrom, plate, terrain, groundM } from "./build";
import { SPOT, EV, glide } from "./story";
import { riverTex, brickM, plasterM, stoneM, slateM, ironM, CREAM, GOLD, wallX, gasLamp, clockTower, bargeGeo, room, chandelier, sackGeo, gothicGeo } from "./kit";
export { buildXsection, buildOffice, buildSewer, buildPump, buildCountry } from "./sets3";

const waterTex = (key: string, kind: string, _light?: string) => {
  const t = riverTex(kind === "clean" ? "clean" : "murk").clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping;
  const m = lam(key + "M", () => ({ map: t })); m.userData.inkId = 1200; return { m, t };
};
const plane = (w: number, h: number, tile: number) => { const g = new THREE.PlaneGeometry(w, h); const uv = g.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * w / tile, uv.getY(i) * h / tile); return g; };

// ---------------------------------------------------------------------------------------------------------------
// the cutaway: three houses cut open (bathroom above, parlour below), cast-iron soil pipes, a brick drain tunnel, the quay + outfall
// ---------------------------------------------------------------------------------------------------------------
/** the flow path of a toilet's waste: [x, y, z] points from the bowl to the pipe mouth */
export const cutPath = (i: number): [number, number, number][] => { const x = SPOT.CUT_X[i]; return [[x, 4.75, -2.2], [x, -1.4, -2.2], [15.6, -1.4, -2.2]]; };
export const buildCutaway = (): SetRig => {
  const b = new Batch(), rig: SetRig = { name: "cutaway", group: new THREE.Group() }; rig.group.name = "cutaway";
  const iron = ironM("#2f343c"), porcelain = glow("#f6f8ff", 0.92);
  const walls = ["#e0a040", "#e07a4a", "#d8a040"];
  SPOT.CUT_X.forEach((cx, i) => {
    const x0 = cx - 4.5, x1 = cx + 4.5;
    rb(b, texM("cutPaperU" + i, () => P.wallpaperHD("cu" + i, "#f8dc90", walls[i])), x0, x1, 4.4, 8.8, -3.2, -3.0, 0.01, 2);       // upper back wall
    rb(b, texM("cutPaperL" + i, () => P.wallpaperHD("cl" + i, walls[(i + 1) % 3], "#f0e0b0")), x0, x1, 0, 4.2, -3.2, -3.0, 0.01, 2); // lower back wall
    rb(b, woodM("#a8784a"), x0, x1, 4.2, 4.4, -3.2, 3.0, 0.03, 1.5);                                                               // the upper floor
    rb(b, woodM("#a8784a"), x0, x1, -0.12, 0.1, -3.2, 3.0, 0.03, 1.5);
    rb(b, brickM("#b4513a"), x0 - 0.2, x0 + 0.2, 0, 9.6, -3.2, 3.0, 0.03, 2);                                                       // party walls
    rb(b, brickM("#a8493a"), x0, x1, 8.8, 9.6, -3.4, 3.2, 0.05, 2);                                                                 // the roof slab
    for (const dx of [-2.2, 2.2]) rb(b, brickM("#8a3f2e"), cx + dx - 0.4, cx + dx + 0.4, 9.6, 12, -2.6, -1.8, 0.04, 2);
    rb(b, col("#3a3a42"), cx - 3.0, cx - 2.8, 9.6, 11.4, -2.4, -2.0, 0.02);
    // window + curtains (upper), window (lower)
    for (const [y0, y1] of [[5.9, 8.2], [1.7, 3.9]]) { b.add(new THREE.PlaneGeometry(1.5, y1 - y0), glow("#bfe0ff", 1.25), M4(cx - 2.3, (y0 + y1) / 2, -3.0)); rb(b, col(CREAM), cx - 3.1, cx - 1.5, y1, y1 + 0.12, -3.05, -2.95, 0.01); rb(b, col(CREAM), cx - 3.1, cx - 1.5, y0 - 0.1, y0, -3.1, -2.85, 0.01); }
    rb(b, col("#a32a34"), cx - 3.3, cx - 3.0, 5.7, 8.3, -3.0, -2.7, 0.04); rb(b, col("#a32a34"), cx - 1.6, cx - 1.3, 5.7, 8.3, -3.0, -2.7, 0.04);
    // the HERO toilet (scaled 1.7 about the back wall): white porcelain with cobalt bands, a high cistern, a brass pull chain + brass pipes
    const S = 1.7, O0 = cx + 0.4, TM = (x: number, y: number, z: number, sc = 1) => M4(O0 + x * S, 4.4 + y * S, -3.0 + z * S, 0, 0, 0, [S * sc, S * sc, S * sc]);
    const blue = col("#2a5cc0"), brass = shiny("#e0b040", 70);
    b.add(lathe("bowl", [[0.001, 0], [0.22, 0.0], [0.24, 0.12], [0.34, 0.34], [0.4, 0.5], [0.36, 0.5], [0.3, 0.36], [0.001, 0.2]], 18), porcelain, TM(0, 0, 1.0));
    b.add(cached("bowlBand", () => new THREE.TorusGeometry(0.325, 0.035, 6, 24).rotateX(Math.PI / 2)), blue, TM(0, 0.28, 1.0));
    b.add(cached("bowlBand2", () => new THREE.TorusGeometry(0.255, 0.03, 6, 24).rotateX(Math.PI / 2)), blue, TM(0, 0.12, 1.0));
    b.add(cached("seat", () => new THREE.TorusGeometry(0.36, 0.045, 6, 20).rotateX(Math.PI / 2)), woodM("#8a5a34"), TM(0, 0.53, 1.0));
    b.add(rbox(0.7, 0.55, 0.38, 0.07), porcelain, TM(0, 1.88, 0.19));                                                         // the high cistern
    b.add(rbox(0.74, 0.1, 0.4, 0.03), blue, TM(0, 1.62, 0.19)); b.add(rbox(0.74, 0.08, 0.4, 0.03), blue, TM(0, 2.12, 0.19));
    b.add(rod(V(O0, 4.4 + 1.6 * S, -3.0 + 0.2 * S), V(O0, 4.4 + 0.55 * S, -3.0 + 0.75 * S), 0.09, 0.09, 8), brass);          // flush pipe
    b.add(rod(V(O0 + 0.2 * S, 4.4 + 1.6 * S, -3.0 + 0.4 * S), V(O0 + 0.2 * S, 4.4 + 0.9 * S, -3.0 + 0.4 * S), 0.02, 0.02, 4), col("#8a8f98"));
    b.add(cached("chainH", () => new THREE.SphereGeometry(0.1, 8, 6)), brass, M4(O0 + 0.2 * S, 4.4 + 0.88 * S, -3.0 + 0.4 * S));
    // the soil pipe: brass, down the wall behind (z -2.2), collars
    b.add(rod(V(O0, 4.75, -2.2), V(O0, -1.4, -2.2), 0.26, 0.26, 10), brass);
    for (let k = 0; k < 6; k++) b.add(cached("collar", () => new THREE.CylinderGeometry(0.36, 0.36, 0.16, 10)), shiny("#b8862a", 60), M4(O0, 3.6 - k * 0.95, -2.2));
    b.add(cached("elbow", () => new THREE.SphereGeometry(0.36, 10, 8)), brass, M4(O0, -1.4, -2.2));
    // furnishing: a basin + tub upstairs, a sofa + clock + fireplace downstairs
    rb(b, porcelain, cx - 2.9, cx - 2.3, 4.4 + 0.65, 4.4 + 0.9, -3.0, -2.5, 0.08); b.add(rod(V(cx - 2.6, 4.4, -2.75), V(cx - 2.6, 5.05, -2.75), 0.08, 0.08, 6), porcelain);
    rb(b, col("#4a7ac0"), cx + 2.2, cx + 4.0, 0.1, 1.0, -2.6, -1.0, 0.18); rb(b, col("#c8a050"), cx + 2.4, cx + 3.8, 1.0, 1.3, -2.4, -1.2, 0.1);
    rb(b, col("#5a3a2a"), cx + 2.0, cx + 4.2, 1.3, 3.0, -3.0, -2.7, 0.03); rb(b, col("#1a1210"), cx + 2.4, cx + 3.8, 1.5, 2.7, -2.75, -2.69, 0.01); b.add(new THREE.PlaneGeometry(1.0, 0.9), glow("#ff9a3a", 1.6), M4(cx + 3.1, 1.9, -2.66));
  });
  // the soil, with a brick drain tunnel (y -2 .. -0.8) open to the lens
  const soil = texM("cutSoil", () => ctex("cutSoilT", 512, 512, (g, r) => {
    g.fillStyle = "#7a5a3a"; g.fillRect(0, 0, 512, 512);
    for (let k = 0; k < 6; k++) { g.fillStyle = ["#8a6a44", "#6a4a2c", "#9a7a50", "#74563a", "#a08458", "#665038"][k]; g.fillRect(0, k * 86, 512, 86); }
    for (let i = 0; i < 160; i++) { g.fillStyle = r() < 0.5 ? "rgba(40,24,12,0.5)" : "rgba(220,190,140,0.5)"; g.beginPath(); g.arc(r() * 512, r() * 512, 3 + r() * 9, 0, 7); g.fill(); }
  }));
  rb(b, soil, -15, 16, -0.8, 0.1, -3.2, 3.0, 0.04, 3); rb(b, soil, -15, 16, -6, -2.0, -3.2, 3.0, 0.04, 3);
  rb(b, brickM("#6a3a2a"), -15, 15, -2.0, -0.8, -3.4, -3.2, 0.02, 2);                                                               // the tunnel's back wall
  rb(b, brickM("#7a4332"), -15, 16, -2.0, -1.9, -3.2, 3.0, 0.02, 2); rb(b, brickM("#7a4332"), -15, 16, -0.9, -0.8, -3.2, 3.0, 0.02, 2);
  for (let x = -14; x < 15; x += 4) rb(b, brickM("#8a4a38"), x, x + 0.5, -2.0, -0.8, -3.2, 3.0, 0.03, 2);                           // arched ribs, open
  b.add(rod(V(-14.5, -1.4, -2.2), V(17.0, -1.4, -2.2), 0.46, 0.46, 12), iron);                                                       // the main drain pipe
  for (let x = -12; x < 16; x += 3.2) b.add(cached("dcollar", () => new THREE.CylinderGeometry(0.56, 0.56, 0.2, 12).rotateZ(Math.PI / 2)), shiny("#5a606c", 40), M4(x, -1.4, -2.2));
  b.add(cached("mouth", () => new THREE.CylinderGeometry(0.62, 0.62, 0.3, 14).rotateZ(Math.PI / 2)), shiny("#6a707c", 40), M4(17.0, -1.4, -2.2));
  b.add(rod(V(15.6, -0.9, -4.6), V(17.4, -0.9, -4.6), 0.34, 0.34, 12), shiny("#e0b040", 70)); b.add(cached("mouth2", () => new THREE.CylinderGeometry(0.46, 0.46, 0.26, 14).rotateZ(Math.PI / 2)), shiny("#b8862a", 60), M4(17.4, -0.9, -4.6));
  // the quay + the river
  rb(b, texM("quayStone", () => P.stoneHD()), 15.6, 16.6, -5, 0.9, -8, 6, 0.03, 3); rb(b, stoneM("#d8c8a0"), 15.4, 16.8, 0.9, 1.2, -8, 6, 0.03, 3);
  const wt = waterTex("cutWater", "murk"); const water = new THREE.Mesh(plane(300, 120, 12).rotateX(-Math.PI / 2).translate(166, -3.0, -10), wt.m); water.userData.inkId = 1200; rig.group.add(water);
  rb(b, soil, 16.6, 100, -8, -3.1, -8, 6, 0.0, 3);                                                                                // river bed (never seen, keeps the water edge)
  terrain(b, groundM("cutGround", () => P.cobbleHD()), -60, 15.4, 3, 40, 6, undefined, 8, 0.12);
  // the far bank: houses with chimneys, so the river has a skyline
  for (let k = 0; k < 18; k++) { const z = -62 + k * 6, h = 8 + (k * 5 % 4) * 1.6; rb(b, brickM(["#b4513a", "#c8884a", "#a8603e", "#d2a566"][k % 4]), 78, 90, -3.2, h, z, z + 5.4, 0.05, 3); b.add(plate([[-3, 0], [3, 0], [0, 1.8]], 5.4, 0.03).rotateY(0), slateM("#5a5c70"), M4(84, h, z + 2.7)); }
  b.build(rig.group, true);
  rig.tick = (t, _id) => { wt.t.offset.set(0.01 * t, 0.012 * t); void EV; };
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------
// the cauldron: the Thames as a soup pot on a hob, a ladle, miniature barges, a miniature Parliament
// ---------------------------------------------------------------------------------------------------------------
/** where mini barge i floats at frame f (x, y, z) and the ladle's tip */
export const potBarge = (i: number, f: number): [number, number, number] => { const POT = SPOT.POT, ph = f * 0.11, a = ph * (0.8 + 0.15 * i) + i * 2.1, r = 1.3 + 0.7 * i; return [POT[0] + Math.cos(a) * r, 3.6, POT[2] + Math.sin(a) * r]; };
export const buildCauldron = (): SetRig => {
  const b = new Batch(), rig: SetRig = { name: "cauldron", group: new THREE.Group() }; rig.group.name = "cauldron";
  const POT = SPOT.POT, R = 4.2;
  terrain(b, groundM("cauldGround", () => P.planksHD()), -60, 60, -60, 40, 6, undefined, 8, -0.2);
  rb(b, ironM("#2a2e34"), POT[0] - 7.5, POT[0] + 7.5, -0.4, 0.5, POT[2] - 7.5, POT[2] + 7.5, 0.2, 3);          // the hob
  for (let k = 0; k < 3; k++) b.add(cached("hobRing" + k, () => new THREE.TorusGeometry(2.6 + k * 1.2, 0.09, 6, 36).rotateX(Math.PI / 2)), ironM("#5a606c"), M4(POT[0], 0.52, POT[2]));
  for (const [dx, dz] of [[-1, 1], [1, 1], [0, -1.3]]) b.add(lathe("potLeg", [[0.2, 0], [0.5, 0.1], [0.4, 0.9], [0.28, 1.0], [0.001, 1.0]], 10), ironM("#2a2e34"), M4(POT[0] + dx * 2.6, 0.5, POT[2] + dz * 2.6));
  b.add(lathe("pot", [[3.0, 1.0], [R - 0.6, 1.3], [R + 0.4, 2.6], [R + 0.5, 4.3], [R + 0.2, 4.5], [R - 0.05, 4.4], [R - 0.0, 2.7], [R - 1.0, 1.4], [0.001, 1.3]], 36), ironM("#262a30"), M4(POT[0], 0, POT[2]));
  b.add(cached("potRim", () => new THREE.TorusGeometry(R + 0.3, 0.2, 8, 36).rotateX(Math.PI / 2)), ironM("#3c4048"), M4(POT[0], 4.5, POT[2]));
  for (const s of [-1, 1]) b.add(cached("potEar", () => new THREE.TorusGeometry(0.55, 0.12, 6, 14)), ironM("#3c4048"), M4(POT[0] + s * (R + 0.7), 3.8, POT[2], Math.PI / 2));
  // logs under the pot
  for (let k = 0; k < 6; k++) { const a = k * 1.05; b.add(rod(V(POT[0] + Math.cos(a) * 2.6, 0.6, POT[2] + Math.sin(a) * 2.6 + 1.2), V(POT[0] + Math.cos(a + 1.4) * 2.4, 0.7, POT[2] + Math.sin(a + 1.4) * 2.4 + 1.2), 0.22, 0.22, 7), woodM("#5a3a22")); }
  // miniature London on the hob behind the pot: the palace and the clock tower
  rb(b, stoneM("#dcb882"), POT[0] - 8, POT[0] - 0.5, 0.5, 2.3, POT[2] - 6.6, POT[2] - 5.4, 0.05, 2); b.add(plate([[-0.8, 0], [0.8, 0], [0, 0.8]], 7.5, 0.02).rotateY(Math.PI / 2), slateM("#4c607f"), M4(POT[0] - 4.25, 2.3, POT[2] - 6.0));
  clockTower(b, POT[0] + 1.6, POT[2] - 5.4, 0.5, 0.14);
  b.build(rig.group, true);
  const wt = waterTex("cauldSoup", "murk");
  const soupM = new THREE.MeshBasicMaterial({ map: wt.t, color: new THREE.Color(1.05, 1.1, 0.85) }); const soup = new THREE.Mesh(new THREE.CircleGeometry(R - 0.1, 40).rotateX(-Math.PI / 2), soupM); soup.position.set(POT[0], 3.55, POT[2]); soup.userData.inkId = 1201; soup.receiveShadow = false;
  const uv = soup.geometry.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 2.4, uv.getY(i) * 2.4);
  rig.group.add(soup);
  // little barges swirling in the soup
  const bar: THREE.Group[] = [];
  [["#c86a3a", 1.2], ["#d0a858", 3.6], ["#b8503a", 5.4]].forEach(([sail], i) => { const bb = new Batch(), g = new THREE.Group(); bargeGeo(bb, 13, i % 2 ? "#4a3a2c" : "#2f2824", sail as string, i !== 1); bb.build(g, true); g.scale.setScalar(0.19); rig.group.add(g); bar.push(g); });
  // the giant ladle: handle + bowl, stirring
  const lad = new THREE.Group(), lb = new Batch();
  lb.add(rod(V(0, 0, 0), V(0, 7.5, 0), 0.14, 0.12, 8), woodM("#8a5a34")); lb.add(cached("ladleBowl", () => new THREE.SphereGeometry(0.85, 16, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2).translate(0, 0.0, 0)), ironM("#5a606c"), M4(0, 0, 0));
  lb.build(lad, true); rig.group.add(lad);
  rig.tick = (t, _id) => {
    const f = Math.round(t * 30);
    wt.t.offset.set(0.02 * t, 0.015 * t);
    const w = 0.11, ph = f * w;
    bar.forEach((g, i) => { const a = ph * (0.8 + 0.15 * i) + i * 2.1, r = 1.3 + 0.7 * i; g.position.set(POT[0] + Math.cos(a) * r, 3.56 + 0.04 * Math.sin(t * 3 + i), POT[2] + Math.sin(a) * r); g.rotation.y = -a + Math.PI; g.rotation.z = 0.04 * Math.sin(t * 2.4 + i); });
    const la = ph * 1.1, lr = 1.8 * glide((f - 322) / 18);
    lad.position.set(POT[0] + Math.cos(la) * lr + 0.4, 3.35, POT[2] + Math.sin(la) * lr); lad.rotation.set(0.12 * Math.sin(la), 0, -0.22 + 0.1 * Math.cos(la));
  };
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------
// the cholera ward (and, outside the windows, a grey Victorian street)
// ---------------------------------------------------------------------------------------------------------------
export const buildWard = (): SetRig => {
  const b = new Batch(), sh = new Batch(), rig: SetRig = { name: "ward", group: new THREE.Group() }; rig.group.name = "ward";
  const X = 6, Z0 = -26, Z1 = 6, H = 7.5;
  const wall = texM("wardWall", () => P.plasterHD("#cfe3c4")), floor = texM("wardFloor", () => P.planksHD());
  sh.add(plane(2 * X, Z1 - Z0, 2).rotateX(-Math.PI / 2).translate(0, 0, (Z0 + Z1) / 2), floor);
  const fg = sh; void fg;
  // the floor uv: metres / 2
  const wins = [-3.5, -9.5, -15.5, -21.5];
  const holes = wins.map((z) => [z, 1.0, 1.3, 4.7] as [number, number, number, number]);
  wallX(b, wall, Z0, Z1, -X, 0, H, holes, 0.4, 1); wallX(b, wall, Z0, Z1, X, 0, H, holes, 0.4, -1);
  for (const s of [-1, 1]) for (const z of wins) {
    const x = s * (X - 0.02);
    b.add(new THREE.PlaneGeometry(2.0, 3.4), glow("#dfe8f0", 1.1), M4(s * (X + 0.1), 3.0, z, s < 0 ? Math.PI / 2 : -Math.PI / 2));
    rb(b, col(CREAM), x - (s > 0 ? 0.6 : 0), x + (s > 0 ? 0 : 0.6), 1.2, 1.35, z - 1.15, z + 1.15, 0.01); rb(b, col(CREAM), x - (s > 0 ? 0.4 : 0), x + (s > 0 ? 0 : 0.4), 4.7, 4.85, z - 1.15, z + 1.15, 0.01);
  }
  rb(b, col("#6aa088"), -X, -X + 0.1, 0, 1.3, Z0, Z1, 0.01); rb(b, col("#6aa088"), X - 0.1, X, 0, 1.3, Z0, Z1, 0.01);                       // mint wainscot
  rb(b, wall, -X, X, 0, H, Z0 - 0.4, Z0, 0.02, 2);
  rb(b, col("#6aa088"), -X, X, 0, 1.3, Z0, Z0 + 0.1, 0.01);
  b.add(new THREE.PlaneGeometry(2 * X, Z1 - Z0).rotateX(Math.PI / 2).translate(0, H, (Z0 + Z1) / 2), texM("wardCeil", () => P.plasterHD("#f2ead2")));
  for (let z = Z0 + 3; z < Z1; z += 4) rb(b, woodM("#6a4226"), -X, X, H - 0.4, H, z, z + 0.3, 0.03, 2);
  // the end window (z = -26)
  gothicGeo(1.6, 2.6); b.add(gothicGeo(1.6, 2.6), glow("#dfe8f0", 1.2), M4(0, 2.2, Z0 + 0.02));
  for (let k = 0; k < 4; k++) { const z = -4 - k * 6; chandelier(b, 0, H - 1.6, z, 0.55, 1.5); }
  // beds: head against the wall, iron frames, white linen, a blanket
  SPOT.WARD_BED_Z.forEach((z) => {
    for (const s of [-1, 1]) {
      const xw = s * (X - 0.3), xf = s * (X - 2.5);
      rb(b, col("#f6f4ee"), Math.min(xw, xf) - 0.0, Math.max(xw, xf), 0.5, 0.88, z - 0.48, z + 0.48, 0.1);                                     // mattress
      rb(b, col("#9cb8d8"), Math.min(s * (X - 1.3), xf), Math.max(s * (X - 1.3), xf), 0.86, 0.98, z - 0.5, z + 0.5, 0.08);                    // blanket
      rb(b, col("#fbfaf6"), s * (X - 0.9) - 0.4, s * (X - 0.9) + 0.4, 0.88, 1.08, z - 0.4, z + 0.4, 0.08);                                   // pillow
      for (const [x, h] of [[xw, 1.6], [xf, 1.1]] as [number, number][]) for (const dz of [-0.48, 0.48]) b.add(rod(V(x, 0, z + dz), V(x, h, z + dz), 0.04, 0.04, 6), col("#2a2f36"));
      b.add(rod(V(xw, 1.5, z - 0.48), V(xw, 1.5, z + 0.48), 0.035, 0.035, 6), col("#2a2f36")); b.add(rod(V(xf, 1.0, z - 0.48), V(xf, 1.0, z + 0.48), 0.035, 0.035, 6), col("#2a2f36"));
      rb(b, woodM("#7a5230"), s * (X - 0.4) - 0.25, s * (X - 0.4) + 0.25, 0, 0.55, z + 0.62, z + 1.0, 0.03);                                     // a bedside stool
    }
  });
  // the street outside the left windows: cobbles + a painted row of grey brick houses
  terrain(b, groundM("wardStreet", () => P.cobbleHD()), -45, -X - 0.3, Z0 - 20, Z1 + 20, 4, undefined, 8, -0.02);
  const street = new THREE.Mesh(new THREE.PlaneGeometry(70, 16), unlit("wardStreetBack", () => ctex("wardStreetT", 1024, 256, (g, r) => {
    const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "#b8c4d0"); gr.addColorStop(1, "#d8dce0"); g.fillStyle = gr; g.fillRect(0, 0, 1024, 256);
    for (let i = 0; i < 12; i++) { const x = i * 88, h = 120 + 60 * r(); g.fillStyle = ["#9a6a58", "#a8805a", "#8a6a5e", "#b08a66"][i % 4]; g.fillRect(x, 256 - h, 86, h); g.fillStyle = "#5a5a68"; g.beginPath(); g.moveTo(x - 4, 256 - h); g.lineTo(x + 43, 256 - h - 30); g.lineTo(x + 90, 256 - h); g.fill();
      for (let k = 0; k < 3; k++) for (let m = 0; m < 3; m++) { g.fillStyle = "#4a5a6a"; g.fillRect(x + 8 + k * 26, 256 - h + 16 + m * 32, 16, 22); } }
  }))); street.position.set(-22, 8, -4); street.rotation.y = Math.PI / 2; rig.group.add(street);
  b.build(rig.group, true);
  const shell = new THREE.Group(); sh.build(shell, false); rig.group.add(shell);
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------
// the treasury: a green-and-gold office, a big desk, sacks of money, the vault door, the map that unrolls
// ---------------------------------------------------------------------------------------------------------------
export const buildTreasury = (): SetRig => {
  const b = new Batch(), sh = new Batch(), rig: SetRig = { name: "treasury", group: new THREE.Group() }; rig.group.name = "treasury";
  const X = 8, Z0 = -14, Z1 = 6, H = 7.5;
  room(sh, -X, X, Z0, Z1, H, texM("tFloor", () => P.checkerHD("#f2ead8", "#3a3a46")), texM("tWall", () => P.wallpaperHD("tre", "#2e6a48", "#d8b050")), texM("tCeil", () => P.plasterHD("#efe3c6")));
  rb(b, woodM("#6a4228"), -X, X, 0, 1.2, Z0, Z0 + 0.12, 0.01, 2); for (const s of [-1, 1]) rb(b, woodM("#6a4228"), s * X - (s > 0 ? 0.12 : 0), s * X + (s > 0 ? 0 : 0.12), 0, 1.2, Z0, Z1, 0.01, 2);
  rb(b, col(GOLD), -X, X, 1.2, 1.32, Z0, Z0 + 0.15, 0.01); rb(b, col(CREAM), -X, X, H - 0.5, H, Z0, Z0 + 0.5, 0.02); for (const s of [-1, 1]) rb(b, col(CREAM), s * X - (s > 0 ? 0.5 : 0), s * X + (s > 0 ? 0 : 0.5), H - 0.5, H, Z0, Z1, 0.02);
  // the tall arched window at the back, a sunny sky; side shelves with ledgers
  gothicGeo(1.5, 3.0); b.add(gothicGeo(1.5, 3.0), glow("#bfe0ff", 1.5), M4(0, 1.8, Z0 + 0.06)); rb(b, col(CREAM), -1.7, -1.5, 1.8, 7.0, Z0 + 0.02, Z0 + 0.12, 0.01); rb(b, col(CREAM), 1.5, 1.7, 1.8, 7.0, Z0 + 0.02, Z0 + 0.12, 0.01);
  for (const s of [-1, 1]) for (let k = 0; k < 4; k++) { rb(b, woodM("#6a4228"), s * 6.2 - 1.3, s * 6.2 + 1.3, 1.4 + k * 1.2, 1.5 + k * 1.2, Z0 + 0.1, Z0 + 1.1, 0.02); for (let q = 0; q < 8; q++) rb(b, col(["#8a2a2e", "#2a4a8a", "#c8a050", "#4a7a4a"][(q + k) % 4]), s * 6.2 - 1.2 + q * 0.3, s * 6.2 - 0.95 + q * 0.3, 1.5 + k * 1.2, 2.2 + k * 1.2 - 0.1 * (q % 3), Z0 + 0.3, Z0 + 0.9, 0.02); }
  // the vault door on the right wall
  b.add(cached("vaultDoor", () => new THREE.CylinderGeometry(1.6, 1.6, 0.4, 28).rotateX(Math.PI / 2)), shiny("#6a707c", 80), M4(X - 0.3, 2.2, -8, Math.PI / 2));
  b.add(cached("vaultRing", () => new THREE.TorusGeometry(1.7, 0.22, 8, 28)), shiny("#4a4e58", 70), M4(X - 0.3, 2.2, -8, Math.PI / 2));
  for (let k = 0; k < 4; k++) b.add(rod(V(X - 0.62, 2.2 + Math.cos(k * 1.57) * 0.9, -8 + Math.sin(k * 1.57) * 0.9), V(X - 0.62, 2.2 - Math.cos(k * 1.57) * 0.9, -8 - Math.sin(k * 1.57) * 0.9), 0.07, 0.07, 6), shiny(GOLD, 80));
  b.add(cached("vaultHub", () => new THREE.SphereGeometry(0.28, 12, 8)), shiny(GOLD, 80), M4(X - 0.6, 2.2, -8));
  // the desk, a banker's lamp, sacks everywhere (pyramids on the floor)
  rb(b, shiny("#5a3320", 50), -3.2, 3.2, 0, 0.88, -5.3, -3.3, 0.04); rb(b, col("#2f6a4a"), -3.0, 3.0, 0.88, 0.92, -5.2, -3.4, 0.02);
  const sg = sackGeo(0.5), sm = lam("sackM", () => ({ color: "#d6b878" })), seal = glow("#ffd860", 1.4);
  const sacks: [number, number, number, number][] = [[-2.6, 0.92, -4.2, 1.0], [-1.8, 0.92, -4.6, 0.9], [2.4, 0.92, -4.2, 1.0], [1.6, 0.92, -4.7, 0.85], [3.5, 0, -2, 1.5], [4.7, 0, -2.6, 1.4], [4.1, 0, -3.5, 1.4], [4.1, 1.5, -2.8, 1.3], [-4.2, 0, -2.2, 1.5], [-5.3, 0, -3.0, 1.4], [-4.6, 0, -4.0, 1.5], [-4.7, 1.5, -3, 1.3], [6.0, 0, -5, 1.4], [-6.2, 0, -5.6, 1.3]];
  sacks.forEach(([x, y, z, s]) => { b.add(sg, sm, M4(x, y, z, x * 3, 0, 0, [s, s, s])); b.add(cached("sealD", () => new THREE.CircleGeometry(0.17, 12)), seal, M4(x, y + 0.45 * s, z + 0.42 * s, 0, 0, 0, [s, s, s])); });
  b.add(rod(V(-0.4, 0.92, -4.5), V(-0.4, 1.4, -4.5), 0.035, 0.035, 6), shiny(GOLD, 60)); b.add(cached("bankShade", () => new THREE.CylinderGeometry(0.16, 0.34, 0.26, 12)), col("#2f9a5a"), M4(-0.4, 1.5, -4.5)); b.add(cached("bankBulb", () => new THREE.SphereGeometry(0.1, 8, 6)), glow("#ffe9a0", 2), M4(-0.4, 1.38, -4.5));
  for (const z of [-9, -1]) chandelier(b, 0, H - 1.7, z, 0.9, 1.7);
  b.build(rig.group, true);
  const shell = new THREE.Group(); sh.build(shell, false); rig.group.add(shell);
  // the map of London: a roller at the top, the sheet unrolls downward; painted: Thames, streets, parks, no words
  const mapT = unlit("londonMap", () => ctex("londonMapT", 512, 640, (g, r) => {
    g.fillStyle = "#ead9a6"; g.fillRect(0, 0, 512, 640);
    g.fillStyle = "#9cc47a"; for (const [x, y, w, h] of [[60, 80, 90, 70], [330, 90, 110, 60], [90, 420, 100, 80], [360, 470, 90, 70]]) { g.beginPath(); g.ellipse(x + w / 2, y + h / 2, w / 2, h / 2, 0, 0, 7); g.fill(); }
    g.strokeStyle = "#8a6a44"; g.lineWidth = 3; for (let i = 0; i < 26; i++) { g.beginPath(); g.moveTo(r() * 512, r() * 640); g.lineTo(r() * 512, r() * 640); g.stroke(); }
    g.strokeStyle = "#b09060"; g.lineWidth = 2; for (let i = 0; i < 12; i++) { g.beginPath(); g.moveTo(0, 50 + i * 52); g.lineTo(512, 60 + i * 52 + (i % 3) * 8); g.stroke(); }
    g.strokeStyle = "#2f88d4"; g.lineWidth = 34; g.lineCap = "round"; g.beginPath(); g.moveTo(-10, 360); g.bezierCurveTo(120, 300, 160, 440, 260, 380); g.bezierCurveTo(360, 320, 360, 470, 520, 400); g.stroke();
    g.strokeStyle = "#8fc4f0"; g.lineWidth = 10; g.beginPath(); g.moveTo(-10, 360); g.bezierCurveTo(120, 300, 160, 440, 260, 380); g.bezierCurveTo(360, 320, 360, 470, 520, 400); g.stroke();
    g.strokeStyle = "#7a4a2a"; g.lineWidth = 14; g.strokeRect(10, 10, 492, 620);
    g.fillStyle = "#c8302a"; for (const [x, y] of [[250, 240], [180, 500], [400, 330]]) { g.beginPath(); g.arc(x, y, 12, 0, 7); g.fill(); }
  }), THREE.DoubleSide);
  const mg = new THREE.PlaneGeometry(3.6, 4.4).translate(0, -2.2, 0), map = new THREE.Mesh(mg, mapT); map.position.set(0, 5.2, -1.6);
  const rollTop = new THREE.Mesh(cached("mapRod", () => new THREE.CylinderGeometry(0.1, 0.1, 4.0, 10).rotateZ(Math.PI / 2)), shiny("#6a4a2a", 30)); rollTop.position.set(0, 5.25, -1.6);
  const rollBot = new THREE.Mesh(cached("mapRod", () => new THREE.CylinderGeometry(0.1, 0.1, 4.0, 10).rotateZ(Math.PI / 2)), shiny("#6a4a2a", 30));
  const rollKnob = new THREE.Mesh(cached("mapKnob", () => new THREE.SphereGeometry(0.16, 8, 6)), shiny(GOLD, 60));
  rig.group.add(map, rollTop, rollBot);
  rig.tick = (t, id) => {
    const f = Math.round(t * 30), u = id === 12 ? glide((f - EV.MAP9) / 18) : 0;
    map.visible = rollTop.visible = rollBot.visible = id === 12 && f >= EV.MAP9 - 4;
    map.scale.y = Math.max(0.02, u); rollBot.position.set(0, 5.2 - 4.4 * u, -1.55);
    void rollKnob;
  };
  return rig;
};
void uvFrom; void gasLamp; void plasterM; void plane; void sackGeo; void brickM;
