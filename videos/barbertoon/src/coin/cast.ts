// The coin cast as lit flat sprites in the 3D world (canvas pool, lit cards, contact blobs, blinks) + the staging of every shot.
import * as THREE from "three";
import { INK_U, Pen, bodyFront, bodySide, fxPuff, fxShadow, fxContact, Outfit, Expr, FrontOpts, SideOpts, ArmCtl, INK, SKIN } from "./toon";
import { FPS, SHOTS, C, V3, clamp01, seg, lerp, pop, camAt, CR, SS, PENNY, quarter, fingerAt, COUNT0, A2F, A3F, A4F, XP, XM, XN, TOPS, BOWL, LUMP, shopCoin, shopFile, TOPM, MR, GEAR, PR0, PR1, mintCoin, mintFile, crankAt, NSTOP, HIT, thiefX, newtonX } from "./story";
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
const wT = W({ jacket: "#8d62d6", hair: "#43303c", hat: "fedora", cap: "#3a3450", mask: true });
const wB = W({ jacket: "#3a7de0", hair: "#e8b040", long: true });
const wM = W({ jacket: "#2fae7a", hair: "#b8602e", moustache: "#b8602e", build: "stout" });
const wN = W({ jacket: "#a8623a", hair: "#d9d3de", long: true });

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
const no = (out: Stage, f: number, a: number, b: number, p: V3, s: number) => { if (f < a || f >= b) return; const k = pop(f, a, 6) * (1 - seg(f, b - 6, b)); if (k > 0.05) pushFx(out, "no", 300, 300, fxNo, p[0], p[1], p[2], s * k, s * k, false, 0.1 * Math.sin((f - a) * 0.8) * Math.exp(-(f - a) / 8)); };
/** a bar of silver */
const fxBar = (p: Pen) => { p.poly([[60, 120], [100, 70], [250, 70], [290, 120], [270, 210], [80, 210]], "#cfd6e4", 13); p.poly([[60, 120], [100, 70], [250, 70], [290, 120]], "#f2f5fa", 11); p.stroke([[110, 165], [180, 165]], 10, "#ffffff"); };
/** dashed ring: the size the coin used to be */
const fxRing = (p: Pen) => { for (let i = 0; i < 18; i++) { const a0 = (i / 18) * 6.2832, pt: [number, number][] = [0, 1, 2, 3].map((j) => [200 + 178 * Math.cos(a0 + j * 0.062), 200 + 178 * Math.sin(a0 + j * 0.062)]); p.stroke(pt, 19, INK); p.stroke(pt, 10, "#f5c22e"); } };
const fxExcl = (p: Pen) => { p.stroke([[100, 40], [100, 150]], 46, INK); p.stroke([[100, 40], [100, 150]], 28, "#f2c95c"); p.dot(100, 212, 25, INK); p.dot(100, 212, 16, "#f2c95c"); };
const excl = (out: Stage, f: number, a: number, b: number, x: number, y: number, z: number, s: number) => { if (f < a || f >= b) return; const k = pop(f, a, 6) * (1 - seg(f, b - 5, b)); if (k > 0.05) pushFx(out, "ex", 200, 260, fxExcl, x, y, z, s * k * 0.77, s * k, false, 0.1 * Math.sin(f * 0.5)); };
/** somebody seen from the side, walking (or running) at `v` with planted feet */
const walker = (out: Stage, cam: CamInfo, who: Who, x: number, z: number, left: boolean, dist: number, stride: number, f: number, expr: Expr, hand?: V3) => {
  const h: [number, number] | undefined = hand && [300 + Math.abs(hand[0] - x) / SU, 975 - hand[1] / SU];
  out.places.push(person(cam, who, x, 0, z, { side: true, mirror: left }, {}, { mode: "march", phase: q(0.25 + dist / (1.6 * stride), 48), stomp: 0.2, stride, blink: lidAt(f / FPS, who.i), expr, hand: h })); blob(out, x, 0, z);
};

