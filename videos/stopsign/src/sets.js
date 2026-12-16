import * as THREE from 'three';
import { toon, flat, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';
import { box, cyl, rbox, v, tex, prism, cloud, pine, bareTree, brick, roadTex, walkTex, makeCar, makeWheel2, rollWheels, makeStar, makeArrow, makeBubble, makeHeart, lampPost } from './lib.js';
export { makeStar, makeArrow, makeBubble, makeHeart, makeCar, rollWheels };

// ======================= STOP SIGN SHORT =======================
export const TOWN = new THREE.Vector3(0, 0, 0), RAIL = new THREE.Vector3(400, 0, 0), ROOM = new THREE.Vector3(800, 0, 0), COUNTRY = new THREE.Vector3(1200, 0, 0);
export const SRED = '#c8141e', SYEL = '#f2c218';

// ---------- sign faces: shape outline + text drawn on a canvas, transparent outside the shape ----------
function shapePath(g, kind, c, R) { g.beginPath();
  if (kind === 'oct') for (let i = 0; i < 8; i++) { const a = (i + 0.5) / 8 * Math.PI * 2; g.lineTo(c + Math.cos(a) * R, c + Math.sin(a) * R); }
  else if (kind === 'circle') g.arc(c, c, R, 0, Math.PI * 2);
  else if (kind === 'diamond') { g.moveTo(c, c - R); g.lineTo(c + R, c); g.lineTo(c, c + R); g.lineTo(c - R, c); }
  else if (kind === 'square') { const s = R * 0.86; g.roundRect(c - s, c - s, s * 2, s * 2, R * 0.08); }
  g.closePath(); }
export function faceTex(kind, bg, fg, text, k = '') { return tex('sign' + kind + bg + fg + text + k, 512, 512, (g, w) => { g.clearRect(0, 0, w, w); const c = w / 2;
  shapePath(g, kind, c, 250); g.fillStyle = fg; g.fill(); shapePath(g, kind, c, 234); g.fillStyle = bg; g.fill(); shapePath(g, kind, c, 222); g.lineWidth = 6; g.strokeStyle = fg; if (kind !== 'oct' || bg !== SRED) g.stroke();
  if (kind === 'circle' && text === 'RXR') { g.strokeStyle = fg; g.lineWidth = 26; g.beginPath(); g.moveTo(c - 150, c - 150); g.lineTo(c + 150, c + 150); g.moveTo(c + 150, c - 150); g.lineTo(c - 150, c + 150); g.stroke(); g.fillStyle = fg; g.font = '900 120px Nunito, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('R', c - 120, c); g.fillText('R', c + 120, c); return; }
  if (kind === 'diamond' && text === 'CURVE') { g.strokeStyle = fg; g.lineWidth = 34; g.lineCap = 'round'; g.beginPath(); g.moveTo(c - 30, c + 140); g.bezierCurveTo(c - 30, c + 20, c + 60, c + 10, c + 40, c - 80); g.stroke(); g.beginPath(); g.moveTo(c - 20, c - 70); g.lineTo(c + 45, c - 150); g.lineTo(c + 95, c - 60); g.closePath(); g.fillStyle = fg; g.fill(); return; }
  const lines = text.split('\n'); let fs = lines.length > 1 ? 92 : 150; g.font = `900 ${fs}px Nunito, sans-serif`; const mw = Math.max(...lines.map(l => g.measureText(l).width)); const lim = kind === 'diamond' ? 250 : 360; if (mw > lim) { fs = Math.floor(fs * lim / mw); g.font = `900 ${fs}px Nunito, sans-serif`; }
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; lines.forEach((l, i) => g.fillText(l, c, c + (i - (lines.length - 1) / 2) * fs * 1.05 + 6)); }); }
function shape3(kind, R) { const s = new THREE.Shape();
  if (kind === 'oct') for (let i = 0; i < 8; i++) { const a = -((i + 0.5) / 8 * Math.PI * 2); i ? s.lineTo(Math.cos(a) * R, Math.sin(a) * R) : s.moveTo(Math.cos(a) * R, Math.sin(a) * R); }
  else if (kind === 'circle') s.absarc(0, 0, R, 0, Math.PI * 2, false);
  else if (kind === 'diamond') { s.moveTo(0, -R); s.lineTo(R, 0); s.lineTo(0, R); s.lineTo(-R, 0); s.lineTo(0, -R); }
  else { const q = R * 0.86; s.moveTo(-q, -q); s.lineTo(q, -q); s.lineTo(q, q); s.lineTo(-q, q); s.lineTo(-q, -q); }
  return s; }
// sign on a post; face toward +z. o: {kind, bg, fg, text, size (face width), h (centre height)}
export function makeSign(o) { const g = new THREE.Group(); const S = o.size || 0.9, Hc = o.h ?? 2.4; const metal = toon('#9aa0a8');
  if (o.post !== false) { const p = cyl(0.045, 0.045, Hc + 0.2, metal, 8); p.position.y = (Hc + 0.2) / 2; g.add(p); }
  const back = prism(shape3(o.kind, S / 2 * 0.995), 0.03, toon('#aab0b8')); back.position.set(0, Hc, 0.05); g.add(back);
  const fm = toon('#ffffff', { map: faceTex(o.kind, o.bg, o.fg, o.text, o.k || ''), transparent: true, emissive: '#ffffff', ei: 0.12 });
  const face = mesh(new THREE.PlaneGeometry(S * 512 / 500, S * 512 / 500), fm, false, false); face.position.set(0, Hc, 0.075); face.userData.noInk = true; g.add(face);
  g.userData = { face, fm, back, S, Hc }; return g; }
// swap the face of an existing sign
export function setFace(sign, kind, bg, fg, text, k = '') { sign.userData.fm.map = faceTex(kind, bg, fg, text, k); }

// ---------- buildings ----------
const facade = (base, rep, k) => tex('fac' + base + k, 256, 256, (g, w, h) => { const r = rng(5 + k.length); g.fillStyle = base; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 12) for (let x = -(y / 12 % 2) * 12; x < w; x += 24) { const l = 0.86 + r() * 0.2; g.fillStyle = `rgba(0,0,0,${0.1 * (1.2 - l)})`; g.fillRect(x, y, 23, 11); g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(x, y + 10, 24, 2); } }, rep);
const winT = lit => tex('swin' + lit, 128, 192, (g, w, h) => { g.fillStyle = '#efe6d4'; g.fillRect(0, 0, w, h); const gr = g.createLinearGradient(0, 0, 0, h); if (lit) { gr.addColorStop(0, '#ffe0a0'); gr.addColorStop(1, '#ffb860'); } else { gr.addColorStop(0, '#6a8aaa'); gr.addColorStop(1, '#2e4258'); } g.fillStyle = gr; g.fillRect(10, 10, w - 20, h - 20); g.fillStyle = '#efe6d4'; g.fillRect(w / 2 - 4, 10, 8, h - 20); g.fillRect(10, h * 0.45, w - 20, 7); });
const shopSign = (t, bg, fg) => tex('ttxtshop' + t, 512, 128, (g, w, h) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.fillStyle = fg; g.font = '900 72px Georgia, serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(t, w / 2, h / 2 + 4); });
function building(r, w, h, d, col, name, awn) { const g = new THREE.Group(); const m = toon('#ffffff', { map: facade(col, [w / 3, h / 3], name) }); const b = box(w, h, d, m); b.position.y = h / 2; g.add(b);
  const cor = box(w + 0.4, 0.5, d + 0.4, toon('#e8e0d0')); cor.position.y = h + 0.25; g.add(cor); const base = box(w + 0.1, 0.6, d + 0.1, toon('#8a8078')); base.position.y = 0.3; g.add(base);
  for (let fl = 1; fl * 3.2 + 1.5 < h; fl++) for (let x = -w / 2 + 1.4; x < w / 2 - 0.9; x += 2.2) { const wn = box(1.1, 1.6, 0.08, toon('#ffffff', { map: winT(r() > 0.6) })); wn.position.set(x, fl * 3.2 + 0.9, d / 2 + 0.04); g.add(wn); const s = box(1.3, 0.12, 0.2, toon('#e8e0d0')); s.position.set(x, fl * 3.2, d / 2 + 0.1); g.add(s); }
  if (name) { const sw = box(w - 1, 2.2, 0.1, toon('#ffffff', { map: winT(true) })); sw.position.set(0, 1.6, d / 2 + 0.04); g.add(sw); const sg = mesh(new THREE.PlaneGeometry(w - 1.2, 0.7), toon('#ffffff', { map: shopSign(name, '#2a3a2a', '#f4d890') }), false, false); sg.position.set(0, 3.1, d / 2 + 0.08); g.add(sg);
    if (awn) { const a = box(w - 0.6, 0.1, 1.4, toon(awn)); a.position.set(0, 2.85, d / 2 + 0.7); a.rotation.x = 0.25; g.add(a); } }
  return g; }

// ---------- vehicles ----------
// 1910s motor car: open black tourer with thin spoked wheels, front +z
export function makeOldCar(col = '#1e1e22') { const g = new THREE.Group(); const body = toon(col), brass = toon('#d8a840', { emissive: '#8a6010', ei: 0.3 }), seat = toon('#6a3a22'), BK = toon('#141416');
  const b = rbox(1.5, 0.6, 3.0, 0.1, body); b.position.set(0, 0.95, -0.2); g.add(b); const hood = rbox(1.0, 0.55, 1.1, 0.12, body); hood.position.set(0, 1.05, 1.55); g.add(hood);
  const rad = rbox(1.05, 0.75, 0.12, 0.06, brass); rad.position.set(0, 1.12, 2.12); g.add(rad); for (const s of [-1, 1]) { const l = cyl(0.13, 0.11, 0.22, brass, 12); l.rotation.x = Math.PI / 2; l.position.set(s * 0.62, 1.35, 2.15); g.add(l); const ln = cyl(0.1, 0.1, 0.02, toon('#fffbe8', { emissive: '#fff0c0', ei: 0.8 }), 12); ln.rotation.x = Math.PI / 2; ln.position.set(s * 0.62, 1.35, 2.27); g.add(ln); }
  for (const z of [0.3, -1.1]) { const st = rbox(1.3, 0.55, 0.5, 0.12, seat); st.position.set(0, 1.45, z - 0.2); g.add(st); }
  const ws = box(1.3, 0.6, 0.03, toon('#cfe6f4', { emissive: '#ffffff', ei: 0.2, transparent: true, opacity: 0.35, depthWrite: false })); ws.position.set(0, 1.7, 0.95); ws.userData.noInk = true; g.add(ws); const wf = box(1.34, 0.05, 0.05, brass); wf.position.set(0, 2.0, 0.95); g.add(wf);
  const sw = mesh(new THREE.TorusGeometry(0.2, 0.025, 6, 18), BK); sw.position.set(0.35, 1.6, 0.65); sw.rotation.x = -1.0; g.add(sw);
  for (const s of [-1, 1]) { const fd = box(0.3, 0.05, 3.9, body); fd.position.set(s * 0.82, 0.62, 0.2); g.add(fd); }
  const wheels = []; for (const z of [1.45, -1.25]) for (const s of [-1, 1]) { const w = new THREE.Group(); w.position.set(s * 0.82, 0.48, z); g.add(w); const spin = new THREE.Group(); w.add(spin);
    const t = mesh(new THREE.TorusGeometry(0.42, 0.07, 8, 24), BK); t.rotation.y = Math.PI / 2; spin.add(t); for (let i = 0; i < 6; i++) { const sp = cyl(0.02, 0.02, 0.84, toon('#c8a060'), 4); sp.rotation.x = i / 6 * Math.PI; spin.add(sp); } const hub = cyl(0.08, 0.08, 0.12, brass, 10); hub.rotation.z = Math.PI / 2; spin.add(hub); wheels.push({ w, spin, R: 0.48 }); }
  g.userData = { wheels }; return g; }
// 1950s car with fins, front +z
export function makeFinCar(col = '#7ac8c0') { const g = new THREE.Group(); const body = toon(col), white = toon('#f4f2ec'), chrome = toon('#e4e8ee', { emissive: '#7a8088', ei: 0.35 }), glass = toon('#2c4058', { emissive: '#3a5a78', ei: 0.3 });
  const b = rbox(2.1, 0.7, 5.2, 0.28, body); b.position.y = 0.8; g.add(b); const cab = rbox(1.8, 0.62, 2.4, 0.3, white); cab.position.set(0, 1.42, -0.3); g.add(cab);
  for (const s of [-1, 1]) { const w = box(0.04, 0.42, 2.0, glass); w.position.set(s * 0.9, 1.44, -0.3); g.add(w); const fin = box(0.1, 0.45, 1.2, body); fin.position.set(s * 0.95, 1.25, -2.0); fin.rotation.x = -0.35; g.add(fin); const tl = cyl(0.1, 0.1, 0.06, toon('#ff2a1a', { emissive: '#ff1a10', ei: 0.6 }), 10); tl.rotation.x = Math.PI / 2; tl.position.set(s * 0.8, 0.95, -2.62); g.add(tl);
    const hl = cyl(0.17, 0.17, 0.06, toon('#fffbe8', { emissive: '#fff4c8', ei: 1.2 }), 14); hl.rotation.x = Math.PI / 2; hl.position.set(s * 0.72, 0.9, 2.6); g.add(hl); }
  const ws = box(1.7, 0.5, 0.05, glass); ws.position.set(0, 1.42, 0.92); ws.rotation.x = -0.4; g.add(ws); const bp = rbox(2.2, 0.2, 0.25, 0.08, chrome); bp.position.set(0, 0.55, 2.62); g.add(bp); const bp2 = bp.clone(); bp2.position.z = -2.62; g.add(bp2);
  const gr = box(1.4, 0.3, 0.05, chrome); gr.position.set(0, 0.85, 2.61); g.add(gr);
  const wheels = []; for (const z of [1.6, -1.6]) for (const s of [-1, 1]) { const w = makeWheel2(0.4, 0.28, '#f4f2ec'); w.w.position.set(s * 0.92, 0.4, z); g.add(w.w); wheels.push(w); }
  g.userData = { wheels }; return g; }
// steam train: locomotive + 2 cars, front +x, rails along x
export function makeTrain() { const g = new THREE.Group(); const blk = toon('#1e1e24'), red = toon('#b8241e'), brass = toon('#d8a840', { emissive: '#8a6010', ei: 0.3 }), wood = toon('#7a3a22');
  const loco = new THREE.Group(); g.add(loco); const boil = cyl(0.95, 0.95, 5.2, blk, 22); boil.rotation.z = Math.PI / 2; boil.position.set(1.2, 2.25, 0); loco.add(boil);
  const front = cyl(0.98, 0.98, 0.2, toon('#3a3a44'), 22); front.rotation.z = Math.PI / 2; front.position.set(3.85, 2.25, 0); loco.add(front); const lamp = cyl(0.28, 0.25, 0.35, brass, 14); lamp.rotation.z = Math.PI / 2; lamp.position.set(4.0, 3.15, 0); loco.add(lamp); const ln = cyl(0.2, 0.2, 0.04, toon('#fffbe8', { emissive: '#fff4c8', ei: 1.5 }), 14); ln.rotation.z = Math.PI / 2; ln.position.set(4.18, 3.15, 0); loco.add(ln);
  const st = cyl(0.35, 0.22, 1.3, blk, 14); st.position.set(3.0, 3.6, 0); loco.add(st); const dm = mesh(new THREE.SphereGeometry(0.45, 14, 10, 0, 6.29, 0, Math.PI / 2), brass); dm.position.set(1.4, 3.15, 0); loco.add(dm);
  const cab = box(2.0, 2.4, 2.4, red); cab.position.set(-2.2, 2.6, 0); loco.add(cab); const rf = box(2.4, 0.15, 2.7, blk); rf.position.set(-2.2, 3.88, 0); loco.add(rf); for (const s of [-1, 1]) { const w = box(0.9, 0.8, 0.05, toon('#f4d890', { emissive: '#ffd080', ei: 0.5 })); w.position.set(-2.0, 3.0, s * 1.22); loco.add(w); }
  const fr = box(7.2, 0.5, 2.0, toon('#2a2a30')); fr.position.set(0.4, 1.05, 0); loco.add(fr); const cc = mesh(new THREE.ConeGeometry(0.9, 1.0, 4), red); cc.rotation.z = -Math.PI / 2; cc.rotation.x = Math.PI / 4; cc.scale.set(1, 1, 0.5); cc.position.set(4.3, 0.8, 0); loco.add(cc);
  const wheels = []; for (const x of [-2.4, -0.6, 1.0, 2.6]) for (const s of [-1, 1]) { const w = new THREE.Group(); w.position.set(x, 0.75, s * 0.95); loco.add(w); const spin = new THREE.Group(); w.add(spin); const R = x > 2 ? 0.55 : 0.75; w.position.y = R; const t = cyl(R, R, 0.18, red, 20); t.rotation.x = Math.PI / 2; spin.add(t); const rim = mesh(new THREE.TorusGeometry(R, 0.06, 6, 20), blk); spin.add(rim); for (let i = 0; i < 4; i++) { const sp = box(R * 1.8, 0.07, 0.2, blk); sp.rotation.z = i / 4 * Math.PI; spin.add(sp); } wheels.push({ w, spin, R }); }
  for (let k = 0; k < 2; k++) { const car = new THREE.Group(); car.position.x = -8.6 - k * 7.4; g.add(car); const b = box(6.8, 2.6, 2.6, k ? toon('#2a5a3a') : wood); b.position.y = 2.4; car.add(b); const rf2 = box(7.0, 0.18, 2.8, blk); rf2.position.y = 3.8; car.add(rf2);
    for (let i = 0; i < 5; i++) for (const s of [-1, 1]) { const w = box(0.8, 0.8, 0.05, toon('#f4d890', { emissive: '#ffd080', ei: 0.4 })); w.position.set(-2.6 + i * 1.3, 2.7, s * 1.31); car.add(w); }
    for (const x of [-2.4, 2.4]) for (const s of [-1, 1]) { const w = new THREE.Group(); w.position.set(x, 0.55, s * 0.95); car.add(w); const spin = new THREE.Group(); w.add(spin); const t = cyl(0.55, 0.55, 0.16, blk, 16); t.rotation.x = Math.PI / 2; spin.add(t); wheels.push({ w, spin, R: 0.55 }); } }
  g.userData = { wheels }; return g; }

// ---------- intersection town (used for 1915, 1924 and today) ----------
export function makeTown() { const g = new THREE.Group(); g.position.copy(TOWN); const r = rng(55);
  const ground = mesh(new THREE.PlaneGeometry(1200, 1200), toon('#7aa04a'), false, true); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.04; g.add(ground);
  const roadM = toon('#ffffff', { map: roadTex([40, 1]) });
  for (const ry of [0, Math.PI / 2]) { const rd = mesh(new THREE.PlaneGeometry(400, 8.4), roadM, false, true); rd.rotation.x = -Math.PI / 2; rd.rotation.z = ry; rd.position.y = ry ? 0.004 : 0.0; g.add(rd); }
  for (const ry of [0, Math.PI / 2]) for (const s of [-1, 1]) for (const half of [-1, 1]) { const len = 195; const sw = box(len, 0.16, 3.0, toon('#ffffff', { map: walkTex([len / 2, 1]) }), false, true); const off = half * (7.2 + len / 2); /* starts at the corner square's edge: no coplanar overlap (Cycles shaded it black) */ if (ry) { sw.rotation.y = ry; sw.position.set(s * 5.7, 0.08, off); } else sw.position.set(off, 0.08, s * 5.7); g.add(sw); }
  // corner sidewalk squares
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const c = box(3.0, 0.16, 3.0, toon('#ffffff', { map: walkTex([1, 1]) }), false, true); c.position.set(sx * 5.7, 0.08, sz * 5.7); g.add(c); }
  // stop lines + crosswalk stripes
  for (const [x, z, ry] of [[-6.5, 2.1, 0], [6.5, -2.1, 0], [2.1, 6.5, Math.PI / 2], [-2.1, -6.5, Math.PI / 2]]) { const l = box(0.4, 0.012, 3.9, toon('#f2f0ea')); l.position.set(x, 0.008, z); l.rotation.y = ry; g.add(l); }
  for (const ry of [0, Math.PI / 2]) for (const s of [-1, 1]) for (let i = -3; i <= 3; i++) { const st = box(0.5, 0.01, 2.2, toon('#f2f0ea')); if (ry) st.position.set(s * 5.2, 0.006, i * 1.1); else st.position.set(i * 1.1, 0.006, s * 5.2); st.rotation.y = ry ? Math.PI / 2 : 0; if (ry) { st.rotation.y = 0; st.scale.set(4.4, 1, 0.23); } g.add(st); }
  const cols = ['#b8604a', '#c89a6a', '#9a5a4a', '#d8c09a', '#8a6a5a', '#c8785a', '#a88a6a'], names = ['GROCER', 'HATS', 'BAKERY', 'HARDWARE', 'DINER', 'BANK', 'BOOKS', 'DRUGS'], awns = ['#c83a3a', '#2a6a4a', '#e0a020', '#2a4a8a'];
  let k = 0; for (const sx of [-1, 1]) for (const sz of [-1, 1]) for (let i = 0; i < 5; i++) { const w = 7 + r() * 3, h = 7 + r() * 8, d = 9; const along = 9 + i * 9.5; const name = i < 2 ? names[k++ % names.length] : '';
    const bA = building(r, w, h, d, cols[(i + k) % cols.length], name, awns[(i + k) % 4]); bA.position.set(sx * (7.6 + w / 2 + i * 10.5), 0.16, sz * (7.4 + d / 2)); bA.rotation.y = sz > 0 ? Math.PI : 0; g.add(bA);
    const bB = building(r, w, h + r() * 3, d, cols[(i * 3 + k) % cols.length], '', null); bB.position.set(sx * (7.4 + d / 2), 0.16, sz * (16.8 + w / 2 + i * 10.5)); bB.rotation.y = sx > 0 ? -Math.PI / 2 : Math.PI / 2; g.add(bB); }
  for (let i = 0; i < 12; i++) { const t = r() > 0.5 ? bareTree(r, 1.2) : pine(r, 1.4); t.visible = false; }
  const lamps = []; for (const [x, z, ry] of [[-6.8, 12, 0], [6.8, -12, Math.PI], [12, 6.8, -Math.PI / 2], [-12, -6.8, Math.PI / 2]]) { const lp = lampPost(); lp.position.set(x, 0.16, z); lp.rotation.y = ry; g.add(lp); lamps.push(lp); }
  // far: hills + clouds
  const hm = [toon('#7aa04a'), toon('#8ab05a'), toon('#6a9040')]; for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2, d = 230 + r() * 80, R = 50 + r() * 40; const h = mesh(new THREE.SphereGeometry(1, 24, 12), hm[i % 3], false, true); h.scale.set(R * 1.6, R * (0.25 + r() * 0.15), R); h.position.set(Math.cos(a) * d, -3, Math.sin(a) * d); g.add(h); }
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; const c = cloud(r, cm, 5 + r() * 5); c.position.set(Math.cos(a) * (130 + r() * 90), 45 + r() * 25, Math.sin(a) * (130 + r() * 90)); g.add(c); }
  // the corner sign at the NE corner (+x, +z side), facing traffic coming along -x... facing +x? traffic on z-road heading -z faces +z
  const sign = makeSign({ kind: 'oct', bg: SRED, fg: '#ffffff', text: 'STOP', size: 0.95, h: 2.35 }); sign.position.set(4.9, 0.16, 7.0); g.add(sign);
  const sign2 = makeSign({ kind: 'oct', bg: SRED, fg: '#ffffff', text: 'STOP', size: 0.95, h: 2.35, k: 'b' }); sign2.position.set(-4.9, 0.16, -7.0); sign2.rotation.y = Math.PI; g.add(sign2);
  g.userData = { sign, sign2, lamps }; return g; }

