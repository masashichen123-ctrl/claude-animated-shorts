// The popcorn cast as lit flat sprites in the 3D world (canvas pool, lit cards, contact blobs, blinks) + the staging of every shot.
import * as THREE from "three";
import { INK_U, Pen, bodyFront, bodySide, fxPuff, fxShadow, fxContact, Outfit, Expr, FrontOpts, SideOpts, ArmCtl, INK, SKIN } from "./toon";
import { FPS, SHOTS, C, V3, clamp01, seg, lerp, pop, camAt, feed, biting, bucket, AX, BX, BURST, BURST7, OX, OZ, QX, QZ, CTX, hold, guestX, bag2, HANG, cartX, CART0, CART1, STOPF, handle, ownerS, FLAG, CUST, bag5, coin5, LC, LS, LO, BM, BOX, coin6, LAND, A4F, XP, XS, XL } from "./story";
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
const wA = W({ jacket: "#e63e4a", hair: "#43303c" });
const wB = W({ jacket: "#3a7de0", hair: "#e8b040", long: true });
const wO = W({ jacket: "#8d62d6", hair: "#6b4a3a", moustache: "#6b4a3a", build: "stout" });
const wG = W({ jacket: "#2fae7a", hair: "#c8602e", long: true });
const wC = W({ jacket: "#3a7de0", hair: "#43303c" });
const wS = W({ jacket: "#f0a02c", hair: "#43303c", hat: "cap", cap: "#d2403c" });
const wD = W({ jacket: "#e63e4a", hair: "#8a4a2c" });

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




/** somebody seen from the side, walking (or running) at `v` with planted feet */
const walker = (out: Stage, cam: CamInfo, who: Who, x: number, z: number, left: boolean, dist: number, stride: number, f: number, expr: Expr, hand?: V3) => {
  const h: [number, number] | undefined = hand && [300 + Math.abs(hand[0] - x) / SU, 975 - hand[1] / SU];
  out.places.push(person(cam, who, x, 0, z, { side: true, mirror: left }, {}, { mode: "march", phase: q(0.25 + dist / (1.6 * stride), 48), stomp: 0.2, stride, blink: lidAt(f / FPS, who.i), expr, hand: h })); blob(out, x, 0, z);
};

const fxNo = (p: Pen) => { for (const s of [-1, 1]) p.stroke([[150 - s * 86, 64], [150 + s * 86, 236]], 58); for (const s of [-1, 1]) p.stroke([[150 - s * 86, 64], [150 + s * 86, 236]], 34, "#e2404a"); };
const no = (out: Stage, f: number, a: number, b: number, p: V3, s: number) => { if (f < a || f >= b) return; const k = pop(f, a, 6) * (1 - seg(f, b - 6, b)); if (k > 0.05) pushFx(out, "no", 300, 300, fxNo, p[0], p[1], p[2], s * k, s * k, false, 0.1 * Math.sin((f - a) * 0.8) * Math.exp(-(f - a) / 8)); };
const fxExcl = (p: Pen) => { p.stroke([[100, 40], [100, 150]], 46, INK); p.stroke([[100, 40], [100, 150]], 28, "#f2c95c"); p.dot(100, 212, 25, INK); p.dot(100, 212, 16, "#f2c95c"); };
const excl = (out: Stage, f: number, a: number, b: number, x: number, y: number, z: number, s: number) => { if (f < a || f >= b) return; const k = pop(f, a, 6) * (1 - seg(f, b - 5, b)); if (k > 0.05) pushFx(out, "ex", 200, 260, fxExcl, x, y, z, s * k * 0.77, s * k, false, 0.1 * Math.sin(f * 0.5)); };
const fxNote = (p: Pen) => { for (const [w, c] of [[30, INK], [15, "#f2c95c"]] as [number, string][]) { p.stroke([[78, 168], [78, 52], [164, 36], [164, 150]], w, c); p.dot(58, 172, w === 30 ? 37 : 28, c); p.dot(144, 154, w === 30 ? 37 : 28, c); } };
const fxHeart = (p: Pen) => { const pt: [number, number][] = Array.from({ length: 25 }, (_, i) => { const t = (i / 24) * 6.2832; return [100 + 4.6 * 16 * Math.sin(t) ** 3, 92 - 4.6 * (13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t))]; }); for (const [w, c] of [[34, INK], [16, "#e2404a"]] as [number, string][]) p.stroke(pt, w, c); for (let i = 0; i < 25; i++) p.stroke([pt[i], [100, 100]], 26, "#e2404a"); };
const crunch = (out: Stage, f: number, x: number, y: number, z: number, n: number, o = 0) => { const u = (((f + o) % n) + n) % n / n; if (u > 0.3 && u < 0.62) for (const s of [-1, 1]) { const k = 0.9 + 0.5 * (u - 0.3); pushFx(out, "cr" + s, 200, 200, (p) => { for (const a of [-0.5, 0, 0.5]) { const q0: [number, number][] = [[100 + s * 20 * Math.cos(a), 100 + 60 * Math.sin(a)], [100 + s * 74 * Math.cos(a), 100 + 90 * Math.sin(a)]]; p.stroke(q0, 24, INK); p.stroke(q0, 12, "#f2c95c"); } }, x + s * 0.36 * k, y, z, 0.24, 0.24); } };

