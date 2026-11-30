// The three interiors of "The Great Moon Hoax" (owner: sets): the Sun's PRESS ROOM (a flatbed press with turning rollers, the delivery stack that
// grows, a skylight hole for it to climb through), the editor's OFFICE (desk, lamp, shelves, the sun plaque) and Herschel's STUDY (armchair, tea,
// desk, a brass telescope at the window, a fireplace). Walls are shells (room()), furniture is merged per material; moving parts are groups.
import * as THREE from "three";
import * as P from "./paint";
import { ctex, rng } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, V, shiny, woodM, SetRig, quad, lathe } from "./build";
import { room, brickM, plasterM, stoneM, ironM, GOLD, CREAM } from "./kit";
import { SPOT, FPS, stackH, pressK, EV } from "./story";
import { Pen } from "./toon";
import { sunFaceDraw, mastheadDraw } from "./art";

const spineTex = (seed: number) => texM("spinesM" + seed, () => ctex("spinesMT" + seed, 512, 512, (g) => {
  const r = rng(seed * 11 + 3), cols = ["#c0352e", "#2f6fb5", "#3a8a4e", "#e0a030", "#7a4aa0", "#e8d4a6", "#d86a2a", "#2a6a6a", "#8a4a2a"];
  g.fillStyle = "#3a2214"; g.fillRect(0, 0, 512, 512);
  for (let row = 0; row < 5; row++) {
    const y0 = row * 102 + 6; g.fillStyle = "#5a3420"; g.fillRect(0, y0 + 90, 512, 12);
    let x = 4; while (x < 506) { const w = 14 + r() * 22, h = 62 + r() * 26; g.fillStyle = cols[Math.floor(r() * cols.length)]; g.fillRect(x, y0 + 90 - h, w, h); g.fillStyle = "rgba(255,255,255,0.25)"; g.fillRect(x + 2, y0 + 90 - h, 3, h); g.fillStyle = "rgba(0,0,0,0.25)"; g.fillRect(x + w - 4, y0 + 90 - h, 4, h); x += w + 1; }
  }
}));
const sunTex = () => ctex("sunFaceTex", 400, 400, (g) => { g.fillStyle = "#f4ecd2"; g.fillRect(0, 0, 400, 400); sunFaceDraw(new Pen(g)); });
const mastTex = () => ctex("mastheadTex", 600, 300, (g) => { mastheadDraw(new Pen(g)); });
const stackTex = () => ctex("stackPaperTex", 128, 128, (g) => {
  g.fillStyle = "#f6f8ff"; g.fillRect(0, 0, 128, 128);
  for (let y = 0; y < 112; y += 7) { g.fillStyle = y % 14 ? "#dfe5f4" : "#c8d2ea"; g.fillRect(0, y + 4, 128, 3); }
  g.fillStyle = "#d8323a"; g.fillRect(0, 112, 128, 11); g.fillStyle = "#a82028"; g.fillRect(0, 121, 128, 3);
  g.fillStyle = "#a8b2cc"; g.fillRect(0, 0, 3, 128); g.fillRect(125, 0, 3, 128);
});
const typeTex = () => ctex("typeBlock", 256, 128, (g) => {
  g.fillStyle = "#2a2a34"; g.fillRect(0, 0, 256, 128); g.strokeStyle = "#c0c4cc"; g.lineWidth = 3;
  for (let y = 14; y < 128; y += 14) { g.beginPath(); g.moveTo(10, y); for (let x = 10; x < 246; x += 14) g.lineTo(x + 7, y + ((x / 14) % 2 ? 4 : -3)); g.stroke(); }
});
const wallNo = (b: Batch, x0: number, x1: number, y0: number, y1: number, z: number, ry = 0) => void [b, x0, x1, y0, y1, z, ry];

