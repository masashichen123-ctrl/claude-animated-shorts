import * as THREE from 'three';
import * as U from './util.js';
import { CITY, HW, FAC, MOD } from './sets.js';

export const DURATION = 1232;
const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const L = (a, b, t) => a.clone().lerp(b, t);
const l = (a, b, t) => a + (b - a) * t;
function camAt(c, pos, look, fov, roll = 0, near = 0.05) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; c.cam.near = near; return c.cam.position.distanceTo(look); }
function whip(c, f, a, b, inn = true, out = true) { let k = 0; if (out && f >= b - 6) k = U.ramp(f, b - 6, b); if (inn && f < a + 6) k = -(1 - U.ramp(f, a, a + 6)); if (!k) return 0; c.cam.rotateY(-k * Math.abs(k) * 0.55); return Math.abs(k) * 1.2; }
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); }
function starAt(c, s, f, f0, pos, size = 0.3, dur = 9) { const k = U.ramp(f, f0, f0 + dur); if (f < f0 || k >= 1) return; s.visible = true; s.position.copy(pos); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.2); s.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, i, f, f0, pos, size, col = '#ff3b2a') { if (f < f0) return; const r = c.rings[i]; const k = ((f - f0) % 24) / 24; r.visible = true; r.material.color.set(col); r.material.emissive.set(col); r.position.copy(pos); r.quaternion.copy(c.cam.quaternion); r.scale.setScalar(size * (1 + k * 0.4) * U.easeOut(U.ramp(f, f0, f0 + 6))); r.material.opacity = 1 - k * 0.7; }
function arrowAt(c, i, f, f0, tip, dir, len, grow = 7) { if (f < f0) return; const a = c.arrows[i]; a.visible = true; const d = dir.clone().normalize(); const k = U.easeOut(U.ramp(f, f0, f0 + grow)); a.quaternion.setFromUnitVectors(v(0, 1, 0), d); a.scale.set(len, len * k, len); a.position.copy(tip).addScaledVector(d, -len * k); }
function puffAt(c, f, f0, pos, n = 6, size = 0.25, i0 = 0) { if (f < f0) return; const k = U.ramp(f, f0, f0 + 18); if (k >= 1) return; for (let i = 0; i < n; i++) { const p = c.puffs[i0 + i]; p.visible = true; const a = i / n * Math.PI * 2; p.position.copy(pos).add(v(Math.cos(a) * size * 2.2 * U.easeOut(k), size * 0.6 + k * size, Math.sin(a) * size * 2.2 * U.easeOut(k))); p.scale.setScalar(size * (1 - k) * (0.8 + (i % 3) * 0.2)); } }
const C = (x, y, z) => CITY.clone().add(v(x, y, z)), H = (x, y, z) => HW.clone().add(v(x, y, z)), F = (x, y, z) => FAC.clone().add(v(x, y, z)), Md = (x, y, z) => MOD.clone().add(v(x, y, z));
const rotY = (p, ry) => p.clone().applyAxisAngle(v(0, 1, 0), ry);
// ---------- the fire wagon rig: wagon + two horses + Arthur (and a crew man) on the seat ----------
function rig(c, f, P, ry, dist, o = {}) { const wg = o.red ? c.wagonRed : c.wagonWood; const gallop = o.gallop ?? 1;
  const ws = o.both ? [c.wagonWood, c.wagonRed] : [wg]; ws.forEach(w => { w.visible = true; w.position.copy(P); w.rotation.y = ry; c.spinWheels(w, dist); });
  if (o.horses !== false) c.horses.forEach((h, i) => { h.visible = true; h.position.copy(P).add(rotY(v(i ? 0.55 : -0.55, 0, 3.7), ry)); h.rotation.y = ry; c.poseHorse(h, f, gallop, i * 0.9); });
  if (o.arthur !== false) stick(c, c.arthur, f, P.clone().add(rotY(v(-0.35, 0, 1.3), ry)), ry, { sit: 1.95, arms: o.arms || [1.0, 1.0], spreadL: -0.1, spreadR: -0.1, mouth: o.mouth || 'grin', lean: o.lean ?? 0.1, b0: 40, ...(o.st || {}) });
  if (o.crew !== false) stick(c, c.crew[0], f, P.clone().add(rotY(v(0.4, 0, 1.3), ry)), ry, { sit: 1.95, arms: [0.3, 0.3], mouth: 'oh', b0: 70, ...(o.cst || {}) });
  return wg; }
