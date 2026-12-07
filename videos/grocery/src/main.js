import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeTown, makeModern, makeGlobeSet, makeStar, makeArrow, makeMilkCase, makeMilkBottle, makeJug, makeBread, makeSnack, makeCan, makeJar, makeBulb, makeMoth, makeCoin, makeBill, makeWallet, makeCart, TOWN, MODERN, GLOBE } from './sets.js';
import { SHOTS, DURATION } from './shots.js';

const q = new URLSearchParams(location.search);
const H = +(q.get('h') || 1920), W = Math.round(H * 9 / 16);
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const pipe = new Pipeline(renderer, W, H);
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(45, W / H, 0.05, 3000);
const sky = makeSky(); scene.add(sky);
const FOG = new THREE.Fog('#d9b98a', 20, 80); scene.fog = FOG;
const sun = new THREE.DirectionalLight('#ffe2b0', 2.2); const SUN_DIR = new THREE.Vector3(0.7, 0.6, 0.3).normalize();
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03; sun.shadow.radius = 4;
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight('#ffe0b8', '#6a4a30', 1.0); scene.add(hemi);
const PRESETS = {
  street: { sun: ['#ffdcaa', 2.6], dir: [-0.45, 0.55, 0.7], hemi: ['#cfe0ff', '#8a6a4a', 1.0], fog: ['#e0d0b8', 30, 140], box: 24, sky: true },
  store: { sun: ['#ffd8a0', 2.2], dir: [-0.35, 0.5, 0.8], hemi: ['#f4e2c8', '#5a3a26', 0.7], fog: ['#c8a884', 12, 40], box: 12, sky: true },
  modern: { sun: ['#ffffff', 1.2], dir: [0.3, 0.8, 0.5], hemi: ['#f4f8ff', '#b8b4a8', 1.35], fog: ['#e8ecee', 25, 80], box: 20, sky: false },
  globe: { sun: ['#fff0d8', 2.8], dir: [0.8, 0.4, 0.6], hemi: ['#8aa8ff', '#1a2040', 0.7], fog: ['#0c1430', 400, 900], box: 8, sky: false },
};
function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; sky.visible = p.sky; sky.material.uniforms.sunDir.value.copy(SUN_DIR);
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 400 }); sun.shadow.camera.updateProjectionMatrix(); }

const town = makeTown(), modern = makeModern(), globe = makeGlobeSet();
const SETS = { town, modern, globe }; Object.values(SETS).forEach(s => scene.add(s));

