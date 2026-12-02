// "The Clock a Carpenter Built to Find the Sea" — scene, shots and render entry.
// Every frame is a pure function of its frame number: window.renderFrame(f).
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { Character, loadCharImages } from './chars.js';
import { makeDrumClock, makePendulumClock, makeWatch, makeGlobe, Label, paper, loadSeaClock, seaClockInstance, FONT, roundRect } from './props.js';
import { makeSky, makeOcean, makeShip, makeLand, makeWorkshop, makeBoardroom, waveHeight } from './world.js';
import { T, SHOTS, TRANSITIONS, FPS, DURATION, VO } from './timeline.js';

const W = 1080, H = 1920;
const P = new URLSearchParams(location.search);
const SCALE = parseFloat(P.get('scale') || '1');           // 0.5 for quick stills
const RW = Math.round(W * SCALE), RH = Math.round(H * SCALE);

// ---------- renderer & post ----------
const glCanvas = document.createElement('canvas');
const renderer = new THREE.WebGLRenderer({ canvas: glCanvas, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(RW, RH, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 2000);
const rt = new THREE.WebGLRenderTarget(RW, RH, { samples: 4, type: THREE.HalfFloatType });
const composer = new EffectComposer(renderer, rt); composer.setPixelRatio(1); composer.setSize(RW, RH);
composer.addPass(new RenderPass(scene, camera));
const bokeh = new BokehPass(scene, camera, { focus: 5, aperture: 0.0, maxblur: 0.008 });
composer.addPass(bokeh);
composer.addPass(new OutputPass());

// ---------- output canvas (composite, transitions, captions) ----------
const out = document.getElementById('out'); out.width = RW; out.height = RH; const og = out.getContext('2d');
const bufA = document.createElement('canvas'); bufA.width = RW; bufA.height = RH; const ag = bufA.getContext('2d');

// ---------- lights ----------
const sun = new THREE.DirectionalLight(0xffffff, 3); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02;
Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 80 });
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight(0xbfd8ff, 0x6b5440, 1.0); scene.add(hemi);
const lamp = new THREE.PointLight(0xffb866, 0, 12, 1.6); scene.add(lamp);

const LIGHTS = {
  dawn: { top: '#5b86c9', hor: '#f6c79a', sunCol: '#ffd3a1', sunI: 3.0, sunDir: [0.35, 0.3, -1], hemiSky: '#c4d2f0', hemiGnd: '#8a6b54', hemiI: 1.7, fog: '#e9c9ab', fogN: 60, fogF: 700, water: ['#1f5c88', '#4a96b6', '#e9c9ab'] },
  day: { top: '#3f7fd0', hor: '#bcd5ee', sunCol: '#fff1d8', sunI: 3.4, sunDir: [0.55, 0.75, -0.6], hemiSky: '#cfe2ff', hemiGnd: '#7d6247', hemiI: 1.25, fog: '#bcd5ee', fogN: 80, fogF: 800, water: ['#1d5a86', '#3f93b8', '#bcd6ee'] },
  storm: { top: '#4b5d78', hor: '#9aa8b8', sunCol: '#dfe6f0', sunI: 2.2, sunDir: [0.4, 0.6, -0.7], hemiSky: '#a9b8cc', hemiGnd: '#5d5247', hemiI: 1.3, fog: '#9aa8b8', fogN: 40, fogF: 500, water: ['#254a63', '#4a7c93', '#9aa8b8'] },
  tropic: { top: '#2f86d6', hor: '#c9e4f2', sunCol: '#fff4d8', sunI: 3.6, sunDir: [0.4, 0.85, -0.4], hemiSky: '#d6ecff', hemiGnd: '#80684a', hemiI: 1.3, fog: '#c9e4f2', fogN: 90, fogF: 800, water: ['#1a6e95', '#3fb1c9', '#c9e4f2'] },
  golden: { top: '#6c78b8', hor: '#ffc887', sunCol: '#ffbf7a', sunI: 3.2, sunDir: [-0.3, 0.25, -1], hemiSky: '#c9b8e0', hemiGnd: '#7d5b4a', hemiI: 1.6, fog: '#f2c08f', fogN: 60, fogF: 650, water: ['#2a4f7a', '#5a84a8', '#f2c08f'] },
  workshop: { interior: true, sunCol: '#ffe2b0', sunI: 3.2, sunDir: [-0.5, 0.55, 0.9], hemiSky: '#ffe9cc', hemiGnd: '#5a3d2a', hemiI: 0.95, lamp: 9, fog: '#2a1d16', fogN: 30, fogF: 80 },
  board: { interior: true, sunCol: '#fff0d6', sunI: 2.6, sunDir: [-0.4, 0.6, 0.9], hemiSky: '#e8eee2', hemiGnd: '#3d2e22', hemiI: 0.9, lamp: 6, fog: '#202620', fogN: 30, fogF: 80 },
};

// ---------- sets ----------
const sea = new THREE.Group(); scene.add(sea);
const sky = makeSky(); sea.add(sky);
const ocean = makeOcean(); sea.add(ocean);
const ship = makeShip(); sea.add(ship);
const rig = new THREE.Group(); sea.add(rig);                // camera rig follows the ship partly
const headland = makeLand('headland'); headland.position.set(-260, -3, -420); sea.add(headland);
const island = makeLand('island'); island.position.set(180, -2, -380); sea.add(island);
const workshop = makeWorkshop(); workshop.position.set(500, 0, 0); scene.add(workshop);
const board = makeBoardroom(); board.position.set(-500, 0, 0); scene.add(board);

