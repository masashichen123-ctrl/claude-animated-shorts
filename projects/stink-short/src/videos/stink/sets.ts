// The sets of "The Great Stink" (owner: sets): the Thames with the palace + clock tower + terrace + barges, the debating chamber, the
// cutaway terrace of houses, the cauldron, the ward, the treasury, the city cross-section, the drawing office, the sewer, the
// pumping station, the green edge of London (sets2.ts). buildSets() assembles them; SET_META is read by world.ts.
// CONTRACTS: buildSets(), SET_META, fgUpdate(), CLOCK (read by world.ts).
import * as THREE from "three";
import * as P from "./paint";
import { rng, ctex } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, lam, rod, cached, lathe, V, groundM, terrain, woodM, FAR, shiny, addVeg, SetRig, mats, plate } from "./build";
import { SPOT, SetName, FOREGROUND, smooth, glide, EV } from "./story";
import { riverTex, brickM, plasterM, stoneM, slateM, ironM, CREAM, GOLD, GLASS, gothicGeo, gwin, wallZ, wallX, benchBlock, gasLamp, clockTower, bargeGeo, drapeGeo, skyWin } from "./kit";
import { buildChamber } from "./chamber";
import { buildCutaway, buildCauldron, buildWard, buildTreasury, buildXsection, buildOffice, buildSewer, buildPump, buildCountry } from "./sets2";

export { CLOCK } from "./build";
export const SET_META: Record<SetName, { hazeK: number; indoor?: boolean; ceil?: number }> = {
  river: { hazeK: 1.0 }, chamber: { hazeK: 1, indoor: true, ceil: 11 }, cutaway: { hazeK: 2.0 }, cauldron: { hazeK: 1.6 }, ward: { hazeK: 1, indoor: true, ceil: 7 },
  treasury: { hazeK: 1, indoor: true, ceil: 7.5 }, xsection: { hazeK: 2.0 }, office: { hazeK: 1, indoor: true, ceil: 4.6 }, sewer: { hazeK: 1, indoor: true, ceil: 8 },
  pump: { hazeK: 1, indoor: true, ceil: 14 }, country: { hazeK: 1.5 },
};

