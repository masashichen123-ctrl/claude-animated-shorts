import * as THREE from 'three';
import { Pipeline } from './post.js';
import { makeSky } from './world.js';
import { toon, mesh } from './toon.js';
import * as U from './util.js';
import { makeStick, poseStick, handPos } from './stick.js';
import { makeCabin, makeHangar, makeLab, makeSkySet, makeSection, makeStar, makeArrow, makeDrill, makeHat, makePaper, makeWindowAssembly, CABIN, HANGAR, LAB, SKY, SECTION } from './sets.js';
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
  cabin: { sun: ['#ffdcaa', 2.4], dir: [1, 0.5, 0.35], hemi: ['#f4e6d6', '#5a4034', 0.62], fog: ['#cdb8a0', 10, 40], box: 9, sky: false },
  chaos: { sun: ['#ffdcaa', 2.0], dir: [1, 0.5, 0.35], hemi: ['#d8e0f0', '#5a4a4a', 0.6], fog: ['#c8ccd4', 7, 30], box: 9, sky: false },
  hangar: { sun: ['#ffe2b4', 2.4], dir: [-0.35, 0.75, -0.55], hemi: ['#d0dcf0', '#8a7a64', 1.05], fog: ['#cbbca4', 30, 170], box: 40, sky: true },
  sky: { sun: ['#ffd9a8', 2.5], dir: [0.55, 0.32, 0.75], hemi: ['#bcd6ff', '#fff0e0', 1.15], fog: ['#e4ecf6', 140, 900], box: 40, sky: true },
  sunset: { sun: ['#ffb070', 2.6], dir: [-0.6, 0.18, 0.75], hemi: ['#ffc8a0', '#ffe0c8', 1.0], fog: ['#f4c8a0', 120, 800], box: 40, sky: true },
  lab: { sun: ['#ffe0b4', 1.5], dir: [0.35, 0.65, 0.7], hemi: ['#ffe6cc', '#5a4030', 1.0], fog: ['#c8a888', 14, 50], box: 12, sky: false },
  section: { sun: ['#ffdcaa', 2.4], dir: [0.5, 0.55, 0.7], hemi: ['#cfe0ff', '#fff0e0', 1.15], fog: ['#e4ecf6', 60, 500], box: 10, sky: true },
};
function preset(name) { const p = PRESETS[name]; sun.color.set(p.sun[0]); sun.intensity = p.sun[1]; SUN_DIR.set(...p.dir).normalize(); hemi.color.set(p.hemi[0]); hemi.groundColor.set(p.hemi[1]); hemi.intensity = p.hemi[2];
  FOG.color.set(p.fog[0]); FOG.near = p.fog[1]; FOG.far = p.fog[2]; sky.visible = p.sky; sky.material.uniforms.sunDir.value.copy(SUN_DIR);
  if (name === 'sunset') { sky.material.uniforms.top.value.set('#3a5aa8'); sky.material.uniforms.mid.value.set('#d88a6a'); sky.material.uniforms.hor.value.set('#ffd2a0'); } else { sky.material.uniforms.top.value.set('#1667e0'); sky.material.uniforms.mid.value.set('#4f9bf2'); sky.material.uniforms.hor.value.set('#d6ebff'); }
  Object.assign(sun.shadow.camera, { left: -p.box, right: p.box, top: p.box, bottom: -p.box, near: 1, far: 400 }); sun.shadow.camera.updateProjectionMatrix(); }

const cabin = makeCabin(), hangar = makeHangar(), lab = makeLab(), skySet = makeSkySet(), section = makeSection();
const SETS = { cabin, hangar, lab, sky: skySet, section }; Object.values(SETS).forEach(s => scene.add(s));
// cracked window on the flying jet (exterior close-up), outer pane facing out (+z side of the jet)
const jetWin = makeWindowAssembly({ holeR: 0.02 }); jetWin.scale.setScalar(0.42); skySet.userData.jet.add(jetWin); { const w = skySet.userData.jet.userData.windows[13]; jetWin.position.copy(w.position).add(new THREE.Vector3(0, 0, 0.06)); jetWin.rotation.set(-0.47, Math.PI, 0); w.visible = false; }
const blowHole = mesh(new THREE.CircleGeometry(0.2, 18), toon('#0c0e14'), false, false); { const w = skySet.userData.jet.userData.windows[16]; blowHole.position.copy(w.position).add(new THREE.Vector3(0, 0, 0.06)); blowHole.rotation.x = -0.47; blowHole.scale.set(0.9, 1.15, 1); skySet.userData.jet.add(blowHole); }

