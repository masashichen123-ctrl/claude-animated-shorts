// The popcorn world: painted 3D places (built when first needed): cinema, picture palace, street, lobby.
// update(id, f, camera) poses everything for shot `id` at frame f.
import * as THREE from "three";
import { Batch, boxGeo, V, lam, house, prop, quad, Kit } from "./build";
import { rep, ctex, rng, planksHD, beamHD, stoneHD, cobbleHD, grassHD, cloudHD } from "./paint";
import { LIGHTS, LOOK, LightPreset } from "./lights";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Pool, Actor, Fx, stage } from "./cast";
import { FPS, SHOTS, C, camAt, V3, ShotDef, SET_X, SetName, seg, pop, lerp, bucket, BURST, BURST7, hold, bag2, HANG, CTX, CTOP, QX, QZ, cartX, bag5, coin5, FLAG, coin6, bigY, LAND, LC, BM, XP, XS, XL } from "./story";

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
  private sets = Object.fromEntries((["cinema", "palace", "street", "lobby"] as SetName[]).map((k) => [k, new THREE.Group()])) as Record<SetName, THREE.Group>;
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
    ({ cinema: () => this.buildCinema(), palace: () => this.buildPalace(), street: () => this.buildStreet(), lobby: () => this.buildLobby() })[s]();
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

  // ---------------- letters, popcorn, bags, carts, picture-house parts ----------------
  private label(l: number, ink: string) { // a letter drawn with round strokes (the same on every machine)
    const k = "ltr" + l + ink; return (this.lmat[k] ??= new THREE.MeshBasicMaterial({ map: ctex(k, 128, 128, (c) => { c.clearRect(0, 0, 128, 128); c.strokeStyle = ink; c.lineWidth = 19; c.lineCap = c.lineJoin = "round"; for (const st of GLYPH[l]) { c.beginPath(); st.forEach(([x, y], i) => (i ? c.lineTo(28 + x * 72, 22 + y * 84) : c.moveTo(28 + x * 72, 22 + y * 84))); c.stroke(); } }), transparent: true, depthWrite: false, color: new THREE.Color(0.85, 0.85, 0.85) }));
  }
  private lmat: Record<string, THREE.MeshBasicMaterial> = {};
  private word(P: THREE.Object3D, w: string, s: number, step: number, x: number, y: number, z: number, ink: string) { return w.split("").map((c, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s), this.label(c.charCodeAt(0) - 65, ink)); m.position.set(x + (i - (w.length - 1) / 2) * step, y, z); m.layers.set(NOINK); m.renderOrder = 2; P.add(m); return m; }); }
  /** one popped kernel: four little puffs */
  private kern(b: Batch, x: number, y: number, z: number, s: number, i: number) { const m = i % 4 === 1 ? col("corn2", "#f6cd62") : col("corn1", "#fff1cc"), a = i * 2.4; for (let k = 0; k < 4; k++) { const t = a + k * 1.7; b.add(new THREE.SphereGeometry(s * (0.5 + 0.08 * ((i + k) % 3)), 9, 7), m, M4(x + s * 0.42 * Math.cos(t), y + s * 0.3 * Math.sin(k * 2.1 + i), z + s * 0.42 * Math.sin(t))); } }
  /** a rounded heap of popcorn on a disc of radius r */
  private heap(b: Batch, x: number, y: number, z: number, r: number, h: number, n: number, s: number, ez = 1) { for (let i = 0; i < n; i++) { const q = Math.sqrt((i + 0.5) / n), a = i * 2.39996; this.kern(b, x + r * q * Math.cos(a), y + h * (1 - q * q), z + r * ez * q * Math.sin(a), s, i); } }
  /** loose kernels that jump out of `o` and fall back (or away, spread > 0) */
  private jumpers(G0: THREE.Object3D, n: number, s: number) { const ks = Array.from({ length: n }, (_, i) => grp(G0, (b) => this.kern(b, 0, 0, 0, s, i))); return (f: number, o: V3, w: number, h: number, T = 26, once = -1, fall = 0.05) => ks.forEach((g, i) => { const a = i * 2.39996, q = 0.35 + 0.65 * (((i * 7) % 10) / 9), ph = once >= 0 ? (f - once - (i % 5) * 0.8) / T : (((f / T + i / n) % 1) + 1) % 1; g.visible = ph >= 0 && ph <= 1; const H = h * (0.6 + 0.4 * (((i * 3) % 7) / 6)); g.position.set(o[0] + w * q * Math.cos(a) * ph, o[1] + 4 * H * ph * (1 - ph) - fall * ph, o[2] + w * 0.6 * q * Math.sin(a) * ph); g.rotation.set(f * 0.2 + i, f * 0.13 + i, 0); }); }
  private stripes() { return lam("strp", () => ({ map: ctex("strp", 512, 64, (g) => { for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? "#fbf3e2" : "#d8403c"; g.fillRect(i * 32, 0, 32, 64); } }) })); }
  private tub(G0: THREE.Object3D, r0: number, r1: number, h: number, n: number, s: number) { return grp(G0, (b) => { b.add(new THREE.CylinderGeometry(r1, r0, h, 36, 1, true).translate(0, h / 2, 0), this.stripes()); b.add(new THREE.TorusGeometry(r1, 0.012, 8, 36).rotateX(Math.PI / 2).translate(0, h, 0), col("tubR", "#fbf3e2")); b.add(new THREE.CylinderGeometry(r1 * 0.95, r1 * 0.95, 0.02, 24).translate(0, h - 0.05, 0), col("corn2", "#f6cd62")); this.heap(b, 0, h - 0.02, 0, r1 * 0.9, r1 * 0.55, n, s); }); }
  private bag(G0: THREE.Object3D, k = 1) { const g = this.tub(G0, 0.07 * k, 0.09 * k, 0.21 * k, 26, 0.042 * k); return g; }
  /** a popcorn machine: glass case with a kettle, on wheels (cart) or on a cabinet; origin on the floor under its middle */
  private popper(G0: THREE.Object3D, wheels: boolean, c1: string, s = 1) {
    const G = new THREE.Group(); G.scale.setScalar(s); G0.add(G); const red = col("ct" + c1, c1), au = gold(), y0 = wheels ? 0.42 : 0.0;
    grp(G, (b) => {
      b.add(boxGeo(V(-0.46, y0, -0.27), V(0.46, 0.78, 0.27), 0, true), red); b.add(boxGeo(V(-0.5, 0.78, -0.31), V(0.5, 0.82, 0.31), 0, true), au); b.add(boxGeo(V(-0.48, y0, -0.29), V(0.48, y0 + 0.05, 0.29), 0, true), au);
      for (const x of [-0.42, 0.42]) for (const z of [-0.24, 0.24]) b.add(new THREE.CylinderGeometry(0.018, 0.018, 0.72, 10).translate(x, 1.18, z), au);
      b.add(boxGeo(V(-0.48, 1.52, -0.3), V(0.48, 1.58, 0.3), 0, true), au); b.add(new THREE.CylinderGeometry(0.2, 0.66, 0.2, 4, 1).rotateY(Math.PI / 4).scale(1, 1, 0.62).translate(0, 1.68, 0).toNonIndexed(), this.stripes()); b.add(new THREE.SphereGeometry(0.05, 14, 10).translate(0, 1.81, 0), au);
      this.heap(b, 0, 0.84, 0, 0.36, 0.14, 60, 0.07, 0.58); cyl(b, col("kett", "#c9d0de"), 0, 1.24, 0, 0.12, 0.15, 24, 0.13); b.add(new THREE.CylinderGeometry(0.012, 0.012, 0.16, 8).translate(0, 1.45, 0), col("iron", "#4d4f5c"));
      b.add(boxGeo(V(0.5, 0.78, -0.05), V(0.74, 0.82, 0.3), 0, true), au);
      if (wheels) { b.add(rod(V(-0.46, 0.74, 0.2), V(-0.74, 0.93, 0.2), 0.02), au); b.add(rod(V(-0.46, 0.74, -0.2), V(-0.74, 0.93, -0.2), 0.02), au); b.add(rod(V(-0.74, 0.93, -0.24), V(-0.74, 0.93, 0.24), 0.026), col("ctH", "#8f5a3c")); b.add(rod(V(-0.12, 0.33, -0.33), V(-0.12, 0.33, 0.33), 0.03), au); b.add(rod(V(0.32, 0.2, -0.33), V(0.32, 0.2, 0.33), 0.03), au); b.add(boxGeo(V(0.28, 0.2, -0.05), V(0.36, 0.44, 0.05), 0, true), au); }
    });
    const bk = new THREE.Mesh(new THREE.PlaneGeometry(0.84, 0.7), glow(1.0, 0.72, 0.34)); bk.position.set(0, 1.17, -0.25); G.add(bk); this.word(G, "POPCORN", 0.115, 0.115, 0, wheels ? 0.62 : 0.5, 0.276, "#fff3d6");
    const wh = wheels ? [[-0.12, 0.33], [0.32, 0.2]].flatMap(([x, r]) => [-1, 1].map((sd) => { const w = grp(G, (b) => { b.add(new THREE.TorusGeometry(r - 0.02, 0.022, 10, 36), col("whR", "#d8403c")); b.add(new THREE.CylinderGeometry(0.045, 0.045, 0.06, 16).rotateX(Math.PI / 2), au); for (let i = 0; i < 8; i++) { const a = (i / 8) * 6.2832; b.add(rod(V(0, 0, 0), V((r - 0.03) * Math.cos(a), (r - 0.03) * Math.sin(a), 0), 0.011), au); } }); w.position.set(x, r, sd * 0.33); return { w, r }; })) : [];
    const jp = this.jumpers(G, 14, 0.055);
    return { G, pose: (x: number, y: number, z: number, f: number) => { G.position.set(x, y, z); wh.forEach(({ w, r }) => { w.rotation.z = -x / (r * s); }); jp(f, [0, 1.36, 0], 0.3, 0.07, 20, -1, 0.42); } };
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


  private column(b: Batch, x: number, z: number, h: number) { const m = col("colM", "#f1dfbd"), g = gold(); cyl(b, m, x, 0.24, z, 0.19, h - 0.5, 28, 0.17); box(b, g, x - 0.27, 0, z - 0.27, x + 0.27, 0.2, z + 0.27); cyl(b, g, x, 0.2, z, 0.23, 0.06, 28); cyl(b, g, x, h - 0.28, z, 0.19, 0.12, 28, 0.27); box(b, g, x - 0.3, h - 0.16, z - 0.3, x + 0.3, h, z + 0.3); }
  private curtain(b: Batch, x0: number, x1: number, y0: number, y1: number, z: number, c = "#b8343c") { const m = col("cur" + c, c), n = Math.max(2, Math.round((x1 - x0) / 0.2)); for (let i = 0; i < n; i++) cyl(b, m, lerp(x0, x1, (i + 0.5) / n), y0, z + (i % 2) * 0.05, ((x1 - x0) / n) * 0.58, y1 - y0, 14); for (let i = 0; i < n; i++) b.add(new THREE.SphereGeometry(0.035, 10, 8), gold(), M4(lerp(x0, x1, (i + 0.5) / n), y0 + 0.02, z + 0.12)); }
  private hall(b: Batch, X: number, zb: number, H: number, wall: THREE.Material) {
    b.add(quad(V(X - 9, 0, zb), V(X + 9, 0, zb), V(X + 9, H, zb), V(X - 9, H, zb), 9, H / 2), wall); ground(b, lam("marbF", () => ({ map: tileTex("marbF", "#efdfc4", "#c98f78") })), X - 9, X + 9, zb, 9, 2.4); box(b, gold(), X - 9, 0, zb, X + 9, 0.2, zb + 0.06); box(b, gold(), X - 9, H - 0.25, zb, X + 9, H, zb + 0.2);
  }
  private carpet(b: Batch, X: number, x0: number, x1: number, z0: number, z1: number) { box(b, lam("carp", () => ({ map: stainTex("carp", ["#c43a40", "rgba(255,150,120,0.22)", "rgba(110,20,50,0.22)"]) })), X + x0, 0, z0, X + x1, 0.035, z1, 2); for (const x of [x0 + 0.1, x1 - 0.16]) box(b, gold(), X + x, 0.03, z0, X + x + 0.06, 0.042, z1); }
  private coat(b: Batch, x: number, y: number, z: number, c: string) { const s = new THREE.Shape(([[-0.06, 0], [0.06, 0], [0.19, -0.05], [0.26, -0.5], [0.18, -0.52], [0.15, -0.26], [0.18, -0.8], [-0.18, -0.8], [-0.15, -0.26], [-0.18, -0.52], [-0.26, -0.5], [-0.19, -0.05]] as [number, number][]).map(([u, v]) => new THREE.Vector2(u, v))); b.add(new THREE.ExtrudeGeometry(s, { depth: 0.1, bevelEnabled: false }).translate(x, y, z - 0.05), col("coat" + c, c)); for (const v of [-0.2, -0.36, -0.52]) b.add(new THREE.SphereGeometry(0.018, 10, 8), gold(), M4(x + 0.025, y + v, z + 0.055)); b.add(rod(V(x, y, z), V(x, y + 0.11, z), 0.01), gold()); }
  private screen(G0: THREE.Object3D, X: number, y: number, z: number, w: number, h: number) {
    const film = (k: string, dr: (g: CanvasRenderingContext2D) => void) => new THREE.MeshBasicMaterial({ map: ctex(k, 640, 426, (g) => { g.fillStyle = "#d9d5c6"; g.fillRect(0, 0, 640, 426); g.fillStyle = "#b9b5a8"; g.fillRect(0, 330, 640, 96); g.lineCap = g.lineJoin = "round"; dr(g); const v = g.createRadialGradient(320, 213, 150, 320, 213, 400); v.addColorStop(0, "rgba(40,36,50,0)"); v.addColorStop(1, "rgba(40,36,50,0.65)"); g.fillStyle = v; g.fillRect(0, 0, 640, 426); }), color: new THREE.Color(1.0, 0.98, 0.92) });
    const ln = (g: CanvasRenderingContext2D, p: number[][], w0: number, c = "#2a2733") => { g.strokeStyle = c; g.lineWidth = w0; g.beginPath(); p.forEach(([a, d], i) => (i ? g.lineTo(a, d) : g.moveTo(a, d))); g.stroke(); }, el = (g: CanvasRenderingContext2D, x: number, yy: number, a: number, d: number, c: string, st = true) => { g.beginPath(); g.ellipse(x, yy, a, d, 0, 0, 7); g.fillStyle = c; g.fill(); if (st) { g.strokeStyle = "#2a2733"; g.lineWidth = 9; g.stroke(); } };
    const act = (k: number) => film("filmS" + k, (g) => { const x = 320 + (k ? 34 : -34); ln(g, [[x - 12, 300], [x - (k ? 54 : 16), 372]], 11); ln(g, [[x + 12, 300], [x + (k ? 14 : 56), 372]], 11); ln(g, [[x - 34, 220], [x - 104, k ? 150 : 262]], 11); ln(g, [[x + 34, 220], [x + 104, k ? 262 : 150]], 11); el(g, x, 244, 46, 66, "#6f6b78"); el(g, x, 140, 54, 50, "#f4f1e6"); g.fillStyle = "#2a2733"; g.fillRect(x - 76, 92, 152, 13); g.fillRect(x - 44, 34, 88, 62); el(g, x - 18, 134, 5, 8, "#2a2733", false); el(g, x + 18, 134, 5, 8, "#2a2733", false); ln(g, [[x - 14, 164], [x + 14, 164]], 7); });
    const sing = (k: number) => film("filmT" + k, (g) => { el(g, 320, 400, 120, 110, "#6f6b78"); el(g, 320, 190, 118, 112, "#f4f1e6"); g.fillStyle = "#4a4656"; g.beginPath(); g.ellipse(320, 126, 112, 58, 0, Math.PI, 0); g.fill(); ln(g, [[262, 172], [276, 158], [290, 172]], 9); ln(g, [[350, 172], [364, 158], [378, 172]], 9); el(g, 320, 244, k ? 38 : 26, k ? 36 : 12, "#2a2733"); ln(g, [[440, 420], [440, 290]], 12); el(g, 440, 268, 26, 34, "#8f8b98"); });
    const S = [act(0), act(1)], T = [sing(0), sing(1)], m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), S[0]); m.position.set(X, y, z); G0.add(m);
    return (f: number, talk: boolean) => { m.material = (talk ? T : S)[Math.floor(f / (talk ? 5 : 8)) % 2]; };
  }

  /** the cinema of today */
  private buildCinema() {
    const G0 = this.sets.cinema, b = new Batch(), zb = -4.6, seat = col("seatR", "#c9363f"), sd = col("seatD", "#8f2a3c"), fr = col("seatF", "#4a3f58"), fl = lam("cinF", () => ({ map: stainTex("cinF", ["#5c4a78", "rgba(140,110,170,0.25)", "rgba(40,25,70,0.25)"]) }));
    b.add(quad(V(-8, 0, zb), V(8, 0, zb), V(8, 6, zb), V(-8, 6, zb), 8, 3), lam("cinW", () => ({ map: panelTex("cinW", "#6a558f", "#4d3d72", "#8a74b0") }))); ground(b, fl, -8, 8, -0.72, 9, 3); for (let r = 1; r < 4; r++) box(b, fl, -8, 0, -0.72 - r * 1.2, 8, 0.24 * r, -0.72 - (r - 1) * 1.2, 3);
    const chair = (x: number, y: number, z: number) => { b.add(new THREE.CylinderGeometry(0.3, 0.3, 0.13, 24, 1, false, 0, Math.PI).rotateX(-Math.PI / 2).rotateZ(0).translate(x, y + 0.86, z - 0.38), seat); b.add(boxGeo(V(x - 0.3, y + 0.4, z - 0.445), V(x + 0.3, y + 0.86, z - 0.315), 0, true), seat); b.add(boxGeo(V(x - 0.29, y + 0.34, z - 0.4), V(x + 0.29, y + 0.47, z - 0.03), 0, true), sd); for (const s of [-1, 1]) { b.add(boxGeo(V(x + s * 0.39 - 0.045, y, z - 0.42), V(x + s * 0.39 + 0.045, y + 0.6, z - 0.06), 0, true), fr); b.add(boxGeo(V(x + s * 0.39 - 0.055, y + 0.6, z - 0.42), V(x + s * 0.39 + 0.055, y + 0.65, z - 0.02), 0, true), wood()); } };
    for (let r = 0; r < 4; r++) for (let i = -4; i <= 4; i++) chair(0.02 + i * 0.8 + 0.4 + (r % 2) * 0.4 - 0.8, 0.24 * r, -1.2 * r + (r ? -0.1 : 0));
    for (const x of [-3.4, 3.4]) { this.curtain(b, x - 0.9, x + 0.9, 0.3, 5.6, zb + 0.12); } box(b, gold(), -0.62, 3.35, zb, 0.62, 4.05, zb + 0.08); b.build(G0);
    const pj = new THREE.Mesh(new THREE.PlaneGeometry(1.08, 0.54), glow(1.9, 1.7, 1.25)); pj.position.set(0, 3.7, zb + 0.09); G0.add(pj); for (const x of [-2.1, 2.1]) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.14, 18, 12).scale(1, 1.3, 0.6), glow(2.4, 1.6, 0.8)); m.position.set(x, 3.1, zb + 0.1); G0.add(m); }
    const tub = this.tub(G0, 0.18, 0.245, 0.33, 66, 0.072), j1 = this.jumpers(G0, 12, 0.062), j2 = this.jumpers(G0, 44, 0.066);
    this.pose.cinema = (f) => { const seven = this.shot === 7, p = bucket(f, this.shot); tub.position.set(...p); tub.rotation.z = 0.02 * Math.sin(f * 0.4); j1(f, [p[0], p[1] + 0.36, p[2]], 0.3, 0.17, 24, -1, 0.06); j2(f, [p[0], p[1] + 0.38, p[2]], 1.7, 0.78, 34, seven ? BURST7 : BURST, 0.9); this.lamps.cinema = [[0, 2.2, 2.6, 4.5], [-2.1, 3.0, -3.8, 3], [2.1, 3.0, -3.8, 3]]; this.lampCol.cinema = [0.55, 0.42, 0.32]; };
  }
  /** the picture palace: screen, carpet, coat counter */
  private buildPalace() {
    const X = XP, G0 = this.sets.palace, b = new Batch(), zb = -4.3, W0 = lam("palW", () => ({ map: panelTex("palW", "#3f8f86", "#2c6a68", "#68b0a2") })); this.hall(b, X, zb, 5.2, W0); this.carpet(b, X, -1.35, 1.35, zb + 0.3, 5);
    this.frame(b, gold(), X - 1.5, 1.2, X + 1.5, 3.2, zb, 0.13, 0.14); this.curtain(b, X - 2.45, X - 1.62, 0.25, 3.75, zb + 0.16); this.curtain(b, X + 1.62, X + 2.45, 0.25, 3.75, zb + 0.16); box(b, col("curT", "#b8343c"), X - 2.6, 3.62, zb + 0.05, X + 2.6, 4.05, zb + 0.34); for (let i = 0; i < 13; i++) b.add(new THREE.CylinderGeometry(0.21, 0.21, 0.05, 20, 1, false, -Math.PI / 2, Math.PI).rotateX(Math.PI / 2).translate(X - 2.4 + i * 0.4, 3.64, zb + 0.36), gold());
    for (const s of [-1, 1]) { this.column(b, X + s * 2.75, zb + 0.6, 4.6); b.add(new THREE.CylinderGeometry(0.34, 0.1, 0.5, 28, 1, true).rotateX(Math.PI / 2).translate(X + s * 1.98, 1.15, zb + 0.72), gold()); box(b, col("hornB", "#3a4058"), X + s * 1.98 - 0.2, 0, zb + 0.3, X + s * 1.98 + 0.2, 1.05, zb + 0.6); }
    for (const x of [-1.9, 1.9]) { pot(b, X + x, -2.0, 1.15, "#f5c22e"); }
    // coat counter + rail
    box(b, W0, X + 3.15, 0, -2.75, X + 9, 5.2, -2.6, 2); box(b, gold(), X + 3.05, 0, -2.8, X + 3.17, 5.2, -2.5); this.bench(b, CTX, -0.45, 2.6, CTOP, -0.35, 0.35); this.carpet(b, X, 1.9, 8.5, 0.6, 2.6);
    b.add(rod(V(X + 3.4, 1.8, -1.75), V(X + 6.6, 1.8, -1.75), 0.022), gold()); for (const x of [3.42, 6.58]) b.add(rod(V(X + x, 0, -1.75), V(X + x, 1.8, -1.75), 0.028), gold()); [["#5f7fc4", 3.72], ["#e0a83c", 4.08], ["#d2574c", 5.0], ["#8f6ac0", 5.36], ["#3f8f86", 5.72], ["#e8798c", 6.08]].forEach(([c, x]) => this.coat(b, X + (x as number), 1.68, -1.75, c as string));
    b.add(rod(V(HANG[0] - 0.12, 1.6, -1.75), V(HANG[0], 1.69, -1.75), 0.009), gold()); b.add(rod(V(HANG[0] + 0.12, 1.6, -1.75), V(HANG[0], 1.69, -1.75), 0.009), gold()); b.add(rod(V(HANG[0], 1.69, -1.75), V(HANG[0], 1.8, -1.75), 0.009), gold()); b.add(rod(V(HANG[0] - 0.12, 1.6, -1.75), V(HANG[0] + 0.12, 1.6, -1.75), 0.009), gold());
    for (const s of [-1, 1]) b.add(rod(V(HANG[0] + s * 0.085, HANG[1] + 0.2, -1.75), V(HANG[0] + s * 0.1, 1.6, -1.75), 0.006), gold()); b.build(G0);
    for (const x of [-2.75, 2.75, 5.2]) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.15, 18, 12), glow(2.5, 1.7, 0.9)); m.position.set(X + x, 2.75, x > 3 ? -2.45 : zb + 0.95); G0.add(m); }
    const scr = this.screen(G0, X, 2.2, zb + 0.03, 3.0, 2.0), bag = this.bag(G0, 1.15), b2 = this.bag(G0, 1.15);
    this.pose.palace = (f) => { const four = this.shot === 4; scr(f, four); bag.position.set(...(four ? hold(QX, QZ) : bag2(f))); bag.rotation.z = !four && f > C.leave + 22 ? 0.12 * Math.sin((f - C.coats) * 0.25) * Math.exp(-Math.max(0, f - C.coats) / 14) * seg(f, C.coats, C.coats + 6) : 0; b2.visible = four; b2.position.set(...hold(QX + 0.95, QZ - 0.1)); this.lamps.palace = [[X, 2.4, 1.6, 4.5], [X, 2.3, -3.4, 3.5], [X + 4.6, 2.2, 0.2, 3.6]]; this.lampCol.palace = [0.62, 0.48, 0.32]; };
  }
  /** the street in front of the picture house */
  private buildStreet() {
    const X = XS, G0 = this.sets.street, b = new Batch(), zf = -2.6;
    ground(b, lam("plaza", () => ({ map: stoneHD("plaza", ["#cdbfae", "#c2b3a2", "#d8cbb9", "#b8a997"]) })), X - 16, X + 16, zf, 9, 3.2); ground(b, col("lawn", "#a9c480"), X - 60, X + 60, -60, zf - 0.05, 6, -0.02);
    [[-14.4, 7, 5.6, 6], [-7.4, 6.6, 5.6, 3], [7.4, 6.6, 5.6, 5], [14.4, 7, 5.6, 0]].forEach(([x, w, h, s]) => house(b, X + x, zf - 4.1, 0, w, 8, h, s, 0.02));
    // the picture house: cream front, gold pillars, doors, marquee
    const wl = lam("phW", () => ({ map: panelTex("phW", "#e9c98f", "#c9a066", "#f6dfae") })), au = gold(), red = col("phR", "#c43a40"); box(b, wl, X - 3.9, 0, zf - 6, X + 3.9, 6.4, zf, 2); box(b, au, X - 4.05, 6.3, zf - 6, X + 4.05, 6.6, zf + 0.12); for (const x of [-3.7, -1.55, 1.55, 3.7]) { box(b, red, X + x - 0.2, 0, zf, X + x + 0.2, 6.3, zf + 0.14); box(b, au, X + x - 0.24, 0, zf, X + x + 0.24, 0.3, zf + 0.18); }
    box(b, col("phD", "#5c3242"), X - 1.05, 0, zf, X + 1.05, 2.35, zf + 0.05); this.frame(b, au, X - 1.05, 0.02, X + 1.05, 2.35, zf, 0.08, 0.14); for (const s of [-1, 1]) { box(b, red, X + s * 0.8 - 0.23, 0.05, zf + 0.05, X + s * 0.8 + 0.23, 2.3, zf + 0.1); box(b, col("phG", "#f3d38c"), X + s * 0.8 - 0.14, 0.95, zf + 0.1, X + s * 0.8 + 0.14, 2.1, zf + 0.115); }
    for (const x of [-2.62, 2.62]) { this.frame(b, au, X + x - 0.45, 0.75, X + x + 0.45, 2.15, zf, 0.07, 0.08); box(b, col("po" + x, x < 0 ? "#5f7fc4" : "#8f6ac0"), X + x - 0.45, 0.75, zf, X + x + 0.45, 2.15, zf + 0.03); b.add(new THREE.CylinderGeometry(0.24, 0.24, 0.02, 28).rotateX(Math.PI / 2).translate(X + x, 1.6, zf + 0.04), col("poC", "#fff1cc")); box(b, col("poC", "#fff1cc"), X + x - 0.3, 0.95, zf + 0.02, X + x + 0.3, 1.05, zf + 0.04); }
    box(b, red, X - 2.3, 2.72, zf, X + 2.3, 3.62, zf + 1.05); box(b, au, X - 2.38, 2.64, zf, X + 2.38, 2.74, zf + 1.13); box(b, au, X - 2.38, 3.6, zf, X + 2.38, 3.7, zf + 1.13); box(b, col("mqW", "#fbf3e2"), X - 2.05, 2.92, zf + 1.05, X + 2.05, 3.44, zf + 1.08);
    this.carpet(b, X, -0.75, 0.75, zf + 0.1, -0.9); this.shop(b, X - 6.2, zf - 0.08, 1.9, "#3f8f86"); this.shop(b, X + 6.2, zf - 0.08, 1.9, "#5f7fc4"); lampPost(b, G0, X - 4.5, -1.7, 3.2, true); lampPost(b, G0, X + 4.6, -1.7, 3.2, true); b.build(G0);
    const L = this.word(G0, "MOVIES", 0.46, 0.6, X, 3.18, zf + 1.09, "#2f2a44"), on = glow(2.8, 1.9, 0.8), off = new THREE.MeshBasicMaterial({ color: new THREE.Color(0.3, 0.27, 0.42) }), bl: THREE.Mesh[] = []; for (let i = 0; i < 16; i++) for (const y of [2.69, 3.65]) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.05, 12, 9), on); m.position.set(X - 2.25 + i * 0.3, y, zf + 1.16); m.layers.set(NOINK); G0.add(m); bl.push(m); }
    const ct = this.popper(G0, true, "#c9363f"), bag = this.bag(G0, 1.15), coin = grp(G0, (q) => q.add(new THREE.CylinderGeometry(0.05, 0.05, 0.016, 24).rotateX(Math.PI / 2), gold())), fg = new THREE.Group(); G0.add(fg); grp(fg, (q) => q.add(rod(V(0, -0.22, 0), V(0, 0.68, 0), 0.016), wood())); const cl = grp(fg, (q) => q.add(new THREE.PlaneGeometry(0.46, 0.32, 8, 1).translate(-0.23, 0.5, 0), lam("flagW", () => ({ color: "#fbf6ea", side: THREE.DoubleSide }))));
    const spare = [0, 1, 2].map(() => this.bag(G0, 1.0));
    this.pose.street = (f) => {
      const five = this.shot === 5, cx = cartX(f); ct.pose(cx, 0, 0, f); const dead = (i: number) => five && f > C.hard - 12 + ((i * 7) % 32) * 1.1; bl.forEach((m, i) => { m.material = dead(i) || (Math.floor(f / 6) + i) % 4 === 0 ? off : on; });
      L[5].rotation.z = five ? -0.5 * pop(f, C.struggling, 10) : 0; L[5].position.y = 3.18 - (five ? 0.07 * seg(f, C.struggling, C.struggling + 6) : 0);
      spare.forEach((g, i) => { g.visible = i > 0 || !five; g.position.set(cx + 0.56 + (i % 2) * 0.13, 0.82, i === 2 ? 0.0 : 0.2 - 0.0 * i); g.scale.setScalar(i === 2 ? 0.95 : 0.8); }); spare[0].visible = !five; spare[1].visible = false;
      bag.visible = five; bag.position.set(...bag5(f)); bag.scale.setScalar(1); if (f < C.cost - 6) bag.position.y = 0.82;
      const r = Math.floor(f / 1); coin.visible = five && f > C.bag - 5 && f < C.bag + 14; coin.position.set(...coin5(f)); coin.rotation.y = r * 0.5;
      fg.visible = five && f > C.so2 - 12; fg.position.set(...FLAG(f)); fg.rotation.z = 0.16 + 0.2 * Math.sin((f - C.gave) * 0.35) * seg(f, C.owners, C.gave); cl.rotation.y = 0.25 * Math.sin(f * 0.3);
      this.lamps.street = five ? [[cx, 1.3, 0.9, 3.4], [X + 0.0, 2.2, -1.2, 2.8], [X + 4.4, 2.6, -1.2, 3], [cx + 1.6, 1.8, 1.4, 3]] : [[X, 2.3, -1.2, 3]]; this.lampCol.street = five ? [1.3, 0.92, 0.55] : [0.4, 0.3, 0.2];
    };
  }
  /** the lobby: the seller moves in, then a big machine of the theater's own */
  private buildLobby() {
    const X = XL, G0 = this.sets.lobby, b = new Batch(), zb = -2.5, W0 = lam("lobW", () => ({ map: panelTex("lobW", "#c98a8f", "#a0626e", "#e4b0ac") })); this.hall(b, X, zb, 4.4, W0); this.carpet(b, X, -2.1, 6.4, -1.3, 1.6);
    for (const x of [-2.2, 1.95, 5.9]) this.column(b, X + x, zb + 0.45, 4.15);
    for (const [x, c] of [[-1.0, "#5f7fc4"], [0.75, "#3f8f86"]] as [number, string][]) { this.frame(b, gold(), X + x - 0.42, 1.55, X + x + 0.42, 2.75, zb, 0.07, 0.08); box(b, col("lp" + c, c), X + x - 0.42, 1.55, zb, X + x + 0.42, 2.75, zb + 0.03); b.add(new THREE.CylinderGeometry(0.22, 0.22, 0.02, 28).rotateX(Math.PI / 2).translate(X + x, 2.25, zb + 0.04), col("poC", "#fff1cc")); box(b, col("poC", "#fff1cc"), X + x - 0.27, 1.72, zb + 0.02, X + x + 0.27, 1.8, zb + 0.04); }
    this.curtain(b, X + 2.6, X + 3.1, 0.05, 2.9, zb + 0.14); this.curtain(b, X + 4.75, X + 5.25, 0.05, 2.9, zb + 0.14); pot(b, X - 1.75, -1.4, 1.1, "#e8798c"); pot(b, X + 2.05, -1.35, 1.1, "#f5c22e"); b.build(G0);
    const on = glow(2.8, 1.8, 0.75), off = new THREE.MeshBasicMaterial({ color: new THREE.Color(0.42, 0.34, 0.4) }), bl: THREE.Mesh[] = [], g = new THREE.SphereGeometry(0.075, 12, 10), bb = new Batch(); let pv = V(X + 1.95, 3.35, -1.7); const e = V(X + 5.9, 3.35, -1.7), a0 = pv.clone(); for (let i = 1; i <= 14; i++) { const t = i / 14, p = a0.clone().lerp(e, t); p.y -= 0.42 * 4 * t * (1 - t); bb.add(rod(pv, p, 0.012), col("wire", "#3e3a4a")); pv = p; if (i < 14) { const m = new THREE.Mesh(g, off); m.position.copy(p).add(V(0, -0.1, 0)); m.layers.set(NOINK); G0.add(m); bl.push(m); } } bb.build(G0);
    const ct = this.popper(G0, true, "#c9363f"), big = this.popper(G0, false, "#3f7fc4", 1.22), coin = grp(G0, (q) => q.add(new THREE.CylinderGeometry(0.05, 0.05, 0.016, 24).rotateX(Math.PI / 2), gold())), bags = [0, 1].map(() => this.bag(G0, 1.15)), j = this.jumpers(G0, 30, 0.062);
    this.pose.lobby = (f) => {
      ct.pose(LC, 0.03, 0, f); big.G.visible = f > LAND - 13; big.pose(BM, 0.03 + bigY(f), -0.25, f); coin.visible = f < C.rented + 11; coin.position.set(...coin6(f)); coin.rotation.y = f * 0.5; j(f, [BM, 1.9, -0.1], 1.5, 0.7, 32, LAND + 1, 1.8);
      bl.forEach((m, i) => { m.material = f > C.lights - 10 + i * 1.6 ? on : off; }); bags.forEach((q, i) => q.position.set(...hold(XL + 4.78 + i * 0.66, i ? -0.45 : -0.15))); const l = seg(f, C.lights - 10, C.lights + 12);
      this.lamps.lobby = [[X, 2.4, 1.6, 4.4], [X + 3.8, 2.6, 0.6, 3 + 1.8 * l]]; this.lampCol.lobby = [0.6 + 0.35 * l, 0.46 + 0.24 * l, 0.32 + 0.12 * l];
    };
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
    if (id === 8) f = 0; // the loop: frame 0, held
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

