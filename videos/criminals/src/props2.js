import * as THREE from 'three';
import { toon, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';
const GOLD = () => toon('#f0bd3a', { emissive: '#6a4300', ei: 0.35 });

// gallery: a walkway ring round the neck, railing, and a fire basket hanging in the opening
export function makeGallery() {
  const g = new THREE.Group(); g.position.y = 3.6;
  const deck = mesh(new THREE.RingGeometry(1.75, 3.3, 40, 1), toon('#a8743f', { side: THREE.DoubleSide })); deck.rotation.x = -Math.PI / 2; g.add(deck);
  const edge = mesh(new THREE.CylinderGeometry(3.3, 3.3, 0.25, 40, 1, true), toon('#c3312f', { side: THREE.DoubleSide })); edge.position.y = -0.12; g.add(edge);
  for (const [rr, h] of [[3.25, 1.05], [1.8, 0.0]]) if (h) { const rail = mesh(new THREE.TorusGeometry(rr, 0.05, 6, 48), GOLD()); rail.rotation.x = Math.PI / 2; rail.position.y = h; g.add(rail); }
  for (let i = 0; i < 20; i++) { const a = i / 20 * Math.PI * 2; const p = mesh(new THREE.CylinderGeometry(0.035, 0.035, 1.05, 5), toon('#6e4524')); p.position.set(Math.cos(a) * 3.25, 0.52, Math.sin(a) * 3.25); g.add(p); }
  // fire basket in the opening, hanging on chains
  const basket = mesh(new THREE.CylinderGeometry(0.75, 0.5, 0.6, 12, 1, true), toon('#3a3a42', { side: THREE.DoubleSide })); basket.position.y = 0.55; g.add(basket);
  const fl = new THREE.Group(); fl.position.y = 0.7; g.add(fl);
  for (const [s, c, y] of [[1.0, '#ff7a1a', 0], [0.62, '#ffd23a', 0.15]]) { const f = mesh(new THREE.ConeGeometry(0.55 * s, 1.5 * s, 10), toon(c, { emissive: c, ei: 1.4 }), false, false); f.position.y = 0.6 * s + y; fl.add(f); }
  for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2 + 0.4; const ch = mesh(new THREE.CylinderGeometry(0.025, 0.025, 1.4, 4), toon('#2b2a30')); ch.position.set(Math.cos(a) * 1.15, 1.15, Math.sin(a) * 1.15); ch.rotation.z = Math.cos(a) * 0.4; ch.rotation.x = -Math.sin(a) * 0.4; g.add(ch); }
  for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 + 0.514; const top = new THREE.Vector3(Math.cos(a) * 1.6, 1.6, Math.sin(a) * 1.6), bot = new THREE.Vector3(Math.cos(a) * 3.25, 1.05, Math.sin(a) * 3.25);
    const r = mesh(new THREE.CylinderGeometry(0.025, 0.025, top.distanceTo(bot), 4), toon('#cfb27a'), true, false); r.position.copy(top).add(bot).multiplyScalar(0.5); r.lookAt(top); r.rotateX(Math.PI / 2); g.add(r); }
  const light = new THREE.PointLight('#ff9a3a', 3, 9, 2); light.position.y = 1.2; g.add(light);
  g.userData = { flame: fl, light };
  return g;
}
export function makeFork() { const g = new THREE.Group(); const h = mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.6, 6), toon('#8a5a2b')); g.add(h);
  for (const x of [-0.08, 0, 0.08]) { const t = mesh(new THREE.CylinderGeometry(0.015, 0.012, 0.35, 5), toon('#6c7280')); t.position.set(x, 0.95, 0); g.add(t); }
  const bar = mesh(new THREE.BoxGeometry(0.2, 0.03, 0.03), toon('#6c7280')); bar.position.y = 0.79; g.add(bar);
  const hay = mesh(new THREE.SphereGeometry(0.2, 8, 6), toon('#f2cd4b')); hay.position.y = 1.0; hay.scale.set(1.3, 0.8, 1); g.add(hay); g.userData.hay = hay; return g; }
export function makeBucket() { const g = new THREE.Group(); const b = mesh(new THREE.CylinderGeometry(0.22, 0.17, 0.32, 14, 1, true), toon('#8a5a2b', { side: THREE.DoubleSide })); g.add(b);
  const w = mesh(new THREE.CircleGeometry(0.2, 14), toon('#4aa8ff', { emissive: '#1a6cff', ei: 0.3 })); w.rotation.x = -Math.PI / 2; w.position.y = 0.1; g.add(w);
  const hd = mesh(new THREE.TorusGeometry(0.22, 0.015, 5, 16, Math.PI), toon('#2b2a30')); hd.position.y = 0.16; g.add(hd); return g; }
