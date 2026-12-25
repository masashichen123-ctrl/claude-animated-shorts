// The piggy bank cast as lit flat sprites in the 3D world (canvas pool, lit cards, contact blobs, blinks) + the staging of every shot.
import * as THREE from "three";
import { INK_U, Pen, bodyFront, bodySide, fxPuff, fxShadow, fxContact, Outfit, Expr, FrontOpts, SideOpts, ArmCtl, INK, SKIN } from "./toon";
import { FPS, SHOTS, V3, SET_X, smooth, clamp01, seg, lerp, pop, camAt, DESK, PIG, BOOK, BS, coinRoom, coverRoom, tipOf, JARS, DROPS, WHEEL, HBOOK, ladderX, drawer, DRAWER, COUNTER, HERO, HS, HIT, coinJava, mallet, CASE, SCROLL } from "./story";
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
const wGirl = W({ jacket: "#ffb52e", hair: "#b8402e", long: true, build: "kid" });
const wV = [W({ jacket: "#e63e4a", hair: "#e8b040", long: true }), W({ jacket: "#3a7de0", hat: "cap", cap: "#7a5340", hair: "#5e3626", moustache: "#5e3626" }), W({ jacket: "#a45ce0", hair: "#43303c", long: true })];
const wPotter = W({ jacket: "#2fae7a", hair: "#8a4a22", moustache: "#8a4a22", build: "stout" });
const wS = [W({ jacket: "#3a62c8", hair: "#c9c2cc", beard: "#efeaf0" }), W({ jacket: "#e8602e", hair: "#43303c", tie: "#f5c22e", moustache: "#43303c" }), W({ jacket: "#22b3a2", hair: "#b8402e", long: true })];
const wJw = W({ jacket: "#f0569c", hair: "#2e2230", long: true }), wJm = W({ jacket: "#f5c22e", hair: "#2e2230", build: "stout" });
const wM = [W({ jacket: "#7ac043", hair: "#5e3626", bow: "#e2404a" }), W({ jacket: "#e63e4a", hair: "#e8b040", long: true }), W({ jacket: "#3f7de0", hair: "#c9c2cc", moustache: "#c9c2cc", tie: "#f5c22e", build: "stout" })];
const OLD: Outfit = { ...base, jacket: "#f5c22e", hat: "hair", hair: "#efeaf0", beard: "#efeaf0", build: "stout" } as Outfit;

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
  nx = cam.pos.x - T[0]; nz = cam.pos.z - T[2]; nl = Math.hypot(nx, nz) || 1; nx /= nl; nz /= nl;
  const ox = T[0] + nx * 0.06, oz = T[2] + nz * 0.06;
  const on = (P: V3): [number, number, number] => { const dx = P[0] - cam.pos.x, dy = P[1] - cam.pos.y, dz = P[2] - cam.pos.z, t = ((ox - cam.pos.x) * nx + (oz - cam.pos.z) * nz) / (dx * nx + dz * nz || -1e-6); return [cam.pos.x + dx * t, cam.pos.y + dy * t, cam.pos.z + dz * t]; };
  const a = on(S), b = on(T), r = Math.hypot(ox - cam.pos.x, oz - cam.pos.z) / (Math.hypot(S[0] - cam.pos.x, S[2] - cam.pos.z) || 1), th = 0.0305 * r;
  const du = (b[0] - a[0]) * nz - (b[2] - a[2]) * nx, dv = b[1] - a[1], len = Math.hypot(du, dv);
  pushFx(out, "arm" + col, 256, 32, (p) => { p.g.fillStyle = col; p.g.fillRect(4, 4, 248, 24); }, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, len * 1.02, th * 1.33, false, Math.atan2(dv, du));
  pushFx(out, "handDot", 128, 128, (p) => p.dot(64, 64, 56, INK), a[0], a[1], a[2], th * 1.143, th * 1.143); // round shoulder end
  pushFx(out, "handDot", 128, 128, (p) => p.dot(64, 64, 56, INK), b[0] + nx * 0.004, b[1], b[2] + nz * 0.004, th * 2.2, th * 2.2);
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

