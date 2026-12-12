import * as THREE from 'three';
import * as U from './util.js';
import { STREET, ROOM, CHIP } from './sets.js';
import { K, DUR } from './k.js';

export const DURATION = DUR;
const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const l = (a, b, t) => a + (b - a) * t;
const A = (o, x, y, z) => o.clone().add(v(x, y, z));
const P = (x, y, z) => A(STREET, x, y, z), R = (x, y, z) => A(ROOM, x, y, z);
function camAt(c, pos, look, fov, roll = 0, near = 0.05) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; c.cam.near = near; return c.cam.position.distanceTo(look); }
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); }
function starAt(c, s, f, f0, pos, size = 0.3, dur = 9) { const k = U.ramp(f, f0, f0 + dur); if (f < f0 || k >= 1) return; s.visible = true; s.position.copy(pos); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.2); s.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, i, f, f0, pos, size, col = '#ff3b2a', f1 = 1e9) { if (f < f0 || f >= f1) return; const r = c.rings[i]; const k = ((f - f0) % 24) / 24; r.visible = true; r.material.color.set(col); r.material.emissive.set(col); r.position.copy(pos); r.quaternion.copy(c.cam.quaternion); r.scale.setScalar(size * (1 + k * 0.4) * U.easeOut(U.ramp(f, f0, f0 + 6))); r.material.opacity = 1 - k * 0.7; }
function arrowAt(c, i, f, f0, tip, dir, len, grow = 7) { if (f < f0) return; const a = c.arrows[i]; a.visible = true; const d = dir.clone().normalize(); const k = U.easeOut(U.ramp(f, f0, f0 + grow)); a.quaternion.setFromUnitVectors(v(0, 1, 0), d); a.scale.set(len, len * k, len); a.position.copy(tip).addScaledVector(d, -len * k); }
function puffAt(c, f, f0, pos, n = 6, size = 0.25, i0 = 0, life = 18) { if (f < f0) return; const k = U.ramp(f, f0, f0 + life); if (k >= 1) return; for (let i = 0; i < n; i++) { const p = c.puffs[i0 + i]; p.visible = true; const a = i / n * Math.PI * 2; p.position.copy(pos).add(v(Math.cos(a) * size * 2.2 * U.easeOut(k), size * 0.6 + k * size * 3, Math.sin(a) * size * 2.2 * U.easeOut(k))); p.scale.setScalar(size * (1 - k) * (0.8 + (i % 3) * 0.2)); } }
function sparkle(c, f, center, rad, n = 6, i0 = 0, size = 0.18) { for (let i = 0; i < n; i++) { const s = c.sparkles[i0 + i]; const ph = (f * 0.07 + i * 0.37) % 1; s.visible = true; const a = i * 2.4 + f * 0.02; s.position.copy(center).add(v(Math.cos(a) * rad, Math.sin(a * 1.3) * rad * 0.6, Math.sin(a) * rad * 0.3)); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.1 + i); s.scale.setScalar(size * Math.sin(ph * Math.PI)); } }

function snowAt(c, f, center) { const s = c.snow; s.visible = true; s.position.copy(center); s.userData.layers.forEach((L, i) => { const sp = 0.035 + i * 0.012; L.position.set(Math.sin(f * 0.03 + i * 2) * 0.25, -((f * sp + i * 2.7) % 8), 0); }); }
// ---------- vehicles ----------
const LANE = 2.1;
function placeBus(c, b, x, z, dir) { b.visible = true; b.position.set(STREET.x + x, 0, STREET.z + z); b.rotation.y = dir > 0 ? Math.PI / 2 : -Math.PI / 2; c.rollWheels(b, x * dir); return b; }
const busFront = (x, z, dir, y = 1.6) => P(x + dir * 5.5, y, z);
function placeCar(c, car, x, z, dir) { car.visible = true; car.position.set(STREET.x + x, 0, STREET.z + z); car.rotation.y = dir > 0 ? Math.PI / 2 : -Math.PI / 2; c.rollWheels(car, x * dir); return car; }
function seatOf(car) { car.updateMatrixWorld(true); const S = car.userData.S; return car.localToWorld(v(0.38 * S, 0, -0.42 * S)); }
function driveIn(c, p, car, f, st = {}) { const s = seatOf(car); stick(c, p, f, s, car.rotation.y, { sit: 0.95, s: 0.8, arms: [1.0, 1.0], spreadL: -0.25, spreadR: -0.25, ...st }); return s.clone().add(v(0, 0.8 * (0.95 + 1.22), 0)); }
// a stream of cars along a lane: returns nothing; cars[i0..i0+n)
function traffic(c, f, f0, idx, z, dir, speed, gap, x0) { idx.forEach((ci, k) => { const x = x0 + dir * ((f - f0) * speed - k * gap); placeCar(c, c.cars[ci], x, z, dir); }); }

