import * as THREE from 'three';
import { toon, mesh, canvasTex } from './toon.js';
import { makeFace } from './actors.js';

const INK = '#17121c';
// limb: a group pivoting at its top, with a thin cylinder hanging down
function limb(len, rad, mat, endMat, endScale = [1, 1, 1]) {
  const g = new THREE.Group();
  const c = mesh(new THREE.CylinderGeometry(rad, rad * 0.9, len, 8), mat); c.position.y = -len / 2; g.add(c);
  if (endMat) { const e = mesh(new THREE.SphereGeometry(rad * 1.9, 10, 8), endMat); e.scale.set(...endScale); e.position.y = -len; g.add(e); g.userData.end = e; }
  g.userData.len = len; return g;
}

// bean-body person: round white head with a face, coat body, stick arms and legs. Height ~1.85 m.
export function makePerson(o = {}) {
  const g = new THREE.Group(); const skin = o.skin || '#fbf7f0';
  const coat = o.stripes ? toon('#ffffff', { map: canvasTex(64, 256, (c, w, h) => { c.fillStyle = '#f2efe6'; c.fillRect(0, 0, w, h); c.fillStyle = '#26232e'; for (let y = 0; y < h; y += 32) c.fillRect(0, y, w, 14); }) }) : toon(o.coat || '#2e5fa8'), legM = toon(o.legs || '#f2efe6'), shoe = toon('#221c22'), hand = toon(skin);
  const body = new THREE.Group(); body.position.y = 0.78; g.add(body);
  const torsoGeo = new THREE.CapsuleGeometry(0.3, 0.42, 6, 14); const torso = mesh(torsoGeo, coat); torso.position.y = 0.33; torso.scale.set(1, 1, 0.82); body.add(torso);
  if (o.dress) { const d = mesh(new THREE.ConeGeometry(0.66, 1.3, 20, 1, true), toon(o.dress, { side: THREE.DoubleSide })); d.position.y = -0.12; body.add(d); }
  if (o.vest) { const v = mesh(new THREE.CapsuleGeometry(0.2, 0.3, 4, 10), toon(o.vest)); v.position.set(0, 0.3, 0.12); v.scale.set(1, 1, 0.6); body.add(v); }
  if (o.cape) { const c = mesh(new THREE.CylinderGeometry(0.34, 0.6, 1.1, 18, 1, true, Math.PI * 0.5, Math.PI), toon(o.cape, { side: THREE.DoubleSide })); c.position.set(0, 0.2, -0.02); body.add(c); }
  // head
  const head = new THREE.Group(); head.position.y = 0.98; body.add(head);
  const R = o.R || 0.34;
  const skull = mesh(new THREE.SphereGeometry(R, 22, 16), toon(skin)); skull.scale.set(1, 0.95, 0.94); head.add(skull);
  const face = makeFace(R, { skin }); head.add(face);
  if (o.wig) for (const sx of [-1, 1]) for (const y of [0.0, -0.16]) { const c = mesh(new THREE.SphereGeometry(0.09, 10, 8), toon(o.wig)); c.position.set(sx * R * 0.95, y, -0.08); head.add(c); }
  if (o.hat === 'tricorne') { const h = mesh(new THREE.CylinderGeometry(R * 1.25, R * 1.3, 0.16, 3), toon('#1d1b24')); h.position.y = R * 0.82; h.rotation.y = Math.PI; head.add(h); }
  if (o.hat === 'straw') { const br = mesh(new THREE.CylinderGeometry(R * 1.6, R * 1.65, 0.05, 20), toon('#e8c56a')); br.position.y = R * 0.6; head.add(br);
    const cr = mesh(new THREE.CylinderGeometry(R * 0.7, R * 0.85, 0.28, 16), toon('#e8c56a')); cr.position.y = R * 0.75; head.add(cr);
    const band = mesh(new THREE.CylinderGeometry(R * 0.86, R * 0.86, 0.07, 16, 1, true), toon('#b5402a')); band.position.y = R * 0.66; head.add(band); }
  if (o.hat === 'crown') {
    const c = mesh(new THREE.CylinderGeometry(R * 0.62, R * 0.55, 0.24, 10, 1, true), toon('#f0bd3a', { emissive: '#6a4300', ei: 0.4, side: THREE.DoubleSide })); c.position.y = R * 0.95; head.add(c);
    for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; const p = mesh(new THREE.SphereGeometry(0.045, 8, 6), toon('#e03a3a')); p.position.set(Math.cos(a) * R * 0.6, R * 0.95 + 0.14, Math.sin(a) * R * 0.6); head.add(p); }
  }
  if (o.hat === 'tallwig') {
    for (let i = 0; i < 4; i++) { const s = mesh(new THREE.SphereGeometry(R * (0.9 - i * 0.14), 14, 10), toon('#f4f1ec')); s.position.y = R * (0.65 + i * 0.42); head.add(s); }
    const fea = mesh(new THREE.ConeGeometry(0.07, 0.55, 8), toon('#e07ab0')); fea.position.set(0.18, R * 2.2, 0); fea.rotation.z = -0.4; head.add(fea);
  }
  if (o.mustache) { const m = mesh(new THREE.CapsuleGeometry(0.035, 0.16, 2, 6), toon(INK)); m.rotation.z = Math.PI / 2; m.position.set(0, -0.06 * R, R * 0.98); head.add(m); }
  // arms (pivot at shoulders)
  const arms = [-1, 1].map(sx => { const a = limb(0.58, 0.055, coat, hand); a.position.set(sx * 0.33, 0.58, 0); a.rotation.z = sx * 0.18; body.add(a); return a; });
  // legs (pivot at hips)
  const legs = [-1, 1].map(sx => { const l = limb(0.76, 0.06, legM, shoe, [1.2, 0.7, 1.8]); l.position.set(sx * 0.13, 0.02, 0); if (o.dress) l.visible = false; g.add(l); l.position.y = 0.78; return l; });
  g.userData = { body, head, face, arms, legs, kind: 'person', straw: o.hat === 'straw' };
  return g;
}