// ---------- props ----------
const clockShip = makeDrumClock({ glow: 0.3 }), clockHome = makeDrumClock({ glow: 0.3 });
const globe = makeGlobe(0.34);
const pendClock = makePendulumClock();
const watch = makeWatch();
const lblShip = new Label(0.62, 0.2, { size: 0.42 }), lblHome = new Label(0.62, 0.2, { size: 0.42 });
const lblBig = new Label(1.4, 0.36, { size: 0.5, bg: 'rgba(255,248,230,0.97)' });
// screen-space info card (always inside the frame, top safe area)
let CARD = null;
function card(text, color = '#2a1a2c', amt = 1) { CARD = amt > 0.01 ? { text, color, amt } : null; }
function drawCard(g) {
  if (!CARD) return; const k = RW / W, fs = 50 * k;
  g.save(); g.font = `bold ${fs}px ${FONT}`; g.textBaseline = 'middle'; g.textAlign = 'center';
  const tw = g.measureText(CARD.text).width, pw = 34 * k, ph = 22 * k, cx = RW / 2, cy = 300 * k;
  const a = CARD.amt; g.globalAlpha = a; g.translate(cx, cy); g.scale(0.85 + 0.15 * a, 0.85 + 0.15 * a);
  g.fillStyle = 'rgba(255,248,230,0.96)'; roundRect(g, -tw / 2 - pw, -fs / 2 - ph, tw + 2 * pw, fs + 2 * ph, 22 * k); g.fill();
  g.lineWidth = 5 * k; g.strokeStyle = '#2a1a2c'; g.stroke();
  g.fillStyle = CARD.color; g.fillText(CARD.text, 0, 2 * k); g.restore();
}
const lblPlate = new Label(0.36, 0.14, { size: 0.55 });
const lblPlate2 = new Label(0.36, 0.14, { size: 0.55 });
const lblCal = new Label(0.7, 0.5, { size: 0.42, bg: 'rgba(250,244,228,1)' });
const chart = paper('paper_chart', 0.8);
const pinsGroup = new THREE.Group();
const mkPin = (col) => { const g = new THREE.Group(); const s = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.006, 0.1, 6), new THREE.MeshStandardMaterial({ color: 0x333333 })); s.position.y = 0.05; const h = new THREE.Mesh(new THREE.SphereGeometry(0.028, 12, 8), new THREE.MeshStandardMaterial({ color: col, roughness: 0.4 })); h.position.y = 0.1; g.add(s, h); g.traverse(o => o.castShadow = true); return g; };
const pinOfficer = mkPin(0xd23a2a), pinClock = mkPin(0xf2c21a); pinsGroup.add(pinOfficer, pinClock);
const papers = { gears: paper('paper_gears', 0.42), letter: paper('paper_letter', 0.32), ledger: paper('paper_ledger', 0.4), scroll: paper('paper_scroll', 0.45) };
const pamphlets = Array.from({ length: 9 }, () => paper('paper_pamphlets', 0.42));
const spring = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({ length: 60 }, (_, i) => new THREE.Vector3(Math.cos(i * 0.7) * 0.03, i * 0.004, Math.sin(i * 0.7) * 0.03))), 120, 0.004, 6), new THREE.MeshStandardMaterial({ color: 0xbfc3c8, metalness: 0.8, roughness: 0.3 }));
// snow + sparkle particles (deterministic per frame)
const snowGeo = new THREE.BufferGeometry(); const NS = 500; snowGeo.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(NS * 3), 3));
const snow = new THREE.Points(snowGeo, new THREE.PointsMaterial({ color: 0xffffff, size: 0.06, transparent: true, opacity: 0.9, depthWrite: false })); scene.add(snow);
const shavGeo = new THREE.BufferGeometry(); shavGeo.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(60 * 3), 3));
const shavings = new THREE.Points(shavGeo, new THREE.PointsMaterial({ color: 0xf0cf98, size: 0.035 })); scene.add(shavings);

let seaClock = null, H1 = null, H2 = null, H3 = null, copies = [];
const chars = {};

window.setup = async () => {
  const imgs = await loadCharImages('/assets/costumes');
  chars.nav = new Character(imgs, { costume: 'navigator', headwear: 'hat_tricorn', seed: 1 });
  chars.sail1 = new Character(imgs, { costume: 'sailor', headwear: 'cap_sailor', seed: 2, scale: 0.97 });
  chars.sail2 = new Character(imgs, { costume: 'sailor', headwear: null, seed: 3, scale: 0.94 });
  chars.craft = new Character(imgs, { costume: 'craftsman', headwear: 'cap_workman', seed: 4 });
  chars.off1 = new Character(imgs, { costume: 'official', headwear: 'wig_grey', seed: 5 });
  chars.off2 = new Character(imgs, { costume: 'official', headwear: 'wig_grey', seed: 6, scale: 0.96 });
  chars.trav = new Character(imgs, { costume: 'sailor', headwear: 'hat_tricorn', seed: 7 });   // traveller with H4
  seaClock = await loadSeaClock('/assets/models/sea_clock_meshy7.glb');
  H1 = seaClockInstance(seaClock); H2 = seaClockInstance(seaClock, 0x8f7f70); H3 = seaClockInstance(seaClock, 0xd8c8a8);
  copies = [seaClockInstance(seaClock, 0xb0a090), seaClockInstance(seaClock, 0xc8b898)];
  await new Promise(r => setTimeout(r, 300));
  Object.values(papers).concat(pamphlets).concat([chart]).forEach(p => p.userData.fit());
  return { frames: Math.round(DURATION * FPS) };
};

