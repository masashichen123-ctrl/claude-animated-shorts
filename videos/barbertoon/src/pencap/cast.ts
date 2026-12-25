// The pen cap cast as lit flat sprites in the 3D world (canvas pool, lit cards, contact blobs, blinks) + the staging of every shot.
import * as THREE from "three";
import { INK_U, Pen, bodyFront, bodySide, fxPuff, fxShadow, fxContact, Outfit, Expr, FrontOpts, SideOpts, ArmCtl, INK, SKIN } from "./toon";
import { FPS, SHOTS, C, TOTAL, V3, SET_X, clamp01, seg, lerp, pop, camAt, DESK, PEN, TOP, SIDE, PUPILS, PZ, TAB, SEATS, CHART, FOOD, AIR, PLUG, capFly, slip, BENCH, BOTX, fillAt, DOC } from "./story";
import { NOINK } from "./ink";
import { cardShade, blobMaterial, CARD_K } from "./cardshade";


// ---------------- canvas pool ----------------
type Entry = { cv: HTMLCanvasElement; tex: THREE.CanvasTexture; w: number; h: number };
export type Req = { key: string; w: number; h: number; k: number; draw: (p: Pen) => void; tex?: THREE.CanvasTexture };
const makeEntry = (w: number, h: number): Entry => {
  const cv = document.createElement("canvas");
  cv.width = w; cv.height = h;
  const tex = new THREE.CanvasTexture(cv);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  return { cv, tex, w, h };
};
export class Pool {
  private live = new Map<string, Entry>();
  private free: Entry[] = [];
  private reqs: Req[] = [];
  req(key: string, w: number, h: number, k: number, draw: (p: Pen) => void) {
    const r: Req = { key: `${w}x${h}|${key}`, w, h, k, draw };
    this.reqs.push(r);
    return r;
  }
  flush() {
    const want = new Map<string, Req[]>();
    for (const r of this.reqs) { const l = want.get(r.key); if (l) l.push(r); else want.set(r.key, [r]); }
    for (const [key, e] of this.live) if (!want.has(key)) { this.live.delete(key); this.free.push(e); }
    for (const [key, rs] of want) {
      let e = this.live.get(key);
      if (!e) {
        const r = rs[0], i = this.free.findIndex((x) => x.w === r.w && x.h === r.h);
        e = i >= 0 ? this.free.splice(i, 1)[0] : makeEntry(r.w, r.h);
        const g = e.cv.getContext("2d")!;
        g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, e.w, e.h); g.setTransform(r.k, 0, 0, r.k, 0, 0);
        r.draw(new Pen(g));
        e.tex.needsUpdate = true;
        this.live.set(key, e);
      }
      for (const r of rs) r.tex = e.tex;
    }
    this.reqs = [];
  }
}

// ---------------- sprite meshes ----------------
const blank = (() => { const c = document.createElement("canvas"); c.width = c.height = 2; return new THREE.CanvasTexture(c); })();
export const SU = 0.00216; // metres per design unit: 1000 units = 2.16 m
export const SU_SWING = 2.3 / 1830; // swing canvas: rope of 1830 units = 2.3 m
const BODY = (() => { const g = new THREE.PlaneGeometry(600 * SU, 1000 * SU); g.translate(0, (975 - 500) * SU, 0); return g; })();
const CARD = new THREE.PlaneGeometry(1, 1);
/** world roots that hold actors (to find the scene's sun when world.ts does not pass it) */
const ROOTS = new Set<THREE.Object3D>();

/** lit flat character: cardShade() material, receives shadows (dims to the bright floor only), casts its silhouette
 *  when world.ts says so (golden). Drawn after the contact blobs (renderOrder 1). */
export class Actor {
  mesh: THREE.Mesh; mat: THREE.MeshLambertMaterial; dmat: THREE.MeshDepthMaterial; r: Req | null = null;
  constructor(parent: THREE.Object3D, geo: THREE.BufferGeometry = BODY) {
    this.mat = cardShade(new THREE.MeshLambertMaterial({ map: blank, alphaTest: 0.5, side: THREE.DoubleSide }));
    this.mat.alphaToCoverage = false; // A2C + MSAA left 1 px sky-depth seams on blurred far cards (POST)
    this.dmat = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: blank, alphaTest: 0.5, side: THREE.DoubleSide });
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.customDepthMaterial = this.dmat;
    // rim width is in output pixels: tell the card shader the render height (1920 = 1080 x 1920 frame)
    this.mesh.onBeforeRender = (r) => { const rt = r.getRenderTarget(); CARD_K.uPx.value = (rt ? rt.height : r.domElement.height) / 1920; };
    this.mesh.castShadow = false; this.mesh.receiveShadow = true; this.mesh.visible = false;
    this.mesh.rotation.order = "YXZ"; this.mesh.renderOrder = 1; this.mesh.layers.set(NOINK);
    parent.add(this.mesh);
    ROOTS.add(parent);
  }
  bind() { const t = this.r?.tex; if (t) { this.mat.map = t; this.dmat.map = t; } }
}
/** unlit effect card: hard cut-out (ink drawings), soft see-through (dust, mist) or a multiply ground blob */
export class Fx {
  mesh: THREE.Mesh; mat: THREE.MeshBasicMaterial; soft: THREE.MeshBasicMaterial; blob: THREE.MeshBasicMaterial; r: Req | null = null;
  constructor(parent: THREE.Object3D) {
    this.mat = new THREE.MeshBasicMaterial({ map: blank, alphaTest: 0.5, side: THREE.DoubleSide });
    this.mat.alphaToCoverage = false; // A2C + MSAA left 1 px sky-depth seams on blurred far cards (POST)
    this.soft = new THREE.MeshBasicMaterial({ map: blank, transparent: true, depthWrite: false, side: THREE.DoubleSide });
    this.blob = blobMaterial(blank);
    this.mesh = new THREE.Mesh(CARD, this.mat);
    this.mesh.visible = false; this.mesh.layers.set(NOINK);
    parent.add(this.mesh);
  }
  use(soft: boolean) { this.mesh.material = soft ? this.soft : this.mat; }
  bind() {
    const t = this.r?.tex;
    if (!t) return;
    if (this.r!.key.includes("|blob|")) {
      // no mipmaps: at grazing views the mip chain averages the blob with its white surround and it fades out
      if (t.generateMipmaps) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.needsUpdate = true; }
      this.blob.map = t; this.mesh.material = this.blob; this.mesh.renderOrder = 0.5;
    }
    else { this.mat.map = t; this.soft.map = t; this.mesh.renderOrder = 0; }
  }
}

