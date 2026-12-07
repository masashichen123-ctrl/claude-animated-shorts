// Detailed modern fire engine. Front = +z, ground y = 0, length ~8.6 (z -4.1..4.55), width 2.5.
import * as THREE from 'three';
import { toon, mesh, canvasTex } from './toon.js';

const box = (w, h, d, m, cast = true, recv = true) => mesh(new THREE.BoxGeometry(w, h, d), m, cast, recv);
const cyl = (r1, r2, h, m, seg = 20) => mesh(new THREE.CylinderGeometry(r1, r2, h, seg), m);
const TX = {};
const tex = (k, w, h, draw, o) => (TX[k] ||= canvasTex(w, h, draw, o));

// extrude a side profile (u = z, v = y) across the width (x)
function sideProfile(pts, width, mat) {
  const s = new THREE.Shape(); pts.forEach(([u, v, q], i) => { if (!i) s.moveTo(u, v); else if (q) s.quadraticCurveTo(q[0], q[1], u, v); else s.lineTo(u, v); });
  const g = new THREE.Group(); const side = new THREE.ExtrudeGeometry(s, { depth: width, bevelEnabled: false, curveSegments: 12 }); side.translate(0, 0, -width / 2);
  g.add(mesh(side, mat)); for (const z of [width / 2, -width / 2]) { const c = new THREE.ShapeGeometry(s, 12); c.translate(0, 0, z); g.add(mesh(c, mat)); }
  g.rotation.y = -Math.PI / 2; return g; // local u -> world z
}

const shutterTex = () => tex('tshut', 256, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, '#9aa0a8'); gr.addColorStop(0.5, '#e4e8ec'); gr.addColorStop(1, '#a8aeb6'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 10) { g.fillStyle = 'rgba(20,24,30,0.32)'; g.fillRect(0, y, w, 2); g.fillStyle = 'rgba(255,255,255,0.5)'; g.fillRect(0, y + 2, w, 1); }
  g.fillStyle = '#5a6068'; g.fillRect(w * 0.36, h - 22, w * 0.28, 12); }, { repeat: [1, 1] });
const gaugeTex = () => tex('tgauge', 512, 256, (g, w, h) => { g.fillStyle = '#2a2c30'; g.fillRect(0, 0, w, h); g.strokeStyle = '#b8bec6'; g.lineWidth = 6; g.strokeRect(6, 6, w - 12, h - 12);
  [[90, 80, 50], [210, 80, 50], [330, 80, 34], [430, 80, 34]].forEach(([x, y, r]) => { g.fillStyle = '#d8dce0'; g.beginPath(); g.arc(x, y, r + 6, 0, 7); g.fill(); g.fillStyle = '#f8f6ee'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
    g.strokeStyle = '#222'; g.lineWidth = 2; for (let a = -2.4; a <= 2.41; a += 0.4) { g.beginPath(); g.moveTo(x + Math.sin(a) * r * 0.78, y - Math.cos(a) * r * 0.78); g.lineTo(x + Math.sin(a) * r * 0.95, y - Math.cos(a) * r * 0.95); g.stroke(); }
    g.strokeStyle = '#c81818'; g.lineWidth = 4; g.beginPath(); g.moveTo(x, y); g.lineTo(x + r * 0.7, y - r * 0.3); g.stroke(); });
  const cols = ['#d82020', '#2050c8', '#e8c020', '#20a040', '#e8e8e8', '#e07010']; for (let i = 0; i < 6; i++) { const x = 50 + i * 80; g.fillStyle = '#9aa0a8'; g.fillRect(x - 22, 170, 44, 50); g.fillStyle = cols[i]; g.fillRect(x - 16, 176, 32, 12); g.fillStyle = '#d8dce0'; g.beginPath(); g.arc(x, 205, 12, 0, 7); g.fill(); } });
