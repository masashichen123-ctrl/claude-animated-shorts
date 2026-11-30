// The twelve sets of "Project Pigeon" (owner: sets): the lab, the bench (training box + ballot box), the nose-cone cutaway, the toy sky,
// the funding office, the golden pigeon loft, the blueprint desk, the dim radar room, the 1948 Navy office, the 1950s electronics lab,
// the modern office and the window ledge. buildSets() builds all of them once; world.ts shows one at a time and calls their ticks.
// CONTRACTS: buildSets(), SET_META, LAMPS, fgUpdate(), CLOCK (read by world.ts).
import * as THREE from "three";
import { SetRig, cached, M4, rbox, Batch, col, V, rod, glow } from "./build";
import { SetName, FOREGROUND, SPOT } from "./story";
import { buildLab, buildBench } from "./s_lab";
import { buildCutaway, buildSky } from "./s_cut";
import { buildOffice, buildDesk, buildNavy, buildModern } from "./s_office";
import { buildLoft, buildLedge } from "./s_loft";
import { buildRadar, buildElectro } from "./s_tech";
import { brassM } from "./mat";

export { CLOCK } from "./build";
export const SET_META: Record<SetName, { hazeK: number; indoor?: boolean; ceil?: number }> = {
  lab: { hazeK: 1, indoor: true, ceil: 6.2 }, bench: { hazeK: 1, indoor: true, ceil: 3.7 }, cutaway: { hazeK: 1, indoor: true, ceil: 1e4 }, sky: { hazeK: 2.2 },
  office: { hazeK: 1, indoor: true, ceil: 4.0 }, loft: { hazeK: 1, indoor: true, ceil: 3.5 }, desk: { hazeK: 1, indoor: true, ceil: 3.6 }, radar: { hazeK: 1, indoor: true, ceil: 3.4 },
  navy: { hazeK: 1, indoor: true, ceil: 3.8 }, electro: { hazeK: 1, indoor: true, ceil: 3.7 }, modern: { hazeK: 1, indoor: true, ceil: 3.7 }, ledge: { hazeK: 1.8 },
};
/** practical lamps per set (world.ts feeds them to its point lights): pendants, lamps, glowing screens; `halo` = glow sprite size (m) */
export type Lamp = { p: [number, number, number]; I: number; halo: number; col?: string; d?: number };
export const LAMPS: Partial<Record<SetName, Lamp[]>> = {
  lab: [{ p: [-1.3, 3.4, -3.0], I: 2.6, halo: 0.5, col: "#ffd890" }, { p: [1.3, 3.4, -2.4], I: 2.2, halo: 0.45, col: "#ffd890" }, { p: [-4.6, 2.3, -1.6], I: 3.6, halo: 0, col: "#ffc070", d: 7 }],
  bench: [{ p: [-0.88, 1.62, -0.55], I: 2.8, halo: 0, col: "#ff9a70", d: 2.6 }, { p: [-1.4, 2.9, 0.4], I: 2.2, halo: 0.5, col: "#ffd890" }, { p: [1.6, 2.9, 0.4], I: 2.2, halo: 0.5, col: "#ffd890" }],
  cutaway: [{ p: [0, 3.4, -1.4], I: 3.6, halo: 0.6, col: "#ffd890" }, { p: [-1.1, 1.5, -2.0], I: 1.6, halo: 0, col: "#8affc8", d: 3.2 }, { p: [0, 1.5, -2.0], I: 1.6, halo: 0, col: "#8affc8", d: 3.2 }, { p: [1.1, 1.5, -2.0], I: 1.6, halo: 0, col: "#8affc8", d: 3.2 }],
  office: [{ p: [-1.0, 3.1, -1.0], I: 2.6, halo: 0.5, col: "#ffd890" }, { p: [1.4, 3.1, -1.6], I: 2.4, halo: 0.5, col: "#ffd890" }, { p: [-1.2, 1.3, -1.8], I: 1.8, halo: 0.3, col: "#ffe6a0", d: 3 }],
  loft: [{ p: [2.4, 1.8, -4.2], I: 8.0, halo: 0, col: "#ffa840", d: 9 }, { p: [-1.5, 2.7, -0.5], I: 2.2, halo: 0.5, col: "#ffcf80" }],
  desk: [{ p: [0, 2.7, -0.2], I: 3.2, halo: 0.6, col: "#ffd890" }, { p: [-1.2, 1.2, -1.2], I: 2.0, halo: 0.3, col: "#ffe6a0", d: 3 }],
  radar: [{ p: [0, 1.95, -2.3], I: 6.0, halo: 0, col: "#62ff9a", d: 6.5 }, { p: [0, 2.8, -4.5], I: 2.2, halo: 0.45, col: "#ffb050", d: 5 }, { p: [-1.6, 2.9, 0.6], I: 1.6, halo: 0.4, col: "#ffb860" }],
  navy: [{ p: [-0.8, 2.9, -1.2], I: 2.2, halo: 0.5, col: "#fff0c8" }, { p: [1.6, 2.9, -2.4], I: 2.0, halo: 0.5, col: "#fff0c8" }],
  electro: [{ p: [2.7, 1.5, -3.0], I: 3.4, halo: 0, col: "#ff9a3a", d: 4 }, { p: [0, 3.0, -1.0], I: 2.0, halo: 0.5, col: "#f4f8ff" }, { p: [3.0, 3.0, -2.4], I: 2.0, halo: 0.5, col: "#f4f8ff" }],
  modern: [{ p: [0, 3.4, -1.5], I: 3.0, halo: 0, col: "#e0f0ff" }],
};

