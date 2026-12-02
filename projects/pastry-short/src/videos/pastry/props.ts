// The hero prop of "The War of the Bucket": the big oak bucket (ten flat oak staves, three iron bands, a rope handle on two lugs, dark inside
// with a water surface) and its golden twin, plus a rope. DynProps owns pools of them; world.ts poses them every frame from the Stage lists
// (buckets, ropes). Built from the shared Batch kit so they get the two-tone shading and the world ink outline like every other 3D prop.
import * as THREE from "three";
import { ctex, rng } from "./paint";
import { Batch, M4, col, texM, cached, rod, V, lam, rbox, glow } from "./build";
import { ironM } from "./kit";

export type BucketPose = { p: [number, number, number]; s: number; rx?: number; ry?: number; rz?: number; gold?: boolean; water?: boolean; rope?: boolean };
export type RopePose = { a: [number, number, number]; b: [number, number, number]; r?: number };

/** ten vertical oak staves: warm golden-brown planks with dark seams and grain; the gold twin is a polished golden bucket */
const staveTex = (gold: boolean) => ctex("staveTex" + (gold ? "G" : "O"), 512, 256, (g, r) => {
  const N = 10, w = 512 / N, base = gold ? ["#f6c640", "#f0b52e", "#ffd45a"] : ["#c8924e", "#b5803f", "#d4a05c", "#bd8848"];
  for (let i = 0; i < N; i++) {
    const c = base[i % base.length];
    const gr = g.createLinearGradient(i * w, 0, (i + 1) * w, 0);
    gr.addColorStop(0, c); gr.addColorStop(0.5, gold ? "#fff0a0" : "#dba868"); gr.addColorStop(1, c);
    g.fillStyle = gr; g.fillRect(i * w, 0, w + 1, 256);
    g.strokeStyle = gold ? "rgba(176,112,16,0.45)" : "rgba(94,56,24,0.5)"; g.lineWidth = 2.2;
    for (let k = 0; k < 5; k++) {
      const x0 = i * w + 6 + r() * (w - 12);
      g.beginPath(); g.moveTo(x0, 0);
      for (let y = 20; y <= 256; y += 24) g.lineTo(x0 + (r() - 0.5) * 6, y);
      g.stroke();
    }
    if (!gold && r() < 0.8) { g.fillStyle = "rgba(90,52,22,0.55)"; g.beginPath(); g.ellipse(i * w + w * (0.3 + 0.4 * r()), 40 + r() * 170, 4, 7, 0, 0, 6.3); g.fill(); }
    g.fillStyle = gold ? "#a06a10" : "#3a2010"; g.fillRect(i * w - 2, 0, 5, 256);
  }
});
const staveM = (gold: boolean) => lam("staveM" + gold, () => ({ map: staveTex(gold) }));
const innerM = () => col("#4a2c16", THREE.DoubleSide);
const waterM = () => glow("#5ab4f0", 0.95);
const bandM = (gold: boolean) => (gold ? col("#b87a14") : ironM("#32363e"));
/** radius of the bucket's wall at height y (0 .. 0.46): a bulging barrel, widest near the top */
const R_AT = (y: number) => 0.236 + 0.075 * Math.sin(Math.min(1, y / 0.46) * 1.35) + 0.012;

