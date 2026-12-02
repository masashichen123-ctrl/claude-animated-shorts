import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky, makePalace, makeGround, makeScenery, makeClouds, makeCrowd } from './world.js';
import { makeBalloon, makeSheep, makeDuck, makeRooster, poseAnimal, blinkAt, makeSweat, makeSmoke } from './actors.js';
import { makePerson, posePerson, addLegs, addWings, flap, addBandage } from './people.js';
import { makeDais, makeForest, makeStudio, poseParticles, makeStar, makeStraw, makeWool, makeFeathers, FOREST, STUDIO } from './sets.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { SHOTS, XF, DURATION } from './shots.js';
import { makeSilkBalloon, makeStink, makeHorse, makeVillage, makeBarrels, makeCloudCluster, VILLAGE } from './props3.js';
import { makeGallery, makeFork, makeBucket, makeSpongePole, makeBurns, placeBurn, makeParis, PARIS } from './props2.js';

const q = new URLSearchParams(location.search);
const H = +(q.get('h') || 1920), W = Math.round(H * 9 / 16);
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H); renderer.localClippingEnabled = true;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);
const pipe = new Pipeline(renderer, W, H);

const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(45, W / H, 0.1, 2000);
const sky = makeSky(); scene.add(sky);
const FOG = new THREE.Fog('#cfe3fb', 160, 900); scene.fog = FOG;

const sun = new THREE.DirectionalLight('#fff0d2', 2.6);
const SUN_DIR = new THREE.Vector3(0.82, 0.52, -0.24).normalize();
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.04;
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight('#a9bdff', '#c9a46b', 1.25); scene.add(hemi);
const PRESETS = {
  day: { sun: ['#fff0d2', 2.6], hemi: ['#a9bdff', '#c9a46b', 1.25], fog: true, dir: [0.82, 0.52, -0.24], box: 30 },
  forest: { sun: ['#ffe9c4', 2.4], hemi: ['#a4b8ff', '#6f9a4a', 1.2], fog: true, dir: [0.7, 0.6, 0.38], box: 40 },
  studio: { sun: ['#fff4e0', 1.9], hemi: ['#6f86d8', '#1c1a3a', 1.1], fog: false, dir: [-0.45, 0.55, 0.7], box: 30 },
};
function preset(name) {
  const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1];
  hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  scene.fog = p.fog ? FOG : null; SUN_DIR.set(...p.dir).normalize(); sky.material.uniforms.sunDir.value.copy(SUN_DIR);
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 500 }); sun.shadow.camera.updateProjectionMatrix();
  sky.visible = name !== 'studio';
}

// ---------- courtyard set ----------
const court = new THREE.Group(); scene.add(court);
court.add(makeGround(), makePalace(), makeScenery());
const clouds = makeClouds(); scene.add(clouds);
const stage = new THREE.Group(); court.add(stage);
const plank = toon('#a8743f'), dark = toon('#6e4524'), red = toon('#c3312f'), gold = toon('#f0bd3a', { emissive: '#6a4300', ei: 0.35 });
const deck = mesh(new THREE.CylinderGeometry(4.2, 4.4, 1.2, 8), plank); deck.position.y = 0.6; stage.add(deck);
const skirt = mesh(new THREE.CylinderGeometry(4.45, 4.5, 0.9, 8, 1, true), red); skirt.position.y = 0.55; stage.add(skirt);
const trim = mesh(new THREE.TorusGeometry(4.45, 0.08, 6, 8), gold); trim.rotation.x = Math.PI / 2; trim.position.y = 1.0; stage.add(trim);
for (const sx of [-1, 1]) {
  const m = mesh(new THREE.CylinderGeometry(0.22, 0.3, 24, 10), dark); m.position.set(sx * 8.5, 12, 0); stage.add(m);
  const tip = mesh(new THREE.SphereGeometry(0.45, 10, 8), gold); tip.position.set(sx * 8.5, 24.3, 0); stage.add(tip);
  const flag = mesh(new THREE.PlaneGeometry(2.4, 1.4), toon('#f4efe0', { side: THREE.DoubleSide })); flag.position.set(sx * 8.5 + sx * 1.3, 23, 0); stage.add(flag);
}
const braziers = [];
for (const sx of [-1, 1]) { const b = mesh(new THREE.CylinderGeometry(0.55, 0.4, 0.7, 10), toon('#4a4a52')); b.position.set(sx * 3, 1.55, 0.9); stage.add(b);
  const ember = mesh(new THREE.SphereGeometry(0.42, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2), toon('#ff7a1a', { emissive: '#ff5a00', ei: 1.4 }), false, false); ember.position.set(sx * 3, 1.85, 0.9); stage.add(ember); braziers.push(new THREE.Vector3(sx * 3, 1.9, 0.9)); }
