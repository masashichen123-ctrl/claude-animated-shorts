import * as THREE from 'three';
import { toon, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';

export const SALOON = new THREE.Vector3(0, 0, 0), STREET = new THREE.Vector3(600, 0, 0), CHAMBER = new THREE.Vector3(-600, 0, 0);
const r = rng(1900);
const GOLD = () => toon('#d9a83a', { emissive: '#5a3a00', ei: 0.3 });
const BRASS = () => toon('#c9973a', { emissive: '#4a3000', ei: 0.25 });

// ---------------- painted textures ----------------
export const T = {};
T.planks = canvasTex(512, 512, (c, w, h) => { const cols = ['#8a5a34', '#7d5030', '#946238', '#86572f', '#9a6a3c'];
  for (let y = 0; y < h; y += 32) { let x = -(r() * 200); while (x < w) { const L = 140 + r() * 200; c.fillStyle = cols[(r() * 5) | 0]; c.fillRect(x, y, L, 32);
    c.strokeStyle = 'rgba(40,22,10,0.25)'; c.lineWidth = 1.5; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(x, y + 6 + k * 7 + r() * 3); c.bezierCurveTo(x + L * 0.3, y + 4 + k * 7, x + L * 0.6, y + 10 + k * 7, x + L, y + 6 + k * 7); c.stroke(); }
    c.fillStyle = '#3e2414'; c.fillRect(x, y, 3, 32); x += L; } c.fillStyle = '#3e2414'; c.fillRect(0, y + 30, w, 2); } }, { repeat: [6, 6] });
T.brick = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#c8b8a4'; c.fillRect(0, 0, w, h); const B = 64, H = 24;
  for (let y = 0; y < h; y += H) for (let x = (y / H) % 2 ? -B / 2 : 0; x < w; x += B) { const l = 0.85 + r() * 0.3; c.fillStyle = `rgb(${158 * l | 0},${72 * l | 0},${52 * l | 0})`; c.fillRect(x + 2, y + 2, B - 4, H - 4);
    c.fillStyle = 'rgba(255,255,255,0.08)'; c.fillRect(x + 4, y + 3, B - 10, 3); } }, { repeat: [3, 3] });
T.brickTan = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#d8cbb4'; c.fillRect(0, 0, w, h); const B = 64, H = 24;
  for (let y = 0; y < h; y += H) for (let x = (y / H) % 2 ? -B / 2 : 0; x < w; x += B) { const l = 0.88 + r() * 0.24; c.fillStyle = `rgb(${196 * l | 0},${160 * l | 0},${112 * l | 0})`; c.fillRect(x + 2, y + 2, B - 4, H - 4); } }, { repeat: [3, 3] });
T.wainscot = canvasTex(512, 256, (c, w, h) => { c.fillStyle = '#5a3420'; c.fillRect(0, 0, w, h); for (let x = 0; x < w; x += 128) { c.fillStyle = '#6e4228'; c.fillRect(x + 14, 22, 100, h - 44); c.strokeStyle = '#3a2012'; c.lineWidth = 4; c.strokeRect(x + 14, 22, 100, h - 44);
  c.strokeStyle = 'rgba(255,220,160,0.18)'; c.lineWidth = 2; c.strokeRect(x + 20, 28, 88, h - 56); } c.fillStyle = '#3a2012'; c.fillRect(0, 0, w, 10); }, { repeat: [4, 1] });
T.wallpaper = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#7a2e2a'; c.fillRect(0, 0, w, h); c.fillStyle = '#8f3a32'; for (let x = 0; x < w; x += 64) c.fillRect(x, 0, 28, h);
  c.fillStyle = '#c9973a'; for (let y = 16; y < h; y += 64) for (let x = 46; x < w; x += 64) { c.beginPath(); c.moveTo(x, y); c.lineTo(x + 6, y + 10); c.lineTo(x, y + 20); c.lineTo(x - 6, y + 10); c.closePath(); c.fill(); } }, { repeat: [6, 2] });
T.tiles = canvasTex(512, 512, (c, w, h) => { const S = 32; for (let y = 0; y < h; y += S) for (let x = 0; x < w; x += S) { c.fillStyle = ((x + y) / S) % 2 ? '#e9e2d2' : '#2d3238'; c.fillRect(x, y, S, S); c.strokeStyle = 'rgba(0,0,0,0.25)'; c.strokeRect(x, y, S, S); } }, { repeat: [10, 10] });
T.mahogany = canvasTex(512, 128, (c, w, h) => { c.fillStyle = '#5a2414'; c.fillRect(0, 0, w, h); for (let i = 0; i < 40; i++) { c.strokeStyle = `rgba(${120 + r() * 40},${50 + r() * 20},30,0.35)`; c.lineWidth = 2; c.beginPath(); const y = r() * h; c.moveTo(0, y); c.bezierCurveTo(w * 0.3, y + 6, w * 0.6, y - 6, w, y + 2); c.stroke(); } }, { repeat: [4, 1] });
T.cobble = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#4a4440'; c.fillRect(0, 0, w, h); const B = 42, H = 22;
  for (let y = 0; y < h; y += H) for (let x = (y / H) % 2 ? -B / 2 : 0; x < w; x += B) { const l = 0.8 + r() * 0.35; c.fillStyle = `rgb(${120 * l | 0},${98 * l | 0},${82 * l | 0})`; c.beginPath(); c.roundRect(x + 2, y + 2, B - 4, H - 4, 5); c.fill(); c.fillStyle = 'rgba(255,255,255,0.07)'; c.fillRect(x + 6, y + 4, B - 14, 3); } }, { repeat: [14, 8] });
T.slabs = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#9c968c'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { const l = 0.9 + r() * 0.15; c.fillStyle = `rgb(${178 * l | 0},${172 * l | 0},${160 * l | 0})`; c.fillRect(x + 2, y + 2, 60, 60); } }, { repeat: [30, 2] });
T.plaster = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#e8dcc4'; c.fillRect(0, 0, w, h); for (let i = 0; i < 500; i++) { c.fillStyle = `rgba(150,120,80,${0.04 + r() * 0.05})`; c.fillRect(r() * w, r() * h, 6, 3); } }, { repeat: [6, 3] });
T.label = (text, bg = '#2b2420', fg = '#f4e6c4', w = 512, h = 160, font = 'bold 84px Georgia, serif', border = '#c9973a') => canvasTex(w, h, (c) => { c.fillStyle = bg; c.fillRect(0, 0, w, h); c.strokeStyle = border; c.lineWidth = 10; c.strokeRect(8, 8, w - 16, h - 16); c.fillStyle = fg; c.font = font; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(text, w / 2, h / 2 + 4); });