// ---------- cast (same look in every scene) ----------
const tom = makeStick({ outfit: '#8fb3d9', top: 'slick', topColor: '#5a3a22', tie: '#23345e', glasses: true, pocket: true });
const kid = makeStick({ outfit: '#f0b429', top: 'cap', topColor: '#c0302a', scale: 0.82 });
const mom = makeStick({ outfit: '#a8443a', top: 'slick', topColor: '#6a3a22' });
const PAX = [['#4a5a6a', 'bowler', '#2a2a30'], ['#3f6e4a', 'slick', '#3a2a1a'], ['#6e3a2a', 'tophat', '#1d1b24'], ['#2f4a6e', 'bowler', '#3a2e2a'], ['#8a6a4a', 'slick', '#1b1512'], ['#5a4a6a', 'cap', '#3a3040'], ['#3a3a40', 'bowler', '#1d1b24'], ['#7a3a3a', 'slick', '#6a4a2a']];
const pax = PAX.map(([c, t, tc], i) => makeStick({ outfit: c, top: t, topColor: tc, tie: i % 2 ? '#e8c06a' : '#7a1e24', mustache: i % 3 === 0 }));
const workers = [0, 1, 2].map(i => makeStick({ outfit: ['#4a6a8a', '#6a5a3a', '#4a6a8a'][i], top: 'cap', topColor: '#2a3a4a', mustache: i === 1 }));
const stew = makeStick({ outfit: '#1f3560', top: 'cap', topColor: '#1f3560', bowtie: '#e8e0d0' });
const cast = [tom, kid, mom, ...pax, ...workers, stew]; cast.forEach(c => scene.add(c));
// props
const drill = makeDrill(); scene.add(drill);
const papers = Array.from({ length: 12 }, () => makePaper()); papers.forEach(p => scene.add(p));
const hats = Array.from({ length: 3 }, (_, i) => makeHat(['#3a3030', '#5a4a3a', '#2a3040'][i])); hats.forEach(h => scene.add(h));
const star = makeStar(); scene.add(star);
const chips = Array.from({ length: 16 }, () => mesh(new THREE.BoxGeometry(0.02, 0.006, 0.012), toon('#eef6ff', { emissive: '#ffffff', ei: 0.5 }), false, false)); chips.forEach(c => scene.add(c));
const debris = Array.from({ length: 10 }, () => mesh(new THREE.BoxGeometry(0.12, 0.08, 0.04), toon('#cfd6de'), false, false)); debris.forEach(c => scene.add(c));
const puffs = Array.from({ length: 8 }, () => mesh(new THREE.SphereGeometry(1, 12, 8), toon('#ffffff', { emissive: '#ffffff', ei: 0.6 }), false, false)); puffs.forEach(c => scene.add(c));
const streaks = Array.from({ length: 14 }, () => mesh(new THREE.BoxGeometry(0.6, 0.012, 0.012), toon('#ffffff', { emissive: '#ffffff', ei: 1, transparent: true, opacity: 0.7 }), false, false)); streaks.forEach(c => scene.add(c));
const ring = mesh(new THREE.TorusGeometry(1, 0.09, 8, 48), toon('#ff3b2a', { emissive: '#ff3b2a', ei: 1, transparent: true }), false, false); ring.userData.noInk = true; scene.add(ring);
const bigArrows = Array.from({ length: 5 }, (_, i) => makeArrow(i < 3 ? '#ff7a2a' : '#4a9aff', 1, 0.07)); bigArrows.forEach(a => scene.add(a));

