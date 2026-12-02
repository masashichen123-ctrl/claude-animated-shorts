import * as THREE from 'three';
import * as U from './util.js';

// ---------------- timing ----------------
const V0 = 0.1;
const WORDS = (await (await fetch('./voice/words.json')).json()).map(w => ({ w: w.w.toLowerCase().replace(/[^a-z']/g, '').replace(/'/g, ''), s: w.s, e: w.e }));
const SENT = (await (await fetch('./voice/sentences.txt')).text()).trim().split('\n').map(l => +l.split('\t')[0]);
const F = s => Math.round((s + V0) * 30);
const S = i => F(SENT[i]);
const w = (word, after = 0) => { const x = WORDS.find(o => o.w === word && F(o.s) >= after); if (!x) { console.error('word not found', word, after); return after; } return F(x.s); };
export const DURATION = F(WORDS[WORDS.length - 1].e) + 18;

const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const lerpV = (a, b, t) => a.clone().lerp(b, t);
function camAt(c, pos, look, fov, roll = 0) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; return c.cam.position.distanceTo(look); }
const flashIn = (f, a, n = 5) => Math.max(0, 1 - (f - a) / n);
const shake = (f, a, n = 7, k = 1) => f >= a && f < a + n ? k * (1 - (f - a) / n) : 0;
const faceTo = (from, to) => Math.atan2(to.x - from.x, to.z - from.z);
function person(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; const b0 = st.b0 ?? 25;
  c.posePerson(p, f, { blink: c.blinkAt(f, [b0, b0 + 130, b0 + 270, b0 + 420, b0 + 600, b0 + 770, b0 + 950, b0 + 1130, b0 + 1320, b0 + 1500, b0 + 1690]), ...st }); }
