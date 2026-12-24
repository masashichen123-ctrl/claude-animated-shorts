// The keyboard world: painted 3D places (built when first needed): desk, workshop, telegraph office, street.
// update(id, f, camera) poses everything for shot `id` at frame f.
import * as THREE from "three";
import { Batch, boxGeo, V, lam, house, prop, quad, Kit } from "./build";
import { rep, ctex, rng, planksHD, beamHD, stoneHD, cobbleHD, grassHD, cloudHD } from "./paint";
import { LIGHTS, LOOK, LightPreset } from "./lights";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Pool, Actor, Fx, stage } from "./cast";
import { FPS, SHOTS, C, camAt, V3, ShotDef, SET_X, SetName, seg, pop, lerp, ABC, Stage_, Hit, Mach, slotRC, keyAt, hitK, DP, DTOP, DT, deskKey, DHITS, TWHITS, PHONE, TPW, ST, AL, NARM, twKey, armTh, TOPS, M2, M3, M4S, S2, S3, S4, H2, H3, H4, barK, L_QWE, L_NEW, BEEPS, SOUND, BOARD, XP, XM, XL } from "./story";

/** letters as strokes in a unit box (y down); 26 = question mark */
const arc = (cx: number, cy: number, rx: number, ry: number, a: number, b: number, n = 14): [number, number][] => Array.from({ length: n + 1 }, (_, i) => { const t = ((a + ((b - a) * i) / n) * Math.PI) / 180; return [cx + rx * Math.cos(t), cy + ry * Math.sin(t)]; });
const GLYPH: [number, number][][][] = [
  [[[0, 1], [0.5, 0], [1, 1]], [[0.2, 0.66], [0.8, 0.66]]],
  [[[0.1, 0], [0.1, 1]], [[0.1, 0], ...arc(0.55, 0.24, 0.33, 0.24, -90, 90), [0.1, 0.48]], [[0.55, 0.48], ...arc(0.58, 0.74, 0.37, 0.26, -90, 90), [0.1, 1]]],
  [arc(0.55, 0.5, 0.5, 0.5, -45, -315)],
  [[[0.1, 0], [0.1, 1]], [[0.1, 0], ...arc(0.42, 0.5, 0.52, 0.5, -90, 90), [0.1, 1]]],
  [[[0.92, 0], [0.12, 0], [0.12, 1], [0.92, 1]], [[0.12, 0.5], [0.78, 0.5]]],
  [[[0.92, 0], [0.12, 0], [0.12, 1]], [[0.12, 0.5], [0.78, 0.5]]],
  [[...arc(0.52, 0.5, 0.5, 0.5, -45, -360), [0.6, 0.5]]],
  [[[0.08, 0], [0.08, 1]], [[0.92, 0], [0.92, 1]], [[0.08, 0.5], [0.92, 0.5]]],
  [[[0.5, 0], [0.5, 1]], [[0.22, 0], [0.78, 0]], [[0.22, 1], [0.78, 1]]],
  [[[0.78, 0], [0.78, 0.65], ...arc(0.43, 0.65, 0.35, 0.35, 0, 160)]],
  [[[0.1, 0], [0.1, 1]], [[0.88, 0], [0.12, 0.58]], [[0.4, 0.38], [0.92, 1]]],
  [[[0.15, 0], [0.15, 1], [0.88, 1]]],
  [[[0, 1], [0.06, 0], [0.5, 0.6], [0.94, 0], [1, 1]]],
  [[[0.08, 1], [0.08, 0], [0.92, 1], [0.92, 0]]],
  [arc(0.5, 0.5, 0.5, 0.5, 0, 360, 28)],
  [[[0.12, 1], [0.12, 0], ...arc(0.55, 0.28, 0.36, 0.28, -90, 90), [0.12, 0.56]]],
  [arc(0.5, 0.5, 0.5, 0.5, 0, 360, 28), [[0.62, 0.7], [0.98, 1.04]]],
  [[[0.12, 1], [0.12, 0], ...arc(0.55, 0.27, 0.35, 0.27, -90, 90), [0.12, 0.54]], [[0.52, 0.54], [0.92, 1]]],
  [[...arc(0.5, 0.26, 0.4, 0.26, -30, -270), ...arc(0.5, 0.75, 0.42, 0.25, -90, 150)]],
  [[[0, 0], [1, 0]], [[0.5, 0], [0.5, 1]]],
  [[[0.08, 0], [0.08, 0.6], ...arc(0.5, 0.6, 0.42, 0.4, 180, 0), [0.92, 0]]],
  [[[0.02, 0], [0.5, 1], [0.98, 0]]],
  [[[-0.05, 0], [0.22, 1], [0.5, 0.3], [0.78, 1], [1.05, 0]]],
  [[[0.05, 0], [0.95, 1]], [[0.95, 0], [0.05, 1]]],
  [[[0.02, 0], [0.5, 0.5], [0.98, 0]], [[0.5, 0.5], [0.5, 1]]],
  [[[0.06, 0], [0.94, 0], [0.06, 1], [0.94, 1]]],
  [[...arc(0.5, 0.27, 0.36, 0.27, 180, 400), [0.5, 0.68]], [[0.5, 1], [0.5, 1.01]]],
];
export const loadKit = () => Promise.resolve({} as Kit);
type G = CanvasRenderingContext2D;
type R = () => number;

