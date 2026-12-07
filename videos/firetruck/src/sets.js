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
export function makeRegister() { const g = new THREE.Group(); const brass = toon('#c8a040', { emissive: '#3a2a00', ei: 0.3 }), dark = toon('#3a2a1a');
  const base = box(0.62, 0.18, 0.52, dark); base.position.y = 0.09; g.add(base); const body = box(0.56, 0.32, 0.38, brass); body.position.set(0, 0.34, -0.04); g.add(body);
  const top = box(0.42, 0.2, 0.12, brass); top.position.set(0, 0.6, -0.16); g.add(top); const disp = mesh(new THREE.PlaneGeometry(0.32, 0.12), toon('#ffffff', { map: signTex('$ 0.05', '#f4f0e6', '#222', 128, 48, 30) })); disp.position.set(0, 0.62, -0.098); g.add(disp);
  for (let r = 0; r < 3; r++) for (let i = 0; i < 5; i++) { const k = cyl(0.025, 0.025, 0.03, toon('#f4f0e6'), 8); k.rotation.x = Math.PI / 2 - 0.6; k.position.set(-0.2 + i * 0.1, 0.3 + r * 0.06, 0.16 - r * 0.03); g.add(k); }
  const crank = cyl(0.02, 0.02, 0.2, brass, 6); crank.rotation.z = Math.PI / 2; crank.position.set(0.38, 0.35, 0); g.add(crank);
  const drawer = new THREE.Group(); const df = box(0.58, 0.14, 0.48, dark); drawer.add(df); const tray = box(0.5, 0.02, 0.4, toon('#6a4a2e')); tray.position.y = 0.065; drawer.add(tray);
  drawer.position.set(0, 0.09, 0.0); g.add(drawer); g.userData.drawer = drawer; return g; }

export const CITY = new THREE.Vector3(0, 0, 0), HW = new THREE.Vector3(600, 0, 0), FAC = new THREE.Vector3(900, 0, 0), MOD = new THREE.Vector3(1500, 0, 0);
export { box, cyl, v };

// ---------- textures ----------
const cobble = rep => tex('cobble', 512, 512, (g, w, h) => { const r = rng(7); g.fillStyle = '#4a4440'; g.fillRect(0, 0, w, h); const S = 42;
  for (let y = 0, row = 0; y < h; y += S * 0.6, row++) for (let x = -S; x < w + S; x += S) { const ox = (row % 2) * S * 0.5; const l = 0.75 + r() * 0.3; g.fillStyle = `rgb(${Math.round(150 * l)},${Math.round(140 * l)},${Math.round(128 * l)})`; g.beginPath(); g.roundRect(x + ox + 2, y + 2, S - 4, S * 0.6 - 4, 8); g.fill(); g.fillStyle = 'rgba(255,255,255,0.08)'; g.fillRect(x + ox + 6, y + 4, S - 14, 4); } }, rep);
const paving = rep => tex('paving', 256, 256, (g, w, h) => { const r = rng(8); for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { const l = 0.85 + r() * 0.15; g.fillStyle = `rgb(${Math.round(176 * l)},${Math.round(168 * l)},${Math.round(152 * l)})`; g.fillRect(x, y, 64, 64); } g.strokeStyle = 'rgba(40,30,20,0.35)'; g.lineWidth = 3; for (let x = 0; x <= w; x += 64) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); g.beginPath(); g.moveTo(0, x); g.lineTo(w, x); g.stroke(); } }, rep);
const asphalt = rep => tex('asph', 256, 256, (g, w, h) => { g.fillStyle = '#4a4a4e'; g.fillRect(0, 0, w, h); const r = rng(41); for (let i = 0; i < 6000; i++) { const l = 55 + r() * 45; g.fillStyle = `rgba(${l},${l},${l + 4},0.5)`; g.fillRect(r() * w, r() * h, 2, 2); } }, rep);
const brickC = (c, rep) => tex('brk' + c, 512, 512, (g, w, h) => { const r = rng(21); const C = new THREE.Color(c); g.fillStyle = '#d8cbb5'; g.fillRect(0, 0, w, h); const bw = 64, bh = 28; for (let y = 0; y < h; y += bh) for (let x = -bw; x < w; x += bw) { const ox = (y / bh % 2) * bw / 2; const l = 0.8 + r() * 0.3; g.fillStyle = `rgb(${Math.round(C.r * 255 * l)},${Math.round(C.g * 255 * l)},${Math.round(C.b * 255 * l)})`; g.fillRect(x + ox + 2, y + 2, bw - 4, bh - 4); } }, rep);
const stripes = (a, b, rep) => tex('str' + a + b, 128, 128, (g, w, h) => { for (let x = 0; x < w; x += 32) { g.fillStyle = a; g.fillRect(x, 0, 16, h); g.fillStyle = b; g.fillRect(x + 16, 0, 16, h); } }, rep);
const shutter = rep => tex('shut', 128, 128, (g, w, h) => { g.fillStyle = '#c8ccd0'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 8) { g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(0, y, w, 2); } }, rep);
const lane = rep => tex('lane', 64, 256, (g, w, h) => { g.fillStyle = '#4a4a4e'; g.fillRect(0, 0, w, h); g.fillStyle = '#f0e8c8'; g.fillRect(w / 2 - 4, 0, 8, h / 2); }, rep);

// ---------- spoked wheel ----------
export function makeWheel(R, col = '#2a2420', spokes = 12, w = 0.07, hubCol = null) { const g = new THREE.Group(); const m = toon(col);
  const rim = mesh(new THREE.TorusGeometry(R, w * 0.5, 6, 28), m); g.add(rim); const tyre = mesh(new THREE.TorusGeometry(R + w * 0.2, w * 0.32, 6, 28), toon('#1d1b1e')); g.add(tyre);
  for (let i = 0; i < spokes; i++) { const s = box(0.035, R, 0.03, m); s.position.set(0, R / 2, 0); const p = new THREE.Group(); p.rotation.z = i / spokes * Math.PI * 2; p.add(s); g.add(p); }
  const hub = cyl(R * 0.16, R * 0.16, w * 1.6, toon(hubCol || col), 12); hub.rotation.x = Math.PI / 2; g.add(hub); return g; } // axle along z