// ---------------------------------------------------------------------------------------------------------------------------
// the press room
// ---------------------------------------------------------------------------------------------------------------------------
export const PRESS_ROOM = { X: 9, Z0: -12, Z1: 6, H: 9 };
export const buildPress = (): SetRig => {
  const group = new THREE.Group(); group.name = "press";
  const sh = new Batch(), b = new Batch(), { X, Z0, Z1, H } = PRESS_ROOM, r = rng(41);
  const floorM = texM("pressFloor", () => P.planksHD()), wallM = brickM("#a85a3e");
  // shell without a ceiling slab over the stack's hole (built below from four slabs)
  { const tl = 2;
    sh.add(quad(V(-X, 0, Z1), V(X, 0, Z1), V(X, 0, Z0), V(-X, 0, Z0), (2 * X) / tl, (Z1 - Z0) / tl), floorM);
    sh.add(quad(V(-X, 0, Z0), V(X, 0, Z0), V(X, H, Z0), V(-X, H, Z0), (2 * X) / tl, H / tl), wallM);
    sh.add(quad(V(X, 0, Z1), V(-X, 0, Z1), V(-X, H, Z1), V(X, H, Z1), (2 * X) / tl, H / tl), wallM);
    sh.add(quad(V(-X, 0, Z1), V(-X, 0, Z0), V(-X, H, Z0), V(-X, H, Z1), (Z1 - Z0) / tl, H / tl), wallM);
    sh.add(quad(V(X, 0, Z0), V(X, 0, Z1), V(X, H, Z1), V(X, H, Z0), (Z1 - Z0) / tl, H / tl), wallM); }
  // an open timber roof: dark beams across, no ceiling, so the stack can climb out into the sky
  for (let z = -11.4; z < 6; z += 2.4) rb(b, woodM("#3a2414"), -X, X, H - 0.5, H, z, z + 0.4, 0.03, 2);
  for (const x of [-6, -2, 2, 6]) rb(b, woodM("#3a2414"), x - 0.2, x + 0.2, H - 0.9, H - 0.5, Z0, Z1, 0.03, 2);
  // the open sky above the hole: a bright pale-blue glow plane high up so the crown reads against it
  b.add(new THREE.PlaneGeometry(120, 120).rotateX(Math.PI / 2), glow("#a8d4ff", 1.3), M4(SPOT.STACK[0], 22, SPOT.STACK[2]));
  // wainscot + big windows on the back wall (warm daylight), pilasters
  rb(b, woodM("#6a4226"), -X, X, 0, 1.3, Z0, Z0 + 0.16, 0.02, 2);
  for (const x of [-6, -2.2, 6.4]) {
    b.add(new THREE.PlaneGeometry(2.2, 4.4), glow("#d8ecff", 1.3), M4(x, 4.4, Z0 + 0.02));
    rb(b, woodM("#3a2414"), x - 1.3, x - 1.1, 2.0, 6.8, Z0, Z0 + 0.2, 0.02); rb(b, woodM("#3a2414"), x + 1.1, x + 1.3, 2.0, 6.8, Z0, Z0 + 0.2, 0.02); rb(b, woodM("#3a2414"), x - 1.3, x + 1.3, 6.6, 6.8, Z0, Z0 + 0.2, 0.02);
    rb(b, woodM("#3a2414"), x - 1.2, x + 1.2, 4.3, 4.45, Z0, Z0 + 0.2, 0.02); rb(b, woodM("#3a2414"), x - 0.04, x + 0.04, 2.2, 6.6, Z0, Z0 + 0.2, 0.02);
  }
  // type cabinets (shelves of tiny compartments) on the left, paper rolls and bundles on the right, ink barrels, a ladder
  for (const [x, z] of [[-7.8, -9.4], [-7.8, -6.4]] as number[][]) { rb(b, woodM("#5a3a24"), x - 0.6, x + 0.6, 0, 3.0, z - 1.3, z + 1.3, 0.03, 1); b.add(new THREE.PlaneGeometry(2.4, 2.6), texM("typeBlock", typeTex), M4(x + 0.62, 1.6, z, Math.PI / 2)); }
  for (const [x, z, h] of [[7.8, -9.5, 1.6], [7.8, -7.8, 1.1], [7.0, -10.8, 1.3]] as number[][]) { b.add(cached("roll", () => new THREE.CylinderGeometry(0.62, 0.62, 1, 16)), col("#f4eed8"), M4(x, h / 2 + 0.3, z, 0, 0, 0, [1, h, 1])); b.add(cached("rollCore", () => new THREE.CylinderGeometry(0.2, 0.2, 1, 8)), woodM("#8a5a34"), M4(x, h / 2 + 0.3, z, 0, 0, 0, [1, h + 0.1, 1])); }
  for (const [x, z] of [[-3.8, 2.4], [-4.6, 3.0], [8.0, 1.6]] as number[][]) b.add(cached("inkbar", () => new THREE.CylinderGeometry(0.44, 0.4, 0.9, 12)), col("#2a2a34"), M4(x, 0.5, z));
  rb(b, woodM("#8a5a34"), -8.6, -8.4, 0, 4.6, -3.4, -3.2, 0.02); rb(b, woodM("#8a5a34"), -8.2, -8.0, 0, 4.6, -3.4, -3.2, 0.02); for (let k = 0; k < 8; k++) rb(b, woodM("#8a5a34"), -8.6, -8.0, 0.4 + k * 0.55, 0.5 + k * 0.55, -3.4, -3.2, 0.01);
  // hanging gas lamps (warm glass)
  for (const [x, z] of [[-3.4, -2.2], [3.2, -2.2], [-3.4, -8.8], [0.6, -8.8]] as number[][]) { b.add(rod(V(x, H, z), V(x, H - 2.0, z), 0.03, 0.03, 4), ironM("#2a2a30")); b.add(rbox(0.5, 0.6, 0.5, 0.06), glow("#ffd890", 2.2), M4(x, H - 2.2, z)); b.add(cached("lampCone", () => new THREE.ConeGeometry(0.5, 0.35, 8)), col("#2a2a30"), M4(x, H - 1.78, z)); }
  // wooden work tables with papers
  rb(b, woodM("#7a5030"), -6.8, -4.4, 0.0, 1.0, 1.4, 3.0, 0.04, 1); for (let k = 0; k < 4; k++) rb(b, texM("stackPaper", stackTex), -6.6 + 0.3 * k, -6.0 + 0.3 * k, 1.0, 1.12, 1.7 + 0.2 * k, 2.4 + 0.2 * k, 0.02, 0.4, 0.2 * k);
  b.build(group, true); sh.build(group, false);
  void r; void wallNo;

  // ---- the press (static frame) at PRESS ----
  const PR = SPOT.PRESS, pg = new THREE.Group(); pg.position.set(PR[0], 0, PR[2]); group.add(pg);
  const pb = new Batch(), iron = ironM("#3c4048"), brass = shiny("#d9a83a", 70);
  pb.add(rbox(7.2, 0.4, 3.0, 0.06), woodM("#5a3a24"), M4(0, 0.2, 0));
  pb.add(rbox(6.0, 1.2, 2.0, 0.08), iron, M4(0, 1.0, 0));
  for (const sx of [-1, 1]) { pb.add(rbox(0.5, 2.6, 2.2, 0.08), iron, M4(sx * 2.3, 2.9, 0)); pb.add(rbox(0.6, 0.3, 2.3, 0.05), brass, M4(sx * 2.3, 4.2, 0)); }
  pb.add(rbox(5.4, 0.5, 2.2, 0.08), iron, M4(0, 4.35, 0));
  // feed board (slanted, back), delivery board (slanted, right) with a ribbon of paper
  pb.add(rbox(2.0, 0.1, 1.6, 0.02), woodM("#a8743c"), M4(-1.9, 2.5, 0.2).multiply(M4(0, 0, 0, 0, -0.5)));
  pb.add(rbox(2.0, 0.1, 1.6, 0.02), woodM("#a8743c"), M4(3.6, 1.75, 0.1, 0, -0.28));
  pb.add(rbox(1.0, 0.04, 1.2, 0.01), texM("stackPaper", stackTex), M4(3.6, 1.83, 0.1, 0, -0.28));
  // the masthead plate hung on the frame front (a sun face, no words)
  pb.add(new THREE.PlaneGeometry(2.4, 1.2), texM("mastheadM", mastTex), M4(0, 3.5, 1.12));
  pb.build(pg, true);
  // moving parts
  const mp = new Batch();
  mp.add(rbox(3.6, 0.2, 1.7, 0.04), woodM("#a8743c"), M4(0, 0, 0)); mp.add(rbox(3.2, 0.1, 1.5, 0.02), texM("typeBlock", typeTex), M4(0, 0.15, 0));
  const bed = new THREE.Group(); bed.position.set(0, 1.78, 0); mp.build(bed, true); pg.add(bed);
  const cyl = new THREE.Group(); cyl.position.set(0, 2.55, 0);
  const cb = new Batch(); cb.add(cached("cyl", () => new THREE.CylinderGeometry(0.85, 0.85, 1.9, 24).rotateX(Math.PI / 2)), shiny("#c8ccd4", 70), M4(0, 0, 0));
  for (let k = 0; k < 6; k++) cb.add(rbox(0.1, 0.1, 1.95, 0.01), col("#6a707c"), M4(Math.cos(k * 1.047) * 0.85, Math.sin(k * 1.047) * 0.85, 0));
  cb.build(cyl, true); pg.add(cyl);
  const rollers: THREE.Group[] = [];
  for (const [x, y] of [[-1.5, 3.55], [-0.7, 3.8], [0.1, 3.55]] as number[][]) { const g = new THREE.Group(); g.position.set(x, y, 0); const rbx = new Batch(); rbx.add(cached("roller", () => new THREE.CylinderGeometry(0.34, 0.34, 1.8, 14).rotateX(Math.PI / 2)), col("#1c2a4a"), M4(0, 0, 0)); rbx.add(rbox(0.05, 0.4, 1.85, 0.01), col("#6a82b8"), M4(0.3, 0, 0)); rbx.build(g, true); pg.add(g); rollers.push(g); }
  const fly = new THREE.Group(); fly.position.set(-3.3, 2.3, 1.7);
  const fb = new Batch(); fb.add(cached("flyW", () => new THREE.TorusGeometry(1.25, 0.14, 8, 28)), ironM("#2a2a30"), M4(0, 0, 0)); fb.add(cached("flyH", () => new THREE.CylinderGeometry(0.28, 0.28, 0.5, 12).rotateX(Math.PI / 2)), brass, M4(0, 0, 0));
  for (let k = 0; k < 8; k++) { const a = (k / 8) * 6.283; fb.add(rod(V(0, 0, 0), V(Math.cos(a) * 1.25, Math.sin(a) * 1.25, 0), 0.07, 0.06, 5), ironM("#2a2a30")); }
  fb.add(rod(V(1.25, 0, 0), V(1.25, 0, 0.5), 0.06, 0.06, 5), brass); fb.build(fly, true); pg.add(fly);
  // belt from the flywheel to the cylinder is skipped; a crank rod ties the bed to the wheel
  // ---- the delivery stack (grows) ----
  const stackMat = new THREE.MeshLambertMaterial({ map: stackTex().clone() });
  const sm = texM("stackGrow", () => stackTex()).clone() as THREE.MeshLambertMaterial; void stackMat;
  const smat = (sm.map as THREE.Texture).clone(); smat.needsUpdate = true; smat.wrapS = smat.wrapT = THREE.RepeatWrapping;
  const stackMesh = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial({ map: smat })); stackMesh.userData.inkId = 3401;
  stackMesh.castShadow = true; stackMesh.receiveShadow = true; group.add(stackMesh);
  // a wooden pallet under it
  const pal = new Batch(); pal.add(rbox(1.6, 0.2, 1.6, 0.03), woodM("#8a5a34"), M4(SPOT.STACK[0], 0.1, SPOT.STACK[2])); pal.build(group, true);
  return {
    name: "press", group, tick: (t: number, id: number) => {
      const f = Math.round(t * FPS), k = pressK(f), ph = t * 7.5;
      bed.position.x = k ? Math.sin(ph) * 0.8 : 0;
      cyl.rotation.z = k ? -ph * 1.1 : 0; fly.rotation.z = k ? ph * 1.1 : 0;
      rollers.forEach((g, i) => { g.rotation.z = k ? ph * (i % 2 ? -2.2 : 2.2) : 0; });
      const h = stackH(f), S = SPOT.STACK;
      stackMesh.scale.set(1.25, h, 1.25); stackMesh.position.set(S[0], 0.2 + h / 2, S[2]);
      (stackMesh.material as THREE.MeshLambertMaterial).map!.repeat.set(1, Math.max(1, h * 2.2));
      void id;
    },
  };
};

