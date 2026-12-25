// The elevator cast as lit flat sprites in the 3D world (canvas pool, lit cards, contact blobs, blinks) + the staging of
// every shot; everyone near a mirror is drawn twice: once in the room and once, seen from behind, in the flipped room.
import * as THREE from "three";
import { INK_U, Pen, bodyFront, bodySide, fxPuff, fxShadow, fxContact, Outfit, Expr, FrontOpts, SideOpts, ArmCtl, INK, SKIN } from "./toon";
import { FPS, SHOTS, V3, SET_X, smooth, clamp01, seg, lerp, pop, camAt, chairAt, Chair, ZM, HUNG, carY, snailY, hammerK, popUp } from "./story";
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
// (white heads, ink limbs and bright plain shirts, as in the pizza table Short)
const base = { pants: "#241726", boots: "#241726" };
const HAIRMAN: Outfit = { ...base, jacket: "#ff7a2e", hat: "hair", hair: "#8a4a22", quiff: true };
const DRIVER: Outfit = { ...base, jacket: "#22b3a2", hat: "hair", hair: "#43303c", long: true };
const CARETAKER: Outfit = { ...base, jacket: "#3f7de0", hat: "cap", cap: "#e2404a", hair: "#a89aa0", moustache: "#a89aa0", build: "stout" };
const ENG1: Outfit = { ...base, jacket: "#f3f0e8", tie: "#e2404a", hat: "hardhat", cap: "#f5c22e", hair: "#5e3626", moustache: "#5e3626" };
const ENG2: Outfit = { ...base, jacket: "#9a55e0", hat: "hardhat", cap: "#ff8a2e", hair: "#b8402e", build: "stout" };
const CROWD: Outfit[] = [
  { ...base, jacket: "#e63e4a", hat: "hair", hair: "#e8b040", long: true },
  { ...base, jacket: "#3a62c8", hat: "fedora", cap: "#8a6a4c", hair: "#5e3626", tie: "#f5c22e", moustache: "#5e3626" },
  { ...base, jacket: "#f5c22e", hat: "fedora", cap: "#5f6f86", hair: "#43303c", bow: "#e2404a", build: "stout" },
  { ...base, jacket: "#a45ce0", hat: "hair", hair: "#43303c", long: true },
  { ...base, jacket: "#7ac043", hat: "fedora", cap: "#a3565c", hair: "#c9c2cc", beard: "#efeaf0" },
  { ...base, jacket: "#f0569c", hat: "hair", hair: "#8a4a22" },
];
let wi = 1;
const W = (o: Outfit): Who => ({ i: wi, o, okey: "w" + wi++ });
const wHair = W(HAIRMAN), wDrv = W(DRIVER), wCare = W(CARETAKER), wE1 = W(ENG1), wE2 = W(ENG2), wCr = CROWD.map(W);
/** lobby mirror centres (x), the engineer's paper (top middle) */
export const LOBBY_M = [-2.98, -1.66, 1.66, 2.98];
export const PLAN_T: V3 = [SET_X.roof - 0.4, 1.12, -0.05];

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