// ---------- Model T traffic ----------
function car(c, i, pos, ry, dist, drv = -1, st = {}) { const m = c.cars[i]; m.visible = true; m.position.copy(pos); m.rotation.y = ry; c.spinWheels(m, dist);
  if (drv >= 0) stick(c, c.drivers[drv], f0, pos.clone().add(rotY(v(0.3, 0, 0.0), ry)), ry, { sit: 1.85, arms: [1.1, 1.1], spreadL: -0.1, spreadR: -0.1, b0: 20 + drv * 15, ...st }); return m; }
let f0 = 0;
function traffic(c, f, xc, span = 70, o = {}) { f0 = f; const sp = o.speed ?? 0.09; const lanes = o.lanes ?? [[-3, -1], [3, 1]]; let i = 0; const r = U.rng(5);
  for (const [z, dir] of lanes) { const n = o.n ?? 10; for (let k = 0; k < n && i < c.cars.length; k++) { const jit = r() * 3; let x = k * (span * 2 / n) + jit + dir * sp * f * 30 / 30; x = ((x % (span * 2)) + span * 2) % (span * 2) - span; const P = C(xc + x, 0, z + (r() - 0.5) * 0.4);
    car(c, i, P, dir > 0 ? Math.PI / 2 : -Math.PI / 2, sp * f, (o.drivers ?? []).includes(i) ? (o.drivers.indexOf(i)) : -1, o.dst || {}); i++; } } }
function walkers(c, f, xc, n = 6) { c.peds.forEach((p, i) => { if (i >= n) return; const dir = i % 2 ? 1 : -1; const x = ((i * 13 + dir * f * 0.035) % 60 + 60) % 60 - 30; stick(c, p, f, C(xc + x, 0.18, (i % 2 ? 7.2 : -7.2) + (i % 3) * 0.4), dir > 0 ? Math.PI / 2 : -Math.PI / 2, { walk: 1, ph: i, b0: 10 + i * 13 }); }); }
const K = { trucks: 24, painted: 35, bright: 46, red: 57, meet: 77, arthur: 82, broke: 104, captain: 140, early: 160, n1900: 169, back: 203, horses: 226, wooden: 244, wagons: 256, and: 288, no: 297, siren: 302, laws: 315, flashing: 331, led: 344, lights: 353,
  arthur2: 378, drivers: 392, spot: 415, crew: 430, barreling: 440, crowded: 465, fast: 503, every: 531, black: 574, because: 587, henry: 599, black2: 623, dried: 641, quickest: 655, so: 679, marched: 695, hardware: 719, store: 728, bought: 747, loudest: 757, cheapest: 774, paint: 788, shelf: 809,
  bright2: 832, suddenly: 862, wagon: 874, flare: 911, against: 924, sea: 940, black3: 955, model: 964, even: 995, lime: 1006, actually: 1031, easier: 1043, human: 1064, eyes: 1071, see: 1084, night: 1095, arthurs: 1112, budget: 1120, job: 1138, became: 1146, permanent: 1162, uniform: 1173, firefighting: 1197 };
const FH = C(0, 0, -9);

