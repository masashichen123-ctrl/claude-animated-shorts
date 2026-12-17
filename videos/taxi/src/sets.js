import * as THREE from 'three';
import { toon, flat, mesh } from './toon.js';
import { rng } from './util.js';
import { box, cyl, rbox, v, tex, prism, cloud, roadTex, walkTex, makeCar, makeWheel2, rollWheels, makeStar, makeArrow, makeBubble, makeHeart, lampPost } from './lib.js';
export { makeStar, makeArrow, makeBubble, makeHeart, makeCar, rollWheels };

// ======================= TAXI SHORT =======================
export const CITY = new THREE.Vector3(0, 0, 0), LOT = new THREE.Vector3(400, 0, 0), CAMPUS = new THREE.Vector3(800, 0, 0);
export const CABY = '#f4be1a';   // cab yellow (warm, not lemon)

// ---------- small textures ----------
const facade = (base, k) => tex('fac' + base + k, 256, 256, (g, w, h) => { const r = rng(5 + k.length * 7); g.fillStyle = base; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 12) for (let x = -(y / 12 % 2) * 12; x < w; x += 24) { const l = 0.86 + r() * 0.2; g.fillStyle = `rgba(0,0,0,${0.1 * (1.2 - l)})`; g.fillRect(x, y, 23, 11); g.fillStyle = 'rgba(0,0,0,0.16)'; g.fillRect(x, y + 10, 24, 2); } });
const stone = rep => tex('stone', 256, 256, (g, w, h) => { const r = rng(12); g.fillStyle = '#cdbf9e'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 32) for (let x = -(y / 32 % 2) * 32; x < w; x += 64) { const l = 0.9 + r() * 0.14; g.fillStyle = `rgb(${Math.round(205 * l)},${Math.round(190 * l)},${Math.round(156 * l)})`; g.fillRect(x + 1, y + 1, 62, 30); } g.fillStyle = 'rgba(90,76,56,0.35)'; for (let y = 0; y < h; y += 32) g.fillRect(0, y, w, 2); }, rep);
const winT = lit => tex('cwin' + lit, 128, 192, (g, w, h) => { g.fillStyle = '#efe6d4'; g.fillRect(0, 0, w, h); const gr = g.createLinearGradient(0, 0, 0, h); if (lit) { gr.addColorStop(0, '#ffe2a8'); gr.addColorStop(1, '#f4b868'); } else { gr.addColorStop(0, '#7a9cbc'); gr.addColorStop(1, '#34506a'); } g.fillStyle = gr; g.fillRect(10, 10, w - 20, h - 20); g.fillStyle = 'rgba(255,255,255,0.35)'; g.beginPath(); g.moveTo(14, 14); g.lineTo(54, 14); g.lineTo(14, 74); g.fill(); g.fillStyle = '#efe6d4'; g.fillRect(w / 2 - 4, 10, 8, h - 20); g.fillRect(10, h * 0.45, w - 20, 7); });
const word = (t, bg, fg, w = 512, h = 128, font = '900 72px Georgia, serif', k = '') => tex('ttxt' + t + bg + fg + k, w, h, (g) => { if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); } g.fillStyle = fg; g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle';
  const lines = t.split('\n'); const fs = parseInt(font.split(' ')[1]); lines.forEach((l, i) => g.fillText(l, w / 2, h / 2 + 4 + (i - (lines.length - 1) / 2) * fs * 1.05)); });
