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
const BUCKET = P(-2.4, 0, 5.4), FSTIR = P(-2.6, 0, 4.4), FSRY = Math.atan2(BUCKET.x - FSTIR.x, BUCKET.z - FSTIR.z);
const MOLDS = [[-5.3, 1.2], [-4.2, 2.1], [-5.0, 3.2], [-3.8, 3.9], [-4.6, 4.5], [-5.6, 2.3], [-3.7, 1.0], [-4.1, 2.9], [-5.4, 4.1]];
function chickens(c, f) { c.farm.userData.chickens.forEach((ch, i) => { ch.position.y = Math.abs(Math.sin(f * 0.4 + i * 1.7)) * 0.03; ch.rotation.y = i * 1.6 + Math.sin(f * 0.05 + i) * 0.6; }); }
function bare(c) { c.BARN.userData.wall.color.set(BARE); c.farm.userData.farBarns.forEach(b => b.visible = false); }
function molds(c, f, grow, mood = 'grin', kick = 0) { MOLDS.forEach(([x, y], i) => { const m = c.molds[i]; const k = typeof grow === 'function' ? grow(i) : grow; if (k <= 0.01) return; m.visible = true; m.position.copy(P(x, y, WALLZ + 0.06)); m.scale.setScalar((0.55 + (i % 3) * 0.12) * k * (1 + 0.12 * kick * Math.sin(f * 0.8 + i)) + 0.0001); m.rotation.z = Math.sin(f * 0.1 + i) * 0.08; }); }
function bucketAt(c, f, liq, stir = 0) { const b = c.bucket; b.visible = true; b.position.copy(BUCKET); b.userData.liq.color.set(liq); b.userData.liq.emissive.set(liq);
  if (stir) { const a = f * 0.35; const pd = c.paddle; pd.visible = true; pd.position.copy(BUCKET).add(v(Math.cos(a) * 0.22, 0.3, Math.sin(a) * 0.22)); pd.rotation.set(Math.sin(a) * 0.35, 0, -Math.cos(a) * 0.35 - 0.1); } }
const stirArms = f => [1.05 + 0.12 * Math.sin(f * 0.35), 1.05 + 0.12 * Math.sin(f * 0.35 + 0.6)];

// ---------- continuous camera: Catmull-Rom through keys [frame, pos, look, fov] ----------
function cr(p0, p1, p2, p3, u) { const u2 = u * u, u3 = u2 * u; return p1.clone().multiplyScalar(2).add(p2.clone().sub(p0).multiplyScalar(u)).add(p0.clone().multiplyScalar(2).sub(p1.clone().multiplyScalar(5)).add(p2.clone().multiplyScalar(4)).sub(p3).multiplyScalar(u2)).add(p3.clone().sub(p0).add(p1.clone().sub(p2).multiplyScalar(3)).multiplyScalar(u3)).multiplyScalar(0.5); }
function camPath(c, f, keys) { const n = keys.length; let i = 0; while (i < n - 2 && f >= keys[i + 1][0]) i++; let u = U.clamp((f - keys[i][0]) / (keys[i + 1][0] - keys[i][0]), 0, 1);
  if (n === 2) u = U.smoother(u); else if (i === 0) u = 2 * u * u - u * u * u; else if (i === n - 2) { const w = 1 - u; u = 1 - (2 * w * w - w * w * w); }
  const k = j => keys[Math.max(0, Math.min(n - 1, j))]; const pos = cr(k(i - 1)[1], k(i)[1], k(i + 1)[1], k(i + 2)[1], u), look = cr(k(i - 1)[2], k(i)[2], k(i + 1)[2], k(i + 2)[2], u);
  return { pos, look, d: camAt(c, pos, look, l(k(i)[3], k(i + 1)[3], u)) }; }