// ---------------------------------------------------------------------------------------------------------------------------
// the editor's office
// ---------------------------------------------------------------------------------------------------------------------------
export const OFFICE = { X: 7, Z0: -9, Z1: 5, H: 5.6 };
const wallpaper = () => texM("officeWall", () => P.wallpaperHD("office", "#d9c48a", "#cdb678"));
export const buildOffice = (): SetRig => {
  const group = new THREE.Group(); group.name = "office";
  const sh = new Batch(), b = new Batch(), { X, Z0, Z1, H } = OFFICE, r = rng(55);
  room(sh, -X, X, Z0, Z1, H, texM("officeFloor", () => P.planksHD()), wallpaper(), texM("officeCeil", () => P.plasterHD("#e8dcc0")), undefined, 2);
  rb(b, woodM("#5a3a24"), -X, X, 0, 1.5, Z0, Z0 + 0.14, 0.02, 2); rb(b, woodM("#5a3a24"), -X, -X + 0.14, 0, 1.5, Z0, Z1, 0.02, 2); rb(b, woodM("#5a3a24"), X - 0.14, X, 0, 1.5, Z0, Z1, 0.02, 2);
  rb(b, col(GOLD), -X, X, 1.5, 1.58, Z0, Z0 + 0.18, 0.01);
  // a big window in the back wall (bright blue day with a glimpse of rooftops), curtains
  b.add(new THREE.PlaneGeometry(3.2, 3.4), glow("#cfe8ff", 1.5), M4(1.0, 3.5, Z0 + 0.02));
  b.add(new THREE.PlaneGeometry(3.0, 0.8), glow("#e8c890", 1.0), M4(1.0, 2.25, Z0 + 0.03));
  for (const [x, hw] of [[-0.7, 0.1], [2.7, 0.1], [1.0, 0.07]] as number[][]) rb(b, woodM("#f1e6cc"), x - hw, x + hw, 1.7, 5.3, Z0, Z0 + 0.2, 0.02);
  rb(b, woodM("#f1e6cc"), -0.8, 2.8, 5.2, 5.4, Z0, Z0 + 0.2, 0.02); rb(b, woodM("#f1e6cc"), -0.8, 2.8, 3.4, 3.55, Z0, Z0 + 0.2, 0.02); rb(b, woodM("#f1e6cc"), -0.9, 2.9, 1.65, 1.8, Z0, Z0 + 0.3, 0.02);
  for (const sx of [-1.4, 3.4]) rb(b, col("#2f6a7a"), sx - 0.35, sx + 0.35, 1.0, 5.4, Z0 + 0.05, Z0 + 0.4, 0.06);
  // the sun plaque on the back wall (a big pictogram), left; a bookshelf to the right, pigeonholes to the left
  b.add(new THREE.PlaneGeometry(1.7, 1.7), texM("sunPlaque", sunTex), M4(-4.6, 3.5, Z0 + 0.03)); rb(b, shiny(GOLD, 60), -5.5, -3.7, 2.6, 2.7, Z0, Z0 + 0.1, 0.02); rb(b, shiny(GOLD, 60), -5.5, -3.7, 4.3, 4.4, Z0, Z0 + 0.1, 0.02); rb(b, shiny(GOLD, 60), -5.5, -5.4, 2.6, 4.4, Z0, Z0 + 0.1, 0.02); rb(b, shiny(GOLD, 60), -3.8, -3.7, 2.6, 4.4, Z0, Z0 + 0.1, 0.02);
  rb(b, woodM("#4a2c1a"), 4.2, 6.8, 0, 5.2, Z0, Z0 + 0.55, 0.03, 1); b.add(new THREE.PlaneGeometry(2.4, 4.8), spineTex(5), M4(5.5, 2.6, Z0 + 0.58));
  rb(b, woodM("#4a2c1a"), -X, -X + 0.55, 0, 4.8, -5.5, -1.5, 0.03, 1); b.add(new THREE.PlaneGeometry(3.8, 4.4), spineTex(6), M4(-X + 0.58, 2.4, -3.5, Math.PI / 2));
  // the desk: big, dark (low enough that the writer shows to the waist), a green-shaded lamp, ink pots, scattered pages
  const D = SPOT.DESK, dh = 0.78;
  rb(b, shiny("#5a3420", 40), D[0] - 1.9, D[0] + 1.9, 0.0, dh - 0.08, D[2] - 0.7, D[2] + 0.7, 0.04); rb(b, shiny("#6a4228", 40), D[0] - 2.05, D[0] + 2.05, dh - 0.08, dh, D[2] - 0.85, D[2] + 0.85, 0.03);
  for (const sx of [-1, 1]) rb(b, shiny("#3a2012", 40), D[0] + sx * 1.0 - 0.45, D[0] + sx * 1.0 + 0.45, 0.12, dh - 0.16, D[2] + 0.7, D[2] + 0.74, 0.01);
  for (let k = 0; k < 7; k++) rb(b, texM("stackPaper", stackTex), D[0] - 1.5 + 0.45 * k + 0.1 * (k % 2), D[0] - 1.0 + 0.45 * k, dh + 0.012 * k, dh + 0.02 + 0.012 * k, D[2] + 0.1 - 0.15 * (k % 3), D[2] + 0.55 - 0.15 * (k % 3), 0.005, 0.5, 0.2 * (k - 3));
  b.add(rod(V(D[0] - 1.5, dh, D[2] - 0.5), V(D[0] - 1.5, dh + 0.37, D[2] - 0.5), 0.1, 0.1, 8), shiny(GOLD, 70)); b.add(cached("shade", () => new THREE.CylinderGeometry(0.2, 0.46, 0.34, 12, 1, true)), col("#2f9a58", THREE.DoubleSide), M4(D[0] - 1.5, dh + 0.57, D[2] - 0.5)); b.add(cached("lamp", () => new THREE.SphereGeometry(0.14, 8, 6)), glow("#ffe08a", 2.4), M4(D[0] - 1.5, dh + 0.47, D[2] - 0.5));
  for (const dx of [1.2, 1.55]) { b.add(cached("ink", () => new THREE.CylinderGeometry(0.1, 0.12, 0.16, 10)), col("#2a2430"), M4(D[0] + dx, dh + 0.08, D[2] - 0.45)); }
  b.add(rod(V(D[0] + 1.2, dh + 0.17, D[2] - 0.45), V(D[0] + 1.35, dh + 0.62, D[2] - 0.5), 0.012, 0.008, 4), col("#f6f0e0"));
  // the chair behind the desk (Locke sits on it), a rug, a wastebasket with crumpled paper, a coat stand
  rb(b, woodM("#3a2012"), D[0] - 0.6, D[0] + 0.6, 0.0, 0.42, SPOT.LOCKE[2] - 0.45, SPOT.LOCKE[2] + 0.45, 0.04); rb(b, woodM("#3a2012"), D[0] - 0.6, D[0] + 0.6, 0.42, 1.8, SPOT.LOCKE[2] - 0.62, SPOT.LOCKE[2] - 0.5, 0.04);
  rb(b, texM("officeRug", () => P.carpetHD("#2f6a7a", "#e0b050")), -3.2, 3.2, 0, 0.03, -7.2, 1.0, 0.005, 2);
  b.add(cached("bin", () => new THREE.CylinderGeometry(0.36, 0.3, 0.7, 12, 1, true)), woodM("#8a5a34"), M4(2.6, 0.35, -4.9)); for (let k = 0; k < 6; k++) b.add(cached("crum", () => new THREE.IcosahedronGeometry(0.14, 1)), col("#f7f1de"), M4(2.6 + 0.12 * Math.cos(k * 2.1), 0.72 + 0.04 * (k % 2), -4.9 + 0.12 * Math.sin(k * 2.1)));
  b.add(rod(V(-6.0, 0, 3.4), V(-6.0, 3.2, 3.4), 0.05, 0.05, 6), woodM("#3a2012"));
  // a gas lamp on the wall + a hanging clock face with no numerals
  b.add(rod(V(-6.9, 3.4, -6.0), V(-6.4, 3.4, -6.0), 0.03, 0.03, 4), ironM("#2a2a30")); b.add(rbox(0.35, 0.5, 0.35, 0.05), glow("#ffd890", 2.0), M4(-6.3, 3.4, -6.0));
  b.add(cached("clk", () => new THREE.CylinderGeometry(0.55, 0.55, 0.12, 24).rotateX(Math.PI / 2)), col("#f4ecd8"), M4(5.5, 5.0, Z0 + 0.1)); for (let k = 0; k < 12; k++) b.add(cached("tick", () => new THREE.BoxGeometry(0.04, 0.12, 0.04)), col("#2a2430"), M4(5.5 + Math.sin(k * 0.5236) * 0.44, 5.0 + Math.cos(k * 0.5236) * 0.44, Z0 + 0.18, 0, -k * 0.5236));
  b.add(rod(V(5.5, 5.0, Z0 + 0.2), V(5.5, 5.35, Z0 + 0.2), 0.02, 0.02, 4), col("#2a2430")); b.add(rod(V(5.5, 5.0, Z0 + 0.2), V(5.75, 4.9, Z0 + 0.2), 0.02, 0.02, 4), col("#2a2430"));
  void r; void quad; void stoneM; void CREAM; void lathe; void plasterM; void brickM;
  sh.build(group, false); b.build(group, true);
  return { name: "office", group, tick: () => undefined };
};

