import * as THREE from 'three';
import * as U from './util.js';
import { CAB, GATE, LAB, SKY } from './sets.js';
import { K, DUR } from './k.js';

export const DURATION = DUR;
const v = (x, y, z) => new THREE.Vector3(x, y, z);
const E = (f, a, b) => U.smoother(U.ramp(f, a, b));
const L = (a, b, t) => a.clone().lerp(b, t);
const l = (a, b, t) => a + (b - a) * t;
const A = (o, x, y, z) => o.clone().add(v(x, y, z));
const rotY = (p, ry) => p.clone().applyAxisAngle(v(0, 1, 0), ry);
const Cb = (x, y, z) => A(CAB, x, y, z), G = (x, y, z) => A(GATE, x, y, z), Lb = (x, y, z) => A(LAB, x, y, z), S = (x, y, z) => A(SKY, x, y, z);
function camAt(c, pos, look, fov, roll = 0, near = 0.05) { c.cam.position.copy(pos); c.cam.up.set(0, 1, 0); c.cam.lookAt(look); if (roll) c.cam.rotateZ(roll); c.cam.fov = fov; c.cam.near = near; return c.cam.position.distanceTo(look); }
function whip(c, f, a, b, inn = true, out = true) { let k = 0; if (out && f >= b - 6) k = U.ramp(f, b - 6, b); if (inn && f < a + 6) k = -(1 - U.ramp(f, a, a + 6)); if (!k) return 0; c.cam.rotateY(-k * Math.abs(k) * 0.55); return Math.abs(k) * 1.2; }
function blinkAt(f, b0) { const d = (f - b0) % 97; return d >= 0 && d < 4 ? (d < 1 || d > 2 ? 0.6 : 1) : 0; }
function stick(c, p, f, pos, ry, st = {}) { p.visible = true; p.position.copy(pos); p.rotation.y = ry; c.poseStick(p, f, { blink: blinkAt(f, st.b0 ?? 23), ...st }); }
function starAt(c, s, f, f0, pos, size = 0.3, dur = 9) { const k = U.ramp(f, f0, f0 + dur); if (f < f0 || k >= 1) return; s.visible = true; s.position.copy(pos); s.quaternion.copy(c.cam.quaternion); s.rotateZ(f * 0.2); s.scale.setScalar(size * Math.sin(Math.min(1, k * 1.6) * Math.PI * 0.5) * (1 - Math.pow(k, 3))); }
function ringAt(c, i, f, f0, pos, size, col = '#ff3b2a') { if (f < f0) return; const r = c.rings[i]; const k = ((f - f0) % 24) / 24; r.visible = true; r.material.color.set(col); r.material.emissive.set(col); r.position.copy(pos); r.quaternion.copy(c.cam.quaternion); r.scale.setScalar(size * (1 + k * 0.4) * U.easeOut(U.ramp(f, f0, f0 + 6))); r.material.opacity = 1 - k * 0.7; }
function arrowAt(c, i, f, f0, tip, dir, len, grow = 7) { if (f < f0) return; const a = c.arrows[i]; a.visible = true; const d = dir.clone().normalize(); const k = U.easeOut(U.ramp(f, f0, f0 + grow)); a.quaternion.setFromUnitVectors(v(0, 1, 0), d); a.scale.set(len, len * k, len); a.position.copy(tip).addScaledVector(d, -len * k); }
function puffAt(c, f, f0, pos, n = 6, size = 0.25, i0 = 0, life = 18) { if (f < f0) return; const k = U.ramp(f, f0, f0 + life); if (k >= 1) return; for (let i = 0; i < n; i++) { const p = c.puffs[i0 + i]; p.visible = true; const a = i / n * Math.PI * 2; p.position.copy(pos).add(v(Math.cos(a) * size * 2.2 * U.easeOut(k), size * 0.6 + k * size * 3, Math.sin(a) * size * 2.2 * U.easeOut(k))); p.scale.setScalar(size * (1 - k) * (0.8 + (i % 3) * 0.2)); } }
function zzz(c, f, pos, i0, n = 3, ph = 0) { for (let i = 0; i < n; i++) { const z = c.zs[i0 + i]; const k = ((f + ph + i * 14) % 42) / 42; z.visible = true; z.position.copy(pos).add(v(0.25 + k * 0.5 + Math.sin(k * 6) * 0.08, k * 0.9, 0)); z.quaternion.copy(c.cam.quaternion); z.scale.setScalar(0.12 + k * 0.12); z.children[0].material.opacity = 1 - k; } }

