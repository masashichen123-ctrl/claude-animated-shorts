import * as THREE from 'three';
import { toon, mesh, canvasTex } from './toon.js';

const BLACK = () => toon('#16121a');
// ---------- face: dot eyes, small brows, four mouths ----------
function makeStickFace(R) {
  const g = new THREE.Group(); const blk = BLACK(); const white = toon('#ffffff', { emissive: '#ffffff', ei: 0.5 });
  const eyes = [-1, 1].map(sx => { const e = mesh(new THREE.SphereGeometry(1, 10, 8), blk, false, false); e.scale.set(0.075 * R, 0.1 * R, 0.04 * R); e.position.set(sx * 0.27 * R, 0.1 * R, 0); g.add(e); return e; });
  const brows = [-1, 1].map(sx => { const b = mesh(new THREE.CapsuleGeometry(0.018 * R, 0.14 * R, 2, 6), blk, false, false); b.rotation.z = Math.PI / 2; b.position.set(sx * 0.27 * R, 0.3 * R, 0); g.add(b); b.userData.sx = sx; return b; });
  const smile = mesh(new THREE.TorusGeometry(0.13 * R, 0.022 * R, 5, 14, Math.PI * 0.75), blk, false, false); smile.rotation.z = Math.PI + Math.PI * 0.125; smile.position.y = -0.13 * R; g.add(smile);
  // wide toothy grin: black half-disc with a white teeth band and a thin outline
  const grin = new THREE.Group(); grin.position.y = -0.2 * R; g.add(grin);
  const gs = new THREE.Shape(); gs.moveTo(-0.24 * R, 0.04 * R); gs.lineTo(0.24 * R, 0.04 * R); gs.absarc(0, 0.04 * R, 0.24 * R, 0, -Math.PI, true);
  const gm = mesh(new THREE.ShapeGeometry(gs, 16), blk, false, false); grin.add(gm);
  const teeth = mesh(new THREE.PlaneGeometry(0.4 * R, 0.07 * R), white, false, false); teeth.position.set(0, 0.0, 0.005); grin.add(teeth);
  const oh = mesh(new THREE.SphereGeometry(1, 10, 8), blk, false, false); oh.scale.set(0.07 * R, 0.09 * R, 0.03 * R); oh.position.y = -0.22 * R; g.add(oh);
  const worried = mesh(new THREE.TorusGeometry(0.11 * R, 0.02 * R, 5, 12, Math.PI * 0.7), blk, false, false); worried.rotation.z = Math.PI * 0.15; worried.position.y = -0.3 * R; g.add(worried);
  g.position.z = R * 0.97;
  g.userData.set = ({ mouth = 'smile', blink = 0, look = [0, 0], brow = 0, eyeScale = 1 } = {}) => {
    eyes.forEach(e => { e.scale.set(0.075 * R * eyeScale, 0.1 * R * eyeScale * Math.max(0.1, 1 - blink), 0.04 * R); e.position.x = Math.sign(e.position.x) * 0.27 * R + look[0] * 0.05 * R; e.position.y = 0.1 * R + look[1] * 0.05 * R; });
    // brow: +1 worried (inner ends up), -1 angry (inner ends down), 0 neutral; raise with eyeScale
    brows.forEach(b => { b.rotation.z = Math.PI / 2 + b.userData.sx * -0.35 * brow; b.position.y = 0.3 * R + (eyeScale - 1) * 0.15 * R; });
    smile.visible = mouth === 'smile'; grin.visible = mouth === 'grin'; oh.visible = mouth === 'oh'; worried.visible = mouth === 'worried';
  };
  g.userData.set({});
  return g;
}

