import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeCabin, makeGate, makeSkySet, makeLab, makeAirliner, makeStairs, makeCup, makeBackpack, makeHeart, makeZ, makeBubble, makeStain, makeDoorway, makeStar, makeArrow, ecgTex, seatX, rowZ, CABIN, CAB, GATE, LAB, SKY } from './sets.js';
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
const SKYC = { day: ['#3a78d0', '#7aaee6', '#e8f0fa'], sunset: ['#2a3a7a', '#e08a6a', '#ffd0a0'] };
const PRESETS = {
  cabin: { sun: ['#ffe6bc', 3.0], dir: [0.86, 0.36, 0.3], hemi: ['#f2f4ff', '#d8d2c8', 1.35], fog: ['#cfe0f4', 40, 160], box: 14, sky: 'day' },
  calm: { sun: ['#ffe2b4', 2.6], dir: [0.86, 0.3, 0.3], hemi: ['#e4ecff', '#d0cac0', 1.25], fog: ['#cfe0f4', 40, 160], box: 14, sky: 'day' },
  gate: { sun: ['#fff0d0', 2.6], dir: [-0.5, 0.55, 0.65], hemi: ['#cfe4ff', '#7a7a78', 1.1], fog: ['#dfe8f2', 80, 420], box: 40, sky: 'day' },
  sky: { sun: ['#fff4dc', 2.4], dir: [-0.4, 0.7, 0.5], hemi: ['#d4e6ff', '#9aa8c0', 1.25], fog: ['#cfe2f8', 120, 520], box: 40, sky: 'day' },
  sunset: { sun: ['#ffb070', 2.6], dir: [-0.6, 0.25, -0.75], hemi: ['#ffd0b0', '#6a5a7a', 1.1], fog: ['#f4b890', 100, 480], box: 40, sky: 'sunset' },
  lab: { sun: ['#ffffff', 1.6], dir: [0.3, 0.8, 0.5], hemi: ['#f4f8ff', '#9a9aa0', 1.4], fog: ['#e8ecf0', 30, 120], box: 14, sky: 'day' },
  retro: { sun: ['#ffd8a0', 2.2], dir: [-0.6, 0.55, 0.6], hemi: ['#f4e2c8', '#5a3a26', 1.0], fog: ['#c8a878', 20, 80], box: 12, sky: 'day' },
};

function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; const su = sky.material.uniforms; su.sunDir.value.copy(SUN_DIR); const sc = SKYC[p.sky]; su.top.value.set(sc[0]); su.mid.value.set(sc[1]); su.hor.value.set(sc[2]); su.sunCol.value.set('#fff4d8');
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 400 }); sun.shadow.camera.updateProjectionMatrix(); }

const ECG = ecgTex();
const cabin = makeCabin(), gate = makeGate(), skyset = makeSkySet(), lab = makeLab(ECG);
const SETS = { cabin, gate, sky: skyset, lab }; Object.values(SETS).forEach(s => scene.add(s));
// ECG monitor: scrolling trace, bpm + colour
function drawEcg(f, bpm, col = '#ff4a5a', label = '') { const { c, t } = ECG; const g = c.getContext('2d'); const w = c.width, h = c.height; g.fillStyle = '#0b1220'; g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(80,140,200,0.18)'; g.lineWidth = 2; for (let x = 0; x < w; x += 64) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y < h; y += 64) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  const per = 60 / bpm * 30 * 6; const head = (f * 6) % w; g.strokeStyle = col; g.lineWidth = 7; g.lineJoin = 'round'; g.shadowColor = col; g.shadowBlur = 18; g.beginPath();
  for (let x = 0; x < w - 200; x += 2) { const ph = ((x + f * 6) % per) / per; let y = 0; if (ph > 0.1 && ph < 0.14) y = -Math.sin((ph - 0.1) / 0.04 * Math.PI) * 30; else if (ph > 0.2 && ph < 0.22) y = 30 * ((ph - 0.2) / 0.02); else if (ph > 0.22 && ph < 0.25) y = 30 - 210 * ((ph - 0.22) / 0.03); else if (ph > 0.25 && ph < 0.28) y = -180 + 230 * ((ph - 0.25) / 0.03); else if (ph > 0.28 && ph < 0.3) y = 50 - 50 * ((ph - 0.28) / 0.02); else if (ph > 0.4 && ph < 0.5) y = -Math.sin((ph - 0.4) / 0.1 * Math.PI) * 45;
    const yy = h * 0.55 + y; x ? g.lineTo(x, yy) : g.moveTo(x, yy); } g.stroke(); g.shadowBlur = 0;
  g.fillStyle = col; g.font = '900 120px Nunito, sans-serif'; g.textAlign = 'right'; g.fillText(String(Math.round(bpm)), w - 30, 150); g.font = '900 44px Nunito, sans-serif'; g.fillText('BPM', w - 30, 205);
  g.fillStyle = '#ff4a5a'; g.font = '900 80px Nunito, sans-serif'; g.textAlign = 'right'; g.fillText('♥', w - 40, 320); if (label) { g.fillStyle = '#ffffff'; g.textAlign = 'left'; g.font = '900 48px Nunito, sans-serif'; g.fillText(label, 30, 70); } t.needsUpdate = true; }
drawEcg(0, 72);