const gravel = rep => tex('gravel', 256, 256, (g, w, h) => { const r = rng(9); g.fillStyle = '#b8a68a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 4000; i++) { const l = 140 + r() * 80; g.fillStyle = `rgba(${l},${l - 12},${l - 30},0.6)`; g.fillRect(r() * w, r() * h, 2 + r() * 2, 2); } for (let i = 0; i < 30; i++) { g.fillStyle = 'rgba(120,100,70,0.18)'; g.beginPath(); g.ellipse(r() * w, r() * h, 20 + r() * 30, 8 + r() * 12, r() * 3, 0, 7); g.fill(); } }, rep);
const grass = rep => tex('grass', 256, 256, (g, w, h) => { const r = rng(3); g.fillStyle = '#76a84a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 5000; i++) { const k = r(); g.fillStyle = k > 0.5 ? 'rgba(140,190,90,0.5)' : 'rgba(80,130,50,0.45)'; g.fillRect(r() * w, r() * h, 2, 3); } }, rep);
const path = rep => tex('cpath', 256, 256, (g, w, h) => { const r = rng(14); g.fillStyle = '#d8cdb4'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 64) for (let x = -(y / 64 % 2) * 32; x < w; x += 64) { const l = 0.9 + r() * 0.12; g.fillStyle = `rgb(${Math.round(216 * l)},${Math.round(205 * l)},${Math.round(180 * l)})`; g.fillRect(x + 2, y + 2, 60, 60); } }, rep);

// ---------- street furniture ----------
export function leafTree(r, s = 1, col = '#5a9a3e') { const g = new THREE.Group(); const tr = cyl(0.13 * s, 0.2 * s, 2.6 * s, toon('#6a4a32'), 8); tr.position.y = 1.3 * s; g.add(tr);
  const m = [toon(col), toon(new THREE.Color(col).offsetHSL(0.02, 0, 0.06).getStyle())]; for (let i = 0; i < 6; i++) { const b = mesh(new THREE.IcosahedronGeometry(1, 1), m[i % 2]); const k = (0.8 + r() * 0.5) * s; b.scale.set(k * 1.1, k * 0.9, k * 1.1); const a = i / 6 * Math.PI * 2; b.position.set(Math.cos(a) * 0.75 * s, (3.1 + r() * 0.7) * s, Math.sin(a) * 0.75 * s); g.add(b); }
  const top = mesh(new THREE.IcosahedronGeometry(1.1 * s, 1), m[0]); top.position.y = 3.9 * s; g.add(top); return g; }
function hydrant() { const g = new THREE.Group(); const m = toon('#c8302a'); const b = cyl(0.14, 0.17, 0.6, m, 12); b.position.y = 0.3; g.add(b); const t = mesh(new THREE.SphereGeometry(0.15, 12, 8, 0, 6.3, 0, Math.PI / 2), m); t.position.y = 0.6; g.add(t); for (const s of [-1, 1]) { const n = cyl(0.06, 0.06, 0.12, m, 8); n.rotation.z = Math.PI / 2; n.position.set(s * 0.18, 0.42, 0); g.add(n); } return g; }
function bench() { const g = new THREE.Group(); const w = toon('#8a5a32'), f = toon('#2c2e34'); for (const [y, z, rx] of [[0.48, 0, 0], [0.82, -0.22, -0.2]]) { const p = rbox(1.8, 0.06, 0.4, 0.02, w); p.position.set(0, y, z); p.rotation.x = rx; g.add(p); } for (const s of [-1, 1]) { const l = box(0.06, 0.5, 0.45, f); l.position.set(s * 0.8, 0.25, 0); g.add(l); } return g; }
function trafficLight() { const g = new THREE.Group(); const m = toon('#2c3a30'); const p = cyl(0.07, 0.09, 3.2, m, 8); p.position.y = 1.6; g.add(p); const h = rbox(0.36, 1.0, 0.32, 0.06, toon('#3a4a3a')); h.position.set(0, 3.5, 0); g.add(h);
  const L = [['#e8402a', 1], ['#f0b020', 0], ['#3ac060', 0]]; L.forEach(([c, on], i) => { const l = mesh(new THREE.CircleGeometry(0.1, 14), toon(c, { emissive: c, ei: on ? 1.6 : 0.15 }), false, false); l.position.set(0, 3.8 - i * 0.3, 0.165); l.userData.noInk = true; g.add(l); }); return g; }
function newsBox(col) { const g = new THREE.Group(); const b = rbox(0.5, 0.9, 0.45, 0.04, toon(col)); b.position.y = 0.55; g.add(b); const wn = box(0.36, 0.24, 0.02, toon('#e8e4d8')); wn.position.set(0, 0.75, 0.23); g.add(wn); for (const s of [-1, 1]) { const l = box(0.04, 0.12, 0.04, toon('#2c2e34')); l.position.set(s * 0.2, 0.06, 0); g.add(l); } return g; }
function planter(r) { const g = new THREE.Group(); const p = box(1.1, 0.12, 1.1, toon('#8a7a6a')); p.position.y = 0.06; g.add(p); const t = leafTree(r, 0.95); g.add(t); return g; }

// ---------- buildings ----------
function building(r, w, h, d, col, o = {}) { const g = new THREE.Group(); const b = box(w, h, d, toon('#ffffff', { map: facade(col, 'b' + w.toFixed(1)) })); b.position.y = h / 2; g.add(b);
  b.material.map = b.material.map.clone(); b.material.map.wrapS = b.material.map.wrapT = THREE.RepeatWrapping; b.material.map.repeat.set(w / 3, h / 3); b.material.map.needsUpdate = true;
  const trim = toon(o.trim || '#ece2cc'); const cor = box(w + 0.5, 0.55, d + 0.5, trim); cor.position.y = h + 0.27; g.add(cor); const base = box(w + 0.12, 0.7, d + 0.12, toon('#7e746c')); base.position.y = 0.35; g.add(base);
  for (let fl = 1; fl * 3.3 + 1.6 < h; fl++) { const band = box(w + 0.08, 0.14, d + 0.08, trim); band.position.y = fl * 3.3 - 0.1; if (fl % 3 === 0) g.add(band);
    for (let x = -w / 2 + 1.3; x < w / 2 - 0.9; x += 2.1) { const wn = box(1.05, 1.65, 0.08, toon('#ffffff', { map: winT(r() > 0.7) })); wn.position.set(x, fl * 3.3 + 1.0, d / 2 + 0.04); g.add(wn); const s = box(1.25, 0.12, 0.22, trim); s.position.set(x, fl * 3.3 + 0.12, d / 2 + 0.1); g.add(s); const hd = box(1.25, 0.12, 0.16, trim); hd.position.set(x, fl * 3.3 + 1.9, d / 2 + 0.08); g.add(hd); } }
  if (o.shop) { const sw = box(w - 1, 2.3, 0.1, toon('#ffffff', { map: winT(true) })); sw.position.set(0, 1.75, d / 2 + 0.04); g.add(sw); const sg = mesh(new THREE.PlaneGeometry(w - 1.2, 0.72), toon('#ffffff', { map: word(o.shop, o.signBg || '#263a2c', '#f6dc98') }), false, false); sg.position.set(0, 3.25, d / 2 + 0.09); g.add(sg);
    if (o.awn) { const a = box(w - 0.6, 0.1, 1.5, toon(o.awn)); a.position.set(0, 2.95, d / 2 + 0.72); a.rotation.x = 0.28; g.add(a); const fr = box(w - 0.6, 0.3, 0.06, toon(o.awn)); fr.position.set(0, 2.68, d / 2 + 1.44); g.add(fr); } }
  if (o.tank) { const t = new THREE.Group(); t.position.set(w * 0.2, h + 0.55, 0); g.add(t); const wood = toon('#8a5a3a'); const c = cyl(1.3, 1.3, 2.4, wood, 16); c.position.y = 3.2; t.add(c); const cone = mesh(new THREE.ConeGeometry(1.45, 1.0, 16), toon('#5a3a26')); cone.position.y = 4.9; t.add(cone); for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const l = cyl(0.07, 0.07, 2.0, toon('#3a3a3e'), 6); l.position.set(x * 0.9, 1.0, z * 0.9); t.add(l); } for (let i = 0; i < 3; i++) { const hp = mesh(new THREE.TorusGeometry(1.31, 0.03, 4, 24), toon('#3a3a3e')); hp.rotation.x = Math.PI / 2; hp.position.y = 2.3 + i * 0.85; t.add(hp); } }
  return g; }

// ---------- vehicles ----------
// 1907-1915 motor cab, front +z. roof: black canopy on posts; sign: roof sign text
export function makeOldCab(col = '#1e1e22', o = {}) { const g = new THREE.Group(); const body = toon(col), brass = toon('#d8a840', { emissive: '#8a6010', ei: 0.3 }), seat = toon('#6a3a22'), BK = toon('#1a1a1e'), trimC = toon(o.trim || '#1a1a1e');
  const b = rbox(1.55, 0.7, 3.0, 0.1, body); b.position.set(0, 1.0, -0.25); g.add(b); const belt = box(1.57, 0.1, 3.0, trimC); belt.position.set(0, 1.28, -0.25); g.add(belt);
  const hood = rbox(1.05, 0.6, 1.15, 0.12, body); hood.position.set(0, 1.05, 1.55); g.add(hood);
  const rad = rbox(1.08, 0.8, 0.12, 0.06, brass); rad.position.set(0, 1.12, 2.14); g.add(rad); const grill = box(0.82, 0.56, 0.02, toon('#3a3028')); grill.position.set(0, 1.12, 2.21); g.add(grill);
  for (const s of [-1, 1]) { const l = cyl(0.13, 0.11, 0.22, brass, 12); l.rotation.x = Math.PI / 2; l.position.set(s * 0.64, 1.36, 2.15); g.add(l); const ln = cyl(0.1, 0.1, 0.02, toon('#fffbe8', { emissive: '#fff0c0', ei: 0.8 }), 12); ln.rotation.x = Math.PI / 2; ln.position.set(s * 0.64, 1.36, 2.27); g.add(ln); }
  const st = rbox(1.35, 0.55, 0.5, 0.12, seat); st.position.set(0, 1.5, 0.15); g.add(st); const st2 = rbox(1.35, 0.6, 0.55, 0.12, seat); st2.position.set(0, 1.55, -1.3); g.add(st2);
  const ws = box(1.3, 0.62, 0.03, toon('#cfe6f4', { emissive: '#ffffff', ei: 0.2, transparent: true, opacity: 0.35, depthWrite: false })); ws.position.set(0, 1.72, 0.92); ws.userData.noInk = true; g.add(ws); const wf = box(1.34, 0.05, 0.05, brass); wf.position.set(0, 2.04, 0.92); g.add(wf);
  const sw = mesh(new THREE.TorusGeometry(0.2, 0.025, 6, 18), BK); sw.position.set(0.35, 1.62, 0.65); sw.rotation.x = -1.0; g.add(sw);
  for (const s of [-1, 1]) { const fd = box(0.32, 0.05, 4.0, BK); fd.position.set(s * 0.84, 0.64, 0.2); g.add(fd); const step = box(0.3, 0.04, 1.2, BK); step.position.set(s * 0.95, 0.55, -0.2); g.add(step); }
  if (o.roof !== false) { const rf = rbox(1.62, 0.1, 2.5, 0.04, BK); rf.position.set(0, 2.98, -0.55); g.add(rf); for (const [x, z] of [[-0.74, 0.65], [0.74, 0.65], [-0.74, -1.75], [0.74, -1.75]]) { const p = box(0.06, 1.5, 0.06, BK); p.position.set(x, 2.23, z); g.add(p); }
    const back = box(1.55, 0.55, 0.05, BK); back.position.set(0, 2.66, -1.78); g.add(back); }
  if (o.sign) { const sg = rbox(0.9, 0.3, 0.1, 0.04, toon('#ffffff', { map: word(o.sign, o.signBg || CABY, '#1a1a1a', 512, 160, '900 84px Nunito, sans-serif') })); sg.position.set(0, 3.22, 0.35); g.add(sg); }
  if (o.check) { const ct = tex('checker', 256, 32, (q, w, h) => { for (let x = 0; x < w; x += 16) for (let y = 0; y < h; y += 16) { q.fillStyle = (x / 16 + y / 16) % 2 ? '#1a1a1a' : '#f4f0e6'; q.fillRect(x, y, 16, 16); } }); for (const s of [-1, 1]) { const c = box(0.01, 0.16, 2.6, toon('#ffffff', { map: ct })); c.position.set(s * 0.785, 1.12, -0.25); g.add(c); } }
  const wheels = []; for (const z of [1.45, -1.25]) for (const s of [-1, 1]) { const w = new THREE.Group(); w.position.set(s * 0.84, 0.48, z); g.add(w); const spin = new THREE.Group(); w.add(spin);
    const t = mesh(new THREE.TorusGeometry(0.42, 0.075, 8, 24), BK); t.rotation.y = Math.PI / 2; spin.add(t); for (let i = 0; i < 6; i++) { const sp = cyl(0.02, 0.02, 0.84, toon(o.spoke || '#c8a060'), 4); sp.rotation.x = i / 6 * Math.PI; spin.add(sp); } const hub = cyl(0.08, 0.08, 0.12, brass, 10); hub.rotation.z = Math.PI / 2; spin.add(hub); wheels.push({ w, spin, R: 0.48 }); }
  g.userData = { wheels, body, paint: [b.material, hood.material] }; b.material = body; hood.material = body; return g; }
// paint helper: swap the body colour (shared material)
export function paintCab(o, col) { o.userData.body.color.set(col); }
// later cab (1960s-today): rounded car + roof light + checker band
export function makeTaxi(col = CABY, o = {}) { const g = makeCar(col); const S = g.userData.S;
  const rl = rbox(0.9, 0.32, 0.36, 0.08, toon('#ffffff', { map: word(o.text || 'TAXI', '#fff4d0', '#1a1a1a', 512, 180, '900 110px Nunito, sans-serif', 'r'), emissive: '#fff0c0', ei: 0.35 })); rl.position.set(0, (1.22 + 0.31) * S + 0.17, -0.3 * S); g.add(rl);
  if (o.check !== false) { const ct = tex('checker2', 256, 32, (q, w, h) => { for (let x = 0; x < w; x += 16) for (let y = 0; y < h; y += 16) { q.fillStyle = (x / 16 + y / 16) % 2 ? '#1a1a1a' : CABY; q.fillRect(x, y, 16, 16); } }); for (const s of [-1, 1]) { const c = box(0.01, 0.15, 3.4, toon('#ffffff', { map: ct })); c.position.set(s * 0.925 * S, 0.72 * S, 0); g.add(c); } }
  if (o.number) { for (const s of [-1, 1]) { const n = mesh(new THREE.PlaneGeometry(0.6, 0.3), toon('#ffffff', { map: word(o.number, null, '#1a1a1a', 256, 128, '900 96px Nunito, sans-serif') , transparent: true }), false, false); n.position.set(s * 0.93 * S, 0.95 * S, -0.9 * S); n.rotation.y = s * Math.PI / 2; n.userData.noInk = true; g.add(n); } }
  return g; }

// ---------- the city intersection (1907 / 1967 / today) ----------
export function makeCity() { const g = new THREE.Group(); g.position.copy(CITY); const r = rng(77);
  const ground = mesh(new THREE.PlaneGeometry(1200, 1200), toon('#8a8478'), false, true); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.04; g.add(ground);
  const roadM = toon('#ffffff', { map: roadTex([40, 1]) });
  for (const ry of [0, Math.PI / 2]) { const rd = mesh(new THREE.PlaneGeometry(400, 10.4), roadM, false, true); rd.rotation.x = -Math.PI / 2; rd.rotation.z = ry; rd.position.y = ry ? 0.004 : 0.0; g.add(rd); }
  // lane dashes (both roads) outside the crossing
  for (const ry of [0, 1]) for (let x = -150; x <= 150; x += 4) { if (Math.abs(x) < 10) continue; const d = box(1.8, 0.01, 0.14, toon('#f2e6b8')); if (ry) { d.rotation.y = Math.PI / 2; d.position.set(0, 0.012, x); } else d.position.set(x, 0.012, 0); g.add(d); }
  for (const ry of [0, Math.PI / 2]) for (const s of [-1, 1]) for (const half of [-1, 1]) { const len = 195; const sw = box(len, 0.16, 3.4, toon('#ffffff', { map: walkTex([len / 2, 1]) }), false, true); const off = half * (8.4 + len / 2); if (ry) { sw.rotation.y = ry; sw.position.set(s * 6.9, 0.08, off); } else sw.position.set(off, 0.08, s * 6.9); g.add(sw); }
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const c = box(3.4, 0.16, 3.4, toon('#ffffff', { map: walkTex([1, 1]) }), false, true); c.position.set(sx * 6.9, 0.08, sz * 6.9); g.add(c); }
  // curbs
  const curbM = toon('#a8a29a'); for (const ry of [0, 1]) for (const s of [-1, 1]) for (const half of [-1, 1]) { const len = 195; const cb = box(len, 0.18, 0.14, curbM); const off = half * (5.2 + len / 2); if (ry) { cb.rotation.y = Math.PI / 2; cb.position.set(s * 5.24, 0.09, off); } else cb.position.set(off, 0.09, s * 5.24); g.add(cb); }
  // crosswalks
  for (const ry of [0, 1]) for (const s of [-1, 1]) for (let i = -4; i <= 4; i++) { const st = box(0.55, 0.01, 2.4, toon('#f2f0ea')); if (ry) st.position.set(s * 6.6, 0.007, i * 1.15); else st.position.set(i * 1.15, 0.007, s * 6.6); if (ry) st.rotation.y = Math.PI / 2; g.add(st); }
  // buildings: tall city blocks on all four corners, along both streets
  const cols = ['#b8604a', '#c89a6a', '#9a5a4a', '#d8c09a', '#a86a50', '#c8785a', '#a88a6a', '#8a6a5a'], shops = ['DINER', 'HATS', 'BAKERY', 'HOTEL', 'BANK', 'DRUGS', 'BOOKS', 'GROCER', 'SHOES', 'CAFE'], awns = ['#c83a3a', '#2a6a4a', '#e0a020', '#2a4a8a', '#8a3a6a'];
  let k = 0; for (const sx of [-1, 1]) for (const sz of [-1, 1]) for (let i = 0; i < 6; i++) { const w = 8 + r() * 3, d = 10;
    const hA = 14 + r() * 16; const bA = building(r, w, hA, d, cols[(i + k) % cols.length], i < 3 ? { shop: shops[k % shops.length], awn: awns[k % awns.length] } : {}); k++; bA.position.set(sx * (8.8 + w / 2 + i * 11.2), 0.16, sz * (8.8 + d / 2)); bA.rotation.y = sz > 0 ? Math.PI : 0; g.add(bA);
    const hB = 14 + r() * 18; const bB = building(r, w, hB, d, cols[(i * 3 + k) % cols.length], i < 3 ? { shop: shops[(k + 3) % shops.length], awn: awns[(k + 2) % awns.length] } : {}); bB.position.set(sx * (8.8 + d / 2), 0.16, sz * (19.6 + w / 2 + i * 11.2)); bB.rotation.y = sx > 0 ? -Math.PI / 2 : Math.PI / 2; g.add(bB); }
  // second ring: taller towers further back (3D skyline depth)
  for (let i = 0; i < 30; i++) { const a = i / 30 * Math.PI * 2 + r() * 0.1, d = 95 + r() * 60; const w = 12 + r() * 10, h = 30 + r() * 45; const b = building(r, w, h, 12, cols[i % cols.length]); b.position.set(Math.cos(a) * d, 0, Math.sin(a) * d); b.lookAt(0, 0, 0); g.add(b); }
  // street furniture on the sidewalks
  const lamps = []; for (const [x, z, ry] of [[-8.0, 14, 0], [8.0, -14, Math.PI], [14, 8.0, -Math.PI / 2], [-14, -8.0, Math.PI / 2], [-8.0, 36, 0], [8.0, -36, Math.PI], [36, 8.0, -Math.PI / 2], [-36, -8.0, Math.PI / 2], [8.0, 24, Math.PI], [-24, 8.0, Math.PI / 2]]) { const lp = lampPost(); lp.position.set(x, 0.16, z); lp.rotation.y = ry; g.add(lp); lamps.push(lp); }
  const planters = []; for (const [x, z] of [[-8.0, 20], [8.0, -20], [20, 8.0], [-20, -8.0], [-8.0, 44], [44, 8.0], [8.0, 30], [30, -8.0], [-30, 8.0], [-8.0, -30]]) { const p = planter(r); p.position.set(x, 0.16, z); g.add(p); planters.push(p); }
  for (const [x, z] of [[-7.9, 9.6], [7.9, -9.6], [9.6, 7.9], [-9.6, -7.9]]) { const h = hydrant(); h.position.set(x, 0.16, z); g.add(h); }
  for (const [x, z, ry] of [[-8.3, 26, Math.PI / 2], [26, 8.3, Math.PI], [-26, -8.3, 0]]) { const b = bench(); b.position.set(x, 0.16, z); b.rotation.y = ry; g.add(b); }
  for (const [x, z, c] of [[-7.8, 11.2, '#2a5aa8'], [-7.8, 11.8, '#c8302a'], [11.2, 7.8, '#2a8a5a']]) { const n = newsBox(c); n.position.set(x, 0.16, z); n.rotation.y = x < 0 ? Math.PI / 2 : Math.PI; g.add(n); }
  const lights = new THREE.Group(); g.add(lights); for (const [x, z, ry] of [[-5.6, 5.6, Math.PI * 0.25], [5.6, -5.6, -Math.PI * 0.75], [5.6, 5.6, Math.PI * 0.75], [-5.6, -5.6, -Math.PI * 0.25]]) { const t = trafficLight(); t.position.set(x, 0.16, z); t.rotation.y = ry; lights.add(t); }
  // far clouds
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2; const c = cloud(r, cm, 6 + r() * 6); c.position.set(Math.cos(a) * (180 + r() * 90), 70 + r() * 30, Math.sin(a) * (180 + r() * 90)); g.add(c); }
  g.userData = { lights, lamps, planters }; return g; }

