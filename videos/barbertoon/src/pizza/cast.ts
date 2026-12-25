// Our barber-pole cast as lit flat sprites in the 3D world (machinery from the bridge short: canvas pool, lit cards,
// contact blobs, blinks) + the staging of every shot: the medieval barber, his patient, the 1745 surgeon, the
// American barber and the customer, and the 2D effects (question mark, hair, tooth, drops, wind, puffs).
import * as THREE from "three";
import { INK_U, Pen, bodyFront, bodySide, topping, Topping, TopOpts, fxPuff, fxStars, fxShadow, fxContact, Outfit, Expr, FrontOpts, SideOpts, ArmCtl, INK, SKIN } from "./toon";
import { FPS, SHOTS, V3, SET_X, SetName, smooth, clamp01, seg, lerp, pop, miniA, lidA, sinkB, wetB, lidC, miniC, herMini, lidE, miniF, girlX, stampAt, camAt, BOX_A, BOX_C, DOLLS, MINI_H } from "./story";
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

// ---------------- crowd by shot ----------------

// ---------------- our cast ----------------
// (white heads, ink limbs and bright plain shirts, as in the tennis / bubble wrap Shorts)
const base = { pants: "#241726", boots: "#241726" };
const DAD: Outfit = { ...base, jacket: "#3f7de0", hat: "hair", hair: "#7a3e22", build: "stout" };
const MUM: Outfit = { ...base, jacket: "#f0569c", hat: "hair", hair: "#c8602c", long: true };
const GIRL: Outfit = { ...base, jacket: "#ffae2e", hat: "hair", hair: "#6e3a2a", tails: true, build: "kid" };
const INVENTOR: Outfit = { ...base, jacket: "#22b3a2", hat: "hair", hair: "#43303c", moustache: "#43303c", bow: "#e2404a", build: "stout" };
const NEWYORKER: Outfit = { ...base, jacket: "#9a55e0", hat: "hair", hair: "#b8402e", long: true };
const CLERK: Outfit = { ...base, jacket: "#f3f0e8", tie: "#e2404a", hat: "cap", cap: "#3f9a55", moustache: "#a89aa0" };
const HERO: Outfit = { ...base, jacket: "#2f8fe8", hat: "hair", hair: "#5e3626", cape: "#e8383f", build: "stout" };
const HE: Outfit = { ...base, jacket: "#3a62c8", hat: "hair", hair: "#6a3a26", bow: "#e2404a" };
const SHE: Outfit = { ...base, jacket: "#e63e4a", hat: "hair", hair: "#43303c", long: true };
const FRIENDS: Outfit[] = [
  { ...base, jacket: "#2fb8c8", hat: "hair", hair: "#43303c" },
  { ...base, jacket: "#ff8a2e", hat: "cap", cap: "#3f8fe0", moustache: "#5e3626", build: "stout" },
  { ...base, jacket: "#7ac043", hat: "hair", hair: "#9a5228", long: true }];
const CROWD: Outfit[] = [
  { ...base, jacket: "#ff8a2e", hat: "hair", hair: "#6a3a26" },
  { ...base, jacket: "#22b3a2", hat: "tophat" },
  { ...base, jacket: "#f0569c", hat: "hair", hair: "#e8b040", long: true },
  { ...base, jacket: "#f5c22e", hat: "cap", cap: "#e2404a", build: "stout" },
  { ...base, jacket: "#4a7fe0", hat: "hair", hair: "#d8d2dc", moustache: "#a89aa0" },
  { ...base, jacket: "#a45ce0", hat: "hair", hair: "#43303c" }];
const DOLL: Outfit[] = [
  { ...base, jacket: "#e63e4a", hat: "bonnet" },
  { ...base, jacket: "#3f7de0", hat: "tophat", moustache: "#5e3626" },
  { ...base, jacket: "#7ac043", hat: "hair", hair: "#e8b040", tails: true }];
