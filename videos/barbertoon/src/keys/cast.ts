// The keyboard cast as lit flat sprites in the 3D world (canvas pool, lit cards, contact blobs, blinks) + the staging of every shot.
import * as THREE from "three";
import { INK_U, Pen, bodyFront, bodySide, fxPuff, fxShadow, fxContact, Outfit, Expr, FrontOpts, SideOpts, ArmCtl, INK, SKIN } from "./toon";
import { FPS, SHOTS, C, V3, clamp01, seg, lerp, pop, camAt, Stage_, Mach, slotRC, keyAt, desk, deskKey, DHITS, TWHITS, typing, twKey, toW, ST, M2, M3, M4S, S2, S3, S4, H2, H3, H4, CRASH, FREE, L_QWE, BEEPS, SOUND, BOARD, PHONE, A5F, XP, XM, XL } from "./story";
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
const wI = W({ jacket: "#f0a02c", hair: "#6b4a3a", moustache: "#6b4a3a", build: "stout" });
const wO = W({ jacket: "#3a7de0", hair: "#c8602e" });
const wB = W({ jacket: "#8d62d6", hair: "#e8b040", long: true });
const wC = W({ jacket: "#2fae7a", hair: "#43303c", hat: "cap", cap: "#3f6fc4" });
const wD = W({ jacket: "#e63e4a", hair: "#8a4a2c", long: true });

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




const fxNo = (p: Pen) => { for (const s of [-1, 1]) p.stroke([[150 - s * 86, 64], [150 + s * 86, 236]], 58); for (const s of [-1, 1]) p.stroke([[150 - s * 86, 64], [150 + s * 86, 236]], 34, "#e2404a"); };
const no = (out: Stage, f: number, a: number, b: number, p: V3, s: number) => { if (f < a || f >= b) return; const k = pop(f, a, 6) * (1 - seg(f, b - 6, b)); if (k > 0.05) pushFx(out, "no", 300, 300, fxNo, p[0], p[1], p[2], s * k, s * k, false, 0.1 * Math.sin((f - a) * 0.8) * Math.exp(-(f - a) / 8)); };
const fxExcl = (p: Pen) => { p.stroke([[100, 40], [100, 150]], 46, INK); p.stroke([[100, 40], [100, 150]], 28, "#f2c95c"); p.dot(100, 212, 25, INK); p.dot(100, 212, 16, "#f2c95c"); };
const excl = (out: Stage, f: number, a: number, b: number, x: number, y: number, z: number, s: number) => { if (f < a || f >= b) return; const k = pop(f, a, 6) * (1 - seg(f, b - 5, b)); if (k > 0.05) pushFx(out, "ex", 200, 260, fxExcl, x, y, z, s * k * 0.77, s * k, false, 0.1 * Math.sin(f * 0.5)); };
/** one telegraph beep: a long or a short pill */
const fxDash = (p: Pen) => { p.stroke([[60, 50], [180, 50]], 62, INK); p.stroke([[60, 50], [180, 50]], 36, "#f2c95c"); };
const fxDot = (p: Pen) => { p.dot(50, 50, 32, INK); p.dot(50, 50, 19, "#f2c95c"); };

