// The two far-away sets of "The Great Moon Hoax" (owner: sets): the CAPE OF GOOD HOPE hilltop at golden hour (the white domed observatory with a
// columned portico, palms, a savanna, a flat-topped mountain, the giant brass telescope as long as a ship on a timber scaffold with hoisting
// ropes) and the LUNAR landscape seen through the eyepiece (crystals, giant flowers, mushrooms, craters, Earth in the sky) with a plain cratered
// twin for the moment Herschel looks through his own telescope.
import * as THREE from "three";
import * as P from "./paint";
import { ctex, rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, V, shiny, woodM, SetRig, hillRing, addVeg } from "./build";
import { stoneM, plasterM, slateM, ironM } from "./kit";
import { groundVC, lerpC, sst, vnoise, rock, rockM, palm, acacia, moon, stars, crystals, flower, mushroom, crater, tufts } from "./flora";
import { SPOT } from "./story";

// ---------------------------------------------------------------------------------------------------------------------------
// the Cape
// ---------------------------------------------------------------------------------------------------------------------------
export const capeY = (x: number, z: number) => {
  const d = Math.hypot(x - 4, z + 10), fall = -0.016 * Math.max(0, d - 62) ** 1.25;
  return 0.22 * (vnoise(x * 0.07, z * 0.07, 3) - 0.5) * sst(30, 60, d) + 0.1 * (vnoise(x * 0.4, z * 0.4, 4) - 0.5) + fall;
};
export const TELE = { A: V(...SPOT.TELE_A), B: V(...SPOT.TELE_B) };
export const telePt = (t: number) => TELE.A.clone().lerp(TELE.B, t);
export const buildCape = (): SetRig => {
  const group = new THREE.Group(); group.name = "cape";
  const b = new Batch(), r = rng(13);
  // savanna ground: golden dry grass, green patches, a dusty path from the observatory door to the front
  groundVC(group, -150, 150, -200, 60, capeY, (x, z, y) => {
    const n = Math.sin(x * 0.22) * Math.cos(z * 0.17), path = sst(2.4, 1.2, Math.abs(x + 14)) * sst(-12, -4, z) * (1 - sst(12, 30, z));
    const gold = lerpC("#6a9a3a", "#58883a", 0.5 + 0.5 * n), green = lerpC("#3f8a48", "#36783f", 0.5 + 0.5 * n);
    const gr = gold.clone().lerp(green, sst(0.2, 0.9, vnoise(x * 0.05, z * 0.05, 8)) * 0.75).lerp(new THREE.Color("#a8a040"), sst(0.62, 0.9, vnoise(x * 0.04, z * 0.04, 15)) * 0.4);
    void y; return gr.lerp(new THREE.Color("#b58a58"), path);
  }, 2, 7);
  tufts(b, 0, 4, 4, 40, 90, 6, capeY, 1.2, ["#8a8a3c", "#a89a48", "#6a8a38"]);
  // ---- the observatory: white domed building, columned portico, terracotta side pavilions ----
  const OX = -14, OZ = -20, W = 14, Dp = 12, Hh = 6.6, wall = plasterM("#cdbb98"), trim = col("#e2d6b8"), roof = slateM("#c8603a");
  b.add(rbox(W, Hh, Dp, 0.12, 2), wall, M4(OX, Hh / 2, OZ));
  b.add(rbox(W + 0.6, 0.5, Dp + 0.6, 0.08), trim, M4(OX, Hh + 0.1, OZ)); b.add(rbox(W + 1, 0.3, Dp + 1, 0.06), stoneM("#b8aa8a"), M4(OX, 0.15, OZ));
  for (const s of [-1, 1]) { b.add(rbox(4.4, 4.6, 8, 0.12, 2), wall, M4(OX + s * (W / 2 + 2.0), 2.3, OZ + 1.4)); b.add(cached("pavRoof", () => new THREE.ConeGeometry(3.6, 2.2, 4)), roof, M4(OX + s * (W / 2 + 2.0), 5.7, OZ + 1.4, Math.PI / 4)); }
  // portico: six columns, a pediment, steps
  const fz = OZ + Dp / 2 + 1.8;
  b.add(rbox(10.4, 0.5, 2.6, 0.05), stoneM("#b8aa8a"), M4(OX, 0.5, fz - 0.4));
  for (let k = 0; k < 6; k++) { const x = OX - 4.6 + k * 1.84; b.add(cached("col", () => new THREE.CylinderGeometry(0.38, 0.44, 5.0, 12)), col("#e2d6b8"), M4(x, 3.3, fz)); b.add(rbox(1.0, 0.3, 1.0, 0.05), trim, M4(x, 0.95, fz)); b.add(rbox(1.0, 0.3, 1.0, 0.05), trim, M4(x, 5.9, fz)); }
  b.add(rbox(10.8, 0.5, 2.4, 0.05), trim, M4(OX, 6.2, fz - 0.2));
  { // the pediment: a flat triangle with two raking cornices
    const pw = 11.0, ph = 1.9, py = 6.45, pz = fz + 0.9, tri2 = cached("pedTri", () => new THREE.ShapeGeometry(new THREE.Shape([new THREE.Vector2(-pw / 2, 0), new THREE.Vector2(pw / 2, 0), new THREE.Vector2(0, ph)])));
    b.add(tri2, col("#d8ccae", THREE.DoubleSide), M4(OX, py, pz)); const hl = Math.hypot(pw / 2, ph), an = Math.atan2(ph, pw / 2);
    for (const sd of [-1, 1]) b.add(rbox(hl, 0.26, 0.5, 0.04), trim, M4(OX + sd * pw / 4, py + ph / 2 + 0.05, pz + 0.05, 0, -sd * an));
  }
  for (let k = 0; k < 3; k++) b.add(rbox(5.4 + 0.5 * k, 0.2, 1.2 - 0.0 * k, 0.03), stoneM("#b0a283"), M4(OX, 0.1 + 0.2 * (2 - k) * 0 + 0.0, fz + 1.2 + 0.35 * (2 - k)));
  // the big door and the lit arched windows
  b.add(rbox(1.8, 3.4, 0.2, 0.05), woodM("#5a3420"), M4(OX, 2.3, OZ + Dp / 2 + 0.12)); b.add(rbox(2.2, 0.22, 0.3, 0.04), trim, M4(OX, 4.1, OZ + Dp / 2 + 0.14));
  for (const x of [-5.4, -3.2, 3.2, 5.4]) { b.add(rbox(1.0, 2.2, 0.14, 0.04), trim, M4(OX + x, 3.6, OZ + Dp / 2 + 0.06)); b.add(new THREE.PlaneGeometry(0.8, 2.0), glow("#ffd890", 1.6), M4(OX + x, 3.6, OZ + Dp / 2 + 0.15)); b.add(cached("arch", () => new THREE.CircleGeometry(0.4, 12, 0, Math.PI)), glow("#ffd890", 1.6), M4(OX + x, 4.6, OZ + Dp / 2 + 0.15)); }
  // the dome with its observing slit on a drum
  b.add(cached("drum", () => new THREE.CylinderGeometry(4.6, 4.8, 2.2, 28)), wall, M4(OX, Hh + 1.4, OZ));
  b.add(cached("dome", () => new THREE.SphereGeometry(4.6, 28, 14, 0, 6.283, 0, 1.5708)), shiny("#4ab096", 60), M4(OX, Hh + 2.5, OZ));
  b.add(rbox(1.3, 4.0, 0.3, 0.06), col("#1c2a34"), M4(OX, Hh + 5.0, OZ + 3.1, 0, 0, 0.62).multiply(M4(0, 0, 0)));
  b.add(cached("domeBall", () => new THREE.SphereGeometry(0.3, 8, 6)), shiny("#e8c040", 80), M4(OX, Hh + 7.15, OZ));
  // palms + acacias + a flat-topped mountain + protea bushes
  for (const [x, z, h] of [[-26, -8, 9], [-3, -9, 10], [-24, -5, 8.5], [8, -22, 9.5], [-31, -24, 8.5], [4, -2, 7.5], [-3, -34, 9], [-1, -16, 8]] as number[][]) palm(b, x, capeY(x, z), z, h, Math.round(x + z * 3));
  for (let i = 0; i < 16; i++) { const x = -70 + r() * 140, z = -34 - r() * 120; acacia(b, x, capeY(x, z), z, 5 + 4 * r(), i + 3); }
  for (let i = 0; i < 26; i++) { const x = -40 + r() * 80, z = -2 - r() * 40; if (Math.abs(x + 14) < 5 && z > -16) continue; addVeg(b, "bush", x, capeY(x, z), z, 1.2 + 0.9 * r(), i * 7, 1, [5, 6, 4][i % 3]); }
  for (let i = 0; i < 14; i++) { const x = -34 + r() * 76, z = 4 + r() * 24; rock(b, x, capeY(x, z) - 0.1, z, 0.8 + r(), 0.5 + 0.5 * r(), 0.8 + r(), i, r() * 3, rockM("#a09078", "cape")); }
  // ---- the giant telescope: a brass tube as long as a ship, bands, an open objective, an eyepiece ----
  const dir = TELE.B.clone().sub(TELE.A).normalize(), brass = shiny("#d9a83a", 80), dark = shiny("#8a6a1e", 60);
  b.add(rod(TELE.A, TELE.B, 0.72, 1.05, 24), brass);
  for (const t of [0.12, 0.3, 0.5, 0.7, 0.88]) { const p = telePt(t), rr = 0.72 + 0.33 * t + 0.1; b.add(cached("tband" + t, () => new THREE.TorusGeometry(1, 0.1, 6, 24)), dark, new THREE.Matrix4().compose(p, new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), dir), V(rr, rr, 1.0))); }
  const lensP = TELE.B.clone().addScaledVector(dir, 0.18);
  b.add(rod(TELE.B.clone().addScaledVector(dir, -2.0), TELE.B.clone().addScaledVector(dir, 1.6), 1.18, 1.2, 24), dark);
  b.add(cached("objective", () => new THREE.CircleGeometry(1.08, 24)), glow("#9fd0ff", 1.2), new THREE.Matrix4().compose(lensP.clone().addScaledVector(dir, 1.45), new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), dir), V(1, 1, 1)));
  const E = V(...SPOT.EYEPIECE);
  b.add(rod(V(TELE.A.x - 0.2, E.y, E.z), V(E.x, E.y, E.z), 0.3, 0.2, 12), brass); b.add(cached('diag', () => new THREE.SphereGeometry(0.34, 10, 8)), dark, M4(TELE.A.x - 0.1, E.y, E.z)); b.add(rod(V(E.x + 0.1, E.y, E.z), V(E.x - 0.12, E.y, E.z), 0.26, 0.26, 12), dark);
  b.add(rod(TELE.A.clone().addScaledVector(dir, -0.6), TELE.A.clone().addScaledVector(dir, 0.3), 0.3, 0.42, 14), dark); b.add(rod(TELE.A.clone().addScaledVector(dir, -1.2), TELE.A.clone().addScaledVector(dir, -0.5), 0.2, 0.3, 12), brass);
  void E;
  // timber scaffold: two A-frames under the tube with cross-braces, the cradle beams
  for (const t of [0.34, 0.68]) {
    const p = telePt(t), pad = 2.4;
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(rod(V(p.x + sx * pad, 0, p.z + sz * 1.6), V(p.x + sx * 0.7, p.y - 0.6, p.z + sz * 0.5), 0.34, 0.28, 7), woodM("#6a4a32"));
    b.add(rbox(3.4, 0.4, 0.4, 0.05), woodM("#6a4226"), M4(p.x, p.y - 1.05, p.z)); b.add(rbox(0.4, 0.4, 3.0, 0.05), woodM("#6a4226"), M4(p.x, p.y - 1.05, p.z));
    for (const sz of [-1, 1]) b.add(rod(V(p.x - pad, 0.3, p.z + sz * 1.6), V(p.x + pad, p.y * 0.6, p.z + sz * 1.6), 0.13, 0.13, 5), woodM("#5a3a24"));
  }
  // the tall hoisting mast beside the tube, a crossbeam, a pulley; ropes to the tube and down to the ground
  const MX = 12.2, MZ = -3.6, MY = 17;
  b.add(rod(V(MX, 0, MZ), V(MX, MY, MZ), 0.28, 0.2, 8), woodM("#8a5a34")); b.add(rod(V(MX - 3.2, MY - 0.6, MZ), V(MX + 0.6, MY, MZ), 0.14, 0.14, 6), woodM("#6a4226"));
  for (const sz of [-1, 1]) b.add(rod(V(MX, 0, MZ + sz * 2.4), V(MX, MY * 0.6, MZ), 0.12, 0.1, 6), woodM("#6a4226"));
  b.add(cached("pulley", () => new THREE.TorusGeometry(0.45, 0.12, 6, 14)), ironM("#2a2a30"), M4(MX - 3.0, MY - 0.9, MZ));
  const tip = telePt(0.9), top = V(MX - 3.0, MY - 0.9, MZ), foot = V(10.0, 0.7, 7.6);
  b.add(rod(top, tip, 0.05, 0.05, 5), col("#d9c08a")); b.add(rod(top, foot, 0.05, 0.05, 5), col("#d9c08a"));
  // the eyepiece platform with steps
  b.add(rbox(4.2, 0.9, 3.6, 0.05), woodM("#a8743c"), M4(4.6, 0.45, 11.4)); for (let k = 0; k < 3; k++) b.add(rbox(2.4, 0.3, 0.5, 0.03), woodM("#8a5a34"), M4(4.6, 0.15 + 0.3 * k, 13.6 + 0.4 * (2 - k) * 0.6));
  b.add(rod(V(2.6, 0.9, 9.8), V(2.6, 1.9, 9.8), 0.05, 0.05, 5), woodM("#6a4226")); b.add(rod(V(6.6, 0.9, 9.8), V(6.6, 1.9, 9.8), 0.05, 0.05, 5), woodM("#6a4226"));
  b.build(group, true);
  // far backdrop: a flat-topped mountain, rolling hills
  const far = new Batch();
  { const sh = new THREE.Shape([new THREE.Vector2(-210, 0), new THREE.Vector2(-150, 52), new THREE.Vector2(-120, 84), new THREE.Vector2(115, 88), new THREE.Vector2(150, 54), new THREE.Vector2(215, 0)]); const g = new THREE.ExtrudeGeometry(sh, { depth: 40, bevelEnabled: false }); g.translate(0, -3, -20); far.add(g, texM("tableMtn", () => P.rockHD("tableMtnT", "#8a7a68")), M4(40, 0, -300)); }
  hillRing(far, 0, 0, 250, 6, 20, 3, "#6a8a4a");
  far.build(group, false);
  // the Moon in the sky along the telescope's line
  const mn = moon(SPOT.R_MOON_CAPE, "moonDisc", "#ffe27a", 1.0); mn.group.position.set(...SPOT.MOON_CAPE); group.add(mn.group);
  return { name: "cape", group, tick: () => undefined };
};

