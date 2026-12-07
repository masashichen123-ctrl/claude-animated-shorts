import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeCity, makeHardware, makeFactory, makeModern, makeHorse, poseHorse, makeWagon, spinWheels, makeModelT, makeTruck, flashTruck, rollTruck, makeSiren, makeLightbar, makeX, makeHandBell, makeBrush, makeCan, makeBody, makeStar, makeArrow, CITY, HW, FAC, MOD } from './sets.js';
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
const SKY = { day: ['#3a78d0', '#7aaee6', '#f2e2c4'], dusk: ['#0a1430', '#1a2a5a', '#3a3a6a'] };
const PRESETS = {
  street: { sun: ['#ffdcaa', 2.6], dir: [-0.5, 0.62, 0.6], hemi: ['#cfe0ff', '#7a5a40', 1.0], fog: ['#d8c8b0', 40, 220], box: 24, sky: 'day' },
  wide: { sun: ['#ffdcaa', 2.6], dir: [-0.5, 0.62, 0.6], hemi: ['#cfe0ff', '#7a5a40', 1.0], fog: ['#d8c8b0', 60, 320], box: 60, sky: 'day' },
  close: { sun: ['#ffdcaa', 2.6], dir: [-0.5, 0.62, 0.6], hemi: ['#cfe0ff', '#7a5a40', 1.0], fog: ['#d8c8b0', 40, 220], box: 6, sky: 'day' },
  store: { sun: ['#ffd8a0', 2.0], dir: [-0.3, 0.55, 0.8], hemi: ['#f4e2c8', '#5a3a26', 0.75], fog: ['#b89a78', 12, 40], box: 10, sky: 'day' },
  factory: { sun: ['#fff0d8', 1.6], dir: [0.2, 0.6, 0.8], hemi: ['#e8e4dc', '#5a4a40', 1.1], fog: ['#b8a898', 15, 60], box: 16, sky: 'day' },
  modern: { sun: ['#fff2d8', 2.5], dir: [0.45, 0.6, 0.6], hemi: ['#cfe4ff', '#6a6a6a', 1.1], fog: ['#dfe4ea', 60, 300], box: 30, sky: 'day' },
  night: { sun: ['#7a90c8', 0.35], dir: [0.3, 0.7, 0.5], hemi: ['#2a3a6a', '#0a0a14', 0.35], fog: ['#0c1430', 30, 160], box: 24, sky: 'dusk' },
};
function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; const su = sky.material.uniforms; su.sunDir.value.copy(SUN_DIR); const sc = SKY[p.sky]; su.top.value.set(sc[0]); su.mid.value.set(sc[1]); su.hor.value.set(sc[2]); su.sunCol.value.set(name === 'night' ? '#000000' : '#fff4d8');
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 400 }); sun.shadow.camera.updateProjectionMatrix();
  modern.userData.lamps.forEach(l => l.intensity = name === 'night' ? 22 : 0); }

const city = makeCity(), hardware = makeHardware(), factory = makeFactory(), modern = makeModern();
const SETS = { city, hardware, factory, modern }; Object.values(SETS).forEach(s => scene.add(s));
renderer.localClippingEnabled = true;