// ---------------- placements ----------------
export type Place = {
  key: string; draw: (p: Pen) => void; x: number; y: number; z: number;
  scale?: number; mirror?: boolean; yaw?: number; geo?: "body" | "swing"; roll?: number; size?: [number, number, number]; sx?: number; sy?: number; wide?: boolean; noShadow?: boolean;
};
export type FxPlace = { key: string; cw: number; ch: number; draw: (p: Pen) => void; x: number; y: number; z: number; w: number; h: number; flat?: boolean; rot?: number; soft?: boolean };
/** sun = world direction TOWARD the sun (optional: when absent the scene's shadow-casting light is used) */
export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun?: THREE.Vector3 };
export type Stage = { places: Place[]; fx: FxPlace[] };

const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const q = (v: number, n = 120) => Math.round(v * n) / n;
/** head-shape seed: 7 shapes, so marching soldiers in step still share canvases */
const seedOf = (i: number) => ((i * 5 + 3) % 7) + 1;
/** drawing resolution by distance: [canvas w, h, scale from the 600 x 1000 design]; sized for the 1440 x 2560 final */
const tier = (d: number): [number, number, number] =>
  d < 3.2 ? [1800, 3000, 3.0] : d < 6.5 ? [1080, 1800, 1.8] : d < 16 ? [480, 800, 0.8] : [240, 400, 0.4];

// ---------------- light ----------------
const SUN = new THREE.Vector3(0.5, 0.75, -0.4).normalize();
const tmp = new THREE.Vector3();
let LNAME: "day" | "golden" | "box" | "night" = "day";
const sunOf = (root: THREE.Object3D) => {
  let s: THREE.DirectionalLight | null = null;
  root.traverse((o) => { if (!s && o instanceof THREE.DirectionalLight && o.castShadow) s = o; });
  return s as THREE.DirectionalLight | null;
};
/** the sun of the world that is calling: the attached root whose sun target sits on this camera's view axis */
const findSun = (cam: CamInfo, out: THREE.Vector3) => {
  if (cam.sun) return out.copy(cam.sun).normalize();
  let best: THREE.DirectionalLight | null = null, err = Infinity;
  for (const r of ROOTS) {
    if (!r.parent) continue;
    const s = sunOf(r);
    if (!s) continue;
    const d = tmp.copy(s.target.position).sub(cam.pos), e = Math.abs(d.dot(cam.right)) / (d.length() || 1);
    if (e < err) { err = e; best = s; }
  }
  return best ? out.copy(best.position).sub(best.target.position).normalize() : out;
};
/** canvas angle the sun comes FROM on an upright card facing the camera, in 45-degree steps (small texture cache) */
const light2D = (cam: CamInfo, mirror: boolean) => {
  const sx = SUN.dot(cam.right) * (mirror ? -1 : 1), sy = -SUN.y;
  return Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) * (Math.PI / 4);
};

/** front / side view and mirroring for someone at (x, z) walking along (dx, dz); fs = foreshortening of the walk */
const viewOf = (cam: CamInfo, x: number, z: number, dx: number, dz: number) => {
  const tx = cam.pos.x - x, tz = cam.pos.z - z, tl = Math.hypot(tx, tz) || 1;
  const c = (tx * dx + tz * dz) / tl;
  return { side: c < 0.57, mirror: dx * cam.right.x + dz * cam.right.z < 0, fs: Math.round(Math.sqrt(Math.max(0, 1 - c * c)) * 20) / 20 };
};

// ---------------- life: blinks and reaction timing ----------------
/** reference expression and action changes land 0-3 f before the word onset */
const LEAD = 2 / FPS;
/** eyelid 0 open .. 1 shut. Reference: gaps 0.5-2.3 s, 4-frame blink half / shut / shut / half, plus a blink across
 *  every expression swap (the shut frames hide the swap) */
const LID = [0.5, 1, 1, 0.5];

const lidAt = (t: number, i: number, swaps: number[] = []) => {
  const f = Math.round(t * FPS);
  for (const ts of swaps) { const k = f - Math.round((ts - LEAD) * FPS) + 1; if (k >= 0 && k < 4) return LID[k]; }
  let s = Math.round(-60 * hh(i, 9));
  for (let n = 0; s <= f && n < 400; n++) {
    const k = f - s;
    if (k >= 0 && k < 4) return LID[k];
    s += Math.round(15 + 54 * hh(i * 31 + n, 13)); // next blink 0.5-2.3 s later
  }
  return 0;
};
const fkey = (o: object) => JSON.stringify(o, (_k, v) => (typeof v === "number" ? q(v) : v));