// ---------- horse ----------
export function makeHorse(col = '#7a4a2a', mane = '#2a1a12') { const g = new THREE.Group(); const m = toon(col), dk = toon(mane), hoofM = toon('#1d1b1e');
  const body = new THREE.Group(); body.position.y = 1.25; g.add(body);
  const torso = mesh(new THREE.CapsuleGeometry(0.34, 0.95, 6, 14), m); torso.rotation.x = Math.PI / 2; body.add(torso);
  const neck = new THREE.Group(); neck.position.set(0, 0.15, 0.62); body.add(neck); const nk = mesh(new THREE.CapsuleGeometry(0.17, 0.5, 4, 10), m); nk.position.set(0, 0.3, 0.12); nk.rotation.x = 0.55; neck.add(nk);
  const head = new THREE.Group(); head.position.set(0, 0.62, 0.3); neck.add(head); const hd = mesh(new THREE.CapsuleGeometry(0.13, 0.42, 4, 10), m); hd.rotation.x = 1.9; hd.position.set(0, -0.05, 0.18); head.add(hd);
  const muz = mesh(new THREE.SphereGeometry(0.13, 10, 8), toon('#4a3020')); muz.position.set(0, -0.17, 0.42); head.add(muz);
  for (const sx of [-1, 1]) { const ear = mesh(new THREE.ConeGeometry(0.05, 0.16, 6), m); ear.position.set(sx * 0.08, 0.14, 0.0); head.add(ear); const eye = mesh(new THREE.SphereGeometry(0.035, 8, 6), toon('#16121a')); eye.position.set(sx * 0.12, 0.02, 0.12); head.add(eye); const hl = mesh(new THREE.SphereGeometry(0.012, 6, 4), toon('#ffffff', { emissive: '#ffffff', ei: 1 }), false, false); hl.position.set(sx * 0.14, 0.04, 0.14); head.add(hl); }
  const mn = box(0.06, 0.12, 0.62, dk); mn.position.set(0, 0.42, 0.1); mn.rotation.x = 0.85; neck.add(mn); const fl = box(0.07, 0.06, 0.16, dk); fl.position.set(0, 0.16, 0.12); head.add(fl);
  const tail = new THREE.Group(); tail.position.set(0, 0.15, -0.72); body.add(tail); const tl = mesh(new THREE.CapsuleGeometry(0.07, 0.5, 4, 8), dk); tl.position.set(0, -0.28, -0.08); tl.rotation.x = -0.3; tail.add(tl);
  const legs = []; for (const [x, z] of [[-0.17, 0.48], [0.17, 0.48], [-0.17, -0.48], [0.17, -0.48]]) { const lg = new THREE.Group(); lg.position.set(x, -0.15, z); body.add(lg); const u = cyl(0.075, 0.055, 0.6, m, 8); u.position.y = -0.3; lg.add(u);
    const low = new THREE.Group(); low.position.y = -0.6; lg.add(low); const lw = cyl(0.045, 0.045, 0.45, m, 8); lw.position.y = -0.22; low.add(lw); const hf = cyl(0.065, 0.07, 0.1, hoofM, 8); hf.position.y = -0.47; low.add(hf); lg.userData.low = low; legs.push(lg); }
  const harness = mesh(new THREE.TorusGeometry(0.33, 0.05, 6, 16), toon('#3a2418')); harness.position.set(0, 0.05, 0.45); body.add(harness); const collar = mesh(new THREE.TorusGeometry(0.2, 0.06, 6, 14), toon('#5a3a22')); collar.position.set(0, 0.1, 0.1); collar.rotation.x = -0.55; neck.add(collar);
  g.userData = { body, neck, head, tail, legs }; return g; }
export function poseHorse(h, f, gallop = 1, ph = 0) { const u = h.userData; const t = f * 0.42 * gallop + ph; const a = 0.55 * gallop;
  [0, 0.6, Math.PI, Math.PI + 0.6].forEach((o, i) => { const s = Math.sin(t + o); u.legs[i].rotation.x = s * a; u.legs[i].userData.low.rotation.x = (i < 2 ? -1 : 1) * Math.max(0, Math.cos(t + o)) * 0.8 * gallop; });
  u.body.position.y = 1.25 + Math.abs(Math.sin(t)) * 0.08 * gallop; u.body.rotation.x = Math.sin(t) * 0.05 * gallop; u.neck.rotation.x = Math.sin(t + 1) * 0.12 * gallop; u.tail.rotation.x = 0.4 * gallop + Math.sin(t * 1.5) * 0.2; u.head.rotation.x = Math.sin(f * 0.05 + ph) * 0.06; }

// ---------- fire wagon (horse-drawn). Front = +z. painted: null = bare wood ----------
export function makeWagon(paint = null) { const g = new THREE.Group(); const wood = paint ? toon(paint, { emissive: paint, ei: 0.12 }) : toon('#ffffff', { map: planks([2, 1]) }); const trim = toon(paint ? '#e8c050' : '#5a3a22');
  const brass = toon('#d8b040', { emissive: '#6a4a00', ei: 0.35 });
  const bed = box(1.5, 0.12, 3.4, wood); bed.position.set(0, 1.0, 0); g.add(bed);
  for (const sx of [-1, 1]) { const sd = box(0.08, 0.55, 3.4, wood); sd.position.set(sx * 0.75, 1.33, 0); g.add(sd); const st = box(0.1, 0.06, 3.45, trim); st.position.set(sx * 0.76, 1.62, 0); g.add(st); const sb = box(0.1, 0.05, 3.45, trim); sb.position.set(sx * 0.76, 1.08, 0); g.add(sb); }
  const back = box(1.5, 0.55, 0.08, wood); back.position.set(0, 1.33, -1.7); g.add(back);
  const seatBox = box(1.4, 0.7, 0.7, wood); seatBox.position.set(0, 1.4, 1.35); g.add(seatBox); const seat = box(1.4, 0.1, 0.55, toon('#3a2418')); seat.position.set(0, 1.8, 1.3); g.add(seat); const sback = box(1.4, 0.4, 0.08, wood); sback.position.set(0, 2.0, 1.02); g.add(sback);
  const foot = box(1.3, 0.06, 0.5, wood); foot.position.set(0, 1.35, 1.85); foot.rotation.x = -0.4; g.add(foot);
  // hose reel
  const reel = new THREE.Group(); reel.position.set(0, 1.75, -0.9); g.add(reel); const drum = cyl(0.42, 0.42, 1.1, toon('#d8cdb0'), 20); drum.rotation.z = Math.PI / 2; reel.add(drum);
  for (let i = 0; i < 6; i++) { const t = mesh(new THREE.TorusGeometry(0.44, 0.04, 6, 24), toon('#c8b890')); t.rotation.y = Math.PI / 2; t.position.x = -0.45 + i * 0.18; reel.add(t); }
  for (const sx of [-1, 1]) { const d = cyl(0.5, 0.5, 0.05, wood, 20); d.rotation.z = Math.PI / 2; d.position.x = sx * 0.58; reel.add(d); }
  // ladders along the sides
  for (const sx of [-1, 1]) { const ld = new THREE.Group(); ld.position.set(sx * 0.86, 1.45, -0.1); g.add(ld); for (const y of [-0.12, 0.12]) { const r = box(0.05, 0.05, 3.6, toon('#c8a070')); r.position.y = y; ld.add(r); } for (let i = 0; i < 12; i++) { const rg = box(0.04, 0.26, 0.04, toon('#b89060')); rg.position.z = -1.7 + i * 0.31; ld.add(rg); } }
  const bellPost = cyl(0.03, 0.03, 0.5, brass, 6); bellPost.position.set(0.55, 2.0, 1.75); g.add(bellPost); const bell = cyl(0.06, 0.15, 0.2, brass, 14); bell.position.set(0.55, 2.2, 1.75); g.add(bell);
  for (const sx of [-1, 1]) { const lamp = box(0.14, 0.2, 0.14, brass); lamp.position.set(sx * 0.72, 1.85, 1.7); g.add(lamp); const gl = box(0.1, 0.12, 0.02, toon('#ffe08a', { emissive: '#ffb030', ei: 1.0 }), false, false); gl.position.set(sx * 0.72, 1.85, 1.78); g.add(gl); }
  const pole = cyl(0.04, 0.05, 2.6, toon('#5a3a22'), 8); pole.rotation.x = Math.PI / 2 - 0.08; pole.position.set(0, 0.95, 2.9); g.add(pole);
  const axleM = toon('#2a2420'); const wheels = []; for (const [z, R] of [[1.15, 0.55], [-1.15, 0.68]]) { const ax = cyl(0.04, 0.04, 1.8, axleM, 6); ax.rotation.z = Math.PI / 2; ax.position.set(0, R, z); g.add(ax); for (const sx of [-1, 1]) { const w = makeWheel(R, paint ? '#e8c050' : '#4a3020', 12, 0.08, paint ? '#d8b040' : null); w.rotation.y = Math.PI / 2; w.position.set(sx * 0.92, R, z); g.add(w); wheels.push({ w, R }); } }
  if (paint) { const plate = mesh(new THREE.PlaneGeometry(1.1, 0.32), toon('#ffffff', { map: signTex('VOLUNTEER', paint, '#f4e0a0', 400, 116, 64) })); for (const sx of [-1, 1]) { const p = plate.clone(); p.position.set(sx * 0.795, 1.33, -0.2); p.rotation.y = sx * Math.PI / 2; g.add(p); } }
  g.userData = { wheels, wood }; return g; }
