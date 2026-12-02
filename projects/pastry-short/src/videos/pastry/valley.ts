// The outdoor sets of "The War of the Bucket": the green valley (a flat muddy battlefield, mounds and bushes, trees, far hills, and the tents of the
// ending) with the two portable hill-top towns (Bologna: red brick, towers; Modena: cream stone, the cathedral bell tower, blue-green roofs), and the
// hill-top castle of shot 7. Towns are rebuilt-free: each valley segment places them via story.ts TOWNS, so every camera gets its own composition.
import * as THREE from "three";
import * as P from "./paint";
import { rng } from "./paint";
import { Batch, M4, rb, rbox, col, texM, cached, V, groundM, terrain, hillRing, sub, SetRig, vn2, addVeg, woodM, rod, shiny, uvFrom, ground } from "./build";
import { brickM, plasterM, stoneM, slateM, ironM } from "./kit";
import { roundTree } from "./flora";
import { house, wallRun, roundTower, brickTower, bellTower, tent, banner3D, MB, BOL_WALLS, BOL_ROOFS, MOD_WALLS, MOD_ROOFS } from "./bld";
import { SPOT, TOWNS } from "./story";

const sst = (a: number, b: number, x: number) => { const u = Math.max(0, Math.min(1, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
// ---------------------------------------------------------------- terrain
const BF = SPOT.BF;
const MOUNDS: [number, number, number, number][] = [[-22, -44, 12, 3.2], [20, -46, 12, 3.4], [-8, -64, 10, 2.6], [26, -8, 9, 2.2], [-27, -4, 10, 2.6], [2, -74, 14, 3]];
export const valleyY = (x: number, z: number) => {
  let h = 0;
  for (const [cx, cz, r, a] of MOUNDS) { const d = Math.hypot(x - cx, z - cz) / r; if (d < 1) h += a * (1 - d * d) ** 2; }
  const k = sst(20, 34, Math.hypot(x - BF[0], z - BF[2]));
  return h * k + 0.5 * (vn2(x / 10, z / 10, 3) - 0.5) * k;
};
/** the town hill: flat top radius Rf at height H, easing down to the ground at Ro */
export type TownKind = "bol" | "mod";
const HILL = { bol: { H: 8, Rf: 17, Ro: 34, Rw: 15.3 }, mod: { H: 7, Rf: 13, Ro: 28, Rw: 11.8 } };
export const hillY = (k: TownKind, r: number) => { const h = HILL[k]; return h.H * (1 - sst(h.Rf, h.Ro, r)); };
/** a point in a town's local frame -> world (town placed at (x, z), turned by yaw about y) */
export const townPt = (id: number, kind: TownKind, lx: number, ly: number, lz: number): [number, number, number] => {
  const t = TOWNS[id]?.[kind] ?? { x: 0, z: 0, yaw: 0 }, c = Math.cos(t.yaw), s = Math.sin(t.yaw), k = t.s ?? 1;
  return [t.x + (lx * c + lz * s) * k, ly * k, t.z + (-lx * s + lz * c) * k];
};

const moundGeo = (kind: TownKind) => {
  const { H, Rf, Ro } = HILL[kind];
  const prof: THREE.Vector2[] = [new THREE.Vector2(0, H)];
  for (let i = 0; i <= 18; i++) { const r = Rf + ((Ro - Rf) * i) / 18; prof.push(new THREE.Vector2(r, hillY(kind, r))); }
  prof.push(new THREE.Vector2(Ro + 1, -0.3));
  const g = new THREE.LatheGeometry(prof, 48);
  return uvFrom(g, (x, _y, z) => [x / 12, z / 12]);
};
const grassM = () => groundM("pastureV", () => P.pastureHD("pastureV", "#6fae48"));

const makeTown = (kind: TownKind): THREE.Group => {
  const g = new THREE.Group(), b = new Batch(), r = rng(kind === "bol" ? 11 : 23);
  const { H, Rf, Ro, Rw } = HILL[kind], bol = kind === "bol";
  const mound = new THREE.Mesh(moundGeo(kind), grassM()); mound.receiveShadow = true; mound.castShadow = true; g.add(mound);
  const base = M4(0, H, 0);
  const wallMat = bol ? brickM("#b8604a") : stoneM("#ecdcb4"), trim = stoneM(bol ? "#e8d8b8" : "#fff2d0");
  const roofCols = bol ? BOL_ROOFS : MOD_ROOFS, wallCols = bol ? BOL_WALLS : MOD_WALLS;
  // ---- ring wall with merlons + round towers, a gap at +z for the gate ----
  const N = bol ? 30 : 24, seg = (2 * Math.PI * Rw) / N;
  for (let i = 1; i < N; i++) {
    const a = (i / N) * Math.PI * 2;
    wallRun(b, MB(base, Math.sin(a) * Rw, 0, Math.cos(a) * Rw, a), seg * 1.02, 3.6, wallMat, 0.9);
    if (i % 5 === 0) roundTower(b, MB(base, Math.sin(a + Math.PI / N) * Rw, 0, Math.cos(a + Math.PI / N) * Rw), 1.5, 6.2, wallMat, slateM(roofCols[1]));
  }
  // ---- the gate: two square towers, a lintel, dark opening, banners ----
  for (const sx of [-1, 1]) brickTower(b, MB(base, sx * 3.0, 0, Rw), 2.5, 6.8, wallMat, slateM(roofCols[0]));
  rb(b, wallMat, -2.0, 2.0, 3.4, 5.6, Rw - 0.5, Rw + 0.5, 0.05, 2);
  b.add(new THREE.PlaneGeometry(3.0, 3.4), col("#1a1620"), MB(base, 0, 1.7, Rw + 0.52));
  for (const sx of [-1, 1]) banner3D(b, MB(base, sx * 3.0, 3.2, Rw + 1.31), bol ? "red" : "teal", 1.1, 2.3);
  // ---- towers ----
  if (bol) {
    brickTower(b, MB(base, -4.5, 0, -3), 3.4, 24, brickM("#b05a44"), slateM("#7a3224"));
    brickTower(b, MB(base, 3.5, 0, -6.5), 3.0, 16, brickM("#c0654a"), slateM("#7a3224"), 0.055);
    brickTower(b, MB(base, -9.5, 0, 3), 2.4, 9.5, brickM("#b8604a"), slateM("#8d3a28"));
    brickTower(b, MB(base, 8.5, 0, 3.5), 2.4, 10.5, brickM("#c0654a"), slateM("#8d3a28"));
    banner3D(b, MB(base, -4.5, 17.5, -3 + 1.8), "red", 1.5, 3.6); banner3D(b, MB(base, 3.5, 11.5, -6.5 + 1.6), "red", 1.3, 3.0);
  } else {
    // the cathedral: a long nave with a stone roof, an apse, a rose window; the bell tower beside it
    const nave = M4(1.5, 0, -3);
    b.add(rbox(6.5, 7.5, 13, 0.1, 2), stoneM("#f2e6c4"), MB(base, 1.5, 3.75, -3));
    b.add(rbox(7.2, 0.3, 13.7, 0.05), stoneM("#d8c496"), MB(base, 1.5, 7.55, -3));
    for (const sd of [-1, 1]) b.add(rbox(3.9, 0.22, 14, 0.04), slateM("#3a8f86"), MB(base, 1.5 + sd * 1.7, 9.0, -3, 0, -sd * 0.62));
    b.add(rbox(6.4, 0.3, 0.3, 0.04), stoneM("#d8c496"), MB(base, 1.5, 10.1, -3));
    b.add(cached("apse", () => new THREE.CylinderGeometry(3.2, 3.2, 6.4, 12, 1, false)), stoneM("#f2e6c4"), MB(nave.clone().premultiply(base), 0, 3.2, -9.6));
    b.add(new THREE.CircleGeometry(1.5, 16), col("#2a6f9a"), MB(base, 1.5, 5.6, 3.55));
    b.add(new THREE.RingGeometry(1.5, 1.85, 16), stoneM("#fff2d0"), MB(base, 1.5, 5.6, 3.56));
    b.add(rbox(1.8, 2.8, 0.12, 0.03), col("#5a3a22"), MB(base, 1.5, 1.4, 3.56));
    bellTower(b, MB(base, -4.5, 0, 2.5), 4.0, 22, false);
    banner3D(b, MB(base, 1.5 + 1.6, 3.6, 3.62), "teal", 1.0, 2.4); banner3D(b, MB(base, 1.5 - 1.6, 3.6, 3.62), "teal", 1.0, 2.4);
  }
  // ---- houses inside the wall ----
  const placed: [number, number, number][] = bol ? [[-4.5, -3, 4.2], [3.5, -6.5, 4], [-9.5, 3, 3.4], [8.5, 3.5, 3.4]] : [[-4.5, 2.5, 4.2], [1.5, -3, 8]];
  let tries = 0;
  const lim = Rw - 3.2;
  while (placed.length < (bol ? 34 : 18) && tries++ < 600) {
    const a = r() * 6.283, d = Math.sqrt(r()) * lim, x = Math.sin(a) * d, z = Math.cos(a) * d, rr0 = 2.6 + r() * 0.7;
    if (placed.some(([px, pz, pr]) => Math.hypot(px - x, pz - z) < pr + rr0)) continue;
    if (Math.abs(x) < 3 && z > Rw - 6) continue;
    placed.push([x, z, rr0]);
    const w = 3.2 + r() * 1.6, dd = 3.4 + r() * 1.4, h = 3.6 + r() * 3.4 * (bol ? 1 : 0.8), ci = Math.floor(r() * 99);
    const wc = wallCols[ci % wallCols.length], rc = roofCols[ci % roofCols.length];
    const yaw = Math.round(Math.atan2(x, z) / (Math.PI / 2)) * (Math.PI / 2) + (r() - 0.5) * 0.25;
    house(b, MB(base, x, 0, z, yaw), w, dd, h, bol && ci % 3 !== 0 ? brickM(wc) : plasterM(wc), slateM(rc), trim, ci, false);
  }
  b.build(g, true);
  // ---- the ramp from the gate down the hill (dirt road, same curve as the mound) ----
  const ramp = new Batch();
  const pts: number[] = [], idx: number[] = [], uvs: number[] = [];
  const NS = 22, w2 = 3.1;
  for (let i = 0; i <= NS; i++) {
    const rr1 = Rw + 0.6 + ((Ro + 6 - Rw - 0.6) * i) / NS, y = Math.max(0.05, hillY(kind, rr1)) + 0.07;
    pts.push(-w2, y, rr1, w2, y, rr1); uvs.push(0, rr1 / 5, 1, rr1 / 5);
    if (i < NS) idx.push(i * 2, i * 2 + 2, i * 2 + 1, i * 2 + 1, i * 2 + 2, i * 2 + 3);
  }
  const rg = new THREE.BufferGeometry();
  rg.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3)); rg.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2)); rg.setIndex(idx); rg.computeVertexNormals();
  const dm = texM("dirtRampV", () => P.dirtRoadHD(), { color: new THREE.Color("#d9c5a6") }); dm.userData.inkId = 1102;
  ramp.add(rg, dm);
  ramp.build(g, false);
  // ---- trees on the slope ----
  const tb = new Batch();
  for (let i = 0; i < (bol ? 22 : 14); i++) {
    const a = r() * 6.283, d = Rf + 2 + r() * (Ro - Rf - 6), x = Math.sin(a) * d, z = Math.cos(a) * d;
    if (Math.abs(x) < 4.5 && z > 0) continue;
    if (r() < 0.4) addVeg(tb, "bush", x, hillY(kind, d), z, 1.6 + r(), i * 3 + 1, 1); else roundTree(tb, x, hillY(kind, d), z, 3.2 + r() * 2.2, i * 5 + 2, 1);
  }
  tb.build(g, true);
  g.name = "town_" + kind;
  return g;
};