type Who = { i: number; o: Outfit; okey: string };
const MIN_INK = 4.5;
/** screen pixels (1080 x 1920) of one metre at one metre from the lens; set per frame from the shot camera */
let PXM = 2600;
/** one character drawing in the 600 x 1000 design space, sized by distance, lit from the scene's sun */
const person = (cam: CamInfo, who: Who, x: number, y: number, z: number, view: { side: boolean; mirror: boolean }, fo: FrontOpts, so: SideOpts, scale = 1): Place & { tierKey: string } => {
  const d = cam.pos.distanceTo(tmp.set(x, y + 1.2, z)) / scale;
  const [w, h, k] = tier(d);
  const mirror = view.side && view.mirror, light = light2D(cam, mirror), seed = seedOf(who.i);
  // the outline is at least MIN_INK px wide on the 1080 x 1920 frame, however small or far the character is (4 % steps: few textures)
  const need = MIN_INK / (((PXM * SU) / d) * 2.68), ink = Math.min(17, 1.04 ** Math.ceil(Math.log(Math.max(INK_U, need)) / Math.log(1.04)));
  const f2: FrontOpts = { ...fo, light, seed, ink }, s2: SideOpts = { ...so, light, seed, ink };
  const key = view.side ? `S|${who.okey}|${fkey(s2)}` : `F|${who.okey}|${fkey(f2)}`;
  return {
    key, x, y, z, scale, mirror, tierKey: `${w}`,
    draw: (p) => (view.side ? bodySide(p, who.o, s2) : bodyFront(p, who.o, f2)),
    size: [w, h, k],
  };
};

/** ground shadow under a standing / sitting card (review rounds 2-4), multiply, blue-violet: a TIGHT contact pool right under
 *  the feet (~.5 on screen at the core) so nobody floats, plus by day (cards cast no real shadow) a lighter soft tail
 *  stretched AWAY from the sun, length ~1.6 m / tan(sun elevation), capped. Golden: world.ts casts real card shadows. */
const CONTACT: Record<"day" | "golden" | "box" | "night", [number, number, number]> = { day: [0.2, 0.21, 0.33], golden: [0.24, 0.2, 0.33], box: [0.42, 0.3, 0.3], night: [0.2, 0.18, 0.34] };
const TAIL: [number, number, number] = [0.42, 0.44, 0.62];
const toSrgb = (v: number) => { const c = clamp01(v); return c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055; };
const hexOf = (c: [number, number, number], k: number) => "#" + c.map((v) => Math.round(255 * toSrgb(1 - (1 - v) * k)).toString(16).padStart(2, "0")).join("");
const blob = (out: Stage, x: number, y: number, z: number, sc = 1, k = 1) => {
  const hl = Math.hypot(SUN.x, SUN.z) || 1, ox = -SUN.x / hl, oz = -SUN.z / hl, rot = Math.atan2(-ox, -oz);
  if (LNAME === "day" || LNAME === "night") {
    const el = Math.asin(Math.min(0.99, Math.max(0.1, SUN.y)));
    const len = Math.min(2.4, Math.max(0.5, 1.6 / Math.tan(el))) * sc, h = len + 0.55 * sc, c = 0.3 * h; // feet at v = .2 of the card
    const tc = hexOf(TAIL, k);
    out.fx.push({ key: `blob|shadow|${tc}`, cw: 128, ch: 256, draw: (p) => fxShadow(p, tc), x: x + ox * c, y: y + 0.018, z: z + oz * c,
      w: 0.72 * sc, h, flat: true, rot });
  }
  const cc = hexOf(CONTACT[LNAME], k);
  out.fx.push({ key: `blob|contact|${cc}`, cw: 128, ch: 128, draw: (p) => fxContact(p, cc), x: x + ox * 0.03 * sc, y: y + 0.022, z: z + oz * 0.03 * sc,
    w: 0.52 * sc, h: 0.4 * sc, flat: true, rot });
};

// ---------------- our cast ----------------
// (white heads, ink limbs and bright plain shirts, as in the earlier Shorts)
const base = { pants: "#241726", boots: "#241726" };
let wi = 1;
const W = (o: Partial<Outfit> & { jacket: string }): Who => ({ i: wi, o: { ...base, hat: "hair", ...o } as Outfit, okey: "w" + wi++ });
const wGirl = W({ jacket: "#e63e4a", hair: "#5e3626", long: true, build: "kid" });
const wP = [W({ jacket: "#2fae7a", hair: "#e8b040" }), W({ jacket: "#a45ce0", hair: "#b8402e", long: true }), W({ jacket: "#3a7de0", hair: "#43303c", cap: "#f5c22e", hat: "cap" })];
const wO = [W({ jacket: "#22b3a2", hair: "#e8b040", long: true }), W({ jacket: "#3f7de0", hair: "#c9c2cc", moustache: "#c9c2cc", build: "stout" }), W({ jacket: "#f0662e", hair: "#43303c", tie: "#f5c22e" })];
const wBoss = W({ jacket: "#a45ce0", hair: "#43303c", long: true });
const wL = [W({ jacket: "#7ac043", hair: "#5e3626", bow: "#e2404a" }), W({ jacket: "#f0569c", hair: "#e8b040", long: true })];
const wDoc = W({ jacket: "#fbfaff", hair: "#8a4a22", long: true });