// ---------------- 1, 7, 8: the cinema ----------------
const row = (cam: CamInfo, out: Stage, who: Who, x: number, y: number, z: number, expr: Expr, f: number, o: Partial<FrontOpts> = {}) => front(cam, out, who, x, z, { mode: "chair", expr, headTilt: 3 * Math.sin(f * 0.1 + x * 3), ...o }, f, { y, blob: 0 });
const cinema = (id: number, f: number, cam: CamInfo, out: Stage) => {
  const seven = id === 7, P = bucket(f, id), top: V3 = [P[0], P[1] + 0.39, P[2] + 0.04], bur = seven ? BURST7 : BURST, hit = f >= bur && f < bur + 26;
  // the rows behind (the old theater owner sits there too, at the end)
  row(cam, out, wG, -0.78, 0.24, -1.3, hit ? "shock" : "smile", f); row(cam, out, seven ? wO : wD, 0.02, 0.24, -1.3, seven ? (f < C.tried - 4 ? "neutral" : f < C.save ? "nervous" : "smile_closed") : hit ? "shock" : "smile_closed", f); row(cam, out, wS, 0.82, 0.24, -1.3, hit ? "shock" : "grin", f); row(cam, out, wC, -1.18, 0.48, -2.4, "smile", f); row(cam, out, wD, 1.22, 0.48, -2.4, "smile_closed", f); row(cam, out, wC, 0.42, 0.48, -2.4, "smile_closed", f);
  const pass = seven ? seg(f, C.pas - 2, C.corn + 14) : 0, steal = !seven && f > 18, ex = P[0] - AX - 0.02, mA: V3 = [AX, 1.17, 0.16], mB: V3 = [BX, 1.17, 0.16];
  const eA: Expr = f < 14 && !seven ? "smile" : !seven ? (f < C.because - 8 ? "neutral" : f < BURST ? "stern" : hit ? "shock" : "laugh") : f < C.tried ? "smile" : f < C.save ? "neutral" : f < C.pas - 6 ? "laugh" : f < C.corn + 6 ? "smile" : "wink";
  const eB: Expr = !seven ? (f < BURST ? (biting(f, 34, 6) ? "grin" : "smile") : hit ? "shock" : "laugh") : f < C.save ? "smile" : f < C.pas - 6 ? "laugh" : "grin";
  row(cam, out, wA, AX, 0, 0, eA, f, { look: !seven && f > 14 && f < BURST ? 1 : seven && f > C.pas - 8 ? 1 : 0, armL: HIDE, armR: HIDE }); row(cam, out, wB, BX, 0, 0, eB, f, { look: f > C.because || f < 8 ? -1 : 0, armL: HIDE, armR: HIDE });
  // A hugs the bucket, B keeps stealing; at the end the bucket changes laps
  const sL: V3 = [P[0] - 0.21, P[1] + 0.16, P[2] + 0.06], sR: V3 = [P[0] + 0.21, P[1] + 0.12, P[2] + 0.06];
  armOver(out, cam, wA, AX, 0, 0, mixV(sL, [AX - 0.2, 0.55, 0.12], seg(f, C.corn + 12, C.corn + 20)), -1, INK, 0.42); if (pass > 0.95) armOver(out, cam, wA, AX, 0, 0, mixV(sL, [AX + 0.24, 0.6, 0.12], seg(f, C.corn + 12, C.corn + 20)), 1, INK, 0.42); else armOver(out, cam, wA, AX, 0, 0, mixV(sR, [P[0] + 0.05, P[1] + 0.1, P[2] + 0.26], 0.5), 1, INK, 0.42);
  const lap: V3 = [BX + 0.2, 0.56, 0.12], ready = seven ? seg(f, C.pas - 12, C.pas) : 0;
  const fd = steal || (seven && f < C.pas - 12) ? feed(f, top, mB, 34, 6) : mixV(lap, top, seg(f, 6, 18)); armOver(out, cam, wB, BX, 0, 0, seven ? mixV(fd, [P[0] + 0.02, P[1] + 0.1, P[2] + 0.25], ready) : f < 18 ? mixV([BX - 0.2, 0.56, 0.12], feed(18, top, mB, 34, 6), seg(f, 2, 18)) : fd, -1, INK, 0.42);
  armOver(out, cam, wB, BX, 0, 0, mixV(lap, sR, ready), 1, INK, 0.42);
  if (!seven && f > 18) crunch(out, f, BX, 1.2, 0.2, 34, 6); lines(out, f, bur, 10, P[0], P[1] + 0.5, 0.35, 1.25); if (seven && f > C.save + 6) for (let i = 0; i < 3; i++) { const u = ((f - C.save - 6) / 34 + i / 3) % 1; pushFx(out, "heart", 200, 200, fxHeart, -0.9 + i * 0.95, 1.72 + 0.35 * u, -0.1, 0.2 * Math.sin(Math.PI * u) + 0.001, 0.2 * Math.sin(Math.PI * u) + 0.001, false, 0.2 * Math.sin(f * 0.2 + i)); }
  void ex; void mA;
};

