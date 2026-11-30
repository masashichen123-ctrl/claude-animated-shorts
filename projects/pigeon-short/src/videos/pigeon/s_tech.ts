// The RADAR room and the 1950s ELECTRONICS lab (owner: sets).
// RADAR (dim, cool, one green glow): an olive army room, a big radar console with a tilted round scope (live sweep), dial rows, amber lamps,
//   a wall map with pins, a radio rack, a hooded wall lamp, a door with a light strip.
// ELECTRO (cool, bright, glowing tubes): filing cabinets (the top drawer opens) and the wall calendar at the left; at the right a rack of
//   glowing tubes, dials and knobs, a bench with a beeping box and a toy missile on a little cart that follows a track by itself.
import * as THREE from "three";
import * as P from "./paint";
import { ctex } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, lathe, V, quad, ground, woodM, shiny, SetRig } from "./build";
import { SPOT, EV, sweepAt, toyAt, beepAt, calFlips, easeOut } from "./story";
import { brassM, steelL, steelD, goldM, chromeM, dialM } from "./mat";
import { plasterM, panelM, Hole, gloss } from "./setkit";
import { room, windowIn, pendant, deskLamp, filingCabinet, plantPot, floorWood, toyMissile, jarShelf } from "./kit2";
import { live, redraw, radarScope, Live } from "./pics";
import { makeCalendar, Cal } from "./s_office";

/** a round gauge: a dial face, a brass bezel, a needle at angle a (rad) */
const gauge = (b: Batch, x: number, y: number, z: number, r: number, needle: number, ry = 0) => {
  b.add(cached(`gaugeB${r}`, () => new THREE.CylinderGeometry(r * 1.1, r * 1.1, 0.04, 20).rotateX(Math.PI / 2)), brassM(), M4(x, y, z, ry));
  b.add(cached(`gaugeD${r}`, () => new THREE.CircleGeometry(r, 20)), dialM(false), M4(x, y, z + 0.025, ry));
  b.add(rbox(r * 0.07, r * 0.78, 0.01, 0.003), col("#1a1018"), M4(x + Math.sin(needle) * 0.0, y, z + 0.034, ry, needle, 0).multiply(new THREE.Matrix4().makeTranslation(0, r * 0.3, 0)));
};
const knob = (b: Batch, x: number, y: number, z: number, r: number, c = "#222") => b.add(cached(`knob${r}`, () => new THREE.CylinderGeometry(r, r * 1.1, 0.06, 10).rotateX(Math.PI / 2)), col(c), M4(x, y, z));

