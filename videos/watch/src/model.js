// Blocky cutaway model of a mechanical watch movement. All motion is derived from the escapement state.
import * as THREE from '../node_modules/three/build/three.module.js';
import { mech, PITCH, BW } from './timeline.js';

const V2 = (x, y) => new THREE.Vector2(x, y);
const dir = (a) => [Math.cos(a), Math.sin(a)];
const D = Math.PI / 180;
export const POS = {};
// layout (x, y): barrel at the bottom, balance at the top; meshing distances = module * (N1 + N2) / 2, module 0.1
const at = (p, d, a) => [p[0] + d * Math.cos(a * D), p[1] + d * Math.sin(a * D)];
POS.B = [0, -6]; POS.C = at(POS.B, 3.5, 70); POS.T = at(POS.C, 2.8, 120); POS.F = at(POS.T, 2.4, 90); POS.E = at(POS.F, 2.4, 30);
POS.P = at(POS.E, 1.75, 100); POS.Bal = at(POS.P, 1.7, 100);
const Z = { front: 0, back: -0.68, mid: -0.34 };  // 0.08 gaps between layers so no faces share a depth

function mat(c, o = {}) { return new THREE.MeshLambertMaterial({ color: c, flatShading: true, side: THREE.DoubleSide, ...o }); }
const M = { back: mat(0x9c5f24), front: mat(0xf2c25a), brass: mat(0xc99238), barrel: mat(0xa8702a), steel: mat(0xc4ccd8), dsteel: mat(0x9aa3b4), plate: mat(0x2c3a66), case: mat(0x9aa3b2), gold: mat(0xd6a23c), gold2: mat(0xf0c860), ruby: mat(0xd8203f), blue: mat(0x3d6cff), spring: mat(0xdfe5ee), hair: mat(0x6f9bff) };

// ---------- geometry helpers ----------
function gearShape(N, rp, m, o = {}) {
  const ra = rp + m, rd = rp - 1.25 * m, p = 2 * Math.PI / N, s = new THREE.Shape();
  for (let j = 0; j < N; j++) { const a = j * p; const pts = [[rd, a - 0.5 * p], [rd, a - 0.27 * p], [ra, a - 0.13 * p], [ra, a + 0.13 * p], [rd, a + 0.27 * p]];
    pts.forEach(([r, aa], k) => { const v = [r * Math.cos(aa), r * Math.sin(aa)]; (j === 0 && k === 0) ? s.moveTo(...v) : s.lineTo(...v); }); }
  s.closePath(); addHoles(s, rd, o); return s;
}
function addHoles(s, rOuter, o) {
  if (o.spokes) { const rin = rOuter - (o.rim || 0.3), rh = o.hub || 0.45, n = o.spokes, w = o.sw || 0.16;
    for (let k = 0; k < n; k++) { const a0 = k * 2 * Math.PI / n, a1 = (k + 1) * 2 * Math.PI / n; const da = w / rin, db = w / rh; const h = new THREE.Path(); const seg = 10;
      for (let i = 0; i <= seg; i++) { const a = a0 + da + (a1 - a0 - 2 * da) * i / seg; (i === 0 ? h.moveTo : h.lineTo).call(h, rin * Math.cos(a), rin * Math.sin(a)); }
      for (let i = seg; i >= 0; i--) { const a = a0 + db + (a1 - a0 - 2 * db) * i / seg; h.lineTo(rh * Math.cos(a), rh * Math.sin(a)); }
      h.closePath(); s.holes.push(h); } }
  if (o.dots) { for (let k = 0; k < o.dots; k++) { const a = (k + 0.5) / o.dots * Math.PI * 2; const h = new THREE.Path(); h.absarc(o.at * Math.cos(a), o.at * Math.sin(a), o.dr, 0, Math.PI * 2, true); s.holes.push(h); } }
  if (o.bore) { const h = new THREE.Path(); h.absarc(0, 0, o.bore, 0, Math.PI * 2, true); s.holes.push(h); }
}
// prism from a shape: ExtrudeGeometry here only yields the side walls, so the caps are added as ShapeGeometry
function prism(shape, th, m, seg = 6) { const grp = new THREE.Group();
  const side = new THREE.ExtrudeGeometry(shape, { depth: th, bevelEnabled: false, curveSegments: seg }); side.translate(0, 0, -th / 2); const sm = new THREE.Mesh(side, m); grp.add(sm);
  for (const z of [th / 2, -th / 2]) { const cg = new THREE.ShapeGeometry(shape, seg); cg.translate(0, 0, z); const c = new THREE.Mesh(cg, m); c.userData.shareWith = sm; grp.add(c); }
  return grp; }
