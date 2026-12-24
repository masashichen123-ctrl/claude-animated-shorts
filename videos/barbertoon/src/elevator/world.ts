// The elevator world: seven painted 3D places (built when first needed), mirrors as openings into flipped rooms, doors,
// the wheelchair, lamps, and the per-frame posing. update(id, f, camera) poses everything for shot `id` at frame f.
import * as THREE from "three";
import { Batch, boxGeo, V, lam, house, prop, quad, Kit } from "./build";
import { rep, ctex, rng, planksHD, beamHD, stoneHD, cobbleHD, grassHD, cloudHD } from "./paint";
import { LIGHTS, LOOK, LightPreset } from "./lights";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Pool, Actor, Fx, stage } from "./cast";
import { FPS, SHOTS, camAt, V3, ShotDef, SET_X, SetName, seg, lerp, clamp01, ZM, doorCar, doorLobby, doorFlat, carY, dial, hangRot, HUNG, planL, coverA, popUp, chairAt, LAMPS_ON } from "./story";
import { LOBBY_M, PLAN_T } from "./cast";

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
  private sets = Object.fromEntries((["car", "city", "lobby", "roof", "book", "flat", "road"] as SetName[]).map((k) => [k, new THREE.Group()])) as Record<SetName, THREE.Group>;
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
    ({ car: () => this.buildCar(), city: () => this.buildCity(), lobby: () => this.buildLobby(), roof: () => this.buildRoof(), book: () => this.buildBook(), flat: () => this.buildFlat(), road: () => this.buildRoad() })[s]();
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
  // ---------------- mirrors: a flipped copy of the room behind an opening in the wall ----------------
  private twin(set: SetName, stat: THREE.Group, zm: number) {
    const G1 = new THREE.Group(); G1.scale.z = -1; G1.position.z = 2 * zm; G1.add(stat.clone(true)); this.sets[set].add(G1);
    return G1;
  }
  /** a moving prop that exists in the room and in its mirror image */
  private both(G0: THREE.Object3D, G1: THREE.Object3D, fn: (b: Batch) => void) {
    const a = grp(G0, fn), b = a.clone(true); G1.add(b);
    return (p: (g: THREE.Group) => void) => { p(a); p(b); };
  }
  private sheen(G0: THREE.Object3D, x: number, y: number, z: number, w: number, h: number) {
    const t = ctex("sheen", 256, 256, (g) => { g.clearRect(0, 0, 256, 256); g.fillStyle = "#fff"; for (const [a, k] of [[30, 34], [84, 12], [170, 20]]) { g.beginPath(); g.moveTo(a + 60, 0); g.lineTo(a + 60 + k, 0); g.lineTo(a - 60 + k, 256); g.lineTo(a - 60, 256); g.fill(); } });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, opacity: 0.13, depthWrite: false, fog: false })); m.position.set(x, y, z); m.layers.set(NOINK); m.renderOrder = 2; G0.add(m);
    return m;
  }
  /** wall in the z = z0 plane with rectangular openings [x0, y0, x1, y1] */
  private holed(b: Batch, m: THREE.Material, x0: number, x1: number, h: number, z0: number, holes: number[][], tile = 3) {
    // full grid (no T-junctions: they leave pin-holes that the ink pass turns into dots)
    const U = (l: number[]) => [...new Set(l.map((v) => Math.round(v * 1e4) / 1e4))].sort((p, q) => p - q), xs = U([x0, x1, ...holes.flatMap((q) => [q[0], q[2]])]), ys = U([0, h, ...holes.flatMap((q) => [q[1], q[3]])]);
    for (let i = 0; i + 1 < xs.length; i++) for (let j = 0; j + 1 < ys.length; j++) {
      const a = xs[i], c = xs[i + 1], y0 = ys[j], y1 = ys[j + 1], mx = (a + c) / 2, my = (y0 + y1) / 2; if (holes.some((q) => mx > q[0] && mx < q[2] && my > q[1] && my < q[3])) continue;
      b.add(quad(V(a, y0, z0), V(c, y0, z0), V(c, y1, z0), V(a, y1, z0), c / tile, y1 / tile, a / tile, y0 / tile), m);
    }
  }
  private frame(b: Batch, m: THREE.Material, x0: number, y0: number, x1: number, y1: number, z: number, t = 0.09, d = 0.07) {
    box(b, m, x0 - t, y0 - t, z, x1 + t, y0, z + d); box(b, m, x0 - t, y1, z, x1 + t, y1 + t, z + d); box(b, m, x0 - t, y0, z, x0, y1, z + d); box(b, m, x1, y0, z, x1 + t, y1, z + d);
    for (const [x, y] of [[x0 - t / 2, y0 - t / 2], [x1 + t / 2, y0 - t / 2], [x0 - t / 2, y1 + t / 2], [x1 + t / 2, y1 + t / 2]]) b.add(new THREE.SphereGeometry(t * 0.8, 14, 10).scale(1, 1, 0.7).translate(x, y, z + d * 0.7), m);
  }

  /** today's elevator by day: brushed car, a big gold mirror at the back, glass-roofed hall outside */
  private buildCar() {
    const G0 = this.sets.car, S = new THREE.Group(), b = new Batch(), W = 1.0, H = 2.55, zm = ZM.car, r = rng(3);
    const pan = lam("carPan", () => ({ map: panelTex("car", "#d8a878", "#c08c60", "#efcfa4") })), wal = lam("hallD", () => ({ map: stainTex("hallD", ["#8fb9b4", "rgba(255,255,255,0.18)", "rgba(40,80,90,0.12)"]) }));
    ground(b, lam("carFl", () => ({ map: tileTex("carFl", "#a8605a", "#b86f64") })), -W, W, zm, 0.98, 0.9, 0.012);
    for (const s of [-1, 1]) { box(b, pan, s > 0 ? W : -W - 0.08, 0, zm, s > 0 ? W + 0.08 : -W, H, 0.98, 1.2); box(b, gold(), s * (W - 0.05) - 0.025, 0.95, zm + 0.12, s * (W - 0.05) + 0.025, 1.01, 0.75); }
    // hall: floor, front wall with windows (seen in the mirror), door frame wall
    ground(b, lam("hallFl", () => ({ map: tileTex("hallFl", "#d9cdb8", "#c6b79f") })), -7, 7, 1.0, 9, 1.4);
    this.holed(b, wal, -7, 7, 4.2, 1.1, [[-0.86, 0, 0.86, 2.3]], 2); this.holed(b, wal, -7, 7, 4.2, 1.0, [[-0.86, 0, 0.86, 2.3]], 2);
    for (const s of [-1, 1]) box(b, gold(), s > 0 ? 0.86 : -0.98, 0, 0.98, s > 0 ? 0.98 : -0.86, 2.42, 1.2); box(b, gold(), -0.98, 2.3, 0.98, 0.98, 2.42, 1.2);
    for (const s of [-1, 1]) box(b, wal, s > 0 ? 0.86 : -W, 0, 0.94, s > 0 ? W : -0.86, H, 1.0); box(b, wal, -W, 2.3, 0.94, W, H, 1.0);
    const fr = new Batch(), wins = [[-5.4, 0.8, -3.4, 3.4], [-2.6, 0.8, -0.6, 3.4], [0.6, 0.8, 2.6, 3.4], [3.4, 0.8, 5.4, 3.4]]; this.holed(fr, wal, -7, 7, 4.2, 9, wins, 2);
    for (const w of wins) { this.frame(fr, col("winW", "#f0ead8"), w[0], w[1], w[2], w[3], 8.93, 0.08, 0.1); box(fr, col("winW", "#f0ead8"), (w[0] + w[2]) / 2 - 0.03, w[1], 8.95, (w[0] + w[2]) / 2 + 0.03, w[3], 9.0); box(fr, col("winW", "#f0ead8"), w[0], 2.3, 8.95, w[2], 2.36, 9.0); }
    for (const s of [-1, 1]) box(b, wal, s > 0 ? 7 : -7.1, 0, 1, s > 0 ? 7.1 : -7, 4.2, 9, 2);
    pot(b, 1.7, 1.75, 1.25, "#c86a72"); pot(b, -1.75, 1.8, 1.1, "#d8b25a"); pot(b, -3.0, 8.0, 1.6, "#c86a72"); pot(b, 3.0, 8.0, 1.6, "#d8b25a");
    for (let i = 0; i < 16; i++) { const h = 14 + r() * 26, w = 7 + r() * 5, [kk, a, c] = PAL[Math.floor(r() * 5)]; b.add(boxGeo(V(-w / 2, -30, -w / 2), V(w / 2, h - 12, w / 2), 16), lam("tw" + kk, () => ({ map: towerTex(kk, a, c) })), M4((i - 8) * 11, 0, 60 + r() * 50)); }
    // buttons
    box(b, col("plate", "#cfc6b4"), W - 0.035, 1.05, 0.42, W, 1.75, 0.66); for (let i = 0; i < 8; i++) b.add(new THREE.CylinderGeometry(0.035, 0.035, 0.03, 16).rotateZ(Math.PI / 2).translate(W - 0.045, 1.16 + 0.15 * Math.floor(i / 2), 0.49 + 0.1 * (i % 2)), col("btn" + (i === 5), i === 5 ? "#ffd070" : "#efe6d2"));
    b.build(S); fr.build(S, false);
    const cl = new Batch(); box(cl, col("ceil", "#f0dcc0"), -W, H, zm, W, H + 0.05, 1.0); cl.build(S, false);
    const lg = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.03, 30), glow(1.5, 1.35, 1.05)); lg.position.set(0, H - 0.03, 0); S.add(lg);
    G0.add(S); const G1 = this.twin("car", S, zm);
    const M = [-0.76, 0.7, 0.76, 2.2], bk = new Batch(); this.holed(bk, pan, -W, W, H, zm, [M], 1.2); this.frame(bk, gold(), M[0], M[1], M[2], M[3], zm, 0.1, 0.08); bk.build(G0); this.sheen(G0, 0, 1.45, zm + 0.005, 1.52, 1.5);
    const doors = [-1, 1].map((s) => this.both(G0, G1, (q) => { const m = lam("doorD", () => ({ map: panelTex("doorD", "#e0b254", "#c4923e", "#f3d588") })); box(q, m, s > 0 ? 0 : -0.87, 0.01, 1.03, s > 0 ? 0.87 : 0, 2.3, 1.07, 0.87); box(q, gold(), s > 0 ? 0.01 : -0.05, 0.02, 1.07, s > 0 ? 0.05 : -0.01, 2.29, 1.085); }));
    const ch = this.chair(G0, G1);
    this.lamps.car = [[0, 2.2, 0.1, 3.6], [0, 2.2, 2 * zm - 0.1, 3.6]]; this.lampCol.car = [0.62, 0.55, 0.42];
    this.pose.car = (f) => { const k = doorCar(f); doors.forEach((d, i) => d((g) => { g.position.x = (i ? 1 : -1) * 0.85 * k; })); ch(f, f >= 940); };
  }
  /** the red wheelchair (forward = +z) in a room and its mirror */
  private chair(G0: THREE.Object3D, G1: THREE.Object3D) {
    const red = col("wcRed", "#dc3f3c"), dk = col("wcDark", "#4a4456"), st = col("wcSteel", "#cfd2dc");
    const body = this.both(G0, G1, (q) => {
      box(q, dk, -0.25, 0.42, -0.22, 0.25, 0.475, 0.24); box(q, dk, -0.25, 0.52, -0.27, 0.25, 0.94, -0.23);
      for (const s of [-1, 1]) { const R = (a: number[], c: number[], t = 0.02) => q.add(rod(V(s * a[0], a[1], a[2]), V(s * c[0], c[1], c[2]), t), red); R([0.27, 0.42, -0.25], [0.27, 1.0, -0.25]); R([0.27, 1.0, -0.25], [0.27, 1.02, -0.36], 0.026); R([0.27, 0.45, -0.25], [0.27, 0.45, 0.26]); R([0.27, 0.45, 0.26], [0.2, 0.13, 0.46]); R([0.27, 0.68, -0.25], [0.27, 0.68, 0.12]); R([0.27, 0.68, 0.12], [0.27, 0.45, 0.16]); R([0.24, 0.3, 0.33], [0.24, 0.08, 0.27]);
        q.add(new THREE.CylinderGeometry(0.075, 0.075, 0.04, 20).rotateZ(Math.PI / 2).translate(s * 0.24, 0.075, 0.26), dk); }
      box(q, dk, -0.21, 0.1, 0.42, 0.21, 0.135, 0.63);
    });
    const wh = [-1, 1].map((s) => this.both(G0, G1, (q) => {
      q.add(new THREE.TorusGeometry(0.29, 0.026, 10, 40).rotateY(Math.PI / 2), dk); q.add(new THREE.TorusGeometry(0.25, 0.012, 8, 36).rotateY(Math.PI / 2).translate(s * 0.04, 0, 0), st);
      q.add(new THREE.CylinderGeometry(0.045, 0.045, 0.07, 16).rotateZ(Math.PI / 2), red); for (let i = 0; i < 8; i++) { const a = (i / 8) * 6.2832; q.add(rod(V(0, 0, 0), V(0, 0.28 * Math.cos(a), 0.28 * Math.sin(a)), 0.007), st); }
    }));
    return (f: number, on: boolean) => {
      const c = chairAt(f); body((g) => { g.visible = on; g.position.set(c.x, 0, c.z); g.rotation.set(0, c.yaw, 0); });
      wh.forEach((w, i) => w((g) => { const s = i ? 0.33 : -0.33; g.visible = on; g.position.set(c.x + s * Math.cos(c.yaw), 0.315, c.z - s * Math.sin(c.yaw)); g.rotation.set(c.roll / 0.315, 0, 0); g.rotation.order = "YXZ"; g.rotation.y = c.yaw; }));
    };
  }

  /** New York from the air, and one tall tower with its shaft cut open */
  private buildCity() {
    const X = SET_X.city, G0 = this.sets.city, b = new Batch(), r = rng(5);
    ground(b, lam("asphalt", () => ({ map: stoneHD("asHD", ["#7f828b", "#7a7d86", "#868991", "#757881"], "#6c6f78") })), X - 160, X + 160, -220, 60, 4); ground(b, lam("swHD", () => ({ map: stoneHD("swHD", ["#d6d0c6", "#cec8be", "#ddd8cf", "#c8c1b6"], "#aaa398") })), X - 12, X + 12, -20, 2.5, 2.6, 0.05);
    const T = (x: number, z: number, w: number, h: number) => { const [kk, a, c] = PAL[Math.floor(r() * 5)]; b.add(boxGeo(V(-w / 2, 0, -w / 2), V(w / 2, h, w / 2), 16), lam("tw" + kk, () => ({ map: towerTex(kk, a, c) })), M4(x, 0, z)); box(b, col("trimStone", "#efe3c8"), x - w / 2 - 0.3, h, z - w / 2 - 0.3, x + w / 2 + 0.3, h + 0.6, z + w / 2 + 0.3);
      if (r() < 0.5) { cyl(b, wood(), x + w * 0.15, h + 1.6, z, 1.1, 2, 14); b.add(new THREE.ConeGeometry(1.25, 0.9, 14).translate(0, 4.05, 0), col("tank", "#8e6a58"), M4(x + w * 0.15, h, z)); for (const s of [-0.7, 0.7]) box(b, wood(), x + w * 0.15 + s - 0.08, h + 0.6, z - 0.08, x + w * 0.15 + s + 0.08, h + 1.6, z + 0.08); } };
    for (const [z, n, w0, lo, hi] of [[-10, 8, 11, 12, 22], [-34, 9, 12, 18, 34], [-62, 10, 14, 26, 46], [-104, 11, 19, 36, 66]]) for (let i = 0; i < n; i++) { const x = X + (i - (n - 1) / 2) * (w0 + 2.4); if (Math.abs(x - X) < 11 && z > -30) continue; T(x, z, w0 * (0.75 + 0.25 * r()), lerp(lo, hi, r())); }
    for (const [x, z, h] of [[-15, 14, 9], [-26, 16, 13], [17, 20, 10], [29, 16, 14]]) T(X + x, z, 9.5, h);
    // the tower: brick front in two halves, shaft open between them
    const br = lam("tw_main", () => ({ map: towerTex("main", "#c9846a", "#6d7a96") })), cr = col("trimStone", "#efe3c8"), H = 46, in0 = lam("shaft", () => ({ map: stainTex("shaft", ["#b7a08c", "rgba(255,235,205,0.2)", "rgba(80,60,70,0.16)"]) }));
    for (const s of [-1, 1]) b.add(boxGeo(V(s > 0 ? 1.15 : -6.5, 0, -12), V(s > 0 ? 6.5 : -1.15, H, -3), 10), br, M4(X, 0, 0)); box(b, in0, X - 1.15, 0, -5.0, X + 1.15, H, -4.9, 2.5);
    box(b, cr, X - 6.9, H, -12.4, X + 6.9, H + 1.2, -2.6); box(b, br, X - 4, H + 1.2, -10.5, X + 4, H + 9, -4.5, 10); box(b, cr, X - 4.3, H + 9, -10.8, X + 4.3, H + 9.8, -4.2); b.add(new THREE.CylinderGeometry(0.15, 1.5, 12, 10).translate(0, H + 15.8, -7.5), col("mast", "#a8a2a0"), M4(X, 0, 0));
    for (const s of [-1, 1]) box(b, cr, X + s * 1.27 - 0.13, 0, -3.0, X + s * 1.27 + 0.13, H, -2.86); for (let y = 2.4; y < 44; y += 3.2) { box(b, cr, X - 1.15, y, -5, X + 1.15, y + 0.12, -4.62); for (const s of [-1, 1]) box(b, cr, X + s * 3.95 - 2.55, y, -3.0, X + s * 3.95 + 2.55, y + 0.16, -2.88); }
    for (const x of [-0.86, 0.86]) box(b, col("rail", "#6f7180"), X + x - 0.03, 0, -4.4, X + x + 0.03, H, -4.32); b.build(G0);
    const car = grp(G0, (q) => { const m = lam("carM", () => ({ map: panelTex("carM", "#cf9a5c", "#b27c44", "#ecc78c") })), W = 0.84, D0 = -4.5, D1 = -3.12; box(q, m, -W, 0, D0, W, 0.08, D1); box(q, m, -W, 1.95, D0, W, 2.07, D1); box(q, lam("carB", () => ({ map: panelTex("carB", "#efc98e", "#d8a868", "#fbe3b4") })), -W, 0.08, D0, W, 1.95, D0 + 0.05, 1); for (const s of [-1, 1]) box(q, m, s > 0 ? W - 0.06 : -W, 0.08, D0, s > 0 ? W : -W + 0.06, 1.95, D1); for (const s of [-0.25, 0.25]) cyl(q, col("rail", "#6f7180"), s, 2.07, -3.8, 0.025, 44); box(q, gold(), -0.32, 2.07, -4.0, 0.32, 2.22, -3.6); });
    const cab = this.cabs(G0, X);
    this.pose.city = (f) => { car.position.set(X, carY(f), 0); cab(f); };
  }
  private cabs(G0: THREE.Group, X: number) {
    const mk = (c: string) => grp(G0, (q) => { const y = col("cab" + c, c), d = col("tyre", "#4a4852"), g = col("cabGlass", "#8fa9bd"); box(q, y, -2.1, 0.35, -0.85, 2.1, 0.95, 0.85); box(q, y, -1.1, 0.95, -0.75, 1.2, 1.5, 0.75); box(q, g, -0.95, 1.0, 0.75, 0.0, 1.42, 0.77); box(q, g, 0.1, 1.0, 0.75, 1.05, 1.42, 0.77); for (const x of [-1.3, 1.3]) for (const z of [-0.86, 0.86]) q.add(new THREE.CylinderGeometry(0.36, 0.36, 0.14, 20).rotateX(Math.PI / 2), d, M4(x, 0.36, z)); });
    const cs = ["#dcb052", "#b8564c", "#6fa39a", "#dcb052"].map(mk);
    return (f: number) => cs.forEach((c, i) => { c.position.set(X + (i % 2 ? 1 : -1) * (-26 + i * 9 + (f - 86) * 0.16), 0, 4.6 + (i % 2) * 2.6); c.rotation.y = i % 2 ? 0 : Math.PI; });
  }

  /** the old lobby: marble, brass doors, floor dial; mirrors beside the doors (golden), bare panels before (day) */
  private buildLobby() {
    const X = SET_X.lobby, G0 = this.sets.lobby, S = new THREE.Group(), b = new Batch(), zm = ZM.lobby, H = 4.6;
    const wall = lam("lobW", () => ({ map: panelTex("lobW", "#d9b48a", "#c79c70", "#ecd2ac") })), mar = lam("lobM", () => ({ map: stoneHD("lobM", ["#e6dccb", "#ddd1be", "#eee5d6", "#d6c9b4"], "#bfb09a") })), grn = lam("lobG", () => ({ map: stainTex("lobG", ["#5f8f86", "rgba(210,240,225,0.2)", "rgba(30,60,60,0.18)"]) }));
    ground(b, lam("lobF", () => ({ map: tileTex("lobF", "#efe4d0", "#8f5f58") })), X - 9, X + 9, zm, 9, 2.4);
    for (const s of [-1, 1]) { box(b, wall, s > 0 ? X + 7 : X - 7.2, 0, zm, s > 0 ? X + 7.2 : X - 7, H, 9, 2.4); for (const z of [2.2, 5.4]) { cyl(b, mar, X + s * 6.4, 0, z, 0.36, 0.3, 24); cyl(b, grn, X + s * 6.4, 0.3, z, 0.26, H - 0.6, 24, 0.23); cyl(b, mar, X + s * 6.4, H - 0.3, z, 0.36, 0.3, 24); } }
    const wins = [-4.9, -1.65, 1.65, 4.9].map((x) => [X + x - 1.0, 0.5, X + x + 1.0, 4.1]); this.holed(b, wall, X - 7, X + 7, H, 9, wins, 2.4);
    for (const w of wins) { const wf = col("winB", "#7a5340"); this.frame(b, wf, w[0], w[1], w[2], w[3], 8.9, 0.1, 0.1); for (const k of [1 / 3, 2 / 3]) box(b, wf, lerp(w[0], w[2], k) - 0.025, w[1], 8.95, lerp(w[0], w[2], k) + 0.025, w[3], 9); for (const y of [1.7, 2.9]) box(b, wf, w[0], y, 8.95, w[2], y + 0.05, 9); }
    pot(b, X - 5.9, 0.9, 1.6, "#c86a72"); pot(b, X + 5.9, 0.9, 1.6, "#d8b25a"); for (const s of [-1, 1]) { box(b, col("sofa", "#a8504c"), X + s * 4.6 - 0.9, 0.12, 7.3, X + s * 4.6 + 0.9, 0.48, 8.1); box(b, col("sofa", "#a8504c"), X + s * 4.6 - 0.9, 0.48, 7.95, X + s * 4.6 + 0.9, 0.95, 8.15); }
    b.build(S); const r = rng(8), cb = new Batch(); for (let i = 0; i < 14; i++) { const h = 6 + r() * 16, w = 7 + r() * 4, [kk, a, c] = PAL[Math.floor(r() * 5)]; cb.add(boxGeo(V(-w / 2, -4, -3), V(w / 2, h, 3), 16), lam("tw" + kk, () => ({ map: towerTex(kk, a, c) })), M4(X + (i - 7) * 13, 0, 90 + r() * 40)); } cb.build(S, false);
    G0.add(S); const G1 = this.twin("lobby", S, zm);
    // the elevator wall
    const w = new Batch(), door = [X - 0.8, 0, X + 0.8, 2.25], C = LOBBY_M, ms = C.map((x) => [X + x - 0.52, 0.42, X + x + 0.52, 2.42]); this.holed(w, wall, X - 7, X + 7, H, 0, [door, ...ms], 2.4); box(w, mar, X - 7, 0, 0, X - 0.95, 0.24, 0.05, 2); box(w, mar, X + 0.95, 0, 0, X + 7, 0.24, 0.05, 2); box(w, mar, X - 7, H - 0.35, 0, X + 7, H, 0.14, 2);
    for (const s of [-1, 1]) box(w, mar, s > 0 ? X + 0.8 : X - 1.02, 0, -0.1, s > 0 ? X + 1.02 : X - 0.8, 2.25, 0.12, 1); box(w, mar, X - 1.02, 2.25, -0.1, X + 1.02, 2.45, 0.12, 1);
    // floor dial: half disc, ticks, hub
    w.add(new THREE.CircleGeometry(0.62, 48, 0, Math.PI), gold(), M4(X, 2.565, 0.06)); w.add(new THREE.TorusGeometry(0.6, 0.045, 10, 48, Math.PI), gold(), M4(X, 2.565, 0.06)); box(w, gold(), X - 0.66, 2.5, 0, X + 0.66, 2.57, 0.12); w.build(G0);
    const dl = new THREE.Mesh(new THREE.CircleGeometry(0.55, 48, 0, Math.PI), lam("dialF", () => ({ map: ctex("dialF", 512, 512, (g) => { g.fillStyle = "#f6ecd2"; g.fillRect(0, 0, 512, 512); g.strokeStyle = "#3a2b30"; for (let i = 0; i <= 12; i++) { const a = Math.PI * i / 12, k = i % 3 ? 0.84 : 0.76; g.lineWidth = i % 3 ? 7 : 13; g.beginPath(); g.moveTo(256 + 246 * Math.cos(a) * 0.95, 256 - 246 * Math.sin(a) * 0.95); g.lineTo(256 + 246 * k * Math.cos(a), 256 - 246 * k * Math.sin(a)); g.stroke(); } }) }))); dl.position.set(X, 2.575, 0.068); G0.add(dl);
    const needle = grp(G0, (q) => { q.add(new THREE.ConeGeometry(0.035, 0.47, 4).scale(1, 1, 0.4).translate(0, 0.235, 0), col("needle", "#c23a3a")); q.add(new THREE.CylinderGeometry(0.06, 0.06, 0.05, 20).rotateX(Math.PI / 2), gold()); }); needle.position.set(X, 2.6, 0.1);
    const doors = [-1, 1].map((s) => grp(G0, (q) => { box(q, lam("doorL", () => ({ map: panelTex("doorL", "#d9a64c", "#b98538", "#f0cf82") })), s > 0 ? 0 : -0.81, 0.01, -0.09, s > 0 ? 0.81 : 0, 2.25, -0.05, 0.81); for (const y of [0.55, 1.2]) q.add(new THREE.TorusGeometry(0.2, 0.018, 8, 30).translate(s * 0.4, y, -0.045), gold()); }));
    const car = grp(G0, (q) => { const m = lam("carIn", () => ({ map: panelTex("carIn", "#7fbab0", "#5c968e", "#a9d8cc") })); box(q, m, X - 0.95, 0, -1.8, X + 0.95, 2.4, -1.75, 1); for (const s of [-1, 1]) box(q, m, s > 0 ? X + 0.9 : X - 0.95, 0, -1.8, s > 0 ? X + 0.95 : X - 0.9, 2.4, -0.12, 1); box(q, col("carFlo", "#8f4f4c"), X - 0.95, 0.01, -1.8, X + 0.95, 0.03, -0.05); box(q, m, X - 0.95, 2.35, -1.8, X + 0.95, 2.4, -0.12); box(q, gold(), X - 0.88, 0.95, -1.75, X + 0.88, 1.0, -1.7); });
    const bare = grp(G0, (q) => { const e = 0.03; for (const m of ms) q.add(quad(V(m[0] - e, m[1] - e, 0.004), V(m[2] + e, m[1] - e, 0.004), V(m[2] + e, m[3] + e, 0.004), V(m[0] - e, m[3] + e, 0.004), (m[2] + e) / 2.4, (m[3] + e) / 2.4, (m[0] - e) / 2.4, (m[1] - e) / 2.4), wall); });
    const bare1 = grp(G0, (q) => { const m = ms[1]; const e = 0.03; q.add(quad(V(m[0] - e, m[1] - e, 0.004), V(m[2] + e, m[1] - e, 0.004), V(m[2] + e, m[3] + e, 0.004), V(m[0] - e, m[3] + e, 0.004), (m[2] + e) / 2.4, (m[3] + e) / 2.4, (m[0] - e) / 2.4, (m[1] - e) / 2.4), wall); });
    const frames = grp(G0, (q) => ms.forEach((m, i) => { if (i !== 1) this.frame(q, gold(), m[0], m[1], m[2], m[3], 0, 0.1, 0.07); }));
    const glassT = lam("glassP", () => ({ map: ctex("glassP", 256, 512, (g) => { const gr = g.createLinearGradient(0, 0, 256, 512); gr.addColorStop(0, "#f7d9b4"); gr.addColorStop(0.5, "#e6b894"); gr.addColorStop(1, "#b98f94"); g.fillStyle = gr; g.fillRect(0, 0, 256, 512); g.fillStyle = "rgba(255,255,255,0.4)"; for (const a of [40, 120]) { g.beginPath(); g.moveTo(a + 110, 0); g.lineTo(a + 160, 0); g.lineTo(a - 60, 512); g.lineTo(a - 110, 512); g.fill(); } }) }));
    const hung = grp(G0, (q) => this.frame(q, gold(), -0.52, -2.05, 0.52, -0.05, 0.006, 0.1, 0.07)), pane = grp(G0, (q) => q.add(quad(V(-0.52, -2.05, 0.02), V(0.52, -2.05, 0.02), V(0.52, -0.05, 0.02), V(-0.52, -0.05, 0.02)), glassT));
    const nail = grp(G0, (q) => q.add(new THREE.CylinderGeometry(0.025, 0.025, 0.14, 10).rotateX(Math.PI / 2), col("rail", "#6f7180"))); nail.position.set(X + C[1], 2.5, 0.09);
    const sh = ms.map((m) => this.sheen(G0, (m[0] + m[2]) / 2, 1.42, -0.004, 1.04, 2.0));
    this.pose.lobby = (f) => {
      const day = f < 280, k = doorLobby(f); G1.visible = !day; bare.visible = day; frames.visible = !day; sh.forEach((s, i) => { s.visible = !day && (i !== 1 || f >= HUNG); });
      bare1.visible = f < HUNG; hung.visible = nail.visible = !day; pane.visible = !day && f < HUNG; for (const g of [hung, pane]) { g.position.set(X + C[1], 2.47, 0.004); g.rotation.z = hangRot(f); }
      doors.forEach((d, i) => d.position.set(X + (i ? 1 : -1) * 0.79 * k, 0, 0)); car.visible = k > 0.001; needle.rotation.z = Math.PI / 2 - Math.PI * dial(f);
      this.lamps.lobby = day ? [[X, 3.6, 2.6, 7]] : k > 0.001 ? [[X, 1.9, -0.7, 2.6]] : []; this.lampCol.lobby = day ? [0.4, 0.36, 0.3] : [1.3, 0.95, 0.6];
    };
  }

  /** machine room on the roof, open to the sunset: the winch, the endless plan */
  private buildRoof() {
    const X = SET_X.roof, G0 = this.sets.roof, b = new Batch(), r = rng(21), ir = col("iron2", "#8d8078"), H = 4.4;
    ground(b, lam("plankR", () => ({ map: planksHD(), color: "#d8b494" })), X - 7, X + 7, -3.4, 9, 3.2);
    // window wall: posts, sills and thin glazing bars, city haze behind
    for (let i = -4; i <= 4; i++) box(b, ir, X + i * 1.6 - 0.07, 0, -3.5, X + i * 1.6 + 0.07, H, -3.34); for (const y of [0, 2.3, H - 0.16]) box(b, ir, X - 7, y, -3.52, X + 7, y + (y ? 0.1 : 0.55), -3.3); for (let i = -9; i <= 9; i++) box(b, ir, X + i * 0.8 - 0.02, 0.5, -3.44, X + i * 0.8 + 0.02, H, -3.4);
    for (const s of [-1, 1]) box(b, lam("roofW", () => ({ map: stainTex("roofW", ["#b57a5c", "rgba(255,220,180,0.2)", "rgba(90,50,60,0.16)"]) })), s > 0 ? X + 6.4 : X - 6.6, 0, -3.5, s > 0 ? X + 6.6 : X - 6.4, H, 9, 2.4);
    for (const z of [-1.6, 1.8]) box(b, ir, X - 6.5, H - 0.1, z - 0.1, X + 6.5, H + 0.12, z + 0.1);
    for (let i = 0; i < 40; i++) { const d = 40 + r() * 110, x = (r() - 0.5) * 2.0 * d, h = -8 + r() * 15 + d * 0.03, w = 7 + r() * 7; if (Math.abs(x + 4) < 8 + d * 0.06 && h > 3) continue; const [kk, a, c] = PAL[Math.floor(r() * 5)]; b.add(boxGeo(V(-w / 2, -60, -w / 2), V(w / 2, h, w / 2), 16), lam("tw" + kk, () => ({ map: towerTex(kk, a, c) })), M4(X + x, 0, -d)); }
    // winch bed, motor, hole in the floor for the cables
    const mt = col("motor", "#4f8f84"); box(b, ir, X + 0.35, 0, -1.7, X + 0.55, 1.35, -0.5); box(b, ir, X + 1.45, 0, -1.7, X + 1.65, 1.35, -0.5); box(b, ir, X + 0.1, 0, -1.95, X + 3.2, 0.14, -0.25); b.add(new THREE.CylinderGeometry(0.42, 0.42, 1.0, 28).rotateZ(Math.PI / 2).translate(2.45, 0.72, -1.1), mt, M4(X, 0, 0)); for (let i = 0; i < 6; i++) b.add(new THREE.TorusGeometry(0.43, 0.025, 6, 28).rotateY(Math.PI / 2).translate(2.08 + i * 0.15, 0.72, -1.1), mt, M4(X, 0, 0)); box(b, mt, X + 2.0, 0.14, -1.45, X + 2.9, 0.4, -0.75);
    b.add(new THREE.CylinderGeometry(0.06, 0.06, 1.9, 14).rotateZ(Math.PI / 2).translate(1.2, 1.35, -1.1), col("rail", "#6f7180"), M4(X, 0, 0)); box(b, col("holeB", "#3c3444"), X + 0.62, 0.005, -0.5, X + 1.38, 0.012, -0.1);
    // tool box, crates, gauge
    box(b, col("tbox", "#c2473f"), X + 1.7, 0, 0.75, X + 2.35, 0.34, 1.1); b.add(rod(V(1.8, 0.42, 0.92), V(2.25, 0.42, 0.92), 0.025), ir, M4(X, 0, 0)); for (const x of [1.8, 2.25]) b.add(rod(V(x, 0.32, 0.92), V(x, 0.42, 0.92), 0.02), ir, M4(X, 0, 0)); box(b, wood(), X - 3.6, 0, -2.6, X - 2.6, 0.9, -1.7, 1); box(b, wood(), X - 3.4, 0.9, -2.5, X - 2.8, 1.45, -1.9, 1); b.build(G0);
    this.lamps.roof = [[X - 0.4, 2.6, 2.6, 6.5], [X + 1.6, 2.4, 1.4, 5]]; this.lampCol.roof = [1.15, 0.8, 0.5];
    const wh = grp(G0, (q) => { const m = col("winch", "#d99a44"); q.add(new THREE.TorusGeometry(0.72, 0.09, 12, 48).rotateY(Math.PI / 2), m); for (const s of [-0.12, 0.12]) q.add(new THREE.TorusGeometry(0.8, 0.03, 8, 48).rotateY(Math.PI / 2).translate(s, 0, 0), m); q.add(new THREE.CylinderGeometry(0.16, 0.16, 0.5, 20).rotateZ(Math.PI / 2), m); for (let i = 0; i < 6; i++) { const a = (i / 6) * 6.2832; q.add(rod(V(0, 0, 0), V(0, 0.7 * Math.cos(a), 0.7 * Math.sin(a)), 0.045), m); } }); wh.position.set(X + 1.0, 1.35, -1.1);
    const cable = grp(G0, (q) => { for (const x of [-0.07, 0, 0.07]) cyl(q, col("rail", "#6f7180"), 0.0 + x, 0, 0, 0.018, 1.35, 8); }); cable.position.set(X + 1.0, 0.0, -0.32);
    // the plan: from the engineer's hands to the floor, then along it, with the roll at the end
    const n = 40, pg = new THREE.PlaneGeometry(0.8, 1, 1, n), plan = new THREE.Mesh(pg, lam("planM", () => ({ map: planTex(), side: THREE.DoubleSide }))); plan.frustumCulled = false; plan.castShadow = plan.receiveShadow = true; G0.add(plan);
    const rl = grp(G0, (q) => q.add(new THREE.CylinderGeometry(1, 1, 0.84, 24).rotateZ(Math.PI / 2), lam("planR", () => ({ map: planTex() }))));
    this.pose.roof = (f) => {
      const L = planL(f), P = pg.attributes.position as THREE.BufferAttribute, U = pg.attributes.uv as THREE.BufferAttribute, y0 = PLAN_T[1], z0 = PLAN_T[2], drop = 1.35;
      for (let i = 0; i <= n; i++) { const s = (i / n) * (Math.min(drop, L + 0.6) + Math.max(0, L - 0.55)), a = Math.min(1, s / drop), over = Math.max(0, s - drop), y = Math.max(0.02, y0 - s * 0.985 + 0.0), z = z0 + 0.22 * Math.sin(a * Math.PI / 2) ** 2 + over + 0.012 * Math.sin(s * 9 + f * 0.35) * (1 - a); for (const j of [0, 1]) { const k = i * 2 + j; P.setXYZ(k, PLAN_T[0] + (j ? 0.4 : -0.4), over > 0 ? 0.02 + 0.012 * Math.sin(over * 7) ** 2 : y, z); U.setXY(k, j, 1 - s / 1.1); }
        if (i === n) { const rr = lerp(0.16, 0.07, clamp01(L / 2.8)); rl.position.set(PLAN_T[0], (over > 0 ? 0.02 : y) + rr, z + rr * 0.4); rl.scale.set(1, rr, rr); rl.rotation.x = L / 0.1; } }
      P.needsUpdate = U.needsUpdate = true; pg.computeVertexNormals(); wh.rotation.x = (f - 243) * 0.035; cable.position.x = X + 1 + 0.004 * Math.sin(f * 1.9);
    };
  }

  /** the story as a pop-up book on a desk by the window */
  private buildBook() {
    const X = SET_X.book, G0 = this.sets.book, b = new Batch(), r = rng(31), Y = 0.8;
    box(b, lam("deskB", () => ({ map: planksHD(), color: "#b9805c" })), X - 2.6, 0.72, -1.1, X + 2.8, Y, 1.2, 2); for (const x of [-2.4, 2.6]) box(b, wood(), X + x - 0.06, 0, -0.9, X + x + 0.06, 0.72, 1.0); ground(b, lam("plankR", () => ({ map: planksHD(), color: "#d8b494" })), X - 9, X + 9, -3, 8, 3.2);
    const wl = lam("bookW", () => ({ map: stainTex("bookW", ["#8d6a7c", "rgba(255,220,200,0.14)", "rgba(50,30,60,0.14)"]) })); this.holed(b, wl, X - 9, X + 9, 4.4, -2.2, [[X - 1.4, 1.0, X + 2.0, 3.6]], 2.4); const wf = col("winW", "#f0ead8"); this.frame(b, wf, X - 1.4, 1.0, X + 2.0, 3.6, -2.2, 0.1, 0.1); box(b, wf, X + 0.27, 1.0, -2.2, X + 0.33, 3.6, -2.14); box(b, wf, X - 1.4, 2.3, -2.2, X + 2.0, 2.36, -2.14);
    for (let i = 0; i < 26; i++) { const x = (i - 13) * 9 + r() * 4, h = -4 + r() * 14, w = 6 + r() * 5, [kk, a, c] = PAL[Math.floor(r() * 5)]; b.add(boxGeo(V(-w / 2, -40, -3), V(w / 2, h, 3), 16), lam("tw" + kk, () => ({ map: towerTex(kk, a, c) })), M4(X + x, 0, -90 - r() * 50)); }
    // stacked books, mug with pencils, lamp
    let y = Y; for (const [c, w, h] of [["#4f8f84", 0.62, 0.09], ["#c2574c", 0.56, 0.07], ["#d8a850", 0.6, 0.08], ["#6a6fae", 0.5, 0.07]] as [string, number, number][]) { const o = 0.03 * Math.sin(y * 40); box(b, col("bk" + c, c), X - 1.0 + o - w / 2, y, -0.75, X - 1.0 + o + w / 2, y + 0.012, -0.33); box(b, col("bkp", "#f2e8d2"), X - 1.0 + o - w / 2 + 0.02, y + 0.012, -0.74, X - 1.0 + o + w / 2 - 0.015, y + h - 0.012, -0.345); box(b, col("bk" + c, c), X - 1.0 + o - w / 2, y + h - 0.012, -0.75, X - 1.0 + o + w / 2, y + h, -0.33); y += h; }
    cyl(b, col("mug", "#5c93b8"), X + 1.62, Y, -0.45, 0.1, 0.22, 24); for (const [dx, dz, c] of [[-0.03, 0, "#d8a850"], [0.04, 0.02, "#c2574c"], [0, -0.04, "#6f9a58"]] as [number, number, string][]) b.add(rod(V(dx, 0.05, dz), V(dx * 2.4, 0.42, dz * 2), 0.014), col("pc" + c, c), M4(X + 1.62, Y, -0.45));
    // book: back cover + page block, open to the right; the left cover is hinged at x = -0.05
    const cv = col("cover", "#b23f48"), pp = lam("page", () => ({ map: stainTex("page", ["#f6ecd4", "rgba(255,255,255,0.3)", "rgba(180,140,90,0.10)"]) })); box(b, cv, X - 0.05, Y, -0.62, X + 0.98, Y + 0.015, 0.56); box(b, pp, X - 0.03, Y + 0.015, -0.59, X + 0.94, Y + 0.05, 0.53); b.build(G0);
    const cover = grp(G0, (q) => { box(q, cv, -1.03, 0, -0.62, 0, 0.015, 0.56); box(q, pp, -0.98, 0.015, -0.59, 0, 0.03, 0.53); }); cover.position.set(X - 0.05, Y + 0.002, 0);
    const pop3 = grp(G0, (q) => { const m = lam("lobW", () => ({ map: panelTex("lobW", "#d9b48a", "#c79c70", "#ecd2ac") })), dr = lam("doorL", () => ({ map: panelTex("doorL", "#d9a64c", "#b98538", "#f0cf82") })); q.add(boxGeo(V(-0.44, 0, -0.012), V(0.44, 0.52, 0), 0.6, true), m); box(q, cv, -0.46, 0.52, -0.02, 0.46, 0.555, 0.02); box(q, dr, -0.11, 0, 0.001, 0.11, 0.33, 0.012, 0.11); box(q, col("needle2", "#3a2b30"), -0.004, 0, 0.012, 0.004, 0.33, 0.014); this.frame(q, gold(), -0.36, 0.08, -0.2, 0.38, 0.001, 0.018, 0.014); this.frame(q, gold(), 0.2, 0.08, 0.36, 0.38, 0.001, 0.018, 0.014); for (const x of [-0.28, 0.28]) box(q, col("glassB", "#a9d3e0"), x - 0.08, 0.08, 0.001, x + 0.08, 0.38, 0.004); q.add(new THREE.CircleGeometry(0.09, 28, 0, Math.PI).translate(0, 0.37, 0.006), gold()); box(q, col("needle2", "#3a2b30"), -0.004, 0.37, 0.007, 0.004, 0.44, 0.01); for (const s of [-1, 1]) q.add(quad(V(s * 0.44, 0, 0), V(s * 0.44, 0, 0.16), V(s * 0.44, 0.3, 0), V(s * 0.44, 0.52, 0)), lam("popS", () => ({ color: "#d9b48a", side: THREE.DoubleSide }))); });
    pop3.position.set(X + 0.45, Y + 0.05, -0.3);
    this.pose.book = (f) => { const a = coverA(f), k = popUp(f) * (1 - seg(f, 608, 616)); cover.rotation.z = -a; cover.position.y = Y + 0.002 + 0.09 * (a / Math.PI); pop3.scale.set(1, Math.max(0.02, k), 1); pop3.rotation.x = -0.5 * (1 - k); };
  }

  /** a small elevator in an apartment house at night */
  private buildFlat() {
    const X = SET_X.flat, G0 = this.sets.flat, S = new THREE.Group(), b = new Batch(), zm = ZM.flat, H = 2.75, W = 0.56;
    const wal = lam("flatW", () => ({ map: panelTex("flatW", "#7fa8b4", "#5f7f96", "#a8c8cc") })), pan = lam("flatC", () => ({ map: panelTex("flatC", "#d8a070", "#b87e54", "#efc698") })), fl = lam("flatF", () => ({ map: tileTex("flatF", "#d8ccc0", "#9a7a90") }));
    ground(b, fl, X - 7, X + 7, 0, 6, 1.6); ground(b, lam("carFl2", () => ({ map: tileTex("carFl", "#a8605a", "#b86f64") })), X - W, X + W, zm, 0, 0.7, 0.012);
    for (const s of [-1, 1]) box(b, pan, s > 0 ? X + W : X - W - 0.07, 0, zm, s > 0 ? X + W + 0.07 : X - W, 2.45, -0.06, 0.8);
    this.holed(b, wal, X - 7, X + 7, H, 0, [[X - 0.5, 0, X + 0.5, 2.15]], 1.6); for (const s of [-1, 1]) box(b, gold(), s > 0 ? X + 0.5 : X - 0.6, 0, -0.06, s > 0 ? X + 0.6 : X - 0.5, 2.25, 0.05); box(b, gold(), X - 0.6, 2.15, -0.06, X + 0.6, 2.25, 0.05);
    for (const s of [-1, 1]) box(b, wal, s > 0 ? X + 7 : X - 7.1, 0, 0, s > 0 ? X + 7.1 : X - 7, H, 6, 1.6);
    const wins = [[X - 4.6, 0.7, X - 2.4, 2.3], [X - 1.1, 0.7, X + 1.1, 2.3], [X + 2.4, 0.7, X + 4.6, 2.3]], wf = col("winN", "#e6dcd0"); this.holed(b, wal, X - 7, X + 7, H, 6, wins, 1.6); for (const w of wins) { this.frame(b, wf, w[0], w[1], w[2], w[3], 5.92, 0.08, 0.08); box(b, wf, (w[0] + w[2]) / 2 - 0.03, w[1], 5.95, (w[0] + w[2]) / 2 + 0.03, w[3], 6); }
    // flat doors, pictures, plants, umbrella stand, button plate
    for (const [x, c] of [[-2.6, "#b8574e"], [2.6, "#5b8f6a"], [-5.2, "#c99a4a"]] as [number, string][]) { box(b, col("fd" + c, c), X + x - 0.45, 0, 0, X + x + 0.45, 2.05, 0.04); this.frame(b, wf, X + x - 0.45, 0.02, X + x + 0.45, 2.05, 0, 0.08, 0.06); for (const y of [0.3, 1.15]) this.frame(b, col("fd" + c, c), X + x - 0.27, y, X + x + 0.27, y + 0.62, 0.035, 0.03, 0.02); b.add(new THREE.SphereGeometry(0.04, 12, 8).translate(0.34, 1.0, 0.08), gold(), M4(X + x, 0, 0)); box(b, col("mat", "#8a5f58"), X + x - 0.4, 0.005, 0.15, X + x + 0.4, 0.02, 0.6); }
    for (const [x, c, d] of [[-1.45, "#d8a850", "#6a86b8"], [1.45, "#c2574c", "#d8c08a"]] as [number, string, string][]) { box(b, col("pic" + d, d), X + x - 0.25, 1.35, 0.0, X + x + 0.25, 1.85, 0.012); this.frame(b, col("pf" + c, c), X + x - 0.25, 1.35, X + x + 0.25, 1.85, 0, 0.05, 0.03); }
    pot(b, X + 3.55, 0.45, 1.1, "#c86a72"); pot(b, X - 3.6, 0.42, 1.1, "#d8b25a"); pot(b, X - 5.6, 5.3, 1.5, "#c86a72"); pot(b, X + 5.6, 5.3, 1.5, "#d8b25a"); box(b, col("plate", "#cfc6b4"), X + 0.72, 1.0, 0, X + 0.86, 1.3, 0.02);
    const r = rng(6); for (let i = 0; i < 22; i++) { const h = 4 + r() * 22, w = 6 + r() * 6; b.add(boxGeo(V(-w / 2, -30, -3), V(w / 2, h - 6, 3), 16), lam("twN", () => ({ map: towerTex("N", "#6a5f96", "#f2c27a") })), M4(X + (i - 11) * 9, 0, 60 + r() * 40)); } b.build(S);
    const bt = new Batch(); for (const y of [1.09, 1.21]) bt.add(new THREE.CylinderGeometry(0.03, 0.03, 0.02, 16).rotateX(Math.PI / 2).translate(X + 0.79, y, 0.03), glow(2.6, 1.5, 0.5)); for (let i = 0; i < 6; i++) bt.add(new THREE.CylinderGeometry(0.028, 0.028, 0.02, 14).rotateZ(Math.PI / 2).translate(X + W - 0.01, 0.95 + 0.11 * Math.floor(i / 2), -0.5 + 0.1 * (i % 2)), glow(2.2, 1.4, 0.6)); bt.build(S, false);
    G0.add(S); const G1 = this.twin("flat", S, zm), LX = [-4.0, -1.0, 1.0, 4.0];
    const lps = LX.map((x) => { const m = glow(1, 1, 1), sh = [G0, G1].map((g) => { const s = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.14, 0.24, 20), m); s.position.set(X + x, 2.12, 0.16); g.add(s); return s; }); grp(G0, (q) => { box(q, gold(), X + x - 0.03, 1.93, 0, X + x + 0.03, 2.0, 0.16); }); void sh; return m; });
    const M = [X - 0.44, 0.62, X + 0.44, 2.05], bk = new Batch(); this.holed(bk, pan, X - W, X + W, 2.45, zm, [M], 0.8); this.frame(bk, gold(), M[0], M[1], M[2], M[3], zm, 0.07, 0.05); bk.build(G0); this.sheen(G0, X, 1.335, zm + 0.004, 0.88, 1.43);
    // cutaway roof slab around the car (hides the mirror room from above)
    const sl = new Batch(), sm = lam("slab", () => ({ map: stainTex("slab", ["#5c5480", "rgba(180,170,230,0.14)", "rgba(30,20,60,0.16)"]) })); for (const [x0, z0, x1, z1] of [[-9, -14, 9, zm - 0.02], [-9, zm - 0.02, -W - 0.07, -0.03], [W + 0.07, zm - 0.02, 9, -0.03]]) box(sl, sm, X + x0, H, z0, X + x1, H + 0.12, z1, 3); for (const s of [-1, 1]) box(sl, pan, s > 0 ? X + W : X - W - 0.07, 2.45, zm, s > 0 ? X + W + 0.07 : X - W, H + 0.12, -0.05, 0.8); box(sl, pan, X - W, 2.45, zm - 0.05, X + W, H + 0.12, zm, 0.8); sl.build(G0, false);
    const doors = [-1, 1].map((s) => this.both(G0, G1, (q) => box(q, lam("doorF", () => ({ map: panelTex("doorF", "#d9a64c", "#b98538", "#f0cf82") })), s > 0 ? 0 : -0.505, 0.015, -0.05, s > 0 ? 0.505 : 0, 2.15, -0.015, 0.5)));
    const ch = this.chair(G0, G1);
    const hdr = grp(G0, (q) => { box(q, gold(), X - 0.6, 2.15, -0.06, X + 0.6, 2.25, 0.05); }); void hdr;
    this.pose.flat = (f) => {
      const k = doorFlat(f); doors.forEach((d, i) => d((g) => { g.position.x = X + (i ? 1 : -1) * 0.5 * k; g.visible = k < 0.99; }));
      const on = LAMPS_ON.map((a) => (f < a ? 0 : f < a + 3 ? 0.5 : 1)); lps.forEach((m, i) => m.color.setRGB(0.5 + 2.4 * on[i], 0.42 + 1.4 * on[i], 0.5 + 0.35 * on[i])); ch(f, true);
      this.lamps.flat = f < 662 ? LX.map((x, i) => [X + x, 2.0, 0.75, 0.2 + 3.7 * on[i]] as [number, number, number, number]) : [[X, 2.2, -0.75, 2.7], [X, 2.2, 2 * zm + 0.75, 2.7], [X, 2.3, 1.6, 5.2], [X, 2.3, 2 * zm - 2.4, 6.2]];
    };
  }

  /** her idea of it: a night road with a giant rear-view mirror, two plant pots to back between */
  private buildRoad() {
    const X = SET_X.road, G0 = this.sets.road, b = new Batch();
    ground(b, lam("asphalt", () => ({ map: stoneHD("asHD", ["#7f828b", "#7a7d86", "#868991", "#757881"], "#6c6f78") })), X - 3.4, X + 3.4, -160, 30, 3, 0.0); for (const s of [-1, 1]) { box(b, lam("copeHD", () => ({ map: stoneHD("copeHD") })), s > 0 ? X + 3.4 : X - 6.4, 0, -160, s > 0 ? X + 6.4 : X - 3.4, 0.14, 30, 2); }
    for (let i = -40; i < 8; i++) box(b, col("lane", "#e2cf98"), X - 0.07, 0.004, i * 3, X + 0.07, 0.01, i * 3 + 1.5);
    this.avenue(G0, X, 6.4, 8, 12, [4, 1, 6, 0, 2], [7, 8.4, 9.8], 33, true);
    for (const z of [-3.5, -13, -24, -38]) for (const s of [-1, 1]) lampPost(b, G0, X + s * 3.9, z, 3.4, true); for (const s of [-1, 1]) pot(b, X + s * 0.74, 1.7, 1.0, s > 0 ? "#c86a72" : "#d8b25a");
    b.build(G0); const G1 = new THREE.Group(); G1.visible = false; G0.add(G1); const ch = this.chair(G0, G1); this.lamps.road = [[X - 2.4, 2.6, 1.8, 6], [X + 2.8, 2.8, -2.6, 6], [X, 2.4, 3.4, 5], [X, 4, -14, 12]];
    this.pose.road = (f) => ch(f, true);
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