// ---------------------------------------------------------------- the valley
/** the camp of the ending: tents flanking the muddy field (Bologna's red ones on the left, Modena's blue-green ones on the right) */
export const TENTS: { x: number; z: number; r: number; red: boolean }[] = (() => {
  const r = rng(61), out: { x: number; z: number; r: number; red: boolean }[] = [];
  for (let k = 0; k < 14; k++) for (const sd of [-1, 1]) {
    const z = 0 - k * 7.2 + (r() - 0.5) * 3, x = sd * (16 + 9 * r() + (k % 3) * 4.5);
    if (sd > 0 && k < 2 && false) continue;
    out.push({ x, z, r: 2.4 + 1.6 * r(), red: sd < 0 || (k % 5 === 4) });
  }
  out.push({ x: -7.5, z: -9, r: 3.4, red: true }, { x: 8.5, z: -12, r: 3.2, red: false }, { x: -10, z: -24, r: 3.0, red: true });
  return out;
})();
export const buildValley = (): SetRig => {
  const group = new THREE.Group(); group.name = "valley";
  const b = new Batch(), r = rng(5);
  terrain(b, grassM(), -240, 240, -320, 140, 12, valleyY, 6);
  // the muddy battlefield (an irregular patch around BF)
  const mudM = groundM("mudV", () => P.mudHD("mudV", "#7a5a38", 0.0)); mudM.userData.inkId = 1101;
  {
    const pos: number[] = [], uv: number[] = [], idx: number[] = [], K = 36;
    pos.push(BF[0], 0.04, BF[2]); uv.push(BF[0] / 7, BF[2] / 7);
    for (let i = 0; i < K; i++) { const a = (i / K) * 6.283, rr1 = 15 + 3.2 * Math.sin(a * 3 + 1) + 2 * Math.sin(a * 5 + 2), x = BF[0] + Math.cos(a) * rr1 * 1.15, z = BF[2] + Math.sin(a) * rr1; pos.push(x, 0.04, z); uv.push(x / 7, z / 7); }
    for (let i = 0; i < K; i++) idx.push(0, 1 + ((i + 1) % K), 1 + i);
    const mg = new THREE.BufferGeometry();
    mg.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); mg.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); mg.setIndex(idx); mg.computeVertexNormals();
    b.add(mg, mudM);
  }
  // far ground and rolling far hills, pre-mixed toward the haze
  b.add(new THREE.PlaneGeometry(4000, 4000).rotateX(-Math.PI / 2), (() => { const m = col("#76ab5c"); m.userData.inkId = 1100; return m; })(), M4(0, -0.08, -300));
  hillRing(b, 0, -80, 420, 18, 50, 3, "#7fae8a"); hillRing(b, 0, -80, 520, 30, 70, 8, "#a3c6bc");
  // crop fields (colour patches) in the middle distance
  const fm = [col("#d9bb58"), col("#9bc25a"), col("#c98a4a"), col("#7fb050")];
  for (let i = 0; i < 16; i++) { const x = -150 + r() * 300, z = -230 - 0 + r() * 170 - 60; if (Math.abs(x) < 50 && z > -100) continue; b.add(ground(x, x + 22 + r() * 26, z, z + 18 + r() * 22, 0.05, 6), fm[i % 4]); }
  // trees around the field and bushes on the mounds (pop-up cover for the little army)
  for (let i = 0; i < 80; i++) {
    const x = -140 + r() * 280, z = -200 + r() * 290;
    if (Math.hypot(x - BF[0], z - BF[2]) < 34) continue;
    const y = valleyY(x, z);
    if (r() < 0.2) addVeg(b, "cone", x, y, z, 7 + r() * 3, i + 4, 1); else roundTree(b, x, y, z, 5 + r() * 4.5, i, Math.hypot(x, z) > 80 ? 2 : 1);
  }
  for (const [cx, cz, rad, a] of MOUNDS) for (let k = 0; k < 4; k++) { const an = r() * 6.28, d = rad * 0.5 * Math.sqrt(r()); addVeg(b, "bush", cx + Math.cos(an) * d, valleyY(cx + Math.cos(an) * d, cz + Math.sin(an) * d) - 0.05, cz + Math.sin(an) * d, 1.8 + r() * a * 0.3, k * 7 + cz, 0); }
  b.build(group, true);
  // ---- the towns (positions per segment, set in tick) ----
  const bol = makeTown("bol"), mod = makeTown("mod"); group.add(bol, mod);
  // ---- the tents of the ending (shot 10): a camp on each side of the field, red-and-white (Bologna, left) and blue-green-and-gold (Modena, right) ----
  const tb = new Batch();
  for (const t of TENTS) tent(tb, M4(t.x, valleyY(t.x, t.z), t.z, t.x * 3), t.r, t.red ? "#d4322e" : "#1f9a8c", t.red ? "#fff3e0" : "#f2c44a");
  const tents = sub(group, tb, true);
  // cover bushes for the little army's ambush (segment 8): the soldiers pop up from behind them
  const cb = new Batch();
  for (const [x, z, h] of [[-9, -37.6, 2.4], [-6, -37.2, 2.0], [-3, -38, 2.2], [5.5, -37.4, 2.3], [8.5, -37.8, 2.1], [11.5, -37.0, 2.5], [2, -38.6, 2.0]] as number[][]) addVeg(cb, "bush", x, 0, z, h, x * 7 + z, 0);
  const cover = sub(group, cb, true);
  return {
    name: "valley", group, tick: (_t: number, id: number) => {
      const T = TOWNS[id];
      bol.visible = !!T?.bol; mod.visible = !!T?.mod;
      if (T?.bol) { bol.position.set(T.bol.x, 0, T.bol.z); bol.rotation.y = T.bol.yaw; bol.scale.setScalar(T.bol.s ?? 1); }
      if (T?.mod) { mod.position.set(T.mod.x, 0, T.mod.z); mod.rotation.y = T.mod.yaw; mod.scale.setScalar(T.mod.s ?? 1); }
      tents.visible = id >= 19; cover.visible = id === 8;
    },
  };
};

