import * as THREE from 'three';
import * as U from './util.js';

// ---------------- timing from the narration ----------------
const V0 = 0.1; // voice starts 0.1 s in
const WORDS = (await (await fetch('./voice/words.json')).json()).map(w => ({ w: w.w.toLowerCase().replace(/[^a-z']/g, '').replace(/'/g, ''), s: w.s, e: w.e }));
const SENT = (await (await fetch('./voice/sentences.txt')).text()).trim().split('\n').map(l => +l.split('\t')[0]);
const F = s => Math.round((s + V0) * 30);
const S = i => F(SENT[i]);
// frame of the first occurrence of a word at/after frame `after`
const w = (word, after = 0) => { const x = WORDS.find(o => o.w === word && F(o.s) >= after); if (!x) { console.error('word not found', word, after); return after; } return F(x.s); };
const LAST = WORDS[WORDS.length - 1];
export const DURATION = F(LAST.e) + 16;

const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
function camAt(c, pos, look, fov, roll = 0) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; return c.cam.position.distanceTo(look); }
const lerpV = (a, b, t) => a.clone().lerp(b, t);

// ---------------- reusable posing ----------------
const KING = v(-15.6, 0.8, 4.0), QUEEN = v(-15.6, 0.8, 6.0);
function court(c, f, cheer = 0.3, royals = {}) {
  c.preset('day');
  c.crowd.userData.pose(f, { x: 0, z: 0 }, cheer);
  c.king.position.copy(KING); c.king.rotation.y = Math.PI / 2;
  c.queen.position.copy(QUEEN); c.queen.rotation.y = Math.PI / 2;
  c.posePerson(c.king, f, { blink: c.blinkAt(f, [40, 160, 300, 520, 700]), mouth: 'smile', ...(royals.king || {}) });
  c.posePerson(c.queen, f, { ph: 2, blink: c.blinkAt(f, [70, 210, 380, 610, 760]), mouth: 'smile', ...(royals.queen || {}) });
}
function onStage(c, y = 1.2) { c.balloon.position.set(0, y, 0); }
function cageIdle(c, f, o = {}) {
  const b = c.blinkAt;
  c.poseAnimal(c.sheep, f, { s: 1, blink: b(f, [20, 130, 260, 400, 560, 720, 900, 1100, 1300, 1500, 1700]), mouth: 'flat', look: [0, 0], ...(o.sheep || {}) });
  c.poseAnimal(c.duck, f, { s: 1, ph: 1.3, blink: b(f, [55, 190, 330, 480, 650, 820, 1010, 1220, 1420, 1640, 1830]), look: [0, 0], ...(o.duck || {}) });
  c.poseAnimal(c.rooster, f, { s: 1, ph: 2.1, blink: b(f, [90, 240, 370, 530, 700, 880, 1060, 1260, 1480, 1690, 1870]), look: [0, 0], ...(o.rooster || {}) });
}
function showBrothers(c, f, jp, ep, js = {}, es = {}) {
  c.joseph.visible = c.etienne.visible = true;
  c.joseph.position.copy(jp); c.etienne.position.copy(ep);
  c.joseph.rotation.y = js.ry ?? 0; c.etienne.rotation.y = es.ry ?? 0;
  c.posePerson(c.joseph, f, { blink: c.blinkAt(f, [35, 150, 290, 450, 610, 790, 960, 1150, 1330]), ...js });
  c.posePerson(c.etienne, f, { ph: 1.7, blink: c.blinkAt(f, [80, 200, 340, 500, 680, 850, 1030, 1220, 1390]), ...es });
}
// smoke streams from the braziers into the balloon neck
function smokeStreams(c, f, amount = 1, neckY = 6.4) {
  c.bigSmoke.visible = amount > 0;
  c.bigSmoke.children.forEach((p, i) => { const d = p.userData; const age = ((f / 46) + d.ph) % 1; const src = c.braziers[i % 2];
    const neck = v(d.x * 0.5, neckY, d.z * 0.5);
    const pos = lerpV(src, neck, U.smooth(age)); pos.x += Math.sin(age * Math.PI) * (i % 2 ? 0.8 : -0.8); pos.y += Math.sin(age * Math.PI) * 0.6;
    p.position.copy(pos); p.scale.setScalar(d.s * (0.25 + age * 0.65) * amount * (1 - Math.pow(age, 6))); });
}
function puffSmoke(c, f, center, spread = 3, n = 40) {
  c.bigSmoke.visible = true;
  c.bigSmoke.children.forEach((p, i) => { const d = p.userData; const age = ((f / 60) + d.ph) % 1; p.position.set(center.x + d.x * spread + age * 2.5, center.y + d.z * 0.8 + age * 2.5, center.z + d.z * spread * 0.5); p.scale.setScalar(d.s * (0.5 + age) * 0.8 * (1 - Math.pow(age, 5))); });
}
function starAt(c, f, f0, pos, size = 0.5) {
  const k = U.ramp(f, f0, f0 + 9); if (f < f0 || k >= 1) return;
  c.star.visible = true; c.star.position.copy(pos); c.star.quaternion.copy(c.cam.quaternion); c.star.rotateZ(f * 0.2);
  c.star.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3)));
}
function dustAt(c, f, f0, pos, size = 1) {
  const k = U.ramp(f, f0, f0 + 22); if (f < f0 || k >= 1) return; c.dust.visible = true;
  c.dust.children.forEach((p, i) => { const a = i / c.dust.children.length * Math.PI * 2; p.position.set(pos.x + Math.cos(a) * k * 1.6 * size, pos.y + 0.2 + k * 0.4, pos.z + Math.sin(a) * k * 1.6 * size); p.scale.setScalar(0.35 * size * (1 - k) + 0.05); });
}
function feathersAt(c, f, f0, pos) {
  const k = U.ramp(f, f0, f0 + 30); if (f < f0) return; c.feathers.visible = true;
  c.feathers.children.forEach((p, i) => { const a = i * 2.39; p.position.set(pos.x + Math.cos(a) * k * 0.9, pos.y + k * 0.5 - k * k * 0.8 + Math.sin(i) * 0.1, pos.z + Math.sin(a) * k * 0.5); p.rotation.set(f * 0.2 + i, i, f * 0.15); });
}
const flashIn = (f, a, n = 5) => Math.max(0, 1 - (f - a) / n);