// ---------------- 2, 4: the picture palace ----------------
const palace = (id: number, f: number, cam: CamInfo, out: Stage) => {
  const four = id === 4, X = XP;
  if (!four) {
    const angry = f >= C.nocr - 2, away = f >= C.some - 2; const mouth: V3 = [QX, 1.38, QZ + 0.14];
    front(cam, out, wO, OX, OZ, { mode: "stand", expr: !angry ? (f < C.fancy ? "smile" : f < C.silent ? "smile_closed" : "smile") : "stern", look: angry ? 1 : 0, headTilt: 5 * Math.sin(f * 0.1), armL: HIP, armR: angry ? HIDE : f > C.fancy - 8 && f < C.thick - 6 ? { dx: 0.36, dy: -0.18 + 0.04 * Math.sin(f * 0.3), bend: 0.3, tool: "open" } : HIP }, f);
    if (angry) armOver(out, cam, wO, OX, OZ, 0, [lerp(OX + 0.25, OX + 0.62, pop(f, C.nocr - 2, 7)), 1.22 + 0.02 * Math.sin(f * 0.9), OZ + 0.2], 1, INK);
    if (!away) {
      const eat = f > C.silent + 2 && f < C.nocr + 6; front(cam, out, wG, QX, QZ, { mode: "stand", expr: eat ? (biting(f, 22, 4) ? "grin" : "smile") : f >= C.nocr + 6 ? "nervous" : "smile", look: f > C.nocr + 6 ? -1 : 0, headTilt: 4 * Math.sin(f * 0.13), armL: HIDE, armR: HIDE }, f);
      const B = hold(QX, QZ); armOver(out, cam, wG, QX, QZ, 0, [B[0] - 0.05, B[1] + 0.08, B[2] + 0.1], 1, INK); armOver(out, cam, wG, QX, QZ, 0, eat ? feed(f, [B[0] - 0.02, B[1] + 0.27, B[2] + 0.06], mouth, 22, 4) : [B[0] - 0.1, B[1] + 0.12, B[2] + 0.09], -1, INK); if (eat) crunch(out, f, QX, 1.4, QZ + 0.2, 22, 4);
    }
    no(out, f, C.crunch - 2, C.some - 2, [QX + 0.08, 1.02, QZ + 0.45], 0.42); lines(out, f, C.fancy, 10, X, 1.35, -0.3, 1.9);
    {
      const gx = guestX(f), st = f >= C.leave + 4, B = bag2(f), let_ = seg(f, C.leave + 16, C.leave + 24);
      if (f >= C.some - 2 && !st) walker(out, cam, wG, gx, QZ, false, gx - QX, 2.13 / 2.5, f, "neutral", [gx + 0.22, 0.98, QZ]);
      if (st) { const E: Expr = f < C.leave + 18 ? "neutral" : f < C.coats ? "nervous" : "pained"; front(cam, out, wG, gx, QZ, { mode: "stand", expr: E, look: 1, headTilt: 4 * Math.sin(f * 0.12), armL: HIP, armR: HIDE }, f); armOver(out, cam, wG, gx, QZ, 0, mixV([B[0], B[1] + 0.1, B[2] + 0.12], [gx + 0.42, 0.88, 0.1], let_), 1, INK); }
      // the attendant hangs the bag up between the coats
      const ax = CTX + 0.42, az = -0.85, k = seg(f, C.leave + 18, C.leave + 23), back = seg(f, C.coats + 6, C.coats + 14); front(cam, out, wS, ax, az, { mode: "stand", expr: f < C.leave + 18 ? "smile" : f < C.coats ? "neutral" : "smile_closed", look: f < C.leave + 20 ? -1 : f < C.coats + 6 ? 1 : 0, armL: HIP, armR: HIDE, headTilt: 4 * Math.sin(f * 0.14) }, f, { blob: 0 });
      armOver(out, cam, wS, ax, az, 0, mixV(mixV([ax + 0.3, 0.92, -0.2], [B[0] + 0.02, B[1] + 0.14, B[2] + 0.12], k), [ax + 0.34, 0.92, -0.2], back), 1, INK); lines(out, f, C.coats + 4, 10, HANG[0], HANG[1] + 0.15, HANG[2] + 0.15, 0.75);
    }
    return;
  }
  // the film sings: nobody hears a thing
  for (let i = 0; i < 5; i++) { const u = ((f - C.sound + 4) / 40 + i / 5) % 1; if (f < C.sound + (i - 2) * 6) continue; const s = i % 2 ? 1 : -1; pushFx(out, "note", 200, 220, fxNote, X + s * (1.7 - 0.55 * u) + 0.1 * Math.sin(f * 0.15 + i), 1.4 + 1.5 * u, -3.4 + 2.2 * u, 0.42 * Math.sin(Math.PI * u) + 0.001, 0.46 * Math.sin(Math.PI * u) + 0.001, false, 0.2 * Math.sin(f * 0.2 + i)); }
  lines(out, f, C.sound, 10, X, 2.2, -4.0, 3.6);
  front(cam, out, wO, OX, OZ, { mode: "stand", expr: "smile_closed", look: 0, headTilt: 9 * Math.sin(f * 0.21), armL: HIP, armR: { dx: 0.32, dy: 0.1 + 0.12 * Math.sin(f * 0.42), bend: 0.4, tool: "open" } }, f);
  [[wG, QX, QZ, 20, 0], [wC, QX + 0.95, QZ - 0.1, 24, 9]].forEach(([w, x, z, n, o]) => { const who = w as Who, gx = x as number, gz = z as number, N = n as number, O = o as number, B = hold(gx, gz); front(cam, out, who, gx, gz, { mode: "stand", expr: biting(f, N, O) ? "grin" : "smile_closed", headTilt: 6 * Math.sin(f * 0.21), armL: HIDE, armR: HIDE }, f); armOver(out, cam, who, gx, gz, 0, [B[0] - 0.05, B[1] + 0.08, B[2] + 0.1], 1, INK); armOver(out, cam, who, gx, gz, 0, feed(f, [B[0] - 0.02, B[1] + 0.27, B[2] + 0.06], [gx, 1.38, gz + 0.14], N, O), -1, INK); crunch(out, f, gx, 1.4, gz + 0.2, N, O); });
};