// ---------------- props ----------------
export function makeMug(full = 1) { const g = new THREE.Group();
  const glass = mesh(new THREE.CylinderGeometry(0.075, 0.068, 0.2, 14, 1, true), toon('#e9f2f4', { transparent: true, opacity: 0.35, depthWrite: false, side: THREE.DoubleSide }), false, false); glass.position.y = 0.1; g.add(glass);
  const beer = mesh(new THREE.CylinderGeometry(0.07, 0.064, 0.17 * full + 0.001, 14), toon('#e49a1c', { emissive: '#6a3a00', ei: 0.35 }), false, false); beer.position.y = 0.01 + 0.085 * full; g.add(beer);
  const foam = mesh(new THREE.CylinderGeometry(0.076, 0.07, 0.045, 14), toon('#fbf6ea')); foam.position.y = 0.025 + 0.17 * full; g.add(foam); foam.visible = full > 0.05;
  const handle = mesh(new THREE.TorusGeometry(0.05, 0.012, 6, 12, Math.PI), toon('#e9f2f4', { transparent: true, opacity: 0.6 })); handle.rotation.z = -Math.PI / 2; handle.position.set(0.075, 0.1, 0); g.add(handle);
  g.userData = { beer, foam, set: k => { beer.scale.y = Math.max(0.01, k); beer.position.y = 0.01 + 0.085 * k; foam.position.y = 0.025 + 0.17 * k; foam.visible = k > 0.05; } }; return g; }
export function makeNickel() { const t = canvasTex(128, 128, (c) => { c.fillStyle = '#c9c7c0'; c.beginPath(); c.arc(64, 64, 62, 0, 7); c.fill(); c.strokeStyle = '#8f8c84'; c.lineWidth = 6; c.stroke(); c.fillStyle = '#6f6c66'; c.font = 'bold 60px Georgia'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('5¢', 64, 68); });
  const m = mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.012, 24), [toon('#bdbab2'), toon('#ffffff', { map: t }), toon('#ffffff', { map: t })]); return m; }
export function makeShaker(scale = 1) { const g = new THREE.Group();
  const body = mesh(new THREE.CylinderGeometry(0.05, 0.055, 0.14, 12), toon('#dfeff4', { transparent: true, opacity: 0.55, depthWrite: false }), false, false); body.position.y = 0.07; g.add(body);
  const salt = mesh(new THREE.CylinderGeometry(0.045, 0.05, 0.09, 12), toon('#ffffff')); salt.position.y = 0.05; g.add(salt);
  const cap = mesh(new THREE.CylinderGeometry(0.042, 0.052, 0.05, 12), toon('#c9ccd2', { emissive: '#333', ei: 0.2 })); cap.position.y = 0.165; g.add(cap);
  const dome = mesh(new THREE.SphereGeometry(0.042, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2), toon('#c9ccd2')); dome.position.y = 0.19; g.add(dome);
  g.scale.setScalar(scale); return g; }
export function makeSaltGrains(n = 40) { const g = new THREE.Group(); const m = toon('#ffffff', { emissive: '#bfc8d0', ei: 0.6 }); const rr = rng(77);
  for (let i = 0; i < n; i++) { const s = mesh(new THREE.BoxGeometry(0.012, 0.012, 0.012), m, false, false); s.userData = { x: rr() - 0.5, z: rr() - 0.5, ph: rr(), s: 0.6 + rr() }; s.rotation.set(rr() * 3, rr() * 3, 0); g.add(s); } g.userData.noInk = true; return g; }
function fish() { const g = new THREE.Group(); const b = mesh(new THREE.SphereGeometry(0.06, 12, 8), toon('#aeb8c2', { emissive: '#3a4450', ei: 0.25 })); b.scale.set(2.8, 0.7, 1); g.add(b);
  const back = mesh(new THREE.SphereGeometry(0.06, 10, 6), toon('#4a5f78')); back.scale.set(2.5, 0.35, 0.9); back.position.y = 0.025; g.add(back);
  const tail = mesh(new THREE.ConeGeometry(0.05, 0.08, 4), toon('#8e99a4')); tail.rotation.z = Math.PI / 2; tail.scale.z = 0.3; tail.position.x = -0.2; g.add(tail);
  const eye = mesh(new THREE.SphereGeometry(0.01, 6, 4), toon('#16121a')); eye.position.set(0.13, 0.01, 0.045); g.add(eye); return g; }
function plate(rad = 0.28, col = '#f4efe4') { const p = mesh(new THREE.CylinderGeometry(rad, rad * 0.85, 0.03, 24), toon(col)); p.position.y = 0.015; const rim = mesh(new THREE.TorusGeometry(rad * 0.96, 0.012, 5, 24), toon('#3f5f8f')); rim.rotation.x = Math.PI / 2; rim.position.y = 0.03; const g = new THREE.Group(); g.add(p, rim); return g; }
export function makeFood(kind) { const g = new THREE.Group(); g.add(plate(kind === 'ham' ? 0.32 : 0.26)); const rr = rng(kind.length * 31);
  if (kind === 'herring') for (let i = 0; i < 6; i++) { const f = fish(); f.position.set((rr() - 0.5) * 0.18, 0.05 + i * 0.022, (rr() - 0.5) * 0.16); f.rotation.y = rr() * 6; g.add(f); }
  if (kind === 'ham') { const h = mesh(new THREE.SphereGeometry(0.17, 18, 12), toon('#d9786a')); h.scale.set(1.25, 0.75, 0.95); h.position.y = 0.13; g.add(h);
    const crust = mesh(new THREE.SphereGeometry(0.172, 18, 12, 0, Math.PI * 2, 0, Math.PI * 0.4), toon('#a0522d')); crust.scale.set(1.25, 0.75, 0.95); crust.position.y = 0.13; g.add(crust);
    const bone = mesh(new THREE.CylinderGeometry(0.02, 0.025, 0.14, 8), toon('#f4ead4')); bone.rotation.z = Math.PI / 2.4; bone.position.set(0.25, 0.17, 0); g.add(bone);
    for (let i = 0; i < 4; i++) { const s = mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.015, 16), toon('#ec9a8c')); s.position.set(-0.08 + i * 0.05, 0.04 + i * 0.004, 0.16); s.rotation.z = 0.3; g.add(s); } }
  if (kind === 'cheese') { const wheel = mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.13, 28, 1, false, 0.9, Math.PI * 2 - 1.2), toon('#f2c24a')); wheel.position.set(-0.03, 0.095, 0); g.add(wheel);
    const rind = mesh(new THREE.CylinderGeometry(0.203, 0.203, 0.133, 28, 1, true, 0.9, Math.PI * 2 - 1.2), toon('#d99a2a')); rind.position.copy(wheel.position); g.add(rind);
    const slice = mesh(new THREE.CylinderGeometry(0.18, 0.18, 0.12, 12, 1, false, 0, 0.9), toon('#f6d064')); slice.position.set(0.12, 0.09, 0.1); slice.rotation.y = 0.4; g.add(slice);
    for (let i = 0; i < 5; i++) { const hole = mesh(new THREE.SphereGeometry(0.015 + rr() * 0.01, 8, 6), toon('#c99620')); const a = 0.9 + rr() * 4.5; hole.position.set(-0.03 + Math.cos(a) * 0.2, 0.06 + rr() * 0.07, -Math.sin(a) * 0.2); g.add(hole); }
    for (let i = 0; i < 5; i++) { const cu = mesh(new THREE.BoxGeometry(0.05, 0.05, 0.05), toon('#f6d064')); cu.position.set(0.1 + (rr() - 0.5) * 0.1, 0.055, (rr() - 0.5) * 0.2); cu.rotation.y = rr(); g.add(cu); } }
  if (kind === 'crackers') for (let i = 0; i < 14; i++) { const k = mesh(new THREE.BoxGeometry(0.09, 0.012, 0.09), toon(i % 2 ? '#e9c98c' : '#dfbc7c')); k.position.set((rr() - 0.5) * 0.25, 0.04 + Math.floor(i / 4) * 0.014, (rr() - 0.5) * 0.25); k.rotation.y = rr(); g.add(k); }
  if (kind === 'pretzels') { for (let i = 0; i < 7; i++) { const p = makePretzel(); p.position.set((rr() - 0.5) * 0.24, 0.05 + (i > 4 ? 0.03 : 0), (rr() - 0.5) * 0.24); p.rotation.set(-Math.PI / 2 + (rr() - 0.5) * 0.3, 0, rr() * 6); g.add(p); } }
  return g; }