// ---------- cast (same look in every scene) ----------
const frank = makeStick({ outfit: '#e8dcc0', outfit2: '#5a3a2a', apron: '#f6f2ea', bowtie: '#b5262f', mustache: true, top: 'slick', topColor: '#2a1a12' });
const dad = makeStick({ outfit: '#3f5e8a', top: 'bowler', topColor: '#3a2a20', tie: '#e8c06a' });
const CUST = [['#6e3a2a', 'tophat', '#1d1b24'], ['#4a5a3a', 'cap', '#3a3a30'], ['#8a6a4a', 'bowler', '#2a2a30'], ['#5a4a6a', 'slick', '#1b1512']];
const cust = CUST.map(([c, t, tc], i) => makeStick({ outfit: c, top: t, topColor: tc, tie: i % 2 ? '#e8c06a' : '#7a1e24', mustache: i === 2 }));
const shopper = makeStick({ outfit: '#d9483a', top: 'cap', topColor: '#2a2a30' });
const MOD = [['#2f8a8a', 'slick', '#3a2a1a'], ['#e0a030', 'buzz', '#2a2a2a'], ['#7a5ab0', 'cap', '#e8e0d0'], ['#4a8a4a', 'slick', '#6a3a22']];
const mods = MOD.map(([c, t, tc]) => makeStick({ outfit: c, top: t, topColor: tc }));
const cast = [frank, dad, ...cust, shopper, ...mods]; cast.forEach(c => scene.add(c));
// props
const milkCase = makeMilkCase(); scene.add(milkCase);
const bottles = [0, 1, 2].map(() => makeMilkBottle(1.1)); bottles.forEach(b => scene.add(b));
const jug = makeJug(1.1); scene.add(jug);
const held = [makeBread(1.2), makeSnack('#d0402a', 1.1), makeCan('#2f6fb8', 1.3), makeJar('#e8a030', 1.1)]; held.forEach(h => scene.add(h));
const bulb = makeBulb(); scene.add(bulb); const moth = makeMoth(); scene.add(moth);
const coins = Array.from({ length: 14 }, () => makeCoin()); coins.forEach(c => scene.add(c));
const bills = Array.from({ length: 10 }, () => makeBill()); bills.forEach(c => scene.add(c));
const wallet = makeWallet(); scene.add(wallet);
const cart = makeCart(); scene.add(cart); const carts = [0, 1, 2].map(() => makeCart()); carts.forEach(c => scene.add(c));
const cartGoods = Array.from({ length: 10 }, (_, i) => [makeSnack('#e84a3a', 1.3), makeCan('#f0b020', 1.4), makeBread(1.3), makeJar('#7a4a8a', 1.3), makeSnack('#2a8ae0', 1.3)][i % 5]); cartGoods.forEach(c => scene.add(c));
const star = makeStar(); scene.add(star); const stars = [0, 1, 2, 3].map(() => makeStar('#ffe14a')); stars.forEach(s => scene.add(s));
const ring = mesh(new THREE.TorusGeometry(1, 0.08, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); ring.userData.noInk = true; scene.add(ring);
const arrows = [0, 1, 2].map(() => makeArrow('#ff3b2a', 1, 0.07)); arrows.forEach(a => scene.add(a));
const puffs = Array.from({ length: 8 }, () => mesh(new THREE.SphereGeometry(1, 10, 8), toon('#f4ece0', { emissive: '#ffffff', ei: 0.3 }), false, false)); puffs.forEach(c => scene.add(c));

const ctx = { THREE, scene, cam, preset, SETS, TOWN, MODERN, GLOBE, frank, dad, cust, shopper, mods, cast, milkCase, bottles, jug, held, bulb, moth, coins, bills, wallet, cart, carts, cartGoods, star, stars, ring, arrows, puffs, U, poseStick, handPos };
const PROPS = [milkCase, ...bottles, jug, ...held, bulb, moth, ...coins, ...bills, wallet, cart, ...carts, ...cartGoods, star, ...stars, ring, ...arrows, ...puffs];
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  cast.forEach(c => c.scale.setScalar(c.userData.base));
  const t = town.userData; t.ceiling.visible = true; t.path.forEach(p => p.visible = false); t.register.userData.drawer.position.z = 0; t.door.rotation.y = 1.25; t.bell.rotation.z = 0; t.fan.rotation.y = 0;
  wallet.userData.flap.rotation.y = 0; [0, 1, 2].forEach(i => wallet.userData['bill' + i].visible = true);
  globe.userData.marts.forEach(m => m.scale.setScalar(1)); globe.userData.earth.rotation.set(0, 0, 0);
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
  for (const [k, s] of Object.entries(SETS)) s.visible = look.set === k;
  sky.position.copy(cam.position);
  if (look.shake) { const s = Math.sin(f * 2.3) * look.shake; cam.position.addScaledVector(new THREE.Vector3(1, 0.5, 0).applyQuaternion(cam.quaternion), s * 0.04); }
  const tgt = look.shadowAt || cam.position.clone().add(new THREE.Vector3(0, 0, -6).applyQuaternion(cam.quaternion));
  sun.target.position.copy(tgt); sun.position.copy(tgt).addScaledVector(SUN_DIR, 150);
  cam.updateProjectionMatrix();
  pipe.render(scene, cam, look);
  og.drawImage(renderer.domElement, 0, 0); if (!q.get('nocap')) caption(f);
  return true;
};
window.__c = ctx; window.DURATION = DURATION; window.ready = true;
