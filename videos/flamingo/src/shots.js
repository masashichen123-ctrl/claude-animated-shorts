import * as THREE from 'three';
import * as U from './util.js';
import { LAKE, ZOO, PINK, GREY, PALE, WATER_Y } from './sets.js';
import { K, DUR } from './k.js';

export const DURATION = DUR;
const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const l = (a, b, t) => a + (b - a) * t;
const P = (x, y, z) => LAKE.clone().add(v(x, y, z)), Z = (x, y, z) => ZOO.clone().add(v(x, y, z));
const col = (a, b, t) => new THREE.Color(a).lerp(new THREE.Color(b), Math.max(0, Math.min(1, t))).getStyle();
function camAt(c, pos, look, fov, roll = 0) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; c.cam.near = 0.05; return c.cam.position.distanceTo(look); }
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); return pos.clone().add(v(0, 2.02 * (st.s ?? 1) * p.userData.base, 0)); }
// flamingo k at pos, facing ry; returns head-ish point
function bird(c, k, f, pos, ry, st = {}) { const b = c.flock[k]; b.visible = true; b.position.copy(pos); b.rotation.y = ry; c.poseFlamingo(b, f, { blink: blinkAt(f, st.b0 ?? 11 + k * 13), ph: k * 1.7, ...st }); if (st.color) b.userData.feather.color.set(st.color); return pos.clone().add(v(0, 2.0 * (st.s ?? 1), 0)); }
function chick(c, k, f, pos, ry, st = {}) { const ch = c.chicks[k]; ch.visible = true; ch.position.copy(pos); ch.rotation.y = ry; c.poseChick(ch, f, { blink: blinkAt(f, st.b0 ?? 40), ...st }); return pos.clone().add(v(0, 0.75 * (st.s ?? 1), 0)); }
function starAt(c, s, f, f0, pos, size = 0.3, dur = 9) { const k = U.ramp(f, f0, f0 + dur); if (f < f0 || k >= 1) return; s.visible = true; s.position.copy(pos); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.2); s.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, i, f, f0, pos, size, cl = '#ff3b2a', f1 = 1e9) { if (f < f0 || f >= f1) return; const r = c.rings[i]; const k = ((f - f0) % 24) / 24; r.visible = true; r.material.color.set(cl); r.material.emissive.set(cl); r.position.copy(pos); r.quaternion.copy(c.cam.quaternion); r.scale.setScalar(size * (1 + k * 0.4) * Math.max(0.03, U.easeOut(U.ramp(f, f0, f0 + 6)))); r.material.opacity = 1 - k * 0.7; }
function arrowAt(c, i, f, f0, tip, dir, len, grow = 7) { if (f < f0) return; const a = c.arrows[i]; a.visible = true; const d = dir.clone().normalize(); const k = Math.max(0.03, U.easeOut(U.ramp(f, f0, f0 + grow))); a.quaternion.setFromUnitVectors(v(0, 1, 0), d); a.scale.set(len, len * k, len); a.position.copy(tip).addScaledVector(d, -len * k); }
function puffAt(c, f, f0, pos, n = 6, size = 0.25, i0 = 0, life = 18) { if (f < f0) return; const k = U.ramp(f, f0, f0 + life); if (k >= 1) return; for (let i = 0; i < n; i++) { const p = c.puffs[i0 + i]; if (!p) return; p.visible = true; const a = i / n * Math.PI * 2; p.position.copy(pos).add(v(Math.cos(a) * size * 2.2 * U.easeOut(k), size * 0.6 + k * size * 3, Math.sin(a) * size * 2.2 * U.easeOut(k))); p.scale.setScalar(size * (1 - k) * (0.8 + (i % 3) * 0.2)); } }
function sparkle(c, f, center, rad, n = 6, i0 = 0, size = 0.18) { for (let i = 0; i < n; i++) { const s = c.sparkles[i0 + i]; if (!s) return; const ph = (f * 0.07 + i * 0.37) % 1; s.visible = true; const a = i * 2.4 + f * 0.02; s.position.copy(center).add(v(Math.cos(a) * rad, Math.sin(a * 1.3) * rad * 0.6, Math.sin(a) * rad * 0.3)); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.1 + i); s.scale.setScalar(size * Math.sin(ph * Math.PI)); } }
function ripple(c, f, i, pos, size = 0.6, per = 30, off = 0) { const r = c.ripples[i]; const k = ((f + off) % per) / per; r.visible = true; r.position.copy(pos); r.position.y = WATER_Y + 0.02 + LAKE.y; r.scale.setScalar(size * (0.3 + k)); r.material.opacity = 0.8 * (1 - k); }
function heartAt(c, i, f, f0, pos, size = 0.25) { if (f < f0) return; const h = c.hearts[i]; const k = U.ramp(f, f0, f0 + 24); if (k >= 1) return; h.visible = true; h.position.copy(pos).add(v(0, k * 0.6, 0)); h.quaternion.copy(c.cam.quaternion); h.scale.setScalar(size * Math.sin(Math.min(1, k * 3) * Math.PI / 2) * (1 - k * k)); }
// a loose wading flock in the background
function flockBack(c, f, O, from, n, colr, walk = 0.6) { for (let k = from; k < from + n && k < 9; k++) { const j = k - from; bird(c, k, f, O.clone().add(v(-3.6 + j * 1.45 + (j % 2) * 0.3, 0, -6 - (j % 3) * 2.2 + Math.sin(f * 0.01 + j) * 0.2)), 1.3 + (j % 2) * 0.5, { walk: j % 3 === 0 ? walk : 0, dip: j % 3 === 1 ? 0.8 : 0, oneLeg: j % 3 === 2, color: colr }); } }

