import * as THREE from 'three';
import { toon, flat, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';
import { box, cyl, rbox, v, tex, prism, cloud, pine, textTex, makeStar, makeArrow, makeBubble, makeHeart } from './lib.js';
export { makeStar, makeArrow, makeBubble, makeHeart };

// ======================= RED BARN SHORT =======================
export const FARM = new THREE.Vector3(0, 0, 0), STORE = new THREE.Vector3(600, 0, 0);
export const RED = '#a8281e', BARE = '#d9b183';

// ---------- textures ----------
const grass = rep => tex('grass', 512, 512, (g, w, h) => { const r = rng(9); g.fillStyle = '#7aa64a'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 60; i++) { const x = r() * w, y = r() * h, rr = 20 + r() * 60; const gr = g.createRadialGradient(x, y, 0, x, y, rr); const c = r() > 0.5 ? '96,140,58' : '140,176,80'; gr.addColorStop(0, `rgba(${c},0.7)`); gr.addColorStop(1, `rgba(${c},0)`); g.fillStyle = gr; g.beginPath(); g.arc(x, y, rr, 0, 7); g.fill(); }
  for (let i = 0; i < 5000; i++) { const l = r(); g.fillStyle = l > 0.5 ? 'rgba(160,196,96,0.6)' : 'rgba(70,110,40,0.5)'; g.fillRect(r() * w, r() * h, 2, 4); } }, rep);
