import * as THREE from 'three';
import * as U from './util.js';
import { TOWN, MODERN, GLOBE } from './sets.js';

const WORDS = (await (await fetch('./voice/words.json')).json()).map(w => ({ w: w.w.toLowerCase().replace(/[^a-z0-9]/g, ''), s: w.s, e: w.e }));
const F = s => Math.round(s * 30);
const w = (word, after = 0) => { const x = WORDS.find(o => o.w === word && F(o.s) >= after); if (!x) { console.error('word not found', word, after); return after; } return F(x.s); };
export const DURATION = 1068;

const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const L = (a, b, t) => a.clone().lerp(b, t);
function camAt(c, pos, look, fov, roll = 0, up = null) { c.cam.position.copy(pos); if (up) c.cam.up.copy(up); else c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; return c.cam.position.distanceTo(look); }
function whip(c, f, a, b, inn = true, out = true) { let k = 0; if (out && f >= b - 6) k = U.ramp(f, b - 6, b); if (inn && f < a + 6) k = -(1 - U.ramp(f, a, a + 6)); if (!k) return 0; c.cam.rotateY(-k * Math.abs(k) * 0.55); return Math.abs(k) * 1.2; }
const faceTo = (from, to) => Math.atan2(to.x - from.x, to.z - from.z);
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); }
function starAt(c, s, f, f0, pos, size = 0.3) { const k = U.ramp(f, f0, f0 + 9); if (f < f0 || k >= 1) return; s.visible = true; s.position.copy(pos); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.2); s.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, f, f0, pos, size) { if (f < f0) return; const k = ((f - f0) % 24) / 24; c.ring.visible = true; c.ring.position.copy(pos); c.ring.quaternion.copy(c.cam.quaternion); c.ring.scale.setScalar(size * (1 + k * 0.4) * U.easeOut(U.ramp(f, f0, f0 + 6))); c.ring.material.opacity = 1 - k * 0.7; }
function arrowAt(c, i, f, f0, tip, dir, len) { if (f < f0) return; const a = c.arrows[i]; a.visible = true; const d = dir.clone().normalize(); const k = U.easeOut(U.ramp(f, f0, f0 + 7)); const bob = Math.sin((f - f0) * 0.4) * 0.12 * len;
  a.quaternion.setFromUnitVectors(v(0, 1, 0), d); a.scale.set(len, len * k, len); a.position.copy(tip).addScaledVector(d, -len * k - bob); }
function hold(o, p, c, i, off = v(0, 0, 0)) { o.visible = true; o.position.copy(c.handPos(p, i)).add(off); }
const T = (x, y, z) => TOWN.clone().add(v(x, y, z)), M = (x, y, z) => MODERN.clone().add(v(x, y, z)), G = (x, y, z) => GLOBE.clone().add(v(x, y, z));
const along = (pts, t) => { const seg = []; let tot = 0; for (let i = 0; i < pts.length - 1; i++) { const d = pts[i].distanceTo(pts[i + 1]); seg.push(d); tot += d; } let d = U.clamp(t) * tot, i = 0; while (i < seg.length - 1 && d > seg[i]) { d -= seg[i]; i++; } return { p: pts[i].clone().lerp(pts[i + 1], Math.min(1, d / seg[i])), dir: pts[i + 1].clone().sub(pts[i]) }; };

// the milk case's trip: by the door -> down the right aisle -> along the back wall to the far corner
const CASE_PATH = [T(4.35, 0, 2.3), T(3.1, 0, 1.2), T(3.1, 0, -8.9), T(-3.9, 0, -9.3)];
const FRANK_BEHIND = 1.15;
function caseAt(c, t) { const { p, dir } = along(CASE_PATH, t); const ry = Math.atan2(dir.x, dir.z) + Math.PI / 2; c.milkCase.visible = true; c.milkCase.position.copy(p); c.milkCase.rotation.y = t >= 0.999 ? 0 : ry; return { p, dir: dir.normalize() }; }
const FRANK_POST = T(-2.4, 0, 0.55), DOOR = T(1.5, 0, 4.0);
const K = { milk: w('milk'), back: w('back'), meet: w('meet'), frank: w('frank'), manager: w('manager'), bankrupt: w('bankrupt'), noticed: w('noticed'), sprinting: w('sprinting'), one: w('one'), bottle: w('bottle'),
  walking: w('walking'), out: w('out', 380), frank2: w('frank', 390), idea: w('idea'), moved: w('moved'), farthest: w('farthest'), corner: w('corner'), store2: w('store', 520), now: w('now'), dad: w('dad'), single: w('single'),
  walk: w('walk'), bread: w('bread'), snacks: w('snacks'), canned: w('canned'), reach: w('reach'), by: w('by'), dairy: w('dairy'), empty: w('empty'), four: w('four'), impulse: w('impulse'), that: w('that', 840), worked: w('worked'),
  nearly: w('nearly'), supermarket: w('supermarket'), earth: w('earth'), uses: w('uses'), empty2: w('empty', 1010), wallet: w('wallet') };