// ---------- people ----------
const MAYA = P(0.5, 0.16, 5.4), MRY = Math.PI; // at the bus stop, facing the road
function maya(c, f, pos = MAYA, ry = MRY, st = {}) { stick(c, c.maya, f, pos, ry, { b0: 17, arms: [0.25, 0.25], spreadL: 0.05, spreadR: 0.05, ...st });
  const fw = v(Math.sin(ry), 0, Math.cos(ry)); const bp = c.backpack; bp.visible = true; bp.position.copy(pos).add(v(0, 0.8 * 1.15, 0)).addScaledVector(fw, -0.8 * 0.27); bp.rotation.y = ry; bp.scale.setScalar(0.62);
  return pos.clone().add(v(0, 0.8 * 2.02, 0)); } // head centre
const mouthOf = (head, ry, k = 0.32) => head.clone().add(v(Math.sin(ry) * k, -0.12, Math.cos(ry) * k));
function breath(c, f, head, ry, f0, i0 = 0) { const per = 34; const k = (f - f0) % per; if (f < f0) return; puffAt(c, f, f - k, mouthOf(head, ry).add(v(Math.sin(ry) * 0.12, 0, Math.cos(ry) * 0.12)), 4, 0.07, i0, 22); }
function kidsAtStop(c, f, at = [[-1.7, 5.7], [2.0, 5.9]]) { stick(c, c.kids[0], f, P(at[0][0], 0.16, at[0][1]), Math.PI + 0.3, { b0: 40, arms: [0.2, 0.2], yaw: 0.2 }); stick(c, c.kids[1], f, P(at[1][0], 0.16, at[1][1]), Math.PI - 0.4, { b0: 70, arms: [0.3, 0.2], yaw: -0.3, mouth: 'grin' }); }
// 1939 room seats
const SEATS = [[-3, -0.95, 0], [-1.5, -0.95, 0], [0, -0.95, 0], [1.5, -0.95, 0], [3, -0.95, 0], [-2.2, 2.15, Math.PI], [0, 2.15, Math.PI], [2.2, 2.15, Math.PI]];
function experts(c, f, mood = () => ({})) { SEATS.forEach(([x, z, ry], i) => stick(c, c.experts[i], f, R(x, 0, z + (ry ? -0.05 : 0.05)), ry, { sit: 0.68, arms: [0.95, 0.95], spreadL: -0.2, spreadR: -0.2, b0: i * 13, yaw: Math.sin(i * 1.9) * 0.25, ...mood(i) })); }
function chipsIn(c, f, f0, per = 0.55) { c.room.userData.chips.forEach((ch, i) => ch.scale.setScalar(f0 == null ? 1 : Math.min(1, U.pop(f, f0 + i * per, 7)) + 1e-4)); }
const ROOMLOOK = { set: 'room', tint: '#ffe2b8', sat: 0.82 };