/** a character and the mirror image behind the mirror plane zm: same place on screen, seen from the other side */
const pair = (cam: CamInfo, out: Stage, who: Who, x: number, z: number, fo: FrontOpts, f: number, zm: number, o: { scale?: number; y?: number; blob?: number; wide?: boolean } = {}, img = true) => {
  front(cam, out, who, x, z, fo, f, o);
  if (img) front(cam, out, who, x, 2 * zm - z, { ...fo, back: !fo.back }, f, { ...o, blob: 0.6 });
};
/** someone in the wheelchair: side, front or back view from the chair's heading, hands on the wheels unless given */
const rider = (cam: CamInfo, out: Stage, who: Who, c: Chair, f: number, fo: FrontOpts, arms: { l?: ArmCtl; r?: ArmCtl } = {}, zm?: number) => {
  const one = (z: number, yaw: number, sh: number) => {
    const fx = Math.sin(yaw), fz = Math.cos(yaw), tx = cam.pos.x - c.x, tz = cam.pos.z - z, tl = Math.hypot(tx, tz) || 1, lat = fx * cam.right.x + fz * cam.right.z, toward = (fx * tx + fz * tz) / tl;
    if (Math.abs(lat) > 0.8) {
      const ph = c.roll / 0.42 * 6.2832 * 0.5, hand: [number, number] = [Math.round(300 + (0.03 + 0.13 * Math.cos(ph)) / SU), Math.round(975 - (0.61 + 0.035 * Math.sin(ph)) / SU)];
      out.places.push(person(cam, who, c.x, 0, z, { side: true, mirror: lat < 0 }, {}, { mode: "sit", pose: 0.36, hand, expr: fo.expr, blink: lidAt(f / FPS, who.i) }));
    } else {
      const T = (s: number): V3 => [c.x + s * 0.34 * Math.cos(yaw), 0.63, z - s * 0.34 * Math.sin(yaw)], side = (s: number): 1 | -1 => ((T(s)[0] - c.x) * cam.right.x + (T(s)[2] - z) * cam.right.z > 0 ? 1 : -1);
      const g: { armL?: ArmCtl; armR?: ArmCtl } = {}; for (const s of [-1, 1]) { const sd = side(s), a = aim(cam, who, c.x, z, 0.03, T(s), sd, { bend: 0.35, front: false }, 1, 0.42); if (sd > 0) g.armR = arms.r ?? a; else g.armL = arms.l ?? a; }
      front(cam, out, who, c.x, z, { ...fo, ...g, mode: "chair", back: toward < 0 }, f, { y: 0.03, blob: 0 });
    }
    blob(out, c.x, 0, z, 1.5, sh);
  };
  one(c.z, c.yaw, 1); if (zm !== undefined) one(2 * zm - c.z, Math.PI - c.yaw, 0.6);
};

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
const fxCat = (p: Pen, blink: boolean, tail: number) => { // a cat sitting down, front view
  const c = "#8c86a4", d = "#6f6a8a";
  p.line([[395, 420], [455, 400], [470, 330 + 20 * tail], [440 + 12 * tail, 285]], c, 30);
  const B: [number, number][] = []; for (let i = 0; i < 40; i++) { const a = (i / 40) * 6.2832; B.push([300 + (118 + 16 * Math.sin(a)) * Math.cos(a), 350 + 112 * Math.sin(a)]); } p.poly(B, c, 13);
  p.ell(300, 385, 58, 66, "#cfc8d6", 0); for (const s of [-1, 1]) p.ell(300 + s * 48, 452, 36, 18, c, 10);
  for (const s of [-1, 1]) p.poly([[300 + s * 100, 150], [300 + s * 104, 58], [300 + s * 34, 108]], d, 12);
  p.ell(300, 180, 122, 98, c, 13); for (const s of [-1, 1]) { if (blink) p.arc(300 + s * 46, 172, 20, 12, 10, 170, 8); else { p.ell(300 + s * 46, 172, 23, 26, "#f2e6a8", 6); p.ell(300 + s * 46, 174, 7, 20, INK, 0); } p.stroke([[300 + s * 62, 206], [300 + s * 140, 198]], 4); p.stroke([[300 + s * 62, 216], [300 + s * 138, 222]], 4); }
  p.poly([[288, 200], [312, 200], [300, 213]], "#d98aa0", 5); p.arc(286, 214, 14, 11, 0, 170, 6); p.arc(314, 214, 14, 11, 10, 180, 6);
};