let wi = 1;
const W = (o: Outfit): Who => ({ i: wi, o, okey: "w" + wi++ });
const wDad = W(DAD), wMum = W(MUM), wGirl = W(GIRL), wInv = W(INVENTOR), wNY = W(NEWYORKER), wClerk = W(CLERK), wHero = W(HERO), wHe = W(HE), wShe = W(SHE);
const wFr = FRIENDS.map(W), wCr = CROWD.map(W), wDoll = DOLL.map(W);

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
const ARM_DAD = INK, ARM_INV = INK, ARM_NY = INK;
const q30 = (v: number) => Math.round(v * 30) / 30;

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
const fxEye = (p: Pen, look: [number, number], lid: number) => {
  const pts: [number, number][] = []; for (let i = 0; i < 40; i++) { const a = (i / 40) * 6.2832; pts.push([150 + 118 * Math.cos(a), 150 + 118 * Math.sin(a)]); }
  p.poly(pts, "#fbf8f0", 0); p.dot(150 + look[0] * 46, 150 + look[1] * 46, 44, INK);
  if (lid > 0) p.clip(pts, () => { p.g.fillStyle = "#c79a68"; p.g.fillRect(0, 0, 300, 32 + 236 * lid); p.stroke([[0, 32 + 236 * lid], [300, 32 + 236 * lid]], 14); });
  p.poly(pts, null, 15);
};
const fxSteam = (p: Pen, s: number) => { // one soft painted steam puff
  const g = p.g, c = [[150, 150, 88], [92, 172, 60], [210, 170, 64], [128, 104, 60], [186, 110, 54]].map(([x, y, r], i) => [x + ((s * 37 + i * 13) % 17) - 8, y + ((s * 23 + i * 7) % 15) - 7, r]);
  for (const [x, y, r] of c) { const gr = g.createRadialGradient(x, y - r * 0.2, 0, x, y, r); gr.addColorStop(0, "rgba(255,250,240,0.62)"); gr.addColorStop(0.7, "rgba(255,246,232,0.36)"); gr.addColorStop(1, "rgba(255,240,225,0)"); g.fillStyle = gr; g.fillRect(0, 0, 300, 300); }
};
const fxDrop = (p: Pen) => p.poly([[60, 18], [86, 66], [82, 88], [60, 100], [38, 88], [34, 66]], "#a9d3ea", 8);
const fxBlobSplat = (p: Pen, t: number) => { // cheese splash
  for (let i = 0; i < 12; i++) { const a = Math.PI * (1.04 + (i / 11) * 0.92), d = 90 + 260 * t * (0.7 + 0.3 * ((i * 7) % 4) / 3), x = 400 + d * Math.cos(a) * 1.25, y = 360 + d * Math.sin(a) * 0.95 + 210 * t * t, r = (9 + 5 * (i % 3)) * (1 - 0.5 * t); p.poly([[x, y - r * 1.35], [x + r * 0.75, y], [x + r * 0.6, y + r * 0.7], [x, y + r], [x - r * 0.6, y + r * 0.7], [x - r * 0.75, y]], "#f0cd7c", 3); }
};
const fxLines = (p: Pen, n: number, col = "#f2c95c") => { for (let i = 0; i < n; i++) { const a = (i / n) * 6.2832; p.stroke([[200 + 112 * Math.cos(a), 200 + 112 * Math.sin(a)], [200 + 176 * Math.cos(a), 200 + 176 * Math.sin(a)]], 17, INK); p.stroke([[200 + 112 * Math.cos(a), 200 + 112 * Math.sin(a)], [200 + 176 * Math.cos(a), 200 + 176 * Math.sin(a)]], 8, col); } };
const lines = (out: Stage, f: number, a: number, n: number, x: number, y: number, z: number, s: number) => { if (f < a || f >= a + n) return; const u = (f - a) / n, k = s * (0.7 + 0.5 * u); pushFx(out, `ln${u < 0.7 ? 9 : 8}`, 400, 400, (p) => fxLines(p, u < 0.7 ? 9 : 8), x, y, z, k, k, false, 0.2); };
const fxCat = (p: Pen, blink: boolean, tail: number) => { // a cat sitting down, front view
  const c = "#8c86a4", d = "#6f6a8a";
  p.line([[395, 420], [455, 400], [470, 330 + 20 * tail], [440 + 12 * tail, 285]], c, 30);
  const B: [number, number][] = []; for (let i = 0; i < 40; i++) { const a = (i / 40) * 6.2832; B.push([300 + (118 + 16 * Math.sin(a)) * Math.cos(a), 350 + 112 * Math.sin(a)]); } p.poly(B, c, 13);
  p.ell(300, 385, 58, 66, "#cfc8d6", 0); for (const s of [-1, 1]) p.ell(300 + s * 48, 452, 36, 18, c, 10);
  for (const s of [-1, 1]) p.poly([[300 + s * 100, 150], [300 + s * 104, 58], [300 + s * 34, 108]], d, 12);
  p.ell(300, 180, 122, 98, c, 13); for (const s of [-1, 1]) { if (blink) p.arc(300 + s * 46, 172, 20, 12, 10, 170, 8); else { p.ell(300 + s * 46, 172, 23, 26, "#f2e6a8", 6); p.ell(300 + s * 46, 174, 7, 20, INK, 0); } p.stroke([[300 + s * 62, 206], [300 + s * 140, 198]], 4); p.stroke([[300 + s * 62, 216], [300 + s * 138, 222]], 4); }
  p.poly([[288, 200], [312, 200], [300, 213]], "#d98aa0", 5); p.arc(286, 214, 14, 11, 0, 170, 6); p.arc(314, 214, 14, 11, 10, 180, 6);
};
const fxMoth = (p: Pen, w: number) => { for (const s of [-1, 1]) { p.ell(150 + s * 48 * w, 128, 50 * w + 6, 42, "#d8c8a8", 8); p.ell(150 + s * 36 * w, 184, 34 * w + 4, 28, "#c4b08e", 8); } p.line([[150, 100], [150, 200]], "#8a7460", 14); p.stroke([[146, 96], [126, 66]], 6); p.stroke([[154, 96], [174, 66]], 6); };
const fxDots = (p: Pen, n: number) => { for (let i = 0; i < n; i++) { p.dot(60 + i * 90, 60, 27, INK); p.dot(60 + i * 90, 60, 16, "#f3ecdc"); } };

