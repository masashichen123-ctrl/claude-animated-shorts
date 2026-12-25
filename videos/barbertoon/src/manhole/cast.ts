// The manhole cast as lit flat sprites in the 3D world (canvas pool, lit cards, contact blobs, blinks) + the staging of every shot.
import * as THREE from "three";
import { INK_U, Pen, bodyFront, bodySide, fxPuff, fxShadow, fxContact, Outfit, Expr, FrontOpts, SideOpts, ArmCtl, INK, SKIN } from "./toon";
import { FPS, SHOTS, C, V3, SET_X, clamp01, seg, lerp, pop, glide, camAt, LidPose, LR, SQ, SHOLE, HOLE2, SHAFT, SLAM, VALVE, DROP, JAM, FLOP, TIP, ROLL, STOP, LAND, TRI, A5F, roundLid, squareLid, ropeHand } from "./story";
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
const wU = W({ jacket: "#f0862e", hair: "#43303c", hat: "hardhat", cap: "#f5c22e" });
const wT = [W({ jacket: "#2fae7a", hair: "#b8402e", long: true }), W({ jacket: "#a45ce0", hair: "#c9c2cc", moustache: "#c9c2cc", build: "stout" })];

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


const fxNo = (p: Pen) => { for (const s of [-1, 1]) { p.stroke([[150 - s * 86, 64], [150 + s * 86, 236]], 58); } for (const s of [-1, 1]) p.stroke([[150 - s * 86, 64], [150 + s * 86, 236]], 34, "#e2404a"); };
/** double arrow over the whole card width; L = length in card units */
const fxArrow = (p: Pen, L: number, c: string) => { const a = 400 - L / 2, b = 400 + L / 2; const s = (w: number, col: string, g: number) => { p.stroke([[a + 34, 80], [b - 34, 80]], w, col); for (const [x, d] of [[a, 1], [b, -1]]) p.poly([[x - d * g, 80], [x + d * (62 + g * 0.4), 80 - 46 - g], [x + d * (62 + g * 0.4), 80 + 46 + g]], col, 0); }; s(50, INK, 13); s(24, c, 0); };
/** arrow of `len` metres centred on p, turned by rot, growing in from frame a */
const arrow = (out: Stage, f: number, a: number, b: number, p: V3, len: number, rot: number, c: string) => { const k = pop(f, a, 9) * (1 - seg(f, b - 5, b)); if (f < a || f >= b || k < 0.08) return; pushFx(out, "arr" + c + Math.round(len * 100), 800, 160, (q) => fxArrow(q, 760, c), p[0], p[1], p[2], (len * k * 800) / 760, 0.24 * Math.min(1, k * 1.2), false, rot); };
const fxDrop = (p: Pen) => p.poly([[50, 8], [72, 48], [76, 68], [62, 88], [50, 92], [38, 88], [24, 68], [28, 48]], "#bfe6ff", 9);
const sweat = (out: Stage, f: number, a: number, b: number, x: number, y: number, z: number) => { for (let i = 0; i < 4; i++) { const u = ((f - a + i * 6) % 24) / 24, s = i % 2 ? 1 : -1; if (f >= a + i * 6 && f < b) pushFx(out, "dropS", 100, 100, fxDrop, x + s * (0.24 + 0.2 * u), y + 0.24 * Math.sin(Math.PI * u * 0.9) , z, 0.12 * (1 - 0.6 * u), 0.12 * (1 - 0.6 * u), false, -s * 0.7); } };
/** cup of coffee */
const fxCup = (p: Pen) => { p.stroke([[150, 78], [186, 82], [184, 124], [148, 128]], 14); p.poly([[40, 58], [156, 58], [146, 160], [50, 160]], "#f6efe2", 12); p.poly([[45, 92], [151, 92], [148, 122], [48, 122]], "#d2574c", 0); };

