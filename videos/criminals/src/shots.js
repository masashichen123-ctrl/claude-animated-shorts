import * as THREE from 'three';
import * as U from './util.js';

// ---------------- timing from the narration ----------------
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

const KING = v(-15.6, 0.8, 4.0), QUEEN = v(-15.6, 0.8, 6.0);
function court(c, f, cheer = 0.2, royals = {}) {
  c.preset('day'); c.crowd.userData.pose(f, { x: 0, z: 0 }, cheer);
  c.king.position.copy(KING); c.king.rotation.y = Math.PI / 2; c.queen.position.copy(QUEEN); c.queen.rotation.y = Math.PI / 2;
  c.posePerson(c.king, f, { blink: c.blinkAt(f, [40, 160, 300, 450, 600, 740]), mouth: 'smile', ...(royals.king || {}) });
  c.posePerson(c.queen, f, { ph: 2, blink: c.blinkAt(f, [70, 210, 380, 520, 690]), mouth: 'smile', ...(royals.queen || {}) });
}
function person(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.posePerson(p, f, { blink: c.blinkAt(f, [st.b0 ?? 25, (st.b0 ?? 25) + 120, (st.b0 ?? 25) + 260, (st.b0 ?? 25) + 410, (st.b0 ?? 25) + 590, (st.b0 ?? 25) + 760, (st.b0 ?? 25) + 930, (st.b0 ?? 25) + 1110, (st.b0 ?? 25) + 1300, (st.b0 ?? 25) + 1480]), ...st }); }
const faceDir = d => Math.atan2(d.x, d.z);
function starAt(c, f, f0, pos, size = 0.5) { const k = U.ramp(f, f0, f0 + 9); if (f < f0 || k >= 1) return; c.star.visible = true; c.star.position.copy(pos); c.star.quaternion.copy(c.cam.quaternion); c.star.rotateZ(f * 0.2); c.star.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function steamAt(c, f, f0, pos, size = 0.5) { const k = U.ramp(f, f0, f0 + 20); if (f < f0 || k >= 1) return; c.dust.visible = true;
  c.dust.children.forEach((p, i) => { const a = i / c.dust.children.length * Math.PI * 2; p.position.set(pos.x + Math.cos(a) * k * 0.5 * size, pos.y + k * 1.2 * size, pos.z + Math.sin(a) * k * 0.5 * size); p.scale.setScalar(0.25 * size * (1 - k) + 0.03); }); }
function sweatOn(c, f, p, f0) { const sw = U.pop(f, f0, 8); if (f < f0) return; c.sweat.visible = true; p.userData.head.add(c.sweat); c.sweat.position.set(0.3, 0.2, 0.15); c.sweat.scale.set(0.06 * sw, 0.1 * sw, 0.06 * sw); }

// ---------------- balloon over Paris ----------------
const SKY = v(0, 280, 0);
const AR = 0.9, AM = 0.9 + Math.PI; // where the scientist (feeds fire, faces in) and the marquis (faces out) stand
const ring = (b, a, r = 2.6, y = 3.6) => b.clone().add(v(Math.cos(a) * r, y, Math.sin(a) * r));
function flight(c, f, b, o = {}) {
  c.preset('day'); c.FOG.near = 600; c.FOG.far = 3500;
  c.balloon.position.copy(b); c.balloon.rotation.set(0, 0, Math.sin(f * 0.05) * 0.012);
  c.gallery.userData.flame.scale.setScalar((o.flame ?? 1) * (1 + Math.sin(f * 0.9) * 0.08));
  c.gallery.userData.light.intensity = 3 * (o.flame ?? 1);
  const rp = ring(b, AR), mp = ring(b, AM);
  const inR = v(-Math.cos(AR), 0, -Math.sin(AR)), outM = v(Math.cos(AM), 0, Math.sin(AM));
  person(c, c.rozier, f, rp, faceDir(inR), { arms: [1.0, 1.0], ...(o.rozier || {}) });
  person(c, c.marquis, f, mp, o.marquisIn ? faceDir(outM.clone().negate()) : faceDir(outM), { b0: 60, ...(o.marquis || {}) });
  // pitchfork: from the scientist's hands into the fire basket, thrusting on the given frames
  const hands = rp.clone().add(inR.clone().multiplyScalar(0.45)).add(v(0, 1.25, 0));
  const fire = b.clone().add(v(0, 4.6, 0)); const dir = fire.clone().sub(hands).normalize();
  let k = 0; for (const t of (o.thrusts || [])) k = Math.max(k, U.kick(f, t, 6));
  c.fork.visible = true; c.fork.position.copy(hands).addScaledVector(dir, -0.2 + k * 0.6);
  c.fork.quaternion.setFromUnitVectors(v(0, 1, 0), dir); c.fork.userData.hay.visible = k < 0.3;
  return { rp, mp, inR, outM, hands };
}
// burns on the envelope above the marquis
const BURNS = [[AM + 0.12, 2.4], [AM - 0.15, 3.1], [AM + 0.05, 3.9], [AM + 0.25, 4.6], [AM - 0.28, 4.4]];
const PROF = [[1.6, 0], [2.4, 1.0], [3.6, 2.6], [4.9, 5], [5.7, 7.6]];
const prof = y => { for (let i = 1; i < PROF.length; i++) if (y <= PROF[i][1]) { const t = (y - PROF[i - 1][1]) / (PROF[i][1] - PROF[i - 1][1]); return PROF[i - 1][0] + (PROF[i][0] - PROF[i - 1][0]) * t; } return 5.7; };
function burns(c, f, show = [], out = []) {
  c.burns.visible = true; const env = c.balloon.userData.envelope;
  c.burns.children.forEach((bn, i) => { const [a, y] = BURNS[i]; c.placeBurn(bn, env, a, y, prof(y) + 0.28);
    const s = U.pop(f, show[i] ?? 99999, 7); const o = out[i] !== undefined ? 1 - E(f, out[i], out[i] + 6) : 1;
    bn.scale.setScalar(s * (0.85 + 0.15 * o) * 1.3); bn.userData.fl.visible = o > 0.05; bn.userData.fl.scale.setScalar(o * (1 + Math.sin(f * 0.9 + i) * 0.2)); bn.userData.ring.material.emissiveIntensity = 0.2 + 1.1 * o; });
}
const burnPos = (c, i) => { const [a, y] = BURNS[i]; return c.balloon.position.clone().add(v(Math.cos(a) * (prof(y) + 0.1), 5.2 + y, Math.sin(a) * (prof(y) + 0.1))); };

// ---------------- shots ----------------
const S1 = S(1), S2 = S(2), S3 = S(3), S4 = S(4), S5 = S(5), S6 = S(6), S7 = S(7), S8 = S(8), S9 = S(9), S10 = S(10), S11 = S(11), S12 = S(12), S13 = S(13);
const FORK1 = w('forking', S7), STRAW = w('straw', S7);
const THRUSTS = [FORK1, STRAW, STRAW + 36, STRAW + 72, S8 + 10];
const DABS = [w('dabs', S12) - 2, w('dabs', S12) + 16, w('flames', S12) + 10, w('while', S12) + 20, w('feeding', S12) + 18];
const FAST = Array.from({ length: 10 }, (_, i) => S12 + 70 + i * 14);

export const SHOTS = [
  // 0 hook: the king points, whip to the two prisoners on the stage, who look up at the balloon
  { a: 0, b: S1, run(c, f) {
    const kg = w('king'), fly = w('fly'), cr = w('criminals');
    court(c, f, 0.1, { king: { arms: [U.pop(f, kg - 2, 8) * 1.4, 0], spreadL: -0.2, hop: U.kick(f, kg - 2, 6) * 0.1 } });
    c.balloon.position.set(0, 1.2, 0);
    const scared = f >= cr - 2;
    for (const [p, x, ph] of [[c.prisonA, -0.9, 0], [c.prisonB, 0.9, 1.2]]) person(c, p, f, v(x, 1.2, 3.6), 0, { ph, tilt: f >= fly - 2 && !scared ? -0.5 : 0, look: f >= fly - 2 && !scared ? [0, 1] : (scared ? [x > 0 ? -1 : 1, 0] : [0, 0]), yaw: scared ? (x > 0 ? -0.5 : 0.5) : 0, mouth: scared ? 'oh' : 'flat', eyeScale: scared ? 1.3 : 1 });
    sweatOn(c, f, c.prisonA, cr + 2);
    const wp = E(f, 38, 50);
    const pos = lerpV(v(-11.3, 2.6, 4.6), v(0, 3.0, 9.8 - U.ramp(f, 50, S1) * 1.2), wp), look = lerpV(v(-15.6, 2.55, 4.1), v(0, 2.7 + (f >= fly - 2 && f < cr ? 0.6 : 0) * E(f, fly - 2, fly + 8), 3.6), wp);
    const d = camAt(c, pos, look, U.lerp(36, 40, wp), Math.sin(wp * Math.PI) * 0.06);
    return { set: 'court', focus: d, aperture: 0.6, shadowAt: lerpV(v(-15, 1, 5), v(0, 2, 2), wp), flash: U.ramp(f, S1 - 4, S1) * 0.9 };
  } },
  // 1 recap: the first flight, the sheep, duck and rooster in the cage
  { a: S1, b: S2, run(c, f) {
    court(c, f, 0); c.gallery.visible = false; c.balloon.userData.cage.forEach(m => m.visible = true);
    for (const a of [c.sheep, c.duck, c.rooster]) a.visible = true;
    const bk = w('back', S1), drop = E(f, bk - 3, bk + 12) * 3;
    const b = v(0, 300 - drop, 0); c.balloon.position.copy(b);
    const sh = w('sheep', S1), dk = w('duck', S1), rs = w('rooster', S1), bl = c.blinkAt;
    c.poseAnimal(c.sheep, f, { s: 1, pop: U.kick(f, sh - 2, 6) * 1.2, mouth: 'smile', blink: bl(f, [S1 + 30, sh + 8]), look: [0.2, 0] });
    c.poseAnimal(c.duck, f, { s: 1, ph: 1.3, pop: U.kick(f, dk - 2, 6) * 1.2, open: f >= dk - 1 && f < dk + 7 ? 1 : 0, blink: bl(f, [S1 + 50]) });
    c.poseAnimal(c.rooster, f, { s: 1, ph: 2.1, pop: U.kick(f, rs - 2, 6) * 1.3, open: f >= rs - 1 && f < rs + 16 ? 1 : 0, tilt: f >= rs - 1 && f < rs + 16 ? -0.4 : 0 });
    c.flap(c.duck, f >= bk - 2 ? Math.sin(f * 1.5) * 0.6 + 0.4 : 0);
    const d = camAt(c, b.clone().add(v(1.3, 2.3 + drop * 0.6, 4.8 - U.ramp(f, S1, S2) * 0.8)), b.clone().add(v(0, 0.8 + drop * 0.7, 0)), 38, 0.03);
    return { set: 'sky', focus: d, aperture: 0.9, shadowAt: b, flash: flashIn(f, S1, 6) * 0.9 };
  } },
  // 2 "So now it's time for people." the new balloon with a walkway ring on the stage
  { a: S2, b: S3, run(c, f) {
    court(c, f, 0.35); c.balloon.position.set(0, 1.2, 0);
    const t = U.ramp(f, S2, S3);
    const d = camAt(c, v(-4 + t * 2, 3 + t * 2.5, 18 - t * 4), v(0, 7 + t * 1.5, 0), 48);
    return { set: 'court', focus: d, aperture: 0.3, shadowAt: v(0, 4, 0) };
  } },
  // 3 "But if it crashes, the king would rather lose two prisoners than anyone important."
  { a: S3, b: S4, run(c, f) {
    const cr = w('crashes', S3), pr = w('prisoners', S3), im = w('important', S3);
    court(c, f, 0.05, { king: { arms: [f >= pr - 2 && f < im - 2 ? 1.5 : (f >= im - 2 ? 2.7 : 0), f >= im - 2 ? 2.7 : 0], mouth: f >= im ? 'smile' : 'flat', hop: U.kick(f, im - 2, 6) * 0.1 }, queen: { arms: [0, f >= im ? 2.4 : 0] } });
    c.balloon.position.set(0, 1.2, 0);
    for (const [p, z, ph] of [[c.prisonA, 4.2, 0], [c.prisonB, 5.8, 1]]) person(c, p, f, v(-11.6, 0, z), -Math.PI / 2, { ph, mouth: 'flat', eyeScale: f >= cr - 2 ? 1.3 : 1, hop: U.kick(f, cr - 2, 5) * 0.12 });
    sweatOn(c, f, c.prisonB, cr);
    const d = camAt(c, v(-8.6, 2.5, 10.6 - U.ramp(f, S3, S4) * 0.8), v(-13.4, 2.0, 5), 44, 0.02);
    return { set: 'court', focus: d, aperture: 0.7, shadowAt: v(-13, 1, 5) };
  } },
  // 4 "That's when a young scientist storms up to the throne."
  { a: S4, b: S5, run(c, f) {
    const th = w('throne', S4);
    court(c, f, 0.05, { king: { eyeScale: f >= th ? 1.25 : 1, mouth: 'oh' } }); c.balloon.position.set(0, 1.2, 0);
    for (const [p, z] of [[c.prisonA, 4.2], [c.prisonB, 5.8]]) person(c, p, f, v(-11.6, 0, z), -Math.PI / 2, { mouth: 'flat', yaw: 0.8, look: [1, 0] });
    const t = U.smooth(U.ramp(f, S4, th + 2)), x = U.lerp(-1, -9.6, t); const stop = f >= th + 2;
    person(c, c.rozier, f, v(x, 0, 5.0), -Math.PI / 2, { run: stop ? 0 : 1, mouth: 'flat', eyeScale: 1.1, tilt: 0.12, hop: U.kick(f, th + 2, 6) * 0.15, arms: stop ? [0.3, 0.3] : [0, 0] });
    const d = camAt(c, v(x + 1.5, 1.7, 11.2), v(x - 1.0, 1.6, 5.0), 40);
    return { set: 'court', focus: d, aperture: 0.8, shadowAt: v(x, 1, 5), shake: shake(f, th + 2, 6, 0.6) };
  } },
  // 5 "Being first to fly is the greatest honor in history, and he won't hand it to criminals."
  { a: S5, b: S6, run(c, f) {
    const fl = w('fly', S5), hon = w('honor', S5), cr = w('criminals', S5);
    court(c, f, 0.05, { king: { mouth: 'flat', blink: c.blinkAt(f, [hon + 4]) } }); c.balloon.position.set(0, 1.2, 0);
    const pointUp = f >= fl - 2 && f < hon - 2, wide = f >= hon - 2 && f < cr - 4, point = f >= cr - 4;
    person(c, c.rozier, f, v(-9.6, 0, 5.0), -Math.PI / 2 - (point ? 0.9 : 0), { arms: pointUp ? [3.0, 0.4] : wide ? [1.6, 1.6] : point ? [1.5, 0] : [0.4, 0.4], spreadL: wide ? 0.6 : 0, spreadR: wide ? 0.6 : 0,
      mouth: point ? 'flat' : 'oh', tilt: pointUp ? -0.3 : 0, hop: U.kick(f, hon - 2, 6) * 0.12 + U.kick(f, cr - 4, 6) * 0.08 });
    for (const [p, z, ph] of [[c.prisonA, 4.2, 0], [c.prisonB, 5.8, 1]]) person(c, p, f, v(-11.6 + (point ? 0 : 0), 0, z), -Math.PI / 2 + (point ? 2.0 : 0), { ph, mouth: point ? 'smile' : 'flat', spreadL: point ? 0.5 : 0, spreadR: point ? 0.5 : 0, arms: point ? [0.9, 0.9] : [0, 0] });
    const d = camAt(c, v(-13.4, 2.5, 9.6 - U.ramp(f, S5, S6) * 1.0), v(-10.2, 2.2, 5.0), 44, -0.03);
    return { set: 'court', focus: d, aperture: 0.8, shadowAt: v(-10, 1, 5) };
  } },
  // 6 "So the king lets him go himself, along with a marquis."
  { a: S6, b: S7, run(c, f) {
    const go = w('go', S6), mq = w('marquee', S6);
    court(c, f, 0.2, { king: { arms: [U.pop(f, go - 6, 8) * 1.8, 0], mouth: 'smile' } }); c.balloon.position.set(0, 1.2, 0);
    person(c, c.rozier, f, v(-9.6, 0, 5.0), -Math.PI / 2, { arms: f >= go ? [2.8, 2.8] : [0.3, 0.3], hop: U.kick(f, go, 7) * 0.35, mouth: 'smile' });
    const m = U.pop(f, mq - 3, 8); if (f >= mq - 3) person(c, c.marquis, f, v(-9.4, 0, 6.4), -Math.PI / 2 + 0.5, { s: Math.max(0.01, m), arms: [2.6, 0.2], mouth: 'smile', b0: mq + 8 });
    starAt(c, f, mq - 3, v(-9.4, 2.4, 6.4), 0.6);
    for (const [p, z, ph] of [[c.prisonA, 4.5, 0], [c.prisonB, 5.5, 1]]) { person(c, p, f, v(-11.6, 0, z), -Math.PI / 2 + 1.3, { ph, mouth: 'smile', arms: [1.2, 1.2], spreadL: 0.4, spreadR: 0.4, hop: f >= go ? Math.max(0, Math.sin(f * 0.4 + ph)) * 0.15 : 0 }); p.userData.body.rotation.z = (z < 5 ? -1 : 1) * 0.15 * E(f, go, go + 8); }
    const d = camAt(c, v(-6.8, 2.6, 10.6), v(-10.6, 1.9, 5.3), 44);
    return { set: 'court', focus: d, aperture: 0.7, shadowAt: v(-10, 1, 5) };
  } },
  // 7a "Up they go over Paris," wide over the rooftops and the river
  { a: S7, b: w('standing', S7) - 3, run(c, f) {
    const t = U.ramp(f, S7, w('standing', S7)); const b = c.PARIS.clone().add(SKY).add(v(0, -30 + t * 30, 0));
    flight(c, f, b, { thrusts: [] }); c.fork.visible = false;
    const d = camAt(c, b.clone().add(v(28, 26 + t * 6, 46)), b.clone().add(v(0, 2, 0)), 44, 0.04);
    return { set: 'paris', focus: d, aperture: 0.15, shadowAt: b.clone().add(v(0, 8, 0)) };
  } },
  // 7b "... standing on a ring around a fire, forking in straw every few minutes to keep it burning."
  { a: w('standing', S7) - 3, b: S8, run(c, f) {
    const b = c.PARIS.clone().add(SKY);
    const fr = THRUSTS.reduce((m, t) => Math.max(m, U.kick(f, t + 3, 6)), 0);
    flight(c, f, b, { thrusts: THRUSTS, flame: 1 + fr * 0.6, rozier: { arms: [1.2, 1.2], mouth: 'smile' }, marquis: { mouth: 'smile', look: [0.3, -0.5] } });
    const ca = AR + 0.75;
    const d = camAt(c, b.clone().add(v(Math.cos(ca) * 7.4, 6.3, Math.sin(ca) * 7.4)), ring(b, AR, 1.3, 4.9), 42, 0.03);
    return { set: 'paris', focus: d, aperture: 0.7, shadowAt: b.clone().add(v(0, 6, 0)) };
  } },
  // 8 "Then the marquis smells smoke."
  { a: S8, b: S9, run(c, f) {
    const sm = w('smoke', S8); const b = c.PARIS.clone().add(SKY);
    const sniff = f < sm - 2;
    const o = flight(c, f, b, { thrusts: [S8 + 10], marquis: { tilt: sniff ? -0.25 : 0, blink: sniff ? 1 : 0, eyeScale: sniff ? 1 : 1.4, mouth: sniff ? 'flat' : 'oh', hop: U.kick(f, sm - 2, 6) * 0.1 } });
    const ca = AM + 0.06;
    const d = camAt(c, b.clone().add(v(Math.cos(ca) * 5.6, 5.6, Math.sin(ca) * 5.6)), o.mp.clone().add(v(0, 1.75, 0)), 38, -0.03);
    return { set: 'paris', focus: d, aperture: 1.0, shadowAt: o.mp };
  } },
  // 9 "Sparks have burned holes in the balloon."
  { a: S9, b: S10, run(c, f) {
    const b = c.PARIS.clone().add(SKY); flight(c, f, b, { marquis: { tilt: -0.5, look: [0, 1], eyeScale: 1.3, mouth: 'oh' } });
    const sp = w('sparks', S9), ho = w('holes', S9);
    burns(c, f, [sp, sp + 6, ho - 2, ho + 4, ho + 10]);
    const ca = AM + 0.05; const tgt = b.clone().add(v(Math.cos(AM) * 3.4, 5.2 + 3.0, Math.sin(AM) * 3.4));
    const d = camAt(c, b.clone().add(v(Math.cos(ca) * 11.5, 6.4, Math.sin(ca) * 11.5)), tgt, 40, 0.05);
    return { set: 'paris', focus: d, aperture: 0.8, shadowAt: tgt };
  } },
  // 10 "So, how do you put out a fire in the sky?"
  { a: S10, b: S11, run(c, f) {
    const b = c.PARIS.clone().add(SKY);
    const o = flight(c, f, b, { marquis: { tilt: -0.55, look: [0, 1], eyeScale: 1.35, mouth: 'oh', arms: [1.0, 1.0], spreadL: 0.6, spreadR: 0.6 }, rozier: { yaw: 0.6, tilt: -0.4, look: [0.5, 1], mouth: 'oh' } });
    burns(c, f, [0, 0, 0, 0, 0]); sweatOn(c, f, c.marquis, S10 + 4);
    const d = camAt(c, b.clone().add(v(Math.cos(AM) * 6.4, 2.6, Math.sin(AM) * 6.4)), b.clone().add(v(Math.cos(AM) * 2.6, 7.4, Math.sin(AM) * 2.6)), 50, -0.12);
    return { set: 'paris', focus: d, aperture: 0.5, shadowAt: o.mp };
  } },
  // 11 "Well, they packed a bucket of water and a sponge."
  { a: S11, b: S12, run(c, f) {
    const b = c.PARIS.clone().add(SKY); const bk = w('bucket', S11), sg = w('sponge', S11);
    const o = flight(c, f, b, { marquis: { arms: [f >= bk - 3 ? 0.9 : 0, f >= sg - 3 ? 1.4 : 0], mouth: 'smile', hop: U.kick(f, bk - 3, 6) * 0.1 + U.kick(f, sg - 3, 6) * 0.1 } });
    burns(c, f, [0, 0, 0, 0, 0]);
    const side = v(-o.outM.z, 0, o.outM.x);
    if (f >= bk - 3) { c.bucket.visible = true; c.bucket.position.copy(o.mp).addScaledVector(o.outM, 0.45).addScaledVector(side, 0.45).add(v(0, 1.0, 0)); c.bucket.scale.setScalar(U.pop(f, bk - 3, 8)); }
    if (f >= sg - 3) { c.spongePole.visible = true; c.spongePole.position.copy(o.mp).addScaledVector(o.outM, 0.45).addScaledVector(side, -0.45).add(v(0, 0.5, 0)); c.spongePole.rotation.set(0, 0, 0); c.spongePole.scale.setScalar(U.pop(f, sg - 3, 8)); }
    starAt(c, f, bk - 3, o.mp.clone().addScaledVector(o.outM, 0.6).addScaledVector(side, 0.45).add(v(0, 1.4, 0)), 0.35);
    starAt(c, f, sg - 3, o.mp.clone().addScaledVector(o.outM, 0.6).addScaledVector(side, -0.45).add(v(0, 2.8, 0)), 0.35);
    const ca = AM + 0.06;
    const d = camAt(c, b.clone().add(v(Math.cos(ca) * 6.6, 5.6, Math.sin(ca) * 6.6)), o.mp.clone().add(v(0, 1.5, 0)), 40, 0.02);
    return { set: 'paris', focus: d, aperture: 0.9, shadowAt: o.mp };
  } },
  // 12a "So he leans out and dabs at the flames," (from behind the marquis, sponge on the holes)
  { a: S12, b: w('while', S12) - 2, run(c, f) { return dabShot(c, f, true); } },
  // 12b "... while the scientist keeps feeding the fire, because without heat, they'd drop like a stone."
  { a: w('while', S12) - 2, b: S13, run(c, f) { return dabShot(c, f, false); } },
  // 13a "And the whole time, the marquis keeps staring down at the view,"
  { a: S13, b: w('staring', S13) - 2, run(c, f) {
    const b = c.PARIS.clone().add(SKY);
    const o = flight(c, f, b, { thrusts: [S13 + 20], marquis: { blink: 0.45, mouth: 'smile', tilt: 0.35, look: [0, -1], lean: 0.25, arms: [0.7, 0.7] } });
    burns(c, f, [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]);
    const ca = AM + 0.1;
    const d = camAt(c, b.clone().add(v(Math.cos(ca) * 5.8, 5.5, Math.sin(ca) * 5.8)), o.mp.clone().add(v(0, 1.6, 0)), 40, 0.03);
    return { set: 'paris', focus: d, aperture: 1.0, shadowAt: o.mp };
  } },
  // 13b POV: down at the rooftops and the river
  { a: w('staring', S13) - 2, b: w('scientist', S13) - 2, run(c, f) {
    const b = c.PARIS.clone().add(SKY); flight(c, f, b, {});
    const t = U.ramp(f, w('staring', S13) - 2, w('scientist', S13));
    const eye = ring(b, AM, 3.4, 5.4);
    const d = camAt(c, eye, c.PARIS.clone().add(v(Math.cos(AM) * 120, 0, Math.sin(AM) * 120 + c.paris.userData.riverZ(Math.cos(AM) * 120))), 50 - t * 8, Math.sin(f * 0.05) * 0.03);
    return { set: 'paris', focus: 300, aperture: 0, shadowAt: c.PARIS.clone().add(v(0, 0, 0)) };
  } },
  // 13c "... until the scientist snaps:" close on the scientist
  { a: w('scientist', S13) - 2, b: w('river', S13) - 2, run(c, f) {
    const b = c.PARIS.clone().add(SKY); const sn = w('snaps', S13);
    const o = flight(c, f, b, { rozier: { arms: f >= sn - 2 ? [2.4, 0.4] : [1.2, 1.2], mouth: f >= sn - 2 ? 'oh' : 'flat', eyeScale: f >= sn - 2 ? 1.3 : 1, hop: U.kick(f, sn - 2, 6) * 0.15 } });
    burns(c, f, [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]); c.fork.visible = false; c.rozier.rotation.y += Math.PI;
    const ca = AR + 0.08;
    const d = camAt(c, b.clone().add(v(Math.cos(ca) * 5.6, 5.6, Math.sin(ca) * 5.6)), o.rp.clone().add(v(0, 1.75, 0)), 38, -0.06);
    return { set: 'paris', focus: d, aperture: 1.1, shadowAt: o.rp, shake: shake(f, sn, 7, 0.8) };
  } },
  // 13d "If you keep looking at the river, we'll soon be bathing in it." low over the Seine
  { a: w('river', S13) - 2, b: 99999, run(c, f) {
    const a0 = w('river', S13) - 2; const rz = c.paris.userData.riverZ;
    const t = U.ramp(f, a0, DURATION); const bx = -60 + t * 14;
    const b = c.PARIS.clone().add(v(bx, 34 - t * 6, rz(bx)));
    const o = flight(c, f, b, { marquis: { tilt: 0.5, look: [0, -1], eyeScale: 1.35, mouth: 'oh' }, rozier: { tilt: 0.4, look: [0, -1], mouth: 'flat' } });
    burns(c, f, [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]); sweatOn(c, f, c.marquis, w('bathing', S13) - 2);
    const d = camAt(c, b.clone().add(v(-24, 9, 30)), b.clone().add(v(2, -1, 0)), 50, 0.04);
    return { set: 'paris', focus: d, aperture: 0.35, shadowAt: b.clone().add(v(0, -20, 0)) };
  } },
];

function dabShot(c, f, back) {
  const b0 = c.PARIS.clone().add(SKY); const dropW = w('drop', S12), st = w('stone', S12);
  const dip = back ? 0 : E(f, dropW - 4, st) * 3.5 * (1 - E(f, st + 4, S13 + 6));
  const b = b0.clone().add(v(0, -dip, 0));
  const fast = back ? [w('feeding', S12)] : FAST;
  const o = flight(c, f, b, { marquisIn: true, thrusts: fast, flame: 1 + (back ? 0 : 0.4), marquis: { arms: [2.9, 2.9], tilt: -0.5, look: [0, 1], mouth: 'flat', lean: -0.15 }, rozier: { arms: [1.3, 1.3], mouth: 'flat', eyeScale: 1.15 } });
  burns(c, f, [0, 0, 0, 0, 0], DABS);
  // sponge pole: from the marquis' hands to the burn being dabbed
  let i = 0; for (let k = 0; k < DABS.length; k++) if (f >= DABS[k] - 10) i = k;
  const target = burnPos(c, i); const hands = o.mp.clone().add(v(0, 1.6, 0)).addScaledVector(o.outM, -0.35);
  const dir = target.clone().sub(hands); const len = dir.length(); dir.normalize();
  const tap = U.kick(f, DABS[i], 5);
  c.spongePole.visible = true; c.spongePole.position.copy(hands).addScaledVector(dir, -0.4 + tap * 0.25); c.spongePole.quaternion.setFromUnitVectors(v(0, 1, 0), dir); c.spongePole.scale.set(1, (len - 0.1) / 2.3, 1);
  for (let k = 0; k < DABS.length; k++) steamAt(c, f, DABS[k], burnPos(c, k), 0.8);
  let d;
  if (back) { const ca = AM - 0.25; d = camAt(c, b.clone().add(v(Math.cos(ca) * 9.0, 4.4, Math.sin(ca) * 9.0)), b.clone().add(v(Math.cos(AM) * 2.8, 7.2, Math.sin(AM) * 2.8)), 46, 0.04); }
  else d = camAt(c, b0.clone().add(v(14, 4, 17)), b.clone().add(v(0, 6, 0)), 46, 0.02);
  return { set: 'paris', focus: d, aperture: back ? 0.6 : 0.3, shadowAt: b.clone().add(v(0, 6, 0)), shake: back ? 0 : shake(f, st, 7, 1.2) };
}

export const XF = [[S7, 8], [S2, 6]];
