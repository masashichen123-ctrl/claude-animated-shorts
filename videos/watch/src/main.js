import * as THREE from '../node_modules/three/build/three.module.js';
import { build, pose, POS } from './model.js';
import * as TL from './timeline.js';
const { NF, SHOTS, CAPS, STEPS, TITLE, END, speedAt, simAt, beatsBetween, BW } = TL;

const LW = 270, LH = 480, OW = 540, OH = 960;
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(LW, LH); renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(28, LW / LH, 0.5, 400);
// soft workshop light: warm key, cool fill, a spot pool on the wall
scene.add(new THREE.AmbientLight(0x7080b8, 0.8));
const key = new THREE.DirectionalLight(0xfff0d6, 2.3); key.position.set(-8, 12, 16); scene.add(key);
const fill = new THREE.DirectionalLight(0x7f9cff, 0.55); fill.position.set(12, -6, 8); scene.add(fill);
const spot = new THREE.SpotLight(0xffe2b0, 2.2, 0, 0.42, 1.0, 0); spot.position.set(-2, 6, 34); spot.target.position.set(0.6, 0, -7); scene.add(spot, spot.target);
const R = build(scene);

// ---------- ID pass materials ----------
let nid = 1; const idMats = new Map();
function idMat(id) { if (!idMats.has(id)) { const m = new THREE.MeshBasicMaterial(); m.color.setRGB((id % 256) / 255, (Math.floor(id / 256) % 256) / 255, 0.5, THREE.LinearSRGBColorSpace); idMats.set(id, m); } return idMats.get(id); }
scene.traverse(o => { if (o.isMesh) o.userData.id = nid++; });
// parts that should read as one surface share an ID (no outline between them)
const share = (a, b) => { b.userData.id = a.userData.id; };
scene.traverse(o => { if (o.userData.shareWith) share(o.userData.shareWith, o); });
const meshes = []; scene.traverse(o => { if (o.isMesh) meshes.push(o); });
const rtC = new THREE.WebGLRenderTarget(LW, LH, { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const rtI = new THREE.WebGLRenderTarget(LW, LH, { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthTexture: new THREE.DepthTexture(LW, LH) });

// ---------- palette (small, dithered) ----------
const PAL = ['0a0e1f', '121a36', '1c2850', '2a3a6e', '3b4f8f', '4a2c10', '7a4c18', 'b07a2a', 'e0aa45', 'ffd97a', '2e3440', '565f70', '8c96a8', 'c4ccd8', 'f2f5fa', '5c0c22', 'a3183a', 'f0506a', '1e3fa0', '4f86ff', 'fff1c8', '3a2a1e', '6b4a33'];
const palV = PAL.map(h => new THREE.Vector3(parseInt(h.slice(0, 2), 16) / 255, parseInt(h.slice(2, 4), 16) / 255, parseInt(h.slice(4, 6), 16) / 255));
while (palV.length < 24) palV.push(palV[0].clone());
const post = new THREE.ShaderMaterial({
  uniforms: { tC: { value: rtC.texture }, tI: { value: rtI.texture }, tD: { value: rtI.depthTexture }, res: { value: new THREE.Vector2(LW, LH) }, pal: { value: palV }, npal: { value: PAL.length } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
  fragmentShader: `uniform sampler2D tC, tI, tD; uniform vec2 res; uniform vec3 pal[24]; uniform int npal; varying vec2 vUv;
  float bayer(vec2 p){ int x = int(mod(p.x, 4.0)), y = int(mod(p.y, 4.0)); int i = x + y * 4;
    float m[16] = float[16](0.,8.,2.,10.,12.,4.,14.,6.,3.,11.,1.,9.,15.,7.,13.,5.); return (m[i] + 0.5) / 16.0; }
  vec3 toS(vec3 c){ return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, c)); }
  void main(){ vec2 px = 1.0 / res; vec3 id = texture2D(tI, vUv).rgb; float d = texture2D(tD, vUv).r; bool edge = false;
    vec2 o[4]; o[0] = vec2(1.,0.); o[1] = vec2(-1.,0.); o[2] = vec2(0.,1.); o[3] = vec2(0.,-1.);
    for (int k = 0; k < 4; k++){ vec2 q = vUv + o[k] * px; vec3 idn = texture2D(tI, q).rgb; float dn = texture2D(tD, q).r; if (distance(idn, id) > 0.002 && dn < d - 0.000002) edge = true; }
    if (edge){ gl_FragColor = vec4(0.024, 0.031, 0.06, 1.0); return; }
    vec3 c = toS(texture2D(tC, vUv).rgb); c = (c - 0.5) * 1.1 + 0.52;
    c += (bayer(gl_FragCoord.xy) - 0.5) * 0.11;
    float best = 1e9; vec3 bc = pal[0];
    for (int i = 0; i < 24; i++){ if (i >= npal) break; vec3 e = (c - pal[i]) * vec3(0.9, 1.2, 0.7); float dd = dot(e, e); if (dd < best){ best = dd; bc = pal[i]; } }
    gl_FragColor = vec4(bc, 1.0); }`,
  depthTest: false, depthWrite: false });
const pscene = new THREE.Scene(); const pcam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); pscene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), post));

