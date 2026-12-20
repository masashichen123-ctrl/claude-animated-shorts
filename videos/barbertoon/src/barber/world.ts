// The barber-pole world: one three.js scene holding four places far apart (the medieval shop interior, the medieval
// street, a 1745 Georgian street at sunset, a modern American street), the three barber poles (bandages that the
// wind twists into the red-and-white spiral, the 1745 pole, the glass pole that gains its blue), the flag, the shop
// sign and the cast. update(id, f, camera) poses everything for shot `id` at frame f (a pure function of id + f).
import * as THREE from "three";
import { Batch, boxGeo, V, lam, house, prop, quad, Kit } from "./build";
import { rep, ctex, rng, planksHD, beamHD, stoneHD, cobbleHD, grassHD, cloudHD, roofHD } from "./paint";
import { Pen, INK } from "./toon";
import { LIGHTS, LOOK, LightPreset } from "./lights";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Pool, Actor, Fx, stage } from "./cast";
import { FPS, SHOTS, camAt, V3, ShotDef, SET_X, SetName, CHAIR, STAFF, MPOLE, MPOLE_H, GPOLE, UPOLE, UFLAG, K, smooth, clamp01 } from "./story";

export const loadKit = () => Promise.resolve({} as Kit);

// ---------------- painted textures ----------------
/** spiral stripes: a canvas wrapped once around a cylinder, `turns` full turns over its height, colours in order,
 *  with thin dark seams between bands (painted, anti-aliased by 2x2 supersampling) */
const stripeTex = (key: string, cols: string[], turns: number, hPerW: number) => {
  const W = 512, H = Math.max(64, Math.round(512 * hPerW));
  return ctex("stripe" + key + H, W, H, (g) => {
    const rgb = cols.map((c) => [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16)]);
    const im = g.createImageData(W, H), n = cols.length, band = W / n;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      let R = 0, G2 = 0, B = 0;
      for (const [sx, sy] of [[0.25, 0.25], [0.75, 0.25], [0.25, 0.75], [0.75, 0.75]]) {
        const u = x + sx + ((y + sy) / H) * turns * W; // shear: one turn of every band per H / turns
        const i = Math.floor(u / band), fr = u / band - i, c = rgb[((i % n) + n) % n];
        const seam = Math.min(fr, 1 - fr) * band < 2.2 ? 0.55 : 1;
        R += c[0] * seam; G2 += c[1] * seam; B += c[2] * seam;
      }
      const o = (y * W + x) * 4; im.data[o] = R / 4; im.data[o + 1] = G2 / 4; im.data[o + 2] = B / 4; im.data[o + 3] = 255;
    }
    g.putImageData(im, 0, 0);
  });
};
const plasterTex = (key: string, base: string) => ctex("plaster" + key, 1024, 1024, (g, r) => {
  g.fillStyle = base; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 90; i++) {
    const x = r() * 1024, y = r() * 1024, rr = 30 + r() * 120, light = r() > 0.5;
    const gr = g.createRadialGradient(x, y, 0, x, y, rr);
    gr.addColorStop(0, light ? "rgba(255,255,255,0.08)" : "rgba(110,80,50,0.07)"); gr.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = gr; g.fillRect(x - rr, y - rr, rr * 2, rr * 2);
  }
  for (let i = 0; i < 6; i++) { // hairline cracks
    let x = r() * 1024, y = r() * 800; g.strokeStyle = "rgba(110,85,60,0.35)"; g.lineWidth = 1.5; g.beginPath(); g.moveTo(x, y);
    for (let k = 0; k < 5; k++) { x += (r() - 0.5) * 40; y += 10 + r() * 25; g.lineTo(x, y); } g.stroke();
  }
});
/** the shop sign: a brass bowl over crossed scissors on cream, no words */
const signTex = () => ctex("shopSign", 600, 420, (g) => {
  const p = new Pen(g);
  p.poly([[20, 20], [580, 20], [580, 400], [20, 400]], "#efe2c0", 14);
  p.poly([[44, 44], [556, 44], [556, 376], [44, 376]], null, 5);
  p.poly([[180, 150], [420, 150], [380, 230], [220, 230]], "#d9a43a", 9);
  p.ell(300, 150, 120, 26, "#f0c95e", 9);
  for (const s of [-1, 1]) {
    p.rot = [s * 0.55, 300, 300, 0, 0];
    p.poly([[290, 240], [310, 240], [306, 360], [294, 360]], "#9aa2ad", 6);
    p.rot = null;
  }
  for (const s of [-1, 1]) p.ell(300 + s * 52, 352, 26, 20, "#c8323a", 7);
});
/** flag: 13 stripes and a starry canton (stars as dots), our own simple painting */
const flagTex = () => ctex("usFlag", 760, 400, (g) => {
  for (let i = 0; i < 13; i++) { g.fillStyle = i % 2 ? "#f6f2ea" : "#c8323a"; g.fillRect(0, (i * 400) / 13, 760, 400 / 13 + 1); }
  g.fillStyle = "#2f3f7a"; g.fillRect(0, 0, 330, (7 * 400) / 13);
  g.fillStyle = "#f6f2ea";
  for (let r2 = 0; r2 < 9; r2++) for (let c = 0; c < (r2 % 2 ? 5 : 6); c++) { g.beginPath(); g.arc(28 + c * 55 + (r2 % 2) * 27, 20 + r2 * 22.5, 7, 0, 7); g.fill(); }
});
const windowTex = (key: string, sky: string) => ctex("win" + key, 256, 256, (g) => {
  const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, sky); gr.addColorStop(1, "#fff4d8");
  g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  g.fillStyle = "rgba(90,140,70,0.85)"; for (let i = 0; i < 6; i++) { g.beginPath(); g.arc(30 + i * 45, 230, 40, 0, 7); g.fill(); }
});
const glassTex = () => ctex("shopGlass", 512, 256, (g) => {
  const gr = g.createLinearGradient(0, 0, 512, 256); gr.addColorStop(0, "#2b3f58"); gr.addColorStop(1, "#4d6b88");
  g.fillStyle = gr; g.fillRect(0, 0, 512, 256);
  g.fillStyle = "rgba(255,255,255,0.18)"; g.beginPath(); g.moveTo(60, 0); g.lineTo(140, 0); g.lineTo(40, 256); g.lineTo(-40, 256); g.fill();
  g.beginPath(); g.moveTo(190, 0); g.lineTo(215, 0); g.lineTo(115, 256); g.lineTo(90, 256); g.fill();
  // a chair silhouette and a mirror inside
  g.fillStyle = "rgba(20,25,35,0.55)"; g.fillRect(300, 120, 70, 90); g.fillRect(290, 190, 90, 20);
  g.fillStyle = "rgba(200,220,235,0.35)"; g.fillRect(400, 40, 80, 110);
});
const awningTex = () => ctex("awning", 512, 256, (g) => {
  for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#f4efe4" : "#c8323a"; g.fillRect(i * 64, 0, 64, 256); }
  g.fillStyle = "rgba(0,0,0,0.12)"; g.fillRect(0, 200, 512, 56);
});

