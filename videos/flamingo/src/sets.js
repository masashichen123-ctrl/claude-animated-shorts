import * as THREE from 'three';
import { toon, flat, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';
import { box, cyl, rbox, v, tex, prism, cloud, pine, makeStar, makeArrow, makeBubble, makeHeart } from './lib.js';
export { makeStar, makeArrow, makeBubble, makeHeart };

// ======================= FLAMINGO SHORT =======================
export const LAKE = new THREE.Vector3(0, 0, 0), ZOO = new THREE.Vector3(500, 0, 0);
export const PINK = '#f27a9a', GREY = '#7a7a84', PALE = '#f4e4e4';
export const WATER_Y = 0.35;
const BLK = () => toon('#16121a');

// ---------- flamingo: front = +z, feet at y = 0 (standing), ~2.0 m tall ----------
// rig: legs (hip pivots), body, neck chain of 7 segments (each a group, rotate .x to bend), head at the end.
export function makeFlamingo(col = PINK) { const g = new THREE.Group(); const feather = toon(col), leg = toon('#e8889a'), blk = BLK(), white = toon('#f6f2ea'), beakM = toon('#f6efe2');
  const body = new THREE.Group(); body.position.y = 1.15; g.add(body);
  const torso = mesh(new THREE.SphereGeometry(0.42, 20, 14), feather); torso.scale.set(0.85, 0.72, 1.25); body.add(torso);
  const wings = [-1, 1].map(sx => { const w = new THREE.Group(); w.position.set(sx * 0.24, 0.1, 0.05); body.add(w); const wm = mesh(new THREE.SphereGeometry(0.36, 18, 12), feather); wm.scale.set(0.3, 0.62, 1.2); wm.position.set(sx * 0.03, 0, -0.12); w.add(wm);
    const tip = mesh(new THREE.ConeGeometry(0.1, 0.36, 10), blk); tip.rotation.x = -Math.PI / 2; tip.scale.set(0.5, 1, 1); tip.position.set(sx * 0.05, 0.02, -0.58); w.add(tip); return w; });
  const tail = mesh(new THREE.ConeGeometry(0.18, 0.4, 10), feather); tail.rotation.x = -Math.PI / 2 - 0.3; tail.position.set(0, 0.08, -0.62); body.add(tail);
  // neck
  const segs = []; let parent = new THREE.Group(); parent.position.set(0, 0.12, 0.42); body.add(parent); const SEG = 0.17;
  for (let i = 0; i < 7; i++) { const s = new THREE.Group(); s.position.y = i ? SEG : 0; parent.add(s); const c = cyl(0.075 - i * 0.003, 0.08 - i * 0.003, SEG + 0.03, feather, 10); c.position.y = SEG / 2; s.add(c); const j = mesh(new THREE.SphereGeometry(0.078 - i * 0.003, 10, 8), feather); s.add(j); segs.push(s); parent = s; }
  const head = new THREE.Group(); head.position.y = SEG; parent.add(head);
  const skull = mesh(new THREE.SphereGeometry(0.17, 16, 12), feather); skull.scale.set(0.92, 0.95, 1.12); head.add(skull);
  const beak = new THREE.Group(); beak.position.set(0, -0.02, 0.12); head.add(beak); const b1 = mesh(new THREE.ConeGeometry(0.075, 0.22, 10), beakM); b1.rotation.x = Math.PI / 2; b1.position.z = 0.1; beak.add(b1);
  const b2 = new THREE.Group(); b2.position.z = 0.2; beak.add(b2); b2.rotation.x = 0.9; const b3 = mesh(new THREE.ConeGeometry(0.05, 0.16, 10), blk); b3.rotation.x = Math.PI / 2; b3.position.z = 0.07; b2.add(b3);
  const eyes = [-1, 1].map(sx => { const e = mesh(new THREE.SphereGeometry(0.035, 10, 8), blk, false, false); e.position.set(sx * 0.115, 0.04, 0.05); e.scale.set(0.6, 1, 1); head.add(e); return e; });
  const ring = [-1, 1].map(sx => { const e = mesh(new THREE.SphereGeometry(0.05, 10, 8), toon('#f8e070'), false, false); e.position.set(sx * 0.105, 0.04, 0.05); e.scale.set(0.5, 1, 1); head.add(e); return e; });
  const brows = [-1, 1].map(sx => { const b = mesh(new THREE.CapsuleGeometry(0.01, 0.06, 2, 6), blk, false, false); b.rotation.z = Math.PI / 2; b.position.set(sx * 0.12, 0.1, 0.05); b.rotation.y = sx * 1.2; head.add(b); b.userData.sx = sx; return b; });
  // legs: thigh hidden in body, long shin, backward knee, foot
  const legs = [-1, 1].map(sx => { const hip = new THREE.Group(); hip.position.set(sx * 0.1, 1.0, 0); g.add(hip); const up = cyl(0.025, 0.025, 0.5, leg, 6); up.position.y = -0.25; hip.add(up);
    const knee = new THREE.Group(); knee.position.y = -0.5; hip.add(knee); const kb = mesh(new THREE.SphereGeometry(0.04, 8, 6), leg); knee.add(kb); const lo = cyl(0.023, 0.023, 0.5, leg, 6); lo.position.y = -0.25; knee.add(lo);
    const foot = new THREE.Group(); foot.position.y = -0.5; knee.add(foot); for (const a of [-0.4, 0, 0.4]) { const t = box(0.03, 0.02, 0.16, leg); t.position.set(Math.sin(a) * 0.06, 0, 0.07); t.rotation.y = a; foot.add(t); } return { hip, knee, foot }; });
  g.userData = { body, segs, head, beak, eyes, brows, legs, wings, feather, torso, base: 1 };
  return g; }
// pose: neck curve (S by default), dip (0..1 head upside down into the water), oneLeg, walk, blink, look, flap
export function poseFlamingo(p, f, st = {}) { const u = p.userData; const dip = st.dip ?? 0, ph = (st.ph ?? 0) + f * 0.25, walk = st.walk ?? 0;
  const S = [-0.5, -0.35, 0.25, 0.55, 0.55, 0.2, -0.35], D = [0.9, 0.7, 0.55, 0.45, 0.35, 0.25, 0.45];
  u.segs.forEach((s, i) => { s.rotation.set(S[i] * (1 - dip) + D[i] * dip + (st.bend ?? 0) * (i < 3 ? 0.15 : 0), i === 2 ? (st.turn ?? 0) * 0.5 : 0, i === 4 ? (st.tilt ?? 0) : 0); });
  u.head.rotation.set(-0.15 * (1 - dip) + (st.nod ?? 0) + dip * 0.7, (st.turn ?? 0) * 0.5, st.roll ?? 0);
  const bob = Math.sin(f * 0.07 + (st.ph ?? 0)) * 0.01 + (st.hop ?? 0); u.body.position.y = 1.15 + bob - dip * 0.08; u.body.rotation.x = dip * 0.35 + (st.lean ?? 0);
  const swing = Math.sin(ph) * 0.5 * walk;
  u.legs.forEach((L, i) => { const one = st.oneLeg && i === 0; L.hip.position.y = 1.0 + bob - dip * 0.08; L.hip.rotation.x = (i ? swing : -swing) + (one ? 0.25 : 0); L.knee.rotation.x = one ? -2.6 : -Math.max(0, (i ? -1 : 1) * Math.sin(ph)) * 0.8 * walk; L.foot.rotation.x = one ? 1.2 : 0; });
  u.wings.forEach((w, i) => { w.rotation.z = (i ? -1 : 1) * (st.flap ?? 0) * (0.6 + 0.4 * Math.sin(f * 0.9)); });
  const bl = Math.max(0.1, 1 - (st.blink ?? 0)); const es = st.eyeScale ?? 1; u.eyes.forEach(e => { e.scale.set(0.6 * es, bl * es, es); e.position.y = 0.04 + (st.look?.[1] ?? 0) * 0.012; });
  u.brows.forEach(b => { b.rotation.x = 0; b.position.y = 0.1 + (es - 1) * 0.04; b.rotation.z = Math.PI / 2 + b.userData.sx * -0.4 * (st.brow ?? 0); });
  p.scale.setScalar((st.s ?? 1) * u.base); }

// fluffy grey chick: front = +z, ~0.6 m
export function makeChick() { const g = new THREE.Group(); const fz = toon('#8a8a94'), fz2 = toon('#9e9ea8'), blk = BLK(); const r = rng(12);
  const body = new THREE.Group(); body.position.y = 0.36; g.add(body);
  const fuzzy = (R, n1, n2, amp, seed) => { const geo = new THREE.SphereGeometry(R, n1, n2); const p = geo.attributes.position; const q = new THREE.Vector3();
    for (let i = 0; i < p.count; i++) { q.fromBufferAttribute(p, i); const h = Math.sin(Math.round(q.x * 400) * 12.9898 + Math.round(q.y * 400) * 78.233 + Math.round(q.z * 400) * 37.719 + seed) * 43758.5453; const k = 1 + amp * (h - Math.floor(h)); q.multiplyScalar(k); p.setXYZ(i, q.x, q.y, q.z); }
    geo.computeVertexNormals(); return geo; };
  const core = mesh(fuzzy(0.27, 28, 20, 0.14, 1), fz); core.scale.set(1, 0.92, 1.1); body.add(core);
  const head = new THREE.Group(); head.position.set(0, 0.3, 0.12); body.add(head); const hs = mesh(fuzzy(0.16, 22, 16, 0.12, 7), fz2); head.add(hs);
  const tuft = mesh(new THREE.ConeGeometry(0.04, 0.12, 6), fz); tuft.position.set(0, 0.18, 0); tuft.rotation.z = 0.3; head.add(tuft);
  const bk = mesh(new THREE.ConeGeometry(0.045, 0.13, 8), toon('#2a2a30')); bk.rotation.x = Math.PI / 2 + 0.3; bk.position.set(0, -0.03, 0.18); head.add(bk);
  const eyes = [-1, 1].map(sx => { const e = mesh(new THREE.SphereGeometry(0.03, 8, 6), blk, false, false); e.position.set(sx * 0.07, 0.04, 0.135); head.add(e); return e; });
  for (const sx of [-1, 1]) { const l = cyl(0.02, 0.02, 0.24, toon('#3a3a44'), 5); l.position.set(sx * 0.08, 0.12, 0); g.add(l); const ft = box(0.08, 0.02, 0.1, toon('#3a3a44')); ft.position.set(sx * 0.08, 0.01, 0.03); g.add(ft); }
  g.userData = { body, head, eyes, base: 1 }; return g; }
export function poseChick(p, f, st = {}) { const u = p.userData; u.body.position.y = 0.36 + Math.abs(Math.sin(f * 0.25)) * (st.hop ?? 0) + Math.sin(f * 0.1) * 0.008; u.head.rotation.set(st.nod ?? 0, st.turn ?? 0, st.roll ?? 0); u.body.rotation.y = st.wiggle ? Math.sin(f * 0.5) * st.wiggle : 0;
  const bl = Math.max(0.1, 1 - (st.blink ?? 0)); const es = st.eyeScale ?? 1; u.eyes.forEach(e => e.scale.set(es, bl * es, es)); p.scale.setScalar((st.s ?? 1) * u.base); }
// egg that cracks: two halves
export function makeEgg() { const g = new THREE.Group(); const m = toon('#f4f0e6'); const top = mesh(new THREE.SphereGeometry(0.2, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), m); top.scale.y = 1.3; const tg = new THREE.Group(); tg.position.y = 0.26; tg.add(top); g.add(tg);
  const bot = mesh(new THREE.SphereGeometry(0.2, 16, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), toon('#f4f0e6', { side: THREE.DoubleSide })); bot.scale.y = 1.3; bot.position.y = 0.26; g.add(bot);
  for (let i = 0; i < 8; i++) { const z = box(0.06, 0.03, 0.02, toon('#8a8478')); const a = i / 8 * 6.28; z.position.set(Math.cos(a) * 0.2, 0.26 + (i % 2 ? 0.02 : -0.02), Math.sin(a) * 0.2); z.rotation.y = -a; z.rotation.z = i % 2 ? 0.5 : -0.5; z.visible = false; g.add(z); }
  g.userData = { top: tg, cracks: g.children.slice(2) }; return g; }
// tiny brine shrimp (curved orange-pink) and algae dots
export function makeShrimp() { const g = new THREE.Group(); const m = toon('#f07a4a', { emissive: '#e05a2a', ei: 0.2 }); for (let i = 0; i < 6; i++) { const s = mesh(new THREE.SphereGeometry(0.05 - i * 0.005, 8, 6), m); const a = i * 0.4; s.position.set(Math.sin(a) * 0.12, Math.cos(a) * 0.12 - 0.12, 0); g.add(s); }
  const blk = BLK(); const e = mesh(new THREE.SphereGeometry(0.014, 6, 5), blk, false, false); e.position.set(0.0, 0.01, 0.04); g.add(e); for (let k = 0; k < 2; k++) { const a = cyl(0.004, 0.004, 0.12, m, 3); a.position.set(-0.03 + k * 0.02, 0.06, 0); a.rotation.z = 0.5 - k; g.add(a); } return g; }
export function makeCarrot() { const g = new THREE.Group(); const c = mesh(new THREE.ConeGeometry(0.12, 0.7, 14), toon('#f27a1a')); c.rotation.x = Math.PI; g.add(c); for (let i = 0; i < 4; i++) { const l = mesh(new THREE.ConeGeometry(0.04, 0.3, 6), toon('#4a9a3a')); l.position.set((i - 1.5) * 0.04, 0.48, 0); l.rotation.z = (i - 1.5) * 0.3; g.add(l); }
  for (let i = 0; i < 4; i++) { const ln = box(0.12, 0.012, 0.012, toon('#c85a10')); ln.position.set(0, 0.15 - i * 0.12, 0.08 - i * 0.012); g.add(ln); } return g; } // tip down, centre at origin
export function makeFoodBowl() { const g = new THREE.Group(); const b = mesh(new THREE.CylinderGeometry(0.55, 0.4, 0.3, 22, 1, true), toon('#5a7a9a', { side: THREE.DoubleSide })); b.position.y = 0.15; g.add(b); const bt = cyl(0.4, 0.4, 0.03, toon('#5a7a9a'), 22); bt.position.y = 0.01; g.add(bt);
  const fm = toon('#b88a5a'); const food = cyl(0.52, 0.52, 0.04, fm, 22); food.position.y = 0.26; g.add(food); const r = rng(4); for (let i = 0; i < 30; i++) { const p = mesh(new THREE.SphereGeometry(0.05, 6, 5), fm); const a = r() * 6.28, d = Math.sqrt(r()) * 0.45; p.position.set(Math.cos(a) * d, 0.28, Math.sin(a) * d); g.add(p); }
  g.userData = { food: fm }; return g; }
export function makeShaker() { const g = new THREE.Group(); const b = rbox(0.3, 0.5, 0.3, 0.06, toon('#f4efe4')); b.position.y = 0.25; g.add(b); const top = cyl(0.12, 0.12, 0.08, toon('#f27a1a'), 12); top.position.y = 0.54; g.add(top);
  const l = mesh(new THREE.PlaneGeometry(0.26, 0.2), toon('#ffffff', { map: tex('ttxtCOLOR', 256, 200, (q, w, h) => { q.fillStyle = '#f27a1a'; q.fillRect(0, 0, w, h); q.fillStyle = '#fff'; q.font = '900 64px Nunito'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.fillText('COLOR', w / 2, h / 2 + 3); }) }), false, false); l.position.set(0, 0.25, 0.155); g.add(l); return g; } // spout at top (+y)

// ---------- textures ----------
const sand = rep => tex('sand', 256, 256, (g, w, h) => { const r = rng(5); g.fillStyle = '#e6d4b0'; g.fillRect(0, 0, w, h); for (let i = 0; i < 4000; i++) { const l = 190 + r() * 50; g.fillStyle = `rgba(${l},${l * 0.92},${l * 0.78},0.5)`; g.fillRect(r() * w, r() * h, 2, 2); } }, rep);
const salt = rep => tex('salt', 256, 256, (g, w, h) => { const r = rng(9); g.fillStyle = '#f6f2ec'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(180,170,160,0.5)'; g.lineWidth = 2; for (let i = 0; i < 30; i++) { g.beginPath(); let x = r() * w, y = r() * h; g.moveTo(x, y); for (let k = 0; k < 5; k++) { x += (r() - 0.5) * 50; y += (r() - 0.5) * 50; g.lineTo(x, y); } g.stroke(); } }, rep);
const waterT = rep => tex('water', 256, 256, (g, w, h) => { const r = rng(3); g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,0.0)'; for (let i = 0; i < 60; i++) { g.fillStyle = 'rgba(200,240,240,0.9)'; g.beginPath(); g.ellipse(r() * w, r() * h, 10 + r() * 22, 1.5 + r() * 2, 0, 0, 7); g.fill(); } for (let i = 0; i < 80; i++) { g.fillStyle = 'rgba(150,200,205,0.4)'; g.beginPath(); g.ellipse(r() * w, r() * h, 8 + r() * 16, 1.2, 0, 0, 7); g.fill(); } }, rep);
const label = (txt, bg, fg, w = 640, h = 220, font = 110, k = '') => tex('ttxt' + txt + k, w, h, (g) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = fg; g.lineWidth = 10; g.strokeRect(10, 10, w - 20, h - 20); let fs = font; g.font = `900 ${fs}px Nunito, sans-serif`; const mw = g.measureText(txt).width; if (mw > w * 0.84) { fs = Math.floor(fs * w * 0.84 / mw); g.font = `900 ${fs}px Nunito, sans-serif`; } g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, w / 2, h / 2 + 4); });

function reeds(r, n = 9) { const g = new THREE.Group(); const m = toon('#6a9a3a'), m2 = toon('#8a6a3a'); for (let i = 0; i < n; i++) { const hgt = 1.2 + r() * 1.2; const s = cyl(0.02, 0.03, hgt, m, 4); const x = (r() - 0.5) * 1.2, z = (r() - 0.5) * 1.2; s.position.set(x, hgt / 2, z); s.rotation.z = (r() - 0.5) * 0.2; g.add(s); if (i % 3 === 0) { const c = cyl(0.05, 0.05, 0.3, m2, 6); c.position.set(x, hgt + 0.1, z); g.add(c); } } return g; }
function nestMound() { const g = new THREE.Group(); const m = toon('#a88a66'); const b = cyl(0.55, 0.8, 0.45, m, 18); b.position.y = 0.22; g.add(b); const top = cyl(0.42, 0.55, 0.04, toon('#8a6e50'), 18); top.position.y = 0.45; g.add(top); return g; }
function rock(r, s) { const m = mesh(new THREE.DodecahedronGeometry(s, 0), toon(['#9a8a7a', '#8a7e70', '#aa9a88'][Math.floor(r() * 3)])); m.scale.set(1.2, 0.7, 1); m.rotation.set(r(), r(), r()); return m; }
function palm(r, s = 1) { const g = new THREE.Group(); const tr = new THREE.Group(); g.add(tr); let y = 0; for (let i = 0; i < 8; i++) { const c = cyl(0.16 * s, 0.2 * s, 0.7 * s, toon(i % 2 ? '#8a6a44' : '#7a5a38'), 8); c.position.set(i * 0.05 * s, y + 0.35 * s, 0); tr.add(c); y += 0.62 * s; }
  const lm = toon('#3e8a3a'); for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2; const L = mesh(new THREE.SphereGeometry(1, 10, 6), lm); L.scale.set(1.6 * s, 0.12 * s, 0.4 * s); L.position.set(0.4 * s + Math.cos(a) * 1.2 * s, y - 0.2 * s, Math.sin(a) * 1.2 * s); L.rotation.y = -a; L.rotation.z = -0.35; g.add(L); } return g; }

// ---------- the salt lake ----------
export function makeLake() { const g = new THREE.Group(); g.position.copy(LAKE); const r = rng(77);
  const ground = mesh(new THREE.PlaneGeometry(1400, 1400), toon('#ffffff', { map: sand([200, 200]) }), false, true); ground.rotation.x = -Math.PI / 2; g.add(ground);
  const water = mesh(new THREE.CircleGeometry(140, 64), toon('#ffffff', { map: waterT([24, 24]), emissive: '#2a8aa0', ei: 0.12 }), false, true); water.material.color.set('#4cc0c4'); water.rotation.x = -Math.PI / 2; water.position.set(0, WATER_Y, -60); g.add(water);
  // salt crust islands and shore
  for (let i = 0; i < 18; i++) { const s = mesh(new THREE.CircleGeometry(3 + r() * 8, 18), toon('#ffffff', { map: salt([2, 2]) }), false, true); s.rotation.x = -Math.PI / 2; const a = r() * Math.PI * 2, d = 25 + r() * 90; s.position.set(Math.cos(a) * d, WATER_Y + 0.02, -60 + Math.sin(a) * d); s.scale.set(1, 0.6 + r() * 0.5, 1); g.add(s); }
  // nesting mounds on the shore (right side, near camera)
  const nests = []; for (const [x, z] of [[6, 18], [8.5, 20], [4.5, 21.5], [10, 23]]) { const n = nestMound(); n.position.set(x, 0, z); g.add(n); nests.push(n); }
  for (let i = 0; i < 20; i++) { const rd = reeds(r); const a = r() * Math.PI * 2; rd.position.set(-14 + r() * 8 - (i % 2) * 30, 0, 14 + r() * 14); g.add(rd); }
  for (let i = 0; i < 10; i++) { const k = rock(r, 0.4 + r() * 0.8); k.position.set(-20 + r() * 40, 0.2, 22 + r() * 10); g.add(k); }
  // mountains + clouds + far hills
  const mm = [toon('#b49a8a'), toon('#a88a7e'), toon('#c4aa94')]; for (let i = 0; i < 14; i++) { const R = 60 + r() * 50, Hh = R * (0.5 + r() * 0.35); const m = mesh(new THREE.ConeGeometry(R, Hh, 7), mm[i % 3], false, false); m.position.set(-420 + i * 65 + r() * 20, Hh / 2 - 4, -320 - r() * 90); m.rotation.y = r() * 3; g.add(m); const cap = mesh(new THREE.ConeGeometry(R * 0.3, Hh * 0.3, 7), toon('#f6f2ee', { emissive: '#ffffff', ei: 0.15 }), false, false); cap.position.set(m.position.x, m.position.y + Hh * 0.35 + 0.3, m.position.z); cap.rotation.y = m.rotation.y;  }
  for (let i = 0; i < 8; i++) { const h = mesh(new THREE.SphereGeometry(1, 24, 12), toon('#c8b08e'), false, true); const R = 40 + r() * 30; h.scale.set(R * 1.6, R * 0.25, R); h.position.set(-300 + i * 90, -3, 180 + r() * 60); g.add(h); }
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; const c = cloud(r, cm, 5 + r() * 5); c.position.set(Math.cos(a) * (140 + r() * 100), 45 + r() * 30, Math.sin(a) * (140 + r() * 100)); g.add(c); }
  g.userData = { water, nests }; return g; }