// ---------- 2D output ----------
const out = document.createElement('canvas'); out.width = OW; out.height = OH; document.body.appendChild(out); const og = out.getContext('2d'); og.imageSmoothingEnabled = false;
const hud = document.createElement('canvas'); hud.width = OW; hud.height = OH; const hg = hud.getContext('2d');
const YEL = '#ffd43b', WHITE = '#ffffff', BLACK = '#06080f';
await document.fonts.load('16px "Press Start 2P"');

// ---------- camera per shot ----------
const ease = t => t * t * (3 - 2 * t);
const lerp = (a, b, k) => a + (b - a) * k;
function shotOf(f) { return SHOTS.find(s => f >= s.a && f < s.b) || SHOTS[SHOTS.length - 1]; }
function setCam(f) { const s = shotOf(f); const k = ease(Math.min(1, Math.max(0, (f - s.a) / (s.b - s.a)))); const d = lerp(s.d[0], s.d[1], k), az = lerp(s.az[0], s.az[1], k), el = lerp(s.el[0], s.el[1], k);
  camera.position.set(s.t[0] + d * Math.sin(az) * Math.cos(el), s.t[1] + d * Math.sin(el), s.t[2] + d * Math.cos(az) * Math.cos(el)); camera.lookAt(s.t[0], s.t[1], s.t[2]); camera.updateMatrixWorld(); }