const FWD = new THREE.Vector3(0, 0, -1), UPV = new THREE.Vector3(0, 1, 0);
/** metres per head-height on a card (adult head blob a = 134 units -> 249 units) */
const HHM = 249 * SU;
type Arm = Partial<ArmCtl>;
/** arm control that puts a hand exactly over world point T as seen by the camera (the card is a plane facing the lens) */
const aim = (cam: CamInfo, who: Who, x: number, z: number, y: number, T: V3, side: 1 | -1, ex: Arm = {}, scale = 1, chairDrop = 0): ArmCtl => {
  const kid = who.o.build === "kid", stout = who.o.build === "stout", hh2 = (kid ? HHM * (124 / 134) : HHM) * scale;
  let nx = cam.pos.x - x, nz = cam.pos.z - z; const nl = Math.hypot(nx, nz) || 1; nx /= nl; nz /= nl;
  const dx = T[0] - cam.pos.x, dy = T[1] - cam.pos.y, dz = T[2] - cam.pos.z, den = dx * nx + dz * nz || -1e-6;
  const t = ((x - cam.pos.x) * nx + (z - cam.pos.z) * nz) / den, px = cam.pos.x + dx * t, py = cam.pos.y + dy * t, pz = cam.pos.z + dz * t;
  const u = (px - x) * nz - (pz - z) * nx; // along the card's right edge
  const legs = kid ? 0.85 : stout ? 1.2 : 1.25, torso = kid ? 0.72 : stout ? 0.95 : 0.92, tw = kid ? 0.58 : stout ? 0.74 : 0.62;
  const sh = (legs - chairDrop + torso - 0.12) * hh2, sx = 0.85 * ((tw / 2) * (268 / 249) * hh2) / 1.06;
  return { dx: (side * (u - side * sx)) / hh2, dy: (sh - (py - y)) / hh2, ...ex };
};
const front = (cam: CamInfo, out: Stage, who: Who, x: number, z: number, fo: FrontOpts, f: number, o: { scale?: number; y?: number; blob?: number; wide?: boolean; lid?: boolean } = {}) => {
  const lid = o.lid === false ? 0 : lidAt(f / FPS, who.i), sc = o.scale ?? 1, y = o.y ?? 0;
  const p = person(cam, who, x, y, z, { side: false, mirror: false }, { blink: lid, ...fo }, {}, sc);
  if (o.wide) { // twice as wide a canvas for far-reaching arms and capes
    const d = p.draw, [w, h, k] = p.size!; p.size = [w * 2, h, k]; p.key = "W" + p.key; p.wide = true;
    p.draw = (q) => { q.g.save(); q.g.translate(300, 0); d(q); q.g.restore(); };
  }
  out.places.push(p);
  if ((o.blob ?? 1) > 0) blob(out, x, y, z, sc, o.blob ?? 1);
};
const pushFx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, x: number, y: number, z: number, w: number, h: number, soft = false, rot = 0) =>
  out.fx.push({ key, cw, ch, draw, x, y, z, w, h, soft, rot });
/** an arm that reaches OVER a prop standing in front of its owner: straight stroke + hand in the plane of world point T */
const armOver = (out: Stage, cam: CamInfo, who: Who, x: number, z: number, y: number, T: V3, side: 1 | -1, col: string, drop = 0, from?: V3, fk = 0) => {
  const stout = who.o.build === "stout", kid = who.o.build === "kid", legs = kid ? 0.85 : stout ? 1.2 : 1.25, torso = kid ? 0.72 : stout ? 0.95 : 0.92, tw = kid ? 0.58 : stout ? 0.74 : 0.62;
  let nx = cam.pos.x - x, nz = cam.pos.z - z; let nl = Math.hypot(nx, nz) || 1; nx /= nl; nz /= nl;
  const sx = side * 0.85 * ((tw / 2) * (268 / 249) * HHM) / 1.06, S: V3 = [x + nz * sx, y + (legs + torso - 0.12 - drop) * HHM, z - nx * sx];
  if (from) for (let i = 0; i < 3; i++) S[i] = lerp(S[i], from[i], fk);
  // everything in the plane facing the lens through T (6 cm nearer), so arm and hand meet from any camera height
  const P0 = new THREE.Vector3(...T).addScaledVector(FWD, -0.06), D0 = P0.sub(cam.pos).dot(FWD);
  const on = (P: V3) => { const d = new THREE.Vector3(...P).sub(cam.pos), k = D0 / (d.dot(FWD) || 1e-6); return { p: d.multiplyScalar(k), k }; };
  const A = on(S), B = on(T), a = A.p.clone().add(cam.pos).toArray(), b = B.p.clone().add(cam.pos).toArray(), dl = B.p.clone().sub(A.p), th = 0.0305 * A.k; nx = -FWD.x; nz = -FWD.z;
  const du = dl.dot(cam.right), dv = dl.dot(UPV), len = Math.hypot(du, dv);
  pushFx(out, "arm" + col, 256, 32, (p) => { p.g.fillStyle = col; p.g.fillRect(4, 4, 248, 24); }, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, len * 1.02, th * 1.33, false, Math.atan2(dv, du));
  pushFx(out, "handDot", 128, 128, (p) => p.dot(64, 64, 56, INK), a[0], a[1], a[2], th * 1.143, th * 1.143); // round shoulder end
  pushFx(out, "handDot", 128, 128, (p) => p.dot(64, 64, 56, INK), b[0] + nx * 0.004, b[1] - FWD.y * 0.004, b[2] + nz * 0.004, th * 2.2, th * 2.2);
};
const q30 = (v: number) => Math.round(v * 30) / 30;


