import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeStreet, makeRoom, makeBus, makeCar, busLights, busDoor, busArm, rollWheels, makeBackpack, makeBubble, makeStar, makeArrow, makeHeart, STREET, ROOM, CHIPS, CHIP, BUSY } from './sets.js';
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
const SKYC = { winter: ['#5a88c0', '#a8c4e0', '#e8eef4'], fog: ['#b4c0cc', '#c8d0d8', '#dfe3e8'], dawn: ['#3a4a8a', '#f0a070', '#ffd6a0'], dusk: ['#1a1a48', '#6a4a8a', '#f08a6a'], day: ['#3a78d0', '#7aaee6', '#e8f0fa'], haze: ['#6f93c2', '#adc4de', '#e2e9f1'] };
// fog: [colour, near, far] — Blender applies the same linear fog in compose from the depth pass
const PRESETS = {
  morning: { sun: ['#ffe6c4', 2.4], dir: [0.6, 0.35, 0.7], hemi: ['#dfe8f6', '#c8ccd4', 1.3], fog: ['#dde5ee', 30, 240], box: 30, sky: 'haze' },
  foggy: { sun: ['#fff0dc', 1.4], dir: [0.5, 0.5, 0.7], hemi: ['#e4eaf2', '#c8ccd4', 1.55], fog: ['#d2d9e2', 9, 75], box: 30, sky: 'fog' },
  clear: { sun: ['#fff0d0', 2.8], dir: [0.6, 0.55, 0.6], hemi: ['#d8e6ff', '#c8c8c8', 1.2], fog: ['#dfe8f2', 60, 400], box: 30, sky: 'winter' },
  dawn: { sun: ['#ffb070', 2.6], dir: [-0.8, 0.22, 0.5], hemi: ['#ffd8b8', '#7a6a8a', 1.05], fog: ['#f4c8a0', 40, 260], box: 30, sky: 'dawn' },
  thick: { sun: ['#fff0dc', 1.2], dir: [0.5, 0.5, 0.7], hemi: ['#e8ecf2', '#c8ccd4', 1.6], fog: ['#d4dae2', 3, 30], box: 30, sky: 'fog' },
  dusk: { sun: ['#ff9a70', 1.6], dir: [0.8, 0.12, -0.5], hemi: ['#a890d0', '#4a3a5a', 0.9], fog: ['#8a70a8', 30, 220], box: 30, sky: 'dusk' },
  room: { sun: ['#ffd8a0', 2.0], dir: [-0.7, 0.5, 0.5], hemi: ['#f4e2c8', '#5a3a26', 1.15], fog: ['#c8a878', 60, 400], box: 12, sky: 'day' },
};
function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; const su = sky.material.uniforms; su.sunDir.value.copy(SUN_DIR); const sc = SKYC[p.sky]; su.top.value.set(sc[0]); su.mid.value.set(sc[1]); su.hor.value.set(sc[2]); su.sunCol.value.set('#fff4d8');
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 400 }); sun.shadow.camera.updateProjectionMatrix(); }

await document.fonts.load(`900 100px "Nunito"`);
const street = makeStreet(), room = makeRoom();
const SETS = { street, room }; Object.values(SETS).forEach(s => scene.add(s));