const fire = new THREE.PointLight('#ffa64a', 0, 6, 2); fire.position.set(0, 1.9, 0.9); stage.add(fire);
// tether ropes from cage to deck posts (released on "let go")
const tethers = [-1, 1].map(sx => { const post = mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.8, 8), dark); post.position.set(sx * 2.2, 1.6, -1.5); stage.add(post);
  const r = mesh(new THREE.CylinderGeometry(0.035, 0.035, 1, 5), toon('#cfb27a'), true, false); court.add(r); return { post, r, sx }; });
const dais = makeDais(); dais.position.set(-15, 0, 5); dais.rotation.y = Math.PI / 2; court.add(dais);

// crowd: ring round the stage, kept off the dais and the camera lanes
const spots = []; { const r = U.rng(44);
  for (let i = 0; i < 1100; i++) { const a = r() * Math.PI * 2, d = 7 + Math.pow(r(), 0.7) * 34; const x = Math.cos(a) * d, z = Math.sin(a) * d - 6;
    if (z < -48 || Math.abs(x) > 31) continue; if (x < -10.5 && x > -19.5 && z > 1 && z < 9.5) continue; if (Math.abs(x) < 3.2 && z > 4 && z < 16.5) continue; if (x > -12.2 && x < 2 && z > 2.8 && z < 14) continue; spots.push({ x, z }); } }
const crowd = makeCrowd(spots); court.add(crowd);

// people
const joseph = makePerson({ coat: '#7a4426', vest: '#e8c86a', wig: '#f4f1ec', hat: 'tricorne', legs: '#efe9dc' });
const etienne = makePerson({ coat: '#2e5fa8', vest: '#f4efe0', wig: '#f4f1ec', hat: 'tricorne', legs: '#efe9dc', mustache: true });
const king = makePerson({ coat: '#2347a8', vest: '#f0bd3a', cape: '#c3312f', hat: 'crown', wig: '#f4f1ec', legs: '#f4efe0' });
const queen = makePerson({ coat: '#f08fb8', dress: '#f08fb8', hat: 'tallwig' });
scene.add(joseph, etienne); court.add(king, queen);

// balloon + cage crew
const balloon = makeBalloon(); scene.add(balloon);
const sheep = makeSheep(), duck = makeDuck(), rooster = makeRooster();
for (const a of [sheep, duck, rooster]) { addLegs(a); if (a !== sheep) addWings(a); }
addBandage(rooster);
sheep.position.set(0, 0.08, -0.25); duck.position.set(-0.5, 0.08, 0.32); rooster.position.set(0.5, 0.08, 0.3);
duck.rotation.y = 0.35; rooster.rotation.y = -0.35;
balloon.add(sheep, duck, rooster);
const sweat = makeSweat(); sweat.scale.setScalar(0.06); sheep.userData.head.add(sweat); sweat.position.set(0.3, 0.22, 0.12);
// a hind leg for the kick (hidden until used)
const hoof = new THREE.Group(); { const l = mesh(new THREE.CylinderGeometry(0.05, 0.045, 0.42, 8), toon('#3a3036')); l.position.y = -0.21; hoof.add(l); const h = mesh(new THREE.SphereGeometry(0.075, 8, 6), toon('#1d181c')); h.scale.set(1, 0.6, 1.2); h.position.y = -0.43; hoof.add(h); }
hoof.position.set(0.22, 0.42, -0.1); hoof.visible = false; sheep.add(hoof);
// ground crew (outside the cage) for the line-up
const gSheep = makeSheep(), gDuck = makeDuck(), gRooster = makeRooster();
for (const a of [gSheep, gDuck, gRooster]) { addLegs(a); if (a !== gSheep) addWings(a); scene.add(a); }
const smoke = makeSmoke(14, 4); scene.add(smoke);
const bigSmoke = makeSmoke(40, 8); scene.add(bigSmoke);
const straw = [makeStraw(), makeStraw()], wool = [makeWool(), makeWool()]; straw.concat(wool).forEach(o => scene.add(o));