// ---------------- 1, 5, 6: the desk ----------------
const colD = (l: number) => slotRC(L_QWE[l])[0];
const deskScene = (id: number, f: number, cam: CamInfo, out: Stage) => {
  const five = id === 5, x = -0.44, z = -0.42, y = 0.1, at = (l: number): V3 => { const [u, v] = deskKey(l, f, five); return desk(u, v, 0.075); };
  const rest = (s: number): V3 => desk(s < 0 ? -0.72 : 0.02, 0.2, 0.09);
  if (!five) {
    const hop = f >= C.used - 4, chin = f > C.keyboards - 6 && f < C.used - 8;
    front(cam, out, wA, x, z, { mode: "stand", expr: f < 6 ? "smile" : f < C.used - 4 ? "neutral" : f < C.used + 10 ? "shock" : "smile_closed", look: f > 10 && f < C.used ? 1 : 0, headTilt: 5 * Math.sin(f * 0.1), armL: hop ? { dx: 0.38, dy: -0.3 + 0.04 * Math.sin(f * 0.8), bend: 0.3, tool: "open" } : HIDE, armR: hop ? { dx: 0.38, dy: -0.3 + 0.04 * Math.sin(f * 0.8 + 1), bend: 0.3, tool: "open" } : chin ? SHRUG(seg(f, C.keyboards - 6, C.keyboards + 4), f * 0.3) : HIDE }, f, { y, blob: 0 });
    if (!hop) armOver(out, cam, wA, x, z, y, rest(-1), -1, INK); if (!hop && !chin) armOver(out, cam, wA, x, z, y, rest(1), 1, INK);
    question(out, f, C.abc - 12, C.used - 4, x, 2.06, z, 0.3);
    return;
  }
  const ph = f > C.phone - 18 && f < C.top + 11, tw = f >= TWHITS[0].f - 8, busy = f > DHITS[0].f - 4 && f < C.jam + 14;
  const expr: Expr = f < C.no - 6 ? "smile" : f < C.nothing ? "smile_closed" : f < C.but3 - 2 ? "grin" : f < C.still - 2 ? "neutral" : f < C.top - 4 ? "smile" : f < C.spell ? "neutral" : f < C.typewriter + 6 ? "stern" : f < C.tryit - 6 ? "grin" : "wink";
  front(cam, out, wA, x, z, { mode: "stand", expr, look: ph ? 1 : tw && f < C.go ? 1 : 0, headTilt: 4 * Math.sin(f * 0.12) + (busy ? 1.5 * Math.sin(f * 1.1) : 0), armL: HIDE, armR: HIDE }, f, { y, blob: 0 });
  const go = seg(f, C.go - 2, C.go + 8); for (const s of [-1, 1] as const) {
    let T = typing(DHITS, s, f, at, colD, rest(s)); if (s === 1 && ph) { const P = PHONE(f); T = mixV(T, [P[0] - 0.02, P[1] - 0.25, P[2] + 0.04], Math.min(seg(f, C.phone - 17, C.phone - 11), 1 - seg(f, C.top + 3, C.top + 11))); }
    if (s === 1 && go > 0) T = mixV(T, [0.0, 1.36 + 0.02 * Math.sin(f * 0.5), 0.5], go); armOver(out, cam, wA, x, z, y, T, s, INK);
  }
  lines(out, f, C.typewriter + 16, 10, 0.44, 1.62, -0.5, 1.3); lines(out, f, C.phone + 4, 9, PHONE(f)[0], PHONE(f)[1], -0.05, 0.85); excl(out, f, C.typewriter + 14, C.tryit, x, 2.05, z, 0.32);
};