// ---------------- shots ----------------
const S1 = S(1), S2 = S(2), S3 = S(3), S4 = S(4), S5 = S(5), S6 = S(6), S7 = S(7), S8 = S(8), S9 = S(9), S10 = S(10), S11 = S(11),
  S12 = S(12), S13 = S(13), S14 = S(14), S15 = S(15), S16 = S(16), S17 = S(17), S18 = S(18), S19 = S(19), S20 = S(20), S21 = S(21);
const HOOK = { fly: w('fly'), sheep: w('sheep'), duck: w('duck'), rooster: w('rooster') };
const SKYY = 430; // balloon altitude above the courtyard in the sky shots

export const SHOTS = [
  // 0 hook: launch, crane up to the cage, each animal reacts on its word
  { a: 0, b: S1, run(c, f) {
    court(c, f, U.smooth(U.ramp(f, HOOK.fly - 3, HOOK.fly + 12)), { king: { arms: [2.6, 0], spreadL: 0.3 }, queen: { arms: [0, 2.4] } });
    const rel = HOOK.fly - 3, t = U.ramp(f, rel, S1 + 20);
    const y = 1.2 + 30 * Math.pow(t, 1.4) + (f < rel ? Math.sin(f * 0.25) * 0.08 : 0);
    c.balloon.position.set(0, y, 0); c.balloon.rotation.set(Math.sin(f * 0.05) * 0.02, 0, Math.sin(f * 0.07) * 0.025);
    const env = c.balloon.userData.envelope, br = 1 + Math.sin(f * 0.18) * 0.008 + U.kick(f, rel, 10) * 0.05; env.scale.set(br, 2 - br, br);
    showBrothers(c, f, v(-2.3, 1.2, 2.9), v(2.3, 1.2, 2.9), { arms: [2.8, 2.8], hop: Math.max(0, Math.sin(f * 0.3)) * 0.1 * (f > rel ? 1 : 0) }, { arms: [2.8, 0.4], ph: 1 });
    const wv = E(f, rel - 6, rel + 34), push = U.smooth(U.ramp(f, rel + 34, S1));
    const cage = v(0, y, 0);
    const pos = lerpV(v(-3.2, 1.95, 19), cage.clone().add(v(1.3, 2.5 + push * 0.6, 5.0 - push * 0.8)), wv);
    const look = lerpV(v(0, 9.5, 0), cage.clone().add(v(0, 0.75, 0)), wv);
    const d = camAt(c, pos, look, U.lerp(52, 36, wv) - push * 2, -0.035 * wv);
    c.smoke.visible = true;
    c.smoke.children.forEach((b, i) => { const q = b.userData; const age = ((f / 70) + q.ph) % 1; const sx = i % 2 ? 3 : -3;
      b.position.set(sx + q.x * age * 1.5, 2 + age * 6, 0.9 + q.z * age * 1.2); b.scale.setScalar(q.s * 0.45 * (0.3 + age) * (1 - age * age)); b.visible = age < 0.97 && f < 75; });
    const kickAll = U.kick(f, rel, 7) * 0.12, scared = U.smooth(U.ramp(f, HOOK.rooster + 14, HOOK.rooster + 24));
    const crow = f >= HOOK.rooster - 1 && f < HOOK.rooster + 18;
    cageIdle(c, f, {
      sheep: { pop: U.kick(f, HOOK.sheep - 2, 6) * 1.2, squash: kickAll - U.kick(f, HOOK.sheep - 2, 5) * 0.12, mouth: (f >= HOOK.sheep - 2 && f < HOOK.sheep + 10) || scared > 0.5 ? 'oh' : 'flat',
        look: f < HOOK.sheep - 2 ? [0.6, -0.8] : (scared > 0.5 ? [0, -1] : [0.2, 0]), eyeScale: 1 + scared * 0.3, yaw: f < HOOK.sheep - 2 ? 0.4 : 0.15, tilt: scared * 0.35 },
      duck: { pop: U.kick(f, HOOK.duck - 2, 6) * 1.2, squash: kickAll - U.kick(f, HOOK.duck - 2, 5) * 0.12, open: f >= HOOK.duck - 1 && f < HOOK.duck + 8 ? 1 : 0,
        look: scared > 0.5 ? [0, -1] : (f < HOOK.duck - 2 ? [-0.5, -0.6] : [0.3, 0]), eyeScale: 1 + scared * 0.3, yaw: f < HOOK.duck - 2 ? -0.5 : 0, tilt: scared * 0.35 },
      rooster: { pop: U.kick(f, HOOK.rooster - 2, 6) * 1.3, squash: kickAll - U.kick(f, HOOK.rooster - 2, 5) * 0.14, open: crow ? 1 : 0, tilt: crow ? -0.45 : scared * 0.35,
        look: scared > 0.5 ? [0, -1] : [-0.3, 0], eyeScale: crow ? 0.6 : 1 + scared * 0.3, yaw: crow ? 0 : -0.2 } });
    c.flap(c.rooster, crow ? 0.4 + Math.sin(f * 1.4) * 0.4 : 0);
    const sw = U.pop(f, 24, 8); c.sweat.visible = f >= 24; c.sweat.scale.set(0.05 * sw, 0.08 * sw, 0.05 * sw); c.sweat.position.y = 0.22 - U.ramp(f, 32, 150) * 0.12;
    return { set: 'court', focus: d, aperture: U.lerp(0.35, 1.1, wv), shadowAt: v(0, Math.min(y, 20), 0), flash: U.ramp(f, S1 - 4, S1) * 0.9 };
  } },
  // 1 "You see, it's 1783, two French brothers ... taller than a house ... rises on smoke."
  { a: S1, b: S2, run(c, f) {
    court(c, f, 0.1); onStage(c); for (const a of [c.sheep, c.duck, c.rooster]) a.visible = false;
    const bro = w('brothers', S1), tall = w('taller', S1), smk = w('smoke', S1);
    const hipsJ = { arms: [-0.3, -0.3], spreadL: 0.7, spreadR: 0.7 };
    showBrothers(c, f, v(-1.15, 1.2, 3.3), v(1.15, 1.2, 3.3), { ...hipsJ, hop: U.kick(f, bro - 2, 6) * 0.25, mouth: 'smile' }, { ...hipsJ, hop: U.kick(f, bro + 2, 6) * 0.25, mouth: 'smile' });
    smokeStreams(c, f, U.smooth(U.ramp(f, S1, S1 + 20)));
    const up = E(f, tall - 4, tall + 36), push = U.ramp(f, S1, tall);
    const pos = lerpV(v(0, 3.0, 11.8 - push * 0.9), v(0, 4.2, 15), up);
    const look = lerpV(v(0, 2.75, 3), v(0, 12.5, 0), up);
    const d = camAt(c, pos, look, U.lerp(42, 56, up));
    const sq = U.kick(f, smk - 2, 8);
    c.balloon.userData.envelope.scale.set(1 + sq * 0.04, 1 - sq * 0.03, 1 + sq * 0.04);
    return { set: 'court', focus: d, aperture: U.lerp(0.6, 0.3, up), shadowAt: v(0, 4, 2), flash: flashIn(f, S1, 6) * 0.9 };
  } },
  // 2 "But nobody knows if you can even breathe up there."
  { a: S2, b: S3, run(c, f) {
    court(c, f, 0.05); onStage(c); for (const a of [c.sheep, c.duck, c.rooster]) a.visible = false;
    const br = w('breathe', S2), k = E(f, br - 3, br + 8) * (1 - E(f, br + 30, br + 40));
    showBrothers(c, f, v(-0.62, 1.2, 3.4), v(0.62, 1.2, 3.4), { tilt: -0.55, look: [0, 1], mouth: 'flat', yaw: f > br + 4 ? -0.5 : 0 },
      { tilt: -0.55 + k * 0.1, look: [0, 1], mouth: k > 0.3 ? 'flat' : 'oh', blink: k > 0.5 ? 1 : 0 });
    c.etienne.userData.body.scale.set(1 + k * 0.16, 1 + k * 0.05, 1 + k * 0.16);
    smokeStreams(c, f, 1);
    const d = camAt(c, v(0.2, 2.1, 8.4 - U.ramp(f, S2, S3) * 0.6), v(0, 3.7, 2.5), 48, 0.04);
    return { set: 'court', focus: 5.5, aperture: 0.45, shadowAt: v(0, 3, 2) };
  } },
  // 3 "So they pick a test crew."
  { a: S3, b: S4, run(c, f) {
    court(c, f, 0.1); onStage(c); for (const a of [c.sheep, c.duck, c.rooster]) a.visible = false;
    lineup(c, f, {});
    const t = U.ramp(f, S3, S4 + 10);
    showBrothers(c, f, v(-3.3, 1.2, 2.7), v(U.lerp(1.8, -1.2, t), 1.2, 1.25), { ry: 0.5, arms: [-0.4, -0.4] }, { walk: 1, ry: -Math.PI / 2, tilt: 0.35, look: [0, -1], arms: [-0.5, -0.5] });
    const d = camAt(c, v(0, 3.2, 13.0 - U.ramp(f, S3, S4) * 0.6), v(0, 2.2, 2), 44);
    return { set: 'court', focus: d, aperture: 0.7, shadowAt: v(0, 2, 2) };
  } },
  // 4-6 line-up: sheep (like us), duck (flies high), rooster (doesn't)
  { a: S4, b: S7, run(c, f) {
    court(c, f, 0.1); onStage(c); for (const a of [c.sheep, c.duck, c.rooster]) a.visible = false;
    lineup(c, f, { active: true });
    const lk = w('like', S4), us = w('us', S4);
    const same = f >= lk - 2 && f < S5;
    showBrothers(c, f, v(-2.55, 1.2, 2.45), v(3.6, 1.2, 1.0), { tilt: same ? 0.12 : 0, roll: same ? 0.18 : 0, blink: c.blinkAt(f, [us - 1]), arms: [-0.3, -0.3], spreadL: 0.7, spreadR: 0.7 }, { ry: -0.6 });
    const x = f < S5 - 6 ? -1.9 : f < S6 - 6 ? U.lerp(-1.9, 0, E(f, S5 - 6, S5 + 6)) : U.lerp(0, 1.5, E(f, S6 - 6, S6 + 6));
    const d = camAt(c, v(x + 0.2, 2.05, 5.7), v(x, 2.0, 2.4), 40);
    const fall = w('doesnt', S6);
    return { set: 'court', focus: d, aperture: 0.9, shadowAt: v(0, 2, 2), shake: f >= fall + 8 && f < fall + 15 ? 1 - (f - fall - 8) / 7 : 0 };
  } },
  // 7 "The king, the queen and a crowd of thousands pack the palace courtyard at Versailles."
  { a: S7, b: S8, run(c, f) {
    const kg = w('king', S7), qn = w('queen', S7), cr = w('crowd', S7);
    court(c, f, U.smooth(U.ramp(f, cr - 4, cr + 10)), { king: { arms: [U.pop(f, kg - 3, 8) * 2.6, 0], mouth: 'smile', hop: U.kick(f, kg - 3, 6) * 0.15 }, queen: { arms: [0, U.pop(f, qn - 3, 8) * 2.4], hop: U.kick(f, qn - 3, 6) * 0.15 } });
    onStage(c); cageIdle(c, f, {});
    showBrothers(c, f, v(-2.3, 1.2, 2.9), v(2.3, 1.2, 2.9), { arms: [2.6, 0] }, { arms: [0, 2.6] });
    const toQ = E(f, qn - 5, qn + 4), wide = E(f, cr - 4, cr + 40);
    const p1 = lerpV(v(-11.3, 2.6, 4.0), v(-11.3, 2.6, 6.0), toQ), l1 = lerpV(v(-15.6, 2.55, 4.0), v(-15.6, 2.55, 6.0), toQ);
    const pos = lerpV(p1, v(16, 24, 34), wide), look = lerpV(l1, v(-2, 3, -10), wide);
    const d = camAt(c, pos, look, U.lerp(34, 50, wide), 0.02);
    return { set: 'court', focus: d, aperture: U.lerp(0.9, 0.25, wide), shadowAt: lerpV(v(-15, 1, 5), v(0, 1, -8), wide) };
  } },
  // 8a brothers feed the fire straw and wool ... convinced
  { a: S8, b: w('convinced', S8) + 12, run(c, f) {
    court(c, f, 0.2); onStage(c); cageIdle(c, f, { sheep: { look: [0, -1], tilt: 0.3 }, duck: { look: [0, -1] }, rooster: { look: [0, -1] } });
    const st = w('straw', S8), wl = w('wool', S8), cv = w('convinced', S8);
    const toss = (o, from, to, f0) => { const k = U.ramp(f, f0 - 10, f0 + 4); o.visible = f >= f0 - 10 && k < 1; const p = lerpV(from, to, k); p.y += Math.sin(k * Math.PI) * 1.4; o.position.copy(p); o.rotation.set(f * 0.3, f * 0.2, 0); };
    const J = v(-1.9, 1.2, 2.5), Et = v(1.9, 1.2, 2.5);
    toss(c.straw[0], J.clone().add(v(-0.4, 1.5, 0)), c.braziers[0], st); toss(c.wool[0], Et.clone().add(v(0.4, 1.5, 0)), c.braziers[1], wl);
    toss(c.straw[1], J.clone().add(v(-0.4, 1.5, 0)), c.braziers[0], wl + 12); toss(c.wool[1], Et.clone().add(v(0.4, 1.5, 0)), c.braziers[1], st + 22);
    const thr = (f0) => U.kick(f, f0 - 12, 6) * 2.2;
    const nod = f >= cv - 2 ? 1 : 0;
    showBrothers(c, f, J, Et, { ry: -0.7, arms: [thr(st) + thr(wl + 12), 0], blink: nod, tilt: nod * 0.15 + Math.sin(f * 0.5) * 0.06 * nod, mouth: 'smile' },
      { ry: 0.7, arms: [0, thr(wl) + thr(st + 22)], blink: nod, tilt: nod * 0.15 + Math.sin(f * 0.5 + 1) * 0.06 * nod, mouth: 'smile' });
    smokeStreams(c, f, 1 + U.kick(f, st + 4, 10) * 0.6 + U.kick(f, wl + 4, 10) * 0.6);
    const d = camAt(c, v(0, 3.8, 15.0 - U.ramp(f, S8, cv) * 1.2), v(0, 3.4, 1), 48);
    return { set: 'court', focus: d, aperture: 0.45, shadowAt: v(0, 3, 1) };
  } },
  // 8b ... it's the smoke that does the lifting: the royals in the smoke
  { a: w('convinced', S8) + 12, b: S9, run(c, f) {
    court(c, f, 0.1, { king: { blink: 0.55, mouth: 'flat', tilt: 0.1 }, queen: { arms: [2.2 + Math.sin(f * 0.9) * 0.4, 0], spreadL: 0.4, mouth: f % 40 < 8 ? 'oh' : 'flat', blink: 0.4 } });
    onStage(c); cageIdle(c, f, {});
    puffSmoke(c, f, v(-14.2, 3.4, 4.6), 1.4); c.bigSmoke.children.forEach(p => p.scale.multiplyScalar(0.45));
    const d = camAt(c, v(-10.2, 2.8, 6.4), v(-15.6, 2.7, 5.0), 44, -0.04);
    return { set: 'court', focus: d, aperture: 0.35, shadowAt: v(-15, 1, 5) };
  } },
  // 9a "The ropes let go ..."
  { a: S9, b: w('farmyard', S9) - 2, run(c, f) {
    const go = w('go', S9);
    court(c, f, U.smooth(U.ramp(f, go, go + 10)));
    const rise = U.easeIn(U.ramp(f, go, go + 60), 1.8) * 16; onStage(c, 1.2 + rise);
    cageIdle(c, f, { sheep: { look: [0, -1], tilt: 0.3, eyeScale: 1.25, mouth: 'oh' }, duck: { look: [0, -1], eyeScale: 1.25 }, rooster: { look: [0, -1], eyeScale: 1.25 } });
    c.tethers.forEach(t => { const top = c.balloon.position.clone().add(v(t.sx * 0.9, 0.5, -0.4)); const bot = t.post.position.clone().add(v(0, 0.4, 0));
      const freed = f >= go; const end = freed ? top.clone().add(v(t.sx * 0.3, -1.5, 0)) : bot; const len = top.distanceTo(end);
      t.r.position.copy(top).add(end).multiplyScalar(0.5); t.r.scale.set(1, len, 1); t.r.lookAt(top); t.r.rotateX(Math.PI / 2); t.r.visible = true; });
    showBrothers(c, f, v(-2.6, 1.2, 1.2), v(2.6, 1.2, 1.2), { arms: [f >= go ? 2.8 : 0.6, 0], ry: 0.4, tilt: -0.3 * U.ramp(f, go, go + 10), look: [0, 1] }, { arms: [0, f >= go ? 2.8 : 0.6], ry: -0.4, tilt: -0.3 * U.ramp(f, go, go + 10), look: [0, 1] });
    const up = E(f, go, go + 40);
    const d = camAt(c, v(3.0, 2.3, 8.5), lerpV(v(0, 2.6, 0), v(0, 7.5, 0), up), 46);
    return { set: 'court', focus: d, aperture: 0.5, shadowAt: v(0, 3, 0), shake: f >= go && f < go + 6 ? 1 - (f - go) / 6 : 0 };
  } },
  // 9b "... the farmyard climbs fifteen hundred feet over the palace." aerial
  { a: w('farmyard', S9) - 2, b: S10, run(c, f, l) {
    court(c, f, 0.6);
    const t = U.ramp(f, w('farmyard', S9) - 2, S10 + 6), y = U.lerp(170, 405, U.smooth(t));
    c.balloon.position.set(0, y, 0); c.balloon.rotation.set(0, 0, Math.sin(f * 0.06) * 0.03);
    cageIdle(c, f, { sheep: { look: [0, 1], tilt: -0.5, eyeScale: 1.2 }, duck: { look: [0.3, 1], tilt: -0.5 }, rooster: { look: [-0.3, 1], tilt: -0.5 } });
    c.FOG.near = 600; c.FOG.far = 3200;
    const d = camAt(c, v(7, y + 24, 15), v(0, y - 6, -6), 50, 0.05);
    return { set: 'court', focus: d, aperture: 0.35, shadowAt: v(0, y, 0) };
  } },
  // 10 "Eight minutes later, it comes down in a forest two miles away."
  { a: S10, b: S11, run(c, f) {
    c.preset('forest'); const O = c.FOREST, aw = w('away', S10), land = aw - 2;
    const y = f < land ? U.lerp(40, 0, U.smooth(U.ramp(f, S10 - 4, land))) : 0;
    c.balloon.position.set(O.x, y, O.z); c.balloon.rotation.set(0, 0.6, 0);
    const col = E(f, land, land + 16), env = c.balloon.userData.envelope;
    env.scale.set(1 + col * 0.35, 1 - col * 0.6, 1 + col * 0.35); env.position.set(col * 2.5, 5.2 - col * 2.8, 0); env.rotation.z = -col * 0.55;
    cageIdle(c, f, { sheep: { eyeScale: 1.2, mouth: 'oh', squash: -U.kick(f, land, 6) * 0.2 }, duck: { squash: -U.kick(f, land, 6) * 0.2 }, rooster: { squash: -U.kick(f, land, 6) * 0.2 } });
    dustAt(c, f, land, v(O.x, 0, O.z), 1.6);
    const d = camAt(c, v(O.x + 13, 2.0, O.z + 21), v(O.x, y + 5 - col * 2, O.z), 50, -0.03);
    return { set: 'forest', focus: d, aperture: 0.45, shadowAt: v(O.x, 2, O.z), shake: f >= land && f < land + 7 ? 1.4 * (1 - (f - land) / 7) : 0 };
  } },
  // 11 "The scientists sprint over."
  { a: S11, b: S12, run(c, f) {
    c.preset('forest'); const O = c.FOREST; landed(c, f);
    const t = U.ramp(f, S11, S12), x = U.lerp(-34, -22, t);
    showBrothers(c, f, v(O.x + x, 0, O.z + 6), v(O.x + x - 1.9, 0, O.z + 5.2), { run: 1, ry: Math.PI / 2, mouth: 'flat', eyeScale: 1.2 }, { run: 1, ry: Math.PI / 2, ph: 1.4, mouth: 'oh', eyeScale: 1.2 });
    const d = camAt(c, v(O.x + x + 1.5, 1.6, O.z + 12.5), v(O.x + x - 0.4, 1.4, O.z + 5.6), 38);
    return { set: 'forest', focus: d, aperture: 0.9, shadowAt: v(O.x + x, 1, O.z + 6) };
  } },
  // 12-14 the check: sheep fine, duck fine, rooster's wing hurt (locked framing, push to each)
  { a: S12, b: S15, run(c, f) {
    c.preset('forest'); const O = c.FOREST; landed(c, f, true);
    const wd = w('wing', S14), hurt = w('hurt', S14);
    cageIdle(c, f, { sheep: { mouth: 'smile', blink: c.blinkAt(f, [S12 + 8, S12 + 14]), pop: U.kick(f, S12 + 3, 6) },
      duck: { open: f >= S13 + 4 && f < S13 + 12 ? 1 : 0, pop: U.kick(f, S13 + 3, 6), look: [0.2, 0] },
      rooster: { blink: f >= S14 ? 0.45 : 0, tilt: f >= hurt - 2 ? 0.35 : 0, look: f >= wd - 2 ? [0.6, -0.7] : [0, 0], yaw: f >= wd - 2 ? 0.4 : 0 } });
    c.rooster.position.set(0.5, 0.74, 0.62); c.rooster.rotation.y = -0.55; c.rooster.userData.wings[1].rotation.z = f >= wd - 2 ? -0.55 : -0.25;
    showBrothers(c, f, v(O.x - 1.6, 0, O.z + 1.4), v(O.x + 2.0, 0, O.z + 1.2), { ry: 0.7, tilt: 0.35, look: [0.5, -0.6] }, { ry: -0.8, tilt: 0.35, look: [-0.5, -0.6], mouth: f >= hurt ? 'oh' : 'smile' });
    const tx = f < S13 ? 0.0 : f < S14 ? -0.5 : 0.5;
    const ease = f < S13 ? 1 : f < S14 ? E(f, S13 - 4, S13 + 6) : E(f, S14 - 4, S14 + 6);
    const prevX = f < S13 ? 0 : f < S14 ? 0.0 : -0.5; const x = U.lerp(prevX, tx, ease);
    const loc = c.balloon.position;
    const d = camAt(c, v(loc.x + x + 0.5, 2.2, loc.z + 4.0), v(loc.x + x, 1.05, loc.z + 0.2), 34);
    return { set: 'forest', focus: d, aperture: 0.9, shadowAt: v(loc.x, 1, loc.z) };
  } },
  // 15 "So, does the sky break birds?"
  { a: S15, b: S16, run(c, f) {
    c.preset('forest'); const O = c.FOREST; landed(c, f, true); cageIdle(c, f, {});
    showBrothers(c, f, v(O.x - 3, 0, O.z + 2.5), v(O.x + 2.0, 0, O.z + 1.2), { tilt: -0.6, look: [0, 1], mouth: 'flat', eyeScale: 1.15 }, { ry: -0.8 });
    c.joseph.userData.head.rotation.z = Math.sin(f * 0.12) * 0.05;
    const d = camAt(c, v(O.x - 2.55, 1.55, O.z + 4.5 - U.ramp(f, S15, S16) * 0.5), v(O.x - 3, 2.5, O.z + 2.5), 42, -0.12);
    return { set: 'forest', focus: d, aperture: 0.8, shadowAt: v(O.x - 3, 1, O.z + 2.5) };
  } },
  // 16 "Well, the smoke never mattered." (diagram)
  { a: S16, b: S17, run(c, f) {
    c.preset('studio'); const O = c.STUDIO, st = c.studio.userData; const nv = w('never', S16);
    c.poseParticles(c.studio, f, 0); st.hot.visible = false;
    c.bigSmoke.visible = true; const gone = E(f, nv, nv + 10);
    c.bigSmoke.children.forEach((p, i) => { const d = p.userData; p.position.set(O.x + d.x * 3, O.y + 9 + 7 + d.z * 3 + Math.sin(f * 0.05 + i) * 0.5, O.z - 1.5 - Math.abs(d.z) * 1.5); p.scale.setScalar(d.s * 1.3 * (1 - gone)); });
    starAt(c, f, nv + 6, v(O.x, O.y + 16, O.z + 1), 1.2);
    const d = camAt(c, v(O.x, 11, O.z + 36), v(O.x, 11.5, O.z), 44);
    return { set: 'studio', focus: d, aperture: 0.0, shadowAt: v(O.x, 8, O.z) };
  } },
  // 17 "It's the heat."
  { a: S17, b: S18, run(c, f) {
    c.preset('studio'); const O = c.STUDIO, st = c.studio.userData; const ht = w('heat', S17);
    st.flame.visible = f >= ht - 4; st.flame.scale.setScalar(U.pop(f, ht - 4, 7) * (1 + Math.sin(f * 0.8) * 0.06));
    st.hot.visible = f >= ht; c.poseParticles(c.studio, f, U.ramp(f, ht, ht + 20));
    const d = camAt(c, v(O.x, 10, O.z + 34 - U.ramp(f, S17, S18) * 3), v(O.x, 11, O.z), 44);
    return { set: 'studio', focus: d, aperture: 0, shadowAt: v(O.x, 8, O.z) };
  } },
  // 18a "Hot air spreads out," close on the wall: hot spread inside, cool packed outside
  { a: S18, b: w('weighs', S18) - 4, run(c, f) {
    c.preset('studio'); const O = c.STUDIO, st = c.studio.userData; st.flame.visible = true; st.flame.scale.setScalar(1 + Math.sin(f * 0.8) * 0.06);
    c.poseParticles(c.studio, f, 1);
    const d = camAt(c, v(O.x + 3.0 + U.ramp(f, S18, S18 + 80) * 1.0, 13, O.z + 10), v(O.x + 4.6, 13.2, O.z - 1.5), 42);
    return { set: 'studio', focus: d, aperture: 0.2, shadowAt: v(O.x, 8, O.z) };
  } },
  // 18b "... weighs less than the cool air around it," the balloon floats up through the cool air
  { a: w('weighs', S18) - 4, b: w('like', S18) - 3, run(c, f) {
    c.preset('studio'); const O = c.STUDIO, st = c.studio.userData; st.flame.visible = true; st.flame.scale.setScalar(1 + Math.sin(f * 0.8) * 0.06);
    const a = w('weighs', S18) - 4, rise = U.smooth(U.ramp(f, a + 6, w('like', S18))) * 5;
    st.balloon.position.y = 2 + rise; c.poseParticles(c.studio, f, 1, rise);
    const d = camAt(c, v(O.x, 12 + rise * 0.4, O.z + 46), v(O.x, 13 + rise * 0.6, O.z), 46);
    return { set: 'studio', focus: d, aperture: 0, shadowAt: v(O.x, 8, O.z) };
  } },
  // 18c "... like a bubble rising in a pot of soup." whip pan to the pot
  { a: w('like', S18) - 3, b: S19, run(c, f) {
    c.preset('studio'); const O = c.STUDIO, st = c.studio.userData; st.flame.visible = true; st.balloon.position.y = 7; c.poseParticles(c.studio, f, 1, 5);
    const a = w('like', S18) - 3, bub = w('bubble', S18), sp = w('soup', S18);
    const wp = E(f, a, a + 9);
    const pos = lerpV(v(O.x, 14, O.z + 46), v(O.x + 30, 6.6, O.z + 9.5), wp), look = lerpV(v(O.x, 15, O.z), v(O.x + 30, 4.7, O.z), wp);
    const d = camAt(c, pos, look, U.lerp(46, 40, wp), Math.sin(wp * Math.PI) * 0.08);
    st.bubbles.forEach((b, i) => { if (i === 0) { const k = U.ramp(f, bub - 6, sp + 2); b.visible = k < 1; b.position.set(Math.sin(f * 0.3) * 0.12, U.lerp(3.3, 5.45, U.smooth(k)), 0.4); b.scale.setScalar(U.lerp(0.7, 1.25, k)); }
      else { const k = ((f / 40) + i * 0.21) % 1; b.position.set(Math.cos(i * 2) * 1.0, U.lerp(3.2, 5.4, k), Math.sin(i * 2) * 0.8); b.scale.setScalar(0.35 * (1 - k * 0.3)); } });
    starAt(c, f, sp + 2, v(O.x + 30, 5.9, O.z + 0.4), 0.7);
    return { set: 'studio', focus: d, aperture: wp > 0.5 ? 0.4 : 0, shadowAt: v(O.x + 30, 3, O.z), mblur: Math.sin(wp * Math.PI) };
  } },
  // 19 "And fifteen hundred feet is nothing to a rooster." (in the sky, rooster on the rim)
  { a: S19, b: S20, run(c, f) {
    court(c, f, 0); c.balloon.position.set(0, SKYY, 0); c.balloon.rotation.set(0, 0, Math.sin(f * 0.06) * 0.02);
    const nt = w('nothing', S19);
    c.rooster.position.set(0.55, 0.74, 0.55); c.rooster.rotation.y = -0.6;
    cageIdle(c, f, { sheep: { look: [0.6, 0], yaw: 0.35, mouth: 'flat' }, duck: { look: [0.8, 0.2], yaw: 0.4 },
      rooster: { blink: 0.5, open: f >= nt - 2 && f < nt + 18 ? 1 : 0, tilt: f >= nt - 2 && f < nt + 18 ? -0.35 : 0.05 } });
    c.flap(c.rooster, f >= nt && f < nt + 20 ? 0.8 : 0);
    const b = c.balloon.position;
    const d = camAt(c, v(b.x + 1.6, b.y + 2.3, b.z + 4.6 - U.ramp(f, S19, S20) * 0.6), v(b.x + 0.4, b.y + 1.15, b.z), 38, 0.03);
    return { set: 'sky', focus: d, aperture: 0.9, shadowAt: v(b.x, b.y, b.z) };
  } },
  // 20 "So what happened to his wing?" (forest, close on the bandage)
  { a: S20, b: S21, run(c, f) {
    c.preset('forest'); landed(c, f, true);
    cageIdle(c, f, { rooster: { blink: 0.4, look: [0.7, -0.8], yaw: 0.5, tilt: 0.3 }, sheep: { look: [0.8, 0], yaw: 0.3 } });
    c.rooster.position.set(0.5, 0.74, 0.62); c.rooster.rotation.y = -0.55; c.rooster.userData.wings[1].rotation.z = -0.55;
    const wp = new THREE.Vector3(); c.rooster.userData.wings[1].getWorldPosition(wp);
    const d = camAt(c, wp.clone().add(v(1.9, 0.75, 2.2 - U.ramp(f, S20, S21) * 0.5)), wp.clone().add(v(-0.25, 0.2, 0)), 32, 0.05);
    return { set: 'forest', focus: d, aperture: 1.1, shadowAt: wp };
  } },
  // 21 "The sheep had kicked him." (flashback in the sky, white flash in)
  { a: S21, b: 99999, run(c, f) {
    court(c, f, 0); c.balloon.position.set(0, SKYY, 0);
    const kk = w('kicked', S21);
    const sw = E(f, kk - 3, kk + 1) * (1 - E(f, kk + 6, kk + 16));
    c.hoof.visible = f >= kk - 4 && f < kk + 16; c.hoof.rotation.set(0, 0, 0); c.hoof.rotation.x = -sw * 2.3; c.hoof.rotation.z = sw * 0.9;
    const hit = f >= kk;
    cageIdle(c, f, { sheep: { blink: f < kk - 2 ? 0.45 : 0, look: f < kk + 10 ? [1, 0] : [-0.8, 0.6], yaw: f < kk + 10 ? 0.6 : -0.5, mouth: 'flat' },
      rooster: { squash: -U.kick(f, kk, 5) * 0.3, eyeScale: hit ? 1.4 : 1, open: hit && f < kk + 10 ? 1 : 0, look: [-0.6, 0] }, duck: { look: [0.5, 0], eyeScale: hit ? 1.3 : 1 } });
    c.rooster.position.x = 0.5 + U.kick(f, kk, 8) * 0.25; c.rooster.rotation.z = -U.kick(f, kk, 8) * 0.4;
    const rp = new THREE.Vector3(); c.rooster.getWorldPosition(rp);
    starAt(c, f, kk, rp.clone().add(v(-0.15, 0.6, 0.35)), 0.45);
    feathersAt(c, f, kk, rp.clone().add(v(0, 0.6, 0.2)));
    const b = c.balloon.position;
    const d = camAt(c, v(b.x + 1.0, b.y + 2.0, b.z + 3.7), v(b.x + 0.25, b.y + 1.0, b.z), 36, -0.03);
    return { set: 'sky', focus: d, aperture: 0.9, shadowAt: v(b.x, b.y, b.z), flash: flashIn(f, S21, 6), shake: f >= kk && f < kk + 7 ? 1 - (f - kk) / 7 : 0, shakeScale: 0.6 };
  } },
];

