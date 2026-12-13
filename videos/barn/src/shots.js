import * as THREE from 'three';
import * as U from './util.js';
import { FARM, STORE, RED, BARE } from './sets.js';
import { K, DUR } from './k.js';

export const DURATION = DUR;
const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const l = (a, b, t) => a + (b - a) * t;
const P = (x, y, z) => FARM.clone().add(v(x, y, z)), S = (x, y, z) => STORE.clone().add(v(x, y, z));
function camAt(c, pos, look, fov, roll = 0, near = 0.05) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; c.cam.near = near; return c.cam.position.distanceTo(look); }
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); return pos.clone().add(v(0, 2.02 * (st.s ?? 1) * p.userData.base, 0)); }
function starAt(c, s, f, f0, pos, size = 0.3, dur = 9) { const k = U.ramp(f, f0, f0 + dur); if (f < f0 || k >= 1) return; s.visible = true; s.position.copy(pos); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.2); s.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, i, f, f0, pos, size, col = '#ff3b2a', f1 = 1e9) { if (f < f0 || f >= f1) return; const r = c.rings[i]; const k = ((f - f0) % 24) / 24; r.visible = true; r.material.color.set(col); r.material.emissive.set(col); r.position.copy(pos); r.quaternion.copy(c.cam.quaternion); r.scale.setScalar(size * (1 + k * 0.4) * Math.max(0.03, U.easeOut(U.ramp(f, f0, f0 + 6)))); r.material.opacity = 1 - k * 0.7; }
function arrowAt(c, i, f, f0, tip, dir, len, grow = 7) { if (f < f0) return; const a = c.arrows[i]; a.visible = true; const d = dir.clone().normalize(); const k = U.easeOut(U.ramp(f, f0, f0 + grow)); a.quaternion.setFromUnitVectors(v(0, 1, 0), d); a.scale.set(len, len * k, len); a.position.copy(tip).addScaledVector(d, -len * k); }
function puffAt(c, f, f0, pos, n = 6, size = 0.25, i0 = 0, life = 18) { if (f < f0) return; const k = U.ramp(f, f0, f0 + life); if (k >= 1) return; for (let i = 0; i < n; i++) { const p = c.puffs[i0 + i]; p.visible = true; const a = i / n * Math.PI * 2; p.position.copy(pos).add(v(Math.cos(a) * size * 2.2 * U.easeOut(k), size * 0.6 + k * size * 3, Math.sin(a) * size * 2.2 * U.easeOut(k))); p.scale.setScalar(size * (1 - k) * (0.8 + (i % 3) * 0.2)); } }
function sparkle(c, f, center, rad, n = 6, i0 = 0, size = 0.18) { for (let i = 0; i < n; i++) { const s = c.sparkles[i0 + i]; const ph = (f * 0.07 + i * 0.37) % 1; s.visible = true; const a = i * 2.4 + f * 0.02; s.position.copy(center).add(v(Math.cos(a) * rad, Math.sin(a * 1.3) * rad * 0.6, Math.sin(a) * rad * 0.3)); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.1 + i); s.scale.setScalar(size * Math.sin(ph * Math.PI)); } }
function rainAt(c, f, center) { const s = c.rain; s.visible = true; s.position.copy(center); s.userData.layers.forEach((L, i) => { L.position.set(0, -((f * (0.45 + i * 0.08) + i * 3.3) % 10), 0); }); }

