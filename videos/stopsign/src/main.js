import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeTown, makeRail, makeRoom, makeCountry, makeSign, setFace, makeOldCar, makeFinCar, makeTrain, makeCar, rollWheels, makeStar, makeArrow, makeBubble, makeHeart, TOWN, RAIL, ROOM, COUNTRY, SRED, SYEL } from './sets.js';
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
const town = makeTown(), rail = makeRail(), room = makeRoom(), country = makeCountry();
const SETS = { town, rail, room, country }; Object.values(SETS).forEach(s => scene.add(s));

// ---------- cast ----------
const worker = makeStick({ outfit: '#8a5a3a', outfit2: '#3a4a6a', top: 'flatcap', topColor: '#4a3a2a', mustache: true });
const walker = makeStick({ outfit: '#3a3a44', top: 'bowler', topColor: '#1d1b24', tie: '#a82020' });
const chief = makeStick({ outfit: '#4a3a2e', outfit2: '#c8b898', bowtie: '#a82020', top: 'slick', topColor: '#6a6a6e', glasses: true, mustache: true });
const EXP = [['#3a3a44', 'fedora', '#4a3a2a', 1, 0], ['#5a4a3a', 'bowler', '#1d1b24', 0, 1], ['#2a3a4a', 'slick', '#2a1a12', 1, 0], ['#4a2a2a', 'fedora', '#2a2a30', 0, 1], ['#3a4a3a', 'buzz', '#8a8a8a', 1, 1], ['#2e2e3a', 'slick', '#6a4a2a', 0, 0]];
const engineers = EXP.map(([c, t, tc, gl, mu], i) => makeStick({ outfit: c, top: t, topColor: tc, glasses: !!gl, mustache: !!mu, tie: ['#a82020', '#2a4a8a', '#c8a040'][i % 3] }));
const painter = makeStick({ outfit: '#f2efe6', top: 'cap', topColor: '#c8141e' });
const drivers = [['#2a5a8a', 'cap', '#2a2a30'], ['#8a3a3a', 'slick', '#2a1a12'], ['#3a6a3a', 'fedora', '#3a2a1a'], ['#6a4a8a', 'bob', '#a85a2a'], ['#c8782a', 'buzz', '#3a2a1a']].map(([c, t, tc], i) => makeStick({ outfit: c, top: t, topColor: tc, glasses: i === 1 }));
const kid = makeStick({ outfit: '#e8a020', top: 'cap', topColor: '#2a6ad0', scale: 0.72 });
const cast = [worker, walker, chief, ...engineers, painter, ...drivers, kid]; cast.forEach(c => scene.add(c));
// ---------- props ----------
const oldCar = makeOldCar(), oldCar2 = makeOldCar('#3a2a22'), finCar = makeFinCar('#7ac8c0'), finCar2 = makeFinCar('#e8a0a8');
const cars = ['#2a6ab8', '#d8d4cc', '#3a8a4a', '#c8302a', '#e8b020'].map(c => makeCar(c)); const openCar = makeCar('#e86a2a', true);
const train = makeTrain();
const square = makeSign({ kind: 'square', bg: '#f6f4ee', fg: '#141414', text: 'STOP', size: 0.95, h: 2.35, k: 'sq' });
const ysign = makeSign({ kind: 'oct', bg: SYEL, fg: '#141414', text: 'STOP', size: 0.95, h: 2.35, k: 'y' });
const loose = makeSign({ kind: 'oct', bg: SRED, fg: '#ffffff', text: 'STOP', size: 1.0, h: 0, post: false, k: 'loose' });
const fade1 = makeSign({ kind: 'oct', bg: '#d8605a', fg: '#fff4f0', text: 'STOP', size: 0.95, h: 2.35, k: 'f1' }), fade2 = makeSign({ kind: 'oct', bg: '#eab4ae', fg: '#fffaf6', text: 'STOP', size: 0.95, h: 2.35, k: 'f2' });
const vehicles = [oldCar, oldCar2, finCar, finCar2, ...cars, openCar, train]; vehicles.forEach(o => scene.add(o)); [square, ysign, loose, fade1, fade2].forEach(o => scene.add(o));
const hammer = new THREE.Group(); { const h = mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.5, 8), toon('#a87a4a')); h.position.y = 0.25; hammer.add(h); const hd = mesh(new THREE.BoxGeometry(0.2, 0.08, 0.08), toon('#4a4a50')); hd.position.y = 0.5; hammer.add(hd); } scene.add(hammer);
const roller = new THREE.Group(); { const h = mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.7, 8), toon('#a87a4a')); h.position.y = 0.35; roller.add(h); const r = mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.36, 12), toon(SRED)); r.rotation.z = Math.PI / 2; r.position.y = 0.72; roller.add(r); } scene.add(roller);
const sunFace = new THREE.Group(); { const m = toon('#ffd23a', { emissive: '#ffc020', ei: 0.9 }); const d = mesh(new THREE.SphereGeometry(0.9, 20, 14), m, false, false); d.scale.z = 0.4; sunFace.add(d); for (let i = 0; i < 10; i++) { const ray = mesh(new THREE.ConeGeometry(0.16, 0.55, 6), m, false, false); const a = i / 10 * Math.PI * 2; ray.position.set(Math.cos(a) * 1.25, Math.sin(a) * 1.25, 0); ray.rotation.z = a - Math.PI / 2; sunFace.add(ray); }
  const blk = toon('#16121a'); for (const sx of [-1, 1]) { const e = mesh(new THREE.SphereGeometry(0.09, 8, 6), blk, false, false); e.position.set(sx * 0.28, 0.15, 0.36); sunFace.add(e); } const sm = mesh(new THREE.TorusGeometry(0.28, 0.05, 6, 14, Math.PI), blk, false, false); sm.rotation.z = Math.PI; sm.position.set(0, -0.12, 0.36); sunFace.add(sm); } scene.add(sunFace);
