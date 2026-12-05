import * as THREE from 'three';
import { toon, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';
import { makeBalloon } from './actors.js';

export const FOREST = new THREE.Vector3(3000, 0, 0);
export const STUDIO = new THREE.Vector3(-3000, 0, 0);
const GOLD = () => toon('#f0bd3a', { emissive: '#6a4300', ei: 0.35 });

// ---------- royal dais (left of the stage, facing it) ----------
export function makeDais() {
  const g = new THREE.Group();
  const base = mesh(new THREE.BoxGeometry(6, 0.8, 4.4), toon('#b0263a')); base.position.y = 0.4; g.add(base);
  const step = mesh(new THREE.BoxGeometry(6.4, 0.3, 4.8), toon('#7d1a2c')); step.position.y = 0.15; g.add(step);
  const trim = mesh(new THREE.BoxGeometry(6.05, 0.12, 4.45), GOLD()); trim.position.y = 0.8; g.add(trim);
  for (const [x, z] of [[-2.8, -2], [2.8, -2], [-2.8, 2], [2.8, 2]]) { const p = mesh(new THREE.CylinderGeometry(0.11, 0.11, 4.2, 8), GOLD()); p.position.set(x, 2.9, z); g.add(p); }
  const roof = mesh(new THREE.BoxGeometry(6.2, 0.5, 4.6), toon('#2d4fb0')); roof.position.y = 5.1; g.add(roof);
  for (let i = 0; i < 26; i++) { const t = mesh(new THREE.ConeGeometry(0.13, 0.35, 6), GOLD()); const a = i / 26; const x = -3.1 + (i % 13) * 0.52; t.position.set(x, 4.7, i < 13 ? 2.3 : -2.3); t.rotation.x = Math.PI; g.add(t); }
  const crown = mesh(new THREE.SphereGeometry(0.5, 12, 8), GOLD()); crown.position.y = 5.7; g.add(crown);
  for (const x of [-1.1, 1.1]) { const th = mesh(new THREE.BoxGeometry(1.0, 1.9, 0.9), GOLD()); th.position.set(x, 1.75, -1.4); g.add(th); const cu = mesh(new THREE.BoxGeometry(0.8, 0.25, 0.8), toon('#b0263a')); cu.position.set(x, 1.0, -1.1); g.add(cu); }
  return g;
}

// ---------- forest clearing ----------
export function makeForest() {
  const g = new THREE.Group(); g.position.copy(FOREST); const r = rng(77);
  const grassT = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#4f9a36'; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 2400; i++) { const x = r() * w, y = r() * h; c.strokeStyle = r() < 0.5 ? '#3f8a2c' : '#6cb446'; c.lineWidth = 2; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (r() - 0.5) * 6, y - 9); c.stroke(); } }, { repeat: [50, 50] });
  const ground = mesh(new THREE.CircleGeometry(400, 48), toon('#ffffff', { map: grassT }), false, true); ground.rotation.x = -Math.PI / 2; g.add(ground);
  const leaf = [toon('#2f7d35'), toon('#3f9440'), toon('#256b33'), toon('#4ba04a')], bark = toon('#5e3b22');
  g.userData.trees = [];
  for (let i = 0; i < 260; i++) {
    const a = r() * Math.PI * 2, d = 16 + Math.pow(r(), 0.8) * 140; const x = Math.cos(a) * d, z = Math.sin(a) * d;
    const s = 5 + r() * 5; const t = new THREE.Group(); t.position.set(x, 0, z);
    const tr = mesh(new THREE.CylinderGeometry(0.35 * s / 6, 0.55 * s / 6, s * 1.1, 7), bark); tr.position.y = s * 0.55; t.add(tr);
    if (r() < 0.35) { for (let k = 0; k < 3; k++) { const c = mesh(new THREE.ConeGeometry(s * (0.7 - k * 0.17), s * 0.9, 9), leaf[2]); c.position.y = s * (1.0 + k * 0.5); t.add(c); } }
    else { for (let k = 0; k < 3; k++) { const c = mesh(new THREE.SphereGeometry(s * (0.55 + r() * 0.2), 12, 9), leaf[(i + k) % 4]); c.position.set((r() - 0.5) * s * 0.6, s * (1.3 + r() * 0.5), (r() - 0.5) * s * 0.6); t.add(c); } }
    g.add(t); g.userData.trees.push(t);
  }
  // bushes, flowers, a few rocks in the clearing edge
  for (let i = 0; i < 70; i++) { const a = r() * Math.PI * 2, d = 10 + r() * 10; const b = mesh(new THREE.SphereGeometry(0.6 + r() * 0.7, 10, 8), leaf[i % 4]); b.position.set(Math.cos(a) * d, 0.3, Math.sin(a) * d); b.scale.y = 0.7; g.add(b); }
  for (let i = 0; i < 90; i++) { const a = r() * Math.PI * 2, d = 3 + r() * 12; const fl = mesh(new THREE.SphereGeometry(0.09, 6, 5), toon(['#f2d13a', '#ffffff', '#e86aa0'][i % 3]), false, false); fl.position.set(Math.cos(a) * d, 0.1, Math.sin(a) * d); g.add(fl); }
  return g;
}

// ---------- diagram studio: navy backdrop, cut-open balloon, air particles, soup pot ----------
export function makeStudio() {
  const g = new THREE.Group(); g.position.copy(STUDIO);
  const back = new THREE.Mesh(new THREE.SphereGeometry(140, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false,
    vertexShader: `varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
    fragmentShader: `varying vec3 vP; void main(){ vec3 a = vec3(0.035,0.06,0.17), b = vec3(0.10,0.18,0.42); float t = smoothstep(-0.4, 0.9, vP.y); vec3 c = mix(a, b, t);
      float grid = step(0.985, fract(atan(vP.z, vP.x) * 18.0 / 3.14159)) + step(0.985, fract(vP.y * 14.0)); c += grid * 0.035; gl_FragColor = vec4(c, 1.0); }` }));
  back.userData.noInk = true; g.add(back);
  // the cut-open balloon (front half clipped away)
  const clip = new THREE.Plane(new THREE.Vector3(0, 0, -1), STUDIO.z + 0.0);
  const b = makeBalloon(); b.position.set(0, 2, 0); g.add(b);
  b.traverse(o => { if (o.isMesh) { o.material = o.material.clone(); o.material.clippingPlanes = [clip]; o.material.side = THREE.DoubleSide; } });
  const inner = mesh(b.userData.envelope.geometry, toon('#16306e', { side: THREE.BackSide }), false, true); inner.material.clippingPlanes = [clip];
  inner.position.copy(b.userData.envelope.position); inner.scale.setScalar(0.995); b.add(inner);
  const flame = new THREE.Group(); flame.position.set(0, 2.6, 0); b.add(flame);
  for (const [s, c, y] of [[1.0, '#ff7a1a', 0], [0.6, '#ffd23a', 0.2]]) { const f = mesh(new THREE.ConeGeometry(0.5 * s, 1.6 * s, 12), toon(c, { emissive: c, ei: 1.3 }), false, false); f.position.y = 0.8 * s + y; flame.add(f); }
  flame.visible = false;
  // air particles: hot (inside) and cool (outside)
  const r = rng(12);
  const hotN = 90, coolN = 520;
  const hot = new THREE.InstancedMesh(new THREE.SphereGeometry(0.3, 10, 8), toon('#ff8a2a', { emissive: '#ff6a00', ei: 0.9 }), hotN);
  const cool = new THREE.InstancedMesh(new THREE.SphereGeometry(0.2, 10, 8), toon('#7fc4ff', { emissive: '#2a6cff', ei: 0.35 }), coolN);
  const hotD = [], coolD = [];
  const prof = y => { const P = [[1.6, 0], [3.6, 2.6], [4.9, 5], [5.7, 7.6], [6.0, 10], [5.7, 12.2], [4.8, 14.2], [3.3, 15.8], [1.6, 16.8]]; for (let i = 1; i < P.length; i++) if (y <= P[i][1]) { const t = (y - P[i - 1][1]) / (P[i][1] - P[i - 1][1]); return P[i - 1][0] + (P[i][0] - P[i - 1][0]) * t; } return 0.5; };
  for (let i = 0; i < hotN; i++) { const y = 1.2 + r() * 14.5; const rr = prof(y) * 0.8 * Math.sqrt(r()); const a = Math.PI + r() * Math.PI; hotD.push({ p: new THREE.Vector3(Math.cos(a) * rr, y + 7.2, Math.sin(a) * rr), ph: r() * 9, v: new THREE.Vector3(r() - 0.5, r() - 0.5, r() - 0.5).normalize() }); }
  while (coolD.length < coolN) { const p = new THREE.Vector3((r() - 0.5) * 34, r() * 34 - 2, -r() * 14 + 2); const ry = p.y - 7.2; const inside = ry > -1 && ry < 17.5 && Math.hypot(p.x, p.z) < prof(Math.max(0, ry)) + 0.8; if (!inside) coolD.push({ p, ph: r() * 9 }); }
  g.add(hot, cool);
  g.userData = { balloon: b, flame, hot, cool, hotD, coolD, inner };
  // soup pot on a little stove, to the right in the studio
  const pot = new THREE.Group(); pot.position.set(30, 0, 0); g.add(pot);
  const stove = mesh(new THREE.BoxGeometry(5, 3, 4), toon('#2b2a33')); stove.position.y = 1.5; pot.add(stove);
  const door = mesh(new THREE.BoxGeometry(2, 1.2, 0.1), toon('#ff8a2a', { emissive: '#ff5a00', ei: 1.2 })); door.position.set(0, 1.3, 2.02); pot.add(door);
  const glass = mesh(new THREE.CylinderGeometry(1.9, 1.7, 3.2, 32, 1, true), toon('#cfeaff', { transparent: true, opacity: 0.28, depthWrite: false, side: THREE.DoubleSide }), false, false); glass.position.y = 4.6; pot.add(glass);
  const rim = mesh(new THREE.TorusGeometry(1.9, 0.08, 6, 32), toon('#6c7a8c')); rim.rotation.x = Math.PI / 2; rim.position.y = 6.2; pot.add(rim);
  const bottom = mesh(new THREE.CylinderGeometry(1.7, 1.7, 0.1, 32), toon('#6c7a8c')); bottom.position.y = 3.02; pot.add(bottom);
  const soup = mesh(new THREE.CylinderGeometry(1.82, 1.68, 2.5, 32), toon('#f09a2c', { transparent: true, opacity: 0.62, depthWrite: false }), false, false); soup.position.y = 4.3; pot.add(soup);
  const top = mesh(new THREE.CircleGeometry(1.82, 32), toon('#e9852a')); top.rotation.x = -Math.PI / 2; top.position.y = 5.56; pot.add(top);
  for (let i = 0; i < 14; i++) { const ch = mesh(new THREE.BoxGeometry(0.28, 0.28, 0.28), toon(i % 2 ? '#e35d2a' : '#6fb040')); ch.position.set((r() - 0.5) * 2.4, 5.5, (r() - 0.5) * 2.4); ch.rotation.set(r(), r(), r()); pot.add(ch); }
  const bubbles = []; for (let i = 0; i < 6; i++) { const bb = mesh(new THREE.SphereGeometry(0.3, 14, 10), toon('#fff3c4', { emissive: '#ffcc66', ei: 0.5 }), false, false); pot.add(bb); bubbles.push(bb); }
  g.userData.pot = pot; g.userData.bubbles = bubbles;
  return g;
}

// pose particles: heat 0..1 (hot ones speed up and spread), t in frames
export function poseParticles(st, f, heat = 1, rise = 0) {
  const { hot, cool, hotD, coolD } = st.userData; const M = new THREE.Matrix4(), P = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(1, 1, 1);
  hotD.forEach((d, i) => { const amp = 0.15 + heat * 0.9, sp = 0.05 + heat * 0.25;
    P.set(d.p.x + Math.sin(f * sp + d.ph) * amp * d.v.x * 2, d.p.y + Math.sin(f * sp * 1.3 + d.ph * 2) * amp + rise, d.p.z + Math.cos(f * sp * 0.9 + d.ph) * amp * 0.5);
    S.setScalar(0.6 + heat * 0.5); M.compose(P, Q, S); hot.setMatrixAt(i, M); });
  coolD.forEach((d, i) => { P.set(d.p.x + Math.sin(f * 0.04 + d.ph) * 0.12, d.p.y + Math.cos(f * 0.05 + d.ph) * 0.12, d.p.z); S.setScalar(1); M.compose(P, Q, S); cool.setMatrixAt(i, M); });
  hot.instanceMatrix.needsUpdate = cool.instanceMatrix.needsUpdate = true;
}

// ---------- small effect props ----------
export function makeStar(color = '#ffd84a') {
  const s = new THREE.Shape(); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, rr = i % 2 ? 0.45 : 1; const x = Math.cos(a) * rr, y = Math.sin(a) * rr; i ? s.lineTo(x, y) : s.moveTo(x, y); }
  const m = mesh(new THREE.ExtrudeGeometry(s, { depth: 0.05, bevelEnabled: false }), toon(color, { emissive: color, ei: 0.7 }), false, false); return m;
}
export function makeStraw() { const g = new THREE.Group(); const m = toon('#f2cd4b'); const b = mesh(new THREE.CylinderGeometry(0.22, 0.28, 0.9, 10), m); b.rotation.z = Math.PI / 2; g.add(b); const tie = mesh(new THREE.TorusGeometry(0.25, 0.04, 6, 12), toon('#b5402a')); tie.rotation.y = Math.PI / 2; g.add(tie); return g; }
export function makeWool() { const g = new THREE.Group(); const m = toon('#f6efdf'); for (let i = 0; i < 5; i++) { const b = mesh(new THREE.SphereGeometry(0.16, 10, 8), m); b.position.set((i - 2) * 0.12, Math.sin(i * 2) * 0.08, Math.cos(i * 3) * 0.08); g.add(b); } return g; }
export function makeFeathers(n = 8, col = '#c9542f') { const g = new THREE.Group(); const m = toon(col); for (let i = 0; i < n; i++) { const f = mesh(new THREE.SphereGeometry(1, 8, 6), m, false, false); f.scale.set(0.03, 0.09, 0.015); g.add(f); } return g; }