// ---------- particles ----------
function rnd(seed) { let x = Math.sin(seed * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
const TAU = new Float64Array(NF + 1); for (let f = 1; f <= NF; f++) TAU[f] = TAU[f - 1] + Math.min(2, Math.max(0.08, speedAt(f))) / 30;
const BEATS = beatsBetween(0, NF);
const proj = (x, y, z) => { const v = new THREE.Vector3(x, y, z).project(camera); return v.z > 1 ? null : [Math.floor((v.x + 1) / 2 * LW), Math.floor((1 - v.y) / 2 * LH)]; };
const dot = (p, c, a = 1, sz = 1) => { if (!p || p[0] < 0 || p[1] < 0 || p[0] >= LW || p[1] >= LH) return; og.globalAlpha = a; og.fillStyle = c; og.fillRect(p[0] * 2, p[1] * 2, 2 * sz, 2 * sz); og.globalAlpha = 1; };
function stoneTipAfter(h) { const sg = (h % 2 === 0) ? 1 : -1; const phi = R.phiGeo(sg * BW); const idx = (h % 2 === 0) ? R.inEven : 1 - R.inEven; const t = R.stoneTips[idx]; const c = Math.cos(phi), s = Math.sin(phi); return [POS.P[0] + c * t[0] - s * t[1], POS.P[1] + s * t[0] + c * t[1], 0.15]; }
function particles(f, sp) {
  const tau = TAU[Math.min(NF, Math.floor(f))];
  for (let i = 0; i < 140; i++) { const bx = -9 + 20 * rnd(i), by = -13 + 25 * rnd(i + 0.31), bz = 0.8 + 5 * rnd(i + 0.77); const vx = (rnd(i + 0.5) - 0.5) * 0.5, vy = 0.12 + 0.25 * rnd(i + 0.9);
    const x = -9 + ((bx + 9 + vx * tau + 0.4 * Math.sin(tau * 0.7 + i)) % 20 + 20) % 20, y = -13 + ((by + 13 + vy * tau) % 25 + 25) % 25;
    const tw = 0.5 + 0.5 * Math.sin(tau * (1.5 + rnd(i + 2)) + i); if (tw < 0.25) continue; dot(proj(x, y, bz), ['#fff1c8', '#c4ccd8', '#8c96a8', '#ffd97a'][i % 4], 0.5 + 0.5 * tw); }
  // impact glints where the escape wheel lands on a pallet stone
  if (sp < 2.5) for (const b of BEATS) { const age = f - b.f; if (age < 0 || age > 18) continue; const tip = stoneTipAfter(b.h); const p = proj(...tip); if (!p) continue;
    const n = sp < 0.3 ? 16 : sp < 0.9 ? 9 : 4; for (let k = 0; k < n; k++) { const life = 8 + 10 * rnd(b.h * 13 + k); if (age > life) continue; const a = rnd(b.h * 7 + k * 3) * Math.PI * 2, v = 0.5 + 1.8 * rnd(b.h * 5 + k);
      dot([Math.round(p[0] + Math.cos(a) * v * age), Math.round(p[1] + Math.sin(a) * v * age + 0.05 * age * age)], k % 3 === 0 ? '#ffffff' : (k % 3 === 1 ? '#ffd97a' : '#f2f5fa'), 1, sp < 0.5 && k < 6 ? 2 : 1); } }
  // air streaks behind the balance's blue timing screws (slow motion only)
  if (sp < 0.5) { for (let m = 0; m < 2; m++) { let prev = null; for (let k = 0; k <= 7; k++) { const st = TL.mech(simAt(Math.max(0, f - k * 0.7))); const a = st.beta + m * Math.PI; const q = proj(POS.Bal[0] + 2.12 * Math.cos(a), POS.Bal[1] + 2.12 * Math.sin(a), 0.75);
        if (k > 0 && q && prev && Math.hypot(q[0] - prev[0], q[1] - prev[1]) > 0.8) dot(q, k < 3 ? '#f2f5fa' : '#8c96a8', 0.9 - k * 0.11); if (k === 0) prev = q; } } }
}

// ---------- HUD (pixel font, hard edges) ----------
function txt(s, x, y, size, color) { hg.font = `${size}px "Press Start 2P"`; hg.textBaseline = 'top'; hg.fillStyle = color; hg.fillText(s, Math.round(x), Math.round(y)); return hg.measureText(s).width; }
function tw(s, size) { hg.font = `${size}px "Press Start 2P"`; return hg.measureText(s).width; }
function panel(x, y, w, h, border = 4, fillc = BLACK) { x = Math.round(x); y = Math.round(y); w = Math.round(w); h = Math.round(h); hg.fillStyle = WHITE; hg.fillRect(x - border, y - border, w + 2 * border, h + 2 * border); hg.fillStyle = fillc; hg.fillRect(x, y, w, h); }
function tokens(text) { const out = []; let yel = false; for (const part of text.split(/(\{|\})/)) { if (part === '{') { yel = true; continue; } if (part === '}') { yel = false; continue; } for (const w of part.split(' ')) if (w) out.push({ w, yel }); } return out; }
function richLines(text, size, maxW) { const toks = tokens(text); const lines = [[]]; let cw = 0; const sp = tw(' ', size);
  for (const t of toks) { const ww = tw(t.w, size); if (cw > 0 && cw + sp + ww > maxW) { lines.push([]); cw = 0; } lines[lines.length - 1].push(t); cw += (cw > 0 ? sp : 0) + ww; } return lines; }
function drawRich(lines, cx, y, size, lh) { const sp = tw(' ', size); lines.forEach((ln, i) => { const w = ln.reduce((a, t) => a + tw(t.w, size), 0) + sp * (ln.length - 1); let x = Math.round((cx - w / 2) / 2) * 2; for (const t of ln) { x += txt(t.w, x, y + i * lh, size, t.yel ? YEL : WHITE) + sp; } }); }
function pop(f, a, b) { const k = f - a; if (k < 0 || f >= b) return 0; return k < 2 ? 0.35 : k < 4 ? 0.75 : 1; }
function pline(x0, y0, x1, y1, c, w = 4) { const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) / 2); hg.fillStyle = c; for (let i = 0; i <= n; i++) { const x = x0 + (x1 - x0) * i / n, y = y0 + (y1 - y0) * i / n; hg.fillRect(Math.round(x / 2) * 2 - w / 2, Math.round(y / 2) * 2 - w / 2, w, w); } }
function speedLabel(sp) { if (sp > 1.15) return { tag: `TIME-LAPSE X${Math.round(sp)}`, short: `X${Math.round(sp)}`, c: '#7fe0ff' }; if (sp < 0.87) return { tag: `SLOW-MO 1/${Math.round(1 / sp)}`, short: `1/${Math.round(1 / sp)}`, c: YEL }; return { tag: 'REAL SPEED', short: 'X1', c: WHITE }; }
function drawHUD(f, sp) {
  hg.clearRect(0, 0, OW, OH);
  // speed tag (top-left)
  const L = speedLabel(sp); const w = tw(L.tag, 16); panel(16, 16, w + 16, 30, 3); txt(L.tag, 24, 24, 16, L.c);
  // caption box
  const cap = CAPS.find(c => f >= c.a && f < c.b);
  if (cap) { const k = pop(f, cap.a, cap.b); const lines = richLines(cap.text, 16, 470); const h = lines.length * 26 + 18; const hh = Math.round(h * k / 2) * 2; const bw = 500;
    panel(270 - bw / 2, 70 + (h - hh) / 2, bw, hh, 4); if (k >= 1) drawRich(lines, 270, 70 + 13, 16, 26); }
  // step label (bottom-left)
  const stp = STEPS.find(s => f >= s.a && f < s.b);
  if (stp) { const k = pop(f, stp.a, stp.b); if (k > 0) { const lw = tw(stp.label, 16); const y = 884; panel(20, y, 40, 40, 3, YEL); if (k >= 1) txt(String(stp.n), 28, y + 4, 32, BLACK); panel(70, y + 4, Math.round((lw + 18) * k), 32, 3); if (k >= 1) txt(stp.label, 79, y + 12, 16, WHITE); } }
  // live speed gauge (bottom-right)
  { const cx = 468, cy = 908, r = 48; panel(410, 846, 116, 92, 3); txt('SPEED', 448, 852, 8, '#8c96a8');
    for (let i = 0; i <= 8; i++) { const a = Math.PI * (1.1 + 0.8 * i / 8); const c = i === 4 ? WHITE : (i < 4 ? YEL : '#7fe0ff'); pline(cx + Math.cos(a) * (r - 14), cy + Math.sin(a) * (r - 14), cx + Math.cos(a) * (r - 6), cy + Math.sin(a) * (r - 6), c, 2); }
    const v = Math.max(-1, Math.min(1, Math.log(sp) / Math.log(30))); const a = Math.PI * (1.5 + 0.4 * v); pline(cx, cy, cx + Math.cos(a) * (r - 10), cy + Math.sin(a) * (r - 10), '#f0506a', 4); hg.fillStyle = WHITE; hg.fillRect(cx - 4, cy - 4, 8, 8);
    const s = L.short; txt(s, cx - tw(s, 16) / 2, 916, 16, L.c); }
  // title card
  if (f >= TITLE.a && f < TITLE.b) { const k = pop(f, TITLE.a, TITLE.b); const bw = 420, bh = 222, y = 150; const hh = Math.round(bh * k / 2) * 2; panel(270 - bw / 2, y + (bh - hh) / 2, bw, hh, 6);
    if (k >= 1) { const L1 = 'HOW DOES A', L2 = 'MECHANICAL', L3 = 'WATCH', L4 = 'WORK?'; txt(L1, 270 - tw(L1, 24) / 2, y + 22, 24, WHITE); txt(L2, 270 - tw(L2, 32) / 2, y + 66, 32, YEL); txt(L3, 270 - tw(L3, 32) / 2, y + 114, 32, YEL); txt(L4, 270 - tw(L4, 24) / 2, y + 168, 24, WHITE); }
    if (f >= TITLE.a + 14) { const k2 = pop(f, TITLE.a + 14, TITLE.b); const s1 = '28,800', s2 = ' BEATS AN HOUR'; const ww = tw(s1 + s2, 16); panel(270 - (ww + 24) / 2, 406, Math.round((ww + 24) * k2 / 2) * 2, 32, 3); if (k2 >= 1) { const x0 = Math.round((270 - ww / 2) / 2) * 2; txt(s1, x0, 414, 16, YEL); txt(s2, x0 + tw(s1, 16), 414, 16, WHITE); } } }
  // end card
  if (f >= END.a) { const k = pop(f, END.a, END.b + 10); const bw = 440, bh = 150, y = 160; const hh = Math.round(bh * k / 2) * 2; panel(270 - bw / 2, y + (bh - hh) / 2, bw, hh, 6);
    if (k >= 1) { txt('691,200', 270 - tw('691,200', 48) / 2, y + 24, 48, YEL); txt('BEATS A DAY', 270 - tw('BEATS A DAY', 24) / 2, y + 96, 24, WHITE); }
    if (f >= END.a + 16) { const k2 = pop(f, END.a + 16, END.b + 10); const s = 'FROM ONE WIND OF THE SPRING'; const ww = tw(s, 16); panel(270 - (ww + 24) / 2, 340, Math.round((ww + 24) * k2 / 2) * 2, 32, 3); if (k2 >= 1) txt(s, Math.round((270 - ww / 2) / 2) * 2, 348, 16, WHITE); } }
  // hard edges: threshold alpha so the font has no soft pixels
  const id = hg.getImageData(0, 0, OW, OH), d = id.data; for (let i = 3; i < d.length; i += 4) d[i] = d[i] >= 110 ? 255 : 0; hg.putImageData(id, 0, 0);
}

// ---------- frame ----------
window.renderFrame = (f) => {
  const sp = speedAt(f); pose(R, simAt(f)); setCam(f);
  renderer.setRenderTarget(rtC); renderer.setClearColor(0x0d1430, 1); renderer.render(scene, camera);
  for (const m of meshes) { m.userData.mat = m.material; m.material = idMat(m.userData.id); }
  renderer.setRenderTarget(rtI); renderer.setClearColor(new THREE.Color().setRGB(0, 0, 1, THREE.LinearSRGBColorSpace), 1); renderer.render(scene, camera);
  for (const m of meshes) m.material = m.userData.mat;
  renderer.setRenderTarget(null); renderer.render(pscene, pcam);
  og.imageSmoothingEnabled = false; og.drawImage(renderer.domElement, 0, 0, OW, OH);
  particles(f, sp); drawHUD(f, sp); og.drawImage(hud, 0, 0);
};
window.NF = NF; window.ready = true;
