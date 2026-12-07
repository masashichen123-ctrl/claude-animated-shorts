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

export function signTex(text, bg, fg, w = 512, h = 128, font = 64, serif = true) { return tex('sign' + text + bg + fg + w, w, h, (g) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = fg; g.lineWidth = Math.max(4, h / 16); g.strokeRect(h / 16, h / 16, w - h / 8, h - h / 8); g.fillStyle = fg; g.font = `bold ${font}px ${serif ? 'Georgia, serif' : 'Nunito, sans-serif'}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, w / 2, h / 2 + 4); }); }
const asphalt = rep => tex('asph', 256, 256, (g, w, h) => { g.fillStyle = '#4a4a4e'; g.fillRect(0, 0, w, h); const r = rng(41); for (let i = 0; i < 6000; i++) { const l = 55 + r() * 45; g.fillStyle = `rgba(${l},${l},${l + 4},0.5)`; g.fillRect(r() * w, r() * h, 2, 2); } }, rep);
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
const rbox = (w, h, d, r, m, cast = true, recv = true) => mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2, h / 2, d / 2)), m, cast, recv);
export { box, cyl, rbox, v };

// set origins
export const CAB = new THREE.Vector3(0, 0, 0), GATE = new THREE.Vector3(600, 0, 0), LAB = new THREE.Vector3(900, 0, 0), SKY = new THREE.Vector3(1300, 0, 0);

// ---------- textures ----------
const weave = () => tex('weave', 256, 256, (g, w, h) => { const r = rng(5); g.fillStyle = '#e6e6ea'; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 4) for (let x = 0; x < w; x += 4) { const l = 205 + ((x + y) / 4 % 2) * 22 + r() * 18; g.fillStyle = `rgb(${l},${l},${l + 4})`; g.fillRect(x, y, 4, 4); }
  g.strokeStyle = 'rgba(255,255,255,0.35)'; g.lineWidth = 3; for (let y = 32; y < h; y += 64) for (let x = 32; x < w; x += 64) { g.beginPath(); g.moveTo(x - 9, y); g.lineTo(x, y - 9); g.lineTo(x + 9, y); g.lineTo(x, y + 9); g.closePath(); g.stroke(); } }, [2, 2]);
const carpet = rep => tex('carpet', 256, 256, (g, w, h) => { const r = rng(9); g.fillStyle = '#3e4658'; g.fillRect(0, 0, w, h); for (let i = 0; i < 5000; i++) { const l = r() * 40; g.fillStyle = `rgba(${90 + l},${100 + l},${120 + l},0.35)`; g.fillRect(r() * w, r() * h, 2, 2); }
  g.strokeStyle = 'rgba(150,170,210,0.35)'; g.lineWidth = 3; for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { g.strokeRect(x + 16, y + 16, 32, 32); } }, rep);
const panel = rep => tex('panel', 256, 256, (g, w, h) => { g.fillStyle = '#eceae4'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(0, 0, w, 3); g.fillRect(0, 0, 3, h); g.fillStyle = 'rgba(255,255,255,0.6)'; g.fillRect(3, 3, w, 2); }, rep);
const tiles = rep => tex('tiles', 256, 256, (g, w, h) => { const r = rng(4); for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { const l = 226 + r() * 14; g.fillStyle = `rgb(${l},${l},${l + 2})`; g.fillRect(x, y, 64, 64); g.fillStyle = '#b8bcc0'; g.fillRect(x, y, 64, 2); g.fillRect(x, y, 2, 64); } }, rep);
const wood = rep => tex('wood', 512, 512, (g, w, h) => { const r = rng(12); for (let x = 0; x < w; x += 48) { const l = 0.85 + r() * 0.2; g.fillStyle = `rgb(${Math.round(176 * l)},${Math.round(122 * l)},${Math.round(76 * l)})`; g.fillRect(x, 0, 48, h); g.fillStyle = 'rgba(60,30,10,0.5)'; g.fillRect(x, 0, 2, h);
  for (let k = 0; k < 6; k++) { g.strokeStyle = 'rgba(90,50,20,0.25)'; g.lineWidth = 1.5; g.beginPath(); const yy = r() * h; g.moveTo(x, yy); g.bezierCurveTo(x + 16, yy + 30, x + 32, yy - 30, x + 48, yy + 10); g.stroke(); } } }, rep);
const glassWall = rep => tex('gwall', 256, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#9cc6e4'); gr.addColorStop(1, '#4a7aa4'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(255,255,255,0.25)'; g.beginPath(); g.moveTo(40, 0); g.lineTo(110, 0); g.lineTo(30, h); g.lineTo(-40, h); g.fill();
  g.fillStyle = '#d8dce0'; g.fillRect(0, 0, w, 10); g.fillRect(0, 0, 10, h); g.fillRect(0, h / 2 - 4, w, 8); }, rep);
const tarmac = rep => tex('tarmac', 512, 512, (g, w, h) => { const r = rng(14); g.fillStyle = '#6a6c70'; g.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { const l = 80 + r() * 70; g.fillStyle = `rgba(${l},${l},${l + 3},0.45)`; g.fillRect(r() * w, r() * h, 2, 2); }
  g.fillStyle = 'rgba(40,40,44,0.35)'; for (let i = 0; i < 4; i++) g.fillRect(0, i * 128, w, 3); for (let i = 0; i < 4; i++) g.fillRect(i * 128, 0, 3, h); }, rep);
export function ecgTex() { const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return { c, t }; }

// ---------- airplane seat (one place). Faces +z, origin on the floor under the cushion centre ----------
const SM = { frame: null };
function seatMats() { if (SM.frame) return SM;
  SM.frame = toon('#5a5e66'); SM.dark = toon('#2a2c32'); SM.plast = toon('#c8c6c0'); SM.cloth = toon('#f4f2ec'); SM.screen = toon('#10141c', { emissive: '#3a6ab8', ei: 0.35 }); SM.tray = toon('#9a9a98'); SM.belt = toon('#3a3c44'); SM.buckle = toon('#d8dce2', { emissive: '#666', ei: 0.3 }); return SM; }
export function makeSeat(fab, o = {}) { const g = new THREE.Group(); const m = seatMats();
  const leg = box(0.06, 0.42, 0.5, m.frame); leg.position.set(0, 0.22, -0.05); g.add(leg); const rail = box(0.7, 0.06, 0.06, m.frame); rail.position.set(0, 0.42, 0.1); g.add(rail);
  const cush = rbox(0.66, 0.2, 0.62, 0.07, fab); cush.position.set(0, 0.6, 0.04); g.add(cush);
  const back = rbox(0.64, 1.08, 0.2, 0.08, fab); back.position.set(0, 1.18, -0.3); back.rotation.x = -0.12; g.add(back);
  const shell = rbox(0.66, 1.0, 0.08, 0.04, m.plast); shell.position.set(0, 1.14, -0.42); shell.rotation.x = -0.12; g.add(shell);
  const scr = box(0.34, 0.22, 0.02, m.screen, false); scr.position.set(0, 1.42, -0.47); scr.rotation.x = -0.12; g.add(scr);
  const tray = box(0.5, 0.03, 0.3, m.tray); tray.position.set(0, 1.0, -0.5); tray.rotation.x = Math.PI / 2 - 0.12; g.add(tray); const latch = box(0.06, 0.04, 0.02, m.dark); latch.position.set(0, 1.2, -0.47); g.add(latch);
  const pocket = box(0.48, 0.24, 0.04, m.dark); pocket.position.set(0, 0.86, -0.46); pocket.rotation.x = -0.12; g.add(pocket); const mag = box(0.36, 0.2, 0.01, toon(o.mag || '#e8b040')); mag.position.set(-0.04, 0.95, -0.47); mag.rotation.x = -0.12; g.add(mag);
  const head = rbox(0.5, 0.26, 0.04, 0.02, m.cloth); head.position.set(0, 1.58, -0.19); head.rotation.x = -0.12; g.add(head);
  for (const s of [-1, 1]) { const bl = box(0.06, 0.02, 0.4, m.belt); bl.position.set(s * 0.18, 0.71, 0.12); bl.rotation.y = -s * 0.35; g.add(bl); }
  const bk = box(0.08, 0.02, 0.06, m.buckle); bk.position.set(0, 0.715, 0.2); g.add(bk);
  return g; }
// a row block: n seats + armrests, faces +z
export function makeRowBlock(mats, n = 3, seed = 0) { const g = new THREE.Group(); const r = rng(seed + 3); const m = seatMats(); const sw = 0.74;
  for (let i = 0; i < n; i++) { const s = makeSeat(mats[(i + seed) % mats.length], { mag: ['#e8b040', '#d84a3a', '#3aa070', '#e8e4dc'][Math.floor(r() * 4)] }); s.position.x = (i - (n - 1) / 2) * sw; g.add(s); }
  for (let i = 0; i <= n; i++) { const a = rbox(0.07, 0.07, 0.52, 0.03, m.dark); a.position.set((i - n / 2) * sw, 0.86, 0.0); g.add(a); const p = box(0.05, 0.22, 0.05, m.frame); p.position.set((i - n / 2) * sw, 0.73, -0.2); g.add(p); }
  return g; }

// ---------- cabin ----------
export const CABIN = { R: 3.4, cy: 1.5, pitch: 1.15, row0: 2.2, rows: 22, aisle: 0.5, z0: -26, z1: 10 };
export const seatX = (side, k) => side * (CABIN.aisle + 0.37 + k * 0.74); // side ±1, k 0 aisle .. 2 window
export const rowZ = i => CABIN.row0 - i * CABIN.pitch;
function arc(R, t0, t1, z0, z1, mat, seg = 24, cast = true) { const geo = new THREE.CylinderGeometry(R, R, z1 - z0, seg, 1, true, t0, t1 - t0); geo.rotateX(Math.PI / 2); geo.translate(0, 0, (z0 + z1) / 2); return mesh(geo, mat, cast, true); }
export function makeCabin() { const g = new THREE.Group(); g.position.copy(CAB); const { R, cy, pitch, z0, z1 } = CABIN;
  const wall = toon('#f0eee8', { side: THREE.DoubleSide, emissive: '#fff4e4', ei: 0.18 }), trim = toon('#d8d6d0', { side: THREE.DoubleSide }), bez = toon('#fbfaf6', { side: THREE.DoubleSide });
  const W = new THREE.Group(); W.position.y = cy; g.add(W); // wall shell centred on the fuselage axis
  const tb = [Math.acos(0.05 / R), Math.acos(-0.86 / R)], tf = Math.acos(cy / R); // window band, floor line (θ from bottom)
  for (const s of [1, -1]) { const m = a => s > 0 ? a : 2 * Math.PI - a; const lo = [m(tf), m(tb[0])].sort((a, b) => a - b);
    W.add(arc(R, lo[0], lo[1], z0, z1, wall, 8)); }
  W.add(arc(R, tb[1], 2 * Math.PI - tb[1], z0, z1, wall, 40));
  // window band: pillars between windows, windows open to the sky
  const ww = 0.62, wins = [];
  for (let i = -3; i < CABIN.rows + 3; i++) { const zc = rowZ(i) + 0.15; const za = zc + ww / 2, zb = zc - ww / 2 - (pitch - ww);
    for (const s of [1, -1]) { const m = a => s > 0 ? a : 2 * Math.PI - a; const t = [m(tb[0]), m(tb[1])].sort((a, b) => a - b); W.add(arc(R - 0.001, t[0], t[1], zb, zc - ww / 2, wall, 4));
      // bezel ring + shade
      const ring = mesh(new THREE.ShapeGeometry(rrectRing(0.86, 1.12, 0.3, 0.6, 0.86, 0.26), 8), bez, false, true); const yc = 0.4, xr = Math.sqrt(R * R - yc * yc) - 0.06;
      ring.position.set(s * xr, yc, zc); ring.rotation.y = -s * Math.PI / 2; ring.rotateX(-s * 0); W.add(ring);
      if ((i * 7 + (s > 0 ? 3 : 0)) % 5 === 0) { const sh = box(0.02, 0.4, 0.6, toon('#e8e6e0'), true); sh.position.set(s * (xr + 0.02), yc + 0.24, zc); W.add(sh); } wins.push([s, zc]); } }
  // sidewall dado + window sill trim
  for (const s of [1, -1]) { const d = box(0.06, 0.06, z1 - z0, trim); d.position.set(s * 3.06, 1.2, (z0 + z1) / 2); g.add(d); }
  // floor + carpet + seat tracks
  const floor = box(6.4, 0.1, z1 - z0, toon('#ffffff', { map: carpet([3, 18]) }), false, true); floor.position.set(0, -0.05, (z0 + z1) / 2); g.add(floor);
  const aisleC = mesh(new THREE.PlaneGeometry(1.0, z1 - z0), toon('#ffffff', { map: carpet([1, 22]) }), false, true); aisleC.rotation.x = -Math.PI / 2; aisleC.position.set(0, 0.006, (z0 + z1) / 2); g.add(aisleC);
  for (const x of [-0.5, 0.5]) { const st = box(0.04, 0.012, z1 - z0, toon('#a8acb4', { emissive: '#ffffff', ei: 0.2 }), false); st.position.set(x, 0.01, (z0 + z1) / 2); g.add(st); }
  // seats: 3-3 rows
  const fab = [toon('#ffffff', { map: weave() }), toon('#ffffff', { map: weave() })]; fab.forEach(f => f.color.set('#2f5fbf'));
  const rowsG = []; for (let i = 0; i < CABIN.rows; i++) for (const s of [1, -1]) { const b = makeRowBlock(fab, 3, i * 2 + (s > 0 ? 1 : 0)); b.position.set(s * (CABIN.aisle + 0.37 + 0.74), 0, rowZ(i)); g.add(b); rowsG.push(b); }
  // overhead bins (rounded), PSU strip, ceiling
  const binM = toon('#f6f5f0'), binD = toon('#e2e0d8'), psu = toon('#d8d8d4'), led = toon('#d8e8ff', { emissive: '#cfe4ff', ei: 1.0 });
  for (const s of [1, -1]) { const bin = rbox(1.5, 0.78, z1 - z0 - 6, 0.18, binM); bin.position.set(s * 2.22, 3.62, (z0 + z1) / 2 - 3); bin.rotation.z = s * 0.18; g.add(bin);
    for (let i = -2; i < CABIN.rows + 2; i++) { const ln = box(0.02, 0.6, 0.02, binD, false); ln.position.set(s * 1.5, 3.6, rowZ(i) - 0.45); ln.rotation.z = s * 0.18; g.add(ln);
      const h = box(0.03, 0.05, 0.3, toon('#9a9aa0'), false); h.position.set(s * 1.47, 3.36, rowZ(i)); g.add(h);
      const p = box(0.9, 0.05, 0.9, psu); p.position.set(s * 1.85, 3.18, rowZ(i) + 0.05); g.add(p);
      for (const k of [0, 1, 2]) { const rl = cyl(0.04, 0.04, 0.02, toon('#fff6dc', { emissive: '#fff0c8', ei: 0.4 }), 10); rl.position.set(s * (1.55 + k * 0.25), 3.15, rowZ(i) + 0.2); g.add(rl); const ve = cyl(0.035, 0.045, 0.05, toon('#bfc2c6'), 8); ve.position.set(s * (1.55 + k * 0.25), 3.15, rowZ(i) - 0.15); g.add(ve); }
      const sign = box(0.22, 0.02, 0.1, toon('#202428', { emissive: '#ffe080', ei: 0.15 }), false); sign.position.set(s * 2.3, 3.16, rowZ(i) + 0.05); g.add(sign);
      const rn = mesh(new THREE.PlaneGeometry(0.22, 0.12), toon('#ffffff', { map: signTex(String(i + 1), '#2a3a5a', '#ffffff', 128, 64, 44, false) }), false, false); rn.position.set(s * 1.48, 3.52, rowZ(i) - 0.1); rn.rotation.set(0, s * Math.PI / 2, 0); if (i >= 0 && i < CABIN.rows) g.add(rn); }
    const glowL = box(0.06, 0.04, z1 - z0 - 6, led, false, false); glowL.position.set(s * 1.38, 4.02, (z0 + z1) / 2 - 3); g.add(glowL); }
  const ceil = box(2.2, 0.06, z1 - z0, panelMat(), false); ceil.position.set(0, 4.56, (z0 + z1) / 2); g.add(ceil);
  for (let i = -3; i < CABIN.rows + 3; i++) { const j = box(2.2, 0.02, 0.04, trim, false); j.position.set(0, 4.52, rowZ(i) - 0.5); g.add(j); }
  // front bulkhead + galley curtain + exit sign
  const bh = box(6.6, 4.6, 0.2, toon('#ffffff', { map: panel([4, 3]) })); bh.position.set(0, 2.3, 4.4); g.add(bh);
  const gap = box(1.3, 2.7, 0.24, toon('#1c2a48')); gap.position.set(0, 1.35, 4.4); g.add(gap);
  const cur = mesh(new THREE.PlaneGeometry(1.25, 2.6, 20, 1), toon('#3a5aa0', { side: THREE.DoubleSide })); const pa = cur.geometry.attributes.position; for (let i = 0; i < pa.count; i++) pa.setZ(i, Math.sin(pa.getX(i) * 18) * 0.04); pa.needsUpdate = true; cur.geometry.computeVertexNormals(); cur.position.set(0, 1.35, 4.25); g.add(cur);
  const ex = mesh(new THREE.PlaneGeometry(0.7, 0.24), toon('#ffffff', { map: signTex('EXIT', '#1a8a3a', '#ffffff', 256, 90, 62, false), emissive: '#ffffff', ei: 0.6 }), false, false); ex.position.set(0, 2.95, 4.28); g.add(ex);
  const logo = mesh(new THREE.PlaneGeometry(2.2, 0.5), toon('#ffffff', { map: signTex('SKYBLUE AIR', '#f4f2ec', '#2f5fbf', 512, 116, 70, false) }), false, false); logo.position.set(-2.0, 2.4, 4.29); g.add(logo);
  // rear bulkhead
  const rb = box(6.6, 4.6, 0.2, toon('#ffffff', { map: panel([4, 3]) })); rb.position.set(0, 2.3, z0 + 0.1); g.add(rb);
  // clouds outside both sides (seen through windows)
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); const r = rng(77); for (let i = 0; i < 40; i++) { const s = i % 2 ? 1 : -1; const c = cloud(r, cm, 3 + r() * 4); c.position.set(s * (30 + r() * 60), -12 - r() * 14, -60 + r() * 90); g.add(c); }
  g.userData = { fab, wins, rows: rowsG }; return g; }
function panelMat() { return toon('#ffffff', { map: panel([1, 20]), emissive: '#fff6e8', ei: 0.45 }); }
export function cloud(r, m, s = 4) { const g = new THREE.Group(); const n = 5 + Math.floor(r() * 4); for (let i = 0; i < n; i++) { const b = mesh(new THREE.SphereGeometry(1, 14, 10), m, false, false); const k = (0.5 + r() * 0.6) * s; b.scale.set(k * 1.3, k * 0.8, k); b.position.set((i - n / 2) * s * 0.7 + r() * s * 0.3, r() * s * 0.4, r() * s * 0.6); g.add(b); } return g; }

// ---------- airliner (exterior). Nose = +z, wheels on y = 0 ----------
const liveryTex = () => tex('livery', 2048, 2048, (g, w, h) => { // u: around (0 = bottom), v: along length (canvas top = nose)
  g.fillStyle = '#f6f6f4'; g.fillRect(0, 0, w, h); g.fillStyle = '#2f5fbf'; g.fillRect(0, 0, w * 0.2, h); g.fillRect(w * 0.8, 0, w * 0.2, h);
  g.fillStyle = '#7ab0ec'; g.fillRect(w * 0.2, 0, w * 0.025, h); g.fillRect(w * 0.775, 0, w * 0.025, h);
  for (const u of [0.335, 0.665]) for (let k = 0; k < 46; k++) { const y = h * (0.1 + k * 0.0172); g.fillStyle = '#1a2230'; g.beginPath(); g.ellipse(w * u, y, 26, 16, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(160,200,240,0.5)'; g.beginPath(); g.ellipse(w * u + 6, y - 4, 10, 6, 0, 0, 7); g.fill(); }
  for (const u of [0.335, 0.665]) for (const v of [0.06, 0.92]) { g.strokeStyle = '#8a9098'; g.lineWidth = 5; g.strokeRect(w * u - 50, h * v - 40, 100, 80); }
  g.font = '900 150px Nunito, sans-serif'; g.fillStyle = '#2f5fbf'; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const [u, dir, sx, sy] of [[0.4, -1, -1, -1], [0.6, 1, -1, -1]]) { g.save(); g.translate(w * u, h * 0.42); g.rotate(dir * Math.PI / 2); g.scale(sx, sy); g.fillText('SKYBLUE', 0, 0); g.restore(); } });
export function makeAirliner(o = {}) { const g = new THREE.Group(); const R = 2.5, L = 30, yc = o.gear === false ? 0 : 4.2;
  const white = toon('#f6f6f4'), blue = toon('#2f5fbf'), grey = toon('#b8bcc4'), dark = toon('#1c1e24'), metal = toon('#d8dce2', { emissive: '#555', ei: 0.3 }), cockpit = toon('#1a2230', { emissive: '#3a5a80', ei: 0.3 });
  const body = new THREE.CylinderGeometry(R, R, L, 40, 1, true); body.rotateX(Math.PI / 2); const fus = mesh(body, toon('#ffffff', { map: liveryTex() })); fus.position.y = yc; g.add(fus);
  // nose (lathe) and tail cone
  const np = []; for (let i = 0; i <= 16; i++) { const t = i / 16; np.push(new THREE.Vector2(R * Math.sqrt(1 - t * t) * (1 - 0.12 * t), t * 5.2)); } const nose = mesh(new THREE.LatheGeometry(np, 40), white); nose.rotation.x = Math.PI / 2; nose.position.set(0, yc - 0.2, L / 2); nose.scale.set(1, 1.0, 1); g.add(nose);
  for (const s of [-1, 1]) { const cw = rbox(0.9, 0.42, 0.1, 0.05, cockpit); cw.position.set(s * 0.55, yc + 1.05, L / 2 + 2.6); cw.rotation.set(-0.7, s * 0.35, 0); g.add(cw); const sw = rbox(0.1, 0.4, 0.7, 0.05, cockpit); sw.position.set(s * 1.55, yc + 0.95, L / 2 + 1.9); sw.rotation.y = s * 0.2; g.add(sw); }
  const tp = []; for (let i = 0; i <= 12; i++) { const t = i / 12; tp.push(new THREE.Vector2(R * (1 - t * 0.82), t * 9)); } const tail = mesh(new THREE.LatheGeometry(tp, 40), white); tail.rotation.x = -Math.PI / 2; tail.position.set(0, yc, -L / 2); tail.scale.set(1, 1, 1); g.add(tail);
  // shift the cone up so the belly sweeps up
  // fin + stabilisers
  const fs = new THREE.Shape(); fs.moveTo(0, 0); fs.lineTo(-5.2, 0); fs.lineTo(-8.4, 6.4); fs.lineTo(-6.6, 6.4); fs.lineTo(0, 0); const fin = prism(fs, 0.35, blue); fin.rotation.y = -Math.PI / 2; fin.position.set(0, yc + R - 0.3, -L / 2 + 1.0); g.add(fin);
  const fl = mesh(new THREE.PlaneGeometry(2.0, 2.0), toon('#ffffff', { map: logoTex(), transparent: true }), false, false); for (const s of [-1, 1]) { const p = fl.clone(); p.position.set(s * 0.19, yc + R + 2.6, -L / 2 - 4.3); p.rotation.y = s * Math.PI / 2; g.add(p); }
  for (const s of [-1, 1]) { const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(5.4, -2.2); sh.lineTo(5.4, -3.4); sh.lineTo(0, -3.0); sh.lineTo(0, 0); const st = prism(sh, 0.18, white); st.rotation.x = Math.PI / 2; st.scale.x = s; st.position.set(s * 0.4, yc + 0.7, -L / 2 - 4.6); g.add(st); }
  // wings
  for (const s of [-1, 1]) { const ws = new THREE.Shape(); ws.moveTo(0, 0); ws.lineTo(15, -7.5); ws.lineTo(15, -9.2); ws.lineTo(0, -6.2); ws.lineTo(0, 0); const wg = prism(ws, 0.36, grey); wg.rotation.x = Math.PI / 2; wg.scale.x = s; wg.position.set(s * 1.0, yc - 1.4, 3.0); wg.rotation.z = s * 0.06; g.add(wg);
    const tip = new THREE.Shape(); tip.moveTo(0, 0); tip.lineTo(1.0, 2.2); tip.lineTo(1.6, 2.2); tip.lineTo(1.6, 0); tip.lineTo(0, 0); const wl = prism(tip, 0.14, blue); wl.rotation.y = -Math.PI / 2; wl.position.set(s * 16.0, yc - 0.4, -6.5); g.add(wl);
    // engine
    const eg = new THREE.Group(); eg.position.set(s * 5.4, yc - 2.5, 3.2); g.add(eg); const nac = cyl(1.05, 0.85, 3.6, white, 28); nac.rotation.x = Math.PI / 2; eg.add(nac); const lip = mesh(new THREE.TorusGeometry(1.0, 0.1, 10, 28), metal); lip.position.z = 1.8; eg.add(lip);
    const fan = cyl(0.95, 0.95, 0.05, dark, 28); fan.rotation.x = Math.PI / 2; fan.position.z = 1.6; eg.add(fan); const sp = mesh(new THREE.ConeGeometry(0.28, 0.5, 16), metal); sp.rotation.x = Math.PI / 2; sp.position.z = 1.85; eg.add(sp);
    const fanB = new THREE.Group(); fanB.position.z = 1.66; eg.add(fanB); for (let i = 0; i < 14; i++) { const b = box(0.08, 0.85, 0.02, toon('#5a5e66')); b.position.y = 0.45; const p = new THREE.Group(); p.rotation.z = i / 14 * Math.PI * 2; p.add(b); b.rotation.y = 0.5; fanB.add(p); }
    const ex = cyl(0.62, 0.5, 0.8, toon('#3a3c42'), 20); ex.rotation.x = Math.PI / 2; ex.position.z = -2.1; eg.add(ex); const pyl = box(0.3, 1.0, 3.0, white); pyl.position.set(0, 1.0, 0); eg.add(pyl); const stp = box(0.04, 0.2, 3.62, blue, false); stp.position.set(s * 1.03, 0, 0); eg.add(stp);
    eg.userData.fan = fanB; (g.userData.fans ||= []).push(fanB); }
  // gear
  if (o.gear !== false) { const gw = (x, z, n) => { const st = cyl(0.12, 0.12, yc - 0.9, metal, 10); st.position.set(x, (yc - 0.9) / 2 + 0.5, z); g.add(st); for (let k = 0; k < n; k++) { const t = cyl(0.55, 0.55, 0.38, dark, 20); t.rotation.z = Math.PI / 2; t.position.set(x + (k - (n - 1) / 2) * 0.5, 0.55, z); g.add(t); const hb = cyl(0.25, 0.25, 0.4, grey, 12); hb.rotation.z = Math.PI / 2; hb.position.copy(t.position); g.add(hb); } };
    gw(0, L / 2 + 1.0, 2); gw(-2.6, -1.4, 2); gw(2.6, -1.4, 2); }
  // doors (outline handled in texture), beacon
  const bc = cyl(0.12, 0.12, 0.14, toon('#ff2a1a', { emissive: '#ff2a1a', ei: 1.2 }), 10); bc.position.set(0, yc + R + 0.05, 2); g.add(bc);
  g.userData.yc = yc; g.userData.R = R; g.userData.L = L; return g; }
const logoTex = () => tex('logo', 256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#ffffff'; g.beginPath(); g.arc(w / 2, h / 2, 100, 0, 7); g.fill(); g.fillStyle = '#2f5fbf'; g.beginPath(); g.moveTo(40, 150); g.quadraticCurveTo(128, 30, 216, 110); g.quadraticCurveTo(128, 80, 40, 150); g.fill(); g.beginPath(); g.moveTo(50, 190); g.quadraticCurveTo(128, 90, 210, 150); g.quadraticCurveTo(128, 130, 50, 190); g.fill(); });

// ---------- airstairs ----------
export function makeStairs() { const g = new THREE.Group(); const y = toon('#f0c020'), d = toon('#2a2c32'), m = toon('#d8dce2', { emissive: '#555', ei: 0.3 }), plat = toon('#9a9ea6');
  const truck = rbox(2.2, 1.0, 5.2, 0.15, y); truck.position.set(0, 0.95, -1.0); g.add(truck); for (const z of [-3.0, 1.0]) for (const s of [-1, 1]) { const t = cyl(0.42, 0.42, 0.3, d, 16); t.rotation.z = Math.PI / 2; t.position.set(s * 1.1, 0.42, z); g.add(t); }
  const n = 14; for (let i = 0; i < n; i++) { const st = box(1.5, 0.08, 0.38, plat); st.position.set(0, 1.6 + i * 0.22, -3.0 + i * 0.3); g.add(st); }
  for (const s of [-1, 1]) { const rl = box(0.08, 0.08, 5.6, m); rl.position.set(s * 0.8, 3.9, -1.1); rl.rotation.x = -Math.atan2(0.22, 0.3); g.add(rl); for (let i = 0; i < 6; i++) { const p = box(0.05, 1.1, 0.05, m); p.position.set(s * 0.8, 2.0 + i * 0.66 + 0.55, -3.0 + i * 0.9); g.add(p); }
    const sd = box(0.06, 0.5, 5.4, y); sd.position.set(s * 0.78, 2.7, -1.1); sd.rotation.x = -Math.atan2(0.22, 0.3); g.add(sd); }
  const top = box(1.6, 0.1, 1.2, plat); top.position.set(0, 1.6 + n * 0.22, -3.0 + n * 0.3 + 0.4); g.add(top); return g; }

// ---------- gate / apron ----------
export function makeGate() { const g = new THREE.Group(); g.position.copy(GATE);
  const tm = mesh(new THREE.PlaneGeometry(600, 600), toon('#ffffff', { map: tarmac([60, 60]) }), false, true); tm.rotation.x = -Math.PI / 2; g.add(tm);
  const yl = toon('#f0c838'); for (const [x, z, w, d] of [[0, 0, 0.3, 120], [-30, 0, 0.3, 120], [30, 0, 0.3, 120]]) { const l = box(w, 0.02, d, yl, false); l.position.set(x, 0.011, z); g.add(l); }
  for (let i = -3; i <= 3; i++) { const l = box(18, 0.02, 0.25, toon('#e8e8e8'), false); l.position.set(i * 6 - 40, 0.011, 30); g.add(l); }
  // terminal: glass facade along z = -38
  const T = new THREE.Group(); T.position.set(0, 0, -40); g.add(T); const tb = box(160, 14, 16, toon('#d8d6d0')); tb.position.y = 7; T.add(tb);
  const gl = mesh(new THREE.PlaneGeometry(156, 10), toon('#ffffff', { map: glassWall([24, 1.5]), emissive: '#ffffff', ei: 0.08 }), false, false); gl.position.set(0, 6, 8.02); T.add(gl);
  const roof = box(164, 1.2, 20, toon('#a8acb4')); roof.position.y = 14.6; T.add(roof); for (let x = -78; x <= 78; x += 6.5) { const c = box(0.5, 12, 0.5, toon('#e8e8e4')); c.position.set(x, 6, 8.2); T.add(c); }
  const sg = mesh(new THREE.PlaneGeometry(14, 2.2), toon('#ffffff', { map: signTex('GATE 12  ✈', '#2f5fbf', '#ffffff', 700, 110, 70, false), emissive: '#ffffff', ei: 0.2 }), false, false); sg.position.set(-12, 12.2, 8.1); T.add(sg);
  const tw = new THREE.Group(); tw.position.set(60, 0, -70); g.add(tw); const sh = cyl(2.2, 3, 34, toon('#e0ded8'), 20); sh.position.y = 17; tw.add(sh); const cab = cyl(5, 4, 4, toon('#3a5a7a', { emissive: '#6a9ac8', ei: 0.3 }), 20); cab.position.y = 36; tw.add(cab); const cap = cyl(5.4, 5.4, 1.2, toon('#d8d6d0'), 20); cap.position.y = 38.5; tw.add(cap);
  // ground clutter
  const r = rng(31); const cone = () => { const c = new THREE.Group(); const b = mesh(new THREE.ConeGeometry(0.28, 0.9, 12), toon('#ff7a1a')); b.position.y = 0.45; c.add(b); const s = mesh(new THREE.CylinderGeometry(0.17, 0.2, 0.14, 12), toon('#ffffff')); s.position.y = 0.5; c.add(s); const bs = box(0.6, 0.06, 0.6, toon('#2a2a2a')); bs.position.y = 0.03; c.add(bs); return c; };
  for (const [x, z] of [[-6, 22], [6, 22], [-9, -4], [9, -6], [16, 12]]) { const c = cone(); c.position.set(x, 0, z); g.add(c); }
  for (let i = 0; i < 4; i++) { const cart = new THREE.Group(); const b = box(2.0, 0.4, 3.0, toon('#5a6068')); b.position.y = 0.8; cart.add(b); const cv = box(2.0, 1.6, 0.06, toon('#2f5fbf')); cv.position.set(0, 1.8, -1.5); cart.add(cv); for (const [x, z] of [[-0.9, -1.1], [0.9, -1.1], [-0.9, 1.1], [0.9, 1.1]]) { const w = cyl(0.3, 0.3, 0.2, toon('#1c1c20'), 12); w.rotation.z = Math.PI / 2; w.position.set(x, 0.3, z); cart.add(w); }
    for (let k = 0; k < 3; k++) { const bg = rbox(0.8, 0.5, 0.6, 0.12, toon(['#3a3a40', '#8a2a2a', '#2a5a3a', '#d89030'][(i + k) % 4])); bg.position.set(-0.4 + (k % 2) * 0.8, 1.27, -0.6 + k * 0.6); cart.add(bg); }
    cart.position.set(-16 - i * 3.4, 0, 8 + i * 0.6); cart.rotation.y = 0.1; g.add(cart); }
  const tug = new THREE.Group(); const tb2 = rbox(2.6, 1.2, 3.4, 0.2, toon('#f0f0ec')); tb2.position.y = 1.0; tug.add(tb2); const tc = rbox(1.8, 1.2, 1.4, 0.15, toon('#2f5fbf')); tc.position.set(0, 2.1, -0.6); tug.add(tc); tug.position.set(-12, 0, 8.4); tug.rotation.y = 0.1; g.add(tug);
  // far planes
  for (const [x, z, ry] of [[-55, -12, 0.2], [52, -16, -0.3]]) { const p = makeAirliner(); p.scale.setScalar(0.9); p.position.set(x, 0, z); p.rotation.y = ry; g.add(p); }
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.3 }); for (let i = 0; i < 10; i++) { const c = cloud(r, cm, 6 + r() * 6); c.position.set(-200 + i * 45, 60 + r() * 30, -260 - r() * 80); g.add(c); }
  return g; }

// ---------- sky ----------
export function makeSkySet() { const g = new THREE.Group(); g.position.copy(SKY); const r = rng(55); const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.3 }), cs = toon('#e4ecf8', { emissive: '#ffffff', ei: 0.15 });
  for (let i = 0; i < 70; i++) { const c = cloud(r, i % 3 ? cm : cs, 4 + r() * 7); c.position.set(-160 + r() * 320, -30 - r() * 20, -300 + r() * 420); g.add(c); }
  for (let i = 0; i < 18; i++) { const c = cloud(r, cm, 3 + r() * 3); c.position.set(-80 + r() * 160, -6 + r() * 22, -200 + r() * 260); if (Math.abs(c.position.x) < 70 && c.position.z > -40) continue; g.add(c); }
  return g; }

// ---------- lab: monitor, chart, color wall, test seat, coffee studio, retro design studio ----------
export function makeLab(ecg) { const g = new THREE.Group(); g.position.copy(LAB);
  const fl = box(40, 0.1, 30, toon('#ffffff', { map: tiles([20, 15]) }), false, true); fl.position.y = -0.05; g.add(fl);
  const back = box(40, 8, 0.3, toon('#eef0f2')); back.position.set(0, 4, -8); g.add(back); const side = box(0.3, 8, 30, toon('#e4e8ec')); side.position.set(-10, 4, 0); g.add(side);
  const base = box(40, 0.3, 0.1, toon('#9aa4b0')); base.position.set(0, 0.15, -7.8); g.add(base);
  // big monitor
  const mon = new THREE.Group(); mon.position.set(-3.4, 3.6, -7.6); g.add(mon); const mf = rbox(5.4, 3.2, 0.25, 0.1, toon('#1c1e24')); mon.add(mf);
  const scr = mesh(new THREE.PlaneGeometry(5.1, 2.9), new THREE.MeshBasicMaterial({ map: ecg.t, toneMapped: false })); scr.position.z = 0.14; mon.add(scr);
  const arm = box(0.2, 1.4, 0.2, toon('#9aa0a8')); arm.position.set(0, -2.2, -0.1); mon.add(arm);
  // chart board
  const ch = mesh(new THREE.PlaneGeometry(3.6, 3.0), toon('#ffffff', { map: chartTex() }), false, false); ch.position.set(2.6, 3.8, -7.82); g.add(ch); const chf = box(3.8, 3.2, 0.08, toon('#c8ccd2')); chf.position.set(2.6, 3.8, -7.88); g.add(chf);
  // color swatch wall
  const cols = ['#2f5fbf', '#d82020', '#ff8a1a', '#f0d020', '#3aa060', '#8a4ac0', '#e8e4dc', '#2a2a30'];
  for (let i = 0; i < 8; i++) { const sw = rbox(0.9, 1.3, 0.06, 0.05, toon(cols[i])); sw.position.set(-9.8 + 0.04, 2.6 + (i % 2) * 1.6, -5.6 + Math.floor(i / 2) * 1.2); sw.rotation.y = Math.PI / 2; g.add(sw); }
  // desk + equipment
  const desk = box(3.2, 0.1, 1.2, toon('#f4f4f2')); desk.position.set(4.4, 1.0, -5.6); g.add(desk); for (const [x, z] of [[-1.5, -0.5], [1.5, -0.5], [-1.5, 0.5], [1.5, 0.5]]) { const l = box(0.08, 1.0, 0.08, toon('#9aa0a8')); l.position.set(4.4 + x, 0.5, -5.6 + z); g.add(l); }
  const lap = rbox(0.9, 0.04, 0.6, 0.02, toon('#c8ccd2')); lap.position.set(4.0, 1.07, -5.5); g.add(lap); const lsc = rbox(0.9, 0.6, 0.03, 0.02, toon('#1c1e24', { emissive: '#3a6ab8', ei: 0.3 })); lsc.position.set(4.0, 1.37, -5.8); lsc.rotation.x = -0.2; g.add(lsc);
  const beaker = cyl(0.12, 0.12, 0.3, toon('#bfe0f4', { transparent: true, opacity: 0.6 }), 12); beaker.position.set(5.2, 1.2, -5.4); g.add(beaker);
  // test seat on a platform with electrode wires
  const plat = cyl(1.4, 1.5, 0.2, toon('#d8dce2'), 32); plat.position.set(0, 0.1, -3.4); g.add(plat);
  const fabL = toon('#ffffff', { map: weave() }); fabL.color.set('#2f5fbf'); const ts = makeSeat(fabL); ts.position.set(0, 0.2, -3.4); g.add(ts);
  // ceiling lamps
  for (const x of [-6, 0, 6]) { const l = box(3, 0.1, 0.6, toon('#ffffff', { emissive: '#ffffff', ei: 1 }), false); l.position.set(x, 7.9, -3); g.add(l); }
  // ---- coffee studio (cyclorama) at z +40 ----
  const S = new THREE.Group(); S.position.set(0, 0, 40); g.add(S); const cyc = new THREE.Shape(); cyc.moveTo(-14, 0); cyc.lineTo(-14, 8); cyc.lineTo(14, 8); cyc.lineTo(14, 0); 
  const sf = box(30, 0.1, 16, toon('#e8eaee'), false, true); sf.position.set(0, -0.05, 0); S.add(sf); const sb = box(30, 10, 0.2, toon('#e8eaee')); sb.position.set(0, 5, -6); S.add(sb);
  const cv = arcGeo(); cv.position.set(0, 0, -6); S.add(cv);
  const fabBeige = toon('#ffffff', { map: weave() }); fabBeige.color.set('#e4d6b8'); const fabBlue = toon('#ffffff', { map: weave() }); fabBlue.color.set('#2f5fbf');
  const sA = makeSeat(fabBeige), sB = makeSeat(fabBlue); sA.position.set(-0.8, 0, 0); sB.position.set(0.8, 0, 0); S.add(sA, sB);
  for (const x of [-0.8, 0.8]) { const p = cyl(0.55, 0.6, 0.08, toon('#c8ccd2'), 28); p.position.set(x, 0.04, 0.05); S.add(p); }
  // ---- retro design studio at z -40 (wood, drafting table, pinboard) ----
  const D = new THREE.Group(); D.position.set(0, 0, -40); g.add(D); const df = box(24, 0.1, 16, toon('#ffffff', { map: wood([6, 4]) }), false, true); df.position.y = -0.05; D.add(df);
  const dw = box(24, 8, 0.3, toon('#c8b48a')); dw.position.set(0, 4, -5); D.add(dw); const dado = box(24, 1.2, 0.34, toon('#7a5a38')); dado.position.set(0, 0.6, -5); D.add(dado);
  const pb = box(5.4, 3.0, 0.12, toon('#b88a5a')); pb.position.set(0.4, 3.6, -4.8); D.add(pb); const pf = box(5.6, 3.2, 0.1, toon('#5a3a22')); pf.position.set(0.4, 3.6, -4.86); D.add(pf);
  const pcol = ['#d82020', '#ff8a1a', '#e4d6b8', '#2f5fbf', '#3aa060', '#8a4ac0']; for (let i = 0; i < 6; i++) { const p = box(0.7, 0.9, 0.03, toon(pcol[i])); p.position.set(-1.6 + i * 0.75, 4.3, -4.72); D.add(p); const pin = cyl(0.05, 0.05, 0.04, toon('#e8e0c8'), 8); pin.rotation.x = Math.PI / 2; pin.position.set(-1.6 + i * 0.75, 4.7, -4.69); D.add(pin); }
  for (let i = 0; i < 3; i++) { const sk = mesh(new THREE.PlaneGeometry(1.3, 1.0), toon('#ffffff', { map: sketchTex() }), false, false); sk.position.set(-1.6 + i * 1.6, 2.85, -4.72); sk.rotation.z = (i - 1) * 0.06; D.add(sk); }
  const dt = box(2.6, 0.08, 1.6, toon('#e8dcc0')); dt.position.set(-0.6, 1.5, -2.2); dt.rotation.x = 0.35; D.add(dt); for (const [x, z] of [[-1.1, -0.6], [1.1, -0.6]]) { const l = box(0.1, 1.5, 0.1, toon('#5a3a22')); l.position.set(-0.6 + x, 0.75, -2.2 + z); D.add(l); }
  const lamp = new THREE.Group(); const la = box(0.06, 1.2, 0.06, toon('#2a2a2a')); la.position.y = 0.6; la.rotation.z = 0.5; lamp.add(la); const lh = mesh(new THREE.ConeGeometry(0.25, 0.35, 16, 1, true), toon('#3a7a5a', { side: THREE.DoubleSide })); lh.position.set(-0.4, 1.15, 0); lh.rotation.z = 2.4; lamp.add(lh); lamp.position.set(0.5, 1.6, -2.6); D.add(lamp);
  const sw = new THREE.Group(); D.add(sw); const swc = ['#d82020', '#ff8a1a', '#e4d6b8', '#2f5fbf']; for (let i = 0; i < 4; i++) { const s = box(0.5, 0.02, 0.4, toon(swc[i])); s.position.set(-1.4 + i * 0.55, 1.6 + 0.12 * (i / 3), -2.1 - 0.02 * i); s.rotation.x = 0.35; sw.add(s); }
  const cal = mesh(new THREE.PlaneGeometry(1.0, 1.3), toon('#ffffff', { map: calTex() }), false, false); cal.position.set(4.4, 3.8, -4.83); D.add(cal);
  g.userData = { mon, scr, sA, sB, studio: S, design: D, swatches: sw, fabBeige, fabBlue, testSeat: ts }; return g; }
function arcGeo() { const g = new THREE.Group(); return g; }
const chartTex = () => tex('chart', 512, 420, (g, w, h) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.fillStyle = '#222'; g.font = '900 38px Nunito, sans-serif'; g.textAlign = 'center'; g.fillText('HEART RATE', w / 2, 50);
  g.strokeStyle = '#444'; g.lineWidth = 4; g.beginPath(); g.moveTo(60, 80); g.lineTo(60, 360); g.lineTo(w - 30, 360); g.stroke();
  [['#d82020', 250], ['#ff8a1a', 220], ['#e8d020', 175], ['#2f5fbf', 105]].forEach(([c, hh], i) => { g.fillStyle = c; g.fillRect(100 + i * 100, 360 - hh, 64, hh); });
  g.fillStyle = '#2f5fbf'; g.font = '900 30px Nunito, sans-serif'; g.fillText('▼ CALM', 400, 400); });
const sketchTex = () => tex('sketch', 256, 200, (g, w, h) => { g.fillStyle = '#f4efe0'; g.fillRect(0, 0, w, h); g.strokeStyle = '#2a3a6a'; g.lineWidth = 4; g.beginPath(); g.moveTo(70, 160); g.lineTo(190, 160); g.lineTo(200, 120); g.lineTo(90, 120); g.lineTo(80, 40); g.lineTo(60, 40); g.lineTo(70, 160); g.stroke(); g.fillStyle = 'rgba(47,95,191,0.5)'; g.fillRect(72, 122, 120, 34); });
const calTex = () => tex('cal', 200, 260, (g, w, h) => { g.fillStyle = '#f4efe0'; g.fillRect(0, 0, w, h); g.fillStyle = '#b82020'; g.fillRect(0, 0, w, 70); g.fillStyle = '#fff'; g.font = '900 46px Nunito, sans-serif'; g.textAlign = 'center'; g.fillText('1962', w / 2, 52); g.fillStyle = '#555'; for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) g.fillRect(14 + c * 30, 90 + r * 32, 22, 22); });

// ---------- small props ----------
export function makeCup(fill = '#5a3418') { const g = new THREE.Group(); const c = cyl(0.11, 0.08, 0.26, toon('#f4f2ec'), 20); c.position.y = 0.13; g.add(c); const sl = cyl(0.115, 0.1, 0.1, toon('#c89a5a'), 20); sl.position.y = 0.14; g.add(sl);
  const lq = cyl(0.1, 0.1, 0.01, toon(fill), 20); lq.position.y = 0.24; g.add(lq); return g; }
export function makeBackpack(col = '#3a7a5a') { const g = new THREE.Group(); const b = rbox(0.5, 0.65, 0.28, 0.1, toon(col)); g.add(b); const p = rbox(0.38, 0.28, 0.1, 0.05, toon(col)); p.position.set(0, -0.12, 0.16); g.add(p); const z = box(0.3, 0.02, 0.02, toon('#d8d8d0')); z.position.set(0, 0.0, 0.215); g.add(z); return g; }
export function makeHeart() { const s = new THREE.Shape(); s.moveTo(0, -0.9); s.bezierCurveTo(-1.6, 0.1, -0.8, 1.2, 0, 0.45); s.bezierCurveTo(0.8, 1.2, 1.6, 0.1, 0, -0.9); const g = new THREE.Group(); g.add(prism(s, 0.4, toon('#e8304a', { emissive: '#e8304a', ei: 0.35 }), 16)); return g; }
export function makeZ() { const s = new THREE.Shape(); s.moveTo(-0.5, 0.5); s.lineTo(0.5, 0.5); s.lineTo(0.5, 0.32); s.lineTo(-0.18, -0.32); s.lineTo(0.5, -0.32); s.lineTo(0.5, -0.5); s.lineTo(-0.5, -0.5); s.lineTo(-0.5, -0.32); s.lineTo(0.18, 0.32); s.lineTo(-0.5, 0.32); s.lineTo(-0.5, 0.5);
  const g = new THREE.Group(); const m = mesh(new THREE.ShapeGeometry(s), flat('#ffffff', { side: THREE.DoubleSide, transparent: true }), false, false); g.add(m); return g; }
export function makeBubble() { const g = new THREE.Group(); const m = toon('#ffffff', { emissive: '#ffffff', ei: 0.4 }); const b = rbox(1.8, 1.2, 0.1, 0.5, m, false, false); g.add(b); for (const [x, y, r] of [[-0.6, -0.8, 0.14], [-0.85, -1.05, 0.08]]) { const c = mesh(new THREE.SphereGeometry(r, 12, 10), m, false, false); c.position.set(x, y, 0); g.add(c); }
  const sk = mesh(new THREE.PlaneGeometry(1.4, 0.9), toon('#ffffff', { map: sketchTex(), transparent: true }), false, false); sk.position.z = 0.06; g.add(sk); return g; }
export function makeStain(col = '#5a3418') { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); const r = rng(8); g.fillStyle = col; g.beginPath(); for (let i = 0; i <= 40; i++) { const a = i / 40 * Math.PI * 2, rr = 80 + r() * 30 + Math.sin(a * 3) * 14; i ? g.lineTo(128 + Math.cos(a) * rr, 128 + Math.sin(a) * rr) : g.moveTo(128 + Math.cos(a) * rr, 128 + Math.sin(a) * rr); } g.fill();
  for (let i = 0; i < 8; i++) { g.beginPath(); g.arc(128 + (r() - 0.5) * 220, 128 + (r() - 0.5) * 220, 5 + r() * 10, 0, 7); g.fill(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const m = mesh(new THREE.PlaneGeometry(0.5, 0.5), new THREE.MeshToonMaterial({ map: t, transparent: true, depthWrite: false, color: '#ffffff' }), false, false); m.userData.noInk = true; m.rotation.x = -Math.PI / 2; return m; }