const fxSnail = (p: Pen, k: number) => { // crawling to the right, belly at y = 260
  const s = 10 * Math.sin(k * 6.2832);
  p.poly([[34 - s, 258], [70, 226], [190, 214], [262, 196], [276, 120], [308, 96], [346, 112], [352, 160], [330, 214], [300 + s, 258]], "#e9c886", 13);
  for (const [x, y] of [[300, 40], [348, 50]]) { p.stroke([[x + 8, 112], [x, y]], 11); p.dot(x, y, 17, INK); p.dot(x + 2, y - 1, 9, "#fbf8f0"); }
  p.ell(150, 140, 98, 92, "#c9655a", 13); p.stroke(Array.from({ length: 30 }, (_, i) => { const a = i * 0.42, r = 78 - i * 2.5; return [150 + r * Math.cos(a), 142 + r * Math.sin(a)] as [number, number]; }), 9); p.arc(326, 172, 16, 11, 10, 150, 8);
};
const snail = (out: Stage, f: number, x: number, y: number, z: number, s: number, rot = Math.PI / 2) => pushFx(out, `sn${Math.round(f / 2) % 12}`, 400, 300, (p) => fxSnail(p, (Math.round(f / 2) % 12) / 12), x, y, z, s * 1.333, s, false, rot);
const fxBanana = (p: Pen) => { for (const [a, b] of [[[150, 90], [40, 210]], [[150, 90], [262, 206]], [[150, 90], [120, 232]], [[150, 90], [196, 228]]] as [number, number][][]) p.line([a, [(a[0] + b[0]) / 2 + (b[0] - 150) * 0.24, (a[1] + b[1]) / 2 - 14], b], "#f5cf3e", 30); p.dot(150, 84, 20, INK); p.dot(150, 84, 11, "#8a6a34"); };
const fxStar = (p: Pen, k: number) => { const pts: [number, number][] = []; for (let i = 0; i < 16; i++) { const a = (i / 16) * 6.2832, r = i % 4 === 0 ? 190 * k : i % 2 === 0 ? 92 * k : 34 * k; pts.push([200 + r * Math.sin(a), 200 - r * Math.cos(a)]); } p.poly(pts, "#fffdf0", 7); };
const star = (out: Stage, f: number, a: number, n: number, x: number, y: number, z: number, s: number) => { if (f < a || f >= a + n) return; const u = (f - a) / n, k = q30(Math.sin(Math.PI * Math.min(1, u * 1.05 + 0.08))); if (k > 0.32) pushFx(out, `star${k}`, 400, 400, (p) => fxStar(p, k), x, y, z, s, s, false, 0.5 * u); };
/** a comb stroke: hand by the hair, moving back and forth */
const combArm = (f: number, still = false): ArmCtl => { const s = still ? 0.6 : Math.sin(f * 0.36); return { dx: 0.36 + 0.07 * s, dy: -0.78 - 0.09 * s, bend: 0.9, tool: "comb", front: true }; };
const sway = (f: number) => q30(0.5 * Math.sin(f * 0.36 + 0.8));
const HIP: ArmCtl = { dx: 0.02, dy: 0.62, bend: 1.15, tool: "none", front: false };

// ---------------- 1 + 10: today's elevator ----------------
const carShot = (f: number, cam: CamInfo, out: Stage) => {
  const zm = ZM.car;
  if (f < 500) {
    const turned = f >= 57, flop = f < 61 ? 0 : f < 71 ? q30(1.12 * pop(f, 61, 10)) : 1 + 0.05 * Math.sin((f - 71) * 0.7) * Math.exp(-(f - 71) / 7), hop = 0.05 * Math.sin(Math.PI * clamp01((f - 55) / 7));
    const fo: FrontOpts = { mode: "stand", back: !turned, expr: f < 57 ? (f > 26 && f < 44 ? "grin" : "smile_closed") : f < 66 ? "shock" : "neutral", quiff: [turned ? 0 : sway(f), Math.min(1.1, flop)], headTilt: turned ? 0 : 3 * Math.sin(f * 0.18) };
    if (turned) fo.armL = combArm(f, true); else fo.armR = combArm(f);
    pair(cam, out, wHair, -0.3, 0.1, fo, f, zm, { y: hop }); star(out, f, 20, 12, 0.6, 2.05, zm + 0.1, 0.5);
    return;
  }
  const c = chairAt(f), tap = seg(f, 1000, 1005) * (1 - seg(f, 1012, 1018)), turned = f >= 1009, knock = 0.03 * Math.max(0, Math.sin((f - 1004) * 1.5)) * tap;
  pair(cam, out, wHair, -0.46, -0.1, { mode: "stand", back: !turned, facing: turned ? 1 : 0, expr: turned ? (f < 1016 ? "shock" : "nervous") : "smile_closed", quiff: [turned ? 0.3 * Math.sin((f - 1009) * 0.8) * Math.exp(-(f - 1009) / 8) : sway(f), 0], ...(turned ? { armL: combArm(f, true) } : { armR: { ...combArm(f, f > 1003), dx: 0.3 } }), headTilt: turned ? 3 : 3 * Math.sin(f * 0.18) }, f, zm, { y: 0.04 * Math.sin(Math.PI * clamp01((f - 1008) / 6)) });
  const T: V3 = [lerp(c.x - 0.33, -0.21 + knock, tap), lerp(0.63, 0.98, tap), lerp(c.z, 0.0, tap)], l = tap > 0.01 ? aim(cam, wDrv, c.x, c.z, 0.03, T, -1, { bend: 0.2, front: true }, 1, 0.42) : undefined;
  rider(cam, out, wDrv, c, f, { expr: f < 1010 ? "smile" : f < 1014 ? "smile_closed" : "laugh", headTilt: -5 * seg(f, 996, 1006), facing: 0 }, { l }, zm);
};