function starAt(c, f, f0, pos, size = 0.5) { const k = U.ramp(f, f0, f0 + 9); if (f < f0 || k >= 1) return; c.star.visible = true; c.star.position.copy(pos); c.star.quaternion.copy(c.cam.quaternion); c.star.rotateZ(f * 0.2); c.star.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function sweatOn(c, f, p, f0) { if (f < f0) return; const sw = U.pop(f, f0, 8); c.sweat.visible = true; p.userData.head.add(c.sweat); const low = p.userData.straw; c.sweat.position.set(low ? 0.3 : 0.3, low ? -0.04 : 0.2, low ? 0.22 : 0.15); c.sweat.scale.set(0.06 * sw, 0.1 * sw, 0.06 * sw); }
// gas puffs: group g, from point p, drifting up/out; amount 0..1
function puffs(g, f, p, amount = 1, spread = 1.5, rise = 3, rate = 40, size = 0.5) {
  g.visible = amount > 0.01; g.children.forEach(b => { const d = b.userData; const age = ((f / rate) + d.ph) % 1;
    b.position.set(p.x + d.x * spread * (0.3 + age), p.y + age * rise, p.z + d.z * spread * (0.3 + age)); b.scale.setScalar(d.s * size * amount * (0.3 + age) * (1 - Math.pow(age, 4))); }); }

// ---------------- places ----------------
const S1 = S(1), S2 = S(2), S3 = S(3), S4 = S(4), S5 = S(5), S6 = S(6), S7 = S(7), S8 = S(8), S9 = S(9), S10 = S(10), S11 = S(11), S12 = S(12);
let L, V; // launch field, village centre
const FP = [v(-3.2, 0, 2.0), v(3.0, 0, 2.3), v(-2.7, 0, -2.5), v(2.9, 0, -2.3)]; // farmers round the balloon (village-relative)
function village(c, f) { c.preset('day'); c.FOG.near = 300; c.FOG.far = 2600; V = c.VILLAGE; }
function paris(c, f, cheer = 0.2) { c.preset('day'); c.FOG.near = 400; c.FOG.far = 3000; L = c.field.position; c.field.userData.crowd.userData.pose(f, { x: 0, z: 0 }, cheer); }
// silk balloon at world p, deflation d
function silkAt(c, p, d, wob = 0) { c.silk.visible = true; c.silk.position.copy(p); c.silk.rotation.set(wob * 0.05, 0, wob * 0.06); c.silk.userData.d = d; c.silk.userData.deflate(d); c.silk.scale.setScalar(1); }
// fork held by farmer i: 'up' (upright), or thrust toward a target with extension k
function fork(c, i, p, mode, target, k = 0) {
  const fk = c.forks[i]; fk.visible = true; fk.userData.hay.visible = false;
  const fwd = new THREE.Vector3(Math.sin(p.rotation.y), 0, Math.cos(p.rotation.y));
  const hands = p.position.clone().add(fwd.clone().multiplyScalar(0.42)).add(v(0, 1.2, 0));
  if (mode === 'up') { const side = v(-Math.cos(p.rotation.y), 0, Math.sin(p.rotation.y)); fk.position.copy(hands).addScaledVector(fwd, -0.15).addScaledVector(side, 0.42).add(v(0, -0.3, 0)); fk.quaternion.identity(); return; }
  const dir = target.clone().sub(hands).normalize(); fk.position.copy(hands).addScaledVector(dir, -0.5 + k * 0.7); fk.quaternion.setFromUnitVectors(v(0, 1, 0), dir);
}
function farmersAround(c, f, o = {}) {
  c.farmers.forEach((p, i) => { const pos = V.clone().add(FP[i]).add(o.off?.[i] || v(0, 0, 0)); const tgt = V.clone().add(v(0, 1.0, 0));
    person(c, p, f, pos, faceTo(pos, tgt), { b0: 20 + i * 17, ph: i, mouth: 'flat', arms: [1.0, 1.0], ...(o.st?.[i] || {}) }); });
}
const HOLES = [[0.4, 0.5], [2.2, 0.3], [3.6, 0.6], [5.0, 0.2], [1.3, 0.9], [2.9, 1.0], [4.4, 0.8]];

export const SHOTS = [
  // 0 hook: farmers stabbing a sagging balloon in a field
  { a: 0, b: S1, run(c, f) {
    village(c, f); silkAt(c, V, 0.55 + U.ramp(f, 0, S1) * 0.2, Math.sin(f * 0.7) * 0.3);
    const T = [[8, 34, 60, 86], [20, 46, 72], [14, 40, 66], [27, 53, 79]];
    farmersAround(c, f, { st: c.farmers.map((_, i) => ({ arms: [1.3, 1.3], mouth: i % 2 ? 'oh' : 'flat', eyeScale: 1.15 })) });
    c.farmers.forEach((p, i) => { let k = 0; for (const t of T[i]) k = Math.max(k, U.kick(f, t, 6)); fork(c, i, p, 'stab', V.clone().add(v(0, 1.0, 0)), k); });
    HOLES.slice(0, 5).forEach(([a, e], k) => c.silk.userData.hole(k, a, e, f >= [8, 20, 14, 27, 34][k]));
    puffs(c.hiss, f, V.clone().add(v(0, 1.6, 0)), 1, 1.6, 3, 25, 0.5); puffs(c.stink, f, V.clone().add(v(0, 0.6, 0)), 0.8, 3, 2.2, 60, 0.6);
    const a = 0.6 + f * 0.004;
    const d = camAt(c, V.clone().add(v(Math.sin(a) * 9.5, 3.4, Math.cos(a) * 9.5)), V.clone().add(v(0, 0.9, 0)), 46, 0.04);
    return { set: 'village', focus: d, aperture: 0.6, shadowAt: V, flash: U.ramp(f, S1 - 4, S1) * 0.9, shake: [8, 20, 14, 27, 34, 46, 60, 72].some(t => f >= t && f < t + 3) ? 0.4 : 0 };
  } },
  // 1 "You see, it's 1783, and in Paris, a scientist has filled a silk ball with a brand new gas that's lighter than air."
  { a: S1, b: S2, run(c, f) {
    paris(c, f, 0.15); const sc = w('scientist', S1), si = w('silk', S1), gs = w('gas', S1), lt = w('lighter', S1);
    const tug = E(f, lt - 3, lt + 8);
    const bp = L.clone().add(v(0, 0.3 + tug * 1.2 + Math.sin(f * 0.15) * 0.06, 0)); silkAt(c, bp, 0);
    c.tie.visible = true; const top = bp.clone().add(v(0, 0.1, 0)), stake = L.clone().add(v(0.8, 0, 1.2)); c.tie.position.copy(top).add(stake).multiplyScalar(0.5); c.tie.scale.set(1, top.distanceTo(stake), 1); c.tie.lookAt(top); c.tie.rotateX(Math.PI / 2);
    const cp = L.clone().add(v(2.7, 0, 1.4));
    person(c, c.charles, f, cp, faceTo(cp, L) + (f >= sc ? 0.9 : 0), { arms: f >= si - 2 && f < gs ? [1.6, 0.2] : f >= lt - 2 ? [2.6, 2.6] : [0.2, 0.2], mouth: 'smile', hop: U.kick(f, sc - 2, 6) * 0.15 + U.kick(f, lt, 6) * 0.2, eyeScale: f >= lt ? 1.2 : 1 });
    puffs(c.hiss, f, L.clone().add(v(-1.3, 0.9, -0.2)), f >= gs - 4 && f < gs + 20 ? 1 : 0, 0.8, 1.4, 20, 0.35);
    const dn = E(f, S1, sc - 4);
    const pos = lerpV(L.clone().add(v(60, 110, 120)), L.clone().add(v(2.2, 2.6, 15 - U.ramp(f, sc, S2) * 2)), dn);
    const look = lerpV(L.clone().add(v(0, 0, 0)), L.clone().add(v(1.4, 2.0 + tug * 0.6, 0)), dn);
    const d = camAt(c, pos, look, U.lerp(50, 40, dn), 0.03);
    return { set: 'paris', focus: d, aperture: U.lerp(0, 0.7, dn), shadowAt: L, flash: flashIn(f, S1, 6) * 0.9 };
  } },
  // 2 "He lets it go in front of a huge crowd, and it shoots straight up into the clouds and vanishes."
  { a: S2, b: S3, run(c, f) {
    const go = w('go', S2), cl = w('clouds', S2), vn = w('vanishes', S2);
    paris(c, f, U.smooth(U.ramp(f, go, go + 12)));
    const t = U.ramp(f, go, vn + 6); const y = 1.5 + Math.pow(t, 1.7) * 200;
    const bp = L.clone().add(v(Math.sin(f * 0.05) * 0.3 * t * 10, y, 0)); silkAt(c, bp, 0); c.silk.visible = f < vn + 4;
    const cp = L.clone().add(v(2.7, 0, 1.4));
    person(c, c.charles, f, cp, faceTo(cp, L), { arms: f >= go ? [2.8, 0.3] : [1.2, 1.2], tilt: f >= go ? -0.5 : 0, look: f >= go ? [0, 1] : [0, 0], mouth: f >= go ? 'oh' : 'smile', hop: U.kick(f, go, 6) * 0.2 });
    const pc = c.pathClouds; pc[0].position.copy(L).add(v(6, 200, -4)); pc[1].position.copy(L).add(v(-26, 150, -30)); pc[2].position.copy(L).add(v(30, 120, -40)); pc[3].position.copy(L).add(v(-10, 235, 10)); pc.forEach(p => { p.visible = true; p.lookAt(c.cam.position); });
    const camP = L.clone().add(v(-6, 2.2, 26));
    const look = lerpV(L.clone().add(v(0, 2.5, 0)), bp.clone().lerp(L.clone().add(v(0, 60, 0)), 0.35), E(f, go - 2, go + 18));
    const d = camAt(c, camP, look, U.lerp(46, 40, E(f, go + 10, vn)), 0.02);
    return { set: 'paris', focus: d, aperture: 0.2, shadowAt: L };
  } },
  // 3a "Forty-five minutes later, in a quiet village fifteen miles away," wide establishing, farmers at work
  { a: S3, b: w('farmers', S3) - 2, run(c, f) {
    village(c, f); c.silk.visible = false;
    c.farmers.forEach((p, i) => { const pos = V.clone().add(v(-14 + i * 7, 0, 8 + (i % 2) * 3)); person(c, p, f, pos, -0.5 + i * 0.3, { b0: i * 20, arms: [0.8 + Math.max(0, Math.sin(f * 0.15 + i)) * 1.2, 0.8], mouth: 'smile' }); fork(c, i, p, 'stab', pos.clone().add(v(Math.sin(-0.5 + i * 0.3) * 1.5, -0.2, Math.cos(-0.5 + i * 0.3) * 1.5)), Math.max(0, Math.sin(f * 0.15 + i))); });
    const t = U.ramp(f, S3, w('farmers', S3));
    const d = camAt(c, V.clone().add(v(30 - t * 10, 26 - t * 14, 60 - t * 18)), V.clone().add(v(-2, 2, 6)), 46, 0.03);
    return { set: 'village', focus: d, aperture: 0.15, shadowAt: V.clone().add(v(0, 0, 8)) };
  } },
  // 3b "farmers look up," then 3c "... something huge is falling out of the sky."
  { a: w('farmers', S3) - 2, b: S4, run(c, f) {
    village(c, f); const lu = w('look', S3), sm = w('something', S3), sky = w('sky', S3);
    c.farmers.forEach((p, i) => { const pos = V.clone().add(v(-3.0 + i * 2.0, 0, 9 + (i % 2) * 0.8)); const up = f >= lu - 2;
      person(c, p, f, pos, Math.PI + (i - 1.5) * 0.12, { b0: i * 9 + 5, tilt: up ? -0.6 : 0.2, look: up ? [0, 1] : [0, -0.4], mouth: f >= sm ? 'oh' : 'flat', eyeScale: f >= sm ? 1.3 : 1, arms: [0.6, 0.6] }); fork(c, i, p, 'up'); });
    const t = U.ramp(f, sm - 10, S4 + 30); silkAt(c, V.clone().add(v(Math.sin(f * 0.08) * 2, 60 - t * 50, -4)), 0.35, Math.sin(f * 0.2));
    if (f < sm - 6) { const d = camAt(c, V.clone().add(v(0.3, 1.5, 3.2)), V.clone().add(v(0, 1.9, 9.4)), 50); return { set: 'village', focus: d, aperture: 0.7, shadowAt: V.clone().add(v(0, 0, 9)) }; }
    const pc = c.pathClouds; pc[0].position.copy(V).add(v(14, 70, -30)); pc[1].position.copy(V).add(v(-18, 52, -20)); pc[2].position.copy(V).add(v(4, 88, -50)); pc[3].position.copy(V).add(v(-30, 78, -60)); pc.forEach(p => { p.visible = true; p.lookAt(c.cam.position); });
    const d = camAt(c, V.clone().add(v(0.4, 0.9, 16)), c.silk.position.clone().add(v(0, 2, 0)).lerp(V.clone().add(v(0, 6, -40)), 0.4), 56, -0.08);
    return { set: 'village', focus: 30, aperture: 0.25, shadowAt: V.clone().add(v(0, 0, 9)), shake: shake(f, sky + 4, 5, 0.3) };
  } },
  // 4 "It's round, it's hissing, and it stinks."
  { a: S4, b: S5, run(c, f) {
    village(c, f); const rd = w('round', S4), hs = w('hissing', S4), st = w('stinks', S4);
    silkAt(c, V, 0.3 + U.kick(f, rd - 2, 7) * 0.15, U.kick(f, rd - 2, 7) * 2);
    puffs(c.hiss, f, V.clone().add(v(0.2, 0.3, 0.3)), f >= hs - 2 ? 1 : 0, 1.0, 1.2, 15, 0.35);
    puffs(c.stink, f, V.clone().add(v(0, 1.2, 0)), E(f, st - 3, st + 8), 4, 2.5, 70, 0.9);
    c.farmers.forEach((p, i) => { if (i > 1) return; const pos = V.clone().add(v(i ? 4.6 : -4.8, 0, 3.4)); person(c, p, f, pos, faceTo(pos, V), { tilt: 0.1, mouth: f >= st ? 'flat' : 'oh', eyeScale: 1.3, blink: f >= st ? 0.6 : 0, arms: f >= st ? [2.0, 0.4] : [0.3, 0.3] }); });
    const d = camAt(c, V.clone().add(v(0.6, 1.5, 8.4)), V.clone().add(v(0, 1.0, 0)), 46);
    return { set: 'village', focus: d, aperture: 0.6, shadowAt: V };
  } },
  // 5 "So, naturally, they grab their pitchforks."
  { a: S5, b: S6, run(c, f) {
    village(c, f); silkAt(c, V, 0.35, Math.sin(f * 0.3) * 0.3); puffs(c.stink, f, V.clone().add(v(0, 1.2, 0)), 0.5, 4, 2.5, 70, 0.8);
    const gb = w('grab', S5), pf = w('pitchforks', S5);
    c.farmers.forEach((p, i) => { const pos = V.clone().add(v(-3.0 + i * 2.0, 0, 9.5)); person(c, p, f, pos, Math.PI, { b0: 10 + i * 5, mouth: 'flat', tilt: 0.12, eyeScale: 1.1, arms: f >= pf - 2 ? [2.9, 0.3] : [0.8, 0.8], hop: U.kick(f, pf - 2 + i, 6) * 0.15 });
      if (f >= gb - 2 + i * 2) { fork(c, i, p, 'up'); c.forks[i].scale.setScalar(U.pop(f, gb - 2 + i * 2, 7)); if (f >= pf - 2) c.forks[i].position.y += 0.9; } });
    const d = camAt(c, V.clone().add(v(0.3, 0.9, 4.6)), V.clone().add(v(0, 2.1, 9.5)), 54, 0.05);
    return { set: 'village', focus: 5, aperture: 0.7, shadowAt: V.clone().add(v(0, 0, 6)), shake: shake(f, pf, 6, 0.5) };
  } },
  // 6 "The bravest one creeps up and stabs it, and it lets out a long, horrible groan."
  { a: S6, b: S7, run(c, f) {
    village(c, f); const cr = w('creeps', S6), sb = w('stabs', S6), gr = w('groan', S6);
    const sag = E(f, sb, gr + 14);
    silkAt(c, V, 0.35 + sag * 0.2, f >= sb ? Math.sin(f * 0.9) * (1 - U.ramp(f, sb, gr + 20)) * 2 : 0);
    c.silk.userData.hole(0, -0.4, 0.4, f >= sb + 2);
    const t = U.smooth(U.ramp(f, cr - 4, sb - 2)); const back = E(f, sb + 6, sb + 16);
    const p = c.farmers[0]; const pos = V.clone().add(v(U.lerp(-8.5, -3.3, t) - back * 2.2, 0, 1.2));
    person(c, p, f, pos, Math.PI / 2, { walk: t > 0 && t < 1 ? 0.6 : 0, lean: t < 1 ? 0.25 : 0, mouth: f >= sb ? 'oh' : 'flat', eyeScale: f >= sb ? 1.4 : 1, hop: back * 0.5 * Math.sin(back * Math.PI), arms: [1.2, 1.2] });
    fork(c, 0, p, 'stab', V.clone().add(v(0, 1.0, 0)), U.kick(f, sb - 2, 6) * 1.2);
    c.farmers.slice(1).forEach((q, i) => { const qp = V.clone().add(v(-9 - i * 1.3, 0, 3 + i * 1.6)); person(c, q, f, qp, Math.PI / 2 + 0.3, { b0: 40 + i * 13, mouth: 'flat', eyeScale: f >= gr ? 1.35 : 1.1, arms: [0.8, 0.8], hop: f >= gr ? Math.abs(Math.sin(f * 0.5 + i)) * 0.05 : 0 }); fork(c, i + 1, q, 'up'); });
    puffs(c.hiss, f, V.clone().add(v(-1.8, 1.4, 0.6)), f >= sb ? 1 - U.ramp(f, gr + 10, S7) * 0.6 : 0, 1.3, 1.6, 18, 0.55);
    starAt(c, f, sb, V.clone().add(v(-1.9, 1.2, 0.8)), 0.6);
    const d = camAt(c, V.clone().add(v(-3.0, 1.7, 8.0)), V.clone().add(v(-2.2, 1.2, 0.5)), 48, 0.03);
    return { set: 'village', focus: d, aperture: 0.6, shadowAt: V, shake: shake(f, sb, 6, 0.6) };
  } },
  // 7 "So they stab it again, and again, until it stops moving."
  { a: S7, b: S8, run(c, f) {
    village(c, f); const st = w('stab', S7), a1 = w('again', S7), a2 = w('again', a1 + 2), sm = w('stops', S7);
    const T = [[st, a2 + 6], [st + 4, a1 + 3], [a1, a2 + 2], [a1 + 5, a2]];
    const d0 = 0.6 + E(f, st, sm + 6) * 0.38; silkAt(c, V, d0, f < sm ? Math.sin(f * 1.1) * 0.6 : 0);
    farmersAround(c, f, { st: c.farmers.map((_, i) => ({ arms: [1.3, 1.3], mouth: f >= sm + 4 ? 'smile' : 'oh', eyeScale: 1.15, tilt: 0.15 })) });
    c.farmers.forEach((p, i) => { let k = 0; for (const t of T[i]) k = Math.max(k, U.kick(f, t, 6)); fork(c, i, p, 'stab', V.clone().add(v(0, 0.7, 0)), k); });
    HOLES.forEach(([a, e], k) => c.silk.userData.hole(k, a, e * 0.6, f >= st + k * 5));
    puffs(c.hiss, f, V.clone().add(v(0, 1.0, 0)), 1 - E(f, sm, sm + 15), 2.2, 2, 15, 0.55);
    for (const t of [st, a1, a2]) starAt(c, f, t, V.clone().add(v(0.5, 1.3, 1.5)), 0.6);
    const d = camAt(c, V.clone().add(v(5.5, 6.5 - U.ramp(f, S7, S8) * 1.5, 7.5)), V.clone().add(v(0, 0.6, 0)), 46, -0.03);
    return { set: 'village', focus: d, aperture: 0.5, shadowAt: V, shake: [st, a1, a2].some(t => f >= t && f < t + 4) ? 0.6 : 0 };
  } },
  // 8 "Then they tie it to a horse and drag it through the fields, just to be sure it's dead."
  { a: S8, b: S9, run(c, f) {
    village(c, f); const hs = w('horse', S8), dr = w('drag', S8);
    const t = U.ramp(f, dr - 6, S9 + 10); const x = -10 + t * 26 * 1.0;
    const hp = V.clone().add(v(x, 0, 14.5 + 6)); c.horse.visible = true; c.horse.position.copy(hp); c.horse.rotation.y = 0; c.horse.userData.pose(f, f >= dr - 6 ? 1 : 0, { blink: c.blinkAt(f, [S8 + 40, S8 + 120]), eyeScale: 1.1 });
    c.horse.scale.setScalar(U.pop(f, hs - 3, 8) * 0 + 1);
    const bp = hp.clone().add(v(-5.2, 0, 0)); silkAt(c, bp, 0.98, Math.sin(f * 0.6) * 0.3 * (f >= dr ? 1 : 0)); c.silk.rotation.y = f * 0.02;
    c.tie.visible = true; const a = hp.clone().add(v(-1.3, 1.2, 0)), b = bp.clone().add(v(1.4, 0.3, 0)); c.tie.position.copy(a).add(b).multiplyScalar(0.5); c.tie.scale.set(1, a.distanceTo(b), 1); c.tie.lookAt(a); c.tie.rotateX(Math.PI / 2);
    c.farmers.forEach((p, i) => { const pos = bp.clone().add(v(-2.5 - i * 1.6, 0, (i % 2 ? 1.2 : -1.0))); person(c, p, f, pos, Math.PI / 2, { b0: 30 + i * 11, ph: i * 1.3, walk: f >= dr - 6 ? 1 : 0, mouth: 'smile', arms: [0.4, 0.4] }); fork(c, i, p, 'up'); c.forks[i].position.y += 0.3; });
    const d = camAt(c, v(hp.x - 3, 2.4, hp.z + 21), v(hp.x - 3, 1.2, hp.z), 48);
    return { set: 'village', focus: d, aperture: 0.5, shadowAt: hp };
  } },
  // 9 "So why was it hissing?"
  { a: S9, b: S10, run(c, f) {
    village(c, f); const bp = V.clone().add(v(16, 0, 20.5)); silkAt(c, bp, 0.98, 0); c.silk.rotation.y = 0.5;
    puffs(c.hiss, f, bp.clone().add(v(0.4, 0.4, 0.5)), U.ramp(f, S9 + 8, S9 + 14) * (1 - U.ramp(f, S9 + 30, S9 + 40)), 0.5, 1, 12, 0.3);
    const p = c.farmers[0]; const pos = bp.clone().add(v(-3.2, 0, 2.6)); person(c, p, f, pos, faceTo(pos, bp), { tilt: 0.4, look: [0.4, -0.8], mouth: 'flat', eyeScale: f >= S9 + 10 ? 1.35 : 1 });
    fork(c, 0, p, 'stab', bp.clone().add(v(0, 0.2, 0)), U.kick(f, S9 + 4, 8) * 0.5); sweatOn(c, f, p, S9 + 12);
    const d = camAt(c, bp.clone().add(v(0.5, 1.6, 6.8)), bp.clone().add(v(-1.4, 1.0, 1.2)), 44, -0.06);
    return { set: 'village', focus: d, aperture: 0.8, shadowAt: bp };
  } },
  // 10 "Well, the higher it climbed, the thinner the air got, so the gas inside swelled until the silk split open." (diagram)
  { a: S10, b: S11, run(c, f) {
    c.preset('studio'); const O = c.STUDIO; const sw = w('swelled', S10), sp = w('split', S10);
    const t = U.ramp(f, S10, sp); const y = 1 + U.smooth(t) * 34;
    const bp = O.clone().add(v(0, y, 0)); silkAt(c, bp, f >= sp ? 0.25 : 0, f >= sp ? Math.sin(f * 1.2) : 0);
    const swell = 1 + U.smooth(U.ramp(f, S10 + 30, sp)) * 0.55 - (f >= sp ? E(f, sp, sp + 10) * 0.35 : 0); c.silk.scale.setScalar(swell);
    if (f >= sp) { c.silk.userData.hole(0, 1.4, 0.7, true); c.silk.userData.hole(1, 1.8, 0.4, true); }
    puffs(c.hiss, f, bp.clone().add(v(0.5, 2.5 * swell, 1.5)), f >= sp ? 1 : 0, 2.5, 2.5, 14, 0.6);
    starAt(c, f, sp, bp.clone().add(v(0.6, 2.6 * swell, 2.2)), 1.0);
    const d = camAt(c, O.clone().add(v(0, y + 1.5, 19)), O.clone().add(v(0, y + 1.8, 0)), 46);
    return { set: 'studio', focus: d, aperture: 0, shadowAt: bp, shake: shake(f, sp, 7, 0.8) };
  } },
  // 11a "The hiss and the groan were just gas escaping," (close on the holes)
  { a: S11, b: w('and', w('escaping', S11)) - 2, run(c, f) {
    village(c, f); const bp = V.clone().add(v(16, 0, 20.5)); silkAt(c, bp, 0.9, Math.sin(f * 0.4) * 0.2); c.silk.rotation.y = 0.5;
    HOLES.slice(0, 4).forEach(([a, e], k) => c.silk.userData.hole(k, a, e * 0.5, true));
    puffs(c.hiss, f, bp.clone().add(v(0, 0.9, 0.4)), 1, 1.4, 1.6, 16, 0.22);
    const d = camAt(c, bp.clone().add(v(2.4, 3.0, 7.6)), bp.clone().add(v(0, 0.5, 0)), 44, 0.03);
    return { set: 'village', focus: d, aperture: 0.8, shadowAt: bp };
  } },
  // 11b "... and the stink came from the acid used to make it." (the barrels in Paris, fuming)
  { a: w('and', w('escaping', S11)) - 2, b: S12, run(c, f) {
    paris(c, f, 0.05); c.silk.visible = false; const ac = w('acid', S11);
    const bar = L.clone().add(v(-2.6, 1.4, 0.4));
    puffs(c.stink, f, bar, 1, 1.2, 3.2, 35, 0.55);
    const cp = L.clone().add(v(-0.6, 0, 1.6)); person(c, c.charles, f, cp, faceTo(cp, L.clone().add(v(-0.2, 0, 6.4))) - 0.3, { arms: [2.1, 0], mouth: 'flat', blink: f >= ac ? 0.7 : 0, tilt: -0.1 });
    const d = camAt(c, L.clone().add(v(-0.2, 1.9, 6.4)), L.clone().add(v(-1.8, 1.5, 0.3)), 44, -0.04);
    return { set: 'paris', focus: d, aperture: 0.8, shadowAt: L };
  } },
  // 12 the public notice: farmers read it, then hide their pitchforks
  { a: S12, b: 99999, run(c, f) {
    village(c, f); c.silk.visible = false; const nt = w('notice', S12), sky = w('sky', S12), pl = w('please', S12), at = w('attack', S12);
    const nb = c.village.userData.board; const bw = nb.getWorldPosition(new THREE.Vector3()); const fwd = v(Math.sin(nb.rotation.y), 0, Math.cos(nb.rotation.y)); const side = v(fwd.z, 0, -fwd.x);
    c.farmers.forEach((p, i) => { const pos = bw.clone().addScaledVector(fwd, 2.6 + (i % 2) * 0.6).addScaledVector(side, (i - 1.5) * 1.15);
      const up = f >= sky - 4 && f < pl - 2, hide = f >= pl - 2;
      person(c, p, f, pos, faceTo(pos, bw) + (hide ? Math.PI : 0) * E(f, pl - 2, pl + 6), { b0: 15 + i * 12, tilt: up ? -0.55 : 0.05, look: up ? [0, 1] : [0, 0], mouth: hide ? 'smile' : up ? 'oh' : 'flat', eyeScale: up ? 1.3 : 1, arms: hide ? [-0.5, -0.5] : [0.5, 0.5] });
      if (!hide) fork(c, i, p, 'up'); else { c.forks[i].visible = true; c.forks[i].userData.hay.visible = false; const back = v(-Math.sin(p.rotation.y), 0, -Math.cos(p.rotation.y)); c.forks[i].position.copy(p.position).addScaledVector(back, 0.35).add(v(0, 0.2, 0)); c.forks[i].quaternion.identity(); } });
    sweatOn(c, f, c.farmers[1], sky);
    c.horse.visible = true; const hp = bw.clone().addScaledVector(fwd, 3.6).addScaledVector(side, 3.6); c.horse.position.copy(hp); c.horse.rotation.y = nb.rotation.y + Math.PI / 2 + 0.5; c.horse.userData.pose(f, 0, { blink: c.blinkAt(f, [at + 4, S12 + 30]), eyeScale: 1.1 });
    const pushIn = E(f, nt - 4, nt + 30) * (1 - E(f, sky - 8, sky + 4)); const back = E(f, sky - 8, sky + 4);
    const camP = lerpV(bw.clone().addScaledVector(fwd, 8.5).add(v(0, 2.4, 0)), bw.clone().addScaledVector(fwd, 4.4).add(v(0, 3.05, 0)), pushIn);
    const camB = bw.clone().addScaledVector(fwd, 10.5).addScaledVector(side, -1).add(v(0, 3.4, 0));
    const pos = lerpV(camP, camB, back), look = lerpV(bw.clone().add(v(0, 2.0 - (1 - pushIn) * 0.6, 0)), bw.clone().addScaledVector(fwd, 3).add(v(0, 1.4, 0)), back);
    const d = camAt(c, pos, look, 42, 0.02);
    return { set: 'village', focus: d, aperture: 0.6, shadowAt: bw };
  } },
];

export const XF = [[S3, 8], [S10, 8], [S11, 6], [S12, 6]];