// ---------- helpers ----------
const clamp01 = x => Math.min(1, Math.max(0, x));
const smooth = x => { x = clamp01(x); return x * x * x * (x * (x * 6 - 15) + 10); };
const ramp = (t, a, b) => smooth((t - a) / (b - a));
const lerp = (a, b, k) => a + (b - a) * k;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const lerpV = (a, b, k) => a.clone().lerp(b, k);
function hash(n) { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

function applyLight(name, setName) {
  const L = LIGHTS[name];
  sea.visible = setName === 'sea'; workshop.visible = setName === 'workshop'; board.visible = setName === 'board';
  sun.color.set(L.sunCol); sun.intensity = L.sunI;
  hemi.color.set(L.hemiSky); hemi.groundColor.set(L.hemiGnd); hemi.intensity = L.hemiI;
  scene.fog = new THREE.Fog(L.fog, L.fogN, L.fogF);
  scene.background = new THREE.Color(L.fog);
  lamp.intensity = L.lamp || 0;
  const d = V(...L.sunDir).normalize();
  if (!L.interior) {
    sky.material.uniforms.top.value.set(L.top); sky.material.uniforms.hor.value.set(L.hor);
    sky.material.uniforms.sunDir.value.copy(d); sky.material.uniforms.sunCol.value.set(L.sunCol);
    const u = ocean.material.uniforms; u.deep.value.set(L.water[0]); u.shallow.value.set(L.water[1]); u.skyC.value.set(L.water[2]);
    u.sunDir.value.copy(d); u.sunCol.value.set(L.sunCol);
    u.fogColor.value.set(L.fog); u.fogNear.value = L.fogN; u.fogFar.value = L.fogF;
  }
  return d;
}
// Shadow camera follows the subject so shadows stay crisp.
function aimSun(dir, target) { sun.target.position.copy(target); sun.position.copy(target).addScaledVector(dir, 30); sun.target.updateMatrixWorld(); }

function shipMotion(t, rollAmp = 1) {
  const heave = waveHeight(0, 0, t) * 0.35;
  ship.position.set(0, heave + 1.25, 0);
  ship.rotation.set(0.018 * Math.sin(t * 2 * Math.PI / 4.6) * rollAmp, 0, 0.045 * Math.sin(t * 2 * Math.PI / 6.2 + 0.7) * rollAmp + 0.012 * Math.sin(t * 2.7) * rollAmp);
  ocean.material.uniforms.t.value = t; ocean.material.uniforms.drift.value = t * 1.6;
  ship.userData.flag.rotation.y = 0.2 * Math.sin(t * 3.1);
  // rig: follows position fully, rotation 35 %
  rig.position.copy(ship.position); rig.rotation.set(ship.rotation.x * 0.35, 0, ship.rotation.z * 0.35);
  ship.updateMatrixWorld(true); rig.updateMatrixWorld(true);
}
// place a camera in rig space (ship-relative)
function camRig(pos, look, fov = 40, roll = 0) {
  camera.fov = fov; camera.updateProjectionMatrix();
  camera.position.copy(rig.localToWorld(pos.clone()));
  camera.up.set(0, 1, 0).applyQuaternion(rig.quaternion);
  camera.lookAt(rig.localToWorld(look.clone()));
  if (roll) camera.rotateZ(roll);
  camera.updateMatrixWorld();
}
function camWorld(pos, look, fov = 40) { camera.fov = fov; camera.updateProjectionMatrix(); camera.up.set(0, 1, 0); camera.position.copy(pos); camera.lookAt(look); camera.updateMatrixWorld(); }
function focusOn(worldPt, aperture) {
  const u = bokeh.uniforms; u.focus.value = camera.position.distanceTo(worldPt); u.aperture.value = aperture; u.maxblur.value = 0.009;
  bokeh.enabled = aperture > 0;
}
function hideAll() {
  for (const c of Object.values(chars)) { c.root.visible = false; c.pose = { expr: 'neutral', gaze: [0, 0], armL: null, armR: null, bob: 0, lean: 0, fx: null }; }
  for (const o of [clockShip, clockHome, globe, pendClock, watch, H1, H2, H3, ...copies, lblShip.mesh, lblHome.mesh, lblBig.mesh, lblPlate.mesh, lblPlate2.mesh, lblCal.mesh, chart, pinsGroup, spring, snow, shavings, ...Object.values(papers), ...pamphlets]) o.visible = false;
}
function put(obj, parent, pos, rotY = 0) { parent.add(obj); obj.position.copy(pos); obj.rotation.set(0, rotY, 0); obj.visible = true; return obj; }
function putChar(c, parent, pos) { parent.add(c.root); c.root.position.copy(pos); c.root.rotation.set(0, 0, 0); c.root.visible = true; return c; }
// bobbing idle
function idle(c, t, k = 1) { c.pose.bob = Math.sin(t * 2.1 + c.seed) * 3 * k; }

const ws = (x, y, z) => V(500 + x, y, z);     // workshop world coords
const bd = (x, y, z) => V(-500 + x, y, z);    // board-room world coords

// ---------- shots ----------
// Each shot sets up everything it shows from the film time t (seconds).
const SHOT_FN = {
  // 1. The problem at sea (dawn)
  sea_open(t) {
    const d = applyLight('dawn', 'sea'); shipMotion(t);
    const k = smooth(t / 3.7);
    camWorld(lerpV(V(-34, 18, 46), V(-12, 6.5, 20), k), lerpV(V(0, 5, -2), V(0, 2.2, -2), k), 42);
    putChar(chars.nav, ship, V(-0.6, 0.02, 1.0)); putChar(chars.sail1, ship, V(1.6, 0.02, 3.0));
    idle(chars.nav, t); idle(chars.sail1, t);
    aimSun(d, V(0, 0, 0)); focusOn(V(0, 2, 0), 0);
  },
  sea_north(t) {
    const d = applyLight('dawn', 'sea'); shipMotion(t);
    const lt = t - T.s('north_beat');
    // navigator at the stern table sighting the sun with a quadrant (drawn as arm raised)
    const nav = putChar(chars.nav, ship, V(0.5, 0.02, -2.6)); idle(nav, t);
    nav.pose.armR = [110 * ramp(lt, 0.2, 0.8), -200 * ramp(lt, 0.2, 0.8)];
    nav.pose.gaze = [0.6, -1 * ramp(lt, 0.2, 0.8)];
    nav.pose.expr = t > T.w('north') ? 'happy' : 'neutral';
    const k = smooth(lt / 3.4);
    camRig(lerpV(V(2.4, 1.55, 1.2), V(1.9, 1.5, 0.2), k), V(0.4, 1.35, -2.6), 38);
    // latitude label: measurable from the Sun
    card('North–south: from the Sun ✓', '#1d6b3a', ramp(t, T.w('north') - 0.1, T.w('north') + 0.25));
    aimSun(d, ship.localToWorld(V(0, 0, -2))); focusOn(ship.localToWorld(V(0.5, 1.5, -2.6)), 0.012);
  },
  sea_puzzle(t) {
    const d = applyLight('dawn', 'sea'); shipMotion(t);
    const nav = putChar(chars.nav, ship, V(-1.1, 0.02, -3.0)); idle(nav, t);
    const look = t < T.w('east') ? 0 : (t < T.w('west') ? -1 : 1);
    nav.pose.gaze = [look, 0]; nav.pose.expr = 'puzzled';
    nav.pose.fx = { type: 'question', amt: ramp(t, T.w('east') - 0.2, T.w('east') + 0.2) };
    const s1 = putChar(chars.sail1, ship, V(-1.9, 0.02, -1.9)), s2 = putChar(chars.sail2, ship, V(-0.35, 0.02, -2.0));
    idle(s1, t); idle(s2, t + 1);
    const shrug = ramp(t, T.w('Nobody') - 0.1, T.w('Nobody') + 0.3);
    for (const s of [s1, s2]) { s.pose.armL = [-60 * shrug, -90 * shrug]; s.pose.armR = [60 * shrug, -90 * shrug]; s.pose.expr = shrug > 0.5 ? 'worried' : 'neutral'; }
    s1.pose.gaze = [0.5, 0]; s2.pose.gaze = [-0.5, 0];
    // east/west arrows label
    card('East or west?  ⟵ ? ⟶', '#8a2b1e', ramp(t, T.w('east') - 0.1, T.w('east') + 0.3));
    const lt = t - T.s('puzzle'); const k = smooth(lt / 4.5);
    camRig(lerpV(V(-1.5, 1.7, 2.6), V(-1.45, 1.65, 1.9), k), V(-1.05, 1.35, -2.2), 44);
    aimSun(d, ship.localToWorld(V(0, 0, -1.5))); focusOn(ship.localToWorld(V(-1.1, 1.4, -3.0)), 0.006);
  },
  // 2. The answer: two clocks + globe on the navigator's table
  sea_clocks(t) {
    const d = applyLight('dawn', 'sea'); shipMotion(t);
    const tb = ship.userData.table, top = ship.userData.tableTop;
    const tableW = tb.position.clone();
    put(clockShip, ship, tableW.clone().add(V(-0.32, top, 0.25)));
    put(clockHome, ship, tableW.clone().add(V(0.32, top, 0.25)));
    put(globe, ship, tableW.clone().add(V(0, top + 0.92, -0.3))); globe.scale.setScalar(0.85);
    const nav = putChar(chars.nav, ship, tableW.clone().add(V(-0.95, 0.02, 0.75))); idle(nav, t);
    // clock times
    const tNoon = T.w('noon'), tHome = T.w('known'), tEvery = T.w('Every'), tLong = T.w('longitude.');
    const sweep = ramp(t, tEvery, tLong + 0.2);           // 0 → 2 h difference
    const diffMin = t < tEvery ? (t > tHome ? 120 : 0) : 4 * Math.floor(30 * sweep + 1e-6);
    clockShip.userData.dial.set(12, 0, { sun: true });
    const hm = 12 * 60 + diffMin;
    clockHome.userData.dial.set(Math.floor(hm / 60), hm % 60, diffMin > 0.5 ? { sweep: [0, Math.min(diffMin, 59.9)], minuteColor: '#c0392b' } : {});
    // labels on the clocks
    lblShip.set('SHIP: local noon'); put(lblShip.mesh, ship, tableW.clone().add(V(-0.25, top + 0.64, 0.2)));
    lblHome.set('HOME PORT time', '#9b2d20'); put(lblHome.mesh, ship, tableW.clone().add(V(0.25, top + 0.64, 0.2)));
    lblShip.mesh.scale.setScalar(0.48 * ramp(t, tNoon - 0.3, tNoon + 0.1) + 1e-4);
    lblHome.mesh.scale.setScalar(0.48 * ramp(t, tHome - 0.3, tHome + 0.1) + 1e-4);
    // globe: home meridian fixed, ship meridian swings west with the difference (4 min = 1°)
    const deg = diffMin / 4;
    globe.userData.setLongitudes(0, -deg);
    globe.userData.spin.rotation.y = -0.5 + (t - T.s('answer')) * 0.04 + THREE.MathUtils.degToRad(deg) * 0.5;
    // live equation label
    const steps = Math.round(diffMin / 4);
    const eq = t < tEvery ? '' : (diffMin <= 4 ? '4 min = 1°' : `${diffMin} min = ${steps}° west`);
    if (eq) card(diffMin >= 120 ? '2 hours = 30° west' : eq, '#2a1a2c', 1);
    else if (t > tNoon - 0.2) card('Compare the two times', '#2a1a2c', ramp(t, tNoon - 0.2, tNoon + 0.2));
    for (const l of [lblShip, lblHome]) l.mesh.quaternion.copy(camera.quaternion).premultiply(ship.quaternion.clone().invert());
    nav.pose.expr = t > tEvery ? 'happy' : 'neutral'; nav.pose.gaze = [1, 0.2];
    nav.pose.armR = t > tHome ? [90, -30] : null;
    // camera: from the sun (tilt down) onto the table, then closer on the globe
    const tA = T.s('answer'), tC = T.s('compare'), tE = T.s('every');
    let pos, look, fov = 40;
    const tableC = tableW.clone().add(V(0, top + 0.55, 0));
    if (t < tC) { const k = smooth((t - tA) / (tC - tA)); pos = lerpV(V(0.3, 1.5, 0.4), V(0.1, 1.75, -0.9), k); look = lerpV(V(0.5, 9, -30), tableC, k); fov = lerp(46, 40, k); }
    else if (t < tE) { const k = smooth((t - tC) / (tE - tC)); pos = lerpV(V(0.1, 1.75, -0.9), V(0.05, 1.7, -1.25), k); look = tableC; fov = 40; }
    else { const k = smooth((t - tE) / 1.2); pos = lerpV(V(0.05, 1.7, -1.25), V(0.05, 1.95, -1.1), k); look = lerpV(tableC, tableW.clone().add(V(0, top + 0.62, -0.1)), k); fov = 40; }
    camRig(pos, look, fov);
    aimSun(d, ship.localToWorld(tableW)); focusOn(ship.localToWorld(tableW.clone().add(V(0, top + 0.5, 0.1))), t > tC ? 0.01 : 0);
  },
  // 3. The catch: a rolling ship, heat and cold
  sea_catch(t) {
    const stormK = ramp(t, T.w('catch?') - 0.3, T.w('pitching,'));
    const name = 'storm'; const d = applyLight(name, 'sea');
    shipMotion(t, 1 + 1.6 * stormK);
    ocean.material.uniforms.amp.value = 1 + 0.7 * stormK;
    const tableW = ship.userData.table.position.clone();
    put(pendClock, ship, tableW.clone().add(V(-0.3, 0.02, 1.0)));
    const roll = ship.rotation.z;
    pendClock.userData.pend.rotation.z = 0.25 * Math.sin(t * 4.2) + roll * 6 * stormK + 0.15 * Math.sin(t * 9.1) * stormK;
    const drift = stormK * (Math.sin(t * 1.7) * 18 + (t - T.w('catch?')) * 9);
    pendClock.userData.dial.set(12, ((drift % 60) + 60) % 60);
    const nav = putChar(chars.nav, ship, tableW.clone().add(V(-1.05, 0.02, 0.35))); idle(nav, t, 2);
    nav.pose.expr = stormK > 0.4 ? 'worried' : 'wry'; nav.pose.gaze = [1, 0.3];
    nav.pose.lean = -roll * 60; nav.pose.fx = stormK > 0.5 ? { type: 'sweat' } : null;
    nav.pose.armR = [50, 30];
    // heat then cold
    const heat = ramp(t, T.w('heat') - 0.2, T.w('heat') + 0.2) * (1 - ramp(t, T.w('cold.') - 0.3, T.w('cold.')));
    const cold = ramp(t, T.w('cold.') - 0.3, T.w('cold.') + 0.1);
    sun.color.lerp(new THREE.Color('#ffb070'), heat).lerp(new THREE.Color('#bcd6ff'), cold);
    renderer.toneMappingExposure = 1 + 0.15 * heat - 0.1 * cold;
    snow.visible = cold > 0.01; snow.material.opacity = cold * 0.9;
    if (snow.visible) { const p = snow.geometry.attributes.position; const c = ship.localToWorld(tableW.clone());
      for (let i = 0; i < NS; i++) { const x = (hash(i) - 0.5) * 10, z = (hash(i + 99) - 0.5) * 10; const y = 6 - ((hash(i + 7) * 6 + t * 1.2) % 6); p.setXYZ(i, c.x + x + Math.sin(t + i) * 0.2, c.y + y, c.z + z + 1.5); } p.needsUpdate = true; }
    lblPlate.set(heat > 0.5 ? 'HOT' : 'COLD', heat > 0.5 ? '#c0392b' : '#2b6cb0');
    if (heat > 0.05 || cold > 0.05) { put(lblPlate.mesh, ship, tableW.clone().add(V(0.12, 1.02, 1.2))); lblPlate.mesh.scale.setScalar(Math.max(heat, cold) * 0.9 + 1e-4); lblPlate.mesh.quaternion.copy(camera.quaternion).premultiply(ship.quaternion.clone().invert()); }
    const lt = t - T.s('catch'); const k = smooth(lt / 5.2);
    camRig(lerpV(V(1.9, 1.7, -0.2), V(1.3, 1.3, -1.4), k), lerpV(tableW.clone().add(V(-0.2, 1.0, 0.6)), tableW.clone().add(V(-0.3, 0.77, 1.0)), k), 40, -roll * 0.6);
    // final push into the struggling dial (transition to the workshop)
    const push = ramp(t, T.s('workshop') - 0.9, T.s('workshop') + 0.1);
    if (push > 0) { const dialW = tableW.clone().add(V(-0.3, 0.79, 1.15)); camRig(lerpV(camera.position.clone().sub(rig.position).applyQuaternion(rig.quaternion.clone().invert()), dialW.clone().add(V(0, 0, 0.45)), push), dialW, 40); }
    aimSun(d, ship.localToWorld(tableW)); focusOn(ship.localToWorld(tableW.clone().add(V(0, 0.8, 1))), 0.008);
  },
  // 4. Workshop: the carpenter
  workshop_intro(t) {
    applyLight('workshop', 'workshop'); renderer.toneMappingExposure = 1.0;
    const d = V(...LIGHTS.workshop.sunDir).normalize(); aimSun(d, ws(0, 1, -1)); lamp.position.copy(ws(1.5, 3.2, 1.5));
    const c = putChar(chars.craft, scene, ws(0.1, 0, -0.25)); idle(c, t);
    const tc = T.w('carpenter'), tm = T.w('make');
    // planing strokes until "make clocks", then holds up a gear drawing
    const plane = t < tm - 0.2 ? Math.sin((t - tc) * 7) : 0;
    c.pose.armL = [-40 + 50 * plane, 40]; c.pose.armR = [40 + 50 * plane, 40];
    c.pose.expr = t > tm ? 'proud' : 'determined'; c.pose.gaze = t > tm ? [0, 0] : [-0.5, 0.8];
    shavings.visible = t < tm; { const p = shavings.geometry.attributes.position; for (let i = 0; i < 60; i++) { const ph = (hash(i) + t * 0.8) % 1; p.setXYZ(i, ws(-0.4 + hash(i + 3) * 0.8, 1.05 + ph * 0.5 * Math.sin(ph * 3), -1.0 + hash(i + 5) * 0.3).x, 1.05 + Math.sin(ph * 3) * 0.4, -1.0 + hash(i + 5) * 0.3 + ph * 0.4); } p.needsUpdate = true; }
    if (t > tm - 0.4) { const g = papers.gears; put(g, scene, ws(0.4 + 0.45, 1.55, -0.1)); g.rotation.y = 0; g.scale.setScalar(1); g.userData.fit(); g.position.y = 1.2 + 0.35 * ramp(t, tm - 0.4, tm + 0.1); }
    const lt = t - T.s('workshop'); const k = smooth(lt / 2.2);
    // wall clock dial pull-back opening shot
    put(clockHome, scene, ws(-1.4, 0.99, -1.4)); clockHome.userData.dial.set(10, (t * 6) % 60);
    camWorld(lerpV(ws(-1.2, 1.5, 0.4), ws(0.1, 1.7, 3.4), k).add(V(0, 0, -0.08 * lt)), lerpV(ws(-1.4, 1.37, -1.4), ws(0.0, 1.2, -0.5), k), 40);
    focusOn(ws(0.4, 1.4, -0.25), k > 0.5 ? 0.01 : 0.004);
  },
  workshop_h1(t) {
    applyLight('workshop', 'workshop'); renderer.toneMappingExposure = 1.0;
    const d = V(...LIGHTS.workshop.sunDir).normalize(); aimSun(d, ws(0, 1, -1)); lamp.position.copy(ws(1.5, 3.2, 1.5));
    const c = putChar(chars.craft, scene, ws(1.2, 0, -0.3)); idle(c, t);
    c.pose.expr = 'proud'; c.pose.gaze = [-1, 0.4]; c.pose.armL = [-60, -20];
    put(H1, scene, ws(-0.1, 0.99, -1.1)); H1.rotation.y = 0.25; H1.userData.dial.set(10, 10 + t * 0.5);
    lblPlate.set('H1'); put(lblPlate.mesh, scene, ws(-0.1, 0.99 + 0.74, -1.0)); lblPlate.mesh.scale.setScalar(ramp(t, T.w('H1,') - 0.3, T.w('H1,')) + 1e-4);
    lblPlate.mesh.quaternion.copy(camera.quaternion);
    const lt = t - T.s('h1'); const k = smooth(lt / 2.2);
    camWorld(lerpV(ws(0.9, 1.5, 1.8), ws(0.6, 1.35, 1.2), k), ws(0.1, 1.25, -1.0), 38);
    focusOn(ws(-0.1, 1.3, -1.1), 0.012);
  },
  // 5. H1 at sea: Lisbon and back, and the position check
  sea_h1(t) {
    const d = applyLight('day', 'sea'); shipMotion(t, 1.3); ocean.material.uniforms.amp.value = 1.1;
    const tableW = ship.userData.table.position.clone(), top = ship.userData.tableTop;
    put(H1, ship, tableW.clone().add(V(-0.7, top, 0.05))); H1.rotation.y = 0.35; H1.userData.dial.set(2, 40 + t * 0.5);
    put(chart, ship, tableW.clone().add(V(0.45, top + 0.005, 0.05))); chart.rotation.set(-Math.PI / 2, 0, 0.1);
    const cr = putChar(chars.craft, ship, tableW.clone().add(V(-0.8, 0.02, 0.95))); idle(cr, t);
    const of = putChar(chars.nav, ship, tableW.clone().add(V(0.85, 0.02, 0.9))); idle(of, t + 2);
    const tShow = T.w('helped'), tThought = T.w('thought.');
    // pins: officers' estimate (red) vs the clock's position (gold)
    put(pinsGroup, ship, tableW.clone().add(V(0.45, top, 0.05)));
    pinOfficer.position.set(0.12, 0, -0.05); pinOfficer.visible = t > tShow - 0.6;
    pinClock.position.set(-0.08 - 0.08 * ramp(t, tShow + 0.4, tShow + 1.2), 0, 0.15); pinClock.visible = t > tShow + 0.2;
    of.pose.armL = t > tShow - 0.6 ? [-70, -10] : null; of.pose.expr = t > tThought - 0.4 ? 'surprised' : 'neutral'; of.pose.gaze = [-0.8, 0.6];
    cr.pose.armR = t > tShow ? [70, 0] : null; cr.pose.expr = t > tShow ? 'proud' : 'neutral'; cr.pose.gaze = [0.8, 0.6];
    // route label
    card(t < tShow - 0.5 ? 'H1: Lisbon and back, 1736' : 'Not where they thought!', t < tShow - 0.5 ? '#2a1a2c' : '#8a2b1e', ramp(t, T.w('Lisbon') - 0.4, T.w('Lisbon')));
    const lt = t - T.s('lisbon'); const k = smooth(lt / 6);
    const close = ramp(t, tShow - 0.3, tShow + 0.8);
    camRig(lerpV(lerpV(V(-0.4, 2.0, -0.2), V(-0.1, 1.9, -0.8), k), V(0.45, 2.25, -2.75), close), lerpV(tableW.clone().add(V(0, top + 0.35, 0.2)), tableW.clone().add(V(0.45, top, 0.05)), close), lerp(44, 40, close));
    aimSun(d, ship.localToWorld(tableW)); focusOn(ship.localToWorld(tableW.clone().add(V(0.2, top + 0.2, 0))), 0.008);
  },
  // 6. H2, H3
  workshop_h2h3(t) {
    applyLight('workshop', 'workshop'); renderer.toneMappingExposure = 1.0;
    const d = V(...LIGHTS.workshop.sunDir).normalize(); aimSun(d, ws(0, 1, -1)); lamp.position.copy(ws(1.5, 3.2, 1.5));
    const tFlaw = T.w('flaw.'), tH3 = T.w('H3'), tYrs = T.w('nineteen');
    const c = putChar(chars.craft, scene, ws(0.8, 0, -0.3)); idle(c, t);
    put(H2, scene, ws(-0.7, 0.99, -1.1)); H2.rotation.y = 0.2; H2.userData.dial.set(4, 20);
    lblPlate.set('H2'); put(lblPlate.mesh, scene, ws(-0.7, 1.73, -1.0)); lblPlate.mesh.quaternion.copy(camera.quaternion);
    if (t > tFlaw - 0.15) { put(spring, scene, ws(-0.7, 1.4 + 0.25 * Math.sin(clamp01((t - tFlaw + 0.15) * 3) * Math.PI), -0.9)); spring.rotation.z = (t - tFlaw) * 6; }
    c.pose.expr = t < tFlaw - 0.1 ? 'determined' : (t < tH3 - 0.2 ? 'frustrated' : 'determined'); c.pose.gaze = [-1, 0.4];
    if (t > tH3 - 0.3) {
      const s = ramp(t, tH3 - 0.3, tH3 + 0.2);
      put(H3, scene, ws(-0.05, 0.99, -1.15 + (1 - s) * -1.5)); H3.scale.setScalar(1.12); H3.rotation.y = -0.15; H3.userData.dial.set(8, (t * 20) % 60);
      lblPlate2.set('H3'); put(lblPlate2.mesh, scene, ws(-0.05, 1.83, -1.05)); lblPlate2.mesh.quaternion.copy(camera.quaternion); lblPlate2.mesh.scale.setScalar(s + 1e-4);
      c.pose.armL = [-50, -30];
    }
    // year counter on the wall calendar during "nineteen years" (H3: 1740 → 1759)
    if (t > tH3 - 0.2) { const y = Math.round(1740 + 19 * ramp(t, tYrs - 0.2, T.w('years.') + 0.6)); lblCal.set(`H3\n${y}`); put(lblCal.mesh, scene, ws(2.0, 2.4, -3.42)); }
    c.headwear = t > T.w('years.') + 0.2 ? 'wig_white' : 'cap_workman';
    const lt = t - T.s('h2'); const k = smooth(lt / 6);
    camWorld(lerpV(ws(-0.2, 1.6, 3.4), ws(0.05, 1.7, 3.9), k), lerpV(ws(-0.3, 1.3, -0.9), ws(0.05, 1.4, -0.9), k), 40);
    focusOn(ws(-0.2, 1.3, -1.0), 0.008);
  },
  // 7. H4
  workshop_h4(t) {
    applyLight('workshop', 'workshop'); renderer.toneMappingExposure = 1.0;
    const d = V(...LIGHTS.workshop.sunDir).normalize(); aimSun(d, ws(0, 1, -1)); lamp.position.copy(ws(1.5, 3.2, 1.5));
    const c = putChar(chars.craft, scene, ws(0.2, 0, -0.2)); c.headwear = 'wig_white'; idle(c, t);
    const tH4 = T.w('H4,'); const up = ramp(t, tH4 - 0.5, tH4 + 0.1);
    c.pose.armR = [30 * up, -260 * up]; c.pose.expr = up > 0.5 ? 'proud' : 'determined'; c.pose.gaze = [0.6, -0.6 * up];
    c.mesh.rotation.y = 0; c.root.updateMatrixWorld(true);
    const [hx, hy] = c.handPos('R'); const hand0 = c.root.localToWorld(c.cardPoint(hx, hy - 40));
    const k = smooth((t - T.w('small')) / 2.2);
    camWorld(lerpV(ws(0.3, 1.6, 3.0), hand0.clone().add(V(0.05, -0.05, 0.75)), k), lerpV(ws(0.2, 1.5, -0.2), hand0.clone().add(V(0, 0.08, 0)), k), lerp(40, 34, k));
    c.faceCamera(camera); c.root.updateMatrixWorld(true);
    const hand = c.root.localToWorld(c.cardPoint(hx, hy - 40));
    put(watch, scene, hand.clone().add(V(0, 0.1, 0.06))); watch.quaternion.copy(camera.quaternion); watch.scale.setScalar(1.3); watch.userData.dial.set(10, 9 + t);
    put(H3, scene, ws(-1.1, 0.99, -1.2)); H3.scale.setScalar(1.12); H3.userData.dial.set(10, 9 + t);
    lblPlate.set('H4'); put(lblPlate.mesh, scene, hand.clone().add(V(0.0, 0.34, 0.06))); lblPlate.mesh.quaternion.copy(camera.quaternion); lblPlate.mesh.scale.setScalar(ramp(t, tH4 - 0.1, tH4 + 0.3) * 0.8 + 1e-4);
    focusOn(hand, 0.012 * k + 0.004);
  },
  // 7b. H4 at sea: Jamaica, then Barbados
  sea_h4(t) {
    const d = applyLight('tropic', 'sea'); shipMotion(t, 1.1); ocean.material.uniforms.amp.value = 0.9;
    const tableW = ship.userData.table.position.clone(), top = ship.userData.tableTop;
    const tJam = T.w('Jamaica,'), tBar = T.w('Barbados,'), tKept = T.w('kept'), tLim = T.w('limits.');
    put(clockShip, ship, tableW.clone().add(V(-0.25, top, 0.2))); clockShip.userData.dial.set(12, 0, { sun: true });
    const tr = putChar(chars.trav, ship, tableW.clone().add(V(0.55, 0.02, 0.8))); idle(tr, t);
    tr.pose.armL = [-40, -70]; tr.pose.gaze = [-0.8, 0.3]; tr.pose.expr = t > tKept ? 'happy' : 'neutral';
    { const lt = t - T.s('h4sea'); const k = smooth(lt / 7);
      camRig(lerpV(V(0.25, 1.8, -0.2), V(0.2, 1.75, -0.8), k), lerpV(tableW.clone().add(V(0.2, top + 0.4, 0.4)), tableW.clone().add(V(0.2, top + 0.45, 0.4)), k), 44); }
    tr.faceCamera(camera); tr.root.updateMatrixWorld(true);
    const [hx, hy] = tr.handPos('L');
    const hw = tr.root.position.clone().add(tr.cardPoint(hx, hy - 30));
    put(watch, ship, hw.add(V(0, 0.1, 0.06))); watch.scale.setScalar(1.3);
    watch.quaternion.copy(camera.quaternion).premultiply(ship.quaternion.clone().invert());
    // home time at local noon: Jamaica ≈ 77° W ≈ 5 h 08 m; Barbados ≈ 59.6° W ≈ 3 h 58 m
    if (t < tBar - 0.3) watch.userData.dial.set(5, 8); else watch.userData.dial.set(3, 58);
    // island ahead for Barbados
    island.visible = t > tBar - 1.5;
    lblShip.set('SHIP: local noon'); put(lblShip.mesh, ship, tableW.clone().add(V(-0.22, top + 0.64, 0.3))); lblShip.mesh.scale.setScalar(0.5);
    lblHome.set('H4: home time', '#1d4f7a'); put(lblHome.mesh, ship, hw.clone().add(V(-0.1, 0.26, 0.3)));
    lblHome.mesh.scale.setScalar(0.5);
    const route = t < tBar - 0.3 ? 'Trial voyage: Jamaica' : (t < tKept ? 'Second trial: Barbados' : 'Within the strictest limits ✓');
    card(route, t < tKept ? '#2a1a2c' : '#1d6b3a', ramp(t, tJam - 0.6, tJam - 0.2));
    for (const l of [lblShip, lblHome]) l.mesh.quaternion.copy(camera.quaternion).premultiply(ship.quaternion.clone().invert());
    aimSun(d, ship.localToWorld(tableW)); focusOn(ship.localToWorld(tableW.clone().add(V(0.2, top + 0.5, 0.3))), 0.008);
  },
  // 8. The Board
  board_dispute(t) {
    applyLight('board', 'board'); renderer.toneMappingExposure = 1.0;
    const d = V(...LIGHTS.board.sunDir).normalize(); aimSun(d, bd(0, 1, -1)); lamp.position.copy(bd(0, 2.5, 0.5));
    const tTests = T.w('tests,'), tMakers = T.w('makers,'), tMeth = T.w('methods'), tArg = T.w('argument');
    const o1 = putChar(chars.off1, scene, bd(-0.8, 0, -2.4)), o2 = putChar(chars.off2, scene, bd(0.9, 0, -2.5)); idle(o1, t); idle(o2, t + 1);
    const c = putChar(chars.craft, scene, bd(0.1, 0, 0.3)); c.headwear = 'wig_white'; idle(c, t);
    o1.pose.expr = 'determined'; o2.pose.expr = 'neutral'; o1.pose.gaze = [0.3, 0.3]; o2.pose.gaze = [-0.3, 0.3];
    if (t > tTests - 0.6) { o1.pose.armR = [40, -90]; }
    c.pose.expr = t < tArg ? 'worried' : 'frustrated'; c.pose.gaze = [0, -0.3]; c.pose.fx = t > tArg + 0.4 ? { type: 'steam' } : null;
    const top = board.userData.tableTop;
    put(H1, scene, bd(0.2, top, -1.4)); H1.userData.dial.set(3, 0);
    // other makers: copies appear
    copies.forEach((cp, i) => { if (t > tMakers - 0.5 + i * 0.25) { put(cp, scene, bd(-1.0 + i * 2.2, top, -1.5)); cp.scale.setScalar(ramp(t, tMakers - 0.5 + i * 0.25, tMakers - 0.1 + i * 0.25) * 0.85 + 1e-3); cp.userData.dial.set(3, 0); } });
    // methods shared: drawings slide across the table
    if (t > tMeth - 0.5) { const s = ramp(t, tMeth - 0.3, tMeth + 0.6); const g = papers.gears; put(g, scene, bd(lerp(0.3, -0.8, s), top + 0.01, lerp(-0.85, -1.85, s))); g.rotation.set(-Math.PI / 2, 0, 0.3); }
    // the argument drags on: pamphlets pile up
    pamphlets.forEach((p, i) => { const ti = tArg + i * 0.2; if (t > ti) { const s = ramp(t, ti, ti + 0.35); put(p, scene, bd(-1.6 + (i % 3) * 1.4 + hash(i) * 0.3, top + 0.01 + i * 0.012 + (1 - s) * 1.2, -1.0 - hash(i + 4) * 0.4)); p.rotation.set(-Math.PI / 2, 0, hash(i + 8) * 2); } });
    const lbl = t < tMakers - 0.3 ? 'More tests' : (t < tMeth - 0.3 ? 'Other makers' : (t < tArg - 0.2 ? 'Methods shared' : 'Years of dispute'));
    card(lbl, '#8a2b1e', ramp(t, tTests - 0.9, tTests - 0.5));
    const lt = t - T.s('board'); const k = smooth(lt / 7.4);
    camWorld(lerpV(bd(0.4, 1.7, 3.6), bd(0.1, 1.9, 2.6), k), bd(0, 1.2, -1.2), 42);
    focusOn(bd(0, 1.3, -1.4), 0.004);
  },
  // 9. Reward, and back to sea
  board_reward(t) {
    applyLight('board', 'board'); renderer.toneMappingExposure = 1.0;
    const d = V(...LIGHTS.board.sunDir).normalize(); aimSun(d, bd(0, 1, -1)); lamp.position.copy(bd(0, 2.5, 0.5));
    const tRew = T.w('reward'), tNot = T.w('though');
    const c = putChar(chars.craft, scene, bd(0.1, 0, 0.3)); c.headwear = 'wig_white'; idle(c, t);
    { const lt = t - T.s('reward'); const k = smooth(lt / 4.4);
      camWorld(lerpV(bd(0.3, 1.7, 3.2), bd(0.2, 1.75, 2.4), k), bd(0.1, 1.45, 0.3), 40); }
    c.faceCamera(camera); c.root.updateMatrixWorld(true);
    const s = ramp(t, tRew - 0.6, tRew + 0.2);
    c.pose.armR = [40 * s, -120 * s]; c.pose.expr = t < tRew ? 'neutral' : (t < tNot + 0.3 ? 'happy' : 'wry'); c.pose.gaze = [0.5, -0.2];
    const [hx, hy] = c.handPos('R'); const hand = c.root.localToWorld(c.cardPoint(hx, hy - 30));
    const L = papers.letter; put(L, scene, lerpV(bd(2.8, 2.6, -0.5), hand.clone().add(V(0.08, 0.06, 0.06)), s)); L.quaternion.copy(camera.quaternion); L.rotateZ((1 - s) * 2);
    card(t < tNot ? 'Rewarded by Parliament' : 'Not all he felt he was owed', t < tNot ? '#1d6b3a' : '#8a5a1e', ramp(t, tRew - 0.3, tRew));
    focusOn(bd(0.1, 1.5, 0.3), 0.01);
  },
  sea_end(t) {
    const d = applyLight('golden', 'sea'); shipMotion(t); ocean.material.uniforms.amp.value = 1;
    const tableW = ship.userData.table.position.clone(), top = ship.userData.tableTop;
    put(clockShip, ship, tableW.clone().add(V(-0.7, top, 0.1))); clockShip.userData.dial.set(12, 0, { sun: true });
    put(clockHome, ship, tableW.clone().add(V(0.0, top, 0.1))); clockHome.userData.dial.set(2, 0, { sweep: [0, 59.9], minuteColor: '#c0392b' });
    put(chart, ship, tableW.clone().add(V(0.75, top + 0.005, 0.1))); chart.rotation.set(-Math.PI / 2, 0, 0.1);
    put(pinsGroup, ship, tableW.clone().add(V(0.75, top, 0.1))); pinOfficer.visible = false; pinClock.position.set(-0.05, 0, 0.05);
    const tWhere = T.w('where', 2); pinClock.visible = t > tWhere - 0.3;
    const nav = putChar(chars.nav, ship, tableW.clone().add(V(1.0, 0.02, 0.7))); idle(nav, t);
    nav.pose.expr = t > tWhere - 0.3 ? 'happy' : 'neutral'; nav.pose.gaze = [-0.8, 0.5]; nav.pose.armL = t > tWhere - 0.6 ? [-70, 10] : null;
    const s1 = putChar(chars.sail1, ship, tableW.clone().add(V(-1.6, 0.02, 1.1))); idle(s1, t); s1.pose.expr = 'happy'; s1.pose.gaze = [0.6, 0.3];
    const lt = t - T.s('end'); const k1 = smooth(lt / 2.6), k2 = smooth((lt - 2.4) / 2.6);
    const p1 = lerpV(V(0.3, 1.8, -0.3), V(0.35, 1.9, -0.9), k1);
    if (k2 <= 0) camRig(p1, tableW.clone().add(V(0.4, top + 0.35, 0.3)), 44);
    else camWorld(lerpV(rig.localToWorld(p1.clone()), V(-26, 14, -42), k2), lerpV(ship.localToWorld(tableW.clone().add(V(0.3, top + 0.3, 0))), V(0, 4, 0), k2), lerp(42, 44, k2));
    aimSun(d, ship.localToWorld(tableW)); focusOn(ship.localToWorld(tableW.clone().add(V(0.3, top + 0.3, 0.2))), k2 > 0 ? 0 : 0.008);
  },
};

// ---------- captions ----------
let CAPS = [];
export async function loadCaptions() {
  const words = await (await fetch('/audio/voice/words.json')).json();
  // phrase-aware chunks: break at punctuation, max ~26 chars, never end a line on a short function word
  const SOFT = new Set(['a', 'an', 'the', 'to', 'of', 'and', 'on', 'in', 'at', 'with', 'he', 'his', 'it', 'was', 'could', 'how', 'who', 'not', 'did']);
  const chunks = []; let cur = [];
  const len = (arr) => arr.map(x => x.w).join(' ').length;
  for (const w of words) {
    if (cur.length && len([...cur, w]) > (/[.?;]$/.test(w.w) ? 35 : 26)) {
      const carry = [];
      while (cur.length > 1 && SOFT.has(cur.at(-1).w.toLowerCase().replace(/[^a-z]/g, ''))) carry.unshift(cur.pop());
      chunks.push(cur); cur = carry;
    }
    cur.push(w);
    if (/[.?;:]$/.test(w.w) || (/,$/.test(w.w) && len(cur) > 10)) { chunks.push(cur); cur = []; }
  }
  if (cur.length) chunks.push(cur);
  CAPS = chunks.map((c, i) => ({ words: c.map(x => ({ ...x, s: x.s + VO, e: x.e + VO })), s: c[0].s + VO, e: (chunks[i + 1] ? Math.min(chunks[i + 1][0].s + VO, c.at(-1).e + VO + 0.6) : c.at(-1).e + VO + 0.8) }));
  window.CAPS = CAPS;
  return CAPS;
}
function drawCaption(g, t) {
  const c = CAPS.find(c => t >= c.s - 0.05 && t < c.e); if (!c) return;
  const k = RW / W; const fs = 46 * k;
  g.save(); g.font = `bold ${fs}px ${FONT}`; g.textBaseline = 'middle';
  const parts = c.words.map(w => w.w); const txt = parts.join(' ');
  const tw = g.measureText(txt).width; const padX = 26 * k, padY = 16 * k;
  const cx = RW / 2, cy = 1330 * k;
  g.fillStyle = 'rgba(20,14,22,0.62)'; roundRect(g, cx - tw / 2 - padX, cy - fs / 2 - padY, tw + padX * 2, fs + padY * 2, 18 * k); g.fill();
  let x = cx - tw / 2;
  for (const w of c.words) {
    const s = w.w + ' '; const on = t >= w.s - 0.02;
    g.fillStyle = on ? '#ffffff' : 'rgba(255,255,255,0.55)';
    if (t >= w.s - 0.02 && t < w.e + 0.05) g.fillStyle = '#ffd56a';
    g.fillText(w.w, x, cy); x += g.measureText(s).width;
  }
  g.restore();
}

// ---------- shot dispatch & transitions ----------
function shotAt(t) { let s = SHOTS[0]; for (const x of SHOTS) if (t >= x.t0) s = x; return s; }
function renderShot(shot, t) {
  CARD = null; hideAll(); island.visible = false; headland.visible = shot.fn === 'sea_h1'; renderer.toneMappingExposure = 1.0;
  ocean.material.uniforms.amp.value = 1;
  SHOT_FN[shot.fn](t);
  for (const c of Object.values(chars)) if (c.root.visible) { c.faceCamera(camera); c.draw(t); }
  scene.updateMatrixWorld(true);
  composer.render();
}
function drawGL(g) { g.drawImage(glCanvas, 0, 0, RW, RH); }

window.renderFrame = (f, opts = {}) => {
  const t = f / FPS;
  const tr = TRANSITIONS.find(x => t >= x.at - x.dur / 2 && t < x.at + x.dur / 2);
  if (!tr) { renderShot(shotAt(t), t); og.globalAlpha = 1; drawGL(og); }
  else {
    const k = smooth((t - (tr.at - tr.dur / 2)) / tr.dur);
    const A = SHOTS.find(s => s.id === tr.from), B = SHOTS.find(s => s.id === tr.to);
    renderShot(A, t); ag.clearRect(0, 0, RW, RH); drawGL(ag);
    renderShot(B, t);
    og.clearRect(0, 0, RW, RH);
    if (tr.type === 'iris') {          // dial-to-dial iris: circle grows from the frame centre
      og.drawImage(bufA, 0, 0); og.save(); og.beginPath(); og.arc(RW / 2, RH * (tr.cy ?? 0.5), Math.hypot(RW, RH) * 0.6 * k, 0, Math.PI * 2); og.clip(); drawGL(og); og.restore();
      og.save(); og.globalAlpha = Math.sin(k * Math.PI) * 0.5; og.fillStyle = '#fff8e8'; og.fillRect(0, 0, RW, RH); og.restore();
    } else if (tr.type === 'whip') {   // whip pan with motion blur streaks
      const dir = tr.dir || 1, off = k * RW * dir;
      const blur = Math.sin(k * Math.PI);
      og.filter = `blur(${(blur * 22 * RW / W).toFixed(1)}px)`;
      og.drawImage(bufA, -off, 0); og.save(); og.translate(RW * dir - off, 0); drawGL(og); og.restore(); og.filter = 'none';
    } else if (tr.type === 'paper') {  // a sheet sweeps across (motivated by papers/letters)
      og.drawImage(bufA, 0, 0); const x = lerp(RW * 1.25, -RW * 0.25, k);
      og.save(); og.beginPath(); og.moveTo(x, 0); og.lineTo(RW + 10, 0); og.lineTo(RW + 10, RH); og.lineTo(x - RW * 0.3, RH); og.closePath(); og.clip(); drawGL(og); og.restore();
      og.save(); og.fillStyle = '#efe2c2'; og.strokeStyle = '#5b4426'; og.lineWidth = 6;
      og.beginPath(); og.moveTo(x - 30, -10); og.lineTo(x + 60, -10); og.lineTo(x - RW * 0.3 + 60, RH + 10); og.lineTo(x - RW * 0.3 - 30, RH + 10); og.closePath(); og.fill(); og.stroke(); og.restore();
    } else {                           // dissolve
      og.drawImage(bufA, 0, 0); og.globalAlpha = k; drawGL(og); og.globalAlpha = 1;
    }
  }
  // final fade to black
  const fade = ramp(t, DURATION - 0.7, DURATION - 0.05);
  if (fade > 0) { og.fillStyle = `rgba(0,0,0,${fade})`; og.fillRect(0, 0, RW, RH); }
  drawCard(og);
  if (!opts.noCaptions) drawCaption(og, t);
  return opts.data === false ? null : out.toDataURL('image/jpeg', 0.93);
};
window.ready = (async () => { const info = await window.setup(); await loadCaptions(); return info; })();
