import * as THREE from 'three';
import { toon, mesh, canvasTex } from './toon.js';
import { rng } from './util.js';

// ---------- sky ----------
export function makeSky() {
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { top: { value: new THREE.Color('#1667e0') }, mid: { value: new THREE.Color('#4f9bf2') }, hor: { value: new THREE.Color('#d6ebff') },
      sunDir: { value: new THREE.Vector3(0.5, 0.45, -0.7).normalize() }, sunCol: { value: new THREE.Color('#fff4d8') } },
    vertexShader: `varying vec3 vDir; void main(){ vDir = normalize(position); vec4 p = modelViewMatrix * vec4(position,1.0); gl_Position = projectionMatrix * p; }`,
    fragmentShader: `uniform vec3 top, mid, hor, sunDir, sunCol; varying vec3 vDir;
      void main(){ float h = clamp(vDir.y, -0.2, 1.0);
        vec3 c = mix(hor, mid, smoothstep(0.0, 0.22, h)); c = mix(c, top, smoothstep(0.22, 0.75, h));
        float s = max(dot(normalize(vDir), sunDir), 0.0); c += sunCol * (pow(s, 40.0) * 0.6 + pow(s, 6.0) * 0.12);
        gl_FragColor = vec4(c, 1.0); }`
  });
  const m = new THREE.Mesh(new THREE.SphereGeometry(1500, 32, 16), mat); m.userData.noInk = true; m.renderOrder = -10;
  return m;
}

// ---------- textures ----------
function cobbleTex() {
  return canvasTex(1024, 1024, (g, w, h) => {
    const r = rng(7); g.fillStyle = '#cdb48c'; g.fillRect(0, 0, w, h);
    const S = 64;
    for (let y = 0; y < h; y += S * 0.62) for (let x = -S; x < w + S; x += S) {
      const ox = (Math.floor(y / (S * 0.62)) % 2) * S * 0.5;
      const l = 0.88 + r() * 0.2; g.fillStyle = `rgb(${Math.round(214 * l)},${Math.round(190 * l)},${Math.round(150 * l)})`;
      g.beginPath(); g.roundRect(x + ox + 3, y + 3, S - 6, S * 0.62 - 6, 10); g.fill();
      g.fillStyle = 'rgba(255,255,255,0.18)'; g.fillRect(x + ox + 10, y + 7, S * 0.5, 4);
    }
  }, { repeat: [40, 40] });
}
function grassTex() {
  return canvasTex(512, 512, (g, w, h) => {
    const r = rng(3); g.fillStyle = '#5fae3e'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 2600; i++) { const x = r() * w, y = r() * h; g.strokeStyle = r() < 0.5 ? '#4e9a32' : '#7cc451'; g.lineWidth = 2; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * 6, y - 8 - r() * 8); g.stroke(); }
  }, { repeat: [60, 60] });
}
// brick-and-stone palace facade, gold-trimmed (Marble Court style), drawn once
function facadeTex(bays) {
  return canvasTex(bays * 128, 512, (g, w, h) => {
    const r = rng(11);
    g.fillStyle = '#b4523c'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 12) for (let x = (y / 12) % 2 ? 0 : 14; x < w; x += 28) { g.fillStyle = r() < 0.5 ? '#a8483a' : '#be5d44'; g.fillRect(x + 1, y + 1, 26, 10); }
    g.fillStyle = '#f1e2c0'; g.fillRect(0, 0, w, 26); g.fillRect(0, 236, w, 22); g.fillRect(0, h - 36, w, 36);
    for (let b = 0; b < bays; b++) {
      const x = b * 128;
      g.fillStyle = '#f1e2c0'; g.fillRect(x, 0, 12, h); // pilaster
      for (const [y0, wh] of [[60, 150], [290, 150]]) {
        g.fillStyle = '#f1e2c0'; g.fillRect(x + 32, y0 - 12, 64, wh + 20);
        g.fillStyle = '#26365c'; g.beginPath(); g.roundRect(x + 42, y0, 44, wh, [22, 22, 2, 2]); g.fill();
        g.fillStyle = '#5c7fb4'; g.fillRect(x + 46, y0 + 26, 14, wh - 34); // glass glint
        g.strokeStyle = '#f1e2c0'; g.lineWidth = 4; g.beginPath(); g.moveTo(x + 64, y0 + 10); g.lineTo(x + 64, y0 + wh); g.moveTo(x + 42, y0 + wh * 0.5); g.lineTo(x + 86, y0 + wh * 0.5); g.stroke();
        g.fillStyle = '#e8b93a'; g.fillRect(x + 30, y0 - 18, 68, 8);
      }
    }
  });
}