const fxMoth = (p: Pen, k: number) => { for (const s of [-1, 1]) { p.poly([[150, 150], [150 + s * 110 * k, 60], [150 + s * 128 * k, 120], [150 + s * 60 * k, 168]], "#e6d3b0", 11); p.poly([[150, 158], [150 + s * 84 * k, 186], [150 + s * 62 * k, 236], [150 + s * 12, 190]], "#cfb48c", 11); p.stroke([[150 + s * 6, 116], [150 + s * 30, 70]], 7); } p.ell(150, 156, 17, 50, "#9a7a5c", 11); };
/** magnifying glass with a giant eye in it */
const fxLens = (p: Pen, look: number, lid: number) => {
  p.stroke([[262, 262], [372, 372]], 46); p.stroke([[262, 262], [372, 372]], 24, "#b9764a"); p.ell(170, 170, 142, 142, "#cfe6f0", 14); p.ell(170, 170, 122, 122, "#fdfcff", 10);
  if (lid > 0.6) { p.arc(170, 160, 74, 40, 20, 160, 16); } else { p.ell(170 + look * 26, 176, 62, 62, INK, 0); p.dot(150 + look * 26, 152, 17, "#fff"); }
  p.g.strokeStyle = "rgba(255,255,255,0.8)"; p.g.lineWidth = 12; p.g.beginPath(); p.g.arc(170, 170, 104, 3.5, 4.3); p.g.stroke(); p.ell(170, 170, 142, 142, null, 14); p.ell(170, 170, 128, 128, null, 20); p.g.strokeStyle = "#e0a83c"; p.g.lineWidth = 15; p.g.beginPath(); p.g.arc(170, 170, 135, 0, 7); p.g.stroke();
};
const fxThought = (p: Pen, grow: number, sad: boolean, light: number) => { // the most patient man in Java
  const pts: [number, number][] = []; for (let i = 0; i < 72; i++) { const a = (i / 72) * 6.2832, r = 1 + 0.07 * Math.abs(Math.sin(a * 5)); pts.push([600 + 540 * Math.cos(a) * r, 440 + 375 * Math.sin(a) * r]); }
  p.poly(pts, "#e6ecff", 16); p.ell(520, 905, 62, 44, "#e6ecff", 14); p.ell(470, 985, 34, 25, "#e6ecff", 12);
  p.clip(pts, () => { const g = p.g; g.fillStyle = "#f7dfa8"; g.fillRect(0, 690, 1200, 300); p.stroke([[60, 690], [1140, 690]], 8);
    g.save(); g.translate(440 - 300 * 0.62, 735 - 975 * 0.62); g.scale(0.62, 0.62); bodyFront(p, OLD, { mode: "stand", expr: sad ? "neutral" : "smile_closed", light, seed: 5, ink: 13, facing: 1, look: 1, prop: ["hammer", 0] }); g.restore();
    const L = 130 + 260 * grow, x = 440, y = 372; const bd: [number, number][] = [[x - 58, y - 34], [x + 58, y - 34], [x + 34, y + L * 0.4], [x + 20, Math.min(715, y + L)], [x + 130 * grow, Math.min(735, y + L)], [x + 40 * grow, 745], [x - 22, Math.min(735, y + L)], [x - 34, y + L * 0.4]]; p.poly(bd, "#f4eff6", 11); for (const k of [-12, 2, 14]) p.stroke([[x + k, y + 20], [x + k * 0.8, y + L * 0.8]], 5, "#b9aec2"); p.arc(x + 4, y - 22, 20, 9, 200, 340, 8);
    // his pig, whole
    const X = 800, Y = 640; for (const s of [-70, 60]) p.poly([[X + s - 24, Y + 40], [X + s + 24, Y + 40], [X + s + 20, Y + 95], [X + s - 20, Y + 95]], "#c4633f", 10); p.ell(X, Y, 128, 98, "#c4633f", 12); for (const s of [-1, 1]) p.poly([[X + s * 36, Y - 84], [X + s * 88, Y - 128], [X + s * 92, Y - 60]], "#a24c33", 10); p.ell(X, Y + 14, 42, 32, "#d98058", 10); p.dot(X - 14, Y + 14, 7); p.dot(X + 14, Y + 14, 7); p.dot(X - 48, Y - 26, 10); p.dot(X + 48, Y - 26, 10);
  }); p.poly(pts, null, 16);
};
const fxMallet = (p: Pen) => { p.stroke([[40, 100], [350, 100]], 40); p.stroke([[40, 100], [350, 100]], 20, "#c99a6c"); p.poly([[330, 22], [440, 22], [440, 178], [330, 178]], "#a8744c", 14); p.stroke([[350, 46], [420, 46]], 7, "#7a5340"); p.stroke([[350, 154], [420, 154]], 7, "#7a5340"); };
const fxPiece = (p: Pen, c: string) => { p.poly([[20, 30], [80, 18], [84, 74], [24, 82]], c, 9); };
const confetti = (out: Stage, f: number, a: number, X: number) => { if (f < a) return; const C = ["#e2574c", "#f5c22e", "#5b95cf", "#7dbb63", "#f0569c"]; for (let i = 0; i < 30; i++) { const h = Math.sin(i * 91.7) * 0.5 + 0.5, g = Math.sin(i * 47.3) * 0.5 + 0.5, t = (f - a - g * 8) / 30; if (t < 0) continue; const y = 3.7 - 1.7 * t - 0.4 * h + 0.06 * Math.sin(f * 0.4 + i); if (y < 0.05) continue; pushFx(out, "cf" + (i % 5), 100, 100, (p) => fxPiece(p, C[i % 5]), X + (h - 0.5) * 5.2 + 0.1 * Math.sin(f * 0.2 + i), y, 0.6 - g * 1.6, 0.11, 0.11 * (0.35 + 0.65 * Math.abs(Math.sin(f * 0.35 + i))), false, i + f * 0.12); } };
const puff = (out: Stage, f: number, a: number, x: number, y: number, z: number, s: number, n = 14) => { const t = (f - a) / n; if (t >= 0 && t < 1) pushFx(out, `puff${q30(t)}`, 300, 300, (p) => fxPuff(p, q30(t)), x, y, z, s * (0.8 + 0.5 * t), s * (0.8 + 0.5 * t), true); };

