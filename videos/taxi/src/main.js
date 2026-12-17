import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeCity, makeLot, makeCampus, makeOldCab, makeTaxi, paintCab, makeCar, rollWheels, makeStar, makeArrow, makeBubble, makeHeart, CITY, LOT, CAMPUS, CABY } from './sets.js';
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
const SKYC = { day: ['#3a78d0', '#7aaee6', '#e8f0fa'], old: ['#7a96b8', '#b8c4cc', '#efe4cc'], warm: ['#4a86d0', '#9cc2ea', '#f6e6c8'], sunset: ['#3a4a9a', '#e88a6a', '#ffd08a'] };
const PRESETS = {
  day: { sun: ['#fff2d8', 2.8], dir: [0.5, 0.7, 0.45], hemi: ['#d8e6ff', '#8a8a6a', 1.15], fog: ['#e4eef8', 90, 480], box: 30, sky: 'day' },
  old: { sun: ['#ffe8c4', 2.5], dir: [0.6, 0.6, 0.5], hemi: ['#ece2cc', '#7a6a50', 1.2], fog: ['#efe4cc', 70, 420], box: 30, sky: 'old' },
  warm: { sun: ['#ffe2b8', 2.6], dir: [0.55, 0.45, 0.7], hemi: ['#dfeaf8', '#8a7a50', 1.15], fog: ['#f0e6d0', 70, 440], box: 30, sky: 'warm' },
  hot: { sun: ['#fff0c8', 3.2], dir: [0.3, 0.9, 0.3], hemi: ['#fff0d8', '#a08a60', 1.2], fog: ['#f8ecd0', 90, 480], box: 30, sky: 'warm' },
  sunset: { sun: ['#ffb070', 2.6], dir: [-0.7, 0.25, 0.65], hemi: ['#ffd0b0', '#6a5a7a', 1.05], fog: ['#f4c09a', 70, 420], box: 36, sky: 'sunset' },
  room: { sun: ['#ffd8a0', 2.0], dir: [-0.6, 0.6, 0.55], hemi: ['#f4e2c8', '#5a3a26', 1.2], fog: ['#c8a878', 60, 400], box: 12, sky: 'day' },
};
function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; const su = sky.material.uniforms; su.sunDir.value.copy(SUN_DIR); const sc = SKYC[p.sky]; su.top.value.set(sc[0]); su.mid.value.set(sc[1]); su.hor.value.set(sc[2]); su.sunCol.value.set('#fff4d8');
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 400 }); sun.shadow.camera.updateProjectionMatrix(); }

await document.fonts.load(`900 100px "Nunito"`);
const city = makeCity(), lot = makeLot(), campus = makeCampus();
const SETS = { city, lot, campus }; Object.values(SETS).forEach(s => scene.add(s));

