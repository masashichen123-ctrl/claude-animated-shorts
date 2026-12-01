import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky, makePalace, makeGround, makeScenery, makeClouds, makeCrowd } from './world.js';
import { makeBalloon, makeSheep, makeDuck, makeRooster, poseAnimal, blinkAt, makeSweat, makeSmoke } from './actors.js';
import { toon, mesh } from './toon.js';
import { rng, clamp, lerp, smooth, smoother, ramp, pop, kick, easeIn, easeOut } from './util.js';
import { SHOTS } from './shots.js';

const q = new URLSearchParams(location.search);
const H = +(q.get('h') || 1920), W = Math.round(H * 9 / 16);
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);
const pipe = new Pipeline(renderer, W, H);

const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(45, W / H, 0.1, 2000);
scene.add(makeSky());
scene.fog = new THREE.Fog('#cfe3fb', 160, 900);

// lights: warm sun from the right and slightly behind, cool blue-violet sky fill
const sun = new THREE.DirectionalLight('#fff0d2', 2.6);
const SUN_DIR = new THREE.Vector3(0.82, 0.52, -0.24).normalize();
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.04;
Object.assign(sun.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 400 });
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight('#a9bdff', '#c9a46b', 1.25); scene.add(hemi);

// world
scene.add(makeGround(), makePalace(), makeScenery(), makeClouds());
// launch stage with two masts
const stage = new THREE.Group(); scene.add(stage);
const plank = toon('#a8743f'), dark = toon('#6e4524'), red = toon('#c3312f'), gold = toon('#f0bd3a', { emissive: '#6a4300', ei: 0.35 });
const deck = mesh(new THREE.CylinderGeometry(4.2, 4.4, 1.2, 8), plank); deck.position.y = 0.6; stage.add(deck);
const skirt = mesh(new THREE.CylinderGeometry(4.45, 4.5, 0.9, 8, 1, true), red); skirt.position.y = 0.55; stage.add(skirt);
const trim = mesh(new THREE.TorusGeometry(4.45, 0.08, 6, 8), gold); trim.rotation.x = Math.PI / 2; trim.position.y = 1.0; stage.add(trim);
for (const sx of [-1, 1]) {
  const m = mesh(new THREE.CylinderGeometry(0.22, 0.3, 24, 10), dark); m.position.set(sx * 8.5, 12, 0); stage.add(m);
  const tip = mesh(new THREE.SphereGeometry(0.45, 10, 8), gold); tip.position.set(sx * 8.5, 24.3, 0); stage.add(tip);
  const flag = mesh(new THREE.PlaneGeometry(2.4, 1.4), toon('#f4efe0', { side: THREE.DoubleSide })); flag.position.set(sx * 8.5 + sx * 1.3, 23, 0); stage.add(flag);
}
for (const sx of [-1, 1]) { const b = mesh(new THREE.CylinderGeometry(0.55, 0.4, 0.7, 10), toon('#4a4a52')); b.position.set(sx * 3, 1.55, 0.9); stage.add(b);
  const ember = mesh(new THREE.SphereGeometry(0.42, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2), toon('#ff7a1a', { emissive: '#ff5a00', ei: 1.4 }), false, false); ember.position.set(sx * 3, 1.85, 0.9); stage.add(ember); }
const fire = new THREE.PointLight('#ffa64a', 1.5, 6, 2); fire.position.set(0, 1.9, 0.9); stage.add(fire);

const balloon = makeBalloon(); scene.add(balloon);
const sheep = makeSheep(), duck = makeDuck(), rooster = makeRooster();
sheep.position.set(0, 0.08, -0.25); duck.position.set(-0.5, 0.08, 0.32); rooster.position.set(0.5, 0.08, 0.3);
duck.rotation.y = 0.35; rooster.rotation.y = -0.35;
balloon.add(sheep, duck, rooster);
const sweat = makeSweat(); sweat.scale.setScalar(0.06); sheep.userData.head.add(sweat); sweat.position.set(0.3, 0.22, 0.12);
const smoke = makeSmoke(14, 4); scene.add(smoke);

// crowd spots: a packed ring around the stage, thicker toward the camera side
const spots = []; { const r = rng(44);
  for (let i = 0; i < 900; i++) { const a = r() * Math.PI * 2, d = 7 + Math.pow(r(), 0.7) * 34; const x = Math.cos(a) * d, z = Math.sin(a) * d - 6;
    if (z < -48 || Math.abs(x) > 31) continue; spots.push({ x, z }); } }
const crowd = makeCrowd(spots); scene.add(crowd);

const ctx = { THREE, scene, cam, sun, SUN_DIR, hemi, fire, balloon, sheep, duck, rooster, sweat, smoke, crowd, stage,
  util: { rng, clamp, lerp, smooth, smoother, ramp, pop, kick, easeIn, easeOut }, poseAnimal, blinkAt };

function findShot(f) { for (const s of SHOTS) if (f >= s.a && f < s.b) return s; return SHOTS[SHOTS.length - 1]; }

window.renderFrame = (f) => {
  const shot = findShot(f);
  const look = shot.run(ctx, f, f - shot.a) || {};
  // shadow camera follows the action
  const tgt = look.shadowAt || new THREE.Vector3();
  sun.target.position.copy(tgt); sun.position.copy(tgt).addScaledVector(SUN_DIR, 150);
  cam.updateProjectionMatrix();
  pipe.render(scene, cam, look);
  return true;
};
window.ready = true;
