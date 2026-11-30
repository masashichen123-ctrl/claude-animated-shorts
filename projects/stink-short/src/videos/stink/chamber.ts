// The debating chamber (owner: sets): green leather benches in tiers, oak panelling, tall gothic windows, the table of the House with
// despatch boxes and the mace, the Speaker's chair, the soaked green curtains (hung by the tick in segment 8), the river picture.
import * as THREE from "three";
import * as P from "./paint";
import { ctex } from "./paint";
import { Batch, M4, rb, col, texM, glow, lam, rod, cached, woodM, shiny, SetRig, unlit, plate } from "./build";
import { SPOT, EV, glide } from "./story";
import { stoneM, ironM, CREAM, GOLD, gwin, benchBlock, chandelier, room, drapeGeo, gothicGeo } from "./kit";

export const CH = { X: 11, Z0: -18, Z1: 8, H: 11 };
export const buildChamber = (): SetRig => {
  const b = new Batch(), sh = new Batch(), lb = new Batch(), H = CH.H;
  const oak = texM("oakPanel", () => P.panelHD("#6e4428")), wall = texM("chamWall", () => P.plasterHD("#d9c49a")), floor = texM("chamFloor", () => P.planksHD());
  room(sh, -CH.X, CH.X, CH.Z0, CH.Z1, H, floor, wall, texM("chamCeil", () => P.panelHD("#5a3a24")));
  // oak wainscot up to 3.3 m, a gold dado rail, cornice
  rb(b, oak, -CH.X, CH.X, 0, 3.3, CH.Z0, CH.Z0 + 0.1, 0.01, 2); rb(b, oak, -CH.X, -CH.X + 0.1, 0, 3.3, CH.Z0, CH.Z1, 0.01, 2); rb(b, oak, CH.X - 0.1, CH.X, 0, 3.3, CH.Z0, CH.Z1, 0.01, 2);
  rb(b, col(GOLD), -CH.X, CH.X, 3.3, 3.45, CH.Z0, CH.Z0 + 0.14, 0.01); for (const s of [-1, 1]) rb(b, col(GOLD), s * CH.X - (s > 0 ? 0.14 : 0), s * CH.X + (s > 0 ? 0 : 0.14), 3.3, 3.45, CH.Z0, CH.Z1, 0.01);
  rb(b, col("#c9a066"), -CH.X, CH.X, H - 0.7, H, CH.Z0, CH.Z0 + 0.5, 0.02); for (const s of [-1, 1]) rb(b, col("#c9a066"), s * CH.X - (s > 0 ? 0.5 : 0), s * CH.X + (s > 0 ? 0 : 0.5), H - 0.7, H, CH.Z0, CH.Z1, 0.02);
  for (let z = CH.Z0 + 2; z < CH.Z1; z += 3) rb(b, oak, -CH.X, CH.X, H - 0.55, H, z, z + 0.35, 0.03, 2);   // ceiling beams
  // tall gothic windows on both side walls (the left ones get the curtains): sill 1.6, spring 4.0, built by winAt below
  const b2 = new Batch();
  const winAt = (s: number, z: number) => {
    const ry = s < 0 ? Math.PI / 2 : -Math.PI / 2, x = s * (CH.X - 0.05);
    const put = (g: THREE.BufferGeometry, m: THREE.Material, lm: THREE.Matrix4) => b2.add(g, m, M4(x, 0, z, ry).multiply(lm));
    put(gothicGeo(1.7, 4.0), glow("#d4e8ff", 1.5), M4(0, 1.6, 0.02));
    // ring + mullions
    put(cached("chWinRing", () => { const pts = (hw: number, y0: number, h: number) => { const q: THREE.Vector2[] = [new THREE.Vector2(-hw, y0), new THREE.Vector2(hw, y0), new THREE.Vector2(hw, y0 + h)]; for (let i = 1; i <= 10; i++) { const a = (Math.PI / 3) * (i / 10); q.push(new THREE.Vector2(-hw + 2 * hw * Math.cos(a), y0 + h + 2 * hw * Math.sin(a))); } for (let i = 9; i >= 1; i--) { const a = Math.PI - (Math.PI / 3) * (i / 10); q.push(new THREE.Vector2(hw + 2 * hw * Math.cos(a), y0 + h + 2 * hw * Math.sin(a))); } q.push(new THREE.Vector2(-hw, y0 + h)); return q; };
      const sp = new THREE.Shape(pts(1.95, 1.55, 4.0)); sp.holes.push(new THREE.Path(pts(1.7, 1.6, 4.0))); return new THREE.ExtrudeGeometry(sp, { depth: 0.2, bevelEnabled: false, curveSegments: 4 }); }), stoneM("#e6c690"), M4(0, 0, 0));
    put(cached("mull", () => new THREE.BoxGeometry(0.1, 7.2, 0.12)), stoneM("#e6c690"), M4(0, 4.9, 0.08));
    put(cached("tran", () => new THREE.BoxGeometry(3.6, 0.1, 0.12)), stoneM("#e6c690"), M4(0, 5.4, 0.08));
    put(cached("sill", () => new THREE.BoxGeometry(4.3, 0.2, 0.6)), stoneM("#e6c690"), M4(0, 1.55, 0.2));
  };
  for (const s of [-1, 1]) for (const z of SPOT.WINDOW_Z) winAt(s, z);
  // end walls: the Speaker's gothic reredos
  gwin(b2, 0, 3.3, CH.Z0 + 0.06, 2.4, 3.8, 0, col("#3a2418"), stoneM("#e6c690"), 0.3);
  for (const x of [-7, 7]) gwin(b2, x, 3.6, CH.Z0 + 0.06, 1.1, 3.0, 0, glow("#cfe6ff", 1.3), stoneM("#e6c690"), 0.22);
  rb(b2, oak, -3.2, 3.2, 0, 0.5, CH.Z0, CH.Z0 + 3.2, 0.04, 1.5);                                    // the Speaker's dais
  rb(b2, woodM("#3a2012"), -0.7, 0.7, 0.5, 1.2, CH.Z0 + 0.5, CH.Z0 + 1.7, 0.05); rb(b2, woodM("#3a2012"), -0.85, 0.85, 1.2, 3.6, CH.Z0 + 0.1, CH.Z0 + 0.5, 0.06); rb(b2, col("#2f8a4e"), -0.6, 0.6, 1.4, 3.4, CH.Z0 + 0.5, CH.Z0 + 0.58, 0.03);
  b2.add(cached("canopy", () => new THREE.ConeGeometry(1.1, 1.2, 4).rotateY(Math.PI / 4)), woodM("#3a2012"), M4(0, 4.2, CH.Z0 + 0.35, 0, 0, 0, [1, 1, 0.7]));
  // benches both sides (the left block is its own sub-group so segment 8 can drop it)
  benchBlock(b2, 1, 3.2, CH.Z0 + 4.2, CH.Z1 - 1.5, 5);
  benchBlock(lb, -1, -3.2, CH.Z0 + 4.2, CH.Z1 - 1.5, 5);
  // the green carpet runner, the table of the House, the despatch boxes, the mace
  rb(b2, texM("chamRug", () => P.carpetHD("#2c6a46", "#d9b050")), -3.1, 3.1, 0.0, 0.03, CH.Z0 + 3.2, CH.Z1, 0.005, 2);
  const T = SPOT.TABLE;
  rb(b2, shiny("#4a2e1a", 40), T[0] - 1.25, T[0] + 1.25, 0, 0.84, T[2] - 2.5, T[2] + 2.5, 0.04); rb(b2, col("#2f6a4a"), T[0] - 1.15, T[0] + 1.15, 0.84, 0.88, T[2] - 2.4, T[2] + 2.4, 0.02);
  for (const s of [-1, 1]) { const B = SPOT.BOX; rb(b2, shiny("#5a3a22", 50), s * B[0] - 0.4, s * B[0] + 0.4, 0.9, 1.25, B[2] - 0.26, B[2] + 0.26, 0.03); for (const dx of [-0.38, 0.38]) rb(b2, shiny(GOLD, 70), s * B[0] + dx - 0.03, s * B[0] + dx + 0.03, 0.9, 1.25, B[2] - 0.28, B[2] + 0.28, 0.01); rb(b2, shiny(GOLD, 70), s * B[0] - 0.4, s * B[0] + 0.4, 1.1, 1.14, B[2] - 0.28, B[2] + 0.28, 0.01); }
  b2.add(rod(V3(T[0], 0.9, T[2] + 0.5), V3(T[0], 1.9, T[2] + 0.5), 0.045, 0.045, 6), shiny(GOLD, 80)); b2.add(cached("maceHead", () => new THREE.SphereGeometry(0.15, 10, 8)), shiny(GOLD, 80), M4(T[0], 1.98, T[2] + 0.5));
  for (const z of [-12.5, -4.5, 3.5]) chandelier(b2, 0, H - 2.2, z, 0.9, 1.8);
  // the river picture on the left wall (left of the middle window), painted: the Thames with barges under a blue sky
  const PIC = SPOT.PICTURE;
  const pic = new THREE.Mesh(new THREE.PlaneGeometry(5.0, 3.4), unlit("riverPic", () => ctex("riverPicT", 400, 272, (g) => {
    const gr = g.createLinearGradient(0, 0, 0, 272); gr.addColorStop(0, "#3e7fd2"); gr.addColorStop(0.5, "#cfe0ee"); gr.addColorStop(0.52, "#cfe0ee"); g.fillStyle = gr; g.fillRect(0, 0, 400, 272);
    g.fillStyle = "#e8e6ee"; g.beginPath(); g.ellipse(90, 50, 60, 18, 0, 0, 7); g.ellipse(300, 70, 50, 14, 0, 0, 7); g.fill();
    g.fillStyle = "#d9b57e"; g.fillRect(40, 118, 190, 30); g.fillRect(70, 52, 28, 70); g.fillStyle = "#4c607f"; g.beginPath(); g.moveTo(66, 52); g.lineTo(84, 26); g.lineTo(102, 52); g.fill();
    g.fillStyle = "#2f8ad4"; g.fillRect(0, 148, 400, 124);
    for (let i = 0; i < 9; i++) { g.strokeStyle = "rgba(255,255,255,0.6)"; g.lineWidth = 3; g.beginPath(); g.moveTo(20 + i * 42, 175 + (i % 3) * 30); g.lineTo(52 + i * 42, 175 + (i % 3) * 30); g.stroke(); }
    g.fillStyle = "#6a4426"; g.fillRect(250, 188, 90, 22); g.fillStyle = "#e0a050"; g.beginPath(); g.moveTo(296, 188); g.lineTo(296, 120); g.lineTo(336, 188); g.fill();
    g.fillStyle = "#6a4426"; g.fillRect(110, 224, 80, 20); g.fillStyle = "#e0a050"; g.beginPath(); g.moveTo(146, 224); g.lineTo(146, 168); g.lineTo(184, 224); g.fill();
  })));
  pic.position.set(PIC[0] + 0.0, 5.9, PIC[2]); pic.rotation.y = Math.PI / 2;
  const frame = new Batch(); const m = M4(PIC[0] + 0.0, 5.9, PIC[2], Math.PI / 2);
  for (const [w, h, x, y] of [[5.5, 0.25, 0, 1.85], [5.5, 0.25, 0, -1.85], [0.25, 3.9, 2.62, 0], [0.25, 3.9, -2.62, 0]] as number[][]) frame.add(cached("pf" + w + h, () => new THREE.BoxGeometry(w, h, 0.18)), shiny(GOLD, 60), m.clone().multiply(M4(x, y, -0.04)));
  const rig: SetRig = { name: "chamber", group: new THREE.Group() }; rig.group.name = "chamber";
  const shell = new THREE.Group(); sh.build(shell, false); rig.group.add(shell);
  b.build(rig.group, true); b2.build(rig.group, true); frame.build(rig.group, true); rig.group.add(pic);
  const left = new THREE.Group(); lb.build(left, true); rig.group.add(left);
  // curtains: green velvet sheets hung over the left windows z = -5.5 and -12.5 (segment 8), unfurling from the rod
  const curt: THREE.Mesh[] = [];
  const gtex = ctex("curtTex", 256, 512, (g) => { const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, "#2f8a3a"); gr.addColorStop(0.6, "#4fc040"); gr.addColorStop(1, "#8de04a"); g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
    for (let i = 0; i < 14; i++) { g.fillStyle = i % 2 ? "rgba(20,70,20,0.28)" : "rgba(200,255,150,0.18)"; g.fillRect(i * 18, 0, 9, 512); } });
  const cm = lam("curtGreen", () => ({ map: gtex, side: THREE.DoubleSide }));
  for (const z of [SPOT.WINDOW_Z[1], SPOT.WINDOW_Z[0]]) {
    const c = new THREE.Mesh(drapeGeo(4.2, 9, 7, 0.14), cm); c.castShadow = true; c.rotation.y = Math.PI / 2; c.position.set(SPOT.CURT_X, 9.9, z); c.geometry = c.geometry.clone().translate(0, -4.5, 0);
    curt.push(c); rig.group.add(c);
    const rodM = new THREE.Mesh(cached("curtRod", () => new THREE.CylinderGeometry(0.06, 0.06, 4.6, 8).rotateX(Math.PI / 2)), shiny(GOLD, 70)); rodM.position.set(SPOT.CURT_X - 0.05, 9.95, z); rig.group.add(rodM);
  }
  // soaked buckets with glowing green liquid
  for (const z of [-5.5, -12.5]) {
    const bk = new Batch();
    bk.add(cached("bucketL", () => new THREE.LatheGeometry([[0.001, 0], [0.55, 0], [0.7, 1.0], [0.62, 1.0], [0.001, 0.08]].map(([r, y]) => new THREE.Vector2(r, y)), 18)), ironM("#4a4e58"), M4(-8.2, 0, z));
    bk.add(cached("bucketLiq", () => new THREE.CircleGeometry(0.64, 20).rotateX(-Math.PI / 2)), glow("#7aff3a", 1.7), M4(-8.2, 0.9, z));
    bk.add(cached("bucketRim", () => new THREE.TorusGeometry(0.66, 0.05, 6, 20).rotateX(Math.PI / 2)), ironM("#2a2f36"), M4(-8.2, 1.0, z));
    const g = new THREE.Group(); bk.build(g, true); rig.group.add(g);
  }
  const SH = [0.2, 0.2];
  rig.tick = (t, id) => {
    const f = Math.round(t * 30);
    left.visible = id !== 8;
    pic.visible = true;
    curt.forEach((c, i) => {
      const on = id === 8 && f >= EV.HANG5 - 2 + i * 3 || id === 9 || id === 10 || (id >= 11 && id <= 11);
      c.visible = !!on && (id !== 11 || true);
      const u = glide((f - (EV.HANG5 - 2 + i * 3)) / 12);
      const s = id === 8 ? 0.12 + 0.88 * u : 1;
      c.scale.y = s; c.position.y = 9.9;
      void SH;
    });
  };
  void plate; void CREAM; void ironM; void lam;
  return rig;
};
const V3 = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
