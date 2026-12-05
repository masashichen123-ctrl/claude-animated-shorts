import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeSaloon, makeStreet, makeChamber, makeMug, makeNickel, makeShaker, makeSaltGrains, makePretzel, makeFood, SALOON, STREET, CHAMBER } from './chicago.js';
import { makeHorse } from './props3.js';
import { makeStar } from './sets.js';
import { SHOTS, XF, DURATION } from './shots.js';

const q = new URLSearchParams(location.search);
const H = +(q.get('h') || 1920), W = Math.round(H * 9 / 16);
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);
const pipe = new Pipeline(renderer, W, H);
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(45, W / H, 0.05, 2000);
const sky = makeSky(); scene.add(sky);
const FOG = new THREE.Fog('#d9b98a', 20, 80); scene.fog = FOG;

const sun = new THREE.DirectionalLight('#ffe2b0', 2.2); const SUN_DIR = new THREE.Vector3(0.7, 0.6, 0.3).normalize();
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03; sun.shadow.radius = 4;
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight('#ffe0b8', '#6a4a30', 1.0); scene.add(hemi);
const spot = new THREE.SpotLight('#fff0c8', 0, 14, 0.42, 0.5, 1.5); spot.castShadow = true; scene.add(spot, spot.target);
const PRESETS = {
  saloon: { sun: ['#ffd9a0', 2.0], dir: [0.75, 0.62, 0.22], hemi: ['#ffd8a8', '#5a3a22', 1.05], fog: ['#c9965e', 14, 60], box: 12, sky: false },
  street: { sun: ['#ffd8a0', 2.6], dir: [-0.55, 0.42, 0.72], hemi: ['#b8c8ff', '#9a7a5a', 1.0], fog: ['#e8c9a0', 50, 380], box: 40, sky: true },
  chamber: { sun: ['#fff0d0', 2.0], dir: [0.6, 0.65, 0.4], hemi: ['#f0e4d0', '#6a5040', 1.05], fog: ['#cdbb9c', 18, 70], box: 16, sky: false },
  dark: { sun: ['#ffd9a0', 0.15], dir: [0.75, 0.62, 0.22], hemi: ['#8a6450', '#2a1a14', 0.55], fog: ['#24160f', 9, 40], box: 12, sky: false },
};
let lampLights = [];
function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; sky.visible = p.sky; sky.material.uniforms.sunDir.value.copy(SUN_DIR);
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 300 }); sun.shadow.camera.updateProjectionMatrix();
  lampLights.forEach(l => l.intensity = name === 'dark' ? 0.15 : 2.2); spot.intensity = 0; }

const saloon = makeSaloon(), street = makeStreet(), chamber = makeChamber(); scene.add(saloon, street, chamber); lampLights = saloon.userData.lampLights;
// clouds over the street
const clouds = new THREE.Group(); { const cm = toon('#ffffff', { emissive: '#ffe8c8', ei: 0.45 }); const rr = U.rng(3);
  for (let k = 0; k < 10; k++) { const cg = new THREE.Group(); const n = 4 + (k % 3); for (let i = 0; i < n; i++) { const s = 6 + rr() * 6; const b = mesh(new THREE.SphereGeometry(s, 12, 8), cm, false, false); b.position.set((i - n / 2) * 7, (i > 0 && i < n - 1 ? 3 : 0), rr() * 4); b.scale.y = 0.65; cg.add(b); }
    cg.position.set(STREET.x - 160 + k * 34, 70 + rr() * 50, -120 - rr() * 80); clouds.add(cg); } } scene.add(clouds);

// ---------- cast ----------
const keeper = makeStick({ outfit: '#f4efe4', outfit2: '#2b2a30', apron: '#efe2c6', top: 'slick', mustache: true, bowtie: '#b5262f' });
const joe = makeStick({ outfit: '#7a5a3a', top: 'bowler', tie: '#3f6e4a' });
const bouncer = makeStick({ stripes: ['#f4efe4', '#b5262f'], top: 'buzz', mustache: true, scale: 1.4 });
const drunk = makeStick({ outfit: '#6a6a8a', top: 'cap', topColor: '#5a5a6a', redNose: true });
const glutton = makeStick({ outfit: '#8a8a3a', top: 'bowler', topColor: '#4a3a2a', tie: '#b5262f' });
const EXTRA = [['#4a5a6a', 'bowler'], ['#3f6e4a', 'cap'], ['#6e3a2a', 'tophat'], ['#2f4a6e', 'bowler'], ['#8a6a4a', 'cap'], ['#5a4a6a', 'bowler'], ['#3a3a40', 'tophat'], ['#7a3a3a', 'cap']];
const extras = EXTRA.map(([c, t], i) => makeStick({ outfit: c, top: t, topColor: ['#1d1b24', '#3a2e2a', '#2a2a30'][i % 3], tie: i % 2 ? '#e8c06a' : null, mustache: i % 3 === 0 }));
const alder = Array.from({ length: 14 }, (_, i) => makeStick({ outfit: ['#2b2f3a', '#3a3030', '#2a3a34'][i % 3], top: i % 4 === 0 ? 'tophat' : (i % 4 === 2 ? 'bowler' : 'slick'), topColor: i % 4 === 2 ? '#1d1b24' : (i % 4 === 0 ? '#1d1b24' : '#6a6460'), mustache: i % 2 === 0, tie: '#7a1e24' }));
const president = makeStick({ outfit: '#1d1b24', top: 'slick', topColor: '#d8d4cc', mustache: true, bowtie: '#f4efe4' });
const cast = [keeper, joe, bouncer, drunk, glutton, president, ...extras, ...alder]; cast.forEach(c => scene.add(c));
// props
const mugs = Array.from({ length: 14 }, () => makeMug(1)); mugs.forEach(m => scene.add(m));
const nickel = makeNickel(); scene.add(nickel);
const heroShaker = makeShaker(1); scene.add(heroShaker);
const grains = makeSaltGrains(60); scene.add(grains);
const pretzel = makePretzel(1.2); scene.add(pretzel);
const platter = new THREE.Group(); { const p = mesh(new THREE.CylinderGeometry(0.45, 0.4, 0.04, 24), toon('#c9ccd2', { emissive: '#333', ei: 0.2 })); platter.add(p); ['ham', 'cheese', 'pretzels'].forEach((k, i) => { const f = makeFood(k); f.scale.setScalar(0.75); f.position.set(-0.22 + i * 0.22, 0.02, (i % 2) * 0.1 - 0.05); platter.add(f); }); } scene.add(platter);
const bow = new THREE.Group(); { const m = toon('#c92a3a'); for (const sx of [-1, 1]) { const l = mesh(new THREE.TorusGeometry(0.16, 0.05, 8, 16), m); l.scale.set(1, 0.7, 0.6); l.position.x = sx * 0.16; l.rotation.z = sx * 0.4; bow.add(l); } const k = mesh(new THREE.SphereGeometry(0.07, 10, 8), m); bow.add(k);
  const r1 = mesh(new THREE.BoxGeometry(1.3, 0.04, 0.14), m); r1.position.y = -0.12; bow.add(r1); const r2 = mesh(new THREE.BoxGeometry(0.14, 0.04, 4.5), m); r2.position.y = -0.12; bow.add(r2); } scene.add(bow);
