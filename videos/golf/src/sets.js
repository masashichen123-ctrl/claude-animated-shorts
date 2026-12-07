import * as THREE from 'three';
import { toon, flat, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';

const v = (x, y, z) => new THREE.Vector3(x, y, z);

// ---------- geometry helpers ----------
// prism from a shape (ExtrudeGeometry's caps are unreliable here, so caps are ShapeGeometry)
export function prism(shape, depth, mat, seg = 8) {
  const g = new THREE.Group(); const side = new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: false, curveSegments: seg }); side.translate(0, 0, -depth / 2);
  g.add(mesh(side, mat)); for (const z of [depth / 2, -depth / 2]) { const c = new THREE.ShapeGeometry(shape, seg); c.translate(0, 0, z); g.add(mesh(c, mat)); } return g;
}
export function rrect(w, h, r, cx = 0, cy = 0, path = new THREE.Shape(), cw = false) {
  const x0 = cx - w / 2, y0 = cy - h / 2; r = Math.min(r, w / 2, h / 2);
  if (!cw) { path.moveTo(x0 + r, y0); path.lineTo(x0 + w - r, y0); path.quadraticCurveTo(x0 + w, y0, x0 + w, y0 + r); path.lineTo(x0 + w, y0 + h - r); path.quadraticCurveTo(x0 + w, y0 + h, x0 + w - r, y0 + h); path.lineTo(x0 + r, y0 + h); path.quadraticCurveTo(x0, y0 + h, x0, y0 + h - r); path.lineTo(x0, y0 + r); path.quadraticCurveTo(x0, y0, x0 + r, y0); }
  else { path.moveTo(x0 + r, y0); path.quadraticCurveTo(x0, y0, x0, y0 + r); path.lineTo(x0, y0 + h - r); path.quadraticCurveTo(x0, y0 + h, x0 + r, y0 + h); path.lineTo(x0 + w - r, y0 + h); path.quadraticCurveTo(x0 + w, y0 + h, x0 + w, y0 + h - r); path.lineTo(x0 + w, y0 + r); path.quadraticCurveTo(x0 + w, y0, x0 + w - r, y0); path.lineTo(x0 + r, y0); }
  return path;
}
function rrectRing(w, h, r, w2, h2, r2) { const s = rrect(w, h, r); s.holes.push(rrect(w2, h2, r2, 0, 0, new THREE.Path(), true)); return s; }
const box = (w, h, d, m, cast = true, recv = true) => mesh(new THREE.BoxGeometry(w, h, d), m, cast, recv);
const cyl = (r1, r2, h, m, seg = 16) => mesh(new THREE.CylinderGeometry(r1, r2, h, seg), m);
const at = (o, x, y, z, ry = 0) => { o.position.set(x, y, z); o.rotation.y = ry; return o; };
const TX = {};
function tex(name, w, h, draw, rep) { const k = name + (rep ? rep.join('x') : ''); if (!TX[k]) TX[k] = canvasTex(w, h, draw, rep ? { repeat: rep } : {}); return TX[k]; }
const brick = rep => tex('brick', 512, 512, (g, w, h) => { const r = rng(21); g.fillStyle = '#d8cbb5'; g.fillRect(0, 0, w, h); const bw = 64, bh = 28; for (let y = 0; y < h; y += bh) for (let x = -bw; x < w; x += bw) { const ox = (y / bh % 2) * bw / 2; const l = 0.8 + r() * 0.3; g.fillStyle = `rgb(${Math.round(160 * l)},${Math.round(76 * l)},${Math.round(56 * l)})`; g.fillRect(x + ox + 2, y + 2, bw - 4, bh - 4); g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(x + ox + 2, y + bh - 6, bw - 4, 4); } }, rep);
const planks = rep => tex('planks', 512, 512, (g, w, h) => { const r = rng(31); const pw = 64; for (let x = 0; x < w; x += pw) { const l = 0.8 + r() * 0.25; g.fillStyle = `rgb(${Math.round(150 * l)},${Math.round(98 * l)},${Math.round(58 * l)})`; g.fillRect(x, 0, pw, h); g.strokeStyle = 'rgba(70,40,20,0.35)'; for (let k = 0; k < 6; k++) { g.beginPath(); const y = r() * h; g.moveTo(x + 4, y); g.bezierCurveTo(x + 20, y + 30, x + 40, y - 30, x + pw - 4, y + 10); g.stroke(); }
  g.fillStyle = 'rgba(40,20,10,0.6)'; g.fillRect(x, 0, 3, h); const cut = r() * h; g.fillRect(x, cut, pw, 3); } }, rep);

export function makeStar(color = '#ffe14a') { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 - Math.PI / 2, r = i % 2 ? 0.42 : 1; i ? s.lineTo(Math.cos(a) * r, Math.sin(a) * r) : s.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
  const m = mesh(new THREE.ShapeGeometry(s), flat(color, { side: THREE.DoubleSide }), false, false); const g = new THREE.Group(); g.add(m); return g; }
export function makeArrow(color = '#ff8a2a', len = 1, rad = 0.07) { const g = new THREE.Group(); const m = toon(color, { emissive: color, ei: 0.5 }); const sh = cyl(rad, rad, len * 0.62, m, 10); sh.position.y = len * 0.31; g.add(sh); const hd = cyl(0, rad * 2.6, len * 0.38, m, 12); hd.position.y = len * 0.81; g.add(hd); return g; } // points +y
export function makeCloudSea(n, spread, seed, y = 0) { const g = new THREE.Group(); const r = rng(seed); const m = toon('#ffffff', { emissive: '#fff4e6', ei: 0.55 }); const geo = new THREE.SphereGeometry(1, 14, 10);
  const im = new THREE.InstancedMesh(geo, m, n); const M = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), p = new THREE.Vector3();
  for (let i = 0; i < n; i++) { const d = Math.pow(r(), 0.7) * spread, a = r() * Math.PI * 2; const sz = 4 + r() * 9; p.set(Math.cos(a) * d, y + r() * 2.5, Math.sin(a) * d); s.set(sz * 1.6, sz * 0.55, sz * 1.3); M.compose(p, q, s); im.setMatrixAt(i, M); }
  im.receiveShadow = false; im.castShadow = false; g.add(im); return g; }