// --- video 2 cast and props
const prisonA = makePerson({ stripes: true, legs: '#26232e' }), prisonB = makePerson({ stripes: true, legs: '#26232e', R: 0.36 });
const rozier = makePerson({ coat: '#2f8f5a', vest: '#f4efe0', hat: 'tricorne', legs: '#efe9dc' });
const marquis = makePerson({ coat: '#d35d8f', vest: '#f0bd3a', wig: '#f4f1ec', hat: 'tricorne', legs: '#f4efe0', mustache: true });
scene.add(prisonA, prisonB, rozier, marquis);
const chains = [prisonA, prisonB].map(p => { const g = new THREE.Group(); const ball = mesh(new THREE.SphereGeometry(0.2, 12, 10), toon('#2b2a30')); ball.position.set(0.45, 0.2, 0.3); g.add(ball);
  for (let i = 0; i < 4; i++) { const l = mesh(new THREE.TorusGeometry(0.05, 0.015, 4, 8), toon('#6c7280')); l.position.set(0.12 + i * 0.09, 0.08, 0.1 + i * 0.05); l.rotation.y = i * 1.3; g.add(l); } p.add(g); return g; });
const gallery = makeGallery(); balloon.add(gallery);
const fork = makeFork(), bucket = makeBucket(), spongePole = makeSpongePole(); scene.add(fork, bucket, spongePole);
const burns = makeBurns(5); balloon.add(burns);
const paris = makeParis(); scene.add(paris);
// --- video 3
const farmers = [['#8a6a3b', '#efe2c4'], ['#6b8e4e', '#e8d8b0'], ['#b0673a', '#e9dcc0'], ['#5f7fa8', '#efe2c4']].map(([coat, legs], i) => makePerson({ coat, legs: '#5a4630', vest: legs, hat: 'straw', R: 0.33 + i * 0.01 }));
const charles = makePerson({ coat: '#2a3f7a', vest: '#f4efe0', wig: '#f4f1ec', hat: 'tricorne', legs: '#efe9dc' });
const forks = farmers.map(() => makeFork());
const silk = makeSilkBalloon(), horse = makeHorse(), stink = makeStink(30, 3), hiss = makeStink(14, 9, true);
const pathClouds = [makeCloudCluster(3, 7, 1.2), makeCloudCluster(7, 6, 1.0), makeCloudCluster(11, 5, 0.9), makeCloudCluster(13, 6, 1.1)]; pathClouds.forEach(p => scene.add(p));
const village = makeVillage(), barrels = makeBarrels();
const tie = mesh(new THREE.CylinderGeometry(0.03, 0.03, 1, 5), toon('#cfb27a'), true, false);
const field = (() => { const g = new THREE.Group(); const r = U.rng(8); const pts = []; for (let i = 0; i < 1400; i++) { const a = r() * Math.PI * 2, d = 9 + Math.pow(r(), 0.7) * 40; const x = Math.cos(a) * d, z = Math.sin(a) * d; if (x > -9 && x < 12 && z > 3 && z < 32) continue; pts.push({ x, z }); }
  const cr = makeCrowd(pts, 12); g.add(cr); g.userData.crowd = cr; const grass = mesh(new THREE.CircleGeometry(62, 40), toon('#7cb85a'), false, true); grass.rotation.x = -Math.PI / 2; grass.position.y = 0.2; g.add(grass); return g; })();
field.position.copy(PARIS).add(new THREE.Vector3(150, 0, -160)); paris.add; scene.add(field);
barrels.position.copy(field.position); scene.add(barrels);
// thin-air diagram dots (dense low, sparse high) in the studio
const airN = 700; const air = new THREE.InstancedMesh(new THREE.SphereGeometry(0.22, 8, 6), toon('#7fc4ff', { emissive: '#2a6cff', ei: 0.35 }), airN); { const r = U.rng(4); const Mx = new THREE.Matrix4(); let k = 0;
  while (k < airN) { const y = r() * 60; if (r() > Math.exp(-y / 18)) continue; Mx.makeTranslation((r() - 0.5) * 40, y - 4, -r() * 16); air.setMatrixAt(k++, Mx); } }
air.position.copy(STUDIO); scene.add(air);
for (const o of [...farmers, charles, ...forks, silk, horse, stink, hiss, village, tie]) scene.add(o);
// other sets
const forest = makeForest(); scene.add(forest);
const studio = makeStudio(); scene.add(studio);
const star = makeStar(); scene.add(star); star.userData.noInk = false;
const feathers = makeFeathers(9); scene.add(feathers);
const dust = makeSmoke(10, 19); scene.add(dust);

const ctx = { pathClouds, farmers, charles, forks, silk, horse, stink, hiss, village, barrels, tie, field, air, VILLAGE, prisonA, prisonB, rozier, marquis, gallery, fork, bucket, spongePole, burns, placeBurn, paris, PARIS, FOG, THREE, scene, cam, sun, SUN_DIR, hemi, fire, balloon, sheep, duck, rooster, sweat, hoof, smoke, bigSmoke, crowd, stage, court, braziers, tethers,
  joseph, etienne, king, queen, gSheep, gDuck, gRooster, straw, wool, forest, studio, star, feathers, dust, clouds, FOREST, STUDIO,
  U, poseAnimal, blinkAt, posePerson, flap, poseParticles, preset };

