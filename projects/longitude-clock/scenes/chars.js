// Flat 2D stick-figure characters drawn in code (heads, faces, hands, limbs),
// dressed with GPT Image 2 costume/hat/wig cut-outs, shown on camera-facing
// cards that are lit by the scene and cast shadows.
import * as THREE from 'three';

export const DW = 600, DH = 1050;          // design canvas (px); soles at y = SOLE
const SOLE = 1030;
export const CARD_H = 1.75;                // metres (soles to top of canvas)
const CARD_W = CARD_H * DW / DH;
const INK = '#2a1a2c', SKIN = '#f3d2b3', SKIN_SH = '#e2b897';

// Where each costume's cuffs sit, as fractions of the drawn costume box.
const COSTUMES = {
  navigator: { file: 'costume_navigator', cuffL: [0.06, 0.60], cuffR: [0.94, 0.60], sleeve: '#1f2d52' },
  sailor: { file: 'costume_sailor', cuffL: [0.05, 0.40], cuffR: [0.95, 0.40], sleeve: '#2c4f86' },
  craftsman: { file: 'costume_craftsman', cuffL: [0.06, 0.42], cuffR: [0.94, 0.42], sleeve: '#efe4cf' },
  official: { file: 'costume_official', cuffL: [0.05, 0.60], cuffR: [0.95, 0.60], sleeve: '#6f7072' },
};
// Headwear placement: width (px) and top (px) in design space, layer order.
const HEADWEAR = {
  hat_tricorn: { w: 330, top: 40, front: true },
  cap_sailor: { w: 250, top: 52, front: true },
  cap_workman: { w: 280, top: 60, front: true },
  wig_white: { w: 330, top: 56, front: true },
  wig_grey: { w: 350, top: 52, front: true },
};

export async function loadCharImages(base) {
  const names = [...Object.values(COSTUMES).map(c => c.file), ...Object.keys(HEADWEAR)];
  const imgs = {};
  await Promise.all(names.map(n => new Promise((res, rej) => {
    const im = new Image(); im.onload = () => { imgs[n] = im; res(); }; im.onerror = rej; im.src = `${base}/${n}.png`;
  })));
  return imgs;
}

// Deterministic hash for blinks etc.
const hash = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

