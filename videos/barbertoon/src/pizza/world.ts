// The pizza-table world: six painted 3D places (built when first needed), the pizza box and its lid, the tiny table,
// lamps, and the per-frame posing. update(id, f, camera) poses everything for shot `id` at frame f (pure function).
import * as THREE from "three";
import { Batch, boxGeo, V, lam, house, prop, quad, Kit } from "./build";
import { rep, ctex, rng, planksHD, beamHD, stoneHD, cobbleHD, grassHD, cloudHD } from "./paint";
import { LIGHTS, LOOK, LightPreset } from "./lights";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Pool, Actor, Fx, stage } from "./cast";
import { FPS, SHOTS, camAt, stampAt, V3, ShotDef, SET_X, SetName, smooth, seg, lerp, pop, miniA, lidA, sinkB, wetB, lidC, sagC, miniC, herMini, lidE, miniF,
  BOX_A, BOX_C, DESK, DOLLS, MINI_R, MINI_H } from "./story";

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
const white = () => col("miniWhite", "#efeae0");
const MINI_LEGS = [0.5, 2.6, 4.7];
/** the tiny plastic table (three legs), base at y = 0 */
const miniTable = (b: Batch, x: number, y: number, z: number, r = MINI_R, h = MINI_H, mat: THREE.Material = white(), sq = false) => {
  const m = M4(x, y, z), top = 0.13 * h;
  b.add(new THREE.CylinderGeometry(r, r * 0.97, top, sq ? 6 : 40).translate(0, h - top / 2, 0), mat, m);
  b.add(new THREE.TorusGeometry(r * 0.8, r * 0.035, 6, 36).rotateX(Math.PI / 2).translate(0, h, 0), mat, m);
  for (const a of MINI_LEGS) {
    const c = Math.cos(a), s = Math.sin(a);
    b.add(rod(V(c * r * 0.82, 0, s * r * 0.82), V(c * r * 0.68, h - top, s * r * 0.68), r * 0.07, r * 0.1), mat, m);
    b.add(new THREE.SphereGeometry(r * 0.1, 10, 8).scale(1, 0.6, 1).translate(c * r * 0.82, r * 0.05, s * r * 0.82), mat, m);
  }
};
const pizza = (b: Batch, x: number, y: number, z: number, r: number, seed = 5, bare = false) => {
  const q = rng(seed), m = (dx: number, dy: number, dz: number, ry = 0) => M4(x + dx * r, y + dy * r, z + dz * r, ry, r);
  b.add(new THREE.CylinderGeometry(0.96, 0.9, 0.05, 48).translate(0, 0.025, 0), lam("crustM", () => ({ map: crustTex() })), m(0, 0, 0));
  b.add(new THREE.TorusGeometry(0.93, 0.075, 12, 56).rotateX(Math.PI / 2).scale(1, 0.85, 1).translate(0, 0.06, 0), lam("crustM", () => ({ map: crustTex() })), m(0, 0, 0));
  const ch = new THREE.CircleGeometry(0.89, 48).rotateX(-Math.PI / 2).translate(0, 0.075, 0);
  b.add(ch, lam("cheeseM", () => ({ map: cheeseTex() })), m(0, 0, 0));
  if (bare) return;
  const pm = lam("peppM", () => ({ map: peppTex() }));
  for (const [a, d] of [[0.3, 0.62], [1.25, 0.6], [2.2, 0.66], [3.15, 0.6], [4.1, 0.64], [5.2, 0.62], [0.8, 0.2], [2.9, 0.24], [5.0, 0.18]]) b.add(new THREE.CylinderGeometry(0.15, 0.155, 0.03, 24).translate(0, 0.09, 0), pm, m(Math.cos(a) * d, 0, Math.sin(a) * d, q() * 6));
  for (let i = 0; i < 9; i++) { const a = i * 0.72 + 0.7, d = 0.38 + 0.36 * q(); b.add(new THREE.TorusGeometry(0.042, 0.02, 8, 16).rotateX(Math.PI / 2).translate(0, 0.095, 0), col("oliveM", "#57527c"), m(Math.cos(a) * d, 0, Math.sin(a) * d)); }
  for (let i = 0; i < 9; i++) { const a = i * 0.7 + 0.35, d = 0.4 + 0.38 * q(); b.add(new THREE.SphereGeometry(0.06, 10, 6).scale(1, 0.22, 0.55).translate(0, 0.095, 0), col("basilM", "#6f9a58"), m(Math.cos(a) * d, 0, Math.sin(a) * d, q() * 6)); }
};
/** pizza box: static base in batch b; returns the moving lid (hinge along the back edge) */
class Lid {
  g = new THREE.Group(); top: THREE.Mesh; private base: Float32Array;
  constructor(parent: THREE.Object3D, x: number, y: number, z: number, public half: number, h: number, teeth = false) {
    const w = half + 0.012, n = 14;
    this.g.position.set(x, y + h, z - half - 0.008);
    const geo = new THREE.PlaneGeometry(2 * w, 2 * w, n, n).rotateX(-Math.PI / 2).translate(0, 0.004, w);
    this.top = new THREE.Mesh(geo, kraft()); this.top.castShadow = true; this.top.receiveShadow = true; this.top.frustumCulled = false;
    this.base = (geo.attributes.position.array as Float32Array).slice();
    this.g.add(this.top);
    const b = new Batch(), t = 0.016 * (half / 0.43), sk = h * 0.8;
    box(b, kraft(), -w, -sk, 2 * w - t, w, 0.004, 2 * w, 1); // front skirt
    box(b, kraft(), -w, -sk, 0.02, -w + t, 0.004, 2 * w - t, 1); box(b, kraft(), w - t, -sk, 0.02, w, 0.004, 2 * w - t, 1);
    b.build(this.g);
    if (teeth) {
      const tb = new Batch(), tg = new THREE.Group(); tg.name = "teeth";
      for (let i = 0; i < 8; i++) tb.add(new THREE.ConeGeometry(0.045, 0.12, 4).rotateX(Math.PI).translate(-w + (i + 0.5) * (2 * w) / 8, -sk - 0.05, 2 * w - 0.012), white());
      tb.build(tg); this.g.add(tg);
    }
    parent.add(this.g);
  }
  set(angle: number, sag = 0) {
    this.g.rotation.x = -angle;
    const p = this.top.geometry.attributes.position as THREE.BufferAttribute, w = this.half;
    for (let i = 0; i < p.count; i++) { const x = this.base[i * 3] / w, z = (this.base[i * 3 + 2] - w) / w; p.setY(i, this.base[i * 3 + 1] - sag * Math.max(0, 1 - x * x) * Math.max(0, 1 - z * z)); }
    p.needsUpdate = true; this.top.geometry.computeVertexNormals();
  }
  teeth(k: number) { const t = this.g.getObjectByName("teeth"); if (t) { t.visible = k > 0.01; t.scale.set(1, Math.max(0.01, k), 1); } }
}
const boxBase = (b: Batch, x: number, y: number, z: number, half: number, h: number) => {
  const k = kraft(), t = 0.014 * (half / 0.43);
  box(b, k, x - half, y, z - half, x + half, y + t, z + half, 1);
  box(b, k, x - half, y, z + half - t, x + half, y + h, z + half, 1); box(b, k, x - half, y, z - half, x + half, y + h, z - half + t, 1);
  box(b, k, x - half, y, z - half, x - half + t, y + h, z + half, 1); box(b, k, x + half - t, y, z - half, x + half, y + h, z + half, 1);
};
const grp = (parent: THREE.Object3D, fn: (b: Batch) => void) => { const g = new THREE.Group(), b = new Batch(); fn(b); b.build(g); parent.add(g); return g; };
/** round cafe table with a cloth, top at y */
const cafe = (b: Batch, x: number, y: number, z: number, r: number, key: string, c: string) => {
  const m = lam("cloth" + key, () => ({ map: rep(checkTex(key, c), 3, 3), side: THREE.DoubleSide }));
  b.add(new THREE.CylinderGeometry(r, r, 0.03, 44).translate(0, -0.015, 0), m, M4(x, y, z));
  const sk = new THREE.CylinderGeometry(r, r * 1.08, 0.34, 72, 1, true), p = sk.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < p.count; i++) if (p.getY(i) < 0) { const a = Math.atan2(p.getZ(i), p.getX(i)), k = 1 + 0.045 * Math.sin(a * 9); p.setXYZ(i, p.getX(i) * k, p.getY(i) + 0.03 * Math.sin(a * 9 + 1), p.getZ(i) * k); }
  sk.computeVertexNormals(); b.add(sk.translate(0, -0.19, 0), m, M4(x, y, z));
  cyl(b, wood(), x, 0, z, 0.06, y - 0.03); cyl(b, wood(), x, 0, z, 0.3, 0.06, 24, 0.22);
};
const chair = (b: Batch, x: number, z: number, ry: number, c = "#a9764e") => {
  const w = col("chair" + c, c), m = M4(x, 0, z, ry), add = (x0: number, y0: number, z0: number, x1: number, y1: number, z1: number) => b.add(boxGeo(V(x0, y0, z0), V(x1, y1, z1), 0, true), w, m);
  add(-0.23, 0.43, -0.22, 0.23, 0.48, 0.22);
  for (const [a, q] of [[-0.2, -0.19], [0.2, -0.19], [-0.2, 0.19], [0.2, 0.19]]) add(a - 0.025, 0, q - 0.025, a + 0.025, 0.43, q + 0.025);
  for (const a of [-0.2, 0.2]) add(a - 0.025, 0.48, -0.215, a + 0.025, 0.98, -0.165);
  for (const y of [0.64, 0.86]) add(-0.2, y, -0.21, 0.2, y + 0.09, -0.17);
};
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
  private sets = Object.fromEntries((["plaza", "box", "ba", "ny", "sea", "garden"] as SetName[]).map((k) => [k, new THREE.Group()])) as Record<SetName, THREE.Group>;
  private built = new Set<SetName>();
  private pose: Partial<Record<SetName, (f: number, t: number) => void>> = {};
  private lamps: Partial<Record<SetName, [number, number, number, number][]>> = {};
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
    ({ plaza: () => this.buildPlaza(), box: () => this.buildBox(), ba: () => this.buildBA(), ny: () => this.buildNY(), sea: () => this.buildSea(), garden: () => this.buildGarden() })[s]();
  }

  // ---------------- places ----------------
  /** a street running away from the camera: houses on both sides, lit windows at night */
  private avenue(G0: THREE.Group, X: number, hw: number, z0: number, n: number, styles: number[], hs: number[], seed: number, lit = false) {
    const b = new Batch(), r = rng(seed), wm = new THREE.MeshBasicMaterial({ map: winGlow(), color: new THREE.Color(1.75, 1.6, 1.35) }), wb = new Batch();
    for (const s of [-1, 1]) {
      let z = z0;
      for (let i = 0; i < n; i++) {
        const w = [6.5, 7, 8][Math.floor(r() * 3)], h = hs[Math.floor(r() * hs.length)], si = styles[Math.floor(r() * styles.length)], cz = z - w / 2;
        house(b, X + s * (hw + 4), cz, -s * Math.PI / 2, w, 8, h, si, 0);
        if (lit) { // glowing panes over the painted windows
          const nw = Math.floor(w / 2.2), fx = X + s * (hw - 0.03);
          for (let fl = 0; fl < Math.floor(h / 2.8); fl++) for (let k = 0; k < nw; k++) {
            if ((fl === 0 && k === Math.floor(nw / 2)) || r() < 0.35) continue;
            const c = cz + ((k + 0.5) / nw - 0.5) * w * 1, y = fl * 2.8 + 0.9, a = V(fx, y, c + s * 0.42), d = V(fx, y, c - s * 0.42);
            wb.add(s < 0 ? quad(d.clone().setZ(c + 0.42), a.clone().setZ(c - 0.42), V(fx, y + 1.25, c - 0.42), V(fx, y + 1.25, c + 0.42)) : quad(V(fx, y, c - 0.42), V(fx, y, c + 0.42), V(fx, y + 1.25, c + 0.42), V(fx, y + 1.25, c - 0.42)), wm);
          }
        }
        z -= w + 0.05;
      }
    }
    b.build(G0); if (lit) wb.build(G0, false);
  }
  private hills(G0: THREE.Group, X: number, c: string, z = -210) {
    const b = new Batch();
    for (const [x, w, h] of [[-150, 110, 34], [-40, 90, 24], [60, 120, 38], [170, 100, 28]]) b.add(new THREE.SphereGeometry(1, 32, 16).scale(w, h, 40), col("hill" + c, c), M4(X + x, -4, z));
    b.build(G0, false);
  }

  /** hook: a sunny square, a family at a table, a street with a clock tower behind */
  private buildPlaza() {
    const X = 0, G0 = this.sets.plaza, b = new Batch();
    ground(b, lam("flagD", () => ({ map: stoneHD("flagHD", ["#cfc4b2", "#c6baa6", "#d8cebd", "#bfb39f"], "#9e927f") })), X - 60, X + 60, -140, 14, 2.4);
    this.avenue(G0, X, 7.5, -7, 9, [0, 6, 4, 2, 7], [7, 8.4, 9.8], 21);
    // clock tower closing the street
    const cream = lam("towerCream", () => ({ map: stainTex("cream", ["#e4d3b0", "rgba(255,250,230,0.25)", "rgba(150,110,80,0.14)"]) }));
    box(b, cream, X - 4, 0, -84, X + 4, 20, -76, 6); box(b, col("trimStone", "#efe3c8"), X - 4.5, 20, -84.5, X + 4.5, 21, -75.5);
    b.add(new THREE.ConeGeometry(5.6, 9, 4).rotateY(Math.PI / 4).translate(0, 25.5, 0), col("towerRoof", "#b8705a"), M4(X, 0, -80));
    b.add(new THREE.CylinderGeometry(2.2, 2.2, 0.4, 32).rotateX(Math.PI / 2), col("clockFace", "#f4ecd8"), M4(X, 15.5, -75.9)); b.add(boxGeo(V(-0.15, 0, 0), V(0.15, 1.7, 0.1)), col("iron", "#4d4f5c"), M4(X, 15.5, -75.6)); b.add(boxGeo(V(0, -0.15, 0), V(1.2, 0.15, 0.1)), col("iron", "#4d4f5c"), M4(X, 15.5, -75.6));
    // trees, planters, parasols further back
    for (const [x, z, h] of [[-5.4, -9, 5], [5.6, -13, 5.4], [-5.6, -24, 5.2], [5.4, -32, 5]]) prop(b, {} as Kit, "tree_default", X + x, 0, z, h, x);
    for (const [x, z, c] of [[-2.9, -7.5, "#c0665a"], [3.1, -8.5, "#5f8fa8"], [-2.6, -17, "#d0a35c"]] as [number, number, string][]) {
      cyl(b, wood(), X + x, 0, z, 0.035, 2.3); b.add(new THREE.ConeGeometry(1.35, 0.55, 8).translate(0, 2.45, 0), col("para" + c, c), M4(X + x, 0, z)); cafe(b, X + x, 0.76, z, 0.5, "w" + c, c); chair(b, X + x - 0.85, z, Math.PI / 2); chair(b, X + x + 0.85, z, -Math.PI / 2);
    }
    // the family's table: long, checked cloth
    const cm = lam("clothA", () => ({ map: rep(checkTex("A", "#5a9a94"), 1, 1), side: THREE.DoubleSide }));
    box(b, cm, X - 0.95, 0.76, -0.98, X + 0.95, 0.8, 0.86, 0.6);
    const n = 40; // wavy cloth drape, front and sides
    const drape = (p: (t: number) => [number, number], out: [number, number]) => { for (let i = 0; i < n; i++) { const e = (t: number, y: number) => { const [x, z] = p(t), k = y < 0.7 ? 0.03 + 0.025 * Math.sin(t * 38) : 0; return V(X + x + out[0] * k, y - (y < 0.7 ? 0.015 * Math.sin(t * 38) : 0), z + out[1] * k); }; const a = i / n, c = (i + 1) / n; b.add(quad(e(a, 0.42), e(c, 0.42), e(c, 0.78), e(a, 0.78), (c) * 3, 0.6, a * 3, 0), cm); } };
    drape((t) => [-0.95 + 1.9 * t, 0.86], [0, 1]); drape((t) => [0.95, 0.86 - 1.84 * t], [1, 0]); drape((t) => [-0.95, -0.98 + 1.84 * t], [-1, 0]);
    for (const [x, z] of [[-0.85, 0.75], [0.85, 0.75], [-0.85, -0.85], [0.85, -0.85]]) box(b, wood(), X + x - 0.04, 0, z - 0.04, X + x + 0.04, 0.76, z + 0.04);
    boxBase(b, X, BOX_A.y, BOX_A.z, BOX_A.half, BOX_A.h); pizza(b, X, BOX_A.y + 0.016, BOX_A.z, 0.385);
    // glasses + a little vase
    for (const [x, z, c] of [[-0.72, 0.5, "#d98a4a"], [0.7, 0.42, "#b8564c"], [0.72, -0.3, "#d98a4a"]] as [number, number, string][]) { cyl(b, col("cup" + c, c), X + x, 0.8, z, 0.04, 0.12, 18, 0.05); cyl(b, col("straw", "#efe6d4"), X + x + 0.015, 0.85, z, 0.006, 0.15, 8); }
    pot(b, X - 2.0, 0.4, 1.15, "#c86a72"); pot(b, X + 2.35, -1.9, 1.3, "#d8b25a");
    b.build(G0); this.hills(G0, X, "#7fa07a");
    const lid = new Lid(G0, X, BOX_A.y, BOX_A.z, BOX_A.half, BOX_A.h, true), mini = grp(G0, (q) => miniTable(q, 0, 0, 0));
    // cheese strings: table legs -> pizza, and box -> lid
    const cm2 = lam("cheeseM", () => ({ map: cheeseTex() })), str: THREE.Mesh[] = [];
    for (let i = 0; i < 9; i++) { const m = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 10, 6), cm2); const p = m.geometry.attributes.position as THREE.BufferAttribute; for (let k = 0; k < p.count; k++) { const w = 0.45 + 2.2 * p.getY(k) ** 2; p.setX(k, p.getX(k) * w); p.setZ(k, p.getZ(k) * w); } m.castShadow = true; m.frustumCulled = false; G0.add(m); str.push(m); }
    const link = (m: THREE.Mesh, a: THREE.Vector3, c: THREE.Vector3, r: number) => { const L = a.distanceTo(c); m.visible = L > 0.015; m.position.copy(a).add(c).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), c.clone().sub(a).normalize()); m.scale.set(r, L, r); };
    this.pose.plaza = (f) => {
      const ang = lidA(f); lid.set(ang, f >= 107 ? 0.02 + 0.02 * Math.sin(f * 0.8) : 0); lid.teeth(pop(f, 94, 7));
      const p = miniA(f); mini.position.set(...p); mini.rotation.set(f > 72 ? 0.18 * seg(f, 76, 90) : 0, 0, f > 72 ? 0.25 * seg(f, 78, 92) : 0);
      const cut = 1 - seg(f, 90, 96);
      for (let i = 0; i < 3; i++) { const a = MINI_LEGS[i], foot = V(Math.cos(a) * MINI_R * 0.82, 0, Math.sin(a) * MINI_R * 0.82), root = V(foot.x * 1.3, 0.848, BOX_A.z + foot.z * 1.3); foot.applyEuler(mini.rotation).add(mini.position); const end = root.clone().lerp(foot, f < 90 ? 1 : cut); link(str[i], root, end, lerp(0.026, 0.011, seg(f, 74, 92)) * (f < 90 ? 1 : cut + 0.01)); if (f < 73) str[i].visible = false; }
      lid.g.updateMatrixWorld(true);
      for (let i = 0; i < 6; i++) { const x = -0.3 + i * 0.12, root = V(x, 0.855, BOX_A.z + 0.2 + 0.05 * (i % 2)), end = lid.g.localToWorld(V(x * 1.06, -0.01, 0.62)); link(str[3 + i], root, end, 0.014); str[3 + i].visible = f >= 109 && ang > 0.05; }
    };
  }

  /** inside the pizza box: a cardboard sauna, open to the sunset at the back */
  private buildBox() {
    const X = SET_X.box, G0 = this.sets.box, b = new Batch(), r = rng(8), k = lam("kraftBig", () => ({ map: cardTex(), side: THREE.DoubleSide }));
    // cheese floor with soft bumps
    const fl = new THREE.PlaneGeometry(13, 17, 90, 110).rotateX(-Math.PI / 2).translate(X, 0, -1.5), p = fl.attributes.position as THREE.BufferAttribute;
    const hgt = (x: number, z: number) => 0.09 * Math.sin(x * 1.7 + 1) * Math.cos(z * 1.3) + 0.05 * Math.sin(x * 3.1 + z * 2.3) - 0.05;
    for (let i = 0; i < p.count; i++) p.setY(i, hgt(p.getX(i) - X, p.getZ(i))); fl.computeVertexNormals();
    const uv = fl.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 2.2, uv.getY(i) * 2.8);
    b.add(fl, lam("cheeseM", () => ({ map: cheeseTex() })));
    // side walls + a low back rim
    b.add(quad(V(X - 5.6, -0.2, 7), V(X - 5.6, -0.2, -9), V(X - 5.6, 4.1, -9), V(X - 5.6, 4.1, 7), 6, 2), k); b.add(quad(V(X + 5.6, -0.2, -9), V(X + 5.6, -0.2, 7), V(X + 5.6, 4.1, 7), V(X + 5.6, 4.1, -9), 6, 2), k);
    box(b, k, X - 5.6, -0.2, -9.25, X + 5.6, 0.75, -9, 2);
    // toppings lying around
    const pm = lam("peppM", () => ({ map: peppTex() }));
    for (const [x, z, s] of [[-3.6, -5.8, 1.0], [2.9, -6.4, 1.1], [-1.0, -5.2, 0.9], [4.1, -2.6, 0.95], [-4.2, -0.8, 1.0], [1.3, 1.5, 0.75], [-1.9, 1.9, 0.7]]) b.add(new THREE.CylinderGeometry(s, s * 1.03, 0.16, 36).translate(0, 0.08, 0), pm, M4(X + x, hgt(x, z) + 0.02, z, r() * 6));
    for (const [x, z] of [[-2.6, -2.9], [2.5, 0.4], [3.6, -4.6], [-4.4, 2.0], [0.4, -7.6]]) b.add(new THREE.TorusGeometry(0.27, 0.13, 12, 26).rotateX(Math.PI / 2).translate(0, 0.1, 0), col("oliveM", "#57527c"), M4(X + x, hgt(x, z), z));
    const leaf = new THREE.SphereGeometry(1, 20, 10).scale(0.55, 0.06, 0.3), lp = leaf.attributes.position as THREE.BufferAttribute; for (let i = 0; i < lp.count; i++) lp.setY(i, lp.getY(i) + 0.22 * lp.getX(i) ** 2); leaf.computeVertexNormals();
    for (const [x, z, a] of [[-2.9, 0.4, 0.4], [3.3, 2.0, 2.2], [1.7, -4.9, 1.2], [-3.9, -3.7, 2.7]]) b.add(leaf, col("basilM", "#6f9a58"), M4(X + x, hgt(x, z) + 0.06, z, a));
    // the world outside: table top, a giant salt shaker, glass and bottle against the sunset
    ground(b, lam("tableOut", () => ({ map: planksHD(), color: "#c9a182" })), X - 90, X + 90, -170, -9.3, 9, -0.6);
    const gl = col("shaker", "#d9c6b8"), cap = col("shakerCap", "#a58f98");
    cyl(b, gl, X - 6.5, -0.6, -30, 2.4, 6.5, 24, 1.8); b.add(new THREE.SphereGeometry(1.9, 24, 12).scale(1, 0.8, 1), cap, M4(X - 6.5, 6.1, -30));
    cyl(b, col("glassBig", "#b7a4b4"), X + 9.5, -0.6, -44, 2.6, 8, 28, 3.3); cyl(b, col("bottle", "#8f7a92"), X + 15, -0.6, -56, 3.2, 12, 28); cyl(b, col("bottle", "#8f7a92"), X + 15, 11.4, -56, 3.2, 3, 28, 1.2); cyl(b, col("bottle", "#8f7a92"), X + 15, 14.4, -56, 1.2, 5, 20);
    b.build(G0); this.hills(G0, X, "#a08a94", -190);
    // the lid overhead: vertex colours darken as it soaks
    const nx = 40, nz = 44, lg = new THREE.PlaneGeometry(11.2, 17.5, nx, nz).rotateX(Math.PI / 2).translate(0, 0, -1), cnt = lg.attributes.position.count;
    lg.setAttribute("color", new THREE.Float32BufferAttribute(new Float32Array(cnt * 3).fill(1), 3));
    const lu = lg.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < lu.count; i++) lu.setXY(i, lu.getX(i) * 2.6, lu.getY(i) * 3);
    const lm = twoTone(new THREE.MeshLambertMaterial({ map: cardTex(), side: THREE.DoubleSide, vertexColors: true })), lid = new THREE.Mesh(lg, lm); lid.position.x = X; lid.receiveShadow = false; lid.castShadow = false; lid.frustumCulled = false; G0.add(lid);
    const spots = Array.from({ length: 15 }, () => [(r() - 0.5) * 9, -7 + r() * 9, 0.7 + r() * 1.2, r() * 0.55]);
    this.pose.box = (f) => {
      const s = sinkB(f), wet = wetB(f), P = lg.attributes.position as THREE.BufferAttribute, C = lg.attributes.color as THREE.BufferAttribute;
      for (let i = 0; i < cnt; i++) {
        const u = (i % (nx + 1)) / nx * 2 - 1, v = Math.floor(i / (nx + 1)) / nz, x = P.getX(i), z = P.getZ(i), q = (z + 2.2) / 6.6;
        const bowl = Math.max(0, 1 - u * u) * Math.exp(-q * q * 1.6), edge = Math.exp(-(((z + 9) / 5) ** 2));
        P.setY(i, 4.1 - s * (2.75 * bowl + 0.75 * edge * (1 - 0.4 * u * u)) + 0.02 * Math.sin(x * 2 + v * 20) * s);
        let d = 0; for (const [sx, sz, sr, st] of spots) { const k2 = smooth((wet - st) / 0.45); if (k2 > 0) d = Math.max(d, smooth((1.12 - Math.hypot(x - sx, (z - sz) * 0.9) / (sr * (0.5 + 1.3 * k2))) * 3) * 0.75); }
        d = Math.max(d, 0.7 * smooth((wet - 0.75) * 4)); C.setXYZ(i, 1 - 0.38 * d, 1 - 0.46 * d, 1 - 0.46 * d);
      }
      P.needsUpdate = true; C.needsUpdate = true; lg.computeVertexNormals();
    };
  }

  /** Buenos Aires, 1974: a pizzeria corner at night, string lights, the avenue and its obelisk */
  private buildBA() {
    const X = SET_X.ba, G0 = this.sets.ba, b = new Batch();
    ground(b, lam("cobbleHD", () => ({ map: cobbleHD() })), X - 70, X + 70, -160, 34, 2.6);
    this.avenue(G0, X, 8, -6, 10, [4, 1, 6, 0, 2], [7, 8.4, 9.8], 33, true); this.avenue(G0, X, 9.5, 28, 4, [4, 1, 6, 0], [7, 8.4], 13, true);
    const ob = lam("obelisk", () => ({ map: stainTex("ob", ["#ddd6cf", "rgba(255,255,255,0.2)", "rgba(110,100,130,0.12)"]) }));
    b.add(new THREE.CylinderGeometry(1.7, 2.9, 34, 4).rotateY(Math.PI / 4).translate(0, 17, 0), ob, M4(X, 0, -88)); b.add(new THREE.ConeGeometry(1.7, 3, 4).rotateY(Math.PI / 4).translate(0, 35.5, 0), ob, M4(X, 0, -88)); box(b, ob, X - 5, 0, -93, X + 5, 1, -83, 4);
    // pizzeria front on the right side street wall, striped awning, brick oven glow
    const wall = lam("pizzWall", () => ({ map: stainTex("pizz", ["#d2a06c", "rgba(255,235,200,0.2)", "rgba(120,70,60,0.16)"]) }));
    box(b, wall, X + 2.1, 0, -5.4, X + 7.4, 4.2, -4.6, 3); box(b, col("trimStone", "#efe3c8"), X + 1.95, 4.2, -5.5, X + 7.5, 4.5, -4.45);
    const win = new THREE.Mesh(new THREE.PlaneGeometry(2.3, 1.6), new THREE.MeshBasicMaterial({ map: winGlow(), color: new THREE.Color(1.7, 1.5, 1.2) })); win.position.set(X + 4.0, 1.75, -4.58); G0.add(win);
    box(b, col("doorBA", "#5f7f8c"), X + 5.6, 0, -4.62, X + 6.7, 2.4, -4.54); box(b, wood(), X + 2.75, 0.85, -4.6, X + 5.25, 0.95, -4.4);
    const aw = lam("awnBA", () => ({ map: ctex("awnBA", 512, 128, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#ece6da" : "#7fb0cc"; g.fillRect(i * 64, 0, 64, 128); } }), side: THREE.DoubleSide }));
    b.add(quad(V(X + 2.4, 2.75, -3.5), V(X + 7.2, 2.75, -3.5), V(X + 7.2, 3.35, -4.6), V(X + 2.4, 3.35, -4.6)), aw); b.add(quad(V(X + 2.4, 2.5, -3.5), V(X + 7.2, 2.5, -3.5), V(X + 7.2, 2.75, -3.5), V(X + 2.4, 2.75, -3.5), 1, 0.3), aw);
    // his table, spare tables, chairs, stack of boxes
    cafe(b, X, BOX_C.y, 0, 0.72, "BA", "#b8564c"); boxBase(b, X, BOX_C.y, BOX_C.z, BOX_C.half, BOX_C.h); pizza(b, X, BOX_C.y + 0.015, BOX_C.z, 0.355, 9);
    for (const [x, z] of [[-3.3, -3.4], [3.2, -2.3], [-2.9, 1.0]]) { cafe(b, X + x, 0.78, z, 0.55, "BA", "#b8564c"); chair(b, X + x - 0.85, z, Math.PI / 2); chair(b, X + x + 0.8, z + 0.1, -Math.PI / 2 - 0.3); cyl(b, col("candle", "#efe0c0"), X + x, 0.78, z, 0.035, 0.12, 10); const fl = new THREE.Mesh(new THREE.SphereGeometry(0.035, 10, 8).scale(1, 1.6, 1), glow(3.2, 1.9, 0.7)); fl.position.set(X + x, 0.95, z); fl.layers.set(NOINK); G0.add(fl); }
    for (let i = 0; i < 6; i++) box(b, kraft(), X + 1.45 + 0.03 * (i % 2), 0.02 + i * 0.105, -2.6, X + 2.3 + 0.03 * (i % 3), 0.115 + i * 0.105, -1.76, 1);
    lampPost(b, G0, X - 2.2, -2.4, 3.1, true); lampPost(b, G0, X + 6.9, 0.6, 3.1, true); lampPost(b, G0, X - 6.2, -14, 3.1, true); lampPost(b, G0, X + 6.2, -20, 3.1, true); lampPost(b, G0, X - 6.2, -34, 3.1, true);
    bulbs(b, G0, V(X - 2.2, 3.3, -2.4), V(X + 2.4, 3.5, -4.3), 11, 0.5, WARMB); bulbs(b, G0, V(X - 7.6, 5.2, -9), V(X + 7.6, 5.2, -9), 17, 1.1, WARMB); bulbs(b, G0, V(X - 7.6, 5.4, -17), V(X + 7.6, 5.4, -17), 15, 1.1, WARMB); bulbs(b, G0, V(X - 7.6, 5.6, -28), V(X + 7.6, 5.6, -28), 13, 1.1, WARMB);
    pot(b, X - 1.75, -3.2, 1.2, "#c86a72"); pot(b, X + 1.9, 0.95, 0.9, "#d8b25a"); b.build(G0);
    this.lamps.ba = [[X - 1.9, 2.6, 0.7, 5.5], [X + 3.6, 2.2, -3.2, 6], [X - 2.2, 3.1, -2.2, 5], [X, 4.5, -10, 11]];
    // idea bulb over his head
    const bulb = new THREE.Group(), bm = glow(1, 1, 1), bs = new THREE.Mesh(new THREE.SphereGeometry(0.13, 20, 16), bm); bs.position.y = 0.16; bulb.add(bs);
    const bb = new Batch(); cyl(bb, col("socket", "#8c8a98"), 0, -0.04, 0, 0.055, 0.1, 14, 0.065); bb.build(bulb); G0.add(bulb);
    const lid = new Lid(G0, X, BOX_C.y, BOX_C.z, BOX_C.half, BOX_C.h), mini = grp(G0, (q) => miniTable(q, 0, 0, 0, MINI_R, 0.075));
    this.pose.ba = (f, t) => {
      lid.set(lidC(f), sagC(f)); mini.visible = f >= 376; mini.position.set(...miniC(f));
      const on = f < 452 ? 1 : (Math.floor(f / 2) % 2 ? 0.25 : 1) * (1 - seg(f, 458, 462)), k = pop(f, 360, 9); // flickers out on "never got rich"
      bulb.visible = f >= 361 && f < 474; bulb.position.set(X + 0.02 + 1.02 * seg(f, 447, 460), 2.02 + 0.02 * Math.sin(t * 4) - 0.9 * Math.max(0, (f - 464) / 10) ** 2, -0.95); bulb.scale.setScalar(Math.max(0.01, k)); bm.color.setRGB(0.5 + 3.2 * on, 0.45 + 2.4 * on, 0.35 + 0.9 * on);
      this.lamps.ba![0] = f >= 361 && f < 462 ? [X, 2.3, 0.0, 5.5 + 0.8 * on * k] : [X - 1.9, 2.6, 0.7, 5.5];
    };
  }

  /** New York, eleven years later: the patent desk on the steps, towers in the haze */
  private buildNY() {
    const X = SET_X.ny, G0 = this.sets.ny, b = new Batch(), r = rng(5);
    ground(b, lam("swHD", () => ({ map: stoneHD("swHD", ["#d6d0c6", "#cec8be", "#ddd8cf", "#c8c1b6"], "#aaa398") })), X - 80, X + 80, -6.5, 24, 2.6);
    ground(b, lam("asphalt", () => ({ map: stoneHD("asHD", ["#7f828b", "#7a7d86", "#868991", "#757881"], "#6c6f78") })), X - 80, X + 80, -14, -6.5, 3, -0.02); ground(b, lam("swHD", () => ({ map: stoneHD("swHD") })), X - 80, X + 80, -190, -14, 2.6);
    for (let i = -14; i < 15; i++) box(b, col("lane", "#e2cf98"), X + i * 3, -0.015, -10.3, X + i * 3 + 1.4, -0.005, -10.1);
    // towers: near row 26 m back, then further and paler
    const pal: [string, string, string][] = [["a", "#c08a6c", "#6d7a96"], ["b", "#d8c3a0", "#74839c"], ["c", "#a9a6a4", "#66748f"], ["d", "#b9745e", "#6d7a96"], ["e", "#cfae88", "#74839c"]];
    for (const [z, n, w0, lo, hi, gap] of [[-24, 9, 8, 9, 19, 5], [-58, 10, 13, 24, 44, 5], [-110, 11, 19, 36, 70, 0]] as number[][]) for (let i = 0; i < n; i++) {
      const w = w0 * (0.8 + 0.4 * r()), h = lerp(lo, hi, r()), x = X + (i - (n - 1) / 2) * (w0 + 1.6) + (i >= n / 2 ? gap / 2 : -gap / 2) , [kk, a, c] = pal[Math.floor(r() * 5)], m = lam("tw" + kk, () => ({ map: towerTex(kk, a, c) }));
      b.add(boxGeo(V(-w / 2, 0, -w / 2), V(w / 2, h, w / 2), 16), m, M4(x, 0, z)); box(b, col("trimStone", "#efe3c8"), x - w / 2 - 0.3, h, z - w / 2 - 0.3, x + w / 2 + 0.3, h + 0.6, z + w / 2 + 0.3);
      if (r() < 0.45) { cyl(b, wood(), x + w * 0.15, h + 1.6, z, 1.1, 2, 14); b.add(new THREE.ConeGeometry(1.25, 0.9, 14).translate(0, 4.05, 0), col("tank", "#8e6a58"), M4(x + w * 0.15, h, z)); for (const s of [-0.7, 0.7]) box(b, wood(), x + w * 0.15 + s - 0.08, h + 0.6, z - 0.08, x + w * 0.15 + s + 0.08, h + 1.6, z + 0.08); }
    }
    const spire = lam("twb", () => ({ map: towerTex("b", "#d8c3a0", "#74839c") })); // stepped tower with a mast
    for (const [w, y0, y1] of [[14, 0, 52], [10, 52, 72], [6, 72, 84]]) b.add(boxGeo(V(-w / 2, y0, -w / 2), V(w / 2, y1, w / 2), 16), spire, M4(X - 5, 0, -84)); b.add(new THREE.CylinderGeometry(0.2, 1.2, 18, 10).translate(0, 93, 0), col("mast", "#a8a2a0"), M4(X - 5, 0, -84));
    // patent desk, papers, ink pad, lamp
    box(b, col("deskW", "#9a6a4c"), X - 0.95, 0.1, -0.36, X + 0.95, 0.76, 0.34); box(b, col("deskTop", "#b98660"), X - 1.05, 0.76, -0.44, X + 1.05, DESK.y, 0.36); for (const s of [-0.48, 0.48]) box(b, col("deskP", "#ad7a57"), X + s - 0.36, 0.2, 0.34, X + s + 0.36, 0.66, 0.355);
    box(b, col("paperB", "#efe6d2"), X + 0.36, DESK.y, -0.02, X + 0.66, DESK.y + 0.006, 0.36); for (let i = 0; i < 9; i++) box(b, col("paperB", "#efe6d2"), X + 0.72 + 0.012 * (i % 3), DESK.y + i * 0.022, -0.3, X + 0.98 + 0.012 * ((i * 2) % 3), DESK.y + i * 0.022 + 0.018, 0.0);
    // steps + columns on the left, hot-dog-red hydrant, trees, planters
    const st = lam("copeHD", () => ({ map: stoneHD("copeHD") })); for (let i = 0; i < 4; i++) box(b, st, X - 13, i * 0.22, -6.2 - i * 0.5 + 1.5, X - 3.2, (i + 1) * 0.22, -7.2 + 1.5, 2);
    for (let i = 0; i < 4; i++) { cyl(b, st, X - 11.8 + i * 2.5, 0.88, -5.9, 0.42, 4.6, 20, 0.36); box(b, st, X - 12.35 + i * 2.5, 5.4, -6.4, X - 11.25 + i * 2.5, 5.7, -5.4); } box(b, st, X - 13, 5.7, -6.6, X - 3.4, 6.5, -5.3, 2); b.add(new THREE.CylinderGeometry(4.95, 4.95, 1.2, 3).rotateX(-Math.PI / 2).scale(1, 0.32, 1).translate(-8.2, 7.2, -5.95), st, M4(X, 0, 0)); box(b, lam("patWall", () => ({ map: stainTex("pat", ["#cdbda2", "rgba(255,250,230,0.25)", "rgba(110,90,80,0.14)"]) })), X - 12.8, 0.8, -6.9, X - 3.6, 5.8, -6.6, 3);
    box(b, st, X + 3.6, 0, -2.75, X + 6.1, 0.42, -2.0, 2);
    const hr = col("hydrant", "#b8564c"); cyl(b, hr, X + 2.3, 0, 0.7, 0.13, 0.55, 14); b.add(new THREE.SphereGeometry(0.14, 14, 8).translate(0, 0.56, 0), hr, M4(X + 2.3, 0, 0.7)); b.add(new THREE.CylinderGeometry(0.06, 0.06, 0.42, 10).rotateZ(Math.PI / 2).translate(0, 0.38, 0), hr, M4(X + 2.3, 0, 0.7));
    prop(b, {} as Kit, "tree_default", X + 9.6, 0, -4.6, 5.2); prop(b, {} as Kit, "tree_default", X + 2.6, 0, -5.4, 4.6); pot(b, X - 2.4, -2.4, 1.3, "#c86a72"); lampPost(b, G0, X + 7.8, -5.2, 3.4, false); lampPost(b, G0, X - 2.6, -5.6, 3.4, false); b.build(G0);
    // yellow cab driving by in the background
    const cab = grp(G0, (q) => { const y = col("cab", "#dcb052"), d = col("tyre", "#4a4852"), g = col("cabGlass", "#8fa9bd"); box(q, y, -2.1, 0.35, -0.85, 2.1, 0.95, 0.85); box(q, y, -1.1, 0.95, -0.75, 1.2, 1.5, 0.75); box(q, g, -0.95, 1.0, 0.75, 0.0, 1.42, 0.77); box(q, g, 0.1, 1.0, 0.75, 1.05, 1.42, 0.77); box(q, col("cabSign", "#efe6d2"), -0.3, 1.5, -0.2, 0.4, 1.68, 0.2); for (const x of [-1.3, 1.3]) for (const z of [-0.86, 0.86]) q.add(new THREE.CylinderGeometry(0.36, 0.36, 0.14, 20).rotateX(Math.PI / 2), d, M4(x, 0.36, z)); });
    const round = grp(G0, (q) => miniTable(q, 0, 0, 0)), hers = grp(G0, (q) => miniTable(q, 0, 0, 0, MINI_R * 0.94, MINI_H * 1.05, col("miniCream", "#f1e6d6")));
    const stamp = grp(G0, (q) => { cyl(q, col("stampB", "#7a4f3c"), 0, 0, 0, 0.055, 0.05, 18, 0.05); cyl(q, col("stampH", "#b8564c"), 0, 0.05, 0, 0.018, 0.09, 12); q.add(new THREE.SphereGeometry(0.035, 14, 10).translate(0, 0.15, 0), col("stampH", "#b8564c")); });
    const seal = new THREE.Mesh(new THREE.CircleGeometry(0.06, 28).rotateX(-Math.PI / 2), col("seal", "#b8564c")); seal.position.set(X + 0.5, DESK.y + 0.009, 0.2); G0.add(seal);
    this.pose.ny = (f) => {
      cab.position.set(X + lerp(-34, 40, (f - 477) / 215), 0, -9);
      round.visible = f >= 568; const a = seg(f, 572, 588); round.position.set(X - lerp(1.0, 0.16, a), DESK.y, DESK.z + 0.12); hers.visible = f >= 512; hers.position.set(...herMini(f));
      hers.rotation.set(0, 0, 0); stamp.position.set(...stampAt(f)); seal.visible = f >= 557;
    };
  }

  /** the sea front at sunset: three little scenes side by side */
  private buildSea() {
    const X = SET_X.sea, G0 = this.sets.sea, b = new Batch(), r = rng(17);
    ground(b, lam("flagG", () => ({ map: stoneHD("flagHD", ["#cfc4b2", "#c6baa6", "#d8cebd", "#bfb39f"], "#9e927f") })), X - 70, X + 70, -5.2, 26, 2.4);
    ground(b, lam("seaM", () => ({ map: ctex("seaT", 512, 512, (g, q) => { g.fillStyle = "#7f8fb0"; g.fillRect(0, 0, 512, 512); strokes(g, q, 512, 512, 120, "rgba(250,214,176,0.6)", 20, 90); strokes(g, q, 512, 512, 90, "rgba(70,80,130,0.35)", 20, 80); }) })), X - 260, X + 260, -300, -5.2, 14, -1.4);
    const st = lam("copeHD", () => ({ map: stoneHD("copeHD") })); box(b, st, X - 40, 0, -5.2, X + 40, 0.2, -4.7, 2); box(b, st, X - 40, 0.92, -5.25, X + 40, 1.08, -4.65, 2);
    const bal = new THREE.LatheGeometry([[0.07, 0], [0.12, 0.12], [0.13, 0.26], [0.06, 0.5], [0.1, 0.72]].map(([x, y]) => new THREE.Vector2(x, y)), 12);
    for (let i = -52; i < 53; i++) { const x = X + i * 0.42; if (i % 9 === 0) box(b, st, x - 0.2, 0, -5.3, x + 0.2, 1.25, -4.6); else b.add(bal, st, M4(x, 0.2, -4.95)); }
    // far shore: hazy town on both sides of the sun
    for (let i = 0; i < 34; i++) { const x = (i - 17) * 9 + r() * 4, h = 6 + r() * 16, w = 6 + r() * 4; if (Math.abs(x) < 12) continue; b.add(boxGeo(V(-w / 2, -1.4, -3), V(w / 2, h, 3), 16), lam("twe", () => ({ map: towerTex("e", "#cfae88", "#74839c") })), M4(X + x, 0, -150 - r() * 40)); }
    const sail = grp(G0, (q) => { q.add(boxGeo(V(-2.2, -0.4, -0.6), V(2.2, 0.5, 0.6)), col("hull", "#b0705c")); q.add(new THREE.CylinderGeometry(0.06, 0.06, 6, 8).translate(0, 3.4, 0), wood()); q.add(new THREE.ConeGeometry(1.7, 5, 3).scale(1, 1, 0.06).translate(0.9, 3.5, 0), col("sail", "#efe0c8")); });
    lampPost(b, G0, X - 3.0, -3.9, 3.0, true); lampPost(b, G0, X + 3.1, -3.9, 3.0, true); lampPost(b, G0, X + 9.0, -3.9, 3.0, true); lampPost(b, G0, X - 9.2, -3.9, 3.0, true); pot(b, X - 8.1, -2.2, 1.3, "#c86a72"); pot(b, X + 2.6, 0.9, 1.0, "#d8b25a"); pot(b, X + 8.2, -1.2, 1.3, "#c86a72");
    // station 1: a giant pizza box; station 2: a human-size pizza table on a giant pizza
    boxBase(b, X - 5.0, 0.0, -0.9, 0.95, 0.3); pizza(b, X - 5.0, 0.05, -0.9, 0.86, 4);
    pizza(b, X, 0.0, -0.6, 1.75, 6, true); miniTable(b, X, 0.13, -0.6, 0.5, 0.68);
    for (const s of [-1, 1]) { cyl(b, col("stool", "#a9764e"), X + s * 0.8, 0.12, -0.68, 0.2, 0.44, 20, 0.17); cyl(b, col("stoolT", "#b8564c"), X + s * 0.8, 0.56, -0.68, 0.23, 0.05, 20); }
    cyl(b, col("candle", "#efe0c0"), X, 0.81, -0.6, 0.03, 0.14, 10); const fl = new THREE.Mesh(new THREE.SphereGeometry(0.035, 10, 8).scale(1, 1.7, 1), glow(3.4, 2.0, 0.7)); fl.position.set(X, 1.0, -0.6); fl.layers.set(NOINK); G0.add(fl);
    b.build(G0); this.hills(G0, X, "#a08a94", -260);
    const lid = new Lid(G0, X - 5.0, 0, -0.9, 0.95, 0.3), mini = grp(G0, (q) => miniTable(q, 0, 0, 0, 0.1, 0.1));
    this.lamps.sea = [[X - 5.2, 2.0, 1.4, 5], [X, 1.9, 1.5, 4.6], [X + 5.7, 2.0, 1.6, 4.5]];
    this.pose.sea = (f, t) => { lid.set(lidE(f), f < 718 ? 0.2 : 0.06); sail.position.set(X + 16 - (f - 694) * 0.03, -1.0 + 0.1 * Math.sin(t * 1.5), -62); sail.rotation.z = 0.04 * Math.sin(t * 1.3); fl.scale.y = 1 + 0.15 * Math.sin(t * 13); mini.visible = false; };
  }

  /** the garden at night: fairy lights, a lit house, the dolls' dinner on the lawn */
  private buildGarden() {
    const X = SET_X.garden, G0 = this.sets.garden, b = new Batch(), r = rng(29);
    ground(b, lam("lawn", () => ({ map: grassHD(), color: "#c6adc4" })), X - 70, X + 70, -90, 20, 5); const pv = lam("copeHD", () => ({ map: stoneHD("copeHD") }));
    for (let i = 0; i < 11; i++) b.add(new THREE.CylinderGeometry(0.34, 0.36, 0.05, 16).scale(1, 1, 0.75), pv, M4(X - 5.4 + i * 0.85, 0.01, -0.75 + 0.12 * Math.sin(i * 2), i));
    const hb = new Batch(); house(hb, X - 4.5, -14, 0, 8, 8, 7, 0, 0); house(hb, X + 6.5, -20, 0, 7, 8, 7, 6, 0); hb.build(G0); const wm = new THREE.MeshBasicMaterial({ map: winGlow(), color: new THREE.Color(1.75, 1.6, 1.35) }), wb = new Batch();
    for (const [hx, hz, w, n] of [[-4.5, -9.97, 8, 3], [6.5, -15.97, 7, 3]]) for (let fl = 0; fl < 2; fl++) for (let i = 0; i < n; i++) { if (fl === 0 && i === 1) continue; const c = X + hx + ((i + 0.5) / n - 0.5) * w, y = fl * 2.8 + 0.9; wb.add(quad(V(c - 0.42, y, hz), V(c + 0.42, y, hz), V(c + 0.42, y + 1.25, hz), V(c - 0.42, y + 1.25, hz)), wm); } wb.build(G0, false);
    for (let i = -15; i < 16; i++) { const x = X + i * 0.62; box(b, col("fence", "#d9d2c6"), x - 0.2, 0, -5.6, x + 0.2, 1.0, -5.54); b.add(new THREE.ConeGeometry(0.283, 0.2, 4).rotateY(Math.PI / 4).scale(1, 1, 0.15).translate(0, 1.1, 0), col("fence", "#d9d2c6"), M4(x, 0, -5.57)); } for (const y of [0.3, 0.75]) box(b, col("fence", "#d9d2c6"), X - 9.6, y, -5.64, X + 9.6, y + 0.1, -5.6);
    for (const [n, x, z, h] of [["tree_oak", -5.6, -3.6, 5.6], ["tree_fat", 6.4, -3.2, 5.4], ["tree_default", 0.8, -8.5, 6], ["tree_default", 12, -9, 6.5], ["tree_oak", -12, -8, 7], ["plant_bush", 3.9, -3.7, 1.0], ["plant_bush", -2.8, -4.6, 1.1], ["plant_bush", 1.2, -4.9, 0.9]] as [string, number, number, number][]) prop(b, {} as Kit, n, X + x, 0, z, h, x);
    for (let i = 0; i < 34; i++) { const x = -7 + r() * 14, z = -4.6 + r() * 3.0, c = ["#c86a72", "#d8b25a", "#cdbfe0"][i % 3]; b.add(new THREE.SphereGeometry(0.05, 8, 6).translate(0, 0.2, 0), col("fl" + c, c), M4(X + x, 0, z)); cyl(b, col("stem", "#6f9a58"), X + x, 0, z, 0.01, 0.18, 6); }
    // picnic table with the family pizza (where she took it from)
    box(b, wood(), X - 3.7, 0.66, -1.6, X - 1.9, 0.72, -0.85); for (const x of [-3.55, -2.05]) box(b, wood(), X + x - 0.05, 0, -1.3, X + x + 0.05, 0.66, -1.15); boxBase(b, X - 2.75, 0.72, -1.22, 0.33, 0.08); pizza(b, X - 2.75, 0.735, -1.22, 0.29, 12);
    bulbs(b, G0, V(X - 5.3, 3.4, -3.0), V(X + 0.6, 3.2, -4.6), 13, 0.7, WARMB); bulbs(b, G0, V(X + 0.6, 3.2, -4.6), V(X + 6.2, 3.4, -2.7), 13, 0.7, WARMB); cyl(b, wood(), X + 0.6, 0, -4.6, 0.05, 3.25);
    // lantern by the dolls
    const L: V3 = [DOLLS[0] + 0.62, 0, DOLLS[2] - 0.42], im = col("iron", "#4d4f5c"); cyl(b, im, L[0], 0, L[2], 0.1, 0.03, 8); cyl(b, im, L[0], 0.24, L[2], 0.11, 0.06, 8, 0.03); for (const a of [0, 1.57, 3.14, 4.71]) cyl(b, im, L[0] + 0.08 * Math.cos(a), 0.03, L[2] + 0.08 * Math.sin(a), 0.007, 0.21, 6);
    const lg = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.05, 0.15, 14), glow(3.4, 2.0, 0.8)); lg.position.set(L[0], 0.12, L[2]); G0.add(lg); b.build(G0); this.hills(G0, X, "#6f8f86", -170);
    this.lamps.garden = [[L[0] - 0.2, 0.55, L[2] + 0.35, 3.4], [X - 2.2, 2.6, -1.2, 6], [X + 3.0, 2.8, -2.2, 6], [X + 0.4, 2.6, -2.8, 6]];
    const mini = grp(G0, (q) => miniTable(q, 0, 0, 0)), cups = grp(G0, (q) => { for (let i = 0; i < 3; i++) { const a = 0.5 + i * 2.1; cyl(q, col("cupD", "#7fa6b8"), Math.cos(a) * 0.075, 0, Math.sin(a) * 0.05, 0.011, 0.02, 12, 0.014); } });
    const tiny = grp(G0, (q) => { pizza(q, 0, 0, 0, 0.052, 6, true); miniTable(q, 0, 0.004, 0, 0.017, 0.018); });
    this.pose.garden = (f) => {
      const p = miniF(f); mini.visible = !!p; if (p) mini.position.set(...p); const top = DOLLS[1] + MINI_H;
      cups.visible = f >= 945; cups.position.set(DOLLS[0], top + 0.1 * (1 - pop(f, 945, 8)), DOLLS[2]); cups.scale.setScalar(Math.max(0.01, pop(f, 945, 8)));
      tiny.visible = f >= 981; tiny.position.set(DOLLS[0], top + 0.004 + 0.16 * (1 - seg(f, 981, 988)) ** 1, DOLLS[2] + 0.012); cups.position.x += 0;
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