// ---------- palace ----------
function wing(len, height, depth, bays) {
  const grp = new THREE.Group();
  const tex = facadeTex(bays);
  const wall = toon('#ffffff', { map: tex });
  const plain = toon('#f1e2c0');
  const body = mesh(new THREE.BoxGeometry(len, height, depth), [plain, plain, plain, plain, wall, wall]);
  body.position.y = height / 2; grp.add(body);
  // mansard roof: a trapezoid prism
  const rs = new THREE.Shape(); const rh = height * 0.38;
  rs.moveTo(-depth / 2, 0); rs.lineTo(depth / 2, 0); rs.lineTo(depth * 0.3, rh * 0.7); rs.lineTo(0, rh); rs.lineTo(-depth * 0.3, rh * 0.7); rs.closePath();
  const roof = mesh(new THREE.ExtrudeGeometry(rs, { depth: len, bevelEnabled: false }), toon('#3e4a70'));
  roof.rotation.y = Math.PI / 2; roof.position.set(-len / 2, height, 0); grp.add(roof);
  const ridge = mesh(new THREE.BoxGeometry(len, 0.35, 0.35), toon('#efbf3c', { emissive: '#5a3a00', ei: 0.4 }));
  ridge.position.set(0, height + rh, 0); grp.add(ridge);
  // dormers + chimneys + gold roof urns
  for (let i = 0; i < bays; i++) {
    const x = -len / 2 + (i + 0.5) * (len / bays);
    const dm = mesh(new THREE.BoxGeometry(1.4, 1.8, 1.2), toon('#f1e2c0')); dm.position.set(x, height + rh * 0.42, depth * 0.36); grp.add(dm);
    const dw = mesh(new THREE.BoxGeometry(0.8, 1.1, 0.1), toon('#26365c')); dw.position.set(x, height + rh * 0.42, depth * 0.36 + 0.62); grp.add(dw);
    if (i % 2 === 0) { const u = mesh(new THREE.SphereGeometry(0.45, 12, 8), toon('#efbf3c', { emissive: '#5a3a00', ei: 0.4 })); u.position.set(x, height + 0.5, depth / 2 - 0.3); grp.add(u); }
    if (i % 3 === 1) { const c = mesh(new THREE.BoxGeometry(1.2, 3, 0.9), toon('#b4523c')); c.position.set(x, height + rh + 0.8, 0); grp.add(c); }
  }
  return grp;
}

export function makePalace() {
  const g = new THREE.Group();
  const main = wing(64, 16, 12, 20); main.position.set(0, 0, -62); g.add(main);
  const wl = wing(44, 15, 11, 14); wl.rotation.y = Math.PI / 2; wl.position.set(-37.5, 0, -34); g.add(wl);
  const wr = wing(44, 15, 11, 14); wr.rotation.y = -Math.PI / 2; wr.position.set(37.5, 0, -34); g.add(wr);
  // central gold clock pediment
  const ped = mesh(new THREE.CylinderGeometry(3.5, 3.5, 1.2, 3, 1), toon('#efbf3c', { emissive: '#5a3a00', ei: 0.35 }));
  ped.rotation.set(Math.PI / 2, 0, Math.PI / 2); ped.scale.set(1, 1, 0.6); ped.position.set(0, 17.6, -55.8); g.add(ped);
  return g;
}

export function makeGround() {
  const g = new THREE.Group();
  const court = mesh(new THREE.PlaneGeometry(2000, 2000), toon('#ffffff', { map: cobbleTex() }), false, true);
  court.rotation.x = -Math.PI / 2; g.add(court);
  const grass = mesh(new THREE.PlaneGeometry(3000, 3000), toon('#ffffff', { map: grassTex() }), false, true);
  grass.rotation.x = -Math.PI / 2; grass.position.y = -0.02; g.add(grass);
  court.geometry = new THREE.PlaneGeometry(130, 150); court.position.z = -25; court.material.map.repeat.set(5, 6);
  return g;
}