// ---------------- 1, 5, 6: the street ----------------
const AX = -0.1, AZ = -0.86;
const street = (id: number, f: number, cam: CamInfo, out: Stage) => {
  const Q = quarter(id, f), top: V3 = [Q.p[0], Q.p[1] + CR + 0.03, Q.p[2]];
  if (id !== 5) {
    const catchIt = f >= C.thieves - 4, expr: Expr = f < C.tiny - 6 ? "smile" : f < C.grip - 6 ? "neutral" : f < C.nope - 1 ? "smile_closed" : f < C.they ? "stern" : catchIt ? "stern" : "neutral";
    front(cam, out, wA, AX, AZ, { mode: "stand", expr, look: f > C.stop ? 1 : 0, facing: 0, headTilt: 4 * Math.sin(f * 0.11), armL: f > C.grip - 6 && f < C.nope - 2 ? SHRUG(seg(f, C.grip - 6, C.grip + 2), f * 0.3) : HIP, armR: HIDE }, f);
    armOver(out, cam, wA, AX, AZ, 0, top, 1, INK);
    question(out, f, C.coins - 4, C.grip - 6, AX + 0.02, 1.93, AZ, 0.27); lines(out, f, C.tiny, 9, Q.p[0], Q.p[1] + 0.28, Q.p[2] + 0.55, 0.85); no(out, f, C.nope - 1, C.they + 6, [Q.p[0] - 0.02, Q.p[1], Q.p[2] + 0.62], 0.6);
    // the thief tiptoes in and is caught
    if (f > C.they - 14) {
      const x1 = 1.3, x0 = 3.5, k = seg(f, C.they - 14, C.thieves - 2), x = lerp(x0, x1, k), z = -0.95;
      if (f < C.thieves - 1) walker(out, cam, wT, x, z, true, x0 - x, 0.8 * ((x0 - x1) / 2.56), f, "grin", [x - 0.5, 1.02, z]);
      else front(cam, out, wT, x1, z, { mode: "stand", expr: f < C.thieves + 6 ? "shock" : "nervous", look: -1, headTilt: 5, armL: { dx: 0.4, dy: 0.42, bend: 0.3, tool: "open" }, armR: SHRUG(0.9, f * 0.4) }, f);
      excl(out, f, C.thieves - 1, A2F + 8, x1 + 0.02, 2.0, z, 0.36);
    }
    return;
  }
  // the penny: not worth it
  if (f < C.today + 26) {
    const z = -0.9, x0 = -3.25, go = C.rob - 4, P: V3 = [PENNY[0], PENNY[1] + CR * 0.785 + 0.01, PENNY[2]];
    if (f < go) { const nb = f >= C.nobody2 - 3, k = seg(f, C.nobody2 - 3, C.nobody2 + 5);
      front(cam, out, wT, x0, z, { mode: "stand", expr: f < C.smooth - 2 ? "grin" : nb ? "stern" : "neutral", look: nb ? 0 : 1, headTilt: 4 * Math.sin(f * 0.14), armL: nb ? SHRUG(k, f * 0.3) : HIP, armR: nb ? SHRUG(k, f * 0.3 + 1) : HIDE }, f);
      const an = -0.3 + 0.3 * Math.sin(f * 0.25), yw = 0.55 + 0.25 * seg(f, C.pennies - 4, C.smooth + 12), Rp = CR * 0.785 + 0.02, rim: V3 = [P[0] + Rp * Math.sin(an) * Math.cos(yw), PENNY[1] + Rp * Math.cos(an), P[2] - Rp * Math.sin(an) * Math.sin(yw)];
      if (!nb) armOver(out, cam, wT, x0, z, 0, rim, 1, INK); }
    else walker(out, cam, wT, x0 - 1.6 * (((f - go) / FPS) ** 2) / ((f - go) / FPS + 0.25), z, true, 1.6 * (((f - go) / FPS) ** 2) / ((f - go) / FPS + 0.25), 0.8, f, "neutral");
    lines(out, f, C.smooth, 9, PENNY[0], PENNY[1] + 0.2, PENNY[2] + 0.45, 0.7);
  }
  if (f > C.nobody2) {
    const cnt = f >= COUNT0, done = f >= C.wait - 6, T = cnt ? mixV(top, fingerAt(f), seg(f, COUNT0, COUNT0 + 10)) : top;
    const expr: Expr = f < C.no - 4 ? "smile" : f < C.but2 - 2 ? "stern" : f < C.all - 2 ? "smile_closed" : f < C.go - 28 ? "neutral" : f < C.go - 4 ? "dazed" : done ? "wink" : "smile";
    front(cam, out, wA, AX, AZ, { mode: "stand", expr, look: f > C.no && f < C.go - 6 ? 1 : 0, headTilt: 4 * Math.sin(f * 0.12) + (f > C.all && f < C.go - 6 ? 5 : 0), armL: f > C.go - 8 && !done ? { dx: 0.3, dy: 0.1 + 0.05 * Math.sin(f * 0.4), bend: 0.5, tool: "open" } : HIP, armR: HIDE }, f);
    armOver(out, cam, wA, AX, AZ, 0, T, 1, INK);
    { const a = C.no - 6, b = C.but2 - 2, k = pop(f, a, 8) * (1 - seg(f, b - 6, b)); if (f >= a && f < b && k > 0.05) pushFx(out, "bar", 350, 270, fxBar, 0.58, 1.42 + 0.01 * Math.sin(f * 0.2), -0.35, 0.6 * k, 0.463 * k); no(out, f, C.silver3 - 1, b, [0.58, 1.41, -0.28], 0.36); }
    lines(out, f, C.stayed, 9, Q.p[0] - 0.1, Q.p[1] + 0.28, Q.p[2] + 0.55, 0.85);
  }
};