export function spinWheels(o, dist) { o.userData.wheels.forEach(({ w, R }) => { w.rotation.z = -dist / R; }); }

// ---------- Model T (black). Front = +z ----------
const MT = {};
export function makeModelT(col = '#141416') { const g = new THREE.Group(); const k = col; MT[k] ||= { b: toon(col), d: toon('#0c0c0e'), c: toon('#c8ccd2', { emissive: '#3a3a3a', ei: 0.3 }), s: toon('#3a2a22'), gl: toon('#bcd8e8', { transparent: true, opacity: 0.3, depthWrite: false }) }; const M = MT[k];
  const hood = box(0.75, 0.55, 1.0, M.b); hood.position.set(0, 1.15, 1.1); g.add(hood); const rad = box(0.8, 0.7, 0.1, M.d); rad.position.set(0, 1.2, 1.62); g.add(rad); const cap = cyl(0.05, 0.05, 0.08, M.c, 8); cap.position.set(0, 1.6, 1.62); g.add(cap);
  const cowl = box(1.2, 0.7, 0.4, M.b); cowl.position.set(0, 1.25, 0.45); g.add(cowl); const tub = box(1.3, 0.6, 1.5, M.b); tub.position.set(0, 1.2, -0.5); g.add(tub);
  const seat1 = box(1.1, 0.35, 0.45, M.s); seat1.position.set(0, 1.55, 0.05); g.add(seat1); const seat2 = box(1.1, 0.4, 0.45, M.s); seat2.position.set(0, 1.6, -0.9); g.add(seat2);
  const ws = box(1.15, 0.55, 0.02, M.gl, false, false); ws.position.set(0, 1.85, 0.62); g.add(ws); const wf = box(1.2, 0.04, 0.04, M.d); wf.position.set(0, 2.12, 0.62); g.add(wf);
  const top = box(1.35, 0.06, 1.9, M.d); top.position.set(0, 2.35, -0.35); g.add(top); for (const [x, z] of [[-0.62, 0.6], [0.62, 0.6], [-0.62, -1.25], [0.62, -1.25]]) { const p = cyl(0.025, 0.025, 0.85, M.d, 5); p.position.set(x, 1.92, z); g.add(p); }
  const back = box(1.35, 0.6, 0.06, M.d); back.position.set(0, 2.05, -1.28); back.rotation.x = 0.15; g.add(back);
  for (const sx of [-1, 1]) { const rb = box(0.25, 0.04, 2.4, M.d); rb.position.set(sx * 0.82, 0.62, 0.05); g.add(rb); for (const z of [1.25, -1.05]) { const fd = mesh(new THREE.TorusGeometry(0.44, 0.1, 4, 14, Math.PI), M.d); fd.rotation.y = Math.PI / 2; fd.scale.set(1, 1, 2.2); fd.position.set(sx * 0.82, 0.48, z); g.add(fd); }
    const hl = cyl(0.11, 0.09, 0.16, M.d, 10); hl.rotation.x = Math.PI / 2; hl.position.set(sx * 0.48, 1.2, 1.72); g.add(hl); const lens = cyl(0.085, 0.085, 0.02, toon('#fff4c8', { emissive: '#ffe8a0', ei: 0.5 }), 10); lens.rotation.x = Math.PI / 2; lens.position.set(sx * 0.48, 1.2, 1.8); g.add(lens); }
  const sw = mesh(new THREE.TorusGeometry(0.16, 0.02, 5, 14), M.d); sw.position.set(0.3, 1.85, 0.3); sw.rotation.x = -0.9; g.add(sw);
  const wheels = []; for (const z of [1.25, -1.05]) for (const sx of [-1, 1]) { const w = makeWheel(0.4, '#1a1a1c', 10, 0.07); w.rotation.y = Math.PI / 2; w.position.set(sx * 0.75, 0.42, z); g.add(w); wheels.push({ w, R: 0.4 }); }
  g.userData = { wheels }; return g; }