// ---------- cast ----------
const arthur = makeStick({ outfit: '#2a3a6a', top: 'helmet', topColor: '#1d1b20', mustache: true, tie: '#d8b040' });
const crew = [0, 1].map(i => makeStick({ outfit: '#34467a', top: 'helmet', topColor: '#1d1b20', mustache: i === 1 }));
const DRV = [['#2a2a30', 'bowler', '#1d1b24'], ['#4a3a2a', 'cap', '#3a3a30'], ['#3a3a4a', 'tophat', '#1d1b24'], ['#5a4a3a', 'bowler', '#2a2420']];
const drivers = DRV.map(([c, t, tc], i) => makeStick({ outfit: c, top: t, topColor: tc, mustache: i % 2 === 0, glasses: i === 3 }));
const PED = [['#6e3a2a', 'bowler', '#2a2420'], ['#4a5a3a', 'cap', '#3a3a30'], ['#8a6a4a', 'tophat', '#1d1b24'], ['#5a4a6a', 'slick', '#1b1512'], ['#2a4a5a', 'bowler', '#1d1b24'], ['#7a2a3a', 'cap', '#3a2a20']];
const peds = PED.map(([c, t, tc], i) => makeStick({ outfit: c, top: t, topColor: tc, tie: i % 2 ? '#e8c06a' : '#7a1e24', mustache: i === 2 }));
const clerk = makeStick({ outfit: '#e8dcc0', apron: '#2a4a2a', bowtie: '#7a1e24', top: 'slick', topColor: '#3a2a1a', glasses: true });
const pros = [0, 1, 2].map(i => makeStick({ outfit: '#3a3a40', outfit2: '#d8a830', top: 'helmet', topColor: i ? '#f4f0e6' : '#1d1b20' }));
const cast = [arthur, ...crew, ...drivers, ...peds, clerk, ...pros]; cast.forEach(c => scene.add(c));
// ---------- props ----------
const horses = [makeHorse('#7a4a2a', '#2a1a12'), makeHorse('#5a3420', '#1d140e')]; horses.forEach(h => scene.add(h));
const wagonWood = makeWagon(null), wagonRed = makeWagon('#d81e1e'); scene.add(wagonWood, wagonRed);
const paintPlane = new THREE.Plane(new THREE.Vector3(0, 0, -1), 0); wagonRed.traverse(o => { if (o.isMesh) { o.material = o.material.clone(); o.material.clippingPlanes = [paintPlane]; } });
const cars = Array.from({ length: 22 }, () => makeModelT()); cars.forEach(c => scene.add(c));
const trucks = [makeTruck('#c81e1e'), makeTruck('#c81e1e'), makeTruck('#c81e1e'), makeTruck('#c8f028', true)]; trucks.forEach(t => scene.add(t));
const siren = makeSiren(), lightbar = makeLightbar(), xs = [makeX(), makeX()], handBell = makeHandBell(), brush = makeBrush(); scene.add(siren, lightbar, ...xs, handBell, brush);
const redCan = makeCan('#e01818', '#f4e8c8', 1); scene.add(redCan);
const bodies = ['#d81e1e', '#2f5ab8', '#141416'].map(c => makeBody(c)); bodies.forEach(b => scene.add(b));
const drips = Array.from({ length: 12 }, (_, i) => { const d = mesh(new THREE.SphereGeometry(0.05, 8, 6), toon(i < 6 ? '#d81e1e' : '#2f5ab8', { emissive: i < 6 ? '#d81e1e' : '#2f5ab8', ei: 0.3 }), false, false); d.scale.set(1, 1.5, 1); scene.add(d); return d; });
const star = makeStar(); scene.add(star); const stars = [0, 1, 2, 3, 4, 5].map(() => makeStar('#ffe14a')); stars.forEach(s => scene.add(s));
const rings = [0, 1].map(() => { const r = mesh(new THREE.TorusGeometry(1, 0.08, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); r.userData.noInk = true; scene.add(r); return r; });
const arrows = [makeArrow('#ff3b2a', 1, 0.07), makeArrow('#ffd23a', 1, 0.07)]; arrows.forEach(a => scene.add(a));
const puffs = Array.from({ length: 10 }, () => mesh(new THREE.SphereGeometry(1, 10, 8), toon('#e8dcc0', { emissive: '#ffffff', ei: 0.2 }), false, false)); puffs.forEach(c => scene.add(c));
const glow = mesh(new THREE.SphereGeometry(1, 20, 14), toon('#ff4020', { emissive: '#ff3010', ei: 1.4, transparent: true, opacity: 0.25, depthWrite: false }), false, false); glow.userData.noInk = true; scene.add(glow);

const ctx = { rollTruck, THREE, scene, cam, preset, SETS, CITY, HW, FAC, MOD, arthur, crew, drivers, peds, clerk, pros, cast, horses, wagonWood, wagonRed, paintPlane, cars, trucks, siren, lightbar, xs, handBell, brush, redCan, bodies, drips, star, stars, rings, arrows, puffs, glow, U, poseStick, handPos, poseHorse, spinWheels, flashTruck };
const PROPS = [...horses, wagonWood, wagonRed, ...cars, ...trucks, siren, lightbar, ...xs, handBell, brush, redCan, ...bodies, ...drips, star, ...stars, ...rings, ...arrows, ...puffs, glow];
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  cast.forEach(c => c.scale.setScalar(c.userData.base)); paintPlane.normal.set(0, 0, -1); paintPlane.constant = 1e5;
  factory.userData.hands.forEach(h => h.rotation.z = 0);
}

// ---------- captions (one word at a time, 70% height) ----------
const CAPS = await (await fetch('./voice/captions.json')).json();
const outC = document.createElement('canvas'); outC.width = W; outC.height = H; outC.id = 'out'; document.body.appendChild(outC); const og = outC.getContext('2d');
await document.fonts.load(`900 100px "Nunito"`);
function caption(f) { const t = f / 30; const c = CAPS.find(x => t >= x.s && t < x.e); if (!c) return; const s = H / 1920; const k = Math.min(1, (t - c.s) * 30 / 3); const sc = 1.18 - 0.18 * U.smooth(k);
  const fs = c.w.length > 11 ? 88 : 104;
  og.save(); og.translate(W / 2, H * 0.7); og.scale(sc, sc); og.font = `900 ${Math.round(fs * s)}px "Nunito"`; og.textAlign = 'center'; og.textBaseline = 'middle'; og.lineJoin = 'round'; og.miterLimit = 2;
  og.shadowColor = 'rgba(0,0,0,0.45)'; og.shadowBlur = 22 * s; og.shadowOffsetY = 8 * s; og.lineWidth = 22 * s; og.strokeStyle = '#000'; og.strokeText(c.w, 0, 0); og.shadowColor = 'transparent';
  og.fillStyle = '#ffffff'; og.fillText(c.w, 0, 0); og.restore(); }

window.renderFrame = (f) => {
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
  pipe.render(scene, cam, look);
  og.imageSmoothingEnabled = true; og.imageSmoothingQuality = 'high'; og.drawImage(renderer.domElement, 0, 0, W, H); if (!q.get('nocap')) caption(f);
  return true;
};
window.__c = ctx; window.DURATION = DURATION; window.ready = true;