// ---------- hats and hair ----------
function addTop(head, R, kind, color) {
  const c = color || '#1d1b24';
  if (kind === 'bowler') { const dome = mesh(new THREE.SphereGeometry(R * 0.72, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), toon(c)); dome.position.y = R * 0.62; head.add(dome);
    const brim = mesh(new THREE.CylinderGeometry(R * 1.02, R * 1.05, 0.04, 22), toon(c)); brim.position.y = R * 0.62; head.add(brim);
    const band = mesh(new THREE.CylinderGeometry(R * 0.73, R * 0.73, 0.06, 20, 1, true), toon('#3a2e2a')); band.position.y = R * 0.66; head.add(band); }
  if (kind === 'tophat') { const cr = mesh(new THREE.CylinderGeometry(R * 0.6, R * 0.62, R * 1.05, 20), toon(c)); cr.position.y = R * 1.08; head.add(cr);
    const brim = mesh(new THREE.CylinderGeometry(R * 1.0, R * 1.0, 0.04, 22), toon(c)); brim.position.y = R * 0.58; head.add(brim);
    const band = mesh(new THREE.CylinderGeometry(R * 0.625, R * 0.625, 0.08, 20, 1, true), toon('#5a1f22')); band.position.y = R * 0.68; head.add(band); }
  if (kind === 'cap') { const cr = mesh(new THREE.SphereGeometry(R * 0.98, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2.4), toon(c)); cr.position.y = R * 0.12; head.add(cr);
    const peak = mesh(new THREE.CylinderGeometry(R * 0.55, R * 0.55, 0.035, 16, 1, false, -Math.PI / 2, Math.PI), toon(c)); peak.position.set(0, R * 0.58, R * 0.55); head.add(peak); }
  if (kind === 'slick') { // slicked hair with a middle part
    const hair = mesh(new THREE.SphereGeometry(R * 1.02, 22, 12, 0, Math.PI * 2, 0, Math.PI * 0.42), toon(c || '#1b1512')); hair.rotation.x = -0.2; head.add(hair);
    const part = mesh(new THREE.BoxGeometry(0.02, 0.02, R * 1.1), toon('#f6f1ea')); part.position.set(0, R * 1.02, -R * 0.05); part.rotation.x = 0.15; head.add(part); }
  if (kind === 'flatcap') { const cr = mesh(new THREE.SphereGeometry(R * 1.04, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), toon(c)); cr.scale.set(1, 0.42, 1.08); cr.position.set(0, R * 0.5, R * 0.06); cr.rotation.x = 0.16; head.add(cr);
    const peak = mesh(new THREE.CylinderGeometry(R * 0.62, R * 0.62, 0.035, 16, 1, false, -Math.PI / 2, Math.PI), toon(c)); peak.position.set(0, R * 0.56, R * 0.72); peak.rotation.x = 0.22; head.add(peak);
    const btn = mesh(new THREE.SphereGeometry(R * 0.08, 8, 6), toon(c)); btn.position.set(0, R * 0.95, R * 0.12); head.add(btn); }
  if (kind === 'helmet') { const dome = mesh(new THREE.SphereGeometry(R * 0.86, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), toon(c)); dome.scale.set(1, 0.95, 1.05); dome.position.y = R * 0.5; head.add(dome);
    const comb = mesh(new THREE.BoxGeometry(R * 0.12, R * 0.22, R * 1.5), toon(c)); comb.position.set(0, R * 1.32, -R * 0.05); head.add(comb);
    const brim = mesh(new THREE.CylinderGeometry(R * 1.05, R * 1.05, 0.035, 24), toon(c)); brim.scale.set(1, 1, 1.35); brim.position.set(0, R * 0.52, -R * 0.32); head.add(brim);
    const sh = mesh(new THREE.CylinderGeometry(R * 0.3, R * 0.3, 0.03, 6), toon('#d8b040', { emissive: '#6a4a00', ei: 0.4 })); sh.rotation.x = Math.PI / 2; sh.scale.set(1, 1, 1.3); sh.position.set(0, R * 0.95, R * 0.86); sh.rotation.y = 0; head.add(sh); }
  if (kind === 'beanie') { const dome = mesh(new THREE.SphereGeometry(R * 1.03, 20, 12, 0, Math.PI * 2, 0, Math.PI * 0.48), toon(c)); dome.position.y = R * 0.05; head.add(dome);
    const band = mesh(new THREE.TorusGeometry(R * 0.98, R * 0.09, 8, 28), toon('#f4f0e8')); band.rotation.x = Math.PI / 2; band.position.y = R * 0.18; head.add(band);
    const pom = mesh(new THREE.SphereGeometry(R * 0.2, 12, 10), toon('#f4f0e8')); pom.position.y = R * 1.1; head.add(pom); }
  if (kind === 'fedora') { const cr = mesh(new THREE.CylinderGeometry(R * 0.62, R * 0.7, R * 0.6, 20), toon(c)); cr.position.y = R * 0.9; head.add(cr);
    const dent = mesh(new THREE.SphereGeometry(R * 0.62, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), toon(c)); dent.scale.y = 0.3; dent.position.y = R * 1.2; head.add(dent);
    const brim = mesh(new THREE.CylinderGeometry(R * 1.15, R * 1.15, 0.04, 24), toon(c)); brim.position.y = R * 0.62; head.add(brim);
    const band = mesh(new THREE.CylinderGeometry(R * 0.705, R * 0.705, 0.09, 20, 1, true), toon('#2a1a12')); band.position.y = R * 0.68; head.add(band); }
  if (kind === 'straw') { const sm = toon(color || '#e8c868'); const cr = mesh(new THREE.CylinderGeometry(R * 0.6, R * 0.72, R * 0.55, 20), sm); cr.position.y = R * 0.88; head.add(cr);
    const brim = mesh(new THREE.CylinderGeometry(R * 1.45, R * 1.5, 0.05, 28), sm); brim.position.y = R * 0.62; head.add(brim);
    const band = mesh(new THREE.CylinderGeometry(R * 0.73, R * 0.73, 0.1, 20, 1, true), toon('#b8302a')); band.position.y = R * 0.7; head.add(band); }
  if (kind === 'bob') { const hair = mesh(new THREE.SphereGeometry(R * 1.06, 22, 14, 0, Math.PI * 2, 0, Math.PI * 0.62), toon(color || '#5a3a22')); hair.rotation.x = -0.35; head.add(hair); }
  if (kind === 'buzz') { const hair = mesh(new THREE.SphereGeometry(R * 1.01, 22, 12, 0, Math.PI * 2, 0, Math.PI * 0.32), toon(c || '#2a1f1a')); head.add(hair); }
}

