// The court set of "The Pastry War" (owner: sets): the king's hall (a marble floor with a long red carpet, columns, tall windows, tricolour banners, a gold
// throne on a dais, chandeliers) and, at x = 40, the council room (green velvet and dark panels, a long table, windows, a globe, shelves) where the giant bill
// unrolls (a parchment ribbon, props3d Bill), the coin towers grow and the stamp slams down.
import * as THREE from "three";
import * as P from "./paint";
import * as Q from "./paint2";
import { rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, lathe, V, SetRig, shiny, woodM, quad } from "./build";
import { room, plasterM, stoneM, GOLD, chandelier, drapeGeo } from "./kit";
import { SPOT, FPS, EV, scrollLen, coinsAt, stampK, COIN_MAX, SCROLL_MAX, lerp, glide } from "./story";
import { Bill, coinGeo, coinMats, stamp } from "./props3d";

const bannerM = () => texM("bannerFrM", Q.bannerHD, { side: THREE.DoubleSide });
const velvet = (c: string) => col(c, THREE.DoubleSide);
/** a tall window on a side wall (facing +x for the left wall = dir 1, -x for the right wall = dir -1) */
const sideWindow = (b: Batch, wx: number, dir: number, z: number, y0: number, y1: number, hw: number, drape = "#27418c") => {
  b.add(new THREE.PlaneGeometry(2 * hw, y1 - y0), glow("#e4f0ff", 1.5), M4(wx + dir * 0.02, (y0 + y1) / 2, z, dir * Math.PI / 2));
  rb(b, col("#efe2bc"), wx + (dir > 0 ? 0 : -0.14), wx + (dir > 0 ? 0.14 : 0), y0 - 0.15, y0, z - hw - 0.15, z + hw + 0.15, 0.02);
  rb(b, col("#efe2bc"), wx + (dir > 0 ? 0 : -0.14), wx + (dir > 0 ? 0.14 : 0), y1, y1 + 0.2, z - hw - 0.15, z + hw + 0.15, 0.02);
  for (const sd of [-1, 1]) {
    rb(b, col("#efe2bc"), wx + (dir > 0 ? 0 : -0.14), wx + (dir > 0 ? 0.14 : 0), y0, y1, z + sd * hw - 0.05, z + sd * hw + 0.05, 0.01);
    b.add(drapeGeo(hw * 0.7, y1 - y0 + 0.6, 5, 0.12), velvet(drape), M4(wx + dir * 0.25, (y0 + y1) / 2 + 0.2, z + sd * (hw + 0.3), dir * Math.PI / 2));
  }
  b.add(new THREE.PlaneGeometry(2 * hw + 1, 0.5), velvet(drape), M4(wx + dir * 0.3, y1 + 0.25, z, dir * Math.PI / 2));
  rb(b, col("#efe2bc"), wx + (dir > 0 ? 0 : -0.14), wx + (dir > 0 ? 0.14 : 0), (y0 + y1) / 2 - 0.04, (y0 + y1) / 2 + 0.04, z - hw, z + hw, 0.01);
};

