import * as THREE from 'three';
import { toon, flat, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';
import { box, cyl, rbox, v, tex, prism, cloud, pine, makeStar, makeArrow, makeBubble, makeHeart } from './lib.js';
export { makeStar, makeArrow, makeBubble, makeHeart };

// ======================= FLAMINGO SHORT =======================
export const LAKE = new THREE.Vector3(0, 0, 0), ZOO = new THREE.Vector3(500, 0, 0);
export const PINK = '#f04f8c', GREY = '#7a7a84', PALE = '#efd2d6';
export const WATER_Y = 0.35;
const BLK = () => toon('#16121a');

// ---------- flamingo: front = +z, feet at y = 0 (standing), ~2.0 m tall ----------
// rig: legs (hip pivots), body, neck chain of 7 segments (each a group, rotate .x to bend), head at the end.
export function makeFlamingo(col = PINK) { const g = new THREE.Group(); const feather = toon(col), leg = toon('#e8889a'), blk = BLK(), white = toon('#f6f2ea'), beakM = toon('#f6efe2');
  const body = new THREE.Group(); body.position.y = 1.15; g.add(body);
  const torso = mesh(new THREE.SphereGeometry(0.42, 36, 26), feather); torso.scale.set(0.85, 0.72, 1.25); body.add(torso);
  const wings = [-1, 1].map(sx => { const w = new THREE.Group(); w.position.set(sx * 0.24, 0.1, 0.05); body.add(w); const wm = mesh(new THREE.SphereGeometry(0.36, 28, 20), feather); wm.scale.set(0.3, 0.62, 1.2); wm.position.set(sx * 0.03, 0, -0.12); w.add(wm);
    const tip = mesh(new THREE.ConeGeometry(0.1, 0.36, 10), blk); tip.rotation.x = -Math.PI / 2; tip.scale.set(0.5, 1, 1); tip.position.set(sx * 0.05, 0.02, -0.58); w.add(tip); return w; });
  const tail = mesh(new THREE.ConeGeometry(0.18, 0.4, 18), feather); tail.rotation.x = -Math.PI / 2 - 0.3; tail.position.set(0, 0.08, -0.62); body.add(tail);
  // neck
  const segs = []; let parent = new THREE.Group(); parent.position.set(0, 0.12, 0.42); body.add(parent); const SEG = 0.17;
  for (let i = 0; i < 7; i++) { const s = new THREE.Group(); s.position.y = i ? SEG : 0; parent.add(s); const R = 0.08 - i * 0.0035; const c = mesh(new THREE.CapsuleGeometry(R, SEG, 8, 20), feather); c.position.y = SEG / 2; s.add(c); segs.push(s); parent = s; } // overlapping capsules: one smooth neck, no seams
  const head = new THREE.Group(); head.position.y = SEG; parent.add(head);
  const skull = mesh(new THREE.SphereGeometry(0.17, 28, 20), feather); skull.scale.set(0.92, 0.95, 1.12); head.add(skull);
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
// smooth value noise (deterministic) for terrain
function vnoise(seed) { const h = (i, j) => { const q = Math.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453; return q - Math.floor(q); }; const sm = t => t * t * (3 - 2 * t);
  const n = (x, y) => { const i = Math.floor(x), j = Math.floor(y), fx = x - i, fy = y - j, a = h(i, j), b = h(i + 1, j), c = h(i, j + 1), d = h(i + 1, j + 1), u = sm(fx), w = sm(fy); return a + (b - a) * u + (c - a) * w + (a - b - c + d) * u * w; };
  return (x, y, oct = 4) => { let s = 0, a = 0.5, f = 1, t = 0; for (let k = 0; k < oct; k++) { s += a * n(x * f + k * 17.3, y * f - k * 9.1); t += a; a *= 0.5; f *= 2.03; } return s / t; }; }
const sstep = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
// split a triangle soup into one mesh per material bucket; pick(ax, ay, az, ny) -> bucket index or -1 (drop)
function soup(pos, mats, pick, flatShade = true, uvs = null) { const out = mats.map(() => []), ouv = mats.map(() => []);
  const A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(), N = new THREE.Vector3();
  for (let t = 0; t < pos.length; t += 9) { A.fromArray(pos, t); B.fromArray(pos, t + 3); C.fromArray(pos, t + 6); N.subVectors(C, B).cross(new THREE.Vector3().subVectors(A, B)).normalize();
    const k = pick((A.x + B.x + C.x) / 3, (A.y + B.y + C.y) / 3, (A.z + B.z + C.z) / 3, N.y); if (k < 0) continue; for (let j = 0; j < 9; j++) out[k].push(pos[t + j]); if (uvs) for (let j = 0; j < 6; j++) ouv[k].push(uvs[t / 9 * 6 + j]); }
  const g = new THREE.Group(); out.forEach((a, k) => { if (!a.length) return; const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(a, 3)); if (uvs) geo.setAttribute('uv', new THREE.Float32BufferAttribute(ouv[k], 2));
    if (flatShade) geo.computeVertexNormals(); else { const m = BufferGeometryUtilsMerge(geo); m.computeVertexNormals(); g.add(mesh(m, mats[k], false, true)); return; } g.add(mesh(geo, mats[k], false, true)); }); return g; }
function BufferGeometryUtilsMerge(geo) { // weld identical positions so normals come out smooth
  const p = geo.attributes.position, uv = geo.attributes.uv, map = new Map(), idx = [], P = [], U = [];
  for (let i = 0; i < p.count; i++) { const k = `${Math.round(p.getX(i) * 100)},${Math.round(p.getY(i) * 100)},${Math.round(p.getZ(i) * 100)}`; let j = map.get(k); if (j === undefined) { j = P.length / 3; map.set(k, j); P.push(p.getX(i), p.getY(i), p.getZ(i)); if (uv) U.push(uv.getX(i), uv.getY(i)); } idx.push(j); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); if (uv) g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(idx); return g; }
// a faceted mountain range: a displaced strip, ridged peaks, rock on steep faces, snow above snowAt
function range({ w, d, sx, sz, z, hmax, seed, freq, base, rock, snow, snowAt = 1e9, x = 0, rot = 0 }) { const N = vnoise(seed);
  const geo = new THREE.PlaneGeometry(w, d, sx, sz); geo.rotateX(-Math.PI / 2); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const px = p.getX(i), pz = p.getZ(i); const t = pz / d + 0.5; const env = Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, t))), 0.7) * sstep(w / 2, w / 2 * 0.82, Math.abs(px));
    const rd = 1 - Math.abs(2 * N(px * freq, pz * freq, 4) - 1); const big = N(px * freq * 0.35 + 7, pz * freq * 0.35, 3);
    p.setY(i, hmax * env * (0.25 + 0.75 * big * big * 1.6) * (0.45 + 0.75 * rd * rd) - 3); }
  const g2 = geo.toNonIndexed(); const N2 = vnoise(seed + 5);
  const m = soup(g2.attributes.position.array, [toon(base), toon(rock), toon(snow, { emissive: '#ffffff', ei: 0.12 })], (ax, ay, az, ny) => ay > snowAt * (0.85 + 0.3 * N2(ax * 0.05, az * 0.05)) && ny > 0.35 ? 2 : (ny < 0.72 ? 1 : 0));
  m.position.set(x, 0, z); m.rotation.y = rot; return m; }
