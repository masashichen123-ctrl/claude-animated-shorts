// Medieval building kit of "The War of the Bucket": gabled houses, crenellated walls and gates, brick towers, the cathedral bell tower, hanging
// banners, tents. Every builder adds to a Batch in a caller-given base matrix (so a whole town is portable) and uses the shared two-tone materials.
import * as THREE from "three";
import { ctex, rng } from "./paint";
import * as P from "./paint";
import { Batch, M4, rb, rbox, col, texM, glow, cached, rod, V, shiny, unlit, woodM, lathe } from "./build";
import { brickM, plasterM, stoneM, slateM, ironM, gothicRing, gothicPts, wallZ } from "./kit";

type Mat = THREE.Material;
export const BOL_WALLS = ["#c4573b", "#b4513a", "#d26a40", "#a9482f", "#c9663f", "#e4b48a"];
export const BOL_ROOFS = ["#8d3a28", "#b4532f", "#9e4630", "#c86a40"];
export const MOD_WALLS = ["#efdcab", "#e8cf94", "#f2e6c6", "#e6c690", "#f4ead0"];
export const MOD_ROOFS = ["#2f9a8e", "#3aa89a", "#27857c", "#4cb8a8"];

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
/** a tall square brick tower: corbelled top, merlons, a pyramid roof, slit windows; lean = tilt about z (rad) */
export const brickTower = (b: Batch, base: THREE.Matrix4, w: number, H: number, wall: Mat, roof: Mat, lean = 0) => {
  const B = lean ? base.clone().multiply(M4(0, 0, 0, 0, lean)) : base;
  b.add(rbox(w, H, w, 0.06, 2), wall, MB(B, 0, H / 2, 0));
  b.add(rbox(w + 0.5, 0.7, w + 0.5, 0.05), wall, MB(B, 0, H + 0.1, 0));
  for (let i = 0; i < 6; i++) for (const sd of [-1, 1]) { b.add(rbox(0.5, 0.5, 0.45, 0.04), wall, MB(B, -w * 0.4 + i * (w * 0.16), H + 0.7, sd * (w / 2 + 0.2))); b.add(rbox(0.45, 0.5, 0.5, 0.04), wall, MB(B, sd * (w / 2 + 0.2), H + 0.7, -w * 0.4 + i * (w * 0.16))); }
  b.add(cached(`pyr${w}`, () => new THREE.ConeGeometry(w * 0.78, w * 1.5, 4)), roof, MB(B, 0, H + 0.4 + w * 0.7, 0, Math.PI / 4));
  for (let k = 1; k < 5; k++) for (const sd of [-1, 1]) {
    b.add(rbox(0.22, 1.0, 0.1, 0.02), glow("#1c1a2a", 0.4), MB(B, 0, (H * k) / 5.4, sd * (w / 2 + 0.01)));
    b.add(rbox(0.1, 1.0, 0.22, 0.02), glow("#1c1a2a", 0.4), MB(B, sd * (w / 2 + 0.01), (H * k) / 5.4, 0));
  }
  b.add(rbox(w + 0.12, 0.28, w + 0.12, 0.03), stoneM("#e8d8b8"), MB(B, 0, H * 0.55, 0));
};
/** pointed (gothic) arch cap above the spring line y = 0: outline points */
const archCap = (hw: number) => cached(`archcap${hw}`, () => {
  const pts: THREE.Vector2[] = [new THREE.Vector2(-hw, 0), new THREE.Vector2(hw, 0)];
  for (let i = 1; i <= 10; i++) { const a = (Math.PI / 3) * (i / 10); pts.push(new THREE.Vector2(-hw + 2 * hw * Math.cos(a), 2 * hw * Math.sin(a))); }
  for (let i = 9; i >= 1; i--) { const a = Math.PI - (Math.PI / 3) * (i / 10); pts.push(new THREE.Vector2(hw + 2 * hw * Math.cos(a), 2 * hw * Math.sin(a))); }
  return new THREE.ShapeGeometry(new THREE.Shape(pts), 4);
});
export const BUCKET_GOLD = "#f2b82a";
/** the cathedral bell tower (the Ghirlandina): cream stone shaft with bands and arched windows, a belfry with big pointed openings (window of the
 *  bucket at height winY when detail), an octagonal lantern, a teal spire with a golden bucket vane. Front = +z. */
