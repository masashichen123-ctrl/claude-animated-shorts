import * as THREE from 'three';
import * as U from './util.js';
import { LINKS, SHOP, RANGE } from './sets.js';

export const DURATION = 1190;
const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const L = (a, b, t) => a.clone().lerp(b, t);
const l = (a, b, t) => a + (b - a) * t;
function camAt(c, pos, look, fov, roll = 0, near = 0.05) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; c.cam.near = near; return c.cam.position.distanceTo(look); }
function whip(c, f, a, b, inn = true, out = true) { let k = 0; if (out && f >= b - 6) k = U.ramp(f, b - 6, b); if (inn && f < a + 6) k = -(1 - U.ramp(f, a, a + 6)); if (!k) return 0; c.cam.rotateY(-k * Math.abs(k) * 0.55); return Math.abs(k) * 1.2; }
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); }
function starAt(c, s, f, f0, pos, size = 0.3, dur = 9) { const k = U.ramp(f, f0, f0 + dur); if (f < f0 || k >= 1) return; s.visible = true; s.position.copy(pos); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.2); s.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, i, f, f0, pos, size, col = '#ff3b2a') { if (f < f0) return; const r = c.rings[i]; const k = ((f - f0) % 24) / 24; r.visible = true; r.material.color.set(col); r.material.emissive.set(col); r.position.copy(pos); r.quaternion.copy(c.cam.quaternion); r.scale.setScalar(size * (1 + k * 0.4) * U.easeOut(U.ramp(f, f0, f0 + 6))); r.material.opacity = 1 - k * 0.7; }
function arrowAt(c, i, f, f0, tip, dir, len, grow = 7) { if (f < f0) return; const a = c.arrows[i]; a.visible = true; const d = dir.clone().normalize(); const k = U.easeOut(U.ramp(f, f0, f0 + grow)); a.quaternion.setFromUnitVectors(v(0, 1, 0), d); a.scale.set(len, len * k, len); a.position.copy(tip).addScaledVector(d, -len * k); }
function puffAt(c, f, f0, pos, n = 6, size = 0.25, i0 = 0) { if (f < f0) return; const k = U.ramp(f, f0, f0 + 18); if (k >= 1) return; for (let i = 0; i < n; i++) { const p = c.puffs[i0 + i]; p.visible = true; const a = i / n * Math.PI * 2; p.position.copy(pos).add(v(Math.cos(a) * size * 2.2 * U.easeOut(k), size * 0.6 + k * size, Math.sin(a) * size * 2.2 * U.easeOut(k))); p.scale.setScalar(size * (1 - k) * (0.8 + (i % 3) * 0.2)); } }
const LK = (x, y, z) => LINKS.clone().add(v(x, y, z)), SH = (x, y, z) => SHOP.clone().add(v(x, y, z)), RG = (x, y, z) => RANGE.clone().add(v(x, y, z));
const M4 = new THREE.Matrix4(), Q0 = new THREE.Quaternion(), S3 = new THREE.Vector3(), Z4 = new THREE.Matrix4().makeScale(0, 0, 0);
// ---------- ball flights ----------
const flight = (start, D, Hm, p, drift = 0) => u => { const s = 1 - Math.pow(1 - U.clamp(u), p); return v(start.x + drift * s * s, start.y + Hm * Math.sin(Math.PI * U.clamp(u)) * (1 - 0.25 * U.clamp(u)), start.z - D * s); };
function trail(c, i, path, u, r, step = 0.005) { const im = c.trails[i]; im.visible = true; let n = 0; for (let k = 0; k < 200; k++) { const t = k * step; if (t <= u) { M4.compose(path(t), Q0, S3.setScalar(r)); im.setMatrixAt(n, M4); } else im.setMatrixAt(n, Z4); n++; } im.instanceMatrix.needsUpdate = true; }
// ---------- the golf swing: arms + torso twist, club follows the hands ----------
function swingAt(f, f0) { const a0 = f0 - 26, top = f0 - 7, fin = f0 + 12; let A = 0.5, Y = 0, lean = 0.38;
  if (f < a0) { A = 0.5 + Math.sin(f * 0.25) * 0.03; } else if (f < top) { const k = U.smooth(U.ramp(f, a0, top)); A = l(0.5, 2.5, k); Y = l(0, -1.25, k); }
  else if (f < f0) { const k = U.easeIn(U.ramp(f, top, f0), 2); A = l(2.5, 0.5, k); Y = l(-1.25, 0, k); }
  else { const k = U.easeOut(U.ramp(f, f0, fin)); A = l(0.5, 2.35, k); Y = l(0, 1.5, k); lean = l(0.38, 0.08, k); }
  return { A, Y, lean }; }