const textTex = (txt, fg, bg, w, h, font, k = '') => tex('ttxt' + txt + fg + bg + k, w, h, (g) => { if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); } else g.clearRect(0, 0, w, h);
  g.font = `900 ${font}px Nunito, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = font * 0.14; g.strokeStyle = '#1a1208'; g.strokeText(txt, w / 2, h / 2 + 2); g.fillStyle = fg; g.fillText(txt, w / 2, h / 2 + 2); });
const crossTex = () => tex('tcross', 256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.translate(w / 2, h / 2); const arm = (r) => { g.beginPath(); for (let i = 0; i < 4; i++) { g.rotate(Math.PI / 2); g.moveTo(-28, -30); g.lineTo(-46, -r); g.quadraticCurveTo(0, -r + 18, 46, -r); g.lineTo(28, -30); g.lineTo(0, 0); } g.fill(); };
  g.fillStyle = '#1a1208'; arm(124); g.fillStyle = '#e8b830'; arm(112); g.fillStyle = '#c81818'; g.beginPath(); g.arc(0, 0, 44, 0, 7); g.fill(); g.fillStyle = '#e8b830'; g.beginPath(); g.arc(0, 0, 36, 0, 7); g.fill();
  g.fillStyle = '#c81818'; g.font = '900 44px Nunito, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('1', 0, 3); });
const chevronTex = () => tex('tchev', 256, 128, (g, w, h) => { g.fillStyle = '#f0c818'; g.fillRect(0, 0, w, h); g.fillStyle = '#c81818'; for (let x = -h; x < w + h; x += 48) { g.beginPath(); g.moveTo(x, h); g.lineTo(x + 24, h); g.lineTo(x + 24 + h, 0); g.lineTo(x + h, 0); g.fill(); } }, { repeat: [2, 1] });
const hoseTex = () => tex('those', 256, 64, (g, w, h) => { const c = ['#e8d040', '#3060c0', '#e8d040', '#d83030']; for (let i = 0; i < 4; i++) { const y = i * h / 4; const gr = g.createLinearGradient(0, y, 0, y + h / 4); gr.addColorStop(0, '#222'); gr.addColorStop(0.2, c[i]); gr.addColorStop(0.8, c[i]); gr.addColorStop(1, '#222'); g.fillStyle = gr; g.fillRect(0, y, w, h / 4); } }, { repeat: [4, 1] });
const treadTex = () => tex('ttread', 256, 64, (g, w, h) => { g.fillStyle = '#26262a'; g.fillRect(0, 0, w, h); g.fillStyle = '#121214'; for (let x = 0; x < w; x += 16) { g.fillRect(x, 0, 6, h * 0.42); g.fillRect(x + 8, h * 0.58, 6, h * 0.42); } g.fillRect(0, h * 0.47, w, 3); }, { repeat: [6, 1] });
const diamondTex = () => tex('tdiam', 128, 128, (g, w, h) => { g.fillStyle = '#c4c8ce'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 16) for (let x = (y / 16 % 2) * 8; x < w; x += 16) { g.fillStyle = '#eef0f2'; g.fillRect(x, y, 9, 3); g.fillStyle = '#80868e'; g.fillRect(x, y + 3, 9, 2); } }, { repeat: [3, 1] });

const M = {};
function mats(col, lime) { const k = col + lime; if (M[k]) return M[k];
  return (M[k] = {
    body: toon(col, { emissive: col, ei: lime ? 0.22 : 0.07 }), white: toon('#f6f4ee', { emissive: '#ffffff', ei: 0.12 }), chrome: toon('#e4e8ee', { emissive: '#7a8088', ei: 0.35 }),
    dark: toon('#1c1c20'), black: toon('#0e0e10'), tyre: toon('#ffffff', { map: treadTex() }), rim: toon('#f2f4f6', { emissive: '#8a9098', ei: 0.4 }),
    glass: toon('#30485e', { emissive: '#3a5a78', ei: 0.35 }), glassHi: toon('#bfe0f4', { emissive: '#bfe0f4', ei: 0.5, transparent: true, opacity: 0.35, depthWrite: false }),
    stripe: toon('#fffbe8', { emissive: '#ffffff', ei: 0.35 }), gold: toon('#e8b830', { emissive: '#e8b830', ei: 0.25 }), head: toon('#fffbe8', { emissive: '#fff4c8', ei: 1.2 }), amber: toon('#ffb020', { emissive: '#ff9a10', ei: 0.9 }),
    tail: toon('#ff2a1a', { emissive: '#ff1a10', ei: 0.7 }), shut: toon('#ffffff', { map: shutterTex() }), gauge: toon('#ffffff', { map: gaugeTex(), emissive: '#ffffff', ei: 0.08 }),
    diam: toon('#ffffff', { map: diamondTex() }), hose: toon('#ffffff', { map: hoseTex() }), chev: toon('#ffffff', { map: chevronTex() }), seam: toon('#4a0a0a'),
  }); }

function wheel(m, R = 0.58, dual = false) { const w = new THREE.Group(); const spin = new THREE.Group(); w.add(spin); const W = dual ? 0.62 : 0.42;
  const t = cyl(R, R, W, m.tyre, 32); t.rotation.z = Math.PI / 2; spin.add(t);
  for (const s of [-1, 1]) { const sw = mesh(new THREE.TorusGeometry(R - 0.06, 0.07, 8, 32), m.dark); sw.rotation.y = Math.PI / 2; sw.position.x = s * W / 2; spin.add(sw); }
  const face = W / 2 + 0.01; const rim = cyl(R * 0.58, R * 0.58, 0.04, m.rim, 28); rim.rotation.z = Math.PI / 2; rim.position.x = face; spin.add(rim);
  const dish = cyl(R * 0.44, R * 0.52, 0.06, m.chrome, 28); dish.rotation.z = Math.PI / 2; dish.position.x = face + 0.03; spin.add(dish);
  const hub = cyl(0.14, 0.2, 0.14, m.rim, 20); hub.rotation.z = -Math.PI / 2; hub.position.x = face + 0.1; spin.add(hub);
  for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; const n = cyl(0.03, 0.03, 0.06, m.dark, 6); n.rotation.z = Math.PI / 2; n.position.set(face + 0.07, Math.sin(a) * 0.27, Math.cos(a) * 0.27); spin.add(n); }
  for (let i = 0; i < 8; i++) { const a = (i + 0.5) / 8 * Math.PI * 2; const hole = box(0.02, 0.07, 0.07, m.dark); hole.position.set(face + 0.035, Math.sin(a) * R * 0.5, Math.cos(a) * R * 0.5); spin.add(hole); }
  return { w, spin, R }; }

export function makeTruck(col = '#c81e1e', lime = false) {
  const g = new THREE.Group(); const m = mats(col, lime); const W = 2.5, hw = W / 2;
  const add = (o, x, y, z, p = g) => { o.position.set(x, y, z); p.add(o); return o; };
  // chassis + underside
  add(box(1.6, 0.32, 8.4, m.black), 0, 0.72, 0.1); add(box(W - 0.06, 0.18, 8.0, m.dark), 0, 0.92, 0.1);
  // ---- cab (side profile, rounded roof, raked windshield) ----
  const cabPts = [[1.85, 0.95], [4.42, 0.95], [4.48, 1.15], [4.48, 2.05], [4.24, 3.02, [4.42, 2.5]], [3.92, 3.28, [4.16, 3.28]], [1.85, 3.28], [1.85, 0.95]];
  g.add(sideProfile(cabPts, W, m.body));
  const roof = sideProfile([[1.85, 2.98], [4.27, 2.98], [4.24, 3.02, [4.26, 3.0]], [3.92, 3.29, [4.16, 3.29]], [1.85, 3.29], [1.85, 2.98]], W + 0.02, m.white); g.add(roof);
  // windshield (two panes on the raked face) + centre pillar + wipers
  const rake = Math.atan2(4.44 - 4.22, 2.98 - 2.12); // lean back
  for (const s of [-1, 1]) { const ws = box(1.08, 0.86, 0.04, m.glass, false); ws.rotation.x = -rake; add(ws, s * 0.58, 2.55, 4.43); const hi = box(0.18, 0.7, 0.01, m.glassHi, false, false); hi.rotation.set(-rake, 0, 0.5); add(hi, s * 0.58 - 0.22, 2.58, 4.46);
    const wp = box(0.7, 0.03, 0.03, m.black); wp.rotation.z = s * 0.25; add(wp, s * 0.45, 2.17, 4.5); }
  const pil = box(0.1, 0.92, 0.06, m.body); pil.rotation.x = -rake; add(pil, 0, 2.55, 4.44);
  // header sign above the windshield
  const hdr = mesh(new THREE.PlaneGeometry(1.9, 0.22), toon('#ffffff', { map: textTex('FIRE DEPT', '#ffffff', null, 512, 64, 50), transparent: true }), false, false); hdr.rotation.x = -0.9; add(hdr, 0, 3.17, 4.16);
  // side windows, door seams, handles, decals, mirrors
  for (const s of [-1, 1]) { const x = s * (hw + 0.012);
    const fw = sideProfile([[3.0, 2.15], [4.1, 2.15], [3.95, 2.98], [3.0, 2.98], [3.0, 2.15]], 0.03, m.glass); add(fw, x, 0, 0); const rw = box(0.03, 0.8, 0.82, m.glass, false); add(rw, x, 2.57, 2.4);
    const hi = box(0.012, 0.6, 0.12, m.glassHi, false, false); hi.rotation.x = 0.5; add(hi, x + s * 0.02, 2.6, 3.4);
    for (const z of [1.92, 2.88, 2.92]) add(box(0.015, 2.0, 0.03, m.seam, false), x, 2.0, z); add(box(0.015, 0.03, 0.95, m.seam, false), x, 1.02, 3.38);
    for (const z of [2.75, 3.85]) add(box(0.05, 0.05, 0.26, m.chrome), x + s * 0.02, 2.0, z);
    const emb = mesh(new THREE.PlaneGeometry(0.72, 0.72), toon('#ffffff', { map: crossTex(), transparent: true }), false, false); emb.rotation.y = s * Math.PI / 2; add(emb, x + s * 0.005, 1.6, 3.45);
    const eng = mesh(new THREE.PlaneGeometry(0.9, 0.22), toon('#ffffff', { map: textTex('ENGINE 1', '#e8b830', null, 512, 128, 92), transparent: true }), false, false); eng.rotation.y = s * Math.PI / 2; add(eng, x + s * 0.005, 1.6, 2.42);
    // grab rails + steps
    for (const z of [1.98, 4.15]) { const r = cyl(0.03, 0.03, 1.1, m.chrome, 8); add(r, x + s * 0.06, 2.1, z); for (const y of [1.6, 2.6]) add(box(0.08, 0.03, 0.03, m.chrome), x + s * 0.03, y, z); }
    for (const [y, d] of [[0.5, 0.32], [0.88, 0.2]]) { const st = box(0.36, 0.05, 1.9, m.diam); add(st, s * (hw - 0.08 + d * 0.5), y, 3.0); }
    // west-coast mirror
    const arm = box(0.4, 0.04, 0.04, m.chrome); add(arm, s * (hw + 0.2), 2.6, 4.05); const mh = box(0.1, 0.55, 0.28, m.black); add(mh, s * (hw + 0.42), 2.55, 4.05); add(box(0.02, 0.48, 0.22, m.chrome), s * (hw + 0.42) + s * -0.055, 2.55, 4.05);
    add(box(0.04, 0.04, 0.4, m.chrome), s * (hw + 0.36), 2.3, 3.9).rotation.x = 0.6;
    // reflective stripe w/ gold pinstripes, full length
    add(box(0.02, 0.2, 8.3, m.stripe, false), s * (hw + 0.01), 1.24, 0.15); for (const y of [1.13, 1.35]) add(box(0.02, 0.025, 8.3, m.gold, false), s * (hw + 0.015), y, 0.15);
    // turn signal on cab corner
    add(box(0.04, 0.1, 0.2, m.amber), x, 1.42, 4.35);
  }
  // ---- front: grille, bumper, lights ----
  add(box(1.5, 0.82, 0.06, m.chrome), 0, 1.55, 4.5); add(box(1.36, 0.7, 0.04, m.black), 0, 1.55, 4.52);
  for (let i = 0; i < 7; i++) add(box(1.34, 0.035, 0.05, m.chrome), 0, 1.25 + i * 0.1, 4.54);
  const fe = mesh(new THREE.PlaneGeometry(0.44, 0.44), toon('#ffffff', { map: crossTex(), transparent: true }), false, false); add(fe, 0, 1.55, 4.58);
  for (const s of [-1, 1]) { add(box(0.52, 0.4, 0.06, m.chrome), s * 0.98, 1.58, 4.5); for (const dx of [-0.12, 0.12]) { add(box(0.2, 0.16, 0.04, m.head), s * 0.98 + dx, 1.64, 4.54); } add(box(0.44, 0.08, 0.04, m.amber), s * 0.98, 1.43, 4.54); }
  const bump = box(2.7, 0.36, 0.42, m.chrome); add(bump, 0, 0.82, 4.62); for (const s of [-1, 1]) { const end = cyl(0.18, 0.18, 0.42, m.chrome, 16); end.rotation.x = Math.PI / 2; add(end, s * 1.35, 0.82, 4.62); }
  add(box(1.5, 0.12, 0.38, m.black), 0, 1.06, 4.6); for (let i = 0; i < 4; i++) add(box(0.02, 0.1, 0.36, m.dark), -0.6 + i * 0.4, 1.08, 4.6); // hose tray
  for (const s of [-1, 1]) { const sp = cyl(0.17, 0.17, 0.06, m.black, 20); sp.rotation.x = Math.PI / 2; add(sp, s * 0.55, 0.82, 4.85); const sg = cyl(0.12, 0.12, 0.02, m.chrome, 20); sg.rotation.x = Math.PI / 2; add(sg, s * 0.55, 0.82, 4.89);
    const horn = cyl(0.1, 0.04, 0.5, m.chrome, 14); horn.rotation.x = Math.PI / 2; add(horn, s * 1.0, 0.82, 4.95); }
  const lights = [];
  for (const s of [-1, 1]) { const L = box(0.22, 0.12, 0.04, toon('#ff2020', { emissive: '#ff1010', ei: 0.4 })); add(L, s * 0.98, 1.96, 4.48); lights.push(L); }
  // ---- roof lightbar ----
  const bar = new THREE.Group(); bar.position.set(0, 3.3, 3.75); g.add(bar); add(box(2.3, 0.08, 0.42, m.black), 0, 0.04, 0, bar);
  for (let i = 0; i < 8; i++) { const red = i % 2 === 0; const L = box(0.26, 0.2, 0.36, toon(red ? '#ff2020' : '#ffffff', { emissive: red ? '#ff1010' : '#ffffff', ei: 0.4 })); add(L, -0.98 + i * 0.28, 0.18, 0, bar); lights.push(L); }
  for (const s of [-1, 1]) add(box(0.1, 0.24, 0.4, m.chrome), s * 1.14, 0.17, 0, bar);
  // ---- pump panel between cab and body ----
  for (const s of [-1, 1]) { const pp = mesh(new THREE.PlaneGeometry(0.9, 1.5), m.gauge, false, false); pp.rotation.y = s * Math.PI / 2; add(pp, s * (hw + 0.01), 2.1, 1.38); add(box(0.06, 1.6, 0.05, m.chrome), s * hw, 2.1, 0.9); add(box(0.06, 1.6, 0.05, m.chrome), s * hw, 2.1, 1.86);
    for (const z of [1.15, 1.6]) { const ou = cyl(0.11, 0.11, 0.16, m.chrome, 16); ou.rotation.z = Math.PI / 2; add(ou, s * (hw + 0.08), 1.15, z); const cap = cyl(0.12, 0.12, 0.05, m.gold, 6); cap.rotation.z = Math.PI / 2; add(cap, s * (hw + 0.17), 1.15, z); } }
  // ---- rear body with roll-up compartments ----
  const rb = box(W, 2.18, 5.0, m.body); add(rb, 0, 2.04, -1.62);
  add(box(W + 0.02, 0.1, 5.0, m.white), 0, 3.15, -1.62);
  for (const s of [-1, 1]) { const x = s * (hw + 0.012);
    for (const [z, L] of [[-0.05, 1.6], [-1.85, 1.6], [-3.45, 1.2]]) { const sh = box(0.02, 1.5, L - 0.16, m.shut, false); add(sh, x, 2.2, z);
      for (const zz of [z - L / 2 + 0.05, z + L / 2 - 0.05]) add(box(0.05, 1.62, 0.06, m.chrome), x, 2.2, zz); add(box(0.05, 0.06, L, m.chrome), x, 2.98, z); add(box(0.05, 0.06, L, m.chrome), x, 1.42, z); }
    add(box(0.03, 0.08, 5.0, m.gold, false), s * (hw + 0.013), 3.06, -1.62);
    const sn = mesh(new THREE.PlaneGeometry(2.4, 0.2), toon('#ffffff', { map: textTex('FIRE  RESCUE', col, '#fffbe8', 1024, 86, 70, 'fr'), emissive: '#ffffff', ei: 0.2 }), false, false); sn.rotation.y = s * Math.PI / 2; add(sn, s * (hw + 0.025), 1.24, -1.62);
    // fender wells over wheels
    for (const z of [2.95, -1.75]) { const fw = mesh(new THREE.TorusGeometry(0.72, 0.06, 8, 24, Math.PI), m.black); fw.rotation.y = Math.PI / 2; fw.scale.set(1, 1, 1); add(fw, x + s * 0.02, 0.62, z); }
    add(box(0.04, 0.44, 0.32, m.black), s * (hw - 0.2), 0.42, -3.0); // mud flap
  }
  // ---- top: ladder on rack, hose bed ----
  const ldr = new THREE.Group(); ldr.position.set(0.3, 3.45, -0.8); g.add(ldr);
  for (const x of [-0.42, 0.42]) { add(box(0.07, 0.14, 7.6, m.chrome), x, 0, 0, ldr); add(box(0.03, 0.03, 7.6, m.rim), x, 0.09, 0, ldr); }
  for (let i = 0; i < 22; i++) { const r = cyl(0.025, 0.025, 0.84, m.chrome, 8); r.rotation.z = Math.PI / 2; add(r, 0, 0.02, -3.7 + i * 0.35, ldr); }
  for (const z of [2.6, -0.6, -3.4]) for (const x of [-0.42, 0.42]) add(box(0.06, 0.32, 0.06, m.dark), x + 0.3, 3.24, z - 0.8);
  add(box(1.1, 0.34, 3.0, m.hose), -0.55, 3.24, -2.5); add(box(0.05, 0.4, 3.0, m.chrome), -1.12, 3.26, -2.5);
  // ---- rear ----
  add(box(W, 0.6, 0.02, m.chev, false), 0, 1.4, -4.13); add(box(W, 0.16, 0.6, m.diam), 0, 0.72, -4.35);
  for (const s of [-1, 1]) { add(box(0.24, 0.5, 0.04, m.tail), s * 1.0, 2.0, -4.13); add(box(0.24, 0.16, 0.04, m.amber), s * 1.0, 2.36, -4.13); const L = box(0.26, 0.2, 0.06, toon('#ff2020', { emissive: '#ff1010', ei: 0.4 })); add(L, s * 1.0, 3.0, -4.13); lights.push(L);
    add(cyl(0.025, 0.025, 1.4, m.chrome, 8), s * 0.55, 2.2, -4.18); }
  // ---- wheels: single front axle, tandem rear with duals ----
  const wheels = []; for (const [z, dual] of [[2.95, false], [-1.2, true], [-2.35, true]]) for (const s of [-1, 1]) { const wh = wheel(m, 0.58, dual); wh.w.position.set(s * (dual ? 0.98 : 1.06), 0.58, z); if (s < 0) wh.w.rotation.y = Math.PI; g.add(wh.w); wheels.push(wh); }
  g.userData = { lights, twheels: wheels }; return g;
}
export function flashTruck(t, f, on = 1) { t.userData.lights.forEach((L, i) => { const k = ((Math.floor(f / 4) + (i % 2)) % 2) * on; L.material.emissiveIntensity = 0.3 + k * 2.2; }); }
// roll the wheels for a distance travelled (forward = +z local)
export function rollTruck(t, dist) { t.userData.twheels.forEach(({ w, spin, R }) => { spin.rotation.x = (w.rotation.y ? -1 : 1) * dist / R; }); }