// ---------------- 1: the family and the hungry box ----------------
const plaza = (f: number, cam: CamInfo, out: Stage) => {
  const T = miniA(f), scare = seg(f, 95, 99), bite = f >= 107, z = -1.3;
  const e = (n: Expr): Expr => (f < 60 ? n : f < 95 ? (f >= 78 ? "smile" : "neutral") : f < 122 ? "shock" : "pained");
  const jump = (d: number) => { const u = clamp01((f - 107 - d) / 11); return 0.16 * Math.sin(u * Math.PI); };
  // dad beside the table: pokes it, pulls it out, holds it up high
  const dx = -0.62, grab = seg(f, 60, 71), hand: V3 = [T[0] - 0.03, T[1] + MINI_H * 0.75, T[2]], rest: V3 = [-0.52, 0.83, -0.5];
  const poke = f < 60 ? seg(f, 22, 29) * (1 - seg(f, 42, 50)) : 0, H2: V3 = f < 60 ? [lerp(rest[0], T[0] - 0.1, poke), lerp(rest[1], T[1] + 0.13, poke), lerp(rest[2], T[2], poke)] : [lerp(rest[0], hand[0], grab), lerp(rest[1], hand[1], grab), lerp(rest[2], hand[2], grab)];
  front(cam, out, wMum, 0.56, z, { expr: e("neutral"), look: f < 60 ? -1 : 0, facing: -1, headTilt: f < 60 ? -5 : 0, armL: scare > 0 ? { dx: 0.15 + 0.1 * scare, dy: lerp(0.8, -0.35, scare), bend: 0.7, tool: "open" } : undefined, armR: scare > 0 ? { dx: 0.15 + 0.1 * scare, dy: lerp(0.8, -0.35, scare), bend: 0.7, tool: "open" } : undefined }, f, { y: jump(1) });
  front(cam, out, wGirl, 0.03, z - 0.08, { expr: f < 60 ? (f > 44 ? "nervous" : "neutral") : f < 95 ? "grin" : bite ? "shock" : "shock", headTilt: f < 60 ? 4 * Math.sin(f * 0.08) : 0 }, f, { y: 0.17 + jump(3) });
  front(cam, out, wDad, dx, z + 0.1, { expr: e("neutral"), facing: 1, headTilt: f < 60 ? 5 : 0, armR: aim(cam, wDad, dx, z + 0.1, jump(0), H2, 1, { tool: "fist", bend: f < 100 ? 0 : 0.35 }) }, f, { wide: true, y: jump(0) });
  if (f >= 57 && f < 96) armOver(out, cam, wDad, dx, z + 0.1, 0, H2, 1, ARM_DAD);
  question(out, f, 42, 72, 0.02, 1.86, z + 0.1, 0.36);
  // the box's eyes on the lid
  const k = pop(f, 94, 7);
  if (k > 0.05) {
    const a = lidA(f), py = BOX_A.y + BOX_A.h, pz = BOX_A.z - BOX_A.half, d = 0.74 + 0.13 * Math.sin(a), up = 0.15;
    const ey = py + d * Math.sin(a) + up * Math.cos(a), ez = pz + d * Math.cos(a) - up * Math.sin(a), chew = f >= 109;
    const lid2 = f >= 107 && f < 112 ? 0.55 : chew ? 0.3 + 0.1 * Math.sin(f * 0.8) : 0, look: [number, number] = chew ? [0.25, 0.1] : [0.15, 0.7];
    for (const s of [-1, 1]) pushFx(out, `eye${q30(lid2)}${chew}`, 300, 300, (p) => fxEye(p, look, lid2), s * 0.19, ey + 0.05, ez, 0.33 * k, 0.33 * k);
  }
  if (f >= 107 && f < 121) { const t = (f - 107) / 14; for (const s of [-1, 1]) pushFx(out, `puff${q30(t)}`, 300, 300, (p) => fxPuff(p, t), s * (0.5 + 0.12 * t), 0.92, 0.7, 0.5, 0.5, true); }
};