// ---------------------------------------------------------------------------------------------------------------
// the Thames, the palace of Westminster (our own cartoon palace) and its terrace
// ---------------------------------------------------------------------------------------------------------------
const TY = SPOT.TERRACE_Y, FZ = SPOT.FACADE_Z;
const palaceBays = (): number[] => { const a: number[] = []; for (let i = 0; i < 12; i++) a.push(5.2 + 5.5 * i); for (let j = 0; j < 3; j++) a.push(-9.5 - 5.5 * j); return a; };
export const BAYS = palaceBays();
const palace = (b: Batch) => {
  const st = stoneM("#d6c09a"), st2 = stoneM("#c2a272"), sl = slateM("#4c607f"), r = rng(4);
  const X0 = -26, X1 = 72, DZ = 18;
  rb(b, st, X0, X1, TY, 15.4, FZ - DZ, FZ, 0.1, 3);                               // the body
  rb(b, st2, X0 - 0.3, X1 + 0.3, TY, TY + 0.9, FZ - DZ, FZ + 0.4, 0.05, 3);       // plinth
  rb(b, st2, X0 - 0.2, X1 + 0.2, 6.2, 6.5, FZ - DZ, FZ + 0.35, 0.04); rb(b, st2, X0 - 0.2, X1 + 0.2, 11.6, 11.9, FZ - DZ, FZ + 0.35, 0.04); // string courses
  rb(b, st2, X0 - 0.3, X1 + 0.3, 15.2, 15.9, FZ - DZ, FZ + 0.6, 0.06);            // cornice
  for (let k = 0; k < 120; k++) { const x = X0 + 0.4 + k * 0.82; rb(b, st, x, x + 0.5, 15.9, 16.7, FZ + 0.1, FZ + 0.5, 0.04); } // battlements
  // roof along the whole length: prism, slate
  const len = X1 - X0;
  b.add(plate([[-9, 0], [9, 0], [0, 3.6]], len, 0.05).rotateY(Math.PI / 2), sl, M4((X0 + X1) / 2, 15.4, FZ - DZ / 2));
  for (const x of [X0 + 8, 10, 28, 46, 62]) b.add(cached("flèche", () => new THREE.ConeGeometry(0.9, 6, 6)), sl, M4(x, 19 + 2.6, FZ - 9, 0, 0, 0, [1, 1, 1]));
  // bays: pilasters + windows on three floors; the piano nobile has balconies
  BAYS.forEach((x, i) => {
    const warm = i % 3 === 1;
    gwin(b, x, 3.4, FZ, 0.85, 1.5, 0, warm ? glow("#e9b765", 0.9) : col(GLASS), st2, 0.16);
    gwin(b, x, 12.4, FZ, 0.7, 0.9, 0, warm ? glow("#e9b765", 0.9) : col(GLASS), st2, 0.14);
    // the tall window (people stand in it): glass + ring + balcony
    gwin(b, x, 7.0, FZ, 1.15, 2.6, 0, col(GLASS), st2, 0.26);
    for (const s of [-1, 1]) rb(b, col("#a32a34"), x + s * 1.5 - 0.22, x + s * 1.5 + 0.22, 6.8, 11.0, FZ + 0.12, FZ + 0.5, 0.06);     // velvet drapes
    rb(b, st2, x - 1.5, x + 1.5, 6.55, 6.95, FZ, FZ + 0.9, 0.04);                                                                   // balcony slab
    rb(b, st, x - 1.5, x + 1.5, 7.75, 7.95, FZ + 0.75, FZ + 0.9, 0.03);                                                           // rail
    for (let q = -3; q <= 3; q++) b.add(cached("balu", () => new THREE.CylinderGeometry(0.07, 0.09, 0.8, 7)), st, M4(x + q * 0.4, 7.35, FZ + 0.82));
    // pilaster + pinnacle between bays
    const px = x + 2.75;
    rb(b, st2, px - 0.28, px + 0.28, TY, 15.4, FZ, FZ + 0.5, 0.04);
    b.add(cached("pinn", () => new THREE.ConeGeometry(0.42, 2.4, 6)), st2, M4(px, 17.2, FZ + 0.25));
    if (i % 4 === 0) b.add(cached("pinnL", () => new THREE.ConeGeometry(0.55, 3.4, 6)), st2, M4(px, 17.7, FZ + 0.25));
  });
  // a shallow central porch + the Victoria tower far right
  rb(b, st, 70, 82, TY, 29, FZ - 11, FZ + 0.6, 0.1, 3);
  for (const x of [71, 76, 81]) gwin(b, x, 12 + (x % 3), FZ + 0.6, 0.6, 1.1, 0, col(GLASS), st2, 0.12);
  b.add(cached("vcone", () => new THREE.ConeGeometry(1, 1, 4).rotateY(Math.PI / 4)), sl, M4(76, 29 + 2.3, FZ - 5.2, 0, 0, 0, [7.6, 4.6, 7.6]));
  void r;
};
/** rows of Victorian houses (brick / ochre) with chimneys: the warm city beside and behind the palace */
const cityRows = (b: Batch) => {
  const r = rng(9), cols = ["#b4513a", "#c8884a", "#a8603e", "#d2a566", "#b8654a"];
  for (const [x0, x1, z] of [[-190, -32, -26], [88, 260, -26], [-180, 250, -70]] as [number, number, number][]) {
    let x = x0;
    while (x < x1) {
      const w = 7 + 5 * r(), h = 11 + 8 * r(), c = cols[Math.floor(r() * cols.length)];
      rb(b, brickM(c), x, x + w - 0.4, TY, h, z - 9, z, 0.05, 3);
      b.add(plate([[-4.8, 0], [4.8, 0], [0, 2.4]], w - 0.6, 0.03).rotateY(Math.PI / 2), slateM("#5a5c70"), M4(x + w / 2 - 0.2, h, z - 4.5));
      for (const cx of [x + 1.4, x + w - 2]) rb(b, brickM("#8a3f2e"), cx, cx + 0.8, h, h + 2.6, z - 5, z - 4.2, 0.04);
      for (let k = 0; k < 3; k++) for (let f = 0; f < 3; f++) rb(b, col("#2f4156"), x + 0.9 + k * (w - 2) / 3, x + 0.9 + k * (w - 2) / 3 + 1.0, TY + 1.4 + f * 3.4, TY + 3.0 + f * 3.4, z, z + 0.05, 0.01);
      x += w;
    }
  }
  // far factory chimneys
  for (const x of [-120, -60, 130, 190]) rb(b, brickM("#9a4a36"), x, x + 3.2, TY, 38, -78, -74.8, 0.1, 3);
};
/** the five Thames barges: [x0, z, speed sign, length, sail] (the tick moves them; stage.ts puts the captains on them) */
export const BARGES: [number, number, number, number, string][] = [[-14, 14, 0.9, 15, "#d09a58"], [22, 18, -0.5, 13, "#d0a858"], [-40, 24, 0.7, 14, "#c88a50"], [44, 17, -0.8, 12, "#d09a58"], [-8, 42, 0.5, 14, "#d0a858"]];
/** segment start frame + the barges' x at that frame, per segment that shows the open river */
export const BP: Record<number, [number, number[]]> = {
  1: [0, [-12, 14, -40, 44, 0]], 3: [131, [-6, 12, -30, 40, 0]], 5: [280, [2, 20, -24, 36, 0]], 18: [1530, [16, 40, -40, 60, 0]], 19: [1593, [16, 40, -40, 60, 0]],
};
export const bargeX = (i: number, f: number, id: number) => { const [f0, xs] = BP[id] ?? BP[3]; return xs[i] + BARGES[i][2] * ((f - f0) / 30) * 1.4; };
const waterMat = (key: string, kind: "murk" | "clean") => {
  const t = riverTex(kind).clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping;
  const m = lam(key + "M", () => ({ map: t })); m.userData.inkId = 1200; return { m, t };
};
const buildRiver = (): SetRig => {
  const b = new Batch(), r = rng(3);
  const murk = waterMat("thamesMurk", "murk"), clean = waterMat("thamesClean", "clean");
  const rig: SetRig = { name: "river", group: new THREE.Group() }; rig.group.name = "river";
  // water (two materials swapped by the tick) over a huge plane
  const wg = new THREE.PlaneGeometry(1400, 800, 1, 1).rotateX(-Math.PI / 2).translate(0, 0, -9 + 400);
  const uv = wg.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 1400 / 14, uv.getY(i) * 800 / 14);
  const water = new THREE.Mesh(wg, murk.m); water.receiveShadow = true; water.userData.inkId = 1200; rig.group.add(water);
  // the quay wall, the terrace, the ground behind
  rb(b, texM("quayStone", () => P.stoneHD()), -300, 300, -2.0, TY, -9.8, -9.0, 0.03, 3);
  b.add(P_ground(-300, 300, FZ - 1, -9.8, TY, 4, "terraceStone"), texM("terraceStone", () => P.cobbleHD()));
  terrain(b, groundM("cityGround", () => P.cobbleHD()), -400, 400, -400, FZ - 17.5, 6, undefined, 8, TY - 0.05);
  // balustrade along the quay edge
  for (let x = -60; x < 100; x += 2.6) { rb(b, stoneM("#e0c896"), x, x + 0.5, TY, TY + 1.3, -10.3, -9.8, 0.05); }
  rb(b, stoneM("#e0c896"), -60, 100, TY + 1.0, TY + 1.25, -10.4, -9.7, 0.04);
  for (let x = -60; x < 100; x += 0.55) b.add(cached("bal2", () => new THREE.CylinderGeometry(0.07, 0.09, 0.9, 6)), stoneM("#e0c896"), M4(x + 0.28, TY + 0.55, -10.05));
  // the landing steps
  for (let k = 0; k < 6; k++) rb(b, stoneM("#c9bda4"), 16, 22, TY - 0.4 * (k + 1), TY - 0.4 * k, -9.0 + k * 0.7, -9.0 + k * 0.7 + 0.7 + 3, 0.03);
  for (const x of [15.6, 22.4]) rb(b, stoneM("#e0c896"), x - 0.25, x + 0.25, TY - 2.4, TY + 1.4, -9.8, -5, 0.05);
  // the wooden tea-terrace deck + tables, lamps
  rb(b, woodM("#b88a58"), -2, 40, TY, TY + 0.14, -15.3, -10.8, 0.02, 2);
  for (let k = 0; k < 5; k++) {
    const x = 2 + k * 6;
    b.add(lathe("tpole", [[0.04, 0], [0.05, 0.75], [0.5, 0.78], [0.5, 0.84], [0, 0.84]], 16), woodM("#d8c8a0"), M4(x, TY + 0.14, -11.6));
    b.add(rod(V(x, TY + 0.14, -11.6), V(x, TY + 0.8, -11.6), 0.06, 0.06, 6), ironM("#222"));
    for (const [dx, dz] of [[-0.9, 0], [0.9, 0], [0, 0.9]]) { rb(b, woodM("#8a5a34"), x + dx - 0.25, x + dx + 0.25, TY + 0.14, TY + 0.56, -11.6 + dz - 0.25, -11.6 + dz + 0.25, 0.03); }
    b.add(cached("tcup", () => new THREE.CylinderGeometry(0.1, 0.07, 0.1, 10)), col("#f8f4ea"), M4(x - 0.22, TY + 0.9, -13 + 0.1));
    b.add(cached("tpot", () => new THREE.SphereGeometry(0.17, 10, 8)), col("#f8f4ea"), M4(x + 0.22, TY + 0.98, -13 - 0.1));
    if (k % 2 === 0) { b.add(cached("parasolC", () => new THREE.ConeGeometry(2.0, 0.7, 12)), col(["#e8e0c8", "#a32a34"][k % 4 / 2]), M4(x, TY + 3.2, -11.6)); b.add(rod(V(x, TY + 0.14, -12.0), V(x, TY + 3.2, -12.0), 0.05, 0.05, 6), woodM("#7a5a3a")); }
  }
  for (const x of [-30, -6, 12, 30, 50]) gasLamp(b, x, -10.8, 4.2, 1.4);
  palace(b);
  clockTower(b, 0, -15, TY);
  cityRows(b);
  { const fr = rng(41); let x = -260; while (x < 300) { const w = 9 + 6 * fr(), h = 9 + 9 * fr(); rb(b, brickM(["#b4513a", "#c8884a", "#a8603e", "#d2a566"][Math.floor(fr() * 4)]), x, x + w - 0.5, 0, h, 170, 182, 0.05, 3); b.add(plate([[-6, 0], [6, 0], [0, 2.6]], w - 0.6, 0.03).rotateY(Math.PI / 2), slateM("#5a5c70"), M4(x + w / 2 - 0.25, h, 176)); if (fr() < 0.5) rb(b, brickM("#8a3f2e"), x + 1.2, x + 2.0, h, h + 2.6, 174, 175, 0.04); x += w; } for (let i = 0; i < 30; i++) addVeg(b, "round", -250 + 520 * fr(), 0, 160 + 8 * fr(), 8 + 4 * fr(), 1200 + i, 1); }
  for (let i = 0; i < 24; i++) { const x = -150 + 330 * r(); if (x > -30 && x < 90) continue; addVeg(b, "round", x, TY, -45 - 30 * r(), 8 + 3 * r(), 700 + i, 1); }
  b.build(rig.group, true);
  // the barges
  const bargeGroups: { g: THREE.Group; x0: number; z: number; v: number; ph: number }[] = [];
  BARGES.forEach(([x0, z, v, L, sail], i) => {
    const bb = new Batch(), g = new THREE.Group(); bargeGeo(bb, L, i % 2 ? "#2e5a8a" : "#7a3a2a", sail, i !== 1); bb.build(g, true);
    g.scale.setScalar(0.8); g.position.set(x0, 0, z); g.rotation.y = v < 0 ? Math.PI : 0; rig.group.add(g); bargeGroups.push({ g, x0, z, v, ph: i * 1.7 });
  });
  // the giant thermometer (shot 5)
  const th = new THREE.Group(), tb = new Batch(), TH = 15;
  tb.add(cached("thTube", () => new THREE.CapsuleGeometry(0.75, TH, 6, 14).translate(0, TH / 2 + 1.7, 0)), lam("thGlass", () => ({ color: "#f2f6fa" })), M4(0, 0, 0, 0, 0, 0, [1, 1, 0.4]));
  tb.add(cached("thBulbG", () => new THREE.SphereGeometry(1.55, 20, 14)), lam("thGlass", () => ({ color: "#f2f6fa" })), M4(0, 1.6, 0, 0, 0, 0, [1, 1, 0.55]));
  rb(tb, stoneM("#b7a98e"), -2.0, 2.0, 0, 0.6, -2.0, 2.0, 0.08);
  for (let k = 0; k <= 12; k++) rb(tb, col("#2a2430"), 0.8, k % 3 === 0 ? 1.7 : 1.35, 3.2 + k * 1.05, 3.28 + k * 1.05, 0.2, 0.5, 0.01);
  tb.build(th, true);
  const merc = new THREE.Mesh(cached("thMerc", () => new THREE.CylinderGeometry(0.36, 0.36, 1, 12).translate(0, 0.5, 0)), glow("#ff3a2a", 1.5)); merc.position.set(0, 1.7, 0.42);
  const bulb = new THREE.Mesh(cached("thBulbR", () => new THREE.SphereGeometry(1.15, 18, 12)), glow("#ff3a2a", 1.5)); bulb.position.set(0, 1.6, 0.55);
  const topcap = new THREE.Mesh(cached("thCap", () => new THREE.SphereGeometry(0.75, 14, 10).scale(1, 1, 0.4)), lam("thGlass", () => ({ color: "#f2f6fa" }))); topcap.position.set(0, TH + 1.7 + 0.75, 0);
  th.add(merc, bulb, topcap); th.position.set(...SPOT.THERMO); rig.group.add(th);
  rig.tick = (t, id) => {
    const f = Math.round(t * 30);
    water.material = id >= 18 ? clean.m : murk.m;
    murk.t.offset.set(0.012 * t, 0.006 * t); clean.t.offset.set(-0.01 * t, 0.012 * t);
    bargeGroups.forEach((bg, i) => { bg.g.position.x = bargeX(i, f, id); bg.g.position.y = 0.04 * Math.sin(t * 1.6 + bg.ph); bg.g.rotation.z = 0.012 * Math.sin(t * 1.3 + bg.ph); bg.g.rotation.x = 0.008 * Math.sin(t * 1.1 + bg.ph); });
    th.visible = id === 5;
    const u = glide((f - 276) / (EV.THERMO - 276));
    merc.scale.y = 4.0 + (TH - 2.4) * u; topcap.visible = f < EV.THERMO;
    bargeGroups.forEach((bg, i) => { bg.g.visible = id >= 18 ? i === 0 : bg.z <= ({ 1: 30, 3: 26, 5: 19 } as Record<number, number>)[id]; });
  };
  return rig;
};
const P_ground = (x0: number, x1: number, z0: number, z1: number, y: number, tile: number, _k: string) => {
  const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0).rotateX(-Math.PI / 2).translate((x0 + x1) / 2, y, (z0 + z1) / 2);
  const uv = g.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (x1 - x0) / tile, uv.getY(i) * (z1 - z0) / tile);
  return g;
};