export function makePretzel(scale = 1) { const pts = []; for (let i = 0; i <= 64; i++) { const t = i / 64 * Math.PI * 2; const x = Math.sin(t) * (1 + 0.35 * Math.cos(2 * t)) * 0.07, y = (Math.cos(t) * 0.6 - 0.5 * Math.cos(2 * t) * 0.5) * 0.07; pts.push(new THREE.Vector3(x, y, Math.sin(3 * t) * 0.008)); }
  const g = new THREE.Group(); const tube = mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true), 64, 0.013, 6, true), toon('#9a5420', { emissive: '#3a1a00', ei: 0.2 })); g.add(tube);
  const rr = rng(5); for (let i = 0; i < 10; i++) { const s = mesh(new THREE.BoxGeometry(0.008, 0.008, 0.008), toon('#ffffff', { emissive: '#ffffff', ei: 0.5 })); const p = pts[(rr() * 64) | 0]; s.position.set(p.x, p.y, 0.014); g.add(s); } g.scale.setScalar(scale); return g; }
export function makeRegister() { const g = new THREE.Group(); const b = BRASS();
  const base = mesh(new THREE.BoxGeometry(0.55, 0.22, 0.45), b); base.position.y = 0.11; g.add(base);
  const top = mesh(new THREE.BoxGeometry(0.5, 0.25, 0.3), b); top.position.set(0, 0.32, -0.06); top.rotation.x = -0.35; g.add(top);
  for (let i = 0; i < 12; i++) { const k = mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.03, 8), toon('#f4efe4')); k.position.set(-0.18 + (i % 6) * 0.07, 0.25 + Math.floor(i / 6) * 0.05, 0.08 - Math.floor(i / 6) * 0.04); k.rotation.x = 0.4; g.add(k); }
  const card = mesh(new THREE.PlaneGeometry(0.22, 0.11), toon('#ffffff', { map: T.label('5¢', '#f4efe4', '#1d1b24', 256, 128, 'bold 90px Georgia', '#1d1b24') })); card.position.set(0, 0.56, -0.12); g.add(card);
  const flag = mesh(new THREE.BoxGeometry(0.24, 0.13, 0.02), b); flag.position.set(0, 0.56, -0.135); g.add(flag);
  const drawer = mesh(new THREE.BoxGeometry(0.5, 0.1, 0.4), toon('#7a4a24')); drawer.position.set(0, 0.06, 0.04); g.add(drawer); g.userData = { drawer, card }; return g; }
export function makeGavel() { const g = new THREE.Group(); const h = mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.2, 12), toon('#6e3a1e')); h.rotation.z = Math.PI / 2; g.add(h); const s = mesh(new THREE.CylinderGeometry(0.015, 0.015, 0.32, 6), toon('#8a5a2b')); s.position.y = -0.16; g.add(s); return g; }
function flag(w = 1.4, h = 0.9) { const t = canvasTex(260, 168, (c) => { for (let i = 0; i < 13; i++) { c.fillStyle = i % 2 ? '#f4f0e6' : '#b5262f'; c.fillRect(0, i * 13, 260, 13); } c.fillStyle = '#23356e'; c.fillRect(0, 0, 110, 91); c.fillStyle = '#f4f0e6'; for (let y = 0; y < 5; y++) for (let x = 0; x < 6; x++) c.fillRect(9 + x * 17, 8 + y * 17, 4, 4); });
  const g = new THREE.Group(); const pole = mesh(new THREE.CylinderGeometry(0.025, 0.025, 2.6, 8), GOLD()); pole.position.y = 1.3; g.add(pole);
  const geo = new THREE.PlaneGeometry(w, h, 12, 4); const p = geo.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, Math.sin(p.getX(i) * 4) * 0.05 * (p.getX(i) + w / 2)); geo.computeVertexNormals();
  const cl = mesh(geo, toon('#ffffff', { map: t, side: THREE.DoubleSide })); cl.position.set(w / 2 + 0.03, 2.1, 0); g.add(cl); const tip = mesh(new THREE.SphereGeometry(0.06, 8, 6), GOLD()); tip.position.y = 2.62; g.add(tip); return g; }
function lamp(warm = true) { const g = new THREE.Group(); const rod = mesh(new THREE.CylinderGeometry(0.015, 0.015, 0.8, 5), BRASS()); rod.position.y = 0.4; g.add(rod);
  const shade = mesh(new THREE.ConeGeometry(0.32, 0.25, 16, 1, true), toon('#2f5a3a', { side: THREE.DoubleSide })); shade.position.y = -0.02; g.add(shade);
  const bulb = mesh(new THREE.SphereGeometry(0.09, 10, 8), toon('#fff2c0', { emissive: '#ffd27a', ei: 1.4 }), false, false); bulb.position.y = -0.12; g.add(bulb); return g; }