// ---------------- 2: the sauna inside the box ----------------
const TOPS: [Topping, number, number, number][] = [["pepperoni", -0.86, -0.9, 0.98], ["mushroom", -0.42, -2.7, 1.45], ["olive", 0.62, -2.9, 1.5], ["tomato", 0.88, -1.0, 0.98]];
const sauna = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.box, s = sinkB(f), n = (kind: number) => TOPS[kind];
  TOPS.forEach(([kind, x, z, sc], i) => {
    const notice = f >= 214 + i * 5, push = f >= 256 && f < 286, flat = f >= 286;
    let expr: Expr = !notice ? (f >= 162 && f < 184 ? "relief" : i % 2 ? "smile_closed" : "smile") : f < 236 ? "neutral" : f < 256 ? "shock" : push ? "pained" : f < 292 ? "shock" : "stern";
    const strain = push ? 0.02 * Math.sin(f * 1.1 + i) : 0, crouch = 1 - 0.13 * seg(f, 256, 280);
    const sq = flat ? lerp(0.5, 0.62, pop(f, 286, 9)) : crouch + strain, o: TopOpts = { expr, lid: lidAt(f / FPS, 20 + i), arms: push || (flat && f < 291) ? "up" : f >= 238 ? "up" : i % 2 ? "hip" : i === 0 ? "rest" : "wave", k: push ? 1 : f >= 238 ? 0.2 : 0, phase: q(f / 40 + i * 0.3, 24), sweat: f > 226 ? 1 : 0, look: 0 };
    if (f < 214 && i === 3) o.arms = "hip";
    const light = light2D(cam, false), [cw, ch, ck] = tier(cam.pos.distanceTo(tmp.set(X + x, 1, z)) / sc);
    const bob = f < 236 ? 0.018 * Math.sin(f * 0.13 + i * 1.6) : 0;
    out.places.push({ key: `T|${kind}|${fkey(o)}|${q(light)}`, draw: (p) => topping(p, kind, { ...o, light }), x: X + x, y: 0.02, z, scale: sc, size: [cw, ch, ck], sy: sq * (1 + bob), sx: flat ? 1.22 : 1 + 0.12 * (1 - crouch) });
    blob(out, X + x, 0.09, z, 1.3 * sc, 0.8);
  });
  // steam rising from the cheese, spreading under the lid
  if (f >= 141 && f < 300) for (let i = 0; i < 20; i++) {
    const per = 74 + (i % 5) * 9, a = 141 + i * 5.2, t = (f - a) / per; if (t < 0 || a > 236) continue; const u = t % 1; if (t > 1 && a + per * Math.floor(t) > 236) continue;
    const x = -4.2 + ((i * 2.63) % 8.4), z = -7.4 + ((i * 1.71) % 4.0), top = 3.6 - 1.6 * s, sz = (0.7 + 1.0 * u) * Math.min(1, u * 6) * (1 - smooth((u - 0.72) / 0.28)); if (sz < 0.05) continue;
    pushFx(out, `st${i % 3}`, 300, 300, (p) => fxSteam(p, i % 3), X + x + 0.3 * Math.sin(u * 5 + i), 0.3 + (top - 0.3) * u, z, sz * 1.5, sz * 1.5, true, 0.4 * Math.sin(i + u * 2));
  }
  // drips off the soaked lid
  if (f >= 203 && f < 285) for (let i = 0; i < 16; i++) { const a = 203 + i * 3.1, per = 25 + (i % 4) * 4, t = (f - a) / per; if (t < 0) continue; const u = t % 1, x = -3.6 + ((i * 1.93) % 7.2), z = -4.2 + ((i * 1.37) % 4.6), top = 3.9 - s * 2.6 * Math.max(0, 1 - (x / 5.6) ** 2), y = top - (top - 0.1) * u * u; pushFx(out, "drop", 120, 120, fxDrop, X + x, y, z, 0.2, 0.2); }
  if (f >= 287 && f < 301) { const t = (f - 287) / 14; pushFx(out, `sp${q30(t)}`, 800, 500, (p) => fxBlobSplat(p, t), X, 1.0, -0.7, 5.4, 3.4); }
  void n;
};