const bucketBody = (gold: boolean) => {
  const b = new Batch();
  const prof: [number, number][] = [];
  for (let i = 0; i <= 4; i++) { const y = 0.46 * (i / 4); prof.push([R_AT(y), y]); }
  const outer = new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(r, y)), 10);
  outer.deleteAttribute("normal"); // flat staves: every stave is its own plane, so the ink draws a line between them
  b.add(outer, staveM(gold));
  const inner = new THREE.LatheGeometry(prof.slice().reverse().map(([r, y]) => new THREE.Vector2(r - 0.026, y)), 12);
  b.add(inner, innerM());
  b.add(new THREE.CircleGeometry(0.22, 12).rotateX(-Math.PI / 2), innerM(), M4(0, 0.03, 0));
  b.add(new THREE.CircleGeometry(0.255, 12).rotateX(Math.PI / 2), staveM(gold), M4(0, 0.0, 0));
  // iron bands (smooth rings a little proud of the staves) and the rolled rim
  for (const y of [0.05, 0.215, 0.40]) {
    const r = R_AT(y) + 0.012;
    b.add(cached(`band${y}${r.toFixed(3)}`, () => new THREE.CylinderGeometry(r, r, 0.052, 20, 1, true)), bandM(gold), M4(0, y, 0));
  }
  b.add(cached("bucketRim", () => new THREE.TorusGeometry(R_AT(0.46) - 0.002, 0.014, 6, 20).rotateX(Math.PI / 2)), bandM(gold), M4(0, 0.462, 0));
  // two oak lugs with iron rings where the rope handle ties on
  for (const s of [-1, 1]) {
    b.add(rbox(0.05, 0.09, 0.08, 0.012), staveM(gold), M4(s * (R_AT(0.4) + 0.025), 0.4, 0));
    b.add(cached("lugRing", () => new THREE.TorusGeometry(0.03, 0.009, 5, 12).rotateY(Math.PI / 2)), bandM(gold), M4(s * (R_AT(0.4) + 0.05), 0.43, 0));
  }
  return b;
};
const ropeM = () => col("#d6b06c");
const handleGeo = () => cached("bucketHandle", () => {
  const c = new THREE.CatmullRomCurve3([V(-0.34, 0.43, 0), V(-0.27, 0.66, 0), V(0, 0.8, 0), V(0.27, 0.66, 0), V(0.34, 0.43, 0)]);
  return new THREE.TubeGeometry(c, 24, 0.017, 6);
});

export class DynProps {
  root = new THREE.Group();
  private buckets: { g: THREE.Group; water: THREE.Object3D; rope: THREE.Object3D }[] = [];
  private gold: { g: THREE.Group; water: THREE.Object3D; rope: THREE.Object3D }[] = [];
  private ropes: THREE.Mesh[] = [];
  private mk(gold: boolean) {
    const g = new THREE.Group();
    const bb = bucketBody(gold); bb.build(g, true);
    const wb = new Batch(); wb.add(new THREE.CircleGeometry(0.255, 16).rotateX(-Math.PI / 2), waterM(), M4(0, 0.385, 0)); const wg = new THREE.Group(); wb.build(wg, false); g.add(wg);
    const rb = new Batch(); rb.add(handleGeo(), gold ? col("#e8a820") : ropeM()); const rg = new THREE.Group(); rb.build(rg, true); g.add(rg);
    g.visible = false; this.root.add(g);
    return { g, water: wg, rope: rg };
  }
  private rope(i: number) {
    while (this.ropes.length <= i) { const m = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 6, 1), ropeM()); m.castShadow = true; m.visible = false; this.ropes.push(m); this.root.add(m); }
    return this.ropes[i];
  }
  apply(bs: BucketPose[], rs: RopePose[]) {
    let io = 0, ig = 0;
    for (const b of bs) {
      const pool = b.gold ? this.gold : this.buckets, i = b.gold ? ig++ : io++;
      while (pool.length <= i) pool.push(this.mk(!!b.gold));
      const e = pool[i];
      e.g.visible = true; e.g.position.set(...b.p); e.g.rotation.set(b.rx ?? 0, b.ry ?? 0, b.rz ?? 0, "YXZ"); e.g.scale.setScalar(b.s);
      e.water.visible = b.water !== false; e.rope.visible = b.rope !== false;
    }
    for (let i = io; i < this.buckets.length; i++) this.buckets[i].g.visible = false;
    for (let i = ig; i < this.gold.length; i++) this.gold[i].g.visible = false;
    const a = new THREE.Vector3(), c = new THREE.Vector3();
    rs.forEach((r, i) => {
      const m = this.rope(i); a.set(...r.a); c.set(...r.b);
      const len = a.distanceTo(c);
      m.visible = len > 0.01; m.position.copy(a).add(c).multiplyScalar(0.5);
      m.quaternion.setFromUnitVectors(V(0, 1, 0), c.clone().sub(a).normalize()); m.scale.set(r.r ?? 0.025, len, r.r ?? 0.025);
    });
    for (let i = rs.length; i < this.ropes.length; i++) this.ropes[i].visible = false;
  }
}
void texM; void rod; void rng;