// ---------------- small builders ----------------
const M4 = (x: number, y: number, z: number, ry = 0) => new THREE.Matrix4().makeRotationY(ry).setPosition(x, y, z);
const box = (b: Batch, mat: THREE.Material, x0: number, y0: number, z0: number, x1: number, y1: number, z1: number, tile = 0) =>
  b.add(boxGeo(V(x0, y0, z0), V(x1, y1, z1), tile, true), mat);
const cyl = (b: Batch, mat: THREE.Material, x: number, y: number, z: number, r: number, h: number, seg = 16, r2 = r) =>
  b.add(new THREE.CylinderGeometry(r2, r, h, seg).translate(0, h / 2, 0), mat, M4(x, y, z));
const ground = (b: Batch, mat: THREE.Material, x0: number, x1: number, z0: number, z1: number, tile: number, y = 0) =>
  b.add(quad(V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0), (x1 - x0) / tile, (z1 - z0) / tile), mat);
const beamBetween = (a: THREE.Vector3, c: THREE.Vector3, th: number) => {
  const g = new THREE.BoxGeometry(th, a.distanceTo(c), th);
  return g.applyMatrix4(new THREE.Matrix4().compose(a.clone().add(c).multiplyScalar(0.5), new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), c.clone().sub(a).normalize()), V(1, 1, 1)));
};

type Pole = { stripes: THREE.Mesh; tex: THREE.Texture; strips?: THREE.Mesh[]; base?: THREE.BufferAttribute[] };