// ---------------- 2: the tower with the slow elevator ----------------
const city = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.city, y = carY(f) + 0.08, late = f > 176;
  front(cam, out, wCr[1], X - 0.5, -3.95, { mode: "stand", expr: late ? "stern" : "neutral", armR: { dx: 0.12, dy: 0.1 + 0.03 * Math.sin(f * 0.5), bend: 0.8, front: true } }, f, { y, blob: 0, scale: 0.97 });
  front(cam, out, wCr[0], X + 0.03, -3.8, { mode: "stand", expr: "stern", look: late ? -1 : 0 }, f, { y, blob: 0, scale: 0.97 });
  front(cam, out, wCr[2], X + 0.53, -3.95, { mode: "stand", expr: late ? "pained" : "neutral", look: -1 }, f, { y, blob: 0, scale: 0.97 });
  snail(out, f, X - 1.32, snailY(f), -2.75, 0.6);
};

// ---------------- 3 + 5: the lobby ----------------
const lobby = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.lobby, zm = ZM.lobby;
  if (f < 280) { // the angry queue
    const tap = (i: number) => 0.022 * Math.max(0, Math.sin(f * 0.9 + i * 2));
    const watch: ArmCtl = { dx: 0.1, dy: -0.42 + 0.05 * Math.sin(f * 0.8), bend: 0.45, front: true }, fist = (s: number): ArmCtl => ({ dx: 0.3, dy: -0.6 + 0.12 * Math.sin(f * 0.9 + s), bend: 0.6, tool: "fist" });
    const L: [number, number, number, FrontOpts][] = [[1, -2.4, 0.9, { expr: "stern", armR: watch, look: 1 }], [4, -1.45, 1.25, { expr: "neutral" }], [2, -0.5, 0.95, { expr: "stern", armL: HIP, armR: fist(0) }], [0, 0.4, 1.3, { expr: "pained", armL: HIP, armR: HIP }], [5, 1.6, 0.95, { expr: "stern", armL: watch }], [3, 2.5, 1.3, { expr: "stern", armR: fist(2), armL: HIP }]];
    for (const [i, x, z, fo] of L) front(cam, out, wCr[i], X + 0.06 + x * 0.74, z, { mode: "stand", headTilt: 4 * Math.sin(f * 0.22 + i), ...fo }, f, { y: tap(i) });
    return;
  }
  const hk = hammerK(f), all = f >= 425;
  if (f < 432) pair(cam, out, wCare, X - 2.62, 0.42, { mode: "stand", expr: f < 356 ? "neutral" : "smile", facing: 1, ...(f < 358 ? { prop: ["hammer", hk] as ["hammer", number] } : { armR: HIP, armL: HIP }) }, f, zm, { wide: true });
  if (f >= HUNG - 3 && f < HUNG + 12) star(out, f, HUNG - 3, 14, X - 1.5, 1.9, 0.2, 1.5);
  for (const [a, y] of [[337, 1.05], [347, 1.05]]) lines(out, f, a, 7, X - 2.22, y, 0.35, 0.5);
  if (f >= 384 && f < 446) snail(out, f, X - 0.83, 2.35 + 0.016 * (f - 384), 0.2, 0.26);
  // everybody admires themselves
  if (f < 436) { front(cam, out, wCr[1], X - 0.12, 1.2, { mode: "stand", expr: f < 354 ? "stern" : "neutral", facing: -1, look: -1 }, f); front(cam, out, wCr[0], X - 0.72, 1.0, { mode: "stand", expr: f < 354 ? "stern" : "shock", facing: -1, look: -1, armL: HIP }, f); }
  if (all) {
    const s = (w: number, i = 0) => Math.sin(f * w + i), z = 1.0;
    pair(cam, out, wCr[1], X + 1.5, z, { mode: "stand", back: true, expr: "smile_closed", headTilt: 5 * s(0.16), armR: { dx: 0.24, dy: -0.72 + 0.03 * s(0.3), bend: 0.8, front: true } }, f, zm); // tips the hat
    pair(cam, out, wCr[2], X + 2.36, z + 0.12, { mode: "stand", back: true, expr: "grin", headTilt: -4 * s(0.13, 1), armL: { dx: 0.42, dy: -0.34 + 0.05 * s(0.4), bend: 1.0, tool: "fist" }, armR: { dx: 0.42, dy: -0.34 + 0.05 * s(0.4), bend: 1.0, tool: "fist" } }, f, zm); // flexes
    pair(cam, out, wCr[3], X + 3.2, z, { mode: "stand", back: true, expr: f % 40 < 24 ? "smile" : "wink", headTilt: 6 * s(0.12, 2), armL: { dx: 0.3, dy: -0.4 + 0.05 * s(0.35), bend: 0.8, front: true } }, f, zm);
    if (f > 486) { pair(cam, out, wCr[0], X - 1.52, z, { mode: "stand", back: true, expr: "smile_closed", headTilt: 5 * s(0.15), armR: { dx: 0.3, dy: -0.45 + 0.06 * s(0.35), bend: 0.8, front: true } }, f, zm); pair(cam, out, wCr[5], X - 2.45, z + 0.1, { mode: "stand", back: true, expr: "grin", headTilt: -5 * s(0.14), armL: { dx: 0.28, dy: -0.55 + 0.05 * s(0.4), bend: 0.8, front: true } }, f, zm); }
  }
};