export const buildSets = (): Record<SetName, SetRig> => ({
  lab: buildLab(), bench: buildBench(), cutaway: buildCutaway(), sky: buildSky(), office: buildOffice(), loft: buildLoft(), desk: buildDesk(), radar: buildRadar(),
  navy: buildNavy(), electro: buildElectro(), modern: buildModern(), ledge: buildLedge(),
});

// ---------------- foreground props (story.ts FOREGROUND: camera-space framing pieces, inked, blurred by the DOF) ----------------
const kits = new Map<string, THREE.Group>();
const kit = (name: string): THREE.Group => {
  let g = kits.get(name);
  if (g) return g;
  g = new THREE.Group();
  const b = new Batch();
  if (name === "flask") {      // a lab flask: a round glass belly with orange liquid and a neck
    b.add(cached("fgFlask", () => new THREE.SphereGeometry(0.34, 16, 12)), col("#cfe8e4"), M4(0, 0.34, 0));
    b.add(cached("fgFlaskL", () => new THREE.SphereGeometry(0.31, 16, 10).scale(1, 0.62, 1)), glow("#ff9a3a", 1.2), M4(0, 0.26, 0));
    b.add(cached("fgFlaskN", () => new THREE.CylinderGeometry(0.09, 0.12, 0.45, 12)), col("#cfe8e4"), M4(0, 0.82, 0)); b.add(cached("fgFlaskC", () => new THREE.CylinderGeometry(0.1, 0.09, 0.08, 12)), brassM(), M4(0, 1.07, 0));
  } else if (name === "tubes") { // two glowing vacuum tubes
    for (const x of [-0.14, 0.16]) { b.add(cached("fgTube", () => new THREE.CylinderGeometry(0.1, 0.1, 0.7, 12)), col("#dcecf0"), M4(x, 0.5, 0)); b.add(cached("fgTubeF", () => new THREE.CylinderGeometry(0.04, 0.04, 0.5, 8)), glow("#ffa040", 2.4), M4(x, 0.46, 0)); b.add(cached("fgTubeB", () => new THREE.CylinderGeometry(0.11, 0.12, 0.1, 12)), brassM(), M4(x, 0.12, 0)); }
  } else if (name === "plant") { // a leafy office plant
    b.add(cached("fgPot", () => new THREE.CylinderGeometry(0.2, 0.15, 0.3, 12)), col("#c8704a"), M4(0, 0.15, 0));
    for (let k = 0; k < 9; k++) { const a = (k / 9) * 6.283; b.add(cached("fgLeaf", () => new THREE.SphereGeometry(0.2, 8, 6).scale(0.4, 1.7, 0.15).translate(0, 0.35, 0)), col(["#3f9a46", "#56ae4c", "#2f8a44"][k % 3], THREE.DoubleSide), M4(Math.cos(a) * 0.08, 0.3, Math.sin(a) * 0.08, a, 0.5 * Math.cos(k * 2), 0.5 * Math.sin(k))); }
  }
  b.build(g, false); kits.set(name, g);
  return g;
};
const _p = new THREE.Vector3(), _r = new THREE.Vector3(), _u = new THREE.Vector3(), _f = new THREE.Vector3();
/** called every frame by world.ts: shows the FOREGROUND entries active at frame f, placed in camera space */
export const fgUpdate = (root: THREE.Group, id: number, f: number, cam: THREE.PerspectiveCamera) => {
  void id;
  const active = FOREGROUND.filter((e) => f >= e.a && f < e.b);
  const have = new Map<number, THREE.Group>();
  root.children.forEach((c) => { c.visible = false; });
  active.forEach((e, i) => {
    let inst = root.children.find((c) => c.userData.slot === i && c.userData.kit === e.kit) as THREE.Group | undefined;
    if (!inst) { inst = kit(e.kit).clone(); inst.userData.slot = i; inst.userData.kit = e.kit; root.add(inst); }
    inst.visible = true;
    _r.setFromMatrixColumn(cam.matrixWorld, 0); _u.setFromMatrixColumn(cam.matrixWorld, 1); _f.setFromMatrixColumn(cam.matrixWorld, 2).multiplyScalar(-1);
    const [x, y, z] = e.pos;
    if (e.space === "world") _p.set(x, y, z); else _p.copy(cam.position).addScaledVector(_r, x).addScaledVector(_u, y).addScaledVector(_f, z);
    inst.position.copy(_p); inst.rotation.set(e.tilt ?? 0, e.yaw ?? 0, 0); inst.scale.setScalar(e.s ?? 1);
    have.set(i, inst);
  });
};
void col;
