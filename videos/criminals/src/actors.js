import * as THREE from 'three';
import { toon, mesh, canvasTex } from './toon.js';
import { rng, clamp } from './util.js';

const INK = '#17121c';
const GOLD = () => toon('#f0bd3a', { emissive: '#6a4300', ei: 0.35 });

// ---------- face: eyes + mouth on the +Z side of a head of radius R ----------
export function makeFace(R, o = {}) {
  const g = new THREE.Group(); const black = toon(INK); const white = toon('#ffffff', { emissive: '#ffffff', ei: 0.6 });
  const eyes = [];
  for (const sx of [-1, 1]) {
    const eg = new THREE.Group();
    const e = mesh(new THREE.SphereGeometry(1, 12, 10), black, false, false); e.scale.set(0.11 * R, 0.16 * R, 0.06 * R); eg.add(e);
    const hl = mesh(new THREE.SphereGeometry(1, 8, 6), white, false, false); hl.scale.setScalar(0.035 * R); hl.position.set(0.03 * R, 0.05 * R, 0.05 * R); eg.add(hl);
    const lid = mesh(new THREE.SphereGeometry(1, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2), toon(o.skin || '#fbf7f0'), false, false);
    lid.scale.set(0.14 * R, 0.2 * R, 0.09 * R); lid.visible = false; eg.add(lid);
    eg.position.set(sx * (o.eyeGap ?? 0.32) * R, (o.eyeY ?? 0.12) * R, 0); eg.userData = { e, lid };
    eyes.push(eg); g.add(eg);
  }
  const smile = mesh(new THREE.TorusGeometry(0.2 * R, 0.035 * R, 6, 16, Math.PI * 0.8), black, false, false);
  smile.rotation.z = Math.PI + Math.PI * 0.1; smile.position.set(0, -0.12 * R, 0); g.add(smile);
  const oh = mesh(new THREE.SphereGeometry(1, 12, 10), black, false, false); oh.scale.set(0.12 * R, 0.15 * R, 0.05 * R); oh.position.set(0, -0.28 * R, 0); oh.visible = false; g.add(oh);
  const flatm = mesh(new THREE.CapsuleGeometry(0.03 * R, 0.24 * R, 2, 6), black, false, false); flatm.rotation.z = Math.PI / 2; flatm.position.set(0, -0.26 * R, 0); flatm.visible = false; g.add(flatm);
  // place the features on the sphere surface: push forward along z
  g.position.z = R * 0.93;
  g.userData = { eyes, smile, oh, flatm, R };
  g.userData.set = ({ blink = 0, mouth = 'smile', look = [0, 0], lids = 0, eyeScale = 1 }) => {
    eyes.forEach(eg => {
      const { e, lid } = eg.userData; e.scale.set(0.11 * R * eyeScale, 0.16 * R * eyeScale * Math.max(0.08, 1 - blink), 0.06 * R);
      e.position.set(look[0] * 0.05 * R, look[1] * 0.05 * R, 0); lid.visible = lids > 0.01; lid.position.y = 0.02 * R + (1 - lids) * 0.1 * R;
    });
    smile.visible = mouth === 'smile'; oh.visible = mouth === 'oh'; flatm.visible = mouth === 'flat';
    if (mouth === 'oh') oh.scale.set(0.12 * R, 0.15 * R, 0.05 * R);
  };
  g.userData.set({});
  return g;
}