// ---------------- painted textures ----------------
const blotches = (g: G, r: R, W: number, H: number, n: number, cols: string[], lo: number, hi: number) => {
  for (let i = 0; i < n; i++) {
    const x = r() * W, y = r() * H, q = lo + r() * (hi - lo), gr = g.createRadialGradient(x, y, 0, x, y, q);
    gr.addColorStop(0, cols[Math.floor(r() * cols.length)]); gr.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = gr; g.fillRect(x - q, y - q, 2 * q, 2 * q);
  }
};
const strokes = (g: G, r: R, W: number, H: number, n: number, col: string, lo: number, hi: number, vert = false) => {
  g.strokeStyle = col; g.lineCap = "round";
  for (let i = 0; i < n; i++) { const x = r() * W, y = r() * H, l = lo + r() * (hi - lo); g.lineWidth = 1 + r() * 3; g.beginPath(); g.moveTo(x, y); if (vert) g.lineTo(x + (r() - 0.5) * 8, y + l); else g.quadraticCurveTo(x + l / 2, y + (r() - 0.5) * 12, x + l, y + (r() - 0.5) * 8); g.stroke(); }
};
const cardTex = () => ctex("kraft", 1024, 1024, (g, r) => { // corrugated cardboard, brushed
  g.fillStyle = "#cfab80"; g.fillRect(0, 0, 1024, 1024);
  for (let x = 0; x < 1024; x += 32) { g.fillStyle = "rgba(120,80,45,0.17)"; g.fillRect(x + (r() - 0.5) * 3, 0, 9, 1024); g.fillStyle = "rgba(255,236,204,0.18)"; g.fillRect(x + 14, 0, 7, 1024); }
  blotches(g, r, 1024, 1024, 60, ["rgba(255,240,214,0.12)", "rgba(110,72,44,0.10)"], 40, 170);
  strokes(g, r, 1024, 1024, 130, "rgba(105,70,42,0.13)", 20, 90, true);
});
const cheeseTex = () => ctex("cheese", 1024, 1024, (g, r) => {
  g.fillStyle = "#e6bf6a"; g.fillRect(0, 0, 1024, 1024);
  blotches(g, r, 1024, 1024, 70, ["rgba(248,226,160,0.55)", "rgba(214,146,66,0.32)", "rgba(200,104,58,0.24)"], 30, 120);
  strokes(g, r, 1024, 1024, 90, "rgba(255,240,196,0.35)", 20, 70);
  blotches(g, r, 1024, 1024, 26, ["rgba(166,92,40,0.42)"], 10, 34);
});
const crustTex = () => ctex("crust", 512, 256, (g, r) => { g.fillStyle = "#c58d54"; g.fillRect(0, 0, 512, 256); blotches(g, r, 512, 256, 46, ["rgba(236,190,122,0.5)", "rgba(120,66,34,0.35)"], 16, 60); });
const peppTex = () => ctex("pepp", 256, 256, (g, r) => { g.fillStyle = "#b8493c"; g.fillRect(0, 0, 256, 256); blotches(g, r, 256, 256, 24, ["rgba(226,120,90,0.45)", "rgba(110,34,34,0.4)"], 10, 40); });
const checkTex = (key: string, c: string) => ctex("check" + key, 512, 512, (g, r) => {
  g.fillStyle = "#efe6d4"; g.fillRect(0, 0, 512, 512); g.globalAlpha = 0.55; g.fillStyle = c;
  for (let i = 0; i < 4; i++) { g.fillRect(i * 128, 0, 64, 512); g.fillRect(0, i * 128, 512, 64); }
  g.globalAlpha = 1; strokes(g, r, 512, 512, 90, "rgba(90,70,70,0.10)", 20, 80);
});
const winGlow = () => ctex("winGlow", 128, 192, (g) => {
  const gr = g.createLinearGradient(0, 0, 0, 192); gr.addColorStop(0, "#ffd894"); gr.addColorStop(1, "#ff9f52"); g.fillStyle = gr; g.fillRect(0, 0, 128, 192);
  g.fillStyle = "#7a4a36"; g.fillRect(61, 0, 6, 192); g.fillRect(0, 82, 128, 6);
});
const towerTex = (key: string, wall: string, win: string) => ctex("tower" + key, 512, 1024, (g, r) => {
  g.fillStyle = wall; g.fillRect(0, 0, 512, 1024); blotches(g, r, 512, 1024, 40, ["rgba(255,255,255,0.10)", "rgba(60,50,60,0.10)"], 40, 160);
  for (let y = 24; y < 1010; y += 50) for (let x = 22; x < 490; x += 48) { g.fillStyle = r() < 0.2 ? "#c9d8e6" : win; g.fillRect(x, y, 26, 34); g.fillStyle = "rgba(255,255,255,0.35)"; g.fillRect(x, y + 34, 26, 4); }
});
const stainTex = (key: string, cols: string[]) => ctex("stain" + key, 512, 512, (g, r) => { g.fillStyle = cols[0]; g.fillRect(0, 0, 512, 512); blotches(g, r, 512, 512, 40, cols.slice(1), 30, 130); strokes(g, r, 512, 512, 60, "rgba(60,40,50,0.10)", 20, 80); });

const panelTex = (key: string, c: string, dark: string, light: string) => ctex("panel" + key, 512, 512, (g, r) => { // painted wall panelling
  g.fillStyle = c; g.fillRect(0, 0, 512, 512); blotches(g, r, 512, 512, 30, ["rgba(255,250,235,0.14)", "rgba(70,40,50,0.08)"], 40, 150);
  for (const [x, y, w, h] of [[28, 28, 456, 456]]) { g.strokeStyle = dark; g.lineWidth = 9; g.strokeRect(x, y, w, h); g.strokeStyle = light; g.lineWidth = 5; g.strokeRect(x + 9, y + 9, w - 18, h - 18); }
  strokes(g, r, 512, 512, 60, "rgba(70,40,50,0.09)", 20, 90, true);
});
const tileTex = (key: string, a: string, c: string) => ctex("tile" + key, 512, 512, (g, r) => { // checkerboard marble
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { g.fillStyle = (i + j) % 2 ? a : c; g.fillRect(i * 128, j * 128, 128, 128); }
  blotches(g, r, 512, 512, 40, ["rgba(255,255,255,0.14)", "rgba(70,40,60,0.10)"], 20, 90); strokes(g, r, 512, 512, 40, "rgba(255,255,255,0.22)", 20, 90);
  g.strokeStyle = "rgba(70,45,60,0.35)"; g.lineWidth = 3; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 512); g.moveTo(0, i * 128); g.lineTo(512, i * 128); g.stroke(); }
});
const planTex = () => ctex("plan", 512, 704, (g) => {
  g.fillStyle = "#5f97cf"; g.fillRect(0, 0, 512, 704); g.strokeStyle = "rgba(255,255,255,0.3)"; g.lineWidth = 2; for (let i = 0; i < 16; i++) { g.beginPath(); g.moveTo(0, i * 44); g.lineTo(512, i * 44); g.moveTo(i * 44, 0); g.lineTo(i * 44, 704); g.stroke(); }
  g.strokeStyle = "#f6fbff"; g.lineWidth = 8; g.strokeRect(150, 60, 212, 300); g.beginPath(); g.moveTo(256, 60); g.lineTo(256, 360); g.stroke(); g.beginPath(); g.arc(256, 500, 96, 0, 7); g.stroke(); g.beginPath(); g.arc(256, 500, 26, 0, 7); g.stroke(); for (let i = 0; i < 6; i++) { g.beginPath(); g.moveTo(256, 500); g.lineTo(256 + 96 * Math.cos(i * 1.047), 500 + 96 * Math.sin(i * 1.047)); g.stroke(); }
});
const PAL: [string, string, string][] = [["a", "#c08a6c", "#6d7a96"], ["b", "#d8c3a0", "#74839c"], ["c", "#a9a6a4", "#66748f"], ["d", "#b9745e", "#6d7a96"], ["e", "#cfae88", "#74839c"]];

const brickTex = (c = "#b98a72", d = "#8a6a62") => ctex("brickT" + c, 512, 512, (g, r) => { // painted brick courses
  g.fillStyle = d; g.fillRect(0, 0, 512, 512); for (let y = 0; y < 8; y++) for (let x = -1; x < 4; x++) { const o = (y % 2) * 64, v = r(); g.fillStyle = c; g.fillRect(x * 128 + o + 5, y * 64 + 5, 118, 54); g.fillStyle = v < 0.4 ? "rgba(255,240,230,0.13)" : v < 0.7 ? "rgba(50,30,70,0.12)" : "rgba(0,0,0,0)"; g.fillRect(x * 128 + o + 5, y * 64 + 5, 118, 54); }
  blotches(g, r, 512, 512, 20, ["rgba(255,250,240,0.10)", "rgba(50,30,70,0.10)"], 40, 130);
});

// ---------------- small builders ----------------
const M4 = (x: number, y: number, z: number, ry = 0, s = 1) => new THREE.Matrix4().compose(V(x, y, z), new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), ry), V(s, s, s));
const box = (b: Batch, mat: THREE.Material, x0: number, y0: number, z0: number, x1: number, y1: number, z1: number, tile = 0) => b.add(boxGeo(V(x0, y0, z0), V(x1, y1, z1), tile, true), mat);
const cyl = (b: Batch, mat: THREE.Material, x: number, y: number, z: number, r: number, h: number, seg0 = 18, r2 = r) => b.add(new THREE.CylinderGeometry(r2, r, h, seg0).translate(0, h / 2, 0), mat, M4(x, y, z));
const ground = (b: Batch, mat: THREE.Material, x0: number, x1: number, z0: number, z1: number, tile: number, y = 0) =>
  b.add(quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), (x1 - x0) / tile, (z1 - z0) / tile), mat);
