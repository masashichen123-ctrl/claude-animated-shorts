import * as THREE from 'three';
import * as U from './util.js';
import { CABIN, HANGAR, LAB, SKY, SECTION } from './sets.js';

const WORDS = (await (await fetch('./voice/words.json')).json()).map(w => ({ w: w.w.toLowerCase().replace(/[^a-z0-9]/g, ''), s: w.s, e: w.e }));
const F = s => Math.round(s * 30);
const w = (word, after = 0) => { const x = WORDS.find(o => o.w === word && F(o.s) >= after); if (!x) { console.error('word not found', word, after); return after; } return F(x.s); };
export const DURATION = 1172;

const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const L = (a, b, t) => a.clone().lerp(b, t);
function camAt(c, pos, look, fov, roll = 0) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; return c.cam.position.distanceTo(look); }
function whip(c, f, a, b, inn = true, out = true) { let k = 0; if (out && f >= b - 6) k = U.ramp(f, b - 6, b); if (inn && f < a + 6) k = -(1 - U.ramp(f, a, a + 6)); if (!k) return 0; c.cam.rotateY(-k * Math.abs(k) * 0.55); return Math.abs(k) * 1.2; }
const faceTo = (from, to) => Math.atan2(to.x - from.x, to.z - from.z);
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); }
function starAt(c, f, f0, pos, size = 0.3) { const k = U.ramp(f, f0, f0 + 9); if (f < f0 || k >= 1) return; c.star.visible = true; c.star.position.copy(pos); c.star.quaternion.copy(c.cam.quaternion); c.star.rotateZ(f * 0.2); c.star.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, f, f0, pos, normal, size) { if (f < f0) return; const k = ((f - f0) % 24) / 24; c.ring.visible = true; c.ring.position.copy(pos); c.ring.lookAt(pos.clone().add(normal)); c.ring.scale.setScalar(size * (1 + k * 0.6) * U.easeOut(U.ramp(f, f0, f0 + 6))); c.ring.material.opacity = 1 - k * 0.8; }
function arrow(c, i, from, dir, len, f0, f) { const a = c.bigArrows[i]; if (f < f0) return; a.visible = true; const k = U.easeOut(U.ramp(f, f0, f0 + 8)); a.position.copy(from).addScaledVector(dir, Math.sin(f * 0.35 + i) * 0.04 * len); a.quaternion.setFromUnitVectors(v(0, 1, 0), dir.clone().normalize()); a.scale.set(len, len * k, len); }

// ---- the cabin: seat coordinates (row i, x) ----
const ROW = i => CABIN.z + 4 - 1.2 - i * 1.7;
const SEAT = (i, x) => v(CABIN.x + x, 0, ROW(i) - 0.32);
const SIT = 0.66;
const KID = SEAT(1, 1.55), MOM = SEAT(1, 0.86);
const HERO = v(2.38, 1.75, ROW(1)); // hero window centre (faces -x)
const HOLE = v(2.38 + 0.085, 1.75 - 0.98 * 0.3, ROW(1));
const PAXSEATS = [[0, -1.55], [0, -0.86], [2, -0.86], [2, 0.86], [2, 1.55], [3, -1.55], [3, 0.86], [4, -0.86]];
function seated(c, p, f, pos, st = {}) { stick(c, p, f, pos, st.ry ?? 0, { sit: SIT, arms: [0.55, 0.55], spreadL: -0.08, spreadR: -0.08, ...st }); }
const clearRow0 = c => { c.SETS.cabin.userData.seats[2].visible = false; c.SETS.cabin.userData.seats[3].visible = false; };
// move a posed stickman so his right hand sits on a point
function gripTo(c, p, pt, i = 1) { const h = c.handPos(p, i); p.position.add(pt.clone().sub(h)); }
function fillCabin(c, f, mood = {}) { c.pax.forEach((p, i) => { const [r, x] = PAXSEATS[i]; const m = typeof mood === 'function' ? mood(i) : mood; seated(c, p, f, SEAT(r, x), { b0: 7 + i * 13, ph: i, yaw: Math.sin(f * 0.02 + i) * 0.2, ...m }); }); }

// ---- the lab rig (world) ----
const RIG = LAB.clone().add(v(-0.6, 0, -2.6));
const RWIN = RIG.clone().add(v(0, 1.85, 0.02));
const RHOLE = RIG.clone().add(v(0, 1.85 - 0.98 * 0.3 * 1.9, 0.02 - 0.085 * 1.9));
const GAUGE = RIG.clone().add(v(2.2, 1.95, -0.3));
// ---- section ----
const S = SECTION; const SX = { inner: 2.6, middle: 2.78, outer: 2.98 }, WINY = 2.65, HOLEY = 2.35;