// ---------- staging ----------
const WALLZ = -1.0;                          // barn front wall plane
const FARMER = P(-2.2, 0, 3.2);
const BUCKET = P(-2.4, 0, 5.4), FSTIR = P(-3.35, 0, 5.75), FSRY = Math.atan2(BUCKET.x - FSTIR.x, BUCKET.z - FSTIR.z);
const MOLDS = [[-5.3, 1.2], [-4.2, 2.1], [-5.0, 3.2], [-3.8, 3.9], [-4.6, 4.5], [-5.6, 2.3], [-3.7, 1.0], [-4.1, 2.9], [-5.4, 4.1]];
function chickens(c, f) { c.farm.userData.chickens.forEach((ch, i) => { ch.position.y = Math.abs(Math.sin(f * 0.4 + i * 1.7)) * 0.03; ch.rotation.y = i * 1.6 + Math.sin(f * 0.05 + i) * 0.6; }); }
function bare(c) { c.BARN.userData.wall.color.set(BARE); c.farm.userData.farBarns.forEach(b => b.visible = false); }
function molds(c, f, grow, mood = 'grin', kick = 0) { MOLDS.forEach(([x, y], i) => { const m = c.molds[i]; const k = typeof grow === 'function' ? grow(i) : grow; if (k <= 0.01) return; m.visible = true; m.position.copy(P(x, y, WALLZ + 0.06)); m.scale.setScalar((0.55 + (i % 3) * 0.12) * k * (1 + 0.12 * kick * Math.sin(f * 0.8 + i)) + 0.0001); m.rotation.z = Math.sin(f * 0.1 + i) * 0.08; }); }
function bucketAt(c, f, liq, stir = 0) { const b = c.bucket; b.visible = true; b.position.copy(BUCKET); b.userData.liq.color.set(liq); b.userData.liq.emissive.set(liq);
  if (stir) { const a = f * 0.35; const pd = c.paddle; pd.visible = true; pd.position.copy(BUCKET).add(v(Math.cos(a) * 0.22, 0.3, Math.sin(a) * 0.22)); pd.rotation.set(Math.sin(a) * 0.35, 0, -Math.cos(a) * 0.35 - 0.1); } }
const stirArms = f => [1.05 + 0.12 * Math.sin(f * 0.35), 1.05 + 0.12 * Math.sin(f * 0.35 + 0.6)];