// smooth sand dunes / shore hills with scrub
function dunes({ w, d, sx, sz, x = 0, z, hmax, seed, freq, col, rot = 0 }) { const N = vnoise(seed); const geo = new THREE.PlaneGeometry(w, d, sx, sz); geo.rotateX(-Math.PI / 2); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const px = p.getX(i), pz = p.getZ(i); const t = pz / d + 0.5; const env = Math.sin(Math.PI * Math.min(1, Math.max(0, t))) * sstep(w / 2, w / 2 * 0.8, Math.abs(px)); const n = N(px * freq, pz * freq, 3); p.setY(i, hmax * env * (0.3 + n * n * 1.4) - 1.5); }
  geo.computeVertexNormals(); const m = mesh(geo, toon(col), false, true); m.position.set(x, 0, z); m.rotation.y = rot; return m; }
// a tiny far-off flamingo (static), ~1.3 m
function farBird(r, mats) { const g = new THREE.Group(); const [pk, lg, bk] = mats; const b = mesh(new THREE.SphereGeometry(0.28, 10, 8), pk, false, false); b.scale.set(0.8, 0.65, 1.3); b.position.y = 0.95; g.add(b);
  const dip = r() < 0.35; const n1 = cyl(0.05, 0.05, 0.45, pk, 6); const h = mesh(new THREE.SphereGeometry(0.1, 8, 6), pk, false, false); const k = mesh(new THREE.ConeGeometry(0.04, 0.14, 6), bk, false, false);
  if (dip) { n1.position.set(0, 0.75, 0.38); n1.rotation.x = 2.3; h.position.set(0, 0.5, 0.52); k.position.set(0, 0.42, 0.58); k.rotation.x = Math.PI; }
  else { n1.position.set(0, 1.25, 0.3); n1.rotation.x = 0.3; h.position.set(0, 1.5, 0.36); k.position.set(0, 1.47, 0.48); k.rotation.x = Math.PI / 2 + 0.6; }
  g.add(n1, h, k); for (const sx of [-1, 1]) { if (sx > 0 && r() < 0.4) continue; const l = cyl(0.015, 0.015, 0.8, lg, 4); l.position.set(sx * 0.06, 0.4, 0); g.add(l); } g.rotation.y = r() * 6.28; return g; }