// ---------------- 1, 3, 6: the street ----------------
/** where the hand touches the lid: top of its edge */
const topOf = (l: LidPose, r: number): V3 => [l.p[0], l.p[1] + r * Math.abs(Math.sin(l.tilt)) + 0.01, l.p[2] + r * Math.cos(l.tilt) * (l.tilt < 0 ? 1 : -1)];
const street = (id: number, f: number, cam: CamInfo, out: Stage) => {
  if (id !== 3) {
    // the red shirt beside the open round hole, one hand on the lid
    const x = -0.12, z = -0.82, L = roundLid(1, f), T = topOf(L, LR), off = seg(f, C.isnt - 6, C.isnt + 2);
    const expr: Expr = f < C.round - 2 ? "smile" : f < C.looks ? "neutral" : f < C.isnt - 2 ? "grin" : "stern";
    front(cam, out, wA, x, z, { mode: "stand", expr, look: f > C.looks && f < C.isnt ? 1 : 0, facing: 0, headTilt: 4 * Math.sin(f * 0.11), armL: f > C.looks - 4 && f < C.isnt ? { dx: 0.36, dy: 0.1 + 0.05 * Math.sin(f * 0.35), bend: 0.4, tool: "open" } : HIP, armR: HIDE }, f, { blob: 1 });
    armOver(out, cam, wA, x, z, 0, T, 1, INK); void off;
    question(out, f, C.round - 2, C.looks - 3, x + 0.02, 2.0, z, 0.34); lines(out, f, C.style - 2, 9, L.p[0], L.p[1], L.p[2] + 0.1, 1.35); lines(out, f, C.style + 10, 9, L.p[0], L.p[1], L.p[2] + 0.1, 1.2);
    if (f >= C.isnt - 1 && f < C.try1 + 6) { const k = pop(f, C.isnt - 1, 6) * (1 - seg(f, C.try1 - 2, C.try1 + 6)); if (k > 0.05) pushFx(out, "no", 300, 300, fxNo, L.p[0], L.p[1], L.p[2] + 0.2, 0.7 * k, 0.7 * k, false, 0.1 * Math.sin((f - C.isnt) * 0.8) * Math.exp(-(f - C.isnt) / 8)); }
    // the blue shirt with the square lid
    if (f > C.isnt) {
      const bx = SHOLE[0] + 0.0, bz = -1.0, S = squareLid(f), go = f >= DROP, wd = 0.3 * Math.cos(S.yaw), top: V3 = [S.p[0], S.p[1] + SQ + 0.01, S.p[2]];
      front(cam, out, wB, bx, bz, { mode: "stand", expr: f < C.wider ? "smile_closed" : f < C.lift ? "neutral" : f < C.drops ? "smile" : f < C.drops + 8 ? "shock" : "nervous", look: 0, headTilt: 4 * Math.sin(f * 0.12 + 1) + (go ? 5 : 0), armL: go ? SHRUG(seg(f, DROP, DROP + 6), f * 0.4) : HIDE, armR: go ? SHRUG(seg(f, DROP, DROP + 6), f * 0.4 + 1) : HIDE }, f);
      if (!go) for (const s of [-1, 1] as const) armOver(out, cam, wB, bx, bz, 0, [top[0] + s * wd, top[1], top[2] - s * 0.3 * Math.sin(S.yaw)], s, INK);
      const fc: V3 = [S.p[0], S.p[1], S.p[2] + 0.14]; arrow(out, f, C.wider - 2, C.side - 8, fc, 1.24, Math.PI / 4, "#f5c22e"); arrow(out, f, C.side - 6, C.lift - 6, fc, 0.86, 0, "#6fd0f0");
      lines(out, f, DROP + 5, 8, SHOLE[0], 0.1, 0.1, 1.5); puff(out, f, DROP + 4, SHOLE[0] - 0.55, 0.12, 0.3, 0.4, 12); puff(out, f, DROP + 4, SHOLE[0] + 0.55, 0.12, 0.3, 0.4, 12);
    }
    return;
  }
  const L = roundLid(3, f), roll = f >= ROLL && f < STOP + 6, g = L.p[0];
  const wx = f < ROLL ? 0 : lerp(0, HOLE2[0] + 0.62, seg(f, ROLL, STOP + 4)), z = f < TIP - 6 ? -0.98 : -0.98 + 0.14 * seg(f, TIP - 6, TIP), dist = Math.abs(wx);
  if (roll) {
    const hx = Math.max(0.08, wx - g - 0.22), v = { side: true, mirror: true, fs: 1 }, y = LR + Math.sqrt(LR * LR - (wx - hx - g) ** 2);
    const p = person(cam, wA, wx, 0, z, v, {}, { mode: "march", phase: q(0.25 + dist / ((-HOLE2[0] - 0.62) / 2), 48), stomp: 0.2, stride: 0.8, blink: lidAt(f / FPS, wA.i), expr: "grin", hand: [300 + hx / SU, 975 - y / SU] }); out.places.push(p); blob(out, wx, 0, z);
    for (let i = 0; i < 5; i++) puff(out, f, ROLL + 6 + i * 6, lidX(ROLL + 6 + i * 6) + 0.5, 0.08, -0.45, 0.26, 12);
  } else {
    const two = f < C.so + 6, jam = f >= JAM && f < FLOP, lift = f > C.weigh - 6 && f < C.carrying + 10, after = f >= STOP + 6, tip = f >= TIP - 6 && f < ROLL;
    const expr: Expr = after ? (f < LAND ? "smile" : "grin") : f < C.same ? "smile_closed" : f < C.so ? "smile" : f < JAM ? "neutral" : f < C.weigh - 6 ? "grin" : f < C.carrying ? "pained" : f < C.but - 2 ? "dazed" : "smile";
    const x = after ? wx : 0, sh = lift ? 0.012 * Math.sin(f * 1.9) : 0, hands: "rim" | "rope" | "tip" | "free" = f < C.fall - 6 ? "rim" : lift ? "rope" : tip ? "tip" : "free";
    const press = after && f < LAND - 2; // still pushing the lid over
    const up = after && f > LAND + 4 ? { dx: 0.42, dy: -0.35 + 0.05 * Math.sin(f * 0.4), bend: 0.4, tool: "open" } as Arm as ArmCtl : f > C.carrying + 9 && f < TIP - 6 ? SHRUG(seg(f, C.carrying + 9, C.carrying + 18) * (1 - seg(f, TIP - 12, TIP - 6)), f * 0.2) : jam || f < C.weigh - 6 ? HIP : REST;
    front(cam, out, wA, x + sh, z, { mode: "stand", expr, look: f > C.pounds && f < C.carrying ? 0 : 0, headTilt: 4 * Math.sin(f * 0.12) + (lift ? 5 * Math.sin(f * 0.9) : 0), armL: hands === "free" && !press ? up : HIDE, armR: hands === "free" ? up : HIDE }, f);
    if (press) { const t = topOf(L, LR); armOver(out, cam, wA, x, z, 0, [t[0] + 0.24, Math.max(0.55, t[1] - 0.06), t[2] + 0.02], -1, INK); }
    if (hands === "rim") { const t = topOf(L, LR), w = 0.2; for (const s of [-1, 1] as const) armOver(out, cam, wA, x, z, 0, [t[0] + s * w, t[1] - 0.045, t[2]], s, INK); }
    if (hands === "tip") { const t = topOf(L, LR); t[1] = Math.max(t[1], 0.1); const k = seg(f, TIP - 6, TIP - 1); for (const s of [-1, 1] as const) armOver(out, cam, wA, x, z, 0, mixV([x + s * 0.3, 0.75, z + 0.2], [t[0] + s * 0.16, Math.max(0.5, t[1]), t[2] - 0.0], k), s, INK); }
    if (hands === "rope") { const h = ropeHand(f); for (const s of [-1, 1] as const) armOver(out, cam, wA, x, z, 0, [h[0] + s * 0.03, h[1] - 0.05 * +(s > 0), h[2] + 0.02], s, INK); sweat(out, f, C.weigh, C.carrying + 8, x, 1.5, z + 0.1); }
    void two;
  }
  const rot = 2 * Math.PI * glide((f - C.same) / (C.so - 10 - C.same)); arrow(out, f, C.circle + 2, C.so - 6, [L.p[0], L.p[1], L.p[2] + 0.12], 0.97, -rot, "#f5c22e");
  lines(out, f, JAM, 9, 0, 0.12, 0.1, 1.7); puff(out, f, JAM, -0.5, 0.12, 0.2, 0.36, 11); puff(out, f, JAM, 0.5, 0.12, 0.2, 0.36, 11); for (const s of [-1, 1]) puff(out, f, FLOP + 8, s * 0.62, 0.1, 0.25, 0.42, 13);
  lines(out, f, LAND, 9, HOLE2[0], 0.1, 0.1, 1.9); for (const s of [-1, 1]) puff(out, f, LAND, HOLE2[0] + s * 0.62, 0.1, 0.25, 0.4, 13); lines(out, f, C.fits, 9, HOLE2[0], 0.2, 0.1, 1.5);
  // the second round hole's watcher: the blue shirt cheers
  if (f > C.but) front(cam, out, wB, HOLE2[0] - 0.62, -1.25, { mode: "stand", expr: f > LAND ? "grin" : "smile_closed", look: 1, headTilt: 4 * Math.sin(f * 0.13), armL: f > LAND ? clap(f) : HIP, armR: f > LAND ? clap(f) : REST }, f);
};
const lidX = (f: number) => roundLid(3, f).p[0];

