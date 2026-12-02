import * as THREE from 'three';
import { toon, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';
import { makeFace } from './actors.js';

export const VILLAGE = new THREE.Vector3(6000, 0, 0);

// Charles' hydrogen balloon: a striped silk sphere with a little valve neck; deflate 0..1 sags it
export function makeSilkBalloon() {
  const g = new THREE.Group();
  const tex = canvasTex(1024, 512, (c, w, h) => { for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? '#f2c14e' : '#d63a2f'; c.fillRect(i * w / 16, 0, w / 16 + 1, h); }
    c.fillStyle = 'rgba(0,0,0,0.12)'; for (let i = 0; i < 16; i++) c.fillRect(i * w / 16, 0, 3, h); });
  const geo = new THREE.SphereGeometry(2, 48, 32); const base = geo.attributes.position.array.slice();
  const body = mesh(geo, toon('#ffffff', { map: tex })); body.position.y = 2.15; g.add(body);
  const neck = mesh(new THREE.CylinderGeometry(0.18, 0.28, 0.45, 12), toon('#8a5a2b')); neck.position.y = 0.05; g.add(neck);
  const holes = new THREE.Group(); g.add(holes);
  for (let i = 0; i < 7; i++) { const hgrp = new THREE.Group(); const d = mesh(new THREE.CircleGeometry(0.13, 12), toon('#1a1014'), false, false); hgrp.add(d); holes.add(hgrp); hgrp.visible = false; }
  g.userData = { body, base, holes };
  g.userData.deflate = (d, f = 0) => {
    const pos = geo.attributes.position, A = pos.array;
    for (let i = 0; i < A.length; i += 3) { const x = base[i], y = base[i + 1], z = base[i + 2];
      const wr = d * 0.22 * Math.sin(x * 4.1 + z * 3.3 + y * 2.0) * Math.sin(Math.atan2(z, x) * 7);
      const sy = y < 0 ? 1 - d * 0.5 : 1 - d * 0.82; const sx = 1 + d * 0.35;
      A[i] = x * sx * (1 + wr); A[i + 1] = y * sy - d * 0.2 + wr * 0.6; A[i + 2] = z * sx * (1 + wr); }
    pos.needsUpdate = true; geo.computeVertexNormals();
    body.position.y = 2.15 - d * 1.55;
  };
  // place hole k on the surface at spherical angles (around a, up e)
  g.userData.hole = (k, a, e, on) => { const h = holes.children[k]; h.visible = on; if (!on) return; const r = 2.02;
    const local = new THREE.Vector3(Math.cos(e) * Math.cos(a) * r * (1 + 0.35 * g.userData.d), Math.sin(e) * r, Math.cos(e) * Math.sin(a) * r * (1 + 0.35 * g.userData.d));
    h.position.copy(local).add(body.position); h.lookAt(g.localToWorld(local.clone().multiplyScalar(3).add(body.position))); };
  g.userData.d = 0;
  return g;
}

// stink / gas puffs (green-yellow) and hiss jets
export function makeStink(n = 18, seed = 3, white = false) { const g = new THREE.Group(); const r = rng(seed);
  const m = white ? [toon('#f4f6ee', { emissive: '#9aa0a0', ei: 0.35, transparent: true, opacity: 0.55, depthWrite: false })]
    : [toon('#cfdc7c', { emissive: '#7a8a20', ei: 0.4, transparent: true, opacity: 0.55, depthWrite: false }), toon('#b9d070', { emissive: '#5f7a18', ei: 0.4, transparent: true, opacity: 0.5, depthWrite: false })];
  g.userData.noInk = true;
  for (let i = 0; i < n; i++) { const b = mesh(new THREE.SphereGeometry(1, 14, 10), m[i % m.length], false, false); b.userData = { ph: r(), x: r() - 0.5, z: r() - 0.5, s: 0.5 + r() * 0.6 }; b.renderOrder = 5; g.add(b); } return g; }