export class Character {
  constructor(imgs, { costume, headwear = null, seed = 1, scale = 1 }) {
    this.imgs = imgs; this.costume = costume; this.headwear = headwear; this.seed = seed;
    this.canvas = document.createElement('canvas');
    this.canvas.width = 450; this.canvas.height = Math.round(450 * DH / DW);
    this.ctx = this.canvas.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.canvas);
    this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.anisotropy = 4;
    const geo = new THREE.PlaneGeometry(CARD_W, CARD_H);
    geo.translate(0, CARD_H / 2 - (DH - SOLE) / DH * CARD_H, 0);   // origin at the soles
    const mat = new THREE.MeshStandardMaterial({ map: this.tex, alphaTest: 0.5, roughness: 0.95, metalness: 0, side: THREE.DoubleSide, emissive: 0xffffff, emissiveMap: this.tex, emissiveIntensity: 0.42 });
    this.mesh = new THREE.Mesh(geo, mat);
    this.mesh.castShadow = true;
    this.mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: this.tex, alphaTest: 0.5 });
    this.mesh.scale.setScalar(scale);
    // contact shadow blob (anchors the feet visually)
    const blobTex = blobTexture();
    this.blob = new THREE.Mesh(new THREE.PlaneGeometry(0.75, 0.32), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false, opacity: 0.55 }));
    this.blob.rotation.x = -Math.PI / 2; this.blob.position.y = 0.012;
    this.root = new THREE.Group(); this.root.add(this.mesh, this.blob);
    this.pose = { expr: 'neutral', gaze: [0, 0], armL: null, armR: null, bob: 0, lean: 0, fx: null };
  }

  // Face the camera by turning about the parent's local up axis only
  // (so a character on a rocking ship stays planted on the deck).
  faceCamera(camera) {
    const p = this.root.parent; if (!p) return;
    const camLocal = p.worldToLocal(camera.getWorldPosition(new THREE.Vector3()));
    const d = camLocal.sub(this.root.position);
    this.mesh.rotation.y = Math.atan2(d.x, d.z);
  }

  // Map a design-space point (px) on the card to the root's local space.
  cardPoint(x, y) {
    const s = this.mesh.scale.x;
    const v = new THREE.Vector3((x / DW - 0.5) * CARD_W, (SOLE - y) / DH * CARD_H, 0.02).multiplyScalar(s);
    v.applyAxisAngle(new THREE.Vector3(0, 1, 0), this.mesh.rotation.y);
    return v;
  }

  cuff(side) {
    const c = COSTUMES[this.costume]; const b = this.costumeBox();
    const f = side === 'L' ? c.cuffL : c.cuffR;
    return [b.x + f[0] * b.w, b.y + f[1] * b.h];
  }
  costumeBox() {
    const im = this.imgs[COSTUMES[this.costume].file];
    const w = 372, h = w * im.height / im.width;
    return { x: 300 - w / 2, y: 318 + this.pose.bob, w, h };
  }
  handPos(side) {
    const arm = side === 'L' ? this.pose.armL : this.pose.armR;
    const [cx, cy] = this.cuff(side);
    return arm ? [cx + arm[0], cy + arm[1]] : [cx, cy + 14];
  }

  draw(t) {
    const g = this.ctx, k = this.canvas.width / DW, P = this.pose;
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, this.canvas.width, this.canvas.height);
    g.setTransform(k, 0, 0, k, 0, 0);
    g.lineCap = 'round'; g.lineJoin = 'round';
    g.translate(300, SOLE); g.rotate(P.lean * Math.PI / 180); g.translate(-300, -SOLE);
    const box = this.costumeBox();
    // legs
    const legTop = box.y + box.h - 40;
    for (const lx of [262, 338]) {
      g.strokeStyle = INK; g.lineWidth = 15; g.beginPath(); g.moveTo(lx, legTop); g.lineTo(lx, SOLE - 16); g.stroke();
      g.fillStyle = '#3a2620'; g.strokeStyle = INK; g.lineWidth = 6;
      g.beginPath(); g.ellipse(lx + (lx < 300 ? -10 : 10), SOLE - 12, 30, 15, 0, 0, Math.PI * 2); g.fill(); g.stroke();
    }
    // back hair (wig tails) drawn behind costume? wigs are drawn in front later.
    // neck
    g.fillStyle = SKIN; g.strokeStyle = INK; g.lineWidth = 6;
    g.beginPath(); g.rect(282, 300 + P.bob, 36, 40); g.fill(); g.stroke();
    // costume
    const im = this.imgs[COSTUMES[this.costume].file];
    g.drawImage(im, box.x, box.y, box.w, box.h);
    // arms (forearms out of the cuffs) + hands
    for (const side of ['L', 'R']) {
      const [cx, cy] = this.cuff(side); const [hx, hy] = this.handPos(side);
      const arm = side === 'L' ? P.armL : P.armR;
      if (arm) {
        g.strokeStyle = INK; g.lineWidth = 36; g.beginPath(); g.moveTo(cx, cy); g.lineTo(hx, hy); g.stroke();
        g.strokeStyle = COSTUMES[this.costume].sleeve; g.lineWidth = 22; g.beginPath(); g.moveTo(cx, cy); g.lineTo(hx, hy); g.stroke();
      }
      g.fillStyle = SKIN; g.strokeStyle = INK; g.lineWidth = 6;
      g.beginPath(); g.arc(hx, hy, 21, 0, Math.PI * 2); g.fill(); g.stroke();
    }
    // head (bean: wider crown, narrower chin)
    const hx = 300, hy = 196 + P.bob;
    g.fillStyle = SKIN; g.strokeStyle = INK; g.lineWidth = 8;
    headPath(g, hx, hy); g.fill();
    g.save(); g.clip(); g.fillStyle = SKIN_SH; g.globalAlpha = 0.55;
    g.beginPath(); g.ellipse(hx + 70, hy + 60, 90, 120, -0.3, 0, Math.PI * 2); g.fill(); g.restore();
    headPath(g, hx, hy); g.stroke();
    // ears
    for (const s of [-1, 1]) { g.fillStyle = SKIN; g.beginPath(); g.ellipse(hx + s * 118, hy + 10, 14, 22, 0, 0, Math.PI * 2); g.fill(); g.stroke(); }
    this.drawFace(g, hx, hy, t);
    // headwear
    if (this.headwear) {
      const hw = HEADWEAR[this.headwear], him = this.imgs[this.headwear];
      const w = hw.w, h = w * him.height / him.width;
      g.drawImage(him, hx - w / 2, hw.top + P.bob, w, h);
    }
    // effects drawn on the card (question mark, sweat, sparkle)
    if (P.fx) this.drawFx(g, P.fx, t, hx, hy);
    this.tex.needsUpdate = true;
  }

  drawFace(g, hx, hy, t) {
    const P = this.pose, e = P.expr;
    const [gx, gy] = P.gaze;
    const ey = hy + 4, ex = 44;
    // blinks: every 1.6–3.4 s, 4 frames long
    const period = 1.6 + 1.8 * hash(this.seed);
    const ph = ((t + hash(this.seed + 9) * period) % period);
    const blink = ph < 0.13;
    g.strokeStyle = INK; g.fillStyle = INK; g.lineWidth = 7;
    const happyEyes = e === 'happy' || e === 'proud';
    for (const s of [-1, 1]) {
      const x = hx + s * ex + gx * 7, y = ey + gy * 6;
      if (blink || e === 'reflective') {
        g.beginPath(); g.moveTo(x - 14, y + (e === 'reflective' ? 4 : 0)); g.quadraticCurveTo(x, y + (e === 'reflective' ? 12 : 6), x + 14, y + (e === 'reflective' ? 4 : 0)); g.stroke();
      } else if (happyEyes) {
        g.beginPath(); g.moveTo(x - 15, y + 5); g.quadraticCurveTo(x, y - 14, x + 15, y + 5); g.stroke();
      } else {
        const r = e === 'surprised' ? 16 : 12.5;
        g.beginPath(); g.ellipse(x, y, r * 0.85, r, 0, 0, Math.PI * 2); g.fill();
      }
    }
    // brows
    const brow = {
      neutral: [0, 0], happy: [-4, 0], proud: [-6, 0], puzzled: [-14, 10], worried: [-10, 12], frustrated: [10, -10],
      surprised: [-18, 0], determined: [8, -6], reflective: [-2, 4], wry: [-12, 4],
    }[e] || [0, 0];
    g.lineWidth = 8;
    for (const s of [-1, 1]) {
      const x = hx + s * ex, base = ey - 34;
      // brow[0]: lift (neg = up); brow[1]: inner tilt; puzzled raises one side only
      const lift = (e === 'puzzled' || e === 'wry') ? (s < 0 ? brow[0] : 2) : brow[0];
      const inner = (e === 'puzzled' || e === 'wry') ? (s < 0 ? -4 : 6) : brow[1];
      g.beginPath();
      g.moveTo(x - s * -20, base + lift);               // outer end
      g.lineTo(x - s * 16, base + lift + inner);         // inner end
      g.stroke();
    }
    // mouth
    const my = hy + 64; g.lineWidth = 7; g.beginPath();
    switch (e) {
      case 'happy': case 'proud':
        g.moveTo(hx - 30, my - 6); g.quadraticCurveTo(hx, my + 26, hx + 30, my - 6); g.closePath();
        g.fillStyle = '#7a2e36'; g.fill(); g.stroke(); break;
      case 'surprised': g.ellipse(hx, my + 4, 12, 16, 0, 0, Math.PI * 2); g.fillStyle = '#7a2e36'; g.fill(); g.stroke(); break;
      case 'worried': case 'frustrated':
        g.moveTo(hx - 24, my + 8); g.quadraticCurveTo(hx, my - 8, hx + 24, my + 8); g.stroke(); break;
      case 'puzzled': case 'wry':
        g.moveTo(hx - 22, my + 4); g.quadraticCurveTo(hx + 4, my - 2, hx + 24, my - 6); g.stroke(); break;
      case 'determined': g.moveTo(hx - 22, my + 2); g.lineTo(hx + 22, my + 2); g.stroke(); break;
      case 'reflective':
        g.moveTo(hx - 18, my + 2); g.quadraticCurveTo(hx, my + 10, hx + 18, my + 2); g.stroke(); break;
      default: g.moveTo(hx - 20, my); g.quadraticCurveTo(hx, my + 12, hx + 20, my); g.stroke();
    }
  }

  drawFx(g, fx, t, hx, hy) {
    const a = Math.min(1, Math.max(0, fx.amt ?? 1)); if (a <= 0) return;
    g.save(); g.globalAlpha = a;
    if (fx.type === 'question') {
      g.font = 'bold 120px Georgia, serif'; g.textAlign = 'center';
      g.lineWidth = 10; g.strokeStyle = '#fff'; g.fillStyle = INK;
      const y = hy - 140 - 10 * Math.sin(t * 4);
      g.strokeText('?', hx + 150, y); g.fillText('?', hx + 150, y);
    } else if (fx.type === 'sweat') {
      g.fillStyle = '#8fd0ff'; g.strokeStyle = INK; g.lineWidth = 5;
      const y = hy - 40 + ((t * 60) % 40);
      g.beginPath(); g.moveTo(hx + 128, y - 26); g.quadraticCurveTo(hx + 146, y, hx + 128, y + 8); g.quadraticCurveTo(hx + 110, y, hx + 128, y - 26); g.fill(); g.stroke();
    } else if (fx.type === 'steam') {
      g.strokeStyle = '#555'; g.lineWidth = 8;
      for (const s of [-1, 1]) { const o = (t * 3) % 1; g.globalAlpha = a * (1 - o);
        g.beginPath(); g.arc(hx + s * 150, hy - 120 - o * 60, 18 + o * 10, 0, Math.PI * 2); g.stroke(); }
    }
    g.restore();
  }
}

function headPath(g, hx, hy) {
  g.beginPath();
  g.moveTo(hx, hy - 128);
  g.bezierCurveTo(hx + 92, hy - 130, hx + 124, hy - 60, hx + 118, hy + 8);
  g.bezierCurveTo(hx + 112, hy + 84, hx + 64, hy + 124, hx, hy + 124);
  g.bezierCurveTo(hx - 64, hy + 124, hx - 112, hy + 84, hx - 118, hy + 8);
  g.bezierCurveTo(hx - 124, hy - 60, hx - 92, hy - 130, hx, hy - 128);
  g.closePath();
}
function blobTexture() {
  const c = document.createElement('canvas'); c.width = 128; c.height = 64; const g = c.getContext('2d');
  const gr = g.createRadialGradient(64, 32, 2, 64, 32, 62);
  gr.addColorStop(0, 'rgba(20,12,24,0.85)'); gr.addColorStop(0.55, 'rgba(20,12,24,0.35)'); gr.addColorStop(1, 'rgba(20,12,24,0)');
  g.save(); g.scale(1, 0.5); g.translate(0, 32); g.restore();
  g.fillStyle = gr; g.fillRect(0, 0, 128, 64);
  const t = new THREE.CanvasTexture(c); return t;
}