// ---------------- 3, 5: the street ----------------
const street = (id: number, f: number, cam: CamInfo, out: Stage) => {
  const X = XS, cx = cartX(f), hd = handle(cx), sx = cx - 1.02, sz = 0.0;
  const seller = (expr: Expr, look: number, up = 0) => { front(cam, out, wS, sx, sz, { mode: "stand", expr, look, headTilt: 5 * Math.sin(f * 0.14), armL: up ? { dx: 0.36, dy: -0.28 + 0.06 * Math.sin(f * 0.5), bend: 0.3, tool: "open" } : HIP, armR: HIDE }, f); armOver(out, cam, wS, sx, sz, 0, hd, 1, INK); };
  if (id === 3) {
    const a = C.follow - 6, roll = f >= a && f < STOPF, d = cx - CART0;
    if (roll) walker(out, cam, wS, sx, sz, false, d, 3.1 / 3.2, f, "smile", hd); else seller(f < a ? (f < C.machines ? "smile" : "smile_closed") : "grin", 1, f > STOPF + 4 ? 1 : 0);
    // the crowd in front of the cart
    [[wG, 1.25, -0.4], [wC, 1.95, 0.05]].forEach(([w, o, z]) => { const x = CART0 + (o as number) + d * 1.0; if (f > a) walker(out, cam, w as Who, x, z as number, false, d, 3.1 / 3.2, f, "smile"); else front(cam, out, w as Who, x, z as number, { mode: "stand", expr: "smile", look: 1, armL: HIP, armR: HIP }, f); });
    if (f > C.follow) { const p = pop(f, STOPF + 2, 9); front(cam, out, wO, X - 0.62, -2.15, { mode: "stand", expr: f < STOPF + 2 ? "neutral" : f < STOPF + 20 ? "shock" : "stern", look: 1, armL: p > 0 ? SHRUG(p, f * 0.3) : HIP, armR: p > 0 ? SHRUG(p, f * 0.3 + 1) : HIP }, f); excl(out, f, STOPF + 2, A4F + 4, X - 0.62, 2.0, -2.1, 0.36); }
    lines(out, f, C.machines + 2, 10, cx, 1.15, 0.35, 1.2); puff(out, f, STOPF, cx - 0.12, 0.12, 0.45, 0.4, 12); puff(out, f, STOPF + 1, cx + 0.36, 0.1, 0.45, 0.3, 12); return;
  }
  // hard times
  const great = f > C.seller - 4; seller(f < C.money ? "neutral" : great ? (f < C.great - 4 ? "smile_closed" : "grin") : "smile", 1, great ? 1 : 0);
  const cz = 0.05, hasBag = f >= C.cost + 6, B = bag5(f), eC: Expr = f < C.money - 4 ? "neutral" : f < C.gone + 16 ? "pained" : f < C.cost ? "smile" : "smile_closed";
  const sh = seg(f, C.money - 4, C.money + 4) * (1 - seg(f, C.gone + 16, C.gone + 24)); front(cam, out, wG, CUST, cz, { mode: "stand", expr: hasBag && biting(f, 26, 0) && f > C.cost + 20 ? "grin" : eC, look: f > C.gone + 14 && f < C.cost + 6 ? -1 : 0, headTilt: 4 * Math.sin(f * 0.12), armR: sh > 0 ? SHRUG(sh, f * 0.3) : hasBag ? HIDE : REST, armL: sh > 0 && f < C.gone + 22 ? SHRUG(sh, f * 0.3 + 1) : f > C.gone + 14 ? HIDE : HIP }, f);
  if (f >= C.gone + 22) { const cn = coin5(f), rest: V3 = [CUST - 0.2, 1.03, 0.25], T = f < C.bag - 4 ? rest : f < C.bag + 14 ? mixV(rest, [cn[0], cn[1] - 0.03, cn[2]], Math.min(1, seg(f, C.bag - 4, C.bag))) : mixV([CART1 + 0.5, 0.89, 0.24], [B[0] + 0.03, B[1] + 0.1, B[2] + 0.1], seg(f, C.bag + 14, C.cost - 6)); armOver(out, cam, wG, CUST, cz, 0, T, -1, INK); }
  if (hasBag) { const k = seg(f, C.cost + 8, C.cost + 18); armOver(out, cam, wG, CUST, cz, 0, mixV([CUST + 0.24, 0.8, 0.2], feed(f, [B[0] + 0.02, B[1] + 0.28, B[2] + 0.06], [CUST, 1.38, cz + 0.16], 26), k), 1, INK); if (f > C.cost + 20) crunch(out, f, CUST, 1.4, cz + 0.2, 26); }
  [[wC, 0.72, -0.15, 0], [wD, 1.42, 0.0, 1]].forEach(([w, o, z, i]) => front(cam, out, w as Who, CUST + (o as number), z as number, { mode: "stand", expr: great ? "grin" : "smile", look: -1, headTilt: 4 * Math.sin(f * 0.12 + (i as number) * 2), armL: HIP, armR: great ? { dx: 0.36, dy: -0.28 + 0.06 * Math.sin(f * 0.5 + (i as number)), bend: 0.3, tool: "open" } : HIP }, f));
  if (great) for (let i = 0; i < 4; i++) { const u = ((f - C.seller) / 30 + i / 4) % 1; if (f < C.seller + i * 6) continue; pushFx(out, "coinfx", 200, 200, (p) => { p.dot(100, 100, 78, INK); p.dot(100, 100, 60, "#f2c23a"); p.dot(100, 100, 38, "#dca22c"); }, cx + (i - 1.5) * 0.3, 1.85 + 0.5 * u, 0.3, 0.17 * Math.sin(Math.PI * u) + 0.001, 0.17 * Math.sin(Math.PI * u) + 0.001); }
  const [ox, oz] = ownerS(f), wave = f >= C.so2 - 12, sad = f > C.theaters3 - 14; front(cam, out, wO, ox, oz, { mode: "stand", expr: !sad ? "nervous" : f < C.struggling ? "neutral" : f < C.whil ? "pained" : f < C.gave ? "stern" : f < C.gave + 14 ? "pained" : "smile", look: f > C.whil ? 1 : 0, headTilt: sad && f < C.whil ? 8 : 4 * Math.sin(f * 0.13), armL: wave ? HIDE : sad && f < C.whil ? SHRUG(seg(f, C.theaters3 - 10, C.theaters3), f * 0.2) : HIP, armR: sad && f < C.whil ? SHRUG(seg(f, C.theaters3 - 10, C.theaters3), f * 0.2 + 1) : HIP }, f);
  if (wave) { const F = FLAG(f); armOver(out, cam, wO, ox, oz, 0, [F[0], F[1] - 0.08, F[2] + 0.02], -1, INK); } puff(out, f, C.struggling + 1, X + 1.5, 3.1, -1.3, 0.5, 14);
};