const horse = makeHorse(); scene.add(horse);
const wagon = new THREE.Group(); { const b = mesh(new THREE.BoxGeometry(3, 0.8, 1.6), toon('#6e4224')); b.position.y = 1.2; wagon.add(b); for (const x of [-1.1, 1.1]) for (const z of [-0.85, 0.85]) { const wh = mesh(new THREE.TorusGeometry(0.5, 0.06, 6, 16), toon('#3a2012')); wh.position.set(x, 0.55, z); wagon.add(wh); const sp = mesh(new THREE.CylinderGeometry(0.04, 0.04, 1, 4), toon('#3a2012')); sp.position.set(x, 0.55, z); sp.rotation.x = Math.PI / 2; wagon.add(sp); }
  for (let i = 0; i < 6; i++) { const br = mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.6, 10), toon('#8a5a34')); br.position.set(-1 + (i % 3) * 0.7, 1.9, (i < 3 ? -0.35 : 0.35)); wagon.add(br); } } scene.add(wagon);
const star = makeStar(); scene.add(star);
const coins = Array.from({ length: 10 }, () => makeNickel()); coins.forEach(c => scene.add(c));

const ctx = { THREE, scene, cam, sun, spot, hemi, FOG, preset, saloon, street, chamber, SALOON, STREET, CHAMBER, keeper, joe, bouncer, drunk, glutton, president, extras, alder, cast, mugs, nickel, heroShaker, grains, pretzel, platter, bow, horse, wagon, star, coins, U, poseStick, handPos };

function reset() {
  for (const o of [...cast, ...mugs, nickel, heroShaker, grains, pretzel, platter, bow, horse, wagon, star, ...coins]) { o.visible = false; o.rotation.set(0, 0, 0); }
  mugs.forEach(m => { m.scale.setScalar(1); m.userData.set(1); }); heroShaker.scale.setScalar(1);
  saloon.userData.doors.forEach(d => d.rotation.y = 0); saloon.userData.lunchSign.scale.setScalar(1); saloon.userData.foods.forEach(f => f.scale.setScalar(1.5));
  saloon.userData.register.userData.drawer.position.z = 0.04; chamber.userData.gavel.rotation.set(0, 0, 0);
}
window.renderFrame = (f, force) => {
  reset();
  let shot = SHOTS[SHOTS.length - 1];
  if (force !== undefined && force !== null) shot = SHOTS[force]; else for (const s of SHOTS) if (f >= s.a && f < s.b) { shot = s; break; }
  const look = shot.run(ctx, f, f - shot.a) || {};
  saloon.visible = look.set === 'saloon'; street.visible = look.set === 'street'; chamber.visible = look.set === 'chamber'; clouds.visible = look.set === 'street';
  if (look.spot) { const s = look.spot; spot.intensity = s.i; spot.position.copy(s.pos); spot.target.position.copy(s.target); }
  if (window.DEBUG) { const D = window.DEBUG; cam.position.set(...D.pos); cam.lookAt(new THREE.Vector3(...D.look)); cam.fov = D.fov || 45; }
  sky.position.copy(cam.position);
  if (look.shake) { const s = (f % 2 ? 1 : -1) * look.shake; cam.position.addScaledVector(new THREE.Vector3(1, 0.4, 0).applyQuaternion(cam.quaternion), s * 0.03); }
  const tgt = look.shadowAt || cam.position.clone().add(new THREE.Vector3(0, 0, -6).applyQuaternion(cam.quaternion));
  sun.target.position.copy(tgt); sun.position.copy(tgt).addScaledVector(SUN_DIR, 120);
  cam.updateProjectionMatrix();
  pipe.render(scene, cam, look);
  return true;
};
window.shotIndexAt = f => SHOTS.findIndex(s => f >= s.a && f < s.b);
window.XF = XF; window.DURATION = DURATION; window.ready = true;