function bottles(n, w) { const g = new THREE.Group(); const cols = ['#2f6b3a', '#6a3a1a', '#c9a24a', '#3a5a2a', '#8a2a2a', '#e8e2d0'];
  for (let i = 0; i < n; i++) { const h = 0.24 + r() * 0.14, c = cols[(r() * 6) | 0]; const b = mesh(new THREE.CylinderGeometry(0.045, 0.045, h, 10), toon(c, { emissive: c, ei: 0.15 })); b.position.set(-w / 2 + (i + 0.5) * w / n, h / 2, 0); g.add(b);
    const nk = mesh(new THREE.CylinderGeometry(0.014, 0.03, 0.1, 8), toon(c)); nk.position.set(b.position.x, h + 0.05, 0); g.add(nk);
    const lb = mesh(new THREE.BoxGeometry(0.06, 0.07, 0.092), toon(['#f4e6c4', '#e8c86a', '#f4efe4'][i % 3])); lb.position.set(b.position.x, h * 0.45, 0); g.add(lb); } return g; }
function chair() { const g = new THREE.Group(); const w = toon('#5e3a22'); const seat = mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.05, 14), w); seat.position.y = 0.48; g.add(seat);
  for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2 + 0.78; const l = mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.48, 5), w); l.position.set(Math.cos(a) * 0.16, 0.24, Math.sin(a) * 0.16); g.add(l); }
  const back = mesh(new THREE.TorusGeometry(0.2, 0.02, 5, 14, Math.PI), w); back.position.set(0, 0.75, -0.18); g.add(back); for (const x of [-0.18, 0.18]) { const s = mesh(new THREE.CylinderGeometry(0.015, 0.015, 0.3, 5), w); s.position.set(x, 0.62, -0.18); g.add(s); } return g; }
function table(rad = 0.5) { const g = new THREE.Group(); const top = mesh(new THREE.CylinderGeometry(rad, rad, 0.05, 20), toon('#ffffff', { map: T.mahogany })); top.position.y = 0.78; g.add(top);
  const leg = mesh(new THREE.CylinderGeometry(0.05, 0.06, 0.75, 8), toon('#3a2012')); leg.position.y = 0.38; g.add(leg); const foot = mesh(new THREE.CylinderGeometry(0.25, 0.3, 0.05, 12), toon('#3a2012')); foot.position.y = 0.03; g.add(foot); return g; }
function frame(w, h, col) { const g = new THREE.Group(); const f = mesh(new THREE.BoxGeometry(w + 0.12, h + 0.12, 0.05), GOLD()); g.add(f);
  const pic = mesh(new THREE.PlaneGeometry(w, h), toon('#ffffff', { map: canvasTex(128, 96, (c) => { c.fillStyle = col; c.fillRect(0, 0, 128, 96); c.fillStyle = 'rgba(255,240,200,0.5)'; c.beginPath(); c.arc(80, 30, 14, 0, 7); c.fill(); c.fillStyle = 'rgba(40,60,30,0.7)'; c.beginPath(); c.moveTo(0, 96); c.lineTo(40, 50); c.lineTo(80, 80); c.lineTo(128, 45); c.lineTo(128, 96); c.fill(); }) })); pic.position.z = 0.03; g.add(pic); return g; }