export const bellTower = (b: Batch, base: THREE.Matrix4, w = 4.6, H = 20, detail = false, winY = 8.2) => {
  const stone = stoneM("#efe0b8"), band = stoneM("#d8c496"), dark = glow("#15131f", 0.5), tealRoof = slateM("#2f9a8e");
  const hw = w / 2;
  // shaft with a wide opening for the bucket's window at winY (front wall), solid elsewhere
  const WH = 3.4, WW = 1.15;
  if (detail) {
    b.add(rbox(w, winY - 0.1, w, 0.06, 2), stone, MB(base, 0, (winY - 0.1) / 2, 0));
    b.add(rbox(w, H - winY - WH + 0.1, w, 0.06, 2), stone, MB(base, 0, winY + WH + (H - winY - WH) / 2 - 0.05, 0));
    // the belfry storey between winY and winY + WH: 4 corner piers + back and side walls, open toward the front
    for (const sx of [-1, 1]) b.add(rbox(hw - WW, WH, 0.7, 0.04, 2), stone, MB(base, sx * (WW + (hw - WW) / 2), winY + WH / 2, hw - 0.35));
    b.add(rbox(w, WH, 0.6, 0.04, 2), stone, MB(base, 0, winY + WH / 2, -hw + 0.3));
    for (const sx of [-1, 1]) b.add(rbox(0.6, WH, w - 0.8, 0.04, 2), stone, MB(base, sx * (hw - 0.3), winY + WH / 2, 0));
    b.add(new THREE.PlaneGeometry(2 * WW, WH), dark, MB(base, 0, winY + WH / 2, -hw + 0.62));
    b.add(archCap(WW), dark, MB(base, 0, winY + WH, hw - 0.04));
    b.add(gothicRing(WW, WH, 0.28, 0.2), stoneM("#fff2d0"), MB(base, 0, winY, hw - 0.06));
    // the hook inside the arch (iron): a short beam and a hook
    b.add(rod(V(0, winY + WH + 0.8, hw - 0.5), V(0, winY + WH - 0.05, hw - 0.5), 0.05, 0.05, 6), ironM("#2c2e36"), base);
    b.add(cached("hookTor", () => new THREE.TorusGeometry(0.16, 0.04, 6, 12, Math.PI * 1.3).rotateZ(Math.PI * 0.35)), ironM("#2c2e36"), MB(base, 0, winY + WH - 0.28, hw - 0.5));
    // a wooden beam with a pulley jutting out above the window (for the haul)
    b.add(rbox(0.22, 0.22, 1.6, 0.03), woodM("#6a4a2a"), MB(base, 0, winY + WH + 0.5, hw + 0.7));
    b.add(cached("pulley", () => new THREE.CylinderGeometry(0.2, 0.2, 0.1, 12).rotateZ(Math.PI / 2)), ironM("#2c2e36"), MB(base, 0, winY + WH + 0.28, hw + 1.35));
  } else {
    b.add(rbox(w, H, w, 0.06, 2), stone, MB(base, 0, H / 2, 0));
    for (const sd of [-1, 1]) { b.add(archCap(0.7), dark, MB(base, 0, winY + 2.6, sd * (hw + 0.01), sd > 0 ? 0 : Math.PI)); b.add(rbox(1.4, 2.6, 0.08, 0.02), dark, MB(base, 0, winY + 1.3, sd * (hw + 0.01))); }
  }
  // stone bands + narrow arched windows up the shaft and on the side faces
  for (let y = 2.2; y < H; y += 2.6) b.add(rbox(w + 0.14, 0.24, w + 0.14, 0.03), band, MB(base, 0, y, 0));
  for (const y of [2.0, 4.8, 13.2, 15.6]) for (const sd of [-1, 1]) { if (y > winY - 1 && y < winY + WH + 0.5) continue; b.add(rbox(0.42, 1.2, 0.1, 0.02), dark, MB(base, 0, y + 0.6, sd * (hw + 0.02))); b.add(archCap(0.21), dark, MB(base, 0, y + 1.2, sd * (hw + 0.02), sd > 0 ? 0 : Math.PI)); }
  for (const sd of [-1, 1]) for (const y of [4.0, 13.4]) { b.add(rbox(0.1, 1.2, 0.42, 0.02), dark, MB(base, sd * (hw + 0.02), y + 0.6, 0)); }
  // belfry crown: a balcony ring, the octagonal lantern with big arches, the bell, the spire
  const yt = H;
  b.add(rbox(w + 0.9, 0.35, w + 0.9, 0.05), band, MB(base, 0, yt + 0.1, 0));
  for (let i = 0; i < 10; i++) for (const sd of [-1, 1]) { b.add(rbox(0.12, 0.8, 0.12, 0.02), band, MB(base, -w / 2 - 0.3 + i * ((w + 0.6) / 9), yt + 0.65, sd * (hw + 0.4))); b.add(rbox(0.12, 0.8, 0.12, 0.02), band, MB(base, sd * (hw + 0.4), yt + 0.65, -w / 2 - 0.3 + i * ((w + 0.6) / 9))); }
  b.add(cached(`lant${w}`, () => new THREE.CylinderGeometry(w * 0.42, w * 0.46, 4.4, 8)), stone, MB(base, 0, yt + 2.6, 0));
  for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2 + Math.PI / 8; b.add(rbox(0.9, 2.2, 0.1, 0.02), dark, MB(base, Math.sin(a) * w * 0.43, yt + 2.6, Math.cos(a) * w * 0.43, a)); }
  b.add(cached("bellL", () => new THREE.LatheGeometry([[0.0, 0.0], [0.3, 0.0], [0.34, 0.18], [0.22, 0.5], [0.14, 0.8], [0.04, 0.92]].map(([r, y]) => new THREE.Vector2(r, y)), 14)), shiny("#d9a83a", 80), MB(base, 0, yt + 2.2, 0, 0, 0, 0, [1.3, 1.3, 1.3]));
  b.add(cached(`spire${w}`, () => new THREE.ConeGeometry(w * 0.6, H * 0.42, 8)), tealRoof, MB(base, 0, yt + 4.8 + H * 0.21, 0, Math.PI / 8));
  b.add(rod(V(0, yt + 4.8 + H * 0.42, 0), V(0, yt + 4.8 + H * 0.42 + 1.6, 0), 0.06, 0.04, 5), ironM("#2c2e36"), base);
  b.add(cached("vaneB", () => new THREE.CylinderGeometry(0.5, 0.4, 0.8, 10)), shiny(BUCKET_GOLD, 80), MB(base, 0, yt + 4.8 + H * 0.42 + 2.0, 0));
  b.add(cached("vaneBr", () => new THREE.TorusGeometry(0.5, 0.06, 5, 12).rotateX(Math.PI / 2)), shiny("#e0a020", 80), MB(base, 0, yt + 4.8 + H * 0.42 + 2.4, 0));
  void wallZ; void gothicPts;
};
/** a striped round tent with a pennant: stripes in two colours */
const stripeTex = (a: string, c: string) => ctex(`tent${a}${c}`, 256, 64, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? c : a; g.fillRect((i * 256) / 8, 0, 256 / 8 + 1, 64); } });
export const tent = (b: Batch, base: THREE.Matrix4, r: number, a: string, c: string) => {
  const m = texM(`tentM${a}${c}`, () => stripeTex(a, c), { side: THREE.DoubleSide });
  b.add(cached(`tentb${r}`, () => new THREE.CylinderGeometry(r, r, r * 0.55, 16, 1, true)), m, MB(base, 0, r * 0.275, 0));
  b.add(cached(`tentc${r}`, () => new THREE.ConeGeometry(r * 1.06, r * 0.95, 16)), m, MB(base, 0, r * 0.55 + r * 0.475, 0));
  b.add(rbox(r * 0.5, r * 0.5, 0.05, 0.02), col("#2a1c1a"), MB(base, 0, r * 0.28, r * 0.995));
  b.add(rod(V(0, r * 1.5, 0), V(0, r * 1.5 + r * 0.7, 0), 0.04, 0.03, 5), woodM("#6a4a2a"), base);
};
/** hanging cloth banner on a wall facing +z at base matrix: red with a white cross or blue-green with a golden bucket */
const bannerTex = (kind: "red" | "teal") => ctex("bannerTex" + kind, 256, 512, (g) => {
  const base = kind === "red" ? "#d4322e" : "#1f9a8c";
  g.fillStyle = base; g.fillRect(0, 0, 256, 440);
  g.beginPath(); g.moveTo(0, 440); g.lineTo(128, 512); g.lineTo(256, 440); g.closePath(); g.fill();
  g.fillStyle = kind === "red" ? "#fffaf0" : "#f2b82a";
  if (kind === "red") { g.fillRect(104, 90, 48, 250); g.fillRect(50, 170, 156, 48); }
  else {
    g.beginPath(); g.moveTo(66, 150); g.lineTo(190, 150); g.lineTo(168, 300); g.lineTo(88, 300); g.closePath(); g.fill();
    g.strokeStyle = "#8a5a10"; g.lineWidth = 10; g.beginPath(); g.arc(128, 150, 62, Math.PI, Math.PI * 2); g.stroke();
    g.fillStyle = "#b87a14"; g.fillRect(70, 196, 116, 12); g.fillRect(82, 258, 92, 12);
  }
  g.strokeStyle = "#f2c44a"; g.lineWidth = 8; g.strokeRect(6, 6, 244, 436);
});
export const banner3D = (b: Batch, base: THREE.Matrix4, kind: "red" | "teal", w = 1.2, h = 2.4) => {
  const m = unlit("banner" + kind, () => bannerTex(kind));
  b.add(new THREE.PlaneGeometry(w, h), m, MB(base, 0, 0, 0.05));
  b.add(rod(V(-w / 2 - 0.1, h / 2 + 0.1, 0.05), V(w / 2 + 0.1, h / 2 + 0.1, 0.05), 0.04, 0.04, 5), woodM("#6a4a2a"), base);
};
void P; void lathe; void shiny; void plasterM; void brickM;