const dirt = rep => tex('dirt', 256, 256, (g, w, h) => { const r = rng(13); g.fillStyle = '#b8946a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 3000; i++) { const l = 130 + r() * 70; g.fillStyle = `rgba(${l},${l * 0.78},${l * 0.55},0.6)`; g.fillRect(r() * w, r() * h, 3, 3); } }, rep);
// vertical barn boards, light so the material colour decides bare wood vs red
const boards = rep => tex('boards', 256, 256, (g, w, h) => { const r = rng(23); g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); const bw = 32;
  for (let x = 0; x < w; x += bw) { const l = 225 + r() * 30; g.fillStyle = `rgb(${l},${l},${l})`; g.fillRect(x, 0, bw, h); g.strokeStyle = 'rgba(0,0,0,0.12)'; for (let k = 0; k < 4; k++) { g.beginPath(); const xx = x + 6 + r() * 20; g.moveTo(xx, 0); g.bezierCurveTo(xx + 6, h * 0.3, xx - 6, h * 0.6, xx + 3, h); g.stroke(); }
    g.fillStyle = 'rgba(0,0,0,0.42)'; g.fillRect(x, 0, 3, h); g.fillStyle = 'rgba(255,255,255,0.3)'; g.fillRect(x + 3, 0, 2, h); } }, rep);
const roofTex = rep => tex('tin', 256, 256, (g, w, h) => { g.fillStyle = '#8a8e94'; g.fillRect(0, 0, w, h); for (let x = 0; x < w; x += 16) { g.fillStyle = 'rgba(255,255,255,0.22)'; g.fillRect(x, 0, 4, h); g.fillStyle = 'rgba(0,0,0,0.2)'; g.fillRect(x + 10, 0, 4, h); } const r = rng(5); for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(150,80,40,0.18)'; g.beginPath(); g.ellipse(r() * w, r() * h, 6 + r() * 14, 3 + r() * 8, 0, 0, 7); g.fill(); } }, rep);
const label = (txt, bg, fg, w = 512, h = 256, font = 120, k = '') => tex('ttxt' + txt + bg + k, w, h, (g) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = fg; g.lineWidth = 10; g.strokeRect(10, 10, w - 20, h - 20);
  const lines = txt.split('\n'); let fs = font; g.font = `900 ${fs}px Nunito, sans-serif`; const mw = Math.max(...lines.map(l => g.measureText(l).width)); if (mw > w * 0.84) fs = Math.floor(fs * w * 0.84 / mw); g.font = `900 ${fs}px Nunito, sans-serif`;
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; lines.forEach((l, i) => g.fillText(l, w / 2, h / 2 + (i - (lines.length - 1) / 2) * fs * 1.05 + 4)); });
const plane = (w, h, map, o = {}) => mesh(new THREE.PlaneGeometry(w, h), toon('#ffffff', { map, ...o }), false, false);

// ---------- barn: front = +z, centred, width 12, depth 14 ----------
export function makeBarn(r, opts = {}) { const g = new THREE.Group(); const W = 12, D = 14, H = 5.2;
  const wall = toon(opts.col || RED, { map: boards([6, 2.2]) }), trim = toon('#f4efe4'), roofM = toon('#ffffff', { map: roofTex([6, 4]) }), dark = toon('#2a1c16');
  const b = box(W, H, D, wall); b.position.y = H / 2; g.add(b);
  // gambrel roof profile (x = across, y = up), extruded along z
  const gs = new THREE.Shape(); gs.moveTo(-W / 2, 0); gs.lineTo(-W / 2 + 1.6, 2.6); gs.lineTo(0, 4.1); gs.lineTo(W / 2 - 1.6, 2.6); gs.lineTo(W / 2, 0); gs.lineTo(-W / 2, 0);
  const gable = prism(gs, D, wall); gable.position.y = H; g.add(gable);
  const roofPts = [[-W / 2 - 0.4, -0.3], [-W / 2 + 1.6, 2.6], [0, 4.1], [W / 2 - 1.6, 2.6], [W / 2 + 0.4, -0.3]];
  for (let i = 0; i < 4; i++) { const [x0, y0] = roofPts[i], [x1, y1] = roofPts[i + 1]; const L = Math.hypot(x1 - x0, y1 - y0) + 0.25; const p = box(L, 0.16, D + 0.8, roofM); p.position.set((x0 + x1) / 2, H + (y0 + y1) / 2 + 0.08, 0); p.rotation.z = Math.atan2(y1 - y0, x1 - x0); g.add(p); }
  const ridge = box(0.3, 0.3, D + 0.9, toon('#6a6e74')); ridge.position.set(0, H + 4.22, 0); g.add(ridge);
  // white trim on the front gable + corners
  for (let i = 0; i < 4; i++) { const [x0, y0] = roofPts[i], [x1, y1] = roofPts[i + 1]; const L = Math.hypot(x1 - x0, y1 - y0); const t = box(L, 0.22, 0.12, trim); t.position.set((x0 + x1) / 2 * 0.97, H + (y0 + y1) / 2 - 0.12, D / 2 + 0.1); t.rotation.z = Math.atan2(y1 - y0, x1 - x0); g.add(t); }
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const c = box(0.25, H, 0.25, trim); c.position.set(sx * W / 2, H / 2, sz * D / 2); g.add(c); }
  // big sliding doors with white X braces
  const doors = []; for (const sx of [-1, 1]) { const d = new THREE.Group(); d.position.set(sx * 1.6, 0, D / 2 + 0.12); g.add(d); const p = box(3.2, 4.0, 0.14, wall); p.position.y = 2.0; d.add(p);
    const fr = [[3.2, 0.22, 0, 3.9], [3.2, 0.22, 0, 0.11], [0.22, 4, -1.5, 2], [0.22, 4, 1.5, 2]]; fr.forEach(([w, h, x, y]) => { const t = box(w, h, 0.08, trim); t.position.set(x, y, 0.1); d.add(t); });
    for (const s of [-1, 1]) { const x = box(4.5, 0.2, 0.06, trim); x.position.set(0, 2.0, 0.12); x.rotation.z = s * Math.atan2(3.7, 2.9); d.add(x); } doors.push(d); }
  const track = box(7, 0.14, 0.1, dark); track.position.set(0, 4.15, D / 2 + 0.24); g.add(track);
  // hayloft door + hay
  const loft = box(2.2, 1.9, 0.12, wall); loft.position.set(0, H + 1.3, D / 2 + 0.08); g.add(loft); for (const [w, h, x, y] of [[2.4, 0.18, 0, H + 2.3], [2.4, 0.18, 0, H + 0.3], [0.18, 2.0, -1.1, H + 1.3], [0.18, 2.0, 1.1, H + 1.3]]) { const t = box(w, h, 0.08, trim); t.position.set(x, y, D / 2 + 0.18); g.add(t); }
  for (const s of [-1, 1]) { const x = box(2.7, 0.16, 0.06, trim); x.position.set(0, H + 1.3, D / 2 + 0.2); x.rotation.z = s * 0.7; g.add(x); }
  const beam = box(0.25, 0.25, 1.6, dark); beam.position.set(0, H + 3.25, D / 2 + 0.7); g.add(beam);
  // side windows
  for (const sx of [-1, 1]) for (const z of [-4, 0, 4]) { const wn = box(0.1, 1.1, 1.3, toon('#2a2420')); wn.position.set(sx * (W / 2 + 0.02), 3.0, z); g.add(wn); const tr = box(0.12, 1.35, 1.55, trim); tr.position.set(sx * (W / 2 + 0.01), 3.0, z); tr.scale.set(0.5, 1, 1); g.add(tr); wn.position.x += sx * 0.04; }
  // weathervane: rooster on a rod
  const rod = cyl(0.04, 0.04, 1.4, dark, 6); rod.position.set(0, H + 4.9, 0); g.add(rod); const ro = new THREE.Shape(); ro.moveTo(-0.5, 0); ro.lineTo(0.4, 0); ro.quadraticCurveTo(0.55, 0.35, 0.3, 0.55); ro.lineTo(0.38, 0.72); ro.lineTo(0.18, 0.62); ro.quadraticCurveTo(-0.1, 0.5, -0.2, 0.25); ro.quadraticCurveTo(-0.55, 0.65, -0.6, 0.2); ro.lineTo(-0.5, 0);
  const rooster = prism(ro, 0.05, dark); rooster.position.set(0, H + 5.45, 0); rooster.rotation.y = 0.6; g.add(rooster);
  g.userData = { wall, doors, W, D, H }; return g; }

// mold/moss blob with a grumpy face (sits on a wall, faces +z)
export function makeMold() { const g = new THREE.Group(); const m = toon('#5e8a2e'), m2 = toon('#3f6a22'); const r = rng(3);
  for (let i = 0; i < 6; i++) { const s = mesh(new THREE.SphereGeometry(0.28 + r() * 0.18, 12, 8), i % 2 ? m : m2, false, false); s.position.set((r() - 0.5) * 0.9, (r() - 0.5) * 0.7, 0); s.scale.z = 0.35; g.add(s); }
  const blk = toon('#16121a'); for (const sx of [-1, 1]) { const e = mesh(new THREE.SphereGeometry(0.06, 8, 6), blk, false, false); e.position.set(sx * 0.14, 0.08, 0.2); g.add(e); const br = box(0.16, 0.035, 0.02, blk, false, false); br.position.set(sx * 0.14, 0.2, 0.2); br.rotation.z = sx * 0.4; g.add(br); }
  const mo = mesh(new THREE.TorusGeometry(0.09, 0.022, 5, 12, Math.PI), blk, false, false); mo.position.set(0, -0.12, 0.2); g.add(mo);
  return g; }

// bucket with liquid (liquid material exposed for colour animation)
export function makeBucket(liq = '#f4f0e6') { const g = new THREE.Group(); const m = toon('#9aa0a8'), dark = toon('#3a3a40');
  const b = mesh(new THREE.CylinderGeometry(0.55, 0.45, 0.8, 22, 1, true), toon('#9aa0a8', { side: THREE.DoubleSide })); b.position.y = 0.4; g.add(b); const bt = cyl(0.45, 0.45, 0.04, m, 22); bt.position.y = 0.02; g.add(bt);
  for (const y of [0.15, 0.65]) { const ring = mesh(new THREE.TorusGeometry(0.47 + y * 0.12, 0.025, 6, 24), dark); ring.rotation.x = Math.PI / 2; ring.position.y = y; g.add(ring); }
  const lm = toon(liq, { emissive: liq, ei: 0.15 }); const L = cyl(0.53, 0.53, 0.04, lm, 22); L.position.y = 0.72; g.add(L);
  const hd = mesh(new THREE.TorusGeometry(0.55, 0.02, 5, 20, Math.PI), dark); hd.position.y = 0.8; g.add(hd);
  g.userData = { liq: lm }; return g; }
export function makePaddle() { const g = new THREE.Group(); const m = toon('#8a5a32'); const s = cyl(0.035, 0.035, 1.5, m, 8); s.position.y = 0.75; g.add(s); const bl = rbox(0.22, 0.45, 0.05, 0.04, m); bl.position.y = 0.05; g.add(bl); return g; } // bottom at origin, +y up
export function makeBrush() { const g = new THREE.Group(); const h = cyl(0.04, 0.04, 0.6, toon('#c8a06a'), 8); h.position.y = 0.45; g.add(h); const f = box(0.26, 0.12, 0.08, toon('#7a7a80')); f.position.y = 0.12; g.add(f); const br = box(0.24, 0.2, 0.07, toon('#3a2a20')); br.position.y = -0.03; g.add(br);
  const tip = box(0.24, 0.06, 0.071, toon(RED)); tip.position.y = -0.12; g.add(tip); return g; }
export function makeJug(txt, col, bodyCol = '#f4ecd8') { const g = new THREE.Group(); const b = rbox(0.5, 0.7, 0.5, 0.18, toon(bodyCol)); b.position.y = 0.35; g.add(b); const n = cyl(0.1, 0.14, 0.22, toon(bodyCol), 12); n.position.y = 0.8; g.add(n); const c = cyl(0.11, 0.11, 0.08, toon('#5a3a22'), 12); c.position.y = 0.94; g.add(c);
  const l = plane(0.44, 0.3, label(txt, '#fffaf0', col, 512, 340, 130)); l.position.set(0, 0.36, 0.26); g.add(l); return g; }
export function makeMilkCan() { const g = new THREE.Group(); const m = toon('#c8ccd2'); const b = cyl(0.3, 0.3, 0.8, m, 20); b.position.y = 0.4; g.add(b); const sh = cyl(0.14, 0.3, 0.2, m, 20); sh.position.y = 0.9; g.add(sh); const n = cyl(0.14, 0.14, 0.18, m, 20); n.position.y = 1.08; g.add(n); const lid = cyl(0.18, 0.18, 0.06, toon('#9aa0a8'), 20); lid.position.y = 1.2; g.add(lid);
  const l = plane(0.42, 0.24, label('MILK', '#2a5a9a', '#ffffff', 512, 300, 150)); l.position.set(0, 0.45, 0.31); g.add(l); return g; }
export function makeSack(txt) { const g = new THREE.Group(); const b = mesh(new THREE.SphereGeometry(0.45, 16, 12), toon('#e2d2b0')); b.scale.set(1, 1.15, 0.8); b.position.y = 0.48; g.add(b); const t = mesh(new THREE.ConeGeometry(0.18, 0.3, 10), toon('#e2d2b0')); t.position.y = 1.08; g.add(t); const tie = mesh(new THREE.TorusGeometry(0.1, 0.03, 5, 12), toon('#8a5a32')); tie.rotation.x = Math.PI / 2; tie.position.y = 0.98; g.add(tie);
  const l = plane(0.5, 0.3, label(txt, '#e2d2b0', '#3a2a1a', 512, 300, 140, 's')); l.position.set(0, 0.5, 0.37); g.add(l); return g; }
// rusty scrap: horseshoe, nails and a rusty tin labelled RUST
export function makeRustTin() { const g = new THREE.Group(); const rust = toon('#9a4a22'); const b = cyl(0.32, 0.32, 0.55, rust, 18); b.position.y = 0.28; g.add(b); const lid = cyl(0.33, 0.33, 0.05, toon('#6a2e14'), 18); lid.position.y = 0.57; g.add(lid);
  const l = plane(0.5, 0.26, label('RUST', '#f0dcb8', '#7a2a12', 512, 260, 150)); l.position.set(0, 0.3, 0.33); g.add(l); return g; }
export function makeHorseshoe() { const g = new THREE.Group(); const s = mesh(new THREE.TorusGeometry(0.22, 0.05, 8, 20, Math.PI * 1.3), toon('#a4542a')); s.rotation.z = -Math.PI * 0.15 - Math.PI / 2 + Math.PI; g.add(s); return g; }
export function makeFlax() { const g = new THREE.Group(); const st = toon('#5a8a3a'), fl = toon('#5a8ae0', { emissive: '#3a6ad0', ei: 0.15 }); const r = rng(44);
  for (let i = 0; i < 7; i++) { const s = cyl(0.012, 0.012, 0.8, st, 4); const x = (r() - 0.5) * 0.5, z = (r() - 0.5) * 0.3; s.position.set(x, 0.4, z); g.add(s); for (let k = 0; k < 5; k++) { const p = mesh(new THREE.SphereGeometry(0.045, 6, 5), fl, false, false); const a = k / 5 * 6.28; p.position.set(x + Math.cos(a) * 0.05, 0.82, z + Math.sin(a) * 0.05); p.scale.y = 0.5; g.add(p); } } return g; }

// cow: front = +z
export function makeCow() { const g = new THREE.Group(); const spots = tex('cowspots', 256, 256, (q, w, h) => { q.fillStyle = '#f8f6f0'; q.fillRect(0, 0, w, h); const r = rng(61); q.fillStyle = '#1e1a1c'; for (let i = 0; i < 9; i++) { q.beginPath(); const x = r() * w, y = r() * h; q.moveTo(x, y); for (let k = 0; k < 9; k++) { const a = k / 9 * 6.28, rr = 18 + r() * 26; q.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } q.fill(); } });
  const hide = toon('#ffffff', { map: spots }), blk = toon('#1e1a1c'), pink = toon('#f0a8a8'), horn = toon('#f2e8cc');
  const body = rbox(1.1, 1.0, 2.0, 0.35, hide); body.position.y = 1.25; g.add(body);
  for (const [x, z] of [[-0.38, 0.7], [0.38, 0.7], [-0.38, -0.7], [0.38, -0.7]]) { const l = cyl(0.11, 0.1, 0.8, hide, 8); l.position.set(x, 0.42, z); g.add(l); const hf = cyl(0.12, 0.12, 0.1, blk, 8); hf.position.set(x, 0.05, z); g.add(hf); }
  const head = new THREE.Group(); head.position.set(0, 1.75, 1.15); g.add(head); const hd = rbox(0.62, 0.62, 0.7, 0.22, hide); head.add(hd); const mz = rbox(0.6, 0.38, 0.32, 0.14, pink); mz.position.set(0, -0.18, 0.4); head.add(mz);
  for (const sx of [-1, 1]) { const n = mesh(new THREE.SphereGeometry(0.04, 6, 5), blk, false, false); n.position.set(sx * 0.12, -0.15, 0.57); head.add(n); const e = mesh(new THREE.SphereGeometry(0.06, 8, 6), blk, false, false); e.position.set(sx * 0.18, 0.12, 0.34); head.add(e);
    const hn = mesh(new THREE.ConeGeometry(0.05, 0.28, 8), horn); hn.position.set(sx * 0.3, 0.38, 0); hn.rotation.z = -sx * 0.7; head.add(hn); const ear = mesh(new THREE.SphereGeometry(0.12, 8, 6), hide); ear.scale.set(1.6, 0.6, 0.8); ear.position.set(sx * 0.42, 0.18, -0.05); head.add(ear); }
  const tail = cyl(0.025, 0.025, 0.8, blk, 5); tail.position.set(0, 1.25, -1.05); tail.rotation.x = 0.3; g.add(tail);
  g.userData = { head, animal: 1 }; return g; }
export function makeChicken(col = '#f6f2ea') { const g = new THREE.Group(); const m = toon(col), red = toon('#d8302a'), yel = toon('#f0a020'); const b = mesh(new THREE.SphereGeometry(0.22, 12, 10), m); b.scale.set(0.9, 0.9, 1.2); b.position.y = 0.32; g.add(b);
  const h = mesh(new THREE.SphereGeometry(0.12, 10, 8), m); h.position.set(0, 0.56, 0.16); g.add(h); const cb = box(0.03, 0.1, 0.12, red); cb.position.set(0, 0.69, 0.16); g.add(cb); const bk = mesh(new THREE.ConeGeometry(0.035, 0.1, 6), yel); bk.rotation.x = Math.PI / 2; bk.position.set(0, 0.55, 0.3); g.add(bk);
  for (const sx of [-1, 1]) { const e = mesh(new THREE.SphereGeometry(0.02, 5, 4), toon('#16121a'), false, false); e.position.set(sx * 0.07, 0.59, 0.25); g.add(e); const l = cyl(0.012, 0.012, 0.2, yel, 4); l.position.set(sx * 0.07, 0.1, 0); g.add(l); }
  const tl = mesh(new THREE.ConeGeometry(0.1, 0.2, 6), m); tl.position.set(0, 0.45, -0.24); tl.rotation.x = -0.8; g.add(tl); g.userData = { head: b, animal: 1 }; return g; }
function fenceRun(len, col = '#e8e2d4') { const g = new THREE.Group(); const m = toon(col); for (let x = -len / 2; x <= len / 2 + 0.01; x += 2.5) { const p = box(0.16, 1.3, 0.16, m); p.position.set(x, 0.65, 0); g.add(p); } for (const y of [0.45, 1.05]) { const rl = box(len, 0.12, 0.08, m); rl.position.set(0, y, 0.06); g.add(rl); } return g; }
function hay(r) { const g = new THREE.Group(); const m = toon('#e8c45a'); const b = cyl(0.7, 0.7, 1.1, m, 18); b.rotation.z = Math.PI / 2; b.position.y = 0.7; g.add(b); for (const s of [-1, 1]) { const sp = mesh(new THREE.TorusGeometry(0.4, 0.05, 5, 16), toon('#c8a040')); sp.rotation.y = Math.PI / 2; sp.position.set(s * 0.56, 0.7, 0); g.add(sp); } return g; }
function roundTree(r, s = 1) { const g = new THREE.Group(); const tr = cyl(0.18 * s, 0.26 * s, 2.4 * s, toon('#6a4a30'), 8); tr.position.y = 1.2 * s; g.add(tr); const lm = [toon('#4a8a3a'), toon('#5e9e44'), toon('#3e7a32')];
  for (let i = 0; i < 5; i++) { const b = mesh(new THREE.SphereGeometry((1.0 + r() * 0.5) * s, 12, 10), lm[i % 3]); b.position.set((r() - 0.5) * 1.6 * s, (2.8 + r() * 1.2) * s, (r() - 0.5) * 1.6 * s); g.add(b); } return g; }
function silo() { const g = new THREE.Group(); const m = toon('#ffffff', { map: boards([8, 3]) }); m.color.set('#c8c4bc'); const b = cyl(2.0, 2.0, 11, m, 24); b.position.y = 5.5; g.add(b); const d = mesh(new THREE.SphereGeometry(2.05, 24, 12, 0, 6.29, 0, Math.PI / 2), toon('#8a8e94')); d.position.y = 11; g.add(d);
  for (let y = 1; y < 11; y += 1.5) { const h = mesh(new THREE.TorusGeometry(2.02, 0.05, 5, 32), toon('#5a5e64')); h.rotation.x = Math.PI / 2; h.position.y = y; g.add(h); } return g; }
function farmhouse(r) { const g = new THREE.Group(); const wall = toon('#f2ece0', { map: boards([5, 2]) }); const b = box(8, 4.5, 6, wall); b.position.y = 2.25; g.add(b); const sh = new THREE.Shape(); sh.moveTo(-3.6, 0); sh.lineTo(0, 2.8); sh.lineTo(3.6, 0); sh.lineTo(-3.6, 0);
  const rf = prism(sh, 8.6, toon('#4a4e58')); rf.rotation.y = Math.PI / 2; rf.position.y = 4.5; g.add(rf); for (const x of [-2.4, 2.4]) { const w = box(1.2, 1.4, 0.1, toon('#2c3e52')); w.position.set(x, 2.6, 3.02); g.add(w); for (const sx of [-1, 1]) { const s = box(0.35, 1.4, 0.08, toon('#2a5a3a')); s.position.set(x + sx * 0.8, 2.6, 3.04); g.add(s); } }
  const d = box(1.1, 2.2, 0.1, toon('#8a2a2a')); d.position.set(0, 1.1, 3.02); g.add(d); const ch = box(0.8, 2, 0.8, toon('#9a4a3a')); ch.position.set(2.5, 6, 0); g.add(ch); return g; }


// ---------- yard detail (polish pass) ----------
function windpump() { const g = new THREE.Group(); const m = toon('#8a8e94'), wd = toon('#7a5a3a');
  for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const l = cyl(0.07, 0.07, 9.4, m, 6); l.position.set(sx * 0.75, 4.6, sz * 0.75); l.rotation.set(-sz * 0.075, 0, sx * 0.075); g.add(l); }
  for (const y of [2, 4.5, 7]) { const k = 0.75 - y * 0.075; for (const [w, d, x, z] of [[2 * k, 0.06, 0, k], [2 * k, 0.06, 0, -k], [0.06, 2 * k, k, 0], [0.06, 2 * k, -k, 0]]) { const b = box(w, 0.06, d, m); b.position.set(x, y, z); g.add(b); } }
  const head = new THREE.Group(); head.position.set(0, 9.5, 0); g.add(head); const hub = cyl(0.22, 0.22, 0.5, toon('#5a5e64'), 12); hub.rotation.x = Math.PI / 2; head.add(hub);
  const fan = new THREE.Group(); fan.position.z = 0.35; head.add(fan); for (let i = 0; i < 14; i++) { const b = box(0.32, 1.9, 0.03, toon(i % 2 ? '#e8e2d4' : '#c8402a')); b.position.y = 1.15; const a = new THREE.Group(); a.rotation.z = i / 14 * Math.PI * 2; b.rotation.y = 0.35; a.add(b); fan.add(a); }
  const ring = mesh(new THREE.TorusGeometry(1.6, 0.04, 5, 32), toon('#5a5e64')); fan.add(ring);
  const tail = box(0.05, 1.1, 1.6, toon('#c8402a')); tail.position.set(0, 0.2, -1.6); head.add(tail); const tb = box(0.06, 0.06, 1.4, m); tb.position.set(0, 0, -0.8); head.add(tb);
  const tank = cyl(1.4, 1.4, 1.2, wd, 18); tank.position.set(2.4, 0.6, 0.8); g.add(tank); for (const y of [0.2, 1.0]) { const h = mesh(new THREE.TorusGeometry(1.41, 0.04, 5, 24), toon('#3a3a40')); h.rotation.x = Math.PI / 2; h.position.set(2.4, y, 0.8); g.add(h); }
  g.userData = { fan }; return g; }