export class World {
  root = new THREE.Group();
  private pool = new Pool();
  private actors: Actor[] = [];
  private fxs: Fx[] = [];
  private sets: Record<SetName, THREE.Group> = { shop: new THREE.Group(), med: new THREE.Group(), geo: new THREE.Group(), us: new THREE.Group() };
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial;
  private fog = new THREE.Fog("#bccbec", 25, 420);
  private sunDisc: THREE.Sprite;
  private sunCache = new Map<number, THREE.Vector3>();
  private clouds: THREE.Mesh[] = []; private cloudMaps: Record<"day" | "golden", THREE.Texture[]>;
  private mpole: Pole; private gpole: Pole; private upole: Pole; private upoleBlue: Pole;
  private sign = new THREE.Group(); private flag: THREE.Mesh; private candle!: THREE.Mesh;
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
    this.cloudMaps = { day: [0, 1, 2, 3].map((k) => cloudHD(k, LOOK.day.cloud)), golden: [0, 1, 2, 3].map((k) => cloudHD(k, LOOK.golden.cloud)) };
    for (let i = 0; i < 9; i++) {
      const a = (i / 9) * Math.PI * 2 + 0.3, d = 620 + (i % 3) * 60;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: this.cloudMaps.day[i % 4], color: new THREE.Color(1.1, 1.1, 1.1), transparent: true, depthWrite: false, fog: false }));
      const w = 130 + (i % 4) * 30;
      m.position.set(Math.cos(a) * d, 110 + (i % 4) * 34, Math.sin(a) * d - 200); m.scale.set(w, w / 2, 1);
      m.layers.set(NOINK); this.clouds.push(m); R.add(m);
    }
    this.buildShop();
    this.buildMed();
    this.buildGeo();
    this.buildUS();
    // poles
    this.mpole = this.makePole(this.sets.med, MPOLE[0], MPOLE[2], MPOLE_H, 0.075, ["#f6f1e6", "#c8323a"], true);
    this.gpole = this.makePole(this.sets.geo, GPOLE[0], GPOLE[2], 2.55, 0.08, ["#f6f1e6", "#c8323a"], false);
    this.upole = this.glassPole(["#f6f1e6", "#c8323a"]);
    this.upoleBlue = this.glassPole(["#f6f1e6", "#c8323a", "#f6f1e6", "#2f4f9a"]);
    // the medieval shop sign (appears on "sign"): bracket + hanging board, unlit painted face
    const wood = lam("darkWood", () => ({ map: rep(beamHD(), 1, 1), color: "#a07a5a" }));
    const sx = SET_X.med - 0.6, sz = -3.4;
    const bb = new Batch();
    bb.add(boxGeo(V(sx - 0.05, 3.05, -4.0), V(sx + 0.05, 3.15, sz + 0.05)), wood);
    bb.build(this.sign);
    const board = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.63), new THREE.MeshBasicMaterial({ map: signTex(), color: 0xe8e8e8, side: THREE.DoubleSide }));
    board.position.set(0, -0.38, 0); board.layers.set(NOINK);
    const hang = new THREE.Group(); hang.position.set(sx, 3.05, sz); hang.add(board); hang.rotation.y = Math.PI / 2 - 0.25;
    hang.name = "signHang";
    this.sign.add(hang);
    this.sets.med.add(this.sign);
    // American flag on a staff out of the wall
    const staffM = lam("flagStaff", () => ({ color: "#e9e2d2" }));
    const fb = new Batch();
    fb.add(beamBetween(V(UFLAG[0], UFLAG[1] - 0.25, -3.98), V(UFLAG[0] + 0.95, UFLAG[1] + 0.75, -2.95), 0.05), staffM);
    fb.build(this.sets.us);
    this.flag = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.6, 16, 2), lam("usFlagM", () => ({ map: flagTex(), side: THREE.DoubleSide })));
    this.flag.position.set(UFLAG[0] + 0.62, UFLAG[1] + 0.17, -3.3); this.flag.castShadow = true; this.flag.frustumCulled = false;
    this.sets.us.add(this.flag);
  }

  // ---------------- places ----------------
  private buildShop() {
    const G = this.sets.shop, wb = new Batch(), b = new Batch(), r = rng(3);
    const floor = lam("shopFloor", () => ({ map: planksHD() }));
    const plaster = lam("shopPlaster", () => ({ map: plasterTex("shop", "#ead7b4") }));
    const timber = lam("shopTimber", () => ({ map: rep(beamHD(), 1, 1), color: "#9a6e4c" }));
    const wood = lam("shopWood", () => ({ map: rep(beamHD(), 1, 1), color: "#c08a5c" }));
    const dark = lam("shopDark", () => ({ color: "#6e4a30" }));
    ground(wb, floor, -4, 4, -3, 4.5, 2.2);
    // back wall (z -2.6) with a window, side walls, ceiling: no shadows from the room shell (the sun lights the inside)
    wb.add(quad(V(-4, 0, -2.6), V(4, 0, -2.6), V(4, 3.1, -2.6), V(-4, 3.1, -2.6), 1, 1), plaster);
    wb.add(quad(V(-3.6, 0, 4.5), V(-3.6, 0, -2.6), V(-3.6, 3.1, -2.6), V(-3.6, 3.1, 4.5), 1, 1), plaster);
    wb.add(quad(V(3.6, 0, -2.6), V(3.6, 0, 4.5), V(3.6, 3.1, 4.5), V(3.6, 3.1, -2.6), 1, 1), plaster);
    wb.add(quad(V(-4, 3.1, -2.6), V(4, 3.1, -2.6), V(4, 3.1, 4.5), V(-4, 3.1, 4.5), 3, 3), lam("shopCeil", () => ({ map: planksHD(), color: "#b08a6a" })));
    wb.build(G, false);
    // timber frame on the back wall: posts, rail, braces; ceiling beams
    for (const x of [-3.0, -1.2, 1.2, 3.0]) box(b, timber, x - 0.09, 0, -2.6, x + 0.09, 3.1, -2.48);
    box(b, timber, -4, 1.0, -2.6, 4, 1.14, -2.5);
    box(b, timber, -4, 2.9, -2.6, 4, 3.1, -2.45);
    for (const z of [-1.6, 0.2, 2.0]) box(b, timber, -3.6, 2.86, z - 0.11, 3.6, 3.1, z + 0.11);
    // window in the back wall (left), bright outside
    const winM = new THREE.MeshBasicMaterial({ map: windowTex("shop", "#9cc6ef"), color: new THREE.Color(1.25, 1.2, 1.1) });
    const win = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 1.0), winM); win.position.set(-2.1, 1.9, -2.59); G.add(win);
    box(b, dark, -2.7, 1.36, -2.62, -1.5, 1.44, -2.44); box(b, dark, -2.7, 2.38, -2.62, -1.5, 2.46, -2.5);
    box(b, dark, -2.7, 1.36, -2.62, -2.62, 2.46, -2.5); box(b, dark, -1.58, 1.36, -2.62, -1.5, 2.46, -2.5); box(b, dark, -2.14, 1.4, -2.6, -2.06, 2.42, -2.55);
    // shelves with jars (right of the back wall) + a hanging towel rail
    for (const y of [1.45, 1.95]) {
      box(b, wood, 0.4, y, -2.6, 2.6, y + 0.05, -2.35);
      for (let i = 0; i < 7; i++) {
        const cols = ["#5aa0b8", "#c8683a", "#7aa04f", "#d8b04a", "#8c5a9a", "#c8323a", "#e9e2d2"];
        const x = 0.55 + i * 0.3 + (r() - 0.5) * 0.06, h = 0.16 + r() * 0.14;
        cyl(b, lam("jar" + (i % 7), () => ({ color: cols[i % 7] })), x, y + 0.05, -2.47, 0.06 + r() * 0.02, h, 12);
      }
    }
    // the chair: seat, legs, tall back, low arms (seat top 0.48, arms 0.64), red cushion
    const [cx, , cz] = CHAIR;
    box(b, wood, cx - 0.32, 0.42, cz - 0.28, cx + 0.32, 0.48, cz + 0.25);
    for (const [lx, lz] of [[-0.28, -0.24], [0.28, -0.24], [-0.28, 0.21], [0.28, 0.21]]) box(b, wood, cx + lx - 0.035, 0, cz + lz - 0.035, cx + lx + 0.035, 0.42, cz + lz + 0.035);
    box(b, wood, cx - 0.32, 0.42, cz - 0.31, cx + 0.32, 1.42, cz - 0.25);
    box(b, wood, cx - 0.36, 1.36, cz - 0.33, cx + 0.36, 1.46, cz - 0.23);
    for (const s of [-1, 1]) { box(b, wood, cx + s * 0.34 - 0.04, 0.6, cz - 0.26, cx + s * 0.34 + 0.04, 0.65, cz + 0.22); box(b, wood, cx + s * 0.34 - 0.03, 0.42, cz + 0.17, cx + s * 0.34 + 0.03, 0.6, cz + 0.22); }
    box(b, lam("cushion", () => ({ color: "#b8443a" })), cx - 0.27, 0.48, cz - 0.22, cx + 0.27, 0.52, cz + 0.2);
    // the staff the patients squeezed (beside the chair) and the brass bowl on the floor
    cyl(b, lam("staffWood", () => ({ color: "#a8784a" })), STAFF[0], 0, STAFF[2], 0.03, 1.75, 12);
    cyl(b, lam("staffWood", () => ({ color: "#a8784a" })), STAFF[0], 1.75, STAFF[2], 0.03, 0.04, 12, 0.045);
    const brass = twoTone(new THREE.MeshPhongMaterial({ color: "#d9a43a", specular: "#fff0c0", shininess: 60 }), 0.2);
    b.add(new THREE.CylinderGeometry(0.17, 0.11, 0.09, 24).translate(0, 0.045, 0), brass, M4(STAFF[0] - 0.05, 0, STAFF[2] + 0.32));
    // side table with tools, basin and a candle
    box(b, wood, 1.4, 0.72, -1.7, 2.4, 0.78, -1.05);
    for (const [lx, lz] of [[1.45, -1.65], [2.35, -1.65], [1.45, -1.1], [2.35, -1.1]]) box(b, wood, lx - 0.03, 0, lz - 0.03, lx + 0.03, 0.72, lz + 0.03);
    b.add(new THREE.CylinderGeometry(0.22, 0.14, 0.12, 24).translate(0, 0.06, 0), brass, M4(1.75, 0.78, -1.4));
    box(b, lam("towel", () => ({ color: "#f3ecdc" })), 2.0, 0.78, -1.6, 2.3, 0.84, -1.35);
    cyl(b, lam("candle", () => ({ color: "#f4ead2" })), 2.18, 0.78, -1.2, 0.035, 0.2, 10);
    this.candle = new THREE.Mesh(new THREE.SphereGeometry(0.03, 10, 8).scale(1, 1.8, 1), new THREE.MeshBasicMaterial({ color: new THREE.Color(4, 2.6, 1.0) }));
    this.candle.position.set(2.18, 1.03, -1.2); this.candle.layers.set(NOINK); G.add(this.candle);
    // stool and a barrel by the left wall, a stand with a razor strop
    cyl(b, wood, -2.4, 0, -1.6, 0.22, 0.45, 16); cyl(b, wood, -2.4, 0.45, -1.6, 0.25, 0.04, 16);
    b.add(new THREE.CylinderGeometry(0.3, 0.3, 0.8, 18).translate(0, 0.4, 0), lam("barrel", () => ({ map: rep(beamHD(), 2, 1), color: "#b07a4a" })), M4(-3.0, 0, -2.1));
    for (const y of [0.15, 0.65]) cyl(b, lam("iron", () => ({ color: "#4a4a52" })), -3.0, y, -2.1, 0.305, 0.04, 18);
    b.build(G);
  }

  private street(G: THREE.Group, X: number, styles: number[], hs: number[], seed: number, pave: THREE.Material, road: THREE.Material, timber = false) {
    const b = new Batch(), r = rng(seed);
    ground(b, pave, X - 60, X + 60, -4, 1.0, 2.0, 0.0);
    ground(b, road, X - 60, X + 60, 1.0, 40, 3.0, -0.01);
    box(b, lam("curb", () => ({ color: "#bdb3a4" })), X - 60, -0.01, 0.95, X + 60, 0.12, 1.12);
    let x = X - 34;
    while (x < X + 34) {
      const w = [6.5, 7, 8][Math.floor(r() * 3)];
      const h = hs[Math.floor(r() * hs.length)];
      const cxh = x + w / 2;
      const si = styles[Math.floor(r() * styles.length)];
      if (!(timber && Math.abs(cxh - (X - 0.6)) < 4)) house(b, cxh, -8, 0, w, 8, h, si, 0);
      x += w + 0.05;
    }
    // far row across the street (seen behind the camera's shoulder in wides)
    for (let i = 0; i < 8; i++) house(b, X - 30 + i * 8, 48, Math.PI, 7.6, 8, 8.4, styles[i % styles.length], 0);
    b.build(G);
  }

  private buildMed() {
    const X = SET_X.med, G = this.sets.med, b = new Batch();
    const cobble = lam("cobbleHD", () => ({ map: cobbleHD() }));
    const dirt = lam("dirtRoad", () => ({ map: stoneHD("dirtHD", ["#cdb894", "#c4ae8a", "#d6c29e", "#bfa984"], "#a8916f") }));
    this.street(G, X, [3, 3, 4, 0, 1], [7, 8.4], 21, cobble, dirt, true);
    // the barber's shop: cream timber frame, door in the middle
    const sb = new Batch();
    house(sb, X - 0.6, -8, 0, 6.5, 8, 7, 3, 0);
    // props: barrels, a cart, a bench, a tree
    const wood = lam("medWood", () => ({ map: rep(beamHD(), 1, 1), color: "#b07a4a" }));
    for (const [x, z] of [[X - 3.6, -3.4], [X - 3.1, -3.55]]) {
      sb.add(new THREE.CylinderGeometry(0.32, 0.32, 0.85, 18).translate(0, 0.425, 0), lam("barrelM", () => ({ map: rep(beamHD(), 2, 1), color: "#b07a4a" })), M4(x, 0, z));
      for (const y of [0.15, 0.7]) sb.add(new THREE.CylinderGeometry(0.325, 0.325, 0.04, 18).translate(0, 0.02, 0), lam("iron", () => ({ color: "#4a4a52" })), M4(x, y, z));
    }
    box(sb, wood, X + 3.2, 0.42, -3.75, X + 4.8, 0.48, -3.4);
    for (const lx of [X + 3.3, X + 4.7]) box(sb, wood, lx - 0.04, 0, -3.7, lx + 0.04, 0.42, -3.45);
    sb.build(G);
    const pb = new Batch(); prop(pb, {} as Kit, "tree_oak", X + 8.5, 0, -2.6, 5.2); prop(pb, {} as Kit, "plant_bush", X + 2.6, 0, -3.6, 0.7); pb.build(G);
  }

  private buildGeo() {
    const X = SET_X.geo, G = this.sets.geo;
    const pave = lam("flagstone", () => ({ map: stoneHD("flagHD", ["#cfc4b2", "#c6baa6", "#d8cebd", "#bfb39f"], "#9e927f") }));
    const cobble = lam("cobbleHD", () => ({ map: cobbleHD() }));
    this.street(G, X, [7, 2, 7, 6, 0], [9.8, 8.4], 33, pave, cobble);
    const b = new Batch();
    // iron railings + a lamp post
    const iron = lam("ironG", () => ({ color: "#2f3138" }));
    for (let i = 0; i < 26; i++) box(b, iron, X - 6 + i * 0.12 - 0.012, 0, -3.85, X - 6 + i * 0.12 + 0.012, 0.95, -3.83);
    box(b, iron, X - 6, 0.9, -3.86, X - 2.9, 0.95, -3.82);
    cyl(b, iron, X + 3.6, 0, -3.5, 0.05, 3.0, 10);
    b.add(new THREE.CylinderGeometry(0.16, 0.12, 0.35, 6).translate(0, 0.17, 0), lam("lampGlass", () => ({ color: "#f3d79a" })), M4(X + 3.6, 3.0, -3.5));
    b.build(G);
  }

  private buildUS() {
    const X = SET_X.us, G = this.sets.us;
    const side = lam("sidewalk", () => ({ map: stoneHD("swHD", ["#d6d0c6", "#cec8be", "#ddd8cf", "#c8c1b6"], "#aaa398") }));
    const asphalt = lam("asphalt", () => ({ map: stoneHD("asHD", ["#5a5d66", "#55585f", "#60636b", "#50535a"], "#45474d") }));
    this.street(G, X, [7, 7, 2, 0, 5], [8.4, 9.8], 47, side, asphalt);
    const b = new Batch();
    // storefront: dark frame, big window, door, striped awning
    const frame = lam("storeFrame", () => ({ color: "#2f4a6a" }));
    box(b, frame, X - 2.6, 0, -4.02, X + 2.4, 2.75, -3.92);
    const glass = new THREE.MeshBasicMaterial({ map: glassTex(), color: 0xd8d8d8 });
    const gw = new THREE.Mesh(new THREE.PlaneGeometry(2.3, 1.7), glass); gw.position.set(X - 1.2, 1.35, -3.9); G.add(gw);
    box(b, lam("storeDoor", () => ({ color: "#6a3f2a" })), X + 0.35, 0, -3.92, X + 1.35, 2.3, -3.88);
    cyl(b, lam("brassKnob", () => ({ color: "#d9a43a" })), X + 1.2, 1.05, -3.86, 0.03, 0.04, 8);
    const aw = lam("awningM", () => ({ map: awningTex(), side: THREE.DoubleSide }));
    b.add(quad(V(X - 2.7, 2.65, -3.92), V(X + 0.2, 2.65, -3.92), V(X + 0.2, 2.25, -2.95), V(X - 2.7, 2.25, -2.95), 1, 1), aw);
    b.add(quad(V(X - 2.7, 2.25, -2.95), V(X + 0.2, 2.25, -2.95), V(X + 0.2, 2.02, -2.95), V(X - 2.7, 2.02, -2.95), 1, 0.3), aw);
    // wall bracket for the pole
    const chrome = twoTone(new THREE.MeshPhongMaterial({ color: "#c9ccd2", specular: "#ffffff", shininess: 80 }), 0.2);
    box(b, chrome, UPOLE[0] - 0.04, UPOLE[1] - 0.75, -3.98, UPOLE[0] + 0.04, UPOLE[1] - 0.68, UPOLE[2]);
    box(b, chrome, UPOLE[0] - 0.04, UPOLE[1] + 0.7, -3.98, UPOLE[0] + 0.04, UPOLE[1] + 0.77, UPOLE[2]);
    cyl(b, chrome, UPOLE[0], UPOLE[1] - 0.78, UPOLE[2], 0.13, 0.12, 24, 0.11);
    cyl(b, chrome, UPOLE[0], UPOLE[1] + 0.62, UPOLE[2], 0.11, 0.12, 24, 0.13);
    const globe = new THREE.Mesh(new THREE.SphereGeometry(0.15, 24, 16), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.6, 1.55, 1.45) }));
    globe.position.set(UPOLE[0], UPOLE[1] + 0.86, UPOLE[2]); G.add(globe);
    // planters, a hydrant, a bench
    const pot = lam("planter", () => ({ color: "#8a8f96" }));
    for (const x of [X - 3.2, X + 2.8]) { box(b, pot, x - 0.3, 0, -3.75, x + 0.3, 0.45, -3.2); }
    b.build(G);
    const pb = new Batch();
    for (const x of [X - 3.2, X + 2.8]) prop(pb, {} as Kit, "plant_bush", x, 0.45, -3.47, 0.75);
    prop(pb, {} as Kit, "tree_default", X + 7.5, 0, 0.4, 5.5); prop(pb, {} as Kit, "tree_default", X - 8.0, 0, 0.4, 5.2);
    pb.build(G);
    const hb = new Batch();
    cyl(hb, lam("hydrant", () => ({ color: "#c8323a" })), X + 4.4, 0, 0.6, 0.12, 0.6, 14); cyl(hb, lam("hydrant", () => ({ color: "#c8323a" })), X + 4.4, 0.6, 0.6, 0.13, 0.12, 14, 0.06);
    hb.build(G);
  }

  /** wooden pole with a ball top; a stripe sleeve that grows (medieval) and optional cloth strips */
  private makePole(G: THREE.Group, x: number, z: number, h: number, r: number, cols: string[], strips: boolean): Pole {
    const b = new Batch();
    const wood = lam("poleWood", () => ({ color: "#b8875a" }));
    cyl(b, wood, x, 0, z, r, h, 18);
    cyl(b, lam("poleBase", () => ({ map: stoneHD("copeHD") })), x, 0, z, 0.2, 0.12, 18, 0.16);
    b.add(new THREE.SphereGeometry(r * 1.7, 18, 12).translate(0, h + r * 1.2, 0), lam("poleKnob", () => ({ color: "#d9a43a" })), M4(x, 0, z));
    b.build(G);
    const tex = stripeTex(cols.join(""), cols, 4, (h * 0.85) / (2 * Math.PI * r * 1.15) * 0.25);
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(1, 1);
    const mat = lam("stripe" + cols.join("") + h, () => ({ map: tex }));
    const sl = new THREE.Mesh(new THREE.CylinderGeometry(r * 1.15, r * 1.15, h * 0.85, 32, 1, true).translate(0, -h * 0.425, 0), mat);
    sl.position.set(x, h * 0.95, z); sl.castShadow = true; sl.receiveShadow = true;
    G.add(sl);
    const pole: Pole = { stripes: sl, tex };
    if (strips) {
      pole.strips = []; pole.base = [];
      const cm = lam("bandage", () => ({ map: ctex("bandageTex", 64, 512, (g, rr) => {
        g.fillStyle = "#f6f1e6"; g.fillRect(0, 0, 64, 512);
        for (let i = 0; i < 6; i++) { g.fillStyle = "rgba(200,50,58,0.9)"; g.beginPath(); g.ellipse(20 + rr() * 24, 40 + rr() * 440, 10 + rr() * 10, 18 + rr() * 30, 0, 0, 7); g.fill(); }
      }), side: THREE.DoubleSide }));
      for (let i = 0; i < 3; i++) {
        const g2 = new THREE.PlaneGeometry(0.1, 1.5, 1, 14).translate(0, -0.75, 0);
        const m = new THREE.Mesh(g2, cm);
        m.position.set(x + (i - 1) * 0.11, h * 0.92, z + 0.09); m.castShadow = true; m.frustumCulled = false;
        G.add(m); pole.strips.push(m); pole.base.push((g2.attributes.position as THREE.BufferAttribute).clone());
      }
    }
    return pole;
  }
  private glassPole(cols: string[]): Pole {
    const G = this.sets.us, h = 1.3, r = 0.1;
    const tex = stripeTex(cols.join(""), cols, 3, h / (2 * Math.PI * r) * 0.35);
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 32, 1, true).translate(0, 0, 0), new THREE.MeshBasicMaterial({ map: tex, color: new THREE.Color(1.05, 1.05, 1.05) }));
    m.position.set(UPOLE[0], UPOLE[1] - 0.05, UPOLE[2]);
    G.add(m);
    return { stripes: m, tex };
  }

  // ---------------- per frame ----------------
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

  private posePoles(id: number, f: number) {
    const t = f / FPS;
    // medieval: strips appear on "hung", flutter in the wind, the spiral grows down the pole as they wrap
    const mp = this.mpole;
    const show = id === 4 && f >= K.hung + 2;
    const wrap = smooth((f - K.twisted) / (K.spiral + 14 - K.twisted));
    mp.stripes.visible = id === 4 && wrap > 0.001;
    mp.stripes.scale.set(1, Math.max(0.001, wrap), 1);
    mp.tex.offset.x = f >= K.spinning - 10 ? -(f - (K.spinning - 10)) * 0.012 : 0;
    const gust = smooth((f - K.wind + 4) / 10) * (1 - smooth((f - 624) / 20));
    mp.strips!.forEach((m, i) => {
      m.visible = show && wrap < 0.98;
      const shrink = 1 - wrap;
      m.scale.set(1, Math.max(0.001, shrink), 1);
      const pos = m.geometry.attributes.position as THREE.BufferAttribute, base = mp.base![i];
      for (let k = 0; k < pos.count; k++) {
        const y = base.getY(k), u = -y / 1.5;
        const calm = 0.02 * Math.sin(t * 3 + i + u * 4) * u;
        const blow = gust * (0.55 * u * u + 0.08 * Math.sin(t * 17 + i * 2 + u * 9) * u);
        pos.setXYZ(k, base.getX(k) + blow, y + gust * 0.3 * u * u, base.getZ(k) + calm + gust * 0.12 * Math.sin(t * 11 + u * 7 + i) * u);
      }
      pos.needsUpdate = true;
    });
    // the 1745 pole turns slowly; the American pole spins, blue arrives with the puff on "blue"
    this.gpole.tex.offset.x = -f * 0.006;
    const blue = f >= K.blue - 8;
    this.upole.stripes.visible = !blue; this.upoleBlue.stripes.visible = blue;
    this.upole.tex.offset.x = -f * 0.014; this.upoleBlue.tex.offset.x = -f * 0.014;
    // sign appears with a swing on "sign"
    const hang = this.sign.getObjectByName("signHang")!;
    this.sign.visible = f >= K.sign - 6;
    const ts = (f - (K.sign - 6)) / FPS;
    hang.rotation.z = ts > 0 ? 0.35 * Math.exp(-ts * 2.2) * Math.cos(ts * 7) : 0;
    // flag waves
    const fp = this.flag.geometry.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < fp.count; i++) {
      const ix = i % 17, u = ix / 16, y = fp.getY(i);
      fp.setXYZ(i, -0.55 + u * 1.1, y, 0.09 * u * Math.sin(t * 5 - u * 5) + 0.03 * u * Math.sin(t * 9 - u * 8));
    }
    fp.needsUpdate = true;
    this.flag.rotation.y = -0.45;
    this.candle.scale.set(1, 1 + 0.12 * Math.sin(t * 13) + 0.06 * Math.sin(t * 29), 1);
  }

  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light];
    for (const [k, g] of Object.entries(this.sets)) g.visible = k === s.set;
    const c = camAt(id, f);
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll);
    cam.fov = c.fov; cam.near = 0.1; cam.far = 1500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    const focus = V(...c.look), dist = cam.position.distanceTo(focus);
    cam.layers.enable(NOINK);
    const lk = s.light === "golden" ? "golden" : "day";
    const Kl = LOOK[s.light], sunDir = this.shotSun(id, s, L);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI;
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    let Rr = THREE.MathUtils.clamp(dist * 1.15 + 5, 8, 45);
    if (s.light === "golden") Rr = Math.max(Rr, 22);
    this.sun.position.copy(focus).addScaledVector(sunDir, 120); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera;
    sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 10; sc.far = 300; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift);
    TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...Kl.bounce); TONE.uSat.value = Kl.sat;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad;
    CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    const su = this.skyMat.uniforms;
    Kl.sky.c.forEach((h, i) => untone(h, su["c" + i].value));
    const e = Kl.sky.e.map((deg) => THREE.MathUtils.degToRad(deg));
    su.e.value.set(e[1], e[2], e[3], e[4]);
    this.sky.position.copy(cam.position);
    untone(L.fog, this.fog.color); this.fog.near = L.fogNear; this.fog.far = L.fogFar;
    scene.fog = this.fog; scene.background = null;
    this.sunDisc.visible = s.light === "golden";
    if (this.sunDisc.visible) { this.sunDisc.position.copy(cam.position).addScaledVector(sunDir, 900); this.sunDisc.scale.setScalar(2 * 900 * Math.tan(THREE.MathUtils.degToRad(1.7))); }
    for (let i = 0; i < this.clouds.length; i++) {
      const m = this.clouds[i], mat = m.material as THREE.MeshBasicMaterial;
      m.position.x = Math.cos((i / 9) * Math.PI * 2 + 0.3) * (620 + (i % 3) * 60) + cam.position.x;
      m.lookAt(cam.position.x, m.position.y, cam.position.z); mat.map = this.cloudMaps[lk][i % 4];
      m.visible = s.set !== "shop";
    }
    this.posePoles(id, f);
    // ---- cast + effects ----
    const right = V(0, 0, 0).setFromMatrixColumn(cam.matrixWorld, 0);
    const st = stage(id, f, { pos: cam.position, right, sun: sunDir });
    this.frustum.setFromProjectionMatrix(this.m4.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
    let ai = 0;
    const used: Actor[] = [];
    for (const p of st.places) {
      const sc2 = p.scale ?? 1;
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y + 1.1 * sc2, p.z), 2.5))) continue;
      const a = this.actor(ai++);
      const [w, h, k] = p.size ?? [300, 500, 0.5];
      a.r = this.pool.req(p.key, w, h, k, p.draw);
      a.mesh.visible = true;
      a.mesh.position.set(p.x, p.y, p.z);
      a.mesh.rotation.set(0, p.yaw ?? Math.atan2(cam.position.x - p.x, cam.position.z - p.z), p.roll ?? 0);
      a.mesh.scale.set(p.mirror ? -sc2 : sc2, sc2, sc2);
      a.mesh.castShadow = L.actorShadow;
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
// silence unused-import lint for helpers kept for later passes
void grassHD; void roofHD; void clamp01; void INK; void GPOLE;