// ---------------- 6: the lobby ----------------
const lobby = (f: number, cam: CamInfo, out: Stage) => {
  const cn = coin6(f), t = seg(f, C.rented + 6, C.rented + 14), z = -0.3, big = f >= C.then3 - 8;
  front(cam, out, wS, LS - 0.3, z, { mode: "stand", expr: f < C.spot ? "smile" : "grin", look: f < C.spot ? -1 : 0, headTilt: 5 * Math.sin(f * 0.14), armL: HIDE, armR: HIDE }, f); armOver(out, cam, wS, LS - 0.3, z, 0, [handle(LC)[0], 0.96, 0.2], 1, INK);
  armOver(out, cam, wS, LS - 0.3, z, 0, mixV(f < C.rented ? [cn[0] + 0.02, cn[1] - 0.05, cn[2] + 0.05] : [LS - 0.5, 1.12, -0.12], [LS - 0.6, 0.84, 0.0], t), -1, INK);
  if (f < C.then3 + 12) { front(cam, out, wO, LO - 0.2, z - 0.05, { mode: "stand", expr: f < C.rented + 8 ? "neutral" : f < C.spot + 6 ? "shock" : "smile_closed", look: 1, headTilt: 4 * Math.sin(f * 0.12), armL: HIP, armR: HIDE }, f); armOver(out, cam, wO, LO - 0.2, z - 0.05, 0, mixV([LO + 0.3, 1.02, -0.12], [LO + 0.16, 0.95, 0.0], seg(f, C.spot, C.spot + 10)), 1, INK); lines(out, f, C.rented + 9, 9, LO + 0.3, 1.1, 0.0, 0.7); lines(out, f, C.lobby, 10, LC, 1.2, 0.35, 1.3); if (!big) return; }
  const happy = f > LAND + 14, up: ArmCtl = { dx: 0.36, dy: -0.28 + 0.06 * Math.sin(f * 0.4), bend: 0.3, tool: "open" };
  front(cam, out, wO, BOX, -0.35, { mode: "stand", expr: f < LAND - 10 ? "smile" : !happy ? "shock" : "grin", look: happy ? 0 : 1, headTilt: 5 * Math.sin(f * 0.15), armL: f > LAND - 6 ? up : HIP, armR: f > LAND - 6 ? { ...up, dy: -0.28 + 0.06 * Math.sin(f * 0.4 + 1.5) } : HIP }, f);
  lines(out, f, LAND, 10, BM, 1.2, 0.35, 1.9); puff(out, f, LAND, BM - 0.62, 0.14, 0.3, 0.5, 13); puff(out, f, LAND + 1, BM + 0.62, 0.14, 0.3, 0.5, 13);
  [[wG, XL + 4.78, -0.15, 26, 0], [wC, XL + 5.44, -0.45, 30, 11]].forEach(([w, x, zz, n, o]) => { const who = w as Who, gx = x as number, gz = zz as number, N = n as number, O = o as number, B = hold(gx, gz); front(cam, out, who, gx, gz, { mode: "stand", expr: biting(f, N, O) ? "grin" : f > C.lights ? "smile_closed" : "smile", headTilt: 5 * Math.sin(f * 0.15 + O), armL: HIDE, armR: HIDE }, f); armOver(out, cam, who, gx, gz, 0, [B[0] - 0.05, B[1] + 0.08, B[2] + 0.1], 1, INK); armOver(out, cam, who, gx, gz, 0, feed(f, [B[0] - 0.02, B[1] + 0.27, B[2] + 0.06], [gx, 1.38, gz + 0.14], N, O), -1, INK); crunch(out, f, gx, 1.4, gz + 0.2, N, O); });
};

export const stage = (id: number, f: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  LNAME = SHOTS[id - 1].light; PXM = 960 / Math.tan((camAt(id, f).fov * Math.PI) / 360);
  findSun(cam, SUN); { const c = camAt(id, f); FWD.set(c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]).normalize(); UPV.crossVectors(cam.right, FWD).normalize(); }
  if (id === 2 || id === 4) palace(id, f, cam, out); else if (id === 3 || id === 5) street(id, f, cam, out); else if (id === 6) lobby(f, cam, out); else cinema(id, f, cam, out);
  return out;
};