function trough() { const g = new THREE.Group(); const wd = toon('#8a6040'); const b = box(2.4, 0.6, 0.9, wd); b.position.y = 0.42; g.add(b); const w = box(2.2, 0.05, 0.7, toon('#6aa8d0', { emissive: '#4a88c0', ei: 0.2 })); w.position.y = 0.68; g.add(w);
  for (const x of [-1, 1]) { const l = box(0.12, 0.3, 0.9, toon('#5a3a22')); l.position.set(x, 0.12, 0); g.add(l); } return g; }
function wagonWheel() { const g = new THREE.Group(); const m = toon('#8a5a32'), ir = toon('#3a3a40'); const rim = mesh(new THREE.TorusGeometry(0.75, 0.06, 8, 32), m); g.add(rim); const tyre = mesh(new THREE.TorusGeometry(0.8, 0.03, 6, 32), ir); g.add(tyre);
  const hub = cyl(0.13, 0.13, 0.2, m, 12); hub.rotation.x = Math.PI / 2; g.add(hub); for (let i = 0; i < 12; i++) { const sp = box(0.04, 0.72, 0.04, m); sp.position.set(Math.sin(i / 12 * 6.28) * 0.37, Math.cos(i / 12 * 6.28) * 0.37, 0); sp.rotation.z = -i / 12 * 6.28; g.add(sp); } return g; }