// ---------- modern fire truck. Front = +z ----------
export function makeTruck(col = '#c81e1e', lime = false) { const g = new THREE.Group(); const body = toon(col, { emissive: col, ei: lime ? 0.25 : 0.06 }); const chrome = toon('#d8dce2', { emissive: '#4a4a4a', ei: 0.35 }), dark = toon('#1d1d22'), glass = toon('#2a3a4a', { emissive: '#1a2a3a', ei: 0.3 });
  const cab = box(2.5, 2.1, 2.4, body); cab.position.set(0, 1.85, 3.0); g.add(cab); const ws = box(2.3, 0.9, 0.05, glass); ws.position.set(0, 2.35, 4.22); g.add(ws); for (const sx of [-1, 1]) { const sw = box(0.05, 0.8, 1.2, glass); sw.position.set(sx * 1.26, 2.35, 3.3); g.add(sw); }
  const grille = box(1.4, 0.6, 0.06, chrome); grille.position.set(0, 1.35, 4.23); g.add(grille); const bump = box(2.6, 0.3, 0.3, chrome); bump.position.set(0, 0.75, 4.3); g.add(bump);
  for (const sx of [-1, 1]) { const hl = box(0.35, 0.22, 0.06, toon('#fff8e0', { emissive: '#fff0c0', ei: 1.0 })); hl.position.set(sx * 0.9, 1.3, 4.24); g.add(hl); }
  const rear = box(2.5, 2.3, 5.6, body); rear.position.set(0, 1.95, -1.1); g.add(rear);
  for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) { const d = box(0.04, 1.4, 1.5, toon('#ffffff', { map: shutter([1, 4]) })); d.position.set(sx * 1.26, 1.9, -3.1 + i * 1.75); g.add(d); }
  for (const sx of [-1, 1]) { const st = box(0.05, 0.18, 8.0, toon(lime ? '#ffffff' : '#f4f4f0', { emissive: '#ffffff', ei: 0.3 })); st.position.set(sx * 1.27, 1.05, 0.2); g.add(st); }
  const ldr = new THREE.Group(); ldr.position.set(0, 3.2, -0.6); g.add(ldr); for (const x of [-0.55, 0.55]) { const r = box(0.08, 0.12, 7.4, chrome); r.position.x = x; ldr.add(r); } for (let i = 0; i < 18; i++) { const rg = box(1.1, 0.05, 0.05, chrome); rg.position.z = -3.5 + i * 0.41; ldr.add(rg); }
  const bar = new THREE.Group(); bar.position.set(0, 3.0, 3.2); g.add(bar); const lights = []; for (let i = 0; i < 6; i++) { const L = box(0.34, 0.16, 0.3, toon(i % 2 ? '#ffffff' : '#ff2020', { emissive: i % 2 ? '#ffffff' : '#ff1010', ei: 0.4 })); L.position.x = -0.9 + i * 0.36; bar.add(L); lights.push(L); }
  const wheels = []; for (const z of [2.9, -1.0, -2.6]) for (const sx of [-1, 1]) { const w = new THREE.Group(); const t = cyl(0.55, 0.55, 0.4, dark, 18); t.rotation.z = Math.PI / 2; w.add(t); const hub = cyl(0.28, 0.28, 0.42, chrome, 12); hub.rotation.z = Math.PI / 2; w.add(hub); w.position.set(sx * 1.1, 0.55, z); g.add(w); }
  const sign = mesh(new THREE.PlaneGeometry(2.0, 0.4), toon('#ffffff', { map: signTex('FIRE RESCUE', col, lime ? '#1d1d22' : '#ffffff', 512, 100, 56, false) })); for (const sx of [-1, 1]) { const p = sign.clone(); p.position.set(sx * 1.265, 2.85, -1.1); p.rotation.y = sx * Math.PI / 2; g.add(p); }
  g.userData = { lights }; return g; }
export function flashTruck(t, f, on = 1) { t.userData.lights.forEach((L, i) => { const k = ((Math.floor(f / 4) + (i % 2)) % 2) * on; L.material.emissiveIntensity = 0.3 + k * 2.2; }); }

// ---------- small props ----------
export function makeCan(col = '#141416', label = '#e8dcc0', s = 1) { const g = new THREE.Group(); const c = cyl(0.11, 0.11, 0.24, toon(col, { emissive: col, ei: col === '#e01818' ? 0.35 : 0.05 }), 16); c.position.y = 0.12; g.add(c);
  const lb = cyl(0.112, 0.112, 0.1, toon(label), 16); lb.position.y = 0.12; g.add(lb); const lid = cyl(0.105, 0.105, 0.015, toon('#a8acb2'), 16); lid.position.y = 0.245; g.add(lid);
  const h = mesh(new THREE.TorusGeometry(0.1, 0.008, 4, 16, Math.PI), toon('#8a8e94')); h.position.y = 0.25; g.add(h); g.scale.setScalar(s); return g; }