// ---------------- 2, 5: under the street ----------------
const under = (id: number, f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.under, x = X + 0.55, z = -0.75, hit = f >= SLAM - 1, jump = hit && id === 2 ? 0.2 * Math.sin(Math.PI * clamp01((f - SLAM + 1) / 9)) : 0;
  if (id === 2) {
    const expr: Expr = f < C.somebody + 2 ? "whistle" : f < SLAM - 1 ? "neutral" : f < C.great - 6 ? "shock" : "stern";
    front(cam, out, wU, x, z, { mode: "stand", expr, look: f < C.somebody + 2 ? 1 : f < SLAM ? -1 : f < C.great - 6 ? -1 : 0, headTilt: hit ? (f < C.great - 6 ? 5 : 0) : 3 * Math.sin(f * 0.2), armL: hit ? SHRUG(1 - seg(f, C.great - 10, C.great - 2), f * 0.4) : HIP, armR: HIDE }, f, { y: jump, blob: 1 - jump });
    const v: V3 = [VALVE[0] + 0.12 * Math.sin(f * 0.12), VALVE[1] + 0.12 * Math.cos(f * 0.12), VALVE[2] + 0.05]; if (hit) armOver(out, cam, wU, x, z, jump, [x + 0.42, 1.0 + jump + 0.03 * Math.sin(f * 0.5), z + 0.1], 1, INK); else armOver(out, cam, wU, x, z, 0, v, 1, INK);
    lines(out, f, SLAM, 10, SHAFT[0], 0.35, SHAFT[2] + 0.2, 2.0); for (const s of [-1, 1]) { puff(out, f, SLAM, SHAFT[0] + s * 0.5, 0.15, SHAFT[2] + 0.3, 0.6, 16); puff(out, f, SLAM + 3, SHAFT[0] + s * 0.8, 0.12, SHAFT[2] + 0.35, 0.42, 14); }
  } else {
    const stay = f >= C.stay - 4 && f < C.down - 8, sip = seg(f, C.here - 2, C.here + 6);
    front(cam, out, wU, x, z, { mode: "stand", expr: f < C.stay - 4 ? "smile" : stay ? "stern" : f < C.here ? "smile_closed" : "grin", look: f < C.down - 8 ? -1 : 0, headTilt: 3 * Math.sin(f * 0.13), armL: HIDE, armR: HIDE }, f);
    armOver(out, cam, wU, x, z, 0, mixV([x - 0.34, 0.86, z + 0.15], [SHAFT[0] + 0.42, 1.78 + 0.03 * Math.sin(f * 0.6), z + 0.1], seg(f, C.stay - 8, C.stay) * (1 - seg(f, C.down - 12, C.down - 4))), -1, INK);
    const c: V3 = [x + 0.4, lerp(1.0, 1.12, sip), z + 0.15]; pushFx(out, "cup", 200, 180, fxCup, c[0] + 0.05, c[1] + 0.06, c[2] + 0.02, 0.24, 0.216); armOver(out, cam, wU, x, z, 0, c, 1, INK); for (let i = 0; i < 5; i++) puff(out, f, A5F + 14 + i * 22, c[0] + 0.05, c[1] + 0.28, c[2], 0.13, 16);
    lines(out, f, C.but2 + 6, 9, SHAFT[0], 3.2, SHAFT[2] + 0.2, 1.5); lines(out, f, C.there, 9, SHAFT[0], 3.2, SHAFT[2] + 0.2, 1.4);
  }
};