// limb: group pivoting at its top, thin black stick + round end
function stickLimb(len, rad, endR, endScale = [1, 1, 1]) {
  const g = new THREE.Group(); const blk = BLACK();
  const c = mesh(new THREE.CylinderGeometry(rad, rad, len, 6), blk); c.position.y = -len / 2; g.add(c);
  const e = mesh(new THREE.SphereGeometry(endR, 10, 8), blk); e.scale.set(...endScale); e.position.y = -len; g.add(e);
  g.userData = { len, end: e }; return g;
}

// outfit textures
const tex = {};
function stripes(a, b) { const k = a + b; if (tex[k]) return tex[k]; tex[k] = canvasTex(64, 128, (c, w, h) => { c.fillStyle = a; c.fillRect(0, 0, w, h); c.fillStyle = b; for (let y = 0; y < h; y += 26) c.fillRect(0, y, w, 12); }); return tex[k]; }

// ---------- the stickman ----------
// o: { outfit, outfit2 (vest), apron, stripes:[a,b], top:'bowler'|'tophat'|'cap'|'slick'|'buzz', topColor, mustache, tie, scale, R }
export function makeStick(o = {}) {
  const g = new THREE.Group(); const R = o.R || 0.42;
  const body = new THREE.Group(); body.position.y = 0.8; g.add(body);
  const outfitM = o.stripes ? toon('#ffffff', { map: stripes(...o.stripes) }) : toon(o.outfit || '#3f6fae');
  const torso = mesh(new THREE.CapsuleGeometry(0.19, 0.42, 6, 12), outfitM); torso.position.y = 0.33; torso.scale.set(1, 1, 0.8); body.add(torso);
  if (o.outfit2) { const vest = mesh(new THREE.CapsuleGeometry(0.195, 0.28, 4, 12), toon(o.outfit2)); vest.position.y = 0.36; vest.scale.set(1.03, 1, 0.84); body.add(vest);
    const opening = mesh(new THREE.BoxGeometry(0.1, 0.36, 0.05), outfitM); opening.position.set(0, 0.42, 0.155); body.add(opening); }
  if (o.apron) { const ap = mesh(new THREE.CylinderGeometry(0.2, 0.26, 0.55, 14, 1, true, -Math.PI * 0.42, Math.PI * 0.84), toon(o.apron, { side: THREE.DoubleSide })); ap.position.set(0, 0.12, 0.01); ap.scale.z = 0.85; body.add(ap);
    const tie = mesh(new THREE.TorusGeometry(0.195, 0.012, 4, 20), toon(o.apron)); tie.rotation.x = Math.PI / 2; tie.position.y = 0.38; tie.scale.z = 0.82; body.add(tie); }
  if (o.tie) { const t = mesh(new THREE.ConeGeometry(0.04, 0.22, 4), toon(o.tie)); t.rotation.x = Math.PI; t.position.set(0, 0.55, 0.17); body.add(t); }
  if (o.bowtie) { for (const sx of [-1, 1]) { const b = mesh(new THREE.ConeGeometry(0.035, 0.08, 4), toon(o.bowtie)); b.rotation.z = sx * Math.PI / 2; b.position.set(sx * 0.04, 0.65, 0.16); body.add(b); } }
  const neck = mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.14, 6), BLACK()); neck.position.y = 0.78; body.add(neck);
  const head = new THREE.Group(); head.position.y = 0.82 + R * 0.95; body.add(head);
  const skull = mesh(new THREE.SphereGeometry(R, 28, 20), toon('#ffffff', { emissive: '#ffffff', ei: 0.22 }), true, false); skull.scale.set(1, 0.97, 0.95); head.add(skull);
  const face = makeStickFace(R); head.add(face);
  if (o.top) addTop(head, R, o.top, o.topColor);
  if (o.mustache) { const m = mesh(new THREE.CapsuleGeometry(0.03, 0.17, 3, 8), BLACK()); m.rotation.z = Math.PI / 2; m.position.set(0, -0.06 * R, R * 0.98); head.add(m);
    for (const sx of [-1, 1]) { const tip = mesh(new THREE.CapsuleGeometry(0.018, 0.07, 3, 6), BLACK()); tip.position.set(sx * 0.13, -0.03 * R, R * 0.93); tip.rotation.z = sx * 0.9; head.add(tip); } }
  if (o.glasses) { const gm = BLACK(); for (const sx of [-1, 1]) { const r = mesh(new THREE.TorusGeometry(0.105 * R / 0.42, 0.014, 6, 18), gm, false, false); r.position.set(sx * 0.115, 0.04, R * 0.97); head.add(r); }
    const br = mesh(new THREE.CylinderGeometry(0.01, 0.01, 0.03, 4), gm, false, false); br.rotation.z = Math.PI / 2; br.position.set(0, 0.06, R * 0.99); head.add(br); }
  if (o.pocket) { const pk = mesh(new THREE.BoxGeometry(0.1, 0.1, 0.02), toon('#ffffff')); pk.position.set(0.09, 0.5, 0.15); body.add(pk); for (let i = 0; i < 3; i++) { const pen = mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.09, 4), toon(['#1d3f8a', '#b5262f', '#16121a'][i])); pen.position.set(0.06 + i * 0.028, 0.57, 0.165); body.add(pen); } }
  if (o.redNose) { const n = mesh(new THREE.SphereGeometry(0.06, 10, 8), toon('#e0484a')); n.position.set(0, -0.02, R * 1.0); head.add(n); }
  const pockets = [-1, 1].map(sx => { const pk = mesh(new THREE.SphereGeometry(0.07, 10, 8), toon('#f2ece0'), false, false); pk.scale.set(1, 1.3, 0.5); pk.position.set(sx * 0.21, 0.02, 0.06); pk.visible = false; body.add(pk); return pk; });
  const arms = [-1, 1].map(sx => { const a = stickLimb(0.62, 0.022, 0.05); a.position.set(sx * 0.2, 0.6, 0); a.rotation.z = sx * 0.12; body.add(a); a.userData.sx = sx; return a; });
  const legs = [-1, 1].map(sx => { const l = stickLimb(0.78, 0.024, 0.055, [1.2, 0.6, 2.0]); l.position.set(sx * 0.09, 0.8, 0); g.add(l); return l; });
  g.scale.setScalar(o.scale || 1);
  g.userData = { body, head, face, arms, legs, torso, pockets, R, base: o.scale || 1 };
  return g;
}