function reset() {
  // hide all optional things; each shot shows what it needs
  for (const o of [...pathClouds, ...farmers, charles, ...forks, horse, stink, hiss, tie, prisonA, prisonB, rozier, marquis, fork, bucket, spongePole, burns, joseph, etienne, gSheep, gDuck, gRooster, star, feathers, dust, bigSmoke, smoke, ...straw, ...wool]) o.visible = false;
  hoof.visible = false; sweat.visible = false; rooster.userData.bandage.visible = false; rooster.userData.bandage.userData.sling.visible = false;
  for (const a of [sheep, duck, rooster]) { a.visible = true; a.rotation.x = 0; flap(a, 0); }
  sheep.position.set(0, 0.08, -0.25); duck.position.set(-0.5, 0.08, 0.32); rooster.position.set(0.5, 0.08, 0.3);
  duck.rotation.set(0, 0.35, 0); rooster.rotation.set(0, -0.35, 0); sheep.rotation.set(0, 0, 0);
  balloon.userData.envelope.scale.set(1, 1, 1); balloon.userData.envelope.position.set(0, 5.2, 0); balloon.userData.envelope.rotation.set(0, 0, 0);
  tethers.forEach(t => t.r.visible = false); etienne.userData.body.scale.set(1, 1, 1); for (const a of [joseph, etienne]) a.userData.head.rotation.set(0, 0, 0);
  studio.userData.balloon.position.y = 2; studio.userData.hot.visible = true; studio.userData.bubbles.forEach(b => b.visible = true); balloon.rotation.set(0, 0, 0);
  studio.userData.flame.visible = false; gallery.visible = true; balloon.visible = false; silk.visible = true; silk.userData.holes.children.forEach(h => h.visible = false); studio.userData.balloon.visible = false; studio.userData.hot.visible = false; studio.userData.cool.visible = false; studio.userData.pot.visible = false;
  for (const p of farmers) { p.userData.body.scale.set(1, 1, 1); p.rotation.set(0, 0, 0); } balloon.userData.cage.forEach(m => m.visible = false); for (const a of [sheep, duck, rooster]) a.visible = false;
  for (const p of [rozier, marquis, prisonA, prisonB]) { p.userData.body.scale.set(1, 1, 1); p.rotation.set(0, 0, 0); }
}

window.renderFrame = (f, force) => {
  reset(); FOG.near = 160; FOG.far = 900;
  let shot = SHOTS[SHOTS.length - 1];
  if (force !== undefined && force !== null) shot = SHOTS[force]; else for (const s of SHOTS) if (f >= s.a && f < s.b) { shot = s; break; }
  const look = shot.run(ctx, f, f - shot.a) || {};
  court.visible = look.set === 'court' || look.set === 'sky'; forest.visible = look.set === 'forest'; studio.visible = look.set === 'studio'; air.visible = look.set === 'studio'; paris.visible = look.set === 'paris'; field.visible = barrels.visible = look.set === 'paris'; village.visible = look.set === 'village'; court.visible = false;
  clouds.visible = look.set !== 'studio'; clouds.position.copy(look.set === 'paris' ? PARIS : look.set === 'village' ? VILLAGE : new THREE.Vector3());
  if (window.DEBUG) { const D = window.DEBUG; cam.position.set(...D.pos); cam.lookAt(new THREE.Vector3(...D.look)); cam.fov = D.fov || 45; }
  sky.position.copy(cam.position);
  // impact shake: sign flips every frame, decays over ~7 frames
  if (look.shake) { const k = look.shake; const s = (f % 2 ? 1 : -1) * k; cam.position.addScaledVector(new THREE.Vector3(1, 0.4, 0).applyQuaternion(cam.quaternion), s * 0.04 * (look.shakeScale ?? 1)); }
  const tgt = look.shadowAt || cam.position.clone().add(new THREE.Vector3(0, 0, -10).applyQuaternion(cam.quaternion));
  sun.target.position.copy(tgt); sun.position.copy(tgt).addScaledVector(SUN_DIR, 200);
  cam.updateProjectionMatrix();
  pipe.render(scene, cam, look);
  return true;
};
window.shotIndexAt = f => SHOTS.findIndex(s => f >= s.a && f < s.b);
window.XF = XF; window.DURATION = DURATION;
window.ready = true;