// ball: ball centre; the golfer is shifted so the club head meets the ball at address; ry = facing (target is to the golfer's left)
function poseG(c, p, f, pos, ry, sw, st) { stick(c, p, f, pos, ry, { arms: [sw.A, sw.A], spreadL: 0.24, spreadR: 0.24, twist: sw.Y, lean: sw.lean, tilt: 0.25 - sw.lean * 0.3, ...st }); }
function clubDir(p, phi) { const q = p.userData.body.getWorldQuaternion(new THREE.Quaternion()); return v(0, -Math.cos(phi), Math.sin(phi)).applyQuaternion(q); }
function handsMid(c, p) { return c.handPos(p, 0).add(c.handPos(p, 1)).multiplyScalar(0.5); }
function solvePhi(c, p, len, targetY) { const mid = handsMid(c, p); let lo = 0, hi = 2.4; for (let i = 0; i < 14; i++) { const m = (lo + hi) / 2; if (mid.y + len * clubDir(p, m).y < targetY) lo = m; else hi = m; } return (lo + hi) / 2; }
function golfer(c, p, club, f, f0, ball, ry, st = {}) { const ground = st.ground ?? 0; const len = (club.userData.len ?? 1.0) * p.userData.base; const fw = v(Math.sin(ry), 0, Math.cos(ry));
  const A0 = swingAt(-1e6, 0); let pos = ball.clone().addScaledVector(fw, -0.8).setY(ground);
  poseG(c, p, f, pos, ry, A0, st); const phi0 = solvePhi(c, p, len, ground + 0.05); const h0 = handsMid(c, p).addScaledVector(clubDir(p, phi0), len);
  pos.x += ball.x - h0.x; pos.z += ball.z - h0.z; pos.addScaledVector(fw, -0.03);
  const sw = swingAt(f, f0); poseG(c, p, f, pos, ry, sw, st); const phi = phi0 + (sw.A - 0.5) * 1.15; const dir = clubDir(p, phi); const mid = handsMid(c, p);
  club.visible = true; club.position.copy(mid); club.quaternion.setFromUnitVectors(v(0, -1, 0), dir); club.rotateY(Math.PI / 2); club.scale.setScalar(p.userData.base); return sw; }
function clubOnShoulder(c, club, p, i = 1) { const h = c.handPos(p, i); const back = v(0, 0, -1).applyQuaternion(p.quaternion); const dir = back.multiplyScalar(0.8).add(v(0, -0.25, 0)).normalize().negate(); club.visible = true; club.position.copy(h); club.quaternion.setFromUnitVectors(v(0, -1, 0), dir); }
function ballAt(b, pos, s = 0.045, spin = 0) { b.visible = true; b.position.copy(pos); b.scale.setScalar(s); b.rotation.set(spin, spin * 0.3, 0); return b; }

// ---------- key places ----------
const TEE = LK(0, 0.145, 0), WSTAND = LK(-0.78, 0, 0.02); // Willie stands facing +x, target is -z
const RTEE = RG(0, 0.117, -4), PSTAND = RG(-0.78, 0, -3.98);
const AIRP = LK(4, 26, -70);
const SMOOTH_PATH = flight(TEE, 58, 11, 2.4, 1.5), SCUFF_PATH = flight(TEE, 122, 21, 1.5, -2.5);
const RS_PATH = flight(RTEE, 92, 14, 2.4, 3), RD_PATH = flight(RTEE, 186, 28, 1.5, 6);
const K = { golf: 14, balls: 22, hundreds: 40, tiny: 61, dimples: 73, instead: 90, smooth: 110, meet: 132, willie: 136, scottish: 170, golfer: 194, couldnt: 215, afford: 223, brand: 233, newg: 242, gear: 249,
  every: 266, played: 281, smooth2: 301, fresh: 316, gut: 326, percha: 339, ball: 348, dropped: 366, sky: 387, way: 397, early: 414, one: 430, willie2: 449, grabbed: 455, old: 467, scuffed: 477, ball2: 497, covered: 506, deep: 523, nicks: 532, dents: 550,
  he: 568, swung: 572, watched: 596, soar: 612, twice: 619, far: 637, new2: 652, those: 667, dents2: 673, trapped: 686, thin: 702, layer: 710, turbulent: 726, air: 739, around: 749, ball3: 763, slashing: 787, aero: 793, drag: 812, half: 833,
  makers: 845, immediately: 868, started: 883, carving: 900, patterns: 912, into: 925, every2: 933, ball4: 947, sold: 959, today: 984, smooth3: 998, ball5: 1016, flies: 1025, only: 1034, half2: 1044, far2: 1058, meaning: 1075, beat: 1086, ball6: 1098, literally: 1107, invented: 1123, modern: 1148, golf4: 1159 };
const IMPACT1 = 360, IMPACT2 = 588, IMPACT3 = 1018;
const oldGolfers = (c, f, a) => { c.olds.forEach((p, i) => { const P = [LK(-7, 0, -14), LK(-9.5, 0, -16), LK(9, 0, -24)][i]; const dz = -(f - a) * 0.025; stick(c, p, f, P.clone().add(v(0, 0, dz)), Math.PI, { walk: 1, ph: i * 2, b0: 12 + i * 30 }); if (i < 2) clubOnShoulder(c, c.clubs[1], p, 1); }); };