const NEST = P(6, 0.45, 18);

export const SHOTS = [
  // 1 HOOK "Why are flamingos pink?": low golden hero on a flamingo balancing on one leg, flock behind, slow push
  { a: 0, b: K.heres, run(c, f) { c.preset('gold'); const t = U.ramp(f, 0, K.heres);
    const H = bird(c, 0, f, P(0, 0, 4), 0.5, { oneLeg: true, turn: 0.4 * Math.sin(f * 0.04), nod: -0.1 + 0.15 * U.kick(f, K.pink, 8), eyeScale: 1 + 0.15 * U.kick(f, K.pink, 8), b0: 20 });
    flockBack(c, f, P(0, 0, 0), 1, 6, PINK);
    ripple(c, f, 0, P(0.1, 0, 4.1), 0.5, 40); ripple(c, f, 1, P(0.1, 0, 4.1), 0.5, 40, 20);
    starAt(c, c.stars[0], f, K.pink, H.clone().add(v(0.7, 0.4, 0)), 0.35); starAt(c, c.stars[1], f, K.pink + 3, H.clone().add(v(-0.75, 0.1, 0)), 0.25); sparkle(c, f, P(0, 1.6, 4), 1.2, 6, 0, 0.12);
    const cp = P(1.5 - t * 0.35, 0.95 + t * 0.15, 8.3 - t * 0.9); const d = camAt(c, cp, P(0.1, 1.5, 4), 46, 0.02); return { set: 'lake', focus: d, aperture: 0.12, shadowAt: P(0, 0, 3) }; } },
  // 2 "Here's the strange part: they hatch grey.": the egg on a nest mound cracks, the lid pops, a grey chick peeks out
  { a: K.heres, b: K.a, run(c, f) { c.preset('warm'); const a = K.heres, t = U.ramp(f, a, K.a); const crack = f >= K.strange, pop = E(f, K.hatch - 2, K.hatch + 5);
    const eg = c.egg; eg.visible = true; eg.position.copy(NEST); eg.rotation.z = crack && pop < 0.1 ? 0.08 * Math.sin(f * 1.4) : 0; eg.userData.cracks.forEach((z, i) => z.visible = f >= K.strange + i * 2);
    eg.userData.top.position.set(0.25 * pop, 0.26 + 0.5 * Math.sin(pop * Math.PI * 0.8), 0); eg.userData.top.rotation.z = -1.6 * pop;
    if (f >= K.hatch) chick(c, 0, f, NEST.clone().add(v(0, -0.32 + 0.22 * E(f, K.hatch, K.hatch + 6), 0)), 0.25, { s: 0.75, eyeScale: 1.2, nod: -0.15, turn: 0.2 * Math.sin(f * 0.2) });
    puffAt(c, f, K.hatch, NEST.clone().add(v(0, 0.35, 0)), 6, 0.08, 0, 14); starAt(c, c.stars[0], f, K.grey, NEST.clone().add(v(0.45, 0.75, 0)), 0.2); ringAt(c, 0, f, K.grey, NEST.clone().add(v(0, 0.45, 0.05)), 0.42, '#9a9aa8');
    const cp = NEST.clone().add(v(0.55 + t * 0.15, 0.75, 2.7 - t * 0.3)); const d = camAt(c, cp, NEST.clone().add(v(-0.25, 0.55, 0)), 44); return { set: 'lake', focus: cp.distanceTo(NEST), aperture: 0.3, shadowAt: NEST }; } },
  // 3 "A baby flamingo is a fluffy grey puffball.": the puffball chick hops on the mound, mum's pink legs beside it
  { a: K.a, b: K.the2, run(c, f) { c.preset('warm'); const a = K.a, t = U.ramp(f, a, K.the2);
    const hd = chick(c, 0, f, NEST.clone().add(v(0, 0, 0)), 0.3 + 0.2 * Math.sin(f * 0.06), { hop: 0.05, wiggle: 0.15 * E(f, K.fluffy, K.fluffy + 6), eyeScale: 1.1, b0: 12 });
    bird(c, 0, f, NEST.clone().add(v(-0.9, -0.45, -3.4)), 0.6, { nod: 0.45, turn: 0.35, b0: 60 });
    sparkle(c, f, hd.clone().add(v(0, -0.2, 0)), 0.5, 6, 0, 0.08); heartAt(c, 0, f, K.puffball, hd.clone().add(v(0.35, 0.15, 0)), 0.16); starAt(c, c.stars[0], f, K.grey2, hd.clone().add(v(-0.4, 0.1, 0)), 0.14);
    const cp = NEST.clone().add(v(0.9 - t * 0.2, 0.85, 2.3 - t * 0.2)); const d = camAt(c, cp, NEST.clone().add(v(-0.05, 0.62, 0)), 46); return { set: 'lake', focus: cp.distanceTo(NEST), aperture: 0.35, shadowAt: NEST }; } },
  // 4 "The pink comes from what it eats.": thought bubble over the chick: a shrimp inside; the chick licks its beak
  { a: K.the2, b: K.flamingos2, run(c, f) { c.preset('warm'); const a = K.the2, t = U.ramp(f, a, K.flamingos2);
    const hd = chick(c, 0, f, NEST.clone(), -0.2, { nod: -0.25, eyeScale: 1 + 0.25 * E(f, K.eats - 2, K.eats + 3), turn: 0.1, b0: 70 });
    const bb = c.bubble; bb.visible = true; const bp = hd.clone().add(v(0.32, 0.45, 0)); bb.position.copy(bp); bb.quaternion.copy(c.cam.quaternion); bb.scale.setScalar(0.3 * U.pop(f, K.pink2 - 2, 8));
    const sh = c.shrimp[0]; sh.visible = f >= K.pink2 + 2; sh.position.copy(bp).add(v(0.04, 0.02, 0.14)); sh.rotation.set(0.3, 0.2 * Math.sin(f * 0.1), 0.4); sh.scale.setScalar(1.0 * U.pop(f, K.pink2 + 2, 7));
    const s2 = c.shrimp[1]; s2.visible = f >= K.what; s2.position.copy(bp).add(v(-0.13, -0.04, 0.14)); s2.rotation.set(-0.2, 0.2 * Math.sin(f * 0.1 + 1), -0.6); s2.scale.setScalar(0.8 * U.pop(f, K.what, 7));
    starAt(c, c.stars[0], f, K.eats, bp.clone().add(v(0.28, 0.22, 0)), 0.14);
    const cp = NEST.clone().add(v(-0.4 + t * 0.15, 1.0, 2.6 - t * 0.2)); const d = camAt(c, cp, NEST.clone().add(v(0.05, 0.85, 0)), 46); return { set: 'lake', focus: cp.distanceTo(NEST), aperture: 0.3, shadowAt: NEST }; } },
  // 5 "Flamingos wade through salty lakes,": wide over the turquoise lake, the flock wading in a line, salt crust behind
  { a: K.flamingos2, b: K.flip, run(c, f) { c.preset('day'); const a = K.flamingos2, t = U.ramp(f, a, K.flip);
    for (let k = 0; k < 7; k++) { const x = -2.7 + k * 0.8 + (f - a) * 0.006, z = -2 - (k % 3) * 1.4 - k * 0.3; bird(c, k, f, P(x, 0, z), Math.PI / 2 - 0.2, { walk: 1, ph: k * 1.3 }); if (k < 6) ripple(c, f, k, P(x, 0, z), 0.55, 24, k * 5); }
    starAt(c, c.stars[0], f, K.salty, P(3.5, 2.8, -6), 0.4);
    const cp = P(0.6 - t * 0.4, 2.3, 9.5 - t * 0.6); const d = camAt(c, cp, P(0, 1.1, -3.5), 52); return { set: 'lake', focus: d, aperture: 0.08, shadowAt: P(0, 0, -3) }; } },
  // 6 "flip their heads upside down,": medium on one flamingo, the neck swings down and the head turns upside down in the water
  { a: K.flip, b: K.and, run(c, f) { c.preset('day'); const a = K.flip, t = U.ramp(f, a, K.and); const dip = E(f, K.their - 2, K.down);
    const B = P(0.3, 0, 1.5); bird(c, 0, f, B, 1.25, { dip, eyeScale: 1.15, b0: 90 });
    bird(c, 1, f, P(-0.9, 0, -2.8), 1.0, { dip: 0.9 }); bird(c, 2, f, P(2.6, 0, -2.4), -0.3, { walk: 0.6 });
    ripple(c, f, 0, B.clone().add(v(1.0, 0, 0)), 0.45, 18); ripple(c, f, 1, B.clone().add(v(1.0, 0, 0)), 0.45, 18, 9);
    arrowAt(c, 0, f, K.upside - 2, B.clone().add(v(1.25, 1.05, 0.3)), v(0, -1, 0.15), 0.6);
    const cp = P(1.1 + t * 0.3, 1.45, 8.2 - t * 0.4); const d = camAt(c, cp, P(1.0, 1.0, 1.5), 46); return { set: 'lake', focus: cp.distanceTo(B), aperture: 0.2, shadowAt: B }; } },
  // 7 "and strain out tiny shrimp and algae.": low close at the waterline, shrimp and algae drift into the upside-down beak
  { a: K.and, b: K.those, run(c, f) { c.preset('day'); const a = K.and, t = U.ramp(f, a, K.those);
    const B = P(0.3, 0, 1.5); bird(c, 0, f, B, 1.25, { dip: 1, b0: 90 }); c.flock[0].updateMatrixWorld(true); const bk = new THREE.Vector3(); c.flock[0].userData.head.getWorldPosition(bk);
    c.shrimp.forEach((s, i) => { if (i > 9) return; const ph = ((f - a) * 0.025 + i * 0.13) % 1; s.visible = f >= K.tiny - 6 + i; const ang = i * 2.1; const r0 = 0.9 * (1 - ph); s.position.copy(bk).add(v(Math.cos(ang) * r0, -0.02 + Math.sin(i) * 0.04, Math.sin(ang) * r0 * 0.6)); s.position.y = Math.max(s.position.y, LAKE.y + WATER_Y + 0.03); s.rotation.set(0, ang + f * 0.1, 0.3); s.scale.setScalar(0.9 * Math.min(1, (1 - ph) * 4)); });
    c.algae.forEach((g, i) => { const ph = ((f - a) * 0.03 + i * 0.071) % 1; g.visible = f >= K.algae - 4; const ang = i * 2.6 + 1; const r0 = 0.8 * (1 - ph); g.position.copy(bk).add(v(Math.cos(ang) * r0, 0, Math.sin(ang) * r0 * 0.6)); g.position.y = LAKE.y + WATER_Y + 0.04; g.scale.setScalar(1.4 * Math.min(1, (1 - ph) * 4)); });
    starAt(c, c.stars[0], f, K.shrimp, bk.clone().add(v(0.5, 0.45, 0.2)), 0.18); starAt(c, c.stars[1], f, K.algae, bk.clone().add(v(-0.5, 0.4, 0.2)), 0.16);
    const cp = bk.clone().add(v(0.5 - t * 0.1, 0.95, 2.7 - t * 0.2)); const d = camAt(c, cp, bk.clone().add(v(0, 0.35, 0)), 46); return { set: 'lake', focus: d, aperture: 0.3, shadowAt: bk }; } },
  // 8 "Those are packed with the same kind of orange pigment that makes carrots orange.": the keeper holds up a shrimp and a carrot, orange dust links them
  { a: K.those, b: K.their2, run(c, f) { c.preset('warm'); const a = K.those, t = U.ramp(f, a, K.their2); const up = E(f, K.carrots - 6, K.carrots + 2);
    const hd = stick(c, c.keeper, f, P(-0.6, 0, 7.5), 0.25, { arms: [l(0.5, 1.4, up), 1.4], spreadL: 0.1, spreadR: 0.1, mouth: f > K.orange ? 'grin' : 'oh', look: [0.4 * Math.sin(f * 0.08), 0.1], b0: 8 });
    c.keeper.updateMatrixWorld(true); const hR = c.handPos(c.keeper, 1), hL = c.handPos(c.keeper, 0);
    const sh = c.shrimp[0]; sh.visible = true; sh.position.copy(hR).add(v(0, 0.12, 0.08)); sh.rotation.set(0.2, 0.3 + Math.sin(f * 0.2) * 0.2, 0.4); sh.scale.setScalar(1.6 * (1 + 0.15 * U.kick(f, K.packed, 6)));
    const cr = c.carrot; cr.visible = f >= K.carrots - 6; cr.position.copy(hL).add(v(0, 0.2, 0.08)); cr.rotation.set(0, 0, 0.5); cr.scale.setScalar(0.9 * U.pop(f, K.carrots - 6, 8));
    c.dust.forEach((d, i) => { if (f < K.orange) return; const k = ((f * 0.02 + i / 16) % 1); d.visible = true; const p0 = sh.position, p1 = cr.visible ? cr.position : p0; d.position.copy(p0).lerp(p1, i % 2 ? k : 1 - k).add(v(0, Math.sin(k * Math.PI) * 0.35, 0.05)); d.scale.setScalar(1.6); });
    ringAt(c, 0, f, K.pigment, sh.position.clone(), 0.32, '#ff8a2a', K.makes); starAt(c, c.stars[0], f, K.orange2, cr.visible ? cr.position.clone().add(v(-0.2, 0.45, 0)) : hd, 0.22);
    bird(c, 1, f, P(0.5, 0, 4.2), -0.4, { oneLeg: true, b0: 30 }); bird(c, 2, f, P(-1.8, 0, 3.0), 0.6, { dip: 0.8 });
    const cp = P(-0.3 + t * 0.2, 2.0, 12.2 - t * 0.5); const d = camAt(c, cp, P(-0.4, 1.7, 7.5), 46); return { set: 'lake', focus: d, aperture: 0.2, shadowAt: P(0, 0, 7) }; } },
  // 9 "Their bodies pull the color out and pack it into every new feather.": orange dust spirals into a pale flamingo, it blooms pink
  { a: K.their2, b: K.it3, run(c, f) { c.preset('gold'); const a = K.their2, t = U.ramp(f, a, K.it3); const g = E(f, K.pack - 4, K.feather + 6);
    const B = P(0, 0, 3); const H = bird(c, 0, f, B, 0.45, { color: col(PALE, PINK, g), eyeScale: 1 + 0.2 * g, flap: 0.35 * U.kick(f, K.feather, 10), b0: 15 });
    c.dust.forEach((d, i) => { const k = ((f - a) * 0.03 + i / 16) % 1; d.visible = f < K.feather + 4; const ang = i * 0.9 + f * 0.12; d.position.copy(B).add(v(Math.cos(ang) * 1.1 * (1 - k), 1.2 + k * 0.3 + Math.sin(i) * 0.2, Math.sin(ang) * 1.1 * (1 - k))); d.scale.setScalar(1.5 * (1 - k * 0.6)); });
    sparkle(c, f, B.clone().add(v(0, 1.35, 0)), 0.8, f >= K.feather ? 8 : 0, 0, 0.16); starAt(c, c.stars[0], f, K.feather, H.clone().add(v(0.6, 0.0, 0)), 0.3); starAt(c, c.stars[1], f, K.every, H.clone().add(v(-0.7, -0.4, 0)), 0.22);
    flockBack(c, f, P(0.5, 0, -3), 1, 4, PINK, 0.4);
    const cp = P(1.3 - t * 0.3, 1.5, 7.6 - t * 0.5); const d = camAt(c, cp, P(0.1, 1.35, 3), 46); return { set: 'lake', focus: d, aperture: 0.15, shadowAt: B }; } },
  // 10 "It takes about two years to turn fully pink.": year cards pop; the chick-sized bird grows into a full pink flamingo
  { a: K.it3, b: K.stop, run(c, f) { c.preset('warm'); const a = K.it3, t = U.ramp(f, a, K.stop); const g = E(f, K.two, K.pink3 + 4);
    const B = P(0.4, 0, 3.0); const H = bird(c, 0, f, B, 0.35, { s: l(0.55, 1, g), color: col(GREY, PINK, g * 1.1 - 0.05), eyeScale: 1 + 0.15 * U.kick(f, K.pink3, 8), b0: 33 });
    const yi = f < K.years + 6 ? 0 : 1; if (f >= K.two - 2) { const yc = c.yearCards[yi]; yc.visible = true; yc.position.copy(P(0.05, 2.95, 3.3)); yc.quaternion.copy(c.cam.quaternion); yc.rotateZ(0.06); yc.scale.setScalar(U.pop(f, yi ? K.years + 6 : K.two - 2, 7)); }
    starAt(c, c.stars[0], f, K.pink3, H.clone().add(v(0.55, 0.15, 0)), 0.3); sparkle(c, f, B.clone().add(v(0, 1.3, 0)), 0.8, f >= K.fully ? 6 : 0, 0, 0.14);
    bird(c, 1, f, P(-1.7, 0, -2.6), 0.8, { oneLeg: true }); bird(c, 2, f, P(3.2, 0, -2.5), -0.5, { dip: 0.8 });
    const cp = P(0.6 - t * 0.2, 1.55, 8.3 - t * 0.4); const d = camAt(c, cp, P(0.0, 1.45, 3), 46); return { set: 'lake', focus: d, aperture: 0.15, shadowAt: B }; } },
  // 11 "Stop eating it, and they fade.": the bird turns its beak up at the shrimp, and its pink drains away
  { a: K.stop, b: K.thats, run(c, f) { c.preset('day'); const a = K.stop, t = U.ramp(f, a, K.thats); const fd = E(f, K.they2 - 2, K.thats + 6);
    const B = P(0, 0, 3); const H = bird(c, 0, f, B, 0.3 + 0.6 * E(f, K.stop, K.eating), { color: col(PINK, PALE, fd), nod: -0.35 * E(f, K.stop, K.eating), brow: -0.6 * fd, eyeScale: 1 - 0.1 * fd, b0: 25 });
    c.shrimp.forEach((s, i) => { if (i > 4) return; s.visible = true; s.position.copy(B).add(v(-0.5 + i * 0.22, LAKE.y + WATER_Y + 0.05, 0.8 + (i % 2) * 0.2)); s.rotation.set(0, i, 0.3); s.scale.setScalar(0.9); });
    ringAt(c, 0, f, K.stop, B.clone().add(v(-0.05, WATER_Y + 0.08, 0.9)), 0.32, '#ff3b2a', K.and4); arrowAt(c, 0, f, K.fade, H.clone().add(v(0.75, -0.7, 0)), v(0, -1, 0), 0.6);
    const cp = P(0.9 - t * 0.2, 1.4, 7.0 - t * 0.4); const d = camAt(c, cp, P(0.0, 1.35, 3), 46); return { set: 'lake', focus: d, aperture: 0.15, shadowAt: B }; } },
  // 12 "That's why zoos add color to their food,": the zoo; the keeper shakes COLOR into the bowl, the food turns orange
  { a: K.thats, b: K.or, run(c, f) { c.preset('warm'); const a = K.thats, t = U.ramp(f, a, K.or); const shake = E(f, K.add - 4, K.add + 2), fc = E(f, K.color2, K.food + 6);
    const BW = Z(1.0, 0.04, 4.4); const bw = c.bowl; bw.visible = true; bw.position.copy(BW); bw.userData.food.color.set(col('#b88a5a', '#f07a3a', fc));
    const hd = stick(c, c.keeper, f, Z(1.9, 0, 4.9), -1.2, { arms: [0.3, l(0.4, 1.7, shake) + 0.2 * Math.sin(f * 1.3) * shake], lean: 0.15 * shake, mouth: 'grin', look: [0.3, -0.5], b0: 50 });
    c.keeper.updateMatrixWorld(true); const hp = c.handPos(c.keeper, 1); const sk = c.shaker; sk.visible = true; sk.position.copy(hp).add(v(-0.05, -0.05, 0.1)); sk.rotation.set(0, -0.6, 2.4 * shake + 0.25 * Math.sin(f * 1.3) * shake); sk.scale.setScalar(0.85);
    c.dust.forEach((d, i) => { if (shake < 0.6 || f > K.or - 2) return; const k = ((f * 0.06 + i / 16) % 1); d.visible = true; d.position.copy(sk.position).lerp(BW.clone().add(v(0, 0.3, 0)), k).add(v(Math.sin(i * 3) * 0.08, 0, Math.cos(i * 3) * 0.08)); d.scale.setScalar(1.3); });
    bird(c, 0, f, Z(0.0, 0, 3.0), 1.0, { nod: 0.4, turn: 0.4, eyeScale: 1.2, b0: 70 }); bird(c, 1, f, Z(-0.4, 0, 0.2), 0.9, { b0: 40 }); for (let k = 2; k < 6; k++) bird(c, k, f, Z(-2.2 + k * 1.1, 0, -3 - (k % 2) * 1.5), 0.6 + k, { dip: k % 2 ? 0.8 : 0 });
    starAt(c, c.stars[0], f, K.color2, BW.clone().add(v(0.5, 0.8, 0)), 0.22); ringAt(c, 0, f, K.food, BW.clone().add(v(0, 0.35, 0)), 0.55, '#ffd23a');
    const cp = Z(0.6 + t * 0.2, 2.9, 10.6 - t * 0.5); const d = camAt(c, cp, Z(1.4, 1.2, 3.8), 50); return { set: 'zoo', focus: d, aperture: 0.15, shadowAt: Z(0.5, 0, 3.5) }; } },
  // 13 "or the whole flock slowly turns pale.": without it, the zoo flock drains to a washed-out pink, the kid gasps
  { a: K.or, b: K.so, run(c, f) { c.preset('day'); const a = K.or, t = U.ramp(f, a, K.so); const fd = E(f, K.slowly - 4, K.pale + 6);
    for (let k = 0; k < 7; k++) { const x = -2.4 + k * 0.8, z = -1.0 - (k % 2) * 1.6; bird(c, k, f, Z(x, 0, z), 0.4 - k * 0.12, { color: col(PINK, PALE, fd * (0.85 + (k % 3) * 0.07)), oneLeg: k % 3 === 0, dip: k % 3 === 1 ? 0.6 : 0, brow: -0.4 * fd, b0: k * 9 }); }
    const hd = stick(c, c.kid, f, Z(1.7, 0, 4.4), -2.7, { arms: [l(0.2, 2.4, fd), l(0.2, 2.4, fd)], mouth: fd > 0.4 ? 'oh' : 'smile', eyeScale: 1 + 0.3 * fd, b0: 12 });
    starAt(c, c.stars[0], f, K.pale, Z(0, 3.2, -1.5), 0.35);
    const cp = Z(3.6 - t * 0.4, 2.2, 10.4 - t * 0.6); const d = camAt(c, cp, Z(0.2, 1.4, 0.2), 50); return { set: 'zoo', focus: d, aperture: 0.1, shadowAt: Z(0, 0, 1) }; } },
  // 14 "So a flamingo is pink for one simple reason:": back at the lake, the bright pink flamingo struts to camera
  { a: K.so, b: K.it5, run(c, f) { c.preset('gold'); const a = K.so, t = U.ramp(f, a, K.it5); const w = E(f, a, K.simple);
    const B = P(0.4, 0, l(1.5, 3.6, w)); const H = bird(c, 0, f, B, 0.15, { walk: w > 0.02 && w < 0.98 ? 1 : 0, eyeScale: 1 + 0.15 * U.kick(f, K.pink4, 8), b0: 22 });
    flockBack(c, f, P(0.6, 0, -1.5), 1, 5, PINK, 0.5); ripple(c, f, 0, B, 0.5, 20); ripple(c, f, 1, B, 0.5, 20, 10);
    starAt(c, c.stars[0], f, K.pink4, H.clone().add(v(0.6, 0.2, 0)), 0.3); starAt(c, c.stars[1], f, K.one, H.clone().add(v(-0.6, 0.3, 0)), 0.25); sparkle(c, f, H.clone().add(v(0, -0.5, 0)), 0.9, 6, 0, 0.14);
    const cp = P(1.0 - t * 0.2, 1.4, 8.8 - t * 0.5); const d = camAt(c, cp, P(0.3, 1.4, 3.0), 46); return { set: 'lake', focus: cp.distanceTo(B), aperture: 0.15, shadowAt: B }; } },
  // 15 "it really is what it eats.": the flamingo gulps a shrimp, hearts pop, crane up over the pink flock at sunset
  { a: K.it5, b: DUR, run(c, f) { c.preset('warm'); const a = K.it5, k = E(f, a, DUR);
    const B = P(0.4, 0, 3.6); const dip = E(f, a, a + 8) * (1 - E(f, K.eats2 - 3, K.eats2 + 3)); const H = bird(c, 0, f, B, 0.15, { dip, hop: 0.06 * U.kick(f, K.eats2 + 2, 9), eyeScale: 1.2, b0: 30 });
    for (let j = 1; j < 9; j++) bird(c, j, f, P(-2.0 + (j - 1) * 0.58, 0, 1.0 - (j % 3) * 1.4), 0.2 + j * 0.4, { oneLeg: j % 3 === 0, dip: j % 3 === 1 ? 0.7 : 0, walk: j % 3 === 2 ? 0.5 : 0 });
    heartAt(c, 0, f, K.eats2, H.clone().add(v(0.5, 0.2, 0)), 0.3); heartAt(c, 1, f, K.eats2 + 6, H.clone().add(v(-0.5, 0.4, 0)), 0.24); starAt(c, c.stars[0], f, K.really, H.clone().add(v(0.7, 0.6, 0)), 0.3);
    const cp = P(l(1.0, 2.6, k), l(1.5, 3.3, k), l(8.6, 11.6, k)); const d = camAt(c, cp, P(l(0.3, -0.2, k), l(1.4, 1.5, k), l(3.4, 1.2, k)), 46); return { set: 'lake', focus: d, aperture: 0.15 * (1 - k), shadowAt: P(0, 0, 2) }; } },
];