export function makeSiren() { const g = new THREE.Group(); const c = toon('#d8dce2', { emissive: '#4a4a4a', ei: 0.3 }); const horn = cyl(0.12, 0.32, 0.5, c, 16); horn.rotation.x = Math.PI / 2; g.add(horn); const b = cyl(0.14, 0.14, 0.3, c, 12); b.rotation.x = Math.PI / 2; b.position.z = -0.35; g.add(b); const grill = cyl(0.3, 0.3, 0.02, toon('#2a2a2e'), 16); grill.rotation.x = Math.PI / 2; grill.position.z = 0.26; g.add(grill); return g; }
export function makeLightbar() { const g = new THREE.Group(); const base = box(1.6, 0.12, 0.35, toon('#1d1d22')); g.add(base); const lights = []; for (let i = 0; i < 6; i++) { const col = i < 3 ? '#ff2020' : '#2f6fff'; const L = box(0.24, 0.16, 0.3, toon(col, { emissive: col, ei: 1 })); L.position.set(-0.65 + i * 0.26, 0.13, 0); g.add(L); lights.push(L); } g.userData.lights = lights; return g; }
export function makeX() { const g = new THREE.Group(); const m = toon('#ff2a1a', { emissive: '#ff2a1a', ei: 0.9 }); for (const s of [-1, 1]) { const b = box(0.16, 1.1, 0.06, m, false, false); b.rotation.z = s * Math.PI / 4; g.add(b); } g.traverse(o => o.userData.noInk = false); return g; }
export function makeHandBell() { const g = new THREE.Group(); const brass = toon('#d8b040', { emissive: '#6a4a00', ei: 0.4 }); const h = cyl(0.025, 0.025, 0.18, toon('#5a3a22'), 6); h.position.y = 0.09; g.add(h); const b = cyl(0.04, 0.1, 0.13, brass, 14); b.position.y = -0.06; g.add(b); return g; } // handle up from hand
export function makeBrush() { const g = new THREE.Group(); const h = cyl(0.02, 0.02, 0.3, toon('#a8743e'), 6); h.position.y = -0.15; g.add(h); const fer = box(0.12, 0.06, 0.03, toon('#c8ccd2')); fer.position.y = -0.32; g.add(fer); const br = box(0.11, 0.1, 0.035, toon('#e01818', { emissive: '#e01818', ei: 0.3 })); br.position.y = -0.4; g.add(br); return g; }
function makeLamp(gas = true) { const g = new THREE.Group(); const m = toon('#1f2a24'); const p = cyl(0.06, 0.09, 3.6, m, 8); p.position.y = 1.8; g.add(p); const hd = cyl(0.22, 0.12, 0.4, m, 6); hd.position.y = 3.8; g.add(hd); const gl = cyl(0.17, 0.12, 0.3, toon('#ffe8a0', { emissive: '#ffd070', ei: gas ? 0.6 : 1.4 }), 6); gl.position.y = 3.78; g.add(gl); const cap = cyl(0.02, 0.26, 0.15, m, 6); cap.position.y = 4.08; g.add(cap); g.userData.glow = gl; return g; }
const SHOPS = [['BAKERY', '#7a2a22'], ['TAILOR', '#1f3a5a'], ['DRUGS', '#2a5a3a'], ['HOTEL', '#5a2a4a'], ['BANK', '#3a3a3a'], ['CIGARS', '#6a4a1a'], ['DRY GOODS', '#2a4a5a'], ['BARBER', '#7a1e24'], ['SHOES', '#3a2a5a'], ['CAFE', '#5a3a1a'], ['GROCER', '#2a5a2a'], ['PRINTER', '#4a2a2a']];
const BRICKS = ['#a8503a', '#8a4030', '#b8683e', '#9a5a48', '#7a4a3a', '#c07850', '#8a6a5a'];
// building row along x, facades facing +z (dir=1) or -z (dir=-1), front face at z=zf
function buildingRow(x0, x1, zf, dir, seed, skip = []) { const g = new THREE.Group(); const r = rng(seed); let x = x0; let n = 0;
  while (x < x1) { const w = 6 + Math.floor(r() * 4) * 1.5; const cx = x + w / 2; x += w; if (skip.some(([a, b]) => cx > a && cx < b)) continue; const h = 7 + Math.floor(r() * 4) * 2.6; const col = BRICKS[Math.floor(r() * BRICKS.length)];
    const b = new THREE.Group(); b.position.set(cx, 0, zf - dir * 4); if (dir < 0) b.rotation.y = Math.PI; g.add(b);
    const body = box(w - 0.1, h, 8, toon('#ffffff', { map: brickC(col, [w / 2.5, h / 2.5]) })); body.position.y = h / 2; b.add(body);
    const corn = box(w + 0.1, 0.45, 8.4, toon('#d8ccb0')); corn.position.y = h + 0.1; b.add(corn); const corn2 = box(w, 0.2, 8.25, toon('#c8b898')); corn2.position.y = 3.4; b.add(corn2);
    const nw = Math.max(2, Math.floor((w - 1) / 1.6)); for (let fl = 1; fl * 2.6 + 1.6 < h; fl++) for (let i = 0; i < nw; i++) { const wx = -w / 2 + (i + 0.5) * (w / nw); const lit = r() < 0.25; const win = box(0.85, 1.4, 0.1, toon(lit ? '#ffd890' : '#2a3440', lit ? { emissive: '#ffb850', ei: 0.6 } : { emissive: '#4a6a8a', ei: 0.2 })); win.position.set(wx, fl * 2.6 + 1.6, 4.0); b.add(win);
      const sill = box(1.05, 0.12, 0.22, toon('#e0d4b8')); sill.position.set(wx, fl * 2.6 + 0.85, 4.05); b.add(sill); const lin = box(1.05, 0.15, 0.16, toon('#e0d4b8')); lin.position.set(wx, fl * 2.6 + 2.38, 4.04); b.add(lin); }
    const [nm, sc] = SHOPS[(n + seed) % SHOPS.length]; n++;
    const shopW = box(w - 1.6, 1.9, 0.1, toon('#3a4a58', { emissive: '#ffcf8a', ei: 0.18 })); shopW.position.set(-0.4, 1.5, 4.02); b.add(shopW); const door = box(1.0, 2.3, 0.12, toon('#4a2a18')); door.position.set(w / 2 - 1.0, 1.15, 4.02); b.add(door);
    const sign = mesh(new THREE.PlaneGeometry(w - 1.2, 0.62), toon('#ffffff', { map: signTex(nm, sc, '#f4e8c8', 512, 96, 60) })); sign.position.set(0, 2.95, 4.08); b.add(sign);
    const aw = box(w - 1.2, 0.08, 1.4, toon('#ffffff', { map: stripes(sc, '#efe6d0', [w / 2, 1]) })); aw.position.set(0, 2.6, 4.7); aw.rotation.x = 0.32; b.add(aw); }
  return g; }