// rounded toon trees on the horizon + a ring of distant hills
export function makeScenery() {
  const g = new THREE.Group(); const r = rng(21);
  const leaf = [toon('#3f8f3a'), toon('#57a843'), toon('#2f7a3a')], trunk = toon('#6b4426');
  for (let i = 0; i < 140; i++) {
    const a = r() * Math.PI * 2, d = 95 + r() * 160;
    const x = Math.cos(a) * d, z = Math.sin(a) * d - 20;
    if (z < -50 && Math.abs(x) < 50) continue;
    const s = 3 + r() * 4;
    const t = mesh(new THREE.CylinderGeometry(0.4 * s / 4, 0.6 * s / 4, s * 0.8, 6), trunk); t.position.set(x, s * 0.4, z); g.add(t);
    const c = mesh(new THREE.SphereGeometry(s * 0.75, 10, 8), leaf[i % 3]); c.position.set(x, s * 1.25, z); c.scale.y = 1.15; g.add(c);
  }
  return g;
}

export function makeClouds() {
  const g = new THREE.Group(); const r = rng(5); const m = toon('#ffffff', { emissive: '#dfe9ff', ei: 0.45 });
  for (let c = 0; c < 14; c++) {
    const cg = new THREE.Group(); const n = 5 + Math.floor(r() * 4);
    for (let i = 0; i < n; i++) { const s = 8 + r() * 10; const b = mesh(new THREE.SphereGeometry(s, 14, 10), m, false, false); b.position.set((i - n / 2) * 9 + r() * 4, r() * 5 + (i > 0 && i < n - 1 ? 5 : 0), r() * 6); b.scale.y = 0.7; cg.add(b); }
    const a = (c / 14) * Math.PI * 2 + r() * 0.3, d = 380 + r() * 300;
    cg.position.set(Math.cos(a) * d, 90 + r() * 140, Math.sin(a) * d); cg.lookAt(0, cg.position.y, 0);
    g.add(cg);
  }
  return g;
}

// ---------- crowd: instanced bean people with round white heads and hats ----------
const COATS = ['#c0392b', '#2e5fa8', '#e2a12b', '#3f8c4a', '#7d3c98', '#d35d8f', '#1f7a8c', '#e67e22', '#8e5a3b', '#f2f2f2'];
export function makeCrowd(spots, seed = 9) {
  const r = rng(seed); const n = spots.length;
  const bodyGeo = new THREE.CapsuleGeometry(0.34, 0.55, 4, 10); bodyGeo.translate(0, 0.62, 0);
  const headGeo = new THREE.SphereGeometry(0.33, 14, 10); headGeo.scale(1, 0.94, 0.96); headGeo.translate(0, 1.42, 0);
  const hatGeo = new THREE.CylinderGeometry(0.42, 0.44, 0.14, 3); hatGeo.translate(0, 1.7, 0); // tricorne
  const bodies = new THREE.InstancedMesh(bodyGeo, toon('#ffffff'), n);
  const heads = new THREE.InstancedMesh(headGeo, toon('#fbf7f0'), n);
  const hats = new THREE.InstancedMesh(hatGeo, toon('#1d1b24'), n);
  const data = [];
  for (let i = 0; i < n; i++) {
    bodies.setColorAt(i, new THREE.Color(COATS[Math.floor(r() * COATS.length)]));
    data.push({ p: spots[i], ph: r() * Math.PI * 2, rate: 0.18 + r() * 0.12, s: 0.9 + r() * 0.25, hat: r() < 0.55, rot: r() * 0.6 - 0.3 });
  }
  for (const m of [bodies, heads, hats]) { m.castShadow = true; m.receiveShadow = true; }
  const g = new THREE.Group(); g.add(bodies, heads, hats);
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), P = new THREE.Vector3(), E = new THREE.Euler(), Z = new THREE.Matrix4().makeScale(0, 0, 0);
  g.userData.pose = (f, face, cheer = 0) => {
    data.forEach((d, i) => {
      const hop = Math.max(0, Math.sin(f * d.rate + d.ph)) * 0.35 * cheer;
      P.set(d.p.x, hop, d.p.z);
      const yaw = Math.atan2(face.x - d.p.x, face.z - d.p.z) + d.rot;
      E.set(0, yaw, Math.sin(f * 0.07 + d.ph) * 0.04); Q.setFromEuler(E); S.setScalar(d.s);
      M.compose(P, Q, S); bodies.setMatrixAt(i, M); heads.setMatrixAt(i, M); hats.setMatrixAt(i, d.hat ? M : Z);
    });
    bodies.instanceMatrix.needsUpdate = heads.instanceMatrix.needsUpdate = hats.instanceMatrix.needsUpdate = true;
  };
  return g;
}