// ---------------- 3: Buenos Aires, the idea ----------------
const buenos = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.ba, z = -0.95;
  let expr: Expr = "neutral", armR: ArmCtl | undefined, armL: ArmCtl | undefined, tilt = 0, pockets = 0;
  const lidEdge: V3 = [X - 0.22, 0.9 + 0.8 * Math.sin(lidC(f)) * 0.98, BOX_C.z - BOX_C.half + 0.8 * Math.cos(lidC(f))];
  if (f < 360) { expr = f < 336 ? "neutral" : "stern"; tilt = 4; const k = seg(f, 341, 349); armR = { dx: lerp(0.12, -0.02, k), dy: lerp(0.95, -0.5 + 0.05 * Math.sin(f * 0.9), k), bend: 0.5, tool: "open", front: true }; }
  else if (f < 374) { expr = f < 366 ? "shock" : "grin"; armR = { dx: 0.32, dy: lerp(0.4, -0.55, pop(f, 360, 7)), bend: 0.4, tool: "open" }; }
  else if (f < 420) {
    expr = f < 404 ? "smile" : "smile_closed"; const T = miniC(f), k = seg(f, 398, 406), bye: V3 = [X + 0.4, 0.95, -0.55];
    armR = aim(cam, wInv, X, z, 0, [lerp(T[0], bye[0], k), lerp(T[1] + 0.075, bye[1], k), lerp(T[2], bye[2], k)], 1, { tool: "fist", bend: 0 });
    if (f >= 376 && f < 406) armOver(out, cam, wInv, X, z, 0, [lerp(T[0], X + 0.7, k), lerp(T[1] + 0.075, 1.18, k), lerp(T[2], -0.3, k)], 1, ARM_INV, 0.05, [X + 0.66, 1.16, -0.32], seg(f, 376, 384));
    const hold = seg(f, 372, 378) * (1 - seg(f, 414, 419)); armL = aim(cam, wInv, X, z, 0, [lerp(X - 0.4, lidEdge[0], hold), lerp(0.95, lidEdge[1], hold), lerp(-0.55, lidEdge[2], hold)], -1, { tool: "fist", bend: 0.3 });
  } else if (f < 446) { expr = f < 428 ? "shock" : "grin"; const k = pop(f, 428, 8); if (k > 0) { armR = { dx: 0.3, dy: lerp(0.8, -0.5, k), bend: 0.45, tool: "open" }; armL = { dx: 0.3, dy: lerp(0.8, -0.5, k), bend: 0.45, tool: "open" }; } }
  else { const k = seg(f, 452, 459); expr = f < 452 ? "smile" : f < 464 ? "neutral" : "pained"; pockets = pop(f, 456, 8); armR = { dx: lerp(0.3, 0.24, k), dy: lerp(-0.5, 1.02, k), bend: 0.4, tool: "open" }; armL = { dx: lerp(0.3, 0.24, k), dy: lerp(-0.5, 1.02, k), bend: 0.4, tool: "open" }; }
  // for the money joke he steps out beside the table
  const side = seg(f, 447, 460), px = X + 1.02 * side, pz = z + 0.35 * side;
  front(cam, out, wInv, px, pz, { expr, armR, armL, headTilt: tilt, facing: f < 360 ? 0 : 0, pockets, mode: side > 0.02 && side < 0.98 ? "stroll" : "stand", phase: side * 1.5 }, f, { wide: f >= 374 && f < 420 });
  lines(out, f, 362, 12, X + 0.02, 2.2, z - 0.05, 0.75);
  // the cat drops onto the box; the lid holds
  if (f >= 414) { const u = clamp01((f - 414) / 13), y0 = BOX_C.y + BOX_C.h + 0.005, y = f < 427 ? y0 + 1.7 * (1 - u * u) : y0, sq = f >= 427 ? 1 - 0.28 * Math.exp(-(f - 427) / 4) * Math.cos((f - 427) * 0.8) : 1.08, bl = f % 47 < 4, tl = q30(Math.sin(f * 0.12));
    out.places.push({ key: `cat${bl}${tl}`, draw: (p) => { p.g.translate(0, 505); fxCat(p, bl, tl); }, x: X, y, z: BOX_C.z + 0.02, size: [900, 1500, 1.5], scale: 0.5, sy: sq, sx: 2 - sq, noShadow: true }); }
  lines(out, f, 428, 10, X + 0.03, 1.35, z - 0.12, 2.3);
  if (f >= 460) { const t = (f - 460) / 30, w = 0.35 + 0.65 * Math.abs(Math.sin(f * 1.1)); pushFx(out, `moth${q30(w)}`, 300, 300, (p) => fxMoth(p, w), px + 0.2 - 0.5 * t, 0.75 + 0.95 * t + 0.05 * Math.sin(f * 0.5), pz + 0.12, 0.2, 0.2); }
  // evening guests
  front(cam, out, wCr[0], X - 4.15, -3.6, { mode: "chair", expr: "smile" }, f); front(cam, out, wCr[2], X - 2.45, -3.7, { mode: "chair", expr: "smile_closed" }, f);
};

