import * as THREE from 'three';
import { toon, flat, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';

export const CABIN = new THREE.Vector3(0, 0, 0), HANGAR = new THREE.Vector3(600, 0, 0), LAB = new THREE.Vector3(-600, 0, 0), SKY = new THREE.Vector3(0, 0, -3000), SECTION = new THREE.Vector3(0, 0, 3000);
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
const blueprint = () => tex('bp', 512, 384, (g, w, h) => { g.fillStyle = '#1f4f8f'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,0.15)'; for (let x = 0; x < w; x += 24) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y < h; y += 24) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  g.strokeStyle = '#e8f2ff'; g.lineWidth = 4; g.beginPath(); g.ellipse(250, 190, 190, 26, 0, 0, 7); g.stroke(); g.beginPath(); g.moveTo(220, 190); g.lineTo(150, 330); g.lineTo(190, 330); g.lineTo(290, 190); g.moveTo(220, 190); g.lineTo(150, 50); g.lineTo(190, 50); g.lineTo(290, 190); g.moveTo(70, 190); g.lineTo(40, 120); g.lineTo(70, 120); g.lineTo(110, 175); g.stroke();
  g.lineWidth = 3; for (let i = 0; i < 9; i++) { g.beginPath(); g.ellipse(170 + i * 22, 190, 5, 7, 0, 0, 7); g.stroke(); } g.font = 'bold 22px sans-serif'; g.fillStyle = '#e8f2ff'; g.fillText('JET LINER — CABIN WINDOW', 24, 32); g.strokeRect(330, 250, 150, 110); g.strokeRect(350, 268, 110, 74); g.beginPath(); g.arc(405, 330, 4, 0, 7); g.stroke(); });
const chalk = () => tex('chalk', 512, 340, (g, w, h) => { g.fillStyle = '#2c4434'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(240,240,230,0.85)'; g.fillStyle = 'rgba(240,240,230,0.85)'; g.lineWidth = 4; g.font = 'bold 30px sans-serif'; g.fillText('ΔP = P_in − P_out', 30, 60); g.fillText('35,000 ft', 30, 110);
  for (let k = 0; k < 3; k++) { g.beginPath(); g.moveTo(300 + k * 45, 80); g.lineTo(300 + k * 45, 290); g.stroke(); } g.beginPath(); g.arc(345, 250, 6, 0, 7); g.stroke(); g.beginPath(); g.moveTo(250, 180); g.lineTo(290, 180); g.lineTo(282, 172); g.moveTo(290, 180); g.lineTo(282, 188); g.stroke(); g.fillText('?', 420, 160); g.fillText('?', 460, 220); g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 10; g.strokeRect(0, 0, w, h); });
const skyView = () => tex('skyview', 256, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#3d7fd8'); gr.addColorStop(0.55, '#8fc0f0'); gr.addColorStop(0.7, '#e8f0f6'); gr.addColorStop(1, '#ffffff'); g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rng(8);
  for (let i = 0; i < 60; i++) { const x = r() * w, y = h * (0.68 + r() * 0.32); g.fillStyle = `rgba(255,255,255,${0.7 + r() * 0.3})`; g.beginPath(); g.ellipse(x, y, 20 + r() * 40, 8 + r() * 14, 0, 0, 7); g.fill(); } g.fillStyle = 'rgba(255,240,200,0.5)'; g.beginPath(); g.ellipse(w * 0.7, h * 0.2, 30, 30, 0, 0, 7); g.fill(); });
const dial = () => tex('dial', 256, 256, (g, w, h) => { g.fillStyle = '#f4f0e6'; g.beginPath(); g.arc(128, 128, 124, 0, 7); g.fill(); g.strokeStyle = '#222'; g.lineWidth = 8; g.stroke(); g.lineWidth = 4; for (let i = 0; i <= 10; i++) { const a = Math.PI * (0.75 + 1.5 * i / 10); g.beginPath(); g.moveTo(128 + Math.cos(a) * 92, 128 + Math.sin(a) * 92); g.lineTo(128 + Math.cos(a) * 112, 128 + Math.sin(a) * 112); g.stroke(); }
  g.strokeStyle = '#d03a2a'; g.lineWidth = 14; g.beginPath(); g.arc(128, 128, 102, Math.PI * 1.85, Math.PI * 2.25); g.stroke(); g.fillStyle = '#222'; g.font = 'bold 26px sans-serif'; g.textAlign = 'center'; g.fillText('PSI', 128, 190); });