// ---------- CITY: early-1900s main street along x. Street z in [-6,6], sidewalks to +-9, facades at |z|=9 ----------
export function makeCity() { const g = new THREE.Group(); g.position.copy(CITY);
  const road = mesh(new THREE.PlaneGeometry(400, 12), toon('#ffffff', { map: cobble([120, 4]) }), false, true); road.rotation.x = -Math.PI / 2; g.add(road);
  for (const sz of [-1, 1]) { const sw = box(400, 0.18, 3, toon('#ffffff', { map: paving([130, 1]) }), false, true); sw.position.set(0, 0.09, sz * 7.5); g.add(sw); const kerb = box(400, 0.2, 0.15, toon('#8a8478')); kerb.position.set(0, 0.1, sz * 6.05); g.add(kerb); }
  const far = mesh(new THREE.PlaneGeometry(800, 800), toon('#6a6458'), false, true); far.rotation.x = -Math.PI / 2; far.position.y = -0.02; g.add(far);
  g.add(buildingRow(-200, 200, -9, 1, 3, [[-7, 7], [34, 46]])); g.add(buildingRow(-200, 200, 9, -1, 11));
  // fire house (north side, x in -7..7)
  const fh = new THREE.Group(); fh.position.set(0, 0, -13); g.add(fh); const fw = toon('#ffffff', { map: brickC('#9a3a2a', [6, 5]) }); const fb = box(14, 12, 8, fw); fb.position.y = 6; fh.add(fb);
  for (const x of [-3.2, 3.2]) { const arch = mesh(new THREE.RingGeometry(1.75, 2.05, 24, 1, 0, Math.PI), toon('#e8dcc0', { side: THREE.DoubleSide })); arch.position.set(x, 4.62, 4.12); fh.add(arch);
    const door = box(3.6, 4.6, 0.12, toon('#4a2418')); door.position.set(x, 2.3, 4.05); fh.add(door); for (let i = 0; i < 4; i++) { const pn = box(0.08, 4.2, 0.05, toon('#2a140c')); pn.position.set(x - 1.35 + i * 0.9, 2.3, 4.13); fh.add(pn); }
    const fan = mesh(new THREE.CircleGeometry(1.75, 20, 0, Math.PI), toon('#ffd890', { emissive: '#ffb850', ei: 0.5 })); fan.position.set(x, 4.62, 4.1); fh.add(fan); }
  const fsign = mesh(new THREE.PlaneGeometry(9, 1.2), toon('#ffffff', { map: signTex('VOLUNTEER FIRE CO.', '#1d1b24', '#f0d070', 900, 120, 70) })); fsign.position.set(0, 7.6, 4.06); fh.add(fsign);
  for (const x of [-4, -1.3, 1.3, 4]) { const wn = box(1.2, 2.0, 0.1, toon('#2a3440', { emissive: '#4a6a8a', ei: 0.2 })); wn.position.set(x, 9.6, 4.02); fh.add(wn); }
  const tower = box(3, 5, 3, fw); tower.position.set(4.5, 14.5, -1.5); fh.add(tower); const tr = mesh(new THREE.ConeGeometry(2.4, 2.6, 4), toon('#2e3236')); tr.rotation.y = Math.PI / 4; tr.position.set(4.5, 18.3, -1.5); fh.add(tr);
  const fcorn = box(14.4, 0.6, 8.4, toon('#d8ccb0')); fcorn.position.y = 12.1; fh.add(fcorn);
  // hardware store front (north side x 34..46)
  const hs = new THREE.Group(); hs.position.set(40, 0, -13); g.add(hs); const hb = box(12, 9, 8, toon('#ffffff', { map: brickC('#b8683e', [5, 4]) })); hb.position.y = 4.5; hs.add(hb);
  const hsign = mesh(new THREE.PlaneGeometry(9, 1.3), toon('#ffffff', { map: signTex('HARDWARE', '#2a4a2a', '#f4e8c8', 700, 110, 74) })); hsign.position.set(0, 4.0, 4.06); hs.add(hsign);
  const hwin = box(8, 2.4, 0.1, toon('#3a4a58', { emissive: '#ffcf8a', ei: 0.25 })); hwin.position.set(-1.2, 1.6, 4.02); hs.add(hwin); const hdoor = box(1.4, 2.6, 0.12, toon('#3a2418')); hdoor.position.set(4.3, 1.3, 4.04); hs.add(hdoor);
  for (let i = 0; i < 7; i++) { const c = makeCan(['#141416', '#3a2a1a', '#4a4a4a', '#2a3a2a', '#141416', '#5a4a3a', '#141416'][i], '#e8dcc0', 1.6); c.position.set(-4.6 + i * 1.0, 0.45, 3.7); hs.add(c); }
  const haw = box(10.4, 0.08, 1.6, toon('#ffffff', { map: stripes('#2a4a2a', '#efe6d0', [5, 1]) })); haw.position.set(0, 3.05, 4.8); haw.rotation.x = 0.32; hs.add(haw);
  // street furniture: gas lamps, telegraph poles + wires
  for (let x = -90; x <= 90; x += 14) for (const sz of [-1, 1]) { const l = makeLamp(); l.position.set(x + (sz > 0 ? 7 : 0), 0.18, sz * 6.5); g.add(l); }
  const poles = []; for (let x = -95; x <= 95; x += 19) { const p = cyl(0.1, 0.13, 9, toon('#5a4030'), 8); p.position.set(x, 4.5, 8.6); g.add(p); const cb = box(2.2, 0.12, 0.12, toon('#5a4030')); cb.position.set(x, 8.4, 8.6); g.add(cb); poles.push(x); }
  for (let i = 0; i < poles.length - 1; i++) for (const dx of [-0.9, -0.3, 0.3, 0.9]) { const a = v(poles[i] + dx * 0, 8.5, 8.6 + dx), b = v(poles[i + 1], 8.5, 8.6 + dx); const len = 19; const wr = cyl(0.012, 0.012, len, toon('#1d1b1e'), 3); wr.rotation.z = Math.PI / 2; wr.position.set((poles[i] + poles[i + 1]) / 2, 8.35, 8.6 + dx); g.add(wr); }
  // barrels, crates, hitching posts, a newspaper stand
  const pr = rng(19); for (let i = 0; i < 26; i++) { const x = -80 + pr() * 160, sz = pr() < 0.5 ? -1 : 1; if (Math.abs(x) < 8 || Math.abs(x - 40) < 7) continue; const k = pr(); let o;
    if (k < 0.4) { o = cyl(0.32, 0.28, 0.8, toon('#ffffff', { map: planks([2, 1]) }), 12); o.position.y = 0.58; } else if (k < 0.7) { o = box(0.7, 0.6, 0.7, toon('#ffffff', { map: planks([1, 1]) })); o.position.y = 0.48; } else { o = cyl(0.06, 0.06, 1.1, toon('#3a3a3a'), 6); o.position.y = 0.73; }
    o.position.x = x; o.position.z = sz * (6.4 + pr() * 0.3); g.add(o); }
  // haze-softened far skyline
  for (let i = 0; i < 14; i++) { const h = 14 + (i % 4) * 6; const b = box(18, h, 10, toon(i % 2 ? '#8a7a70' : '#7a6e68')); b.position.set(-210 + i * 32, h / 2, -60 - (i % 3) * 12); g.add(b); const b2 = b.clone(); b2.position.z = 60 + (i % 3) * 12; g.add(b2); }
  return g; }