// ---------------- 1, 6, 7: the bedroom ----------------
const room = (f: number, cam: CamInfo, out: Stage) => {
  const x = 0.32, z = -0.28, c = coinRoom(f), day0 = f < 500;
  let expr: Expr = "smile_closed", T: V3 | null = null, tilt = 0, armR: ArmCtl = REST, armL: ArmCtl = HIDE;
  const hand: V3 = [c.p[0] + 0.01, c.p[1] + 0.055, c.p[2] + 0.02], desk: V3 = [0.2, DESK + 0.14, 0.44];
  if (day0) {
    const a = coverRoom(f), tip = tipOf(BOOK, BS, a), back = seg(f, 39, 51); expr = f < 34 ? "smile" : f < 46 ? "grin" : f < 74 ? "smile" : f < 82 ? "shock" : "stern"; tilt = f > 80 ? 5 : 3 * Math.sin(f * 0.12);
    const hold: V3 = f < 32 ? hand : [PIG[0] + 0.01, 1.22, PIG[2]]; T = f < 66 ? mixV(hold, tip, back) : mixV(tip, [0.28, DESK + 0.05, 0.3], seg(f, 67, 76));
  } else {
    const sh = seg(f, 1002, 1009) * (1 - seg(f, 1019, 1026)); expr = f < 1024 ? "neutral" : f < 1050 ? "smile_closed" : "smile"; tilt = 7 * sh; armR = sh > 0.02 ? SHRUG(sh, f * 0.3) : REST;
    if (f < 1022) armL = SHRUG(sh, f * 0.3); else T = f < 1027 ? mixV([0.16, DESK + 0.3, 0.3], hand, seg(f, 1022, 1027)) : hand;
  }
  front(cam, out, wGirl, x, z, { mode: "stand", expr, look: f < 60 || !day0 ? -1 : 0, facing: 0, headTilt: tilt, armL: T ? HIDE : armL, armR }, f); void desk;
  if (T) armOver(out, cam, wGirl, x, z, 0, T, -1, INK);
  if (day0) { lines(out, f, 37, 8, PIG[0], 1.1, 0.25, 0.42); question(out, f, 14, 34, 0.32, 1.78, -0.3, 0.3); }
  else question(out, f, 1006, 1024, 0.32, 1.78, -0.3, 0.3);
};

