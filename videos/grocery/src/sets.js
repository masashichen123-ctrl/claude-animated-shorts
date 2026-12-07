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

// ---------- textures ----------
const TX = {};
function tex(name, w, h, draw, rep) { const k = name + (rep ? rep.join('x') : ''); if (!TX[k]) TX[k] = canvasTex(w, h, draw, rep ? { repeat: rep } : {}); return TX[k]; }
const carpet = rep => tex('carpet', 256, 256, (g, w, h) => { g.fillStyle = '#7a2630'; g.fillRect(0, 0, w, h); g.strokeStyle = '#a8803e'; g.lineWidth = 3; for (let i = -1; i < 3; i++) for (let j = -1; j < 3; j++) { const x = i * 128 + (j % 2) * 64, y = j * 128; g.beginPath(); g.moveTo(x + 64, y); g.lineTo(x + 128, y + 64); g.lineTo(x + 64, y + 128); g.lineTo(x, y + 64); g.closePath(); g.stroke(); } const r = rng(4); for (let i = 0; i < 2500; i++) { g.fillStyle = r() < 0.5 ? 'rgba(0,0,0,0.08)' : 'rgba(255,220,200,0.06)'; g.fillRect(r() * w, r() * h, 2, 2); } }, rep);
const fabric = (c1, c2) => tex('fab' + c1, 128, 128, (g, w, h) => { g.fillStyle = c1; g.fillRect(0, 0, w, h); g.fillStyle = c2; for (let y = 0; y < h; y += 16) for (let x = (y / 16 % 2) * 8; x < w; x += 16) g.fillRect(x, y, 8, 8); const r = rng(9); for (let i = 0; i < 900; i++) { g.fillStyle = 'rgba(255,255,255,0.05)'; g.fillRect(r() * w, r() * h, 1, 3); } });
const concrete = rep => tex('concrete', 512, 512, (g, w, h) => { const r = rng(11); g.fillStyle = '#a7a39a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { const l = 140 + r() * 50; g.fillStyle = `rgba(${l},${l - 4},${l - 12},0.25)`; g.fillRect(r() * w, r() * h, 2 + r() * 3, 2 + r() * 3); }
  for (let i = 0; i < 7; i++) { g.fillStyle = 'rgba(40,34,30,0.18)'; g.beginPath(); g.ellipse(r() * w, r() * h, 20 + r() * 50, 10 + r() * 30, r() * 3, 0, 7); g.fill(); } g.strokeStyle = 'rgba(60,55,50,0.6)'; g.lineWidth = 3; g.strokeRect(0, 0, w, h); }, rep);
const corrugated = rep => tex('corr', 256, 256, (g, w, h) => { for (let x = 0; x < w; x++) { const s = 0.5 + 0.5 * Math.sin(x / w * Math.PI * 2 * 8); const l = 150 + s * 50; g.fillStyle = `rgb(${l - 18},${l - 6},${l - 14})`; g.fillRect(x, 0, 1, h); } const r = rng(5); for (let i = 0; i < 400; i++) { g.fillStyle = 'rgba(110,80,50,0.12)'; g.fillRect(r() * w, r() * h, 2, 6 + r() * 20); } g.fillStyle = 'rgba(0,0,0,0.25)'; g.fillRect(0, h - 3, w, 3); }, rep);
const brick = rep => tex('brick', 512, 512, (g, w, h) => { const r = rng(21); g.fillStyle = '#d8cbb5'; g.fillRect(0, 0, w, h); const bw = 64, bh = 28; for (let y = 0; y < h; y += bh) for (let x = -bw; x < w; x += bw) { const ox = (y / bh % 2) * bw / 2; const l = 0.8 + r() * 0.3; g.fillStyle = `rgb(${Math.round(160 * l)},${Math.round(76 * l)},${Math.round(56 * l)})`; g.fillRect(x + ox + 2, y + 2, bw - 4, bh - 4); g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(x + ox + 2, y + bh - 6, bw - 4, 4); } }, rep);
const planks = rep => tex('planks', 512, 512, (g, w, h) => { const r = rng(31); const pw = 64; for (let x = 0; x < w; x += pw) { const l = 0.8 + r() * 0.25; g.fillStyle = `rgb(${Math.round(150 * l)},${Math.round(98 * l)},${Math.round(58 * l)})`; g.fillRect(x, 0, pw, h); g.strokeStyle = 'rgba(70,40,20,0.35)'; for (let k = 0; k < 6; k++) { g.beginPath(); const y = r() * h; g.moveTo(x + 4, y); g.bezierCurveTo(x + 20, y + 30, x + 40, y - 30, x + pw - 4, y + 10); g.stroke(); }
  g.fillStyle = 'rgba(40,20,10,0.6)'; g.fillRect(x, 0, 3, h); const cut = r() * h; g.fillRect(x, cut, pw, 3); } }, rep);

// ---------- shared props ----------
export function makeStar(color = '#ffe14a') { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 - Math.PI / 2, r = i % 2 ? 0.42 : 1; i ? s.lineTo(Math.cos(a) * r, Math.sin(a) * r) : s.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
  const m = mesh(new THREE.ShapeGeometry(s), flat(color, { side: THREE.DoubleSide }), false, false); const g = new THREE.Group(); g.add(m); return g; }
export function makeArrow(color = '#ff8a2a', len = 1, rad = 0.07) { const g = new THREE.Group(); const m = toon(color, { emissive: color, ei: 0.5 }); const sh = cyl(rad, rad, len * 0.62, m, 10); sh.position.y = len * 0.31; g.add(sh); const hd = cyl(0, rad * 2.6, len * 0.38, m, 12); hd.position.y = len * 0.81; g.add(hd); return g; } // points +y
export function makeCloudSea(n, spread, seed, y = 0) { const g = new THREE.Group(); const r = rng(seed); const m = toon('#ffffff', { emissive: '#fff4e6', ei: 0.55 }); const geo = new THREE.SphereGeometry(1, 14, 10);
  const im = new THREE.InstancedMesh(geo, m, n); const M = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), p = new THREE.Vector3();
  for (let i = 0; i < n; i++) { const d = Math.pow(r(), 0.7) * spread, a = r() * Math.PI * 2; const sz = 4 + r() * 9; p.set(Math.cos(a) * d, y + r() * 2.5, Math.sin(a) * d); s.set(sz * 1.6, sz * 0.55, sz * 1.3); M.compose(p, q, s); im.setMatrixAt(i, M); }
  im.receiveShadow = false; im.castShadow = false; g.add(im); return g; }

export const TOWN = new THREE.Vector3(0, 0, 0), MODERN = new THREE.Vector3(600, 0, 0), GLOBE = new THREE.Vector3(0, 0, -3000);
export { box, cyl, v };

// ---------- more textures ----------
const asphalt = rep => tex('asph', 256, 256, (g, w, h) => { g.fillStyle = '#4c4b4e'; g.fillRect(0, 0, w, h); const r = rng(41); for (let i = 0; i < 6000; i++) { const l = 55 + r() * 45; g.fillStyle = `rgba(${l},${l},${l + 4},0.5)`; g.fillRect(r() * w, r() * h, 2, 2); }
  g.strokeStyle = 'rgba(20,20,20,0.45)'; g.lineWidth = 2; for (let i = 0; i < 4; i++) { g.beginPath(); let x = r() * w, y = r() * h; g.moveTo(x, y); for (let k = 0; k < 5; k++) { x += (r() - 0.5) * 60; y += (r() - 0.5) * 60; g.lineTo(x, y); } g.stroke(); } }, rep);
const grass = rep => tex('grass', 256, 256, (g, w, h) => { g.fillStyle = '#5a7a34'; g.fillRect(0, 0, w, h); const r = rng(42); for (let i = 0; i < 5000; i++) { g.fillStyle = r() < 0.5 ? 'rgba(40,70,20,0.5)' : 'rgba(140,170,70,0.4)'; g.fillRect(r() * w, r() * h, 1, 3 + r() * 4); } }, rep);
const tiles = (c1, c2, rep) => tex('tile' + c1 + c2, 256, 256, (g, w, h) => { const s = 64; for (let y = 0; y < h; y += s) for (let x = 0; x < w; x += s) { g.fillStyle = ((x + y) / s) % 2 ? c1 : c2; g.fillRect(x, y, s, s); }
  g.strokeStyle = 'rgba(0,0,0,0.12)'; g.lineWidth = 2; for (let x = 0; x <= w; x += s) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); g.beginPath(); g.moveTo(0, x); g.lineTo(w, x); g.stroke(); } const r = rng(43); for (let i = 0; i < 1500; i++) { g.fillStyle = 'rgba(0,0,0,0.04)'; g.fillRect(r() * w, r() * h, 3, 3); } }, rep);