const HIDE: ArmCtl = { dx: 0, dy: 0, hide: true };
const HIP: ArmCtl = { dx: 0.02, dy: 0.62, bend: 1.15, tool: "none", front: false };
const REST: ArmCtl = { dx: 0.05, dy: 1.0, bend: 0.1 };
const SHRUG = (k: number, s = 0): ArmCtl => ({ dx: lerp(0.05, 0.44, k), dy: lerp(0.95, 0.12 + 0.03 * Math.sin(s), k), bend: 0.55, tool: k > 0.3 ? "open" : undefined });
const clap = (f: number, s = 0): ArmCtl => ({ dx: -0.12 + 0.09 * Math.sin(f * 1.1 + s), dy: 0.02, bend: 0.9, front: true });
const mixV = (a: V3, b: V3, k: number): V3 => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
/** both arms drawn over the props in front of their owner */
const over = (cam: CamInfo, out: Stage, who: Who, x: number, z: number, T: V3, y = 0) => armOver(out, cam, who, x, z, y, T, ((T[0] - x) * cam.right.x + (T[2] - z) * cam.right.z > 0 ? 1 : -1), INK);


/** mouth height of a grown-up / a child */
const MA = 1.3, MK = 0.955;

// ---------------- 2D effects ----------------
const fxQuestion = (p: Pen) => {
  const pts: [number, number][] = [];
  for (let i = 0; i <= 16; i++) { const a = Math.PI * 1.15 - (i / 16) * Math.PI * 1.45; pts.push([150 + 52 * Math.cos(a), 110 - 50 * Math.sin(a)]); }
  pts.push([150, 172], [150, 190]);
  p.stroke(pts, 38, INK); p.stroke(pts, 21, "#f2c95c"); p.dot(150, 243, 22, INK); p.dot(150, 243, 13, "#f2c95c");
};
const question = (out: Stage, f: number, a: number, b: number, x: number, y: number, z: number, s: number) => {
  if (f < a || f >= b) return; const k = pop(f, a, 8) * (1 - seg(f, b - 5, b)); if (k < 0.05) return;
  pushFx(out, "q", 300, 300, fxQuestion, x, y + 0.02 * s * Math.sin(f * 0.2), z, s * k, s * k, false, 0.12 * Math.sin(f * 0.19));
};
const fxLines = (p: Pen, n: number, col = "#f2c95c") => { for (let i = 0; i < n; i++) { const a = (i / n) * 6.2832; p.stroke([[200 + 112 * Math.cos(a), 200 + 112 * Math.sin(a)], [200 + 176 * Math.cos(a), 200 + 176 * Math.sin(a)]], 17, INK); p.stroke([[200 + 112 * Math.cos(a), 200 + 112 * Math.sin(a)], [200 + 176 * Math.cos(a), 200 + 176 * Math.sin(a)]], 8, col); } };
const lines = (out: Stage, f: number, a: number, n: number, x: number, y: number, z: number, s: number) => { if (f < a || f >= a + n) return; const u = (f - a) / n, k = s * (0.7 + 0.5 * u); pushFx(out, `ln${u < 0.7 ? 9 : 8}`, 400, 400, (p) => fxLines(p, u < 0.7 ? 9 : 8), x, y, z, k, k, false, 0.2); };

const puff = (out: Stage, f: number, a: number, x: number, y: number, z: number, s: number, n = 14) => { const t = (f - a) / n; if (t >= 0 && t < 1) pushFx(out, `puff${q30(t)}`, 300, 300, (p) => fxPuff(p, q30(t)), x, y, z, s * (0.8 + 0.5 * t), s * (0.8 + 0.5 * t), true); };