// ---------- pouring: the farmer holds a container in his right hand and tips its mouth over the bucket ----------
const SURF = BUCKET.y + 0.74;
function tipQ(toward, tilt) { const yaw = Math.atan2(-toward.z, toward.x); return new THREE.Quaternion().setFromEuler(new THREE.Euler(0, yaw, -tilt, 'YXZ')); }
const CAL = {};
function pourStance(c, key, grip, mouth, aR, tilt) { if (CAL[key]) return CAL[key]; const pos = FSTIR.clone();
  for (let it = 0; it < 6; it++) { const tw = BUCKET.clone().sub(pos).setY(0).normalize(); stick(c, c.farmer, 0, pos, Math.atan2(tw.x, tw.z), { arms: [0.3, aR] }); const hp = c.handPos(c.farmer, 1);
    const m = hp.clone().add(mouth.clone().sub(grip).applyQuaternion(tipQ(tw, tilt))); const tg = BUCKET.clone().addScaledVector(tw, -0.08); pos.x += tg.x - m.x; pos.z += tg.z - m.z; }
  return (CAL[key] = pos); }
function holdPour(c, prop, grip, mouth, tilt, pop = 1) { const hp = c.handPos(c.farmer, 1); const tw = BUCKET.clone().sub(c.farmer.position).setY(0).normalize(); const q = tipQ(tw, tilt);
  prop.visible = true; prop.quaternion.copy(q); prop.scale.setScalar(Math.max(0.001, pop)); prop.position.copy(hp).sub(grip.clone().multiplyScalar(pop).applyQuaternion(q)); return prop.position.clone().add(mouth.clone().multiplyScalar(pop).applyQuaternion(q)); }
function streamAt(c, f, mouth, k, col, w = 0.045) { if (k <= 0.02) return; const s = c.stream; s.visible = true; s.material.color.set(col); s.material.emissive.set(col);
  const top = mouth.clone(); const len = Math.max(0.01, top.y - SURF); s.position.copy(top); s.scale.set(w * Math.min(1, k * 2), len * Math.min(1, k * 1.6), w * Math.min(1, k * 2));
  const r = c.ripple; r.visible = true; r.material.color.set(col); r.material.emissive.set(col); r.position.set(top.x, SURF + 0.01, top.z); r.rotation.x = Math.PI / 2; r.scale.setScalar(0.08 + 0.1 * ((f * 0.12) % 1)); r.scale.z = 0.5;
  c.pdrops.forEach((d, i) => { const ph = ((f * 0.09 + i / 6) % 1); d.visible = true; d.material.color.set(col); const a = i * 2.4; d.position.set(top.x + Math.cos(a) * 0.12 * ph, SURF + Math.sin(ph * Math.PI) * 0.14, top.z + Math.sin(a) * 0.12 * ph); d.scale.setScalar(0.022 * (1 - ph) + 0.004); }); }
function grainsAt(c, f, mouth, k) { if (k <= 0.02) return; c.grains.forEach((g, i) => { const ph = ((f * 0.06 + i / 24) % 1); const len = Math.max(0.05, mouth.y - SURF); g.visible = true; g.position.set(mouth.x + Math.sin(i * 3.7) * 0.05 * (0.3 + ph), mouth.y - ph * len, mouth.z + Math.cos(i * 2.3) * 0.05 * (0.3 + ph)); g.rotation.set(i, f * 0.2 + i, i * 0.5); g.scale.setScalar(0.05 * Math.min(1, k * 2)); });
  const r = c.ripple; r.visible = true; r.material.color.set('#7a3418'); r.material.emissive.set('#7a3418'); r.position.set(mouth.x, SURF + 0.01, mouth.z); r.rotation.x = Math.PI / 2; r.scale.setScalar(0.07 + 0.08 * ((f * 0.1) % 1)); r.scale.z = 0.5; }
const JUG_G = v(-0.27, 0.38, 0), JUG_M = v(0, 0.98, 0), CAN_G = v(-0.32, 0.55, 0), CAN_M = v(0, 1.22, 0), TIN_G = v(-0.33, 0.28, 0), TIN_M = v(0, 0.58, 0);
function paddleRest(c) { const pd = c.paddle; pd.visible = true; pd.position.copy(BUCKET).add(v(0.28, 0.15, -0.22)); pd.rotation.set(-0.3, 0, -0.35); }


