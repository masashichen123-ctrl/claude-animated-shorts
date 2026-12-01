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
export function makeStink(n = 18, seed = 3) { const g = new THREE.Group(); const r = rng(seed);
  const m = [toon('#c9d86a', { emissive: '#6b7a10', ei: 0.35 }), toon('#a9c95a', { emissive: '#4f6a10', ei: 0.35 })];
  for (let i = 0; i < n; i++) { const b = mesh(new THREE.SphereGeometry(1, 10, 8), m[i % 2], false, false); b.userData = { ph: r(), x: r() - 0.5, z: r() - 0.5, s: 0.5 + r() * 0.6 }; g.add(b); } return g; }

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
  const fieldT = canvasTex(1024, 1024, (c, w, h) => { const cols = ['#7cb85a', '#9cc865', '#d9c46a', '#6aa84f', '#b8cf6a', '#e2c873'];
    for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { c.fillStyle = cols[(x * 3 + y * 5) % 6]; c.fillRect(x * 128, y * 128, 128, 128);
      c.strokeStyle = 'rgba(0,0,0,0.08)'; c.lineWidth = 3; for (let k = 8; k < 128; k += 14) { c.beginPath(); c.moveTo(x * 128, y * 128 + k); c.lineTo(x * 128 + 128, y * 128 + k); c.stroke(); } } }, { repeat: [6, 6] });
  const ground = mesh(new THREE.PlaneGeometry(3000, 3000), toon('#ffffff', { map: fieldT }), false, true); ground.rotation.x = -Math.PI / 2; g.add(ground);
  const near = mesh(new THREE.CircleGeometry(30, 40), toon('#83bf5c'), false, true); near.rotation.x = -Math.PI / 2; near.position.y = 0.03; g.add(near);
  const path = mesh(new THREE.PlaneGeometry(4, 300), toon('#d8c08e'), false, true); path.rotation.x = -Math.PI / 2; path.rotation.z = 0.4; path.position.set(-6, 0.05, 0); g.add(path);
  const wallM = toon('#f3e6c8'), roofM = [toon('#b35a3c'), toon('#8a5a2b'), toon('#c9a04a')], doorM = toon('#6e4524'), winM = toon('#2e3f66');
  const cottage = (x, z, ry, s = 1) => { const c = new THREE.Group(); c.position.set(x, 0, z); c.rotation.y = ry; c.scale.setScalar(s);
    const w = mesh(new THREE.BoxGeometry(5, 3.2, 4), wallM); w.position.y = 1.6; c.add(w);
    const rs = new THREE.Shape(); rs.moveTo(-2.4, 0); rs.lineTo(2.4, 0); rs.lineTo(0, 2.4); rs.closePath();
    const rf = mesh(new THREE.ExtrudeGeometry(rs, { depth: 5.4, bevelEnabled: false }), roofM[(Math.abs(x | 0)) % 3]); rf.rotation.y = Math.PI / 2; rf.position.set(-2.7, 3.2, 0); c.add(rf);
    const d = mesh(new THREE.BoxGeometry(0.9, 1.7, 0.1), doorM); d.position.set(0, 0.85, 2.02); c.add(d);
    for (const wx of [-1.6, 1.6]) { const wi = mesh(new THREE.BoxGeometry(0.8, 0.8, 0.1), winM); wi.position.set(wx, 1.9, 2.02); c.add(wi); }
    const ch = mesh(new THREE.BoxGeometry(0.6, 1.6, 0.6), toon('#9a5040')); ch.position.set(1.4, 4.4, -0.8); c.add(ch); g.add(c); };
  [[-26, -22, 0.3], [-15, -30, 0], [10, -32, -0.2], [24, -24, -0.5], [-34, -8, 0.9], [34, -6, -0.9], [-22, 24, 2.8], [28, 26, 3.4]].forEach(([x, z, ry], i) => cottage(x, z, ry, 0.9 + (i % 3) * 0.1));
  // church
  const ch = new THREE.Group(); ch.position.set(0, 0, -48); g.add(ch);
  const nave = mesh(new THREE.BoxGeometry(8, 6, 14), wallM); nave.position.y = 3; ch.add(nave);
  const tw = mesh(new THREE.BoxGeometry(3.4, 11, 3.4), wallM); tw.position.set(0, 5.5, 7.5); ch.add(tw);
  const sp = mesh(new THREE.ConeGeometry(2.6, 6, 4), toon('#3f4a70')); sp.rotation.y = Math.PI / 4; sp.position.set(0, 14, 7.5); ch.add(sp);
  const nr = mesh(new THREE.CylinderGeometry(0, 5.8, 3.5, 4), toon('#3f4a70')); nr.rotation.y = Math.PI / 4; nr.scale.set(1, 1, 1.75); nr.position.y = 7.75; ch.add(nr);
  // haystacks, fences, trees, distant hills
  for (let i = 0; i < 14; i++) { const a = r() * Math.PI * 2, d = 14 + r() * 40; const h = mesh(new THREE.ConeGeometry(1.6, 2.6, 10), toon('#f2cd4b')); h.position.set(Math.cos(a) * d, 1.3, Math.sin(a) * d + 10); g.add(h);
    const hb = mesh(new THREE.CylinderGeometry(1.6, 1.6, 1.2, 10), toon('#e8c043')); hb.position.set(h.position.x, 0.6, h.position.z); g.add(hb); }
  for (let i = 0; i < 26; i++) { const p = mesh(new THREE.CylinderGeometry(0.08, 0.08, 1.1, 5), doorM); p.position.set(-30 + i * 2.4, 0.55, 14); g.add(p); }
  const rail = mesh(new THREE.BoxGeometry(62, 0.12, 0.08), doorM); rail.position.set(0, 0.85, 14); g.add(rail);
  const leaf = [toon('#3f9440'), toon('#2f7d35'), toon('#57a843')];
  for (let i = 0; i < 120; i++) { const a = r() * Math.PI * 2, d = 45 + r() * 220; const s = 3 + r() * 3; const t = mesh(new THREE.SphereGeometry(s, 10, 8), leaf[i % 3]); t.position.set(Math.cos(a) * d, s * 1.2, Math.sin(a) * d); t.scale.y = 1.15; g.add(t);
    const tr = mesh(new THREE.CylinderGeometry(0.3, 0.4, s, 6), doorM); tr.position.set(t.position.x, s * 0.5, t.position.z); g.add(tr); }
  for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2, d = 900 + r() * 250; const h = mesh(new THREE.SphereGeometry(150 + r() * 100, 16, 8), toon(i % 2 ? '#7aa7c9' : '#86b3c8'), false, false); h.position.set(Math.cos(a) * d, -40, Math.sin(a) * d); h.scale.y = 0.35 + r() * 0.2; g.add(h); }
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