// ---------------- 2: the legend ----------------
const village = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.village, end = f >= 312;
  wV.forEach((w, i) => { const [a, j] = DROPS[i], x = X + JARS[j] + 0.32, z = -0.62, k = 1 - seg(f, a + 6, a + 14), up = seg(f, a - 26, a - 12); front(cam, out, w, x, z, { mode: "stand", expr: f < a ? "smile_closed" : "grin", look: -1, armL: HIDE, armR: i === 1 ? HIP : REST, headTilt: 3 * Math.sin(f * 0.13 + i) }, f); const T: V3 = mixV([x - 0.25, 0.7, -0.35], [X + JARS[j], 1.31, 0.02], Math.min(up, k)); over(cam, out, w, x, z, T); });
  // potter at the wheel: order, pig, clay, order, pig
  const px = WHEEL[0], pz = -0.42, look = f < 236 ? 0 : f < 246 ? -1 : f < 256 ? 1 : f < 264 ? -1 : f < 272 ? 1 : 0, w = Math.sin(f * 1.3) * 0.05, busy = f > 272 && f < 290;
  const lift = f >= 286 ? 0.3 * (1 - clamp01((f - 288) / 7) ** 2) : 0, hy = WHEEL[1] + (f < 286 ? 0.17 : 0.27 + lift), hs = f < 286 ? 0.22 : 0.27;
  const cheer = seg(f, 300, 308);
  front(cam, out, wPotter, px, pz, { mode: "stand", expr: f < 242 ? "smile_closed" : f < 286 ? "nervous" : f < 296 ? "stern" : "grin", facing: look as -1 | 0 | 1, look, headTilt: 6 * look, armL: f < 300 ? HIDE : { dx: 0.3, dy: lerp(0.5, -0.75, cheer) + 0.05 * Math.sin(f * 0.6), bend: 0.4, tool: "open" }, armR: f < 300 ? HIDE : { dx: 0.3, dy: lerp(0.5, -0.75, cheer) - 0.05 * Math.sin(f * 0.6), bend: 0.4, tool: "open" } }, f);
  if (f < 300) for (const s of [-1, 1] as const) armOver(out, cam, wPotter, px, pz, 0, [px + s * (hs + (busy ? 0.07 * Math.sin(f * 2.1 + s) : w * 0.4)), hy + (busy ? 0.08 * Math.sin(f * 1.7 + s * 2) : 0.03 * Math.sin(f * 0.4 + s)), WHEEL[2] + 0.12], s, INK);
  question(out, f, 244, 280, px + 0.05, 2.16, pz, 0.36); if (busy) for (const k of [0, 1]) puff(out, f, 276 + k * 6, px + (k ? 0.2 : -0.2), 0.95, 0.4, 0.5, 9); puff(out, f, 283, px, 0.95, 0.45, 0.95, 12); lines(out, f, 295, 8, px, 0.85, 0.5, 1.3);
  if (f > 226) [[1.85, -1.3], [3.2, -1.6], [4.2, -1.5]].forEach(([x, z], i) => front(cam, out, wS[(i + 1) % 3], X + x, z, { mode: "stand", expr: end ? "grin" : "neutral", look: x < 2 ? 1 : -1, armL: end ? clap(f, i) : HIP, armR: end ? clap(f, i) : REST }, f, { y: end ? 0.05 * Math.abs(Math.sin(f * 0.4 + i)) : 0 }));
  confetti(out, f, 306, X + 2.4);
};

