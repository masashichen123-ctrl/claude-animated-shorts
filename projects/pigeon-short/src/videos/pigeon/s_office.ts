// The offices (owner: sets).
// OFFICE (1943 funding office): mahogany panelling, tan wallpaper, a deep-blue carpet, a big polished desk, two flags, an eagle
//   painting, a sunny window with blinds, a globe and a filing cabinet.
// DESK: a drafting desk with the nose-cone blueprint (live: the red cancel X is stamped onto it) and a wall calendar (page flips: marks only).
// NAVY (1948): white and navy, brass, a big desk, a thick eagle-crest folder that opens onto the nose-cone drawing (live), flags, a window
//   with an outside stone ledge where the pigeon stands, sky behind it.
// MODERN: a bright open-plan office: a glass window wall with a skyline, white desks with monitors, orange chairs, plants.
import * as THREE from "three";
import * as P from "./paint";
import { ctex } from "./paint";
import { Batch, M4, rbox, rb, col, texM, glow, rod, cached, lathe, V, quad, ground, woodM, shiny, SetRig } from "./build";
import { SPOT, EV, calFlips, glide, clamp01 } from "./story";
import { brassM, steelL, steelD, goldM, chromeM } from "./mat";
import { plasterM, panelM, Hole, CREAM, gloss, wallPlate } from "./setkit";
import { room, windowIn, pendant, deskLamp, execDesk, officeChair, filingCabinet, flagPole, plantPot, floorWood, jarShelf } from "./kit2";
import { live, redraw, blueprint, calendarPage, eagleEmblem, Live } from "./pics";

const eagleTex = (key: string, bg: string) => ctex("eagle" + key, 512, 512, (g) => { g.fillStyle = bg; g.fillRect(0, 0, 512, 512); eagleEmblem(g, 512, 512); });
/** a painted sky + skyline backdrop (a big unlit plane); crop = how much sky vs towers (0 = towers low) */
export const skyBackdrop = (key: string, towers: number) => {
  const m = new THREE.MeshBasicMaterial({ map: ctex("skyBack" + key, 1024, 1024, (g, r) => {
    const gr = g.createLinearGradient(0, 0, 0, 1024); gr.addColorStop(0, "#2f6fd0"); gr.addColorStop(0.55, "#7fb2ea"); gr.addColorStop(1, "#d6e8f6"); g.fillStyle = gr; g.fillRect(0, 0, 1024, 1024);
    for (let k = 0; k < 9; k++) { const x = r() * 1024, y = 120 + r() * 520, s = 60 + r() * 90; g.fillStyle = "rgba(255,255,255,0.95)"; for (let j = 0; j < 5; j++) { g.beginPath(); g.ellipse(x + j * s * 0.5, y + (j % 2) * 12, s * 0.7, s * 0.34, 0, 0, 7); g.fill(); } }
    for (let i = 0; i < 18 * towers; i++) { const w = 50 + r() * 70, h = 90 + r() * 360 * towers, x = r() * 1024; g.fillStyle = ["#9db6d2", "#b4c6dc", "#88a2c4"][i % 3]; g.fillRect(x, 1024 - h, w, h); g.fillStyle = "rgba(255,255,255,0.35)"; for (let yy = 1024 - h + 14; yy < 1010; yy += 26) for (let xx = x + 8; xx < x + w - 10; xx += 18) g.fillRect(xx, yy, 8, 12); }
  }), color: new THREE.Color(0.94, 0.94, 0.96) });
  m.userData.bloom = false; return m;
};
// ---------------- the wall calendar: a page flips about its top edge ----------------
const calTexs = () => [0, 1, 2, 3, 4, 5, 6].map((v) => texM("calPage" + v, () => ctex("calTex" + v, 256, 320, (g) => calendarPage(g, 256, 320, v))));
export type Cal = { group: THREE.Group; update: (n: number, u: number) => void };
export const makeCalendar = (b: Batch, parent: THREE.Group, x: number, y: number, z: number, s = 1): Cal => {
  const g = new THREE.Group(), W = 0.78 * s, Hh = 0.98 * s, tx = calTexs();
  const pm = (i: number) => new THREE.MeshBasicMaterial({ map: tx[i].map, color: new THREE.Color(0.9, 0.88, 0.82), side: THREE.DoubleSide });
  const base = new THREE.Mesh(new THREE.PlaneGeometry(W, Hh), pm(1)), flip = new THREE.Mesh(new THREE.PlaneGeometry(W, Hh), pm(0)); base.material.userData.bloom = false; flip.material.userData.bloom = false;
  base.position.set(0, -Hh / 2, 0.02); const piv = new THREE.Group(); piv.position.set(0, 0, 0.045); flip.position.set(0, -Hh / 2, 0); piv.add(flip);
  g.add(base, piv); g.position.set(x, y + Hh, z); parent.add(g);
  rb(b, col("#3a2a28"), x - W / 2 - 0.05, x + W / 2 + 0.05, y - 0.05, y + Hh + 0.08, z - 0.03, z + 0.012, 0.02);
  for (const dx of [-0.2, 0.2]) b.add(cached("calRing", () => new THREE.TorusGeometry(0.035, 0.012, 6, 12)), steelL(), M4(x + dx * s, y + Hh + 0.0, z + 0.05));
  b.add(rod(V(x - 0.04 * s, y + Hh + 0.1, z + 0.02), V(x + 0.04 * s, y + Hh + 0.1, z + 0.02), 0.02, 0.02, 5), col("#c8372e"));
  return {
    group: g,
    update: (n, u) => {
      const k = ((n % 6) + 6) % 6;
      (base.material as THREE.MeshBasicMaterial).map = tx[(k + 1) % 6].map; (flip.material as THREE.MeshBasicMaterial).map = tx[k].map;
      piv.visible = u > 0 && u < 1; piv.rotation.x = -Math.PI * 0.98 * glide(u);
    },
  };
};