// ---------------------------------------------------------------------------------------------------------------------------
// Herschel's study
// ---------------------------------------------------------------------------------------------------------------------------
export const STUDY = { X: 7, Z0: -10, Z1: 6, H: 5.4 };
const cityTex = () => ctex("studyWinTex", 256, 256, (g) => {
  const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "#1f2f78"); gr.addColorStop(0.7, "#6a5aa8"); gr.addColorStop(1, "#f0a86a"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  for (const [x, y, s] of [[40, 30, 2], [90, 60, 2.4], [200, 40, 2], [160, 24, 2.6], [230, 100, 2], [60, 100, 2.4]]) { g.fillStyle = "#fff"; g.beginPath(); g.arc(x, y, s, 0, 6.3); g.fill(); }
  g.fillStyle = "#ffe27a"; g.beginPath(); g.arc(150, 96, 30, 0, 6.3); g.fill();
});
export const buildStudy = (): SetRig => {
  const group = new THREE.Group(); group.name = "study";
  const sh = new Batch(), b = new Batch(), { X, Z0, Z1, H } = STUDY;
  const wall = texM("studyWallM", () => P.wallpaperHD("studyM", "#3f6a58", "#355a4a")), panel = texM("studyPanelM", () => P.panelHD("#5a3420"));
  room(sh, -X, X, Z0, Z1, H, texM("studyFloorM", () => P.planksHD()), wall, texM("studyCeilM", () => P.panelHD("#4a2c1a")), undefined, 2);
  rb(b, panel, -X, X, 0, 1.6, Z0, Z0 + 0.14, 0.01, 2); rb(b, panel, -X, -X + 0.14, 0, 1.6, Z0, Z1, 0.01, 2); rb(b, panel, X - 0.14, X, 0, 1.6, Z0, Z1, 0.01, 2);
  rb(b, col(GOLD), -X, X, 1.6, 1.7, Z0, Z0 + 0.18, 0.01); rb(b, col(GOLD), -X, -X + 0.18, 1.6, 1.7, Z0, Z1, 0.01);
  // the window in the left wall: a dusk sky with the Moon, drapes
  b.add(new THREE.PlaneGeometry(2.4, 3.2), new THREE.MeshBasicMaterial({ map: cityTex(), color: new THREE.Color(1.15, 1.15, 1.15) }), M4(-X + 0.03, 3.0, -2.2, Math.PI / 2));
  for (const dz of [-1.3, 1.3]) rb(b, woodM("#e8dcc0"), -X, -X + 0.2, 1.3, 4.7, -2.2 + dz - 0.08, -2.2 + dz + 0.08, 0.02); rb(b, woodM("#e8dcc0"), -X, -X + 0.2, 4.6, 4.75, -3.5, -0.9, 0.02); rb(b, woodM("#e8dcc0"), -X, -X + 0.2, 3.0, 3.1, -3.5, -0.9, 0.02);
  for (const dz of [-2.0, 2.0]) rb(b, col("#8a1e26"), -X + 0.1, -X + 0.5, 0.3, 4.9, -2.2 + dz - 0.4, -2.2 + dz + 0.4, 0.05);
  // bookcases on the back wall (left) and the right wall
  rb(b, woodM("#3a2012"), -6.4, -2.6, 0, 4.8, Z0, Z0 + 0.5, 0.03, 1); b.add(new THREE.PlaneGeometry(3.6, 4.5), spineTex(8), M4(-4.5, 2.4, Z0 + 0.52));
  rb(b, woodM("#3a2012"), X - 0.5, X, 0, 4.6, -3.0, 2.0, 0.03, 1); b.add(new THREE.PlaneGeometry(4.8, 4.3), spineTex(9), M4(X - 0.52, 2.3, -0.5, -Math.PI / 2));
  // the fireplace on the back wall: stone, a glowing fire, a mantel with a clock (no numerals)
  rb(b, stoneM("#8a7a68"), 1.0, 5.0, 0, 3.6, Z0, Z0 + 0.7, 0.05, 1); rb(b, col("#1a1216"), 2.0, 4.0, 0, 1.9, Z0 + 0.65, Z0 + 0.72, 0.02); b.add(new THREE.PlaneGeometry(1.7, 1.2), glow("#ff9a3a", 2.4), M4(3.0, 0.9, Z0 + 0.74));
  b.add(cached("flameC", () => new THREE.ConeGeometry(0.4, 1.0, 6)), glow("#ffd060", 2.8), M4(3.0, 0.7, Z0 + 0.8)); rb(b, woodM("#4a2c1a"), 0.8, 5.2, 3.6, 3.8, Z0, Z0 + 0.9, 0.03, 1);
  b.add(cached("mclk", () => new THREE.CylinderGeometry(0.4, 0.4, 0.14, 20).rotateX(Math.PI / 2)), shiny(GOLD, 70), M4(3.0, 4.2, Z0 + 0.5)); b.add(cached("mclkF", () => new THREE.CircleGeometry(0.32, 20)), col("#f4ecd8"), M4(3.0, 4.2, Z0 + 0.58));
  // the desk (left back) with papers, a globe, a candle
  const D = SPOT.DESK_S;
  rb(b, shiny("#4a2a18", 40), D[0] - 1.6, D[0] + 1.6, 0.0, 0.72, D[2] - 0.8, D[2] + 0.8, 0.04); rb(b, shiny("#5a3420", 40), D[0] - 1.75, D[0] + 1.75, 0.72, 0.8, D[2] - 0.95, D[2] + 0.95, 0.03);
  for (let k = 0; k < 5; k++) rb(b, texM("stackPaper", stackTex), D[0] - 1.2 + 0.45 * k, D[0] - 0.8 + 0.45 * k, 0.8 + 0.012 * k, 0.82 + 0.012 * k, D[2] + 0.2 - 0.1 * (k % 3), D[2] + 0.6 - 0.1 * (k % 3), 0.005, 0.5, 0.25 * (k - 2));
  b.add(rod(V(D[0] + 1.3, 0.8, D[2] - 0.5), V(D[0] + 1.3, 1.12, D[2] - 0.5), 0.05, 0.05, 6), shiny(GOLD, 70)); b.add(cached("fl", () => new THREE.SphereGeometry(0.07, 6, 5)), glow("#ffd890", 2.2), M4(D[0] + 1.3, 1.16, D[2] - 0.5));
  rb(b, woodM("#3a2012"), D[0] - 0.55, D[0] + 0.55, 0.0, 0.5, D[2] - 1.9, D[2] - 1.1, 0.04); rb(b, woodM("#3a2012"), D[0] - 0.55, D[0] + 0.55, 0.5, 1.8, D[2] - 2.0, D[2] - 1.9, 0.04);
  // the armchair (red wingback) by the fireplace, a footstool, a round table with the tea, a floor lamp; the rug
  const A = SPOT.ARMCHAIR;
  rb(b, col("#7a2a2e"), A[0] - 0.85, A[0] + 0.85, 0.25, 0.6, A[2] - 0.8, A[2] + 0.8, 0.14); rb(b, col("#7a2a2e"), A[0] - 0.85, A[0] + 0.85, 0.4, 1.9, A[2] - 0.95, A[2] - 0.6, 0.14); for (const s of [-1, 1]) rb(b, col("#662226"), A[0] + s * 0.85 - 0.14, A[0] + s * 0.85 + 0.14, 0.3, 1.2, A[2] - 0.85, A[2] + 0.8, 0.1);
  for (const [dx, dz] of [[-0.7, -0.7], [0.7, -0.7], [-0.7, 0.7], [0.7, 0.7]]) rb(b, woodM("#3a2012"), A[0] + dx - 0.05, A[0] + dx + 0.05, 0, 0.27, A[2] + dz - 0.05, A[2] + dz + 0.05, 0.01);
  rb(b, col("#662226"), A[0] - 0.5, A[0] + 0.5, 0.0, 0.4, A[2] + 1.4, A[2] + 2.1, 0.12);
  b.add(cached("rt", () => new THREE.CylinderGeometry(0.5, 0.5, 0.06, 18)), woodM("#5a3420"), M4(5.4, 0.78, -3.6)); b.add(rod(V(5.4, 0, -3.6), V(5.4, 0.78, -3.6), 0.07, 0.05, 6), woodM("#3a2012"));
  b.add(cached("cupT", () => new THREE.CylinderGeometry(0.1, 0.07, 0.11, 10)), col("#f8f4ea"), M4(5.3, 0.87, -3.55)); b.add(cached("potT", () => new THREE.SphereGeometry(0.15, 10, 8)), col("#e8e0d0"), M4(5.6, 0.92, -3.7));
  b.add(rod(V(6.3, 0, -1.2), V(6.3, 3.0, -1.2), 0.04, 0.04, 6), woodM("#3a2012")); b.add(cached("flamp", () => new THREE.CylinderGeometry(0.2, 0.34, 0.4, 12, 1, true)), glow("#ffe0a0", 1.6), M4(6.3, 3.1, -1.2));
  rb(b, texM("studyRugM", () => P.carpetHD("#8a1e26", "#e0b050")), -5.2, 5.4, 0, 0.03, -9.0, 1.6, 0.005, 2);
  // the telescope at the left window: a brass tube on a tripod, aimed up through the window
  const T = SPOT.TELE_S, tp = V(T[0], 1.6, T[2]), td = V(-0.6, 0.62, -0.5).normalize();
  b.add(rod(tp.clone().addScaledVector(td, -1.0), tp.clone().addScaledVector(td, 1.5), 0.17, 0.2, 14), shiny("#d9a83a", 80)); b.add(rod(tp.clone().addScaledVector(td, 1.4), tp.clone().addScaledVector(td, 1.7), 0.23, 0.23, 14), shiny("#8a6a1e", 60));
  b.add(rod(tp.clone().addScaledVector(td, -1.2), tp.clone().addScaledVector(td, -0.9), 0.07, 0.07, 8), col("#2a2a30"));
  for (const [dx, dz] of [[0.6, 0.5], [-0.5, 0.7], [0.1, -0.7]]) b.add(rod(V(T[0] + dx, 0, T[2] + dz), V(T[0], 1.5, T[2]), 0.04, 0.05, 6), woodM("#3a2012"));
  // a globe and a few books on the desk's side table
  b.add(cached("globeM", () => new THREE.SphereGeometry(0.4, 14, 10)), texM("globeStudy", () => ctex("globeStudyT", 256, 128, (g) => { g.fillStyle = "#3a8ad8"; g.fillRect(0, 0, 256, 128); g.fillStyle = "#5aaa4a"; for (const [x, y, w, h] of [[30, 30, 60, 50], [110, 50, 50, 50], [180, 28, 56, 36]]) g.fillRect(x, y, w, h); })), M4(-6.1, 1.05, -8.4));
  b.add(rod(V(-6.1, 0, -8.4), V(-6.1, 0.65, -8.4), 0.05, 0.05, 6), woodM("#3a2012"));
  sh.build(group, false); b.build(group, true);
  void EV;
  return { name: "study", group, tick: () => undefined };
};
