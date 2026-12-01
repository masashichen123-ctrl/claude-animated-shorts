// The outdoor town sets of "The Great Moon Hoax" (owner: sets): the New York street of 1835 (brick row houses, a gas lamp, a barber pole, the
// newspaper stand, the Moon above the rooftops), the sky set (rooftops, the big Moon, stars) and the modern park with the bench.
import * as THREE from "three";
import * as P from "./paint";
import { ctex, rng } from "./paint";
import { Batch, M4, rb, rbox, col, texM, glow, rod, cached, V, shiny, woodM, SetRig, buildNoInk, lam, quad } from "./build";
import { brickM, plasterM, stoneM, slateM, ironM } from "./kit";
import { roundTree, palm, moon, stars, sst } from "./flora";
import { SPOT, FPS, moonSkyY, SHOTS } from "./story";
import { Pen } from "./toon";
import { sunFaceDraw } from "./art";

const sunTex = () => ctex("sunFaceTex", 400, 400, (g) => { g.fillStyle = "#f4ecd2"; g.fillRect(0, 0, 400, 400); sunFaceDraw(new Pen(g)); });
const stripeTex = (a: string, b: string, n = 8) => ctex(`stripe${a}${b}${n}`, 256, 64, (g) => { for (let i = 0; i < n; i++) { g.fillStyle = i % 2 ? b : a; g.fillRect((i * 256) / n, 0, 256 / n + 1, 64); } });
const barberTex = () => ctex("barberPole", 128, 256, (g) => {
  g.fillStyle = "#f8f4ec"; g.fillRect(0, 0, 128, 256);
  for (let k = -2; k < 6; k++) { g.fillStyle = k % 2 ? "#d8323a" : "#2f62b8"; g.beginPath(); g.moveTo(0, k * 64); g.lineTo(128, k * 64 - 64); g.lineTo(128, k * 64 - 32); g.lineTo(0, k * 64 + 32); g.fill(); }
});
const squiggleTex = () => ctex("paperSquig", 256, 256, (g) => {
  g.fillStyle = "#f7f1de"; g.fillRect(0, 0, 256, 256); g.strokeStyle = "#8a8272"; g.lineWidth = 4;
  for (let y = 40; y < 256; y += 26) { g.beginPath(); g.moveTo(14, y); for (let x = 14; x < 242; x += 20) g.lineTo(x + 10, y + (x % 40 ? 5 : -4)); g.stroke(); }
  g.fillStyle = "#ffb82e"; g.beginPath(); g.arc(128, 20, 9, 0, 6.3); g.fill();
});