// ---------------- 4: the other town ----------------
const town = (f: number, cam: CamInfo, out: Stage) => {
  const X = SET_X.town, pt = seg(f, C.pointing - 6, C.pointing + 4), no = f < C.one - 6 ? Math.sin((f - C.no) * 0.45) : 0;
  front(cam, out, wT[0], X - 0.32, -1.4, { mode: "stand", expr: f < C.one - 6 ? "stern" : "smile", look: f < C.one - 6 ? 0 : 1, headTilt: f < C.one - 6 ? 7 * no : 3 * Math.sin(f * 0.12), armL: HIP, armR: f < C.used - 6 ? REST : { dx: 0.45, dy: lerp(0.6, 0.35, pt), bend: 0.2, tool: "open" } }, f);
  front(cam, out, wT[1], X + 1.25, -1.35, { mode: "stand", expr: f < C.one - 6 ? "neutral" : f < C.pointing ? "smile_closed" : "grin", look: f > C.pointing ? 1 : 0, headTilt: f < C.one - 6 ? -7 * no : 3 * Math.sin(f * 0.1 + 2), armL: f > C.pointing ? HIP : REST, armR: { dx: lerp(0.05, 0.55, pt), dy: lerp(1.0, 0.25, pt), bend: 0.15, tool: pt > 0.4 ? "open" : undefined } }, f);
  TRI.slice(1).forEach((x, i) => lines(out, f, C.used + i * 5, 9, x, 0.12, 0.2, 1.8));
};

export const stage = (id: number, f: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  LNAME = SHOTS[id - 1].light; PXM = 960 / Math.tan((camAt(id, f).fov * Math.PI) / 360);
  findSun(cam, SUN); { const c = camAt(id, f); FWD.set(c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]).normalize(); UPV.crossVectors(cam.right, FWD).normalize(); }
  if (id === 2 || id === 5) under(id, f, cam, out); else if (id === 4) town(f, cam, out); else street(id, f, cam, out);
  return out;
};