function gull(r) { const g = new THREE.Group(); const m = toon('#3a3040'); for (const sx of [-1, 1]) { const w = box(0.9, 0.05, 0.18, m); w.position.x = sx * 0.4; w.rotation.z = sx * 0.35; g.add(w); } return g; }

export function makeLake() { const g = new THREE.Group(); g.position.copy(LAKE); const r = rng(77);
  const ground = mesh(new THREE.PlaneGeometry(1600, 1600), toon('#ffffff', { map: sand([220, 220]) }), false, true); ground.rotation.x = -Math.PI / 2; g.add(ground);
  // glossy turquoise lake: real reflections in the final render
  const wm = toon('#ffffff', { map: waterT([30, 30]), emissive: '#2a8aa0', ei: 0.1 }); wm.color.set('#43b9bf'); wm.userData.rough = 0.07;
  const water = mesh(new THREE.CircleGeometry(185, 96), wm, false, true); water.rotation.x = -Math.PI / 2; water.position.set(0, WATER_Y, -60); g.add(water);
  // sandbars and salt-crusted islands: a noise heightfield; the wading area and the nest flat are kept clear
  const N = vnoise(3), N2 = vnoise(9); const NESTC = [7.5, 20.5];
  const hAt = (x, z) => { let h = -0.75 + 1.65 * N(x * 0.03, z * 0.03, 4) + 0.18 * (N2(x * 0.18, z * 0.18, 2) - 0.5);
    h = Math.min(h, 0.95 + 0.25 * N2(x * 0.05, z * 0.05)); const ex = Math.hypot(x / 11, (z + 3) / 14); h = Math.min(h, 0.05) + (h - Math.min(h, 0.05)) * sstep(1.0, 1.6, ex);
    const dn = Math.hypot(x - NESTC[0], z - NESTC[1]); const k = sstep(6.5, 4.0, dn); h = h * (1 - k) + 0.37 * k; return h; };
  const TW = 340, TD = 320, TS = 1.1; const tg = new THREE.PlaneGeometry(TW, TD, Math.round(TW / TS), Math.round(TD / TS)); tg.rotateX(-Math.PI / 2); tg.translate(0, 0, -95); const tp = tg.attributes.position;
  for (let i = 0; i < tp.count; i++) tp.setY(i, hAt(tp.getX(i), tp.getZ(i)));
  const tn = tg.toNonIndexed(); const uv = tn.attributes.uv.array.slice().map(u => u * 90);
  const wet = toon('#a88c6e'), saltM = toon('#ffffff', { map: salt([1, 1]) }), sandM = toon('#ffffff', { map: sand([1, 1]) }); saltM.color.set('#f6ece8'); sandM.color.set('#efdcb8');
  const isl = soup(tn.attributes.position.array, [wet, saltM, sandM], (ax, ay) => ay < WATER_Y - 0.05 ? -1 : (ay < 0.5 ? 0 : ay < 0.78 ? 1 : 2), false, uv); g.add(isl);
  // shore dressing on the islands: pebbles, reed clumps, salt cones
  let placed = 0; for (let i = 0; i < 4000 && placed < 140; i++) { const x = (r() - 0.5) * 220, z = -10 - r() * 200; const h = hAt(x, z); if (h < 0.45 || h > 1.0) continue; placed++;
    if (placed % 3 === 0) { const sm = [toon('#7a9a4a'), toon('#8aa858'), toon('#6a8a44')][placed % 3 === 0 ? (placed >> 2) % 3 : 0]; for (let k = 0; k < 3; k++) { const bu = mesh(new THREE.IcosahedronGeometry(0.35 + r() * 0.35, 1), sm, false, true); bu.scale.y = 0.6; bu.position.set(x + (r() - 0.5) * 1.2, h + 0.1, z + (r() - 0.5) * 1.2); g.add(bu); } }
    else if (placed % 3 === 1) { const k = rock(r, 0.15 + r() * 0.35); k.position.set(x, h + 0.05, z); g.add(k); }
    else { const c = mesh(new THREE.ConeGeometry(0.25 + r() * 0.3, 0.3 + r() * 0.4, 7), saltM, false, true); c.position.set(x, h + 0.1, z); g.add(c); } }
  // nesting mounds on the mud flat (right side, near camera)
  const nests = []; for (const [x, z] of [[6, 18], [8.5, 20], [4.5, 21.5], [10, 23]]) { const n = nestMound(); n.position.set(x, 0, z); g.add(n); nests.push(n); }
  for (let i = 0; i < 20; i++) { const rd = reeds(r); rd.position.set(-14 + r() * 8 - (i % 2) * 30, 0, 14 + r() * 14); g.add(rd); }
  for (let i = 0; i < 10; i++) { const k = rock(r, 0.4 + r() * 0.8); k.position.set(-20 + r() * 40, 0.2, 22 + r() * 10); g.add(k); }
  // distant flocks wading on the lake
  const fm = [toon('#f07a98'), toon('#e8889a'), toon('#2a2030')]; for (let c = 0; c < 9; c++) { const cx = -110 + c * 27 + (r() - 0.5) * 12, cz = -28 - r() * 120; for (let k = 0; k < 9; k++) { const x = cx + (r() - 0.5) * 14, z = cz + (r() - 0.5) * 8; if (Math.hypot(x / 11, (z + 3) / 14) < 1.8 || hAt(x, z) > 0.3) continue; const b = farBird(r, fm); b.position.set(x, WATER_Y - 0.3, z); b.scale.setScalar(0.9 + r() * 0.3); g.add(b); } }
  for (let i = 0; i < 14; i++) { const b = gull(r); b.position.set(-60 + r() * 120, 28 + r() * 30, -60 - r() * 120); b.rotation.y = r() * 6.28; b.scale.setScalar(1.2 + r()); g.add(b); }
  // shore hills, red mesas, snowy volcanic peaks: three depth layers for real parallax and aerial perspective
  g.add(dunes({ w: 900, d: 90, sx: 180, sz: 18, z: -255, hmax: 16, seed: 2, freq: 0.03, col: '#dcbc8c' }));
  g.add(dunes({ w: 320, d: 120, sx: 64, sz: 24, x: -235, z: -70, hmax: 13, seed: 4, freq: 0.035, col: '#d8b88a', rot: Math.PI / 2 }));
  g.add(dunes({ w: 320, d: 120, sx: 64, sz: 24, x: 235, z: -70, hmax: 13, seed: 6, freq: 0.035, col: '#d8b88a', rot: -Math.PI / 2 }));
  g.add(range({ w: 1300, d: 140, sx: 150, sz: 16, z: -380, hmax: 62, seed: 11, freq: 0.016, base: '#c48a62', rock: '#a86a4c', snow: '#f4eee8' }));
  g.add(range({ w: 1900, d: 200, sx: 170, sz: 18, z: -620, hmax: 150, seed: 21, freq: 0.009, base: '#8a7ea0', rock: '#6e6488', snow: '#f8f6fa', snowAt: 95 }));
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
  // lush planted bank instead of a flat hedge: mixed bushes, big leaves and flowers
  const gm = ['#3e7a34', '#4e8a3a', '#5e9a44', '#2f6a30'].map(c => toon(c)); for (let i = 0; i < 70; i++) { const bu = mesh(new THREE.IcosahedronGeometry(0.9 + r() * 1.1, 1), gm[i % 4], false, true); bu.scale.set(1.2, 0.8 + r() * 0.4, 1); bu.position.set(-40 + i * 1.16 + (r() - 0.5), 0.6 + r() * 0.6, -19 - r() * 2.5); g.add(bu); }
  const fl = ['#f2547a', '#ffd23a', '#ffffff', '#f08a2a'].map(c => toon(c)); for (let i = 0; i < 90; i++) { const d = mesh(new THREE.IcosahedronGeometry(0.09, 0), fl[i % 4], false, false); d.position.set(-38 + r() * 76, 0.9 + r() * 1.2, -17.6 - r() * 1.5); g.add(d); }
  for (let i = 0; i < 16; i++) { const lf = mesh(new THREE.SphereGeometry(1, 12, 8), gm[(i + 1) % 4], false, true); lf.scale.set(0.9, 0.08, 0.35); const a = -Math.PI + r() * Math.PI; lf.position.set(Math.cos(a) * 14.2, 0.35, -4 + Math.sin(a) * 10); lf.rotation.set(0, r() * 6.28, -0.4); g.add(lf); }
  // mossy rock cliffs and green ranges behind the zoo
  g.add(range({ w: 160, d: 40, sx: 80, sz: 14, z: -48, hmax: 16, seed: 31, freq: 0.06, base: '#6aa048', rock: '#9a8e80', snow: '#6aa048' }));
  g.add(range({ w: 900, d: 140, sx: 120, sz: 14, z: -190, hmax: 55, seed: 33, freq: 0.014, base: '#5e9448', rock: '#6e7e6a', snow: '#5e9448' }));
  const hut = new THREE.Group(); hut.position.set(12, 0, -14); g.add(hut); const hb = box(5, 3, 4, toon('#d8c098')); hb.position.y = 1.5; hut.add(hb); const rf = mesh(new THREE.ConeGeometry(4.2, 2.4, 4), toon('#a88a4a')); rf.rotation.y = Math.PI / 4; rf.position.y = 4.2; hut.add(rf); const dr = box(1.2, 2, 0.1, toon('#6a4a30')); dr.position.set(0, 1, 2.02); hut.add(dr);
  for (let i = 0; i < 20; i++) { const t = palm(r, 1.2 + r() * 0.5); t.position.set(-60 + i * 6 + r() * 3, 0, -26 - r() * 10); g.add(t); }
  const hm = [toon('#6aa04a'), toon('#7aa84e')]; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, d = 180 + r() * 60, R = 40 + r() * 30; const h = mesh(new THREE.SphereGeometry(1, 24, 12), hm[i % 2], false, true); h.scale.set(R * 1.6, R * 0.3, R); h.position.set(Math.cos(a) * d, -3, Math.sin(a) * d); g.add(h); }
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; const c = cloud(r, cm, 5 + r() * 5); c.position.set(Math.cos(a) * (120 + r() * 80), 40 + r() * 25, Math.sin(a) * (120 + r() * 80)); g.add(c); }
  g.userData = { pond }; return g; }