function pumpkin(r, s = 1) { const g = new THREE.Group(); const m = toon(r() > 0.3 ? '#e8801a' : '#f0a030'); for (let i = 0; i < 6; i++) { const lobe = mesh(new THREE.SphereGeometry(0.3 * s, 12, 10), m); lobe.scale.set(0.55, 0.8, 1); lobe.rotation.y = i / 6 * Math.PI; lobe.position.y = 0.24 * s; g.add(lobe); }
  const st = cyl(0.03 * s, 0.045 * s, 0.14 * s, toon('#5a6a2a'), 6); st.position.y = 0.5 * s; g.add(st); return g; }
function crate() { const g = new THREE.Group(); const m = toon('#c89a62'), d = toon('#8a6038'); const b = box(0.9, 0.7, 0.7, m); b.position.y = 0.35; g.add(b); for (const y of [0.08, 0.62]) { const s = box(0.92, 0.09, 0.72, d); s.position.y = y; g.add(s); } const x = box(0.94, 0.08, 0.06, d); x.position.set(0, 0.35, 0.36); x.rotation.z = 0.6; g.add(x); return g; }
function barrel() { const g = new THREE.Group(); const b = cyl(0.42, 0.38, 1.0, toon('#8a5a32'), 16); b.position.y = 0.5; g.add(b); for (const y of [0.18, 0.82]) { const h = mesh(new THREE.TorusGeometry(0.42, 0.025, 5, 20), toon('#3a3a40')); h.rotation.x = Math.PI / 2; h.position.y = y; g.add(h); } return g; }
function pitchfork() { const g = new THREE.Group(); const h = cyl(0.03, 0.03, 1.9, toon('#c8a06a'), 6); h.position.y = 0.95; g.add(h); const bar = box(0.4, 0.04, 0.04, toon('#5a5e64')); bar.position.y = 0.05; g.add(bar); for (const x of [-0.18, -0.06, 0.06, 0.18]) { const t = cyl(0.014, 0.008, 0.45, toon('#5a5e64'), 5); t.position.set(x, -0.18, 0); g.add(t); } return g; }
function flowers(r, n = 7, spread = 0.7) { const g = new THREE.Group(); const cols = ['#f04a6a', '#f6d030', '#ffffff', '#b86ae0', '#ff8a3a']; const st = toon('#4a8a3a'); const col = toon(cols[Math.floor(r() * cols.length)], { emissive: '#ffffff', ei: 0.08 });
  for (let i = 0; i < n; i++) { const x = (r() - 0.5) * spread, z = (r() - 0.5) * spread, h = 0.25 + r() * 0.25; const s = cyl(0.012, 0.012, h, st, 4); s.position.set(x, h / 2, z); g.add(s); const b = mesh(new THREE.SphereGeometry(0.06 + r() * 0.03, 8, 6), col, false, false); b.position.set(x, h, z); b.scale.y = 0.6; g.add(b); }
  const leaf = mesh(new THREE.SphereGeometry(spread * 0.45, 10, 6), toon('#5e9e44'), false, false); leaf.scale.y = 0.35; g.add(leaf); return g; }
