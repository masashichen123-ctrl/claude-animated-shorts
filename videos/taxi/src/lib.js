import * as THREE from 'three';
import { toon, flat, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';

const v = (x, y, z) => new THREE.Vector3(x, y, z);

// ---------- geometry helpers ----------
// prism from a shape (ExtrudeGeometry's caps are unreliable here, so caps are ShapeGeometry)
export function prism(shape, depth, mat, seg = 8) {
  const g = new THREE.Group(); const side = new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: false, curveSegments: seg }); side.translate(0, 0, -depth / 2);
  g.add(mesh(side, mat)); for (const z of [depth / 2, -depth / 2]) { const c = new THREE.ShapeGeometry(shape, seg); c.translate(0, 0, z); if (z < 0) { const ix = c.index.array; for (let i = 0; i < ix.length; i += 3) { const t = ix[i + 1]; ix[i + 1] = ix[i + 2]; ix[i + 2] = t; } const nr = c.attributes.normal; for (let i = 0; i < nr.count; i++) nr.setZ(i, -nr.getZ(i)); } g.add(mesh(c, mat)); } return g;
}
export function rrect(w, h, r, cx = 0, cy = 0, path = new THREE.Shape(), cw = false) {
  const x0 = cx - w / 2, y0 = cy - h / 2; r = Math.min(r, w / 2, h / 2);
  if (!cw) { path.moveTo(x0 + r, y0); path.lineTo(x0 + w - r, y0); path.quadraticCurveTo(x0 + w, y0, x0 + w, y0 + r); path.lineTo(x0 + w, y0 + h - r); path.quadraticCurveTo(x0 + w, y0 + h, x0 + w - r, y0 + h); path.lineTo(x0 + r, y0 + h); path.quadraticCurveTo(x0, y0 + h, x0, y0 + h - r); path.lineTo(x0, y0 + r); path.quadraticCurveTo(x0, y0, x0 + r, y0); }
  else { path.moveTo(x0 + r, y0); path.quadraticCurveTo(x0, y0, x0, y0 + r); path.lineTo(x0, y0 + h - r); path.quadraticCurveTo(x0, y0 + h, x0 + r, y0 + h); path.lineTo(x0 + w - r, y0 + h); path.quadraticCurveTo(x0 + w, y0 + h, x0 + w, y0 + h - r); path.lineTo(x0 + w, y0 + r); path.quadraticCurveTo(x0 + w, y0, x0 + w - r, y0); path.lineTo(x0 + r, y0); }
  return path;
}
export function rrectRing(w, h, r, w2, h2, r2) { const s = rrect(w, h, r); s.holes.push(rrect(w2, h2, r2, 0, 0, new THREE.Path(), true)); return s; }
const box = (w, h, d, m, cast = true, recv = true) => mesh(new THREE.BoxGeometry(w, h, d), m, cast, recv);
const cyl = (r1, r2, h, m, seg = 16) => mesh(new THREE.CylinderGeometry(r1, r2, h, seg), m);
const at = (o, x, y, z, ry = 0) => { o.position.set(x, y, z); o.rotation.y = ry; return o; };
const TX = {};
export function tex(name, w, h, draw, rep) { const k = name + (rep ? rep.join('x') : ''); if (!TX[k]) { TX[k] = canvasTex(w, h, draw, rep ? { repeat: rep } : {}); TX[k].name = name; } return TX[k]; }
const brick = rep => tex('brick', 512, 512, (g, w, h) => { const r = rng(21); g.fillStyle = '#d8cbb5'; g.fillRect(0, 0, w, h); const bw = 64, bh = 28; for (let y = 0; y < h; y += bh) for (let x = -bw; x < w; x += bw) { const ox = (y / bh % 2) * bw / 2; const l = 0.8 + r() * 0.3; g.fillStyle = `rgb(${Math.round(160 * l)},${Math.round(76 * l)},${Math.round(56 * l)})`; g.fillRect(x + ox + 2, y + 2, bw - 4, bh - 4); g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(x + ox + 2, y + bh - 6, bw - 4, 4); } }, rep);
const planks = rep => tex('planks', 512, 512, (g, w, h) => { const r = rng(31); const pw = 64; for (let x = 0; x < w; x += pw) { const l = 0.8 + r() * 0.25; g.fillStyle = `rgb(${Math.round(150 * l)},${Math.round(98 * l)},${Math.round(58 * l)})`; g.fillRect(x, 0, pw, h); g.strokeStyle = 'rgba(70,40,20,0.35)'; for (let k = 0; k < 6; k++) { g.beginPath(); const y = r() * h; g.moveTo(x + 4, y); g.bezierCurveTo(x + 20, y + 30, x + 40, y - 30, x + pw - 4, y + 10); g.stroke(); }
  g.fillStyle = 'rgba(40,20,10,0.6)'; g.fillRect(x, 0, 3, h); const cut = r() * h; g.fillRect(x, cut, pw, 3); } }, rep);

export function makeStar(color = '#ffe14a') { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 - Math.PI / 2, r = i % 2 ? 0.42 : 1; i ? s.lineTo(Math.cos(a) * r, Math.sin(a) * r) : s.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
  const m = mesh(new THREE.ShapeGeometry(s), flat(color, { side: THREE.DoubleSide }), false, false); const g = new THREE.Group(); g.add(m); return g; }
export function makeArrow(color = '#ff8a2a', len = 1, rad = 0.07) { const g = new THREE.Group(); const m = toon(color, { emissive: color, ei: 0.5 }); const sh = cyl(rad, rad, len * 0.62, m, 10); sh.position.y = len * 0.31; g.add(sh); const hd = cyl(0, rad * 2.6, len * 0.38, m, 12); hd.position.y = len * 0.81; g.add(hd); return g; } // points +y

