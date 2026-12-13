import * as THREE from 'three';
import * as U from './util.js';
import { TOWN, RAIL, ROOM, COUNTRY } from './sets.js';
import { K, DUR } from './k.js';

export const DURATION = DUR;
const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const l = (a, b, t) => a + (b - a) * t;
const A = (o, x, y, z) => o.clone().add(v(x, y, z));
const T = (x, y, z) => A(TOWN, x, y, z), R = (x, y, z) => A(RAIL, x, y, z), M = (x, y, z) => A(ROOM, x, y, z), C = (x, y, z) => A(COUNTRY, x, y, z);
function camAt(c, pos, look, fov, roll = 0, near = 0.05) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; c.cam.near = near; return c.cam.position.distanceTo(look); }
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); return pos.clone().add(v(0, ((st.sit ?? 0) ? st.sit + 1.22 : 2.02) * (st.s ?? 1) * p.userData.base, 0)); }
function starAt(c, s, f, f0, pos, size = 0.3, dur = 9) { const k = U.ramp(f, f0, f0 + dur); if (f < f0 || k >= 1) return; s.visible = true; s.position.copy(pos); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.2); s.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, i, f, f0, pos, size, col = '#ff3b2a', f1 = 1e9) { if (f < f0 || f >= f1) return; const r = c.rings[i]; const k = ((f - f0) % 24) / 24; r.visible = true; r.material.color.set(col); r.material.emissive.set(col); r.position.copy(pos); r.quaternion.copy(c.cam.quaternion); r.scale.setScalar(size * (1 + k * 0.4) * Math.max(0.03, U.easeOut(U.ramp(f, f0, f0 + 6)))); r.material.opacity = 1 - k * 0.7; }
function octAt(c, f, f0, pos, quat, size, f1 = 1e9) { if (f < f0 || f >= f1) return; const r = c.octRing; const k = ((f - f0) % 26) / 26; r.visible = true; r.position.copy(pos); r.quaternion.copy(quat); r.rotateZ(Math.PI / 8); r.scale.setScalar(size * (1 + k * 0.25) * U.easeOut(U.ramp(f, f0, f0 + 6))); }
function arrowAt(c, i, f, f0, tip, dir, len, grow = 7) { if (f < f0) return; const a = c.arrows[i]; a.visible = true; const d = dir.clone().normalize(); const k = Math.max(0.03, U.easeOut(U.ramp(f, f0, f0 + grow))); a.quaternion.setFromUnitVectors(v(0, 1, 0), d); a.scale.set(len, len * k, len); a.position.copy(tip).addScaledVector(d, -len * k); }
function puffAt(c, f, f0, pos, n = 6, size = 0.25, i0 = 0, life = 18) { if (f < f0) return; const k = U.ramp(f, f0, f0 + life); if (k >= 1) return; for (let i = 0; i < n; i++) { const p = c.puffs[i0 + i]; p.visible = true; const a = i / n * Math.PI * 2; p.position.copy(pos).add(v(Math.cos(a) * size * 2.2 * U.easeOut(k), size * 0.6 + k * size * 3, Math.sin(a) * size * 2.2 * U.easeOut(k))); p.scale.setScalar(size * (1 - k) * (0.8 + (i % 3) * 0.2)); } }
function sparkle(c, f, center, rad, n = 6, i0 = 0, size = 0.18) { for (let i = 0; i < n; i++) { const s = c.sparkles[i0 + i]; const ph = (f * 0.07 + i * 0.37) % 1; s.visible = true; const a = i * 2.4 + f * 0.02; s.position.copy(center).add(v(Math.cos(a) * rad, Math.sin(a * 1.3) * rad * 0.6, Math.sin(a) * rad * 0.3)); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.1 + i); s.scale.setScalar(size * Math.sin(ph * Math.PI)); } }
// vehicles: heading -z in lane x = +2.1, +z in lane x = -2.1, +x in lane z = +2.1, -x in lane z = -2.1
function car(c, o, x, z, ry, dist = 0) { o.visible = true; o.position.set(TOWN.x + x, 0, TOWN.z + z); o.rotation.y = ry; c.rollWheels(o, dist); return o; }
function seat(o, dx = 0.38, dz = -0.42, S = 1.25) { o.updateMatrixWorld(true); return o.localToWorld(v(dx * S, 0, dz * S)); }
function driver(c, p, o, f, st = {}, dx, dz, S, sit = 0.95) { const s = seat(o, dx, dz, S); return stick(c, p, f, s, o.rotation.y, { sit, s: 0.8, arms: [1.0, 1.0], spreadL: -0.25, spreadR: -0.25, ...st }); }
const SIGN_FACE = T(4.9, 2.51, 7.08);
const OLDLOOK = { tint: '#ffe8c4', sat: 0.82 };
const ENG = [[-2.4, -0.2, 0], [-0.8, -0.2, 0], [0.8, -0.2, 0], [2.4, -0.2, 0], [-1.6, 1.85, Math.PI], [1.6, 1.85, Math.PI]];
function engineers(c, f, mood = () => ({})) { ENG.forEach(([x, z, ry], i) => stick(c, c.engineers[i], f, M(x, 0, z), ry, { sit: 0.68, arms: [0.95, 0.95], spreadL: -0.2, spreadR: -0.2, b0: i * 13, yaw: Math.sin(i * 1.9) * 0.25, ...mood(i) })); }