// ---------- cast ----------
const leo = makeStick({ outfit: '#e07a2a', top: 'cap', topColor: '#3a3a40', glasses: false });
const attendant = makeStick({ outfit: '#1e2c52', tie: '#d83a3a', top: 'slick', topColor: '#2a1a12' });
const PAX = [['#7a3a5a', 'slick', '#1b1512'], ['#3a6a4a', 'bowler', '#1d1b24'], ['#8a6a4a', 'buzz', '#3a2a1a'], ['#5a4a6a', 'cap', '#2a2a30'], ['#2a5a6a', 'slick', '#5a3a1a'], ['#9a4a2a', 'buzz', '#1b1512'],
  ['#4a4a52', 'tophat', '#1d1b24'], ['#6a7a3a', 'slick', '#a87a4a'], ['#3a3a6a', 'buzz', '#2a1a12'], ['#8a3a3a', 'cap', '#e8e4dc'], ['#5a6a7a', 'slick', '#1b1512'], ['#7a6a3a', 'buzz', '#3a2a1a']];
const pax = PAX.map(([c, t, tc], i) => makeStick({ outfit: c, top: t, topColor: tc, glasses: i % 4 === 1, mustache: i % 5 === 2, tie: i % 3 === 0 ? '#e8c06a' : undefined }));
const sci = makeStick({ outfit: '#f6f6f2', top: 'slick', topColor: '#4a3a2a', glasses: true, tie: '#2f5fbf' });
const designer = makeStick({ outfit: '#6a4a2a', outfit2: '#d8c8a0', bowtie: '#b82020', top: 'slick', topColor: '#1b1512', glasses: true, mustache: true });
const ground = makeStick({ outfit: '#f0d020', top: 'cap', topColor: '#ff7a1a' });
const cast = [leo, attendant, ...pax, sci, designer, ground]; cast.forEach(c => scene.add(c));
// ---------- props ----------
const planeG = makeAirliner(), planeF = makeAirliner({ gear: false }); scene.add(planeG, planeF);
const stairs = makeStairs(); scene.add(stairs);
const doorway = makeDoorway(); scene.add(doorway);
const trailM = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.5, depthWrite: false }); const trails = [0, 1].map(() => { const tg = new THREE.CylinderGeometry(0.35, 0.05, 60, 12, 1, true); tg.rotateX(Math.PI / 2); tg.translate(0, 0, -30); const m = mesh(tg, trailM, false, false); m.userData.noInk = true; scene.add(m); return m; });
const cups = [makeCup(), makeCup(), makeCup()]; cups.forEach(c => scene.add(c));
const stains = [makeStain('#5a3418'), makeStain('#1e3470')]; stains.forEach(s => scene.add(s));
const drops = Array.from({ length: 14 }, () => { const d = mesh(new THREE.SphereGeometry(0.035, 8, 6), toon('#5a3418', { emissive: '#3a1a08', ei: 0.3 }), false, false); d.scale.set(1, 1.5, 1); scene.add(d); return d; });
const backpack = makeBackpack(); scene.add(backpack);
const hearts = [makeHeart(), makeHeart()]; hearts.forEach(h => scene.add(h));
const zs = Array.from({ length: 8 }, () => makeZ()); zs.forEach(z => scene.add(z));
const bubble = makeBubble(); scene.add(bubble);
const star = makeStar(); scene.add(star); const stars = [0, 1, 2, 3, 4, 5].map(() => makeStar('#ffe14a')); stars.forEach(s => scene.add(s));
const rings = [0, 1].map(() => { const r = mesh(new THREE.TorusGeometry(1, 0.08, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); r.userData.noInk = true; scene.add(r); return r; });
const pointer = new THREE.Group(); { const rod = mesh(new THREE.CylinderGeometry(0.022, 0.034, 1, 10), toon('#6a4424')); rod.position.y = 0.5; pointer.add(rod); const tip = mesh(new THREE.SphereGeometry(0.04, 10, 8), toon('#f2ead8')); tip.position.y = 1; pointer.add(tip); } scene.add(pointer);
const arrows = [makeArrow('#ff3b2a', 1, 0.07), makeArrow('#ffd23a', 1, 0.07)]; arrows.forEach(a => scene.add(a));
const puffs = Array.from({ length: 12 }, () => mesh(new THREE.SphereGeometry(1, 10, 8), toon('#f4f4f4', { emissive: '#ffffff', ei: 0.3 }), false, false)); puffs.forEach(c => scene.add(c));
const sparkles = Array.from({ length: 10 }, () => makeStar('#ffffff')); sparkles.forEach(s => scene.add(s));

const ctx = { doorway, trails, THREE, scene, cam, preset, SETS, CAB, GATE, LAB, SKY, CABIN, seatX, rowZ, cabin, lab, gate, leo, attendant, pax, sci, designer, ground, cast, planeG, planeF, stairs, cups, stains, drops, backpack, hearts, zs, bubble, star, stars, rings, arrows, pointer, puffs, sparkles, U, poseStick, handPos, drawEcg };
const PROPS = [planeG, planeF, stairs, doorway, ...trails, ...cups, ...stains, ...drops, backpack, ...hearts, ...zs, bubble, star, ...stars, ...rings, ...arrows, pointer, ...puffs, ...sparkles];
const BLUE = '#2f5fbf';
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  cast.forEach(c => c.scale.setScalar(c.userData.base)); cabin.userData.fab.forEach(m => m.color.set(BLUE)); lab.userData.fabBeige.color.set('#e4d6b8');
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
  cabin.userData.tick(f);
  return look;
}
window.renderFrame = (f) => {
  const look = prep(f);
  if (q.get('caponly')) { og.clearRect(0, 0, W, H); caption(f); return true; }
  look.tint ??= '#ffffff'; look.sat ??= 1.12; pipe.render(scene, cam, look);
  og.imageSmoothingEnabled = true; og.imageSmoothingQuality = 'high'; og.drawImage(renderer.domElement, 0, 0, W, H); if (!q.get('nocap')) caption(f);
  return true;
};
window.__c = ctx; window.__x = { prep, scene, sky, sun, hemi, FOG, SUN_DIR, cam, ECG, SETS, W, H }; window.DURATION = DURATION; window.ready = true;