// ---------------- 4: the engineers ----------------
const roof = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.roof, [px, py, pz] = PLAN_T, x = px, z = -0.42, t = Math.sin(f * 0.42);
  front(cam, out, wE1, x, z, { mode: "stand", expr: f < 292 ? "stern" : "shock", look: 0, armL: { dx: 0, dy: 0, hide: true }, armR: { dx: 0, dy: 0, hide: true }, headTilt: f < 292 ? 3 * Math.sin(f * 0.1) : -4 }, f);
  for (const s of [-1, 1] as const) armOver(out, cam, wE1, x, z, 0, [px + s * 0.36, py - 0.02, pz], s, INK);
  front(cam, out, wE2, X + 1.8, 0.05, { mode: "stand", expr: t > 0 ? "pained" : "stern", facing: -1, armL: { dx: 0.5, dy: 0.12 + 0.2 * t, bend: 0.3, tool: "spanner" }, armR: HIP }, f, { wide: true });
};

// ---------------- 6: only a story ----------------
const book = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.book, y = 0.852, up = popUp(f), sc = 0.19 * Math.max(0.05, up), sh = pop(f, 572, 9) * (f < 604 ? 1 : 0), fear = f >= 605;
  if (f >= 614) { const t = (f - 614) / 12; if (t < 1) for (const s of [-1, 1]) pushFx(out, `puff${q30(t)}`, 300, 300, (p) => fxPuff(p, t), X + 0.42 + s * (0.5 + 0.1 * t), 0.9, 0.5, 0.4, 0.4, true); return; }
  const arm = (s: number): ArmCtl => (fear ? { dx: 0.18, dy: -0.75, bend: 0.5, tool: "open" } : { dx: lerp(0.05, 0.42, sh), dy: lerp(0.9, 0.18 + 0.04 * Math.sin(f * 0.3 + s), sh), bend: 0.55, tool: "open" });
  const L: [Who, number, number][] = [[wE1, 0.17, 0.12], [wCare, 0.43, 0.2], [wCr[0], 0.7, 0.12]];
  L.forEach(([w, x, z], i) => { front(cam, out, w, X + x, z, { mode: "stand", expr: fear ? "shock" : f < 572 ? "smile" : i === 1 ? "neutral" : "nervous", headTilt: fear ? 0 : 6 * sh * (i - 1 || 0.6), armL: arm(-1), armR: arm(1), look: fear ? -1 : 0 }, f, { scale: sc, y: y + 0.006 * Math.abs(Math.sin(f * 0.25 + i)) }); });
  L.forEach(([, x, z], i) => question(out, f, 577 + i * 5, 603, X + x + 0.02, y + 0.43 + (i === 1 ? 0.02 : 0), z - 0.02, 0.12));
};