// ---------- balloon envelope (Reveillon-style blue and gold), cage and ropes ----------
function envelopeTex() {
  return canvasTex(2048, 2048, (g, w, h) => {
    const r = rng(17);
    g.fillStyle = '#1f4fc4'; g.fillRect(0, 0, w, h);
    // v runs bottom (0) -> top (1) on the lathe; canvas y=0 is the top
    const band = (v, th, col) => { g.fillStyle = col; g.fillRect(0, h * (1 - v) - th / 2, w, th); };
    // red skirt with gold fringe at the bottom
    g.fillStyle = '#c3312f'; g.fillRect(0, h * 0.86, w, h * 0.14);
    for (let x = 0; x < w; x += 64) { g.fillStyle = '#f0bd3a'; g.beginPath(); g.moveTo(x, h * 0.86); g.lineTo(x + 32, h * 0.9); g.lineTo(x + 64, h * 0.86); g.fill(); }
    band(0.15, 26, '#f0bd3a'); band(0.42, 22, '#f0bd3a'); band(0.72, 22, '#f0bd3a'); band(0.9, 14, '#f0bd3a');
    // gold suns in the belly band
    for (let i = 0; i < 8; i++) {
      const cx = (i + 0.5) * w / 8, cy = h * (1 - 0.57);
      g.fillStyle = '#f0bd3a'; g.beginPath(); g.arc(cx, cy, 70, 0, Math.PI * 2); g.fill();
      for (let k = 0; k < 16; k++) { const a = k * Math.PI / 8; g.beginPath(); g.moveTo(cx + Math.cos(a) * 70, cy + Math.sin(a) * 70); g.lineTo(cx + Math.cos(a + 0.12) * 112, cy + Math.sin(a + 0.12) * 112); g.lineTo(cx + Math.cos(a + 0.26) * 70, cy + Math.sin(a + 0.26) * 70); g.fill(); }
      g.fillStyle = '#d9a12a'; g.beginPath(); g.arc(cx, cy, 44, 0, Math.PI * 2); g.fill();
    }
    // garlands in the lower band
    for (let i = 0; i < 16; i++) { const cx = (i + 0.5) * w / 16; g.strokeStyle = '#f0bd3a'; g.lineWidth = 12; g.beginPath(); g.arc(cx, h * (1 - 0.32), 50, 0.1, Math.PI - 0.1); g.stroke(); }
    // small gold stars up top
    for (let i = 0; i < 40; i++) { g.fillStyle = '#f0bd3a'; g.beginPath(); g.arc(r() * w, h * (1 - (0.76 + r() * 0.12)), 10, 0, Math.PI * 2); g.fill(); }
    // vertical gore seams (painted as dark tints)
    for (let i = 0; i < 24; i++) { g.fillStyle = 'rgba(10,20,60,0.25)'; g.fillRect(i * w / 24, 0, 5, h * 0.86); }
  });
}

export function makeBalloon() {
  const g = new THREE.Group();
  // lathe profile (radius, height): neck at the bottom, wide belly, round crown
  const P = [[1.6, 0], [2.4, 1.0], [3.6, 2.6], [4.9, 5], [5.7, 7.6], [6.0, 10], [5.7, 12.2], [4.8, 14.2], [3.3, 15.8], [1.6, 16.8], [0.01, 17.2]];
  const curve = new THREE.SplineCurve(P.map(([x, y]) => new THREE.Vector2(x, y)));
  const pts = curve.getPoints(60);
  const geo = new THREE.LatheGeometry(pts, 64);
  const env = mesh(geo, toon('#ffffff', { map: envelopeTex() }));
  env.position.y = 5.2; g.add(env);
  const ring = mesh(new THREE.TorusGeometry(1.6, 0.09, 6, 32), toon('#7a4b25')); ring.rotation.x = Math.PI / 2; ring.position.y = 5.2; g.add(ring);
  const cage = []; const addC = m => { g.add(m); cage.push(m); };
  // ropes from the neck ring to the cage rim
  const rope = toon('#cfb27a');
  for (let i = 0; i < 8; i++) {
    const a = i / 8 * Math.PI * 2 + 0.14; const top = new THREE.Vector3(Math.cos(a) * 1.6, 5.2, Math.sin(a) * 1.6); const bot = new THREE.Vector3(Math.cos(a) * 1.0, 0.75, Math.sin(a) * 1.0);
    const len = top.distanceTo(bot); const c = mesh(new THREE.CylinderGeometry(0.03, 0.03, len, 5), rope, true, false);
    c.position.copy(top).add(bot).multiplyScalar(0.5); c.lookAt(top); c.rotateX(Math.PI / 2); addC(c);
  }
  // wicker cage: woven wall + bars + top ring
  const wicker = canvasTex(512, 128, (c, w, h) => {
    c.fillStyle = '#b07a3c'; c.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 16) for (let x = (y / 16) % 2 ? 0 : 16; x < w; x += 32) { c.fillStyle = '#d3a05a'; c.beginPath(); c.roundRect(x + 2, y + 2, 28, 12, 6); c.fill(); }
  });
  const wall = mesh(new THREE.CylinderGeometry(1.0, 0.9, 0.75, 32, 1, true), toon('#ffffff', { map: wicker, side: THREE.DoubleSide }));
  wall.position.y = 0.375; addC(wall);
  const floor = mesh(new THREE.CylinderGeometry(0.9, 0.9, 0.08, 24), toon('#8a5a2b')); floor.position.y = 0.04; addC(floor);
  const rim = mesh(new THREE.TorusGeometry(1.0, 0.06, 6, 32), toon('#8a5a2b')); rim.rotation.x = Math.PI / 2; rim.position.y = 0.75; addC(rim);
  g.userData.envelope = env; g.userData.cage = cage;
  return g;
}