// ---------- cast ----------
const maya = makeStick({ outfit: '#8a4ac8', top: 'beanie', topColor: '#e8486a', scale: 0.8 });
const cyr = makeStick({ outfit: '#4a3a2e', outfit2: '#c8b898', bowtie: '#a82020', top: 'slick', topColor: '#9a9a9e', glasses: true, mustache: true });
const EXP = [['#3a3a44', 'fedora', '#4a3a2a', 1, 0], ['#5a4a3a', 'bowler', '#1d1b24', 0, 1], ['#2a3a4a', 'slick', '#2a1a12', 1, 0], ['#4a2a2a', 'fedora', '#2a2a30', 0, 1], ['#3a4a3a', 'buzz', '#8a8a8a', 1, 1], ['#2e2e3a', 'slick', '#6a4a2a', 0, 0], ['#5a5a62', 'fedora', '#3a2a1a', 0, 1], ['#4a3a50', 'bowler', '#2a2a30', 1, 0]];
const experts = EXP.map(([c, t, tc, gl, mu], i) => makeStick({ outfit: c, top: t, topColor: tc, glasses: !!gl, mustache: !!mu, tie: ['#a82020', '#2a4a8a', '#c8a040'][i % 3] }));
const driver = makeStick({ outfit: '#3a6a8a', top: 'cap', topColor: '#2a2a30' });
const busDriver = makeStick({ outfit: '#5a7a4a', top: 'cap', topColor: '#1e3a6a', glasses: true });
const DRV = [['#8a3a3a', 'slick', '#2a1a12'], ['#3a5a7a', 'buzz', '#3a2a1a'], ['#6a6a3a', 'cap', '#2a2a30'], ['#5a3a6a', 'slick', '#a87a4a'], ['#2a5a4a', 'cap', '#c83a3a'], ['#7a5a3a', 'buzz', '#1b1512']];
const drivers = DRV.map(([c, t, tc], i) => makeStick({ outfit: c, top: t, topColor: tc, glasses: i % 3 === 1 }));
const kids = [['#2a8ad0', 'beanie', '#f0c020'], ['#3aa060', 'beanie', '#2a4a8a'], ['#e86a2a', 'cap', '#2a2a30']].map(([c, t, tc]) => makeStick({ outfit: c, top: t, topColor: tc, scale: 0.78 }));
const cast = [maya, cyr, ...experts, driver, busDriver, ...drivers, ...kids]; cast.forEach(c => scene.add(c));
// ---------- props ----------
const bus = makeBus(), bus2 = makeBus(); scene.add(bus, bus2);
const CARC = ['#8a9098', '#5a5e66', '#b8bcc2', '#3a3e46', '#9a9690', '#c81e1e', '#2a4a7a', '#6a7078'];
const cars = CARC.map(c => makeCar(c)); cars.forEach(c => scene.add(c));
const openCars = ['#3a6a9a', '#8a9098', '#c8c0b0'].map(c => makeCar(c, true)); openCars.forEach(c => scene.add(c));
const backpack = makeBackpack('#2a8ad0'); scene.add(backpack);
const bubble = makeBubble(); scene.add(bubble);
const thinkSun = new THREE.Group(); { const m = toon('#ffd23a', { emissive: '#ffc020', ei: 0.6 }); const d = mesh(new THREE.SphereGeometry(0.32, 18, 12), m, false, false); d.scale.z = 0.4; thinkSun.add(d); for (let i = 0; i < 8; i++) { const ray = mesh(new THREE.ConeGeometry(0.06, 0.2, 6), m, false, false); const a = i / 8 * Math.PI * 2; ray.position.set(Math.cos(a) * 0.45, Math.sin(a) * 0.45, 0); ray.rotation.z = a - Math.PI / 2; thinkSun.add(ray); }
  const blk = toon('#16121a'); for (const sx of [-1, 1]) { const e = mesh(new THREE.SphereGeometry(0.035, 6, 5), blk, false, false); e.position.set(sx * 0.1, 0.06, 0.13); thinkSun.add(e); } const sm = mesh(new THREE.TorusGeometry(0.1, 0.02, 5, 12, Math.PI), blk, false, false); sm.rotation.z = Math.PI; sm.position.set(0, -0.05, 0.13); thinkSun.add(sm); } scene.add(thinkSun);