/** small pen cap lying on its side, open end on the left */
const fxCap = (p: Pen) => { p.poly([[24, 34], [44, 30], [50, 36], [250, 42], [272, 52], [276, 74], [272, 96], [250, 106], [50, 112], [44, 118], [24, 114]], "#2f6fd0", 13); p.stroke([[60, 56], [236, 60]], 8, "#7fb0f5"); p.poly([[96, 14], [226, 14], [226, 34], [96, 34]], "#2458a8", 10); };
/** a passenger made of air: small cloud with a face and legs */
type Mood = "calm" | "shock" | "sad" | "happy";
const fxAir = (p: Pen, m: Mood, lid: number, legs = true, step = 0) => {
  if (legs) for (const s of [-1, 1]) { const u = s * step * 16; p.stroke([[200 + s * 44, 280], [200 + s * 46 + u, 366]], 17); p.stroke([[200 + s * 46 + u, 366], [200 + s * 72 + u, 368]], 17); }
  const pts: [number, number][] = []; for (let i = 0; i < 90; i++) { const a = (i / 90) * 6.2832, r = 1 + 0.13 * Math.abs(Math.sin(a * 3.5)); pts.push([200 + 138 * r * Math.cos(a), 180 + 104 * r * Math.sin(a)]); }
  p.poly(pts, "#eaf7ff", 17); p.g.save(); p.g.globalAlpha = 0.55; p.ell(200, 246, 92, 22, "#bfe0f5", 0); p.g.restore();
  for (const s of [-1, 1]) { const x = 200 + s * 46; if (lid > 0.6) p.stroke([[x - 18, 160], [x + 18, 160]], 11); else if (m === "happy") p.arc(x, 168, 20, 16, 200, 340, 11); else { p.ell(x, 160, m === "shock" ? 25 : 13, m === "shock" ? 28 : 18, m === "shock" ? "#fff" : INK, m === "shock" ? 9 : 0); if (m === "shock") p.dot(x, 162, 9); } }
  if (m === "shock") p.ell(200, 222, 17, 21, "#7a3048", 8); else if (m === "sad") p.arc(200, 232, 24, 15, 200, 340, 11); else p.arc(200, 200, m === "happy" ? 32 : 20, m === "happy" ? 24 : 12, 15, 165, 11);
};
const air = (out: Stage, f: number, i: number, x: number, y: number, z: number, s: number, m: Mood, o: { sx?: number; legs?: boolean; rot?: number; step?: number } = {}) => { const l = lidAt(f / FPS, 60 + i), st = q30(o.step ?? 0); pushFx(out, `air${m}${l > 0.6}${o.legs ?? true}${st}`, 400, 400, (p) => fxAir(p, m, l, o.legs ?? true, st), x, y + 0.42 * s, z, s * (o.sx ?? 1), s, false, o.rot ?? 0); };
/** sales chart: k = how much of the line is drawn, the end crashes */
const fxChart = (p: Pen, k: number) => {
  p.g.fillStyle = "#fdfbf4"; p.g.fillRect(10, 10, 560, 430); for (let i = 1; i < 5; i++) p.stroke([[60, 60 + i * 72], [540, 60 + i * 72]], 4, "#d9d2c6"); p.stroke([[60, 50], [60, 400], [545, 400]], 12);
  const L: [number, number][] = [[70, 330], [140, 280], [200, 300], [270, 210], [340, 220], [410, 110], [440, 110], [500, 384]], n = k * (L.length - 1), pts = L.slice(0, Math.floor(n) + 1); if (n < L.length - 1) { const a = L[Math.floor(n)], b = L[Math.floor(n) + 1], u = n - Math.floor(n); pts.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u)]); }
  if (pts.length > 1) { p.stroke(pts, 26); p.stroke(pts, 14, k > 0.88 ? "#e2404a" : "#2fae7a"); const e = pts[pts.length - 1]; p.ell(e[0], e[1], 17, 17, k > 0.88 ? "#e2404a" : "#2fae7a", 9); }
};
const fxNo = (p: Pen) => { for (const s of [-1, 1]) { p.stroke([[150 - s * 86, 64], [150 + s * 86, 236]], 58); } for (const s of [-1, 1]) p.stroke([[150 - s * 86, 64], [150 + s * 86, 236]], 34, "#e2404a"); };
/** pen cap between somebody's teeth, chewing */
const chew = (out: Stage, cam: CamInfo, f: number, i: number, x: number, z: number, y: number, k = 1, w = 0.24) => { if (k < 0.05) return; const a = 0.16 + 0.2 * Math.sin(f * 0.62 + i * 2.1), n = 0.16; pushFx(out, "capM", 300, 130, fxCap, x + cam.right.x * (w * 0.42 * k) + (cam.pos.x - x) * n * 0.1, y + 0.008 * Math.sin(f * 1.24 + i) + 0.04 * a * k, z + 0.12, w * k, w * 0.433 * (0.6 + 0.4 * k), false, a); };

// ---------------- 1, 5: the classroom ----------------
const klass = (f: number, cam: CamInfo, out: Stage) => {
  const x = 0.36, z = -0.3, first = f < 600, capHand: V3 = [PEN[0] + 0.17, TOP[1] - 0.16, PEN[2] + 0.1], topHand: V3 = [TOP[0] + 0.13, TOP[1] + 0.12, TOP[2]], me: V3 = [x + 0.02, 0.72, z + 0.2];
  let expr: Expr = "smile_closed", T: V3 = capHand, tilt = 3 * Math.sin(f * 0.1) * (1 - seg(f, TOTAL - 24, TOTAL - 2)), look = -1, bite = 0;
  if (first) {
    expr = f < C.hole + 10 ? "smile_closed" : f < C.ink - 2 ? "neutral" : f < C.breathe ? "shock" : f < C.wrong - 1 ? "grin" : f < C.us - 2 ? "stern" : f < C.us + 16 ? "shock" : "nervous";
    T = f < C.real ? mixV(capHand, topHand, seg(f, C.hole - 12, C.hole - 2) * (1 - seg(f, C.guess, C.guess + 12))) : mixV(capHand, me, seg(f, C.us - 12, C.us - 3)); look = f < C.real ? -1 : 0; bite = pop(f, C.us - 2, 6); if (f > C.real) tilt = 4;
    question(out, f, C.hole - 2, C.ink - 6, x + 0.02, 1.72, z, 0.3);
    lines(out, f, C.ink - 3, 8, TOP[0], TOP[1] + 0.15, 0.3, 0.7); for (let i = 0; i < 4; i++) puff(out, f, C.breathe - 6 + i * 9, TOP[0] + (i % 2 ? 0.28 : -0.24), TOP[1] + 0.3 + 0.012 * (f - C.breathe), TOP[2] + 0.1, 0.24, 14);
    if (f >= C.wrong - 1 && f < C.real + 4) { const k = pop(f, C.wrong - 1, 6) * (1 - seg(f, C.real - 4, C.real + 4)); if (k > 0.05) pushFx(out, "no", 300, 300, fxNo, TOP[0], TOP[1] + 0.02, TOP[2] + 0.3, 0.42 * k, 0.42 * k, false, 0.1 * Math.sin((f - C.wrong) * 0.8) * Math.exp(-(f - C.wrong) / 8)); }
  } else {
    expr = f < C.look ? "neutral" : f < C.tiny ? "smile_closed" : f < C.one ? "grin" : f < C.other ? "smile" : "smile_closed";
    T = mixV(mixV([0.1, DESK + 0.12, 0.42], [SIDE[0] + 0.14, SIDE[1] - 0.02, SIDE[2] + 0.08], seg(f, C.look - 2, C.side)), capHand, seg(f, C.other - 6, C.other + 8)); if (f > C.tiny - 6 && f < C.other - 6) T = mixV([SIDE[0] + 0.14, SIDE[1] - 0.02, SIDE[2] + 0.08], [0.2, DESK + 0.09, 0.12], seg(f, C.tiny - 6, C.tiny + 2));
    if (f >= C.other - 6) T = mixV([0.2, DESK + 0.09, 0.12], capHand, seg(f, C.other - 6, C.other + 8));
    question(out, f, C.ink2, C.look + 6, x + 0.02, 1.72, z, 0.3); lines(out, f, C.many - 2, 9, SIDE[0], SIDE[1], SIDE[2] + 0.08, 0.34); lines(out, f, C.other + 2, 9, TOP[0], TOP[1], TOP[2] + 0.2, 0.75);
    if (f >= C.tiny) puff(out, f, C.tiny, SIDE[0], SIDE[1], SIDE[2] + 0.12, 0.3, 9);
  }
  front(cam, out, wGirl, x, z, { mode: "stand", expr, look, facing: 0, headTilt: tilt, armL: HIDE, armR: first && f > C.us - 4 ? SHRUG(seg(f, C.us - 4, C.us + 4), f * 0.3) : REST }, f);
  if (bite > 0.05) chew(out, cam, f, 0, x, z, MK, bite); armOver(out, cam, wGirl, x, z, 0, T, -1, INK);
  if (first && f > C.real) PUPILS.forEach((px, i) => { front(cam, out, wP[i], px, PZ, { mode: "stand", expr: ["whistle", "smile_closed", "neutral"][i] as Expr, look: 0, headTilt: 5 * Math.sin(f * 0.16 + i * 2), armL: REST, armR: REST }, f, { scale: 0.86 }); chew(out, cam, f, i + 1, px, PZ, MA * 0.86, 1, 0.24); });
};