// a puffy cloud cluster for placing on a flight path
export function makeCloudCluster(seed = 1, n = 6, size = 1) { const g = new THREE.Group(); const r = rng(seed); const cm = toon('#ffffff', { emissive: '#dfe9ff', ei: 0.45 });
  for (let i = 0; i < n; i++) { const s = (5 + r() * 6) * size; const b = mesh(new THREE.SphereGeometry(s, 14, 10), cm, false, false); b.position.set((i - n / 2) * 6 * size, (i > 0 && i < n - 1 ? 3 * size : 0) + r() * 2 * size, r() * 4 * size); b.scale.y = 0.7; g.add(b); } return g; }

// toon horse: bean body, long neck, face, mane, tail, four legs with a trot
export function makeHorse() {
  const g = new THREE.Group(); const coat = toon('#9a5f34'), dark = toon('#3a2618');
  const body = mesh(new THREE.CapsuleGeometry(0.55, 1.3, 6, 14), coat); body.rotation.z = Math.PI / 2; body.position.y = 1.45; g.add(body);
  const neck = mesh(new THREE.CapsuleGeometry(0.28, 0.75, 6, 10), coat); neck.position.set(0.95, 2.0, 0); neck.rotation.z = -0.6; g.add(neck);
  const head = new THREE.Group(); head.position.set(1.35, 2.5, 0); g.add(head);
  const skull = mesh(new THREE.SphereGeometry(0.36, 16, 12), coat); skull.scale.set(1.0, 0.9, 0.85); head.add(skull);
  const snout = mesh(new THREE.SphereGeometry(0.3, 14, 10), toon('#c9a07a')); snout.position.set(0.35, -0.12, 0); snout.scale.set(1.2, 0.8, 0.85); head.add(snout);
  for (const sz of [-1, 1]) { const e = mesh(new THREE.ConeGeometry(0.08, 0.25, 6), coat); e.position.set(-0.08, 0.36, sz * 0.15); head.add(e); }
  const face = makeFace(0.34, { eyeGap: 0.45, eyeY: 0.15 }); face.rotation.y = Math.PI / 2; face.position.set(0.3, 0.05, 0); face.userData.smile.visible = false; head.add(face);
  for (let i = 0; i < 5; i++) { const m = mesh(new THREE.SphereGeometry(0.13, 8, 6), dark); m.position.set(0.55 + i * 0.16, 1.75 + i * 0.16, 0); g.add(m); }
  const tail = mesh(new THREE.ConeGeometry(0.16, 0.9, 8), dark); tail.position.set(-1.35, 1.25, 0); tail.rotation.z = -0.5; g.add(tail);
  const legs = [];
  for (const [x, z] of [[0.75, 0.3], [0.75, -0.3], [-0.75, 0.3], [-0.75, -0.3]]) { const l = new THREE.Group(); l.position.set(x, 1.2, z); const c = mesh(new THREE.CylinderGeometry(0.11, 0.09, 1.15, 8), coat); c.position.y = -0.58; l.add(c);
    const hoof = mesh(new THREE.CylinderGeometry(0.12, 0.13, 0.12, 8), dark); hoof.position.y = -1.14; l.add(hoof); g.add(l); legs.push(l); }
  g.userData = { legs, head, face, tail };
  g.userData.pose = (f, trot = 0, st = {}) => { legs.forEach((l, i) => l.rotation.z = Math.sin(f * 0.5 + (i === 0 || i === 3 ? 0 : Math.PI)) * 0.45 * trot);
    body.position.y = 1.45 + Math.abs(Math.sin(f * 0.5)) * 0.06 * trot; tail.rotation.z = -0.5 + Math.sin(f * 0.3) * 0.15;
    face.userData.set({ blink: st.blink ?? 0, mouth: 'none', look: st.look || [0, 0], eyeScale: st.eyeScale ?? 1 }); head.rotation.z = st.nod ?? 0; };
  return g;
}