export const buildCourt = (): SetRig => {
  const group = new THREE.Group(); group.name = "court";
  const sh = new Batch(), b = new Batch(), r = rng(29);
  // ================================================================ the king's hall: x -13..13, z -36..4, H 12
  const X = 13, Z0 = -36, Z1 = 4, H = 12;
  room(sh, -X, X, Z0, Z1, H, texM("hallFloor", () => P.checkerHD("#f2ead8", "#b8a88a")), plasterM("#f0e4c4"), texM("hallCeil", () => P.plasterHD("#e8dcc0")), undefined, 2.4);
  // wall base panel + gold line + cornice
  for (const sx of [-1, 1]) { rb(b, woodM("#5a3a24"), sx > 0 ? X - 0.2 : -X, sx > 0 ? X : -X + 0.2, 0, 1.6, Z0, Z1, 0.02, 2); rb(b, col(GOLD), sx > 0 ? X - 0.24 : -X, sx > 0 ? X : -X + 0.24, 1.6, 1.7, Z0, Z1, 0.01); rb(b, col(GOLD), sx > 0 ? X - 0.5 : -X, sx > 0 ? X : -X + 0.5, H - 0.5, H, Z0, Z1, 0.02); }
  rb(b, woodM("#5a3a24"), -X, X, 0, 1.6, Z0, Z0 + 0.2, 0.02, 2); rb(b, col(GOLD), -X, X, H - 0.5, H, Z0, Z0 + 0.5, 0.02);
  // windows on both side walls (warm daylight), columns with gold capitals, tricolour banners between them
  for (const z of [-30, -22, -14, -6]) { sideWindow(b, -X, 1, z, 2.6, 9.0, 1.7); sideWindow(b, X, -1, z, 2.6, 9.0, 1.7); }
  for (const z of [-34, -26, -18, -10, -2]) for (const sx of [-1, 1]) {
    b.add(cached("colH", () => new THREE.CylinderGeometry(0.5, 0.56, 10.4, 16)), plasterM("#f6eedb"), M4(sx * (X - 0.6), 5.2, z));
    b.add(rbox(1.4, 0.4, 1.4, 0.05), col(GOLD), M4(sx * (X - 0.6), 10.5, z)); b.add(rbox(1.3, 0.3, 1.3, 0.05), col(GOLD), M4(sx * (X - 0.6), 0.2, z));
  }
  for (const z of [-26, -18, -10, -2]) for (const sx of [-1, 1]) b.add(new THREE.PlaneGeometry(1.5, 4.6), bannerM(), M4(sx * (X - 0.12), 8.6, z + 4, sx > 0 ? -Math.PI / 2 : Math.PI / 2));
  // the long red carpet with a gold trim, a pair of rows of gold candelabras
  b.add(quad(V(-1.7, 0.03, Z1), V(1.7, 0.03, Z1), V(1.7, 0.03, -24.5), V(-1.7, 0.03, -24.5), 1.4, 11), texM("carpetM", () => P.carpetHD("#b1242c", "#e8c050")));
  for (const sx of [-1, 1]) for (const z of [-4, -10, -16, -22]) { b.add(rod(V(sx * 3.0, 0, z), V(sx * 3.0, 2.1, z), 0.07, 0.05, 6), shiny(GOLD, 70)); b.add(cached("candBowl", () => new THREE.SphereGeometry(0.2, 10, 6)), shiny(GOLD, 70), M4(sx * 3.0, 2.15, z, 0, 0, 0, [1, 0.5, 1])); b.add(cached("candFlame", () => new THREE.SphereGeometry(0.1, 8, 6)), glow("#ffc050", 2.2), M4(sx * 3.0, 2.42, z, 0, 0, 0, [1, 1.5, 1])); }
  for (const x of [-6, 0, 6]) for (const z of [-24, -12, -2]) chandelier(b, x, H - 3.2, z, 0.9, 1.8);
  // the dais: two steps, a gold throne with a tall red velvet back, a red drape and a gold fringe behind it
  const TH = SPOT.THRONE;
  rb(b, stoneM("#e0d0a8"), -5, 5, 0, 0.35, -31.5, -23.5, 0.05, 1.5); rb(b, stoneM("#e8dab4"), -3.6, 3.6, 0.35, 0.7, -31.5, -26, 0.05, 1.5);
  rb(b, col("#b1242c"), -2.2, 2.2, 0.7, 0.74, -30.6, -27.2, 0.02);
  b.add(rbox(2.0, 0.5, 1.4, 0.08), shiny(GOLD, 70), M4(TH[0], 1.15, -29.6)); b.add(rbox(1.7, 0.2, 1.2, 0.06), col("#b1242c"), M4(TH[0], 1.5, -29.6));
  b.add(rbox(1.9, 3.6, 0.3, 0.1), shiny(GOLD, 70), M4(TH[0], 3.1, -30.3)); b.add(rbox(1.5, 3.2, 0.12, 0.06), col("#b1242c"), M4(TH[0], 3.1, -30.14));
  b.add(cached("throneTop", () => new THREE.SphereGeometry(0.4, 12, 8)), shiny(GOLD, 70), M4(TH[0], 5.1, -30.3));
  for (const sx of [-1, 1]) { b.add(rbox(0.3, 0.9, 1.3, 0.06), shiny(GOLD, 70), M4(TH[0] + sx * 1.0, 1.75, -29.6)); b.add(cached("throneBall", () => new THREE.SphereGeometry(0.2, 8, 6)), shiny(GOLD, 70), M4(TH[0] + sx * 0.95, 2.35, -28.9)); }
  b.add(drapeGeo(11, 11, 9, 0.28), velvet("#a81f2c"), M4(0, 6.0, Z0 + 0.6)); b.add(rbox(11.4, 0.3, 0.2, 0.04), col(GOLD), M4(0, 11.4, Z0 + 0.7));
  for (const sx of [-1, 1]) b.add(cached("kingBanner", () => new THREE.PlaneGeometry(1.8, 6)), bannerM(), M4(sx * 7.3, 6.5, Z0 + 0.5));
  b.build(group, true); sh.build(group, false);
  void r;

  // ================================================================ the council room: x 28..52, z -24..18, H 9.5
  const csh = new Batch(), cb = new Batch(), C = SPOT.COUNCIL, CX0 = 28, CX1 = 52, CZ0 = -24, CZ1 = 18, CH = 9.5;
  room(csh, CX0, CX1, CZ0, CZ1, CH, texM("councilFloor", () => P.planksHD()), texM("councilWall", () => P.wallpaperHD("council", "#3a7a58", "#306a4c")), texM("councilCeil", () => P.plasterHD("#e8dcc0")), undefined, 2.4);
  for (const [x0, x1] of [[CX0, CX0 + 0.2], [CX1 - 0.2, CX1]]) rb(cb, woodM("#5a3a24"), x0, x1, 0, 2.0, CZ0, CZ1, 0.02, 2);
  rb(cb, woodM("#5a3a24"), CX0, CX1, 0, 2.0, CZ0, CZ0 + 0.2, 0.02, 2); rb(cb, col(GOLD), CX0, CX1, 2.0, 2.1, CZ0, CZ0 + 0.24, 0.01); rb(cb, col(GOLD), CX0, CX1, CH - 0.4, CH, CZ0, CZ0 + 0.4, 0.02);
  for (const sx of [-1, 1]) rb(cb, col(GOLD), sx > 0 ? CX1 - 0.24 : CX0, sx > 0 ? CX1 : CX0 + 0.24, 2.0, 2.1, CZ0, CZ1, 0.01);
  // big windows on the back wall (bright, warm) and on the right wall
  for (const x of [34, 40, 46]) {
    cb.add(new THREE.PlaneGeometry(3.4, 5.4), glow("#fff2d0", 1.45), M4(x, 5.4, CZ0 + 0.03));
    rb(cb, col("#efe2bc"), x - 1.9, x - 1.7, 2.6, 8.4, CZ0, CZ0 + 0.2, 0.02); rb(cb, col("#efe2bc"), x + 1.7, x + 1.9, 2.6, 8.4, CZ0, CZ0 + 0.2, 0.02); rb(cb, col("#efe2bc"), x - 1.8, x + 1.8, 8.2, 8.4, CZ0, CZ0 + 0.2, 0.02); rb(cb, col("#efe2bc"), x - 1.8, x + 1.8, 2.5, 2.7, CZ0, CZ0 + 0.3, 0.02); rb(cb, col("#efe2bc"), x - 0.04, x + 0.04, 2.7, 8.2, CZ0, CZ0 + 0.2, 0.01);
    for (const sd of [-1, 1]) cb.add(drapeGeo(0.9, 6.4, 5, 0.1), velvet("#7a1f2e"), M4(x + sd * 2.3, 5.6, CZ0 + 0.3));
  }
  for (const z of [4, 12]) { cb.add(new THREE.PlaneGeometry(3.4, 5.4), glow("#fff2d0", 1.4), M4(CX1 - 0.03, 5.4, z, -Math.PI / 2)); }
  // the long council table (dark wood, green leather top) against the left wall + chairs; a globe; shelves of books on the right wall
  const TX = 31.6;
  rb(cb, shiny("#5a3420", 40), TX - 1.2, TX + 1.2, 0.0, 0.74, -20, -8, 0.05); rb(cb, shiny("#6a4228", 40), TX - 1.4, TX + 1.4, 0.74, 0.82, -20.2, -7.8, 0.04); rb(cb, col("#2f6a4a"), TX - 1.1, TX + 1.1, 0.82, 0.84, -19.9, -8.1, 0.01);
  for (let k = 0; k < 6; k++) for (const sx of [-1, 1]) { const z = -19 + k * 2.1; rb(cb, woodM("#6a4228"), TX + sx * 1.8 - 0.28, TX + sx * 1.8 + 0.28, 0.45, 0.52, z - 0.28, z + 0.28, 0.03); rb(cb, col("#a8222c"), TX + sx * 1.8 - 0.26, TX + sx * 1.8 + 0.26, 0.52, 0.6, z - 0.26, z + 0.26, 0.04); rb(cb, woodM("#6a4228"), sx > 0 ? TX + 2.06 : TX - 2.3, sx > 0 ? TX + 2.3 : TX - 2.06, 0.5, 1.5, z - 0.28, z + 0.28, 0.03); }
  cb.add(lathe("globeFoot", [[0, 0], [0.4, 0], [0.4, 0.05], [0.08, 0.1], [0.06, 1.0], [0, 1.0]], 14), woodM("#6a4228"), M4(48.3, 0, -18)); cb.add(cached("globe", () => new THREE.SphereGeometry(0.62, 18, 14)), col("#5aa0d8"), M4(48.3, 1.5, -18));
  for (let k = 0; k < 7; k++) cb.add(cached("land", () => new THREE.SphereGeometry(0.2, 8, 6)), col("#4aa458"), M4(48.3 + Math.cos(k * 2.1) * 0.45, 1.5 + Math.sin(k * 1.4) * 0.35, -18 + Math.sin(k * 2.1) * 0.35 + 0.15, 0, 0, 0, [1.3, 0.7, 0.6]));
  cb.add(cached("globeRing", () => new THREE.TorusGeometry(0.72, 0.03, 6, 24)), shiny(GOLD, 70), M4(48.3, 1.5, -18, 0, 0.4));
  rb(cb, woodM("#4a2c1a"), CX1 - 0.9, CX1, 0, 6, -14, -2, 0.03, 1);
  cb.add(new THREE.PlaneGeometry(11.5, 5.6), texM("councilBooks", () => P.ctex("councilBooksT", 512, 256, (g, rr) => { const cols = ["#c0352e", "#2f6fb5", "#e0a030", "#e8d4a6", "#2a6a6a", "#7a4a2a"]; g.fillStyle = "#3a2214"; g.fillRect(0, 0, 512, 256); for (let row = 0; row < 4; row++) { const y0 = row * 62 + 4; g.fillStyle = "#5a3420"; g.fillRect(0, y0 + 56, 512, 6); let x = 4; while (x < 506) { const w = 12 + rr() * 18, h = 36 + rr() * 18; g.fillStyle = cols[Math.floor(rr() * 6)]; g.fillRect(x, y0 + 56 - h, w, h); x += w + 1; } } })), M4(CX1 - 0.92, 3.0, -8, -Math.PI / 2));
  for (const z of [-12, -4]) { cb.add(rod(V(C[0] + (z === -12 ? -4 : 4), CH, z), V(C[0] + (z === -12 ? -4 : 4), CH - 2.0, z), 0.03, 0.03, 4), col("#2a2a30")); chandelier(cb, C[0] + (z === -12 ? -4 : 4), CH - 3.2, z, 0.8, 1.7); }
  chandelier(cb, C[0], CH - 3.0, 6, 0.9, 1.8);
  cb.build(group, true); csh.build(group, false);

  // ---- the bill, the coin towers, the stamp ----
  const bill = new Bill(group, SPOT.PAPER_X, SPOT.PAPER_Z0, 2.25, SCROLL_MAX);
  const coinG: THREE.Mesh[][] = COIN_MAX.map((n, k) => {
    const x = 35.6 + (k - 2) * 1.05 + (k % 2) * 0.15, z = -4.4 - (k % 3) * 0.75 + (k > 2 ? 1.4 : 0), q = rng(k * 11 + 4);
    return Array.from({ length: n }, (_, i) => { const m = new THREE.Mesh(coinGeo(), coinMats()); m.position.set(x + (q() - 0.5) * 0.08, 0.06 + i * 0.112, z + (q() - 0.5) * 0.08); m.rotation.y = q() * 6; m.rotation.x = (q() - 0.5) * 0.05; m.castShadow = true; m.receiveShadow = true; m.visible = false; group.add(m); return m; });
  });
  const stampG = stamp(group); stampG.visible = false;
  const tick = (t: number, _id: number) => {
    const f = Math.round(t * FPS), L = f < EV.UNROLL - 2 ? 0 : scrollLen(f);
    bill.group.visible = f >= EV.UNROLL - 4 && f < 740; bill.update(Math.max(L, 0.06));
    coinG.forEach((cs, k) => { const n = coinsAt(k, f); cs.forEach((m, i) => { m.visible = i < n; if (i === n - 1 && n < COIN_MAX[k]) m.position.y = 0.06 + i * 0.112 + 0.0; }); });
    const sk = stampK(f);
    stampG.visible = f >= EV.STAMP - 16 && f < EV.STAMP + 22;
    stampG.position.set(SPOT.PAPER_X + 0.15, 0.04 + lerp(3.6, 0.0, sk), bill.zAt(SCROLL_MAX - 0.9));
    stampG.rotation.y = 0.2;
  };
  void sh; void lerp; void glide; void plasterM;
  return { name: "court", group, tick };
};
