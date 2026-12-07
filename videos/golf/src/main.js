import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeLinks, makeShop, makeRange, makeFlow, makeBall, makeClub, makeHammer, makeStar, makeArrow, waveFlag, hAt, LINKS, SHOP, RANGE } from './sets.js';
import { SHOTS, DURATION } from './shots.js';

const q = new URLSearchParams(location.search);
const H = +(q.get('h') || 1920), W = Math.round(H * 9 / 16);
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const pipe = new Pipeline(renderer, W, H);
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(45, W / H, 0.02, 3000);
const sky = makeSky(); scene.add(sky);
const FOG = new THREE.Fog('#d9b98a', 20, 80); scene.fog = FOG;
const sun = new THREE.DirectionalLight('#ffe2b0', 2.2); const SUN_DIR = new THREE.Vector3(0.7, 0.6, 0.3).normalize();
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0003; sun.shadow.normalBias = 0.02; sun.shadow.radius = 4;
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight('#ffe0b8', '#6a4a30', 1.0); scene.add(hemi);
const SKY = { links: ['#3a78d0', '#7aaee6', '#f2e2c4'], range: ['#2f74da', '#6aa8ee', '#e4f0fa'] };
const PRESETS = {
  links: { sun: ['#ffdcaa', 2.7], dir: [-0.55, 0.5, 0.65], hemi: ['#cfe0ff', '#7a6a3a', 1.0], fog: ['#e6dcc6', 70, 520], box: 22, sky: 'links' },
  macro: { sun: ['#ffdcaa', 2.7], dir: [-0.55, 0.5, 0.65], hemi: ['#cfe0ff', '#7a6a3a', 1.0], fog: ['#e6dcc6', 70, 520], box: 1.2, sky: 'links' },
  air: { sun: ['#ffdcaa', 2.6], dir: [-0.55, 0.5, 0.65], hemi: ['#cfe0ff', '#7a6a3a', 1.1], fog: ['#e6dcc6', 90, 600], box: 3, sky: 'links' },
  wide: { sun: ['#ffdcaa', 2.7], dir: [-0.55, 0.5, 0.65], hemi: ['#cfe0ff', '#7a6a3a', 1.0], fog: ['#e6dcc6', 120, 700], box: 90, sky: 'links' },
  shop: { sun: ['#ffd8a0', 2.0], dir: [-0.3, 0.55, 0.8], hemi: ['#f4e2c8', '#5a3a26', 0.75], fog: ['#b89a78', 12, 40], box: 10, sky: 'links' },
  range: { sun: ['#fff2d8', 2.5], dir: [0.45, 0.6, 0.6], hemi: ['#cfe4ff', '#6a8a4a', 1.1], fog: ['#dfe8ee', 90, 520], box: 22, sky: 'range' },
  rmacro: { sun: ['#fff2d8', 2.5], dir: [0.45, 0.6, 0.6], hemi: ['#cfe4ff', '#6a8a4a', 1.1], fog: ['#dfe8ee', 90, 520], box: 1.2, sky: 'range' },
  rwide: { sun: ['#fff2d8', 2.5], dir: [0.45, 0.6, 0.6], hemi: ['#cfe4ff', '#6a8a4a', 1.1], fog: ['#dfe8ee', 140, 700], box: 110, sky: 'range' },
};
function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; const su = sky.material.uniforms; su.sunDir.value.copy(SUN_DIR); const sc = SKY[p.sky]; su.top.value.set(sc[0]); su.mid.value.set(sc[1]); su.hor.value.set(sc[2]);
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 400 }); sun.shadow.camera.updateProjectionMatrix(); }

const links = makeLinks(), shop = makeShop(), range = makeRange();
const SETS = { links, shop, range }; Object.values(SETS).forEach(s => scene.add(s));