// pose a person: walk/run phase, arm angles, look, expression
export function posePerson(p, f, st = {}) {
  const u = p.userData; const run = st.run ?? 0, walk = st.walk ?? 0; const ph = (st.ph ?? 0) + f * (run ? 0.55 : 0.32);
  const swing = Math.sin(ph) * (run * 0.9 + walk * 0.45);
  u.legs[0].rotation.x = swing; u.legs[1].rotation.x = -swing;
  const bob = Math.abs(Math.cos(ph)) * (run * 0.12 + walk * 0.04);
  u.body.position.y = 0.78 + bob + (st.hop ?? 0); u.body.rotation.x = run * 0.25 + (st.lean ?? 0);
  u.legs.forEach(l => l.position.y = 0.78 + bob + (st.hop ?? 0));
  const [aL, aR] = st.arms || [0, 0]; // forward raise (x) in radians
  u.arms[0].rotation.set(-aL - swing * 1.2 * (run + walk), 0, 0.18 + (st.spreadL ?? 0));
  u.arms[1].rotation.set(-aR + swing * 1.2 * (run + walk), 0, -0.18 - (st.spreadR ?? 0));
  u.head.rotation.set(st.tilt ?? 0, st.yaw ?? 0, st.roll ?? 0);
  u.face.userData.set({ blink: st.blink ?? 0, mouth: st.mouth || 'smile', look: st.look || [0, 0], eyeScale: st.eyeScale ?? 1 });
  p.scale.setScalar(st.s ?? 1);
}

// ---------- animal add-ons: legs, wings, bandage, kicking hoof ----------
export function addLegs(a) {
  const k = a.userData.kind; const g = new THREE.Group(); a.add(g);
  if (k === 'sheep') {
    const m = toon('#3a3036'); a.userData.legs = [];
    for (const [x, z] of [[-0.18, 0.15], [0.18, 0.15], [-0.18, -0.15], [0.18, -0.15]]) { const l = limb(0.32, 0.045, m, toon('#1d181c'), [1, 0.6, 1]); l.position.set(x, 0.32, z); g.add(l); a.userData.legs.push(l); }
  } else {
    const m = toon(k === 'duck' ? '#f29a1d' : '#e6b23a');
    a.userData.legs = [-1, 1].map(sx => { const l = limb(0.22, 0.025, m, m, [1.4, 0.4, 2.2]); l.position.set(sx * 0.1, 0.24, 0); g.add(l); return l; });
  }
  a.userData.legGroup = g;
}
export function addWings(a) {
  const col = a.userData.kind === 'duck' ? '#f1f1ea' : '#a8402a';
  a.userData.wings = [-1, 1].map(sx => {
    const piv = new THREE.Group(); piv.position.set(sx * 0.26, 0.55, 0); a.add(piv);
    const w = mesh(new THREE.SphereGeometry(1, 12, 8), toon(col)); w.scale.set(0.06, 0.16, 0.24); w.position.set(sx * 0.04, -0.1, -0.03); piv.add(w);
    piv.userData.sx = sx; return piv;
  });
}
export function flap(a, amt) { (a.userData.wings || []).forEach(w => { w.rotation.z = w.userData.sx * amt; }); }
export function addBandage(rooster) {
  const w = rooster.userData.wings[1]; const g = new THREE.Group(); w.add(g);
  const wrap = mesh(new THREE.CylinderGeometry(0.075, 0.075, 0.18, 12), toon('#ffffff')); wrap.position.set(0.04, -0.12, 0); wrap.rotation.x = 0.3; g.add(wrap);
  const x1 = mesh(new THREE.BoxGeometry(0.02, 0.12, 0.13), toon('#e03a3a')); x1.position.set(0.12, -0.12, 0.02); g.add(x1);
  g.scale.setScalar(1.7);
  const sling = mesh(new THREE.TorusGeometry(0.27, 0.03, 6, 20), toon('#ffffff')); sling.position.set(0, 0.5, 0.05); sling.rotation.set(0.2, 0, 0.7); rooster.add(sling);
  g.userData.sling = sling; sling.visible = false;
  g.visible = false; rooster.userData.bandage = g; return g;
}