export function signTex(text, bg, fg, w = 512, h = 128, font = 64, serif = true) { return tex('sign' + text + bg + fg + w, w, h, (g) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = fg; g.lineWidth = Math.max(4, h / 16); g.strokeRect(h / 16, h / 16, w - h / 8, h - h / 8); g.fillStyle = fg; g.font = `bold ${font}px ${serif ? 'Georgia, serif' : 'Nunito, sans-serif'}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, w / 2, h / 2 + 4); }); }
const asphalt = rep => tex('asph', 256, 256, (g, w, h) => { g.fillStyle = '#4a4a4e'; g.fillRect(0, 0, w, h); const r = rng(41); for (let i = 0; i < 6000; i++) { const l = 55 + r() * 45; g.fillStyle = `rgba(${l},${l},${l + 4},0.5)`; g.fillRect(r() * w, r() * h, 2, 2); } }, rep);
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
const rbox = (w, h, d, r, m, cast = true, recv = true) => mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2, h / 2, d / 2)), m, cast, recv);
export { box, cyl, rbox, v, planks, brick, lawn, walkTex, roadTex, siding, shingle, winTex, textTex, stopTex, asphalt };

export function cloud(r, m, s = 4) { const g = new THREE.Group(); const n = 5 + Math.floor(r() * 4); for (let i = 0; i < n; i++) { const b = mesh(new THREE.SphereGeometry(1, 14, 10), m, false, false); const k = (0.5 + r() * 0.6) * s; b.scale.set(k * 1.3, k * 0.8, k); b.position.set((i - n / 2) * s * 0.7 + r() * s * 0.3, r() * s * 0.4, r() * s * 0.6); g.add(b); } return g; }
export function makeBackpack(col = '#3a7a5a') { const g = new THREE.Group(); const b = rbox(0.5, 0.65, 0.28, 0.1, toon(col)); g.add(b); const p = rbox(0.38, 0.28, 0.1, 0.05, toon(col)); p.position.set(0, -0.12, 0.16); g.add(p); const z = box(0.3, 0.02, 0.02, toon('#d8d8d0')); z.position.set(0, 0.0, 0.215); g.add(z); return g; }
export function makeHeart() { const s = new THREE.Shape(); s.moveTo(0, -0.9); s.bezierCurveTo(-1.6, 0.1, -0.8, 1.2, 0, 0.45); s.bezierCurveTo(0.8, 1.2, 1.6, 0.1, 0, -0.9); const g = new THREE.Group(); g.add(prism(s, 0.4, toon('#e8304a', { emissive: '#e8304a', ei: 0.35 }), 16)); return g; }
export function makeZ() { const s = new THREE.Shape(); s.moveTo(-0.5, 0.5); s.lineTo(0.5, 0.5); s.lineTo(0.5, 0.32); s.lineTo(-0.18, -0.32); s.lineTo(0.5, -0.32); s.lineTo(0.5, -0.5); s.lineTo(-0.5, -0.5); s.lineTo(-0.5, -0.32); s.lineTo(0.18, 0.32); s.lineTo(-0.5, 0.32); s.lineTo(-0.5, 0.5);
  const g = new THREE.Group(); const m = mesh(new THREE.ShapeGeometry(s), flat('#ffffff', { side: THREE.DoubleSide, transparent: true }), false, false); g.add(m); return g; }
export function makeBubble() { const g = new THREE.Group(); const m = toon('#ffffff', { emissive: '#ffffff', ei: 0.4 }); const b = rbox(1.8, 1.2, 0.1, 0.5, m, false, false); g.add(b); for (const [x, y, r] of [[-0.6, -0.8, 0.14], [-0.85, -1.05, 0.08]]) { const c = mesh(new THREE.SphereGeometry(r, 12, 10), m, false, false); c.position.set(x, y, 0); g.add(c); }
  return g; }

// ======================= SCHOOL BUS SHORT =======================
export const STREET = new THREE.Vector3(0, 0, 0), ROOM = new THREE.Vector3(600, 0, 0);
export const BUSY = '#f6b400'; // national school bus glossy yellow (yellow-orange)

// ---------- textures ----------
const lawn = rep => tex('lawn', 512, 512, (g, w, h) => { const r = rng(7); g.fillStyle = '#eef2f4'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 70; i++) { const x = r() * w, y = r() * h, rr = 14 + r() * 46; const gr = g.createRadialGradient(x, y, 0, x, y, rr); gr.addColorStop(0, 'rgba(120,138,92,0.85)'); gr.addColorStop(0.6, 'rgba(140,150,110,0.45)'); gr.addColorStop(1, 'rgba(238,242,244,0)'); g.fillStyle = gr; g.beginPath(); g.arc(x, y, rr, 0, 7); g.fill(); }
  for (let i = 0; i < 3000; i++) { const l = 220 + r() * 35; g.fillStyle = `rgba(${l},${l},${l + 6},0.5)`; g.fillRect(r() * w, r() * h, 2, 2); } }, rep);
const walkTex = rep => tex('walk', 256, 256, (g, w, h) => { const r = rng(17); g.fillStyle = '#cfcbc4'; g.fillRect(0, 0, w, h); for (let i = 0; i < 2500; i++) { const l = 170 + r() * 50; g.fillStyle = `rgba(${l},${l - 4},${l - 10},0.5)`; g.fillRect(r() * w, r() * h, 2, 2); }
  g.fillStyle = 'rgba(90,84,76,0.55)'; g.fillRect(0, 0, w, 3); g.fillRect(0, 0, 3, h); g.fillStyle = 'rgba(255,255,255,0.7)'; for (let i = 0; i < 40; i++) { g.beginPath(); g.ellipse(r() * w, r() * h, 6 + r() * 14, 3 + r() * 6, r() * 3, 0, 7); g.fill(); } }, rep);
const roadTex = rep => tex('road', 512, 512, (g, w, h) => { const r = rng(41); g.fillStyle = '#56565c'; g.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { const l = 60 + r() * 50; g.fillStyle = `rgba(${l},${l},${l + 6},0.55)`; g.fillRect(r() * w, r() * h, 2, 2); }
  g.strokeStyle = 'rgba(30,30,34,0.5)'; g.lineWidth = 2; for (let i = 0; i < 6; i++) { g.beginPath(); let x = r() * w, y = r() * h; g.moveTo(x, y); for (let k = 0; k < 6; k++) { x += (r() - 0.5) * 60; y += (r() - 0.3) * 50; g.lineTo(x, y); } g.stroke(); } }, rep);
const siding = (c, rep) => tex('side' + c, 256, 256, (g, w, h) => { const C = new THREE.Color(c); g.fillStyle = c; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 16) { g.fillStyle = `rgba(0,0,0,0.16)`; g.fillRect(0, y + 13, w, 3); g.fillStyle = 'rgba(255,255,255,0.18)'; g.fillRect(0, y, w, 2); } }, rep);
const shingle = (c, rep) => tex('shin' + c, 256, 256, (g, w, h) => { const r = rng(3); g.fillStyle = c; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 20) for (let x = -(y / 20 % 2) * 16; x < w; x += 32) { const l = 0.85 + r() * 0.3; g.fillStyle = `rgba(0,0,0,${0.25 * (1 - l + 0.3)})`; g.fillRect(x, y + 16, 30, 4); g.fillStyle = 'rgba(0,0,0,0.25)'; g.fillRect(x, y, 2, 20); } }, rep);
const winTex = (lit) => tex('win' + lit, 128, 160, (g, w, h) => { g.fillStyle = '#f4f0e6'; g.fillRect(0, 0, w, h); const gr = g.createLinearGradient(0, 0, 0, h); if (lit) { gr.addColorStop(0, '#ffd890'); gr.addColorStop(1, '#ffb050'); } else { gr.addColorStop(0, '#5a7a98'); gr.addColorStop(1, '#2c3e52'); }
  g.fillStyle = gr; g.fillRect(10, 10, w - 20, h - 20); g.fillStyle = '#f4f0e6'; g.fillRect(w / 2 - 4, 10, 8, h - 20); g.fillRect(10, h / 2 - 4, w - 20, 8); if (lit) { g.fillStyle = 'rgba(200,90,60,0.55)'; g.fillRect(10, 10, 26, h - 20); g.fillRect(w - 36, 10, 26, h - 20); } }, null);
const textTex = (txt, fg, bg, w, h, font, k = '') => tex('ttxt' + txt + fg + bg + k, w, h, (g) => { if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); } else g.clearRect(0, 0, w, h);
  g.font = `900 ${font}px Nunito, sans-serif`; { const mw = g.measureText(txt).width; if (mw > w * 0.88) { font = Math.floor(font * w * 0.88 / mw); g.font = `900 ${font}px Nunito, sans-serif`; } } g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = fg; g.fillText(txt, w / 2, h / 2 + 2); });
const treadTex = () => tex('ttread', 256, 64, (g, w, h) => { g.fillStyle = '#26262a'; g.fillRect(0, 0, w, h); g.fillStyle = '#121214'; for (let x = 0; x < w; x += 16) { g.fillRect(x, 0, 6, h * 0.42); g.fillRect(x + 8, h * 0.58, 6, h * 0.42); } g.fillRect(0, h * 0.47, w, 3); }, [6, 1]);
const stopTex = () => tex('stop8', 256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.translate(w / 2, h / 2); g.beginPath(); for (let i = 0; i < 8; i++) { const a = (i + 0.5) / 8 * Math.PI * 2; g.lineTo(Math.cos(a) * 124, Math.sin(a) * 124); } g.closePath(); g.fillStyle = '#ffffff'; g.fill();
  g.beginPath(); for (let i = 0; i < 8; i++) { const a = (i + 0.5) / 8 * Math.PI * 2; g.lineTo(Math.cos(a) * 112, Math.sin(a) * 112); } g.closePath(); g.fillStyle = '#d81e1e'; g.fill(); g.fillStyle = '#ffffff'; g.font = '900 78px Nunito, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('STOP', 0, 4); });
const busStopTex = () => tex('busstop', 256, 320, (g, w, h) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.strokeStyle = '#1e5a2a'; g.lineWidth = 10; g.strokeRect(8, 8, w - 16, h - 16);
  g.fillStyle = '#1e5a2a'; g.font = '900 52px Nunito, sans-serif'; g.textAlign = 'center'; g.fillText('SCHOOL', w / 2, 70); g.fillText('BUS STOP', w / 2, 125);
  g.fillStyle = BUSY; g.beginPath(); g.roundRect(40, 160, 176, 90, 14); g.fill(); g.strokeStyle = '#1a1a1a'; g.lineWidth = 5; g.stroke(); g.fillStyle = '#2c3e52'; for (let i = 0; i < 4; i++) g.fillRect(52 + i * 40, 174, 30, 30); g.fillStyle = '#1a1a1a'; g.beginPath(); g.arc(80, 256, 16, 0, 7); g.arc(178, 256, 16, 0, 7); g.fill(); });

// ---------- wheels ----------
const WM = {};
export function wheelMats() { return (WM.t ||= { tyre: toon('#ffffff', { map: treadTex() }), dark: toon('#1c1c20'), rim: toon('#e8eaee', { emissive: '#7a8088', ei: 0.35 }), red: toon('#c81e1e') }); }
export function makeWheel2(R = 0.5, W = 0.36, rimCol = null) { const m = wheelMats(); const w = new THREE.Group(); const spin = new THREE.Group(); w.add(spin);
  const t = cyl(R, R, W, m.tyre, 28); t.rotation.z = Math.PI / 2; spin.add(t);
  for (const s of [-1, 1]) { const sw = mesh(new THREE.TorusGeometry(R - 0.05, 0.06, 8, 28), m.dark); sw.rotation.y = Math.PI / 2; sw.position.x = s * W / 2; spin.add(sw); }
  const rim = cyl(R * 0.56, R * 0.56, W + 0.03, rimCol ? toon(rimCol) : m.rim, 24); rim.rotation.z = Math.PI / 2; spin.add(rim);
  const hub = cyl(R * 0.2, R * 0.24, W + 0.12, m.dark, 12); hub.rotation.z = Math.PI / 2; spin.add(hub);
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; for (const s of [-1, 1]) { const n = box(0.02, 0.06, 0.06, m.dark); n.position.set(s * (W / 2 + 0.02), Math.sin(a) * R * 0.38, Math.cos(a) * R * 0.38); spin.add(n); } }
  return { w, spin, R }; }
export function rollWheels(o, dist) { o.userData.wheels.forEach(({ spin, R }) => { spin.rotation.x = dist / R; }); }

// ---------- school bus: front = +z, ground y = 0, z -5.7 .. 5.5, width 2.6 ----------
export function makeBus() { const g = new THREE.Group(); const W = 2.6, hw = W / 2;
  const Y = toon(BUSY, { emissive: BUSY, ei: 0.12 }), BK = toon('#141416'), glass = toon('#2c4058', { emissive: '#3a5a78', ei: 0.3 }), chrome = toon('#e4e8ee', { emissive: '#7a8088', ei: 0.35 }), white = toon('#f6f4ee', { emissive: '#ffffff', ei: 0.15 });
  const head = toon('#fffbe8', { emissive: '#fff4c8', ei: 1.2 }), redL = toon('#ff2a1a', { emissive: '#ff1a10', ei: 0.4 }), ambL = toon('#ffb020', { emissive: '#ff9a10', ei: 0.4 });
  const add = (o, x, y, z, p = g) => { o.position.set(x, y, z); p.add(o); return o; };
  add(rbox(W, 2.55, 9.0, 0.22, Y), 0, 2.05, -1.2);              // body z -5.7..3.3
  add(rbox(W - 0.04, 0.12, 8.9, 0.05, white), 0, 3.32, -1.2);   // roof cap
  add(rbox(2.2, 1.15, 2.2, 0.18, Y), 0, 1.38, 4.25);             // hood
  add(box(1.6, 0.75, 0.08, BK), 0, 1.25, 5.36);                  // grille
  for (let i = 0; i < 6; i++) add(box(1.5, 0.04, 0.1, chrome), 0, 0.98 + i * 0.11, 5.38);
  add(rbox(2.5, 0.32, 0.3, 0.08, BK), 0, 0.72, 5.45);            // bumper
  add(rbox(2.66, 0.32, 0.3, 0.08, BK), 0, 0.88, -5.78);          // rear bumper
  for (const s of [-1, 1]) { const hl = cyl(0.17, 0.17, 0.06, head, 16); hl.rotation.x = Math.PI / 2; add(hl, s * 0.82, 1.32, 5.36); const rg = mesh(new THREE.TorusGeometry(0.18, 0.035, 6, 16), chrome); add(rg, s * 0.82, 1.32, 5.38); }
  // windshield + side windows
  add(box(2.36, 1.05, 0.06, glass), 0, 2.48, 3.33); add(box(0.08, 1.1, 0.08, BK), 0, 2.48, 3.37);
  for (const s of [-1, 1]) { for (let k = 0; k < 9; k++) { const z = -5.0 + k * 0.92; if (s < 0 && k === 8) continue; add(box(0.05, 0.82, 0.74, glass), s * (hw + 0.005), 2.52, z); }
    const rail = (h, y, z0, z1) => add(box(0.06, h, z1 - z0, BK), s * (hw + 0.01), y, (z0 + z1) / 2);
    for (const [h, y] of [[0.1, 2.06], [0.09, 1.05], [0.09, 1.55]]) { if (s < 0) { rail(h, y, -5.6, 1.78); rail(h, y, 3.12, 3.25); } else rail(h, y, -5.6, 3.25); } // sill + rub rails (split around the door)
    add(box(0.06, 0.08, 8.9, BK), s * (hw + 0.01), 3.0, -1.2); }
  // side lettering under the windows
  if (false) for (const s of [-1, 1]) { const p = mesh(new THREE.PlaneGeometry(3.2, 0.36), toon('#ffffff', { map: textTex('MAPLE SCHOOLS', '#141416', BUSY, 1024, 115, 92) }), false, false); p.rotation.y = s * Math.PI / 2; add(p, s * (hw + 0.04), 1.8, 0.2); }
  // SCHOOL BUS boards front + rear
  const sb = () => { const p = mesh(new THREE.PlaneGeometry(1.56, 0.34), toon('#ffffff', { map: textTex('SCHOOL BUS', '#141416', BUSY, 1024, 224, 168), emissive: '#ffffff', ei: 0.1 }), false, false); return p; };
  add(rbox(2.56, 0.5, 0.12, 0.05, Y), 0, 3.12, 3.36); add(sb(), 0, 3.12, 3.43);
  add(rbox(2.56, 0.5, 0.12, 0.05, Y), 0, 3.12, -5.74); const rb = add(sb(), 0, 3.12, -5.81); rb.rotation.y = Math.PI;
  // 8-way warning lights (front + rear corners)
  const lights = []; for (const z of [3.38, -5.76]) for (const s of [-1, 1]) for (const [dx, m] of [[1.12, redL], [0.9, ambL]]) { const L = cyl(0.1, 0.1, 0.08, m.clone(), 14); L.rotation.x = Math.PI / 2; add(L, s * dx, 3.12, z + Math.sign(z) * 0.05); lights.push({ L, red: m === redL }); }
  // rear: emergency door + tail lights
  add(box(1.0, 2.1, 0.05, Y), 0, 1.95, -5.73); add(box(0.8, 0.8, 0.06, glass), 0, 2.45, -5.76); add(box(0.9, 0.05, 0.07, BK), 0, 1.7, -5.76);
  for (const s of [-1, 1]) { const t = cyl(0.13, 0.13, 0.06, redL, 14); t.rotation.x = Math.PI / 2; add(t, s * 1.0, 1.25, -5.74); }
  // door on the right (local -x): framed doorway with stairwell, rails, interior light; two framed glass leaves that swing out
  { const X = -hw, Z0 = 1.85, Z1 = 3.05, ZC = (Z0 + Z1) / 2, DW = Z1 - Z0; const inner = toon('#3a3d46', { emissive: '#2a2c34', ei: 0.4 }), tread = toon('#232428'), nose = toon('#ffd23a', { emissive: '#ffc020', ei: 0.5 }), seat = toon('#2f6a52'), lamp = toon('#fff4d0', { emissive: '#fff0c0', ei: 1.4 });
    add(box(0.02, 2.5, DW, inner), X - 0.012, 1.55, ZC);                                   // dark interior seen through the opening
    add(box(0.03, 0.06, DW - 0.2, lamp), X - 0.03, 2.66, ZC);                              // ceiling light
    add(rbox(0.03, 0.75, 0.42, 0.06, seat), X - 0.03, 1.85, Z0 + 0.3);                     // first seat back
    add(box(0.03, 0.06, DW, chrome), X - 0.03, 1.32, ZC);                                  // floor edge
    add(box(0.34, 0.07, DW, tread), X - 0.17, 0.5, ZC); add(box(0.3, 0.36, DW, BK), X - 0.15, 0.28, ZC); add(box(0.05, 0.075, DW, nose), X - 0.33, 0.5, ZC); // bottom step
    add(box(0.18, 0.07, DW, tread), X - 0.09, 0.92, ZC); add(box(0.03, 0.4, DW, tread), X - 0.025, 0.72, ZC); add(box(0.05, 0.075, DW, nose), X - 0.17, 0.92, ZC); // middle step
    for (const z of [Z0 + 0.07, Z1 - 0.07]) { const pole = cyl(0.025, 0.025, 1.8, chrome, 8); add(pole, X - 0.1, 1.45, z); const cap = mesh(new THREE.SphereGeometry(0.035, 8, 6), chrome); add(cap, X - 0.1, 2.36, z); }
    add(box(0.08, 0.1, DW + 0.2, BK), X - 0.03, 2.84, ZC); for (const z of [Z0 - 0.06, Z1 + 0.06]) add(box(0.08, 2.5, 0.08, BK), X - 0.03, 1.6, z); // door frame
    var door = []; for (const [zp, d] of [[Z1, -1], [Z0, 1]]) { const piv = new THREE.Group(); add(piv, X - 0.06, 0, zp); const LW = DW / 2;
      for (const zz of [0.03, LW - 0.03]) { const b = box(0.05, 2.32, 0.06, BK); b.position.set(0, 1.62, d * zz); piv.add(b); }
      for (const y of [0.48, 1.33, 2.76]) { const b = box(0.05, 0.07, LW, BK); b.position.set(0, y, d * LW / 2); piv.add(b); }
      for (const [y0, y1] of [[0.52, 1.29], [1.37, 2.72]]) { const pn = box(0.03, y1 - y0, LW - 0.08, glass); pn.position.set(0, (y0 + y1) / 2, d * LW / 2); piv.add(pn); }
      const seal = box(0.06, 2.3, 0.03, toon('#0a0a0c')); seal.position.set(0, 1.62, d * LW); piv.add(seal); piv.userData.d = d; door.push(piv); } }
  // stop arm on the driver side (local +x), swings out
  const arm = new THREE.Group(); add(arm, hw + 0.05, 2.25, 2.6); const oct = mesh(new THREE.PlaneGeometry(0.8, 0.8), toon('#ffffff', { map: stopTex(), transparent: true, emissive: '#ffffff', ei: 0.1 }), false, false); oct.position.set(0, 0, -0.45); oct.rotation.y = Math.PI / 2; arm.add(oct);
  const oct2 = oct.clone(); oct2.rotation.y = -Math.PI / 2; oct2.position.x = -0.01; arm.add(oct2); const armL = []; for (const dy of [0.3, -0.3]) { const l = cyl(0.06, 0.06, 0.05, redL.clone(), 10); l.rotation.z = Math.PI / 2; l.position.set(0.04, dy, -0.45); arm.add(l); armL.push(l); }
  // mirrors
  for (const s of [-1, 1]) { const a = cyl(0.025, 0.025, 0.9, BK, 6); a.rotation.z = s * 1.0; add(a, s * 1.45, 2.3, 3.3); const mr = rbox(0.22, 0.4, 0.08, 0.04, BK); add(mr, s * 1.82, 2.55, 3.3); const cm = mesh(new THREE.SphereGeometry(0.15, 12, 8), BK); cm.scale.set(1, 1, 0.6); add(cm, s * 1.05, 1.95, 5.3); }
  // wheels
  const wheels = []; for (const [z, dual] of [[4.0, 0], [-3.1, 1]]) for (const s of [-1, 1]) { const w = makeWheel2(0.55, dual ? 0.5 : 0.36); w.w.position.set(s * (hw - 0.12), 0.55, z); g.add(w.w); wheels.push(w); }
  for (const z of [4.0, -3.1]) { const arch = mesh(new THREE.CylinderGeometry(0.68, 0.68, W + 0.02, 20, 1, true, -Math.PI / 2, Math.PI), BK); arch.rotation.z = Math.PI / 2; arch.rotation.y = 0; add(arch, 0, 0.6, z); }
  g.userData = { wheels, lights, door, arm, armL, body: Y, head };
  return g; }
export function busLights(b, f, on, kind = 'red') { b.userData.lights.forEach(({ L, red }, i) => { const ph = Math.floor(f / 6) % 2; const lit = on && (red === (kind === 'red')) && ((i % 2) === ph); L.material.emissiveIntensity = lit ? 2.2 : 0.35; });
  b.userData.armL.forEach((l, i) => l.material.emissiveIntensity = on && kind === 'red' && (Math.floor(f / 6) + i) % 2 ? 2.2 : 0.3); }
export function busDoor(b, k) { b.userData.door.forEach(p => p.rotation.y = -p.userData.d * k * 1.45); }
export function busArm(b, k) { b.userData.arm.rotation.y = -k * Math.PI / 2; }

// ---------- car: front = +z, scaled for the big-headed cast ----------
const CM = {};
export function makeCar(col = '#9aa0a8', open = false) { const g = new THREE.Group(); const S = 1.25;
  const body = toon(col, { emissive: col, ei: 0.06 }), BK = toon('#18181c'), glass = open ? toon('#9cc8e8', { emissive: '#bfe0f4', ei: 0.4, transparent: true, opacity: 0.18, depthWrite: false }) : toon('#2c4058', { emissive: '#3a5a78', ei: 0.3 });
  const head = toon('#fffbe8', { emissive: '#fff4c8', ei: 1.2 }), tail = toon('#ff2a1a', { emissive: '#ff1a10', ei: 0.6 }), chrome = toon('#e4e8ee', { emissive: '#7a8088', ei: 0.35 });
  const add = (o, x, y, z) => { o.position.set(x * S, y * S, z * S); o.scale.multiplyScalar(S); g.add(o); return o; };
  add(rbox(1.84, 0.62, 4.4, 0.24, body), 0, 0.64, 0);
  add(rbox(1.9, 0.16, 4.5, 0.07, BK), 0, 0.36, 0);
  if (!open) { add(rbox(1.66, 0.62, 2.3, 0.26, body), 0, 1.22, -0.25); for (const s of [-1, 1]) add(box(0.04, 0.42, 1.9, glass), s * 0.835, 1.24, -0.25); add(box(1.5, 0.42, 0.04, glass), 0, 1.22, 0.91); add(box(1.5, 0.4, 0.04, glass), 0, 1.22, -1.41); }
  else { const roof = add(rbox(1.7, 0.1, 2.2, 0.05, body), 0, 1.85, -0.3); for (const [x, z] of [[-0.8, 0.8], [0.8, 0.8], [-0.8, -1.38], [0.8, -1.38]]) add(box(0.08, 0.9, 0.1, body), x, 1.4, z);
    add(rbox(0.6, 0.8, 0.16, 0.06, toon('#3a3a44')), 0.38, 1.0, -0.75); add(rbox(0.6, 0.12, 0.6, 0.05, toon('#3a3a44')), 0.38, 0.62, -0.45);
    const sw = mesh(new THREE.TorusGeometry(0.17, 0.025, 6, 18), BK); sw.rotation.x = -0.9; add(sw, 0.38, 1.02, 0.25); add(rbox(1.6, 0.22, 0.4, 0.06, toon('#2a2a30')), 0, 0.92, 0.6); }
  for (const s of [-1, 1]) { const hl = add(rbox(0.36, 0.16, 0.05, 0.04, head), s * 0.62, 0.72, 2.2); const tl = add(rbox(0.36, 0.14, 0.05, 0.04, tail), s * 0.62, 0.74, -2.2); }
  add(box(0.9, 0.18, 0.04, BK), 0, 0.58, 2.21); add(box(0.5, 0.14, 0.03, toon('#f4f0e0')), 0, 0.5, -2.22);
  for (const s of [-1, 1]) { const m = add(rbox(0.1, 0.16, 0.22, 0.03, body), s * 0.98, 1.05, 0.75); }
  const wheels = []; for (const z of [1.38, -1.38]) for (const s of [-1, 1]) { const w = makeWheel2(0.36 * S, 0.26 * S); w.w.position.set(s * 0.82 * S, 0.36 * S, z * S); g.add(w.w); wheels.push(w); }
  g.userData = { wheels, S }; return g; }

// ---------- street props ----------
export function bareTree(r, s = 1) { const g = new THREE.Group(); const bark = toon('#5a4636'); const tr = cyl(0.14 * s, 0.24 * s, 3.2 * s, bark, 8); tr.position.y = 1.6 * s; g.add(tr);
  for (let i = 0; i < 7; i++) { const b = new THREE.Group(); b.position.y = (1.8 + r() * 1.6) * s; b.rotation.set(0.6 + r() * 0.5, i / 7 * Math.PI * 2 + r(), 0, 'YXZ'); g.add(b); const L = (1.2 + r() * 1.2) * s; const c = cyl(0.03 * s, 0.09 * s, L, bark, 6); c.position.y = L / 2; b.add(c);
    const b2 = new THREE.Group(); b2.position.y = L * 0.7; b2.rotation.z = 0.7; b.add(b2); const c2 = cyl(0.02 * s, 0.04 * s, L * 0.5, bark, 5); c2.position.y = L * 0.25; b2.add(c2); const sn = mesh(new THREE.SphereGeometry(0.08 * s, 6, 5), toon('#ffffff'), false, false); sn.scale.set(1.6, 0.5, 1); sn.position.y = L * 0.45; b.add(sn); }
  return g; }
export function pine(r, s = 1) { const g = new THREE.Group(); const gm = toon('#2e5a3e'), sn = toon('#f4f6f8', { emissive: '#ffffff', ei: 0.15 }); const tr = cyl(0.12 * s, 0.16 * s, 1 * s, toon('#5a4636'), 8); tr.position.y = 0.5 * s; g.add(tr);
  for (let i = 0; i < 4; i++) { const R = (1.5 - i * 0.3) * s, y = (1.2 + i * 1.0) * s; const c = mesh(new THREE.ConeGeometry(R, 1.5 * s, 10), gm); c.position.y = y; g.add(c); const cap = mesh(new THREE.ConeGeometry(R * 0.72, 0.5 * s, 10), sn); cap.position.y = y + 0.42 * s; g.add(cap); }
  return g; }
export function house(r, col, roofCol, lit) { const g = new THREE.Group(); const w = 9 + r() * 2, d = 7, h = 3.4 + r() * 0.6;
  const wall = toon('#ffffff', { map: siding(col, [w / 2.4, h / 2.4]) }), trim = toon('#f4f2ec'), roofM = toon('#ffffff', { map: shingle(roofCol, [3, 2]) }), sn = toon('#f6f8fa', { emissive: '#ffffff', ei: 0.18 });
  const b = box(w, h, d, wall); b.position.y = h / 2; g.add(b);
  const sh = new THREE.Shape(); sh.moveTo(-d / 2 - 0.5, 0); sh.lineTo(0, 2.6); sh.lineTo(d / 2 + 0.5, 0); sh.lineTo(-d / 2 - 0.5, 0); const roof = prism(sh, w + 0.8, roofM); roof.rotation.y = Math.PI / 2; roof.position.y = h; g.add(roof);
  const snow = prism((() => { const s = new THREE.Shape(); s.moveTo(-d / 2 - 0.45, 0.2); s.lineTo(0, 2.72); s.lineTo(d / 2 + 0.45, 0.2); s.lineTo(d / 2 + 0.2, 0.5); s.lineTo(0, 2.9); s.lineTo(-d / 2 - 0.2, 0.5); return s; })(), w + 0.7, sn); snow.rotation.y = Math.PI / 2; snow.position.y = h + 0.02; g.add(snow);
  const door = box(1.1, 2.2, 0.1, toon(['#8a2a2a', '#2a4a6a', '#3a5a3a', '#e8e4d8'][Math.floor(r() * 4)])); door.position.set(-w * 0.15, 1.1, d / 2 + 0.05); g.add(door); const dk = mesh(new THREE.SphereGeometry(0.05, 6, 5), toon('#e0b040')); dk.position.set(-w * 0.15 + 0.4, 1.1, d / 2 + 0.12); g.add(dk);
  const dfr = box(1.4, 0.12, 0.16, trim); dfr.position.set(-w * 0.15, 2.28, d / 2 + 0.06); g.add(dfr);
  for (const x of [-w * 0.36, w * 0.12, w * 0.34]) { const wn = box(1.15, 1.35, 0.08, toon('#ffffff', { map: winTex(lit && r() > 0.3), emissive: lit ? '#ffffff' : '#000000', ei: lit ? 0.35 : 0 })); wn.position.set(x, 1.75, d / 2 + 0.05); g.add(wn); const sill = box(1.35, 0.1, 0.22, trim); sill.position.set(x, 1.04, d / 2 + 0.1); g.add(sill);
    for (const sx of [-1, 1]) { const shu = box(0.35, 1.35, 0.06, toon(roofCol)); shu.position.set(x + sx * 0.78, 1.75, d / 2 + 0.06); g.add(shu); } }
  const porch = box(3.2, 0.25, 1.6, toon('#b8b0a4')); porch.position.set(-w * 0.15, 0.12, d / 2 + 0.8); g.add(porch); const pr = box(3.4, 0.12, 1.8, roofM); pr.position.set(-w * 0.15, 2.55, d / 2 + 0.85); g.add(pr);
  for (const sx of [-1, 1]) { const p = cyl(0.07, 0.07, 2.3, trim, 8); p.position.set(-w * 0.15 + sx * 1.5, 1.37, d / 2 + 1.6); g.add(p); }
  const ch = box(0.8, 2.2, 0.8, toon('#ffffff', { map: brick([1, 2]) })); ch.position.set(w * 0.3, h + 1.6, -0.8); g.add(ch);
  const wreath = mesh(new THREE.TorusGeometry(0.25, 0.08, 6, 14), toon('#2e6a3e')); wreath.position.set(-w * 0.15, 1.6, d / 2 + 0.14); g.add(wreath);
  return g; }
export function lampPost() { const g = new THREE.Group(); const m = toon('#2c2e34'); const p = cyl(0.07, 0.1, 5.4, m, 8); p.position.y = 2.7; g.add(p); const arm = box(0.08, 0.08, 1.4, m); arm.position.set(0, 5.3, -0.6); g.add(arm);
  const hd = box(0.45, 0.14, 0.7, m); hd.position.set(0, 5.22, -1.2); g.add(hd); const bulb = box(0.36, 0.05, 0.56, toon('#fff4d8', { emissive: '#ffe8b0', ei: 1.0 })); bulb.position.set(0, 5.13, -1.2); g.add(bulb); return g; }
export function mailbox(r) { const g = new THREE.Group(); const p = cyl(0.05, 0.05, 1.1, toon('#5a4636'), 6); p.position.y = 0.55; g.add(p); const b = rbox(0.3, 0.32, 0.6, 0.12, toon(['#2a3a5a', '#2a2a2e', '#8a2a2a'][Math.floor(r() * 3)])); b.position.y = 1.22; g.add(b);
  const fl = box(0.04, 0.2, 0.06, toon('#d82020')); fl.position.set(0.17, 1.35, -0.1); g.add(fl); const sn = rbox(0.32, 0.06, 0.6, 0.03, toon('#ffffff')); sn.position.y = 1.41; g.add(sn); return g; }
export function fence(len) { const g = new THREE.Group(); const m = toon('#f4f2ec'); for (let x = -len / 2; x <= len / 2; x += 0.35) { const p = box(0.1, 1.0, 0.04, m); p.position.set(x, 0.5, 0); g.add(p); const t = mesh(new THREE.ConeGeometry(0.07, 0.14, 4), m); t.position.set(x, 1.07, 0); t.rotation.y = Math.PI / 4; g.add(t); } for (const y of [0.3, 0.75]) { const r = box(len, 0.08, 0.05, m); r.position.set(0, y, -0.03); g.add(r); } return g; }
export function snowman() { const g = new THREE.Group(); const sn = toon('#ffffff', { emissive: '#ffffff', ei: 0.25 }); [[0.55, 0.5], [0.4, 1.3], [0.28, 1.9]].forEach(([r, y]) => { const s = mesh(new THREE.SphereGeometry(r, 16, 12), sn); s.position.y = y; g.add(s); });
  const n = mesh(new THREE.ConeGeometry(0.05, 0.3, 8), toon('#ff7a1a')); n.rotation.x = Math.PI / 2; n.position.set(0, 1.9, 0.38); g.add(n); const sc = mesh(new THREE.TorusGeometry(0.3, 0.07, 6, 16), toon('#d82a2a')); sc.rotation.x = Math.PI / 2; sc.position.y = 1.62; g.add(sc);
  for (const sx of [-1, 1]) { const e = mesh(new THREE.SphereGeometry(0.035, 6, 5), toon('#16121a')); e.position.set(sx * 0.1, 1.98, 0.25); g.add(e); } const hat = cyl(0.2, 0.2, 0.3, toon('#1d1b24'), 14); hat.position.y = 2.28; g.add(hat); const br = cyl(0.3, 0.3, 0.04, toon('#1d1b24'), 16); br.position.y = 2.14; g.add(br); return g; }

export function makeStreet() { const g = new THREE.Group(); g.position.copy(STREET); const r = rng(77);
  const road = mesh(new THREE.PlaneGeometry(500, 8.4), toon('#ffffff', { map: roadTex([60, 1]) }), false, true); road.rotation.x = -Math.PI / 2; g.add(road);
  for (const dz of [-0.12, 0.12]) { const ln = box(500, 0.01, 0.1, toon('#f0c020')); ln.position.set(0, 0.006, dz); g.add(ln); }
  for (const s of [-1, 1]) { const edge = box(500, 0.01, 0.12, toon('#f2f0ea')); edge.position.set(0, 0.006, s * 3.9); g.add(edge);
    const curb = box(500, 0.18, 0.25, toon('#bdb8b0')); curb.position.set(0, 0.09, s * 4.32); g.add(curb); const sw = box(500, 0.16, 2.2, toon('#ffffff', { map: walkTex([250, 1]) }), false, true); sw.position.set(0, 0.08, s * 5.55); g.add(sw);
    const lw = box(500, 0.12, 60, toon('#ffffff', { map: lawn([90, 12]) }), false, true); lw.position.set(0, 0.06, s * 36.65); g.add(lw);
    const bank = mesh(new THREE.CylinderGeometry(0.35, 0.45, 500, 8, 1, false, 0, Math.PI), toon('#f6f8fa', { emissive: '#ffffff', ei: 0.15 }), false, true); bank.rotation.z = Math.PI / 2; bank.position.set(0, 0.12, s * 4.6); bank.scale.set(1, 1, 0.8); g.add(bank); }
  const far = mesh(new THREE.PlaneGeometry(1500, 1500), toon('#e8ecf0'), false, true); far.rotation.x = -Math.PI / 2; far.position.y = -0.03; g.add(far);
  const cols = ['#9cc0d8', '#e8dcc0', '#c86a5a', '#a8c8a0', '#f0e6d0', '#b8a8d0', '#f2c890'], roofs = ['#4a4e5a', '#5a3a32', '#3a4a5a', '#4a4038'];
  for (const s of [-1, 1]) for (let i = 0; i < 18; i++) { const x = -150 + i * 17 + r() * 2; const h = house(r, cols[(i * 3 + (s > 0 ? 1 : 0)) % cols.length], roofs[(i + (s > 0 ? 2 : 0)) % roofs.length], true); h.position.set(x, 0.12, s * 16); h.rotation.y = s > 0 ? Math.PI : 0; g.add(h);
    const t = r() > 0.4 ? bareTree(r, 1 + r() * 0.4) : pine(r, 0.9 + r() * 0.4); t.position.set(x + 8 + r() * 2, 0.12, s * (9 + r() * 4)); g.add(t);
    if (i % 2) { const fc = fence(7); fc.position.set(x + 3, 0.12, s * 8.4); g.add(fc); }
    const mb = mailbox(r); mb.position.set(x - 3, 0.12, s * 7.0); mb.rotation.y = s > 0 ? Math.PI : 0; g.add(mb); (g.userData.mboxes ||= []).push(mb);
    const drive = box(3.2, 0.13, 8.6, toon('#ffffff', { map: walkTex([1, 3]) }), false, true); drive.position.set(x + 4.2, 0.07, s * 10.9); g.add(drive); }
  // depth layers behind the street: a second row of houses, yard trees, a pine forest, snowy hills, clouds
  for (const s of [-1, 1]) for (let i = 0; i < 17; i++) { const x = -141 + i * 17 + r() * 3; const h = house(r, cols[(i * 5 + (s > 0 ? 3 : 0)) % cols.length], roofs[(i + 1) % roofs.length], r() > 0.4); h.position.set(x, 0.12, s * (33 + r() * 3)); h.rotation.y = s > 0 ? Math.PI : 0; g.add(h);
    for (let k = 0; k < 2; k++) { const t = r() > 0.5 ? pine(r, 1.1 + r() * 0.6) : bareTree(r, 1.2 + r() * 0.5); t.position.set(x - 6 + r() * 12, 0.12, s * (24 + r() * 4)); g.add(t); } }
  for (const s of [-1, 1]) for (let x = -160; x <= 160; x += 5.5) for (let row = 0; row < 2; row++) { const t = pine(r, 1.8 + r() * 1.4); t.position.set(x + r() * 4 + row * 2.7, 0.06, s * (50 + row * 7 + r() * 5)); t.rotation.y = r() * 6; g.add(t); }
  { const hm = [toon('#eef2f6', { emissive: '#ffffff', ei: 0.1 }), toon('#dfe6ee'), toon('#c9d4e0')];
    for (const s of [-1, 1]) for (let i = 0; i < 9; i++) { const R = 40 + r() * 35; const hl = mesh(new THREE.SphereGeometry(1, 24, 12), hm[i % 3], false, true); hl.scale.set(R * 1.6, R * (0.28 + r() * 0.16), R); hl.position.set(-200 + i * 50 + r() * 20, -2, s * (115 + r() * 50)); g.add(hl); }
    for (const s of [-1, 1]) for (let i = 0; i < 6; i++) { const R = 70 + r() * 40, Hc = R * (0.7 + r() * 0.3); const mt = mesh(new THREE.ConeGeometry(R, Hc, 7), toon('#b8c6d6'), false, false); mt.position.set(-250 + i * 100 + r() * 30, Hc * 0.5 - 6, s * (180 + r() * 50)); mt.rotation.y = r() * 3; g.add(mt);
      const cap = mesh(new THREE.ConeGeometry(R * 0.36, Hc * 0.36, 7), toon('#f6f8fa', { emissive: '#ffffff', ei: 0.2 }), false, false); cap.position.set(mt.position.x, mt.position.y + Hc * 0.5 - Hc * 0.18 + 0.3, mt.position.z); cap.rotation.y = mt.rotation.y; g.add(cap); }
    const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 });
    for (const s of [-1, 1]) for (let i = 0; i < 10; i++) { const cl = cloud(r, cm, 4 + r() * 4); cl.position.set(-180 + i * 40 + r() * 20, 38 + r() * 30, s * (90 + r() * 110)); g.add(cl); } }
  for (let x = -150; x <= 150; x += 28) for (const s of [-1, 1]) { if (Math.abs(x + (s > 0 ? 10 : 0)) < 14) continue; const lp = lampPost(); lp.position.set(x + (s > 0 ? 10 : 0), 0.16, s * 4.75); lp.rotation.y = s > 0 ? 0 : Math.PI; g.add(lp); }
  // the bus stop
  const stop = new THREE.Group(); stop.position.set(-3.9, 0.16, 5.0); g.add(stop); const pole = cyl(0.05, 0.05, 3.0, toon('#8a9098'), 8); pole.position.y = 1.5; stop.add(pole);
  const sign = mesh(new THREE.PlaneGeometry(0.9, 1.12), toon('#ffffff', { map: busStopTex(), emissive: '#ffffff', ei: 0.15 })); sign.position.set(0, 2.6, 0.06); stop.add(sign); const sign2 = sign.clone(); sign2.position.set(0, 2.6, -0.003); sign2.rotation.y = Math.PI; stop.add(sign2); const back = box(0.92, 1.14, 0.03, toon('#8a9098')); back.position.set(0, 2.6, 0.03); back.scale.z = 0.5; stop.add(back);
  const sm = snowman(); sm.position.set(12.5, 0.12, 11.0); sm.rotation.y = -0.4; g.add(sm);
  const hyd = new THREE.Group(); hyd.position.set(3.4, 0.16, 5.3); g.add(hyd); const hm = toon('#d82a2a'); const hb = cyl(0.17, 0.2, 0.7, hm, 12); hb.position.y = 0.35; hyd.add(hb); const ht = mesh(new THREE.SphereGeometry(0.18, 12, 8), hm); ht.position.y = 0.72; hyd.add(ht); const hn = cyl(0.07, 0.07, 0.5, hm, 8); hn.rotation.x = Math.PI / 2; hn.position.y = 0.45; hyd.add(hn);
  g.userData = { mboxes: g.userData.mboxes }; return g; }

// ---------- 1939 meeting room ----------
const wallpaper = rep => tex('wallp', 256, 256, (g, w, h) => { g.fillStyle = '#e8d8b4'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(160,110,60,0.22)'; for (let x = 0; x < w; x += 32) g.fillRect(x, 0, 10, h); g.fillStyle = 'rgba(140,90,40,0.3)'; for (let y = 16; y < h; y += 64) for (let x = 21; x < w; x += 64) { g.beginPath(); g.arc(x, y, 5, 0, 7); g.fill(); } }, rep);
const skyline = () => tex('nyc', 1024, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#9cc0e0'); gr.addColorStop(1, '#f0e0c0'); g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rng(8);
  for (let i = 0; i < 30; i++) { const x = r() * w, bw = 40 + r() * 70, bh = 120 + r() * 220; g.fillStyle = `rgb(${110 + r() * 40},${110 + r() * 30},${120 + r() * 30})`; g.fillRect(x, h - bh, bw, bh); g.fillStyle = 'rgba(255,240,200,0.5)'; for (let y = h - bh + 10; y < h; y += 18) for (let xx = x + 6; xx < x + bw - 8; xx += 14) if (r() > 0.4) g.fillRect(xx, y, 6, 8); }
  g.fillStyle = '#7a7e8c'; const ex = w * 0.55; g.fillRect(ex - 40, h - 330, 80, 330); g.fillRect(ex - 28, h - 400, 56, 70); g.fillRect(ex - 16, h - 440, 32, 40); g.fillRect(ex - 4, h - 500, 8, 60); });
export const CHIPS = (() => { const r = rng(19); const out = []; const base = ['#d82020', '#e85a1a', '#f08a1a', '#f6b400', '#f0d020', '#e8e070', '#a8c840', '#3aa060', '#2a8a8a', '#2f8ad0', '#2f5fbf', '#3a3aa0', '#7a4ac0', '#c04a9a', '#e86a8a', '#8a5a3a', '#c89a5a', '#e8dcc0', '#8a9098', '#3a3a40'];
  for (let i = 0; i < 50; i++) { const c = new THREE.Color(base[(i * 7) % base.length]); const hsl = {}; c.getHSL(hsl); c.setHSL(hsl.h + (r() - 0.5) * 0.04, Math.min(1, hsl.s * (0.8 + r() * 0.3)), Math.min(0.85, hsl.l * (0.85 + r() * 0.3))); out.push('#' + c.getHexString()); } out[27] = BUSY; return out; })();
export const CHIP = i => [-3.15 + (i % 10) * 0.7, 3.95 - Math.floor(i / 10) * 0.6]; // x, y on the board (z = -4.9)
export function makeRoom() { const g = new THREE.Group(); g.position.copy(ROOM); const r = rng(5);
  const fl = mesh(new THREE.PlaneGeometry(16, 30), toon('#ffffff', { map: planks([4, 8]) }), false, true); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const paper = toon('#ffffff', { map: wallpaper([5, 2]) }), wain = toon('#ffffff', { map: planks([6, 1]) }), dark = toon('#5a3a22');
  const walls = [[0, -5, 16, 0], [-8, 4, 18, Math.PI / 2], [8, 4, 18, -Math.PI / 2]]; // open towards the camera
  walls.forEach(([x, z, w, ry]) => { const wl = mesh(new THREE.PlaneGeometry(w, 5.6), paper, false, true); wl.position.set(x, 2.8, z); wl.rotation.y = ry; g.add(wl); const wn = mesh(new THREE.PlaneGeometry(w, 1.1), wain, false, true); wn.position.set(x, 0.55, z); wn.rotation.y = ry; wn.translateZ(0.02); g.add(wn); const rail = box(w, 0.1, 0.08, dark); rail.position.set(x, 1.12, z); rail.rotation.y = ry; rail.translateZ(0.05); g.add(rail); });
  const ceil = mesh(new THREE.PlaneGeometry(16, 18), toon('#f0e6d0'), false, false); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 5.6, 4); g.add(ceil);
  // chip board on the back wall
  const board = box(7.6, 3.4, 0.08, toon('#a87a4a')); board.position.set(0, 2.75, -4.95); g.add(board); const fr = box(7.9, 3.7, 0.06, dark); fr.position.set(0, 2.75, -4.99); g.add(fr);
  const chips = CHIPS.map((c, i) => { const [x, y] = CHIP(i); const ch = box(0.56, 0.46, 0.02, toon(c, { emissive: c, ei: 0.08 })); ch.position.set(x, y, -4.88); g.add(ch); const pin = cyl(0.03, 0.03, 0.04, toon('#e8e0c8'), 6); pin.rotation.x = Math.PI / 2; pin.position.set(x, y + 0.17, -4.85); g.add(pin); return ch; });
  const title = mesh(new THREE.PlaneGeometry(2.1, 0.78), toon('#ffffff', { map: tex('ttxtSTANDARDS2', 540, 200, (q, w, h) => { q.fillStyle = '#e8d8b4'; q.fillRect(0, 0, w, h); q.fillStyle = '#3a2410'; q.font = '900 78px Nunito, sans-serif'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.fillText('SCHOOL BUS', w / 2, 56); q.fillText('STANDARDS', w / 2, 146); }) }), false, false); title.position.set(-1.4, 5.02, -4.97); g.add(title);
  // 1939 calendar + window to New York
  const cal = mesh(new THREE.PlaneGeometry(1.2, 1.5), toon('#ffffff', { map: tex('cal', 256, 320, (c, w, h) => { c.fillStyle = '#f4ecd8'; c.fillRect(0, 0, w, h); c.fillStyle = '#a82020'; c.fillRect(0, 0, w, 70); c.fillStyle = '#ffffff'; c.font = '900 50px Nunito, sans-serif'; c.textAlign = 'center'; c.fillText('APRIL', w / 2, 52); c.fillStyle = '#2a1a10'; c.font = '900 96px Nunito, sans-serif'; c.fillText('1939', w / 2, 170);
    c.font = '700 20px Nunito, sans-serif'; for (let i = 0; i < 30; i++) c.fillText(String(i + 1), 30 + (i % 7) * 33, 215 + Math.floor(i / 7) * 24); }) })); cal.position.set(4.35, 3.0, -4.96); g.add(cal);
  const win = mesh(new THREE.PlaneGeometry(4.2, 2.8), toon('#ffffff', { map: skyline(), emissive: '#ffffff', ei: 0.55 }), false, false); win.position.set(-7.96, 3.0, 1.5); win.rotation.y = Math.PI / 2; win.userData.noInk = true; g.add(win);
  for (const dz of [-2.1, 0, 2.1]) { const mu = box(0.12, 2.9, 0.12, dark); mu.position.set(-7.92, 3.0, 1.5 + dz); g.add(mu); } for (const dy of [-1.4, 0, 1.4]) { const mu = box(0.12, 0.12, 4.3, dark); mu.position.set(-7.92, 3.0 + dy, 1.5); g.add(mu); }
  // long table + chairs + papers
  const tbl = rbox(7.4, 0.14, 2.2, 0.05, toon('#6a4228')); tbl.position.set(0, 1.42, 0.6); g.add(tbl); for (const [x, z] of [[-3.4, -0.3], [3.4, -0.3], [-3.4, 1.5], [3.4, 1.5]]) { const lg = box(0.14, 1.4, 0.14, dark); lg.position.set(x, 0.7, z); g.add(lg); }
  for (let i = 0; i < 10; i++) { const x = -3.0 + (i % 5) * 1.5, z = i < 5 ? -0.85 : 2.05; const p = box(0.42, 0.01, 0.56, toon('#f4f0e2')); p.position.set(x + (r() - 0.5) * 0.3, 1.5, z * 0.5 + 0.3 + (r() - 0.5) * 0.2); p.rotation.y = (r() - 0.5) * 0.5; g.add(p);
    const cup = cyl(0.08, 0.06, 0.16, toon('#f4f2ec'), 12); cup.position.set(x + 0.45, 1.57, z * 0.5 + 0.35); g.add(cup); }
  for (let i = 0; i < 5; i++) { const sw = box(0.3, 0.01, 0.24, toon(CHIPS[(i * 11) % 50])); sw.position.set(-2.5 + i * 1.2, 1.5, 0.9); sw.rotation.y = r(); g.add(sw); }
  const chairM = toon('#4a2c18'); for (const [x, z, ry] of [[-3, -0.95, 0], [-1.5, -0.95, 0], [0, -0.95, 0], [1.5, -0.95, 0], [3, -0.95, 0], [-2.2, 2.15, Math.PI], [0, 2.15, Math.PI], [2.2, 2.15, Math.PI]]) { const c = new THREE.Group(); c.position.set(x, 0, z); c.rotation.y = ry; g.add(c);
    const st = box(0.62, 0.08, 0.58, chairM); st.position.y = 0.62; c.add(st); const bk = box(0.62, 0.75, 0.07, chairM); bk.position.set(0, 1.02, -0.3); c.add(bk); for (const [lx, lz] of [[-0.27, -0.25], [0.27, -0.25], [-0.27, 0.25], [0.27, 0.25]]) { const lg = box(0.06, 0.62, 0.06, chairM); lg.position.set(lx, 0.31, lz); c.add(lg); } }
  // shelves + lamps + flag
  const sh = box(2.4, 3.6, 0.6, dark); sh.position.set(6.4, 1.8, -4.4); g.add(sh); for (let k = 0; k < 4; k++) for (let b = 0; b < 9; b++) { const bk = box(0.18, 0.55 + r() * 0.2, 0.4, toon(['#7a2a2a', '#2a4a6a', '#3a5a3a', '#c8a050', '#5a3a6a'][Math.floor(r() * 5)])); bk.position.set(5.45 + b * 0.24, 0.55 + k * 0.85, -4.2); g.add(bk); }
  const lamps = []; for (const x of [-2.5, 2.5]) { const c = cyl(0.02, 0.02, 1.4, dark, 6); c.position.set(x, 4.9, 0.6); g.add(c); const sd = mesh(new THREE.ConeGeometry(0.6, 0.45, 16, 1, true), toon('#2e6a4a', { side: THREE.DoubleSide })); sd.position.set(x, 4.1, 0.6); g.add(sd); const b = mesh(new THREE.SphereGeometry(0.16, 10, 8), toon('#fff4d0', { emissive: '#ffe8b0', ei: 1.2 })); b.position.set(x, 3.95, 0.6); g.add(b); lamps.push(b); }
  const fp = cyl(0.04, 0.04, 3.2, toon('#c8a040'), 6); fp.position.set(-6.5, 1.6, -4.3); g.add(fp); const flag = mesh(new THREE.PlaneGeometry(1.4, 0.9), toon('#ffffff', { map: tex('flag', 256, 160, (c, w, h) => { for (let i = 0; i < 13; i++) { c.fillStyle = i % 2 ? '#ffffff' : '#b22234'; c.fillRect(0, i * h / 13, w, h / 13 + 1); } c.fillStyle = '#3c3b6e'; c.fillRect(0, 0, w * 0.42, h * 0.54); c.fillStyle = '#ffffff'; for (let y = 0; y < 5; y++) for (let x = 0; x < 6; x++) c.fillRect(8 + x * 17, 8 + y * 17, 4, 4); }), side: THREE.DoubleSide })); flag.position.set(-5.8, 2.7, -4.3); g.add(flag);
  g.userData = { chips }; return g; }