// ---------------- 2: the office ----------------
const office = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.office, gasp = f >= C.breathes, sz = -0.72, bx = X + 1.98, bz = -0.95;
  SEATS.forEach((s, i) => {
    const x = X + s, v = i === 2, k = v ? 1 - seg(f, C.breathes + 2, C.moment - 2) : 1;
    front(cam, out, wO[i], x, sz, { mode: "stand", expr: v ? (f < C.breathes ? "neutral" : f < C.moment - 2 ? "whistle" : f < C.goes - 4 ? "nervous" : "shock") : gasp ? "shock" : i ? "stern" : "smile_closed", look: f < C.once ? 0 : v && f > C.moment - 4 ? 0 : 1, facing: 0, headTilt: 4 * Math.sin(f * 0.14 + i * 2), armL: i === 1 ? HIP : REST, armR: v && f > C.moment - 2 ? SHRUG(seg(f, C.moment - 2, C.moment + 5), f * 0.3) : REST }, f);
    chew(out, cam, f, i, x, sz, MA - (i === 1 ? 0.0 : 0), k, 0.25);
  });
  if (f > C.once - 40) {
    const q = q30(0.72 * seg(f, C.once - 30, C.somebody - 6) + 0.28 * seg(f, C.somebody, C.breathes + 2)); pushFx(out, `chart${q}`, 580, 450, (p) => fxChart(p, q), CHART[0], CHART[1], CHART[2] + 0.12, 1.06, 0.82);
    front(cam, out, wBoss, bx, bz, { mode: "stand", expr: gasp ? "shock" : "smile", look: gasp ? 1 : 0, facing: gasp ? 1 : 0, headTilt: gasp ? 6 : 0, armL: gasp ? { dx: 0.2, dy: -0.4, bend: 0.6, tool: "open" } : HIP, armR: HIDE }, f);
    armOver(out, cam, wBoss, bx, bz, 0, [CHART[0] - 0.5, CHART[1] + 0.12 + 0.02 * Math.sin(f * 0.3), CHART[2] + 0.2], 1, INK); lines(out, f, C.breathes, 9, CHART[0] + 0.35, CHART[1] - 0.25, CHART[2] + 0.25, 0.6);
  }
};

