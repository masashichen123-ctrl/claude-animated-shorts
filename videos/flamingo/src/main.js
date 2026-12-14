import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeLake, makeZoo, makeFlamingo, poseFlamingo, makeChick, poseChick, makeEgg, makeShrimp, makeCarrot, makeFoodBowl, makeShaker, makeStar, makeArrow, makeBubble, makeHeart, LAKE, ZOO, PINK, GREY, PALE, WATER_Y } from './sets.js';
import { SHOTS, DURATION } from './shots.js';

const q = new URLSearchParams(location.search);
const H = +(q.get('h') || 1920), W = Math.round(H * 9 / 16);
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
const SS = +(q.get('ss') || 1); renderer.setPixelRatio(1); renderer.setSize(W * SS, H * SS, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const pipe = new Pipeline(renderer, W * SS, H * SS);
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(45, W / H, 0.02, 3000);
const sky = makeSky(); scene.add(sky);
const FOG = new THREE.Fog('#d9b98a', 20, 80); scene.fog = FOG;
const sun = new THREE.DirectionalLight('#ffe2b0', 2.2); const SUN_DIR = new THREE.Vector3(0.7, 0.6, 0.3).normalize();
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0003; sun.shadow.normalBias = 0.02; sun.shadow.radius = 4;
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight('#ffe0b8', '#6a4a30', 1.0); scene.add(hemi);
const SKYC = { day: ['#3a78d0', '#7aaee6', '#e8f0fa'], warm: ['#4a86d0', '#9cc2ea', '#f8e2c4'], gold: ['#5a7ac8', '#f0a888', '#ffd8a0'], sunset: ['#3a4a9a', '#e88a6a', '#ffd08a'] };
const PRESETS = {
  gold: { sun: ['#ffd0a0', 2.6], dir: [-0.6, 0.35, -0.7], hemi: ['#ffe4cc', '#8a7a6a', 1.15], fog: ['#f6dcc6', 150, 1150], box: 30, sky: 'gold' },
  day: { sun: ['#fff2d8', 2.8], dir: [0.5, 0.7, 0.45], hemi: ['#d8e6ff', '#9a8a6a', 1.15], fog: ['#e2ecf6', 160, 1250], box: 30, sky: 'day' },
  warm: { sun: ['#ffe2b8', 2.6], dir: [0.55, 0.45, 0.7], hemi: ['#dfeaf8', '#8a7a50', 1.15], fog: ['#eee4d6', 150, 1150], box: 30, sky: 'warm' },
  sunset: { sun: ['#ffb070', 2.6], dir: [-0.7, 0.25, -0.65], hemi: ['#ffd0b0', '#6a5a7a', 1.05], fog: ['#f4c09a', 80, 460], box: 40, sky: 'sunset' },
};
function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; const su = sky.material.uniforms; su.sunDir.value.copy(SUN_DIR); const sc = SKYC[p.sky]; su.top.value.set(sc[0]); su.mid.value.set(sc[1]); su.hor.value.set(sc[2]); su.sunCol.value.set('#fff4d8');
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 400 }); sun.shadow.camera.updateProjectionMatrix(); }

await document.fonts.load(`900 100px "Nunito"`);
const lake = makeLake(), zoo = makeZoo();
const SETS = { lake, zoo }; Object.values(SETS).forEach(s => scene.add(s));

