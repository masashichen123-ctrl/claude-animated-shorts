import * as THREE from 'three';
import * as U from './util.js';
import { CITY, LOT, CAMPUS, CABY } from './sets.js';
import { K, DUR } from './k.js';

// Taxi short: 8 long shots, every one a continuous camera move (glides, cranes, orbits), few cuts.
export const DURATION = DUR;
const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const l = (a, b, t) => a + (b - a) * t;
const lv = (a, b, t) => a.clone().lerp(b, t);
const A = (o, x, y, z) => o.clone().add(v(x, y, z));
const Ci = (x, y, z) => A(CITY, x, y, z), Lo = (x, y, z) => A(LOT, x, y, z), Ca = (x, y, z) => A(CAMPUS, x, y, z);
function camAt(c, pos, look, fov, roll = 0, near = 0.05) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; c.cam.near = near; return c.cam.position.distanceTo(look); }
// camera path through keys [[frame, pos, look, fov]], smootherstep between neighbours
function path(c, f, keys, roll = 0) { let i = 0; while (i < keys.length - 2 && f >= keys[i + 1][0]) i++; const [fa, pa, la, va] = keys[i], [fb, pb, lb, vb] = keys[Math.min(i + 1, keys.length - 1)];
  const t = fb > fa ? E(f, fa, fb) : 1; return camAt(c, lv(pa, pb, t), lv(la, lb, t), l(va, vb, t), roll); }
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); return pos.clone().add(v(0, ((st.sit ?? 0) ? st.sit + 1.22 : 2.02) * (st.s ?? 1) * p.userData.base, 0)); }
function starAt(c, s, f, f0, pos, size = 0.3, dur = 9) { const k = U.ramp(f, f0, f0 + dur); if (f < f0 || k >= 1) return; s.visible = true; s.position.copy(pos); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.2); s.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, i, f, f0, pos, size, col = '#ff3b2a', f1 = 1e9) { if (f < f0 || f >= f1) return; const r = c.rings[i]; const k = ((f - f0) % 24) / 24; r.visible = true; r.material.color.set(col); r.material.emissive.set(col); r.position.copy(pos); r.quaternion.copy(c.cam.quaternion); r.scale.setScalar(size * (1 + k * 0.4) * Math.max(0.03, U.easeOut(U.ramp(f, f0, f0 + 6)))); r.material.opacity = 1 - k * 0.7; }
function arrowAt(c, i, f, f0, tip, dir, len, f1 = 1e9, grow = 7) { if (f < f0 || f >= f1) return; const a = c.arrows[i]; a.visible = true; const d = dir.clone().normalize(); const k = Math.max(0.03, U.easeOut(U.ramp(f, f0, f0 + grow))); a.quaternion.setFromUnitVectors(v(0, 1, 0), d); a.scale.set(len, len * k, len); a.position.copy(tip).addScaledVector(d, -len * k - Math.sin(f * 0.35) * 0.06); }
function puffAt(c, f, f0, pos, n = 6, size = 0.25, i0 = 0, life = 18) { if (f < f0) return; const k = U.ramp(f, f0, f0 + life); if (k >= 1) return; for (let i = 0; i < n; i++) { const p = c.puffs[i0 + i]; p.visible = true; const a = i / n * Math.PI * 2; p.position.copy(pos).add(v(Math.cos(a) * size * 2.2 * U.easeOut(k), size * 0.6 + k * size * 3, Math.sin(a) * size * 2.2 * U.easeOut(k))); p.scale.setScalar(size * (1 - k) * (0.8 + (i % 3) * 0.2)); } }
function sparkle(c, f, center, rad, n = 6, i0 = 0, size = 0.18) { for (let i = 0; i < n; i++) { const s = c.sparkles[i0 + i]; const ph = (f * 0.07 + i * 0.37) % 1; s.visible = true; const a = i * 2.4 + f * 0.02; s.position.copy(center).add(v(Math.cos(a) * rad, Math.sin(a * 1.3) * rad * 0.6, Math.sin(a) * rad * 0.3)); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.1 + i); s.scale.setScalar(size * Math.sin(ph * Math.PI)); } }
// vehicles: place at base + (x, z), heading ry (front is +z at ry = 0), wheels rolled by distance
function put(c, o, base, x, z, ry, dist = 0) { o.visible = true; o.position.copy(A(base, x, 0, z)); o.rotation.y = ry; c.rollWheels(o, dist); return o; }
// a seated driver in an old cab (front-right seat)
function driver(c, p, o, f, st = {}) { o.updateMatrixWorld(true); const s = o.localToWorld(v(0.38, 0, 0.12)); return stick(c, p, f, s, o.rotation.y, { sit: 1.9, s: 0.8, arms: [1.0, 1.0], spreadL: -0.25, spreadR: -0.25, ...st }); }
const OLDLOOK = { tint: '#ffe8c4', sat: 0.86 };
const PX = Math.PI / 2;
const RH = 1, SPL = 0.35, SPR = 1.0; // painter: roller hand index and arm spreads
const lerpCol = (a, b, t) => new THREE.Color(a).lerp(new THREE.Color(b), t);
// city lanes: heading +z on x = -2.6, -z on x = +2.6, +x on z = +2.6, -x on z = -2.6

