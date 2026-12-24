// The pen cap world: four painted 3D places (built when first needed): classroom, office, the two gates inside, test lab.
// update(id, f, camera) poses everything for shot `id` at frame f.
import * as THREE from "three";
import { Batch, boxGeo, V, lam, house, prop, quad, Kit } from "./build";
import { rep, ctex, rng, planksHD, beamHD, stoneHD, cobbleHD, grassHD, cloudHD } from "./paint";
import { LIGHTS, LOOK, LightPreset } from "./lights";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Pool, Actor, Fx, stage } from "./cast";
import { FPS, SHOTS, C, camAt, V3, ShotDef, SET_X, SetName, seg, lerp, DESK, PEN, PH, CAPY, CR, SIDE, dropAt, PUPILS, PZ, TAB, SEATS, CHART, FOOD, AIR, GR, PLUG, capFly, holeLit, BENCH, BOTX, fillAt, DOC } from "./story";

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
  private pool = new Pool();
  private actors: Actor[] = [];
  private fxs: Fx[] = [];
  private sets = Object.fromEntries((["klass", "office", "gate", "lab"] as SetName[]).map((k) => [k, new THREE.Group()])) as Record<SetName, THREE.Group>;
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
    ({ klass: () => this.buildKlass(), office: () => this.buildOffice(), gate: () => this.buildGate(), lab: () => this.buildLab() })[s]();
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

  /** a pen cap: axis +y, open end at y = 0, closed top at y = h with a round hole; clip on the +z side */
  private cap(b: Batch, r: number, h: number, hr: number, c = "#2f6fd0", d = "#2458a8", clip = true) {
    const m = lam("cap" + c, () => ({ map: stainTex("cap" + c, [c, "rgba(255,255,255,0.14)", "rgba(20,20,80,0.10)"]) })), k = col("capD" + d, d), hole = col("capHole", "#1c1834");
    b.add(new THREE.LatheGeometry([[r * 0.9, 0], [r * 1.06, 0], [r * 1.06, h * 0.09], [r, h * 0.11], [r * 0.93, h * 0.9], [r * 0.86, h * 0.97], [r * 0.76, h], [hr, h]].map(([p, q]) => new THREE.Vector2(p, q)), 44), m);
    b.add(new THREE.CylinderGeometry(hr, hr, h * 0.12, 32, 1, true).translate(0, h * 0.94, 0), lam("capIn", () => ({ color: "#1c3f80", side: THREE.DoubleSide }))); b.add(new THREE.CylinderGeometry(r * 0.88, r * 0.88, 0.004, 32).translate(0, h * 0.88, 0), hole);
    b.add(new THREE.TorusGeometry(hr + r * 0.05, r * 0.05, 10, 36).rotateX(Math.PI / 2).translate(0, h, 0), k);
    if (clip) { b.add(boxGeo(V(-r * 0.13, h * 0.28, r * 1.17), V(r * 0.13, h * 0.93, r * 1.29), 0, true), k); b.add(boxGeo(V(-r * 0.13, h * 0.84, r * 0.7), V(r * 0.13, h * 0.93, r * 1.2), 0, true), k); b.add(new THREE.SphereGeometry(r * 0.17, 14, 10).translate(0, h * 0.32, r * 1.12), k); }
    for (let i = 0; i < 3; i++) b.add(new THREE.TorusGeometry(r * (1.005 - 0.02 * i), r * 0.018, 6, 40).rotateX(Math.PI / 2).translate(0, h * (0.17 + 0.05 * i), 0), k);
  }
  private letters(key: string, w: number, h: number, bg: string, fg: string, t: string) {
    return lam("sg" + key, () => ({ map: ctex("sg" + key, Math.round(512), Math.round((512 * h) / w), (g) => { const H = (512 * h) / w; g.fillStyle = bg; g.fillRect(0, 0, 512, H); g.fillStyle = fg; g.font = `900 ${Math.round(H * 0.68)}px 'DejaVu Sans', Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(t, 256, H * 0.54, 470); }) }));
  }

  /** the classroom: big desk with the pen, blackboard, windows, three pupils' desks */
  private buildKlass() {
    const G0 = this.sets.klass, b = new Batch(), H = 4.4, zb = -2.5, wp = lam("wpK", () => ({ map: ctex("wpK", 512, 512, (g, r) => { g.fillStyle = "#f0cf8c"; g.fillRect(0, 0, 512, 512); blotches(g, r, 512, 512, 34, ["rgba(255,250,235,0.22)", "rgba(150,90,50,0.09)"], 40, 150); strokes(g, r, 512, 512, 50, "rgba(140,90,60,0.08)", 20, 90, true); }) })), wt = col("winW", "#f3ede0");
    ground(b, lam("plankK", () => ({ map: planksHD(), color: "#e2b98e" })), -5, 9, zb, 6, 2.6); const wins = [[1.35, 1.0, 2.75, 2.65], [4.0, 1.0, 5.4, 2.65], [6.4, 1.0, 7.8, 2.65]]; this.holed(b, wp, -5, 9, H, zb, wins, 1.6);
    for (const w of wins) { this.frame(b, wt, w[0], w[1], w[2], w[3], zb, 0.09, 0.08); box(b, wt, (w[0] + w[2]) / 2 - 0.025, w[1], zb, (w[0] + w[2]) / 2 + 0.025, w[3], zb + 0.05); box(b, wt, w[0], 1.8, zb, w[2], 1.85, zb + 0.05); box(b, wt, w[0] - 0.13, 0.86, zb, w[2] + 0.13, 0.92, zb + 0.2); }
    box(b, col("wains", "#5f9a94"), -5, 0, zb, 9, 0.8, zb + 0.03); box(b, wt, -5, 0.8, zb, 9, 0.86, zb + 0.06);
    // blackboard with chalk drawings
    box(b, wood(), -2.0, 1.02, zb, 0.95, 2.62, zb + 0.06); const bb = lam("bbK", () => ({ map: ctex("bbK", 1024, 512, (g, r) => { g.fillStyle = "#3f7a62"; g.fillRect(0, 0, 1024, 512); blotches(g, r, 1024, 512, 40, ["rgba(255,255,255,0.09)", "rgba(20,40,40,0.12)"], 40, 160); g.strokeStyle = "rgba(255,255,255,0.8)"; g.lineWidth = 8; g.lineCap = "round"; g.lineJoin = "round"; g.beginPath(); g.moveTo(90, 330); for (let i = 0; i < 12; i++) g.lineTo(110 + i * 26, 330 - 70 * Math.abs(Math.sin(i * 0.8))); g.stroke(); g.beginPath(); g.arc(560, 150, 60, 0, 7); g.stroke(); g.beginPath(); g.moveTo(700, 240); g.lineTo(800, 90); g.lineTo(900, 240); g.closePath(); g.stroke(); for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(110, 90 + i * 34); g.lineTo(330 + 60 * (i % 2), 90 + i * 34); g.stroke(); } }) }));
    b.add(quad(V(-1.92, 1.1, zb + 0.07), V(0.87, 1.1, zb + 0.07), V(0.87, 2.54, zb + 0.07), V(-1.92, 2.54, zb + 0.07)), bb); box(b, wood(), -2.0, 1.0, zb, 0.95, 1.05, zb + 0.16);
    // hero desk
    const dk = lam("deskK", () => ({ map: planksHD(), color: "#f0c488" })); box(b, dk, -1.15, DESK - 0.06, -0.12, 1.3, DESK, 0.95, 1.4); for (const x of [-1.05, 1.2]) for (const z of [-0.04, 0.86]) box(b, wood(), x - 0.04, 0, z - 0.04, x + 0.04, DESK - 0.06, z + 0.04); box(b, dk, -1.05, DESK - 0.2, 0.88, 1.2, DESK - 0.06, 0.91, 1.4);
    { let y = DESK; for (const [c, w, a] of [["#d2574c", 0.2, 0.1], ["#5c93b8", 0.18, -0.15], ["#e0a83c", 0.17, 0.05]] as [string, number, number][]) { b.add(boxGeo(V(-w, 0, -0.14), V(w, 0.07, 0.14)), col("bl" + c, c), M4(0.98, y, 0.25, a)); b.add(boxGeo(V(-w + 0.02, 0.012, -0.13), V(w - 0.02, 0.058, 0.145)), col("bkp", "#f2e8d2"), M4(0.98, y, 0.25, a)); y += 0.07; } b.add(new THREE.SphereGeometry(0.085, 20, 14).scale(1, 0.92, 1).translate(0.98, y + 0.075, 0.25), col("apple", "#d8453e")); b.add(rod(V(0.98, y + 0.14, 0.25), V(1.0, y + 0.2, 0.25), 0.008), wood()); }
    b.add(boxGeo(V(-0.17, 0, -0.12), V(0.17, 0.006, 0.12)), col("bkp", "#f2e8d2"), M4(0.42, DESK, 0.62, 0.15));
    // pupils' desks
    for (const x of PUPILS) { box(b, dk, x - 0.37, 0.56, PZ + 0.18, x + 0.37, 0.61, PZ + 0.72, 1); for (const s of [-0.33, 0.33]) for (const z of [0.22, 0.68]) box(b, wood(), x + s - 0.025, 0, PZ + z - 0.025, x + s + 0.025, 0.56, PZ + z + 0.025); b.add(boxGeo(V(-0.15, 0, -0.1), V(0.15, 0.008, 0.1)), col("bkp", "#f2e8d2"), M4(x, 0.61, PZ + 0.46, 0.1 * (x - 3))); b.add(boxGeo(V(-0.13, 0.008, -0.004), V(0.05, 0.02, 0.01)), col("bl#5c93b8", "#5c93b8"), M4(x + 0.22, 0.61, PZ + 0.5, 0.5)); }
    pot(b, -2.6, -1.9, 1.1, "#e8798c"); prop(b, {} as Kit, "plant_bush", 3, -2.4, -12, 4); prop(b, {} as Kit, "plant_bush", 7, -2.4, -14, 5); b.build(G0);
    // the big pen: stand, barrel with a side hole, cap
    const pen = grp(G0, (q) => { const br = lam("barrel", () => ({ map: stainTex("barrel", ["#ffc93c", "rgba(255,255,255,0.22)", "rgba(190,100,20,0.10)"]) })); cyl(q, wood(), 0, 0, 0, 0.24, 0.07, 32, 0.2); cyl(q, br, 0, 0.07, 0, 0.125, 0.58, 32); cyl(q, col("capD#2458a8", "#2458a8"), 0, 0.07, 0, 0.132, 0.04, 32); q.add(new THREE.CylinderGeometry(0.026, 0.026, 0.012, 20).rotateX(Math.PI / 2).translate(SIDE[0] - PEN[0], SIDE[1] - DESK, 0.123), col("capHole", "#1c1834")); q.add(new THREE.TorusGeometry(0.031, 0.008, 8, 24).translate(SIDE[0] - PEN[0], SIDE[1] - DESK, 0.123), col("brD", "#cf8f1e")); }); pen.position.set(...PEN);
    const cap = grp(G0, (q) => this.cap(q, CR, PH - 0.62, 0.066)); cap.position.set(PEN[0], CAPY, PEN[2]); cap.rotation.y = -0.5;
    const drop = this.drop(G0);
    this.pose.klass = (f) => {
      const br = f > C.ink && f < C.hole2 + 10 ? 0.05 * Math.sin((f - C.ink) * 0.33) : 0; cap.scale.set(1 + br, 1 - 0.5 * br, 1 + br);
      const d = dropAt(f), h = f > C.ink && f < C.hole2 ? 0.05 * Math.sin((f - C.ink) * 0.33) : f > C.tiny + 12 ? 0.05 * Math.sin((f - C.tiny) * 0.3) : 0; drop.set(d.on, d.p, d.s, h, f, f > C.wrong && f < 600 ? 1 : 0);
      this.lamps.klass = [[0.2, 2.2, 1.0, 3.6]]; this.lampCol.klass = [0.3, 0.27, 0.2];
    };
  }
  /** the ink: a glossy blue drop with two eyes; set(on, feet, size, breath, frame, sad) */
  private drop(G0: THREE.Object3D) {
    const g = grp(G0, (b) => { b.add(new THREE.LatheGeometry(new THREE.SplineCurve([[0, 0], [0.12, 0.012], [0.19, 0.07], [0.213, 0.16], [0.185, 0.26], [0.115, 0.36], [0.05, 0.45], [0, 0.53]].map(([p, q]) => new THREE.Vector2(p, q))).getPoints(40).map((v) => new THREE.Vector2(Math.max(0, v.x), v.y)), 48), lam("dropM", () => ({ map: stainTex("dropM", ["#3b58d8", "rgba(160,190,255,0.25)", "rgba(20,20,90,0.10)"]) }))); b.add(new THREE.SphereGeometry(1, 14, 10).scale(0.03, 0.055, 0.02).rotateZ(-0.35).translate(-0.12, 0.3, 0.115), col("shine", "#eef4ff")); });
    const eyes = [-1, 1].map((s) => { const e = new THREE.Group(), w = new THREE.Mesh(new THREE.SphereGeometry(0.052, 18, 12), new THREE.MeshBasicMaterial({ color: "#fdfcff" })), p = new THREE.Mesh(new THREE.SphereGeometry(0.026, 12, 10), new THREE.MeshBasicMaterial({ color: "#241726" })); w.scale.z = 0.45; p.scale.z = 0.5; p.position.z = 0.018; e.add(w, p); e.position.set(s * 0.068, 0.2, 0.185); e.traverse((q) => q.layers.set(NOINK)); g.add(e); return { e, p }; });
    return { g, set: (on: boolean, p: V3, s: number, br: number, f: number, sad: number) => { g.visible = on; g.position.set(...p); g.scale.set(s * (1 + br), s * (1 - br), s * (1 + br)); const k = ((f % 74) + 74) % 74, l = k < 5 ? [0.5, 0.12, 0.1, 0.2, 0.6][k] : 1; eyes.forEach((q) => { q.e.scale.y = l; q.p.position.x = 0; q.p.position.y = sad ? -0.018 : 0.004; }); } };
  }

  /** the office at sunset: long table, tall windows with towers, a clock, the chart easel */
  private buildOffice() {
    const X = SET_X.office, G0 = this.sets.office, b = new Batch(), r = rng(23), H = 5.4, zb = -2.6, wl = lam("ofW", () => ({ map: panelTex("ofW", "#c9866a", "#a5644e", "#e8b494") }));
    ground(b, lam("ofF", () => ({ map: tileTex("ofF", "#d8b48c", "#b07f62") })), X - 7, X + 8, zb, 8, 2.4); const wins = [-4.9, -1.75, 1.6, 4.9].map((x) => [X + x - 0.95, 0.75, X + x + 0.95, 3.2]); this.holed(b, wl, X - 7, X + 8, H, zb, wins, 1.9);
    const wf = col("winB", "#7a5340"); for (const w of wins) { this.frame(b, wf, w[0], w[1], w[2], w[3], zb, 0.09, 0.1); box(b, wf, (w[0] + w[2]) / 2 - 0.03, w[1], zb, (w[0] + w[2]) / 2 + 0.03, w[3], zb + 0.06); box(b, wf, w[0], 2.3, zb, w[2], 2.35, zb + 0.06); }
    box(b, wf, X - 7, 0, zb, X + 8, 0.16, zb + 0.05);
    const tb = lam("tabO", () => ({ map: planksHD(), color: "#b9805c" })); box(b, tb, X - 1.75, TAB - 0.07, -0.3, X + 1.75, TAB, 0.55, 2); for (const x of [-1.6, 1.6]) for (const z of [-0.2, 0.45]) box(b, wood(), X + x - 0.05, 0, z - 0.05, X + x + 0.05, TAB - 0.07, z + 0.05); box(b, tb, X - 1.6, TAB - 0.24, 0.47, X + 1.6, TAB - 0.07, 0.5, 2);
    for (const s of SEATS) { b.add(boxGeo(V(-0.15, 0, -0.1), V(0.15, 0.012, 0.1)), col("bkp", "#f2e8d2"), M4(X + s, TAB, 0.3, 0.12 * s)); cyl(b, col("mug" + (s > 0), s > 0 ? "#5c93b8" : "#e0a83c"), X + s + 0.34, TAB, 0.2, 0.05, 0.11, 18); }
    pot(b, X - 2.6, -1.7, 1.25, "#f0a04a"); pot(b, X + 4.6, -1.6, 1.25, "#e8798c");
    // easel
    const [cx, cy, cz] = CHART; for (const s of [-1, 1]) b.add(rod(V(cx + s * 0.5, 0, cz + 0.12), V(cx + s * 0.2, 2.3, cz - 0.1), 0.028), wood()); b.add(rod(V(cx, 0, cz - 0.6), V(cx, 2.25, cz - 0.12), 0.028), wood()); box(b, wood(), cx - 0.6, cy - 0.5, cz - 0.02, cx + 0.6, cy - 0.45, cz + 0.12); box(b, col("wbd", "#f7f3ea"), cx - 0.58, cy - 0.45, cz - 0.02, cx + 0.58, cy + 0.45, cz + 0.02);
    b.build(G0); for (let k = 0; k < 18; k++) { const cb = new Batch(), h = -4 + r() * 12; cb.add(boxGeo(V(-4, -40, -3), V(4, h, 3), 16), lam("twa", () => ({ map: towerTex("a", "#c08a6c", "#6d7a96") })), M4(X + (k - 9) * 9, 0, -90 - r() * 40)); cb.build(G0); }
    // the clock
    const ck = grp(G0, (q) => { q.add(new THREE.CylinderGeometry(0.36, 0.36, 0.07, 44).rotateX(Math.PI / 2), wood()); q.add(new THREE.CylinderGeometry(0.31, 0.31, 0.02, 44).rotateX(Math.PI / 2).translate(0, 0, 0.035), col("wbd", "#f7f3ea")); for (let i = 0; i < 12; i++) q.add(boxGeo(V(-0.01, 0.24, 0), V(0.01, 0.285, 0.05)).rotateZ((i * Math.PI) / 6), col("inkC", "#33283a")); }); ck.position.set(X - 0.02, 2.62, zb + 0.06);
    const hd = [0.13, 0.21].map((l, i) => { const g = grp(ck, (q) => box(q, col("inkC", "#33283a"), -0.016 + 0.004 * i, -0.03, 0.05 + 0.012 * i, 0.016 - 0.004 * i, l, 0.06 + 0.012 * i)); return g; });
    this.pose.office = (f) => { const t = 0.8 + 26 * seg(f, C.allday - 2, C.once + 6) + f * 0.002; hd[1].rotation.z = -t; hd[0].rotation.z = -t / 12 - 1; this.lamps.office = [[X, 2.4, 2.2, 6], [X + 3, 2.2, 1.4, 4.4]]; this.lampCol.office = [1.05, 0.76, 0.5]; };
  }

  /** inside: a soft coral hall with two round openings, FOOD and AIR, and one giant cap */
  private buildGate() {
    const X = SET_X.gate, G0 = this.sets.gate, b = new Batch(), z0 = FOOD[2], flesh = (k: string, c: string) => lam("fl" + k, () => ({ map: stainTex("fl" + k, [c, "rgba(255,225,215,0.22)", "rgba(120,30,70,0.12)"]), side: THREE.DoubleSide })), mir = (k: string, c: string) => { const m = flesh(k, c), t = (m as THREE.MeshLambertMaterial).map!; t.wrapS = t.wrapT = THREE.MirroredRepeatWrapping; t.needsUpdate = true; return m; };
    const wall = new THREE.Shape([[-9, -0.5], [9, -0.5], [9, 6], [-9, 6]].map(([x, y]) => new THREE.Vector2(x, y))); for (const h of [FOOD, AIR]) { const p = new THREE.Path(); p.absarc(h[0] - X, h[1], GR, 0, Math.PI * 2, true); wall.holes.push(p); }
    const wg = new THREE.ShapeGeometry(wall, 40); { const p = wg.attributes.position, u = wg.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / 3, p.getY(i) / 3); } b.add(wg.translate(X, 0, z0), mir("w", "#f09a94"));
    ground(b, mir("g", "#e58a8c"), X - 9, X + 9, z0, 9, 3);
    for (const [h, c, i] of [[FOOD, "#c2605e", "#8a3a4c"], [AIR, "#7f8fd0", "#4a4a8c"]] as [V3, string, string][]) { b.add(new THREE.TorusGeometry(GR + 0.13, 0.13, 18, 56).translate(h[0], h[1], z0 + 0.03), col("rim" + c, c)); b.add(new THREE.CylinderGeometry(GR + 0.02, GR * 0.8, 6, 48, 1, true).rotateX(Math.PI / 2).translate(h[0], h[1], z0 - 3), flesh("t" + i, i)); for (let k = 1; k < 6; k++) b.add(new THREE.TorusGeometry(GR * (1 - 0.03 * k), 0.06, 10, 44).translate(h[0], h[1], z0 - 0.9 * k), col("rim" + c, c)); b.add(new THREE.CircleGeometry(GR, 32).translate(h[0], h[1], z0 - 5.9), col("deep" + i, i)); }
    for (const z of [1.2, 3.6]) b.add(new THREE.TorusGeometry(4.4, 0.36, 18, 60, Math.PI).translate(X, -0.1, z), flesh("rib", "#f7b0a4")); for (const s of [-1, 1]) for (let k = 0; k < 3; k++) b.add(new THREE.SphereGeometry(1, 24, 16).scale(0.9 - 0.12 * k, 0.55 + 0.2 * (k % 2), 0.8).translate(X + s * (3.6 + 0.5 * k), 0, -0.7 + 1.3 * k), flesh("rib", "#f7b0a4"));
    // signs
    for (const [h, t, c] of [[FOOD, "FOOD", "#f5c22e"], [AIR, "AIR", "#9fe0f5"]] as [V3, string, string][]) { box(b, wood(), h[0] - 0.62, 2.42, z0 + 0.02, h[0] + 0.62, 2.96, z0 + 0.1); b.add(quad(V(h[0] - 0.56, 2.47, z0 + 0.105), V(h[0] + 0.56, 2.47, z0 + 0.105), V(h[0] + 0.56, 2.91, z0 + 0.105), V(h[0] - 0.56, 2.91, z0 + 0.105)), this.letters(t, 1.12, 0.44, c, "#241726", t)); }
    // food waiting at its own gate: a pea, a tomato, a donut
    b.add(new THREE.SphereGeometry(0.2, 22, 16).translate(X - 2.05, 0.2, -0.75), col("pea", "#7ac043")); b.add(new THREE.SphereGeometry(0.3, 26, 18).scale(1, 0.86, 1).translate(X - 1.45, 0.26, -0.55), col("apple", "#d8453e")); b.add(new THREE.ConeGeometry(0.1, 0.07, 6).translate(X - 1.45, 0.55, -0.55), col("pea", "#7ac043")); b.add(new THREE.TorusGeometry(0.2, 0.12, 16, 32).rotateX(Math.PI / 2 - 0.2).translate(X - 2.65, 0.14, -0.3), col("dough", "#e0a060")); b.build(G0);
    const cap = grp(G0, (q) => this.cap(q, GR * 0.93, 1.9, GR * 0.27)), inner = cap.children; void inner;
    const lit = new THREE.Mesh(new THREE.CircleGeometry(GR * 0.27, 40), glow(1.6, 2.1, 2.3)); lit.layers.set(NOINK); G0.add(lit);
    this.pose.gate = (f) => {
      const c = capFly(f), k = holeLit(f), th = f > PLUG ? 0.035 * Math.exp(-(f - PLUG) / 7) * Math.sin((f - PLUG) * 1.5) : 0; cap.visible = f > PLUG - 27; cap.position.set(...c.p); cap.rotation.set(Math.PI / 2 + c.rx + th, 0, c.ry + th); cap.translateY(-1.9);
      lit.position.set(AIR[0], AIR[1], c.p[2] - 0.2); lit.visible = f > PLUG + 6 && k > 0.02; lit.scale.setScalar(Math.max(0.01, k));
      this.lamps.gate = [[FOOD[0], 2.6, 1.0, 4.2], [AIR[0], 2.4, 1.6, 4.4], [X, 3.0, 4.5, 6.5], [AIR[0], AIR[1], 0.2, 0.2 + 2.2 * k * +(f > PLUG)]]; this.lampCol.gate = [1.35, 0.95, 0.8];
    };
  }

  /** the test lab at night: cap in a clamp, a hose, eight bottles; round the corner the doctor's room */
  private buildLab() {
    const X = SET_X.lab, G0 = this.sets.lab, b = new Batch(), H = 5.2, zb = -2.2, wl = lam("lbW", () => ({ map: panelTex("lbW", "#6f8fae", "#54708f", "#9ab6cc") })), wd = lam("lbD", () => ({ map: panelTex("lbD", "#9ac0b0", "#78a090", "#c0dccc") })), wt = col("winN", "#e6dcd0"), xs = X + 2.75;
    ground(b, lam("lbF", () => ({ map: tileTex("lbF", "#c6c9da", "#8f94b4") })), X - 7, X + 10, zb, 8, 2.4); const w1 = [[X - 3.4, 1.3, X - 2.0, 3.2]], w2 = [[X + 5.3, 1.3, X + 6.7, 3.2]]; this.holed(b, wl, X - 7, xs, H, zb, w1, 1.8); this.holed(b, wd, xs, X + 10, H, zb, w2, 1.8); for (const w of [...w1, ...w2]) { this.frame(b, wt, w[0], w[1], w[2], w[3], zb, 0.09, 0.1); box(b, wt, (w[0] + w[2]) / 2 - 0.025, w[1], zb, (w[0] + w[2]) / 2 + 0.025, w[3], zb + 0.05); box(b, wt, w[0], 2.2, zb, w[2], 2.25, zb + 0.05); }
    box(b, wt, X - 7, 0, zb, X + 10, 0.2, zb + 0.06); box(b, wt, xs - 0.1, 0, zb, xs + 0.1, H, zb + 0.5);
    // bench
    const tp = col("benT", "#e9e4ee"), bd = lam("benB", () => ({ map: panelTex("benB", "#5a7a9c", "#46627f", "#7f9fbc") })); box(b, tp, X - 2.2, BENCH - 0.07, -0.55, X + 2.05, BENCH, 0.25); box(b, bd, X - 2.12, 0, -0.5, X + 1.97, BENCH - 0.07, 0.17, 0.8);
    // the clamp with the cap, the fan box, the hose
    const cl = col("iron", "#4d4f5c"), cx = X - 1.55; cyl(b, cl, cx, BENCH, -0.32, 0.13, 0.03, 24); cyl(b, cl, cx, BENCH, -0.32, 0.018, 0.3, 12); box(b, cl, cx - 0.02, BENCH + 0.2, -0.34, cx + 0.02, BENCH + 0.24, -0.08); b.add(new THREE.TorusGeometry(0.115, 0.02, 10, 28).rotateY(Math.PI / 2).translate(cx, BENCH + 0.22, 0.0), cl);
    box(b, bd, X - 2.12, BENCH, -0.25, X - 1.88, BENCH + 0.42, 0.18, 0.6); b.add(new THREE.CylinderGeometry(0.1, 0.1, 0.06, 28).rotateZ(Math.PI / 2).translate(X - 1.86, BENCH + 0.22, 0), cl);
    { let p = V(X - 1.27, BENCH + 0.22, 0); const E = V(BOTX[0], BENCH + 0.62, -0.05); for (let i = 1; i <= 16; i++) { const t = i / 16, q = p.clone().set(lerp(X - 1.27, E.x, t), lerp(BENCH + 0.22, E.y, t) + 0.1 * Math.sin(Math.PI * t), lerp(0, E.z, t)); b.add(rod(p, q, 0.028), col("hose", "#e0a83c")); p = q; } }
    for (let i = 0; i < 8; i++) { cyl(b, col("cork", "#c08a5c"), BOTX[i], BENCH + 0.5, -0.05, 0.055, 0.09, 18); if (i < 7) { const m = V((BOTX[i] + BOTX[i + 1]) / 2, BENCH + 0.66, -0.05); b.add(rod(V(BOTX[i], BENCH + 0.58, -0.05), m, 0.018), col("hose", "#e0a83c")); b.add(rod(m, V(BOTX[i + 1], BENCH + 0.58, -0.05), 0.018), col("hose", "#e0a83c")); } }
    // big display
    box(b, col("disB", "#33344a"), X - 0.6, 2.2, zb, X + 1.2, 2.9, zb + 0.12);
    // doctor's corner: couch, cabinet, cross, tray table
    box(b, wt, DOC + 1.55, 0, zb + 0.1, DOC + 2.4, 1.3, zb + 0.6); for (const y of [0.35, 0.85]) box(b, col("cabG", "#a8c8bc"), DOC + 1.6, y, zb + 0.6, DOC + 2.35, y + 0.4, zb + 0.62); box(b, wt, DOC - 0.2, 0.74, -0.25, DOC + 0.42, 0.78, 0.15); cyl(b, cl, DOC + 0.11, 0, -0.05, 0.03, 0.74, 12); cyl(b, cl, DOC + 0.11, 0, -0.05, 0.18, 0.03, 24); pot(b, DOC - 1.35, -1.6, 1.1, "#e8798c"); b.build(G0);
    const cr = grp(G0, () => {}); for (const [w, h] of [[0.62, 0.2], [0.2, 0.62]]) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.06), glow(0.35, 1.7, 0.95)); m.position.set(DOC + 0.1, 2.55, zb + 0.06); cr.add(m); }
    const cap = grp(G0, (q) => this.cap(q, 0.1, 0.36, 0.036)); cap.rotation.z = -Math.PI / 2; cap.position.set(X - 1.68, BENCH + 0.22, 0);
    const dim = col("glassD", "#8fa6c8"), bots = BOTX.map((x) => { const m: THREE.Mesh = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [0.13, 0], [0.142, 0.02], [0.142, 0.32], [0.12, 0.39], [0.05, 0.44], [0.05, 0.51]].map(([p, q]) => new THREE.Vector2(p, q)), 32), dim); m.position.set(x, BENCH, -0.05); m.castShadow = true; G0.add(m); return m; }), on = bots.map(() => glow(0.42, 1.25, 1.5));
    const dT = (n: number) => ctex("dis" + n, 1024, 384, (g) => { g.fillStyle = "#1d1f36"; g.fillRect(0, 0, 1024, 384); g.fillStyle = "#fff"; g.font = "900 270px 'DejaVu Sans', Arial, sans-serif"; g.textBaseline = "middle"; g.textAlign = "center"; g.fillText(String(n), 200, 205); g.font = "900 150px 'DejaVu Sans', Arial, sans-serif"; g.fillText("L / min", 650, 215); });
    const dm = new THREE.MeshBasicMaterial({ map: dT(0), color: new THREE.Color(1.15, 1.9, 1.7) }), dis = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 0.61), dm); dis.position.set(X + 0.3, 2.55, zb + 0.125); G0.add(dis);
    this.pose.lab = (f) => {
      let n = 0; bots.forEach((m, i) => { const t = fillAt(i), o = f >= t; if (o) n++; (m as THREE.Mesh).material = o ? on[i] : dim; const k = o ? Math.exp(-(f - t) / 5) * Math.sin((f - t) * 0.9) * 0.1 : 0; m.scale.set(1 + k, 1 - k, 1 + k); }); dm.map = dT(n); cap.rotation.x = f * 0.02;
      this.lamps.lab = [[X - 1.4, 2.4, 1.6, 4.2], [X + 1.4, 2.4, 1.8, 4.2], [DOC, 2.6, 1.8, 4.8], [lerp(BOTX[0], BOTX[7], n / 8), BENCH + 0.3, 0.6, 0.3 + 0.18 * n]]; this.lampCol.lab = [1.2, 0.95, 0.72];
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
    const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light];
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