export const SHOTS = [
  // 1 HOOK "Why are stop signs shaped like an octagon?": the red octagon big in frame, a car rolls up and stops
  { a: 0, b: K.in, run(c, f) { c.preset('day'); const t = U.ramp(f, 0, K.in); const stop = E(f, 0, K.octagon + 4); const z = l(17.5, 10.2, stop); const o = car(c, c.cars[0], 2.1, z, Math.PI, -z);
    driver(c, c.drivers[0], o, f, { mouth: 'smile', b0: 30 }); car(c, c.cars[2], -2.1, -12 + f * 0.12, 0, f * 0.12); car(c, c.cars[3], -28 + f * 0.3, 2.1, Math.PI / 2, f * 0.3);
    octAt(c, f, K.octagon, SIGN_FACE.clone().add(v(0, 0, 0.05)), new THREE.Quaternion(), 0.72); sparkle(c, f, SIGN_FACE, 0.9, 6, 0, 0.16); starAt(c, c.stars[0], f, K.stop, SIGN_FACE.clone().add(v(0.65, 0.6, 0.2)), 0.25);
    const cp = T(6.5 - t * 0.3, 1.6 + t * 0.1, 11.0 - t * 0.5); const d = camAt(c, cp, T(4.2, 2.2, 6.5), 48, 0.03); return { set: 'town', focus: cp.distanceTo(SIGN_FACE), aperture: 0.2, shadowAt: T(3, 0, 6) }; } },
  // 2 "In 1915, Detroit put up the first stop sign:": old Detroit, a worker hammers a square sign onto the post
  { a: K.in, b: K.a, run(c, f) { c.preset('old'); const a = K.in, t = U.ramp(f, a, K.a); c.town.userData.sign.visible = false; c.town.userData.sign2.visible = false;
    const sq = c.square; sq.visible = true; sq.position.copy(T(4.9, 0.16, 7.0));
    const ham = Math.abs(Math.sin(f * 0.45)); const hd = stick(c, c.worker, f, T(6.1, 0.16, 7.4), -1.75, { arms: [0.5, 1.4 + 0.9 * ham], spreadR: -0.2, mouth: 'grin', b0: 8, look: [0, 0.4], tilt: -0.15 });
    c.worker.updateMatrixWorld(true); const hp = c.handPos(c.worker, 1); const hm = c.hammer; hm.visible = true; hm.position.copy(hp).add(v(0, -0.2, 0)); hm.rotation.set(-0.6 - ham * 0.8, 0.4, 0);
    car(c, c.oldCar2, -2.1, 14, 0); stick(c, c.walker, f, T(-5.8, 0.16, 11), Math.PI - 0.5, { walk: 1, arms: [0.2, 0.2], b0: 52 }); c.walker.position.z -= (f - a) * 0.03;
    starAt(c, c.stars[0], f, K.n1915, T(4.9, 3.6, 7.3), 0.4); ringAt(c, 0, f, K.first, T(4.9, 2.51, 7.2), 0.75, '#ffd23a');
    const cp = T(1.6 + t * 0.3, 2.1, 13.0 - t * 0.5); const d = camAt(c, cp, T(5.4, 2.0, 7.2), 46); return { set: 'town', focus: cp.distanceTo(hd), aperture: 0.2, shadowAt: T(4, 0, 7), ...OLDLOOK }; } },
  // 3 "a plain white square with black letters.": close on the plain white square sign
  { a: K.a, b: K.it, run(c, f) { c.preset('old'); const a = K.a, t = U.ramp(f, a, K.it); c.town.userData.sign.visible = false; c.town.userData.sign2.visible = false; const sq = c.square; sq.visible = true; sq.position.copy(T(4.9, 0.16, 7.0));
    const F = T(4.9, 2.51, 7.1); arrowAt(c, 0, f, K.letters - 2, F.clone().add(v(-0.5, -0.05, 0.1)), v(-1, -0.3, 0.6), 0.55); arrowAt(c, 1, f, K.letters + 2, F.clone().add(v(0.5, -0.05, 0.1)), v(1, -0.3, 0.6), 0.55);
    starAt(c, c.stars[0], f, K.white, F.clone().add(v(0.55, 0.55, 0.1)), 0.18); starAt(c, c.stars[1], f, K.square, F.clone().add(v(-0.6, 0.5, 0.1)), 0.16);
    const cp = T(5.4 - t * 0.2, 2.45, 10.6 - t * 0.8); const d = camAt(c, cp, F.clone().add(v(0, -0.12, 0)), 38); return { set: 'town', focus: d, aperture: 0.3, shadowAt: T(4.9, 0, 7), ...OLDLOOK }; } },
  // 4 "It was easy to miss.": an old car zips straight past the sign, a walker hops back
  { a: K.it, b: K.so, run(c, f) { c.preset('old'); const a = K.it, t = U.ramp(f, a, K.so); c.town.userData.sign.visible = false; c.town.userData.sign2.visible = false; const sq = c.square; sq.visible = true; sq.position.copy(T(4.9, 0.16, 7.0));
    const z = 30 - (f - a) * 0.75; const o = car(c, c.oldCar, 2.1, z, Math.PI, -z * 1.4); const hd0 = driver(c, c.drivers[1], o, f, { yaw: -0.9, look: [-1, 0.3], mouth: 'grin', b0: 3 }, 0.38, 0.1, 1, 1.9);
    const jump = U.kick(f, K.miss - 2, 8); stick(c, c.walker, f, T(4.6, 0.16, -5.8), Math.PI * 0.95, { arms: [2.0 * Math.min(1, jump * 2), 2.0 * Math.min(1, jump * 2)], hop: 0.25 * jump, mouth: jump > 0.1 ? 'oh' : 'smile', eyeScale: 1 + 0.4 * Math.min(1, jump * 2), b0: 10 });
    puffAt(c, f, K.easy, T(2.1, 0.1, z + 1.8), 6, 0.3, 0, 20); starAt(c, c.stars[0], f, K.miss, T(4.6, 3.0, -5.6), 0.35);
    const cp = T(6.4, 2.5, 16.0 - t * 0.8); const d = camAt(c, cp, T(2.6, 1.4, 2.0 - t * 3), 50); return { set: 'town', focus: cp.distanceTo(T(3, 1.4, 4)), aperture: 0.12, shadowAt: T(2, 0, 4), ...OLDLOOK }; } },
  // 5 "So in 1923, a group of highway engineers made a simple rule:": the meeting room, wide dolly
  { a: K.so, b: K.the2, run(c, f) { c.preset('room'); const a = K.so, t = U.ramp(f, a, K.the2); c.room.userData.cards.forEach((cd, i) => cd.scale.setScalar(U.pop(f, K.simple + i * 2, 7) + 0.0001));
    engineers(c, f, i => ({ mouth: (Math.floor(f / 9) + i) % 5 === 0 ? 'oh' : 'smile', yaw: -0.4 + (i % 3) * 0.25 }));
    const talk = Math.floor(f / 5) % 2; stick(c, c.chief, f, M(-3.9, 0, -3.6), 0.5, { arms: [0.3, 0.9 + 0.3 * Math.sin(f * 0.2)], spreadR: 0.3, mouth: talk ? 'oh' : 'smile', b0: 5 });
    starAt(c, c.stars[0], f, K.n1923, M(-2.2, 5.6, -4.7), 0.4); starAt(c, c.stars[1], f, K.engineers, M(0, 3.2, 0.4), 0.35); starAt(c, c.stars[2], f, K.rule, M(2.2, 5.6, -4.7), 0.35);
    const cp = M(0.0, 4.0 - t * 0.3, 12.0 - t * 0.8); const d = camAt(c, cp, M(-0.6, 2.4, -1.6), 60); return { set: 'room', focus: d, aperture: 0.12, shadowAt: M(0, 0, 0), tint: '#ffe4c0', sat: 0.86 }; } },
  // 6 "the more corners a sign has, the more dangerous the spot.": the chief points along the cards, the danger bar glows
  { a: K.the2, b: K.a5, run(c, f) { c.preset('room'); const a = K.the2, t = U.ramp(f, a, K.a5); const cards = c.room.userData.cards;
    const pt = U.ramp(f, K.corners - 4, K.spot); const idx = Math.min(3, Math.floor(l(3.99, 0, pt))); cards.forEach((cd, i) => cd.scale.setScalar(i === idx ? 1.15 + 0.05 * Math.sin(f * 0.4) : 1));
    stick(c, c.chief, f, M(-4.3, 0, -3.3), 0.9, { arms: [0.3, 1.6], mouth: 'grin', b0: 9, yaw: -0.3 });
    arrowAt(c, 0, f, K.dangerous - 4, M(l(2.85, -2.85, E(f, K.dangerous - 4, K.spot + 4)), 1.4, -4.7), v(0, -1, 0.15), 0.55); ringAt(c, 0, f, K.dangerous, M(-2.85, 2.75, -4.75), 0.85, '#ff3b2a');
    const xc = l(2.85, -2.85, E(f, K.corners - 4, K.spot + 4)); const cp = M(xc + 0.2, 2.65, -0.3); const d = camAt(c, cp, M(xc, 2.65, -4.9), 34); return { set: 'room', focus: d, aperture: 0.12, shadowAt: M(0, 0, -3), tint: '#ffe4c0', sat: 0.86 }; } },
  // 7 "A circle has endless corners, so it went to railroad crossings,": the round railroad sign, slow push
  { a: K.a5, b: K.where, run(c, f) { c.preset('warm'); const a = K.a5, t = U.ramp(f, a, K.where); const F = R(4.2, 2.3, 16.08);
    ringAt(c, 0, f, K.circle, F, 0.8, '#ffd23a', K.endless + 12); sparkle(c, f, F, 0.85, f >= K.endless ? 8 : 0, 0, 0.14); starAt(c, c.stars[0], f, K.railroad, R(4.3, 4.3, 3.4), 0.5);
    stick(c, c.kid, f, R(-0.4, 0, 18.2), 2.4, { arms: [0.2, 1.8], mouth: 'grin', b0: 30, look: [0.3, 0.5] });
    const cp = R(1.0 + t * 0.4, 1.8, 22.5 - t * 1.0); const d = camAt(c, cp, R(3.9, 2.3, 14.5), 44); return { set: 'rail', focus: cp.distanceTo(F), aperture: 0.2, shadowAt: R(3, 0, 12) }; } },
  // 8 "where a train could flatten you.": the train thunders past, the walker leaps back with his hat in the air
  { a: K.where, b: K.eight, run(c, f) { c.preset('warm'); const a = K.where, t = U.ramp(f, a, K.eight); const x = -40 + (f - a) * 1.3; const tr = c.train; tr.visible = true; tr.position.copy(R(x, 0.3, 0)); tr.userData.wheels.forEach(w => w.spin.rotation.z = -(f - a) * 1.3 / w.R);
    const fl = U.kick(f, K.flatten - 2, 10); stick(c, c.walker, f, R(3.2, 0, 4.4 + 0.6 * E(f, K.flatten - 2, K.flatten + 6)), Math.PI + 0.3, { arms: [2.4 * Math.min(1, fl * 2), 2.4 * Math.min(1, fl * 2)], spreadL: 0.4, spreadR: 0.4, squash: -0.15 * fl, hop: 0.2 * fl, mouth: f > K.could ? 'oh' : 'smile', eyeScale: 1 + 0.5 * Math.min(1, fl * 2), brow: 0.6, b0: 40 });
    for (let i = 0; i < 2; i++) puffAt(c, f, f - ((f - a + i * 9) % 18), R(x + 3.0, 4.6, 0), 5, 0.45, i * 6, 18);
    starAt(c, c.stars[0], f, K.flatten, R(3.2, 3.2, 4.6), 0.4); starAt(c, c.stars[1], f, K.you, R(2.6, 2.8, 4.8), 0.3);
    const cp = R(7.8, 1.4, 11.5 - t * 0.5); const d = camAt(c, cp, R(0.5, 2.1, 1.2), 52); return { set: 'rail', focus: cp.distanceTo(R(3.2, 2, 4.6)), aperture: 0.2, shadowAt: R(2, 0, 2), shake: f > a + 6 ? 0.6 : 0 }; } },
  // 9 "Eight sides came next, so the octagon meant stop.": close on the octagon card, numbers count its corners
  { a: K.eight, b: K.diamonds, run(c, f) { c.preset('room'); const a = K.eight, t = U.ramp(f, a, K.diamonds); const card = c.room.userData.cards[1]; card.scale.setScalar(1 + 0.12 * U.pop(f, K.octagon2, 7) - 0.12 * (f >= K.octagon2 ? 0 : 0));
    const ctr = M(-0.95, 2.75, -4.78); c.nums.forEach((n, i) => { const f0 = a + 2 + i * 2.2; if (f < f0) return; n.visible = true; const ang = (i + 0.5) / 8 * Math.PI * 2 + Math.PI / 2; n.position.copy(ctr).add(v(Math.cos(ang) * 0.86, Math.sin(ang) * 0.86, 0.1)); n.scale.setScalar(U.pop(f, f0, 6) + 0.0001); });
    octAt(c, f, K.meant, ctr.clone().add(v(0, 0, 0.06)), new THREE.Quaternion(), 0.7); stick(c, c.chief, f, M(-2.6, 0, -3.1), 0.7, { arms: [0.3, l(0.3, 2.4, E(f, K.stop3 - 4, K.stop3 + 2))], mouth: 'grin', b0: 2 });
    starAt(c, c.stars[0], f, K.stop3, ctr.clone().add(v(0.85, 0.75, 0.1)), 0.25);
    const cp = M(-0.95 + t * 0.05, 2.7, -1.2 - t * 0.3); const d = camAt(c, cp, ctr.clone().add(v(0, -0.5, 0)), 62); return { set: 'room', focus: d, aperture: 0.3, shadowAt: M(-1, 0, -4), tint: '#ffe4c0', sat: 0.86 }; } },
  // 10 "Diamonds meant caution,": the yellow CURVE diamond on a winding country road, a car eases into the bend
  { a: K.diamonds, b: K.and, run(c, f) { c.preset('warm'); const a = K.diamonds, t = U.ramp(f, a, K.and); const cv = c.country.userData.curve; const u = 0.2 + t * 0.06; const p = cv.getPointAt(u), d0 = cv.getTangentAt(u);
    const o = c.openCar; o.visible = true; o.position.copy(A(COUNTRY, p.x + 1.9, 0, p.z)); o.rotation.y = Math.atan2(d0.x, d0.z); c.rollWheels(o, u * 200); driver(c, c.drivers[2], o, f, { mouth: 'oh', brow: 0.4, look: [0.5, 0.2], b0: 61 });
    const F = C(4.6, 2.4, 4.08); ringAt(c, 0, f, K.caution - 2, F, 0.85, '#ffd23a'); starAt(c, c.stars[0], f, K.caution, F.clone().add(v(0.7, 0.7, 0.2)), 0.25);
    const cp = C(7.4 - t * 0.3, 1.9, 9.5 - t * 0.4); const d = camAt(c, cp, C(2.6, 2.0, 0.5), 46); return { set: 'country', focus: cp.distanceTo(F), aperture: 0.2, shadowAt: C(2, 0, 2) }; } },
  // 11 "and squares just gave information.": the square mileage sign, a kid reads it with a finger
  { a: K.and, b: K.the6, run(c, f) { c.preset('warm'); const a = K.and, t = U.ramp(f, a, K.the6); const F = C(-4.6, 2.4, 12.08);
    const hd = stick(c, c.kid, f, C(-3.4, 0, 13.6), Math.PI + 0.6, { arms: [0.3, 2.0], mouth: f > K.information ? 'grin' : 'smile', look: [0, 0.6], tilt: -0.3, b0: 20 });
    starAt(c, c.stars[0], f, K.information, F.clone().add(v(0.75, 0.7, 0.2)), 0.25); ringAt(c, 0, f, K.squares, F, 0.85, '#2f8ad0', K.squares + 18);
    const cp = C(-0.2 - t * 0.3, 1.9, 18.0 - t * 0.6); const d = camAt(c, cp, C(-3.9, 1.9, 12.4), 44); return { set: 'country', focus: cp.distanceTo(F), aperture: 0.25, shadowAt: C(-4, 0, 12) }; } },
  // 12 "The octagon had a bonus: drivers on the other road could spot its shape even from behind.": the back of the sign, a cross-road driver spots it
  { a: K.the6, b: K.but, run(c, f) { c.preset('day'); const a = K.the6, t = U.ramp(f, a, K.but); const x = l(17, 7.2, E(f, a, K.drivers + 10)); const o = car(c, c.openCar, x, -2.1, -Math.PI / 2, -x);
    const spot = E(f, K.could2 - 2, K.could2 + 6); const hd = driver(c, c.drivers[3], o, f, { yaw: 0.8 * spot, look: [0.9 * spot, 0.3 * spot], eyeScale: 1 + 0.3 * spot, mouth: spot > 0.5 ? 'oh' : 'smile', b0: 14 });
    const back = T(4.9, 2.51, 6.98); const q = new THREE.Quaternion().setFromAxisAngle(v(0, 1, 0), Math.PI); octAt(c, f, K.shape, back.clone().add(v(0, 0, -0.08)), q, 0.75);
    starAt(c, c.stars[0], f, K.bonus, back.clone().add(v(-0.7, 0.7, -0.2)), 0.25); starAt(c, c.stars[1], f, K.spot2, hd.clone().add(v(0, 0.55, 0)), 0.25);
    const front = f < K.spot2 + 6; const cp = front ? T(0.6, 2.3, -2.6 + t * 0.3) : T(7.6 - t * 0.4, 2.9, 2.0 + t * 0.3); const d = front ? camAt(c, cp, T(7.2, 1.4, -2.0), 40) : camAt(c, cp, T(5.0, 2.2, 7.0), 46); return { set: 'town', focus: front ? cp.distanceTo(hd) : cp.distanceTo(back), aperture: 0.15, shadowAt: T(5, 0, 2) }; } },
  // 13 "But the first ones weren't red. They were yellow,": the 1920s yellow octagon, an old car stops for it
  { a: K.but, b: K.because, run(c, f) { c.preset('old'); const a = K.but, t = U.ramp(f, a, K.because); c.town.userData.sign.visible = false; c.town.userData.sign2.visible = false; const ys = c.ysign; ys.visible = true; ys.position.copy(T(4.9, 0.16, 7.0));
    const stop = E(f, a, K.yellow + 6); const z = l(16, 9.4, stop); const o = car(c, c.oldCar, 2.1, z, Math.PI, -z * 1.4); driver(c, c.drivers[4], o, f, { mouth: 'grin', b0: 33 }, 0.38, 0.1, 1, 1.9);
    ringAt(c, 0, f, K.yellow, SIGN_FACE, 0.8, '#ffd23a'); starAt(c, c.stars[0], f, K.werent, SIGN_FACE.clone().add(v(0.7, 0.6, 0.2)), 0.22); sparkle(c, f, SIGN_FACE, 0.8, f >= K.yellow ? 6 : 0, 0, 0.14);
    const cp = T(7.2 - t * 0.3, 1.7, 11.8 - t * 0.6); const d = camAt(c, cp, T(3.9, 2.1, 6.2), 46, -0.02); return { set: 'town', focus: cp.distanceTo(SIGN_FACE), aperture: 0.2, shadowAt: T(3, 0, 6), ...OLDLOOK }; } },
  // 14 "because red paint faded in the sun.": low on a red sign under a blazing sun; it fades in steps
  { a: K.because, b: K.only, run(c, f) { c.preset('hot'); const a = K.because, t = U.ramp(f, a, K.only); const s0 = c.town.userData.sign; const k1 = K.faded - 2, k2 = K.sun - 2;
    if (f >= k1) { s0.visible = false; const fs = f >= k2 ? c.fade2 : c.fade1; fs.visible = true; fs.position.copy(T(4.9, 0.16, 7.0)); }
    puffAt(c, f, k1, SIGN_FACE.clone().add(v(0, 0, 0.2)), 6, 0.16, 0, 14); puffAt(c, f, k2, SIGN_FACE.clone().add(v(0, 0, 0.2)), 6, 0.16, 6, 14);
    const sf = c.sunFace; sf.visible = true; sf.position.copy(T(2.8, 6.2, 4.2)); sf.quaternion.copy(c.cam.quaternion); sf.rotateZ(f * 0.02); sf.scale.setScalar(0.55 * (1 + 0.06 * Math.sin(f * 0.3)));
    starAt(c, c.stars[0], f, K.faded, SIGN_FACE.clone().add(v(-0.7, 0.6, 0.2)), 0.22);
    const cp = T(5.6 - t * 0.2, 1.7, 11.8 - t * 0.4); const d = camAt(c, cp, T(4.4, 3.4, 6.4), 48); return { set: 'town', focus: cp.distanceTo(SIGN_FACE), aperture: 0.18, shadowAt: T(4, 0, 6), tint: '#fff4e4' }; } },
  // 15 "Only in 1954 did tougher paint finally turn them red.": a 1950s painter rolls on fresh red, a finned car cruises by
  { a: K.only, b: K.so4, run(c, f) { c.preset('warm'); const a = K.only, t = U.ramp(f, a, K.so4); const done = f >= K.red3 - 2; const s0 = c.town.userData.sign; if (!done) { s0.visible = false; const fs = c.ysign; fs.visible = true; fs.position.copy(T(4.9, 0.16, 7.0)); }
    const roll = Math.sin(f * 0.5); const hd = stick(c, c.painter, f, T(5.8, 0.16, 7.9), -2.0, { arms: [0.4, 1.6 + 0.4 * roll], mouth: 'grin', b0: 18, look: [0, 0.3] });
    c.painter.updateMatrixWorld(true); const hp = c.handPos(c.painter, 1); const rl = c.roller; rl.visible = true; rl.position.copy(hp).add(v(0, -0.1, 0)); rl.rotation.set(-0.5, 0.5, 0);
    const x = -26 + (f - a) * 0.42; car(c, c.finCar, x, 2.1, Math.PI / 2, x); car(c, c.finCar2, 22 - (f - a) * 0.35, -2.1, -Math.PI / 2, -x);
    puffAt(c, f, K.red3 - 2, SIGN_FACE.clone().add(v(0, 0, 0.2)), 6, 0.2, 0, 16); starAt(c, c.stars[0], f, K.n1954, SIGN_FACE.clone().add(v(0.75, 0.75, 0.2)), 0.35); ringAt(c, 0, f, K.red3, SIGN_FACE, 0.8, '#ffffff');
    const cp = T(2.4 - t * 0.3, 2.2, 13.4 - t * 0.5); const d = camAt(c, cp, T(5.4, 1.9, 7.2), 46); return { set: 'town', focus: cp.distanceTo(hd), aperture: 0.15, shadowAt: T(4, 0, 6) }; } },
  // 16 "So that shape isn't random. Eight corners means stop for real.": cars stop at the four-way, crane up and away
  { a: K.so4, b: DUR, run(c, f) { c.preset('day'); const a = K.so4, t = U.ramp(f, a, DUR); const k = E(f, a, DUR);
    const o1 = car(c, c.cars[0], 2.1, l(16, 10.2, E(f, a, a + 30)), Math.PI); driver(c, c.drivers[0], o1, f, { mouth: 'grin', b0: 3 }); const o2 = car(c, c.cars[1], -2.1, l(-16, -10.2, E(f, a + 8, a + 40)), 0); driver(c, c.drivers[1], o2, f, { mouth: 'smile', b0: 70 });
    car(c, c.cars[4], l(-30, -12, E(f, a, a + 40)), 2.1, Math.PI / 2); stick(c, c.kid, f, T(6.4, 0.16, 5.4), 2.8, { arms: [0.2, 2.6], mouth: 'grin', b0: 12, hop: 0.06 * Math.abs(Math.sin(f * 0.3)) });
    octAt(c, f, K.eight2, SIGN_FACE.clone().add(v(0, 0, 0.05)), new THREE.Quaternion(), 0.72); starAt(c, c.stars[0], f, K.real, SIGN_FACE.clone().add(v(0.7, 0.8, 0.2)), 0.4); starAt(c, c.stars[1], f, K.random, SIGN_FACE.clone().add(v(-0.8, 0.5, 0.2)), 0.3);
    const cp = T(l(6.5, 2.5, k), l(1.9, 24, k), l(11.0, 30, k)); const d = camAt(c, cp, T(l(4.0, 1, k), l(2.2, 0, k), l(6.6, 2, k)), 46); return { set: 'town', focus: cp.distanceTo(SIGN_FACE), aperture: 0.15 * (1 - k), shadowAt: T(2, 0, 4) }; } },
];