// village: patchwork fields, cottages, haystacks, a church, fences, trees, notice board
export function makeVillage() {
  const g = new THREE.Group(); g.position.copy(VILLAGE); const r = rng(55);
  // ---- painted ground: patchwork fields with furrows and hedgerows
  const fieldT = canvasTex(2048, 2048, (c, w, h) => { const cols = ['#86bf5e', '#a6cc6a', '#dcc66c', '#73b052', '#bdd36e', '#e4ca78', '#9fc25f'];
    const cell = 256;
    for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { const col = cols[(x * 3 + y * 5 + (x * y) % 3) % 7]; c.fillStyle = col; c.fillRect(x * cell, y * cell, cell, cell);
      const vert = (x + y) % 2; c.strokeStyle = 'rgba(60,40,10,0.10)'; c.lineWidth = 4;
      for (let k = 6; k < cell; k += 12) { c.beginPath(); if (vert) { c.moveTo(x * cell + k, y * cell); c.lineTo(x * cell + k, y * cell + cell); } else { c.moveTo(x * cell, y * cell + k); c.lineTo(x * cell + cell, y * cell + k); } c.stroke(); }
      for (let k = 0; k < 120; k++) { c.fillStyle = `rgba(255,255,255,${0.04 + r() * 0.05})`; c.fillRect(x * cell + r() * cell, y * cell + r() * cell, 6, 3); } }
    c.strokeStyle = '#3f7f34'; c.lineWidth = 14; for (let i = 0; i <= 8; i++) { c.beginPath(); c.moveTo(i * cell, 0); c.lineTo(i * cell, h); c.stroke(); c.beginPath(); c.moveTo(0, i * cell); c.lineTo(w, i * cell); c.stroke(); } }, { repeat: [5, 5] });
  const ground = mesh(new THREE.PlaneGeometry(3000, 3000), toon('#ffffff', { map: fieldT }), false, true); ground.rotation.x = -Math.PI / 2; g.add(ground);
  const grassT = canvasTex(1024, 1024, (c, w, h) => { c.fillStyle = '#7cba55'; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 40; i++) { const gr = c.createRadialGradient(r() * w, r() * h, 0, r() * w, r() * h, 80 + r() * 120); }
    for (let i = 0; i < 60; i++) { c.fillStyle = r() < 0.5 ? 'rgba(70,130,45,0.18)' : 'rgba(170,210,100,0.16)'; c.beginPath(); c.ellipse(r() * w, r() * h, 60 + r() * 120, 40 + r() * 80, r() * 3, 0, 7); c.fill(); }
    for (let i = 0; i < 9000; i++) { const x = r() * w, y = r() * h, l = 6 + r() * 10; c.strokeStyle = ['#5e9e3e', '#8fcb5e', '#6fae48', '#a2d46a'][i % 4]; c.lineWidth = 2; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (r() - 0.5) * 5, y - l); c.stroke(); }
    for (let i = 0; i < 260; i++) { c.fillStyle = ['#ffffff', '#f6d743', '#f19bc1', '#c9a2f0'][i % 4]; c.beginPath(); c.arc(r() * w, r() * h, 3 + r() * 2, 0, 7); c.fill(); } }, { repeat: [7, 7] });
  const near = mesh(new THREE.CircleGeometry(70, 48), toon('#ffffff', { map: grassT }), false, true); near.rotation.x = -Math.PI / 2; near.position.y = 0.03; g.add(near);
  const pathT = canvasTex(256, 1024, (c, w, h) => { c.fillStyle = '#d6bd8a'; c.fillRect(0, 0, w, h); for (let i = 0; i < 1600; i++) { c.fillStyle = r() < 0.5 ? 'rgba(150,110,60,0.25)' : 'rgba(255,240,200,0.3)'; c.fillRect(r() * w, r() * h, 3 + r() * 6, 3 + r() * 4); }
    c.fillStyle = 'rgba(90,150,60,0.9)'; for (let y = 0; y < h; y += 6) { c.fillRect(0, y, 10 + r() * 14, 6); c.fillRect(w - 10 - r() * 14, y, 24, 6); } c.fillStyle = 'rgba(120,90,50,0.25)'; c.fillRect(w * 0.3, 0, 14, h); c.fillRect(w * 0.62, 0, 14, h); }, { repeat: [1, 30] });
  const path = mesh(new THREE.PlaneGeometry(4.5, 300), toon('#ffffff', { map: pathT }), false, true); path.rotation.x = -Math.PI / 2; path.rotation.z = 0.4; path.position.set(-6, 0.06, 0); g.add(path);
  // ---- 3D grass tufts and wildflowers (instanced) near the action
  { const tuftG = new THREE.ConeGeometry(0.07, 0.26, 4); tuftG.translate(0, 0.13, 0); const N = 2600; const tufts = new THREE.InstancedMesh(tuftG, toon('#ffffff'), N);
    const flG = new THREE.SphereGeometry(0.07, 6, 4); flG.translate(0, 0.16, 0); const NF = 900; const fls = new THREE.InstancedMesh(flG, toon('#ffffff', { emissive: '#222222', ei: 0.2 }), NF);
    const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(); let k = 0, kf = 0; const TC = ['#5e9e3e', '#78b84c', '#4f8f35', '#8cc65a'], FC = ['#ffffff', '#f6d743', '#f19bc1', '#b993ee', '#ff7a5a'];
    while (k < N) { const a = r() * Math.PI * 2, d = 6 + Math.pow(r(), 0.8) * 55; const x = Math.cos(a) * d, z = Math.sin(a) * d; if (Math.abs((x + 6) * Math.cos(0.4) - z * Math.sin(0.4)) < 3) continue;
      E.set((r() - 0.5) * 0.5, r() * 6, (r() - 0.5) * 0.5); Q.setFromEuler(E); const s = 0.6 + r() * 0.9; M.compose(new THREE.Vector3(x, 0, z), Q, new THREE.Vector3(s, s * (0.8 + r() * 0.6), s)); tufts.setMatrixAt(k, M); tufts.setColorAt(k, new THREE.Color(TC[k % 4])); k++; }
    while (kf < NF) { const a = r() * Math.PI * 2, d = 5 + Math.pow(r(), 0.8) * 50; const x = Math.cos(a) * d, z = Math.sin(a) * d;
      M.compose(new THREE.Vector3(x, 0, z), Q.identity(), new THREE.Vector3(1, 1, 1)); fls.setMatrixAt(kf, M); fls.setColorAt(kf, new THREE.Color(FC[kf % 5])); kf++; }
    tufts.receiveShadow = true; tufts.userData.noInk = true; fls.userData.noInk = true; g.add(tufts, fls); }
  // ---- cottages: plaster and half-timbered, with doors, shutters, chimneys
  const plain = canvasTex(256, 192, (c, w, h) => { c.fillStyle = '#f3e6c8'; c.fillRect(0, 0, w, h); for (let i = 0; i < 300; i++) { c.fillStyle = `rgba(150,120,80,${0.05 + r() * 0.06})`; c.fillRect(r() * w, r() * h, 4 + r() * 8, 3); } c.fillStyle = '#c9b48c'; c.fillRect(0, h - 18, w, 18); });
  const timber = canvasTex(256, 192, (c, w, h) => { c.fillStyle = '#f6ecd4'; c.fillRect(0, 0, w, h); c.fillStyle = '#5a3a22';
    for (let x = 0; x <= w; x += 64) c.fillRect(x - 5, 0, 10, h); c.fillRect(0, 0, w, 10); c.fillRect(0, h / 2 - 5, w, 10); c.fillRect(0, h - 10, w, 10);
    c.lineWidth = 9; c.strokeStyle = '#5a3a22'; for (let x = 0; x < w; x += 128) { c.beginPath(); c.moveTo(x, h / 2); c.lineTo(x + 64, 0); c.moveTo(x + 64, 0); c.lineTo(x + 128, h / 2); c.stroke(); } });
  const roofT = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 16) for (let x = (y / 16) % 2 ? 0 : 12; x < w; x += 24) { c.fillStyle = `rgba(0,0,0,${0.18 + r() * 0.12})`; c.fillRect(x, y + 11, 22, 5); c.fillStyle = `rgba(255,255,255,${0.05 + r() * 0.08})`; c.fillRect(x + 2, y + 2, 18, 3); } }, { repeat: [2, 2] });
  const wallMs = [toon('#ffffff', { map: plain }), toon('#ffffff', { map: timber })];
  const roofMs = ['#b35a3c', '#8a5a2b', '#c98a3a', '#7a4a36', '#b8643f'].map(col => toon(col, { map: roofT }));
  const doorM = toon('#6e4524'), winM = toon('#2e3f66'), shutM = [toon('#3f6e4a'), toon('#3f5f8f'), toon('#9a3a2f')];
  const gableM = toon('#ffffff', { map: plain }), frameM = toon('#f4efe0'), ridgeM = toon('#4a2f22');
  const cottage = (x, z, ry, s = 1, k = 0) => { const c = new THREE.Group(); c.position.set(x, 0, z); c.rotation.y = ry; c.scale.setScalar(s);
    const W = 5, D = 4, Hh = 3.2, R = 2.1, ov = 0.4;
    const w = mesh(new THREE.BoxGeometry(W, Hh, D), wallMs[k % 2]); w.position.y = Hh / 2; c.add(w);
    // wall-coloured gable ends
    const gs = new THREE.Shape(); gs.moveTo(-D / 2, 0); gs.lineTo(D / 2, 0); gs.lineTo(0, R); gs.closePath();
    const gab = mesh(new THREE.ExtrudeGeometry(gs, { depth: W - 0.02, bevelEnabled: false }), gableM); gab.rotation.y = Math.PI / 2; gab.position.set(-(W - 0.02) / 2, Hh, 0); c.add(gab);
    // two roof slabs with overhang, meeting at a ridge
    const ang = Math.atan2(R, D / 2), run = D / 2 + ov, len = run / Math.cos(ang) + 0.1;
    for (const sd of [-1, 1]) { const sl = mesh(new THREE.BoxGeometry(W + 2 * ov, 0.2, len), roofMs[k % 5]); sl.rotation.x = sd * ang; sl.position.set(0, Hh + R - (run / 2) * Math.tan(ang) + 0.1, sd * run / 2); c.add(sl); }
    const ridge = mesh(new THREE.BoxGeometry(W + 2 * ov + 0.1, 0.22, 0.32), ridgeM); ridge.position.y = Hh + R + 0.16; c.add(ridge);
    // door with frame and knob
    const df = mesh(new THREE.BoxGeometry(1.15, 1.95, 0.1), frameM); df.position.set(0.4, 0.97, D / 2 + 0.02); c.add(df);
    const d = mesh(new THREE.BoxGeometry(0.9, 1.75, 0.12), doorM); d.position.set(0.4, 0.88, D / 2 + 0.05); c.add(d);
    const kn = mesh(new THREE.SphereGeometry(0.06, 6, 4), toon('#f0bd3a')); kn.position.set(0.72, 0.9, D / 2 + 0.13); c.add(kn);
    for (const wx of [-1.5, 1.8]) { const fr = mesh(new THREE.BoxGeometry(0.95, 1.0, 0.08), frameM); fr.position.set(wx, 2.0, D / 2 + 0.02); c.add(fr);
      const wi = mesh(new THREE.BoxGeometry(0.75, 0.8, 0.1), winM); wi.position.set(wx, 2.0, D / 2 + 0.04); c.add(wi);
      const cv = mesh(new THREE.BoxGeometry(0.06, 0.8, 0.12), frameM); cv.position.set(wx, 2.0, D / 2 + 0.06); c.add(cv); const chz = mesh(new THREE.BoxGeometry(0.75, 0.06, 0.12), frameM); chz.position.set(wx, 2.0, D / 2 + 0.06); c.add(chz);
      for (const sx of [-0.6, 0.6]) { const sh = mesh(new THREE.BoxGeometry(0.32, 0.9, 0.06), shutM[k % 3]); sh.position.set(wx + sx, 2.0, D / 2 + 0.05); c.add(sh); }
      const box = mesh(new THREE.BoxGeometry(0.85, 0.18, 0.25), doorM); box.position.set(wx, 1.45, D / 2 + 0.15); c.add(box);
      for (let q = 0; q < 3; q++) { const fl = mesh(new THREE.SphereGeometry(0.09, 6, 4), toon(['#e8394a', '#f6d743', '#f19bc1'][q])); fl.position.set(wx - 0.25 + q * 0.25, 1.6, D / 2 + 0.18); c.add(fl); } }
    const ch = mesh(new THREE.BoxGeometry(0.6, 1.8, 0.6), toon('#9a5040')); ch.position.set(1.5, Hh + R - 0.2, -0.9); c.add(ch);
    const cap = mesh(new THREE.BoxGeometry(0.75, 0.15, 0.75), toon('#6e3a30')); cap.position.set(1.5, Hh + R + 0.75, -0.9); c.add(cap);
    const step = mesh(new THREE.BoxGeometry(1.3, 0.15, 0.6), toon('#c9b48c')); step.position.set(0.4, 0.08, D / 2 + 0.3); c.add(step); g.add(c); };
  [[-26, -22, 0.3], [-15, -30, 0], [10, -32, -0.2], [24, -24, -0.5], [-34, -8, 0.9], [34, -6, -0.9], [-22, 24, 2.8], [28, 26, 3.4], [-40, -30, 0.6], [40, -32, -0.6], [-8, -36, 0.1], [18, -42, -0.1], [-30, 36, 2.6], [40, 18, -1.9], [-44, 12, 1.4]]
    .forEach(([x, z, ry], i) => cottage(x, z, ry, 0.9 + (i % 3) * 0.12, i));
  // well + low stone walls
  { const well = new THREE.Group(); well.position.set(9, 0, -14); g.add(well); const stoneT = canvasTex(256, 128, (c, w, h) => { c.fillStyle = '#b9b2a4'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 22) for (let x = (y / 22) % 2 ? 0 : 20; x < w; x += 40) { c.fillStyle = `rgb(${170 + r() * 40 | 0},${165 + r() * 35 | 0},${150 + r() * 30 | 0})`; c.fillRect(x + 2, y + 2, 36, 18); } });
    const ring = mesh(new THREE.CylinderGeometry(1.1, 1.15, 1.0, 16, 1, true), toon('#ffffff', { map: stoneT, side: THREE.DoubleSide })); ring.position.y = 0.5; well.add(ring);
    const water = mesh(new THREE.CircleGeometry(1.05, 16), toon('#2f6fb0')); water.rotation.x = -Math.PI / 2; water.position.y = 0.6; well.add(water);
    for (const x of [-1, 1]) { const p = mesh(new THREE.CylinderGeometry(0.07, 0.07, 2.2, 6), doorM); p.position.set(x, 1.1, 0); well.add(p); }
    const rf = mesh(new THREE.ConeGeometry(1.5, 0.9, 4), toon('#8a5a2b')); rf.rotation.y = Math.PI / 4; rf.position.y = 2.5; well.add(rf);
    const wallM = toon('#ffffff', { map: stoneT });
    for (const [x, z, len, ry] of [[-20, -14, 14, 0.1], [22, -12, 12, -0.15], [-30, 16, 10, 0.5]]) { const wl = mesh(new THREE.BoxGeometry(len, 0.9, 0.7), wallM); wl.position.set(x, 0.45, z); wl.rotation.y = ry; g.add(wl); } }
  // church
  const ch = new THREE.Group(); ch.position.set(0, 0, -48); g.add(ch);
  const churchW = toon('#ffffff', { map: plain });
  const nave = mesh(new THREE.BoxGeometry(8, 6, 14), churchW); nave.position.y = 3; ch.add(nave);
  const tw = mesh(new THREE.BoxGeometry(3.4, 11, 3.4), churchW); tw.position.set(0, 5.5, 7.5); ch.add(tw);
  const sp = mesh(new THREE.ConeGeometry(2.6, 6, 4), toon('#3f4a70', { map: roofT })); sp.rotation.y = Math.PI / 4; sp.position.set(0, 14, 7.5); ch.add(sp);
  const nr = mesh(new THREE.CylinderGeometry(0, 5.8, 3.5, 4), toon('#3f4a70', { map: roofT })); nr.rotation.y = Math.PI / 4; nr.scale.set(1, 1, 1.75); nr.position.y = 7.75; ch.add(nr);
  const clock = mesh(new THREE.CircleGeometry(0.8, 20), toon('#f4efe0')); clock.position.set(0, 8.5, 9.22); ch.add(clock);
  const cross = mesh(new THREE.BoxGeometry(0.15, 1.2, 0.15), toon('#f0bd3a', { emissive: '#6a4300', ei: 0.3 })); cross.position.set(0, 17.5, 7.5); ch.add(cross);
  for (const z of [-4, 0, 4]) { const wi = mesh(new THREE.BoxGeometry(0.1, 2, 1), winM); wi.position.set(4.02, 3.4, z); ch.add(wi); }
  // haystacks (with straw texture), fences
  const strawT = canvasTex(256, 128, (c, w, h) => { c.fillStyle = '#efc94a'; c.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { c.strokeStyle = r() < 0.5 ? '#d9a930' : '#fbe27a'; c.lineWidth = 2; const x = r() * w, y = r() * h; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (r() - 0.5) * 6, y + 10); c.stroke(); } });
  const strawM = toon('#ffffff', { map: strawT });
  for (let i = 0; i < 16; i++) { const a = r() * Math.PI * 2, d = 16 + r() * 40; const hx = Math.cos(a) * d, hz = Math.sin(a) * d + 10; if (hz > 12 && hz < 48 && Math.abs(hx) < 34) continue; const h = mesh(new THREE.ConeGeometry(1.6, 2.6, 12), strawM); h.position.set(hx, 2.4, hz); g.add(h);
    const hb = mesh(new THREE.CylinderGeometry(1.6, 1.7, 1.2, 12), strawM); hb.position.set(h.position.x, 0.6, h.position.z); g.add(hb); }
  for (let i = 0; i < 26; i++) { const p = mesh(new THREE.CylinderGeometry(0.08, 0.08, 1.1, 5), doorM); p.position.set(-30 + i * 2.4, 0.55, 14); g.add(p); }
  for (const y of [0.85, 0.45]) { const rail = mesh(new THREE.BoxGeometry(62, 0.1, 0.07), doorM); rail.position.set(0, y, 14); g.add(rail); }
  // trees: layered canopies, bushes, poplar rows, distant tree line and hills
  const leaf = [toon('#3f9440'), toon('#2f7d35'), toon('#57a843'), toon('#68b54e')], bark = toon('#6b4426');
  const tree = (x, z, s) => { const t = new THREE.Group(); t.position.set(x, 0, z); const tr = mesh(new THREE.CylinderGeometry(0.25 * s / 3, 0.4 * s / 3, s * 1.2, 7), bark); tr.position.y = s * 0.6; t.add(tr);
    for (let k = 0; k < 4; k++) { const b = mesh(new THREE.SphereGeometry(s * (0.55 + r() * 0.25), 12, 9), leaf[(k + (x | 0)) & 3]); b.position.set((r() - 0.5) * s * 0.8, s * (1.25 + r() * 0.55), (r() - 0.5) * s * 0.8); t.add(b); } g.add(t); };
  for (let i = 0; i < 110; i++) { const a = r() * Math.PI * 2, d = 46 + r() * 200; tree(Math.cos(a) * d, Math.sin(a) * d, 2.4 + r() * 2.2); }
  for (let i = 0; i < 60; i++) { const a = r() * Math.PI * 2, d = 12 + r() * 40; if (d < 20 && Math.abs(a) < 1) continue; const b = mesh(new THREE.SphereGeometry(0.6 + r() * 0.8, 10, 8), leaf[i & 3]); b.position.set(Math.cos(a) * d, 0.35, Math.sin(a) * d); b.scale.y = 0.7; g.add(b); }
  for (const [x0, z0, dx, dz, n] of [[-120, -80, 9, 0, 24], [60, 90, 0, 9, 18], [-150, 60, 8, 3, 16]]) for (let i = 0; i < n; i++) { const p = mesh(new THREE.ConeGeometry(1.4, 9, 8), leaf[i & 1]); p.position.set(x0 + dx * i, 5, z0 + dz * i); g.add(p); const tr = mesh(new THREE.CylinderGeometry(0.15, 0.2, 1.4, 5), bark); tr.position.set(x0 + dx * i, 0.7, z0 + dz * i); g.add(tr); }
  for (let i = 0; i < 160; i++) { const a = i / 160 * Math.PI * 2 + r() * 0.03, d = 520 + r() * 90; const t = mesh(new THREE.SphereGeometry(14 + r() * 10, 8, 6), toon(i % 2 ? '#5f9a66' : '#6aa375'), false, false); t.position.set(Math.cos(a) * d, 6, Math.sin(a) * d); t.scale.y = 0.8; g.add(t); }
  for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2, d = 900 + r() * 250; const h = mesh(new THREE.SphereGeometry(150 + r() * 100, 16, 8), toon(i % 2 ? '#7aa7c9' : '#86b3c8'), false, false); h.position.set(Math.cos(a) * d, -40, Math.sin(a) * d); h.scale.y = 0.35 + r() * 0.2; g.add(h); }
  // a few low clouds over the village
  { const cm = toon('#ffffff', { emissive: '#dfe9ff', ei: 0.45 }); for (let k = 0; k < 9; k++) { const cg = new THREE.Group(); const n = 4 + (k % 3); for (let i = 0; i < n; i++) { const s = 5 + r() * 6; const b = mesh(new THREE.SphereGeometry(s, 12, 8), cm, false, false); b.position.set((i - n / 2) * 6, (i > 0 && i < n - 1 ? 3 : 0) + r() * 2, r() * 4); b.scale.y = 0.7; cg.add(b); }
    const a = k / 9 * Math.PI * 2 + 0.3, d = 160 + r() * 160; cg.position.set(Math.cos(a) * d, 55 + r() * 50, Math.sin(a) * d); cg.lookAt(0, cg.position.y, 0); g.add(cg); } }
  // notice board with the printed warning
  const nb = new THREE.Group(); nb.position.set(-8, 0, 6); nb.rotation.y = 0.35; g.add(nb);
  for (const x of [-1.1, 1.1]) { const p = mesh(new THREE.CylinderGeometry(0.1, 0.1, 2.8, 6), doorM); p.position.set(x, 1.4, 0); nb.add(p); }
  const board = mesh(new THREE.BoxGeometry(2.6, 1.8, 0.12), toon('#8a5a2b')); board.position.y = 2.0; nb.add(board);
  const poster = mesh(new THREE.PlaneGeometry(1.5, 1.6), toon('#ffffff', { map: canvasTex(384, 410, (c, w, h) => {
    c.fillStyle = '#f4ead2'; c.fillRect(0, 0, w, h); c.strokeStyle = '#3a2a20'; c.lineWidth = 6; c.strokeRect(10, 10, w - 20, h - 20);
    c.fillStyle = '#2a1e18'; c.textAlign = 'center'; c.font = 'bold 34px Georgia, serif'; c.fillText('AVERTISSEMENT', w / 2, 66); c.font = 'bold 26px Georgia, serif'; c.fillText('AU PEUPLE', w / 2, 100);
    c.fillStyle = '#d63a2f'; c.beginPath(); c.arc(w / 2, 205, 62, 0, Math.PI * 2); c.fill(); c.fillStyle = '#f2c14e'; for (let i = 0; i < 4; i++) c.fillRect(w / 2 - 50 + i * 28, 150, 12, 110);
    c.strokeStyle = '#2a1e18'; c.lineWidth = 5; c.beginPath(); c.arc(w / 2, 205, 62, 0, Math.PI * 2); c.stroke();
    c.strokeStyle = '#c0261f'; c.lineWidth = 14; c.beginPath(); c.moveTo(w / 2 - 105, 240); c.lineTo(w / 2 + 105, 170); c.stroke(); // pitchfork crossed out
    c.fillStyle = '#2a1e18'; c.font = '20px Georgia, serif'; for (let i = 0; i < 4; i++) c.fillRect(60, 300 + i * 22, w - 120 - (i % 2) * 40, 6); }) }), false, false);
  poster.position.set(0, 2.0, 0.07); nb.add(poster);
  g.userData.board = nb;
  return g;
}

// gas barrels for the launch (iron + acid), with bubbling fumes
export function makeBarrels() { const g = new THREE.Group(); const w = toon('#8a5a2b'), band = toon('#3a3a42');
  for (const [x, z] of [[-2.6, 0.5], [-3.4, -0.9], [-1.9, -1.6]]) { const b = mesh(new THREE.CylinderGeometry(0.6, 0.6, 1.3, 14), w); b.position.set(x, 0.65, z); g.add(b);
    for (const y of [0.2, 1.1]) { const r = mesh(new THREE.TorusGeometry(0.61, 0.035, 5, 18), band); r.rotation.x = Math.PI / 2; r.position.set(x, y, z); g.add(r); } }
  const hose = mesh(new THREE.TorusGeometry(1.25, 0.06, 6, 20, Math.PI * 0.8), toon('#3a3a42')); hose.position.set(-1.3, 0.9, -0.2); hose.rotation.set(0, 0.3, 0.2); g.add(hose);
  return g; }