const stars = [0, 1, 2, 3, 4, 5].map(() => makeStar('#ffe14a')); stars.forEach(s => scene.add(s));
const sparkles = Array.from({ length: 10 }, () => makeStar('#ffffff')); sparkles.forEach(s => scene.add(s));
const rings = [0, 1, 2].map(() => { const r = mesh(new THREE.TorusGeometry(1, 0.08, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); r.userData.noInk = true; scene.add(r); return r; });
const pointer = new THREE.Group(); { const rod = mesh(new THREE.CylinderGeometry(0.022, 0.034, 1, 10), toon('#6a4424')); rod.position.y = 0.5; pointer.add(rod); const tip = mesh(new THREE.SphereGeometry(0.04, 10, 8), toon('#f2ead8')); tip.position.y = 1; pointer.add(tip); } scene.add(pointer);
const arrows = [makeArrow('#ff3b2a', 1, 0.07), makeArrow('#ffd23a', 1, 0.07)]; arrows.forEach(a => scene.add(a));
// falling snow: 3 layers x 2 stacked copies of merged tiny flakes, scrolled per frame (no ink)
function snowGeom(n, seed, r0) { const pos = [], nor = []; const base = new THREE.OctahedronGeometry(1, 0).toNonIndexed(); const bp = base.attributes.position.array, bn = base.attributes.normal.array; let sd = seed; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < n; i++) { const x = (rnd() - 0.5) * 18, y = rnd() * 8, z = (rnd() - 0.5) * 18, r = r0 * (0.6 + rnd() * 0.8); for (let k = 0; k < bp.length; k += 3) { pos.push(bp[k] * r + x, bp[k + 1] * r + y, bp[k + 2] * r + z); nor.push(bn[k], bn[k + 1], bn[k + 2]); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); return g; }
const snowMat = toon('#ffffff', { emissive: '#ffffff', ei: 1.0 });
const snow = new THREE.Group(); snow.userData.layers = [0, 1, 2].map(i => { const L = new THREE.Group(); const gm = snowGeom(340, 11 + i * 97, 0.022 + i * 0.006); for (const k of [0, 1]) { const m = mesh(gm, snowMat, false, false); m.userData.noInk = true; m.position.y = k * 8; L.add(m); } snow.add(L); return L; }); scene.add(snow);
const puffs = Array.from({ length: 12 }, () => mesh(new THREE.SphereGeometry(1, 10, 8), toon('#f4f4f4', { emissive: '#ffffff', ei: 0.3 }), false, false)); puffs.forEach(c => scene.add(c));
const hearts = [makeHeart(), makeHeart()]; hearts.forEach(h => scene.add(h));
const pinChip = mesh(new THREE.BoxGeometry(0.56, 0.46, 0.02), toon(BUSY, { emissive: BUSY, ei: 0.08 })); scene.add(pinChip);
// eye-glance cones: soft wedges from the driver's eyes
const coneM = toon('#ffe680', { emissive: '#ffe680', ei: 1, transparent: true, opacity: 0.25, depthWrite: false });
const glance = mesh(new THREE.ConeGeometry(1, 1, 24, 1, true), coneM, false, false); glance.userData.noInk = true; scene.add(glance);

const ctx = { THREE, scene, cam, preset, SETS, STREET, ROOM, CHIPS, CHIP, BUSY, street, room, maya, cyr, experts, driver, busDriver, drivers, kids, cast, bus, bus2, cars, openCars, backpack, bubble, thinkSun, stars, sparkles, rings, pointer, arrows, puffs, hearts, pinChip, glance, snow,
  U, poseStick, handPos, busLights, busDoor, busArm, rollWheels };
const PROPS = [snow, bus, bus2, ...cars, ...openCars, backpack, bubble, thinkSun, ...stars, ...sparkles, ...rings, pointer, ...arrows, ...puffs, ...hearts, pinChip, glance];
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  cast.forEach(c => c.scale.setScalar(c.userData.base));
  for (const b of [bus, bus2]) { b.userData.body.emissiveIntensity = 0.12; b.userData.head.emissiveIntensity = 1.2; busLights(b, 0, false); busDoor(b, 0); busArm(b, 0); }
  room.userData.chips.forEach(c => { c.scale.setScalar(1); c.material.emissiveIntensity = 0.08; });
  (street.userData.mboxes || []).forEach(m => m.visible = true);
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