// ---------- railroad crossing on a country road ----------
export function makeRail() { const g = new THREE.Group(); g.position.copy(RAIL); const r = rng(81);
  const ground = mesh(new THREE.PlaneGeometry(1200, 1200), toon('#8ab04e'), false, true); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.04; g.add(ground);
  const rd = mesh(new THREE.PlaneGeometry(7, 400), toon('#ffffff', { map: roadTex([1, 40]) }), false, true); rd.rotation.x = -Math.PI / 2; g.add(rd);
  const bed = box(400, 0.3, 4.2, toon('#9a8a78')); bed.position.set(0, 0.0, 0); g.add(bed);
  for (let x = -200; x <= 200; x += 1.1) { const t = box(0.3, 0.12, 3.2, toon('#6a4a30')); t.position.set(x, 0.18, 0); g.add(t); } for (const s of [-1, 1]) { const rl = box(400, 0.16, 0.14, toon('#8a8e94')); rl.position.set(0, 0.32, s * 0.75); g.add(rl); }
  // crossbucks + the round advance sign
  for (const s of [-1, 1]) { const cb = new THREE.Group(); cb.position.set(s * 4.3, 0, s * 3.4); cb.rotation.y = s > 0 ? Math.PI : 0; g.add(cb); const p = cyl(0.06, 0.06, 3.8, toon('#f2f0ea'), 8); p.position.y = 1.9; cb.add(p);
    for (const a of [-1, 1]) { const bl = box(1.8, 0.34, 0.05, toon('#ffffff', { map: tex('ttxtRAILROAD', 512, 96, (q, w, h) => { q.fillStyle = '#fff'; q.fillRect(0, 0, w, h); q.strokeStyle = '#111'; q.lineWidth = 8; q.strokeRect(4, 4, w - 8, h - 8); q.fillStyle = '#111'; q.font = '900 64px Nunito'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.fillText('RAILROAD', w / 2, h / 2 + 3); }) })); bl.position.set(0, 3.4, 0.06); bl.rotation.z = a * 0.6; cb.add(bl); } }
  const round = makeSign({ kind: 'circle', bg: SYEL, fg: '#111111', text: 'RXR', size: 1.15, h: 2.3 }); round.position.set(4.2, 0, 16); g.add(round);
  for (let i = 0; i < 40; i++) { const t = r() > 0.5 ? pine(r, 1.3 + r() * 0.6) : bareTree(r, 1.2 + r() * 0.4); const sx = r() > 0.5 ? 1 : -1; t.position.set(sx * (12 + r() * 60), 0, -60 + r() * 140); if (Math.abs(t.position.z) < 6) t.position.z += 12; g.add(t); }
  const hm = [toon('#7aa04a'), toon('#8ab05a')]; for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, d = 200 + r() * 80, R = 50 + r() * 40; const h = mesh(new THREE.SphereGeometry(1, 24, 12), hm[i % 2], false, true); h.scale.set(R * 1.6, R * 0.3, R); h.position.set(Math.cos(a) * d, -3, Math.sin(a) * d); g.add(h); }
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; const c = cloud(r, cm, 5 + r() * 5); c.position.set(Math.cos(a) * (130 + r() * 90), 45 + r() * 25, Math.sin(a) * (130 + r() * 90)); g.add(c); }
  g.userData = { round }; return g; }