// ---------------- saloon interior ----------------
export function makeSaloon() {
  const g = new THREE.Group(); g.position.copy(SALOON);
  const W = 18, D = 14, H = 5;
  const floor = mesh(new THREE.PlaneGeometry(W, D), toon('#ffffff', { map: T.planks }), false, true); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const ceil = mesh(new THREE.PlaneGeometry(W, D), toon('#4a2c1a', { side: THREE.DoubleSide }), false, false); ceil.rotation.x = Math.PI / 2; ceil.position.y = H; g.add(ceil);
  for (let i = 0; i < 6; i++) { const b = mesh(new THREE.BoxGeometry(W, 0.25, 0.3), toon('#3a2012'), false, false); b.position.set(0, H - 0.12, -D / 2 + 1.2 + i * 2.4); g.add(b); }
  const wall = (w, h, mat, pos, ry) => { const m = mesh(new THREE.PlaneGeometry(w, h), mat, false, true); m.position.copy(pos); m.rotation.y = ry; g.add(m); return m; };
  const brick = toon('#ffffff', { map: T.brick }), paper = toon('#ffffff', { map: T.wallpaper }), wain = toon('#ffffff', { map: T.wainscot });
  wall(W, H - 1.2, paper, new THREE.Vector3(0, 1.2 + (H - 1.2) / 2, -D / 2), 0); wall(W, 1.2, wain, new THREE.Vector3(0, 0.6, -D / 2 + 0.01), 0);
  wall(D, H, brick, new THREE.Vector3(-W / 2, H / 2, 0), Math.PI / 2);
  wall(D, H - 1.2, paper, new THREE.Vector3(W / 2, 1.2 + (H - 1.2) / 2, 0), -Math.PI / 2); wall(D, 1.2, wain, new THREE.Vector3(W / 2 - 0.01, 0.6, 0), -Math.PI / 2);
  wall(W, H, brick, new THREE.Vector3(0, H / 2, D / 2), Math.PI);
  // right-wall windows (bright panes) and light shafts
  for (const z of [-3.5, 1, 5]) { const win = mesh(new THREE.PlaneGeometry(1.6, 2.2), toon('#fff1c8', { emissive: '#ffe1a0', ei: 1.0 }), false, false); win.position.set(W / 2 - 0.02, 2.6, z); win.rotation.y = -Math.PI / 2; g.add(win);
    const fr = mesh(new THREE.BoxGeometry(0.08, 2.4, 1.8), toon('#3a2012')); fr.position.set(W / 2 - 0.05, 2.6, z); g.add(fr);
    const bars = mesh(new THREE.BoxGeometry(0.1, 0.06, 1.6), toon('#3a2012')); bars.position.set(W / 2 - 0.06, 2.6, z); g.add(bars); const bv = mesh(new THREE.BoxGeometry(0.1, 2.2, 0.06), toon('#3a2012')); bv.position.set(W / 2 - 0.06, 2.6, z); g.add(bv);
    const shaft = mesh(new THREE.CylinderGeometry(0.9, 1.6, 6, 4, 1, true), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
      vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
      fragmentShader: `varying vec2 vUv; void main(){ float a = smoothstep(0.0, 0.5, vUv.y) * 0.09 * (0.6 + 0.4 * sin(vUv.x * 40.0)); gl_FragColor = vec4(1.0, 0.85, 0.55, a); }` }));
    shaft.position.set(W / 2 - 2.2, 1.6, z); shaft.rotation.set(0, Math.PI / 4, 0.75); shaft.userData.noInk = true; g.add(shaft); }
  // the bar: counter, brass rail, back bar with mirror, shelves of bottles, taps, register
  const bar = new THREE.Group(); bar.position.set(-1.5, 0, -4.4); g.add(bar);
  const mah = toon('#ffffff', { map: T.mahogany });
  const front = mesh(new THREE.BoxGeometry(12, 1.05, 0.7), mah); front.position.y = 0.52; bar.add(front);
  for (let i = 0; i < 10; i++) { const pn = mesh(new THREE.BoxGeometry(0.9, 0.6, 0.04), toon('#4a1c10')); pn.position.set(-5.4 + i * 1.2, 0.55, 0.36); bar.add(pn); }
  const topB = mesh(new THREE.BoxGeometry(12.3, 0.08, 0.95), toon('#3a140a')); topB.position.y = 1.08; bar.add(topB);
  const rail = mesh(new THREE.CylinderGeometry(0.035, 0.035, 12, 8), BRASS()); rail.rotation.z = Math.PI / 2; rail.position.set(0, 0.22, 0.55); bar.add(rail);
  for (let i = 0; i < 7; i++) { const br = mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.25, 5), BRASS()); br.position.set(-5.5 + i * 1.85, 0.12, 0.5); br.rotation.x = 0.5; bar.add(br); }
  const back = new THREE.Group(); back.position.set(-1.5, 0, -6.75); g.add(back);
  const cab = mesh(new THREE.BoxGeometry(11, 1.1, 0.6), mah); cab.position.y = 0.55; back.add(cab);
  const mirror = mesh(new THREE.PlaneGeometry(8, 1.6), toon('#9fb4bc', { emissive: '#2a3a40', ei: 0.4 }), false, false); mirror.position.set(0, 2.2, -0.05); back.add(mirror);
  const mf = mesh(new THREE.BoxGeometry(8.3, 1.9, 0.06), mah); mf.position.set(0, 2.2, -0.09); back.add(mf);
  for (const y of [1.15, 3.2]) { const sh = mesh(new THREE.BoxGeometry(11, 0.06, 0.4), toon('#3a140a')); sh.position.set(0, y, 0.05); back.add(sh); const bt = bottles(46, 10.6); bt.position.set(0, y + 0.03, 0.05); back.add(bt); }
  const crown = mesh(new THREE.BoxGeometry(11.4, 0.4, 0.5), mah); crown.position.set(0, 4.0, 0); back.add(crown);
  const sign = mesh(new THREE.PlaneGeometry(3.6, 0.5), toon('#ffffff', { map: T.label('SALOON', '#2b1a10', '#e8c06a') })); sign.position.set(0, 4.0, 0.26); back.add(sign);
  for (let i = 0; i < 4; i++) { const tap = new THREE.Group(); tap.position.set(-3 + i * 0.5, 1.12, -0.15); bar.add(tap); const b = mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.25, 8), BRASS()); b.position.y = 0.12; tap.add(b); const h = mesh(new THREE.CylinderGeometry(0.02, 0.03, 0.22, 8), toon('#1d1b24')); h.position.y = 0.33; tap.add(h); }
  const reg = makeRegister(); reg.position.set(3.4, 1.12, -0.1); bar.add(reg); g.userData.register = reg;
  for (let i = 0; i < 6; i++) { const m = makeMug(i % 3 === 0 ? 0.2 : 1); m.position.set(-5.4 + i * 0.27, 1.12, -0.25); m.scale.setScalar(0.9); bar.add(m); }
  for (let i = 0; i < 3; i++) { const sh = makeShaker(1); sh.position.set(-4 + i * 3.5, 1.12, 0.25); bar.add(sh); }
  const spit = mesh(new THREE.CylinderGeometry(0.15, 0.12, 0.25, 12), BRASS()); spit.position.set(1.5, 0.12, -3.6); g.add(spit);
  // lamps (and their light), tables with chairs, pictures, clock
  g.userData.lampLights = [];
  for (const [x, z] of [[-4, -2], [2, -2], [-4, 2.5], [3, 2.5]]) { const l = lamp(); l.position.set(x, H - 1.0, z); g.add(l); const pl = new THREE.PointLight('#ffc070', 2.2, 7, 2); pl.position.set(x, H - 1.2, z); g.add(pl); g.userData.lampLights.push(pl); }
  for (const [x, z] of [[-4.5, 1.5], [-1, 2.8], [2.2, 0.8], [-6.3, 4.5], [1.5, 5]]) { const t = table(0.55); t.position.set(x, 0, z); g.add(t);
    for (let k = 0; k < 3; k++) { const ch = chair(); const a = k / 3 * Math.PI * 2 + x; ch.position.set(x + Math.cos(a) * 0.85, 0, z + Math.sin(a) * 0.85); ch.rotation.y = -a - Math.PI / 2; g.add(ch); }
    const m = makeMug(0.6); m.position.set(x + 0.15, 0.8, z); g.add(m); }
  for (const [z, col] of [[-4, '#6a8fb0'], [-1, '#b08a5a'], [2, '#8a6a9a']]) { const p = frame(1.3, 0.9, col); p.position.set(-W / 2 + 0.05, 2.7, z); p.rotation.y = Math.PI / 2; g.add(p); }
  const clock = new THREE.Group(); clock.position.set(4.5, 3.3, -D / 2 + 0.06); g.add(clock); const face = mesh(new THREE.CircleGeometry(0.45, 24), toon('#f4efe4')); clock.add(face); const rim = mesh(new THREE.TorusGeometry(0.45, 0.05, 6, 24), GOLD()); clock.add(rim);
  const hh = mesh(new THREE.BoxGeometry(0.03, 0.25, 0.02), toon('#16121a')); hh.position.set(0, 0.1, 0.02); clock.add(hh); const mh = mesh(new THREE.BoxGeometry(0.02, 0.35, 0.02), toon('#16121a')); mh.position.set(0.12, -0.05, 0.03); mh.rotation.z = -2; clock.add(mh); g.userData.clockHand = mh;
  // swinging doors in the front wall
  g.userData.doors = [-1, 1].map(sx => { const piv = new THREE.Group(); piv.position.set(sx * 0.75, 0, D / 2 - 0.05); g.add(piv); const d = mesh(new THREE.BoxGeometry(0.72, 1.1, 0.05), toon('#6e4224')); d.position.set(-sx * 0.36, 1.2, 0); piv.add(d);
    for (let k = 0; k < 4; k++) { const sl = mesh(new THREE.BoxGeometry(0.6, 0.06, 0.07), toon('#4a2a14')); sl.position.set(-sx * 0.36, 0.9 + k * 0.2, 0); piv.add(sl); } piv.userData.sx = sx; return piv; });
  const doorway = mesh(new THREE.PlaneGeometry(1.6, 2.8), toon('#fff1c8', { emissive: '#ffe1a0', ei: 1.0 }), false, false); doorway.position.set(0, 1.4, D / 2 - 0.02); doorway.rotation.y = Math.PI; g.add(doorway);
  // free lunch table along the right wall, with chalkboard sign
  const lt = new THREE.Group(); lt.position.set(6.6, 0, -2.0); g.add(lt);
  const top = mesh(new THREE.BoxGeometry(1.3, 0.06, 4.4), toon('#ffffff', { map: T.mahogany })); top.position.y = 0.92; lt.add(top);
  const cloth = mesh(new THREE.BoxGeometry(1.36, 0.02, 4.46), toon('#f4efe4')); cloth.position.y = 0.96; lt.add(cloth);
  const runner = mesh(new THREE.BoxGeometry(0.5, 0.025, 4.48), toon('#b5262f')); runner.position.y = 0.97; lt.add(runner);
  for (const [x, z] of [[-0.55, -2.1], [0.55, -2.1], [-0.55, 2.1], [0.55, 2.1]]) { const l = mesh(new THREE.BoxGeometry(0.08, 0.9, 0.08), toon('#3a2012')); l.position.set(x, 0.45, z); lt.add(l); }
  const FOODS = ['herring', 'ham', 'cheese', 'crackers', 'pretzels'];
  g.userData.foods = FOODS.map((k, i) => { const f = makeFood(k); f.position.set(0, 0.98, -1.7 + i * 0.85); f.scale.setScalar(1.5); lt.add(f); return f; });
  const sh2 = makeShaker(1.4); sh2.position.set(0.45, 0.98, 1.9); lt.add(sh2); g.userData.lunchShaker = sh2;
  const board = new THREE.Group(); board.position.set(0.95, 0, 0.0); board.rotation.y = -Math.PI / 2; lt.add(board);
  const easel = mesh(new THREE.BoxGeometry(1.5, 1.0, 0.05), toon('#ffffff', { map: canvasTex(384, 256, (c) => { c.fillStyle = '#26302c'; c.fillRect(0, 0, 384, 256); c.strokeStyle = '#8a5a2b'; c.lineWidth = 16; c.strokeRect(0, 0, 384, 256);
    c.fillStyle = '#f4f0e6'; c.font = 'bold 64px Georgia, serif'; c.textAlign = 'center'; c.fillText('FREE', 192, 104); c.fillText('LUNCH', 192, 180); c.fillStyle = '#e8c06a'; c.font = '28px Georgia'; c.fillText('with every beer', 192, 228); }) }));
  easel.position.set(0, 1.9, 0); board.add(easel); for (const x of [-0.6, 0.6]) { const l = mesh(new THREE.BoxGeometry(0.05, 1.9, 0.05), toon('#5e3a22')); l.position.set(x, 0.95, -0.06); board.add(l); }
  g.userData.lunch = lt; g.userData.lunchSign = board; g.userData.bar = bar;
  return g;
}