function extrude(shape, th, m) { return prism(shape, th, m); }
function cyl(r, h, m, seg = 16) { const g = new THREE.CylinderGeometry(r, r, h, seg); g.rotateX(Math.PI / 2); return new THREE.Mesh(g, m); }
function ring(r0, r1, th, m, seg = 48) { const s = new THREE.Shape(); s.absarc(0, 0, r1, 0, Math.PI * 2, false); const h = new THREE.Path(); h.absarc(0, 0, r0, 0, Math.PI * 2, true); s.holes.push(h); return prism(s, th, m, seg); }
function box(w, h, d, m) { return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); }

// ---------- build ----------
export function build(scene) {
  const R = {};
  const root = new THREE.Group(); scene.add(root); R.root = root;
  // wall: dark navy workshop wall with blocky brick courses
  const wc = document.createElement('canvas'); wc.width = 64; wc.height = 64; const wg = wc.getContext('2d');
  wg.fillStyle = '#1b2547'; wg.fillRect(0, 0, 64, 64);
  for (let row = 0; row < 8; row++) for (let col = -1; col < 4; col++) { const x = col * 20 + (row % 2) * 10, y = row * 8; const sh = [0x1f2b52, 0x223058, 0x1c274b, 0x25335e][(row * 3 + col * 7 + 8) % 4];
    wg.fillStyle = '#' + sh.toString(16).padStart(6, '0'); wg.fillRect(x + 1, y + 1, 18, 6); }
  const wt = new THREE.CanvasTexture(wc); wt.magFilter = wt.minFilter = THREE.NearestFilter; wt.wrapS = wt.wrapT = THREE.RepeatWrapping; wt.repeat.set(10, 10); wt.colorSpace = THREE.SRGBColorSpace;
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(140, 140), new THREE.MeshLambertMaterial({ map: wt })); wall.position.set(0, 0, -7); scene.add(wall);
  // a shelf ledge under the watch and a couple of blocky tools on the wall for scale
  const ledge = box(60, 1.2, 6, mat(0x3a2a1e)); ledge.position.set(0, -12.6, -4.2); scene.add(ledge);

  // case + plate
  const caseRing = ring(9.34, 10.3, 1.9, M.case, 40); caseRing.position.z = -0.35; root.add(caseRing);
  const bezel = ring(9.5, 10.0, 0.3, M.gold, 40); bezel.position.z = 0.7; root.add(bezel);
  const crown = new THREE.Mesh(new THREE.CylinderGeometry(0.75, 0.75, 1.0, 12).rotateZ(Math.PI / 2), M.gold); crown.position.set(10.9, -0.4, -0.35); root.add(crown);
  for (let k = 0; k < 10; k++) { const r = box(1.02, 0.12, 0.12, M.gold2); const a = k / 10 * Math.PI * 2; r.position.set(10.9, -0.4 + 0.75 * Math.cos(a), -0.35 + 0.75 * Math.sin(a)); r.rotation.x = a; root.add(r); }
  const stem = cyl(0.12, 1.2, M.steel, 8); stem.geometry.rotateY(Math.PI / 2); stem.position.set(9.9, -0.4, -0.35); root.add(stem);
  const plate = cyl(9.26, 0.3, M.plate, 40); plate.position.z = -1.05; root.add(plate);
  // decorative perlage dots on the plate (blocky rings)
  const dots = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.42, 0.42, 0.04, 8).rotateX(Math.PI / 2), mat(0x34447a), 400); let nd = 0; const dm = new THREE.Matrix4();
  for (let y = -8.6; y <= 8.6; y += 0.75) for (let x = -8.6; x <= 8.6; x += 0.75) { if (x * x + y * y > 8.7 * 8.7 || nd >= 400) continue; if (((Math.round(x / 0.75) + Math.round(y / 0.75)) & 1)) continue; dm.makeTranslation(x, y, -0.885); dots.setMatrixAt(nd++, dm); }
  dots.count = nd; dots.userData.shareWith = plate; root.add(dots);
  // jewels + screws on the plate
  const jewel = (p, z = -0.87) => { const j = cyl(0.2, 0.06, M.ruby, 8); j.position.set(p[0], p[1], z); root.add(j); };
  [POS.B, POS.C, POS.T, POS.F, POS.E, POS.P, POS.Bal].forEach(p => jewel(p));
  [[-6.5, -3], [-6.8, 3.5], [5.8, -5.5], [6.8, 1.0], [-3.5, 7.4], [4.2, -8.0]].forEach(p => { const s = cyl(0.42, 0.18, M.blue, 10); s.position.set(p[0], p[1], -0.82); root.add(s); const sl = box(0.7, 0.12, 0.06, M.dsteel); sl.position.set(p[0], p[1], -0.72); sl.rotation.z = p[0]; root.add(sl); });

  // ---- barrel + mainspring (front cover cut away)
  const barrel = new THREE.Group(); barrel.position.set(...POS.B, 0); root.add(barrel); R.barrel = barrel;
  barrel.add(extrude(gearShape(60, 3.0, 0.1, { bore: 2.62 }), 0.2, M.barrel));
  const wallR = ring(2.66, 2.84, 0.46, M.barrel, 40); wallR.position.z = -0.24; barrel.add(wallR);
  const floor = cyl(2.8, 0.06, mat(0x8a5a1e), 40); floor.position.z = -0.47; barrel.add(floor);
  const arbor = new THREE.Group(); arbor.position.set(...POS.B, 0); root.add(arbor); R.arbor = arbor;
  arbor.add(cyl(0.5, 0.7, M.steel, 10)); const sq = box(0.5, 0.5, 0.3, M.dsteel); sq.position.z = 0.4; arbor.add(sq);
  const NS = 360; R.spring = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 0.09, 0.36), M.spring, NS); R.spring.position.set(...POS.B, -0.15); root.add(R.spring); R.NS = NS;
  // ---- gear train
  const wheel = (N, rp, z, o, m = M.brass, th = 0.26) => { const g = extrude(gearShape(N, rp, 0.1, o), th, m); g.position.z = z; return g; };
  const pinion = (N, z) => wheel(N, N * 0.05, z, {}, M.steel, 0.24);
  const axle = (z0, z1) => { const a = cyl(0.09, z1 - z0, M.steel, 8); a.position.z = (z0 + z1) / 2; return a; };
  const mk = (p) => { const g = new THREE.Group(); g.position.set(p[0], p[1], 0); root.add(g); return g; };
  R.C = mk(POS.C); R.C.add(wheel(48, 2.4, Z.back, { dots: 5, at: 1.35, dr: 0.42 }, M.back)); R.C.add(pinion(10, Z.front)); R.C.add(axle(-0.9, 0.3));
  R.T = mk(POS.T); R.T.add(wheel(40, 2.0, Z.front, { dots: 5, at: 1.1, dr: 0.36 }, M.front)); R.T.add(pinion(8, Z.back)); R.T.add(axle(-0.9, 0.2));
  R.F = mk(POS.F); R.F.add(wheel(40, 2.0, Z.mid, { dots: 4, at: 1.1, dr: 0.38 }, M.brass)); R.F.add(pinion(8, Z.front)); R.F.add(axle(-0.9, 0.2));
  // escape wheel: 15 club teeth, leaning with the direction of travel (clockwise)
  const es = new THREE.Shape(); const ep = PITCH, rr = 0.78, rt = 1.1;
  for (let j = 0; j < 15; j++) { const a = j * ep; const pts = [[rr, a - 0.5 * ep], [rr, a - 0.22 * ep], [rt, a - 0.06 * ep], [rt, a + 0.06 * ep], [rr + 0.08, a + 0.34 * ep]];
    pts.forEach(([r, aa], k) => { const v = [r * Math.cos(aa), r * Math.sin(aa)]; (j === 0 && k === 0) ? es.moveTo(...v) : es.lineTo(...v); }); }
  es.closePath(); addHoles(es, rr, { dots: 4, at: 0.45, dr: 0.15 });
  R.E = mk(POS.E); R.E.add(extrude(es, 0.2, M.steel)); R.E.add(pinion(8, Z.mid)); R.E.add(axle(-0.9, 0.2));
  // ---- pallet fork: pivots at P; stones reach the escape wheel, slot catches the balance's impulse pin
  const fork = mk(POS.P); R.fork = fork; fork.add(axle(-0.9, 0.35));
  const angPB = Math.atan2(POS.Bal[1] - POS.P[1], POS.Bal[0] - POS.P[0]);
  R.rr = 0.72; R.angPB = angPB;
  const phiGeo = (b) => { const a = angPB + Math.PI + b; const pin = [POS.Bal[0] + R.rr * Math.cos(a), POS.Bal[1] + R.rr * Math.sin(a)]; return Math.atan2(pin[1] - POS.P[1], pin[0] - POS.P[0]) - angPB; };
  R.phiGeo = phiGeo; const phi0 = Math.abs(phiGeo(BW));
  // stones: find which one is "in" after an even beat (fork at phiGeo(+BW))
  const angs = [70 * D, 130 * D];
  const radAt = (a0, rad0, phi) => { const w = [POS.E[0] + rad0 * Math.cos(a0) - POS.P[0], POS.E[1] + rad0 * Math.sin(a0) - POS.P[1]]; const c = Math.cos(phi), s = Math.sin(phi);
    const q = [POS.P[0] + c * w[0] - s * w[1] - POS.E[0], POS.P[1] + s * w[0] + c * w[1] - POS.E[1]]; return { r: Math.hypot(q[0], q[1]), a: Math.atan2(q[1], q[0]) }; };
  const k0 = (radAt(angs[0], 1.0, 0.01).r - radAt(angs[0], 1.0, -0.01).r) / 0.02;
  const swing = Math.abs(k0) * phi0; const rN = rt + 0.07 - swing; console.log("escapement: phi0", phi0.toFixed(3), "swing", swing.toFixed(3), "stone in r", (rN - swing).toFixed(3));
  const phiEven = phiGeo(BW); const r0even = radAt(angs[0], rN, phiEven).r; const inEven = r0even < rN ? 0 : 1;
  R.stoneTips = [];
  angs.forEach((a, i) => { const tip = [POS.E[0] + rN * Math.cos(a), POS.E[1] + rN * Math.sin(a)]; const outer = [POS.E[0] + (rN + 0.36) * Math.cos(a), POS.E[1] + (rN + 0.36) * Math.sin(a)];
    const mid = [(tip[0] + outer[0]) / 2 - POS.P[0], (tip[1] + outer[1]) / 2 - POS.P[1]]; const st = box(0.36, 0.11, 0.2, M.ruby); st.position.set(mid[0], mid[1], 0); st.rotation.z = a; fork.add(st);
    // arm from pivot to the stone
    const o = [outer[0] - POS.P[0], outer[1] - POS.P[1]]; const len = Math.hypot(o[0], o[1]); const arm = box(len + 0.1, 0.2, 0.12, M.dsteel); arm.position.set(o[0] / 2, o[1] / 2, 0.16); arm.rotation.z = Math.atan2(o[1], o[0]); fork.add(arm);
    R.stoneTips.push([tip[0] - POS.P[0], tip[1] - POS.P[1]]); });
  // lever toward the balance with a two-horn slot
  const L = 1.7 - R.rr; const lev = box(L - 0.05, 0.16, 0.1, M.dsteel); lev.position.set(Math.cos(angPB) * (L - 0.05) / 2, Math.sin(angPB) * (L - 0.05) / 2, 0.16); lev.rotation.z = angPB; fork.add(lev);
  for (const sgn of [-1, 1]) { const h = box(0.34, 0.08, 0.1, M.dsteel); const n = [-Math.sin(angPB), Math.cos(angPB)]; h.position.set(Math.cos(angPB) * (L + 0.06) + n[0] * 0.12 * sgn, Math.sin(angPB) * (L + 0.06) + n[1] * 0.12 * sgn, 0.16); h.rotation.z = angPB; fork.add(h); }
  // banking pins (limit the fork swing)
  for (const sgn of [-1, 1]) { const n = [-Math.sin(angPB), Math.cos(angPB)]; const bp = cyl(0.07, 0.9, M.gold2, 8); bp.position.set(POS.P[0] + Math.cos(angPB) * 0.75 + n[0] * (0.075 + 0.75 * Math.tan(phi0) + 0.07) * sgn, POS.P[1] + Math.sin(angPB) * 0.75 + n[1] * (0.075 + 0.75 * Math.tan(phi0) + 0.07) * sgn, -0.3); root.add(bp); }
  // escape wheel lock phase: after an even beat the "in" stone holds a tooth just upstream of its tip
  const lockA = angs[inEven] + 0.075; R.esc0 = lockA + PITCH / 2;
  R.inEven = inEven; R.phi0 = phi0; R.swing = swing;
  // ---- balance wheel + roller + hairspring
  const bal = mk(POS.Bal); R.bal = bal;
  const rim = ring(1.62, 1.9, 0.2, M.gold, 40); rim.position.z = 0.7; bal.add(rim);
  const arm2 = box(3.3, 0.2, 0.14, M.gold); arm2.position.z = 0.7; bal.add(arm2);
  for (let k = 0; k < 12; k++) { const a = k / 12 * Math.PI * 2; const s = box(0.24, 0.16, 0.16, k % 6 === 0 ? M.blue : M.gold2); s.position.set(1.98 * Math.cos(a), 1.98 * Math.sin(a), 0.7); s.rotation.z = a; bal.add(s); }
  bal.add(axle(-0.9, 1.35)); const hub = cyl(0.28, 0.24, M.gold2, 10); hub.position.z = 0.7; bal.add(hub);
  const roller = cyl(0.82, 0.08, M.steel, 18); roller.position.z = 0.28; bal.add(roller);
  const pin = box(0.2, 0.2, 0.36, M.ruby); const pa = angPB + Math.PI - 0; // pin points at the fork when beta = 0 (in the balance's local frame)
  pin.position.set(R.rr * Math.cos(pa), R.rr * Math.sin(pa), 0.16); bal.add(pin);
  const collet = cyl(0.2, 0.14, M.steel, 10); collet.position.z = 1.02; bal.add(collet);
  const NH = 300; R.hair = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 0.06, 0.12), M.hair, NH); R.hair.position.set(POS.Bal[0], POS.Bal[1], 1.02); root.add(R.hair); R.NH = NH;
  // balance cock (cut away: only the arm that carries the hairspring stud)
  const studA = 15 * D, studR = 0.64; R.studA = studA; R.studR = studR; const stud = [POS.Bal[0] + studR * Math.cos(studA), POS.Bal[1] + studR * Math.sin(studA)];
  const pil = [5.6, 7.4]; const pillar = cyl(0.42, 2.4, M.dsteel, 10); pillar.position.set(pil[0], pil[1], 0.25); root.add(pillar);
  const cv = [stud[0] - pil[0], stud[1] - pil[1]]; const cl = Math.hypot(...cv); const cock = box(cl + 0.4, 0.34, 0.18, M.dsteel); cock.position.set((stud[0] + pil[0]) / 2, (stud[1] + pil[1]) / 2, 1.45); cock.rotation.z = Math.atan2(cv[1], cv[0]); root.add(cock);
  const sb = box(0.22, 0.22, 0.42, M.dsteel); sb.position.set(stud[0], stud[1], 1.2); root.add(sb);
  const cs = cyl(0.2, 0.1, M.blue, 8); cs.position.set(pil[0], pil[1], 1.6); root.add(cs);
  return R;
}