// ---------------- 3: the records ----------------
const hall = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.hall, lx = ladderX(f), moving = f > 368 && f < 412, [dx, dy, dz] = DRAWER;
  puff(out, f, 355, HBOOK[0] + 0.1, HBOOK[1] + 0.1, HBOOK[2] + 0.75, 0.5); puff(out, f, 355, HBOOK[0] + 1.1, HBOOK[1] + 0.1, HBOOK[2] + 0.6, 0.45);
  front(cam, out, wS[2], lx, -3.2, { mode: "stand", back: true, expr: "neutral", headTilt: moving ? -6 : 4 * Math.sin(f * 0.2), armL: { dx: 0.12, dy: -0.3, bend: 0.4 }, armR: moving ? { dx: 0.12, dy: -0.3, bend: 0.4 } : { dx: 0.3, dy: -0.55 + 0.06 * Math.sin(f * 0.5), bend: 0.4 } }, f, { y: 0.95, blob: 0 });
  // the old one throws book after book over the shoulder
  const t = ((f - 380) % 11) / 11, sw = f > 374 && f < 424 ? Math.sin(Math.PI * clamp01(t)) : 0;
  front(cam, out, wS[0], X - 0.35, -0.85, { mode: "stand", expr: f < 374 ? "stern" : f < 424 ? "whistle" : "neutral", look: f < 374 ? 0 : 1, armL: { dx: 0.25 + 0.1 * sw, dy: 0.2 - 0.9 * sw, bend: 0.5, front: true }, armR: { dx: 0.1, dy: 0.42, bend: 0.7, front: true }, headTilt: 5 * sw }, f);
  const look2 = f < 474, op = seg(f, 424, 430), [hx, hy, hz] = [dx - 0.62, dy + 0.02, dz + 0.08 + 0.58 * drawer(f)], pull = f < 452;
  front(cam, out, wS[1], dx - 0.86, -0.9, { mode: "stand", expr: f < 436 ? "stern" : f < 448 ? "shock" : look2 ? "nervous" : "neutral", facing: look2 ? 1 : 0, look: look2 ? 1 : 0, headTilt: look2 && f > 436 ? 7 : 0, armL: f > 460 ? SHRUG(seg(f, 462, 470)) : HIP, armR: pull ? HIDE : SHRUG(seg(f, 458, 468)) }, f);
  if (pull) armOver(out, cam, wS[1], dx - 0.86, -0.9, 0, mixV([dx - 0.7, 0.8, dz + 0.35], [dx - 0.38, hy, hz + 0.02], op), 1, INK); void hx;
  front(cam, out, wV[1], dx + 0.88, -0.95, { mode: "stand", expr: f < 440 ? "neutral" : f < 474 ? "shock" : "nervous", facing: look2 ? -1 : 0, look: look2 ? -1 : 0, headTilt: look2 && f > 436 ? -7 : 0, armL: HIP, armR: SHRUG(seg(f, 462, 470)) }, f);
  if (f >= 443) { const u = (f - 443) / 45, k = q30(0.45 + 0.55 * Math.abs(Math.sin(f * 0.9))); pushFx(out, `mo${k}`, 300, 300, (p) => fxMoth(p, k), dx + 0.28 * Math.sin(f * 0.17), dy + 0.12 + 1.1 * u, dz + 0.42 + 0.2 * u, 0.24, 0.24, false, 0.3 * Math.sin(f * 0.25)); }
};

// ---------------- 4: Java ----------------
const java = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.java, top = COUNTER + 0.9 * HS, c = coinJava(f), hit = f >= HIT;
  // the saver
  const sx = X + 0.78, sz = -0.72, T: V3 = f < 604 ? (c.held ? [X + 0.01, c.y + 0.06, HERO[2]] : mixV([X + 0.01, top + 0.26, HERO[2]], [X + 0.5, COUNTER + 0.1, 0.05], seg(f, 594, 604))) : mixV([X + 0.5, COUNTER + 0.1, 0.05], [sx - 0.2, 0.86, sz + 0.12], seg(f, 642, 660));
  front(cam, out, wJw, sx, sz, { mode: "stand", expr: f < 589 ? "smile_closed" : f < 640 ? "grin" : f < 690 ? "smile" : f < HIT ? "nervous" : f < 728 ? "shock" : "laugh", look: -1, armL: f < 660 ? HIDE : f < 704 ? HIP : { dx: 0.22, dy: -0.5, bend: 0.6, tool: "open" }, armR: f < 704 ? HIP : { dx: 0.22, dy: -0.5, bend: 0.6, tool: "open" }, headTilt: 3 * Math.sin(f * 0.11) }, f);
  if (f < 660) armOver(out, cam, wJw, sx, sz, 0, T, -1, INK); lines(out, f, 596, 8, X, top + 0.1, 0.35, 0.5);
  // the man with the mallet
  const mx = X - 0.82, armed = f >= 652, low = mallet(664).p, m = f < 664 ? { p: mixV([mx + 0.3, 0.8, -0.42], low, seg(f, 652, 664)), a: 1.3 } : mallet(f);
  front(cam, out, wJm, mx, -0.5, { mode: "stand", expr: f < 664 ? "smile_closed" : f < 690 ? "neutral" : f < 700 ? "nervous" : f < 720 ? "stern" : "grin", facing: f > 660 ? 1 : 0, look: 1, armL: HIP, armR: armed ? HIDE : REST, headTilt: f > 700 && f < HIT ? -5 * seg(f, 700, 706) : 0 }, f);
  if (f >= 664) pushFx(out, "mallet", 500, 200, fxMallet, m.p[0] + 0.14 * Math.cos(m.a), m.p[1] + 0.14 * Math.sin(m.a), m.p[2] + 0.04, 0.6, 0.24, false, m.a);
  if (armed) armOver(out, cam, wJm, mx, -0.5, 0, m.p, 1, INK);
  if (hit) { puff(out, f, HIT, X, COUNTER + 0.3, 0.55, 1.4, 16); puff(out, f, HIT + 2, X + 0.35, COUNTER + 0.2, 0.6, 0.8, 14); puff(out, f, HIT + 1, X - 0.4, COUNTER + 0.15, 0.6, 0.8, 14); lines(out, f, HIT, 8, X, COUNTER + 0.45, 0.6, 1.7); }
};