const skin = rep => tex('skin', 512, 512, (g, w, h) => { g.fillStyle = '#cfd4da'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(80,90,100,0.45)'; g.lineWidth = 2; for (let x = 0; x < w; x += 128) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y < h; y += 170) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  g.fillStyle = 'rgba(90,100,110,0.5)'; for (let x = 0; x < w; x += 128) for (let y = 6; y < h; y += 14) g.fillRect(x + 5, y, 3, 3); const r = rng(3); for (let i = 0; i < 300; i++) { g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(r() * w, r() * h, 30, 1); } }, rep);
const posterTex = (kind) => tex('poster' + kind, 256, 360, (g, w, h) => { g.fillStyle = kind ? '#e8d8b0' : '#2b4a6e'; g.fillRect(0, 0, w, h); g.fillStyle = kind ? '#b5262f' : '#f0c040'; g.font = 'bold 40px sans-serif'; g.textAlign = 'center'; g.fillText(kind ? 'SAFETY' : 'JET AGE', w / 2, 60); g.fillText(kind ? 'FIRST' : '1952', w / 2, 330);
  g.fillStyle = kind ? '#2b4a6e' : '#f4f0e6'; g.beginPath(); g.ellipse(w / 2, 190, 100, 16, -0.3, 0, 7); g.fill(); g.beginPath(); g.moveTo(w / 2 - 10, 190); g.lineTo(w / 2 - 60, 270); g.lineTo(w / 2 - 30, 270); g.lineTo(w / 2 + 30, 190); g.lineTo(w / 2 - 30, 110); g.lineTo(w / 2 - 60, 110); g.closePath(); g.fill(); });

// ---------- shared props ----------
export function makeStar(color = '#ffe14a') { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 - Math.PI / 2, r = i % 2 ? 0.42 : 1; i ? s.lineTo(Math.cos(a) * r, Math.sin(a) * r) : s.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
  const m = mesh(new THREE.ShapeGeometry(s), flat(color, { side: THREE.DoubleSide }), false, false); const g = new THREE.Group(); g.add(m); return g; }
export function makeArrow(color = '#ff8a2a', len = 1, rad = 0.07) { const g = new THREE.Group(); const m = toon(color, { emissive: color, ei: 0.5 }); const sh = cyl(rad, rad, len * 0.62, m, 10); sh.position.y = len * 0.31; g.add(sh); const hd = cyl(0, rad * 2.6, len * 0.38, m, 12); hd.position.y = len * 0.81; g.add(hd); return g; } // points +y
export function makeDrill() { const g = new THREE.Group(); const body = toon('#5a6b7a'), dark = toon('#2a2a30'), steel = toon('#d8dde2', { emissive: '#555', ei: 0.2 });
  const b = box(0.12, 0.13, 0.36, body); b.position.z = 0.05; g.add(b); const h = box(0.09, 0.26, 0.1, dark); h.position.set(0, -0.17, 0.12); h.rotation.x = -0.25; g.add(h); const motor = cyl(0.08, 0.08, 0.16, body, 14); motor.rotation.x = Math.PI / 2; motor.position.z = 0.24; g.add(motor);
  const chuck = cyl(0.04, 0.05, 0.08, steel, 12); chuck.rotation.x = Math.PI / 2; chuck.position.z = -0.17; g.add(chuck); const bit = cyl(0.008, 0.008, 0.22, steel, 6); bit.rotation.x = Math.PI / 2; bit.position.z = -0.32; g.add(bit); g.userData.bit = bit; g.userData.chuck = chuck; return g; } // points -z
export function makeHat(color = '#3a3030') { const g = new THREE.Group(); const m = toon(color); const cr = cyl(0.17, 0.2, 0.18, m, 16); cr.position.y = 0.09; g.add(cr); const br = cyl(0.34, 0.34, 0.025, m, 18); g.add(br); const band = cyl(0.2, 0.205, 0.05, toon('#1a1414'), 16); band.position.y = 0.04; g.add(band); return g; }
export function makePaper() { const p = mesh(new THREE.PlaneGeometry(0.32, 0.42), toon('#f6f2e8', { side: THREE.DoubleSide, emissive: '#ffffff', ei: 0.15 })); return p; }
export function makeCloudSea(n, spread, seed, y = 0) { const g = new THREE.Group(); const r = rng(seed); const m = toon('#ffffff', { emissive: '#fff4e6', ei: 0.55 }); const geo = new THREE.SphereGeometry(1, 14, 10);
  const im = new THREE.InstancedMesh(geo, m, n); const M = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), p = new THREE.Vector3();
  for (let i = 0; i < n; i++) { const d = Math.pow(r(), 0.7) * spread, a = r() * Math.PI * 2; const sz = 4 + r() * 9; p.set(Math.cos(a) * d, y + r() * 2.5, Math.sin(a) * d); s.set(sz * 1.6, sz * 0.55, sz * 1.3); M.compose(p, q, s); im.setMatrixAt(i, M); }
  im.receiveShadow = false; im.castShadow = false; g.add(im); return g; }

// ---------- the jet (nose +x), fuselage radius 1.6 ----------
export function makeJet() {
  const g = new THREE.Group(); const silver = toon('#d3d8de', { map: skin([6, 1]) }), white = toon('#f2f2ee'), red = toon('#b5262f'), dark = toon('#1f2838'), win = toon('#2a3c58', { emissive: '#4a6a90', ei: 0.35 });
  const fus = cyl(1.6, 1.6, 22, silver, 32); fus.rotation.z = Math.PI / 2; g.add(fus);
  const nose = mesh(new THREE.SphereGeometry(1.6, 28, 18, 0, Math.PI * 2, 0, Math.PI / 2), silver); nose.rotation.z = -Math.PI / 2; nose.scale.set(1, 2.1, 1); nose.position.x = 11; g.add(nose);
  const tail = cyl(1.6, 0.35, 7, silver, 28); tail.rotation.z = Math.PI / 2; tail.position.set(-14.5, 0.45, 0); g.add(tail);
  const top = cyl(1.62, 1.62, 22, white, 32); top.rotation.z = Math.PI / 2; top.scale.set(1, 1, 1); top.material = white; // upper white crown via clipping box
  const crown = mesh(new THREE.CylinderGeometry(1.615, 1.615, 22, 32, 1, true, -Math.PI / 2.6, Math.PI / 1.3), white); crown.rotation.z = Math.PI / 2; crown.rotation.x = 0; g.add(crown); crown.rotation.set(0, 0, Math.PI / 2); crown.rotateY(0);
  for (const sz of [-1, 1]) { const stripe = box(22, 0.2, 0.02, red); stripe.position.set(0, 0.42, sz * 1.555); stripe.rotation.x = sz * -0.27; g.add(stripe); }
  // cabin windows (both sides); index stored for the hero window
  g.userData.windows = []; for (const sz of [-1, 1]) for (let i = 0; i < 20; i++) { const w = box(0.3, 0.4, 0.06, win, false, false); w.position.set(-9 + i * 0.95, 0.75, sz * 1.44); w.rotation.x = sz * -0.47; g.add(w); if (sz === 1) g.userData.windows.push(w); }
  for (let i = 0; i < 4; i++) { const c = box(0.5, 0.35, 0.05, dark); c.position.set(12.2 + (i % 2) * 0.5, 0.9, (i < 2 ? -1 : 1) * 0.7); c.rotation.y = (i < 2 ? -1 : 1) * 0.9; g.add(c); }
  const wingShape = new THREE.Shape(); wingShape.moveTo(4, 0); wingShape.lineTo(-2.5, 0); wingShape.lineTo(-8, 15); wingShape.lineTo(-5.6, 15); wingShape.closePath();
  for (const sz of [-1, 1]) { const w = prism(wingShape, 0.3, silver); w.rotation.x = Math.PI / 2 * sz; w.position.y = -0.9; if (sz < 0) w.scale.z = 1; g.add(w); w.rotation.set(-Math.PI / 2, 0, 0); w.scale.y = sz; w.position.set(0, -0.9, 0);
    for (const sp of [5, 9.5]) { const x = 2.2 - sp * 0.37; const nac = cyl(0.55, 0.5, 3.4, silver, 18); nac.rotation.z = Math.PI / 2; nac.position.set(x + 0.4, -1.8, sz * sp); g.add(nac); const lip = cyl(0.56, 0.56, 0.2, red, 18); lip.rotation.z = Math.PI / 2; lip.position.set(x + 2.1, -1.8, sz * sp); g.add(lip);
      const intake = mesh(new THREE.CircleGeometry(0.45, 16), dark); intake.rotation.y = Math.PI / 2; intake.position.set(x + 2.21, -1.8, sz * sp); g.add(intake); const py = box(1.6, 0.6, 0.12, silver); py.position.set(x + 0.2, -1.3, sz * sp); g.add(py); } }
  const fin = new THREE.Shape(); fin.moveTo(-11.5, 1.2); fin.lineTo(-16, 1.2); fin.lineTo(-17.2, 6.4); fin.lineTo(-15.2, 6.4); fin.closePath(); const ft = prism(fin, 0.24, red); g.add(ft);
  const stab = new THREE.Shape(); stab.moveTo(-13.6, 0); stab.lineTo(-16.4, 0); stab.lineTo(-17.6, 5); stab.lineTo(-16.4, 5); stab.closePath(); for (const sz of [-1, 1]) { const s = prism(stab, 0.16, silver); s.rotation.set(-Math.PI / 2, 0, 0); s.scale.y = sz; s.position.y = 0.9; g.add(s); }
  // landing gear (shown in the hangar)
  const gear = new THREE.Group(); for (const [x, z] of [[8, 0], [-2, 2.2], [-2, -2.2]]) { const leg = cyl(0.1, 0.1, 1.6, toon('#8a8e94'), 8); leg.position.set(x, -2.2, z); gear.add(leg); for (const dz of [-0.25, 0.25]) { const wh = cyl(0.45, 0.45, 0.3, toon('#222226'), 18); wh.rotation.x = Math.PI / 2; wh.position.set(x, -2.95, z + dz); gear.add(wh); } } g.add(gear); g.userData.gear = gear;
  return g;
}

// ---------- the hero window: bezel + inner / middle (with the bleed hole) / outer panes; faces +z (cabin side) ----------
export function makeWindowAssembly(o = {}) {
  const g = new THREE.Group(); const W = 0.72, H = 0.98, R = 0.3;
  const bez = prism(rrectRing(W + 0.34, H + 0.36, R + 0.16, W, H, R), 0.1, toon(o.bezel || '#ebe4d4')); bez.position.z = 0.02; g.add(bez);
  const shade = box(W + 0.04, 0.12, 0.08, toon('#d9d0bc')); shade.position.set(0, H / 2 - 0.02, -0.02); g.add(shade);
  const pane = (z, col, op, ei) => { const m = toon(col, { transparent: true, opacity: op, depthWrite: false, emissive: col, ei: ei ?? 0.25, side: THREE.DoubleSide }); const p = mesh(new THREE.ShapeGeometry(rrect(W, H, R), 10), m, false, false); p.position.z = z; g.add(p); return p; };
  const inner = pane(-0.03, '#d6ecff', 0.16), middle = pane(-0.09, '#c4e2ff', 0.22), outer = pane(-0.16, '#b6daff', 0.26);
  const hole = new THREE.Group(); const hr = o.holeR || 0.024; const ring = mesh(new THREE.RingGeometry(hr, hr * 1.9, 18), flat('#8aa6c0', { side: THREE.DoubleSide }), false, false); hole.add(ring); const dot = mesh(new THREE.CircleGeometry(hr, 16), flat('#141820', { side: THREE.DoubleSide }), false, false); dot.position.z = 0.001; hole.add(dot);
  hole.position.set(0, -H * 0.3, -0.085); g.add(hole);
  // cracks on the outer pane, revealed with crack(k)
  const cracks = new THREE.Group(); cracks.position.z = -0.155; const cm = flat('#f8fbff'), cm2 = flat('#2a3a50'); const r = rng(17); const segs = [];
  for (let b = 0; b < 7; b++) { let x = 0.08, y = 0.12, a = b / 7 * Math.PI * 2 + r() * 0.4; for (let k = 0; k < 4; k++) { const len = 0.07 + r() * 0.08; const nx = x + Math.cos(a) * len, ny = y + Math.sin(a) * len; if (Math.abs(nx) > W / 2 - 0.04 || Math.abs(ny) > H / 2 - 0.04) break;
    for (const [mm, w, dz] of [[cm2, 0.016, 0], [cm, 0.008, 0.002]]) { const s = mesh(new THREE.PlaneGeometry(len, w), mm, false, false); s.position.set((x + nx) / 2, (y + ny) / 2, dz); s.rotation.z = a; cracks.add(s); segs.push({ s, d: k + b * 0.05 }); } x = nx; y = ny; a += (r() - 0.5) * 0.9; } }
  g.add(cracks); g.userData = { inner, middle, outer, hole, cracks, W, H, crack(k) { segs.forEach(o => o.s.visible = k * 4.5 > o.d); cracks.visible = k > 0; } }; g.userData.crack(0);
  return g;
}

// ---------- seat (faces +z) ----------
function seat(fab) { const g = new THREE.Group(); const f = toon('#ffffff', { map: fab }), metal = toon('#8a8e94'), cloth = toon('#f6f2ea');
  const base = box(0.66, 0.2, 0.62, f); base.position.set(0, 0.55, 0.02); g.add(base); const back = box(0.66, 1.05, 0.2, f); back.position.set(0, 1.12, -0.3); back.rotation.x = -0.12; g.add(back);
  const head = box(0.5, 0.26, 0.04, cloth); head.position.set(0, 1.5, -0.18); head.rotation.x = -0.12; g.add(head);
  for (const sx of [-1, 1]) { const arm = box(0.07, 0.08, 0.55, toon('#6a5040')); arm.position.set(sx * 0.36, 0.82, 0.0); g.add(arm); const leg = box(0.05, 0.45, 0.05, metal); leg.position.set(sx * 0.28, 0.22, 0.2); g.add(leg); const leg2 = leg.clone(); leg2.position.z = -0.25; g.add(leg2); }
  return g; }

// ---------- CABIN (1950s airliner, front = +z) ----------
export function makeCabin() {
  const g = new THREE.Group(); g.position.copy(CABIN); const L = 26, z0 = 7.4, HW = 2.4, zr = 4;
  const floor = mesh(new THREE.PlaneGeometry(HW * 2, L), toon('#ffffff', { map: carpet([3, 14]) })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0, z0 - L / 2); g.add(floor);
  const runner = mesh(new THREE.PlaneGeometry(0.8, L), toon('#4a1a20')); runner.rotation.x = -Math.PI / 2; runner.position.set(0, 0.005, z0 - L / 2); g.add(runner);
  // walls: one panel per row with a window opening (alpha), real bezels, sky planes outside
  const wallTex = canvasTex(256, 320, (c, w, h) => { c.fillStyle = '#e6dcc6'; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(120,100,70,0.25)'; c.fillRect(0, 0, 3, h); c.fillRect(0, h * 0.86, w, 4); c.globalCompositeOperation = 'destination-out'; c.fillStyle = '#000'; c.beginPath(); c.roundRect(w / 2 - 0.36 / 1.6 * w, h * (1 - (1.75 - 0.5 + 0.49) / 2.0), 0.72 / 1.6 * w, 0.98 / 2.0 * h, 46); c.fill(); });
  const wallM = toon('#ffffff', { map: wallTex }); wallM.alphaTest = 0.5; wallM.side = THREE.DoubleSide;
  const rows = 11, pitch = 1.7; g.userData.rows = []; g.userData.windows = [];
  for (let i = -3; i < rows + 3; i++) { const z = zr - 1.2 - i * pitch; if (i >= 0 && i < rows) g.userData.rows.push(z);
  const bezelGeoShape = rrectRing(0.72 + 0.3, 0.98 + 0.32, 0.44, 0.72, 0.98, 0.3);
    for (const sx of [-1, 1]) { const p = mesh(new THREE.PlaneGeometry(pitch, 2.0), wallM); p.position.set(sx * HW, 1.5, z); p.rotation.y = -sx * Math.PI / 2; g.add(p);
      const dado = mesh(new THREE.PlaneGeometry(pitch, 0.5), toon('#8a6a4e', { side: THREE.DoubleSide })); dado.position.set(sx * HW, 0.25, z); dado.rotation.y = -sx * Math.PI / 2; g.add(dado);
      if (!(sx === 1 && i === 1)) { const b = prism(bezelGeoShape, 0.08, toon('#ebe4d4')); b.position.set(sx * (HW - 0.04), 1.75, z); b.rotation.y = -sx * Math.PI / 2; g.add(b); g.userData.windows.push(b); } } }
  // the hero window (right wall, row 1)
  const hero = makeWindowAssembly(); hero.position.set(HW - 0.02, 1.75, g.userData.rows[1]); hero.rotation.y = -Math.PI / 2; g.add(hero); g.userData.hero = hero;
  for (const sx of [-1, 1]) { const sk = mesh(new THREE.PlaneGeometry(L + 8, 7), flat('#ffffff', { map: skyView(), fog: false })); sk.position.set(sx * (HW + 1.6), 2.0, z0 - L / 2); sk.rotation.y = -sx * Math.PI / 2; sk.userData.noInk = true; g.add(sk); }
  // ceiling vault + hat racks + lights
  const ceil = mesh(new THREE.CylinderGeometry(HW, HW, L, 32, 1, true, -Math.PI / 2, Math.PI), toon('#f0e8d8', { side: THREE.DoubleSide })); ceil.rotation.x = -Math.PI / 2; ceil.scale.set(1, 1, 0.42); ceil.position.set(0, 2.5, z0 - L / 2); g.add(ceil);
  const rackM = toon('#9a7a52'), rail = toon('#c8b070', { emissive: '#3a2a10', ei: 0.3 }); const r = rng(5);
  for (const sx of [-1, 1]) { const shelf = box(0.7, 0.06, L - 1, rackM); shelf.position.set(sx * (HW - 0.38), 2.55, z0 - L / 2); g.add(shelf); const lip = cyl(0.025, 0.025, L - 1, rail, 6); lip.rotation.x = Math.PI / 2; lip.position.set(sx * (HW - 0.72), 2.62, z0 - L / 2); g.add(lip);
    const strip = box(0.05, 0.03, L - 1, toon('#fff4d0', { emissive: '#ffe8b0', ei: 1.2 }), false, false); strip.position.set(sx * (HW - 0.7), 2.5, z0 - L / 2); g.add(strip);
    for (let i = 0; i < 17; i++) { const z = z0 - 1 - i * 1.45 - r() * 0.4; const kind = r(); if (kind < 0.4) { const h = makeHat(['#3a3030', '#5a4a3a', '#2a3040'][i % 3]); h.position.set(sx * (HW - 0.4), 2.6, z); g.add(h); } else { const bag = box(0.45, 0.28 + r() * 0.12, 0.6, toon(['#7a4a2a', '#3f5a4a', '#5a3a4a', '#8a6a3a'][i % 4])); bag.position.set(sx * (HW - 0.38), 2.72, z); bag.rotation.y = (r() - 0.5) * 0.4; g.add(bag); } } }
  // seats 2 + 2
  const fabA = fabric('#2f6f78', '#2a6068'), fabB = fabric('#355e86', '#2f5478');
  g.userData.seats = [];
  for (let i = 0; i < rows; i++) for (const x of [-1.55, -0.86, 0.86, 1.55]) { const s = seat(i % 2 ? fabA : fabB); s.position.set(x, 0, g.userData.rows[i] - 0.35); g.add(s); g.userData.seats.push(s); }
  // bulkheads with curtains and a clock
  const curtainTex = canvasTex(256, 256, (c, w, h) => { for (let x = 0; x < w; x++) { const s = 0.5 + 0.5 * Math.sin(x / w * Math.PI * 14); const l = 0.7 + s * 0.3; c.fillStyle = `rgb(${Math.round(140 * l)},${Math.round(36 * l)},${Math.round(44 * l)})`; c.fillRect(x, 0, 1, h); } });
  for (const [z, ry] of [[z0, Math.PI], [z0 - L + 0.2, 0]]) { const bh = box(HW * 2, 3.2, 0.12, toon('#d8ccb4')); bh.position.set(0, 1.6, z); g.add(bh); const cur = mesh(new THREE.PlaneGeometry(1.0, 2.3), toon('#ffffff', { map: curtainTex, side: THREE.DoubleSide })); cur.position.set(0, 1.15, z + (ry ? -0.08 : 0.08)); g.add(cur);
    const clock = cyl(0.22, 0.22, 0.05, toon('#f4f0e6'), 20); clock.rotation.x = Math.PI / 2; clock.position.set(1.2, 2.4, z + (ry ? -0.09 : 0.09)); g.add(clock); }
  const cart = box(0.5, 1.0, 0.8, toon('#b8bcc2')); cart.position.set(-1.7, 0.5, 6.4); g.add(cart); for (let k = 0; k < 3; k++) { const cup = cyl(0.05, 0.04, 0.1, toon('#f4f0e6'), 8); cup.position.set(-1.6 - k * 0.1, 1.05, 6.2 + k * 0.15); g.add(cup); }
  const closet = box(1.0, 2.3, 0.9, toon('#8a6a4e')); closet.position.set(1.85, 1.15, 6.6); g.add(closet);
  // cabin lights
  for (let i = 0; i < 5; i++) { const pl = new THREE.PointLight('#ffd9a0', 2.2, 8, 1.6); pl.position.set(0, 3.0, z0 - 2 - i * 5); g.add(pl); }
  return g;
}

// ---------- HANGAR (1950s) ----------
export function makeHangar() {
  const g = new THREE.Group(); g.position.copy(HANGAR); const W = 56, D = 60, Hh = 17;
  const floor = mesh(new THREE.PlaneGeometry(W, D + 30), toon('#ffffff', { map: concrete([8, 12]) })); floor.rotation.x = -Math.PI / 2; floor.position.z = -D / 2 + 25; g.add(floor);
  const wallM = toon('#ffffff', { map: corrugated([10, 1]), side: THREE.DoubleSide });
  for (const sx of [-1, 1]) { const w = mesh(new THREE.PlaneGeometry(D, Hh), wallM); w.position.set(sx * W / 2, Hh / 2, -D / 2 + 10); w.rotation.y = -sx * Math.PI / 2; g.add(w); }
  // back wall with the big open doors (airfield outside)
  for (const sx of [-1, 1]) { const w = mesh(new THREE.PlaneGeometry(14, Hh), wallM); w.position.set(sx * (W / 2 - 7), Hh / 2, -D + 10); g.add(w); const door = box(4, Hh - 2, 0.4, toon('#6a7a6e')); door.position.set(sx * 15.5, (Hh - 2) / 2, -D + 10.6); g.add(door); }
  const lintel = mesh(new THREE.PlaneGeometry(W, 3), wallM); lintel.position.set(0, Hh - 1.5, -D + 10); g.add(lintel);
  const field = mesh(new THREE.PlaneGeometry(400, 200), toon('#7a9a4e')); field.rotation.x = -Math.PI / 2; field.position.set(0, -0.02, -D - 90); g.add(field);
  const runway = mesh(new THREE.PlaneGeometry(400, 14), toon('#5a5a5e')); runway.rotation.x = -Math.PI / 2; runway.position.set(0, 0, -D - 50); g.add(runway);
  const far = rng(2); for (let i = 0; i < 18; i++) { const t = cyl(0, 3 + far() * 2, 7 + far() * 5, toon('#4a6a3a'), 7); t.position.set(-120 + i * 14 + far() * 5, 4, -D - 140 - far() * 30); g.add(t); }
  const tower = box(5, 12, 5, toon('#d8d0c0')); tower.position.set(40, 6, -D - 70); g.add(tower); const cab = box(7, 3, 7, toon('#4a6070')); cab.position.set(40, 13.5, -D - 70); g.add(cab);
  // roof + trusses + skylights + hanging lamps
  const roof = mesh(new THREE.PlaneGeometry(W, D), toon('#7a7468', { side: THREE.DoubleSide })); roof.rotation.x = Math.PI / 2; roof.position.set(0, Hh, -D / 2 + 10); g.add(roof);
  const steel = toon('#5c6670');
  for (let i = 0; i < 7; i++) { const z = 8 - i * 9; const tb = box(W, 0.5, 0.4, steel); tb.position.set(0, Hh - 1.4, z); g.add(tb); for (let k = -6; k <= 6; k++) { const d = box(0.2, 2.6, 0.2, steel); d.position.set(k * 4, Hh - 0.4, z); d.rotation.z = k % 2 ? 0.6 : -0.6; g.add(d); }
    for (const sx of [-1, 0, 1]) { const cord = cyl(0.03, 0.03, 4, toon('#222'), 4); cord.position.set(sx * 14, Hh - 3.4, z); g.add(cord); const shade = cyl(0.2, 1.0, 0.7, toon('#3f5a4e'), 14); shade.position.set(sx * 14, Hh - 5.6, z); g.add(shade); const bulb = mesh(new THREE.SphereGeometry(0.28, 10, 8), toon('#fff6d8', { emissive: '#fff0c0', ei: 1.5 }), false, false); bulb.position.set(sx * 14, Hh - 6.0, z); g.add(bulb); } }
  for (let i = 0; i < 5; i++) { const sl = box(6, 0.1, 3, toon('#e8f0ff', { emissive: '#d8e8ff', ei: 1.0 }), false, false); sl.position.set((i % 2 ? -1 : 1) * 10, Hh - 0.05, 4 - i * 11); g.add(sl); }
  // the jet on its gear
  const jet = makeJet(); jet.scale.setScalar(1.3); jet.position.set(0, 4.2, -14); jet.rotation.y = -Math.PI / 2 + 0.35; g.add(jet); g.userData.jet = jet;
  // scaffolding + ladder at the nose
  const pipe = toon('#b5262f'), plank = toon('#a8743e'); const sc = new THREE.Group(); for (const x of [0, 2.4]) for (const z of [0, 1.6]) { const p = cyl(0.06, 0.06, 6, pipe, 6); p.position.set(x, 3, z); sc.add(p); } for (const y of [2, 4]) { const pl = box(2.8, 0.12, 1.9, plank); pl.position.set(1.2, y, 0.8); sc.add(pl); } sc.position.set(6, 0, -4); g.add(sc);
  const lad = new THREE.Group(); for (const x of [-0.3, 0.3]) { const r = box(0.08, 5, 0.08, toon('#c8a050')); r.position.set(x, 2.5, 0); lad.add(r); } for (let k = 0; k < 9; k++) { const rg = box(0.6, 0.06, 0.06, toon('#c8a050')); rg.position.y = 0.4 + k * 0.55; lad.add(rg); } lad.position.set(10, 0, -4.5); lad.rotation.x = -0.25; g.add(lad);
  // props: toolboxes, crates, drums, tyres, hose
  const rr = rng(9);
  for (let i = 0; i < 6; i++) { const c = box(1.2 + rr() * 0.6, 1.0 + rr() * 0.6, 1.2, toon('#a07a48')); c.position.set(-20 + rr() * 6, 0.6, -6 - i * 4.5); c.rotation.y = rr() * 0.5; g.add(c); const c2 = box(0.9, 0.8, 0.9, toon('#8a643a')); c2.position.copy(c.position).add(v(0, 1.0, 0)); c2.rotation.y = rr(); g.add(c2); }
  for (let i = 0; i < 5; i++) { const d = cyl(0.45, 0.45, 1.3, toon(['#2f5a8a', '#b5262f', '#3a6a3a'][i % 3]), 14); d.position.set(18 + (i % 3) * 1.0, 0.65, -20 + Math.floor(i / 3) * 1.1); g.add(d); }
  for (let i = 0; i < 3; i++) { const tb = box(1.0, 0.7, 0.5, toon('#c8302a')); tb.position.set(3 + i * 1.4, 0.35, 3); g.add(tb); const hd = box(1.0, 0.12, 0.5, toon('#8a1e1a')); hd.position.set(3 + i * 1.4, 0.76, 3); g.add(hd); }
  for (let i = 0; i < 4; i++) { const t = mesh(new THREE.TorusGeometry(0.55, 0.22, 8, 16), toon('#26262a')); t.rotation.x = Math.PI / 2; t.position.set(20, 0.22 + i * 0.42, -6); g.add(t); }
  for (const [x, z, k] of [[-W / 2 + 0.1, -10, 0], [-W / 2 + 0.1, -22, 1], [W / 2 - 0.1, -12, 1]]) { const p = mesh(new THREE.PlaneGeometry(2.2, 3.1), toon('#ffffff', { map: posterTex(k) })); p.position.set(x, 4, z); p.rotation.y = x < 0 ? Math.PI / 2 : -Math.PI / 2; g.add(p); }
  // Tom's drafting corner (front-left)
  const DC = v(-11, 0, 6); g.userData.desk = DC;
  const leg = toon('#4a3a2a'); const tbl = new THREE.Group(); tbl.position.copy(DC);
  for (const x of [-0.8, 0.8]) for (const z of [-0.5, 0.5]) { const l = box(0.08, 1.3, 0.08, leg); l.position.set(x, 0.65, z); tbl.add(l); }
  const board = box(2.0, 0.06, 1.4, toon('#8a6a48')); board.position.set(0, 1.45, 0); board.rotation.x = 0.45; tbl.add(board); const bp = mesh(new THREE.PlaneGeometry(1.8, 1.2), toon('#ffffff', { map: blueprint(), emissive: '#203a6a', ei: 0.25 })); bp.position.set(0, 1.49, 0.02); bp.rotation.x = 0.45 - Math.PI / 2; tbl.add(bp);
  const ruler = box(1.9, 0.02, 0.06, toon('#e8d8a0')); ruler.position.set(0, 1.52, 0.2); ruler.rotation.x = 0.45; tbl.add(ruler);
  const lampArm = box(0.05, 0.05, 1.0, toon('#2a4a3a')); lampArm.position.set(0.9, 2.2, -0.3); lampArm.rotation.x = 0.6; tbl.add(lampArm); const lampShade = cyl(0.08, 0.25, 0.3, toon('#2f5a4a'), 14); lampShade.position.set(0.9, 2.3, 0.15); tbl.add(lampShade); const lb = mesh(new THREE.SphereGeometry(0.09, 10, 8), toon('#fff6d8', { emissive: '#fff0c0', ei: 2 }), false, false); lb.position.set(0.9, 2.18, 0.15); tbl.add(lb);
  const lampL = new THREE.PointLight('#ffd9a0', 8, 6, 1.5); lampL.position.set(0.9, 2.0, 0.3); tbl.add(lampL);
  const stool = cyl(0.28, 0.28, 0.08, toon('#5a3a22'), 14); stool.position.set(0, 0.85, 1.3); tbl.add(stool); const sp = cyl(0.04, 0.04, 0.85, toon('#333'), 6); sp.position.set(0, 0.42, 1.3); tbl.add(sp);
  g.add(tbl);
  const desk = box(2.2, 0.9, 1.0, toon('#6a4a2e')); desk.position.copy(DC).add(v(-3.2, 0.45, -0.3)); g.add(desk); const typew = box(0.5, 0.2, 0.4, toon('#2a2a2e')); typew.position.copy(DC).add(v(-3.2, 1.0, -0.3)); g.add(typew);
  const mug = cyl(0.08, 0.07, 0.16, toon('#e8e0d0'), 10); mug.position.copy(DC).add(v(-2.5, 0.98, -0.1)); g.add(mug); for (let i = 0; i < 4; i++) { const roll = cyl(0.06, 0.06, 1.0, toon('#e8eef6'), 8); roll.rotation.z = Math.PI / 2; roll.position.copy(DC).add(v(-3.4, 0.96 + 0.0, 0.1 + i * 0.13)); g.add(roll); }
  const fcab = box(0.8, 1.6, 0.7, toon('#5a6a4a')); fcab.position.copy(DC).add(v(-5, 0.8, -0.5)); g.add(fcab); for (let k = 0; k < 3; k++) { const hnd = box(0.2, 0.04, 0.05, toon('#c8c0a0')); hnd.position.copy(DC).add(v(-5, 0.4 + k * 0.5, -0.12)); g.add(hnd); }
  const cbs = new THREE.Group(); const cbm = mesh(new THREE.PlaneGeometry(2.4, 1.6), toon('#ffffff', { map: chalk() })); cbm.position.y = 1.9; cbs.add(cbm); const fr = box(2.55, 1.75, 0.06, toon('#6a4a2e')); fr.position.set(0, 1.9, -0.04); cbs.add(fr); for (const x of [-1.1, 1.1]) { const l = box(0.08, 2.0, 0.08, toon('#6a4a2e')); l.position.set(x, 1.0, -0.05); cbs.add(l); }
  cbs.position.copy(DC).add(v(2.6, 0, -1.4)); cbs.rotation.y = -0.4; g.add(cbs);
  return g;
}

// ---------- LAB (test workshop) ----------
export function makeLab() {
  const g = new THREE.Group(); g.position.copy(LAB); const W = 14, D = 11, Hh = 5.2;
  const floor = mesh(new THREE.PlaneGeometry(W, D), toon('#ffffff', { map: planks([4, 3]) })); floor.rotation.x = -Math.PI / 2; floor.position.z = -D / 2 + 3; g.add(floor);
  const wm = toon('#ffffff', { map: brick([4, 2]), side: THREE.DoubleSide });
  const back = mesh(new THREE.PlaneGeometry(W, Hh), wm); back.position.set(0, Hh / 2, -D + 3); g.add(back);
  for (const sx of [-1, 1]) { const s = mesh(new THREE.PlaneGeometry(D, Hh), wm); s.position.set(sx * W / 2, Hh / 2, -D / 2 + 3); s.rotation.y = -sx * Math.PI / 2; g.add(s); }
  const ceil = mesh(new THREE.PlaneGeometry(W, D), toon('#6a5a48', { side: THREE.DoubleSide })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, Hh, -D / 2 + 3); g.add(ceil);
  for (let i = 0; i < 5; i++) { const b = box(W, 0.3, 0.3, toon('#5a3a22')); b.position.set(0, Hh - 0.15, 2 - i * 2.6); g.add(b); }
  // window in the back wall with a city view
  const winF = prism(rrectRing(2.6, 2.0, 0.05, 2.3, 1.7, 0.02), 0.2, toon('#e8e0d0')); winF.position.set(3.6, 3.0, -D + 3.05); g.add(winF); for (const x of [-0.4, 0.4]) { const mu = box(0.06, 1.7, 0.08, toon('#e8e0d0')); mu.position.set(3.6 + x, 3.0, -D + 3.1); g.add(mu); }
  const city = mesh(new THREE.PlaneGeometry(14, 8), flat('#ffffff', { map: canvasTex(256, 160, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#78aee0'); gr.addColorStop(1, '#f0d8b0'); c.fillStyle = gr; c.fillRect(0, 0, w, h); const r = rng(6); for (let i = 0; i < 18; i++) { const bw = 10 + r() * 20, bh = 30 + r() * 80, x = r() * w; c.fillStyle = `rgb(${140 + r() * 30},${120 + r() * 20},${110 + r() * 20})`; c.fillRect(x, h - bh, bw, bh); } }), fog: false }));
  city.position.set(3.6, 3.0, -D - 2); city.userData.noInk = true; g.add(city);
  const sunL = new THREE.SpotLight('#ffe2b0', 30, 30, 0.5, 0.6, 1.2); sunL.position.set(3.6, 4.5, -D - 1); sunL.target.position.set(0, 0, 0); g.add(sunL, sunL.target);
  // workbench + pegboard + tools
  const bench = box(5.2, 0.12, 1.1, toon('#9a6a3e')); bench.position.set(-3.6, 1.05, -D + 3.7); g.add(bench); for (const x of [-2.4, 2.4]) { const l = box(0.12, 1.0, 1.0, toon('#6a4a2e')); l.position.set(-3.6 + x, 0.5, -D + 3.7); g.add(l); }
  const peg = mesh(new THREE.PlaneGeometry(5, 1.8), toon('#ffffff', { map: canvasTex(256, 96, (c, w, h) => { c.fillStyle = '#c8a878'; c.fillRect(0, 0, w, h); c.fillStyle = '#7a5a3a'; for (let y = 6; y < h; y += 10) for (let x = 6; x < w; x += 10) c.fillRect(x, y, 2, 2); }) })); peg.position.set(-3.6, 2.2, -D + 3.03); g.add(peg);
  const tm = toon('#3a3a42'), th = toon('#b5262f'); for (let i = 0; i < 9; i++) { const t = box(0.06, 0.5 + (i % 3) * 0.15, 0.04, i % 2 ? tm : th); t.position.set(-5.7 + i * 0.5, 2.3, -D + 3.08); t.rotation.z = (i % 3 - 1) * 0.2; g.add(t); }
  const vise = box(0.4, 0.3, 0.3, toon('#2f5a8a')); vise.position.set(-5.6, 1.27, -D + 3.6); g.add(vise);
  for (let i = 0; i < 4; i++) { const j = cyl(0.1, 0.1, 0.25, toon(['#c8a040', '#6a8a4a', '#8a4a3a', '#4a6a8a'][i]), 10); j.position.set(-2.4 + i * 0.3, 1.24, -D + 3.5); g.add(j); }
  // shelves on the right wall
  for (let k = 0; k < 3; k++) { const sh = box(0.5, 0.06, 3, toon('#7a5434')); sh.position.set(W / 2 - 0.3, 1.4 + k * 0.9, -3); g.add(sh); for (let i = 0; i < 5; i++) { const bx = box(0.35, 0.3 + (i % 2) * 0.15, 0.4, toon(['#b08a5a', '#8a9aa0', '#a05a3a'][(i + k) % 3])); bx.position.set(W / 2 - 0.3, 1.6 + k * 0.9 + (i % 2) * 0.07, -4.2 + i * 0.6); g.add(bx); } }
  // chalkboard on the left wall
  const cb = mesh(new THREE.PlaneGeometry(3, 2), toon('#ffffff', { map: chalk() })); cb.position.set(-W / 2 + 0.05, 2.6, -3); cb.rotation.y = Math.PI / 2; g.add(cb); const cbf = box(0.06, 2.15, 3.15, toon('#6a4a2e')); cbf.position.set(-W / 2 + 0.03, 2.6, -3); g.add(cbf);
  // the pressure test rig: steel frame holding a big window assembly, piped to a tank with a gauge
  const rig = new THREE.Group(); rig.position.set(-0.6, 0, -2.6); g.add(rig); g.userData.rig = rig;
  const frameM = toon('#4a5a6a'); const stand = box(2.6, 0.12, 1.2, frameM); stand.position.y = 0.06; rig.add(stand);
  for (const x of [-1.0, 1.0]) { const p = box(0.14, 3.2, 0.14, frameM); p.position.set(x, 1.6, 0); rig.add(p); } const topb = box(2.2, 0.14, 0.14, frameM); topb.position.set(0, 3.2, 0); rig.add(topb);
  const chamber = box(1.86, 2.3, 0.5, toon('#33404c')); chamber.position.set(0, 1.85, -0.58); rig.add(chamber);
  const wa = makeWindowAssembly({ holeR: 0.03 }); wa.scale.setScalar(1.9); wa.position.set(0, 1.85, 0.02); rig.add(wa); rig.userData.win = wa;
  for (const [x, y] of [[-0.85, 0.8], [0.85, 0.8], [-0.85, 2.9], [0.85, 2.9]]) { const b = cyl(0.05, 0.05, 0.08, toon('#c8c8c8'), 8); b.rotation.x = Math.PI / 2; b.position.set(x, y, 0.12); rig.add(b); }
  const tank = cyl(0.6, 0.6, 2.0, toon('#5a7a5a'), 20); tank.rotation.z = Math.PI / 2; tank.position.set(2.4, 0.75, -0.6); rig.add(tank); for (const x of [1.4, 3.4]) { const cap = mesh(new THREE.SphereGeometry(0.6, 16, 10), toon('#5a7a5a')); cap.scale.x = 0.4; cap.position.set(x, 0.75, -0.6); rig.add(cap); }
  const pipeM = toon('#8a6a3a'); const p1 = cyl(0.06, 0.06, 1.0, pipeM, 8); p1.rotation.z = Math.PI / 2; p1.position.set(1.4, 1.2, -0.4); rig.add(p1); const p2 = cyl(0.06, 0.06, 0.6, pipeM, 8); p2.position.set(2.0, 1.25, -0.5); rig.add(p2);
  const gauge = new THREE.Group(); gauge.position.set(2.2, 1.95, -0.3); rig.add(gauge); const gb = cyl(0.42, 0.42, 0.1, toon('#3a3a3a'), 24); gb.rotation.x = Math.PI / 2; gauge.add(gb); const face = mesh(new THREE.CircleGeometry(0.38, 28), toon('#ffffff', { map: dial(), emissive: '#ffffff', ei: 0.2 })); face.position.z = 0.06; gauge.add(face);
  const needle = new THREE.Group(); needle.position.z = 0.08; const nd = box(0.03, 0.3, 0.02, toon('#c0201a')); nd.position.y = 0.13; needle.add(nd); gauge.add(needle); rig.userData.needle = needle; const gst = cyl(0.04, 0.04, 0.8, toon('#3a3a3a'), 6); gst.position.set(0, -0.6, -0.1); gauge.add(gst);
  // drill press in the corner, stool, extinguisher, clock
  const dp = new THREE.Group(); const dpm = toon('#3f5a7a'); const col = cyl(0.08, 0.08, 2.0, toon('#999'), 10); col.position.y = 1.0; dp.add(col); const head = box(0.4, 0.5, 0.7, dpm); head.position.set(0, 1.8, 0.2); dp.add(head); const tb = box(0.5, 0.06, 0.5, dpm); tb.position.set(0, 1.0, 0.35); dp.add(tb); const bs = box(0.6, 0.1, 0.8, dpm); bs.position.y = 0.05; dp.add(bs); dp.position.set(-6, 0, -1); g.add(dp);
  const ext = cyl(0.14, 0.14, 0.7, toon('#c8201a'), 12); ext.position.set(W / 2 - 0.3, 0.35, 1); g.add(ext);
  const clock = cyl(0.3, 0.3, 0.06, toon('#f4f0e6'), 20); clock.rotation.x = Math.PI / 2; clock.position.set(-1.5, 4.3, -D + 3.05); g.add(clock);
  const stool = cyl(0.25, 0.25, 0.08, toon('#7a5a3a'), 12); stool.position.set(-3, 0.8, -4.6); g.add(stool); const sl = cyl(0.04, 0.04, 0.8, toon('#444'), 6); sl.position.set(-3, 0.4, -4.6); g.add(sl);
  for (let i = 0; i < 2; i++) { const cord = cyl(0.02, 0.02, 1.2, toon('#222'), 4); cord.position.set(-2 + i * 4, Hh - 0.6, -2); g.add(cord); const sh = cyl(0.15, 0.6, 0.45, toon('#2f5a4a'), 14); sh.position.set(-2 + i * 4, Hh - 1.3, -2); g.add(sh); const b = mesh(new THREE.SphereGeometry(0.18, 10, 8), toon('#fff6d8', { emissive: '#fff0c0', ei: 1.5 }), false, false); b.position.set(-2 + i * 4, Hh - 1.55, -2); g.add(b); const pl = new THREE.PointLight('#ffd9a0', 14, 10, 1.4); pl.position.set(-2 + i * 4, Hh - 1.8, -2); g.add(pl); }
  return g;
}

// ---------- SKY (cloud sea at altitude) ----------
export function makeSkySet() {
  const g = new THREE.Group(); g.position.copy(SKY);
  g.add(makeCloudSea(420, 420, 7, -14)); const hi = makeCloudSea(60, 300, 9, 30); hi.children[0].material = toon('#ffffff', { emissive: '#ffe8d0', ei: 0.6 }); g.add(hi);
  const jet = makeJet(); jet.userData.gear.visible = false; g.add(jet); g.userData.jet = jet;
  return g;
}

// ---------- SECTION: fuselage cut away at z = 0 around the window (cabin inside, sky outside) ----------
export function makeSection() {
  const g = new THREE.Group(); g.position.copy(SECTION); const C = v(0, 2.4, 0), Ro = 3.05, Ri = 2.6, Dp = 5;
  g.add(makeCloudSea(300, 300, 4, -16));
  const winY = 2.65, wHalf = 0.62; const aw = Math.asin((winY - C.y) / 2.9), da = 0.24;
  const ringArc = (r0, r1, a0, a1) => { const s = new THREE.Shape(); s.absarc(0, 0, r1, a0, a1, false); s.absarc(0, 0, r0, a1, a0, true); s.closePath(); return s; };
  const layers = [[2.92, Ro, toon('#d3d8de', { map: skin([3, 1]) })], [2.7, 2.92, toon('#e8c860')], [Ri, 2.7, toon('#ebe2d0')]];
  for (const [r0, r1, m] of layers) { const a = prism(ringArc(r0, r1, aw + da, aw - da + Math.PI * 2), Dp, m, 48); a.position.set(C.x, C.y, -Dp / 2); g.add(a); // behind the window column the wall is whole
    const b = prism(ringArc(r0, r1, aw - da, aw + da), Dp - wHalf, m, 12); b.position.set(C.x, C.y, -wHalf - (Dp - wHalf) / 2); g.add(b); }
  // frames (ribs) to read as a structure
  for (let k = 1; k < 4; k++) { const rib = prism(ringArc(2.55, 3.08, aw + da, aw - da + Math.PI * 2), 0.12, toon('#9aa2ac'), 48); rib.position.set(C.x, C.y, -k * 1.25); g.add(rib); }
  // floor + carpet + seat
  const fl = box(4.8, 0.2, Dp, toon('#ffffff', { map: carpet([2, 3]) })); fl.position.set(0, 0, -Dp / 2); g.add(fl);
  const st = seat(fabric('#2f6f78', '#2a6068')); st.position.set(1.35, 0.1, -1.6); g.add(st); g.userData.seatPos = v(1.35, 0.1, -1.6);
  const st2 = seat(fabric('#355e86', '#2f5478')); st2.position.set(0.66, 0.1, -1.6); g.add(st2);
  const rack = box(0.8, 0.06, Dp, toon('#9a7a52')); rack.position.set(1.9, 3.75, -Dp / 2); g.add(rack);
  const bag = box(0.5, 0.35, 0.7, toon('#7a4a2a')); bag.position.set(1.9, 3.96, -2.2); g.add(bag);
  // the three panes in section (cabin side to sky side): inner scratch pane, middle pane with the bleed hole, thick outer pane
  const paneM = (c, ei = 0.35) => toon(c, { transparent: true, opacity: 0.55, depthWrite: true, emissive: c, ei });
  const xs = { inner: 2.6, middle: 2.78, outer: 2.98 }; const Hh = 1.05;
  const P = {}; P.inner = box(0.05, Hh * 0.92, wHalf * 2, paneM('#cfe8ff')); P.inner.position.set(xs.inner, winY + 0.03, -wHalf); g.add(P.inner);
  const holeY = winY - 0.3, gapH = 0.07; P.midTop = box(0.06, (winY + Hh / 2) - (holeY + gapH / 2), wHalf * 2, paneM('#b8dcff')); P.midTop.position.set(xs.middle, ((winY + Hh / 2) + (holeY + gapH / 2)) / 2, -wHalf); g.add(P.midTop);
  P.midBot = box(0.06, (holeY - gapH / 2) - (winY - Hh / 2), wHalf * 2, paneM('#b8dcff')); P.midBot.position.set(xs.middle, ((holeY - gapH / 2) + (winY - Hh / 2)) / 2, -wHalf); g.add(P.midBot);
  P.outer = box(0.11, Hh * 1.06, wHalf * 2, paneM('#a8d4ff')); P.outer.position.set(xs.outer, winY, -wHalf); g.add(P.outer);
  const seal = toon('#2a2a30'); for (const y of [winY + Hh / 2 + 0.04, winY - Hh / 2 - 0.04]) { const s = box(0.5, 0.06, wHalf * 2, seal); s.position.set(2.8, y, -wHalf); g.add(s); }
  g.userData = { ...g.userData, P, xs, winY, holeY, Hh, C };
  // air particles
  const pm = toon('#7fd0ff', { emissive: '#bfeaff', ei: 0.9 }); const parts = []; for (let i = 0; i < 40; i++) { const p = mesh(new THREE.SphereGeometry(0.03, 8, 6), pm, false, false); g.add(p); parts.push(p); } g.userData.parts = parts;
  // pressure arrows
  const arrows = []; for (let i = 0; i < 4; i++) { const a = makeArrow('#ff7a2a', 0.55, 0.035); a.rotation.z = -Math.PI / 2; a.position.set(2.82, winY - 0.36 + i * 0.24, 0.05); g.add(a); arrows.push(a); } g.userData.arrows = arrows;
  const greens = []; for (let i = 0; i < 2; i++) for (const sx of [-1, 1]) { const a = makeArrow('#4ad06a', 0.3, 0.025); a.rotation.z = sx * Math.PI / 2; a.position.set(xs.inner - sx * 0.36, winY - 0.15 + i * 0.3, 0.05); g.add(a); greens.push(a); } g.userData.greens = greens;
  return g;
}