// ---------------- 4: New York, the patent ----------------
const newyork = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.ny, wx = X - 0.53, z = -0.72, T = herMini(f);
  let expr: Expr = "smile", armR: ArmCtl | undefined = aim(cam, wNY, wx, z, 0, [T[0], T[1] + 0.085, T[2] + 0.02], 1, { tool: "fist", bend: f >= 566 && f < 624 ? 0 : 0.35 }), armL: ArmCtl | undefined;
  if (f >= 566 && f < 624 && (f < 579 || f >= 611)) armR = { dx: -0.12, dy: 0.15, hide: true };
  if (f < 516) armR = { dx: 0.2, dy: 0.95, bend: 0.3, tool: "open" };
  if (f >= 548 && f < 566) expr = "grin";
  if (f >= 579 && f < 611) { armR = { dx: 0.25, dy: 0.62, bend: 0.6, tool: "open" }; expr = "smile"; }
  if (f >= 612) expr = f < 622 ? "smile" : f < 668 ? "grin" : f < 680 ? "smile_closed" : "nervous";
  if (f >= 622) armL = { dx: 0.28, dy: lerp(0.8, -0.45, pop(f, 622, 8)) + 0.9 * seg(f, 674, 684), bend: 0.4, tool: "open" };
  front(cam, out, wNY, wx, z, { expr, armR, armL, headTilt: f >= 636 && f < 668 ? 4 * Math.sin((f - 636) * 0.3) : 0 }, f, { wide: true });
  if (f >= 566 && f < 624 && (f < 579 || f >= 611)) armOver(out, cam, wNY, wx, z, 0, [T[0], T[1] + 0.085, T[2] + 0.02], 1, ARM_NY, 0.3);
  const S = stampAt(f), ce: Expr = f < 551 ? "stern" : f < 562 ? "smile" : "neutral";
  front(cam, out, wClerk, X + 0.55, z - 0.02, { expr: ce, facing: -1, headTilt: f >= 584 && f < 606 ? -7 : 0, armR: f >= 532 && f < 582 ? { dx: -0.12, dy: 0.15, hide: true } : aim(cam, wClerk, X + 0.55, z - 0.02, 0, [S[0], S[1] + 0.14, S[2]], 1, { tool: "fist", bend: 0.35 }) }, f, { wide: true });
  if (f >= 532 && f < 582) { // his hand on the stamp's knob: takes it, slams it, puts it back
    const g = seg(f, 532, 540) * (1 - seg(f, 573, 581)), R: V3 = [X + 0.86, 0.8, -0.5];
    armOver(out, cam, wClerk, X + 0.55, z - 0.02, 0, [lerp(R[0], S[0], g), lerp(R[1], S[1] + 0.15, g), lerp(R[2], S[2], g)], 1, INK);
  }
  lines(out, f, 557, 9, X + 0.5, 0.98, 0.25, 0.5);
  if (f >= 640 && f < 668) { const t = (f - 640) / 28; pushFx(out, `sr${q30(t)}`, 420, 210, (p) => fxStars(p, t), T[0], T[1] + 0.12, T[2] + 0.1, 0.62, 0.31); }
  // the crowd that does not call it that
  const C: [number, number, number][] = [[4.42, -2.35, 5], [5.12, -2.35, 1], [5.82, -2.35, 4], [4.52, -0.9, 0], [5.2, -0.8, 2], [5.88, -0.9, 3]];
  C.forEach(([x, cz, i]) => { const a = 684 + (i % 3) * 3, sh = seg(f, a, a + 5), odd = i === 3 || i === 0 || i === 4;
    front(cam, out, wCr[i], X + x, cz, { expr: "blank", headTilt: odd ? 0 : -6 * sh, armR: odd && sh > 0 ? { dx: 0.32, dy: lerp(0.95, 0.42, sh), bend: 0.7, tool: "open" } : undefined, armL: odd && sh > 0 ? { dx: 0.32, dy: lerp(0.95, 0.42, sh), bend: 0.7, tool: "open" } : undefined }, f, { y: cz < -2 ? 0.42 : 0 }); });
  if (f >= 668) { const n = Math.min(3, 1 + Math.floor((f - 668) / 6)); pushFx(out, `dots${n}`, 300, 120, (p) => fxDots(p, n), X + 5.2, 2.62, -1.6, 0.6, 0.24); }
};