// ---------------- 3: the two gates ----------------
const gate = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.gate, Q: [number, number][] = [[AIR[0] - 0.1, 0.35], [X + 2.0, 0.55], [X + 2.65, 0.3], [X + 2.9, 1.05], [X + 3.5, 0.6], [X + 3.9, 1.2], [X + 4.4, 0.7], [X + 5.0, 1.1]], h = capFly(PLUG + 40).p[2];
  // two lucky ones still get in
  for (const [i, a] of [[8, PLUG - 40], [9, PLUG - 24]]) { const u = clamp01((f - a) / 18); if (u < 1) { const k = clamp01(u * 1.6), s = 0.62 * (1 - 0.4 * clamp01((u - 0.6) / 0.4)); air(out, f, i, lerp(AIR[0] - 0.4 + (i - 8) * 0.55, AIR[0], k), lerp(0, AIR[1] - 0.45, k) + 0.25 * Math.sin(Math.PI * k), lerp(-0.4, AIR[2] - 0.05 - 1.6 * clamp01((u - 0.6) / 0.4), k), s, "happy", { step: Math.sin(f * 0.8) }); } }
  // the queue
  for (let i = 0; i < 8; i++) {
    const t = slip(i), n = Array.from({ length: i }, (_, j) => seg(f, slip(j) + 2, slip(j) + 12)).reduce((p, q) => p + q, 0), at = Math.max(0, i - n), a = Q[Math.min(7, Math.floor(at))], b = Q[Math.min(7, Math.ceil(at))], k = at - Math.floor(at); let x = lerp(a[0], b[0], k), z = lerp(a[1], b[1], k), hop = 0.16 * Math.sin(Math.PI * k);
    const scare = f >= PLUG - 14 && f < PLUG + 30, m: Mood = f < PLUG - 14 ? "calm" : scare ? "shock" : f < C.hole3 ? "sad" : "happy";
    if (i < 2) { const d = seg(f, PLUG - 22, PLUG - 12) * (1 - seg(f, PLUG + 14, PLUG + 26)); x += 0.3 * d; z += 0.35 * d; hop += 0.35 * Math.sin(Math.PI * clamp01((f - PLUG + 22) / 10)); } if (f >= PLUG && f < PLUG + 9) hop += 0.18 * Math.sin((Math.PI * (f - PLUG)) / 9); if (f >= C.hole3 && f < t) hop += 0.1 * Math.abs(Math.sin((f - C.hole3) * 0.3 + i));
    if (f < t) { air(out, f, i, x, hop, z, 0.72, m, { step: k > 0.02 ? Math.sin(f * 0.9) : 0, rot: 0.04 * Math.sin(f * 0.15 + i) }); continue; }
    const u = (f - t) / 12; if (u >= 1.35) continue; const j = clamp01(u), e = j * j * (3 - 2 * j), sq = clamp01((u - 0.55) / 0.45); // up to the hole, thin, through
    const s = 0.72 * lerp(1, 0.42, e); air(out, f, i, lerp(Q[0][0], AIR[0], e), lerp(0, AIR[1] - 0.42 * s, e) + 0.12 * Math.sin(Math.PI * j), lerp(Q[0][1], h + 0.06, e), s * (1 - 0.75 * clamp01((u - 1) / 0.35)), "happy", { legs: false, sx: 1 - 0.35 * sq });
    lines(out, f, t + 11, 6, AIR[0], AIR[1], h + 0.12, 0.62);
  }
  puff(out, f, PLUG, AIR[0] - 0.7, AIR[1] - 0.5, h + 0.2, 0.9, 14); puff(out, f, PLUG, AIR[0] + 0.7, AIR[1] - 0.4, h + 0.2, 0.9, 14); lines(out, f, PLUG, 9, AIR[0], AIR[1], h + 0.3, 2.3); lines(out, f, C.hole3 - 1, 9, AIR[0], AIR[1], h + 0.2, 1.0);
};

// ---------------- 4: the lab and the doctor ----------------
const lab = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.lab, z = -1.0, ax = X - 1.55, bx = X + 1.93, done = f >= C.minute + 4;
  if (f < C.doctor + 10) {
    front(cam, out, wL[0], ax, z, { mode: "stand", expr: f < C.standard + 8 ? "stern" : done ? "grin" : "neutral", look: f < C.much ? -1 : 1, headTilt: 4 * Math.sin(f * 0.13), armL: HIDE, armR: f > C.much ? { dx: 0.3, dy: -0.15 + 0.05 * Math.sin(f * 0.4), bend: 0.3 } : HIP }, f); armOver(out, cam, wL[0], ax, z, 0, [X - 1.98, BENCH + 0.47, 0.02], -1, INK);
    front(cam, out, wL[1], bx, z, { mode: "stand", expr: done ? "grin" : "smile_closed", look: -1, headTilt: 3 * Math.sin(f * 0.11 + 1), armL: done ? clap(f) : HIP, armR: done ? clap(f) : REST }, f);
    BOTX.forEach((x, i) => { const t = fillAt(i); if (f >= t) { const k = pop(f, t, 7); air(out, f, 20 + i, x, BENCH + 0.07 + 0.012 * Math.sin(f * 0.2 + i), 0.12, 0.27 * k, "happy", { legs: false }); } lines(out, f, t, 6, x, BENCH + 0.25, 0.2, 0.5); });
  }
  if (f > C.minute) {
    const dx = DOC - 0.62, vx = DOC + 0.8, got = f >= C.doctor - 2, T: V3 = got ? mixV([DOC + 0.12, 0.92, 0.02], [DOC + 0.04, 1.5, -0.3], seg(f, C.doctor - 2, C.doctor + 7)) : [DOC + 0.0, 0.84, 0.0];
    front(cam, out, wDoc, dx, -0.7, { mode: "stand", expr: got ? "grin" : "smile_closed", look: 1, facing: got ? 0 : 1, headTilt: 3 * Math.sin(f * 0.12), armL: HIP, armR: HIDE }, f);
    front(cam, out, wO[2], vx, -0.7, { mode: "stand", expr: got ? "relief" : "nervous", look: -1, headTilt: got ? 0 : -5, armL: got ? REST : HIP, armR: got ? { dx: 0.28, dy: -0.35 + 0.05 * Math.sin(f * 0.5), bend: 0.5, tool: "open" } : HIP }, f);
    pushFx(out, "capM", 300, 130, fxCap, T[0] + 0.02, T[1] + 0.05, T[2] + 0.02, 0.3, 0.13, false, got ? 1.2 * seg(f, C.doctor - 2, C.doctor + 7) : 0); armOver(out, cam, wDoc, dx, -0.7, 0, T, 1, INK); lines(out, f, C.doctor + 6, 9, DOC + 0.06, 1.56, -0.2, 0.75);
  }
};

export const stage = (id: number, f: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  LNAME = SHOTS[id - 1].light; PXM = 960 / Math.tan((camAt(id, f).fov * Math.PI) / 360);
  findSun(cam, SUN); { const c = camAt(id, f); FWD.set(c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]).normalize(); UPV.crossVectors(cam.right, FWD).normalize(); } void TAB; void FOOD;
  if (id === 2) office(f, cam, out); else if (id === 3) gate(f, cam, out); else if (id === 4) lab(f, cam, out); else klass(f, cam, out);
  return out;
};