// ---------- pose at sim time s ----------
const tmpM = new THREE.Matrix4(), tq = new THREE.Quaternion(), tv = new THREE.Vector3(), ts = new THREE.Vector3(), zA = new THREE.Vector3(0, 0, 1);
function meshAngle(c1, a1, N1, c2, N2) { const psi = Math.atan2(c2[1] - c1[1], c2[0] - c1[0]); return psi + Math.PI + Math.PI / N2 - (a1 - psi) * N1 / N2; }
export function pose(R, s) {
  const st = mech(s); R.st = st;
  const aE = R.esc0 + st.esc; R.E.rotation.z = aE;
  const aF = meshAngle(POS.E, aE, 8, POS.F, 40); R.F.rotation.z = aF;
  const aT = meshAngle(POS.F, aF, 8, POS.T, 40); R.T.rotation.z = aT;
  const aC = meshAngle(POS.T, aT, 8, POS.C, 48); R.C.rotation.z = aC;
  const aB = meshAngle(POS.C, aC, 10, POS.B, 60); R.barrel.rotation.z = aB;
  R.aB = aB;
  // mainspring: inner end on the (stationary) arbor, outer end hooked to the barrel wall; coils share the twist
  const turns = 7.5, r0 = 0.56, r1 = 2.56; const ab0 = aB;
  for (let i = 0; i < R.NS; i++) { const q = (i + 0.5) / R.NS; const th = q * turns * 2 * Math.PI + ab0 * q; const rad = r0 + (r1 - r0) * Math.pow(q, 0.85);
    const seg = 2 * Math.PI * rad * turns / R.NS * 1.08; tv.set(rad * Math.cos(th), rad * Math.sin(th), 0); tq.setFromAxisAngle(zA, th + Math.PI / 2); ts.set(seg, 1, 1); tmpM.compose(tv, tq, ts); R.spring.setMatrixAt(i, tmpM); }
  R.spring.instanceMatrix.needsUpdate = true;
  // fork follows the impulse pin inside the lift window, rests on a banking pin outside it
  R.fork.rotation.z = R.phiGeo(st.bc);
  R.bal.rotation.z = st.beta;
  // hairspring: inner end turns with the balance, outer end held by the stud
  const ht = 4, h0 = 0.22, h1 = R.studR; const breath = 1 + 0.018 * Math.sin(st.beta);
  for (let i = 0; i < R.NH; i++) { const q = (i + 0.5) / R.NH; const th = R.studA - (1 - q) * ht * 2 * Math.PI + st.beta * (1 - q); const rad = (h0 + (h1 - h0) * q) * (q < 0.98 ? breath : 1);
    const seg = 2 * Math.PI * rad * ht / R.NH * 1.15; tv.set(rad * Math.cos(th), rad * Math.sin(th), 0); tq.setFromAxisAngle(zA, th + Math.PI / 2); ts.set(seg, 1, 1); tmpM.compose(tv, tq, ts); R.hair.setMatrixAt(i, tmpM); }
  R.hair.instanceMatrix.needsUpdate = true;
  return st;
}
// world position of the stone tip that is locking right now
export function lockPoint(R) { const st = R.st; const evenDone = (st.h % 2 === 0); const idx = evenDone ? R.inEven : 1 - R.inEven; const t = R.stoneTips[idx]; const c = Math.cos(R.fork.rotation.z), s = Math.sin(R.fork.rotation.z);
  return new THREE.Vector3(POS.P[0] + c * t[0] - s * t[1], POS.P[1] + s * t[0] + c * t[1], 0.12); }