export const SHOTS = [
  // 1 HOOK "Why are so many old barns painted red?": low hero angle, slow push, the farmer proud in front, chickens peck
  { a: 0, b: K.picture, run(c, f) { c.preset('morning'); const t = U.ramp(f, 0, K.picture); chickens(c, f);
    const FH = P(1.7, 0, 7.2); stick(c, c.farmer, f, FH, 0.45, { arms: [0.2, 0.2], spreadL: -0.55, spreadR: -0.55, mouth: 'grin', b0: 30, look: [0.2, 0.1], hop: 0.04 * U.kick(f, K.red, 7) });
    sparkle(c, f, P(0, 6.5, -0.6), 4.2, 8, 0, 0.32); starAt(c, c.stars[0], f, K.red, P(4.8, 8.2, -0.5), 0.75); starAt(c, c.stars[1], f, K.barns + 2, P(-5.6, 7.6, -0.5), 0.55);
    const cp = P(3.6 - t * 0.5, 1.15 + t * 0.15, 13.8 - t * 1.2); const d = camAt(c, cp, P(0.2, 4.3, -1), 56, 0.03); return { set: 'farm', focus: cp.distanceTo(FH), aperture: 0.1, shadowAt: P(0, 0, 2) }; } },
  // 2 "Picture a farmer in the 1800s": medium on the farmer, sepia warmth, a bare-wood barn behind him
  { a: K.picture, b: K.brand, run(c, f) { c.preset('morning'); bare(c); const a = K.picture, t = U.ramp(f, a, K.brand); chickens(c, f);
    const wave = E(f, K.farmer - 2, K.farmer + 6); const hd = stick(c, c.farmer, f, P(-1.6, 0, 4.2), 0.35, { arms: [0.25, l(0.2, 2.7, wave) + 0.25 * Math.sin(f * 0.6) * wave], mouth: 'grin', b0: 12 });
    starAt(c, c.stars[0], f, K.n1800s, hd.clone().add(v(0.7, 0.55, 0)), 0.32); starAt(c, c.stars[1], f, K.n1800s + 5, hd.clone().add(v(-0.75, 0.25, 0)), 0.22);
    const cp = P(1.6 + t * 0.4, 2.0, 10.6 - t * 0.8); const d = camAt(c, cp, P(-1.1, 2.5, 2.8), 46); return { set: 'farm', focus: cp.distanceTo(hd), aperture: 0.3, shadowAt: P(-1, 0, 3), tint: '#ffe4c0', sat: 0.95 }; } },
  // 3 "with a brand-new barn and no paint store for miles": wide past the signpost, the farmer shrugs at the arrow
  { a: K.brand, b: K.bare, run(c, f) { c.preset('morning'); bare(c); const a = K.brand, t = U.ramp(f, a, K.bare); chickens(c, f);
    const sh = E(f, K.miles - 6, K.miles + 2); const hd = stick(c, c.farmer, f, P(2.3, 0, 10.6), 2.2, { arms: [l(0.2, 0.9, sh), l(0.2, 0.9, sh)], spreadL: 0.9 * sh, spreadR: 0.9 * sh, mouth: sh > 0.5 ? 'worried' : 'smile', brow: 0.6 * sh, b0: 40, yaw: 0.3 });
    ringAt(c, 0, f, K.paint, P(6.6, 2.6, 13.3), 1.25, '#ffd23a', K.miles + 10); sparkle(c, f, P(0, 6, -1), 3.5, 6, 0, 0.26);
    const cp = P(9.8 - t * 0.6, 2.5, 19.5 - t * 0.6); const d = camAt(c, cp, P(1.2, 3.4, 4), 48); return { set: 'farm', focus: cp.distanceTo(P(5.2, 2.5, 13)), aperture: 0.12, shadowAt: P(2, 0, 6) }; } },
  // 4 "Bare wood rots.": close on the bare boards, grumpy mould sprouts
  { a: K.bare, b: K.rain, run(c, f) { c.preset('day'); bare(c); const a = K.bare, t = U.ramp(f, a, K.rain); const rot = E(f, K.rots - 4, K.rots + 8);
    c.BARN.userData.wall.color.set(new THREE.Color(BARE).lerp(new THREE.Color('#8e8268'), rot).getStyle()); molds(c, f, i => U.pop(f, K.rots - 2 + i * 1.5, 8) * (i < 5 ? 1 : 0));
    const cp = P(-1.0 - t * 0.2, 2.3, 7.0 - t * 0.6); const d = camAt(c, cp, P(-4.0, 2.7, WALLZ), 50); return { set: 'farm', focus: d, aperture: 0.2, shadowAt: P(-4, 0, 0) }; } },
  // 5 "Rain soaks in, and mould eats the boards from the outside in.": grey rain, mould spreads, the farmer frets
  { a: K.rain, b: K.so2, run(c, f) { c.preset('rain'); bare(c); const a = K.rain, t = U.ramp(f, a, K.so2); c.BARN.userData.wall.color.set('#7e745e');
    rainAt(c, f, P(-2, 0, 3)); molds(c, f, i => i < 5 ? 1 : U.pop(f, K.eats - 6 + (i - 5) * 3, 8), 'grin', E(f, K.eats, K.eats + 4));
    const cl = c.rainCloud; cl.visible = true; cl.position.copy(P(-3, 11.5, 2)); cl.scale.setScalar(1.1);
    const hd = stick(c, c.farmer, f, P(-0.9, 0, 2.6), -0.6, { arms: [1.9, 1.9], spreadL: 0.25, spreadR: 0.25, mouth: 'worried', brow: 0.8, b0: 9, look: [-0.5, 0.2], yaw: -0.4 });
    starAt(c, c.stars[0], f, K.outside, P(-4.4, 4.6, WALLZ + 0.3), 0.3);
    const cp = P(2.8 + t * 0.3, 2.3, 8.6 - t * 0.5); const d = camAt(c, cp, P(-2.6, 2.6, 0.6), 50); return { set: 'farm', focus: cp.distanceTo(hd), aperture: 0.2, shadowAt: P(-2, 0, 1), sat: 1.0 }; } },
  // 6 "So farmers mixed their own paint.": the farmer stirs a big bucket in the yard
  { a: K.so2, b: K.they, run(c, f) { c.preset('day'); bare(c); const a = K.so2, t = U.ramp(f, a, K.they); chickens(c, f); bucketAt(c, f, '#f2ecd8', 1);
    const hd = stick(c, c.farmer, f, FSTIR, FSRY, { arms: stirArms(f), spreadL: -0.3, spreadR: -0.3, mouth: 'grin', b0: 33, look: [0.3, -0.5], tilt: 0.25 });
    starAt(c, c.stars[0], f, K.paint2, BUCKET.clone().add(v(0.4, 1.6, 0)), 0.3);
    const cp = P(1.4 - t * 0.4, 2.6, 10.6 - t * 0.5); const d = camAt(c, cp, P(-2.6, 1.3, 5.2), 46); return { set: 'farm', focus: cp.distanceTo(hd), aperture: 0.3, shadowAt: BUCKET }; } },
  // 7 "They stirred linseed oil from flax seeds": the oil jug pours into the bucket, blue flax flowers nod
  { a: K.they, b: K.skim, run(c, f) { c.preset('day'); bare(c); const a = K.they, t = U.ramp(f, a, K.skim); bucketAt(c, f, new THREE.Color('#f2ecd8').lerp(new THREE.Color('#e8c860'), E(f, K.oil, K.flax)).getStyle(), 0);
    const tilt = E(f, a + 2, K.oil); const j = c.oil; j.visible = true; j.position.copy(BUCKET).add(v(0.3, 1.15, 0.25)); j.rotation.z = 1.65 * tilt; j.scale.setScalar(1.0);
    const fl = c.flax; fl.visible = true; fl.position.copy(BUCKET).add(v(-0.85, 0, 0.75)); fl.rotation.z = Math.sin(f * 0.1) * 0.05; fl.scale.setScalar(1.6 * U.pop(f, K.flax - 3, 9) + 0.0001);
    starAt(c, c.stars[0], f, K.linseed, BUCKET.clone().add(v(0.5, 1.75, 0.2)), 0.22); sparkle(c, f, BUCKET.clone().add(v(-0.85, 1.4, 0.75)), 0.35, f >= K.flax ? 5 : 0, 0, 0.1);
    const cp = P(-2.0 + t * 0.2, 1.9, 9.2 - t * 0.3); const d = camAt(c, cp, BUCKET.clone().add(v(0.1, 1.05, 0.2)), 48); return { set: 'farm', focus: d, aperture: 0.4, shadowAt: BUCKET }; } },
  // 8 "with skim milk, lime,": milk pours, the lime sack pops in, a cow watches over the fence
  { a: K.skim, b: K.and3, run(c, f) { c.preset('day'); bare(c); const a = K.skim, t = U.ramp(f, a, K.and3); bucketAt(c, f, new THREE.Color('#e8c860').lerp(new THREE.Color('#f6f2e8'), E(f, K.milk, K.lime)).getStyle(), 0);
    const tilt = E(f, a, K.milk + 2) * (1 - E(f, K.lime - 2, K.lime + 4)); const m = c.milk; m.visible = true; m.position.copy(BUCKET).add(v(0.5, 0.95, -0.15)); m.rotation.z = 1.6 * tilt;
    const s = c.lime; s.visible = true; s.position.copy(BUCKET).add(v(-0.8, 0, 0.55)); s.rotation.y = 0.4; s.scale.setScalar(0.95 * U.pop(f, K.lime - 2, 9) + 0.0001); puffAt(c, f, K.lime - 1, BUCKET.clone().add(v(-0.8, 0.1, 0.55)), 6, 0.14, 0, 16);
    const cp = P(-1.6 + t * 0.3, 1.95, 9.4 - t * 0.3);
    starAt(c, c.stars[0], f, K.milk, BUCKET.clone().add(v(0.6, 1.8, -0.1)), 0.22); starAt(c, c.stars[1], f, K.lime, BUCKET.clone().add(v(-1.0, 1.4, 0.4)), 0.22);
    const d = camAt(c, cp, BUCKET.clone().add(v(-0.1, 0.9, 0.2)), 46); return { set: 'farm', focus: d, aperture: 0.4, shadowAt: BUCKET }; } },
  // 9 "and one cheap secret ingredient: rust.": the farmer leans in and whispers, holding up a rusty tin
  { a: K.and3, b: K.rust2, run(c, f) { c.preset('day'); bare(c); const a = K.and3, t = U.ramp(f, a, K.rust2); bucketAt(c, f, '#f6f2e8', 0); chickens(c, f);
    const lean = E(f, K.secret - 6, K.secret + 2), lift = E(f, K.rust - 6, K.rust + 2);
    const hd = stick(c, c.farmer, f, P(-1.2, 0, 6.3), 0.15, { lean: 0.18 * lean, arms: [0.3, l(0.5, 1.3, lift)], spreadL: -0.1, spreadR: 0.35 * lift, mouth: lean > 0.5 && lift < 0.5 ? 'oh' : 'grin', look: [0.5 * lean, 0], brow: -0.3 * lean, b0: 44 });
    c.farmer.updateMatrixWorld(true); const hp = c.handPos(c.farmer, 1); const tin = c.rust; tin.visible = true; tin.position.copy(hp).add(v(0.12, -0.1, 0.14)); tin.rotation.y = 0.2; tin.scale.setScalar(0.7 * (0.4 + 0.6 * lift));
    const sh = c.shoe; sh.visible = true; sh.position.copy(P(-0.2, 0.06, 6.9)); sh.rotation.x = -Math.PI / 2;
    ringAt(c, 0, f, K.rust, tin.position.clone().add(v(0, 0.22, 0)), 0.5, '#ff8a2a'); starAt(c, c.stars[0], f, K.cheap, hd.clone().add(v(-0.6, 0.5, 0.2)), 0.2);
    const cp = P(0.6 - t * 0.2, 2.05, 9.6 - t * 0.5); const d = camAt(c, cp, hd.clone().add(v(0.15, -0.45, 0)), 44); return { set: 'farm', focus: d, aperture: 0.35, shadowAt: P(-1, 0, 6) }; } },
  // 10 "Rust turned the mix a deep red,": high close on the bucket, the mix swirls from cream to deep red
  { a: K.rust2, b: K.and4, run(c, f) { c.preset('day'); bare(c); const a = K.rust2, t = U.ramp(f, a, K.and4); const red = E(f, K.turned - 2, K.red2 + 4);
    bucketAt(c, f, new THREE.Color('#f6f2e8').lerp(new THREE.Color(RED), red).getStyle(), 1); stick(c, c.farmer, f, FSTIR, FSRY, { arms: stirArms(f), spreadL: -0.3, spreadR: -0.3, mouth: red > 0.6 ? 'grin' : 'oh', eyeScale: 1 + 0.2 * red, look: [0.3, -0.6], tilt: 0.3, b0: 50 });
    sparkle(c, f, BUCKET.clone().add(v(0, 1.05, 0)), 0.5, red > 0.3 ? 6 : 0, 0, 0.12); starAt(c, c.stars[0], f, K.deep, BUCKET.clone().add(v(0.45, 1.3, 0.2)), 0.25);
    const cp = BUCKET.clone().add(v(2.0 + t * 0.15, 2.5 - t * 0.1, 3.7 - t * 0.2)); const d = camAt(c, cp, BUCKET.clone().add(v(-0.6, 1.25, -0.05)), 50); return { set: 'farm', focus: cp.distanceTo(BUCKET.clone().add(v(0, 0.75, 0))), aperture: 0.4, shadowAt: BUCKET }; } },
  // 11 "and it was poison to the mould and moss that ate the wood.": a red coat sweeps across the wall, mould shrivels
  { a: K.and4, b: K.the7, run(c, f) { c.preset('day'); bare(c); c.BARN.userData.wall.color.set('#8e8268'); const a = K.and4, t = U.ramp(f, a, K.the7);
    const sweep = E(f, a + 4, K.wood2 - 2); const X0 = -5.95, X1 = -3.25; const edge = l(X0, X1, sweep);
    const co = c.coat; co.visible = true; co.position.copy(P(X0, 0.02, WALLZ + 0.012)); co.scale.set(Math.max(0.001, edge - X0), 5.2, 1);
    molds(c, f, i => { const x = MOLDS[i][0]; const hit = U.ramp(edge, x - 0.6, x + 0.1); return 1 - U.easeIn(hit, 2); }, 'oh', 0.5);
    MOLDS.forEach(([x, y], i) => { if (Math.abs(edge - x) < 0.25 && i < 4) puffAt(c, f, f - ((f * 3 + i) % 14), P(x, y, WALLZ + 0.2), 3, 0.12, i * 3, 14); });
    const brushY = 1.0 + 3.4 * (0.5 + 0.5 * Math.sin(f * 0.45)); const hd = stick(c, c.farmer, f, P(edge + 0.55, 0, WALLZ + 1.1), Math.PI + 0.9, { arms: [0.4, l(1.1, 2.7, (brushY - 1) / 3.4)], spreadR: -0.2, mouth: 'grin', b0: 61, yaw: -0.5 });
    c.farmer.updateMatrixWorld(true); const hp = c.handPos(c.farmer, 1); const br = c.brush; br.visible = true; br.position.copy(hp); br.rotation.set(0, 0, 0.5);
    starAt(c, c.stars[0], f, K.poison, P(-4.6, 4.9, WALLZ + 0.3), 0.32);
    const cp = P(-1.6 + t * 0.4, 2.7, 6.6 - t * 0.4); const d = camAt(c, cp, P(-4.0, 2.6, WALLZ), 48); return { set: 'farm', focus: d, aperture: 0.15, shadowAt: P(-4, 0, 0) }; } },
  // 12 "The barn stayed dry for years.": rain bounces off the red barn, the farmer grins in the doorway, year cards flip
  { a: K.the7, b: K.later, run(c, f) { c.preset('rain'); const a = K.the7, t = U.ramp(f, a, K.later); rainAt(c, f, P(0, 0, 4)); const cl = c.rainCloud; cl.visible = true; cl.position.copy(P(0, 12.5, 1)); cl.scale.setScalar(1.25);
    c.BARN.userData.doors.forEach((d, i) => d.position.x = (i ? 1 : -1) * (1.6 + 1.2)); c.drops.forEach((d, i) => { const ph = ((f + i * 5) % 16) / 16; d.visible = true; const x = -5.6 + i * 1.25; d.position.copy(P(x + ph * 0.4 * (i % 2 ? 1 : -1), 5.4 + Math.sin(ph * Math.PI) * 0.55, WALLZ + 0.4 + ph * 0.5)); });
    const hd = stick(c, c.farmer, f, P(0.3, 0, -0.3), 0.1, { arms: [0.3, 0.3], spreadL: -0.55, spreadR: -0.55, mouth: 'grin', b0: 15 });
    const yi = Math.min(3, Math.floor(U.ramp(f, K.for2 - 2, K.later) * 4)); if (f >= K.dry) { const pg = c.pages[yi]; pg.visible = true; pg.position.copy(P(1.5, 4.7, 2.2)); pg.quaternion.copy(c.cam.quaternion); pg.rotateZ(-0.08); pg.scale.setScalar(U.pop(f, K.dry, 7)); }
    starAt(c, c.stars[0], f, K.dry, P(-2.4, 5.4, 0.6), 0.3);
    const cp = P(3.1 - t * 0.4, 2.3, 10.2 - t * 0.6); const d = camAt(c, cp, P(0.8, 3.2, -0.5), 50); return { set: 'farm', focus: cp.distanceTo(hd), aperture: 0.12, shadowAt: P(0, 0, 0), sat: 1.02 }; } },
  // 13 "Later, when store-bought paint arrived,": the general store, cans line the shelf, the farmer walks in
  { a: K.later, b: K.red3, run(c, f) { c.preset('store'); const a = K.later, t = U.ramp(f, a, K.red3); const w = E(f, a - 6, a + 20);
    stick(c, c.keeper, f, S(-0.5, 0, 0.9), 0.1, { arms: [0.3, l(0.3, 1.5, E(f, K.arrived - 4, K.arrived + 4))], mouth: 'grin', b0: 7 });
    const hd = stick(c, c.farmer, f, S(2.4, 0, 4.8).lerp(S(0.75, 0, 3.7), w), -1.3, { walk: w > 0.02 && w < 0.98 ? 1 : 0, arms: [0.2, 0.2], mouth: 'smile', look: [0.4, 0.2], b0: 21 });
    starAt(c, c.stars[0], f, K.arrived, S(0, 4.6, -3.0), 0.4); sparkle(c, f, S(0, 2.6, -3.0), 2.6, 7, 0, 0.18);
    const cp = S(0.5 - t * 0.3, 2.7, 8.6 - t * 0.6); const d = camAt(c, cp, S(0.2, 2.0, -1.0), 52); return { set: 'store', focus: cp.distanceTo(S(0, 2, -3)), aperture: 0.15, shadowAt: S(0, 0, -1) }; } },
  // 14 "red was still the cheapest color on the shelf.": push into the price tags, the red one pops
  { a: K.red3, b: K.so3, run(c, f) { c.preset('store'); const a = K.red3, t = U.ramp(f, a, K.so3); const tags = c.store.userData.tags; tags[3].scale.setScalar(1 + 0.45 * U.pop(f, K.cheapest - 3, 9) - 0.45 * (f < K.cheapest - 3 ? 0 : 0));
    c.store.userData.cans.forEach(({ c: cn, i }) => { if (i === 3) cn.scale.setScalar(1 + 0.12 * E(f, K.red3, K.red3 + 6) + 0.05 * Math.sin(f * 0.3) * E(f, K.cheapest, K.cheapest + 6)); });
    ringAt(c, 0, f, K.cheapest, S(0.62, 1.97, -2.8), 0.62, '#ffd23a'); arrowAt(c, 0, f, K.shelf - 6, S(1.12, 1.74, -2.8), v(-0.7, 0.45, -0.1), 0.6);
    [0, 1, 2].forEach(i => starAt(c, c.stars[i], f, K.cheapest + i * 3, S(-0.2 + i * 0.8, 2.75 + (i % 2) * 0.25, -2.8), 0.2));
    const cp = S(0.62 + Math.sin(t * 2) * 0.1, 2.25 - t * 0.1, 2.0 - t * 0.6); const d = camAt(c, cp, S(0.5, 1.95, -2.9), 44); return { set: 'store', focus: d, aperture: 0.35, shadowAt: S(0, 0, -2.5) }; } },
  // 15 "So barns aren't red for style.": the farmer wags a finger and shakes his head at a fancy hat on the kid
  { a: K.so3, b: K.theyre, run(c, f) { c.preset('morning'); const a = K.so3, t = U.ramp(f, a, K.theyre); chickens(c, f);
    const no = E(f, K.arent - 3, K.arent + 3); const hd = stick(c, c.farmer, f, P(-0.8, 0, 4.4), 0.4, { arms: [0.3, l(0.3, 1.9, no)], spreadR: -0.3, mouth: 'smile', yaw: 0.35 * Math.sin(f * 0.55) * no, brow: -0.3 * no, b0: 70 });
    const kd = stick(c, c.kid, f, P(0.7, 0, 5.0), -0.6, { arms: [0.2, 2.6], mouth: 'grin', b0: 5, hop: 0.04 * Math.abs(Math.sin(f * 0.3)) });
    starAt(c, c.stars[0], f, K.style, kd.clone().add(v(0.35, 0.5, 0)), 0.22); sparkle(c, f, kd.clone().add(v(0, 0.3, 0)), 0.45, 5, 0, 0.1);
    const cp = P(2.4 - t * 0.3, 1.9, 11.4 - t * 0.5); const d = camAt(c, cp, P(-0.1, 1.7, 3.6), 46); return { set: 'farm', focus: cp.distanceTo(hd), aperture: 0.3, shadowAt: P(0, 0, 4) }; } },
  // 16 "They're red because farmers painted them with rust.": crane up over the farm at sunset, red barns dot the hills
  { a: K.theyre, b: DUR, run(c, f) { c.preset('sunset'); const a = K.theyre, t = U.ramp(f, a, DUR); const k = E(f, a, DUR); chickens(c, f);
    stick(c, c.farmer, f, P(-1.5, 0, 3.5), 0.25, { arms: [0.25, l(0.25, 2.8, E(f, K.rust3 - 4, K.rust3 + 2)) + 0.25 * Math.sin(f * 0.6) * E(f, K.rust3, K.rust3 + 4)], mouth: 'grin', b0: 3 });
    stick(c, c.wife, f, P(0.9, 0, 3.8), -0.15, { arms: [0.25, l(0.25, 2.6, E(f, K.painted2 - 4, K.painted2 + 4))], mouth: 'grin', b0: 40 });
    stick(c, c.kid, f, P(-0.35, 0, 3.75), 0.1, { arms: [l(0.2, 2.8, E(f, K.farmers2, K.farmers2 + 6)), l(0.2, 2.8, E(f, K.farmers2, K.farmers2 + 6))], mouth: 'grin', hop: 0.08 * Math.abs(Math.sin(f * 0.35)) * E(f, K.farmers2, K.farmers2 + 6), b0: 77 });
    c.farm.userData.farBarns.forEach((b, i) => { b.visible = true; }); starAt(c, c.stars[0], f, K.rust3, P(0, 10.6, -1), 0.9); [1, 2, 3].forEach(i => starAt(c, c.stars[i], f, K.because + i * 6, c.farm.userData.farBarns[i - 1].position.clone().add(v(0, 13, 0)), 3.2));
    const cp = P(l(4.5, 22, k), l(2.4, 26, k), l(13, 34, k)); const d = camAt(c, cp, P(l(-0.4, -6, k), l(2.2, 0, k), l(2.5, -14, k)), 48); return { set: 'farm', focus: d, aperture: 0.1 * (1 - k), shadowAt: P(0, 0, 0) }; } },
];
