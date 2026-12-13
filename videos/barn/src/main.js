import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { cloud } from './lib.js';
import { makeFarm, makeStore, makeBucket, makePaddle, makeBrush, makeJug, makeMilkCan, makeSack, makeRustTin, makeHorseshoe, makeFlax, makeMold, makeStar, makeArrow, makeBubble, makeHeart, makeBarn, FARM, STORE, RED, BARE } from './sets.js';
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
const SKYC = { day: ['#3a78d0', '#7aaee6', '#e8f0fa'], morning: ['#4a86d0', '#9cc2ea', '#f6e6c8'], rain: ['#6a7480', '#8a949e', '#b4bcc4'], sunset: ['#3a4a9a', '#e88a6a', '#ffd08a'] };
// fog: [colour, near, far] — Blender applies the same linear fog in compose from the depth pass
const PRESETS = {
  morning: { sun: ['#ffe2b8', 2.6], dir: [0.55, 0.45, 0.7], hemi: ['#dfeaf8', '#8a7a50', 1.15], fog: ['#f0e6d0', 60, 420], box: 32, sky: 'morning' },
  day: { sun: ['#fff2d8', 2.8], dir: [0.5, 0.7, 0.5], hemi: ['#d8e6ff', '#8a8a5a', 1.15], fog: ['#e4eef8', 80, 460], box: 32, sky: 'day' },
  rain: { sun: ['#e8ecf2', 1.2], dir: [0.4, 0.8, 0.5], hemi: ['#c8d0da', '#5a6050', 1.5], fog: ['#a8b0ba', 25, 200], box: 32, sky: 'rain' },
  sunset: { sun: ['#ffb070', 2.6], dir: [-0.7, 0.25, 0.65], hemi: ['#ffd0b0', '#6a5a7a', 1.05], fog: ['#f4c09a', 60, 380], box: 40, sky: 'sunset' },
  store: { sun: ['#ffd8a0', 2.0], dir: [-0.6, 0.6, 0.55], hemi: ['#f4e2c8', '#5a3a26', 1.2], fog: ['#c8a878', 60, 400], box: 12, sky: 'day' },
};
function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; const su = sky.material.uniforms; su.sunDir.value.copy(SUN_DIR); const sc = SKYC[p.sky]; su.top.value.set(sc[0]); su.mid.value.set(sc[1]); su.hor.value.set(sc[2]); su.sunCol.value.set('#fff4d8');
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 400 }); sun.shadow.camera.updateProjectionMatrix(); }

await document.fonts.load(`900 100px "Nunito"`);
const farm = makeFarm(), store = makeStore();
const SETS = { farm, store }; Object.values(SETS).forEach(s => scene.add(s));
const BARN = farm.userData.barn;