// ---------- cast ----------
const keeper = makeStick({ outfit: '#6a7a3a', top: 'cap', topColor: '#2a4a2a', glasses: true, pocket: true });
const kid = makeStick({ outfit: '#e85a8a', top: 'bob', topColor: '#3a2a1a', scale: 0.72 }), kid2 = makeStick({ outfit: '#2a8ad0', top: 'cap', topColor: '#f0c020', scale: 0.7 }), mom = makeStick({ outfit: '#f0b030', top: 'bob', topColor: '#8a4a2a' });
const sticks = [keeper, kid, kid2, mom];
const flock = Array.from({ length: 9 }, () => makeFlamingo(PINK)); const chicks = [makeChick(), makeChick()];
const cast = [...sticks, ...flock, ...chicks]; cast.forEach(c => scene.add(c));
// ---------- props ----------
const egg = makeEgg(); const shrimp = Array.from({ length: 12 }, () => makeShrimp()); const carrot = makeCarrot(), bowl = makeFoodBowl(), shaker = makeShaker();
const algae = Array.from({ length: 14 }, () => { const m = mesh(new THREE.SphereGeometry(0.035, 6, 5), toon('#5aa03a', { emissive: '#3a8020', ei: 0.3 }), false, false); scene.add(m); return m; });
const dust = Array.from({ length: 16 }, () => { const m = mesh(new THREE.SphereGeometry(0.025, 6, 5), toon('#f27a1a', { emissive: '#f06010', ei: 0.4 }), false, false); m.userData.noInk = true; scene.add(m); return m; });
[egg, ...shrimp, carrot, bowl, shaker].forEach(o => scene.add(o));
const ripples = Array.from({ length: 6 }, () => { const r = mesh(new THREE.RingGeometry(0.9, 1, 40), toon('#e8fbff', { emissive: '#ffffff', ei: 0.5, transparent: true }), false, false); r.rotation.x = -Math.PI / 2; r.userData.noInk = true; scene.add(r); return r; });
const bubble = makeBubble(); scene.add(bubble);
const stars = [0, 1, 2, 3, 4, 5].map(() => makeStar('#ffe14a')); stars.forEach(s => scene.add(s));
const sparkles = Array.from({ length: 10 }, () => makeStar('#ffffff')); sparkles.forEach(s => scene.add(s));
const rings = [0, 1, 2].map(() => { const r = mesh(new THREE.TorusGeometry(1, 0.08, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); r.userData.noInk = true; scene.add(r); return r; });
const arrows = [makeArrow('#ff3b2a', 1, 0.07), makeArrow('#ffd23a', 1, 0.07)]; arrows.forEach(a => scene.add(a));
const puffs = Array.from({ length: 12 }, () => mesh(new THREE.SphereGeometry(1, 10, 8), toon('#f4f4f4', { emissive: '#ffffff', ei: 0.3 }), false, false)); puffs.forEach(c => scene.add(c));
const hearts = [makeHeart(), makeHeart()]; hearts.forEach(h => scene.add(h));
const yearCards = ['YEAR 1', 'YEAR 2'].map((t, i) => { const c = document.createElement('canvas'); c.width = 320; c.height = 200; const g = c.getContext('2d'); g.fillStyle = '#fffaf0'; g.fillRect(0, 0, 320, 200); g.fillStyle = i ? '#f27a9a' : '#9a9aa2'; g.fillRect(0, 0, 320, 56); g.fillStyle = '#2a1a20'; g.font = '900 86px Nunito'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(t, 160, 132);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.name = 'ttxtyear' + i; const m = mesh(new THREE.PlaneGeometry(1.1, 0.69), toon('#ffffff', { map: tx, emissive: '#ffffff', ei: 0.15 }), false, false); scene.add(m); return m; });

const ctx = { THREE, scene, cam, preset, SETS, LAKE, ZOO, PINK, GREY, PALE, WATER_Y, lake, zoo, keeper, kid, kid2, mom, flock, chicks, cast, egg, shrimp, carrot, bowl, shaker, algae, dust, ripples, bubble, stars, sparkles, rings, arrows, puffs, hearts, yearCards,
  U, poseStick, handPos, poseFlamingo, poseChick };
const PROPS = [egg, ...shrimp, carrot, bowl, shaker, ...algae, ...dust, ...ripples, bubble, ...stars, ...sparkles, ...rings, ...arrows, ...puffs, ...hearts, ...yearCards];
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  sticks.forEach(c => c.scale.setScalar(c.userData.base));
  flock.forEach(b => b.userData.feather.color.set(PINK));
  egg.userData.top.position.set(0, 0.26, 0); egg.userData.top.rotation.set(0, 0, 0); egg.userData.cracks.forEach(c => c.visible = false);
  bowl.userData.food.color.set('#b88a5a');
}

// ---------- captions (one word at a time, 70% height) ----------
const CAPS = await (await fetch('./voice/captions.json')).json();
const outC = document.createElement('canvas'); outC.width = W; outC.height = H; outC.id = 'out'; document.body.appendChild(outC); const og = outC.getContext('2d');
function caption(f) { const t = f / 30; const c = CAPS.find(x => t >= x.s && t < x.e); if (!c) return; const s = H / 1920; const k = Math.min(1, (t - c.s) * 30 / 3); const sc = 1.18 - 0.18 * U.smooth(k);
  const fs = c.w.length > 11 ? 88 : 104;
  og.save(); og.translate(W / 2, H * 0.7); og.scale(sc, sc); og.font = `900 ${Math.round(fs * s)}px "Nunito"`; og.textAlign = 'center'; og.textBaseline = 'middle'; og.lineJoin = 'round'; og.miterLimit = 2;
  og.shadowColor = 'rgba(0,0,0,0.45)'; og.shadowBlur = 22 * s; og.shadowOffsetY = 8 * s; og.lineWidth = 22 * s; og.strokeStyle = '#000'; og.strokeText(c.w, 0, 0); og.shadowColor = 'transparent';
  og.fillStyle = '#ffffff'; og.fillText(c.w, 0, 0); og.restore(); }

function prep(f) {
  reset();
  let shot = SHOTS[SHOTS.length - 1]; for (const s of SHOTS) if (f >= s.a && f < s.b) { shot = s; break; }
  const look = shot.run(ctx, f, f - shot.a) || {};
  if (q.get('dbg')) { const [x, y, z, lx, ly, lz] = q.get('dbg').split(',').map(Number); cam.position.set(x, y, z); cam.up.set(0, 1, 0); cam.lookAt(lx, ly, lz); cam.fov = 40; look.aperture = 0; }
  for (const [k, s] of Object.entries(SETS)) s.visible = look.set === k;
  sky.position.copy(cam.position);
  if (look.shake) { const s = Math.sin(f * 2.3) * look.shake; cam.position.addScaledVector(new THREE.Vector3(1, 0.5, 0).applyQuaternion(cam.quaternion), s * 0.04); }
  const tgt = look.shadowAt || cam.position.clone().add(new THREE.Vector3(0, 0, -6).applyQuaternion(cam.quaternion));
  sun.target.position.copy(tgt); sun.position.copy(tgt).addScaledVector(SUN_DIR, 150);
  cam.updateProjectionMatrix();
  return look;
}
window.renderFrame = (f) => {
  const look = prep(f);
  if (q.get('caponly')) { og.clearRect(0, 0, W, H); caption(f); return true; }
  look.tint ??= '#ffffff'; look.sat ??= 1.12; pipe.render(scene, cam, look);
  og.imageSmoothingEnabled = true; og.imageSmoothingQuality = 'high'; og.drawImage(renderer.domElement, 0, 0, W, H); if (!q.get('nocap')) caption(f);
  return true;
};
window.__c = ctx; window.__x = { prep, scene, sky, sun, hemi, FOG, SUN_DIR, cam, SETS, W, H }; window.DURATION = DURATION; window.ready = true;