// ---------- HW: hardware store interior. Open front at +z ----------
export function makeHardware() { const g = new THREE.Group(); g.position.copy(HW); const W = 11, Hh = 4, zb = -5;
  const floor = mesh(new THREE.PlaneGeometry(W, 14), toon('#ffffff', { map: planks([6, 8]) })); floor.rotation.x = -Math.PI / 2; floor.position.z = 2; g.add(floor);
  const wm = toon('#ffffff', { map: brickC('#b07a5a', [4, 1.5]) }); const back = box(W, Hh, 0.3, wm); back.position.set(0, Hh / 2, zb - 0.15); g.add(back); for (const sx of [-1, 1]) { const s = box(0.3, Hh, 14, wm); s.position.set(sx * (W / 2 + 0.15), Hh / 2, 2); g.add(s); }
  const ceil = mesh(new THREE.PlaneGeometry(W, 14), toon('#ffffff', { map: planks([4, 6]) }), false, false); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, Hh, 2); g.add(ceil);
  const wood = toon('#7a5232'), dark = toon('#4a3020');
  // back-wall shelving full of paint cans; one bright red can in the middle at eye level
  const cols = ['#141416', '#141416', '#2a2a2e', '#3a2a1a', '#4a4a4a', '#2a3a2a', '#141416', '#5a4a3a', '#1d1d22'];
  const cr = rng(5); const ups = [0.45, 1.1, 1.75, 2.4, 3.05]; for (const y of ups) { const s = box(9.6, 0.06, 0.55, wood); s.position.set(0, y, zb + 0.3); g.add(s); }
  for (const x of [-4.8, -1.6, 1.6, 4.8]) { const p = box(0.1, 3.3, 0.55, dark); p.position.set(x, 1.65, zb + 0.3); g.add(p); }
  const geo = new THREE.CylinderGeometry(0.11, 0.11, 0.24, 14); geo.translate(0, 0.12, 0); const N = 5 * 36; const im = new THREE.InstancedMesh(geo, toon('#ffffff'), N); const M4 = new THREE.Matrix4(); let k = 0;
  for (const y of ups) for (let i = 0; i < 36; i++) { const x = -4.55 + i * 0.26; if (y === 1.75 && Math.abs(x - 0.15) < 0.2) { M4.makeScale(0, 0, 0); im.setMatrixAt(k++, M4); continue; } M4.makeTranslation(x, y + 0.03, zb + 0.32 + (i % 2) * 0.06); im.setMatrixAt(k, M4); im.setColorAt(k++, new THREE.Color(cols[Math.floor(cr() * cols.length)])); }
  im.castShadow = true; im.receiveShadow = true; g.add(im);
  const bandGeo = new THREE.CylinderGeometry(0.112, 0.112, 0.09, 14); bandGeo.translate(0, 0.12, 0); const bands = new THREE.InstancedMesh(bandGeo, toon('#e8dcc0'), N); for (let i = 0; i < N; i++) { im.getMatrixAt(i, M4); bands.setMatrixAt(i, M4); } g.add(bands);
  for (let i = 0; i < 5; i++) { const t = mesh(new THREE.PlaneGeometry(0.5, 0.18), toon('#ffffff', { map: signTex(['25¢', '30¢', '25¢', '35¢', '20¢'][i], '#f4ecd6', '#2a2a2a', 160, 60, 40) })); t.position.set(-3.8 + i * 1.9, 1.65, zb + 0.6); g.add(t); }
  // side walls: tools, rope, saws, brooms, ladder
  for (let i = 0; i < 8; i++) { const saw = box(0.04, 0.5, 0.18, toon('#b8bcc2')); saw.position.set(-5.3, 2.6, -3 + i * 0.6); g.add(saw); const hd = box(0.06, 0.16, 0.12, toon('#8a5a2e')); hd.position.set(-5.3, 2.92, -3 + i * 0.6); g.add(hd); }
  for (let i = 0; i < 4; i++) { const rope = mesh(new THREE.TorusGeometry(0.22, 0.06, 6, 16), toon('#c8a870')); rope.position.set(-5.25, 1.6, -2.8 + i * 0.9); rope.rotation.y = Math.PI / 2; g.add(rope); }
  for (let i = 0; i < 6; i++) { const br = cyl(0.02, 0.02, 1.4, toon('#c89a5a'), 6); br.position.set(5.2, 0.8, -3 + i * 0.25); br.rotation.x = 0.1; g.add(br); const bh = box(0.3, 0.3, 0.08, toon('#d8b878')); bh.position.set(5.2, 0.15, -3.05 + i * 0.25); g.add(bh); }
  for (const [x, z] of [[4.5, 1.5], [-4.6, 2.5]]) { const b = cyl(0.32, 0.3, 0.8, toon('#ffffff', { map: planks([2, 1]) }), 14); b.position.set(x, 0.4, z); g.add(b); const top = mesh(new THREE.CircleGeometry(0.3, 14), toon('#6a6a70')); top.rotation.x = -Math.PI / 2; top.position.set(x, 0.81, z); g.add(top); }
  const lad = new THREE.Group(); lad.position.set(-3.2, 1.8, zb + 0.8); lad.rotation.x = -0.18; g.add(lad); for (const x of [-0.3, 0.3]) { const r = box(0.06, 3.6, 0.06, wood); r.position.x = x; lad.add(r); } for (let i = 0; i < 10; i++) { const rg = box(0.6, 0.04, 0.05, wood); rg.position.y = -1.6 + i * 0.35; lad.add(rg); }
  // counter + register + clerk spot
  const counter = box(4.2, 1.05, 0.9, toon('#5a3a22')); counter.position.set(2.2, 0.525, 0.2); g.add(counter); const ct = box(4.35, 0.08, 1.0, wood); ct.position.set(2.2, 1.09, 0.2); g.add(ct);
  const reg = makeRegister(); reg.position.set(3.4, 1.13, 0.15); g.add(reg);
  const lamp = new THREE.PointLight('#ffc878', 5, 9, 1.6); lamp.position.set(0, 3.2, -1.5); g.add(lamp); const lb = mesh(new THREE.SphereGeometry(0.14, 10, 8), toon('#ffd080', { emissive: '#ffb040', ei: 1.4 }), false, false); lb.position.copy(lamp.position); g.add(lb);
  const hsg = new THREE.Group(); hsg.position.set(-1.5, 3.3, -1); g.add(hsg); const hsb = box(2.6, 0.5, 0.05, dark); hsg.add(hsb); for (const sz of [1, -1]) { const pl = mesh(new THREE.PlaneGeometry(2.45, 0.42), toon('#ffffff', { map: signTex('PAINT', '#2a4a2a', '#f4e8c8', 400, 70, 50) })); pl.position.z = sz * 0.03; if (sz < 0) pl.rotation.y = Math.PI; hsg.add(pl); }
  g.userData = { redSpot: v(0.15, 1.78, zb + 0.35).add(HW) }; return g; }

// ---------- FAC: a car works; three freshly painted bodies hang from the line, a big clock ----------
export function makeFactory() { const g = new THREE.Group(); g.position.copy(FAC); const W = 20, Hh = 8, zb = -7;
  const floor = mesh(new THREE.PlaneGeometry(W, 22), toon('#ffffff', { map: paving([8, 9]) })); floor.rotation.x = -Math.PI / 2; floor.position.z = 3; g.add(floor);
  const wm = toon('#ffffff', { map: brickC('#8a4a3a', [8, 3]) }); const back = box(W, Hh, 0.3, wm); back.position.set(0, Hh / 2, zb - 0.15); g.add(back); for (const sx of [-1, 1]) { const s = box(0.3, Hh, 22, wm); s.position.set(sx * W / 2, Hh / 2, 3); g.add(s); }
  for (let i = 0; i < 5; i++) { const win = box(2.4, 3.2, 0.1, toon('#dfe8f0', { emissive: '#fff4e0', ei: 0.9 })); win.position.set(-8 + i * 4, 4.6, zb + 0.02); g.add(win); for (let k = 0; k < 3; k++) { const m = box(0.06, 3.2, 0.12, toon('#2a2a2e')); m.position.set(-8.8 + i * 4 + k * 0.8, 4.6, zb + 0.06); g.add(m); } }
  for (let i = 0; i < 6; i++) { const tr = box(W, 0.3, 0.25, toon('#3a3a40')); tr.position.set(0, Hh - 0.2, zb + 1 + i * 3.4); g.add(tr); }
  const rail = box(W, 0.18, 0.18, toon('#2a2a2e')); rail.position.set(0, 5.4, -1); g.add(rail);
  const clock = new THREE.Group(); clock.position.set(0, 3.0, zb + 0.05); g.add(clock); const face = cyl(1.2, 1.2, 0.1, toon('#f4ecd6'), 32); face.rotation.x = Math.PI / 2; clock.add(face); const rim = mesh(new THREE.TorusGeometry(1.2, 0.08, 6, 32), toon('#2a2a2e')); clock.add(rim);
  for (let i = 0; i < 12; i++) { const t = box(0.06, 0.2, 0.03, toon('#2a2a2e')); const p = new THREE.Group(); p.rotation.z = i / 12 * Math.PI * 2; t.position.set(0, 1.0, 0.06); p.add(t); clock.add(p); }
  const hands = [0.65, 0.95].map((L, i) => { const p = new THREE.Group(); p.position.z = 0.09; const h = box(i ? 0.05 : 0.08, L, 0.03, toon('#1d1b1e')); h.position.y = L / 2; p.add(h); clock.add(p); return p; });
  for (let i = 0; i < 4; i++) { const m = makeModelT('#141416'); m.position.set(-7 + i * 4.6, 0, 3.6); m.rotation.y = Math.PI / 2; g.add(m); }
  g.userData = { hands }; return g; }