const bubble = makeBubble(); scene.add(bubble);
const stars = [0, 1, 2, 3, 4, 5].map(() => makeStar('#ffe14a')); stars.forEach(s => scene.add(s));
const sparkles = Array.from({ length: 10 }, () => makeStar('#ffffff')); sparkles.forEach(s => scene.add(s));
const rings = [0, 1, 2].map(() => { const r = mesh(new THREE.TorusGeometry(1, 0.08, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); r.userData.noInk = true; scene.add(r); return r; });
// octagon outline ring (8 sides)
const octRing = mesh(new THREE.TorusGeometry(1, 0.06, 6, 8), toon('#ffd23a', { emissive: '#ffd23a', ei: 1.2 }), false, false); octRing.userData.noInk = true; scene.add(octRing);
const arrows = [makeArrow('#ff3b2a', 1, 0.07), makeArrow('#ffd23a', 1, 0.07)]; arrows.forEach(a => scene.add(a));
const puffs = Array.from({ length: 12 }, () => mesh(new THREE.SphereGeometry(1, 10, 8), toon('#f4f4f4', { emissive: '#ffffff', ei: 0.3 }), false, false)); puffs.forEach(c => scene.add(c));
const hearts = [makeHeart(), makeHeart()]; hearts.forEach(h => scene.add(h));
// number cards 1..8 for counting corners
const nums = Array.from({ length: 8 }, (_, i) => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.fillStyle = '#ffd23a'; g.beginPath(); g.arc(64, 64, 60, 0, 7); g.fill(); g.lineWidth = 8; g.strokeStyle = '#141414'; g.stroke(); g.fillStyle = '#141414'; g.font = '900 80px Nunito'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(i + 1), 64, 70);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.name = 'ttxtnum' + i; const m = mesh(new THREE.PlaneGeometry(0.3, 0.3), toon('#ffffff', { map: t, transparent: true, emissive: '#ffffff', ei: 0.3 }), false, false); m.userData.noInk = true; scene.add(m); return m; });

const ctx = { THREE, scene, cam, preset, SETS, TOWN, RAIL, ROOM, COUNTRY, SRED, SYEL, town, rail, room, country, worker, walker, chief, engineers, painter, drivers, kid, cast, oldCar, oldCar2, finCar, finCar2, cars, openCar, train, square, ysign, loose, fade1, fade2, hammer, roller, sunFace, bubble, stars, sparkles, rings, octRing, arrows, puffs, hearts, nums,
  U, poseStick, handPos, rollWheels };
const PROPS = [...vehicles, square, ysign, loose, fade1, fade2, hammer, roller, sunFace, bubble, ...stars, ...sparkles, ...rings, octRing, ...arrows, ...puffs, ...hearts, ...nums];
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  cast.forEach(c => c.scale.setScalar(c.userData.base));
  town.userData.sign.visible = true; town.userData.sign2.visible = true;
  room.userData.cards.forEach(c => { c.visible = true; c.scale.setScalar(1); });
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