// ground line-up on the stage deck
function lineup(c, f, o) {
  const A = [[c.gSheep, -1.9, 'sheep'], [c.gDuck, 0, 'duck'], [c.gRooster, 1.5, 'rooster']];
  for (const [a, x] of A) { a.visible = true; a.position.set(x, 1.2, 2.4); a.rotation.set(0, 0, 0); }
  const b = c.blinkAt;
  if (!o.active) {
    c.poseAnimal(c.gSheep, f, { s: 1, look: [0.4, 0.6], tilt: -0.2, blink: b(f, [S3 + 10]), mouth: 'flat' });
    c.poseAnimal(c.gDuck, f, { s: 1, ph: 1, look: [0.5, 0.6], tilt: -0.2, blink: b(f, [S3 + 20]) });
    c.poseAnimal(c.gRooster, f, { s: 1, ph: 2, look: [0.3, 0.6], tilt: -0.2, blink: b(f, [S3 + 5]) });
    return;
  }
  const sh = w('sheep', S4), lk = w('like', S4), us = w('us', S4), dk = w('duck', S5), fl = w('flies', S5), rs = w('rooster', S6), dn = w('doesnt', S6);
  const same = f >= lk - 2 && f < S5;
  c.poseAnimal(c.gSheep, f, { s: 1, pop: U.kick(f, sh - 2, 6) * 1.2, squash: -U.kick(f, sh - 2, 5) * 0.12, mouth: 'flat', tilt: same ? 0.12 : 0, roll: same ? -0.18 : 0, blink: b(f, [us - 1, S4 + 4]), look: [0.3, 0] });
  // duck: flap and hover on "flies high"
  const hov = E(f, fl - 2, fl + 10) * (1 - E(f, S6 - 4, S6 + 8));
  c.gDuck.position.y = 1.2 + hov * 0.9 + Math.sin(f * 0.4) * 0.05 * hov;
  c.flap(c.gDuck, hov > 0.01 ? 0.5 + Math.sin(f * 1.7) * 0.7 : 0);
  c.poseAnimal(c.gDuck, f, { s: 1, ph: 1, pop: U.kick(f, dk - 2, 6) * 1.2, squash: -U.kick(f, dk - 2, 5) * 0.12, open: f >= dk - 1 && f < dk + 7 ? 1 : 0, blink: b(f, [dk + 9]), look: [0, 0] });
  // rooster: hop, flap, faceplant on "doesn't"
  const jump = U.ramp(f, dn - 2, dn + 8);
  const air = f >= dn - 2 && f < dn + 8 ? Math.sin(jump * Math.PI) * 0.45 : 0;
  const plant = E(f, dn + 4, dn + 9);
  c.gRooster.position.y = 1.2 + air; c.gRooster.rotation.x = plant * 1.4; c.gRooster.position.z = 2.4 + plant * 0.35;
  c.flap(c.gRooster, f >= dn - 4 && f < dn + 8 ? 0.4 + Math.sin(f * 2.2) * 0.8 : plant * 1.2);
  c.poseAnimal(c.gRooster, f, { s: 1, ph: 2, pop: U.kick(f, rs - 2, 6) * 1.2, squash: -U.kick(f, rs - 2, 5) * 0.12, open: f >= rs - 1 && f < rs + 6 ? 1 : 0, blink: plant > 0.5 ? 1 : b(f, [rs + 10]), eyeScale: f >= dn - 4 && plant < 0.5 ? 1.3 : 1 });
  c.gRooster.rotation.x = plant * 1.4; c.gRooster.scale.set(1, 1, 1);
  starAt(c, f, dn + 8, v(1.5, 1.55, 3.0), 0.5); dustAt(c, f, dn + 8, v(1.5, 1.2, 2.8), 0.6);
}

// cage landed in the forest clearing, envelope draped over the trees behind
function landed(c, f, bandage = false) {
  const O = c.FOREST; c.balloon.position.set(O.x, 0, O.z); c.balloon.rotation.set(0, 0.6, 0);
  const env = c.balloon.userData.envelope; env.scale.set(1.35, 0.4, 1.35); env.position.set(2.5, 2.4, 0); env.rotation.z = -0.55;
  c.rooster.userData.bandage.visible = bandage; c.rooster.userData.bandage.userData.sling.visible = bandage;
  if (!bandage) return;
}

// cross-dissolves at place changes: [first frame of the new shot, length]
export const XF = [[S10, 8], [S16, 8], [S19, 8], [S20, 6]];