// ---------- animals (big-headed, toon, faces like the cast) ----------
function earGeo() { const s = new THREE.SphereGeometry(1, 10, 8); s.scale(0.2, 0.07, 0.11); return s; }

export function makeSheep() {
  const g = new THREE.Group(); const wool = toon('#f6efdf'), skin = toon('#fbf7f0');
  const r = rng(31);
  const body = new THREE.Group(); g.add(body);
  for (let i = 0; i < 11; i++) { const b = mesh(new THREE.SphereGeometry(0.2 + r() * 0.07, 12, 10), wool); const a = i / 11 * Math.PI * 2; b.position.set(Math.cos(a) * 0.26, 0.5 + Math.sin(i * 1.7) * 0.12, Math.sin(a) * 0.2); body.add(b); }
  const core = mesh(new THREE.SphereGeometry(0.33, 14, 12), wool); core.position.y = 0.52; body.add(core);
  const head = new THREE.Group(); head.position.set(0, 0.98, 0.16); g.add(head);
  const skull = mesh(new THREE.SphereGeometry(0.3, 20, 16), skin); skull.scale.set(1.0, 0.95, 0.92); head.add(skull);
  for (const sx of [-1, 1]) { const e = mesh(earGeo(), toon('#e9dccb')); e.position.set(sx * 0.33, 0.06, -0.02); e.rotation.z = sx * -0.35; head.add(e); }
  for (let i = 0; i < 5; i++) { const t = mesh(new THREE.SphereGeometry(0.1, 10, 8), wool); t.position.set((i - 2) * 0.08, 0.27 + (i % 2) * 0.04, 0.02); head.add(t); }
  const face = makeFace(0.3, { skin: '#fbf7f0' }); head.add(face);
  const nose = mesh(new THREE.SphereGeometry(0.035, 8, 6), toon('#e58aa0')); nose.position.set(0, -0.02, 0.3); head.add(nose);
  g.userData = { head, face, body, kind: 'sheep' }; return g;
}

export function makeDuck() {
  const g = new THREE.Group(); const white = toon('#fbfbf6'), orange = toon('#f29a1d');
  const body = mesh(new THREE.SphereGeometry(0.3, 16, 12), white); body.scale.set(1, 0.8, 1.25); body.position.y = 0.42; g.add(body);
  const tail = mesh(new THREE.ConeGeometry(0.12, 0.25, 10), white); tail.position.set(0, 0.55, -0.38); tail.rotation.x = -1.0; g.add(tail);
  const head = new THREE.Group(); head.position.set(0, 0.86, 0.08); g.add(head);
  const skull = mesh(new THREE.SphereGeometry(0.22, 18, 14), white); head.add(skull);
  const beak = mesh(new THREE.SphereGeometry(1, 12, 8), orange); beak.scale.set(0.12, 0.045, 0.14); beak.position.set(0, -0.05, 0.24); head.add(beak);
  const face = makeFace(0.22, { eyeGap: 0.36, eyeY: 0.2 }); face.userData.smile.visible = false; head.add(face);
  g.userData = { head, face, body, beak, kind: 'duck', noMouth: true }; return g;
}