type RadarRig = SetRig & { scope: Live };
export const buildRadar = (): RadarRig => {
  const group = new THREE.Group(), sh = new Batch(), cb = new Batch(), b = new Batch();
  const X0 = -4.5, X1 = 4.5, Z0 = -5.0, Z1 = 6.0, H = 3.4, S = SPOT.SCOPE;
  room(sh, cb, { X0, X1, Z0, Z1, H, back: plasterM("#5a6a54"), left: plasterM("#52624c"), right: plasterM("#52624c"), front: plasterM("#52624c"), floor: texM("radarFloor", () => P.tileHD("#6a7a6a", "#586858")), ceil: plasterM("#3a4638") });
  rb(sh, panelM("#2a3a2c"), X0, X1, 0, 1.1, Z0, Z0 + 0.1, 0.02, 2); rb(sh, panelM("#2a3a2c"), X0, X0 + 0.1, 0, 1.1, Z0, Z1, 0.02, 2); rb(sh, panelM("#2a3a2c"), X1 - 0.1, X1, 0, 1.1, Z0, Z1, 0.02, 2);
  // the console: a low steel desk with a raised slanted panel carrying the scope
  rb(b, shiny("#7a8a7c", 40), S[0] - 1.9, S[0] + 1.9, 0, 1.0, S[2] - 0.5, S[2] + 0.7, 0.04);
  rb(b, steelD(), S[0] - 1.95, S[0] + 1.95, 1.0, 1.06, S[2] - 0.55, S[2] + 0.75, 0.03);
  b.add(rbox(3.7, 0.9, 0.12, 0.03), shiny("#6a7a6c", 40), M4(S[0], 1.5, S[2] - 0.15, 0, 0, -0.5));            // the raised panel (tilted back)
  // the scope: a thick bezel and the live green face on the panel
  const scope = live(768, 768), sm = new THREE.MeshBasicMaterial({ map: scope.tex, color: new THREE.Color(1.05, 1.1, 1.05) });
  const sd = new THREE.Mesh(new THREE.CircleGeometry(0.62, 40), sm); sd.position.set(S[0], 1.62, S[2] + 0.14); sd.rotation.x = -0.5; group.add(sd);
  b.add(cached("scopeBezel", () => new THREE.TorusGeometry(0.66, 0.07, 10, 40)), steelD(), M4(S[0], 1.62, S[2] + 0.12, 0, 0, -0.5));
  b.add(cached("scopeHood", () => new THREE.CylinderGeometry(0.74, 0.7, 0.16, 36, 1, true).rotateX(Math.PI / 2 - 0.5)), steelD(), M4(S[0], 1.7, S[2] + 0.04, 0, 0, 0));
  // dial rows, knobs, switches and amber lamps on the desk slope
  for (let i = 0; i < 5; i++) { gauge(b, S[0] - 1.6 + i * 0.35, 1.18, S[2] + 0.74, 0.12, -0.8 + i * 0.4); gauge(b, S[0] + 0.5 + i * 0.35, 1.18, S[2] + 0.74, 0.12, 0.8 - i * 0.35); }
  for (let i = 0; i < 8; i++) { knob(b, S[0] - 1.7 + i * 0.48, 0.9, S[2] + 0.72, 0.05, i % 3 ? "#1a1a1a" : "#c8372e"); }
  for (let i = 0; i < 6; i++) b.add(cached("amberLamp", () => new THREE.SphereGeometry(0.045, 8, 6)), glow(i % 2 ? "#ffa030" : "#ff5a3a", 2.0), M4(S[0] - 1.5 + i * 0.6, 1.1, S[2] + 0.74));
  for (const sx of [-1, 1]) for (let k = 0; k < 4; k++) rb(b, col("#c8c8c0"), S[0] + sx * 1.55 - 0.03, S[0] + sx * 1.55 + 0.03, 1.28 + k * 0.17, 1.4 + k * 0.17, S[2] - 0.03, S[2] + 0.2, 0.01);
  // the radio rack on the right: stacked grey units with dials; a wall map with pins on the left; a hooded wall lamp; flags
  for (let k = 0; k < 5; k++) { rb(b, shiny("#7a8a7c", 40), 2.7, 4.2, 0.2 + k * 0.5, 0.66 + k * 0.5, Z0 + 0.1, Z0 + 0.7, 0.03); gauge(b, 3.1, 0.43 + k * 0.5, Z0 + 0.72, 0.1, 0.4 * k - 0.4); gauge(b, 3.5, 0.43 + k * 0.5, Z0 + 0.72, 0.1, 0.9 - 0.3 * k); knob(b, 3.95, 0.43 + k * 0.5, Z0 + 0.72, 0.05, "#222"); }
  const mapT = new THREE.MeshBasicMaterial({ map: ctex("radarMap", 512, 512, (g, r) => { g.fillStyle = "#cbd8b8"; g.fillRect(0, 0, 512, 512); g.fillStyle = "#8fb0cc"; g.beginPath(); g.moveTo(0, 300); g.bezierCurveTo(140, 240, 180, 380, 320, 330); g.bezierCurveTo(420, 300, 460, 420, 512, 400); g.lineTo(512, 512); g.lineTo(0, 512); g.fill(); g.strokeStyle = "rgba(60,80,60,0.5)"; g.lineWidth = 2; for (let i = 1; i < 10; i++) { g.beginPath(); g.moveTo(i * 51, 0); g.lineTo(i * 51, 512); g.moveTo(0, i * 51); g.lineTo(512, i * 51); g.stroke(); } for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#d8342e" : "#e0a820"; g.beginPath(); g.arc(40 + r() * 430, 40 + r() * 400, 10, 0, 7); g.fill(); } }), color: new THREE.Color(0.55, 0.58, 0.55) }); mapT.userData.bloom = false;
  const mp = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.6), mapT); mp.position.set(-2.7, 2.2, Z0 + 0.1); group.add(mp); rb(b, woodM("#3a2616"), -3.55, -1.85, 1.35, 3.05, Z0, Z0 + 0.06, 0.02);
  b.add(cached("hoodShade", () => new THREE.ConeGeometry(0.3, 0.26, 14, 1, true).translate(0, -0.13, 0)), col("#3a4a3a", THREE.DoubleSide), M4(0.0, 3.1, Z0 + 0.5)); b.add(cached("hoodBulb", () => new THREE.SphereGeometry(0.08, 8, 6)), glow("#ffb050", 2.2), M4(0.0, 2.92, Z0 + 0.5));
  rb(b, shiny("#5a6a5a", 30), X0 + 0.1, X0 + 0.14, 0.0, 2.3, 1.5, 2.6, 0.01);
  pendant(b, -1.6, H, 3.0, 0.6, "#3a4a3a", 1.4, "#ffb860");
  sh.build(group, false); cb.build(group, false); b.build(group, true);
  return { name: "radar", group, scope, tick: (t, id, f) => {
    const a = id === 10 ? sweepAt(f) : 0;
    redraw(scope, "a" + Math.round(a * 40), (g, w, h) => radarScope(g, w, h, a)); void t;
  } };
};

type ElecRig = SetRig & { cal: Cal; drawer: THREE.Group; cart: THREE.Group; ledMat: THREE.MeshBasicMaterial; trace: Live };
export const buildElectro = (): ElecRig => {
  const group = new THREE.Group(), sh = new Batch(), cb = new Batch(), b = new Batch();
  const X0 = -5.5, X1 = 5.5, Z0 = -6, Z1 = 4, H = 3.7, CAB = SPOT.CAB, K = SPOT.RACK, TB = SPOT.TABLE12;
  room(sh, cb, { X0, X1, Z0, Z1, H, back: plasterM("#b8cbd8"), left: plasterM("#b8cbd8"), right: plasterM("#b8cbd8"), front: plasterM("#b8cbd8"), floor: gloss("elecFloor", () => ({ map: P.tileHD("#5aa8a0", "#4a9890"), color: "#ffffff", shininess: 60, specular: new THREE.Color("#a8c8d8") })), ceil: plasterM("#e8eef4"), floorTile: 2 });
  rb(sh, panelM("#3a6a78"), X0, X1, 0, 1.1, Z0, Z0 + 0.1, 0.02, 2);
  // ---- the left zone: the cabinets (the drawer of the nearest one slides out) and the wall calendar ----
  filingCabinet(b, CAB[0] - 0.9, CAB[2], 1.5, 0.6, 0.6, "#8a9aa8"); filingCabinet(b, CAB[0] + 0.9, CAB[2], 1.5, 0.6, 0.6, "#8a9aa8");
  const drawer = new THREE.Group(), db = new Batch(); // the open top drawer of the middle cabinet (a tray with paper edges)
  rb(db, shiny("#8a9aa8", 40), -0.26, 0.26, 0, 0.26, -0.28, 0.28, 0.02); rb(db, col("#f4f0e0"), -0.22, 0.22, 0.1, 0.25, -0.24, 0.24, 0.005);
  for (let k = 0; k < 5; k++) rb(db, col(["#f4f0dc", "#d8e4f0", "#f0e0c0"][k % 3]), -0.2 + k * 0.09, -0.15 + k * 0.09, 0.2, 0.34, -0.22, 0.2, 0.004);
  db.build(drawer, true); drawer.position.set(CAB[0], 1.1, CAB[2] + 0.6); group.add(drawer);
  filingCabinet(b, CAB[0], CAB[2], 1.1, 0.6, 0.6, "#8a9aa8");
  const cal = makeCalendar(b, group, SPOT.CAL12[0], SPOT.CAL12[1] - 0.5, SPOT.CAL12[2] + 0.02, 1.25);
  b.add(rbox(0.5, 0.05, 0.4, 0.01).translate(CAB[0] + 1.6, 0.82, CAB[2] + 0.2), col("#f4f0e0")); plantPot(b, CAB[0] - 2.0, CAB[2] + 0.2, 1.2, "#3f9a46");
  // ---- the right zone: a rack of glowing tubes, dials and knobs ----
  const fw = 2.0, fh = 3.0, fz = 0.6;
  for (const sx of [-1, 1]) rb(b, steelD(), K[0] + sx * fw / 2 - 0.05, K[0] + sx * fw / 2 + 0.05, 0, fh, K[2] - fz / 2, K[2] + fz / 2, 0.02);
  rb(b, shiny("#3a4252", 30), K[0] - fw / 2, K[0] + fw / 2, 0, fh, K[2] - fz / 2 - 0.02, K[2] - fz / 2 + 0.04, 0.02);
  for (let s = 0; s < 4; s++) {
    const y = 0.35 + s * 0.74;
    rb(b, shiny("#5a6478", 40), K[0] - fw / 2, K[0] + fw / 2, y, y + 0.06, K[2] - fz / 2, K[2] + fz / 2, 0.02);
    if (s < 2) for (let i = 0; i < 7; i++) {  // tubes: a glass body, a bright orange filament, a brass base
      const x = K[0] - 0.8 + i * 0.27, tH = 0.38 + 0.08 * (i % 3);
      b.add(cached(`tubeG${tH}`, () => new THREE.CylinderGeometry(0.075, 0.075, tH, 10)), col("#dcecf0"), M4(x, y + 0.06 + tH / 2, K[2] + 0.1));
      b.add(cached(`tubeF${tH}`, () => new THREE.CylinderGeometry(0.03, 0.03, tH * 0.7, 8)), glow(i % 2 ? "#ff9a3a" : "#ffc060", 2.4), M4(x, y + 0.06 + tH * 0.45, K[2] + 0.1));
      b.add(cached("tubeCap", () => new THREE.SphereGeometry(0.075, 10, 6, 0, 6.3, 0, 1.5)), col("#dcecf0"), M4(x, y + 0.06 + tH, K[2] + 0.1));
      b.add(cached("tubeBase", () => new THREE.CylinderGeometry(0.085, 0.09, 0.05, 10)), brassM(), M4(x, y + 0.085, K[2] + 0.1));
    } else { for (let i = 0; i < 4; i++) gauge(b, K[0] - 0.7 + i * 0.47, y + 0.4, K[2] - fz / 2 + 0.05, 0.14, -0.9 + 0.5 * i + s); for (let i = 0; i < 6; i++) knob(b, K[0] - 0.75 + i * 0.3, y + 0.14, K[2] - fz / 2 + 0.06, 0.04, i % 2 ? "#c8372e" : "#1a1a1a"); }
  }
  const trace = live(256, 256);
  const osc = new THREE.MeshBasicMaterial({ map: trace.tex, color: new THREE.Color(1, 1, 1) }); const om = new THREE.Mesh(new THREE.CircleGeometry(0.28, 24), osc); om.position.set(K[0] + 0.0, 2.46 + 0.2, K[2] - fz / 2 + 0.07); group.add(om);
  b.add(cached("oscBez", () => new THREE.TorusGeometry(0.3, 0.04, 8, 28)), brassM(), M4(K[0], 2.66, K[2] - fz / 2 + 0.06));
  // patch cords
  for (let k = 0; k < 6; k++) b.add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(K[0] - 0.6 + k * 0.2, 1.9, K[2] - fz / 2 + 0.07), V(K[0] - 0.6 + k * 0.2 + 0.1, 1.7, K[2] - fz / 2 + 0.25), V(K[0] - 0.4 + k * 0.2, 1.5, K[2] - fz / 2 + 0.08)]), 10, 0.012, 5), col(["#d8342e", "#2a62b8", "#e0a820"][k % 3]));
  // ---- the bench with the beeping box and the toy missile's track ----
  rb(b, shiny("#e8ecf0", 40), TB[0] - 1.7, TB[0] + 1.7, TB[1] - 0.06, TB[1], TB[2] - 0.7, TB[2] + 0.7, 0.03);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) rb(b, steelD(), TB[0] + sx * 1.6 - 0.04, TB[0] + sx * 1.6 + 0.04, 0, TB[1] - 0.06, TB[2] + sz * 0.6 - 0.04, TB[2] + sz * 0.6 + 0.04, 0.01);
  const trackTex = ctex("elecTrack", 1024, 256, (g) => { g.fillStyle = "#f2f4f6"; g.fillRect(0, 0, 1024, 256); g.strokeStyle = "#1a1e28"; g.lineWidth = 16; g.lineCap = "round"; g.beginPath(); for (let i = 0; i <= 64; i++) { const s = i / 64, x = 40 + 944 * s, y = 128 + 78 * Math.sin(s * Math.PI * 3); i ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); });
  b.add(new THREE.PlaneGeometry(2.4, 0.6).rotateX(-Math.PI / 2).translate(TB[0] + 0.0, TB[1] + 0.004, TB[2] + 0.05), texM("elecTrackM", () => trackTex));
  const boxX = TB[0] - 1.35, boxZ = TB[2] - 0.35;
  rb(b, col("#6a3a28"), boxX - 0.3, boxX + 0.3, TB[1], TB[1] + 0.32, boxZ - 0.2, boxZ + 0.2, 0.05);
  for (let k = 0; k < 5; k++) rb(b, col("#1a1018"), boxX - 0.22, boxX + 0.22, TB[1] + 0.06 + k * 0.035, TB[1] + 0.075 + k * 0.035, boxZ + 0.2, boxZ + 0.215, 0.002);
  gauge(b, boxX + 0.12, TB[1] + 0.22, boxZ + 0.215, 0.06, 0.8); knob(b, boxX - 0.14, TB[1] + 0.22, boxZ + 0.22, 0.04, "#e0a820");
  const ledMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.6, 0.2, 0.1) }); const led = new THREE.Mesh(new THREE.SphereGeometry(0.05, 10, 8), ledMat); led.position.set(boxX, TB[1] + 0.34, boxZ + 0.0); group.add(led);
  b.add(rod(V(boxX + 0.2, TB[1] + 0.32, boxZ), V(boxX + 0.2, TB[1] + 0.9, boxZ), 0.012, 0.012, 5), steelL()); b.add(cached("antBall", () => new THREE.SphereGeometry(0.03, 6, 5)), steelL(), M4(boxX + 0.2, TB[1] + 0.92, boxZ));
  // the cart + toy missile (moves along the track)
  const cart = new THREE.Group(), cbt = new Batch(); rb(cbt, col("#2a62b8"), -0.14, 0.14, 0.05, 0.1, -0.22, 0.22, 0.02); for (const sx of [-1, 1]) for (const sz of [-1, 1]) cbt.add(cached("cartW", () => new THREE.CylinderGeometry(0.04, 0.04, 0.03, 10).rotateZ(Math.PI / 2)), col("#222"), M4(sx * 0.15, 0.04, sz * 0.15)); cbt.build(cart, true);
  const tm = toyMissile(0.62); tm.position.set(0, 0.16, 0); cart.add(tm); group.add(cart);
  pendant(b, 0, H, 3.1, -1.0, "#5a7a88", 1.8, "#f4f8ff"); pendant(b, 3.0, H, 3.1, -2.4, "#5a7a88", 1.8, "#f4f8ff");
  rb(b, woodM("#6a4228"), 3.88, 4.04, 0, 2.2, -2.2, -2.0, 0.02); b.add(rod(V(3.96, 1.55, -2.0), V(3.96, 1.55, -1.82), 0.03, 0.03, 6), brassM()); b.add(cached("hookBall", () => new THREE.SphereGeometry(0.05, 8, 6)), brassM(), M4(3.96, 1.55, -1.8));
  sh.build(group, false); cb.build(group, false); b.build(group, true);
  return { name: "electro", group, cal, drawer, cart, ledMat, trace, tick: (t, id, f) => {
    const c = calFlips(12, f); cal.update(c.n, c.u);
    const dOpen = f < EV.DRAWER12 + 4 ? 0.6 : 0.6 - 0.6 * easeOut((f - EV.DRAWER12 - 2) / 14); void dOpen;
    drawer.position.z = CAB[2] + 0.3 + 0.28 * (f < EV.DRAWER12 + 2 ? 1 : 1 - easeOut((f - EV.DRAWER12 - 2) / 16));
    const s = toyAt(f), x = TB[0] - 1.17 + 2.34 * s, y2 = 128 + 78 * Math.sin(s * Math.PI * 3), zz = TB[2] + 0.05 + (y2 - 128) / 256 * 0.6 * 1.0;
    const ds = 0.001, y3 = 128 + 78 * Math.sin((s + ds) * Math.PI * 3), hd = Math.atan2(2.34 * ds, ((y3 - y2) / 256) * 0.6);
    cart.position.set(x, TB[1], zz); cart.rotation.y = hd;
    const be = id === 12 ? beepAt(f) : 0; ledMat.color.setRGB(0.5 + 1.8 * be, 0.1, 0.06);
    redraw(trace, "t" + Math.round(f / 2), (g, w, h) => { g.fillStyle = "#04140a"; g.fillRect(0, 0, w, h); g.strokeStyle = "#7affa8"; g.lineWidth = 5; g.beginPath(); for (let i = 0; i <= 40; i++) { const xx = (i / 40) * w, yy = h / 2 + Math.sin(i * 0.5 + f * 0.3) * 40 * Math.sin(i * 0.12 + 1); i ? g.lineTo(xx, yy) : g.moveTo(xx, yy); } g.stroke(); });
    void t;
  } };
};
void ground; void quad; void lathe; void goldM; void chromeM; void jarShelf; void windowIn; void floorWood; void deskLamp; void ({} as Hole);