// ---------- cast ----------
const willie = makeStick({ outfit: '#8a6a44', outfit2: '#5a4630', tie: '#8a2a24', top: 'flatcap', topColor: '#6e5a3e', mustache: true });
const makers = [['bowler', '#2a2420', true], ['buzz', '#3a2a1a', false], ['slick', '#5a3a22', false]].map(([t, tc, m]) => makeStick({ outfit: '#ece2cc', apron: '#8a5a32', top: t, topColor: tc, mustache: m }));
const olds = [['#a8302a', 'flatcap', '#3a3a3a'], ['#a8302a', 'tophat', '#1d1b24'], ['#4a5a3a', 'flatcap', '#5a4a3a']].map(([c, t, tc], i) => makeStick({ outfit: c, top: t, topColor: tc, tie: '#e8d8b0', mustache: i === 1 }));
const buyer = makeStick({ outfit: '#3a5a7a', outfit2: '#2a3a4a', top: 'bowler', topColor: '#2a2420', tie: '#c8a040' });
const pro = makeStick({ outfit: '#2f6fb8', top: 'cap', topColor: '#f4f4f0' });
const rangers = [['#e05a4a', 'cap', '#1d1d22'], ['#f0b020', 'slick', '#3a2a1a'], ['#4a9a5a', 'cap', '#f4f4f0'], ['#8a5ab0', 'buzz', '#2a2a2a']].map(([c, t, tc]) => makeStick({ outfit: c, top: t, topColor: tc }));
const cast = [willie, ...makers, ...olds, buyer, pro, ...rangers]; cast.forEach(c => scene.add(c));
// ---------- props ----------
const dimple = [0, 1, 2, 3].map(() => makeBall('dimple')); const smooth = [0, 1, 2].map(() => makeBall('smooth')); const gutty = [0, 1].map(() => makeBall('gutty')); const scuff = [0, 1].map(() => makeBall('scuff'));
const balls = [...dimple, ...smooth, ...gutty, ...scuff]; balls.forEach(b => scene.add(b));
const clubs = [makeClub('hickory'), makeClub('hickory'), makeClub('driver'), makeClub('driver')]; clubs.forEach(c => scene.add(c));
const hammers = [makeHammer(), makeHammer()]; hammers.forEach(h => scene.add(h));
const flows = [makeFlow(), makeFlow()]; flows.forEach(f => scene.add(f));
const trailGeo = new THREE.SphereGeometry(1, 8, 6);
const trails = ['#ffffff', '#ffd23a', '#ff6a4a'].map(col => { const im = new THREE.InstancedMesh(trailGeo, toon(col, { emissive: col, ei: 0.9 }), 200); im.userData.noInk = true; im.castShadow = false; im.frustumCulled = false; scene.add(im); return im; });
const star = makeStar(); scene.add(star); const stars = [0, 1, 2, 3, 4, 5].map(() => makeStar('#ffe14a')); stars.forEach(s => scene.add(s));
const rings = [0, 1].map(() => { const r = mesh(new THREE.TorusGeometry(1, 0.08, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); r.userData.noInk = true; scene.add(r); return r; });
const arrows = [makeArrow('#ff3b2a', 1, 0.07), makeArrow('#ff3b2a', 1, 0.07), makeArrow('#2fc0ff', 1, 0.07)]; arrows.forEach(a => scene.add(a));
const puffs = Array.from({ length: 10 }, () => mesh(new THREE.SphereGeometry(1, 10, 8), toon('#e8dcc0', { emissive: '#ffffff', ei: 0.2 }), false, false)); puffs.forEach(c => scene.add(c));
const coins = Array.from({ length: 4 }, () => { const c = mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.01, 14), toon('#c8c8cc', { emissive: '#3a3a3a', ei: 0.3 })); scene.add(c); return c; });

const ctx = { THREE, scene, cam, preset, SETS, LINKS, SHOP, RANGE, hAt, willie, makers, olds, buyer, pro, rangers, cast, dimple, smooth, gutty, scuff, clubs, hammers, flows, trails, star, stars, rings, arrows, puffs, coins, U, poseStick, handPos, waveFlag };
const PROPS = [...balls, ...clubs, ...hammers, ...flows, ...trails, star, ...stars, ...rings, ...arrows, ...puffs, ...coins];
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  cast.forEach(c => c.scale.setScalar(c.userData.base)); balls.forEach(b => b.scale.setScalar(0.045));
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
  links.userData.sheep.forEach((s, i) => { s.userData.head.rotation.z = -0.5 - 0.3 * Math.max(0, Math.sin(f * 0.05 + i * 1.7)); });
  waveFlag(links.userData.pin.userData.flag, f); range.userData.flags.forEach((fl, i) => waveFlag(fl.userData.flag, f + i * 7));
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