const wallpaper = rep => tex('wp', 256, 256, (g, w, h) => { g.fillStyle = '#c9b98a'; g.fillRect(0, 0, w, h); g.fillStyle = '#b8a476'; for (let x = 0; x < w; x += 32) g.fillRect(x, 0, 10, h); g.fillStyle = 'rgba(130,60,40,0.35)'; for (let y = 16; y < h; y += 64) for (let x = 16; x < w; x += 64) { g.beginPath(); g.arc(x + ((y - 16) / 64 % 2) * 32, y, 6, 0, 7); g.fill(); } }, rep);
const tin = rep => tex('tin', 256, 256, (g, w, h) => { g.fillStyle = '#d8ccb0'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(90,70,40,0.35)'; g.lineWidth = 3; for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { g.strokeRect(x + 6, y + 6, 52, 52); g.beginPath(); g.arc(x + 32, y + 32, 14, 0, 7); g.stroke(); } }, rep);
const stripesTex = (a, b, rep) => tex('str' + a + b, 128, 128, (g, w, h) => { for (let x = 0; x < w; x += 32) { g.fillStyle = a; g.fillRect(x, 0, 16, h); g.fillStyle = b; g.fillRect(x + 16, 0, 16, h); } }, rep);
const labelTex = () => tex('label', 128, 128, (g, w, h) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.fillStyle = '#d8d8d8'; g.fillRect(0, 36, w, 56); g.fillStyle = '#ffffff'; g.fillRect(0, 52, w, 24); g.fillStyle = '#909090'; g.fillRect(0, 0, w, 8); g.fillRect(0, h - 8, w, 8); });
const boxTex = () => tex('pbox', 128, 128, (g, w, h) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.fillStyle = '#cfcfcf'; g.fillRect(0, 0, w, 30); g.fillStyle = '#f4f4f4'; g.beginPath(); g.arc(64, 78, 30, 0, 7); g.fill(); g.fillStyle = '#a8a8a8'; g.fillRect(14, 112, 100, 8); });
export function signTex(text, bg, fg, w = 512, h = 128, font = 64, serif = true) { return tex('sign' + text + bg + fg + w, w, h, (g) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = fg; g.lineWidth = Math.max(4, h / 16); g.strokeRect(h / 16, h / 16, w - h / 8, h - h / 8); g.fillStyle = fg; g.font = `bold ${font}px ${serif ? 'Georgia, serif' : 'Nunito, sans-serif'}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, w / 2, h / 2 + 4); }); }
const earthTex = () => tex('earth', 1024, 512, (g, w, h) => { g.fillStyle = '#2f6fb8'; g.fillRect(0, 0, w, h); const r = rng(77); g.fillStyle = '#4f9a48';
  const blobs = [[0.2, 0.35, 0.09, 0.14], [0.26, 0.62, 0.05, 0.13], [0.5, 0.3, 0.06, 0.08], [0.52, 0.55, 0.06, 0.14], [0.68, 0.33, 0.14, 0.1], [0.8, 0.68, 0.05, 0.06], [0.36, 0.15, 0.06, 0.05]];
  for (const [x, y, rx, ry] of blobs) for (let k = 0; k < 26; k++) { g.beginPath(); g.ellipse((x + (r() - 0.5) * rx * 1.4) * w, (y + (r() - 0.5) * ry * 1.4) * h, rx * w * (0.25 + r() * 0.4), ry * h * (0.25 + r() * 0.4), r() * 3, 0, 7); g.fill(); }
  g.fillStyle = 'rgba(210,190,120,0.5)'; for (let i = 0; i < 300; i++) g.fillRect(r() * w, r() * h, 3, 3); g.fillStyle = '#eef4f8'; g.fillRect(0, 0, w, h * 0.05); g.fillRect(0, h * 0.95, w, h * 0.05); });

// ---------- props ----------
export function makeMilkBottle(s = 1) { const g = new THREE.Group(); const glass = toon('#f4f6f0', { emissive: '#ffffff', ei: 0.3 });
  const body = cyl(0.09, 0.1, 0.26, glass, 14); body.position.y = 0.13; g.add(body); const neck = cyl(0.05, 0.085, 0.1, glass, 14); neck.position.y = 0.31; g.add(neck);
  const cap = cyl(0.056, 0.056, 0.03, toon('#c8302a'), 12); cap.position.y = 0.375; g.add(cap); const lab = cyl(0.102, 0.102, 0.08, toon('#2f5a9a'), 14); lab.position.y = 0.12; g.add(lab); g.scale.setScalar(s); return g; }
export function makeJug(s = 1) { const g = new THREE.Group(); const m = toon('#fbfbf6', { emissive: '#ffffff', ei: 0.25 }); const b = box(0.24, 0.3, 0.24, m); b.position.y = 0.15; g.add(b); const n = cyl(0.05, 0.08, 0.08, m, 10); n.position.y = 0.34; g.add(n);
  const cap = cyl(0.05, 0.05, 0.04, toon('#2f6fd0'), 10); cap.position.y = 0.39; g.add(cap); const h = mesh(new THREE.TorusGeometry(0.06, 0.018, 6, 12), m); h.position.set(0.09, 0.3, 0); h.rotation.y = Math.PI / 2; g.add(h);
  const lab = box(0.245, 0.1, 0.245, toon('#2f6fd0')); lab.position.y = 0.14; g.add(lab); g.scale.setScalar(s); return g; }
export function makeMilkCase() { const g = new THREE.Group(); const enamel = toon('#eef0ea'), trim = toon('#9aa4ac');
  const b = box(1.6, 0.5, 0.8, enamel); b.position.y = 0.35; g.add(b); const top = box(1.64, 0.1, 0.84, enamel); top.position.y = 1.4; g.add(top);
  for (const x of [-0.78, 0.78]) { const p = box(0.06, 0.8, 0.8, enamel); p.position.set(x, 0.98, 0); g.add(p); } const back = box(1.6, 0.8, 0.05, enamel); back.position.set(0, 0.98, -0.38); g.add(back);
  const shelf = box(1.5, 0.04, 0.7, trim); shelf.position.set(0, 0.96, 0); g.add(shelf);
  const bottles = []; for (let row = 0; row < 2; row++) for (let i = 0; i < 7; i++) { const m = makeMilkBottle(0.85); m.position.set(-0.6 + i * 0.2, 0.6 + row * 0.38, -0.05); g.add(m); bottles.push(m); }
  const glass = mesh(new THREE.PlaneGeometry(1.5, 0.78), toon('#cfe8ff', { transparent: true, opacity: 0.22, emissive: '#cfe8ff', ei: 0.3, depthWrite: false }), false, false); glass.position.set(0, 0.98, 0.4); g.add(glass);
  const frame = prism(rrectRing(1.62, 0.86, 0.04, 1.48, 0.74, 0.03), 0.04, trim); frame.position.set(0, 0.98, 0.41); g.add(frame);
  const sb = box(1.26, 0.42, 0.06, toon('#1f3a6a')); sb.position.set(0, 1.7, 0.0); g.add(sb); const sign = mesh(new THREE.PlaneGeometry(1.16, 0.34), toon('#ffffff', { map: signTex('MILK', '#2f5a9a', '#ffffff', 256, 76, 50), emissive: '#ffffff', ei: 0.2 })); sign.position.set(0, 1.7, 0.035); g.add(sign);
  for (const x of [-0.7, 0.7]) for (const z of [-0.3, 0.3]) { const wh = cyl(0.06, 0.06, 0.05, toon('#222'), 10); wh.rotation.z = Math.PI / 2; wh.position.set(x, 0.06, z); g.add(wh); }
  const cold = new THREE.PointLight('#cfe6ff', 1.2, 3, 1.5); cold.position.set(0, 1.0, 0.7); g.add(cold);
  g.userData.bottles = bottles; return g; }
export function makeRegister() { const g = new THREE.Group(); const brass = toon('#c8a040', { emissive: '#3a2a00', ei: 0.3 }), dark = toon('#3a2a1a');
  const base = box(0.62, 0.18, 0.52, dark); base.position.y = 0.09; g.add(base); const body = box(0.56, 0.32, 0.38, brass); body.position.set(0, 0.34, -0.04); g.add(body);
  const top = box(0.42, 0.2, 0.12, brass); top.position.set(0, 0.6, -0.16); g.add(top); const disp = mesh(new THREE.PlaneGeometry(0.32, 0.12), toon('#ffffff', { map: signTex('$ 0.05', '#f4f0e6', '#222', 128, 48, 30) })); disp.position.set(0, 0.62, -0.098); g.add(disp);
  for (let r = 0; r < 3; r++) for (let i = 0; i < 5; i++) { const k = cyl(0.025, 0.025, 0.03, toon('#f4f0e6'), 8); k.rotation.x = Math.PI / 2 - 0.6; k.position.set(-0.2 + i * 0.1, 0.3 + r * 0.06, 0.16 - r * 0.03); g.add(k); }
  const crank = cyl(0.02, 0.02, 0.2, brass, 6); crank.rotation.z = Math.PI / 2; crank.position.set(0.38, 0.35, 0); g.add(crank);
  const drawer = new THREE.Group(); const df = box(0.58, 0.14, 0.48, dark); drawer.add(df); const tray = box(0.5, 0.02, 0.4, toon('#6a4a2e')); tray.position.y = 0.065; drawer.add(tray);
  drawer.position.set(0, 0.09, 0.0); g.add(drawer); g.userData.drawer = drawer; return g; }
export function makeBread(s = 1) { const g = new THREE.Group(); const l = mesh(new THREE.CapsuleGeometry(0.09, 0.2, 6, 12), toon('#c8843e')); l.rotation.z = Math.PI / 2; l.scale.set(1, 1, 0.8); g.add(l);
  for (let i = 0; i < 3; i++) { const c = box(0.02, 0.02, 0.12, toon('#e8c088'), false, false); c.position.set(-0.08 + i * 0.08, 0.075, 0); c.rotation.y = 0.5; g.add(c); } g.scale.setScalar(s); return g; }
export function makeSnack(color = '#d0402a', s = 1) { const g = new THREE.Group(); const b = box(0.2, 0.28, 0.08, toon(color, { map: boxTex() })); b.position.y = 0.14; g.add(b); g.scale.setScalar(s); return g; }
export function makeCan(color = '#b5262f', s = 1) { const g = new THREE.Group(); const c = cyl(0.06, 0.06, 0.15, toon(color, { map: labelTex() }), 14); c.position.y = 0.075; g.add(c); const t = cyl(0.058, 0.058, 0.005, toon('#c8ccd2'), 14); t.position.y = 0.152; g.add(t); g.scale.setScalar(s); return g; }
export function makeJar(color = '#e8a030', s = 1) { const g = new THREE.Group(); const j = cyl(0.08, 0.08, 0.18, toon(color, { emissive: color, ei: 0.15 }), 14); j.position.y = 0.09; g.add(j); const lid = cyl(0.07, 0.07, 0.04, toon('#c8a040'), 14); lid.position.y = 0.2; g.add(lid); g.scale.setScalar(s); return g; }
export function makeBulb() { const g = new THREE.Group(); const b = mesh(new THREE.SphereGeometry(0.16, 16, 12), toon('#fff3a0', { emissive: '#ffe060', ei: 1.2 }), false, false); b.position.y = 0.12; g.add(b);
  const s = cyl(0.07, 0.07, 0.1, toon('#a8a8a8'), 10); s.position.y = -0.06; g.add(s); for (let i = 0; i < 8; i++) { const ray = box(0.025, 0.12, 0.01, toon('#ffe060', { emissive: '#ffe060', ei: 1 }), false, false); const a = i / 8 * Math.PI * 2; ray.position.set(Math.cos(a) * 0.3, 0.12 + Math.sin(a) * 0.3, 0); ray.rotation.z = a - Math.PI / 2; g.add(ray); } return g; }
export function makeMoth() { const g = new THREE.Group(); const m = toon('#8a7a68'); const b = mesh(new THREE.CapsuleGeometry(0.015, 0.05, 3, 6), toon('#4a3a2a'), false, false); b.rotation.z = Math.PI / 2; g.add(b);
  const wings = []; for (const sx of [-1, 1]) { const w = mesh(new THREE.CircleGeometry(0.06, 10), toon('#a89880', { side: THREE.DoubleSide }), false, false); w.scale.set(1, 0.7, 1); const p = new THREE.Group(); w.position.set(0, 0, sx * 0.05); w.rotation.x = Math.PI / 2; p.add(w); g.add(p); wings.push(p); } g.userData.wings = wings; return g; }
export function makeCoin() { const c = cyl(0.05, 0.05, 0.012, toon('#e0b030', { emissive: '#6a4a00', ei: 0.4 }), 16); c.rotation.x = Math.PI / 2; const g = new THREE.Group(); g.add(c); return g; }
export function makeBill() { const g = new THREE.Group(); const b = mesh(new THREE.PlaneGeometry(0.3, 0.14), toon('#7ab070', { side: THREE.DoubleSide, map: signTex('$', '#9ac890', '#2f5a2a', 128, 60, 40) }), false, false); g.add(b); return g; }
export function makeWallet() { const g = new THREE.Group(); const m = toon('#6a3a22'); const back = box(0.34, 0.24, 0.03, m); g.add(back); const flap = new THREE.Group(); const f = box(0.34, 0.24, 0.03, toon('#7a4a2a')); f.position.x = 0.17; flap.add(f); flap.position.set(0.17, 0, 0.03); g.add(flap);
  for (let i = 0; i < 3; i++) { const bl = box(0.3, 0.12, 0.004, toon('#9ac890')); bl.position.set(0, 0.04 + i * 0.02, 0.018 + i * 0.004); g.add(bl); g.userData['bill' + i] = bl; } g.userData.flap = flap; return g; }
export function makeCart() { const g = new THREE.Group(); const wire = toon('#b8c0c8'), red = toon('#c8302a');
  const bkt = new THREE.Group(); for (const [w, h, d, x, y, z] of [[0.9, 0.04, 0.6, 0, 0.55, 0], [0.9, 0.5, 0.03, 0, 0.8, 0.3], [0.9, 0.5, 0.03, 0, 0.8, -0.3], [0.03, 0.5, 0.6, 0.45, 0.8, 0], [0.03, 0.5, 0.6, -0.45, 0.8, 0]]) { const p = box(w, h, d, toon('#c8d0d8', { transparent: true, opacity: 0.55 })); p.position.set(x, y, z); bkt.add(p); }
  g.add(bkt); const hdl = cyl(0.025, 0.025, 0.62, red, 8); hdl.rotation.x = Math.PI / 2; hdl.position.set(-0.6, 1.12, 0); g.add(hdl); for (const z of [-0.28, 0.28]) { const s = box(0.2, 0.04, 0.03, wire); s.position.set(-0.52, 1.08, z); s.rotation.z = -0.4; g.add(s); }
  for (const x of [-0.35, 0.35]) for (const z of [-0.25, 0.25]) { const l = box(0.03, 0.5, 0.03, wire); l.position.set(x, 0.3, z); g.add(l); const wh = cyl(0.07, 0.07, 0.04, toon('#222'), 10); wh.rotation.x = Math.PI / 2; wh.position.set(x, 0.07, z); g.add(wh); }
  g.userData.basket = bkt; return g; }

// instanced goods: kind -> geometry + colour palette
const GOODS = {
  bread: { geo: () => { const g = new THREE.CapsuleGeometry(0.08, 0.2, 4, 10); g.rotateZ(Math.PI / 2); g.scale(1, 1, 0.8); return g; }, map: null, cols: ['#c8843e', '#b8743a', '#d89a50', '#a8642e'], w: 0.36, h: 0.17 },
  snacks: { geo: () => { const g = new THREE.BoxGeometry(0.2, 0.28, 0.08); g.translate(0, 0.14, 0); return g; }, map: boxTex, cols: ['#d0402a', '#e8a030', '#2f6fb8', '#3f8a4a', '#c83a6a', '#f0c840'], w: 0.22, h: 0.3 },
  cans: { geo: () => { const g = new THREE.CylinderGeometry(0.06, 0.06, 0.15, 12); g.translate(0, 0.075, 0); return g; }, map: labelTex, cols: ['#b5262f', '#2f6fb8', '#3f8a4a', '#e8a030', '#8a3a8a'], w: 0.13, h: 0.16 },
  jars: { geo: () => { const g = new THREE.CylinderGeometry(0.08, 0.08, 0.2, 12); g.translate(0, 0.1, 0); return g; }, map: null, cols: ['#e8a030', '#c83a2a', '#7a4a8a', '#e86a8a'], w: 0.18, h: 0.21 },
  boxes: { geo: () => { const g = new THREE.BoxGeometry(0.24, 0.34, 0.16); g.translate(0, 0.17, 0); return g; }, map: boxTex, cols: ['#e84a3a', '#f0b020', '#2a8ae0', '#40b060', '#e060a0', '#8a50d0', '#f07a20', '#20b0b0'], w: 0.26, h: 0.36 },
  jugs: { geo: () => { const g = new THREE.BoxGeometry(0.22, 0.3, 0.22); g.translate(0, 0.15, 0); return g; }, map: null, cols: ['#fbfbf6', '#fbfbf6', '#f4f8ff'], w: 0.25, h: 0.32 },
};
// fill shelf rows: rows = [{ kind, x0, x1 (along local x), y, z, ry }]; returns one InstancedMesh per kind
export function goods(rows, seed = 1) { const r = rng(seed); const per = {};
  for (const row of rows) { const G = GOODS[row.kind]; (per[row.kind] ||= []); for (let x = row.x0; x <= row.x1 - G.w * 0.5; x += G.w * (1 + r() * 0.15)) { if (r() < (row.gap ?? 0.06)) continue; per[row.kind].push({ x, y: row.y, z: row.z, ry: (row.ry ?? 0) + (r() - 0.5) * 0.2, c: G.cols[Math.floor(r() * G.cols.length)], stack: row.stack ?? 1 }); } }
  const out = new THREE.Group(); const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), s = new THREE.Vector3(1, 1, 1), p = new THREE.Vector3();
  for (const [k, list] of Object.entries(per)) { const G = GOODS[k]; const all = []; list.forEach(o => { for (let i = 0; i < o.stack; i++) all.push({ ...o, y: o.y + i * G.h }); });
    const im = new THREE.InstancedMesh(G.geo(), toon('#ffffff', G.map ? { map: G.map() } : {}), all.length); im.castShadow = true; im.receiveShadow = true;
    all.forEach((o, i) => { p.set(o.x, o.y, o.z); q.setFromEuler(e.set(0, o.ry, 0)); M.compose(p, q, s); im.setMatrixAt(i, M); im.setColorAt(i, new THREE.Color(o.c)); }); out.add(im); }
  return out; }
// old wooden shelf unit along z, two faces (+x / -x); faces = { px: [[kind, z0, z1]], nx: [...] }
function oldShelf(len, faces, seed) { const g = new THREE.Group(); const wood = toon('#7a5232'), dark = toon('#5a3a22');
  const back = box(0.06, 2.1, len, dark); back.position.y = 1.05; g.add(back);
  for (const y of [0.1, 0.62, 1.14, 1.66]) { const s = box(0.9, 0.05, len, wood); s.position.y = y; g.add(s); } const topb = box(0.92, 0.08, len + 0.04, dark); topb.position.y = 2.12; g.add(topb);
  for (const z of [-len / 2, len / 2]) { const e = box(0.92, 2.16, 0.06, dark); e.position.set(0, 1.08, z); g.add(e); }
  const rows = []; for (const [face, sx] of [['px', 1], ['nx', -1]]) for (const [kind, z0, z1] of faces[face] || []) for (const y of [0.125, 0.645, 1.165, 1.685]) rows.push({ kind, x0: z0, x1: z1, y, z: -sx * 0.22, ry: 0, stack: kind === 'cans' ? 2 : 1 });
  const gd = goods(rows, seed); gd.rotation.y = -Math.PI / 2; g.add(gd); // goods laid along x, rotated to run along z
  return g; }
function hangSign(text, w = 1.8, bg = '#7a2a22', fg = '#f4e8c8') { const g = new THREE.Group(); const b = box(w, 0.42, 0.05, toon('#3a2a1a')); g.add(b); for (const sz of [1, -1]) { const p = mesh(new THREE.PlaneGeometry(w - 0.08, 0.36), toon('#ffffff', { map: signTex(text, bg, fg, 512, 100, 52) })); p.position.z = sz * 0.03; if (sz < 0) p.rotation.y = Math.PI; g.add(p); }
  for (const x of [-w / 2 + 0.15, w / 2 - 0.15]) { const c = cyl(0.008, 0.008, 0.6, toon('#222'), 4); c.position.set(x, 0.5, 0); g.add(c); } return g; }

// ---------- TOWN: Frank's 1930s market (interior) + the street outside (front = +z) ----------
export function makeTown() {
  const g = new THREE.Group(); g.position.copy(TOWN); const W = 10, Hh = 3.6, zb = -10, zf = 4;
  const floor = mesh(new THREE.PlaneGeometry(W, zf - zb), toon('#ffffff', { map: planks([5, 5]) })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0.001, (zf + zb) / 2); g.add(floor);
  const wpM = toon('#ffffff', { map: wallpaper([3, 1]) }), wainM = toon('#6a4228'), brickM = toon('#ffffff', { map: brick([2, 2]) });
  // back + side walls (wallpaper over a wood wainscot)
  const back = mesh(new THREE.PlaneGeometry(W, Hh), wpM); back.position.set(0, Hh / 2, zb); g.add(back); const bw = box(W, 1.0, 0.04, wainM); bw.position.set(0, 0.5, zb + 0.03); g.add(bw);
  for (const sx of [-1, 1]) { const s = mesh(new THREE.PlaneGeometry(zf - zb, Hh), wpM); s.position.set(sx * W / 2, Hh / 2, (zf + zb) / 2); s.rotation.y = -sx * Math.PI / 2; g.add(s); const w2 = box(0.04, 1.0, zf - zb, wainM); w2.position.set(sx * (W / 2 - 0.03), 0.5, (zf + zb) / 2); g.add(w2); }
  const ceil = mesh(new THREE.PlaneGeometry(W, zf - zb), toon('#ffffff', { map: tin([5, 7]) })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, Hh, (zf + zb) / 2); g.add(ceil); g.userData.ceiling = ceil;
  // front wall with the door (x 0.9..2.1) and the big display window (x -4..-1); brick outside, wallpaper inside
  const fm = [brickM, brickM, brickM, brickM, brickM, wpM]; const seg = (x0, x1, y0, y1) => { const b = mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, 0.25), fm); b.position.set((x0 + x1) / 2, (y0 + y1) / 2, zf + 0.125); g.add(b); };
  seg(-5.4, -4, 0, 5.2); seg(-4, -1, 0, 0.9); seg(-4, -1, 2.6, 5.2); seg(-1, 0.9, 0, 5.2); seg(0.9, 2.1, 2.4, 5.2); seg(2.1, 5.4, 0, 5.2);
  const glassM = toon('#cfe4f0', { transparent: true, opacity: 0.18, emissive: '#cfe4f0', ei: 0.2, depthWrite: false }); const win = mesh(new THREE.PlaneGeometry(3, 1.7), glassM, false, false); win.position.set(-2.5, 1.75, zf + 0.12); g.add(win);
  const frM = toon('#2f4a3a'); for (const [w, h, x, y] of [[3.1, 0.1, -2.5, 0.92], [3.1, 0.1, -2.5, 2.58], [0.1, 1.7, -4, 1.75], [0.1, 1.7, -1, 1.75], [0.06, 1.7, -2.5, 1.75]]) { const f = box(w, h, 0.3, frM); f.position.set(x, y, zf + 0.12); g.add(f); }
  const lettering = mesh(new THREE.PlaneGeometry(2.4, 0.4), toon('#ffffff', { map: signTex('GROCERIES', 'rgba(0,0,0,0)', '#f0d070', 512, 100, 64), transparent: true }), false, false); lettering.position.set(-2.5, 2.2, zf + 0.26); g.add(lettering);
  for (const [w, h, x, y] of [[0.1, 2.4, 0.9, 1.2], [0.1, 2.4, 2.1, 1.2], [1.3, 0.1, 1.5, 2.4]]) { const f = box(w, h, 0.32, frM); f.position.set(x, y, zf + 0.12); g.add(f); }
  const door = new THREE.Group(); const dp = box(1.14, 2.3, 0.06, toon('#2f4a3a')); dp.position.set(0.57, 1.15, 0); door.add(dp); const dg = mesh(new THREE.PlaneGeometry(0.8, 1.1), glassM, false, false); dg.position.set(0.57, 1.5, 0.035); door.add(dg);
  const knob = mesh(new THREE.SphereGeometry(0.04, 8, 6), toon('#c8a040')); knob.position.set(1.0, 1.1, 0.06); door.add(knob); door.position.set(0.93, 0, zf + 0.05); door.rotation.y = 1.25; g.add(door); g.userData.door = door;
  const bell = mesh(new THREE.ConeGeometry(0.07, 0.1, 10), toon('#e0b030', { emissive: '#6a4a00', ei: 0.4 })); bell.position.set(1.0, 2.3, zf - 0.08); g.add(bell); g.userData.bell = bell;
  // facade: sign board, awning, neighbours
  const sb = box(6.4, 0.9, 0.12, toon('#1f4a3a')); sb.position.set(-0.6, 3.9, zf + 0.32); g.add(sb); const sgn = mesh(new THREE.PlaneGeometry(6.1, 0.75), toon('#ffffff', { map: signTex("FRANK'S MARKET", '#1f4a3a', '#f0d070', 1024, 128, 84) })); sgn.position.set(-0.6, 3.9, zf + 0.39); g.add(sgn);
  const aw = mesh(new THREE.PlaneGeometry(7.4, 1.5), toon('#ffffff', { map: stripesTex('#b5262f', '#f4ecd8', [6, 1]), side: THREE.DoubleSide })); aw.position.set(-0.6, 2.95, zf + 0.85); aw.rotation.x = -1.05; g.add(aw);
  const ral = cyl(0.03, 0.03, 7.4, toon('#3a3a3a'), 6); ral.rotation.z = Math.PI / 2; ral.position.set(-0.6, 2.6, zf + 1.48); g.add(ral);
  const nb = [['#a85a3e', 12, 9], ['#8a6a4a', 14, 7.5], ['#6a7a8a', 12, 10]]; for (const [sx, k] of [[-1, 0], [1, 1], [-2, 2], [2, 0]]) { const [col, h, wdt] = nb[k]; const x = sx > 0 ? 5.4 + wdt / 2 + (Math.abs(sx) - 1) * wdt : -5.4 - wdt / 2 - (Math.abs(sx) - 1) * wdt;
    const b = box(wdt, h, 6, toon('#ffffff', { map: brick([3, 4]) })); b.material.color.set(col).lerp(new THREE.Color('#ffffff'), 0.4); b.position.set(x, h / 2, zf - 3); g.add(b);
    for (let fl = 0; fl < Math.floor(h / 3); fl++) for (let i = 0; i < 3; i++) { const wx = x - wdt / 3 + i * wdt / 3, wy = 1.8 + fl * 3; const wm = box(1.1, 1.5, 0.08, toon('#2a3a4a', { emissive: '#3a5070', ei: 0.3 })); wm.position.set(wx, wy, zf + 0.02); g.add(wm); const sill = box(1.3, 0.1, 0.2, toon('#e8e0d0')); sill.position.set(wx, wy - 0.8, zf + 0.06); g.add(sill); } }
  // street
  const side = mesh(new THREE.PlaneGeometry(80, 2.6), toon('#ffffff', { map: concrete([20, 1]) })); side.rotation.x = -Math.PI / 2; side.position.set(0, 0.12, zf + 1.3); g.add(side);
  const curb = box(80, 0.14, 0.2, toon('#b8b4ac')); curb.position.set(0, 0.06, zf + 2.6); g.add(curb);
  const road = mesh(new THREE.PlaneGeometry(80, 8), toon('#ffffff', { map: asphalt([16, 2]) })); road.rotation.x = -Math.PI / 2; road.position.set(0, 0, zf + 6.6); g.add(road);
  for (let i = 0; i < 16; i++) { const d = box(1.6, 0.01, 0.14, toon('#e8d890'), false, true); d.position.set(-38 + i * 5, 0.01, zf + 6.6); g.add(d); }
  const side2 = mesh(new THREE.PlaneGeometry(80, 3), toon('#ffffff', { map: concrete([20, 1]) })); side2.rotation.x = -Math.PI / 2; side2.position.set(0, 0.12, zf + 12.1); g.add(side2);
  const gr = mesh(new THREE.PlaneGeometry(200, 60), toon('#ffffff', { map: grass([40, 12]) })); gr.rotation.x = -Math.PI / 2; gr.position.set(0, -0.02, zf + 40); g.add(gr);
  const cols = ['#b86a4a', '#d8b878', '#7a8a6a', '#c8906a', '#8a6a8a', '#a8b0b8']; const names = ['BAKERY', 'BANK', 'HARDWARE', 'DINER', 'BARBER', 'POST'];
  for (let i = 0; i < 9; i++) { const x = -26 + i * 6.5, h = 7 + (i % 3) * 2.5; const b = box(6.3, h, 5, toon('#ffffff', { map: brick([2, 3]) })); b.material.color.set(cols[i % 6]).lerp(new THREE.Color('#ffffff'), 0.35); b.position.set(x, h / 2, zf + 16.2); g.add(b);
    for (let fl = 0; fl < Math.floor(h / 2.8); fl++) for (let k = 0; k < 2; k++) { const wm = box(1.2, 1.4, 0.08, toon('#2a3a4a', { emissive: '#3a5070', ei: 0.3 })); wm.position.set(x - 1.5 + k * 3, 1.6 + fl * 2.8, zf + 13.66); g.add(wm); }
    const s = mesh(new THREE.PlaneGeometry(3, 0.6), toon('#ffffff', { map: signTex(names[i % 6], '#2a2a3a', '#f0e0b0', 512, 100, 60) })); s.position.set(x, 3.4, zf + 13.68); s.rotation.y = Math.PI; g.add(s);
    const awn = box(4.6, 0.08, 1.2, toon('#ffffff', { map: stripesTex(['#2f6a4a', '#2f4a8a', '#b5262f'][i % 3], '#f4ecd8', [3, 1]) })); awn.position.set(x, 2.9, zf + 13.1); awn.rotation.x = 0.25; g.add(awn); }
  // street furniture: lamp posts, trees, car, hydrant, bench, crates of apples
  const iron = toon('#2a2e2a'); for (const x of [-12, -4.5, 7, 15]) for (const z of [zf + 2.2, zf + 11.2]) { const p = cyl(0.07, 0.1, 4.2, iron, 8); p.position.set(x, 2.1, z); g.add(p); const l = mesh(new THREE.SphereGeometry(0.22, 12, 10), toon('#fff4d0', { emissive: '#ffe8b0', ei: 0.8 }), false, false); l.position.set(x, 4.35, z); g.add(l); const cap = cyl(0.05, 0.25, 0.15, iron, 10); cap.position.set(x, 4.55, z); g.add(cap); }
  for (const x of [-17, 10.5, -8.5]) { const t = new THREE.Group(); const tr = cyl(0.14, 0.2, 2.4, toon('#5a3a22'), 8); tr.position.y = 1.2; t.add(tr); for (let k = 0; k < 4; k++) { const f = mesh(new THREE.SphereGeometry(0.9 + k * 0.1, 12, 10), toon(['#4a7a3a', '#5a8a3e', '#3f6a34'][k % 3])); f.position.set((k % 2 - 0.5) * 0.7, 2.7 + (k > 1 ? 0.6 : 0), (k - 1.5) * 0.3); t.add(f); } t.position.set(x, 0.12, zf + 2.0); g.add(t);
    const pit = box(1.2, 0.05, 1.2, toon('#4a3a2a')); pit.position.set(x, 0.13, zf + 2.0); g.add(pit); }
  const car = new THREE.Group(); const cm = toon('#2f4a3a'), blk = toon('#1a1a1e'); const body = box(3.6, 0.6, 1.5, cm); body.position.y = 0.75; car.add(body); const cab = box(1.7, 0.75, 1.4, cm); cab.position.set(-0.4, 1.4, 0); car.add(cab);
  for (const sz of [-1, 1]) { const w = box(1.4, 0.5, 0.02, toon('#9ab8d0', { emissive: '#6a8aa0', ei: 0.3 })); w.position.set(-0.4, 1.45, sz * 0.71); car.add(w); }
  for (const x of [-1.2, 1.2]) for (const sz of [-1, 1]) { const f = mesh(new THREE.SphereGeometry(0.5, 14, 10, 0, Math.PI * 2, 0, Math.PI / 2), cm); f.scale.set(1.1, 0.8, 0.5); f.position.set(x, 0.6, sz * 0.72); car.add(f); const wh = cyl(0.36, 0.36, 0.22, blk, 16); wh.rotation.x = Math.PI / 2; wh.position.set(x, 0.36, sz * 0.75); car.add(wh); const hub = cyl(0.14, 0.14, 0.24, toon('#c8c8c8'), 10); hub.rotation.x = Math.PI / 2; hub.position.copy(wh.position); car.add(hub); }
  for (const sz of [-1, 1]) { const hl = mesh(new THREE.SphereGeometry(0.13, 10, 8), toon('#fff4d0', { emissive: '#ffe8b0', ei: 0.6 })); hl.position.set(1.85, 1.0, sz * 0.5); car.add(hl); } const grl = box(0.08, 0.5, 0.8, toon('#c8c8c8')); grl.position.set(1.82, 0.85, 0); car.add(grl);
  car.position.set(-9.5, 0, zf + 3.7); g.add(car); g.userData.car = car;
  const hyd = cyl(0.12, 0.14, 0.6, toon('#c8302a'), 10); hyd.position.set(4.2, 0.42, zf + 2.2); g.add(hyd); const hc = mesh(new THREE.SphereGeometry(0.13, 10, 8), toon('#c8302a')); hc.position.set(4.2, 0.72, zf + 2.2); g.add(hc);
  const bench = new THREE.Group(); const bs = box(1.8, 0.08, 0.45, toon('#7a5232')); bs.position.y = 0.5; bench.add(bs); const bb = box(1.8, 0.4, 0.06, toon('#7a5232')); bb.position.set(0, 0.8, -0.2); bench.add(bb); for (const x of [-0.8, 0.8]) { const l = box(0.06, 0.5, 0.4, iron); l.position.set(x, 0.25, 0); bench.add(l); } bench.position.set(-6.8, 0.12, zf + 0.8); g.add(bench);
  for (let i = 0; i < 3; i++) { const cr = box(0.7, 0.45, 0.5, toon('#a07a48')); cr.position.set(-4.6 + i * 0.75, 0.35 + (i === 1 ? 0.0 : 0), zf + 0.7); g.add(cr); g.add(goods([{ kind: 'jars', x0: -4.9 + i * 0.75, x1: -4.3 + i * 0.75, y: 0.58, z: zf + 0.7, gap: 0 }], 60 + i)); }
  // ---- interior: counter, register, shelves, wall shelves, lamps, decor ----
  const counter = new THREE.Group(); const ct = box(2.8, 0.08, 0.8, toon('#8a5a32')); ct.position.y = 1.02; counter.add(ct); const cf = box(2.7, 1.0, 0.7, toon('#5a3a22')); cf.position.y = 0.5; counter.add(cf);
  for (let i = 0; i < 5; i++) { const pn = box(0.42, 0.7, 0.02, toon('#6a4428')); pn.position.set(-1.08 + i * 0.54, 0.5, 0.36); counter.add(pn); } counter.position.set(-2.6, 0, 1.4); g.add(counter);
  const reg = makeRegister(); reg.position.set(-1.45, 1.06, 1.4); reg.rotation.y = Math.PI; g.add(reg); g.userData.register = reg;
  for (let i = 0; i < 3; i++) { const j = makeJar(['#e8a030', '#c83a2a', '#7a4a8a'][i], 1.1); j.position.set(-3.6 + i * 0.3, 1.06, 1.55); g.add(j); }
  const scale = new THREE.Group(); const sp = cyl(0.18, 0.18, 0.03, toon('#c8a040'), 16); sp.position.y = 0.3; scale.add(sp); const sbd = box(0.24, 0.28, 0.2, toon('#e8e0d0')); sbd.position.y = 0.14; scale.add(sbd); scale.position.set(-3.0, 1.06, 1.45); g.add(scale);
  const roll = cyl(0.08, 0.08, 0.5, toon('#e8dcc0'), 10); roll.rotation.z = Math.PI / 2; roll.position.set(-3.4, 1.15, 1.2); g.add(roll);
  // centre shelf units: dad's route down the middle aisle passes bread (left), snacks (right), then canned goods (left)
  const L1 = oldShelf(7.2, { px: [['bread', 1.0, 3.6], ['boxes', -1.0, 1.0], ['cans', -3.6, -1.0]], nx: [['cans', -3.6, 0], ['jars', 0, 3.6]] }, 3); L1.position.set(-1.55, 0, -4.4); g.add(L1);
  const L2 = oldShelf(7.2, { nx: [['snacks', -1.2, 1.2], ['boxes', -3.6, -1.2], ['boxes', 1.2, 3.6]], px: [['cans', -3.6, 3.6]] }, 4); L2.position.set(1.55, 0, -4.4); g.add(L2);
  // extra bread baskets at the bread section, a snack table and a pyramid of cans
  for (let i = 0; i < 2; i++) { const bk = cyl(0.42, 0.32, 0.35, toon('#b8884a'), 14); bk.position.set(-0.55, 0.4, -1.6 - i * 1.0); g.add(bk); const st = cyl(0.04, 0.04, 0.25, toon('#5a3a22'), 6); st.position.set(-0.55, 0.12, -1.6 - i * 1.0); g.add(st);
    for (let k = 0; k < 4; k++) { const b = makeBread(1.1); b.position.set(-0.55 + (k % 2 - 0.5) * 0.3, 0.62 + Math.floor(k / 2) * 0.12, -1.6 - i * 1.0 + (k - 1.5) * 0.12); b.rotation.y = k * 0.7; g.add(b); } }
  const pyr = []; for (let l = 0; l < 4; l++) for (let i = 0; i <= 3 - l; i++) for (let j = 0; j <= 3 - l; j++) pyr.push({ x: -0.6 + i * 0.13 + l * 0.065, y: 0.0 + l * 0.15, z: -6.6 + j * 0.13 + l * 0.065 });
  const pyrG = new THREE.Group(); { const im = new THREE.InstancedMesh(GOODS.cans.geo(), toon('#ffffff', { map: labelTex() }), pyr.length); pyr.forEach((o, i) => { im.setMatrixAt(i, new THREE.Matrix4().setPosition(o.x, o.y, o.z)); im.setColorAt(i, new THREE.Color(['#b5262f', '#e8a030'][i % 2])); }); im.castShadow = true; pyrG.add(im); } g.add(pyrG);
  for (const [t, z, x] of [['BREAD', -2.2, -0.0], ['SNACKS', -4.4, 0.0], ['CANNED GOODS', -6.6, 0.0]]) { const s = hangSign(t, t.length > 7 ? 2.4 : 1.6); s.position.set(x, 2.75, z); g.add(s); }
  // wall shelves on both sides, sacks, barrels, crates, broom, clock, posters, stockroom door
  for (const sx of [-1, 1]) { const ws = oldShelf(sx < 0 ? 7.0 : 6.0, { [sx < 0 ? 'px' : 'nx']: [['jars', -3.5, -1], ['boxes', -1, 1.2], ['cans', 1.2, 3.5]] }, 7 + sx); ws.position.set(sx * 4.6, 0, sx < 0 ? -4.6 : -5.6); g.add(ws); }
  for (let i = 0; i < 4; i++) { const sk = mesh(new THREE.CapsuleGeometry(0.25, 0.35, 6, 10), toon('#d8c8a0')); sk.position.set(4.3 - (i % 2) * 0.5, 0.42 + (i > 1 ? 0.5 : 0), -1.2 - (i % 2) * 0.4); sk.rotation.z = (i - 1.5) * 0.15; g.add(sk); }
  for (let i = 0; i < 2; i++) { const br = cyl(0.36, 0.36, 0.85, toon('#8a5a32'), 14); br.position.set(-4.3, 0.43, -0.4 - i * 0.85); g.add(br); for (const y of [0.15, 0.7]) { const hoop = cyl(0.37, 0.37, 0.05, toon('#3a3a3a'), 14); hoop.position.set(-4.3, y, -0.4 - i * 0.85); g.add(hoop); } }
  g.add(goods([{ kind: 'jars', x0: -4.55, x1: -4.05, y: 0.86, z: -0.4, gap: 0 }], 70));
  const broom = new THREE.Group(); const bh = cyl(0.02, 0.02, 1.5, toon('#c8a060'), 6); bh.position.y = 0.95; broom.add(bh); const bhd = box(0.3, 0.25, 0.08, toon('#d8b860')); bhd.position.y = 0.12; broom.add(bhd); broom.position.set(-4.8, 0, -9.6); broom.rotation.z = 0.15; g.add(broom);
  const clock = cyl(0.3, 0.3, 0.06, toon('#f4f0e6'), 20); clock.rotation.x = Math.PI / 2; clock.position.set(2.5, 2.9, zb + 0.05); g.add(clock); for (const [a, l] of [[0.6, 0.18], [2.2, 0.24]]) { const hnd = box(0.025, l, 0.01, toon('#222')); hnd.position.set(2.5 + Math.sin(a) * l / 2, 2.9 + Math.cos(a) * l / 2, zb + 0.09); hnd.rotation.z = -a; g.add(hnd); }
  const sdoor = box(1.1, 2.2, 0.06, toon('#5a3a22')); sdoor.position.set(0.8, 1.1, zb + 0.04); g.add(sdoor); const sds = mesh(new THREE.PlaneGeometry(0.8, 0.2), toon('#ffffff', { map: signTex('STOCK ROOM', '#e8dcc0', '#3a2a1a', 256, 64, 30) })); sds.position.set(0.8, 1.9, zb + 0.08); g.add(sds);
  for (const [x, k] of [[-2.6, 0], [4.0, 1]]) { const p = mesh(new THREE.PlaneGeometry(0.9, 1.2), toon('#ffffff', { map: signTex(k ? 'FRESH EGGS 15¢' : 'COFFEE 10¢', k ? '#e8d8b0' : '#b5262f', k ? '#b5262f' : '#f4e8c8', 256, 340, 30) })); p.position.set(x, 2.3, zb + 0.05); g.add(p); }
  for (let i = 0; i < 4; i++) { const cr = box(0.8, 0.55, 0.6, toon('#a07a48')); cr.position.set(2.6 + (i % 2) * 0.85, 0.28 + Math.floor(i / 2) * 0.56, zb + 0.5); cr.rotation.y = (i - 1.5) * 0.05; g.add(cr); }
  // where the milk case lives: front (by the door) and the back-left corner; a floor mark shows both
  g.userData.milkFront = { pos: v(4.35, 0, 2.3), ry: -Math.PI / 2 }; g.userData.milkBack = { pos: v(-3.9, 0, -9.45), ry: 0 };
  // lamps
  for (const z of [1.5, -2.5, -6.5]) for (const x of [-2.4, 2.4]) { const cord = cyl(0.01, 0.01, 0.6, toon('#222'), 4); cord.position.set(x, Hh - 0.3, z); g.add(cord); const sh = cyl(0.1, 0.36, 0.25, toon('#2f5a4a'), 14); sh.position.set(x, Hh - 0.7, z); g.add(sh);
    const b = mesh(new THREE.SphereGeometry(0.1, 10, 8), toon('#fff6d8', { emissive: '#fff0c0', ei: 1.5 }), false, false); b.position.set(x, Hh - 0.84, z); g.add(b); }
  for (const z of [1.0, -4.0, -8.5]) { const pl = new THREE.PointLight('#ffd9a0', 4, 9, 1.4); pl.position.set(0, Hh - 1.0, z); g.add(pl); }
  const fan = new THREE.Group(); for (let i = 0; i < 4; i++) { const bl = box(1.0, 0.02, 0.18, toon('#6a4428')); bl.position.x = 0.5; const p = new THREE.Group(); p.add(bl); p.rotation.y = i * Math.PI / 2; fan.add(p); } fan.position.set(0, Hh - 0.35, -4.4); g.add(fan); g.userData.fan = fan;
  // walking path (dashes) from door to the back corner, revealed in the overhead shot
  const path = []; const P = [v(1.5, 0, 3.2), v(0, 0, 1.2), v(0, 0, -8.4), v(-3.4, 0, -8.6)]; for (let i = 0; i < P.length - 1; i++) { const d = P[i].distanceTo(P[i + 1]); for (let k = 0; k < d / 0.45; k++) { const q = P[i].clone().lerp(P[i + 1], k * 0.45 / d); const dsh = box(0.26, 0.01, 0.1, toon('#e8302a', { emissive: '#e8302a', ei: 0.6 }), false, false); dsh.position.set(q.x, 0.012, q.z); dsh.rotation.y = Math.atan2(P[i + 1].x - P[i].x, P[i + 1].z - P[i].z) + Math.PI / 2; dsh.visible = false; g.add(dsh); path.push(dsh); } }
  g.userData.path = path;
  return g;
}

// ---------- MODERN supermarket (front/entrance at +z, dairy wall at the back) ----------
export function makeModern() {
  const g = new THREE.Group(); g.position.copy(MODERN); const W = 24, zf = 6, zb = -34, Hh = 6;
  const floor = mesh(new THREE.PlaneGeometry(W, zf - zb), toon('#ffffff', { map: tiles('#e8e6e0', '#d6d4cc', [12, 20]) })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0, (zf + zb) / 2); g.add(floor);
  const wallM = toon('#e8ece6'); const back = mesh(new THREE.PlaneGeometry(W, Hh), wallM); back.position.set(0, Hh / 2, zb); g.add(back);
  for (const sx of [-1, 1]) { const s = mesh(new THREE.PlaneGeometry(zf - zb, Hh), wallM); s.position.set(sx * W / 2, Hh / 2, (zf + zb) / 2); s.rotation.y = -sx * Math.PI / 2; g.add(s); const band = box(0.05, 0.6, zf - zb, toon('#2f8a4a')); band.position.set(sx * (W / 2 - 0.03), 4.2, (zf + zb) / 2); g.add(band); }
  const ceil = mesh(new THREE.PlaneGeometry(W, zf - zb), toon('#d8dad6', { side: THREE.DoubleSide })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, Hh, (zf + zb) / 2); g.add(ceil);
  for (let z = zf - 2; z > zb; z -= 4) for (const x of [-8, -3.2, 3.2, 8]) { const l = box(0.4, 0.06, 2.6, toon('#ffffff', { emissive: '#f4f8ff', ei: 1.3 }), false, false); l.position.set(x, Hh - 0.05, z); g.add(l); }
  for (let z = zf - 6; z > zb; z -= 10) { const pl = new THREE.PointLight('#f4f6ff', 10, 16, 1.2); pl.position.set(0, Hh - 0.8, z); g.add(pl); }
  // front: glass entrance wall with daylight
  for (const sx of [-1, 1]) { const gl = mesh(new THREE.PlaneGeometry(W / 2 - 1.6, Hh), toon('#cfe8f8', { transparent: true, opacity: 0.3, emissive: '#e8f4ff', ei: 0.6, depthWrite: false }), false, false); gl.position.set(sx * (W / 4 + 0.8), Hh / 2, zf); g.add(gl); }
  const outside = mesh(new THREE.PlaneGeometry(80, 20), flat('#dfeefa', { fog: false })); outside.position.set(0, 6, zf + 12); outside.rotation.y = Math.PI; outside.userData.noInk = true; g.add(outside);
  // aisles: tall metal shelves, dense colourful boxes both faces
  const metal = toon('#c8ccd0'), cap = toon('#2f8a4a');
  const units = [-8.6, -5.2, -1.8, 1.8, 5.2, 8.6]; g.userData.aisles = [];
  units.forEach((x, ui) => { const len = 22; const u = new THREE.Group(); const bk = box(0.08, 2.4, len, metal); bk.position.y = 1.2; u.add(bk); for (const y of [0.12, 0.62, 1.12, 1.62, 2.12]) { const s = box(1.0, 0.04, len, metal); s.position.y = y; u.add(s); const strip = box(0.02, 0.06, len, toon('#f0f0e8')); strip.position.set(0.5, y - 0.02, 0); u.add(strip); const strip2 = strip.clone(); strip2.position.x = -0.5; u.add(strip2); }
    const top = box(1.04, 0.12, len, cap); top.position.y = 2.46; u.add(top); const rows = []; for (const sz of [-1, 1]) for (const y of [0.14, 0.64, 1.14, 1.64, 2.14]) rows.push({ kind: ui === 2 && sz > 0 ? 'cans' : 'boxes', x0: -len / 2 + 0.2, x1: len / 2 - 0.2, y, z: sz * 0.26, gap: 0.03, stack: 1 });
    const gd = goods(rows, 20 + ui); gd.rotation.y = -Math.PI / 2; u.add(gd);
    for (const zz of [len / 2 + 0.5, -len / 2 - 0.5]) { const end = box(1.2, 1.3, 0.9, toon('#e8302a')); end.position.set(0, 0.65, zz); u.add(end); u.add(goods([{ kind: 'boxes', x0: -0.5, x1: 0.5, y: 1.3, z: zz, gap: 0, stack: 2 }], 50 + ui)); }
    u.position.set(x, 0, -9); g.add(u); });
  for (let i = 0; i < 5; i++) { const x = (units[i] + units[i + 1]) / 2; const s = hangSign(String(i + 1), 0.9, '#2f8a4a', '#ffffff'); s.position.set(x, 4.2, -2); g.add(s); g.userData.aisles.push(x); }
  // the dairy wall at the very back: glass-door coolers full of milk jugs, big DAIRY sign
  const cool = new THREE.Group(); const cb = box(W - 1, 2.6, 1.0, toon('#d8dce0')); cb.position.y = 1.3; cool.add(cb); const inside = box(W - 1.4, 2.2, 0.05, toon('#f4fbff', { emissive: '#e8f6ff', ei: 0.9 }), false, false); inside.position.set(0, 1.35, 0.3); cool.add(inside);
  const jr = []; for (const y of [0.3, 0.85, 1.4, 1.95]) jr.push({ kind: 'jugs', x0: -W / 2 + 1, x1: W / 2 - 1, y, z: 0.42, gap: 0.04 }); cool.add(goods(jr, 90));
  for (let x = -W / 2 + 1.6; x < W / 2 - 1; x += 1.4) { const fr = box(0.06, 2.3, 0.06, toon('#8a9098')); fr.position.set(x, 1.35, 0.62); cool.add(fr); }
  const gdoor = mesh(new THREE.PlaneGeometry(W - 1.2, 2.25), toon('#dff2ff', { transparent: true, opacity: 0.18, emissive: '#dff2ff', ei: 0.4, depthWrite: false }), false, false); gdoor.position.set(0, 1.35, 0.64); cool.add(gdoor);
  cool.position.set(0, 0, zb + 0.6); g.add(cool);
  const dsb = box(9, 1.4, 0.15, toon('#2f6fd0')); dsb.position.set(0, 4.1, zb + 0.1); g.add(dsb); const dsg = mesh(new THREE.PlaneGeometry(8.6, 1.2), toon('#ffffff', { map: signTex('DAIRY', '#2f6fd0', '#ffffff', 1024, 150, 110, false), emissive: '#ffffff', ei: 0.3 })); dsg.position.set(0, 4.1, zb + 0.19); g.add(dsg);
  const milkIcon = makeJug(4); milkIcon.position.set(6.5, 3.4, zb + 0.4); g.add(milkIcon); const mi2 = makeJug(4); mi2.position.set(-6.5, 3.4, zb + 0.4); g.add(mi2);
  // front: checkouts, carts, produce
  for (let i = 0; i < 3; i++) { const co = new THREE.Group(); const bd = box(0.9, 0.95, 2.6, toon('#3a3e44')); bd.position.y = 0.48; co.add(bd); const belt = box(0.6, 0.02, 2.2, toon('#1a1a1e')); belt.position.y = 0.97; co.add(belt);
    const lamp = box(0.3, 0.4, 0.3, toon('#e8302a', { emissive: '#e8302a', ei: 0.5 })); lamp.position.set(0, 2.2, -1.1); co.add(lamp); const pole = cyl(0.03, 0.03, 1.2, metal, 6); pole.position.set(0, 1.5, -1.1); co.add(pole); co.position.set(-9.8 + i * 2.4, 0, 3.2); g.add(co); }
  for (let i = 0; i < 4; i++) { const c = makeCart(); c.position.set(6.5 + i * 0.35, 0, 4.2); c.rotation.y = Math.PI / 2; g.add(c); }
  for (let i = 0; i < 3; i++) { const bin = box(2.0, 0.9, 1.2, toon('#7a5232')); bin.position.set(8 - i * 2.3, 0.45, 1.0); g.add(bin); const fr = new THREE.Group(); const col = ['#e8302a', '#f0a020', '#4ab040'][i]; for (let k = 0; k < 22; k++) { const ap = mesh(new THREE.SphereGeometry(0.11, 8, 6), toon(col), false, true); ap.position.set(-0.85 + (k % 8) * 0.24, 0.95 + Math.floor(k / 8) * 0.08, -0.4 + Math.floor(k / 8) * 0.3); fr.add(ap); } fr.position.set(8 - i * 2.3, 0, 1.0); g.add(fr); }
  return g;
}

// ---------- GLOBE: Earth with supermarkets popping up everywhere ----------
export function makeGlobeSet() {
  const g = new THREE.Group(); g.position.copy(GLOBE);
  const bg = mesh(new THREE.SphereGeometry(300, 32, 16), flat('#ffffff', { map: tex('space', 256, 256, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#0c1430'); gr.addColorStop(0.5, '#1d2a5a'); gr.addColorStop(1, '#0c1430'); c.fillStyle = gr; c.fillRect(0, 0, w, h); const r = rng(3); for (let i = 0; i < 400; i++) { c.fillStyle = `rgba(255,255,255,${0.3 + r() * 0.7})`; c.fillRect(r() * w, r() * h, r() < 0.1 ? 2 : 1, r() < 0.1 ? 2 : 1); } }), side: THREE.BackSide, fog: false }), false, false);
  bg.userData.noInk = true; g.add(bg);
  const earth = new THREE.Group(); g.add(earth); g.userData.earth = earth; const R = 4;
  const sph = mesh(new THREE.SphereGeometry(R, 64, 40), toon('#ffffff', { map: earthTex() })); earth.add(sph);
  const atm = mesh(new THREE.SphereGeometry(R * 1.06, 48, 32), toon('#8ac8ff', { transparent: true, opacity: 0.18, emissive: '#8ac8ff', ei: 0.8, depthWrite: false }), false, false); atm.userData.noInk = true; g.add(atm);
  const r = rng(12); const marts = []; let k = 0;
  while (marts.length < 60 && k < 2000) { k++; const u = r(), vv = r(); const th = u * Math.PI * 2, ph = Math.acos(2 * vv - 1); const n = v(Math.sin(ph) * Math.cos(th), Math.cos(ph), Math.sin(ph) * Math.sin(th)); if (Math.abs(n.y) > 0.85) continue;
    const m = new THREE.Group(); const b = box(0.32, 0.18, 0.24, toon('#f4f0e8')); b.position.y = 0.09; m.add(b); const rf = box(0.36, 0.05, 0.28, toon(['#e8302a', '#2f8a4a', '#2f6fd0', '#f0a020'][marts.length % 4])); rf.position.y = 0.2; m.add(rf);
    const d = box(0.1, 0.1, 0.01, toon('#9ad0f0', { emissive: '#9ad0f0', ei: 0.5 })); d.position.set(0, 0.06, 0.125); m.add(d);
    m.position.copy(n).multiplyScalar(R); m.quaternion.setFromUnitVectors(v(0, 1, 0), n); m.userData.n = n; earth.add(m); marts.push(m); }
  g.userData.marts = marts; return g;
}