export function signTex(text, bg, fg, w = 512, h = 128, font = 64, serif = true) { return tex('sign' + text + bg + fg + w, w, h, (g) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = fg; g.lineWidth = Math.max(4, h / 16); g.strokeRect(h / 16, h / 16, w - h / 8, h - h / 8); g.fillStyle = fg; g.font = `bold ${font}px ${serif ? 'Georgia, serif' : 'Nunito, sans-serif'}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, w / 2, h / 2 + 4); }); }

export const LINKS = new THREE.Vector3(0, 0, 0), SHOP = new THREE.Vector3(500, 0, 0), RANGE = new THREE.Vector3(1500, 0, 0);
export { box, cyl, v };

// ---------- golf textures ----------
const turf = rep => tex('turf', 256, 256, (g, w, h) => { g.fillStyle = '#c8d0b0'; g.fillRect(0, 0, w, h); const r = rng(42); for (let i = 0; i < 7000; i++) { const l = 150 + r() * 105; g.fillStyle = `rgba(${l - 30},${l},${l - 60},0.55)`; g.fillRect(r() * w, r() * h, 1, 2 + r() * 4); } }, rep);
const mown = (a, b, rep) => tex('mown' + a + b, 256, 256, (g, w, h) => { g.fillStyle = a; g.fillRect(0, 0, w, h / 2); g.fillStyle = b; g.fillRect(0, h / 2, w, h / 2); const r = rng(44); for (let i = 0; i < 5000; i++) { g.fillStyle = r() < 0.5 ? 'rgba(30,60,10,0.18)' : 'rgba(220,240,160,0.12)'; g.fillRect(r() * w, r() * h, 1, 3); } }, rep);
const sandTex = rep => tex('sand', 256, 256, (g, w, h) => { g.fillStyle = '#dcc694'; g.fillRect(0, 0, w, h); const r = rng(45); for (let i = 0; i < 6000; i++) { const l = r(); g.fillStyle = l < 0.5 ? 'rgba(150,120,70,0.25)' : 'rgba(255,245,210,0.3)'; g.fillRect(r() * w, r() * h, 2, 2); } g.strokeStyle = 'rgba(160,130,80,0.25)'; g.lineWidth = 2; for (let y = 8; y < h; y += 16) { g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= w; x += 16) g.lineTo(x, y + Math.sin(x * 0.08 + y) * 3); g.stroke(); } }, rep);
const stone = (base, rep) => tex('stone' + base, 512, 512, (g, w, h) => { const r = rng(51); const c = new THREE.Color(base); g.fillStyle = '#4a4440'; g.fillRect(0, 0, w, h); let y = 0;
  while (y < h) { const rh = 34 + r() * 30; let x = -r() * 40; while (x < w) { const sw = 50 + r() * 70; const l = 0.75 + r() * 0.4; g.fillStyle = `rgb(${Math.round(c.r * 255 * l)},${Math.round(c.g * 255 * l)},${Math.round(c.b * 255 * l)})`; g.beginPath(); g.roundRect(x + 3, y + 3, sw - 6, rh - 6, 10); g.fill();
    g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(x + 6, y + rh - 12, sw - 12, 6); x += sw; } y += rh; }
  for (let i = 0; i < 3000; i++) { g.fillStyle = r() < 0.5 ? 'rgba(0,0,0,0.07)' : 'rgba(255,255,255,0.06)'; g.fillRect(r() * w, r() * h, 2, 2); } }, rep);
const slate = rep => tex('slate', 256, 256, (g, w, h) => { const r = rng(52); g.fillStyle = '#2e3236'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 24) for (let x = -(y / 24 % 2) * 20; x < w; x += 40) { const l = 50 + r() * 30; g.fillStyle = `rgb(${l},${l + 4},${l + 10})`; g.fillRect(x + 1, y + 1, 38, 22); } }, rep);
const thatch = rep => tex('thatch', 256, 256, (g, w, h) => { const r = rng(53); g.fillStyle = '#a8864a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 4000; i++) { const l = r(); g.strokeStyle = l < 0.5 ? 'rgba(90,64,30,0.4)' : 'rgba(230,200,130,0.4)'; g.beginPath(); const x = r() * w, y = r() * h; g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * 4, y + 14); g.stroke(); } }, rep);
const seaTex = rep => tex('sea', 512, 512, (g, w, h) => { g.fillStyle = '#3d7a98'; g.fillRect(0, 0, w, h); const r = rng(54); for (let i = 0; i < 900; i++) { g.strokeStyle = r() < 0.6 ? 'rgba(220,240,255,0.35)' : 'rgba(20,60,90,0.35)'; g.lineWidth = 2; const x = r() * w, y = r() * h, l = 10 + r() * 30; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + l / 2, y - 4, x + l, y); g.stroke(); } }, rep);
const lime = rep => stone('#e4dccb', rep);

// ---------- golf balls ----------
function fib(n) { const pts = []; const ga = Math.PI * (3 - Math.sqrt(5)); for (let i = 0; i < n; i++) { const y = 1 - (i + 0.5) / n * 2, r = Math.sqrt(1 - y * y), a = i * ga; pts.push(v(Math.cos(a) * r, y, Math.sin(a) * r)); } return pts; }
const GEO = {};
// sphere of radius 1 with dents: list of { c: unit vec, r: angular radius, d: depth, stretch? }
function dentSphere(key, dents, seg = [240, 160], dirt = null) { if (GEO[key]) return GEO[key];
  const geo = new THREE.SphereGeometry(1, seg[0], seg[1]); const p = geo.attributes.position; const n = new THREE.Vector3(); const col = dirt ? new Float32Array(p.count * 3) : null;
  for (let i = 0; i < p.count; i++) { n.fromBufferAttribute(p, i).normalize(); let d = 0;
    for (const D of dents) { const dot = n.dot(D.c); if (dot < D.cos) continue; let a = Math.acos(Math.min(1, dot)); if (D.dir) { const t = n.clone().sub(D.c).dot(D.dir); const along = t / D.str; const perp = Math.sqrt(Math.max(0, a * a - t * t)); a = Math.sqrt(along * along + perp * perp); }
      const k = a / D.r; if (k < 1) d = Math.max(d, D.d * (1 - k * k)); }
    const rr = 1 - d; p.setXYZ(i, n.x * rr, n.y * rr, n.z * rr); if (col) { const l = 1 - Math.min(1, d / 0.06) * dirt; col.set([l, l * 0.97, l * 0.92], i * 3); } }
  if (col) geo.setAttribute('color', new THREE.BufferAttribute(col, 3)); geo.computeVertexNormals(); GEO[key] = geo; return geo; }
export function dimpleGeo() { return dentSphere('dimple', fib(330).map(c => ({ c, r: 0.092, d: 0.026, cos: Math.cos(0.092) })), [300, 200]); }
export function scuffGeo() { const r = rng(91); const dents = []; for (let i = 0; i < 46; i++) { const c = v(r() - 0.5, r() - 0.5, r() - 0.5).normalize(); const nick = r() < 0.4; const rad = nick ? 0.05 + r() * 0.05 : 0.08 + r() * 0.16;
    const D = { c, r: rad, d: 0.02 + r() * 0.05, cos: Math.cos(nick ? rad * 4 : rad) }; if (nick) { const t = v(r() - 0.5, r() - 0.5, r() - 0.5).cross(c).normalize(); D.dir = t; D.str = 3.5; } dents.push(D); }
  return dentSphere('scuff', dents, [260, 180], 0.45); }
export function makeBall(kind = 'dimple', R = 0.045) { const g = new THREE.Group(); let m;
  if (kind === 'dimple') m = mesh(dimpleGeo(), toon('#f4f4f0', { emissive: '#ffffff', ei: 0.04 }));
  else if (kind === 'scuff') { const mat = toon('#e2d6b8', { emissive: '#3a2a10', ei: 0.1 }); mat.vertexColors = true; m = mesh(scuffGeo(), mat); }
  else { m = mesh(new THREE.SphereGeometry(1, 40, 28), toon(kind === 'gutty' ? '#efe8d6' : '#fbfbf8', { emissive: '#ffffff', ei: 0.18 }));
    const sh = mesh(new THREE.SphereGeometry(0.22, 12, 8), flat('#ffffff', { transparent: true, opacity: 0.85 }), false, false); sh.scale.set(1, 0.6, 0.3); sh.position.set(-0.42, 0.55, 0.62); sh.lookAt(-0.9, 1.2, 1.4); sh.userData.noInk = true; m.add(sh); }
  g.add(m); g.scale.setScalar(R); g.userData.core = m; return g; }

// ---------- clubs ----------
export function makeClub(kind = 'hickory') { const g = new THREE.Group(); // hangs from grip at origin along -y
  const L = kind === 'driver' ? 1.08 : 1.02; const shaftM = toon(kind === 'driver' ? '#a8aeb6' : '#8a5a2e'); const sh = cyl(0.011, 0.014, L, shaftM, 6); sh.position.y = -L / 2; g.add(sh);
  const grip = cyl(0.02, 0.018, 0.26, toon(kind === 'driver' ? '#1d1d22' : '#3a2a1e'), 8); grip.position.y = -0.13; g.add(grip);
  const head = new THREE.Group(); head.position.y = -L; g.add(head);
  if (kind === 'driver') { const hd = mesh(new THREE.SphereGeometry(0.085, 16, 10), toon('#202228')); hd.scale.set(1.15, 0.62, 0.9); hd.position.set(0.07, 0.0, 0.0); head.add(hd); const face = box(0.012, 0.08, 0.13, toon('#8a9098')); face.position.set(0.07, 0, 0.078); face.rotation.y = Math.PI / 2; head.add(face); }
  else { const hd = mesh(new THREE.CapsuleGeometry(0.03, 0.14, 4, 10), toon('#5a321a')); hd.rotation.z = Math.PI / 2; hd.scale.set(1, 1, 0.75); hd.position.set(0.09, 0.0, 0); head.add(hd); const sole = box(0.17, 0.012, 0.045, toon('#d8c8a0')); sole.position.set(0.09, -0.028, 0); head.add(sole); const wh = cyl(0.016, 0.016, 0.03, toon('#1e1a18'), 6); wh.position.set(0.0, 0.03, 0); head.add(wh); }
  g.userData.head = head; g.userData.len = L + 0.03; return g; }

// ---------- grass blades (instanced) for close-ups ----------
export function bladeField(n, rad, seed, cols = ['#5f7f2c', '#6f9234', '#4f6e24', '#80a040'], hmin = 0.03, hmax = 0.08, hole = 0) { const r = rng(seed);
  const geo = new THREE.ConeGeometry(0.004, 1, 3); geo.translate(0, 0.5, 0); const im = new THREE.InstancedMesh(geo, toon('#ffffff'), n); const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), s = new THREE.Vector3(), p = new THREE.Vector3();
  for (let i = 0; i < n; i++) { let d; do { d = Math.sqrt(r()) * rad; } while (d < hole); const a = r() * Math.PI * 2; p.set(Math.cos(a) * d, 0, Math.sin(a) * d); q.setFromEuler(e.set((r() - 0.5) * 0.5, r() * 6, (r() - 0.5) * 0.5)); s.set(1 + r(), hmin + r() * (hmax - hmin), 1 + r()); M.compose(p, q, s); im.setMatrixAt(i, M); im.setColorAt(i, new THREE.Color(cols[Math.floor(r() * cols.length)])); }
  im.castShadow = false; im.receiveShadow = true; im.userData.noInk = true; return im; }
// generic instanced scatter: geo, positions fn(i) -> {p, s, ry, c}
function scatter(geo, mat, n, fn, ink = true) { const im = new THREE.InstancedMesh(geo, mat, n); const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), s = new THREE.Vector3(), p = new THREE.Vector3();
  for (let i = 0; i < n; i++) { const o = fn(i); p.copy(o.p); q.setFromEuler(e.set(o.rx || 0, o.ry || 0, o.rz || 0)); s.copy(o.s); M.compose(p, q, s); im.setMatrixAt(i, M); if (o.c) im.setColorAt(i, new THREE.Color(o.c)); }
  im.castShadow = true; im.receiveShadow = true; if (!ink) im.userData.noInk = true; return im; }
function makeSheep() { const g = new THREE.Group(); const wool = toon('#efe9dc'), blk = toon('#1d1b20');
  for (const [x, y, z, s] of [[0, 0.62, 0, 0.36], [0.22, 0.66, 0.05, 0.27], [-0.22, 0.64, -0.03, 0.28], [0.05, 0.82, 0.02, 0.25], [-0.1, 0.6, 0.14, 0.24], [0.08, 0.6, -0.14, 0.24]]) { const b = mesh(new THREE.SphereGeometry(s, 12, 9), wool); b.position.set(x, y, z); g.add(b); }
  const head = new THREE.Group(); head.position.set(0.42, 0.68, 0); g.add(head); const hd = mesh(new THREE.SphereGeometry(0.13, 12, 9), blk); hd.scale.set(1.3, 0.9, 0.85); hd.position.x = 0.08; head.add(hd);
  for (const sz of [-1, 1]) { const ear = mesh(new THREE.SphereGeometry(0.05, 8, 6), blk); ear.scale.set(0.5, 0.4, 1.4); ear.position.set(0.0, 0.06, sz * 0.12); head.add(ear); const eye = mesh(new THREE.SphereGeometry(0.02, 6, 5), toon('#ffffff', { emissive: '#ffffff', ei: 0.5 })); eye.position.set(0.12, 0.04, sz * 0.07); head.add(eye); }
  for (const [x, z] of [[0.2, 0.12], [0.2, -0.12], [-0.2, 0.12], [-0.2, -0.12]]) { const l = cyl(0.025, 0.025, 0.42, blk, 6); l.position.set(x, 0.21, z); g.add(l); }
  g.userData.head = head; return g; }
function makeCottage(w, d, roofTex, wallTex) { const g = new THREE.Group(); const wall = toon('#ffffff', { map: wallTex }); const b = box(w, 2.6, d, wall); b.position.y = 1.3; g.add(b);
  const sh = new THREE.Shape(); sh.moveTo(-d / 2 - 0.35, 0); sh.lineTo(0, 2.0); sh.lineTo(d / 2 + 0.35, 0); sh.lineTo(-d / 2 - 0.35, 0); const roof = prism(sh, w + 0.5, toon('#ffffff', { map: roofTex })); roof.rotation.y = Math.PI / 2; roof.position.y = 2.6; g.add(roof);
  const ch = box(0.6, 1.4, 0.6, wall); ch.position.set(w / 2 - 0.4, 4.2, 0); g.add(ch);
  const door = box(0.9, 1.8, 0.08, toon('#5a3a22')); door.position.set(0, 0.9, d / 2 + 0.02); g.add(door);
  for (const x of [-w / 3, w / 3]) { const win = box(0.8, 0.7, 0.06, toon('#ffd890', { emissive: '#ffb850', ei: 0.7 })); win.position.set(x, 1.5, d / 2 + 0.02); g.add(win); const fr = box(0.9, 0.08, 0.1, toon('#f4f0e6')); fr.position.set(x, 1.13, d / 2 + 0.03); g.add(fr); }
  return g; }
function makeBarrel() { const g = new THREE.Group(); const b = cyl(0.36, 0.32, 0.85, toon('#ffffff', { map: planks([2, 1]) }), 16); b.position.y = 0.425; g.add(b);
  for (const y of [0.15, 0.7]) { const band = mesh(new THREE.TorusGeometry(0.35, 0.018, 4, 20), toon('#3a3634')); band.rotation.x = Math.PI / 2; band.position.y = y; g.add(band); } return g; }
function makeFlag(col = '#d0302a', h = 2.4) { const g = new THREE.Group(); const pole = cyl(0.025, 0.025, h, toon('#f4f0e6'), 8); pole.position.y = h / 2; g.add(pole);
  const flag = new THREE.Group(); flag.position.y = h - 0.3; g.add(flag); const fl = mesh(new THREE.PlaneGeometry(0.7, 0.45, 6, 1), toon(col, { side: THREE.DoubleSide })); fl.position.x = 0.35; flag.add(fl); g.userData.flag = fl; return g; }
export function waveFlag(fl, f) { const p = fl.geometry.attributes.position; if (!fl.userData.x0) fl.userData.x0 = Array.from({ length: p.count }, (_, i) => p.getX(i)); for (let i = 0; i < p.count; i++) { const x = fl.userData.x0[i]; p.setZ(i, Math.sin(f * 0.25 - x * 7) * 0.08 * (x + 0.35)); } p.needsUpdate = true; fl.geometry.computeVertexNormals(); }

// ---------- LINKS: 19th-century Scottish seaside course. Tee at origin, fairway runs to -z, sea far to +x ----------
const sstep = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export function hAt(x, z) { const und = 0.35 * Math.sin(x * 0.09 + 1) * Math.sin(z * 0.07) + 0.25 * Math.sin(x * 0.23 + z * 0.15);
  const off = sstep(16, 30, Math.abs(x)) * (1 - sstep(60, 90, z)); const dune = 6.5 * sstep(36, 58, x) * (0.65 + 0.35 * Math.sin(z * 0.06 + x * 0.05)) * (1 - sstep(96, 124, x));
  const hills = 3.5 * sstep(-30, -70, x) * (0.6 + 0.4 * Math.sin(z * 0.03)); const beach = -2.2 * sstep(112, 136, x);
  const flat = 1 - Math.max(off, sstep(40, 70, z)); return und * (1 - flat) * (1 + off * 2) + off * (dune + hills) + beach; }
export function makeLinks() { const g = new THREE.Group(); g.position.copy(LINKS);
  // terrain with vertex colours over a fine turf texture
  const tg = new THREE.PlaneGeometry(700, 700, 220, 220); tg.rotateX(-Math.PI / 2); const p = tg.attributes.position; const col = new Float32Array(p.count * 3); const r = rng(61);
  const G1 = new THREE.Color('#6a8a34'), G2 = new THREE.Color('#7d9440'), SAND = new THREE.Color('#d8c48c'), DUNE = new THREE.Color('#a8a060'), c = new THREE.Color();
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i) - 100; p.setZ(i, z); const y = hAt(x, z); p.setY(i, y);
    c.copy(G1).lerp(G2, 0.5 + 0.5 * Math.sin(x * 0.05 + z * 0.08) * Math.sin(z * 0.03)); const dn = sstep(40, 62, x); c.lerp(DUNE, dn * (0.5 + 0.4 * Math.sin(z * 0.2 + x * 0.3))); c.lerp(SAND, sstep(108, 122, x)); col.set([c.r, c.g, c.b], i * 3); }
  tg.setAttribute('color', new THREE.BufferAttribute(col, 3)); tg.computeVertexNormals(); const tm = toon('#ffffff', { map: turf([160, 160]) }); tm.vertexColors = true; const ground = mesh(tg, tm, false, true); g.add(ground);
  const sea = mesh(new THREE.PlaneGeometry(1400, 1800), toon('#ffffff', { map: seaTex([60, 70]), emissive: '#2a5a78', ei: 0.35 }), false, false); sea.rotation.x = -Math.PI / 2; sea.position.set(820, -1.1, -100); g.add(sea);
  // fairway, tee, green
  const fw = mesh(new THREE.PlaneGeometry(30, 230), toon('#ffffff', { map: mown('#86a645', '#79993d', [1, 23]) }), false, true); fw.rotation.x = -Math.PI / 2; fw.position.set(0, 0.03, -120); g.add(fw);
  const tee = mesh(new THREE.PlaneGeometry(7, 6), toon('#ffffff', { map: mown('#8fae4c', '#83a244', [1, 3]) }), false, true); tee.rotation.x = -Math.PI / 2; tee.position.set(0, 0.05, 0.5); g.add(tee);
  for (const x of [-2.6, 2.6]) { const m = mesh(new THREE.SphereGeometry(0.09, 10, 8), toon('#c8302a')); m.position.set(x, 0.12, -1.2); g.add(m); }
  const green = mesh(new THREE.CircleGeometry(10, 40), toon('#ffffff', { map: mown('#97c050', '#8db84a', [6, 6]) }), false, true); green.rotation.x = -Math.PI / 2; green.position.set(2, 0.045, -205); g.add(green);
  const hole = mesh(new THREE.CircleGeometry(0.12, 16), toon('#141010'), false, false); hole.rotation.x = -Math.PI / 2; hole.position.set(3, 0.05, -206); g.add(hole);
  const pin = makeFlag('#d0302a', 2.6); pin.position.set(3, 0, -206); g.add(pin);
  // sand tee for the old balls
  const st = cyl(0.025, 0.09, 0.05, toon('#ffffff', { map: sandTex([1, 1]) }), 14); st.position.set(0, 0.075, 0); g.add(st);
  // pot bunkers
  for (const [x, z, a, b] of [[10, -62, 4, 2.6], [-9, -88, 3.2, 2.2], [7, -128, 3.6, 2.4], [-6, -168, 4.4, 2.8], [9, -190, 3, 2], [-12, -40, 2.6, 1.8]]) { const lip = mesh(new THREE.CircleGeometry(1, 28), toon('#4e6424'), false, true); lip.rotation.x = -Math.PI / 2; lip.scale.set(a + 0.35, b + 0.35, 1); lip.position.set(x, 0.04, z); g.add(lip);
    const s = mesh(new THREE.CircleGeometry(1, 28), toon('#ffffff', { map: sandTex([2, 2]) }), false, true); s.rotation.x = -Math.PI / 2; s.scale.set(a, b, 1); s.position.set(x, 0.05, z); g.add(s); }
  // dry stone wall down the left
  const wall = box(0.8, 1.1, 300, toon('#ffffff', { map: stone('#9a948a', [150, 1]) })); wall.position.set(-17, 0.5, -110); g.add(wall);
  const capg = new THREE.BoxGeometry(0.5, 0.22, 0.34); g.add(scatter(capg, toon('#86807a'), 600, i => ({ p: v(-17, 1.12, 40 - i * 0.5), s: v(1.4, 1, 1), rz: (i % 2 ? 0.25 : -0.25), ry: Math.PI / 2 })));
  // clubhouse behind the tee and cottages
  const ch = new THREE.Group(); ch.position.set(-6, 0, 30); g.add(ch); const chw = toon('#ffffff', { map: stone('#a8a090', [5, 2]) }); const cb = box(18, 6, 9, chw); cb.position.y = 3; ch.add(cb);
  const rsh = new THREE.Shape(); rsh.moveTo(-5, 0); rsh.lineTo(0, 3.4); rsh.lineTo(5, 0); rsh.lineTo(-5, 0); const roof = prism(rsh, 18.8, toon('#ffffff', { map: slate([8, 3]) })); roof.rotation.y = Math.PI / 2; roof.position.y = 6; ch.add(roof);
  for (const x of [-8, 8]) { const cm = box(1.1, 2.2, 1.1, chw); cm.position.set(x, 9.0, 0); ch.add(cm); }
  for (let i = 0; i < 6; i++) for (const y of [1.8, 4.2]) { const x = -7.5 + i * 3; if (Math.abs(x) < 1.5 && y < 3) continue; const wn = box(1.1, 1.4, 0.1, toon('#ffd890', { emissive: '#ffb850', ei: 0.55 })); wn.position.set(x, y, -4.52); ch.add(wn); const sill = box(1.3, 0.12, 0.25, toon('#d8d0c0')); sill.position.set(x, y - 0.76, -4.55); ch.add(sill); }
  const door = box(1.6, 2.6, 0.12, toon('#4a2a18')); door.position.set(0, 1.3, -4.52); ch.add(door);
  const sign = mesh(new THREE.PlaneGeometry(5, 0.9), toon('#ffffff', { map: signTex('GOLF CLUB', '#1f3a2a', '#e8d8a8', 512, 92, 60) })); sign.position.set(0, 3.1, -4.6); sign.rotation.y = Math.PI; ch.add(sign);
  const bench = box(2.4, 0.08, 0.5, toon('#6a4a2a')); bench.position.set(4, 0.5, -5.2); ch.add(bench); for (const x of [3, 5]) { const l = box(0.08, 0.5, 0.4, toon('#4a3020')); l.position.set(x, 0.25, -5.2); ch.add(l); }
  for (const [x, z, ry] of [[20, 36, -0.3], [32, 30, -0.5], [-30, 26, 0.4]]) { const ct = makeCottage(7, 4.5, thatch([4, 2]), lime([3, 1])); ct.position.set(x, hAt(x, z), z); ct.rotation.y = ry + Math.PI; g.add(ct); }
  // gorse, rough tufts, marram grass, distant hills
  const gr = rng(62); const gorseSpots = []; for (let i = 0; i < 140; i++) { const side = gr() < 0.5 ? -1 : 1; const x = side < 0 ? -20 - gr() * 50 : 19 + gr() * 22, z = 30 - gr() * 260; gorseSpots.push(v(x, hAt(x, z), z)); }
  g.add(scatter(new THREE.IcosahedronGeometry(1, 1), toon('#3f5a24'), gorseSpots.length, i => ({ p: gorseSpots[i].clone().setY(gorseSpots[i].y + 0.4), s: v(1.2 + gr(), 0.8 + gr() * 0.5, 1.2 + gr()), ry: gr() * 6 })));
  g.add(scatter(new THREE.SphereGeometry(0.09, 6, 5), toon('#f2c82a', { emissive: '#a07800', ei: 0.4 }), 1400, i => { const s = gorseSpots[i % gorseSpots.length]; const a = gr() * 6.28, b = gr() * 1.5; return { p: v(s.x + Math.cos(a) * 1.3 * Math.cos(b), s.y + 0.4 + Math.sin(b) * 0.9, s.z + Math.sin(a) * 1.3 * Math.cos(b)), s: v(1, 1, 1) }; }, false));
  g.add(scatter(new THREE.ConeGeometry(0.25, 1, 4), toon('#ffffff'), 2600, i => { const side = i % 2 ? 1 : -1; const x = side * (15.5 + gr() * 18), z = 25 - gr() * 250; const k = gr(); return { p: v(x, hAt(x, z) + 0.1, z), s: v(1, 0.35 + gr() * 0.4, 1), ry: gr() * 6, c: k < 0.5 ? '#5a702c' : k < 0.8 ? '#8a8a44' : '#a89a5a' }; }, false));
  g.add(scatter(new THREE.ConeGeometry(0.2, 1, 3), toon('#ffffff'), 2400, i => { const x = 40 + gr() * 75, z = 40 - gr() * 300; return { p: v(x, hAt(x, z), z), s: v(1, 0.6 + gr() * 0.7, 1), ry: gr() * 6, rz: (gr() - 0.5) * 0.4, c: gr() < 0.5 ? '#9a9a58' : '#b8aa6a' }; }, false));
  for (let i = 0; i < 9; i++) { const hl = mesh(new THREE.SphereGeometry(1, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), toon(i % 2 ? '#5a6e48' : '#677a52'), false, false); hl.scale.set(80 + i * 7, 18 + (i % 3) * 8, 50); hl.position.set(-260 + i * 60, -3, -380 - (i % 3) * 30); g.add(hl); }
  // sheep in the pasture beyond the wall and on the dunes
  const sheep = []; for (const [x, z, ry] of [[-24, -10, 0.4], [-27, -16, 2.1], [-22, -24, -0.6], [-32, -6, 1.2], [-29, -34, 2.8], [-38, -20, 0.1], [-25, 4, -1.5], [-35, 8, 2.4], [44, -50, 1], [47, -58, -2], [24, -6, 2.2], [26, -12, -0.4]]) { const s = makeSheep(); s.position.set(x, hAt(x, z), z); s.rotation.y = ry; s.scale.setScalar(1.15); g.add(s); sheep.push(s); }
  // barrel of old balls and a bench of clubs by the tee
  const barrel = makeBarrel(); barrel.position.set(-3.6, 0, 1.6); g.add(barrel);
  const oldBalls = scatter(new THREE.SphereGeometry(0.045, 10, 8), toon('#d8ccae'), 26, i => { const a = i * 2.4, d = Math.sqrt(i / 26) * 0.27; return { p: v(-3.6 + Math.cos(a) * d, 0.87 + (i % 3) * 0.03, 1.6 + Math.sin(a) * d), s: v(1, 1, 1), c: ['#d8ccae', '#c8b896', '#e0d4b8'][i % 3] }; }); g.add(oldBalls);
  const tb = box(1.8, 0.08, 0.45, toon('#6a4a2a')); tb.position.set(-5.4, 0.48, 2.2); g.add(tb); for (const x of [-6.1, -4.7]) { const l = box(0.08, 0.48, 0.4, toon('#4a3020')); l.position.set(x, 0.24, 2.2); g.add(l); }
  for (let i = 0; i < 5; i++) { const cl = makeClub('hickory'); cl.position.set(-6.2 + i * 0.12, 1.15, 2.5); cl.rotation.set(0.25, 0, -0.15 + i * 0.06); g.add(cl); }
  // grass blades around the tee for close-ups
  const bf = bladeField(9000, 2.6, 63, ['#6f8f36', '#7f9c3e', '#5e7c2c', '#90a848'], 0.025, 0.07, 0.08); bf.position.set(0, 0.04, 0); g.add(bf);
  const bf2 = bladeField(5000, 3, 64, ['#7f9e42', '#89a846', '#6a8a36'], 0.02, 0.05); bf2.position.set(0, 0.03, -60); g.add(bf2);
  const bf3 = bladeField(5000, 3, 65, ['#7f9e42', '#89a846', '#6a8a36'], 0.02, 0.05); bf3.position.set(0, 0.03, -125); g.add(bf3);
  // clouds
  const cr = rng(66); const cm = toon('#ffffff', { emissive: '#f4ead8', ei: 0.45 }); for (let k = 0; k < 16; k++) { const cg = new THREE.Group(); const n = 4 + Math.floor(cr() * 4); for (let i = 0; i < n; i++) { const s = 7 + cr() * 9; const b = mesh(new THREE.SphereGeometry(s, 14, 10), cm, false, false); b.position.set((i - n / 2) * 8 + cr() * 4, cr() * 4 + (i > 0 && i < n - 1 ? 4 : 0), cr() * 6); b.scale.y = 0.62; cg.add(b); }
    const a = -Math.PI / 2 + (cr() - 0.5) * 2.6 + (k % 3 === 0 ? Math.PI : 0), d = 260 + cr() * 220; cg.position.set(Math.cos(a) * d, 60 + cr() * 90, Math.sin(a) * d - 60); cg.lookAt(0, cg.position.y, -60); g.add(cg); }
  g.userData = { pin, sheep, barrel, tee: v(0, 0.1, 0) }; return g; }

// ---------- SHOP: a 19th-century club & ball maker's workshop. Open front at +z ----------
function hammer() { const g = new THREE.Group(); const h = cyl(0.014, 0.016, 0.3, toon('#a8743e'), 6); h.position.y = -0.15; g.add(h); const hd = box(0.12, 0.045, 0.045, toon('#4a4a50')); hd.position.y = -0.3; g.add(hd); return g; } // grip at origin, head down
export function makeHammer() { return hammer(); }
export function makeShop() { const g = new THREE.Group(); g.position.copy(SHOP); const W = 12, D = 11, Hh = 4.2, zb = -6;
  const floor = mesh(new THREE.PlaneGeometry(W, D + 4), toon('#ffffff', { map: planks([6, 7]) })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0.001, zb + (D + 4) / 2); g.add(floor);
  const wm = toon('#ffffff', { map: lime([4, 1.5]) }); const back = box(W, Hh, 0.3, wm); back.position.set(0, Hh / 2, zb - 0.15); g.add(back);
  for (const sx of [-1, 1]) { const sw = box(0.3, Hh, D + 4, wm); sw.position.set(sx * (W / 2 + 0.15), Hh / 2, zb + (D + 4) / 2); g.add(sw); }
  const ceil = mesh(new THREE.PlaneGeometry(W, D + 4), toon('#ffffff', { map: planks([5, 5]) }), false, false); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, Hh, zb + (D + 4) / 2); g.add(ceil);
  for (let i = 0; i < 9; i++) { const bm = box(W, 0.26, 0.24, toon('#4a3020')); bm.position.set(0, Hh - 0.13, zb + 0.5 + i * 1.6); g.add(bm); }
  // window in the left wall with a light shaft
  const win = new THREE.Group(); win.position.set(-W / 2 + 0.02, 2.1, -1.5); g.add(win); const pane = mesh(new THREE.PlaneGeometry(2.2, 1.6), toon('#fff2c8', { emissive: '#fff0c0', ei: 1.1 }), false, false); pane.rotation.y = Math.PI / 2; pane.position.x = 0.02; win.add(pane);
  for (const [w, h, y, z] of [[0.08, 1.7, 0, 0], [0.08, 0.08, 0, 0], [0.1, 0.1, 0.82, 0], [0.1, 0.1, -0.82, 0]]) { } for (const z of [-1.1, 0, 1.1]) { const m = box(0.12, 1.75, 0.08, toon('#3a2a1a')); m.position.set(0.05, 0, z); win.add(m); } for (const y of [-0.82, 0, 0.82]) { const m = box(0.12, 0.08, 2.3, toon('#3a2a1a')); m.position.set(0.05, y, 0); win.add(m); }
  const shaft = mesh(new THREE.PlaneGeometry(5, 1.8), toon('#fff0c0', { emissive: '#fff0c0', ei: 1, transparent: true, opacity: 0.12, depthWrite: false, side: THREE.DoubleSide }), false, false); shaft.userData.noInk = true; shaft.position.set(-3.6, 1.2, -1.5); shaft.rotation.set(0, 0, -0.55); g.add(shaft);
  const wl = new THREE.PointLight('#ffd8a0', 6, 9, 1.6); wl.position.set(-4.5, 2.2, -1.5); g.add(wl);
  const lamp = new THREE.PointLight('#ffb860', 4, 8, 1.6); lamp.position.set(1.5, 3.0, -2); g.add(lamp); const lb = mesh(new THREE.SphereGeometry(0.13, 10, 8), toon('#ffd080', { emissive: '#ffb040', ei: 1.4 }), false, false); lb.position.copy(lamp.position); g.add(lb); const lc = cyl(0.01, 0.01, 1.1, toon('#222'), 4); lc.position.set(1.5, 3.65, -2); g.add(lc);
  // long workbench along the back wall, tools and balls on it
  const wood = toon('#7a5232'), dark = toon('#4a3020'); const top = box(8, 0.12, 1.0, wood); top.position.set(-1.8, 0.95, zb + 0.6); g.add(top);
  for (const x of [-5.6, -2, 2]) { const l = box(0.12, 0.9, 0.9, dark); l.position.set(x, 0.45, zb + 0.6); g.add(l); } const sh0 = box(8, 0.06, 0.9, dark); sh0.position.set(-1.8, 0.25, zb + 0.6); g.add(sh0);
  for (const x of [-4.8, -0.4]) { const vs = box(0.3, 0.22, 0.3, toon('#3a3a40')); vs.position.set(x, 1.12, zb + 0.95); g.add(vs); }
  for (let i = 0; i < 4; i++) { const hm = hammer(); hm.rotation.z = Math.PI / 2; hm.position.set(-3.6 + i * 0.4, 1.04, zb + 0.4 + (i % 2) * 0.2); g.add(hm); }
  const mould = box(0.4, 0.2, 0.3, toon('#5a5a62')); mould.position.set(-1.2, 1.11, zb + 0.5); g.add(mould);
  const br = rng(71); g.add(scatter(new THREE.SphereGeometry(0.045, 12, 9), toon('#ffffff'), 70, i => ({ p: v(-5.2 + br() * 6.2, 1.06, zb + 0.25 + br() * 0.55), s: v(1, 1, 1), c: br() < 0.6 ? '#efe8d6' : '#d8ccae' })));
  for (let i = 0; i < 6; i++) { const ch = mesh(new THREE.CapsuleGeometry(0.03, 0.14, 4, 8), toon('#5a321a')); ch.rotation.z = Math.PI / 2; ch.position.set(0.4 + i * 0.22, 1.05, zb + 0.4); g.add(ch); }
  // shelves above the bench full of balls in rows
  for (const y of [1.9, 2.55, 3.2]) { const s = box(7.6, 0.06, 0.42, wood); s.position.set(-1.8, y, zb + 0.22); g.add(s);
    g.add(scatter(new THREE.SphereGeometry(0.05, 12, 9), toon('#ffffff'), 64, i => ({ p: v(-5.5 + i * 0.115, y + 0.08, zb + 0.18 + (i % 2) * 0.1), s: v(1, 1, 1), c: ['#f4efe2', '#e8dfc8', '#f8f4ea'][i % 3] }))); }
  // club racks on the left wall
  for (let i = 0; i < 16; i++) { const cl = makeClub('hickory'); cl.position.set(-5.7, 1.25, -4.6 + i * 0.16 + (i > 7 ? 3.2 : 0)); cl.rotation.set(0, 0, -0.12); g.add(cl); } const rail = box(0.1, 0.08, 6.2, dark); rail.position.set(-5.75, 1.22, -1.8); g.add(rail);
  // counter on the right with the shiny new gear for sale
  const counter = box(1.0, 1.05, 4.2, toon('#5a3a22')); counter.position.set(3.4, 0.525, -0.6); g.add(counter); const ctop = box(1.15, 0.08, 4.35, toon('#7a5232')); ctop.position.set(3.4, 1.09, -0.6); g.add(ctop);
  const crate = new THREE.Group(); crate.position.set(3.35, 1.13, 0.4); g.add(crate); const cbx = box(0.62, 0.18, 0.5, toon('#ffffff', { map: planks([1, 1]) })); cbx.position.y = 0.09; crate.add(cbx);
  const newBalls = scatter(new THREE.SphereGeometry(0.05, 16, 12), toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }), 20, i => ({ p: v(-0.22 + (i % 5) * 0.11, 0.2, -0.17 + Math.floor(i / 5) * 0.11), s: v(1, 1, 1) })); crate.add(newBalls);
  const tag = mesh(new THREE.PlaneGeometry(0.5, 0.3), toon('#ffffff', { map: signTex('2/6 each', '#f4ecd6', '#7a1e1e', 256, 150, 56), side: THREE.DoubleSide })); tag.position.set(0, 0.42, 0.27); tag.rotation.x = -0.25; crate.add(tag); const tstick = cyl(0.008, 0.008, 0.3, toon('#222'), 4); tstick.position.set(0, 0.3, 0.25); crate.add(tstick);
  const stand = new THREE.Group(); stand.position.set(3.35, 1.13, -1.6); g.add(stand); const sb = box(0.5, 0.08, 0.9, toon('#3a2414')); stand.add(sb);
  for (let i = 0; i < 7; i++) { const cl = makeClub('hickory'); const fan = (i - 3) * 0.12; cl.position.set(0, 1.12, (i - 3) * 0.04); cl.rotation.set(fan, 0, Math.PI); stand.add(cl); cl.traverse(o => { if (o.isMesh && o.material.color) { o.material = o.material.clone(); o.material.emissive = new THREE.Color('#ffd890'); o.material.emissiveIntensity = 0.25; } }); }
  const ptag = mesh(new THREE.PlaneGeometry(0.62, 0.34), toon('#ffffff', { map: signTex('£1 10s', '#f4ecd6', '#7a1e1e', 256, 140, 60), side: THREE.DoubleSide })); ptag.position.set(0, 0.55, 0.5); stand.add(ptag);
  const bell = cyl(0.03, 0.07, 0.07, toon('#d8b040', { emissive: '#6a4a00', ei: 0.4 }), 12); bell.position.set(3.2, 1.17, 1.3); g.add(bell);
  const hs = new THREE.Group(); hs.position.set(0, 3.3, 1.6); g.add(hs); const hsb = box(3.2, 0.62, 0.06, toon('#3a2414')); hs.add(hsb); for (const sz of [1, -1]) { const pl = mesh(new THREE.PlaneGeometry(3.0, 0.52), toon('#ffffff', { map: signTex('BALLS & CLUBS', '#7a2a22', '#f4e8c8', 600, 104, 62) })); pl.position.z = sz * 0.035; if (sz < 0) pl.rotation.y = Math.PI; hs.add(pl); }
  // stove, barrels, baskets
  const stove = cyl(0.4, 0.45, 1.0, toon('#2a2a2e'), 16); stove.position.set(-4.9, 0.5, -4.6); g.add(stove); const pipe = cyl(0.09, 0.09, 3.3, toon('#2a2a2e'), 8); pipe.position.set(-4.9, 2.6, -4.6); g.add(pipe); const glow = box(0.3, 0.2, 0.05, toon('#ff8a30', { emissive: '#ff6a10', ei: 1.4 }), false, false); glow.position.set(-4.75, 0.45, -4.2); g.add(glow);
  const fire = new THREE.PointLight('#ff8a40', 3, 4, 1.8); fire.position.set(-4.6, 0.6, -3.9); g.add(fire);
  for (const [x, z] of [[5.2, -4.8], [-5.1, 3.4], [5.3, 3.8]]) { const b = makeBarrel(); b.position.set(x, 0, z); g.add(b); }
  // carving stump in the middle of the room
  const stump = cyl(0.36, 0.42, 0.85, toon('#6a4a2e'), 14); stump.position.set(-1.2, 0.425, -2.0); g.add(stump); const ring = mesh(new THREE.CircleGeometry(0.35, 20), toon('#b8925a'), false, false); ring.rotation.x = -Math.PI / 2; ring.position.set(-1.2, 0.852, -2.0); g.add(ring);
  const cup = mesh(new THREE.TorusGeometry(0.05, 0.018, 6, 14), toon('#3a3a40')); cup.rotation.x = Math.PI / 2; cup.position.set(-1.2, 0.87, -1.85); g.add(cup);
  // shavings on the floor
  g.add(scatter(new THREE.PlaneGeometry(0.06, 0.03), toon('#d8b070', { side: THREE.DoubleSide }), 300, i => ({ p: v(-1.2 + (br() - 0.5) * 3, 0.005, -2 + (br() - 0.5) * 2.4), s: v(1, 1, 1), rx: -Math.PI / 2, rz: br() * 6 }), false));
  g.userData = { stumpTop: v(-1.2, 0.86, -1.85).add(SHOP), crate, newBalls }; return g; }

// ---------- RANGE: a modern driving range. Hitting line at z=0, balls fly to -z ----------
function yardSign(text, col) { const g = new THREE.Group(); for (const x of [-1.1, 1.1]) { const p = box(0.14, 2.6, 0.14, toon('#f4f4f0')); p.position.set(x, 1.3, 0); g.add(p); }
  const b = box(3.0, 1.6, 0.12, toon(col)); b.position.y = 2.9; g.add(b); const t = mesh(new THREE.PlaneGeometry(2.8, 1.4), toon('#ffffff', { map: signTex(text, col, '#ffffff', 300, 150, 110, false), emissive: '#ffffff', ei: 0.15 })); t.position.set(0, 2.9, 0.07); g.add(t); return g; }
export function makeRange() { const g = new THREE.Group(); g.position.copy(RANGE);
  const gr = mesh(new THREE.PlaneGeometry(900, 900), toon('#ffffff', { map: mown('#74b040', '#68a23a', [1, 90]) }), false, true); gr.rotation.x = -Math.PI / 2; gr.position.set(0, 0, -250); g.add(gr);
  const flags = [];
  for (const [x, z, col, txt] of [[-14, -48, '#e8c020', '50'], [10, -95, '#d0302a', '100'], [-12, -140, '#2f6fd0', '150'], [8, -190, '#f4f4f0', '200'], [-6, -240, '#1f9a5a', '250']]) {
    const gn = mesh(new THREE.CircleGeometry(9, 36), toon('#ffffff', { map: mown('#94cc58', '#8ac250', [5, 5]) }), false, true); gn.rotation.x = -Math.PI / 2; gn.position.set(x, 0.03, z); g.add(gn);
    for (let k = 0; k < 3; k++) { const s = mesh(new THREE.CircleGeometry(1, 24), toon('#ffffff', { map: sandTex([2, 2]) }), false, true); s.rotation.x = -Math.PI / 2; s.scale.set(3 + k, 1.8, 1); s.position.set(x + (k - 1) * 9, 0.035, z + 10 + k * 3); g.add(s); }
    const fl = makeFlag(col === '#f4f4f0' ? '#ffffff' : col, 3.2); fl.position.set(x, 0, z); g.add(fl); flags.push(fl);
    const ys = yardSign(txt, col === '#f4f4f0' ? '#3a3a40' : col); ys.position.set(x + (x < 0 ? -8 : 8), 0, z + 4); g.add(ys); }
  // hitting bays with a canopy
  const slab = box(70, 0.2, 7, toon('#b8b4aa')); slab.position.set(0, 0.1, 4.5); g.add(slab);
  for (let i = -11; i <= 11; i++) { const x = i * 3; if (Math.abs(x) < 4) continue; const mat = box(1.6, 0.04, 1.6, toon('#2f8a3a')); mat.position.set(x, 0.22, 2.2); g.add(mat); const dv = box(0.08, 1.0, 2.4, toon('#e8e4d8')); dv.position.set(x + 1.5, 0.7, 3.2); g.add(dv);
    const bk = cyl(0.22, 0.18, 0.24, toon('#3a3a40'), 12); bk.position.set(x - 0.6, 0.34, 3.1); g.add(bk); const pile = mesh(new THREE.SphereGeometry(0.2, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), toon('#f8f8f4')); pile.position.set(x - 0.6, 0.45, 3.1); g.add(pile); }
  for (let i = -6; i <= 6; i++) { const p = cyl(0.12, 0.12, 4, toon('#e8e8ea'), 10); p.position.set(i * 6, 2, 7.6); g.add(p); }
  const roof = box(76, 0.3, 7.5, toon('#f0eeea')); roof.position.set(0, 4.1, 4.4); roof.rotation.x = 0.06; g.add(roof); const fascia = box(76, 0.6, 0.2, toon('#1f6a3a')); fascia.position.set(0, 3.95, 0.7); g.add(fascia);
  const fasT = mesh(new THREE.PlaneGeometry(10, 0.5), toon('#ffffff', { map: signTex('DRIVING RANGE', '#1f6a3a', '#ffffff', 700, 70, 52, false) })); fasT.position.set(0, 3.95, 0.58); fasT.rotation.y = Math.PI; g.add(fasT);
  const bld = box(30, 7, 12, toon('#e8e2d6')); bld.position.set(0, 3.5, 20); g.add(bld); const glass = box(26, 4, 0.2, toon('#7ab0d0', { emissive: '#3a6a8a', ei: 0.3 })); glass.position.set(0, 3.2, 13.9); g.add(glass);
  // tree lines and tall net poles
  const tr = rng(81); const treeSpots = []; for (let i = 0; i < 90; i++) { const side = i % 2 ? 1 : -1; treeSpots.push(v(side * (48 + tr() * 25), 0, 10 - i * 3.4 - tr() * 3)); }
  g.add(scatter(new THREE.CylinderGeometry(0.3, 0.4, 4, 6), toon('#6a4a30'), treeSpots.length, i => ({ p: treeSpots[i].clone().setY(2), s: v(1, 1, 1) })));
  g.add(scatter(new THREE.IcosahedronGeometry(3.2, 1), toon('#ffffff'), treeSpots.length, i => ({ p: treeSpots[i].clone().setY(6 + tr() * 2), s: v(1, 1.2 + tr() * 0.4, 1), ry: tr() * 6, c: ['#3f7a34', '#4a8a3a', '#356a2c', '#5a8a3a'][i % 4] })));
  for (let i = 0; i < 10; i++) for (const sx of [-1, 1]) { const p = cyl(0.15, 0.2, 22, toon('#d8d8dc'), 8); p.position.set(sx * 44, 11, -i * 32); g.add(p); }
  for (let i = 0; i < 8; i++) { const hl = mesh(new THREE.SphereGeometry(1, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), toon(i % 2 ? '#4f7a48' : '#5a8a52'), false, false); hl.scale.set(90, 22 + (i % 3) * 8, 50); hl.position.set(-280 + i * 80, -3, -420 - (i % 3) * 30); g.add(hl); }
  // golf cart
  const cart = new THREE.Group(); cart.position.set(9, 0.2, 6.5); cart.rotation.y = 0.4; g.add(cart); const cbd = box(1.3, 0.6, 2.3, toon('#f4f4f0')); cbd.position.y = 0.6; cart.add(cbd); const seat = box(1.2, 0.4, 0.6, toon('#2a5a3a')); seat.position.set(0, 1.1, 0.2); cart.add(seat);
  const croof = box(1.4, 0.08, 2.0, toon('#2a5a3a')); croof.position.set(0, 2.1, 0.1); cart.add(croof); for (const z of [-0.6, 0.9]) for (const x of [-0.6, 0.6]) { const p = cyl(0.03, 0.03, 1.2, toon('#d8d8dc'), 6); p.position.set(x, 1.5, z); cart.add(p); const wh = cyl(0.22, 0.22, 0.15, toon('#1e1e22'), 14); wh.rotation.z = Math.PI / 2; wh.position.set(x * 1.05, 0.22, z * 1.1); cart.add(wh); }
  // grass blades + tee for close-ups at the front of the tee line
  const bf = bladeField(9000, 2.6, 82, ['#6aa83c', '#78b444', '#5e9a34', '#86c050'], 0.02, 0.055, 0.03); bf.position.set(0, 0.0, -4); g.add(bf);
  const tee = new THREE.Group(); tee.position.set(0, 0, -4); g.add(tee); const tp = cyl(0.012, 0.004, 0.06, toon('#f4f0e6'), 8); tp.position.y = 0.03; tee.add(tp); const tc = cyl(0.022, 0.012, 0.012, toon('#f4f0e6'), 10); tc.position.y = 0.066; tee.add(tc);
  const cr = rng(83); const cm = toon('#ffffff', { emissive: '#eef4ff', ei: 0.45 }); for (let k = 0; k < 14; k++) { const cg = new THREE.Group(); const n = 4 + Math.floor(cr() * 4); for (let i = 0; i < n; i++) { const s = 7 + cr() * 9; const b = mesh(new THREE.SphereGeometry(s, 14, 10), cm, false, false); b.position.set((i - n / 2) * 8 + cr() * 4, cr() * 4 + (i > 0 && i < n - 1 ? 4 : 0), cr() * 6); b.scale.y = 0.62; cg.add(b); }
    const a = -Math.PI / 2 + (cr() - 0.5) * 2.8 + (k % 3 === 0 ? Math.PI : 0), d = 260 + cr() * 220; cg.position.set(Math.cos(a) * d, 60 + cr() * 90, Math.sin(a) * d - 60); cg.lookAt(0, cg.position.y, -60); g.add(cg); }
  g.userData = { flags, teeTop: v(0, 0.072, -4).add(RANGE) }; return g; }

// ---------- FLOW: air streaming past a ball (ball-local frame, flow along +x) ----------
// mode: 'smooth' (early separation, big swirling wake) or 'dimple' (thin turbulent skin, narrow wake)
export function makeFlow(n = 520, skin = 220) { const g = new THREE.Group(); const r = rng(97);
  const geo = new THREE.SphereGeometry(1, 6, 5); const im = new THREE.InstancedMesh(geo, toon('#ffffff', { emissive: '#ffffff', ei: 0.9 }), n); im.userData.noInk = true; im.castShadow = false; g.add(im);
  const sk = new THREE.InstancedMesh(geo, toon('#ffffff', { emissive: '#ffffff', ei: 1.0 }), skin); sk.userData.noInk = true; sk.castShadow = false; g.add(sk);
  const P = []; for (let i = 0; i < n; i++) { const rho0 = 0.15 + Math.sqrt(r()) * 2.6, phi = r() * Math.PI * 2; P.push({ rho0, phi, ph: r(), spd: 0.9 + r() * 0.2, j: r() }); }
  const S = []; for (let i = 0; i < skin; i++) S.push({ th: r() * Math.PI, phi: r() * Math.PI * 2, ph: r(), j: r() });
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), p = new THREE.Vector3(), C = new THREE.Color(), Z = new THREE.Matrix4().makeScale(0, 0, 0);
  const AIR = new THREE.Color('#dff4ff'), HOT = new THREE.Color('#ff7a3a'), SKIN = new THREE.Color('#7af0ff');
  g.userData.update = (f, mode, o = {}) => { const span = 7, sm = mode === 'smooth'; const wakeR = sm ? 1.25 : 0.55, sepX = sm ? -0.05 : 0.55; const vis = o.vis ?? 1;
    P.forEach((d, i) => { let x = ((d.ph + f * 0.022 * d.spd) % 1) * span - span * 0.45; let rho = d.rho0, phi = d.phi, hot = 0;
      if (d.rho0 < wakeR * 0.95 && x > sepX) { // in the wake: tumbling, recirculating air
        const k = x - sepX; const wr = wakeR * (1 + k * (sm ? 0.18 : 0.08)); const sw = f * (sm ? 0.16 : 0.1) + d.j * 40; rho = wr * (0.25 + 0.75 * Math.abs(Math.sin(sw + k * 2.2))); phi += Math.sin(sw * 0.7 + k) * (sm ? 1.6 : 0.6); x += Math.sin(sw * 1.3) * (sm ? 0.35 : 0.12); hot = 1; }
      else { let rr = rho; for (let it = 0; it < 6; it++) { const R3 = Math.pow(x * x + rr * rr, 1.5); rr = Math.sqrt(d.rho0 * d.rho0 / Math.max(0.05, 1 - 1 / R3)); } rho = rr; if (x * x + rho * rho < 1.06) rho = Math.sqrt(Math.max(0, 1.06 - x * x)); }
      const fade = Math.min(1, (x + span * 0.45) / 0.6, (span * 0.55 - x) / 0.6) * vis; if (fade <= 0.02) { im.setMatrixAt(i, Z); return; }
      p.set(x, Math.cos(phi) * rho, Math.sin(phi) * rho); const sz = (hot ? 0.075 : 0.018) * fade; s.set(hot ? sz : sz * 3.2, sz, sz); M.compose(p, q, s); im.setMatrixAt(i, M); C.copy(AIR).lerp(HOT, hot * (sm ? 1 : 0.5)); im.setColorAt(i, C); });
    im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true;
    const sv = (o.skin ?? (sm ? 0 : 1)) * vis; S.forEach((d, i) => { if (sv <= 0.02) { sk.setMatrixAt(i, Z); return; } const th = d.th + Math.sin(f * 0.3 + d.j * 20) * 0.05; const t = ((d.ph + f * 0.012) % 1) * Math.PI * 0.82; const ang = t, rr = 1.06 + 0.06 * Math.abs(Math.sin(f * 0.4 + d.j * 30));
      const ph2 = d.phi + Math.sin(f * 0.5 + d.j * 9) * 0.25; p.set(-Math.cos(ang) * rr, Math.sin(ang) * rr * Math.cos(ph2), Math.sin(ang) * rr * Math.sin(ph2)); const sz = 0.022 * sv; s.set(sz, sz, sz); M.compose(p, q, s); sk.setMatrixAt(i, M); sk.setColorAt(i, SKIN); });
    sk.instanceMatrix.needsUpdate = true; if (sk.instanceColor) sk.instanceColor.needsUpdate = true; };
  return g; }