// ---------- cast ----------
const hertz = makeStick({ outfit: '#2a3040', top: 'fedora', topColor: '#3a2e26', mustache: true, tie: '#b8241e' });
const prof = makeStick({ outfit: '#6a5a44', outfit2: '#d8ccb0', top: 'slick', topColor: '#8a8a8e', glasses: true, bowtie: '#2a4a8a' });
const rider = makeStick({ outfit: '#c8486a', top: 'bob', topColor: '#4a2a1a' });
const rider2 = makeStick({ outfit: '#2a7a8a', top: 'bowler', topColor: '#1d1b24', tie: '#e0a020' });
const painter = makeStick({ outfit: '#e8e2d4', top: 'cap', topColor: '#3a5a8a' });
const rival = makeStick({ outfit: '#5a2a2a', top: 'bowler', topColor: '#1d1b24', mustache: true, bowtie: '#f0b020' });
const cop = makeStick({ outfit: '#2a3a6a', top: 'cap', topColor: '#1e2a4a', tie: '#1e2a4a' });
const students = [['#3a5a8a', 'cap', '#8a2a2a'], ['#8a6a3a', 'bob', '#2a1a12'], ['#4a6a3a', 'buzz', '#3a2a1a']].map(([c, t, tc]) => makeStick({ outfit: c, top: t, topColor: tc, scale: 0.9 }));
const walkers = [['#7a3a5a', 'fedora', '#2a2a30'], ['#3a6a5a', 'bob', '#a85a2a'], ['#6a6a3a', 'flatcap', '#4a3a2a'], ['#2a4a7a', 'slick', '#2a1a12'], ['#a84a2a', 'bowler', '#1d1b24']].map(([c, t, tc]) => makeStick({ outfit: c, top: t, topColor: tc }));
const drivers = [0, 1, 2, 3, 4, 5].map(i => makeStick({ outfit: ['#2a2a30', '#3a2a22', '#2a3a2a', '#3a3040', '#2a2a40', '#40302a'][i], top: i % 2 ? 'flatcap' : 'cap', topColor: '#2a2a30' }));
const cast = [hertz, prof, rider, rider2, painter, rival, cop, ...students, ...walkers, ...drivers]; cast.forEach(c => scene.add(c));
// ---------- vehicles ----------
const OLD = ['#b8241e', '#2e6a3e', '#1e1e22', '#7a2a1e', '#2a4a3a', '#3a2a22', '#1e2a3a', '#4a1e22'];
const old = OLD.map((c, i) => makeOldCab(c, { roof: i % 3 !== 2, sign: i < 2 ? 'TAXI' : null, signBg: '#f4ecd8' }));   // 1907 traffic: red + green cabs among dark cars
const used = ['#6a6a6e', '#5a4a3e', '#4a5a5e', '#6a5a4a', '#3e4a3e', '#5e5a6a', '#4a4a52', '#6a604e'].map(c => makeOldCab(c, {}));   // the lot: drab traded-in cars (repainted to yellow later)
const yc = [0, 1, 2, 3, 4, 5].map(() => makeOldCab(CABY, { sign: 'YELLOW CAB', check: true, trim: '#1a1a1a' }));
const rivalCab = makeOldCab('#2a3a6a', { sign: 'CAB', signBg: '#f4ecd8' });
const taxis = [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => makeTaxi(CABY, { number: ['1A23', '4B67', '2C90', '7D11', '5E42', '3F08', '9G55', '6H31', '8J74'][i] }));
const fake = makeTaxi('#8a8e96', { check: false, text: 'TAXI' });
const cars = ['#2a6ab8', '#d8d4cc', '#3a8a4a', '#c8302a'].map(c => makeCar(c));
const vehicles = [...old, ...used, ...yc, rivalCab, ...taxis, fake, ...cars]; vehicles.forEach(o => scene.add(o));
// ---------- props / effects ----------
const roller = new THREE.Group(); { const h = mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.8, 8), toon('#a87a4a')); h.position.y = 0.4; roller.add(h); const r = mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.42, 12), toon(CABY)); r.rotation.z = Math.PI / 2; r.position.y = 0.82; roller.add(r); } scene.add(roller);
const bucket = new THREE.Group(); { const b = mesh(new THREE.CylinderGeometry(0.22, 0.18, 0.4, 14), toon('#b8bcc4')); b.position.y = 0.2; bucket.add(b); const p = mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.02, 14), toon(CABY, { emissive: CABY, ei: 0.15 }), false, false); p.position.y = 0.36; bucket.add(p); } scene.add(bucket);
const whistle = mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.12, 8), toon('#c8a040', { emissive: '#6a4a10', ei: 0.3 })); scene.add(whistle);
const scroll = new THREE.Group(); { const c = document.createElement('canvas'); c.width = 512; c.height = 640; const q = c.getContext('2d'); q.fillStyle = '#f4ead0'; q.fillRect(0, 0, 512, 640); q.strokeStyle = '#7a5a2a'; q.lineWidth = 10; q.strokeRect(14, 14, 484, 612); q.fillStyle = '#2a1a10'; q.textAlign = 'center'; q.font = '900 52px Georgia'; q.fillText('CITY LAW', 256, 110); q.font = '700 40px Georgia'; q.fillText('1967', 256, 170); q.font = '700 44px Georgia'; ['ALL LICENSED', 'CABS MUST', 'BE YELLOW'].forEach((l, i) => q.fillText(l, 256, 290 + i * 70)); q.fillStyle = '#b8241e'; q.beginPath(); q.arc(400, 540, 52, 0, 7); q.fill();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.name = 'ttxtlaw'; const m = mesh(new THREE.PlaneGeometry(1.6, 2.0), toon('#ffffff', { map: t, emissive: '#ffffff', ei: 0.15, side: THREE.DoubleSide }), false, false); scroll.add(m); for (const y of [1.02, -1.02]) { const r = mesh(new THREE.CylinderGeometry(0.07, 0.07, 1.75, 10), toon('#c8a060')); r.rotation.z = Math.PI / 2; r.position.y = y; scroll.add(r); } } scene.add(scroll);
const bubble = makeBubble(); scene.add(bubble);
const stars = [0, 1, 2, 3, 4, 5].map(() => makeStar('#ffe14a')); stars.forEach(s => scene.add(s));
const sparkles = Array.from({ length: 12 }, () => makeStar('#ffffff')); sparkles.forEach(s => scene.add(s));
const rings = [0, 1, 2].map(() => { const r = mesh(new THREE.TorusGeometry(1, 0.08, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); r.userData.noInk = true; scene.add(r); return r; });
const arrows = [makeArrow('#ff3b2a', 1, 0.07), makeArrow('#ffd23a', 1, 0.07)]; arrows.forEach(a => scene.add(a));
const puffs = Array.from({ length: 12 }, () => mesh(new THREE.SphereGeometry(1, 10, 8), toon('#f4f4f4', { emissive: '#ffffff', ei: 0.3 }), false, false)); puffs.forEach(c => scene.add(c));
const hearts = [makeHeart(), makeHeart()]; hearts.forEach(h => scene.add(h));
const qmark = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const q = c.getContext('2d'); q.font = '900 230px Nunito'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineWidth = 22; q.strokeStyle = '#141414'; q.strokeText('?', 128, 140); q.fillStyle = '#ff4a3a'; q.fillText('?', 128, 140); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.name = 'ttxtq'; const m = mesh(new THREE.PlaneGeometry(1, 1), toon('#ffffff', { map: t, transparent: true, emissive: '#ffffff', ei: 0.3 }), false, false); m.userData.noInk = true; scene.add(m); return m; })();

const ctx = { THREE, scene, cam, preset, SETS, CITY, LOT, CAMPUS, CABY, city, lot, campus, hertz, prof, rider, rider2, painter, rival, cop, students, walkers, drivers, cast, old, used, yc, rivalCab, taxis, fake, cars,
  roller, bucket, whistle, scroll, bubble, stars, sparkles, rings, arrows, puffs, hearts, qmark, U, poseStick, handPos, rollWheels, paintCab };
const PROPS = [...vehicles, roller, bucket, whistle, scroll, bubble, ...stars, ...sparkles, ...rings, ...arrows, ...puffs, ...hearts, qmark];
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  cast.forEach(c => c.scale.setScalar(c.userData.base));
  used.forEach(o => paintCab(o, o.userData.orig));
  lot.userData.board.visible = true; lot.userData.board2.visible = false; city.userData.lights.visible = true; city.userData.planters[0].visible = true;
  campus.userData.boards.forEach(b => { b.userData.m.emissiveIntensity = 0; b.userData.m.color.set(b.userData.col); b.scale.setScalar(1); });
}
used.forEach(o => o.userData.orig = '#' + o.userData.body.color.getHexString());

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