// ---------------- 2: the inventor's workshop ----------------
const mCol = (st: Stage_[], f: number) => (l: number) => keyAt(st, l, f)[0];
const mAt = (M: Mach, st: Stage_[], f: number) => (l: number): V3 => { const p = twKey(...keyAt(st, l, f)); return toW(M, [p[0], p[1] + 0.03, p[2]]); };
const shop = (f: number, cam: CamInfo, out: Stage) => {
  const X = XP, x = X - 0.68, z = -0.6, y = 0.1, jam = f >= CRASH && f < FREE + 4, hands = f > CRASH - 1 && f < C.stuck - 12, S = toW(M2, [ST[0], ST[1] - 0.1, ST[2] + 0.06]);
  const expr: Expr = f < C.inside - 6 ? "smile" : f < C.type - 4 ? "smile_closed" : f < CRASH ? "grin" : f < C.crashed + 24 ? "shock" : f < C.stuck + 22 ? "pained" : f < C.shuffled - 6 ? "neutral" : f < C.stop ? "wink" : "smile_closed";
  const up: ArmCtl = { dx: 0.36, dy: -0.32 + 0.04 * Math.sin(f * 0.9), bend: 0.3, tool: "open" };
  front(cam, out, wI, x, z, { mode: "stand", expr, look: f > C.typewriters ? 1 : 0, headTilt: 4 * Math.sin(f * 0.12) + (f > C.type && f < CRASH ? 2 * Math.sin(f * 1.4) : 0), armL: hands ? up : HIDE, armR: hands ? { ...up, dy: -0.32 + 0.04 * Math.sin(f * 0.9 + 1.4) } : HIDE }, f, { y, blob: 0 });
  if (!hands) for (const s of [-1, 1] as const) {
    let T = typing(H2, s, f, mAt(M2, S2, f), mCol(S2, f), toW(M2, [s < 0 ? -0.46 : -0.2, 0.27, 0.42]));
    if (jam) { const pull = 0.05 * Math.sin(f * 0.9) * seg(f, C.stuck - 6, C.stuck) * (1 - seg(f, C.stuck + 16, C.stuck + 22)), k = seg(f, C.stuck - 12, C.stuck - 3) * (1 - seg(f, C.so, C.so + 8)); T = mixV(T, [S[0] + s * 0.06 - 0.03 - pull, S[1] - 0.02, S[2]], k); }
    if (f >= C.stuck - 12 && f < C.stuck) T = mixV([x + s * 0.41, 1.41, z + 0.15], T, seg(f, C.stuck - 13, C.stuck - 3)); // the raised hands swing over
    armOver(out, cam, wI, x, z, y, T, s, INK);
  }
  lines(out, f, CRASH, 10, S[0], S[1] + 0.08, S[2] + 0.1, 1.1); puff(out, f, CRASH, S[0], S[1] + 0.05, S[2] + 0.1, 0.45, 12); lines(out, f, C.arm + 2, 8, S[0], S[1] + 0.1, S[2] + 0.05, 0.55); excl(out, f, CRASH, C.stuck - 8, x, 2.02, z, 0.32); question(out, f, C.so + 2, C.shuffled - 6, x, 2.02, z, 0.28); lines(out, f, C.shuffled + 16, 9, X + 0.3, 1.02, 0.5, 1.15);
};

// ---------------- 3: the telegraph office ----------------
const wire = (f: number, cam: CamInfo, out: Stage) => {
  const X = XM, x = X - 0.63, z = -0.6, y = 0.1, slow = f >= C.old - 4 && f < C.until + 6, fast = f >= C.until + 18;
  const expr: Expr = f < C.some - 4 ? "neutral" : f < C.telegraph - 6 ? "smile" : f < C.old - 4 ? "smile_closed" : f < C.slowed + 4 ? "nervous" : f < C.letters3 - 4 ? "dazed" : f < C.until + 4 ? "neutral" : fast ? "grin" : "smile";
  front(cam, out, wO, x, z, { mode: "stand", expr, look: f > C.some ? 1 : 0, headTilt: 4 * Math.sin(f * 0.13) + (fast ? 2 * Math.sin(f * 1.2) : 0), armL: HIDE, armR: HIDE }, f, { y, blob: 0 });
  for (const s of [-1, 1] as const) { const lost = seg(f, C.slowed - 4, C.slowed + 6) * (1 - seg(f, C.letters3 - 12, C.letters3 - 2)), T0 = typing(H3, s, f, mAt(M3, S3, f), mCol(S3, f), toW(M3, [s < 0 ? -0.46 : -0.16, 0.27, 0.42])), T = mixV(T0, toW(M3, [(s < 0 ? -0.32 : 0.02) + 0.1 * Math.sin(f * 0.35 + s), 0.34, 0.48]), lost); armOver(out, cam, wO, x, z, y, T, s, INK); }
  // the beeps fly up from the sounder; while the operator is slow they pile up over the head
  const head: V3 = [x, 2.02, z + 0.1], t0 = C.old - 14; let q0 = 0;
  for (const b of BEEPS) {
    if (f < b.f) continue; const wait = b.f >= t0 && b.f < C.until, slot = wait ? q0++ : -1, rel = C.until + 8 + slot * 3, u = (f - b.f) / 16; let P: V3, k = pop(f, b.f, 5);
    const S: V3 = [SOUND[0] + 0.08, SOUND[1] + 0.2, SOUND[2]], ear: V3 = [x - 0.22, 1.56, z + 0.12];
    if (!wait) { if (u >= 1) continue; P = [lerp(S[0], ear[0], u) - 0.1 * Math.sin(Math.PI * u), lerp(S[1], ear[1], u), lerp(S[2], ear[2], u)]; k *= 1 - seg(f, b.f + 12, b.f + 16); }
    else { if (slot > 11 || f > rel + 10) continue; const r = Math.floor(slot / 4), c = slot % 4, H1: V3 = [head[0] - 0.33 + c * 0.22, head[1] + r * 0.15 + 0.008 * Math.sin(f * 0.3 + slot), head[2]], g = seg(f, b.f, b.f + 18), d = seg(f, rel, rel + 10); P = mixV([lerp(S[0], H1[0], g) - 0.22 * Math.sin(Math.PI * g), lerp(S[1], H1[1], g), lerp(S[2], H1[2], g)], ear, d); k *= 1 - 0.95 * d; }
    if (k > 0.05) pushFx(out, b.dash ? "dash" : "dot", b.dash ? 240 : 100, 100, b.dash ? fxDash : fxDot, P[0], P[1], P[2], (b.dash ? 0.19 : 0.096) * k * 1.2, 0.115 * k, false, 0.1 * Math.sin(b.f));
  }
  lines(out, f, C.until + 18, 9, X + 0.3, 1.02, 0.5, 1.15); excl(out, f, C.until + 26, C.worked + 24, x, 2.02, z, 0.3);
};