export function makeRooster() {
  const g = new THREE.Group(); const red = toon('#d9412c'), plum = toon('#235d4a'), white = toon('#fbf7f0');
  const body = mesh(new THREE.SphereGeometry(0.3, 16, 12), toon('#c9542f')); body.scale.set(0.95, 0.95, 1.1); body.position.y = 0.45; g.add(body);
  const chest = mesh(new THREE.SphereGeometry(0.22, 14, 10), toon('#7a2f22')); chest.position.set(0, 0.42, 0.14); g.add(chest);
  for (let i = 0; i < 4; i++) { const f = mesh(new THREE.TorusGeometry(0.28 + i * 0.03, 0.04, 6, 14, Math.PI * 0.9), i % 2 ? plum : toon('#163f33')); f.position.set((i - 1.5) * 0.06, 0.62, -0.3); f.rotation.set(0, Math.PI / 2, 0.3 + i * 0.1); g.add(f); }
  const neck = mesh(new THREE.CylinderGeometry(0.09, 0.14, 0.3, 10), toon('#e0a23a')); neck.position.set(0, 0.72, 0.08); g.add(neck);
  const head = new THREE.Group(); head.position.set(0, 0.95, 0.1); g.add(head);
  const skull = mesh(new THREE.SphereGeometry(0.2, 18, 14), white); head.add(skull);
  for (let i = 0; i < 3; i++) { const c = mesh(new THREE.SphereGeometry(0.075, 10, 8), red); c.position.set(0, 0.2 + (i === 1 ? 0.03 : 0), -0.06 + i * 0.07); head.add(c); }
  const beakTop = mesh(new THREE.ConeGeometry(0.06, 0.16, 8), toon('#f5c03a')); beakTop.rotation.x = Math.PI / 2; beakTop.position.set(0, -0.02, 0.24); head.add(beakTop);
  const beakBot = mesh(new THREE.ConeGeometry(0.045, 0.12, 8), toon('#e3a92c')); beakBot.rotation.x = Math.PI / 2; beakBot.position.set(0, -0.06, 0.22); head.add(beakBot);
  const wattle = mesh(new THREE.SphereGeometry(0.06, 10, 8), red); wattle.scale.y = 1.6; wattle.position.set(0, -0.16, 0.16); head.add(wattle);
  const face = makeFace(0.2, { eyeGap: 0.4, eyeY: 0.18 }); face.userData.smile.visible = false; head.add(face);
  g.userData = { head, face, body, beakBot, kind: 'rooster', noMouth: true }; return g;
}

// common animal posing: bob, look, squash pop, blink, crow
export function poseAnimal(a, f, st = {}) {
  const u = a.userData; const pop = st.pop ?? 0;
  const sq = 1 + (st.squash ?? 0);
  a.scale.set(st.s * (2 - sq), st.s * sq, st.s * (2 - sq));
  u.head.position.y = (u.kind === 'sheep' ? 0.98 : u.kind === 'duck' ? 0.86 : 0.95) + pop * 0.18 + Math.sin(f * 0.21 + (st.ph || 0)) * 0.015;
  u.head.rotation.set(st.tilt ?? 0, st.yaw ?? 0, st.roll ?? 0);
  if (u.noMouth) u.face.userData.set({ blink: st.blink ?? 0, mouth: 'none', look: st.look || [0, 0], eyeScale: st.eyeScale ?? 1 });
  else u.face.userData.set({ blink: st.blink ?? 0, mouth: st.mouth || 'smile', look: st.look || [0, 0], eyeScale: st.eyeScale ?? 1 });
  if (u.beakBot) u.beakBot.rotation.x = Math.PI / 2 + (st.open ?? 0) * 0.6;
  if (u.beak) u.beak.scale.y = 0.045 * (1 + (st.open ?? 0) * 1.5);
}

// blink helper: closed for 3 frames at given starts
export function blinkAt(f, starts) { for (const s of starts) { const d = f - s; if (d >= 0 && d < 4) return d < 1 || d > 2 ? 0.6 : 1; } return 0; }

// ---------- 2D-styled effect elements living in 3D (camera-facing) ----------
export function makeSweat() { const m = mesh(new THREE.SphereGeometry(1, 12, 10), toon('#7fd0ff', { emissive: '#3aa0ff', ei: 0.35 }), false, false); m.geometry.scale(0.6, 1, 0.5); return m; }
export function makeSmoke(n = 40, seed = 2) {
  const g = new THREE.Group(); const r = rng(seed); const mat = toon('#e9e4dc', { emissive: '#8f8a84', ei: 0.25 });
  for (let i = 0; i < n; i++) { const b = mesh(new THREE.SphereGeometry(1, 12, 10), mat, false, false); b.userData = { ph: r(), x: (r() - 0.5) * 2, z: (r() - 0.5) * 2, s: 0.6 + r() * 0.8 }; g.add(b); }
  return g;
}