export function makeSpongePole() { const g = new THREE.Group(); const p = mesh(new THREE.CylinderGeometry(0.025, 0.025, 2.2, 6), toon('#8a5a2b')); p.position.y = 1.1; g.add(p);
  const s = mesh(new THREE.BoxGeometry(0.28, 0.2, 0.2), toon('#f5d84a')); s.position.y = 2.25; g.add(s); g.userData.sponge = s; return g; }
// burn holes: dark rings with glowing edges + a little flame, laid on the envelope surface
export function makeBurns(n = 5) {
  const g = new THREE.Group(); const r = rng(5);
  for (let i = 0; i < n; i++) {
    const b = new THREE.Group();
    const hole = mesh(new THREE.CircleGeometry(0.35, 16), toon('#1a1014'), false, false); b.add(hole);
    const ring = mesh(new THREE.RingGeometry(0.33, 0.45, 16), toon('#ff7a1a', { emissive: '#ff5a00', ei: 1.3, side: THREE.DoubleSide }), false, false); ring.position.z = 0.01; b.add(ring);
    const fl = mesh(new THREE.ConeGeometry(0.16, 0.5, 8), toon('#ffb02a', { emissive: '#ff7a00', ei: 1.3 }), false, false); fl.position.set(0, 0.3, 0.12); b.add(fl); b.userData = { fl, ring };
    g.add(b);
  }
  return g;
}
// place burn i on the envelope (lathe) surface: angle a around, height y (local to envelope), radius r
export function placeBurn(b, env, a, y, rad) { const p = new THREE.Vector3(Math.cos(a) * rad, y, Math.sin(a) * rad); b.position.copy(p).add(env.position); env.parent.updateMatrixWorld(true); b.lookAt(env.parent.localToWorld(new THREE.Vector3(Math.cos(a) * 99, env.position.y + y, Math.sin(a) * 99))); }