export function makeBody(col) { // a hanging car body, no wheels
  const g = new THREE.Group(); const m = toon(col, { emissive: col, ei: 0.08 }); const hood = box(0.75, 0.55, 1.0, m); hood.position.set(0, 0.0, 1.1); g.add(hood); const cowl = box(1.2, 0.7, 0.4, m); cowl.position.set(0, 0.1, 0.45); g.add(cowl); const tub = box(1.3, 0.6, 1.5, m); tub.position.set(0, 0.05, -0.5); g.add(tub);
  for (const sx of [-1, 1]) { const fd = box(0.25, 0.05, 2.6, m); fd.position.set(sx * 0.82, -0.45, 0.1); g.add(fd); } const hook = cyl(0.02, 0.02, 1.6, toon('#2a2a2e'), 4); hook.position.y = 1.1; g.add(hook); return g; }

// ---------- MOD: a modern street and fire station; trucks out front. Street along x, station on the north side ----------
export function makeModern() { const g = new THREE.Group(); g.position.copy(MOD);
  const road = mesh(new THREE.PlaneGeometry(400, 14), toon('#ffffff', { map: asphalt([80, 3]) }), false, true); road.rotation.x = -Math.PI / 2; g.add(road);
  const ln = mesh(new THREE.PlaneGeometry(400, 0.2), toon('#ffffff', { map: lane([1, 100]) }), false, true); ln.rotation.set(-Math.PI / 2, 0, Math.PI / 2); ln.position.y = 0.01; ln.scale.set(1, 1, 1); const lane2 = box(400, 0.01, 0.18, toon('#f0d040')); lane2.position.set(0, 0.012, 0); g.add(lane2);
  for (const sz of [-1, 1]) { const sw = box(400, 0.2, 3, toon('#c8c4bc'), false, true); sw.position.set(0, 0.1, sz * 8.5); g.add(sw); }
  const apron = box(30, 0.21, 10, toon('#d0ccc4'), false, true); apron.position.set(0, 0.105, -15); g.add(apron);
  const far = mesh(new THREE.PlaneGeometry(900, 900), toon('#5a5a58'), false, true); far.rotation.x = -Math.PI / 2; far.position.y = -0.02; g.add(far);
  const st = new THREE.Group(); st.position.set(0, 0, -26); g.add(st); const sb = box(30, 9, 12, toon('#ffffff', { map: brickC('#a8503a', [10, 4]) })); sb.position.y = 4.5; st.add(sb);
  for (let i = 0; i < 3; i++) { const d = box(5.6, 5.4, 0.1, toon('#ffffff', { map: shutter([1, 6]), emissive: '#ffffff', ei: 0.1 })); d.position.set(-9 + i * 9, 2.7, 6.02); st.add(d); const fr = box(6.2, 0.3, 0.3, toon('#e8e4dc')); fr.position.set(-9 + i * 9, 5.55, 6.1); st.add(fr); }
  const ss = mesh(new THREE.PlaneGeometry(14, 1.4), toon('#ffffff', { map: signTex('FIRE STATION 1', '#e8e4dc', '#b01818', 900, 90, 70, false) })); ss.position.set(0, 7.2, 6.06); st.add(ss);
  const tw = box(5, 16, 5, toon('#ffffff', { map: brickC('#a8503a', [2, 6]) })); tw.position.set(13, 8, -2); st.add(tw);
  // modern buildings around
  const r = rng(33); for (let i = 0; i < 26; i++) { const sz = i % 2 ? 1 : -1; const x = -130 + Math.floor(i / 2) * 20 + r() * 3; if (sz < 0 && Math.abs(x) < 22) continue; const h = 12 + r() * 26, w = 14 + r() * 4; const col = ['#c8ccd0', '#a8b4bc', '#d8d0c4', '#8a9aa8', '#b8a898'][i % 5];
    const b = box(w, h, 12, toon(col)); b.position.set(x, h / 2, sz * 18); g.add(b); const gl = box(w - 1.5, h - 3, 0.1, toon('#4a6a88', { emissive: '#7aa0c8', ei: 0.25 })); gl.position.set(x, h / 2 + 0.5, sz * 18 - sz * 6.05); g.add(gl);
    for (let k = 0; k < Math.floor(h / 3.2); k++) { const band = box(w - 1.4, 0.25, 0.14, toon(col)); band.position.set(x, 2 + k * 3.2, sz * 18 - sz * 6.1); g.add(band); } }
  const lights = []; for (let x = -60; x <= 60; x += 20) for (const sz of [-1, 1]) { const p = cyl(0.08, 0.1, 6, toon('#3a3a40'), 8); p.position.set(x, 3, sz * 7.4); g.add(p); const arm = box(1.6, 0.1, 0.1, toon('#3a3a40')); arm.rotation.y = Math.PI / 2; arm.position.set(x, 6, sz * 6.7); g.add(arm); const hd = box(0.5, 0.12, 0.3, toon('#fff4d8', { emissive: '#fff0c8', ei: 1.0 })); hd.position.set(x, 5.92, sz * 6.0); g.add(hd); lights.push(hd); }
  const pl = [new THREE.PointLight('#ffe8c0', 0, 22, 1.5), new THREE.PointLight('#ffe8c0', 0, 22, 1.5)]; pl[0].position.set(-4, 5.6, 6); pl[1].position.set(-4, 5.6, -6); pl.forEach(p => g.add(p));
  g.userData = { lamps: pl, lights }; return g; }