export const SHOTS = [
  // 1 HOOK "Why are taxis yellow?": a yellow cab rolls toward a low camera that backs away, more cabs behind, a rider hails
  { a: 0, b: K.in, run(c, f) { c.preset('day'); const b = K.in; const t = U.ramp(f, 0, b);
    const z0 = -2 + f * 0.16; put(c, c.taxis[0], CITY, -2.6, z0, 0, z0);
    for (let i = 1; i < 4; i++) { const z = z0 - i * 9 - (i % 2) * 2; put(c, c.taxis[i], CITY, -2.6, z, 0, z); }
    for (let i = 4; i < 7; i++) { const z = -4 - f * 0.2 - (i - 4) * 11; put(c, c.taxis[i], CITY, 2.6, z, Math.PI, -z); }
    const x7 = -40 + f * 0.25; put(c, c.taxis[7], CITY, x7, 2.6, PX, x7);
    const hail = E(f, 12, 26); stick(c, c.rider, f, Ci(-6.4, 0.16, 12.5), PX - 0.3, { arms: [0.2, 2.6 * hail], spreadR: -0.2, mouth: hail > 0.5 ? 'grin' : 'smile', look: [0.3, 0.2], b0: 9 });
    stick(c, c.walkers[0], f, Ci(6.6, 0.16, 16 - f * 0.03), Math.PI, { walk: 1, b0: 40 }); stick(c, c.walkers[1], f, Ci(-7.0, 0.16, 26 - f * 0.03), Math.PI, { walk: 1, b0: 70, ph: 1 });
    sparkle(c, f, Ci(-2.6, 2.4, z0 + 1.5), 1.4, 6, 0, 0.16); starAt(c, c.stars[0], f, K.yellow, Ci(-1.2, 3.0, z0 + 2.2), 0.4);
    const d = camAt(c, Ci(1.6 - t * 0.9, 1.45 + t * 0.45, z0 + 9.8 - t * 2.2), Ci(-2.4, 1.35, z0 - 0.8), 46, 0.035 - t * 0.05);
    return { set: 'city', focus: d - 1.5, aperture: 0.18, shadowAt: Ci(-2, 0, z0 + 2) }; } },

  // 2 "In 1907, New York's first gas taxis were painted red and green, and they blended right into the traffic.": 1907 traffic, tracking along the sidewalk
  { a: K.in, b: K.in2, run(c, f) { c.preset('old'); c.city.userData.lights.visible = false; const a = K.in, b = K.in2; const t = U.ramp(f, a, b), u = f - a;
    const near = [0, 2, 3, 1, 4]; near.forEach((k, i) => { const x = -34 + i * 9.5 + u * 0.16; const o = put(c, c.old[k], CITY, x, 2.6, PX, x); if (k !== 2) driver(c, c.drivers[i], o, f, { b0: i * 17, mouth: 'smile' }); });
    [5, 6, 7].forEach((k, i) => { const x = 26 - i * 12 - u * 0.14; put(c, c.old[k], CITY, x, -2.6, -PX, -x); });
    const redX = -34 + u * 0.16, grnX = -34 + 3 * 9.5 + u * 0.16;
    const cx = -11 + u * 0.1; const conf = E(f, K.blended - 4, K.blended + 6); stick(c, c.rider2, f, Ci(cx + 7.5, 0.16, -6.9), 0.25, { arms: [0.3, 2.4 * (1 - conf) + 0.5 * conf], mouth: conf > 0.5 ? 'worried' : 'oh', brow: conf, look: [-0.5, 0], b0: 14 });
    stick(c, c.walkers[2], f, Ci(-12 + u * 0.04, 0.16, 7.4), PX, { walk: 1, b0: 33 }); stick(c, c.walkers[4], f, Ci(14 - u * 0.04, 0.16, -7.2), -PX, { walk: 1, b0: 61, ph: 2 });
    arrowAt(c, 0, f, K.red, Ci(redX, 3.0, 2.6), v(0, -1, 0.25), 0.9, K.blended); arrowAt(c, 1, f, K.green, Ci(grnX, 3.0, 2.6), v(0, -1, 0.25), 0.9, K.blended);
    starAt(c, c.stars[0], f, K.n1907, Ci(cx + 3.5, 3.6, 0.5), 0.35); starAt(c, c.stars[1], f, K.gas, Ci(redX, 3.2, 2.8), 0.3);
    const d = camAt(c, Ci(cx, 3.5 + t * 0.6, 8.3 - t * 0.4), Ci(cx + 4.5, 1.0, -1.0), 52, -0.02);
    return { set: 'city', focus: d, aperture: 0.1, shadowAt: Ci(cx + 3, 0, 4), ...OLDLOOK }; } },

  // 3 "In 1915, a Chicago car salesman named John Hertz had a lot full of traded-in cars, so he turned them into cabs. But he wanted them to pop.": crane down into the lot to Hertz
  { a: K.in2, b: K.the2, run(c, f) { c.preset('warm'); const a = K.in2, b = K.the2;
    const lotXZ = [[-11, -6], [-5.5, -6], [5.5, -6], [11, -6], [-11, 1.5], [-5.5, 1.5], [5.5, 1.5], [11, 1.5]];
    c.used.forEach((o, i) => { const [x, z] = lotXZ[i]; put(c, o, LOT, x, z, x < 0 ? 0.25 : -0.25); });
    c.drivers.forEach((p, i) => { const f0 = K.cabs - 6 + i * 2; if (f >= f0) driver(c, p, c.used[[0, 1, 2, 3, 5, 6][i]], f, { b0: i * 13, mouth: 'grin', hop: 0.15 * U.kick(f, f0, 6) }); });
    for (let i = 0; i < 4; i++) { const [x, z] = lotXZ[[0, 2, 5, 7][i]]; puffAt(c, f, K.cabs - 4 + i * 2, Lo(x, 2.2, z), 3, 0.25, i * 3, 14); }
    const pop = f >= K.pop - 3, talk = f > K.hertz - 3 && f < K.so; const hz = stick(c, c.hertz, f, Lo(0.2, 0, -1.8), 0.15, { arms: talk ? [0.3, 1.6 + 0.2 * Math.sin(f * 0.3)] : pop ? [0.9, 0.9] : [0.2, 0.2], spreadL: pop ? 0.6 : 0, spreadR: pop ? 0.6 : 0, mouth: pop ? 'worried' : (talk ? 'grin' : 'smile'), brow: pop ? 0.8 : 0, look: pop ? [0.6, -0.2] : [0, 0], b0: 21 });
    stick(c, c.painter, f, Lo(-14.5, 0, -11 + (f - a) * 0.02), 0.6, { walk: 0.6, b0: 44 });
    starAt(c, c.stars[0], f, K.n1915, Lo(0, 5.4, 10.8), 0.5); starAt(c, c.stars[1], f, K.hertz, hz.clone().add(v(0.6, 0.6, 0.3)), 0.32); starAt(c, c.stars[2], f, K.chicago, Lo(-8, 6.4, -8), 0.5);
    if (f >= K.pop - 2) { const e = E(f, K.pop - 2, K.pop + 8), q = c.qmark; q.visible = true; q.position.copy(hz).add(v(0.05 * Math.sin(f * 0.35), 0.3 + 0.75 * e + 0.04 * Math.sin(f * 0.25), 0)); q.quaternion.copy(c.cam.quaternion); q.rotateZ(0.15 * Math.sin(f * 0.3) * e); q.scale.setScalar(0.72 * U.pop(f, K.pop - 2, 8)); puffAt(c, f, K.pop - 2, hz.clone().add(v(0, 0.35, 0)), 3, 0.12, 0, 8); }
    path(c, f, [[a, Lo(1.5, 9.5, 21), Lo(0, 3.2, 2), 52], [a + 26, Lo(2.6, 6.4, 9.4), Lo(0, 1.6, -1), 50], [K.lot + 4, Lo(3.4, 4.6, 8.4), Lo(0, 1.7, -1), 48], [K.but - 2, Lo(3.2, 2.4, 6.5), Lo(-0.2, 1.9, -1.6), 44], [b, Lo(1.9, 2.25, 3.6), Lo(-0.1, 2.25, -1.6), 40]]);
    return { set: 'lot', focus: c.cam.position.distanceTo(hz), aperture: f > K.so ? 0.18 : 0.05, shadowAt: Lo(0, 0, -2), tint: '#fff0d8', sat: 0.96 }; } },

  // 4 "The story goes, he asked a local university which color the eye spots fastest from far away. The answer was yellow.": the telescope test, a long fly down the path to the boards
  { a: K.the2, b: K.so2, run(c, f) { c.preset('day'); const a = K.the2, b = K.so2;
    const look = f >= K.which; const ph = stick(c, c.prof, f, Ca(1.0, 0, 3.0), Math.PI, { arms: look ? [1.4, 1.5] : [0.3, 1.2 + 0.3 * Math.sin(f * 0.25)], spreadL: look ? -0.2 : 0, mouth: f > K.answer ? 'grin' : 'smile', tilt: look ? 0.2 : 0, b0: 8 });
    stick(c, c.hertz, f, Ca(-0.6, 0, 3.4), Math.PI - 0.5, { arms: [0.2, f > K.asked && f < K.which ? 1.8 : 0.3], mouth: f > K.answer ? 'grin' : 'oh', b0: 31 });
    c.students.forEach((p, i) => stick(c, p, f, Ca(-3.6 + i * 0.9, 0, -2 - i * 1.3), Math.PI * 0.85, { arms: [0.2, 0.2], b0: i * 19, look: [0.3, 0] }));
    const ans = E(f, K.answer, K.yellow2 + 4);
    c.campus.userData.boards.forEach((e, i) => { const m = e.userData.m; if (i === 3) { m.emissiveIntensity = 0.35 * ans + 0.12 * ans * Math.sin(f * 0.3); if (f > K.yellow2 - 2) e.scale.setScalar(1 + 0.25 * U.pop(f, K.yellow2 - 2, 10)); } else m.color.copy(lerpCol(e.userData.col, '#8a8a86', 0.6 * ans)); });
    const Y = Ca(4.95, 2.4, -43.6); if (f > K.yellow2 - 4) { sparkle(c, f, Y, 1.9, 8, 0, 0.22); starAt(c, c.stars[0], f, K.yellow2, Y.clone().add(v(-1.4, 1.2, 0.3)), 0.5); starAt(c, c.stars[1], f, K.yellow2 + 3, Y.clone().add(v(1.5, 1.0, 0.3)), 0.4); }
    starAt(c, c.stars[2], f, K.university, Ca(0, 15, -69), 2.2, 12); ringAt(c, 0, f, K.eye, Ca(1.0, 1.55, 1.9), 0.35, '#ffd23a', K.fastest + 8);
    path(c, f, [[a, Ca(3.8, 2.1, -3.8), Ca(0.2, 1.8, 2.8), 44], [K.which, Ca(5.6, 2.3, -0.8), Ca(0.3, 1.9, 2.7), 46], [K.eye, Ca(2.6, 2.4, 5.6), Ca(1.4, 1.7, -12), 46], [K.fastest, Ca(2.0, 2.25, 3.4), Ca(1.6, 2.0, -20), 48], [K.answer, Ca(2.2, 2.3, -30), Ca(1.8, 2.3, -44), 48], [b, Ca(2.6, 2.6, -34.0), Ca(4.2, 2.2, -44), 46]]);
    const near = f < K.fastest; return { set: 'campus', focus: near ? c.cam.position.distanceTo(ph) : c.cam.position.distanceTo(Y), aperture: near ? 0.12 : 0.14, shadowAt: near ? Ca(0, 0, 2) : Ca(1, 0, -40), tint: '#fff6e4', sat: 1.0 }; } },

  // 5 "So he painted his whole fleet yellow and called it the Yellow Cab Company.": a painter rolls down the row, cars turn yellow, the board flips
  { a: K.so2, b: K.riders, run(c, f) { c.preset('warm'); const a = K.so2, b = K.riders;
    const N = 7, xs = Array.from({ length: N }, (_, i) => 11 - i * 3.3); const px = l(12.5, -9.5, E(f, a + 2, K.called + 4));
    c.used.slice(0, N).forEach((o, i) => { put(c, o, LOT, xs[i], -1.5, 0); const k = U.smooth(U.ramp(-px, -xs[i] - 1.2, -xs[i] + 0.8)); o.userData.body.color.copy(lerpCol(o.userData.orig, CABY, k)); if (Math.abs(px - xs[i]) < 0.6) puffAt(c, f, f - 1, Lo(xs[i], 1.6, 0.9), 3, 0.12, (i % 3) * 3, 3); });
    const roll = Math.sin(f * 0.7), going = f < K.called + 4; const pp = stick(c, c.painter, f, Lo(px, 0, 1.5), going ? -PX : Math.PI - 0.3, { arms: [0.25, 0.25], spreadL: SPL, spreadR: SPR, mouth: 'grin', b0: 12, run: going ? 1 : 0 });
    c.painter.updateMatrixWorld(true); const hR = c.handPos(c.painter, RH), hB = c.handPos(c.painter, 1 - RH); c.roller.visible = true; c.roller.position.copy(hR).add(v(0, -0.3, 0)); c.roller.rotation.set(-0.75 + 0.12 * roll, 0, 0); c.bucket.visible = true; c.bucket.position.copy(hB).add(v(0, -0.45, 0));
    const named = f >= K.yellow4 - 3; c.lot.userData.board.visible = !named; c.lot.userData.board2.visible = named; c.lot.userData.board2.scale.setScalar(named ? 0.7 + 0.3 * U.pop(f, K.yellow4 - 3, 9) : 1);
    stick(c, c.hertz, f, Lo(-6.8, 0, -5.2), 0.2, { arms: named ? [2.5, 2.5] : [0.3, 0.9], spreadL: named ? 0.3 : 0, spreadR: named ? 0.3 : 0, mouth: 'grin', hop: named ? 0.12 * Math.abs(Math.sin((f - K.yellow4) * 0.35)) : 0, b0: 4 });
    puffAt(c, f, K.yellow4 - 3, Lo(-8, 5.4, -7.8), 6, 0.45, 0, 18); if (named) { sparkle(c, f, Lo(-8, 5.4, -7.9), 4.2, 8, 0, 0.22); starAt(c, c.stars[0], f, K.company, Lo(-12.6, 6.6, -7.6), 0.55); starAt(c, c.stars[1], f, K.company + 3, Lo(-3.4, 6.3, -7.6), 0.45); }
    path(c, f, [[a, Lo(13.5, 1.9, 9.5), Lo(10, 1.3, -1.5), 46], [K.called, Lo(-1, 2.4, 10.5), Lo(-3, 1.6, -2), 48], [b, Lo(-5.5, 3.2, 8.4), Lo(-7.8, 4.1, -7.8), 50]]);
    return { set: 'lot', focus: f < K.called ? c.cam.position.distanceTo(pp) : c.cam.position.distanceTo(Lo(-8, 5.4, -7.8)), aperture: 0.08, shadowAt: Lo(0, 0, -2), tint: '#fff0d8', sat: 0.98 }; } },

  // 6 "Riders could spot one from a block away, so rivals copied the color.": over the rider's shoulder down the street, then a swing to the rival repainting
  { a: K.riders, b: K.then, run(c, f) { c.preset('warm'); c.city.userData.lights.visible = false; c.city.userData.planters[0].visible = false; const a = K.riders, b = K.then; const u = f - a;
    const cz = -26 + u * 0.3, cabZ = Math.min(cz, 13.5); const cab = put(c, c.yc[0], CITY, -2.6, cabZ, 0, cabZ); driver(c, c.drivers[0], cab, f, { mouth: 'grin', b0: 7 });
    [1, 2, 4, 6].forEach((k, i) => { const z = 8 - i * 13 - u * 0.25; put(c, c.old[k], CITY, 2.6, z, Math.PI, -z); });
    [3, 5].forEach((k, i) => { const z = cabZ - 8 - i * 9; put(c, c.old[k], CITY, -2.6, z, 0, z); });
    const spot = f >= K.spot - 2; stick(c, c.rider, f, Ci(-6.6, 0.16, 15.5), Math.PI - 0.1, { arms: [0.2, spot ? 2.7 : 0.2], spreadR: -0.15, mouth: spot ? 'grin' : 'smile', eyeScale: spot ? 1.25 : 1, look: [0, 0.3], b0: 18 });
    ringAt(c, 0, f, K.spot, Ci(-2.6, 2.0, cabZ), 1.6, CABY, K.so3); starAt(c, c.stars[0], f, K.block, Ci(-6.6, 3.3, 15.5), 0.35);
    const rc = put(c, c.rivalCab, CITY, 4.2, 21, Math.PI); const pk = E(f, K.rivals + 2, K.color2 + 2); rc.userData.body.color.copy(lerpCol('#2a3a6a', CABY, pk));
    const roll = Math.sin(f * 0.8), busy = pk < 1 ? 1 : 0; stick(c, c.rival, f, Ci(6.2, 0.16, 21.2), -PX - 0.2, { arms: [1.5 + 0.3 * roll * busy, 1.5 + 0.3 * roll * busy], mouth: pk > 0.95 ? 'grin' : 'smile', look: [0.4, 0], b0: 27 });
    c.rival.updateMatrixWorld(true); const hp = c.handPos(c.rival, 1); c.roller.visible = true; c.roller.position.copy(hp).add(v(0, -0.35, 0)); c.roller.rotation.set(0, 0, 0.5 * roll); if (pk > 0.98) { starAt(c, c.stars[1], f, K.color2 + 1, Ci(4.2, 3.3, 21), 0.4); sparkle(c, f, Ci(4.2, 1.6, 21), 2.0, 6, 0, 0.18); }
    stick(c, c.walkers[3], f, Ci(6.8, 0.16, 30 - u * 0.04), Math.PI, { walk: 1, b0: 50 });
    path(c, f, [[a, Ci(-5.6, 2.9, 23.5), Ci(-4.6, 1.5, -12), 44], [K.so3 - 2, Ci(-5.4, 3.0, 21.5), Ci(-1.5, 1.6, 2), 46], [b, Ci(1.2, 2.6, 13.2), Ci(5.4, 1.6, 21.2), 46]]);
    return { set: 'city', focus: f < K.so3 ? c.cam.position.distanceTo(Ci(-2.6, 1.5, cabZ)) : c.cam.position.distanceTo(Ci(4.6, 1.6, 21)), aperture: 0.06, shadowAt: Ci(-2, 0, 16), tint: '#fff0dc', sat: 1.0 }; } },

  // 7 "Then in 1967, New York made it law: every licensed cab had to be yellow, so fake cabs stood out.": a cop unrolls the law, crane up over a line of yellow cabs and one grey fake
  { a: K.then, b: K.so5, run(c, f) { c.preset('day'); const a = K.then, b = K.so5; const u = f - a;
    const law = E(f, K.law - 6, K.law + 4), point = f > K.fake - 3; const cp = stick(c, c.cop, f, Ci(7.4, 0.16, 8.2), 0.2, { arms: [1.3, point ? 2.0 : 1.3], spreadR: point ? -0.9 : 0, mouth: point ? 'oh' : 'smile', brow: f > K.fake ? -0.7 : 0, b0: 16 });
    c.cop.updateMatrixWorld(true); const hl = c.handPos(c.cop, 0), hr = c.handPos(c.cop, 1); c.scroll.visible = law > 0.01; c.scroll.position.copy(hl.clone().lerp(hr, 0.5)).add(v(0, -0.15, 0)).addScaledVector(v(Math.sin(0.2), 0, Math.cos(0.2)), 0.2); c.scroll.quaternion.copy(c.cop.quaternion); c.scroll.scale.set(0.55, 0.55 * Math.max(0.05, law), 0.55);
    const sl = i => 10 + i * 6.4 - Math.min(u, 60) * 0.05; for (let i = 0; i < 9; i++) if (i !== 4) put(c, c.taxis[i < 4 ? i : i - 1], CITY, sl(i), -2.6, -PX, -sl(i));
    const fx = sl(4); put(c, c.fake, CITY, fx, -2.6, -PX, -fx); const nx = -30 + u * 0.26; put(c, c.taxis[8], CITY, nx, 2.6, PX, nx);
    const sx = Math.min(-9, -20 + u * 0.22); put(c, c.cars[0], CITY, -2.6, sx, 0, sx);
    ringAt(c, 0, f, K.fake, Ci(fx, 1.3, -2.6), 1.8, '#ff3b2a'); if (f >= K.fake) { const q = c.qmark; q.visible = true; q.position.copy(Ci(fx, 3.1 + 0.12 * Math.sin(f * 0.3), -2.6)); q.quaternion.copy(c.cam.quaternion); q.scale.setScalar(1.3 * U.pop(f, K.fake, 8)); }
    starAt(c, c.stars[0], f, K.n1967, Ci(7.4, 3.2, 8.4), 0.4); starAt(c, c.stars[1], f, K.law, c.scroll.position.clone().add(v(0.5, 0.6, 0)), 0.3); starAt(c, c.stars[2], f, K.yellow5, Ci(22, 3.6, -2.6), 0.5);
    stick(c, c.walkers[0], f, Ci(14 - u * 0.04, 0.16, 7.2), -PX, { walk: 1, b0: 3 }); stick(c, c.walkers[1], f, Ci(30 - u * 0.03, 0.16, -7.0), -PX, { walk: 1, b0: 61, ph: 2 });
    path(c, f, [[a, Ci(7.9, 2.3, 13.8), Ci(7.2, 2.1, 8.0), 42], [K.law + 6, Ci(7.6, 2.5, 12.6), Ci(7.1, 2.4, 8.0), 42], [K.so4 - 24, Ci(9.4, 4.6, 6.4), Ci(13, 1.2, -2.6), 48], [K.so4, Ci(15.5, 9, 7.2), Ci(22, 0.8, -2.6), 50], [b, Ci(17.5, 10, 7.0), Ci(fx, 0.6, -2.0), 46]]);
    return { set: 'city', focus: f < K.every ? c.cam.position.distanceTo(cp) : c.cam.position.distanceTo(Ci(fx, 1, -2.6)), aperture: f < K.every ? 0.14 : 0.04, shadowAt: f < K.every ? Ci(6, 0, 8) : Ci(18, 0, 2) }; } },

  // 8 "So taxis are yellow for one reason. It's the color you can't miss.": today's intersection full of cabs, a rider hails one, the camera rises and turns
  { a: K.so5, b: DUR, run(c, f) { c.preset('day'); const a = K.so5; const u = f - a; const t = U.ramp(f, a, DUR);
    const stopZ = 15.2; const z0 = Math.max(stopZ, 40 - u * 0.6); put(c, c.taxis[0], CITY, 2.6, z0, Math.PI, -z0);
    for (let i = 1; i < 4; i++) { const x = -60 + i * 15 + u * 0.3; put(c, c.taxis[i], CITY, x, 2.6, PX, x); }
    for (let i = 4; i < 7; i++) { const x = 50 - (i - 4) * 16 - u * 0.28; put(c, c.taxis[i], CITY, x, -2.6, -PX, -x); }
    for (let i = 7; i < 9; i++) { const z = Math.min(-8.5 - (i - 7) * 6.5, -10 - (i - 7) * 14 + u * 0.24); put(c, c.taxis[i], CITY, -2.6, z, 0, z); }
    put(c, c.cars[1], CITY, -2.6, Math.min(-21.5, -36 + u * 0.24), 0, Math.min(-21.5, -36 + u * 0.24)); put(c, c.cars[2], CITY, 42 - u * 0.28, -2.6, -PX, u * 0.28);
    const hail = E(f, a + 4, a + 16), got = z0 <= stopZ + 0.1; const rp = stick(c, c.rider, f, Ci(5.8, 0.16, 15.8), -PX - 0.2, { arms: [0.2, got ? 1.2 : 2.6 * hail], mouth: got ? 'grin' : 'smile', hop: got ? 0.08 * Math.abs(Math.sin(u * 0.4)) : 0, b0: 22 });
    stick(c, c.rider2, f, Ci(-6.6, 0.16, -12), 0.4, { arms: [0.2, 2.4 * E(f, K.miss - 20, K.miss - 10)], mouth: 'grin', b0: 5 });
    c.walkers.forEach((p, i) => stick(c, p, f, Ci([7.0, -7.2, 14, -16, 6.8][i], 0.16, [24, 18, 7.2, -7.0, -20][i] + (i < 2 ? -u * 0.035 : 0)), i < 2 ? Math.PI : (i === 2 ? -PX : PX), { walk: i < 2 ? 1 : 0, b0: i * 23, ph: i }));
    if (f >= K.miss - 2) { sparkle(c, f, Ci(0, 3, 0), 9, 12, 0, 0.5); starAt(c, c.stars[0], f, K.miss - 2, Ci(-4, 7, 4), 1.2, 14); starAt(c, c.stars[1], f, K.miss + 2, Ci(5, 6, -5), 1.0, 14); }
    const m = E(f, a, DUR), H = l(3.2, 24, E(f, a + 6, DUR));
    camAt(c, Ci(l(5.6, 0.5, m), H, l(27, 33, m)), Ci(l(4.6, 0, t), l(1.4, 0, t), l(14, 0, t)), l(42, 52, t), l(0, 0.06, m));
    return { set: 'city', focus: c.cam.position.distanceTo(rp), aperture: 0.1 * (1 - t), shadowAt: Ci(2, 0, 6) }; } },
];