// ---------- zoo flamingo pen ----------
export function makeZoo() { const g = new THREE.Group(); g.position.copy(ZOO); const r = rng(31);
  const grass = mesh(new THREE.PlaneGeometry(400, 400), toon('#6aa04a'), false, true); grass.rotation.x = -Math.PI / 2; g.add(grass);
  const path = mesh(new THREE.PlaneGeometry(60, 5), toon('#ffffff', { map: sand([12, 1]) }), false, true); path.rotation.x = -Math.PI / 2; path.position.set(0, 0.02, 10); g.add(path);
  const pond = mesh(new THREE.CircleGeometry(9, 48), toon('#ffffff', { map: waterT([4, 4]), emissive: '#2a8aa0', ei: 0.12 }), false, true); pond.material.color.set('#4cc0c4'); pond.scale.set(1.4, 1, 1); pond.rotation.x = -Math.PI / 2; pond.position.set(0, 0.18, -4); g.add(pond);
  const rim = mesh(new THREE.TorusGeometry(9, 0.35, 8, 48), toon('#b8a890')); rim.scale.set(1.4, 1, 0.6); rim.rotation.x = -Math.PI / 2; rim.position.set(0, 0.15, -4); g.add(rim);
  const sandbank = mesh(new THREE.CircleGeometry(5, 32), toon('#ffffff', { map: sand([3, 3]) }), false, true); sandbank.rotation.x = -Math.PI / 2; sandbank.position.set(3, 0.04, 4.5); sandbank.scale.set(1.6, 1, 1); g.add(sandbank);
  // low fence with rail in front of the path
  for (let x = -24; x <= 24; x += 2) { const p = cyl(0.06, 0.06, 1.1, toon('#6a4a30'), 8); p.position.set(x, 0.55, 7.5); g.add(p); } for (const y of [0.5, 1.0]) { const rl = box(48, 0.1, 0.1, toon('#7a5a3a')); rl.position.set(0, y, 7.5); g.add(rl); }
  const sign = new THREE.Group(); sign.position.set(-6.5, 0, 7.9); g.add(sign); for (const sx of [-1, 1]) { const p = cyl(0.06, 0.06, 2.0, toon('#6a4a30'), 8); p.position.set(sx * 1.0, 1.0, 0); sign.add(p); }
  const sp = mesh(new THREE.PlaneGeometry(2.4, 0.8), toon('#ffffff', { map: label('FLAMINGOS', '#2a5a3a', '#f4efe4', 640, 220, 120) }), false, false); sp.position.set(0, 1.7, 0.08); sign.add(sp); const sb = box(2.5, 0.9, 0.08, toon('#2a5a3a')); sb.position.set(0, 1.7, 0.02); sign.add(sb);
  for (let i = 0; i < 9; i++) { const p = palm(r, 0.9 + r() * 0.4); const a = -Math.PI + i / 9 * Math.PI; p.position.set(Math.cos(a) * 17, 0, -6 + Math.sin(a) * 9 - 4); g.add(p); }
  for (let i = 0; i < 14; i++) { const k = rock(r, 0.5 + r() * 0.9); const a = -Math.PI + r() * Math.PI; k.position.set(Math.cos(a) * 13, 0.2, -4 + Math.sin(a) * 9.5); g.add(k); }
  for (let i = 0; i < 8; i++) { const rd = reeds(r, 7); rd.position.set(-11 + r() * 22, 0, -12 + r() * 3); g.add(rd); }
  // zoo backdrop: hedge, a wall with arches, a hut, distant trees + hills, clouds
  const hedge = box(80, 2.2, 2, toon('#4a8a3a')); hedge.position.set(0, 1.1, -20); g.add(hedge);
  const hut = new THREE.Group(); hut.position.set(12, 0, -14); g.add(hut); const hb = box(5, 3, 4, toon('#d8c098')); hb.position.y = 1.5; hut.add(hb); const rf = mesh(new THREE.ConeGeometry(4.2, 2.4, 4), toon('#a88a4a')); rf.rotation.y = Math.PI / 4; rf.position.y = 4.2; hut.add(rf); const dr = box(1.2, 2, 0.1, toon('#6a4a30')); dr.position.set(0, 1, 2.02); hut.add(dr);
  for (let i = 0; i < 20; i++) { const t = palm(r, 1.2 + r() * 0.5); t.position.set(-60 + i * 6 + r() * 3, 0, -26 - r() * 10); g.add(t); }
  const hm = [toon('#6aa04a'), toon('#7aa84e')]; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, d = 180 + r() * 60, R = 40 + r() * 30; const h = mesh(new THREE.SphereGeometry(1, 24, 12), hm[i % 2], false, true); h.scale.set(R * 1.6, R * 0.3, R); h.position.set(Math.cos(a) * d, -3, Math.sin(a) * d); g.add(h); }
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; const c = cloud(r, cm, 5 + r() * 5); c.position.set(Math.cos(a) * (120 + r() * 80), 40 + r() * 25, Math.sin(a) * (120 + r() * 80)); g.add(c); }
  g.userData = { pond }; return g; }