// ---------- cabin helpers ----------
const seatP = (c, side, k, row) => Cb(c.seatX(side, k), 0, c.rowZ(row) + 0.06);
const HEAD = 2.0; // seated head-centre height
const LEO = [1, 0, 5]; // right side, aisle seat, row 6
function sit(c, p, f, pos, st = {}) { stick(c, p, f, pos, 0, { sit: 0.74, arms: [0.55, 0.55], spreadL: -0.12, spreadR: -0.12, ...st }); }
const PAXS = [[1, 1, 1], [-1, 0, 2], [-1, 2, 3], [1, 2, 4], [1, 0, 7], [-1, 1, 6], [1, 1, 8], [-1, 0, 9], [-1, 2, 11], [1, 2, 12], [1, 1, 3], [-1, 1, 4]];
function fill(c, f, mood = {}, skip = []) { PAXS.forEach(([s, k, r], i) => { if (skip.includes(i)) return; const m = typeof mood === 'function' ? mood(i) : mood; sit(c, c.pax[i], f, seatP(c, s, k, r), { b0: i * 13, yaw: Math.sin(i * 1.7) * 0.3, ...m }); }); }
const leoSeat = c => seatP(c, ...LEO);
function leo(c, f, st = {}) { sit(c, c.leo, f, leoSeat(c), { b0: 31, ...st }); }