// =================================================================================================================
// OFFICE (funding)
// =================================================================================================================
export const buildOffice = (): SetRig => {
  const group = new THREE.Group(), sh = new Batch(), cb = new Batch(), b = new Batch();
  const X0 = -5, X1 = 5, Z0 = -6, Z1 = 5, H = 4.0, D = SPOT.DESK8;
  const win: Hole = { u0: 1.4, u1: 3.9, v0: 1.0, v1: 3.2 };
  const wp = texM("fundWp", () => P.wallpaperHD("fund", "#d8c49a", "#a8814e"));
  const pl = room(sh, cb, { X0, X1, Z0, Z1, H, back: wp, left: wp, right: wp, front: wp, floor: texM("fundCarpet", () => P.carpetHD("#25427a", "#e0b050")), ceil: plasterM("#d8c8a0"), holes: { right: [win] }, floorTile: 2 });
  windowIn(sh, win, pl.right, "#ffe2a8", 2.0, 2, 1);
  const pan = panelM("#6a2e1e");
  for (const [x0, x1, z0, z1] of [[X0, X1, Z0, Z0 + 0.1], [X0, X0 + 0.1, Z0, Z1], [X1 - 0.1, X1, Z0, Z1]] as [number, number, number, number][]) rb(sh, pan, x0, x1, 0, 1.2, z0, z1, 0.02, 2);
  rb(sh, woodM("#4a2412"), X0, X1, 1.2, 1.28, Z0, Z0 + 0.14, 0.015);
  // blinds in the window (thin slats)
  for (let k = 0; k < 9; k++) { const y = 1.15 + k * 0.22; b.add(new THREE.PlaneGeometry(2.4, 0.16).rotateY(-Math.PI / 2).rotateZ(0).translate(X1 - 0.4, y, (win.u0 + win.u1) / 2 + Z0 + 0.0), col("#f4e8c8", THREE.DoubleSide)); }
  // flags + the eagle painting on the back wall
  flagPole(b, -2.7, Z0 + 0.5, 0.95); flagPole(b, 2.2, Z0 + 0.5, 0.95);
  const pm = new THREE.MeshBasicMaterial({ map: eagleTex("fund", "#16264a"), color: new THREE.Color(0.9, 0.9, 0.9) }); pm.userData.bloom = false;
  const pic = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 1.1), pm); pic.position.set(-0.2, 2.6, Z0 + 0.1); group.add(pic);
  rb(b, brassM(), -0.2 - 0.6, -0.2 + 0.6, 2.6 - 0.6, 2.6 + 0.6, Z0 + 0.0, Z0 + 0.07, 0.03);
  // the desk, the official's chair, a banker's lamp, a globe, a filing cabinet, a plant, a rug under the desk
  execDesk(b, D[0], D[2], 3.2, 1.3, D[1]); deskLamp(b, D[0] - 1.2, D[1], D[2] - 0.2, 0); officeChair(b, 0.9, -3.3, 0, "#2a4a6a", 1.2);
  b.add(cached("globeBall", () => new THREE.SphereGeometry(0.2, 16, 12)), col("#3a8ad0"), M4(D[0] + 1.25, D[1] + 0.36, D[2] - 0.2)); b.add(rod(V(D[0] + 1.25, D[1], D[2] - 0.2), V(D[0] + 1.25, D[1] + 0.2, D[2] - 0.2), 0.02, 0.02, 5), brassM());
  b.add(cached("globeLand", () => new THREE.SphereGeometry(0.205, 10, 8).scale(1, 1, 1)), col("#6ab060"), M4(D[0] + 1.25, D[1] + 0.4, D[2] - 0.12, 0, 0, 0, [0.6, 0.5, 0.6]));
  filingCabinet(b, -3.8, -4.6, 1.5, 0.6, 0.6, "#6a7a68"); filingCabinet(b, -3.15, -4.6, 1.5, 0.6, 0.6, "#6a7a68"); plantPot(b, 3.9, -4.5, 1.4);
  b.add(new THREE.CircleGeometry(2.0, 36).rotateX(-Math.PI / 2).translate(0, 0.012, -0.5), texM("fundRug", () => P.carpetHD("#7a2a2e", "#e8c060")));
  pendant(b, -1.0, H, 3.2, -1.0, "#1f6a4a"); pendant(b, 1.4, H, 3.2, -1.6, "#1f6a4a");
  sh.build(group, false); cb.build(group, false); b.build(group, true);
  return { name: "office", group };
};