// Paris: rooftops on a grid, the river with bridges, a cathedral, parks
export const PARIS = new THREE.Vector3(0, 0, -5000);
export function makeParis() {
  const g = new THREE.Group(); g.position.copy(PARIS); const r = rng(31);
  const streetT = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#cdb994'; c.fillRect(0, 0, w, h); for (let i = 0; i < 1800; i++) { const l = 0.9 + r() * 0.18; c.fillStyle = `rgb(${205 * l | 0},${185 * l | 0},${148 * l | 0})`; c.fillRect(r() * w, r() * h, 6, 4); } }, { repeat: [120, 120] });
  const ground = mesh(new THREE.PlaneGeometry(3000, 3000), toon('#ffffff', { map: streetT }), false, true); ground.rotation.x = -Math.PI / 2; g.add(ground);
  // countryside beyond the city + distant hazy hills
  const fields = mesh(new THREE.RingGeometry(620, 3000, 64), toon('#7cb85a'), false, true); fields.rotation.x = -Math.PI / 2; fields.position.y = 0.05; g.add(fields);
  for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2, d = 1250 + r() * 300; const h = mesh(new THREE.SphereGeometry(160 + r() * 120, 16, 8), toon(i % 2 ? '#7aa7c9' : '#86b3c8'), false, false); h.position.set(Math.cos(a) * d, -40, Math.sin(a) * d); h.scale.y = 0.35 + r() * 0.2; g.add(h); }
  const riverZ = x => Math.sin(x / 90) * 40;
  // river ribbon
  const pts = []; for (let x = -1200; x <= 1200; x += 20) pts.push(new THREE.Vector3(x, 0.15, riverZ(x)));
  const shape = new THREE.BufferGeometry(); const pos = [], idx = [];
  pts.forEach((p, i) => { pos.push(p.x, p.y, p.z - 22, p.x, p.y, p.z + 22); if (i) { const k = i * 2; idx.push(k - 2, k, k - 1, k - 1, k, k + 1); } });
  shape.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); shape.setIndex(idx); shape.computeVertexNormals();
  const river = mesh(shape, toon('#2f7fd6', { emissive: '#103a80', ei: 0.25, side: THREE.DoubleSide }), false, true); g.add(river);
  const quayM = toon('#e9dfc8'), leafM = [toon('#3f9440'), toon('#2f7d35'), toon('#57a843')];
  for (const side of [-1, 1]) {
    const qp = [], qi = []; pts.forEach((p, i) => { qp.push(p.x, 1.2, p.z + side * 22, p.x, 1.2, p.z + side * 27); if (i) { const k = i * 2; qi.push(k - 2, k, k - 1, k - 1, k, k + 1); } });
    const qg = new THREE.BufferGeometry(); qg.setAttribute('position', new THREE.Float32BufferAttribute(qp, 3)); qg.setIndex(qi); qg.computeVertexNormals();
    g.add(mesh(qg, toon('#e9dfc8', { side: THREE.DoubleSide }), false, true));
    for (let x = -1180; x <= 1180; x += 16) { const t = mesh(new THREE.SphereGeometry(4.2, 8, 6), leafM[(x / 16 | 0) & 1 ? 0 : 1]); t.position.set(x, 6.5, riverZ(x) + side * 30); t.scale.y = 1.15; g.add(t); }
  }
  for (const x of [-300, -120, 60, 240, 420]) { const b = mesh(new THREE.BoxGeometry(10, 2, 52), toon('#e8dcc0')); b.position.set(x, 1.2, riverZ(x)); g.add(b); }
  // houses
  const N = 2200; const wallG = new THREE.BoxGeometry(1, 1, 1); wallG.translate(0, 0.5, 0);
  const roofG = new THREE.CylinderGeometry(0.0, 0.75, 0.6, 4, 1); roofG.rotateY(Math.PI / 4); roofG.translate(0, 0.3, 0);
  const facade = canvasTex(128, 128, (c, w, h) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, w, h); c.fillStyle = '#e3d6bc'; c.fillRect(0, 0, w, 10); c.fillRect(0, 62, w, 6);
    for (const y of [18, 72]) for (const x of [14, 50, 86]) { c.fillStyle = '#2e3f66'; c.fillRect(x, y, 26, 34); c.fillStyle = '#7f97c4'; c.fillRect(x + 3, y + 3, 9, 28); c.fillStyle = '#3f6e4a'; c.fillRect(x - 5, y, 5, 34); c.fillRect(x + 26, y, 5, 34); } });
  const walls = new THREE.InstancedMesh(wallG, toon('#ffffff', { map: facade }), N), roofs = new THREE.InstancedMesh(roofG, toon('#ffffff'), N);
  const chim = new THREE.InstancedMesh(new THREE.BoxGeometry(1.4, 3, 1.4), toon('#b5523c'), N); let nc = 0;
  const M = new THREE.Matrix4(), M2 = new THREE.Matrix4(), Q = new THREE.Quaternion(), WALL = ['#efe2c4', '#f4ead6', '#e8d4ae', '#f0dcc8'], ROOF = ['#3f4a70', '#4a5578', '#b35a3c', '#37415f'];
  let k = 0;
  for (let gx = -40; gx < 40 && k < N; gx++) for (let gz = -40; gz < 40 && k < N; gz++) {
    if (gx % 5 === 0 || gz % 5 === 0) continue; // streets
    const x = gx * 14 + (r() - 0.5) * 3, z = gz * 14 + (r() - 0.5) * 3;
    if (Math.abs(z - riverZ(x)) < 34) continue; if (Math.hypot(x, z) > 560 && r() < 0.6) continue;
    if (Math.hypot(x - 150, z + 160) < 60) continue; // park
    const w = 11.2 + r() * 2.2, d = 11.2 + r() * 2.2, h = 9 + r() * 10;
    M.compose(new THREE.Vector3(x, 0, z), Q, new THREE.Vector3(w, h, d)); walls.setMatrixAt(k, M); walls.setColorAt(k, new THREE.Color(WALL[k % 4]));
    M2.compose(new THREE.Vector3(x, h, z), Q, new THREE.Vector3(w, 6 + r() * 3, d)); roofs.setMatrixAt(k, M2); roofs.setColorAt(k, new THREE.Color(ROOF[(k * 7) % 4]));
    if (k % 2 === 0) { M2.compose(new THREE.Vector3(x + w * 0.25, h + 3.5, z), Q, new THREE.Vector3(1, 1, 1)); chim.setMatrixAt(nc++, M2); } k++;
  }
  walls.count = roofs.count = k; chim.count = nc; for (const m of [walls, roofs, chim]) { m.castShadow = m.receiveShadow = true; g.add(m); }
  // park trees
  for (let i = 0; i < 60; i++) { const t = mesh(new THREE.SphereGeometry(4 + r() * 2, 8, 6), toon(i % 2 ? '#3f9440' : '#2f7d35')); t.position.set(150 + (r() - 0.5) * 100, 5, -160 + (r() - 0.5) * 100); g.add(t); }
  // a cathedral on an island
  const cz = riverZ(-200); const isle = mesh(new THREE.BoxGeometry(70, 1.2, 18), toon('#d9c7a2')); isle.position.set(-200, 0.5, cz); g.add(isle);
  const nave = mesh(new THREE.BoxGeometry(40, 22, 12), toon('#e6dcc6')); nave.position.set(-195, 11, cz); g.add(nave);
  for (const dz of [-4, 4]) { const tw = mesh(new THREE.BoxGeometry(8, 40, 7), toon('#e6dcc6')); tw.position.set(-218, 20, cz + dz); g.add(tw); }
  const roof = mesh(new THREE.CylinderGeometry(0, 8.5, 9, 4, 1), toon('#3f4a70')); roof.rotation.y = Math.PI / 4; roof.scale.set(2.6, 1, 0.75); roof.position.set(-195, 26.5, cz); g.add(roof);
  g.userData.riverZ = riverZ;
  return g;
}