// ---------------- 2: the workshop ----------------
const shop = (f: number, cam: CamInfo, out: Stage) => {
  const X = XP, c = shopCoin(f), tf = shopFile(f), x = X + lerp(-0.14, 0.38, seg(f, C.whole - 14, C.whole)), z = -0.78, hug = f >= LUMP - 5, roll = f > C.spent - 6 && f < C.spent + 14, bowl = f >= C.kept - 3 && f < C.shave2 - 8;
  const expr: Expr = f < C.silver - 4 ? "smile_closed" : f < C.shaved - 6 ? "grin" : f < C.edge + 6 ? "stern" : f < C.kept - 3 ? "smile_closed" : f < C.shave2 - 6 ? "grin" : f < LUMP ? "stern" : f < C.who ? "laugh" : f < C.nobody ? "smile_closed" : "grin";
  front(cam, out, wT, x, z, { mode: "stand", expr, look: f < C.shave2 ? 1 : 0, headTilt: 4 * Math.sin(f * 0.13) + (tf.k > 0.9 ? 2 * Math.sin(f * 1.35) : 0), armL: HIDE, armR: HIDE }, f, { blob: 0 });
  const h: V3 = [tf.p[0] - 0.25, tf.p[1] + 0.03, tf.p[2]], L: V3 = [BOWL[0], BOWL[1] + 0.22, BOWL[2]];
  if (hug) { const k = seg(f, LUMP - 5, LUMP + 2); for (const s of [-1, 1] as const) armOver(out, cam, wT, x, z, 0, [L[0] + s * lerp(0.4, 0.21, k), L[1], L[2] - 0.02], s, INK); }
  else {
    // left hand steadies the coin or waits on the bench, right hand has the file, pushes the coin off or pulls at the bowl
    const file = tf.k > 0.02 || f < C.spent, push: V3 = [Math.min(c.p[0], X + 0.72) - CR * c.s * 0.9, c.p[1] + 0.06, c.p[2]], bw: V3 = [BOWL[0] - 0.14, BOWL[1] + 0.11, BOWL[2]], rest: V3 = [x + 0.32, TOPS + 0.02, 0.1];
    const kP = seg(f, C.spent - 4, C.spent + 1) * (1 - seg(f, C.spent + 12, C.spent + 20)), kB = seg(f, C.kept - 6, C.kept + 3) * (1 - seg(f, C.shave2 - 12, C.shave2 - 6));
    let R: V3 = (file && kP < 0.01 && kB < 0.01) || (f > C.spent - 6 && f < C.spent + 6) ? h : mixV(rest, h, tf.k); R = mixV(R, push, kP); R = mixV(R, bw, kB); if (f > C.shave2 - 14 && f < C.shave2 - 2) R = mixV(R, h, seg(f, C.shave2 - 14, C.shave2 - 10)); if (f >= C.shave2 - 2) R = h;
    armOver(out, cam, wT, x, z, 0, R, 1, INK); armOver(out, cam, wT, x, z, 0, [x - 0.24, TOPS + 0.02, 0.12], -1, INK); void roll; void bowl;
  }
  lines(out, f, C.silver - 2, 9, c.p[0], c.p[1], 0.05, 0.95); lines(out, f, LUMP, 10, L[0], L[1], L[2] + 0.1, 0.95); lines(out, f, LUMP + 12, 9, L[0], L[1], L[2] + 0.1, 0.85); puff(out, f, LUMP, L[0], L[1], L[2] + 0.12, 0.6, 12);
  // the merchant
  if (f > C.edge - 6) {
    const mx = X + 1.38, mz = -0.8, got = f > C.spent + 12 && f < C.kept + 14 || f > C.whole + 12, nb = seg(f, C.nobody - 3, C.nobody + 5);
    front(cam, out, wB, mx, mz, { mode: "stand", expr: f < C.who - 4 ? "smile" : f < C.nobody - 3 ? "neutral" : "blank", look: f < C.nobody - 3 ? -1 : 0, headTilt: 5 * Math.sin(f * 0.12 + 1), armL: got && nb < 0.01 ? HIDE : nb > 0 ? SHRUG(nb, f * 0.3) : REST, armR: nb > 0 ? SHRUG(nb, f * 0.3 + 1) : HIP }, f, { blob: 0 });
    if (got && nb < 0.01) armOver(out, cam, wB, mx, mz, 0, [c.p[0] + 0.05, c.p[1] + CR * c.s + 0.012, c.p[2]], -1, INK);
    const a = C.slightly - 8, k = pop(f, a, 9) * (f > C.nobody - 8 ? 1 - seg(f, C.nobody - 8, C.nobody) : 1); if (f > a && k > 0.05) pushFx(out, "ring", 400, 400, fxRing, c.p[0], c.p[1], c.p[2] + 0.06, (2 * CR * SS * k * 200) / 178 + 0.02, (2 * CR * SS * k * 200) / 178 + 0.02, false, f * 0.01);
  }
};