// ---------------------------------------------------------------------------------------------------------------------------
// the street
// ---------------------------------------------------------------------------------------------------------------------------
const HOUSE_COLS = ["#b4513a", "#9a4a36", "#c8704a", "#8a5a48", "#e6d09a", "#9ab4c4", "#a8b890", "#c25a46", "#d9b878"];
const TRIM = ["#f4ecd8", "#f4ecd8", "#2a2a38", "#f4ecd8", "#fff8e8"];
/** one row house on side s (-1 left / +1 right), facade plane x = s * X0, centre z, width w, floors n */
const house = (b: Batch, s: number, zc: number, w: number, n: number, ci: number, seed: number) => {
  const r = rng(seed), X0 = 6.2, ry = s > 0 ? -Math.PI / 2 : Math.PI / 2, base = M4(s * X0, 0, zc, ry);
  const L = (x: number, y: number, z: number, ry2 = 0, rz = 0, rx = 0, sc: [number, number, number] = [1, 1, 1]) => base.clone().multiply(M4(x, y, z, ry2, rz, rx, sc));
  const hf = 3.0, H = n * hf + 0.4, wallC = HOUSE_COLS[ci % HOUSE_COLS.length], brick = ci % 9 < 4 || ci % 9 === 7;
  const wallM = brick ? brickM(wallC) : plasterM(wallC), trim = col(TRIM[ci % TRIM.length]);
  b.add(rbox(w, H, 8, 0.05, 2), wallM, L(0, H / 2, -4));
  b.add(rbox(w + 0.4, 0.5, 0.9, 0.05), trim, L(0, H + 0.1, 0.1)); // cornice
  b.add(rbox(w - 0.2, 0.7, 0.3, 0.04), wallM, L(0, H + 0.6, -0.2)); // parapet
  // base course
  b.add(rbox(w + 0.1, 0.9, 0.2, 0.04), stoneM("#cdbfa4"), L(0, 0.45, 0.06));
  // windows: 2 per floor, tall, with frames, shutters, sills
  for (let f = 0; f < n; f++) for (const sx of [-1, 1]) {
    const x = sx * (w * 0.27), y = f === 0 ? 2.2 : f * hf + 1.9, ww = 0.52, hh = 0.95;
    b.add(rbox(2 * ww + 0.18, 2 * hh + 0.2, 0.14, 0.03), trim, L(x, y, 0.05));
    b.add(new THREE.PlaneGeometry(2 * ww, 2 * hh), glow(f % 2 ? "#cfe4f2" : "#e8d8a8", 0.78), L(x, y, 0.13));
    b.add(rbox(0.07, 2 * hh, 0.05, 0.01), trim, L(x, y, 0.16)); b.add(rbox(2 * ww, 0.07, 0.05, 0.01), trim, L(x, y + 0.2, 0.16));
    b.add(rbox(2 * ww + 0.4, 0.16, 0.32, 0.03), trim, L(x, y - hh - 0.14, 0.22));
    if ((seed + f + (sx > 0 ? 1 : 0)) % 3 !== 1) for (const sd of [-1, 1]) b.add(rbox(0.5, 2 * hh + 0.1, 0.07, 0.02), col(["#2f5a46", "#2a4a78", "#5a3a2a"][(seed + f) % 3]), L(x + sd * (ww + 0.34), y, 0.1));
    if (f === 1 && (seed + sx) % 3 === 0) { b.add(rbox(2 * ww + 0.3, 0.3, 0.4, 0.04), woodM("#7a5030"), L(x, y - hh - 0.34, 0.34)); for (let q = 0; q < 5; q++) b.add(cached("flb", () => new THREE.SphereGeometry(0.13, 6, 5)), col(["#ff5a7a", "#ffd23a", "#ff8a3a", "#ffffff", "#c86ae0"][q]), L(x - 0.5 + q * 0.25, y - hh - 0.1, 0.4)); }
  }
  // door with a stoop and an arched fanlight
  const dx = (seed % 2 ? 1 : -1) * w * 0.0; void dx;
  b.add(rbox(1.5, 2.6, 0.2, 0.03), trim, L(0, 1.5, 0.08)); b.add(rbox(1.15, 2.35, 0.14, 0.03), col(["#2f5a46", "#7a2a2a", "#2a4a78", "#3a2a22", "#a8742a"][seed % 5]), L(0, 1.4, 0.15));
  b.add(cached("fan", () => new THREE.CylinderGeometry(0.62, 0.62, 0.1, 12, 1, false, 0, Math.PI).rotateX(Math.PI / 2)), glow("#ffe6a8", 1.0), L(0, 2.74, 0.2));
  b.add(cached("knob", () => new THREE.SphereGeometry(0.06, 6, 5)), shiny("#e8c040", 80), L(0.35, 1.35, 0.26));
  for (let k = 0; k < 3; k++) b.add(rbox(2.0 - 0.1 * k, 0.17, 0.5 + 0.2 * k, 0.03), stoneM("#d6cdb8"), L(0, 0.085 + 0.17 * k, 0.4 + 0.2 * (2 - k) * 0 + 0.25 * k));
  for (const sx of [-1, 1]) b.add(rod(V(sx * 1.0, 0, 1.0), V(sx * 1.0, 1.1, 1.0), 0.04, 0.04, 6), ironM("#2a2a30"));
  // roof things
  if (r() > 0.4) b.add(rbox(0.6, 1.4, 0.6, 0.05), brickM("#9a4a36"), L(w * 0.3, H + 1.0, -2.6));
  if (r() > 0.55) b.add(rbox(0.6, 1.2, 0.6, 0.05), brickM("#b4513a"), L(-w * 0.28, H + 0.9, -3.2));
};
/** the z of every house door (both sides share the layout), replaying buildStreet's rng(31) sequence */
export const STREET_DOORS: number[] = (() => { const r = rng(31), out: number[] = []; let z = 14; while (z > -78) { const w = 4.6 + 0.8 * r(); r(); out.push(z - w / 2); z -= w + 0.05; } return out; })();
export const buildStreet = (): SetRig => {
  const group = new THREE.Group(); group.name = "street";
  const b = new Batch(), r = rng(31);
  // ground: cobbled road, raised stone sidewalks, a gutter
  b.add(cached("cobUV", () => { const g = new THREE.PlaneGeometry(8.4, 220).rotateX(-Math.PI / 2); const uv = g.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 2.1, uv.getY(i) * 55); return g; }), (() => { const m = texM("cobbleHD", () => P.cobbleHD()); m.userData.inkId = 1100; return m; })(), M4(0, 0.01, -50));
  for (const s of [-1, 1]) {
    rb(b, stoneM("#cdbfa4"), s * 4.15 - 1.1 * s * 0 + (s > 0 ? 0 : -2.1), s * 4.15 + (s > 0 ? 2.1 : 0), 0, 0.16, -110, 14, 0.03, 1.2);
    rb(b, stoneM("#b8ab90"), s > 0 ? 4.0 : -4.2, s > 0 ? 4.2 : -4.0, 0, 0.19, -110, 14, 0.02, 1.2);
  }
  b.add(new THREE.PlaneGeometry(260, 260).rotateX(-Math.PI / 2), (() => { const m = col("#7a6a58"); m.userData.inkId = 1100; return m; })(), M4(0, -0.03, -50));
  // houses along both sides
  let z = 14, i = 0;
  while (z > -78) { const w = 4.6 + 0.8 * r(), n = 3 + (r() > 0.55 ? 1 : 0); for (const s of [-1, 1]) house(b, s, z - w / 2, w, n, (i * 5 + (s > 0 ? 3 : 0)) % 9, i * 7 + (s > 0 ? 2 : 0)); z -= w + 0.05; i++; }
  // the far end: a church with a steeple and a distant hill of rooftops
  rb(b, brickM("#b8806a"), -6, 6, 0, 12, -100, -92, 0.1, 2);
  b.add(cached("steeple", () => new THREE.ConeGeometry(3.2, 12, 4)), slateM("#4a5a7a"), M4(0, 18, -96, Math.PI / 4));
  rb(b, brickM("#b8806a"), -2.5, 2.5, 12, 18, -98.5, -93.5, 0.1, 2);
  // gas lamps along the right and left sidewalks
  const lamp = (x: number, zz: number) => {
    b.add(cached("lampBase", () => new THREE.CylinderGeometry(0.14, 0.2, 0.6, 8)), ironM("#2a2a30"), M4(x, 0.3, zz));
    b.add(rod(V(x, 0.5, zz), V(x, 4.1, zz), 0.07, 0.05, 7), ironM("#2a2a30"));
    b.add(rod(V(x, 3.2, zz), V(x + (x > 0 ? -0.5 : 0.5), 3.5, zz), 0.03, 0.03, 5), ironM("#2a2a30"));
    b.add(rbox(0.5, 0.7, 0.5, 0.06), glow("#ffd890", 2.4), M4(x, 4.5, zz));
    for (const [dx, dz] of [[-0.27, -0.27], [0.27, -0.27], [-0.27, 0.27], [0.27, 0.27]]) b.add(rod(V(x + dx, 4.15, zz + dz), V(x + dx, 4.88, zz + dz), 0.03, 0.03, 4), ironM("#2a2a30"));
    b.add(cached("lampCap", () => new THREE.ConeGeometry(0.42, 0.34, 4)), ironM("#2a2a30"), M4(x, 5.05, zz, Math.PI / 4));
    b.add(cached("lampBall", () => new THREE.SphereGeometry(0.07, 6, 5)), ironM("#2a2a30"), M4(x, 5.28, zz));
  };
  lamp(SPOT.LAMP[0], SPOT.LAMP[2]); lamp(-3.7, -9); lamp(3.7, -26); lamp(-3.7, -38);
  // street trees (green against the brick)
  for (const [x, zz, h] of [[3.9, -12.5, 6.5], [-3.9, -18.5, 6.8], [3.9, -20, 6.2], [-3.9, 13, 6.2]] as number[][]) { b.add(cached("tub", () => new THREE.CylinderGeometry(0.4, 0.34, 0.5, 8)), woodM("#6a4226"), M4(x, 0.25, zz)); roundTree(b, x, 0.3, zz, h, Math.round(x * 3 + zz), 0); }
  // barber pole, hanging signs (pictograms), barrels, crates, a handcart, a carriage
  b.add(cached("barber", () => new THREE.CylinderGeometry(0.17, 0.17, 2.2, 14)), texM("barberM", barberTex), M4(-5.6, 1.5, -7.2));
  b.add(cached("barberCap", () => new THREE.SphereGeometry(0.2, 8, 6)), shiny("#e8c040", 80), M4(-5.6, 2.7, -7.2)); b.add(cached("barberFoot", () => new THREE.CylinderGeometry(0.22, 0.22, 0.2, 8)), shiny("#e8c040", 80), M4(-5.6, 0.35, -7.2));
  b.add(rod(V(6.1, 3.7, -3.4), V(4.9, 3.7, -3.4), 0.04, 0.04, 5), ironM("#2a2a30"));
  b.add(cached("hatSign", () => new THREE.CylinderGeometry(0.34, 0.4, 0.62, 12)), col("#2e2a36"), M4(4.9, 3.1, -3.4)); b.add(cached("hatSignBrim", () => new THREE.CylinderGeometry(0.7, 0.7, 0.08, 14)), col("#2e2a36"), M4(4.9, 2.78, -3.4));
  b.add(rod(V(-6.1, 3.9, -17), V(-4.9, 3.9, -17), 0.04, 0.04, 5), ironM("#2a2a30")); b.add(cached("keySign", () => new THREE.TorusGeometry(0.28, 0.07, 6, 14)), shiny("#e8c040", 80), M4(-4.9, 3.9, -17, Math.PI / 2)); b.add(rod(V(-4.9, 3.6, -17), V(-4.9, 2.6, -17), 0.06, 0.06, 5), shiny("#e8c040", 80));
  for (const [x, zz, k] of [[5.6, 2.6, 0], [5.7, 3.6, 1], [-5.7, -4.6, 0], [5.4, -12.6, 1]] as number[][]) b.add(cached("barrel", () => new THREE.CylinderGeometry(0.42, 0.38, 0.9, 10)), woodM(k ? "#8a5a34" : "#6a4226"), M4(x, 0.62, zz));
  for (const [x, zz, ry] of [[5.5, -5.2, 0.3], [-5.5, 1.4, -0.2], [5.6, -1.2, 0.1]] as number[][]) rb(b, woodM("#a8743c"), x - 0.4, x + 0.4, 0.16, 0.86, zz - 0.4, zz + 0.4, 0.03, 1, ry);
  // a parked carriage far down the right side
  const cx = 2.4, cz = -30;
  rb(b, col("#2a3a6a"), cx - 0.9, cx + 0.9, 0.7, 2.0, cz - 1.5, cz + 1.5, 0.12); rb(b, col("#1c2440"), cx - 1.0, cx + 1.0, 2.0, 2.15, cz - 1.6, cz + 1.6, 0.05);
  for (const [dx, dz] of [[-1.05, -1.1], [1.05, -1.1], [-1.1, 1.1], [1.1, 1.1]]) b.add(cached("whl", () => new THREE.TorusGeometry(0.5, 0.07, 6, 16).rotateY(Math.PI / 2)), woodM("#8a5a34"), M4(cx + dx, 0.55, cz + dz));
  b.build(group, true);
  // ---- the newspaper stand (faces +x), built after the batch so the stand has its own material set ----
  const sb = new Batch(), S = SPOT.STAND, sx = S[0], sz = S[2];
  rb(sb, woodM("#8a5a34"), sx - 0.6, sx + 0.6, 0.0, 1.05, sz - 1.4, sz + 1.4, 0.04, 1); // counter
  rb(sb, woodM("#6a4226"), sx - 0.9, sx - 0.6, 0.0, 3.0, sz - 1.5, sz + 1.5, 0.04, 1); // back board
  rb(sb, woodM("#a8743c"), sx - 0.75, sx + 0.75, 1.05, 1.13, sz - 1.5, sz + 1.5, 0.03, 1); // counter top
  for (const dz of [-1.45, 1.45]) { rb(sb, woodM("#6a4226"), sx + 0.5, sx + 0.62, 0.0, 2.8, sz + dz - 0.06, sz + dz + 0.06, 0.02); }
  // striped awning sloping down toward the street
  for (let k = 0; k < 8; k++) { const zz = sz - 1.6 + k * 0.4; sb.add(rbox(1.5, 0.07, 0.4, 0.015), col(k % 2 ? "#f8f4ec" : "#d8323a"), M4(sx + 0.15, 2.7, zz)); }
  for (let k = 0; k < 8; k++) sb.add(rbox(0.12, 0.45, 0.4, 0.015), col(k % 2 ? "#f8f4ec" : "#d8323a"), M4(sx + 0.9, 2.5, sz - 1.6 + k * 0.4));
  // the sun-face plaque on the front of the counter, stacks of papers, a hanging line of papers
  sb.add(new THREE.PlaneGeometry(1.5, 1.5), texM("sunPlaque", sunTex), M4(sx + 0.61, 0.52, sz, Math.PI / 2));
  for (let k = 0; k < 4; k++) rb(sb, texM("paperSquig", squiggleTex), sx - 0.3, sx + 0.3, 1.13 + k * 0.1, 1.23 + k * 0.1, sz - 1.1 + 0.2 * (k % 2), sz - 0.3 + 0.2 * (k % 2), 0.02, 0, 0.1 * k);
  for (let k = 0; k < 3; k++) rb(sb, texM("paperSquig", squiggleTex), sx - 0.3, sx + 0.3, 1.13 + k * 0.1, 1.23 + k * 0.1, sz + 0.4 - 0.1 * k, sz + 1.2 - 0.1 * k, 0.02, 0, -0.07 * k);
  sb.add(rod(V(sx + 0.7, 2.4, sz - 1.4), V(sx + 0.7, 2.4, sz + 1.4), 0.015, 0.015, 4), ironM("#2a2a30"));
  for (let k = 0; k < 6; k++) sb.add(new THREE.PlaneGeometry(0.42, 0.55), texM("paperSquig", squiggleTex), M4(sx + 0.72, 2.12, sz - 1.2 + k * 0.48, Math.PI / 2 + 0.18 * Math.sin(k * 2)));
  sb.build(group, true);
  // ---- the Moon in the sky above the street (faces +z) ----
  const mn = moon(SPOT.R_MOON_STREET, "moonDisc", "#ffe27a", 1.08); mn.group.position.set(...SPOT.MOON_STREET); group.add(mn.group);
  return { name: "street", group, tick: (_t: number, id: number) => { mn.group.visible = id === 25 || id === 14 || id === 15; } };
};