// ---------------- 5: three names at the sea front ----------------
const seafront = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.sea;
  { // the pizza saver, a hero who catches the lid
    const x = X - 6.18, z = -0.02, a = lidE(f), hx = X - 5.9, T: V3 = [hx, 0.3 + 1.9 * Math.sin(a) - 0.05, -0.9 - 0.95 + 1.9 * Math.cos(a)], on = seg(f, 709, 717), drop = 1 - easeIn(clamp01((f - 694) / 13));
    front(cam, out, wHero, x, z, { expr: f < 706 ? "stern" : f < 719 ? "pained" : "grin", facing: 1, flap: q(f / 22, 24), armR: aim(cam, wHero, x, z, 1.2 * drop, [lerp(x + 0.5, T[0], on), lerp(1.5, T[1], on), lerp(z, T[2], on)], 1, { tool: "fist", bend: 0.25, front: true }), armL: { dx: 0.3, dy: 0.62, bend: 0.8, tool: "fist" } }, f, { wide: true, y: 1.2 * drop });
    lines(out, f, 718, 10, T[0], T[1] + 0.05, T[2] + 0.05, 0.6);
    if (f >= 707 && f < 720) { const t = (f - 707) / 13; pushFx(out, `puff${q30(t)}`, 300, 300, (p) => fxPuff(p, t), x, 0.18, z + 0.1, 0.9, 0.9, true); }
  }
  { // the pizza table, dinner for two
    const y = 0.14, z = -0.62, c = seg(f, 752, 762) * (1 - seg(f, 768, 778)), G1 = (s: number): V3 => [X + s * lerp(0.52, 0.055, c), lerp(0.98, 1.24, c), -0.5];
    front(cam, out, wHe, X - 0.8, z, { mode: "chair", expr: c > 0.6 ? "grin" : "smile", facing: 1, armR: aim(cam, wHe, X - 0.8, z, y, G1(-1), 1, { tool: "glass", bend: 0.3 }, 1, 0.42) }, f, { y, wide: true });
    front(cam, out, wShe, X + 0.8, z, { mode: "chair", expr: c > 0.6 ? "smile_closed" : "smile", facing: -1, armL: aim(cam, wShe, X + 0.8, z, y, G1(1), -1, { tool: "glass", bend: 0.3 }, 1, 0.42) }, f, { y, wide: true });
    lines(out, f, 763, 8, X, 1.36, -0.45, 0.45);
  }
  // the little thing
  [[5.06, -0.95, 0], [5.7, -0.6, 1], [6.34, -0.95, 2]].forEach(([x, z, i]) => {
    const a = 836 + i * 2, k = pop(f, a, 8), w = i === 1, talk = f > 800 && f < 830, sh = seg(f, 848, 853);
    front(cam, out, wFr[i], X + x, z, { expr: w ? (f < 836 ? "smile" : "grin") : f < 836 ? "smile_closed" : "smile", facing: i === 0 ? 1 : i === 2 ? -1 : 0, headTilt: (i - 1) * 3 * k + (talk ? 3 * Math.sin(f * 0.3 + i) : 0),
      armR: { dx: 0.22, dy: lerp(0.92, i === 1 ? -0.3 : -0.25, k), bend: 0.75, tool: "pinch", k: 1 - k, front: true }, armL: w ? { dx: 0.3, dy: lerp(0.35, 0.3, k), bend: 0.7, tool: "mini", front: true } : sh > 0 ? { dx: 0.3, dy: lerp(0.95, 0.45, sh), bend: 0.7, tool: "open" } : undefined }, f);
  });
};
const easeIn = (u: number) => u * u;