// ---------- 1923 engineers' meeting room with a shape board ----------
const woodT = rep => tex('swood', 256, 256, (g, w, h) => { const r = rng(31); for (let x = 0; x < w; x += 32) { const l = 0.85 + r() * 0.2; g.fillStyle = `rgb(${Math.round(150 * l)},${Math.round(100 * l)},${Math.round(62 * l)})`; g.fillRect(x, 0, 32, h); g.fillStyle = 'rgba(40,20,10,0.5)'; g.fillRect(x, 0, 2, h); } }, rep);
export function makeRoom() { const g = new THREE.Group(); g.position.copy(ROOM); const r = rng(5);
  const fl = mesh(new THREE.PlaneGeometry(16, 20), toon('#ffffff', { map: woodT([6, 8]) }), false, true); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const wall = toon('#e8d4ac'); for (const [x, z, w, ry] of [[0, -5, 16, 0], [-8, 3, 16, Math.PI / 2], [8, 3, 16, -Math.PI / 2]]) { const p = mesh(new THREE.PlaneGeometry(w, 6), wall, false, true); p.position.set(x, 3, z); p.rotation.y = ry; g.add(p); const wn = mesh(new THREE.PlaneGeometry(w, 1.1), toon('#ffffff', { map: woodT([6, 1]) }), false, true); wn.position.set(x, 0.55, z); wn.rotation.y = ry; wn.translateZ(0.02); g.add(wn); }
  const ceil = mesh(new THREE.PlaneGeometry(16, 16), toon('#efe2c8'), false, false); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 6, 3); g.add(ceil);
  // chalkboard with title + 1923
  const cb = box(8.6, 3.8, 0.1, toon('#6a4a2a')); cb.position.set(0, 3.0, -4.95); g.add(cb);
  const board = mesh(new THREE.PlaneGeometry(8.2, 3.4), toon('#ffffff', { map: tex('ttxtboard', 1024, 425, (q, w, h) => { q.fillStyle = '#2e4a3a'; q.fillRect(0, 0, w, h); q.fillStyle = 'rgba(255,255,255,0.08)'; for (let i = 0; i < 40; i++) q.fillRect(Math.random() * w, Math.random() * h, 60, 3); }) }), false, false); board.position.set(0, 3.0, -4.89); g.add(board);
  const ban = mesh(new THREE.PlaneGeometry(3.6, 1.05), toon('#ffffff', { map: tex('ttxtbanner', 720, 210, (q, w, h) => { q.fillStyle = '#7a2a1e'; q.fillRect(0, 0, w, h); q.strokeStyle = '#f2d08a'; q.lineWidth = 8; q.strokeRect(6, 6, w - 12, h - 12); q.fillStyle = '#f8ecd0'; q.font = '700 72px Georgia, serif'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.fillText('MORE CORNERS', w / 2, 66); q.fillText('= MORE DANGER', w / 2, 148); }), emissive: '#ffffff', ei: 0.1 }), false, false); ban.position.set(0, 5.3, -4.9); g.add(ban);
  // shape cards on the board: circle, octagon, diamond, square (left = most corners)
  const kinds = [['circle', SYEL, '#111', 'RXR'], ['oct', SRED, '#fff', 'STOP'], ['diamond', SYEL, '#111', 'CURVE'], ['square', '#f4f2ec', '#111', 'INFO']];
  const cards = kinds.map(([k, bg, fg, t], i) => { const s = makeSign({ kind: k, bg, fg, text: t, size: 1.3, h: 0, post: false, k: 'room' }); s.position.set(-2.85 + i * 1.9, 2.75, -4.88); g.add(s); return s; });
  const meter = mesh(new THREE.PlaneGeometry(7.6, 0.3), toon('#ffffff', { map: tex('dangerbar', 512, 32, (q, w, h) => { const gr = q.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, '#e82a1a'); gr.addColorStop(0.5, '#f0b020'); gr.addColorStop(1, '#3aa060'); q.fillStyle = gr; q.fillRect(0, 0, w, h); }) }), false, false); meter.position.set(0, 1.55, -4.86); g.add(meter);
  // table + chairs + papers + lamps + window
  const tbl = rbox(6.6, 0.14, 2.2, 0.05, toon('#6a4228')); tbl.position.set(0, 1.42, 0.8); g.add(tbl); for (const [x, z] of [[-3, -0.1], [3, -0.1], [-3, 1.7], [3, 1.7]]) { const lg = box(0.14, 1.4, 0.14, toon('#4a2c18')); lg.position.set(x, 0.7, z); g.add(lg); }
  for (let i = 0; i < 6; i++) { const p = box(0.45, 0.01, 0.6, toon('#f4f0e2')); p.position.set(-2.5 + i, 1.5, 0.6 + (r() - 0.5) * 0.4); p.rotation.y = (r() - 0.5) * 0.6; g.add(p); }
  const roll = cyl(0.08, 0.08, 1.4, toon('#e8dcc0'), 10); roll.rotation.z = Math.PI / 2; roll.position.set(1.8, 1.58, 1.4); g.add(roll);
  for (const x of [-2.4, 2.4]) { const c = cyl(0.02, 0.02, 1.4, toon('#2a1a10'), 6); c.position.set(x, 5.3, 0.8); g.add(c); const sd = mesh(new THREE.ConeGeometry(0.6, 0.45, 16, 1, true), toon('#2e6a4a', { side: THREE.DoubleSide })); sd.position.set(x, 4.5, 0.8); g.add(sd); const b = mesh(new THREE.SphereGeometry(0.16, 10, 8), toon('#fff4d0', { emissive: '#ffe8b0', ei: 1.2 })); b.position.set(x, 4.35, 0.8); g.add(b); }
  const win = mesh(new THREE.PlaneGeometry(3.6, 2.6), toon('#ffffff', { map: tex('roomwin', 256, 192, (q, w, h) => { const gr = q.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#9cc0e0'); gr.addColorStop(1, '#e8e0c8'); q.fillStyle = gr; q.fillRect(0, 0, w, h); q.fillStyle = '#9a8a7a'; for (let i = 0; i < 8; i++) q.fillRect(i * 34, h - 50 - (i * 37 % 60), 28, 120); }), emissive: '#ffffff', ei: 0.5 }), false, false); win.position.set(-7.95, 3.2, 1.0); win.rotation.y = Math.PI / 2; win.userData.noInk = true; g.add(win);
  const sh = box(2.2, 3.4, 0.6, toon('#5a3a22')); sh.position.set(6.4, 1.7, -4.4); g.add(sh); for (let k2 = 0; k2 < 4; k2++) for (let b = 0; b < 8; b++) { const bk = box(0.2, 0.5 + r() * 0.2, 0.4, toon(['#7a2a2a', '#2a4a6a', '#3a5a3a', '#c8a050'][Math.floor(r() * 4)])); bk.position.set(5.55 + b * 0.24, 0.5 + k2 * 0.8, -4.2); g.add(bk); }
  g.userData = { cards, meter }; return g; }

// ---------- country road: winding curve (diamond) + info square ----------
export function makeCountry() { const g = new THREE.Group(); g.position.copy(COUNTRY); const r = rng(91);
  const ground = mesh(new THREE.PlaneGeometry(1200, 1200), toon('#8ab04e'), false, true); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.04; g.add(ground);
  // road follows z with an S-bend ahead: x = 6 sin(z/14) for z < 0
  const pts = []; for (let z = 60; z >= -160; z -= 2) pts.push(new THREE.Vector3(z < 0 ? 7 * Math.sin(-z / 16) : 0, 0, z));
  const curve = new THREE.CatmullRomCurve3(pts); const N = 220; const pos = [], uv = [], idx = [];
  for (let i = 0; i <= N; i++) { const t = i / N, p = curve.getPointAt(t), d = curve.getTangentAt(t); const n = new THREE.Vector3(-d.z, 0, d.x).normalize(); for (const s of [-1, 1]) { const q = p.clone().addScaledVector(n, s * 3.6); pos.push(q.x, 0.01, q.z); uv.push(s > 0 ? 1 : 0, t * 60); } if (i) { const a = (i - 1) * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }  // upward-facing winding (normals match faces in Blender)
  const rg = new THREE.BufferGeometry(); rg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); rg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); rg.setIndex(idx); rg.computeVertexNormals();
  const rm = toon('#ffffff', { map: roadTex([1, 1]) }); rm.map = rm.map.clone(); rm.map.wrapS = rm.map.wrapT = THREE.RepeatWrapping; rm.map.needsUpdate = true; const road = mesh(rg, rm, false, true); g.add(road);
  const diamond = makeSign({ kind: 'diamond', bg: SYEL, fg: '#111111', text: 'CURVE', size: 1.2, h: 2.4 }); diamond.position.set(4.6, 0, 4); g.add(diamond);
  const info = makeSign({ kind: 'square', bg: '#f4f2ec', fg: '#111111', text: 'DETROIT\n12 MILES', size: 1.3, h: 2.4 }); info.position.set(-4.6, 0, 12); info.rotation.y = 0; g.add(info);
  for (let i = 0; i < 60; i++) { const t = r() > 0.4 ? pine(r, 1.2 + r() * 0.8) : bareTree(r, 1.2 + r() * 0.5); const z = -150 + r() * 200; const cx = z < 0 ? 7 * Math.sin(-z / 16) : 0; const sx = r() > 0.5 ? 1 : -1; t.position.set(cx + sx * (8 + r() * 40), 0, z); g.add(t); }
  const hm = [toon('#7aa04a'), toon('#8ab05a')]; for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, d = 200 + r() * 80, R = 50 + r() * 40; const h = mesh(new THREE.SphereGeometry(1, 24, 12), hm[i % 2], false, true); h.scale.set(R * 1.6, R * 0.32, R); h.position.set(Math.cos(a) * d, -3, Math.sin(a) * d); g.add(h); }
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; const c = cloud(r, cm, 5 + r() * 5); c.position.set(Math.cos(a) * (130 + r() * 90), 45 + r() * 25, Math.sin(a) * (130 + r() * 90)); g.add(c); }
  g.userData = { diamond, info, curve }; return g; }
