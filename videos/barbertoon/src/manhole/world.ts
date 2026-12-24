// The manhole world: painted 3D places (built when first needed): street with three open holes, tunnel below, a town at night.
// update(id, f, camera) poses everything for shot `id` at frame f.
import * as THREE from "three";
import { Batch, boxGeo, V, lam, house, prop, quad, Kit } from "./build";
import { rep, ctex, rng, planksHD, beamHD, stoneHD, cobbleHD, grassHD, cloudHD } from "./paint";
import { LIGHTS, LOOK, LightPreset } from "./lights";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Pool, Actor, Fx, stage } from "./cast";
import { FPS, SHOTS, C, camAt, V3, ShotDef, SET_X, SetName, seg, pop, LidPose, LR, HR, TH, SQ, HOLE, SHOLE, HOLE2, SHAFT, SLAM, VALVE, TRI, roundLid, squareLid, slamLid, ropeHand } from "./story";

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
  private sets = Object.fromEntries((["street", "under", "town"] as SetName[]).map((k) => [k, new THREE.Group()])) as Record<SetName, THREE.Group>;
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
    ({ street: () => this.buildStreet(), under: () => this.buildUnder(), town: () => this.buildTown() })[s]();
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

  // ---------------- the lids: group origin = centre, flat when unrotated; pose(tilt, yaw, spin) ----------------
  private lid(G0: THREE.Object3D, kind: "round" | "square") {
    const G = new THREE.Group(), iron = lam("lidI", () => ({ map: stainTex("lidI", ["#7d8494", "rgba(255,255,255,0.16)", "rgba(40,36,60,0.14)"]) })), dk = col("lidD", "#4b4f60"), lt = col("lidL", "#a3aaba");
    const g = grp(G, (b) => {
      if (kind === "round") {
        b.add(new THREE.CylinderGeometry(LR, LR, 2 * TH, 64), iron);
        for (const s of [-1, 1]) {
          for (const r of [LR - 0.035, LR * 0.62]) b.add(new THREE.TorusGeometry(r, 0.02, 8, 64).rotateX(Math.PI / 2).translate(0, s * TH, 0), lt);
          for (let i = 0; i < 12; i++) { const a = (i * Math.PI) / 6; b.add(boxGeo(V(-0.028, 0, -0.045), V(0.028, 0.02, 0.045), 0, true), lt, M4(0.4 * LR * 1.98 * Math.sin(a), s > 0 ? TH : -TH - 0.02, 0.4 * LR * 1.98 * Math.cos(a), a)); }
          for (let i = 0; i < 6; i++) { const a = (i * Math.PI) / 3; b.add(boxGeo(V(-0.022, 0, 0.09), V(0.022, 0.02, 0.29), 0, true), lt, M4(0, s > 0 ? TH : -TH - 0.02, 0, a)); }
          b.add(new THREE.CylinderGeometry(0.075, 0.075, 0.03, 28).translate(0, s * TH, 0), lt); for (const q of [-1, 1]) b.add(new THREE.CylinderGeometry(0.028, 0.028, 0.012, 16).translate(q * 0.23, s * (TH + 0.004), 0.12 * q), dk);
        }
      } else {
        b.add(boxGeo(V(-SQ, -TH, -SQ), V(SQ, TH, SQ), 0, true), iron);
        for (const s of [-1, 1]) { const y0 = s > 0 ? TH : -TH - 0.02, y1 = y0 + 0.02; for (const q of [-1, 1]) { box(b, lt, Math.min(q * (SQ - 0.05), q * SQ), y0, -SQ, Math.max(q * (SQ - 0.05), q * SQ), y1, SQ); box(b, lt, -SQ, y0, Math.min(q * (SQ - 0.05), q * SQ), SQ, y1, Math.max(q * (SQ - 0.05), q * SQ)); } for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) box(b, lt, -0.33 + i * 0.18, y0, -0.33 + j * 0.18, -0.21 + i * 0.18, y1, -0.21 + j * 0.18); }
      }
    });
    G.rotation.order = "YXZ"; G0.add(G);
    return (l: LidPose) => { G.position.set(...l.p); G.rotation.set(l.tilt, l.yaw, 0); g.rotation.y = l.spin; };
  }
  /** road surface at y = 0 with round / square holes, each with an iron rim and a brick shaft */
  private road(b: Batch, m: THREE.Material, X: number, x0: number, x1: number, z0: number, z1: number, holes: { p: V3; sq?: boolean }[], tile = 3) {
    const sh = new THREE.Shape([[x0, -z1], [x1, -z1], [x1, -z0], [x0, -z0]].map(([x, y]) => new THREE.Vector2(x, y))), rim = col("rimI", "#5a5f70"), br = lam("shaftB", () => ({ map: rep(brickTex(), 4, 3), side: THREE.DoubleSide }));
    for (const h of holes) {
      const p = new THREE.Path(), [hx, , hz] = h.p; if (h.sq) { p.moveTo(hx - SQ + 0.04, -hz - SQ + 0.04); p.lineTo(hx - SQ + 0.04, -hz + SQ - 0.04); p.lineTo(hx + SQ - 0.04, -hz + SQ - 0.04); p.lineTo(hx + SQ - 0.04, -hz - SQ + 0.04); p.closePath(); } else p.absarc(hx, -hz, HR, 0, Math.PI * 2, true); sh.holes.push(p);
      if (h.sq) { const w = SQ - 0.04, o = SQ + 0.1; for (const s of [-1, 1]) { box(b, rim, X + hx + Math.min(s * w, s * o), 0, hz - o, X + hx + Math.max(s * w, s * o), 0.018, hz + o); box(b, rim, X + hx - w, 0, hz + Math.min(s * w, s * o), X + hx + w, 0.018, hz + Math.max(s * w, s * o)); } b.add(new THREE.CylinderGeometry(w * Math.SQRT2, w * Math.SQRT2, 6, 4, 1, true).rotateY(Math.PI / 4).translate(X + hx, -3, hz), br); box(b, col("deepS", "#241d38"), X + hx - 1, -6.1, hz - 1, X + hx + 1, -6, hz + 1); }
      else { b.add(new THREE.RingGeometry(HR, HR + 0.13, 56).rotateX(-Math.PI / 2).translate(X + hx, 0.016, hz), rim); b.add(new THREE.CylinderGeometry(HR, HR, 6, 48, 1, true).translate(X + hx, -3, hz), br); b.add(new THREE.CircleGeometry(HR, 32).rotateX(-Math.PI / 2).translate(X + hx, -5.95, hz), col("deepS", "#241d38")); }
    }
    const g = new THREE.ShapeGeometry(sh, 48), p = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / tile, p.getY(i) / tile); b.add(g.rotateX(-Math.PI / 2).translate(X, 0, 0), m);
  }
  private asphalt() { return lam("asph", () => ({ map: ctex("asph", 1024, 1024, (g, r) => { g.fillStyle = "#a9a7b0"; g.fillRect(0, 0, 1024, 1024); blotches(g, r, 1024, 1024, 60, ["rgba(255,250,240,0.16)", "rgba(70,60,90,0.12)"], 50, 190); for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? "rgba(255,255,255,0.18)" : "rgba(60,50,80,0.16)"; g.beginPath(); g.ellipse(r() * 1024, r() * 1024, 2 + r() * 5, 1.5 + r() * 3, r() * 3, 0, 7); g.fill(); } g.strokeStyle = "rgba(60,50,80,0.35)"; g.lineWidth = 4; g.lineCap = "round"; for (let i = 0; i < 5; i++) { let x = r() * 1024, y = r() * 1024; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 5; k++) { x += (r() - 0.3) * 70; y += (r() - 0.5) * 60; g.lineTo(x, y); } g.stroke(); } }) })); }
  private pavement(b: Batch, X: number, x0: number, x1: number, z0: number, z1: number) { const m = lam("pave", () => ({ map: stoneHD("pave", ["#e2d6c4", "#d6c8b6", "#eadfce", "#ccbda8"]) })), k = col("kerb", "#cfc3b2"); ground(b, m, X + x0, X + x1, z0, z1 - 0.18, 2.4, 0.13); box(b, k, X + x0, 0, z1 - 0.18, X + x1, 0.14, z1); }
  /** striped shop awning + big window on a house front */
  private shop(b: Batch, x: number, z: number, w: number, c: string) {
    const st = lam("awn" + c, () => ({ map: ctex("awn" + c, 256, 128, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#f6efe2" : c; g.fillRect(i * 32, 0, 32, 128); } }), side: THREE.DoubleSide }));
    b.add(quad(V(x - w / 2, 2.45, z + 1.0), V(x + w / 2, 2.45, z + 1.0), V(x + w / 2, 3.05, z + 0.04), V(x - w / 2, 3.05, z + 0.04)), st); b.add(quad(V(x - w / 2, 2.22, z + 1.0), V(x + w / 2, 2.22, z + 1.0), V(x + w / 2, 2.45, z + 1.0), V(x - w / 2, 2.45, z + 1.0)), st);
    const fr = col("shF" + c, c); box(b, fr, x - w / 2 + 0.1, 0.3, z, x + w / 2 - 0.1, 2.45, z + 0.08); box(b, col("shG", "#a9cfe0"), x - w / 2 + 0.25, 0.75, z + 0.08, x + w / 2 - 0.25, 2.25, z + 0.1); box(b, fr, x - 0.04, 0.75, z + 0.1, x + 0.04, 2.25, z + 0.13);
  }

  /** the street: road with three open holes, pavement, houses, trees; by day and at sunset */
  private buildStreet() {
    const G0 = this.sets.street, b = new Batch();
    this.road(b, this.asphalt(), 0, -16, 16, -2.3, 9, [{ p: HOLE }, { p: SHOLE, sq: true }, { p: HOLE2 }]); this.pavement(b, 0, -16, 16, -4.6, -2.3); ground(b, col("lawn", "#a9c480"), -60, 60, -60, -4.5, 6, -0.02);
    for (let i = -5; i < 6; i++) { const m = col("stripe", "#f3ead6"); b.add(quad(V(i * 2.6 - 0.75, 0.008, 2.55), V(i * 2.6 + 0.75, 0.008, 2.55), V(i * 2.6 + 0.75, 0.008, 2.35), V(i * 2.6 - 0.75, 0.008, 2.35)), m); }
    [[-14.6, 7, 5.6, 1], [-7.4, 6.6, 5.6, 0], [-0.4, 6.8, 5.6, 6], [6.6, 6.6, 5.6, 3], [13.8, 7, 5.6, 2]].forEach(([x, w, h, s]) => house(b, x, -8.7, 0, w, 8, h, s, 0.1));
    this.shop(b, 1.55, -4.68, 1.9, "#d2574c"); this.shop(b, 5.0, -4.68, 1.9, "#3f8f86"); this.shop(b, -5.6, -4.68, 1.9, "#e0a83c");
    for (const [x, c] of [[-1.9, "#e8798c"], [2.95, "#f5c22e"], [-4.2, "#f0a04a"], [6.4, "#e8798c"]] as [number, string][]) pot(b, x, -3.9, 1.15, c, 0.13);
    for (const [x, z, h, n] of [[-10.9, -5.6, 5.6, "tree_default"], [10.2, -5.4, 5.4, "tree_default"], [-3.9, -14, 8, "tree_default"], [3.1, -14, 8, "tree_default"]] as [number, number, number, string][]) prop(b, {} as Kit, n, x, 0, z, h);
    // a hydrant and two cones by the holes
    { const c = col("hyd", "#d8453e"); cyl(b, c, 1.75, 0.13, -2.75, 0.13, 0.48, 18); b.add(new THREE.SphereGeometry(0.14, 18, 12).scale(1, 0.8, 1).translate(1.75, 0.62, -2.75), c); cyl(b, c, 1.75, 0.13, -2.75, 0.18, 0.06, 18); b.add(new THREE.CylinderGeometry(0.06, 0.06, 0.4, 14).rotateZ(Math.PI / 2).translate(1.75, 0.45, -2.75), c); }
    for (const [x, z] of [[-1.05, -1.35], [4.45, -1.3], [2.2, -1.5], [-4.5, -1.3], [-2.35, -1.6]]) { box(b, col("coneB", "#e8762e"), x - 0.17, 0, z - 0.17, x + 0.17, 0.04, z + 0.17); b.add(new THREE.CylinderGeometry(0.03, 0.13, 0.5, 20).translate(x, 0.29, z), col("coneB", "#e8762e")); b.add(new THREE.CylinderGeometry(0.069, 0.093, 0.12, 20).translate(x, 0.33, z), col("coneW", "#f6efe2")); }
    lampPost(b, G0, -2.9, -2.7, 3.2, false); lampPost(b, G0, 7.6, -2.7, 3.2, false); b.build(G0);
    const r = this.lid(G0, "round"), s = this.lid(G0, "square"), rope = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 1, 10), col("ropeM", "#d9b06a")); rope.castShadow = true; G0.add(rope);
    this.pose.street = (f) => {
      const id = this.shot, L = roundLid(id, f); r(L); s(id === 3 ? { p: [SHOLE[0], SQ, -0.62], tilt: Math.PI / 2, yaw: 0, spin: 0 } : squareLid(id === 6 ? 0 : f));
      rope.visible = id === 3 && f > C.weigh - 8 && f < C.but - 6; if (rope.visible) { const a = V(L.p[0], L.p[1] + TH, L.p[2]), k = seg(f, C.carrying + 9, C.carrying + 14), e = V(...ropeHand(f)).lerp(V(0.42, 0.09, 0.3), k).lerp(a, seg(f, C.but - 10, C.but - 6)); rope.position.copy(a).add(e).multiplyScalar(0.5); rope.scale.y = a.distanceTo(e); rope.quaternion.setFromUnitVectors(V(0, 1, 0), e.sub(a).normalize()); }
      this.lamps.street = [[0, 2.4, 2, 4]]; this.lampCol.street = id === 3 ? [0.5, 0.34, 0.24] : [0.22, 0.2, 0.16];
    };
  }

  /** under the street: a round brick tunnel with a walkway, pipes, a ladder and the shaft up to the street */
  private buildUnder() {
    const X = SET_X.under, G0 = this.sets.under, b = new Batch(), zb = -1.9, H = 3.3, wall = lam("tunB", () => ({ map: brickTex("#9a7f92", "#6d5a78") })), dkb = lam("tunD", () => ({ map: rep(brickTex("#7d6c8c", "#5b4e70"), 1, 1), side: THREE.DoubleSide }));
    // back wall, floor, water channel in front
    b.add(quad(V(X - 7, 0, zb), V(X + 7, 0, zb), V(X + 7, H + 0.4, zb), V(X - 7, H + 0.4, zb), 7, 1.85), wall); ground(b, lam("tunF", () => ({ map: stoneHD("tunF", ["#a59bb0", "#978da6", "#b0a6ba", "#8b819b"]) })), X - 7, X + 7, zb, 1.1, 2.4); box(b, col("tunK", "#8a809c"), X - 7, -0.5, 1.1, X + 7, 0.02, 1.25); ground(b, col("sewW", "#4f8fa6"), X - 7, X + 7, 1.25, 9, 3, -0.22);
    for (let i = -3; i <= 3; i++) if (i) b.add(boxGeo(V(-0.22, 0, 0), V(0.22, H + 0.3, 0.28), 1, true), dkb, M4(X + i * 2.05 + 0.1, 0, zb));
    // ceiling with the shaft opening; two rims: square for the first visit, round for the second
    { const [sx, , sz] = SHAFT, w = 0.62, c = lam("tunC", () => ({ map: rep(brickTex("#7d6c8c", "#5b4e70"), 1, 1), side: THREE.DoubleSide })); for (const [x0, x1, z0, z1] of [[X - 7, sx - w, zb, 7], [sx + w, X + 7, zb, 7], [sx - w, sx + w, zb, sz - w], [sx - w, sx + w, sz + w, 7]]) b.add(boxGeo(V(x0, H, z0), V(x1, H + 0.3, z1), 1.6, true), c);
      for (const [x0, x1, z0, z1] of [[sx - w - 0.1, sx - w, sz - w, sz + w], [sx + w, sx + w + 0.1, sz - w, sz + w], [sx - w, sx + w, sz - w - 0.1, sz - w]]) box(b, dkb, x0, H, z0, x1, H + 3.2, z1, 1.6); }
    // pipes, valve, ladder, lamps
    const pm = col("pipeG", "#6fa08c"), pr = col("pipeR", "#c9765a"), rod2 = (y: number, r: number, m: THREE.Material, z: number) => { b.add(new THREE.CylinderGeometry(r, r, 14, 24).rotateZ(Math.PI / 2).translate(X, y, z), m); for (let i = -3; i <= 3; i++) b.add(new THREE.CylinderGeometry(r * 1.25, r * 1.25, 0.12, 24).rotateZ(Math.PI / 2).translate(X + i * 2.05 + 1.1, y, z), m); }; rod2(2.72, 0.13, pm, zb + 0.42); rod2(0.95, 0.09, pr, zb + 0.4);
    b.add(new THREE.CylinderGeometry(0.09, 0.09, 1.7, 20).translate(X + 1.45, 1.8, zb + 0.42), pr);
    { const lx = SHAFT[0], lz = SHAFT[2] - 0.5, m = col("iron", "#4d4f5c"); for (const s of [-0.22, 0.22]) b.add(rod(V(lx + s, 0.02, lz - 0.35), V(lx + s, H + 3, lz), 0.026), m); for (let i = 0; i < 18; i++) { const y = 0.3 + i * 0.33, t = y / (H + 3); b.add(rod(V(lx - 0.22, y, lz - 0.35 * (1 - t)), V(lx + 0.22, y, lz - 0.35 * (1 - t)), 0.02), m); } }
    for (const x of [-2.6, 2.35]) { box(b, col("iron", "#4d4f5c"), X + x - 0.1, 2.05, zb, X + x + 0.1, 2.45, zb + 0.1); }
    box(b, col("tbox", "#d8453e"), X + 1.15, 0, -0.5, X + 1.65, 0.26, -0.2); box(b, col("iron", "#4d4f5c"), X + 1.3, 0.26, -0.37, X + 1.5, 0.32, -0.33); b.build(G0);
    for (const x of [-2.6, 2.35]) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.13, 20, 14), glow(2.6, 1.7, 0.8)); m.position.set(X + x, 2.25, zb + 0.2); G0.add(m); }
    const valve = grp(G0, (q) => { q.add(new THREE.TorusGeometry(0.15, 0.028, 10, 32), col("valv", "#e0a83c")); for (const a of [0, Math.PI / 2]) q.add(boxGeo(V(-0.15, -0.018, -0.015), V(0.15, 0.018, 0.015)).rotateZ(a), col("valv", "#e0a83c")); q.add(new THREE.CylinderGeometry(0.03, 0.03, 0.3, 12).rotateX(Math.PI / 2).translate(0, 0, -0.15), col("valv", "#e0a83c")); }); valve.position.set(...VALVE);
    // daylight: sky disc at the top of the shaft, a soft beam and a pool on the floor
    const sq = new THREE.Mesh(new THREE.PlaneGeometry(1.24, 1.24), glow(1.5, 1.9, 2.4)); sq.rotation.x = Math.PI / 2; sq.position.set(SHAFT[0], H + 3.1, SHAFT[2]); G0.add(sq);
    const beamM = (a: number) => new THREE.MeshBasicMaterial({ map: ctex("beamT", 64, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 64, 256); const h = g.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, "rgba(0,0,0,1)"); h.addColorStop(0.25, "rgba(0,0,0,0)"); h.addColorStop(0.75, "rgba(0,0,0,0)"); h.addColorStop(1, "rgba(0,0,0,1)"); g.globalCompositeOperation = "destination-out"; g.fillStyle = h; g.fillRect(0, 0, 64, 256); }), color: "#cfe4ff", transparent: true, opacity: a, depthWrite: false, fog: false });
    const beam = new THREE.Mesh(new THREE.PlaneGeometry(1.3, H + 0.2), beamM(0.3)); beam.position.set(SHAFT[0], H / 2 + 0.1, SHAFT[2]); beam.layers.set(NOINK); beam.renderOrder = 0.4; G0.add(beam);
    const rays = [-0.23, 0.0, 0.23].map((x) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.09, H), beamM(0.4)); m.position.set(SHAFT[0] + x, H / 2 + 0.15, SHAFT[2] + 0.1 * x); m.layers.set(NOINK); m.renderOrder = 0.4; G0.add(m); return m; });
    // second visit: the round lid sits in a round iron ring at the shaft's mouth
    const plug = grp(G0, (q) => { const s = new THREE.Shape([[-0.64, -0.64], [0.64, -0.64], [0.64, 0.64], [-0.64, 0.64]].map(([x, y]) => new THREE.Vector2(x, y))), p = new THREE.Path(); p.absarc(0, 0, HR, 0, Math.PI * 2, true); s.holes.push(p); q.add(new THREE.ShapeGeometry(s, 48).rotateX(Math.PI / 2), col("plugS", "#8a809c")); q.add(new THREE.TorusGeometry(HR + 0.02, 0.045, 12, 56).rotateX(Math.PI / 2), col("rimI2", "#d9a24a")); }); plug.position.set(SHAFT[0], H - 0.01, SHAFT[2]);
    const ps = [[-0.23, -0.12], [0.23, 0.12], [0, 0.3], [0, -0.3]].map(([x, z]) => { const m = new THREE.Mesh(new THREE.CircleGeometry(0.036, 18).rotateX(Math.PI / 2), glow(2.4, 2.6, 2.9)); m.position.set(SHAFT[0] + x, H + 0.02, SHAFT[2] + z); G0.add(m); return m; });
    const s = this.lid(G0, "square"), r = this.lid(G0, "round");
    this.pose.under = (f) => {
      const two = this.shot === 5, L = slamLid(f); s(two ? { ...L, p: [X - 90, 0, 0] } : L); r({ p: [SHAFT[0], two ? H + 0.07 + 0.012 * Math.abs(Math.sin(f * 0.5)) * +(f > C.stay && f < C.there + 8) : -50, SHAFT[2]], tilt: 0, yaw: 0, spin: 0.4 });
      sq.visible = !two; plug.visible = two; ps.forEach((m) => (m.visible = two)); rays.forEach((m) => (m.visible = two)); beam.visible = !two; (beam.material as THREE.MeshBasicMaterial).opacity = 0.3 * (1 - 0.55 * seg(f, SLAM - 26, SLAM - 8) * (1 - seg(f, SLAM - 2, SLAM + 4)));
      valve.rotation.z = f < SLAM ? -f * 0.12 : -SLAM * 0.12;
      this.lamps.under = [[X - 2.6, 2.2, -1.2, 4.2], [X + 2.3, 2.2, -1.0, 4.4], [SHAFT[0], two ? 2.9 : 2.2, SHAFT[2] + 0.4, two ? 1.6 : 2.8], [X + 0.5, 1.9, 2.4, 4.2]]; this.lampCol.under = [1.35, 0.98, 0.66];
    };
  }

  /** the other town at night: houses with lit windows, lamps, triangular lids pointing the way the water runs */
  private buildTown() {
    const X = SET_X.town, G0 = this.sets.town, b = new Batch(), r = rng(5);
    this.road(b, this.asphalt(), X, -14, 16, -2.6, 9, []); this.pavement(b, X, -14, 16, -5, -2.6); ground(b, col("lawn", "#a9c480"), X - 60, X + 60, -60, -4.9, 6, -0.02);
    [[-10.5, 6.6, 5.6, 7], [-3.4, 6.8, 5.6, 4], [3.8, 6.6, 5.6, 5], [11, 6.8, 5.6, 0]].forEach(([x, w, h, s]) => house(b, X + x, -9.1, 0, w, 8, h, s, 0.1));
    // glowing windows over the painted ones
    const wm = new THREE.MeshBasicMaterial({ map: winGlow(), color: new THREE.Color(1.55, 1.35, 1.0) }), n3 = 3; for (const [x, w] of [[-10.5, 6.6], [-3.4, 6.8], [3.8, 6.6], [11, 6.8]]) for (let fl = 0; fl < 2; fl++) for (let i = 0; i < n3; i++) { if ((fl === 0 && i === 1) || r() < 0.28) continue; const m = new THREE.Mesh(new THREE.PlaneGeometry(0.86, 1.28), wm); m.position.set(X + x - w / 2 + ((i + 0.5) / n3) * w, 0.1 + fl * 2.8 + 1.55, -5.04); G0.add(m); }
    for (const x of [-5.2, 0.9, 6.6]) lampPost(b, G0, X + x, -2.95, 3.1, true); for (const [x, c] of [[-1.6, "#e8798c"], [2.6, "#f5c22e"]] as [number, string][]) pot(b, X + x, -4.2, 1.15, c, 0.13);
    // town sign
    { const m = wood(); for (const s of [-0.62, 0.62]) box(b, m, X - 1.0 + s - 0.05, 0.13, -2.95, X - 1.0 + s + 0.05, 2.35, -2.85); box(b, m, X - 1.85, 1.62, -2.86, X - 0.15, 2.36, -2.8); b.add(quad(V(X - 1.79, 1.67, -2.795), V(X - 0.21, 1.67, -2.795), V(X - 0.21, 2.31, -2.795), V(X - 1.79, 2.31, -2.795)), new THREE.MeshBasicMaterial({ map: ctex("townS", 512, 208, (g) => { g.fillStyle = "#2f7d64"; g.fillRect(0, 0, 512, 208); g.strokeStyle = "#f3ead6"; g.lineWidth = 10; g.strokeRect(14, 14, 484, 180); g.fillStyle = "#f3ead6"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = "900 62px 'DejaVu Sans', Arial, sans-serif"; g.fillText("NEW", 256, 70); g.font = "900 58px 'DejaVu Sans', Arial, sans-serif"; g.fillText("HAMPSHIRE", 256, 142, 440); }), color: new THREE.Color(0.9, 0.9, 0.95) })); }
    // the triangular lids, each in a rim
    const T = (s: number) => { const t = new THREE.Shape(); for (let i = 0; i < 3; i++) { const a = (i * 2 * Math.PI) / 3; if (i) t.lineTo(s * Math.cos(a), s * Math.sin(a)); else t.moveTo(s, 0); } t.closePath(); return t; }, iron = lam("lidI", () => ({ map: stainTex("lidI", ["#7d8494", "rgba(255,255,255,0.16)", "rgba(40,36,60,0.14)"]) })), lt = col("lidL", "#a3aaba"), slab = (s: number, y0: number, y1: number, x: number) => new THREE.ExtrudeGeometry(T(s), { depth: y1 - y0, bevelEnabled: false }).rotateX(-Math.PI / 2).translate(x, y0, 0.1);
    for (const x of TRI) { b.add(slab(0.78, 0.0, 0.02, x), col("rimI", "#5a5f70")); b.add(slab(0.66, 0.02, 0.05, x), iron); b.add(slab(0.5, 0.05, 0.065, x), col("triL", "#e8b548")); b.add(slab(0.3, 0.065, 0.08, x), iron); } b.build(G0);
    // the water below, shown as light: chevrons running along the road
    const ch = new THREE.Shape([[-0.2, -0.2], [0.02, 0], [-0.2, 0.2], [-0.06, 0.2], [0.17, 0], [-0.06, -0.2]].map(([x, y]) => new THREE.Vector2(x, y))), cm = glow(0.35, 1.25, 1.9), cs = Array.from({ length: 24 }, () => { const m = new THREE.Mesh(new THREE.ShapeGeometry(ch).rotateX(-Math.PI / 2), cm); m.position.set(0, 0.1, 0.1); G0.add(m); return m; });
    this.pose.town = (f) => {
      const on = pop(f, C.pointing - 6, 10); cs.forEach((m, i) => { const x = -3.2 + ((i * 0.47 + Math.max(0, f - C.pointing + 6) * 0.045) % 11.28); m.position.x = X + x; m.scale.setScalar(Math.max(0.001, on)); m.visible = on > 0.02; });
      this.lamps.town = [[X - 5.2, 2.9, -2.4, 4.6], [X + 0.9, 2.9, -2.2, 5.2], [X + 6.6, 2.9, -2.4, 4.8], [X + 1.6, 0.5, 0.6, 0.2 + 3.0 * on]]; this.lampCol.town = [1.35, 0.98, 0.62];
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