// =================================================================================================================
// DESK (blueprint + calendar)
// =================================================================================================================
type DeskRig = SetRig & { bp: Live; cal: Cal };
export const buildDesk = (): DeskRig => {
  const group = new THREE.Group(), sh = new Batch(), cb = new Batch(), b = new Batch();
  const X0 = -3.2, X1 = 3.2, Z0 = -2.0, Z1 = 3.0, H = 3.6, BP = SPOT.BP, C = SPOT.CAL;
  room(sh, cb, { X0, X1, Z0, Z1, H, back: texM("deskWp", () => P.wallpaperHD("desk", "#c8b890", "#a08a60")), left: plasterM("#d8c8a0"), right: plasterM("#d8c8a0"), front: plasterM("#d8c8a0"), floor: floorWood("#7a4a2a"), ceil: plasterM("#d0c098") });
  rb(sh, panelM("#5a3220"), X0, X1, 0, 1.0, Z0, Z0 + 0.1, 0.02, 2);
  // the drafting desk: a big oak top, legs, a lamp; the blueprint on it
  rb(b, woodM("#8a5a34"), -1.6, 1.6, 0.8, 0.9, -1.5, 1.1, 0.03);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) rb(b, woodM("#5a3a22"), sx * 1.45 - 0.07, sx * 1.45 + 0.07, 0, 0.8, sz * 1.0 - 0.07 - 0.2, sz * 1.0 + 0.07 - 0.2, 0.02);
  const bp = live(1024, 768), bm = new THREE.MeshBasicMaterial({ map: bp.tex, color: new THREE.Color(0.86, 0.9, 0.95) }); bm.userData.bloom = false;
  const bpm = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.2).rotateX(-Math.PI / 2), bm); bpm.position.set(BP[0], BP[1] + 0.005, BP[2]); group.add(bpm);
  rb(b, col("#2a4a8a"), BP[0] - 0.84, BP[0] + 0.84, 0.9, 0.915, BP[2] - 0.64, BP[2] + 0.64, 0.005);
  deskLamp(b, -1.2, 0.9, -1.2, 0); b.add(cached("inkwell", () => new THREE.CylinderGeometry(0.07, 0.08, 0.1, 10)), col("#1a1a2a"), M4(1.3, 0.95, -1.1)); rb(b, col("#c8372e"), 1.0, 1.15, 0.9, 0.95, 0.4, 0.8, 0.01);
  // the wall calendar above the desk
  const cal = makeCalendar(b, group, C[0], C[1] - 0.5, C[2], 1.2);
  pendant(b, 0, H, 2.8, -0.2, "#c8372e", 2.2, "#ffd890");
  sh.build(group, false); cb.build(group, false); b.build(group, true);
  return { name: "desk", group, bp, cal, tick: (t, id, f) => {
    const x = id === 9 && f >= EV.STAMP9 ? Math.min(1, (f - EV.STAMP9 + 1) / 3) : 0;
    redraw(bp, "b" + Math.round(x * 6), (g, w, h) => blueprint(g, w, h, x));
    const c = calFlips(9, f); cal.update(c.n, c.u); void t;
  } };
};