// ---------------- 7 + 8: the small elevator ----------------
const flat = (id: number, f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.flat, zm = ZM.flat, c = chairAt(f), img = c.z < 5 && f > 648;
  if (id === 7) {
    const hit = (f >= 716 && f < 728) || (f >= 736 && f < 745);
    rider(cam, out, wDrv, c, f, { expr: f < 700 ? "smile" : hit ? "shock" : f < 728 ? "neutral" : "stern", headTilt: 6 * (seg(f, 702, 714) - seg(f, 720, 728)) - 6 * (seg(f, 728, 735) - seg(f, 740, 749)) }, {}, img ? zm : undefined);
    if (f >= 716 && f < 723) lines(out, f, 716, 7, X - 0.5, 0.3, -1.12, 0.42); if (f >= 736 && f < 743) lines(out, f, 736, 7, X + 0.5, 0.3, -1.12, 0.42);
    return;
  }
  rider(cam, out, wDrv, c, f, { expr: f < 826 ? "smile" : f < 846 ? "neutral" : f < 868 ? "smile" : "smile_closed", look: f > 836 && f < 850 ? 1 : f >= 850 && f < 866 ? -1 : 0, headTilt: c.z > 0.2 ? 5 * Math.sin((c.z - 0.2) * 2.2) : 0 }, {}, zm);
  // what is behind her: a cat, a banana skin, somebody with hair
  const cat = (z: number, k: number) => { pushFx(out, `cat${f % 46 < 3}|${q30(0.5 + 0.5 * Math.sin(f * 0.12))}`, 600, 500, (p) => fxCat(p, f % 46 < 3, q30(0.5 + 0.5 * Math.sin(f * 0.12))), X + 0.36, 0.235, z, 0.6, 0.5); blob(out, X + 0.36, 0, z, 0.8, k); };
  if (f >= 800) for (const m of [0, 1]) { const Z = (z: number) => (m ? 2 * zm - z : z); cat(Z(1.05), m ? 0.6 : 0.9); pushFx(out, "ban", 300, 260, fxBanana, X - 0.42, 0.13, Z(2.05), 0.34, 0.295); }
  if (f >= 800) pair(cam, out, wHair, X + 1.12, 2.9, { mode: "stand", back: true, expr: f < 872 ? "smile_closed" : "shock", quiff: [sway(f), 0], armR: combArm(f) }, f, zm);
};