const rod = (a: THREE.Vector3, c: THREE.Vector3, r: number, r2 = r) => {
  const g = new THREE.CylinderGeometry(r2, r, a.distanceTo(c), 8);
  return g.applyMatrix4(new THREE.Matrix4().compose(a.clone().add(c).multiplyScalar(0.5), new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), c.clone().sub(a).normalize()), V(1, 1, 1)));
};
const col = (key: string, c: string) => lam(key, () => ({ color: c }));
const glow = (r: number, g: number, b: number) => new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b) });
const kraft = () => lam("kraftM", () => ({ map: cardTex(), side: THREE.DoubleSide }));
const wood = () => lam("woodM", () => ({ map: rep(beamHD(), 1, 1), color: "#b98f6c" }));
const gold = () => col("goldM", "#dcae52");
export const white = () => col("miniWhite", "#efeae0");
const grp = (parent: THREE.Object3D, fn: (b: Batch) => void) => { const g = new THREE.Group(), b = new Batch(); fn(b); b.build(g); parent.add(g); return g; };
const pot = (b: Batch, x: number, z: number, s: number, fl: string, y = 0) => {
  b.add(new THREE.CylinderGeometry(0.26, 0.18, 0.36, 20).translate(0, 0.18, 0), col("terra", "#b9765a"), M4(x, y, z, 0, s)); b.add(new THREE.CylinderGeometry(0.29, 0.29, 0.08, 20).translate(0, 0.38, 0), col("terra", "#b9765a"), M4(x, y, z, 0, s));
  prop(b, {} as Kit, "plant_bush", x, y + 0.36 * s, z, 0.5 * s);
  for (let i = 0; i < 7; i++) { const a = i * 0.9, d = 0.22 + 0.05 * (i % 2); b.add(new THREE.SphereGeometry(0.055, 10, 8).translate(Math.cos(a) * d, 0.62 + 0.13 * ((i * 7) % 3), Math.sin(a) * d), col("fl" + fl, fl), M4(x, y, z, 0, s)); }
};
const lampPost = (b: Batch, G0: THREE.Group, x: number, z: number, h: number, lit: boolean) => {
  const m = col("iron", "#4d4f5c");
  cyl(b, m, x, 0, z, 0.13, 0.3, 14, 0.08); cyl(b, m, x, 0.3, z, 0.05, h - 0.3, 12, 0.04); b.add(new THREE.ConeGeometry(0.26, 0.2, 8).translate(0, h + 0.46, 0), m, M4(x, 0, z)); cyl(b, m, x, h, z, 0.15, 0.06, 8);
  const g = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.12, 0.32, 8), lit ? glow(2.6, 1.75, 0.85) : new THREE.MeshBasicMaterial({ color: "#e8dcc0" }));
  g.position.set(x, h + 0.21, z); G0.add(g);
};
/** string of bulbs hanging between two points */
const bulbs = (b: Batch, G0: THREE.Group, a: THREE.Vector3, c: THREE.Vector3, n: number, sag: number, cols: [number, number, number][]) => {
  let prev = a.clone(); const g = new THREE.SphereGeometry(0.075, 12, 10);
  for (let i = 1; i <= n; i++) {
    const t = i / n, p = a.clone().lerp(c, t); p.y -= sag * 4 * t * (1 - t);
    b.add(rod(prev, p, 0.012), col("wire", "#3e3a4a")); prev = p;
    if (i < n) { const m = new THREE.Mesh(g, glow(...cols[i % cols.length])); m.position.copy(p).add(V(0, -0.1, 0)); m.layers.set(NOINK); G0.add(m); }
  }
};
const WARMB: [number, number, number][] = [[2.8, 1.7, 0.7], [2.6, 1.45, 0.55]];

export class World {
  root = new THREE.Group();
  /** the shot being posed (places are used by more than one shot) */
  private shot = 1;
  private pool = new Pool();
  private actors: Actor[] = [];
  private fxs: Fx[] = [];
  private sets = Object.fromEntries((["desk", "shop", "wire", "street"] as SetName[]).map((k) => [k, new THREE.Group()])) as Record<SetName, THREE.Group>;
  private built = new Set<SetName>();
  private pose: Partial<Record<SetName, (f: number, t: number) => void>> = {};
  private lamps: Partial<Record<SetName, [number, number, number, number][]>> = {};
  private lampCol: Partial<Record<SetName, V3>> = {};
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private stars: THREE.Group;
  private fog = new THREE.Fog("#bccbec", 25, 300);
  private sunDisc: THREE.Sprite;
  private sunCache = new Map<number, THREE.Vector3>();
  private clouds: THREE.Mesh[] = []; private cloudMaps: Record<"day" | "golden" | "night", THREE.Texture[]>;
  private frustum = new THREE.Frustum(); private m4 = new THREE.Matrix4(); private v = new THREE.Vector3(); private sph = new THREE.Sphere();