export const SHOTS = [
  // 1 HOOK: a modern red fire engine barrels straight at a low camera, lights blazing
  { a: 0, b: K.bright, run(c, f) { c.preset('modern'); const t = U.ramp(f, 0, K.bright); const T0 = c.trucks[0]; T0.visible = true; const x = -17 + U.easeOut(t, 1.6) * 9; T0.position.copy(Md(x, 0, -1.8)); T0.rotation.y = Math.PI / 2; c.flashTruck(T0, f); c.rollTruck(T0, x);
    c.trucks[1].visible = true; c.trucks[1].position.copy(Md(-60, 0, 3)); c.trucks[1].rotation.y = -Math.PI / 2; c.flashTruck(c.trucks[1], f + 2, 0);
    const d = camAt(c, Md(-1 - t * 2, 0.6 + t * 0.2, 2.4), Md(x + 4, 2.2, -1.8), 50, 0.04);
    return { set: 'modern', focus: d * 0.8, aperture: 0.25, shadowAt: Md(x, 0, -2), shake: 0.6 }; } },
  // 2 "bright red?": slide along the glossy red flank, sparkles and a question ring
  { a: K.bright, b: K.meet, run(c, f) { c.preset('modern'); const a = K.bright, t = U.ramp(f, a, K.meet); const T0 = c.trucks[0]; T0.visible = true; T0.position.copy(Md(-12 + t * 1.5, 0, -1.8)); T0.rotation.y = Math.PI / 2; c.flashTruck(T0, f); c.rollTruck(T0, t * 1.5);
    starAt(c, c.stars[0], f, K.bright + 2, Md(-12 + t * 1.5 + 1.6, 2.6, -0.5), 0.35); starAt(c, c.stars[1], f, K.red, Md(-12 + t * 1.5 - 1.5, 1.6, -0.5), 0.4); ringAt(c, 0, f, K.red, Md(-12 + t * 1.5 + 2.6, 1.9, -0.55), 0.9);
    const d = camAt(c, Md(-14.5 + t * 4, 1.7, 6.8), Md(-11.5 + t * 3, 1.9, -1.8), 50, -0.03);
    return { set: 'modern', focus: d, aperture: 0.3, shadowAt: Md(-12, 0, -2), mblur: whip(c, f, a, K.meet, false, true) }; } },
  // 3 WHIP to 1900s: Arthur strides out of the volunteer fire house, waves... then shows empty pockets
  { a: K.meet, b: K.captain, run(c, f) { c.preset('street'); const a = K.meet, t = U.ramp(f, a, K.captain); const out = E(f, a + 2, a + 18); const pk = f > K.broke;
    stick(c, c.arthur, f, L(C(-3.2, 0.18, -9.4), C(-2.2, 0.18, -6.8), out), out < 1 ? 0 : 0.2, { walk: out < 1 ? 1 : 0, arms: pk ? [0.2, 0.2] : [0, f > K.arthur + 2 ? 2.7 + Math.sin(f * 0.6) * 0.25 : 0], spreadL: pk ? 0.4 : 0, spreadR: pk ? 0.4 : 0.3, pockets: pk, mouth: pk ? 'worried' : 'grin', brow: pk ? 1 : 0, look: pk ? [0, -0.5] : [0, 0], b0: 30 });
    rig(c, f, C(3.2, 0, -12.2), 0, 0, { gallop: 0, arthur: false, crew: false, horses: false }); walkers(c, f, 0, 4); traffic(c, f, 0, 70, { n: 4 });
    const d = camAt(c, C(2.0 - t * 1.0, 2.2, 1.5 - t * 1.0), C(-1.8, 2.6, -8), 50, 0.02);
    return { set: 'city', focus: d * 0.75, aperture: 0.2, shadowAt: C(0, 0, -6), mblur: whip(c, f, a, K.captain, true, false) }; } },
  // 4 "fire captain in the early 1900s": medium on Arthur saluting under the fire-house sign, crew behind
  { a: K.captain, b: K.back, run(c, f) { c.preset('street'); const a = K.captain, t = U.ramp(f, a, K.back); const sal = E(f, K.early, K.early + 6);
    stick(c, c.arthur, f, C(-1.6, 0.18, -6.6), 0.15, { arms: [0.1, 0.3 + sal * 2.4], spreadR: sal * 0.9, twistR: sal * 0.4, mouth: 'grin', b0: 60 });
    stick(c, c.crew[0], f, C(-4.0, 0.18, -8.0), 0.3, { arms: [0.2, 0.2], mouth: 'smile', b0: 10 }); stick(c, c.crew[1], f, C(1.4, 0.18, -8.2), -0.3, { arms: [0.5, 0.5], spreadL: -0.3, spreadR: -0.3, mouth: 'smile', b0: 80 });
    rig(c, f, C(3.2, 0, -12.2), 0, 0, { gallop: 0, arthur: false, crew: false, horses: false });
    const d = camAt(c, C(-0.6 + t * 0.4, 2.3, 0.6 - t * 1.4), C(-1.2, 2.9, -8), 48);
    return { set: 'city', focus: d * 0.8, aperture: 0.35, shadowAt: C(-1, 0, -7) }; } },
  // 5 "Back then, horses pulled wooden...": tracking alongside the galloping team
  { a: K.back, b: K.wagons, run(c, f) { c.preset('street'); const a = K.back, t = U.ramp(f, a, K.wagons); const X = -30 + (f - a) * 0.22; rig(c, f, C(X, 0, 0), Math.PI / 2, X, { arms: [1.3, 1.3] });
    traffic(c, f, X, 70, { n: 5, lanes: [[-3.4, -1]] }); walkers(c, f, X, 6);
    const d = camAt(c, C(X + 5.5, 2.0, 7.6), C(X + 2.0, 1.8, 0), 48, 0.02);
    return { set: 'city', focus: d, aperture: 0.25, shadowAt: C(X, 0, 0) }; } },
  // 6 close on the bare wooden wagon: planks, spinning wheels
  { a: K.wagons, b: K.no, run(c, f) { c.preset('close'); const a = K.wagons, t = U.ramp(f, a, K.no); const X = -30 + (f - K.back) * 0.22; rig(c, f, C(X, 0, 0), Math.PI / 2, X, { arms: [1.3, 1.3] });
    const d = camAt(c, C(X - 1.6 + t * 1.2, 0.9, 2.6), C(X - 0.6 + t * 0.8, 1.2, 0.6), 42);
    starAt(c, c.stars[0], f, K.wooden + 14, C(X - 0.4, 1.35, 0.8), 0.18);
    return { set: 'city', focus: d, aperture: 0.6, shadowAt: C(X, 0, 0) }; } },
  // 7 "no siren laws or flashing LED lights": modern gear pops up over the wagon and gets crossed out
  { a: K.no, b: K.lights + 2, run(c, f) { c.preset('street'); const a = K.no, t = U.ramp(f, a, K.lights + 2); const P = C(-4, 0, 1); rig(c, f, P, Math.PI / 2, 0, { gallop: 0.05, mouth: 'smile', st: { arms: [0.3, 2.3 + Math.sin(f * 1.2) * 0.3], spreadR: 0.2 } });
    const bh = c.handPos(c.arthur, 1); c.handBell.visible = true; c.handBell.position.copy(bh); c.handBell.rotation.z = Math.sin(f * 1.2) * 0.5;
    const pS = U.pop(f, K.siren, 8), pL = U.pop(f, K.flashing, 8); const S = C(-5.0, 4.0, 1), Lb = C(-2.4, 4.0, 1);
    if (pS > 0) { c.siren.visible = true; c.siren.position.copy(S); c.siren.rotation.y = 0.5; c.siren.scale.setScalar(1.4 * pS); }
    if (pL > 0) { c.lightbar.visible = true; c.lightbar.position.copy(Lb); c.lightbar.rotation.y = 0.2; c.lightbar.scale.setScalar(1.1 * pL); c.lightbar.userData.lights.forEach((l, i) => l.material.emissiveIntensity = ((Math.floor(f / 3) + (i < 3 ? 0 : 1)) % 2) * 2 + 0.2); }
    const x0 = U.pop(f, K.laws - 2, 7), x1 = U.pop(f, K.led + 2, 7); if (x0 > 0) { c.xs[0].visible = true; c.xs[0].position.copy(S).add(v(0, 0, 0.6)); c.xs[0].scale.setScalar(1.3 * x0); c.xs[0].lookAt(c.cam.position); }
    if (x1 > 0) { c.xs[1].visible = true; c.xs[1].position.copy(Lb).add(v(0, 0, 0.6)); c.xs[1].scale.setScalar(1.6 * x1); c.xs[1].lookAt(c.cam.position); }
    walkers(c, f, -4, 4);
    const d = camAt(c, C(-2.8 - t * 0.6, 2.8, 8.0 - t * 0.5), C(-3.6, 3.0, 1), 50);
    if (c.xs[0].visible) c.xs[0].lookAt(c.cam.position); if (c.xs[1].visible) c.xs[1].lookAt(c.cam.position);
    return { set: 'city', focus: d, aperture: 0.25, shadowAt: P }; } },
  // 8 "Arthur needed drivers to spot his crew": behind the wagon, black cars everywhere, drivers looking the other way
  { a: K.lights + 2, b: K.barreling, run(c, f) { c.preset('street'); const a = K.lights + 2, t = U.ramp(f, a, K.barreling); const X = 10 + (f - a) * 0.08; rig(c, f, C(X, 0, 0), Math.PI / 2, X, { gallop: 0.5, mouth: 'worried', st: { arms: [0.3, 2.5 + Math.sin(f * 1.2) * 0.3], brow: 1 } });
    const bh = c.handPos(c.arthur, 1); c.handBell.visible = true; c.handBell.position.copy(bh); c.handBell.rotation.z = Math.sin(f * 1.2) * 0.5;
    traffic(c, f, X + 14, 40, { n: 6, speed: 0.04, drivers: [1, 2, 7, 8], dst: { yaw: Math.sin(f * 0.04) * 0.4, mouth: 'smile' } }); walkers(c, f, X, 6);
    const pk = U.pop(f, K.spot, 8); if (pk > 0) { ringAt(c, 0, f, K.spot, c.cars[7].position.clone().add(v(0, 2.6, 0)), 0.7); }
    const d = camAt(c, C(X - 9 + t * 1.5, 4.6, 1.2), C(X + 8, 1.6, 0.2), 50, 0.02);
    return { set: 'city', focus: d * 0.9, aperture: 0.2, shadowAt: C(X + 4, 0, 0) }; } },
  // 9 "barreling down crowded city streets": low head-on, the team charges at camera between black cars
  { a: K.barreling, b: K.fast, run(c, f) { c.preset('street'); const a = K.barreling, t = U.ramp(f, a, K.fast); const X = 20 + (f - a) * 0.3; rig(c, f, C(X, 0, 0), Math.PI / 2, X, { mouth: 'grin', st: { arms: [1.4, 1.4] } });
    traffic(c, f, X + 10, 50, { n: 7, speed: 0.02 }); walkers(c, f, X + 10, 6);
    const d = camAt(c, C(X + 13 - t * 1.5, 0.9, 0.6), C(X + 3, 2.1, 0), 46, -0.04);
    return { set: 'city', focus: d, aperture: 0.25, shadowAt: C(X + 4, 0, 0), shake: 1.2 }; } },
  // 10 "fast": high angle down the street as the wagon rockets past, motion blur
  { a: K.fast, b: K.every, run(c, f) { c.preset('wide'); const a = K.fast, t = U.ramp(f, a, K.every); const X = 30 + (f - a) * 0.5; rig(c, f, C(X, 0, 0), Math.PI / 2, X, { mouth: 'grin', st: { arms: [1.4, 1.4] } });
    traffic(c, f, X, 60, { n: 7, speed: 0.03 }); walkers(c, f, X, 6);
    const d = camAt(c, C(X - 10, 9, 7.6), C(X + 4, 0.8, 0), 52);
    return { set: 'city', focus: d, aperture: 0.1, shadowAt: C(X, 0, 0), mblur: 0.4 + whip(c, f, a, K.every, false, true) }; } },
  // 11 "Every car on the road was painted black": a long lens along both lanes of identical black cars
  { a: K.every, b: K.henry, run(c, f) { c.preset('street'); const a = K.every, t = U.ramp(f, a, K.henry); traffic(c, f, -40, 60, { n: 11, speed: 0.06, drivers: [0, 1, 11, 12] }); walkers(c, f, -40, 6);
    ringAt(c, 0, f, K.black, c.cars[3].position.clone().add(v(0, 1.4, 0)), 1.6);
    const d = camAt(c, C(-64 + t * 6, 4.5, 6.8), C(-36 + t * 6, 1.0, -1), 34, 0.02);
    return { set: 'city', focus: d, aperture: 0.15, shadowAt: C(-40, 0, 0) }; } },
  // 12 "Henry Ford's black paint dried the quickest": three wet bodies on the line; red and blue still drip, black is done first
  { a: K.henry, b: K.so, run(c, f) { c.preset('factory'); const a = K.henry, t = U.ramp(f, a, K.so); const fu = c.SETS.factory.userData; fu.hands[0].rotation.z = -f * 0.02; fu.hands[1].rotation.z = -f * 0.24;
    c.bodies.forEach((b, i) => { b.visible = true; b.position.copy(F(-2.2 + i * 2.2, 3.8 + Math.sin(f * 0.05 + i) * 0.03, -1)); b.rotation.y = Math.PI / 2 + 0.25; });
    c.drips.forEach((d, i) => { const bi = i < 6 ? 0 : 1; const k = i % 6; const ph = ((f * 0.03 + k * 0.17) % 1); d.visible = true; d.position.copy(F(-2.2 + bi * 2.2 + (k - 2.5) * 0.35, 3.3 - ph * 3.1, -1 + (k % 2 ? 0.4 : -0.4))); });
    starAt(c, c.star, f, K.dried, F(2.2, 4.6, -0.6), 0.6, 12); arrowAt(c, 1, f, K.quickest - 4, F(2.2, 5.2, -1), v(0, -1, 0), 1.2);
    const d = camAt(c, F(0.0 + t * 0.4, 3.2, 10.5 - t * 1.0), F(0, 3.4, -1.5), 50);
    return { set: 'factory', focus: d, aperture: 0.2, shadowAt: F(0, 0, -1), mblur: whip(c, f, a, K.so, true, false) }; } },
  // 13 "So Arthur marched into a hardware store": marching down the sidewalk to the HARDWARE door
  { a: K.so, b: K.bought, run(c, f) { c.preset('street'); const a = K.so, t = U.ramp(f, a, K.bought); const k = U.ramp(f, a, K.store + 6); const P = L(C(30, 0.18, -7.2), C(44.2, 0.18, -8.4), k);
    stick(c, c.arthur, f, P, k < 1 ? Math.PI / 2 - 0.1 : Math.PI, { walk: k < 1 ? 1.6 : 0, arms: [0.5, 0.5], mouth: 'grin', brow: -0.6, b0: 30 });
    traffic(c, f, 40, 60, { n: 5, speed: 0.05 }); walkers(c, f, 40, 4);
    const d = camAt(c, C(31 + t * 8, 2.8, 4.5), C(36 + t * 7, 2.2, -8.5), 50, 0.02);
    return { set: 'city', focus: d * 0.9, aperture: 0.25, shadowAt: C(40, 0, -7) }; } },
  // 14 "bought the loudest, cheapest paint on the shelf": one shouting-red can among the dull ones
  { a: K.bought, b: K.bright2, run(c, f) { c.preset('store'); const a = K.bought, t = U.ramp(f, a, K.bright2); const RS = c.SETS.hardware.userData.redSpot; const grab = E(f, K.paint, K.paint + 8);
    stick(c, c.arthur, f, H(0.95, 0, -2.6), Math.PI - 0.25 * (1 - grab) - E(f, K.shelf - 6, K.shelf + 6) * -2.6, { arms: [0.3, 0.4 + grab * 1.3 + E(f, K.shelf - 6, K.shelf + 6) * 0.6], spreadR: -0.2, mouth: f > K.loudest ? 'grin' : 'oh', eyeScale: f > K.loudest && f < K.paint ? 1.3 : 1, b0: 30 });
    stick(c, c.clerk, f, H(3.4, 0, -0.5), 0.4, { arms: [0.5, 0.5], spreadL: -0.2, spreadR: -0.2, mouth: 'smile', b0: 60 });
    const shake = f > K.loudest && f < K.paint ? Math.sin(f * 2.2) * 0.04 : 0; const CP = grab < 1 ? RS.clone().add(v(shake, 0, 0)) : c.handPos(c.arthur, 1).add(v(0, -0.12, 0)); if (grab > 0 && grab < 1) CP.lerp(c.handPos(c.arthur, 1).add(v(0, -0.12, 0)), grab);
    c.redCan.visible = true; c.redCan.position.copy(CP); c.redCan.rotation.z = shake * 3;
    if (f > K.loudest && f < K.paint) { ringAt(c, 0, f, K.loudest, RS.clone().add(v(0, 0.13, 0.1)), 0.3); } starAt(c, c.stars[0], f, K.cheapest, RS.clone().add(v(0.2, 0.32, 0.1)), 0.18); starAt(c, c.stars[1], f, K.shelf, c.redCan.position.clone().add(v(0, 0.3, 0)), 0.2);
    const d = camAt(c, H(-0.9 + t * 0.3, 2.1, 0.9 - t * 0.4), H(0.55, 1.5, -3.6), 50);
    return { set: 'hardware', focus: d * 0.8, aperture: 0.35, shadowAt: H(0, 0, -3) }; } },
  // 15 "bright red": Arthur sweeps the brush and red floods over the bare wood
  { a: K.bright2, b: K.suddenly, run(c, f) { c.preset('close'); const a = K.bright2, t = U.ramp(f, a, K.suddenly); const P = C(3.2, 0, -7.2); const k = U.smooth(U.ramp(f, a, K.suddenly - 4));
    rig(c, f, P, Math.PI / 2, 0, { both: true, horses: false, arthur: false, crew: false }); c.paintPlane.normal.set(-1, 0, 0); c.paintPlane.constant = P.x - 1.9 + k * 3.9;
    stick(c, c.arthur, f, C(P.x - 1.6 + k * 3.4, 0.18, -5.4), Math.PI, { arms: [0.2, 1.2 + Math.sin(f * 0.8) * 0.5], mouth: 'grin', b0: 30 }); const hp = c.handPos(c.arthur, 1); c.brush.visible = true; c.brush.position.copy(hp); c.brush.rotation.x = -0.6;
    c.redCan.visible = true; c.redCan.position.copy(C(P.x - 1.2, 0.18, -5.0)); starAt(c, c.stars[0], f, K.bright2 + 4, C(P.x - 0.5, 1.6, -6.4), 0.25); starAt(c, c.stars[1], f, K.bright2 + 16, C(P.x + 1.0, 1.3, -6.4), 0.25);
    const d = camAt(c, C(P.x + 0.4, 2.0, -0.8), C(P.x, 1.3, -6.8), 46);
    return { set: 'city', focus: d, aperture: 0.4, shadowAt: P }; } },
  // 16 "Suddenly, his wagon stood out like a flare": the red wagon blazes through the black traffic
  { a: K.suddenly, b: K.against, run(c, f) { c.preset('street'); const a = K.suddenly, t = U.ramp(f, a, K.against); const X = -20 + (f - a) * 0.25; rig(c, f, C(X, 0, 0), Math.PI / 2, X, { red: true, mouth: 'grin', st: { arms: [1.3, 1.3] } });
    traffic(c, f, X, 60, { n: 7, speed: 0.04, drivers: [2, 9], dst: { yaw: -1.2, eyeScale: 1.3, mouth: 'oh' } }); walkers(c, f, X, 6);
    const fl = U.ramp(f, K.flare - 3, K.flare + 6); if (fl > 0) { c.glow.visible = true; c.glow.position.copy(C(X, 1.4, 0)); c.glow.scale.set(2.4 + Math.sin(f * 0.5) * 0.2, 1.7, 3.4).multiplyScalar(fl); }
    const d = camAt(c, C(X + 3, 2.4, 7.2 - t * 0.5), C(X + 0.5, 1.6, 0), 50, 0.02);
    return { set: 'city', focus: d, aperture: 0.25, shadowAt: C(X, 0, 0), flash: f >= K.flare && f < K.flare + 3 ? 0.25 : 0 }; } },
  // 17 "against a sea of black Model Ts": straight down from above, one red spark among the black
  { a: K.against, b: K.even, run(c, f) { c.preset('wide'); const a = K.against, t = U.ramp(f, a, K.even); const X = -2 + (f - a) * 0.12; rig(c, f, C(X, 0, 0), Math.PI / 2, X, { red: true, st: { arms: [1.3, 1.3] } });
    traffic(c, f, X, 34, { n: 11, speed: 0.03 }); walkers(c, f, X, 6); c.glow.visible = true; c.glow.position.copy(C(X, 1.4, 0)); c.glow.scale.set(2.6, 1.6, 3.6);
    ringAt(c, 0, f, K.sea, C(X, 2.5, 0), 3.2, '#ffd23a');
    const h = 26 + t * 14; c.cam.up.set(0, 0, -1); c.cam.position.copy(C(X, h, 0.5)); c.cam.lookAt(C(X, 0, 0)); c.cam.fov = 50; c.cam.near = 0.05;
    return { set: 'city', focus: h, aperture: 0.05, shadowAt: C(X, 0, 0), mblur: whip(c, f, a, K.even, false, true) }; } },
  // 18 NIGHT: "Even though lime-yellow is actually easier...": red and lime engines side by side under a street light
  { a: K.even, b: K.human, run(c, f) { c.preset('night'); const a = K.even, t = U.ramp(f, a, K.human); const R = c.trucks[0], Y = c.trucks[3];
    R.visible = true; R.position.copy(Md(-5.6, 0, -8)); R.rotation.y = 0.05; Y.visible = true; Y.position.copy(Md(-2.4, 0, -8)); Y.rotation.y = -0.05; c.flashTruck(R, f, 0); c.flashTruck(Y, f, 0);
    const lit = E(f, K.lime, K.lime + 6); Y.traverse(o => { if (o.isMesh && o.material.color && o.material.color.getHexString() === 'c8f028') o.material.emissiveIntensity = 0.15 + lit * 0.5; });
    ringAt(c, 0, f, K.lime + 2, Md(-2.4, 2.0, -3.4), 1.9, '#d8ff40'); starAt(c, c.stars[0], f, K.easier, Md(-1.4, 3.6, -3.4), 0.5);
    const d = camAt(c, Md(-4.0, 2.4, 9.5 - t * 1.2), Md(-4, 2.2, -6), 50);
    return { set: 'modern', focus: d, aperture: 0.2, shadowAt: Md(-4, 0, -2), sat: 1.15 }; } },
  // 19 "human eyes to see at night": a passer-by's eyes go wide at the lime engine; the red one fades into the dark
  { a: K.human, b: K.arthurs, run(c, f) { c.preset('night'); const a = K.human, t = U.ramp(f, a, K.arthurs); const R = c.trucks[0], Y = c.trucks[3];
    R.visible = true; R.position.copy(Md(-5.6, 0, -8)); R.rotation.y = 0.05; Y.visible = true; Y.position.copy(Md(-2.4, 0, -8)); Y.rotation.y = -0.05; Y.traverse(o => { if (o.isMesh && o.material.color && o.material.color.getHexString() === 'c8f028') o.material.emissiveIntensity = 0.65; });
    const look = f < K.see ? 0 : 1; stick(c, c.peds[3], f, Md(-7.5, 0.2, 7.0), 0.3, { yaw: -0.2 - E(f, K.eyes, K.eyes + 8) * 0.25, look: [-0.8, 0], arms: [0.3, 0.3], eyeScale: 1 + E(f, K.eyes, K.eyes + 6) * 0.45, mouth: 'oh', brow: -0.3, b0: 999 });
    ringAt(c, 0, f, K.eyes, c.peds[3].position.clone().add(v(0, 2.05, 0)), 0.4, '#d8ff40');
    const d = camAt(c, Md(-8.0, 2.4, 10.6), Md(-3.2, 1.8, -6), 50);
    return { set: 'modern', focus: 5.5, aperture: 0.35, shadowAt: Md(-3, 0, 3), mblur: whip(c, f, a, K.arthurs, false, true) }; } },
  // 20 "Arthur's budget paint job became the...": back in daylight, Arthur beams beside his red wagon
  { a: K.arthurs, b: K.permanent, run(c, f) { c.preset('street'); const a = K.arthurs, t = U.ramp(f, a, K.permanent); const P = C(3.2, 0, -5.8);
    rig(c, f, P, Math.PI / 2, 0, { red: true, gallop: 0.05, arthur: false, crew: false }); stick(c, c.arthur, f, C(0.2, 0.18, -3.4), 0.3, { arms: [0.2, 2.6], spreadR: 0.2, mouth: 'grin', hop: Math.abs(Math.sin(f * 0.25)) * 0.06, b0: 20 });
    c.redCan.visible = true; c.redCan.position.copy(C(1.0, 0.18, -3.0)); stick(c, c.crew[0], f, C(-1.6, 0.18, -5.6), 0.6, { arms: [2.6, 2.6], spreadL: 0.6, spreadR: 0.6, mouth: 'grin', b0: 50 }); stick(c, c.crew[1], f, C(5.4, 0.18, -3.8), -0.6, { arms: [2.5, 2.5], spreadL: 0.6, spreadR: 0.6, mouth: 'grin', b0: 10 });
    starAt(c, c.stars[0], f, K.budget, C(1.0, 0.9, -2.8), 0.35); starAt(c, c.stars[1], f, K.job, C(3.2, 2.6, -5.2), 0.5);
    const d = camAt(c, C(1.6 + t * 0.4, 2.4, 7.6 - t * 1.6), C(1.8, 1.6, -4.4), 58);
    return { set: 'city', focus: d * 0.9, aperture: 0.3, shadowAt: C(1, 0, -5), mblur: whip(c, f, a, K.permanent, true, true) }; } },
  // 21 "permanent uniform of firefighting": today's red engines lined up, Arthur's red wagon out front, everyone salutes; crane up
  { a: K.permanent, b: DURATION, run(c, f) { c.preset('modern'); const a = K.permanent, t = U.ramp(f, a, DURATION); [0, 1, 2].forEach(i => { const T = c.trucks[i]; T.visible = true; T.position.copy(Md(-9 + i * 9, 0.2, -16.5)); T.rotation.y = 0; c.flashTruck(T, f + i * 2); });
    rig(c, f, Md(0, 0, -6), Math.PI / 2, 0, { red: true, gallop: 0.05, arthur: false, crew: false });
    const sal = E(f, K.uniform, K.uniform + 6); stick(c, c.arthur, f, Md(-3.6, 0, -3.6), 0.2, { arms: [0.1, 0.3 + sal * 2.4], spreadR: sal * 0.9, twistR: sal * 0.4, mouth: 'grin', b0: 30 });
    c.pros.forEach((p, i) => stick(c, p, f, Md(-6.5 + i * 1.5 + (i > 0 ? 5 : 0), 0.2, -9.5), 0, { arms: [0.1, 0.3 + E(f, K.uniform + 3 + i * 2, K.uniform + 9 + i * 2) * 2.4], spreadR: 0.9 * sal, twistR: 0.4 * sal, mouth: 'smile', b0: i * 30 }));
    const k = U.smoother(U.ramp(f, a, DURATION)); const d = camAt(c, Md(-2 + k * 2, 2.2 + k * 8, 5.5 + k * 9), Md(0, 2.0 + k * 0.5, -8), 50);
    return { set: 'modern', focus: d * 0.9, aperture: 0.25 * (1 - k) + 0.05, shadowAt: Md(0, 0, -8), fade: U.ramp(f, DURATION - 8, DURATION) }; } },
];