// ---------------------------------------------------------------------------------------------------------------------------
// the sky (rooftops, the Moon, stars)
// ---------------------------------------------------------------------------------------------------------------------------
export const buildSky = (): SetRig => {
  const group = new THREE.Group(); group.name = "sky";
  const b = new Batch(), r = rng(77);
  // a dark town: rows of low gabled roofs with chimneys and lit windows, in blue-violet shade
  const roofC = ["#4a4a86", "#54508e", "#3e3e78", "#5a5494"], wallC = ["#34396c", "#3d4278", "#2e3466"];
  const triGeo = (w: number, rh: number) => cached(`gtri${w.toFixed(1)}_${rh.toFixed(1)}`, () => new THREE.ShapeGeometry(new THREE.Shape([new THREE.Vector2(-w / 2 - 0.2, 0), new THREE.Vector2(w / 2 + 0.2, 0), new THREE.Vector2(0, rh)])));
  const gable = (bb: Batch, mat: THREE.Material, x: number, y: number, z: number, w: number, rh: number, d: number) => {
    const half = Math.hypot(w / 2 + 0.4, rh), ang = Math.atan2(rh, w / 2 + 0.4);
    for (const sd of [-1, 1]) bb.add(rbox(half, 0.22, d, 0.04), mat, M4(x + sd * (w / 4 + 0.1), y + rh / 2 + 0.05, z, 0, -sd * ang));
    bb.add(triGeo(w, rh), mat, M4(x, y, z + d / 2 - 0.1)); bb.add(triGeo(w, rh), mat, M4(x, y, z - d / 2 + 0.1));
  };
  for (let row = 0; row < 3; row++) for (let x = -120; x < 120; x += 7 + 5 * r()) {
    const z = -62 - row * 11 - 5 * r(), w = 5.5 + 4 * r(), h = 3.2 + 4.5 * r() - row * 0.4, d = 9, rh = 1.8 + 2.2 * r(), ix = Math.abs(Math.round(x * 3));
    b.add(rbox(w, h, d, 0.1), col(wallC[ix % 3]), M4(x, h / 2 - 1, z));
    gable(b, col(roofC[ix % 4], THREE.DoubleSide), x, h - 1, z, w, rh, d + 0.6);
    if (r() > 0.4) b.add(rbox(0.8, 2.6, 0.8, 0.05), col("#2e3466"), M4(x + w * 0.25, h + rh * 0.5 + 0.6, z - 1));
    if (r() > 0.3) for (let q = 0; q < 2; q++) b.add(new THREE.PlaneGeometry(0.8, 1.1), glow(r() > 0.5 ? "#ffd070" : "#ffb860", 1.5), M4(x - w * 0.2 + q * w * 0.4, h * 0.45 - 1 + r() * 0.8, z + d / 2 + 0.02));
  }
  b.add(cached("spire", () => new THREE.ConeGeometry(2.6, 14, 4)), col("#4a4a86"), M4(-30, 17, -70, Math.PI / 4)); rb(b, col("#34396c"), -32.5, -27.5, -1, 10, -72.5, -67.5, 0.1);
  b.add(new THREE.PlaneGeometry(500, 300).rotateX(-Math.PI / 2), (() => { const m = col("#2a2f5a"); m.userData.inkId = 1100; return m; })(), M4(0, -1.2, -80));
  b.build(group, true);
  const mn = moon(SPOT.R_MOON_SKY, "moonDisc", "#ffe27a", 1.18); mn.group.position.set(...SPOT.MOON_SKY); group.add(mn.group);
  const st = stars(group, 700, 420, 5, 1.5, 1.8);
  return {
    name: "sky", group, tick: (t: number, id: number) => {
      const f = Math.round(t * FPS);
      mn.group.position.y = id === 2 ? moonSkyY(f) : SPOT.MOON_SKY[1];
      mn.group.visible = true;
      st.visible = true; (st.material as THREE.MeshBasicMaterial).color.setScalar(id === 2 ? 0.8 : 1.8);
    },
  };
};

