// Sets 3 of "The Great Stink" (owner: sets): the city cross-section, Bazalgette's drawing office, the brick-cathedral sewer, the
// beam-engine pumping station, the green edge of London.
import * as THREE from "three";
import * as P from "./paint";
import { ctex, rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, lam, rod, cached, lathe, V, woodM, shiny, SetRig, unlit, uvFrom, plate, terrain, groundM, addVeg, vn2 } from "./build";
import { SPOT, EV, glide } from "./story";
import { NOINK } from "./ink";
import { riverTex, brickM, plasterM, stoneM, slateM, ironM, CREAM, GOLD, wallX, gasLamp, clockTower, room, chandelier, gothicGeo, gwin } from "./kit";

const plane = (w: number, h: number, tile: number) => { const g = new THREE.PlaneGeometry(w, h); const uv = g.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * w / tile, uv.getY(i) * h / tile); return g; };
const waterTex = (key: string, kind: string, _light?: string) => {
  const t = riverTex(kind === "clean" ? "clean" : "murk").clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping;
  const m = lam(key + "M", () => ({ map: t })); m.userData.inkId = 1200; return { m, t };
};

// ---------------------------------------------------------------------------------------------------------------
// the city cross-section: a slab with a busy street and houses on top, strata below, a huge dark void
// ---------------------------------------------------------------------------------------------------------------
export const buildXsection = (): SetRig => {
  const b = new Batch(), rig: SetRig = { name: "xsection", group: new THREE.Group() }; rig.group.name = "xsection";
  const W = 17, D = 7, B = -15;
  const strata = texM("xsStrata", () => ctex("xsStrataT", 1024, 1024, (g, r) => {
    const cols = ["#8a8a92", "#7a5a3a", "#9a7a4a", "#6a4a30", "#b09660", "#7a6a60", "#5a5260", "#46404e"], ys = [0, 40, 130, 280, 420, 560, 740, 900, 1024];
    for (let k = 0; k < 8; k++) { g.fillStyle = cols[k]; g.beginPath(); g.moveTo(0, ys[k]); for (let x = 0; x <= 1024; x += 64) g.lineTo(x, ys[k] + 10 * Math.sin(x * 0.01 + k * 2) + 4 * r()); g.lineTo(1024, ys[k + 1]); g.lineTo(0, ys[k + 1]); g.fill(); }
    for (let i = 0; i < 520; i++) { g.fillStyle = r() < 0.5 ? "rgba(30,20,12,0.5)" : "rgba(230,205,160,0.45)"; g.beginPath(); g.arc(r() * 1024, 50 + r() * 970, 3 + r() * 11, 0, 7); g.fill(); }
    for (let i = 0; i < 16; i++) { let x = 40 + r() * 940, y = 20; g.strokeStyle = "#4a3020"; g.lineWidth = 5 + 4 * r(); g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 9; k++) { x += (r() - 0.5) * 60; y += 40 + r() * 40; g.lineTo(x, y); } g.stroke(); }
    for (let i = 0; i < 12; i++) { const x = r() * 900, y = 60 + r() * 600; g.fillStyle = "#c9b890"; g.beginPath(); g.ellipse(x, y, 30, 12, 0.4, 0, 7); g.ellipse(x + 40, y + 8, 14, 7, 0, 0, 7); g.fill(); }
  }));
  rb(b, strata, -W, W, B, 0, -D, 0, 0.03, [34, 15]);
  // the street surface: cobbles, kerbs
  b.add(plane(2 * W, D - 0.2, 4).rotateX(-Math.PI / 2).translate(0, 0.02, -D / 2), texM("xsCobble", () => P.cobbleHD()));
  rb(b, stoneM("#b7a98e"), -W, W, -0.05, 0.28, -0.4, 0.0, 0.03, 3);
  // a dark brick tunnel mouth at the bottom (warm lantern light falls in), a ledge on its left for the worker, cellars + roots + stones above
  const holeShape = new THREE.Shape(); holeShape.moveTo(-2.5, -13.6); holeShape.lineTo(-2.5, -9.4); holeShape.absellipse(3.5, -9.4, 6.0, 2.8, Math.PI, 0, true); holeShape.lineTo(9.5, -13.6); holeShape.lineTo(-2.5, -13.6);
  const hg = new THREE.ShapeGeometry(holeShape, 16);
  const voidM = new THREE.MeshBasicMaterial({ map: ctex("xsVoid2", 256, 256, (g) => { const gr = g.createRadialGradient(20, 120, 6, 130, 150, 190); gr.addColorStop(0, "#9a6a40"); gr.addColorStop(0.3, "#4a3040"); gr.addColorStop(1, "#150f1c"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); }) });
  uvFrom(hg, (x, y) => [(x + 2.5) / 12, (y + 13.6) / 7]);
  b.add(hg, voidM, M4(0, 0, 0.03));
  b.add(cached("xsArch", () => new THREE.TorusGeometry(1, 0.1, 6, 40, Math.PI).scale(6.3, 2.95, 1)), brickM("#8a4a38"), M4(3.5, -9.4, 0.1));
  rb(b, brickM("#8a4a38"), -2.9, -2.1, -13.8, -9.4, -0.1, 0.16, 0.02, 2); rb(b, brickM("#8a4a38"), 9.1, 9.9, -13.8, -9.4, -0.1, 0.16, 0.02, 2); rb(b, brickM("#8a4a38"), -2.9, 9.9, -14.2, -13.6, -0.1, 0.16, 0.02, 2);
  rb(b, stoneM("#8a8a92"), -8.4, -2.4, -7.9, -7.4, -0.1, 1.8, 0.04, 2);                                                       // the ledge the worker stands on
  rb(b, stoneM("#8a8a92"), -8.2, -7.8, -9.2, -7.9, -0.1, 0.5, 0.04, 2);
  rb(b, brickM("#7a4332"), -14.5, -9.5, -6.2, -3.4, -0.1, 0.12, 0.02, 2); b.add(new THREE.PlaneGeometry(2.6, 2.2), col("#1c1420"), M4(-12, -4.9, 0.14));   // an old cellar
  rb(b, brickM("#7a4332"), 11.5, 16.5, -7.2, -4.2, -0.1, 0.12, 0.02, 2); b.add(new THREE.PlaneGeometry(2.6, 2.2), col("#1c1420"), M4(14, -5.8, 0.14));
  b.add(new THREE.PlaneGeometry(8, 8), new THREE.MeshBasicMaterial({ map: ctex("xsLantGlow", 128, 128, (g) => { const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, "rgba(255,210,120,0.8)"); gr.addColorStop(1, "rgba(255,170,60,0)"); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); }), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }), M4(-3.6, -6.2, 0.5));
  // an iron gas main and a water main with collars across the strata
  b.add(rod(V(-W, -2.6, 0.05), V(W, -2.6, 0.05), 0.28, 0.28, 10), ironM("#2f343c")); for (let x = -15; x < W; x += 4) b.add(cached("xcol", () => new THREE.CylinderGeometry(0.36, 0.36, 0.2, 10).rotateZ(Math.PI / 2)), shiny("#5a606c", 40), M4(x, -2.6, 0.05));
  b.add(rod(V(-W, -4.0, 0.05), V(W, -4.0, 0.05), 0.18, 0.18, 10), col("#5a8a9a"));
  // houses on the slab: a Victorian row seen from the front, set back at z = -5.4, plus a gas lamp
  const r = rng(12); let x = -W + 0.5;
  while (x < W - 5) {
    const w = 5 + 1.5 * r(), h = 8 + 3 * r(), c = ["#b4513a", "#c8884a", "#a8603e", "#d2a566"][Math.floor(r() * 4)];
    rb(b, brickM(c), x, x + w - 0.3, 0, h, -D + 0.3, -D + 3.4, 0.05, 3);
    b.add(plate([[-3.2, 0], [3.2, 0], [0, 2.2]], w - 0.5, 0.03).rotateY(Math.PI / 2), slateM("#5a5c70"), M4(x + w / 2 - 0.15, h, -D + 1.9));
    rb(b, brickM("#8a3f2e"), x + 0.8, x + 1.6, h, h + 2.4, -D + 2.4, -D + 3.0, 0.04);
    for (let k = 0; k < 2; k++) for (let f = 0; f < 3; f++) { b.add(new THREE.PlaneGeometry(0.95, 1.5), glow(f === 0 && k === 0 ? "#ffd890" : "#8cb4d8", 1.1), M4(x + 1.2 + k * 2.2, 3.2 + f * 2.6, -D + 3.42)); }
    rb(b, col("#2a3a4a"), x + w / 2 - 0.5, x + w / 2 + 0.5, 0, 2.2, -D + 3.38, -D + 3.46, 0.02);
    x += w;
  }
  gasLamp(b, 4.2, -1.0, 3.6, 1.5); gasLamp(b, -9.5, -1.0, 3.6, 1.5);
  b.build(rig.group, true);
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------
// the drawing office
// ---------------------------------------------------------------------------------------------------------------
export const buildOffice = (): SetRig => {
  const b = new Batch(), sh = new Batch(), rig: SetRig = { name: "office", group: new THREE.Group() }; rig.group.name = "office";
  const X = 5.2, Z0 = -8, Z1 = 4, H = 4.8;
  room(sh, -X, X, Z0, Z1, H, texM("offFloor", () => P.planksHD()), texM("offWall", () => P.wallpaperHD("off", "#8a2e34", "#c8a050")), texM("offCeil", () => P.plasterHD("#efe3c6")));
  rb(b, texM("offPanel", () => P.panelHD("#6a4228")), -X, X, 0, 1.4, Z0, Z0 + 0.1, 0.01, 2); for (const s of [-1, 1]) rb(b, texM("offPanel", () => P.panelHD("#6a4228")), s * X - (s > 0 ? 0.1 : 0), s * X + (s > 0 ? 0 : 0.1), 0, 1.4, Z0, Z1, 0.01, 2);
  rb(b, col(CREAM), -X, X, H - 0.4, H, Z0, Z0 + 0.4, 0.02);
  // the big window behind the desk: bright blue sky; curtains
  b.add(gothicGeo(1.3, 1.9), glow("#a8d4ff", 1.6), M4(0, 1.2, Z0 + 0.05)); rb(b, col(CREAM), -1.55, -1.45, 1.2, 4.6, Z0 + 0.02, Z0 + 0.1, 0.01); rb(b, col(CREAM), 1.45, 1.55, 1.2, 4.6, Z0 + 0.02, Z0 + 0.1, 0.01); rb(b, col(CREAM), -1.5, 1.5, 2.9, 3.0, Z0 + 0.02, Z0 + 0.1, 0.01);
  for (const s of [-1, 1]) rb(b, col("#2f6a4a"), s * 1.9 - 0.35, s * 1.9 + 0.35, 0.2, 4.6, Z0 + 0.05, Z0 + 0.4, 0.06);
  // shelves of rolled plans, the drafting desk with a lamp, the hat stand
  for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { rb(b, woodM("#6a4228"), s * 4.3 - 0.8, s * 4.3 + 0.8, 1.6 + k * 0.9, 1.68 + k * 0.9, Z0 + 0.1, Z0 + 0.8, 0.02); for (let q = 0; q < 6; q++) b.add(cached("roll", () => new THREE.CylinderGeometry(0.1, 0.1, 0.6, 8).rotateX(Math.PI / 2)), col(["#efe4c8", "#cfe0ee", "#e8d8b0"][q % 3]), M4(s * 4.3 - 0.65 + q * 0.26, 1.78 + k * 0.9, Z0 + 0.45)); }
  const D = SPOT.DRAW;
  rb(b, shiny("#4a2e1a", 40), -2.6, 2.6, 0, 0.9, -3.4, -0.6, 0.04); rb(b, col("#3a2a1c"), -2.5, 2.5, 0.9, 0.95, -3.3, -0.7, 0.02);
  b.add(rod(V(-2.2, 0.95, -3.0), V(-2.2, 1.6, -3.0), 0.03, 0.03, 6), shiny(GOLD, 60)); b.add(cached("offShade", () => new THREE.CylinderGeometry(0.18, 0.36, 0.28, 12)), col("#2f9a5a"), M4(-2.2, 1.72, -3.0)); b.add(cached("offBulb", () => new THREE.SphereGeometry(0.1, 8, 6)), glow("#ffe9a0", 2.2), M4(-2.2, 1.58, -3.0));
  rb(b, texM("offRug", () => P.carpetHD("#8a2a2e", "#e0b050")), -3.6, 3.6, 0, 0.03, -6, 3, 0.005, 2);
  rb(b, woodM("#4a2e1a"), 3.4, 3.6, 0, 1.9, -7.4, -7.2, 0.02); b.add(cached("hatKnob", () => new THREE.SphereGeometry(0.1, 8, 6)), shiny(GOLD, 60), M4(3.5, 1.95, -7.3));
  chandelier(b, 0, H - 1.0, -2, 0.6, 1.6);
  // the sewer plan: a painted sheet on the desk, unrolls along x from the left roller
  const plan = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 2.1).rotateX(-Math.PI / 2).translate(2.1, 0, 0), unlit("sewerPlan", () => ctex("sewerPlanT", 512, 256, (g) => {
    g.fillStyle = "#cfe0f0"; g.fillRect(0, 0, 512, 256); g.strokeStyle = "#2f5aa8"; g.lineWidth = 3;
    for (let i = 0; i < 9; i++) { g.beginPath(); g.moveTo(10, 30 + i * 24); g.lineTo(500, 30 + i * 24); g.stroke(); }
    g.strokeStyle = "#2f88d4"; g.lineWidth = 22; g.lineCap = "round"; g.beginPath(); g.moveTo(10, 190); g.bezierCurveTo(140, 90, 200, 240, 330, 150); g.bezierCurveTo(400, 100, 440, 130, 500, 90); g.stroke();
    g.strokeStyle = "#a8302a"; g.lineWidth = 7; g.beginPath(); g.moveTo(10, 120); g.bezierCurveTo(140, 70, 220, 190, 330, 100); g.bezierCurveTo(400, 56, 450, 80, 500, 40); g.stroke();
    g.strokeStyle = "#a8302a"; g.lineWidth = 5; for (let i = 0; i < 7; i++) { g.beginPath(); g.moveTo(60 + i * 62, 220); g.lineTo(60 + i * 62 + 20, 120 - (i % 3) * 20); g.stroke(); }
    g.strokeStyle = "#2a2a40"; g.lineWidth = 6; g.strokeRect(6, 6, 500, 244);
  }), THREE.DoubleSide));
  plan.position.set(-2.1, 0.97, -2.0);
  const rollerL = new THREE.Mesh(cached("planRod", () => new THREE.CylinderGeometry(0.09, 0.09, 2.3, 10).rotateX(Math.PI / 2)), shiny("#6a4a2a", 30)); rollerL.position.set(-2.1, 0.99, -2.0);
  const rollerR = new THREE.Mesh(cached("planRod", () => new THREE.CylinderGeometry(0.09, 0.09, 2.3, 10).rotateX(Math.PI / 2)), shiny("#6a4a2a", 30));
  b.build(rig.group, true); const shell = new THREE.Group(); sh.build(shell, false); rig.group.add(shell); rig.group.add(plan, rollerL, rollerR);
  void D;
  rig.tick = (t, id) => {
    const f = Math.round(t * 30), u = id === 14 ? glide((f - EV.UNROLL10) / (EV.DRAW10 - EV.UNROLL10)) : 0;
    plan.visible = rollerL.visible = rollerR.visible = id === 14 && f >= EV.UNROLL10 - 4;
    plan.scale.x = Math.max(0.02, u); rollerR.position.set(-2.1 + 4.2 * u, 0.99, -2.0);
  };
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------
// the sewer: a vaulted brick nave, an iron-railed walkway each side, a brown stream in a neat channel
// ---------------------------------------------------------------------------------------------------------------
export const buildSewer = (): SetRig => {
  const b = new Batch(), rig: SetRig = { name: "sewer", group: new THREE.Group() }; rig.group.name = "sewer";
  const L = 120, Z1 = 14, R = 4.6, SP = 3.2;
  const brick = brickM("#a8503a"), brickD = brickM("#8a4030"), rib = stoneM("#cdb68a");
  // the barrel vault (inside faces), uv in metres
  const arc: number[] = [], idx: number[] = [], uvs: number[] = [];
  const N = 28;
  for (let i = 0; i <= N; i++) { const a = (i / N) * Math.PI; for (const z of [Z1, Z1 - L]) { arc.push(Math.cos(a) * R, SP + Math.sin(a) * R, z); uvs.push((i / N) * Math.PI * R / 1.2, z / 1.2); } }
  for (let i = 0; i < N; i++) { const a = i * 2, b2 = a + 1, c = a + 2, d = a + 3; idx.push(a, c, b2, b2, c, d); }
  const vgeo = new THREE.BufferGeometry(); vgeo.setAttribute("position", new THREE.Float32BufferAttribute(arc, 3)); vgeo.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2)); vgeo.setIndex(idx); vgeo.computeVertexNormals();
  b.add(vgeo, lam("sewerVaultM", () => ({ map: P.brickHD("#a8503a"), side: THREE.DoubleSide })));
  for (const s of [-1, 1]) {                                                                                         // the side walls up to the springing
    const g = new THREE.PlaneGeometry(L, SP); uvFrom(g, (x, y) => [x / 1.2, y / 1.2]); g.rotateY(s < 0 ? Math.PI / 2 : -Math.PI / 2);
    b.add(g, lam("sewerVaultM", () => ({ map: P.brickHD("#a8503a"), side: THREE.DoubleSide })), M4(s * R, SP / 2, Z1 - L / 2));
  }
  // arch ribs + piers every 6 m, dark side arcades between them
  for (let z = Z1 - 2; z > Z1 - L; z -= 6) {
    b.add(cached("sRib", () => new THREE.TorusGeometry(R - 0.12, 0.3, 6, 28, Math.PI)), rib, M4(0, SP, z));
    for (const s of [-1, 1]) {
      rb(b, rib, s * R - 0.62 - 0.0 + (s < 0 ? 0.62 : 0), s * R + (s < 0 ? 0.62 : 0), 0, SP, z - 0.4, z + 0.4, 0.04, 1.2);
      b.add(new THREE.PlaneGeometry(2.6, 2.2), col("#120e14"), M4(s * (R - 0.04), 1.5, z - 3, s < 0 ? Math.PI / 2 : -Math.PI / 2));
    }
  }
  // the channel: brick walls, walkways at y = 1.1, rails
  rb(b, brickD, -2.6, 2.6, -0.5, 0.0, Z1 - L, Z1, 0.02, 1.2);
  for (const s of [-1, 1]) {
    rb(b, brickD, s * 2.2 - 0.25, s * 2.2 + 0.25, -0.5, 1.1, Z1 - L, Z1, 0.03, 1.2);
    rb(b, stoneM("#b8a888"), Math.min(s * 2.45, s * R), Math.max(s * 2.45, s * R), 0, 1.1, Z1 - L, Z1, 0.03, 1.4);
    for (let z = Z1 - 1; z > Z1 - L; z -= 2) b.add(rod(V(s * 2.5, 1.1, z), V(s * 2.5, 2.15, z), 0.05, 0.05, 6), ironM("#2a2f36"));
    b.add(rod(V(s * 2.5, 2.1, Z1), V(s * 2.5, 2.1, Z1 - L), 0.045, 0.045, 6), ironM("#3a3f48")); b.add(rod(V(s * 2.5, 1.6, Z1), V(s * 2.5, 1.6, Z1 - L), 0.03, 0.03, 6), ironM("#3a3f48"));
  }
  // gas lamps on the piers (warm glow) and bright daylight at the far end
  for (let z = Z1 - 5; z > Z1 - L; z -= 6) for (const s of [-1, 1]) { b.add(cached("sLampG", () => new THREE.SphereGeometry(0.2, 10, 8)), glow("#ffd890", 2.0), M4(s * (R - 0.7), 3.6, z)); b.add(rod(V(s * R, 3.5, z), V(s * (R - 0.7), 3.6, z), 0.03, 0.03, 5), ironM("#2a2f36")); }
  b.add(new THREE.CircleGeometry(4.2, 24), glow("#fff6d0", 2.4), M4(0, SP, Z1 - L + 0.1));
  b.build(rig.group, true);
  // the stream
  const wt = waterTex("sewerFlow", "murk");
  const flow = new THREE.Mesh(plane(4.0, L, 3).rotateX(-Math.PI / 2), wt.m); flow.position.set(0, 0.18, Z1 - L / 2); flow.userData.inkId = 1200; rig.group.add(flow);
  // light shafts through the grates: additive pale quads on the no-ink layer
  const shaftM = new THREE.MeshBasicMaterial({ map: ctex("shaftT", 64, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "rgba(255,244,200,0.55)"); gr.addColorStop(1, "rgba(255,244,200,0)"); g.fillStyle = gr; g.fillRect(0, 0, 64, 256); const gx = g.createLinearGradient(0, 0, 64, 0); gx.addColorStop(0, "rgba(0,0,0,0.9)"); gx.addColorStop(0.5, "rgba(0,0,0,0)"); gx.addColorStop(1, "rgba(0,0,0,0.9)"); g.globalCompositeOperation = "destination-out"; g.fillStyle = gx; g.fillRect(0, 0, 64, 256); }), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide });
  for (const [z, x] of [[Z1 - 14, 1.0], [Z1 - 30, -0.8], [Z1 - 46, 1.2], [Z1 - 62, -1.0]] as [number, number][]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 7.5), shaftM); m.position.set(x, SP + 2.8, z); m.rotation.z = -0.28 * Math.sign(x); m.renderOrder = 4; m.layers.set(NOINK); rig.group.add(m); const m2 = m.clone(); m2.rotation.y = Math.PI / 2; rig.group.add(m2); }
  rig.tick = (t, _id) => { wt.t.offset.set(0, 0.32 * t); };
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------
// the pumping station: a cathedral hall of red brick, a great green-and-gold rocking beam, a flywheel
// ---------------------------------------------------------------------------------------------------------------
export const buildPump = (): SetRig => {
  const b = new Batch(), sh = new Batch(), rig: SetRig = { name: "pump", group: new THREE.Group() }; rig.group.name = "pump";
  const X = 9.5, Z0 = -20, Z1 = 8, H = 15;
  room(sh, -X, X, Z0, Z1, H, texM("pumpFloor", () => P.checkerHD("#e8dcc0", "#8a2e2e")), texM("pumpWall", () => P.brickHD("#b4513a")), texM("pumpCeil", () => P.plasterHD("#e8dcc0")));
  for (const s of [-1, 1]) for (const z of [-15, -8, -1, 5]) {
    const ry = s < 0 ? Math.PI / 2 : -Math.PI / 2;
    const m = M4(s * (X - 0.05), 0, z, ry);
    b.add(gothicGeo(1.2, 5.2), glow("#e8f4ff", 1.5), m.clone().multiply(M4(0, 3.4, 0.02)));
    b.add(cached("pwRing", () => { const pts = (hw: number, y0: number, h: number) => { const q: THREE.Vector2[] = [new THREE.Vector2(-hw, y0), new THREE.Vector2(hw, y0), new THREE.Vector2(hw, y0 + h)]; for (let i = 1; i <= 10; i++) { const a = (Math.PI / 3) * (i / 10); q.push(new THREE.Vector2(-hw + 2 * hw * Math.cos(a), y0 + h + 2 * hw * Math.sin(a))); } for (let i = 9; i >= 1; i--) { const a = Math.PI - (Math.PI / 3) * (i / 10); q.push(new THREE.Vector2(hw + 2 * hw * Math.cos(a), y0 + h + 2 * hw * Math.sin(a))); } q.push(new THREE.Vector2(-hw, y0 + h)); return q; };
      const sp = new THREE.Shape(pts(1.45, 3.3, 5.2)); sp.holes.push(new THREE.Path(pts(1.2, 3.4, 5.2))); return new THREE.ExtrudeGeometry(sp, { depth: 0.2, bevelEnabled: false, curveSegments: 4 }); }), stoneM("#e6c690"), m);
  }
  rb(b, stoneM("#e0c896"), -X, X, 6.4, 6.7, Z0, Z0 + 0.3, 0.02); rb(b, stoneM("#e0c896"), -X, -X + 0.3, 6.4, 6.7, Z0, Z1, 0.02); rb(b, stoneM("#e0c896"), X - 0.3, X, 6.4, 6.7, Z0, Z1, 0.02);
  for (const x of [-4, 4]) { gwin(b, x, 4.0, Z0 + 0.05, 1.0, 5.4, 0, glow("#e8f4ff", 1.4), stoneM("#e6c690"), 0.22); }
  // iron galleries + the engine house floor plinth
  rb(b, ironM("#2f343c"), -X, X, 6.0, 6.25, Z0, Z0 + 1.4, 0.02); for (let x = -X; x <= X; x += 0.7) b.add(rod(V(x, 6.25, Z0 + 1.3), V(x, 7.3, Z0 + 1.3), 0.03, 0.03, 4), ironM("#2f343c")); b.add(rod(V(-X, 7.3, Z0 + 1.3), V(X, 7.3, Z0 + 1.3), 0.04, 0.04, 5), ironM("#2f343c"));
  const P0 = SPOT.BEAM;
  rb(b, brickM("#a0452f"), -2.6, 2.6, 0, 1.0, P0[2] - 1.6, P0[2] + 1.6, 0.06, 2); for (const x of [-1.3, 1.3]) { b.add(rod(V(x, 1.0, P0[2]), V(x, P0[1] - 1.2, P0[2]), 0.5, 0.42, 12), shiny("#b3302a", 50)); b.add(cached("cap" + x, () => new THREE.CylinderGeometry(0.75, 0.6, 0.35, 12)), shiny(GOLD, 70), M4(x, P0[1] - 1.3, P0[2])); }                                       // the central entablature wall
  rb(b, stoneM("#e0c896"), -2.6, 2.6, P0[1] - 1.3, P0[1] - 1.1, P0[2] - 1.5, P0[2] + 1.5, 0.04);
  for (const x of [-4.6, 4.6]) { for (const dz of [-1.2, 1.2]) b.add(rod(V(x, 0, P0[2] + dz), V(x, 7.2, P0[2] + dz), 0.38, 0.3, 10), ironM("#b3302a")); rb(b, shiny("#2f7a4a", 50), x - 1.0, x + 1.0, 7.2, 7.5, P0[2] - 1.6, P0[2] + 1.6, 0.06); }
  // the steam cylinder on the left, the flywheel pit on the right
  b.add(lathe("steamCyl", [[0.001, 0], [1.5, 0], [1.6, 0.4], [1.3, 0.5], [1.3, 4.6], [1.55, 4.7], [1.55, 5.0], [0.001, 5.0]], 22), shiny("#2f7a4a", 60), M4(-5.4, 0, P0[2]));
  for (const y of [1.0, 2.6, 4.2]) b.add(cached("cylBand", () => new THREE.CylinderGeometry(1.56, 1.56, 0.18, 22)), shiny(GOLD, 70), M4(-5.4, y, P0[2]));
  rb(b, stoneM("#6a6a72"), 3.6, 9.6, 0, 0.5, P0[2] - 1.8, P0[2] + 1.8, 0.05, 2);
  for (let k = 0; k < 4; k++) b.add(cached("pipeH", () => new THREE.CylinderGeometry(0.34, 0.34, 7, 10).rotateZ(Math.PI / 2)), ironM("#5a606c"), M4(-3.3, 0.5, P0[2] + 2.6 + k * 0.0));
  rb(b, shiny("#b3302a", 50), -9.5, -3.5, 0, 0.5, P0[2] + 2.0, P0[2] + 3.2, 0.06);
  for (const x of [-8, -2]) { b.add(cached("gauge", () => new THREE.CircleGeometry(0.45, 20)), col("#f4efe0"), M4(x, 1.9, P0[2] + 3.22)); b.add(rod(V(x, 1.9, P0[2] + 3.25), V(x + 0.25, 2.2, P0[2] + 3.25), 0.03, 0.03, 4), col("#2a2430")); }
  for (const z of [-12, -4]) chandelier(b, 0, 11.5, z, 1.2, 1.8);
  b.build(rig.group, true); const shell = new THREE.Group(); sh.build(shell, false); rig.group.add(shell);
  // the beam: a big rocking green girder with gold bands, pivoting on the pier
  const beam = new THREE.Group(), bb = new Batch();
  bb.add(rbox(11.4, 1.5, 0.9, 0.1), shiny("#2f7a4a", 60), M4(0, 0, 0));
  for (const x of [-5.0, -2.5, 0, 2.5, 5.0]) bb.add(rbox(0.25, 1.62, 1.0, 0.04), shiny(GOLD, 70), M4(x, 0, 0));
  bb.add(cached("trun", () => new THREE.CylinderGeometry(0.55, 0.55, 1.4, 14).rotateX(Math.PI / 2)), shiny(GOLD, 80), M4(0, 0, 0));
  for (const x of [-5.6, 5.6]) bb.add(cached("beamEnd", () => new THREE.CylinderGeometry(0.4, 0.4, 1.2, 12).rotateX(Math.PI / 2)), shiny("#d9a83a", 80), M4(x, 0, 0));
  bb.build(beam, true); beam.position.set(P0[0], P0[1], P0[2]); rig.group.add(beam);
  const rod1 = new THREE.Mesh(cached("pRod", () => new THREE.CylinderGeometry(0.2, 0.2, 1, 10).translate(0, 0.5, 0)), shiny("#c8ccd2", 90));        // piston rod (left)
  const rod2 = new THREE.Mesh(cached("pRod", () => new THREE.CylinderGeometry(0.2, 0.2, 1, 10).translate(0, 0.5, 0)), shiny("#c8ccd2", 90));        // connecting rod (right)
  rig.group.add(rod1, rod2);
  const fly = new THREE.Group(), fb = new Batch(), FR = 3.3;
  fb.add(cached("flyRim", () => new THREE.TorusGeometry(FR, 0.34, 8, 36)), shiny("#b3302a", 50), M4(0, 0, 0));
  for (let k = 0; k < 8; k++) fb.add(rod(V(0, 0, 0), V(Math.cos(k * 0.785) * FR, Math.sin(k * 0.785) * FR, 0), 0.16, 0.12, 6), shiny("#2f7a4a", 50));
  fb.add(cached("flyHub", () => new THREE.CylinderGeometry(0.7, 0.7, 0.8, 14).rotateX(Math.PI / 2)), shiny(GOLD, 80), M4(0, 0, 0));
  fb.add(cached("flyCrank", () => new THREE.CylinderGeometry(0.2, 0.2, 0.7, 8).rotateX(Math.PI / 2)), shiny(GOLD, 80), M4(1.4, 0, 0.2));
  fb.build(fly, true); fly.position.set(7.0, 3.9, P0[2] + 0.8); rig.group.add(fly);
  const up = V(0, 1, 0), dir = V(0, 0, 0), mid = V(0, 0, 0);
  const link = (m: THREE.Mesh, a: THREE.Vector3, c: THREE.Vector3) => { dir.copy(c).sub(a); const len = dir.length(); m.position.copy(a); m.scale.set(1, len, 1); m.quaternion.setFromUnitVectors(up, dir.normalize()); };
  rig.tick = (t, _id) => {
    const per = 46, ph = (t * 30 / per) * Math.PI * 2, th = 0.2 * Math.sin(ph);
    beam.rotation.z = th;
    const l = V(P0[0] - 5.6 * Math.cos(th), P0[1] - 5.6 * Math.sin(th), P0[2]), r = V(P0[0] + 5.6 * Math.cos(th), P0[1] + 5.6 * Math.sin(th), P0[2]);
    link(rod1, V(-5.4, 4.8, P0[2]), l.setZ(P0[2]));
    fly.rotation.z = -ph + Math.PI;
    const pin = V(fly.position.x + 1.4 * Math.cos(-ph + Math.PI), fly.position.y + 1.4 * Math.sin(-ph + Math.PI), fly.position.z + 0.2);
    link(rod2, pin, r.setZ(P0[2] + 0.1)); void mid;
  };
  return rig;
};