// ---------- 1915 Chicago used-car lot / garage ----------
export function makeLot() { const g = new THREE.Group(); g.position.copy(LOT); const r = rng(33);
  const ground = mesh(new THREE.PlaneGeometry(1200, 1200), toon('#8a8478'), false, true); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.04; g.add(ground);
  const lot = mesh(new THREE.PlaneGeometry(36, 26), toon('#ffffff', { map: gravel([8, 6]) }), false, true); lot.rotation.x = -Math.PI / 2; lot.position.set(0, 0.005, -2); g.add(lot);
  // street in front (+z) with sidewalk
  const rd = mesh(new THREE.PlaneGeometry(400, 9), toon('#ffffff', { map: roadTex([40, 1]) }), false, true); rd.rotation.x = -Math.PI / 2; rd.position.set(0, 0.0, 16.5); g.add(rd);
  for (const z of [11.4, 21.6]) { const sw = box(400, 0.16, 3.2, toon('#ffffff', { map: walkTex([200, 1]) }), false, true); sw.position.set(z > 15 ? 0 : 0, 0.08, z); if (z < 15) { sw.scale.x = 1; } g.add(sw); }
  // fence posts + pennant strings around the lot
  const post = toon('#e8e2d4'), cols = ['#d83a2a', '#f0b020', '#2a6ad0', '#3aa060', '#f4f0e6'];
  const ring = [[-18, 10.6], [18, 10.6], [18, -15], [-18, -15]]; const pts = [];
  for (let s = 0; s < 4; s++) { const [x0, z0] = ring[s], [x1, z1] = ring[(s + 1) % 4]; const n = Math.round(Math.hypot(x1 - x0, z1 - z0) / 6); for (let i = 0; i < n; i++) pts.push([x0 + (x1 - x0) * i / n, z0 + (z1 - z0) * i / n]); }
  pts.forEach(([x, z], i) => { if (z > 10 && Math.abs(x) < 5) return; const p = cyl(0.07, 0.07, 3.2, post, 8); p.position.set(x, 1.6, z); g.add(p); const top = mesh(new THREE.SphereGeometry(0.1, 8, 6), toon('#d83a2a')); top.position.set(x, 3.25, z); g.add(top);
    const [nx, nz] = pts[(i + 1) % pts.length]; if (nz > 10 && Math.abs(nx) < 5) return; const L = Math.hypot(nx - x, nz - z); const a = Math.atan2(nz - z, nx - x);
    for (let j = 0; j < 8; j++) { const t = (j + 0.5) / 8; const sag = Math.sin(t * Math.PI) * 0.5; const f = mesh(new THREE.ConeGeometry(0.16, 0.42, 3), toon(cols[(i + j) % cols.length], { side: THREE.DoubleSide }), false, false); f.position.set(x + (nx - x) * t, 3.05 - sag - 0.18, z + (nz - z) * t); f.rotation.set(Math.PI, -a, 0); f.scale.set(1, 1, 0.2); g.add(f); } });
  // entrance arch with the lot sign
  for (const s of [-1, 1]) { const p = box(0.3, 4.6, 0.3, toon('#7a4a2a')); p.position.set(s * 4.6, 2.3, 10.6); g.add(p); }
  const arch = box(9.6, 1.2, 0.2, toon('#7a4a2a')); arch.position.set(0, 4.7, 10.6); g.add(arch);
  const archSign = mesh(new THREE.PlaneGeometry(9.2, 1.0), toon('#ffffff', { map: word('USED CARS', '#f4ecd8', '#7a1a16', 1024, 112, '900 92px Georgia, serif', 'arch') }), false, false); archSign.position.set(0, 4.7, 10.72); g.add(archSign);
  // office shed with a big sign board (swapped to YELLOW CAB later)
  const office = new THREE.Group(); office.position.set(-8, 0, -11); g.add(office);
  const ob = box(9, 4.2, 6, toon('#ffffff', { map: facade('#c8a878', 'office') })); ob.position.y = 2.1; office.add(ob); const orf = box(9.8, 0.3, 6.8, toon('#5a3a2a')); orf.position.y = 4.35; office.add(orf);
  for (const x of [-2.6, 2.6]) { const wn = box(1.8, 1.6, 0.08, toon('#ffffff', { map: winT(true) })); wn.position.set(x, 2.2, 3.04); office.add(wn); } const dr = box(1.2, 2.5, 0.08, toon('#6a3a22')); dr.position.set(0, 1.25, 3.04); office.add(dr);
  const board = box(8.4, 1.6, 0.16, toon('#ffffff', { map: word('HERTZ MOTORS', '#2a3a2c', '#f6dc98', 1024, 200, '900 120px Georgia, serif', 'ob') })); board.position.set(0, 5.4, 2.6); office.add(board); for (const s of [-1, 1]) { const st = box(0.12, 1.0, 0.12, toon('#5a3a2a')); st.position.set(s * 3.6, 4.6, 2.6); office.add(st); }
  const board2 = box(8.4, 1.6, 0.16, toon('#ffffff', { map: word('YELLOW CAB CO.', CABY, '#1a1a1a', 1024, 200, '900 120px Nunito, sans-serif', 'yc') })); board2.position.copy(board.position); board2.visible = false; office.add(board2);
  // paint shop: open garage with a big door on the right
  const garage = new THREE.Group(); garage.position.set(9, 0, -11); g.add(garage); const gm = toon('#ffffff', { map: facade('#a8584a', 'gar') });
  const gb = box(11, 6, 0.4, gm); gb.position.set(0, 3, -3); garage.add(gb); for (const s of [-1, 1]) { const sd = box(0.4, 6, 6, gm); sd.position.set(s * 5.3, 3, 0); garage.add(sd); } const gt = box(11.6, 0.4, 6.6, toon('#4a3a36')); gt.position.set(0, 6.1, 0); garage.add(gt);
  const lintel = box(11, 1.4, 0.4, gm); lintel.position.set(0, 5.3, 3); garage.add(lintel); const gs = mesh(new THREE.PlaneGeometry(6, 0.9), toon('#ffffff', { map: word('PAINT SHOP', '#f4ecd8', '#2a2a2a', 768, 128, '900 84px Georgia, serif') }), false, false); gs.position.set(0, 5.3, 3.22); garage.add(gs);
  const floor = box(10.4, 0.05, 6, toon('#9a9488')); floor.position.y = 0.03; garage.add(floor);
  for (let i = 0; i < 6; i++) { const can = cyl(0.22, 0.22, 0.5, toon(i % 2 ? CABY : '#e8e2d4'), 12); can.position.set(-4.4 + i * 0.5, 0.25, -2.2); garage.add(can); const lid = cyl(0.23, 0.23, 0.04, toon('#8a8a90'), 12); lid.position.set(-4.4 + i * 0.5, 0.52, -2.2); garage.add(lid); }
  const ladder = new THREE.Group(); ladder.position.set(4.6, 0, -2.4); ladder.rotation.x = -0.2; garage.add(ladder); for (const s of [-1, 1]) { const rl = box(0.06, 3.4, 0.06, toon('#a87a4a')); rl.position.set(s * 0.3, 1.7, 0); ladder.add(rl); } for (let i = 0; i < 8; i++) { const rg = box(0.6, 0.05, 0.05, toon('#a87a4a')); rg.position.set(0, 0.3 + i * 0.4, 0); ladder.add(rg); }
  // backdrop: brick warehouses + water tower + distant towers (depth)
  for (let i = 0; i < 7; i++) { const w = 12 + r() * 4, h = 10 + r() * 10; const b = building(r, w, h, 12, ['#a8584a', '#9a6a52', '#b87a5a', '#8a5a4a'][i % 4], { tank: i === 2 || i === 5 }); b.position.set(-42 + i * 14, 0, -28 - r() * 4); g.add(b); }
  for (let i = 0; i < 8; i++) { const w = 9 + r() * 3, h = 9 + r() * 8; const b = building(r, w, h, 10, ['#c89a6a', '#b8604a', '#d8c09a', '#a86a50'][i % 4], i % 2 ? { shop: ['GARAGE', 'TIRES', 'LUNCH', 'HOTEL'][i % 4], awn: ['#c83a3a', '#2a6a4a', '#e0a020', '#2a4a8a'][i % 4] } : {}); b.position.set(-48 + i * 13, 0.16, 28.5); b.rotation.y = Math.PI; g.add(b); }
  for (let i = 0; i < 24; i++) { const a = -Math.PI + i / 24 * Math.PI * 2, d = 110 + r() * 60; const b = building(r, 12 + r() * 8, 25 + r() * 35, 12, ['#b8a088', '#a88a6a', '#c8b498', '#9a7a62'][i % 4]); b.position.set(Math.cos(a) * d, 0, Math.sin(a) * d); b.lookAt(0, 0, 0); g.add(b); }
  for (let i = 0; i < 6; i++) { const t = leafTree(r, 1.1); t.position.set(-20 + r() * 40 - (i % 2) * 2, 0.16, 11.6 + (i % 2) * 0.1); if (Math.abs(t.position.x) < 6) t.position.x += 12; g.add(t); }
  const lp = lampPost(); lp.position.set(6.5, 0.16, 12.4); lp.rotation.y = Math.PI; g.add(lp); const lp2 = lampPost(); lp2.position.set(-14, 0.16, 12.4); lp2.rotation.y = Math.PI; g.add(lp2);
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; const c = cloud(r, cm, 6 + r() * 5); c.position.set(Math.cos(a) * (170 + r() * 90), 65 + r() * 30, Math.sin(a) * (170 + r() * 90)); g.add(c); }
  g.userData = { board, board2, archSign, office, garage }; return g; }