// ---------------- 3: the mint ----------------
const mint = (f: number, cam: CamInfo, out: Stage) => {
  const X = XM, bust = f >= C.busted - 1, mx = X + 1.32, mz = -0.8, turn = f > PR0 - 14 && f < PR1 + 6;
  front(cam, out, wM, mx, mz, { mode: "stand", expr: f < C.clever - 2 ? "neutral" : f < C.pressed - 8 ? "wink" : f < PR1 ? "smile_closed" : f < C.gone ? "smile" : "stern", look: f > C.gone - 4 ? -1 : f > C.pressed - 8 ? -1 : 0, headTilt: 4 * Math.sin(f * 0.12), armL: HIDE, armR: HIP }, f, { blob: 0 });
  const a = crankAt(f), knob: V3 = [GEAR[0] - 0.17 * Math.sin(a), GEAR[1] + 0.17 * Math.cos(a), GEAR[2] + 0.14], idle: V3 = [mx - 0.34, TOPM + 0.02, 0.05], point: V3 = [mx - 0.55, 1.24, 0.05];
  let T = turn ? mixV(idle, knob, seg(f, PR0 - 14, PR0 - 4) * (1 - seg(f, PR1, PR1 + 6))) : idle; T = mixV(T, point, seg(f, C.gone - 2, C.gone + 6)); armOver(out, cam, wM, mx, mz, 0, T, -1, INK);
  question(out, f, A3F - 4, C.clever - 2, mx, 1.98, mz, 0.3); excl(out, f, C.clever - 1, C.pressed - 4, mx, 1.98, mz, 0.34);
  if (f > C.around - 16) {
    const x1 = X - 0.82, x0 = X - 2.7, a0 = C.around - 14, a1 = C.shave3 - 5, z = -0.8, xx = lerp(x0, x1, seg(f, a0, a1)), tf = mintFile(f);
    if (f < a1) walker(out, cam, wT, xx, z, false, xx - x0, 0.8 * ((x1 - x0) / 1.28 / 2) * 1.0, f, "grin");
    else {
      const sh = f >= C.gone - 1; front(cam, out, wT, x1, z, { mode: "stand", expr: !sh ? "stern" : bust ? "nervous" : "shock", look: sh ? 1 : 1, headTilt: 4 * Math.sin(f * 0.13), armL: bust ? { dx: 0.36, dy: -0.35 + 0.03 * Math.sin(f * 0.8), bend: 0.3, tool: "open" } : HIP, armR: bust ? { dx: 0.36, dy: -0.35 + 0.03 * Math.sin(f * 0.8 + 1), bend: 0.3, tool: "open" } : HIDE }, f, { blob: 0 });
      if (!bust) armOver(out, cam, wT, x1, z, 0, [tf.p[0] - 0.25, tf.p[1] + 0.03, tf.p[2]], 1, INK);
    }
  }
  const P = mintCoin(f); lines(out, f, PR1 + 1, 9, P.p[0], P.p[1], 0.1, 0.85); lines(out, f, C.gone, 9, P.p[0], P.p[1] + MR, 0.1, 0.6); excl(out, f, C.busted - 1, A4F + 6, X - 0.8, 2.0, -0.8, 0.36);
};

