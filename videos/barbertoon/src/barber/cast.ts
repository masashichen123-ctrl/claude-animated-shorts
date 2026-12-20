// Our barber-pole cast as lit flat sprites in the 3D world (machinery from the bridge short: canvas pool, lit cards,
// contact blobs, blinks) + the staging of every shot: the medieval barber, his patient, the 1745 surgeon, the
// American barber and the customer, and the 2D effects (question mark, hair, tooth, drops, wind, puffs).
import * as THREE from "three";
import { Pen, bodyFront, bodySide, fxBurst, fxPuff, fxStars, fxShadow, fxContact, Outfit, Expr, FrontOpts, SideOpts, ArmCtl, INK, SKIN } from "./toon";
import { FPS, SHOTS, V3, K, SET_X, CHAIR, STAFF, MPOLE, GPOLE, UPOLE, smooth, clamp01 } from "./story";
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
  scale?: number; mirror?: boolean; yaw?: number; geo?: "body" | "swing"; roll?: number; size?: [number, number, number];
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
let LNAME: "day" | "golden" | "interior" = "day";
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
/** one character drawing in the 600 x 1000 design space, sized by distance, lit from the scene's sun */
const person = (cam: CamInfo, who: Who, x: number, y: number, z: number, view: { side: boolean; mirror: boolean }, fo: FrontOpts, so: SideOpts, scale = 1): Place & { tierKey: string } => {
  const d = cam.pos.distanceTo(tmp.set(x, y + 1.2, z)) / scale;
  const [w, h, k] = tier(d);
  const mirror = view.side && view.mirror, light = light2D(cam, mirror), seed = seedOf(who.i);
  const f2: FrontOpts = { ...fo, light, seed }, s2: SideOpts = { ...so, light, seed };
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
const CONTACT: Record<"day" | "golden" | "interior", [number, number, number]> = { day: [0.2, 0.21, 0.33], golden: [0.24, 0.2, 0.33], interior: [0.22, 0.18, 0.26] };
const TAIL: [number, number, number] = [0.42, 0.44, 0.62];
const toSrgb = (v: number) => { const c = clamp01(v); return c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055; };
const hexOf = (c: [number, number, number], k: number) => "#" + c.map((v) => Math.round(255 * toSrgb(1 - (1 - v) * k)).toString(16).padStart(2, "0")).join("");
const blob = (out: Stage, x: number, y: number, z: number, sc = 1, k = 1) => {
  const hl = Math.hypot(SUN.x, SUN.z) || 1, ox = -SUN.x / hl, oz = -SUN.z / hl, rot = Math.atan2(-ox, -oz);
  if (LNAME !== "golden") {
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

// ---------------- crowd by shot ----------------

// ---------------- our cast ----------------
const BARBER: Outfit = { jacket: "#f3ecdc", pants: "#6b4a33", boots: "#4a3426", hat: "cap", cap: "#c8323a", moustache: "#4a3020", build: "stout" };
const PATIENT: Outfit = { jacket: "#4f8a5a", pants: "#7a6a4a", boots: "#5a3b2a", hat: "hair", hair: "#6b4428", skin: "#f5c9a0" };
const SURGEON: Outfit = { jacket: "#2c2f3a", pants: "#2c2f3a", boots: INK, hat: "tophat", buttons: "#e8c45a", skin: "#ecd0b6" };
const AMBARBER: Outfit = { jacket: "#f6f6f2", pants: "#3b3f52", boots: "#2a2a30", hat: "hair", hair: "#3a2a20", moustache: "#3a2a20", build: "stout", skin: "#f5c9a0" };
const CUSTOMER: Outfit = { jacket: "#3f6fb5", pants: "#3b3f52", boots: "#f4f1ea", hat: "cap", cap: "#2f4f8a", skin: SKIN };
const MEDFOLK: Outfit[] = [
  { jacket: "#8c3b4a", pants: "#5a4a3a", boots: "#4a3426", hat: "hair", hair: "#3a2a20", skin: "#ecd0b6" },
  { jacket: "#b5653f", pants: "#4a5a3a", boots: "#4a3426", hat: "bonnet", dress: "#5a8fc2", skin: SKIN },
  { jacket: "#2f5f6a", pants: "#5a4a3a", boots: "#4a3426", hat: "hair", hair: "#a0622e", skin: "#c99067" },
];
const W_BARBER: Who = { i: 1, o: BARBER, okey: "barber" }, W_PAT: Who = { i: 2, o: PATIENT, okey: "patient" };
const W_SURG: Who = { i: 3, o: SURGEON, okey: "surgeon" }, W_AM: Who = { i: 4, o: AMBARBER, okey: "ambarber" };
const W_CUST: Who = { i: 5, o: CUSTOMER, okey: "customer" };
const W_FOLK = MEDFOLK.map((o, k) => ({ i: 6 + k, o, okey: "folk" + k }) as Who);

/** metres per head-height on a card (head blob a = 118 units -> HH ~ 222 units) */
const HHM = 222 * 0.00216;
/** shoulder height above the soles (metres) and its x offset for each pose */
const SHOULDER = { stand: 2.38 * HHM, standStout: 2.43 * HHM, chair: 1.96 * HHM };
/** arm control that puts the hand of a card standing at (cx, cy = soles) on a world point (screen plane, side +1 = right) */
const reach = (cx: number, cy: number, tx: number, ty: number, side: 1 | -1, sh: number, extra: Partial<ArmCtl> = {}): ArmCtl => {
  const sx = cx + side * 0.18;
  return { dx: (side * (tx - sx)) / HHM, dy: (cy + sh - ty) / HHM, ...extra };
};
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const seg = (f: number, a: number, b: number) => smooth((f - a) / Math.max(1, b - a));

/** a character standing / sitting at (x, z) seen from the front, plus a contact blob */
const front = (cam: CamInfo, out: Stage, who: Who, x: number, z: number, fo: FrontOpts, f: number, scale = 1, blobK = 1, y = 0) => {
  const lid = lidAt(f / FPS, who.i);
  out.places.push(person(cam, who, x, y, z, { side: false, mirror: false }, { blink: lid, ...fo }, {}, scale));
  if (blobK > 0) blob(out, x, y, z, scale, blobK);
};
/** a character walking from a to b between frames f0 and f1 (side view when the camera sees the walk from the side) */
const walk = (cam: CamInfo, out: Stage, who: Who, a: [number, number], b: [number, number], f0: number, f1: number, f: number, fo: FrontOpts = {}) => {
  const u = clamp01((f - f0) / (f1 - f0)), e = u < 0.08 ? (u / 0.08) ** 2 * 0.04 : u > 0.92 ? 1 - ((1 - u) / 0.08) ** 2 * 0.04 : u; // ease the first / last steps
  const k = f <= f0 ? 0 : f >= f1 ? 1 : e;
  const x = lerp(a[0], b[0], k), z = lerp(a[1], b[1], k), dx = b[0] - a[0], dz = b[1] - a[1], L = Math.hypot(dx, dz);
  const moving = f > f0 && f < f1;
  const v = viewOf(cam, x, z, dx / L, dz / L), dist = L * k;
  const lid = lidAt(f / FPS, who.i);
  if (moving && v.side) {
    out.places.push(person(cam, who, x, 0, z, v, {}, { mode: "march", phase: dist / 1.3, stomp: 0.12, stride: 0.6 * v.fs, blink: lid, expr: fo.expr ?? "neutral" }));
  } else {
    out.places.push(person(cam, who, x, 0, z, { side: false, mirror: false }, { mode: moving ? "stroll" : "stand", phase: dist / 1.3, blink: lid, ...fo }, {}));
  }
  blob(out, x, 0, z);
};

// ---------------- 2D effects ----------------
const fxQuestion = (p: Pen, t: number) => {
  const s = 0.6 + 0.4 * Math.min(1, t * 3) + 0.1 * Math.sin(t * 12) * Math.max(0, 1 - t * 2);
  p.rot = [0.12 * Math.sin(t * 6), 150, 150, 0, 0];
  const pts: [number, number][] = [];
  for (let i = 0; i <= 16; i++) { const a = Math.PI * 1.15 - (i / 16) * Math.PI * 1.45; pts.push([150 + 52 * s * Math.cos(a), 110 - 52 * s * Math.sin(a) * 0.95]); }
  pts.push([150, 110 + 52 * s], [150, 170 + 20 * s]);
  p.stroke(pts, 34 * s, INK); p.stroke(pts, 20 * s, "#ffd84a");
  p.dot(150, 235 + 18 * s, 21 * s, INK); p.dot(150, 235 + 18 * s, 13 * s, "#ffd84a");
  p.rot = null;
};
const fxHair = (p: Pen, t: number) => {
  for (let i = 0; i < 7; i++) {
    const x = 60 + ((i * 53) % 180), y = 30 + t * (120 + 40 * (i % 3)) + (i % 2) * 20;
    const a = i * 1.3 + t * 3;
    p.stroke([[x - 9 * Math.cos(a), y - 9 * Math.sin(a)], [x + 9 * Math.cos(a), y + 9 * Math.sin(a)]], 5, "#6b4428");
  }
};
const fxTooth = (p: Pen, t: number) => {
  fxBurst(p, Math.min(1, t * 1.6), "#fff3b0", 10, 70, 170);
  const y = 250 - 200 * t + 260 * t * t, x = 250 - 110 * t, r = -t * 9;
  p.rot = [r, x, y, 0, 0];
  p.poly([[x - 26, y - 22], [x + 26, y - 22], [x + 22, y + 8], [x + 12, y + 34], [x + 2, y + 10], [x - 8, y + 34], [x - 20, y + 8]], "#fbf6ea", 7);
  p.rot = null;
};
const fxDrops = (p: Pen, t: number) => {
  for (let i = 0; i < 3; i++) {
    const u = (t * 1.8 + i / 3) % 1, y = 20 + u * 190, x = 75 + (i - 1) * 10;
    p.poly([[x, y - 18], [x + 9, y + 2], [x, y + 11], [x - 9, y + 2]], "#c8323a", 4);
  }
};
const fxWind = (p: Pen, t: number) => {
  for (let i = 0; i < 5; i++) {
    const y = 40 + i * 52, x0 = -200 + ((t * 900 + i * 170) % 900), len = 160 + 40 * (i % 2);
    const pts: [number, number][] = [];
    for (let k = 0; k <= 10; k++) { const x = x0 + (k / 10) * len; pts.push([x, y + 10 * Math.sin(x / 40 + i)]); }
    const end = pts[pts.length - 1];
    for (let k = 0; k <= 8; k++) { const a = -Math.PI / 2 + (k / 8) * Math.PI * 1.5; pts.push([end[0] + 18 * Math.cos(a), end[1] + 18 + 18 * Math.sin(a)]); }
    p.stroke(pts, 9, "rgba(255,255,255,0.85)");
  }
};
const fxSqueeze = (p: Pen, t: number) => {
  const j = 5 * Math.sin(t * 50);
  for (const a of [-50, -10, 30]) {
    const b = (a * Math.PI) / 180 - Math.PI / 2;
    p.stroke([[150 + Math.cos(b) * (60 + j), 150 + Math.sin(b) * (60 + j)], [150 + Math.cos(b) * (110 + j), 150 + Math.sin(b) * (110 + j)]], 11, INK);
  }
};
const q30 = (v: number) => Math.round(v * 30) / 30;
const pushFx = (out: Stage, key: string, cw: number, ch: number, draw: (p: Pen) => void, x: number, y: number, z: number, w: number, h: number, soft = false) =>
  out.fx.push({ key, cw, ch, draw, x, y, z, w, h, soft });

// ---------------- shots ----------------
/** hook + America: the customer under the pole */
const custA = (f: number, cam: CamInfo, out: Stage) => {
  const x = SET_X.us + 0.25, z = -2.7;
  const puzzled = f >= 44;
  front(cam, out, W_CUST, x, z, { mode: "stand", expr: puzzled ? "nervous" : "neutral", headTilt: puzzled ? -6 : -3, look: 1,
    armR: puzzled ? { dx: 0.15, dy: -0.55, bend: 0.6, tool: "open" } : undefined }, f);
  if (f >= 44) { const t = (f - 44) / 30; pushFx(out, `q${q30(Math.min(t, 1.2))}`, 300, 300, (p) => fxQuestion(p, Math.min(t, 1.2)), x + 0.05, 2.25, z + 0.05, 0.55, 0.55); }
};

const shop = (id: number, f: number, cam: CamInfo, out: Stage) => {
  const pz = CHAIR[2] + 0.27, px = CHAIR[0];
  const bx = -0.72, bz = -0.16;
  // ---- patient ----
  let pexpr: Expr = "neutral", sweat = 0, veins = 0;
  let armR: ArmCtl | undefined, armL: ArmCtl | undefined;
  if (id === 2) {
    pexpr = f < K.cut - 4 ? "neutral" : f < K.pulled - 3 ? "nervous" : f < K.teeth - 1 ? "pained" : f < K.did - 3 ? "shock" : "pained";
    sweat = f > K.pulled - 3 ? 1 : 0;
    if (f >= K.did - 6) armL = { dx: 0.72, dy: 0.62, bend: 0.2, tool: "open" }; // arm out over the bowl
  } else {
    pexpr = f < K.squeezed - 2 ? "nervous" : f < K.bulge - 2 ? "pained" : "shock";
    sweat = 1;
    const squeeze = f >= K.squeezed - 2 ? 0.5 + 0.5 * Math.sin((f - K.squeezed) * 0.9) : 0;
    armR = reach(px, 0, STAFF[0] - 0.035, 1.0, 1, SHOULDER.chair, { tool: "fist", k: squeeze, bend: 0.3, front: true });
    veins = seg(f, K.bulge - 4, K.bulge + 2) * (1 + 0.15 * Math.sin((f - K.bulge) * 0.7));
  }
  front(cam, out, W_PAT, px, pz, { mode: "chair", expr: pexpr, sweat, veins, armR, armL }, f, 1, 0.6);
  // ---- barber ----
  if (id === 2) {
    if (f < 130) { walk(cam, out, W_BARBER, [-2.7, -1.05], [bx, bz], 86, 128, f, { expr: "smile" }); return; }
    let bR: ArmCtl = { dx: 0.28, dy: 0.72, bend: 0.4, tool: "scissors", k: 1 }, bexpr: Expr = "smile";
    const headY = 1.47, mouthY = 1.17;
    if (f >= K.cut - 16 && f < K.pulled - 4) { // haircut: snip snip over the crown
      const k = 0.5 + 0.5 * Math.sin((f - K.cut) * 1.3), up = seg(f, K.cut - 16, K.cut - 6);
      bR = reach(bx, 0, lerp(bx + 0.4, px - 0.1, up), lerp(1.0, headY + 0.24 + 0.03 * Math.sin(f * 0.4), up), 1, SHOULDER.standStout, { tool: "scissors", k: up > 0.9 ? k : 1, bend: 0.5 });
      bexpr = "grin";
      if (f >= K.cut - 4) { const t = ((f - K.cut + 4) % 22) / 22; pushFx(out, `hair${q30(t)}`, 300, 300, (p) => fxHair(p, t), px - 0.08, 1.6, pz + 0.06, 0.45, 0.45); }
    } else if (f >= K.pulled - 4 && f < K.did - 6) { // teeth: pliers to the mouth, pull on "teeth"
      const pull = seg(f, K.teeth - 3, K.teeth + 3), up = seg(f, K.pulled - 4, K.pulled + 2);
      bR = reach(bx, 0, lerp(bx + 0.4, lerp(px - 0.04, px - 0.3, pull), up), lerp(1.0, lerp(mouthY, mouthY + 0.12, pull), up), 1, SHOULDER.standStout, { tool: "pliers", k: pull, bend: 0.45 });
      bexpr = pull > 0.5 ? "laugh" : "stern";
      if (f >= K.teeth - 1 && f < K.teeth + 24) { const t = (f - K.teeth + 1) / 24; pushFx(out, `tooth${q30(t)}`, 500, 500, (p) => fxTooth(p, t), px - 0.3, mouthY + 0.12, pz + 0.1, 0.5, 0.5); }
    } else if (f >= K.did - 6) { // bloodletting: bowl under the outstretched arm
      bR = reach(bx, 0, px - 0.5, 0.72, 1, SHOULDER.standStout, { tool: "bowl", k: seg(f, K.blood, K.blood + 25), bend: 0.3 });
      bexpr = "smile_closed";
      if (f >= K.blood) { const t = ((f - K.blood) % 30) / 30; pushFx(out, `drops${q30(t)}`, 150, 240, (p) => fxDrops(p, t), px - 0.47, 0.82, pz + 0.1, 0.12, 0.2); }
    }
    front(cam, out, W_BARBER, bx, bz, { mode: "stand", expr: bexpr, armR: bR, facing: 1 }, f);
  } else {
    front(cam, out, W_BARBER, bx, bz, { mode: "stand", expr: "smile", armR: { dx: 0.3, dy: 0.7, tool: "bowl", k: 0.4 }, facing: 1 }, f);
    if (f >= K.squeezed - 2 && f < K.bulge + 20) { const t = ((f - K.squeezed) % 24) / 24; pushFx(out, `sq${q30(t)}`, 300, 300, (p) => fxSqueeze(p, t), STAFF[0] - 0.02, 1.12, STAFF[2] + 0.12, 0.22, 0.22); }
  }
};

/** medieval street: the barber hangs the bandages, the wind twists them, folk come to the sign */
const medieval = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.med, door: [number, number] = [X - 0.6, -3.55], spot: [number, number] = [MPOLE[0] - 0.5, MPOLE[2] + 0.3];
  if (f < 462) walk(cam, out, W_BARBER, door, spot, 418, 462, f, { expr: "smile", armR: { dx: 0.25, dy: 0.6, tool: "cloth", k: f / 30 } });
  else {
    let armR: ArmCtl | undefined, armL: ArmCtl | undefined, expr: Expr = "smile", wave: number | undefined;
    if (f < K.hung + 10) { const up = seg(f, 462, K.hung - 2); armR = reach(spot[0], 0, lerp(spot[0] + 0.35, MPOLE[0] - 0.06, up), lerp(1.1, 2.35, up), 1, SHOULDER.standStout, { tool: up > 0.95 ? "open" : "cloth", k: f / 30, bend: 0.3 }); }
    else if (f < K.wind - 3) { expr = "smile_closed"; }
    else if (f < 624) { expr = "shock"; armL = { dx: 0.0, dy: -0.75, bend: 0.5, tool: "open" }; } // holds his cap in the gust
    else { expr = f >= K.sign - 2 ? "grin" : "relief"; if (f >= K.sign - 2) wave = Math.sin((f - K.sign) * 0.35); }
    front(cam, out, W_BARBER, spot[0], spot[1], { mode: "stand", expr, armR, armL, wave, facing: 1 }, f);
  }
  // townsfolk: one passes in the wide, two come up to the shop under the new sign
  walk(cam, out, W_FOLK[0], [X - 6.5, -1.6], [X + 7.5, -1.4], 405, 530, f, { expr: "neutral" });
  if (f >= 650) {
    walk(cam, out, W_FOLK[1], [X - 5.2, -1.2], [X - 1.6, -2.7], 660, 700, f, { expr: f > 700 ? "smile_closed" : "neutral" });
    walk(cam, out, W_FOLK[2], [X - 6.4, -1.0], [X - 2.5, -2.4], 668, 708, f, { expr: f > 708 ? "smile" : "neutral" });
  }
  if (f >= K.wind - 4 && f < 624) { const t = ((f - K.wind) % 40) / 40; pushFx(out, `wind${q30(t)}`, 700, 300, (p) => fxWind(p, t), MPOLE[0] - 0.6, 2.0, MPOLE[2] + 0.6, 2.6, 1.1, true); }
  if (f >= K.spinning - 12 && f < K.spinning + 10) { const t = (f - K.spinning + 12) / 22; pushFx(out, `puff${q30(t)}`, 300, 300, (p) => fxPuff(p, t), MPOLE[0], 1.3, MPOLE[2] + 0.25, 1.4, 1.4, true); }
  if (f >= K.sign - 6 && f < K.sign + 16) { const t = (f - K.sign + 6) / 22; pushFx(out, `stars${q30(t)}`, 420, 210, (p) => fxStars(p, t), X - 0.6, 3.25, -3.3, 1.3, 0.65); }
};

/** 1745: barber and surgeon at the pole, they split, the barber hugs the pole */
const georgian = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.geo;
  if (f < 805) {
    walk(cam, out, W_BARBER, [X + 0.15, -2.9], [X - 2.6, -2.2], K.split, K.split + 40, f, { expr: f < K.split ? "smile" : "stern" });
    walk(cam, out, W_SURG, [X + 1.65, -2.9], [X + 4.8, -3.4], K.split + 2, K.split + 46, f, { expr: f < K.split ? "smile_closed" : "stern" });
  } else {
    front(cam, out, W_BARBER, GPOLE[0] - 0.3, GPOLE[2] + 0.22, { mode: "stand", expr: "relief", facing: 1,
      armR: reach(GPOLE[0] - 0.3, 0, GPOLE[0] + 0.06, 1.25, 1, SHOULDER.standStout, { tool: "open", bend: 0.25 }) }, f);
    walk(cam, out, W_SURG, [X + 4.6, -3.6], [X + 7.5, -4.2], 805, 860, f, { expr: "stern" });
  }
};

/** America: the barber at his door, the customer walks up and gets it */
const america = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.us;
  front(cam, out, W_AM, X - 1.05, -3.35, { mode: "stand", expr: "smile_closed", wave: f > 840 && f < 880 ? Math.sin((f - 840) * 0.3) : undefined }, f);
  if (f < 925) return;
  if (f < 980) walk(cam, out, W_CUST, [X + 3.2, -1.8], [X + 0.05, -2.75], 928, 958, f, { expr: "neutral", look: 1, headTilt: -4 });
  else {
    const it = f >= K.its - 2;
    front(cam, out, W_CUST, X + 0.05, -2.75, { mode: "stand", expr: it ? "pained" : "neutral", sweat: it ? 1 : 0, headTilt: it ? 4 : -5, look: 1,
      armR: it ? { dx: 0.05, dy: 0.9, bend: 0.2, tool: "open" } : undefined }, f);
  }
};

export const stage = (id: number, f: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  const s = SHOTS[id - 1];
  LNAME = s.light;
  findSun(cam, SUN);
  if (id === 1) custA(f, cam, out);
  if (id === 2 || id === 3) shop(id, f, cam, out);
  if (id === 4) medieval(f, cam, out);
  if (id === 5) georgian(f, cam, out);
  if (id === 6) america(f, cam, out);
  return out;
};
export { FPS };