// ---------------------------------------------------------------- the castle on its hill (shot 7)
export const CASTLE = { H: 12, Rf: 16, Ro: 58, wallH: 6.2, R: 11.5 };
export const castleY = (r: number) => CASTLE.H * (1 - sst(CASTLE.Rf, CASTLE.Ro, r));
export const buildCastle = (): SetRig => {
  const group = new THREE.Group(); group.name = "castle";
  const b = new Batch(), r = rng(71), C = SPOT.CASTLE, { H, Rf, Ro, wallH, R } = CASTLE;
  b.add(new THREE.PlaneGeometry(2400, 2400).rotateX(-Math.PI / 2), (() => { const m = col("#76ab5c"); m.userData.inkId = 1100; return m; })(), M4(0, -0.06, C[2]));
  const prof: THREE.Vector2[] = [new THREE.Vector2(0, H)];
  for (let i = 0; i <= 22; i++) { const rr = Rf + ((Ro - Rf) * i) / 22; prof.push(new THREE.Vector2(rr, castleY(rr))); }
  prof.push(new THREE.Vector2(Ro + 1, -0.3));
  const mg = uvFrom(new THREE.LatheGeometry(prof, 56), (x, _y, z) => [x / 12, z / 12]);
  const hill = new THREE.Mesh(mg, grassM()); hill.position.set(C[0], 0, C[2]); hill.castShadow = true; hill.receiveShadow = true; group.add(hill);
  const base = M4(C[0], H, C[2]);
  const wall = stoneM("#d8cdb6"), wall2 = stoneM("#e6dcc6"), roofM = slateM("#b4532f");
  // curtain walls (square plan, side 2R), corner round towers, the gatehouse at +z, the keep inside
  for (let k = 0; k < 4; k++) {
    const a = (k * Math.PI) / 2, cx = Math.sin(a) * R, cz = Math.cos(a) * R;
    wallRun(b, MB(base, cx, 0, cz, a), 2 * R, wallH, wall, 1.1);
    const ca = a + Math.PI / 4, ccx = Math.sin(ca) * R * 1.414, ccz = Math.cos(ca) * R * 1.414;
    roundTower(b, MB(base, ccx, 0, ccz), 2.6, wallH + 3.2, wall2, roofM);
  }
  b.add(rbox(7, 1.5, 1.4, 0.05), wall, MB(base, 0, wallH + 1.0, R)); // gatehouse block
  for (const sx of [-1, 1]) brickTower(b, MB(base, sx * 3.6, 0, R + 0.2), 2.6, wallH + 2.5, wall2, roofM);
  b.add(new THREE.PlaneGeometry(2.8, 3.6), col("#1a1620"), MB(base, 0, 1.8, R + 0.64));
  b.add(rbox(3.2, 0.5, 1.0, 0.04), woodM("#5a3a22"), MB(base, 0, 3.8, R + 0.5));
  brickTower(b, MB(base, 0, 0, -1.5), 7.5, 14.5, wall2, roofM);
  for (const sx of [-1, 1]) banner3D(b, MB(base, sx * 2.4, 6, -1.5 + 3.82), "teal", 1.3, 3.0);
  // road up the hill
  const pts: number[] = [], idx: number[] = [], uvs: number[] = [], NS = 26;
  for (let i = 0; i <= NS; i++) { const rr1 = R + 1.2 + ((Ro + 8 - R - 1.2) * i) / NS, y = Math.max(0.04, castleY(rr1)) + 0.07, sw = Math.sin(i * 0.5) * 2.6 * Math.min(1, i / 6); pts.push(C[0] - 3 + sw, y, C[2] + rr1, C[0] + 3 + sw, y, C[2] + rr1); uvs.push(0, rr1 / 5, 1, rr1 / 5); if (i < NS) idx.push(i * 2, i * 2 + 2, i * 2 + 1, i * 2 + 1, i * 2 + 2, i * 2 + 3); }
  const rg = new THREE.BufferGeometry(); rg.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3)); rg.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2)); rg.setIndex(idx); rg.computeVertexNormals();
  const dm = texM("dirtRampV", () => P.dirtRoadHD(), { color: new THREE.Color("#d9c5a6") }); dm.userData.inkId = 1102;
  const rb2 = new Batch(); rb2.add(rg, dm); rb2.build(hill.parent!, false); void rb2;
  for (let i = 0; i < 60; i++) { const a = r() * 6.283, d = Rf + 4 + r() * (Ro - Rf + 20), x = C[0] + Math.sin(a) * d, z = C[2] + Math.cos(a) * d; if (Math.abs(Math.sin(a)) < 0.12 && Math.cos(a) > 0) continue; const y = castleY(d); if (r() < 0.25) addVeg(b, "cone", x, y, z, 7 + r() * 3, i + 4, 1); else roundTree(b, x, y, z, 4.5 + r() * 4, i, 1); }
  hillRing(b, C[0], C[2], 360, 16, 46, 5, "#86b08a"); hillRing(b, C[0], C[2], 470, 28, 66, 9, "#a8c8be");
  b.build(group, true);
  return { name: "castle", group, tick: () => undefined };
};
void rod; void shiny; void ironM; void rb;