// ---------- cast ----------
const farmer = makeStick({ outfit: '#c8402a', outfit2: '#3a5a8a', top: 'straw', mustache: true });
const wife = makeStick({ outfit: '#5a8ac8', apron: '#f4efe4', top: 'bob', topColor: '#8a4a2a', scale: 0.95 });
const kid = makeStick({ outfit: '#e8a020', top: 'straw', scale: 0.72 });
const keeper = makeStick({ outfit: '#f2ece0', apron: '#2a5a3a', top: 'slick', topColor: '#2a1a12', bowtie: '#a82020', glasses: true, mustache: true });
const neighbours = [['#3a6a3a', 'straw', '#e8c868'], ['#6a3a2a', 'flatcap', '#4a3a2a'], ['#2a4a6a', 'straw', '#d8b858']].map(([c, t, tc]) => makeStick({ outfit: c, top: t, topColor: tc }));
const cast = [farmer, wife, kid, keeper, ...neighbours]; cast.forEach(c => scene.add(c));
// ---------- props ----------
const bucket = makeBucket(); const paddle = makePaddle(), brush = makeBrush(); const oil = makeJug('LINSEED\nOIL', '#7a5a10', '#e8d8a0'); const milk = makeMilkCan(), lime = makeSack('LIME'), rust = makeRustTin(), shoe = makeHorseshoe(), flax = makeFlax();
const props1 = [bucket, paddle, brush, oil, milk, lime, rust, shoe, flax]; props1.forEach(p => scene.add(p));
// pour stream (unit height, top at origin, hangs down -y), ripple on the liquid, a few drops
const stream = mesh(new THREE.CylinderGeometry(1, 0.8, 1, 12, 1, true), toon('#e8c860', { emissive: '#e8c860', ei: 0.2 }), false, false); stream.geometry.translate(0, -0.5, 0); scene.add(stream);
const ripple = mesh(new THREE.TorusGeometry(1, 0.06, 5, 28), toon('#ffffff', { emissive: '#ffffff', ei: 0.2 }), false, false); scene.add(ripple);
const pdrops = Array.from({ length: 6 }, () => { const d = mesh(new THREE.SphereGeometry(1, 8, 6), toon('#e8c860'), false, false); scene.add(d); return d; });
const grains = Array.from({ length: 24 }, () => { const d = mesh(new THREE.BoxGeometry(1, 1, 1), toon('#9a4a22'), false, false); scene.add(d); return d; });
const molds = Array.from({ length: 9 }, () => makeMold()); molds.forEach(m => scene.add(m));
// red paint coat: a plane that wipes across the front wall (scaled on x from the left edge)
const coatM = toon(RED); const coat = mesh(new THREE.PlaneGeometry(1, 1), coatM, false, true); coat.geometry.translate(0.5, 0.5, 0); scene.add(coat);
const bubble = makeBubble(); scene.add(bubble);
const stars = [0, 1, 2, 3, 4, 5].map(() => makeStar('#ffe14a')); stars.forEach(s => scene.add(s));
const sparkles = Array.from({ length: 10 }, () => makeStar('#ffffff')); sparkles.forEach(s => scene.add(s));
const rings = [0, 1, 2].map(() => { const r = mesh(new THREE.TorusGeometry(1, 0.08, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); r.userData.noInk = true; scene.add(r); return r; });
const arrows = [makeArrow('#ff3b2a', 1, 0.07), makeArrow('#ffd23a', 1, 0.07)]; arrows.forEach(a => scene.add(a));
const puffs = Array.from({ length: 12 }, () => mesh(new THREE.SphereGeometry(1, 10, 8), toon('#f4f4f4', { emissive: '#ffffff', ei: 0.3 }), false, false)); puffs.forEach(c => scene.add(c));
const hearts = [makeHeart(), makeHeart()]; hearts.forEach(h => scene.add(h));
// rain: 3 layers x 2 stacked copies of thin streaks, scrolled per frame (no ink)
function rainGeom(n, seed) { const pos = [], nor = []; const base = new THREE.BoxGeometry(0.018, 0.42, 0.018).toNonIndexed(); const bp = base.attributes.position.array, bn = base.attributes.normal.array; let sd = seed; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < n; i++) { const x = (rnd() - 0.5) * 22, y = rnd() * 10, z = (rnd() - 0.5) * 22; for (let k = 0; k < bp.length; k += 3) { pos.push(bp[k] + x, bp[k + 1] + y, bp[k + 2] + z); nor.push(bn[k], bn[k + 1], bn[k + 2]); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); return g; }
const rainMat = toon('#dfe8f2', { emissive: '#cfe0f0', ei: 0.6 });
const rain = new THREE.Group(); rain.userData.layers = [0, 1, 2].map(i => { const L = new THREE.Group(); const gm = rainGeom(500, 7 + i * 131); for (const k of [0, 1]) { const m = mesh(gm, rainMat, false, false); m.userData.noInk = true; m.position.y = k * 10; L.add(m); } rain.add(L); return L; }); scene.add(rain);
const rainCloud = cloud(U.rng(5), toon('#7a828c'), 4); scene.add(rainCloud);
// splash drops that bounce off the painted wall
const drops = Array.from({ length: 10 }, () => { const d = mesh(new THREE.SphereGeometry(0.06, 8, 6), toon('#dfeaf6', { emissive: '#ffffff', ei: 0.4 }), false, false); d.scale.y = 1.4; d.userData.noInk = true; scene.add(d); return d; });
// a little calendar card for "for years" (pages fly off)
const pages = Array.from({ length: 4 }, (_, i) => { const c = document.createElement('canvas'); c.width = 256; c.height = 300; const g = c.getContext('2d'); g.fillStyle = '#f6efe0'; g.fillRect(0, 0, 256, 300); g.fillStyle = '#a8281e'; g.fillRect(0, 0, 256, 70); g.fillStyle = '#fff'; g.font = '900 46px Nunito'; g.textAlign = 'center'; g.fillText('YEAR', 128, 52); g.fillStyle = '#2a1a10'; g.font = '900 120px Nunito'; g.fillText(String(1851 + i * 5), 128, 210);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.name = 'ttxtyear' + i; const m = mesh(new THREE.PlaneGeometry(0.85, 1.0), toon('#ffffff', { map: t, side: THREE.DoubleSide }), false, false); scene.add(m); return m; });

const ctx = { THREE, scene, cam, preset, SETS, FARM, STORE, RED, BARE, farm, store, BARN, farmer, wife, kid, keeper, neighbours, cast, bucket, paddle, brush, oil, milk, lime, rust, shoe, flax, molds, coat, bubble, stars, sparkles, rings, arrows, puffs, hearts, rain, rainCloud, drops, pages, stream, ripple, pdrops, grains,
  U, poseStick, handPos };
const PROPS = [...props1, ...molds, coat, bubble, ...stars, ...sparkles, ...rings, ...arrows, ...puffs, ...hearts, rain, rainCloud, ...drops, ...pages, stream, ripple, ...pdrops, ...grains];
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  cast.forEach(c => c.scale.setScalar(c.userData.base));
  BARN.userData.wall.color.set(RED); bucket.userData.liq.color.set('#f4f0e6'); bucket.userData.liq.emissive.set('#f4f0e6');
  BARN.userData.doors.forEach((d, i) => d.position.x = (i ? 1 : -1) * 1.6);
  farm.userData.farBarns.forEach(b => b.visible = true); farm.userData.post.visible = true;
  store.userData.cans.forEach(({ c }) => c.scale.setScalar(1)); store.userData.tags.forEach(t => t.scale.setScalar(1));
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
  if (look.set === 'farm') { farm.userData.fan.rotation.z = -f * 0.09; farm.userData.birds.forEach((b, i) => { const a = f * 0.006 + i * 1.26, R = 26 + i * 3; b.visible = !look.noBirds; b.position.set(Math.cos(a) * R, 15 + i * 1.3 + Math.sin(f * 0.05 + i) * 0.8, -6 + Math.sin(a) * R * 0.5); b.rotation.y = -a; const fl = Math.sin(f * 0.5 + i * 2) * 0.5; b.userData.wings[0].rotation.z = fl; b.userData.wings[1].rotation.z = -fl; }); }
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