// ---------------- 4: the street ----------------
const street = (f: number, cam: CamInfo, out: Stage) => {
  const X = XL, z = -0.62, y = 0.2, who = [wB, wC, wD];
  M4S.forEach((M, i) => { const px = X + [-1.12, 0, 1.12][i], see = i === 2 && f > C.new - 2, H = H4(i), rowsAt = mAt(M, S4, f), stop = see && f > C.new + 4 && f < C.late + 16;
    front(cam, out, who[i], px, z, { mode: "stand", expr: see ? (f < C.late - 4 ? "neutral" : "smile_closed") : (["smile", "grin", "smile_closed"] as Expr[])[i], look: see ? 1 : 0, headTilt: 4 * Math.sin(f * 0.13 + i * 2) + (stop ? 0 : 1.5 * Math.sin(f * 1.1 + i)), armL: HIDE, armR: HIDE }, f, { y, blob: 0 });
    for (const s of [-1, 1] as const) armOver(out, cam, who[i], px, z, y, typing(H, s, f, rowsAt, colD, toW(M, [s * 0.25, 0.27, 0.42])), s, INK); });
  // the inventor with yet another layout
  const B = BOARD(f), ix = X + 2.5, iz = -0.7, late = f >= C.late - 2;
  front(cam, out, wI, ix, iz, { mode: "stand", expr: f < C.even + 6 ? "smile" : !late ? "grin" : f < C.late + 6 ? "shock" : "pained", look: late ? 0 : f > C.new - 4 ? -1 : 0, headTilt: late ? 7 : 5 * Math.sin(f * 0.15), armL: HIDE, armR: HIDE }, f);
  for (const s of [-1, 1] as const) armOver(out, cam, wI, ix, iz, 0, [B.p[0] + s * 0.42, B.p[1] - 0.03, B.p[2] + 0.02], s, INK);
  no(out, f, C.too - 1, A5F + 6, [B.p[0], B.p[1], B.p[2] + 0.25], 0.42);
};

export const stage = (id: number, f: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  LNAME = SHOTS[id - 1].light; PXM = 960 / Math.tan((camAt(id, f).fov * Math.PI) / 360);
  findSun(cam, SUN); { const c = camAt(id, f); FWD.set(c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]).normalize(); UPV.crossVectors(cam.right, FWD).normalize(); }
  if (id === 2) shop(f, cam, out); else if (id === 3) wire(f, cam, out); else if (id === 4) street(f, cam, out); else deskScene(id, f, cam, out);
  return out;
};