// ---------------------------------------------------------------------------------------------------------------
// the green edge of London: fields, hedges, trees, sheep, an outfall works with a brick arch, a wide estuary, the far smoky city
// ---------------------------------------------------------------------------------------------------------------
export const buildCountry = (): SetRig => {
  const b = new Batch(), r = rng(31), rig: SetRig = { name: "country", group: new THREE.Group() }; rig.group.name = "country";
  const hf = (x: number, z: number) => 1.6 * vn2(x / 24, z / 24, 3) + 0.6 * vn2(x / 9, z / 9, 5) - 0.8;
  terrain(b, groundM("countryGrass", () => P.pastureHD("countryGrassT", "#5fae3f")), -300, 40, -250, 120, 6, hf, 5, 0);
  // field patches (lighter / darker greens, golden crops)
  for (let k = 0; k < 14; k++) { const x = -150 + 150 * r(), z = -140 + 200 * r(); b.add(plane(18 + 20 * r(), 14 + 18 * r(), 6).rotateX(-Math.PI / 2).translate(x, 1.0 + 0.02, z), col(["#78bb44", "#4a9a38", "#d6c050", "#8ac04c"][k % 4])); }
  for (let k = 0; k < 40; k++) { const x = -200 + 220 * r(), z = -190 + 280 * r(); addVeg(b, "hedge", x, hf(x, z), z, 1.5, 800 + k, 1); }
  for (let k = 0; k < 40; k++) { const x = -220 + 250 * r(), z = -200 + 300 * r(); if (x > -60 && z > -80) continue; addVeg(b, k % 5 === 0 ? "cone" : "round", x, hf(x, z), z, 5 + 4 * r(), 900 + k, 1); }
  // sheep
  for (let k = 0; k < 46; k++) { const x = -60 + 100 * r(), z = -20 + 60 * r(), y = hf(x, z) + 0.45; b.add(cached("sheepB", () => new THREE.SphereGeometry(0.5, 10, 8)), col("#f4f1e8"), M4(x, y, z, r() * 6, 0, 0, [1.2, 0.9, 0.8])); b.add(cached("sheepH", () => new THREE.SphereGeometry(0.22, 8, 6)), col("#2a2428"), M4(x + 0.55, y + 0.12, z, r() * 0.2)); for (const dx of [-0.3, 0.3]) for (const dz of [-0.2, 0.2]) b.add(rod(V(x + dx, y - 0.3, z + dz), V(x + dx, 0, z + dz), 0.05, 0.05, 4), col("#2a2428")); }
  // the outfall works: a red-brick pump house with a tall chimney, beside the estuary
  const W0 = [-4, 0, -26];
  rb(b, brickM("#b4513a"), W0[0] - 7, W0[0] + 7, 0.5, 8, W0[2] - 5, W0[2] + 5, 0.06, 3); b.add(plate([[-5.4, 0], [5.4, 0], [0, 3.2]], 14, 0.04).rotateY(Math.PI / 2), slateM("#4c607f"), M4(W0[0], 8, W0[2]));
  for (const x of [-4.2, 0, 4.2]) { gwin(b, W0[0] + x, 2.2, W0[2] + 5.01, 0.8, 2.6, 0, col("#35506e"), stoneM("#e6c690"), 0.2); }
  rb(b, col(CREAM), W0[0] - 7.4, W0[0] + 7.4, 7.7, 8.2, W0[2] - 5.4, W0[2] + 5.4, 0.04);
  rb(b, brickM("#9a4a36"), W0[0] + 8.5, W0[0] + 11.5, 0.5, 30, W0[2] - 2, W0[2] + 1, 0.1, 3); rb(b, col(CREAM), W0[0] + 8.3, W0[0] + 11.7, 29.2, 29.8, W0[2] - 2.2, W0[2] + 1.2, 0.04);
  // the estuary + the outfall arch (a brick mouth in a stone wall) with a broad stream flowing out
  const est = waterTex("estuary", "clean"); const wm = new THREE.Mesh(plane(400, 380, 14).rotateX(-Math.PI / 2), est.m); wm.position.set(260, 0.3, -60); wm.userData.inkId = 1200; rig.group.add(wm);
  rb(b, stoneM("#b7a98e"), 36, 44, -1, 3.2, -52, 6, 0.05, 3); rb(b, brickM("#8a4030"), 30, 36.2, 0, 3.6, -22, -8, 0.05, 2);
  b.add(gothicGeo(2.2, 1.4), col("#120e14"), M4(35.9, 0.4, -15, Math.PI / 2));
  b.build(rig.group, true);
  const stream = new THREE.Mesh(plane(34, 9, 4).rotateX(-Math.PI / 2), waterTex("outflow", "murk").m); stream.position.set(52, 0.35, -15); stream.rotation.y = 0; rig.group.add(stream);
  // the far city: a hazy cluster + the clock tower, small and brown
  const fb = new Batch();
  for (let k = 0; k < 40; k++) { const x = -330 + 120 * r(), z = -240 - 40 * r(), h = 8 + 14 * r(); rb(fb, brickM(["#b4513a", "#c8884a", "#a8603e"][k % 3]), x, x + 8 + 8 * r(), 0, h, z, z + 9, 0.05, 3); }
  clockTower(fb, -290, -236, 0, 1.1); fb.build(rig.group, true);
  rig.tick = (t, _id) => { est.t.offset.set(0.008 * t, 0.006 * t); };
  return rig;
};
void gasLamp; void plasterM; void wallX; void EV; void CREAM;