// pose: walk/run, arms [left, right] forward raise (rad), spreadL/R, elbow-free; head tilt/yaw; face
export function poseStick(p, f, st = {}) {
  const u = p.userData; const run = st.run ?? 0, walk = st.walk ?? 0; const ph = (st.ph ?? 0) + f * (run ? 0.55 : 0.3);
  const swing = Math.sin(ph) * (run * 0.9 + walk * 0.5);
  u.legs[0].rotation.set(swing, 0, 0); u.legs[1].rotation.set(-swing, 0, 0);
  const sit = st.sit ?? 0; if (sit) { u.legs[0].rotation.set(-1.25 + (st.kick ?? 0) * Math.sin(f * 0.3), 0, 0.05); u.legs[1].rotation.set(-1.25 - (st.kick ?? 0) * Math.sin(f * 0.3), 0, -0.05); }
  const bob = Math.abs(Math.cos(ph)) * (run * 0.1 + walk * 0.035) + (st.hop ?? 0) + Math.sin(f * 0.08 + (st.ph ?? 0)) * 0.006;
  const hip = sit ? sit : 0.8; u.body.position.y = hip + bob; u.legs.forEach(l => l.position.y = hip + bob);
  u.body.rotation.set(run * 0.22 + (st.lean ?? 0), st.twist ?? 0, st.sway ?? 0); u.pockets.forEach(k => k.visible = !!st.pockets);
  const [aL, aR] = st.arms || [0, 0];
  u.arms[0].rotation.set(-aL - swing * 1.1 * (run + walk), st.twistL ?? 0, 0.12 + (st.spreadL ?? 0));
  u.arms[1].rotation.set(-aR + swing * 1.1 * (run + walk), st.twistR ?? 0, -0.12 - (st.spreadR ?? 0));
  u.head.rotation.set(st.tilt ?? 0, st.yaw ?? 0, st.roll ?? 0);
  u.face.userData.set({ mouth: st.mouth || 'smile', blink: st.blink ?? 0, look: st.look || [0, 0], brow: st.brow ?? 0, eyeScale: st.eyeScale ?? 1 });
  const s = (st.s ?? 1) * u.base; p.scale.setScalar(s);
  if (st.squash) { u.body.scale.set(1 + st.squash, 1 - st.squash, 1 + st.squash); } else u.body.scale.set(1, 1, 1);
}
// world position of a hand (0 = left, 1 = right)
export function handPos(p, i) { p.updateMatrixWorld(true); return p.userData.arms[i].userData.end.getWorldPosition(new THREE.Vector3()); }