// =================================================================================================================
// NAVY (1948)
// =================================================================================================================
type NavyRig = SetRig & { cover: THREE.Group; paper: Live; ledge: THREE.Group };
export const buildNavy = (): NavyRig => {
  const group = new THREE.Group(), sh = new Batch(), cb = new Batch(), b = new Batch();
  const X0 = -4.2, X1 = 4.2, Z0 = -5.0, Z1 = 4.0, H = 3.8, W = SPOT.NWIN, ND = SPOT.NDESK;
  const win: Hole = { u0: W[0] - 0.85, u1: W[0] + 0.85, v0: 1.2, v1: 3.0 };
  const pl = room(sh, cb, { X0, X1, Z0, Z1, H, back: plasterM("#f2eee2"), left: plasterM("#f2eee2"), right: plasterM("#f2eee2"), front: plasterM("#f2eee2"), floor: floorWood("#6a4228"), ceil: plasterM("#e8e2d0"), holes: { back: [win] } });
  surroundOnly(sh, win, pl.back);
  const navyP = panelM("#1f3a6a");
  rb(sh, navyP, X0, X1, 0, 1.2, Z0, Z0 + 0.1, 0.02, 2); rb(sh, navyP, X0, X0 + 0.1, 0, 1.2, Z0, Z1, 0.02, 2); rb(sh, navyP, X1 - 0.1, X1, 0, 1.2, Z0, Z1, 0.02, 2);
  rb(sh, goldM(), X0, X1, 1.2, 1.25, Z0, Z0 + 0.13, 0.01);
  // the window: the sky backdrop far behind the stone ledge; the ledge passes through the wall
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(9, 6), skyBackdrop("navy", 0.5)); sky.position.set(W[0], 2.2, Z0 - 7); group.add(sky);
  const ledge = new THREE.Group(), lb = new Batch();
  rb(lb, texM("ledgeStone", () => P.stoneBlockHD("#bdb6a4")), W[0] - 1.0, W[0] + 1.0, 1.1, 1.22, Z0 - 0.7, Z0 + 0.05, 0.03);
  rb(lb, texM("ledgeStone", () => P.stoneBlockHD("#bdb6a4")), W[0] - 1.05, W[0] + 1.05, 1.0, 1.1, Z0 - 0.75, Z0 - 0.4, 0.03);
  lb.build(ledge, true); group.add(ledge);
  // flags (the Stars and Stripes + a navy blue one), an eagle painting, the big desk, the officer's chair, a ship model, a globe
  flagPole(b, -2.6, Z0 + 0.5, 0.95); flagPole(b, -1.5, Z0 + 0.5, 0.95);
  const pm = new THREE.MeshBasicMaterial({ map: eagleTex("navy", "#f2eee2"), color: new THREE.Color(0.9, 0.9, 0.9) }); pm.userData.bloom = false;
  const pic = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.9), pm); pic.position.set(-3.4, 2.5, Z0 + 0.1); group.add(pic); rb(b, brassM(), -3.4 - 0.5, -3.4 + 0.5, 2.0, 3.0, Z0, Z0 + 0.07, 0.03);
  execDesk(b, ND[0], ND[2], 3.0, 1.2, ND[1], woodM("#5a3220"), woodM("#6a3a24")); rb(b, col("#1a1a2a"), 0.3, 0.55, ND[1], ND[1] + 0.035, -2.0, -1.78, 0.01); rb(b, col("#c8372e"), 0.32, 0.53, ND[1] + 0.035, ND[1] + 0.045, -1.98, -1.8, 0.004); officeChair(b, 0, -3.6, 0, "#1f3a6a", 1.2);
  deskLamp(b, ND[0] + 1.1, ND[1], ND[2] - 0.3, 0);
  b.add(cached("shipHull", () => new THREE.CylinderGeometry(0.1, 0.06, 0.8, 8).rotateZ(Math.PI / 2)), col("#2a3a5a"), M4(ND[0] - 1.1, ND[1] + 0.12, ND[2] - 0.3)); rb(b, col("#f4f0e6"), ND[0] - 1.2, ND[0] - 1.0, ND[1] + 0.16, ND[1] + 0.32, ND[2] - 0.34, ND[2] - 0.26, 0.01);
  // the folder: a navy base, a cover that swings open on the spine (x = -0.4), the drawing paper inside (live)
  const FX = 0.0, FY = ND[1] + 0.012, FZ = -1.95;
  rb(b, col("#1f3a6a"), FX - 0.4, FX + 0.4, ND[1], FY + 0.04, FZ - 0.5, FZ + 0.5, 0.01);
  const paper = live(512, 640), pmat = new THREE.MeshBasicMaterial({ map: paper.tex, color: new THREE.Color(0.9, 0.92, 0.95) }); pmat.userData.bloom = false;
  const pp = new THREE.Mesh(new THREE.PlaneGeometry(0.74, 0.92).rotateX(-Math.PI / 2), pmat); pp.position.set(FX, FY + 0.048, FZ); group.add(pp);
  const cover = new THREE.Group(), cbat = new Batch();
  cbat.add(rbox(0.8, 0.04, 1.0, 0.01), col("#1f3a6a"), M4(0.4, 0, 0));
  cbat.build(cover, true);
  const em = new THREE.MeshBasicMaterial({ map: eagleTex("cover", "#1f3a6a"), color: new THREE.Color(0.9, 0.9, 0.9) }); em.userData.bloom = false;
  const ep = new THREE.Mesh(new THREE.PlaneGeometry(0.6, 0.6).rotateX(-Math.PI / 2), em); ep.position.set(0.4, 0.024, 0); cover.add(ep);
  cover.position.set(FX - 0.4, FY + 0.045, FZ); group.add(cover);
  pendant(b, -0.8, H, 3.0, -1.2, "#1f3a6a", 2.2, "#fff0c8"); pendant(b, 1.6, H, 3.0, -2.4, "#1f3a6a", 2.2, "#fff0c8");
  sh.build(group, false); cb.build(group, false); b.build(group, true);
  return { name: "navy", group, cover, paper, ledge, tick: (t, id, f) => {
    const o = id === 11 ? glide((f - EV.FOLDER11 + 4) / 10) : 0;
    cover.rotation.z = -Math.PI * 0.985 * o; // lifts about the spine (z axis) and lies flat on the left
    const sh2 = id === 11 && f >= EV.STAMP11[1] ? Math.min(1, (f - EV.STAMP11[1] + 1) / 3) : 0, shown = id === 11 && f >= EV.DRAWING11 ? 1 : 0;
    redraw(paper, `p${shown}${Math.round(sh2 * 4)}`, (g, w, h) => {
      g.fillStyle = "#f6f0dc"; g.fillRect(0, 0, w, h);
      if (shown) { g.save(); g.translate(w * 0.5, h * 0.42); const s = w / 1024 * 0.78; g.scale(s, s); g.translate(-512, -384); blueprint(g, 1024, 768, 0); g.restore(); }
      if (sh2 > 0) { g.save(); g.globalAlpha = Math.min(1, sh2 * 1.6); g.translate(w * 0.5, h * 0.78); g.rotate(-0.1); eagleEmblem(g, 300, 300, "#16264a", "#e2b340", true); g.restore(); }
    });
    void t;
  } };
};
const surroundOnly = (b: Batch, h: Hole, pl: THREE.Matrix4) => {
  const fr = col("#f4efe2"), t = 0.14, d = 0.16, cx = (h.u0 + h.u1) / 2;
  b.add(rbox(t, h.v1 - h.v0 + t, d, 0.02).translate(h.u0 - t / 2, (h.v0 + h.v1) / 2, d / 2 - 0.02), fr, pl);
  b.add(rbox(t, h.v1 - h.v0 + t, d, 0.02).translate(h.u1 + t / 2, (h.v0 + h.v1) / 2, d / 2 - 0.02), fr, pl);
  b.add(rbox(h.u1 - h.u0 + 2 * t, t, d, 0.02).translate(cx, h.v1 + t / 2, d / 2 - 0.02), fr, pl);
  b.add(rbox(h.u1 - h.u0 + 2 * t + 0.1, t * 0.9, d + 0.1, 0.02).translate(cx, h.v0 - t * 0.4, d / 2 + 0.02), fr, pl);
  for (const f of [1 / 3, 2 / 3]) b.add(rbox(0.05, h.v1 - h.v0, 0.05, 0.01).translate(h.u0 + (h.u1 - h.u0) * f, (h.v0 + h.v1) / 2, 0.0), fr, pl);
};

