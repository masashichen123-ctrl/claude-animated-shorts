// The coin world: painted 3D places (built when first needed): street, night workshop, mint, London at night.
// update(id, f, camera) poses everything for shot `id` at frame f.
import * as THREE from "three";
import { Batch, boxGeo, V, lam, house, prop, quad, Kit } from "./build";
import { rep, ctex, rng, planksHD, beamHD, stoneHD, cobbleHD, grassHD, cloudHD } from "./paint";
import { LIGHTS, LOOK, LightPreset } from "./lights";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Pool, Actor, Fx, stage } from "./cast";
import { FPS, SHOTS, C, camAt, V3, ShotDef, SET_X, SetName, seg, pop, CoinPose, CR, CT, N119, NOLD, PENNY, quarter, XP, XM, XL, XN, TOPS, WX, BOWL, LUMP, shopCoin, shopFile, heapAt, TOPM, BAR, MR, MY, GEAR, mintTurn, mintCoin, mintRidge, mintFile, crankAt, apple } from "./story";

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
  private sets = Object.fromEntries((["street", "shop", "mint", "london"] as SetName[]).map((k) => [k, new THREE.Group()])) as Record<SetName, THREE.Group>;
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
    ({ street: () => this.buildStreet(), shop: () => this.buildShop(), mint: () => this.buildMint(), london: () => this.buildLondon() })[s]();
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

  // ---------------- coins: group origin = centre; pose(CoinPose, which ridges are there) ----------------
  private coin(G0: THREE.Object3D, kind: "quarter" | "old" | "penny", nR = 0) {
    const cu = kind === "penny", G = new THREE.Group(), S = new THREE.Group(), lit = (k: string, c: string, hi: string) => lam("coin" + k, () => ({ map: stainTex("coin" + k, [c, hi, "rgba(60,50,90,0.10)"]) }));
    const face = cu ? lit("C", "#d08a5c", "rgba(255,226,190,0.30)") : nR === NOLD ? lit("M", "#a9b9e6", "rgba(255,255,255,0.40)") : lit("S", "#c3cad8", "rgba(255,255,255,0.40)"), rim = cu ? col("coinCr", "#e8ab7c") : nR === NOLD ? col("coinMr", "#ccd9ff") : col("coinSr", "#e4e8f0"), dk = cu ? col("coinCd", "#a8643f") : col("coinSd", "#8f97ab"), edge = cu ? col("coinCe", "#c67d50") : col("coinSe", "#b4bccb"), core = col("coinK", "#c9764a");
    grp(S, (b) => {
      const clad = kind === "quarter"; if (clad) { b.add(new THREE.CylinderGeometry(CR, CR, 0.75 * CT, 119, 1, true), core); for (const s of [-1, 1]) b.add(new THREE.CylinderGeometry(CR, CR, 0.625 * CT, 119, 1, true).translate(0, s * 0.6875 * CT, 0), edge); } else b.add(new THREE.CylinderGeometry(CR, CR, 2 * CT, 96, 1, true), nR ? dk : edge);
      for (const s of [-1, 1]) {
        const flip = new THREE.Matrix4().makeRotationX(s > 0 ? -Math.PI / 2 : Math.PI / 2).multiply(new THREE.Matrix4().makeRotationZ(s > 0 ? 0 : Math.PI)).setPosition(0, s * CT, 0), put = (g: THREE.BufferGeometry, m: THREE.Material, z = 0) => b.add(g.translate(0, 0, z), m, flip);
        put(new THREE.CircleGeometry(CR, 96), face); put(new THREE.TorusGeometry(CR - 0.028, 0.022, 10, 96), rim);
        if (kind === "old") { // a crown over a row of dots
          const c = new THREE.Shape([[-0.2, -0.1], [-0.25, 0.13], [-0.12, 0.03], [0, 0.2], [0.12, 0.03], [0.25, 0.13], [0.2, -0.1]].map(([x, y]) => new THREE.Vector2(x, y))); put(new THREE.ExtrudeGeometry(c, { depth: 0.022, bevelEnabled: false }), rim); put(new THREE.PlaneGeometry(0.4, 0.05), dk, 0); b.add(new THREE.BoxGeometry(0.4, 0.055, 0.024).translate(0, -0.17, 0.012), rim, flip);
          for (const [x, y] of [[-0.25, 0.16], [0, 0.235], [0.25, 0.16]]) put(new THREE.SphereGeometry(0.03, 14, 10).translate(x, y, 0), rim, 0.01);
          for (let i = 0; i < 22; i++) { const a = (i / 22) * 6.2832; put(new THREE.SphereGeometry(0.014, 8, 6).translate(0.4 * Math.cos(a), 0.4 * Math.sin(a), 0), rim); }
        } else { // our own bean-head on the coin
          const h = new THREE.Shape(); h.absellipse(0, 0, 0.2, 0.22, 0, 6.2832, false, 0); put(new THREE.ExtrudeGeometry(h, { depth: 0.02, bevelEnabled: false, curveSegments: 40 }).translate(0, 0.02, 0), rim);
          for (const x of [-0.065, 0.065]) put(new THREE.CylinderGeometry(0.02, 0.02, 0.012, 16).rotateX(Math.PI / 2).translate(x, 0.05, 0.022), dk); put(new THREE.TorusGeometry(0.075, 0.012, 8, 24, Math.PI).rotateZ(Math.PI).translate(0, -0.02, 0.022), dk);
          for (const x of [-0.15, -0.09, -0.03, 0.03, 0.09, 0.15]) put(new THREE.ConeGeometry(0.034, 0.09, 8).translate(x, 0.255 - 1.1 * x * x, 0.012), rim);
          for (let i = 0; i < 9; i++) { const a = Math.PI * (1.2 + 0.6 * (i / 8)); put(new THREE.SphereGeometry(0.016, 8, 6).translate(0.385 * Math.cos(a), 0.385 * Math.sin(a), 0), rim); }
        }
      }
    });
    // ridges: one little bar each, so that they can be counted (and filed off)
    const rs: THREE.InstancedMesh[] = [], w = nR ? ((2 * Math.PI * CR) / nR) * 0.5 : 0, bar = (h: number, y: number, m: THREE.Material) => { const i = new THREE.InstancedMesh(new THREE.BoxGeometry(w, h, 0.03).translate(0, y, CR), m, nR); i.castShadow = false; i.receiveShadow = true; i.frustumCulled = false; S.add(i); rs.push(i); };
    if (nR) { const light = col("coinRg", "#eef1f7"); if (kind === "quarter") { bar(0.75 * CT, 0, col("coinKr", "#e39a68")); for (const s of [-1, 1]) bar(0.6 * CT, s * 0.69 * CT, light); } else bar(1.96 * CT, 0, light); }
    const m = new THREE.Matrix4(), zero = new THREE.Matrix4().makeScale(0, 0, 0), set = (vis?: (a: number) => boolean) => { for (const r of rs) { for (let i = 0; i < nR; i++) { const a = (i / nR) * 2 * Math.PI; r.setMatrixAt(i, vis && !vis(a) ? zero : m.makeRotationY(a)); } r.instanceMatrix.needsUpdate = true; } };
    set(); G.rotation.order = "YXZ"; G.add(S); G0.add(G);
    return (c: CoinPose, vis?: (a: number) => boolean) => { G.position.set(...c.p); G.rotation.set(c.tilt, c.yaw, 0); S.rotation.y = c.spin; S.scale.set(c.s, c.s, c.s); if (vis) set(vis); return G; };
  }
  /** a flat file along x: steel blade with a wooden handle at the left end; origin = middle of the blade's underside */
  private file(G0: THREE.Object3D) {
    return grp(G0, (b) => { b.add(boxGeo(V(-0.17, 0, -0.028), V(0.2, 0.022, 0.028), 0, true), col("fileS", "#6f7688")); for (let i = 0; i < 14; i++) b.add(boxGeo(V(-0.15 + i * 0.025, 0.022, -0.026), V(-0.142 + i * 0.025, 0.027, 0.026), 0, true), col("fileL", "#aab1c2")); b.add(new THREE.CylinderGeometry(0.03, 0.024, 0.17, 16).rotateZ(Math.PI / 2).translate(-0.25, 0.012, 0), col("fileH", "#c98148")); });
  }
  private asphalt() { return lam("asph", () => ({ map: ctex("asph", 1024, 1024, (g, r) => { g.fillStyle = "#a9a7b0"; g.fillRect(0, 0, 1024, 1024); blotches(g, r, 1024, 1024, 60, ["rgba(255,250,240,0.16)", "rgba(70,60,90,0.12)"], 50, 190); for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? "rgba(255,255,255,0.18)" : "rgba(60,50,80,0.16)"; g.beginPath(); g.ellipse(r() * 1024, r() * 1024, 2 + r() * 5, 1.5 + r() * 3, r() * 3, 0, 7); g.fill(); } }) })); }
  private pavement(b: Batch, X: number, x0: number, x1: number, z0: number, z1: number) { const m = lam("pave", () => ({ map: stoneHD("pave", ["#e2d6c4", "#d6c8b6", "#eadfce", "#ccbda8"]) })), k = col("kerb", "#cfc3b2"); ground(b, m, X + x0, X + x1, z0, z1 - 0.18, 2.4, 0.13); box(b, k, X + x0, 0, z1 - 0.18, X + x1, 0.14, z1); }
  private shop(b: Batch, x: number, z: number, w: number, c: string) {
    const st = lam("awn" + c, () => ({ map: ctex("awn" + c, 256, 128, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#f6efe2" : c; g.fillRect(i * 32, 0, 32, 128); } }), side: THREE.DoubleSide }));
    b.add(quad(V(x - w / 2, 2.45, z + 1.0), V(x + w / 2, 2.45, z + 1.0), V(x + w / 2, 3.05, z + 0.04), V(x - w / 2, 3.05, z + 0.04)), st); b.add(quad(V(x - w / 2, 2.22, z + 1.0), V(x + w / 2, 2.22, z + 1.0), V(x + w / 2, 2.45, z + 1.0), V(x - w / 2, 2.45, z + 1.0)), st);
    const fr = col("shF" + c, c); box(b, fr, x - w / 2 + 0.1, 0.3, z, x + w / 2 - 0.1, 2.45, z + 0.08); box(b, col("shG", "#a9cfe0"), x - w / 2 + 0.25, 0.75, z + 0.08, x + w / 2 - 0.25, 2.25, z + 0.1); box(b, fr, x - 0.04, 0.75, z + 0.1, x + 0.04, 2.25, z + 0.13);
  }
  /** the street: warm plaza stones, houses, shops, trees; the big quarter and the penny */
  private buildStreet() {
    const G0 = this.sets.street, b = new Batch();
    ground(b, lam("plaza", () => ({ map: stoneHD("plaza", ["#cdbfae", "#c2b3a2", "#d8cbb9", "#b8a997"]) })), -16, 16, -2.6, 9, 3.2); this.pavement(b, 0, -16, 16, -4.6, -2.6); ground(b, col("lawn", "#a9c480"), -60, 60, -60, -4.5, 6, -0.02);
    [[-14.2, 7, 5.6, 6], [-7.0, 6.6, 5.6, 3], [0.0, 6.8, 5.6, 2], [7.0, 6.6, 5.6, 5], [14.2, 7, 5.6, 0]].forEach(([x, w, h, s]) => house(b, x, -8.7, 0, w, 8, h, s, 0.1));
    this.shop(b, -1.7, -4.68, 1.9, "#3f8f86"); this.shop(b, 1.9, -4.68, 1.9, "#e0a83c"); this.shop(b, -5.3, -4.68, 1.9, "#d2574c");
    for (const [x, c] of [[-0.5, "#e8798c"], [3.3, "#f5c22e"], [-3.75, "#f0a04a"], [-6.6, "#e8798c"]] as [number, string][]) pot(b, x, -3.9, 1.15, c, 0.13);
    for (const [x, z, h] of [[-10.6, -5.6, 5.6], [10.6, -5.4, 5.4], [-3.5, -14, 8], [3.5, -14, 8]]) prop(b, {} as Kit, "tree_default", x, 0, z, h);
    { const c = col("hyd", "#d8453e"), hx = -1.25; cyl(b, c, hx, 0.13, -2.95, 0.13, 0.48, 18); b.add(new THREE.SphereGeometry(0.14, 18, 12).scale(1, 0.8, 1).translate(hx, 0.62, -2.95), c); cyl(b, c, hx, 0.13, -2.95, 0.18, 0.06, 18); b.add(new THREE.CylinderGeometry(0.06, 0.06, 0.4, 14).rotateZ(Math.PI / 2).translate(hx, 0.45, -2.95), c); }
    lampPost(b, G0, -4.4, -2.95, 3.2, false); lampPost(b, G0, 2.75, -2.95, 3.2, false); b.build(G0);
    const q = this.coin(G0, "quarter", N119), p = this.coin(G0, "penny");
    this.pose.street = (f) => { const id = this.shot; q(quarter(id, id === 6 ? 0 : f)); p({ p: PENNY, tilt: Math.PI / 2, yaw: 0.55 + 0.25 * seg(f, C.pennies - 4, C.smooth + 12), spin: 0, s: 0.785 }); this.lamps.street = [[0, 2.4, 2, 4]]; this.lampCol.street = [0.22, 0.2, 0.16]; };
  }
  /** a bench with a closed front, x0..x1, top at y */
  private bench(b: Batch, X: number, x0: number, x1: number, y: number, z0 = -0.46, z1 = 0.42) {
    const m = wood(), d = lam("woodD", () => ({ map: rep(beamHD(), 1, 1), color: "#8f6a52" })); box(b, m, X + x0, y - 0.07, z0, X + x1, y, z1, 1.4); box(b, d, X + x0 + 0.06, 0, z0 + 0.06, X + x1 - 0.06, y - 0.07, z1 - 0.07, 1.4); for (let x = x0 + 0.06; x < x1 - 0.1; x += 0.55) box(b, m, X + x, 0, z1 - 0.07, X + x + 0.07, y - 0.07, z1 - 0.04, 1.4);
  }
  private room(b: Batch, X: number, wall: THREE.Material, zb: number, H: number, tile = 2) {
    b.add(quad(V(X - 8, 0, zb), V(X + 8, 0, zb), V(X + 8, H, zb), V(X - 8, H, zb), 16 / tile, H / tile), wall); ground(b, lam("plankF", () => ({ map: rep(planksHD(), 1, 1), color: "#c9a07c" })), X - 8, X + 8, zb, 9, 3); const m = wood(); for (const x of [-5.4, -2.35, 1.9, 5.0]) box(b, m, X + x - 0.13, 0, zb, X + x + 0.13, H, zb + 0.16, 1.4); box(b, m, X - 8, H - 0.3, zb, X + 8, H, zb + 0.2, 1.4);
  }
  private barrel(b: Batch, x: number, z: number, s = 1, y = 0) { const m = lam("barW", () => ({ map: rep(beamHD(), 1, 1), color: "#a9744e" })); b.add(new THREE.LatheGeometry([[0, 0], [0.27, 0], [0.33, 0.2], [0.35, 0.4], [0.33, 0.6], [0.27, 0.8], [0.24, 0.8], [0.24, 0.76], [0, 0.76]].map(([r, h]) => new THREE.Vector2(r * s, h * s)), 28).translate(x, y, z), m); for (const h of [0.14, 0.66]) b.add(new THREE.TorusGeometry(0.325 * s, 0.018 * s, 8, 32).rotateX(Math.PI / 2).translate(x, y + h * s, z), col("iron", "#4d4f5c")); }
  /** pile of small coins */
  private pile(b: Batch, x: number, y: number, z: number, n: number, seed: number) { const r = rng(seed), m = col("coinSe", "#b4bccb"), l = col("coinSr", "#e4e8f0"); let h = 0; for (let i = 0; i < n; i++) { b.add(new THREE.CylinderGeometry(0.085, 0.085, 0.024, 24).translate(x + (r() - 0.5) * 0.02, y + h + 0.012, z + (r() - 0.5) * 0.02), i % 2 ? m : l); h += 0.025; } }
  private candle(b: Batch, G0: THREE.Object3D, x: number, y: number, z: number) { cyl(b, col("goldM", "#dcae52"), x, y, z, 0.09, 0.025, 20); cyl(b, col("wax", "#f3e6c8"), x, y + 0.025, z, 0.035, 0.2, 16); const m = new THREE.Mesh(new THREE.SphereGeometry(0.035, 14, 12).scale(0.8, 1.7, 0.8), glow(3.0, 1.8, 0.7)); m.position.set(x, y + 0.28, z); G0.add(m); return m; }

  /** the thief's workshop at night */
  private buildShop() {
    const X = XP, G0 = this.sets.shop, b = new Batch(), zb = -2.3; this.room(b, X, lam("shW", () => ({ map: panelTex("shW", "#a88f8c", "#7c6470", "#c9b2a6") })), zb, 3.5); this.bench(b, X, -1.0, 1.95, TOPS);
    // shelf with jars, tools on the wall, a barred window with the moon-blue night
    box(b, wood(), X - 1.75, 1.95, zb, X - 0.45, 2.02, zb + 0.32, 1.4); [["#d2574c", 0.3], ["#3f8f86", 0.22], ["#e0a83c", 0.34], ["#8f7ac0", 0.24]].forEach(([c, h], i) => { cyl(b, col("jar" + c, c as string), X - 1.55 + i * 0.3, 2.02, zb + 0.16, 0.1, h as number, 20, 0.085); cyl(b, col("iron", "#4d4f5c"), X - 1.55 + i * 0.3, 2.02 + (h as number), zb + 0.16, 0.06, 0.04, 16); });
    { const w = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 1.15), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.24, 0.32, 0.72) })); w.position.set(X + 0.75, 2.15, zb + 0.02); G0.add(w); this.frame(b, wood(), X + 0.25, 1.575, X + 1.25, 2.725, zb, 0.1, 0.1); for (const x of [0.5, 0.75, 1.0]) b.add(rod(V(X + x, 1.575, zb + 0.05), V(X + x, 2.725, zb + 0.05), 0.022), col("iron", "#4d4f5c")); }
    for (const [x, a] of [[-0.12, 0.2], [2.35, -0.15]]) { b.add(boxGeo(V(-0.03, -0.35, 0), V(0.03, 0.2, 0.04)).rotateZ(a), wood(), M4(X + x, 1.75, zb + 0.02)); b.add(boxGeo(V(-0.13, 0.16, 0), V(0.13, 0.27, 0.07)).rotateZ(a), col("iron", "#4d4f5c"), M4(X + x, 1.75, zb + 0.02)); }
    this.barrel(b, X - 1.75, -1.5, 1.1); this.barrel(b, X + 2.6, -1.4, 1.15); this.barrel(b, X - 2.5, -1.2, 0.95);
    // cradle for the coin, bowl
    for (const s of [-1, 1]) b.add(boxGeo(V(-0.05, 0, -0.06), V(0.05, 0.045, 0.06)), wood(), M4(X + WX + s * 0.13, TOPS, -0.08));
    b.add(new THREE.LatheGeometry([[0, 0.012], [0.07, 0], [0.13, 0.05], [0.15, 0.11], [0.138, 0.11], [0.118, 0.055], [0, 0.03]].map(([r, h]) => new THREE.Vector2(r, h)), 40).translate(...BOWL), col("bowl", "#d2574c")); const fl = [this.candle(b, G0, X - 0.78, TOPS, -0.25), this.candle(b, G0, X + 1.8, TOPS, 0.1)]; b.build(G0);
    const old = this.coin(G0, "old"), file = this.file(G0), sv = lam("silv", () => ({ map: stainTex("silv", ["#b3bdd2", "rgba(255,255,255,0.5)", "rgba(70,75,130,0.22)"]) }));
    const heap = grp(G0, (q) => { const r = rng(7); q.add(new THREE.SphereGeometry(0.12, 28, 14, 0, 6.2832, 0, 1.4).scale(1, 0.75, 1), sv); for (let i = 0; i < 34; i++) { const a = r() * 6.28, e = 0.15 + r() * 1.1; q.add(new THREE.TorusGeometry(0.018, 0.005, 6, 12, 4), col("coinSr", "#e4e8f0"), new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(r() * 3, r() * 3, r() * 3)).setPosition(0.118 * Math.cos(a) * Math.cos(e), 0.09 * Math.sin(e) + 0.004, 0.118 * Math.sin(a) * Math.cos(e))); } }); heap.position.set(BOWL[0], BOWL[1] + 0.055, BOWL[2]);
    const lump = grp(G0, (q) => { const g = new THREE.IcosahedronGeometry(0.165, 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = 1 + 0.16 * Math.sin(x * 23 + y * 11) * Math.cos(z * 17 + y * 9); p.setXYZ(i, x * k * 1.1, y * k * 0.92, z * k); } g.computeVertexNormals(); q.add(g, sv); });
    const curls = Array.from({ length: 10 }, () => { const m = new THREE.Mesh(new THREE.TorusGeometry(0.02, 0.006, 6, 14, 4.4), col("coinSr", "#e4e8f0")); G0.add(m); return m; });
    this.pose.shop = (f) => {
      const c = shopCoin(f); old(c).visible = c.on; const t = shopFile(f); file.position.set(...t.p); file.rotation.y = 0.25 * (1 - t.k);
      const h = heapAt(f), k = pop(f, LUMP, 9); heap.visible = h > 0.01 && k < 0.5; heap.scale.set(0.6 + 0.4 * h, 0.25 + 1.0 * h, 0.6 + 0.4 * h); lump.visible = k > 0.02; lump.scale.setScalar(Math.max(0.01, k)); lump.position.set(BOWL[0], BOWL[1] + 0.09 + 0.17 * Math.min(1, k), BOWL[2]); lump.rotation.y = 0.5 + 0.6 * seg(f, LUMP, LUMP + 40);
      const filing = t.k > 0.98 && c.on && Math.abs(c.p[0] - X - WX) < 0.03; curls.forEach((m, i) => { const u = ((f + i * 1.3) % 13) / 13, g = f - u * 13; m.visible = filing && g > C.shaved - 4 && u < 0.97; const top = c.p[1] + CR * c.s; m.position.set(X + WX + 0.03 * Math.sin(i * 2.4) + 0.02 * u, top + 0.05 * Math.sin(u * 3.1) - (top - TOPS - 0.1) * u * u, -0.04 + 0.24 * Math.min(1, u * 1.4)); m.rotation.set(f * 0.4 + i, f * 0.3 + i * 2, i); });
      fl.forEach((m, i) => m.scale.set(1, 1 + 0.12 * Math.sin(f * 0.7 + i * 2), 1)); this.lamps.shop = [[X - 0.7, 1.5, 0.3, 3.4], [X + 1.7, 1.4, 0.5, 3.2], [X + 0.4, 2.0, 1.6, 3.8], [X, 2.4, -1.7, 2.6]]; this.lampCol.shop = [1.45, 1.0, 0.62];
    };
  }

  /** the mint: stone hall with a rolling machine (two toothed bars, a gear and a crank) */
  private buildMint() {
    const X = XM, G0 = this.sets.mint, b = new Batch(), zb = -2.6; this.room(b, X, lam("miW", () => ({ map: brickTex("#cbb49a", "#a8917f") })), zb, 3.8, 1.9); this.bench(b, X, -1.45, 2.1, TOPM);
    // banners with a crown, coin sacks, piles
    for (const [x, c] of [[-1.35, "#b8453e"], [0.95, "#3f6fa8"], [3.2, "#b8453e"]] as [number, string][]) { box(b, wood(), X + x - 0.5, 3.0, zb + 0.02, X + x + 0.5, 3.07, zb + 0.1); const s = new THREE.Shape([[-0.42, 0], [0.42, 0], [0.42, -1.15], [0, -1.42], [-0.42, -1.15]].map(([p, q]) => new THREE.Vector2(p, q))); b.add(new THREE.ExtrudeGeometry(s, { depth: 0.02, bevelEnabled: false }).translate(X + x, 3.02, zb + 0.04), col("ban" + c, c)); const k = new THREE.Shape([[-0.2, -0.1], [-0.25, 0.13], [-0.12, 0.03], [0, 0.2], [0.12, 0.03], [0.25, 0.13], [0.2, -0.1]].map(([p, q]) => new THREE.Vector2(p, q))); b.add(new THREE.ExtrudeGeometry(k, { depth: 0.015, bevelEnabled: false }).translate(X + x, 2.45, zb + 0.06), gold()); }
    for (const [x, z, s] of [[-2.0, -1.5, 1], [-1.45, -1.75, 0.8], [2.35, -1.6, 1.1]]) { b.add(new THREE.SphereGeometry(0.34, 26, 18).scale(1, 0.95, 0.9).translate(0, 0.3, 0), col("sack", "#cdb089"), M4(X + x, 0, z, 0, s)); b.add(new THREE.CylinderGeometry(0.17, 0.09, 0.14, 20).translate(0, 0.67, 0), col("sack", "#cdb089"), M4(X + x, 0, z, 0, s)); b.add(new THREE.TorusGeometry(0.095, 0.022, 8, 24).rotateX(Math.PI / 2).translate(0, 0.6, 0), col("ropeM", "#a8643f"), M4(X + x, 0, z, 0, s)); }
    this.pile(b, X + 1.62, TOPM, 0.12, 9, 3); this.pile(b, X + 1.86, TOPM, 0.02, 6, 4); this.pile(b, X + 1.8, TOPM, 0.26, 4, 5); this.barrel(b, X + 3.2, -1.6, 1.15);
    // gear post
    const ir = col("mchI", "#5d6478"); box(b, ir, GEAR[0] - 0.05, TOPM, -0.17, GEAR[0] + 0.05, GEAR[1] + 0.05, -0.1); box(b, ir, GEAR[0] - 0.14, TOPM, -0.24, GEAR[0] + 0.14, TOPM + 0.05, -0.05); b.build(G0);
    const barM = col("mchB", "#8a92a8"), rack = (up: number, x0: number, x1: number) => grp(G0, (q) => { q.add(boxGeo(V(x0, up > 0 ? 0.01 : -0.06, -0.05), V(x1, up > 0 ? 0.06 : -0.01, 0.05), 0, true), barM); const p = (2 * Math.PI * MR) / NOLD; for (let x = x0; x < x1 - p; x += p) q.add(boxGeo(V(x, up > 0 ? 0 : -0.012, -0.05), V(x + p * 0.5, up > 0 ? 0.012 : 0, 0.05), 0, true), ir); });
    const top = rack(1, -0.76, 0.92), low = rack(-1, -0.42, 1.02), gear = grp(G0, (q) => { q.add(new THREE.CylinderGeometry(0.1, 0.1, 0.07, 32).rotateX(Math.PI / 2), col("mchG", "#d9a24a")); for (let i = 0; i < 14; i++) q.add(boxGeo(V(-0.013, 0.09, -0.035), V(0.013, 0.128, 0.035)).rotateZ((i / 14) * 6.2832), col("mchG", "#d9a24a")); q.add(boxGeo(V(-0.02, 0, 0.05), V(0.02, 0.19, 0.075)), ir); q.add(new THREE.CylinderGeometry(0.02, 0.02, 0.2, 12).rotateX(Math.PI / 2).translate(0, 0, -0.04), ir); q.add(new THREE.CylinderGeometry(0.024, 0.024, 0.1, 14).rotateX(Math.PI / 2).translate(0, 0.17, 0.12), col("fileH", "#c98148")); }); gear.position.set(...GEAR);
    const c = this.coin(G0, "old", NOLD), file = this.file(G0), dust = Array.from({ length: 10 }, () => { const m = new THREE.Mesh(new THREE.TorusGeometry(0.016, 0.005, 6, 12, 4.4), col("coinSr", "#e4e8f0")); G0.add(m); return m; });
    this.pose.mint = (f) => {
      const th = mintTurn(f), P = mintCoin(f); c(P, (a) => mintRidge(a, f)); top.position.set(X + th * MR, MY + MR, 0); low.position.set(X - th * MR, MY - MR, 0); gear.rotation.z = crankAt(f);
      const t = mintFile(f); file.visible = t.on; file.position.set(...t.p); file.rotation.y = 0.3 * (1 - t.k);
      dust.forEach((m, i) => { const u = ((f + i * 1.3) % 13) / 13; m.visible = t.k > 0.98 && f - u * 13 > C.shave3; m.position.set(P.p[0] + 0.05 * Math.sin(i * 2.4) + (i % 2 ? 1 : -1) * 0.12 * u, MY + MR + 0.06 * Math.sin(u * 3.1) - (2 * MR + BAR) * u * u, 0.05 + 0.14 * u); m.rotation.set(f * 0.4 + i, f * 0.3, i); });
      this.lamps.mint = [[X - 0.2, 2.2, 1.8, 4]]; this.lampCol.mint = [0.5, 0.36, 0.24];
    };
  }

  /** London at night: cobbles, houses with lit windows, lamps and one apple tree */
  private buildLondon() {
    const X = XL, G0 = this.sets.london, b = new Batch(), r = rng(9);
    ground(b, lam("cob", () => ({ map: cobbleHD() })), X - 18, X + 18, -2.9, 9, 3); this.pavement(b, X, -18, 18, -5, -2.9); ground(b, col("lawn", "#a9c480"), X - 60, X + 60, -60, -4.9, 6, -0.02);
    const hs: [number, number, number][] = [[-15, 6.8, 5], [-7.8, 6.6, 0], [-0.7, 6.8, 7], [6.4, 6.6, 4], [13.5, 6.8, 2]]; hs.forEach(([x, w, s]) => house(b, X + x, -9.1, 0, w, 8, 5.6, s, 0.1));
    const wm = new THREE.MeshBasicMaterial({ map: winGlow(), color: new THREE.Color(1.55, 1.35, 1.0) }); for (const [x, w] of hs) for (let fl = 0; fl < 2; fl++) for (let i = 0; i < 3; i++) { if ((fl === 0 && i === 1) || r() < 0.3) continue; const m = new THREE.Mesh(new THREE.PlaneGeometry(0.86, 1.28), wm); m.position.set(X + x - w / 2 + ((i + 0.5) / 3) * w, 0.1 + fl * 2.8 + 1.55, -5.04); G0.add(m); }
    for (const x of [-7.6, -4.2, -0.6, 4.6, 8]) lampPost(b, G0, X + x, -3.2, 3.1, true); this.barrel(b, X - 2.4, -3.6, 1.05, 0.13); this.barrel(b, X - 1.75, -3.7, 0.95, 0.13); this.barrel(b, X + 5.5, -3.6, 1.05, 0.13); pot(b, X - 5.6, -4.1, 1.15, "#e8798c", 0.13); pot(b, X + 0.3, -4.1, 1.15, "#f5c22e", 0.13);
    // the apple tree, its crown reaching over the street
    { const tr = lam("trk", () => ({ map: rep(beamHD(), 1, 1), color: "#8a6450" })), lf = lam("leaf", () => ({ map: stainTex("leaf", ["#6fa35a", "rgba(200,230,130,0.35)", "rgba(40,70,90,0.22)"]) })), tx = XN + 0.95, tz = -2.0; b.add(new THREE.CylinderGeometry(0.15, 0.26, 2.9, 18).translate(tx, 1.45, tz), tr); b.add(rod(V(tx, 2.3, tz), V(XN + 0.05, 3.0, -0.95), 0.1, 0.05), tr);
      for (const [x, y, z, s] of [[tx, 3.8, tz, 1.15], [tx - 0.9, 3.45, tz + 0.7, 0.85], [XN + 0.05, 3.2, -0.85, 0.72], [tx + 0.9, 3.5, tz + 0.3, 0.85], [tx - 0.2, 4.5, tz, 0.9], [XN - 0.75, 3.55, -1.4, 0.7]]) { const g = new THREE.IcosahedronGeometry(s, 3), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const k = 1 + 0.07 * Math.sin(p.getX(i) * 9 / s) * Math.cos(p.getY(i) * 8 / s + p.getZ(i) * 7 / s); p.setXYZ(i, p.getX(i) * k, p.getY(i) * k * 0.86, p.getZ(i) * k); } g.computeVertexNormals(); b.add(g.translate(x, y, z), lf); }
      for (const [x, y, z] of [[XN - 0.42, 2.75, -0.42], [XN + 0.5, 2.8, -0.45], [XN + 0.95, 3.1, -0.85], [XN - 0.85, 3.05, -0.85], [XN + 1.5, 3.05, -1.25], [XN + 0.15, 3.35, -0.12]]) { b.add(new THREE.SphereGeometry(0.095, 20, 14).translate(x, y, z), col("appl", "#d8382f")); b.add(rod(V(x, y + 0.08, z), V(x + 0.02, y + 0.16, z), 0.01), tr); } }
    b.build(G0);
    const ap = grp(G0, (q) => { q.add(new THREE.SphereGeometry(0.095, 28, 20).scale(1, 0.94, 1), col("appl", "#d8382f")); q.add(rod(V(0, 0.08, 0), V(0.02, 0.17, 0), 0.01), wood()); q.add(new THREE.SphereGeometry(0.04, 12, 8).scale(1.3, 0.3, 0.7).translate(0.05, 0.13, 0), col("leafA", "#7fb45f")); });
    this.pose.london = (f) => { const a = apple(f); ap.position.set(...a.p); ap.rotation.z = -a.r; this.lamps.london = [[X - 4.2, 2.9, -2.6, 5], [X - 0.6, 2.9, -2.4, 5], [X + 4.6, 2.9, -2.6, 5], [XN + 0.2, 2.0, 1.4, 3.6]]; this.lampCol.london = [1.3, 0.95, 0.62]; };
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