export const buildSets = (): Record<SetName, SetRig> => ({
  river: buildRiver(), chamber: buildChamber(), cutaway: buildCutaway(), cauldron: buildCauldron(), ward: buildWard(), treasury: buildTreasury(),
  xsection: buildXsection(), office: buildOffice(), sewer: buildSewer(), pump: buildPump(), country: buildCountry(),
});

// =================================================================================================================
// FOREGROUND framing props (story.ts FOREGROUND): built once into `group` (cached by kit name) and placed in camera space
// ("cam") or world space. Kit front = local +z (faces the lens). The shot's DOF blurs them.
// =================================================================================================================
const fgKit = (kit: string): THREE.Group => {
  const g = new THREE.Group(), b = new Batch();
  switch (kit) {
    case "post": { b.add(rod(V(0, 0, 0), V(0, 2.4, 0), 0.16, 0.13, 8), woodM("#4a3626")); b.add(cached("postCap", () => new THREE.SphereGeometry(0.2, 10, 8)), ironM("#2a2f36"), M4(0, 2.45, 0)); b.add(cached("ring", () => new THREE.TorusGeometry(0.2, 0.04, 6, 14)), ironM("#2a2f36"), M4(0, 1.7, 0.16)); break; }
    default: break;
  }
  b.build(g, false);
  g.name = "fg_" + kit;
  return g;
};
const _fv = new THREE.Vector3(), _fr = new THREE.Vector3(), _fu = new THREE.Vector3();
/** pose the FOREGROUND prop(s) of frame f (entries are matched by frame range; several may share a kit) */
export const fgUpdate = (group: THREE.Group, id: number, f: number, cam: THREE.PerspectiveCamera) => {
  void id;
  const live = new Set<string>(), count = new Map<string, number>();
  for (const e of FOREGROUND) {
    if (f < e.a || f >= e.b) continue;
    const n = count.get(e.kit) ?? 0; count.set(e.kit, n + 1);
    const name = "fg_" + e.kit + "_" + n;
    let o = group.getObjectByName(name) as THREE.Group | undefined;
    if (!o) { o = fgKit(e.kit); o.name = name; group.add(o); }
    live.add(name);
    o.visible = true;
    o.scale.setScalar(e.s ?? 1);
    if (e.space === "cam") {
      cam.updateMatrixWorld();
      cam.getWorldDirection(_fv);
      _fr.setFromMatrixColumn(cam.matrixWorld, 0); _fu.setFromMatrixColumn(cam.matrixWorld, 1);
      o.position.copy(cam.position).addScaledVector(_fr, e.pos[0]).addScaledVector(_fu, e.pos[1]).addScaledVector(_fv, e.pos[2]);
      o.rotation.set(e.tilt ?? 0, Math.atan2(-_fv.x, -_fv.z) + (e.yaw ?? 0), 0, "YXZ");
    } else {
      o.position.set(...e.pos);
      o.rotation.set(e.tilt ?? 0, e.yaw ?? 0, 0, "YXZ");
    }
    o.updateMatrixWorld(true);
  }
  for (const c of group.children) if (c.name.startsWith("fg_") && !live.has(c.name)) c.visible = false;
};
void ctex; void smooth; void mats; void FAR; void shiny; void gothicGeo; void wallZ; void wallX; void benchBlock; void drapeGeo; void skyWin; void CREAM; void GOLD; void glow; void rbox;