export const SHOTS = [
  // 1 HOOK: a dimpled ball on a tee, low macro, range blurred behind
  { a: 0, b: K.hundreds, run(c, f) { c.preset('rmacro'); const t = U.ramp(f, 0, K.hundreds); ballAt(c.dimple[0], RTEE, 0.045, 0.3);
    const d = camAt(c, RTEE.clone().add(v(0.11 - t * 0.04, 0.012 + t * 0.012, 0.3 - t * 0.08)), RTEE.clone().add(v(0, 0.02, 0)), 40, 0.02, 0.02);
    return { set: 'range', focus: d, aperture: 1.6, shadowAt: RTEE }; } },
  // 2 "hundreds of tiny dimples": extreme close orbit over the dimples, sparkles pop on them
  { a: K.hundreds, b: K.instead, run(c, f) { c.preset('rmacro'); const a = K.hundreds, t = U.ramp(f, a, K.instead); ballAt(c.dimple[0], RTEE, 0.045, 0.3);
    const ang = 0.9 - t * 0.9; const d = camAt(c, RTEE.clone().add(v(Math.sin(ang) * 0.19, 0.08 - t * 0.02, Math.cos(ang) * 0.19)), RTEE.clone().add(v(0, 0.01, 0)), 34, 0, 0.02);
    [K.hundreds + 2, K.hundreds + 9, K.tiny, K.tiny + 6, K.dimples, K.dimples + 5].forEach((f0, i) => { const n = v(Math.sin(ang + (i - 2.5) * 0.25), 0.55 + (i % 3) * 0.15, Math.cos(ang + (i - 2.5) * 0.25)).normalize(); starAt(c, c.stars[i], f, f0, RTEE.clone().addScaledVector(n, 0.05), 0.012, 12); });
    return { set: 'range', focus: d, aperture: 1.5, shadowAt: RTEE }; } },
  // 3 "instead of being smooth?": a plain smooth ball drops in beside it, camera slides across
  { a: K.instead, b: K.meet, run(c, f) { c.preset('rmacro'); const a = K.instead, t = U.ramp(f, a, K.meet); ballAt(c.dimple[0], RTEE, 0.045, 0.3);
    const SP = RTEE.clone().add(v(0.14, -0.072, 0.03)); const drop = f < K.smooth - 8 ? 1 : U.ramp(f, K.smooth - 8, K.smooth); const bounce = Math.abs(Math.sin(U.ramp(f, K.smooth, K.smooth + 12) * Math.PI)) * 0.03 * (1 - U.ramp(f, K.smooth, K.smooth + 12));
    if (f >= K.smooth - 8) ballAt(c.smooth[0], SP.clone().add(v(0, (1 - U.easeIn(drop, 2)) * 0.4 + bounce, 0)), 0.045);
    ringAt(c, 0, f, K.smooth + 2, SP, 0.07);
    const d = camAt(c, RTEE.clone().add(v(0.0 + t * 0.12, 0.05, 0.5)), RTEE.clone().add(v(0.07, -0.015, 0)), 44, 0, 0.02);
    return { set: 'range', focus: d, aperture: 1.4, shadowAt: RTEE, mblur: whip(c, f, a, K.meet, false, true) }; } },
  // 4 WHIP to the 1800s links: wide, Willie on the tee waves; sheep, clubhouse, sea
  { a: K.meet, b: K.scottish, run(c, f) { c.preset('links'); const a = K.meet, t = U.ramp(f, a, K.scottish);
    stick(c, c.willie, f, WSTAND.clone().add(v(0.3, 0, 0.6)), 0.5, { arms: [0, f > K.willie ? 2.7 + Math.sin(f * 0.6) * 0.25 : 0.2], spreadR: 0.3, mouth: 'grin', b0: 40 }); clubOnShoulder(c, c.clubs[0], c.willie, 0);
    oldGolfers(c, f, a);
    const d = camAt(c, LK(9 - t * 2, 3.6 - t * 0.8, -15 + t * 3), LK(-1.5, 1.6, 3), 48);
    return { set: 'links', focus: d * 0.9, aperture: 0.15, shadowAt: LK(0, 0, -2), mblur: whip(c, f, a, K.scottish, true, false) }; } },
  // 5 "Scottish golfer": medium on Willie tipping his cap, the sea and dunes behind
  { a: K.scottish, b: K.couldnt, run(c, f) { c.preset('links'); const a = K.scottish, t = U.ramp(f, a, K.couldnt);
    const tip = U.ramp(f, K.golfer, K.golfer + 6) * (1 - U.ramp(f, K.golfer + 14, K.golfer + 20));
    stick(c, c.willie, f, WSTAND.clone().add(v(0.3, 0, 0.6)), 1.6, { arms: [0.2, 0.4 + tip * 2.4], spreadR: tip * 0.5, mouth: 'smile', tilt: -tip * 0.15, b0: 60 }); clubOnShoulder(c, c.clubs[0], c.willie, 0);
    c.olds[2].visible = false; oldGolfers(c, f, a);
    const d = camAt(c, LK(-4.8 + t * 0.4, 1.9, -5.0 - t * 0.2), LK(-0.3, 1.55, 0.6), 42);
    return { set: 'links', focus: d, aperture: 0.4, shadowAt: LK(0, 0, 0) }; } },
  // 6 the club maker's shop: shiny new clubs and balls with prices, Willie turns out empty pockets
  { a: K.couldnt, b: K.every, run(c, f) { c.preset('shop'); const a = K.couldnt, t = U.ramp(f, a, K.every); const pk = f > K.afford + 2;
    stick(c, c.willie, f, SH(2.25, 0, -0.5), Math.PI / 2 - 0.5 * E(f, K.afford, K.afford + 6), { arms: pk ? [0.2, 0.2] : [0.3, 0.3], spreadL: pk ? 0.35 : 0, spreadR: pk ? 0.35 : 0, pockets: pk, mouth: pk ? 'worried' : 'oh', brow: pk ? 1 : 0, eyeScale: pk ? 1 : 1.25, yaw: pk ? 0 : -0.3, look: pk ? [0, -0.6] : [0.5, 0], b0: 30 });
    stick(c, c.makers[0], f, SH(4.3, 0, -0.9), -Math.PI / 2 + 0.3, { arms: [0.6, 0.6], spreadL: -0.2, spreadR: -0.2, mouth: 'smile', b0: 70 });
    starAt(c, c.stars[0], f, K.brand, SH(3.35, 2.1, -1.6), 0.25); starAt(c, c.stars[1], f, K.newg, SH(3.4, 1.4, 0.4), 0.22);
    const d = camAt(c, SH(-0.7 + t * 0.3, 2.1, 3.9 - t * 0.3), SH(3.0, 1.4, -0.7), 46, -0.02);
    return { set: 'shop', focus: d * 0.85, aperture: 0.3, shadowAt: SH(2.5, 0, -0.5), mblur: whip(c, f, a, K.every, true, false) }; } },
  // 7 back on the tee: Willie addresses a smooth, fresh gutta-percha ball on a sand tee
  { a: K.every, b: K.gut, run(c, f) { c.preset('links'); const a = K.every, t = U.ramp(f, a, K.gut); ballAt(c.gutty[0], TEE);
    golfer(c, c.willie, c.clubs[0], f, 99999, TEE, Math.PI / 2, { mouth: 'smile', b0: 20 });
    starAt(c, c.stars[0], f, K.smooth2, TEE.clone().add(v(-0.02, 0.04, 0.03)), 0.09); starAt(c, c.stars[1], f, K.fresh, TEE.clone().add(v(0.03, 0.03, 0.02)), 0.07);
    const d = camAt(c, LK(2.5 - t * 0.6, 1.3 - t * 0.2, 3.8 - t * 0.8), LK(-0.4, 0.95 - t * 0.15, 0), 44);
    return { set: 'links', focus: d * 0.8, aperture: 0.6, shadowAt: TEE }; } },
  // 8 macro on the gutty, the club head creeps back... and WHACK, it's gone
  { a: K.gut, b: K.dropped, run(c, f) { c.preset('macro'); const a = K.gut, t = U.ramp(f, a, K.dropped);
    golfer(c, c.willie, c.clubs[0], f, IMPACT1, TEE, Math.PI / 2, { mouth: 'grin', b0: 20 });
    if (f < IMPACT1) ballAt(c.gutty[0], TEE); else { const u = U.ramp(f, IMPACT1, IMPACT1 + 36); ballAt(c.gutty[0], SMOOTH_PATH(u)); }
    starAt(c, c.star, f, IMPACT1, TEE, 0.12, 7);
    const d = camAt(c, TEE.clone().add(v(0.5, 0.06, 0.55)), TEE.clone().add(v(-0.05, 0.03, 0)), 36, 0, 0.03);
    return { set: 'links', focus: d, aperture: 1.2, shadowAt: TEE, flash: f >= IMPACT1 && f < IMPACT1 + 2 ? 0.5 : 0, shake: f >= IMPACT1 && f < IMPACT1 + 6 ? 2 : 0 }; } },
  // 9 wide side view: the smooth ball rises... and drops out of the sky way too early
  { a: K.dropped, b: K.way + 4, run(c, f) { c.preset('wide'); const a = K.dropped, t = U.ramp(f, a, K.way + 4); const u = U.ramp(f, IMPACT1, IMPACT1 + 36);
    golfer(c, c.willie, c.clubs[0], f, IMPACT1, TEE, Math.PI / 2, { mouth: 'grin' });
    ballAt(c.gutty[0], SMOOTH_PATH(u), 0.4); trail(c, 0, SMOOTH_PATH, u, 0.14);
    const d = camAt(c, LK(58 - t * 4, 9, -32), LK(0, 6, -30), 52);
    return { set: 'links', focus: d, aperture: 0.05, shadowAt: LK(0, 0, -30) }; } },
  // 10 thud: it plops into the grass, way short; camera close on the landing, Willie far behind, hands on head
  { a: K.way + 4, b: K.willie2, run(c, f) { c.preset('links'); const a = K.way + 4, t = U.ramp(f, a, K.willie2); const u = U.ramp(f, IMPACT1, IMPACT1 + 36); const land = SMOOTH_PATH(1);
    const roll = U.easeOut(U.ramp(f, IMPACT1 + 36, IMPACT1 + 50)); ballAt(c.gutty[0], u < 1 ? SMOOTH_PATH(u) : land.clone().add(v(0.0, -0.06, -roll * 0.6)), 0.045, roll * 3);
    puffAt(c, f, IMPACT1 + 36, land.clone().setY(0.05), 6, 0.08);
    stick(c, c.willie, f, LK(-0.6, 0, -0.5), Math.PI * 0.95, { arms: [2.9, 2.9], spreadL: 0.5, spreadR: 0.5, mouth: 'worried', brow: 1, b0: 50 });
    ringAt(c, 0, f, K.early - 2, land.clone().add(v(0, 0.02, -0.6)), 0.14);
    const d = camAt(c, land.clone().add(v(0.6 - t * 0.1, 0.2, -2.0)), land.clone().add(v(0, 0.05, -0.5)), 40, 0, 0.03);
    return { set: 'links', focus: d, aperture: 0.8, shadowAt: land, mblur: whip(c, f, a, K.willie2, false, true) }; } },
  // 11 one day: Willie by the barrel of old balls grabs a battered one and holds it up
  { a: K.willie2, b: K.ball2, run(c, f) { c.preset('links'); const a = K.willie2, t = U.ramp(f, a, K.ball2); const reach = E(f, a + 2, K.grabbed) * (1 - E(f, K.grabbed + 4, K.old + 2));
    stick(c, c.willie, f, LK(-3.0, 0, 1.0), -0.7, { arms: [0.3, 0.9 + reach * 0.4 + E(f, K.grabbed + 4, K.old + 2) * 0.6], spreadR: -0.25 + reach * 0.1, lean: reach * 0.35, mouth: f > K.old ? 'grin' : 'oh', eyeScale: f > K.scuffed ? 1.15 : 1, b0: 10 });
    if (f > K.grabbed) { const h = c.handPos(c.willie, 1); ballAt(c.scuff[0], h.add(v(0, 0.07, 0)), 0.05, f * 0.03); }
    const d = camAt(c, LK(-0.2 + t * 0.2, 1.8, 4.8 - t * 0.4), LK(-3.3, 1.3, 1.2), 46, 0.02);
    starAt(c, c.stars[0], f, K.scuffed, c.scuff[0].position.clone(), 0.12);
    return { set: 'links', focus: d, aperture: 0.4, shadowAt: LK(-3, 0, 1) }; } },
  // 12 macro: the scuffed ball turning in his fingers, rings on the nicks and dents
  { a: K.ball2, b: K.he, run(c, f) { c.preset('macro'); const a = K.ball2, t = U.ramp(f, a, K.he);
    stick(c, c.willie, f, LK(-3.0, 0, 1.0), -0.7, { arms: [0.3, 1.5], spreadR: -0.25, mouth: 'grin', eyeScale: 1.1, look: [0.3, -0.5], b0: 70 });
    const h = c.handPos(c.willie, 1); const B = h.clone().add(v(0, 0.075, 0)); ballAt(c.scuff[0], B, 0.05, 0.6 + f * 0.02);
    const camP = B.clone().add(v(0.17 - t * 0.03, 0.03, 0.17 - t * 0.03)); const d = camAt(c, camP, B, 38, 0, 0.02);
    const side = v(1, 0, 0).applyQuaternion(c.cam.quaternion), up = v(0, 1, 0).applyQuaternion(c.cam.quaternion), fwd = B.clone().sub(camP).normalize();
    ringAt(c, 0, f, K.nicks, B.clone().addScaledVector(side, -0.022).addScaledVector(up, 0.024).addScaledVector(fwd, -0.03), 0.02); ringAt(c, 1, f, K.dents, B.clone().addScaledVector(side, 0.025).addScaledVector(up, -0.016).addScaledVector(fwd, -0.03), 0.022);
    return { set: 'links', focus: d, aperture: 1.6, shadowAt: B }; } },
  // 13 "He swung—": low heroic angle, full swing, impact flash
  { a: K.he, b: K.watched, run(c, f) { c.preset('links'); const a = K.he, t = U.ramp(f, a, K.watched);
    golfer(c, c.willie, c.clubs[0], f, IMPACT2, TEE, Math.PI / 2, { mouth: f > IMPACT2 ? 'grin' : 'worried', brow: f > IMPACT2 ? 0 : -1, b0: 99 });
    if (f < IMPACT2) ballAt(c.scuff[0], TEE, 0.045, 0.6); else ballAt(c.scuff[0], SCUFF_PATH(U.ramp(f, IMPACT2, IMPACT2 + 54)), 0.045);
    starAt(c, c.star, f, IMPACT2, TEE, 0.3, 8); puffAt(c, f, IMPACT2, TEE.clone().setY(0.05), 6, 0.06);
    const d = camAt(c, LK(1.9 - t * 0.3, 0.4, 3.0 - t * 0.3), LK(-0.4, 1.2, -0.2), 54, 0.05);
    return { set: 'links', focus: d, aperture: 0.4, shadowAt: TEE, flash: f >= IMPACT2 && f < IMPACT2 + 2 ? 0.6 : 0, shake: f >= IMPACT2 && f < IMPACT2 + 8 ? 3 : 0 }; } },
  // 14 "and watched it soar": the camera chases the battered ball up into the sky, gold trail behind it
  { a: K.watched, b: K.twice + 2, run(c, f) { c.preset('air'); const a = K.watched, t = U.ramp(f, a, K.twice + 2); const u = U.ramp(f, IMPACT2, IMPACT2 + 54); const P = SCUFF_PATH(u);
    ballAt(c.scuff[0], P, 0.3, f * 0.3); trail(c, 1, SCUFF_PATH, u, 0.09);
    const d = camAt(c, P.clone().add(v(4.5 - t, -1.4 + t * 0.6, 7.5)), P.clone().add(v(0, 0.2, -0.5)), 40);
    return { set: 'links', focus: d, aperture: 0.35, shadowAt: P }; } },
  // 15 aerial: the old smooth ball's short trail vs the scuffed ball's — twice as far
  { a: K.twice + 2, b: K.those, run(c, f) { c.preset('wide'); const a = K.twice + 2, t = U.ramp(f, a, K.those); const u = U.ramp(f, IMPACT2, IMPACT2 + 54);
    trail(c, 0, SMOOTH_PATH, 1, 0.3); trail(c, 1, SCUFF_PATH, u, 0.3); ballAt(c.scuff[0], SCUFF_PATH(u), 0.7); ballAt(c.gutty[0], SMOOTH_PATH(1), 0.7);
    stick(c, c.willie, f, LK(-0.6, 0, -0.5), Math.PI, { arms: [2.8, 2.8], spreadL: 0.7, spreadR: 0.7, hop: Math.abs(Math.sin(f * 0.3)) * 0.2, mouth: 'grin', s: 1.6 });
    ringAt(c, 0, f, a, SMOOTH_PATH(1).add(v(0, 1.5, 0)), 3.5, '#ffffff'); if (u >= 1) ringAt(c, 1, f, IMPACT2 + 54, SCUFF_PATH(1).add(v(0, 1.5, 0)), 4.5, '#ffd23a');
    const d = camAt(c, LK(70 - t * 6, 46 - t * 4, -10 - t * 10), LK(0, 4, -62), 50);
    return { set: 'links', focus: d, aperture: 0.03, shadowAt: LK(0, 0, -60) }; } },
  // 16 "Those dents trapped a thin layer of": side view of the ball mid-flight with the air streaming past
  { a: K.those, b: K.turbulent, run(c, f) { c.preset('air'); const a = K.those, t = U.ramp(f, a, K.turbulent); const R = 0.5;
    ballAt(c.scuff[0], AIRP, R, f * 0.05); const fl = c.flows[0]; fl.visible = true; fl.position.copy(AIRP); fl.rotation.y = -Math.PI / 2; fl.scale.setScalar(R); fl.userData.update(f, 'dimple', { skin: U.ramp(f, K.trapped - 4, K.thin) });
    ringAt(c, 0, f, K.dents2, AIRP, R * 1.25, '#7af0ff');
    const d = camAt(c, AIRP.clone().add(v(4.8 - t * 1.2, 0.5, 0.4 - t * 0.3)), AIRP.clone().add(v(0, 0, 0.6)), 42);
    return { set: 'links', focus: d, aperture: 0.5, shadowAt: AIRP }; } },
  // 17 "turbulent air around the ball": orbit in close, the cyan skin of air swirling over the dents
  { a: K.turbulent, b: K.slashing, run(c, f) { c.preset('air'); const a = K.turbulent, t = U.ramp(f, a, K.slashing); const R = 0.5;
    ballAt(c.scuff[0], AIRP, R, f * 0.05); const fl = c.flows[0]; fl.visible = true; fl.position.copy(AIRP); fl.rotation.y = -Math.PI / 2; fl.scale.setScalar(R); fl.userData.update(f, 'dimple', { skin: 1 });
    const ang = -0.9 + t * 1.3; const d = camAt(c, AIRP.clone().add(v(Math.cos(ang) * 2.6, 0.6 - t * 0.3, Math.sin(ang) * 2.6)), AIRP, 44);
    return { set: 'links', focus: d, aperture: 0.6, shadowAt: AIRP }; } },
  // 18 smooth (top) vs dented (bottom): big tumbling wake vs a slim one; the drag arrow is slashed in half
  { a: K.slashing, b: K.makers, run(c, f) { c.preset('air'); const a = K.slashing, t = U.ramp(f, a, K.makers); const R = 0.42; const A = AIRP.clone().add(v(0, 1.25, 0)), B = AIRP.clone().add(v(0, -0.35, 0));
    ballAt(c.gutty[0], A, R, f * 0.05); ballAt(c.scuff[0], B, R, f * 0.05);
    [[0, A, 'smooth'], [1, B, 'dimple']].forEach(([i, P, m]) => { const fl = c.flows[i]; fl.visible = true; fl.position.copy(P); fl.rotation.y = -Math.PI / 2; fl.scale.setScalar(R); fl.userData.update(f + i * 40, m, { skin: i }); });
    const lenB = l(1.7, 0.85, U.easeOut(U.ramp(f, K.half - 4, K.half + 4)));
    arrowAt(c, 0, f, K.drag - 4, A.clone().add(v(0, 0, R * 1.2 + 1.7)), v(0, 0, 1), 1.7); arrowAt(c, 1, f, K.drag - 4, B.clone().add(v(0, 0, R * 1.2 + lenB)), v(0, 0, 1), lenB);
    starAt(c, c.star, f, K.half, B.clone().add(v(0, 0.1, R * 1.2 + lenB)), 0.35);
    const d = camAt(c, AIRP.clone().add(v(9, 0.0, 0.9)), AIRP.clone().add(v(0, -0.3, 0.8)), 38);
    return { set: 'links', focus: d, aperture: 0.4, shadowAt: AIRP }; } },
  // 19 "Ball makers immediately started": the workshop, makers hammering at the bench and the stump
  { a: K.makers, b: K.carving, run(c, f) { c.preset('shop'); const a = K.makers, t = U.ramp(f, a, K.carving);
    const tap = i => Math.max(0, Math.sin(f * 0.45 + i * 2)) * 1.1;
    stick(c, c.makers[1], f, SH(-1.2, 0, -2.75), 0, { arms: [0.9, 1.2 + tap(0)], spreadL: 0.25, mouth: 'smile', look: [0, -0.7], tilt: 0.3, b0: 40 }); const hp = c.handPos(c.makers[1], 1); c.hammers[0].visible = true; c.hammers[0].position.copy(hp); c.hammers[0].rotation.set(-1.4 + tap(0) * 0.8, 0, 0);
    ballAt(c.gutty[0], SH(-1.2, 0.915, -1.85), 0.045);
    stick(c, c.makers[2], f, SH(-3.6, 0, -4.6), 0.6, { arms: [1.0, 1.0 + tap(1)], mouth: 'smile', look: [0.4, -0.6], b0: 15 }); const hp2 = c.handPos(c.makers[2], 1); c.hammers[1].visible = true; c.hammers[1].position.copy(hp2); c.hammers[1].rotation.set(-1.3 + tap(1) * 0.8, 0.6, 0);
    stick(c, c.makers[0], f, SH(4.3, 0, -0.9), -Math.PI / 2, { arms: [0.5, 0.5], mouth: 'smile', b0: 80 });
    const d = camAt(c, SH(2.4 - t * 0.8, 2.6 - t * 0.3, 4.2 - t * 0.6), SH(-1.6, 1.0, -2.6), 52, -0.02);
    return { set: 'shop', focus: d * 0.9, aperture: 0.25, shadowAt: SH(-1, 0, -2) }; } },
  // 20 "carving patterns into every ball": close on the stump, each tap deepens the dimples
  { a: K.carving, b: K.sold - 4, run(c, f) { c.preset('shop'); const a = K.carving, t = U.ramp(f, a, K.sold - 4); const taps = [K.carving + 4, K.patterns, K.into, K.every2, K.ball4];
    const tp = taps.reduce((s, f0) => s + (f >= f0 ? 1 : 0), 0); const last = taps.filter(f0 => f >= f0).pop() ?? -99; const up = f < taps[0] ? E(f, a, taps[0]) : Math.min(1, (f - last) / 5) * (tp < 5 ? 1 : 0.2);
    stick(c, c.makers[1], f, SH(-1.2, 0, -2.75), 0, { arms: [0.9, 1.2 + up * 1.1], spreadL: 0.25, mouth: 'grin', look: [0, -0.8], tilt: 0.35, b0: 40 }); const hp = c.handPos(c.makers[1], 1); c.hammers[0].visible = true; c.hammers[0].position.copy(hp); c.hammers[0].rotation.set(-1.4 + up * 0.8, 0, 0);
    const BP = SH(-1.2, 0.915, -1.85); const deep = tp / 5; c.dimple[1].visible = true; ballAt(c.dimple[1], BP, 0.045, 0.4); ballAt(c.gutty[0], BP, 0.045 * (1.0 - deep * 0.028), 0);
    taps.forEach((f0, i) => { starAt(c, c.stars[i], f, f0, BP.clone().add(v(0.02 * (i - 2), 0.05, 0.03)), 0.06, 8); }); puffAt(c, f, last, BP.clone().add(v(0, 0.02, 0)), 5, 0.02);
    const d = camAt(c, SH(-0.95 + t * 0.05, 1.1, -1.3), BP.clone().add(v(0, 0.12, -0.2)), 44, 0, 0.02);
    return { set: 'shop', focus: d, aperture: 1.0, shadowAt: BP, shake: f >= last && f < last + 3 ? 1 : 0 }; } },
  // 21 "they sold": over the counter, ball for coin
  { a: K.sold - 4, b: K.today, run(c, f) { c.preset('shop'); const a = K.sold - 4, t = U.ramp(f, a, K.today); const sw = E(f, a + 4, a + 14);
    stick(c, c.makers[0], f, SH(4.3, 0, -0.4), -Math.PI / 2, { arms: [0.3, 1.2 + sw * 0.2], mouth: 'grin', b0: 30 }); ballAt(c.dimple[2], c.handPos(c.makers[0], 1).add(v(0, 0.06, 0)), 0.045, f * 0.05);
    stick(c, c.buyer, f, SH(2.4, 0, -0.4), Math.PI / 2, { arms: [0.3, 1.2 + sw * 0.2], mouth: 'grin', b0: 60 }); const ch = c.handPos(c.buyer, 1); c.coins[0].visible = true; c.coins[0].position.copy(ch.add(v(0, 0.05, 0))); c.coins[0].rotation.set(1.2, 0, 0);
    starAt(c, c.star, f, K.sold + 2, SH(3.35, 1.7, -0.4), 0.2);
    const d = camAt(c, SH(0.6 + t * 0.2, 2.0, 3.3 - t * 0.2), SH(3.35, 1.4, -0.5), 40);
    return { set: 'shop', focus: d, aperture: 0.4, shadowAt: SH(3.3, 0, -0.4), mblur: whip(c, f, a, K.today, false, true) }; } },
  // 22 WHIP to today: a modern range; a golfer smacks a perfectly smooth ball
  { a: K.today, b: K.half2, run(c, f) { c.preset('range'); const a = K.today, t = U.ramp(f, a, K.half2);
    golfer(c, c.pro, c.clubs[2], f, IMPACT3, RTEE, Math.PI / 2, { mouth: f > IMPACT3 ? 'grin' : 'smile', b0: 30 });
    const u = U.ramp(f, IMPACT3, IMPACT3 + 40); ballAt(c.smooth[1], f < IMPACT3 ? RTEE : RS_PATH(u), 0.045 + U.ramp(f, IMPACT3, IMPACT3 + 10) * 0.25); if (f >= IMPACT3) trail(c, 0, RS_PATH, u, 0.1);
    golfer(c, c.rangers[1], c.clubs[3], f + 23, 2000, RG(6, 0.36, 2.2), Math.PI / 2, { b0: 20, ground: 0.24 }); stick(c, c.rangers[0], f, RG(-6.2, 0.24, 3.0), 0.3, { arms: [0.3, 0.6], mouth: 'smile', b0: 5 });
    starAt(c, c.star, f, IMPACT3, RTEE, 0.3, 8);
    const d = camAt(c, RG(-2.6 + t * 0.5, 1.9, 4.2 - t * 1.0), RG(0.5, 1.0, -9), 50);
    return { set: 'range', focus: 5.5, aperture: 0.2, shadowAt: RG(0, 0, -3), mblur: whip(c, f, a, K.half2, true, false), flash: f >= IMPACT3 && f < IMPACT3 + 2 ? 0.4 : 0 }; } },
  // 23 "half as far": aerial over the range, the smooth ball stops by the 100 sign, a dimpled one sails to 200
  { a: K.half2, b: K.meaning, run(c, f) { c.preset('rwide'); const a = K.half2, t = U.ramp(f, a, K.meaning); const u = U.ramp(f, a - 4, a + 24);
    trail(c, 0, RS_PATH, 1, 0.45); ballAt(c.smooth[1], RS_PATH(1), 1.0); trail(c, 1, RD_PATH, u, 0.45); ballAt(c.dimple[3], RD_PATH(u), 1.0);
    ringAt(c, 0, f, a, RS_PATH(1).add(v(0, 2, 0)), 5, '#ffffff'); if (u >= 1) ringAt(c, 1, f, a + 24, RD_PATH(1).add(v(0, 2, 0)), 6, '#ffd23a');
    const d = camAt(c, RG(80 - t * 8, 70, 10 - t * 15), RG(0, 0, -110), 52);
    return { set: 'range', focus: d, aperture: 0.02, shadowAt: RG(0, 0, -100) }; } },
  // 24 "meaning a beat-up ball": golden macro of Willie's battered ball back on its sand tee
  { a: K.meaning, b: K.literally, run(c, f) { c.preset('macro'); const a = K.meaning, t = U.ramp(f, a, K.literally); ballAt(c.scuff[0], TEE, 0.045, 0.6 + f * 0.004);
    stick(c, c.willie, f, LK(0.3, 0, -1.4), -0.3, { arms: [0.2, 0.2], mouth: 'smile', look: [0, -0.6], b0: 20 });
    starAt(c, c.stars[0], f, K.beat, TEE.clone().add(v(0.03, 0.045, 0.02)), 0.012); starAt(c, c.stars[1], f, K.ball6, TEE.clone().add(v(-0.03, 0.03, 0.03)), 0.01);
    const d = camAt(c, TEE.clone().add(v(0.06, 0.05 - t * 0.02, 0.3 - t * 0.12)), TEE.clone().add(v(0, 0.02, 0)), 38, 0, 0.02);
    return { set: 'links', focus: d, aperture: 1.6, shadowAt: TEE }; } },
  // 25 "literally invented modern golf": Willie holds the ball high, the camera rises over the links to the sea
  { a: K.literally, b: DURATION, run(c, f) { c.preset('links'); const a = K.literally, t = U.ramp(f, a, DURATION); const raise = E(f, a, a + 10);
    stick(c, c.willie, f, LK(0, 0, -1), 0.3, { arms: [0.4, 0.5 + raise * 2.5], spreadR: 0.1, mouth: 'grin', hop: f > K.modern ? Math.abs(Math.sin((f - K.modern) * 0.3)) * 0.15 : 0, b0: 50 });
    clubOnShoulder(c, c.clubs[0], c.willie, 0); const h = c.handPos(c.willie, 1); ballAt(c.scuff[0], h.add(v(0, 0.08, 0)), 0.06, f * 0.05);
    [K.invented, K.modern, K.golf4, K.golf4 + 8].forEach((f0, i) => starAt(c, c.stars[i], f, f0, c.scuff[0].position.clone().add(v((i - 1.5) * 0.25, 0.15 + (i % 2) * 0.12, 0)), 0.18, 12));
    oldGolfers(c, f, a);
    const k = U.smoother(U.ramp(f, K.modern - 10, DURATION)); const d = camAt(c, LK(2.2 + k * 4, 1.9 + k * 7, 4.2 + k * 8), L(LK(0, 1.9, -1), LK(0, 1.4, -10), k), 46);
    return { set: 'links', focus: d * 0.95, aperture: 0.35 * (1 - k) + 0.05, shadowAt: LK(0, 0, -2), fade: U.ramp(f, DURATION - 8, DURATION) }; } },
];