  constructor(_kit: Kit) {
    const R = this.root;
    for (const g of Object.values(this.sets)) R.add(g);
    // ---- sky + light (as the bridge short: 5 stops by elevation, tone-map-inverted) ----
    this.skyMat = new THREE.ShaderMaterial({
      uniforms: { c0: { value: new THREE.Color() }, c1: { value: new THREE.Color() }, c2: { value: new THREE.Color() },
        c3: { value: new THREE.Color() }, c4: { value: new THREE.Color() }, e: { value: new THREE.Vector4() } },
      vertexShader: "varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
      fragmentShader: `uniform vec3 c0, c1, c2, c3, c4; uniform vec4 e; varying vec3 vP;
        void main(){ float el = asin(clamp(normalize(vP).y, -1.0, 1.0));
          vec3 c = mix(c0, c1, smoothstep(0.0, e.x, el)); c = mix(c, c2, smoothstep(e.x, e.y, el));
          c = mix(c, c3, smoothstep(e.y, e.z, el)); c = mix(c, c4, smoothstep(e.z, e.w, el));
          gl_FragColor = vec4(c, 1.0); }`,
      side: THREE.BackSide, depthWrite: false, fog: false,
    });
    this.sky = new THREE.Mesh(new THREE.SphereGeometry(1100, 48, 24), this.skyMat);
    this.sky.renderOrder = -1; this.sky.frustumCulled = false; this.sky.layers.set(NOINK);
    R.add(this.sky);
    const disc = ctex("sunDisc", 128, 128, (g) => { const gr = g.createRadialGradient(64, 64, 50, 64, 64, 64); gr.addColorStop(0, "#fff"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); });
    this.sunDisc = new THREE.Sprite(new THREE.SpriteMaterial({ map: disc, color: new THREE.Color(6.0, 4.4, 2.4), fog: false, depthWrite: false }));
    this.sunDisc.frustumCulled = false; this.sunDisc.layers.set(NOINK); R.add(this.sunDisc);
    this.hemi = new THREE.HemisphereLight("#cfe6ff", "#6c5c8c", 1.1);
    this.sun = new THREE.DirectionalLight("#fff0d6", 2.6);
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(2048, 2048);
    R.add(this.hemi, this.sun, this.sun.target);
    this.cloudMaps = { day: [0, 1, 2, 3].map((k) => cloudHD(k, LOOK.day.cloud)), golden: [0, 1, 2, 3].map((k) => cloudHD(k, LOOK.golden.cloud)), night: [0, 1, 2, 3].map((k) => cloudHD(k, LOOK.night.cloud)) };
    for (let i = 0; i < 9; i++) {
      const a = (i / 9) * Math.PI * 2 + 0.3, d = 620 + (i % 3) * 60;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: this.cloudMaps.day[i % 4], color: new THREE.Color(1.1, 1.1, 1.1), transparent: true, depthWrite: false, fog: false }));
      const w = 130 + (i % 4) * 30;
      m.position.set(Math.cos(a) * d, 110 + (i % 4) * 34, Math.sin(a) * d - 200); m.scale.set(w, w / 2, 1);
      m.layers.set(NOINK); this.clouds.push(m); R.add(m);
    }
    // stars + moon (night only)
    this.stars = new THREE.Group(); const q = rng(11), sg = new THREE.CircleGeometry(1, 6);
    for (let i = 0; i < 130; i++) {
      const a = q() * 6.283, e = 0.12 + q() * 1.1, m = new THREE.Mesh(sg, new THREE.MeshBasicMaterial({ color: new THREE.Color(0.95, 0.92, 1.1), fog: false, depthWrite: false }));
      m.position.set(Math.cos(a) * Math.cos(e) * 950, Math.sin(e) * 950, Math.sin(a) * Math.cos(e) * 950); m.scale.setScalar(1.1 + 1.6 * q()); m.lookAt(0, 0, 0); m.layers.set(NOINK); this.stars.add(m);
    }
    const moon = new THREE.Mesh(new THREE.CircleGeometry(34, 40), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.5, 1.42, 1.25), fog: false, depthWrite: false }));
    moon.position.set(-190, 420, -820); moon.lookAt(0, 0, 0); moon.layers.set(NOINK); this.stars.add(moon); R.add(this.stars);
  }
  private ensure(s: SetName) {
    if (this.built.has(s)) return;
    this.built.add(s);
    ({ desk: () => this.buildDesk(), shop: () => this.buildShop(), wire: () => this.buildWire(), street: () => this.buildStreet() })[s]();
  }

  /** wall in the z = z0 plane with rectangular openings [x0, y0, x1, y1] (full grid, no T-junctions) */
  private holed(b: Batch, m: THREE.Material, x0: number, x1: number, h: number, z0: number, holes: number[][], tile = 3) {
    const U = (l: number[]) => [...new Set(l.map((v) => Math.round(v * 1e4) / 1e4))].sort((p, q) => p - q), xs = U([x0, x1, ...holes.flatMap((q) => [q[0], q[2]])]), ys = U([0, h, ...holes.flatMap((q) => [q[1], q[3]])]);
    for (let i = 0; i + 1 < xs.length; i++) for (let j = 0; j + 1 < ys.length; j++) {
      const a = xs[i], c = xs[i + 1], y0 = ys[j], y1 = ys[j + 1], mx = (a + c) / 2, my = (y0 + y1) / 2; if (holes.some((q) => mx > q[0] && mx < q[2] && my > q[1] && my < q[3])) continue;
      b.add(quad(V(a, y0, z0), V(c, y0, z0), V(c, y1, z0), V(a, y1, z0), c / tile, y1 / tile, a / tile, y0 / tile), m);
    }
  }
  private frame(b: Batch, m: THREE.Material, x0: number, y0: number, x1: number, y1: number, z: number, t = 0.09, d = 0.07) {
    box(b, m, x0 - t, y0 - t, z, x1 + t, y0, z + d); box(b, m, x0 - t, y1, z, x1 + t, y1 + t, z + d); box(b, m, x0 - t, y0, z, x0, y1, z + d); box(b, m, x1, y0, z, x1 + t, y1, z + d);
  }

  // ---------------- letters, keys, keyboards, typewriters ----------------
  private label(l: number, ink = "#3a3350", g = false) { // a letter drawn with round strokes (the same on every machine)
    const k = "ltr" + l + ink; return (this.lmat[k] ??= new THREE.MeshBasicMaterial({ map: ctex(k, 128, 128, (c) => { c.clearRect(0, 0, 128, 128); c.strokeStyle = ink; c.lineWidth = 17; c.lineCap = c.lineJoin = "round"; for (const st of GLYPH[l]) { c.beginPath(); st.forEach(([x, y], i) => (i ? c.lineTo(28 + x * 72, 22 + y * 84) : c.moveTo(28 + x * 72, 22 + y * 84))); c.stroke(); } }), transparent: true, depthWrite: false, color: g ? new THREE.Color(1, 1, 1) : new THREE.Color(0.8, 0.8, 0.8) }));
  }
  private lmat: Record<string, THREE.MeshBasicMaterial> = {};
  private letterPlane(l: number, s: number, ink?: string) { const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s), this.label(l, ink)); m.layers.set(NOINK); m.renderOrder = 2; return m; }
  /** the big modern keyboard: returns pose(stage list, hits, frame, five) */
  private keyboard(G0: THREE.Object3D) {
    const B0 = new THREE.Group(); B0.position.set(0, DTOP + 0.05, 0.5); B0.rotation.x = -(Math.PI / 2 - DT); G0.add(B0); // local x right, y up the slope, z off the board
    grp(B0, (b) => { b.add(boxGeo(V(-0.9, -0.02, -0.1), V(0.9, 0.62, -0.01), 0, true), col("kbA", "#3f7fc4")); b.add(boxGeo(V(-0.86, 0.02, -0.012), V(0.86, 0.58, 0.004), 0, true), col("kbB", "#2d5a94")); });
    const caps = [col("cap0", "#fbf6ea"), col("cap1", "#ffd667"), col("cap2", "#f48a7c")], W = DP * 0.44;
    const ks = Array.from({ length: 26 }, (_, l) => { const g = grp(B0, (b) => { const t = new THREE.CylinderGeometry(W * 0.8 * Math.SQRT2, W * Math.SQRT2, 0.062, 4, 1).rotateY(Math.PI / 4).rotateX(Math.PI / 2).translate(0, 0, 0.031).toNonIndexed(); t.computeVertexNormals(); b.add(t, caps["AEIOU".includes(ABC[l]) ? 1 : 0]); }); const p = this.letterPlane(l, 0.098); p.position.z = 0.064; g.add(p); return g; });
    return (f: number, five: boolean) => ks.forEach((g, l) => { const [u, v, h] = deskKey(l, f, five); g.position.set(u, v + 0.3, 0.006 + h - (five ? 0.03 * hitK(DHITS, l, f) : 0)); g.rotation.z = h * 1.2 * (l % 2 ? 1 : -1); });
  }
  /** the old typewriter; id picks its layouts, hits and moving type bars */
  private machine(G0: THREE.Object3D, M: Mach, id: number, c1: string, st: Stage_[], hits: Hit[], own = 0) {
    const G = new THREE.Group(); G.position.set(M.x, M.y, M.z); G.scale.setScalar(M.s); G0.add(G); const body = col("twB" + c1, c1), dark = col("twD", "#3a4058"), st1 = col("twS", "#c9d0de"), brass = col("goldM", "#dcae52");
    grp(G, (b) => {
      b.add(boxGeo(V(-0.52, 0, -0.34), V(0.52, 0.2, 0.2), 0, true), body); // base with a sloping front
      { const sh = new THREE.Shape([[0.18, 0], [0.62, 0], [0.62, 0.05], [0.18, 0.2]].map(([z, y]) => new THREE.Vector2(z, y))); b.add(new THREE.ExtrudeGeometry(sh, { depth: 1.04, bevelEnabled: false }).rotateY(-Math.PI / 2).translate(0.52, 0, 0), body); }
      b.add(boxGeo(V(-0.44, 0.2, -0.16), V(0.44, 0.58, -0.1), 0, true), dark); for (const s of [-1, 1]) b.add(boxGeo(V(s * 0.47 - 0.045, 0.2, -0.2), V(s * 0.47 + 0.045, 0.66, 0.08), 0, true), body);
      b.add(new THREE.TorusGeometry(AL + 0.012, 0.022, 10, 48, 2.7).rotateZ(-Math.PI / 2 - 1.35).translate(ST[0], ST[1], ST[2] - 0.02), brass); // segment that holds the bars
      b.add(new THREE.CylinderGeometry(0.062, 0.062, 0.98, 28).rotateZ(Math.PI / 2).translate(0, 0.665, -0.075), dark); for (const s of [-1, 1]) b.add(new THREE.CylinderGeometry(0.08, 0.08, 0.06, 28).rotateZ(Math.PI / 2).translate(s * 0.56, 0.665, -0.075), brass);
      for (const s of [-1, 1]) b.add(new THREE.CylinderGeometry(0.045, 0.045, 0.02, 20).rotateX(Math.PI / 2).translate(s * 0.47, 0.36, 0.09), brass);
    });
    const paper = grp(G, (b) => { b.add(boxGeo(V(-0.27, -0.1, -0.006), V(0.27, own ? 0.14 : 0.27, 0), 0, true), col("papr", "#fbf4e2")); }); const rows = Array.from({ length: 5 }, (_, r) => { const g = new THREE.Group(); for (let i = 0; i < 9; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.036, 0.013), col("inkL", "#4b4560")); m.position.set(-0.2 + i * 0.05, 0, 0.003); m.layers.set(NOINK); g.add(m); } G.add(g); return g; });
    const ks = Array.from({ length: 26 }, (_, l) => { const g = grp(G, (b) => { b.add(new THREE.CylinderGeometry(0.037, 0.037, 0.018, 24), brass); b.add(new THREE.CylinderGeometry(0.031, 0.031, 0.021, 24), col("cap0", "#fbf6ea")); b.add(new THREE.CylinderGeometry(0.008, 0.008, 0.1, 8).translate(0, -0.055, 0), dark); }); g.rotation.x = 0.42; const p = this.letterPlane(l, 0.05); p.rotation.x = -Math.PI / 2; p.position.y = 0.0125; g.add(p); return g; });
    const bars = Array.from({ length: NARM }, (_, i) => { const t = armTh(i), P = new THREE.Group(); P.position.set(ST[0] + AL * Math.sin(t), ST[1] - AL * Math.cos(t), ST[2]); P.rotation.z = t; const A = grp(P, (b) => { b.add(boxGeo(V(-0.0062, 0, -0.006), V(0.0062, AL - 0.03, 0.006), 0, true), st1); b.add(boxGeo(V(-0.013, AL - 0.045, -0.012), V(0.013, AL - 0.003, 0.012), 0, true), st1); }); G.add(P); return A; });
    return (f: number) => {
      ks.forEach((g, l) => { const [c, r, h] = keyAt(st, l, f); g.position.set(...twKey(c, r, h)); g.position.y -= 0.02 * hitK(hits, l, f); });
      bars.forEach((a, i) => { const k = own ? hitK(hits, i, f) : barK(id, i, f); a.rotation.x = 1.72 * (1 - k); });
      const n = hits.filter((h) => h.f <= f).length, up = Math.min(5, n / 9); paper.position.set(0, 0.7 + 0.022 * up, -0.012); rows.forEach((g, r) => { g.position.set(0, 0.7 + 0.03 * (up - r), -0.011); g.children.forEach((m, i) => { m.visible = r * 9 + i < n; }); });
    };
  }
  private pavement(b: Batch, X: number, x0: number, x1: number, z0: number, z1: number) { const m = lam("pave", () => ({ map: stoneHD("pave", ["#e2d6c4", "#d6c8b6", "#eadfce", "#ccbda8"]) })), k = col("kerb", "#cfc3b2"); ground(b, m, X + x0, X + x1, z0, z1 - 0.18, 2.4, 0.13); box(b, k, X + x0, 0, z1 - 0.18, X + x1, 0.14, z1); }
  private shop(b: Batch, x: number, z: number, w: number, c: string) {
    const st = lam("awn" + c, () => ({ map: ctex("awn" + c, 256, 128, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#f6efe2" : c; g.fillRect(i * 32, 0, 32, 128); } }), side: THREE.DoubleSide }));
    b.add(quad(V(x - w / 2, 2.45, z + 1.0), V(x + w / 2, 2.45, z + 1.0), V(x + w / 2, 3.05, z + 0.04), V(x - w / 2, 3.05, z + 0.04)), st); b.add(quad(V(x - w / 2, 2.22, z + 1.0), V(x + w / 2, 2.22, z + 1.0), V(x + w / 2, 2.45, z + 1.0), V(x - w / 2, 2.45, z + 1.0)), st);
    const fr = col("shF" + c, c); box(b, fr, x - w / 2 + 0.1, 0.3, z, x + w / 2 - 0.1, 2.45, z + 0.08); box(b, col("shG", "#a9cfe0"), x - w / 2 + 0.25, 0.75, z + 0.08, x + w / 2 - 0.25, 2.25, z + 0.1); box(b, fr, x - 0.04, 0.75, z + 0.1, x + 0.04, 2.25, z + 0.13);
  }
  private bench(b: Batch, X: number, x0: number, x1: number, y: number, z0 = -0.46, z1 = 0.42) {
    const m = wood(), d = lam("woodD", () => ({ map: rep(beamHD(), 1, 1), color: "#8f6a52" })); box(b, m, X + x0, y - 0.07, z0, X + x1, y, z1, 1.4); box(b, d, X + x0 + 0.06, 0, z0 + 0.06, X + x1 - 0.06, y - 0.07, z1 - 0.07, 1.4); for (let x = x0 + 0.06; x < x1 - 0.1; x += 0.55) box(b, m, X + x, 0, z1 - 0.07, X + x + 0.07, y - 0.07, z1 - 0.04, 1.4);
  }
  private room(b: Batch, X: number, wall: THREE.Material, zb: number, H: number, tile = 2) {
    b.add(quad(V(X - 8, 0, zb), V(X + 8, 0, zb), V(X + 8, H, zb), V(X - 8, H, zb), 16 / tile, H / tile), wall); ground(b, lam("plankF", () => ({ map: rep(planksHD(), 1, 1), color: "#c9a07c" })), X - 8, X + 8, zb, 9, 3); const m = wood(); for (const x of [-5.4, -2.35, 1.9, 5.0]) box(b, m, X + x - 0.13, 0, zb, X + x + 0.13, H, zb + 0.16, 1.4); box(b, m, X - 8, H - 0.3, zb, X + 8, H, zb + 0.2, 1.4);
  }
  private barrel(b: Batch, x: number, z: number, s = 1, y = 0) { const m = lam("barW", () => ({ map: rep(beamHD(), 1, 1), color: "#a9744e" })); b.add(new THREE.LatheGeometry([[0, 0], [0.27, 0], [0.33, 0.2], [0.35, 0.4], [0.33, 0.6], [0.27, 0.8], [0.24, 0.8], [0.24, 0.76], [0, 0.76]].map(([r, h]) => new THREE.Vector2(r * s, h * s)), 28).translate(x, y, z), m); for (const h of [0.14, 0.66]) b.add(new THREE.TorusGeometry(0.325 * s, 0.018 * s, 8, 32).rotateX(Math.PI / 2).translate(x, y + h * s, z), col("iron", "#4d4f5c")); }
  private candle(b: Batch, G0: THREE.Object3D, x: number, y: number, z: number) { cyl(b, col("goldM", "#dcae52"), x, y, z, 0.09, 0.025, 20); cyl(b, col("wax", "#f3e6c8"), x, y + 0.025, z, 0.035, 0.2, 16); const m = new THREE.Mesh(new THREE.SphereGeometry(0.035, 14, 12).scale(0.8, 1.7, 0.8), glow(3.0, 1.8, 0.7)); m.position.set(x, y + 0.28, z); G0.add(m); return m; }


  private shelf(b: Batch, x: number, y: number, z: number, w: number, seed: number) { const r = rng(seed), cs = ["#d2574c", "#3f8f86", "#e0a83c", "#5f7fc4", "#8f6ac0", "#f0e2c8"]; box(b, wood(), x, y, z, x + w, y + 0.05, z + 0.26, 1.4); let u = x + 0.05; while (u < x + w - 0.12) { const d = 0.05 + r() * 0.05, h = 0.22 + r() * 0.14, c = cs[Math.floor(r() * 6)]; box(b, col("bk" + c, c), u, y + 0.05, z + 0.03, u + d, y + 0.05 + h, z + 0.22); u += d + 0.012; } }

  /** today: a bright desk, the giant keyboard, a monitor */
  private buildDesk() {
    const G0 = this.sets.desk, b = new Batch(), zb = -2.3; b.add(quad(V(-7, 0, zb), V(7, 0, zb), V(7, 4.2, zb), V(-7, 4.2, zb), 1, 1), col("dkW", "#e9b96c")); ground(b, lam("plankF", () => ({ map: rep(planksHD(), 1, 1), color: "#c9a07c" })), -7, 7, zb, 9, 3); box(b, col("dkS", "#fbf0dc"), -7, 0, zb, 7, 0.22, zb + 0.06);
    this.bench(b, 0, -1.55, 1.55, DTOP, -0.4, 0.66);
    { const w = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 1.45), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.5, 0.75, 1.0) })); w.position.set(-0.95, 2.3, zb + 0.02); G0.add(w); this.frame(b, col("dkS", "#fbf0dc"), -1.6, 1.575, -0.3, 3.025, zb, 0.09, 0.1); box(b, col("dkS", "#fbf0dc"), -0.97, 1.575, zb, -0.93, 3.025, zb + 0.06); box(b, col("dkS", "#fbf0dc"), -1.6, 2.28, zb, -0.3, 2.32, zb + 0.06); box(b, col("dkS", "#fbf0dc"), -1.75, 1.5, zb, -0.15, 1.575, zb + 0.2); const cl = new THREE.MeshBasicMaterial({ color: new THREE.Color(0.95, 0.97, 1.0) }); for (const [x, y, s] of [[-1.25, 2.55, 0.15], [-1.08, 2.6, 0.19], [-0.68, 2.05, 0.16], [-0.52, 2.0, 0.12]]) { const m = new THREE.Mesh(new THREE.CircleGeometry(s, 28), cl); m.position.set(x, y, zb + 0.025); m.layers.set(NOINK); G0.add(m); } }
    this.shelf(b, 0.25, 2.55, zb, 1.5, 3); this.shelf(b, 0.25, 3.05, zb, 1.5, 8);
    pot(b, -1.3, -1.7, 1.3, "#e8798c"); pot(b, 1.75, -1.6, 1.4, "#f5c22e");
    // monitor
    const mx = 0.44, my = 1.62, mz = -0.62; box(b, col("monF", "#3a4058"), mx - 0.49, my - 0.3, mz - 0.07, mx + 0.49, my + 0.3, mz); box(b, col("monF", "#3a4058"), mx - 0.06, DTOP, mz - 0.1, mx + 0.06, my - 0.28, mz - 0.04); box(b, col("monF", "#3a4058"), mx - 0.22, DTOP, mz - 0.2, mx + 0.22, DTOP + 0.03, mz + 0.05); box(b, col("mug", "#d2574c"), 1.2, DTOP, -0.05, 1.36, DTOP + 0.18, 0.11); b.build(G0);
    const scr = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.52), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.86, 0.95, 1.0) })); scr.position.set(mx, my, mz + 0.004); G0.add(scr);
    const word = "TYPEWRITER".split("").map((c, i) => { const m = this.letterPlane(ABC.indexOf(c), 0.115, "#2d5a94"); m.position.set(mx + (i - 4.5) * 0.083, my, mz + 0.012); G0.add(m); return m; }), ask = this.letterPlane(26, 0.34, "#e2574c"); ask.position.set(mx, my, mz + 0.012); G0.add(ask);
    const dots = Array.from({ length: 16 }, (_, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.036, 0.03), new THREE.MeshBasicMaterial({ color: new THREE.Color("#5f7fc4") })); m.position.set(mx - 0.34 + (i % 8) * 0.095, my + 0.08 - Math.floor(i / 8) * 0.13, mz + 0.012); m.layers.set(NOINK); G0.add(m); return m; }), cur = new THREE.Mesh(new THREE.PlaneGeometry(0.014, 0.1), new THREE.MeshBasicMaterial({ color: new THREE.Color("#2d5a94") })); cur.layers.set(NOINK); G0.add(cur);
    const kb = this.keyboard(G0);
    // phone
    const ph = grp(G0, (q) => { q.add(boxGeo(V(-0.11, -0.2, -0.02), V(0.11, 0.2, 0), 0, true), col("phB", "#3a4058")); }); { const s = new THREE.Mesh(new THREE.PlaneGeometry(0.195, 0.37), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.93, 0.97, 1.0) })); s.position.z = 0.003; ph.add(s); const k = (x: number, y: number, w: number, h: number, c: string) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c) })); m.position.set(x, y, 0.006); m.layers.set(NOINK); ph.add(m); return m; }; k(0, -0.105, 0.195, 0.15, "#b9c6dd"); k(-0.03, 0.12, 0.115, 0.055, "#7fb45f"); k(0.03, 0.045, 0.115, 0.055, "#5f9be0"); for (let l = 0; l < 26; l++) { const [c, r] = slotRC(L_QWE[l]), x = c * 0.0188, y = -0.06 - r * 0.045; k(x, y, 0.0165, 0.036, "#ffffff"); const p = this.letterPlane(l, 0.02); p.position.set(x, y, 0.009); ph.add(p); } }
    this.pose.desk = (f) => {
      const five = this.shot === 5; kb(f, five); const n = five ? TWHITS.filter((h) => h.f <= f).length : 0, sw = five && f >= TWHITS[0].f - 6; word.forEach((m, i) => { m.visible = five && i < n; const k = pop(f, TWHITS[i].f, 5); m.scale.setScalar(Math.max(0.01, k)); }); ask.visible = !five; ask.rotation.z = 0.1 * Math.sin(f * 0.16);
      const d = five && !sw ? DHITS.filter((h) => h.f <= f).length : 0; dots.forEach((m, i) => { m.visible = i < d; }); cur.visible = five && f % 16 < 10; cur.position.set(sw ? mx + (n - 4.95) * 0.083 : mx - 0.385 + (Math.min(d, 15) % 8) * 0.095 + (d ? 0.0 : 0), sw ? my : my + 0.08 - Math.floor(Math.min(d, 15) / 8) * 0.13, mz + 0.013);
      ph.visible = five && f > C.phone - 11 && f < C.top + 4; ph.position.set(...PHONE(f)); ph.scale.setScalar(1.45); ph.rotation.set(-0.12, 0.05, 0.06 * Math.sin(f * 0.2)); this.lamps.desk = [[0, 2.4, 2, 4]]; this.lampCol.desk = [0.22, 0.2, 0.16];
    };
  }
  /** the inventor's workshop */
  private buildShop() {
    const X = XP, G0 = this.sets.shop, b = new Batch(), zb = -2.3; this.room(b, X, lam("shW2", () => ({ map: panelTex("shW2", "#6fa39a", "#47766f", "#97c4b8") })), zb, 3.7); this.bench(b, X, -1.35, 1.4, TOPS, -0.46, 0.72);
    this.shelf(b, X - 1.7, 2.35, zb, 1.5, 5); this.shelf(b, X + 0.35, 2.55, zb, 1.45, 12);
    { const g = new THREE.Shape(); for (let i = 0; i <= 48; i++) { const a = (i / 48) * 6.2832, r = Math.floor(i / 2) % 2 ? 0.34 : 0.28; (i ? g.lineTo : g.moveTo).call(g, r * Math.cos(a), r * Math.sin(a)); } b.add(new THREE.ExtrudeGeometry(g, { depth: 0.05, bevelEnabled: false }).translate(X + 1.2, 1.95, zb + 0.02), gold()); cyl(b, col("iron", "#4d4f5c"), X + 1.2, 1.95, zb + 0.08, 0.05, 0.05); }
    { const m = lam("plP", () => ({ map: stainTex("plP", ["#f1e4c6", "rgba(255,255,255,0.3)", "rgba(150,110,70,0.12)"]) })); for (const [x, y, w, h] of [[-0.35, 1.72, 0.62, 0.45], [0.32, 1.95, 0.5, 0.6]]) { box(b, m, X + x - w / 2, y - h / 2, zb + 0.01, X + x + w / 2, y + h / 2, zb + 0.025); for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) b.add(new THREE.CylinderGeometry(0.03, 0.03, 0.008, 16).rotateX(Math.PI / 2).translate(X + x - w * 0.34 + c * w * 0.17, y + 0.1 - r * 0.1, zb + 0.03), col("blp", "#5f7fc4")); } }
    this.barrel(b, X - 1.95, -1.5, 1.1); this.barrel(b, X + 2.0, -1.5, 1.1); this.candle(b, G0, X - 1.15, TOPS, 0.15); b.build(G0);
    const m = this.machine(G0, M2, 2, "#c2483f", S2, H2); this.pose.shop = (f) => { m(f); this.lamps.shop = [[X - 0.3, 2.3, 1.8, 4]]; this.lampCol.shop = [0.5, 0.38, 0.26]; };
  }
  /** telegraph office at night */
  private buildWire() {
    const X = XM, G0 = this.sets.wire, b = new Batch(), zb = -2.3; this.room(b, X, lam("wiW", () => ({ map: panelTex("wiW", "#7f86b8", "#565c90", "#a6abd4") })), zb, 3.7); this.bench(b, X, -1.35, 1.4, TOPS, -0.46, 0.72);
    { const w = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 1.3), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.2, 0.28, 0.66) })); w.position.set(X + 0.1, 2.35, zb + 0.02); G0.add(w); const mn = new THREE.Mesh(new THREE.CircleGeometry(0.13, 28), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.5, 1.4, 1.1) })); mn.position.set(X + 0.62, 2.7, zb + 0.03); mn.layers.set(NOINK); G0.add(mn); const po = col("poleN", "#2c2f58"); for (const [x, s] of [[-0.35, 1], [0.35, 0.7]]) { box(b, po, X + x - 0.03 * s, 1.72, zb + 0.03, X + x + 0.03 * s, 1.72 + 0.95 * s, zb + 0.05); box(b, po, X + x - 0.2 * s, 1.72 + 0.78 * s, zb + 0.03, X + x + 0.2 * s, 1.72 + 0.84 * s, zb + 0.05); } b.add(rod(V(X - 0.72, 2.6, zb + 0.04), V(X + 0.9, 2.2, zb + 0.04), 0.008), po); this.frame(b, wood(), X - 0.75, 1.7, X + 0.95, 3.0, zb, 0.1, 0.12); }
    this.shelf(b, X - 1.95, 2.1, zb, 0.95, 21); this.barrel(b, X + 2.0, -1.5, 1.1); this.barrel(b, X - 1.95, -1.5, 1.05); this.candle(b, G0, X + 1.15, TOPS, 0.2);
    // sounder: wooden base, two coils
    const [sx, , sz] = SOUND; box(b, wood(), sx - 0.17, TOPS, sz - 0.12, sx + 0.17, TOPS + 0.05, sz + 0.12, 1.4); for (const s of [-1, 1]) cyl(b, col("coilC", "#c9764a"), sx + 0.07, TOPS + 0.05, sz + s * 0.05, 0.042, 0.11, 20); box(b, gold(), sx - 0.13, TOPS + 0.05, sz - 0.02, sx - 0.09, TOPS + 0.2, sz + 0.02); b.build(G0);
    const lever = grp(G0, (q) => { q.add(boxGeo(V(-0.02, -0.012, -0.022), V(0.25, 0.012, 0.022), 0, true), gold()); q.add(new THREE.CylinderGeometry(0.03, 0.03, 0.02, 18).translate(0.18, -0.02, 0), col("iron", "#4d4f5c")); }); lever.position.set(sx - 0.11, TOPS + 0.2, sz);
    const m = this.machine(G0, M3, 3, "#2f8f7a", S3, H3); this.pose.wire = (f) => { m(f); const on = BEEPS.some((x) => f >= x.f && f < x.f + (x.dash ? 4 : 2)); lever.rotation.z = on ? -0.1 : 0.06; this.lamps.wire = [[X - 0.5, 2.2, 1.0, 3.8], [X + 1.1, 1.4, 0.6, 3.2], [X, 2.4, -1.7, 2.4]]; this.lampCol.wire = [1.35, 0.98, 0.62]; };
  }
  /** a street where everybody types */
  private buildStreet() {
    const X = XL, G0 = this.sets.street, b = new Batch();
    ground(b, lam("plaza", () => ({ map: stoneHD("plaza", ["#cdbfae", "#c2b3a2", "#d8cbb9", "#b8a997"]) })), X - 16, X + 16, -2.6, 9, 3.2); this.pavement(b, X, -16, 16, -4.6, -2.6); ground(b, col("lawn", "#a9c480"), X - 60, X + 60, -60, -4.5, 6, -0.02);
    [[-14.2, 7, 5.6, 6], [-7.0, 6.6, 5.6, 3], [0.0, 6.8, 5.6, 2], [7.0, 6.6, 5.6, 5], [14.2, 7, 5.6, 0]].forEach(([x, w, h, s]) => house(b, X + x, -8.7, 0, w, 8, h, s, 0.1));
    this.shop(b, X - 1.7, -4.68, 1.9, "#3f8f86"); this.shop(b, X + 1.9, -4.68, 1.9, "#d2574c"); this.shop(b, X - 5.3, -4.68, 1.9, "#d2574c"); this.shop(b, X + 5.4, -4.68, 1.9, "#3f8f86");
    for (const [x, c] of [[-0.5, "#e8798c"], [3.5, "#f5c22e"], [-3.75, "#f0a04a"]] as [number, string][]) pot(b, X + x, -3.9, 1.15, c, 0.13); lampPost(b, G0, X - 3.4, -2.95, 3.2, true); lampPost(b, G0, X + 3.7, -2.95, 3.2, true);
    this.bench(b, X, -1.75, 1.75, TOPS, -0.34, 0.5); b.build(G0);
    const cs = ["#c2483f", "#2f8f7a", "#5f6fc4"], ms = M4S.map((M, i) => this.machine(G0, M, 4, cs[i], S4, H4(i), 1));
    const bd = grp(G0, (q) => { q.add(boxGeo(V(-0.42, -0.17, -0.03), V(0.42, 0.17, 0), 0, true), col("bdB", "#8f6ac0")); for (let l = 0; l < 26; l++) { const [c, r] = slotRC(L_NEW[l]); q.add(new THREE.CylinderGeometry(0.033, 0.033, 0.02, 20).rotateX(Math.PI / 2).translate(c * 0.078, 0.095 - r * 0.095, 0.01), col("cap0", "#fbf6ea")); } }); for (let l = 0; l < 26; l++) { const [c, r] = slotRC(L_NEW[l]), p = this.letterPlane(l, 0.05); p.position.set(c * 0.078, 0.095 - r * 0.095, 0.022); bd.add(p); }
    this.pose.street = (f) => { ms.forEach((m) => m(f)); const B1 = BOARD(f); bd.position.set(...B1.p); bd.rotation.set(B1.tilt, -0.05, 0.02 * Math.sin(f * 0.15)); this.lamps.street = [[X - 1.2, 2.4, 1.2, 5], [X + 1.3, 2.4, 1.2, 5], [X + 3.4, 2.6, 0.8, 5], [X + 0.5, 2.6, -3.2, 5]]; this.lampCol.street = [1.0, 0.68, 0.34]; };
  }

  private shotSun(id: number, s: ShotDef, L: LightPreset) {
    let v = this.sunCache.get(id);
    if (v) return v;
    let fx = 0, fz = 0;
    for (let f = s.a; f < s.b; f += 3) { const c = camAt(id, f), x = c.look[0] - c.pos[0], z = c.look[2] - c.pos[2], n = Math.hypot(x, z) || 1; fx += x / n; fz += z / n; }
    const n = Math.hypot(fx, fz) || 1; fx /= n; fz /= n;
    const az = THREE.MathUtils.degToRad(L.az), el = THREE.MathUtils.degToRad(L.el);
    const hx = fx * Math.cos(az) - fz * Math.sin(az), hz = fz * Math.cos(az) + fx * Math.sin(az);
    v = new THREE.Vector3(hx * Math.cos(el), Math.sin(el), hz * Math.cos(el)).normalize();
    this.sunCache.set(id, v);
    return v;
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }

  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    if (id === 6) f = 0; // the loop: frame 0, held
    this.shot = id; const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light];
    for (const [k, g] of Object.entries(this.sets)) g.visible = k === s.set;
    this.ensure(s.set);
    const c = camAt(id, f);
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll);
    cam.fov = c.fov; cam.near = 0.1; cam.far = 1500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    const focus = V(...c.look), dist = cam.position.distanceTo(focus);
    cam.layers.enable(NOINK);
    const lk = s.light === "night" ? "night" : s.light === "day" ? "day" : "golden", warm = s.light === "golden" || s.light === "box";
    const Kl = LOOK[s.light], sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI;
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 5, 8, 45);
    if (warm) Rr = Math.max(Rr, 22);
    this.sun.position.copy(focus).addScaledVector(sunDir, 120); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera;
    sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 10; sc.far = 300; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift);
    TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...Kl.bounce); TONE.uSat.value = Kl.sat;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad;
    CHAR.uCardMul.value.set(...(L.cardMul ?? [1, 1, 1])); CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    const su = this.skyMat.uniforms;
    Kl.sky.c.forEach((h, i) => untone(h, su["c" + i].value));
    const e = Kl.sky.e.map((deg) => THREE.MathUtils.degToRad(deg));
    su.e.value.set(e[1], e[2], e[3], e[4]);
    this.sky.position.copy(cam.position);
    untone(L.fog, this.fog.color); this.fog.near = L.fogNear; this.fog.far = L.fogFar;
    scene.fog = this.fog; scene.background = null; this.stars.visible = s.light === "night"; this.stars.position.copy(cam.position);
    this.sunDisc.visible = warm;
    if (this.sunDisc.visible) { this.sunDisc.position.copy(cam.position).addScaledVector(sunDir, 900); this.sunDisc.scale.setScalar(2 * 900 * Math.tan(THREE.MathUtils.degToRad(1.7))); }
    for (let i = 0; i < this.clouds.length; i++) {
      const m = this.clouds[i], mat = m.material as THREE.MeshBasicMaterial;
      m.position.x = Math.cos((i / 9) * Math.PI * 2 + 0.3) * (620 + (i % 3) * 60) + cam.position.x;
      m.lookAt(cam.position.x, m.position.y, cam.position.z); mat.map = this.cloudMaps[lk][i % 4];
      
    }
    TONE.uLamp.value.forEach((v) => v.set(0, 0, 0, 0));
    this.pose[s.set]?.(f, t);
    TONE.uLampCol.value.set(...(this.lampCol[s.set] ?? [1.5, 0.92, 0.42] as V3));
    (this.lamps[s.set] ?? []).slice(0, 4).forEach(([x, y, z, r], i) => { this.v.set(x, y, z).applyMatrix4(cam.matrixWorldInverse); TONE.uLamp.value[i].set(this.v.x, this.v.y, this.v.z, r); });
    // ---- cast + effects ----
    const right = V(0, 0, 0).setFromMatrixColumn(cam.matrixWorld, 0);
    const st = stage(id, f, { pos: cam.position, right, sun: sunDir });
    this.frustum.setFromProjectionMatrix(this.m4.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
    let ai = 0;
    const used: Actor[] = [];
    for (const p of st.places) {
      const sc2 = p.scale ?? 1;
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y + 1.1 * sc2, p.z), 3.2))) continue;
      const a = this.actor(ai++);
      const [w, h, k] = p.size ?? [300, 500, 0.5];
      a.r = this.pool.req(p.key, w, h, k, p.draw);
      a.mesh.visible = true;
      a.mesh.position.set(p.x, p.y, p.z);
      a.mesh.rotation.set(0, p.yaw ?? Math.atan2(cam.position.x - p.x, cam.position.z - p.z), p.roll ?? 0);
      a.mesh.scale.set((p.mirror ? -sc2 : sc2) * (p.sx ?? 1) * (p.wide ? 2 : 1), sc2 * (p.sy ?? 1), sc2);
      a.mesh.castShadow = L.actorShadow && !p.noShadow;
      used.push(a);
    }
    for (let i = ai; i < this.actors.length; i++) this.actors[i].mesh.visible = false;
    let fi = 0;
    const fused: Fx[] = [];
    for (const p of st.fx) {
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y, p.z), Math.max(p.w, p.h)))) continue;
      const ef = this.fx(fi++);
      ef.r = this.pool.req(p.key, p.cw, p.ch, 1, p.draw);
      ef.use(!!p.soft);
      ef.mesh.visible = true;
      ef.mesh.position.set(p.x, p.y, p.z);
      if (p.flat) ef.mesh.rotation.set(-Math.PI / 2, 0, p.rot ?? 0);
      else { ef.mesh.quaternion.copy(cam.quaternion); ef.mesh.rotateZ(p.rot ?? 0); }
      ef.mesh.scale.set(p.w, p.h, 1);
      fused.push(ef);
    }
    for (let i = fi; i < this.fxs.length; i++) this.fxs[i].mesh.visible = false;
    this.pool.flush();
    for (const a of used) a.bind();
    for (const ef of fused) ef.bind();
    return focus;
  }
}