// ---------- university lawn: the visibility test ----------
export const BOARDS = [['#c8302a', 'RED'], ['#2e8a4a', 'GREEN'], ['#2a5ab8', 'BLUE'], [CABY, 'YELLOW']];
export function makeCampus() { const g = new THREE.Group(); g.position.copy(CAMPUS); const r = rng(61);
  const ground = mesh(new THREE.PlaneGeometry(1200, 1200), toon('#ffffff', { map: grass([300, 300]) }), false, true); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.04; g.add(ground);
  const pth = mesh(new THREE.PlaneGeometry(5, 120), toon('#ffffff', { map: path([1.25, 30]) }), false, true); pth.rotation.x = -Math.PI / 2; pth.position.set(0, 0.01, -40); g.add(pth);
  const cross = mesh(new THREE.PlaneGeometry(80, 4), toon('#ffffff', { map: path([20, 1]) }), false, true); cross.rotation.x = -Math.PI / 2; cross.position.set(0, 0.012, -56); g.add(cross);
  // the main hall: stone, central tower, pointed windows, steps
  const hall = new THREE.Group(); hall.position.set(0, 0, -76); g.add(hall); const sm = toon('#ffffff', { map: stone([10, 4]) }), sm2 = toon('#ffffff', { map: stone([3, 6]) }), roofM = toon('#5a6a7a'), trim = toon('#e8dcc0');
  const main = box(46, 13, 12, sm); main.position.y = 6.5; hall.add(main); const rf = prism(new THREE.Shape([new THREE.Vector2(-6.4, 0), new THREE.Vector2(0, 5), new THREE.Vector2(6.4, 0)]), 47, roofM); rf.rotation.y = Math.PI / 2; rf.position.y = 13; hall.add(rf);
  const tw = box(9, 26, 9, sm2); tw.position.set(0, 13, 2); hall.add(tw); for (const [x, z] of [[-4.5, 6.5], [4.5, 6.5], [-4.5, -2.5], [4.5, -2.5]]) { const p = cyl(0.5, 0.6, 3.2, sm2, 8); p.position.set(x, 27.6, z); hall.add(p); const c = mesh(new THREE.ConeGeometry(0.75, 1.6, 8), roofM); c.position.set(x, 30, z); hall.add(c); }
  const spire = mesh(new THREE.ConeGeometry(4.5, 9, 4), roofM); spire.rotation.y = Math.PI / 4; spire.position.set(0, 30.5, 2); hall.add(spire);
  const clock = mesh(new THREE.CircleGeometry(1.8, 32), toon('#f6f0e0', { emissive: '#fff4d8', ei: 0.2 }), false, false); clock.position.set(0, 20, 6.55); hall.add(clock); for (const [a, L] of [[0.4, 1.2], [2.2, 0.9]]) { const h = box(0.14, L, 0.05, toon('#1a1a1a')); h.position.set(Math.sin(a) * L / 2, 20 + Math.cos(a) * L / 2, 6.6); h.rotation.z = -a; hall.add(h); }
  const gw = tex('gothwin', 128, 256, (q, w, h) => { q.fillStyle = '#e8dcc0'; q.fillRect(0, 0, w, h); q.fillStyle = '#3a5878'; q.beginPath(); q.moveTo(12, h - 10); q.lineTo(12, 70); q.quadraticCurveTo(12, 14, w / 2, 8); q.quadraticCurveTo(w - 12, 14, w - 12, 70); q.lineTo(w - 12, h - 10); q.fill(); q.fillStyle = '#e8dcc0'; q.fillRect(w / 2 - 3, 20, 6, h - 30); q.fillRect(12, h * 0.55, w - 24, 5); });
  for (const fl of [0, 1]) for (let i = 0; i < 14; i++) { const x = -20.5 + i * 3.15; if (Math.abs(x) < 5) continue; const wn = box(1.3, 2.9, 0.1, toon('#ffffff', { map: gw })); wn.position.set(x, 3.2 + fl * 5.2, 6.05); hall.add(wn); }
  for (let i = 0; i < 3; i++) { const wn = box(1.6, 3.4, 0.1, toon('#ffffff', { map: gw })); wn.position.set(0, 9 + i * 0, 6.55); if (i === 0) hall.add(wn); }
  const door = box(3.2, 4.6, 0.12, toon('#5a3420')); door.position.set(0, 2.3, 6.55); hall.add(door); const arch = mesh(new THREE.CircleGeometry(1.6, 20, 0, Math.PI), toon('#5a3420'), false, false); arch.position.set(0, 4.6, 6.62); hall.add(arch);
  for (let i = 0; i < 4; i++) { const st = box(12 - i * 1.2, 0.3, 1.2, trim); st.position.set(0, 0.15 + i * 0.3, 8.8 - i * 0.7); hall.add(st); }
  const ban = mesh(new THREE.PlaneGeometry(9, 1.3), toon('#ffffff', { map: word('UNIVERSITY', '#7a1a22', '#f6e6c0', 1024, 150, '700 104px Georgia, serif', 'u') }), false, false); ban.position.set(0, 13.2, 6.57); hall.add(ban);
  // side wings
  for (const s of [-1, 1]) { const wg = box(14, 10, 26, sm); wg.position.set(s * 30, 5, 7); hall.add(wg); const wr = prism(new THREE.Shape([new THREE.Vector2(-13.4, 0), new THREE.Vector2(0, 4), new THREE.Vector2(13.4, 0)]), 15, roofM); wr.position.set(s * 30, 10, 7); hall.add(wr);
    for (let i = 0; i < 6; i++) for (const fl of [0, 1]) { const wn = box(0.1, 2.6, 1.2, toon('#ffffff', { map: gw })); wn.position.set(s * 30 - s * 7.05, 2.8 + fl * 4.4, -2 + i * 3.6); hall.add(wn); } }
  // trees along the path and around the lawn
  for (let i = 0; i < 9; i++) for (const s of [-1, 1]) { const t = leafTree(r, 1.15 + r() * 0.25, ['#4e8e3a', '#5a9a3e', '#3e7e34'][i % 3]); t.position.set(s * (7 + r() * 1.5), 0, 6 - i * 7.5); g.add(t); }
  for (let i = 0; i < 26; i++) { const t = leafTree(r, 1.2 + r() * 0.6, ['#4e8e3a', '#5a9a3e', '#3e7e34', '#6aa246'][i % 4]); const s = i % 2 ? 1 : -1; t.position.set(s * (16 + r() * 40), 0, 10 - r() * 90); g.add(t); }
  for (let i = 0; i < 5; i++) { const b = bench(); b.position.set(i % 2 ? 4 : -4, 0, -6 - i * 8); b.rotation.y = i % 2 ? -Math.PI / 2 : Math.PI / 2; g.add(b); }
  for (let i = 0; i < 5; i++) { const lp = lampPost(); lp.position.set(i % 2 ? 5.2 : -5.2, 0, 2 - i * 9); lp.rotation.y = i % 2 ? -Math.PI / 2 : Math.PI / 2; g.add(lp); }
  // the four test boards on easels, far down the path (z = -44)
  const boards = BOARDS.map(([c, n], i) => { const e = new THREE.Group(); e.position.set(-4.95 + i * 3.3, 0, -44); g.add(e); const wood = toon('#7a4a2a');
    for (const s of [-1, 1]) { const l = box(0.1, 3.4, 0.1, wood); l.position.set(s * 0.95, 1.6, 0.25); l.rotation.z = -s * 0.08; e.add(l); } const bl = box(0.1, 3.0, 0.1, wood); bl.position.set(0, 1.5, -0.6); bl.rotation.x = 0.35; e.add(bl);
    const ledge = box(2.4, 0.1, 0.3, wood); ledge.position.set(0, 1.2, 0.36); e.add(ledge);
    const m = toon(c, { emissive: c, ei: 0.0 }); const pnl = rbox(2.4, 1.8, 0.1, 0.05, m); pnl.position.set(0, 2.2, 0.3); e.add(pnl); e.userData = { m, col: c, pnl }; return e; });
  // far: hills + clouds
  const hm = [toon('#6a9a44'), toon('#7aa84e')]; for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, d = 220 + r() * 80, R = 50 + r() * 40; const h = mesh(new THREE.SphereGeometry(1, 24, 12), hm[i % 2], false, true); h.scale.set(R * 1.6, R * 0.28, R); h.position.set(Math.cos(a) * d, -3, Math.sin(a) * d); g.add(h); }
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; const c = cloud(r, cm, 6 + r() * 5); c.position.set(Math.cos(a) * (150 + r() * 90), 55 + r() * 25, Math.sin(a) * (150 + r() * 90)); g.add(c); }
  // a brass telescope on a tripod (the professor looks through it)
  const scope = new THREE.Group(); scope.position.set(1.0, 0, 2.2); g.add(scope); const brass = toon('#c89a40', { emissive: '#6a4a10', ei: 0.25 });
  for (let i = 0; i < 3; i++) { const l = cyl(0.03, 0.03, 1.5, toon('#5a3a22'), 6); const a = i / 3 * Math.PI * 2; l.position.set(Math.cos(a) * 0.25, 0.7, Math.sin(a) * 0.25); l.rotation.set(Math.sin(a) * 0.3, 0, -Math.cos(a) * 0.3); scope.add(l); }
  const tube = new THREE.Group(); tube.position.y = 1.45; tube.rotation.x = -(Math.PI / 2 - 0.05); scope.add(tube); const t1 = cyl(0.12, 0.09, 1.1, brass, 14); tube.add(t1); const t2 = cyl(0.13, 0.13, 0.12, toon('#2a2a2e'), 14); t2.position.y = -0.58; tube.add(t2);
  g.userData = { boards, hall, scope }; return g; }
