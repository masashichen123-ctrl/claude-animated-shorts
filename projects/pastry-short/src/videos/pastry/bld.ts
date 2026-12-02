// Building kit of "The Pastry War": gabled houses, crenellated fortress walls, round towers. Every builder adds to a Batch in a caller-given base matrix (so a whole town is portable) and uses the shared two-tone materials.
import * as THREE from "three";
import { rng } from "./paint";
import { Batch, M4, rbox, col, glow, cached } from "./build";
import { brickM, stoneM } from "./kit";

type Mat = THREE.Material;

/** matrix helper: base * local */
export const MB = (base: THREE.Matrix4, x: number, y: number, z: number, ry = 0, rz = 0, rx = 0, sc: [number, number, number] = [1, 1, 1]) => base.clone().multiply(M4(x, y, z, ry, rz, rx, sc));

const triGeo = (w: number, rh: number, d = 0) => cached(`gtri${w.toFixed(2)}_${rh.toFixed(2)}_${d}`, () => new THREE.ShapeGeometry(new THREE.Shape([new THREE.Vector2(-w / 2, 0), new THREE.Vector2(w / 2, 0), new THREE.Vector2(0, rh)])));
/** gabled roof over a w x d plan (ridge along x), eaves at y, rise rh; overhang o */
export const gable = (b: Batch, base: THREE.Matrix4, mat: Mat, y: number, w: number, d: number, rh: number, wallMat?: Mat, o = 0.35) => {
  const hd = d / 2 + o, ang = Math.atan2(rh, hd), half = Math.hypot(hd, rh);
  for (const sd of [-1, 1]) b.add(rbox(w + 2 * o, 0.2, half, 0.04), mat, MB(base, 0, y + rh / 2 + 0.02, sd * hd / 2, 0, 0, sd * ang));
  b.add(rbox(w + 2 * o + 0.1, 0.16, 0.3, 0.04), mat, MB(base, 0, y + rh + 0.02, 0));
  if (wallMat) for (const sd of [-1, 1]) b.add(triGeo(d, rh), wallMat, MB(base, sd * (w / 2 - 0.02), y, 0, sd * Math.PI / 2));
};
const doorGeo = () => cached("arched door", () => {
  const sh = new THREE.Shape(); sh.moveTo(-0.5, 0); sh.lineTo(0.5, 0); sh.lineTo(0.5, 1.6);
  for (let i = 0; i <= 10; i++) { const a = (i / 10) * Math.PI; sh.lineTo(0.5 * Math.cos(a), 1.6 + 0.5 * Math.sin(a)); }
  sh.lineTo(-0.5, 0);
  return new THREE.ShapeGeometry(sh, 4);
});
/** a gabled house of w x d x h at base matrix (front = +z): walls, roof, windows (lit panes with shutters), an arched door, a chimney */
export const house = (b: Batch, base: THREE.Matrix4, w: number, d: number, h: number, wall: Mat, roof: Mat, trim: Mat, seed: number, detail = true) => {
  const r = rng(seed * 13 + 5);
  b.add(rbox(w, h, d, 0.06, 2), wall, MB(base, 0, h / 2, 0));
  gable(b, base, roof, h, w, d, Math.min(d * 0.46, 2.6), wall);
  b.add(rbox(w + 0.1, 0.4, d + 0.1, 0.04), stoneM("#cdbfa4"), MB(base, 0, 0.2, 0));
  const fl = Math.max(1, Math.round(h / 2.7)), nw = Math.max(1, Math.round(w / 2.2));
  if (detail) {
    for (let f = 0; f < fl; f++) for (let k = 0; k < nw; k++) {
      const x = -w / 2 + (w * (k + 0.5)) / nw, y = (h * (f + 0.55)) / fl + (f === 0 ? 0.25 : 0);
      if (f === 0 && k === Math.floor(nw / 2)) continue;
      b.add(rbox(0.8, 1.2, 0.1, 0.03), trim, MB(base, x, y, d / 2 + 0.02));
      b.add(new THREE.PlaneGeometry(0.56, 0.96), glow(r() < 0.5 ? "#8fb0cc" : "#e8d8a0", 0.75), MB(base, x, y, d / 2 + 0.09));
      if (r() < 0.6) for (const sd of [-1, 1]) b.add(rbox(0.3, 1.2, 0.05, 0.01), col(["#2f6a58", "#2a4a78", "#7a3a2a"][Math.floor(r() * 3)]), MB(base, x + sd * 0.55, y, d / 2 + 0.07));
    }
    b.add(rbox(1.1, 1.9, 0.12, 0.03), trim, MB(base, 0, 0.95, d / 2 + 0.03));
    b.add(doorGeo(), col(["#6a4226", "#4a2f20", "#7a4a2a"][seed % 3]), MB(base, 0, 0.0, d / 2 + 0.1, 0, 0, 0, [0.9, 0.85, 1]));
  }
  if (r() > 0.4) b.add(rbox(0.6, 1.6, 0.6, 0.05), brickM("#9a4a36"), MB(base, w * 0.28, h + 1.0, -d * 0.15));
};
/** crenellated wall straight along x (length L) at base matrix, height H, thickness t, with a wall-walk and merlons */
export const wallRun = (b: Batch, base: THREE.Matrix4, L: number, H: number, mat: Mat, t = 0.9, merlons = true) => {
  b.add(rbox(L, H, t, 0.05, 2), mat, MB(base, 0, H / 2, 0));
  if (merlons) {
    const n = Math.max(2, Math.round(L / 0.9));
    for (let i = 0; i < n; i += 2) b.add(rbox((L / n) * 1.05, 0.55, t * 0.6, 0.04), mat, MB(base, -L / 2 + (L * (i + 0.5)) / n, H + 0.27, t * 0.18));
  }
};
/** a round wall tower with a conical roof */
export const roundTower = (b: Batch, base: THREE.Matrix4, r: number, H: number, wall: Mat, roof: Mat) => {
  b.add(cached(`rtw${r}_${H}`, () => new THREE.CylinderGeometry(r, r * 1.08, H, 14, 1, false)), wall, MB(base, 0, H / 2, 0));
  b.add(cached(`rtc${r}`, () => new THREE.CylinderGeometry(r * 1.18, r * 1.1, 0.5, 14)), wall, MB(base, 0, H + 0.1, 0));
  b.add(cached(`rtr${r}`, () => new THREE.ConeGeometry(r * 1.22, r * 1.9, 14)), roof, MB(base, 0, H + 0.35 + r * 0.95, 0));
};