// ---------------------------------------------------------------------------------------------------------------------------
// the Moon landscape (fantasy + plain)
// ---------------------------------------------------------------------------------------------------------------------------
const CRATERS: [number, number, number, number][] = [[SPOT.UNI[0], SPOT.UNI[2], 4.4, 0.9], [-12, -16, 6, 1.4], [9, -17, 5, 1.2], [-3, -30, 8, 1.6], [16, -6, 4, 0.8], [-18, -4, 4.6, 0.9], [14, -34, 7, 1.4], [-24, -26, 6, 1.2]];
export const lunarY = (x: number, z: number) => {
  let y = 0.35 * (vnoise(x * 0.09, z * 0.09, 12) - 0.5) + 0.12 * (vnoise(x * 0.5, z * 0.5, 13) - 0.5);
  for (const [cx, cz, R, d] of CRATERS) { const u = Math.hypot(x - cx, z - cz) / R; if (u < 1.35) y += -d * (1 - sst(0.2, 0.92, u)) * (u < 1 ? 1 : 0) + 0.28 * Math.exp(-(((u - 1.0) / 0.16) ** 2)) * R * 0.12; }
  return y;
};
const earthTex = () => ctex("earthTex", 512, 512, (g, r) => {
  const gr = g.createRadialGradient(200, 190, 20, 256, 256, 256); gr.addColorStop(0, "#7fc8ff"); gr.addColorStop(1, "#2a62c8"); g.fillStyle = gr; g.beginPath(); g.arc(256, 256, 250, 0, 6.3); g.fill();
  g.save(); g.beginPath(); g.arc(256, 256, 250, 0, 6.3); g.clip();
  g.fillStyle = "#5ab858"; for (const [x, y, w, h] of [[150, 150, 110, 80], [300, 230, 120, 140], [170, 330, 80, 90], [330, 110, 70, 50]]) { g.beginPath(); g.ellipse(x, y, w / 2, h / 2, 0.4, 0, 6.3); g.fill(); }
  g.fillStyle = "rgba(255,255,255,0.85)"; for (let i = 0; i < 12; i++) { g.beginPath(); g.ellipse(r() * 512, r() * 512, 30 + r() * 50, 10 + r() * 14, r() * 3, 0, 6.3); g.fill(); }
  g.restore();
});
export const buildLunar = (): SetRig => {
  const group = new THREE.Group(); group.name = "lunar";
  const fancy = new THREE.Group(), plain = new THREE.Group(); group.add(fancy, plain);
  // two skins of the same terrain
  groundVC(fancy, -90, 90, -100, 40, lunarY, (x, z, y) => {
    const n = vnoise(x * 0.06, z * 0.06, 21), m = vnoise(x * 0.17, z * 0.17, 22);
    return lerpC("#e6d8f6", "#f6c4e6", n).lerp(new THREE.Color("#9ad8d0"), sst(0.55, 0.9, m) * 0.5).lerp(new THREE.Color("#fff3d0"), sst(-0.1, 0.3, y) * 0.35);
  }, 2, 6);
  groundVC(plain, -90, 90, -100, 40, lunarY, (x, z, y) => lerpC("#b9b4ae", "#a39e98", vnoise(x * 0.1, z * 0.1, 23)).lerp(new THREE.Color("#d2cec6"), sst(-0.1, 0.3, y) * 0.5), 2, 6);
  const fb = new Batch(), pb = new Batch(), r = rng(99);
  const rim = col("#f6ecff"), bowl = col("#cdb6e6"), rimP = rockM("#8a8680", "pl"), bowlP = col("#8c8882");
  for (const [cx, cz, R] of CRATERS) { crater(fb, cx, lunarY(cx, cz + R * 0.2) - 0.0, cz, R * 0.98, rim, bowl); crater(pb, cx, lunarY(cx, cz) + 0.0, cz, R * 0.98, rimP, bowlP); }
  // crystals: big colourful clusters
  for (const [x, z, s] of [[-9, -14, 1.1], [8, -15, 1.3], [-12, -22, 1.6], [13, -24, 1.7], [-18, -9, 1.0], [17, -11, 1.1], [-22, -28, 2.2], [23, -30, 2.2], [-30, -16, 1.8], [30, -18, 1.8], [-26, -42, 3.4], [26, -44, 3.2]] as number[][]) crystals(fb, x, lunarY(x, z) - 0.1, z, s, Math.round(x * 3 + z), 5 + (s > 2 ? 2 : 0));
  // giant flowers + mushrooms scattered, clear of the unicorn's crater
  for (let i = 0; i < 46; i++) { const x = -26 + r() * 52, z = 4 - r() * 44; if (Math.hypot(x - SPOT.UNI[0], z - SPOT.UNI[2]) < 5.2 || (Math.abs(x) < 4.5 && z > -3.5)) continue; flower(fb, x, lunarY(x, z) - 0.05, z, 1.3 + 1.6 * r(), i); }
  for (let i = 0; i < 14; i++) { const x = -22 + r() * 44, z = 2 - r() * 34; if (Math.hypot(x - SPOT.UNI[0], z - SPOT.UNI[2]) < 5.0 || (Math.abs(x) < 4.5 && z > -3.5)) continue; mushroom(fb, x, lunarY(x, z) - 0.05, z, 1.2 + 1.2 * r(), ["#ff6f9c", "#58c8e8", "#ffb03a", "#9a78f0"][i % 4]); }
  for (let i = 0; i < 12; i++) { const x = -26 + r() * 52, z = 0 - r() * 36; rock(fb, x, lunarY(x, z) - 0.1, z, 0.6 + 0.8 * r(), 0.5 + 0.5 * r(), 0.6 + 0.8 * r(), i, r() * 3, col(["#fbd0ea", "#d0e8fb", "#e6d0fb"][i % 3])); }
  // the plain Moon: grey rocks only
  for (let i = 0; i < 26; i++) { const x = -40 + r() * 80, z = 6 - r() * 70; rock(pb, x, lunarY(x, z) - 0.1, z, 0.4 + 1.1 * r(), 0.3 + 0.6 * r(), 0.4 + 1.1 * r(), i + 40, r() * 3, rockM("#8a8680", "pl")); }
  fb.build(fancy, true); pb.build(plain, true);
  // Earth in the sky
  const E = new THREE.Mesh(new THREE.CircleGeometry(9, 40), new THREE.MeshBasicMaterial({ map: earthTex(), transparent: true, alphaTest: 0.5, side: THREE.DoubleSide, fog: false })); E.position.set(...SPOT.EARTH); E.rotation.y = 0.2; group.add(E);
  E.userData.inkId = 3402;
  const st = stars(group, 600, 420, 9, 1.5, 1.9);
  return { name: "lunar", group, tick: (_t: number, id: number) => { const pl = id === 18; fancy.visible = !pl; plain.visible = pl; st.visible = true; } };
};
void rbox; void rb; void ironM; void stoneM;