// ---------------- 5: the museum ----------------
const museum = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.museum, [cx, cy, cz] = CASE, l = light2D(cam, false);
  if (f >= 816 && f < 880) { const k = pop(f, 818, 10) * (1 - seg(f, 869, 878)), g = q30(seg(f, 826, 862)); if (k > 0.03) pushFx(out, `th${g}${f > 846}`, 1200, 1040, (p) => fxThought(p, g, f > 846, l), cx + 0.1, cy + 1.02 + 0.82 * k, 0.3, 1.9 * k, 1.64 * k); }
  question(out, f, 886, 906, cx + 0.02, cy + 1.05, 0.2, 0.34);
  if (f < 890) return;
  // three experts look into it
  const walk = 1 - seg(f, 890, 914), P: [number, number, number][] = [[cx - 0.95, -0.35, -1], [cx + 0.95, -0.42, 1], [SCROLL[0], -0.02, 1]], into = seg(f, 928, 938) * (1 - seg(f, 952, 960)), sc = f >= 957, nod = Math.max(0, Math.sin((f - 984) * 0.45)) * (f > 984 && f < 998 ? 1 : 0);
  P.forEach(([x0, z, s], i) => {
    const x = x0 + s * 3.2 * walk * (i === 2 ? 0.8 : 1), side = i === 0 ? 1 : -1, L: V3 = [cx + (i === 0 ? -0.36 : i === 1 ? 0.36 : 0.05), cy + (i === 2 ? 0.98 : 0.42), cz + 0.62], ph = walk > 0.01 && walk < 1 ? f * 0.45 : undefined, y = ph !== undefined ? 0.05 * Math.abs(Math.sin(ph)) : 0;
    const uses = i < 2, holdS = i === 2 && f >= 950;
    front(cam, out, wM[i], x, z, { mode: "stand", expr: holdS ? (f < 982 ? "stern" : "neutral") : into > 0.4 ? "whistle" : f > 984 ? "nervous" : f > 957 ? "neutral" : "stern", facing: sc ? (i === 2 ? 0 : 1) : (side as 1 | -1), look: sc ? (i === 2 ? 0 : 1) : side, headTilt: (into * 6 + (sc ? 9 * nod : 0)) * side, armL: holdS || (uses && side < 0 && !sc) ? HIDE : HIP, armR: holdS || (uses && side > 0 && !sc) ? HIDE : sc && i < 2 ? REST : HIP }, f, { y });
    if (uses && !sc) { const lx = lerp(x + side * 0.42, L[0], into), ly = lerp(1.1, L[1], into), lz = lerp(z + 0.3, L[2], into), S = 0.5, big = lerp(0.62, 1, into), m = side > 0 ? -1 : 1; pushFx(out, `lens${i}${q30(0.5 * Math.sin(f * 0.25 + i))}${lidAt(f / FPS, wM[i].i)}`, 420, 420, (p) => { if (m < 0) { p.g.translate(420, 0); p.g.scale(-1, 1); } fxLens(p, q30(0.5 * Math.sin(f * 0.25 + i)), lidAt(f / FPS, wM[i].i)); }, lx, ly, lz, S * big, S * big); armOver(out, cam, wM[i], x, z, y, [lx - side * 0.19 * big, ly - 0.19 * big, lz + 0.01], side as 1 | -1, INK); }
    if (holdS) for (const q of [-1, 1] as const) armOver(out, cam, wM[i], x, z, y, mixV([x + q * 0.3, 0.75, z + 0.1], [SCROLL[0] + q * 0.5, SCROLL[1], SCROLL[2]], seg(f, 950, 957)), q, INK);
  });
  void X;
};

export const stage = (id: number, f: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  LNAME = SHOTS[id - 1].light; PXM = 960 / Math.tan((camAt(id, f).fov * Math.PI) / 360);
  findSun(cam, SUN);
  if (id === 2) village(f, cam, out); else if (id === 3) hall(f, cam, out); else if (id === 4) java(f, cam, out); else if (id === 5) museum(f, cam, out); else room(f, cam, out);
  return out;
};