function tuft(r) { const g = new THREE.Group(); const m = toon(r() > 0.5 ? '#6a9a3e' : '#7ab048'); for (let i = 0; i < 5; i++) { const c = mesh(new THREE.ConeGeometry(0.05, 0.35 + r() * 0.2, 4), m, false, false); c.position.set((r() - 0.5) * 0.2, 0.18, (r() - 0.5) * 0.2); c.rotation.set((r() - 0.5) * 0.5, 0, (r() - 0.5) * 0.5); g.add(c); } return g; }
function bird() { const g = new THREE.Group(); const m = toon('#2a2a30'); const wings = []; for (const s of [-1, 1]) { const w = new THREE.Group(); const b = box(0.55, 0.03, 0.16, m); b.position.x = s * 0.27; w.add(b); g.add(w); wings.push(w); } const bd = mesh(new THREE.SphereGeometry(0.09, 8, 6), m); bd.scale.z = 1.8; g.add(bd); g.userData.wings = wings; return g; }

export function makeFarm() { const g = new THREE.Group(); g.position.copy(FARM); const r = rng(101);
  const gr = mesh(new THREE.PlaneGeometry(900, 900), toon('#ffffff', { map: grass([120, 120]) }), false, true); gr.rotation.x = -Math.PI / 2; g.add(gr);
  const yard = mesh(new THREE.CircleGeometry(13, 40), toon('#ffffff', { map: dirt([6, 6]) }), false, true); yard.rotation.x = -Math.PI / 2; yard.position.set(0, 0.02, 4); g.add(yard);
  const lane = mesh(new THREE.PlaneGeometry(4, 60), toon('#ffffff', { map: dirt([2, 30]) }), false, true); lane.rotation.x = -Math.PI / 2; lane.position.set(3, 0.015, 36); g.add(lane);
  const barn = makeBarn(r); barn.position.set(0, 0, -8); g.add(barn);
  const si = silo(); si.position.set(9.5, 0, -10); g.add(si);
  const fh = farmhouse(r); fh.position.set(-22, 0, -4); fh.rotation.y = 0.5; g.add(fh);
  for (const [x, z, ry, L] of [[-14, 10, 0, 20], [14, 10, 0, 16], [-24, 0, Math.PI / 2, 20], [22, 0, Math.PI / 2, 20]]) { const f = fenceRun(L); f.position.set(x, 0, z); f.rotation.y = ry; g.add(f); }
  for (const [x, z] of [[-8, -1], [-9.4, -0.4], [7, 1.5]]) { const h = hay(r); h.position.set(x, 0, z); h.rotation.y = r(); g.add(h); }
  const chickens = []; for (let i = 0; i < 4; i++) { const c = makeChicken(i === 2 ? '#c8783a' : '#f6f2ea'); c.position.set(-4 + i * 1.7 + r(), 0, 5 + r() * 2); c.rotation.y = r() * 6; g.add(c); chickens.push(c); }
  const cows = []; for (const [x, z, ry] of [[16, 16, -2.2], [19, 21, -1.5], [-17, 17, 2.0]]) { const c = makeCow(); c.position.set(x, 0, z); c.rotation.y = ry; g.add(c); cows.push(c); }
  for (let i = 0; i < 26; i++) { const a = r() * Math.PI * 2, d = 32 + r() * 40; if (Math.sin(a) > 0.5 && Math.abs(Math.cos(a)) < 0.4) continue; const t = r() > 0.35 ? roundTree(r, 1 + r() * 0.6) : pine(r, 1.4 + r() * 0.6); t.position.set(Math.cos(a) * d, 0, -Math.abs(Math.sin(a)) * d - 6); g.add(t); }
  for (let i = 0; i < 14; i++) { const t = roundTree(r, 0.9 + r() * 0.5); const x = (r() > 0.5 ? 1 : -1) * (18 + r() * 30); t.position.set(x, 0, 14 + r() * 40); g.add(t); }
  // other red barns far away (for the ending), hidden until asked
  const farBarns = []; for (const [x, z, s] of [[-70, -60, 0.8], [60, -80, 0.9], [-120, 10, 0.8], [110, -20, 0.8], [30, -150, 1.0]]) { const b = makeBarn(r); b.position.set(x, 0, z); b.scale.setScalar(s); b.rotation.y = Math.atan2(-x, -z) + Math.PI; g.add(b); farBarns.push(b); }
  // rolling hills + clouds
  const hm = [toon('#6a9a44'), toon('#7aa84e'), toon('#5e8e3e')]; for (let i = 0; i < 16; i++) { const a = -Math.PI + i / 16 * Math.PI * 2, d = 170 + r() * 90, R = 50 + r() * 40; const h = mesh(new THREE.SphereGeometry(1, 24, 12), hm[i % 3], false, true); h.scale.set(R * 1.7, R * (0.22 + r() * 0.14), R); h.position.set(Math.cos(a) * d, -3, Math.sin(a) * d); g.add(h); }
  const cm = toon('#ffffff', { emissive: '#ffffff', ei: 0.35 }); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; const c = cloud(r, cm, 5 + r() * 5); c.position.set(Math.cos(a) * (110 + r() * 90), 40 + r() * 30, Math.sin(a) * (110 + r() * 90)); g.add(c); }
  // signpost: PAINT STORE 80 MILES
  const post = new THREE.Group(); post.position.set(5.2, 0, 13); g.add(post); const pp = cyl(0.09, 0.1, 3.2, toon('#7a5a3a'), 8); pp.position.y = 1.6; post.add(pp);
  const sg = new THREE.Shape(); sg.moveTo(-1.3, -0.35); sg.lineTo(1.0, -0.35); sg.lineTo(1.4, 0); sg.lineTo(1.0, 0.35); sg.lineTo(-1.3, 0.35); sg.lineTo(-1.3, -0.35);
  const sgn = prism(sg, 0.1, toon('#c8a06a')); sgn.position.set(1.45, 2.6, 0.12); post.add(sgn); const st = plane(2.3, 0.62, label('PAINT STORE\n80 MILES', '#c8a06a', '#2a1a10', 640, 172, 72)); st.position.set(1.35, 2.6, 0.19); post.add(st);

  // polish pass: windpump, yard clutter, flower beds, tufts, birds
  const wp = windpump(); wp.position.set(-15, 0, -15); wp.rotation.y = 0.5; g.add(wp);
  const tr = trough(); tr.position.set(8.2, 0, 2.6); tr.rotation.y = 1.45; g.add(tr);
  const wh = wagonWheel(); wh.position.set(5.0, 0.8, -0.82); wh.rotation.set(-0.12, 0, 0.1); g.add(wh);
  for (const [x, z, s] of [[3.7, -0.35, 1], [4.3, -0.15, 0.8], [3.9, 0.25, 0.7], [6.8, 0.4, 1.1], [7.3, 0.9, 0.8]]) { const pk = pumpkin(r, s); pk.position.set(x, 0, z); pk.rotation.y = r() * 6; g.add(pk); }
  for (const [x, z, y, ry] of [[-7.4, 0.3, 0, 0.2], [-7.6, 1.2, 0, -0.3], [-7.45, 0.7, 0.7, 0.5]]) { const c = crate(); c.position.set(x, y, z); c.rotation.y = ry; g.add(c); }
  for (const [x, z] of [[6.7, -0.4], [7.5, -0.2]]) { const b = barrel(); b.position.set(x, 0, z); g.add(b); }
  const pf = pitchfork(); pf.position.set(-6.4, 0.25, -0.72); pf.rotation.set(-0.15, 0, -0.25); g.add(pf);
  for (let i = 0; i < 26; i++) { const fl = flowers(r, 6 + Math.floor(r() * 5), 0.6 + r() * 0.5); const side = i % 2 ? 1 : -1; const k = Math.floor(i / 2); fl.position.set(3 + side * (2.6 + r() * 0.8), 0, 12 + k * 3.2 + r()); g.add(fl); }
  for (let i = 0; i < 16; i++) { const fl = flowers(r, 6, 0.7); fl.position.set(-5 - i * 1.25 + r() * 0.3, 0, 10.6 + r() * 0.4); g.add(fl); const f2 = flowers(r, 6, 0.7); f2.position.set(6.5 + i * 1.0 + r() * 0.3, 0, 10.7 + r() * 0.4); g.add(f2); }
  for (let i = 0; i < 70; i++) { const a = r() * Math.PI * 2, d = 13.2 + r() * 6; const t = tuft(r); t.position.set(Math.cos(a) * d, 0, 4 + Math.sin(a) * d); if (Math.abs(t.position.x - 3) < 2.3 && t.position.z > 8) continue; g.add(t); }
  const birds = []; for (let i = 0; i < 5; i++) { const b = bird(); g.add(b); birds.push(b); }
  g.userData = { barn, chickens, cows, farBarns, post, fan: wp.userData.fan, birds }; return g; }