// ---------------- 6: what it is really for ----------------
const garden = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.garden, x = girlX(f), moving = f < 874 || (f >= 905 && f < 929), z = f < 905 ? 0.1 : lerp(0.1, -0.75, seg(f, 905, 928)), dist = x - X;
  if (moving) {
    const v = { side: true, mirror: false }, my = 0.42 + 0.02 * Math.sin(dist * 14);
    const p = person(cam, wGirl, x, 0, z, v, {}, { mode: "march", phase: q(dist / 0.86, 48), stomp: 1, stride: 0.46, blink: lidAt(f / FPS, 3), expr: f < 874 ? "smile" : "grin", hand: [300 + 0.2 / SU, 975 - (my + 0.135) / SU] }); out.places.push(p); blob(out, x, 0, z);
    out.places.push({ key: "miniHeld", draw: (pp) => fxMini(pp), x: x + 0.24, y: my, z: z - 0.03, size: [600, 1000, 1], scale: 0.2, noShadow: true });
  } else if (f < 905) {
    const up = pop(f, 879, 8), wink = f >= 883 && f < 899;
    front(cam, out, wGirl, x, z, { expr: wink ? "wink" : "smile", headTilt: 5 * seg(f, 880, 886), armR: { dx: 0.24, dy: lerp(0.6, 0.12, up), bend: 0.6, tool: "mini", front: true }, armL: { dx: lerp(0.15, -0.28, up), dy: lerp(0.8, -0.28, up), bend: 0.9, tool: "fist", front: true } }, f, { lid: !wink });
  } else {
    const k = 1 - seg(f, 929, 938), T = miniF(f)!, put = 1 - seg(f, 943, 950), cx = DOLLS[0] - 0.25, cz = -0.75, give = seg(f, 976, 982) * (1 - seg(f, 989, 996));
    const low = seg(f, 990, 1000), tgt: V3 = low > 0 && give === 0 ? [cx + lerp(0.35, 0.21, low), lerp(0.3, 0.12, low), cz] : give > 0 ? [lerp(cx + 0.35, DOLLS[0], give), lerp(0.3, 0.2, give), lerp(cz, DOLLS[2], give)] : [lerp(cx + 0.35, T[0], put), lerp(0.3, T[1] + 0.12, put), lerp(cz, T[2], put)];
    front(cam, out, wGirl, cx, cz, { mode: "sit", expr: f < 934 ? "grin" : f < 958 ? "smile" : f < 1000 ? "grin" : "smile_closed", armR: aim(cam, wGirl, cx, cz, 0.0, tgt, 1, { tool: "fist", bend: 0.3 }, 1, 0.8 * (1 - k)), squat: k }, f, { wide: true });
  }
  // three very small dolls at dinner
  const D: [number, number, number][] = [[-0.165, 0.0, 1], [0.0, -0.13, 2], [0.165, 0.0, 0]];
  D.forEach(([dx, dz, w], i) => {
    const hop = f >= 943 && f < 962 ? 0.03 * Math.abs(Math.sin((f - 943) * 0.33 + i)) * (1 - seg(f, 955, 962)) : 0, toast = seg(f, 958, 964) * (1 - seg(f, 974, 980)), puz = f >= 992;
    const near: 1 | -1 = i === 2 ? -1 : 1, arm: ArmCtl = { dx: lerp(0.18, 0.4, toast), dy: lerp(0.6, -0.25, toast), bend: 0.5, tool: toast > 0.1 ? "glass" : "open" };
    front(cam, out, wDoll[w], DOLLS[0] + dx, DOLLS[2] + dz, { mode: "sit", expr: puz ? (i === 1 ? "nervous" : "neutral") : f < 943 ? "smile" : f < 958 ? "shock" : i % 2 ? "smile_closed" : "grin", headTilt: puz ? (1 - i) * 8 * seg(f, 992, 998) : 0, facing: i === 0 ? 1 : i === 2 ? -1 : 0, armR: near === 1 ? arm : undefined, armL: near === -1 ? arm : undefined }, f, { scale: 0.2, y: 0.004 + hop, blob: 0.9 });
  });
  if (f >= 988 && f < 1000) { const t = (f - 988) / 12; pushFx(out, `puff${q30(t)}`, 300, 300, (p) => fxPuff(p, t), DOLLS[0], 0.13, DOLLS[2] + 0.06, 0.15, 0.12, true); }
  question(out, f, 998, 2000, DOLLS[0] + 0.05, 0.41, DOLLS[2] - 0.12, 0.115);
};
const fxMini = (p: Pen) => { for (const lx of [-150, 0, 150]) p.band([[300 + lx * 0.85, 640], [300 + lx, 960]], "#f4f1ea", 44, 18, "round"); p.ell(300, 620, 250, 78, "#fbf9f4", 26); };

export const stage = (id: number, f: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  LNAME = SHOTS[id - 1].light; PXM = 960 / Math.tan((camAt(id, f).fov * Math.PI) / 360);
  findSun(cam, SUN);
  [plaza, sauna, buenos, newyork, seafront, garden][id - 1](f, cam, out);
  return out;
};
void lidC; void wetB; type _S = SetName; export type { _S };
export { FPS };