const K = { tiny: w('tiny'), hole: w('hole'), meet: w('meet'), tom: w('tom'), y1950: w('1950s'), engineer: w('engineer'), designing: w('designing'), first: w('first'), jets: w('jets'),
  back: w('back'), blowing: w('blowing'), massive: w('massive'), pressure: w('pressure'), tom2: w('tom', 380), outer: w('outer'), stress: w('stress'), feet: w('feet'), so: w('so'), drilled: w('drilled'),
  bleed: w('bleed'), hole2: w('hole', 600), middle: w('middle'), now: w('now'), equalizes: w('equalizes'), between: w('between'), making: w('making'), carry: w('carry'), inner: w('inner'), safe: w('safe'),
  even: w('even'), cracks: w('cracks'), that: w('that', 930), holds: w('holds'), together: w('together'), that2: w('that', 1000), defect: w('defect'), its: w('its', 1050), sucked: w('sucked'), cruising: w('cruising') };

export const SHOTS = [
  // 1 HOOK: close on the hero window, the tiny hole circled, kid staring in shock
  { a: 0, b: K.tiny - 14, run(c, f) { c.preset('cabin'); const t = U.ramp(f, 0, 48);
    seated(c, c.kid, f, KID, { ry: 0.35, yaw: 0.9, tilt: 0.05, mouth: 'oh', eyeScale: 1.25, brow: 0.6, arms: [0.9, 0.5], spreadL: 0.1 });
    seated(c, c.mom, f, MOM, { ry: 0.1, mouth: 'smile', yaw: 0.4 }); fillCabin(c, f);
    ringAt(c, f, -8, HOLE.clone().add(v(-0.015, 0, 0)), v(-1, 0, 0), 0.09);
    clearRow0(c); const d = camAt(c, v(0.75 + t * 0.1, 2.05, ROW(1) + 3.6 - t * 0.4), v(1.78, 1.5, ROW(1) - 0.15), 38, -0.03);
    return { set: 'cabin', focus: d, aperture: 0.9, shadowAt: KID };
  } },
  // 2 kid points at the hole, mom leans in
  { a: K.tiny - 14, b: K.meet, run(c, f) { c.preset('cabin'); const a = K.tiny - 14; const pt = E(f, a + 4, a + 12);
    seated(c, c.kid, f, KID, { ry: 0.5, yaw: 0.6 - pt * 0.9, mouth: f > K.hole ? 'grin' : 'oh', eyeScale: 1.15, arms: [0.5, 0.5 + pt * 0.9], spreadR: -pt * 0.9, twistR: 0 });
    seated(c, c.mom, f, MOM, { ry: 0.6, yaw: 0.3, lean: 0.1 * pt, mouth: 'oh' }); fillCabin(c, f);
    starAt(c, f, K.hole, HOLE.clone().add(v(-0.08, 0, 0)), 0.09); ringAt(c, f, a, HOLE.clone().add(v(-0.015, 0, 0)), v(-1, 0, 0), 0.07);
    clearRow0(c); const t = U.ramp(f, a, K.meet); const d = camAt(c, v(1.05 + t * 0.1, 2.55, ROW(1) + 2.9 - t * 0.3), v(1.6, 1.45, ROW(1) - 0.15), 46, 0.02);
    return { set: 'cabin', focus: d, aperture: 0.45, shadowAt: KID, mblur: whip(c, f, a, K.meet, false, true) };
  } },
  // 3 HANGAR wide: Tom walks in and waves
  { a: K.meet, b: K.y1950 + 24, run(c, f) { c.preset('hangar'); const a = K.meet, t = U.ramp(f, a, K.y1950 + 24); const H = HANGAR;
    const wave = f > K.tom + 2 ? 1 : 0; const T = H.clone().add(v(-2.2 + Math.min(t, 0.6) * 3.5, 0, 12.0));
    stick(c, c.tom, f, T, 0.4, { walk: t < 0.6 ? 1 : 0, arms: [0, wave ? 2.7 + Math.sin(f * 0.6) * 0.25 : 0], spreadR: wave * 0.3, mouth: 'grin', b0: 30 });
    c.workers.forEach((p, i) => stick(c, p, f, H.clone().add([v(7.2, 4.06, -3.6), v(-4.5, 0, -6), v(4, 0, 1.5)][i]), [-0.6, 0.8, -1.0][i], { arms: [1.0 + Math.sin(f * 0.25 + i) * 0.4, 0.4], mouth: 'smile', b0: 5 + i * 20, yaw: 0.2 }));
    const d = camAt(c, H.clone().add(v(3.2 - t * 1.2, 2.4 - t * 0.3, 18.2 - t * 1.5)), H.clone().add(v(-0.8, 2.9, -3)), 54, 0.02);
    return { set: 'hangar', focus: d * 0.6, aperture: 0.25, shadowAt: H.clone().add(v(0, 0, 0)), mblur: whip(c, f, a, K.y1950 + 24, true, false) };
  } },
  // 4 Tom at his drafting table: "1950s aerospace engineer designing..."
  { a: K.y1950 + 24, b: K.first + 6, run(c, f) { c.preset('hangar'); const a = K.y1950 + 24, t = U.ramp(f, a, K.first + 6); const D = HANGAR.clone().add(v(-11, 0, 6));
    const draw = Math.sin(f * 0.5) * 0.15;
    stick(c, c.tom, f, D.clone().add(v(1.3, 0, 0.45)), -1.25, { arms: [1.05 + draw, 1.2 - draw], spreadL: -0.25, spreadR: -0.15, tilt: 0.35, yaw: f > K.designing ? 0 : 0.5, mouth: f > K.designing ? 'grin' : 'smile', b0: 40 });
    const d = camAt(c, D.clone().add(v(-1.3 + t * 0.6, 2.7 - t * 0.15, 4.8 - t * 0.5)), D.clone().add(v(0.5, 1.45, 0.3)), 50, -0.03);
    return { set: 'hangar', focus: d, aperture: 0.55, shadowAt: D };
  } },
  // 5 low orbit round the jet, Tom points proudly: "the first high-altitude passenger jets"
  { a: K.first + 6, b: K.back, run(c, f) { c.preset('hangar'); const a = K.first + 6, t = U.ramp(f, a, K.back); const H = HANGAR;
    const T = H.clone().add(v(0.6, 0, 5.2)); const pt = E(f, a + 6, a + 14);
    stick(c, c.tom, f, T, 0.5 - pt * 0.9, { arms: [0, pt * 2.2], spreadR: pt * -0.3, yaw: pt * 0.6, mouth: 'grin', b0: 12 });
    c.workers.forEach((p, i) => stick(c, p, f, H.clone().add([v(7.2, 4.06, -3.6), v(-4.5, 0, -6), v(5.5, 0, 1.2)][i]), [-0.6, 0.8, -1.4][i], { arms: [1.0 + Math.sin(f * 0.25 + i) * 0.4, 0.4], mouth: 'smile', b0: 5 + i * 20 }));
    starAt(c, f, K.jets, H.clone().add(v(-4, 6.5, -8)), 1.0);
    const ang = -0.25 + t * 0.5; const ctr = H.clone().add(v(0, 0, 2)); const pos = ctr.clone().add(v(Math.sin(ang) * 10, 1.4 + t * 0.4, Math.cos(ang) * 10));
    const d = camAt(c, pos, H.clone().add(v(0, 4.2, -6)), 54, 0.0);
    return { set: 'hangar', focus: d * 0.7, aperture: 0.25, shadowAt: H.clone().add(v(0, 0, -6)), mblur: whip(c, f, a, K.back, false, true) };
  } },
  // 6 SKY: jet over the clouds, a window blows out mid-flight
  { a: K.back, b: K.massive - 8, run(c, f) { c.preset('sky'); const a = K.back, t = U.ramp(f, a, K.massive - 8); const J = c.SETS.sky.userData.jet;
    J.rotation.z = Math.sin(f * 0.05) * 0.02; J.position.y = Math.sin(f * 0.07) * 0.15;
    const bw = J.userData.windows[16]; const bf = K.blowing; J.updateMatrixWorld(true); const wp = bw.getWorldPosition(new THREE.Vector3());
    if (f >= bf) { c.blowHole.visible = true; const k = U.ramp(f, bf, bf + 30);
      c.debris.slice(0, 6).forEach((d, i) => { d.visible = k < 1; const dir = v(-1.5 - i * 0.3, (i - 2.5) * 0.4, 1.4 + (i % 3) * 0.4); d.position.copy(wp).addScaledVector(dir, k * 9); d.rotation.set(f * 0.4 + i, f * 0.3, i); d.scale.setScalar(i === 0 ? 2.2 : 1); });
      c.puffs.forEach((p, i) => { const kk = U.ramp(f, bf + i * 2, bf + 16 + i * 3); p.visible = kk > 0 && kk < 1; p.position.copy(wp).add(v(-kk * (2 + i * 0.5), (i % 3 - 1) * 0.3, 0.3 + kk * 1.2)); p.scale.setScalar(0.25 + kk * 0.6); }); }
    c.streaks.forEach((s, i) => { s.visible = true; const x = 14 - ((f * 1.4 + i * 9.3) % 34); s.position.copy(SKY).add(v(x, -3 + (i * 1.37) % 8, -4 + (i * 2.1) % 9)); s.scale.x = 3; });
    const pos = L(SKY.clone().add(v(24, 0.4, 24)), wp.clone().add(v(4.5, 0.35, 6.5)), E(f, a, bf + 2));
    const d = camAt(c, pos, L(SKY.clone().add(v(0, 0.3, 0)), wp, E(f, a + 6, bf + 2)), 40, -0.04);
    return { set: 'sky', focus: d, aperture: 0.3, shadowAt: SKY, shake: f >= bf && f < bf + 14 ? 1.6 : 0, flash: f >= bf && f < bf + 3 ? 0.5 : 0, mblur: whip(c, f, a, K.massive - 8, true, false) };
  } },
  // 7 CABIN chaos: the window is gone, papers and hats rush out, everyone screams
  { a: K.massive - 8, b: K.tom2, run(c, f) { c.preset('chaos'); const a = K.massive - 8; const hero = c.SETS.cabin.userData.hero.userData;
    [hero.inner, hero.middle, hero.outer].forEach(p => p.visible = false); hero.hole.visible = false;
    seated(c, c.kid, f, KID, { ry: -0.3, mouth: 'oh', eyeScale: 1.35, brow: 1, arms: [2.6, 2.6], spreadL: 0.4, spreadR: 0.4, lean: -0.15, roll: Math.sin(f * 0.9) * 0.08 });
    seated(c, c.mom, f, MOM, { ry: -0.2, mouth: 'oh', eyeScale: 1.3, brow: 1, arms: [2.5, 2.3], spreadL: 0.5, spreadR: 0.3, roll: Math.sin(f * 0.8 + 1) * 0.08 });
    fillCabin(c, f, i => ({ mouth: 'oh', eyeScale: 1.25, brow: 1, arms: [1.6 + Math.sin(f * 0.7 + i) * 0.5, 2.2], spreadL: 0.3, spreadR: 0.3, yaw: 0.6, lean: -0.05 }));
    c.papers.forEach((p, i) => { p.visible = true; const k = ((f - a) * 0.025 + i * 0.083) % 1; const st = v(-1.6 + (i % 4) * 0.7, 1.2 + (i % 3) * 0.5, ROW(3) + (i % 5) * 0.8); p.position.copy(L(st, HERO.clone().add(v(0.4, 0, 0)), U.easeIn(k, 1.6))); p.rotation.set(f * 0.3 + i, f * 0.21 + i * 2, f * 0.17); });
    c.hats.forEach((h, i) => { h.visible = true; const k = ((f - a) * 0.02 + i * 0.33) % 1; h.position.copy(L(v(-1.4 + i * 0.6, 2.4, ROW(2 + i)), HERO, U.easeIn(k, 1.8))); h.rotation.set(f * 0.25 + i, 0, f * 0.2); });
    for (let i = 0; i < 3; i++) arrow(c, i, v(0.9, 1.4 + i * 0.35, ROW(1) + 0.9 - i * 0.6), v(1, 0.05, -0.15), 0.9, a + 10 + i * 4, f);
    const t = U.ramp(f, a, K.tom2); const d = camAt(c, v(-1.5 - t * 0.2, 2.3, ROW(0) + 2.9 - t * 0.4), v(1.4, 1.45, ROW(1) - 0.6), 54, 0.04 * Math.sin(f * 0.6));
    return { set: 'cabin', focus: d * 0.75, aperture: 0.3, shadowAt: KID, shake: 1.2, tint: '#f0f4ff', mblur: whip(c, f, a, K.tom2, false, true) };
  } },
  // 8 LAB establishing: Tom walks to the test rig, worried
  { a: K.tom2, b: K.stress - 14, run(c, f) { c.preset('lab'); const a = K.tom2, t = U.ramp(f, a, K.stress - 14);
    const wk = E(f, a, a + 30); const T = L(LAB.clone().add(v(3.2, 0, 1.2)), LAB.clone().add(v(1.4, 0, -1.0)), wk);
    const pt = f > K.outer - 4 ? E(f, K.outer - 4, K.outer + 4) : 0;
    stick(c, c.tom, f, T, wk < 1 ? faceTo(T, RIG) : -0.7 - pt * 0.2, { walk: wk < 1 ? 1 : 0, arms: [pt ? 0 : 2.6, pt * 1.9], spreadL: pt ? 0 : -0.6, twistL: pt ? 0 : 0.5, mouth: 'worried', brow: 0.8, yaw: wk < 1 ? 0 : 0.35, b0: 18 });
    const rw = c.SETS.lab.userData.rig.userData.win.userData; if (pt) { rw.outer.material.emissive.set('#ffb070'); rw.outer.material.emissiveIntensity = 0.25 + 0.5 * pt * (0.7 + 0.3 * Math.sin(f * 0.5)); }
    const d = camAt(c, LAB.clone().add(v(3.6 - t * 0.8, 2.6, 5.8 - t * 1.2)), LAB.clone().add(v(0.0, 1.7, -2.4)), 50, 0.0);
    return { set: 'lab', focus: d * 0.7, aperture: 0.35, shadowAt: LAB.clone().add(v(0, 0, -2)), mblur: whip(c, f, a, K.stress - 14, true, false) };
  } },
  // 9 the gauge climbs: the outer pane takes all the stress at 35,000 feet
  { a: K.stress - 14, b: K.so, run(c, f) { c.preset('lab'); const a = K.stress - 14; const t = U.ramp(f, a, K.so);
    const rig = c.SETS.lab.userData.rig.userData; const p = E(f, a + 4, K.feet);
    rig.needle.rotation.z = 2.2 - p * 3.6 + Math.sin(f * 1.7) * 0.03 * p;
    const rw = rig.win.userData; rw.outer.material.emissive.set('#ff4a2a'); rw.outer.material.emissiveIntensity = 0.2 + p * (0.8 + 0.2 * Math.sin(f * 0.8));
    for (let i = 0; i < 3; i++) arrow(c, i, RWIN.clone().add(v(-0.5 + i * 0.5, 0.9, -0.7)), v(0, 0, 1), 0.7, K.stress + i * 3, f);
    stick(c, c.tom, f, RIG.clone().add(v(-0.75, 0, 2.0)), 0.25, { arms: [1.3, 0.3], spreadL: -0.2, mouth: f > K.feet - 6 ? 'oh' : 'worried', eyeScale: 1 + p * 0.25, brow: 1, yaw: 0.5, lean: -0.08 * p, b0: 50 });
    const pos = L(RIG.clone().add(v(-0.2, 2.3, 6.8)), RIG.clone().add(v(1.6, 2.2, 4.4)), E(f, K.stress + 8, K.feet)); const look = L(RIG.clone().add(v(-0.2, 1.55, 0)), GAUGE.clone().add(v(-0.3, -0.15, 0)), E(f, K.stress + 8, K.feet));
    const d = camAt(c, pos, look, 48, -0.02);
    return { set: 'lab', focus: d, aperture: 0.6, shadowAt: RIG, shake: p > 0.8 ? 0.5 : 0 };
  } },
  // 10 "So he drilled a 0.02-inch..." Tom lines up the drill
  { a: K.so, b: K.bleed - 4, run(c, f) { c.preset('lab'); const a = K.so; const t = U.ramp(f, a, K.bleed - 4);
    const go = E(f, K.drilled - 6, K.drilled + 6);
    c.drill.visible = true; c.drill.position.copy(RHOLE).add(v(0, 0, 0.45 + (1 - go) * 0.4 + (f > K.drilled + 6 ? Math.sin(f * 2.1) * 0.005 : 0))); c.drill.userData.bit.rotation.z = f * 1.3;
    stick(c, c.tom, f, RHOLE.clone().add(v(0.3, -1.0, 1.2)), Math.PI - 0.35, { arms: [0.6, 1.25], spreadR: -0.1, mouth: 'grin', brow: -0.3, yaw: -0.5, b0: 66 }); gripTo(c, c.tom, c.drill.position.clone().add(v(0, -0.25, 0.14)));
    const d = camAt(c, L(RHOLE.clone().add(v(3.4, 1.0, 3.5)), RHOLE.clone().add(v(2.9, 0.8, 2.9)), E(f, a, K.bleed)), RHOLE.clone().add(v(0.2, 0.2, 0.9)), 56, 0.03);
    return { set: 'lab', focus: d, aperture: 0.7, shadowAt: RIG, mblur: whip(c, f, a, K.bleed - 4, false, true) };
  } },
  // 11 macro: the bit bites, the tiny bleed hole appears in the middle pane
  { a: K.bleed - 4, b: K.now, run(c, f) { c.preset('lab'); const a = K.bleed - 4; const rw = c.SETS.lab.userData.rig.userData.win.userData;
    const bite = f < K.hole2 + 6; rw.hole.scale.setScalar(E(f, K.hole2 - 6, K.hole2 + 2));
    if (f >= K.middle - 2) { rw.middle.material.emissive.set('#ffd84a'); rw.middle.material.emissiveIntensity = 0.3 + 0.35 * E(f, K.middle - 2, K.middle + 6); }
    c.drill.visible = true; const back = E(f, K.hole2 + 6, K.hole2 + 16); c.drill.position.copy(RHOLE).add(v(0, 0, 0.45 + back * 0.6 + (bite ? Math.sin(f * 2.3) * 0.004 : 0))); c.drill.userData.bit.rotation.z = f * 1.5;
    if (bite) c.chips.forEach((ch, i) => { ch.visible = true; const k = ((f * 0.07 + i * 0.137) % 1); ch.position.copy(RHOLE).add(v(Math.cos(i * 2.4) * k * 0.4, Math.sin(i * 2.4) * k * 0.3 - k * k * 0.3, 0.05 + k * 0.25)); ch.rotation.set(f * 0.5 + i, i, f * 0.3); });
    stick(c, c.tom, f, RHOLE.clone().add(v(0.3, -1.0, 1.2)), Math.PI - 0.35, { arms: [0.6, 1.25], spreadR: -0.1, mouth: back > 0.5 ? 'grin' : 'smile', yaw: -0.5, b0: 80 }); gripTo(c, c.tom, c.drill.position.clone().add(v(0, -0.25, 0.14)));
    starAt(c, f, K.hole2 + 2, RHOLE.clone().add(v(0.0, 0.0, 0.08)), 0.1); ringAt(c, f, K.hole2 + 8, RHOLE.clone().add(v(0, 0, 0.03)), v(0, 0, 1), 0.08);
    const t = U.ramp(f, a, K.now); const pull = E(f, K.middle - 8, K.now);
    const d = camAt(c, RHOLE.clone().add(v(0.75 + pull * 0.9, 0.3 + pull * 0.4, 0.75 + pull * 1.2 - t * 0.05)), RHOLE.clone().add(v(0, pull * 0.45, 0.2)), 38, -0.04);
    return { set: 'lab', focus: d, aperture: 1.2, shadowAt: RIG, mblur: whip(c, f, a, K.now, false, true) };
  } },
  // 12 SECTION establishing: the fuselage cut open, kid in his seat
  { a: K.now, b: K.between, run(c, f) { c.preset('section'); const a = K.now, t = U.ramp(f, a, K.between); const sd = c.SETS.section.userData;
    seated(c, c.kid, f, S.clone().add(v(1.35, 0.1, -1.6 + 0.02)), { ry: 0.3, yaw: 0.6, mouth: 'smile', b0: 12 });
    flow(c, f, a, sd, 0.6);
    const d = camAt(c, S.clone().add(v(0.4 + t * 0.8, 3.0 - t * 0.2, 9.5 - t * 1.4)), S.clone().add(v(0.6, 2.4, -0.6)), 50, 0.0);
    return { set: 'section', focus: d, aperture: 0.25, shadowAt: S.clone().add(v(1, 0, -1)), mblur: whip(c, f, a, K.between, true, false) };
  } },
  // 13 close on the three panes: air slips between the panes through the hole
  { a: K.between, b: K.carry - 4, run(c, f) { c.preset('section'); const a = K.between, t = U.ramp(f, a, K.carry - 4); const sd = c.SETS.section.userData;
    seated(c, c.kid, f, S.clone().add(v(1.35, 0.1, -1.6 + 0.02)), { ry: 0.6, yaw: 0.6, mouth: 'grin', b0: 30 });
    flow(c, f, a, sd, 1);
    if (f >= K.making) { const k = E(f, K.making, K.making + 8); sd.P.outer.material.emissive.set('#ffb36a'); sd.P.outer.material.emissiveIntensity = 0.35 + k * 0.5; }
    const d = camAt(c, S.clone().add(v(2.1 + t * 0.15, 2.75, 2.1 - t * 0.35)), S.clone().add(v(2.8, 2.5, -0.2)), 44, -0.02);
    return { set: 'section', focus: d, aperture: 0.8, shadowAt: S.clone().add(v(2.8, 2, 0)) };
  } },
  // 14 the outer pane carries the pressure, the inner pane stays safe (green)
  { a: K.carry - 4, b: K.even, run(c, f) { c.preset('section'); const a = K.carry - 4, t = U.ramp(f, a, K.even); const sd = c.SETS.section.userData;
    flow(c, f, a, sd, 0.7);
    const pr = E(f, a, a + 10); sd.P.outer.material.emissive.set('#ff5a2a'); sd.P.outer.material.emissiveIntensity = 0.4 + 0.5 * pr * (0.8 + 0.2 * Math.sin(f * 0.6));
    sd.arrows.forEach((ar, i) => { ar.visible = f >= a + i * 3; ar.position.x = 2.82 + Math.sin(f * 0.4 + i) * 0.03; });
    const sf = E(f, K.inner - 2, K.inner + 8); if (sf > 0) { sd.P.inner.material.emissive.set('#4ad06a'); sd.P.inner.material.emissiveIntensity = 0.35 + sf * 0.55; sd.greens.forEach(g => g.visible = true); }
    seated(c, c.kid, f, S.clone().add(v(1.35, 0.1, -1.6 + 0.02)), { ry: 0.25, yaw: f > K.safe - 4 ? -0.2 : 0.7, mouth: f > K.safe - 4 ? 'grin' : 'smile', arms: [0.55, f > K.safe - 4 ? 2.0 : 0.55], spreadR: f > K.safe - 4 ? 0.5 : -0.08, b0: 60 });
    starAt(c, f, K.safe, S.clone().add(v(SX.inner - 0.15, WINY + 0.3, 0.1)), 0.18);
    const d = camAt(c, S.clone().add(v(2.6 - t * 0.9, 3.05, 3.7 + t * 0.5)), S.clone().add(v(2.1, 2.3, -0.8)), 46, 0.02);
    return { set: 'section', focus: d, aperture: 0.4, shadowAt: S.clone().add(v(2, 1, -1)), mblur: whip(c, f, a, K.even, false, true) };
  } },
  // 15 outside at altitude: the outer pane cracks
  { a: K.even, b: K.that, run(c, f) { c.preset('sky'); const a = K.even, t = U.ramp(f, a, K.that); const J = c.SETS.sky.userData.jet;
    J.updateMatrixWorld(true); const wp = c.jetWin.getWorldPosition(new THREE.Vector3());
    const k = E(f, K.cracks - 2, K.cracks + 10); c.jetWin.userData.crack(k);
    c.streaks.forEach((s, i) => { s.visible = true; const x = 6 - ((f * 0.9 + i * 3.1) % 12); s.position.copy(wp).add(v(x, -1.2 + (i * 0.37) % 2.4, 1.0 + (i * 0.7) % 3)); s.scale.x = 1.2; });
    const pos = L(wp.clone().add(v(3.4, 0.9, 6.0)), wp.clone().add(v(0.9, 0.3, 1.9)), E(f, a, K.cracks));
    const d = camAt(c, pos, wp.clone().add(v(0, 0.0, 0)), 42, -0.05);
    return { set: 'sky', focus: d, aperture: 0.9, shadowAt: wp, shake: f >= K.cracks && f < K.cracks + 10 ? 1 : 0, flash: f >= K.cracks && f < K.cracks + 2 ? 0.35 : 0, mblur: whip(c, f, a, K.that, true, false) };
  } },
  // 16 inside: the outer pane is cracked but the inner pane holds; the kid presses a hand to it, relieved
  { a: K.that, b: K.that2, run(c, f) { c.preset('cabin'); const a = K.that, t = U.ramp(f, a, K.that2); const hero = c.SETS.cabin.userData.hero.userData;
    hero.crack(1); const g = E(f, K.holds - 4, K.holds + 6); hero.inner.material.emissive.set('#4ad06a'); hero.inner.material.emissiveIntensity = 0.25 + g * 0.5;
    seated(c, c.kid, f, KID, { ry: 0.6, yaw: 0.5 - g * 0.6, mouth: g > 0.5 ? 'grin' : 'worried', arms: [0.55, 1.6], spreadR: -1.1, b0: 20 });
    seated(c, c.mom, f, MOM, { ry: 0.3, mouth: g > 0.5 ? 'smile' : 'worried', yaw: 0.5, b0: 50 }); fillCabin(c, f);
    starAt(c, f, K.together, HERO.clone().add(v(-0.1, 0.25, 0.2)), 0.16);
    clearRow0(c); const d = camAt(c, v(0.5 + t * 0.15, 2.05, ROW(0) + 1.5 - t * 0.4), v(1.72, 1.55, ROW(1) - 0.15), 46, 0.02);
    return { set: 'cabin', focus: d, aperture: 0.5, shadowAt: KID };
  } },
  // 17 extreme close-up of the tiny hole in the sunlight: "isn't a defect"
  { a: K.that2, b: K.its, run(c, f) { c.preset('cabin'); const a = K.that2, t = U.ramp(f, a, K.its);
    ringAt(c, f, K.defect - 2, HOLE.clone().add(v(-0.015, 0, 0)), v(-1, 0, 0), 0.06); starAt(c, f, K.defect + 4, HOLE.clone().add(v(-0.08, 0.04, 0.03)), 0.05);
    seated(c, c.kid, f, KID, { ry: 0.35, yaw: 0.9, mouth: 'smile', b0: 9 });
    clearRow0(c); const d = camAt(c, v(1.6 + t * 0.15, 1.7, ROW(1) + 0.75 - t * 0.12), HOLE.clone().add(v(0, 0.1, 0)), 32, 0.04);
    return { set: 'cabin', focus: d, aperture: 1.4, shadowAt: HERO };
  } },
  // 18 wide cabin: Tom visits, everyone relaxed; "sucked out" gag
  { a: K.its, b: K.cruising - 10, run(c, f) { c.preset('cabin'); const a = K.its, t = U.ramp(f, a, K.cruising - 10);
    const sk = U.kick(f, K.sucked - 2, 10);
    stick(c, c.kid, f, v(0.45, 0, 4.35), -0.25, { arms: [0.2, 2.6 + Math.sin(f * 0.5) * 0.1], spreadR: 0.2, mouth: sk > 0.2 ? 'oh' : 'grin', eyeScale: 1 + sk * 0.4, sway: sk * 0.3, hop: Math.max(0, Math.sin((f - a) * 0.35)) * 0.05, b0: 22 });
    stick(c, c.tom, f, v(-0.45, 0, 4.0), 0.25, { arms: [0.3, 2.3], spreadR: 0.25, mouth: 'grin', yaw: 0.25, b0: 70 });
    seated(c, c.mom, f, MOM, { ry: -0.2, mouth: 'smile', yaw: -0.3, b0: 44 }); seated(c, c.kid.clone ? c.mom : c.mom, f, MOM, { ry: -0.2, mouth: 'smile', b0: 44 }); fillCabin(c, f, { mouth: 'smile' });
    stick(c, c.stew, f, v(-0.15, 0, ROW(3) + 0.2), 0.2, { arms: [1.3, 1.3], spreadL: -0.4, spreadR: -0.4, mouth: 'smile', b0: 33 });
    const d = camAt(c, v(0.05 - t * 0.15, 2.05, 7.2 - t * 0.25), v(0.0, 1.35, 2.8), 58, 0.0);
    return { set: 'cabin', focus: d, aperture: 0.3, shadowAt: KID, mblur: whip(c, f, a, K.cruising - 10, false, true) };
  } },
  // 19 the jet cruises into the sunset
  { a: K.cruising - 10, b: DURATION, run(c, f) { c.preset('sunset'); const a = K.cruising - 10, t = U.ramp(f, a, DURATION); const J = c.SETS.sky.userData.jet;
    J.rotation.set(0, 0, Math.sin(f * 0.05) * 0.02); J.position.set(t * 6, Math.sin(f * 0.07) * 0.15, 0);
    const d = camAt(c, SKY.clone().add(v(24 - t * 4, 3 + t * 1.5, 34 - t * 2)), SKY.clone().add(v(t * 6 + 1, 0, 0)), 40, 0.03);
    return { set: 'sky', focus: d, aperture: 0.2, shadowAt: SKY, mblur: whip(c, f, a, DURATION, true, false), fade: U.ramp(f, DURATION - 6, DURATION) * 0.0 };
  } },
];

// air particles: cabin -> round the inner pane -> through the bleed hole -> between middle and outer pane
function flow(c, f, a, sd, amt) {
  const PATH = [v(1.7, 2.1, -0.3), v(2.45, 2.0, -0.3), v(2.69, 2.05, -0.3), v(2.69, HOLEY, -0.3), v(2.88, HOLEY, -0.3), v(2.88, 2.65, -0.3), v(2.88, 3.0, -0.3)];
  const segL = []; let tot = 0; for (let i = 0; i < PATH.length - 1; i++) { const l = PATH[i].distanceTo(PATH[i + 1]); segL.push(l); tot += l; }
  sd.parts.forEach((p, i) => { if (i >= sd.parts.length * amt) return; p.visible = true; let d = (((f - a) * 0.025 + i / sd.parts.length) % 1) * tot; let k = 0; while (k < segL.length - 1 && d > segL[k]) { d -= segL[k]; k++; }
    const q = PATH[k].clone().lerp(PATH[k + 1], Math.min(1, d / segL[k])); q.z += ((i * 0.37) % 1 - 0.5) * 0.5 + 0.0; q.y += Math.sin(f * 0.2 + i) * 0.01; p.position.copy(q); p.scale.setScalar(1.2); });
}