export const SHOTS = [
  // 1 HOOK "Why are so many old barns painted red?": crane down over the fence and flower beds to the proud farmer, windpump turning, birds circling
  { a: 0, b: K.picture, run(c, f) { c.preset('morning'); chickens(c, f);
    const FH = P(1.7, 0, 7.2); stick(c, c.farmer, f, FH, 0.45, { arms: [0.2, 0.2], spreadL: -0.55, spreadR: -0.55, mouth: 'grin', b0: 30, look: [0.2, 0.1], hop: 0.04 * U.kick(f, K.red, 7) });
    sparkle(c, f, P(0, 6.5, -0.6), 4.2, 8, 0, 0.32); starAt(c, c.stars[0], f, K.red, P(4.8, 8.2, -0.5), 0.75); starAt(c, c.stars[1], f, K.barns + 2, P(-5.6, 7.6, -0.5), 0.55);
    const { pos } = camPath(c, f, [[0, P(-7.2, 1.7, 18.6), P(3.0, 3.4, -1), 50], [36, P(-2.6, 2.3, 16.4), P(2.2, 3.7, -1), 52], [K.picture, P(3.0, 1.3, 12.8), P(0.6, 3.9, -1), 54]]);
    return { set: 'farm', focus: pos.distanceTo(FH), aperture: 0.12, shadowAt: P(0, 0, 4) }; } },
  // 2-3 "Picture a farmer in the 1800s, with a brand-new barn and no paint store for miles.": one move - he waves by the bare barn, walks out, the camera swings wide past the signpost
  { a: K.picture, b: K.bare, run(c, f) { c.preset('morning'); bare(c); chickens(c, f);
    const A = P(0.6, 0, 7.4), B = P(2.4, 0, 10.4); const w = E(f, K.with - 4, K.paint - 2); const walking = w > 0.01 && w < 0.99; const pos = A.clone().lerp(B, w);
    const wave = E(f, K.farmer - 2, K.farmer + 6) * (1 - E(f, K.with - 8, K.with - 2)); const sh = E(f, K.miles - 6, K.miles + 2);
    const ry = l(l(-0.55, 0.55, E(f, K.with - 8, K.with)), 0.8, E(f, K.paint - 6, K.paint + 2));
    const hd = stick(c, c.farmer, f, pos, ry, { walk: walking ? 1 : 0, arms: walking ? [0.2, 0.2] : [l(0.25, 0.9, sh), l(0.2, 2.7, wave) + 0.25 * Math.sin(f * 0.6) * wave + 0.9 * sh], spreadL: 0.9 * sh, spreadR: 0.9 * sh, mouth: sh > 0.5 ? 'worried' : 'grin', brow: 0.6 * sh, b0: 12, yaw: 0.35 * E(f, K.paint - 2, K.paint + 6) - 0.2 * sh });
    starAt(c, c.stars[0], f, K.n1800s, hd.clone().add(v(0.7, 0.55, 0)), 0.32); starAt(c, c.stars[1], f, K.n1800s + 5, hd.clone().add(v(-0.75, 0.25, 0)), 0.22);
    ringAt(c, 0, f, K.paint, P(6.6, 2.6, 13.3), 1.25, '#ffd23a', K.miles + 10); sparkle(c, f, P(0, 6, -1), 3.5, 6, 0, 0.26);
    const { pos: cp } = camPath(c, f, [[K.picture, P(-3.8, 2.0, 12.8), P(0.4, 2.3, 7.0), 46], [K.with - 6, P(-2.0, 2.1, 13.8), P(0.4, 2.3, 7.8), 46], [K.paint, P(4.4, 2.6, 20.0), P(2.6, 2.6, 10.8), 48], [K.bare, P(9.2, 2.5, 18.9), P(0.7, 3.2, 4.4), 48]]);
    return { set: 'farm', focus: cp.distanceTo(hd), aperture: 0.2, shadowAt: P(1, 0, 7), tint: '#ffe4c0', sat: 0.97 }; } },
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
  // 6-10 "So farmers mixed their own paint. They stirred linseed oil from flax seeds with skim milk, lime, and one cheap secret ingredient: rust. Rust turned the mix a deep red,"
  // one continuous move around the bucket: he stirs, pours the oil jug, the milk can, whispers about the rust tin, then tips the rust in and stirs it red
  { a: K.so2, b: K.and4, run(c, f) { c.preset('day'); bare(c); chickens(c, f);
    const OILP = pourStance(c, 'oil', JUG_G, JUG_M, 1.8, 2.05), MILKP = pourStance(c, 'milk', CAN_G.clone().multiplyScalar(0.85), CAN_M.clone().multiplyScalar(0.85), 1.75, 1.95), RUSTP = pourStance(c, 'rust', TIN_G.clone().multiplyScalar(0.7), TIN_M.clone().multiplyScalar(0.7), 1.8, 2.2);
    const oilA = K.stirred, oilB = K.from2 + 8, milkA = K.skim - 4, milkB = K.lime + 4, rustA = K.rust2, rustB = K.turned + 18;
    // where he stands: stir spot -> pour spots (short shuffles) -> back to stir
    const step = (a, b, x, y) => x.clone().lerp(y, E(f, a, b));
    let fp = FSTIR.clone(); if (f >= oilA - 4) fp = step(oilA - 4, oilA + 2, FSTIR, OILP); if (f >= milkA - 6) fp = step(milkA - 6, milkA, OILP, MILKP); if (f >= K.and3) fp = step(K.and3, K.and3 + 6, MILKP, FSTIR); if (f >= rustA - 4) fp = step(rustA - 4, rustA + 2, FSTIR, RUSTP); if (f >= rustB + 4) fp = step(rustB + 4, rustB + 10, RUSTP, FSTIR);
    const moving = [[oilA - 4, oilA + 2], [milkA - 6, milkA], [K.and3, K.and3 + 6], [rustA - 4, rustA + 2], [rustB + 4, rustB + 10]].some(([a, b]) => f > a && f < b);
    const tw = BUCKET.clone().sub(fp).setY(0).normalize(); let ry = Math.atan2(tw.x, tw.z);
    // phases
    const stir1 = f < oilA - 4, stir2 = f >= rustB + 4; const whisper = f >= K.and3 && f < rustA - 4;
    const red = E(f, K.turned - 2, K.red2 + 4); let liq = new THREE.Color('#f2ecd8').lerp(new THREE.Color('#e8c860'), E(f, K.oil, K.flax)).lerp(new THREE.Color('#f6f2e8'), E(f, K.milk + 2, K.lime + 2)).lerp(new THREE.Color(RED), red);
    bucketAt(c, f, liq.getStyle(), stir1 || stir2 ? 1 : 0); if (!(stir1 || stir2)) paddleRest(c);
    let arms = stirArms(f), mouthShape = 'grin', look = [0.3, -0.5], tilt = 0.25, lean = 0, brow = 0, spreadR = -0.3, spreadL = -0.3;
    const raiseO = E(f, oilA - 2, oilA + 6) * (1 - E(f, oilB, oilB + 6)), raiseM = E(f, milkA - 2, milkA + 6) * (1 - E(f, milkB, milkB + 6)), raiseR = E(f, rustA - 2, rustA + 4) * (1 - E(f, rustB, rustB + 6));
    if (!(stir1 || stir2)) { arms = [0.3, 0.3 + (f < milkA - 6 ? 1.5 : f < K.and3 ? 1.45 : 1.5) * Math.max(raiseO, raiseM, raiseR)]; spreadR = 0; spreadL = -0.1; look = [0.2, -0.5]; tilt = 0.2; }
    if (whisper) { const turn = E(f, K.and3, K.and3 + 10) * (1 - E(f, rustA - 8, rustA - 2)); ry = l(ry, 0.15, turn); const lw = E(f, K.secret - 6, K.secret + 2) * turn, lift = E(f, K.rust - 6, K.rust + 2) * turn;
      lean = 0.18 * lw; arms = [0.3, l(0.5, 1.3, lift)]; spreadR = 0.35 * lift; spreadL = -0.1; mouthShape = lw > 0.5 && lift < 0.5 ? 'oh' : 'grin'; look = [0.5 * lw, 0]; brow = -0.3 * lw; tilt = 0; }
    if (stir2) { mouthShape = red > 0.6 ? 'grin' : 'oh'; look = [0.3, -0.6]; tilt = 0.3; }
    const hd = stick(c, c.farmer, f, fp, ry, { walk: moving ? 1 : 0, arms, spreadL, spreadR, lean, mouth: mouthShape, look, brow, tilt, b0: 33, eyeScale: stir2 ? 1 + 0.2 * red : 1 });
    c.farmer.updateMatrixWorld(true);
    // the containers
    if (raiseO > 0.01) { const tt = 2.05 * E(f, oilA + 4, oilA + 14) * (1 - E(f, oilB - 4, oilB + 4)); const m = holdPour(c, c.oil, JUG_G, JUG_M, tt, U.easeOut(U.ramp(f, oilA - 2, oilA + 4))); streamAt(c, f, m, (tt - 1.7) / 0.35, '#e8c860'); }
    else if (f >= oilB + 6) { const j = c.oil; j.visible = true; j.position.copy(BUCKET).add(v(1.05, 0, -0.45)); j.rotation.y = 0.6; }
    if (raiseM > 0.01) { const tt = 1.95 * E(f, milkA + 4, milkA + 12) * (1 - E(f, milkB - 4, milkB + 4)); const m = holdPour(c, c.milk, CAN_G, CAN_M, tt, 0.85 * U.easeOut(U.ramp(f, milkA - 2, milkA + 4))); streamAt(c, f, m, (tt - 1.6) / 0.35, '#fbfaf4', 0.05); }
    else if (f >= milkB + 6) { const m = c.milk; m.visible = true; m.position.copy(BUCKET).add(v(1.4, 0, 0.3)); m.rotation.y = -0.4; m.scale.setScalar(0.85); }
    if (whisper) { const lift = E(f, K.rust - 6, K.rust + 2); const hp = c.handPos(c.farmer, 1); const tin = c.rust; tin.visible = true; tin.position.copy(hp).add(v(0.12, -0.1, 0.14)); tin.rotation.y = 0.2; tin.scale.setScalar(0.7 * (0.4 + 0.6 * lift));
      ringAt(c, 0, f, K.rust, tin.position.clone().add(v(0, 0.22, 0)), 0.5, '#ff8a2a', rustA - 8); starAt(c, c.stars[0], f, K.cheap, hd.clone().add(v(-0.6, 0.5, 0.2)), 0.2); }
    if (raiseR > 0.01) { const tt = 2.2 * E(f, rustA + 2, rustA + 10) * (1 - E(f, rustB - 4, rustB + 4)); const m = holdPour(c, c.rust, TIN_G, TIN_M, tt, 0.7); grainsAt(c, f, m, (tt - 1.8) / 0.4); }
    else if (f >= rustB + 6) { const t2 = c.rust; t2.visible = true; t2.scale.setScalar(0.7); t2.position.copy(BUCKET).add(v(0.85, 0, 0.75)); t2.rotation.set(0, 0.8, 0); }
    const s = c.lime; if (f >= K.lime - 2) { s.visible = true; s.position.copy(BUCKET).add(v(-1.15, 0, -0.55)); s.rotation.y = 0.4; s.scale.setScalar(0.85 * U.pop(f, K.lime - 2, 9) + 0.0001); puffAt(c, f, K.lime, BUCKET.clone().add(v(0, 0.75, 0)), 6, 0.12, 0, 16); }
    const fl = c.flax; if (f >= K.flax - 3) { fl.visible = true; fl.position.copy(BUCKET).add(v(1.4, 0, 0.35)); fl.rotation.z = Math.sin(f * 0.1) * 0.05; fl.scale.setScalar(1.4 * U.pop(f, K.flax - 3, 9) + 0.0001); sparkle(c, f, BUCKET.clone().add(v(1.4, 1.1, 0.35)), 0.3, f < K.skim ? 5 : 0, 0, 0.1); }
    starAt(c, c.stars[1], f, K.paint2, BUCKET.clone().add(v(0.4, 1.6, 0)), 0.3); starAt(c, c.stars[2], f, K.linseed, BUCKET.clone().add(v(0.5, 1.75, 0.2)), 0.22); starAt(c, c.stars[3], f, K.milk, BUCKET.clone().add(v(0.6, 1.8, -0.1)), 0.22);
    if (stir2) { sparkle(c, f, BUCKET.clone().add(v(0, 1.05, 0)), 0.5, red > 0.3 ? 5 : 0, 5, 0.12); starAt(c, c.stars[4], f, K.deep, BUCKET.clone().add(v(0.45, 1.3, 0.2)), 0.25); }
    const B = BUCKET, Bv = (x, y, z) => B.clone().add(v(x, y, z));
    const { pos: cp, d } = camPath(c, f, [[K.so2, Bv(4.0, 2.9, 6.6), Bv(-0.2, 1.15, -0.4), 46], [K.they, Bv(2.2, 2.5, 5.3), Bv(-0.45, 1.2, -0.4), 46], [K.oil + 4, Bv(0.9, 2.3, 4.9), Bv(-0.55, 1.25, -0.4), 46],
      [K.skim, Bv(-1.0, 2.3, 5.1), Bv(-0.8, 1.25, -0.4), 46], [K.and3, Bv(-0.5, 2.2, 4.8), Bv(-0.6, 1.4, -0.6), 46], [K.rust, Bv(0.1, 2.0, 3.4), Bv(-0.2, 1.65, -0.8), 44],
      [K.turned + 4, Bv(0.2, 3.1, 4.5), Bv(-0.55, 1.15, -0.5), 48], [K.and4, Bv(2.4, 3.0, 4.4), Bv(-0.2, 1.1, -0.4), 48]]);
    return { set: 'farm', focus: Math.min(cp.distanceTo(hd), cp.distanceTo(Bv(0, 0.9, 0)) + 0.3), aperture: 0.35, shadowAt: BUCKET }; } },
  // 11 "and it was poison to the mould and moss that ate the wood.": a red coat sweeps across the wall, mould shrivels
  { a: K.and4, b: K.the7, run(c, f) { c.preset('day'); bare(c); c.BARN.userData.wall.color.set('#8e8268'); const a = K.and4, t = U.ramp(f, a, K.the7);
    const sweep = E(f, a + 4, K.wood2 - 2); const X0 = -5.95, X1 = -3.25; const edge = l(X0, X1, sweep);
    const co = c.coat; co.visible = true; co.position.copy(P(X0, 0.02, WALLZ + 0.012)); co.scale.set(Math.max(0.001, edge - X0), 5.2, 1);
    molds(c, f, i => { const x = MOLDS[i][0]; const hit = U.ramp(edge, x - 0.6, x + 0.1); return 1 - U.easeIn(hit, 2); }, 'oh', 0.5);
    MOLDS.forEach(([x, y], i) => { if (Math.abs(edge - x) < 0.25 && i < 4) puffAt(c, f, f - ((f * 3 + i) % 14), P(x, y, WALLZ + 0.2), 3, 0.12, i * 3, 14); });
    const brushY = 1.0 + 3.4 * (0.5 + 0.5 * Math.sin(f * 0.45)); const hd = stick(c, c.farmer, f, P(edge + 0.55, 0, WALLZ + 1.1), Math.PI + 0.9, { arms: [0.4, l(1.1, 2.7, (brushY - 1) / 3.4)], spreadR: -0.2, mouth: 'grin', b0: 61, yaw: -0.5 });
    c.farmer.updateMatrixWorld(true); const hp = c.handPos(c.farmer, 1); const br = c.brush; br.visible = true; br.position.copy(hp); br.rotation.set(0, 0, 0.5);
    starAt(c, c.stars[0], f, K.poison, P(-4.6, 4.9, WALLZ + 0.3), 0.32);
    const fx = edge + 0.55; const cp = P(fx + 2.9, 2.6 + t * 0.2, 6.9 - t * 0.5); const d = camAt(c, cp, P(fx - 0.9, 2.5, WALLZ), 48); return { set: 'farm', focus: d, aperture: 0.15, shadowAt: P(-4, 0, 0) }; } },
  // 12 "The barn stayed dry for years.": rain bounces off the red barn, the farmer grins in the doorway, year cards flip
  { a: K.the7, b: K.later, run(c, f) { c.preset('rain'); const a = K.the7, t = U.ramp(f, a, K.later); rainAt(c, f, P(0, 0, 4)); const cl = c.rainCloud; cl.visible = true; cl.position.copy(P(0, 12.5, 1)); cl.scale.setScalar(1.25);
    c.BARN.userData.doors.forEach((d, i) => d.position.x = (i ? 1 : -1) * (1.6 + 1.2)); c.drops.forEach((d, i) => { const ph = ((f + i * 5) % 16) / 16; d.visible = true; const x = -5.6 + i * 1.25; d.position.copy(P(x + ph * 0.4 * (i % 2 ? 1 : -1), 5.4 + Math.sin(ph * Math.PI) * 0.55, WALLZ + 0.4 + ph * 0.5)); });
    const hd = stick(c, c.farmer, f, P(0.3, 0, -0.3), 0.1, { arms: [0.3, 0.3], spreadL: -0.55, spreadR: -0.55, mouth: 'grin', b0: 15 });
    const yi = Math.min(3, Math.floor(U.ramp(f, K.for2 - 2, K.later) * 4)); if (f >= K.dry) { const pg = c.pages[yi]; pg.visible = true; pg.position.copy(P(1.5, 4.7, 2.2)); pg.quaternion.copy(c.cam.quaternion); pg.rotateZ(-0.08); pg.scale.setScalar(U.pop(f, K.dry, 7)); }
    starAt(c, c.stars[0], f, K.dry, P(-2.4, 5.4, 0.6), 0.3);
    const cp = P(3.1 - t * 0.4, 2.3, 10.2 - t * 0.6); const d = camAt(c, cp, P(0.8, 3.2, -0.5), 50); return { set: 'farm', focus: cp.distanceTo(hd), aperture: 0.12, shadowAt: P(0, 0, 0), sat: 1.02 }; } },
  // 13-14 "Later, when store-bought paint arrived, red was still the cheapest color on the shelf.": one push from the doorway, past the farmer at the counter, into the red price tag
  { a: K.later, b: K.so3, run(c, f) { c.preset('store'); const a = K.later; const w = E(f, a - 6, a + 20);
    stick(c, c.keeper, f, S(-1.9, 0, 0.9), 0.3, { arms: [0.3, l(0.3, 1.5, E(f, K.arrived - 4, K.arrived + 4))], mouth: 'grin', b0: 7 });
    const hd = stick(c, c.farmer, f, S(-0.6, 0, 6.0).lerp(S(-0.55, 0, 3.1), w), -2.85 + 0.3 * w, { walk: w > 0.02 && w < 0.98 ? 1 : 0, arms: [0.2, 0.2], mouth: 'smile', look: [-0.3, 0.1], b0: 21 });
    starAt(c, c.stars[0], f, K.arrived, S(0, 4.6, -3.0), 0.4); sparkle(c, f, S(0, 2.6, -3.0), 2.6, f < K.red3 ? 7 : 0, 0, 0.18);
    const tags = c.store.userData.tags; tags[3].scale.setScalar(1 + 0.45 * U.pop(f, K.cheapest - 3, 9));
    c.store.userData.cans.forEach(({ c: cn, i }) => { if (i === 3) cn.scale.setScalar(1 + 0.12 * E(f, K.red3, K.red3 + 6) + 0.05 * Math.sin(f * 0.3) * E(f, K.cheapest, K.cheapest + 6)); });
    ringAt(c, 0, f, K.cheapest, S(0.62, 1.97, -2.8), 0.62, '#ffd23a'); arrowAt(c, 0, f, K.shelf - 6, S(1.12, 1.74, -2.8), v(-0.7, 0.45, -0.1), 0.6);
    [0, 1, 2].forEach(i => starAt(c, c.stars[i + 1], f, K.cheapest + i * 3, S(-0.2 + i * 0.8, 2.75 + (i % 2) * 0.25, -2.8), 0.2));
    const { pos: cp, d } = camPath(c, f, [[K.later, S(-0.4, 2.9, 10.2), S(-1.3, 1.9, 1.0), 52], [K.red3 - 4, S(-0.3, 2.8, 8.4), S(-1.3, 1.9, 1.2), 52], [K.red3 + 8, S(1.3, 2.65, 5.4), S(0.3, 1.95, -2.9), 50], [K.cheapest + 2, S(1.0, 2.4, 2.9), S(0.55, 1.95, -2.9), 46], [K.so3, S(0.66, 2.2, 1.5), S(0.5, 1.95, -2.9), 44]]);
    return { set: 'store', focus: f < K.red3 ? cp.distanceTo(S(0, 2, -3)) : d, aperture: f < K.red3 ? 0.15 : 0.35, shadowAt: S(0, 0, -1) }; } },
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