// ---------------- 9: a rear-view mirror ----------------
const fxRear = (p: Pen, f: number, light: number) => {
  const g = p.g, k = clamp01((f - 899) / 44), R = (x0: number, y0: number, x1: number, y1: number, r: number) => { const a: [number, number][] = []; for (const [cx, cy, s] of [[x1 - r, y0 + r, -90], [x1 - r, y1 - r, 0], [x0 + r, y1 - r, 90], [x0 + r, y0 + r, 180]]) for (let i = 0; i <= 8; i++) { const t = ((s + (i / 8) * 90) * Math.PI) / 180; a.push([cx + r * Math.cos(t), cy + r * Math.sin(t)]); } return a; };
  p.stroke([[600, 0], [600, 130]], 46); p.stroke([[600, 0], [600, 130]], 22, "#6f7180");
  p.poly(R(30, 90, 1170, 560, 150), "#3c3648", 16); const gl = R(66, 126, 1134, 524, 118);
  p.clip(gl, () => {
    const s = g.createLinearGradient(0, 120, 0, 330); s.addColorStop(0, "#4a4a9c"); s.addColorStop(1, "#8f78c0"); g.fillStyle = s; g.fillRect(0, 100, 1200, 260); g.fillStyle = "#5d6b78"; g.fillRect(0, 335, 1200, 220);
    for (let i = 0; i < 6; i++) { const w = 150 - i * 12; for (const sd of [-1, 1]) { const x = 790 + sd * (470 - i * 78) - w / 2, h = 215 - i * 32; g.fillStyle = ["#a06a70", "#b89a80", "#7f86a8"][i % 3]; g.fillRect(x, 345 - h, w, h); p.stroke([[x, 345], [x, 345 - h], [x + w, 345 - h], [x + w, 345]], 6); g.fillStyle = "#ffd98c"; for (const wx of [0.22, 0.6]) g.fillRect(x + wx * w, 345 - h * 0.72, w * 0.2, h * 0.24); } }
    g.fillStyle = "#77798c"; g.beginPath(); g.moveTo(770, 338); g.lineTo(810, 338); g.lineTo(1240, 560); g.lineTo(330, 560); g.fill(); p.stroke([[770, 338], [330, 560]], 6); p.stroke([[810, 338], [1240, 560]], 6);
    for (const sd of [-1, 1]) { const q = 0.55 + 0.6 * k, x = 790 + sd * 205 * q, y = 385 + 75 * q; p.poly([[x - 46 * q, y - 70 * q], [x + 46 * q, y - 70 * q], [x + 32 * q, y], [x - 32 * q, y]], "#c07a5c", 8); p.ell(x, y - 104 * q, 62 * q, 48 * q, "#6f9a62", 8); for (const [a, b] of [[-26, -116], [8, -134], [28, -98]]) p.dot(x + a * q, y + b * q, 9 * q, sd > 0 ? "#e2707a" : "#f0c050"); }
    g.save(); g.translate(790, 470); g.scale(0.27, 0.27); g.translate(-300, -462); fxCat(p, f % 46 < 3, 0.5); g.restore();
    g.save(); g.translate(330 - 330 * 1.0, 330 - 420 * 1.18); g.scale(1.18, 1.18); bodyFront(p, DRIVER, { mode: "chair", expr: f < 926 ? "smile" : "wink", light, seed: 3, ink: 7, headTilt: 4 * Math.sin(f * 0.12), look: f < 922 ? 1 : 0, armL: { dx: 0.1, dy: 0.9 }, armR: { dx: 0.1, dy: 0.9 } }); g.restore();
    g.fillStyle = "rgba(255,255,255,0.16)"; for (const [a, w] of [[620, 70], [730, 24]]) { g.beginPath(); g.moveTo(a + 90, 100); g.lineTo(a + 90 + w, 100); g.lineTo(a - 90 + w, 560); g.lineTo(a - 90, 560); g.fill(); }
  });
  p.poly(gl, null, 13);
};
const road = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.road, c = chairAt(f), l = light2D(cam, false);
  rider(cam, out, wDrv, c, f, { expr: "smile", headTilt: 4 * Math.sin(f * 0.12) });
  pushFx(out, `rear${f}`, 1200, 600, (p) => fxRear(p, f, l), X, 2.42 + 0.01 * Math.sin(f * 0.3), -1.6, 2.7, 1.35);
  star(out, f, 930, 12, X + 1.05, 2.68, -1.5, 0.55);
};

export const stage = (id: number, f: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  LNAME = SHOTS[id - 1].light; PXM = 960 / Math.tan((camAt(id, f).fov * Math.PI) / 360);
  findSun(cam, SUN);
  if (id === 1 || id === 10) carShot(f, cam, out); else if (id === 2) city(f, cam, out); else if (id === 3 || id === 5) lobby(f, cam, out);
  else if (id === 4) roof(f, cam, out); else if (id === 6) book(f, cam, out); else if (id === 9) road(f, cam, out); else flat(id, f, cam, out);
  return out;
};