// ---------------- Chicago street, 1900 ----------------
export function makeStreet() {
  const g = new THREE.Group(); g.position.copy(STREET);
  const road = mesh(new THREE.PlaneGeometry(400, 16), toon('#ffffff', { map: T.cobble }), false, true); road.rotation.x = -Math.PI / 2; road.position.z = 3; g.add(road);
  for (const z of [1.6, 3.0, 4.4, 5.8]) { const t = mesh(new THREE.BoxGeometry(400, 0.04, 0.08), toon('#8a8a90', { emissive: '#333', ei: 0.2 })); t.position.set(0, 0.03, z); g.add(t); }
  for (const [z, w] of [[-6.5, 3], [12.5, 3]]) { const sw = mesh(new THREE.BoxGeometry(400, 0.18, w), toon('#ffffff', { map: T.slabs })); sw.position.set(0, 0.09, z); g.add(sw);
    const curb = mesh(new THREE.BoxGeometry(400, 0.2, 0.15), toon('#7a756c')); curb.position.set(0, 0.1, z + (z < 0 ? w / 2 : -w / 2)); g.add(curb); }
  const far = mesh(new THREE.PlaneGeometry(800, 300), toon('#c9b48a'), false, false); far.rotation.x = -Math.PI / 2; far.position.y = -0.01; g.add(far);
  // building facades along both sides
  const facade = (x, z, w, h, ry, mat, trim, k) => { const b = new THREE.Group(); b.position.set(x, 0, z); b.rotation.y = ry; g.add(b);
    const body = mesh(new THREE.BoxGeometry(w, h, 10), mat); body.position.set(0, h / 2, -5); b.add(body);
    const cornice = mesh(new THREE.BoxGeometry(w + 0.4, 0.6, 0.7), toon(trim)); cornice.position.set(0, h + 0.1, 0.1); b.add(cornice);
    const dent = mesh(new THREE.BoxGeometry(w + 0.2, 0.25, 0.4), toon('#3a2e2a')); dent.position.set(0, h - 0.3, 0.05); b.add(dent);
    const floors = Math.floor((h - 4.5) / 3.2); const cols = Math.max(2, Math.floor(w / 2.4));
    for (let fl = 0; fl < floors; fl++) for (let ci = 0; ci < cols; ci++) { const wx = -w / 2 + (ci + 0.5) * w / cols, wy = 5.6 + fl * 3.2;
      const sill = mesh(new THREE.BoxGeometry(1.3, 0.15, 0.25), toon(trim)); sill.position.set(wx, wy - 1.05, 0.1); b.add(sill); const lin = mesh(new THREE.BoxGeometry(1.4, 0.25, 0.2), toon(trim)); lin.position.set(wx, wy + 1.05, 0.08); b.add(lin);
      const win = mesh(new THREE.PlaneGeometry(1.05, 1.8), toon(r() < 0.25 ? '#ffd88a' : '#33424f', r() < 0.25 ? { emissive: '#7a5a20', ei: 0.6 } : {}), false, false); win.position.set(wx, wy, 0.02); b.add(win);
      const mu = mesh(new THREE.BoxGeometry(0.05, 1.8, 0.04), toon('#e8e0d0')); mu.position.set(wx, wy, 0.04); b.add(mu); }
    // shop front
    const shop = mesh(new THREE.PlaneGeometry(w - 1, 2.8), toon('#2c3a44', { emissive: '#1a2228', ei: 0.3 }), false, false); shop.position.set(0, 1.7, 0.02); b.add(shop);
    const sfr = mesh(new THREE.BoxGeometry(w - 0.6, 0.35, 0.3), toon(trim)); sfr.position.set(0, 3.25, 0.1); b.add(sfr);
    return b; };
  const MATS = [toon('#ffffff', { map: T.brick }), toon('#ffffff', { map: T.brickTan }), toon('#ffffff', { map: T.brick })];
  const TRIM = ['#e8dcc4', '#c9b48c', '#5a3a2a', '#e8dcc4'];
  let x = -70; let k = 0; while (x < 70) { const w = 8 + r() * 6, h = 11 + r() * 9; facade(x + w / 2, -8, w, h, 0, MATS[k % 3], TRIM[k % 4], k); x += w + 0.05; k++; }
  x = -70; while (x < 70) { const w = 8 + r() * 6, h = 11 + r() * 9; facade(x + w / 2, 14, w, h, Math.PI, MATS[(k + 1) % 3], TRIM[k % 4], k); x += w + 0.05; k++; }
  // the saloon front (centre of the near side)
  const sal = new THREE.Group(); sal.position.set(0, 0, -7.95); g.add(sal);
  const sf = mesh(new THREE.BoxGeometry(11, 4.2, 0.3), toon('#ffffff', { map: T.mahogany })); sf.position.set(0, 2.1, 0); sal.add(sf);
  const sign = mesh(new THREE.PlaneGeometry(7, 1.1), toon('#ffffff', { map: T.label('SALOON', '#1e3a2a', '#f0c860', 700, 160, 'bold 110px Georgia, serif') })); sign.position.set(0, 4.9, 0.32); sal.add(sign);
  const signB = mesh(new THREE.BoxGeometry(7.3, 1.3, 0.2), GOLD()); signB.position.set(0, 4.9, 0.18); sal.add(signB);
  const awn = mesh(new THREE.BoxGeometry(11, 0.08, 2.2), toon('#ffffff', { map: canvasTex(256, 64, (c) => { for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? '#f4efe4' : '#b5262f'; c.fillRect(i * 16, 0, 16, 64); } }) }));
  awn.position.set(0, 3.9, 1.05); awn.rotation.x = 0.22; sal.add(awn);
  for (const sx of [-1, 1]) { const w = mesh(new THREE.PlaneGeometry(3.2, 2.2), toon('#ffd88a', { emissive: '#a06a20', ei: 0.8 }), false, false); w.position.set(sx * 3.4, 1.9, 0.17); sal.add(w); }
  const wsign = mesh(new THREE.PlaneGeometry(2.4, 0.9), toon('#ffffff', { map: T.label('FREE LUNCH', '#f4efe4', '#b5262f', 512, 192, 'bold 76px Georgia, serif', '#b5262f') }), false, false); wsign.position.set(3.4, 2.0, 0.19); sal.add(wsign);
  const door = mesh(new THREE.PlaneGeometry(1.6, 2.6), toon('#ffd88a', { emissive: '#a06a20', ei: 0.8 }), false, false); door.position.set(0, 1.3, 0.17); sal.add(door);
  for (const sx of [-1, 1]) { const d = mesh(new THREE.BoxGeometry(0.75, 1.1, 0.05), toon('#6e4224')); d.position.set(sx * 0.4, 1.3, 0.25); sal.add(d); }
  // lamps, poles, wires, barrels, crates
  for (let i = -6; i <= 6; i++) { if (Math.abs(i * 9 + 3) < 8) continue; const lp = new THREE.Group(); lp.position.set(i * 9 + 3, 0, -5.2); g.add(lp); const p = mesh(new THREE.CylinderGeometry(0.07, 0.1, 3.8, 8), toon('#1d2a24')); p.position.y = 1.9; lp.add(p);
    const head = mesh(new THREE.CylinderGeometry(0.18, 0.28, 0.5, 6), toon('#1d2a24')); head.position.y = 4.0; lp.add(head); const gl = mesh(new THREE.SphereGeometry(0.17, 8, 6), toon('#fff1c8', { emissive: '#ffd27a', ei: 1.0 }), false, false); gl.position.y = 3.85; lp.add(gl); }
  for (let i = -4; i <= 4; i++) { if (i === 0 || i === 1) continue; const p = mesh(new THREE.CylinderGeometry(0.12, 0.15, 9, 7), toon('#5a3a24')); p.position.set(i * 15, 4.5, 11.2); g.add(p); const cb = mesh(new THREE.BoxGeometry(2.4, 0.12, 0.12), toon('#5a3a24')); cb.position.set(i * 15, 8.4, 11.2); g.add(cb); }
  for (const dz of [-0.9, 0.9]) { const wire = mesh(new THREE.CylinderGeometry(0.012, 0.012, 130, 4), toon('#16121a'), false, false); wire.rotation.z = Math.PI / 2; wire.position.set(0, 8.5, 11.2 + dz * 0); wire.position.x = 0; wire.position.z += dz * 0.8; g.add(wire); }
  for (const [bx, bz] of [[-6.5, -6.2], [-7.2, -6.6], [6.8, -6.3]]) { const b = mesh(new THREE.CylinderGeometry(0.35, 0.35, 0.9, 12), toon('#8a5a34')); b.position.set(bx, 0.63, bz); g.add(b); const rg = mesh(new THREE.TorusGeometry(0.355, 0.03, 4, 14), toon('#2b2a30')); rg.rotation.x = Math.PI / 2; rg.position.set(bx, 0.85, bz); g.add(rg); }
  // distant skyline blocks in haze
  for (let i = 0; i < 40; i++) { const b = mesh(new THREE.BoxGeometry(10 + r() * 14, 20 + r() * 40, 10), toon(['#9a7a6a', '#a89080', '#8a7060'][i % 3]), false, false); b.position.set(-180 + i * 9 + r() * 4, 10, -60 - r() * 60); g.add(b); }
  return g;
}