// =================================================================================================================
// MODERN office
// =================================================================================================================
export const buildModern = (): SetRig => {
  const group = new THREE.Group(), sh = new Batch(), cb = new Batch(), b = new Batch();
  const X0 = -5.5, X1 = 5.5, Z0 = -6, Z1 = 4, H = 3.7;
  const win: Hole = { u0: -4.6, u1: 4.6, v0: 0.5, v1: 3.4 };
  const pl = room(sh, cb, { X0, X1, Z0, Z1, H, back: plasterM("#f4f4f2"), left: plasterM("#eef0f2"), right: plasterM("#eef0f2"), front: plasterM("#eef0f2"), floor: gloss("modOffFloor", () => ({ map: P.tileHD("#e8dcc8", "#d8caae"), color: "#ffffff", shininess: 40, specular: new THREE.Color("#a8b8d8") })), ceil: plasterM("#f4f4f2"), holes: { back: [win] }, floorTile: 2 });
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(40, 26), skyBackdrop("modern", 1)); sky.position.set(0, 7, Z0 - 24); group.add(sky);
  // glass wall mullions
  for (let k = 0; k <= 4; k++) b.add(rbox(0.07, 2.9, 0.08, 0.01).translate(win.u0 + k * 2.3, 1.95, Z0 + 0.05), col("#e8ecf0"));
  rb(b, col("#e8ecf0"), -4.7, 4.7, 0.42, 0.5, Z0, Z0 + 0.12, 0.01); rb(b, col("#e8ecf0"), -4.7, 4.7, 3.4, 3.5, Z0, Z0 + 0.12, 0.01);
  const desk = (x: number, z: number, w = 1.8, mx = 0) => {
    rb(b, col("#f6f6f4"), x - w / 2, x + w / 2, 0.72, 0.78, z - 0.45, z + 0.45, 0.02);
    for (const sx of [-1, 1]) rb(b, col("#c8ccd0"), x + sx * (w / 2 - 0.05) - 0.03, x + sx * (w / 2 - 0.05) + 0.03, 0, 0.72, z - 0.4, z - 0.34, 0.01), rb(b, col("#c8ccd0"), x + sx * (w / 2 - 0.05) - 0.03, x + sx * (w / 2 - 0.05) + 0.03, 0, 0.72, z + 0.34, z + 0.4, 0.01);
    rb(b, col("#2a2e36"), x + mx - 0.32, x + mx + 0.32, 0.9, 1.34, z - 0.22, z - 0.18, 0.02); b.add(rbox(0.56, 0.36, 0.01, 0.005).translate(x + mx, 1.12, z - 0.17), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.35, 0.78, 0.9) }));
    rb(b, col("#2a2e36"), x + mx - 0.04, x + mx + 0.04, 0.78, 0.9, z - 0.22, z - 0.16, 0.01); rb(b, col("#fafafa"), x - 0.22, x + 0.22, 0.78, 0.8, z + 0.0, z + 0.2, 0.005);
  };
  const M = SPOT.MWORK;
  desk(M[0], M[2], 1.8, -0.62); desk(M[0] - 3.2, M[2] - 0.4); desk(M[0] + 3.2, M[2] - 0.4); desk(M[0] + 1.0, M[2] - 3.0); desk(M[0] - 2.2, M[2] - 3.0);
  officeChair(b, M[0], M[2] - 0.75, 0, "#f08a28", 1.0); officeChair(b, M[0] - 3.2, M[2] - 1.15, 0, "#2aa8a0", 1.0); officeChair(b, M[0] + 3.2, M[2] - 1.15, 0, "#f08a28", 1.0);
  plantPot(b, -4.4, -4.6, 1.7, "#3f9a46"); plantPot(b, 4.5, -4.2, 1.5, "#56ae4c"); plantPot(b, 2.2, 1.6, 1.0, "#3f9a46");
  for (const [x, z] of [[-2.2, -2.2], [1.4, -2.0], [3.6, -1.0]] as [number, number][]) b.add(new THREE.PlaneGeometry(1.8, 0.9).rotateX(Math.PI / 2).translate(x, H - 0.02, z), glow("#f4f8ff", 1.5));
  rb(b, col("#f08a28"), -5.5, -5.2, 0.0, 2.6, -2.6, -1.0, 0.02);  // an orange partition panel on the left
  sh.build(group, false); cb.build(group, false); b.build(group, true);
  return { name: "modern", group };
};
void gloss; void ground; void chromeM; void steelD; void lathe; void shiny; void quad; void CREAM; void wallPlate; void windowIn; void jarShelf; void floorWood; void clamp01; void ({} as THREE.Mesh);
