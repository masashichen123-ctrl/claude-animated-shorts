import * as THREE from 'three';
import * as U from './util.js';

// ---------------- timing (word frames from the voiceover transcription) ----------------
const WORDS = (await (await fetch('./voice/words.json')).json()).map(w => ({ w: w.w.toLowerCase().replace(/[^a-z0-9]/g, ''), s: w.s, e: w.e }));
const F = s => Math.round(s * 30);
const w = (word, after = 0) => { const x = WORDS.find(o => o.w === word && F(o.s) >= after); if (!x) { console.error('word not found', word, after); return after; } return F(x.s); };
export const DURATION = 1417;

const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const lerpV = (a, b, t) => a.clone().lerp(b, t);
function camAt(c, pos, look, fov, roll = 0) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; return c.cam.position.distanceTo(look); }
// whip: a fast pan with motion blur in the last/first frames around a place change
function whip(c, f, a, b, inn = true, out = true) { let k = 0; if (out && f >= b - 6) k = U.ramp(f, b - 6, b); if (inn && f < a + 6) k = -(1 - U.ramp(f, a, a + 6)); if (!k) return 0; c.cam.rotateY(-k * Math.abs(k) * 0.55); return Math.abs(k) * 1.2; }
const faceTo = (from, to) => Math.atan2(to.x - from.x, to.z - from.z);
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; const b0 = st.b0 ?? 23; c.poseStick(p, f, { blink: c.blinkAt ? 0 : blinkAt(f, b0), ...st }); }
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function starAt(c, f, f0, pos, size = 0.3) { const k = U.ramp(f, f0, f0 + 9); if (f < f0 || k >= 1) return; c.star.visible = true; c.star.position.copy(pos); c.star.quaternion.copy(c.cam.quaternion); c.star.rotateZ(f * 0.2); c.star.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
// salt grains falling from a point
function salt(c, f, from, amount = 1, spread = 0.12, fall = 0.6) { const g = c.grains; g.visible = amount > 0.01;
  g.children.forEach(s => { const d = s.userData; const age = ((f / 14) + d.ph) % 1; s.position.set(from.x + d.x * spread * (0.4 + age), from.y - age * fall, from.z + d.z * spread * (0.4 + age)); s.scale.setScalar(d.s * amount * (1 - age * 0.5)); s.rotation.x += 0.2; }); }
function hold(c, obj, p, i, off = v(0, 0, 0)) { obj.visible = true; obj.position.copy(c.handPos(p, i)).add(off); }

// key frames (whisper times; "ban it" was heard as "banette")
const K = { salty: w('salty'), chicago: w('chicago'), problem: w('problem'), nickel: w('nickel'), one: w('one', 280), living: w('living'), free: w('free', 380), herring: w('herring'), ham: w('ham'), cheese: w('cheese'),
  crackers: w('crackers'), pretzels: w('pretzels'), every: w('every'), thirsty: w('thirsty'), eat1: w('eat', 650), drink: w('drink'), eat2: w('eat', 690), order: w('order'), another2: w('another', 760),
  then: w('then'), bouncer: w('bouncer'), drunks: w('drunks'), men: w('men'), much: w('much'), worked: w('worked'), in1913: w('in', 975), banit: w('banette'), only: w('only'), defend: w('defend'),
  heres: w('heres'), gift: w('gift'), salt: w('salt', 1270), sale: w('sale'), feeding: w('feeding'), seasoning: w('seasoning') };
const BAR_Z = -3.35, KEEP_Z = -5.3; // customers' side and the keeper's side of the counter

export const SHOTS = [
  // A: hook close-up: salt rains onto the pretzel plate
  { a: 0, b: 58, run(c, f) { c.preset('saloon'); const P = v(6.6, 0.98, -0.3);
    c.heroShaker.visible = true; c.heroShaker.scale.setScalar(2.2); c.heroShaker.position.copy(P).add(v(0.05, 0.75 + Math.sin(f * 0.9) * 0.04, 0)); c.heroShaker.rotation.z = Math.PI * 0.82 + Math.sin(f * 0.9) * 0.15;
    salt(c, f, P.clone().add(v(0.05, 0.72, 0)), 1, 0.18, 0.7);
    const d = camAt(c, P.clone().add(v(-1.3, 0.55 + U.ramp(f, 0, 58) * 0.1, 0.9 - U.ramp(f, 0, 58) * 0.25)), P.clone().add(v(0, 0.3, 0)), 40, 0.04);
    return { set: 'saloon', focus: d, aperture: 1.4, shadowAt: P };
  } },
  // B: "...always so salty?" Joe eats a pretzel, then grimaces
  { a: 58, b: K.chicago, run(c, f) { c.preset('saloon'); const J = v(-1.0, 0, BAR_Z);
    const bite = E(f, 64, 76) * (1 - E(f, 92, 100)), gulp = f >= K.salty - 2;
    stick(c, c.joe, f, J, 0.25, { arms: [0.3 + bite * 1.9, 0.3], spreadL: bite * -0.35, mouth: gulp ? 'worried' : (bite > 0.5 ? 'oh' : 'smile'), brow: gulp ? 1 : 0, eyeScale: gulp ? 1.25 : 1, lean: -0.05 });
    if (f < 96) hold(c, c.pretzel, c.joe, 0, v(0, 0.02, 0)); c.pretzel.rotation.set(Math.PI / 2, 0, 0.3);
    const m = c.mugs[0]; m.visible = true; m.position.set(-1.5, 1.12, -3.95);
    stick(c, c.keeper, f, v(1.0, 0, KEEP_Z), 0.3, { b0: 40, arms: [0.8, 0.5], mouth: 'smile' });
    const d = camAt(c, v(-0.2, 2.05, 0.3 - U.ramp(f, 58, K.chicago) * 0.5), v(-0.9, 1.75, -3.6), 46, 0.02);
    return { set: 'saloon', focus: d, aperture: 0.8, shadowAt: J, mblur: whip(c, f, 58, K.chicago, false, true) };
  } },
  // C: "Chicago, 1900." the street
  { a: K.chicago, b: K.problem - 32, run(c, f) { c.preset('street'); const S = c.STREET; const t = U.ramp(f, K.chicago, K.problem);
    c.horse.visible = true; c.horse.position.copy(S).add(v(-14 + t * 9, 0, 4.0)); c.horse.rotation.y = 0; c.horse.userData.pose(f, 1, {});
    c.wagon.visible = true; c.wagon.position.copy(S).add(v(-18 + t * 9, 0, 4.0));
    c.extras.forEach((p, i) => { if (i > 5) return; const dir = i % 2 ? 1 : -1; const z = i % 2 ? -6.8 : -5.9; const x = (-8 + i * 3.6) + dir * t * 2.5;
      stick(c, p, f, S.clone().add(v(x, 0.18, z)), dir > 0 ? Math.PI / 2 : -Math.PI / 2, { walk: 1, ph: i, b0: 10 + i * 9 }); });
    const pos = S.clone().add(v(9 - t * 3, 5.8 - t * 1.8, 12.6 - t * 2.4)), look = S.clone().add(v(0, 3.2, -8));
    const d = camAt(c, pos, look, 46, 0.02);
    return { set: 'street', focus: d, aperture: 0.2, shadowAt: S.clone().add(v(0, 0, -2)), mblur: whip(c, f, K.chicago, K.problem - 32) };
  } },
  // D: "A saloon keeper has a problem." interior establishing, push to the worried keeper
  { a: K.problem - 32, b: K.nickel - 22, run(c, f) { c.preset('saloon'); const t = E(f, K.problem - 32, K.nickel - 22);
    stick(c, c.keeper, f, v(-0.6, 0, KEEP_Z), 0, { b0: 5, arms: [0.9, 0.6 + Math.sin(f * 0.4) * 0.15], mouth: f >= K.problem - 4 ? 'worried' : 'smile', brow: f >= K.problem - 4 ? 1 : 0, tilt: f >= K.problem ? 0.12 : 0 });
    const gl = c.mugs[1]; gl.visible = true; gl.userData.set(0); hold(c, gl, c.keeper, 1, v(0, -0.08, 0));
    stick(c, c.extras[0], f, v(-4.5, 0, 2.3), -2.4, { b0: 60, mouth: 'smile', tilt: 0.2 });
    const pos = lerpV(v(4.6, 3.0, 5.4), v(0.4, 2.15, -1.6), t), look = lerpV(v(-1.0, 1.8, -3.5), v(-0.6, 1.95, -5.3), t);
    const d = camAt(c, pos, look, U.lerp(50, 42, t), 0.02);
    return { set: 'saloon', focus: d, aperture: U.lerp(0.3, 0.8, t), shadowAt: v(-1, 0, -3), mblur: whip(c, f, K.problem - 32, K.nickel - 22, true, false) };
  } },
  // E: "His beer costs a nickel," close on the mug, the nickel drops by the register
  { a: K.nickel - 22, b: K.one - 3, run(c, f) { c.preset('saloon'); const P = v(1.5, 1.12, -4.2);
    const m = c.mugs[2]; m.visible = true; m.position.copy(P).add(v(-0.25, 0, 0.05));
    const k = U.ramp(f, K.nickel - 6, K.nickel + 4); const n = c.nickel; n.visible = true;
    n.position.copy(P).add(v(0.12, 0.006 + (1 - k) * 0.6 + Math.max(0, Math.sin(U.ramp(f, K.nickel + 4, K.nickel + 14) * Math.PI)) * 0.05, 0.1)); n.rotation.set(f >= K.nickel + 4 ? 0 : f * 0.6, 0, f >= K.nickel + 4 ? 0 : f * 0.3);
    starAt(c, f, K.nickel + 3, P.clone().add(v(0.12, 0.06, 0.12)), 0.12);
    const d = camAt(c, P.clone().add(v(0.55, 0.55, 1.7)), P.clone().add(v(0.0, 0.25, -0.2)), 40, 0.02);
    return { set: 'saloon', focus: d, aperture: 1.1, shadowAt: P };
  } },
  // F: "...and one beer a man is not a living." one customer nurses one beer for ever
  { a: K.one - 3, b: K.free - 33, run(c, f) { c.preset('saloon'); const C0 = v(0.2, 0, BAR_Z);
    stick(c, c.extras[3], f, C0, Math.PI / 2 + 0.5, { b0: 30, arms: [1.25, 0.2], mouth: 'smile', tilt: 0.1 });
    const m = c.mugs[3]; hold(c, m, c.extras[3], 0, v(0, -0.06, 0)); m.userData.set(0.92 - U.ramp(f, K.one, K.free) * 0.08);
    const lv = f >= K.living - 3;
    stick(c, c.keeper, f, v(1.7, 0, KEEP_Z), -0.6, { b0: 50, arms: [lv ? 0.2 : 0.5, lv ? 1.2 : 0.4], mouth: 'worried', brow: 1, tilt: lv ? 0.25 : 0, eyeScale: lv ? 0.9 : 1.1, look: [-0.5, 0] });
    const reg = c.saloon.userData.register; reg.userData.drawer.position.z = 0.04 + E(f, K.living - 3, K.living + 4) * 0.3;
    c.saloon.userData.clockHand.rotation.z = -2 - U.ramp(f, K.one, K.free) * 3;
    const d = camAt(c, v(3.2, 2.35, 0.9), v(1.0, 1.75, -4.2), 50, -0.02);
    return { set: 'saloon', focus: d, aperture: 0.7, shadowAt: v(1, 0, -4) };
  } },
  // G: "So he puts out a free lunch." keeper carries the platter to the table, the sign pops
  { a: K.free - 33, b: K.herring - 4, run(c, f) { c.preset('saloon'); const t = U.smooth(U.ramp(f, K.free - 33, K.free + 2));
    const kp = lerpV(v(4.3, 0, -3.4), v(5.75, 0, -2.0), t); stick(c, c.keeper, f, kp, faceTo(kp, v(6.6, 0, -2.0)) - 1.3, { walk: t < 1 ? 1 : 0, arms: [0.95, 0.95], spreadL: -0.3, spreadR: -0.3, mouth: 'grin' });
    const hp = c.handPos(c.keeper, 0).add(c.handPos(c.keeper, 1)).multiplyScalar(0.5); c.platter.visible = true; c.platter.position.copy(hp).add(v(0, -0.05, 0));
    const sg = c.saloon.userData.lunchSign; sg.scale.setScalar(U.pop(f, K.free - 3, 8) + 0.0001);
    starAt(c, f, K.free - 2, v(7.4, 2.3, -2.0), 0.35);
    const d = camAt(c, v(1.6, 2.4, 3.2), v(5.9, 1.35, -2.1), 46, 0.02);
    return { set: 'saloon', focus: d, aperture: 0.5, shadowAt: v(5.5, 0, -2) };
  } },
  // H: the spread, one dish per word, dolly along the table
  { a: K.herring - 4, b: K.every - 3, run(c, f) { c.preset('saloon'); const words = [K.herring, K.ham, K.cheese, K.crackers, K.pretzels];
    const foods = c.saloon.userData.foods; let i = 0; for (let k = 0; k < 5; k++) if (f >= words[k] - 5) i = k;
    foods.forEach((fd, k) => fd.scale.setScalar(1.5 * (1 + 0.25 * U.kick(f, words[k] - 2, 6))));
    const zs = [-3.7, -2.85, -2.0, -1.15, -0.3]; const prev = Math.max(0, i - 1); const zz = U.lerp(zs[prev], zs[i], E(f, words[i] - 8, words[i] + 2));
    const P = v(6.6, 0.98, zz);
    salt(c, f, P.clone().add(v(0, 0.75, 0)), U.kick(f, words[i] - 2, 10) * 1.5, 0.25, 0.7);
    starAt(c, f, words[i] - 1, P.clone().add(v(-0.15, 0.45, 0.15)), 0.18);
    const d = camAt(c, P.clone().add(v(-1.45, 0.95, 0.35)), P.clone().add(v(0, 0.15, 0)), 42, 0.04);
    return { set: 'saloon', focus: d, aperture: 1.1, shadowAt: P };
  } },
  // I: "Every bite built to make you thirsty."
  { a: K.every - 3, b: K.eat1 - 3, run(c, f) { c.preset('saloon'); const J = v(5.45, 0, -0.9);
    const bite = E(f, K.every, K.every + 8) * (1 - E(f, K.thirsty - 10, K.thirsty - 4)); const th = f >= K.thirsty - 3;
    stick(c, c.joe, f, J, faceTo(J, v(3.3, 0, 0.4)), { arms: [0.3 + bite * 1.9, th ? 0.9 : 0.3], spreadL: bite * -0.35, mouth: th ? 'oh' : (bite > 0.5 ? 'oh' : 'grin'), brow: th ? 1 : 0, eyeScale: th ? 1.3 : 1, look: th ? [0.6, 0] : [0, 0] });
    hold(c, c.pretzel, c.joe, 0, v(0, 0.02, 0)); c.pretzel.rotation.set(Math.PI / 2, 0, 0.3);
    salt(c, f, c.handPos(c.joe, 0).add(v(0, 0.1, 0)), bite > 0.6 ? 1 : 0.15, 0.25, 0.5);
    if (th) { const m = c.mugs[4]; m.visible = true; m.position.set(4.95, 0.98, -0.4); m.scale.setScalar(1.8 + Math.sin(f * 0.5) * 0.06); }
    const d = camAt(c, v(3.0, 2.15, 0.9 - U.ramp(f, K.every, K.eat1) * 0.4), v(5.2, 1.75, -0.8), 44, 0.02);
    return { set: 'saloon', focus: d, aperture: 0.9, shadowAt: J };
  } },
  // J: "You eat. You drink."  (Joe at the bar)
  { a: K.eat1 - 3, b: K.eat2 - 4, run(c, f) { c.preset('saloon'); const J = v(-1.0, 0, BAR_Z);
    const eat = E(f, K.eat1 - 2, K.eat1 + 6) * (1 - E(f, K.drink - 8, K.drink - 3)), drink = E(f, K.drink - 2, K.drink + 5);
    stick(c, c.joe, f, J, 0.2, { arms: [0.3 + eat * 1.9, 0.3 + drink * 2.0], spreadL: eat * -0.35, spreadR: drink * -0.35, tilt: drink * -0.35, mouth: eat > 0.5 || drink > 0.5 ? 'oh' : 'grin' });
    hold(c, c.pretzel, c.joe, 0, v(0, 0.02, 0)); c.pretzel.rotation.set(Math.PI / 2, 0, 0.3);
    const m = c.mugs[5]; hold(c, m, c.joe, 1, v(0, -0.08, 0)); m.rotation.z = drink * 1.0; m.userData.set(1 - U.ramp(f, K.drink, K.eat2) * 0.6);
    const d = camAt(c, v(-0.1, 2.05, -0.2), v(-1.0, 1.75, -3.4), 46, -0.02);
    return { set: 'saloon', focus: d, aperture: 0.9, shadowAt: J };
  } },
  // K: "You eat again. You order another." wider, the bar is busy
  { a: K.eat2 - 4, b: K.another2 - 22, run(c, f) { c.preset('saloon');
    const spots = [v(-4.2, 0, BAR_Z), v(-3.2, 0, BAR_Z), v(-2.1, 0, BAR_Z), v(0.6, 0, BAR_Z), v(1.6, 0, BAR_Z)];
    spots.forEach((p, i) => { const e = c.extras[i]; const k = Math.max(0, Math.sin(f * 0.18 + i * 1.7)); stick(c, e, f, p, Math.PI + (i - 2) * 0.12, { b0: i * 13, arms: [0.3 + k * 1.6, 0.3], mouth: k > 0.6 ? 'oh' : 'grin' }); });
    const J = v(-1.0, 0, BAR_Z); const ord = f >= K.order - 3;
    stick(c, c.joe, f, J, 0.2, { arms: [ord ? 0.2 : 1.6 * Math.max(0, Math.sin(f * 0.25)), ord ? 2.9 : 0.3], mouth: 'grin', hop: U.kick(f, K.order - 3, 6) * 0.1 });
    stick(c, c.keeper, f, v(-0.6, 0, KEEP_Z), 0, { b0: 15, arms: [0.8, ord ? 1.0 : 0.6], mouth: 'grin', tilt: ord ? 0.15 : 0 });
    const d = camAt(c, v(1.8, 2.5, 1.2), v(-1.4, 1.5, -4.0), 48, 0.02);
    return { set: 'saloon', focus: d, aperture: 0.4, shadowAt: v(-1, 0, -4) };
  } },
  // L: "...and another." beers slide down the bar into Joe's hand, empties stack up
  { a: K.another2 - 22, b: K.then - 4, run(c, f) { c.preset('saloon'); const J = v(-1.0, 0, BAR_Z);
    stick(c, c.joe, f, J, Math.PI * 0.15, { arms: [0.4, 1.0], mouth: 'grin', eyeScale: 1.1 });
    const s0 = K.another2 - 22; for (let i = 0; i < 3; i++) { const m = c.mugs[6 + i]; const t0 = s0 + i * 16; const k = U.smooth(U.ramp(f, t0, t0 + 12)); m.visible = true; m.position.set(U.lerp(3.6, -0.9, k), 1.12, -4.15); }
    for (let i = 0; i < 4; i++) { const m = c.mugs[9 + i]; m.visible = true; m.userData.set(0); m.position.set(-1.65 - (i % 2) * 0.17, 1.12 + Math.floor(i / 2) * 0.2, -4.2); }
    stick(c, c.keeper, f, v(3.5, 0, KEEP_Z), -0.9, { b0: 30, arms: [1.2, 0.4], mouth: 'grin' });
    const d = camAt(c, v(4.4, 2.0, -2.5), v(-0.8, 1.45, -4.0), 44, 0.0);
    return { set: 'saloon', focus: 4.4, aperture: 0.6, shadowAt: v(0, 0, -4) };
  } },
  // M: "Then he hires a bouncer" -- through the swinging doors, low hero angle
  { a: K.then - 4, b: K.drunks - 12, run(c, f) { c.preset('saloon'); const t = U.smooth(U.ramp(f, K.then - 2, K.bouncer + 8));
    c.saloon.userData.doors.forEach(d => d.rotation.y = d.userData.sx * Math.sin(Math.min(1, U.ramp(f, K.then - 2, K.then + 20)) * Math.PI * 3) * 0.9 * (1 - U.ramp(f, K.then, K.drunks)));
    const crossed = f >= K.bouncer + 8; const bp = lerpV(v(0, 0, 7.8), v(0, 0, 5.5), t);
    stick(c, c.bouncer, f, bp, Math.PI, { walk: t < 1 ? 1 : 0, arms: crossed ? [1.45, 1.45] : [0.2, 0.2], spreadL: crossed ? -1.15 : 0, spreadR: crossed ? -1.15 : 0, mouth: 'worried', brow: -1 });
    const d = camAt(c, v(0.6, 0.7, 1.2), v(0, 2.4, 6.3), 54, 0.03);
    return { set: 'saloon', focus: d, aperture: 0.4, shadowAt: v(0, 0, 5), shake: f >= K.bouncer + 6 && f < K.bouncer + 12 ? 0.5 : 0 };
  } },
  // N: "...not for the drunks." the bouncer ignores a swaying drunk
  { a: K.drunks - 12, b: K.men - 10, run(c, f) { c.preset('saloon');
    stick(c, c.drunk, f, v(-3.6, 0, 1.6), 0.6, { sway: Math.sin(f * 0.15) * 0.18, arms: [1.0, 0.2], mouth: 'grin', blink: 0.45, tilt: Math.sin(f * 0.11) * 0.15 });
    const m = c.mugs[3]; hold(c, m, c.drunk, 0, v(0, -0.07, 0)); m.rotation.z = Math.sin(f * 0.15) * 0.3;
    stick(c, c.bouncer, f, v(-2.2, 0, 2.6), -2.4 + (f >= K.drunks ? 0.9 : 0), { arms: [1.45, 1.45], spreadL: -1.15, spreadR: -1.15, mouth: 'smile', blink: f >= K.drunks ? 0 : 0, tilt: -0.1 });
    const d = camAt(c, v(-0.2, 3.1, 8.8), v(-2.9, 2.25, 2.0), 48, -0.02);
    return { set: 'saloon', focus: d, aperture: 0.6, shadowAt: v(-3, 0, 2) };
  } },
  // O: "For the men who eat too much." the bouncer lifts a glutton away from the lunch table
  { a: K.men - 10, b: K.worked - 2, run(c, f) { c.preset('saloon'); const grab = K.much - 4;
    const gp = v(5.55, 0, -1.6); const lift = E(f, grab, grab + 8); const carry = E(f, grab + 10, K.worked);
    const glPos = gp.clone().add(v(-carry * 1.6, lift * 0.5, carry * 1.8));
    stick(c, c.glutton, f, glPos, faceTo(gp, v(6.6, 0, -1.6)) + lift * 2.6, { arms: [lift ? 1.0 : 1.2 + Math.max(0, Math.sin(f * 0.5)) * 0.8, 1.2 + Math.max(0, Math.sin(f * 0.5 + 1)) * 0.8], mouth: lift > 0.3 ? 'oh' : 'grin', eyeScale: lift > 0.3 ? 1.35 : 1 });
    if (lift > 0) { c.glutton.userData.legs[0].rotation.x = Math.sin(f * 0.8) * 0.5; c.glutton.userData.legs[1].rotation.x = -Math.sin(f * 0.8) * 0.5; }
    hold(c, c.pretzel, c.glutton, 0, v(0, 0.02, 0)); c.pretzel.rotation.set(Math.PI / 2, 0, f * 0.1);
    const bt = U.smooth(U.ramp(f, K.men - 6, grab)); const bp = lerpV(v(3.8, 0, -4.4), v(5.0, 0, -2.35), bt).add(v(-carry * 1.6, 0, carry * 1.8));
    stick(c, c.bouncer, f, bp, faceTo(bp, glPos) , { walk: bt > 0 && bt < 1 ? 1 : (carry > 0 && carry < 1 ? 1 : 0), arms: [lift > 0 ? 2.2 : 0.3, 0.3], mouth: 'worried', brow: -1 });
    const pile = c.saloon.userData.foods; pile.forEach((fd, k) => fd.scale.setScalar(1.5));
    const d = camAt(c, v(2.0, 3.2, 3.6), v(5.0, 2.0, -1.6), 52, 0.02);
    return { set: 'saloon', focus: d, aperture: 0.5, shadowAt: v(5, 0, -1) };
  } },
  // P: "It worked so well that..." packed saloon, register rings, coins fly
  { a: K.worked - 2, b: K.in1913 - 2, run(c, f) { c.preset('saloon');
    const spots = [v(-4.4, 0, BAR_Z), v(-3.3, 0, BAR_Z), v(-2.2, 0, BAR_Z), v(0.4, 0, BAR_Z), v(5.4, 0, -3.2), v(5.4, 0, -0.8), v(-4.2, 0, 2.3), v(2.0, 0, 1.6)];
    spots.forEach((p, i) => { const e = c.extras[i]; const k = Math.max(0, Math.sin(f * 0.2 + i * 1.3)); stick(c, e, f, p, i < 4 ? Math.PI : (i < 6 ? Math.PI / 2 : i * 1.7), { b0: i * 11, arms: [0.3 + k * 1.7, 0.4], mouth: 'grin', hop: Math.max(0, Math.sin(f * 0.3 + i)) * 0.04 }); });
    stick(c, c.joe, f, v(-1.0, 0, BAR_Z), Math.PI, { arms: [2.0, 0.3], mouth: 'grin' });
    stick(c, c.keeper, f, v(1.6, 0, KEEP_Z), 0.3, { b0: 8, arms: [1.0, 2.6], mouth: 'grin', hop: U.kick(f, K.worked + 4, 6) * 0.12 });
    const reg = c.saloon.userData.register; reg.userData.drawer.position.z = 0.04 + E(f, K.worked + 2, K.worked + 6) * 0.3;
    c.coins.forEach((cn, i) => { const k = U.ramp(f, K.worked + 4 + i, K.worked + 22 + i); if (k <= 0 || k >= 1) return; cn.visible = true; const a = i * 2.4; cn.position.set(1.9 + Math.cos(a) * k * 0.7, 1.5 + Math.sin(k * Math.PI) * 0.8, -4.3 + Math.sin(a) * k * 0.4); cn.rotation.set(f * 0.5 + i, f * 0.3, 0); });
    const t = U.ramp(f, K.worked - 2, K.in1913);
    const d = camAt(c, v(-1.5 + t * 1.5, 3.4 - t * 0.6, 5.5 - t * 1.0), v(0.6, 1.3, -3.2), 50, 0.02);
    return { set: 'saloon', focus: d, aperture: 0.25, shadowAt: v(0, 0, -2), mblur: whip(c, f, K.worked - 2, K.in1913 - 2, false, true) };
  } },
  // Q: "...in 1913, Chicago moved to ban it." the council chamber, the gavel
  { a: K.in1913 - 2, b: K.only - 2, run(c, f) { c.preset('chamber'); const C = c.CHAMBER;
    c.alder.forEach((p, i) => { const dk = c.chamber.userData.desks[i * 1 + (i > 6 ? 3 : 0)] || c.chamber.userData.desks[i]; stick(c, p, f, C.clone().add(dk).add(v(0, 0, 0.1)), Math.PI, { b0: i * 7, arms: [f >= K.banit && i % 3 === 0 ? 2.7 : 0.6, 0.6], mouth: f >= K.banit ? 'grin' : 'smile', tilt: -0.05 }); });
    stick(c, c.president, f, C.clone().add(v(0, 0.8, -6.2)), 0, { b0: 20, arms: [0.3, f >= K.banit - 10 ? 1.6 + (f >= K.banit - 2 ? -0.9 * U.kick(f, K.banit - 2, 4) : 0.5) : 0.6], mouth: f >= K.banit ? 'worried' : 'smile', brow: -1 });
    const gv = c.chamber.userData.gavel; const up = E(f, K.banit - 10, K.banit - 3), down = f >= K.banit - 2; gv.rotation.z = down ? 0 : up * 1.0; gv.position.y = 2.3 + (down ? 0 : up * 0.25);
    starAt(c, f, K.banit - 1, C.clone().add(v(0.8, 2.3, -6.6)), 0.4);
    const t = U.ramp(f, K.in1913, K.only);
    const d = camAt(c, C.clone().add(v(1.5 - t * 1.5, 5.2 - t * 1.6, 9.5 - t * 6.0)), C.clone().add(v(0, 2.2, -6.5)), 46, 0.0);
    return { set: 'chamber', focus: d, aperture: 0.25, shadowAt: C.clone().add(v(0, 0, -3)), mblur: whip(c, f, K.in1913 - 2, K.only - 2, true, false), shake: f >= K.banit - 2 && f < K.banit + 4 ? 0.6 : 0 };
  } },
  // R: "Only one saloonkeeper showed up" alone on the empty benches; pull back
  { a: K.only - 2, b: K.defend - 6, run(c, f) { c.preset('chamber'); const C = c.CHAMBER;
    stick(c, c.keeper, f, C.clone().add(v(-6, 0, 6.0)), Math.PI, { b0: 12, arms: [0.4, 0.4], mouth: 'smile', hop: U.kick(f, K.only + 4, 6) * 0.1 });
    c.alder.slice(0, 8).forEach((p, i) => { stick(c, p, f, C.clone().add(v(3 + (i % 4) * 1.8, 0, 7.4 + Math.floor(i / 4) * 1.0)), Math.PI, { b0: i * 9, mouth: 'smile', arms: [0.5, 0.5] }); });
    const t = E(f, K.only - 2, K.defend);
    const d = camAt(c, C.clone().add(v(-5.4 + t * 3.5, 2.3 + t * 2.8, 2.6 - t * 3.2)), C.clone().add(v(-6 + t * 1.2, 1.8, 6.2)), 46, 0.0);
    return { set: 'chamber', focus: d, aperture: 0.4, shadowAt: C.clone().add(v(-3, 0, 6)) };
  } },
  // S: "...to defend the free lunch." close on the keeper holding up a ham
  { a: K.defend - 6, b: K.heres - 2, run(c, f) { c.preset('chamber'); const C = c.CHAMBER; const kp = C.clone().add(v(-6, 0, 6.0));
    stick(c, c.keeper, f, kp, Math.PI, { b0: 4, arms: [2.2, 0.4], spreadL: 0.7, mouth: 'grin', eyeScale: 1.1 });
    const ham = c.platter; ham.visible = true; ham.position.copy(c.handPos(c.keeper, 0)).add(v(0, 0.1, 0)); ham.scale.setScalar(0.6);
    const d = camAt(c, kp.clone().add(v(0.7, 2.3, -3.4)), kp.clone().add(v(0.2, 2.0, 0)), 44, 0.02);
    return { set: 'chamber', focus: d, aperture: 0.9, shadowAt: kp, mblur: whip(c, f, K.defend - 6, K.heres - 2, false, true) };
  } },
  // T: "Here's the twist." lights down, a spotlight on the lunch table, orbit
  { a: K.heres - 2, b: K.gift - 22, run(c, f) { c.preset('dark'); const P = v(6.6, 0.98, -2.0); const t = U.ramp(f, K.heres - 2, K.gift - 22);
    const a = -0.4 + t * 0.7; const d = camAt(c, P.clone().add(v(-Math.cos(a) * 3.2, 1.4, Math.sin(a) * 3.2)), P.clone().add(v(0, 0.2, 0)), 44, 0.03);
    return { set: 'saloon', focus: d, aperture: 0.8, shadowAt: P, spot: { i: 40, pos: P.clone().add(v(-0.5, 4.2, 0.4)), target: P }, mblur: whip(c, f, K.heres - 2, K.gift - 22, true, false) };
  } },
  // U: "The food was never the gift." the spread wrapped like a present; the bow pops off
  { a: K.gift - 22, b: K.salt - 2, run(c, f) { c.preset('dark'); const P = v(6.6, 0.98, -2.0);
    c.bow.visible = true; const pop = U.ramp(f, K.gift, K.gift + 10); c.bow.position.copy(P).add(v(0, 0.55 + pop * 0.9, 0)); c.bow.scale.setScalar(Math.max(0.001, 1 - pop)); c.bow.rotation.set(pop * 2, pop * 4, 0);
    starAt(c, f, K.gift, P.clone().add(v(0, 0.8, 0)), 0.4);
    const d = camAt(c, P.clone().add(v(-2.6 + U.ramp(f, K.gift - 22, K.salt) * 0.6, 1.45, 1.4)), P.clone().add(v(0, 0.35, 0)), 42, 0.02);
    return { set: 'saloon', focus: d, aperture: 0.9, shadowAt: P, spot: { i: 40, pos: P.clone().add(v(-0.5, 4.2, 0.4)), target: P } };
  } },
  // V: "The salt was the sale." a giant salt shaker in the spotlight, coins rain on "sale"
  { a: K.salt - 2, b: K.feeding - 18, run(c, f) { c.preset('dark'); const P = v(6.6, 0.98, -2.0);
    const sh = c.heroShaker; sh.visible = true; sh.scale.setScalar(6.5 * U.pop(f, K.salt - 2, 8) + 0.001); sh.position.copy(P).add(v(0, 0.02, 0)); sh.rotation.z = Math.sin(f * 0.5) * 0.05 * U.ramp(f, K.salt, K.sale);
    c.coins.forEach((cn, i) => { const k = U.ramp(f, K.sale - 2 + i * 2, K.sale + 14 + i * 2); if (k <= 0 || k >= 1) return; cn.visible = true; cn.scale.setScalar(2.5); const a = i * 2.4; cn.position.copy(P).add(v(Math.cos(a) * 0.9, 2.4 - k * 2.2, Math.sin(a) * 0.9)); cn.rotation.set(f * 0.4 + i, f * 0.2, 0); });
    starAt(c, f, K.sale, P.clone().add(v(0, 1.9, 0.4)), 0.6);
    const d = camAt(c, P.clone().add(v(-4.6, 1.6, 1.6)), P.clone().add(v(0, 1.05, 0)), 50, 0.04);
    return { set: 'saloon', focus: d, aperture: 0.6, shadowAt: P, spot: { i: 45, pos: P.clone().add(v(-0.5, 4.5, 0.4)), target: P } };
  } },
  // W: "He wasn't feeding you. He was seasoning you." the keeper salts Joe like a dish
  { a: K.feeding - 18, b: 99999, run(c, f) { c.preset('saloon'); const J = v(-1.0, 0, BAR_Z);
    const bite = Math.max(0, Math.sin(f * 0.16));
    stick(c, c.joe, f, J, 0.15, { arms: [0.3 + bite * 1.8, 0.4], spreadL: bite * -0.35, mouth: bite > 0.6 ? 'oh' : 'grin', blink: 0.5 });
    hold(c, c.pretzel, c.joe, 0, v(0, 0.02, 0)); c.pretzel.rotation.set(Math.PI / 2, 0, 0.3);
    const sea = f >= K.seasoning - 6; const kp = v(0.05, 0, -2.85);
    stick(c, c.keeper, f, kp, faceTo(kp, J) + 1.15, { b0: 10, arms: [sea ? 2.7 : 0.4, 0.4], spreadL: sea ? -0.5 : 0, mouth: sea ? 'grin' : 'smile', look: [0.6, -0.3], hop: U.kick(f, K.seasoning - 6, 6) * 0.08 });
    if (sea) { c.heroShaker.visible = true; c.heroShaker.scale.setScalar(1.8); c.heroShaker.position.copy(J).add(v(0.15, 2.85, 0.05)); c.heroShaker.rotation.z = Math.PI * 0.85 + Math.sin(f * 1.1) * 0.2;
      salt(c, f, J.clone().add(v(0.0, 2.8, 0.05)), 1.2, 0.3, 0.9); }
    const t = U.ramp(f, K.feeding - 18, 1417);
    const d = camAt(c, v(-0.3, 2.35, 1.9 - t * 0.6), v(-0.5, 2.0, -3.1), 46, 0.02);
    return { set: 'saloon', focus: d, aperture: 0.9, shadowAt: J };
  } },
];
export const XF = [];