const shelfCustomers = (c, f) => { /* background shoppers in the old store */ };

export const SHOTS = [
  // 1 HOOK: down a modern aisle to the milk at the very back, a big red arrow bouncing over it
  { a: 0, b: K.milk - 2, run(c, f) { c.preset('modern'); const t = U.ramp(f, 0, K.milk);
    stick(c, c.shopper, f, M(0.6, 0, -9 - t * 3.5), Math.PI, { walk: 1, arms: [1.0, 1.0], b0: 40 }); c.cart.visible = true; c.cart.position.copy(M(0.6, 0, -10.0 - t * 3.5)); c.cart.rotation.y = Math.PI / 2;
    c.mods.forEach((p, i) => stick(c, p, f, M([-3.5, 3.5, -3.5, 3.5][i], 0, [-8, -14, -19, -24][i] + Math.sin(f * 0.02 + i)), [Math.PI / 2, -Math.PI / 2, 0.3, Math.PI][i], { walk: i === 3 ? 1 : 0, arms: [0.8, 1.2], mouth: 'smile', b0: 7 + i * 20, yaw: 0.4 }));
    arrowAt(c, 0, f, 0, M(0, 2.9, -32.4), v(0, -1, 0), 1.6);
    const d = camAt(c, M(0.05, 1.55 + t * 0.15, 6 - t * 5), M(0, 1.9, -33), 38, 0);
    return { set: 'modern', focus: 22, aperture: 0.15, shadowAt: M(0, 0, -6) };
  } },
  // 2 the shopper finally reaches the dairy wall, worn out
  { a: K.milk - 2, b: K.meet, run(c, f) { c.preset('modern'); const a = K.milk - 2, t = U.ramp(f, a, K.meet); const P = M(0.5, 0, -31.3); const arrive = E(f, a, a + 18);
    const pant = f > a + 18 ? Math.abs(Math.sin(f * 0.35)) * 0.12 : 0; stick(c, c.shopper, f, L(M(0.5, 0, -27.5), P, arrive), arrive < 1 ? Math.PI : 0.4 - E(f, a + 18, a + 26) * 0.4, { walk: arrive < 1 ? 1 : 0, mouth: 'worried', brow: 0.9, lean: 0.25 + pant, arms: [0.6, 0.6], spreadL: 0.2, spreadR: 0.2, squash: pant * 0.4, b0: 60 });
    c.cart.visible = true; c.cart.position.copy(L(M(1.7, 0, -27.0), M(1.7, 0, -30.2), arrive)); c.cart.rotation.y = Math.PI / 2;
    arrowAt(c, 0, f, a, M(-0.6, 2.85, -33.0), v(0, -1, 0), 1.0); ringAt(c, f, K.back - 2, M(-0.6, 1.55, -33.0), 0.55);
    const d = camAt(c, M(1.4 - t * 0.3, 2.0, -25.6 - t * 0.6), M(0.0, 1.7, -32.4), 46, 0.02);
    return { set: 'modern', focus: d * 0.85, aperture: 0.4, shadowAt: M(0, 0, -31), mblur: whip(c, f, a, K.meet, false, true) };
  } },
  // 3 1930s street: Frank steps out of his market and waves
  { a: K.meet, b: K.manager, run(c, f) { c.preset('street'); const a = K.meet, t = U.ramp(f, a, K.manager);
    const out = E(f, a + 2, a + 16); stick(c, c.frank, f, L(T(1.5, 0, 3.6), T(1.1, 0.12, 5.2), out), out < 1 ? 0 : 0.25, { walk: out < 1 ? 1 : 0, arms: [0, f > K.frank + 2 ? 2.7 + Math.sin(f * 0.6) * 0.25 : 0], spreadR: 0.3, mouth: 'grin', b0: 30 });
    c.cust.forEach((p, i) => { if (i > 2) return; const dir = i % 2 ? 1 : -1; stick(c, p, f, T((i === 0 ? 8 : i === 1 ? -8 : 13) + dir * (f - a) * 0.035, 0.12, 5.6 + (i % 2) * 0.6), dir > 0 ? Math.PI / 2 : -Math.PI / 2, { walk: 1, ph: i, b0: 10 + i * 9 }); });
    const d = camAt(c, T(4.8 - t * 1.0, 1.9 + t * 0.3, 15.5 - t * 1.5), T(-0.2, 2.6, 4.0), 50, 0.02);
    return { set: 'town', focus: d * 0.75, aperture: 0.2, shadowAt: T(0, 0, 6), mblur: whip(c, f, a, K.manager, true, false) };
  } },
  // 4 inside the little market: Frank behind the counter, wiping, hoping for customers
  { a: K.manager, b: K.bankrupt - 6, run(c, f) { c.preset('store'); const a = K.manager, t = U.ramp(f, a, K.bankrupt - 6);
    stick(c, c.frank, f, FRANK_POST, 0.2, { arms: [1.1 + Math.sin(f * 0.4) * 0.15, 0.3], spreadL: -0.3 + Math.sin(f * 0.4) * 0.25, mouth: f > K.bankrupt - 30 ? 'worried' : 'smile', yaw: Math.sin(f * 0.05) * 0.3, b0: 50 });
    caseAt(c, 0); c.SETS.town.userData.fan.rotation.y = f * 0.12;
    const d = camAt(c, T(3.4 - t * 0.6, 2.5, 3.6), T(-1.8 + t * 0.3, 1.3, 0.0 - t * 0.8), 54, -0.02);
    return { set: 'town', focus: d * 0.7, aperture: 0.25, shadowAt: T(0, 0, -2) };
  } },
  // 5 "...going bankrupt": the till drawer opens, a moth flies out
  { a: K.bankrupt - 6, b: K.noticed + 6, run(c, f) { c.preset('store'); const a = K.bankrupt - 6; const R = c.SETS.town.userData.register; const op = E(f, K.bankrupt, K.bankrupt + 5); R.userData.drawer.position.z = op * 0.34;
    const mf = f - K.bankrupt - 3; if (mf > 0) { R.updateMatrixWorld(true); const base = R.localToWorld(v(0, 0.2, 0.35)); c.moth.visible = true; c.moth.position.copy(base).add(v(Math.sin(mf * 0.25) * 0.25, mf * 0.028, mf * 0.04)); c.moth.lookAt(c.cam.position); c.moth.userData.wings.forEach((wg, i) => wg.rotation.x = (i ? 1 : -1) * Math.sin(f * 1.6) * 0.8); }
    stick(c, c.frank, f, FRANK_POST, 0.1, { arms: [0.9, 0.9], spreadL: -0.2, spreadR: -0.2, mouth: f > K.bankrupt + 4 ? 'oh' : 'worried', eyeScale: f > K.bankrupt + 4 ? 1.3 : 1, brow: 1, tilt: f > K.bankrupt + 4 ? -0.1 : 0.15, b0: 70 });
    const d = camAt(c, T(-1.0, 2.45, 3.7), T(-1.9, 1.55, 0.9), 44, 0.03);
    return { set: 'town', focus: d, aperture: 0.6, shadowAt: FRANK_POST };
  } },
  // 6 customers sprint in through the door
  { a: K.noticed + 6, b: K.one, run(c, f) { c.preset('store'); const a = K.noticed + 6, t = U.ramp(f, a, K.one); const tu = c.SETS.town.userData;
    caseAt(c, 0); tu.door.rotation.y = 1.25; tu.bell.rotation.z = Math.sin(f * 0.9) * 0.4 * Math.exp(-((f - a) % 30) / 12);
    c.cust.forEach((p, i) => { const k = U.ramp(f, a + i * 9, a + i * 9 + 26); if (k <= 0) return; const P = along([T(1.5, 0, 6), T(1.5, 0, 3.2), T(3.3 - i * 0.05, 0, 2.6 - i * 0.55)], k).p; stick(c, p, f, P, k < 1 ? faceTo(P, T(3.4, 0, 2.3 - i * 0.5)) : Math.PI / 2, { run: k < 1 ? 1 : 0, arms: k < 1 ? [0, 0] : [0.5, 1.4], mouth: 'grin', ph: i * 2, b0: 15 + i * 11 }); });
    stick(c, c.frank, f, FRANK_POST, 0.9, { arms: [0.3, 0.3], mouth: 'oh', eyeScale: 1.2, yaw: 0.3, b0: 5 });
    const d = camAt(c, T(-2.2 + t * 0.4, 2.3, -0.9), T(2.6, 1.2, 2.8), 52, 0.02);
    return { set: 'town', focus: d * 0.9, aperture: 0.3, shadowAt: T(2, 0, 2) };
  } },
  // 7 "...for one bottle of milk": a hand takes one bottle from the case by the door
  { a: K.one, b: K.walking, run(c, f) { c.preset('store'); const a = K.one, t = U.ramp(f, a, K.walking); caseAt(c, 0);
    const P = T(3.35, 0, 3.0); const grab = E(f, K.bottle - 6, K.bottle + 2);
    stick(c, c.cust[1], f, P, Math.PI / 2 - grab * 0.3, { arms: [0.3, 0.6 + grab * 0.6], mouth: 'grin', lean: 0.05, b0: 30 });
    c.milkCase.updateMatrixWorld(true); const from = c.milkCase.userData.bottles[10].getWorldPosition(new THREE.Vector3()); c.milkCase.userData.bottles[10].visible = grab < 0.5;
    const b = c.bottles[0]; b.visible = grab >= 0.5; if (grab >= 0.5) hold(b, c.cust[1], c, 1, v(0, -0.2, 0));
    ringAt(c, f, K.bottle, (grab >= 0.5 ? b.position.clone() : from).add(v(0, 0.22, 0)), 0.32); starAt(c, c.star, f, K.milk - 0 > K.bottle ? K.bottle + 8 : K.bottle + 8, from.clone().add(v(0, 0.5, 0)), 0.15);
    const d = camAt(c, T(0.8 + t * 0.2, 1.75, 2.7), T(3.9, 1.15, 2.6), 54, 0.02);
    const r = { set: 'town', focus: d, aperture: 0.6, shadowAt: P }; c.milkCase.userData.bottles[10].visible = grab < 0.5; return r;
  } },
  // 8 "...walking straight back out" while Frank folds his arms
  { a: K.walking, b: K.frank2, run(c, f) { c.preset('store'); const a = K.walking, t = U.ramp(f, a, K.frank2); caseAt(c, 0); c.milkCase.userData.bottles.forEach((b, i) => b.visible = i % 3 !== 1);
    [1, 0].forEach((ci, j) => { const k = U.ramp(f, a + j * 12, a + j * 12 + 36); const P = along([T(3.1, 0, 2.0 - j * 0.5), T(1.5, 0, 3.0), T(1.5, 0, 6.5)], k).p; stick(c, c.cust[ci], f, P, faceTo(P, T(1.5, 0, 7)), { walk: 1, arms: [0, 1.0], mouth: 'smile', ph: j, b0: 22 });
      hold(c.bottles[j], c.cust[ci], c, 1, v(0, -0.2, 0)); });
    stick(c, c.frank, f, FRANK_POST, 0.7, { arms: [1.25, 1.25], spreadL: -0.75, spreadR: -0.75, twistL: 0.6, twistR: -0.6, mouth: 'worried', brow: 1, yaw: 0.35, b0: 12 });
    const d = camAt(c, T(-0.4 + t * 0.4, 2.25, -2.4), T(1.0, 1.15, 3.2), 54, 0.0);
    return { set: 'town', focus: d * 0.8, aperture: 0.3, shadowAt: T(0.5, 0, 2) };
  } },
  // 9 "Frank had an idea": light bulb!
  { a: K.frank2, b: K.moved - 4, run(c, f) { c.preset('store'); const a = K.frank2, t = U.ramp(f, a, K.moved); const idea = f >= K.idea - 2;
    stick(c, c.frank, f, FRANK_POST, 0, { arms: idea ? [0.3, 2.6] : [1.3, 1.6], spreadL: idea ? 0 : -0.6, spreadR: idea ? 0.2 : -0.2, mouth: idea ? 'grin' : 'worried', brow: idea ? -0.3 : 0.6, tilt: idea ? -0.12 : 0.15, eyeScale: idea ? 1.2 : 1, yaw: idea ? 0 : -0.4, hop: idea ? U.kick(f, K.idea - 2, 6) * 0.15 : 0, b0: 40 });
    if (idea) { c.bulb.visible = true; c.bulb.position.copy(FRANK_POST).add(v(0, 2.55 + Math.sin(f * 0.3) * 0.03, 0)); c.bulb.scale.setScalar(U.pop ? Math.min(1.25, U.easeOut(U.ramp(f, K.idea - 2, K.idea + 4)) * 1.25) : 1); c.bulb.quaternion.copy(c.cam.quaternion); }
    starAt(c, c.star, f, K.idea, FRANK_POST.clone().add(v(0.4, 2.6, 0.2)), 0.25);
    const d = camAt(c, FRANK_POST.clone().add(v(0.35, 2.05 + t * 0.1, 3.3 - t * 0.3)), FRANK_POST.clone().add(v(0, 1.95, 0)), 46, 0.03);
    return { set: 'town', focus: d, aperture: 0.7, shadowAt: FRANK_POST };
  } },
  // 10 Frank shoves the refrigerated milk case away from the door
  { a: K.moved - 4, b: K.farthest, run(c, f) { c.preset('store'); const a = K.moved - 4, t = U.ramp(f, a, K.farthest); const k = E(f, a + 4, K.farthest + 30) * 0.55;
    const { p, dir } = caseAt(c, k); const F = p.clone().addScaledVector(dir, -FRANK_BEHIND); stick(c, c.frank, f, F, Math.atan2(dir.x, dir.z), { walk: 1, lean: 0.3, arms: [1.4, 1.4], spreadL: -0.15, spreadR: -0.15, mouth: 'grin', brow: -0.4, b0: 12 });
    c.SETS.town.userData.fan.rotation.y = f * 0.12;
    const d = camAt(c, p.clone().add(v(0.2, 2.3, -3.4)), p.clone().add(v(0, 1.0, 0.7)), 54, -0.03);
    return { set: 'town', focus: d, aperture: 0.35, shadowAt: p };
  } },
  // 11 overhead plan: the case ends up in the farthest corner, the long walk drawn on the floor
  { a: K.farthest, b: K.now, run(c, f) { c.preset('store'); const a = K.farthest, t = U.ramp(f, a, K.now); const tu = c.SETS.town.userData; tu.ceiling.visible = false;
    const k = 0.55 + E(f, a, K.store2 - 4) * 0.45; const { p, dir } = caseAt(c, k); const F = p.clone().addScaledVector(dir.lengthSq() ? dir : v(-1, 0, 0), -FRANK_BEHIND); stick(c, c.frank, f, F, k < 1 ? Math.atan2(dir.x, dir.z) : Math.PI, { walk: k < 1 ? 1 : 0, lean: k < 1 ? 0.3 : 0, arms: k < 1 ? [1.4, 1.4] : [0, 2.6], mouth: 'grin', b0: 12 });
    const reveal = U.ramp(f, K.store2 - 2, K.store2 + 14); tu.path.forEach((d, i) => d.visible = i / tu.path.length < reveal);
    ringAt(c, f, K.corner, T(-3.9, 1.0, -9.1), 1.2); starAt(c, c.star, f, K.store2 - 2, T(-3.9, 2.4, -9.2), 0.7);
    const d = camAt(c, T(0.0, 16.5 - t * 0.8, -3.0), T(0, 0, -3.05), 50, 0.0, v(0, 0, -1));
    return { set: 'town', focus: d, aperture: 0.0, shadowAt: T(0, 0, -3), mblur: whip(c, f, a, K.now, false, true) };
  } },
  // 12 "Now, a dad running in for a single gallon"
  { a: K.now, b: K.single, run(c, f) { c.preset('street'); const a = K.now, t = U.ramp(f, a, K.single); const k = E(f, K.dad - 8, K.single + 2);
    const P = along([T(9, 0.12, 5.6), T(2.6, 0.12, 5.3), T(1.5, 0.12, 4.4)], k).p; stick(c, c.dad, f, P, faceTo(P, T(1.5, 0, 3.6)), { run: 1, arms: [0, 0], mouth: 'smile', b0: 12 });
    c.cust.forEach((p, i) => { if (i > 1) return; stick(c, p, f, T(-4 + i * 2.5 - (f - a) * 0.03, 0.12, 5.9 + i * 0.3), -Math.PI / 2, { walk: 1, ph: i, b0: 10 + i * 9 }); });
    const d = camAt(c, T(6.0 - t * 2.0, 1.9, 12.5 - t * 1.0), P.clone().add(v(-0.8, 1.4, 0)), 46, 0.02);
    return { set: 'town', focus: d, aperture: 0.25, shadowAt: P, mblur: whip(c, f, a, K.single, true, false) };
  } },
  // 13 inside the door: one finger up, and the milk is... way back there
  { a: K.single, b: K.walk + 4, run(c, f) { c.preset('store'); const a = K.single, t = U.ramp(f, a, K.walk + 4); caseAt(c, 1);
    const P = T(1.5, 0, 1.5); stick(c, c.dad, f, P, Math.PI + 0.35, { arms: [0.2, f > K.single + 18 ? 0.6 : 2.4], spreadR: 0.1, mouth: f > K.single + 18 ? 'worried' : 'smile', brow: f > K.single + 18 ? 1 : 0, yaw: -0.3, b0: 20 });
    ringAt(c, f, K.single + 16, T(-3.9, 1.8, -9.2), 1.0); arrowAt(c, 0, f, K.single + 16, T(-3.9, 2.4, -9.2), v(0, -1, 0), 0.8);
    const d = camAt(c, T(2.8 - t * 0.15, 3.15, 3.75), T(-2.0, 0.8, -7.0), 48, 0.02);
    return { set: 'town', focus: d * 0.6, aperture: 0.15, shadowAt: P };
  } },
  // 14 past the bread...
  { a: K.walk + 4, b: K.snacks - 2, run(c, f) { c.preset('store'); const a = K.walk + 4, t = U.ramp(f, a, K.snacks - 2); caseAt(c, 1);
    const P = T(0.4, 0, 1.4 - t * 2.4); const grab = E(f, K.bread, K.bread + 8);
    stick(c, c.dad, f, P, Math.PI, { walk: 1, arms: [0.3 + grab * 0.9, 0.3], spreadL: grab * 0.2, yaw: grab < 1 ? -0.6 * (1 - grab) - 0.3 : 0, mouth: grab > 0.5 ? 'grin' : 'oh', b0: 30 });
    if (grab > 0.4) { hold(c.held[0], c.dad, c, 0, v(0, 0.05, 0)); }
    starAt(c, c.star, f, K.bread, T(-0.9, 1.5, P.z - TOWN.z - 0.6), 0.2);
    const d = camAt(c, P.clone().add(v(0.5, 1.85, -3.0)), P.clone().add(v(-0.3, 1.25, 0)), 52, 0.02);
    return { set: 'town', focus: d, aperture: 0.4, shadowAt: P };
  } },
  // 15 ...the snacks...
  { a: K.snacks - 2, b: K.canned - 2, run(c, f) { c.preset('store'); const a = K.snacks - 2, t = U.ramp(f, a, K.canned - 2); caseAt(c, 1);
    const P = T(0.45, 0, -3.6 - t * 0.6); const grab = E(f, a + 2, a + 10);
    stick(c, c.dad, f, P, Math.PI - grab * 0.9, { walk: grab < 1 ? 1 : 0, arms: [1.0, 0.3 + grab * 1.0], spreadR: -grab * 0.1, mouth: 'grin', b0: 30 });
    hold(c.held[0], c.dad, c, 0, v(0, 0.05, 0)); if (grab > 0.5) hold(c.held[1], c.dad, c, 1, v(0, -0.14, 0));
    starAt(c, c.star, f, a + 6, T(1.0, 1.6, -4.0), 0.2);
    const d = camAt(c, P.clone().add(v(-0.5, 2.1, -3.4)), P.clone().add(v(0.3, 1.25, 0)), 52, -0.02);
    return { set: 'town', focus: d, aperture: 0.4, shadowAt: P };
  } },
  // 16 ...and the canned goods, just to reach it
  { a: K.canned - 2, b: K.by, run(c, f) { c.preset('store'); const a = K.canned - 2, t = U.ramp(f, a, K.by); caseAt(c, 1);
    const P = along([T(0.45, 0, -4.4), T(0.45, 0, -7.2), T(-1.6, 0, -8.6)], E(f, a, K.by + 8)).p; const grab = E(f, K.canned + 6, K.canned + 14);
    stick(c, c.dad, f, P, Math.PI + (t > 0.8 ? -0.9 : 0), { walk: 1, arms: [1.0, 1.0], spreadL: -0.1, spreadR: -0.1, mouth: 'grin', yaw: grab < 1 ? 0.5 : 0, b0: 30 });
    const hm = c.handPos(c.dad, 0).add(c.handPos(c.dad, 1)).multiplyScalar(0.5); c.held[0].visible = c.held[1].visible = true; c.held[0].position.copy(hm).add(v(0, 0.02, 0)); c.held[1].position.copy(hm).add(v(0, 0.08, 0));
    if (grab > 0.5) { c.held[2].visible = true; c.held[2].position.copy(hm).add(v(0.12, 0.35, 0)); }
    starAt(c, c.star, f, K.canned + 8, T(-0.35, 0.9, -6.3), 0.25); arrowAt(c, 0, f, K.reach - 4, T(-3.9, 2.3, -9.2), v(0, -1, 0), 0.8);
    const d = camAt(c, T(0.9 - t * 0.3, 2.3, -9.5), P.clone().add(v(0, 1.1, 0)), 54, 0.02);
    return { set: 'town', focus: d, aperture: 0.35, shadowAt: P };
  } },
  // 17 he finally hits the dairy corner
  { a: K.by, b: K.empty, run(c, f) { c.preset('store'); const a = K.by, t = U.ramp(f, a, K.empty); caseAt(c, 1);
    const k = E(f, a, K.dairy + 4); const P = L(T(-1.6, 0, -8.4), T(-3.6, 0, -8.35), k); const g2 = E(f, K.aisle ?? K.dairy + 8, K.dairy + 16);
    stick(c, c.dad, f, P, k < 1 ? -Math.PI / 2 : Math.PI, { walk: k < 1 ? 1 : 0, arms: [1.0, 1.0], spreadL: -0.1, spreadR: -0.1, mouth: k < 1 ? 'smile' : 'grin', b0: 10 });
    const hm = c.handPos(c.dad, 0).add(c.handPos(c.dad, 1)).multiplyScalar(0.5); [[0, 0.02], [1, 0.08], [2, 0.38]].forEach(([i, y]) => { c.held[i].visible = true; c.held[i].position.copy(hm).add(v(i === 2 ? 0.12 : 0, y, 0)); });
    starAt(c, c.star, f, K.dairy, T(-3.9, 2.3, -9.1), 0.35);
    const d = camAt(c, T(0.4 - t * 0.2, 2.3, -8.3), T(-3.0, 1.2, -9.0), 52, 0.03);
    return { set: 'town', focus: d, aperture: 0.4, shadowAt: P };
  } },
  // 18 "...holding four impulse buys"
  { a: K.empty, b: K.that, run(c, f) { c.preset('store'); const a = K.empty, t = U.ramp(f, a, K.that); caseAt(c, 1);
    const P = T(-3.4, 0, -8.2); const four = f >= K.four;
    stick(c, c.dad, f, P, 0.15, { arms: [0.85, 0.85], spreadL: -0.14, spreadR: -0.14, mouth: f < K.four ? 'smile' : (f < K.impulse + 4 ? 'oh' : 'grin'), eyeScale: four && f < K.impulse + 4 ? 1.3 : 1, brow: four && f < K.impulse + 4 ? 0.8 : 0, tilt: 0.15, b0: 30 });
    const hm = c.handPos(c.dad, 0).add(c.handPos(c.dad, 1)).multiplyScalar(0.5); const off = [v(0, 0.0, 0.05), v(-0.13, 0.12, 0.05), v(0.12, 0.1, 0.06), v(0.0, 0.3, 0.05)]; c.held.forEach((h, i) => { h.visible = true; h.position.copy(hm).add(off[i]); h.rotation.y = 0.3; });
    
    c.held.forEach((h, i) => { const f0 = K.four + i * 4; starAt(c, c.stars[i], f, f0, h.position.clone().add(v(0, 0.25, 0.25)), 0.14); h.scale.setScalar(1 + U.kick(f, f0, 6) * 0.5); });
    
    const d = camAt(c, P.clone().add(v(0.4, 1.85, 3.3 - t * 0.4)), P.clone().add(v(0, 1.5, 0)), 46, 0.02);
    return { set: 'town', focus: d, aperture: 0.6, shadowAt: P };
  } },
  // 19 the trick works: the till fills, Frank beams
  { a: K.that, b: K.worked + 6, run(c, f) { c.preset('store'); const a = K.that, t = U.ramp(f, a, K.worked + 6); caseAt(c, 1); const R = c.SETS.town.userData.register; R.userData.drawer.position.z = 0.34;
    stick(c, c.frank, f, FRANK_POST, 0.15, { arms: [0.3, 2.6], spreadR: 0.2, mouth: 'grin', hop: Math.abs(Math.sin(f * 0.25)) * 0.05, b0: 33 });
    stick(c, c.dad, f, T(0.3, 0, 2.4), Math.PI + 0.5, { arms: [1.1, 1.1], mouth: 'smile', b0: 70 });
    stick(c, c.cust[2], f, T(1.2, 0, 2.9), Math.PI - 0.3, { arms: [1.0, 0.3], mouth: 'smile', b0: 20 }); stick(c, c.cust[3], f, T(2.0, 0, 3.3), Math.PI - 0.5, { arms: [0.3, 1.0], mouth: 'grin', b0: 50 });
    R.updateMatrixWorld(true); const tray = R.localToWorld(v(0, 0.2, 0.36)); c.coins.forEach((co, i) => { const k = ((f - a) * 0.05 + i / c.coins.length) % 1; co.visible = true; co.position.copy(tray).add(v(Math.sin(i * 2.1) * 0.2, (1 - k) * 1.4, Math.cos(i * 1.3) * 0.12)); co.rotation.set(f * 0.3 + i, f * 0.2, 0); });
    starAt(c, c.star, f, K.worked, FRANK_POST.clone().add(v(0.5, 2.3, 0.3)), 0.3);
    const d = camAt(c, T(-0.4 - t * 0.3, 2.5, 3.75), T(-2.3, 1.55, 0.6), 52, 0.02);
    return { set: 'town', focus: d * 0.85, aperture: 0.35, shadowAt: FRANK_POST, mblur: whip(c, f, a, K.worked + 6, false, true) };
  } },
  // 20 the whole planet: supermarkets pop up everywhere
  { a: K.worked + 6, b: K.supermarket + 4, run(c, f) { c.preset('globe'); const a = K.worked + 6, t = U.ramp(f, a, K.supermarket + 4); const gl = c.SETS.globe.userData;
    gl.earth.rotation.set(0.35, (f - a) * 0.012 + 2.2, 0); gl.marts.forEach((m, i) => { const f0 = a + 4 + i * 0.9; m.scale.setScalar(Math.min(1.25, U.easeOut(U.ramp(f, f0, f0 + 5)) * 1.25) - U.kick(f, f0 + 5, 6) * 0.0); });
    const d = camAt(c, G(0, 2.0 - t * 0.6, 19 - t * 3), G(0, 0, 0), 42, 0.05);
    return { set: 'globe', focus: d - 4, aperture: 0.1, shadowAt: G(0, 0, 0), mblur: whip(c, f, a, K.supermarket + 4, true, false) };
  } },
  // 21 a modern supermarket: shoppers trek past every aisle to the dairy wall
  { a: K.supermarket + 4, b: K.uses + 4, run(c, f) { c.preset('modern'); const a = K.supermarket + 4, t = U.ramp(f, a, K.uses + 4);
    c.mods.forEach((p, i) => { const x = [-3.5, 0, 3.5, 6.9][i]; const z = -6 - i * 3 - (f - a) * 0.06; stick(c, p, f, M(x, 0, z), Math.PI, { walk: 1, ph: i, arms: [1.0, 1.0], b0: 8 + i * 9 }); const ca = c.carts[i]; if (ca) { ca.visible = true; ca.position.copy(M(x, 0, z - 1.0)); ca.rotation.y = Math.PI / 2; } });
    arrowAt(c, 0, f, a + 4, M(0, 3.1, -32.6), v(0, -1, 0), 1.6);
    const d = camAt(c, M(0.0 + t * 0.3, 3.5 - t * 0.2, 5.2), M(0, 1.2, -24), 46, 0.0);
    return { set: 'modern', focus: 24, aperture: 0.12, shadowAt: M(0, 0, -12) };
  } },
  // 22 "...to empty your wallet": overflowing cart, wallet opens, a moth flies out
  { a: K.uses + 4, b: DURATION, run(c, f) { c.preset('modern'); const a = K.uses + 4, t = U.ramp(f, a, DURATION);
    const P = M(0.6, 0, -29.6); const op = E(f, K.empty2 - 2, K.empty2 + 4); const sad = f > K.wallet;
    stick(c, c.shopper, f, P, 0.15, { arms: [0.4, 1.35], spreadR: -0.2, mouth: sad ? 'worried' : (op > 0.5 ? 'oh' : 'smile'), eyeScale: op > 0.5 && !sad ? 1.25 : 1, brow: sad ? 1 : 0, tilt: 0.12, b0: 40 });
    c.cart.visible = true; c.cart.position.copy(M(-0.5, 0, -28.9)); c.cart.rotation.y = 0.5; c.cart.updateMatrixWorld(true);
    c.cartGoods.forEach((g, i) => { g.visible = true; g.position.copy(c.cart.localToWorld(v(-0.3 + (i % 4) * 0.2, 0.6 + Math.floor(i / 4) * 0.22, -0.15 + (i % 3) * 0.15))); g.rotation.y = i * 0.9; });
    const wl = c.wallet; hold(wl, c.shopper, c, 1, v(-0.05, 0.08, 0.06)); wl.quaternion.copy(c.cam.quaternion); wl.userData.flap.rotation.y = -op * 2.6;
    if (op > 0.6) { [0, 1, 2].forEach(i => wl.userData['bill' + i].visible = false); c.bills.forEach((b, i) => { const k = U.ramp(f, K.empty2 + i * 1.5, K.empty2 + i * 1.5 + 24); if (k <= 0 || k >= 1) return; b.visible = true; b.position.copy(wl.position).add(v(Math.sin(i * 2.4) * k * 1.2, k * 1.4 - k * k * 0.6, Math.cos(i * 1.7) * 0.4 * k)); b.rotation.set(f * 0.3 + i, f * 0.2, i); }); }
    const mf = f - K.wallet - 2; if (mf > 0) { c.moth.visible = true; c.moth.position.copy(wl.position).add(v(Math.sin(mf * 0.25) * 0.2, mf * 0.025, 0.1 + mf * 0.01)); c.moth.lookAt(c.cam.position); c.moth.userData.wings.forEach((wg, i) => wg.rotation.x = (i ? 1 : -1) * Math.sin(f * 1.6) * 0.8); }
    const d = camAt(c, P.clone().add(v(0.4 - t * 0.2, 1.95, 3.6 - t * 0.4)), P.clone().add(v(-0.25, 1.5, 0)), 46, 0.02);
    return { set: 'modern', focus: d, aperture: 0.6, shadowAt: P };
  } },
];