// ---------------------------------------------------------------------------------------------------------------------------
// the modern park (bench, glass towers, trees)
// ---------------------------------------------------------------------------------------------------------------------------
const glassTex = (key: string, base: string) => ctex("glassTw" + key, 256, 512, (g, r) => {
  const gr = g.createLinearGradient(0, 0, 256, 512); gr.addColorStop(0, base); gr.addColorStop(1, "#7fb8e0"); g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
  g.strokeStyle = "rgba(255,255,255,0.55)"; g.lineWidth = 3;
  for (let x = 0; x <= 256; x += 32) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 512); g.stroke(); }
  for (let y = 0; y <= 512; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(256, y); g.stroke(); }
  for (let i = 0; i < 26; i++) { g.fillStyle = "rgba(255,255,255,0.28)"; g.fillRect(Math.floor(r() * 8) * 32 + 3, Math.floor(r() * 16) * 32 + 3, 26, 26); }
});
export const buildPark = (): SetRig => {
  const group = new THREE.Group(); group.name = "park";
  const b = new Batch(), r = rng(91);
  // lawn + a pale concrete path in front of the bench + a low curb
  b.add(new THREE.PlaneGeometry(400, 300).rotateX(-Math.PI / 2), (() => { const m = texM("lawnHD", () => P.lawnHD()); m.userData.inkId = 1100; return m; })(), M4(0, 0, -80));
  b.add(new THREE.PlaneGeometry(60, 3.4).rotateX(-Math.PI / 2), (() => { const m = col("#d6d2c8"); m.userData.inkId = 1101; return m; })(), M4(0, 0.02, 0.4));
  // the bench: iron ends, wooden slats, facing +z
  const bx = SPOT.BENCH[0], bz = SPOT.BENCH[2];
  for (const s of [-1, 1]) { b.add(rbox(0.12, 0.9, 0.9, 0.02), ironM("#2a2f3a"), M4(bx + s * 1.1, 0.45, bz)); b.add(rbox(0.12, 0.08, 0.95, 0.02), ironM("#2a2f3a"), M4(bx + s * 1.1, 0.95, bz - 0.2)); }
  for (let k = 0; k < 4; k++) b.add(rbox(2.4, 0.07, 0.14, 0.02), woodM("#b8743c"), M4(bx, 0.48, bz + 0.3 - k * 0.17));
  for (let k = 0; k < 3; k++) b.add(rbox(2.4, 0.12, 0.05, 0.02), woodM("#b8743c"), M4(bx, 0.75 + k * 0.18, bz - 0.34 - k * 0.02, 0, -0.14));
  // hedge + lamp + trees behind the bench
  b.add(rbox(14, 1.3, 1.6, 0.4), col("#3f9a4a"), M4(0, 0.65, -7.5)); b.add(rbox(5, 1.3, 1.6, 0.4), col("#4aa856"), M4(-11, 0.65, -6));
  b.add(rod(V(3.8, 0, -4.5), V(3.8, 4.4, -4.5), 0.07, 0.05, 7), ironM("#2a2f3a")); b.add(cached("parkLamp", () => new THREE.SphereGeometry(0.34, 10, 8)), glow("#f4f8ff", 1.5), M4(3.8, 4.6, -4.5));
  roundTree(b, 6.5, 0, -9, 9.5, 8, 0); roundTree(b, -7.6, 0, -11, 8.4, 9, 0); roundTree(b, 13, 0, -16, 10, 10, 1); roundTree(b, -15, 0, -20, 9, 11, 1);
  for (let i = 0; i < 9; i++) roundTree(b, -60 + i * 15 + r() * 6, 0, -40 - r() * 14, 8 + 4 * r(), 20 + i, 2);
  // glass towers in the far distance
  for (const [x, z, w, h, k] of [[-30, -90, 16, 60, 0], [-8, -110, 20, 85, 1], [20, -95, 15, 52, 2], [44, -120, 22, 95, 0], [-52, -120, 18, 70, 1], [70, -100, 16, 58, 2]] as number[][]) {
    b.add(rbox(w, h, w * 0.8, 0.3, 0), texM("glassTw" + k, () => glassTex(String(k), ["#9ad0f0", "#b4dcf2", "#86bce6"][k])), M4(x, h / 2, z));
    rb(b, col("#d6e2ee"), x - w / 2 - 0.2, x + w / 2 + 0.2, h, h + 1, z - w * 0.4 - 0.2, z + w * 0.4 + 0.2, 0.1);
  }
  b.build(group, true);
  void quad;
  return { name: "park", group, tick: () => undefined };
};
void buildNoInk; void lam; void palm; void sst; void SHOTS; void plasterM; void stoneM; void V; void shiny;