export const SHOTS = [
  // 1 HOOK "Why are school buses always yellow?": low on the road, the bus pushes out of the fog toward us, amber lights blinking
  { a: 0, b: K.maya, run(c, f) { c.preset('foggy'); const a = 0, t = U.ramp(f, a, K.maya); const x = -12.5 + 3.3 * U.easeOut(t, 1.6); const b = placeBus(c, c.bus, x, LANE, 1); b.userData.body.emissiveIntensity = 0.32; b.userData.head.emissiveIntensity = 3.2; c.busLights(c.bus, f, true, 'amber');
    maya(c, f, MAYA, MRY - 0.9, { yaw: -0.4 }); sparkle(c, f, busFront(x, LANE, 1, 0.95), 1.4, 6, 0, 0.17); snowAt(c, f, P(0, 0, 3));
    const rum = Math.sin(f * 2.1) * 0.006 + Math.sin(f * 3.7) * 0.004; const cp = P(4.4 - t * 0.6, 0.62 + t * 0.12 + rum, 4.1);
    camAt(c, cp, P(x + 4.2, 1.75, LANE - 0.1), 42); return { set: 'street', focus: cp.distanceTo(busFront(x, LANE, 1)), aperture: 0.2, shadowAt: P(x, 0, LANE) }; } },
  // 2 "Maya waits at her bus stop on a foggy winter morning": medium-wide from the road, breath puffs
  { a: K.maya, b: K.every, run(c, f) { c.preset('morning'); const a = K.maya, t = U.ramp(f, a, K.every); const shiver = Math.sin(f * 1.3) * 0.012 * E(f, K.winter, K.winter + 6);
    const hd = maya(c, f, MAYA, MRY, { sway: shiver, arms: [0.35, 0.35], spreadL: -0.25, spreadR: -0.25, look: [0, 0.1], mouth: f > K.winter ? 'oh' : 'smile' }); breath(c, f, hd, MRY, a + 6); kidsAtStop(c, f, [[0.0, 6.55], [-4.5, 6.4]]); snowAt(c, f, P(0.5, 0, 4));
    const d = camAt(c, P(-3.3 + t * 0.5, 1.6, 0.9 + t * 0.3), P(0.4, 1.45, 6.0), 44); return { set: 'street', focus: d, aperture: 0.3, shadowAt: MAYA }; } },
  // 3 "Every car rolling past is grey and blurry": over Maya's shoulder, grey cars smear past
  { a: K.every, b: K.but, run(c, f) { c.preset('morning'); const a = K.every, t = U.ramp(f, a, K.but); const hd = maya(c, f, MAYA, MRY + 0.5 - t * 0.6, { yaw: -0.3 + t * 0.6, mouth: 'smile' }); breath(c, f, hd, MRY, a + 10);
    traffic(c, f, a, [0, 1, 3], LANE, 1, 0.6, 14, -18); snowAt(c, f, P(1, 0, 6)); traffic(c, f, a, [2, 4], -LANE, -1, 0.5, 18, 16);
    const d = camAt(c, P(3.0, 1.75, 9.4), P(-2.5, 1.0, 2.1), 42); return { set: 'street', focus: P(3.0, 1.75, 9.4).distanceTo(hd), aperture: 0.5, shadowAt: P(0, 0, 3), mblur: 0.5 }; } },
  // 4 "but one shape glows through the fog": tele down the road, the yellow bus appears, ring + sparkles
  { a: K.but, b: K.at2, run(c, f) { c.preset('foggy'); const a = K.but, t = U.ramp(f, a, K.at2); const x = -19 + 4.5 * t; placeBus(c, c.bus, x, LANE, 1).userData.body.emissiveIntensity = 0.55; c.busLights(c.bus, f, true, 'amber');
    traffic(c, f, a, [1], -LANE, -1, 0.5, 0, -10); sparkle(c, f, busFront(x, LANE, 1, 1.3), 2.2, 8, 0, 0.26);
    const d = camAt(c, P(3.2, 1.5, 4.7), busFront(x, LANE, 1, 1.85), 30); return { set: 'street', focus: d, aperture: 0.18, shadowAt: P(x, 0, LANE) }; } },
  // 5 "At first, she thinks yellow is just a happy color for kids": close on Maya, thought bubble with a smiling sun
  { a: K.at2, b: K.then, run(c, f) { c.preset('morning'); const a = K.at2, t = U.ramp(f, a, K.then); const happy = E(f, K.happy, K.happy + 6);
    const hd = maya(c, f, MAYA, MRY, { mouth: happy > 0.5 ? 'grin' : 'smile', tilt: -0.1 * happy, roll: 0.12 * happy, look: [0.4, 0.5] }); breath(c, f, hd, MRY, a + 14); kidsAtStop(c, f, [[-3.6, 6.3], [5.6, 6.4]]);
    const bk = U.pop(f, K.thinks, 8); if (bk > 0) { const b = c.bubble; b.visible = true; b.position.copy(hd).add(v(0.62, 0.86, -0.2)); b.quaternion.copy(c.cam.quaternion); b.scale.set(-0.47 * bk, 0.47 * bk, 0.47 * bk);
      const s = c.thinkSun; s.visible = true; s.position.copy(b.position).add(v(0, 0.02, 0)).addScaledVector(v(0, 0, -1).applyQuaternion(c.cam.quaternion), -0.08); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.03); s.scale.setScalar(0.4 * U.pop(f, K.yellow2, 8)); }
    starAt(c, c.stars[0], f, K.kids, hd.clone().add(v(0.5, 0.45, -0.2)), 0.18);
    const d = camAt(c, P(-2.8 + t * 0.15, 1.75, 1.5 + t * 0.2), hd.clone().add(v(0.3, 0.5, 0.25)), 48); return { set: 'street', focus: d, aperture: 0.35, shadowAt: MAYA }; } },
  // 6 "Then she learns it was picked in a single meeting": eyes pop, the bubble now holds one yellow paint chip
  { a: K.then, b: K.in2, run(c, f) { c.preset('morning'); const a = K.then, t = U.ramp(f, a, K.in2); const sh = E(f, K.learns, K.learns + 5);
    const hd = maya(c, f, MAYA, MRY, { mouth: sh > 0.5 ? 'oh' : 'smile', eyeScale: 1 + 0.35 * sh, brow: 0.4 * sh, look: [0.3, 0.4], hop: 0.05 * U.kick(f, K.learns, 6) }); breath(c, f, hd, MRY, a + 20);
    const b = c.bubble; b.visible = true; b.position.copy(hd).add(v(0.62, 0.86, -0.2)); b.quaternion.copy(c.cam.quaternion); { const bs = 0.55 * (1 + 0.08 * U.kick(f, K.picked, 6)); b.scale.set(-bs, bs, bs); }
    const ch = c.pinChip; ch.visible = true; ch.position.copy(b.position).addScaledVector(v(0, 0, 1).applyQuaternion(c.cam.quaternion), 0.08); ch.quaternion.copy(c.cam.quaternion); ch.rotateZ(0.08 * Math.sin(f * 0.2)); ch.scale.setScalar(0.9 * U.pop(f, K.picked, 8) * (1 + 0.1 * U.kick(f, K.single, 6)));
    starAt(c, c.stars[0], f, K.picked + 3, b.position.clone().add(v(0.5, 0.35, 0)), 0.2); starAt(c, c.stars[1], f, K.single, b.position.clone().add(v(-0.5, -0.2, 0)), 0.16);
    const d = camAt(c, P(-2.65 + t * 0.15, 1.75, 1.7 + t * 0.2), hd.clone().add(v(0.3, 0.52, 0.25)), 48); return { set: 'street', focus: d, aperture: 0.35, shadowAt: MAYA }; } },
  // 7 "In 1939, a professor named Frank Cyr gathered experts in New York": sepia meeting room, wide dolly
  { a: K.in2, b: K.and2, run(c, f) { c.preset('room'); const a = K.in2, t = U.ramp(f, a, K.and2); chipsIn(c, f, 1e9);
    experts(c, f, i => ({ mouth: (Math.floor(f / 9) + i) % 5 === 0 ? 'oh' : 'smile', yaw: -0.5 + (i % 3) * 0.25 }));
    const talk = Math.floor(f / 5) % 2; stick(c, c.cyr, f, R(-4.5, 0, -3.3), 0.6, { b0: 5, arms: [0.3, 0.9 + 0.3 * Math.sin(f * 0.2)], spreadR: 0.3, mouth: talk ? 'oh' : 'smile', yaw: -0.2 });
    starAt(c, c.stars[0], f, K.n1939, R(4.35, 3.0, -4.7), 0.55); ringAt(c, 0, f, K.frank, R(-4.5, 2.05, -3.3), 0.75, '#ffd23a', K.gathered + 4); starAt(c, c.stars[1], f, K.experts, R(0, 2.6, -0.5), 0.35); starAt(c, c.stars[2], f, K.york, R(-7.8, 3.4, 1.5), 0.4);
    if (f >= K.frank) { const u = U.ramp(f, K.frank, K.and2); const d = camAt(c, R(-3.2 - u * 0.3, 3.0, -0.4 - u * 0.4), R(-4.6, 1.75, -3.6), 60); return { ...ROOMLOOK, focus: d, aperture: 0.2, shadowAt: R(-3, 0, -2) }; }
    const d = camAt(c, R(-0.2, 4.4 - t * 0.3, 12.5), R(-0.2, 2.0, -1.5), 62); return { ...ROOMLOOK, focus: d, aperture: 0.15, shadowAt: R(0, 0, 0) }; } },
  // 8 "and pinned fifty paint colors on the wall": the board fills chip by chip, Cyr pinning
  { a: K.and2, b: K.they, run(c, f) { c.preset('room'); const a = K.and2, t = U.ramp(f, a, K.they); chipsIn(c, f, K.pinned - 4, 0.62);
    const reach = 0.5 + 0.5 * Math.abs(Math.sin(f * 0.25)); stick(c, c.cyr, f, R(-4.25, 0, -4.2), Math.PI / 2 - 0.5, { b0: 9, arms: [0.3, 1.6 + reach * 0.5], mouth: 'grin', yaw: -0.4 });
    starAt(c, c.stars[0], f, K.fifty, R(0, 4.6, -4.7), 0.45); starAt(c, c.stars[1], f, K.wall, R(3.3, 1.6, -4.7), 0.35);
    const d = camAt(c, R(-1.4, 3.0, 0.6 - t * 0.6), R(-1.4, 3.05, -4.9), 50); return { ...ROOMLOOK, focus: d, aperture: 0.12, shadowAt: R(0, 0, -3) }; } },
  // 9 "They chose one shade of yellow-orange for every bus in America": pointer on the yellow-orange chip, experts cheer
  { a: K.they, b: K.your, run(c, f) { c.preset('room'); const a = K.they, t = U.ramp(f, a, K.your); chipsIn(c, f, null); const [cx, cy] = CHIP(27); const chip = c.room.userData.chips[27];
    const glow = E(f, K.shade, K.shade + 8); chip.scale.setScalar(1 + 0.35 * glow + 0.08 * Math.sin(f * 0.3) * glow); chip.material.emissiveIntensity = 0.08 + 0.7 * glow;
    const cheer = E(f, K.america - 4, K.america + 4); experts(c, f, i => ({ arms: cheer > 0 ? [l(0.95, 2.6, cheer), l(0.95, 2.6, cheer)] : [0.95, 0.95], mouth: cheer > 0.5 ? 'grin' : 'smile', hop: cheer * 0.06 * Math.abs(Math.sin(f * 0.5 + i)), yaw: l(-0.3 + (i % 3) * 0.2, 0, cheer) }));
    const raise = E(f, a, a + 8); if (f < K.every2) { c.experts[2].visible = false; c.experts[3].visible = false; } const cyrAt = f >= K.every2 ? R(3.0, 0, -3.9) : R(0.95, 0, -4.0), cyrRy = f >= K.every2 ? -Math.PI / 2 + 0.55 : 0.45; stick(c, c.cyr, f, cyrAt, cyrRy, { b0: 3, arms: [l(0.3, 1.9, raise), 0.3], mouth: 'grin', yaw: f >= K.every2 ? 0.35 : -0.3 });
    if (raise > 0) { const P_ = c.pointer; P_.visible = true; const h = c.handPos(c.cyr, 0), tg = R(cx + 0.18, cy - 0.12, -4.84); const dd = tg.clone().sub(h); const L = dd.length(); P_.position.copy(h); P_.quaternion.setFromUnitVectors(v(0, 1, 0), dd.normalize()); P_.scale.set(1, L * U.easeOut(raise), 1); }
    ringAt(c, 0, f, K.shade, R(cx, cy, -4.45), 0.55, '#ffb400'); [0, 1, 2, 3].forEach(i => starAt(c, c.stars[i], f, K.america + i * 3, R(-3 + i * 2, 3.2 + (i % 2) * 0.4, -0.6), 0.3));
    if (f >= K.every2) { const u = U.ramp(f, K.every2, K.your); const d = camAt(c, R(-0.1, 4.3 - u * 0.2, 12.5), R(0.1, 1.9, -1.5), 62); return { ...ROOMLOOK, focus: d, aperture: 0.15, shadowAt: R(0, 0, 0) }; }
    const cp = R(0.75, 4.45, 0.75 - t * 0.4); camAt(c, cp, R(1.35, 1.85, -4.9), 48); return { ...ROOMLOOK, focus: cp.distanceTo(R(cx, cy, -4.9)), aperture: 0.2, shadowAt: R(1, 0, -2) }; } },
  // 10 "Your eyes spot yellow out of the corner of your eye faster than any other color, even red": driver's glance snaps to the bus
  { a: K.your, b: K.it2, run(c, f) { c.preset('clear'); const a = K.your, t = U.ramp(f, a, K.it2); const car = c.openCars[0]; const cx = 6 - 3 * t; placeCar(c, car, cx, -LANE, -1);
    const bx0 = -16 + (f - a) * 0.42, bx = f >= K.faster ? 22.5 + (f - K.faster) * 0.02 : bx0; placeBus(c, c.bus, bx, LANE, 1); const rx = bx0 - 26; placeCar(c, c.cars[5], rx, LANE, 1);
    const g0 = E(f, K.corner - 6, K.corner + 2), g1 = 1 - E(f, K.even - 2, K.even + 6); const gl = g0 * g1;
    const hd = driveIn(c, c.driver, car, f, { look: [gl * 1.2, 0.1], yaw: gl * 0.45, eyeScale: 1 + 0.25 * U.kick(f, K.spot, 8), mouth: gl > 0.5 ? 'oh' : 'smile', b0: 50 });
    if (false && gl > 0.02) { const eye = hd.clone().add(v(-0.3, 0.04, 0)); const tgt = c.bus.position.clone().add(v(0, 2.0, 0)); const dd = tgt.clone().sub(eye); const L = dd.length(); const gm = c.glance; gm.visible = true; gm.quaternion.setFromUnitVectors(v(0, -1, 0), dd.clone().normalize()); gm.position.copy(eye).addScaledVector(dd.normalize(), L * 0.5 * gl); gm.scale.set(1.6 * gl, L * gl, 1.6 * gl); }
    starAt(c, c.stars[0], f, K.spot, c.bus.position.clone().add(v(2, 3.6, 0)), 0.5); starAt(c, c.stars[1], f, K.faster, hd.clone().add(v(0, 0.55, 0.3)), 0.22);
    if (f >= K.faster) { const u = U.ramp(f, K.faster, K.it2); const d = camAt(c, P(cx - 6.5 + u * 0.8, 2.4, -LANE - 2.6), P(cx + 7, 1.6, 0.3), 44); return { set: 'street', focus: d, aperture: 0.15, shadowAt: P(cx, 0, 0) }; }
    const d = camAt(c, P(cx - 4.6, 1.95, -LANE + 0.75), hd.clone().add(v(0, 0, 0.35)), 44); return { set: 'street', focus: d, aperture: 0.3, shadowAt: P(cx, 0, 0) }; } },
  // 11 "It stays bright at dawn": wide side-on, orange sky, the bus glides along
  { a: K.it2, b: K.dusk - 6, run(c, f) { c.preset('dawn'); const a = K.it2, t = U.ramp(f, a, K.dusk - 6); const x = -12 + (f - a) * 0.3; placeBus(c, c.bus, x, LANE, 1);
    const d = camAt(c, P(x + 15, 1.5, LANE - 4.6), P(x + 2.4, 1.7, LANE), 40); return { set: 'street', focus: d, aperture: 0.2, shadowAt: P(x, 0, LANE), tint: '#fff0e0' }; } },
  // 12 "at dusk": purple sky, headlights, front three-quarter
  { a: K.dusk - 6, b: K.fog2 - 4, run(c, f) { c.preset('dusk'); const a = K.dusk - 6, t = U.ramp(f, a, K.fog2 - 4); const x = 4 - (f - a) * 0.28; placeBus(c, c.bus, x, -LANE, -1); c.busLights(c.bus, f, true, 'amber');
    const d = camAt(c, P(x - 13, 1.3, -3.5), busFront(x, -LANE, -1, 1.7), 46); return { set: 'street', focus: d, aperture: 0.25, shadowAt: P(x, 0, -LANE) }; } },
  // 13 "and in fog": thick fog, the bus is the only thing you can see
  { a: K.fog2 - 4, b: K.black, run(c, f) { c.preset('thick'); const a = K.fog2 - 4, t = U.ramp(f, a, K.black); const x = -24 + (f - a) * 0.3; placeBus(c, c.bus, x, LANE, 1).userData.body.emissiveIntensity = 0.5; c.busLights(c.bus, f, true, 'amber'); traffic(c, f, a, [0, 2], -LANE, -1, 0.3, 9, -4);
    const d = camAt(c, P(9, 1.5, 3.8), busFront(x, LANE, 1, 1.8), 34); return { set: 'street', focus: d, aperture: 0.15, shadowAt: P(x, 0, LANE) }; } },
  // 14 "and black letters on it are easy to read": close on the SCHOOL BUS board, arrows pop
  { a: K.black, b: K.so, run(c, f) { c.preset('clear'); const a = K.black, t = U.ramp(f, a, K.so); placeBus(c, c.bus, -4, LANE, 1); const sb = P(-0.55, 3.12, LANE);
    arrowAt(c, 0, f, K.letters, sb.clone().add(v(0.15, -0.3, -0.75)), v(0, 0.6, 1), 0.7); arrowAt(c, 1, f, K.easy, sb.clone().add(v(0.15, -0.3, 0.75)), v(0, 0.6, -1), 0.7);
    starAt(c, c.stars[0], f, K.black, sb.clone().add(v(0.2, 0.4, 0.9)), 0.22);
    const d = camAt(c, P(6.6 - t * 1.2, 2.6, LANE + 0.15), sb.clone().add(v(0, -0.35, 0)), 40); return { set: 'street', focus: d, aperture: 0.25, shadowAt: P(-4, 0, LANE) }; } },
  // 15 "So that bus isn't yellow to look friendly": the bus at Maya's stop, door folds open, she waves
  { a: K.so, b: K.its, run(c, f) { c.preset('morning'); const a = K.so, t = U.ramp(f, a, K.its); placeBus(c, c.bus, -2.6, LANE, 1); c.busLights(c.bus, f, true, 'red'); c.busDoor(c.bus, E(f, a, a + 12)); c.busArm(c.bus, E(f, a, a + 10)); snowAt(c, f, P(0, 0, 4));
    c.street.userData.mboxes.forEach(m => { if (m.position.z > 0 && Math.abs(m.position.x) < 4) m.visible = false; });
    const DOOR = P(-0.15, 0.16, 3.85);
    const board = (kid, f0, from, b0, st) => { const w = E(f, f0, f0 + 20), up = E(f, f0 + 20, f0 + 30); if (f >= f0 + 31) return; const p = from.clone().lerp(DOOR, w); p.y += up * 0.42; p.z -= up * 0.32;
      const dir = DOOR.clone().sub(from); const ry = up > 0.05 ? Math.PI : Math.atan2(dir.x, dir.z); stick(c, kid, f, p, ry, { b0, walk: w > 0.02 && w < 0.98 || (up > 0 && up < 1) ? 1 : 0, ...st }); };
    board(c.kids[0], a, P(-0.45, 0.16, 4.3), 40, { mouth: 'grin' }); board(c.kids[1], a + 18, P(-0.8, 0.16, 4.75), 70, { arms: [0.3, 0.2] });
    const wave = E(f, K.friendly - 3, K.friendly + 3); const walk = E(f, a + 2, K.look - 2); const mp = P(1.1, 0.16, 4.9).lerp(P(0.95, 0.16, 4.45), walk);
    const ry = l(Math.atan2(-0.3, -0.65), -0.35, E(f, K.look - 4, K.friendly));
    const hd = maya(c, f, mp, ry, { walk: walk > 0.02 && walk < 0.98 ? 1 : 0, arms: [0.25, l(0.25, 2.7, wave) + 0.25 * Math.sin(f * 0.6) * wave], mouth: wave > 0.4 ? 'grin' : 'smile' });
    starAt(c, c.stars[0], f, K.friendly, hd.clone().add(v(0.45, 0.5, 0)), 0.2);
    const cp = P(-0.3 + t * 0.15, 2.5, 11.2 - t * 0.5); const d = camAt(c, cp, P(0.2, 1.55, 3.9), 52); return { set: 'street', focus: cp.distanceTo(hd), aperture: 0.22, shadowAt: P(0, 0, 3) }; } },
  // 16 "it's yellow so every driver sees it first": crane up — traffic stopped both ways, every driver's head turned to the bus
  { a: K.its, b: DUR, run(c, f) { c.preset('clear'); const a = K.its, t = U.ramp(f, a, DUR); const go = E(f, K.first2 + 22, DUR + 20), shut = E(f, K.first2 + 6, K.first2 + 16); placeBus(c, c.bus, -2.6 + 3.2 * go * go, LANE, 1); c.busLights(c.bus, f, shut < 0.5, 'red'); c.busDoor(c.bus, 1 - shut); c.busArm(c.bus, 1 - shut);
    const spots = [[6.5, -LANE, -1], [-10.5, LANE, 1], [-17.5, LANE, 1]]; const heads = spots.map(([x, z, d], i) => { const car = placeCar(c, c.openCars[i], x, z, d); const look = E(f, K.every3 - 4 + i * 3, K.every3 + 4 + i * 3); return driveIn(c, c.drivers[i], car, f, { yaw: (z < 0 ? 1 : -1) * 0.5 * look * d, look: [0.9 * look * (z < 0 ? 1 : -1) * d, 0], eyeScale: 1 + 0.2 * look, mouth: look > 0.5 ? 'oh' : 'smile', b0: 20 + i * 30 }); });
    placeCar(c, c.cars[3], -24, LANE, 1);
    heads.forEach((h, i) => starAt(c, c.stars[i], f, K.sees + i * 3, h.clone().add(v(0, 0.55, 0)), 0.3)); ringAt(c, 0, f, K.driver, P(-2.6, 2.2, LANE), 2.1, '#ffd23a', K.first2 + 4);
    const k = E(f, a, DUR); const cp = P(l(12, 27, k), l(2.4, 19, k), l(7.5, 1.0, k)); const d = camAt(c, cp, P(l(-1, 1.8, k), l(1.4, 0.3, k), l(1.6, 0.2, k)), 46); return { set: 'street', focus: d, aperture: 0.14, shadowAt: P(0, 0, 0) }; } },
];