// ---------------- City Council chamber, 1913 ----------------
export function makeChamber() {
  const g = new THREE.Group(); g.position.copy(CHAMBER);
  const W = 24, D = 20, H = 8;
  const floor = mesh(new THREE.PlaneGeometry(W, D), toon('#ffffff', { map: T.tiles }), false, true); floor.rotation.x = -Math.PI / 2; g.add(floor);
  const carpet = mesh(new THREE.PlaneGeometry(3, D - 2), toon('#7a1e24'), false, true); carpet.rotation.x = -Math.PI / 2; carpet.position.y = 0.01; g.add(carpet);
  const ceil = mesh(new THREE.PlaneGeometry(W, D), toon('#e8dcc4', { side: THREE.DoubleSide }), false, false); ceil.rotation.x = Math.PI / 2; ceil.position.y = H; g.add(ceil);
  const plaster = toon('#ffffff', { map: T.plaster }), wain = toon('#ffffff', { map: T.wainscot });
  const wall = (w, h, mat, pos, ry) => { const m = mesh(new THREE.PlaneGeometry(w, h), mat, false, true); m.position.copy(pos); m.rotation.y = ry; g.add(m); };
  for (const [w, pos, ry] of [[W, new THREE.Vector3(0, 0, -D / 2), 0], [D, new THREE.Vector3(-W / 2, 0, 0), Math.PI / 2], [D, new THREE.Vector3(W / 2, 0, 0), -Math.PI / 2], [W, new THREE.Vector3(0, 0, D / 2), Math.PI]]) {
    wall(w, H - 2.4, plaster, pos.clone().add(new THREE.Vector3(0, 2.4 + (H - 2.4) / 2, 0)), ry); wall(w, 2.4, wain, pos.clone().add(new THREE.Vector3(0, 1.2, 0)).add(new THREE.Vector3(Math.sin(ry) * 0.01, 0, Math.cos(ry) * 0.01)), ry); }
  for (const sx of [-1, 1]) for (const z of [-5, 0, 5]) { const win = mesh(new THREE.PlaneGeometry(2.2, 4.2), toon('#fff1c8', { emissive: '#ffe1a0', ei: 1.0 }), false, false); win.position.set(sx * (W / 2 - 0.02), 4.6, z); win.rotation.y = -sx * Math.PI / 2; g.add(win);
    const fr = mesh(new THREE.BoxGeometry(0.1, 4.5, 2.5), toon('#4a2a14')); fr.position.set(sx * (W / 2 - 0.05), 4.6, z); g.add(fr); const mu = mesh(new THREE.BoxGeometry(0.12, 0.08, 2.2), toon('#4a2a14')); mu.position.set(sx * (W / 2 - 0.06), 4.6, z); g.add(mu); }
  // dais at the back: raised platform, president's desk, gavel, flags, seal
  const dais = mesh(new THREE.BoxGeometry(10, 0.8, 3), toon('#ffffff', { map: T.mahogany })); dais.position.set(0, 0.4, -D / 2 + 2.2); g.add(dais);
  const desk = mesh(new THREE.BoxGeometry(5, 1.2, 1), toon('#ffffff', { map: T.mahogany })); desk.position.set(0, 1.4, -D / 2 + 3.2); g.add(desk);
  const deskTop = mesh(new THREE.BoxGeometry(5.2, 0.08, 1.15), toon('#3a140a')); deskTop.position.set(0, 2.04, -D / 2 + 3.2); g.add(deskTop);
  const gavel = makeGavel(); gavel.position.set(0.8, 2.3, -D / 2 + 3.4); g.add(gavel); g.userData.gavel = gavel;
  const block = mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.06, 14), toon('#4a2a14')); block.position.set(0.8, 2.1, -D / 2 + 3.4); g.add(block); g.userData.block = block;
  for (const sx of [-1, 1]) { const f = flag(); f.position.set(sx * 4.2, 0.8, -D / 2 + 1.2); f.rotation.y = sx > 0 ? Math.PI : 0; g.add(f); }
  const seal = mesh(new THREE.CircleGeometry(1.1, 32), toon('#ffffff', { map: canvasTex(256, 256, (c) => { c.fillStyle = '#23356e'; c.beginPath(); c.arc(128, 128, 126, 0, 7); c.fill(); c.strokeStyle = '#d9a83a'; c.lineWidth = 10; c.stroke();
    c.fillStyle = '#d9a83a'; c.font = 'bold 30px Georgia'; c.textAlign = 'center'; c.fillText('CITY OF', 128, 90); c.fillText('CHICAGO', 128, 128); c.font = 'bold 26px Georgia'; c.fillText('1913', 128, 175); }) }));
  seal.position.set(0, 5.4, -D / 2 + 0.03); g.add(seal);
  const banner = mesh(new THREE.PlaneGeometry(7, 0.9), toon('#ffffff', { map: T.label('CITY COUNCIL', '#3a140a', '#e8c06a', 700, 110, 'bold 70px Georgia, serif') })); banner.position.set(0, 7.0, -D / 2 + 0.03); g.add(banner);
  // aldermen's desks in rows
  g.userData.desks = [];
  for (let row = 0; row < 4; row++) for (let c = 0; c < 6; c++) { const x = -8 + c * 3.2 + (c > 2 ? 0.6 : -0.6), z = -3 + row * 2.6; const d = mesh(new THREE.BoxGeometry(2.4, 1.0, 0.7), toon('#ffffff', { map: T.mahogany })); d.position.set(x, 0.5, z); g.add(d);
    const tp = mesh(new THREE.BoxGeometry(2.5, 0.06, 0.8), toon('#3a140a')); tp.position.set(x, 1.03, z); g.add(tp); g.userData.desks.push(new THREE.Vector3(x, 0, z + 0.7)); }
  // public gallery rail and benches at the back (the "defense" side)
  for (let i = 0; i < 3; i++) { const b = mesh(new THREE.BoxGeometry(8, 0.45, 0.6), toon('#5e3a22')); b.position.set(-6, 0.45, 8.3 - i * 0.0 + i * -0.0); b.position.z = 7.2 + i * 1.0; g.add(b); const bk = mesh(new THREE.BoxGeometry(8, 0.6, 0.08), toon('#5e3a22')); bk.position.set(-6, 0.95, 7.45 + i * 1.0); g.add(bk); }
  for (let i = 0; i < 3; i++) { const b = mesh(new THREE.BoxGeometry(8, 0.45, 0.6), toon('#5e3a22')); b.position.set(6, 0.45, 7.2 + i * 1.0); g.add(b); const bk = mesh(new THREE.BoxGeometry(8, 0.6, 0.08), toon('#5e3a22')); bk.position.set(6, 0.95, 7.45 + i * 1.0); g.add(bk); }
  const railB = mesh(new THREE.BoxGeometry(W - 2, 0.9, 0.12), toon('#4a2a14')); railB.position.set(0, 0.45, 6.4); g.add(railB);
  const dl = mesh(new THREE.PlaneGeometry(2.6, 0.7), toon('#ffffff', { map: T.label('FOR THE FREE LUNCH', '#f4efe4', '#3a140a', 512, 140, 'bold 44px Georgia, serif', '#3a140a') })); dl.position.set(-6, 1.6, 6.32); dl.rotation.y = Math.PI; g.add(dl);
  for (const [x, z] of [[-6, -1], [6, -1], [-6, 4], [6, 4]]) { const ch = new THREE.Group(); ch.position.set(x, H - 1.4, z); g.add(ch); const ring = mesh(new THREE.TorusGeometry(0.7, 0.05, 6, 20), BRASS()); ring.rotation.x = Math.PI / 2; ch.add(ring);
    for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2; const b = mesh(new THREE.SphereGeometry(0.09, 8, 6), toon('#fff2c0', { emissive: '#ffd27a', ei: 1.3 }), false, false); b.position.set(Math.cos(a) * 0.7, 0.1, Math.sin(a) * 0.7); ch.add(b); }
    const pl = new THREE.PointLight('#ffd08a', 2.5, 12, 2); pl.position.set(x, H - 1.6, z); g.add(pl); }
  return g;
}