const ctx = { THREE, scene, cam, sun, hemi, FOG, preset, SETS, CABIN, HANGAR, LAB, SKY, SECTION, tom, kid, mom, pax, workers, stew, cast, drill, papers, hats, star, chips, debris, puffs, streaks, bigArrows, jetWin, ring, blowHole, U, poseStick, handPos };
const PROPS = [ring, blowHole, drill, ...papers, ...hats, star, ...chips, ...debris, ...puffs, ...streaks, ...bigArrows];
function reset() {
  for (const o of [...cast, ...PROPS]) { o.visible = false; if (o === blowHole) continue; o.rotation.set(0, 0, 0); o.scale.setScalar(1); }
  cast.forEach(c => c.scale.setScalar(c.userData.base));
  cabin.userData.seats.forEach(st => st.visible = true);
  const hero = cabin.userData.hero.userData; hero.crack(0); [hero.inner, hero.middle, hero.outer].forEach(p => { p.visible = true; p.material.emissive.set(p.material.color); p.material.emissiveIntensity = 0.25; }); hero.hole.visible = true; hero.hole.scale.setScalar(1);
  const rw = lab.userData.rig.userData.win.userData; rw.hole.visible = true; rw.outer.material.emissive.set(rw.outer.material.color); rw.outer.material.emissiveIntensity = 0.25; rw.hole.scale.setScalar(1); rw.middle.material.emissive.set(rw.middle.material.color); rw.middle.material.emissiveIntensity = 0.25; hero.inner.material.emissive.set(hero.inner.material.color); lab.userData.rig.userData.needle.rotation.z = 2.2;
  jetWin.userData.crack(0); const sj = skySet.userData.jet; sj.userData.windows.forEach(w => { w.position.y = 0.75; }); sj.position.set(0, 0, 0); sj.rotation.set(0, 0, 0);
  const sd = section.userData; sd.parts.forEach(p => p.visible = false); sd.arrows.forEach(a => a.visible = false); sd.greens.forEach(a => a.visible = false);
  sd.P.outer.material.emissive.set('#a8d4ff'); sd.P.outer.material.emissiveIntensity = 0.35; sd.P.inner.material.emissive.set('#cfe8ff'); sd.P.inner.material.emissiveIntensity = 0.35;
}

// ---------- captions (one word at a time, 70% height) ----------
const CAPS = await (await fetch('./voice/captions.json')).json();
const outC = document.createElement('canvas'); outC.width = W; outC.height = H; outC.id = 'out'; document.body.appendChild(outC); const og = outC.getContext('2d');
await document.fonts.load(`900 100px "Nunito"`);
function caption(f) { const t = f / 30; const c = CAPS.find(x => t >= x.s && t < x.e); if (!c) return; const s = H / 1920; const k = Math.min(1, (t - c.s) * 30 / 3); const sc = 1.18 - 0.18 * U.smooth(k);
  og.save(); og.translate(W / 2, H * 0.7); og.scale(sc, sc); og.font = `900 ${Math.round(104 * s)}px "Nunito"`; og.textAlign = 'center'; og.textBaseline = 'middle'; og.lineJoin = 'round'; og.miterLimit = 2;
  og.shadowColor = 'rgba(0,0,0,0.45)'; og.shadowBlur = 22 * s; og.shadowOffsetY = 8 * s; og.lineWidth = 22 * s; og.strokeStyle = '#000'; og.strokeText(c.w, 0, 0); og.shadowColor = 'transparent';
  og.fillStyle = '#ffffff'; og.fillText(c.w, 0, 0); og.restore(); }

window.renderFrame = (f, force) => {
  reset();
  let shot = SHOTS[SHOTS.length - 1];
  if (force !== undefined && force !== null) shot = SHOTS[force]; else for (const s of SHOTS) if (f >= s.a && f < s.b) { shot = s; break; }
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
window.shotIndexAt = f => SHOTS.findIndex(s => f >= s.a && f < s.b);
window.__c = ctx; window.DURATION = DURATION; window.ready = true;