// ---------------- 4: London ----------------
const london = (f: number, cam: CamInfo, out: Stage) => {
  const z = -0.85, tx = thiefX(f), nx = newtonX(f), st = 1.3; if (f < C.isaac + 30) walker(out, cam, wT, tx, z - 0.05, false, tx - thiefX(A4F - 4), st, f, "nervous");
  for (let i = 0; i < 7; i++) puff(out, f, A4F + i * 7, thiefX(A4F + i * 7) - 0.35, 0.09, z + 0.1, 0.3, 12);
  if (f < NSTOP) { walker(out, cam, wN, nx, z, false, nx - newtonX(A4F - 4), st, f, "stern"); return; }
  const hit = f >= HIT, sq = hit ? 0.06 * Math.exp(-(f - HIT) / 4) * Math.cos((f - HIT) * 0.9) : 0;
  const expr: Expr = f < C.isaac - 2 ? "neutral" : f < C.yes - 3 ? "smile" : f < HIT - 1 ? "grin" : f < HIT + 9 ? "dazed" : "relief";
  front(cam, out, wN, XN, z, { mode: "stand", expr, look: f < C.isaac - 2 ? 1 : 0, headTilt: hit ? 9 * Math.exp(-(f - HIT) / 9) * Math.cos((f - HIT) * 0.6) : f > C.yes - 3 && f < C.yes + 14 ? 0 : 4 * Math.sin(f * 0.13), armL: HIP, armR: hit ? { dx: 0.16, dy: -0.42, bend: 0.9, tool: "open", front: true } : f > C.isaac - 4 ? { dx: 0.38, dy: -0.1 + 0.08 * Math.sin(f * 0.45), bend: 0.5, tool: "open" } : REST }, f, { y: -0.4 * Math.max(0, sq) });
  puff(out, f, Math.ceil(NSTOP), XN + 0.2, 0.09, z + 0.15, 0.4, 13); lines(out, f, C.isaac - 1, 9, XN, 1.42, z + 0.1, 1.2); lines(out, f, HIT, 9, XN, 1.78, z + 0.2, 0.75);
};

export const stage = (id: number, f: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [] };
  LNAME = SHOTS[id - 1].light; PXM = 960 / Math.tan((camAt(id, f).fov * Math.PI) / 360);
  findSun(cam, SUN); { const c = camAt(id, f); FWD.set(c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]).normalize(); UPV.crossVectors(cam.right, FWD).normalize(); }
  if (id === 2) shop(f, cam, out); else if (id === 3) mint(f, cam, out); else if (id === 4) london(f, cam, out); else street(id, f, cam, out);
  return out;
};