export const SHOTS = [
  // 1 HOOK: low in the aisle, sunbeams across an ocean of blue seats, push in
  { a: 0, b: K.blue, run(c, f) { c.preset('cabin'); const t = U.ramp(f, 0, K.blue); fill(c, f, { mouth: 'smile' }, [0, 1, 2]); leo(c, f, { yaw: 0.3 });
    const d = camAt(c, Cb(0.0, 1.55 + t * 0.3, 3.6 - t * 2.4), Cb(0.0, 1.6, -14), 58, 0.03 * Math.sin(f * 0.05));
    starAt(c, c.stars[0], f, K.seats, Cb(-0.95, 1.95, c.rowZ(2)), 0.22); starAt(c, c.stars[1], f, K.seats + 4, Cb(1.7, 1.95, c.rowZ(3)), 0.22); starAt(c, c.stars[2], f, K.always, Cb(-1.7, 1.95, c.rowZ(1)), 0.22);
    return { set: 'cabin', focus: 5, aperture: 0.35, shadowAt: Cb(0, 0, -4) }; } },
  // 2 "blue?": a blue-tailed airliner glides past above the clouds
  { a: K.blue, b: K.leo, run(c, f) { c.preset('sky'); const a = K.blue, t = U.ramp(f, a, K.leo); const P = c.planeF; P.visible = true; P.position.copy(S(-10 + t * 16, 0, 0)); P.rotation.set(0, Math.PI / 2, -0.06 + t * 0.04);
    const d = camAt(c, S(26 + t * 8, 6 - t * 2, 42 - t * 4), S(-4 + t * 16, 0.5, 0), 42); c.planeF.userData.fans.forEach(fn => fn.rotation.z = f * 0.9); P.userData.strobe.material.emissiveIntensity = f % 24 < 2 ? 4 : 0.3; P.updateMatrixWorld(true);
    c.trails.forEach((tr, i) => { tr.visible = true; tr.position.copy(P.localToWorld(v(i ? 5.4 : -5.4, -2.5, -1.2))); tr.quaternion.copy(P.quaternion); });
    return { set: 'sky', focus: d, aperture: 0.12, shadowAt: S(0, 0, 0), mblur: whip(c, f, a, K.leo, true, true) }; } },
  // 3 "Leo boards his flight": the gate, Leo climbs the airstairs with his backpack
  { a: K.leo, b: K.notices, run(c, f) { c.preset('gate'); const a = K.leo, t = U.ramp(f, a, K.notices); const P = c.planeG; P.visible = true; P.position.copy(G(0, 0, 0)); P.rotation.y = Math.PI / 2;
    const X = 12.6; const St = c.stairs; St.visible = true; St.position.copy(G(X, 0, 3.9)); St.rotation.y = Math.PI; // top platform at the forward door
    const D = c.doorway; D.visible = true; D.position.copy(G(X, 5.72, 2.03)); D.rotation.set(-0.64, 0, 0);
    const cl = U.ramp(f, a + 2, K.flight + 4); const i = cl * 13.0; const pos = G(X, 1.66 + i * 0.22, 3.9 + 3.0 - i * 0.3); const turn = E(f, K.flight + 2, K.flight + 12);
    stick(c, c.leo, f, pos, Math.PI + turn * 2.2, { walk: cl < 1 ? 1 : 0, arms: [0.3, l(0.3, 2.7, turn)], spreadR: turn * 0.5, mouth: 'grin', b0: 12 });
    c.backpack.visible = true; c.backpack.position.copy(pos).add(rotY(v(0, 1.2, -0.26), Math.PI + turn * 2.2)); c.backpack.rotation.y = Math.PI + turn * 2.2;
    stick(c, c.attendant, f, G(X - 0.55, 4.74, 2.5), 0.35, { arms: [0.3, 2.5 + Math.sin(f * 0.4) * 0.25], spreadR: 0.5, mouth: 'grin', b0: 30 });
    stick(c, c.ground, f, G(X - 3.2, 0, 7.5), 0.6, { arms: [2.6 + Math.sin(f * 0.3) * 0.3, 2.6 - Math.sin(f * 0.3) * 0.3], spreadL: 0.3, spreadR: 0.3, b0: 40, mouth: 'smile' });
    const d = camAt(c, G(X + 9.4 - t * 2, 3.6 + t * 1.2, 15 - t * 2), G(X - 0.6, 4.3, 3), 46);
    return { set: 'gate', focus: d, aperture: 0.15, shadowAt: G(X - 4, 0, 3), mblur: whip(c, f, a, K.notices, true, false) }; } },
  // 4 "notices something strange": Leo walks down the aisle toward camera, stops, looks around
  { a: K.notices, b: K.every, run(c, f) { c.preset('cabin'); const a = K.notices, t = U.ramp(f, a, K.every); fill(c, f, { mouth: 'smile' });
    const w = E(f, a, a + 18); const z = l(c.rowZ(1), c.rowZ(4) + 0.4, w); const stopped = f > a + 18; const look = stopped ? Math.sin((f - a - 18) * 0.12) * 0.7 : 0;
    stick(c, c.leo, f, Cb(0, 0, z), Math.PI, { walk: stopped ? 0 : 1, arms: [0.2, 0.2], yaw: look, brow: stopped ? 0.6 : 0, mouth: stopped ? 'oh' : 'smile', b0: 5 });
    stick(c, c.attendant, f, Cb(-0.15, 0, 3.55), Math.PI - 0.2, { arms: [0.4, 0.4], spreadL: -0.2, spreadR: -0.2, mouth: 'smile', b0: 60 });
    const d = camAt(c, Cb(0.1, 2.1, c.rowZ(7)), Cb(0, 1.8, c.rowZ(4)), 50);
    ringAt(c, 0, f, K.strange, Cb(0, 2.75, z), 0.35, '#ffd23a');
    return { set: 'cabin', focus: d, aperture: 0.35, shadowAt: Cb(0, 0, z) }; } },
  // 5 "Every single seat around him": whip pan across the rows
  { a: K.every, b: K.exact, run(c, f) { c.preset('cabin'); const a = K.every, t = U.ramp(f, a, K.exact); fill(c, f); stick(c, c.leo, f, Cb(0, 0, c.rowZ(4) + 0.4), Math.PI, { yaw: -0.9 + t * 1.8, mouth: 'oh', eyeScale: 1.2, b0: 9 });
    const ang = l(-1.1, 1.1, U.smooth(t)); const pos = Cb(0, 2.25, c.rowZ(4) + 0.3); const look = pos.clone().add(v(Math.sin(ang) * 5, -0.7, -Math.cos(ang) * 5 + 0));
    const d = camAt(c, pos, look, 58); const sp = Math.abs(Math.cos(t * Math.PI)) ;
    return { set: 'cabin', focus: 4, aperture: 0.2, shadowAt: Cb(0, 0, c.rowZ(5)), mblur: 0.35 + (1 - sp) * 0.5 }; } },
  // 6 "the exact same shade of blue": three headrests, three identical blue rings
  { a: K.exact, b: K.at, run(c, f) { c.preset('cabin'); const a = K.exact, t = U.ramp(f, a, K.at); fill(c, f, {}, [3, 4, 6, 9]);
    const z = c.rowZ(6); const d = camAt(c, Cb(-0.2 + t * 0.3, 1.85, z + 2.2), Cb(1.6, 1.3, z), 44);
    [K.exact, K.same, K.shade].forEach((k0, i) => ringAt(c, i % 2, f, k0, Cb(c.seatX(1, i), 1.25, z - 0.3), 0.34, '#4aa8ff'));
    starAt(c, c.stars[0], f, K.blue2, Cb(c.seatX(1, 1), 1.95, z - 0.2), 0.14);
    return { set: 'cabin', focus: d, aperture: 0.12, shadowAt: Cb(1, 0, z) }; } },
  // 7 "At first, he thinks it is just a boring design choice": Leo seated, shrugs, thought bubble, yawn
  { a: K.at, b: K.then, run(c, f) { c.preset('cabin'); const a = K.at, t = U.ramp(f, a, K.then); fill(c, f, {}, [4]); const sh = E(f, K.thinks, K.thinks + 8) * (1 - E(f, K.boring, K.boring + 8));
    const bored = f > K.boring; leo(c, f, { arms: [0.55 + sh * 0.6, 0.55 + sh * 0.6], spreadL: sh * 0.9, spreadR: sh * 0.9, mouth: bored ? 'oh' : 'smile', yaw: -0.2, tilt: bored ? 0.15 : 0, eyeScale: bored ? 0.6 : 1 });
    const hp = leoSeat(c).add(v(-0.1, HEAD, 0)); const bk = U.easeOut(U.ramp(f, K.he, K.he + 8)); if (bk > 0) { const b = c.bubble; b.visible = true; b.position.copy(hp).add(v(-0.55, 0.95, 0.3)); b.quaternion.copy(c.cam.quaternion); b.rotateZ(bored ? -0.12 * E(f, K.boring, K.boring + 10) : 0); b.scale.setScalar(0.6 * bk * (1 - 0.15 * E(f, K.boring, K.boring + 10))); }
    if (bored) zzz(c, f, hp.clone().add(v(0.3, 0.3, 0)), 0, 3);
    const d = camAt(c, Cb(-0.25, 2.35, c.rowZ(2.5)), Cb(0.5, 2.5, c.rowZ(5)), 50);
    return { set: 'cabin', focus: d, aperture: 0.45, shadowAt: leoSeat(c) }; } },
  // 8 "Then he realizes he feels oddly calm before...": soft golden light, Leo melts into the seat, hearts
  { a: K.then, b: K.takeoff, run(c, f) { c.preset('calm'); const a = K.then, t = U.ramp(f, a, K.takeoff); fill(c, f, { mouth: 'smile', tilt: 0.1 }); const rel = E(f, K.calm - 6, K.calm + 6);
    leo(c, f, { mouth: f > K.realizes ? 'grin' : 'oh', eyeScale: l(1.15, 0.55, rel), tilt: rel * 0.2, roll: rel * 0.12, arms: [0.55 - rel * 0.1, 0.55 - rel * 0.1], squash: rel * 0.03, b0: 400 });
    const hp = leoSeat(c).add(v(0, HEAD, 0)); const hk = U.ramp(f, K.calm, K.calm + 20); if (f > K.calm) { const h = c.hearts[0]; h.visible = true; h.position.copy(hp).add(v(0.5, 0.45 + hk * 0.4, 0.1)); h.quaternion.copy(c.cam.quaternion); h.scale.setScalar(0.16 * Math.sin(Math.min(1, hk * 2) * Math.PI / 2) * (1 + Math.sin(f * 0.25) * 0.08)); }
    const d = camAt(c, Cb(0.1 - t * 0.2, 2.2, c.rowZ(2.7) - t * 0.5), Cb(0.85, 2.0, c.rowZ(5)), 46);
    return { set: 'cabin', focus: d, aperture: 0.5, shadowAt: leoSeat(c), tint: '#fff2e0' }; } },
  // 9 "takeoff": the airliner rotates off the runway
  { a: K.takeoff, b: K.airlines, run(c, f) { c.preset('gate'); const a = K.takeoff, t = U.ramp(f, a, K.airlines); const P = c.planeG; P.visible = true; const x = -60 + t * 70; const lift = E(f, a + 4, K.airlines + 6);
    P.position.copy(G(x, lift * 6, 60)); P.rotation.set(0, Math.PI / 2, 0); P.rotateX(-lift * 0.2); P.userData.fans?.forEach(fn => fn.rotation.z = f * 1.2);
    const d = camAt(c, G(x - 30, 1.2, 84), G(x + 4, 3 + lift * 5, 60), 40);
    return { set: 'gate', focus: d, aperture: 0.08, shadowAt: G(x, 0, 60), mblur: 0.25, shake: 0.3 }; } },
  // 10 "Airlines started using blue decades ago": 1962 design studio, sepia; designer pins the blue swatch
  { a: K.airlines, b: K.studies, run(c, f) { c.preset('retro'); const a = K.airlines, t = U.ramp(f, a, K.studies); const D = Lb(0, 0, -40); const pin = E(f, K.decades, K.decades + 12);
    stick(c, c.designer, f, Lb(1.9 - pin * 0.3, 0, -42.6 - pin * 1.4), l(-0.4, 0.8 + Math.PI, pin) * 0 + l(-0.3, -0.1, pin), { walk: pin > 0 && pin < 1 ? 1 : 0, arms: [l(0.3, 1.9, E(f, a + 3, a + 12)), 0.3], mouth: f > K.reason ? 'grin' : 'smile', b0: 22 });
    const sw = c.lab.userData.swatches; sw.children.forEach((s, i) => { s.position.y = 1.6 + 0.12 * (i / 3) + (i === 3 ? E(f, K.specific, K.specific + 8) * 0.35 : 0); });
    const raise = E(f, a + 3, a + 12); if (raise > 0) { const P = c.pointer; P.visible = true; const h = c.handPos(c.designer, 0), tg = Lb(0.65, 4.0, -44.66); const dd = tg.clone().sub(h); const L = dd.length(); P.position.copy(h); P.quaternion.setFromUnitVectors(v(0, 1, 0), dd.normalize()); P.scale.set(1, L * U.easeOut(raise), 1); }
    ringAt(c, 0, f, K.reason, Lb(0.65, 4.3, -44.6), 0.62, '#4aa8ff'); starAt(c, c.stars[0], f, K.reason + 3, Lb(1.1, 4.9, -44.5), 0.25);
    const d = camAt(c, Lb(1.6 - t * 1.0, 2.9, -33.5 - t * 2.5), Lb(0.2, 3.0, -44.5), 46);
    return { set: 'lab', focus: d, aperture: 0.25, shadowAt: Lb(0, 0, -42), tint: '#ffe2b8', sat: 0.75, mblur: whip(c, f, a, K.studies, true, false) }; } },
  // 11 "Studies show blue lowers heart rates": lab, BPM drops on the big monitor
  { a: K.studies, b: K.during, run(c, f) { c.preset('lab'); const a = K.studies, t = U.ramp(f, a, K.during); const calm = E(f, K.lowers, K.anxiety);
    c.drawEcg(f, l(104, 62, calm), calm > 0.5 ? '#4aa8ff' : '#ff4a5a', 'BLUE SEAT'); sit(c, c.pax[4], f, Lb(0, 0.2, -3.34), { mouth: calm > 0.5 ? 'grin' : 'worried', brow: (1 - calm) * 0.6, eyeScale: 1 - calm * 0.3, b0: 50 });
    stick(c, c.sci, f, Lb(2.0, 0, -2.4), -0.7, { arms: [1.3, 0.2], mouth: 'smile', tilt: Math.sin(f * 0.15) * 0.06 * calm, b0: 18 });
    const h = c.hearts[0]; h.visible = true; h.position.copy(Lb(-0.9, 3.0, -3.0)); h.quaternion.copy(c.cam.quaternion); h.scale.setScalar(0.3 * (1 + 0.15 * Math.max(0, Math.sin(f * l(0.7, 0.32, calm)))));
    arrowAt(c, 0, f, K.lowers + 4, Lb(-1.1, 4.0, -7.3), v(0, -1, 0.2), 1.2);
    const d = camAt(c, Lb(0.8 - t * 0.6, 3.0, 7.5 - t * 2.0), Lb(-0.8, 3.0, -5), 50);
    return { set: 'lab', focus: d, aperture: 0.25, shadowAt: Lb(0, 0, -3) }; } },
  // 12 "...during turbulence": the blue cabin shakes, everyone stays chill
  { a: K.during, b: K.bright, run(c, f) { c.preset('cabin'); const a = K.during, t = U.ramp(f, a, K.bright); const sh = E(f, a, a + 6);
    fill(c, f, i => ({ mouth: 'smile', roll: Math.sin(f * 0.9 + i) * 0.05 * sh }), [0, 1, 2, 10, 11, 5]); leo(c, f, { mouth: 'grin', roll: Math.sin(f * 0.9) * 0.05, eyeScale: 0.7 });
    c.cups.forEach((cu, i) => { if (i > 1) return; cu.visible = true; cu.position.copy(Cb(c.seatX(-1, i) , 1.02, c.rowZ(5) - 0.55)).add(v(Math.sin(f * 1.3 + i) * 0.015 * sh, Math.abs(Math.sin(f * 1.1 + i)) * 0.04 * sh, 0)); cu.rotation.z = Math.sin(f * 1.7 + i) * 0.1 * sh; });
    const d = camAt(c, Cb(-0.2, 2.5, c.rowZ(2.6)), Cb(-0.4, 1.6, c.rowZ(7)), 56, Math.sin(f * 0.7) * 0.03 * sh);
    return { set: 'cabin', focus: d, aperture: 0.3, shadowAt: Cb(0, 0, c.rowZ(5)), shake: 2.2 * sh }; } },
  // 13 "Bright colors like red or orange trigger stress and aggression": the same cabin in red/orange, steam
  { a: K.bright, b: K.blue5, run(c, f) { c.preset('cabin'); const a = K.bright, t = U.ramp(f, a, K.blue5); const fab = c.cabin.userData.fab; fab[0].color.set(f > K.orange ? '#ff7a1a' : '#e02828'); fab[1].color.set(f > K.red ? '#e02828' : '#2f5fbf'); if (f < K.red) fab[0].color.set('#2f5fbf');
    const mad = E(f, K.trigger, K.trigger + 8); const close0 = f > K.aggression; fill(c, f, i => ({ mouth: mad > 0.3 ? 'worried' : 'smile', brow: -mad * 0.8, arms: i % 2 ? [0.55 + mad * Math.max(0, Math.sin(f * 0.5 + i)) * 1.2, 0.55] : [0.55, 0.55], squash: 0 }), close0 ? [] : [0, 1, 10]);
    const close = f > K.aggression; const p1 = seatP(c, -1, 0, 2), p2 = seatP(c, -1, 1, 6);
    if (mad > 0) [[-1, 0, 2], [-1, 2, 3], [1, 2, 4], [-1, 1, 6]].forEach(([s, k, r], i) => puffAt(c, f, K.trigger + i * 5 + Math.floor((f - K.trigger) / 22) * 22, seatP(c, s, k, r).add(v(0, HEAD + 0.5, 0)), 3, 0.12, i * 3, 22));
    const d = close ? camAt(c, Cb(0.3, 2.45, c.rowZ(0.1)), Cb(-1.0, 1.9, c.rowZ(2.6)), 50) : camAt(c, Cb(0.1, 2.8 - t * 0.3, 3.8 - t * 1.0), Cb(0, 1.4, -12), 60);
    return { set: 'cabin', focus: d, aperture: 0.3, shadowAt: Cb(0, 0, -3), tint: mad > 0 ? '#ffe4dc' : '#ffffff', sat: 1.12 + mad * 0.2, shake: mad * 0.4 }; } },
  // 14 "Blue also tricks your eyes into thinking the cabin feels fresher and cleaner": sparkles, wide-eyed Leo
  { a: K.blue5, b: K.plus, run(c, f) { c.preset('cabin'); const a = K.blue5, t = U.ramp(f, a, K.plus); fill(c, f, { mouth: 'smile' }, [0, 1]); const eyes = f > K.eyes && f < K.thinking;
    leo(c, f, { mouth: 'grin', eyeScale: eyes ? 1.5 : 1, look: eyes ? [0.3, 0.1] : [0, 0], yaw: eyes ? 0 : 0.3 * Math.sin(f * 0.05) });
    for (let i = 0; i < 10; i++) { const s = c.sparkles[i]; const f0 = K.fresher + i * 3; if (f < f0) continue; const [sd, k, r] = [[1, 2, 3], [-1, 1, 4], [-1, 0, 6], [1, 1, 6], [-1, 2, 7], [1, 2, 8], [-1, 0, 8], [1, 0, 2], [-1, 2, 2], [1, 1, 9]][i]; starAt(c, s, f, f0, seatP(c, sd, k, r).add(v(0, 1.75, 0.1)), 0.16, 14); }
    const close = f > K.eyes - 2 && f < K.thinking + 4; const d = close ? camAt(c, Cb(0.2, 2.25, c.rowZ(3.4)), leoSeat(c).add(v(0, HEAD + 0.05, 0)), 40) : camAt(c, Cb(-0.2 + t * 0.2, 2.9, 3.5 - t * 1.5), Cb(0, 1.6, -10), 58);
    return { set: 'cabin', focus: d, aperture: close ? 0.6 : 0.3, shadowAt: Cb(0, 0, -3), sat: 1.18 }; } },
  // 15 "Plus, it hides coffee spills and wear far better than light fabric": two seats, two spilled coffees
  { a: K.plus, b: K.so, run(c, f) { c.preset('lab'); const a = K.plus, t = U.ramp(f, a, K.so); const tip = E(f, K.coffee - 2, K.coffee + 6);
    [-0.8, 0.8].forEach((x, i) => { const cu = c.cups[i]; cu.visible = true; cu.position.copy(Lb(x + 0.05, 0.71 + 0.35 * (1 - tip), 40.15)); cu.rotation.set(-tip * 1.9, 0, 0);
      const sp = E(f, K.coffee + 2, K.spills + 6); const st = c.stains[i]; st.visible = sp > 0; st.position.copy(Lb(x, 0.712, 40.1)); st.scale.setScalar(0.05 + sp * 1.0); st.rotation.z = i * 1.3;
      for (let k = 0; k < 6; k++) { const dr = c.drops[i * 6 + k]; const ph = (f - K.coffee - k * 2) / 7; if (ph < 0 || ph > 1 || f > K.spills + 6) continue; dr.visible = true; dr.position.copy(Lb(x + (k - 2.5) * 0.03, 0.95 - ph * 0.25, 40.35 - ph * 0.15)); } });
    c.stains[1].material.opacity = 0.32; c.stains[0].material.opacity = 0.95;
    ringAt(c, 0, f, K.far, Lb(0.8, 0.95, 40.1), 0.42, '#4aa8ff'); arrowAt(c, 0, f, K.light, Lb(-0.8, 0.9, 40.1), v(0.3, -1, 0.2), 0.8); starAt(c, c.stars[0], f, K.better, Lb(1.15, 1.7, 40.2), 0.2);
    const close = false; const d = close ? camAt(c, Lb(0, 2.4, 42.9), Lb(0, 0.75, 40.1), 46) : camAt(c, Lb(0.25 - t * 0.25, 1.6, 44.8 - t * 0.6), Lb(0, 0.85, 40.1), 44);
    return { set: 'lab', focus: d, aperture: 0.3, shadowAt: Lb(0, 0, 40) }; } },
  // 16 "So those blue seats aren't for style": whole cabin asleep, Leo winks at camera
  { a: K.so, b: K.entire, run(c, f) { c.preset('calm'); const a = K.so, t = U.ramp(f, a, K.entire); fill(c, f, i => ({ mouth: 'oh', eyeScale: 0.25, tilt: 0.25, roll: (i % 2 ? 1 : -1) * 0.15 }));
    const wink = f > K.style && f < K.quietly; leo(c, f, { mouth: 'grin', yaw: -0.35, blink: wink ? 1 : 0, eyeScale: f > K.quietly ? 0.25 : 1, tilt: f > K.quietly ? 0.25 : 0 });
    PAXS.slice(0, 8).forEach(([s, k, r], i) => { if (i < 2) zzz(c, f, seatP(c, s, k, r).add(v(0, HEAD + 0.2, 0)), i * 3, 3, i * 9); });
    if (f > K.quietly) zzz(c, f, leoSeat(c).add(v(0, HEAD + 0.2, 0)), 6, 2, 4);
    const d = camAt(c, Cb(0.1, 2.3 + t * 0.6, c.rowZ(2.5) + t * 1.5), Cb(0.6, 1.9, c.rowZ(5.5)), 46);
    return { set: 'cabin', focus: d, aperture: 0.35, shadowAt: Cb(0, 0, c.rowZ(5)), tint: '#f4f0ff' }; } },
  // 17 "entire cabin": pull back from the plane flying into the sunset, fade
  { a: K.entire, b: DUR, run(c, f) { c.preset('sunset'); const a = K.entire, t = U.ramp(f, a, DUR); const P = c.planeF; P.visible = true; P.position.copy(S(t * 12, 0, 0)); P.rotation.set(0, Math.PI / 2 + 0.25, -0.04);
    c.planeF.userData.fans.forEach(fn => fn.rotation.z = f * 0.9); const k = U.smoother(t);
    const d = camAt(c, S(-10 - k * 14, 4 + k * 10, 18 + k * 30), S(4 + t * 10, 1, -4), 44);
    return { set: 'sky', focus: d, aperture: 0.05, shadowAt: S(0, 0, 0), fade: U.ramp(f, DUR - 10, DUR), mblur: whip(c, f, a, DUR, true, false) }; } },
];