// ---------- general store, 1890s ----------
export const CANS = ['#2a5aa0', '#2a8a4a', '#e0b020', RED, '#f2efe6', '#6a3a8a'], PRICES = ['$1.20', '$1.10', '$0.95', '$0.40', '$1.30', '$1.50'];
export function makeStore() { const g = new THREE.Group(); g.position.copy(STORE); const r = rng(7);
  const fl = mesh(new THREE.PlaneGeometry(14, 16), toon('#ffffff', { map: boards([10, 8]) }), false, true); fl.material.color.set('#b88a5a'); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const wl = toon('#ffffff', { map: boards([8, 3]) }); wl.color.set('#d8c098'); for (const [x, z, w, ry] of [[0, -4, 14, 0], [-7, 3, 14, -Math.PI / 2 + Math.PI], [7, 3, 14, -Math.PI / 2]]) { const p = mesh(new THREE.PlaneGeometry(w, 6), wl, false, true); p.position.set(x, 3, z); p.rotation.y = ry; g.add(p); }
  const ceil = mesh(new THREE.PlaneGeometry(14, 14), toon('#c8a878'), false, false); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 6, 3); g.add(ceil);
  const wood = toon('#7a4a28');
  // shelf of paint cans, three rows
  const sh = box(8, 4.2, 0.7, wood); sh.position.set(0, 2.1, -3.6); g.add(sh); const cans = [];
  for (let row = 0; row < 3; row++) { const bd = box(8, 0.1, 0.8, toon('#5a3418')); bd.position.set(0, 0.9 + row * 1.15, -3.3); g.add(bd);
    for (let i = 0; i < 6; i++) { const col = CANS[i], x = -3.1 + i * 1.24; for (const dx of [-0.24, 0.24]) { const c = new THREE.Group(); c.position.set(x + dx, 0.95 + row * 1.15, -3.25); g.add(c); const b = cyl(0.21, 0.21, 0.5, toon('#c8ccd2'), 18); b.position.y = 0.25; c.add(b); const band = cyl(0.215, 0.215, 0.3, toon(col), 18); band.position.y = 0.25; c.add(band); const lid = cyl(0.2, 0.2, 0.04, toon('#9aa0a8'), 18); lid.position.y = 0.51; c.add(lid); const drip = mesh(new THREE.SphereGeometry(0.05, 6, 5), toon(col), false, false); drip.position.set(0, 0.47, 0.2); drip.scale.y = 1.6; c.add(drip); if (row === 1) cans.push({ c, i }); } } }
  const tags = CANS.map((c, i) => { const t = plane(0.8, 0.42, label(PRICES[i], '#fffaf0', i === 3 ? '#a8281e' : '#2a1a10', 400, 210, 120, 'p' + i)); t.position.set(-3.1 + i * 1.24, 1.97, -2.86); g.add(t); return t; });
  const sign = plane(3.6, 0.8, label('PAINT', '#2a1a10', '#f4d890', 900, 200, 150)); sign.position.set(0, 4.55, -3.2); g.add(sign);
  // counter, till, jars, lamp, barrels
  const ct = box(5, 1.2, 1.1, wood); ct.position.set(-1, 0.6, 2.2); g.add(ct); const top = box(5.2, 0.1, 1.3, toon('#5a3418')); top.position.set(-1, 1.25, 2.2); g.add(top);
  const till = rbox(0.8, 0.6, 0.6, 0.08, toon('#c8a040')); till.position.set(-2.6, 1.6, 2.2); g.add(till);
  for (let i = 0; i < 3; i++) { const c = cyl(0.19, 0.19, 0.34, toon(['#e84a4a', '#f0c020', '#3aa060'][i]), 12); c.position.set(-1.95 + i * 0.5, 1.47, 2.3); g.add(c); const j = cyl(0.21, 0.21, 0.12, toon('#d8c098'), 14); j.position.set(-1.95 + i * 0.5, 1.7, 2.3); g.add(j); }
  for (const [x, z] of [[5.2, -1.5], [5.6, 0.2], [-5.6, -1.6]]) { const b = cyl(0.55, 0.5, 1.2, toon('#8a5a32'), 16); b.position.set(x, 0.6, z); g.add(b); for (const y of [0.25, 0.95]) { const h = mesh(new THREE.TorusGeometry(0.54, 0.03, 5, 20), toon('#3a3a40')); h.rotation.x = Math.PI / 2; h.position.set(x, y, z); g.add(h); } }
  for (const x of [-2.5, 2.5]) { const c = cyl(0.02, 0.02, 1.2, toon('#2a1a10'), 5); c.position.set(x, 5.4, 0.5); g.add(c); const l = mesh(new THREE.SphereGeometry(0.22, 12, 10), toon('#fff0c8', { emissive: '#ffd890', ei: 1.3 }), false, false); l.position.set(x, 4.7, 0.5); g.add(l); }
  const win = plane(3, 2.2, tex('storewin', 256, 192, (q, w, h) => { const gr = q.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#9cc8ec'); gr.addColorStop(1, '#e8f0d8'); q.fillStyle = gr; q.fillRect(0, 0, w, h); q.fillStyle = '#7aa64a'; q.fillRect(0, h * 0.7, w, h * 0.3); q.fillStyle = '#a8281e'; q.fillRect(w * 0.6, h * 0.45, 60, 40); }), { emissive: '#ffffff', ei: 0.5 }); win.position.set(-6.95, 3, 0.5); win.rotation.y = Math.PI / 2; win.userData.noInk = true; g.add(win);
  g.userData = { cans, tags }; return g; }
