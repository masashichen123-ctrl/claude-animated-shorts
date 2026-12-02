// Props: code-built clocks with live dials, the globe diagram, labels, papers,
// and the Meshy sea-clock model with a live dial overlay.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const INK = '#22161f';
export const FONT = '"Trebuchet MS", "DejaVu Sans", Arial, sans-serif';

// ---------- dial drawing ----------
export function drawDial(g, S, hours, minutes, o = {}) {
  const c = S / 2, R = S * 0.46;
  g.clearRect(0, 0, S, S);
  g.fillStyle = o.face || '#fbf6e9'; g.beginPath(); g.arc(c, c, R, 0, Math.PI * 2); g.fill();
  g.lineWidth = S * 0.02; g.strokeStyle = o.rim || '#6b5326'; g.stroke();
  // minute ticks, highlighted sweep (difference wedge) if requested
  if (o.sweep) {
    const a0 = (o.sweep[0] / 60) * Math.PI * 2 - Math.PI / 2, a1 = (o.sweep[1] / 60) * Math.PI * 2 - Math.PI / 2;
    g.fillStyle = o.sweepColor || 'rgba(230,120,40,0.45)'; g.beginPath(); g.moveTo(c, c); g.arc(c, c, R * 0.92, a0, a1); g.closePath(); g.fill();
  }
  for (let i = 0; i < 60; i++) {
    const a = i / 60 * Math.PI * 2, big = i % 5 === 0;
    g.strokeStyle = INK; g.lineWidth = big ? S * 0.014 : S * 0.006;
    const r0 = big ? R * 0.80 : R * 0.88;
    g.beginPath(); g.moveTo(c + Math.sin(a) * r0, c - Math.cos(a) * r0); g.lineTo(c + Math.sin(a) * R * 0.95, c - Math.cos(a) * R * 0.95); g.stroke();
  }
  if (o.numerals !== false) {
    g.fillStyle = INK; g.font = `bold ${S * 0.12}px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle';
    for (const [n, a] of [[12, 0], [3, 0.25], [6, 0.5], [9, 0.75]]) {
      const ang = a * Math.PI * 2; g.fillText(String(n), c + Math.sin(ang) * R * 0.63, c - Math.cos(ang) * R * 0.63);
    }
  }
  if (o.sun) {   // little sun = "local noon"
    g.fillStyle = '#f4b324'; g.beginPath(); g.arc(c, c + R * 0.38, R * 0.11, 0, Math.PI * 2); g.fill();
    g.strokeStyle = '#f4b324'; g.lineWidth = S * 0.012;
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; g.beginPath(); g.moveTo(c + Math.cos(a) * R * 0.15, c + R * 0.38 + Math.sin(a) * R * 0.15); g.lineTo(c + Math.cos(a) * R * 0.21, c + R * 0.38 + Math.sin(a) * R * 0.21); g.stroke(); }
  }
  const hand = (ang, len, w, col) => {
    g.strokeStyle = col; g.lineWidth = w; g.lineCap = 'round';
    g.beginPath(); g.moveTo(c - Math.sin(ang) * len * 0.15, c + Math.cos(ang) * len * 0.15); g.lineTo(c + Math.sin(ang) * len, c - Math.cos(ang) * len); g.stroke();
  };
  hand(((hours % 12) + minutes / 60) / 12 * Math.PI * 2, R * 0.52, S * 0.035, INK);
  hand(minutes / 60 * Math.PI * 2, R * 0.8, S * 0.022, o.minuteColor || INK);
  g.fillStyle = '#b08a3a'; g.beginPath(); g.arc(c, c, S * 0.03, 0, Math.PI * 2); g.fill();
}

export class Dial {
  constructor(radius, opts = {}) {
    this.S = 512; this.opts = opts;
    this.canvas = document.createElement('canvas'); this.canvas.width = this.canvas.height = this.S;
    this.g = this.canvas.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.canvas); this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.anisotropy = 4;
    const mat = new THREE.MeshStandardMaterial({ map: this.tex, transparent: true, roughness: 0.6, emissive: 0xffffff, emissiveMap: this.tex, emissiveIntensity: opts.glow ?? 0.25 });
    this.mesh = new THREE.Mesh(new THREE.CircleGeometry(radius / 0.92, 48), mat);
    this.last = '';
  }
  set(h, m, extra = {}) {
    const key = `${h.toFixed(3)}|${m.toFixed(3)}|${JSON.stringify(extra)}`; if (key === this.last) return; this.last = key;
    drawDial(this.g, this.S, h, m, { ...this.opts, ...extra }); this.tex.needsUpdate = true;
  }
}

// ---------- materials ----------
export const mats = {
  brass: new THREE.MeshStandardMaterial({ color: 0xc89b45, metalness: 0.65, roughness: 0.35 }),
  darkWood: new THREE.MeshStandardMaterial({ color: 0x5a3320, roughness: 0.8 }),
  silver: new THREE.MeshStandardMaterial({ color: 0xd9dde2, metalness: 0.75, roughness: 0.25 }),
};

// ---------- text label plane (unlit, readable) ----------
export class Label {
  constructor(w, h, opts = {}) {
    this.opts = { bg: 'rgba(250,244,228,0.96)', fg: '#2a1a2c', border: '#2a1a2c', size: 0.5, ...opts };
    this.canvas = document.createElement('canvas'); this.canvas.width = 1024; this.canvas.height = Math.round(1024 * h / w);
    this.g = this.canvas.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.canvas); this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.anisotropy = 8;
    this.mat = new THREE.MeshBasicMaterial({ map: this.tex, transparent: true, depthWrite: false, toneMapped: false });
    this.mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), this.mat);
    this.mesh.renderOrder = 5; this.text = null;
  }
  set(text, color) {
    const key = text + '|' + color; if (key === this.text) return; this.text = key;
    const g = this.g, W = this.canvas.width, H = this.canvas.height, o = this.opts;
    g.clearRect(0, 0, W, H);
    if (o.bg) { g.fillStyle = o.bg; roundRect(g, 8, 8, W - 16, H - 16, H * 0.25); g.fill(); g.lineWidth = 10; g.strokeStyle = o.border; g.stroke(); }
    g.fillStyle = color || o.fg; g.textAlign = 'center'; g.textBaseline = 'middle';
    const lines = text.split('\n'); let fs = H * o.size / lines.length;
    g.font = `bold ${fs}px ${FONT}`;
    const widest = Math.max(...lines.map(l => g.measureText(l).width));
    if (widest > W * 0.86) { fs *= W * 0.86 / widest; g.font = `bold ${fs}px ${FONT}`; }
    lines.forEach((l, i) => g.fillText(l, W / 2, H / 2 + (i - (lines.length - 1) / 2) * fs * 1.1));
    this.tex.needsUpdate = true;
  }
}
export function roundRect(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }

// ---------- table chronometer used in the time comparison ----------
export function makeDrumClock({ glow = 0.25 } = {}) {
  const g = new THREE.Group();
  const box = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.16, 0.42), mats.darkWood); box.position.y = 0.08; box.castShadow = box.receiveShadow = true;
  const drum = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.12, 48), mats.brass);
  drum.rotation.x = Math.PI / 2; drum.position.set(0, 0.38, 0); drum.castShadow = true;
  const stand = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.12, 0.1), mats.brass); stand.position.set(0, 0.2, 0);
  const dial = new Dial(0.18, { glow }); dial.mesh.position.set(0, 0.38, 0.062);
  g.add(box, drum, stand, dial.mesh);
  g.userData.dial = dial;
  return g;
}

// ---------- pendulum clock that cannot cope with a rolling deck ----------
export function makePendulumClock() {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.95, 0.22), mats.darkWood); body.position.y = 0.475; body.castShadow = true;
  const hood = new THREE.Mesh(new THREE.BoxGeometry(0.48, 0.08, 0.26), mats.darkWood); hood.position.y = 0.99;
  const dial = new Dial(0.15); dial.mesh.position.set(0, 0.77, 0.112);
  const win = new THREE.Mesh(new THREE.PlaneGeometry(0.3, 0.45), new THREE.MeshStandardMaterial({ color: 0x2b1a12, roughness: 0.9 }));
  win.position.set(0, 0.33, 0.111);
  const pend = new THREE.Group(); pend.position.set(0, 0.58, 0.115);
  const rod = new THREE.Mesh(new THREE.BoxGeometry(0.015, 0.36, 0.01), mats.brass); rod.position.y = -0.18;
  const bob = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 0.02, 32), mats.brass); bob.rotation.x = Math.PI / 2; bob.position.y = -0.36;
  pend.add(rod, bob);
  g.add(body, hood, dial.mesh, win, pend);
  g.userData = { dial, pend };
  return g;
}

// ---------- H4-style large watch (simplified, generic) ----------
export function makeWatch() {
  const g = new THREE.Group();
  const caseM = new THREE.Mesh(new THREE.CylinderGeometry(0.085, 0.085, 0.035, 48), mats.silver);
  caseM.rotation.x = Math.PI / 2;
  const bezel = new THREE.Mesh(new THREE.TorusGeometry(0.083, 0.008, 12, 48), mats.silver); bezel.position.z = 0.018;
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.03, 16), mats.silver); stem.position.y = 0.1;
  const bow = new THREE.Mesh(new THREE.TorusGeometry(0.03, 0.006, 10, 32), mats.silver); bow.position.y = 0.135;
  const dial = new Dial(0.072, { glow: 0.35, face: '#fffdf6' }); dial.mesh.position.z = 0.019;
  g.add(caseM, bezel, stem, bow, dial.mesh); g.userData.dial = dial;
  g.traverse(o => { if (o.isMesh) o.castShadow = true; });
  return g;
}

// ---------- globe diagram ----------
// Simplified, hand-drawn style world map (equirectangular), not to cartographic accuracy.
const LAND = [
  // [lon,lat] rough outlines
  [[-168, 66], [-140, 70], [-95, 72], [-75, 62], [-60, 52], [-66, 44], [-76, 35], [-81, 25], [-97, 26], [-105, 20], [-96, 16], [-84, 10], [-80, 8], [-92, 15], [-110, 23], [-117, 32], [-124, 40], [-124, 48], [-135, 57], [-150, 60], [-165, 60]],
  [[-80, 8], [-75, 11], [-62, 10], [-50, 0], [-35, -6], [-40, -22], [-48, -28], [-58, -38], [-65, -55], [-72, -50], [-73, -38], [-71, -18], [-81, -5]],
  [[-10, 36], [-9, 43], [-2, 47], [-5, 48], [2, 51], [8, 54], [10, 57], [5, 61], [15, 69], [28, 71], [40, 67], [60, 70], [80, 73], [110, 76], [140, 72], [170, 66], [160, 60], [142, 52], [135, 43], [122, 40], [122, 30], [110, 20], [106, 10], [100, 14], [98, 8], [92, 21], [80, 15], [77, 8], [72, 20], [57, 25], [50, 30], [48, 28], [57, 18], [44, 12], [35, 28], [32, 31], [27, 37], [22, 40], [12, 44], [16, 38], [8, 44], [3, 43], [-2, 36]],
  [[-17, 21], [-16, 12], [-8, 4], [9, 4], [10, -5], [13, -15], [17, -29], [20, -35], [28, -33], [35, -24], [40, -15], [40, -2], [51, 11], [43, 12], [35, 28], [32, 31], [10, 37], [-6, 36], [-10, 30]],
  [[114, -22], [122, -18], [130, -12], [137, -12], [142, -11], [146, -19], [153, -26], [151, -34], [144, -38], [138, -35], [130, -32], [117, -35], [114, -28]],
  [[-5, 50], [-6, 56], [-3, 59], [0, 57], [1, 53], [1.5, 51]],
  [[-60, 82], [-25, 83], [-20, 72], [-42, 60], [-55, 68]],
];
export function makeGlobe(radius = 0.34) {
  const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const g = c.getContext('2d');
  g.fillStyle = '#4f8fc4'; g.fillRect(0, 0, 2048, 1024);
  g.strokeStyle = 'rgba(255,255,255,0.18)'; g.lineWidth = 2;
  for (let lon = -180; lon <= 180; lon += 15) { const x = (lon + 180) / 360 * 2048; g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 1024); g.stroke(); }
  for (let lat = -75; lat <= 75; lat += 15) { const y = (90 - lat) / 180 * 1024; g.beginPath(); g.moveTo(0, y); g.lineTo(2048, y); g.stroke(); }
  g.fillStyle = '#d9c68e'; g.strokeStyle = '#5b4a2a'; g.lineWidth = 5;
  for (const poly of LAND) {
    g.beginPath(); poly.forEach(([lo, la], i) => { const x = (lo + 180) / 360 * 2048, y = (90 - la) / 180 * 1024; i ? g.lineTo(x, y) : g.moveTo(x, y); });
    g.closePath(); g.fill(); g.stroke();
  }
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const grp = new THREE.Group();
  const spin = new THREE.Group(); grp.add(spin);
  const sphere = new THREE.Mesh(new THREE.SphereGeometry(radius, 64, 32), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.75 }));
  sphere.castShadow = true; spin.add(sphere);
  // meridian helpers: lon in degrees (three's sphere u=0 at -180 lon, facing -x)
  const meridian = (color) => {
    const m = new THREE.Mesh(new THREE.TorusGeometry(radius * 1.012, radius * 0.018, 8, 96, Math.PI), new THREE.MeshBasicMaterial({ color, toneMapped: false }));
    const holder = new THREE.Group(); m.rotation.z = -Math.PI / 2; holder.add(m); spin.add(holder); return holder;
  };
  const home = meridian(0xd8342c), ship = meridian(0xffc21a);
  const wedgeMat = new THREE.MeshBasicMaterial({ color: 0xff9a2a, transparent: true, opacity: 0.5, side: THREE.DoubleSide, depthWrite: false, toneMapped: false });
  const wedge = new THREE.Mesh(new THREE.BufferGeometry(), wedgeMat); spin.add(wedge);
  const lonToRot = (lon) => THREE.MathUtils.degToRad(lon) + Math.PI / 2;   // rotation.y placing a meridian at lon
  grp.userData = {
    spin, home, ship, wedge, radius,
    setLongitudes(homeLon, shipLon) {
      home.rotation.y = lonToRot(homeLon); ship.rotation.y = lonToRot(shipLon);
      const a0 = Math.min(homeLon, shipLon), a1 = Math.max(homeLon, shipLon);
      wedge.geometry.dispose();
      if (a1 - a0 < 0.05) { wedge.geometry = new THREE.BufferGeometry(); return; }
      // SphereGeometry phi measured from +x? three: x = -cos(phi)sin(theta); phi=0 -> -x. lon=-180 at u=0.
      wedge.geometry = new THREE.SphereGeometry(radius * 1.006, 32, 24, THREE.MathUtils.degToRad(a0 + 180), THREE.MathUtils.degToRad(a1 - a0), 0.12, Math.PI - 0.24);
    },
  };
  // brass stand
  const ring = new THREE.Mesh(new THREE.TorusGeometry(radius * 1.08, radius * 0.03, 8, 64, Math.PI * 1.25), mats.brass);
  ring.rotation.z = Math.PI * 0.62; grp.add(ring);
  const post = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.05, radius * 0.9, 16), mats.brass); post.position.y = -radius * 1.35; grp.add(post);
  const foot = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.2, 0.06, 32), mats.darkWood); foot.position.y = -radius * 1.8; grp.add(foot);
  foot.castShadow = post.castShadow = ring.castShadow = true;
  return grp;
}

// ---------- paper props ----------
const texCache = {};
export function paper(name, height, base = '/assets/props') {
  const tex = texCache[name] ||= (() => { const t = new THREE.TextureLoader().load(`${base}/${name}.png`); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; })();
  const mat = new THREE.MeshStandardMaterial({ map: tex, alphaTest: 0.4, roughness: 0.9, side: THREE.DoubleSide });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), mat);
  m.userData.height = height; m.castShadow = true; m.receiveShadow = true;
  tex.userData = tex.userData || {};
  const fit = () => { const im = tex.image; if (im && im.width) m.scale.set(height * im.width / im.height, height, 1); };
  if (tex.image && tex.image.width) fit(); else tex.onUpdate = fit;
  m.userData.fit = fit;
  return m;
}

// ---------- Meshy sea clock (GLB) with a live dial ----------
export async function loadSeaClock(url) {
  const gltf = await new GLTFLoader().loadAsync(url);
  const src = gltf.scene;
  const box = new THREE.Box3().setFromObject(src);
  const size = box.getSize(new THREE.Vector3());
  const s = 0.62 / size.y;                      // ~62 cm tall
  src.scale.setScalar(s);
  src.position.set(-((box.min.x + box.max.x) / 2) * s, -box.min.y * s, -((box.min.z + box.max.z) / 2) * s);
  src.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  const wrap = new THREE.Group(); wrap.add(src); wrap.updateMatrixWorld(true);
  // find the dial face: ray from the front at the dial centre
  const ray = new THREE.Raycaster(new THREE.Vector3(0, 0.62 * 0.574, 3), new THREE.Vector3(0, 0, -1));
  const hit = ray.intersectObject(wrap, true)[0];
  const z = hit ? hit.point.z + 0.004 : 0.2;
  return { wrap, dialY: 0.62 * 0.574, dialZ: z, dialR: 0.62 * 0.205 };
}
export function seaClockInstance(base, tint = null) {
  const g = base.wrap.clone(true);
  if (tint) g.traverse(o => { if (o.isMesh) { o.material = o.material.clone(); o.material.color.multiply(new THREE.Color(tint)); } });
  const dial = new Dial(base.dialR * 0.92, { glow: 0.2 }); dial.mesh.position.set(0, base.dialY, base.dialZ);
  g.add(dial.mesh); g.userData.dial = dial;
  return g;
}
