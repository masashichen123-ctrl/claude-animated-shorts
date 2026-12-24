// The piggy bank world: five painted 3D places (built when first needed), every one with its own 3D pig, plus coins, books,
// drawer, pottery smash and scroll. update(id, f, camera) poses everything for shot `id` at frame f.
import * as THREE from "three";
import { Batch, boxGeo, V, lam, house, prop, quad, Kit } from "./build";
import { rep, ctex, rng, planksHD, beamHD, stoneHD, cobbleHD, grassHD, cloudHD } from "./paint";
import { LIGHTS, LOOK, LightPreset } from "./lights";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Pool, Actor, Fx, stage } from "./cast";
import { FPS, SHOTS, camAt, V3, ShotDef, SET_X, SetName, seg, lerp, clamp01, pop, DESK, PIG, PS, BOOK, BS, coinRoom, coverRoom, HBOOK, coverHall, JARS, DROPS, WHEEL, SLAM, spinV, drawer, ladderX, DRAWER, COUNTER, HERO, HS, HIT, coinJava, CASE, caseLit, SCROLL, scrollL } from "./story";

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
  private sets = Object.fromEntries((["room", "village", "hall", "java", "museum"] as SetName[]).map((k) => [k, new THREE.Group()])) as Record<SetName, THREE.Group>;
  private built = new Set<SetName>();
  private pose: Partial<Record<SetName, (f: number, t: number) => void>> = {};
  private lamps: Partial<Record<SetName, [number, number, number, number][]>> = {};
  private lampCol: Partial<Record<SetName, V3>> = {};
  private dayNow = true;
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
    ({ room: () => this.buildRoom(), village: () => this.buildVillage(), hall: () => this.buildHall(), java: () => this.buildJava(), museum: () => this.buildMuseum() })[s]();
  }

  // ---------------- the pig: every place has one (faces +z, feet at y = 0, 0.9 high at size 1) ----------------
  private pig(G0: THREE.Object3D, key: string, body: string, dark: string, gloss = false, o: { ears?: number; tape?: boolean } = {}) {
    const g = grp(G0, (b) => {
      const m = lam("pg" + key, () => ({ map: stainTex("pg" + key, [body, "rgba(255,255,255,0.13)", "rgba(80,30,40,0.10)"]) })), d = col("pd" + key, dark), k = col("pigSlot", "#3a2230");
      b.add(new THREE.SphereGeometry(1, 40, 28).scale(0.45, 0.4, 0.53).translate(0, 0.5, 0), m);
      for (const x of [-0.24, 0.24]) for (const z of [-0.26, 0.24]) b.add(new THREE.CylinderGeometry(0.115, 0.095, 0.26, 18).translate(x, 0.13, z), m);
      b.add(new THREE.CylinderGeometry(0.165, 0.18, 0.2, 28).rotateX(Math.PI / 2).scale(1.12, 0.92, 1).translate(0, 0.47, 0.56), m); b.add(new THREE.CylinderGeometry(0.163, 0.163, 0.015, 28).rotateX(Math.PI / 2).scale(1.12, 0.92, 1).translate(0, 0.47, 0.665), d);
      for (const s of [-1, 1]) { b.add(new THREE.SphereGeometry(0.028, 10, 8).scale(1, 1.4, 0.5).translate(s * 0.06, 0.475, 0.674), k); if (o.ears !== undefined && s > 0 && o.ears < 2) continue; b.add(new THREE.ConeGeometry(0.125, 0.24, 4).rotateY(Math.PI / 4).scale(1.05, 1, 0.42).rotateX(0.25).rotateZ(-s * 0.42).translate(s * 0.27, 0.93, 0.17), d); }
      b.add(new THREE.TorusGeometry(0.06, 0.02, 8, 20, 5).translate(0, 0.62, -0.55), d);
      b.add(boxGeo(V(-0.16, 0.885, -0.075), V(0.16, 0.905, -0.015), 0, true), k);
      if (gloss) b.add(new THREE.SphereGeometry(1, 16, 10).scale(0.07, 0.045, 0.02).rotateX(-0.75).rotateY(-0.5).translate(-0.2, 0.765, 0.3), col("shine", "#fff6f4"));
      if (o.tape) for (const [x, y, a] of [[-0.3, 0.62, 0.5], [0.33, 0.45, -0.4], [0.1, 0.8, 0.2]]) for (const q of [0.8, -0.8]) b.add(boxGeo(V(-0.1, -0.02, 0), V(0.1, 0.02, 0.012)).rotateZ(a + q).rotateY(x * 1.9).translate(x * 1.02, y, 0.53 * Math.sqrt(Math.max(0.02, 1 - (x / 0.45) ** 2 - ((y - 0.5) / 0.4) ** 2))), col("tape", "#f6efdf"));
    });
    const eyes = [-1, 1].map((s) => { const e = new THREE.Mesh(new THREE.SphereGeometry(0.042, 16, 12), new THREE.MeshBasicMaterial({ color: "#241726" })); e.scale.z = 0.4; e.position.set(s * 0.165, 0.645, 0.455); e.layers.set(NOINK); g.add(e); return e; });
    return { g, set: (x: number, y: number, z: number, s: number, yaw = 0, f = 0, wide = 1, seed = 0) => { g.position.set(x, y, z); g.scale.setScalar(s); g.rotation.y = yaw; const k = (((Math.floor(f) + seed * 17) % 84) + 84) % 84, l = k < 6 ? [0.5, 0.15, 0.1, 0.1, 0.2, 0.6][k] : 1; eyes.forEach((e) => e.scale.set(wide, wide * l, 0.4)); } };
  }
  private coin(G0: THREE.Object3D, r = 0.075) {
    return grp(G0, (b) => { b.add(new THREE.CylinderGeometry(r, r, r * 0.24, 28).rotateX(Math.PI / 2), gold()); b.add(new THREE.TorusGeometry(r * 0.72, r * 0.07, 6, 24).translate(0, 0, r * 0.12), col("coinD", "#b9832f")); });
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
  /** storybook hinged at (0,0,0): right page lies to +x; returns the cover setter (angle PI = shut) */
  private tome(G0: THREE.Object3D, h: V3, s: number, c: string, star: string) {
    const cv = col("tome" + c, c), pp = lam("page", () => ({ map: stainTex("page", ["#f6ecd4", "rgba(255,255,255,0.3)", "rgba(180,140,90,0.10)"]) })), root = new THREE.Group(); root.position.set(...h); root.scale.setScalar(s); G0.add(root);
    grp(root, (b) => { box(b, cv, 0, 0.001, -0.62, 1.03, 0.016, 0.62); box(b, pp, 0.01, 0.016, -0.58, 0.98, 0.055, 0.58); });
    const cover = grp(root, (b) => { box(b, cv, -1.03, 0, -0.62, 0, 0.015, 0.62); box(b, pp, -0.98, 0.015, -0.58, -0.01, 0.028, 0.58); b.add(new THREE.CylinderGeometry(0.2, 0.2, 0.008, 30).translate(-0.5, -0.004, 0), col("tst" + star, star)); this.frameFlat(b, col("tst" + star, star), -0.95, -0.54, -0.08, 0.54); });
    return { root, set: (a: number) => { cover.rotation.z = -a; cover.position.y = 0.002 + 0.072 * (a / Math.PI); } };
  }
  private frameFlat(b: Batch, m: THREE.Material, x0: number, z0: number, x1: number, z1: number, t = 0.03) { for (const [a, c, d, e] of [[x0, z0, x1, z0 + t], [x0, z1 - t, x1, z1], [x0, z0, x0 + t, z1], [x1 - t, z0, x1, z1]]) box(b, m, a, -0.007, c, d, 0, e); }

  /** a girl's bedroom: desk with the pink pig and the storybook, window, bed, shelf */
  private buildRoom() {
    const G0 = this.sets.room, b = new Batch(), H = 3.0, wp = lam("wpR", () => ({ map: ctex("wpR", 512, 512, (g, r) => { g.fillStyle = "#8fc3c0"; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "rgba(255,255,255,0.16)" : "rgba(60,120,130,0.07)"; g.fillRect(i * 64, 0, 64, 512); } blotches(g, r, 512, 512, 30, ["rgba(255,250,235,0.14)", "rgba(40,70,90,0.08)"], 40, 150); }) }));
    ground(b, lam("plankR", () => ({ map: planksHD(), color: "#e8c39a" })), -5, 5, -1.7, 6, 2.6); const win = [0.62, 1.0, 1.95, 2.35]; this.holed(b, wp, -5, 5, H, -1.7, [win], 1.3); const wt = col("winW", "#f3ede0"); this.frame(b, wt, win[0], win[1], win[2], win[3], -1.7, 0.09, 0.08); box(b, wt, 1.26, 1.0, -1.7, 1.31, 2.35, -1.65); box(b, wt, 0.62, 1.66, -1.7, 1.95, 1.71, -1.65); box(b, wt, 0.5, 0.86, -1.7, 2.07, 0.92, -1.5); box(b, wt, -5, 0, -1.7, 5, 0.16, -1.66);
    for (const s of [0, 1]) for (let i = 0; i < 4; i++) b.add(new THREE.CylinderGeometry(0.055, 0.07, 1.62, 12).translate((s ? 2.03 : 0.36) + i * 0.075, 1.66, -1.55), col("curt", "#f0a65a")); b.add(rod(V(0.2, 2.5, -1.55), V(2.4, 2.5, -1.55), 0.022), wood());
    // desk
    const dk = lam("deskR", () => ({ map: planksHD(), color: "#f0c488" })); box(b, dk, -1.15, DESK - 0.06, -0.22, 1.35, DESK, 0.92, 1.4); for (const x of [-1.05, 1.25]) for (const z of [-0.14, 0.84]) box(b, wood(), x - 0.04, 0, z - 0.04, x + 0.04, DESK - 0.06, z + 0.04); box(b, dk, -1.05, DESK - 0.18, 0.86, 1.25, DESK - 0.06, 0.89, 1.4);
    // cup with pencils, blocks, night lamp (moon)
    cyl(b, col("mug", "#5c93b8"), -0.92, DESK, 0.12, 0.075, 0.17, 20); for (const [dx, dz, c] of [[-0.02, 0, "#e0a83c"], [0.03, 0.02, "#d2574c"], [0, -0.03, "#6f9a58"]] as [number, number, string][]) b.add(rod(V(dx, 0.03, dz), V(dx * 2.6, 0.33, dz * 2), 0.012), col("pc" + c, c), M4(-0.92, DESK, 0.12));
    for (const [x, y, z, c, a] of [[-0.88, 0, 0.62, "#d2574c", 0.3], [-0.72, 0, 0.7, "#5c93b8", -0.2], [-0.8, 0.12, 0.66, "#e0a83c", 0.7]] as [number, number, number, string, number][]) b.add(boxGeo(V(-0.06, 0, -0.06), V(0.06, 0.12, 0.06)), col("bl" + c, c), M4(x, DESK + y, z, a));
    // bed with blanket, shelf with toys, pictures, rug
    box(b, wood(), -3.7, 0, -1.6, -1.3, 0.35, 0.0, 1); box(b, wt, -3.65, 0.35, -1.55, -1.35, 0.55, -0.05); box(b, lam("blank", () => ({ map: tileTex("blank", "#e88a9a", "#f6c9b0") })), -3.0, 0.53, -1.56, -1.33, 0.6, -0.02, 1.0); box(b, wood(), -1.34, 0, -1.6, -1.24, 0.85, 0.0, 1); b.add(new THREE.SphereGeometry(1, 20, 12).scale(0.28, 0.12, 0.42).translate(-3.3, 0.62, -0.85), wt);
    box(b, wood(), -1.0, 1.72, -1.7, 0.1, 1.77, -1.44); { let x = -0.95; for (const [c, w, h] of [["#d2574c", 0.07, 0.28], ["#5c93b8", 0.05, 0.24], ["#e0a83c", 0.08, 0.3], ["#6f9a58", 0.05, 0.22], ["#8a6ab0", 0.06, 0.27]] as [string, number, number][]) { box(b, col("bl" + c, c), x, 1.77, -1.68, x + w, 1.77 + h, -1.48); x += w + 0.008; } } b.add(new THREE.SphereGeometry(0.11, 20, 14).translate(-0.3, 1.88, -1.58), col("bl#d2574c", "#d2574c")); b.add(new THREE.ConeGeometry(0.09, 0.24, 16).translate(-0.05, 1.89, -1.58), col("bl#e0a83c", "#e0a83c"));
    for (const [x, y, w, h, c, d] of [[-0.75, 1.12, 0.36, 0.42, "#f5d98a", "#6f9a58"], [-0.2, 1.18, 0.32, 0.32, "#f3ede0", "#e0759a"], [2.75, 1.4, 0.5, 0.6, "#f5d98a", "#5c93b8"]] as [number, number, number, number, string, string][]) { box(b, col("dr" + c, c), x - w / 2, y, -1.7, x + w / 2, y + h, -1.685); b.add(new THREE.CylinderGeometry(w * 0.27, w * 0.27, 0.01, 24).rotateX(Math.PI / 2).translate(x, y + h / 2, -1.68), col("dr" + d, d)); }
    b.add(new THREE.CylinderGeometry(1.5, 1.5, 0.02, 48).translate(0.1, 0.01, 1.2), col("rug", "#d98aa0")); b.add(new THREE.CylinderGeometry(1.15, 1.15, 0.022, 48).translate(0.1, 0.012, 1.2), col("rug2", "#f3d9c4"));
    prop(b, {} as Kit, "plant_bush", 6, -3, -12, 4); b.build(G0); const lg = new THREE.Mesh(new THREE.SphereGeometry(0.1, 20, 16), glow(1, 1, 1)); lg.position.set(1.08, DESK + 0.17, 0.0); G0.add(lg); grp(G0, (q) => { cyl(q, wood(), 1.08, DESK, 0.0, 0.07, 0.08, 18); });
    const pg = this.pig(G0, "pink", "#f58fae", "#e06a8f", true), cn = this.coin(G0), tm = this.tome(G0, BOOK, BS, "#3f6fb0", "#f2c95c");
    // the guilty lump of clay
    const lump = grp(tm.root, (q) => { q.add(new THREE.SphereGeometry(1, 28, 18).scale(0.3, 0.3, 0.22).translate(0, 0.22, 0), col("clayL", "#c9784c")); q.add(new THREE.SphereGeometry(1, 20, 14).scale(0.17, 0.13, 0.15).translate(0.2, 0.1, 0.06), col("clayL", "#c9784c")); q.add(new THREE.SphereGeometry(1, 20, 14).scale(0.15, 0.11, 0.14).translate(-0.22, 0.08, 0.05), col("clayL", "#c9784c")); }); lump.position.set(0.5, 0.05, -0.1);
    const le = [-1, 1].map((s) => { const g = new THREE.Group(), w = new THREE.Mesh(new THREE.SphereGeometry(0.06, 16, 12), new THREE.MeshBasicMaterial({ color: "#fbf8f0" })), p = new THREE.Mesh(new THREE.SphereGeometry(0.028, 12, 10), new THREE.MeshBasicMaterial({ color: "#241726" })); w.scale.z = 0.4; p.position.set(0, 0, 0.022); g.add(w, p); g.position.set(s * 0.09, 0.3, 0.2); g.traverse((q) => q.layers.set(NOINK)); lump.add(g); return p; });
    this.pose.room = (f) => {
      const n = !this.dayNow, c = coinRoom(f); pg.set(PIG[0], PIG[1], PIG[2], PS, 0.06, f < 500 ? f - 26 : f, f > 34 && f < 44 ? 1.35 : 1); pg.g.scale.y = PS * (1 - 0.06 * Math.sin(Math.PI * clamp01((f - 37) / 7))); cn.visible = c.on; cn.position.set(...c.p);
      tm.set(coverRoom(f)); const k = f < 500 ? pop(f, 72, 9) : 0; lump.visible = k > 0.02; lump.scale.set(k, k * (1 + 0.04 * Math.sin(f * 0.5)), k); le.forEach((e) => (e.position.x = f > 84 ? 0.026 * Math.sin((f - 84) * 0.5) : 0));
      (lg.material as THREE.MeshBasicMaterial).color.setRGB(...(n ? [3.0, 2.1, 1.0] : [1.0, 0.94, 0.8]) as V3); this.lamps.room = n ? [[1.05, 0.9, 0.5, 3.4], [-1.2, 1.9, 1.6, 3.6]] : [[0.2, 2.2, 1.0, 3.6]]; this.lampCol.room = n ? [1.5, 0.95, 0.5] : [0.3, 0.27, 0.2];
    };
  }

  /** a paper cut-out standing in the storybook: coloured shape with a white paper edge */
  private cut(b: Batch, key: string, c: string, pts: [number, number][], x: number, y: number, z: number, s = 1, edge = 0.09) {
    const mk = (l: [number, number][], d: number) => { const sh = new THREE.Shape(l.map(([p, q]) => new THREE.Vector2(p, q))); return new THREE.ExtrudeGeometry(sh, { depth: d, bevelEnabled: false }); };
    const cx = pts.reduce((a, p) => a + p[0], 0) / pts.length, cy = pts.reduce((a, p) => a + p[1], 0) / pts.length;
    const big = pts.map(([p, q]) => { const dx = p - cx, dy = q - cy, l = Math.hypot(dx, dy) || 1; return [p + (dx / l) * edge / s, q + (dy / l) * edge / s] as [number, number]; });
    b.add(mk(pts, 0.03), col("cut" + key, c), M4(x, y, z, 0, s)); b.add(mk(big, 0.02), col("paperW", "#fbf4e4"), M4(x, y, z - 0.035, 0, s));
  }
  /** the legend: a village standing on an open page */
  private buildVillage() {
    const X = SET_X.village, G0 = this.sets.village, b = new Batch(), page = lam("pageG", () => ({ map: stainTex("pageG", ["#f3e6c6", "rgba(255,255,255,0.3)", "rgba(190,150,95,0.14)"]) })), W2 = 17;
    ground(b, page, X - W2, X + W2, -9, 9, 4); ground(b, col("grassP", "#9cc46c"), X - 12, X + 13, -7.5, 0.95, 4, 0.012); ground(b, col("pathP", "#e3c493"), X - 12, X + 13, -1.0, 0.35, 4, 0.02);
    const hill = (n: number, w: number, h: number) => { const l: [number, number][] = [[-w, 0]]; for (let i = 0; i <= n; i++) l.push([-w + (2 * w * i) / n, h * Math.sin((Math.PI * i) / n) ** 0.8 + 0.3]); l.push([w, 0]); return l; };
    this.cut(b, "h1", "#7fb0a0", hill(24, 9, 4.6), X - 7, 0, -9); this.cut(b, "h1b", "#8fbca4", hill(24, 10, 5.4), X + 8, 0, -9.4); this.cut(b, "h2", "#a8cf7a", hill(24, 7, 2.8), X + 0.5, 0, -7.6); this.cut(b, "h3", "#86b866", hill(24, 6, 2.0), X - 8.5, 0, -6.6); this.cut(b, "h3", "#86b866", hill(24, 6, 2.2), X + 9.5, 0, -6.4);
    const houseP: [number, number][] = [[-0.9, 0], [-0.9, 1.5], [0.9, 1.5], [0.9, 0]], roofP: [number, number][] = [[-1.15, 1.45], [0, 2.6], [1.15, 1.45]];
    for (const [x, z, s, c, r] of [[-4.6, -3.6, 1.15, "#f0d8a4", "#cf6a4c"], [-2.3, -4.4, 1.0, "#e8b48c", "#5f8fa8"], [0.1, -4.0, 1.2, "#f2e2ba", "#b8574e"], [4.7, -4.0, 1.15, "#e6b88a", "#5f8f7a"], [6.9, -3.4, 1.05, "#f0d8a4", "#cf6a4c"]] as [number, number, number, string, string][]) { this.cut(b, "hs" + c, c, houseP, X + x, 0, z, s); this.cut(b, "rf" + r, r, roofP, X + x, 0, z + 0.05, s); box(b, col("cdoor", "#7a5340"), X + x - 0.22 * s, 0, z + 0.05, X + x + 0.22 * s, 0.85 * s, z + 0.09); for (const q of [-0.58, 0.58]) box(b, col("cwin", "#7fa9c4"), X + x + (q - 0.17) * s, 0.75 * s, z + 0.05, X + x + (q + 0.17) * s, 1.15 * s, z + 0.09); }
    const tree: [number, number][] = Array.from({ length: 22 }, (_, i) => { const a = (i / 22) * 6.2832; return [(0.62 + 0.09 * (i % 2)) * Math.cos(a), 1.5 + (0.72 + 0.09 * (i % 2)) * Math.sin(a)]; });
    for (const [x, z, s] of [[-6.4, -2.8, 1.2], [-3.4, -5.2, 1.1], [1.6, -5.0, 1.3], [3.2, -5.2, 1.0], [8.4, -2.6, 1.2]]) { box(b, col("ctrunk", "#8f6346"), X + x - 0.07 * s, 0, z - 0.02, X + x + 0.07 * s, 1.0 * s, z + 0.02); this.cut(b, "tr", "#6da35c", tree, X + x, 0, z + 0.03, s); }
    b.build(G0);
    // clouds and sun hang on threads / stand on a stick
    const cl: [number, number][] = Array.from({ length: 40 }, (_, i) => { const a = (i / 40) * 6.2832; return [1.25 * Math.cos(a) * (1 + 0.1 * Math.cos(6 * a)), 0.5 * Math.sin(a) * (1 + 0.16 * Math.cos(6 * a))]; });
    const cs = [[-5.5, 5.2, -6], [-1.6, 5.9, -6.6], [2.6, 5.0, -6.2], [6.2, 5.8, -6.4]].map(([x, y, z], i) => { const g = grp(G0, (q) => { this.cut(q, "cl", "#ffffff", cl, 0, 0, 0, 0.9 + 0.2 * (i % 2)); for (const s of [-0.6, 0.6]) q.add(rod(V(s, 0.3, 0), V(s, 9, 0), 0.012), col("thread", "#8a7f8c")); }); g.position.set(X + x, y, z); return g; });
    // jars on a long table
    const jt = new Batch(); box(jt, wood(), X - 3.8, 0.54, -0.28, X - 0.55, 0.6, 0.32, 1); for (const x of [-3.7, -0.65]) for (const z of [-0.2, 0.24]) box(jt, wood(), X + x - 0.05, 0, z - 0.05, X + x + 0.05, 0.54, z + 0.05);
    const cj = lam("clayJ", () => ({ map: stainTex("clayJ", ["#dc8448", "rgba(255,220,170,0.25)", "rgba(120,50,30,0.16)"]) }));
    for (const x of JARS) jt.add(new THREE.LatheGeometry([[0, 0], [0.13, 0], [0.2, 0.1], [0.215, 0.2], [0.17, 0.33], [0.115, 0.38], [0.13, 0.42], [0.14, 0.43], [0.1, 0.43], [0.09, 0.37]].map(([p, q]) => new THREE.Vector2(p, q)), 30), cj, M4(X + x, 0.6, 0)); jt.build(G0);
    const cn = DROPS.map(() => this.coin(G0, 0.065));
    // the sign: P I G  ->  P Y G G
    grp(G0, (q) => { const w = lam("signW", () => ({ map: planksHD(), color: "#f3d9a8" })); for (const x of [-0.45, 1.15]) box(q, wood(), X + x - 0.05, 0, -0.72, X + x + 0.05, 2.1, -0.62); box(q, w, X - 0.72, 1.2, -0.62, X + 1.42, 2.0, -0.55, 1.2); this.frame(q, col("signF", "#b8574e"), X - 0.68, 1.24, X + 1.38, 1.96, -0.56, 0.06, 0.05); });
    const letter = (t: string, c: string) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.62), new THREE.MeshBasicMaterial({ map: ctex("lt" + t, 256, 256, (g) => { g.clearRect(0, 0, 256, 256); g.font = "900 230px 'DejaVu Sans', Arial, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = 26; g.strokeStyle = "#241726"; g.strokeText(t, 128, 140); g.fillStyle = "#fff"; g.fillText(t, 128, 140); }), color: c, transparent: true, depthWrite: false, fog: false })); m.layers.set(NOINK); m.renderOrder = 2; G0.add(m); return m; };
    const lp = letter("P", "#e2504a"), li = letter("I", "#e2504a"), lg = letter("G", "#e2504a"), ly = letter("Y", "#3f86d0"), l2 = letter("G", "#e2504a");
    // the potter's wheel, lump, clay pig; the real pig; rainbow on a stick
    const wb = new Batch(); cyl(wb, wood(), WHEEL[0], 0, WHEEL[2], 0.36, 0.1, 28); cyl(wb, wood(), WHEEL[0], 0.1, WHEEL[2], 0.07, 0.5, 14); wb.build(G0);
    const disc = grp(G0, (q) => { cyl(q, col("wheelD", "#a9795a"), 0, -0.06, 0, 0.42, 0.06, 36); for (let i = 0; i < 6; i++) q.add(boxGeo(V(0.2, 0, -0.015), V(0.4, 0.004, 0.015)), col("wheelL", "#8a5c42"), M4(0, 0, 0, i * 1.047)); }); disc.position.set(...WHEEL);
    const lump = grp(G0, (q) => { q.add(new THREE.LatheGeometry([[0, 0], [0.17, 0], [0.22, 0.1], [0.2, 0.22], [0.12, 0.32], [0, 0.34]].map(([p, z]) => new THREE.Vector2(p, z)), 26), cj); for (let i = 0; i < 3; i++) q.add(new THREE.SphereGeometry(0.05, 10, 8).translate(0.18 * Math.cos(i * 2.1), 0.1 + 0.07 * i, 0.18 * Math.sin(i * 2.1)), cj); }); lump.position.set(...WHEEL);
    const cp = this.pig(G0, "clay", "#dc8448", "#c06c38"), rp = this.pig(G0, "real", "#f3aeb4", "#e58c98");
    const rb = grp(G0, (q) => { ["#e2574c", "#f0a04a", "#f5d95a", "#7dbb63", "#5b95cf", "#8a6ac0"].forEach((c, i) => q.add(new THREE.RingGeometry(3.3 - i * 0.24, 3.54 - i * 0.24, 48, 1, 0, Math.PI), lam("rb" + c, () => ({ color: c, side: THREE.DoubleSide })))); box(q, wood(), -0.06, -3.5, -0.06, 0.06, 2.1, -0.02); });
    this.pose.village = (f) => {
      cs.forEach((c, i) => { c.position.x = X + [-5.5, -1.6, 2.6, 6.2][i] + 0.12 * Math.sin(f * 0.04 + i); c.rotation.z = 0.03 * Math.sin(f * 0.07 + i * 2); });
      cn.forEach((c, i) => { const [a, j] = DROPS[i], u = clamp01((f - a) / 7); c.visible = f < a + 7; c.position.set(X + JARS[j], 1.24 - 0.3 * u * u, 0); });
      const y = pop(f, 206, 7), g2 = pop(f, 213, 7), w = seg(f, 205, 214), cx = X + 0.35; const at = (m: THREE.Mesh, x: number, s: number, rot = 0) => { m.position.set(cx + x, 1.6, -0.5); m.scale.setScalar(Math.max(0.001, s)); m.rotation.z = rot; m.visible = s > 0.01; };
      at(lp, lerp(-0.52, -0.72, w), 1); at(li, -0.02, 1 - seg(f, 201, 206), -1.2 * seg(f, 201, 206)); at(ly, lerp(0, -0.24, w), 1.12 * y, 0.6 * (1 - y)); at(lg, lerp(0.52, 0.26, w), 1); at(l2, 0.74, g2, -0.8 * (1 - g2));
      const s = spinV(f), z = clamp01((f - 288) / 7); disc.rotation.y = s; lump.visible = f < 286; lump.rotation.y = s; const q = 0.12 * Math.sin(f * 0.9) * (f > 262 ? 1.6 : 0.6); lump.scale.set(1 + q, 1 - q, 1 + q);
      cp.g.visible = f >= 286; const sq = 0.18 * Math.sin(Math.PI * clamp01((f - SLAM) / 8)); cp.set(WHEEL[0], WHEEL[1] + 0.3 * (1 - z * z), WHEEL[2], 0.56, -0.12, f - 300, 1); cp.g.scale.y = 0.56 * (1 - sq);
      rp.set(X + 3.6, 0, 0.35, 1.12, f < 296 ? -0.55 : -0.55 + 0.35 * seg(f, 300, 310), f, f >= 296 && f < 312 ? 1.4 : 1, 2); rp.g.position.y = f > 310 ? 0.08 * Math.abs(Math.sin((f - 310) * 0.33)) : 0;
      const r = pop(f, 314, 16); rb.visible = r > 0.01; rb.position.set(X + 2.6, lerp(-4, 2.0, r), -3.0); rb.scale.setScalar(0.58); rb.rotation.z = 0.05 * Math.sin((f - 314) * 0.35) * Math.exp(-Math.max(0, f - 314) / 16);
    };
  }

  /** the records hall: shelves between tall windows, the storybook shut on the desk, the empty drawer */
  private buildHall() {
    const X = SET_X.hall, G0 = this.sets.hall, b = new Batch(), r = rng(17), H = 5.6, zb = -4;
    ground(b, lam("hallF", () => ({ map: tileTex("hallF2", "#d9c3a0", "#a8705a") })), X - 9, X + 9, zb, 9, 2.4); const wl = lam("hallW", () => ({ map: panelTex("hallW", "#b98a68", "#96694e", "#dcb48c") }));
    const wins = [-2.45, 2.1, 6.4, -6.9].map((x) => [X + x - 0.85, 0.9, X + x + 0.85, 5.0]); this.holed(b, wl, X - 9, X + 9, H, zb, wins, 2.2); const wf = col("winB", "#7a5340"); for (const w of wins) { this.frame(b, wf, w[0], w[1], w[2], w[3], zb, 0.1, 0.12); box(b, wf, (w[0] + w[2]) / 2 - 0.03, w[1], zb, (w[0] + w[2]) / 2 + 0.03, w[3], zb + 0.06); for (const y of [2.2, 3.6]) box(b, wf, w[0], y, zb, w[2], y + 0.05, zb + 0.06); }
    for (const s of [-1, 1]) box(b, wl, s > 0 ? X + 9 : X - 9.2, 0, zb, s > 0 ? X + 9.2 : X - 9, H, 9, 2.2);
    const BC = ["#a8504c", "#4f8f84", "#c99a4a", "#5f6fa0", "#8a5a78", "#7a8f58", "#d8b47c"];
    const shelf = (x0: number, x1: number, z: number, h: number) => { const w = wood(); box(b, w, x0, 0, z, x0 + 0.07, h, z + 0.42, 1); box(b, w, x1 - 0.07, 0, z, x1, h, z + 0.42, 1); box(b, w, x0, 0, z, x1, h, z + 0.03, 1); const n = Math.round(h / 0.56); for (let i = 0; i <= n; i++) { const y = (i * (h - 0.06)) / n; box(b, w, x0, y, z, x1, y + 0.05, z + 0.42, 1); if (i === n) break; let x = x0 + 0.1; while (x < x1 - 0.2) { const t = 0.05 + r() * 0.07, hh = 0.28 + r() * 0.15, c = BC[Math.floor(r() * 7)]; if (r() < 0.93) box(b, col("bk" + c, c), x, y + 0.05, z + 0.06, x + t, y + 0.05 + hh, z + 0.34 + r() * 0.05); x += t + 0.006; } } };
    shelf(X - 5.9, X - 3.5, zb + 0.02, 4.6); shelf(X - 1.4, X + 1.05, zb + 0.02, 4.6); shelf(X + 3.15, X + 5.4, zb + 0.02, 4.6); box(b, col("rail", "#6f6a78"), X - 6, 3.2, zb + 0.5, X + 5.5, 3.26, zb + 0.55);
    // cabinet with the PYGG drawer (centre DRAWER)
    const [dx, dy, dz] = DRAWER, cw = lam("cabW", () => ({ map: panelTex("cabW", "#a8764e", "#80543a", "#cf9e70") })); box(b, cw, dx - 0.72, 0, dz - 0.75, dx - 0.52, 1.3, dz, 0.6); box(b, cw, dx + 0.52, 0, dz - 0.75, dx + 0.72, 1.3, dz, 0.6); box(b, cw, dx - 0.72, 1.18, dz - 0.75, dx + 0.72, 1.3, dz + 0.03, 1.4); box(b, cw, dx - 0.52, 0, dz - 0.75, dx + 0.52, 0.78, dz, 1); box(b, col("cabD", "#4a3034"), dx - 0.52, 0.78, dz - 0.75, dx + 0.52, 1.18, dz - 0.7);
    for (const y of [0.1, 0.44]) { box(b, cw, dx - 0.5, y, dz, dx + 0.5, y + 0.3, dz + 0.03, 1); b.add(new THREE.SphereGeometry(0.035, 12, 8).translate(dx, y + 0.12, dz + 0.05), gold()); }
    // desk with book piles
    const dk = lam("deskB", () => ({ map: planksHD(), color: "#b9805c" })), [hx, hy, hz] = HBOOK; box(b, dk, hx - 1.7, hy - 0.08, hz - 0.8, hx + 1.35, hy - 0.001, hz + 0.75, 2); for (const x of [-1.6, 1.25]) for (const z of [-0.7, 0.65]) box(b, wood(), hx + x - 0.05, 0, hz + z - 0.05, hx + x + 0.05, hy - 0.08, hz + z + 0.05);
    for (const [px, pz, y0, n] of [[-1.35, -0.5, hy, 5], [-2.6, 0.2, 0, 6], [4.3, -0.9, 0, 8]] as number[][]) { let y = y0; for (let i = 0; i < n; i++) { const c = BC[(i * 3 + n) % 7], h = 0.07 + 0.03 * ((i * 5) % 3), o = 0.04 * Math.sin(i * 2.3), w = 0.24 + 0.03 * (i % 3); box(b, col("bk" + c, c), hx + px + o - w, y, hz + pz - 0.19, hx + px + o + w, y + h, hz + pz + 0.19); box(b, col("bkp", "#f2e8d2"), hx + px + o - w + 0.02, y + 0.012, hz + pz + 0.17, hx + px + o + w - 0.02, y + h - 0.012, hz + pz + 0.194); y += h; } } b.build(G0);
    for (let i = 0; i < 1; i++) { const cb = new Batch(); for (let k = 0; k < 18; k++) { const h = -4 + r() * 9; cb.add(boxGeo(V(-4, -40, -3), V(4, h, 3), 16), lam("twa", () => ({ map: towerTex("a", "#c08a6c", "#6d7a96") })), M4(X + (k - 9) * 9, 0, -90 - r() * 40)); } cb.build(G0); }
    const dr = grp(G0, (q) => { box(q, cw, -0.5, -0.19, 0, 0.5, 0.19, 0.035, 1); box(q, cw, -0.48, -0.19, -0.66, -0.45, 0.14, 0, 1); box(q, cw, 0.45, -0.19, -0.66, 0.48, 0.14, 0, 1); box(q, cw, -0.48, -0.19, -0.66, 0.48, 0.14, -0.63, 1); box(q, lam("drIn", () => ({ map: stainTex("drIn", ["#e6cfa4", "rgba(255,255,255,0.2)", "rgba(120,80,50,0.12)"]) })), -0.45, -0.19, -0.63, 0.45, -0.165, 0); for (const s of [-1, 1]) q.add(new THREE.SphereGeometry(0.035, 12, 8).translate(s * 0.38, 0, 0.06), gold()); box(q, gold(), -0.27, -0.125, 0.035, 0.27, 0.125, 0.045); });
    const lab = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.21), lam("pyggL", () => ({ map: ctex("pyggL", 512, 215, (g) => { g.fillStyle = "#fbf1d8"; g.fillRect(0, 0, 512, 215); g.fillStyle = "#241726"; g.font = "900 160px 'DejaVu Sans', Arial, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("PYGG", 256, 116); }) }))); lab.position.set(0, 0, 0.048); dr.add(lab);
    const ld = grp(G0, (q) => { for (const s of [-0.24, 0.24]) q.add(rod(V(s, 0.08, 0.55), V(s, 3.3, 0), 0.03), wood()); for (let i = 0; i < 9; i++) { const k = 0.07 + i * 0.105; q.add(rod(V(-0.24, 0.08 + 3.22 * k, 0.55 * (1 - k)), V(0.24, 0.08 + 3.22 * k, 0.55 * (1 - k)), 0.022), wood()); } for (const s of [-0.24, 0.24]) q.add(new THREE.CylinderGeometry(0.08, 0.08, 0.05, 18).rotateX(Math.PI / 2).translate(s, 0.08, 0.55), col("rail", "#6f6a78")); });
    const tm = this.tome(G0, HBOOK, 1, "#3f6fb0", "#f2c95c"), pv = grp(tm.root, (q) => { this.cut(q, "h2", "#a8cf7a", Array.from({ length: 14 }, (_, i) => [-0.42 + (0.84 * i) / 13, 0.3 * Math.sin((Math.PI * i) / 13) + 0.02] as [number, number]), 0.5, 0, -0.35, 1, 0.02); const hp: [number, number][] = [[-0.09, 0], [-0.09, 0.16], [0.09, 0.16], [0.09, 0]], rf: [number, number][] = [[-0.12, 0.15], [0, 0.28], [0.12, 0.15]]; for (const [x, c, d] of [[0.25, "#f0d8a4", "#cf6a4c"], [0.72, "#e8b48c", "#5f8fa8"]] as [number, string, string][]) { this.cut(q, "hs" + c, c, hp, x, 0, -0.15, 1.2, 0.015); this.cut(q, "rf" + d, d, rf, x, 0, -0.145, 1.2, 0.015); } q.add(new THREE.LatheGeometry([[0, 0], [0.05, 0], [0.08, 0.07], [0.05, 0.14], [0.055, 0.16]].map(([p, z]) => new THREE.Vector2(p, z)), 20), col("clayL", "#c9784c"), M4(0.5, 0, 0.1)); }); pv.position.y = 0.055;
    const fl = [0, 1, 2, 3].map((i) => grp(G0, (q) => { const c = BC[i * 2 % 7]; box(q, col("bk" + c, c), -0.17, -0.03, -0.12, 0.17, 0.03, 0.12); box(q, col("bkp", "#f2e8d2"), -0.15, -0.02, -0.1, 0.175, 0.02, 0.124); }));
    this.pose.hall = (f) => {
      tm.set(coverHall(f)); pv.scale.y = Math.max(0.01, 1 - seg(f, 343, 353)); pv.visible = f < 353; ld.position.set(ladderX(f), 0, zb + 0.52); dr.position.set(dx, dy, dz + 0.001 + 0.58 * drawer(f));
      fl.forEach((g, i) => { const a = 380 + i * 11, u = (f - a) / 22; g.visible = u > 0 && u < 1; g.position.set(X - 0.75 - 1.5 * u - 0.15 * i, 1.35 + 2.6 * u * (1 - u) * 1.6 - 1.32 * u * u, -0.9 + 0.2 * i); g.rotation.set(u * 5, u * 3 + i, 0.4); });
      this.lamps.hall = [[X, 2.4, 2.6, 6.5], [X + 2.2, 2.2, 1.2, 4]]; this.lampCol.hall = [1.05, 0.76, 0.5];
    };
  }

  /** Java, five hundred years ago: brick gate, palms, rice terraces, a volcano; a stall of clay pigs under oil lamps */
  private buildJava() {
    const X = SET_X.java, G0 = this.sets.java, b = new Batch(), r = rng(41), br = lam("brickJ", () => ({ map: ctex("brickJ", 512, 512, (g, q) => { g.fillStyle = "#7c4238"; g.fillRect(0, 0, 512, 512); for (let y = 0; y < 16; y++) for (let x = -1; x < 8; x++) { g.fillStyle = ["#c46a4c", "#b85f46", "#cc7654", "#ad5742"][Math.floor(q() * 4)]; g.fillRect(x * 64 + (y % 2) * 32 + 3, y * 32 + 3, 58, 26); } blotches(g, q, 512, 512, 30, ["rgba(255,220,170,0.12)", "rgba(50,20,50,0.12)"], 30, 110); }) }));
    ground(b, lam("earthJ", () => ({ map: stainTex("earthJ", ["#b08a6c", "rgba(255,230,190,0.16)", "rgba(70,40,60,0.14)"]) })), X - 40, X + 40, -40, 26, 5);
    // split gate
    for (const s of [-1, 1]) { for (let i = 0; i < 8; i++) { const w = 3.2 - i * 0.36, y = i * 0.72, d = 0.95 - i * 0.07; const x0 = X + s * 1.15, x1 = X + s * (1.15 + w); box(b, br, Math.min(x0, x1), y, -8 - d, Math.max(x0, x1), y + 0.6, -8 + d, 1.6); box(b, col("stoneJ", "#d8b896"), Math.min(x0, x1 + s * 0.08), y + 0.6, -8 - d - 0.08, Math.max(x0, x1 + s * 0.08), y + 0.72, -8 + d + 0.08); } box(b, br, s > 0 ? X + 4.3 : X - 16, 0, -8.35, s > 0 ? X + 16 : X - 4.3, 1.7, -7.7, 1.6); box(b, col("stoneJ", "#d8b896"), s > 0 ? X + 4.3 : X - 16, 1.7, -8.45, s > 0 ? X + 16 : X - 4.3, 1.84, -7.6); }
    // terraces, volcano
    for (const [cx, cz, R, n] of [[-26, -44, 26, 8], [24, -50, 30, 9], [-4, -74, 34, 7]]) for (let i = 0; i < n; i++) { const q = R * (1 - i * 0.095); b.add(new THREE.CylinderGeometry(q, q + 0.3, 1.25, 44).translate(0, 0.62 + i * 1.25, 0), col("ter" + (i % 2), i % 2 ? "#6f9f5c" : "#8fb865"), M4(X + cx, 0, cz)); b.add(new THREE.CylinderGeometry(q - 0.5, q - 0.5, 0.06, 44).translate(0, 1.27 + i * 1.25, 0), col("paddy", "#7fb0b8"), M4(X + cx, 0, cz)); }
    b.add(new THREE.CylinderGeometry(11, 95, 82, 40).translate(0, 38, 0), col("volc", "#6f6aa0"), M4(X - 28, 0, -240)); b.add(new THREE.CylinderGeometry(10.9, 24, 12, 40).translate(0, 73.2, 0), col("volcT", "#a79ccb"), M4(X - 28, 0, -240));
    // palms
    const palm = (x: number, z: number, h: number, a: number) => { const k = a; let p = V(x, 0, z); const n = 7; for (let i = 1; i <= n; i++) { const t = i / n, q = V(x + Math.cos(k) * 0.9 * t * t, h * t, z + Math.sin(k) * 0.5 * t * t); b.add(rod(p, q, 0.16 - 0.08 * (i - 1) / n, 0.16 - 0.08 * t), col("ptrunk", "#9a7258")); p = q; } for (let i = 0; i < 9; i++) { const y = (i / 9) * 6.2832 + k, dr0 = 0.25 + 0.25 * (i % 2); let c = p.clone(); for (let j = 1; j <= 4; j++) { const t = j / 4, q = V(p.x + Math.cos(y) * 2.0 * t, p.y + 0.55 * t - (0.95 + dr0) * t * t * 1.3, p.z + Math.sin(y) * 2.0 * t), g = new THREE.BoxGeometry(0.42 * (1.1 - t * 0.75), 0.03, c.distanceTo(q) * 1.1), m = new THREE.Matrix4().lookAt(c, q, V(0, 1, 0)); g.applyMatrix4(m).translate((c.x + q.x) / 2, (c.y + q.y) / 2, (c.z + q.z) / 2); b.add(g, col("pleaf" + (i % 2), i % 2 ? "#5f9a5a" : "#4c8656")); c = q; } } for (let i = 0; i < 4; i++) b.add(new THREE.SphereGeometry(0.13, 12, 10).translate(p.x + 0.2 * Math.cos(i * 1.6), p.y - 0.12, p.z + 0.2 * Math.sin(i * 1.6)), col("coco", "#7a5340")); };
    palm(X - 4.6, -3.6, 5.6, 2.6); palm(X + 5.0, -4.4, 6.4, 0.4); palm(X + 7.6, -9.5, 7.2, 0.9); palm(X - 8.0, -10, 7.4, 2.2); palm(X - 9.5, -2, 5.8, 2.9); palm(X + 9.5, 0.5, 5.6, 0.2);
    // two huts behind
    for (const [x, z, c] of [[-5.6, -5.6, "#c79a68"], [5.8, -6.0, "#b98a5e"]] as [number, number, string][]) { box(b, lam("hut" + c, () => ({ map: panelTex("hut" + c, c, "#8a6446", "#e0bb8a") })), X + x - 1.5, 0.35, z - 1.2, X + x + 1.5, 2.2, z + 1.2, 1); b.add(new THREE.ConeGeometry(2.6, 1.7, 4).rotateY(Math.PI / 4).scale(1.05, 1, 0.85).translate(0, 3.0, 0), col("thatch", "#a8805a"), M4(X + x, 0, z)); for (const s of [-1, 1]) for (const q of [-1, 1]) box(b, wood(), X + x + s * 1.35 - 0.08, 0, z + q * 1.05 - 0.08, X + x + s * 1.35 + 0.08, 0.35, z + q * 1.05 + 0.08); }
    // the stall
    const cw = lam("cntr", () => ({ map: planksHD(), color: "#c99a6c" })); box(b, cw, X - 2.3, COUNTER - 0.07, -0.35, X + 2.3, COUNTER, 0.6, 1.4); box(b, lam("cloth", () => ({ map: tileTex("clothJ", "#a8485a", "#d8a04c") })), X - 2.32, 0.12, 0.61, X + 2.32, COUNTER - 0.02, 0.63, 0.7); for (const x of [-2.2, 2.2]) { box(b, wood(), X + x - 0.06, 0, -1.3, X + x + 0.06, 2.75, -1.18); box(b, wood(), X + x - 0.06, 0, 0.42, X + x + 0.06, 2.75, 0.54); } for (const s of [-1, 1]) b.add(quad(V(X - 2.7, 2.62, s > 0 ? 0.95 : -1.7), V(X + 2.7, 2.62, s > 0 ? 0.95 : -1.7), V(X + 2.7, 3.35, -0.4), V(X - 2.7, 3.35, -0.4), 5, 1), lam("thatchD", () => ({ map: stainTex("thatchD", ["#b98f62", "rgba(255,230,180,0.2)", "rgba(80,50,60,0.18)"]), side: THREE.DoubleSide }))); box(b, wood(), X - 2.4, 2.58, 0.44, X + 2.4, 2.68, 0.52);
    box(b, cw, X - 2.2, 1.42, -1.25, X + 2.2, 1.47, -0.92, 1.4); box(b, cw, X - 2.2, 2.0, -1.25, X + 2.2, 2.05, -0.92, 1.4); b.build(G0);
    const lampAt = (x: number, y: number, z: number) => { grp(G0, (q) => { q.add(rod(V(0, 0.1, 0), V(0, 2.62 - y, 0), 0.01), col("iron", "#4d4f5c")); q.add(new THREE.CylinderGeometry(0.12, 0.05, 0.08, 18), gold()); }).position.set(X + x, y, z); const m = new THREE.Mesh(new THREE.SphereGeometry(0.055, 12, 10).scale(1, 1.7, 1), glow(3.2, 1.9, 0.7)); m.position.set(X + x, y + 0.13, z); m.layers.set(NOINK); G0.add(m); return m; };
    const fl = [[-1.75, 2.0, 0.48], [-0.6, 2.12, 0.48], [0.6, 2.12, 0.48], [1.75, 2.0, 0.48]].map(([x, y, z]) => lampAt(x, y, z)); for (const x of [-1.6, 1.6]) grp(G0, (q) => { cyl(q, br, X + x, 0, -6.6, 0.22, 0.9, 12); }); const gf = [-1.6, 1.6].map((x) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.13, 12, 10).scale(1, 1.8, 1), glow(3.2, 1.8, 0.6)); m.position.set(X + x, 1.1, -6.6); m.layers.set(NOINK); G0.add(m); return m; });
    const ff = Array.from({ length: 26 }, () => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.028, 8, 6), glow(2.2, 2.4, 0.8)); m.position.set(X + (r() - 0.5) * 12, 0.5 + r() * 3.2, -5 + r() * 4.4); m.layers.set(NOINK); G0.add(m); return m; }), fp = ff.map((m) => m.position.clone());
    const hero = this.pig(G0, "terra", "#c4633f", "#a24c33"), side = [-1.85, -1.3, 1.3, 1.85].map((x, i) => ({ x, p: this.pig(G0, "terra" + (i % 2), i % 2 ? "#b85a3c" : "#d07a50", "#9a4a34") })), back = Array.from({ length: 10 }, (_, i) => ({ x: -1.85 + (i % 5) * 0.92, y: i < 5 ? 1.47 : 2.05, p: this.pig(G0, "terra" + (i % 2), i % 2 ? "#b85a3c" : "#d07a50", "#9a4a34") }));
    const cn = this.coin(G0), tm = lam("shard", () => ({ color: "#c4633f", side: THREE.DoubleSide })), sh = Array.from({ length: 18 }, (_, i) => { const g = new THREE.SphereGeometry(0.26, 4, 3, r() * 6, 0.7 + r() * 0.4, 0.4 + r() * 1.8, 0.6 + r() * 0.3); g.computeBoundingBox(); const c = g.boundingBox!.getCenter(V(0, 0, 0)); g.translate(-c.x, -c.y, -c.z); const m = new THREE.Mesh(g, tm); m.castShadow = true; G0.add(m); const a = i * 2.4; return { m, c, v: V(Math.cos(a) * (0.35 + r() * 0.75), 1.6 + r() * 1.9, Math.sin(a) * 0.55 + 0.35), w: V(r() * 9, r() * 9, r() * 9) }; });
    const cs = Array.from({ length: 34 }, (_, i) => { const g = this.coin(G0, 0.06), a = i * 2.4; return { g, v: V(Math.cos(a) * (0.25 + r() * 0.85), 2.3 + r() * 2.4, Math.sin(a) * 0.32 + 0.22), w: r() * 9, s: r() }; });
    this.pose.java = (f) => {
      const on = (i: number) => (f < 531 + i * 3 ? 0 : 1), fk = (i: number) => 0.92 + 0.08 * Math.sin(f * 0.8 + i * 2); fl.forEach((m, i) => { m.visible = on(i) > 0; m.scale.set(1, fk(i), 1); }); gf.forEach((m, i) => { m.visible = f > 526; m.scale.set(1, fk(i + 5), 1); });
      ff.forEach((m, i) => { const p = fp[i]; m.position.set(p.x + 0.4 * Math.sin(f * 0.03 + i), p.y + 0.25 * Math.sin(f * 0.05 + i * 2), p.z); m.visible = Math.sin(f * 0.12 + i * 1.7) > -0.2; });
      const t = (i: number) => (Math.PI / 2) * (1 - pop(f, 566 + i * 1.5, 10)), alive = f < HIT, fear = f >= HIT;
      hero.g.visible = alive; hero.set(HERO[0], HERO[1], HERO[2], HS, t(0) * -1 + (f > 680 ? -0.12 * seg(f, 684, 692) : 0), f, f > 690 ? 1.5 : 1); if (f > 589 && f < 604) hero.g.scale.y = HS * (1 - 0.05 * Math.sin(Math.PI * clamp01((f - 596) / 7)));
      side.forEach(({ x, p }, i) => { const away = fear ? Math.sign(x) * 0.12 * pop(f, HIT + 8 + i, 8) : 0; p.set(X + x + away, COUNTER + (fear ? 0.07 * Math.max(0, Math.sin((f - HIT) * 0.6)) * Math.exp(-(f - HIT) / 8) : 0), 0.12, 0.42, t(i + 1) * Math.sign(x) - 0.25 * Math.sign(x), f, fear ? 1.6 : 1, i + 1); });
      back.forEach(({ x, y, p }, i) => p.set(X + x, y, -1.07, 0.38, t(i) * (i % 2 ? 1 : -1), f, fear ? 1.6 : 1, i + 6));
      const c = coinJava(f); cn.visible = c.on; cn.position.set(HERO[0], c.y, HERO[2] - 0.03);
      const T = (f - HIT) / 30, G = 7.5; for (const s of sh) { s.m.visible = fear; if (!fear) continue; const fly = (y0: number, v: number, tt: number) => y0 + v * tt - 0.5 * G * tt * tt; const x = HERO[0] + s.c.x + s.v.x * T, z = HERO[2] + s.c.z + s.v.z * T, over = Math.abs(x - X) < 2.3 && z > -0.35 && z < 0.6, fl0 = over ? COUNTER + 0.03 : 0.03, y = fly(COUNTER + 0.29 + s.c.y, s.v.y, T); const tl = (s.v.y + Math.sqrt(s.v.y ** 2 + 2 * G * (COUNTER + 0.29 + s.c.y - fl0))) / G, q = Math.min(T, tl); s.m.position.set(HERO[0] + s.c.x + s.v.x * q, Math.max(fl0, y), HERO[2] + s.c.z + s.v.z * q); if (T > tl) s.m.position.y = fl0; s.m.rotation.set(s.w.x * q, s.w.y * q, s.w.z * q); }
      for (const s of cs) { s.g.visible = fear; if (!fear) continue; const y0 = COUNTER + 0.25, x1 = HERO[0] + s.v.x * 2, tl0 = (s.v.y + Math.sqrt(s.v.y ** 2 + 2 * G * 0.22)) / G, xe = HERO[0] + s.v.x * tl0, ze = HERO[2] + s.v.z * tl0, over = Math.abs(xe - X) < 2.25 && ze < 0.58 && ze > -0.33, fl0 = over ? COUNTER + 0.012 : 0.012, tl = (s.v.y + Math.sqrt(s.v.y ** 2 + 2 * G * (y0 - fl0))) / G, q = Math.min(T, tl); void x1; s.g.position.set(HERO[0] + s.v.x * q, T > tl ? fl0 + 0.012 * s.s : Math.max(fl0, y0 + s.v.y * q - 0.5 * G * q * q), HERO[2] + s.v.z * q); s.g.rotation.set(T > tl ? -Math.PI / 2 : s.w + q * 11, T > tl ? 0 : q * 5, 0); }
      this.lamps.java = f < 531 ? [[X, 1.4, -6.2, 0.1]] : [[X - 1.2, 2.0, 0.9, 3.4], [X + 1.2, 2.0, 0.9, 3.4], [X, 2.1, -0.4, 2.6], [X, 1.4, -6.2, 4.5]]; this.lampCol.java = [1.5, 0.92, 0.45];
    };
  }

  /** a museum at night: mended pigs on a long shelf, the whole one in a glass case */
  private buildMuseum() {
    const X = SET_X.museum, G0 = this.sets.museum, b = new Batch(), H = 4.4, [cx, cy, cz] = CASE;
    ground(b, lam("musF", () => ({ map: tileTex("musF", "#c9bccf", "#8a7a9c") })), X - 9, X + 9, -2.4, 9, 2.4); const wl = lam("musW", () => ({ map: panelTex("musW", "#8a6f9c", "#6a5484", "#b096c0") })), wins = [[X - 2.1, 1.5, X - 0.7, 3.7], [X + 3.9, 1.0, X + 5.3, 3.7], [X - 6.6, 1.5, X - 5.2, 3.7]]; this.holed(b, wl, X - 9, X + 9, H, -2.4, wins, 1.8); const wt = col("winN", "#e6dcd0"); for (const w of wins) { this.frame(b, wt, w[0], w[1], w[2], w[3], -2.4, 0.09, 0.1); box(b, wt, (w[0] + w[2]) / 2 - 0.025, w[1], -2.4, (w[0] + w[2]) / 2 + 0.025, w[3], -2.34); box(b, wt, w[0], 2.6, -2.4, w[2], 2.65, -2.34); }
    box(b, wt, X - 9, 0, -2.4, X + 9, 0.2, -2.34);
    // plinths with the mended ones
    const pl = lam("plin", () => ({ map: stainTex("plin", ["#d8cdd8", "rgba(255,255,255,0.2)", "rgba(80,60,110,0.12)"]) })); const BX = [-4.1, -3.2, -2.3, -1.4]; for (const x of BX) { box(b, pl, X + x - 0.33, 0, -0.95, X + x + 0.33, 0.9, -0.3); box(b, pl, X + x - 0.37, 0.9, -0.99, X + x + 0.37, 0.96, -0.26); }
    box(b, pl, cx - 0.42, 0, cz - 0.42, cx + 0.42, cy - 0.06, cz + 0.42); box(b, gold(), cx - 0.47, cy - 0.06, cz - 0.47, cx + 0.47, cy, cz + 0.47); for (const s of [-1, 1]) for (const q of [-1, 1]) box(b, gold(), cx + s * 0.44 - 0.012, cy, cz + q * 0.44 - 0.012, cx + s * 0.44 + 0.012, cy + 0.82, cz + q * 0.44 + 0.012); for (const s of [-1, 1]) { box(b, gold(), cx - 0.452, cy + 0.8, cz + s * 0.44 - 0.012, cx + 0.452, cy + 0.824, cz + s * 0.44 + 0.012); box(b, gold(), cx + s * 0.44 - 0.012, cy + 0.8, cz - 0.44, cx + s * 0.44 + 0.012, cy + 0.824, cz + 0.44); }
    for (const x of [-2.9, 2.2]) { for (const s of [-1, 1]) cyl(b, gold(), X + x + s * 0.0, 0, 0.9, 0.0001, 0.001); } for (const x of [X - 4.8, X - 0.25]) { cyl(b, gold(), x, 0, 0.75, 0.13, 0.03, 20); cyl(b, gold(), x, 0.03, 0.75, 0.025, 0.82, 12); b.add(new THREE.SphereGeometry(0.055, 14, 10).translate(x, 0.88, 0.75), gold()); } { let p = V(X - 4.8, 0.78, 0.75); for (let i = 1; i <= 18; i++) { const t = i / 18, q = V(lerp(X - 4.8, X - 0.25, t), 0.78 - 0.5 * 4 * t * (1 - t) * 0.6, 0.75); b.add(rod(p, q, 0.028), col("rope", "#c2475c")); p = q; } }
    box(b, col("bench", "#a8504c"), X + 5.6, 0.32, -1.6, X + 7.4, 0.46, -0.9); b.build(G0);
    const mended = BX.map((x, i) => ({ x, p: this.pig(G0, "mend" + (i % 2), i % 2 ? "#b8694c" : "#c98060", "#96503c", false, { ears: i % 3 === 1 ? 2 : 1, tape: true }) })), hero = this.pig(G0, "terra", "#c4633f", "#a24c33");
    const cone = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.62, 2.6, 36, 1, true), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.0, 0.8, 0.45), transparent: true, opacity: 0.09, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false })); cone.position.set(cx, cy + 1.3, cz); cone.layers.set(NOINK); cone.renderOrder = 3; G0.add(cone);
    grp(G0, (q) => { cyl(q, col("iron", "#4d4f5c"), cx, cy + 2.58, cz, 0.16, 0.24, 20, 0.11); q.add(rod(V(cx, cy + 2.8, cz), V(cx, H + 2, cz), 0.02), col("iron", "#4d4f5c")); });
    const gl = new THREE.Mesh(new THREE.PlaneGeometry(0.86, 0.8), new THREE.MeshBasicMaterial({ map: ctex("sheen2", 256, 256, (g) => { g.clearRect(0, 0, 256, 256); g.fillStyle = "#fff"; for (const [a, k] of [[60, 30], [106, 10]]) { g.beginPath(); g.moveTo(a + 60, 0); g.lineTo(a + 60 + k, 0); g.lineTo(a - 60 + k, 256); g.lineTo(a - 60, 256); g.fill(); } }), transparent: true, opacity: 0.16, depthWrite: false })); gl.position.set(cx, cy + 0.4, cz + 0.45); gl.layers.set(NOINK); gl.renderOrder = 3; G0.add(gl);
    // the scroll
    const n = 40, pg = new THREE.PlaneGeometry(0.96, 1, 1, n), sc = new THREE.Mesh(pg, lam("scrollM", () => ({ map: ctex("scroll", 512, 1024, (g, q) => { g.fillStyle = "#f8edd2"; g.fillRect(0, 0, 512, 1024); blotches(g, q, 512, 1024, 26, ["rgba(255,255,255,0.3)", "rgba(180,140,90,0.12)"], 30, 120); g.strokeStyle = "#c9a45c"; g.lineWidth = 8; g.strokeRect(20, 16, 472, 992); g.strokeStyle = "rgba(120,90,70,0.55)"; g.lineWidth = 7; g.lineCap = "round"; for (let i = 0; i < 5; i++) { g.beginPath(); g.moveTo(70, 70 + i * 34); g.lineTo(440 - (i % 3) * 60, 70 + i * 34); g.stroke(); } g.fillStyle = "#c23a44"; g.font = "900 96px 'DejaVu Sans', Arial, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("UNCLEAR", 256, 330, 440); g.lineWidth = 10; g.strokeStyle = "#c23a44"; g.beginPath(); g.moveTo(60, 396); g.lineTo(452, 396); g.stroke(); }), side: THREE.DoubleSide }))); sc.frustumCulled = false; sc.castShadow = true; G0.add(sc);
    const rl = grp(G0, (q) => { q.add(new THREE.CylinderGeometry(1, 1, 0.96, 24).rotateZ(Math.PI / 2), col("paperR", "#f1e2c0")); }), br = grp(G0, (q) => { q.add(rod(V(-0.54, 0, 0), V(0.54, 0, 0), 0.022), wood()); for (const s of [-1, 1]) q.add(new THREE.SphereGeometry(0.036, 12, 10).translate(s * 0.55, 0, 0), gold()); });
    this.pose.museum = (f) => {
      const k = caseLit(f); mended.forEach(({ x, p }, i) => p.set(X + x, 0.96, -0.62, 0.55, 0.12 - 0.05 * i, f, 1, i)); hero.set(cx, cy, cz, 0.62, f > 868 ? 0.08 * Math.sin((f - 868) * 0.1) : 0, f - 850, f > 938 && f < 958 ? 1.45 : 1);
      (cone.material as THREE.MeshBasicMaterial).opacity = 0.09 * k; cone.visible = k > 0.01; const L = scrollL(f), on = f >= 957; sc.visible = rl.visible = br.visible = on; const P = pg.attributes.position as THREE.BufferAttribute, U = pg.attributes.uv as THREE.BufferAttribute, drop = SCROLL[1] - 0.02;
      for (let i = 0; i <= n; i++) { const s = (i / n) * L, over = Math.max(0, s - drop), z = SCROLL[2] + over + 0.012 * Math.sin(s * 7 + f * 0.3) * (over > 0 ? 0 : 1), y = over > 0 ? 0.02 : SCROLL[1] - s; for (const j of [0, 1]) { P.setXYZ(i * 2 + j, SCROLL[0] + (j ? 0.48 : -0.48), y, z); U.setXY(i * 2 + j, j, 1 - s / 1.92); } if (i === n) { const rr = lerp(0.1, 0.045, clamp01(L / 1.8)); rl.position.set(SCROLL[0], y + rr * (over > 0 ? 1 : 0.3), z + rr); rl.scale.set(1, rr, rr); } }
      P.needsUpdate = U.needsUpdate = true; pg.computeVertexNormals(); br.position.set(...SCROLL);
      this.lamps.museum = [[X - 3.0, 2.6, 1.2, 4.6], [cx, 2.4, 1.0, 0.6 + 3.8 * k], [X + 3.0, 2.6, 1.8, 4.6], [cx, 1.6, 0.6, 0.2 + 1.6 * k]]; this.lampCol.museum = [1.25, 0.86, 0.55];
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
    this.dayNow = s.light === "day";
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

